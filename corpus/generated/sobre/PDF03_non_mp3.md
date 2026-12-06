# PDF03_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PDF03_non_mp3.pdf` |
| Variante | non_mp3 |
| Portador | PDF03 (`corpus/original/pdf/PDF03.pdf`, 16568 bytes, SHA-256 `19b0b83c93c785ea890ebbd0ed3986f030b5dae2ec1efcbbbb48d8fcb2fcc21a`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF03.pdf corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PDF03_non_mp3.pdf` |
| Tamanho final | 97695 bytes |
| SHA-256 final | `c69189d2860beb2762f50ab8687d484455a89ccd6e1cd846054aa8d8c01c0687` |
| Fim lógico do portador | 16568 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 16568 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 16568 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
