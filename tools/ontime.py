"""On-time post trigger: dispatch post.yml at its own cron time, so a late GitHub schedule can't lose a post.

    python3 tools/ontime.py plan                 # print the plan (JSON): today's slug, the target time, seconds to wait
    python3 tools/ontime.py plan --github-output # also write slug/date/wait to $GITHUB_OUTPUT (empty wait = do nothing)
    python3 tools/ontime.py fire --github-output # after the wait: re-check against a fresh main, write slug/date if it should post now

Why: since 13 Dec 2026 GitHub has started post.yml's scheduled run 5 to 21 hours late, after Melbourne midnight,
so tools/next.py (rightly) found no video for the new day and eight posts in a row never went out. Pushes and
workflow_dispatch runs start within seconds; only the scheduler lags. .github/workflows/post-on-time.yml is armed
by the push that queues the day's video (the research run, ~5pm Melbourne): it holds a runner until the minute in
post.yml's cron line, then dispatches post.yml for today's date.

It never changes when posts go out. The target is read from post.yml's cron (minute, hour, days, UTC), and it does
nothing on a day the cron doesn't run, when no video is queued for today, when today's video is already in
posted.txt, or once more than GRACE minutes have passed since the cron time. If the scheduled run also turns up,
post.yml's concurrency group runs the two one after the other and the second finds today's slug in posted.txt
(and publish/instagram.py refuses a caption that's already up), so nothing posts twice.
"""
import argparse, datetime as dt, json, os, re, sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEL = ZoneInfo("Australia/Melbourne")
UTC = dt.timezone.utc
GRACE = dt.timedelta(minutes=20)       # fire no later than this after the cron time
MAX_WAIT = dt.timedelta(hours=5, minutes=30)  # a job may run 6 h; don't hold a runner longer than this


def lines(path):
    if not os.path.exists(path):
        return []
    return [l.strip() for l in open(path) if l.strip() and not l.lstrip().startswith("#")]


def read_cron(path=os.path.join(ROOT, ".github", "workflows", "post.yml")):
    """(minute, hour, set of cron weekdays 0=Sun..6=Sat) from post.yml's first cron line."""
    m = re.search(r'cron:\s*["\']?(\S+)\s+(\S+)\s+\S+\s+\S+\s+(\S+?)["\']?\s*$', open(path).read(), re.M)
    if not m:
        raise ValueError("no cron line in post.yml")
    minute, hour, dow = m.groups()
    days = set()
    for part in dow.split(","):
        if "-" in part:
            a, b = part.split("-")
            days.update(range(int(a), int(b) + 1))
        elif part == "*":
            days.update(range(7))
        else:
            days.add(int(part) % 7)
    return int(minute), int(hour), days


def cron_dow(d):
    """Cron weekday (0=Sun) for a date."""
    return (d.weekday() + 1) % 7


def todays_slug(today, queue, posted, root=ROOT):
    done = {l.split()[0] for l in posted}
    for slug in queue:
        if slug.startswith(today.isoformat()) and slug not in done and os.path.exists(os.path.join(root, "videos", slug, "spec.py")):
            return slug
    return None


def plan(now, queue, posted, cron, at=None, root=ROOT):
    """Decide what to do. now is an aware datetime. Returns a dict with slug, date, target (ISO), wait (seconds or None), reason."""
    minute, hour, days = cron
    today = now.astimezone(MEL).date()
    if at:
        hh, mm = (int(x) for x in at.split(":"))
        target = dt.datetime.combine(today, dt.time(hh, mm), UTC)
        if target.astimezone(MEL).date() != today:  # e.g. 23:00 UTC is tomorrow in Melbourne
            target -= dt.timedelta(days=1)
    else:
        target = dt.datetime.combine(today, dt.time(hour, minute), UTC)
    out = {"date": today.isoformat(), "target": target.isoformat(), "slug": None, "wait": None}
    if target.astimezone(MEL).date() != today:
        return {**out, "reason": "the cron time falls on another Melbourne date"}
    if not at and cron_dow(target.date()) not in days:
        return {**out, "reason": "not a post day"}
    slug = todays_slug(today, queue, posted, root)
    if not slug:
        return {**out, "reason": "no unposted video queued for today"}
    out["slug"] = slug
    if now > target + GRACE:
        return {**out, "reason": "past the cron time; leaving it to the scheduled run"}
    wait = max(0, int((target - now).total_seconds()))
    if wait > MAX_WAIT.total_seconds():
        return {**out, "reason": "too early to hold a runner; the scheduled run (or a later push) covers it"}
    return {**out, "wait": wait, "reason": f"post at {target.astimezone(MEL):%H:%M} Melbourne"}


def fire(now, queue, posted, cron, at=None, root=ROOT):
    """After the wait: post only inside [target - 2 min, target + GRACE] and only if today's slug is still unposted."""
    p = plan(now, queue, posted, cron, at, root)
    if p["wait"] is None:
        return p
    if p["wait"] > 120:
        return {**p, "wait": None, "slug": None, "reason": "woke too early"}
    return {**p, "reason": "dispatch now"}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "fire"])
    ap.add_argument("--github-output", action="store_true")
    ap.add_argument("--at", default=os.environ.get("ONTIME_AT", ""), help="testing only: HH:MM UTC instead of the cron time (dry runs)")
    ap.add_argument("--dry-run", default=os.environ.get("DRY_RUN", "false"))
    a = ap.parse_args(argv)
    dry = str(a.dry_run).lower() == "true"
    if a.at and not dry:
        print("--at is only for dry runs", file=sys.stderr)
        return 2
    now = dt.datetime.now(UTC)
    fn = plan if a.cmd == "plan" else fire
    p = fn(now, lines(os.path.join(ROOT, "queue.txt")), lines(os.path.join(ROOT, "posted.txt")), read_cron(), a.at or None)
    print(json.dumps(p))
    if a.github_output and os.environ.get("GITHUB_OUTPUT"):
        go = p["wait"] is not None
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"slug={p['slug'] or ''}\ndate={p['date']}\nwait={p['wait'] if go else ''}\n")
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
                f.write(f"**{a.cmd}:** {p['slug'] or 'nothing'} ({p['reason']}; target {p['target']}{', dry run' if dry else ''})\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
