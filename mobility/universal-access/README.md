# Movilidad · Accesibilidad universal

`mobility-access` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Acceso en silla de ruedas, soleras rebajadas, pavimento podotáctil y ascensores mapeados en OpenStreetMap a 1,5 km.

**Indicadores**

- lugares accesibles en silla de ruedas (de los mapeados) (%) — `places_wheelchair_ok_pct`
- soleras rebajadas (soleras) — `lowered_kerbs`
- pavimento podotáctil (puntos) — `tactile_paving`
- paraderos marcados accesibles (%) — `bus_stops_wheelchair_pct`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/universal-access
```

**Ajustes** (en `~/planetai/.env`): `ACCESS_OSM_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
