"""Core time series engine: ordered storage, range queries, aggregates, export."""
from bisect import bisect_left, bisect_right, insort


class TimeSeries:
    """Stores (timestamp, value) points in chronological order."""

    def __init__(self):
        self._ts = []
        self._vals = []

    def __len__(self):
        return len(self._ts)

    def insert(self, ts, value):
        # bisect_right keeps equal timestamps in insertion order
        i = bisect_right(self._ts, ts)
        self._ts.insert(i, ts)
        self._vals.insert(i, value)

    def _slice(self, start, end):
        lo = bisect_left(self._ts, start)
        hi = bisect_right(self._ts, end)
        return lo, hi

    def query(self, start, end):
        lo, hi = self._slice(start, end)
        return self._vals[lo:hi]

    def average(self, start, end):
        vals = self.query(start, end)
        return sum(vals) / len(vals) if vals else 0.0

    def extremes(self, start, end):
        vals = self.query(start, end)
        if not vals:
            return None, None
        return min(vals), max(vals)

    def export(self):
        data = [{"t": t, "v": v} for t, v in zip(self._ts, self._vals)]
        return {"data": data, "count": len(data)}
