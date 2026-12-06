#!/usr/bin/env python3
"""extrai_eml.py - extrai os anexos de uma mensagem EML com o parser email (biblioteca padrao).

Uso: python3 extrai_eml.py MENSAGEM.eml PASTA_SAIDA
Imprime, para cada anexo: nome, tipo MIME, codificacao e o caminho gravado.
"""
import os
import sys
from email import policy
from email.parser import BytesParser

if len(sys.argv) != 3:
    sys.exit(__doc__)
mensagem, pasta = sys.argv[1], sys.argv[2]
os.makedirs(pasta, exist_ok=True)
with open(mensagem, 'rb') as f:
    msg = BytesParser(policy=policy.default).parse(f)
for parte in msg.iter_attachments():
    nome = os.path.basename(parte.get_filename())
    destino = os.path.join(pasta, nome)
    with open(destino, 'xb') as f:
        f.write(parte.get_payload(decode=True))
    print('%s\t%s\t%s\t%s' % (nome, parte.get_content_type(), parte['Content-Transfer-Encoding'], destino))
