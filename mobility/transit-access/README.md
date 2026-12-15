# Mobility · Access to public transport (SDG 11.2.1)

`mobility-transit-access` · engine `transit` · source: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Share of the area within 1.5 km of this node that lies 500 m from a bus stop or 1 km from rail or ferry (SDG 11.2.1, straight-line distance), and within 500 m of a stop served every 20 minutes at peak (ISO 37120 19.6).

**Readouts**

- area with transit access (SDG 11.2.1) (%) — `area_near_transit_pct`
- area near a stop every 20 min (ISO 37120) (%) — `area_near_frequent_transit_pct`
- area within 1 km of rail or ferry (%) — `area_near_rapid_transit_pct`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/transit-access
```

**Settings** (in `~/planetai/.env`): `ACCESS_RADIUS_M`

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
