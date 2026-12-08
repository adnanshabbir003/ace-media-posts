"""Original, beat-synced music + sound design for Ace Media reels (no samples, no licences)."""
import numpy as np
from scipy.signal import butter, sosfilt, sawtooth
from scipy.io import wavfile

SR = 44100
BPM = 120
BEAT = 60 / BPM          # 0.5 s
EIGHTH = BEAT / 2        # 0.25 s

NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)

# chord progressions (root, quality) - one chord per bar (2 s)
PROGS = [
    [("A", "m"), ("F", "M"), ("C", "M"), ("G", "M")],
    [("D", "m"), ("A#", "M"), ("F", "M"), ("C", "M")],
    [("E", "m"), ("C", "M"), ("G", "M"), ("D", "M")],
    [("F#", "m"), ("D", "M"), ("A", "M"), ("E", "M")],
    [("C", "m"), ("G#", "M"), ("D#", "M"), ("A#", "M")],
]
NAMES = list(NOTE)

def chord_freqs(root, q, octave=3):
    r = NOTE[root]
    ints = [0, 3, 7] if q == "m" else [0, 4, 7]
    out = []
    for i in ints:
        n = r + i
        out.append(hz(NAMES[n % 12], octave + n // 12))
    return out

def env(n, a, d, sr=SR):
    t = np.arange(n) / sr
    e = np.exp(-t / max(d, 1e-4))
    att = int(a * sr)
    if att > 0:
        e[:att] *= np.linspace(0, 1, att)
    return e

def filt(x, kind, f, order=2):
    if isinstance(f, (list, tuple)):
        sos = butter(order, [f[0] / (SR / 2), f[1] / (SR / 2)], btype="band", output="sos")
    else:
        sos = butter(order, f / (SR / 2), btype=kind, output="sos")
    return sosfilt(sos, x)

rng = np.random.default_rng(7)

def kick():
    n = int(0.4 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 35)
    ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * np.exp(-t * 7)
    click = filt(rng.standard_normal(n), "high", 3000) * np.exp(-t * 300) * 0.3
    return np.tanh((k + click) * 1.6) * 0.9

def clap():
    n = int(0.25 * SR); t = np.arange(n) / SR
    noise = filt(rng.standard_normal(n), "band", (900, 3200))
    e = np.zeros(n)
    for off in (0, 0.011, 0.022):
        i = int(off * SR); e[i:] += np.exp(-(t[: n - i]) * 60)
    e += np.exp(-t * 14) * 0.5
    return noise * e * 0.35

def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR); t = np.arange(n) / SR
    return filt(rng.standard_normal(n), "high", 7500) * np.exp(-t * (18 if open_ else 90)) * 0.18

def bass_note(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)
    return np.tanh(s * 1.4) * env(n, 0.004, dur * 0.7) * 0.32

def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):
            s += sawtooth(2 * np.pi * f * 2 ** (det / 12) * t)
    s = filt(s, "low", 1400, 2) / (len(freqs) * 3)
    a = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.2).clip(0, 1)
    return s * a * 0.22

def pluck(f):
    n = int(0.45 * SR); t = np.arange(n) / SR
    s = sawtooth(2 * np.pi * f * t, 0.5) * 0.6 + np.sin(2 * np.pi * f * 2 * t) * 0.4
    s = filt(s, "low", 3500)
    return s * np.exp(-t * 9) * 0.2

def tick():
    n = int(0.06 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90) * 0.08

def whoosh(dur=0.55):
    n = int(dur * SR)
    noise = rng.standard_normal(n)
    out = np.zeros(n); blocks = 22; bl = n // blocks
    for b in range(blocks):
        cut = 400 + 7000 * (b / blocks) ** 2
        seg = filt(noise[b * bl:(b + 1) * bl + 200], "low", cut)[:bl]
        out[b * bl:b * bl + len(seg)] = seg
    shape = np.linspace(0, 1, n) ** 2.2
    return out * shape * 0.28

def impact():
    n = int(0.9 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (40 + 30 * np.exp(-t * 20)) * t) * np.exp(-t * 4.5)
    crack = filt(rng.standard_normal(n), "band", (200, 2500)) * np.exp(-t * 25) * 0.5
    return np.tanh((boom + crack) * 1.3) * 0.55

def place(buf, clip, at):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(clip))
    buf[i:j] += clip[: j - i]

def make_track(scene_durs, line_events, out_wav, seed=0):
    """scene_durs: seconds per scene (multiples of 0.5). line_events: list of (time, is_highlight)."""
    total = sum(scene_durs)
    n = int(total * SR)
    drums = np.zeros(n); music = np.zeros(n); fx = np.zeros(n)
    prog = PROGS[seed % len(PROGS)]
    K, C = kick(), clap()
    beats = int(total / BEAT)
    # drums: intro bar lighter (no kick on first scene's first 2 beats -> lets the hook land)
    for b in range(beats):
        t = b * BEAT
        if t > total - 0.6: break
        place(drums, K, t)
        if b % 4 in (1, 3): place(drums, C, t)
        place(drums, hat(open_=(b % 4 == 3)), t + EIGHTH)
    # bass + pad per bar
    bar = 4 * BEAT
    nb = int(np.ceil(total / bar))
    for i in range(nb):
        root, q = prog[i % len(prog)]
        t0 = i * bar
        fr = chord_freqs(root, q, 3)
        place(music, pad(fr, min(bar, total - t0)), t0)
        bf = hz(root, 1) if NOTE[root] >= 5 else hz(root, 2)
        for e in range(8):
            if t0 + e * EIGHTH < total - 0.6 and e not in (3, 7):
                place(music, bass_note(bf, EIGHTH * 0.95), t0 + e * EIGHTH)
    # sidechain pump on music
    t = np.arange(n) / SR
    pump = 1 - 0.55 * np.exp(-((t % BEAT)) * 10)
    music *= pump
    # scene transitions: whoosh into each cut, impact on each new scene
    starts = np.cumsum([0] + list(scene_durs[:-1]))
    for k, s in enumerate(starts):
        if k > 0:
            w = whoosh(); place(fx, w, max(0, s - len(w) / SR))
        place(fx, impact() * (1.0 if k == 0 else 0.6), s)
    # line pops: pluck in chord on highlights, tick on normal lines
    for (te, hl) in line_events:
        bar_i = int(te // bar)
        root, q = prog[bar_i % len(prog)]
        fr = chord_freqs(root, q, 5)
        place(fx, pluck(fr[(int(te / EIGHTH)) % 3]) if hl else tick(), te + 0.04)
    mix = drums * 0.8 + music * 0.9 + fx * 0.9
    # fade out last 0.8 s
    fo = int(0.8 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.tanh(mix * 1.1)
    mix /= max(1e-6, np.max(np.abs(mix))) / 0.89
    stereo = np.stack([mix, mix], axis=1)
    # tiny stereo width on fx
    wavfile.write(out_wav, SR, (stereo * 32767).astype(np.int16))
    return total
