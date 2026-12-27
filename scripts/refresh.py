#!/usr/bin/env python3
"""Refresh the fix table and the two counts in this profile's README.md.

Searches for merged pull requests authored by drakeo338, drops any opened in a
repo drakeo338 owns, fetches each remaining repo's star count, and rewrites the
table between the <!-- merged:start --> / <!-- merged:end --> markers, sorted
by star count descending. The counts in "N projects have accepted at least one"
and "All N accepted fixes in M projects" are updated to match.

The text of a row is the plain English sentence written for the portfolio
(younesberiane/younesberiane.github.io, assets/fixes.json). A copy is kept in
data/plain.json, so the table stays complete when that file cannot be read.
Without such a sentence the row shows the title in data/fixes.json, keyed
"owner/repo#N": an existing entry is left alone, a new PR gets one derived from
its own title. The portfolio reads its list of PRs from data/fixes.json.

GitHub search sometimes leaves out a merged PR, so every PR in data/fixes.json
that the search did not return is also read directly (GET
/repos/{owner}/{repo}/pulls/{n}) and kept if it was merged. One that is gone
(404) stays out, and one whose repo was renamed is counted once, under the new
name. data/merge_dates.json holds the merge time of every PR in the table.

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

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
FIXES = ROOT / "data" / "fixes.json"
PLAIN = ROOT / "data" / "plain.json"
MERGE_DATES = ROOT / "data" / "merge_dates.json"

OWNER = "drakeo338"
API = "https://api.github.com"
SENTENCES = "https://raw.githubusercontent.com/younesberiane/younesberiane.github.io/main/assets/fixes.json"
MARK_START = "<!-- merged:start -->"
MARK_END = "<!-- merged:end -->"

TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

CONVENTIONAL_TYPES = (
    r"(?:fix|feat|feature|chore|docs?|refactor|perf|test|tests|build|ci|"
    r"style|revert|improvement)"
)
PREFIX_RE = re.compile(rf"^{CONVENTIONAL_TYPES}(\([^)]*\))?!?:\s*", re.IGNORECASE)
PR_URL_RE = re.compile(r"^https://github\.com/([^/]+)/([^/]+)/pull/(\d+)$")
TABLE_RE = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), re.S)
PROJECTS_RE = re.compile(r"\d+ projects have accepted at least one")
ALL_RE = re.compile(r"All \d+ accepted fixes in \d+ projects")


def write(path, text):
    """UTF-8 with LF line ends, as on the Linux runner; an unchanged file is left alone."""
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(path, data):
    write(path, json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n")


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


def plain_sentences():
    """The portfolio's English sentences, keyed "owner/repo#N"; the copy in data/ when it cannot be read."""
    plain = load(PLAIN)
    try:
        with urllib.request.urlopen(SENTENCES, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        plain.update({k: v[1] for k, v in data.items() if isinstance(v, list) and len(v) > 1 and v[1]})
    except (OSError, ValueError) as e:  # URLError and timeouts are OSErrors
        print(f"warning: using data/plain.json, the portfolio's sentences could not be read: {e}", file=sys.stderr)
    return plain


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


def build_table(rows):
    lines = ["| Project | Stars | What it fixes |", "|---|--:|---|"]
    for r in rows:
        full = f"{r['owner']}/{r['repo']}"
        link = f"https://github.com/{full}/pull/{r['num']}"
        text = " ".join(r["text"].split()).replace("|", "\\|")
        lines.append(f"| [{full} #{r['num']}]({link}) | {format_stars(r['stars'])} | {text} |")
    return "\n".join(lines) + "\n"


def once(pattern, new, text):
    """Replace the one place where pattern stands. A README without it is a mistake, not a case to guess at."""
    text, n = pattern.subn(lambda _m: new, text)
    if n != 1:
        raise RuntimeError(f"README.md: expected {pattern.pattern!r} once, found it {n} times")
    return text


def main(argv):
    dry_run = "--dry-run" in argv

    if not TOKEN:
        print("warning: no GITHUB_TOKEN/GH_TOKEN set; using unauthenticated, rate-limited requests", file=sys.stderr)

    fixes = load(FIXES)
    plain = plain_sentences()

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
            star_cache[full] = api_get(f"/repos/{full}").get("stargazers_count", 0)
        if key not in fixes:
            fixes[key] = strip_conventional_prefix(it.get("title", "")) or it.get("title", "")
        merged_at = (it.get("pull_request") or {}).get("merged_at") or it.get("closed_at")
        if not merged_at:
            raise RuntimeError(f"no merge time for {key}")
        rows_by_key[key] = {"owner": owner, "repo": repo, "num": num, "stars": star_cache[full],
                            "text": plain.get(key) or fixes[key], "merged_at": merged_at}

    if not rows_by_key:
        raise RuntimeError("GitHub returned no merged PR: the README is left as it is")

    rows = sorted(
        rows_by_key.values(),
        key=lambda r: (-r["stars"], r["owner"].lower(), r["repo"].lower(), r["num"]),
    )
    merged_count = len(rows)
    project_count = len({f"{r['owner']}/{r['repo']}" for r in rows})

    text = README.read_text(encoding="utf-8")
    text = once(TABLE_RE, f"{MARK_START}\n{build_table(rows)}{MARK_END}", text)
    text = once(PROJECTS_RE, f"{project_count} projects have accepted at least one", text)
    text = once(ALL_RE, f"All {merged_count} accepted fixes in {project_count} projects", text)

    if dry_run:
        print(text)
    else:
        save(FIXES, fixes)
        save(PLAIN, plain)
        save(MERGE_DATES, {f"{r['owner']}/{r['repo']}#{r['num']}": r["merged_at"] for r in rows})
        write(README, text)
    without = sorted(k for k in rows_by_key if k not in plain)
    print(f"merged_count={merged_count} project_count={project_count} without a plain sentence: {without or 'none'}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
