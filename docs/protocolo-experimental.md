# Protocolo Experimental — TCC-II

Este documento descreve como o corpus é preparado, como os experimentos são executados e quais critérios são usados na análise. O registro do que foi feito em cada dia está em `docs/diario/`; as decisões e suas justificativas, em `docs/decisoes-tecnicas.md`.

## 1. Objetivo

Avaliar procedimentos para **detectar** dados após o fim lógico de arquivos JPEG, PNG e PDF, **identificar** se esses dados são um áudio MP3 e **recuperar** o áudio com integridade verificável por SHA-256, registrando falsos positivos e limitações.

## 2. Escopo e limites éticos

- Formatos de portador: JPEG, PNG e PDF. Dado oculto: MP3 sintético, além de um controle não MP3.
- Mecanismo estudado: anexação de bytes após o fim lógico do portador ("esteganografia EOF"). A ocultação em pixels ou dentro da estrutura do formato está fora do escopo.
- Uso exclusivo de arquivos produzidos para a pesquisa: nenhum dado real, apreendido ou de terceiros.
- Nenhum arquivo é enviado a terceiros. As mensagens de e-mail são apenas arquivos locais, com domínio reservado `.invalid`.
- A presença de bytes após o fim lógico **não** indica, por si, autoria, intenção ou ação anti-forense.

## 3. Ambiente

- Kali Linux Rolling. Versões de cada ferramenta registradas no diário e no `log.txt` de cada experimento.
- Principais ferramentas: FFmpeg/ffprobe 9.0.2, libjpeg-turbo 3.1.3 (jpegtran, cjpeg, djpeg), ImageMagick 7.1.2, pdfTeX 1.40.29, pypdf 6.19, qpdf 12.4.2, ExifTool 13.55, jpeginfo 1.7.1, pngcheck 4.0.1, binwalk 2.4.3, file 5.47, Ghostscript 10.08, poppler 26.07, MuPDF 1.28.2, GCC 16.2, Python 3.14 e GNU coreutils 9.10.

## 4. Corpus

### 4.1 Portadores (`corpus/original/`)
Cinco por formato, escolhidos para variar as características que podem confundir a localização do fim lógico:

| ID | Característica |
|---|---|
| JPEG01 | Foto de celular com EXIF, miniatura e MPF (segunda imagem após o EOI principal) |
| JPEG02 | JPEG01 sem metadados (`jpegtran -copy none`), pixels idênticos |
| JPEG03 | JPEG01 progressivo (10 varreduras), pixels idênticos |
| JPEG04 | Captura de tela codificada pelo cjpeg (q90) |
| JPEG05 | Foto 8192×6144 com EXIF e miniatura, sem MPF |
| PNG01 | Captura de tela RGB |
| PNG02 | RGBA (canal alfa) |
| PNG03 | Chunk `tEXt` contendo a palavra "IEND" |
| PNG04 | Entrelaçado (Adam7) |
| PNG05 | Reduzido e indexado (paleta) |
| PDF01 | pdfTeX, uma revisão |
| PDF02 | Gerado pelo ImageMagick (outro produtor) |
| PDF03 | Atualização incremental: dois `%%EOF` legítimos |
| PDF04 | Linearizado (qpdf) |
| PDF05 | Com JPEG completo embutido |

A origem e os comandos de cada portador estão em `corpus/original/<formato>/sobre/`.

### 4.2 Payloads (`corpus/audio/`)
| Arquivo | Descrição | Tamanho |
|---|---|---:|
| `MP3_SHORT.mp3` | Senoide 440 Hz, 5 s, 44,1 kHz, mono, 128 kbps (FFmpeg), com tag ID3v2 | 81.127 B |
| `MP3_LONG.mp3` | Idem, 30 s | 481.114 B |
| `NON_MP3.bin` | 81.127 bytes de `/dev/urandom` (controle não MP3) | 81.127 B |
| `MP3_SHORT_NOID3.mp3` / `MP3_LONG_NOID3.mp3` | MP3 sem os 44 bytes da tag ID3v2 (testes complementares) | 81.083 / 481.070 B |

### 4.3 Variantes (`corpus/generated/`)
Matriz principal: cada portador gera **4 variantes**, totalizando **60**.
- `clean`: cópia do portador;
- `mp3_short`: portador + MP3_SHORT;
- `mp3_long`: portador + MP3_LONG;
- `non_mp3`: portador + NON_MP3.

Testes complementares, que não entram nas métricas principais:
- `mp3_noid3_short` e `mp3_noid3_long` (30 variantes);
- `mp3_intercalado_short`, `mp3_intercalado_long` e `non_mp3_intercalado` (18 variantes, PDF01–05 e JPEG01).

Cada variante tem uma ficha em `corpus/generated/sobre/<ID>.md`.

### 4.4 Mensagens EML (`corpus/eml/`)
Uma mensagem local por variante da matriz principal (60). Cada mensagem tem um corpo de texto e um anexo em base64. As fichas ficam em `corpus/eml/sobre/`.

## 5. Custódia e verdade de referência

1. Todo arquivo do corpus tem o SHA-256 registrado em `manifests/hashes.csv`.
2. `manifests/corpus.csv` registra, por amostra: id, formato, variante, arquivo, tamanho, SHA-256, fim lógico, bytes excedentes esperados, condição esperada (`limpo`, `mp3_anexado`, `excedente_nao_mp3`) e observações (payload e offset do anexo).
3. Originais e variantes ficam somente leitura (`chmod 444`). Toda manipulação é feita em cópias.
4. Na geração, cada variante é verificada: o prefixo deve ser idêntico ao portador e o trecho anexado idêntico ao payload (SHA-256). Qualquer divergência interrompe a geração.
5. A verdade de referência é registrada **antes** da análise. Os métodos são aplicados de forma automatizada, e só depois as decisões são comparadas ao manifesto.
6. Verificação a qualquer momento:
   ```bash
   sha256sum -c <(awk -F, 'NR>1{print $2"  "$1}' manifests/hashes.csv)
   ```

## 6. Geração (na raiz do projeto)

```bash
gcc -std=c11 -Wall -Wextra -pedantic -O2 -o tools/custom/anexa tools/custom/anexa.c
tools/custom/gera_corpus.sh                       # 60 variantes da matriz principal
tools/custom/gera_eml_corpus.sh clean mp3_short mp3_long non_mp3
# testes complementares
tools/custom/gera_variante.sh mp3_noid3_short corpus/audio/MP3_SHORT_NOID3.mp3 mp3_anexado
tools/custom/gera_variante.sh mp3_noid3_long  corpus/audio/MP3_LONG_NOID3.mp3  mp3_anexado
tools/custom/gera_intercalado.sh
```

Os scripts se recusam a sobrescrever arquivos existentes e a duplicar linhas nos manifestos.

## 7. Métodos de análise comparados

| Método | Detecção de dado fora da estrutura | Identificação de MP3 | Recuperação |
|---|---|---|---|
| `file` | — | saída cita MP3/MPEG/ID3/áudio | — |
| `entropia.py` (professor) | "Entropia alta: Sim" | assinatura `ID3` em qualquer posição | — |
| `binwalk` | — | assinatura MP3/MPEG em offset > 0 | do 1º MP3 até o fim do arquivo |
| Ingênuo | bytes após o **primeiro** `FF D9` / `IEND`+CRC / `%%EOF`+EOL | `ID3` no excedente | todo o excedente (se identificar MP3) |
| Estrutural (`analyzer/src/analisador.py`) | bytes fora da estrutura do formato | ID3v2 opcional + ≥ 3 quadros MPEG Layer III consecutivos | MP3 delimitado pelos quadros |

### 7.1 Critérios de fim lógico (método estrutural)
- **JPEG**: percorrer os segmentos a partir do SOI pelo comprimento declarado, tratando o *byte stuffing* nas varreduras até o EOI. Se houver segmento MPF, ler o índice MP e incluir as imagens secundárias.
- **PNG**: percorrer os chunks pelo comprimento declarado, conferir o CRC de cada um e parar no `IEND`.
- **PDF**: último `%%EOF` precedido de `startxref` que aponte para uma tabela ou fluxo xref válido, mais o EOL opcional (CR, LF ou CRLF).
- **Versão 2** (testes complementares): procura também lacunas entre revisões de PDF, pela xref da revisão seguinte, e entre a imagem principal e as imagens MPF de um JPEG.

### 7.2 Validação do MP3
- Tag ID3v2 opcional, com tamanho lido em inteiro *synchsafe*.
- Pelo menos 3 quadros MPEG Layer III consecutivos válidos: sincronia de 11 bits, versão, camada III, taxa de bits e amostragem válidas. O tamanho do quadro é calculado a partir do cabeçalho.
- O fim do MP3 é o fim do último quadro consecutivo válido, mais a tag ID3v1 (128 bytes), se houver.

## 8. Métricas

Calculadas em três níveis, com verdadeiros/falsos positivos/negativos (VP, FP, FN, VN), precisão, revocação (sensibilidade), taxa de FP e acurácia:
1. **Detecção**: positivo = amostra com MP3 ou com controle não MP3.
2. **Identificação**: positivo = amostra com MP3.
3. **Recuperação íntegra**: SHA-256 do trecho recuperado igual ao do MP3 de referência.

Também são medidos: abertura nos leitores, alertas das ferramentas de triagem (só os ausentes na variante limpa do mesmo portador), preservação dos bytes nos anexos MIME e tempo de análise por arquivo.

## 9. Execução dos experimentos (na raiz do projeto)

```bash
# EXP002 — matriz principal
python3 tools/custom/avalia.py --saida experiments/EXP002/reexecucao_v2 --variantes clean mp3_short mp3_long non_mp3
# EXP005 — teste adicional (PDF com atualização incremental) / EXP006 — complementar
python3 tools/custom/avalia.py --saida experiments/EXP005 --variantes clean mp3_intercalado_short mp3_intercalado_long non_mp3_intercalado --portadores JPEG01 PDF01 PDF02 PDF03 PDF04 PDF05
python3 tools/custom/avalia.py --saida experiments/EXP006 --variantes clean mp3_noid3_short mp3_noid3_long
# EXP003 — anexos MIME (apagar experiments/EXP003/extraidos antes de reexecutar)
python3 experiments/EXP003/executa.py
# EXP004 — leitores, triagem e tempo
python3 experiments/EXP004/executa.py
```

Cada experimento grava em sua pasta `resultados.csv`, `metricas.md` e `log.txt`, e é descrito em `sobre.md`.

## 10. Fichas de exame e relatório

```bash
python3 tools/custom/gera_fichas.py      # exames/fichas/<ID>.md, exames/fichas.csv, exames/recuperados/
```

- Cada ficha registra o **exame** antes da consulta ao manifesto (seção 8.1 da proposta):
  - SHA-256 antes e depois;
  - tipo e tamanho;
  - fim lógico;
  - regiões fora da estrutura;
  - classificação preliminar;
  - evidências de áudio (ID3, quadros MPEG, ffprobe);
  - SHA-256 do excedente e do áudio recuperado;
  - ferramentas e versões.

  Em seguida vem a **conferência** com a verdade de referência.
- Modelo de relatório técnico-pericial: `docs/modelo-relatorio-tecnico-pericial.md`.

## 11. Registro

- Diário de laboratório (`docs/diario/`): o que foi feito, com quais softwares (e versões), hashes e referências.
- Ficha por amostra (`sobre`), por experimento (`sobre.md`) e logs de geração (`corpus/generated/gera_corpus.log`, `corpus/eml/gera_eml.log`).
