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

# Baseline difficulty 1 (very easy) .. 5 (very hard). Factors: how widely
# recognized the country is + how distinctive vs. look-alike its flag is
# (e.g. Chad/Romania, Arab tricolors, Nordic crosses, Central American
# blue-white-blue, Slavic tricolors, pan-African verticals).
DIFF = {
# Africa
"dz":3,"ao":3,"bj":4,"bw":4,"bf":4,"bi":4,"cv":4,"cm":4,"cf":5,"td":5,"km":5,
"cg":5,"cd":4,"ci":5,"dj":5,"eg":3,"gq":5,"er":4,"sz":4,"et":3,"ga":5,"gm":5,
"gh":3,"gn":5,"gw":5,"ke":2,"ls":4,"lr":4,"ly":3,"mg":4,"mw":4,"ml":5,"mr":4,
"mu":4,"ma":3,"mz":3,"na":4,"ne":5,"ng":2,"rw":4,"st":5,"sn":4,"sc":4,"sl":5,
"so":3,"za":2,"ss":4,"sd":4,"tz":3,"tg":4,"tn":3,"ug":3,"zm":4,"zw":3,
# Asia
"af":4,"am":4,"az":4,"bh":4,"bd":3,"bt":3,"bn":4,"kh":3,"cn":1,"cy":3,"ge":3,
"in":1,"id":3,"ir":3,"iq":4,"il":1,"jp":1,"jo":4,"kz":3,"kw":4,"kg":4,"la":4,
"lb":2,"my":3,"mv":4,"mn":3,"mm":4,"np":2,"kp":3,"om":4,"pk":2,"ps":4,"ph":3,
"qa":4,"sa":2,"sg":3,"kr":2,"lk":3,"sy":4,"tw":3,"tj":5,"th":3,"tl":5,"tr":2,
"tm":4,"ae":4,"uz":4,"vn":2,"ye":4,
# Europe
"al":2,"ad":4,"at":3,"by":4,"be":3,"ba":3,"bg":4,"hr":3,"cz":4,"dk":3,"ee":4,
"fi":3,"fr":1,"de":1,"gr":2,"hu":4,"is":3,"ie":2,"it":1,"xk":3,"lv":4,"li":4,
"lt":4,"lu":4,"mt":3,"md":4,"mc":5,"me":4,"nl":2,"mk":3,"no":2,"pl":2,"pt":2,
"ro":4,"ru":2,"sm":4,"rs":4,"sk":4,"si":4,"es":1,"se":2,"ch":1,"ua":2,"gb":1,"va":3,
# North America
"ag":4,"bs":4,"bb":4,"bz":4,"ca":1,"cr":3,"cu":3,"dm":5,"do":4,"sv":4,"gd":5,
"gt":4,"ht":4,"hn":4,"jm":2,"mx":1,"ni":4,"pa":3,"kn":5,"lc":5,"vc":5,"tt":4,"us":1,
# South America
"ar":2,"bo":3,"br":1,"cl":2,"co":3,"ec":4,"gy":4,"py":4,"pe":3,"sr":4,"uy":3,"ve":3,
# Oceania
"au":2,"fj":4,"ki":4,"mh":5,"fm":5,"nr":5,"nz":3,"pw":4,"pg":3,"ws":4,"sb":5,
"to":4,"tv":5,"vu":4,
}

import json
countries = []
for r in REGION_ORDER:
    for name, code in DATA[r]:
        assert code in DIFF, "Missing difficulty for " + code
        countries.append({"n": name, "c": code, "r": r, "d": DIFF[code]})

print("Total countries:", len(countries))
codes = [c["c"] for c in countries]
assert len(codes) == len(set(codes)), "Duplicate code!"
from collections import Counter
print("Difficulty spread:", dict(sorted(Counter(c["d"] for c in countries).items())))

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
