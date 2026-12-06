# PDF03_non_mp3_intercalado

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3_intercalado/PDF03_non_mp3_intercalado.pdf` |
| Variante | non_mp3_intercalado |
| Portador | PDF03 (`corpus/original/pdf/PDF03.pdf`, 16568 bytes) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF03.pdf corpus/audio/NON_MP3.bin TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/non_mp3_intercalado/PDF03_non_mp3_intercalado.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 98341 bytes |
| SHA-256 final | `e983ad7298d373c16436c9cebcd592fe5090fa119d26f7d4b6bfa24effb8e36e` |
| Anexo | offsets 16568 a 97694 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 98341 (o anexo NÃO está no fim físico) |
| Condição esperada | excedente_nao_mp3 |
| Verificação | bytes 16568..97694 identicos a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
