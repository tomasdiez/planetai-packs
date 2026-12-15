# Mobility · Cycling

`mobility-cycling` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Bike infrastructure mapped in OpenStreetMap within 3 km of this node.

**Readouts**

- bike lanes and tracks (km) — `cycleway_km`
- segregated tracks (km) — `cycle_track_km`
- bike lanes per km² (km/km²) — `cycleway_km_per_km2`
- bike parking spaces (spaces) — `bike_parking_capacity`
- repair stations (points) — `repair_stations`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/cycling
```

**Settings** (in `~/planetai/.env`): `CYCLING_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
