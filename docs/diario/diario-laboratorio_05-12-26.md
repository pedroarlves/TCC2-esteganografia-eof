# Diário de Laboratório — 05/12/2026

## O que foi feito

### Resultado da banca (04/12/2026)
- Nota: 45 de 50 (faixa de 44 a 46). O parecer separa pontos para a versão final e sugestões para publicação.
- Orientação do orientador para a versão final: fazer os ajustes mais básicos, mudar o título e aplicar o fundamento do termo "esteganografia".

### Versão final do artigo (`paper/versao-final/`)
- `paper/versao-1/` foi mantida como a versão apresentada à banca.
- Alterações:
  - título: "Estudo de Aspectos da Esteganografia como Técnica Anti-Forense para Ocultação de Áudio em Arquivos de Imagem e Documentos";
  - Seção 2.2: o termo esteganografia passa a ser justificado pelo propósito, a comunicação em que a própria existência da mensagem é secreta (Fridrich, 2009, p. 3), e não pela técnica de inserção. A expressão "obscuridade estrutural" foi descartada por não ter base na literatura. Sloan e Hernandez-Castro (2015) também foram retirados, porque classificam a EOF injection como insegura e isso poderia ser lido como descrédito ao tema. Conferência no livro de Fridrich (prévia do Google Livros): p. 3 (definição); p. 9 (a propriedade mais importante é a indetectabilidade, e um sistema detectado é considerado "quebrado", não deixa de ser esteganografia); p. 49 (objetivo de embutir sem artefatos detectáveis; três arquiteturas: seleção, síntese e modificação do portador); p. 53 (modificação do portador, sem restrição ao acréscimo de bytes). Nenhuma contradição conclusiva encontrada; o livro não trata de dados anexados após o fim do arquivo;
  - Seção 2.4: frase sobre a ABNT NBR ISO/IEC 27037 e a ISO/IEC 27042;
  - Seção 4: frase com o repositório público do laboratório;
  - Discussão: retirada a frase que ligava os resultados a Reedy (2023), que a banca considerou forçada. Reedy continua citado na Seção 2.4;
  - Garfinkel (2007a): páginas 77–84, mês e endereço permanente no repositório da Naval Postgraduate School (hdl.handle.net/10945/44248). As páginas coincidem em várias citações revisadas por pares (por exemplo, Forensic Science International e ACM);
  - Santos Junior et al. (2026), trabalho do orientador: incluído só na lista de referências, com `\nocite`, como pedido.
  - Resumo e abstract: entraram o resultado das 60 mensagens de e-mail e o do EXP005. Para manter o limite de 10 linhas do modelo, o resumo ficou com 780 caracteres, contra 781 antes, e o abstract com 770, contra 735;
  - Nova subseção 5.6, Ameaças à validade: três limitações, em texto curto (corpus pequeno e feito pelo autor, áudios sintéticos com ID3 e plataforma única). O parágrafo retirado em 19/11 serviu de base;
  - Conclusão: os parágrafos de objetivos e de resultados viraram um só, que retoma os objetivos (i) a (v) com o achado de cada um. O texto caiu de 1.419 para 960 caracteres, para caber no limite de 16 páginas;
  - Limite de 16 páginas (Regulamento, Art. 4º), testado no Overleaf: a versão com as mudanças acima dava 17 páginas e resumo com 11 linhas. Ajustes:
    - Tabela 1: a tentativa de condensar a tabela em 5 linhas foi descartada, porque ela ficou mais alta e o layout piorou. A tabela voltou ao formato da banca. Só mudou o posicionamento: o bloco fica logo abaixo do título de 3.2, Ambiente e ferramentas, com [H], para a tabela aparecer dentro da seção das ferramentas e antes do parágrafo que a cita. Com [!htbp] no lugar original, ela ficava sozinha numa página e o artigo ia para 17 páginas;
    - Seção 2.4: saiu a frase sobre Harichandran et al., Li et al. e Reedy, que a banca considerou pouco relacionados ao tema; as três referências saíram da lista;
    - Resumo: "Em um corpus de 60 variantes" passou a "Em 60 variantes", "primeiro marcador de fim" a "primeiro marcador" e o fecho a "Interpretar a estrutura do formato é necessário para distinguir o anexo de estruturas legítimas";
    - Resultado no Overleaf: 16 páginas, resumo e abstract com 10 linhas cada, Tabela 1 na página 5, dentro de 3.2; Tabelas 2, 6 e 7 nas mesmas páginas da versão da banca (6 e 11). Referências: 49.
- Toda citação tem entrada no `.bib`, e toda entrada é citada. A compilação é feita no Overleaf (`paper/overleaf_versao-final.zip`).

### Repositório público
- `github.com/pedroarlves/TCC2-esteganografia-eof`, com o laboratório, o código do professor, os PDFs institucionais e a versão final do artigo.
- Ficaram fora: o EXP006 (fora do escopo do artigo), a preparação da apresentação e as versões intermediárias do artigo.
- O `.gitattributes` desliga a conversão de fim de linha. Os 189 SHA-256 de `manifests/hashes.csv` conferem com os arquivos do repositório.

## Softwares utilizados
| Software | Versão | Uso |
|---|---|---|
| Git | (Windows) | Repositório novo |
| GitHub CLI (gh) | (Windows) | Criação do repositório público |
| Python (`hashlib`, `zipfile`) | 3.15 | Conferência dos SHA-256 e pacote do Overleaf |

## Referências
- ABNT NBR ISO/IEC 27037:2013. Diretrizes para identificação, coleta, aquisição e preservação de evidência digital.
- ISO/IEC 27042:2015. Guidelines for the analysis and interpretation of digital evidence.
- Garfinkel, S. L. (2007). Anti-Forensics: Techniques, Detection and Countermeasures. ICIW, Monterey, pp. 77–84. http://hdl.handle.net/10945/44248.
- Fridrich, J. (2009). Steganography in Digital Media: Principles, Algorithms, and Applications. Cambridge University Press (definição na p. 3).
- Santos Junior, J. B. dos; Brene, C. R.; Brene, B. B.; Shinma, R. A. (2026). Violence as a Service (VaaS) e Crime as a Service (CaaS). XXVIII Congresso Nacional de Criminalística, Gramado, RS.

## Próximos passos
- Compilar a versão final no Overleaf e conferir as páginas.
- Decisão: a mediana do PNG no EXP004 fica como está no artigo (0,2 ms), sem a correção sugerida no diário de 27/11.
- Enviar a versão final ao orientador para validação e autorização da entrega.
