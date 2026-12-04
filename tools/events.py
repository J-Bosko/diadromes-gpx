"""Clean titles and event grouping for routes.json. Usage: events.py <repo>"""
import json, os, sys
REPO = sys.argv[1]
P = os.path.join(REPO, 'data', 'routes-master.json')
R = json.load(open(P)); I = {r['id']: r for r in R}

# event id: (title, [route ids])
EV = {
 'agrafa-2021':   ('Άγραφα 2021', ['r000','r001','r002']),
 'agrafa-2022':   ('Άγραφα 2022', ['r003','r004','r005','r006']),
 'olympos-2023':  ('Όλυμπος 2023', ['r010','r011','r012','r013']),
 'olympos-lempf-2025': ('Όλυμπος LEMPF 2025', ['r014','r015']),
 'advtroffy-2026': ('AdvTroffy 2026 · Όλυμπος', ['r016','r017']),
 'advtroffy-2023': ('AdvTroffy 2023 · Καλάβρυτα – Ορεινή Αρκαδία', ['r059','r058']),
 'argolida':      ('Αργολίδα', ['r020','r021']),
 'athina-livadia':('Αθήνα – Λιβαδειά', ['r019']),
 'athina-itea':   ('Αθήνα – Ιτέα', ['r018']),
 'pozar-2025':    ('Πόζαρ – Αριδαία 2025', ['r022','r023','r024','r025']),
 'asia':          ('Ασία', ['r026']),
 'attica-2024':   ('Αττική 2024', ['r030','r031','r029']),
 'attica-2025':   ('Αττική 2025 · Γεράνεια', ['r049']),
 'attica-2026':   ('Αττική 2026 · Σαλαμίνα', ['r050']),
 'attica-feb-2021': ('Αττική Φεβρουάριος 2021', ['r035','r033']),
 'west-attica':   ('Δυτική Αττική', ['r034','r048','r028']),
 'dervenochoria': ('Δερβενοχώρια Trail Ride', ['r032']),
 'parnitha-2020': ('Γύρος Πάρνηθας 2020', ['r036']),
 'teo-2020':      ('TEO WRF Sakeland 2020', ['r037']),
 'diadromi':      ('Αττική · σύντομη διαδρομή', ['r027']),
 'borders-2021':  ('Adventure Borders 2021 · Κόνιτσα', ['r007','r008','r009']),
 'vardousia-2021':('Βαρδούσια Adventure Tour 2021', ['r038']),
 'gardiki-2026':  ('Γαρδίκι 2026', ['r039']),
 'ladonas':       ('Λάδωνας Adventure Tour', ['r070','r041','r040','r042','r071','r093']),
 'geraneia':      ('Γεράνεια – Ψάθα – Βίλια', ['r043']),
 'diakofto':      ('Διακοπτό LEMPF', ['r044','r045','r046','r047']),
 'tet':           ('TET Ελλάδα (Trans Euro Trail)', ['r051']),
 'kyrgyzstan':    ('Ελλάδα – Κιργιστάν', ['r052','r068']),
 'epidavros':     ('Μονοήμερη Επίδαυρος LEMPF', ['r053','r054']),
 'grammos-2024':  ('Ιωάννινα – Νεστόριο – Γράμμος 2024', ['r055','r056']),
 'evia-2026':     ('Εύβοια 2026', ['r060','r061','r062','r063','r066','r064','r065']),
 'evia-2023':     ('Εύβοια 2023', ['r067']),
 'koziakas-2025': ('Κόζιακας – Βερλίγκα 2025', ['r069']),
 'mediterranean': ('Μεσόγειος', ['r072']),
 'mykonos-2023':  ('Μύκονος 2023', ['r074','r075','r073']),
 'tinos-2023':    ('Τήνος 2023', ['r125','r126','r124']),
 'nafpaktia-2025':('Ναυπακτία 2025', ['r077','r076','r080','r079','r078']),
 'kravara-2026':  ('Κράβαρα Hard Ride 2026 · Ναυπακτία', ['r081','r082','r084','r083','r085','r086']),
 'souniada':      ('Σουνιάδα', ['r087','r088']),
 'south-evia-lempf': ('Νότια Εύβοια 50/50 LEMPF', ['r089','r090']),
 'south-evia-art':('Νότια Εύβοια ART', ['r091','r092']),
 'limnes-2022':   ('Λίμνες Ορεινής Κορινθίας 2022', ['r094','r095']),
 'sarantapicho':  ('Scramble Σαρανταπήχο', ['r096']),
 'pelion-2026':   ('Πήλιο 2026', ['r097','r099','r098']),
 'pindos-2024':   ('Πίνδος 2024', ['r101','r100','r102','r104','r103','r057']),
 'parnassos-2023':('Παρνασσός – Γκιώνα 2023', ['r106','r105','r107']),
 'pavliani-2022': ('Παύλιανη 2022', ['r109','r108','r110']),
 'ebike-2022':    ('Παύλιανη με e-bike 2022', ['r111','r112','r113']),
 'pavliani-lempf':('Παύλιανη – Πάντα Βρέχει – Πλαστήρα LEMPF', ['r114','r115']),
 'peloponnisos-2024': ('Γύρος Πελοποννήσου 2024', ['r116']),
 '5ethnes':       ('5 Έθνες Adventure Tour', ['r117']),
 'penteli':       ('Πεντέλη', ['r118','r119']),
 'penteli-marathon': ('Πεντέλη – Μαραθώνας LEMPF', ['r120']),
 'sperchiada-2023': ('Σπερχειάδα Adventure Tour 2023', ['r122','r121','r123']),
 'tzoumerka-2026':('Τζουμέρκα LEMPF 2026', ['r127','r128','r129']),
 'phrame':        ('Φράμε τα βουνά · Τριχωνίδα – Άγραφα – Πλαστήρα', ['r130','r131','r132']),
 'tunisia':       ('Τυνησία', ['r133']),
 'ymittos':       ('Υμηττός', ['r137','r134','r136','r135']),
 'karpenisi':     ('Αθανάσιος Διάκος – Καρπενήσι', ['r138']),
 'nafplio-2026':  ('Ναύπλιο 2026', ['r140','r139','r142','r141']),
 'taigetos-2024': ('Ταΰγετος – Μάνη – Πάρνωνας 2024', ['r144','r143']),
}
# variant label per route (shown after day); default = level
VAR = {
 'r029': 'Hard · Δερβενοχώρια Trail', 'r031': 'Soft',
 'r034': 'Worksbike Adventure Tour', 'r048': 'Καταγραφή', 'r028': 'ADV Attica',
 'r035': 'Μέρος 1', 'r033': 'Μέρος 2',
 'r008': 'Μέρος 1', 'r009': 'Μέρος 2 · Βίσσανη – Κόνιτσα',
 'r041': 'Original (για GPS)', 'r040': 'On/Off (για GPS)', 'r042': 'Original & ADV (για κινητά)',
 'r070': 'Original', 'r071': 'Original', 'r093': 'Επιστροφή Αθήνα',
 'r044': '', 'r045': 'Βασική', 'r046': 'Εναλλακτική με λίγο χώμα', 'r047': 'Εναλλακτική με περισσότερο χώμα',
 'r064': 'Soft (νέα έκδοση)', 'r065': 'Soft (νέα έκδοση)', 'r066': 'Hard (νέα έκδοση)',
 'r020': 'Διαδρομή 2', 'r021': 'Διαδρομή 3',
 'r052': 'Ελλάδα → Κιργιστάν', 'r068': 'Κιργιστάν → Ελλάδα',
 'r087': 'Heliotis 2023', 'r088': 'Worksbike Experience by Yamaha',
 'r091': 'Intermediate', 'r092': 'Super Advanced',
 'r104': 'Soft · Ιωάννινα – Ιωάννινα', 'r103': 'Hard · Ιωάννινα – Ιωάννινα', 'r057': 'Ιωάννινα → Αθήνα',
 'r107': 'Επιστροφή Αθήνα',
 'r111': 'Παύλιανη 1', 'r112': 'Παύλιανη – Τζίρος', 'r113': 'Φιλοκτήτης',
 'r118': 'Friendly · Πέτρα', 'r119': 'Ραπεντώσα',
 'r128': 'Τζουμέρκα → Αθήνα', 'r129': 'Τζουμέρκα → Αθήνα (εναλλακτική)',
 'r132': 'Ελατάκος → Καρπενήσι',
 'r137': 'Κλασικός χωμάτινος γύρος', 'r134': 'Γύρος με μονοπάτια', 'r136': 'Μονοπατάδα', 'r135': 'Υμηττόγυρος μονοπατάτος',
 'r014': 'Dirt', 'r015': 'Regular',
 'r089': '', 'r090': '',
}
DAYFIX = {'r058': 'Κυριακή', 'r059': 'Σάββατο', 'r016': 'Σάββατο', 'r017': 'Κυριακή', 'r022': 'Σάββατο', 'r023': 'Σάββατο', 'r024': 'Κυριακή', 'r025': 'Κυριακή'}

seen = set()
events = []
for eid, (title, ids) in EV.items():
    for order, i in enumerate(ids):
        assert i in I, i
        assert i not in seen, i
        seen.add(i)
        r = I[i]
        r['event'] = eid; r['eorder'] = order
        day = DAYFIX.get(i, r['day'] or '')
        var = VAR.get(i, r['level'] or '')
        r['variant'] = ' · '.join(x for x in [day, var] if x)
        r['title'] = title + (' · ' + r['variant'] if r['variant'] else '')
    rs = [I[i] for i in ids]
    years = sorted({r['year'] for r in rs if r['year']})
    events.append({'id': eid, 'title': title, 'routes': ids,
                   'org': next((r['org'] for r in rs if r['org']), ''),
                   'year': years[-1] if years else None})
missing = [r['id'] for r in R if r['id'] not in seen]
assert not missing, missing
json.dump(R, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(events, open(os.path.join(REPO, 'events.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('events', len(events), 'routes', len(R))
for r in R[:5]: print(r['title'])
