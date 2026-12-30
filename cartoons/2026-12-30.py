# KASS-mtv cartoon, 30 December 2026: "Mashine ya bilioni"
# Linked story: Review board clears IEBC's Sh14.3 billion election technology tender.
# All characters are fictional. Mheshimiwa belongs to no party.
from cartoon_kit import *  # noqa: F401,F403

TITLE = "Mashine ya bilioni"
G = GROUND(2)


def launch():
    p = [sky(2, "day"), ground(2, "green"), crowd(G + 10, col="#90a4ae", seed=9)]
    p.append(mheshimiwa(200, 330, 0.95, mood="grin", arm="mic"))
    p.append(podium(200, 340, top="MASHINE MPYA", bottom="MHESHIMIWA"))
    p.append(money_bag(440, 545, 1.25, label="14.3bn"))
    p.append(kijana(640, 545, 0.95, "hopeful", prop="phone"))
    p.append(wanjiku(860, 545, 0.95, "happy", pot="empty"))
    p.append(bubble(330, 20, 340, 120, 232, 160, ["Mashine ya Sh14.3 bilioni!", "Teknolojia ya kisasa!"], 22, side="left"))
    p.append(bubble(700, 40, 285, 110, 860, 228, ["Wow, bilioni", "kumi na nne!"], 23))
    return "".join(p)


def mtaani():
    p = [sky(2, "dusk"), ground(2, "dry")]
    p.append(sign(140, 545, ["KAZI: HAKUNA", "FEES: JANUARI"], old=True))
    p.append(kijana(400, 545, 0.95, "angry", prop="certificate"))
    p.append(wanjiku(600, 545, 0.95, "sad", pot="empty"))
    p.append(mheshimiwa_standing(850, 545, 0.85, mood="sly", arm="wave"))
    p.append(bubble(235, 20, 270, 110, 410, 230, ["Na mashine ya", "kunipa kazi je?"], 22))
    p.append(bubble(522, 120, 200, 70, 598, 228, ["Na ya ugali?"], 21))
    p.append(bubble(700, 20, 285, 110, 865, 232, ["Hiyo ni", "Phase Two!"], 24))
    return "".join(p)


PANELS = [("TENDA", launch()), ("MTAANI", mtaani())]

VIDEO_LINES = ["Tenda imepita...", "Mtaani..."]
VIDEO_END = ["Mashine ya kura: tayari.", "Ya kazi: Phase Two."]
