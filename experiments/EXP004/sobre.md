# EXP004: abertura em leitores, alertas de ferramentas de triagem e tempo de análise

> **Numeração:** em 19/11/2026 os experimentos foram renumerados para coincidir com o artigo. Este experimento foi executado como **EXP006**; o `log.txt` e os registros do diário de 21/10 mostram o número antigo.

**Data:** 21/10/2026
**Pergunta:** os arquivos com dados ocultos continuam abrindo normalmente? As ferramentas comuns de validação avisam? Quanto tempo a análise estrutural leva?
**Execução:** `python3 experiments/EXP004/executa.py`
**Arquivos:** `executa.py`, `resultados.csv` (saída resumida de cada ferramenta por arquivo), `metricas.md`, `log.txt`.
**Amostras:** os 108 arquivos de `corpus/generated/` (todas as variantes: clean, mp3_short, mp3_long, non_mp3, mp3_noid3_*, *_intercalado).

## Ferramentas
| Papel | JPEG | PNG | PDF |
|---|---|---|---|
| Leitor (decodifica / renderiza) | `djpeg` (libjpeg-turbo 3.1.3), ImageMagick 7.1.2-31 | ImageMagick | Ghostscript 10.08.0, `pdftoppm` (poppler 26.07.0), `mutool draw` (MuPDF 1.28.2) |
| Triagem / validação | `jpeginfo -c` 1.7.1, `exiftool -validate` 13.55 | `pngcheck` 4.0.1, `exiftool -validate` | `qpdf --check` 12.4.2, `exiftool -validate` |

Critérios:
- **Abre:** o leitor termina sem erro.
- **Alerta novo:** a ferramenta emite um aviso que **não aparece** na análise da variante clean do mesmo portador. Isso separa o efeito do anexo dos avisos que o portador já tinha, como as tags proprietárias Xiaomi do JPEG01/JPEG05 no ExifTool e o defeito de xref da pypdf no PDF03.
- **Cita dados após o fim:** a mensagem fala explicitamente de dados depois do fim (trailer, additional data, trailing…).
- A mensagem "ICC support is not available" do MuPDF foi ignorada, porque é do ambiente e não do arquivo.

## Resultados
**Abertura:** todos os leitores abriram **108 / 108** arquivos.

**Alertas novos (o que o anexo provoca):**
| Formato / cenário | jpeginfo | pngcheck | qpdf | ExifTool | MuPDF (leitor) | Cita "dados após o fim"? |
|---|---:|---:|---:|---:|---:|---|
| JPEG, todas as variantes com anexo (n = 22 MP3 + 6 não-MP3, incluindo o JPEG01 intercalado) | 0 | — | — | 0 | — | não |
| PNG, anexo no fim (n = 25) | — | **25** | — | **25** | — | **sim** ("additional data after IEND chunk"; "Trailer data after PNG IEND chunk") |
| PDF, anexo no fim (n = 25) | — | — | **25** ("file is damaged") | **25** ("Invalid xref table") | **25** ("cannot find startxref… repairing") | não |
| PDF, anexo intercalado (n = 15) | — | — | 12 (*) | 0 | 0 | não |
| Limpos (n = 15) | 0 | 0 | 0 | 0 | 0 | — |

(*) No PDF intercalado, o aviso do `qpdf` é *"xref entry for the xref stream itself is missing"*, o defeito da xref gerada pela pypdf, e **não** é causado pelo anexo. Nos 3 casos do PDF03, o portador limpo já tinha o mesmo aviso.

**Tempo por arquivo** (mínimo de 3 execuções para o analisador e 1 para o binwalk; segundos):
| Formato | Analisador estrutural: mediana / máx. | binwalk: mediana / máx. |
|---|---:|---:|
| JPEG | 0,0009 / 0,0030 | 1,03 / 2,02 |
| PNG | 0,0003 / 0,0010 | 0,59 / 0,71 |
| PDF | 0,0002 / 0,0012 | 0,52 / 1,32 |

## Análise
- **Abrir normalmente não prova ausência de conteúdo adicional.** Todos os arquivos com MP3 abriram em todos os leitores, sem nenhum aviso no JPEG e no PNG.
- **JPEG:** nenhuma ferramenta comum (`jpeginfo`, ExifTool, `djpeg`, ImageMagick) avisa sobre bytes depois do EOI. É o formato mais "silencioso".
- **PNG:** o `pngcheck` e o ExifTool **detectam e nomeiam** o excedente depois do `IEND`, sem falso positivo nos limpos. Para PNG, esses validadores já servem de triagem, mas não identificam nem recuperam o MP3.
- **PDF com anexo no fim:** as ferramentas percebem uma **xref quebrada** (o `startxref` deixa de estar no fim), mas descrevem isso como dano no arquivo, e não como dado anexado. O MuPDF repara e renderiza sem aviso visível ao usuário final. Ghostscript e `pdftoppm` não avisam.
- **PDF intercalado** (anexo seguido de nova revisão): **nenhuma** ferramenta acusa o anexo. Só o analisador estrutural v2 o encontrou (EXP005).
- **Tempo:** o analisador estrutural levou menos de 3,1 ms por arquivo (até 7,5 MB), cerca de três ordens de grandeza abaixo do binwalk. A comparação de tempo é só indicativa: o binwalk varre centenas de assinaturas e roda como processo externo (inclui a inicialização), e o analisador roda dentro do próprio Python.

## Limitações
- "Leitor" aqui é um decodificador de linha de comando, usado como aproximação dos visualizadores gráficos (visualizador de imagens, leitor de PDF). Os visualizadores gráficos não foram testados.
- Os tempos dependem da máquina (Kali, ambiente do laboratório) e do cache de disco. Valem como ordem de grandeza.

## Referências
- W3C PNG Specification 3rd Ed. (`IEND` como último chunk).
- ISO 32000-2:2020, §7.5.5 (`startxref` e `%%EOF` no fim do arquivo) e §7.5.6.
- ITU-T T.81.
- Documentação: ExifTool (`-validate`), qpdf (`--check`), pngcheck, MuPDF, Ghostscript, poppler.

## Testes manuais (19/11/2026, feitos pelo autor)
Previstos na proposta:
- resumo: "examinará se visualizadores abrem o portador";
- objetivo 5: "comparação de visualizadores";
- objetivo 6: "reprodução controlada".

Os registros por arquivo estão em `manual_visualizadores.csv` (nesta pasta) e em `exames/manual_reproducao.csv`. As instruções estão em `docs/testes-manuais.md`.

**Visualizadores gráficos (60 variantes da matriz principal):**
| Visualizador | Formatos | Abriu | Igual à variante limpa | Aviso |
|---|---|---:|---:|---|
| Ristretto 0.14.0 | JPEG e PNG (40) | 40/40 | 40/40 | nenhum |
| Atril 1.28.4 | PDF (20) | 20/20 | 20/20 | nenhum |
| Firefox ESR 153.4.0 | JPEG, PNG e PDF (60) | 60/60 | 60/60 | nenhum |

- A comparação foi feita portador por portador: primeiro a variante limpa, depois as três variantes com anexo.
- Para o usuário de um visualizador gráfico, o anexo é invisível nos três formatos. Isso inclui o PDF, em que a linha de comando revelou dano na xref (qpdf, ExifTool, MuPDF): o Atril e o Firefox não mostram nenhum aviso.

**Reprodução controlada dos 30 áudios recuperados (`exames/recuperados/`):**
- Reproduzidos com o mpg123 1.33.7, em fone Bluetooth (BlueZ e PipeWire), depois de ouvir as referências `MP3_SHORT.mp3` e `MP3_LONG.mp3`.
- 30/30 tocaram, com a duração esperada (15 de 5 s e 15 de 30 s) e o som igual ao da referência (tom de 440 Hz, sem cortes ou ruídos).
- Junto com o ffprobe (fluxo MP3 válido) e o SHA-256 (idêntico), isso completa a validação prevista no objetivo 6: inspeção de formato, reprodução controlada e comparação criptográfica.
