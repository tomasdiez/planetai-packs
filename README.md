# planetai-packs

Packs temáticos para nodos [PLANETAI](https://planetai.fab.city) (Fab City). Cada pack baja datos abiertos y gratuitos sobre el lugar donde está el nodo y los muestra en su dashboard: una banda en **Now → Also read here** y un mapa en **Place → Map → Your maps**.

Funcionan en cualquier ciudad del mundo, porque usan fuentes globales y sin clave (OpenStreetMap, Mobility Database/GTFS, GBFS, OurAirports, Open-Meteo). Donde hay una fuente local mejor, como DTPM en Santiago, la usan automáticamente.

## Categorías

| Categoría | Estado | Packs |
|---|---|---|
| [mobility](mobility/) · Movilidad | ✅ disponible | 25 packs: caminata, running, ciclismo, bicis/scooters/autos compartidos, taxis, transporte público por modo, aeropuertos, acceso ODS 11.2.1, intermodalidad, red vial, estacionamientos, electromovilidad, carga, seguridad vial, accesibilidad, espacio público, trayectos escolares, aire, trazas GPS |
| [green-areas](green-areas/) · Áreas verdes | 🔜 próximamente | |
| [economy](economy/) · Economía | 🔜 próximamente | |
| [education](education/) · Educación | 🔜 próximamente | |
| [industry](industry/) · Industrias | 🔜 próximamente | |

## Instalar

Requisitos: un nodo PLANETAI **v0.94 o más nuevo** (`planetai version`). Se instala en la misma máquina del nodo: Ubuntu (WSL) en Windows, o Terminal en Mac o Linux.

Toda una categoría:

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility
```

Solo algunos packs:

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bike-share mobility/bus
```

El instalador copia los packs a `~/planetai/packs/`, activa los packs de código (`PACKS_ALLOW_CODE=1`), baja los datos, dibuja los mapas y programa una actualización automática cada lunes a las 4 AM. Para actualizar a mano: `~/planetai/planetai-packs-tools/update-all.sh`.

## Cómo está hecho un pack

```
mobility/cycling/
  pack.yaml     manifiesto del nodo: id, ajustes (env) y la banda del dashboard (sections)
  spec.json     qué medir y con qué motor (osm, gbfs, transit, airports o air)
  fetch.py      baja los datos: `planetai run mobility-cycling fetch`
  adapter.py    entrega los números al nodo en cada ciclo (sin red)
  (_ppk.py y _engine.py los copia el instalador desde tools/)
  README.md
```

Todo se genera desde una sola tabla: `tools/catalog.py` declara los packs y `python3 tools/build.py` escribe las carpetas. Para crear un pack nuevo basado en OpenStreetMap basta con agregar una entrada a la tabla (qué etiquetas contar, medir en km o en hectáreas) y volver a correr `build.py`. Los motores están en `tools/engines/`. `tools/draw_your_maps.py` dibuja las capas en Your maps usando el `ADMIN_TOKEN` del propio nodo, que nunca sale del equipo.

## Fuentes

El catálogo completo de bases de datos, con las que se usan, las que piden clave y las que quedaron fuera, está en [docs/fuentes-movilidad.md](docs/fuentes-movilidad.md).

## Licencia

Código bajo Apache-2.0, como PLANETAI. Cada fuente de datos conserva su propia licencia; la atribución viaja con cada número.
