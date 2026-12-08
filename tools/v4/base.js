const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const P=(t,a,d)=>cl((t-a)/d);
const eo=x=>1-Math.pow(1-x,3);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eb=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function S(el,o){if(typeof el==='string')el=$(el);for(const k in o)el.style[k]=o[k];}
function rnd(seed){let x=Math.sin(seed*12.9898)*43758.5453;return x-Math.floor(x);}
// pop-in: opacity+scale+lift
function pop(el,t,at,d=.28,dy=40,s0=.9){const k=P(t,at,d);S(el,{opacity:k>0?Math.min(1,k*2.2):0,transform:`translateY(${(1-eo(k))*dy}px) scale(${s0+(1-s0)*eb(k)})`});}
function slam(el,t,at,d=.18,s0=1.35){const k=P(t,at,d);S(el,{opacity:t>=at?1:0,transform:`scale(${s0-(s0-1)*eo(k)})`});}
// scene table: SC=[{id,start,end,tin:{type,dur}}]
function showScenes(t){
  const ov=$('ov');ov.innerHTML='';
  SC.forEach((s,i)=>{
    const el=$(s.id);const nxt=SC[i+1];
    let vis=t>=s.start&&t<s.end;
    let hold=0;
    if(!vis&&nxt&&t>=s.end&&nxt.tin&&['circle','doors','diag','push','zoom','glitch'].includes(nxt.tin.type)&&t<s.end+nxt.tin.dur){vis=true;hold=1;}
    el.style.display=vis?'block':'none';el.style.zIndex=i+1;
    el.style.clipPath='none';el.style.transform='none';el.style.filter='none';el.style.opacity=1;
    if(!vis)return;
    window['draw_'+s.id](t-s.start);
    // outgoing motion
    if(hold){const k=eo(P(t,s.end,nxt.tin.dur));
      if(nxt.tin.type==='push')S(el,{transform:`translateY(${-520*k}px) scale(${1-.08*k})`,filter:`brightness(${1-.5*k})`});
      if(nxt.tin.type==='zoom')S(el,{transform:`scale(${1+.35*k})`,filter:`blur(${14*k}px)`,opacity:1-k});
    }
    // incoming transition
    if(s.tin&&t>=s.start&&t<s.start+s.tin.dur){const k=P(t,s.start,s.tin.dur),e=eio(k),ty=s.tin.type;
      if(ty==='circle'){const cx=s.tin.x||540,cy=s.tin.y||960;S(el,{clipPath:`circle(${e*2300}px at ${cx}px ${cy}px)`});}
      if(ty==='doors'){S(el,{clipPath:`inset(0 ${50-50*e}% 0 ${50-50*e}%)`});const l=document.createElement('div');S(l,{position:'absolute',top:0,bottom:0,width:'6px',background:'#8EA0FF',left:(540-540*e-3)+'px',boxShadow:'0 0 40px #3F5AFF'});const r=l.cloneNode();r.style.left=(540+540*e-3)+'px';ov.append(l,r);}
      if(ty==='diag'){const x=-700+2500*e;S(el,{clipPath:`polygon(0 0,${x}px 0,${x-700}px 1920px,0 1920px)`});const l=document.createElement('div');S(l,{position:'absolute',left:(x-700)+'px',top:'-100px',width:'10px',height:'2200px',background:'#22D3EE',transformOrigin:'0 0',transform:`rotate(${Math.atan2(700,1920)*180/Math.PI}deg)`,boxShadow:'0 0 50px #22D3EE'});l.style.transform=`skewX(${-Math.atan2(700,1920)*180/Math.PI}deg)`;l.style.left=(x-350)+'px';ov.append(l);}
      if(ty==='push'){S(el,{transform:`translateY(${(1-e)*1920}px)`});}
      if(ty==='zoom'){S(el,{transform:`scale(${.55+.45*eo(k)}) rotate(${-9*(1-eo(k))}deg)`,opacity:Math.min(1,k*2.5)});}
      if(ty==='glitch'){const f=Math.floor(t*30);S(el,{transform:`translateX(${(rnd(f)-.5)*120*(1-k)}px)`,filter:`hue-rotate(${(rnd(f+3)-.5)*160*(1-k)}deg) saturate(${1+2*(1-k)})`});
        for(let j=0;j<9;j++){const b=document.createElement('div');const y=rnd(f*7+j)*1920,h=20+rnd(f*3+j)*120;S(b,{position:'absolute',left:((rnd(f+j*5)-.5)*200)+'px',top:y+'px',width:'1280px',height:h+'px',background:j%3?'rgba(34,211,238,.55)':'rgba(255,107,125,.6)',mixBlendMode:'screen',opacity:1-k});ov.append(b);}}
    }
  });
  // cover-type transitions (outgoing hidden at cut, overlay covers it)
  SC.forEach(s=>{if(!s.tin)return;const c=s.start,d=s.tin.dur/2;
    if(s.tin.type==='shutter'&&t>c-d&&t<c+d){for(let j=0;j<8;j++){const st=j*.02;let w;if(t<c)w=eio(P(t,c-d+st,d-st));else w=1-eio(P(t,c+st,d-st));const b=document.createElement('div');S(b,{position:'absolute',top:(j*240)+'px',height:'241px',width:(w*1080)+'px',background:j%2?'#3F5AFF':'#fff',[t<c?'left':'right']:'0'});ov.append(b);}}
    if(s.tin.type==='tiles'&&t>c-d&&t<c+d){for(let r=0;r<10;r++)for(let q=0;q<6;q++){const st=(r+q)*.012;let k=t<c?eo(P(t,c-d+st,d-.2)):1-eo(P(t,c+st,d-.2));const b=document.createElement('div');S(b,{position:'absolute',left:(q*180)+'px',top:(r*192)+'px',width:'181px',height:'193px',background:(r+q)%2?'#3F5AFF':'#8EA0FF',transform:`scale(${k}) rotate(${(1-k)*45}deg)`,borderRadius:(1-k)*60+'px'});ov.append(b);}}
  });
}
function render(t){showScenes(t);}
window.render=render;
