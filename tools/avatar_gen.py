"""Transportmeister avatar üreticisi (kendi çizimimiz, lisans derdi yok).
Kullanım: python3 tools/avatar_gen.py  -> art/avatars/player_XX.png (24) + driver_XXX.png (96) + onizleme.png
Aynı tohum (seed) her zaman aynı yüzü verir; Unity'de şoför id'si -> driver_XXX eşlemesi yapılır.
"""
import random, math, os
from PIL import Image, ImageDraw, ImageFilter

S = 1024  # çizim boyu (sonra 256'ya küçültülür, kenarlar yumuşar)
SKIN = ["#f6d7c3", "#eec1a0", "#d9a07a", "#b97a52", "#8d5638", "#5e3a26"]
HAIR = ["#2b1d16", "#4a2f1f", "#7a4a2a", "#b07a3c", "#d9b46a", "#8a8a8a", "#c75a2a", "#1e1e24"]
BG = [("#2a62b8", "#1b4f9c"), ("#f2b134", "#e09a12"), ("#4fb37a", "#2f8f5c"), ("#e0624f", "#c4463a"),
      ("#7d6be0", "#5e4cc4"), ("#2fb5a8", "#1f8f84"), ("#f08a3c", "#d46a1e"), ("#5b6b7d", "#3e4b5a")]
CLOTH = ["#1b4f9c", "#2f3a46", "#4fb37a", "#c4463a", "#7a5a3a", "#5e4cc4", "#e0e4ea"]

def shade(hexc, f):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    k = lambda v: max(0, min(255, int(v * f)))
    return (k(r), k(g), k(b))

def radial(size, c1, c2):
    im = Image.new('RGB', (size, size), c2); d = ImageDraw.Draw(im)
    c1, c2 = shade(c1, 1), shade(c2, 1)
    for i in range(60, 0, -1):
        t = i / 60; r = int(size * 0.75 * t)
        col = tuple(int(c1[j] * (1 - t) + c2[j] * t) for j in range(3))
        d.ellipse([size*0.38 - r, size*0.3 - r, size*0.38 + r, size*0.3 + r], fill=col)
    return im

def avatar(seed, female=None):
    rnd = random.Random(seed)
    female = rnd.random() < 0.4 if female is None else female
    skin = rnd.choice(SKIN); hair = rnd.choice(HAIR[:6] if rnd.random() < .85 else HAIR)
    bg = rnd.choice(BG); cloth = rnd.choice(CLOTH)
    outfit = rnd.choice(["vest", "vest", "shirt", "overall", "jacket"])
    head = rnd.choice(["none", "none", "none", "cap", "hardhat", "beanie"])
    hairstyle = rnd.choice(["long", "bun", "bob", "pony", "short"]) if female else rnd.choice(["short", "buzz", "side", "curly", "bald", "short"])
    if head == "hardhat" and hairstyle in ("bun", "pony"): hairstyle = "long"
    beard = (not female) and rnd.random() < 0.4; mustache = (not female) and not beard and rnd.random() < 0.25
    glasses = rnd.random() < 0.22

    im = radial(S, bg[0], bg[1]); d = ImageDraw.Draw(im)
    cx = S // 2; fy = int(S * 0.43)  # yüz merkezi
    fw, fh = int(S * 0.20), int(S * 0.24)
    # arka saç (uzun saç omuz arkası)
    if hairstyle in ("long", "bob"):
        ln = 0.62 if hairstyle == "long" else 0.50
        d.rounded_rectangle([cx - fw - 40, fy - fh + 20, cx + fw + 40, int(S * ln)], radius=120, fill=shade(hair, 0.85))
    # gövde / omuzlar
    d.ellipse([cx - 330, int(S * 0.70), cx + 330, int(S * 1.25)], fill=shade(cloth, 1))
    d.ellipse([cx - 300, int(S * 0.72), cx + 300, int(S * 1.20)], fill=shade(cloth, 1.12))
    # boyun
    d.rounded_rectangle([cx - 70, fy + fh - 60, cx + 70, int(S * 0.78)], radius=40, fill=shade(skin, 0.86))
    # yaka / kıyafet detayları
    if outfit in ("shirt", "jacket"):
        d.polygon([(cx - 90, int(S*.74)), (cx, int(S*.84)), (cx - 10, int(S*.74))], fill=shade('#ffffff', 0.95))
        d.polygon([(cx + 90, int(S*.74)), (cx, int(S*.84)), (cx + 10, int(S*.74))], fill=shade('#ffffff', 0.95))
    if outfit == "vest":  # ikaz yeleği
        d.ellipse([cx - 300, int(S * 0.72), cx + 300, int(S * 1.20)], fill=shade('#f5c518', 1))
        for x0 in (-230, 130):
            d.rectangle([cx + x0, int(S * .80), cx + x0 + 100, int(S * .86)], fill=shade('#dfe6ee', 1))
        d.polygon([(cx - 80, int(S*.73)), (cx, int(S*.90)), (cx + 80, int(S*.73))], fill=shade(cloth, 1))
    if outfit == "overall":
        d.rectangle([cx - 140, int(S*.80), cx - 100, int(S*1.0)], fill=shade('#1b4f9c', 0.9))
        d.rectangle([cx + 100, int(S*.80), cx + 140, int(S*1.0)], fill=shade('#1b4f9c', 0.9))
    # kulaklar
    for sx in (-1, 1):
        d.ellipse([cx + sx * fw - 38, fy - 30, cx + sx * fw + 38, fy + 60], fill=shade(skin, 0.92))
    # yüz
    d.ellipse([cx - fw, fy - fh, cx + fw, fy + fh], fill=shade(skin, 1))
    d.ellipse([cx - fw + 30, fy - fh + 20, cx + fw - 70, fy + fh - 80], fill=shade(skin, 1.05))  # ışık
    # saç (ön)
    hc = shade(hair, 1)
    if hairstyle != "bald":
        if hairstyle == "buzz":
            d.chord([cx - fw - 6, fy - fh - 10, cx + fw + 6, fy + 40], 180, 360, fill=shade(hair, 0.9))
        elif hairstyle == "curly":
            for a in range(0, 181, 18):
                r = math.radians(180 + a); x = cx + math.cos(r) * (fw - 10); y = fy - 40 + math.sin(r) * (fh - 10)
                d.ellipse([x - 62, y - 62, x + 62, y + 62], fill=hc)
        else:
            d.chord([cx - fw - 16, fy - fh - 24, cx + fw + 16, fy + 70], 180, 360, fill=hc)
            if hairstyle == "side":
                d.polygon([(cx - fw, fy - 40), (cx + 40, fy - fh + 10), (cx - fw + 20, fy - fh + 40)], fill=hc)
            if hairstyle in ("long", "bob", "pony", "bun"):
                d.pieslice([cx - fw - 20, fy - fh - 20, cx + fw + 20, fy + 40], 180, 270, fill=hc)
            if hairstyle == "bun":
                d.ellipse([cx - 70, fy - fh - 120, cx + 70, fy - fh + 10], fill=hc)
            if hairstyle == "pony":
                d.ellipse([cx + fw - 10, fy - 40, cx + fw + 90, fy + 160], fill=shade(hair, 0.9))
    # başlık
    if head == "cap":
        cc = rnd.choice(["#1b4f9c", "#f5c518", "#c4463a", "#2f3a46"])
        d.chord([cx - fw - 10, fy - fh - 60 - 40, cx + fw + 10, fy - 30], 180, 360, fill=shade(cc, 1))
        d.rounded_rectangle([cx - fw - 10, fy - 100, cx + fw + 120, fy - 65], radius=18, fill=shade(cc, 0.8))
        d.ellipse([cx - 22, fy - fh - 60 - 10, cx + 22, fy - fh - 60 + 30], fill=shade('#ffffff', 1))
    elif head == "hardhat":
        d.chord([cx - fw - 30, fy - fh - 60 - 60, cx + fw + 30, fy - 20], 180, 360, fill=shade('#f5c518', 1))
        d.rounded_rectangle([cx - fw - 60, fy - 100, cx + fw + 60, fy - 68], radius=16, fill=shade('#e0a800', 1))
        d.rectangle([cx - 14, fy - fh - 60 - 55, cx + 14, fy - 100], fill=shade('#ffdd55', 1))
    elif head == "beanie":
        bc = rnd.choice(["#c4463a", "#2f3a46", "#4fb37a", "#1b4f9c"])
        d.chord([cx - fw - 14, fy - fh - 60 - 50, cx + fw + 14, fy - 40], 180, 360, fill=shade(bc, 1))
        d.rounded_rectangle([cx - fw - 18, fy - 130, cx + fw + 18, fy - 70], radius=20, fill=shade(bc, 0.85))
    # kaşlar, gözler
    ey = fy + 10; ex = 72
    for sx in (-1, 1):
        d.rounded_rectangle([cx + sx * ex - 38, ey - 62, cx + sx * ex + 38, ey - 46], radius=8, fill=shade(hair, 0.7))
        d.ellipse([cx + sx * ex - 24, ey - 26, cx + sx * ex + 24, ey + 26], fill=(40, 34, 30))
        d.ellipse([cx + sx * ex - 8, ey - 16, cx + sx * ex + 6, ey - 2], fill=(255, 255, 255))
    if glasses:
        for sx in (-1, 1):
            d.ellipse([cx + sx * ex - 52, ey - 46, cx + sx * ex + 52, ey + 46], outline=(30, 30, 36), width=12)
        d.line([cx - ex + 52, ey - 6, cx + ex - 52, ey - 6], fill=(30, 30, 36), width=10)
    # yanaklar, burun, ağız
    for sx in (-1, 1):
        d.ellipse([cx + sx * 115 - 34, fy + 70, cx + sx * 115 + 34, fy + 110], fill=shade('#f08a8a', 0.95) if SKIN.index(skin) < 4 else shade(skin, 0.85))
    d.ellipse([cx - 20, fy + 50, cx + 20, fy + 90], fill=shade(skin, 0.85))
    if beard:
        d.chord([cx - fw + 10, fy - 30, cx + fw - 10, fy + fh + 30], 20, 160, fill=shade(hair, 0.95))
    if mustache or beard:
        d.ellipse([cx - 70, fy + 95, cx + 70, fy + 135], fill=shade(hair, 0.9))
    d.arc([cx - 60, fy + 90, cx + 60, fy + 160], 20, 160, fill=(120, 50, 45), width=14)
    # yakınlaştır: yüz çerçeveyi doldursun
    box = 780
    im = im.crop((cx - box // 2, fy - 360, cx + box // 2, fy - 360 + box)).resize((S, S), Image.LANCZOS)
    # rozet çerçevesi
    mask = Image.new('L', (S, S), 0); ImageDraw.Draw(mask).ellipse([0, 0, S - 1, S - 1], fill=255)
    out = Image.new('RGBA', (S, S), (0, 0, 0, 0)); out.paste(im, (0, 0), mask)
    ImageDraw.Draw(out).ellipse([8, 8, S - 9, S - 9], outline=(255, 255, 255, 255), width=28)
    return out.resize((256, 256), Image.LANCZOS)

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), '..', 'art', 'avatars'); os.makedirs(root, exist_ok=True)
    players = [avatar(1000 + i, female=(i % 2 == 1)) for i in range(24)]
    for i, a in enumerate(players): a.save(os.path.join(root, f'player_{i:02d}.png'), optimize=True)
    drivers = [avatar(5000 + i) for i in range(96)]
    for i, a in enumerate(drivers): a.save(os.path.join(root, f'driver_{i:03d}.png'), optimize=True)
    sheet = Image.new('RGBA', (8 * 132, 3 * 132), (245, 242, 235, 255))
    for i, a in enumerate(players): sheet.alpha_composite(a.resize((124, 124), Image.LANCZOS), ((i % 8) * 132 + 4, (i // 8) * 132 + 4))
    sheet.save(os.path.join(root, 'onizleme_oyuncu.png'))
    print('ok')
