"""Mobility · Shared bikes: hands the node the last summary written by fetch.py. No network here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ppk as K


def fetch(hc=None, force=False):
    return K.adapter_rows('mobility-bike-share', 'bike-share-gbfs', 'Mobility · Shared bikes', 'per GBFS feed; OSM ODbL-1.0')
