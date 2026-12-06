# PDF03_mp3_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_short/PDF03_mp3_short.pdf` |
| Variante | mp3_short |
| Portador | PDF03 (`corpus/original/pdf/PDF03.pdf`, 16568 bytes, SHA-256 `19b0b83c93c785ea890ebbd0ed3986f030b5dae2ec1efcbbbb48d8fcb2fcc21a`) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF03.pdf corpus/audio/MP3_SHORT.mp3 corpus/generated/mp3_short/PDF03_mp3_short.pdf` |
| Tamanho final | 97695 bytes |
| SHA-256 final | `08f21ff4bd825af3187b298be6dc1916a71eabe4bfe3a550d136e123fc881feb` |
| Fim lógico do portador | 16568 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 16568 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | mp3_anexado |
| Verificação | anexo extraido a partir do offset 16568 identico a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
