# Modelo de Relatório Técnico-Pericial
## Exame de dados anexados após o fim lógico de arquivos JPEG, PNG e PDF

> Modelo previsto na proposta do TCC-II (objetivo específico 8 e produto esperado 7). O relatório deve **distinguir três níveis de conclusão**: (1) a existência de dados fora da estrutura do arquivo, (2) a identificação e recuperação de um áudio e (3) a hipótese investigativa, que **não** é demonstrada pelo exame técnico. Os campos entre colchetes devem ser preenchidos. A ficha de exame de cada arquivo (`exames/fichas/<ID>.md`) fornece os dados das seções 5 e 6.

---

### 1. Identificação
| Campo | Preenchimento |
|---|---|
| Número do relatório | [nº] |
| Solicitante / autoridade | [nome, cargo, órgão] |
| Documento de autorização | [requisição, ofício ou decisão judicial que autoriza o exame] |
| Responsável pelo exame | [nome, qualificação] |
| Data de recebimento do material | [dd/mm/aaaa hh:mm] |
| Período do exame | [início] a [fim] |

### 2. Material examinado
| Item | Arquivo | Origem | Tamanho (bytes) | SHA-256 no recebimento |
|---|---|---|---:|---|
| 1 | [nome do arquivo] | [ex.: anexo da mensagem X, mídia Y] | [tamanho] | [hash] |

Se o arquivo foi recebido como anexo de e-mail, registrar também o SHA-256 da mensagem original (`.eml`). Essa mensagem deve ser preservada; o exame é feito sobre o anexo extraído.

### 3. Quesitos
1. O arquivo contém dados fora da estrutura definida pelo seu formato (após o fim lógico)?
2. Em caso positivo, onde estão esses dados (deslocamentos) e qual é o seu tamanho?
3. Esses dados correspondem a um arquivo de áudio MP3?
4. É possível recuperar esse áudio de forma íntegra e verificável?
5. [Outros quesitos da autoridade solicitante.]

### 4. Preservação e cadeia de custódia
- SHA-256 de cada item calculado no recebimento e conferido ao final do exame (seção 2 e Anexo A).
- Exame feito sobre **cópia de trabalho**; o original foi mantido sem alteração e em modo somente leitura.
- Registro de cada operação (data, hora, ferramenta, versão e resultado) no Anexo B.
- Referências: arts. 158-A a 158-F do Código de Processo Penal; NISTIR 8387.

### 5. Metodologia e ferramentas
1. **Identificação do formato** pela assinatura inicial do arquivo.
2. **Determinação do fim lógico** pela interpretação da estrutura do formato, e não pela busca textual de um marcador:
   - JPEG: segmentos do SOI ao EOI, incluindo imagens MPF quando houver;
   - PNG: chunks com verificação de CRC até o `IEND`;
   - PDF: último `%%EOF` precedido de `startxref` válido, considerando atualizações incrementais.
3. **Localização das regiões fora da estrutura**, com deslocamentos e tamanho.
4. **Validação do áudio**: etiqueta ID3v2 (opcional) e sequência de quadros MPEG Layer III consecutivos válidos; leitura do trecho recuperado por analisador de mídia (ffprobe).
5. **Recuperação** do trecho delimitado e cálculo do SHA-256 do áudio recuperado.

| Ferramenta | Versão | Uso |
|---|---|---|
| [analisador estrutural] | [versão / SHA-256 do código] | fim lógico, regiões e validação do MP3 |
| [ffprobe] | [versão] | leitura do fluxo de áudio recuperado |
| [sha256sum / hashlib] | [versão] | integridade |
| [outras] | [versão] | [uso] |

### 6. Exames e resultados
Os três níveis abaixo devem ser apresentados **separadamente**. Cada nível só pode ser afirmado se o anterior foi constatado.

#### 6.1 Dados fora da estrutura (constatação estrutural)
| Item | Formato | Fim lógico (offset) | Região fora da estrutura (offsets) | Bytes | SHA-256 do trecho |
|---|---|---:|---|---:|---|
| [1] | [JPEG] | [n] | [início–fim] | [n] | [hash] |

Registrar também estruturas **legítimas** encontradas após o primeiro marcador de fim (miniatura EXIF, imagens MPF, revisões incrementais de PDF), que **não** constituem dado anexado.

#### 6.2 Áudio identificado e recuperado (constatação técnica)
| Item | Evidências de MP3 | Trecho recuperado (offsets) | Duração / formato (ffprobe) | SHA-256 do áudio recuperado |
|---|---|---|---|---|
| [1] | [ID3v2: sim/não; N quadros MPEG válidos] | [início–fim] | [s; codec; Hz; canais] | [hash] |

Se houver áudio de referência (por exemplo, em exame de comparação), indicar se o SHA-256 é idêntico.

#### 6.3 Hipótese investigativa (fora do alcance do exame técnico)
O exame **não** permite concluir sobre:
- autoria, intenção ou momento da inserção dos dados;
- remetente, destinatário ou uso do arquivo em comunicação;
- relação com fato criminoso.

A presença de dados após o fim lógico pode resultar de ocultação deliberada, mas também de processamento inadequado, preenchimento ou recursos legítimos de aplicativos. Qualquer hipótese investigativa deve ser apreciada pela autoridade em conjunto com outros elementos.

### 7. Limitações
- [Formatos e versões cobertos pelo procedimento; estruturas não interpretadas.]
- [Dados ocultos dentro da estrutura do formato (pixels, segmentos de aplicação, chunks auxiliares) não são objeto deste procedimento.]
- [Arquivos reescritos por aplicativos ou serviços podem ter perdido bytes finais antes do recebimento.]

### 8. Respostas aos quesitos
1. [Sim/Não. Fundamentação: seção 6.1.]
2. [Offsets e tamanho: seção 6.1.]
3. [Sim/Não/Inconclusivo. Fundamentação: seção 6.2.]
4. [Sim/Não, com SHA-256 do áudio recuperado: seção 6.2.]
5. [...]

### 9. Conclusão
[Síntese objetiva, mantendo a separação entre constatação estrutural (6.1), constatação técnica (6.2) e o que não foi possível concluir (6.3).]

[Local], [data].
[Nome e assinatura do responsável]

---

### Anexo A — Integridade
| Item | SHA-256 no recebimento | SHA-256 ao final do exame | Situação |
|---|---|---|---|
| [1] | [hash] | [hash] | [inalterado] |

### Anexo B — Registro das operações
| Data/hora | Operação | Ferramenta (versão) | Resultado |
|---|---|---|---|
| [dd/mm/aaaa hh:mm] | [cálculo de hash / exame / extração] | [ferramenta] | [resultado] |

### Anexo C — Ficha de exame
[Inserir a ficha de exame de cada item (`exames/fichas/<ID>.md`).]
