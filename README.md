# TCC-II — Esteganografia EOF e Análise Forense

Repositório destinado ao desenvolvimento do Trabalho de Conclusão de Curso II
(TCC-II), com foco na análise forense da anexação de arquivos de áudio MP3
após o fim lógico de arquivos JPEG, PNG e PDF.

---

## 1. Sobre o projeto

Este projeto corresponde ao desenvolvimento do Trabalho de Conclusão de Curso II
do curso de Ciência da Computação da Pontifícia Universidade Católica de Minas
Gerais (PUC Minas).

### Título

**Estudo de Aspectos da Esteganografia como Técnica Anti-Forense para Ocultação de Áudio em Arquivos de Imagem e Documentos**

### Autor

**Pedro Rodrigues Alves**

### Professor

**Prof. Dr. João Benedito dos Santos Junior**

---

## 2. Objetivo do projeto

O projeto tem como foco estudar a anexação de dados de áudio MP3 após o fim
lógico de arquivos JPEG, PNG e PDF.

A pesquisa busca desenvolver e avaliar um procedimento capaz de:

1. identificar o formato do arquivo;
2. determinar o fim lógico do arquivo;
3. identificar a existência de bytes excedentes;
4. analisar os dados encontrados após esse ponto;
5. identificar possíveis arquivos MP3;
6. recuperar o conteúdo identificado;
7. validar o áudio recuperado;
8. comparar o áudio recuperado com o arquivo de referência;
9. registrar os resultados de forma estruturada e reproduzível.

O projeto utiliza arquivos sintéticos e materiais produzidos especificamente
para os experimentos.

---

# 3. Estrutura do projeto

```text
tcc2/
│
├── README.md
│
├── corpus/
│   ├── original/
│   │   ├── jpeg/
│   │   ├── png/
│   │   └── pdf/
│   │
│   ├── audio/
│   │
│   ├── generated/
│   │   ├── clean/
│   │   ├── mp3_short/
│   │   ├── mp3_long/
│   │   ├── non_mp3/
│   │   └── sobre/
│   │
│   └── eml/
│
├── manifests/
│   ├── corpus.csv
│   └── hashes.csv
│
├── tools/
│   ├── professor/
│   └── custom/
│
├── analyzer/
│   ├── src/
│   └── requirements.txt
│
├── experiments/
│   ├── EXP001/
│   ├── EXP002/
│   ├── EXP003/
│   ├── EXP004/
│   └── EXP005/
│
├── exames/
│   ├── fichas/
│   ├── recuperados/
│   └── fichas.csv
│
├── docs/
│   ├── diario/
│   ├── arquitetura/
│   ├── old/
│   ├── protocolo-experimental.md
│   ├── decisoes-tecnicas.md
│   └── Regulamento_TCC_CC.pdf
│
└── paper/
    └── versao-final/
```

---

# 4. Descrição dos diretórios

## `corpus/`

Contém todos os arquivos utilizados como base para os experimentos da pesquisa.

A organização do diretório separa os arquivos originais, os áudios de
referência, as amostras geradas e os arquivos EML utilizados nos testes.

### `corpus/original/`

Contém os arquivos originais utilizados como portadores dos experimentos.

Esses arquivos representam a referência inicial e não devem ser modificados
diretamente.

Qualquer alteração deve ser realizada em uma cópia, preservando o arquivo
original.

#### `corpus/original/jpeg/`

Contém os arquivos JPEG originais utilizados no corpus experimental.

#### `corpus/original/png/`

Contém os arquivos PNG originais utilizados no corpus experimental.

#### `corpus/original/pdf/`

Contém os arquivos PDF originais utilizados no corpus experimental.

---

### `corpus/audio/`

Contém os arquivos MP3 sintéticos utilizados como arquivos de referência.

Esses arquivos serão utilizados para gerar as amostras experimentais e para
comparar o áudio recuperado durante a análise.

Exemplo:

```text
mp3_short.mp3
mp3_long.mp3
```

---

### `corpus/generated/`

Contém as amostras derivadas dos arquivos originais.

As amostras são organizadas de acordo com a condição experimental.

#### `corpus/generated/clean/`

Contém cópias dos portadores sem dados adicionais.

São utilizadas como amostras de controle.

#### `corpus/generated/mp3_short/`

Contém os portadores com o arquivo MP3 de referência menor anexado após o fim
lógico do arquivo.

#### `corpus/generated/mp3_long/`

Contém os portadores com o arquivo MP3 de referência maior anexado após o fim
lógico do arquivo.

#### `corpus/generated/non_mp3/`

Contém os portadores com bytes adicionais que não correspondem a um MP3.

Essas amostras são utilizadas principalmente para avaliar falsos positivos.

---

### `corpus/eml/`

Contém mensagens `.eml` produzidas em ambiente de laboratório com arquivos
experimentais utilizados como anexos.

O objetivo é verificar o comportamento dos arquivos durante o empacotamento e
desempacotamento MIME.

---

## `manifests/`

Contém os arquivos que descrevem as amostras e registram suas propriedades e
informações de integridade.

### `manifests/corpus.csv`

Contém informações estruturadas sobre as amostras do corpus, como:

- identificador;
- formato;
- variante;
- nome do arquivo;
- tamanho;
- SHA-256;
- fim lógico;
- quantidade de bytes excedentes;
- condição esperada;
- hash do áudio de referência.

### `manifests/hashes.csv`

Contém os hashes SHA-256 dos arquivos relevantes utilizados durante os
experimentos.

---

## `tools/`

Contém ferramentas auxiliares utilizadas durante o desenvolvimento da pesquisa.

### `tools/professor/`

Contém os códigos fornecidos pelo professor e utilizados como base para os
primeiros experimentos.

Os arquivos recebidos devem ser preservados neste diretório sem alteração.

### `tools/custom/`

Contém scripts desenvolvidos durante o projeto para automatizar tarefas como:

- geração de amostras;
- cálculo de hashes;
- inspeção de arquivos;
- geração de manifestos;
- preparação dos experimentos.

---

## `analyzer/`

Contém o software desenvolvido especificamente para auxiliar a análise dos
arquivos do projeto.

O software será centrado no problema de pesquisa e deverá trabalhar com
arquivos JPEG, PNG e PDF.

### `analyzer/src/`

Contém o código-fonte principal do analisador.

Possíveis módulos:

```text
main.py
detector.py
jpeg_parser.py
png_parser.py
pdf_parser.py
mp3_validator.py
extractor.py
hashing.py
report.py
```

A organização definitiva será definida durante o desenvolvimento.

### `analyzer/requirements.txt`

Contém as dependências Python necessárias para executar o software. O
analisador atual utiliza apenas a biblioteca padrão do Python.

### `analyzer/README.md`

Contém a documentação específica do software, incluindo instalação,
configuração, execução, parâmetros, exemplos e limitações.

---

## `experiments/`

Contém os materiais e registros relacionados aos experimentos realizados
durante o desenvolvimento do TCC.

Cada experimento possui um diretório próprio.

Cada pasta contém o procedimento (`sobre.md`), o log da execução
(`log.txt`), os resultados por amostra (`resultados.csv`) e as métricas
(`metricas.md`).

| Pasta | Experimento |
|---|---|
| `EXP001/` | Reprodução do gerador fornecido pelo professor |
| `EXP002/` | Comparação entre métodos genéricos e análise estrutural (60 variantes) |
| `EXP003/` | Anexos de e-mail (EML/MIME) |
| `EXP004/` | Abertura em leitores, alertas de triagem e tempo de análise |
| `EXP005/` | Teste adicional: anexo seguido de nova revisão incremental do PDF (no artigo, apenas os PDFs; o caso JPEG/MPF fica fora) |

O EXP006 (MP3 sem a etiqueta ID3), complementar e fora do escopo do artigo, não está incluído neste repositório. As variantes `mp3_noid3` do corpus foram mantidas porque constam dos manifestos.

---

## `exames/`

Fichas de exame das 60 variantes da matriz principal, geradas por
`tools/custom/gera_fichas.py`. Cada ficha (`fichas/<ID>.md`) registra o exame
(hash, tipo, tamanho, fim lógico, regiões fora da estrutura, classificação,
evidências de áudio e ferramentas) antes da conferência com a verdade de
referência. Os áudios recuperados ficam em `recuperados/` e o resumo em
`fichas.csv`. O modelo de relatório técnico-pericial está em
`docs/modelo-relatorio-tecnico-pericial.md`.

---

## `docs/`

Contém a documentação geral da pesquisa e do desenvolvimento.

### `docs/diario/`

Contém, em um arquivo por dia (`diario-laboratorio_DD-MM-AA.md`), o registro cronológico das atividades realizadas no laboratório.

Deve registrar, quando aplicável:

- data;
- objetivo;
- ambiente;
- ferramentas;
- procedimento;
- resultado;
- problemas encontrados;
- decisões tomadas;
- próximos passos.

### `docs/protocolo-experimental.md`

Contém o protocolo experimental utilizado no projeto.

Deve descrever como o corpus é preparado, como os experimentos são executados
e quais critérios serão utilizados para análise e classificação.

### `docs/decisoes-tecnicas.md`

Contém as principais decisões técnicas tomadas durante o desenvolvimento e
suas respectivas justificativas.

---

## `paper/`

Contém a versão final do artigo científico do TCC-II, em `paper/versao-final/`.

### `paper/versao-final/main.tex`

Arquivo principal do documento LaTeX (modelo da SBC).

### `paper/versao-final/referencias.bib`

Arquivo contendo as referências bibliográficas utilizadas no artigo.

### `paper/versao-final/sbc-template.sty` e `sbc.bst`

Estilo e formato de referências do modelo da SBC.

---

# 5. Fluxo geral do projeto

```text
Arquivos originais
       ↓
Geração das amostras
       ↓
Corpus experimental
       ↓
Execução dos experimentos
       ↓
Análise
       ↓
Resultados brutos
       ↓
Resultados processados
       ↓
Tabelas e figuras
       ↓
Artigo do TCC-II
```

---

# 6. Relação entre os principais diretórios

```text
corpus/
    Dados utilizados nos experimentos

manifests/
    Identificação e integridade das amostras

tools/
    Ferramentas auxiliares

analyzer/
    Software desenvolvido para a pesquisa

experiments/
    Experimentos realizados e seus resultados

docs/
    Documentação da pesquisa

paper/
    Artigo científico do TCC-II
```

---

# 7. Fluxo conceitual do analisador

```text
Arquivo
   │
   ▼
Identificação do formato
   │
   ▼
Determinação do fim lógico
   │
   ▼
Existem bytes excedentes?
   │
   ├── Não ──► Registrar ausência de excedente
   │
   └── Sim
         │
         ▼
   Analisar excedente
         │
         ▼
   Possível MP3?
         │
         ├── Não ──► Registrar resultado negativo
         │
         └── Sim
               │
               ▼
          Validar MP3
               │
               ▼
          Recuperar áudio
               │
               ▼
          Calcular SHA-256
               │
               ▼
          Comparar referência
               │
               ▼
          Registrar resultado
```

---

# 8. Regras de organização

### Arquivos originais

Arquivos presentes em `corpus/original/` devem ser preservados e não devem ser
modificados diretamente.

### Arquivos derivados

Qualquer transformação de um arquivo original deve gerar um novo arquivo em
`corpus/generated/`.

### Códigos do professor

Os códigos recebidos do professor devem permanecer em `tools/professor/`.

Alterações e novas implementações devem ser armazenadas em `tools/custom/` ou
`analyzer/`.

### Resultados brutos

Os logs e resultados presentes em `experiments/` devem permanecer como foram
produzidos pelas ferramentas.

### Hashes

Os arquivos relevantes utilizados durante os experimentos devem possuir seus
hashes registrados em `manifests/`.

---

# 9. Controle de versão

O projeto utiliza Git para controle de versões.

Verificar o estado:

```bash
git status
```

Adicionar alterações:

```bash
git add .
```

Criar um commit:

```bash
git commit -m "descrição da alteração"
```

Exemplos:

```text
feat: adiciona deteccao do EOI JPEG
feat: adiciona parser PNG
feat: adiciona analise de PDF
fix: corrige calculo de bytes excedentes
test: adiciona testes para JPEG
docs: registra experimento 001
results: adiciona resultados do corpus JPEG
```

---

# 10. Estado do projeto

## Ambiente

- [ ] Configurar Kali Linux
- [ ] Instalar Git
- [ ] Instalar GCC
- [ ] Instalar Python
- [ ] Instalar VS Code
- [ ] Instalar ferramentas de análise

## Corpus

- [ ] Selecionar arquivos JPEG
- [ ] Selecionar arquivos PNG
- [ ] Selecionar arquivos PDF
- [ ] Criar MP3 curto
- [ ] Criar MP3 longo
- [ ] Criar controles não-MP3
- [ ] Gerar amostras
- [ ] Registrar hashes
- [ ] Criar manifesto

## Analisador

- [ ] Reproduzir código do professor
- [ ] Implementar análise JPEG
- [ ] Implementar análise PNG
- [ ] Implementar análise PDF
- [ ] Implementar detecção de excedentes
- [ ] Implementar identificação de MP3
- [ ] Implementar recuperação
- [ ] Implementar SHA-256
- [ ] Implementar geração de relatório

## Experimentos

- [ ] Experimento 001 — Baseline
- [ ] Experimento 002 — JPEG
- [ ] Experimento 003 — PNG
- [ ] Experimento 004 — PDF
- [ ] Experimento 005 — MIME

## Resultados

- [ ] Executar corpus completo
- [ ] Gerar resultados brutos
- [ ] Processar resultados
- [ ] Calcular métricas
- [ ] Avaliar falsos positivos
- [ ] Avaliar falsos negativos
- [ ] Avaliar recuperação
- [ ] Gerar gráficos
- [ ] Gerar tabelas

## Artigo

- [ ] Introdução
- [ ] Fundamentação
- [ ] Trabalhos relacionados
- [ ] Materiais e métodos
- [ ] Execução experimental
- [ ] Resultados
- [ ] Discussão
- [ ] Limitações
- [ ] Conclusão
- [ ] Referências
- [ ] Revisão final

---

# 11. Autor

**Pedro Rodrigues Alves**

Curso de Ciência da Computação  
Pontifícia Universidade Católica de Minas Gerais — PUC Minas

**Trabalho de Conclusão de Curso II**

Professor:

**Prof. Dr. João Benedito dos Santos Junior**
