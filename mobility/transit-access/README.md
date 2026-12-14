# Movilidad · Acceso al transporte público (ODS 11.2.1)

`mobility-transit-access` · motor `transit` · fuente: GTFS of the transit agency (Mobility Database); © OpenStreetMap contributors

Porcentaje del área a 1,5 km de este nodo que está a 500 m de una parada de bus o a 1 km de tren o ferry (ODS 11.2.1, en línea recta), y a 500 m de una parada con servicio cada 20 minutos en punta (ISO 37120 19.6).

**Indicadores**

- área con acceso al transporte (ODS 11.2.1) (%) — `area_near_transit_pct`
- área cerca de una parada cada 20 min (ISO 37120) (%) — `area_near_frequent_transit_pct`
- área a 1 km de tren, metro o ferry (%) — `area_near_rapid_transit_pct`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/transit-access
```

**Ajustes** (en `~/planetai/.env`): `ACCESS_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
