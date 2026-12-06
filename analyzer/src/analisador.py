#!/usr/bin/env python3
"""Analisador estrutural de dados ocultos apos o fim logico de arquivos JPEG, PNG e PDF.

Versao 2.

Para cada arquivo:
  1. identifica o formato pela assinatura inicial;
  2. determina o fim logico interpretando a estrutura do formato
     (JPEG: segmentos ate o EOI, incluindo imagens MPF; PNG: chunks com CRC ate o IEND;
     PDF: ultimo %%EOF precedido de um startxref que aponta para uma xref valida);
  3. localiza as regioes que nao pertencem a estrutura:
       - excedente apos o fim logico;
       - lacunas entre a imagem principal e as imagens MPF (JPEG);
       - lacunas entre revisoes incrementais (PDF);
  4. verifica se cada regiao comeca com um MP3 (cabecalho ID3v2 e/ou quadros MPEG
     Layer III consecutivos) e delimita o MP3 percorrendo os quadros;
  5. opcionalmente extrai o primeiro MP3 encontrado e informa o SHA-256.

Uso: python3 analisador.py ARQUIVO [--extrair SAIDA]
"""
import argparse
import hashlib
import re
import struct
import sys
import zlib

VERSAO = 2


class ErroEstrutura(Exception):
    pass


def identifica_formato(dados):
    if dados.startswith(b'\xff\xd8\xff'):
        return 'JPEG'
    if dados.startswith(b'\x89PNG\r\n\x1a\n'):
        return 'PNG'
    if b'%PDF-' in dados[:1024]:
        return 'PDF'
    return None


# ---------------------------------------------------------------- JPEG

def _percorre_jpeg(dados, inicio):
    """Percorre os segmentos de um JPEG que comeca em `inicio`.

    Retorna (posicao apos o EOI, inicio do cabecalho TIFF do segmento MPF ou None).
    """
    if dados[inicio:inicio + 2] != b'\xff\xd8':
        raise ErroEstrutura('SOI ausente no offset %d' % inicio)
    n = len(dados)
    i = inicio + 2
    tiff_mpf = None
    while i < n:
        if dados[i] != 0xFF:
            raise ErroEstrutura('marcador esperado no offset %d' % i)
        while i < n and dados[i] == 0xFF:  # bytes de preenchimento
            i += 1
        if i >= n:
            break
        marcador = dados[i]
        i += 1
        if marcador == 0xD9:  # EOI
            return i, tiff_mpf
        if marcador == 0x01 or 0xD0 <= marcador <= 0xD7:  # marcadores sem comprimento
            continue
        if i + 2 > n:
            break
        comprimento = struct.unpack('>H', dados[i:i + 2])[0]
        if marcador == 0xE2 and dados[i + 2:i + 6] == b'MPF\x00':
            tiff_mpf = i + 6
        i += comprimento
        if marcador == 0xDA:  # SOS: dados codificados ate o proximo marcador real
            while True:
                i = dados.find(b'\xff', i)
                if i < 0 or i + 1 >= n:
                    raise ErroEstrutura('dados da varredura sem marcador final')
                seguinte = dados[i + 1]
                if seguinte == 0x00 or 0xD0 <= seguinte <= 0xD7:
                    i += 2
                    continue
                break
    raise ErroEstrutura('EOI nao encontrado')


def _imagens_mpf(dados, tiff):
    """Le o indice MP (CIPA DC-007) e retorna [(inicio, tamanho)] das imagens secundarias."""
    ordem = dados[tiff:tiff + 2]
    if ordem == b'II':
        fmt = '<'
    elif ordem == b'MM':
        fmt = '>'
    else:
        raise ErroEstrutura('cabecalho MPF invalido')
    ifd = tiff + struct.unpack(fmt + 'I', dados[tiff + 4:tiff + 8])[0]
    quantidade = struct.unpack(fmt + 'H', dados[ifd:ifd + 2])[0]
    imagens = []
    for k in range(quantidade):
        e = ifd + 2 + 12 * k
        tag, _tipo, contagem, valor = struct.unpack(fmt + 'HHII', dados[e:e + 12])
        if tag != 0xB002:  # MPEntry
            continue
        for j in range(contagem // 16):
            p = tiff + valor + 16 * j
            _atributo, tamanho, deslocamento = struct.unpack(fmt + 'III', dados[p:p + 12])
            if deslocamento:  # 0 = imagem principal
                imagens.append((tiff + deslocamento, tamanho))
    return sorted(imagens)


def fim_jpeg(dados):
    fim_principal, tiff = _percorre_jpeg(dados, 0)
    fim = fim_principal
    lacunas = []
    detalhes = {'eoi_principal': fim_principal, 'imagens_mpf': 0}
    if tiff is not None:
        for inicio, tamanho in _imagens_mpf(dados, tiff):
            if inicio < fim or dados[inicio:inicio + 2] != b'\xff\xd8':
                detalhes['mpf_invalidas'] = detalhes.get('mpf_invalidas', 0) + 1
                continue
            try:
                fim_img, _ = _percorre_jpeg(dados, inicio)
            except (ErroEstrutura, IndexError):
                fim_img = inicio + tamanho
            if inicio > fim:
                lacunas.append((fim, inicio, 'lacuna_antes_imagem_mpf'))
            fim = fim_img
            detalhes['imagens_mpf'] += 1
    return fim, lacunas, detalhes


# ---------------------------------------------------------------- PNG

def fim_png(dados):
    i = 8
    chunks = 0
    while i + 12 <= len(dados):
        comprimento = struct.unpack('>I', dados[i:i + 4])[0]
        tipo = dados[i + 4:i + 8]
        fim_chunk = i + 12 + comprimento
        if fim_chunk > len(dados):
            raise ErroEstrutura('chunk %r truncado no offset %d' % (tipo, i))
        crc = struct.unpack('>I', dados[fim_chunk - 4:fim_chunk])[0]
        if zlib.crc32(dados[i + 4:fim_chunk - 4]) & 0xFFFFFFFF != crc:
            raise ErroEstrutura('CRC invalido no chunk %r no offset %d' % (tipo, i))
        chunks += 1
        i = fim_chunk
        if tipo == b'IEND':
            return i, [], {'chunks': chunks}
    raise ErroEstrutura('IEND nao encontrado')


# ---------------------------------------------------------------- PDF

def _desfaz_preditor_png(dados, colunas):
    """Desfaz o preditor PNG (/Predictor >= 10) de um fluxo xref."""
    largura = colunas + 1
    saida = bytearray()
    anterior = bytearray(colunas)
    for k in range(0, len(dados) - largura + 1, largura):
        tipo, linha = dados[k], bytearray(dados[k + 1:k + largura])
        for x in range(colunas):
            a = linha[x - 1] if x else 0
            b = anterior[x]
            c = anterior[x - 1] if x else 0
            if tipo == 1:
                linha[x] = (linha[x] + a) & 0xFF
            elif tipo == 2:
                linha[x] = (linha[x] + b) & 0xFF
            elif tipo == 3:
                linha[x] = (linha[x] + (a + b) // 2) & 0xFF
            elif tipo == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                linha[x] = (linha[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 0xFF
        saida += linha
        anterior = linha
    return bytes(saida)


def _offsets_da_xref(dados, xref):
    """Offsets dos objetos registrados na secao xref (tabela ou fluxo) iniciada em `xref`."""
    if dados.startswith(b'xref', xref):
        fim = dados.find(b'trailer', xref)
        return [int(m.group(1)) for m in re.finditer(rb'(\d{10}) \d{5} n', dados[xref:fim])]
    cab = re.match(rb'\d+\s+\d+\s+obj\s*<<(.*?)>>\s*stream\r?\n', dados[xref:xref + 4096], re.S)
    if not cab:
        raise ErroEstrutura('xref invalida no offset %d' % xref)
    dic = cab.group(1)
    w = [int(x) for x in re.search(rb'/W\s*\[\s*([\d\s]+)\]', dic).group(1).split()]
    comprimento = int(re.search(rb'/Length\s+(\d+)', dic).group(1))
    inicio = xref + cab.end()
    fluxo = dados[inicio:inicio + comprimento]
    if b'/FlateDecode' in dic:
        fluxo = zlib.decompress(fluxo)
    preditor = re.search(rb'/Predictor\s+(\d+)', dic)
    if preditor and int(preditor.group(1)) >= 10:
        colunas = re.search(rb'/Columns\s+(\d+)', dic)
        fluxo = _desfaz_preditor_png(fluxo, int(colunas.group(1)) if colunas else sum(w))
    offsets = [xref]
    passo = sum(w)
    for k in range(0, len(fluxo) - passo + 1, passo):
        campos, p = [], k
        for largura in w:
            campos.append(int.from_bytes(fluxo[p:p + largura], 'big') if largura else 1)
            p += largura
        if campos[0] == 1:
            offsets.append(campos[1])
    return offsets


def fim_pdf(dados):
    revisoes = []  # (xref, fim da revisao)
    for m in re.finditer(rb'%%EOF', dados):
        p = m.start()
        anterior = re.search(rb'startxref\s+(\d+)\s*$', dados[max(0, p - 64):p])
        if not anterior:
            continue
        xref = int(anterior.group(1))
        alvo = dados[xref:xref + 32]
        if not (alvo.startswith(b'xref') or re.match(rb'\d+\s+\d+\s+obj', alvo)):
            continue
        fim = p + 5
        for eol in (b'\r\n', b'\n', b'\r'):
            if dados.startswith(eol, fim):
                fim += len(eol)
                break
        revisoes.append((xref, fim))
    if not revisoes:
        raise ErroEstrutura('nenhum %%EOF precedido de startxref valido')

    # lacuna: bytes entre o fim de uma revisao e o primeiro objeto da revisao seguinte
    lacunas = []
    for (_, fim_anterior), (xref, _) in zip(revisoes, revisoes[1:]):
        try:
            seguintes = [o for o in _offsets_da_xref(dados, xref) if o >= fim_anterior]
        except (ErroEstrutura, AttributeError, ValueError, zlib.error):
            continue
        if not seguintes:
            continue
        inicio_revisao = min(seguintes)
        if dados[fim_anterior:inicio_revisao].strip(b' \t\r\n\f\x00'):
            lacunas.append((fim_anterior, inicio_revisao, 'lacuna_entre_revisoes'))
    return revisoes[-1][1], lacunas, {'revisoes': len(revisoes)}


FIM_LOGICO = {'JPEG': fim_jpeg, 'PNG': fim_png, 'PDF': fim_pdf}


# ---------------------------------------------------------------- MP3

_TAXAS = {
    'v1': [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0],
    'v2': [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0],
}
_AMOSTRAGEM = {3: (44100, 48000, 32000), 2: (22050, 24000, 16000), 0: (11025, 12000, 8000)}


def tamanho_quadro_mp3(dados, i, limite=None):
    """Tamanho do quadro MPEG Layer III que comeca em i, ou 0 se nao houver cabecalho valido."""
    limite = len(dados) if limite is None else limite
    if i + 4 > limite:
        return 0
    h = struct.unpack('>I', dados[i:i + 4])[0]
    versao = (h >> 19) & 3
    camada = (h >> 17) & 3
    taxa = (h >> 12) & 0xF
    amostragem = (h >> 10) & 3
    preenchimento = (h >> 9) & 1
    if (h >> 21) != 0x7FF or versao == 1 or camada != 1 or taxa in (0, 15) or amostragem == 3:
        return 0
    kbps = _TAXAS['v1' if versao == 3 else 'v2'][taxa]
    fs = _AMOSTRAGEM[versao][amostragem]
    t = (144 if versao == 3 else 72) * kbps * 1000 // fs + preenchimento
    return t if i + t <= limite else 0


def delimita_mp3(dados, inicio, limite=None, quadros_minimos=3):
    """Valida um MP3 em `inicio` e retorna (fim do MP3 ou None, detalhes).

    Aceita um cabecalho ID3v2 opcional seguido de quadros consecutivos; exige pelo menos
    `quadros_minimos` quadros e inclui uma tag ID3v1 (128 bytes) final, se houver.
    """
    limite = len(dados) if limite is None else limite
    i = inicio
    id3 = False
    if dados.startswith(b'ID3', i) and i + 10 <= limite:
        tamanho = dados[i + 6:i + 10]
        if any(b & 0x80 for b in tamanho):
            return None, {'id3v2': False, 'quadros': 0}
        tam = (tamanho[0] << 21) | (tamanho[1] << 14) | (tamanho[2] << 7) | tamanho[3]
        i += 10 + tam + (10 if dados[i + 5] & 0x10 else 0)
        id3 = True
    quadros = 0
    while True:
        t = tamanho_quadro_mp3(dados, i, limite)
        if t <= 4:
            break
        i += t
        quadros += 1
    if quadros < quadros_minimos:
        return None, {'id3v2': id3, 'quadros': quadros}
    if dados.startswith(b'TAG', i) and i + 128 <= limite:
        i += 128
    return i, {'id3v2': id3, 'quadros': quadros}


# ---------------------------------------------------------------- analise

def analisa(caminho):
    with open(caminho, 'rb') as f:
        dados = f.read()
    r = {'arquivo': caminho, 'versao': VERSAO, 'tamanho': len(dados),
         'formato': identifica_formato(dados), 'fim_logico': None, 'excedente': None,
         'regioes': [], 'mp3': False, 'mp3_intervalo': None, 'sha256_mp3': None,
         'detalhes': {}, 'erro': None}
    if r['formato'] is None:
        r['erro'] = 'formato nao suportado'
        return r, dados
    try:
        fim, lacunas, detalhes = FIM_LOGICO[r['formato']](dados)
    except (ErroEstrutura, IndexError, struct.error) as e:
        r['erro'] = str(e)
        return r, dados
    r['fim_logico'] = fim
    r['detalhes'] = detalhes
    regioes = list(lacunas)
    if fim < len(dados):
        regioes.append((fim, len(dados), 'apos_fim_logico'))
    for inicio, final, origem in regioes:
        fim_mp3, info = delimita_mp3(dados, inicio, final)
        regiao = {'inicio': inicio, 'fim': final, 'tamanho': final - inicio, 'origem': origem,
                  'mp3': fim_mp3 is not None, 'mp3_fim': fim_mp3, 'quadros': info['quadros'],
                  'id3v2': info['id3v2']}
        r['regioes'].append(regiao)
        if fim_mp3 is not None and not r['mp3']:
            r['mp3'] = True
            r['mp3_intervalo'] = (inicio, fim_mp3)
            r['sha256_mp3'] = hashlib.sha256(dados[inicio:fim_mp3]).hexdigest()
    r['excedente'] = sum(g['tamanho'] for g in r['regioes'])
    return r, dados


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('arquivo')
    p.add_argument('--extrair', metavar='SAIDA', help='grava o primeiro MP3 encontrado neste arquivo')
    a = p.parse_args()
    r, dados = analisa(a.arquivo)
    for chave in ('arquivo', 'formato', 'tamanho', 'fim_logico', 'excedente', 'mp3',
                  'mp3_intervalo', 'sha256_mp3', 'detalhes', 'erro'):
        print('%-17s %s' % (chave + ':', r[chave]))
    for g in r['regioes']:
        print('%-17s %s %d..%d (%d bytes) mp3=%s quadros=%d id3v2=%s' % (
            'regiao:', g['origem'], g['inicio'], g['fim'], g['tamanho'], g['mp3'], g['quadros'], g['id3v2']))
    if a.extrair and r['mp3_intervalo']:
        inicio, fim = r['mp3_intervalo']
        with open(a.extrair, 'xb') as f:
            f.write(dados[inicio:fim])
        print('%-17s %s' % ('extraido:', a.extrair))
    return 1 if r['erro'] else 0


if __name__ == '__main__':
    sys.exit(main())
