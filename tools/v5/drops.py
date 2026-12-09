import librosa, numpy as np, glob
for f in sorted(glob.glob('*.mp3')):
    y,sr=librosa.load(f,sr=22050,mono=True,duration=70)
    hop=256
    rms=librosa.feature.rms(y=y,hop_length=hop)[0]
    t=librosa.frames_to_time(np.arange(len(rms)),sr=sr,hop_length=hop)
    w=int(1.0*sr/hop); sm=np.convolve(rms,np.ones(w)/w,'same')
    hi=np.percentile(sm,95)
    on=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
    cands=[]
    i=int(1.5*sr/hop)
    while i<len(sm)-w and len(cands)<3:
        if sm[i]>0.6*hi and sm[i-w]<0.45*hi:
            # strongest onset within +-0.6s of crossing - w/2
            c=i-w//2; a,b=max(0,c-int(.6*sr/hop)),c+int(.6*sr/hop)
            j=a+np.argmax(on[a:b]); cands.append(round(float(t[j]),2)); i+=int(4*sr/hop)
        i+=1
    tempo,_=librosa.beat.beat_track(y=y,sr=sr)
    print(f[:40], 'tempo',round(float(np.atleast_1d(tempo)[0]),1),'drops',cands)
