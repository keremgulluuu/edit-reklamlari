# Tam kalite, üç işçi, süreli parça; aynı komutla kaldığı yerden sürer.
# python kod/tam_render.py f1 5699 [saniye] [isci]
import os,subprocess as S,sys,time
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
A,SON=sys.argv[1],int(sys.argv[2]); SURE=sys.argv[3] if len(sys.argv)>3 else '540'; N=int(sys.argv[4]) if len(sys.argv)>4 else 3
K=f'kare/{A}'; Q=K+'_kuyruk'; os.makedirs(K,exist_ok=True); os.makedirs(Q,exist_ok=True)
var=lambda f:os.path.exists(f'{K}/{f:05d}.jpg') and os.path.getsize(f'{K}/{f:05d}.jpg')>9000
# yarım kalmış blokların kilidini aç
for d in os.listdir(Q):
    b=int(d)
    if not all(var(f) for f in range(b,min(b+40,SON+1))): os.rmdir(f'{Q}/{d}')
t=time.time(); L=[open(f'kare/{A}_{k}.txt','w',encoding='utf8') for k in range(N)]
P=[S.Popen([sys.executable,'kod/render.py',A,K,'--maks','24','--bf','1','--kuyruk','1','--sure',SURE,f'0-{SON}'],stdout=l,stderr=S.STDOUT,env={**os.environ,'PYTHONUTF8':'1'}) for l in L]
for p in P: p.wait()
for k in range(N):
    s=open(f'kare/{A}_{k}.txt',encoding='utf8',errors='replace').read().splitlines()
    print(*[x[:200] for x in s if 'HATA' in x or 'yok' in x][:3],s[-1][:90] if s else '',sep='\n')
print(A,'kalan',sum(not var(f) for f in range(SON+1)),'kare ·',round(time.time()-t),'sn')
