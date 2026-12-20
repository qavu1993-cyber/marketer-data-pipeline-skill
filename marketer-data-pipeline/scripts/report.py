import csv

DAYS = 4

with open("clean/daily.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

if len(rows) < DAYS * 2:
    raise SystemExit(f"Need {DAYS * 2} days, got {len(rows)}")

before, after = rows[-DAYS * 2:-DAYS], rows[-DAYS:]
total = lambda part: sum(int(r["impressions"]) for r in part)
old, new = total(before), total(after)

print(f"{before[0]['date']} to {before[-1]['date']}: {old}")
print(f"{after[0]['date']} to {after[-1]['date']}: {new}")
print(f"change: {(new - old) / old:+.0%}" if old else "change: no baseline")
