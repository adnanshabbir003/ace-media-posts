from engine import render
N = 8
FW, FH = 952, 330
S_ = FW / 1440

def shot(img, x0, y0, hl, top, before):
    x, y, w, h = [v * S_ for v in hl]
    x -= x0 * S_; y -= y0 * S_
    chip = ('<div class="chip" style="right:20px;bottom:18px;background:rgba(10,12,20,.82);color:#AEB6D6;border:1px solid rgba(255,255,255,.18)">BEFORE</div>' if before else
            '<div class="chip" style="right:20px;top:18px;background:#3F5AFF;color:#fff">AFTER</div>')
    border = 'rgba(255,255,255,.14)' if before else 'rgba(107,134,255,.55)'
    return f'''<div class="shot" style="left:64px;top:{top}px;width:{FW}px;height:{FH}px;border-color:{border}">
<img src="shots/{img}.jpg" style="width:{FW}px;left:{-x0*S_}px;top:{-y0*S_}px;{'filter:saturate(.8) brightness(.92)' if before else ''}">
<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px {'dashed rgba(255,255,255,.9)' if before else 'solid #22D3EE'};border-radius:10px;box-shadow:0 0 0 9999px rgba(4,6,13,.38)"></div>
{chip}</div>'''

def chrome(i):
    return f'''<img src="logo.png" class="a" style="left:64px;top:58px;height:30px">
<div class="meta" style="right:64px;top:64px;color:#8EA0FF">{i:02d} / {N:02d}</div>
<div class="meta" style="left:64px;bottom:50px;color:#6E7799;font-size:15px">Concept redesign · fictional brand</div>
<div class="meta" style="right:64px;bottom:50px;color:#C9D0F0;font-size:15px">Swipe →</div>'''

def fix(i, n, h2, p, b, a):
    return ('ed', chrome(i) + f'''<div class="meta" style="left:64px;top:150px;color:#5B78FF;font-size:17px">Fix {n:02d}</div>
<div class="a" style="left:64px;top:184px;font-size:70px;font-weight:700;letter-spacing:-.045em;line-height:1.02">{h2}</div>
{shot(b[0], b[1], b[2], b[3], 384, True)}
<svg class="a" style="left:520px;top:726px" width="40" height="48" fill="none"><path d="M20 2 v40 M8 30 l12 13 l12 -13" stroke="#5B78FF" stroke-width="3"/></svg>
{shot(a[0], a[1], a[2], a[3], 786, False)}
<div class="a" style="left:64px;top:1146px;width:952px;font-size:27px;line-height:1.42;color:#C9D0F0;font-weight:500">{p}</div>''')

S = []
# 1 cover
S.append(('ed', f'''<div class="glow" style="bottom:-520px"></div>
<img src="logo.png" class="a" style="left:64px;top:58px;height:30px">
<div class="meta" style="right:64px;top:64px;color:#8EA0FF">Concept teardown</div>
<div class="a" style="left:64px;top:170px;font-size:156px;font-weight:600;letter-spacing:-.06em;line-height:.9">From dated<br>to <em>booked.</em></div>
<div class="a" style="left:64px;top:480px;width:760px;font-size:29px;line-height:1.45;color:#C9D0F0;font-weight:500">6 fixes we made to a coach homepage. One per slide.</div>
<div class="shot" style="left:70px;top:690px;width:620px;height:388px;transform:rotate(-5deg);opacity:.92"><img src="shots/before_d.jpg" style="width:620px;left:0;top:0;filter:saturate(.75) brightness(.85)"></div>
<div class="chip" style="left:96px;top:676px;background:rgba(10,12,20,.85);color:#AEB6D6;border:1px solid rgba(255,255,255,.18);transform:rotate(-5deg)">BEFORE</div>
<div class="shot" style="left:400px;top:780px;width:640px;height:400px;border-color:rgba(107,134,255,.6);box-shadow:0 40px 120px rgba(63,90,255,.45)"><img src="shots/after_d0.jpg" style="width:640px;left:0;top:0"></div>
<div class="chip" style="left:424px;top:800px;background:#3F5AFF;color:#fff">AFTER</div>
<div class="meta" style="left:64px;bottom:50px;color:#6E7799;font-size:15px">Concept redesign · fictional brand</div>
<div class="meta" style="right:64px;bottom:50px;color:#C9D0F0;font-size:15px">Swipe →</div>'''))
S.append(fix(2, 1, 'Say who you help<br>in the <em>headline.</em>',
  '"Welcome to my website" wastes the most-read line on the page.',
  ('before_d', 0, 130, (56, 158, 1330, 96)), ('after_d0', 0, 190, (50, 225, 520, 270))))
S.append(fix(3, 2, 'One audience.<br>Not <span class="ul">five.</span>',
  'Life coach, business coach, NLP, Reiki… it reads as nobody in particular.',
  ('before_d', 0, 130, (250, 250, 940, 52)), ('after_d0', 0, 120, (48, 222, 430, 36))))
S.append(fix(4, 3, 'One button that<br><em>books the call.</em>',
  'Five colorful buttons split attention. One clear action gets clicked.',
  ('before_d', 0, 400, (180, 672, 1080, 88)), ('after_d0', 0, 250, (48, 600, 262, 82))))
S.append(fix(5, 4, 'A real image,<br>not a <span class="ul">placeholder.</span>',
  'A strong image says "premium" before anyone reads a word.',
  ('before_d', 0, 280, (38, 316, 448, 330)), ('after_d0', 0, 200, (700, 230, 460, 420))))
S.append(fix(6, 5, 'Facts beat<br><span class="ul">"Great coach!!"</span>',
  'Format, length and a free first call answer questions before they\'re asked.',
  ('before_d', 0, 400, (40, 776, 1360, 82)), ('after_d1', 0, 190, (6, 296, 1428, 206))))
S.append(fix(7, 6, 'End with an<br><em>invitation.</em>',
  'Not a visitor counter. A clear last chance to book.',
  ('before_d', 0, 455, (330, 868, 780, 46)), ('after_d3', 0, 300, (300, 466, 840, 248))))
# 8 CTA with phone
S.append(('ed', chrome(8) + '''<div class="glow"></div>
<div class="a" style="left:64px;top:220px;width:560px;font-size:96px;font-weight:600;letter-spacing:-.055em;line-height:.95">Want this<br>for <em>your</em><br>site?</div>
<div class="a" style="left:64px;top:560px;width:520px;font-size:32px;line-height:1.45;color:#fff;font-weight:600">Comment <span class="hl">AUDIT</span>.<br>We'll send your own<br>6-point teardown. Free.</div>
<div class="a" style="left:64px;top:820px;width:480px;font-size:22px;line-height:1.5;color:#8E97BA;font-weight:500">Websites for coaches &amp; consultants<br>acemmagency.com</div>
<div class="a" style="left:650px;top:170px;width:330px;height:700px;border-radius:52px;background:#0B0D14;border:10px solid #1A1E2C;box-shadow:0 40px 120px rgba(63,90,255,.5);overflow:hidden">
<img src="shots/after_m0.jpg" style="position:absolute;width:310px;left:0;top:0"></div>
<div class="a" style="left:760px;top:186px;width:110px;height:26px;border-radius:14px;background:#0B0D14"></div>'''))

render(S, 'thu-dated-to-booked', 'thu-dated-to-booked.pdf')
