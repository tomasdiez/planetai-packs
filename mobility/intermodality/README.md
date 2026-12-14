# Movilidad · Intermodalidad y hubs

`mobility-intermodality` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Estaciones a 2 km y los estacionamientos de bicicletas, bicicletas compartidas, taxis, car sharing y estacionamientos de intercambio a 150 m de ellas, según OpenStreetMap.

**Indicadores**

- estaciones a 2 km (estaciones) — `stations`
- estacionamientos de bicis en estaciones (puntos) — `bike_parking_at_stations`
- bicis compartidas en estaciones (puntos) — `bike_share_at_stations`
- estacionamientos de intercambio (puntos) — `park_and_ride`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/intermodality
```

**Ajustes** (en `~/planetai/.env`): `HUBS_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
