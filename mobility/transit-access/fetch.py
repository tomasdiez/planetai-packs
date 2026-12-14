"""Movilidad · Acceso al transporte público (ODS 11.2.1): downloads open data and writes summary.json + layer.geojson.
Run: planetai run mobility-transit-access fetch"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _engine

_engine.run('mobility-transit-access', json.load(open(os.path.join(HERE, "spec.json"))))
