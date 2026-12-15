# Mobility · Running and trails

`mobility-running` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Trails, parks, running tracks and outdoor gyms mapped in OpenStreetMap within 3 km of this node.

**Readouts**

- trails (km) — `trail_km`
- parks (ha) — `park_ha`
- share of the area in parks (%) — `park_share_pct`
- running tracks (tracks) — `running_tracks`
- outdoor fitness stations (stations) — `fitness_stations`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/running
```

**Settings** (in `~/planetai/.env`): `RUNNING_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
