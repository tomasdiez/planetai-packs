"""Shared helpers for the osm-traces pack (not a script)."""
import json, math, os, time, urllib.request, xml.etree.ElementTree as ET

API = "https://api.openstreetmap.org/api/0.6/trackpoints"
UA = "planetai-node osm-traces pack/0.1"
CELL_DEG = 0.0002  # ~20 m


def node():
    return (os.environ.get("NODE_NAME", "node"), float(os.environ["NODE_LAT"]), float(os.environ["NODE_LON"]))


def outdir(name):
    d = os.path.join(os.environ.get("PACK_OUT", "/app/out"), "osm-traces", name)
    os.makedirs(d, exist_ok=True)
    return d


def bbox(lat, lon, km):
    dlat = km / 111.32
    dlon = km / (111.32 * math.cos(math.radians(lat)))
    return lon - dlon, lat - dlat, lon + dlon, lat + dlat


def parse_points(xml_bytes):
    pts, traces = [], 0
    root = ET.fromstring(xml_bytes)
    for el in root.iter():
        tag = el.tag.rsplit("}", 1)[-1]
        if tag == "trk":
            traces += 1
        elif tag == "trkpt":
            pts.append((float(el.get("lat")), float(el.get("lon"))))
    return pts, traces


def fetch_page(b, page):
    url = f"{API}?bbox={b[0]:.5f},{b[1]:.5f},{b[2]:.5f},{b[3]:.5f}&page={page}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


def grid(points):
    cells = {}
    for la, lo in points:
        k = (round(la / CELL_DEG), round(lo / CELL_DEG))
        cells[k] = cells.get(k, 0) + 1
    return [[k[0] * CELL_DEG, k[1] * CELL_DEG, n] for k, n in cells.items()]
