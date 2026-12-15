# Mobility · Freight and last-mile logistics

`mobility-freight` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Parcel lockers, post offices, warehouses, industrial land and truck restrictions mapped in OpenStreetMap within 3 km.

**Readouts**

- parcel lockers (lockers) — `parcel_lockers`
- post offices (offices) — `post_offices`
- warehouses (ha) — `warehouse_ha`
- streets restricted to trucks (km) — `no_trucks_km`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/freight-logistics
```

**Settings** (in `~/planetai/.env`): `FREIGHT_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
