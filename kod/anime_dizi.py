# kare dizisi -> cizgi film kareleri. python anime_dizi.py <repo> <agirlik> <giris klasoru> <cikis klasoru>
import sys,cv2,torch,numpy as np,glob,os
repo,ag,g,o=sys.argv[1:5]; sys.path.insert(0,repo); from model import Generator
net=Generator(); net.load_state_dict(torch.load(f'{repo}/weights/{ag}.pt',map_location='cpu',weights_only=True)); net=net.cuda().half().eval(); os.makedirs(o,exist_ok=True)
for p in sorted(glob.glob(g+'/*.jpg')):
    f=cv2.imread(p); h,w=f.shape[:2]; f=cv2.convertScaleAbs(f,alpha=1.25,beta=14); f=cv2.bilateralFilter(cv2.resize(f,(w//32*32,h//32*32)),7,22,7)
    t=torch.from_numpy(f[...,::-1].copy()).cuda().half().permute(2,0,1)[None]/127.5-1
    with torch.no_grad(): y=net(t).clamp(-1,1)[0].permute(1,2,0).float().cpu().numpy()
    y=((y+1)*127.5)[...,::-1].astype(np.uint8); cv2.imwrite(f'{o}/{os.path.basename(p)}',cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC),[1,93])
print(len(glob.glob(o+'/*.jpg')))
