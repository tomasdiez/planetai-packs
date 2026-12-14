# Movilidad · Autos compartidos

`mobility-car-share` · motor `gbfs` · fuente: GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors

Autos compartidos disponibles ahora donde el operador publica GBFS, y puntos de car sharing y arriendo mapeados en OpenStreetMap a 2 km.

**Indicadores**

- puntos de car sharing (puntos) — `osm_car_sharing_points`
- puntos de arriendo (puntos) — `osm_car_rental_points`
- autos compartidos ahora (GBFS) (autos) — `vehicles_available_now`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/car-share
```

**Ajustes** (en `~/planetai/.env`): `CARSHARE_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
