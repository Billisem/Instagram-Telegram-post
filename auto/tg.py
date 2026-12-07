import sys, json, os, urllib.request, urllib.parse
# usage: tg.py text <id>   | tg.py video <id> <mp4>    (token read from file given by env TG_TOKEN_FILE)
from engine import FOOT, tg_text
from content_car import CAR
from content_vid import VID
tok = open(os.environ["TG_TOKEN_FILE"]).read().strip()
CH = "@BILLISEM_BLOG"
LINKS = {"📱Telegram": "https://t.me/BILLISEM_BLOG", "📱Instagram": "https://www.instagram.com/billisem_korea/", "😎Youtube": "https://www.youtube.com/@BILLISEM"}
def u16(s): return len(s.encode("utf-16-le")) // 2
def ents(text):
    out = []
    for w, url in LINKS.items():
        i = text.find(w)
        if i >= 0:
            out.append({"type": "text_link", "offset": u16(text[:i]), "length": u16(w), "url": url})
    return out
def call(m, data=None, files=None):
    import subprocess
    cmd = ["curl", "-s", f"https://api.telegram.org/bot{tok}/{m}"]
    for k, v in (data or {}).items(): cmd += ["--form-string", f"{k}={v}"]
    for k, v in (files or {}).items(): cmd += ["-F", f"{k}=@{v}"]
    return subprocess.run(cmd, capture_output=True, text=True).stdout
k = sys.argv[2]
if sys.argv[1] == "text":
    t = tg_text(CAR[k])
    print(call("sendMessage", {"chat_id": CH, "text": t, "entities": json.dumps(ents(t)), "disable_web_page_preview": "true"})[:200])
else:
    sp = VID[k]
    body = sp["cap"].split("\n\n#")[0] + "\n\n" + FOOT
    print(call("sendVideo", {"chat_id": CH, "caption": body, "caption_entities": json.dumps(ents(body)), "supports_streaming": "true", "width": "1080", "height": "1920"}, {"video": sys.argv[3]})[:200])
