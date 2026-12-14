"""GBFS engine: shared bikes, scooters, mopeds and cars near the node, from open GBFS feeds (+ OSM)."""
import csv, io, json, math, os, time, urllib.parse
import _ppk as K

SYSTEMS = "https://raw.githubusercontent.com/MobilityData/gbfs/master/systems.csv"
GROUPS = {"bike": {"bicycle", "cargo_bicycle"}, "scooter": {"scooter", "scooter_standing", "scooter_seated", "moped"},
          "car": {"car"}}


def _j(url):
    return json.loads(K.get(url, timeout=60))


def _feeds(url):
    d = _j(url).get("data", {})
    feeds = d.get("feeds") or next((v.get("feeds") for v in d.values() if isinstance(v, dict) and v.get("feeds")), [])
    return {f["name"]: f["url"] for f in feeds}


def discover(lat, lon, R):
    """Open GBFS systems that have a station or vehicle within R of the node; cached 30 days for all GBFS packs."""
    manual = [u.strip() for u in os.environ.get("GBFS_URLS", "").split(",") if u.strip()]
    if manual:
        return manual
    d = os.path.join(os.path.dirname(K.outdir("_gbfs")), os.environ.get("NODE_NAME", "node"))
    cache = os.path.join(K.outdir("_gbfs"), "systems.json")
    if os.path.exists(cache) and time.time() - os.path.getmtime(cache) < 30 * 86400:
        return json.load(open(cache))
    rev = _j("https://nominatim.openstreetmap.org/reverse?format=jsonv2&zoom=10&accept-language=en&lat=%s&lon=%s" % (lat, lon))
    addr = rev.get("address", {})
    cc = addr.get("country_code", "").upper()
    places = {addr.get(k, "").lower() for k in ("city", "town", "municipality", "county", "state") if addr.get(k)}
    rows = list(csv.DictReader(io.StringIO(K.get(SYSTEMS).decode("utf-8", "replace"))))
    col = lambda r, *names: next((r[k] for k in r if k and k.strip().lower() in names), "")
    rows = [r for r in rows if col(r, "country code").upper() == cc and not col(r, "authentication info url", "authentication type")]
    local = [r for r in rows if any(p and p in col(r, "location").lower() for p in places)]
    cand = (local or rows)[:60]
    print(f"  GBFS: {len(cand)} sistemas candidatos en {cc} ({'ciudad' if local else 'pais'})")
    keep = []
    for r in cand:
        url = col(r, "auto-discovery url")
        try:
            f = _feeds(url)
            pts = []
            if "station_information" in f:
                pts += [(s["lat"], s["lon"]) for s in _j(f["station_information"])["data"]["stations"]]
            for name in ("vehicle_status", "free_bike_status"):
                if name in f:
                    data = _j(f[name])["data"]
                    pts += [(v["lat"], v["lon"]) for v in data.get("vehicles", data.get("bikes", [])) if "lat" in v]
            if any(K.hav((lat, lon), p) <= R for p in pts):
                keep.append(url); print(f"    + {col(r, 'name')}")
        except Exception as e:
            print(f"    - {col(r, 'name')}: {e}")
        time.sleep(0.2)
    json.dump(keep, open(cache, "w"))
    return keep


def run(pack, spec):
    name, lat, lon = K.node()
    R = int(os.environ.get(spec.get("radius_env", ""), "") or spec.get("radius", 1000))
    want = GROUPS[spec["group"]]
    print(f"{pack}: {name} · {lat:.5f}, {lon:.5f} · radio {R} m")
    stations = docked = dockless = 0
    operators, feats = set(), []
    for url in discover(lat, lon, max(R, 2000)):
        try:
            f = _feeds(url)
            vtypes = {}
            if "vehicle_types" in f:
                vtypes = {v["vehicle_type_id"]: v.get("form_factor", "bicycle") for v in _j(f["vehicle_types"])["data"]["vehicle_types"]}
            default = "bicycle" if not vtypes else None
            used = False
            if "station_information" in f and "station_status" in f:
                info = {s["station_id"]: s for s in _j(f["station_information"])["data"]["stations"]}
                for st in _j(f["station_status"])["data"]["stations"]:
                    s = info.get(st["station_id"])
                    if not s or K.hav((lat, lon), (s["lat"], s["lon"])) > R:
                        continue
                    avail = st.get("vehicle_types_available")
                    if avail:
                        n = sum(int(a.get("count", 0)) for a in avail if vtypes.get(a.get("vehicle_type_id")) in want)
                        serves = any(vtypes.get(a.get("vehicle_type_id")) in want for a in avail)
                    else:
                        n = int(st.get("num_vehicles_available", st.get("num_bikes_available", 0)) or 0)
                        serves = (default or "bicycle") in want
                    if serves:
                        stations += 1; docked += n; used = True
                        feats.append(K.feature_point(s["lat"], s["lon"], {"kind": "station", "name": s.get("name", "")}))
            for nm in ("vehicle_status", "free_bike_status"):
                if nm not in f:
                    continue
                data = _j(f[nm])["data"]
                for v in data.get("vehicles", data.get("bikes", [])):
                    if v.get("station_id") or "lat" not in v or v.get("is_disabled") or v.get("is_reserved"):
                        continue
                    ff = vtypes.get(v.get("vehicle_type_id"), default)
                    if ff in want and K.hav((lat, lon), (v["lat"], v["lon"])) <= R:
                        dockless += 1; used = True
                        if dockless <= 300:
                            feats.append(K.feature_point(v["lat"], v["lon"], {"kind": ff}))
                break
            if used:
                operators.add(urllib.parse.urlparse(url).netloc)
        except Exception as e:
            print(f"  {url}: {e}")

    m = {"operators_near": len(operators), "stations_near": stations, "vehicles_docked_now": docked,
         "vehicles_free_floating_now": dockless, "vehicles_available_now": docked + dockless}
    if spec.get("osm"):
        q = "[out:json][timeout:60];" + "".join(
            f'make sep key="{k}";out;({sel.replace("{A}", f"(around:{R},{lat},{lon})")};);out count;' for k, sel in spec["osm"].items())
        try:
            cur = None
            for e in K.overpass(q).get("elements", []):
                if e["type"] == "sep":
                    cur = e["tags"]["key"]
                elif e["type"] == "count" and cur:
                    m[cur] = int(e["tags"].get("total", 0))
        except Exception as e:
            print(f"  OSM: {e}")
    return K.save(pack, {"node": name, "lat": lat, "lon": lon, "radius_m": R,
                         "attribution": "GBFS feeds of each operator; © OpenStreetMap contributors (ODbL)",
                         "metrics": m}, feats)
