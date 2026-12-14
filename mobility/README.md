# Movilidad

25 packs, uno por subcategoría. Cada uno se instala solo, o toda la categoría de una vez. Todos funcionan en cualquier ciudad del mundo porque usan fuentes globales y abiertas; donde existe una fuente local mejor (DTPM en Santiago) la usan solos.

```bash
# toda la categoría
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility
# uno o varios packs
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bike-share mobility/bus
```

## De dónde sale la lista

Las subcategorías juntan lo que miden los marcos internacionales de movilidad urbana y los tableros de ciudades con buen desglose:

- **Indicadores**: SUMI (Sustainable Urban Mobility Indicators, Comisión Europea), Urban Mobility Indicators de la red TEN-T, guías temáticas SUMP, ISO 37120 / 37122 (ciudades sostenibles e inteligentes), ODS 11.2.1 (acceso al transporte público).
- **Organizaciones**: ITDP, ITF/OCDE (nueva movilidad), NUMO (movilidad compartida), Copenhagenize (ciclismo), Walk Score.
- **Ciudades**: Londres, París, Barcelona, Bogotá, Helsinki, Singapur y Santiago.

## Packs

| Grupo | Carpeta | id | Qué mide | Fuente |
|---|---|---|---|---|
| Modos activos | [walking](walking/) | `mobility-walking` | veredas, calles peatonales, cruces por km², bancas | OSM |
| | [running](running/) | `mobility-running` | senderos, parques (ha y %), pistas, máquinas de ejercicio | OSM |
| | [cycling](cycling/) | `mobility-cycling` | ciclovías segregadas y pintadas, km/km², cupos de estacionamiento, puntos de reparación | OSM |
| | [gps-traces](gps-traces/) | `osm-traces` | mapa de calor de trazas GPS públicas (corredores y ciclistas mezclados) | OSM GPS traces |
| Movilidad compartida | [bike-share](bike-share/) | `mobility-bike-share` | bicis y e-bikes disponibles ahora, estaciones, operadores | GBFS |
| | [scooter-share](scooter-share/) | `mobility-scooter-share` | scooters y motos eléctricas disponibles ahora | GBFS |
| | [car-share](car-share/) | `mobility-car-share` | puntos de car sharing y arriendo; autos ahora si hay GBFS | GBFS + OSM |
| | [taxi](taxi/) | `mobility-taxi` | paraderos de taxis | OSM |
| Transporte público | [public-transport](public-transport/) | `mobility-transit` | todos los modos: paradas, recorridos, salidas, hora punta, % accesible | GTFS + OSM |
| | [bus](bus/) | `mobility-bus` | buses y trolebuses; paradas con bus cada 20 min | GTFS + OSM |
| | [rail-metro](rail-metro/) | `mobility-rail` | metro, tren, tranvía: estaciones, líneas, frecuencia | GTFS + OSM |
| | [ferry](ferry/) | `mobility-ferry` | muelles, rutas y salidas de ferris | GTFS + OSM |
| | [intercity](intercity/) | `mobility-intercity` | terminales y rutas de buses interurbanos, trenes regionales | OSM + GTFS |
| | [airports](airports/) | `mobility-airports` | aeropuertos a 100 km, el más cercano con vuelos regulares | OurAirports |
| | [transit-access](transit-access/) | `mobility-transit-access` | % del área con acceso al transporte (ODS 11.2.1) y a buen servicio (ISO 37120) | GTFS |
| | [intermodality](intermodality/) | `mobility-intermodality` | qué hay a 150 m de las estaciones: bicis, bicis compartidas, taxis, car sharing | OSM |
| Autos y carga | [roads-traffic](roads-traffic/) | `mobility-roads` | densidad vial, avenidas, semáforos | OSM |
| | [parking](parking/) | `mobility-parking` | estacionamientos, cupos, superficie, estacionamiento en la calle | OSM |
| | [ev-charging](ev-charging/) | `mobility-ev` | electrolineras, puntos de carga, relación con bencineras | OSM |
| | [freight-logistics](freight-logistics/) | `mobility-freight` | lockers de paquetes, correos, bodegas, restricciones a camiones | OSM |
| Resultados | [road-safety](road-safety/) | `mobility-road-safety` | % de calles a 30 km/h, reductores, radares | OSM |
| | [universal-access](universal-access/) | `mobility-access` | acceso en silla de ruedas, soleras rebajadas, podotáctil, paraderos accesibles | OSM |
| | [street-space](street-space/) | `mobility-street-space` | áreas peatonales, calles de convivencia, zonas de bajas emisiones | OSM |
| | [school-mobility](school-mobility/) | `mobility-schools` | cruces y calles lentas junto a colegios | OSM |
| | [air-emissions](air-emissions/) | `mobility-air` | NO₂, PM2,5 y CO de los últimos 7 días (modelo CAMS) | Open-Meteo |

Ninguno pide claves. Los packs GBFS y GTFS encuentran solos los feeds de la ciudad del nodo (catálogos de MobilityData) y los comparten entre ellos, así que instalar varios no repite descargas.

## Subcategorías sin pack (no hay datos abiertos globales)

| Subcategoría | Qué faltaría | Dónde existe |
|---|---|---|
| Viajes en taxi y apps (Uber, Cabify, DiDi) | viajes, tiempos, tarifas | solo algunas ciudades (Nueva York TLC, Chicago) |
| Congestión y velocidad del tráfico | velocidad en tiempo real | solo propietario (TomTom, HERE, Google, Waze) |
| Demanda y reparto modal | viajes por modo | encuestas origen-destino de cada ciudad (Santiago: SECTRA 2012, CEDEUS 2024) |
| Equidad y asequibilidad | tarifa vs ingreso | tarifas en GTFS solo en algunos feeds; ingresos en censos nacionales |
| Motorización y parque vehicular | autos por habitante | registros nacionales (Chile: INE permisos de circulación) |
| Siniestros georreferenciados | choques por punto | datos por país o ciudad (Chile: CONASET) |
| Ruido del tráfico | mapas de ruido | solo la UE (Directiva de Ruido Ambiental) |
| Flujos de carga | toneladas, viajes de camiones | encuestas nacionales |

El detalle de cada fuente, con licencias y las que quedaron fuera (Strava, entre otras), está en [docs/fuentes-movilidad.md](../docs/fuentes-movilidad.md).

## Notas

- Ciclismo y running se separan por **infraestructura** (cómo está etiquetada cada vía en OpenStreetMap). La actividad separada por deporte solo existe en Strava, y su política de 2026 prohíbe usarla así.
- Los packs de OpenStreetMap miden **lo que está mapeado**: en barrios poco mapeados los números salen bajos. Los porcentajes de seguridad y accesibilidad se calculan sobre lo mapeado; el pack de seguridad vial muestra además qué parte de las calles tiene la velocidad máxima mapeada.
- Cada pack crea su propio mapa en **Place → Map → Your maps**, con el mismo nombre del pack.
