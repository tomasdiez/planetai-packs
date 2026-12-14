# Movilidad · Taxis

`mobility-taxi` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Paraderos de taxis mapeados en OpenStreetMap a 2 km. No existen datos abiertos globales de viajes en taxi o aplicaciones.

**Indicadores**

- paraderos de taxis (paraderos) — `taxi_stands`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/taxi
```

**Ajustes** (en `~/planetai/.env`): `TAXI_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
