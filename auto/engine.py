# autopost engine: carousels, videos, music, telegram text. Usage: python3 engine.py <cmd> <id> [outdir]
import sys, os, json, subprocess, wave
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get("FONT", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
FOOT = "📱Telegram 📱Instagram 😎Youtube\n♡ ㅤ ❍ㅤ ⎙ㅤ ⌲\nˡᶦᵏᵉ ᶜᵒᵐᵐᵉⁿᵗ ˢᵃᵛᵉ ˢʰᵃʳᵉ\n🇺🇿➖➖➖➖➖➖🇰🇷"
TH = {
    "topik": dict(bg=((14, 20, 48), (44, 24, 82)), tx=(255, 255, 255), gr=(176, 184, 210), ac=(255, 211, 60), rd=(255, 99, 99),
                  gn=(92, 220, 140), cd=(40, 44, 90), ln=None, bl=(255, 128, 104), pill=(255, 211, 60), pt=(20, 20, 40), chip=(255, 211, 60), ct=(20, 20, 40)),
    "kiip": dict(bg=((250, 246, 236), (240, 232, 214)), tx=(20, 33, 70), gr=(104, 110, 134), ac=(205, 46, 58), rd=(205, 46, 58),
                 gn=(22, 150, 90), cd=(255, 255, 255), ln=(224, 215, 196), bl=(0, 71, 160), pill=(20, 33, 70), pt=(255, 255, 255), chip=None, ct=(255, 255, 255)),
}


def F(size):
    try:
        return ImageFont.truetype(FONT, size, index=1)
    except Exception:
        return ImageFont.truetype(FONT, size)


def wrap(d, s, font, maxw):
    out = []
    for para in s.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw or not cur:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


_D = ImageDraw.Draw(Image.new("RGB", (4, 4)))


def lines(s, size, maxw):
    return wrap(_D, s, F(size), maxw)


def put(d, x, y, s, size, col, maxw=900, gap=1.25):
    for ln in lines(s, size, maxw):
        d.text((x, y), ln, font=F(size), fill=col)
        y += int(size * gap)
    return y


def hgt(s, size, maxw, gap=1.25):
    return int(size * gap) * len(lines(s, size, maxw)) if s else 0


def optlines(o, size, maxw):
    f = F(size)
    out = []
    for para in o.split("\n"):
        cur = ""
        for tok in para.split("   "):
            t = (cur + "   " + tok) if cur else tok
            if _D.textlength(t, font=f) <= maxw or not cur:
                cur = t
            else:
                out.append(cur)
                cur = tok
        out.append(cur)
    return "\n".join(out)


def bgimg(th, W, H):
    t = TH[th]
    im = Image.new("RGB", (W, H))
    px = im.load()
    c1, c2 = t["bg"]
    for y in range(H):
        col = tuple(int(c1[i] + (c2[i] - c1[i]) * y / (H - 1)) for i in range(3))
        for x in range(W):
            px[x, y] = col
    return im


def frame(th, i, n, tag):
    t = TH[th]
    W, H = 1080, 1350
    im = bgimg(th, W, H)
    d = ImageDraw.Draw(im)
    if th == "kiip":
        d.rectangle((0, 0, W // 2, 22), fill=t["rd"])
        d.rectangle((W // 2, 0, W, 22), fill=t["bl"])
    else:
        d.rounded_rectangle((60, 40, W - 60, 52), 6, fill=(70, 70, 110))
        d.rounded_rectangle((60, 40, 60 + int((W - 120) * i / n), 52), 6, fill=t["ac"])
    if tag:
        d.rounded_rectangle((60, 66, 60 + int(d.textlength(tag, font=F(32))) + 56, 124), 29, fill=t["pill"])
        d.text((88, 72), tag, font=F(32), fill=t["pt"])
    d.text((60, H - 70), "@billisem_korea", font=F(30), fill=t["gr"])
    lab = f"{i}/{n}"
    d.text((W - 60 - d.textlength(lab, font=F(30)), H - 70), lab, font=F(30), fill=t["gr"])
    return im, d


def card(d, th, y, h, bar=None):
    t = TH[th]
    d.rounded_rectangle((60, y, 1020, y + h), 32, fill=t["cd"], outline=t["ln"], width=3 if t["ln"] else 0)
    if bar:
        d.rounded_rectangle((60, y, 84, y + h), 12, fill=bar)


def head(d, th, y, a, b):
    t = TH[th]
    d.text((60, y), a, font=F(90), fill=t["tx"])
    x = 60 + int(d.textlength(a, font=F(90))) + 28
    bs = 46
    while bs > 28 and x + d.textlength(b, font=F(bs)) > 1020:
        bs -= 2
    d.text((x, y + 40 + (46 - bs) // 2), b, font=F(bs), fill=t["gr"])


def slide(th, spec, i, n, tag):
    t = TH[th]
    ty = spec["type"]
    if ty == "cover":
        im, d = frame(th, i, n, spec.get("kicker", ""))
        size = 150
        while d.textlength(spec["title"], font=F(size)) > 960 and size > 70:
            size -= 8
        d.text((60, 210), spec["title"], font=F(size), fill=t["tx"])
        y = put(d, 60, 210 + int(size * 1.3), spec["l1"], 76, t["rd"], 960)
        y = put(d, 60, y + 4, spec.get("sub", ""), 44, t["gr"], 960)
        cy = max(y + 50, 700)
        for k, c in enumerate(spec.get("chips", [])):
            x = 60 + (k % 2) * 490
            yy = cy + (k // 2) * 150
            col = t["rd"] if (k + k // 2) % 2 == 0 else t["bl"]
            d.rounded_rectangle((x, yy, x + 460, yy + 120), 30, fill=col)
            w = d.textlength(c, font=F(56))
            d.text((x + (460 - w) / 2, yy + 24), c, font=F(56), fill=(255, 255, 255))
        put(d, 60, cy + 330, spec.get("blurb", ""), 44, t["tx"], 960)
        d.text((60, 1210), "Suring >>>", font=F(46), fill=t["ac"])
        return im
    if ty == "cards":
        im, d = frame(th, i, n, tag)
        head(d, th, 150, spec["head"], spec.get("sub", ""))
        rows = spec["rows"]
        sc = 1.3
        while True:
            hs = []
            for r in rows:
                h = 26 + hgt(r.get("a", ""), int(30 * sc), 860) + hgt(r["b"], int(50 * sc), 860, 1.2) + hgt(r.get("c", ""), int(33 * sc), 860) + 20
                hs.append(h)
            if sum(hs) + 22 * (len(rows) - 1) <= 1180 - 290 or sc < 0.7:
                break
            sc -= 0.05
        y = 290
        cols = [t["rd"], t["bl"]]
        for k, (r, h) in enumerate(zip(rows, hs)):
            card(d, th, y, h, cols[k % 2])
            yy = y + 20
            if r.get("a"):
                yy = put(d, 110, yy, r["a"], int(30 * sc), t["gr"], 860)
            yy = put(d, 110, yy, r["b"], int(50 * sc), t["tx"], 860, 1.2)
            if r.get("c"):
                put(d, 110, yy + 2, r["c"], int(33 * sc), t["rd"] if th == "kiip" else t["ac"], 860)
            y += h + 22
        if spec.get("foot"):
            put(d, 60, min(y + 10, 1215), spec["foot"], 36, t["gr"], 960)
        return im
    if ty == "quiz":
        im, d = frame(th, i, n, spec.get("tag", "Mini test"))
        sc = 1.3
        while True:
            hh = [24 + hgt(q["q"], int(44 * sc), 860, 1.25) + 14 + hgt(optlines(q["o"], int(40 * sc), 880), int(40 * sc), 2000, 1.3) + 26 for q in spec["qs"]]
            wmax = max(_D.textlength(ln, font=F(int(40 * sc))) for q in spec["qs"] for ln in optlines(q["o"], int(40 * sc), 880).split("\n"))
            if (sum(hh) + 24 * (len(hh) - 1) <= 1100 and wmax <= 880) or sc < 0.7:
                break
            sc -= 0.05
        y = 160
        for q, h in zip(spec["qs"], hh):
            card(d, th, y, h)
            yy = put(d, 100, y + 24, q["q"], int(44 * sc), t["tx"], 860, 1.25)
            put(d, 100, yy + 14, optlines(q["o"], int(40 * sc), 880), int(40 * sc), t["rd"] if th == "kiip" else t["ac"], 2000, 1.3)
            y += h + 24
        return im
    if ty == "answers":
        im, d = frame(th, i, n, "Javoblar")
        y = 160
        for k, a in enumerate(spec["ans"], 1):
            card(d, th, y, 200)
            d.text((100, y + 24), f"{k})", font=F(52), fill=t["gr"])
            d.text((190, y + 14), a["a"], font=F(62), fill=t["gn"])
            put(d, 100, y + 120, a["e"], 34, t["tx"], 860)
            y += 225
        put(d, 60, y + 20, "Saqlab qo'ying, imtihondan oldin\nqayta ko'rib chiqing.", 44, t["tx"], 960)
        if spec.get("foot"):
            put(d, 60, y + 190, spec["foot"], 44, t["rd"], 960)
        return im
    raise ValueError(ty)


def carousel(sp, out):
    os.makedirs(out, exist_ok=True)
    n = len(sp["slides"])
    for i, s in enumerate(sp["slides"], 1):
        slide(sp["theme"], s, i, n, sp.get("tag", "")).save(f"{out}/{i}.jpg", quality=92)


def tg_text(sp):
    L = [sp["tgtitle"], ""]
    for s in sp["slides"]:
        if s["type"] == "cards":
            L.append(f"▪️ {s['head']}")
            for r in s["rows"]:
                L.append("• " + r["b"].replace("\n", " ") + (" — " + r["c"].replace("\n", " ") if r.get("c") else ""))
            L.append("")
        elif s["type"] == "quiz":
            L.append("✍️ Mini test:")
            for q in s["qs"]:
                L.append(q["q"].replace("\n", " "))
                L.append(q["o"].replace("\n", " / "))
            L.append("")
        elif s["type"] == "answers":
            L.append("Javob: " + " / ".join(a["a"] for a in s["ans"]))
            L.append("")
    L.append(FOOT)
    return "\n".join(L)


# ---------------- music ----------------
def music(path, total=70.0):
    import numpy as np
    SR = 44100
    beat = 60.0 / 84
    bar = beat * 4
    n = int(SR * total)
    rng = np.random.default_rng(7)
    hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
    chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 59, 64], [55, 59, 62, 64]]
    bass = [45, 41, 48, 43]
    mix = np.zeros(n)

    def env(L, a, r):
        e = np.ones(L)
        na, nr = int(a * SR), int(r * SR)
        e[:na] = np.linspace(0, 1, na)
        e[-nr:] = np.linspace(1, 0, nr)
        return e

    for i in range(int(total / bar) + 1):
        s = int(i * bar * SR)
        if s >= n:
            break
        L = min(int(bar * SR), n - s)
        tt = np.arange(L) / SR
        ch = chords[i % 4]
        pad = np.zeros(L)
        for k, m in enumerate(ch):
            f = hz(m + 12)
            pad += np.sin(2 * np.pi * f * tt) + 0.6 * np.sin(2 * np.pi * f * 1.004 * tt + k) + 0.25 * np.sin(4 * np.pi * f * tt)
        mix[s:s + L] += pad * env(L, 0.3, 0.6) * 0.045
        mix[s:s + L] += np.sin(2 * np.pi * hz(bass[i % 4]) * tt) * env(L, 0.02, 0.25) * 0.20
        for j in range(8):
            ps = int(j * beat / 2 * SR)
            pl = min(int(0.5 * SR), L - ps)
            if pl > 0:
                tp = np.arange(pl) / SR
                mix[s + ps:s + ps + pl] += np.sin(2 * np.pi * hz(ch[j % 4] + 24) * tp) * np.exp(-tp * 7) * 0.05
        for bt in range(4):
            ks = int(bt * beat * SR)
            if bt in (0, 2):
                kl = int(0.22 * SR)
                if ks + kl <= L:
                    tk = np.arange(kl) / SR
                    fr = 120 * np.exp(-tk * 22) + 45
                    mix[s + ks:s + ks + kl] += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tk * 14) * 0.45
            else:
                sl = int(0.12 * SR)
                if ks + sl <= L:
                    tk = np.arange(sl) / SR
                    mix[s + ks:s + ks + sl] += rng.standard_normal(sl) * np.exp(-tk * 30) * 0.10
            hs, hl = int((bt + 0.5) * beat * SR), int(0.05 * SR)
            if hs + hl <= L:
                th = np.arange(hl) / SR
                mix[s + hs:s + hs + hl] += rng.standard_normal(hl) * np.exp(-th * 90) * 0.05
    try:
        from scipy.signal import lfilter
        out = lfilter([0.35], [1, -0.65], mix)
    except Exception:
        out = np.zeros(n)
        acc = 0.0
        for i in range(n):
            acc += 0.35 * (mix[i] - acc)
            out[i] = acc
    out = out / (np.abs(out).max() + 1e-9) * 0.55
    fi, fo = int(0.5 * SR), int(2.5 * SR)
    out[:fi] *= np.linspace(0, 1, fi)
    out[-fo:] *= np.linspace(1, 0, fo)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.column_stack([pcm, pcm]).flatten().tobytes())


# ---------------- video ----------------
VW, VH, FPS = 1080, 1920, 30


def timg(txt, size, col, maxw=940, sp=1.25):
    f = F(size)
    ls = lines(txt, size, maxw)
    lh = int(size * sp)
    img = Image.new("RGBA", (maxw + 40, lh * len(ls) + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(ls):
        d.text(((img.width - d.textlength(ln, font=f)) / 2, i * lh + 10), ln, font=f, fill=col + (255,))
    return img


def bimg(w, h, col, th, rad=36):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ln = TH[th]["ln"] if col == TH[th]["cd"] else None
    ImageDraw.Draw(img).rounded_rectangle([0, 0, w - 1, h - 1], radius=rad, fill=col + (255,), outline=(ln + (255,)) if ln else None, width=3 if ln else 0)
    return img


class El:
    def __init__(self, img, cy, delay=0.0, dur=None, anim="up"):
        if isinstance(dur, str):
            dur, anim = None, dur
        self.img, self.cy, self.delay, self.dur, self.anim = img, cy, delay, dur, anim


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def paste(cv, el, t):
    lt = t - el.delay
    if lt < 0 or (el.dur is not None and lt > el.dur):
        return
    p = ease(lt / 0.35)
    img, oy, al = el.img, 0, p
    if el.anim == "up":
        oy = int((1 - p) * 60)
    elif el.anim == "pop":
        s = 0.7 + 0.3 * p
        if s < 0.999:
            img = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BILINEAR)
    elif el.anim == "wipe":
        im2 = img.crop((0, 0, max(1, int(img.width * p)), img.height))
        cv.alpha_composite(im2, (VW // 2 - el.img.width // 2, el.cy - el.img.height // 2))
        return
    if al < 1.0:
        a = img.getchannel("A").point(lambda v: int(v * al))
        img = img.copy()
        img.putalpha(a)
    cv.alpha_composite(img, (VW // 2 - img.width // 2, el.cy - img.height // 2 + oy))


def scenes_for(sp):
    th = sp["theme"]
    T = TH[th]
    X, G, A, R, N, B, CD = T["tx"], T["gr"], T["ac"], T["rd"], T["gn"], T["bl"], T["cd"]
    DK = (10, 40, 24) if th == "topik" else (255, 255, 255)
    ti = timg
    bx = lambda w, h, c: bimg(w, h, c, th)
    sc = []
    S = lambda dur, els: sc.append((dur, els))
    tag = sp["tag"]
    S(5.0, [El(ti(tag, 40, A, 1000), 520, 0.0), El(ti(sp["h1"], 100, X, 1000), 740, 0.2, anim="pop"), El(ti(sp["h2"], 100, B, 1000), 930, 0.8, anim="pop"),
            El(bx(980, 230, CD), 1380, 1.9, anim="fade"), El(ti(sp["hbox"], 100, A if th == "topik" else B, 940), 1380, 2.0, anim="pop")])
    if sp["kind"] == "grammar":
        S(6.5, [El(ti("Bu gap nima degani?", 80, X, 980), 420, 0.0), El(bx(980, 380, CD), 800, 0.3, anim="fade"), El(ti(sp["q"], 120, X, 940, 1.3), 790, 0.4),
                El(ti("O'ylab ko'ring...", 60, G, 860), 1130, 1.2), El(ti("3", 220, A), 1450, 2.2, 1.3, "pop"), El(ti("2", 220, A), 1450, 3.5, 1.3, "pop"), El(ti("1", 220, A), 1450, 4.8, 1.3, "pop")])
        S(8.0, [El(ti("Javob", 70, A), 380, 0.0), El(ti(sp["ans"][0], 90, X, 980, 1.3), 650, 0.4), El(ti(sp["ans"][1], 62, N, 940), 900, 2.0),
                El(bx(980, 260, CD), 1250, 3.4, anim="fade"), El(ti(sp["pat"], 100, A, 940), 1250, 3.5, anim="pop"), El(ti(sp["rule"], 54, X, 940), 1480, 4.6)])
        e = sp["ex"]
        S(10.0, [El(ti("Yana misollar", 70, A), 380, 0.0), El(bx(980, 330, CD), 720, 0.4, anim="fade"), El(ti(e[0][0], 74, X, 940, 1.25), 690, 0.5), El(ti(e[0][1], 42, G, 900), 850, 1.0),
                 El(bx(980, 330, CD), 1120, 3.8, anim="fade"), El(ti(e[1][0], 74, X, 940, 1.25), 1090, 3.9), El(ti(e[1][1], 42, G, 900), 1250, 4.4), El(ti(sp["exnote"], 54, B, 940), 1560, 6.5)])
        S(10.0, [El(bx(520, 150, R), 430, 0.0, anim="pop"), El(ti("XATO", 100, (255, 255, 255), 500), 428, 0.0, anim="pop"), El(ti(sp["wrong"], 90, G, 960), 620, 0.3),
                 El(Image.new("RGBA", (700, 10), R + (255,)), 620, 1.2, anim="wipe"), El(ti(sp["wrongnote"], 52, R, 940), 770, 1.8),
                 El(bx(620, 150, N), 1010, 4.2, anim="pop"), El(ti("TO'G'RI", 100, DK, 600), 1008, 4.2, anim="pop"), El(ti(sp["right"], 90, X, 960), 1200, 4.7), El(ti(sp["rightnote"], 56, A, 980), 1430, 6.0)])
        q = sp["quiz"]
        o = q["opts"]
        S(10.0, [El(ti("MINI TEST", 100, A), 400, 0.0, "pop"), El(ti(q["q"], 74, X, 940), 570, 0.5), El(ti(q["hint"], 40, G, 940), 680, 0.9),
                 El(bx(980, 200, CD), 880, 1.5, "fade"), El(ti("1)  " + o[0], 68, X, 920), 870, 1.6), El(bx(980, 200, CD), 1140, 2.0, "fade"), El(ti("2)  " + o[1], 68, X, 920), 1130, 2.1),
                 El(ti("3", 180, A), 1450, 3.0, 1.3, "pop"), El(ti("2", 180, A), 1450, 4.3, 1.3, "pop"), El(ti("1", 180, A), 1450, 5.6, 1.3, "pop"),
                 El(bx(980, 200, N), 880 if q["ok"] == 0 else 1140, 7.0, anim="pop"), El(ti(f"{q['ok'] + 1})  " + o[q["ok"]], 68, DK, 920), 870 if q["ok"] == 0 else 1130, 7.0, anim="pop"), El(ti(q["expl"], 54, N, 940), 1450, 7.3)])
    else:
        it = sp["items"]
        S(5.0, [El(ti(sp["intro"][0], 88, B, 980), 560, 0.0, "pop"), El(ti(sp["intro"][1], 60, X, 980), 760, 0.6), El(ti(sp["intro"][2], 50, G, 980), 930, 1.4), El(ti(sp["intro"][3], 70, A, 980), 1250, 2.6, "pop")])
        for i, (big, name, a, b) in enumerate(it, 1):
            S(6.5, [El(ti(f"{i}/{len(it)}", 54, G), 400, 0.0), El(bx(980, 440, CD), 770, 0.2, "fade"), El(ti(big, 120, A, 940), 690, 0.3, "pop"), El(ti(name, 104, B, 940), 890, 1.0, "pop"),
                    El(ti(a, 56, X, 940, 1.3), 1230, 2.0), El(ti(b, 48, G, 940, 1.3), 1480, 3.4)])
        q = sp["quiz"]
        o = q["opts"]
        els = [El(ti("MINI TEST", 100, A), 330, 0.0, "pop")]
        y = 520
        for ln in q["q"]:
            els.append(El(ti(ln, 56, X, 940), y, 0.5))
            y += 150
        base = 880
        for k, op in enumerate(o):
            yy = base + 195 * k
            els += [El(bx(980, 170, CD), yy, 1.5 + 0.4 * k, "fade"), El(ti(f"{k + 1})  " + op, 60, X, 920), yy - 5, 1.6 + 0.4 * k)]
        els += [El(ti("3", 180, A), 1560, 3.2, 1.3, "pop"), El(ti("2", 180, A), 1560, 4.5, 1.3, "pop"), El(ti("1", 180, A), 1560, 5.8, 1.3, "pop")]
        yy = base + 195 * q["ok"]
        els += [El(bx(980, 170, N), yy, 7.2, "pop"), El(ti(f"{q['ok'] + 1})  " + o[q["ok"]], 60, (255, 255, 255), 920), yy - 5, 7.2, "pop"), El(ti(q["expl"], 70, N, 940), 1560, 7.5)]
        S(10.0, els)
    S(5.0, [El(ti("Saqlab qo'ying", 120, A, 980), 760, 0.0, "pop"), El(ti("Do'stingizga yuboring", 82, X, 980), 1020, 0.8), El(ti("Obuna bo'ling", 90, B), 1290, 1.6, "pop")])
    return sc


def video(sp, out, audio=None):
    th = sp["theme"]
    T = TH[th]
    sc = scenes_for(sp)
    total = sum(s[0] for s in sc)
    bgv = bgimg(th, VW, VH).convert("RGBA")
    br = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
    d = ImageDraw.Draw(br)
    t = "@billisem_korea"
    d.text(((VW - d.textlength(t, font=F(38))) / 2, VH - 150), t, font=F(38), fill=T["gr"] + (255,))
    if th == "kiip":
        d.rectangle([0, 0, VW // 2, 20], fill=T["rd"] + (255,))
        d.rectangle([VW // 2, 0, VW, 20], fill=T["bl"] + (255,))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-"]
    if audio:
        cmd += ["-i", audio]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p"]
    if audio:
        cmd += ["-c:a", "aac", "-b:a", "160k", "-af", f"apad,afade=t=out:st={total - 2.5}:d=2.5", "-shortest"]
    cmd += ["-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    starts, acc = [], 0.0
    for dur, _ in sc:
        starts.append(acc)
        acc += dur
    si = 0
    for fi in range(int(total * FPS)):
        tt = fi / FPS
        while si + 1 < len(sc) and tt >= starts[si + 1]:
            si += 1
        cv = bgv.copy()
        for el in sc[si][1]:
            paste(cv, el, tt - starts[si])
        cv.alpha_composite(br)
        dd = ImageDraw.Draw(cv)
        dd.rectangle([0, 24, int(VW * tt / total), 36], fill=(T["ac"] if th == "topik" else (20, 33, 70)) + (255,))
        p.stdin.write(cv.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    return total
