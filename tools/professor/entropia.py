import argparse
import binascii
import os
import numpy as np
from collections import Counter

# Definição de assinaturas de arquivos comuns
assinaturas = {
    b'\x89PNG\r\n\x1a\n': 'Imagem PNG',
    b'GIF87a': 'Imagem GIF',
    b'GIF89a': 'Imagem GIF',
    b'\xff\xd8\xff': 'Imagem JPEG',
    b'%PDF-': 'Documento PDF',
    b'PK\x03\x04': 'Arquivo ZIP (Possível DOCX, XLSX, PPTX)',
    b'RIFF': 'Arquivo WAV ou AVI',
    b'OggS': 'Áudio OGG',
    b'fLaC': 'Áudio FLAC',
    b'ID3': 'Áudio MP3',
    b'\x00\x00\x01\xba': 'Vídeo MPEG',
    b'\x00\x00\x01\xb3': 'Vídeo MPEG',
    b'ftypisom': 'Vídeo MP4',
    b'ftypmp42': 'Vídeo MP4',
    b'ftypavc1': 'Vídeo MP4',
    b'ftypmif1': 'Vídeo HEIF',
    b'ftypheic': 'Vídeo HEIC',
    b'ftypqt': 'Vídeo QuickTime (MOV)',
    b'\x1A\x45\xDF\xA3': 'Vídeo Matroska (MKV)'
}

argumentos = argparse.ArgumentParser(description="Detector de esteganografia em arquivos binários.")
argumentos.add_argument("arquivo", help="Caminho do arquivo a ser analisado")
opcoes = argumentos.parse_args()

try:
    with open(opcoes.arquivo, 'rb') as arquivoEntrada:
        dadosBinarios = arquivoEntrada.read()

    arquivosDetectados = []
    for assinaturaBinaria, descricaoTipo in assinaturas.items():
        if assinaturaBinaria in dadosBinarios:
            arquivosDetectados.append(descricaoTipo)

    if not arquivosDetectados:
        arquivosDetectados.append("Nenhum arquivo embutido detectado")

    # Cálculo da entropia para verificar aleatoriedade
    contagemBytes = Counter(dadosBinarios)
    tamanhoTotal = len(dadosBinarios)
    entropiaCalculada = -sum((frequencia / tamanhoTotal) * np.log2(frequencia / tamanhoTotal) for frequencia in contagemBytes.values())
    entropiaAlta = entropiaCalculada > 7.5  # Indica possível ocultação de dados

    # Verificação de padrões anômalos
    vetorFrequencias = np.array(list(contagemBytes.values())) / tamanhoTotal
    indiceAnomalia = np.max(vetorFrequencias)
    padroesAnormais = indiceAnomalia > 0.2  # Valores altos podem indicar dados suspeitos

    print(f"Arquivo analisado: {opcoes.arquivo}")
    print(f"Arquivos embutidos detectados: {', '.join(arquivosDetectados)}")
    print(f"Entropia alta: {'Sim' if entropiaAlta else 'Não'}")
    print(f"Índice de anomalia: {indiceAnomalia:.2f}")
    print(f"Padrões anormais detectados: {'Sim' if padroesAnormais else 'Não'}")

except Exception as erroExecucao:
    print(f"Erro ao processar o arquivo: {erroExecucao}")
