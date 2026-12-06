# Diário de Laboratório — 21/10/2026

## O que foi feito

### Portadores PNG (PNG01 a PNG05)
- Todos derivados da captura de tela `print.png` (1920x1080 RGB, `corpus/original/jpeg/possiveis/`), com o ImageMagick e a opção `-define png:exclude-chunks=date,time` para não gravar chunks de data.
- Problema: na primeira tentativa a opção foi passada pela variável `N="-define ..."`. O **zsh não divide variáveis em palavras** como o bash, então o `magick` recebeu a opção como um argumento só e falhou ("unrecognized option"). Nenhum arquivo foi gerado. Solução: escrever a opção direto no comando.

| ID | Comando (resumo) | Estrutura | Tamanho | Fim lógico | Excedente |
|---|---|---|---:|---:|---:|
| PNG01 | `cp print.png` (sem alteração) | RGB, 3 chunks (IHDR, IDAT, IEND) | 382.128 | 382.128 | 0 |
| PNG02 | `-alpha set -channel A -evaluate set 60%` | **RGBA**, 17 chunks (cHRM, bKGD, 13 IDAT) | 405.426 | 405.426 | 0 |
| PNG03 | `-set comment "...IEND..."` | RGB + **chunk tEXt com a string "IEND"** | 375.461 | 375.461 | 0 |
| PNG04 | `-interlace PNG` | RGB **entrelaçado Adam7** (7 passes) | 581.769 | 581.769 | 0 |
| PNG05 | `-resize 25% -colors 64 PNG8:` | **Indexado** 480x270, PLTE com 62 cores | 16.353 | 16.353 | 0 |

- Os 5 passam no `pngcheck` sem erros e terminam com `IEND` + CRC `AE 42 60 82`. Todos foram congelados com `chmod 444`.
- PNG01 tem o mesmo SHA-256 do `print.png`, porque é uma cópia exata.
- PNG01, PNG03 e PNG04 têm **pixels idênticos** (mesma assinatura de pixels no ImageMagick): só muda a estrutura do arquivo.
- PNG05 pediu 64 cores, mas a paleta gerada tem 62, porque a imagem reduzida não tinha 64 cores distintas.
- O ImageMagick adiciona por conta própria os chunks `cHRM` e `bKGD` (PNG02 a PNG05).

**Armadilha do PNG03:** a string `IEND` aparece 2 vezes no arquivo:
- **falsa** no offset 141, dentro do texto do chunk `tEXt`;
- **real** no chunk `IEND` do offset 375.449.

Uma busca ingênua pela *primeira* ocorrência de `IEND` cortaria o arquivo no offset 141 e consideraria ~375 KB de dados válidos como "excedente" (falso positivo). Percorrer os chunks (comprimento + tipo + CRC) evita esse erro.

**SHA-256:**
- PNG01: `535b75f714123b37966dc8b440042510dc87a552bb16e58aae68e654ee5f0595`
- PNG02: `212bc128fa100f0637123c2c885090b85a4779549262c541a413778f33d1ab5b`
- PNG03: `d104b61ce69d4c2ae667d9f311aea6a68f0c723681e65dfc4b18526dae52b987`
- PNG04: `7e4d38e0ab223fca8503c2bb338c22ab0ff8aa5b8d1113bca7713c527f8bcce2`
- PNG05: `8e1f143067a2d2bff11561b4431c20e955a5f80ac8b2d15b0687dcd8af920592`

**Pendência nas anotações:** `corpus/original/png/sobre/PNG04` contém os comandos do PNG05, e `sobre/PNG05` contém os do PNG02. É preciso corrigir. Os dados acima foram verificados diretamente nos arquivos.

### Portadores PDF (PDF01 a PDF05)
- Fontes LaTeX guardados em `corpus/original/pdf/fonte/` (`PDF01.tex`, `PDF05.tex`).

| ID | Como foi gerado | Estrutura | Tamanho | `%%EOF` (offsets) | Excedente |
|---|---|---|---:|---|---:|
| PDF01 | `pdflatex` (texto simples) | PDF 1.7, 1 revisão | 15.914 | 15.908 | 0 |
| PDF02 | `magick PNG05.png PDF02.pdf` | PDF 1.3, produtor ImageMagick | 17.929 | 17.923 | 0 |
| PDF03 | PDF01 + **atualização incremental** (pypdf, novo `/Title`) | PDF01 intacto + 654 bytes | 16.568 | **15.908 e 16.562** | 0 |
| PDF04 | `qpdf --linearize PDF01.pdf` | **Linearizado**, `/Linearized` no início | 16.703 | 16.697 | 0 |
| PDF05 | `pdflatex` com `\includegraphics{JPEG04.jpg}` | **JPEG embutido** | 138.198 | 138.192 | 0 |

- Todos terminam em `%%EOF` + `\n` (`0x0A`). O fim de linha depois do `%%EOF` é **permitido** pela especificação e **não** conta como excedente.
- `qpdf --check`: sem erros no PDF01, PDF02, PDF04 e PDF05. Todos foram congelados com `chmod 444`.
- Problema: na primeira tentativa do PDF03, `PdfWriter(clone_from=..., incremental=True)` falhou com `FileNotFoundError: ''`. Com `incremental=True`, a pypdf lê o arquivo de origem pelo primeiro argumento. A forma correta é `PdfWriter('PDF01.pdf', incremental=True)`.

**Achados:**
- **PDF03, dois `%%EOF` legítimos:** os primeiros 15.914 bytes são idênticos ao PDF01, e a atualização acrescenta 654 bytes no final. Um analisador que pare no *primeiro* `%%EOF` classificaria a atualização legítima como excedente (**falso positivo**). O `qpdf --check` deu o aviso *"xref entry for the xref stream itself is missing - a common error handled correctly by qpdf and most other applications"*: é uma pequena imperfeição da xref gerada pela pypdf, tolerada pelos leitores. O analisador também precisa tolerar imperfeições desse tipo.
- **PDF04, linearizado:** tem um só `%%EOF`, mas o `startxref` final aponta para o offset 216, perto do **início** do arquivo. A xref não fica necessariamente no final.
- **PDF05, JPEG completo dentro do PDF:** o JPEG04 inteiro aparece byte a byte nos offsets 482 a 120.955 (`FF D8 FF` … `FF D9`). Uma busca genérica por assinaturas (estilo *carving*) acharia um "JPEG escondido" num PDF legítimo. O arquivo tem 2 `FF D9`: um é o fim do JPEG, e o outro é coincidência dentro de dados comprimidos.

**SHA-256:**
- PDF01: `523ca7b7c29baaeb41401a705351dc98c1774d7c48d4305643dc45ac66f91a4c`
- PDF02: `34521b197f2cc85b39f18e5d2998dbed2b588ac1ea26e0f2ccb9ec5ed2744a0b`
- PDF03: `19b0b83c93c785ea890ebbd0ed3986f030b5dae2ec1efcbbbb48d8fcb2fcc21a`
- PDF04: `a320d6f390162fd02095890fdf3708d605da8fb3cfce96df4a913c1e53b81fae`
- PDF05: `e64c8e1dff0dd5b90e2968d0af74ae102d5fe0caf03f7642de7cf81df4f5e50c`

### Experimento 001: reprodução do código do professor
- Detalhes em `experiments/EXP001/sobre.md` e no `log.txt`.
- JPEG02 + MP3_SHORT, com o código original sem alterações.
- Compilação: **falha** no GCC 16.2 sem `-std=gnu89` (`main()` sem tipo de retorno). Com `-std=gnu89`, compila com avisos.
- **Defeito encontrado:** o laço `while(!feof())` grava o último byte do MP3 **duas vezes**. Foram anexados 81.128 bytes, contra 81.127 do MP3. O MP3 recuperado toca (5 s), mas o **SHA-256 não bate** com a referência.
- `file`, `jpeginfo` e `exiftool` não percebem o anexo. O `entropia.py` o detecta pela assinatura `ID3`.
- Conclusão: o gerador precisa ser corrigido antes de gerar o corpus. O original fica intocado em `tools/professor/` para reprodutibilidade.

### Gerador corrigido e geração das variantes
- **`tools/custom/anexa.c`:** versão corrigida do gerador do professor. O original fica intocado em `tools/professor/`.
  - Mantém o método: anexa no fim físico do hospedeiro.
  - Corrige o laço `while(!feof())`: agora a leitura é controlada pelo retorno do `fread`, em blocos de 4 KB.
  - Recebe os nomes por argumento: `./anexa hospedeiro escondido saida`.
  - **Não altera o hospedeiro**: grava a saída num arquivo novo e se recusa a sobrescrever (`fopen` modo `"wbx"`).
  - `int main` com verificação de erros de leitura e escrita.
  - Compilação: `gcc -std=c11 -Wall -Wextra -pedantic -O2 -o tools/custom/anexa tools/custom/anexa.c`, sem avisos. SHA-256 do fonte: `be951b77215f42528f4d348011c57e26f2fdd65ea86f7fca35ecef8c41eef877`.
  - Teste: JPEG02 + MP3_SHORT resultou em 2.231.421 bytes (o original do professor dava 2.231.422). O anexo extraído tem o SHA-256 do MP3_SHORT, e o prefixo tem o SHA-256 do JPEG02.
- **`corpus/audio/NON_MP3.bin`:** payload da variante de controle.
  - Gerado com `head -c 81127 /dev/urandom`: 81.127 bytes, o mesmo tamanho do MP3_SHORT. Congelado com `chmod 444`.
  - SHA-256 `2ed84b39e83efdf23d044362a4e27d854f19a95e35ce6db33c917a94be67fb06`.
  - Entropia de 7,998 bits/byte. `file` diz "data". Nenhum `ID3`.
  - **Contém 30 pares `FF Ex`/`FF Fx`** que imitam a sincronia de quadro MP3. Um detector baseado só na sincronia pode gerar falsos positivos.
- **`tools/custom/gera_corpus.sh`:** gera as 4 variantes de cada portador em `corpus/generated/{clean,mp3_short,mp3_long,non_mp3}/`, totalizando **60 arquivos** (`chmod 444`). Para cada arquivo, ele:
  - verifica por SHA-256 que o prefixo é idêntico ao portador e o anexo idêntico ao payload;
  - registra em `manifests/corpus.csv` e `manifests/hashes.csv`;
  - cria `corpus/generated/sobre/<ID>.md`;
  - grava o log em `corpus/generated/gera_corpus.log`.
- Na primeira execução, o texto dos campos "payload" e "início do anexo" saiu duplicado, por um erro de expansão de variável no script. O script foi corrigido, a geração desfeita e repetida. **Os 60 SHA-256 foram idênticos nas duas execuções**, ou seja, a geração é determinística.
- O excedente esperado em `corpus.csv` é o excedente legítimo do portador mais o tamanho do payload. Exemplo: JPEG01_mp3_short = 407.378 (MPF) + 81.127 = 488.505 bytes. O anexo começa no offset 2.646.448, depois da segunda imagem MPF, e não no fim lógico (2.239.070).

| Variante | Payload | Qtde | Condição esperada |
|---|---|---:|---|
| clean | nenhum | 15 | igual ao portador (limpo / excedente legítimo) |
| mp3_short | MP3_SHORT.mp3 (81.127 B) | 15 | mp3_anexado |
| mp3_long | MP3_LONG.mp3 (481.114 B) | 15 | mp3_anexado |
| non_mp3 | NON_MP3.bin (81.127 B) | 15 | excedente_nao_mp3 |

### Analisador estrutural e Experimento 002
- **`analyzer/src/analisador.py`** (Python, só a biblioteca padrão): calcula o fim lógico pela estrutura de cada formato e valida o MP3 do excedente.
  - **JPEG:** segmentos até o EOI, mais as imagens MPF.
  - **PNG:** chunks com CRC até o `IEND`.
  - **PDF:** último `%%EOF` com `startxref` válido.
  - **MP3:** ID3v2 mais 3 quadros MPEG Layer III consecutivos.
  - Uso: `python3 analyzer/src/analisador.py ARQUIVO [--extrair SAIDA]`.
  - Validação nos 15 originais: excedente 0 em todos, e fim lógico igual ao registrado no `corpus.csv` (JPEG01: EOI principal em 2.239.070 + 1 imagem MPF; PDF03: 2 revisões).
- **EXP002** (`experiments/EXP002/`, detalhes em `sobre.md`, tabelas em `metricas.md`): 60 amostras × 5 métodos (`file`, `entropia.py`, `binwalk`, ingênuo pelo primeiro marcador, estrutural).

| | entropia.py | ingênuo | binwalk | **estrutural** |
|---|---:|---:|---:|---:|
| Falsos positivos de excedente (de 15 limpos) | 15 | 4 | n/a | **0** |
| Precisão na detecção de excedente | 75,0% | 91,8% | n/a | **100%** |
| Identificação de MP3 (revocação, de 30) | 100% | 100% | 100% | 100% |
| Recuperação íntegra por SHA-256 (de 30) | n/a | 73,3% | 100% | **100%** |

- O `file` não identificou nenhum dos 30 MP3 anexados.
- Os 4 falsos positivos do método ingênuo são exatamente os portadores com armadilha: JPEG01 (miniatura + MPF), JPEG05 (miniatura), PNG03 (`IEND` falso) e PDF03 (atualização incremental). Nesses mesmos portadores, ele também falha na recuperação (8 de 30 MP3).
- **Resultado honesto:** na **identificação** de MP3, o `binwalk` e o `entropia.py` empataram com o estrutural (100%), porque neste corpus o MP3 sempre tem `ID3` e fica no fim do arquivo. A vantagem do estrutural está em **não acusar excedente em arquivos legítimos** (0 FP) e em **delimitar corretamente** o anexo.
- Limitações e próximos testes estão no `sobre.md` do EXP002: MP3 sem ID3, anexo fora do fim físico, corpus pequeno.

### EXP003: MP3 sem a tag ID3
- Payloads `corpus/audio/MP3_SHORT_NOID3.mp3` (81.083 B) e `MP3_LONG_NOID3.mp3` (481.070 B). Foram feitos com `tail -c +45`, que remove os 44 bytes da tag ID3v2. Os quadros MPEG são idênticos aos originais e o áudio continua tocável.
- 30 variantes (`mp3_noid3_short` e `mp3_noid3_long`), geradas com o novo `tools/custom/gera_variante.sh`.
- **Resultado:** sem `ID3`, **nenhum método genérico identifica o MP3**: `file`, `entropia.py`, `binwalk` e ingênuo ficaram em 0/30. O próprio arquivo de assinaturas do binwalk diz *"MP3 audio: There is no unique magic number"*. O estrutural identificou e recuperou **30/30** com SHA-256 idêntico, validando pelos quadros MPEG.

### Analisador versão 2 e EXP004: anexo seguido de dados legítimos
- A v1 foi congelada em `experiments/EXP002/analisador_v1.py` (mesmo SHA-256 do log do EXP002).
- A v2 (`analyzer/src/analisador.py`) acrescenta:
  - **lacunas entre revisões de PDF**, lendo as xref (tabela ou fluxo, FlateDecode e preditor PNG);
  - **lacunas antes de imagens MPF** em JPEG;
  - **delimitação do MP3 pelos quadros**.
- Regressão: a v2 dá excedente 0 nos 15 originais e reproduz as métricas do EXP002 (`experiments/EXP002/reexecucao_v2/`).
- Novos geradores:
  - `tools/custom/insere_revisao.py`: nova revisão incremental de PDF com a pypdf;
  - `tools/custom/insere_mpf.py`: insere o anexo entre a imagem principal e a imagem MPF e corrige o índice MP;
  - `tools/custom/gera_intercalado.sh`.

  São 18 amostras: PDF01–05 e JPEG01 × MP3 curto, MP3 longo e não-MP3. Todas continuam válidas. No JPEG01, a imagem MPF extraída pelo ExifTool é idêntica à original.
- **Resultado:**
  - a v1 **não detectou nenhum** dos 18 anexos, porque o fim lógico coincide com o fim do arquivo;
  - a v2 detectou 18/18 e recuperou os 12 MP3 com SHA-256 idêntico;
  - binwalk e ingênuo identificam o MP3 (pela `ID3`), mas **recuperam 0/12 íntegros**, porque levam junto a revisão do PDF ou a imagem MPF.
- Avaliador geral `tools/custom/avalia.py`, que substitui o `avalia.py` do EXP002 e foi validado reproduzindo as métricas dele. Correção: o método ingênuo só "recupera" quando identifica o MP3, como os outros. Isso não muda o EXP002.

### EXP005: anexos de e-mail (MIME)
- 60 mensagens EML locais em `corpus/eml/` (`tools/custom/gera_eml_corpus.sh` e `gera_eml.py`), com domínio `.invalid` e **nenhum envio**. Registradas nos manifestos, com fichas em `corpus/eml/sobre/`.
- **Resultado:** extração pelo parser `email` do Python e, de forma independente, por `awk` + `base64 -d`. **60/60 idênticos ao original** (SHA-256) nos dois métodos, e a análise estrutural do extraído é igual à do original em 60/60.
- Buscar `ID3` na mensagem **sem decodificar o MIME** não funciona: "acertou" 27/30, mas também "achou" em **16/30 mensagens sem MP3**. É coincidência do alfabeto base64; a `ID3` real vira `SUQz`, `lEMw` ou `JRDM`.

### EXP006: leitores, ferramentas de triagem e tempo
- 108 arquivos gerados, testados em:
  - leitores: djpeg, ImageMagick, Ghostscript, pdftoppm e MuPDF;
  - ferramentas de triagem: jpeginfo, pngcheck, qpdf e ExifTool.
- O "alerta novo" só conta avisos que não aparecem na versão limpa do mesmo portador.
- **Resultado:**
  - todos os leitores abriram **108/108**;
  - JPEG: nenhuma ferramenta avisa;
  - PNG: o `pngcheck` e o ExifTool avisam e **nomeiam** os dados depois do `IEND` (25/25, 0 FP);
  - PDF com anexo no fim: qpdf, ExifTool e MuPDF acusam **xref quebrada/arquivo danificado** (25/25), sem dizer que há dados anexados;
  - PDF intercalado: **nenhuma** ferramenta acusa o anexo.
- Tempo: o analisador estrutural levou de 0,2 a 0,9 ms por arquivo (mediana; máximo de 3 ms em arquivos de até 7,5 MB), contra 0,5 a 1 s do binwalk.

### Quadro-resumo dos experimentos
| Exp. | Pergunta | Amostras | Resultado principal |
|---|---|---:|---|
| EXP001 | O gerador do professor reproduz? | 1 | Reproduz com `-std=gnu89`, mas **duplica o último byte**: o SHA-256 do MP3 nunca bate. Gerador corrigido. |
| EXP002 | Métodos genéricos × estrutural, anexo no fim | 60 | Estrutural: **0 FP** de excedente (ingênuo: 4; `entropia.py`: 15). Recuperação íntegra: estrutural e binwalk 30/30, ingênuo 22/30. |
| EXP003 | MP3 sem `ID3` | 45 | Genéricos: **0/30**. Estrutural: **30/30** identificados e íntegros. |
| EXP004 | Anexo seguido de dados legítimos | 24 | Estrutural v1: 0/18. **v2: 18/18**, 12/12 íntegros. Binwalk e ingênuo: 0/12 íntegros. |
| EXP005 | Transporte MIME (EML) | 60 | Bytes preservados **60/60**. Assinatura na mensagem bruta não é confiável (16/30 FP). |
| EXP006 | Leitores, triagem e tempo | 108 | Tudo abre (108/108). JPEG: silêncio total. PNG: pngcheck/ExifTool avisam. PDF: "dano" no fim, silêncio se intercalado. Estrutural < 3,1 ms/arquivo. |

**Observação sobre as pastas:** os experimentos estão em `experiments/EXP001` a `EXP006`. As pastas planejadas no README (`001_baseline`, `002_jpeg`, `003_png`, `004_pdf`, `005_mime`) continuam vazias. A correspondência é: 001_baseline = EXP001; 002/003/004 = EXP002–EXP004, que avaliam os três formatos juntos; 005_mime = EXP005.

**Não realizado:** o teste com PDF assinado digitalmente, previsto na proposta como adicional "caso haja tempo".

## Softwares utilizados (citar no artigo)

| Software | Versão | Uso |
|---|---|---|
| ImageMagick (`magick`) | 7.1.2-31 | Geração dos PNG02–05 e do PDF02, comparação de pixels |
| pdfTeX / TeX Live (`pdflatex`) | 1.40.29 / 2026 | Geração do PDF01 e do PDF05 |
| pypdf | 6.19.0 | Atualização incremental (PDF03) |
| qpdf | 12.4.2 | Linearização (PDF04) e `--check` |
| pdfinfo (poppler-utils) | 26.07.0 | Metadados dos PDF |
| GCC (Debian) | 16.2.0 | Compilação do gerador do professor (`-std=gnu89`) |
| cmp (GNU diffutils) | — | Comparação byte a byte do MP3 recuperado |
| GNU Bash | — | Script `gera_corpus.sh` |
| /dev/urandom (kernel Linux) + `head` (coreutils 9.10) | — | Payload aleatório `NON_MP3.bin` |
| binwalk | 2.4.3 | Método genérico de varredura de assinaturas (EXP002) |
| numpy | 2.4.6 | Dependência do `entropia.py` |
| Python `email` (biblioteca padrão) | 3.14 | Geração e extração das mensagens EML |
| GNU coreutils `base64` / GNU awk | 9.10 / — | Extração independente do anexo MIME |
| Ghostscript | 10.08.0 | Leitor de PDF (EXP006) |
| pdftoppm (poppler) | 26.07.0 | Leitor de PDF (EXP006) |
| MuPDF (`mutool draw`) | 1.28.2 | Leitor de PDF (EXP006) |
| djpeg (libjpeg-turbo) | 3.1.3 | Leitor de JPEG (EXP006) |
| pngcheck | 4.0.1 | Integridade e listagem de chunks do PNG |
| file (libmagic) | 5.47 | Identificação de formato |
| xxd (vim) | 9.2.0858 | Inspeção hexadecimal |
| Python | 3.14 | Contagem de ocorrências de `IEND` |
| sha256sum (GNU coreutils) | 9.10 | SHA-256 |
| zsh | (shell do Kali) | Observação: não divide variáveis em palavras |

## Referências (citar no artigo)

- W3C. *Portable Network Graphics (PNG) Specification (Third Edition)*, 2025. Estrutura de chunks, IEND, tEXt, Adam7, PLTE.
- ISO/IEC 15948:2004. *Portable Network Graphics (PNG): Functional specification*.
- ImageMagick Studio LLC. *ImageMagick*. https://imagemagick.org
- Roelofs, G. et al. *pngcheck*. http://www.libpng.org/pub/png/apps/pngcheck.html
- NIST. *FIPS 180-4: Secure Hash Standard (SHS)*, 2015.
- ISO 32000-2:2020. *Document management — Portable document format — Part 2: PDF 2.0*. Atualização incremental, linearização (Anexo F), `%%EOF`, `startxref`.
- Adobe Systems. *PDF Reference, sixth edition (PDF 1.7)*, 2006.
- Berkenbilt, J. *qpdf*. https://qpdf.readthedocs.io
- pypdf contributors. *pypdf documentation*. https://pypdf.readthedocs.io
- Thành, H. T. et al. *pdfTeX*. https://www.tug.org/applications/pdftex/
- ISO/IEC 9899:2011 (C11). §7.21.8.1 `fread`, §7.21.10.2 `feof`, §7.21.5.3 `fopen` (modo exclusivo `x`).
- SEI CERT C Coding Standard. *FIO34-C* e recomendações sobre `feof` em laços de leitura. https://wiki.sei.cmu.edu/confluence/display/c
- ID3.org. *ID3 tag version 2.4.0 — Main Structure* (cabeçalho `ID3`).
- ISO/IEC 11172-3:1993 (MPEG-1 Audio Layer III): palavra de sincronia de quadro (11 bits em 1).
- Heffner, C. *binwalk: firmware analysis tool*. https://github.com/ReFirmLabs/binwalk
- Garfinkel, S. *Carving contiguous and fragmented files with fast object validation*. Digital Investigation, v. 4S, p. 2-12, 2007 (validação de objetos no *carving*, base do critério de validar o MP3 por quadros).
- ISO 32000-2:2020, §7.5.4 (tabela xref), §7.5.5 (*trailer*), §7.5.6 (atualização incremental), §7.5.8 (fluxos de referência cruzada, preditores).
- RFC 2045 e RFC 2046 (MIME: base64, multipart/mixed); RFC 2183 (Content-Disposition); RFC 5322 (formato da mensagem); RFC 4648 (base64); RFC 2606 (domínio `.invalid`).
- Artifex. *Ghostscript* e *MuPDF*. https://ghostscript.com , https://mupdf.com
- freedesktop.org. *Poppler* (pdftoppm). https://poppler.freedesktop.org

## Próximos passos

- **Corpus de portadores completo: 15 de 15** (5 JPEG, 5 PNG, 5 PDF) + 2 MP3 de referência, todos com SHA-256 em `manifests/`.
- EXP001 feito: o gerador do professor duplica o último byte.
- Gerador corrigido (`tools/custom/anexa.c`) e **60 variantes geradas e verificadas** (`corpus/generated/`).
- Analisador estrutural criado (v1 → v2) e **EXP002 a EXP006 executados**. O quadro-resumo está acima, e os detalhes ficam no `sobre.md` de cada experimento.
- Corpus final: 15 portadores, 5 payloads de referência, 108 variantes geradas e 60 mensagens EML, com 249 hashes registrados.
- Próximo: **escrita do artigo** (metodologia, resultados EXP001–EXP006, limitações). Pendentes opcionais: PDF assinado digitalmente; visualizadores gráficos.

### Artigo: 3ª versão (Ponto de Controle 3)
- `paper/versao-1/main.tex` + `referencias.bib`, no modelo SBC (`sbc-template.sty`, `sbc.bst`). Compila com pdflatex + bibtex em **14 páginas**; o regulamento pede de 10 a 16.
- Seções: Introdução; Referencial Teórico e Revisão de Literatura; Metodologia; Implementações e Testes; Resultados e Análises (com discussão e ameaças à validade); Conclusões e Trabalhos Futuros; Declaração de uso de IA; Referências.
- Referências (44): as dos trabalhos anteriores (TCC-I, proposta e versão anterior do artigo), as dos softwares usados e as normas e especificações dos formatos, todas citadas no texto:
  - ITU-T T.81 (1992);
  - ISO 32000-2 (2020);
  - CIPA DC-007 (2009);
  - ISO/IEC 11172-3 (1993);
  - ID3v2.4.0 (Nilsson, 2000);
  - RFC 2045 e RFC 2046 (1996);
  - Garfinkel (2007).
- **Escopo desta entrega:** só a matriz principal de 60 variantes. O artigo apresenta EXP001, EXP002, EXP005 e EXP006; o EXP006 foi recalculado só para as 60 variantes, a partir do mesmo `resultados.csv`. O EXP003, o EXP004 e a extensão do analisador para lacunas (v2) ficam para a próxima entrega. São 138 arquivos registrados nesta etapa: 15 portadores, 3 payloads, 60 variantes e 60 EML.
- Regulamento do TCC copiado para `docs/Regulamento_TCC_CC.pdf`.

### Organização do laboratório
- **Removido** (vazio ou sem uso):
  - pastas `experiments/001_baseline` a `005_mime`, `results/` e `analyzer/tests/`;
  - `paper/versao-0/` (arquivos vazios) e `.venv/` (só tinha o pip);
  - restos de compilação do LaTeX em `corpus/original/pdf/fonte/` (`.aux`, `.log` e PDFs idênticos aos originais; os `.tex` foram mantidos);
  - `possiveis/IMG_20261018_210255.jpg`, cópia idêntica do JPEG05 (`cmp`);
  - executável `experiments/EXP001/gera`.
- README atualizado com a estrutura atual (`experiments/EXP001`–`EXP006`, `docs/diario/`, `paper/versao-1`).
- **Preenchidos:**
  - `docs/protocolo-experimental.md` (escopo, corpus, custódia, geração, métodos, métricas e execução);
  - `docs/decisoes-tecnicas.md` (D01–D12);
  - `analyzer/requirements.txt` (sem dependências externas). Os arts. 6º a 11 exigem **declarar o uso de IA**, com ferramenta, finalidade e seções. A declaração foi incluída no artigo; falta preencher a versão do ChatGPT.
- Corrigir as anotações `sobre/PNG04` e `sobre/PNG05`.
