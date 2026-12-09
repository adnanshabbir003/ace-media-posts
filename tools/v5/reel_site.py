import cv2, numpy as np, math, sys
from comp import *

AUDIO = '/home/claude/build/music/solarflex-phonk-577924.mp3'
A_START, DROP, BEAT = 6.6, 2.2, 60 / 99.4
DUR = 14.0
scene, quad, alpha = load_scene('scene-laptop.png')
before = cv2.imread('before_full.png'); after = cv2.imread('after_full.png')
logo = cv2.imread('/home/claude/build/v4/logo.png', cv2.IMREAD_UNCHANGED)
VW, VH = 1440, 900
punches = [DROP + k * BEAT * 2 for k in range(12)]
hook = text_layer(['Client: "make my website', 'look expensive"'], 52, 290)
me = text_layer(['Client: "make my website', 'look expensive"', 'Me:'], 52, 290)
note = small_text('Concept redesign  ·  fictional brand', 580, 26, (220, 220, 220))
OUT = 12.6
ease = lambda x: 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, x)))

def view(img, y, zoom=1.0):
    y = int(max(0, min(img.shape[0] - VH, y)))
    v = img[y:y + VH]
    if zoom != 1.0:
        h2, w2 = int(VH / zoom), int(VW / zoom); oy, ox = (VH - h2) // 2, (VW - w2) // 2
        v = cv2.resize(v[oy:oy + h2, ox:ox + w2], (VW, VH))
    return v

def frame(t):
    if t >= OUT:
        f = outro(t - OUT, logo)
        return f
    if t < DROP:
        content = view(before, 160 * ease(t / DROP))
        # jittery "slow website" feel: small stutter
        f = put_screen(scene, quad, alpha, content)
        f = camera(f, t, [0.0], base=1.2, cy=1215)
        f = over(f, hook)
    else:
        lt = t - DROP
        y = (after.shape[0] - VH) * ease((lt - 2.4) / 5.6)
        z = 1.0 + 0.03 * (1 - ease(lt / 2.4))
        f = put_screen(scene, quad, alpha, view(after, y, z))
        f = camera(f, t, punches, base=1.2, cy=1215)
        f = over(f, me)
        if lt > 7.5: f = over(f, note, min(1, (lt - 7.5) / 0.4))
        if lt < 0.12: f = f * (1 - lt / 0.12) + 255 * (lt / 0.12) * 0 + (255 - f) * 0  # placeholder
        if lt < 0.1: f = np.minimum(255, f + 180 * (1 - lt / 0.1))  # white flash on the drop
    if OUT - 0.25 < t < OUT: f = f * (1 - (t - (OUT - 0.25)) / 0.25)
    return f

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1].split(','):
            cv2.imwrite(f'chk_site_{ts}.jpg', np.clip(frame(float(ts)), 0, 255).astype(np.uint8))
    else:
        encode(frame, int(DUR * FPS), 'w1-reel-website-glowup.mp4', AUDIO, A_START, DUR)
