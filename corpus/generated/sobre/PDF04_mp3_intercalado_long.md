# PDF04_mp3_intercalado_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_long/PDF04_mp3_intercalado_long.pdf` |
| Variante | mp3_intercalado_long |
| Portador | PDF04 (`corpus/original/pdf/PDF04.pdf`, 16703 bytes) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF04.pdf corpus/audio/MP3_LONG.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_long/PDF04_mp3_intercalado_long.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 498458 bytes |
| SHA-256 final | `3762927872fda2c475b57a2bdaf57c3c8300f558b525c3bd65041bb820f7594f` |
| Anexo | offsets 16703 a 497816 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 498458 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 16703..497816 identicos a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
