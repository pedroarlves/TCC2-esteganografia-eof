# Diário de Laboratório — 18/10/2026

## O que foi feito

- Criados os dois MP3 de referência com o FFmpeg (senoide de 440 Hz, 44,1 kHz, mono, 128 kbps):
  - `corpus/audio/MP3_SHORT.mp3`: 5 s, 81.127 bytes
  - `corpus/audio/MP3_LONG.mp3`: 30 s, 481.114 bytes
- Comando usado (o MP3 longo usa `duration=30`):
  ```bash
  ffmpeg -f lavfi -i "sine=frequency=440:duration=5" -ar 44100 -ac 1 -b:a 128k corpus/audio/MP3_SHORT.mp3
  ```
- Validados com `file` e `ffprobe`: ambos são MPEG-1 Layer III com tag ID3v2.4.0, durações de 5 s e 30 s.
- SHA-256 registrados em `manifests/hashes.csv` e `manifests/corpus.csv`:
  - MP3_SHORT: `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`
  - MP3_LONG: `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`
- Os dois MP3 passam a ser referências fixas e não devem mais ser alterados.
- Corrigido: `manifests/hashes.csv` e `manifests/corpus.csv` tinham sido criados como pastas e agora são arquivos CSV.

### Portador JPEG01

- Foto tirada no celular Xiaomi POCO X7 Pro (app MediaTek Camera Application) em 18/10/2026 às 21:01:03. Nome original: `IMG_20261018_210103.jpg`.
- Transferida para o Kali por: _(preencher: cabo USB / Drive / ...)_
- Salva como `corpus/original/jpeg/JPEG01.jpg`: 2.646.448 bytes, 3072x4096, JPEG baseline, sem GPS. O `exiftool -gps:all=` não alterou nada ("1 image files unchanged").
- `jpeginfo -c`: OK. Segmentos: Exif, XMP, ICC, MPF.
- SHA-256: `e404f43a618faabdfc357b7ec91ee6e3ebfe3fdb8d87832b728ad18ef0448ad6`. Arquivo congelado com `chmod 444`.
- Outras duas fotos candidatas guardadas em `corpus/original/jpeg/possiveis/`.

**Achado importante:**
- O arquivo tem 3 marcadores `FF D9` alinhados a byte:
  - offset 6.506: fim da miniatura EXIF, que começa com `FF D8` no offset 1.667;
  - offset 2.239.068: EOI da **imagem principal**, cujo fim lógico fica em 2.239.070;
  - offset 2.646.446: EOI da **segunda imagem MPF**.
- O celular grava no formato **MPF (Multi-Picture Format)**, que tem 2 imagens:
  - imagem principal: 2.233.409 bytes, a partir do offset 0;
  - imagem secundária: 407.378 bytes, a partir do offset 2.239.070, logo depois do EOI principal.
- Ou seja, um JPEG **original e limpo** já tem **407.378 bytes depois do EOI da imagem principal**. Uma análise que considere "excedente = tudo depois do primeiro EOI válido" acusaria um **falso positivo** neste arquivo.
- Sobre as contagens anteriores:
  - `grep -c` = 3 conta *linhas*, não ocorrências (aqui coincidiu).
  - `xxd -p | grep -o ffd9` = 36 inclui falsos casamentos fora do alinhamento de byte (por exemplo `xf fd 9x`). O valor correto é 3.
- Decisão a tomar: manter o JPEG01 como caso de "excedente legítimo" (MPF) e/ou incluir uma foto sem MPF.

## Softwares utilizados (citar no artigo)

| Software | Versão | Uso |
|---|---|---|
| Kali Linux | rolling | Sistema do laboratório |
| FFmpeg (filtro `sine`, codificador LAME/libmp3lame) | 9.0.2-1 | Geração dos MP3 sintéticos |
| ffprobe (FFmpeg) | 9.0.2-1 | Validação dos MP3 |
| file (libmagic) | 5.47 | Identificação de formato |
| sha256sum (GNU coreutils) | 9.10 | Cálculo do SHA-256 |
| ExifTool | 13.55 | Metadados EXIF/MPF, remoção de GPS |
| jpeginfo | 1.7.1 | Integridade do JPEG |
| xxd (vim) | 9.2.0858 | Inspeção hexadecimal |

## Referências (citar no artigo)

- FFmpeg Developers. *FFmpeg Filters Documentation: sine*. https://ffmpeg.org/ffmpeg-filters.html#sine
- FFmpeg Developers. *ffprobe Documentation*. https://ffmpeg.org/ffprobe.html
- ISO/IEC 11172-3:1993. *Coding of moving pictures and associated audio — Part 3: Audio* (MPEG-1 Layer III / MP3).
- ID3.org. *ID3 tag version 2.4.0 — Main Structure*. https://id3.org/id3v2.4.0-structure
- NIST. *FIPS 180-4: Secure Hash Standard (SHS)*, 2015 (SHA-256).
- ITU-T Recommendation T.81 (ISO/IEC 10918-1). *Digital compression and coding of continuous-tone still images*, 1992 (JPEG: marcadores SOI/EOI/SOS).
- CIPA DC-008 / JEITA CP-3451. *Exchangeable image file format for digital still cameras: Exif* (miniatura embutida).
- CIPA DC-007. *Multi-Picture Format (MPF)*, 2009 (múltiplas imagens em um JPEG).
- Harvey, P. *ExifTool*. https://exiftool.org

## Próximos passos

- JPEG01 registrado (1 de 15 portadores). Faltam JPEG02–05, PNG01–05 e PDF01–05.
- Completar em `corpus/original/jpeg/sobre/JPEG01`: método de transferência, ausência de GPS e achado do MPF.
- Decidir se o JPEG02 será a mesma foto exportada sem EXIF/MPF (GIMP ou ImageMagick), para servir de linha de base sem excedente.
- Conferir se as fotos em `possiveis/` também têm MPF: `exiftool -MPF:NumberOfImages`.
- Depois dos portadores: Experimento 001, rodando o código do professor com JPEG + MP3 e localizando no `xxd` o EOI (`FF D9`) e o início dos bytes anexados. Atenção: com MPF, o código pode anexar o MP3 depois da segunda imagem, e não depois do EOI da imagem principal.
