# Ficha de exame — PDF05_mp3_long

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/mp3_long/PDF05_mp3_long.pdf` |
| Data e hora do exame | 19/11/2026 12:18:00 |
| SHA-256 antes do exame | `b690e65ccd80af9f9287e7360ac98417924600ff1f24b7506e9fb75d7eaa3ef6` |
| SHA-256 depois do exame | `b690e65ccd80af9f9287e7360ac98417924600ff1f24b7506e9fb75d7eaa3ef6` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | PDF |
| Tipo segundo `file` | PDF document, version 1.7 |
| Tamanho | 619312 bytes |
| Posição do fim lógico | 138198 |
| Detalhes da estrutura | {'revisoes': 1} |
| Bytes fora da estrutura | 481114 |
| SHA-256 do trecho excedente | `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670` |
| **Classificação preliminar** | **Dados após o fim lógico: áudio MP3 confirmado** |

### Regiões fora da estrutura
| Origem | Início | Fim | Bytes | ID3v2 | Quadros MPEG | MP3 |
|---|---:|---:|---:|---|---:|---|
| apos_fim_logico | 138198 | 619312 | 481114 | sim | 1151 | sim |

### Evidências de áudio
- Trecho recuperado: offsets 138198 a 619311 (481114 bytes), gravado em `exames/recuperados/PDF05_mp3_long.mp3`.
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
