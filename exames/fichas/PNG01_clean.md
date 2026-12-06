# Ficha de exame — PNG01_clean

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/clean/PNG01_clean.png` |
| Data e hora do exame | 19/11/2026 12:18:00 |
| SHA-256 antes do exame | `535b75f714123b37966dc8b440042510dc87a552bb16e58aae68e654ee5f0595` |
| SHA-256 depois do exame | `535b75f714123b37966dc8b440042510dc87a552bb16e58aae68e654ee5f0595` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | PNG |
| Tipo segundo `file` | PNG image data, 1920 x 1080, 8-bit/color RGB, non-interlaced |
| Tamanho | 382128 bytes |
| Posição do fim lógico | 382128 |
| Detalhes da estrutura | {'chunks': 3} |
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
