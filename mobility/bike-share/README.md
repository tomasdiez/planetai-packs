# Movilidad · Bicicletas compartidas

`mobility-bike-share` · motor `gbfs` · fuente: GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors

Bicicletas y e-bikes compartidas, con y sin estación, a 1 km, desde los feeds GBFS abiertos de cada operador (catálogo de MobilityData).

**Indicadores**

- bicis disponibles ahora (bicis) — `vehicles_available_now`
- estaciones a 1 km (estaciones) — `stations_near`
- bicis sin estación ahora (bicis) — `vehicles_free_floating_now`
- operadores (operadores) — `operators_near`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bike-share
```

**Ajustes** (en `~/planetai/.env`): `BIKESHARE_RADIUS_M`, `GBFS_URLS`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
