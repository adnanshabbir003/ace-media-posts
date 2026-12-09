import librosa, numpy as np, sys, glob, json
out={}
for f in sorted(glob.glob('*.mp3')):
    y,sr=librosa.load(f,sr=22050,mono=True)
    dur=len(y)/sr
    tempo,beats=librosa.beat.beat_track(y=y,sr=sr)
    bt=librosa.frames_to_time(beats,sr=sr)
    rms=librosa.feature.rms(y=y,hop_length=512)[0]; t=librosa.frames_to_time(np.arange(len(rms)),sr=sr,hop_length=512)
    # loudness per 0.5s
    win=int(0.5*sr/512); sm=np.convolve(rms,np.ones(win)/win,'same')
    # drop candidates: biggest jump in smoothed energy (after >=2s) within first 60s
    d=np.diff(sm, n=win)
    lim=min(len(d), int(60*sr/512))
    idx=np.argsort(d[int(2*sr/512):lim])[::-1][:3]+int(2*sr/512)
    drops=sorted(set(round(float(t[i+win]),2) for i in idx))
    # snap drops to nearest beat
    snap=[float(bt[np.argmin(abs(bt-x))]) for x in drops]
    prof=[round(float(sm[int(s*sr/512)]),3) for s in np.arange(0,min(dur,40),2)]
    out[f]=dict(dur=round(dur,1),tempo=float(np.atleast_1d(tempo)[0]),drops=[round(x,2) for x in snap],energy_2s=prof)
    print(f, out[f])
json.dump(out,open('analysis.json','w'),indent=1)
