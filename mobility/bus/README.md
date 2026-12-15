# Mobility · Buses

`mobility-bus` · engine `transit` · source: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Bus and trolleybus stops, routes and weekday departures within 800 m, from GTFS and OpenStreetMap.

**Readouts**

- bus stops with service (stops) — `stops_near`
- bus routes (routes) — `routes_near`
- weekday departures (per day) — `weekday_departures_near`
- stops served every 20 min or better (stops) — `frequent_stops_near`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bus
```

**Settings** (in `~/planetai/.env`): `BUS_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
