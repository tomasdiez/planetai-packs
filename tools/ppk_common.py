"""Shared helpers for planetai-packs (copied into each pack as _ppk.py; the node does not share modules)."""
import json, math, os, time, urllib.parse, urllib.request

UA = "planetai-packs/0.1 (+https://github.com/; contact via the node keeper)"
OVERPASS = [u.strip() for u in os.environ.get(
    "PPK_OVERPASS",
    "https://overpass.private.coffee/api/interpreter,https://overpass-api.de/api/interpreter,https://ovp.dresel.systems/api/interpreter",
).split(",") if u.strip()]


def node():
    return os.environ.get("NODE_NAME", "node"), float(os.environ["NODE_LAT"]), float(os.environ["NODE_LON"])


def outdir(pack):
    name = os.environ.get("NODE_NAME", "node")
    d = os.path.join(os.environ.get("PACK_OUT", "/app/out"), "planetai-packs", pack, name)
    os.makedirs(d, exist_ok=True)
    return d


def get(url, timeout=120, data=None, headers=None):
    h = {"User-Agent": UA}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def overpass(query, timeout=180):
    """One query, tried on each instance in turn. Returns the parsed JSON."""
    body = urllib.parse.urlencode({"data": query}).encode()
    last = None
    for url in OVERPASS:
        try:
            raw = get(url, timeout=timeout, data=body)
            return json.loads(raw)
        except Exception as e:  # overloaded instance, ban, timeout: try the next one
            last = e
            print(f"  overpass {url.split('/')[2]}: {e}")
            time.sleep(2)
    raise RuntimeError(f"no Overpass instance answered ({last})")


def hav(a, b):
    """metres between (lat, lon) points"""
    r = 6371008.8
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def line_m(geom):
    """length in metres of an Overpass `out geom` geometry list [{lat, lon}, ...]"""
    pts = [(g["lat"], g["lon"]) for g in geom or []]
    return sum(hav(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def area_m2(geom):
    """area in m2 of a closed ring (equirectangular, good to a few % at city scale)"""
    pts = [(g["lat"], g["lon"]) for g in geom or []]
    if len(pts) < 4:
        return 0.0
    la0 = math.radians(sum(p[0] for p in pts) / len(pts))
    k = 111320.0
    xy = [(p[1] * k * math.cos(la0), p[0] * k) for p in pts]
    return abs(sum(xy[i][0] * xy[i + 1][1] - xy[i + 1][0] * xy[i][1] for i in range(len(xy) - 1))) / 2


def centre(el):
    if "center" in el:
        return el["center"]["lat"], el["center"]["lon"]
    if "lat" in el:
        return el["lat"], el["lon"]
    g = el.get("geometry") or []
    return (sum(p["lat"] for p in g) / len(g), sum(p["lon"] for p in g) / len(g)) if g else (None, None)


def feature_line(el, props):
    return {"type": "Feature", "properties": props,
            "geometry": {"type": "LineString", "coordinates": [[p["lon"], p["lat"]] for p in el.get("geometry") or []]}}


def feature_point(lat, lon, props):
    return {"type": "Feature", "properties": props, "geometry": {"type": "Point", "coordinates": [lon, lat]}}


def save(pack, summary, features=None):
    d = outdir(pack)
    summary = dict(summary)
    summary.setdefault("computed_at", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    json.dump(summary, open(os.path.join(d, "summary.json"), "w"), indent=1, ensure_ascii=False)
    if features is not None:
        json.dump({"type": "FeatureCollection", "features": features},
                  open(os.path.join(d, "layer.geojson"), "w"), ensure_ascii=False)
    print(f"  saved: out/planetai-packs/{pack}/{summary.get('node', '')}/summary.json")
    for k, v in summary.get("metrics", {}).items():
        print(f"    {k:28s} {v}")
    return d


def read_summary(pack):
    name = os.environ.get("NODE_NAME", "node")
    p = os.path.join(os.environ.get("PACK_OUT", "/app/out"), "planetai-packs", pack, name, "summary.json")
    return json.load(open(p)) if os.path.exists(p) else None


def adapter_rows(pack, sensor_id, sensor_name, licence):
    """(sensors, readings) for the node, from the last summary.json. No network."""
    import datetime as dt
    s = read_summary(pack)
    if not s:
        return [], []
    ts = dt.datetime.strptime(s["computed_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    sensors = [{"sensor_id": sensor_id, "source": pack, "name": sensor_name, "lat": s["lat"], "lon": s["lon"],
                "indoor": False, "local": True, "kind": "model", "scale": "community", "cadence": "P7D",
                "meta": {"attribution": s.get("attribution", ""), "licence": licence}}]
    readings = [(ts, sensor_id, k, float(v)) for k, v in s.get("metrics", {}).items() if v is not None]
    return sensors, readings
