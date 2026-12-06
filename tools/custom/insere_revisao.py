#!/usr/bin/env python3
"""insere_revisao.py - acrescenta uma revisao incremental (novo /Title) a um PDF.

Usado para simular um PDF editado depois de receber um anexo: o anexo deixa de
ficar no fim fisico e passa a ficar entre duas revisoes do documento.

Uso: python3 insere_revisao.py ENTRADA SAIDA [TITULO]
"""
import sys

from pypdf import PdfWriter

if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
entrada, saida = sys.argv[1], sys.argv[2]
titulo = sys.argv[3] if len(sys.argv) == 4 else 'revisao posterior'

w = PdfWriter(entrada, incremental=True)
w.add_metadata({'/Title': titulo})
with open(saida, 'xb') as f:
    w.write(f)
