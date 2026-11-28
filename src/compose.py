"""Front page of Friday 27 November 2026 (1024x1024), version 2."""
import json, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"))
from PIL import Image, ImageDraw, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts") if not os.path.exists("fonts") else "fonts"
def _f(name, size, var):
    f = ImageFont.truetype(os.path.join(FD, name), size); f.set_variation_by_name(var); return f
_cache = {}
URW = "/usr/share/fonts/opentype/urw-base35/"
def N(bold, size): return ImageFont.truetype(URW + ("NimbusSansNarrow-Bold" if bold else "NimbusSansNarrow-Regular") + ".otf", size)
def F(kind, size):
    k = (kind, size)
    if k not in _cache:
        n, v = {"serifB": ("SourceSerif4.ttf", "Bold"), "serifSB": ("SourceSerif4.ttf", "SemiBold"),
                "serifR": ("SourceSerif4.ttf", "Regular"), "sansB": ("Inter.ttf", "Bold"),
                "sansSB": ("Inter.ttf", "SemiBold"), "sansM": ("Inter.ttf", "Medium"),
                "sansR": ("Inter.ttf", "Regular"), "sansX": ("Inter.ttf", "ExtraBold")}[kind]
        _cache[k] = _f(n, size, v)
    return _cache[k]

W = 1024; M = 10
BG, INK, NAVY, RED, GREY, RULE, CARD, GOLD = "#f6f2ea", "#141418", "#13203b", "#b3261e", "#5b5b63", "#d6ccbb", "#ffffff", "#f2c14e"
REG = {"EUROPE": "#2a5d8f", "UKRAINE WAR": "#4a5fc1", "MIDDLE EAST": "#b3261e", "AFRICA": "#b8701a",
       "SOUTH ASIA": "#a23b72", "EAST ASIA": "#c2410c", "SE ASIA": "#0f8a7a", "OCEANIA": "#1b7fa6",
       "N. AMERICA": "#6b46a8", "LATIN AMERICA": "#4d7c1f", "GLOBAL": "#4b5563"}
TAG = {"OFFICIAL": "#1f5f99", "CONFIRMED": "#2e7d4f", "REPORTED": "#7a6526", "CLAIM": "#c2410c"}

# (region, place, field, headline, body, why, tag, lat, lon, img, overlay, sources)
HERO = [
 ("GLOBAL", "ROME", "HUNGER", "UN: hunger to worsen in 16 hotspots",
  "FAO and WFP see a risk of famine in parts of Sudan and South Sudan.",
  "list was 13 in June", "OFFICIAL", 41.9, 12.5, "f_hunger.png", "16 HOTSPOTS", "FAO · WFP · Reuters"),
 ("EAST ASIA", "SHANGHAI", "MARKETS", "Chinese shares soar on a state pledge",
  "Shanghai Composite +3.73% to 3,606.49; the chip-stock index leaps 17.6%.",
  "state funds to buy", "CONFIRMED", 31.2, 121.5, "f_china.png", "+3.73% IN A DAY", "Xinhua · Reuters · CNBC"),
 ("OCEANIA", "WELLINGTON", "ELECTION", "Final count leaves NZ coalition a seat short",
  "National, ACT and NZ First hold 65 of 130 seats; 66 are needed.",
  "bloc lacks a majority", "OFFICIAL", -41.3, 174.8, "f_nz.png", "65 OF 130 SEATS", "Electoral Commission · RNZ"),
]
KEY = ["45 of 155 not shot down", "2nd fall in a row: recession", "Pension, UC portals down", "60 others acquitted", "Ruling: 2026 SCC 41", "Half-day after Thanksgiving", "27 trapped; search over", "18-point lead after day 1", "Hamas: its target survived", "ver.di: 11 German sites"]
TILES = [
 ("UKRAINE WAR", "KYIV", "WAR", "Russia fires 155 drones at Ukraine", "Air force: 110 downed, but hits landed at 27 sites.", "OFFICIAL", 50.45, 30.5, "f_drones.png", "155 DRONES", "Ukrainian Air Force"),
 ("EUROPE", "PARIS", "ECONOMY", "France slides into technical recession", "INSEE revises Q3 GDP down to −0.2%.", "OFFICIAL", 48.86, 2.35, "f_france.png", "Q3 −0.2%", "INSEE · Reuters"),
 ("EUROPE", "LONDON", "CYBER", "UK benefit sites shut by cyber incident", "Pension and benefit sites down; payments still go out.", "OFFICIAL", 51.5, -0.12, "f_dwp.png", "OFFLINE", "GOV.UK · BBC"),
 ("AFRICA", "MOMBASA", "JUSTICE", "Kenyan cult leader guilty over 123 deaths", "Paul Mackenzie and 29 others convicted.", "OFFICIAL", -4.05, 39.67, "f_kenya.png", "GUILTY", "BBC · Reuters"),
 ("N. AMERICA", "OTTAWA", "LAW", "Canada's top court largely upholds Bill 21", "Quebec's ban on religious symbols at work stays.", "OFFICIAL", 45.4, -75.7, "f_bill21.png", "UPHELD", "Supreme Court · CBC"),
 ("N. AMERICA", "NYC", "MARKETS", "Wall St ends its best week since April 2025", "S&P 500 +1.6% to 7,297.49; +5.6% on the week.", "CONFIRMED", 40.7, -74.0, "f_wallst.png", "+5.6% WEEK", "AP · CNBC"),
 ("SE ASIA", "WEST JAVA", "DISASTER", "Indonesia ends search for 14 trapped miners", "Shafts too unstable, rescuers say; 13 miners found dead.", "OFFICIAL", -6.65, 106.55, "f_bogor.png", "14 MISSING", "Basarnas · AFP"),
 ("EAST ASIA", "TOKYO", "SPORT", "Malinin skates to a world record", "NHK Trophy short program beats Chen's 113.97.", "OFFICIAL", 35.65, 139.55, "f_malinin.png", "114.81", "ISU · AP"),
 ("MIDDLE EAST", "GAZA", "CONFLICT", "Israeli strikes kill at least 7 in Gaza", "Civil defence count; WAFA says 8 killed.", "REPORTED", 31.5, 34.45, "f_gaza.png", "7+ KILLED", "AFP · Al Jazeera"),
 ("GLOBAL", "GLOBAL", "LABOUR", "Amazon workers strike on Black Friday", "Walkouts in Germany; rallies in 23 Indian cities.", "CONFIRMED", 51.3, 12.4, "f_amazon.png", "STRIKE", "ver.di · UNI · Anadolu"),
]
# (region, place, text, source, tag, field, lat, lon)
MORE = [
 ("EUROPE", "Belgrade", "Students back a chemist", "AP", "OFFICIAL", "POLITICS", 44.8, 20.46),
 ("EUROPE", "London", "IISS: sabotage up 16%", "Reuters", "REPORTED", "DEFENCE", 51.5, -0.12),
 ("EUROPE", "Madrid", "Sánchez closes campaign", "Reuters", "CONFIRMED", "POLITICS", 40.4, -3.7),
 ("MIDDLE EAST", "Taiz", "Houthi claim: strike killed 11", "AP", "CLAIM", "CONFLICT", 13.58, 44.02),
 ("MIDDLE EAST", "Hormuz", "IRGC claim: tanker hit mine", "IRNA", "CLAIM", "SECURITY", 26.6, 56.3),
 ("MIDDLE EAST", "Tehran", "Vows to break US blockade", "Reuters", "REPORTED", "DIPLOMACY", 35.7, 51.4),
 ("AFRICA", "Darfur", "RSF raids kill 14: monitor", "Anadolu", "REPORTED", "CONFLICT", 11.5, 26.1),
 ("AFRICA", "Niger", "13 soldiers killed in attack", "Reuters", "OFFICIAL", "SECURITY", 14.9, 3.4),
 ("AFRICA", "Nigeria", "Gunmen kill 17 in village", "Police", "OFFICIAL", "CRIME", 9.9, 8.9),
 ("AFRICA", "Uganda", "Troops to quit DRC's Lubero", "Army", "OFFICIAL", "DEFENCE", 0.3, 32.6),
 ("EAST ASIA", "Seoul", "6 N. Koreans sent home", "Yonhap", "OFFICIAL", "DIPLOMACY", 37.55, 126.98),
 ("EAST ASIA", "Tokyo", "Core CPI 2.9%, 16-mo high", "Stats Bureau", "OFFICIAL", "ECONOMY", 35.7, 139.7),
 ("EAST ASIA", "Seoul", "Kospi +4.34% to 4,915", "RTHK", "CONFIRMED", "MARKETS", 37.55, 126.98),
 ("OCEANIA", "Melbourne", "Roos win AFLW 3-peat", "AFL", "OFFICIAL", "SPORT", -37.8, 144.96),
 ("SOUTH ASIA", "Delhi", "US trade deal 'close'", "Reuters", "REPORTED", "TRADE", 28.6, 77.2),
 ("SOUTH ASIA", "Islamabad", "Saudi-Turkish pact talks", "AP", "REPORTED", "DEFENCE", 33.7, 73.05),
 ("N. AMERICA", "US", "Black Friday online $9.7bn", "Adobe", "REPORTED", "RETAIL", 39.0, -98.0),
 ("LATIN AMERICA", "São Paulo", "Real +1.83%, stocks up", "Reuters", "CONFIRMED", "MARKETS", -23.55, -46.63),
 ("LATIN AMERICA", "Rio", "Jobless rate at record low", "IBGE", "OFFICIAL", "JOBS", -22.9, -43.2),
 ("LATIN AMERICA", "Mexico", "Protests US DEA tip line", "AP", "OFFICIAL", "DIPLOMACY", 19.43, -99.13),
 ("LATIN AMERICA", "Suriname", "First offshore gas, $1.6bn", "World Oil", "OFFICIAL", "ENERGY", 5.85, -55.2),
 ("LATIN AMERICA", "Piura", "Floods hit 2,000 families", "AFP", "OFFICIAL", "WEATHER", -5.2, -80.6),
 ("GLOBAL", "Pacific", "Growing mantle plume seen", "Nature Geosci.", "OFFICIAL", "SCIENCE", -30.0, -120.0),
 ("EUROPE", "Valencia", "Márquez to quit MotoGP", "MotoGP", "OFFICIAL", "SPORT", 39.47, -0.38),
 ("AFRICA", "Kampala", "mRNA Ebola trial, a first", "UVRI", "OFFICIAL", "HEALTH", 0.31, 32.58),
 ("GLOBAL", "Geneva", "WHO: speed Ebola trials", "WHO", "OFFICIAL", "HEALTH", 46.2, 6.15),
]
_ro = list(REG); MORE.sort(key=lambda m: _ro.index(m[0]))
ALL = HERO + TILES
TOTAL = len(ALL) + len(MORE)
FIELDS = sorted({s[2] for s in HERO} | {s[2] for s in TILES} | {s[5] for s in MORE})
counts = {k: 0 for k in REG}
for s in ALL + MORE: counts[s[0]] += 1
NREG = sum(1 for k in counts if counts[k])

img = Image.new("RGB", (W, W), BG)
d = ImageDraw.Draw(img, "RGBA")
tw = lambda t, f: d.textlength(t, font=f)
WARN = []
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
def tag(t, x, y, size=10, right=True):
    f = F("sansB", size); w = tw(t, f) + 10; h = size + 5
    x0 = x - w if right else x
    d.rounded_rectangle((x0, y, x0 + w, y + h), radius=3, fill=TAG[t]); d.text((x0 + 5, y + 1.5), t, font=f, fill="white")
    return w
def badge(x, y, n, col, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline="white", width=max(1, int(r / 5)))
    f = F("sansB", int(r * 1.2)); s = str(n); bb = d.textbbox((0, 0), s, font=f)
    d.text((x - (bb[2] - bb[0]) / 2 - bb[0], y - (bb[3] - bb[1]) / 2 - bb[1]), s, font=f, fill="white")
def overlay(x, y, w, h, text, size):
    f = F("sansX", size); t_w = tw(text, f)
    d.rectangle((x + w - t_w - 14, y + h - size - 10, x + w, y + h), fill=(15, 15, 22, 230))
    d.text((x + w - t_w - 7, y + h - size - 7.5), text, font=f, fill="white")

# ---------------- masthead
d.rectangle((0, 0, W, 22), fill=NAVY)
d.text((M, 4), "THE WORLD IN ONE DAY", font=F("sansB", 12), fill="white")
rt = f"{TOTAL} STORIES · {NREG} REGIONS · {len(FIELDS)} FIELDS · ALL NEWS OF FRIDAY 27 NOVEMBER 2026"
d.text((W - M - tw(rt, F("sansB", 12)), 4), rt, font=F("sansB", 12), fill=GOLD)
t = "Friday 27 November 2026"; f = F("serifB", 62)
bb = d.textbbox((0, 0), t, font=f); d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 30 - bb[1]), t, font=f, fill=INK)
deck = "UN warns of hunger in 16 hotspots · Chinese shares soar · NZ coalition a seat short · France in recession"


# region chips
f = F("sansB", 11.5); chips = [(k, counts[k]) for k in REG if counts[k]]
widths = [tw(f"{k} {n}", f) + 16 for k, n in chips]; tot = sum(widths) + 5 * (len(chips) - 1)
x = (W - tot) / 2; y = 102
for (k, n), w in zip(chips, widths):
    d.rounded_rectangle((x, y, x + w, y + 18), radius=9, fill=REG[k]); d.text((x + 8, y + 2.5), f"{k} {n}", font=f, fill="white"); x += w + 5

# UTC strip
y = 126
d.rectangle((M, y, W - M, y + 26), fill=NAVY)
d.text((M + 10, y + 6), "FRIDAY IN UTC", font=F("sansB", 12.5), fill=GOLD)
TL = [("01:00", "NZ final count"), ("07:00", "Shanghai close"), ("07:45", "France GDP"),
      ("13:00", "Mine search off"), ("18:00", "Wall St close"), ("23:30", "Adobe tally")]
x0 = M + 118; seg = (W - M - 8 - x0) / len(TL)
for i, (hh, lab) in enumerate(TL):
    xx = x0 + i * seg
    if i: d.text((xx - 9, y + 5), "·", font=F("sansB", 13), fill="#7b8db0")
    d.text((xx, y + 6), hh, font=F("sansB", 12.5), fill=GOLD)
    lx_ = xx + tw(hh, F("sansB", 12.5)) + 5
    d.text((lx_, y + 6), lab, font=F("sansM", 12.5), fill="white")
    if lx_ + tw(lab, F("sansM", 12.5)) + 12 > x0 + (i + 1) * seg: WARN.append(("TL", lab))

# numbers strip
y = 156
d.rectangle((M, y, W - M, y + 22), fill="#e9e1d2")
d.rectangle((M, y, M + 108, y + 22), fill=RED); d.text((M + 8, y + 4), "DAY IN NUMBERS", font=F("sansB", 11.5), fill="white")
NUMS = [("16", "hunger hotspots"), ("+3.73%", "Shanghai index"), ("65/130", "NZ bloc seats"), ("155", "drones fired"), ("−0.2%", "France GDP"), ("114.81", "skate record")]
fN = F("serifB", 16); fl_ = F("sansSB", 12)
wid = [tw(nn, fN) + 5 + tw(lab, fl_) for nn, lab in NUMS]
gapn = (W - M - 8 - (M + 118) - sum(wid)) / (len(NUMS) - 1)
xx = M + 118
for (nn, lab), w_ in zip(NUMS, wid):
    d.text((xx, y + 1), nn, font=fN, fill=RED); d.text((xx + tw(nn, fN) + 5, y + 4), lab, font=fl_, fill=INK); xx += w_ + gapn
# ---------------- hero row
y0 = 184; gap = 8; NW = 0; cw = (W - 2 * M - 2 * gap) / 3; IH = 60; HB = 400
for i, (r, place, field, head, body, why, tg, la, lo, im, ov, src) in enumerate(HERO):
    x = int(M + i * (cw + gap)); w = int(cw)
    d.rectangle((x, y0, x + w, HB), fill=CARD, outline=RULE)
    img.paste(fit(im, w, IH), (x, y0)); d.rectangle((x, y0, x + w, y0 + 4), fill=REG[r])
    overlay(x, y0, w, IH, ov, 14); badge(x + 16, y0 + 18, i + 1, REG[r], 12)
    yy = y0 + IH + 6
    d.text((x + 8, yy), f"{place} · {field}", font=F("sansB", 12.5), fill=REG[r]); tag(tg, x + w - 6, yy - 1, size=11)
    yy += 17; hf = F("serifB", 26)
    hl = wrap(head, hf, w - 16)
    if len(hl) > 2: WARN.append(("HERO HEAD", head))
    for l in hl[:2]: d.text((x + 8, yy), l, font=hf, fill=INK); yy += 29
    yy += 2; bf = F("sansR", 14.5)
    bl = wrap(body, bf, w - 16)
    if len(bl) > 2: WARN.append(("HERO BODY", body))
    for l in bl[:2]: d.text((x + 8, yy), l, font=bf, fill="#2f2f36"); yy += 18
    yy += 2
    d.text((x + 8, yy), "WHY IT MATTERS", font=F("sansB", 12), fill=RED)
    wx = x + 8 + tw("WHY IT MATTERS ", F("sansB", 12)) + 2
    d.text((wx, yy - 1), why, font=F("sansSB", 13.5), fill=INK)
    if wx + tw(why, F("sansSB", 13.5)) > x + w - 8: WARN.append(("WHY", why))
    d.text((x + 8, HB - 18), src, font=F("sansM", 12), fill=GREY)

# ---------------- tiles 5 x 2
y1 = 408; cw5 = (W - 2 * M - 4 * gap) / 5; IH2 = 48; TH = 168
for k, (r, place, field, head, body, tg, la, lo, im, ov, src) in enumerate(TILES):
    n = len(HERO) + k + 1; col, row = k % 5, k // 5
    x = int(M + col * (cw5 + gap)); y = y1 + row * (TH + 8); w = int(cw5)
    d.rectangle((x, y, x + w, y + TH), fill=CARD, outline=RULE)
    img.paste(fit(im, w, IH2), (x, y)); d.rectangle((x, y, x + w, y + 3), fill=REG[r])
    overlay(x, y, w, IH2, ov, 12); badge(x + 13, y + 14, n, REG[r], 10)
    yy = y + IH2 + 5
    d.text((x + 7, yy), f"{place} · {field}", font=F("sansB", 10.5), fill=REG[r])
    tg_w = tag(tg, x + w - 5, yy - 1, size=8.5)
    if tw(f"{place} · {field}", F("sansB", 10.5)) > w - 20 - tg_w: WARN.append(("KICK", place))
    yy += 15; hf = F("serifB", 17.5)
    hl = wrap(head, hf, w - 14)
    if len(hl) > 2: WARN.append(("TILE HEAD", head))
    for l in hl[:2]: d.text((x + 7, yy), l, font=hf, fill=INK); yy += 20
    bf = F("sansR", 13); bl = wrap(body, bf, w - 14)
    if len(bl) > 2: WARN.append(("TILE BODY", body))
    for l in bl[:2]: d.text((x + 7, yy), l, font=bf, fill="#2f2f36"); yy += 15
    kf = F("sansB", 11); kl = "KEY "; d.text((x + 7, y + TH - 30), kl, font=kf, fill=RED)
    kt = KEY[k]; kx = x + 7 + tw(kl, kf) + 1; ktf = F("sansSB", 11.5); d.text((kx, y + TH - 31), kt, font=ktf, fill=INK)
    if kx + tw(kt, ktf) > x + w - 5: WARN.append(("KEY", kt))
    sf = F("sansM", 10.5); d.text((x + 7, y + TH - 14), src, font=sf, fill=GREY)

# ---------------- list + map
yL = y1 + 2 * TH + 8 + 8
d.line((M, yL, W - M, yL), fill=INK, width=2)
d.text((M, yL + 6), f"ALSO ON FRIDAY 27 NOVEMBER: {len(MORE)} MORE STORIES, EACH WITH ITS SOURCE STATUS", font=F("sansB", 13), fill=INK)
MW = 214; MX = W - M - MW
colw = (MX - 12 - M - 2 * 10) / 3; per = (len(MORE) + 2) // 3; LH = 15.2
TL1 = {"OFFICIAL": "O", "CONFIRMED": "C", "REPORTED": "R", "CLAIM": "!"}
for i, (r, place, txt, src, tg, field, la, lo) in enumerate(MORE):
    c, rr = i // per, i % per; x = M + c * (colw + 10); y = yL + 26 + rr * LH
    n = str(len(ALL) + i + 1)
    d.rounded_rectangle((x, y + 1, x + 19, y + 15), radius=3, fill=REG[r])
    fn = F("sansB", 10); d.text((x + 9.5 - tw(n, fn) / 2, y + 2), n, font=fn, fill="white")
    px = x + 23; fp = N(True, 15.5); d.text((px, y), place, font=fp, fill=INK); px += tw(place, fp) + 5
    ft = N(False, 15.5); room = x + colw - 18 - px
    if tw(txt, ft) > room: WARN.append(("LIST", txt, int(tw(txt, ft) - room)))
    d.text((px, y), txt, font=ft, fill="#24242a")
    d.rounded_rectangle((x + colw - 14, y + 2, x + colw, y + 15), radius=3, fill=TAG[tg])
    fl = F("sansB", 9.5); L = TL1[tg]; d.text((x + colw - 7 - tw(L, fl) / 2, y + 2.5), L, font=fl, fill="white")
yS = yL + 26 + per * LH + 2
MY = yL + 6; MH = yS - MY - 2
d.rectangle((MX, MY, MX + MW, MY + MH), fill="#dde6ee")
def proj(la, lo): la = max(-50, min(72, la)); return MX + (lo + 170) / 360 * MW, MY + (72 - la) / 122 * MH
for ft_ in json.load(open("land.geojson"))["features"]:
    g = ft_["geometry"]; polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    for p in polys:
        pts = [proj(la, lo if lo > -170 else lo + 360) for lo, la in p[0]]
        if len(pts) > 2: d.polygon(pts, fill="#cfc6b3")
for m in MORE:
    xx, yy = proj(m[6], m[7]); d.ellipse((xx - 2.3, yy - 2.3, xx + 2.3, yy + 2.3), fill=REG[m[0]], outline="white")
for n_, s_ in enumerate(ALL, 1):
    la, lo = (s_[7], s_[8]) if len(s_) == 12 else (s_[6], s_[7])
    xx, yy = proj(la, lo); badge(xx, yy, n_, REG[s_[0]], 6)
d.text((MX + 3, MY + MH - 12), "WHERE: pins = numbered stories", font=F("sansB", 9), fill=GREY)

# ---------------- date check
y = yS + 4
h = 50
d.rounded_rectangle((M, y, W - M, y + h), radius=4, fill="#fbf1ec", outline=RED, width=2)
d.rectangle((M, y, M + 78, y + h), fill=RED)
d.text((M + 14, y + 13), "DATE", font=F("sansX", 15), fill="white"); d.text((M + 8, y + 31), "CHECK", font=F("sansX", 15), fill="white")
lx = M + 88; fb = F("sansB", 12); fr = F("sansR", 12)
def dline(yy, label, items, col=RED):
    x = lx; d.text((x, yy), label, font=fb, fill=col); x += tw(label, fb) + 6
    for j, (a, b) in enumerate(items):
        if j: d.text((x, yy), "·", font=fb, fill=GREY); x += 9
        d.text((x, yy), a, font=fr, fill=INK); x += tw(a, fr) + 4
        d.text((x, yy), b, font=fb, fill=RED if col == RED else col); x += tw(b, fb) + 6
    if x > W - M - 6: WARN.append(("DATE", label, x))
dline(y + 3, "Every story is dated Fri 27 Nov at source.", [("Background: Java mine flooded", "Mon 23"), ("DWP took sites down", "late Thu 26")], "#1f5f99")
dline(y + 19, "Left out, earlier day:", [("US strike on Iran blockade runner", "Thu 26"), ("Kuwait drone strike", "Thu 26"), ("Zelenskyy BBC interview", "Thu 26")])
dline(y + 34, "Left out, not yet:", [("Spain's general election", "Sun 29"), ("Serbia's presidential vote", "Sun 27 Dec"), ("Estonia border shut", "Tue 1 Dec")], "#7a6526")

# ---------------- footer
yF = y + h + 6
d.rectangle((0, yF, W, W), fill=NAVY)
x = M; yy = yF + 6
d.text((x, yy), "HOW SURE:", font=F("sansB", 11.5), fill=GOLD); x += tw("HOW SURE: ", F("sansB", 11.5)) + 4
for k, desc in [("OFFICIAL", "(O) authority's own record"), ("CONFIRMED", "(C) 2+ outlets"), ("REPORTED", "(R) one named outlet"), ("CLAIM", "(!) one side's account, unverified")]:
    w_ = tag(k, x, yy - 1, size=9.5, right=False); x += w_ + 5
    d.text((x, yy), desc, font=F("sansM", 11.5), fill="#dfe5ef"); x += tw(desc, F("sansM", 11.5)) + 14
yy += 17
src = "Sources, 27 Nov 2026: Reuters · AP · AFP · BBC · Xinhua · CNBC · Al Jazeera · INSEE · GOV.UK · Basarnas · ISU · FAO-WFP · Ukrainian Air Force.   Drawn scenes, not photos."
d.text((M, yy), src, font=F("sansR", 11), fill="#c9d3e6")
if tw(src, F("sansR", 11)) > W - 2 * M: WARN.append(("SRC",))
if yy + 14 > W: WARN.append(("FOOTER OVERFLOW", yy))

out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
img.save(out, optimize=True)
print("TOTAL", TOTAL, "REGIONS", NREG, "FIELDS", len(FIELDS), FIELDS, "bytes", os.path.getsize(out), "footer_y", yF)
for w_ in WARN: print("WARN", w_)
