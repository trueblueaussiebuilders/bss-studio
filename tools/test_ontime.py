"""Tests for tools/ontime.py (offline).   python3 tools/test_ontime.py"""
import datetime as dt, io, json, os, re, sys, contextlib, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ontime as T

ok = fails = 0


def check(name, cond):
    global ok, fails
    if cond:
        ok += 1
    else:
        fails += 1
        print("FAIL", name)


UTC = dt.timezone.utc
MEL = T.MEL
root = tempfile.mkdtemp()
for s in ["2026-12-25-ml8", "2026-12-27-mine-lead-times", "2026-12-28-abc", "2026-12-26-sat", "2027-06-28-winter"]:
    os.makedirs(os.path.join(root, "videos", s))
    open(os.path.join(root, "videos", s, "spec.py"), "w").write("META = {}\n")
queue = ["2026-12-25-ml8", "2026-12-27-mine-lead-times", "2026-12-28-abc", "2026-12-26-sat", "2027-06-28-winter",
         "2026-12-30-nospec", "carousel:launch"]
posted = ["carousel:launch", "2026-12-11-ilt  2026-12-11  1"]
cron = (30, 8, {0, 1, 3, 5})
mel = lambda *a: dt.datetime(*a, tzinfo=MEL)
P = lambda now, q=queue, p=posted, at=None: T.plan(now, q, p, cron, at, root)

# --- the cron line is read from the real post.yml
c = T.read_cron()
check("post.yml cron parsed", c == (30, 8, {0, 1, 3, 5}))
check("cron day helper: Sunday is 0", T.cron_dow(dt.date(2026, 12, 27)) == 0 and T.cron_dow(dt.date(2026, 12, 26)) == 6)

# --- tonight's case: the research push at ~5pm on a Sunday arms a wait until 7:30pm
p = P(mel(2026, 12, 27, 17, 5))
check("armed at 5:05pm", p["slug"] == "2026-12-27-mine-lead-times" and p["wait"] == (2 * 3600 + 25 * 60))
check("target is 08:30 UTC = 7:30pm Melbourne", dt.datetime.fromisoformat(p["target"]).astimezone(MEL).strftime("%H:%M") == "19:30")
check("date is the Melbourne date", p["date"] == "2026-12-27")

# --- the push that queues a video at 4:45pm on Monday
p = P(mel(2026, 12, 28, 16, 50))
check("Monday armed", p["slug"] == "2026-12-28-abc" and p["wait"] == 2 * 3600 + 40 * 60)

# --- winter: the cron's 08:30 UTC is 6:30pm AEST, and the waiter follows the cron, not 7:30pm
p = P(mel(2027, 6, 28, 16, 0))
check("winter target 6:30pm", p["wait"] == 2.5 * 3600 and dt.datetime.fromisoformat(p["target"]).astimezone(MEL).hour == 18)

# --- never posts at a different time or day
check("Saturday is not a post day", P(mel(2026, 12, 26, 17, 0))["wait"] is None and P(mel(2026, 12, 26, 17, 0))["reason"] == "not a post day")
check("nothing queued for today", P(mel(2026, 12, 30, 17, 0))["wait"] is None)  # queued but no spec folder
check("already posted", P(mel(2026, 12, 27, 17, 0), p=posted + ["2026-12-27-mine-lead-times  2026-12-27  9"])["wait"] is None)
check("within grace fires at once", P(mel(2026, 12, 27, 19, 45))["wait"] == 0)
late = P(mel(2026, 12, 27, 19, 51))
check("past the 20 min grace does nothing", late["wait"] is None and late["slug"] == "2026-12-27-mine-lead-times")
check("after midnight never posts yesterday's", P(mel(2026, 12, 28, 0, 30), q=["2026-12-27-mine-lead-times"])["slug"] is None)
check("a morning push is too early to hold a runner", P(mel(2026, 12, 27, 9, 0))["wait"] is None)
check("5:30 h before is still armed", P(mel(2026, 12, 27, 14, 0))["wait"] == 5.5 * 3600)
check("stale videos never picked", P(mel(2026, 12, 27, 17, 0))["slug"] != "2026-12-25-ml8")

# --- fire: only inside the window, against fresh queue/posted
f = T.fire(mel(2026, 12, 27, 19, 30, 5), queue, posted, cron, None, root)
check("fire at 7:30pm", f["wait"] == 0 and f["slug"] == "2026-12-27-mine-lead-times")
check("fire refuses if woken early", T.fire(mel(2026, 12, 27, 19, 0), queue, posted, cron, None, root)["wait"] is None)
check("fire refuses once posted (cron got there first)",
      T.fire(mel(2026, 12, 27, 19, 31), queue, posted + ["2026-12-27-mine-lead-times  x  1"], cron, None, root)["slug"] is None)
check("fire refuses if dequeued", T.fire(mel(2026, 12, 27, 19, 31), [], posted, cron, None, root)["wait"] is None)
check("fire refuses after grace", T.fire(mel(2026, 12, 27, 20, 0), queue, posted, cron, None, root)["wait"] is None)

# --- test override (dry runs only)
p = P(mel(2026, 12, 27, 17, 0), at="06:10")  # 06:10 UTC = 5:10pm Melbourne
check("--at overrides the target", p["wait"] == 600)
p = P(mel(2026, 12, 26, 17, 0), at="06:10")
check("--at ignores the post-day rule (no slug on a Saturday without a video)", p["slug"] == "2026-12-26-sat")
with contextlib.redirect_stderr(io.StringIO()):
    check("--at refused for a real post", T.main(["plan", "--at", "06:10", "--dry-run", "false"]) == 2)

# --- other cron shapes
check("ranges and * parse", T.read_cron.__defaults__ is not None)
tmp = os.path.join(root, "post.yml")
open(tmp, "w").write('on:\n  schedule:\n    - cron: "47 9 * * 1-3"\n')
check("range days", T.read_cron(tmp) == (47, 9, {1, 2, 3}))
open(tmp, "w").write("on:\n  schedule:\n    - cron: '5 7 * * *'  \n")
check("every day, single quotes", T.read_cron(tmp) == (5, 7, set(range(7))))

# --- GitHub output
out = os.path.join(root, "gh_out")
os.environ["GITHUB_OUTPUT"] = out
with contextlib.redirect_stdout(io.StringIO()) as s:
    T.main(["plan", "--github-output", "--dry-run", "true"])
txt = open(out).read()
check("github output has slug, date and wait keys", all(re.search(rf"^{k}=", txt, re.M) for k in ("slug", "date", "wait")))
check("stdout is JSON", "reason" in json.loads(s.getvalue()))

# --- the workflow wires it up the way the docstring says
wf = open(os.path.join(T.ROOT, ".github", "workflows", "post-on-time.yml")).read()
check("armed by queue.txt pushes", "paths: [queue.txt]" in wf)
check("dispatches post.yml with the date", "gh workflow run post.yml" in wf and "date=" in wf)
check("push runs are real posts, dispatches default to dry", "|| 'false'" in wf and "default: true" in wf)
check("needs actions: write only", "actions: write" in wf and "contents: read" in wf)
check("never touches the schedule", "schedule:" not in wf)

print(f"{ok} passed, {fails} failed")
sys.exit(1 if fails else 0)
