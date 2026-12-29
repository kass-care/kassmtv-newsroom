# KASS-mtv cartoon, 29 December 2026: "Karibu nyumbani... lipa kwanza"
# Linked story: Kenya's visitor health insurance rule catches diaspora families
# with US-born children (about $44 per person, per Mwakilishi).
# All characters are fictional. Mheshimiwa belongs to no party.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Karibu nyumbani"
G = GROUND(2)


def campaign():
    p = [sky(2, "day"), ground(2, "green"), crowd(G + 10, col="#90a4ae", seed=5)]
    p.append(mheshimiwa(200, 330, 0.95, mood="grin", arm="mic"))
    p.append(podium(200, 340, top="DIASPORA DAY", bottom="MHESHIMIWA"))
    p.append(ughaibuni(640, 545, 0.95, "happy"))
    p.append(child(800, 548, 0.95, "happy"))
    p.append(bubble(330, 20, 330, 120, 232, 160, ["Diaspora, rudini nyumbani!", "Karibuni sana!"], 23, side="left"))
    p.append(bubble(700, 50, 280, 110, 680, 232, ["Tunakuja Krismasi", "na watoto!"], 23))
    return "".join(p)


def airport():
    p = [sky(2, "day"), ground(2, "city")]
    p.append(sign(150, 545, ["INSURANCE", "$44 KILA MGENI"], note="Lipa kabla ya kupanda"))
    p.append(ughaibuni(430, 545, 0.95, "worried"))
    p.append(child(570, 548, 0.95, "sad"))
    p.append(mheshimiwa_standing(840, 545, 0.85, mood="sly", arm="wave"))
    p.append(bubble(230, 85, 360, 110, 450, 236, ["Mtoto wangu ni mgeni", "kwa nyumba ya babu?!"], 22))
    p.append(bubble(500, 215, 230, 66, 575, 395, ["Baba, mimi ni mgeni?"], 19))
    p.append(bubble(680, 15, 305, 110, 855, 232, ["Karibu sana!", "Lakini lipa kwanza."], 22))
    return "".join(p)


PANELS = [("KAMPENI", campaign()), ("UWANJANI", airport())]

VIDEO_LINES = ["Kampeni...", "Uwanja wa ndege..."]
VIDEO_END = ["Karibu nyumbani...", "lakini lipa kwanza."]
