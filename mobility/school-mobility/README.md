# Movilidad · Trayectos escolares

`mobility-schools` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Colegios a 2 km y, a 300 m de ellos, cruces, calles a 30 km/h o menos y estacionamientos de bicicletas, según OpenStreetMap.

**Indicadores**

- colegios y jardines (colegios) — `schools`
- cruces a 300 m, por colegio (por colegio) — `crossings_per_school`
- calles a 30 km/h junto a colegios (km) — `slow_streets_near_schools_km`
- estacionamientos de bicis en colegios (puntos) — `bike_parking_at_schools`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/school-mobility
```

**Ajustes** (en `~/planetai/.env`): `SCHOOLS_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
