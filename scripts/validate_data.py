from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "paired_scores.csv"

with DATA.open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

valid = [row for row in rows if row["v6_score"].isdigit() and row["v7_score"].isdigit()]
na = [row for row in rows if row["v6_score"] == "N/A" and row["v7_score"] == "N/A"]
main = [row for row in valid if row["test_type"] == "主测"]
aux = [row for row in valid if row["test_type"] == "辅助"]

def passed(row: dict[str, str], score_key: str) -> bool:
    threshold = 4 if row["test_type"] == "主测" else (3 if row["dimension"].startswith(("D1 ", "D3 ", "D5 ")) else 4)
    return int(row[score_key]) >= threshold

def changes(group: list[dict[str, str]]) -> Counter[str]:
    return Counter("提高" if int(r["v7_score"]) > int(r["v6_score"]) else "下降" if int(r["v7_score"]) < int(r["v6_score"]) else "持平" for r in group)

assert len({(row["case_id"], row["dimension"]) for row in rows}) == len(rows)
assert {row["case_id"] for row in main} == {f"R{index:02d}" for index in range(1, 11)}
assert len(main) == 10 and len(aux) == 37
for row in valid:
    assert 1 <= int(row["v6_score"]) <= 5
    assert 1 <= int(row["v7_score"]) <= 5
    assert int(row["delta"]) == int(row["v7_score"]) - int(row["v6_score"])
    expected_status = "双通过" if passed(row, "v6_score") else "未通过→通过"
    assert passed(row, "v7_score") and row["status"] == expected_status
assert len(rows) == 55, f"Expected 55 recorded rows, found {len(rows)}"
assert len(valid) == 47 and len(na) == 8
assert (sum(passed(r, "v6_score") for r in main), sum(passed(r, "v7_score") for r in main)) == (9, 10)
assert (sum(passed(r, "v6_score") for r in aux), sum(passed(r, "v7_score") for r in aux)) == (35, 37)
assert changes(valid) == {"提高": 13, "持平": 33, "下降": 1}
print("PASS: 55 rows = 47 numeric pairs + 8 N/A")
print("PASS: main pass 9/10 -> 10/10; auxiliary pass 35/37 -> 37/37")
print("PASS: score changes 13 improved, 33 unchanged, 1 declined")
