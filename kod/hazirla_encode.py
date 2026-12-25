# Klipleri sayfanin okuyacagi kare dizilerine ve kucuk hareketli tablolara (sprite) cevirir.
# python hazirla_encode.py <is adi> ...   (isler: anti raw havalan tek ilk stok tosbik sprite bulut)
import cv2,os,sys,numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(3)
K=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')).replace('\\','/'); CE=os.path.abspath(K+'/..').replace('\\','/'); D=K+'/varlik/dizi'
A=K+'/varlik/anti'; HV=CE+'/Onmoon Motion Klonu/cikti/Havalan 2K60.mp4'; TK=CE+'/Tek Uygulama 30sn/cikti/Tek Uygulama 30sn.mp4'; KL=CE+'/Tek Uygulama 30sn/kaynak/klip'; IL=CE+'/Final Videolar/ilk-insanlar-30sn.mp4'; TB=K+'/varlik/tosbik'
def kirp(x,w,h):
    H,W=x.shape[:2]; k=max(w/W,h/H); x=cv2.resize(x,(max(w,int(round(W*k))),max(h,int(round(H*k)))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); a=(x.shape[0]-h)//2; b=(x.shape[1]-w)//2; return x[a:a+h,b:b+w]
def oku(p,bas,son,adim=1):                     # kare numarasiyla, geri sarmadan
    c=cv2.VideoCapture(p); i=0
    if bas>400: c.set(cv2.CAP_PROP_POS_FRAMES,bas); i=bas
    while i<son:
        if i<bas or (i-bas)%adim:
            if not c.grab(): return
        else:
            ok,x=c.read()
            if not ok: return
            yield i,x
        i+=1
def dizi(ad,p,bas,son,w,h,adim=1,q=88):
    o=f'{D}/{ad}'; os.makedirs(o,exist_ok=True); n=0
    for i,x in oku(p,bas,son,adim): cv2.imwrite(f'{o}/{n:04d}.jpg',kirp(x,w,h),[1,q]); n+=1
    print(ad,n,flush=True); return n
def sprite(ad,p,bas,w,h,n=24,adim=2,kol=6,q=84):  # n kare tek resimde
    L=[]
    for i,x in oku(p,bas,bas+n*adim,adim): L.append(kirp(x,w,h))
    while len(L)<n: L.append(L[-1])
    s=np.vstack([np.hstack(L[r:r+kol]) for r in range(0,n,kol)]); os.makedirs(D+'/s',exist_ok=True); cv2.imwrite(f'{D}/s/{ad}.jpg',s,[1,q])
def anti():
    # oyuncu kesimi: F = kare - (1-a)*duvar  (webp, saydam)
    B=np.load(A+'/duvar.npy',mmap_mode='r'); S=[(285,411),(549,642),(936,1123)]; W,H=720,1280
    c,a=cv2.VideoCapture(A+'/ham.mp4'),cv2.VideoCapture(A+'/alfa.mkv'); os.makedirs(D+'/oyuncu',exist_ok=True)
    def yaz(i,f,al):
        al=al[...,0].astype(np.float32)/255; Bf=cv2.resize(B[i].astype(np.float32),(1080,1920)); F=np.clip(f.astype(np.float32)-(1-al)[...,None]*Bf,0,255)*np.float32([1.05,1.,.975])
        F=np.clip(F/np.maximum(al,.02)[...,None],0,255); x=np.dstack([F,al*255]).astype(np.uint8); cv2.imwrite(f'{D}/oyuncu/{i:04d}.webp',cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,90])
    with ThreadPoolExecutor(4) as ex:
        J=[]
        for i in range(1123):
            if any(p<=i<q for p,q in S):
                f=c.read()[1]; al=a.read()[1]; J.append(ex.submit(yaz,i,f,al))
                if len(J)>12: J.pop(0).result()
            else: c.grab(); a.grab()
        [j.result() for j in J]
    print('oyuncu tamam',flush=True)
def raw():
    for ad,p in(('ham',A+'/ham.mp4'),('teslim',A+'/teslim.mp4')):
        os.makedirs(f'{D}/{ad}',exist_ok=True); c=cv2.VideoCapture(p); S=[(215,411),(549,642),(936,1123)]
        for i in range(1123):
            if any(q<=i<r for q,r in S): cv2.imwrite(f'{D}/{ad}/{i:04d}.jpg',cv2.resize(c.read()[1],(720,1280),interpolation=cv2.INTER_AREA),[1,90])
            else: c.grab()
        print(ad,flush=True)
    for e in 'e1 e2 e3 e6 e8 e9 e12 e13 e14 e16 e17 e18'.split(): dizi(e,f'{A}/{e}.mp4',0,90,478,850); sprite('f_'+e,f'{A}/{e}.mp4',0,216,384,20,3,5)
def havalan():
    for ad,a,b in(('hv_balon',120,266),('hv_logo',728,900),('hv_panel',1392,1550),('hv_kule',1556,1756),('hv_onay',1820,1930),('hv_kart',2960,3140),('hv_telefon',3150,3296),('hv_kasa',3440,3600),('hv_kure',3958,4090),('hv_son',4330,4480)): dizi(ad,HV,a,b,1280,720,2); sprite('s'+ad,HV,a,320,180,24,5)
def tek():
    dizi('tk_hareket',TK,int(14.95*60),int(18.0*60),1600,900,1)
    for ad,s in(('tk_top',16.2),):   # otekilerde Claude ve Adobe simgesi var, kullanilmaz
        sprite('s'+ad,TK,int(s*60),320,180,24,3)
def ilk():
    dizi('ilk_av',IL,int(23.0*24),int(25.0*24),1280,720); dizi('ilk_ev',IL,0,60,1280,720); dizi('ilk_kis',IL,int(15.2*24),int(17.2*24),1280,720)
    for i,s in enumerate((.5,3.3,11.2,15.4,23.1,25.4,27.4)): sprite(f'silk{i}',IL,int(s*24),320,180,24,1)
def stok():
    for ad,k,s,n,ad2 in(('st_kahve','41859',1.5,60,1),('st_araba','35540',1.0,60,1),('st_basket','744',.6,60,1),('st_ates','49231',.5,60,1),('st_konser','48504',1,60,1),('st_dans','452',1,72,1),('st_konus','41272',3,150,1)):
        p=f'{KL}/{k}.mp4'; f=cv2.VideoCapture(p).get(5); dizi(ad,p,int(s*f),int(s*f)+n,1280,720,ad2)
    for k in '41859 35540 744 49231 48504 452 43108 12976 39186 36814 45229 44974 33906 7353 15919 45868'.split():
        p=f'{KL}/{k}.mp4'; f=cv2.VideoCapture(p).get(5); sprite('k'+k,p,int(1.5*f),320,180,24,2)
TO={'DfJx3e7Ig6f':3.9,'DfwvXx7RT-i':3.9,'DfPlYdLIp0N':3.4,'Dfp6EQ6AwDR':3.1,'Dfz2lZLR6-1':2.9,'DfMWRf0IMT1':3.9,'Df38eCdItvk':.7,'Dfj3I9pImQZ':3.0,'DfkSkdiIQcB':3.9,'DfZApbfoI1X':3.9,'DgCt2meo8hp':.4,'DftrRx-IhZ5':2.6}
def tosbik():
    for k,s in TO.items():
        p=f'{TB}/{k}.mp4'; sprite('t_'+k,p,int(s*60),216,384,24,5)
        if k in('DfJx3e7Ig6f','DfwvXx7RT-i','DfPlYdLIp0N','Df38eCdItvk','DgCt2meo8hp','Dfp6EQ6AwDR'): dizi('t_'+k,p,int((.0 if k=='Df38eCdItvk' else s)*60),int(s*60)+240,720,1280,2)
def bulut():
    o=D+'/bulut'; os.makedirs(o,exist_ok=True); s=CE+'/Onmoon Motion Klonu/cikti/plaka/s23_3840'
    F=sorted(os.listdir(s))
    def y(z): i,f=z; cv2.imwrite(f'{o}/{i:04d}.jpg',cv2.resize(cv2.imread(s+'/'+f),(2560,1440),interpolation=cv2.INTER_AREA),[1,88])
    with ThreadPoolExecutor(4) as ex: list(ex.map(y,enumerate(F)))
    print('bulut',len(F),flush=True)
if __name__=='__main__':
    for x in sys.argv[1:]: globals()[x]()
