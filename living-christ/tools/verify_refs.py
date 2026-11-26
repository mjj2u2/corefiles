#!/usr/bin/env python3
"""Check every reference link and every quoted phrase in app/days.json.

Usage: python3 tools/verify_refs.py [--log] [--day N]
1. Every {"ref", "url"} pointing at churchofjesuschrist.org/study is fetched (cached). Scripture URLs with
   &id=pA-pB must contain those verse paragraphs; any other page must have text.
2. Every phrase inside curly quotes “…” in any text field of a day must appear verbatim (after normalizing
   quotes/whitespace; split on the ellipsis "…") in that day's source pool: all pages the day cites
   (the cited verses only, for scripture), its Jesus the Christ chapters, its alsoSee pages, plus a few global sources.
Structured quotes (with a "verify" block) are checked by verify_quotes.py.
"""
import json, os, re, subprocess, sys, datetime
from urllib.parse import urlparse, parse_qs
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FETCH = os.path.join(ROOT, "tools/fetch_source.py")
GLOBAL = ["/study/scriptures/bd/dispensations", "/study/scriptures/the-living-christ-the-testimony-of-the-apostles/the-living-christ-the-testimony-of-the-apostles"]
_cache = {}

def fetch(path, ids="all"):
    k = (path, ids)
    if k not in _cache:
        out = subprocess.run([sys.executable, FETCH, path, ids], capture_output=True, text=True).stdout
        lines = [l for l in out.splitlines() if l.startswith("[")]
        _cache[k] = (lines, " ".join(re.sub(r"^\[[^\]]+\]\s*", "", l) for l in lines))
    return _cache[k]

def norm(s):
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("—", "-").replace("–", "-")
    return re.sub(r"\s+", " ", s).strip().lower()

def walk(o, refs, texts):
    if isinstance(o, dict):
        if "url" in o and "ref" in o: refs.append(o)
        for k, v in o.items():
            if k in ("text", "summary", "forYou", "ponder", "note", "act", "shows") and isinstance(v, str): texts.append(v)
            elif k != "verify": walk(v, refs, texts)
    elif isinstance(o, list):
        for v in o: walk(v, refs, texts)

def url_to_fetch(url):
    u = urlparse(url)
    if "churchofjesuschrist.org" not in u.netloc or not u.path.startswith("/study/"): return None
    q = parse_qs(u.query); ids = "all"
    if "id" in q and "/study/scriptures/" in u.path:
        a, _, b = q["id"][0].partition("-"); a = int(a[1:]); b = int(b[1:]) if b else a
        ids = f"{a}-{b}"
    return u.path, ids

def main():
    data = json.load(open(sys.argv[sys.argv.index("--file")+1] if "--file" in sys.argv else os.path.join(ROOT, "app/days.json")))
    only = int(sys.argv[sys.argv.index("--day") + 1]) if "--day" in sys.argv else None
    problems, checked_refs, checked_q = [], 0, 0
    for d in data["days"]:
        if only and d["day"] != only: continue
        refs, texts = [], []
        walk({k: v for k, v in d.items() if k not in ("image", "imageFulfillment", "quotes")}, refs, texts)
        for c in d.get("jtc", []): refs.append({"ref": f"JtC {c['chapter']}", "url": c["url"]})
        pool = []
        for r in refs:
            t = url_to_fetch(r["url"])
            if not t: continue
            lines, text = fetch(*t); checked_refs += 1
            if not text or "<<NOT FOUND>>" in " ".join(lines):
                problems.append((d["day"], "REF", r["ref"], "missing text/verses"))
            # pool uses whole page for manuals/talks, cited verses for scripture
            pool.append(text if "/scriptures/" in t[0] and t[1] != "all" else fetch(t[0], "all")[1])
        for g in GLOBAL: pool.append(fetch(g)[1])
        P = norm(" ".join(pool))
        for t in texts:
            for q in re.findall(r"“([^”]+)”", t):
                for part in [p.strip(" .,;:!?") for p in q.split("…")]:
                    if len(part) < 4: continue
                    checked_q += 1
                    if norm(part) not in P: problems.append((d["day"], "QUOTE", part[:70], "not found in this day's sources"))
    for p in problems: print(*p, sep=" | ")
    print(f"\nrefs checked: {checked_refs}; quoted phrases checked: {checked_q}; problems: {len(problems)}")
    if "--log" in sys.argv:
        with open(os.path.join(ROOT, "logs/VERIFICATION.md"), "a") as f:
            f.write(f"| all | verify_refs.py: {checked_refs} refs, {checked_q} quoted phrases | days.json | {'PASS' if not problems else str(len(problems)) + ' problems'} | {datetime.date.today()} |\n")
    sys.exit(1 if problems else 0)

if __name__ == "__main__": main()
