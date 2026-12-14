#!/usr/bin/env bash
# planetai-packs: instala packs tematicos en un nodo PLANETAI (v0.94+).
#   curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility
#   ... | bash -s -- mobility/cycling mobility/public-transport
set -e
REPO="${PLANETAI_PACKS_REPO:-tomasvivanco/planetai-packs}"; REF="${PLANETAI_PACKS_REF:-main}"
H=~/planetai; E=$H/.env; P=~/.local/bin/planetai; T=$H/planetai-packs-tools
WHAT="${*:-mobility}"
[ -f "$E" ] || { echo "No encuentro un nodo PLANETAI en ~/planetai"; exit 1; }
N=$(grep '^NODE_NAME=' "$E" | cut -d= -f2)

HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [ -n "$HERE" ] && [ -f "$HERE/tools/draw_your_maps.py" ]; then SRC="$HERE"; else
  SRC=$(mktemp -d); echo "⬇️  Bajando $REPO@$REF ..."
  curl -fsSL "https://codeload.github.com/$REPO/tar.gz/$REF" | tar xz -C "$SRC" --strip-components=1
fi

FOLDERS=()
for w in $WHAT; do
  if [ -f "$SRC/$w/pack.yaml" ]; then FOLDERS+=("$SRC/$w")
  elif [ -d "$SRC/$w" ]; then for f in "$SRC/$w"/*/pack.yaml; do [ -f "$f" ] && FOLDERS+=("$(dirname "$f")"); done
  else echo "⚠️  No existe: $w"; fi
done
[ ${#FOLDERS[@]} -gt 0 ] || { echo "Nada que instalar"; exit 1; }

mkdir -p "$H/packs" "$T"
rm -rf "$H/packs/mobility-car"   # pack de una version anterior, ahora dividido en roads/parking/ev
for f in "${FOLDERS[@]}"; do
  id=$(grep '^id:' "$f/pack.yaml" | head -1 | awk '{print $2}')
  rm -rf "$H/packs/$id"; cp -r "$f" "$H/packs/$id"
  [ -f "$f/spec.json" ] && python3 "$SRC/tools/build.py" helpers "$H/packs/$id"
  sed -i.bak "s/osm-traces-scl/osm-traces-$N/g" "$H/packs/$id/pack.yaml" && rm -f "$H/packs/$id/pack.yaml.bak"
  echo "📦 $id"
done
cp "$SRC"/tools/draw_your_maps.py "$SRC"/tools/draw_traces.py "$SRC"/tools/update-all.sh "$T"/
chmod +x "$T/update-all.sh"

if grep -q '^PACKS_ALLOW_CODE=' "$E"; then sed -i.bak 's/^PACKS_ALLOW_CODE=.*/PACKS_ALLOW_CODE=1/' "$E" && rm -f "$E.bak"; else echo 'PACKS_ALLOW_CODE=1' >> "$E"; fi
$P packs install; $P restart; sleep 30
(crontab -l 2>/dev/null | grep -v -e planetai-packs -e osm-traces; echo "0 4 * * 1 $T/update-all.sh >/dev/null 2>&1") | crontab -
echo "🛰️  Bajando datos y dibujando mapas (varios minutos)..."
"$T/update-all.sh"
echo "✅ LISTO. Dashboard: Now → Also read here · Place → Map → Your maps. Se actualiza solo cada lunes a las 4 AM."
