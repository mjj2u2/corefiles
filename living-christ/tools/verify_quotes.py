#!/usr/bin/env python3
"""Verify every quote in app/days.json against its live source (and extra phrase checks).

Usage: python3 tools/verify_quotes.py [--log]
Each quote with a "verify": {"path", "ids"} block is re-fetched with fetch_source.py and every part
(split on the ellipsis "…") must appear verbatim (after normalizing whitespace and footnote markers).
Also checks the PHRASES list: short quoted phrases used inside summaries, stories and notes.
--log appends results to logs/VERIFICATION.md.
"""
import json, os, re, subprocess, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FETCH = os.path.join(ROOT, "tools/fetch_source.py")

def source_text(path, ids):
    out = subprocess.run([sys.executable, FETCH, path, ids], capture_output=True, text=True).stdout
    return " ".join(re.sub(r"^\[[^\]]+\]\s*", "", l) for l in out.splitlines() if l.startswith("["))

def norm(s):
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()

# Short phrases quoted inside summaries, stories and notes: (day, phrase, path, ids)
PHRASES = [
 (1, "lifted up his eyes to heaven", "/study/scriptures/nt/john/17", "1"),
 (1, "O Father, glorify thou me with thine own self with the glory which I had with thee before the world was", "/study/scriptures/nt/john/17", "5"),
 (1, "I have finished the work which thou gavest me to do", "/study/scriptures/nt/john/17", "4"),
 (1, "Ye were also in the beginning with the Father", "/study/scriptures/dc-testament/dc/93", "23"),
 (1, "the Firstborn Son of the Father in the spirit", "/study/manual/gospel-topics/premortality", "p3"),
 (1, "Jesus Christ, who was called Jehovah", "/study/manual/gospel-principles/chapter-3-jesus-christ-our-chosen-leader-and-savior", "p4"),
 (1, "foreordained before the foundation of the world", "/study/scriptures/nt/1-pet/1", "20"),
 (24, "because there was no room for them in the inn", "/study/scriptures/nt/luke/2", "7"),
 (24, "the glory of the Lord shone round about them", "/study/scriptures/nt/luke/2", "9"),
 (24, "came with haste", "/study/scriptures/nt/luke/2", "16"),
 (24, "God’s Firstborn Son in the spirit became His Only Begotten Son in the flesh", "/study/broadcasts/first-presidency-christmas-devotional/2016/12/the-fulness-of-the-story-of-christmas", "p10"),
 (24, "should be put to death except the sign should come to pass", "/study/scriptures/bofm/3-ne/1", "9"),
 (24, "on this night shall the sign be given, and on the morrow come I into the world", "/study/scriptures/bofm/3-ne/1", "13"),
 (24, "at the going down of the sun there was no darkness", "/study/scriptures/bofm/3-ne/1", "15"),
 (24, "a new star did appear", "/study/scriptures/bofm/3-ne/1", "21"),
 (24, "to fulfil all things which I have made known unto the children of men from the foundation of the world", "/study/scriptures/bofm/3-ne/1", "14"),
 (31, "Christ will reign personally upon the earth", "/study/scriptures/pgp/a-of-f/1", "10"),
 (31, "bound him a thousand years", "/study/scriptures/nt/rev/20", "2"),
 (31, "all will be resurrected and proceed to the Final Judgment of the Lord Jesus Christ", "/study/general-conference/2023/10/17oaks", "p3"),
 (31, "shall have perfected his work", "/study/scriptures/dc-testament/dc/76", "106"),
 (31, "present it unto the Father, spotless", "/study/scriptures/dc-testament/dc/76", "107"),
 (31, "Joseph, Sidney, and about twelve other men sat in an upstairs room in the Johnson home", "/study/history/saints-v1/14-visions-and-nightmares", "p4"),
 (31, "What do I see?", "/study/history/saints-v1/14-visions-and-nightmares", "p5"),
 (31, "I see the same", "/study/history/saints-v1/14-visions-and-nightmares", "p5"),
 (31, "They spoke like this for an hour", "/study/history/saints-v1/14-visions-and-nightmares", "p6"),
 (31, "That he lives!", "/study/scriptures/dc-testament/dc/76", "22"),
 (31, "Many things we were deprived of in this life will be set right.", "/study/ftsoy/2026/10/what-do-we-know-about-the-millennium", "p_cp0xf"),
 (31, "he which hath begun a good work in you will perform it", "/study/scriptures/nt/philip/1", "6"),
 (0, "His life, which is central to all human history, neither began in Bethlehem nor concluded on Calvary.", "/study/scriptures/the-living-christ-the-testimony-of-the-apostles/the-living-christ-the-testimony-of-the-apostles", "p4"),
 (0, "Looking unto Jesus the author and finisher of our faith", "/study/scriptures/nt/heb/12", "2"),
 (0, "The plan of salvation, which is older than the earth, has been revealed and taught in every dispensation beginning with Adam and is the same in every age of the world.", "/study/scriptures/bd/dispensations", "p3"),
 (7, "The Righteous is lifted up, and the Lamb is slain from the foundation of the world", "/study/scriptures/pgp/moses/7", "47"),
 (10, "a similitude of God and his Only Begotten Son", "/study/scriptures/bofm/jacob/4", "5"),
 (14, "that great and last sacrifice", "/study/scriptures/bofm/alma/34", "14"),
 (28, "one by one", "/study/scriptures/bofm/3-ne/11", "15"),
]

def main():
    data = json.load(open(sys.argv[sys.argv.index("--file")+1] if "--file" in sys.argv else os.path.join(ROOT, "app/days.json")))
    results = []
    for d in data["days"]:
        for q in d.get("quotes", []):
            v = q.get("verify")
            if not v: results.append((d["day"], q["text"][:50], q["cite"], "NO VERIFY BLOCK")); continue
            src = norm(source_text(v["path"], v["ids"]))
            parts = [norm(p) for p in q["text"].split("…") if norm(p)]
            ok = all(p.rstrip(".;:,") in src for p in parts)
            results.append((d["day"], q["text"][:50], q["cite"], "PASS" if ok else "FAIL"))
    for day, phrase, path, ids in PHRASES:
        ok = norm(phrase) in norm(source_text(path, ids))
        results.append((day, phrase[:50], f"{path} {ids}", "PASS" if ok else "FAIL"))
    for r in results: print(*r, sep=" | ")
    fails = [r for r in results if r[3] != "PASS"]
    print(f"\n{len(results) - len(fails)}/{len(results)} passed")
    if "--log" in sys.argv:
        today = datetime.date.today().isoformat()
        with open(os.path.join(ROOT, "logs/VERIFICATION.md"), "a") as f:
            for r in results:
                f.write(f"| {r[0]} | {r[1].replace('|','/')}… | {r[2]} | {r[3]} | {today} |\n")
    sys.exit(1 if fails else 0)

if __name__ == "__main__": main()
