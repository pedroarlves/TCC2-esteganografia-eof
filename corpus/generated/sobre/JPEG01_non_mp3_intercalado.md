# JPEG01_non_mp3_intercalado

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3_intercalado/JPEG01_non_mp3_intercalado.jpg` |
| Variante | non_mp3_intercalado |
| Portador | JPEG01 (`corpus/original/jpeg/JPEG01.jpg`, 2646448 bytes) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `python3 tools/custom/insere_mpf.py corpus/original/jpeg/JPEG01.jpg corpus/audio/NON_MP3.bin corpus/generated/non_mp3_intercalado/JPEG01_non_mp3_intercalado.jpg` |
| Tamanho final | 2727575 bytes |
| SHA-256 final | `9f33a710443d127330f74e7841554c113961bbbc2e3a6523835b9c609ad5ac4d` |
| Anexo | offsets 2239070 a 2320196 |
| Depois do anexo | imagem secundaria MPF (offset corrigido no indice MP) |
| Fim lógico do arquivo final | 2727575 (o anexo NÃO está no fim físico) |
| Condição esperada | excedente_nao_mp3 |
| Verificação | bytes 2239070..2320196 identicos a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
