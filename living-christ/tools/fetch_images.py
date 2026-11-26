#!/usr/bin/env python3
"""Download the app's Church Media Library images (not committed to git; see logs/DECISIONS.md).
Usage: python3 tools/fetch_images.py   (reads research/image-picks.json, writes app/img/dayNN.jpg and dayNN-sm.jpg)
"""
import json, os, subprocess
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
picks = json.load(open(os.path.join(root, 'research/image-picks.json')))
out = os.path.join(root, 'app/img'); os.makedirs(out, exist_ok=True)
for p in picks:
    for suffix, w in (('', 1200), ('-sm', 480)):
        f = os.path.join(out, f"day{p['day']:02d}{suffix}.jpg")
        url = f"https://www.churchofjesuschrist.org/imgs/{p['id']}/full/!{w},/0/default"
        subprocess.run(['curl', '-sL', '--max-time', '60', '-o', f, url], check=True)
print('done')
