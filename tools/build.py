"""Builds every pack folder from tools/catalog.py. Run from the repo root: python3 tools/build.py"""
import json, os, shutil, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "tools"))
from catalog import MOBILITY

NEEDS = {
    "osm": ["overpass.private.coffee", "overpass-api.de", "ovp.dresel.systems"],
    "gbfs": ["github.com/MobilityData/gbfs (systems.csv)", "nominatim.openstreetmap.org", "each operator's GBFS host", "overpass.private.coffee"],
    "transit": ["files.mobilitydatabase.org", "www.dtpm.cl (Santiago)", "the city's GTFS host", "overpass.private.coffee"],
    "airports": ["davidmegginson.github.io (OurAirports)"],
    "air": ["air-quality-api.open-meteo.com"],
}
LICENCE = {"osm": "ODbL-1.0", "gbfs": "per GBFS feed; OSM ODbL-1.0", "transit": "per GTFS feed; OSM ODbL-1.0",
           "airports": "Public domain (OurAirports)", "air": "CC BY 4.0 (Open-Meteo / CAMS)"}
ATTRIB = {"osm": "© OpenStreetMap contributors (ODbL)", "gbfs": "GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors",
          "transit": "GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors",
          "airports": "OurAirports (public domain)", "air": "Open-Meteo Air Quality, CAMS (CC BY 4.0)"}


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def lab(en, es):
    return "{ en: %s, id: %s, es: %s }" % (q(en), q(en), q(es))


def yaml_for(p, order):
    env = []
    if p.get("radius_env"):
        env += [f"# {p['name']}: radio en metros alrededor del nodo", f"{p['radius_env']}={p['radius']}"]
    env += p.get("extra_env", [])
    out = [f"id: {p['id']}", f"name: {q(p['name'])}", f"description: {q(p['note'][1])}", "version: 0.2.0",
           "author: planetai-packs (Tomas, Fab City)", f"attribution: {q(ATTRIB[p['engine']])}",
           "kind: code", "domain: place", 'requires: { node: ">=0.76.0" }',
           "needs: [" + ", ".join(q(n) for n in NEEDS[p["engine"]]) + "]"]
    out += ["env:"] + [f"  - {q(e)}" for e in env] if env else ["env: []"]
    out += ["", "sections:", f"  - id: {p['id']}", "    stage: observe", f"    title: {lab(*p['title'])}",
            f"    order: {order}", "    wall: true", f"    note: {lab(*p['note'])}", "    readouts:"]
    for key, unit, dp, en, es in p["readouts"]:
        out.append(f"      - {{ metric: {key}, sensor_id: {p['sensor']}, unit: {q(unit)}, dp: {dp}, label: {lab(en, es)} }}")
    return "\n".join(out) + "\n"


ADAPTER = '''"""{name}: hands the node the last summary written by fetch.py. No network here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ppk as K


def fetch(hc=None, force=False):
    return K.adapter_rows({id!r}, {sensor!r}, {name!r}, {licence!r})
'''

FETCH = '''"""{name}: downloads open data and writes summary.json + layer.geojson.
Run: planetai run {id} fetch"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _engine

_engine.run({id!r}, json.load(open(os.path.join(HERE, "spec.json"))))
'''

README = """# {name}

`{id}` · motor `{engine}` · fuente: {attrib}

{note_es}

**Indicadores**

{rows}

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/{slug}
```

**Ajustes** (en `~/planetai/.env`): {env}

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
"""


def build():
    mob = os.path.join(HERE, "mobility")
    # remove generated packs from older versions (keeps gps-traces, which is hand-written)
    for old in ("private-transport",):
        shutil.rmtree(os.path.join(mob, old), ignore_errors=True)
    for i, p in enumerate(MOBILITY):
        d = os.path.join(mob, p["slug"])
        if os.path.isdir(d):
            shutil.rmtree(d)
        os.makedirs(d, exist_ok=True)
        lic = LICENCE[p["engine"]]
        spec = dict(p["spec"], engine=p["engine"], radius=p["radius"], radius_env=p.get("radius_env", ""))
        open(os.path.join(d, "pack.yaml"), "w").write(yaml_for(p, 60 + i))
        open(os.path.join(d, "spec.json"), "w").write(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")
        open(os.path.join(d, "adapter.py"), "w").write(ADAPTER.format(name=p["name"], id=p["id"], sensor=p["sensor"], licence=lic))
        open(os.path.join(d, "fetch.py"), "w").write(FETCH.format(name=p["name"], id=p["id"]))
        # _ppk.py and _engine.py are not kept in the repo: install.sh copies them from tools/ (see helpers())
        rows = "\n".join(f"- {es} ({unit}) — `{key}`" for key, unit, dp, en, es in p["readouts"])
        env = ", ".join(f"`{p['radius_env']}`" for _ in [0] if p.get("radius_env")) or "ninguno"
        extra = [e.split("=")[0] for e in p.get("extra_env", []) if not e.startswith("#")]
        if extra:
            env += ", " + ", ".join(f"`{e}`" for e in extra)
        open(os.path.join(d, "README.md"), "w").write(README.format(
            name=p["name"], id=p["id"], engine=p["engine"], attrib=ATTRIB[p["engine"]], note_es=p["note"][1],
            rows=rows, slug=p["slug"], env=env))
        print(f"built mobility/{p['slug']:18s} {p['id']:26s} {p['engine']}")


def helpers(folder, repo=HERE):
    """copy the shared helper and the pack's engine into a pack folder (the node does not share modules)"""
    eng = json.load(open(os.path.join(folder, "spec.json")))["engine"]
    shutil.copy(os.path.join(repo, "tools", "ppk_common.py"), os.path.join(folder, "_ppk.py"))
    shutil.copy(os.path.join(repo, "tools", "engines", eng + ".py"), os.path.join(folder, "_engine.py"))


if __name__ == "__main__":
    if sys.argv[1:2] == ["helpers"]:
        for f in sys.argv[2:]:
            helpers(f)
    else:
        build()
