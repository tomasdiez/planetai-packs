# Movilidad · Buses interurbanos y trenes regionales

`mobility-intercity` · motor `transit` · fuente: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Terminales y rutas de buses interurbanos y trenes regionales a 10 km, según OpenStreetMap y el GTFS cuando los incluye.

**Indicadores**

- terminales de buses (terminales) — `osm_bus_terminals`
- rutas de buses interurbanos (rutas) — `osm_coach_routes`
- rutas de trenes regionales y de larga distancia (rutas) — `osm_train_routes`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/intercity
```

**Ajustes** (en `~/planetai/.env`): `INTERCITY_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
