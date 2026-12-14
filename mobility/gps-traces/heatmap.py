"""Baja trazas GPS publicas de OpenStreetMap y dibuja un mapa de calor (out/osm-traces/<nodo>/)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

name, lat, lon = C.node()
km = float(os.environ.get("OSMTR_RADIUS_KM", "3") or 3)
pages = int(os.environ.get("OSMTR_PAGES", "40") or 40)
b = C.bbox(lat, lon, km)
print(f"osm-traces: {name} · {lat:.5f}, {lon:.5f} · cuadrado de {2*km:g} km")

points, traces = [], 0
for p in range(pages):
    try:
        pts, tr = C.parse_points(C.fetch_page(b, p))
    except Exception as e:
        print(f"  pagina {p}: error {e}"); break
    points += pts; traces += tr
    print(f"  pagina {p}: {len(pts)} puntos (total {len(points)})")
    if len(pts) < 5000:
        break
    time.sleep(1)

cells = C.grid(points)
d = C.outdir(name)
summary = {"node": name, "lat": lat, "lon": lon, "radius_km": km, "bbox": b,
           "points": len(points), "traces": traces, "cells": len(cells),
           "area_km2": round((2 * km) ** 2, 2),
           "computed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "attribution": "GPS traces (c) OpenStreetMap contributors, ODbL 1.0"}
json.dump(summary, open(os.path.join(d, "summary.json"), "w"), indent=1)
json.dump(cells, open(os.path.join(d, "cells.json"), "w"))

mx = max([c[2] for c in cells] or [1])
html = f"""<!doctype html><html><head><meta charset="utf-8"><title>routes_cyclist&running · {name}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">
<style>html,body,#m{{height:100%;margin:0}}#i{{position:absolute;z-index:999;top:10px;left:50px;background:#fff;padding:8px 12px;font:13px system-ui;border-radius:6px;box-shadow:0 1px 4px #0004}}</style>
</head><body><div id="m"></div><div id="i"><b>routes_cyclist&running · {name}</b><br>{len(points):,} puntos GPS · {traces} trazas · {2*km:g} km<br><small>Trazas GPS © OpenStreetMap contributors (ODbL)</small></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet.heat/0.2.0/leaflet-heat.js"></script>
<script>
var m=L.map('m').setView([{lat},{lon}],14);
L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{{z}}/{{y}}/{{x}}',{{maxZoom:16,attribution:'Tiles © Esri'}}).addTo(m);
var c={json.dumps(cells)};
L.heatLayer(c.map(function(p){{return [p[0],p[1],Math.min(1,Math.log(1+p[2])/Math.log(1+{mx}))];}}),{{radius:6,blur:8,maxZoom:17,gradient:{{0.2:'#3b0f70',0.4:'#8c2981',0.6:'#de4968',0.8:'#fe9f6d',1:'#fcfdbf'}}}}).addTo(m);
L.circleMarker([{lat},{lon}],{{radius:5,color:'#fff'}}).addTo(m).bindTooltip('{name}');
L.rectangle([[{b[1]},{b[0]}],[{b[3]},{b[2]}]],{{color:'#fff',weight:1,fill:false,dashArray:'4'}}).addTo(m);
</script></body></html>"""
open(os.path.join(d, "heatmap.html"), "w").write(html)
print(f"listo: {len(points)} puntos, {traces} trazas, {len(cells)} celdas de ~20 m")
print(f"mapa: out/osm-traces/{name}/heatmap.html")
