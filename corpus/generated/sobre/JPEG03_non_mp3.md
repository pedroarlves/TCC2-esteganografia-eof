# JPEG03_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/JPEG03_non_mp3.jpg` |
| Variante | non_mp3 |
| Portador | JPEG03 (`corpus/original/jpeg/JPEG03.jpg`, 2069728 bytes, SHA-256 `1c40f29d4624b527cad3a585d5180bcce2e9208a18552378c577ff18a1b3d531`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG03.jpg corpus/audio/NON_MP3.bin corpus/generated/non_mp3/JPEG03_non_mp3.jpg` |
| Tamanho final | 2150855 bytes |
| SHA-256 final | `e24274a4fdac28703626095c487b6c3d3a90fb262aa33fb293080bf1db861c2e` |
| Fim lógico do portador | 2069728 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 2069728 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 2069728 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
