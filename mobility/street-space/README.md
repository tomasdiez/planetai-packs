# Mobility · Car-free space and access regulation

`mobility-street-space` · engine `osm` · source: © OpenStreetMap contributors (ODbL)

Pedestrian areas, shared streets, squares and low-emission zones mapped in OpenStreetMap within 2 km.

**Readouts**

- pedestrian areas and squares (ha) — `pedestrian_area_ha`
- pedestrian streets (km) — `pedestrian_street_km`
- shared streets (km) — `living_street_km`
- low-emission zones (zones) — `low_emission_zones`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/street-space
```

**Settings** (in `~/planetai/.env`): `STREETSPACE_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
