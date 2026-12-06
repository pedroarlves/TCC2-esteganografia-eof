# PDF05_mp3_intercalado_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_short/PDF05_mp3_intercalado_short.pdf` |
| Variante | mp3_intercalado_short |
| Portador | PDF05 (`corpus/original/pdf/PDF05.pdf`, 138198 bytes) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF05.pdf corpus/audio/MP3_SHORT.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_short/PDF05_mp3_intercalado_short.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 219973 bytes |
| SHA-256 final | `a22affca80b45d2cc8e793b7742cd6a516f356be99f32b0a4f07d446cb087acd` |
| Anexo | offsets 138198 a 219324 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 219973 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 138198..219324 identicos a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
