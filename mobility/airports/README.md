# Mobility · Airports

`mobility-airports` · engine `airports` · source: OurAirports (public domain)

Airports, airfields and heliports within 100 km, from OurAirports (public domain).

**Readouts**

- nearest airport with scheduled flights (km) — `nearest_scheduled_airport_km`
- airports with scheduled flights (airports) — `airports_with_scheduled_flights`
- heliports (heliports) — `heliports`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/airports
```

**Settings** (in `~/planetai/.env`): `AIRPORTS_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
