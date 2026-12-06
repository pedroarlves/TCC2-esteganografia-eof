# PDF03_mp3_intercalado_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_long/PDF03_mp3_intercalado_long.pdf` |
| Variante | mp3_intercalado_long |
| Portador | PDF03 (`corpus/original/pdf/PDF03.pdf`, 16568 bytes) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF03.pdf corpus/audio/MP3_LONG.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_long/PDF03_mp3_intercalado_long.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 498329 bytes |
| SHA-256 final | `4c0506aef0f88907b6a70c9016caf99f65554401199f463384b8c5a7ca0e1c41` |
| Anexo | offsets 16568 a 497681 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 498329 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 16568..497681 identicos a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
