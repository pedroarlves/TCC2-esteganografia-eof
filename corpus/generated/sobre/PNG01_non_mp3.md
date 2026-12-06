# PNG01_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PNG01_non_mp3.png` |
| Variante | non_mp3 |
| Portador | PNG01 (`corpus/original/png/PNG01.png`, 382128 bytes, SHA-256 `535b75f714123b37966dc8b440042510dc87a552bb16e58aae68e654ee5f0595`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/png/PNG01.png corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PNG01_non_mp3.png` |
| Tamanho final | 463255 bytes |
| SHA-256 final | `949c7e4a6dc2e2bdaffa467605c4c4f50fa35366c524931cd695cac74d70d510` |
| Fim lógico do portador | 382128 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 382128 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 382128 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
