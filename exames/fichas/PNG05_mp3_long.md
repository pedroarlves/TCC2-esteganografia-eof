# Ficha de exame — PNG05_mp3_long

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/mp3_long/PNG05_mp3_long.png` |
| Data e hora do exame | 19/11/2026 12:18:01 |
| SHA-256 antes do exame | `4f32d03397be7e7d01fdecd375d694cc36857a9892dfcb23f95ff45902a75184` |
| SHA-256 depois do exame | `4f32d03397be7e7d01fdecd375d694cc36857a9892dfcb23f95ff45902a75184` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | PNG |
| Tipo segundo `file` | PNG image data, 480 x 270, 8-bit colormap, non-interlaced |
| Tamanho | 497467 bytes |
| Posição do fim lógico | 16353 |
| Detalhes da estrutura | {'chunks': 5} |
| Bytes fora da estrutura | 481114 |
| SHA-256 do trecho excedente | `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670` |
| **Classificação preliminar** | **Dados após o fim lógico: áudio MP3 confirmado** |

### Regiões fora da estrutura
| Origem | Início | Fim | Bytes | ID3v2 | Quadros MPEG | MP3 |
|---|---:|---:|---:|---|---:|---|
| apos_fim_logico | 16353 | 497467 | 481114 | sim | 1151 | sim |

### Evidências de áudio
- Trecho recuperado: offsets 16353 a 497466 (481114 bytes), gravado em `exames/recuperados/PNG05_mp3_long.mp3`.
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
