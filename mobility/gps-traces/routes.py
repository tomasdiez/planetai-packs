"""osm-traces: sirve el mapa de calor y su resumen desde el propio nodo."""
import json, os
from fastapi import APIRouter
from fastapi.responses import HTMLResponse, JSONResponse

router = APIRouter()


def _dir():
    return os.path.join(os.environ.get("PACK_OUT", "/app/out"), "osm-traces", os.environ.get("NODE_NAME", "node"))


@router.get("/osm-traces")
def summary():
    p = os.path.join(_dir(), "summary.json")
    if not os.path.exists(p):
        return JSONResponse({"error": "sin datos: planetai run osm-traces heatmap"}, status_code=404)
    return json.load(open(p))


@router.get("/osm-traces/map")
def heatmap():
    p = os.path.join(_dir(), "heatmap.html")
    if not os.path.exists(p):
        return JSONResponse({"error": "sin mapa: planetai run osm-traces heatmap"}, status_code=404)
    html = open(p, encoding="utf-8").read()
    # mapas viejos usaban CARTO, que ahora pide clave: se sirve con el fondo de Esri
    html = (html.replace("https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png",
                         "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}")
                .replace("© OpenStreetMap © CARTO", "Tiles © Esri").replace("maxZoom:19", "maxZoom:16"))
    return HTMLResponse(html)


@router.get("/osm-traces/cells")
def cells():
    p = os.path.join(_dir(), "cells.json")
    if not os.path.exists(p):
        return JSONResponse({"error": "sin datos: planetai run osm-traces heatmap"}, status_code=404)
    return json.load(open(p))
