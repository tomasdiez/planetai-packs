# Movilidad · Buses

`mobility-bus` · motor `transit` · fuente: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Paradas, recorridos y salidas en día hábil de buses y trolebuses a 800 m, según GTFS y OpenStreetMap.

**Indicadores**

- paraderos con servicio (paradas) — `stops_near`
- recorridos de bus (recorridos) — `routes_near`
- salidas en día hábil (por día) — `weekday_departures_near`
- paradas con bus cada 20 min o menos (paradas) — `frequent_stops_near`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bus
```

**Ajustes** (en `~/planetai/.env`): `BUS_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
