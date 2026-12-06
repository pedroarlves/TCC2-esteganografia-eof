# Testes manuais pendentes

Previstos na proposta do TCC-II:
- **Abertura em visualizadores.** Resumo: "examinará se visualizadores abrem o portador"; objetivo 5: "comparação de visualizadores"; seção 8.3: "visualizadores verificam abertura".
- **Reprodução controlada.** Objetivo 6: "Validar possíveis áudios por inspeção de formato, reprodução controlada e comparação criptográfica".

A inspeção de formato (quadros MPEG e ffprobe) e a comparação criptográfica (SHA-256) já foram feitas. Os dois testes abaixo precisam de uma pessoa olhando e ouvindo.

**Antes de começar:** os arquivos do corpus são somente leitura. Só abra, olhe e feche. **Não salve nada** pelos programas.

---

## Teste 1: visualizadores (cerca de 40 min)

Planilha: `experiments/EXP004/manual_visualizadores.csv` (60 linhas, uma por variante).
Programas: **Ristretto** (imagens), **Atril** (PDF) e **Firefox** (os três formatos).

```bash
cd ~/Documentos/TCC2

# Imagens no Ristretto (as setas ← → passam para o próximo arquivo da mesma pasta)
ristretto corpus/generated/clean/JPEG01_clean.jpg

# PDFs no Atril
atril corpus/generated/clean/PDF01_clean.pdf

# Firefox: lista as pastas; clique em cada arquivo
firefox "file://$HOME/Documentos/TCC2/corpus/generated/"
```

Preencha, para cada arquivo e cada programa:
- `abriu`: sim / não
- `igual_ao_limpo`: a imagem ou o documento aparece igual à versão `clean` do mesmo portador? (sim / não)
- `aviso`: mensagem de erro ou de reparo mostrada pelo programa (copie o texto; deixe vazio se não houver)

Dica: abra primeiro o `clean` de um portador e depois as outras 3 variantes dele.

---

## Teste 2: ouvir os áudios recuperados (cerca de 10 min de áudio)

Planilha: `exames/manual_reproducao.csv` (30 linhas, uma por áudio recuperado).

⚠️ **Abaixe o volume antes**: é um tom puro de 440 Hz, um apito contínuo.

```bash
cd ~/Documentos/TCC2

# 1) Referências: como deve soar (5 s e 30 s)
mpg123 corpus/audio/MP3_SHORT.mp3
mpg123 corpus/audio/MP3_LONG.mp3

# 2) Os 30 recuperados, um após o outro (o nome aparece antes de cada um)
for f in exames/recuperados/*.mp3; do echo "== $f"; mpg123 "$f"; done
```

Preencha:
- `tocou`: sim / não
- `duracao_ouvida_ok`: durou o esperado (coluna `duracao_esperada_s`)? (sim / não)
- `som_igual_a_referencia`: mesmo apito da referência, sem cortes ou chiados? (sim / não)

---

## Depois dos testes
1. Salve as duas planilhas.
2. Registre os resultados no diário e no `sobre.md` do EXP004 e atualize os trechos do artigo:
   - nas limitações, sai "a abertura dos arquivos foi avaliada apenas em leitores de linha de comando";
   - no EXP004, entra o resultado nos visualizadores;
   - no EXP002, entra a reprodução, junto da frase do ffprobe.
