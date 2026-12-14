# Movilidad · Espacio público y zonas sin autos

`mobility-street-space` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Áreas peatonales, calles de convivencia, plazas y zonas de bajas emisiones mapeadas en OpenStreetMap a 2 km.

**Indicadores**

- áreas peatonales y plazas (ha) — `pedestrian_area_ha`
- calles peatonales (km) — `pedestrian_street_km`
- calles de convivencia (km) — `living_street_km`
- zonas de bajas emisiones (zonas) — `low_emission_zones`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/street-space
```

**Ajustes** (en `~/planetai/.env`): `STREETSPACE_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
