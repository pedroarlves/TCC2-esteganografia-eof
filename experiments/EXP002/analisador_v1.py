#!/usr/bin/env python3
"""Analisador estrutural de excedentes apos o fim logico de arquivos JPEG, PNG e PDF.

Para cada arquivo:
  1. identifica o formato pela assinatura inicial;
  2. determina o fim logico interpretando a estrutura do formato
     (JPEG: segmentos ate o EOI, incluindo imagens MPF; PNG: chunks com CRC ate o IEND;
     PDF: ultimo %%EOF precedido de um startxref que aponta para uma xref valida);
  3. mede o excedente (bytes apos o fim logico);
  4. verifica se o excedente comeca com um MP3 (cabecalho ID3v2 e quadros MPEG Layer III
     consecutivos);
  5. opcionalmente extrai o excedente e informa o SHA-256.

Uso: python3 analisador.py ARQUIVO [--extrair SAIDA]
"""
import argparse
import hashlib
import re
import struct
import sys
import zlib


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
    return imagens


def fim_jpeg(dados):
    fim_principal, tiff = _percorre_jpeg(dados, 0)
    fim = fim_principal
    detalhes = {'eoi_principal': fim_principal, 'imagens_mpf': 0}
    if tiff is not None:
        for inicio, tamanho in _imagens_mpf(dados, tiff):
            try:
                fim_img, _ = _percorre_jpeg(dados, inicio)
            except (ErroEstrutura, IndexError):
                fim_img = inicio + tamanho
            fim = max(fim, fim_img)
            detalhes['imagens_mpf'] += 1
    return fim, detalhes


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
            return i, {'chunks': chunks}
    raise ErroEstrutura('IEND nao encontrado')


# ---------------------------------------------------------------- PDF

def fim_pdf(dados):
    revisoes = 0
    fim = None
    for m in re.finditer(rb'%%EOF', dados):
        p = m.start()
        anterior = re.search(rb'startxref\s+(\d+)\s*$', dados[max(0, p - 64):p])
        if not anterior:
            continue
        xref = int(anterior.group(1))
        alvo = dados[xref:xref + 32]
        if not (alvo.startswith(b'xref') or re.match(rb'\d+\s+\d+\s+obj', alvo)):
            continue
        revisoes += 1
        fim = p + 5
        for eol in (b'\r\n', b'\n', b'\r'):
            if dados.startswith(eol, fim):
                fim += len(eol)
                break
    if fim is None:
        raise ErroEstrutura('nenhum %%EOF precedido de startxref valido')
    return fim, {'revisoes': revisoes}


FIM_LOGICO = {'JPEG': fim_jpeg, 'PNG': fim_png, 'PDF': fim_pdf}


# ---------------------------------------------------------------- MP3

_TAXAS = {
    'v1': [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0],
    'v2': [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0],
}
_AMOSTRAGEM = {3: (44100, 48000, 32000), 2: (22050, 24000, 16000), 0: (11025, 12000, 8000)}


def tamanho_quadro_mp3(dados, i):
    """Tamanho do quadro MPEG Layer III que comeca em i, ou 0 se nao houver cabecalho valido."""
    if i + 4 > len(dados):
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
    return (144 if versao == 3 else 72) * kbps * 1000 // fs + preenchimento


def valida_mp3(dados, inicio, quadros_minimos=3):
    i = inicio
    id3 = False
    if dados.startswith(b'ID3', i) and i + 10 <= len(dados):
        tamanho = dados[i + 6:i + 10]
        if any(b & 0x80 for b in tamanho):
            return False, {'id3v2': False, 'quadros': 0}
        tam = (tamanho[0] << 21) | (tamanho[1] << 14) | (tamanho[2] << 7) | tamanho[3]
        i += 10 + tam + (10 if dados[i + 5] & 0x10 else 0)
        id3 = True
    quadros = 0
    while quadros < quadros_minimos:
        t = tamanho_quadro_mp3(dados, i)
        if t <= 4:
            break
        i += t
        quadros += 1
    return quadros >= quadros_minimos, {'id3v2': id3, 'quadros': quadros}


# ---------------------------------------------------------------- analise

def analisa(caminho):
    with open(caminho, 'rb') as f:
        dados = f.read()
    r = {'arquivo': caminho, 'tamanho': len(dados), 'formato': identifica_formato(dados),
         'fim_logico': None, 'excedente': None, 'mp3': False, 'sha256_excedente': None,
         'detalhes': {}, 'erro': None}
    if r['formato'] is None:
        r['erro'] = 'formato nao suportado'
        return r, dados
    try:
        fim, detalhes = FIM_LOGICO[r['formato']](dados)
    except (ErroEstrutura, IndexError, struct.error) as e:
        r['erro'] = str(e)
        return r, dados
    r['fim_logico'] = fim
    r['excedente'] = len(dados) - fim
    r['detalhes'] = detalhes
    if r['excedente'] > 0:
        r['mp3'], r['detalhes']['mp3'] = valida_mp3(dados, fim)
        r['sha256_excedente'] = hashlib.sha256(dados[fim:]).hexdigest()
    return r, dados


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('arquivo')
    p.add_argument('--extrair', metavar='SAIDA', help='grava o excedente neste arquivo')
    a = p.parse_args()
    r, dados = analisa(a.arquivo)
    for chave in ('arquivo', 'formato', 'tamanho', 'fim_logico', 'excedente', 'mp3',
                  'sha256_excedente', 'detalhes', 'erro'):
        print('%-17s %s' % (chave + ':', r[chave]))
    if a.extrair and r['excedente']:
        with open(a.extrair, 'xb') as f:
            f.write(dados[r['fim_logico']:])
        print('%-17s %s' % ('extraido:', a.extrair))
    return 1 if r['erro'] else 0


if __name__ == '__main__':
    sys.exit(main())
