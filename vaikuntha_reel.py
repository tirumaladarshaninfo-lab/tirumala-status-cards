"""Build a Vaikuntha Dwara Darshanam news Reel (1080x1920, multi-slide) with TTD meeting photos.
Usage: python3 vaikuntha_reel.py <img_dir> <out.mp4> [music.m4a]
Source: news.tirumala.org (TTD CPRO), 10 Dec 2026."""
import os, sys, subprocess, tempfile, base64
from playwright.sync_api import sync_playwright

IMG = os.path.abspath(sys.argv[1])
OUT = sys.argv[2]
MUSIC = sys.argv[3] if len(sys.argv) > 3 else None
W, H = 1080, 1920
def fp(n):  # embed as data URI so set_content can render it
    with open(os.path.join(IMG, n), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

CSS = """
*{margin:0;padding:0;box-sizing:border-box;font-family:'DejaVu Sans',Inter,sans-serif}
body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff3cf;
background:radial-gradient(ellipse at 50% 14%,#3a5a7a 0%,#1d2f4a 32%,#120d1c 64%),#120d1c}
.frame{position:absolute;inset:0;border:14px solid transparent;z-index:9;pointer-events:none;
border-image:linear-gradient(180deg,#f7d77a,#b8862b,#f7d77a,#8a5a14) 1}
.pillar{position:absolute;top:0;bottom:150px;width:34px;z-index:8;opacity:.95;
background:repeating-linear-gradient(180deg,#c99a3c 0 16px,#f5d27a 16px 23px,#8a5a14 23px 27px)}
.pillar.l{left:14px}.pillar.r{right:14px}
.lamp{position:absolute;bottom:156px;font-size:30px;z-index:8}.lamp.l{left:18px}.lamp.r{right:18px}
.wrap{position:absolute;left:70px;right:70px;top:46px;bottom:0;display:flex;flex-direction:column;align-items:center}
.body{width:100%;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;padding:18px 0 6px}
.brand{font-family:'DejaVu Serif',Georgia,serif;font-size:50px;font-weight:700;color:#f5c94c;white-space:nowrap;
text-shadow:0 3px 0 #7a4b0e,0 0 18px rgba(245,201,76,.45);letter-spacing:1px}
.tags{color:#f3e2b5;font-size:14px;letter-spacing:3px;margin-top:2px}
.kicker{margin-top:16px;background:linear-gradient(180deg,#1f3a73,#0e1e46);color:#fff;border:3px solid #e6b54a;
border-radius:30px;padding:8px 34px;font-size:24px;font-weight:800;letter-spacing:2px}
.ttl{margin-top:16px;width:100%;background:linear-gradient(180deg,#9b1b1b,#5e0b0e);border:4px solid #e6b54a;
border-radius:34px;padding:18px 20px;text-align:center;box-shadow:0 6px 0 #3d0608}
.ttl h1{font-family:'DejaVu Serif',Georgia,serif;font-size:54px;line-height:1.08;color:#fff3cf;letter-spacing:1px}
.ttl .sub{margin-top:8px;font-size:26px;color:#f5d77a;font-weight:700}
.hero{margin-top:22px;width:100%;border:5px solid #e6b54a;border-radius:20px;overflow:hidden;box-shadow:0 0 0 3px #7a4b0e;background:#000}
.hero img{width:100%;display:block;object-fit:cover}
.cap{width:100%;text-align:center;font-size:19px;color:#e9d7a8;margin-top:8px;font-style:italic}
.grp{width:100%;display:flex;flex-direction:column;align-items:center}
.dates{margin-top:22px;display:flex;gap:16px;width:100%}
.dates .d{flex:1;background:#fff8e6;color:#2a1608;border:4px solid #e6b54a;border-radius:16px;padding:16px 8px;text-align:center}
.dates .d b{display:block;font-size:46px;color:#8a0f14;line-height:1}
.dates .d span{font-size:18px;font-weight:700}
.stat{margin-top:22px;width:100%;background:#fff8e6;color:#2a1608;border:5px solid #e6b54a;border-radius:20px;
padding:24px;text-align:center;box-shadow:0 0 0 3px #7a4b0e}
.stat .big{font-size:120px;font-weight:900;color:#8a0f14;line-height:1}
.stat .lab{font-size:36px;font-weight:800;margin-top:8px}
.stat .cmp{margin-top:18px;font-size:28px;color:#14502b;font-weight:800}
.stat .cmp s{color:#8a6a2a;text-decoration:none}
.rows{margin-top:20px;width:100%;display:flex;flex-direction:column;gap:14px}
.row{display:flex;align-items:center;gap:18px;background:#fff8e6;color:#2a1608;border:4px solid #e6b54a;
border-radius:16px;padding:20px 20px}
.row .ic{flex:0 0 70px;height:70px;border-radius:50%;background:#7d0f14;color:#fff3cf;display:flex;
align-items:center;justify-content:center;font-size:34px}
.row .tx{font-size:27px;font-weight:700;line-height:1.2}
.row .tx small{display:block;font-size:20px;font-weight:600;color:#5a3a10;margin-top:3px}
.tok{margin-top:20px;width:100%;display:flex;gap:16px}
.tok .c{flex:1;border:4px solid #e6b54a;border-radius:18px;padding:18px 14px;text-align:center}
.tok .c.a{background:linear-gradient(180deg,#a3171c,#6a0b10)}
.tok .c.b{background:linear-gradient(180deg,#1f6a3a,#0f4424)}
.tok .c .dd{font-size:30px;font-weight:900;color:#f5d77a}
.tok .c .tt{font-size:23px;font-weight:800;margin-top:6px}
.tok .c .ss{font-size:18px;margin-top:4px;color:#f3e2b5}
.note{margin-top:20px;width:100%;background:linear-gradient(180deg,#1f3a73,#0e1e46);border:3px solid #e6b54a;
border-radius:16px;padding:18px 22px;font-size:24px;line-height:1.35;color:#fff3cf;text-align:center}
.note b{color:#f5c94c}
.foot{position:absolute;left:0;right:0;bottom:0;height:140px;background:linear-gradient(180deg,#6a0b10,#3d0608);
border-top:4px solid #e6b54a;display:flex;align-items:center;justify-content:space-around;color:#f3e2b5;
font-size:15px;padding:0 34px;gap:18px;text-align:center;z-index:7}
.foot b{display:block;font-size:30px;color:#f5c94c}.foot .c b{font-size:17px;color:#fff;margin-top:2px}
.src{margin-bottom:150px;font-size:16px;color:#d9c79d;text-align:center}
.pg{position:absolute;right:30px;top:30px;z-index:9;background:#7d0f14;border:2px solid #e6b54a;border-radius:20px;
padding:4px 14px;font-size:18px;font-weight:800;color:#fff3cf}
"""

HEAD = f"""<div class="pillar l"></div><div class="pillar r"></div>
<div class="lamp l">🪔</div><div class="lamp r">🪔</div>
<div class="brand">Tirumala Darshan Info</div>
<div class="tags">OFFICIAL UPDATES | DARSHAN INFO | TTD SERVICES | PILGRIM GUIDE</div>"""
FOOT = """<div class="src">Source: TTD / Chief Public Relations Officer · news.tirumala.org · 10 Dec 2026</div>
<div class="foot"><div>TTD Call Center (24x7)<b>155257</b></div>
<div class="c">Official Website<b>ttdevasthanams.ap.gov.in</b></div>
<div class="c">TTD Mobile App<b>TTDevasthanams</b></div>
<div class="c">Follow for Updates<b>@tirumaladarshaninfo</b></div></div>
<div class="frame"></div>"""

def page(inner, pg):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="pg">{pg}/5</div><div class="wrap">{HEAD}<div class="body">{inner}</div>{FOOT}</div></body></html>"""

slides = [
 # 1 HERO
 page(f"""<div class="kicker">VAIKUNTHA EKADASI 2026</div>
 <div class="ttl"><h1>VAIKUNTHA DWARA<br>DARSHANAM</h1><div class="sub">Dec 20 – 29, 2026 · 10 Days</div></div>
 <div class="grp"><div class="hero"><img src="{fp('eo5.jpg')}" style="height:650px"></div>
 <div class="cap">TTD EO Sri M. Ravichandra reviews the arrangements</div></div>
 <div class="note">TTD is <b>gearing up</b> for the ten-day Vaikuntha Dwara Darshanam. A review meeting on the Ekadasi, Dwadasi &amp; Dwara Darshanam arrangements was held at SPRH, Tirupati.</div>""", 1),
 # 2 REGISTRATIONS
 page(f"""<div class="kicker">RECORD REGISTRATIONS</div>
 <div class="stat"><div class="big">33 Lakh</div><div class="lab">Registrations received</div>
 <div class="cmp">▲ Up from <s>23 Lakh</s> last year</div></div>
 <div class="hero"><img src="{fp('eo0.jpg')}" style="height:560px"></div>
 <div class="note">Devotees from <b>all States &amp; UTs</b> of the country — except Ladakh — besides <b>9 overseas countries</b> applied for the registrations.</div>""", 2),
 # 3 DARSHAN PLAN + TOKENS
 page(f"""<div class="kicker">DARSHAN PLAN · 10 DAYS</div>
 <div class="dates">
   <div class="d"><b>8.34L</b><span>Total devotees<br>(Dec 20–29)</span></div>
   <div class="d"><b>1.59L</b><span>On the<br>first day</span></div>
   <div class="d"><b>80–90K</b><span>Target<br>per day</span></div>
 </div>
 <div class="tok">
   <div class="c a"><div class="dd">DEC 20 – 21</div><div class="tt">TOKEN HOLDERS ONLY</div><div class="ss">Darshan with tokens</div></div>
   <div class="c b"><div class="dd">DEC 22 – 29</div><div class="tt">TOKENLESS ALLOWED</div><div class="ss">Along with token holders</div></div>
 </div>
 <div class="grp"><div class="hero"><img src="{fp('eo3.jpg')}" style="height:520px"></div>
 <div class="cap">Per-day numbers planned based on availability of time</div></div>""", 3),
 # 4 ARRANGEMENTS
 page(f"""<div class="kicker">ELABORATE ARRANGEMENTS</div>
 <div class="hero"><img src="{fp('eo4.jpg')}" style="height:420px"></div>
 <div class="rows">
   <div class="row"><div class="ic">🍲</div><div class="tx">Annaprasadam with milk distribution<small>Commences from 6:00 AM onwards</small></div></div>
   <div class="row"><div class="ic">🚌</div><div class="tx">46 EV buses for free public transport<small>Plus deep cleaning of rooms &amp; parking</small></div></div>
   <div class="row"><div class="ic">🟡</div><div class="tx">10 Lakh buffet-stock laddus kept ready</div></div>
   <div class="row"><div class="ic">⛑️</div><div class="tx">Medical, Security, NCC &amp; Srivari Sevaks<small>Engaged across Tirumala</small></div></div>
   <div class="row"><div class="ic">📱</div><div class="tx">Venkatadri App &amp; flex boards to guide pilgrims</div></div>
 </div>""", 4),
 # 5 ADVISORY
 page(f"""<div class="kicker">PILGRIM ADVISORY</div>
 <div class="hero"><img src="{fp('eo1.jpg')}" style="height:540px"></div>
 <div class="rows">
   <div class="row"><div class="ic">⏰</div><div class="tx">Visit only during the allotted time slots<small>As printed on your ticket / token — avoid inconvenience</small></div></div>
   <div class="row"><div class="ic">🛕</div><div class="tx">Visit nearby local temples in Tirupati<small>While awaiting your slot</small></div></div>
 </div>
 <div class="note">🙏 <b>Have a blessed Vaikuntha Dwara Darshanam</b></div>""", 5),
]

# render each slide to PNG
tmp = tempfile.mkdtemp()
pngs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
    for i, s in enumerate(slides):
        pg.set_content(s); pg.wait_for_timeout(250)
        # shrink content block if it overflows the footer
        z = 1.0
        for _ in range(16):
            ok = pg.evaluate("()=>{const s=document.querySelector('.src'),f=document.querySelector('.foot');"
                             "return s.getBoundingClientRect().bottom <= f.getBoundingClientRect().top-6;}")
            if ok: break
            z -= 0.03
            pg.evaluate(f"()=>document.querySelectorAll('.wrap > *:not(.foot):not(.frame):not(.src)')"
                        f".forEach(e=>e.style.zoom={z})")
            pg.wait_for_timeout(40)
        f = os.path.join(tmp, f"s{i}.png"); pg.screenshot(path=f); pngs.append(f)
    b.close()

# build per-slide clips with gentle Ken Burns, then concat
DUR = 4.0; FPS = 30; N = int(DUR * FPS)
clips = []
for i, f in enumerate(pngs):
    c = os.path.join(tmp, f"c{i}.mp4")
    zexpr = "min(1+0.00025*on,1.03)" if i % 2 == 0 else "max(1.03-0.00025*on,1.0)"
    vf = (f"scale={W}:{H},zoompan=z='{zexpr}':d={N}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":s={W}x{H}:fps={FPS},format=yuv420p")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", f,
                    "-vf", vf, "-t", str(DUR), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", c], check=True)
    clips.append(c)

lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
silent = os.path.join(tmp, "silent.mp4")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                "-c", "copy", silent], check=True)

total = DUR * len(clips)
if MUSIC and os.path.exists(MUSIC):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", silent, "-i", MUSIC,
                    "-filter_complex", f"[1:a]afade=t=out:st={total-2}:d=2[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-t", str(total), "-shortest", "-movflags", "+faststart", OUT], check=True)
else:
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", silent, "-c", "copy",
                    "-movflags", "+faststart", OUT], check=True)
print("OK", OUT, f"{total:.0f}s", len(clips), "slides")
