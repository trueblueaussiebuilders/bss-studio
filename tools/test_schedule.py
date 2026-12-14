"""Tests for the post schedule's backup runs (no network). Run: python3 tools/test_schedule.py

post.yml has backup cron entries because GitHub delays or drops scheduled runs (13 Dec 2026 never posted).
Checks that:
  1. the original 08:30 UTC Mon/Wed/Fri/Sun entry is still there and every backup is on the same days
  2. every entry lands on the same Melbourne date and no earlier than the original, in summer (UTC+11) and winter (UTC+10)
  3. backups avoid the busy :00 and :30 minutes
  4. runs are serialised (concurrency group, never cancelling a run in progress)
  5. tools/next.py won't pick a video already logged in posted.txt, so a second run on the same evening posts nothing,
     and a run the next day never posts the day before's video
"""
import datetime as dt, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = 0


def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name); fails += 0 if cond else 1


def crons():
    text = open(os.path.join(ROOT, ".github", "workflows", "post.yml")).read()
    return re.findall(r'^\s*-\s*cron:\s*"([^"]+)"', text, re.M), text


def next_slug(queue, posted, date, folders):
    d = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(d, "tools"))
        shutil.copy(os.path.join(ROOT, "tools", "next.py"), os.path.join(d, "tools", "next.py"))
        open(os.path.join(d, "queue.txt"), "w").write("\n".join(queue) + "\n")
        open(os.path.join(d, "posted.txt"), "w").write("\n".join(posted) + "\n")
        for f in folders:
            os.makedirs(os.path.join(d, "videos", f)); open(os.path.join(d, "videos", f, "spec.py"), "w").write("")
        out = subprocess.run([sys.executable, os.path.join(d, "tools", "next.py")], capture_output=True, text=True,
                             env=dict(os.environ, POST_DATE=date))
        return out.stdout.strip()
    finally:
        shutil.rmtree(d)


def main():
    entries, text = crons()
    check("original 08:30 UTC entry kept", "30 8 * * 0,1,3,5" in entries)
    check("has backup entries", len(entries) >= 3)
    parsed = []
    for e in entries:
        m, h, dom, mon, dow = e.split()
        parsed.append((int(m), int(h)))
        check(f"'{e}': same days, every month", (dom, mon, dow) == ("*", "*", "0,1,3,5"))
    for m, h in parsed:
        for off, season in ((11, "summer"), (10, "winter")):
            base = dt.datetime(2026, 12, 13, h, m) + dt.timedelta(hours=off)          # a Sunday, UTC -> Melbourne
            first = dt.datetime(2026, 12, 13, 8, 30) + dt.timedelta(hours=off)
            check(f"{h:02d}:{m:02d} UTC is the same Melbourne date and not before the original ({season})",
                  base.date() == first.date() and base >= first)
    check("backups avoid :00 and :30", all(m not in (0, 30) for m, h in parsed if (m, h) != (30, 8)))
    check("no duplicate entries", len(set(entries)) == len(entries))
    check("runs queue one at a time", re.search(r"concurrency:\s*\n\s*group:\s*post\s*\n\s*cancel-in-progress:\s*false", text) is not None)

    q = ["2026-12-13-capital-raise", "2026-12-14-el8"]
    vids = q
    check("first run of the evening picks today's video",
          next_slug(q, [], "2026-12-14", vids) == "2026-12-14-el8")
    check("a backup run after it was posted picks nothing",
          next_slug(q, ["2026-12-14-el8  2026-12-14  1789"], "2026-12-14", vids) == "")
    check("a run the next day never posts the day before's video",
          next_slug(q, [], "2026-12-15", vids) == "")
    check("a queued slug with no folder isn't picked", next_slug(q, [], "2026-12-14", ["2026-12-13-capital-raise"]) == "")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
