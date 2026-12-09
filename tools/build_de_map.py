import json, math
R = {
 "SW": ("Güneybatı", "Südwest", "Southwest", "Baden-Württemberg", True, 0, 0, "#f2b134"),
 "RM": ("Ren-Main", "Rhein-Main", "Rhine-Main", "Hessen · Rheinland-Pfalz · Saarland", True, 0, 0, "#4f9be0"),
 "NRW": ("Ren-Ruhr", "Rhein-Ruhr", "Rhine-Ruhr", "Nordrhein-Westfalen", True, 0, 0, "#e0624f"),
 "BY": ("Bavyera", "Bayern", "Bavaria", "Bayern", False, 8, 150000, "#5fbf6b"),
 "N": ("Kuzey", "Nord", "North", "Hamburg · Bremen · Niedersachsen · Schleswig-Holstein", False, 14, 300000, "#7d6be0"),
 "O": ("Doğu", "Ost", "East", "Berlin · Brandenburg · Sachsen · Sachsen-Anhalt · Thüringen · Mecklenburg-Vorpommern", False, 20, 500000, "#2fb5a8"),
}
C = [ # id, name, region, lat, lon, size(1-3), hubs
 ("S","Stuttgart","SW",48.776,9.183,3,"road rail air"),("MA","Mannheim","SW",49.488,8.466,2,"road rail river"),
 ("KA","Karlsruhe","SW",49.007,8.404,2,"road rail river"),("HN","Heilbronn","SW",49.142,9.219,1,"road"),
 ("FR","Freiburg","SW",47.999,7.842,2,"road rail"),("UL","Ulm","SW",48.401,9.988,1,"road rail"),
 ("HD","Heidelberg","SW",49.398,8.672,1,"road"),("PF","Pforzheim","SW",48.892,8.694,1,"road"),
 ("RT","Reutlingen","SW",48.491,9.211,1,"road"),("KN","Konstanz","SW",47.660,9.175,1,"road"),
 ("M","München","BY",48.137,11.576,3,"road rail air"),("N","Nürnberg","BY",49.452,11.077,3,"road rail"),
 ("A","Augsburg","BY",48.366,10.898,2,"road rail"),("WU","Würzburg","BY",49.791,9.953,2,"road rail"),
 ("R","Regensburg","BY",49.013,12.102,2,"road river"),("IN","Ingolstadt","BY",48.766,11.425,1,"road"),
 ("BA","Bamberg","BY",49.898,10.902,1,"road"),("PA","Passau","BY",48.574,13.461,1,"road river"),
 ("RO","Rosenheim","BY",47.857,12.128,1,"road"),("BT","Bayreuth","BY",49.945,11.578,1,"road"),
 ("F","Frankfurt","RM",50.110,8.682,3,"road rail air"),("WI","Wiesbaden","RM",50.078,8.240,2,"road"),
 ("MZ","Mainz","RM",49.993,8.247,2,"road river"),("DA","Darmstadt","RM",49.873,8.651,1,"road"),
 ("KS","Kassel","RM",51.312,9.479,2,"road rail"),("KO","Koblenz","RM",50.356,7.598,1,"road river"),
 ("SB","Saarbrücken","RM",49.240,6.997,2,"road"),("KL","Kaiserslautern","RM",49.444,7.769,1,"road"),
 ("GI","Gießen","RM",50.584,8.678,1,"road"),("FD","Fulda","RM",50.551,9.676,1,"road"),("TR","Trier","RM",49.750,6.637,1,"road"),
 ("K","Köln","NRW",50.938,6.960,3,"road rail river air"),("D","Düsseldorf","NRW",51.227,6.774,3,"road rail air"),
 ("DO","Dortmund","NRW",51.514,7.468,3,"road rail"),("E","Essen","NRW",51.456,7.012,2,"road"),
 ("DU","Duisburg","NRW",51.434,6.762,2,"road rail river"),("BN","Bonn","NRW",50.737,7.098,2,"road"),
 ("MS","Münster","NRW",51.961,7.626,2,"road"),("BI","Bielefeld","NRW",52.021,8.535,2,"road"),
 ("AC","Aachen","NRW",50.776,6.084,2,"road"),("W","Wuppertal","NRW",51.256,7.150,1,"road"),("PB","Paderborn","NRW",51.719,8.754,1,"road"),
 ("HH","Hamburg","N",53.551,9.994,3,"road rail sea air"),("HB","Bremen","N",53.079,8.802,2,"road rail sea"),
 ("H","Hannover","N",52.376,9.732,3,"road rail air"),("KI","Kiel","N",54.323,10.123,2,"road sea"),
 ("HL","Lübeck","N",53.866,10.687,1,"road sea"),("OS","Osnabrück","N",52.279,8.047,1,"road"),
 ("BS","Braunschweig","N",52.269,10.521,2,"road"),("OL","Oldenburg","N",53.143,8.214,1,"road"),
 ("GOE","Göttingen","N",51.541,9.916,1,"road"),("WOB","Wolfsburg","N",52.423,10.787,1,"road rail"),("BHV","Bremerhaven","N",53.540,8.581,1,"road sea"),
 ("B","Berlin","O",52.520,13.405,3,"road rail air"),("L","Leipzig","O",51.340,12.375,3,"road rail air"),
 ("DD","Dresden","O",51.050,13.737,2,"road rail river"),("MD","Magdeburg","O",52.131,11.640,2,"road river"),
 ("EF","Erfurt","O",50.978,11.029,2,"road rail"),("HRO","Rostock","O",54.092,12.099,2,"road sea"),
 ("P","Potsdam","O",52.391,13.065,1,"road"),("C","Chemnitz","O",50.833,12.924,2,"road"),
 ("HAL","Halle","O",51.483,11.970,1,"road"),("J","Jena","O",50.927,11.589,1,"road"),
 ("CB","Cottbus","O",51.756,14.333,1,"road"),("SN","Schwerin","O",53.636,11.401,1,"road"),
]
E = """S HN A81;HN MA A6;MA HD A656;HD KA A5;KA PF A8;PF S A8;S UL A8;UL A A8;A M A8;KA FR A5;S RT B27;S KN A81;HN WU A81;
F DA A5;DA HD A5;MA DA A67;F WU A3;WU N A3;N IN A9;IN M A9;N R A3;R PA A3;R M A93;M RO A8;N BA A73;N BT A9;BT J A9;WU FD A7;
F WI A66;WI MZ A643;MZ DA A60;F GI A5;GI KS A5/A7;F FD A66;FD KS A7;KS GOE A7;MZ KO A61;F K A3;KO K A61;KO TR A1;TR SB A1;SB KL A6;KL MA A6;KL MZ A63;
K D A3;D DU A3;DU E A40;E DO A40;DO MS A1;MS OS A1;DO W A1;W K A1;K BN A555;K AC A4;DO PB A44;PB KS A44;BI DO A2;BI H A2;BI OS A33;PB BI A33;
OS HB A1;HB HH A1;HH KI A7;HH HL A1;H HH A7;H BS A2;BS WOB A39;BS MD A2;H GOE A7;HB OL A28;HB BHV A27;OL OS A29;H HB A27;
MD B A2;B P A10;B L A9;L HAL A14;HAL MD A14;L DD A14;DD C A4;C L A72;C J A4;J EF A4;EF KS A4/A7;EF BA A71/A73;B HRO A19;HRO HL A20;HH SN A24;SN B A24;B CB A13;CB DD A15/A13;DD B A13;J L A9"""
ids = {c[0]: c for c in C}
def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[3], a[4], b[3], b[4]))
    d = 2*6371*math.asin(math.sqrt(math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
    return d
links = []
for part in E.replace("\n", "").split(";"):
    a, b, lab = part.split()
    assert a in ids and b in ids, part
    km = round(hav(ids[a], ids[b]) * 1.22)
    links.append({"a": a, "b": b, "mode": "road", "label": lab, "km": max(km, 15)})
# connectivity check
adj = {c[0]: set() for c in C}
for l in links: adj[l["a"]].add(l["b"]); adj[l["b"]].add(l["a"])
seen, st = set(), ["S"]
while st:
    x = st.pop()
    if x in seen: continue
    seen.add(x); st += list(adj[x])
assert len(seen) == len(C), set(ids) - seen
old = json.load(open('data/map_de.json'))
out = {
 "schema": 1,
 "country": {"id": "DE", "name": {"tr": "Almanya", "de": "Deutschland", "en": "Germany"}, "currency": "EUR",
              "outline": old["outline"], "attribution": "Şehir koordinatları ve otoyol adları kamuya açık bilgiler; km değerleri yaklaşık (kuş uçuşu × 1,22). Harita verisi eklenirse: © OpenStreetMap katkıcıları."},
 "regions": [{"id": k, "name": {"tr": v[0], "de": v[1], "en": v[2]}, "states": v[3], "color": v[7],
              "startable": v[4], "unlock": {"level": v[5], "price": v[6]}} for k, v in R.items()],
 "cities": [{"id": c[0], "name": c[1], "region": c[2], "lat": c[3], "lon": c[4], "size": c[5], "hubs": c[6].split()} for c in C],
 "links": links,
 "notes": {
   "regionShapes": "Bölge alanlarını şehirlerin Voronoi hücrelerinden (ülke ana hattına kırpılarak) hesapla; resmi eyalet sınırı gerekmiyor.",
   "hubs": "road dışındaki hub'lar (rail, sea, river, air) ileride tren/gemi/uçak modları için. Şimdilik sadece road kullanılır.",
   "km": "Yaklaşık değerler; dengeyi bozmaz. İleride OSRM gibi bir kaynakla bir kez hesaplanıp güncellenebilir."
 }
}
json.dump(out, open('data/map_de_full.json', 'w'), ensure_ascii=False, indent=1)
world = {
 "schema": 1,
 "countries": [
  {"id": "DE", "status": "active", "map": "map_de_full.json", "currency": "EUR"},
  {"id": "AT", "status": "planned", "currency": "EUR"}, {"id": "NL", "status": "planned", "currency": "EUR"},
  {"id": "PL", "status": "planned", "currency": "PLN"}, {"id": "FR", "status": "planned", "currency": "EUR"},
  {"id": "TR", "status": "planned", "currency": "TRY"}],
 "transfer": {"note": "Ülkeler arası para aktarımı: gerçek hayattaki gibi limitli ve kesintili.",
              "feeRate": 0.08, "minFee": 500, "dailyLimitShareOfNetWorth": 0.15, "cooldownHours": 24},
 "transportModes": [
  {"id": "road", "status": "active", "vehicles": ["van", "lkw75", "lkw18"]},
  {"id": "courier", "status": "planned", "note": "Şehir içi motorlu kurye; kısa, hızlı mini görevler"},
  {"id": "rail", "status": "planned", "note": "rail hub'ları arasında, büyük hacim, yavaş"},
  {"id": "sea", "status": "planned", "note": "sea hub'ları ve ülkeler arası"},
  {"id": "air", "status": "planned", "note": "air hub'ları, pahalı ve hızlı, ekspres"}]
}
json.dump(world, open('data/world.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(C), "şehir", len(links), "bağlantı", Counter(c[2] for c in C))
print("örnek km:", [(l["a"], l["b"], l["km"]) for l in links[:6]])
