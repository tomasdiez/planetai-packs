# Mobility · Shared bikes

`mobility-bike-share` · engine `gbfs` · source: GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors

Docked and dockless shared bikes and e-bikes within 1 km, from the open GBFS feeds of each operator (found in the MobilityData catalogue).

**Readouts**

- bikes available now (bikes) — `vehicles_available_now`
- stations within 1 km (stations) — `stations_near`
- dockless bikes now (bikes) — `vehicles_free_floating_now`
- operators (operators) — `operators_near`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bike-share
```

**Settings** (in `~/planetai/.env`): `BIKESHARE_RADIUS_M`, `GBFS_URLS`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
