# Decisões Técnicas — TCC-II

Registro das principais decisões técnicas tomadas no desenvolvimento, com a justificativa de cada uma. Os detalhes de execução estão no diário (`docs/diario/`) e no protocolo (`docs/protocolo-experimental.md`).

| # | Data | Decisão |
|---|---|---|
| D01 | 17/10/2026 | SHA-256 como função de integridade |
| D02 | 18/10/2026 | MP3 sintéticos gerados pelo FFmpeg |
| D03 | 18–21/10/2026 | Portadores com estruturas legítimas "difíceis" |
| D04 | 20/10/2026 | Derivar portadores sem recompressão |
| D05 | 21/10/2026 | Adaptar o gerador de referência |
| D06 | 21/10/2026 | Controle não MP3 com bytes aleatórios |
| D07 | 21/10/2026 | Analisador estrutural em Python, só com a biblioteca padrão |
| D08 | 21/10/2026 | Validar o MP3 por quadros, não por assinatura |
| D09 | 21/10/2026 | Avaliação em três níveis e automatizada |
| D10 | 21/10/2026 | Contar só os alertas "novos" nas ferramentas de triagem |
| D11 | 21/10/2026 | Versão 2 do analisador (lacunas internas) |
| D12 | 21/10/2026 | Escopo do artigo do Ponto de Controle 3 |

---

### D01 — SHA-256 como função de integridade
**Decisão:** todo arquivo do corpus tem o SHA-256 registrado em `manifests/hashes.csv`, e a recuperação do áudio só é considerada correta se o SHA-256 do trecho recuperado for igual ao da referência.
**Justificativa:** permite distinguir "identificar um MP3" de "recuperar exatamente o MP3", e verificar a qualquer momento que nenhuma amostra foi alterada (preservação da evidência, NISTIR 8387).

### D02 — MP3 sintéticos gerados pelo FFmpeg
**Decisão:** dois áudios (senoide de 440 Hz, 5 s e 30 s, 128 kbps, mono), gerados com `ffmpeg -f lavfi -i "sine=..."`.
**Justificativa:** conteúdo fictício, sem vozes de terceiros (exigência ética da proposta), reproduzível pelo comando registrado. Os dois tamanhos permitem observar o efeito do tamanho do anexo.

### D03 — Portadores com estruturas legítimas "difíceis"
**Decisão:** cada formato inclui portadores com estruturas que imitam um "fim" antes do fim real:
- JPEG01: miniatura EXIF e MPF;
- JPEG05: miniatura;
- PNG03: "IEND" dentro de `tEXt`;
- PDF03: atualização incremental;
- PDF04: linearizado;
- PDF05: JPEG embutido.

**Justificativa:** com portadores homogêneos, os métodos genéricos não seriam desafiados. Esses casos são o que permite medir falsos positivos.

### D04 — Derivar portadores sem recompressão
**Decisão:** JPEG02 e JPEG03 derivam do JPEG01 com `jpegtran` (sem recompressão). PNG02–05 derivam da mesma captura de tela.
**Justificativa:** a imagem (pixels) é a mesma e só a estrutura do arquivo muda, isolando a variável de interesse. Isso foi verificado com a comparação de pixels do ImageMagick.

### D05 — Adaptar o gerador de referência
**Decisão:** manter o código do professor intocado em `tools/professor/` e gerar o corpus com a versão adaptada `tools/custom/anexa.c`, que mantém o método (anexação no fim físico do portador). Mudanças:
- recebe os nomes de arquivo por argumento;
- grava em um novo arquivo, sem alterar o portador;
- não sobrescreve arquivos existentes;
- copia em blocos, controlando a leitura pelo retorno de `fread`.

**Justificativa:** a geração automatizada de dezenas de variantes exige nomes por argumento e preservação dos originais. A reprodução da versão de referência (EXP001) mostrou que o trecho anexado tinha 1 byte a mais que o MP3. A leitura controlada pelo retorno de `fread` garante que o anexo seja idêntico byte a byte ao payload, condição necessária para D01. O código é compilado em C11, sem avisos.

### D06 — Controle não MP3 com bytes aleatórios
**Decisão:** `NON_MP3.bin` com 81.127 bytes de `/dev/urandom`, o mesmo tamanho do MP3 curto, gerado uma vez e congelado.
**Justificativa:** o tamanho igual impede que o tamanho do anexo diferencie as variantes. Bytes aleatórios têm entropia máxima e contêm, por acaso, padrões parecidos com cabeçalhos MP3 (30 ocorrências de `FF Ex`/`FF Fx`), o que testa os falsos positivos da identificação.

### D07 — Analisador estrutural em Python, só com a biblioteca padrão
**Decisão:** `analyzer/src/analisador.py`, sem dependências externas.
**Justificativa:** reprodutibilidade (não depende de versões de bibliotecas de terceiros) e transparência: cada decisão pode ser explicada pela leitura dos bytes, o que é relevante para um laudo pericial.

### D08 — Validar o MP3 por quadros, não por assinatura
**Decisão:** aceitar como MP3 apenas um trecho com tag ID3v2 opcional seguida de pelo menos 3 quadros MPEG Layer III consecutivos válidos, e delimitar o fim do MP3 pelo último quadro válido.
**Justificativa:** a sequência `ID3` ou um cabeçalho isolado podem ocorrer por coincidência, e a tag ID3 é opcional. O binwalk reconhece o MP3 apenas por ela. Validar a sequência de quadros segue a ideia de validação de objetos no *carving* (Garfinkel, 2007).

### D09 — Avaliação em três níveis e automatizada
**Decisão:** medir separadamente a detecção (há dado fora da estrutura?), a identificação (é MP3?) e a recuperação íntegra (SHA-256 igual?), por um script (`tools/custom/avalia.py`) que compara as decisões ao manifesto.
**Justificativa:** as ferramentas genéricas confundem esses três níveis. A automação garante que o mesmo critério seja aplicado a todas as amostras e permite reexecutar qualquer experimento. A recuperação de um método só é contada quando ele identifica o MP3.

### D10 — Contar só os alertas "novos" nas ferramentas de triagem
**Decisão:** no EXP004, um aviso só é atribuído ao anexo se não aparecer na variante limpa do mesmo portador. Mensagens do ambiente ("ICC support is not available", do MuPDF) são ignoradas.
**Justificativa:** alguns portadores já geram avisos legítimos (tags proprietárias Xiaomi no ExifTool; xref da pypdf no PDF03). Sem essa separação, esses avisos seriam contados como detecção.

### D11 — Versão 2 do analisador (lacunas internas)
**Decisão:** além do trecho após o fim lógico, procurar dados entre revisões de PDF (pela xref da revisão seguinte) e entre a imagem principal e as imagens MPF de um JPEG. A versão 1 foi preservada em `experiments/EXP002/analisador_v1.py`.
**Justificativa:** no EXP005, quando o arquivo continua depois do anexo, o fim lógico volta a coincidir com o fim físico e a versão 1 não detecta nada. A versão 2 reproduz as métricas do EXP002, o que garante que a mudança não alterou os resultados anteriores.

### D12 — Escopo do artigo
**Decisão (21/10/2026, revista em 19/11/2026):** o artigo contém apenas o que está previsto na proposta, sobre a matriz principal de 60 variantes. Ficam de fora o EXP006 (MP3 sem ID3) e o caso JPEG/MPF do EXP005. A parte de PDF do EXP005 entra como **teste adicional**, separada das métricas principais, conforme a proposta: seção 6, "Documentos PDF com atualizações incrementais [...] serão tratados como testes adicionais [...] sem misturá-los às métricas principais"; seção 7.2, "%%EOF deve ser interpretada com a cadeia de revisões".
**Justificativa:** manter o trabalho alinhado à proposta e demonstrar uma limitação real da análise restrita ao trecho após o fim lógico.
