# Movilidad · Caminata y espacio peatonal

`mobility-walking` · motor `osm` · fuente: © OpenStreetMap contributors (ODbL)

La red peatonal mapeada en OpenStreetMap a 1,5 km de este nodo.

**Indicadores**

- cruces por km² (por km²) — `crossings_per_km2`
- red peatonal por km² (km/km²) — `walk_network_km_per_km2`
- calles peatonales y de convivencia (km) — `pedestrian_street_km`
- cruces con semáforo (cruces) — `signal_crossings`
- bancas (bancas) — `benches`

**Instalar solo este pack**

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/walking
```

**Ajustes** (en `~/planetai/.env`): `WALKING_RADIUS_M`

Los datos se renuevan cada lunes a las 4 AM. Para actualizar ahora: `~/planetai/planetai-packs-tools/update-all.sh`
