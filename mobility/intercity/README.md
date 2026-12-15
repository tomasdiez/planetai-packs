# Mobility · Intercity coaches and regional rail

`mobility-intercity` · engine `transit` · source: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Coach terminals, coach routes and regional rail within 10 km, from OpenStreetMap and the GTFS where it includes them.

**Readouts**

- bus terminals (terminals) — `osm_bus_terminals`
- coach routes (routes) — `osm_coach_routes`
- regional and long-distance train routes (routes) — `osm_train_routes`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/intercity
```

**Settings** (in `~/planetai/.env`): `INTERCITY_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
