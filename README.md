# Time Series Analytics Engine

Python engine for chronological data: ingestion, ordered storage, range queries,
statistical aggregates (average, min, max) and JSON export.
Built during the AICTE–EduSkills Virtual Internship (Python Full Stack Development).

## Features
- Ordered storage via binary search (out-of-order inserts handled)
- O(log n) range boundaries, inclusive `[start, end]`
- Average, min, max; safe on empty ranges
- JSON export with count
- Standard library only

## Usage
```bash
printf 'INSERT 10 1.5\nINSERT 5 2.5\nQUERY 0 10\nAVG 0 10\nEXTREMES 0 10\nEXPORT\n' | python -m tsengine
```
Output:
```json
[{"status":"ok"},{"status":"ok"},{"values":[2.5,1.5]},{"avg":2.0},{"min":1.5,"max":2.5},{"data":[{"t":5,"v":2.5},{"t":10,"v":1.5}],"count":2}]
```

| Command | Result |
|---|---|
| `INSERT <ts> <value>` | `{"status":"ok"}` |
| `QUERY <start> <end>` | `{"values":[...]}` |
| `AVG <start> <end>` | `{"avg":x}` (0.0 if empty) |
| `EXTREMES <start> <end>` | `{"min":x,"max":y}` (null if empty) |
| `EXPORT` | `{"data":[...],"count":n}` |

## Library use
```python
from tsengine import TimeSeries
ts = TimeSeries(); ts.insert(1, 4.0); print(ts.average(0, 10))
```

## Tests
```bash
python -m unittest discover tests
```

## Future scope
Trend/seasonality analysis, database backends, API/GUI.
