"""Add surface (paved/unpaved) data and alternatives to routes.json.
Input: surf_rle.json {route_id: run-length string like "P12U30?3-4"} (200 m samples).
'-' = not on any mapped road -> counted as unpaved (unmapped tracks).
'?' = mapped road without surface info -> unknown.
"""
import json, math, re, sys, os
import xml.etree.ElementTree as ET
from collections import defaultdict

REPO = sys.argv[1]
RLE = json.load(open(sys.argv[2]))
R = json.load(open(os.path.join(REPO, 'data', 'routes-master.json')))

def dist(a, b):
    x = (b[1]-a[1]) * math.cos((a[0]+b[0])/2*math.pi/180); y = b[0]-a[0]
    return math.sqrt(x*x+y*y) * 111320

def segs_of(path):
    root = ET.parse(path).getroot()
    tag = lambda e: e.tag.split('}')[-1]
    segs = [[(float(p.get('lat')), float(p.get('lon'))) for p in s if tag(p) == 'trkpt'] for s in root.iter() if tag(s) == 'trkseg']
    if not any(segs):
        segs = [[(float(p.get('lat')), float(p.get('lon'))) for p in s if tag(p) == 'rtept'] for s in root.iter() if tag(s) == 'rte']
    return [s for s in segs if s]

def resample(segs, step):
    out = []
    for s in segs:
        acc = step
        for i in range(len(s)):
            if i: acc += dist(s[i-1], s[i])
            if acc >= step: out.append(s[i]); acc = 0
    return out

def unrle(s):
    return ''.join(c * int(n) for c, n in re.findall(r'([PU?\-])(\d+)', s))

for r in R:
    r.pop('surface', None); r.pop('surf', None); r.pop('sline', None)
    s = RLE.get(r['id'])
    if not s: continue
    s = unrle(s)
    if s.count('-') > 0.8*len(s): continue  # failed query
    P = s.count('P'); U = s.count('U') + s.count('-'); Q = s.count('?'); n = len(s) or 1
    known = P + U
    u = U / known if known else None
    cat = None
    if known >= 0.5 * n:
        cat = 'unpaved' if u >= 0.6 else 'paved' if u <= 0.25 else 'mixed'
    r['surf'] = {'p': round(100*P/n), 'u': round(100*U/n), 'q': round(100*Q/n), 'cat': cat}
    # coloured line: runs of P / U / ? along 200 m samples
    pts = resample(segs_of(os.path.join(REPO, 'gpx', r['id'] + '.gpx')), 200)
    m = min(len(pts), len(s))
    if abs(len(pts) - len(s)) > 3: print('sample mismatch', r['id'], len(pts), len(s))
    cls = ['U' if c == '-' else c for c in s[:m]]
    runs = []
    for i in range(m):
        if runs and runs[-1][0] == cls[i]: runs[-1][1].append(pts[i])
        else:
            if runs: runs[-1][1].append(pts[i])  # connect
            runs.append([cls[i], [pts[i]]])
    step = max(1, m // 250)
    r['sline'] = [[c, [[round(p[0], 4), round(p[1], 4)] for p in (ps[::step] + [ps[-1]])]] for c, ps in runs]

# alternatives: same event & day, different level/variant
LV = r'\b(hard|soft|extreme|normal|easy|medium|on-road|dirt|road|regular|enduro|original|on-off|intermediate|super adv)\b'
def key(r):
    n = r['name'].lower().replace('_', ' ')
    if not r['level']:
        m = re.sub(r' alt\b| ισως.*$|\(\d\)', '', n).strip(' ._-')
        return (r['region'], r['year'], 'variant', m)
    n = re.sub(r'_[0-9a-f]{8}-[0-9a-f-]{27,}', '', n)
    n = re.sub(r'\(\d\)|worksbike[ ._-]*experience|worksbike|by yamaha|heliotis|greekadvriders|- ', ' ', n)
    n = re.sub(LV, ' ', n); n = re.sub(r'[^a-zα-ω0-9]+', ' ', n).strip()
    return (r['region'], r['year'], r['day'], n)
G = defaultdict(list)
for r in R:
    k = key(r)
    if k: G[k].append(r['id'])
for r in R:
    r.pop('alts', None)
    k = key(r)
    if k and len(G[k]) > 1: r['alts'] = [i for i in G[k] if i != r['id']]

json.dump(R, open(os.path.join(REPO, 'data', 'routes-master.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('routes', len(R), 'with surface', sum(1 for r in R if 'surf' in r), 'with alts', sum(1 for r in R if 'alts' in r))
from collections import Counter
print(Counter(r.get('surf', {}).get('cat') for r in R))
print('master size', os.path.getsize(os.path.join(REPO, 'data', 'routes-master.json')))
