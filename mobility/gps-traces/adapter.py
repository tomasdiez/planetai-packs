"""osm-traces: entrega al nodo el resumen del ultimo mapa de calor (no descarga nada; eso lo hace heatmap.py)."""
import datetime as dt, json, os


def fetch(hc=None, force=False):
    name = os.environ.get("NODE_NAME", "node")
    p = os.path.join(os.environ.get("PACK_OUT", "/app/out"), "osm-traces", name, "summary.json")
    if not os.path.exists(p):
        return [], []
    s = json.load(open(p))
    sid = f"osm-traces-{name}"
    sensors = [{"sensor_id": sid, "source": "osm-traces", "name": "routes_cyclist&running",
                "lat": s["lat"], "lon": s["lon"], "indoor": False, "local": True, "kind": "model",
                "scale": "community", "cadence": "P1D",
                "meta": {"attribution": s["attribution"], "licence": "ODbL-1.0"}}]
    ts = dt.datetime.strptime(s["computed_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    dens = s["points"] / s["area_km2"] if s.get("area_km2") else 0
    readings = [(ts, sid, "gps_points", float(s["points"])),
                (ts, sid, "gps_traces", float(s["traces"])),
                (ts, sid, "gps_points_per_km2", round(dens, 1))]
    return sensors, readings
