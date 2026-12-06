#!/usr/bin/env bash
# gera_eml_corpus.sh - uma mensagem EML local (sem envio) para cada amostra das variantes indicadas
# Grava em corpus/eml/<ID>.eml, registra em manifests/ e cria corpus/eml/sobre/<ID>.md
#
# Uso (na raiz do projeto): tools/custom/gera_eml_corpus.sh VARIANTE [VARIANTE ...]
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$RAIZ"
[ $# -ge 1 ] || { sed -n '2,5p' "$0" >&2; exit 2; }

EML=corpus/eml
CSV=manifests/corpus.csv
HASHES=manifests/hashes.csv
LOG=$EML/gera_eml.log
DATA=$(date +%F)
FERRAMENTA_HASH="sha256sum (GNU coreutils $(sha256sum --version | head -1 | awk '{print $NF}'))"
sha() { sha256sum "$1" | cut -d' ' -f1; }

mkdir -p "$EML/sobre"
exec > >(tee -a "$LOG") 2>&1
echo "== gera_eml_corpus.sh $* - $(date '+%F %T')"
echo "$(sha tools/custom/gera_eml.py)  tools/custom/gera_eml.py"

for V in "$@"; do
    awk -F, -v v="$V" 'NR > 1 && $3 == v { print $1 "," $2 "," $4 "," $9 }' "$CSV" > "$EML/.lista"
    while IFS=, read -r ID FORMATO ARQ COND; do
        SAIDA="$EML/$ID.eml"
        [ ! -e "$SAIDA" ] || { echo "ja existe: $SAIDA" >&2; exit 1; }
        [ "$(sha "$ARQ")" = "$(awk -F, -v a="$ARQ" '$1 == a { print $2 }' "$HASHES")" ] || { echo "ERRO: hash de $ARQ" >&2; exit 1; }
        TIPO=$(python3 tools/custom/gera_eml.py "$ARQ" "$SAIDA" | sed 's/.*(\(.*\))$/\1/')
        chmod 444 "$SAIDA"
        H=$(sha "$SAIDA"); T=$(stat -c %s "$SAIDA")
        echo "${ID}_eml,EML,eml,$SAIDA,$T,$H,,,$COND,\"mensagem local com 1 anexo base64 ($TIPO): $ARQ (SHA-256 $(sha "$ARQ"))\"" >> "$CSV"
        echo "$SAIDA,$H,$T,$DATA,$FERRAMENTA_HASH" >> "$HASHES"
        cat > "$EML/sobre/$ID.md" <<SOBRE
# ${ID}_eml

| Campo | Valor |
|---|---|
| Mensagem | \`$SAIDA\` ($T bytes, SHA-256 \`$H\`) |
| Anexo | \`$ARQ\` (SHA-256 \`$(sha "$ARQ")\`) |
| Tipo MIME / codificação | $TIPO / base64 |
| Comando | \`python3 tools/custom/gera_eml.py $ARQ $SAIDA\` |
| Remetente / destinatário | laboratorio@tcc2.invalid / perito@tcc2.invalid (domínio reservado; nada foi enviado) |
| Condição esperada do anexo | $COND |
| Data | $DATA |
SOBRE
        printf '%-26s %9s bytes  %s\n' "$ID.eml" "$T" "$H"
    done < "$EML/.lista"
done
rm -f "$EML/.lista"
echo "== concluido: $(ls "$EML"/*.eml | wc -l) mensagens em $EML"
