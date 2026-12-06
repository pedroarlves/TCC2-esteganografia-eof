#!/usr/bin/env python3
"""EXP004 - abertura em leitores, alertas de ferramentas de triagem e tempo de analise.

Para cada amostra gerada (corpus/generated):
  leitores (decodificam o conteudo): djpeg e ImageMagick (JPEG); ImageMagick (PNG);
      Ghostscript, pdftoppm e MuPDF/mutool (PDF) -> "abre" se terminam sem erro;
  triagem/validacao: jpeginfo -c, pngcheck, qpdf --check, exiftool -validate
      -> "alerta" se emitem aviso/erro; "cita excedente" se a mensagem fala de dados
         depois do fim (trailer, additional data, trailing, garbage...);
  "aviso novo": linha de aviso que NAO aparece na analise da variante clean do mesmo
      portador (separa o efeito do anexo de avisos que o portador ja tinha);
  tempo: analisador estrutural (versao 2) e binwalk, por arquivo.

Uso (na raiz do projeto): python3 experiments/EXP004/executa.py
Saidas: resultados.csv, metricas.md
"""
import csv
import importlib.util
import os
import re
import statistics
import subprocess
import sys
import tempfile
import time

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PASTA = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('analisador', os.path.join(RAIZ, 'analyzer', 'src', 'analisador.py'))
analisador = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analisador)

CITA_EXCEDENTE = re.compile(r'trailer data|trailing|additional data|garbage|extraneous|after (the )?(IEND|EOI|%%EOF)|beyond', re.I)
AVISO = re.compile(r'warn|error|invalid|corrupt|premature|repair|cannot', re.I)
# mensagens do ambiente, sem relacao com o arquivo analisado
IGNORAR = ('ICC support is not available',)


def linhas_de_aviso(arq, saida):
    linhas = set()
    for linha in saida.replace(arq, 'ARQUIVO').splitlines():
        linha = linha.strip()
        if AVISO.search(linha) and not any(i in linha for i in IGNORAR) and not linha.startswith('Validate'):
            linhas.add(linha)
    return linhas


def roda(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
    return p.returncode, (p.stdout + '\n' + p.stderr).strip()


def leitores(formato, arq, tmp):
    if formato == 'JPEG':
        return {'djpeg': ['djpeg', '-outfile', os.devnull, arq],
                'magick': ['magick', arq + '[0]', '-format', '%#', 'info:']}
    if formato == 'PNG':
        return {'magick': ['magick', arq, '-format', '%#', 'info:']}
    return {'gs': ['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-sDEVICE=nullpage', arq],
            'pdftoppm': ['pdftoppm', '-r', '20', '-f', '1', '-l', '1', '-png', arq, os.path.join(tmp, 'pg')],
            'mutool': ['mutool', 'draw', '-q', '-o', os.path.join(tmp, 'mu.png'), '-r', '20', arq, '1']}


def triagem(formato, arq):
    t = {'exiftool': ['exiftool', '-validate', '-warning', '-a', arq]}
    if formato == 'JPEG':
        t['jpeginfo'] = ['jpeginfo', '-c', arq]
    elif formato == 'PNG':
        t['pngcheck'] = ['pngcheck', arq]
    else:
        t['qpdf'] = ['qpdf', '--check', arq]
    return t


def alerta(nome, codigo, saida):
    if nome == 'exiftool':
        return bool(re.search(r'^Warning\s*:', saida, re.M))
    if nome == 'jpeginfo':
        return not saida.rstrip().endswith('OK')
    if nome == 'pngcheck':
        return codigo != 0 or 'ERROR' in saida
    if nome == 'qpdf':
        return codigo != 0
    return codigo != 0


def tempo(funcao, repeticoes=3):
    melhores = []
    for _ in range(repeticoes):
        t0 = time.perf_counter()
        funcao()
        melhores.append(time.perf_counter() - t0)
    return min(melhores)


def main():
    with open(os.path.join(RAIZ, 'manifests', 'corpus.csv'), newline='') as f:
        amostras = [l for l in csv.DictReader(f) if l['arquivo'].startswith('corpus/generated/')]
    amostras.sort(key=lambda a: a['variante'] != 'clean')  # limpos primeiro: referencia dos avisos
    referencia = {}
    linhas = []
    with tempfile.TemporaryDirectory() as tmp:
        for a in amostras:
            arq = os.path.join(RAIZ, a['arquivo'])
            portador = a['id'].split('_')[0]
            l = {'id': a['id'], 'formato': a['formato'], 'variante': a['variante'],
                 'condicao_esperada': a['condicao_esperada'], 'tamanho': a['tamanho_bytes']}
            for nome, cmd in leitores(a['formato'], arq, tmp).items():
                codigo, saida = roda(cmd)
                avisos = linhas_de_aviso(arq, saida)
                if a['variante'] == 'clean':
                    referencia[(portador, nome)] = avisos
                l['leitor_%s_abre' % nome] = codigo == 0
                l['leitor_%s_aviso' % nome] = bool(avisos)
                l['leitor_%s_aviso_novo' % nome] = bool(avisos - referencia[(portador, nome)])
                l['leitor_%s_saida' % nome] = saida[:300].replace('\n', ' | ')
            for nome, cmd in triagem(a['formato'], arq).items():
                codigo, saida = roda(cmd)
                avisos = linhas_de_aviso(arq, saida)
                if a['variante'] == 'clean':
                    referencia[(portador, nome)] = avisos
                l['triagem_%s_alerta' % nome] = alerta(nome, codigo, saida)
                l['triagem_%s_alerta_novo' % nome] = bool(avisos - referencia[(portador, nome)])
                l['triagem_%s_cita_excedente' % nome] = bool(CITA_EXCEDENTE.search(saida))
                l['triagem_%s_saida' % nome] = saida[:300].replace('\n', ' | ')
            l['tempo_analisador_s'] = '%.4f' % tempo(lambda: analisador.analisa(arq))
            l['tempo_binwalk_s'] = '%.4f' % tempo(lambda: roda(['binwalk', arq]), 1)
            linhas.append(l)
            print('%-30s %s' % (a['id'], ' '.join('%s=%s' % (k.split('_')[1], v) for k, v in l.items()
                                                  if k.endswith(('_abre', '_alerta')))))

    campos = []
    for l in linhas:
        campos += [k for k in l if k not in campos]
    with open(os.path.join(PASTA, 'resultados.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)

    def grupo(l):
        if l['condicao_esperada'] == 'mp3_anexado':
            return 'com MP3'
        if l['condicao_esperada'] == 'excedente_nao_mp3':
            return 'com não-MP3'
        return 'limpo'

    grupos = ('limpo', 'com MP3', 'com não-MP3')
    md = ['# EXP004 — métricas', '', 'Amostras: %d arquivos de corpus/generated/ (todas as variantes).' % len(linhas), '']
    for fmt in ('JPEG', 'PNG', 'PDF'):
        g_fmt = [l for l in linhas if l['formato'] == fmt]
        chaves_l = sorted({k for l in g_fmt for k in l if k.startswith('leitor_') and k.endswith('_abre')})
        chaves_t = sorted({k for l in g_fmt for k in l if k.startswith('triagem_') and k.endswith('_alerta')})
        md += ['### %s (n = %d)' % (fmt, len(g_fmt)), '',
               '| Ferramenta | Medida | ' + ' | '.join(grupos) + ' |', '|---|---|' + '---:|' * len(grupos)]
        for k in chaves_l:
            nome = k.split('_')[1]
            for medida, chave in (('abre', k), ('aviso novo (ausente no limpo)', k.replace('_abre', '_aviso_novo'))):
                cel = []
                for gr in grupos:
                    gg = [l for l in g_fmt if grupo(l) == gr]
                    cel.append('%d / %d' % (sum(1 for l in gg if l.get(chave)), len(gg)))
                md.append('| %s (leitor) | %s | %s |' % (nome, medida, ' | '.join(cel)))
        for k in chaves_t:
            nome = k.split('_')[1]
            for medida, chave in (('alerta (qualquer)', k), ('alerta novo (ausente no limpo)', k.replace('_alerta', '_alerta_novo')),
                                  ('cita dados após o fim', k.replace('_alerta', '_cita_excedente'))):
                cel = []
                for gr in grupos:
                    gg = [l for l in g_fmt if grupo(l) == gr]
                    cel.append('%d / %d' % (sum(1 for l in gg if l.get(chave)), len(gg)))
                md.append('| %s (triagem) | %s | %s |' % (nome, medida, ' | '.join(cel)))
        md.append('')

    md += ['### Tempo por arquivo (segundos)', '',
           '| Formato | n | Analisador estrutural: mediana | máximo | binwalk: mediana | máximo |', '|---|---:|---:|---:|---:|---:|']
    for fmt in ('JPEG', 'PNG', 'PDF'):
        a_ = [float(l['tempo_analisador_s']) for l in linhas if l['formato'] == fmt]
        b_ = [float(l['tempo_binwalk_s']) for l in linhas if l['formato'] == fmt]
        md.append('| %s | %d | %.4f | %.4f | %.4f | %.4f |' % (fmt, len(a_), statistics.median(a_), max(a_),
                                                             statistics.median(b_), max(b_)))
    md.append('')
    with open(os.path.join(PASTA, 'metricas.md'), 'w') as f:
        f.write('\n'.join(md))
    print('\n'.join(md))


if __name__ == '__main__':
    main()
