# Movilidad · Carga y logística de última milla

`mobility-freight` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

Lockers de paquetes, correos, bodegas, suelo industrial y restricciones a camiones mapeados en OpenStreetMap a 3 km.

**Indicadores**

- lockers de paquetes (lockers) — `parcel_lockers`
- oficinas de correo (oficinas) — `post_offices`
- bodegas (ha) — `warehouse_ha`
- calles con restricción a camiones (km) — `no_trucks_km`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/freight-logistics
```

**Ajustes** (en `~/planetai/.env`): `FREIGHT_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
