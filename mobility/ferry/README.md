# Mobility · Ferries and water transport

`mobility-ferry` · engine `transit` · source: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Ferry piers, routes and departures within 5 km, from GTFS and OpenStreetMap.

**Readouts**

- ferry terminals (terminals) — `osm_ferry_terminals`
- ferry routes (routes) — `osm_ferry_routes`
- weekday departures (GTFS) (per day) — `weekday_departures_near`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/ferry
```

**Settings** (in `~/planetai/.env`): `FERRY_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
