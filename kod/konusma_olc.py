# konuşma / (müzik+efekt) farkı, kelime anlarında. python kod/konusma_olc.py f2 "Kendi edit sistemini kur"
import subprocess as S,numpy as np,json,sys
sys.stdout.reconfigure(encoding='utf8'); ad,film=sys.argv[1:3]
al=lambda f:np.frombuffer(S.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-af','highpass=f=200,lowpass=f=5000','-f','f32le','-'],capture_output=True).stdout,np.float32)
v,m=al(f'cikti/voice_{ad}.wav'),al(f'cikti/{film}.mp4'); n=min(len(v),len(m)); v,m=v[:n],m[:n]
W=json.load(open(f'seslendirme/{ad}_kelimeler.json',encoding='utf8')); R=[]
for a,b,w in W:
    i,j=int(a*16000),int(b*16000); x,y=v[i:j],m[i:j]
    if len(x)<800: continue
    k=float(x@y/(x@x)); art=y-k*x; R.append((round(10*np.log10((k*k*(x@x))/(art@art)),1),round(a,1),w,round(20*np.log10(abs(k)),1)))
d=np.array([r[0] for r in R]); print(ad,'konuşma fazlası dB: orta',np.median(d),'en düşük %10',np.percentile(d,10).round(1)); print('zayıf:',sorted(R)[:14])
