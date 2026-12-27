# KASS-mtv daily cartoon

One cartoon a day, tied to one of the day's stories. It goes to the website as an
**Opinion** post and to WhatsApp and Facebook as a picture.

## How to make one

1. Write a scene file `cartoons/YYYY-MM-DD.py` (copy `cartoons/2026-12-27.py`).
2. Draw it:
   `python3 -I tools/make_cartoon.py cartoons/YYYY-MM-DD.py --out images/YYYY-MM-DD-cartoon.png`
3. Open the picture and check every word fits inside its bubble and nothing covers a face.
4. Write `stories/YYYY-MM-DD-cartoon.json` with `"cartoon": true`, `"category": "Opinion"`,
   `"picture": "images/YYYY-MM-DD-cartoon.png"`, a title starting `Cartoon:`, 2-3 key points,
   60-200 words of content (what the cartoon shows and the news behind it, with a link
   to the KASS-mtv story), and sources (the linked KASS-mtv story and its main source).
5. `python3 -I tools/add_story.py stories/YYYY-MM-DD-cartoon.json`

## Video for Facebook Reels and TikTok

`python3 -I tools/make_cartoon_video.py cartoons/YYYY-MM-DD.py --out /tmp/kassmtv-cartoon-reel-YYYY-MM-DD.mp4 --sheet /tmp/reel-sheet.png`

Makes a tall 1080 x 1920 video (about 12-22 seconds, silent track) from the same scene:
people walk in, Mheshimiwa rises behind his podium, signs drop in, bubbles pop up in the
order they are drawn (so draw bubbles in the order they should be read). Open the sheet
to check it. Optional in the scene file:
`VIDEO_LINES = ["Kampeni 2022", "Miaka 5 baadaye..."]` (big line under each panel) and
`VIDEO_END = ["line 1", "line 2"]` (end screen). Never commit the video.

## Scene file

```python
from cartoon_kit import *
TITLE = "Msimu wa ahadi"          # 1-32 characters, shown top right
G = GROUND(2)                      # ground line for 2 panels (GROUND(1) for 1 panel)
PANELS = [("2022", svg1), ("2027", svg2)]   # 1 or 2 panels; label may be ""
```

Each panel is 1000 wide and 560 tall (1140 for a single panel). Start each panel
with `sky()` and `ground()`, then props, then people, then bubbles last.

| Piece | Call | Notes |
|---|---|---|
| Politician at podium | `mheshimiwa(x, y, s, belly, mood, arm)` + `podium(x, y+10)` | y = podium top (330 works). mood grin/sly/worried/shout; arm mic/wave/point/none |
| Politician standing | `mheshimiwa_standing(x, 545, 0.85, ...)` | feet at y |
| Mother | `wanjiku(x, 545, 0.95, mood, pot, baby)` | mood happy/sad/angry; pot empty/full/none |
| Child | `child(x, 548, 0.95, mood)` | sad/happy |
| Young person | `kijana(x, 545, 0.95, mood, prop, shirt)` | prop certificate/phone/ballot/money/helmet/none |
| Kenyan abroad | `ughaibuni(x, 545, 0.95, mood)` | suitcase + phone |
| Props | `sign`, `leaflet`, `crowd`, `weeds`, `pothole`, `money_bag`, `box` | see `tools/cartoon_kit.py` |
| Words | `bubble(x, y, w, h, mouth_x, mouth_y, lines, size, think, side)`, `caption_box` | about 13 characters per 100 px at size 24 |

Mouth positions: Mheshimiwa at podium (x, 330, 0.95) speaks from about (x+32, 160);
Wanjiku at (x, 545, 0.95) from about (x-10, 228). People's heads reach about y=230.

## Rules

- Fictional characters only. Never draw, name or hint at a real person (no real names,
  faces, party colours, logos or slogans). Mheshimiwa belongs to no party.
- Satire points at people with power: leaders, officials, systems, and sometimes
  voters' own choices (selling a vote, re-electing the same promises). Over a week,
  tease every side; never one side only.
- Never mock the poor, a tribe, a religion, women, disabled people, victims or the dead.
  No tribal or ethnic stereotypes. Nothing about a death, a disaster or a crime victim.
- Short words, mixing Kiswahili and English the way Kenyans talk. At most about
  12 words per bubble. The joke must make sense without reading the story.
- Facts in the cartoon (years, prices) must match the linked story.
