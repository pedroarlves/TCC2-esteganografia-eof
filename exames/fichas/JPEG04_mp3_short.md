# Ficha de exame — JPEG04_mp3_short

## 1. Identificação
| Campo | Valor |
|---|---|
| Arquivo examinado | `corpus/generated/mp3_short/JPEG04_mp3_short.jpg` |
| Data e hora do exame | 19/11/2026 12:17:59 |
| SHA-256 antes do exame | `95d4c8567c79a530932567da32ed78a215bab0136418ddb6d941bb50dd6f7c08` |
| SHA-256 depois do exame | `95d4c8567c79a530932567da32ed78a215bab0136418ddb6d941bb50dd6f7c08` (inalterado) |

## 2. Exame (registrado antes da consulta à verdade de referência)
| Campo | Valor |
|---|---|
| Tipo (assinatura inicial) | JPEG |
| Tipo segundo `file` | JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, baseline, precision 8, 1920x1080, components 3 |
| Tamanho | 201601 bytes |
| Posição do fim lógico | 120474 |
| Detalhes da estrutura | {'eoi_principal': 120474, 'imagens_mpf': 0} |
| Bytes fora da estrutura | 81127 |
| SHA-256 do trecho excedente | `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f` |
| **Classificação preliminar** | **Dados após o fim lógico: áudio MP3 confirmado** |

### Regiões fora da estrutura
| Origem | Início | Fim | Bytes | ID3v2 | Quadros MPEG | MP3 |
|---|---:|---:|---:|---|---:|---|
| apos_fim_logico | 120474 | 201601 | 81127 | sim | 194 | sim |

### Evidências de áudio
- Trecho recuperado: offsets 120474 a 201600 (81127 bytes), gravado em `exames/recuperados/JPEG04_mp3_short.mp3`.
- SHA-256 do áudio recuperado: `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`
- ffprobe: formato mp3, codec mp3, 44100 Hz, 1 canal(is), 129803 bit/s, duração 5.000000 s.

## 3. Conferência com a verdade de referência (após o exame)
| Campo | Valor |
|---|---|
| Condição esperada (`manifests/corpus.csv`) | mp3_anexado |
| Payload registrado | `corpus/audio/MP3_SHORT.mp3` |
| Presença de dado fora da estrutura | correta |
| Identificação de MP3 | correta |
| Recuperação | íntegra: SHA-256 idêntico (referência `corpus/audio/MP3_SHORT.mp3`, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`, duração 5.000000 s) |

## 4. Ferramentas e versões
- analyzer/src/analisador.py, versão 2, SHA-256 11f7061e7eee136f
- Python 3.14.8
- ffprobe version 9.0.2-1 Copyright (c) 2007-2026 the FFmpeg developers
- file-5.47
- SHA-256: biblioteca `hashlib` do Python

## 5. Observação
A existência de dados após o fim lógico não indica, por si, autoria, intenção ou ação anti-forense.
