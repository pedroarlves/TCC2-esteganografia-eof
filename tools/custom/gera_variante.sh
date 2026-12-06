#!/usr/bin/env bash
# gera_variante.sh - gera UMA variante nova para os portadores do corpus
# (mesmo procedimento de gera_corpus.sh, para variantes criadas depois)
#
# Uso (na raiz do projeto):
#   tools/custom/gera_variante.sh VARIANTE PAYLOAD CONDICAO [ID_PORTADOR ...]
# Exemplo:
#   tools/custom/gera_variante.sh mp3_noid3_short corpus/audio/MP3_SHORT_NOID3.mp3 mp3_anexado
# Sem ID_PORTADOR, usa os 15 portadores de corpus/original/.
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$RAIZ"

[ $# -ge 3 ] || { sed -n '2,10p' "$0" >&2; exit 2; }
V=$1; P=$2; COND=$3; shift 3

ANEXA=tools/custom/anexa
GEN=corpus/generated
CSV=manifests/corpus.csv
HASHES=manifests/hashes.csv
LOG=$GEN/gera_corpus.log
DATA=$(date +%F)
FERRAMENTA_HASH="sha256sum (GNU coreutils $(sha256sum --version | head -1 | awk '{print $NF}'))"

sha() { sha256sum "$1" | cut -d' ' -f1; }
tam() { stat -c '%s' "$1"; }
campo() { awk -F, -v id="$1" -v c="$2" '$1 == id { print $c; exit }' "$CSV"; }

[ -x "$ANEXA" ] || { echo "Compile antes: gcc -std=c11 -Wall -Wextra -O2 -o $ANEXA $ANEXA.c" >&2; exit 1; }
[ -f "$P" ] || { echo "Payload inexistente: $P" >&2; exit 1; }
grep -q "^$P,$(sha "$P")," "$HASHES" || { echo "Payload sem registro em $HASHES: $P" >&2; exit 1; }
if [ -d "$GEN/$V" ] && [ -n "$(ls -A "$GEN/$V")" ]; then
    echo "$GEN/$V ja tem arquivos; abortando para nao duplicar os manifestos." >&2
    exit 1
fi

if [ $# -eq 0 ]; then
    set -- $(ls corpus/original/{jpeg,png,pdf}/*.{jpg,png,pdf} 2>/dev/null | xargs -n1 basename | sed 's/\.[^.]*$//')
fi

mkdir -p "$GEN/$V" "$GEN/sobre"
exec > >(tee -a "$LOG") 2>&1
echo "== gera_variante.sh $V - $(date '+%F %T')"
echo "anexa: $(sha "$ANEXA.c")  $ANEXA.c"

T_P=$(tam "$P"); H_P=$(sha "$P")
for ID_ORIG in "$@"; do
    ORIGINAL=$(campo "$ID_ORIG" 4)
    EXT=${ORIGINAL##*.}
    FORMATO=$(campo "$ID_ORIG" 2)
    FIM_LOGICO=$(campo "$ID_ORIG" 7)
    H_ORIG=$(sha "$ORIGINAL"); T_ORIG=$(tam "$ORIGINAL")
    [ "$H_ORIG" = "$(campo "$ID_ORIG" 6)" ] || { echo "ERRO: hash de $ORIGINAL difere do manifesto" >&2; exit 1; }
    EXC_ORIG=$((T_ORIG - FIM_LOGICO))

    ID="${ID_ORIG}_${V}"
    SAIDA="$GEN/$V/$ID.$EXT"
    COMANDO="$ANEXA $ORIGINAL $P $SAIDA"
    "$ANEXA" "$ORIGINAL" "$P" "$SAIDA" > /dev/null
    chmod 444 "$SAIDA"
    T_S=$(tam "$SAIDA"); H_S=$(sha "$SAIDA")

    [ "$(head -c "$T_ORIG" "$SAIDA" | sha256sum | cut -d' ' -f1)" = "$H_ORIG" ] || { echo "ERRO: prefixo de $SAIDA difere do original" >&2; exit 1; }
    [ "$(tail -c +$((T_ORIG + 1)) "$SAIDA" | sha256sum | cut -d' ' -f1)" = "$H_P" ] || { echo "ERRO: anexo de $SAIDA difere de $P" >&2; exit 1; }

    EXCEDENTE=$((EXC_ORIG + T_P))
    echo "$ID,$FORMATO,$V,$SAIDA,$T_S,$H_S,$FIM_LOGICO,$EXCEDENTE,$COND,\"derivado de $ID_ORIG; payload: $P; inicio do anexo: offset $T_ORIG\"" >> "$CSV"
    echo "$SAIDA,$H_S,$T_S,$DATA,$FERRAMENTA_HASH" >> "$HASHES"

    cat > "$GEN/sobre/$ID.md" <<SOBRE
# $ID

| Campo | Valor |
|---|---|
| Arquivo | \`$SAIDA\` |
| Variante | $V |
| Portador | $ID_ORIG (\`$ORIGINAL\`, $T_ORIG bytes, SHA-256 \`$H_ORIG\`) |
| Payload | \`$P\` ($T_P bytes, SHA-256 \`$H_P\`) |
| Comando | \`$COMANDO\` |
| Tamanho final | $T_S bytes |
| SHA-256 final | \`$H_S\` |
| Fim lógico do portador | $FIM_LOGICO |
| Excedente legítimo do portador | $EXC_ORIG bytes |
| Início do anexo | offset $T_ORIG |
| Excedente total esperado | $EXCEDENTE bytes |
| Condição esperada | $COND |
| Verificação | anexo extraido a partir do offset $T_ORIG identico a $(basename "$P") (SHA-256) |
| Data | $DATA |
SOBRE
    printf '%-26s %10s bytes  %s\n' "$ID" "$T_S" "$H_S"
done
echo "== concluido: $V ($# arquivos)"
