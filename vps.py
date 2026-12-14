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


# AI-assisted (ChatGPT Codex)
def show_summary(hub, rejected):
    counts = Counter(p.service for p in hub)
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print("By service: " + ", ".join(
        f"{name}={counts[name]}" for name in ("express", "fragile", "standard")
    ))


# AI-assisted (ChatGPT Codex)
def export_report(hub, rejected, output):
    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [p.to_dict() for p in hub],
    }
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    with open(output, "w", encoding="utf-8") as target:
        json.dump(report, target, indent=2, ensure_ascii=False)
    print(f"Wrote {output} ({len(hub)} parcels)")


# AI-assisted (ChatGPT Codex)
def show_route(start, end, roads):
    with open(roads, encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        next(reader, None)
        rows = []
        for row in reader:
            if not row:
                continue
            a, b, distance = map(str.strip, row)
            km = int(distance)
            if km < 0:
                raise ValueError(f"Negative distance on line {reader.line_num}")
            rows.append((a, b, km))
    km, towns = shortest_route(build_graph(rows), start, end)
    if km is None:
        print(f"No route from {start} to {end}")
    else:
        print(f"{' -> '.join(towns)} ({km} km)")


# AI-assisted (ChatGPT Codex)
def main(argv=None):
    """Run one command and return its exit code."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    summary = commands.add_parser("summary", help="Summarize daily bookings")
    summary.add_argument("bookings")
    export = commands.add_parser("export", help="Save a JSON booking report")
    export.add_argument("bookings")
    export.add_argument("output")
    route = commands.add_parser("route", help="Find the shortest van route")
    route.add_argument("start")
    route.add_argument("end")
    route.add_argument("--roads", default="data/roads.csv")

    try:
        args = parser.parse_args(argv)
    except SystemExit as error:
        return error.code

    try:
        if args.command == "route":
            show_route(args.start, args.end, args.roads)
        else:
            hub, rejected = load_bookings(args.bookings)
            if args.command == "summary":
                show_summary(hub, rejected)
            else:
                export_report(hub, rejected, args.output)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1
    except (OSError, ValueError, csv.Error) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
