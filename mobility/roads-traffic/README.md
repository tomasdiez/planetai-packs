# Mobility · Roads and traffic

`mobility-roads` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

The road network and traffic signals mapped in OpenStreetMap within 2 km. There is no open global data on live congestion.

**Readouts**

- road density (km/km²) — `road_km_per_km2`
- main roads and highways (km) — `major_road_km`
- share of main roads (%) — `major_road_share_pct`
- traffic signals (signals) — `traffic_signals`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/roads-traffic
```

**Settings** (in `~/planetai/.env`): `ROADS_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
