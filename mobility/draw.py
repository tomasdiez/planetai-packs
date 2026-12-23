"""Draw what the pack found in Place, Your maps: one map per mode.

    planetai run mobility draw                    every mode with something to draw
    planetai run mobility draw cycling rail       these modes
    planetai run mobility draw --remove           take the maps of this pack away

Drawing a mode again replaces its map. Only maps this script made are ever removed.
"""
import json, math, os, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mobility_base as B  # noqa: E402

NODE, ACTOR, MOST = os.getenv("MOBILITY_NODE_URL", "http://localhost:8080"), "mobility-pack", 400


def call(method, path, body=None):
    req = urllib.request.Request(NODE + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"authorization": f"Bearer {os.environ['ADMIN_TOKEN']}", "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or b"{}")


def ribbon(line, width=5.0, most=60):
    """A line as a thin polygon. The node writes a length beside every leg of a line, and a street has hundreds."""
    if len(line) > most:
        line = line[::math.ceil(len(line) / most)] + [line[-1]]
    ky = 111320.0
    kx = ky * math.cos(math.radians(line[0][1]))
    left, right = [], []
    for i, (x, y) in enumerate(line):
        a, b = line[max(0, i - 1)], line[min(len(line) - 1, i + 1)]
        dx, dy = (b[0] - a[0]) * kx, (b[1] - a[1]) * ky
        n = math.hypot(dx, dy) or 1.0
        ox, oy = -dy / n * width / 2 / kx, dx / n * width / 2 / ky
        left.append([round(x + ox, 6), round(y + oy, 6)])
        right.append([round(x - ox, 6), round(y - oy, 6)])
    return {"type": "Polygon", "coordinates": [[*left, *right[::-1], left[0]]]}


def marks(features, colours):
    """The pack's features as the node's marks: one colour for each kind."""
    kinds = sorted({f["properties"].get("kind", "") for f in features})
    for f in sorted(features, key=lambda f: -len(f["geometry"]["coordinates"]))[:MOST]:      # the longest lines first
        g, p = f["geometry"], f["properties"]
        what = {"Point": "marker"}.get(g["type"], "area")
        if g["type"] == "LineString":
            if len(g["coordinates"]) < 2:
                continue
            g = ribbon(g["coordinates"])
        note = " · ".join(str(x) for x in (p.get("kind", "").replace("_", " "), p.get("name")) if x)[:480]
        yield {"type": "Feature", "geometry": g,
               "properties": {"kind": what, "note": note, "colour": colours[kinds.index(p.get("kind", "")) % len(colours)]}}


def remove(known):
    """Delete the map with the id this script wrote down, if it is still there under the same name."""
    there = {m["id"]: m["name"] for m in call("GET", "/place/maps")["maps"]}
    if there.get(known["id"]) == known["name"]:
        call("DELETE", f"/place/maps/{known['id']}?" + urllib.parse.urlencode({"confirm": known["name"], "actor": ACTOR}))


def main(args):
    book, modes = B.out("drawn.json"), B.modes()
    drawn = B.load(book, {})
    if args == ["--remove"]:
        for name in list(drawn):
            remove(drawn[name])
            del drawn[name]
            B.save(book, drawn)
        return print("the maps of this pack are gone")
    wrong = [a for a in args if a not in modes]
    if wrong:
        sys.exit(f"no such mode: {', '.join(wrong)}. The modes are: {', '.join(modes)}")
    palette = call("GET", "/place/maps")["palette"]
    colours = sorted(int(k) for k in palette)
    for name in args or modes:
        at = [*B.place(), B.radius(name, modes[name])]
        held = B.load(B.out("state", f"{name}.json"), {})
        features = [f for p in held.values() if p.get("at") == at for f in p.get("features", [])]
        if not features or not at[2]:
            print(f"{name:<17}nothing to draw")
            continue
        old, title = drawn.get(name), f"Mobility · {modes[name]['title']['en']}"
        new = call("POST", "/place/maps", {"name": title, "actor": ACTOR})["map"]
        drawn[name] = {"id": new["id"], "name": title}
        B.save(book, drawn)
        n = failed = 0
        for mark in marks(features, colours):
            try:
                call("POST", f"/place/maps/{new['id']}/marks", {**mark, "actor": ACTOR})
                n += 1
            except urllib.error.HTTPError:
                failed += 1
        if old:
            remove(old)
        print(f"{name:<17}{n} marks" + (f", {failed} refused by the node" if failed else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
