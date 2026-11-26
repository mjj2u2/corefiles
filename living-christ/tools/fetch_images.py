#!/usr/bin/env python3
"""Download the app's Church Media Library images (not committed to git; see logs/DECISIONS.md).
Usage: python3 tools/fetch_images.py
Reads research/image-picks.json (entries: day, role 'shadow'|'fulfillment', id).
Writes app/img/dayNN.jpg + dayNN-sm.jpg (shadow, or the day's only image) and dayNN-f.jpg + dayNN-f-sm.jpg (fulfillment).
Also records w/h back into image-picks.json.
"""
import json, os, subprocess
from PIL import Image
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pp = os.path.join(root, 'research/image-picks.json'); picks = json.load(open(pp))
out = os.path.join(root, 'app/img'); os.makedirs(out, exist_ok=True)
for p in picks:
    tag = f"day{p['day']:02d}" + ("-f" if p.get('role') == 'fulfillment' else "")
    for suffix, w in (('', 1200), ('-sm', 480)):
        f = os.path.join(out, f"{tag}{suffix}.jpg")
        if not os.path.exists(f) or os.path.getsize(f) < 2000 or p.get('_refetch'):
            subprocess.run(['curl', '-sL', '--max-time', '60', '-o', f,
                            f"https://www.churchofjesuschrist.org/imgs/{p['id']}/full/!{w},/0/default"], check=True)
    p['file'] = tag; p['w'], p['h'] = Image.open(os.path.join(out, tag + '.jpg')).size
json.dump(picks, open(pp, 'w'), indent=1, ensure_ascii=False)
print('done', len(picks))
