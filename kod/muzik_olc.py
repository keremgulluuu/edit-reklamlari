# muzik adaylarini hizli olc: tempo, enerji egrisi, sure
import glob,sys,librosa,numpy as np,os
from concurrent.futures import ProcessPoolExecutor
def o(p):
    try:
        d=librosa.get_duration(path=p); y,s=librosa.load(p,sr=11025,mono=True,duration=100)
        t,b=librosa.beat.beat_track(y=y,sr=s); t=float(np.atleast_1d(t)[0]); r=librosa.feature.rms(y=y,hop_length=s*4)[0]; r=20*np.log10(r+1e-5)
        bt=librosa.frames_to_time(b,sr=s); j=np.std(np.diff(bt)) if len(bt)>3 else 9
        on=librosa.onset.onset_strength(y=y,sr=s).mean()
        return f"{os.path.basename(p):14s} {d:5.0f}sn {t:6.1f} bpm sapma {j:.3f} vurus {on:.2f} | "+' '.join(f'{x:.0f}' for x in r[:25])
    except Exception as e: return f'{p} {e}'
if __name__=='__main__':
    F=sorted(sum([glob.glob(g) for g in sys.argv[1:]],[]))
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(o,F): print(r,flush=True)
