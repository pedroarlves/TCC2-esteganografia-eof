# PDF05_mp3_intercalado_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_long/PDF05_mp3_intercalado_long.pdf` |
| Variante | mp3_intercalado_long |
| Portador | PDF05 (`corpus/original/pdf/PDF05.pdf`, 138198 bytes) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF05.pdf corpus/audio/MP3_LONG.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_long/PDF05_mp3_intercalado_long.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 619960 bytes |
| SHA-256 final | `5f7a342cd99ec1eda971b1e3f91c17f9ec54d09f0c8718828269ac0535459d80` |
| Anexo | offsets 138198 a 619311 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 619960 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 138198..619311 identicos a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
