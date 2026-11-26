#!/usr/bin/env python3
"""Check Gospel Media Library usage rights for image ids.

Usage: check_image_rights.py <picks.json>   (list of {day,id,title,page,...}; updated in place)
Reads each image page's own asset data: ipCode, hideDownload, useInEntiretyRequired, creditLine.
Site logic (media JS): ipCode == "CODE_4" => "Church Use Only"; hideDownload => not downloadable.
OK for this project = not CODE_4, not hideDownload, and no "DO NOT COPY"/"Church use"/"purposes only" in the description.
"""
import json, re, subprocess, sys
p = sys.argv[1]; picks = json.load(open(p))
for it in picks:
    s = subprocess.run(['curl','-sL','--max-time','40',it['page']+'?lang=eng'],capture_output=True,text=True).stdout
    s = s.replace('\\"','"').replace('\\u0026','&')
    i = s.find('"id":"%s"' % it['id'])
    seg = s[max(0,i-3000):i+6000] if i>=0 else s
    def f(k, pat=r'("[^"]*"|true|false|null)'):
        m = re.search(r'"%s":%s' % (k, pat), seg); return json.loads(m.group(1)) if m else None
    it['ipCode'] = f('ipCode'); it['hideDownload'] = f('hideDownload'); it['useInEntiretyRequired'] = f('useInEntiretyRequired')
    m = re.search(r'"creditLine":\{"creditLine":"([^"]*)"', seg); it['creditLine'] = m.group(1) if m else ''
    bad = re.search(r'DO NOT COPY|Church use|purposes only|online viewing only', it.get('credit',''), re.I)
    it['ok'] = it['ipCode'] != 'CODE_4' and not it['hideDownload'] and not bad
    it.pop('flags', None)
    print(it['day'], it.get('role',''), it['ok'], it['ipCode'], it['hideDownload'], it['useInEntiretyRequired'], '|', it['creditLine'][:70], '|', it['title'][:45])
json.dump(picks, open(p,'w'), indent=1, ensure_ascii=False)
