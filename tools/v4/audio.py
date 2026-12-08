"""Beat-synced original soundtrack + varied SFX (no swooshes) for the v4 reels."""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
sys.path.insert(0, '/home/claude/build')
import music as M

SR = 44100
rng = np.random.default_rng(11)
def tt(d): return np.arange(int(d*SR))/SR
def lp(x,f): b,a=butter(2,f/(SR/2),'low'); return lfilter(b,a,x)
def hp(x,f): b,a=butter(2,f/(SR/2),'high'); return lfilter(b,a,x)
def bp(x,f1,f2): b,a=butter(2,[f1/(SR/2),f2/(SR/2)],'band'); return lfilter(b,a,x)
def saw(f,d): t=tt(d); return 2*((t*f)%1)-1
def impact(g=1):
    t=tt(2.0); f=30+70*np.exp(-t*5); ph=2*np.pi*np.cumsum(f)/SR
    return g*(np.sin(ph)*np.exp(-t*1.8)*1.1+lp(rng.standard_normal(len(t)),2500)*np.exp(-t*5)*.5+hp(rng.standard_normal(len(t)),5000)*np.exp(-t*2.5)*.2)
def hit(g=1):
    t=tt(.6); f=60+200*np.exp(-t*25); return g*(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)+lp(rng.standard_normal(len(t)),3000)*np.exp(-t*20)*.5)
def tick(hi=True): t=tt(.05); return np.sin(2*np.pi*(2600 if hi else 1900)*t)*np.exp(-t*160)*.5+hp(rng.standard_normal(len(t)),3000)*np.exp(-t*300)*.3
def riser(d=1.0): t=tt(d); k=t/d; return bp(rng.standard_normal(len(t)),300,9000)*k**2*.45+np.sin(2*np.pi*np.cumsum(200+1800*k**2)/SR)*k**2*.13
def bell(f): t=tt(1.4); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t)+.25*np.sin(2*np.pi*f*3.02*t))*np.exp(-t*3)*.25
def chime():
    out=np.zeros(int(1.8*SR))
    for i,f in enumerate([1046.5,1318.5,1568,2093]):
        s=bell(f); o=int(i*.07*SR); out[o:o+len(s)]+=s[:len(out)-o]
    return out
def pop(): t=tt(.12); f=900+1400*np.exp(-t*40); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)*.35
def click(): t=tt(.04); return hp(rng.standard_normal(len(t)),2500)*np.exp(-t*200)*.6+np.sin(2*np.pi*1200*t)*np.exp(-t*150)*.3
def glitchs(d=.3):
    t=tt(d); n=rng.standard_normal(len(t)); step=np.repeat(n[::180],180)[:len(t)]; gate=(np.sin(2*np.pi*28*t)>0).astype(float)
    return (step*.5+np.sign(np.sin(2*np.pi*220*t))*.25)*gate*np.exp(-t*6)*.6
def buzz(): t=tt(.3); return np.sign(np.sin(2*np.pi*110*t))*.16*np.exp(-t*8)+np.sin(2*np.pi*220*t)*.1*np.exp(-t*8)
def blip(f): t=tt(.12); return np.sin(2*np.pi*f*t)*np.exp(-t*25)*.3
def notif():
    a=blip(1318.5); b=blip(1975.5); out=np.zeros(len(a)+int(.08*SR)); out[:len(a)]+=a; out[int(.08*SR):]+=b; return out
def tapestop(d=.4): t=tt(d); k=t/d; f=420*(1-k)**1.6+40; return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1200)*.22*(1-k)
def camshutter():
    n=int(.03*SR); a=bp(rng.standard_normal(n),1500,7000)*np.exp(-np.arange(n)/SR*150)
    out=np.zeros(int(.12*SR)); out[:n]+=a*.8; o=int(.06*SR); out[o:o+n]+=a*.6; return out
def tom(f=110): t=tt(.5); ff=f*(1+1.2*np.exp(-t*20)); return np.sin(2*np.pi*np.cumsum(ff)/SR)*np.exp(-t*7)*.6
def metal(f=520): t=tt(.9); return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(5+m*2))/m for m in (1,2.76,5.4,8.93))*.25+bp(rng.standard_normal(len(t)),3000,9000)*np.exp(-t*40)*.2
def snap(): t=tt(.08); return bp(rng.standard_normal(len(t)),1800,5000)*np.exp(-t*90)*.7+np.sin(2*np.pi*2400*t)*np.exp(-t*120)*.2
def zipup(d=.4): t=tt(d); k=t/d; return np.sin(2*np.pi*np.cumsum(300+2400*k**2)/SR)*.18*np.sin(np.pi*k)
def ratchet(n=10):
    out=np.zeros(int(.6*SR)); p=0
    for i in range(n):
        c=click()*.7; o=int(p*SR); out[o:o+len(c)]+=c[:len(out)-o]; p+=.025+i*.005
    return out
def rim(): t=tt(.1); return (np.sin(2*np.pi*1700*t)*.4+bp(rng.standard_normal(len(t)),2500,7000)*.6)*np.exp(-t*60)*.6
def glass(f=2637): t=tt(1.0); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2.4*t))*np.exp(-t*5)*.2
def subswell(d=.5): t=tt(d); k=t/d; return np.sin(2*np.pi*np.cumsum(45+30*k)/SR)*k**2*.6
FX = dict(impact=impact,hit=hit,tick=tick,tick_lo=lambda: tick(False),riser=riser,chime=chime,pop=pop,click=click,glitch=glitchs,buzz=buzz,
          notif=notif,tapestop=tapestop,shutter=camshutter,tom=tom,tom_hi=lambda: tom(165),metal=metal,snap=snap,zip=zipup,ratchet=ratchet,
          rim=rim,glass=glass,glass_lo=lambda: glass(1975.5),subswell=subswell)

def build(total, events, out, prog=0, drop_until=0.0):
    n=int(total*SR); drums=np.zeros(n); mus=np.zeros(n); fx=np.zeros(n)
    K,C=M.kick(),M.clap(); prg=M.PROGS[prog]
    for b in range(int(total/.5)):
        t=b*.5
        if t>total-.6: break
        if t>=drop_until or b%2==0: M.place(drums,K,t)
        if t>=drop_until and b%4 in (1,3): M.place(drums,C,t)
        M.place(drums,M.hat(open_=(b%4==3)),t+.25)
    for i in range(int(np.ceil(total/2))):
        root,q=prg[i%4]; t0=i*2.0
        M.place(mus,M.pad(M.chord_freqs(root,q,3),min(2,total-t0)),t0)
        bf=M.hz(root,1) if M.NOTE[root]>=5 else M.hz(root,2)
        for e in range(8):
            if t0+e*.25<total-.6 and e not in (3,7): M.place(mus,M.bass_note(bf,.24),t0+e*.25)
    tm=np.arange(n)/SR; mus*=1-.55*np.exp(-(tm%.5)*10)
    for (t,name,g) in events:
        s=FX[name]();
        if name in ('riser','subswell','zip','tapestop'): t=t-len(s)/SR  # these lead INTO the mark
        M.place(fx,s*g,max(0,t))
    mix=drums*.75+mus*.85+fx*1.0
    fo=int(.9*SR); mix[-fo:]*=np.linspace(1,0,fo)
    mix=np.tanh(mix*1.1); mix/=np.max(np.abs(mix))/.89
    wavfile.write(out,SR,(np.stack([mix,mix],1)*32767).astype(np.int16))

WRAPPED=[(0,'impact',1),(0,'hit',.8),(.25,'snap',.9),(.5,'snap',.9),(1.0,'metal',1),(2.0,'tick',1),(3.0,'riser',.8),(2.75,'shutter',1),(3.0,'rim',1),
 (3.5,'pop',1),(4.0,'notif',1),(4.5,'blip',0) if False else (4.5,'notif',.8),(5.0,'notif',.7),(6.5,'subswell',1),(6.5,'glass',1),(6.8,'click',1),(6.92,'click',1),(7.04,'click',1),
 (7.7,'pop',1),(8.5,'click',1.2),(9.05,'zip',1),(9.1,'notif',1),(9.75,'ratchet',1),(10.0,'tom',1),(10.4,'ratchet',.6),(11.5,'chime',1),(12.0,'rim',.8),
 (13.5,'tom_hi',1),(13.5,'impact',.6),(14.5,'snap',1),(15.0,'rim',1),(15.5,'tom',1),(16.1,'tick_lo',1),(17.0,'tapestop',1),(17.0,'zip',.9),(17.0,'hit',.7),(17.5,'chime',.9),(18.25,'pop',1),(18.5,'glass_lo',.8)]
SITE=[(0,'impact',1),(0,'buzz',.7),(0,'tick',1),(.25,'snap',.9),(.5,'snap',.9),(1.0,'tick',1),(2.0,'tick',1),(2.7,'riser',.5),(3.0,'glitch',1),(3.0,'hit',.7),
 (3.9,'buzz',1),(4.65,'metal',.8),(5.4,'buzz',1),(6.15,'tom',1),(6.7,'rim',.9),(7.5,'riser',.9),(7.7,'zip',0) if False else (7.7,'glass_lo',.6),(8.7,'impact',.7),(8.7,'chime',.8),
 (9.0,'pop',1),(9.6,'pop',1),(10.2,'pop',1),(11.0,'subswell',.8),(12.0,'shutter',1),(12.0,'tom_hi',.9),(13.6,'pop',1),(14.2,'click',1.2),(14.25,'notif',1),
 (15.5,'tapestop',1),(15.5,'impact',.6),(15.85,'chime',.9),(16.75,'pop',1),(17.0,'glass',.8)]

if __name__=='__main__':
    build(20.5, WRAPPED, 'wrapped.wav', prog=1, drop_until=1.0)
    build(19.5, SITE, 'site.wav', prog=4, drop_until=3.0)
    print('ok')
