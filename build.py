"""Generates index.html for the World Flags quiz. Single self-contained file."""

# (name, iso2 lowercase for flagcdn)
DATA = {
"Africa": [
("Algeria","dz"),("Angola","ao"),("Benin","bj"),("Botswana","bw"),("Burkina Faso","bf"),
("Burundi","bi"),("Cabo Verde","cv"),("Cameroon","cm"),("Central African Republic","cf"),
("Chad","td"),("Comoros","km"),("Republic of the Congo","cg"),("DR Congo","cd"),
("Ivory Coast","ci"),("Djibouti","dj"),("Egypt","eg"),("Equatorial Guinea","gq"),
("Eritrea","er"),("Eswatini","sz"),("Ethiopia","et"),("Gabon","ga"),("Gambia","gm"),
("Ghana","gh"),("Guinea","gn"),("Guinea-Bissau","gw"),("Kenya","ke"),("Lesotho","ls"),
("Liberia","lr"),("Libya","ly"),("Madagascar","mg"),("Malawi","mw"),("Mali","ml"),
("Mauritania","mr"),("Mauritius","mu"),("Morocco","ma"),("Mozambique","mz"),("Namibia","na"),
("Niger","ne"),("Nigeria","ng"),("Rwanda","rw"),("Sao Tome and Principe","st"),
("Senegal","sn"),("Seychelles","sc"),("Sierra Leone","sl"),("Somalia","so"),
("South Africa","za"),("South Sudan","ss"),("Sudan","sd"),("Tanzania","tz"),("Togo","tg"),
("Tunisia","tn"),("Uganda","ug"),("Zambia","zm"),("Zimbabwe","zw"),
],
"Asia": [
("Afghanistan","af"),("Armenia","am"),("Azerbaijan","az"),("Bahrain","bh"),("Bangladesh","bd"),
("Bhutan","bt"),("Brunei","bn"),("Cambodia","kh"),("China","cn"),("Cyprus","cy"),
("Georgia","ge"),("India","in"),("Indonesia","id"),("Iran","ir"),("Iraq","iq"),
("Israel","il"),("Japan","jp"),("Jordan","jo"),("Kazakhstan","kz"),("Kuwait","kw"),
("Kyrgyzstan","kg"),("Laos","la"),("Lebanon","lb"),("Malaysia","my"),("Maldives","mv"),
("Mongolia","mn"),("Myanmar","mm"),("Nepal","np"),("North Korea","kp"),("Oman","om"),
("Pakistan","pk"),("Palestine","ps"),("Philippines","ph"),("Qatar","qa"),
("Saudi Arabia","sa"),("Singapore","sg"),("South Korea","kr"),("Sri Lanka","lk"),
("Syria","sy"),("Taiwan","tw"),("Tajikistan","tj"),("Thailand","th"),("Timor-Leste","tl"),
("Turkey","tr"),("Turkmenistan","tm"),("United Arab Emirates","ae"),("Uzbekistan","uz"),
("Vietnam","vn"),("Yemen","ye"),
],
"Europe": [
("Albania","al"),("Andorra","ad"),("Austria","at"),("Belarus","by"),("Belgium","be"),
("Bosnia and Herzegovina","ba"),("Bulgaria","bg"),("Croatia","hr"),("Czechia","cz"),
("Denmark","dk"),("Estonia","ee"),("Finland","fi"),("France","fr"),("Germany","de"),
("Greece","gr"),("Hungary","hu"),("Iceland","is"),("Ireland","ie"),("Italy","it"),
("Kosovo","xk"),("Latvia","lv"),("Liechtenstein","li"),("Lithuania","lt"),("Luxembourg","lu"),
("Malta","mt"),("Moldova","md"),("Monaco","mc"),("Montenegro","me"),("Netherlands","nl"),
("North Macedonia","mk"),("Norway","no"),("Poland","pl"),("Portugal","pt"),("Romania","ro"),
("Russia","ru"),("San Marino","sm"),("Serbia","rs"),("Slovakia","sk"),("Slovenia","si"),
("Spain","es"),("Sweden","se"),("Switzerland","ch"),("Ukraine","ua"),
("United Kingdom","gb"),("Vatican City","va"),
],
"North America": [
("Antigua and Barbuda","ag"),("Bahamas","bs"),("Barbados","bb"),("Belize","bz"),
("Canada","ca"),("Costa Rica","cr"),("Cuba","cu"),("Dominica","dm"),
("Dominican Republic","do"),("El Salvador","sv"),("Grenada","gd"),("Guatemala","gt"),
("Haiti","ht"),("Honduras","hn"),("Jamaica","jm"),("Mexico","mx"),("Nicaragua","ni"),
("Panama","pa"),("Saint Kitts and Nevis","kn"),("Saint Lucia","lc"),
("Saint Vincent and the Grenadines","vc"),("Trinidad and Tobago","tt"),
("United States","us"),
],
"South America": [
("Argentina","ar"),("Bolivia","bo"),("Brazil","br"),("Chile","cl"),("Colombia","co"),
("Ecuador","ec"),("Guyana","gy"),("Paraguay","py"),("Peru","pe"),("Suriname","sr"),
("Uruguay","uy"),("Venezuela","ve"),
],
"Oceania": [
("Australia","au"),("Fiji","fj"),("Kiribati","ki"),("Marshall Islands","mh"),
("Micronesia","fm"),("Nauru","nr"),("New Zealand","nz"),("Palau","pw"),
("Papua New Guinea","pg"),("Samoa","ws"),("Solomon Islands","sb"),("Tonga","to"),
("Tuvalu","tv"),("Vanuatu","vu"),
],
}

REGION_ORDER = ["Africa","Asia","Europe","North America","South America","Oceania"]
SHORT = {"Africa":"Africa","Asia":"Asia","Europe":"Europe","North America":"N. America",
         "South America":"S. America","Oceania":"Oceania"}
REGION_COLORS = {"Africa":"#D2A24B","Asia":"#CB6E5A","Europe":"#6E9DA6","North America":"#7FA178",
                 "South America":"#CC8B63","Oceania":"#9A7BB0"}

import json
countries = []
for r in REGION_ORDER:
    for name, code in DATA[r]:
        countries.append({"n": name, "c": code, "r": r})

print("Total countries:", len(countries))
codes = [c["c"] for c in countries]
assert len(codes) == len(set(codes)), "Duplicate code!"

DATA_JS = json.dumps(countries, ensure_ascii=False)
ORDER_JS = json.dumps(REGION_ORDER, ensure_ascii=False)
SHORT_JS = json.dumps(SHORT, ensure_ascii=False)
COLORS_JS = json.dumps(REGION_COLORS, ensure_ascii=False)

HTML = open("template.html", encoding="utf-8").read()
HTML = (HTML
    .replace("/*__DATA__*/", DATA_JS)
    .replace("/*__ORDER__*/", ORDER_JS)
    .replace("/*__SHORT__*/", SHORT_JS)
    .replace("/*__COLORS__*/", COLORS_JS))
open("index.html", "w", encoding="utf-8").write(HTML)
print("Wrote index.html", len(HTML), "bytes")
