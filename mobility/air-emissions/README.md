# Mobility · Air and traffic

`mobility-air` · engine `air` · source: Open-Meteo Air Quality, CAMS (CC BY 4.0)

Nitrogen dioxide, particles and carbon monoxide at this node over the last 7 days, from the CAMS model via Open-Meteo. A model, not a measurement here.

**Readouts**

- NO₂, 7-day mean (µg/m³) — `no2_7d_mean_ugm3`
- PM2.5, 7-day mean (µg/m³) — `pm25_7d_mean_ugm3`
- hours above the WHO NO₂ daily guideline (25) (hours) — `no2_over_who_daily_hours`

**Install only this pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/air-emissions
```

**Settings** (in `~/planetai/.env`): none

Data refreshes every Monday at 4 AM. To refresh now: `~/planetai/planetai-packs-tools/update-all.sh`
