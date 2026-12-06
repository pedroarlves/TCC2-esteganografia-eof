# EXP005: anexo seguido de dados legítimos (fora do fim físico)

> **Numeração:** em 19/11/2026 os experimentos foram renumerados para coincidir com o artigo. Este experimento foi executado como **EXP004**; o `log.txt` e os registros do diário de 21/10 mostram o número antigo.

**Data:** 21/10/2026
**Pergunta:** o que acontece quando o arquivo continua depois do anexo, isto é, o MP3 não está no fim físico?
**Execução:**
- `python3 tools/custom/avalia.py --saida experiments/EXP005 --variantes clean mp3_intercalado_short mp3_intercalado_long non_mp3_intercalado --portadores JPEG01 PDF01 PDF02 PDF03 PDF04 PDF05`
- a mesma avaliação com a versão 1 do analisador, em `analisador_v1/` (`--analisador experiments/EXP002/analisador_v1.py`).

**Arquivos:** `resultados.csv`, `metricas.md`, `log.txt` (v2); `analisador_v1/` (mesmas saídas, com a v1).

## Cenários
| Portador | Como foi gerado | O que vem depois do anexo |
|---|---|---|
| PDF01–PDF05 | `tools/custom/anexa` e depois `tools/custom/insere_revisao.py` (pypdf 6.19, revisão incremental com novo `/Title`) | uma **nova revisão** do PDF, simulando um documento editado depois de receber o anexo |
| JPEG01 | `tools/custom/insere_mpf.py`: insere o anexo logo após o EOI da imagem principal e corrige os offsets no índice MP (tag 0xB002) | a **imagem secundária MPF** |

- Os arquivos continuam válidos:
  - **PDF:** `qpdf --check` termina com "operation succeeded with warnings", com o mesmo aviso de xref da pypdf já visto no PDF03. O `pdfinfo` lê o novo título.
  - **JPEG01:** `jpeginfo` OK. O ExifTool encontra a imagem MPF no novo offset (2.320.197), e o SHA-256 dela é idêntico ao da original. Os pixels da imagem principal são idênticos.
- Variantes (`tools/custom/gera_intercalado.sh`): `mp3_intercalado_short`, `mp3_intercalado_long` e `non_mp3_intercalado`, 6 portadores de cada, totalizando 18. Negativos: as 6 variantes `clean` dos mesmos portadores. Total: 24 amostras.
- Verificação na geração: os bytes do anexo, nos offsets registrados em `corpus.csv`, são idênticos ao payload (SHA-256).

## Mudança no analisador (versão 1 → versão 2)
A v1 só olhava o que vinha **depois** do fim lógico. Com a nova revisão no fim do PDF, ou a imagem MPF no fim do JPEG, o fim lógico volta a coincidir com o fim do arquivo, e o anexo fica "dentro" da estrutura. A v2 (`analyzer/src/analisador.py`) acrescenta:
- **PDF:** lê a xref de cada revisão (tabela ou fluxo, com FlateDecode e preditor PNG) para saber onde começa a revisão seguinte. Bytes entre o `%%EOF` de uma revisão e o primeiro objeto da próxima formam uma **lacuna**.
- **JPEG MPF:** bytes entre o EOI da imagem principal e o início da primeira imagem secundária (segundo o índice MP) formam uma **lacuna**.
- **MP3:** o fim do MP3 é delimitado percorrendo os quadros, e não mais "até o fim do arquivo".

A v2 foi validada nos 15 originais (sem regiões suspeitas) e reproduziu as métricas do EXP002 (`experiments/EXP002/reexecucao_v2/`).

## Resultados
| | file | entropia.py | binwalk | ingênuo | estrutural v1 | **estrutural v2** |
|---|---:|---:|---:|---:|---:|---:|
| Dado oculto detectado (de 18) | — | 18 | — | 18 | **0** | **18** |
| Falsos positivos (de 6 limpos) | — | 6 | — | 2 | 0 | **0** |
| MP3 identificados (de 12) | 0 | 12 | 12 | 12 | 0 | **12** |
| Recuperação íntegra, SHA-256 (de 12) | — | — | 0 | 0 | 0 | **12** |

## Análise
- **A v1 do método estrutural falhou em todos os casos:** 0 de 18. Interpretar só o fim lógico **não basta** quando o arquivo continua depois do anexo. Esta é uma limitação real da abordagem "excedente após o fim lógico", e foi o que motivou a v2.
- Os métodos de assinatura (`entropia.py`, `binwalk`, ingênuo) **identificam** o MP3, porque a tag `ID3` continua presente. Mas **nenhum recupera o MP3 íntegro**: o `binwalk` e o ingênuo levam junto os bytes da revisão do PDF ou da imagem MPF que vêm depois.
- A v2 encontrou as 18 lacunas com o tamanho exato do anexo e recuperou os 12 MP3 com SHA-256 idêntico à referência. Nos 6 casos não-MP3, apontou a lacuna sem classificá-la como MP3.
- O ingênuo teve falso positivo nos limpos JPEG01 (miniatura/MPF) e PDF03 (atualização incremental), como no EXP002.

## Limitações
- A lacuna no PDF depende de a revisão seguinte ter uma xref legível. Uma xref corrompida ou ausente faz o analisador ignorar a lacuna.
- No JPEG, só são verificadas as lacunas antes de imagens MPF. Dados dentro de segmentos APPn ou em chunks auxiliares de PNG (ocultação *dentro* da estrutura) estão fora do escopo deste trabalho.
- Apenas um portador JPEG tem MPF (JPEG01). O cenário JPEG tem n = 3.

## Softwares
Python 3.14, pypdf 6.19.0, qpdf 12.4.2, ExifTool 13.55, jpeginfo 1.7.1, ImageMagick 7.1.2-31, binwalk 2.4.3, file 5.47, `entropia.py` (professor).

## Referências
ISO 32000-2:2020, §7.5.4 (tabela xref), §7.5.6 (atualização incremental), §7.5.8 (fluxos de referência cruzada). CIPA DC-007 (índice MP, tag MPEntry 0xB002); ITU-T T.81; W3C PNG (filtros/preditores, usados nos fluxos xref); Garfinkel (2007).
