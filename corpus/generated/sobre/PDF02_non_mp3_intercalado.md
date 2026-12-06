# PDF02_non_mp3_intercalado

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3_intercalado/PDF02_non_mp3_intercalado.pdf` |
| Variante | non_mp3_intercalado |
| Portador | PDF02 (`corpus/original/pdf/PDF02.pdf`, 17929 bytes) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF02.pdf corpus/audio/NON_MP3.bin TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/non_mp3_intercalado/PDF02_non_mp3_intercalado.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 99816 bytes |
| SHA-256 final | `4144ad33b7447c645b758c2692392293e77bbc4733e3c9096f2956b454f58834` |
| Anexo | offsets 17929 a 99055 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 99816 (o anexo NÃO está no fim físico) |
| Condição esperada | excedente_nao_mp3 |
| Verificação | bytes 17929..99055 identicos a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
