#!/usr/bin/env python3
"""Recount the scores and the paired comparisons from the files in this repository (no network, no model calls).

    python3 scripts/rescore.py
"""
import csv, json
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PERSONAS = ["morgan", "alex", "riley"]


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


ours = {}
for p in PERSONAS:
    with open(ROOT / "results" / f"{p}.csv") as f:
        ours[p] = {r["test"]: r["passed"] == "True" for r in csv.DictReader(f)}
    assert len(ours[p]) == 200
summary = json.loads((ROOT / "results" / "summary.json").read_text())
total = 0
for p in PERSONAS:
    n = sum(ours[p].values())
    assert n == summary["personas"][p]["passed"], p
    total += n
    print(f"SAWM & Basira  {p:7s} {n}/200")
assert total == summary["passed"]
print(f"SAWM & Basira  total   {total}/600\n")
print(f"{'System':16s} {'passed':>6s} {'Basira only':>11s} {'other only':>10s} {'McNemar p':>10s}")
for f in sorted((ROOT / "comparison").glob("*.json")):
    d = json.loads(f.read_text())
    o = {p: d["passed"][p] for p in PERSONAS}
    n = sum(o[p][t] for p in PERSONAS for t in ours[p])
    b = sum(ours[p][t] and not o[p][t] for p in PERSONAS for t in ours[p])
    c = sum(o[p][t] and not ours[p][t] for p in PERSONAS for t in ours[p])
    print(f"{d['system']:16s} {n:6d} {b:11d} {c:10d} {mcnemar(b, c):10.2g}")
