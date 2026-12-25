"""The banned-word scan ignores the company's own full name and nothing else (python3 tools/test_company_name.py)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check

meta = {"company": "Moonlight Resources"}
hits = lambda t: [p for p in check.BANNED if re.search(p, check.mask_company(t, meta), re.I)]
ok = True
for text, want in [("Moonlight Resources owns Peak Downs.", False),
                   ("Moonlight Resources could go to the moon.", True),
                   ("Moonlight owns Peak Downs.", True),          # short name alone is not masked
                   ("moonlight resources owns it.", True),        # exact case only
                   ("Moonlight Resources: buy now.", True)]:
    got = bool(hits(text))
    ok &= got == want
    print(("ok  " if got == want else "FAIL"), text, "->", "blocked" if got else "clean")
ok &= check.mask_company("to the moon", {"company": "Moon"}) == "to the moon"   # one-word names are never masked
ok &= check.mask_company("x", {}) == "x"
print("all passed" if ok else "FAILED"); sys.exit(0 if ok else 1)
