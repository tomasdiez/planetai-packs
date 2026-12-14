# Movilidad · Aeropuertos

`mobility-airports` · motor `airports` · fuente: OurAirports (public domain)

Aeropuertos, aeródromos y helipuertos a 100 km, según OurAirports (dominio público).

**Indicadores**

- aeropuerto con vuelos regulares más cercano (km) — `nearest_scheduled_airport_km`
- aeropuertos con vuelos regulares (aeropuertos) — `airports_with_scheduled_flights`
- helipuertos (helipuertos) — `heliports`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/airports
```

**Ajustes** (en `~/planetai/.env`): `AIRPORTS_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
