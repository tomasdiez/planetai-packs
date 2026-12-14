"""Movilidad · Transporte público (todos los modos): downloads open data and writes summary.json + layer.geojson.
Run: planetai run mobility-transit fetch"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _engine

_engine.run('mobility-transit', json.load(open(os.path.join(HERE, "spec.json"))))
