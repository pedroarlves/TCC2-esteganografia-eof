# JPEG02_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/JPEG02_non_mp3.jpg` |
| Variante | non_mp3 |
| Portador | JPEG02 (`corpus/original/jpeg/JPEG02.jpg`, 2150294 bytes, SHA-256 `7e9c91ecd51c73384dc8292c0bdab82bfacdb9ec50b8a59311b8a9f78cb37b41`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG02.jpg corpus/audio/NON_MP3.bin corpus/generated/non_mp3/JPEG02_non_mp3.jpg` |
| Tamanho final | 2231421 bytes |
| SHA-256 final | `d6bb24ec8bc48198efe9bc0bf01ba0e224b8b23ca458e4bd301c711943e98114` |
| Fim lógico do portador | 2150294 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 2150294 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 2150294 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
