# EXP001: reprodução do código do professor (JPEG02 + MP3_SHORT)

**Data:** 21/10/2026
**Objetivo:** reproduzir, **sem alterações**, o gerador `tools/professor/geraEsteganografiaHospdeiroImagemEscondidoAudio.c` e verificar se o MP3 anexado é recuperável de forma íntegra.
**Log completo:** `log.txt` (nesta pasta).

## Entradas
| Arquivo | Origem | Tamanho | SHA-256 |
|---|---|---:|---|
| `hellokitty.jpg` | cópia de `corpus/original/jpeg/JPEG02.jpg` | 2.150.294 | `7e9c91ec…cb37b41` |
| `audio.mp3` | cópia de `corpus/audio/MP3_SHORT.mp3` | 81.127 | `3ac3266f…b24ec23f` |

O programa usa esses nomes fixos e altera o `hellokitty.jpg` **no lugar** (`fopen(..., "rb+")`). Por isso foram usadas cópias.

## Procedimento
1. `gcc -o gera …c` → **falhou** no GCC 16.2.0: `error: return type defaults to 'int' [-Wimplicit-int]`, por causa do `main()` sem tipo de retorno.
2. `gcc -std=gnu89 -Wall -o gera …c` → compilou com 2 avisos (`-Wreturn-type`).
3. `./gera` → "Esteganografia realizada com sucesso...".
4. Recuperação: `tail -c +2150295 hellokitty.jpg > recuperado.mp3`, ou seja, tudo depois do fim lógico original.

## Resultados
| Medida | Valor |
|---|---|
| Tamanho depois | 2.231.422 bytes (SHA-256 `2327f3a4…bc5e51ad`) |
| Bytes anexados | 2.231.422 − 2.150.294 = **81.128** |
| Tamanho do MP3 | **81.127** |
| Diferença | **+1 byte** |
| Fronteira (offset 2.150.292) | `FF D9` (EOI) seguido imediatamente de `49 44 33` (`ID3`) |
| `recuperado.mp3` SHA-256 | `7b26740f…aeba440a` ≠ referência `3ac3266f…b24ec23f` |
| `cmp` | idênticos até o byte 81.127. O recuperado tem **1 byte a mais** no final (`0xAA`, repetição do último byte do MP3) |
| `file` / `jpeginfo -c` | continuam vendo um JPEG normal (`OK`). Não acusam o excedente |
| `exiftool -warning` | nenhum aviso |
| `ffprobe recuperado.mp3` | toca normalmente, 5,0 s |
| `entropia.py` (professor) | "Arquivos embutidos detectados: Imagem JPEG, Áudio MP3"; entropia alta; índice de anomalia 0,01 |

## Análise
- **Defeito no gerador, padrão `while (!feof(f))`:** o `feof()` só fica verdadeiro *depois* de uma leitura que falha. Na última volta do laço, o `fread` não lê nada, mas o `fwrite` grava de novo o conteúdo antigo de `bloco`, que é o último byte. Resultado: **o MP3 anexado sempre tem 1 byte a mais**, e o SHA-256 do áudio recuperado **nunca** bate com a referência.
- O áudio continua tocável, porque decodificadores MP3 ignoram 1 byte extra. A integridade por hash, que é o critério do protocolo, falha.
- O código anexa no **fim físico** (`SEEK_END`). No JPEG02 isso coincide com o EOI. Num arquivo com MPF (JPEG01), o MP3 ficaria depois da segunda imagem.
- Ferramentas comuns (`file`, `jpeginfo`, `exiftool`) **não sinalizam** os dados anexados. O `entropia.py` sinaliza por busca de assinaturas (`ID3`).

## Conclusão
O método do professor é reproduzível (com `-std=gnu89`), mas **não serve como gerador do corpus sem correção**: o byte duplicado impediria validar a recuperação por SHA-256. Ver a proposta de gerador corrigido no diário de 21/10.

## Softwares
GCC 16.2.0 (Debian), coreutils 9.10 (`sha256sum`, `stat`, `tail`, `cmp`), xxd 9.2, file 5.47, jpeginfo 1.7.1, ExifTool 13.55, ffprobe 9.0.2, Python 3.14 (`entropia.py`).

## Referências
- ISO/IEC 9899 (linguagem C), §7.21.10.2 `feof` / §7.21.8.1 `fread`: o indicador de fim de arquivo só é ativado por uma leitura que tenta passar do fim.
- SEI CERT C Coding Standard, FIO34-C / regra sobre `feof` em laços. https://wiki.sei.cmu.edu/confluence/display/c
- ITU-T T.81 (JPEG, EOI); ID3v2.4.0 (cabeçalho `ID3`).
