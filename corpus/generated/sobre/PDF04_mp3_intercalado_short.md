# PDF04_mp3_intercalado_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_short/PDF04_mp3_intercalado_short.pdf` |
| Variante | mp3_intercalado_short |
| Portador | PDF04 (`corpus/original/pdf/PDF04.pdf`, 16703 bytes) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF04.pdf corpus/audio/MP3_SHORT.mp3 TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/mp3_intercalado_short/PDF04_mp3_intercalado_short.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 98470 bytes |
| SHA-256 final | `149bb8214d5b175a7f6eba1725cdc7387a5c8323c8eb346d44e06e4252de7b3e` |
| Anexo | offsets 16703 a 97829 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 98470 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 16703..97829 identicos a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
