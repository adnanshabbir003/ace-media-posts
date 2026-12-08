"""Ace Media renderer v3: Style A (Editor's timeline, dark) and Style B (Blue dot, light).

Usage: python3 render3.py <content_module> <out_dir> [names...]
A content module defines REELS and CAROUSELS dicts. Each item may set "theme": "A" or "B".
Defaults: reels -> A, carousels -> B.
"""
import html, json, os, subprocess, sys, shutil, importlib, base64, re
from playwright.sync_api import sync_playwright
from music import make_track

HERE = os.path.dirname(os.path.abspath(__file__))
def _uri(p): return "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, p), "rb").read()).decode()
LOGO_D, LOGO_L = _uri("logo-lg-d.png"), _uri("logo-lg-l.png")
BLUE, BLUE_L, RED = "#3F5AFF", "#8EA0FF", "#FF4D5E"
A_BG, B_BG, INK, GREY = "#0B0D12", "#F4F1EA", "#0B1020", "#5B6477"
def esc(s): return html.escape(s)
def q(d): return max(1.0, round(d * 2) / 2)
def tag_of(sc):
    if sc.get("tag"): return sc["tag"]
    w = re.sub(r"[^A-Za-z0-9' ]", "", " ".join(sc["lines"])).strip().upper()
    return (w[:11] or "CUT")

COMMON = """*{margin:0;padding:0;box-sizing:border-box}body{overflow:hidden;font-family:'Inter Display','Inter',sans-serif}
.mono{font-family:'DejaVu Sans Mono',monospace}"""

# ---------------------------------------------------------------- REELS
def reel_html(scenes, theme):
    durs = [q(s["dur"]) for s in scenes]
    total = sum(durs)
    parts = []
    for i, sc in enumerate(scenes):
        style = sc.get("style", "default")
        cls = f"scene {style}" + (" label" if sc.get("label") else "") + (" bad" if sc.get("bad") else "")
        ls = []
        for j, ln in enumerate(sc["lines"]):
            hl = j in sc.get("hl", [])
            dot = '<b class="dot"></b>' if (theme == "B" and hl and style == "default" and not sc.get("label") and not sc.get("bad") and len(ln) > 2) else ""
            txt = esc(ln)
            if dot:
                head, _, last = txt.rpartition(" ")
                txt = (head + " " if head else "") + f'<span style="white-space:nowrap">{last}{dot}</span>'
            ls.append(f'<div class="ln{" hl" if hl else ""}"><span>{txt}</span></div>')
        parts.append(f'<div class="{cls}" id="s{i}">{"".join(ls)}</div>')
    if theme == "A":
        x = 0; clips = []
        for i, (sc, d) in enumerate(zip(scenes, durs)):
            w = d / total * 900
            clips.append(f'<div class="clip" id="c{i}" style="left:{x:.1f}px;width:{w-6:.1f}px"><span>{esc(tag_of(sc))}</span></div>'); x += w
        bars = "".join(f'<i style="height:{10+((k*37)%23)*3}px"></i>' for k in range(112))
        chrome = f"""<img class="logo" src="{LOGO_D}"><div class="rec mono"><b></b>REC <span id="tc">00:00:00:00</span></div>
<div class="tl"><div class="trk mono">V1</div><div class="clips">{''.join(clips)}</div>
<div class="trk mono" style="margin-top:22px">A1</div><div class="wave">{bars}</div><div class="ph" id="ph"></div></div>"""
        css = f"""html,body{{width:1080px;height:1920px;background:{A_BG};color:#fff}}
.logo{{position:absolute;top:120px;left:90px;height:54px}}
.rec{{position:absolute;top:132px;right:90px;font-size:28px;color:{RED}}}.rec b{{display:inline-block;width:16px;height:16px;border-radius:50%;background:{RED};margin-right:12px}}
.scene{{position:absolute;left:90px;right:90px;top:330px;bottom:560px;display:flex;flex-direction:column;justify-content:center;opacity:0}}
.ln{{font-weight:800;font-size:116px;line-height:1.04;letter-spacing:-.03em}}
.ln.hl span{{color:{BLUE_L}}} .bad .ln.hl span{{color:{RED}}}
.label .ln{{font-size:46px;font-weight:600;letter-spacing:.06em}} .label .ln span{{border:3px solid {BLUE_L};color:{BLUE_L};padding:12px 30px;border-radius:60px;display:inline-block}}
.plain{{justify-content:flex-end;align-items:center;text-align:center}} .plain .ln{{font-family:'Inter';font-weight:500;font-size:54px;letter-spacing:0}} .plain .ln span{{background:rgba(0,0,0,.6);padding:6px 18px;border-radius:8px}}
.pop{{align-items:center;text-align:center}} .pop .ln{{font-family:'Poppins';font-size:132px;line-height:1}} .pop .ln.hl span{{background:#FFD60A;color:{A_BG};padding:0 16px;display:inline-block;transform:rotate(-2deg)}}
.cine{{align-items:center;text-align:center}} .cine .ln{{font-family:'Inter';font-weight:200;font-size:58px;letter-spacing:.12em;margin:16px 0;white-space:nowrap}}
.tl{{position:absolute;left:90px;right:90px;bottom:330px}}
.trk{{font-size:22px;color:#5B6477;margin-bottom:12px}}
.clips{{position:relative;height:66px}}
.clip{{position:absolute;top:0;height:66px;border-radius:8px;background:#1C2340;color:#8B95B0;font:600 20px 'Inter';letter-spacing:.08em;padding:22px 12px;overflow:hidden;white-space:nowrap}}
.wave{{white-space:nowrap;overflow:hidden;height:84px;line-height:84px}} .wave i{{display:inline-block;width:4px;margin-right:4px;background:{BLUE_L};opacity:.55;vertical-align:middle}}
.ph{{position:absolute;left:0;top:20px;bottom:-14px;width:4px;background:{RED};box-shadow:0 0 12px {RED}}}"""
    else:
        chrome = f"""<div class="hd mono"><span id="cnt">01 / {len(scenes):02d}</span><span>@acemmagency</span></div>
<div class="prog"><i id="pg"></i></div><img class="logo" src="{LOGO_L}">"""
        css = f"""html,body{{width:1080px;height:1920px;background:{B_BG};color:{INK}}}
.hd{{position:absolute;top:130px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:28px;color:{GREY};letter-spacing:.06em}}
.prog{{position:absolute;top:186px;left:90px;right:90px;height:4px;background:#E2DDD2}} .prog i{{display:block;height:100%;background:{BLUE};transform-origin:left;transform:scaleX(0)}}
.logo{{position:absolute;bottom:300px;left:90px;height:46px}}
.scene{{position:absolute;left:84px;right:90px;top:300px;bottom:460px;display:flex;flex-direction:column;justify-content:center;opacity:0}}
.ln{{font-weight:800;font-size:132px;line-height:.98;letter-spacing:-.045em}}
.dot{{display:inline-block;width:.24em;height:.24em;border-radius:50%;background:{BLUE};margin-left:.05em;vertical-align:baseline}}
.bad .ln.hl span{{color:{RED}}}
.label .ln{{font-family:'DejaVu Sans Mono';font-size:40px;font-weight:400;letter-spacing:.04em;color:{GREY}}}
.plain .ln{{font-family:'Inter';font-weight:500;font-size:56px;letter-spacing:0}}
.pop .ln{{font-family:'Poppins';font-size:132px;line-height:1}} .pop .ln.hl span{{background:{BLUE};color:#fff;padding:0 16px}}
.cine .ln{{font-family:'Inter';font-weight:200;font-size:58px;letter-spacing:.12em;margin:16px 0;white-space:nowrap}}"""
    js = f"""
const durs={json.dumps(durs)}, theme='{theme}'; const total=durs.reduce((a,b)=>a+b,0)*1000; let t0=0;
durs.forEach((d,i)=>{{
  const el=document.getElementById('s'+i), ms=d*1000;
  el.animate([{{opacity:0}},{{opacity:1,offset:0.001}},{{opacity:1,offset:0.9}},{{opacity:0,transform:theme=='B'?'translateY(-40px)':'scale(1.03)'}}],{{duration:ms,delay:t0,fill:'both'}});
  el.querySelectorAll('.ln').forEach((ln,j)=>{{
    ln.animate([{{opacity:0,transform:'translateY(60px)',filter:'blur(12px)'}},{{opacity:1,transform:'none',filter:'blur(0)'}}],{{duration:360,delay:t0+j*250,fill:'both',easing:'cubic-bezier(.2,.8,.2,1)'}});
    const dot=ln.querySelector('.dot'); if(dot) dot.animate([{{transform:'scale(0)'}},{{transform:'scale(1.5)'}},{{transform:'scale(1)'}}],{{duration:420,delay:t0+j*250+180,fill:'both'}});
  }});
  const c=document.getElementById('c'+i);
  if(c) c.animate([{{background:'#1C2340',color:'#8B95B0'}},{{background:'{BLUE}',color:'#fff',offset:0.001}},{{background:'{BLUE}',color:'#fff',offset:0.999}},{{background:'#1C2340',color:'#8B95B0'}}],{{duration:ms,delay:t0,fill:'none'}});
  t0+=ms;
}});
const ph=document.getElementById('ph'); if(ph) ph.animate([{{transform:'translateX(0)'}},{{transform:'translateX(900px)'}}],{{duration:total,fill:'both'}});
const pg=document.getElementById('pg'); if(pg) pg.animate([{{transform:'scaleX(0)'}},{{transform:'scaleX(1)'}}],{{duration:total,fill:'both'}});
window.TOTAL=total;
window.seek=(ms)=>{{ document.getAnimations().forEach(a=>{{a.pause();a.currentTime=ms;}});
  const tc=document.getElementById('tc'); if(tc){{const s=Math.floor(ms/1000),f=Math.floor((ms%1000)/1000*30);tc.textContent='00:00:'+String(s).padStart(2,'0')+':'+String(f).padStart(2,'0');}}
  const cn=document.getElementById('cnt'); if(cn){{let acc=0,k=0;for(;k<durs.length;k++){{acc+=durs[k]*1000;if(ms<acc)break;}} cn.textContent=String(Math.min(k+1,durs.length)).padStart(2,'0')+' / '+String(durs.length).padStart(2,'0');}}
}};"""
    return f"<html><head><style>{COMMON}{css}</style></head><body>{chrome}{''.join(parts)}<script>{js}</script></body></html>"

def render_reel(browser, name, spec, out_dir, fps=30):
    theme = spec.get("theme", "A")
    pg = browser.new_page(viewport={"width": 1080, "height": 1920})
    tmp = f"/tmp/frames_{name}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    pg.set_content(reel_html(spec["scenes"], theme)); pg.wait_for_timeout(300)
    total = pg.evaluate("window.TOTAL")
    for f in range(int(total / 1000 * fps)):
        pg.evaluate(f"window.seek({f*1000/fps})")
        pg.screenshot(path=f"{tmp}/{f:05d}.jpg", type="jpeg", quality=92)
    pg.close()
    durs = [q(s["dur"]) for s in spec["scenes"]]
    ev, t0 = [], 0.0
    for s, d in zip(spec["scenes"], durs):
        for j in range(len(s["lines"])): ev.append((t0 + j * 0.25, j in s.get("hl", [])))
        t0 += d
    wav = f"/tmp/{name}.wav"; make_track(durs, ev, wav, seed=spec.get("seed", sum(map(ord, name)) % 5))
    out = f"{out_dir}/{name}.mp4"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(fps),"-i",f"{tmp}/%05d.jpg","-i",wav,
        "-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","44100","-shortest","-c:v","libx264","-preset","veryfast","-crf","20",
        "-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart",out], check=True)
    shutil.rmtree(tmp); return out

# ---------------------------------------------------------------- CAROUSELS
def _glue(t, dot):
    head, _, last = t.rpartition(" ")
    return (head + " " if head else "") + f'<span style="white-space:nowrap">{last}{dot}</span>'

def slide_html(s, i, n, theme):
    kind = s.get("kind", "body")
    title = esc(s.get("title", "")).replace("\n", " " if theme == "B" else "<br>"); body = esc(s.get("body", "")).replace("\n", "<br>")
    if theme == "B":
        dot = '<b class="dot"></b>'
        if kind == "cover": inner = f'<div class="kick mono">{esc(s.get("kicker",""))}</div><h1>{_glue(title, dot)}</h1><div class="sw mono">Swipe →</div>'
        elif kind == "cta": inner = f'<h2>{_glue(title, dot)}</h2><p class="dark">{body}</p><div class="btn">Link in bio →</div>'
        elif s.get("check"): inner = f'<div class="box"></div><h2>{title}</h2>'
        else: inner = (f'<div class="num mono">{esc(s["num"])}</div>' if s.get("num") else "") + f"<h2>{title}</h2><p>{body}</p>"
        css = f"""html,body{{width:1080px;height:1350px;background:{B_BG};color:{INK}}}
.hd{{position:absolute;top:70px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:24px;color:{GREY};letter-spacing:.06em}}
.c{{position:absolute;left:84px;right:90px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}}
h1{{font-weight:800;font-size:112px;line-height:.98;letter-spacing:-.045em}} h2{{font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-.035em}}
p{{font-family:'Inter';font-size:42px;line-height:1.4;color:{GREY};margin-top:32px}} p.dark{{color:{INK}}}
.dot{{display:inline-block;width:.24em;height:.24em;border-radius:50%;background:{BLUE};margin-left:.05em}}
.kick{{font-size:26px;color:{BLUE};letter-spacing:.08em;text-transform:uppercase;margin-bottom:36px}}
.num{{font-size:40px;color:{BLUE};margin-bottom:28px}} .box{{width:96px;height:96px;border:7px solid {BLUE};border-radius:18px;margin-bottom:40px}}
.btn{{align-self:flex-start;margin-top:50px;background:{BLUE};color:#fff;padding:22px 40px;border-radius:50px;font-weight:700;font-size:34px}}
.sw{{position:absolute;bottom:60px;right:0;font-size:26px;color:{GREY}}}
.logo{{position:absolute;bottom:64px;left:90px;height:38px}}"""
        chrome = f'<div class="hd mono"><span>{i+1:02d} / {n:02d}</span><span>@acemmagency</span></div><img class="logo" src="{LOGO_L}">'
    else:
        if kind == "cover": inner = f'<h1>{title}</h1><div class="sw mono">Swipe →</div>'
        elif kind == "cta": inner = f'<h2>{title}</h2><p class="wh">{body}</p><div class="btn">Link in bio →</div>'
        elif s.get("check"): inner = f'<div class="box"></div><h2>{title}</h2>'
        else: inner = (f'<div class="num mono">{esc(s["num"])}</div>' if s.get("num") else "") + f"<h2>{title}</h2><p>{body}</p>"
        clips = "".join(f'<div class="clip{" on" if k == i else ""}" style="width:{900/n-6:.1f}px"></div>' for k in range(n))
        css = f"""html,body{{width:1080px;height:1350px;background:{A_BG};color:#fff}}
.logo{{position:absolute;top:66px;left:90px;height:40px}} .rec{{position:absolute;top:74px;right:90px;font-size:24px;color:{RED}}}
.c{{position:absolute;left:90px;right:90px;top:120px;bottom:240px;display:flex;flex-direction:column;justify-content:center}}
h1{{font-weight:800;font-size:104px;line-height:1.02;letter-spacing:-.03em}} h2{{font-weight:800;font-size:80px;line-height:1.05;letter-spacing:-.025em}}
p{{font-family:'Inter';font-size:42px;line-height:1.4;color:#AEB6C9;margin-top:30px}} p.wh{{color:#fff}}
.num{{font-size:40px;color:{BLUE_L};margin-bottom:26px}} .box{{width:96px;height:96px;border:7px solid {BLUE_L};border-radius:18px;margin-bottom:40px}}
.btn{{align-self:flex-start;margin-top:50px;background:{BLUE};padding:22px 40px;border-radius:50px;font-weight:700;font-size:34px}}
.sw{{position:absolute;bottom:-10px;right:0;font-size:26px;color:{BLUE_L}}}
.tl{{position:absolute;left:90px;right:90px;bottom:90px}} .trk{{font-size:20px;color:#5B6477;margin-bottom:10px}}
.clip{{display:inline-block;height:44px;border-radius:7px;background:#1C2340;margin-right:6px}} .clip.on{{background:{BLUE}}}
.ph{{position:absolute;top:24px;bottom:-12px;width:4px;background:{RED};left:{(i+0.5)*900/n:.0f}px}}"""
        chrome = (f'<img class="logo" src="{LOGO_D}"><div class="rec mono">● 00:00:{i*3:02d}:00</div>'
                  f'<div class="tl"><div class="trk mono">V1 · {i+1}/{n}</div><div style="white-space:nowrap">{clips}</div><div class="ph"></div></div>')
    return f"<html><head><style>{COMMON}{css}</style></head><body>{chrome}<div class='c'>{inner}</div></body></html>"

def render_carousel(browser, name, spec, out_dir):
    theme = spec.get("theme", "B"); n = len(spec["slides"]); outs = []
    pg = browser.new_page(viewport={"width": 1080, "height": 1350})
    for i, s in enumerate(spec["slides"]):
        pg.set_content(slide_html(s, i, n, theme)); pg.wait_for_timeout(80)
        p = f"{out_dir}/{name}-{i+1:02d}.png"; pg.screenshot(path=p); outs.append(p)
    pg.close(); return outs

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    mod = importlib.import_module(sys.argv[1]); out = sys.argv[2]; only = sys.argv[3:] or None
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for k, v in mod.REELS.items():
            if not only or k in only: print(render_reel(b, k, v, out), flush=True)
        for k, v in mod.CAROUSELS.items():
            if not only or k in only: print(render_carousel(b, k, v, out)[-1], flush=True)
        b.close()
