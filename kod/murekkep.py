# çizgi film karesine düz boya + mürekkep çizgisi. python murekkep.py <gercek klasor> <cizgi klasor> <a> <b>
import sys,cv2,numpy as np; from concurrent.futures import ProcessPoolExecutor
def is_(a):
    g,o,i=a; G=cv2.imread(f'{g}/{i:04d}.jpg'); A=cv2.imread(f'{o}/{i:04d}.jpg'); h,w=A.shape[:2]; A=cv2.addWeighted(A,.75,cv2.convertScaleAbs(G,alpha=1.35,beta=12),.25,0)
    s=cv2.resize(A,(w//2,h//2),interpolation=cv2.INTER_AREA)
    for _ in range(5): s=cv2.bilateralFilter(s,9,28,9)
    hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV).astype(np.float32); v=hsv[...,2]/255; v=np.clip((v-.06)*1.28,0,1)**.86; n=6; k=v*n; b=np.floor(k); t=np.clip((k-b-.5)*5+.5,0,1); v=(b+t)/n; hsv[...,2]=np.clip(v*255,0,255); hsv[...,1]=np.clip(hsv[...,1]*1.45,0,255); s=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR); s=cv2.resize(s,(w,h),interpolation=cv2.INTER_CUBIC)
    y=cv2.GaussianBlur(cv2.bilateralFilter(cv2.cvtColor(G,cv2.COLOR_BGR2GRAY),9,30,9),(0,0),.8).astype(np.float32); d=cv2.GaussianBlur(y,(0,0),1.5)-.985*cv2.GaussianBlur(y,(0,0),3.2); e=np.where(d>-.15,1,1+np.tanh(.75*(d+.15))); e=cv2.GaussianBlur(e.astype(np.float32),(0,0),.9); e=np.clip((e-.25)/.5,0,1)[...,None]
    cv2.imwrite(f'{o}/{i:04d}.jpg',np.clip(s*e+np.array([34,18,26])*(1-e),0,255).astype(np.uint8),[1,93])
if __name__=='__main__':
    g,o,a,b=sys.argv[1:5]
    with ProcessPoolExecutor(4) as x: list(x.map(is_,[(g,o,i) for i in range(int(a),int(b)+1)]))
