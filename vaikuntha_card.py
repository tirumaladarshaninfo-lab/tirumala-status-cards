"""Build a single Vaikuntha Dwara Darshanam feed card (1080x1350) with the TTD review photo.
Usage: python3 vaikuntha_card.py <img_dir> <out.png>
Source: news.tirumala.org (TTD CPRO), 10 Dec 2026."""
import os, sys, base64
from playwright.sync_api import sync_playwright

IMG = os.path.abspath(sys.argv[1]); OUT = sys.argv[2]
W, H = 1080, 1350
def fp(n):
    with open(os.path.join(IMG, n), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box;font-family:'DejaVu Sans',Inter,sans-serif}}
body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;color:#fff3cf;
background:radial-gradient(ellipse at 50% 16%,#3a5a7a 0%,#1d2f4a 32%,#120d1c 64%),#120d1c}}
.frame{{position:absolute;inset:0;border:14px solid transparent;z-index:9;pointer-events:none;
border-image:linear-gradient(180deg,#f7d77a,#b8862b,#f7d77a,#8a5a14) 1}}
.pillar{{position:absolute;top:0;bottom:118px;width:30px;z-index:8;opacity:.95;
background:repeating-linear-gradient(180deg,#c99a3c 0 15px,#f5d27a 15px 22px,#8a5a14 22px 26px)}}
.pillar.l{{left:14px}}.pillar.r{{right:14px}}
.lamp{{position:absolute;bottom:124px;font-size:26px;z-index:8}}.lamp.l{{left:16px}}.lamp.r{{right:16px}}
.wrap{{position:absolute;left:66px;right:66px;top:30px;bottom:0;display:flex;flex-direction:column;align-items:center}}
.brand{{font-family:'DejaVu Serif',Georgia,serif;font-size:46px;font-weight:700;color:#f5c94c;white-space:nowrap;
text-shadow:0 3px 0 #7a4b0e,0 0 18px rgba(245,201,76,.45)}}
.tags{{color:#f3e2b5;font-size:13px;letter-spacing:2px;margin-top:1px}}
.ttl{{margin-top:16px;width:100%;background:linear-gradient(180deg,#9b1b1b,#5e0b0e);border:4px solid #e6b54a;
border-radius:34px;padding:16px 16px 20px;text-align:center;box-shadow:0 5px 0 #3d0608}}
.ttl h1{{font-family:'DejaVu Serif',Georgia,serif;font-size:56px;line-height:1.02;color:#fff3cf;letter-spacing:1px}}
.ttl .sub{{margin-top:10px;font-size:25px;color:#fff3cf;font-weight:700}}
.ttl .sub .hl{{font-size:26px}}
.hero{{margin-top:20px;width:100%;border:5px solid #e6b54a;border-radius:18px;overflow:hidden;
box-shadow:0 0 0 3px #7a4b0e;background:#000}}
.hero img{{width:100%;display:block;object-fit:cover;object-position:50% 24%;height:440px}}
.stats{{margin-top:20px;display:flex;gap:14px;width:100%}}
.stats .s{{flex:1;background:#fff8e6;color:#2a1608;border:4px solid #e6b54a;border-radius:16px;padding:18px 6px;text-align:center}}
.stats .s b{{display:block;font-size:50px;color:#8a0f14;line-height:1}}
.stats .s span{{font-size:17px;font-weight:700;display:block;margin-top:6px}}
.stats .s em{{font-size:14px;font-style:normal;color:#14502b;font-weight:800}}
.tok{{margin-top:18px;width:100%;display:flex;gap:14px}}
.tok .c{{flex:1;border:4px solid #e6b54a;border-radius:16px;padding:16px 10px;text-align:center}}
.tok .c.a{{background:linear-gradient(180deg,#a3171c,#6a0b10)}}
.tok .c.b{{background:linear-gradient(180deg,#1f6a3a,#0f4424)}}
.tok .c .dd{{font-size:27px;font-weight:900;color:#f5d77a}}
.tok .c .tt{{font-size:21px;font-weight:800;margin-top:3px}}
.ib{{margin-top:34px;width:100%;background:#fff8e6;border:4px solid #e6b54a;border-radius:18px;
padding:34px 22px 22px;position:relative}}
.ib .hd{{position:absolute;top:-20px;left:50%;transform:translateX(-50%);background:linear-gradient(180deg,#9b1b1b,#5e0b0e);
color:#fff3cf;border:3px solid #e6b54a;border-radius:28px;padding:6px 30px;font-family:'DejaVu Serif',serif;
font-size:23px;font-weight:700;white-space:nowrap}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:22px 30px}}
.ii{{display:flex;gap:14px;align-items:center;font-size:24px;color:#2a1608;line-height:1.22;font-weight:800}}
.ii small{{display:block;font-size:17px;font-weight:700;color:#6a4a1a;margin-top:2px}}
.ic{{flex:0 0 62px;height:62px;border-radius:50%;background:#7d0f14;color:#fff3cf;display:flex;
align-items:center;justify-content:center;font-size:30px}}
.hl{{background:#ffdf7a;color:#7d0f14;padding:1px 9px;border-radius:7px;font-weight:900;box-shadow:0 1px 0 #c99a3c}}
.hlg{{background:#1f6a3a;color:#fff;padding:1px 9px;border-radius:7px;font-weight:900}}
.src{{margin-top:22px;font-size:14px;color:#d9c79d;text-align:center}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:98px;background:linear-gradient(180deg,#6a0b10,#3d0608);
border-top:4px solid #e6b54a;display:flex;align-items:center;justify-content:space-around;color:#f3e2b5;
font-size:13px;padding:0 26px;gap:14px;text-align:center;z-index:7}}
.foot b{{display:block;font-size:26px;color:#f5c94c}}.foot .c b{{font-size:15px;color:#fff;margin-top:2px}}
</style></head><body>
<div class="pillar l"></div><div class="pillar r"></div><div class="lamp l">🪔</div><div class="lamp r">🪔</div>
<div class="wrap">
<div class="brand">Tirumala Darshan Info</div>
<div class="tags">OFFICIAL UPDATES | DARSHAN INFO | TTD SERVICES | PILGRIM GUIDE</div>
<div class="ttl"><h1>VAIKUNTHA DWARA DARSHANAM</h1><div class="sub"><span class="hl">Dec 20 – 29, 2026</span> · 10 Days · Vaikuntha Ekadasi</div></div>
<div class="hero"><img src="{fp('eo5.jpg')}"></div>
<div class="stats">
  <div class="s"><b>33 L</b><span>Registrations</span><em>▲ from 23 L last year</em></div>
  <div class="s"><b>8.34 L</b><span>Devotees / 10 days</span><em>1.59 L on day one</em></div>
  <div class="s"><b>80–90 K</b><span>Darshan per day</span><em>as time permits</em></div>
</div>
<div class="tok">
  <div class="c a"><div class="dd">DEC 20 – 21</div><div class="tt">Token holders only</div></div>
  <div class="c b"><div class="dd">DEC 22 – 29</div><div class="tt">Tokenless also allowed</div></div>
</div>
<div class="ib"><div class="hd">ELABORATE ARRANGEMENTS</div><div class="grid">
  <div class="ii"><div class="ic">🍲</div><div>Annaprasadam + milk<small>From <span class="hl">6:00 AM</span> onwards</small></div></div>
  <div class="ii"><div class="ic">🚌</div><div><span class="hl">46 EV buses</span> – free<small>Plus deep cleaning</small></div></div>
  <div class="ii"><div class="ic">🟡</div><div><span class="hl">10 Lakh laddus</span> kept ready</div></div>
  <div class="ii"><div class="ic">⛑️</div><div>Medical · Security · NCC · Srivari Sevaks</div></div>
  <div class="ii"><div class="ic">📱</div><div>Venkatadri App &amp; flex boards<small>To guide pilgrims</small></div></div>
  <div class="ii"><div class="ic">⏰</div><div>Visit only in <span class="hl">allotted slots</span><small>Printed on ticket / token</small></div></div>
</div></div>
<div class="src">Source: TTD / Chief Public Relations Officer · news.tirumala.org · 10 Dec 2026</div>
</div>
<div class="foot"><div>TTD Call Center (24x7)<b>155257</b></div>
<div class="c">Official Website<b>ttdevasthanams.ap.gov.in</b></div>
<div class="c">TTD Mobile App<b>TTDevasthanams</b></div>
<div class="c">Follow for Updates<b>@tirumaladarshaninfo</b></div></div>
<div class="frame"></div>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.set_content(page); pg.wait_for_timeout(250)
    z = 1.0
    for _ in range(18):
        ok = pg.evaluate("()=>{const s=document.querySelector('.src'),f=document.querySelector('.foot');"
                         "return s.getBoundingClientRect().bottom <= f.getBoundingClientRect().top-6;}")
        if ok: break
        z -= 0.03
        pg.evaluate(f"()=>document.querySelectorAll('.wrap > *:not(.src)').forEach(e=>e.style.zoom={z})")
        pg.wait_for_timeout(40)
    pg.screenshot(path=OUT); b.close()
print("OK", OUT)
