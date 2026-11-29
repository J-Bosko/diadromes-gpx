"""Build the files the page loads from data/routes-master.json.
routes.json  = light list (cards, map pins, filters)
d/<id>.json  = per-route detail (full line, surface line, elevation profile)
Usage: python3 tools/build.py   (run from the repo root)"""
import json, os
M = json.load(open('data/routes-master.json'))
os.makedirs('d', exist_ok=True)
DETAIL = ('sline', 'prof', 'profc')
light = []
for r in M:
    det = {k: r[k] for k in DETAIL if k in r}
    det['line'] = r['line']
    json.dump(det, open(f"d/{r['id']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    l = {k: v for k, v in r.items() if k not in DETAIL}
    pts = sum(len(s) for s in r['line'])
    step = max(1, pts // 120)
    l['line'] = [s[::step] + [s[-1]] for s in r['line'] if s]
    l['hasProf'] = bool(r.get('prof'))
    light.append(l)
json.dump(light, open('routes.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('routes.json', os.path.getsize('routes.json'), 'details', len(M))
