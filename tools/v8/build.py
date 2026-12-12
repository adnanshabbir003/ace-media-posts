import asyncio, json, sys
from playwright.async_api import async_playwright
GRAD_L = 'style="background:linear-gradient(90deg,#3F5AFF,#0EA5E9);-webkit-background-clip:text;background-clip:text;color:transparent"'

def poster(img, l1, l2, cta, imgtop=-40, bright=''):
    return (f'''<div style="position:absolute;inset:0;background:#04060D;color:#fff"><img src="{img}" style="position:absolute;left:0;top:{imgtop}px;width:1080px;{bright}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,6,13,.55) 0%,rgba(4,6,13,0) 30%,rgba(4,6,13,0) 75%,rgba(4,6,13,.85) 100%)"></div>
<img src="logo.png" style="position:absolute;right:64px;top:64px;height:34px">
<div style="position:absolute;left:60px;right:60px;top:168px;text-align:center;font-size:72px;font-weight:500;letter-spacing:-.045em;color:#D5DBFF;line-height:1">{l1}</div>
<div style="position:absolute;left:40px;right:40px;top:250px;text-align:center;font-size:132px;font-weight:700;letter-spacing:-.055em;line-height:1">{l2}</div>
<div style="position:absolute;left:60px;right:60px;bottom:86px;text-align:center;font-size:38px;font-weight:600;letter-spacing:-.02em">{cta}</div></div>''', '')

def ed(h1, p, left_meta, right_meta, size=176, top=200, ptop=900, page=None):
    return (f'''<div class="glow"></div>
<img src="logo.png" style="position:absolute;left:72px;top:64px;height:38px">
<div class="meta" style="right:72px;top:72px;color:#8EA0FF">{page or '2026'}</div>
<h1 style="font-size:{size}px;top:{top}px">{h1}</h1>
<p style="top:{ptop}px">{p}</p>
<div class="meta" style="left:72px;bottom:64px;color:#C9D0F0">{left_meta}</div>
<div class="meta" style="right:72px;bottom:64px;color:#C9D0F0">{right_meta}</div>''', 'ed')

def ed_num(n, h, p, page, last=False):
    return (f'''<div class="glow" style="opacity:.55"></div>
<img src="logo.png" style="position:absolute;left:72px;top:64px;height:38px">
<div class="meta" style="right:72px;top:72px;color:#8EA0FF">{page}</div>
<div style="position:absolute;left:66px;top:190px;font-size:300px;font-weight:700;letter-spacing:-.07em;line-height:1"><em>{n}</em></div>
<h1 style="font-size:132px;top:560px;width:940px">{h}</h1>
<p style="top:{560 + 132 * (h.count('<br>') + 1) * .92 + 70:.0f}px;width:760px;font-size:36px">{p}</p>
<div class="meta" style="left:72px;bottom:64px;color:#C9D0F0">Ace Media · @acemmagency</div>
<div class="meta" style="right:72px;bottom:64px;color:#C9D0F0">{'Swipe →' if not last else 'Save this'}</div>''', 'ed')

def bp(callouts, title, label, right='SAVE THIS →'):
    # phone wireframe of an IG profile
    svg = '''<svg width="1080" height="1350" style="position:absolute;inset:0" fill="none" stroke="#0B1026">
 <circle cx="540" cy="560" r="400" stroke-opacity=".12" stroke-width="2"/>
 <line x1="540" y1="120" x2="540" y2="1000" stroke-opacity=".12" stroke-width="2"/><line x1="100" y1="560" x2="980" y2="560" stroke-opacity=".12" stroke-width="2"/>
 <rect x="330" y="160" width="420" height="820" rx="46" stroke-width="4" fill="#fff"/>
 <rect x="370" y="205" width="170" height="18" rx="6" fill="#0B1026" stroke="none"/>
 <circle cx="410" cy="300" r="42" stroke-width="3"/><circle cx="410" cy="300" r="30" fill="#0B1026" fill-opacity=".15" stroke="none"/>
 <rect x="470" y="280" width="230" height="22" rx="6" fill="#0B1026" stroke="none"/>
 <rect x="470" y="312" width="120" height="14" rx="7" fill="#0B1026" fill-opacity=".35" stroke="none"/>
 <rect x="370" y="370" width="320" height="16" rx="8" fill="#0B1026" fill-opacity=".8" stroke="none"/>
 <rect x="370" y="398" width="260" height="16" rx="8" fill="#0B1026" fill-opacity=".45" stroke="none"/>
 <rect x="370" y="430" width="200" height="16" rx="8" fill="#3F5AFF" stroke="none"/>
 <rect x="370" y="470" width="160" height="44" rx="12" fill="#3F5AFF" stroke="none"/><rect x="542" y="470" width="168" height="44" rx="12" stroke-width="3"/>
 <circle cx="395" cy="566" r="24" stroke-width="3"/><circle cx="465" cy="566" r="24" stroke-width="3"/><circle cx="535" cy="566" r="24" stroke-width="3"/>
 ''' + ''.join(f'<rect x="{370 + c * 112}" y="{620 + r * 118}" width="106" height="112" rx="4" fill="#0B1026" fill-opacity="{[.85, .12, .5][(c + r) % 3]}" stroke="none"/>' for r in range(3) for c in range(3)) + '''
 <g stroke="#3F5AFF" stroke-width="2.5">'''
    lab = ''
    for (x1, y1, side, y2, head, sub) in callouts:
        x2 = 830 if side == 'r' else 250
        svg += f'<polyline points="{x1},{y1} {x1 + (40 if side == "r" else -40)},{y2} {x2},{y2}" fill="none"/><circle cx="{x1}" cy="{y1}" r="6" fill="#3F5AFF"/>'
        if side == 'r':
            lab += f'<div class="meta" style="left:840px;top:{y2 - 16}px;width:220px;font-size:19px;line-height:1.3"><b style="color:#3F5AFF">{head}</b><br>{sub}</div>'
        else:
            lab += f'<div class="meta" style="left:20px;top:{y2 - 16}px;width:220px;font-size:19px;line-height:1.3;text-align:right"><b style="color:#3F5AFF">{head}</b><br>{sub}</div>'
    svg += '</g></svg>'
    return (f'''<div class="grid"></div>
<div class="meta" style="left:64px;top:60px;letter-spacing:.18em;font-size:20px">{label}</div>
<div class="meta" style="right:64px;top:60px;letter-spacing:.18em;font-size:20px">02</div>{svg}{lab}
<div style="position:absolute;left:64px;right:64px;top:1060px;font-size:68px;font-weight:800;letter-spacing:-.04em;line-height:1.02">{title}</div>
<div class="meta" style="left:64px;bottom:50px;font-size:18px;letter-spacing:.18em">ACE MEDIA</div>
<div class="meta" style="right:64px;bottom:50px;font-size:18px;letter-spacing:.18em">{right}</div>''', 'bp')

POSTS = {
 'w2-s1-empty-room': [poster('room.jpg', 'Posting to an', '<em>empty</em> room?', 'Comment <span class="hl">AUDIT</span> and we\'ll show you why.', imgtop=-60)],
 'w2-s2-premium': [
   ed('Premium<br>is a<br><em>feeling.</em>', '4 small choices that make a coaching brand look expensive, without a big budget.', 'Brand notes for coaches &amp; consultants', 'Swipe →', size=176, ptop=860, page='01 / 06'),
   ed_num('01', 'Space.', 'Cut half the words. Empty space reads as confidence.', '02 / 06'),
   ed_num('02', 'One<br>typeface.', 'One family, two sizes. Consistency is what people read as quality.', '03 / 06'),
   ed_num('03', 'Real<br>photos.', 'You, your room, your work. Stock photos read as cheap in one second.', '04 / 06'),
   ed_num('04', 'One accent<br>color.', 'A dark base and one accent beats a rainbow every time.', '05 / 06'),
   ed('Want this<br>for <em>yours?</em>', 'Comment <span class="hl">AUDIT</span> and we\'ll review your feed and website for free.', 'acemmagency.com', 'info@acemmagency.com', size=150, ptop=760, page='06 / 06')],
 'w2-s3-bio-anatomy': [bp([(470, 291, 'r', 250, 'NAME FIELD', 'your keyword, e.g. "Leadership coach"'), (690, 378, 'r', 350, 'LINE 1', 'who you help + the result'), (370, 406, 'l', 400, 'LINE 2', 'proof or your method'), (570, 438, 'r', 450, 'ONE LINK', 'straight to your booking page'), (370, 492, 'l', 492, 'ONE BUTTON', '"Book a call"'), (371, 566, 'l', 590, 'HIGHLIGHTS', 'Start here · Programs · Results')],
   f'The anatomy of a bio that <span {GRAD_L}>books calls.</span>', 'B — ANATOMY')],
 'w2-s4-no-signal': [poster('light_b.jpg', 'Great work.', 'Zero <em>signal.</em>', 'Comment <span class="hl">AUDIT</span> and we\'ll turn the light on.', imgtop=70)],
 'w2-s5-consistency': [
   ed('Consistency<br>beats<br><em>viral.</em>', 'One viral post won\'t fill your calendar. A system you can repeat will.', 'Content notes for coaches &amp; creators', 'Swipe →', size=150, ptop=820, page='01 / 05'),
   ed_num('01', 'One<br>format.', 'A weekly series people expect. Same look, new lesson every time.', '02 / 05'),
   ed_num('02', 'Fixed<br>days.', 'Pick your posting days and keep them for 90 days. No guessing.', '03 / 05'),
   ed_num('03', 'One<br>message.', 'Every post says who you help and the result you get them.', '04 / 05'),
   ed('We run the<br><em>system.</em>', 'Social media management for coaches, consultants and creators. Comment <span class="hl">AUDIT</span> for a free review.', 'acemmagency.com', 'info@acemmagency.com', size=150, ptop=760, page='05 / 05')],
}

async def main(only):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.goto('file:///home/claude/w2/static/post.html'); await pg.evaluate('document.fonts.ready')
        for name, slides in POSTS.items():
            if only and name not in only: continue
            for i, (h, c) in enumerate(slides):
                await pg.evaluate(f'setup({json.dumps(h)},{json.dumps(c)})'); await pg.wait_for_timeout(350)
                await pg.screenshot(path=f'out/{name}-{i + 1:02d}.png')
        await b.close()
asyncio.run(main(sys.argv[1:]))
