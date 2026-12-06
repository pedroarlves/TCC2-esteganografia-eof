#!/usr/bin/env bash
# gera_intercalado.sh - variantes com o anexo SEGUIDO de dados legitimos do portador
#   PDF01-PDF05 : tools/custom/anexa + nova revisao incremental (tools/custom/insere_revisao.py)
#   JPEG01      : anexo entre a imagem principal e a imagem MPF (tools/custom/insere_mpf.py)
# Variantes: mp3_intercalado_short (MP3_SHORT), mp3_intercalado_long (MP3_LONG),
#            non_mp3_intercalado (NON_MP3.bin)
# Uso (na raiz do projeto): tools/custom/gera_intercalado.sh
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$RAIZ"

GEN=corpus/generated
CSV=manifests/corpus.csv
HASHES=manifests/hashes.csv
LOG=$GEN/gera_corpus.log
DATA=$(date +%F)
FERRAMENTA_HASH="sha256sum (GNU coreutils $(sha256sum --version | head -1 | awk '{print $NF}'))"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

declare -A PAYLOAD=(
    [mp3_intercalado_short]=corpus/audio/MP3_SHORT.mp3
    [mp3_intercalado_long]=corpus/audio/MP3_LONG.mp3
    [non_mp3_intercalado]=corpus/audio/NON_MP3.bin
)
declare -A CONDICAO=(
    [mp3_intercalado_short]=mp3_anexado
    [mp3_intercalado_long]=mp3_anexado
    [non_mp3_intercalado]=excedente_nao_mp3
)
VARIANTES="mp3_intercalado_short mp3_intercalado_long non_mp3_intercalado"
PORTADORES="JPEG01 PDF01 PDF02 PDF03 PDF04 PDF05"

sha() { sha256sum "$1" | cut -d' ' -f1; }
tam() { stat -c '%s' "$1"; }
campo() { awk -F, -v id="$1" -v c="$2" '$1 == id { print $c; exit }' "$CSV"; }

for V in $VARIANTES; do
    if [ -d "$GEN/$V" ] && [ -n "$(ls -A "$GEN/$V")" ]; then
        echo "$GEN/$V ja tem arquivos; abortando para nao duplicar os manifestos." >&2
        exit 1
    fi
done

mkdir -p "$GEN/sobre"
exec > >(tee -a "$LOG") 2>&1
echo "== gera_intercalado.sh - $(date '+%F %T')"
for f in tools/custom/anexa.c tools/custom/insere_revisao.py tools/custom/insere_mpf.py; do
    echo "$(sha "$f")  $f"
done

for V in $VARIANTES; do
    mkdir -p "$GEN/$V"
    P=${PAYLOAD[$V]}; T_P=$(tam "$P"); H_P=$(sha "$P")
    for ID_ORIG in $PORTADORES; do
        ORIGINAL=$(campo "$ID_ORIG" 4)
        EXT=${ORIGINAL##*.}
        FORMATO=$(campo "$ID_ORIG" 2)
        [ "$(sha "$ORIGINAL")" = "$(campo "$ID_ORIG" 6)" ] || { echo "ERRO: hash de $ORIGINAL difere do manifesto" >&2; exit 1; }
        T_ORIG=$(tam "$ORIGINAL")
        ID="${ID_ORIG}_${V}"
        SAIDA="$GEN/$V/$ID.$EXT"

        if [ "$FORMATO" = PDF ]; then
            INICIO=$T_ORIG
            tools/custom/anexa "$ORIGINAL" "$P" "$TMP/$ID.$EXT" > /dev/null
            python3 tools/custom/insere_revisao.py "$TMP/$ID.$EXT" "$SAIDA" "revisao posterior ao anexo"
            COMANDO="tools/custom/anexa $ORIGINAL $P TMP; python3 tools/custom/insere_revisao.py TMP $SAIDA 'revisao posterior ao anexo'"
            DEPOIS="nova revisao incremental do PDF"
        else
            INICIO=$(campo "$ID_ORIG" 7)
            python3 tools/custom/insere_mpf.py "$ORIGINAL" "$P" "$SAIDA" > /dev/null
            COMANDO="python3 tools/custom/insere_mpf.py $ORIGINAL $P $SAIDA"
            DEPOIS="imagem secundaria MPF (offset corrigido no indice MP)"
        fi
        chmod 444 "$SAIDA"
        T_S=$(tam "$SAIDA"); H_S=$(sha "$SAIDA")
        [ "$(tail -c +$((INICIO + 1)) "$SAIDA" | head -c "$T_P" | sha256sum | cut -d' ' -f1)" = "$H_P" ] \
            || { echo "ERRO: anexo de $SAIDA difere de $P" >&2; exit 1; }
        FIM_ANEXO=$((INICIO + T_P))

        echo "$ID,$FORMATO,$V,$SAIDA,$T_S,$H_S,$T_S,$T_P,${CONDICAO[$V]},\"derivado de $ID_ORIG; payload: $P; inicio do anexo: offset $INICIO; fim do anexo: offset $FIM_ANEXO; seguido de $DEPOIS\"" >> "$CSV"
        echo "$SAIDA,$H_S,$T_S,$DATA,$FERRAMENTA_HASH" >> "$HASHES"

        cat > "$GEN/sobre/$ID.md" <<SOBRE
# $ID

| Campo | Valor |
|---|---|
| Arquivo | \`$SAIDA\` |
| Variante | $V |
| Portador | $ID_ORIG (\`$ORIGINAL\`, $T_ORIG bytes) |
| Payload | \`$P\` ($T_P bytes, SHA-256 \`$H_P\`) |
| Comando | \`$COMANDO\` |
| Tamanho final | $T_S bytes |
| SHA-256 final | \`$H_S\` |
| Anexo | offsets $INICIO a $((FIM_ANEXO - 1)) |
| Depois do anexo | $DEPOIS |
| Fim lógico do arquivo final | $T_S (o anexo NÃO está no fim físico) |
| Condição esperada | ${CONDICAO[$V]} |
| Verificação | bytes $INICIO..$((FIM_ANEXO - 1)) identicos a $(basename "$P") (SHA-256) |
| Data | $DATA |
SOBRE
        printf '%-32s %10s bytes  anexo %d..%d  %s\n' "$ID" "$T_S" "$INICIO" "$((FIM_ANEXO - 1))" "$H_S"
    done
done
echo "== concluido: $(ls "$GEN"/{mp3_intercalado_short,mp3_intercalado_long,non_mp3_intercalado} | grep -c '\.') arquivos"
