"""OSM engine: one Overpass request per pack, measures declared in spec.json."""
import json, math, os, re
import _ppk as K


def run(pack, spec):
    name, lat, lon = K.node()
    R = int(os.environ.get(spec.get("radius_env", ""), "") or spec.get("radius", 2000))
    print(f"{pack}: {name} · {lat:.5f}, {lon:.5f} · radio {R} m")
    parts = [f"[out:json][timeout:{spec.get('timeout', 150)}];"]
    for it in spec["items"]:
        out = "out geom tags;" if it["measure"] in ("length_km", "area_ha") else (
              "out count;" if it["measure"] == "count" and not it.get("draw") else "out center tags;")
        sels = it["select"] if isinstance(it["select"], list) else [it["select"]]
        sel = ";".join(re.sub(r"^(\w+)", lambda m: f"{m.group(1)}(around:{R},{lat},{lon})", x.strip()) for x in sels)
        if it.get("pre"):
            parts.append(re.sub(r"^(\w+)", lambda m: f"{m.group(1)}(around:{R + 300},{lat},{lon})", it["pre"].strip()) + ";")
        parts.append(f'make sep key="{it["key"]}";out;')
        parts.append(f"({sel};);{out}")
    els = K.overpass("\n".join(parts)).get("elements", [])

    groups, cur = {}, None
    for e in els:
        if e.get("type") == "sep":
            cur = e["tags"]["key"]; groups[cur] = []
        elif cur:
            groups[cur].append(e)

    m, feats = {}, []
    for it in spec["items"]:
        g, k, meas = groups.get(it["key"], []), it["key"], it["measure"]
        if meas == "count":
            if g and g[0].get("type") == "count":
                m[k] = int(g[0]["tags"].get("total", 0))
            else:
                m[k] = len(g)
        elif meas == "length_km":
            m[k] = round(sum(K.line_m(e.get("geometry")) for e in g if e["type"] == "way") / 1000, 2)
        elif meas == "area_ha":
            m[k] = round(sum(K.area_m2(e.get("geometry")) for e in g if e["type"] == "way") / 1e4, 1)
        elif meas.startswith("sum:"):
            tag = meas[4:]
            m[k] = sum(int(e.get("tags", {}).get(tag, "0")) for e in g if e.get("tags", {}).get(tag, "").isdigit())
        if it.get("draw"):
            for e in g[: it.get("draw_max", 300)]:
                if e.get("type") == "count":
                    continue
                t = e.get("tags", {})
                props = {"kind": it.get("label", k), "name": t.get("name", "")}
                if meas == "length_km" and e.get("geometry"):
                    props["length_m"] = round(K.line_m(e["geometry"]))
                    feats.append(K.feature_line(e, props))
                else:
                    c = K.centre(e)
                    if c[0] is not None:
                        feats.append(K.feature_point(c[0], c[1], props))

    area = math.pi * (R / 1000) ** 2
    env = dict(m, area_km2=area, radius_km=R / 1000)
    for d in spec.get("derived", []):
        try:
            v = eval(d["expr"], {"__builtins__": {}, "min": min, "max": max}, env)
            m[d["key"]] = round(v, d.get("dp", 2)) if v is not None else None
        except ZeroDivisionError:
            m[d["key"]] = None
        env[d["key"]] = m[d["key"]]
    for k in spec.get("hidden", []):
        m.pop(k, None)
    return K.save(pack, {"node": name, "lat": lat, "lon": lon, "radius_m": R,
                         "attribution": "© OpenStreetMap contributors (ODbL)", "metrics": m}, feats)
