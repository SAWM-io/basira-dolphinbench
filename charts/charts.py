#!/usr/bin/env python3
"""Card for the DolphinBench run (same visual style as the other SAWM & Basira benchmark repos).
Usage: python3 charts.py   -> writes ../assets/dolphinbench-card.png from ../results/summary.json (Google Chrome headless)."""
import json, shutil, subprocess, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ASSETS = ROOT / "assets"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
S = json.loads((ROOT / "results" / "summary.json").read_text())
PERSONAS = ["morgan", "alex", "riley"]

CSS = """<style>
.marque{font-family:"Archivo",sans-serif;font-size:30px;letter-spacing:.42em;fill:#FFF}
.titre{font-family:"Archivo",sans-serif;font-size:40px;font-weight:500;fill:#FFF}
.col{font-family:"JetBrains Mono",monospace;font-size:18px;fill:#CFCFCF;letter-spacing:.04em}
.nom{font-family:"Archivo",sans-serif;font-size:23px;font-weight:500;fill:#E6E6E6}
.nom.moi{font-weight:700;fill:#FFF;font-size:25px}
.sous{font-family:"Archivo",sans-serif;font-size:14px;fill:#8A8A8A}
.val{font-family:"JetBrains Mono",monospace;font-size:19px;fill:#E6E6E6}
.val.moi{fill:#FFF;font-weight:500}
.note{font-family:"JetBrains Mono",monospace;font-size:13px;fill:#8A8A8A}
</style>"""
W, H = 1600, 900
DEFS = ('<defs><linearGradient id="fond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A0A0A"/><stop offset="1" stop-color="#000"/></linearGradient>'
        '<linearGradient id="moi" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A8A8A"/><stop offset="1" stop-color="#F2F2F2"/></linearGradient>'
        '<linearGradient id="eux" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1C1C1C"/><stop offset="1" stop-color="#4A4A4A"/></linearGradient></defs>')


def page(parts):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,300..800&family=JetBrains+Mono:wght@400;500&display=block" rel="stylesheet">'
            + CSS + '<style>html,body{margin:0;background:#000}</style></head><body>' + "\n".join(parts) + "</svg></body></html>")


def card():
    rows = [("SAWM &amp; Basira", "run by SAWM", {p: S["personas"][p]["passed"] for p in PERSONAS}, True)]
    for name, c in S["comparison"].items():
        rows.append((name, "run by past.dev" if name == "past.dev" else "official run, by Mem0", c["personas"], False))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS,
         f'<rect width="{W}" height="{H}" rx="28" fill="url(#fond)"/>',
         '<image href="sawm-flower.svg" x="1330" y="-70" width="330" height="330" opacity=".10"/>',
         '<text x="70" y="96" class="marque">SAWM &amp; BASIRA</text>',
         '<line x1="70" y1="114" x2="384" y2="114" stroke="#FFF" stroke-width="2"/>',
         f'<text x="70" y="186" class="titre">DolphinBench: {S["passed"]} of 600, the top Hermes Agent score</text>']
    cols = [(560, "MORGAN (200)", "morgan", 200), (805, "ALEX (200)", "alex", 200), (1050, "RILEY (200)", "riley", 200), (1295, "TOTAL (600)", None, 600)]
    for x, lab, _, _ in cols:
        o.append(f'<text x="{x}" y="252" class="col">{lab}</text>')
    y0, pitch, bh, bmax = 288, 68, 40, 118
    for i, (name, sub, per, ours) in enumerate(rows):
        yb = y0 + i * pitch
        if ours:
            o.append(f'<rect x="60" y="{yb-6}" width="4" height="{bh+12}" fill="#FFF"/>')
        o.append(f'<text x="78" y="{yb+19}" class="nom{" moi" if ours else ""}">{name}</text>')
        o.append(f'<text x="78" y="{yb+40}" class="sous">{sub}</text>')
        for x, _, p, n in cols:
            v = per[p] if p else sum(per.values())
            w = bmax * v / n
            o.append(f'<rect x="{x}" y="{yb}" width="{w:.1f}" height="{bh}" rx="6" fill="url(#{"moi" if ours else "eux"})"/>')
            o.append(f'<text x="{x+w+10:.1f}" y="{yb+27}" class="val{" moi" if ours else ""}">{100*v/n:.0f}% ({v})</text>')
    p = S["comparison"]["past.dev"]
    notes = [f"Tests passed (share in each column). Hermes Agent 0.21.0, GPT 5.6 Luna at high reasoning, judge GPT 5.6 Sol. Basira: second of two passes (first: {S['first_pass']['passed']}).",
             f"Self-run rows were not verified by DolphinBench. Basira vs past.dev: {p['basira_only']} vs {p['other_only']} tests won alone, p = {p['mcnemar_exact_p']:.2f}, not significant.",
             "Source: github.com/SAWM-io/basira-dolphinbench · official rows: github.com/mem0ai/dolphinbench (commit 81cb6f8)"]
    for k, t in enumerate(notes):
        o.append(f'<text x="70" y="{800 + 24*k}" class="note">{t}</text>')
    return page(o)


def render(html_text, name):
    html = HERE / f"{name}.html"
    html.write_text(html_text, encoding="utf-8")
    profile = Path(tempfile.mkdtemp(prefix=".chrome-profile-", dir=HERE))
    try:
        subprocess.run([CHROME, "--headless=new", f"--user-data-dir={profile}", "--hide-scrollbars", f"--window-size={W},{H}",
                        "--force-device-scale-factor=2", "--virtual-time-budget=15000",
                        f"--screenshot={ASSETS / (name + '.png')}", html.as_uri()], check=True, capture_output=True)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    html.unlink()


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    render(card(), "dolphinbench-card")
    print("wrote dolphinbench-card")
