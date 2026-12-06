# PDF02_mp3_intercalado_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_short/PDF02_mp3_intercalado_short.pdf` |
| Variante | mp3_intercalado_short |
| Portador | PDF02 (`corpus/original/pdf/PDF02.pdf`, 17929 bytes) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF02.pdf corpus/audio/MP3_SHORT.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_short/PDF02_mp3_intercalado_short.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 99816 bytes |
| SHA-256 final | `6ef4897cfc65e5864c1e7f6f02d2dd8c9abe8be30a0589077c60b3b0ee9486e9` |
| Anexo | offsets 17929 a 99055 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 99816 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 17929..99055 identicos a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
