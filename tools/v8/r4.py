import sys, glob, numpy as np, cv2, subprocess
sys.path.insert(0,'.')
from reels_lib import make, ease
from comp import FPS
def view(img,t): return cv2.resize(img,(780,1688))
cfg=dict(scene='/home/claude/ace-media-posts/assets/scene-phone.png', before='before_mobile.png', frames=sorted(glob.glob('frames_mobile/*.jpg')),
 drop=5.06, beat=60/112.35, out=99, base=1.12, push=0.08, cy=1000, before_view=view,
 hook=['Client: "make my Instagram','look like a brand"'], me=['Me:'], me_size=170, me_y=200)
fr=make(cfg)
if len(sys.argv)>1:
    for ts in sys.argv[1].split(','): cv2.imwrite(f'chk_{ts}.jpg', np.clip(fr(float(ts)),0,255).astype(np.uint8))
else:
    OUT=14.12; n=int(round(OUT*FPS))
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','main.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        f=fr(i/FPS)
        if i/FPS>OUT-0.2: f=f*(1-(i/FPS-(OUT-0.2))/0.2*0.7)
        ff.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
