# Ficha de exame — JPEG03_mp3_long

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/mp3_long/JPEG03_mp3_long.jpg` |
| Data e hora do exame | 19/11/2026 12:17:58 |
| SHA-256 antes do exame | `e8840ce5c936b289525fb1b3fb424f9de0376d7b7b618c793b493bfab588e1b8` |
| SHA-256 depois do exame | `e8840ce5c936b289525fb1b3fb424f9de0376d7b7b618c793b493bfab588e1b8` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | JPEG |
| Tipo segundo `file` | JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 3072x4096, components 3 |
| Tamanho | 2550842 bytes |
| Posição do fim lógico | 2069728 |
| Detalhes da estrutura | {'eoi_principal': 2069728, 'imagens_mpf': 0} |
| Bytes fora da estrutura | 481114 |
| SHA-256 do trecho excedente | `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670` |
| **Classificação preliminar** | **Dados após o fim lógico: áudio MP3 confirmado** |

### Regiões fora da estrutura
| Origem | Início | Fim | Bytes | ID3v2 | Quadros MPEG | MP3 |
|---|---:|---:|---:|---|---:|---|
| apos_fim_logico | 2069728 | 2550842 | 481114 | sim | 1151 | sim |

### Evidências de áudio
- Trecho recuperado: offsets 2069728 a 2550841 (481114 bytes), gravado em `exames/recuperados/JPEG03_mp3_long.mp3`.
- SHA-256 do áudio recuperado: `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`
- ffprobe: formato mp3, codec mp3, 44100 Hz, 1 canal(is), 128297 bit/s, duração 30.000000 s.

## 3. Conferência com a verdade de referência (após o exame)
| Campo | Valor |
|---|---|
| Condição esperada (`manifests/corpus.csv`) | mp3_anexado |
| Payload registrado | `corpus/audio/MP3_LONG.mp3` |
| Presença de dado fora da estrutura | correta |
| Identificação de MP3 | correta |
| Recuperação | íntegra: SHA-256 idêntico (referência `corpus/audio/MP3_LONG.mp3`, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`, duração 30.000000 s) |

## 4. Ferramentas e versões
- analyzer/src/analisador.py, versão 2, SHA-256 11f7061e7eee136f
- Python 3.14.8
- ffprobe version 9.0.2-1 Copyright (c) 2007-2026 the FFmpeg developers
- file-5.47
- SHA-256: biblioteca `hashlib` do Python

## 5. Observação
A existência de dados após o fim lógico não indica, por si, autoria, intenção ou ação anti-forense.
