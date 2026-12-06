# EXP004 — métricas

Amostras: 108 arquivos de corpus/generated/ (todas as variantes).

### JPEG (n = 33)

| Ferramenta | Medida | limpo | com MP3 | com não-MP3 |
|---|---|---:|---:|---:|
| djpeg (leitor) | abre | 5 / 5 | 22 / 22 | 6 / 6 |
| djpeg (leitor) | aviso novo (ausente no limpo) | 0 / 5 | 0 / 22 | 0 / 6 |
| magick (leitor) | abre | 5 / 5 | 22 / 22 | 6 / 6 |
| magick (leitor) | aviso novo (ausente no limpo) | 0 / 5 | 0 / 22 | 0 / 6 |
| exiftool (triagem) | alerta (qualquer) | 2 / 5 | 10 / 22 | 3 / 6 |
| exiftool (triagem) | alerta novo (ausente no limpo) | 0 / 5 | 0 / 22 | 0 / 6 |
| exiftool (triagem) | cita dados após o fim | 0 / 5 | 0 / 22 | 0 / 6 |
| jpeginfo (triagem) | alerta (qualquer) | 0 / 5 | 0 / 22 | 0 / 6 |
| jpeginfo (triagem) | alerta novo (ausente no limpo) | 0 / 5 | 0 / 22 | 0 / 6 |
| jpeginfo (triagem) | cita dados após o fim | 0 / 5 | 0 / 22 | 0 / 6 |

### PNG (n = 30)

| Ferramenta | Medida | limpo | com MP3 | com não-MP3 |
|---|---|---:|---:|---:|
| magick (leitor) | abre | 5 / 5 | 20 / 20 | 5 / 5 |
| magick (leitor) | aviso novo (ausente no limpo) | 0 / 5 | 0 / 20 | 0 / 5 |
| exiftool (triagem) | alerta (qualquer) | 0 / 5 | 20 / 20 | 5 / 5 |
| exiftool (triagem) | alerta novo (ausente no limpo) | 0 / 5 | 20 / 20 | 5 / 5 |
| exiftool (triagem) | cita dados após o fim | 0 / 5 | 20 / 20 | 5 / 5 |
| pngcheck (triagem) | alerta (qualquer) | 0 / 5 | 20 / 20 | 5 / 5 |
| pngcheck (triagem) | alerta novo (ausente no limpo) | 0 / 5 | 20 / 20 | 5 / 5 |
| pngcheck (triagem) | cita dados após o fim | 0 / 5 | 20 / 20 | 5 / 5 |

### PDF (n = 45)

| Ferramenta | Medida | limpo | com MP3 | com não-MP3 |
|---|---|---:|---:|---:|
| gs (leitor) | abre | 5 / 5 | 30 / 30 | 10 / 10 |
| gs (leitor) | aviso novo (ausente no limpo) | 0 / 5 | 0 / 30 | 0 / 10 |
| mutool (leitor) | abre | 5 / 5 | 30 / 30 | 10 / 10 |
| mutool (leitor) | aviso novo (ausente no limpo) | 0 / 5 | 20 / 30 | 5 / 10 |
| pdftoppm (leitor) | abre | 5 / 5 | 30 / 30 | 10 / 10 |
| pdftoppm (leitor) | aviso novo (ausente no limpo) | 0 / 5 | 0 / 30 | 0 / 10 |
| exiftool (triagem) | alerta (qualquer) | 0 / 5 | 20 / 30 | 5 / 10 |
| exiftool (triagem) | alerta novo (ausente no limpo) | 0 / 5 | 20 / 30 | 5 / 10 |
| exiftool (triagem) | cita dados após o fim | 0 / 5 | 0 / 30 | 0 / 10 |
| qpdf (triagem) | alerta (qualquer) | 1 / 5 | 30 / 30 | 10 / 10 |
| qpdf (triagem) | alerta novo (ausente no limpo) | 0 / 5 | 28 / 30 | 9 / 10 |
| qpdf (triagem) | cita dados após o fim | 0 / 5 | 0 / 30 | 0 / 10 |

### Tempo por arquivo (segundos)

| Formato | n | Analisador estrutural: mediana | máximo | binwalk: mediana | máximo |
|---|---:|---:|---:|---:|---:|
| JPEG | 33 | 0.0009 | 0.0030 | 1.0305 | 2.0171 |
| PNG | 30 | 0.0003 | 0.0010 | 0.5885 | 0.7137 |
| PDF | 45 | 0.0002 | 0.0012 | 0.5152 | 1.3194 |
