# Mobility · Taxis

`mobility-taxi` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Taxi stands mapped in OpenStreetMap within 2 km. There is no open global data on taxi or ride-hailing trips.

**Readouts**

- taxi stands (stands) — `taxi_stands`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/taxi
```

**Settings** (in `~/planetai/.env`): `TAXI_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
