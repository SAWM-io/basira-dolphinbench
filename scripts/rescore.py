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


def load(folder, label):
    ours = {}
    summary = json.loads((folder / "summary.json").read_text())
    for p in PERSONAS:
        with open(folder / f"{p}.csv") as f:
            ours[p] = {r["test"]: r["passed"] == "True" for r in csv.DictReader(f)}
        assert len(ours[p]) == 200
        assert sum(ours[p].values()) == summary["personas"][p]["passed"], p
    total = sum(sum(ours[p].values()) for p in PERSONAS)
    assert total == summary["passed"]
    print(f"SAWM & Basira, {label}: " + ", ".join(f"{p} {sum(ours[p].values())}/200" for p in PERSONAS) + f", total {total}/600")
    return ours


first = load(ROOT / "results" / "first-pass", "first pass ")
ours = load(ROOT / "results", "second pass")
b = sum(ours[p][t] and not first[p][t] for p in PERSONAS for t in ours[p])
c = sum(first[p][t] and not ours[p][t] for p in PERSONAS for t in ours[p])
print(f"Second pass against first pass: {b} passed only in the second, {c} only in the first, McNemar p = {mcnemar(b, c):.2g}\n")
print("Second pass against the other systems:")
print(f"{'System':16s} {'passed':>6s} {'Basira only':>11s} {'other only':>10s} {'McNemar p':>10s}")
for f in sorted((ROOT / "comparison").glob("*.json")):
    d = json.loads(f.read_text())
    o = {p: d["passed"][p] for p in PERSONAS}
    n = sum(o[p][t] for p in PERSONAS for t in ours[p])
    b = sum(ours[p][t] and not o[p][t] for p in PERSONAS for t in ours[p])
    c = sum(o[p][t] and not ours[p][t] for p in PERSONAS for t in ours[p])
    print(f"{d['system']:16s} {n:6d} {b:11d} {c:10d} {mcnemar(b, c):10.2g}")
