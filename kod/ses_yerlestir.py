# Seslendirme cümlelerini filmdeki anlarına yerleştirir: (kaynak baş, kaynak son, filmde baş) -> cikti/voice_f1.wav
import numpy as np,subprocess as S,sys,json
SR=48000
F1=[(.06,.97,.30),(.97,2.52,1.95),(2.52,4.45,3.62),(4.45,6.50,6.10),(6.50,9.98,8.72),(9.98,11.14,12.08),(11.14,12.10,13.08),(12.10,12.98,14.02),(12.98,14.12,14.72),
(14.12,15.03,16.22),(15.03,16.10,17.30),(16.10,17.32,18.88),(17.32,21.08,20.38),(21.08,22.55,24.12),(22.55,24.62,25.66),(24.62,26.72,28.02),(26.72,28.04,30.08),(28.04,29.42,31.42),
(29.42,31.28,33.12),(31.28,33.72,34.98),(33.72,36.76,38.40),(36.76,37.88,41.80),(37.88,39.70,44.05),(39.70,40.93,46.05),(40.93,42.03,47.36),(42.03,43.35,48.52),
(43.35,45.16,50.06),(45.16,46.75,52.08),(46.75,48.26,54.05),(48.26,49.62,55.74),(49.62,50.56,57.22),(50.56,51.78,58.22),(51.78,54.08,60.12),(54.08,55.46,62.44),(55.46,56.36,64.15),(56.36,59.12,65.15),
(59.12,60.72,68.10),(60.72,62.62,69.74),(62.62,66.16,71.88),(66.16,67.12,76.10),(67.12,68.38,77.16),(68.38,69.52,78.50),(69.52,70.55,79.72),(70.55,71.58,80.80),(71.58,72.72,81.98),(72.72,73.46,83.14),
(73.46,75.14,84.40),(75.14,76.10,86.20),(76.10,77.97,87.95),(77.97,82.52,90.16)]
F2=[(.05,1.47,.08),(1.77,3.28,1.92),(3.28,4.87,3.76),(4.87,6.60,5.58),(6.60,9.27,7.66),(9.27,10.44,10.26),(10.44,11.06,11.20),(11.06,12.87,11.82),(12.87,14.36,13.44),(14.36,17.09,15.12),
(17.09,17.70,18.72),(17.70,18.85,19.32),(18.85,19.81,20.86),(19.81,21.80,22.24),(21.80,24.80,24.24),(24.80,25.35,28.06),(25.35,26.75,28.58),(26.75,32.20,29.86),(32.20,33.97,35.60),(33.97,35.70,37.42),
(35.70,37.48,39.56),(37.48,39.63,41.52),(39.63,42.20,44.14),(42.20,43.96,46.74),(43.96,45.19,48.44),(45.19,46.88,49.80),(46.88,48.24,51.74),(48.24,50.60,53.08),(50.60,51.91,56.28),(51.91,52.88,57.72),(52.88,54.89,59.00),(54.89,59.32,61.76)]
def yap(ad,SG,sure):
    x=np.frombuffer(S.run(['ffmpeg','-v','error','-i',f'seslendirme/ham/{ad}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    o=np.zeros(int(sure*SR),np.float32); son=0; n=int(.006*SR); W=json.load(open(f'seslendirme/ham/{ad}.json',encoding='utf8')); cik=[]
    for k,(a,b,t) in enumerate(SG):
        # kesimi en yakın sessiz noktaya çek (+-60 ms)
        def sus(p):
            i0=max(0,int((p-.06)*SR)); s=x[i0:int((p+.06)*SR)]
            if len(s)<960: return int(p*SR)
            e=np.convolve(s*s,np.ones(480)/480,'same'); return i0+int(e[240:-240].argmin())+240
        i=max(0,sus(a)) if a>.1 else int(a*SR); j=min(len(x),sus(b)) if b<len(x)/SR-.1 else len(x)
        s=x[i:j].copy(); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); p=int(t*SR)
        yer=np.sqrt((x[max(0,i-120):i+120]**2).mean()); 
        if yer>.012: print('  kesim sessiz değil',ad,round(i/SR,2),round(float(yer),3))
        if p<son: t=son/SR; p=son
        o[p:p+len(s)]+=s[:len(o)-p]; son=p+len(s)
        for w in W:
            m=(w[0]+w[1])/2
            if i/SR<=m<j/SR: cik.append((round(w[0]-i/SR+t,2),round(w[1]-i/SR+t,2),w[2]))
    r=S.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=1,loudnorm=I=-16:TP=-3:LRA=7:linear=true,aresample=48000','-c:a','pcm_s24le',f'cikti/voice_{ad}.wav'],input=o.tobytes()); assert not r.returncode
    json.dump(cik,open(f'seslendirme/{ad}_kelimeler.json','w',encoding='utf8'),ensure_ascii=False); print(ad,len(cik),'/',len(W),'kelime'); print(' '.join(f'{a}|{w}' for a,_,w in cik))
sys.stdout.reconfigure(encoding='utf8'); yap('f1',F1,95.0); yap('f2',F2,67.2)

H={'f1':dict(iyi=.3,fiyata=2.45,**{'yapabilirim.':2.77,'Dikey':8.95,'motion':9.6,'animasyon,':10.45,'gitti.':14.85,'reklam':26.07,'kokusu':33.3,'araban':34.9,'maçın':36.2,'Logon,':38.4,'hepsi':41.8,'Karikatür':44.1,'kasa':74.1,'fiyatı?':76.5,'Yani':82.1,'gerisi':88.3,"WhatsApp'tan":90.3}),
'f2':{'üstüne':1.9,'beğenmezsen':3.8,'Artık':10.4,'tarzını':15.2,'Sessizlikler':21.2,'altyazım':22.5,'görüntüler':24.4,'müzik':26.3,'enerjisi':31.3,'sade':32.7,'çizgi':34.1,'kendi':41.5,'iyi,':44.8,'tam':45.3,'YouTube':49.9,'ajansın':51.3,'Dinlerim,':52.9,'kurarım,':53.6,'kullanmayı':54.3,"WhatsApp'tan":61.8}}
for ad in H:
    W=json.load(open(f'seslendirme/{ad}_kelimeler.json',encoding='utf8'))
    for w,h in H[ad].items():
        a=min((x[0] for x in W if x[2]==w),key=lambda v:abs(v-h)); print(ad,w,round(a-h,2),'<<<' if abs(a-h)>.5 else '')
