"""Air engine: air pollutants linked to traffic at the node, from Open-Meteo (CAMS), no key."""
import json, os
import _ppk as K


def run(pack, spec):
    name, lat, lon = K.node()
    print(f"{pack}: {name} · {lat:.5f}, {lon:.5f}")
    url = ("https://air-quality-api.open-meteo.com/v1/air-quality?latitude=%s&longitude=%s"
           "&hourly=nitrogen_dioxide,pm2_5,pm10,carbon_monoxide&past_days=7&forecast_days=0&timezone=UTC" % (lat, lon))
    h = json.loads(K.get(url, timeout=60))["hourly"]
    mean = lambda k: round(sum(v for v in h[k] if v is not None) / max(1, sum(v is not None for v in h[k])), 1)
    last = lambda k: next((v for v in reversed(h[k]) if v is not None), None)
    m = {"no2_now_ugm3": last("nitrogen_dioxide"), "no2_7d_mean_ugm3": mean("nitrogen_dioxide"),
         "pm25_7d_mean_ugm3": mean("pm2_5"), "pm10_7d_mean_ugm3": mean("pm10"), "co_7d_mean_ugm3": mean("carbon_monoxide"),
         "no2_over_who_daily_hours": sum(1 for v in h["nitrogen_dioxide"] if v is not None and v > 25)}
    return K.save(pack, {"node": name, "lat": lat, "lon": lon,
                         "attribution": "Open-Meteo Air Quality, CAMS (CC BY 4.0, non-commercial use)", "metrics": m}, [])
