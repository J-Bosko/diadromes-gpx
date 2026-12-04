"""Build i18n-en.json: Greek text on the page -> English.
UI phrases are listed here; route/event/region names are translated piece by piece
from the place-name table below. Usage: python3 tools/i18n.py (from the repo root)."""
import json, re

UI = {
 "Διαδρομές Adventure GPX": "Adventure GPX Routes",
 "Πάτα μια πινέζα στον χάρτη ή διάλεξε περιοχή και επίπεδο, άνοιξε μια διαδρομή και κατέβασε το GPX για το GPS ή το κινητό σου.": "Tap a pin on the map or pick a region and level, open a route and download the GPX for your GPS or phone.",
 "Περιοχές": "Regions", "Φίλτρα": "Filters", "Χώμα ή άσφαλτος": "Paved or unpaved",
 "Άσφαλτος": "Paved", "Χώμα & άσφαλτος": "Paved & unpaved", "Χώμα": "Unpaved", "Τουλάχιστον": "At least", "χώμα": "unpaved",
 "Αναζήτηση": "Search", "π.χ. Άγραφα, Όλυμπος, LEMPF": "e.g. Agrafa, Olympus, LEMPF",
 "Επίπεδο": "Level", "Μέγιστη απόσταση": "Maximum distance", "όλες": "all", "Ανάγλυφο": "Terrain",
 "Μόνο ορεινές (πάνω από 1.200 m)": "Mountain routes only (above 1,200 m)", "Μόνο κυκλικές": "Loops only",
 "Διοργάνωση": "Organiser", "Όλες": "All", "Ταξινόμηση": "Sort", "Ανά περιοχή": "By region",
 "Απόσταση ↑": "Distance ↑", "Απόσταση ↓": "Distance ↓", "Ανάβαση ↓": "Climb ↓", "Περισσότερο χώμα": "Most unpaved",
 "Περισσότερη άσφαλτος": "Most paved", "Νεότερες πρώτα": "Newest first", "Χάρτης με τις διαδρομές": "Map of the routes",
 "Ανώνυμα στατιστικά επισκέψεων (GoatCounter), χωρίς cookies. Χάρτες ©": "Anonymous visit statistics (GoatCounter), no cookies. Maps ©",
 "Αττική": "Attica", "Εύβοια": "Evia", "Πελοπόννησος": "Peloponnese", "Στερεά Ελλάδα – Βουνά": "Central Greece – Mountains",
 "Ήπειρος – Πίνδος": "Epirus – Pindus", "Θεσσαλία & Βόρεια Ελλάδα": "Thessaly & Northern Greece", "Νησιά": "Islands", "Μεγάλα ταξίδια": "Long trips",
 "Εύκολη": "Easy", "Μεσαία": "Medium", "Δύσκολη": "Hard", "Πολύ δύσκολη": "Very hard",
 "Υψομετρικό προφίλ. Πέρασε το δάχτυλο ή το ποντίκι για να δεις το σημείο στον χάρτη.": "Elevation profile. Move your finger or mouse over it to see the point on the map.",
 "Χωρίς στοιχεία": "No data", "Κυκλική": "Loop", "Τοπογραφικός": "Topographic", "Οδικός": "Road map",
 "Ομάδα (πάτα για zoom)": "Group (tap to zoom)", "1 εκδήλωση": "1 event", "1 διαδρομή": "1 route", "Διαδρομή": "Route",
 "Καμία διαδρομή δεν ταιριάζει. Χαλάρωσε κάποιο φίλτρο.": "No route matches. Try relaxing a filter.",
 "Όλες οι διαδρομές της εκδήλωσης": "All routes of this event", "(αυτή)": "(this one)", "Κλείσιμο ✕": "Close ✕",
 "χιλιόμετρα": "kilometres", "ανάβαση m": "climb m", "μέγ. υψόμετρο m": "max altitude m", "Λήψη GPX": "Download GPX",
 "Άνοιγμα σε εφαρμογή": "Open in app", "Κοινοποίηση": "Share", "Αφετηρία στο Maps": "Start in Maps",
 "Στο iPhone: μετά τη λήψη άνοιξε το αρχείο από τα": "On iPhone: after downloading, open the file from", "Αρχεία → Λήψεις": "Files → Downloads",
 ", πάτα": ", tap", "και διάλεξε OsmAnd, Garmin, Gaia κ.λπ.": "and choose OsmAnd, Garmin, Gaia etc.",
 "Το «Άνοιγμα σε εφαρμογή» σού δείχνει τις εφαρμογές που ανοίγουν GPX (OsmAnd, Locus κ.λπ.). Αν δεν βγει καμία, το αρχείο απλώς κατεβαίνει και το ανοίγεις από τις Λήψεις.": "“Open in app” hands the GPX to an app that opens it (OsmAnd, Locus etc.). If there is none, the file just downloads and you open it from Downloads.",
 "Οδόστρωμα": "Surface", "Χάραξη": "Track", "Χάραξη ανά οδόστρωμα": "Track by surface", "ανά οδόστρωμα": "by surface", "Υψομετρικό προφίλ": "Elevation profile",
 "Πέρασε το δάχτυλο πάνω από το προφίλ": "Move your finger over the profile", "Το αρχείο δεν έχει υψομετρικά δεδομένα.": "The file has no elevation data.",
 "Δεν αναφέρεται": "Not stated", "Ημέρα": "Day", "Τύπος": "Type", "Έτος": "Year", "Αφετηρία": "Start", "Waypoints": "Waypoints",
 "Ο σύνδεσμος αντιγράφηκε.": "Link copied.", "Κάνε επικόλληση (Ctrl+V) όπου θέλεις να τον στείλεις.": "Paste it (Ctrl+V) wherever you want to send it.",
 "Σύνδεσμος:": "Link:", "Χιλιόμετρο": "Kilometre", "Υψόμετρο": "Altitude", "περιοχές": "regions", "km στην Ελλάδα": "km in Greece",
 "διαδρομές": "routes", "εκδηλώσεις": "events", "Δεν φόρτωσαν οι διαδρομές. Ανανέωσε τη σελίδα.": "The routes did not load. Refresh the page.",
 "Κύριο μενού": "Main menu", "Μεγέθυνση": "Zoom in", "Σμίκρυνση": "Zoom out",
 "Δεν άνοιξε. Κατέβασε το GPX και άνοιξέ το από τις Λήψεις.": "It did not open. Download the GPX and open it from Downloads.",
 "χωρίς υψομετρικά": "no elevation data", "Χάρτης της διαδρομής": "Route map",
}

# place names and words used in titles, regions and variants
W = {
 "Άγραφα":"Agrafa","Ευρυτανία":"Evrytania","Ήπειρος":"Epirus","Κόνιτσα":"Konitsa","σύνορα":"borders","Όλυμπος":"Olympus","Πιερία":"Pieria",
 "Αθήνα":"Athens","Ιτέα":"Itea","Βοιωτία":"Boeotia","Φωκίδα":"Phocis","Λιβαδειά":"Livadeia","Ναύπλιο":"Nafplio","Αργολίδα":"Argolis",
 "Κορινθία":"Corinthia","Αριδαία":"Aridaia","Πόζαρ":"Pozar","Καϊμάκτσαλάν":"Kaimaktsalan","Ασία":"Asia","Αττική":"Attica",
 "Δερβενοχώρια":"Dervenochoria","Πάρνηθα":"Parnitha","Βαρδούσια":"Vardousia","Γαρδίκι":"Gardiki","Γεράνεια":"Gerania","Ορεινή Κορινθία":"Mountainous Corinthia",
 "Ψάθα":"Psatha","Βίλια":"Vilia","Διακοπτό":"Diakopto","Αιγιάλεια":"Aigialeia","Καλάβρυτα":"Kalavryta","Δυτ. Αττική":"West Attica","Δυτική Αττική":"West Attica",
 "Σαλαμίνα":"Salamina","Ελλάδα":"Greece","Κιργιστάν":"Kyrgyzstan","Επίδαυρος":"Epidaurus","Ιωάννινα":"Ioannina","Νεστόριο":"Nestorio","Γράμμος":"Grammos",
 "Ορεινή Αρκαδία":"Mountainous Arcadia","Αρκαδία":"Arcadia","Κεντρική Εύβοια":"Central Evia","Κεντρική":"Central","Βόρεια Εύβοια":"North Evia","Εύβοια":"Evia",
 "Κόζιακας":"Koziakas","Βερλίγκα":"Verligka","Τρίκαλα":"Trikala","Λάδωνας":"Ladonas","Μεσόγειος":"Mediterranean","Μύκονος":"Mykonos",
 "Ναυπακτία":"Nafpaktia","Κράβαρα":"Kravara","Νότια Αττική":"South Attica","Σούνιο":"Sounio","Νότια Εύβοια":"South Evia","Λίμνες":"Limnes",
 "Σαρανταπήχο":"Sarantapicho","Πήλιο":"Pelion","Πίνδος":"Pindus","Ζαγόρι":"Zagori","Παρνασσός":"Parnassos","Γκιώνα":"Giona","Παύλιανη":"Pavliani",
 "Οίτη":"Oiti","Πελοπόννησος":"Peloponnese","Πεντέλη":"Penteli","Ραπεντώσα":"Rapentosa","Μαραθώνας":"Marathon","Σπερχειάδα":"Sperchiada",
 "Τυμφρηστός":"Tymfristos","Φθιώτιδα":"Phthiotis","Τήνος":"Tinos","Τζουμέρκα":"Tzoumerka","Τριχωνίδα":"Trichonida","Πλαστήρα":"Plastira",
 "Τυνησία":"Tunisia","Υμηττός":"Hymettus","Καρπενήσι":"Karpenisi","Αθανάσιος Διάκος":"Athanasios Diakos","Ελατάκος":"Elatakos","Βίσσανη":"Vissani",
 "Πέτρα":"Petra","Τζίρος":"Tziros","Φιλοκτήτης":"Philoctetes","Πάντα Βρέχει":"Panta Vrechei","Σουνιάδα":"Souniada",
 "Ημέρα":"Day","Σάββατο":"Saturday","Κυριακή":"Sunday","Μέρος":"Part","Διαδρομή":"Route","Καταγραφή":"Recorded track","Βασική":"Main",
 "Εναλλακτική με λίγο χώμα":"Alternative with a little dirt","Εναλλακτική με περισσότερο χώμα":"Alternative with more dirt",
 "Επιστροφή Αθήνα":"Return to Athens","Γύρος με μονοπάτια":"Loop with trails","Κλασικός χωμάτινος γύρος":"Classic dirt loop",
 "Μονοπατάδα":"Trail ride","Υμηττόγυρος μονοπατάτος":"Hymettus trail loop","(νέα έκδοση)":"(new version)","(για GPS)":"(for GPS)",
 "(για κινητά)":"(for phones)","(εναλλακτική)":"(alternative)","(πολυήμερο ταξίδι)":"(multi-day trip)","Φεβρουάριος":"February",
 "σύντομη διαδρομή":"short route","Γύρος Πάρνηθας":"Parnitha loop","Γύρος Πελοποννήσου":"Tour of the Peloponnese","Μονοήμερη":"One-day",
 "με e-bike":"by e-bike","Φράμε τα βουνά":"Frame ta vouna","5 Έθνες":"5 Nations","Λίμνες Ορεινής Κορινθίας":"Lakes of Mountainous Corinthia",
 "TET Ελλάδα":"TET Greece","Ορεινή Κορινθία / Αρκαδία":"Mountainous Corinthia / Arcadia",
 "50/50 άσφαλτος-χώμα":"50/50 paved-unpaved",
 "Ταΰγετος":"Taygetus","Μάνη":"Mani","Πάρνωνας":"Parnon","Σπάρτη":"Sparta",
 "Στερεά Ελλάδα – Βουνά":"Central Greece – Mountains","Θεσσαλία & Βόρεια Ελλάδα":"Thessaly & Northern Greece","Μεγάλα ταξίδια":"Long trips","Νησιά":"Islands","Ήπειρος – Πίνδος":"Epirus – Pindus","Χώμα & άσφαλτος":"Paved & unpaved",
}
WK = sorted(W, key=len, reverse=True)
def tr(t):
    if t in UI: return UI[t]
    if t in W: return W[t]
    out = t
    for k in WK:
        out = re.sub(r'(?<![\wͰ-Ͽ])' + re.escape(k) + r'(?![\wͰ-Ͽ])', W[k], out)
    return out

R = json.load(open('data/routes-master.json')); E = json.load(open('events.json'))
D = dict(UI)
texts = set()
for r in R:
    for k in ('title', 'region', 'variant', 'level'): texts.add(r.get(k) or '')
    texts.add(r['region'] + ' · ' + r['group'])
for e in E: texts.add(e['title'])
texts.discard('')
left = []
for t in sorted(texts):
    en = tr(t); D[t] = en
    if re.search(r'[Ͱ-Ͽ]', en): left.append((t, en))
json.dump(D, open('i18n-en.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('entries', len(D)); print('untranslated:', left[:30])
