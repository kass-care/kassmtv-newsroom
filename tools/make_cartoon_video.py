#!/usr/bin/env python3
"""Turn the day's cartoon scene into a short tall video for Facebook Reels and TikTok.

Usage:
  python3 -I tools/make_cartoon_video.py cartoons/2026-12-27.py --out /tmp/cartoon.mp4

Uses the same scene file as tools/make_cartoon.py. Optional extras in the scene file:
  VIDEO_LINES = ["Kampeni 2022", "Kampeni 2027"]   # big line under each panel
  VIDEO_END   = ["Ahadi zile zile.", "Sufuria bado tupu."]   # end screen (1-2 lines)
People walk in (Mheshimiwa at a podium rises up), signs and papers drop in and
speech bubbles pop up in the order they are drawn. 1080 x 1920, 25 fps, about
12-22 seconds, with a silent sound track (add music in TikTok / Facebook).
Needs Node.js with Playwright and ffmpeg. Do not commit the video.
"""

import argparse
import json
import os
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cartoon_kit as kit  # noqa: E402

W, H = 1080, 1920
S = 1.04          # panel scale
PX = 20
PY = 200
GAP = 24


def esc(t):
    return kit._esc(t)


def build(title, panels, lines, end):
    n = len(panels)
    ph = kit.PANEL_H[n]
    parts = []
    for i, (label, inner) in enumerate(panels):
        y = PY + i * (ph * S + GAP)
        tag = ""
        if label:
            w = max(120, 26 + 22 * len(label))
            tag = (f'<rect x="20" y="22" width="{w}" height="50" rx="10" fill="{kit.INK}"/>'
                   f'<text x="{20 + w/2}" y="57" text-anchor="middle" font-family="Archivo" font-size="30" fill="#ffd54f">{esc(label)}</text>')
        parts.append(f'''<clipPath id="vc{i}"><rect x="0" y="0" width="{kit.PANEL_W}" height="{ph}" rx="18"/></clipPath>
<g class="panel" id="p{i}" transform="translate({PX},{y}) scale({S})"><g clip-path="url(#vc{i})">{inner}{tag}</g>
<rect x="0" y="0" width="{kit.PANEL_W}" height="{ph}" rx="18" fill="none" stroke="{kit.INK}" stroke-width="6"/></g>''')
    caps = "".join(f'<text class="cap" id="c{i}" x="540" y="1530" text-anchor="middle" font-family="Archivo" font-size="64" fill="#fff" opacity="0">{esc(l)}</text>'
                   for i, l in enumerate(lines))
    end = list(end)[:2] or [title]
    end_svg = "".join(f'<text x="540" y="{820 + i*92}" text-anchor="middle" font-family="Archivo" font-size="68" fill="{"#fff" if i == 0 else "#ffd54f"}">{esc(l)}</text>' for i, l in enumerate(end))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="#0b1530"/>
<path d="M46,58 l42,22 l-42,22 Z" fill="none" stroke="#e53935" stroke-width="8" stroke-linejoin="round"/>
<text x="106" y="100" font-family="Archivo" font-size="46" fill="#fff">KASS-mtv</text>
<text x="370" y="100" font-family="InterB" font-size="32" fill="#ffd54f">CARTOON</text>
<text x="1040" y="100" text-anchor="end" font-family="InterB" font-size="32" fill="#b0bec5">{esc(title)}</text>
{"".join(parts)}
{caps}
<text x="540" y="1860" text-anchor="middle" font-family="InterB" font-size="30" fill="#90a4ae">kassmtvusa.com · Characters are fictional</text>
<rect x="0" y="1896" width="{W}" height="8" fill="#111"/><rect x="0" y="1904" width="{W}" height="8" fill="#c62828"/><rect x="0" y="1912" width="{W}" height="8" fill="#2e7d32"/>
<g id="intro"><rect width="{W}" height="{H}" fill="#0b1530"/>
<path d="M440,700 l120,64 l-120,64 Z" fill="none" stroke="#e53935" stroke-width="18" stroke-linejoin="round"/>
<text x="540" y="960" text-anchor="middle" font-family="Archivo" font-size="96" fill="#fff">KASS-mtv</text>
<text x="540" y="1040" text-anchor="middle" font-family="InterB" font-size="48" fill="#ffd54f">CARTOON</text>
<text x="540" y="1200" text-anchor="middle" font-family="Archivo" font-size="72" fill="#fff">{esc(title)}</text></g>
<g id="outro" opacity="0"><rect width="{W}" height="{H}" fill="#0b1530"/>{end_svg}
<path d="M440,1040 l70,38 l-70,38 Z" fill="none" stroke="#e53935" stroke-width="12" stroke-linejoin="round"/>
<text x="540" y="1220" text-anchor="middle" font-family="Archivo" font-size="64" fill="#fff">KASS-mtv Diaspora News</text>
<text x="540" y="1300" text-anchor="middle" font-family="InterB" font-size="44" fill="#90caf9">kassmtvusa.com</text>
<text x="540" y="1400" text-anchor="middle" font-family="InterB" font-size="36" fill="#b0bec5">Follow for a new cartoon every day</text></g>
</svg>'''
    return svg


JS = r"""
const clamp=x=>Math.max(0,Math.min(1,x)), lin=(t,a,b)=>clamp((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c=1.9;return x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
const PW=1000;
const items=[]; let t=1.3; const panels=[];
document.querySelectorAll('.panel').forEach((p,i)=>{
  const start=t; panels.push({el:p,start,cap:document.getElementById('c'+i)});
  let k=start+0.2;
  p.querySelectorAll('.k-prop').forEach(e=>{items.push({e,b:e.getBBox(),kind:'drop',at:k}); k+=0.12;});
  let c=start+0.4;
  p.querySelectorAll('.k-char').forEach(e=>{items.push({e,b:e.getBBox(),kind:e.dataset.enter==='rise'?'rise':'side',at:c}); c+=0.5;});
  let b=Math.max(k,c)+0.5;
  p.querySelectorAll('.k-bubble').forEach(e=>{const lines=e.querySelectorAll('tspan').length||1; items.push({e,b:e.getBBox(),kind:'pop',at:b}); b+=0.9+0.35*lines;});
  t=b+1.2;
});
const OUT=t; window.TOTAL=OUT+2.8;
function tf(e,tx,ty,s,r,ox,oy){e.setAttribute('transform',`translate(${tx},${ty}) translate(${ox},${oy}) rotate(${r}) scale(${s}) translate(${-ox},${-oy})`);}
window.render=function(T){
  document.getElementById('intro').setAttribute('opacity',1-lin(T,1.0,1.35));
  document.getElementById('outro').setAttribute('opacity',lin(T,OUT,OUT+0.4));
  panels.forEach((p,i)=>{p.el.setAttribute('opacity',lin(T,p.start,p.start+0.3));
    const nxt=panels[i+1]; if(p.cap) p.cap.setAttribute('opacity',lin(T,p.start,p.start+0.3)*(nxt?1-lin(T,nxt.start,nxt.start+0.2):1));});
  for(const it of items){const {e,b,kind,at}=it; const cx=b.x+b.width/2, cy=b.y+b.height/2;
    if(kind==='side'){const d=eo(lin(T,at,at+1.0)); const off=cx<PW/2?-(b.x+b.width+40):(PW-b.x+40);
      tf(e,(1-d)*off,-Math.abs(Math.sin(T*9))*12*(d<1?1:0),1,0,cx,b.y+b.height);
      e.setAttribute('opacity',T<at?0:1);}
    else if(kind==='rise'){const d=eo(lin(T,at,at+0.7)); tf(e,0,(1-d)*(b.height+60),1,Math.sin(T*5)*1.2*d,cx,b.y+b.height); e.setAttribute('opacity',T<at?0:1);}
    else if(kind==='drop'){const d=back(lin(T,at,at+0.5)); tf(e,0,(1-d)*-120,1,0,cx,cy); e.setAttribute('opacity',lin(T,at,at+0.15));}
    else {const d=back(lin(T,at,at+0.4)); tf(e,0,0,Math.max(0.001,d),0,cx,b.y+b.height); e.setAttribute('opacity',lin(T,at,at+0.1));}
  }
};
"""

NODE = r"""
const {chromium}=require('playwright');
(async()=>{const [,,page,dir,fps]=process.argv;
const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+page);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.evaluate(()=>render(0));
const total=await p.evaluate(()=>window.TOTAL);const n=Math.round(total*+fps);
for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/+fps);
 await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
console.log(total.toFixed(1));await br.close();})().catch(e=>{console.error(e);process.exit(1);});
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sheet", help="also save a contact sheet of 12 frames (PNG) to check the video")
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("STOP: ffmpeg is not installed")

    sc = runpy.run_path(a.scene)
    title = str(sc.get("TITLE", "")).strip()
    panels = list(sc.get("PANELS") or [])
    if not title or len(panels) not in (1, 2):
        sys.exit("STOP: the scene needs TITLE and 1 or 2 PANELS")
    lines = list(sc.get("VIDEO_LINES") or [lbl for lbl, _ in panels])
    end = list(sc.get("VIDEO_END") or [title])

    svg = build(title, panels, lines, end)
    fonts = os.path.join(HERE, "fonts")
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Archivo;src:url(file://{fonts}/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:InterB;src:url(file://{fonts}/Inter-Bold.otf)}}
body{{margin:0}}</style></head><body>{svg}<script>{JS}</script></body></html>'''
    out = os.path.abspath(a.out)
    with tempfile.TemporaryDirectory() as tmp:
        page = os.path.join(tmp, "v.html")
        open(page, "w", encoding="utf-8").write(html)
        js = os.path.join(tmp, "cap.js")
        open(js, "w").write(NODE)
        fr = os.path.join(tmp, "fr")
        os.makedirs(fr)
        r = subprocess.run(["node", js, page, fr, "25"], capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("STOP: drawing failed: " + (r.stderr or r.stdout)[-800:])
        secs = r.stdout.strip()
        if a.sheet:
            from PIL import Image
            frames = sorted(os.listdir(fr))
            pick = [frames[int(i * (len(frames) - 1) / 11)] for i in range(12)]
            sheet = Image.new("RGB", (270 * 6, 480 * 2), "black")
            for i, f in enumerate(pick):
                sheet.paste(Image.open(os.path.join(fr, f)).resize((270, 480)), ((i % 6) * 270, (i // 6) * 480))
            sheet.save(a.sheet)
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "25", "-i", os.path.join(fr, "f%04d.jpg"),
                            "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-movflags", "+faststart", out], capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("STOP: video encoding failed: " + r.stderr[-800:])
        print("Video: %s (%s seconds)" % (out, secs))


if __name__ == "__main__":
    main()
