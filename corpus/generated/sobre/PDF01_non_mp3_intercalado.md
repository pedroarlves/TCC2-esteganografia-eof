# PDF01_non_mp3_intercalado

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3_intercalado/PDF01_non_mp3_intercalado.pdf` |
| Variante | non_mp3_intercalado |
| Portador | PDF01 (`corpus/original/pdf/PDF01.pdf`, 15914 bytes) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF01.pdf corpus/audio/NON_MP3.bin TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/non_mp3_intercalado/PDF01_non_mp3_intercalado.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 97687 bytes |
| SHA-256 final | `583f1bc6a234d4da8544d2fc80e7f1d25cc23a0e75d878603c387c890b41b025` |
| Anexo | offsets 15914 a 97040 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 97687 (o anexo NÃO está no fim físico) |
| Condição esperada | excedente_nao_mp3 |
| Verificação | bytes 15914..97040 identicos a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
