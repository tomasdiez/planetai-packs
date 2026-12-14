# Movilidad · Seguridad vial

`mobility-road-safety` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Calles a 30 km/h o menos, reductores de velocidad, cruces y radares mapeados en OpenStreetMap a 2 km. Los datos de siniestros solo son abiertos por ciudad o país.

**Indicadores**

- calles a 30 km/h o menos (de las mapeadas) (%) — `slow_street_pct`
- reductores de velocidad (elementos) — `traffic_calming`
- radares (radares) — `speed_cameras`
- calles con velocidad máxima mapeada (%) — `maxspeed_mapped_pct`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/road-safety
```

**Ajustes** (en `~/planetai/.env`): `SAFETY_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
