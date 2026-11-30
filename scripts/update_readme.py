"""Refresh the profile README's numbers and latest merged fixes.

Runs daily from .github/workflows/update-readme.yml. It uses only the
standard library and the GitHub search API.
"""

import json
import os
import re
import urllib.parse
from datetime import datetime, timezone
import urllib.request
from pathlib import Path

USER = "1AbdullahButt"
# Merged PRs in other people's projects only: leave out my own repos and my test org.
MERGED_QUERY = f"author:{USER} is:pr is:merged -user:{USER} -user:abdullahbutt-labs"
REVIEWS_QUERY = f"reviewed-by:{USER} is:pr -author:{USER} -user:{USER} -user:abdullahbutt-labs"
LATEST_COUNT = 10

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
STATS = ROOT / "assets" / "stats.svg"
# The same numbers as data, for the personal website to read when it builds.
STATS_JSON = ROOT / "assets" / "stats.json"


def search(query, page=1, per_page=100):
    params = urllib.parse.urlencode({"q": query, "per_page": per_page, "page": page})
    request = urllib.request.Request(f"https://api.github.com/search/issues?{params}")
    request.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def merged_prs():
    items, page = [], 1
    while True:
        result = search(MERGED_QUERY, page)
        items.extend(result["items"])
        if len(items) >= result["total_count"] or not result["items"] or page == 10:
            return items
        page += 1


def repo_of(item):
    return item["repository_url"].split("/repos/", 1)[1]


def at_least(count):
    """200+ style: round down to a friendly number so the figure never overstates."""
    if count < 100:
        return str(count)
    return f"{count // 50 * 50}+"


def replace_svg_text(svg, element_id, value):
    pattern = rf'(<text id="{element_id}"[^>]*>)[^<]*(</text>)'
    new_svg, n = re.subn(pattern, rf"\g<1>{value}\g<2>", svg)
    if n != 1:
        raise SystemExit(f"stats.svg: expected one <text id={element_id!r}>")
    return new_svg


def contribution_days(weeks=12):
    """Daily contribution counts for the last `weeks` weeks, oldest first."""
    query = (
        '{ user(login: "%s") { contributionsCollection { contributionCalendar '
        "{ weeks { contributionDays { date contributionCount } } } } } }" % USER
    )
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode(),
        method="POST",
    )
    request.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    return days[-weeks * 7 :]


def activity_svg(days):
    width, height = 900, 220
    left, right, top, bottom = 40, 20, 46, 34
    plot_w, plot_h = width - left - right, height - top - bottom
    counts = [day["contributionCount"] for day in days]
    peak = max(max(counts), 1)
    step = plot_w / (len(counts) - 1)
    points = [
        (left + i * step, top + plot_h - count / peak * plot_h) for i, count in enumerate(counts)
    ]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    area = f"{left},{top + plot_h} {line} {left + plot_w},{top + plot_h}"
    total = sum(counts)
    first = days[0]["date"]
    last = days[-1]["date"]
    dots = "".join(
        f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="3" style="animation-delay:{0.6 + i * 0.012:.2f}s"/>'
        for i, (x, y) in enumerate(points)
        if counts[i] == peak
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{total} contributions in the last 12 weeks, from {first} to {last}">
  <style>
    text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif}}
    .card{{fill:#f6f8fa;stroke:#d1d9e0}}.t{{fill:#1f2328}}.m{{fill:#59636e}}.grid{{stroke:#d1d9e0}}
    .line{{stroke:#0969da}}.area{{fill:#0969da;opacity:.12}}.dot{{fill:#0969da}}
    @media (prefers-color-scheme:dark){{.card{{fill:#151b23;stroke:#3d444d}}.t{{fill:#f0f6fc}}.m{{fill:#9198a1}}.grid{{stroke:#3d444d}}.line{{stroke:#4493f8}}.area{{fill:#4493f8;opacity:.18}}.dot{{fill:#4493f8}}}}
    .line{{stroke-dasharray:4000;stroke-dashoffset:4000;animation:draw 2.2s cubic-bezier(.4,0,.2,1) .2s forwards}}
    @keyframes draw{{to{{stroke-dashoffset:0}}}}
    .area{{opacity:0;animation:fade 1s ease 1.4s forwards}}
    @keyframes fade{{to{{opacity:.15}}}}
    .dot{{opacity:0;animation:pop .4s ease forwards}}
    @keyframes pop{{to{{opacity:1}}}}
  </style>
  <rect class="card" x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14"/>
  <text class="t" x="{left}" y="30" font-size="17" font-weight="600">{total} contributions in the last 12 weeks</text>
  <text class="m" x="{width - right}" y="30" font-size="13" text-anchor="end">updated daily</text>
  <line class="grid" x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke-width="1"/>
  <line class="grid" x1="{left}" y1="{top}" x2="{left + plot_w}" y2="{top}" stroke-width="1" stroke-dasharray="3 5"/>
  <text class="m" x="{left - 8}" y="{top + 4}" font-size="11" text-anchor="end">{peak}</text>
  <text class="m" x="{left - 8}" y="{top + plot_h + 4}" font-size="11" text-anchor="end">0</text>
  <polygon class="area" points="{area}"/>
  <polyline class="line" points="{line}" fill="none" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  {dots}
  <text class="m" x="{left}" y="{height - 12}" font-size="12">{first}</text>
  <text class="m" x="{left + plot_w}" y="{height - 12}" font-size="12" text-anchor="end">{last}</text>
</svg>
"""


def main():
    days = contribution_days()
    (ROOT / "assets" / "activity.svg").write_text(activity_svg(days), encoding="utf-8", newline="\n")

    prs = merged_prs()
    if not prs:
        raise SystemExit("search returned no merged PRs; leaving the README alone")

    projects = len({repo_of(item) for item in prs})
    microsoft = sum(1 for item in prs if repo_of(item).lower().startswith("microsoft/"))
    reviews = search(REVIEWS_QUERY, per_page=1)["total_count"]

    stats = {
        "prs": str(len(prs)),
        "projects": str(projects),
        "reviews": at_least(reviews),
        "microsoft": str(microsoft),
    }

    svg = STATS.read_text(encoding="utf-8")
    for element_id, value in stats.items():
        svg = replace_svg_text(svg, element_id, value)
    svg = re.sub(
        r'aria-label="[^"]*"',
        f'aria-label="{stats["prs"]} fixes merged upstream, {stats["projects"]} open-source projects, '
        f'{stats["reviews"]} code reviews given, {stats["microsoft"]} merged at Microsoft"',
        svg,
        count=1,
    )
    STATS.write_text(svg, encoding="utf-8", newline="\n")

    latest = sorted(
        prs,
        key=lambda item: (item.get("pull_request") or {}).get("merged_at") or item["closed_at"],
        reverse=True,
    )[:LATEST_COUNT]
    latest_merged = [
        {
            "merged_at": ((item.get("pull_request") or {}).get("merged_at") or item["closed_at"])[:10],
            "repo": repo_of(item),
            "number": item["number"],
            "title": item["title"].strip(),
            "url": item["html_url"],
        }
        for item in latest
    ]
    lines = ["| Merged | Project | Fix |", "|---|---|---|"]
    for pr in latest_merged:
        title = pr["title"].replace("|", "\\|")
        lines.append(f"| {pr['merged_at']} | [{pr['repo']}#{pr['number']}]({pr['url']}) | {title} |")

    readme = README.read_text(encoding="utf-8")
    readme, n = re.subn(
        r"(<!-- latest-merged:start -->\n).*?(<!-- latest-merged:end -->)",
        lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2),
        readme,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit("README.md: latest-merged markers not found")
    readme = re.sub(
        r'(<img src="assets/stats\.svg" width="100%" alt=")[^"]*(")',
        rf'\g<1>{stats["prs"]} fixes merged upstream, {stats["projects"]} open-source projects, '
        rf'{stats["reviews"]} code reviews given, {stats["microsoft"]} merged at Microsoft\g<2>',
        readme,
        count=1,
    )
    README.write_text(readme, encoding="utf-8", newline="\n")

    data = {
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "merged_prs": len(prs),
        "projects": projects,
        "reviews": stats["reviews"],
        "reviews_count": reviews,
        "microsoft": microsoft,
        "latest_merged": latest_merged,
        "contributions": {
            "total": sum(day["contributionCount"] for day in days),
            "days": [{"date": day["date"], "count": day["contributionCount"]} for day in days],
        },
    }
    STATS_JSON.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(stats)


if __name__ == "__main__":
    main()
