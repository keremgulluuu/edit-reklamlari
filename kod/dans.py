# AnimatedDrawings (facebookresearch, MIT) ile cizimi hareketlendir; saydam webp kareleri yazar.
# python dans.py <repo> <karakter klasoru oneki> <hareket> <retarget> <bas> <son> <cikti> [adim]
import sys,os,yaml,numpy as np
from PIL import Image
repo,kar,har,ret,bas,son,out=sys.argv[1:8]; adim=int(sys.argv[8]) if len(sys.argv)>8 else 1; bas,son=int(bas),int(son)
sys.path.insert(0,repo); os.chdir(repo)
from animated_drawings import render
import animated_drawings.controller.video_render_controller as V
os.makedirs(out,exist_ok=True)
class Yaz(V.VideoWriter):
    v=0
    def __init__(s,*a): s.i=0
    def process_frame(s,f):
        i=s.i-bas; s.i+=1
        if i<0 or i%adim: return
        j=i//adim
        if (j//3)%3!=Yaz.v: return          # cizgi titresimi: uc cizim donusumlu
        f=f.copy(); a=f[...,3:].astype(np.float32); Image.fromarray(np.dstack([f[...,2],f[...,1],f[...,0],f[...,3]])).save(f'{out}/{j:04d}.webp',quality=88,method=4)
    def cleanup(s): pass
V.VideoWriter.create_video_writer=staticmethod(lambda c:Yaz(c))
for v in range(3):
    Yaz.v=v; m=yaml.safe_load(open(f'{repo}/examples/config/motion/{har}.yaml')); m['start_frame_idx']=0; m['end_frame_idx']=min(m.get('end_frame_idx') or son,son); m['filepath']=f"{repo}/{m['filepath']}" if not os.path.isabs(m['filepath']) else m['filepath']; mp=f'{out}/_m.yaml'; yaml.safe_dump(m,open(mp,'w'))
    c={'scene':{'ANIMATED_CHARACTERS':[{'character_cfg':f'{kar}_{v}/char_cfg.yaml','motion_cfg':mp,'retarget_cfg':f'{repo}/examples/config/retarget/{ret}.yaml'}]},'view':{'WINDOW_DIMENSIONS':[1000,1000],'CLEAR_COLOR':[.1,.08,.12,0.],'CAMERA_POS':[0.0,.56,1.38]},'controller':{'MODE':'video_render','OUTPUT_VIDEO_PATH':f'{out}/_x.mp4'}}
    yaml.safe_dump(c,open(f'{out}/_c.yaml','w')); render.start(f'{out}/_c.yaml')
for f in os.listdir(out):
    if f[0]=='_': os.remove(f'{out}/{f}')
print(out,len(os.listdir(out)))
