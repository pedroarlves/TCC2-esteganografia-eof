#!/usr/bin/env python3
"""gera_fichas.py - fichas de exame das variantes da matriz principal.

Para cada amostra (variantes clean, mp3_short, mp3_long e non_mp3):
  1. EXAME (sem consultar a verdade de referencia):
     SHA-256 antes do exame, tipo e tamanho, fim logico, regioes fora da estrutura,
     classificacao preliminar, evidencias de audio (ID3, quadros MPEG e ffprobe sobre o
     trecho recuperado), SHA-256 do trecho excedente e do audio recuperado, SHA-256 depois
     do exame (o arquivo nao pode ter sido alterado);
  2. CONFERENCIA (depois do exame): comparacao com a condicao esperada e com o SHA-256
     do payload registrados em manifests/.
O audio recuperado e gravado em exames/recuperados/<ID>.mp3 (somente leitura).

Uso (na raiz do projeto): python3 tools/custom/gera_fichas.py
Saidas: exames/fichas/<ID>.md, exames/fichas.csv, exames/recuperados/, exames/gera_fichas.log
"""
import csv
import datetime
import hashlib
import importlib.util
import os
import platform
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SAIDA = os.path.join(RAIZ, 'exames')
VARIANTES = ('clean', 'mp3_short', 'mp3_long', 'non_mp3')
CAMINHO_ANALISADOR = os.path.join(RAIZ, 'analyzer', 'src', 'analisador.py')

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('analisador', CAMINHO_ANALISADOR)
analisador = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analisador)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_arquivo(caminho):
    with open(caminho, 'rb') as f:
        return sha_bytes(f.read())


def roda(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors='replace').stdout.strip()


def ffprobe(caminho):
    saida = roda(['ffprobe', '-v', 'error', '-show_entries',
                  'format=format_name,duration,bit_rate:stream=codec_name,sample_rate,channels',
                  '-of', 'default=nw=1', caminho])
    return dict(l.split('=', 1) for l in saida.splitlines() if '=' in l)


def versoes():
    return {
        'analisador': 'analyzer/src/analisador.py, versão %s, SHA-256 %s' % (
            analisador.VERSAO, sha_arquivo(CAMINHO_ANALISADOR)[:16]),
        'python': 'Python %s' % platform.python_version(),
        'ffprobe': roda(['ffprobe', '-version']).splitlines()[0],
        'file': roda(['file', '--version']).splitlines()[0],
    }


def classifica(r):
    if r['erro']:
        return 'Estrutura não interpretada (%s)' % r['erro']
    if not r['regioes']:
        return 'Sem dados após o fim lógico'
    if r['mp3']:
        return 'Dados após o fim lógico: áudio MP3 confirmado'
    return 'Dados após o fim lógico: não identificados como MP3'


def main():
    pasta_fichas = os.path.join(SAIDA, 'fichas')
    pasta_rec = os.path.join(SAIDA, 'recuperados')
    if os.path.exists(pasta_fichas) and os.listdir(pasta_fichas):
        sys.exit('exames/fichas já existe; apague-a para gerar novamente.')
    os.makedirs(pasta_fichas, exist_ok=True)
    os.makedirs(pasta_rec, exist_ok=True)

    with open(os.path.join(RAIZ, 'manifests', 'corpus.csv'), newline='') as f:
        corpus = list(csv.DictReader(f))
    with open(os.path.join(RAIZ, 'manifests', 'hashes.csv'), newline='') as f:
        hashes = {l['arquivo']: l['sha256'] for l in csv.DictReader(f)}
    amostras = sorted((l for l in corpus if l['variante'] in VARIANTES), key=lambda l: l['id'])
    ver = versoes()
    linhas = []

    for a in amostras:
        caminho = os.path.join(RAIZ, a['arquivo'])
        quando = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')

        # ---------------- 1. EXAME (sem consultar o manifesto)
        h_antes = sha_arquivo(caminho)
        tipo_file = roda(['file', '-b', caminho])
        r, dados = analisador.analisa(caminho)
        classe = classifica(r)
        regioes = r['regioes']
        h_excedente = sha_bytes(b''.join(dados[g['inicio']:g['fim']] for g in regioes)) if regioes else ''
        recuperado, h_rec, probe = '', '', {}
        if r['mp3_intervalo']:
            ini, fim = r['mp3_intervalo']
            recuperado = os.path.join(pasta_rec, a['id'] + '.mp3')
            with open(recuperado, 'xb') as f:
                f.write(dados[ini:fim])
            os.chmod(recuperado, 0o444)
            h_rec = sha_arquivo(recuperado)
            probe = ffprobe(recuperado)
        h_depois = sha_arquivo(caminho)

        # ---------------- 2. CONFERÊNCIA (verdade de referência)
        cond = a['condicao_esperada']
        payload = a['observacoes'].split('payload: ')[1].split(';')[0] if 'payload: ' in a['observacoes'] else 'nenhum'
        h_payload = hashes.get(payload, '')
        esperado_mp3 = cond == 'mp3_anexado'
        esperado_dado = cond in ('mp3_anexado', 'excedente_nao_mp3')
        acerto_dado = bool(regioes) == esperado_dado
        acerto_mp3 = r['mp3'] == esperado_mp3
        integro = (h_rec == h_payload) if esperado_mp3 else None
        probe_ref = ffprobe(os.path.join(RAIZ, payload)) if esperado_mp3 else {}

        l = {
            'id': a['id'], 'formato': r['formato'], 'variante': a['variante'], 'arquivo': a['arquivo'],
            'tamanho': r['tamanho'], 'sha256': h_antes, 'integro_apos_exame': h_antes == h_depois,
            'fim_logico': r['fim_logico'], 'bytes_fora_da_estrutura': r['excedente'],
            'classificacao': classe, 'sha256_excedente': h_excedente,
            'mp3_inicio': r['mp3_intervalo'][0] if r['mp3_intervalo'] else '',
            'mp3_fim': r['mp3_intervalo'][1] if r['mp3_intervalo'] else '',
            'sha256_audio_recuperado': h_rec, 'duracao_recuperado_s': probe.get('duration', ''),
            'condicao_esperada': cond, 'acerto_dado': acerto_dado, 'acerto_mp3': acerto_mp3,
            'recuperacao_integra': '' if integro is None else integro, 'data_exame': quando,
        }
        linhas.append(l)

        if regioes:
            reg_txt = '\n'.join('| %s | %d | %d | %d | %s | %d | %s |' % (
                g['origem'], g['inicio'], g['fim'], g['tamanho'], 'sim' if g['id3v2'] else 'não',
                g['quadros'], 'sim' if g['mp3'] else 'não') for g in regioes)
            reg_tab = ('| Origem | Início | Fim | Bytes | ID3v2 | Quadros MPEG | MP3 |\n'
                       '|---|---:|---:|---:|---|---:|---|\n' + reg_txt)
        else:
            reg_tab = 'Nenhuma região fora da estrutura do formato.'
        audio_txt = ('- Trecho recuperado: offsets %d a %d (%d bytes), gravado em `%s`.\n'
                     '- SHA-256 do áudio recuperado: `%s`\n'
                     '- ffprobe: formato %s, codec %s, %s Hz, %s canal(is), %s bit/s, duração %s s.' % (
                         l['mp3_inicio'], l['mp3_fim'] - 1, l['mp3_fim'] - l['mp3_inicio'],
                         os.path.relpath(recuperado, RAIZ), h_rec, probe.get('format_name', '?'),
                         probe.get('codec_name', '?'), probe.get('sample_rate', '?'),
                         probe.get('channels', '?'), probe.get('bit_rate', '?'), probe.get('duration', '?'))
                     if recuperado else '- Nenhum áudio MP3 identificado.')
        if esperado_mp3:
            conf_rec = ('%s (referência `%s`, SHA-256 `%s`, duração %s s)' % (
                'íntegra: SHA-256 idêntico' if integro else 'NÃO íntegra: SHA-256 diferente',
                payload, h_payload, probe_ref.get('duration', '?')))
        else:
            conf_rec = 'não se aplica (amostra sem MP3)'

        ficha = f'''# Ficha de exame — {a['id']}

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `{a['arquivo']}` |
| Data e hora do exame | {quando} |
| SHA-256 antes do exame | `{h_antes}` |
| SHA-256 depois do exame | `{h_depois}` ({'inalterado' if h_antes == h_depois else 'ALTERADO'}) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | {r['formato']} |
| Tipo segundo `file` | {tipo_file} |
| Tamanho | {r['tamanho']} bytes |
| Posição do fim lógico | {r['fim_logico']} |
| Detalhes da estrutura | {r['detalhes'] and {k: v for k, v in r['detalhes'].items() if k != 'mp3'}} |
| Bytes fora da estrutura | {r['excedente']} |
| SHA-256 do trecho excedente | {('`' + h_excedente + '`') if h_excedente else '—'} |
| **Classificação preliminar** | **{classe}** |

### Regiões fora da estrutura
{reg_tab}

### Evidências de áudio
{audio_txt}

## 3. Conferência com a verdade de referência (após o exame)
| Campo | Valor |
|---|---|
| Condição esperada (`manifests/corpus.csv`) | {cond} |
| Payload registrado | `{payload}` |
| Presença de dado fora da estrutura | {'correta' if acerto_dado else 'INCORRETA'} |
| Identificação de MP3 | {'correta' if acerto_mp3 else 'INCORRETA'} |
| Recuperação | {conf_rec} |

## 4. Ferramentas e versões
- {ver['analisador']}
- {ver['python']}
- {ver['ffprobe']}
- {ver['file']}
- SHA-256: biblioteca `hashlib` do Python

## 5. Observação
A existência de dados após o fim lógico não indica, por si, autoria, intenção ou ação anti-forense.
'''
        with open(os.path.join(pasta_fichas, a['id'] + '.md'), 'x') as f:
            f.write(ficha)
        print('%-20s %-55s dado=%s mp3=%s integro=%s' % (a['id'], classe, acerto_dado, acerto_mp3, l['recuperacao_integra']))

    with open(os.path.join(SAIDA, 'fichas.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)
    n_mp3 = sum(1 for l in linhas if l['condicao_esperada'] == 'mp3_anexado')
    print('fichas: %d | dado correto: %d | MP3 correto: %d | recuperação íntegra: %d/%d | arquivos inalterados: %d' % (
        len(linhas), sum(l['acerto_dado'] for l in linhas), sum(l['acerto_mp3'] for l in linhas),
        sum(1 for l in linhas if l['recuperacao_integra'] is True), n_mp3,
        sum(l['integro_apos_exame'] for l in linhas)))


if __name__ == '__main__':
    main()
