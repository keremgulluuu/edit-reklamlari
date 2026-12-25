# El yazisinin murekkep akis haritasi: her piksel icin kalemin oraya varis zamani (0-1), icerlik ve kaplama.
# python yazi_harita.py <ad> <metin> <font> [punto]
import sys,os,json,heapq,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
K=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')); ad,mt,fn=sys.argv[1:4]; P=int(sys.argv[4]) if len(sys.argv)>4 else 520
ft=ImageFont.truetype(f'{K}/varlik/font/{fn}.ttf',P*2); x0,y0,x1,y1=ft.getbbox(mt); PAY=60
im=Image.new('L',(x1-x0+PAY*4,y1-y0+PAY*4)); ImageDraw.Draw(im).text((PAY*2-x0,PAY*2-y0),mt,font=ft,fill=255)
kap=np.array(im.resize((im.width//2,im.height//2),Image.LANCZOS)); kk=cv2.resize(kap,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); M=kk>90
n,lb,st,_=cv2.connectedComponentsWithStats(M.astype(np.uint8),connectivity=8); H,W=M.shape
ic=cv2.distanceTransform(M.astype(np.uint8),cv2.DIST_L2,5)
bil=sorted([i for i in range(1,n) if st[i][4]>30],key=lambda i:-st[i][4]); buyuk=[i for i in bil if st[i][4]>st[bil[0]][4]*.10]; kucuk=[i for i in bil if i not in buyuk]
D=np.full((H,W),np.inf,np.float32); KOM=[(a,b,float(np.hypot(a,b))) for a in(-1,0,1) for b in(-1,0,1) if a or b]
def yay(i,bas):
    x,y,w,hh,_=st[i]; ys,xs=np.where(lb==i)
    # baslangic: sol ustteki uc
    s=np.argmin(xs*1.0+ys*.55); q=[(bas,int(ys[s]),int(xs[s]))]; D[ys[s],xs[s]]=bas; m=lb==i; son=bas
    while q:
        d,a,b=heapq.heappop(q)
        if d>D[a,b]: continue
        son=d; r=1/(.35+.65*min(1,ic[a,b]/8))   # kenar yavas, govde hizli: uc yuvarlak akar
        for u,v,c in KOM:
            A,B=a+u,b+v
            if 0<=A<H and 0<=B<W and m[A,B]:
                e=d+c*r
                if e<D[A,B]: D[A,B]=e; heapq.heappush(q,(e,A,B))
    return son
t=0
for i in sorted(buyuk,key=lambda i:st[i][0]): t=yay(i,t)+20
govde=t
for i in sorted(kucuk,key=lambda i:st[i][0]): t=max(yay(i,t),t)+max(30,govde*.012)
D/=t; D[~np.isfinite(D)]=-1
# maskenin disina en yakin degeri tasi
bos=(D<0).astype(np.uint8); _,L=cv2.distanceTransformWithLabels(bos,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(bos==0); esl=np.zeros(L.max()+1,np.float32); esl[L[ys,xs]]=D[ys,xs]; D=esl[L]
v=np.clip(D*65535,0,65535).astype(np.uint16); o=np.dstack([np.clip(ic/ic.max()*255,0,255).astype(np.uint8),(v&255).astype(np.uint8),(v>>8).astype(np.uint8)])
os.makedirs(K+'/varlik/yazi',exist_ok=True); cv2.imencode('.png',o)[1].tofile(f'{K}/varlik/yazi/{ad}_yol.png'); cv2.imencode('.png',kap)[1].tofile(f'{K}/varlik/yazi/{ad}_kap.png')
nk=[[float((st[i][0]+st[i][2]/2)/W),float((st[i][1]+st[i][3]/2)/H)] for i in sorted(kucuk,key=lambda i:st[i][0])]
json.dump({'w':kap.shape[1],'h':kap.shape[0],'nokta':nk,'govde':float(govde/t)},open(f'{K}/varlik/yazi/{ad}.json','w')); print(ad,kap.shape,'govde',round(govde/t,3),nk)
