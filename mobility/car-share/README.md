# Mobility · Car sharing

`mobility-car-share` · engine `gbfs` · source: GBFS feeds of each operator (MobilityData catalogue); © OpenStreetMap contributors

Shared cars available now where the operator publishes GBFS, and car-sharing and rental points mapped in OpenStreetMap within 2 km.

**Readouts**

- car-sharing points (points) — `osm_car_sharing_points`
- car rental points (points) — `osm_car_rental_points`
- shared cars available now (GBFS) (cars) — `vehicles_available_now`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/car-share
```

**Settings** (in `~/planetai/.env`): `CARSHARE_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
