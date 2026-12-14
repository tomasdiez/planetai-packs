"""Transit engine: GTFS timetable (+ OSM) near the node, filtered by mode; SDG 11.2.1-style coverage."""
import csv, datetime as dt, io, json, math, os, re, time, zipfile
import _ppk as K

CATALOG = "https://files.mobilitydatabase.org/feeds_v2.csv"
SANTIAGO = (-33.75, -70.95, -33.20, -70.40)
DTPM_PAGE = "https://www.dtpm.cl/index.php/gtfs-vigente"
HIGH = {0, 1, 2, 4, 5, 7, 12}          # SDG 11.2.1 high-capacity: tram, metro, rail, ferry, cable, funicular, monorail


def _zip_from_page(page):
    html = K.get(page).decode("utf-8", "replace")
    links = re.findall(r'href="([^"]+\.zip)"', html, re.I)
    if not links:
        raise RuntimeError(f"no .zip link on {page}")
    u = links[0]
    return u if u.startswith("http") else re.match(r"https?://[^/]+", page).group(0) + "/" + u.lstrip("/")


def _catalog(lat, lon):
    rows = list(csv.DictReader(io.StringIO(K.get(CATALOG, timeout=180).decode("utf-8", "replace"))))
    col = lambda r, key: next((v for k, v in r.items() if k and k.endswith(key)), "")
    best = None
    for r in rows:
        if col(r, "data_type") != "gtfs" or col(r, "status") == "deprecated" or col(r, "redirect.id"):
            continue
        if col(r, "authentication_type") not in ("", "0"):
            continue
        try:
            s, n = float(col(r, "minimum_latitude")), float(col(r, "maximum_latitude"))
            w, e = float(col(r, "minimum_longitude")), float(col(r, "maximum_longitude"))
        except ValueError:
            continue
        if s <= lat <= n and w <= lon <= e:
            url = col(r, "urls.latest") or col(r, "urls.direct_download")
            if url and (best is None or (n - s) * (e - w) < best[0]):
                best = ((n - s) * (e - w), url, col(r, "provider"))
    if not best:
        raise RuntimeError("no GTFS feed in the Mobility Database covers this point")
    return best[1], best[2]


def gtfs(lat, lon):
    """The node's GTFS zip, shared by every transit pack and kept a week."""
    d = K.outdir("_gtfs")
    src, provider = os.environ.get("GTFS_URL", "").strip(), ""
    page = os.environ.get("GTFS_PAGE", "").strip()
    if not src and not page and SANTIAGO[0] <= lat <= SANTIAGO[2] and SANTIAGO[1] <= lon <= SANTIAGO[3]:
        page, provider = DTPM_PAGE, "DTPM (Red, Metro, EFE)"
    zp, sp = os.path.join(d, "gtfs.zip"), os.path.join(d, "gtfs.json")
    meta = json.load(open(sp)) if os.path.exists(sp) else {}
    fresh = os.path.exists(zp) and time.time() - os.path.getmtime(zp) < 7 * 86400
    if fresh and (not src or meta.get("src") == src):
        return zipfile.ZipFile(zp), meta.get("src"), meta.get("provider")
    if not src and page:
        src = _zip_from_page(page)
    if not src:
        src, provider = _catalog(lat, lon)
    print(f"  GTFS: {provider} {src}")
    open(zp, "wb").write(K.get(src, timeout=900))
    json.dump({"src": src, "provider": provider}, open(sp, "w"))
    return zipfile.ZipFile(zp), src, provider


def _table(z, fn):
    n = next((x for x in z.namelist() if x.split("/")[-1] == fn), None)
    return csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig")) if n else iter(())


def run(pack, spec):
    name, lat, lon = K.node()
    R = int(os.environ.get(spec.get("radius_env", ""), "") or spec.get("radius", 800))
    types = set(spec["route_types"]) if spec.get("route_types") else None
    cover = spec.get("coverage")
    reach = R + (1000 if cover else 0)
    print(f"{pack}: {name} · {lat:.5f}, {lon:.5f} · radio {R} m")
    m, feats, src, provider = {}, [], None, ""
    try:
        z, src, provider = gtfs(lat, lon)
        stops, nearest = {}, None
        for s in _table(z, "stops.txt"):
            try:
                p = (float(s["stop_lat"]), float(s["stop_lon"]))
            except (ValueError, KeyError):
                continue
            dist = K.hav((lat, lon), p)
            if dist <= reach and s.get("location_type", "0") in ("", "0"):
                stops[s["stop_id"]] = {"p": p, "d": dist, "name": s.get("stop_name", ""), "wc": s.get("wheelchair_boarding", ""),
                                       "dep": 0, "hours": {}, "types": set(), "routes": set()}
        day = dt.date.today() + dt.timedelta(days=(2 - dt.date.today().weekday()) % 7)
        ymd = day.strftime("%Y%m%d")
        active = {c["service_id"] for c in _table(z, "calendar.txt")
                  if c.get("wednesday") == "1" and c.get("start_date", "0") <= ymd <= c.get("end_date", "99999999")}
        for c in _table(z, "calendar_dates.txt"):
            if c.get("date") == ymd:
                (active.add if c.get("exception_type") == "1" else active.discard)(c["service_id"])
        rtype = {r["route_id"]: int(r.get("route_type") or 3) for r in _table(z, "routes.txt")}
        def norm(t):          # extended route types (100-1700) back to the basic ones; coach (200s) kept as 200
            if t < 100: return t
            return {1: 2, 2: 200, 4: 1, 7: 3, 8: 11, 9: 0, 10: 4, 12: 4, 13: 6, 14: 7}.get(t // 100, 3)
        trips = {t["trip_id"]: t["route_id"] for t in _table(z, "trips.txt") if t.get("service_id") in active}
        for st in _table(z, "stop_times.txt"):
            s = stops.get(st.get("stop_id"))
            r = trips.get(st.get("trip_id"))
            if not s or not r:
                continue
            ty = norm(rtype.get(r, 3))
            if types and ty not in types:
                continue
            s["dep"] += 1; s["types"].add(ty); s["routes"].add(r)
            h = (st.get("departure_time") or "00")[:2]
            s["hours"][h] = s["hours"].get(h, 0) + 1
        served = {k: v for k, v in stops.items() if v["dep"]}
        near = {k: v for k, v in served.items() if v["d"] <= R}
        hours = {}
        for v in near.values():
            for h, n in v["hours"].items():
                hours[h] = hours.get(h, 0) + n
        frequent = [v for v in near.values() if max(v["hours"].values()) >= 3]
        m.update({"stops_near": len(near),
                  "nearest_stop_m": round(min((v["d"] for v in served.values()), default=0)) if served else None,
                  "routes_near": len(set().union(*[v["routes"] for v in near.values()])) if near else 0,
                  "weekday_departures_near": sum(v["dep"] for v in near.values()),
                  "peak_hour_departures": max(hours.values()) if hours else 0,
                  "frequent_stops_near": len(frequent)})
        if spec.get("wheelchair"):
            known = [v for v in near.values() if v["wc"] in ("1", "2")]
            m["stops_step_free_pct"] = round(100 * sum(v["wc"] == "1" for v in known) / len(known), 1) if known else None
        if cover:
            step, pts = 100, []
            for i in range(-R // step, R // step + 1):
                for j in range(-R // step, R // step + 1):
                    if (i * step) ** 2 + (j * step) ** 2 <= R * R:
                        pts.append((lat + i * step / 111320, lon + j * step / (111320 * math.cos(math.radians(lat)))))
            ok = lambda q, cond: any(cond(v) and K.hav(q, v["p"]) <= (1000 if v["types"] & HIGH else 500) for v in served.values())
            m["area_near_transit_pct"] = round(100 * sum(ok(q, lambda v: True) for q in pts) / len(pts), 1)
            m["area_near_frequent_transit_pct"] = round(100 * sum(
                any(max(v["hours"].values()) >= 3 and K.hav(q, v["p"]) <= 500 for v in served.values()) for q in pts) / len(pts), 1)
            m["area_near_rapid_transit_pct"] = round(100 * sum(
                any(v["types"] & HIGH and K.hav(q, v["p"]) <= 1000 for v in served.values()) for q in pts) / len(pts), 1)
        for v in list(near.values())[:300]:
            feats.append(K.feature_point(v["p"][0], v["p"][1], {"kind": "stop", "name": v["name"]}))
    except Exception as e:
        print(f"  GTFS: {e}")

    if spec.get("osm"):
        q = "[out:json][timeout:90];" + "".join(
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
    return K.save(pack, {"node": name, "lat": lat, "lon": lon, "radius_m": R, "gtfs": src, "gtfs_provider": provider,
                         "attribution": f"GTFS: {provider or src}; © OpenStreetMap contributors (ODbL)", "metrics": m}, feats)
