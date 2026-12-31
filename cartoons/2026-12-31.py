# KASS-mtv cartoon, 31 December 2026: "Debe tupu"
# Linked story: Ruto calls Sifuna 'Mr Empty', dares the opposition to show its plan.
# Teases BOTH sides: two politicians of no party trade insults while the voter's tin is empty.
# All characters are fictional. Mheshimiwa belongs to no party.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Debe tupu"
G = GROUND(2)


def mkutano():
    p = [sky(2, "day"), ground(2, "green"), crowd(G + 10, col="#90a4ae", seed=5)]
    p.append(mheshimiwa(220, 330, 0.95, mood="shout", arm="point"))
    p.append(podium(220, 340, top="MKUTANO", bottom="MHESHIMIWA A"))
    p.append(mheshimiwa(760, 330, 0.95, mood="shout", arm="mic", suit="#5d4037"))
    p.append(podium(760, 340, top="MKUTANO", bottom="MHESHIMIWA B"))
    p.append(bubble(300, 20, 250, 110, 250, 165, ["Wewe ni", "debe tupu!"], 26, side="left"))
    p.append(bubble(470, 150, 225, 110, 740, 168, ["Wewe ndiye", "debe tupu!"], 23, side="right"))
    return "".join(p)


def nyumbani():
    p = [sky(2, "dusk"), ground(2, "dry")]
    p.append(wanjiku(220, 545, 0.95, "angry", pot="empty"))
    p.append(box(330, 545, 90, 110, "#b0bec5", "UNGA"))
    p.append(child(480, 548, 0.9, "sad"))
    p.append(kijana(760, 545, 0.95, "angry", prop="certificate"))
    p.append(bubble(40, 95, 330, 110, 215, 228, ["Debe tupu kweli", "ni hili la unga!"], 24))
    p.append(bubble(560, 40, 420, 120, 765, 230, ["Matusi tumesikia.", "Mpango wa kazi uko wapi?"], 23))
    return "".join(p)


PANELS = [("MKUTANONI", mkutano()), ("NYUMBANI", nyumbani())]

VIDEO_LINES = ["Mkutanoni...", "Nyumbani..."]
VIDEO_END = ["Wanatupiana matusi.", "Debe la unga bado tupu."]
