# gercek cekim -> cizgi film karesi (animegan2-pytorch, MIT). python anime.py <repo> <agirlik> <klip> <bas sn> <kare> <cikti> [genislik] [adim]
import sys,cv2,torch,numpy as np,os
repo,ag,klip,bas,n,out=sys.argv[1:7]; gw=int(sys.argv[7]) if len(sys.argv)>7 else 1280; adim=int(sys.argv[8]) if len(sys.argv)>8 else 1
sys.path.insert(0,repo); from model import Generator
net=Generator(); net.load_state_dict(torch.load(f'{repo}/weights/{ag}.pt',map_location='cpu',weights_only=True)); net=net.cuda().half().eval()
c=cv2.VideoCapture(klip); fps=c.get(5); c.set(cv2.CAP_PROP_POS_MSEC,float(bas)*1000); os.makedirs(out,exist_ok=True); son=None
for i in range(int(n)):
    ok,f=c.read()
    if not ok: break
    if i%adim: continue
    h,w=f.shape[:2]; gh=int(round(gw*9/16)); k=max(gw/w,gh/h); f=cv2.resize(f,(int(np.ceil(w*k)),int(np.ceil(h*k))),interpolation=cv2.INTER_AREA); y=(f.shape[0]-gh)//2; x=(f.shape[1]-gw)//2; f=f[y:y+gh,x:x+gw]
    gh32=gh//32*32; g=cv2.resize(f,(gw//32*32,gh32),interpolation=cv2.INTER_AREA); g=cv2.bilateralFilter(g,7,22,7)
    t=torch.from_numpy(g[...,::-1].copy()).cuda().half().permute(2,0,1)[None]/127.5-1
    with torch.no_grad(): o=net(t).clamp(-1,1)[0].permute(1,2,0).float().cpu().numpy()
    o=((o+1)*127.5)[...,::-1].astype(np.uint8); o=cv2.resize(o,(gw,gh),interpolation=cv2.INTER_CUBIC)
    j=i//adim; cv2.imwrite(f'{out}/a{j:04d}.jpg',o,[1,93]); cv2.imwrite(f'{out}/g{j:04d}.jpg',f,[1,92])
print(out,j+1,'fps',fps)
