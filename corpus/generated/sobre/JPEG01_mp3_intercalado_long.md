# JPEG01_mp3_intercalado_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_intercalado_long/JPEG01_mp3_intercalado_long.jpg` |
| Variante | mp3_intercalado_long |
| Portador | JPEG01 (`corpus/original/jpeg/JPEG01.jpg`, 2646448 bytes) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `python3 tools/custom/insere_mpf.py corpus/original/jpeg/JPEG01.jpg corpus/audio/MP3_LONG.mp3 corpus/generated/mp3_intercalado_long/JPEG01_mp3_intercalado_long.jpg` |
| Tamanho final | 3127562 bytes |
| SHA-256 final | `39b3ad0bcefea2d763014101ee9d11e1ef234519a638c53a480cefdc4b8e4bb1` |
| Anexo | offsets 2239070 a 2720183 |
| Depois do anexo | imagem secundaria MPF (offset corrigido no indice MP) |
| Fim lógico do arquivo final | 3127562 (o anexo NÃO está no fim físico) |
| Condição esperada | mp3_anexado |
| Verificação | bytes 2239070..2720183 identicos a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
