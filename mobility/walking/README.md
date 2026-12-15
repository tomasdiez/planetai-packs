# Mobility · Walking and pedestrian space

`mobility-walking` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

The pedestrian network mapped in OpenStreetMap within 1.5 km of this node.

**Readouts**

- crossings per km² (per km²) — `crossings_per_km2`
- pedestrian network per km² (km/km²) — `walk_network_km_per_km2`
- pedestrian and shared streets (km) — `pedestrian_street_km`
- crossings with signals (crossings) — `signal_crossings`
- benches (benches) — `benches`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/walking
```

**Settings** (in `~/planetai/.env`): `WALKING_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
