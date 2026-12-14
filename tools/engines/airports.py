"""Airports engine: airports around the node from OurAirports (public domain), refreshed monthly."""
import csv, io, os, time
import _ppk as K

URL = "https://davidmegginson.github.io/ourairports-data/airports.csv"


def run(pack, spec):
    name, lat, lon = K.node()
    R = int(os.environ.get(spec.get("radius_env", ""), "") or spec.get("radius", 100000))
    print(f"{pack}: {name} · {lat:.5f}, {lon:.5f} · radio {R // 1000} km")
    cache = os.path.join(K.outdir("_ourairports"), "airports.csv")
    if not os.path.exists(cache) or time.time() - os.path.getmtime(cache) > 30 * 86400:
        open(cache, "wb").write(K.get(URL, timeout=300))
    rows, feats = [], []
    for a in csv.DictReader(io.open(cache, encoding="utf-8")):
        if a.get("type") not in ("large_airport", "medium_airport", "small_airport", "heliport", "seaplane_base"):
            continue
        try:
            d = K.hav((lat, lon), (float(a["latitude_deg"]), float(a["longitude_deg"])))
        except ValueError:
            continue
        if d <= R:
            rows.append((d, a))
    rows.sort(key=lambda x: x[0])
    sched = [x for x in rows if x[1].get("scheduled_service") == "yes"]
    big = [x for x in rows if x[1]["type"] == "large_airport"]
    for d, a in rows[:200]:
        feats.append(K.feature_point(float(a["latitude_deg"]), float(a["longitude_deg"]),
                                     {"kind": a["type"], "name": a.get("name", ""), "iata": a.get("iata_code", "")}))
    m = {"airports_with_scheduled_flights": len(sched),
         "nearest_scheduled_airport_km": round(sched[0][0] / 1000, 1) if sched else None,
         "nearest_scheduled_airport": None,
         "large_airports": len(big), "all_airfields_and_heliports": len(rows),
         "heliports": sum(1 for x in rows if x[1]["type"] == "heliport")}
    near = (sched[0][1].get("iata_code") or sched[0][1].get("ident")) if sched else None
    m.pop("nearest_scheduled_airport")
    return K.save(pack, {"node": name, "lat": lat, "lon": lon, "radius_m": R, "nearest_scheduled_airport": near,
                         "attribution": "OurAirports (public domain)", "metrics": m}, feats)
