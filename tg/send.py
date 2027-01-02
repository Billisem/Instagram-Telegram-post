#!/usr/bin/env python3
"""Kunlik Telegram posti. Ishlatish: python3 tg/send.py words|kiip|gram|visa [--day N] [--dry]
Token faqat TG_BOT_TOKEN env dan olinadi. Hech qachon chop etilmaydi."""
import sys, os, json, datetime, subprocess, urllib.request, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
START = datetime.date(2027, 1, 3)   # 1-kun
CH = "@BILLISEM_BLOG"
FOOT = "📱Telegram 📱Instagram 😎Youtube\n♡ ㅤ ❍ㅤ ⎙ㅤ ⌲\nˡᶦᵏᵉ ᶜᵒᵐᵐᵉⁿᵗ ˢᵃᵛᵉ ˢʰᵃʳᵉ\n🇺🇿➖➖➖➖➖➖🇰🇷"
PROMO = "TOPIK yoki KIIP imtihoningiz yaqinlashyapti, lekin siz imtihondan nechi ball olishingizni bilmayapsizmi? Quyidagi link orqali kirib mock test yechish orqali imtihondan necha ball ola olishingizni bilib oling.\nKirish: https://hanavon.app/"
LINKS = {"📱Telegram": "https://t.me/BILLISEM_BLOG", "📱Instagram": "https://www.instagram.com/billisem_korea/", "😎Youtube": "https://www.youtube.com/@BILLISEM"}
def u16(s): return len(s.encode("utf-16-le")) // 2
def ents(text):
    out = []
    for w, url in LINKS.items():
        i = text.find(w)
        if i >= 0: out.append({"type": "text_link", "offset": u16(text[:i]), "length": u16(w), "url": url})
    return out
def call(method, data, files=None):
    tok = os.environ.get("TG_BOT_TOKEN", "").strip()
    if not tok: print("NO_TOKEN"); sys.exit(3)
    cmd = ["curl", "-s", f"https://api.telegram.org/bot{tok}/{method}"]
    for k, v in data.items(): cmd += ["--form-string", f"{k}={v}"]
    for k, v in (files or {}).items(): cmd += ["-F", f"{k}=@{v}"]
    r = subprocess.run(cmd, capture_output=True, text=True).stdout
    try: j = json.loads(r)
    except Exception: print("TG_FAIL bad response"); sys.exit(2)
    if not j.get("ok"): print("TG_FAIL", j.get("description")); sys.exit(2)
    return j["result"]
def main():
    kind = sys.argv[1]; dry = "--dry" in sys.argv
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
    day = (today - START).days + 1
    if "--day" in sys.argv: day = int(sys.argv[sys.argv.index("--day") + 1])
    if kind == "k31":
        day = 0
    elif not 1 <= day <= 30: print(f"NO_ITEM day={day}"); return
    mark = ROOT / "sent" / f"{kind}_{day:02d}"
    if mark.exists() and "--force" not in sys.argv: print("ALREADY_SENT", kind, day); return
    if kind == "words":
        src = ROOT / "words" / f"d{day:02d}.tsv"
        rows = [l.split("|") for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]
        assert len(rows) == 40 and all(len(r) == 5 for r in rows), "words format"
        d = START + datetime.timedelta(days=day - 1)
        tpl = (ROOT / "words_template.html").read_text(encoding="utf-8")
        html = (tpl.replace("/*WORDS*/[]", json.dumps(rows, ensure_ascii=False)).replace("__N__", "40")
                .replace("__TITLE__", "TOPIK 2 · 40 ta so'z").replace("__SUB__", f"{day}-kun · testlar bilan").replace("__KEY__", f"t2w{day}"))
        out = ROOT / "out" / f"TOPIK2_40_soz_{d.isoformat()}.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        cap = "📚 Bugungi 40 ta TOPIK 2 so'z + test. Faylni brauzerda oching (telefonda ham ishlaydi).\n\n" + PROMO + "\n🇺🇿➖➖➖➖➖➖🇰🇷"
        if dry: print("DRY ok", out.name, len(html)); return
        r = call("sendDocument", {"chat_id": CH, "caption": cap}, {"document": str(out)})
    else:
        if kind == "k31": path = ROOT / "extra" / "k31.txt"
        else:
            sub, pre = {"kiip": ("kiip", "k"), "gram": ("grammar", "g"), "visa": ("visa", "v")}[kind]
            path = ROOT / sub / f"{pre}{day:02d}.txt"
        text = path.read_text(encoding="utf-8").rstrip("\n")
        if not text.endswith(FOOT): text += "\n\n" + PROMO + "\n" + FOOT
        if dry: print("DRY ok", len(text)); return
        r = call("sendMessage", {"chat_id": CH, "text": text, "entities": json.dumps(ents(text)), "disable_web_page_preview": "true"})
    mark.parent.mkdir(exist_ok=True); mark.write_text(str(r["message_id"]) + "\n")
    print("TG_OK message_id", r["message_id"])
main()
