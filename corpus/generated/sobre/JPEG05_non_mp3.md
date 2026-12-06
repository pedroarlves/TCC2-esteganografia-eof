# JPEG05_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/JPEG05_non_mp3.jpg` |
| Variante | non_mp3 |
| Portador | JPEG05 (`corpus/original/jpeg/JPEG05.jpg`, 7030146 bytes, SHA-256 `74814bd75e45533f90551197fa08d23ea72392f6dde14b068fd571f33afb1b4c`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG05.jpg corpus/audio/NON_MP3.bin corpus/generated/non_mp3/JPEG05_non_mp3.jpg` |
| Tamanho final | 7111273 bytes |
| SHA-256 final | `b7f9ca8bba1715acc54283d3f489aebefcf0025a6ae9de7003b8dd77279594ff` |
| Fim lógico do portador | 7030146 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 7030146 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 7030146 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
