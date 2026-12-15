# Mobility · Shared scooters and mopeds

`mobility-scooter-share` · engine `gbfs` · source: GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors

Shared standing and seated e-scooters and mopeds within 1 km, from open GBFS feeds (Lime, Bird, Dott, Voi, Bolt, Cooltra and others where they publish).

**Readouts**

- scooters and mopeds now (vehicles) — `vehicles_available_now`
- operators (operators) — `operators_near`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/scooter-share
```

**Settings** (in `~/planetai/.env`): `SCOOTERSHARE_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
