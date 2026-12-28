# KASS-mtv cartoon, 28 December 2026: "Msimu wa kuhama" (season of party-hopping)
# Linked story: Malala quits DCP for Sifuna's Linda Mwananchi Movement.
# All characters are fictional. Mheshimiwa belongs to no party.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Msimu wa kuhama"
G = GROUND(2)


def scene(later):
    p = [sky(2, "dusk" if later else "day"), ground(2, "green"),
         crowd(G + 10, col="#a1887f" if later else "#90a4ae", seed=7 if later else 4)]
    p.append(mheshimiwa(190, 330, 0.95, mood="sly" if later else "grin", arm="point" if later else "mic"))
    p.append(podium(190, 340, top="CHAMA KIPYA" if later else "CHAMA HIKI", bottom="MHESHIMIWA"))
    p.append(kijana(600, 545, 0.95, "angry" if later else "hopeful", prop="certificate"))
    p.append(wanjiku(850, 545, 0.95, "sad" if later else "happy"))
    if not later:
        p.append(leaflet(420, 380, -14, "MILELE!") + leaflet(700, 330, 10, "MILELE!"))
        p.append(bubble(330, 20, 340, 120, 222, 160, ["Chama hiki ni", "nyumba yangu milele!"], 25, side="left"))
        p.append(bubble(700, 40, 270, 110, 845, 228, ["Huyu ni wetu", "kabisa!"], 23))
    else:
        p.append(leaflet(420, 380, 12, "AHADI") + leaflet(380, 300, -8, "AHADI"))
        p.append(bubble(320, 15, 330, 120, 222, 160, ["Sauti ya watu imeniita...", "nimehama!"], 22, side="left"))
        p.append(bubble(450, 145, 250, 70, 600, 230, ["Milele = siku moja?"], 21))
        p.append(bubble(700, 15, 285, 120, 845, 228, ["Chama kipya,", "sufuria ile ile."], 22))
    return "".join(p)


PANELS = [("JANA", scene(False)), ("LEO", scene(True))]

VIDEO_LINES = ["Jana...", "Leo..."]
VIDEO_END = ["Chama kinabadilika.", "Sufuria haibadiliki."]
