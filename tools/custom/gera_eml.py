#!/usr/bin/env python3
"""gera_eml.py - cria mensagens EML locais (sem envio) com um arquivo do corpus como anexo.

Cada mensagem tem um corpo de texto e um unico anexo codificado em base64 (MIME),
com o tipo deduzido pela extensao. Nada e enviado: o arquivo .eml e apenas gravado.

Uso: python3 gera_eml.py ANEXO SAIDA.eml
"""
import mimetypes
import os
import sys
from email.message import EmailMessage
from email.utils import formatdate, make_msgid

if len(sys.argv) != 3:
    sys.exit(__doc__)
anexo, saida = sys.argv[1], sys.argv[2]
nome = os.path.basename(anexo)
tipo = mimetypes.guess_type(nome)[0] or 'application/octet-stream'
principal, sub = tipo.split('/')

msg = EmailMessage()
msg['From'] = 'Laboratorio TCC2 <laboratorio@tcc2.invalid>'
msg['To'] = 'Perito <perito@tcc2.invalid>'
msg['Subject'] = 'Amostra %s' % os.path.splitext(nome)[0]
msg['Date'] = formatdate(localtime=True)
msg['Message-ID'] = make_msgid(domain='tcc2.invalid')
msg.set_content('Mensagem produzida em laboratorio para o corpus experimental.\n'
                'Anexo: %s\n' % nome)
with open(anexo, 'rb') as f:
    msg.add_attachment(f.read(), maintype=principal, subtype=sub, filename=nome)

with open(saida, 'xb') as f:
    f.write(msg.as_bytes())
print('%s -> %s (%s)' % (anexo, saida, tipo))
