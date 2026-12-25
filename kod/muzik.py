# Müziği filmin ölçülerine göre kurar (Mixkit Stock Music Free License: 33 ve 617). python muzik.py -> cikti/muzik_f1.wav, muzik_f2.wav
import soundfile as sf,numpy as np,os
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000; K='../Onmoon Motion Klonu/varlik/muzik/'; os.makedirs('cikti',exist_ok=True)
def oku(ad,bpm,hedef,b0):
    x,sr=sf.read(K+ad+'.mp3',dtype='float32'); x=resample_poly(x,160,147,axis=0) if sr==44100 else x      # 48 kHz
    try: import soxr; y=soxr.resample(x,SR*hedef and SR,SR*bpm/hedef,quality='VHQ')
    except ImportError:
        X=resample_poly(x,4,1,axis=0); t=np.arange(int(len(x)*bpm/hedef))*(hedef/bpm)*4; i=np.minimum(t.astype(int),len(X)-2); f=(t-i)[:,None].astype('float32'); y=X[i]*(1-f)+X[i+1]*f
    return y[int(b0*bpm/hedef*SR):].astype('float64')
def oran(x,hedef,bpm): return x
def rev(seg,sn=2.2,gen=.5):
    r=np.random.default_rng(3); n=int(sn*SR); ir=r.standard_normal((n,2))*np.exp(-np.arange(n)/SR*3.1)[:,None]; sos=butter(2,[180,5200],'band',fs=SR,output='sos'); ir=sosfilt(sos,ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); return np.stack([fftconvolve(seg[:,c],ir[:,c]) for c in(0,1)],1)*gen
def yaz(o,ad): o=o*.89/np.abs(o).max(); sf.write(f'cikti/{ad}.wav',o.astype('f4'),SR,subtype='FLOAT'); print(ad,len(o)/SR)
F=SR/60
# --- film 1: 120 BPM, ölçü 120 kare; parça baştan sona aynı sırayla
def hiz(ad,bpm,hedef,b0):
    x,sr=sf.read(K+ad+'.mp3',dtype='float64'); k=bpm/hedef                                   # yeni süre = eski * k
    n=int(len(x)/sr*k*SR); X=resample_poly(x,4,1,axis=0); t=(np.arange(n)/SR/k)*sr*4; i=np.minimum(t.astype(int),len(X)-3); f=(t-i)[:,None]; y=X[i]*(1-f)+X[i+1]*f; return y[int(b0*k*SR):]
a=hiz('33',121.004,120,.008); N=int(5700*F); a=a[:N]; a=np.pad(a,((0,N-len(a)),(0,0))); s=int(5520*F); yaz(a,'muzik_f1')
# --- film 2: 128,571 BPM, ölçü 112 kare. film ölçüsü -> parça ölçüsü
b=hiz('617',128.004,128.5714,.019); B=112*F; N=int(4032*F); o=np.zeros((N+SR*4,2)); x=int(.008*SR)
def koy(fb,pb,n,isl=None):
    s=b[int(round(pb*B))-x:int(round((pb+n)*B))+x].copy(); 
    if isl: s=isl(s)
    g=np.ones(len(s)); r=np.sin(np.linspace(0,np.pi/2,2*x)); g[:2*x]=r; g[-2*x:]=r[::-1]; k=int(round(fb*B))-x
    if k<0: s=s[-k:]; g=g[-k:]; g[:]=np.where(np.arange(len(g))<2,g,g); k=0
    o[k:k+len(s)]+=s*g[:,None]
def gece(s):                                                                                  # iki ölçü boyunca boğuk, son vuruşlarda açılır
    n=len(s); lo=sosfilt(butter(4,420,'low',fs=SR,output='sos'),s,axis=0); mid=sosfilt(butter(2,1700,'low',fs=SR,output='sos'),s,axis=0); u=np.arange(n)/n; a=np.clip((u-.55)/.3,0,1)[:,None]; c=np.clip((u-.86)/.14,0,1)[:,None]**2; return (lo*(1-a)+mid*a)*(1-c)*1.05+s*c*.9
koy(0,3,4); koy(4,25,2,gece); koy(6,27,29)
son=int(35*B); v=o[son:son+int(28*F)].copy(); g=np.ones(len(o)); m=int(24*F); g[son+int(20*F):son+int(20*F)+m]=np.cos(np.linspace(0,np.pi/2,m)); g[son+int(20*F)+m:]=0; o*=g[:,None]
# son vuruş çınlayarak biter
o[son:son+int(20*F)]+=0; vv=b[int(round(56*B)):int(round(56*B))+int(28*F)].copy(); vv*=np.concatenate([np.ones(int(20*F)),np.cos(np.linspace(0,np.pi/2,len(vv)-int(20*F)))])[:,None]; o[son:son+len(vv)]=vv; t=rev(vv,2.4,.55); m=min(len(t),len(o)-son); o[son:son+m]+=t[:m]
o=o[:N]; k=int(.5*SR); o[-k:]*=np.cos(np.linspace(0,np.pi/2,k))[:,None]
def can(x,f0,dB,Q):                                                                            # çan EQ: orta tizleri yumuşatır, efektlere yer açar
    A=10**(dB/40); w=2*np.pi*f0/SR; al=np.sin(w)/(2*Q); c=np.cos(w); return sosfilt(np.array([[1+al*A,-2*c,1-al*A,1+al/A,-2*c,1-al/A]])/(1+al/A),x,axis=0)
yaz(can(o,1800,-5,.7),'muzik_f2')
