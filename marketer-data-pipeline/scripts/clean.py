import csv
from datetime import date
from pathlib import Path

source = sorted(Path("raw").iterdir())[-1] / "daily.csv"
rows, bad, seen = [], [], set()

with open(source, encoding="utf-8-sig", newline="") as f:
    for n, row in enumerate(csv.DictReader(f), start=2):
        try:
            day = date.fromisoformat(row["date"].strip()).isoformat()
            clicks = int(row["clicks"].replace(",", ""))
            impressions = int(row["impressions"].replace(",", ""))
        except (ValueError, KeyError, AttributeError) as err:
            bad.append(f"line {n}: {err!r}")
            continue
        if day in seen:
            bad.append(f"line {n}: duplicate date {day}")
            continue
        seen.add(day)
        rows.append((day, clicks, impressions))

Path("clean").mkdir(exist_ok=True)
with open("clean/daily.csv", "w", encoding="utf-8", newline="") as f:
    out = csv.writer(f)
    out.writerow(["date", "clicks", "impressions"])
    out.writerows(sorted(rows))

print(f"{source}: kept {len(rows)}, rejected {len(bad)}")
print("\n".join(bad))
