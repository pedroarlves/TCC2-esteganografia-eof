# PNG02_non_mp3

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3/PNG02_non_mp3.png` |
| Variante | non_mp3 |
| Portador | PNG02 (`corpus/original/png/PNG02.png`, 405426 bytes, SHA-256 `212bc128fa100f0637123c2c885090b85a4779549262c541a413778f33d1ab5b`) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/png/PNG02.png corpus/audio/NON_MP3.bin corpus/generated/non_mp3/PNG02_non_mp3.png` |
| Tamanho final | 486553 bytes |
| SHA-256 final | `4e08a1875aa8056665165dc94aa322193f65bdb67ccf187fc8b65f0bd28d1430` |
| Fim lógico do portador | 405426 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 405426 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | excedente_nao_mp3 |
| Verificação | anexo extraido a partir do offset 405426 identico a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
