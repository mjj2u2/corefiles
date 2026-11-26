#!/usr/bin/env python3
"""Fetch a churchofjesuschrist.org study page and print clean paragraph text.

Usage:
  fetch_source.py <study-path-or-url> [p-ids e.g. 21-23,25 | all | grep:<regex>]

Examples:
  fetch_source.py /study/scriptures/dc-testament/dc/93 21-23
  fetch_source.py /study/manual/jesus-the-christ/chapter-2 grep:Firstborn
Paragraph ids on scripture pages are verse numbers (p21 = verse 21).
Cached in living-christ/tools/.cache so verification is repeatable.
"""
import hashlib, html, os, re, subprocess, sys
from html.parser import HTMLParser

BASE = "https://www.churchofjesuschrist.org"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache")

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.paras=[]; self.cur=None; self.depth=0; self.skip=0; self.title=""; self.intitle=False
    def handle_starttag(self, tag, a):
        a=dict(a)
        if tag=="title": self.intitle=True
        if self.cur is not None:
            if tag=="p": self.depth+=1
            if tag=="sup": self.skip+=1
            if tag=="span" and "verse-number" in (a.get("class") or ""): self.skip+=1; self._vn=True
            return
        if tag in("p","h1","h2","h3") and a.get("id"):
            self.cur=[a["id"],tag,""]; self.depth=1
    def handle_endtag(self, tag):
        if tag=="title": self.intitle=False
        if self.cur is None: return
        if tag=="sup" and self.skip: self.skip-=1
        if tag=="span" and getattr(self,"_vn",False): self.skip-=1; self._vn=False
        if tag==self.cur[1]:
            self.depth-=1
            if self.depth<=0:
                self.paras.append((self.cur[0], re.sub(r"\s+"," ",self.cur[2]).strip())); self.cur=None
    def handle_data(self, d):
        if self.intitle: self.title+=d
        if self.cur is not None and not self.skip: self.cur[2]+=d

def get(url):
    if url.startswith("/"): url=BASE+url
    if "lang=" not in url: url+=("&" if "?" in url else "?")+"lang=eng"
    os.makedirs(CACHE, exist_ok=True)
    f=os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest()+".html")
    if not os.path.exists(f) or os.path.getsize(f)<1000:
        subprocess.run(["curl","-sL","--max-time","60","-o",f,url],check=True)
    return url, open(f,encoding="utf-8",errors="replace").read()

def ids(spec):
    out=[]
    for part in spec.split(","):
        if "-" in part:
            a,b=part.split("-"); out+= [f"p{i}" for i in range(int(a),int(b)+1)]
        else: out.append(part if not part.isdigit() else f"p{part}")
    return out

def main():
    url, doc = get(sys.argv[1]); spec = sys.argv[2] if len(sys.argv)>2 else "all"
    p=P(); p.feed(doc)
    print(f"# {html.unescape(p.title).strip()}\n# {url}")
    if spec=="all": sel=p.paras
    elif spec.startswith("grep:"):
        rx=re.compile(spec[5:],re.I); sel=[x for x in p.paras if rx.search(x[1])]
    else:
        want=ids(spec); d=dict(p.paras); sel=[(i,d.get(i,"<<NOT FOUND>>")) for i in want]
    for i,t in sel:
        if t: print(f"[{i}] {t}")

if __name__=="__main__": main()
