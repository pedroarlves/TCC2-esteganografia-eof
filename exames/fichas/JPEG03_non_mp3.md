# Ficha de exame — JPEG03_non_mp3

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/non_mp3/JPEG03_non_mp3.jpg` |
| Data e hora do exame | 19/11/2026 12:17:59 |
| SHA-256 antes do exame | `e24274a4fdac28703626095c487b6c3d3a90fb262aa33fb293080bf1db861c2e` |
| SHA-256 depois do exame | `e24274a4fdac28703626095c487b6c3d3a90fb262aa33fb293080bf1db861c2e` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | JPEG |
| Tipo segundo `file` | JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 3072x4096, components 3 |
| Tamanho | 2150855 bytes |
| Posição do fim lógico | 2069728 |
| Detalhes da estrutura | {'eoi_principal': 2069728, 'imagens_mpf': 0} |
| Bytes fora da estrutura | 81127 |
| SHA-256 do trecho excedente | `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06` |
| **Classificação preliminar** | **Dados após o fim lógico: não identificados como MP3** |

### Regiões fora da estrutura
| Origem | Início | Fim | Bytes | ID3v2 | Quadros MPEG | MP3 |
|---|---:|---:|---:|---|---:|---|
| apos_fim_logico | 2069728 | 2150855 | 81127 | não | 0 | não |

### Evidências de áudio
- Nenhum áudio MP3 identificado.

## 3. Conferência com a verdade de referência (após o exame)
| Campo | Valor |
|---|---|
| Condição esperada (`manifests/corpus.csv`) | excedente_nao_mp3 |
| Payload registrado | `corpus/audio/NON_MP3.bin` |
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
