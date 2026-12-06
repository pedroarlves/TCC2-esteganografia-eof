# PDF01_mp3_intercalado_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_long/PDF01_mp3_intercalado_long.pdf` |
| Variante | mp3_intercalado_long |
| Portador | PDF01 (`corpus/original/pdf/PDF01.pdf`, 15914 bytes) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF01.pdf corpus/audio/MP3_LONG.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_long/PDF01_mp3_intercalado_long.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 497675 bytes |
| SHA-256 final | `94265694038c89385031ab26d03c5d3de2426ce9d9ef5fd905fc825f7769c06d` |
| Anexo | offsets 15914 a 497027 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 497675 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 15914..497027 identicos a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
