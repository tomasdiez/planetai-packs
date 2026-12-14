# Movilidad · Scooters y motos compartidas

`mobility-scooter-share` · motor `gbfs` · fuente: GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors

Scooters y motos eléctricas compartidas a 1 km, desde feeds GBFS abiertos (Lime, Bird, Dott, Voi, Bolt, Cooltra y otros, donde los publican).

**Indicadores**

- scooters y motos ahora (vehículos) — `vehicles_available_now`
- operadores (operadores) — `operators_near`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/scooter-share
```

**Ajustes** (en `~/planetai/.env`): `SCOOTERSHARE_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
