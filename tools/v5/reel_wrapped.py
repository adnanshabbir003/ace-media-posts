import cv2, numpy as np, math, sys
from comp import *

AUDIO = '/home/claude/build/music/jonasblakewood-upbeat-electronic-upbeat-electronic-music-573473.mp3'
DROP_TRACK = 14.81
DROP, BEAT = 2.4, 60 / 123.0
A_START = DROP_TRACK - DROP
DUR = 13.8
scene, quad, alpha = load_scene('scene-phone.png')
cards = [cv2.imread(f'card{k}.png') for k in range(6)]
logo = cv2.imread('/home/claude/build/v4/logo.png', cv2.IMREAD_UNCHANGED)
STEP = BEAT * 4
starts = [DROP + i * STEP for i in range(5)]          # card1..card5
OUT = starts[-1] + STEP * 1.6
T1 = text_layer(['Spotify gets millions of people', 'to post its ad. For free.'], 48, 250)
T2 = text_layer(['Coaches: send every client', 'their own "2026 Wrapped"'], 48, 250)
T3 = text_layer(['They share it. Their friends', 'ask who their coach is.'], 48, 250)
punches = [DROP + k * BEAT * 2 for k in range(24)]
ease = lambda x: 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, x)))

def screen_at(t):
    if t < DROP: return cards[0]
    idx = max(i for i, s in enumerate(starts) if t >= s)
    lt = t - starts[idx]
    cur = cards[idx + 1]
    if idx > 0 and lt < 0.16:   # swipe from previous card, on the beat
        k = ease(lt / 0.16); prev = cards[idx]; w = cur.shape[1]; off = int(w * k)
        out = np.zeros_like(cur); out[:, :w - off] = prev[:, off:]; out[:, w - off:] = cur[:, :off]
        return out
    return cur

def frame(t):
    if t >= OUT: return outro(t - OUT, logo)
    f = put_screen(scene, quad, alpha, screen_at(t))
    f = camera(f, t, punches if t >= DROP else [0.0], base=1.12, cy=1000)
    txt = T1 if t < DROP else (T2 if t < starts[3] else T3)
    f = over(f, txt)
    if DROP <= t < DROP + 0.1: f = np.minimum(255, f + 180 * (1 - (t - DROP) / 0.1))
    if OUT - 0.25 < t < OUT: f = f * (1 - (t - (OUT - 0.25)) / 0.25)
    return f

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for ts in sys.argv[1].split(','):
            cv2.imwrite(f'chk_wr_{ts}.jpg', np.clip(frame(float(ts)), 0, 255).astype(np.uint8))
    else:
        print('OUT', OUT, 'starts', starts)
        encode(frame, int(DUR * FPS), 'w1-reel-wrapped-steal-this.mp4', AUDIO, A_START, DUR)
