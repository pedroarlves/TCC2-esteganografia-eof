# EXP002: comparação entre métodos genéricos e análise estrutural do fim lógico

**Data:** 21/10/2026
**Amostras:** as 60 variantes de `corpus/generated/` (15 portadores × clean, mp3_short, mp3_long, non_mp3).
**Execução:** `python3 experiments/EXP002/avalia.py` (na raiz do projeto).
**Arquivos:** `avalia.py` (procedimento), `resultados.csv` (uma linha por amostra, com a saída de cada método), `metricas.md` (tabelas), `log.txt`.

## Métodos comparados
| Método | O que faz | Detecta excedente? | Identifica MP3? | Recupera? |
|---|---|---|---|---|
| `file` (libmagic 5.47) | identifica o tipo pelo início do arquivo | não | se citar MP3/MPEG/ID3/áudio | não |
| `entropia.py` (professor) | busca assinaturas em qualquer posição; entropia > 7,5 | "Entropia alta: Sim" | "Áudio MP3" (assinatura `ID3`) | não |
| `binwalk` 2.4.3 | varredura de assinaturas | não se aplica | assinatura MP3/MPEG em offset > 0 | do 1º MP3 até o fim |
| ingênuo | corta no **primeiro** `FF D9` / `IEND` (+CRC) / `%%EOF` (+EOL) | bytes após o 1º marcador | `ID3` no excedente | todo o excedente |
| estrutural (`analyzer/src/analisador.py`) | fim lógico pela estrutura do formato | bytes após o fim lógico | ID3v2 + 3 quadros MPEG Layer III válidos | todo o excedente |

Regras do método estrutural:
- **JPEG:** percorre os segmentos até o EOI e trata o *byte stuffing* nas varreduras. Se houver segmento MPF, lê o índice MP e inclui as imagens secundárias.
- **PNG:** percorre os chunks pelo comprimento, verifica o CRC de cada um e para no `IEND`.
- **PDF:** o fim é o **último** `%%EOF` precedido de um `startxref` que aponta para uma tabela `xref` ou um objeto válido, mais o EOL opcional.

Verdade de referência: `manifests/corpus.csv`.
- Detecção de anexo: positivo = mp3_short, mp3_long e non_mp3 (45); negativo = clean (15).
- Identificação de MP3: positivo = mp3_short e mp3_long (30); negativo = clean e non_mp3 (30).
- Recuperação íntegra: SHA-256 do recuperado igual ao do MP3 de referência (30 amostras).

## Resultados
**1. Detecção de dado anexado (n = 60)**
| Método | VP | FP | FN | VN | Precisão | Revocação | Taxa de FP |
|---|---:|---:|---:|---:|---:|---:|---:|
| entropia.py | 45 | 15 | 0 | 0 | 75,0% | 100% | 100% |
| ingênuo | 45 | 4 | 0 | 11 | 91,8% | 100% | 26,7% |
| **estrutural** | 45 | **0** | 0 | 15 | **100%** | 100% | **0%** |

**2. Identificação de MP3 (n = 60)**
| Método | VP | FP | FN | VN | Revocação |
|---|---:|---:|---:|---:|---:|
| file | 0 | 0 | 30 | 30 | 0% |
| entropia.py | 30 | 0 | 0 | 30 | 100% |
| binwalk | 30 | 0 | 0 | 30 | 100% |
| ingênuo | 30 | 0 | 0 | 30 | 100% |
| estrutural | 30 | 0 | 0 | 30 | 100% |

**3. Recuperação íntegra do MP3 (n = 30)**
| Método | Íntegros | Taxa |
|---|---:|---:|
| binwalk (carving até o fim) | 30 | 100% |
| ingênuo | 22 | 73,3% |
| estrutural | 30 | 100% |

## Análise
- **Falsos positivos de excedente:**
  - O `entropia.py` acusa todos os 15 arquivos limpos, porque JPEG, PNG comprimido e PDF já têm entropia alta por natureza. O indicador não diferencia anexo de conteúdo legítimo.
  - O método ingênuo erra exatamente nos 4 portadores com estrutura que engana a busca pelo primeiro marcador:
    - JPEG01: a miniatura EXIF termina no offset 6.508, e há a segunda imagem MPF;
    - JPEG05: miniatura EXIF;
    - PNG03: `IEND` falso dentro do `tEXt`, no offset 149;
    - PDF03: atualização incremental (1º `%%EOF`).
  - O método estrutural não teve falso positivo e acertou o fim lógico dos 15 portadores, inclusive o MPF do JPEG01.
- **Recuperação:** o ingênuo falha nesses mesmos 4 portadores (8 amostras MP3), porque inclui no "MP3" bytes legítimos do portador. O estrutural recuperou os 30 MP3 com SHA-256 idêntico à referência.
- **Variante não-MP3:** só o ingênuo e o estrutural indicam o excedente aleatório. O `binwalk` e o `entropia.py` não o sinalizam de forma específica. Os 30 padrões de sincronia MP3 do `NON_MP3.bin` não geraram identificação falsa no estrutural, que exige ID3 válido ou 3 quadros consecutivos.
- **Os métodos genéricos foram bem na identificação de MP3** (`binwalk` e `entropia.py` com 100%). Neste corpus, o MP3 sempre começa com a tag `ID3` e sempre fica no fim do arquivo. Por isso a busca por assinatura e o *carving* até o fim funcionam. A vantagem do método estrutural aparece na **detecção do excedente** (0 falsos positivos) e na **delimitação correta** do que é anexo, e não na identificação do MP3.
- O `file` não identificou nenhum anexo: ele só olha o início do arquivo.

## Limitações
- O corpus é pequeno (15 portadores) e foi construído para cobrir casos estruturais. As taxas não generalizam para arquivos reais.
- Os MP3 usam ID3v2 e ficam sempre no fim físico. Faltam testar MP3 sem ID3 (só quadros), MP3 inserido antes de dados legítimos (ex.: antes da imagem MPF) e PDF com o MP3 seguido de uma nova revisão.
- O critério de PDF aceita EOL após o `%%EOF`. Um anexo que comece com `0x0A` ou `0x0D` teria esse byte atribuído ao PDF.
- O `binwalk` só foi avaliado na identificação e no *carving* até o fim do arquivo, sem extração (`-e`).

## Softwares
Python 3.14 (biblioteca padrão: `struct`, `zlib`, `re`, `hashlib`, `csv`), binwalk 2.4.3, file 5.47, `entropia.py` (professor) com numpy 2.4.6.

## Referências
ITU-T T.81; CIPA DC-007 (MPF); W3C PNG 3rd Ed. (chunks, CRC-32); ISO 32000-2 (§7.5.5 *file trailer*, §7.5.6 atualização incremental, Anexo F linearização); ISO/IEC 11172-3 (cabeçalho de quadro); ID3v2.4.0 (inteiros *synchsafe*); Heffner, C. *binwalk*.

## Reexecução (21/10/2026, depois do EXP005)
- `analisador_v1.py`: cópia congelada da versão 1 do analisador usada neste experimento (SHA-256 `aa38aa51…`, o mesmo registrado no `log.txt`).
- `reexecucao_v2/`: mesmo conjunto de 60 amostras avaliado com o avaliador geral `tools/custom/avalia.py` e a **versão 2** do analisador. As métricas das seções 1 a 3 são **idênticas** às desta versão. A v2 não alterou nenhum resultado do EXP002.
- O avaliador geral só conta a recuperação do método ingênuo quando ele identifica o MP3, como já acontecia com o binwalk e o estrutural. No EXP002 isso não muda nada, porque o ingênuo identificou os 30 MP3.
