# Ficha de exame — JPEG02_clean

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/clean/JPEG02_clean.jpg` |
| Data e hora do exame | 19/11/2026 12:17:58 |
| SHA-256 antes do exame | `7e9c91ecd51c73384dc8292c0bdab82bfacdb9ec50b8a59311b8a9f78cb37b41` |
| SHA-256 depois do exame | `7e9c91ecd51c73384dc8292c0bdab82bfacdb9ec50b8a59311b8a9f78cb37b41` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | JPEG |
| Tipo segundo `file` | JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, baseline, precision 8, 3072x4096, components 3 |
| Tamanho | 2150294 bytes |
| Posição do fim lógico | 2150294 |
| Detalhes da estrutura | {'eoi_principal': 2150294, 'imagens_mpf': 0} |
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
| Condição esperada (`manifests/corpus.csv`) | limpo |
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
