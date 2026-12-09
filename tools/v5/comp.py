"""Composite screen content onto a green-screen scene with handheld drift, beat punches, IG-style text, and a logo outro."""
import cv2, numpy as np, subprocess, json, sys, math
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FONT_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'

def load_scene(path):
    im = cv2.imread(path); im = cv2.resize(im, (1087, 1920)); im = im[:, 3:1083].copy()
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (40, 110, 110), (85, 255, 255))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea); hull = cv2.convexHull(c)
    for eps in [0.01, 0.02, 0.03, 0.05]:
        ap = cv2.approxPolyDP(hull, eps * cv2.arcLength(hull, True), True)
        if len(ap) == 4: break
    pts = ap.reshape(-1, 2).astype(np.float32)
    s = pts.sum(1); d = np.diff(pts, axis=1).ravel()
    quad = np.array([pts[np.argmin(s)], pts[np.argmin(d)], pts[np.argmax(s)], pts[np.argmax(d)]], np.float32)  # TL TR BR BL
    # soft alpha from the green itself (fill holes), grown 2px to kill green fringe
    alpha = np.zeros(m.shape, np.uint8); cv2.drawContours(alpha, [c], -1, 255, -1)
    alpha = cv2.dilate(alpha, np.ones((5, 5), np.uint8)); alpha = cv2.GaussianBlur(alpha, (5, 5), 0).astype(np.float32) / 255
    return im, quad, alpha

def put_screen(scene, quad, alpha, content):
    h, w = content.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    M = cv2.getPerspectiveTransform(src, quad)
    warped = cv2.warpPerspective(content, M, (W, H), flags=cv2.INTER_AREA)
    # subtle screen glare: diagonal gradient
    out = scene.astype(np.float32) * (1 - alpha[..., None]) + warped.astype(np.float32) * alpha[..., None]
    return out

def camera(frame, t, punches, drift=1.0, base=1.045, cy=None):
    s = base + sum(0.022 * math.exp(-(t - p) * 9) for p in punches if 0 <= t - p < 0.6)
    ang = drift * 0.35 * math.sin(t * 0.9) ; tx = drift * 7 * math.sin(t * 0.7 + 1); ty = drift * 6 * math.sin(t * 1.1)
    cy = H * 0.55 if cy is None else cy
    M = cv2.getRotationMatrix2D((W / 2, cy), ang, s); M[1, 2] += (H * 0.55 - cy) * 0; M[0, 2] += tx; M[1, 2] += ty
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

_cache = {}
def text_layer(lines, size=50, y=300):
    key = (tuple(lines), size, y)
    if key in _cache: return _cache[key]
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, size)
    pad, gap = 22, 0; cy = y
    for ln in lines:
        bb = dr.textbbox((0, 0), ln, font=f); tw, th = bb[2] - bb[0], size * 1.18
        x0 = (W - tw) / 2 - pad; x1 = (W + tw) / 2 + pad
        dr.rounded_rectangle([x0, cy, x1, cy + th + pad * 0.9], radius=18, fill=(255, 255, 255, 255))
        dr.text(((W - tw) / 2, cy + pad * 0.35 - bb[1] + 4), ln, font=f, fill=(0, 0, 0, 255))
        cy += th + pad * 0.9 - 2
    arr = np.array(img).astype(np.float32); _cache[key] = arr
    return arr

def small_text(txt, y, size=26, color=(235, 235, 235)):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(img); f = ImageFont.truetype(FONT, size)
    bb = dr.textbbox((0, 0), txt, font=f); dr.text(((W - (bb[2] - bb[0])) / 2, y), txt, font=f, fill=color + (230,))
    return np.array(img).astype(np.float32)

def over(frame, layer, a=1.0):
    al = layer[..., 3:4] / 255 * a
    rgb = layer[..., :3][..., ::-1]
    return frame * (1 - al) + rgb * al

def outro(t, logo, tag='@acemmagency'):
    """black card with logo + handle, t from 0"""
    f = np.zeros((H, W, 3), np.float32)
    k = min(1, t / 0.35)
    lh, lw = logo.shape[:2]; sc = 0.9 + 0.1 * (1 - (1 - k) ** 3)
    L = cv2.resize(logo, (int(lw * sc), int(lh * sc)), interpolation=cv2.INTER_AREA)
    y0 = int(H * 0.46 - L.shape[0] / 2); x0 = (W - L.shape[1]) // 2
    a = L[..., 3:4].astype(np.float32) / 255 * k
    f[y0:y0 + L.shape[0], x0:x0 + L.shape[1]] = f[y0:y0 + L.shape[0], x0:x0 + L.shape[1]] * (1 - a) + L[..., :3].astype(np.float32) * a
    f = over(f, small_text(tag, int(H * 0.46 + 90), 30, (170, 180, 210)), k)
    return f

def encode(frames_fn, n, out, audio, a_start, dur):
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-ss', str(a_start), '-t', str(dur), '-i', audio,
                           '-filter_complex', f'[1:a]afade=t=in:d=0.05,afade=t=out:st={dur-1.0}:d=1.0,loudnorm=I=-14:TP=-1[a]',
                           '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(n):
        fr = frames_fn(i / FPS)
        ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
