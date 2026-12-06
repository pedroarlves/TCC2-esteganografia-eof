# Ficha de exame — JPEG01_clean

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/clean/JPEG01_clean.jpg` |
| Data e hora do exame | 19/11/2026 12:17:58 |
| SHA-256 antes do exame | `e404f43a618faabdfc357b7ec91ee6e3ebfe3fdb8d87832b728ad18ef0448ad6` |
| SHA-256 depois do exame | `e404f43a618faabdfc357b7ec91ee6e3ebfe3fdb8d87832b728ad18ef0448ad6` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | JPEG |
| Tipo segundo `file` | JPEG image data, Exif standard: [TIFF image data, little-endian, direntries=17], baseline, precision 8, 3072x4096, components 3 |
| Tamanho | 2646448 bytes |
| Posição do fim lógico | 2646448 |
| Detalhes da estrutura | {'eoi_principal': 2239070, 'imagens_mpf': 1} |
| Bytes fora da estrutura | 0 |
| SHA-256 do trecho excedente | — |
| **Classificação preliminar** | **Sem dados após o fim lógico** |

### Regiões fora da estrutura
Nenhuma região fora da estrutura do formato.

### Evidências de áudio
- Nenhum áudio MP3 identificado.

## 3. Conferência com a verdade de referência (após o exame)
| Campo | Valor |
|---|---|
| Condição esperada (`manifests/corpus.csv`) | limpo (excedente legitimo MPF) |
| Payload registrado | `nenhum` |
| Presença de dado fora da estrutura | correta |
| Identificação de MP3 | correta |
| Recuperação | não se aplica (amostra sem MP3) |

## 4. Ferramentas e versões
- analyzer/src/analisador.py, versão 2, SHA-256 11f7061e7eee136f
- Python 3.14.8
- ffprobe version 9.0.2-1 Copyright (c) 2007-2026 the FFmpeg developers
- file-5.47
- SHA-256: biblioteca `hashlib` do Python

## 5. Observação
A existência de dados após o fim lógico não indica, por si, autoria, intenção ou ação anti-forense.
