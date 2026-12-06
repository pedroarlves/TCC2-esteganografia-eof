#!/usr/bin/env python3
"""avalia.py - compara metodos de deteccao, identificacao e recuperacao de MP3 oculto.

Metodos:
  file        identificacao pelo comando file (libmagic)
  entropia    tools/professor/entropia.py (assinaturas em qualquer posicao + entropia > 7,5)
  binwalk     varredura de assinaturas (binwalk); recuperacao da 1a assinatura MP3 ate o fim
  ingenuo     corta no PRIMEIRO marcador de fim (FF D9 / IEND / %%EOF)
  estrutural  analisador estrutural (analyzer/src/analisador.py ou a versao indicada)

Verdade de referencia: manifests/corpus.csv (coluna condicao_esperada):
  mp3_anexado -> anexo MP3; excedente_nao_mp3 -> anexo nao-MP3; demais -> sem anexo.

Uso (na raiz do projeto):
  python3 tools/custom/avalia.py --saida experiments/EXPxxx --variantes clean mp3_short ...
         [--portadores JPEG01 PDF01 ...] [--analisador CAMINHO]
Saidas na pasta indicada: resultados.csv, metricas.md
"""
import argparse
import csv
import hashlib
import importlib.util
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MARCADOR = {'JPEG': (b'\xff\xd9', 2), 'PNG': (b'IEND', 8), 'PDF': (b'%%EOF', 5)}
METODOS = ('file', 'entropia', 'binwalk', 'ingenuo', 'estrutural')
RECUPERAM = ('binwalk', 'ingenuo', 'estrutural')
DETECTAM_ANEXO = ('entropia', 'ingenuo', 'estrutural')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def carrega_analisador(caminho):
    spec = importlib.util.spec_from_file_location('analisador', caminho)
    modulo = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(modulo)
    return modulo


def le_manifestos(variantes, portadores):
    with open(os.path.join(RAIZ, 'manifests', 'hashes.csv'), newline='') as f:
        hashes = {l['arquivo']: l['sha256'] for l in csv.DictReader(f)}
    amostras = []
    with open(os.path.join(RAIZ, 'manifests', 'corpus.csv'), newline='') as f:
        for l in csv.DictReader(f):
            if l['variante'] not in variantes:
                continue
            if portadores and l['id'].split('_')[0] not in portadores:
                continue
            m = re.search(r'payload: (\S+?);', l['observacoes'])
            l['payload'] = m.group(1) if m and m.group(1) != 'nenhum' else ''
            l['sha256_payload'] = hashes.get(l['payload'], '')
            amostras.append(l)
    return amostras


def tem_mp3(l):
    return l['condicao_esperada'] == 'mp3_anexado'


def tem_anexo(l):
    return l['condicao_esperada'] in ('mp3_anexado', 'excedente_nao_mp3')


def metodo_file(caminho, dados):
    saida = subprocess.run(['file', '-b', caminho], capture_output=True, text=True).stdout.strip()
    return {'saida': saida, 'excedente': None,
            'mp3': bool(re.search(r'MP3|MPEG|ID3|[Aa]udio', saida)), 'recuperado': None}


def metodo_entropia(caminho, dados):
    saida = subprocess.run([sys.executable, os.path.join(RAIZ, 'tools', 'professor', 'entropia.py'), caminho],
                           capture_output=True, text=True).stdout
    return {'saida': ' | '.join(saida.strip().splitlines()[1:]),
            'excedente': 'Entropia alta: Sim' in saida,
            'mp3': 'Áudio MP3' in saida, 'recuperado': None}


def metodo_binwalk(caminho, dados):
    saida = subprocess.run(['binwalk', caminho], capture_output=True, text=True).stdout
    achados = re.findall(r'^(\d+)\s+0x[0-9A-F]+\s+(.*)$', saida, re.M)
    mp3 = [int(o) for o, d in achados if int(o) > 0 and re.search(r'MP3|MPEG', d)]
    return {'saida': ' | '.join('%s:%s' % (o, d[:40]) for o, d in achados),
            'excedente': None, 'mp3': bool(mp3),
            'recuperado': dados[mp3[0]:] if mp3 else None}


def metodo_ingenuo(formato, dados):
    marcador, salto = MARCADOR[formato]
    p = dados.find(marcador)
    if p < 0:
        return {'saida': 'marcador ausente', 'excedente': False, 'mp3': False, 'recuperado': None}
    fim = p + salto
    if formato == 'PDF':
        for eol in (b'\r\n', b'\n', b'\r'):
            if dados.startswith(eol, fim):
                fim += len(eol)
                break
    excedente = dados[fim:]
    mp3 = b'ID3' in excedente
    # como nos demais metodos, so ha recuperacao quando o MP3 e identificado
    return {'saida': 'fim=%d excedente=%d' % (fim, len(excedente)), 'excedente': len(excedente) > 0,
            'mp3': mp3, 'recuperado': excedente if mp3 else None}


def metodo_estrutural(analisador, caminho):
    r, dados = analisador.analisa(caminho)
    if r['erro']:
        return {'saida': 'erro: ' + r['erro'], 'excedente': False, 'mp3': False, 'recuperado': None}
    if 'mp3_intervalo' in r:  # versao 2 em diante
        regioes = '; '.join('%s %d..%d mp3=%s' % (g['origem'], g['inicio'], g['fim'], g['mp3'])
                            for g in r['regioes'])
        intervalo = r['mp3_intervalo']
        recuperado = dados[intervalo[0]:intervalo[1]] if intervalo else None
    else:  # versao 1: tudo apos o fim logico
        regioes = 'apos_fim_logico %d..%d' % (r['fim_logico'], len(dados)) if r['excedente'] else ''
        recuperado = dados[r['fim_logico']:] if r['mp3'] else None
    return {'saida': 'fim=%d excedente=%d %s' % (r['fim_logico'], r['excedente'], regioes),
            'excedente': r['excedente'] > 0, 'mp3': r['mp3'], 'recuperado': recuperado}


def avalia_amostra(a, analisador):
    caminho = os.path.join(RAIZ, a['arquivo'])
    with open(caminho, 'rb') as f:
        dados = f.read()
    res = {
        'file': metodo_file(caminho, dados),
        'entropia': metodo_entropia(caminho, dados),
        'binwalk': metodo_binwalk(caminho, dados),
        'ingenuo': metodo_ingenuo(a['formato'], dados),
        'estrutural': metodo_estrutural(analisador, caminho),
    }
    for r in res.values():
        rec = r.pop('recuperado')
        r['sha256_recuperado'] = sha(rec) if rec else ''
        # recuperacao integra so se aplica as amostras com MP3
        r['integro'] = tem_mp3(a) and bool(rec) and sha(rec) == a['sha256_payload']
    return res


def conta(linhas, metodo, campo, positivo):
    vp = fp = fn = vn = 0
    for l in linhas:
        previsto = l['%s_%s' % (metodo, campo)] == 'True'
        real = positivo(l)
        if previsto and real:
            vp += 1
        elif previsto:
            fp += 1
        elif real:
            fn += 1
        else:
            vn += 1
    return vp, fp, fn, vn


def pct(n, d):
    return '%.1f%%' % (100.0 * n / d) if d else 'n/a'


def tabela_confusao(linhas, metodos, campo, positivo, titulo):
    out = ['### ' + titulo, '',
           '| Método | VP | FP | FN | VN | Precisão | Revocação (sensibilidade) | Taxa de FP | Acurácia |',
           '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for m in metodos:
        vp, fp, fn, vn = conta(linhas, m, campo, positivo)
        out.append('| %s | %d | %d | %d | %d | %s | %s | %s | %s |' % (
            m, vp, fp, fn, vn, pct(vp, vp + fp), pct(vp, vp + fn), pct(fp, fp + vn), pct(vp + vn, vp + fp + fn + vn)))
    return out + ['']


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--saida', required=True, help='pasta do experimento')
    p.add_argument('--variantes', nargs='+', required=True)
    p.add_argument('--portadores', nargs='*', default=[])
    p.add_argument('--analisador', default=os.path.join(RAIZ, 'analyzer', 'src', 'analisador.py'))
    a = p.parse_args()

    analisador = carrega_analisador(a.analisador)
    pasta = os.path.join(RAIZ, a.saida)
    os.makedirs(pasta, exist_ok=True)
    amostras = le_manifestos(a.variantes, a.portadores)
    linhas = []
    for am in amostras:
        res = avalia_amostra(am, analisador)
        l = {k: am[k] for k in ('id', 'formato', 'variante', 'arquivo', 'tamanho_bytes', 'condicao_esperada')}
        l['payload'] = am['payload']
        for m in METODOS:
            for k, v in res[m].items():
                l['%s_%s' % (m, k)] = str(v)
        linhas.append(l)
        print('%-30s %s' % (am['id'], ' '.join('%s:%s/%s/%s' % (
            m, res[m]['excedente'], res[m]['mp3'], res[m]['integro']) for m in METODOS)))

    with open(os.path.join(pasta, 'resultados.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)

    versao = getattr(analisador, 'VERSAO', 1)
    n_mp3 = sum(map(tem_mp3, linhas))
    n_anexo = sum(map(tem_anexo, linhas))
    md = ['# Métricas — %s' % os.path.basename(a.saida.rstrip('/')), '',
          'Variantes: %s.%s' % (', '.join(a.variantes),
                                ' Portadores: %s.' % ', '.join(a.portadores) if a.portadores else ''),
          'Analisador estrutural: versão %d (`%s`).' % (versao, os.path.relpath(a.analisador, RAIZ)),
          'Amostras: %d (%d com anexo: %d MP3 + %d não-MP3; %d sem anexo).' % (
              len(linhas), n_anexo, n_mp3, n_anexo - n_mp3, len(linhas) - n_anexo), '']
    md += tabela_confusao(linhas, DETECTAM_ANEXO, 'excedente', tem_anexo,
                          '1. Detecção de dado oculto (positivo = condição mp3_anexado ou excedente_nao_mp3)')
    md += tabela_confusao(linhas, METODOS, 'mp3', tem_mp3,
                          '2. Identificação de MP3 (positivo = condição mp3_anexado)')
    md += ['### 3. Recuperação íntegra do MP3 (SHA-256 igual à referência)', '',
           '| Método | Íntegros / amostras MP3 | Taxa |', '|---|---:|---:|']
    for m in RECUPERAM:
        ok = sum(l['%s_integro' % m] == 'True' for l in linhas if tem_mp3(l))
        md.append('| %s | %d / %d | %s |' % (m, ok, n_mp3, pct(ok, n_mp3)))
    md.append('')

    md += ['### 4. Por formato e variante (MP3 identificados; para os que recuperam: identificados / íntegros)', '',
           '| Formato | Variante | n | ' + ' | '.join(METODOS) + ' |', '|---|---|---:|' + '---|' * len(METODOS)]
    for fmt in ('JPEG', 'PNG', 'PDF'):
        for v in a.variantes:
            g = [l for l in linhas if l['formato'] == fmt and l['variante'] == v]
            if not g:
                continue
            celulas = []
            for m in METODOS:
                ident = sum(l['%s_mp3' % m] == 'True' for l in g)
                integ = sum(l['%s_integro' % m] == 'True' for l in g)
                celulas.append('%d / %d' % (ident, integ) if m in RECUPERAM and any(map(tem_mp3, g)) else '%d' % ident)
            md.append('| %s | %s | %d | %s |' % (fmt, v, len(g), ' | '.join(celulas)))
    md.append('')

    md += ['### 5. Casos em que os métodos divergem do esperado', '']
    for l in linhas:
        erros = []
        for m in METODOS:
            if (l['%s_mp3' % m] == 'True') != tem_mp3(l):
                erros.append('%s (mp3=%s)' % (m, l['%s_mp3' % m]))
            if m in DETECTAM_ANEXO and (l['%s_excedente' % m] == 'True') != tem_anexo(l):
                erros.append('%s (dado oculto=%s)' % (m, l['%s_excedente' % m]))
            if tem_mp3(l) and m in RECUPERAM and l['%s_integro' % m] != 'True':
                erros.append('%s (recuperação não íntegra)' % m)
        if erros:
            md.append('- **%s**: %s' % (l['id'], '; '.join(erros)))
    md.append('')

    with open(os.path.join(pasta, 'metricas.md'), 'w') as f:
        f.write('\n'.join(md))
    print('\n'.join(md))


if __name__ == '__main__':
    main()
