# Mobility · Metro, rail and tram

`mobility-rail` · engine `transit` · source: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

High-capacity rail within 1.5 km: stations, lines and weekday departures from GTFS, and stations and entrances from OpenStreetMap.

**Readouts**

- stations within 1.5 km (stations) — `stops_near`
- nearest station (m) — `nearest_stop_m`
- lines (lines) — `routes_near`
- departures in the busiest hour (per hour) — `peak_hour_departures`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/rail-metro
```

**Settings** (in `~/planetai/.env`): `RAIL_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
