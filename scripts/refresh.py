#!/usr/bin/env python3
"""Refresh the "Merged upstream" table and the fix counts in this profile.

Searches for merged pull requests authored by drakeo338, drops any PR opened
in a repo drakeo338 owns, fetches each remaining repo's star count, and
regenerates the "Merged upstream" table in README.md between the
<!-- merged:start --> / <!-- merged:end --> markers, sorted by star count
descending.

The hand-written "Fix" column text for each PR lives in data/fixes.json,
keyed "owner/repo#N". An existing entry is left alone. A PR that is not in
the file yet gets an initial fix text derived from its own title (any
conventional-commit prefix such as "fix(engine): " is stripped and the first
letter is capitalised), and that entry is written back to data/fixes.json so
it can be hand-edited afterwards.

GitHub search sometimes leaves out a merged PR, so every PR in data/fixes.json
that the search did not return is also read directly (GET
/repos/{owner}/{repo}/pulls/{n}) and kept if it was merged. One that is gone
(404) stays out, and one whose repo was renamed is counted once, under the new
name.

The fix counts embedded in README.md's image alt text and in every SVG under
assets/ ("N open-source fixes merged into M projects", "M projects (N PRs)",
and the tile numbers marked class="n-prs" / class="n-projects") are updated
to match. scripts/build_assets.py regenerates those SVGs from scratch.

The merge time of every PR in the table is written to data/merge_dates.json
(keyed "owner/repo#N", rewritten in full on each run), and the all-time
running-total chart (assets/chart-*.svg) and its alt text in README.md are
redrawn from it with build_assets.write_charts().

Usage:
    GH_TOKEN=... python3 scripts/refresh.py [--dry-run]

Reads a token from the GITHUB_TOKEN or GH_TOKEN environment variable. Public
data is reachable without one, just at a much lower rate limit, so a missing
token is a warning, not a hard failure.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True  # no scripts/__pycache__ for the workflow's `git add -A` to pick up
import build_assets  # noqa: E402  (same folder: draws the running-total chart)

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
FIXES = ROOT / "data" / "fixes.json"
MERGE_DATES = build_assets.DATES  # data/merge_dates.json
ASSETS = ROOT / "assets"  # every SVG in here gets its counts rewritten

OWNER = "drakeo338"
API = "https://api.github.com"
MARK_START = "<!-- merged:start -->"
MARK_END = "<!-- merged:end -->"

TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

CONVENTIONAL_TYPES = (
    r"(?:fix|feat|feature|chore|docs?|refactor|perf|test|tests|build|ci|"
    r"style|revert|improvement)"
)
PREFIX_RE = re.compile(rf"^{CONVENTIONAL_TYPES}(\([^)]*\))?!?:\s*", re.IGNORECASE)
COUNT_RE = re.compile(r"\d+ open-source fixes merged into \d+ projects")
PROJECTS_PRS_RE = re.compile(r"\d+ projects \(\d+ PRs\)")
N_PRS_RE = re.compile(r'(class="n-prs">)\d+(<)')
N_PROJECTS_RE = re.compile(r'(class="n-projects">)\d+(<)')
PR_URL_RE = re.compile(r"^https://github\.com/([^/]+)/([^/]+)/pull/(\d+)$")
README_ROW_RE = re.compile(
    r"^\|\s*\[([^/\]]+)/([^\]#]+?)\s*#(\d+)\]\([^)]*\)\s*\|\s*[^|]+\|\s*(.+?)\s*\|\s*$"
)
TABLE_BLOCK_RE = re.compile(
    r"(### Merged upstream\n\n)(\|.*\|\n)(\|[-: |]+\|\n)((?:\|.*\|\n?)*)"
)


def api_get(path, params=None):
    url = f"{API}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "drakeo338-profile-refresh",
            **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
        },
    )
    backoff = 2.0
    last_err = None
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (403, 429, 502, 503) and attempt < 5:
                time.sleep(backoff)
                backoff *= 2
                continue
            raise
    raise RuntimeError(f"GET {path} failed after retries") from last_err


def search_merged_prs(login):
    """Return every merged PR authored by login, across all repos."""
    items = []
    page = 1
    while page <= 10:  # the search API caps results at 1000 (10 x 100)
        data = api_get(
            "/search/issues",
            {"q": f"is:pr is:merged author:{login}", "per_page": 100, "page": page},
        )
        batch = data.get("items", [])
        items.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return items


def parse_pr_url(html_url):
    m = PR_URL_RE.match(html_url or "")
    if not m:
        return None
    owner, repo, num = m.groups()
    return owner, repo, int(num)


def missed_by_search(items, fixes):
    """Merged PRs in data/fixes.json that the search did not return, shaped like search results.

    GitHub search sometimes stops returning a merged PR (on 7 Dec 2026 it dropped both
    debpalash/VoiceStudio PRs), so each data/fixes.json key the search did not return is read
    directly. A PR that is gone (404) or not merged stays out. A renamed repo answers under its new
    name, which the search has usually returned already, so that PR is not counted twice; if it
    has not, the hand-written fix text is copied to the new key.
    """
    seen = set()
    for it in items:
        parsed = parse_pr_url(it.get("html_url"))
        if parsed:
            seen.add("{}/{}#{}".format(*parsed).lower())
    found = []
    for key in sorted(fixes):
        if key.lower() in seen:
            continue
        full, num = key.rsplit("#", 1)
        try:
            pr = api_get(f"/repos/{full}/pulls/{num}")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410, 451):  # deleted, made private or blocked
                continue
            raise
        parsed = parse_pr_url(pr.get("html_url"))
        if not parsed or not pr.get("merged_at"):
            continue
        now = "{}/{}#{}".format(*parsed)
        if now.lower() in seen:
            continue
        seen.add(now.lower())
        fixes.setdefault(now, fixes[key])
        found.append({"html_url": pr["html_url"], "title": pr.get("title", ""), "closed_at": pr.get("closed_at"),
                      "pull_request": {"merged_at": pr["merged_at"]}})
    return found


def format_stars(n):
    if n >= 1000:
        v = n / 1000.0
        s = f"{v:.1f}"
        if s.endswith(".0"):
            s = s[:-2]
        return f"{s}k"
    return str(n)


def strip_conventional_prefix(title):
    title = (title or "").strip()
    stripped = PREFIX_RE.sub("", title, count=1).strip()
    if stripped:
        title = stripped
    if title:
        title = title[0].upper() + title[1:]
    return title


def load_fixes():
    if FIXES.exists():
        return json.loads(FIXES.read_text(encoding="utf-8"))
    return {}


def save_fixes(fixes):
    FIXES.parent.mkdir(parents=True, exist_ok=True)
    build_assets.write(FIXES, json.dumps(fixes, indent=2, sort_keys=True) + "\n")


def save_merge_dates(rows):
    """Merge time of every PR in the table, the data the running-total chart is drawn from."""
    dates = {f"{r['owner']}/{r['repo']}#{r['num']}": r["merged_at"] for r in rows}
    build_assets.write(MERGE_DATES, json.dumps(dates, indent=2, sort_keys=True) + "\n")


def seed_fixes_from_readme(fixes):
    """First run only: pick up the hand-written fix text already in README.md."""
    if not README.exists():
        return fixes
    for line in README.read_text(encoding="utf-8").splitlines():
        m = README_ROW_RE.match(line.strip())
        if not m:
            continue
        owner, repo, num, fix = m.groups()
        key = f"{owner}/{repo.strip()}#{num}"
        if key not in fixes:
            fixes[key] = fix.strip()
    return fixes


def build_table(rows):
    lines = ["| Project | Stars | Fix |", "|---|--:|---|"]
    for r in rows:
        full = f"{r['owner']}/{r['repo']}"
        link = f"https://github.com/{full}/pull/{r['num']}"
        lines.append(f"| [{full} #{r['num']}]({link}) | {format_stars(r['stars'])} | {r['fix']} |")
    return "\n".join(lines) + "\n"


def replace_between_markers(text, table_body):
    block = f"{MARK_START}\n{table_body}{MARK_END}"
    marker_re = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), re.S)
    if marker_re.search(text):
        return marker_re.sub(lambda _m: block, text, count=1)

    if TABLE_BLOCK_RE.search(text):
        return TABLE_BLOCK_RE.sub(lambda m: m.group(1) + block + "\n", text, count=1)

    # Neither markers nor an existing table: append a new section.
    sep = "" if text.endswith("\n\n") else ("\n" if text.endswith("\n") else "\n\n")
    return text + f"{sep}### Merged upstream\n\n{block}\n"


def update_counts(text, merged_count, project_count):
    text = COUNT_RE.sub(f"{merged_count} open-source fixes merged into {project_count} projects", text)
    text = PROJECTS_PRS_RE.sub(f"{project_count} projects ({merged_count} PRs)", text)
    text = N_PRS_RE.sub(lambda m: f"{m.group(1)}{merged_count}{m.group(2)}", text)
    text = N_PROJECTS_RE.sub(lambda m: f"{m.group(1)}{project_count}{m.group(2)}", text)
    return text


def main(argv):
    dry_run = "--dry-run" in argv

    if not TOKEN:
        print("warning: no GITHUB_TOKEN/GH_TOKEN set; using unauthenticated, rate-limited requests", file=sys.stderr)

    first_run = not FIXES.exists()
    fixes = load_fixes()
    if first_run:
        fixes = seed_fixes_from_readme(fixes)

    items = search_merged_prs(OWNER)
    items += missed_by_search(items, fixes)

    rows_by_key = {}
    star_cache = {}
    for it in items:
        parsed = parse_pr_url(it.get("html_url"))
        if not parsed:
            continue
        owner, repo, num = parsed
        if owner.lower() == OWNER.lower():
            continue  # drop PRs in repos drakeo338 owns
        full = f"{owner}/{repo}"
        key = f"{full}#{num}"
        if full not in star_cache:
            repo_data = api_get(f"/repos/{full}")
            star_cache[full] = repo_data.get("stargazers_count", 0)
        stars = star_cache[full]
        if key in fixes:
            fix = fixes[key]
        else:
            fix = strip_conventional_prefix(it.get("title", "")) or it.get("title", "")
            fixes[key] = fix
        merged_at = (it.get("pull_request") or {}).get("merged_at") or it.get("closed_at")
        if not merged_at:
            raise RuntimeError(f"no merge time for {key}")
        rows_by_key[key] = {"owner": owner, "repo": repo, "num": num, "stars": stars, "fix": fix,
                            "merged_at": merged_at}

    rows = sorted(
        rows_by_key.values(),
        key=lambda r: (-r["stars"], r["owner"].lower(), r["repo"].lower(), r["num"]),
    )

    merged_count = len(rows)
    project_count = len({f"{r['owner']}/{r['repo']}" for r in rows})
    table_body = build_table(rows)

    if dry_run:
        print(table_body)
        print(f"merged_count={merged_count} project_count={project_count}")
        return 0

    save_fixes(fixes)
    save_merge_dates(rows)

    text = README.read_text(encoding="utf-8")
    text = replace_between_markers(text, table_body)
    text = update_counts(text, merged_count, project_count)
    build_assets.write(README, text)

    for path in sorted(ASSETS.glob("*.svg")):
        svg = path.read_text(encoding="utf-8")
        build_assets.write(path, update_counts(svg, merged_count, project_count))

    chart = build_assets.write_charts()  # after the README write: it sets the chart's alt text there
    print(f"merged_count={merged_count} project_count={project_count}")
    print(f"chart: {chart['label']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
