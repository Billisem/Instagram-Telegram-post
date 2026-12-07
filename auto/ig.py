import sys
from engine import FOOT
from content_car import CAR
from content_vid import VID
k = sys.argv[1]
sp = CAR.get(k) or VID[k]
cap = sp["cap"]
if "\n\n#" in cap:
    a, b = cap.split("\n\n#", 1)
    cap = a + "\n\n" + FOOT + "\n\n#" + b
else:
    cap += "\n\n" + FOOT
print(cap)
