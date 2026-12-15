"""Mobility · Intermodality and hubs: downloads open data and writes summary.json + layer.geojson.
Run: planetai run mobility-intermodality fetch"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _engine

_engine.run('mobility-intermodality', json.load(open(os.path.join(HERE, "spec.json"))))
