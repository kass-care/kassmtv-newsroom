# KASS-mtv cartoon, 2 January 2027: "Address mpya"
# Linked story: USCIS address rule starts January 8: report a move within 10 days or risk a fine.
# Teases a system whose rules change with big fines, and the old habit of telling only the Post Office.
# All characters are fictional.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Address mpya"
G = GROUND(2)


def kuhama():
    p = [sky(2, "day"), ground(2, "green")]
    p.append(box(560, 430, 380, 300, colour="#ffe0b2", label="NYUMBA MPYA"))
    p.append(ughaibuni(330, 545, 0.95, "happy"))
    p.append(bubble(60, 75, 420, 110, 330, 228, ["Nimehama! Nimeambia", "Post Office. Tayari!"], 24))
    return "".join(p)


def barua():
    p = [sky(2, "dusk"), ground(2, "green")]
    p.append(sign(500, 545, ["FAINI HADI $5,000", "JELA HADI SIKU 30"], note="Kuanzia Jan 8"))
    p.append(ughaibuni(230, 545, 0.95, "worried"))
    p.append(kijana(790, 545, 0.95, "hopeful", prop="phone"))
    p.append(bubble(20, 75, 300, 110, 230, 228, ["Faini?! Na Post", "Office je?"], 24))
    p.append(bubble(640, 20, 350, 130, 790, 230, ["Haitoshi! Ripoti USCIS", "ndani ya siku 10."], 23))
    return "".join(p)


PANELS = [("MAREKANI", kuhama()), ("SHERIA MPYA", barua())]

VIDEO_LINES = ["Umehama nyumba?", "Sheria mpya ya USCIS..."]
VIDEO_END = ["Post Office haitoshi.", "Ripoti USCIS: siku 10."]
