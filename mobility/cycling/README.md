# Movilidad · Ciclismo

`mobility-cycling` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Infraestructura ciclista mapeada en OpenStreetMap a 3 km de este nodo.

**Indicadores**

- ciclovías (km) — `cycleway_km`
- ciclovías segregadas (km) — `cycle_track_km`
- ciclovías por km² (km/km²) — `cycleway_km_per_km2`
- cupos de estacionamiento (cupos) — `bike_parking_capacity`
- puntos de reparación (puntos) — `repair_stations`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/cycling
```

**Ajustes** (en `~/planetai/.env`): `CYCLING_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
