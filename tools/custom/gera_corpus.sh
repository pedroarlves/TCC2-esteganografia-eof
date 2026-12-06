#!/usr/bin/env bash
# gera_corpus.sh - gera as 4 variantes de cada portador do corpus
#   clean     : copia do original, sem anexo
#   mp3_short : original + corpus/audio/MP3_SHORT.mp3
#   mp3_long  : original + corpus/audio/MP3_LONG.mp3
#   non_mp3   : original + corpus/audio/NON_MP3.bin
# Para cada variante: grava o arquivo, verifica o anexo por SHA-256, registra em
# manifests/corpus.csv e manifests/hashes.csv e cria corpus/generated/sobre/<ID>.md
#
# Uso (na raiz do projeto): tools/custom/gera_corpus.sh
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$RAIZ"

ANEXA=tools/custom/anexa
GEN=corpus/generated
CSV=manifests/corpus.csv
HASHES=manifests/hashes.csv
LOG=$GEN/gera_corpus.log
DATA=$(date +%F)
FERRAMENTA_HASH="sha256sum (GNU coreutils $(sha256sum --version | head -1 | awk '{print $NF}'))"

declare -A PAYLOAD=(
    [mp3_short]=corpus/audio/MP3_SHORT.mp3
    [mp3_long]=corpus/audio/MP3_LONG.mp3
    [non_mp3]=corpus/audio/NON_MP3.bin
)
declare -A CONDICAO=(
    [mp3_short]=mp3_anexado
    [mp3_long]=mp3_anexado
    [non_mp3]=excedente_nao_mp3
)
VARIANTES="clean mp3_short mp3_long non_mp3"

sha() { sha256sum "$1" | cut -d' ' -f1; }
tam() { stat -c '%s' "$1"; }
campo() { awk -F, -v id="$1" -v c="$2" '$1 == id { print $c; exit }' "$CSV"; }

[ -x "$ANEXA" ] || { echo "Compile antes: gcc -std=c11 -Wall -Wextra -O2 -o $ANEXA $ANEXA.c" >&2; exit 1; }
if [ -n "$(find "$GEN" -type f \( -name '*.jpg' -o -name '*.png' -o -name '*.pdf' \) 2>/dev/null)" ]; then
    echo "Ja existem arquivos em $GEN; abortando para nao duplicar os manifestos." >&2
    exit 1
fi

mkdir -p "$GEN"/{clean,mp3_short,mp3_long,non_mp3,sobre}
exec > >(tee -a "$LOG") 2>&1
echo "== gera_corpus.sh - $(date '+%F %T')"
echo "anexa: $(sha "$ANEXA.c")  $ANEXA.c"

for ORIGINAL in corpus/original/{jpeg,png,pdf}/*.{jpg,png,pdf}; do
    [ -f "$ORIGINAL" ] || continue
    BASE=$(basename "$ORIGINAL")
    ID_ORIG=${BASE%.*}
    EXT=${BASE##*.}
    FORMATO=$(campo "$ID_ORIG" 2)
    FIM_LOGICO=$(campo "$ID_ORIG" 7)
    COND_ORIG=$(campo "$ID_ORIG" 9)
    H_ORIG=$(sha "$ORIGINAL")
    T_ORIG=$(tam "$ORIGINAL")

    [ "$H_ORIG" = "$(campo "$ID_ORIG" 6)" ] || { echo "ERRO: hash de $ORIGINAL difere do manifesto" >&2; exit 1; }
    EXC_ORIG=$((T_ORIG - FIM_LOGICO))

    for V in $VARIANTES; do
        ID="${ID_ORIG}_${V}"
        SAIDA="$GEN/$V/$ID.$EXT"

        if [ "$V" = clean ]; then
            COMANDO="cp $ORIGINAL $SAIDA"
            cp "$ORIGINAL" "$SAIDA"
            P=""; T_P=0; H_P=""; COND=$COND_ORIG
            DESC_P="nenhum"; INICIO="n/a"
        else
            P=${PAYLOAD[$V]}
            COMANDO="$ANEXA $ORIGINAL $P $SAIDA"
            "$ANEXA" "$ORIGINAL" "$P" "$SAIDA" > /dev/null
            T_P=$(tam "$P"); H_P=$(sha "$P"); COND=${CONDICAO[$V]}
        fi
        chmod 444 "$SAIDA"

        T_S=$(tam "$SAIDA"); H_S=$(sha "$SAIDA")
        # verificacao: prefixo identico ao original e anexo identico ao payload
        H_PREFIXO=$(head -c "$T_ORIG" "$SAIDA" | sha256sum | cut -d' ' -f1)
        [ "$H_PREFIXO" = "$H_ORIG" ] || { echo "ERRO: prefixo de $SAIDA difere do original" >&2; exit 1; }
        [ "$T_S" -eq $((T_ORIG + T_P)) ] || { echo "ERRO: tamanho de $SAIDA inesperado" >&2; exit 1; }
        if [ -n "$P" ]; then
            H_ANEXO=$(tail -c +$((T_ORIG + 1)) "$SAIDA" | sha256sum | cut -d' ' -f1)
            [ "$H_ANEXO" = "$H_P" ] || { echo "ERRO: anexo de $SAIDA difere de $P" >&2; exit 1; }
            VERIF="anexo extraido a partir do offset $T_ORIG identico a $(basename "$P") (SHA-256)"
            DESC_P="\`$P\` ($T_P bytes, SHA-256 \`$H_P\`)"; INICIO="offset $T_ORIG"
        else
            VERIF="arquivo identico ao original (SHA-256)"
        fi

        EXCEDENTE=$((EXC_ORIG + T_P))
        echo "$ID,$FORMATO,$V,$SAIDA,$T_S,$H_S,$FIM_LOGICO,$EXCEDENTE,$COND,\"derivado de $ID_ORIG; payload: ${P:-nenhum}; inicio do anexo: $INICIO\"" >> "$CSV"
        echo "$SAIDA,$H_S,$T_S,$DATA,$FERRAMENTA_HASH" >> "$HASHES"

        cat > "$GEN/sobre/$ID.md" <<SOBRE
# $ID

| Campo | Valor |
|---|---|
| Arquivo | \`$SAIDA\` |
| Variante | $V |
| Portador | $ID_ORIG (\`$ORIGINAL\`, $T_ORIG bytes, SHA-256 \`$H_ORIG\`) |
| Payload | $DESC_P |
| Comando | \`$COMANDO\` |
| Tamanho final | $T_S bytes |
| SHA-256 final | \`$H_S\` |
| Fim lógico do portador | $FIM_LOGICO |
| Excedente legítimo do portador | $EXC_ORIG bytes |
| Início do anexo | $INICIO |
| Excedente total esperado | $EXCEDENTE bytes |
| Condição esperada | $COND |
| Verificação | $VERIF |
| Data | $DATA |
SOBRE
        printf '%-22s %10s bytes  %s\n' "$ID" "$T_S" "$H_S"
    done
done

echo "== concluido: $(find "$GEN" -type f \( -name '*.jpg' -o -name '*.png' -o -name '*.pdf' \) | wc -l) arquivos"
