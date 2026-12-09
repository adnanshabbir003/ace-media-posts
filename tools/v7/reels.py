"""v6 reels: before -> full-frame swipe on the music drop -> prominent 'Me:' + animated premium site."""
import cv2, numpy as np, math, sys
sys.path.insert(0, '/home/claude/build/v5')
from comp import load_scene, put_screen, camera, text_layer, over, outro, encode, W, H, FPS
from PIL import Image, ImageDraw, ImageFont

FONT_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
logo = cv2.imread('/home/claude/build/v4/logo.png', cv2.IMREAD_UNCHANGED)
ease = lambda x: 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, x)))

def big_text(lines, size, y):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(img); f = ImageFont.truetype(FONT_B, size)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    cy = y
    for ln in lines:
        bb = dr.textbbox((0, 0), ln, font=f); x = (W - (bb[2] - bb[0])) / 2 - bb[0]
        ds.text((x, cy - bb[1] + 6), ln, font=f, fill=(0, 0, 0, 170)); dr.text((x, cy - bb[1]), ln, font=f, fill=(255, 255, 255, 255))
        cy += size * 1.08
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(img)
    return np.array(sh).astype(np.float32)

def pop_layer(layer, k, cy):
    """scale a full-frame RGBA layer around (W/2, cy) with a springy pop, k in 0..1"""
    s = 1 + 0.35 * (1 - k) - 0.06 * math.sin(math.pi * k) * (1 - k)
    M = cv2.getRotationMatrix2D((W / 2, cy), 0, s)
    out = cv2.warpAffine(layer, M, (W, H), flags=cv2.INTER_LINEAR)
    out[..., 3] *= min(1, k * 3)
    return out

def make(cfg):
    scene, quad, alpha = load_scene(cfg['scene'])
    before = cv2.imread(cfg['before'])
    frames = cfg['frames']; nA = len(frames)
    D, BEAT, OUT = cfg['drop'], cfg['beat'], cfg['out']
    punches = [D + k * BEAT * 2 for k in range(30)]
    hook = text_layer(cfg['hook'], 52, 290)
    me = big_text(cfg['me'], cfg['me_size'], cfg['me_y'])
    me_cy = cfg['me_y'] + cfg['me_size'] * 0.5 * len(cfg['me'])
    SW = 0.28
    cache = {}
    def after_img(t):
        i = min(nA - 1, max(0, int((t - D) * FPS)))
        if i not in cache:
            cache.clear(); cache[i] = cv2.imread(frames[i])
        return cache[i]
    def comp_before(t):
        f = put_screen(scene, quad, alpha, cfg['before_view'](before, t))
        f = camera(f, t, [0.0], base=cfg['base'] + 0.05 * ease(t / D), cy=cfg['cy'])
        return over(f, hook)
    def comp_after(t):
        f = put_screen(scene, quad, alpha, after_img(t))
        f = camera(f, t, punches, base=cfg['base'] + 0.05 + cfg.get('push', 0) * ease((t - D) / 4.0), cy=cfg['cy'])
        k = min(1, max(0, (t - D) / 0.35))
        return over(f, pop_layer(me.copy(), ease(k) if k < 1 else 1, me_cy) if k < 1 else me)
    def frame(t):
        if t >= OUT: return outro(t - OUT, logo)
        if t < D - SW: f = comp_before(t)
        elif t < D:
            k = ((t - (D - SW)) / SW) ** 2.2          # accelerate into the drop
            A = comp_before(t); B = comp_after(D)
            dx = int(k * W)
            f = np.zeros_like(A); f[:, :W - dx] = A[:, dx:]; f[:, W - dx:] = B[:, :dx]
            bl = int(1 + 60 * math.sin(math.pi * min(1, k)))
            f = cv2.blur(f, (bl, 1))
        else:
            f = comp_after(t)
            if t < D + 0.09: f = np.minimum(255, f + 150 * (1 - (t - D) / 0.09))
        if OUT - 0.25 < t < OUT: f = f * (1 - (t - (OUT - 0.25)) / 0.25)
        return f
    return frame

import glob
NOPOP = cv2.imread('before_mobile_nopop.png') if __import__('os').path.exists('before_mobile_nopop.png') else None
def laptop_cfg():
    def view(img, t):
        VH = 900; y = int((img.shape[0] - VH) * ease((t - 0.6) / 4.2)); v = img[y:y + VH]
        return v
    return dict(scene='/home/claude/build/v5/scene-laptop.png', before='before_desktop.png', frames=sorted(glob.glob('frames_desktop/*.jpg')),
                drop=5.0, beat=60 / 99.4, out=5.0 + 9.5, base=1.2, push=0.07, cy=1215, before_view=view,
                hook=['Client: "make my restaurant', 'website look expensive"'], me=['Me:'], me_size=190, me_y=270,
                audio='/home/claude/build/music/solarflex-phonk-577924.mp3', a_start=8.8 - 5.0, out_file='w1-reel-website-glowup.mp4')

def phone_cfg():
    def view(img, t):
        # struggling pinch-zoom on a desktop-only site
        src = img if t >= 2.2 else NOPOP
        out = cv2.resize(src, (780, 1688))
        if 2.2 <= t < 2.5:   # popup slams in with a shake
            dx = int(12 * math.sin((t - 2.2) * 90) * (1 - (t - 2.2) / 0.3)); out = np.roll(out, dx, axis=1)
        return out
    return dict(scene='/home/claude/build/v5/scene-phone.png', before='before_mobile.png', frames=sorted(glob.glob('frames_mobile/*.jpg')),
                drop=5.0, beat=60 / 112.3, out=5.0 + 9.0, base=1.12, push=0.08, cy=1000, before_view=view,
                hook=['POV: a hungry guest opens', 'your website on their phone'], me=['What they', 'should see:'], me_size=86, me_y=205,
                audio='/home/claude/build/music/icedavidbeats-slowed-reverb-trap-beat-dark-atmospheric-amp-deep-hip-hop-646106.mp3', a_start=17.03 - 5.0,
                out_file='w1-reel-mobile-glowup.mp4')

if __name__ == '__main__':
    which = sys.argv[1]; cfg = laptop_cfg() if which == 'laptop' else phone_cfg()
    fr = make(cfg)
    if len(sys.argv) > 2:
        for ts in sys.argv[2].split(','):
            cv2.imwrite(f'chk_{which}_{ts}.jpg', np.clip(fr(float(ts)), 0, 255).astype(np.uint8))
    else:
        dur = cfg['out'] + 1.5
        encode(fr, int(dur * FPS), cfg['out_file'], cfg['audio'], cfg['a_start'], dur)
