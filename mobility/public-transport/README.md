# Mobility · Public transport (all modes)

`mobility-transit` · engine `transit` · source: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Stops, routes and weekday departures of every mode within 800 m, from the city's GTFS timetable (Mobility Database, or DTPM in Santiago) and OpenStreetMap.

**Readouts**

- stops within 800 m (stops) — `stops_near`
- nearest stop (m) — `nearest_stop_m`
- routes that stop here (routes) — `routes_near`
- weekday departures (per day) — `weekday_departures_near`
- departures in the busiest hour (per hour) — `peak_hour_departures`
- step-free stops (GTFS) (%) — `stops_step_free_pct`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/public-transport
```

**Settings** (in `~/planetai/.env`): `TRANSIT_RADIUS_M`, `GTFS_URL`, `GTFS_PAGE`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
