# Movilidad · Transporte fluvial y marítimo

`mobility-ferry` · motor `transit` · fuente: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Muelles, rutas y salidas de ferris a 5 km, según GTFS y OpenStreetMap.

**Indicadores**

- terminales de ferry (muelles) — `osm_ferry_terminals`
- rutas de ferry (rutas) — `osm_ferry_routes`
- salidas en día hábil (GTFS) (por día) — `weekday_departures_near`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/ferry
```

**Ajustes** (en `~/planetai/.env`): `FERRY_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
