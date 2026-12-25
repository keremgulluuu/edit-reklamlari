# kesin tempo + ilk vurus + 4 vurusluk enerji: python tempo.py dosya...
import sys,librosa,numpy as np
for p in sys.argv[1:]:
    y,s=librosa.load(p,sr=22050,mono=True); h=256; on=librosa.onset.onset_strength(y=y,sr=s,hop_length=h); fr=s/h; n=len(on); t=np.arange(n)/fr; best=(0,)
    for b in np.arange(95,150,.05):
        v=np.abs(np.sum(on*np.exp(-2j*np.pi*t*b/60))); 
        if v>best[0]: best=(v,b)
    b=best[1]; B=np.arange(b-.1,b+.1,.004); V=[np.sum(on*np.exp(-2j*np.pi*t*x/60)) for x in B]; i=int(np.argmax(np.abs(V))); b=B[i]; faz=(np.angle(V[i])/(2*np.pi)*-1)%1*60/b if 0 else (-np.angle(V[i])/(2*np.pi))%1*60/b
    r=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; rt=np.arange(len(r))*1024/s; bar=240/b; E=[20*np.log10(r[(rt>=faz+k*bar)&(rt<faz+(k+1)*bar)].mean()+1e-5) for k in range(int((len(y)/s-faz)/bar))]
    print(p.split('/')[-1],f'{len(y)/s:.1f}sn bpm {b:.3f} guc {abs(V[i])/on.sum():.3f} ilk vurus {faz:.3f}'); print('  olcu dB:',' '.join(f'{x:.0f}' for x in E))
