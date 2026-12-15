# routes_cyclist&running (osm-traces)

Heatmap of the public GPS traces people upload to OpenStreetMap (runners, cyclists, walkers and others) around the node.

- `planetai run osm-traces heatmap` downloads the points and writes `out/osm-traces/<node>/heatmap.html`.
- The adapter only reads the saved summary and hands the node three numbers: points, traces and points per km².
- Source: the public OpenStreetMap API (`/api/0.6/trackpoints`). Licence ODbL 1.0, attribution required.
- No thresholds or alerts. Traces do not say whether they come from running, cycling or walking.
- Settings: `OSMTR_RADIUS_KM` (3) and `OSMTR_PAGES` (40).
- The installer also draws the busiest cells in **Place → Map → Your maps** (`tools/draw_traces.py`).
