# Movilidad · Metro, tren y tranvía

`mobility-rail` · motor `transit` · fuente: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Transporte ferroviario a 1,5 km: estaciones, líneas y salidas en día hábil según GTFS, y estaciones y accesos según OpenStreetMap.

**Indicadores**

- estaciones a 1,5 km (estaciones) — `stops_near`
- estación más cercana (m) — `nearest_stop_m`
- líneas (líneas) — `routes_near`
- salidas en la hora punta (por hora) — `peak_hour_departures`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/rail-metro
```

**Ajustes** (en `~/planetai/.env`): `RAIL_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
