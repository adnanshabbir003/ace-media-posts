from engine import render
body = '''<div class="a" style="inset:0;background:#02030A url(../../../assets/hero-museum.jpg) center 66%/1260px auto no-repeat"></div>
<div class="a" style="left:0;right:0;top:0;height:560px;background:linear-gradient(#02030A 0%,#02030A 45%,rgba(2,3,10,0) 100%)"></div>
<div class="a" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(rgba(2,3,10,0),#02030A 80%)"></div>
<img src="logo.png" class="a" style="right:64px;top:62px;height:30px">
<div class="meta" style="left:64px;top:68px;color:#8EA0FF;font-size:16px">Opinion · 2026</div>
<div class="a" style="left:0;right:0;top:190px;text-align:center;color:#fff">
 <div style="font-size:64px;font-weight:400;letter-spacing:-.04em;color:#C9D0F0">If people only look,</div>
 <div style="font-size:118px;font-weight:800;letter-spacing:-.055em;line-height:1.02;margin-top:6px">it's a <em>museum.</em></div>
</div>
<div class="a" style="left:0;right:0;bottom:78px;text-align:center;color:#fff;font-size:34px;font-weight:600;letter-spacing:-.01em">Comment <span class="hl">AUDIT</span> and we'll make it bookable.</div>'''
render([('ed', body)], 'wed-museum')
