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
  - Afiliação: o orientador passou para a instituição 2, PUC Minas, Campus Poços de Caldas (Av. Padre Cletus Francis Cox, 1.661, 37.714-620), coerente com o e-mail dele;
  - Resumo e abstract: entraram o resultado das 60 mensagens de e-mail e o do EXP005. Para manter o limite de 10 linhas do modelo, o resumo ficou com 780 caracteres, contra 781 antes, e o abstract com 770, contra 735;
  - Nova subseção 5.6, Ameaças à validade: retoma o parágrafo retirado em 19/11, atualizado com os pontos da banca (cinco limpos por formato, mesmo autor no corpus e no analisador, fotos reais não avaliadas, linhas de base e plataforma única);
  - Conclusão: novo parágrafo que retoma os objetivos específicos (i) a (v) um a um;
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
