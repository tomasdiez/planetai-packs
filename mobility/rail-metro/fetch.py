"""Movilidad · Metro, tren y tranvía: downloads open data and writes summary.json + layer.geojson.
Run: planetai run mobility-rail fetch"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _engine

_engine.run('mobility-rail', json.load(open(os.path.join(HERE, "spec.json"))))
