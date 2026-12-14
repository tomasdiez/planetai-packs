# Movilidad · Aire y tráfico

`mobility-air` · motor `air` · fuente: Open-Meteo Air Quality, CAMS (CC BY 4.0)

Dióxido de nitrógeno, material particulado y monóxido de carbono en este nodo durante los últimos 7 días, del modelo CAMS vía Open-Meteo. Es un modelo, no una medición aquí.

**Indicadores**

- NO₂, promedio 7 días (µg/m³) — `no2_7d_mean_ugm3`
- PM2,5, promedio 7 días (µg/m³) — `pm25_7d_mean_ugm3`
- horas sobre la guía diaria OMS de NO₂ (25) (horas) — `no2_over_who_daily_hours`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/air-emissions
```

**Ajustes** (en `~/planetai/.env`): ninguno

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
