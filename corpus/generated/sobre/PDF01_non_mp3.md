# PDF01_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PDF01_non_mp3.pdf` |
| Variante | non_mp3 |
| Portador | PDF01 (`corpus/original/pdf/PDF01.pdf`, 15914 bytes, SHA-256 `523ca7b7c29baaeb41401a705351dc98c1774d7c48d4305643dc45ac66f91a4c`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF01.pdf corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PDF01_non_mp3.pdf` |
| Tamanho final | 97041 bytes |
| SHA-256 final | `83173e57e1cc38c6b8e442c32cc10f6b98238bdd9fa4e3aa699ddc60eae9aa6b` |
| Fim lógico do portador | 15914 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 15914 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 15914 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
