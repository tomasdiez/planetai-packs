"""Mobility · Public transport (all modes): hands the node the last summary written by fetch.py. No network here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ppk as K


def fetch(hc=None, force=False):
    return K.adapter_rows('mobility-transit', 'transit-gtfs', 'Mobility · Public transport (all modes)', 'per GTFS feed; OSM ODbL-1.0')
