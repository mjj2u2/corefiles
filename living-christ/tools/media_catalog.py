#!/usr/bin/env python3
"""List images in a Gospel Media Library collection (churchofjesuschrist.org/media).

Usage: media_catalog.py <collection-slug> [...]   e.g. new-testament-gospel-art-book (recurses into subcollections, dedupes images)
Prints TSV: collection, id, title, description, image page URL, IIIF image URL.
IIIF pattern: https://www.churchofjesuschrist.org/imgs/<id>/full/!<width>,/0/default
"""
import json, subprocess, sys, urllib.parse
API="https://www.churchofjesuschrist.org/media/api/getcollection?offset={o}&limit=100&uri={u}&lang=eng"
def fetch(slug, o=0):
    out=subprocess.run(["curl","-sL","--max-time","60",API.format(o=o,u=urllib.parse.quote(slug,safe=''))],capture_output=True,text=True).stdout
    return json.loads(out)
print("collection\tid\ttitle\tdescription\tpage\timage")
seen=set(); seen_cols=set()
queue=list(sys.argv[1:]); RECURSE=True
while queue:
    slug=queue.pop(0)
    if slug in seen_cols: continue
    seen_cols.add(slug); o=0
    while True:
        d=fetch(slug,o); items=d.get("items",[])
        for it in items:
            if it.get("type")=="collection":
                sub=it.get('href','').split('?')[0].replace('/collection/','')
                if RECURSE and sub: queue.append(sub)
                continue
            if it['id'] in seen: continue
            seen.add(it['id'])
            href="https://www.churchofjesuschrist.org/media"+it.get("href","").split("?")[0]
            print(f"{slug}\t{it['id']}\t{it.get('title','')}\t{it.get('description','').replace(chr(9),' ').replace(chr(10),' ')}\t{href}\thttps://www.churchofjesuschrist.org/imgs/{it['id']}/full/!1600,/0/default")
        o+=len(items)
        if not items or o>=d.get("total",0): break
