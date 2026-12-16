"""Tests for tools/missed.py (offline: fake GitHub API on localhost).   python3 tools/test_missed.py"""
import datetime as dt, json, os, sys, tempfile, threading, http.server, io, contextlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import missed as M

ok = fails = 0


def check(name, cond):
    global ok, fails
    if cond:
        ok += 1
    else:
        fails += 1
        print("FAIL", name)


D = dt.date.fromisoformat
queue = ["2026-11-16-srz", "2026-12-11-ilt", "2026-12-13-capital-raise", "2026-12-14-el8", "2026-12-16-gbr",
         "carousel:launch", "2026-12-18-next"]
posted = ["carousel:launch", "2026-11-14-lm1  2026-11-14  1", "2026-12-11-ilt  2026-12-11  2"]

# --- the list itself
check("two misses in the last week", M.missed(queue, posted, D("2026-12-16")) == ["2026-12-13-capital-raise", "2026-12-14-el8"])
check("today's video is never missed", "2026-12-16-gbr" not in M.missed(queue, posted, D("2026-12-16")))
check("tomorrow's video counts once its day passes", "2026-12-16-gbr" in M.missed(queue, posted, D("2026-12-17")))
check("future videos ignored", "2026-12-18-next" not in M.missed(queue, posted, D("2026-12-17")))
check("posted video ignored", "2026-12-11-ilt" not in M.missed(queue, posted, D("2026-12-12")))
check("old misses outside the window ignored", "2026-11-16-srz" not in M.missed(queue, posted, D("2026-12-16")))
check("--days widens the window", "2026-11-16-srz" in M.missed(queue, posted, D("2026-12-16"), days=31))
check("non-dated entries ignored", all(s[:4].isdigit() for s in M.missed(queue, posted, D("2026-12-16"), days=400)))
check("nothing missed when all posted", M.missed(["2026-12-14-el8"], ["2026-12-14-el8  2026-12-14  9"], D("2026-12-16")) == [])
check("duplicate queue lines reported once", M.missed(["2026-12-14-el8", "2026-12-14-el8"], [], D("2026-12-16")) == ["2026-12-14-el8"])

# --- the real repo files parse and the run never fails
with contextlib.redirect_stdout(io.StringIO()) as out:
    rc = M.main(["--today", "2026-12-16"])
check("main exits 0 on the real repo", rc == 0)
check("main reports EL8 on 16 Dec (it never posted)", "2026-12-14-el8" in out.getvalue())
with contextlib.redirect_stdout(io.StringIO()) as out:
    rc = M.main(["--today", "2026-12-16", "--issue"])   # no token in the environment of a test
check("--issue without a token still exits 0", rc == 0 and "issues not opened" in out.getvalue()
      or os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"))


# --- fake GitHub API
class Fake(http.server.BaseHTTPRequestHandler):
    issues = []
    posts = []
    fail = False

    def log_message(self, *a):
        pass

    def _send(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if Fake.fail:
            return self._send(500, {"message": "boom"})
        assert self.headers["Authorization"] == "Bearer t0k"
        self._send(200, [i for i in Fake.issues if "labels=missed-post" in self.path])

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Fake.posts.append((self.path, data))
        Fake.issues.append({"title": data["title"], "state": "open"})
        self._send(201, {"number": len(Fake.issues)})


srv = http.server.HTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"

Fake.issues = [{"title": "Missed post: 2026-12-13-capital-raise", "state": "closed"}]
opened = M.open_issues(["2026-12-13-capital-raise", "2026-12-14-el8"], "o/r", "t0k", base)
check("an existing (even closed) issue isn't duplicated", opened == ["2026-12-14-el8"])
check("one POST to the repo's issues", len(Fake.posts) == 1 and Fake.posts[0][0] == "/repos/o/r/issues")
p = Fake.posts[0][1]
check("issue has the label", p["labels"] == ["missed-post"])
check("issue title names the slug", p["title"] == "Missed post: 2026-12-14-el8")
check("issue body names the date and posted.txt", "2026-12-14" in p["body"] and "posted.txt" in p["body"])
check("issue body never suggests it posts by itself", "won't post by itself" in p["body"])
opened = M.open_issues(["2026-12-14-el8"], "o/r", "t0k", base)
check("second run opens nothing", opened == [] and len(Fake.posts) == 1)

# main() end to end against the fake API, using a temp repo
tmp = tempfile.mkdtemp()
open(os.path.join(tmp, "queue.txt"), "w").write("\n".join(queue) + "\n")
open(os.path.join(tmp, "posted.txt"), "w").write("\n".join(posted) + "\n")
Fake.issues, Fake.posts = [], []
env = dict(os.environ)
os.environ.update(GITHUB_REPOSITORY="o/r", GH_TOKEN="t0k", GITHUB_API_URL=base)
with contextlib.redirect_stdout(io.StringIO()) as out:
    rc = M.main(["--root", tmp, "--today", "2026-12-16", "--issue"])
check("main opens two issues", rc == 0 and len(Fake.posts) == 2 and "opened 2 issue(s)" in out.getvalue())
check("main prints a warning line per miss", out.getvalue().count("::warning::Missed post") == 2)
Fake.fail = True
with contextlib.redirect_stdout(io.StringIO()) as out:
    rc = M.main(["--root", tmp, "--today", "2026-12-16", "--issue"])
check("an API error is a warning, never a failure", rc == 0 and "couldn't open issues" in out.getvalue())
Fake.fail = False
with contextlib.redirect_stdout(io.StringIO()) as out:
    rc = M.main(["--root", tmp, "--today", "2026-12-12", "--issue"])
check("no misses -> no API calls", rc == 0 and "none" in out.getvalue() and len(Fake.posts) == 2)
os.environ.clear(); os.environ.update(env)
srv.shutdown()

print(f"test_missed: {ok} passed, {fails} failed")
sys.exit(1 if fails else 0)
