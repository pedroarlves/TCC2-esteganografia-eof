# PDF04_non_mp3_intercalado

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/non_mp3_intercalado/PDF04_non_mp3_intercalado.pdf` |
| Variante | non_mp3_intercalado |
| Portador | PDF04 (`corpus/original/pdf/PDF04.pdf`, 16703 bytes) |
| Payload | `corpus/audio/NON_MP3.bin` (81127 bytes, SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`) |
| Comando | `tools/custom/anexa corpus/original/pdf/PDF04.pdf corpus/audio/NON_MP3.bin TMP; python3 tools/custom/insere_revisao.py TMP corpus/generated/non_mp3_intercalado/PDF04_non_mp3_intercalado.pdf 'revisao posterior ao anexo'` |
| Tamanho final | 98470 bytes |
| SHA-256 final | `f2e3c05060840be895a71a6436dc39a9bb6df035fd199f6ab98f1732f35f69c4` |
| Anexo | offsets 16703 a 97829 |
| Depois do anexo | nova revisao incremental do PDF |
| Fim lógico do arquivo final | 98470 (o anexo NÃO está no fim físico) |
| Condição esperada | excedente_nao_mp3 |
| Verificação | bytes 16703..97829 identicos a NON_MP3.bin (SHA-256) |
| Data | 2026-10-21 |
