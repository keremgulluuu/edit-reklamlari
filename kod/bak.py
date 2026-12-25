# python bak.py <klasor> <cikti> [sutun] [genislik]  -> temas tablosu
import cv2,sys,glob,numpy as np,os
k,o=sys.argv[1:3]; c=int(sys.argv[3]) if len(sys.argv)>3 else 5; w=int(sys.argv[4]) if len(sys.argv)>4 else 640
r=[]
for p in sorted(glob.glob(k+'/*.jpg')):
    x=cv2.imread(p); x=cv2.resize(x,(w,round(x.shape[0]*w/x.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(x,os.path.basename(p)[:5].lstrip('0') or '0',(8,26),0,.8,(0,0,0),4); cv2.putText(x,os.path.basename(p)[:5].lstrip('0') or '0',(8,26),0,.8,(0,255,255),2); r.append(x)
while len(r)%c: r.append(np.zeros_like(r[0]))
cv2.imwrite(o,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]),[1,86])
