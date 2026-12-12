import sys, glob, math, numpy as np, cv2
sys.path.insert(0,'.')
from reels_lib import make, ease
from comp import encode, FPS
def view(img,t):
    VH=900; y=int((img.shape[0]-VH)*ease((t-0.8)/3.8)); return img[y:y+VH]
cfg=dict(scene='/home/claude/ace-media-posts/assets/scene-laptop.png', before='before_desktop.png', frames=sorted(glob.glob('frames_desktop/*.jpg')),
 drop=5.02, beat=60/99.38, out=99, base=1.2, push=0.07, cy=1215, before_view=view,
 hook=['Client: "my coaching website','looks cheap"'], me=['Me:'], me_size=190, me_y=270)
fr=make(cfg)
if len(sys.argv)>1:
    for ts in sys.argv[1].split(','): cv2.imwrite(f'chk_{ts}.jpg', np.clip(fr(float(ts)),0,255).astype(np.uint8))
else:
    import subprocess
    OUT=14.61; n=int(round(OUT*FPS))
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','main.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        f=fr(i/FPS)
        if i/FPS>OUT-0.2: f=f*(1-(i/FPS-(OUT-0.2))/0.2*0.7)
        ff.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
