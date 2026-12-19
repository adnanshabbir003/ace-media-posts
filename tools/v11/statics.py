import asyncio, json
from playwright.async_api import async_playwright
GL='style="background:linear-gradient(90deg,#3F5AFF,#0EA5E9);-webkit-background-clip:text;background-clip:text;color:transparent"'
def poster(img, l1, l2, cta, imgtop=0, filt='', w=1080, mask=''):
    return (f'''<div style="position:absolute;inset:0;background:#04060D;color:#fff"><img src="{img}" style="position:absolute;left:{(1080-w)//2}px;top:{imgtop}px;width:{w}px;{filt};{mask}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,6,13,.85) 0%,rgba(4,6,13,.0) 32%,rgba(4,6,13,0) 72%,rgba(4,6,13,.92) 100%)"></div>
<img src="logo.png" style="position:absolute;right:64px;top:64px;height:34px">
<div style="position:absolute;left:60px;right:60px;top:168px;text-align:center;font-size:72px;font-weight:500;letter-spacing:-.045em;color:#D5DBFF;line-height:1">{l1}</div>
<div style="position:absolute;left:40px;right:40px;top:250px;text-align:center;font-size:132px;font-weight:700;letter-spacing:-.055em;line-height:1">{l2}</div>
<div style="position:absolute;left:60px;right:60px;bottom:86px;text-align:center;font-size:38px;font-weight:600;letter-spacing:-.02em">{cta}</div></div>''','')
def ed(h1,p,lm,rm,size=150,top=200,ptop=900,page='2026'):
    return (f'''<div class="glow"></div><img src="logo.png" style="position:absolute;left:72px;top:64px;height:38px">
<div class="meta" style="right:72px;top:72px;color:#8EA0FF">{page}</div>
<h1 style="font-size:{size}px;top:{top}px">{h1}</h1><p style="top:{ptop}px">{p}</p>
<div class="meta" style="left:72px;bottom:64px;color:#C9D0F0">{lm}</div><div class="meta" style="right:72px;bottom:64px;color:#C9D0F0">{rm}</div>''','ed')
def ed_num(n,h,p,page,last=False):
    lines=h.count('<br>')+1
    return (f'''<div class="glow" style="opacity:.5"></div><img src="logo.png" style="position:absolute;left:72px;top:64px;height:38px">
<div class="meta" style="right:72px;top:72px;color:#8EA0FF">{page}</div>
<div style="position:absolute;left:66px;top:190px;font-size:280px;font-weight:700;letter-spacing:-.07em;line-height:1"><em>{n}</em></div>
<h1 style="font-size:112px;top:540px;width:960px;line-height:.95">{h}</h1>
<p style="top:{540+112*lines*.95+60:.0f}px;width:800px;font-size:36px">{p}</p>
<div class="meta" style="left:72px;bottom:64px;color:#C9D0F0">Ace Media · @acemmagency</div>
<div class="meta" style="right:72px;bottom:64px;color:#C9D0F0">{'Swipe →' if not last else 'Save this'}</div>''','ed')
def reel_bp():
    svg='''<svg width="1080" height="1350" style="position:absolute;inset:0" fill="none" stroke="#0B1026">
 <circle cx="540" cy="540" r="410" stroke-opacity=".12" stroke-width="2"/>
 <line x1="540" y1="100" x2="540" y2="990" stroke-opacity=".12" stroke-width="2"/><line x1="90" y1="540" x2="990" y2="540" stroke-opacity=".12" stroke-width="2"/>
 <rect x="350" y="130" width="380" height="820" rx="46" stroke-width="4" fill="#fff"/>
 <rect x="380" y="160" width="320" height="760" rx="24" fill="#0B1026" fill-opacity=".06" stroke="none"/>
 <rect x="400" y="240" width="280" height="34" rx="8" fill="#0B1026" stroke="none"/><rect x="440" y="284" width="200" height="34" rx="8" fill="#0B1026" stroke="none"/>
 <circle cx="540" cy="500" r="70" stroke-width="3" stroke-dasharray="8 8"/><path d="M522 470 L572 500 L522 530 Z" fill="#0B1026" stroke="none"/>
 <rect x="410" y="650" width="90" height="26" rx="6" fill="#0B1026" fill-opacity=".8" stroke="none"/><rect x="508" y="650" width="70" height="26" rx="6" fill="#3F5AFF" stroke="none"/><rect x="586" y="650" width="84" height="26" rx="6" fill="#0B1026" fill-opacity=".8" stroke="none"/>
 <rect x="380" y="780" width="320" height="140" fill="#3F5AFF" fill-opacity=".08" stroke="#3F5AFF" stroke-opacity=".5" stroke-width="2" stroke-dasharray="6 6"/>
 <circle cx="676" cy="760" r="14" stroke-width="3"/><circle cx="676" cy="810" r="14" stroke-width="3"/><circle cx="676" cy="860" r="14" stroke-width="3"/>
 <rect x="390" y="900" width="300" height="6" rx="3" fill="#0B1026" fill-opacity=".15" stroke="none"/><rect x="390" y="900" width="120" height="6" rx="3" fill="#3F5AFF" stroke="none"/>
 <g stroke="#3F5AFF" stroke-width="2.5">
 <line x1="686" y1="258" x2="830" y2="258"/><circle cx="686" cy="258" r="6" fill="#3F5AFF"/>
 <line x1="470" y1="500" x2="250" y2="500"/><circle cx="470" cy="500" r="6" fill="#3F5AFF"/>
 <line x1="576" y1="663" x2="830" y2="663"/><circle cx="576" cy="663" r="6" fill="#3F5AFF"/>
 <line x1="380" y1="850" x2="250" y2="850"/><circle cx="380" cy="850" r="6" fill="#3F5AFF"/>
 <line x1="690" y1="903" x2="830" y2="903"/><circle cx="690" cy="903" r="6" fill="#3F5AFF"/></g></svg>'''
    lab=[(840,242,'HOOK ON SCREEN','under 8 words','l'),(60,484,'FIRST FRAME MOVES','motion in second one','r'),(840,647,'CAPTIONS','word by word, one key word','l'),(60,834,'SAFE ZONE','no text behind the buttons','r'),(840,887,'A CUT EVERY 1–2 S','new shot or a zoom','l')]
    L=''.join(f'<div class="meta" style="left:{x}px;top:{y}px;width:{200 if a=="l" else 180}px;font-size:19px;line-height:1.3;{"text-align:right" if a=="r" else ""}"><b style="color:#3F5AFF">{h}</b><br>{s}</div>' for x,y,h,s,a in lab)
    return (f'''<div class="grid"></div><div class="meta" style="left:64px;top:60px;letter-spacing:.18em;font-size:20px">B — ANATOMY</div>
<div class="meta" style="right:64px;top:60px;letter-spacing:.18em;font-size:20px">02</div>{svg}{L}
<div style="position:absolute;left:64px;right:64px;top:1050px;font-size:68px;font-weight:800;letter-spacing:-.04em;line-height:1.02">The anatomy of a reel people <em {GL}>actually finish.</em></div>
<div class="meta" style="left:64px;bottom:50px;font-size:18px;letter-spacing:.18em">ACE MEDIA</div>
<div class="meta" style="right:64px;bottom:50px;font-size:18px;letter-spacing:.18em">SAVE THIS →</div>''','bp')
P={}
P['w3-thu-frozen-feed']=[poster('../shots/ice.jpg','Is your feed','<em>frozen</em> solid?','Comment <span class="hl">AUDIT</span> and we\'ll thaw it.',imgtop=40,w=980,filt='filter:brightness(1.15) contrast(1.05)',mask='-webkit-mask-image:radial-gradient(ellipse 50% 46% at 52% 56%,#000 70%,transparent 100%)')]
P['w3-mon-website-maze']=[poster('../shots/maze.jpg','Is your website','a <em>maze?</em>','Comment <span class="hl">AUDIT</span> and we\'ll find the exit.',imgtop=160,filt='filter:brightness(1.7) contrast(1.15)',mask='-webkit-mask-image:linear-gradient(180deg,transparent 0%,transparent 12%,#000 26%,#000 88%,transparent 100%)')]
P['w3-sun-reel-anatomy']=[reel_bp()]
P['w3-sat-site-signs']=[ed('5 signs your<br>website is<br><em>costing</em> you<br>clients.','Count how many you have. Two or more and your site is quietly sending people away.','Web design for coaches &amp; consultants','Swipe →',size=128,top=190,ptop=900,page='01/07'),
 ed_num('01','You need a<br>scroll to say<br>what you do.','Put who you help and the result in the first screen. No scrolling needed.','02/07'),
 ed_num('02','Your button<br>says <span class="ul">“Submit”.</span>','Say what happens next: “Book a free call”. One main button, repeated.','03/07'),
 ed_num('03','The photo<br>is <span class="ul">stock.</span>','People buy from people. A real photo of you beats any handshake image.','04/07'),
 ed_num('04','It’s slow<br>on a phone.','Most visitors are on a phone. Compress images and test on 4G before you launch.','05/07'),
 ed_num('05','Nothing proves<br>it works.','Put one real result or testimonial near the top, with a name and a face.','06/07'),
 ed('Two or more?<br>Let’s <em>fix it.</em>','Comment <span class="hl">AUDIT</span> and we’ll send you a free homepage review with screenshots.','acemmagency.com','Save this',size=150,top=230,ptop=900,page='07/07')]
P['w3-tue-reel-editor-signs']=[ed('5 signs your<br>reels need an<br><em>editor.</em>','Be honest. If two of these sound like you, editing is costing you reach.','Video editing for coaches &amp; creators','Swipe →',size=136,top=190,ptop=860,page='01/07'),
 ed_num('01','People leave<br>by second 3.','Open on motion or a bold line of text. Cut every word before the hook.','02/07'),
 ed_num('02','Your clips live<br>in the <span class="ul">camera roll.</span>','Filming isn’t the bottleneck. Editing is. Batch it and hand it off.','03/07'),
 ed_num('03','Every reel<br>looks different.','One caption style, one font, one accent colour. People should know it’s you on mute.','04/07'),
 ed_num('04','No captions.','Many people scroll with the sound off. Burn in captions, word by word.','05/07'),
 ed_num('05','Editing eats<br>your week.','Your time is worth more on client calls than on a timeline.','06/07'),
 ed('Two or more?<br>We’ll <em>edit it.</em>','Comment <span class="hl">AUDIT</span> and we’ll review your last 3 reels for free.','acemmagency.com','Save this',size=150,top=230,ptop=900,page='07/07')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for name,slides in P.items():
            for i,(h,c) in enumerate(slides):
                await pg.goto('file:///home/claude/w3/eng/post.html'); await pg.evaluate('document.fonts.ready')
                await pg.evaluate(f'setup({json.dumps(h)},"{c}")'); await pg.wait_for_timeout(250)
                fn=f'/home/claude/w3/st/{name}-{i+1:02d}.png' if len(slides)>1 else f'/home/claude/w3/st/{name}.png'
                await pg.screenshot(path=fn)
        await b.close()
asyncio.run(main())
