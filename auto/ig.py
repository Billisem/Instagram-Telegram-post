import sys
from content_car import CAR
from content_vid import VID
# Instagram caption: post text + hashtags only (no social footer; the footer stays in Telegram via tg.py)
k = sys.argv[1]
sp = CAR.get(k) or VID[k]
print(sp["cap"])
