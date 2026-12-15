#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Images 1080x1920 d'un Reel "Reponse a vos commentaires" (style FHC).
Usage: python3 tools/make_reel_frames.py reels/<dossier>/frames.json
Sortie: reels/<dossier>/frame-01.jpg ... (zones sures: haut 200 px, bas 380 px libres d'elements cles)
"""
import json, sys, tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scenes as SC

FONTS = Path(__file__).resolve().parent / "fonts"
CSS = """
@font-face{font-family:'Kalam';font-weight:700;src:url('file://%(f)s/kalam-latin-700-normal.woff2')}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;font-family:'Poppins',sans-serif;color:#fff;background:#0c1a38}
.bg{position:absolute;left:0;top:0;width:1080px;height:820px}
.bgfade{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#0c1a3800 0,#0c1a3800 30%%,#0c1a38 46%%,#10264d 100%%)}
.cm{position:absolute;left:60px;top:%(cmtop)spx;width:960px;background:#fff;color:#12244a;border-radius:34px;padding:26px 34px;box-shadow:0 10px 30px rgba(0,0,0,.35);z-index:5}
.cm small{display:block;font-weight:700;font-size:26px;color:#d9b24f;margin-bottom:6px}
.cm b{display:block;font-weight:600;font-size:%(cmsize)spx;line-height:1.3}
.cm:after{content:'';position:absolute;left:70px;bottom:-22px;border:22px solid transparent;border-top-color:#fff;border-bottom:0}
.title{position:absolute;left:70px;top:%(ttop)spx;width:700px;font-weight:800;font-size:%(tsize)spx;line-height:1.15;text-shadow:0 3px 10px rgba(0,0,0,.45);z-index:4}
.title mark{background:#f6df4b;color:#12244a;padding:0 18px;border-radius:10px;display:inline-block;transform:rotate(-2deg);text-shadow:none;margin:4px 0}
.step{position:absolute;left:70px;top:%(steptop)spx;font-family:'Kalam',cursive;font-weight:700;font-size:44px;color:#f6df4b;z-index:4}
.mascot{position:absolute;right:20px;top:%(mtop)spx;width:330px;height:363px;z-index:4}
.card{position:absolute;left:60px;top:%(ctop)spx;width:960px;height:%(ch)spx;border-radius:44px;background:#f8fcfb;border:6px solid #36a27a;overflow:hidden;z-index:3}
.card svg{width:100%%;height:100%%}
.pts{position:absolute;left:60px;top:%(ptop)spx;width:960px;display:flex;flex-direction:column;gap:18px;z-index:4}
.pt{background:#12244a;border:3px solid rgba(246,223,75,.6);border-radius:30px;padding:22px 30px;font-weight:600;font-size:40px;line-height:1.25}
.pt em{font-style:normal;color:#f6df4b;font-weight:800}
.hl{position:absolute;left:60px;width:960px;top:%(htop)spx;text-align:center;z-index:4}
.hl span{display:inline-block;background:#f6df4b;color:#12244a;font-family:'Kalam',cursive;font-weight:700;font-size:50px;padding:6px 36px;border-radius:18px;transform:rotate(-1.5deg)}
.cta{position:absolute;left:90px;width:900px;top:%(ctatop)spx;text-align:center;background:#f6df4b;color:#12244a;border-radius:44px;padding:34px;font-family:'Kalam',cursive;font-weight:700;font-size:62px;line-height:1.2;z-index:4;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.cta small{display:block;font-size:40px;margin-top:8px}
.disc{position:absolute;left:70px;width:940px;top:1420px;font-size:25px;line-height:1.35;color:#c9d6ee;text-align:center;z-index:4}
.hbg{display:block}.fbg{position:absolute;left:0;bottom:0;width:1080px;height:260px;z-index:2}
.logo{position:absolute;left:0;width:1080px;bottom:150px;text-align:center;font-weight:800;font-size:34px;letter-spacing:6px;color:#fff;z-index:4;text-shadow:0 2px 8px rgba(0,0,0,.6)}
.logo i{font-family:Georgia,serif;font-style:normal;font-size:64px;letter-spacing:2px;margin-right:16px}
.slogan{position:absolute;left:0;width:1080px;bottom:100px;text-align:center;font-weight:700;font-size:25px;letter-spacing:3px;color:#d9b24f;z-index:4}
"""

def build(fr, uid):
    d = dict(cmtop=fr.get("cmtop", 230), cmsize=fr.get("cmsize", 38), ttop=fr.get("ttop", 560), tsize=fr.get("tsize", 82),
             steptop=fr.get("steptop", 480), mtop=fr.get("mtop", 470), ctop=fr.get("ctop", 800), ch=fr.get("ch", 450),
             ptop=fr.get("ptop", 1280), htop=fr.get("htop", 1240), ctatop=fr.get("ctatop", 1050), f=FONTS)
    h = [f"<style>{CSS % d}</style>", f'<div class="bg">{SC.header_bg(uid+"h")}</div>'.replace('class="hbg"', 'class="hbg" style="width:1080px;height:820px"'), '<div class="bgfade"></div>']
    h.append(f'<div class="cm"><small>💬 Réponse à un commentaire</small><b>« {fr["comment"]} »</b></div>')
    if fr.get("step"): h.append(f'<div class="step">{fr["step"]}</div>')
    h.append(f'<div class="title">{fr["title"]}</div>')
    h.append(f'<svg class="mascot" viewBox="0 0 300 330">{SC.man(fr.get("pose","think"), uid+"m")}</svg>')
    if fr.get("scene"): h.append(f'<div class="card">{SC.scene(fr["scene"], uid+"s")}</div>')
    if fr.get("points"):
        h.append('<div class="pts">' + "".join(f'<div class="pt">{p}</div>' for p in fr["points"]) + '</div>')
    if fr.get("hl"): h.append(f'<div class="hl"><span>{fr["hl"]}</span></div>')
    if fr.get("cta"): h.append(f'<div class="cta">{fr["cta"]}</div>')
    if fr.get("disc"): h.append(f'<div class="disc">{fr["disc"]}</div>')
    h.append(SC.footer_bg(uid+"f").replace('class="fbg"', 'class="fbg"'))
    h.append('<div class="logo"><i>FHC</i>FINANCE · <span style="color:#d9b24f">HALAL</span> · CANADA</div><div class="slogan">ÉPARGNER · INVESTIR · BÂTIR · UN AVENIR HALAL</div>')
    return "<!doctype html><meta charset=utf-8><body>" + "".join(h)

def main(path):
    from playwright.sync_api import sync_playwright
    p = Path(path); spec = json.loads(p.read_text(encoding="utf-8"))
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for i, fr in enumerate(spec["frames"], 1):
            hp = Path(td) / f"f{i}.html"; hp.write_text(build(fr, f"u{i}"), encoding="utf-8")
            pg.goto(f"file://{hp}"); pg.wait_for_timeout(250)
            png = Path(td) / f"f{i}.png"; pg.screenshot(path=str(png))
            out = p.parent / f"frame-{i:02d}.jpg"
            Image.open(png).convert("RGB").save(out, "JPEG", quality=90, subsampling=0); print(out)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1])
