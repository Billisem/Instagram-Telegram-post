import sys, os
from engine import *
from content_vid import VID
k = sys.argv[1]
if not os.path.exists("music.wav"):
    music("music.wav")
os.makedirs("out", exist_ok=True)
print(k, video(VID[k], f"out/{k}.mp4", sys.argv[2] if len(sys.argv) > 2 else "music.wav"))
