# KASS-mtv cartoon, 1 January 2027: "Nipimeni kwa numbers"
# Linked story: Ruto says he will hand over power if he loses in 2027, defends record in Kakamega
# (asked voters to judge him on economic figures).
# Teases leaders who speak in big national figures while families measure life at home.
# All characters are fictional. Mheshimiwa belongs to no party.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Nipimeni kwa numbers"
G = GROUND(2)


def studio():
    p = [sky(2, "day"), ground(2, "green"), crowd(G + 10, col="#90a4ae", seed=3)]
    p.append(mheshimiwa(260, 330, 0.95, mood="grin", arm="point"))
    p.append(podium(260, 340, top="MWAKA MPYA", bottom="MHESHIMIWA"))
    p.append(sign(760, 545, ["RESERVES: JUU", "RATES: CHINI"], note="Numbers za juu"))
    p.append(bubble(450, 30, 330, 120, 292, 160, ["Heri ya mwaka mpya!", "Nipimeni kwa numbers!"], 23, side="left"))
    return "".join(p)


def nyumbani():
    p = [sky(2, "dusk"), ground(2, "dry")]
    p.append(wanjiku(230, 545, 0.95, "sad", pot="empty"))
    p.append(child(380, 548, 0.9, "sad"))
    p.append(kijana(760, 545, 0.95, "angry", prop="certificate"))
    p.append(bubble(30, 60, 340, 110, 222, 228, ["Sawa. Mimi napima", "kwa sufuria hii."], 24))
    p.append(bubble(540, 40, 440, 120, 765, 230, ["Na mimi kwa CV", "hamsini bila jibu."], 24))
    return "".join(p)


PANELS = [("TV YA MWAKA MPYA", studio()), ("NYUMBANI", nyumbani())]

VIDEO_LINES = ["Mwaka mpya, numbers mpya...", "Nyumbani..."]
VIDEO_END = ["Numbers za juu ni nzuri.", "Lakini sufuria ndiyo kipimo."]
