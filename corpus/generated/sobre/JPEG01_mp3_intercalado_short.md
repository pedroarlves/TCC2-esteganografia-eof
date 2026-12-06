# JPEG01_mp3_intercalado_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_short/JPEG01_mp3_intercalado_short.jpg` |
| Variante | mp3_intercalado_short |
| Portador | JPEG01 (`corpus/original/jpeg/JPEG01.jpg`, 2646448 bytes) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `python3 tools/custom/insere_mpf.py corpus/original/jpeg/JPEG01.jpg corpus/audio/MP3_SHORT.mp3 corpus/generated/mp3_intercalado_short/JPEG01_mp3_intercalado_short.jpg` |
| Tamanho final | 2727575 bytes |
| SHA-256 final | `c46e489b2852dd4dbdf349ff60c209a6ae58367903fafb3141dc22e5cbb88226` |
| Anexo | offsets 2239070 a 2320196 |
| Depois do anexo | imagem secundaria MPF (offset corrigido no indice MP) |
| Fim lógico do arquivo final | 2727575 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 2239070..2320196 identicos a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
