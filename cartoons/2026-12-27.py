# KASS-mtv cartoon, 27 December 2026: "Msimu wa ahadi" (promise season)
# Linked story: Western Kenya leaders back Ruto for 2027 at Bukhungu III.
# All characters are fictional.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Msimu wa ahadi"
G = GROUND(2)


def rally(later):
    p = [sky(2, "dry" if later else "day"), ground(2, "dry" if later else "green"),
         crowd(G + 10, col="#a1887f" if later else "#90a4ae")]
    if later:
        p.append(sign(500, G + 10, ["BARABARA MPYA", "COMING SOON!"], tilt=-9, old=True, note="(tangu 2022)"))
        p.append(weeds((450, 475, 525, 550), G + 10))
        p.append(pothole(430, 525) + pothole(600, 500, 40))
        p.append(leaflet(360, 515, -12) + leaflet(930, 530, 8))
    else:
        p.append(sign(500, G + 10, ["BARABARA MPYA", "COMING SOON!"]))
    p.append(mheshimiwa(190, 330, 0.95, belly=1.35 if later else 1.0))
    p.append(podium(190, 340))
    if not later:
        p.append(leaflet(400, 330, -18) + leaflet(380, 400, 14) + leaflet(610, 360, -8))
    p.append(wanjiku(830, 545, 0.95, "sad" if later else "happy"))
    if later:
        p.append(child(705, 548, 0.95))
    lines = ["Kura yako ni yangu!", "Maji bure! Good roads!", "Jobs kwa kila kijana!"]
    if later:
        lines.append("...safari hii ni kweli!")
    p.append(bubble(340, 22, 330, 182 if later else 150, 222, 160, lines, 25, side="left"))
    if later:
        p.append(bubble(680, 60, 300, 130, 815, 238, ["Ahadi zile zile...", "na sufuria", "bado iko tupu."], 22, think=True))
    else:
        p.append(bubble(680, 60, 290, 120, 820, 228, ["Asante Mheshimiwa!", "This time, mambo", "itabadilika!"], 22))
    return "".join(p)


PANELS = [("2022", rally(False)), ("2027", rally(True))]

VIDEO_LINES = ["Kampeni 2022", "Miaka 5 baadaye..."]
VIDEO_END = ["Ahadi zile zile.", "Sufuria bado tupu."]
