# Diário de Laboratório — 20/10/2026

## O que foi feito

### JPEG01 (complemento)
- Origem registrada: a foto foi transferida do celular para o computador por **cabo USB**, para preservar o conteúdo original (EXIF, miniatura e MPF).

### Portador JPEG02
- Gerado a partir do JPEG01 com o jpegtran, que reorganiza o arquivo **sem recompressão**:
  ```bash
  jpegtran -copy none -optimize corpus/original/jpeg/JPEG01.jpg > corpus/original/jpeg/JPEG02.jpg
  ```
- Resultado `corpus/original/jpeg/JPEG02.jpg`: 2.150.294 bytes, JFIF 1.01, 3072x4096, baseline.
- `exiftool`: não tem miniatura, MPF nem GPS.
- `jpeginfo -c`: OK. Único segmento de aplicação: JFIF.
- Marcadores alinhados a byte: 1 `FF D8 FF` (SOI) e 1 `FF D9` (EOI, nos 2 últimos bytes). **O fim lógico coincide com o fim do arquivo, e não há excedente.**
- **Pixels idênticos ao JPEG01**: `magick compare -metric AE` deu 0 pixels diferentes e a assinatura de pixels é a mesma nas duas imagens. Ou seja, a remoção de metadados e da segunda imagem MPF não alterou a imagem.
- SHA-256: `7e9c91ecd51c73384dc8292c0bdab82bfacdb9ec50b8a59311b8a9f78cb37b41`. Arquivo congelado com `chmod 444`.
- Papel no corpus: **linha de base sem excedente**, para comparar com o JPEG01 (excedente legítimo MPF de 407.378 bytes).

### Portador JPEG03 (progressivo)
- Gerado do JPEG01 sem recompressão: `jpegtran -copy none -progressive corpus/original/jpeg/JPEG01.jpg > corpus/original/jpeg/JPEG03.jpg`
- 2.069.728 bytes, JFIF, **progressivo com 10 varreduras (SOS)**. Tem 1 SOI e 1 EOI, e o EOI fica nos 2 últimos bytes. Excedente: 0.
- Pixels idênticos aos do JPEG01 (mesma assinatura de pixels no ImageMagick).
- SHA-256: `1c40f29d4624b527cad3a585d5180bcce2e9208a18552378c577ff18a1b3d531`.

### Portador JPEG04 (captura de tela)
- Origem: captura de tela do Kali, `Screenshot_2026-10-20_09_06_57.png` (renomeada para `print.png`), em PNG RGB de 1920x1080. Guardada em `possiveis/print.png` (SHA-256 `535b75f714123b37966dc8b440042510dc87a552bb16e58aae68e654ee5f0595`).
- Problema: o `cjpeg -quality 90 print.png` falhou com "Unrecognized input file format", porque o cjpeg do libjpeg-turbo não lê PNG. A tentativa deixou um JPEG04 vazio, que foi apagado.
- Solução: converter para PPM (sem perda) e então codificar com o cjpeg:
  ```bash
  magick print.png print.ppm
  cjpeg -quality 90 print.ppm > corpus/original/jpeg/JPEG04.jpg
  rm print.ppm
  ```
- 120.474 bytes, JFIF, baseline, 1 SOI e 1 EOI. Excedente: 0.
- SHA-256: `e1c5917ed36ff1416f7a244d4f5a678cfafe3f12b82c7f2e10c5fa8165cd75d5`.

### Portador JPEG05 (foto grande, sem alteração)
- Foto do mesmo celular (POCO X7 Pro), tirada em 18/10/2026 às 21:02:56 e transferida por cabo USB. Nome original: `IMG_20261018_210255.jpg`. Foi copiada sem alteração.
- 7.030.146 bytes, 8192x6144, baseline, com EXIF e miniatura de 50.432 bytes. Por isso aparecem 2 SOI e 2 EOI. Não tem GPS.
- **Não tem MPF.** Diferente do JPEG01, que é do mesmo celular, o arquivo termina no EOI da imagem principal. Excedente: 0.
- SHA-256: `74814bd75e45533f90551197fa08d23ea72392f6dde14b068fd571f33afb1b4c`.

**Achado:** o mesmo celular gera JPEGs com MPF (JPEG01, 3072x4096) e sem MPF (JPEG05, 8192x6144). A presença de uma segunda imagem depois do EOI depende do modo ou resolução de captura, e não só do aparelho. _(Hipótese: o modo de alta resolução não grava a imagem MPF. Não foi testado.)_

### Resumo dos JPEG
| ID | Tamanho | Estrutura | Fim lógico | Excedente |
|---|---:|---|---:|---:|
| JPEG01 | 2.646.448 | Câmera, EXIF + miniatura + **MPF** | 2.239.070 | 407.378 (legítimo) |
| JPEG02 | 2.150.294 | JPEG01 sem metadados, baseline | 2.150.294 | 0 |
| JPEG03 | 2.069.728 | JPEG01 progressivo (10 SOS) | 2.069.728 | 0 |
| JPEG04 | 120.474 | Captura de tela, cjpeg q90 | 120.474 | 0 |
| JPEG05 | 7.030.146 | Câmera 8192x6144, EXIF + miniatura, sem MPF | 7.030.146 | 0 |

## Softwares utilizados (citar no artigo)

| Software | Versão | Uso |
|---|---|---|
| jpegtran (libjpeg-turbo) | 3.1.3 | Remoção de metadados/MPF e conversão para progressivo, sem recompressão |
| cjpeg (libjpeg-turbo) | 3.1.3 | Codificação do JPEG04 (qualidade 90) |
| ImageMagick (`magick compare`, `identify`) | 7.1.2-31 | Comparação de pixels JPEG01 × JPEG02 |
| ExifTool | 13.55 | Verificação de EXIF/MPF/GPS |
| jpeginfo | 1.7.1 | Integridade do JPEG |
| file (libmagic) | 5.47 | Identificação de formato |
| xxd (vim) | 9.2.0858 | Inspeção hexadecimal |
| Python | 3.14 | Contagem de marcadores SOI/EOI |
| sha256sum (GNU coreutils) | 9.10 | SHA-256 |

## Referências (citar no artigo)

- ITU-T Recommendation T.81 (ISO/IEC 10918-1), 1992. JPEG: marcadores SOI/EOI.
- Hamilton, E. *JPEG File Interchange Format (JFIF), Version 1.02*, 1992; ITU-T T.871 (2011).
- CIPA DC-007. *Multi-Picture Format (MPF)*, 2009.
- libjpeg-turbo. *jpegtran documentation*. https://libjpeg-turbo.org
- ImageMagick Studio LLC. *ImageMagick*. https://imagemagick.org
- NIST. *FIPS 180-4: Secure Hash Standard (SHS)*, 2015.

## Próximos passos

- Portadores registrados: 5 de 15. **JPEG completo** (JPEG01 a JPEG05).
- Faltam PNG01–05 e PDF01–05. Depois vem o Experimento 001.
