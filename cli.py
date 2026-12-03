"""Command processor: reads commands from stdin, prints a JSON array of results.

Commands:
  INSERT <timestamp> <value>
  QUERY <start> <end>
  AVG <start> <end>
  EXTREMES <start> <end>
  EXPORT
"""
import json
import sys

from .engine import TimeSeries


def run(lines):
    series = TimeSeries()
    results = []
    for line in lines:
        parts = line.split()
        if not parts:
            continue
        cmd = parts[0].upper()
        try:
            if cmd == "INSERT":
                series.insert(int(parts[1]), float(parts[2]))
                results.append({"status": "ok"})
            elif cmd == "QUERY":
                results.append({"values": series.query(int(parts[1]), int(parts[2]))})
            elif cmd == "AVG":
                results.append({"avg": series.average(int(parts[1]), int(parts[2]))})
            elif cmd == "EXTREMES":
                lo, hi = series.extremes(int(parts[1]), int(parts[2]))
                results.append({"min": lo, "max": hi})
            elif cmd == "EXPORT":
                results.append(series.export())
            else:
                results.append({"error": f"unknown command: {cmd}"})
        except (IndexError, ValueError):
            results.append({"error": f"invalid arguments: {line.strip()}"})
    return results


def main():
    print(json.dumps(run(sys.stdin.read().splitlines()), separators=(",", ":")))
