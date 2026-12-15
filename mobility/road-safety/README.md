# Mobility · Road safety

`mobility-road-safety` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Streets at 30 km/h or less, traffic calming, crossings and speed cameras mapped in OpenStreetMap within 2 km. Open crash data exists only per city or country.

**Readouts**

- streets at 30 km/h or less (of those mapped) (%) — `slow_street_pct`
- traffic calming features (features) — `traffic_calming`
- speed cameras (cameras) — `speed_cameras`
- roads with a mapped speed limit (%) — `maxspeed_mapped_pct`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/road-safety
```

**Settings** (in `~/planetai/.env`): `SAFETY_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
