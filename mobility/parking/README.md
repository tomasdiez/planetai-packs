# Mobility · Parking

`mobility-parking` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Car parks, their capacity and kerbside parking mapped in OpenStreetMap within 2 km.

**Readouts**

- car parks (sites) — `car_parks`
- mapped capacity (spaces) — `parking_capacity`
- surface parking area (ha) — `surface_parking_ha`
- kerbside parking (km) — `street_parking_km`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/parking
```

**Settings** (in `~/planetai/.env`): `PARKING_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
