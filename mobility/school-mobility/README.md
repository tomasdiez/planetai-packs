# Mobility · School journeys

`mobility-schools` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Schools within 2 km and, within 300 m of them, crossings, streets at 30 km/h or less and bike parking, from OpenStreetMap.

**Readouts**

- schools and kindergartens (schools) — `schools`
- crossings within 300 m, per school (per school) — `crossings_per_school`
- 30 km/h streets around schools (km) — `slow_streets_near_schools_km`
- bike parking at schools (points) — `bike_parking_at_schools`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/school-mobility
```

**Settings** (in `~/planetai/.env`): `SCHOOLS_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
