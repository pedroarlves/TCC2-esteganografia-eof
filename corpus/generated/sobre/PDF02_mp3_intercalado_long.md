# PDF02_mp3_intercalado_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_long/PDF02_mp3_intercalado_long.pdf` |
| Variante | mp3_intercalado_long |
| Portador | PDF02 (`corpus/original/pdf/PDF02.pdf`, 17929 bytes) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF02.pdf corpus/audio/MP3_LONG.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_long/PDF02_mp3_intercalado_long.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 499804 bytes |
| SHA-256 final | `76df54d75573028a4523eb5e5a0c18df079a203ff9fc903340036fa8f0ab9c32` |
| Anexo | offsets 17929 a 499042 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 499804 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 17929..499042 identicos a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
