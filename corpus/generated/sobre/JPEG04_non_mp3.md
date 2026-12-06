# JPEG04_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/JPEG04_non_mp3.jpg` |
| Variante | non_mp3 |
| Portador | JPEG04 (`corpus/original/jpeg/JPEG04.jpg`, 120474 bytes, SHA-256 `e1c5917ed36ff1416f7a244d4f5a678cfafe3f12b82c7f2e10c5fa8165cd75d5`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG04.jpg corpus/audio/NON_MP3.bin corpus/generated/non_mp3/JPEG04_non_mp3.jpg` |
| Tamanho final | 201601 bytes |
| SHA-256 final | `82c3194360c17ea4fc1777236e3658b62d179996144499ad14fe4abebd7e3efe` |
| Fim lógico do portador | 120474 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 120474 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 120474 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
