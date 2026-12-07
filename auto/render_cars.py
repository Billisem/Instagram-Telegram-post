import sys
from engine import *
from content_car import CAR
for k in (sys.argv[1:] or CAR):
    carousel(CAR[k], f"out/{k}")
    print(k, len(CAR[k]["slides"]))
