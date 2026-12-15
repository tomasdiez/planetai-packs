# Mobility · EV charging

`mobility-ev` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Public charging points and fuel stations mapped in OpenStreetMap within 3 km.

**Readouts**

- EV charging sites (sites) — `charging_sites`
- charging points (mapped) (points) — `charging_points`
- fuel stations (fuel stations) — `fuel_stations`
- charging sites per fuel station (per fuel station) — `charging_per_fuel_station`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/ev-charging
```

**Settings** (in `~/planetai/.env`): `EV_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
