# PDF02_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PDF02_non_mp3.pdf` |
| Variante | non_mp3 |
| Portador | PDF02 (`corpus/original/pdf/PDF02.pdf`, 17929 bytes, SHA-256 `34521b197f2cc85b39f18e5d2998dbed2b588ac1ea26e0f2ccb9ec5ed2744a0b`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF02.pdf corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PDF02_non_mp3.pdf` |
| Tamanho final | 99056 bytes |
| SHA-256 final | `2fb3aad2541e64b7ca9d9edf30212706df2b8d6533462c917aa552a0c3a2ad90` |
| Fim lógico do portador | 17929 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 17929 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 17929 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
