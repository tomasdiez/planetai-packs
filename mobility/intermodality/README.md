# Mobility · Intermodality and hubs

`mobility-intermodality` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Stations within 2 km and the bike parking, shared bikes, taxis, car sharing and park-and-ride within 150 m of them, from OpenStreetMap.

**Readouts**

- stations within 2 km (stations) — `stations`
- bike parking at stations (points) — `bike_parking_at_stations`
- shared bikes at stations (points) — `bike_share_at_stations`
- park and ride (points) — `park_and_ride`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/intermodality
```

**Settings** (in `~/planetai/.env`): `HUBS_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
