# PDF04_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PDF04_non_mp3.pdf` |
| Variante | non_mp3 |
| Portador | PDF04 (`corpus/original/pdf/PDF04.pdf`, 16703 bytes, SHA-256 `a320d6f390162fd02095890fdf3708d605da8fb3cfce96df4a913c1e53b81fae`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF04.pdf corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PDF04_non_mp3.pdf` |
| Tamanho final | 97830 bytes |
| SHA-256 final | `eda05802bc857548eaa75613314232de8032dee16d4180415b0afddbbcfed196` |
| Fim lógico do portador | 16703 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 16703 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 16703 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
