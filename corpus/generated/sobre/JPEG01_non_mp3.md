# JPEG01_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/JPEG01_non_mp3.jpg` |
| Variante | non_mp3 |
| Portador | JPEG01 (`corpus/original/jpeg/JPEG01.jpg`, 2646448 bytes, SHA-256 `e404f43a618faabdfc357b7ec91ee6e3ebfe3fdb8d87832b728ad18ef0448ad6`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG01.jpg corpus/audio/NON_MP3.bin corpus/generated/non_mp3/JPEG01_non_mp3.jpg` |
| Tamanho final | 2727575 bytes |
| SHA-256 final | `784aa748e5d4fceba953a52a4ed1adb41ef01431e3cc7c1438e2f6facf4bd824` |
| Fim lógico do portador | 2239070 |
| Excedente legítimo do portador | 407378 bytes |
| Início do anexo | offset 2646448 |
| Excedente total esperado | 488505 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 2646448 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
