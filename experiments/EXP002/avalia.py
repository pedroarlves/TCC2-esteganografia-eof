#!/usr/bin/env python3
"""EXP002 - compara metodos de deteccao, identificacao e recuperacao de MP3 anexado.

Metodos:
  file        identificacao pelo comando file (libmagic)
  entropia    tools/professor/entropia.py (assinaturas em qualquer posicao + entropia > 7,5)
  binwalk     varredura de assinaturas (binwalk); recuperacao a partir da 1a assinatura MP3
  ingenuo     corta no PRIMEIRO marcador de fim (FF D9 / IEND / %%EOF)
  estrutural  analyzer/src/analisador.py (fim logico interpretando a estrutura do formato)

Verdade de referencia: manifests/corpus.csv (variantes clean, mp3_short, mp3_long, non_mp3).
Saidas (nesta pasta): resultados.csv, metricas.md
Uso (na raiz do projeto): python3 experiments/EXP002/avalia.py
"""
import csv
import hashlib
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'analyzer', 'src'))
import analisador  # noqa: E402

PASTA = os.path.join(RAIZ, 'experiments', 'EXP002')
VARIANTES = ('clean', 'mp3_short', 'mp3_long', 'non_mp3')
MARCADOR = {'JPEG': (b'\xff\xd9', 2), 'PNG': (b'IEND', 8), 'PDF': (b'%%EOF', 5)}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def le_manifestos():
    with open(os.path.join(RAIZ, 'manifests', 'hashes.csv'), newline='') as f:
        hashes = {l['arquivo']: l['sha256'] for l in csv.DictReader(f)}
    amostras = []
    with open(os.path.join(RAIZ, 'manifests', 'corpus.csv'), newline='') as f:
        for l in csv.DictReader(f):
            if l['variante'] not in VARIANTES:
                continue
            m = re.search(r'payload: (\S+?);', l['observacoes'])
            payload = m.group(1) if m and m.group(1) != 'nenhum' else None
            l['payload'] = payload
            l['sha256_payload'] = hashes.get(payload) if payload else None
            amostras.append(l)
    return amostras


def metodo_file(caminho):
    saida = subprocess.run(['file', '-b', caminho], capture_output=True, text=True).stdout.strip()
    return {'saida': saida, 'excedente': None,
            'mp3': bool(re.search(r'MP3|MPEG|ID3|[Aa]udio', saida)), 'recuperado': None}


def metodo_entropia(caminho):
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
    return {'saida': 'fim=%d excedente=%d' % (fim, len(excedente)), 'excedente': len(excedente) > 0,
            'mp3': b'ID3' in excedente, 'recuperado': excedente or None}


def metodo_estrutural(caminho):
    r, dados = analisador.analisa(caminho)
    if r['erro']:
        return {'saida': 'erro: ' + r['erro'], 'excedente': False, 'mp3': False, 'recuperado': None}
    return {'saida': 'fim=%d excedente=%d %s' % (r['fim_logico'], r['excedente'], r['detalhes']),
            'excedente': r['excedente'] > 0, 'mp3': r['mp3'],
            'recuperado': dados[r['fim_logico']:] if r['mp3'] else None}


METODOS = ('file', 'entropia', 'binwalk', 'ingenuo', 'estrutural')


def avalia_amostra(a):
    caminho = os.path.join(RAIZ, a['arquivo'])
    with open(caminho, 'rb') as f:
        dados = f.read()
    res = {
        'file': metodo_file(caminho),
        'entropia': metodo_entropia(caminho),
        'binwalk': metodo_binwalk(caminho, dados),
        'ingenuo': metodo_ingenuo(a['formato'], dados),
        'estrutural': metodo_estrutural(caminho),
    }
    for r in res.values():
        rec = r.pop('recuperado')
        r['sha256_recuperado'] = sha(rec) if rec else ''
        # recuperacao integra so se aplica as amostras com MP3 anexado
        r['integro'] = (a['variante'] in ('mp3_short', 'mp3_long') and bool(rec)
                        and sha(rec) == a['sha256_payload'])
    return res


def conta(linhas, metodo, campo, positivo):
    """Matriz de confusao: positivo(linha) -> verdade; linha[metodo_campo] -> previsao."""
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
    amostras = le_manifestos()
    linhas = []
    for a in amostras:
        res = avalia_amostra(a)
        l = {k: a[k] for k in ('id', 'formato', 'variante', 'arquivo', 'tamanho_bytes', 'excedente_esperado')
             if k in a}
        l['excedente_esperado'] = a['bytes_excedentes']
        l['payload'] = a['payload'] or ''
        for m in METODOS:
            for k, v in res[m].items():
                l['%s_%s' % (m, k)] = str(v)
        linhas.append(l)
        print('%-20s %s' % (a['id'], ' '.join('%s:%s/%s/%s' % (
            m, res[m]['excedente'], res[m]['mp3'], res[m]['integro']) for m in METODOS)))

    with open(os.path.join(PASTA, 'resultados.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)

    tem_anexo = lambda l: l['variante'] != 'clean'
    tem_mp3 = lambda l: l['variante'] in ('mp3_short', 'mp3_long')
    md = ['# EXP002 — métricas', '',
          'Amostras: %d (%d com anexo: %d MP3 + %d não-MP3; %d sem anexo).' % (
              len(linhas), sum(map(tem_anexo, linhas)), sum(map(tem_mp3, linhas)),
              sum(l['variante'] == 'non_mp3' for l in linhas), sum(l['variante'] == 'clean' for l in linhas)), '']
    md += tabela_confusao(linhas, ('entropia', 'ingenuo', 'estrutural'), 'excedente', tem_anexo,
                          '1. Detecção de dado anexado (positivo = mp3_short, mp3_long, non_mp3)')
    md += tabela_confusao(linhas, METODOS, 'mp3', tem_mp3,
                          '2. Identificação de MP3 (positivo = mp3_short, mp3_long)')

    md += ['### 3. Recuperação íntegra do MP3 (SHA-256 igual à referência)', '',
           '| Método | Íntegros / amostras MP3 | Taxa |', '|---|---:|---:|']
    mp3 = [l for l in linhas if tem_mp3(l)]
    for m in ('binwalk', 'ingenuo', 'estrutural'):
        ok = sum(l['%s_integro' % m] == 'True' for l in mp3)
        md.append('| %s | %d / %d | %s |' % (m, ok, len(mp3), pct(ok, len(mp3))))
    md.append('')

    md += ['### 4. Por formato e variante (identificação de MP3 / recuperação íntegra)', '',
           '| Formato | Variante | n | ' + ' | '.join(METODOS) + ' |', '|---|---|---:|' + '---|' * len(METODOS)]
    for fmt in ('JPEG', 'PNG', 'PDF'):
        for v in VARIANTES:
            g = [l for l in linhas if l['formato'] == fmt and l['variante'] == v]
            celulas = []
            for m in METODOS:
                ident = sum(l['%s_mp3' % m] == 'True' for l in g)
                integ = sum(l['%s_integro' % m] == 'True' for l in g)
                celulas.append('%d / %d' % (ident, integ) if m in ('binwalk', 'ingenuo', 'estrutural') else '%d' % ident)
            md.append('| %s | %s | %d | %s |' % (fmt, v, len(g), ' | '.join(celulas)))
    md.append('')

    md += ['### 5. Casos em que os métodos divergem do esperado', '']
    for l in linhas:
        erros = []
        for m in METODOS:
            if (l['%s_mp3' % m] == 'True') != tem_mp3(l):
                erros.append('%s (mp3=%s)' % (m, l['%s_mp3' % m]))
            if m in ('entropia', 'ingenuo', 'estrutural') and (l['%s_excedente' % m] == 'True') != tem_anexo(l):
                erros.append('%s (excedente=%s)' % (m, l['%s_excedente' % m]))
            if tem_mp3(l) and m in ('binwalk', 'ingenuo', 'estrutural') and l['%s_integro' % m] != 'True':
                erros.append('%s (recuperação não íntegra)' % m)
        if erros:
            md.append('- **%s**: %s' % (l['id'], '; '.join(erros)))
    md.append('')

    with open(os.path.join(PASTA, 'metricas.md'), 'w') as f:
        f.write('\n'.join(md))
    print('\n'.join(md))


if __name__ == '__main__':
    main()
