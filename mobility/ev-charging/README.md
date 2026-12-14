# Movilidad · Electromovilidad

`mobility-ev` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Electrolineras y bencineras mapeadas en OpenStreetMap a 3 km.

**Indicadores**

- electrolineras (sitios) — `charging_sites`
- puntos de carga (mapeados) (puntos) — `charging_points`
- bencineras (bencineras) — `fuel_stations`
- electrolineras por bencinera (por bencinera) — `charging_per_fuel_station`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/ev-charging
```

**Ajustes** (en `~/planetai/.env`): `EV_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
