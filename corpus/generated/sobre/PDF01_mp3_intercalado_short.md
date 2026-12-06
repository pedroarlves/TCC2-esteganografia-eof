# PDF01_mp3_intercalado_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_short/PDF01_mp3_intercalado_short.pdf` |
| Variante | mp3_intercalado_short |
| Portador | PDF01 (`corpus/original/pdf/PDF01.pdf`, 15914 bytes) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF01.pdf corpus/audio/MP3_SHORT.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_short/PDF01_mp3_intercalado_short.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 97687 bytes |
| SHA-256 final | `aeaf951f8f27d869d8fa25a40edd47678805b33f3eed7841725b1fdeff43c346` |
| Anexo | offsets 15914 a 97040 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 97687 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 15914..97040 identicos a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
