#!/usr/bin/env python3
"""Ruby Terrace: Friday 4 December 2026 world-news front page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

W = H = 1024
RUBY = (122, 18, 38); RUBY2 = (156, 27, 48); RUBY3 = (190, 49, 66)
CREAM = (252, 244, 226); PAPER = (255, 250, 238); INK = (38, 24, 28)
GOLD = (232, 176, 75); TEAL = (18, 105, 108); NAVY = (24, 42, 74)
MUTED = (104, 82, 86); WHITE = (255, 255, 255)

def font(size, bold=False, cond=False):
    names = []
    if cond:
        names += ["/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf" if bold
                  else "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf"]
    names += ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def rr(box, fill, outline=None, width=1, rad=8):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, maxw, leading=None, max_lines=99):
    leading = leading or int(fnt.size * 1.18)
    for ln in wrap(text, fnt, maxw)[:max_lines]:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def fit_line(x, y, text, size, fill, maxw, bold=True, cond=True):
    while size > 7 and d.textlength(text, font=font(size, bold, cond)) > maxw:
        size -= 1
    d.text((x, y), text, font=font(size, bold, cond), fill=fill)
    return size

# ---------- masthead ----------
d.rectangle([0, 0, W, 86], fill=RUBY)
for i in range(7):  # terrace steps in masthead
    d.rectangle([760 + i * 38, 86 - (i + 1) * 9, 798 + i * 38, 86], fill=(RUBY2 if i % 2 else RUBY3))
d.text((16, 8), "FRIDAY 4 DECEMBER 2026", font=font(41, True, True), fill=WHITE)
d.text((18, 56), "THE WORLD IN ONE IMAGE  ·  41 STORIES  ·  13 LEADS  ·  RUBY TERRACE EDITION",
       font=font(15, True, True), fill=GOLD)
d.text((852, 12), "41", font=font(40, True, True), fill=WHITE)
d.text((850, 56), "STORIES", font=font(13, True, True), fill=GOLD)

# ---------- ticker strip ----------
d.rectangle([0, 86, W, 112], fill=NAVY)
ticker = ("PAPUA 62+2=64 DEAD · 69 INJURED · 11,111 DISPLACED   |   HORMUZ CLAIM: 3 TANKERS   |   "
          "SAROV 5 DEAD (THU)   |   US PAYROLLS -6,000   |   RBI 6.00%   |   BTC ~$51,100")
fit_line(12, 91, ticker, 15, WHITE, 1000, True, True)

# ---------- scene painter (13 lead illustrations) ----------
def scene(box, kind, sky, accent):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=sky)
    d.ellipse([x1 - 34, y0 + 6, x1 - 10, y0 + 30], fill=GOLD)          # sun
    d.rectangle([x0, y1 - 14, x1, y1], fill=accent)                     # ground
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "mountain":
        d.polygon([(x0 + 8, y1 - 14), (cx - 18, y0 + 14), (cx + 16, y1 - 14)], fill=TEAL)
        d.polygon([(cx - 6, y1 - 14), (cx + 30, y0 + 24), (x1 - 8, y1 - 14)], fill=(30, 130, 110))
        d.polygon([(cx - 18, y0 + 14), (cx - 8, y0 + 28), (cx - 28, y0 + 28)], fill=WHITE)
        for fx in (x0 + 26, cx + 4, x1 - 34):
            d.polygon([(fx, y1 - 30), (fx + 7, y1 - 14), (fx - 7, y1 - 14)], fill=(240, 110, 40))
    elif kind == "factory":
        d.rectangle([x0 + 18, cy, x1 - 18, y1 - 14], fill=(90, 70, 80))
        d.rectangle([x0 + 30, y0 + 16, x0 + 46, cy + 6], fill=(70, 55, 65))
        d.rectangle([x1 - 52, y0 + 24, x1 - 38, cy + 6], fill=(70, 55, 65))
        for wx in range(x0 + 28, x1 - 30, 22):
            d.rectangle([wx, cy + 12, wx + 12, cy + 24], fill=GOLD)
        d.ellipse([cx - 16, y0 + 4, cx + 20, y0 + 34], fill=(240, 120, 45))
        d.ellipse([cx - 7, y0 + 12, cx + 11, y0 + 30], fill=(252, 196, 70))
    elif kind == "ship":
        d.rectangle([x0, cy + 12, x1, y1], fill=(28, 92, 140))
        for wx in range(x0 + 6, x1 - 16, 26):
            d.arc([wx, cy + 22, wx + 22, cy + 36], 0, 180, fill=WHITE, width=2)
        d.polygon([(x0 + 22, cy + 12), (x1 - 22, cy + 12), (x1 - 40, cy + 28), (x0 + 40, cy + 28)], fill=(60, 60, 72))
        d.rectangle([cx - 34, cy - 8, cx + 34, cy + 12], fill=RUBY3)
        d.rectangle([cx + 18, cy - 24, cx + 34, cy - 8], fill=WHITE)
        d.ellipse([x0 + 30, cy + 34, x0 + 46, cy + 50], fill=INK)
        d.line([x0 + 38, cy + 34, x0 + 38, cy + 18], fill=INK, width=2)
        d.polygon([(cx - 8, cy - 26), (cx + 4, cy - 8), (cx - 20, cy - 8)], fill=(240, 110, 40))
    elif kind == "drone":
        d.rectangle([x0 + 14, y1 - 44, x1 - 14, y1 - 14], fill=(96, 78, 84))
        for wx in range(x0 + 24, x1 - 28, 24):
            d.rectangle([wx, y1 - 36, wx + 13, y1 - 24], fill=GOLD)
        d.ellipse([cx - 14, y0 + 16, cx + 14, y0 + 30], fill=INK)
        for dx, dy in ((-30, 10), (30, 10), (-30, 34), (30, 34)):
            d.ellipse([cx + dx - 10, y0 + dy - 4, cx + dx + 10, y0 + dy + 4], outline=INK, width=2)
            d.line([cx, y0 + 23, cx + dx, y0 + dy], fill=INK, width=2)
        d.line([cx, y0 + 30, cx, y1 - 48], fill=(240, 110, 40), width=3)
    elif kind == "tents":
        d.rectangle([x0, y1 - 26, x1, y1], fill=(70, 130, 170))
        for tx in (x0 + 16, cx - 26, x1 - 68):
            d.polygon([(tx, y1 - 22), (tx + 26, y0 + 26), (tx + 52, y1 - 22)], fill=(238, 226, 200))
            d.polygon([(tx + 18, y1 - 22), (tx + 26, y0 + 40), (tx + 34, y1 - 22)], fill=RUBY2)
        for rx in range(x0 + 12, x1 - 8, 18):
            d.line([rx, y0 + 8, rx - 5, y0 + 22], fill=(90, 150, 200), width=2)
    elif kind == "phone":
        d.rounded_rectangle([cx - 20, y0 + 8, cx + 20, y1 - 16], radius=6, fill=INK)
        d.rectangle([cx - 15, y0 + 16, cx + 15, y1 - 28], fill=(200, 225, 240))
        for ly in range(y0 + 24, y1 - 36, 10):
            d.line([cx - 11, ly, cx + 11, ly], fill=MUTED, width=2)
        d.line([x0 + 18, cy - 18, cx - 26, cy], fill=RUBY3, width=3)
        d.line([x1 - 18, cy - 18, cx + 26, cy], fill=TEAL, width=3)
    elif kind == "chart":
        d.line([x0 + 16, y0 + 10, x0 + 16, y1 - 16], fill=INK, width=2)
        d.line([x0 + 16, y1 - 16, x1 - 12, y1 - 16], fill=INK, width=2)
        pts = [(x0 + 22, y0 + 20), (cx - 20, y0 + 30), (cx + 8, y0 + 22), (x1 - 30, y1 - 34)]
        d.line(pts, fill=RUBY3, width=4)
        d.polygon([(x1 - 30, y1 - 34), (x1 - 44, y1 - 36), (x1 - 32, y1 - 48)], fill=RUBY3)
        for bx, bh in ((x0 + 34, 26), (cx - 6, 36), (x1 - 58, 18)):
            d.rectangle([bx, y1 - 16 - bh, bx + 16, y1 - 16], fill=TEAL)
    elif kind == "bank":
        d.polygon([(x0 + 14, y0 + 26), (cx, y0 + 8), (x1 - 14, y0 + 26)], fill=NAVY)
        for bx in range(x0 + 24, x1 - 24, 26):
            d.rectangle([bx, y0 + 30, bx + 12, y1 - 26], fill=WHITE)
        d.rectangle([x0 + 14, y1 - 26, x1 - 14, y1 - 14], fill=NAVY)
        d.ellipse([cx - 17, cy - 14, cx + 17, cy + 20], fill=GOLD)
        d.text((cx - 8, cy - 10), "%", font=font(24, True), fill=RUBY)
    elif kind == "coin":
        d.ellipse([cx - 30, y0 + 6, cx + 30, y1 - 18], fill=GOLD, outline=(180, 125, 30), width=3)
        d.text((cx - 11, cy - 22), "B", font=font(38, True), fill=WHITE)
        d.line([x0 + 12, y1 - 22, cx - 44, cy + 6, cx - 10, cy + 16, x1 - 14, y0 + 18], fill=RUBY3, width=3)
    elif kind == "chip":
        d.rounded_rectangle([cx - 26, cy - 24, cx + 26, cy + 24], radius=6, fill=NAVY)
        d.rounded_rectangle([cx - 14, cy - 13, cx + 14, cy + 13], radius=4, fill=TEAL)
        for px in range(cx - 18, cx + 19, 12):
            d.line([px, cy - 24, px, cy - 32], fill=INK, width=3)
            d.line([px, cy + 24, px, cy + 32], fill=INK, width=3)
        for py in range(cy - 16, cy + 17, 12):
            d.line([cx - 26, py, cx - 34, py], fill=INK, width=3)
            d.line([cx + 26, py, cx + 34, py], fill=INK, width=3)
    elif kind == "gavel":
        d.rectangle([x0 + 18, y1 - 30, x1 - 18, y1 - 18], fill=(110, 72, 40))
        d.line([cx - 34, y0 + 16, cx + 18, cy + 8], fill=(140, 92, 48), width=9)
        d.rounded_rectangle([cx - 52, y0 + 6, cx - 16, y0 + 30], radius=5, fill=(90, 58, 32))
        d.polygon([(x1 - 44, y0 + 14), (x1 - 20, y0 + 14), (x1 - 32, y0 + 38)], outline=NAVY, width=3)
    elif kind == "sub":
        d.rectangle([x0, cy + 16, x1, y1], fill=(24, 80, 125))
        d.rounded_rectangle([x0 + 16, cy - 6, x1 - 16, cy + 24], radius=15, fill=(52, 62, 78))
        d.rectangle([cx - 16, cy - 26, cx + 18, cy - 4], fill=(52, 62, 78))
        d.line([cx + 2, cy - 26, cx + 2, cy - 40], fill=INK, width=3)
        d.line([cx + 2, cy - 40, cx + 16, cy - 40], fill=INK, width=3)
        for wx in range(x0 + 40, x1 - 40, 24):
            d.ellipse([wx, cy + 4, wx + 10, cy + 14], fill=GOLD)
    elif kind == "shield":
        d.polygon([(cx, y0 + 8), (x1 - 34, y0 + 20), (x1 - 38, cy + 16), (cx, y1 - 16),
                   (x0 + 38, cy + 16), (x0 + 34, y0 + 20)], fill=TEAL)
        d.polygon([(cx, y0 + 20), (x1 - 48, y0 + 30), (x1 - 50, cy + 10), (cx, y1 - 28),
                   (x0 + 50, cy + 10), (x0 + 48, y0 + 30)], fill=(30, 140, 140))
        d.line([x0 + 16, y0 + 14, cx - 18, cy - 2], fill=(240, 110, 40), width=4)
        d.ellipse([cx - 26, cy - 12, cx - 6, cy + 8], fill=(252, 196, 70))

# ---------- left column: world map with pins ----------
rr([8, 118, 312, 356], (214, 232, 238), RUBY, 2, 10)
d.text((18, 124), "WHERE IT HAPPENED", font=font(15, True, True), fill=RUBY)
d.text((238, 126), "pins 1-13", font=font(12, True, True), fill=MUTED)
# stylised continents (dot clusters)
continents = [
    [(30,170),(52,158),(78,162),(96,176),(88,196),(70,214),(58,238),(72,262),(62,292),(48,276),(40,240),(28,205)],
    [(118,158),(150,146),(184,150),(214,160),(246,152),(282,164),(292,190),(262,202),(238,196),(222,220),(196,214),(176,232),(150,220),(128,196),(116,178)],
    [(140,228),(168,220),(192,236),(188,272),(168,302),(150,282),(138,252)],
    [(238,252),(268,244),(292,262),(284,292),(254,296),(240,276)],
]
for poly in continents:
    d.polygon(poly, fill=(120, 178, 140), outline=(70, 130, 100))
for gx in range(24, 304, 28):
    d.line([gx, 146, gx, 348], fill=(190, 214, 224), width=1)
for gy in range(160, 348, 28):
    d.line([14, gy, 306, gy], fill=(190, 214, 224), width=1)
pins = {1:(282,282),2:(216,168),3:(178,178),4:(188,206),5:(204,222),6:(140,168),7:(58,196),
        8:(228,226),9:(104,252),10:(40,214),11:(266,196),12:(258,184),13:(196,232)}
for n,(px,py) in pins.items():
    d.ellipse([px-10,py-10,px+10,py+10], fill=RUBY, outline=WHITE, width=2)
    t = str(n); tw = d.textlength(t, font=font(11, True, True))
    d.text((px-tw/2, py-7), t, font=font(11, True, True), fill=WHITE)
fit_line(18, 330, "1 Papua · 2 Sarov · 3 Ukraine · 4 Gaza · 5 Hormuz · 6 UK/France", 11, INK, 288, True, True)
fit_line(18, 343, "7 US jobs · 8 India · 9 BTC · 10 OpenAI · 11-12 Korea · 13 Saudi", 11, INK, 288, True, True)

# ---------- left column: DATE CHECK ----------
rr([8, 362, 312, 612], (255, 238, 214), GOLD, 2, 10)
d.rectangle([8, 362, 312, 392], fill=RUBY)
d.text((18, 367), "DATE CHECK — READ THE DATES", font=font(16, True, True), fill=WHITE)
checks = [
    "Sarov blast: Thu night 3 Dec, disclosed Fri — not a Fri blast.",
    "Gaza: 22,500 flooded/damaged tents announced Thu; boy drowned Wed.",
    "Hormuz: 3-tanker mine story is an IRGC CLAIM Fri; 1-tanker claim was Thu, similar claim 1 Dec.",
    "Papua unrest mainly 1-2 Dec; police toll announced Fri.",
    "Houthi debris injuring 4 in Riyadh: Thu, not Fri.",
    "Ethiopia: amendment approved Thu; Friday proclamation sets 8 Dec effect.",
]
y = 400
for c in checks:
    d.ellipse([18, y+4, 26, y+12], fill=RUBY3)
    y = text_block(32, y, c, font(12, False, True), INK, 268, 14) + 5
d.text((18, y+2), "Only Friday developments are dated Friday.", font=font(13, True, True), fill=RUBY)

# ---------- centre heroes (1, 2, 5) ----------
heroes = [
    (1, "INDONESIA · PAPUA", "OFFICIAL", "mountain", (250, 222, 196),
     "62 dead in Papua + 2 in Kendari = 64",
     "Police Fri: 69 injured, 11,111 displaced; Wamena 39 dead. Unrest mainly 1-2 Dec.",
     "Reuters · AP"),
    (2, "RUSSIA · SAROV", "OFFICIAL", "factory", (226, 214, 232),
     "5 workers dead at Sarov arms site",
     "Thu night 3 Dec, disclosed Fri: powder charge exploded. Radiation normal.",
     "Reuters · AP"),
    (5, "IRAN · HORMUZ", "CLAIM", "ship", (206, 230, 240),
     "IRGC claim: 3 tankers hit mines",
     "Claimed Fri: 2 north of Khasab, 1 near Musandam. Not independently verified.",
     "AP · Arab News"),
]
hy = 118
for num, tag, status, kind, sky, head, deck, src in heroes:
    rr([318, hy, 688, hy+160], PAPER, RUBY, 2, 10)
    scene([326, hy+34, 468, hy+150], kind, sky, RUBY2)
    d.ellipse([326, hy+8, 354, hy+36], fill=RUBY)
    t = str(num); tw = d.textlength(t, font=font(16, True, True))
    d.text((340-tw/2, hy+12), t, font=font(16, True, True), fill=WHITE)
    d.text((360, hy+10), tag, font=font(14, True, True), fill=RUBY)
    sw = d.textlength(status, font=font(12, True, True)) + 14
    rr([688-8-sw, hy+8, 680, hy+28], GOLD if status == "CLAIM" else TEAL, None, 1, 6)
    d.text((688-1-sw, hy+11), status, font=font(12, True, True), fill=INK if status == "CLAIM" else WHITE)
    yy = text_block(478, hy+36, head, font(20, True, True), INK, 200, 22, 3)
    yy = text_block(478, yy+2, deck, font(12, False, True), (70, 52, 58), 200, 13, 3)
    d.text((478, hy+143), src, font=font(12, True, True), fill=MUTED)
    hy += 166

# ---------- right column: ALSO 14-41 ----------
rr([694, 118, 1016, 612], (246, 236, 224), RUBY, 2, 10)
d.rectangle([694, 118, 1016, 146], fill=RUBY2)
d.text((704, 123), "ALSO ON FRIDAY · 14-41", font=font(17, True, True), fill=WHITE)
also = [
    "OECD lifts world growth to 3.2% in 2026 — OECD/Reuters",
    "EU duties: China tyres 23.9-24%, paper 28.8-70.5% — Reuters",
    "Mercosur leaders meet Montevideo; Milei-Lula tension — Reuters",
    "Abby Choi ex-husband + 2 ex-in-laws life jail, HK — AP/BBC",
    "Ethiopia amended constitution effective 8 Dec — Fana/EBC",
    "Paris: ~40 nations on Russian shadow fleet — Reuters",
    "Estonia warns it could close Baltic Sea — DW/RND",
    "Kyiv mourning; sometimes 700 of 1,600 MW — Reuters",
    "4 Syrian officers' bodies reach Damascus — SANA/MEE",
    "Trump: Putin unlikely at Florida G20 14-15 Dec — AP",
    "Bolton sentencing Fri 09:30 EST; 5 yrs sought — Reuters",
    "Japan weighs ¥70tn / $439bn defence plan — Reuters",
    "France backs EU Tesla assisted-driving OK — Reuters",
    "6 EU public banks plan €500m+ defence funds — Reuters",
    "Tesla assisted-driving upgrade to some China cars — Reuters",
    "Kioxia US listing filing; 25% buyback ¥2.2tn — Reuters",
    "AirAsia carbon surcharge RM2-RM15 from 15 Jan — Reuters",
    "Sensex +429.57 to 83,796.94; Nifty 25,698.90 — HBL",
    "STOXX 600 -0.25% to 654.91, 08:00 GMT — Reuters",
    "Brent ~$93; gold ~$3,735/oz Fri snapshot — Moneycontrol",
    "Verstappen fastest Abu Dhabi FP1 1:26.381 — BBC",
    "Real Madrid extend Valverde to 30 Jun 2031 — Reuters",
    "Andhra 204/5 beat Punjab, reach final — IANS",
    "KL Rahul replaces Iyer as India ODI vice-capt — Reuters",
    "Amarinder Singh quits BJP, rejoins Congress — HBL",
    "Esther Wanja Muthoni back in Kenya with baby — PD",
    "M5.3 quake 113 km NW of Lata, Solomon Is — USGS",
    "Baroda 167/3 beat Vidarbha; final vs Andhra — HLS",
]
ay = 152
for i, line in enumerate(also, start=14):
    if i % 2 == 0:
        d.rectangle([700, ay-1, 1010, ay+15], fill=(255, 250, 238))
    d.text((704, ay), str(i), font=font(11, True, True), fill=RUBY)
    fit_line(728, ay, line, 12, INK, 280, False, True)
    ay += 16.4

# ---------- timeline strip (middle) ----------
rr([8, 618, 1016, 664], NAVY, None, 1, 10)
d.text((18, 623), "TIMELINE", font=font(14, True, True), fill=GOLD)
d.line([110, 641, 990, 641], fill=(120, 150, 190), width=3)
events = [("1-2 DEC", "Papua unrest", 150), ("THU 3 DEC", "Sarov blast · Gaza tents figure", 330),
          ("FRI 4 DEC", "tolls, claim, jobs, RBI announced", 560),
          ("8 DEC", "Ethiopia constitution", 745), ("14-15 DEC", "G20 Florida · EU Tesla vote", 920)]
for when, what, ex in events:
    d.ellipse([ex-6, 635, ex+6, 647], fill=GOLD, outline=WHITE, width=2)
    tw = d.textlength(when, font=font(12, True, True))
    d.text((ex-tw/2, 622), when, font=font(12, True, True), fill=WHITE)
    tw = d.textlength(what, font=font(11, False, True))
    d.text((max(112, min(ex-tw/2, 1010-tw)), 649), what, font=font(11, False, True), fill=(205, 220, 240))

# ---------- bottom terrace: remaining 10 leads, stepped ----------
for s in range(5):
    d.rectangle([0, 672+s*68, W, 740+s*68], fill=[(246,214,196),(242,198,188),(238,182,182),(232,164,172),(226,146,160)][s])
cards = [
    (3,"UKRAINE · WAR","drone",(222,232,246),"Ukraine hits Sverdlov plant",
     "Kyiv said it struck the Dzerzhinsk plant overnight into Fri; 2 industrial sites damaged, governor said.","Reuters · Ukraine GS"),
    (4,"GAZA · AID","tents",(214,234,240),"Gaza camps: 'disaster zones'",
     "Winter committee Fri urged move to higher ground. 22,500 tents figure was Thu.","Anadolu · ANTARA"),
    (6,"RUSSIA · UK/FRANCE","phone",(238,226,240),"Transcript row deepens",
     "Burnham-Macron call: UK envoy Casey called transcript fake Fri; France protested.","Reuters · AP"),
    (7,"UNITED STATES · JOBS","chart",(220,240,226),"US payrolls -6,000 in Nov",
     "Far below +90,000 forecast; jobless 4.1% to 4.0% as labour force shrank. Oct revised +144,000.","Reuters · BLS"),
    (8,"INDIA · RATES","bank",(250,236,200),"RBI hikes repo rate 50 bp to 6.00%",
     "MPC voted 5-1 Fri; Oct retail inflation 6.09%, above 6% cap. Stance: calibrated tightening.","RBI · Reuters"),
    (9,"MARKETS · CRYPTO","coin",(252,240,205),"Bitcoin near $51,100 Fri",
     "Friday snapshot, lowest since Aug 2024; US spot BTC ETFs lost $715.6m Thu.","CoinDesk · Reuters"),
    (10,"TECH · OPENAI","chip",(222,228,248),"OpenAI ~$50bn, flat 2 months",
     "WSJ Fri: year to Nov, ~20% below Q4 internal target; Nvidia fell ~4% early.","WSJ · Investopedia"),
    (11,"S KOREA · COURTS","gavel",(240,230,214),"Yoon sentence cut 30 to 23 years",
     "Seoul appeals court Fri in N Korea drone case; Kim also 23 yrs, Yeo 10 yrs.","Reuters · Yonhap"),
    (12,"N KOREA · SUBMARINE","sub",(206,228,242),"8,700-ton nuclear sub nears end",
     "S Korean intel Fri: final construction stage; reactor readiness unclear.","Reuters · Yonhap"),
    (13,"SAUDI · HOUTHI","shield",(226,242,222),"Saudi intercepts Houthi missile",
     "Toward Riyadh Fri, second straight night. Debris injuries were Thu.","Al Jazeera · SPA"),
]
for idx, (num, tag, kind, sky, head, deck, src) in enumerate(cards):
    col, row = idx % 5, idx // 5
    x0 = 8 + col * 203
    y0 = 670 + row * 164 + (6 if col % 2 else 0)   # terrace step
    x1, y1 = x0 + 196, y0 + 156
    rr([x0, y0, x1, y1], PAPER, RUBY, 2, 9)
    scene([x0+6, y0+26, x0+86, y0+92], kind, sky, RUBY2)
    d.ellipse([x0+6, y0+5, x0+28, y0+27], fill=RUBY)
    t = str(num); tw = d.textlength(t, font=font(13, True, True))
    d.text((x0+17-tw/2, y0+8), t, font=font(13, True, True), fill=WHITE)
    fit_line(x0+32, y0+8, tag, 12, RUBY, 158, True, True)
    yy = text_block(x0+92, y0+28, head, font(14, True, True), INK, 98, 15, 4)
    text_block(x0+8, y0+96, deck, font(12, False, True), (70, 52, 58), 180, 14, 3)
    d.text((x0+8, y1-16), src, font=font(11, True, True), fill=MUTED)

# ---------- footer ----------
d.rectangle([0, 1002, W, H], fill=RUBY)
fit_line(12, 1006, "41 stories checked against two sources each · Friday developments only are dated Friday · "
                   "claims labelled CLAIM · sources on every card", 13, WHITE, 1000, True, True)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
