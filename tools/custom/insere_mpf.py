#!/usr/bin/env python3
"""insere_mpf.py - insere um arquivo entre a imagem principal e as imagens MPF de um JPEG.

O arquivo e gravado logo apos o EOI da imagem principal; as imagens secundarias
sao deslocadas e os seus offsets no indice MP (CIPA DC-007, tag 0xB002) sao
corrigidos, de modo que o JPEG continua estruturalmente valido.

Uso: python3 insere_mpf.py PORTADOR ESCONDIDO SAIDA
"""
import struct
import sys


def fim_imagem_principal(d):
    """Percorre os segmentos ate o EOI. Retorna (fim, inicio do TIFF do segmento MPF)."""
    i, tiff = 2, None
    while True:
        while d[i] == 0xFF:
            i += 1
        m = d[i]
        i += 1
        if m == 0xD9:
            return i, tiff
        if m == 0x01 or 0xD0 <= m <= 0xD7:
            continue
        L = struct.unpack('>H', d[i:i + 2])[0]
        if m == 0xE2 and d[i + 2:i + 6] == b'MPF\x00':
            tiff = i + 6
        i += L
        if m == 0xDA:
            while True:
                i = d.index(b'\xff', i)
                if d[i + 1] == 0x00 or 0xD0 <= d[i + 1] <= 0xD7:
                    i += 2
                else:
                    break


def entradas_mp(d, tiff):
    """Posicoes (no arquivo) dos campos de offset das entradas MP e a ordem dos bytes."""
    fmt = '<' if d[tiff:tiff + 2] == b'II' else '>'
    ifd = tiff + struct.unpack(fmt + 'I', d[tiff + 4:tiff + 8])[0]
    campos = []
    for k in range(struct.unpack(fmt + 'H', d[ifd:ifd + 2])[0]):
        e = ifd + 2 + 12 * k
        tag, _tipo, contagem, valor = struct.unpack(fmt + 'HHII', d[e:e + 12])
        if tag == 0xB002:
            campos += [tiff + valor + 16 * j + 8 for j in range(contagem // 16)]
    return campos, fmt


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    portador = open(sys.argv[1], 'rb').read()
    escondido = open(sys.argv[2], 'rb').read()
    fim, tiff = fim_imagem_principal(portador)
    if tiff is None:
        sys.exit('portador sem segmento MPF')
    campos, fmt = entradas_mp(portador, tiff)
    d = bytearray(portador)
    for c in campos:
        deslocamento = struct.unpack(fmt + 'I', d[c:c + 4])[0]
        if deslocamento:  # 0 = imagem principal
            d[c:c + 4] = struct.pack(fmt + 'I', deslocamento + len(escondido))
    saida = bytes(d[:fim]) + escondido + bytes(d[fim:])
    with open(sys.argv[3], 'xb') as f:
        f.write(saida)
    print('inserido no offset %d (%d bytes); %d imagem(ns) MPF deslocada(s)' % (
        fim, len(escondido), sum(1 for c in campos if struct.unpack(fmt + 'I', portador[c:c + 4])[0])))


if __name__ == '__main__':
    main()
