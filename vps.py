"""Command-line tools for Vaigai Parcel Service."""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


# AI-assisted (ChatGPT Codex)
def load_bookings(path):
    """Return valid bookings and rejection reasons with physical CSV line numbers."""
    hub = Hub("Tiruchirappalli")
    rejected = []
    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        next(reader, None)
        while True:
            line = reader.line_num + 1
            try:
                row = next(reader, None)
                if row is None:
                    break
                if not row:
                    continue
                if len(row) != 5:
                    raise ValueError(f"Expected 5 fields, got {len(row)}")
                parcel_id, sender, destination, weight, service = map(str.strip, row)
                try:
                    kg = float(weight)
                except ValueError:
                    raise ValueError("Weight is missing or not a number") from None
                hub.add(make_parcel(parcel_id, sender, destination, kg, service))
            except (ValueError, csv.Error) as error:
                rejected.append({"line": line, "reason": str(error)})
    return hub, rejected
