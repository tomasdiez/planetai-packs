# Mobility · Universal access

`mobility-access` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Wheelchair access, lowered kerbs, tactile paving and lifts mapped in OpenStreetMap within 1.5 km.

**Readouts**

- places accessible in a wheelchair (of those mapped) (%) — `places_wheelchair_ok_pct`
- lowered kerbs (kerbs) — `lowered_kerbs`
- tactile paving (points) — `tactile_paving`
- bus stops marked accessible (%) — `bus_stops_wheelchair_pct`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/universal-access
```

**Settings** (in `~/planetai/.env`): `ACCESS_OSM_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
