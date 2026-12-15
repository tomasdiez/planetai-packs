"""Draws the planetai-packs layers in the node's Place -> Map -> Your maps.
Runs on the host (outside the container). Reads ADMIN_TOKEN from ~/planetai/.env; the token never leaves the machine."""
import glob, json, math, os, sys, urllib.parse, urllib.request

HOME = os.path.expanduser(os.environ.get("PLANETAI_HOME", "~/planetai"))
BASE = os.environ.get("PLANETAI_URL", "http://localhost:8080").rstrip("/")
ACTOR, MAXF = "planetai-packs", int(os.environ.get("PPK_MAX_FEATURES", "400"))


def pack_name(pack):
    """the map is named like the pack (name: in its pack.yaml)"""
    y = os.path.join(HOME, "packs", pack, "pack.yaml")
    for line in open(y, encoding="utf-8"):
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip().strip('"')
    return pack


def env(key):
    for line in open(os.path.join(HOME, ".env"), encoding="utf-8"):
        if line.startswith(key + "="):
            return line.split("=", 1)[1].strip().strip('"')
    return ""


TOKEN = os.environ.get("ADMIN_TOKEN") or env("ADMIN_TOKEN")
NODE = env("NODE_NAME") or "node"
if not TOKEN:
    sys.exit("No encuentro ADMIN_TOKEN en ~/planetai/.env")
H = {"authorization": "Bearer " + TOKEN, "content-type": "application/json"}


def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method, headers=H,
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}


def ribbon(coords, w=5.0, keep=60):
    """a line as a thin polygon (w metres wide): the node writes a length on every leg of a line, not on an area"""
    if len(coords) > keep:
        step = math.ceil(len(coords) / keep)
        coords = coords[::step] + [coords[-1]]
    if len(coords) < 2:
        return None
    la0 = math.radians(coords[0][1])
    kx, ky = 111320.0 * math.cos(la0), 111320.0
    left, right = [], []
    for i, (x, y) in enumerate(coords):
        a = coords[max(0, i - 1)]; b = coords[min(len(coords) - 1, i + 1)]
        dx, dy = (b[0] - a[0]) * kx, (b[1] - a[1]) * ky
        n = math.hypot(dx, dy) or 1.0
        ox, oy = -dy / n * w / 2 / kx, dx / n * w / 2 / ky
        left.append([x + ox, y + oy]); right.append([x - ox, y - oy])
    ring = left + right[::-1] + [left[0]]
    return {"type": "Polygon", "coordinates": [ring]}


try:
    g = call("GET", "/place/maps")
except Exception as e:
    sys.exit(f"Could not reach the node at {BASE} ({e}). Is it running? Try: planetai status")
pal = g.get("palette") or {"1": 1, "2": 2, "3": 3, "4": 4}
keys = range(len(pal)) if isinstance(pal, list) else pal.keys()
pal = sorted(n for n in map(int, keys) if n > 0)

# maps drawn by version 0.2 had Spanish names ("Movilidad · ..."): remove them once
for old in [m for m in g.get("maps", []) if str(m.get("name", "")).startswith("Movilidad · ")]:
    try:
        call("DELETE", f"/place/maps/{old['id']}?confirm={urllib.parse.quote(old['name'])}&actor={ACTOR}")
    except Exception as e:
        print("  could not remove", old["name"], e)

for path in sorted(glob.glob(os.path.join(HOME, "out", "planetai-packs", "*", NODE, "layer.geojson"))):
    pack = path.split(os.sep)[-3]
    if not os.path.isfile(os.path.join(HOME, "packs", pack, "_ppk.py")):
        continue
    feats = json.load(open(path)).get("features", [])
    if not feats:
        continue
    # lines first, longest first, then points: the cap keeps what matters most
    feats.sort(key=lambda f: (f["geometry"]["type"] != "LineString", -f["properties"].get("length_m", 0)))
    feats = feats[:MAXF]
    name = pack_name(pack)
    for old in [m for m in g.get("maps", []) if m.get("name") == name]:
        call("DELETE", f"/place/maps/{old['id']}?confirm={urllib.parse.quote(name)}&actor={ACTOR}")
    m = call("POST", "/place/maps", {"name": name, "actor": ACTOR})["map"]
    kinds = sorted({f["properties"].get("kind", "") for f in feats})
    colour = {k: pal[i % len(pal)] for i, k in enumerate(kinds)}
    n = 0
    for f in feats:
        p = f["properties"]
        note = " · ".join(str(v) for k, v in p.items() if v not in ("", None))
        if f["geometry"]["type"] == "LineString":
            geom, kind = ribbon(f["geometry"]["coordinates"]), "area"
        else:
            geom, kind = f["geometry"], "marker"
        if not geom:
            continue
        try:
            call("POST", f"/place/maps/{m['id']}/marks", {"type": "Feature", "geometry": geom, "actor": ACTOR,
                 "properties": {"kind": kind, "note": note[:480], "colour": colour[p.get("kind", "")]}})
            n += 1
        except Exception as e:
            print("  error:", e)
    print(f"{name}: {n} of {len(feats)} features in Place -> Map -> Your maps")
