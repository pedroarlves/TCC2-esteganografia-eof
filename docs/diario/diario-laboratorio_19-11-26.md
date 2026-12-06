# Diário de Laboratório — 19/11/2026

## O que foi feito

### Alteração no analisador
- `analyzer/src/analisador.py` apareceu modificado às 11:32, com SHA-256 `4fc5fc92…` em vez de `11f7061e…` (versão dos experimentos de 21/10).
- Regressão: a avaliação das 60 variantes foi executada de novo. **Métricas idênticas** às de `experiments/EXP002/reexecucao_v2/metricas.md`.
- Causa: a versão de 21/10 foi reconstruída a partir dos registros de 21/10 (hash `11f7061e…` confirmado) e comparada com a atual. A única diferença era um **erro de digitação no comentário** inicial ("determina" → "la rmina"), sem efeito no código. Provável digitação acidental com o arquivo aberto em um editor.
- O erro foi desfeito e o arquivo voltou ao SHA-256 `11f7061e7eee136f`, o mesmo dos logs. As fichas de exame foram geradas de novo com essa versão, com os mesmos resultados.

### Renumeração dos experimentos (para coincidir com o artigo)
| Número atual | Número anterior (diário de 21/10 e logs) | Experimento |
|---|---|---|
| EXP001 | EXP001 | Reprodução do gerador de referência |
| EXP002 | EXP002 | Métodos genéricos × estrutural (60 variantes) |
| **EXP003** | EXP005 | Anexos de e-mail (EML/MIME) |
| **EXP004** | EXP006 | Leitores, triagem e tempo |
| **EXP005** | EXP004 | Teste adicional: anexo seguido de nova revisão incremental do PDF (parte JPEG/MPF fora do artigo) |
| **EXP006** | EXP003 | MP3 sem a etiqueta ID3 (complementar, fora do artigo) |

- Pastas renomeadas. Referências atualizadas em README, protocolo, decisões técnicas, `sobre.md` e `metricas.md`. Cada `sobre.md` renomeado ganhou uma nota com o número antigo.
- `log.txt` e diários anteriores **não** foram alterados (registro histórico).
- `experiments/EXP003/executa.py` e `EXP004/executa.py` passaram a deduzir a pasta de saída da própria localização, então o SHA-256 deles mudou em relação aos logs.

### Escopo do artigo
- Decisão: o artigo contém apenas o que está previsto na proposta. Ficam fora o EXP006 (MP3 sem ID3), o caso JPEG/MPF do EXP005 e a extensão para JPEG. A parte de PDF do EXP005 entra como **teste adicional** de PDF com atualização incremental, separada das métricas principais, como prevê a proposta (seção 6). Detalhes em D12, em `decisoes-tecnicas.md`.

### Fichas de exame (proposta: objetivo 8 e seção 8.3)
- `tools/custom/gera_fichas.py` gerou 60 fichas em `exames/fichas/<ID>.md`, o resumo em `exames/fichas.csv` e os 30 áudios recuperados em `exames/recuperados/` (somente leitura). O log está em `exames/gera_fichas.log`.
- Cada ficha tem duas partes:
  - **Exame** (antes de consultar o manifesto): SHA-256 antes e depois, tipo e tamanho, fim lógico, regiões fora da estrutura, classificação preliminar, evidências de áudio (ID3, quadros MPEG, ffprobe), SHA-256 do excedente e do áudio recuperado, ferramentas e versões;
  - **Conferência** com a verdade de referência.
- Resultado:
  - 60/60 classificações de dado fora da estrutura corretas;
  - 60/60 identificações de MP3 corretas;
  - **30/30 recuperações íntegras**, com durações pelo ffprobe de 5 s (15) e 30 s (15), iguais às referências;
  - 60/60 arquivos inalterados após o exame.
- As fichas ainda **não** foram incluídas no artigo.

### Modelo de relatório técnico-pericial (proposta: objetivo 8 e produto 7)
- `docs/modelo-relatorio-tecnico-pericial.md`. Separa as três conclusões possíveis:
  - 6.1, dados fora da estrutura (constatação estrutural);
  - 6.2, áudio identificado e recuperado (constatação técnica);
  - 6.3, hipótese investigativa (fora do alcance do exame).

  Tem também quesitos, cadeia de custódia, limitações e anexos de integridade e de operações.
- Ainda **não** foi incluído no artigo.

### Artigo (`paper/versao-1/main.tex`): ajustes para o 4º Ponto de Controle
- O `main.tex` do disco foi substituído pela versão atual, editada à mão, e a anterior foi guardada como cópia.
- Substituições sobre o gerador (Seções 4.1 e 4.2 e conclusão), com linguagem de "adaptação".
- Resumo e abstract reescritos com contexto, problema, objetivo, metodologia, resultados e conclusão (até 10 linhas).
- Seção 2 renomeada para "Revisão de Literatura e Trabalhos Correlatos".
- Retiradas todas as menções a "próxima versão", "até esta etapa" e "testes complementares".
- Conclusão com parágrafo de limitações e de trabalhos futuros.
- Compila em 14 páginas, sem erros.
- **Teste adicional incluído no artigo (Seção 5.4, EXP005):** PDF com atualização incremental depois do anexo, só com os PDFs (20 amostras: 15 com anexo, 10 delas MP3, e 5 limpas), separado das métricas principais, como prevê a proposta (seção 6).
  - A análise só do trecho após o fim lógico detectou 0 de 15. Com a cadeia de revisões: 15 de 15, 0 falso positivo, 10 de 10 recuperações íntegras. Binwalk e ingênuo: 10 MP3 identificados, 0 íntegros.
  - Os 15 PDFs abrem nos três leitores sem alerta atribuível ao anexo.
  - Números tirados de `experiments/EXP005/resultados.csv` (v2) e `analisador_v1/resultados.csv`, filtrando formato = PDF.
  - Para isso, as pastas EXP005 e EXP006 foram trocadas: o teste adicional ficou como EXP005, igual ao artigo.
  - O artigo passou a ter **15 páginas**.
- **Matriz por formato e ffprobe no artigo** (proposta, seção 8.3: sensibilidade por formato e especificidade; seção 7.3: confirmação por analisador de mídia):
  - Tabela 5 do EXP002: VP, FP, FN, VN, sensibilidade, especificidade e recuperação íntegra por formato.
  - Especificidade: estrutural 100% nos três formatos; ingênuo 60% (JPEG), 80% (PNG) e 80% (PDF); `entropia.py` 0%.
  - Recuperação íntegra do ingênuo: 6, 8 e 8 de 10.
  - Frase sobre o ffprobe: os 30 áudios recuperados têm fluxo MP3 válido de 5 s ou 30 s (`exames/fichas.csv`).
  - Os números vêm de `experiments/EXP002/reexecucao_v2/resultados.csv`. O artigo continua com 15 páginas.
- **Cópia externa (Overleaf):** todas as alterações do dia foram aplicadas também na versão mantida fora do projeto: substituições do gerador, ajustes do 4º Ponto de Controle, teste adicional (12 trechos) e matriz por formato com o ffprobe. A versão de referência é `paper/versao-1/main.tex`. As cópias de segurança das versões anteriores ficaram fora do projeto.
- Estado final: compila sem erros, **15 páginas**, 44 referências (todas citadas), resumo com 10 linhas e abstract com 9.

### Comentário do Canvas (4º Ponto de Controle)
- Texto preparado com dois campos: "Atividades desenvolvidas desde o último Ponto de Controle" (revisão do artigo, validação pelo ffprobe, fichas de exame, modelo de relatório e organização do laboratório) e "Atividades planejadas até a apresentação à banca" (correções do orientador, apresentação, decisão sobre fichas e modelo no texto, versão final após a defesa).

### Testes manuais (noite)
- **Visualizadores gráficos** (proposta: resumo, objetivo 5, seção 8.3), nas 60 variantes, comparando portador por portador com a variante limpa:
  - Ristretto 0.14.0 (40 imagens): 40/40 abriram, iguais ao limpo, sem aviso;
  - Atril 1.28.4 (20 PDFs): 20/20 abriram, iguais ao limpo, sem aviso;
  - Firefox ESR 153.4.0 (60 arquivos): 60/60 abriram, iguais ao limpo, sem aviso.
  - Registro: `experiments/EXP004/manual_visualizadores.csv`.
- **Reprodução controlada** (proposta: objetivo 6), dos 30 áudios em `exames/recuperados/`:
  - feita com o mpg123 1.33.7, em fone Bluetooth;
  - 30/30 tocaram, com a duração certa (5 s / 30 s) e o som igual ao da referência;
  - registro: `exames/manual_reproducao.csv`.
- Para usar o fone, foi preciso ligar o serviço de Bluetooth (`sudo systemctl enable --now bluetooth`), que vem desativado no Kali. O pareamento foi feito pelo blueman e a saída de áudio escolhida no pavucontrol.
- Observação: o PDF02 aparece só como imagem (é o PNG05 convertido); o PDF03 e o PDF04 mostram o texto "Amostra PDF01" (derivam do PDF01). Ambos são esperados.
- **Artigo atualizado com os testes manuais:**
  - Tabela 1: duas linhas novas, com os visualizadores gráficos (Ristretto, Atril, Firefox) e o mpg123;
  - Seção 3.5: reprodução controlada como parte da validação do áudio;
  - EXP002: os 30 áudios recuperados soaram idênticos à referência (mpg123);
  - EXP004: as 60 variantes abriram nos três visualizadores, sem aviso e com aparência idêntica à limpa;
  - Ameaças à validade, limitações e trabalhos futuros: sai "abertura avaliada apenas em linha de comando"; a limitação passa a ser uma única plataforma (Kali); como trabalho futuro, outras plataformas e clientes de e-mail;
  - Bibliografia: + ristretto, atril, firefox, mpg123 (48 referências).
- **Tabela do EXP005** estava 43 pt mais larga que a margem. Os rótulos foram encurtados e o problema sumiu.
- **Problema de compilação local:** o Kali não tem o pacote `texlive-lang-portuguese`. Com ele ausente, `\usepackage[brazil]{babel}` dá "Unknown option 'brazil'" (o babel atual considera 'brazil' obsoleto e precisa dos arquivos de português). Para conferir, o artigo foi compilado numa cópia com `\usepackage{babel}` + `\babelprovide[import, main]{brazilian}`: sem erros, **16 páginas** (última página só com referências). O `main.tex` foi mantido com `[brazil]`, que funciona no Overleaf. Para compilar localmente: `sudo apt install texlive-lang-portuguese`.

### Revisão das referências (noite)
Quatro revisões externas foram analisadas. Cada afirmação foi conferida nas fontes (Crossref, arXiv, NIST, repositórios institucionais) e no laboratório.
- **Corrigido na bibliografia:**
  - Garfinkel, *Anti-Forensics*: 2006 → **2007**, ICIW, Monterey. Passou a ser `garfinkel:2007a`; o de *carving* é `garfinkel:2007b`.
  - "Chen and Liang 2019" → **Li, Qin e Min (2019)**, IEEE TCSS 6(6):1433–1441. Os autores estavam errados.
  - "Murat Gül 2017" → **Gül e Kuğu (2017)**, IDAP, pp. 1–6.
  - Dunsin et al. 2023 → **2024**, FSI: Digital Investigation 48:301675, com os quatro autores.
  - Nayerifard et al.: "Cornell University" → **arXiv:2306.04965**, com os quatro autores.
  - Guttman et al.: "Steve Williams" → **Shannan Williams** (NIST). Erro que nenhuma das revisões externas apontou.
  - Harichandran ("CuFA" e coautores), Reedy, Karampidis, Conlan e Garfinkel 2007b: completados com volume, páginas e DOI.
  - CPP: acrescentado "incluídos pela Lei nº 13.964/2019".
  - binwalk: o link agora aponta para o fork **OSPG/binwalk**, de onde vem a 2.4.3 usada no Kali.
  - **Studiawan et al.** foi retirado: o artigo (logs de sistemas operacionais, 2019) não sustentava a frase em que era citado.
- **Corrigido no texto, onde a fonte não sustentava a afirmação:**
  - Gül e Kuğu: "quatro categorias" → "revisam técnicas específicas e propostas de mitigação";
  - Dunsin e Nayerifard: "desafios de interpretabilidade" → "limitações e lacunas de pesquisa";
  - Garfinkel 2007a: "principais classificações" → "discute técnicas, detecção e contramedidas";
  - Conlan: categorias reescritas (ocultação de dados, eliminação de artefatos, ofuscação de rastros);
  - Reedy: frase baseada no resumo (evidências em sistemas embarcados).
- **Outros ajustes:**
  - "garante" → "permitiu recuperar";
  - "hipótese confirmada" → "os resultados suportam";
  - `file` apresentado como linha de base, e o critério de recuperação do binwalk explicitado como definição deste experimento;
  - marcadores RST (FF D0–D7) citados no JPEG;
  - legenda da Tabela 5 corrigida;
  - os dois parágrafos "Na identificação do MP3" foram unidos;
  - frase sobre a inspeção visual na Discussão;
  - limitações da Conclusão reduzidas, com remissão à Discussão.
- **Rejeitado, com verificação:**
  - "o PDF04 tem dois %%EOF": o arquivo tem **um**, no offset 16.697, e os números do método ingênuo estão certos;
  - "75.0%", "tExt" e "URLs quebradas": o LaTeX já estava correto, e as quebras eram artefatos de extração de texto do PDF;
  - "Reedy é sobre IA", "Studiawan é Automatic log parser", "Garfinkel 2006 é outro artigo": falso.
- Resultado: 47 referências, todas citadas e conferidas. Compila sem erros, com 16 páginas (no Kali, sem o pacote de português). Novo `paper/overleaf_versao-1.zip`.

### Segunda rodada de revisões externas
- Aplicado:
  - Conlan: "entre outras categorias" (a taxonomia tem mais categorias do que as três citadas);
  - Reedy: "cada vez mais evidências digitais estão armazenadas em sistemas embarcados", fiel ao resumo do artigo ("more digital evidence is stored on embedded systems");
  - legenda da Tabela 4 explica o "--" (não se aplica ao método);
  - declaração de uso de ferramentas: "ChatGPT (OpenAI)", sem o nome do modelo.
- Rejeitado, com verificação:
  - PDF04 com dois %%EOF: medido de novo, tem **um**;
  - "por SOI/EOI": o texto diz "par";
  - reescrever a hipótese: ela é a da proposta;
  - "pp. 77–84" no Garfinkel 2007a: não confirmado em nenhuma fonte.
- Observação: uma das revisões leu uma versão antiga do PDF (ainda com "Chen and Liang" e "Cornell"). Conferir se o Overleaf tem o `referencias.bib` atualizado.
- Compila sem erros, com 16 páginas e 47 referências. Novo `paper/overleaf_versao-1.zip`.

### Menções ao orientador e à proposta retiradas do artigo
- O leitor do artigo não conhece a proposta nem o orientador. Sete trechos foram reescritos:
  - introdução;
  - corpus;
  - métodos (`entropia.py` e os três níveis);
  - reprodução do gerador;
  - teste adicional;
  - trabalhos futuros.
- O gerador passa a ser chamado de "gerador de referência" e o `entropia.py` de "script de triagem em Python". Ficaram "propostas de mitigação" (Gül e Kuğu) e "proposta por Garfinkel", que têm outro sentido.
- Compila sem erros, com 16 páginas. Zip atualizado.

### Versão editada à mão e correção das Tabelas 3 e 4
- O `main.tex` foi editado à mão. A única mudança de conteúdo foi a pergunta do EXP001 na Tabela 3 ("O gerador de referência é reproduzível?"), aplicada no laboratório.
- Tabelas 3 e 4 "flutuavam" para o topo da página seguinte: a Tabela 3 aparecia já dentro da Seção 5, e a Tabela 4 antes do texto que a apresenta. Correção:
  - pacote `float`, com as duas tabelas fixadas no lugar com `[H]`;
  - coluna "Pergunta" da Tabela 3 alargada (8,4 → 10,6 cm), para cada linha caber inteira.
- Compila sem erros, 16 páginas. Zip atualizado.

### Revisão visual das sete tabelas
- Tabelas 1, 2, 5 e 7: ok.
- Tabela 6 entrava no topo da página 11 no meio de uma frase (o parágrafo do EXP004 era cortado entre as páginas 10 e 11). Ela foi movida para depois dos parágrafos do EXP004, fixada com `[H]` e recebeu linhas separando os cenários (`\midrule`).
- Compila sem erros, 16 páginas. Zip atualizado.

### Revisão do layout (16 páginas)
- Figura 1 e estrutura geral: ok. O espaço no fim da página 2 é normal: a seção não começa no rodapé.
- Quebras de linha corrigidas: códigos hexadecimais (`FF~D8`… com espaço inseparável, 7 ocorrências), `\mbox{SHA-256}` (14) e `\mbox{158-A}` / `\mbox{158-F}`.
- Wohlin et al. (2012) completado com os seis autores e o DOI.
- Correção de omissão: na versão editada à mão, o "(anexa.c)" da Seção 4.2 tinha sido retirado, e isso não havia sido aplicado no laboratório. Aplicado agora. Outras 41 frases da versão editada à mão foram conferidas e coincidem.
- Compila sem erros, 16 páginas. Zip atualizado.

### Versão final (PDF de 19/11, 23:12)
- Foram gerados `TCC_VERSÃO_FINAL.pdf` (16 páginas) e `TCC_VERSaO_FINAL.docx`.
- Comparação frase a frase com o laboratório: foram **retirados de propósito** o parágrafo "Ameaças à validade" (Discussão) e o parágrafo da Conclusão que remetia às limitações. O laboratório foi atualizado da mesma forma.
  - Observação: o 4º Ponto de Controle pede "limitações identificadas" na Conclusão. A decisão foi mantida.
- Esse PDF ainda usa o `referencias.bib` anterior (Wohlin "et al.", sem DOI). O laboratório mantém o `.bib` corrigido, e é preciso subi-lo no Overleaf.
- DOCX: conversão incompleta. Faltam as Tabelas 1, 2, 3 e 6 (colunas de largura fixa), a Figura 1 (TikZ), as legendas e o título "Referências". Não usar: o Canvas aceita só PDF.
- Laboratório: compila sem erros, 16 páginas. Zip atualizado.

### Versão em Word
- O pandoc 3.11 foi instalado. Gerado `paper/word/TCC_versao_word.docx` (cópia em `~/Downloads`), com as 7 tabelas, a Figura 1 (como imagem), 8 legendas, citações resolvidas e 47 referências. O procedimento está em `paper/word/LEIAME.md`.
- O Word é só apoio. A entrega continua sendo o PDF do LaTeX.

## Softwares utilizados (citar no artigo)
| Software | Versão | Uso |
|---|---|---|
| Python (`hashlib`, `csv`) | 3.14.8 | Fichas de exame |
| ffprobe (FFmpeg) | 9.0.2-1 | Leitura do áudio recuperado (duração, codec, amostragem) |
| file (libmagic) | 5.47 | Tipo do arquivo nas fichas |
| binwalk | 2.4.3 | Regressão da avaliação |
| pdfTeX / TeX Live | 1.40.29 / 2026 | Compilação do artigo |
| pypdf | 6.19.0 | Revisões incrementais do teste adicional (geradas em 21/10; citada no artigo) |
| Ghostscript / pdftoppm / MuPDF | 10.08 / 26.07 / 1.28.2 | Abertura dos PDFs do teste adicional (dados de 21/10) |
| Ristretto | 0.14.0 | Visualizador gráfico de imagens (teste manual) |
| Atril | 1.28.4 | Visualizador gráfico de PDF (teste manual) |
| Firefox ESR | 153.4.0 | Visualizador de JPEG, PNG e PDF (pdf.js) (teste manual) |
| mpg123 | 1.33.7 | Reprodução controlada dos áudios recuperados |
| BlueZ / blueman / PipeWire | 2.4.4 (blueman) | Saída de áudio por fone Bluetooth |
| pandoc | 3.11 | Conversão do artigo para Word (apoio) |

## Referências (citar no artigo)
- Proposta do TCC-II (seções 5.2, 8.1 e 8.3): campos da ficha de exame, exame antes da consulta à verdade de referência, modelo de relatório.
- Brasil. Código de Processo Penal, arts. 158-A a 158-F (cadeia de custódia), usado no modelo de relatório.
- Guttman et al. (2022), NISTIR 8387 (preservação da evidência), usado no modelo de relatório.
- Adobe (2006), PDF Reference 1.7, e ISO 32000-2:2020: cadeia de revisões, xref e atualização incremental, citadas no teste adicional.
- Proposta do TCC-II, seção 6 ("Documentos PDF com atualizações incrementais [...] serão tratados como testes adicionais") e seção 7.2 ("%%EOF deve ser interpretada com a cadeia de revisões"): base do teste adicional.

## Próximos passos
- Prazo do 4º Ponto de Controle (versão para a banca): **23/11/2026**. Bancas de 02 a 10/12/2026.
- Conferir se a cópia externa do artigo (Overleaf) está igual ao laboratório (comparar com `paper/versao-1/main.tex`).
- Enviar ao orientador para revisão e autorização; depois, incorporar as correções.
- ~~Testes manuais~~: **concluídos** (veja acima). Resultados incluídos no artigo.
- Pendentes da proposta:
  - PDF com assinatura digital (teste adicional, "caso haja tempo"; está nos trabalhos futuros);
  - decidir com o orientador se as fichas e o modelo de relatório entram no artigo (texto ou apêndice).
- Preparar a apresentação para a banca (até 20 minutos, segundo o regulamento, art. 18).
