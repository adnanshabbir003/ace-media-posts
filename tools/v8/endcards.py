import json
def ba(before,after,bw=400,bh=250,aw=560,ah=350):
    return f'''<div class="card" style="left:70px;top:60px;width:{bw}px;height:{bh}px;transform:rotate(-6deg);filter:saturate(.6) brightness(.85)"><img src="{before}" style="width:100%;height:100%;object-fit:cover;object-position:top"></div>
<div style="position:absolute;left:96px;top:330px;font-size:22px;font-weight:700;letter-spacing:.28em;color:#8EA0FF">BEFORE</div>
<div class="card" style="left:450px;top:20px;width:{aw}px;height:{ah}px;box-shadow:0 40px 120px rgba(63,90,255,.55);border:2px solid rgba(107,134,255,.7)"><img src="{after}" style="width:100%;height:100%;object-fit:cover;object-position:top"></div>
<div style="position:absolute;left:470px;top:400px;font-size:22px;font-weight:700;letter-spacing:.28em;color:#fff"><span class="hl" style="padding:4px 12px">AFTER</span></div>'''
