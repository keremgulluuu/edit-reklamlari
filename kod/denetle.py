# donma ve sıçrama denetimi. python kod/denetle.py KLASOR [bas] [son]
import sys,cv2,numpy as np,glob,os; from concurrent.futures import ThreadPoolExecutor
F=sorted(glob.glob(sys.argv[1]+'/*.jpg')); N=[int(os.path.basename(f)[:-4]) for f in F]; a=int(sys.argv[2]) if len(sys.argv)>2 else N[0]; b=int(sys.argv[3]) if len(sys.argv)>3 else N[-1]
oku=lambda i:cv2.resize(cv2.imread(f'{sys.argv[1]}/{i:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4),(384,216),interpolation=cv2.INTER_AREA).astype(np.int16)
eks=[i for i in range(a,b+1) if not os.path.exists(f'{sys.argv[1]}/{i:05d}.jpg')]; print('eksik',len(eks),eks[:10]); R=[i for i in range(a,b+1) if i not in set(eks)]
D=[];prev=None
with ThreadPoolExecutor(6) as ex:
    for i,x in zip(R,ex.map(oku,R)):
        if prev is not None: d=np.abs(x-prev); D.append((i,float(d.mean()),float((d.max(2)>6).mean())))
        prev=x
A=np.array(D); m=A[:,1]
z=[];s=None
for i,v,w in D:
    if v<.045 and w<.0015: s=s or i
    else:
        if s and i-s>=5: z.append((s,i-1))
        s=None
print('durgun bölümler (5+ kare):',z)
j=[]
for k in range(2,len(D)-2):
    c=np.median([m[k-2],m[k-1],m[k+1],m[k+2]])
    if m[k]>14 and m[k]>c*3.2: j.append((int(A[k,0]),round(float(m[k]),1),round(float(c),1)))
print('ani sıçramalar:',j)
