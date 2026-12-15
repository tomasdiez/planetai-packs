# planetai-packs

Thematic packs for [PLANETAI](https://planetai.fab.city) nodes (Fab City). Each pack fetches free, open data about the place where the node stands and shows it on the node's dashboard: a band in **Now → Also read here** and a map in **Place → Map → Your maps**.

They work in any city in the world, because they use global sources that need no key (OpenStreetMap, Mobility Database/GTFS, GBFS, OurAirports, Open-Meteo). Where a better local source exists, such as DTPM in Santiago, they use it automatically.

## Categories

| Category | Status | Packs |
|---|---|---|
| [mobility](mobility/) | ✅ available | 25 packs: walking, running, cycling, shared bikes/scooters/cars, taxis, public transport by mode, airports, SDG 11.2.1 access, intermodality, roads, parking, EV charging, freight, road safety, universal access, car-free space, school journeys, air, GPS traces |
| [green-areas](green-areas/) | 🔜 coming soon | |
| [economy](economy/) | 🔜 coming soon | |
| [education](education/) | 🔜 coming soon | |
| [industry](industry/) | 🔜 coming soon | |

## Install

Requirements: a PLANETAI node **v0.94 or newer** (`planetai version`). Run the installer on the node's own machine: Ubuntu (WSL) on Windows, or Terminal on Mac or Linux.

A whole category:

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility
```

Only some packs:

```bash
curl -fsSL https://raw.githubusercontent.com/tomasvivanco/planetai-packs/main/install.sh | bash -s -- mobility/bike-share mobility/bus
```

The installer copies the packs to `~/planetai/packs/`, enables code packs (`PACKS_ALLOW_CODE=1`), fetches the data, draws the maps and schedules an automatic refresh every Monday at 4 AM. To refresh by hand: `~/planetai/planetai-packs-tools/update-all.sh`.

On Windows, run it in **Ubuntu**, not PowerShell. From PowerShell you can wrap it: `wsl bash -lc 'curl -fsSL … | bash -s -- mobility'`.

## Anatomy of a pack

```
mobility/cycling/
  pack.yaml     node manifest: id, settings (env) and the dashboard band (sections)
  spec.json     what to measure and with which engine (osm, gbfs, transit, airports or air)
  fetch.py      fetches the data: `planetai run mobility-cycling fetch`
  adapter.py    hands the numbers to the node on every cycle (no network)
  (_ppk.py and _engine.py are copied in by the installer from tools/)
  README.md
```

Everything is generated from one table: `tools/catalog.py` declares the packs and `python3 tools/build.py` writes the folders. To add a new OpenStreetMap-based pack, add an entry to the table (which tags to count, whether to measure km or hectares) and run `build.py` again. The engines live in `tools/engines/`. `tools/draw_your_maps.py` draws the layers in Your maps with the node's own `ADMIN_TOKEN`, which never leaves the machine.

Dashboard labels come in English and Spanish (`en`/`es` in each `pack.yaml`), so the node shows them in its own language.

## Sources

The full catalogue of data sources, including those that need a key and those left out, is in [docs/mobility-sources.md](docs/mobility-sources.md).

## Licence

Code under Apache-2.0, like PLANETAI. Each data source keeps its own licence; the attribution travels with every number.
