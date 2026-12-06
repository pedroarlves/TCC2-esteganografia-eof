# PDF05_non_mp3_intercalado

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3_intercalado/PDF05_non_mp3_intercalado.pdf` |
| Variante | non_mp3_intercalado |
| Portador | PDF05 (`corpus/original/pdf/PDF05.pdf`, 138198 bytes) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF05.pdf corpus/audio/NON_MP3.bin TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/non_mp3_intercalado/PDF05_non_mp3_intercalado.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 219973 bytes |
| SHA-256 final | `90a5d828af4e81bc435c8cbe52f4b32dfa9c7a4694d49b44a53d112c162be3bf` |
| Anexo | offsets 138198 a 219324 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 219973 (o anexo NÃO está no fim físico) |
| Condição esperada | excedente_nao_mp3 |
| Verificação | bytes 138198..219324 identicos a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
