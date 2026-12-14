# Movilidad · Transporte público (todos los modos)

`mobility-transit` · motor `transit` · fuente: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Paradas, recorridos y salidas en día hábil de todos los modos a 800 m, según el GTFS de la ciudad (Mobility Database, o DTPM en Santiago) y OpenStreetMap.

**Indicadores**

- paradas a 800 m (paradas) — `stops_near`
- parada más cercana (m) — `nearest_stop_m`
- recorridos que paran aquí (recorridos) — `routes_near`
- salidas en día hábil (por día) — `weekday_departures_near`
- salidas en la hora punta (por hora) — `peak_hour_departures`
- paradas accesibles (GTFS) (%) — `stops_step_free_pct`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/public-transport
```

**Ajustes** (en `~/planetai/.env`): `TRANSIT_RADIUS_M`, `GTFS_URL`, `GTFS_PAGE`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
