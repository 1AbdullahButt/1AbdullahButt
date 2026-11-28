"""Refresh the profile README's numbers and latest merged fixes.

Runs daily from .github/workflows/update-readme.yml. It uses only the
standard library and the GitHub search API.
"""

import json
import os
import re
import urllib.parse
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


def main():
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
    lines = ["| Merged | Project | Fix |", "|---|---|---|"]
    for item in latest:
        merged_at = ((item.get("pull_request") or {}).get("merged_at") or item["closed_at"])[:10]
        title = item["title"].replace("|", "\\|").strip()
        lines.append(f"| {merged_at} | [{repo_of(item)}#{item['number']}]({item['html_url']}) | {title} |")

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
    print(stats)


if __name__ == "__main__":
    main()
