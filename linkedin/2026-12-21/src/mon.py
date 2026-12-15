from engine import render
N = 9
INK = '#0B1026'; B = '#3F5AFF'

def chrome(i, cta='SAVE THIS →'):
    return f'''<div class="grid"></div>
<img src="logo_dark.png" class="a" style="left:64px;top:56px;height:30px">
<div class="meta" style="right:64px;top:62px">{i:02d} / {N:02d}</div>
<div class="meta" style="left:64px;bottom:50px;color:#6A7090">Booking page — anatomy</div>
<div class="meta" style="right:64px;bottom:50px">{cta}</div>'''

def guides(cx=540, cy=500, r=330):
    return f'''<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{INK}" stroke-opacity=".12" stroke-width="2" fill="none"/>
<line x1="{cx}" y1="{cy-r-50}" x2="{cx}" y2="{cy+r+50}" stroke="{INK}" stroke-opacity=".12" stroke-width="2"/>
<line x1="{cx-r-50}" y1="{cy}" x2="{cx+r+50}" y2="{cy}" stroke="{INK}" stroke-opacity=".12" stroke-width="2"/>'''

def dot(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{B}" stroke-width="2.5"/><circle cx="{x1}" cy="{y1}" r="7" fill="{B}"/>'

def bar(x, y, w, h=14, o=.35, r=7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{INK}" fill-opacity="{o}"/>'

def text(i, part, h2, p, h2top=905, ptop=None):
    ptop = ptop or h2top + 160
    return f'''<div class="part" style="top:{h2top-44}px">{part}</div>
<h2 style="top:{h2top}px">{h2}</h2><p style="top:{ptop}px">{p}</p>'''

S = []
# 1 COVER — browser wireframe of the whole booking page
cal = ''.join(bar(600 + (k % 5) * 56, 470 + (k // 5) * 44, 40, 28, .12, 6) for k in range(15))
S.append(('bp', chrome(1) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 360)}
<rect x="150" y="150" width="780" height="640" rx="22" fill="#fff" stroke="{INK}" stroke-width="4"/>
<line x1="150" y1="200" x2="930" y2="200" stroke="{INK}" stroke-width="3"/>
<circle cx="182" cy="175" r="7" fill="{INK}" fill-opacity=".25"/><circle cx="206" cy="175" r="7" fill="{INK}" fill-opacity=".25"/><circle cx="230" cy="175" r="7" fill="{INK}" fill-opacity=".25"/>
<rect x="200" y="240" width="460" height="36" rx="8" fill="{INK}"/><rect x="200" y="288" width="330" height="36" rx="8" fill="{INK}"/>
{bar(200,350,300)}{bar(200,374,240)}
<rect x="200" y="420" width="18" height="18" rx="4" stroke="{B}" stroke-width="3"/>{bar(230,422,170)}
<rect x="200" y="456" width="18" height="18" rx="4" stroke="{B}" stroke-width="3"/>{bar(230,458,140)}
<rect x="200" y="492" width="18" height="18" rx="4" stroke="{INK}" stroke-opacity=".35" stroke-width="3"/>{bar(230,494,190,14,.2)}
<rect x="580" y="410" width="310" height="210" rx="14" stroke="{INK}" stroke-width="3" fill="#fff"/>
{cal}<rect x="824" y="558" width="40" height="28" rx="6" fill="{B}"/>
<rect x="200" y="560" width="300" height="40" rx="8" stroke="{INK}" stroke-opacity=".4" stroke-width="2.5"/>
<rect x="200" y="612" width="300" height="40" rx="8" stroke="{INK}" stroke-opacity=".4" stroke-width="2.5"/>
<rect x="200" y="676" width="220" height="56" rx="28" fill="{B}"/>
<rect x="580" y="650" width="310" height="82" rx="14" fill="{INK}" fill-opacity=".06"/>
<circle cx="616" cy="691" r="20" fill="{INK}" fill-opacity=".25"/>{bar(650,676,200,12,.3)}{bar(650,698,150,12,.2)}
{dot(660,258,980,258)}{dot(890,515,980,515)}{dot(200,431,100,431)}{dot(200,606,100,606)}{dot(890,691,980,691)}
</svg>
<div class="lab" style="left:0;width:92px;top:380px;text-align:right;font-size:16px"><b>WHO</b><br>it's for</div>
<div class="lab" style="left:0;width:92px;top:555px;text-align:right;font-size:16px"><b>3</b><br>fields</div>
<div class="lab" style="left:990px;width:84px;top:205px;font-size:16px"><b>NAME</b><br>the call</div>
<div class="lab" style="left:990px;width:84px;top:462px;font-size:16px"><b>BOOK</b><br>on page</div>
<div class="lab" style="left:990px;width:84px;top:638px;font-size:16px"><b>PROOF</b><br>nearby</div>
<div class="part" style="top:860px">7 PARTS · SWIPE TO CHECK YOURS</div>
<h2 style="top:900px;font-size:76px">The anatomy of a<br>booking page that<br><em>fills your calendar.</em></h2>'''))

# 2 NAME THE CALL
S.append(('bp', chrome(2) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}
<rect x="190" y="250" width="700" height="150" rx="75" fill="#fff" stroke="{INK}" stroke-opacity=".35" stroke-width="3" stroke-dasharray="12 10"/>
<text x="540" y="343" text-anchor="middle" font-size="46" font-weight="700" fill="{INK}" fill-opacity=".45">Book a call</text>
<line x1="300" y1="328" x2="780" y2="328" stroke="{INK}" stroke-opacity=".55" stroke-width="5"/>
<path d="M540 425 v70" stroke="{B}" stroke-width="3"/><path d="M528 485 l12 14 l12 -14" stroke="{B}" stroke-width="3"/>
<rect x="130" y="530" width="820" height="170" rx="85" fill="{B}"/>
<text x="540" y="608" text-anchor="middle" font-size="40" font-weight="800" fill="#fff">Get your 90-day plan</text>
<text x="540" y="656" text-anchor="middle" font-size="26" font-weight="600" fill="#fff" fill-opacity=".8">Free · 30 minutes · on Zoom</text>
</svg>
<div class="lab" style="left:64px;top:262px;font-size:16px;letter-spacing:.14em"><b>BEFORE</b></div>
<div class="lab" style="left:64px;top:540px;font-size:16px;letter-spacing:.14em"><b>AFTER</b></div>''' +
 text(2, 'PART 01 · THE HEADLINE', 'Name the call,<br>not the <span class="ul">button.</span>',
      'Say what they walk away with, how long it takes and that it\'s free. Nobody books a mystery.')))

# 3 WHO IT'S FOR
def row(y, ok, w):
    c = B if ok else INK
    mark = (f'<path d="M{176} {y+14} l9 9 l17 -19" stroke="#fff" stroke-width="4"/>' if ok else
            f'<path d="M{178} {y+6} l20 20 M{198} {y+6} l-20 20" stroke="{INK}" stroke-opacity=".5" stroke-width="4"/>')
    box = f'<rect x="170" y="{y}" width="34" height="34" rx="8" fill="{c if ok else "none"}" stroke="{c}" stroke-opacity="{1 if ok else .4}" stroke-width="3"/>'
    return box + mark + bar(226, y + 10, w, 14, .45 if ok else .18)
rows = ''.join(row(330 + k * 62, True, w) for k, w in enumerate([300, 240, 280]))
rows2 = ''.join(row(330 + k * 62, False, w) for k, w in enumerate([260, 300, 200]))
S.append(('bp', chrome(3) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}
<rect x="130" y="220" width="400" height="460" rx="22" fill="#fff" stroke="{INK}" stroke-width="4"/>
<g transform="translate(420 0)"><rect x="130" y="220" width="400" height="460" rx="22" fill="#fff" stroke="{INK}" stroke-opacity=".35" stroke-width="3" stroke-dasharray="12 10"/></g>
<text x="170" y="290" font-size="24" font-weight="800" letter-spacing="3" fill="{B}">FOR YOU IF</text>
<text x="590" y="290" font-size="24" font-weight="800" letter-spacing="3" fill="{INK}" fill-opacity=".45">NOT FOR YOU IF</text>
{rows}<g transform="translate(420 0)">{rows2}</g>
</svg>''' + text(3, 'PART 02 · WHO IT\'S FOR', 'Say who it\'s for.<br>And who it\'s <em>not.</em>',
      'A clear "not for you" list filters out bad-fit calls and makes the right people feel seen.')))

# 4 WHAT THEY LEAVE WITH
cards = ''
for k, (t, w) in enumerate([('01', 330), ('02', 270), ('03', 300)]):
    y = 240 + k * 140
    cards += f'''<rect x="200" y="{y}" width="680" height="112" rx="20" fill="#fff" stroke="{INK}" stroke-width="{4 if k==0 else 3}" stroke-opacity="{1 if k==0 else .5}"/>
<text x="240" y="{y+72}" font-size="44" font-weight="800" fill="{B}">{t}</text>{bar(340, y+34, w, 16, .5)}{bar(340, y+62, w-110, 12, .2)}'''
S.append(('bp', chrome(4) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}{cards}{dot(880,296,960,296)}
</svg><div class="lab" style="left:900px;width:150px;top:310px;font-size:16px"><b>OUTCOMES</b><br>not features</div>''' +
 text(4, 'PART 03 · THE PROMISE', 'List 3 things they<br><em>leave the call with.</em>',
      'A clear next step, one quick win, an honest yes or no on working together. Make the call worth it on its own.')))

# 5 THE FORM
ghost = ''.join(f'<rect x="{640}" y="{226+k*40}" width="300" height="28" rx="7" stroke="{INK}" stroke-opacity=".18" stroke-width="2"/>' for k in range(12))
S.append(('bp', chrome(5) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}
{ghost}<line x1="620" y1="220" x2="960" y2="700" stroke="{INK}" stroke-opacity=".4" stroke-width="4"/>
<rect x="120" y="230" width="440" height="470" rx="22" fill="#fff" stroke="{INK}" stroke-width="4"/>
<text x="160" y="300" font-size="20" font-weight="700" fill="{INK}" fill-opacity=".55">Name</text><rect x="160" y="316" width="360" height="50" rx="10" stroke="{INK}" stroke-opacity=".5" stroke-width="2.5"/>
<text x="160" y="410" font-size="20" font-weight="700" fill="{INK}" fill-opacity=".55">Email</text><rect x="160" y="426" width="360" height="50" rx="10" stroke="{INK}" stroke-opacity=".5" stroke-width="2.5"/>
<text x="160" y="520" font-size="20" font-weight="700" fill="{INK}" fill-opacity=".55">Your biggest challenge</text><rect x="160" y="536" width="360" height="50" rx="10" stroke="{INK}" stroke-opacity=".5" stroke-width="2.5"/>
<rect x="160" y="614" width="230" height="52" rx="26" fill="{B}"/>
</svg>
<div class="lab" style="left:640px;top:715px;font-size:16px;color:#6A7090;letter-spacing:.14em">12 FIELDS = FEWER CALLS</div>''' +
 text(5, 'PART 04 · THE FORM', '<span class="bl">3</span> fields.<br>Not twelve.',
      'Name, email, one question. Ask the rest on the call, when they already trust you.')))

# 6 CALENDAR ON THE PAGE
days = ''
for k in range(28):
    x = 250 + (k % 7) * 82; y = 370 + (k // 7) * 62
    hi = k in (9, 11, 16, 18); sel = k == 16
    days += f'<rect x="{x}" y="{y}" width="64" height="46" rx="10" fill="{B if sel else ("#fff")}" stroke="{B if hi else INK}" stroke-opacity="{1 if hi else .18}" stroke-width="{3 if hi else 2}"/>'
S.append(('bp', chrome(6) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}
<rect x="200" y="230" width="680" height="520" rx="24" fill="#fff" stroke="{INK}" stroke-width="4"/>
<rect x="250" y="280" width="220" height="30" rx="8" fill="{INK}"/>
<path d="M770 283 l-12 12 l12 12 M830 283 l12 12 l-12 12" stroke="{INK}" stroke-width="3"/>
{days}
<rect x="250" y="630" width="370" height="40" rx="10" fill="{B}" fill-opacity=".1"/>
<text x="270" y="657" font-size="20" font-weight="700" fill="{B}">Thu 18 · 4:30 PM · 30 min</text>
<rect x="650" y="622" width="180" height="56" rx="28" fill="{B}"/>
<text x="740" y="657" text-anchor="middle" font-size="20" font-weight="800" fill="#fff">Confirm</text>
{dot(834,503,960,503)}
</svg><div class="lab" style="left:900px;width:150px;top:518px;font-size:16px"><b>1 CLICK</b><br>no new tab</div>''' +
 text(6, 'PART 05 · THE CALENDAR', 'Put the calendar<br><em>on the page.</em>',
      'Every extra click or new tab is a chance to leave. Let them pick a time where they already are.')))

# 7 PROOF NEXT TO BUTTON
S.append(('bp', chrome(7) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}
<rect x="170" y="240" width="740" height="290" rx="24" fill="#fff" stroke="{INK}" stroke-width="4"/>
<text x="210" y="330" font-size="110" font-weight="800" fill="{B}">“</text>
{bar(300,290,520,18,.5)}{bar(300,326,470,18,.5)}{bar(300,362,380,18,.5)}
<circle cx="322" cy="452" r="30" fill="{INK}" fill-opacity=".2"/>{bar(370,436,180,14,.5)}{bar(370,462,130,12,.25)}
<rect x="300" y="610" width="480" height="84" rx="42" fill="{B}"/>
<text x="540" y="663" text-anchor="middle" font-size="28" font-weight="800" fill="#fff">Get your 90-day plan</text>
<path d="M880 540 v60" stroke="{B}" stroke-width="3" stroke-dasharray="6 6"/><path d="M868 548 l12 -12 l12 12 M868 592 l12 12 l12 -12" stroke="{B}" stroke-width="3"/>
</svg><div class="lab" style="left:905px;width:160px;top:553px;font-size:16px"><b>CLOSE</b><br>together</div>''' +
 text(7, 'PART 06 · THE PROOF', 'Put one real quote<br><em>next to the button.</em>',
      'Doubt peaks at the moment of clicking. A specific result from a real client, right there, answers it.')))

# 8 WHAT HAPPENS NEXT
steps = ''
for k, (lbl, sub) in enumerate([('BOOK', 'pick a time'), ('PREP', '1 short email'), ('CALL', '30 min, Zoom')]):
    x = 230 + k * 310
    steps += f'''<circle cx="{x}" cy="440" r="78" fill="{B if k==0 else "#fff"}" stroke="{B}" stroke-width="4"/>
<text x="{x}" y="458" text-anchor="middle" font-size="50" font-weight="800" fill="{"#fff" if k==0 else B}">{k+1}</text>
<text x="{x}" y="580" text-anchor="middle" font-size="24" font-weight="800" letter-spacing="3" fill="{INK}">{lbl}</text>
<text x="{x}" y="616" text-anchor="middle" font-size="22" font-weight="600" fill="{INK}" fill-opacity=".55">{sub}</text>'''
S.append(('bp', chrome(8) + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">
{guides(540, 470, 330)}
<line x1="308" y1="440" x2="462" y2="440" stroke="{B}" stroke-width="3" stroke-dasharray="8 8"/>
<line x1="618" y1="440" x2="772" y2="440" stroke="{B}" stroke-width="3" stroke-dasharray="8 8"/>
{steps}</svg>''' + text(8, 'PART 07 · WHAT HAPPENS NEXT', 'Show what happens<br><em>after they click.</em>',
      'Three steps, plain words. People book faster when they know exactly what they\'re signing up for.')))

# 9 CTA / RECAP
items = ['Name the call', 'Who it\'s for (and not)', '3 outcomes', '3-field form', 'Calendar on the page', 'Proof by the button', 'What happens next']
lst = ''.join(f'''<div class="a" style="left:{150 if k<4 else 560}px;top:{250 + (k%4)*86}px;display:flex;align-items:center;gap:18px;font-size:27px;font-weight:700">
<span style="width:40px;height:40px;border-radius:10px;border:3px solid #3F5AFF;display:inline-block;flex:none"></span>{t}</div>''' for k, t in enumerate(items))
S.append(('bp', chrome(9, 'SHARE IT →') + f'''<svg width="1080" height="1350" class="a" style="left:0;top:0" fill="none">{guides(540, 420, 300)}</svg>
<div class="a" style="left:110px;right:110px;top:190px;height:440px;background:#fff;border:4px solid #0B1026;border-radius:26px"></div>
<div class="meta" style="left:150px;top:206px;color:#3F5AFF;font-size:16px">Checklist</div>{lst}
<h2 style="top:760px;font-size:74px">Missing 2 or more?</h2>
<p style="top:860px;font-size:34px;color:#0B1026;font-weight:600;width:950px;line-height:1.4">Comment <span class="hl">AUDIT</span> and we'll review your booking page and homepage. Free.</p>
<p style="top:1010px;font-size:24px">Websites for coaches &amp; consultants · acemmagency.com</p>'''))

render(S, 'mon-booking-page', 'mon-booking-page-anatomy.pdf')
