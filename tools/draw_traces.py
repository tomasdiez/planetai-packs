"""Dibuja las zonas con mas transito en Place -> Map -> Your maps (corre en el PC, fuera del contenedor)."""
import json, math, os, sys, urllib.parse, urllib.request

BASE = os.environ.get("PLANETAI_URL", "http://localhost:8080").rstrip("/")
NAME, ACTOR, S, TOP = "routes_cyclist&running", "osm-traces", 0.0006, 400


def token():
    t = os.environ.get("ADMIN_TOKEN")
    if t:
        return t
    for line in open(os.path.expanduser("~/planetai/.env"), encoding="utf-8"):
        if line.startswith("ADMIN_TOKEN="):
            return line.split("=", 1)[1].strip().strip('"')
    raise SystemExit("No encuentro ADMIN_TOKEN en ~/planetai/.env")


H = {"authorization": "Bearer " + token(), "content-type": "application/json"}


def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method, headers=H,
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}


try:
    cells = call("GET", "/osm-traces/cells")
except Exception as e:
    sys.exit(f"No pude hablar con el nodo en {BASE} ({e}). ¿Está encendido? Prueba: planetai status")
B = {}
for la, lo, k in cells:
    key = (round(la / S), round(lo / S))
    B[key] = B.get(key, 0) + k
top = sorted(([a * S, b * S, k] for (a, b), k in B.items()), key=lambda x: -x[2])[:TOP]

g = call("GET", "/place/maps")
for old in [m for m in g.get("maps", []) if m.get("name") in (NAME, "Rutas abiertas (OSM)")]:
    call("DELETE", f"/place/maps/{old['id']}?confirm={urllib.parse.quote(old['name'])}&actor={ACTOR}")
m = call("POST", "/place/maps", {"name": NAME, "actor": ACTOR})["map"]

pal = g.get("palette") or {"1": 1, "2": 2, "3": 3}
keys = range(len(pal)) if isinstance(pal, list) else pal.keys()
pal = sorted(n for n in map(int, keys) if n > 0)[:3]
mx, mn, d = top[0][2], top[-1][2], S / 2
n = 0
for la, lo, k in top:
    f = (math.log(k) - math.log(mn)) / (math.log(mx) - math.log(mn) + 1e-9)
    col = pal[min(len(pal) - 1, int(f * len(pal)))]
    ring = [[lo - d, la - d], [lo + d, la - d], [lo + d, la + d], [lo - d, la + d], [lo - d, la - d]]
    try:
        call("POST", f"/place/maps/{m['id']}/marks", {"type": "Feature", "geometry": {"type": "Polygon", "coordinates": [ring]},
             "properties": {"kind": "area", "note": f"{k} puntos GPS (OpenStreetMap, ODbL)", "colour": col}, "actor": ACTOR})
        n += 1
    except Exception as e:
        print("  error:", e)
print(f"mapa: {n} de {len(top)} zonas en Place -> Map -> Your maps -> {NAME}")
