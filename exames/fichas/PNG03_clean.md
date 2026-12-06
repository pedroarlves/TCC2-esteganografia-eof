# Ficha de exame — PNG03_clean

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/clean/PNG03_clean.png` |
| Data e hora do exame | 19/11/2026 12:18:00 |
| SHA-256 antes do exame | `d104b61ce69d4c2ae667d9f311aea6a68f0c723681e65dfc4b18526dae52b987` |
| SHA-256 depois do exame | `d104b61ce69d4c2ae667d9f311aea6a68f0c723681e65dfc4b18526dae52b987` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | PNG |
| Tipo segundo `file` | PNG image data, 1920 x 1080, 8-bit/color RGB, non-interlaced |
| Tamanho | 375461 bytes |
| Posição do fim lógico | 375461 |
| Detalhes da estrutura | {'chunks': 17} |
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
