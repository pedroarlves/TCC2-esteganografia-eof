#!/usr/bin/env python3
"""EXP003 - preservacao dos bytes no empacotamento/desempacotamento MIME (mensagens EML locais).

Para cada mensagem de corpus/eml/:
  1. extrai o anexo com o parser email do Python (tools/custom/extrai_eml.py);
  2. extrai o anexo de forma independente: awk (linhas base64 da parte anexada) + base64 -d;
  3. compara o SHA-256 dos dois extraidos com o do arquivo original (manifests/hashes.csv);
  4. analisa o extraido com o analisador estrutural e compara com a analise do original;
  5. verifica se o MP3 e visivel por assinatura na mensagem EML bruta (sem decodificar o MIME).

Uso (na raiz do projeto): python3 experiments/EXP003/executa.py
Saidas: extraidos/{python,base64}/, resultados.csv, metricas.md
"""
import csv
import glob
import hashlib
import importlib.util
import os
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PASTA = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('analisador', os.path.join(RAIZ, 'analyzer', 'src', 'analisador.py'))
analisador = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analisador)

AWK_BASE64 = r'''
B=$(grep -o 'boundary="[^"]*"' "$1" | head -1 | cut -d'"' -f2)
awk -v b="--$B" '
    /^Content-Disposition: attachment/ { cab = 1 }
    cab && /^$/ { corpo = 1; cab = 0; next }
    corpo && index($0, b) == 1 { corpo = 0 }
    corpo' "$1" | base64 -d > "$2"
'''


def sha_arquivo(caminho):
    with open(caminho, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def resumo(caminho):
    r, _ = analisador.analisa(caminho)
    return r['excedente'], r['mp3'], r['sha256_mp3']


def main():
    with open(os.path.join(RAIZ, 'manifests', 'corpus.csv'), newline='') as f:
        corpus = {l['id']: l for l in csv.DictReader(f)}
    os.makedirs(os.path.join(PASTA, 'extraidos', 'python'), exist_ok=True)
    os.makedirs(os.path.join(PASTA, 'extraidos', 'base64'), exist_ok=True)

    linhas = []
    for eml in sorted(glob.glob(os.path.join(RAIZ, 'corpus', 'eml', '*.eml'))):
        id_amostra = os.path.basename(eml)[:-4]
        amostra = corpus[id_amostra]
        original = os.path.join(RAIZ, amostra['arquivo'])
        nome = os.path.basename(original)

        saida = subprocess.run([sys.executable, os.path.join(RAIZ, 'tools', 'custom', 'extrai_eml.py'), eml,
                                os.path.join(PASTA, 'extraidos', 'python')],
                               capture_output=True, text=True, check=True).stdout.split('\t')
        tipo, codificacao = saida[1], saida[2]
        ext_python = os.path.join(PASTA, 'extraidos', 'python', nome)
        ext_base64 = os.path.join(PASTA, 'extraidos', 'base64', nome)
        subprocess.run(['bash', '-c', AWK_BASE64, '_', eml, ext_base64], check=True)
        for caminho in (ext_python, ext_base64):
            os.chmod(caminho, 0o444)

        with open(eml, 'rb') as f:
            bruto = f.read()
        assinatura = subprocess.run(
            [sys.executable, os.path.join(RAIZ, 'tools', 'professor', 'entropia.py'), eml],
            capture_output=True, text=True).stdout

        h_orig = amostra['sha256']
        a_orig = resumo(original)
        a_ext = resumo(ext_python)
        l = {
            'id': id_amostra, 'variante': amostra['variante'], 'condicao_esperada': amostra['condicao_esperada'],
            'eml': os.path.relpath(eml, RAIZ), 'tamanho_eml': len(bruto), 'tamanho_anexo': amostra['tamanho_bytes'],
            'tipo_mime': tipo, 'codificacao': codificacao,
            'sha256_original': h_orig,
            'sha256_extraido_python': sha_arquivo(ext_python),
            'sha256_extraido_base64': sha_arquivo(ext_base64),
            'integro_python': sha_arquivo(ext_python) == h_orig,
            'integro_base64': sha_arquivo(ext_base64) == h_orig,
            'analise_original': '%s/%s/%s' % a_orig,
            'analise_extraido': '%s/%s/%s' % a_ext,
            'analise_igual': a_orig == a_ext,
            'id3_no_eml_bruto': b'ID3' in bruto,
            'entropia_eml_mp3': 'Áudio MP3' in assinatura,
        }
        linhas.append(l)
        print('%-22s python=%s base64=%s analise_igual=%s id3_bruto=%s' % (
            id_amostra, l['integro_python'], l['integro_base64'], l['analise_igual'], l['id3_no_eml_bruto']))

    with open(os.path.join(PASTA, 'resultados.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)

    n = len(linhas)
    mp3 = [l for l in linhas if l['condicao_esperada'] == 'mp3_anexado']
    conta = lambda chave, grupo=linhas: sum(1 for l in grupo if l[chave])
    razao = sum(l['tamanho_eml'] for l in linhas) / sum(int(l['tamanho_anexo']) for l in linhas)
    md = ['# EXP003 — métricas', '',
          'Mensagens: %d (uma por amostra das variantes clean, mp3_short, mp3_long, non_mp3).' % n, '',
          '| Verificação | Resultado |', '|---|---:|',
          '| Anexo extraído (parser email) com SHA-256 igual ao original | %d / %d |' % (conta('integro_python'), n),
          '| Anexo extraído (awk + base64 -d) com SHA-256 igual ao original | %d / %d |' % (conta('integro_base64'), n),
          '| Análise estrutural do extraído igual à do original | %d / %d |' % (conta('analise_igual'), n),
          '| Tamanho médio da mensagem / tamanho do anexo | %.3f |' % razao, '',
          '### Busca de assinatura na mensagem EML bruta (sem decodificar o MIME)', '',
          'No base64, os bytes `ID3` viram `SUQz`, `lEMw` ou `JRDM`, conforme o alinhamento. Encontrar o texto',
          '`ID3` na mensagem bruta é coincidência do alfabeto base64, como mostram as mensagens sem MP3.', '',
          '| Grupo | `ID3` na mensagem bruta | `entropia.py` aponta MP3 |', '|---|---:|---:|']
    for rotulo, grupo in (('com MP3 (mp3_short, mp3_long)', mp3),
                          ('sem MP3 (clean, non_mp3)', [l for l in linhas if l not in mp3])):
        md.append('| %s | %d / %d | %d / %d |' % (rotulo, conta('id3_no_eml_bruto', grupo), len(grupo),
                                                 conta('entropia_eml_mp3', grupo), len(grupo)))
    md += ['',
          'Tipos MIME atribuídos: %s.' % ', '.join(sorted({l['tipo_mime'] for l in linhas})),
          'Codificação: %s.' % ', '.join(sorted({l['codificacao'] for l in linhas})), '']
    with open(os.path.join(PASTA, 'metricas.md'), 'w') as f:
        f.write('\n'.join(md))
    print('\n'.join(md))


if __name__ == '__main__':
    main()
