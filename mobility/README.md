# Mobility

25 packs, one per subcategory. Each one installs on its own, or the whole category at once. They all work in any city in the world because they use global open sources; where a better local source exists (DTPM in Santiago) they use it automatically.

```bash
# the whole category
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility
# one or several packs
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bike-share mobility/bus
```

## Where the list comes from

The subcategories bring together what international urban-mobility frameworks and city dashboards with a good breakdown measure:

- **Indicators**: SUMI (Sustainable Urban Mobility Indicators, European Commission), the TEN-T Urban Mobility Indicators, the SUMP topic guides, ISO 37120 / 37122 (sustainable and smart cities), SDG 11.2.1 (access to public transport).
- **Organisations**: ITDP, ITF/OECD (new mobility), NUMO (shared mobility), Copenhagenize (cycling), Walk Score.
- **Cities**: London, Paris, Barcelona, Bogotá, Helsinki, Singapore and Santiago.

## Packs

| Group | Folder | id | What it measures | Source |
|---|---|---|---|---|
| Active modes | [walking](walking/) | `mobility-walking` | sidewalks, pedestrian streets, crossings per km², benches | OSM |
| | [running](running/) | `mobility-running` | trails, parks (ha and %), running tracks, outdoor gyms | OSM |
| | [cycling](cycling/) | `mobility-cycling` | segregated and painted bike lanes, km/km², bike parking spaces, repair stations | OSM |
| | [gps-traces](gps-traces/) | `osm-traces` | heatmap of public GPS traces (runners and cyclists mixed) | OSM GPS traces |
| Shared mobility | [bike-share](bike-share/) | `mobility-bike-share` | bikes and e-bikes available now, stations, operators | GBFS |
| | [scooter-share](scooter-share/) | `mobility-scooter-share` | e-scooters and mopeds available now | GBFS |
| | [car-share](car-share/) | `mobility-car-share` | car-sharing and rental points; cars now where GBFS exists | GBFS + OSM |
| | [taxi](taxi/) | `mobility-taxi` | taxi stands | OSM |
| Public transport | [public-transport](public-transport/) | `mobility-transit` | all modes: stops, routes, departures, peak hour, % step-free | GTFS + OSM |
| | [bus](bus/) | `mobility-bus` | buses and trolleybuses; stops with a bus every 20 min | GTFS + OSM |
| | [rail-metro](rail-metro/) | `mobility-rail` | metro, rail, tram: stations, lines, frequency | GTFS + OSM |
| | [ferry](ferry/) | `mobility-ferry` | ferry terminals, routes and departures | GTFS + OSM |
| | [intercity](intercity/) | `mobility-intercity` | coach terminals and routes, regional rail | OSM + GTFS |
| | [airports](airports/) | `mobility-airports` | airports within 100 km, the nearest with scheduled flights | OurAirports |
| | [transit-access](transit-access/) | `mobility-transit-access` | % of the area with access to transit (SDG 11.2.1) and to good service (ISO 37120) | GTFS |
| | [intermodality](intermodality/) | `mobility-intermodality` | what is within 150 m of stations: bike parking, shared bikes, taxis, car sharing | OSM |
| Cars and goods | [roads-traffic](roads-traffic/) | `mobility-roads` | road density, main roads, traffic signals | OSM |
| | [parking](parking/) | `mobility-parking` | car parks, spaces, surface area, kerbside parking | OSM |
| | [ev-charging](ev-charging/) | `mobility-ev` | EV charging sites, charging points, ratio to fuel stations | OSM |
| | [freight-logistics](freight-logistics/) | `mobility-freight` | parcel lockers, post offices, warehouses, truck restrictions | OSM |
| Outcomes | [road-safety](road-safety/) | `mobility-road-safety` | % of streets at 30 km/h, traffic calming, speed cameras | OSM |
| | [universal-access](universal-access/) | `mobility-access` | wheelchair access, lowered kerbs, tactile paving, accessible bus stops | OSM |
| | [street-space](street-space/) | `mobility-street-space` | pedestrian areas, shared streets, low-emission zones | OSM |
| | [school-mobility](school-mobility/) | `mobility-schools` | crossings and slow streets around schools | OSM |
| | [air-emissions](air-emissions/) | `mobility-air` | NO₂, PM2.5 and CO over the last 7 days (CAMS model) | Open-Meteo |

None needs a key. The GBFS and GTFS packs find the feeds for the node's city on their own (MobilityData catalogues) and share them, so installing several does not repeat downloads.

## Subcategories without a pack (no global open data)

| Subcategory | What is missing | Where it exists |
|---|---|---|
| Taxi and ride-hailing trips (Uber, Cabify, DiDi) | trips, times, fares | only a few cities (New York TLC, Chicago) |
| Congestion and traffic speed | real-time speed | proprietary only (TomTom, HERE, Google, Waze) |
| Travel demand and modal split | trips by mode | each city's origin–destination survey (Santiago: SECTRA 2012, CEDEUS 2024) |
| Equity and affordability | fare vs income | fares in GTFS only in some feeds; incomes in national censuses |
| Motorisation and vehicle fleet | cars per inhabitant | national registries (Chile: INE vehicle permits) |
| Geolocated crashes | crashes by location | per country or city (Chile: CONASET) |
| Traffic noise | noise maps | EU only (Environmental Noise Directive) |
| Freight flows | tonnes, truck trips | national surveys |

Each source in detail, with licences and those left out (Strava, among others), is in [docs/mobility-sources.md](../docs/mobility-sources.md).

## Notes

- Cycling and running are separated by **infrastructure** (how each way is tagged in OpenStreetMap). Activity split by sport only exists in Strava, and its 2026 API policy forbids using it this way.
- The OpenStreetMap packs measure **what is mapped**: in poorly mapped neighbourhoods the numbers come out low. Safety and accessibility percentages are computed over what is mapped; the road-safety pack also shows what share of streets has a mapped speed limit.
- Each pack creates its own map in **Place → Map → Your maps**, named like the pack.
