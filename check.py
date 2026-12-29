"""Check all published totals and the offline viewer using Python 3."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "quarters.json").read_text())
html = (root / "index.html").read_text(encoding="utf-8")
embedded = html.split('id="data">')[1].split('</script>')[0]
assert json.loads(embedded) == data
assert set(data) == {"All states", "Maharashtra", "Madhya Pradesh", "Other states"}
annual = {"sales": 437771, "profit": 36963, "orders": 500, "units": 5615}
for rows in data.values():
    assert len(rows) == 4
    for row in rows:
        assert set(row) == set(annual)
        assert all(type(n) is int for n in row.values())
        assert row["orders"] >= 19 and row["units"] >= row["orders"]
for k, expected in annual.items():
    assert sum(row[k] for row in data["All states"]) == expected
    for q, row in enumerate(data["All states"]):
        assert row[k] == sum(data[g][q][k] for g in data if g != "All states")
assert data["Maharashtra"][3] == dict(sales=31431, profit=2387, orders=28, units=339)
print("All annual and quarterly checks passed. Viewer data matches the JSON.")
