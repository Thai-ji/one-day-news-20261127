"""Front page of Friday 27 November 2026 (1024x1024)."""
import json, os
from PIL import Image, ImageDraw, ImageFont

U = "/usr/share/fonts/opentype/urw-base35/"
def F(n, s): return ImageFont.truetype(U + n + ".otf", s)
HEAD = lambda s: F("C059-Bold", s)
SERIF = lambda s: F("C059-Roman", s)
SERIF_I = lambda s: F("C059-Italic", s)
NB = lambda s: F("NimbusSansNarrow-Bold", s)
NR = lambda s: F("NimbusSansNarrow-Regular", s)
SB = lambda s: F("NimbusSans-Bold", s)

W = 1024; M = 10
CREAM, INK, NAVY, RED, GREY, RULE, CARD = "#f5f0e6", "#17171c", "#14213d", "#b3261e", "#55555c", "#cfc4b1", "#fffdf8"
REG = {"EUROPE": "#2b5c8a", "MIDDLE EAST": "#b3261e", "AFRICA": "#c0761c", "SOUTH ASIA": "#9c3f6c",
       "EAST ASIA": "#2f7d6d", "OCEANIA": "#1f8aa6", "N. AMERICA": "#6a4c9c", "LATIN AMERICA": "#4f7d23", "WORLD": "#5b5b5b"}
ORDER = list(REG)
TAG = {"OFFICIAL": "#2b5c8a", "CONFIRMED": "#2f7d4f", "REPORTED": "#7a6a2e", "CLAIM": "#b06a12"}

HERO = [
 ("OCEANIA", "WELLINGTON", "NZ coalition falls one seat short in final count",
  "Special votes leave National, ACT and NZ First on 65 of 130 seats; the new Opportunity Party now holds the balance. Electoral Commission, Reuters",
  "OFFICIAL", -41.3, 174.8, "h_nz.png", "65 OF 130 SEATS"),
 ("MIDDLE EAST", "GULF OF OMAN", "US jet disables ship running Iran blockade",
  "CENTCOM says the Pacific Archer, out of Bandar Abbas, was hit at the stern; crew unharmed. Iran's Guards claim a tanker hit their mine. AP, Reuters",
  "OFFICIAL", 25.0, 57.5, "h_blockade.png", "6TH SHIP SINCE JULY"),
 ("EAST ASIA", "SHANGHAI", "China stocks have best day in two years",
  "Beijing pledges 'national team' buying; chip index +17.6%, a record, and the Shanghai Composite +3.7% to 3,606. Xinhua, Reuters",
  "OFFICIAL", 31.2, 121.5, "h_china.png", "CHIP STOCKS +17.6%"),
]
TILES = [
 ("EUROPE", "UKRAINE", "Russia fires 155 drones overnight", "110 downed, but hits at 27 sites. Ukraine Air Force", "OFFICIAL", 49.0, 31.5, "t_drones.png", "155 DRONES"),
 ("N. AMERICA", "OTTAWA", "Canada's top court upholds Bill 21", "Quebec ban on religious symbols for public staff stands. CBC, AP", "OFFICIAL", 45.4, -75.7, "t_bill21.png", "UPHELD"),
 ("AFRICA", "MOMBASA", "Cult leader guilty over 123 deaths", "Paul Mackenzie and 29 others convicted of manslaughter. BBC", "OFFICIAL", -4.05, 39.67, "t_kenya.png", "123 COUNTS"),
 ("N. AMERICA", "NEW YORK", "Wall St's best week since April 2025", "S&P 500 +1.6% to 7,297.49; +5.6% on the week. AP", "OFFICIAL", 40.7, -74.0, "t_wallst.png", "+5.6% WEEK"),
 ("WORLD", "20+ COUNTRIES", "Amazon staff strike on Black Friday", "Walkouts at 11 German sites, rallies in 23 Indian cities. UNI, AA", "CONFIRMED", 51.3, 12.4, "t_amazon.png", "STRIKE"),
 ("EUROPE", "BELGRADE", "Serbian students pick a chemist", "Prof. Radomir Saičić runs for president on 27 Dec. AP", "OFFICIAL", 44.8, 20.46, "t_serbia.png", "27 DEC VOTE"),
 ("EAST ASIA", "TOKYO", "Tokyo inflation hits 16-month high", "Core prices +2.9% as energy subsidies end. Reuters", "OFFICIAL", 35.7, 139.7, "t_tokyo.png", "2.9%"),
 ("MIDDLE EAST", "GAZA", "Israeli strikes kill seven in Gaza", "Hamas says a raid targeted its leader's son; he survived. AFP", "CONFIRMED", 31.5, 34.45, "t_gaza.png", "7 KILLED"),
 ("MIDDLE EAST", "TAIZ · YEMEN", "Houthis say air strike killed 11", "Blamed on Saudi jets; children among the dead, they say. AP", "CLAIM", 13.58, 44.02, "t_yemen.png", "11 DEAD"),
 ("AFRICA", "EAST DARFUR", "RSF raids kill 14, rights group says", "Villages burned over three days in Sudan. Anadolu", "REPORTED", 11.5, 26.1, "t_sudan.png", "14 KILLED"),
 ("EAST ASIA", "EAST SEA", "Seoul sends 6 North Koreans home", "One of seven rescued fishermen stays. Unification Ministry", "OFFICIAL", 38.6, 129.5, "t_korea.png", "6 HOME · 1 STAYS"),
 ("OCEANIA", "MELBOURNE", "AFLW: Kangaroos win a three-peat", "North Melbourne beat Melbourne 44-18 in the rain. AFL", "OFFICIAL", -37.8, 144.96, "t_aflw.png", "44-18"),
]
MORE = [
 ("EUROPE", "Kyiv", "Zelenskyy likens Trump-Putin 'friendship' to Hitler", 50.45, 30.5),
 ("EUROPE", "Tallinn", "Estonia to shut all Russia road crossings 1 Dec", 59.4, 24.75),
 ("EUROPE", "London", "IISS: Russian sabotage in Europe up 16% in a year", 51.5, -0.12),
 ("EUROPE", "Madrid", "Sánchez closes campaign before Sunday's vote", 40.4, -3.7),
 ("EUROPE", "Berlin", "Bundestag passes €556bn budget for 2027", 52.5, 13.4),
 ("EUROPE", "London", "Benefits department pulls services after cyber incident", 51.5, -0.12),
 ("EUROPE", "Paris", "Warrant for German boat maker over Channel deaths", 48.86, 2.35),
 ("MIDDLE EAST", "Tehran", "Khamenei aide vows to break the US blockade", 35.7, 51.4),
 ("WORLD", "Oil", "Brent $95.44, first weekly gain in November", 51.5, 0.0),
 ("MIDDLE EAST", "Lusail", "Antonelli fastest in Qatar GP practice", 25.5, 51.45),
 ("EAST ASIA", "Seoul", "Kospi jumps 4.3% to 4,915", 37.55, 126.98),
 ("EAST ASIA", "Tokyo", "Nikkei rises 2.1% to 58,711", 35.7, 139.7),
 ("SOUTH ASIA", "Mumbai", "Goyal: US trade deal 'close to culmination'", 19.08, 72.88),
 ("SOUTH ASIA", "Islamabad", "Saudi, Turkish officials in defence-pact talks", 33.7, 73.05),
 ("AFRICA", "Niamey", "13 soldiers killed; Islamic State claims attack", 13.5, 2.1),
 ("AFRICA", "Plateau", "Gunmen kill 17 in Nigerian village, police say", 9.9, 8.9),
 ("AFRICA", "Kampala", "Uganda to pull troops out of DR Congo's Lubero", 0.3, 32.6),
 ("AFRICA", "Tigray", "Ethiopian army takes village near Badme: ACLED", 14.6, 37.8),
 ("WORLD", "Geneva", "WHO urges faster Ebola vaccine trials", 46.2, 6.15),
 ("N. AMERICA", "US", "Black Friday online spend $9.7bn by 6:30pm ET", 39.0, -98.0),
 ("N. AMERICA", "Washington", "Trump defends his friendship with Putin", 38.9, -77.0),
 ("LATIN AMERICA", "São Paulo", "Real, stocks rally on Lula's finance pick", -23.55, -46.63),
 ("LATIN AMERICA", "Rio", "Brazil jobless rate at record low: IBGE", -22.9, -43.2),
 ("LATIN AMERICA", "Mexico City", "Sheinbaum protests DEA crime tip line", 19.43, -99.13),
 ("LATIN AMERICA", "Paramaribo", "Suriname backs its first offshore gas field", 5.85, -55.2),
]
ALL = HERO + TILES
TOTAL = len(HERO) + len(TILES) + len(MORE)

img = Image.new("RGB", (W, W), CREAM)
d = ImageDraw.Draw(img, "RGBA")
tw = lambda t, f: d.textlength(t, font=f)
def wrap(t, f, w):
    out, line = [], ""
    for word in t.split():
        s = (line + " " + word).strip()
        if tw(s, f) <= w: line = s
        else: out.append(line); line = word
    out.append(line); return out
def fit(p, w, h):
    im = Image.open(p).convert("RGB"); r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; return im.crop((l, t, l + w, t + h))
def tag(t, y, right):
    f = NB(9.5); w = tw(t, f) + 8
    d.rectangle((right - w, y, right, y + 12), fill=TAG[t]); d.text((right - w + 4, y + 1), t, font=f, fill="white")
def badge(x, y, n, col, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline="white", width=max(1, int(r / 6)))
    f = NB(int(r * 1.25)); s = str(n); d.text((x - tw(s, f) / 2, y - f.size * 0.56), s, font=f, fill="white")
def label(x, y, w, h, text, size):
    f = SB(size); t_w = tw(text, f)
    d.rectangle((x + w - t_w - 12, y + h - size - 9, x + w, y + h), fill=(18, 18, 24, 228))
    d.text((x + w - t_w - 6, y + h - size - 6), text, font=f, fill="white")

# masthead
d.rectangle((0, 0, W, 20), fill=NAVY)
d.text((M, 4), "THE WORLD IN ONE DAY", font=SB(11), fill="white")
rt = f"{TOTAL} STORIES · 9 REGIONS · ALL FROM FRIDAY 27 NOVEMBER 2026"
d.text((W - M - tw(rt, SB(11)), 4), rt, font=SB(11), fill="#f2c14e")
t = "Friday 27 November 2026"; f = HEAD(70)
d.text(((W - tw(t, f)) / 2, 17), t, font=f, fill=INK)
deck = "NZ election ends one seat short · US hits a blockade runner off Iran · China stocks soar · Canada upholds Bill 21"
f = SERIF_I(15.5); d.text(((W - tw(deck, f)) / 2, 95), deck, font=f, fill=RED)

# region chips
counts = {k: 0 for k in ORDER}
for s in HERO + TILES + MORE: counts[s[0]] += 1
chips = [(k, counts[k]) for k in ORDER if counts[k]]
f = NB(11.5); widths = [tw(f"{k} {n}", f) + 16 for k, n in chips]; tot = sum(widths) + 5 * (len(chips) - 1)
x = (W - tot) / 2; y = 117
for (k, n), w in zip(chips, widths):
    d.rounded_rectangle((x, y, x + w, y + 16), radius=8, fill=REG[k]); d.text((x + 8, y + 2), f"{k} {n}", font=f, fill="white"); x += w + 5

# UTC strip
y = 138
d.rectangle((M, y, W - M, y + 24), fill=NAVY)
d.rectangle((M, y, M + 44, y + 24), fill=RED); d.text((M + 9, y + 5), "UTC", font=SB(12), fill="white")
TL = [("01:00", "NZ final count", "OCEANIA"), ("06:00", "110 of 155 downed", "EUROPE"), ("07:00", "Shanghai +3.7%", "EAST ASIA"),
      ("10:00", "AFLW three-peat", "OCEANIA"), ("12:44", "IRGC mine claim", "MIDDLE EAST"), ("15:00", "Bill 21 upheld", "N. AMERICA"),
      ("18:00", "S&P 7,297", "N. AMERICA"), ("19:39", "Ship strike shown", "MIDDLE EAST")]
x = M + 52; seg = (W - M - x) / len(TL)
for i, (hh, lab, r) in enumerate(TL):
    xx = x + i * seg
    d.ellipse((xx, y + 9, xx + 6, y + 15), fill=REG[r] if r != "EUROPE" else "#7fb2e5")
    d.text((xx + 10, y + 5), hh, font=NB(12), fill="#f2c14e"); d.text((xx + 12 + tw(hh, NB(12)), y + 5), lab, font=NR(11.5), fill="white")
    if xx + 12 + tw(hh, NB(12)) + tw(lab, NR(11.5)) > W - M - 2: print("TL OVERFLOW", lab)

# hero row
y0 = 170; gap = 8; NW = 206; cw = (W - 2 * M - NW - 3 * gap) / 3; IH = 118; HB = 404
for i, (r, place, head, body, tg, la, lo, im, ov) in enumerate(HERO):
    x = int(M + i * (cw + gap)); w = int(cw)
    d.rectangle((x, y0, x + w, HB), fill=CARD, outline=RULE)
    img.paste(fit(im, w, IH), (x, y0)); d.rectangle((x, y0, x + w, y0 + 3), fill=REG[r])
    label(x, y0, w, IH, ov, 14); badge(x + 15, y0 + 17, i + 1, REG[r], 11)
    yy = y0 + IH + 5
    d.text((x + 6, yy), f"{place} · {r}", font=NB(11), fill=REG[r]); tag(tg, yy, x + w - 5)
    yy += 15
    for l in wrap(head, HEAD(19.5), w - 12)[:2]: d.text((x + 6, yy), l, font=HEAD(19.5), fill=INK); yy += 22
    for l in wrap(body, SERIF(11.5), w - 12)[:4]: d.text((x + 6, yy), l, font=SERIF(11.5), fill="#333"); yy += 13.2

# numbers column
nx = W - M - NW
d.rectangle((nx, y0, W - M, HB), fill=NAVY)
d.text((nx + 10, y0 + 7), "THE DAY IN NUMBERS", font=SB(12), fill="#f2c14e")
NUMS = [("65/130", "NZ coalition seats; 66 needed", "#7fd0e6"), ("+17.6%", "China chip index, record day", "#ff8a7a"),
        ("7,297.49", "S&P 500 close; best week since 2025", "#c9b6f2"), ("155", "Russian drones fired at Ukraine", "#8fc0ee"),
("$9.7bn", "US online sales by 6:30pm ET", "#9fe0c4")]
yy = y0 + 28; step = (HB - yy - 4) / len(NUMS)
for i, (n, lab, c) in enumerate(NUMS):
    fN = HEAD(25); bb = d.textbbox((0, 0), "0", font=fN)
    d.text((nx + 10, yy - bb[1]), n, font=fN, fill=c)
    d.text((nx + 11, yy + (bb[3] - bb[1]) + 4), lab, font=NR(12), fill="#dfe5ef")
    if i < len(NUMS) - 1: d.line((nx + 10, yy + step - 5, W - M - 10, yy + step - 5), fill="#2c3b5c")
    yy += step

# tiles 4 x 3
y1 = 412; cw4 = (W - 2 * M - 3 * gap) / 4; TH = 74; IW = 98
for k, (r, place, head, body, tg, la, lo, im, ov) in enumerate(TILES):
    n = len(HERO) + k + 1; col, row = k % 4, k // 4
    x = int(M + col * (cw4 + gap)); y = y1 + row * (TH + 7); w = int(cw4)
    d.rectangle((x, y, x + w, y + TH), fill=CARD, outline=RULE)
    img.paste(fit(im, IW, TH), (x, y))
    f = NB(10.5); t_w = tw(ov, f)
    d.rectangle((x, y + TH - 15, x + min(IW, t_w + 8), y + TH), fill=(18, 18, 24, 228)); d.text((x + 4, y + TH - 14), ov, font=f, fill="white")
    badge(x + 11, y + 11, n, REG[r], 9)
    tx = x + IW + 6; tww = w - IW - 10
    d.text((tx, y + 2), place, font=NB(10), fill=REG[r]); tag(tg, y + 2, x + w - 3)
    yy = y + 15; hf = HEAD(14)
    if len(wrap(head, hf, tww)) > 2: hf = HEAD(13)
    hl = wrap(head, hf, tww)
    if len(hl) > 2: print("HEAD OVERFLOW", head)
    hl = hl[:2]
    for l in hl: d.text((tx, yy), l, font=hf, fill=INK); yy += 15.5
    bl = wrap(body, NR(11), tww)
    if len(bl) > (3 if len(hl) == 1 else 2): print("BODY OVERFLOW", body, len(bl))
    for l in wrap(body, NR(11), tww)[: (3 if len(hl) == 1 else 2)]: d.text((tx, yy), l, font=NR(11), fill="#3a3a3a"); yy += 11.8
d.line((M, 649, W - M, 649), fill=INK, width=2)

# map
MX, MY, MW, MH = M, 670, 380, 190
d.text((M, 654), "WHERE IT HAPPENED", font=SB(11.5), fill=INK); d.text((M + 132, 655), "pins = stories 1-15", font=NR(11), fill=GREY)
d.rectangle((MX, MY, MX + MW, MY + MH), fill="#d9e3ea")
def proj(la, lo): la = max(-58, min(80, la)); return MX + (lo + 180) / 360 * MW, MY + (80 - la) / 138 * MH
for ft in json.load(open("land.geojson"))["features"]:
    g = ft["geometry"]; polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    for p in polys:
        pts = [proj(la, lo) for lo, la in p[0]]
        if len(pts) > 2: d.polygon(pts, fill="#cdc3ae", outline="#b3a78f")
for s in MORE: x, y = proj(s[3], s[4]); d.ellipse((x - 2.5, y - 2.5, x + 2.5, y + 2.5), fill=REG[s[0]], outline="white")
OFF = {1: (-8, 8), 2: (6, 10), 3: (12, 2), 4: (6, -10), 5: (0, -11), 6: (10, 8), 7: (-12, 4), 8: (-12, -8), 9: (14, -4),
       10: (-14, -6), 11: (-14, 8), 12: (-6, 12), 13: (8, 12), 14: (2, -12), 15: (8, 8)}
for n, s in enumerate(ALL, 1):
    x, y = proj(s[5], s[6]); dx, dy = OFF.get(n, (0, 0))
    d.line((x, y, x + dx, y + dy), fill=INK); badge(x + dx, y + dy, n, REG[s[0]], 6.5)
d.text((MX + 4, MY + MH - 13), "Natural Earth outline · positions approximate", font=NR(9.5), fill=GREY)

# list
LX = MX + MW + 14
d.text((LX, 654), f"ALSO ON FRIDAY 27 NOVEMBER · {len(MORE)} MORE", font=SB(11.5), fill=INK)
colw = (W - M - LX - 12) / 2; per = (len(MORE) + 1) // 2
for i, (r, place, txt, la, lo) in enumerate(MORE):
    c, rr = i // per, i % per; x = LX + c * (colw + 12); y = 671 + rr * 15
    n = str(len(ALL) + i + 1)
    d.rectangle((x, y + 2, x + 3, y + 13), fill=REG[r]); d.text((x + 6, y), n, font=NB(11.5), fill=GREY)
    px = x + 22; d.text((px, y), place, font=NB(11.5), fill=REG[r]); px += tw(place + " ", NB(11.5)) + 2
    t_ = txt; room = colw - (px - x)
    f = NR(11.5)
    if tw(t_, f) > room: f = NR(10.5)
    while tw(t_, f) > room: t_ = t_[:-2].rstrip() + "…"
    d.text((px, y + (0 if f.size == 11.5 else 1)), t_, font=f, fill=INK)

# date check
y = 866
d.rectangle((M, y, W - M, y + 56), fill="#fbf3ea", outline=RED, width=2)
d.rectangle((M, y, M + 70, y + 56), fill=RED)
d.text((M + 14, y + 10), "DATE", font=SB(14), fill="white"); d.text((M + 8, y + 29), "CHECK", font=SB(14), fill="white")
d.text((M + 80, y + 5), f"All {TOTAL} stories happened or were first reported on Friday 27 November 2026 (any time zone).", font=NB(12.5), fill=INK)
d.text((M + 80, y + 22), "Left out, because they broke earlier:", font=NB(12), fill=RED)
lo = "Kuwait drone strike kills two Italians (26 Nov) · Kim's nuclear-site tour (26 Nov) · Ibiza tanker capsizes (26 Nov)"
lo2 = "Coalition hits 50 Houthi targets (26 Nov) · Poundland collapses (25 Nov) · Chile fire verdict (24 Nov)"
d.text((M + 80 + tw("Left out, because they broke earlier:  ", NB(12)), y + 22), lo, font=NR(12), fill=INK)
d.text((M + 80, y + 38), lo2, font=NR(12), fill=INK)

# footer
d.rectangle((0, 928, W, W), fill=NAVY)
x = M; y = 935
d.text((x, y), "HOW SURE:", font=NB(11.5), fill="#f2c14e"); x += tw("HOW SURE:  ", NB(11.5))
for k, desc in [("OFFICIAL", "government, court, agency or official data"), ("CONFIRMED", "two or more outlets"), ("REPORTED", "one named source"), ("CLAIM", "one side's account, unverified")]:
    w_ = tw(k, NB(9.5)) + 8; d.rectangle((x, y + 1, x + w_, y + 13), fill=TAG[k]); d.text((x + 4, y + 2), k, font=NB(9.5), fill="white")
    x += w_ + 4; d.text((x, y), desc, font=NR(11.5), fill="#dfe5ef"); x += tw(desc, NR(11.5)) + 12
src = "Sources: Reuters · AP · AFP · BBC · Xinhua · CNBC · Al Jazeera · Anadolu · Yonhap · Kyodo · CENTCOM · Elections NZ · Supreme Court of Canada · Ukraine Air Force · AFL"
d.text((M, 953), src, font=NR(11.5), fill="#dfe5ef")
d.text((M, 972), "THE WORLD IN ONE DAY", font=SB(19), fill="white")
d.text((M + 240, 976), "Friday 27 November 2026 · scenes are drawn illustrations, not photographs", font=SERIF_I(13.5), fill="#c9d3e3")
d.text((M, 998), "Figures as reported on 27 Nov 2026; markets at close, local time.", font=NR(11), fill="#9fb0c8")

img.save("entry_full.png")
img.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save("entry.png", optimize=True)
print(TOTAL, os.path.getsize("entry.png"))
