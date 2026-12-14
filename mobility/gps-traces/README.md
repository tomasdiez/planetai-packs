# osm-traces

Mapa de calor de las trazas GPS publicas que la gente sube a OpenStreetMap (corredores, ciclistas, caminantes y otros) alrededor del nodo.

- `planetai run osm-traces heatmap` descarga los puntos y escribe `out/osm-traces/<nodo>/heatmap.html`.
- El adapter solo lee el resumen guardado y entrega tres numeros al nodo: puntos, trazas y puntos por km2.
- Fuente: API publica de OpenStreetMap (`/api/0.6/trackpoints`). Licencia ODbL 1.0, atribucion obligatoria.
- No hay umbrales ni alertas. Las trazas no dicen si son de correr, pedalear o caminar.
- Ajustes: `OSMTR_RADIUS_KM` (3) y `OSMTR_PAGES` (40).
