# Movilidad · Estacionamientos

`mobility-parking` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Estacionamientos, su capacidad y el estacionamiento en la calle mapeados en OpenStreetMap a 2 km.

**Indicadores**

- estacionamientos (sitios) — `car_parks`
- cupos mapeados (cupos) — `parking_capacity`
- superficie de estacionamientos (ha) — `surface_parking_ha`
- estacionamiento en la calle (km) — `street_parking_km`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/parking
```

**Ajustes** (en `~/planetai/.env`): `PARKING_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
