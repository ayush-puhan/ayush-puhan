#!/usr/bin/env python3
"""Renders assets/activity.svg from the last year of GitHub contributions.

Runs daily in .github/workflows/activity.yml. Needs GH_TOKEN and GH_LOGIN.
`python tools/activity.py --demo outdir` renders sample data for previews.
"""
import json, os, random, sys, urllib.request
from datetime import date, timedelta
from pathlib import Path
import design
from design import *

QUERY = """query($login:String!){user(login:$login){
  contributionsCollection{contributionCalendar{totalContributions
    weeks{contributionDays{date contributionCount}}}}}}"""

RAMP = ["#1A1A1E", "#4A2214", "#8A3415", "#C9461A", ACCENT]


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]
    return cal["totalContributions"], weeks


def demo():
    random.seed(4)
    end = date(2026, 12, 13)
    start = end - timedelta(days=end.weekday() + 1 + 52 * 7)
    weeks, d = [], start
    while d <= end:
        wk = []
        for _ in range(7):
            if d <= end:
                busy = random.random() < 0.55
                wk.append((d.isoformat(), random.choice([1, 2, 3, 5, 8, 13]) if busy else 0))
            d += timedelta(days=1)
        weeks.append(wk)
    return sum(c for w in weeks for _, c in w), weeks


def streaks(days):
    longest = run = 0
    for _, c in days:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    rev = list(reversed(days))
    if rev and rev[0][1] == 0:  # today not counted yet
        rev = rev[1:]
    for _, c in rev:
        if not c:
            break
        current += 1
    return current, longest


def render(total, weeks):
    days = [d for w in weeks for d in w]
    current, longest = streaks(days)
    active = sum(1 for _, c in days if c)
    best = max((c for _, c in days), default=0)
    nz = sorted(c for _, c in days if c)
    cuts = [nz[int(len(nz) * q)] for q in (.25, .5, .75)] if nz else [1, 2, 3]

    def level(c):
        if not c:
            return 0
        return 1 + sum(c > t for t in cuts)

    s = Svg(1280, 500, f"GitHub activity: {total} contributions in the last year")
    s.css.append(".col{animation:pop .4s ease-out both}@keyframes pop{from{opacity:0}to{opacity:1}}")
    s.add(f'<rect width="1280" height="500" fill="{INK}"/>')
    section_head(s, "04", "Activity", "LAST 12 MONTHS  ·  UPDATED DAILY")

    stats = [(f"{total:,}", "CONTRIBUTIONS"), (str(active), "ACTIVE DAYS"),
             (f"{current}", "CURRENT STREAK"), (f"{longest}", "LONGEST STREAK")]
    for i, (v, lab) in enumerate(stats):
        x = 64 + i * 288
        s.text(x, 150, lab, MONO, 11, DIM, tracking=2)
        s.text(x, 204, v, SG7, 52, ACCENT if i == 0 else PAPER, tracking=-1.5)
        if i >= 2:
            s.text(x + width(v, SG7, 52, -1.5) + 10, 204, "days", SG5, 18, SUB)

    n = len(weeks)
    top, step = 272, (1152 + 4.5) / n
    cell = round(step - 4.5, 2)
    x0 = 64
    last_month = None
    for wi, wk in enumerate(weeks):
        x = x0 + wi * step
        m = date.fromisoformat(wk[0][0]).strftime("%b").upper()
        if m != last_month and wi < n - 2:
            if last_month is not None or date.fromisoformat(wk[0][0]).day <= 7:
                s.text(x, top - 12, m, MONO, 10, DIM, tracking=1.5)
            last_month = m
        cells = []
        for d, c in wk:
            wd = (date.fromisoformat(d).weekday() + 1) % 7  # Sunday first, like GitHub
            cells.append(f'<rect x="{x:.2f}" y="{top + wd*step:.2f}" width="{cell}" height="{cell}" fill="{RAMP[level(c)]}"/>')
        s.add(f'<g class="col" style="animation-delay:{wi*.012:.3f}s">' + "".join(cells) + "</g>")
    y = top + 7 * step + 34
    s.text(64, y, f"BEST DAY  {best}", MONO, 11, DIM, tracking=1.5)
    lx = 1216 - 5 * 22 - 44
    s.text(lx - 10, y, "LESS", MONO, 11, DIM, anchor="end", tracking=1.5)
    for k, col in enumerate(RAMP):
        s.add(f'<rect x="{lx + k*22}" y="{y-12}" width="14" height="14" fill="{col}"/>')
    s.text(1216, y, "MORE", MONO, 11, DIM, anchor="end", tracking=1.5)
    return s.save("activity.svg")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        design.OUT = Path(args[0])
    if "--demo" in sys.argv:
        total, weeks = demo()
    else:
        total, weeks = fetch(os.environ["GH_LOGIN"], os.environ["GH_TOKEN"])
    print(render(total, weeks))
