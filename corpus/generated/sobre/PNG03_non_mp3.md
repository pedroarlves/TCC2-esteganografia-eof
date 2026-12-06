# PNG03_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PNG03_non_mp3.png` |
| Variante | non_mp3 |
| Portador | PNG03 (`corpus/original/png/PNG03.png`, 375461 bytes, SHA-256 `d104b61ce69d4c2ae667d9f311aea6a68f0c723681e65dfc4b18526dae52b987`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/png/PNG03.png corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PNG03_non_mp3.png` |
| Tamanho final | 456588 bytes |
| SHA-256 final | `2f5ffadc603cdc1fa0ab51887deae413ca280cc59957404e02ec6a8ced6720b6` |
| Fim lógico do portador | 375461 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 375461 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 375461 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
