#!/bin/bash
# Actualiza todos los planetai-packs instalados: baja datos nuevos y redibuja Your maps.
H=~/planetai; P=~/.local/bin/planetai; T=$H/planetai-packs-tools
for d in "$H"/packs/*/; do
  id=$(basename "$d")
  [ -f "$d/_ppk.py" ] && [ -f "$d/fetch.py" ] && { echo "== $id"; $P run "$id" fetch; }
done
[ -d "$H/packs/osm-traces" ] && { echo "== osm-traces"; $P run osm-traces heatmap; }
python3 "$T/draw_your_maps.py"
[ -d "$H/packs/osm-traces" ] && python3 "$T/draw_traces.py"
true
