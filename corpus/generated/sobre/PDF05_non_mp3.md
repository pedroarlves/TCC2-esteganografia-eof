# PDF05_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PDF05_non_mp3.pdf` |
| Variante | non_mp3 |
| Portador | PDF05 (`corpus/original/pdf/PDF05.pdf`, 138198 bytes, SHA-256 `e64c8e1dff0dd5b90e2968d0af74ae102d5fe0caf03f7642de7cf81df4f5e50c`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF05.pdf corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PDF05_non_mp3.pdf` |
| Tamanho final | 219325 bytes |
| SHA-256 final | `86a8e538a9752a05f74a7f18ed596e0a71bc32dd7f412c23cc39f6274d91a69b` |
| Fim lógico do portador | 138198 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 138198 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 138198 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
