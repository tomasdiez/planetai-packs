# Movilidad · Red vial y tránsito

`mobility-roads` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

La red vial y los semáforos mapeados en OpenStreetMap a 2 km. No existen datos abiertos globales de congestión en tiempo real.

**Indicadores**

- densidad vial (km/km²) — `road_km_per_km2`
- avenidas y autopistas (km) — `major_road_km`
- porcentaje de vías principales (%) — `major_road_share_pct`
- semáforos (semáforos) — `traffic_signals`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/roads-traffic
```

**Ajustes** (en `~/planetai/.env`): `ROADS_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
