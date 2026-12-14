"""Movilidad · Carga y logística de última milla: downloads open data and writes summary.json + layer.geojson.
Run: planetai run mobility-freight fetch"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _engine

_engine.run('mobility-freight', json.load(open(os.path.join(HERE, "spec.json"))))
