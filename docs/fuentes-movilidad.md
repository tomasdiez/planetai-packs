# Fuentes de datos de movilidad

Catálogo revisado en diciembre de 2026. Estados:

- **✅ En pack**: un pack la usa automáticamente.
- **🔑 Clave gratis**: se puede usar si el usuario pone una clave gratuita propia.
- **📥 Manual**: descarga abierta, pero sin API estable. Queda para una versión futura o para cargar a mano.
- **⛔ Excluida**: no es gratuita, no es abierta o sus términos lo prohíben.

Algunas URLs de Chile (datos.gob.cl, geoportal.cl, ArcGIS) no se pudieron abrir durante la revisión y conviene comprobarlas antes de automatizarlas.

## Ciclismo y running

| Fuente | Alcance | Qué da | Formato / acceso | Licencia | Estado |
|---|---|---|---|---|---|
| OpenStreetMap vía Overpass API | Global | Ciclovías (`highway=cycleway`, `cycleway=*`), estacionamientos de bicicletas, rutas `route=bicycle`; senderos, vías peatonales, parques, pistas (`leisure=track`), rutas `route=foot/hiking/running` | JSON, consulta por radio o bbox | ODbL | ✅ En pack (walking, running, cycling) |
| Trazas GPS públicas de OSM (`/api/0.6/trackpoints`) | Global | Puntos GPS reales de actividad, sin separar deporte | GPX, 5.000 puntos por página, bbox ≤ 0,25° | ODbL | ✅ En pack (gps-traces). OSM anunció que pronto pedirá cuenta |
| GBFS (catálogo `MobilityData/gbfs/systems.csv`) | Global, unos 1.300 sistemas | Estaciones y bicicletas disponibles en tiempo real (no viajes) | JSON | Según cada sistema | ✅ En pack (bike-share, scooter-share, car-share). Se descubre sola por país y ciudad, o con `GBFS_URLS` |
| Bike Itaú Santiago (GBFS) | Santiago | Estaciones, disponibilidad, zonas | `santiago.publicbikesystem.net/customer/gbfs/v3.0/gbfs.json` | No declarada | ✅ En pack (bike-share) |
| Telraam | Global, donde hay sensores | Conteos por hora de bicicletas, peatones y autos | API JSON | Abierta | 🔑 Clave gratis. Pocos o ningún sensor en Santiago |
| Capa nacional de ciclovías (SECTRA, a mayo 2024) | Chile | Ciclovías existentes, en construcción y proyectadas | SHP en AmeriGEOSS / geoportal.cl | CC BY | 📥 Manual |
| MINVU ciclovías y contadores | Chile | Tableros ArcGIS y contadores Eco-Counter | ArcGIS / Power BI | No declarada | 📥 Manual |
| Encuesta Origen-Destino 2012 (SECTRA) y Encuesta de Movilidad 2024 (CEDEUS) | Santiago | Viajes por modo (bici, caminata), por zona | Microdatos | Pública (por confirmar) | 📥 Manual |
| Strava (API, Global Heatmap, Metro) | Global | Actividad separada por deporte | — | Política de API desde el 1 de junio de 2026: prohíbe agregar datos y mostrarlos a otros usuarios; Segments Explore requiere acceso aprobado; el heatmap no se puede extraer | ⛔ Excluida. Strava Metro es gratis para organizaciones aprobadas (Fab City podría postular) y se cargaría a mano |
| Komoot, Garmin, Wikiloc, OpenRunner | Global | Rutas de usuarios | Sin API abierta | Propietaria | ⛔ Excluida |

## Transporte público

| Fuente | Alcance | Qué da | Formato / acceso | Licencia | Estado |
|---|---|---|---|---|---|
| Mobility Database, catálogo `files.mobilitydatabase.org/feeds_v2.csv` | Global | Lista de feeds GTFS y GTFS-RT con su bbox y URL de descarga | CSV, sin clave | Catálogo Apache-2.0; cada feed con la suya | ✅ En pack (public-transport, bus, rail-metro, ferry, intercity, transit-access) para elegir el GTFS por ubicación |
| Mobility Database API | Global | Lo mismo, con búsqueda por bbox y validaciones | JSON | Apache-2.0 | 🔑 Clave gratis (refresh token) |
| GTFS vigente DTPM | Santiago | Buses Red, Metro, EFE y bus aeropuerto | Zip enlazado en `dtpm.cl/index.php/gtfs-vigente` (el nombre cambia con cada versión) | No declarada | ✅ En pack. La copia en Mobility Database está atrasada (julio 2026) |
| OpenStreetMap (paradas, estaciones, recorridos) | Global | `public_transport=*`, `railway=station`, relaciones `route=bus/subway/train` | Overpass | ODbL | ✅ En pack |
| Transitland v2 | Global | Feeds, paradas, salidas | API JSON | Según feed | 🔑 Clave gratis, 5.000 consultas al mes y uso no comercial |
| DTPM viajes, etapas, subidas por paradero y matrices OD | Santiago | Demanda real desde la tarjeta bip! (una semana por semestre) | CSV / XLSX | No declarada | 📥 Manual |
| ODS 11.2.1 acceso al transporte público (UN-Habitat / SEDAC; OWID) | Global, unas 5.700 ciudades | % de población a distancia caminable del transporte | SHP / CSV | Abierta | 📥 Manual. El pack transit-access calcula una versión por área con el GTFS del nodo |
| Predicción de llegada de buses (Red "¿Cuándo llega?") | Santiago | Tiempo real | Solo web; sin API pública | Términos de Red restringen la reutilización | ⛔ Excluida. Santiago no publica GTFS-Realtime |
| Google Maps, Apple Maps, Moovit, Transit, Citymapper | Global | Horarios y tiempo real | Propietario | — | ⛔ Excluida |

## Transporte privado

| Fuente | Alcance | Qué da | Formato / acceso | Licencia | Estado |
|---|---|---|---|---|---|
| OpenStreetMap vía Overpass | Global | Red vial por tipo, velocidades máximas, estacionamientos, bencineras, cargadores eléctricos, semáforos, radares | JSON | ODbL | ✅ En pack (roads-traffic, parking, ev-charging, road-safety, freight-logistics) |
| Open Charge Map | Global | Cargadores eléctricos con conectores y potencia | API JSON | CC BY 4.0 | 🔑 Clave gratis. Futuro: complementar ev-charging |
| Overture Maps, tema transportation | Global | Segmentos viales con clase y límites de velocidad | GeoParquet por bbox | ODbL | 📥 Futuro (pesado para un nodo) |
| GRIP4 (PBL) | Global | Red vial y densidad vial | SHP / raster | CC0 | 📥 Manual |
| EDGAR 2025 (JRC) y CAMS | Global | Emisiones del transporte en grilla | NetCDF | CC BY (CAMS pide cuenta gratis) | 📥 Futuro |
| OMS Global Health Observatory y Banco Mundial | Por país | Muertes en siniestros viales por 100.000 habitantes | API JSON | Abierta | 📥 Futuro (dato nacional) |
| CONASET siniestros georreferenciados | Chile | Siniestros de tránsito por punto, 2014–2025 | ArcGIS Hub (SHP, FeatureServer) | Pública, no declarada | 📥 Futuro: buen candidato para un pack de seguridad vial |
| INE permisos de circulación | Chile, por comuna | Parque vehicular por tipo y combustible (tasa de motorización) | XLSX anual | Pública | 📥 Manual |
| CNE Bencina en Línea | Chile | Precios de combustible por estación | API con token (estado 2026 incierto) | — | 🔑 Por verificar |
| Flujos de autopistas urbanas (MOP Concesiones) | Santiago | Flujos agregados por autopista | PDF trimestral | Pública | 📥 Manual |
| TomTom, HERE, Google, Waze for Cities, UOCT | — | Congestión en tiempo real | Propietario o solo por convenio | — | ⛔ Excluida. No existe una fuente abierta de congestión en tiempo real |

## Movilidad compartida, aeropuertos y aire

| Fuente | Alcance | Qué da | Formato / acceso | Licencia | Estado |
|---|---|---|---|---|---|
| GBFS v2/v3 de operadores de scooters y motos (Lime, Bird, Dott, Voi, Bolt, Cooltra…) | Donde el operador lo publica | Vehículos disponibles ahora, con tipo (`form_factor`) | JSON | Según operador | ✅ En pack (scooter-share) |
| OpenStreetMap: `amenity=bicycle_rental`, `kick-scooter_rental`, `car_sharing`, `car_rental`, `taxi` | Global | Puntos fijos de movilidad compartida y taxis | Overpass | ODbL | ✅ En pack (bike-share, scooter-share, car-share, taxi, intermodality) |
| MDS (Mobility Data Specification) | Ciudades con convenio | Viajes de scooters y bicis | API privada para la ciudad | — | ⛔ Excluida: solo para autoridades |
| Viajes de taxi y apps (NYC TLC, Chicago) | Pocas ciudades | Viajes individuales | CSV / Parquet | Abierta | ⛔ No global |
| OurAirports `airports.csv` | Global | Aeropuertos, aeródromos, helipuertos, vuelos regulares sí/no | CSV, sin clave | Dominio público | ✅ En pack (airports) |
| Open-Meteo Air Quality (modelo CAMS) | Global | NO₂, PM2,5, PM10, CO por hora | JSON, sin clave | CC BY 4.0, uso no comercial | ✅ En pack (air-emissions) |
| OpenAQ | Global, donde hay estaciones | Mediciones reales de calidad del aire | API | Abierta | 🔑 Clave gratis. Futuro |
| Mapas de ruido estratégicos (EEA) | Unión Europea | Exposición al ruido del tráfico | SHP | Abierta | 📥 Solo UE |

## Notas de operación

- **Overpass**: el servidor principal (`overpass-api.de`) está sobrecargado en 2026 y bloquea por exceso de uso. Los packs prueban primero `overpass.private.coffee`, luego `overpass-api.de` y `ovp.dresel.systems`, hacen una sola consulta por corrida y se actualizan una vez por semana. Se puede cambiar la lista con `PPK_OVERPASS`.
- **GBFS**: la primera vez, los packs de movilidad compartida preguntan a Nominatim en qué país y ciudad está el nodo, filtran el catálogo `systems.csv` y prueban qué sistemas tienen estaciones o vehículos cerca. La lista se guarda 30 días y la comparten los tres packs.
- **GTFS**: el pack elige el feed más pequeño que contiene al nodo en el catálogo de Mobility Database, o el que se fije con `GTFS_URL` / `GTFS_PAGE`. Lo guarda una semana antes de volver a bajarlo, y lo comparten todos los packs de transporte público.
- **Atribución**: cada pack guarda la atribución de sus fuentes en `summary.json` y en el sensor del nodo.
