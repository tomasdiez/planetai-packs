# Movilidad · Running y senderos

`mobility-running` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Senderos, parques, pistas de atletismo y máquinas de ejercicio mapeados en OpenStreetMap a 3 km de este nodo.

**Indicadores**

- senderos (km) — `trail_km`
- parques (ha) — `park_ha`
- área en parques (%) — `park_share_pct`
- pistas de atletismo (pistas) — `running_tracks`
- máquinas de ejercicio (máquinas) — `fitness_stations`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/running
```

**Ajustes** (en `~/planetai/.env`): `RUNNING_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
