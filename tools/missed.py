"""Missed-post alert: list queued videos whose day has passed without a line in posted.txt.

    python3 tools/missed.py                 # print missed slugs (last 7 days), exit 0
    python3 tools/missed.py --days 30       # look further back
    python3 tools/missed.py --issue         # also open one GitHub issue per missed slug (label "missed-post")

A video only ever posts on its own date (tools/next.py), so a late or dropped GitHub schedule, a failed
check or a failed upload means it never goes out, and nothing said so until someone looked at the grid.
The daily insights and quote workflows run this with --issue: GitHub emails the repo owner when the issue
opens, so a miss is seen within a day. One issue per slug, ever (an open or closed issue with the same
title is never duplicated). It never posts anything and never fails the workflow it runs in.
"""
import argparse, datetime as dt, json, os, sys, urllib.request, urllib.error
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABEL = "missed-post"


def lines(path):
    if not os.path.exists(path):
        return []
    return [l.strip() for l in open(path) if l.strip() and not l.lstrip().startswith("#")]


def slug_date(slug):
    try:
        return dt.date.fromisoformat(slug[:10])
    except ValueError:
        return None


def missed(queue, posted, today, days=7):
    """Slugs dated in [today - days, today) that are queued but not in posted. Oldest first."""
    done = {l.split()[0] for l in posted}
    out = []
    for slug in queue:
        d = slug_date(slug)
        if d and today - dt.timedelta(days=days) <= d < today and slug not in done and slug not in out:
            out.append(slug)
    return sorted(out)


def title(slug):
    return f"Missed post: {slug}"


def body(slug, repo):
    d = slug[:10]
    runs = f"https://github.com/{repo}/actions/workflows/post.yml" if repo else "Actions → Post today's video"
    return (f"`{slug}` was queued for {d} (Melbourne) but there is no line for it in `posted.txt`, so it never went "
            f"out. Videos only post on their own date, so it won't post by itself now.\n\n"
            f"Check the post runs for {d}: {runs}\n"
            f"- No run that evening, or a run that started the next day and said \"No video queued for today\": "
            f"GitHub's schedule ran late or not at all.\n"
            f"- A failed run: the log says why (check, render, upload).\n\n"
            f"Close this issue once it's dealt with. Opened automatically by `tools/missed.py`.")


def api(method, url, token, data=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(data).encode() if data is not None else None)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Authorization", f"Bearer {token}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")


def open_issues(slugs, repo, token, base="https://api.github.com"):
    """Open one issue per slug unless an issue (any state) with that title exists. Returns slugs opened."""
    existing = set()
    for page in range(1, 6):
        got = api("GET", f"{base}/repos/{repo}/issues?state=all&labels={LABEL}&per_page=100&page={page}", token)
        existing |= {i.get("title", "") for i in got or []}
        if not got or len(got) < 100:
            break
    opened = []
    for slug in slugs:
        if title(slug) in existing:
            continue
        api("POST", f"{base}/repos/{repo}/issues", token, {"title": title(slug), "body": body(slug, repo), "labels": [LABEL]})
        opened.append(slug)
    return opened


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--today", help="Melbourne date to check against (default: now)")
    ap.add_argument("--issue", action="store_true", help="open a GitHub issue per missed slug")
    ap.add_argument("--root", default=ROOT)
    a = ap.parse_args(argv)
    today = dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(ZoneInfo("Australia/Melbourne")).date()
    found = missed(lines(os.path.join(a.root, "queue.txt")), lines(os.path.join(a.root, "posted.txt")), today, a.days)
    if not found:
        print(f"missed posts: none in the {a.days} days before {today}")
        return 0
    for slug in found:
        print(f"::warning::Missed post: {slug} was queued for {slug[:10]} and is not in posted.txt")
    if a.issue:
        repo, token = os.environ.get("GITHUB_REPOSITORY", ""), os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not (repo and token):
            print("missed: no GITHUB_REPOSITORY/GH_TOKEN, issues not opened")
            return 0
        try:
            opened = open_issues(found, repo, token, os.environ.get("GITHUB_API_URL", "https://api.github.com"))
            print(f"missed: opened {len(opened)} issue(s)" + (f": {', '.join(opened)}" if opened else " (already open or closed)"))
        except (urllib.error.URLError, OSError, ValueError) as e:
            print(f"::warning::missed: couldn't open issues ({e})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
