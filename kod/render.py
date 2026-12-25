# Sayfayi kare kare cekip hareket bulanikligi ile JPG yazar.
# python render.py <f1|f2> <cikti klasoru> [--dpr 1.3333] [--b 0|1] [--is k/n] [--ek "js"] <a-b[/adim]|kare> ...
import sys,os,json,threading,http.server,subprocess,tempfile,re,time,base64,shutil,urllib.request,urllib.parse
K=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')); sys.path.insert(0,K+'/kod/lib')
import websocket,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
A=sys.argv[1:]; opt={'--dpr':'1.3333333','--b':'1','--is':'0/1','--maks':'32','--ek':'','--olc':'0','--poz':'1.2','--bf':'0','--kuyruk':'0','--sure':'0'}; P=[]
i=0
while i<len(A):
    if A[i] in opt: opt[A[i]]=A[i+1]; i+=2
    else: P.append(A[i]); i+=1
film,out,*L=P; dpr=float(opt['--dpr']); PO=float(opt['--poz'])/2; OL=[]; BL=opt['--b']!='0'; ik,iN=map(int,opt['--is'].split('/')); MAKS=int(opt['--maks'])
F=[]
for x in L:
    m=re.match(r'^(\d+)(?:-(\d+)(?:/(\d+))?)?$',x); F+=range(int(m[1]),int(m[2] or m[1])+1,int(m[3] or 1))
F=[f for j,f in enumerate(F) if (j//40)%iN==ik]
if os.environ.get('DEVAM'): F=[f for f in F if not (os.path.exists(f'{out}/{f:05d}.jpg') and os.path.getsize(f'{out}/{f:05d}.jpg')>9000)]     # 40'lik obekler, iki isci paylasir
D=K+'/varlik/dizi'; SAY={d:len(os.listdir(D+'/'+d)) for d in os.listdir(D) if d!='s'}
MT={'.js':'text/javascript','.html':'text/html;charset=utf-8','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.woff2':'font/woff2','.ttf':'font/ttf','.webp':'image/webp','.glb':'model/gltf-binary'}
class Sv(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def do_GET(s):
        p=urllib.parse.unquote(s.path.split('?')[0])
        if p=='/sayi.json': d=json.dumps(SAY).encode()
        else:
            q=os.path.normpath(K+p)
            try: d=open(q,'rb').read() if q.startswith(K) else None
            except OSError: d=None
        if d is None: s.send_response(404); s.send_header('content-length','0'); s.end_headers(); return
        s.send_response(200); s.send_header('content-type',MT.get(os.path.splitext(p)[1],'application/octet-stream')); s.send_header('content-length',str(len(d))); s.send_header('cache-control','max-age=600'); s.end_headers(); s.wfile.write(d)
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer.handle_error=lambda *a:None
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Sv); threading.Thread(target=sv.serve_forever,daemon=True).start(); port=sv.server_address[1]
EXE=os.path.expanduser('~/AppData/Local/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-win64/chrome-headless-shell.exe')
ud=tempfile.mkdtemp(prefix='er-'); BFC=opt['--bf']!='0'
ch=subprocess.Popen([EXE,'--headless','--remote-debugging-port=0','--remote-allow-origins=*','--user-data-dir='+ud,'--hide-scrollbars','--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--force-color-profile=srgb','--disable-lcd-text','--font-render-hinting=none','--no-first-run','--window-size=1920,1080']+(['--force-device-scale-factor='+str(dpr),'--enable-begin-frame-control','--run-all-compositor-stages-before-draw','--disable-new-content-rendering-timeout','--disable-threaded-animation','--disable-threaded-scrolling','--disable-checker-imaging'] if BFC else ['--disable-gpu-vsync','--disable-frame-rate-limit'])+['about:blank'],stderr=subprocess.PIPE,stdout=subprocess.DEVNULL)
b=''
while 'ws://' not in b: b=ch.stderr.readline().decode('utf8','replace')
hp=re.search(r'ws://([^/]+)',b)[1]; threading.Thread(target=lambda:[0 for _ in ch.stderr],daemon=True).start()
if BFC:
    bw=websocket.create_connection(json.load(urllib.request.urlopen(f'http://{hp}/json/version'))['webSocketDebuggerUrl'],max_size=None,timeout=60)
    bw.send(json.dumps({'id':1,'method':'Target.createTarget','params':{'url':'about:blank','width':1920,'height':1080,'enableBeginFrameControl':True}}))
    while True:
        r=json.loads(bw.recv())
        if r.get('id')==1: tid=r['result']['targetId']; break
tb=[t for t in json.load(urllib.request.urlopen(f'http://{hp}/json')) if t['type']=='page' and (not BFC or t['id']==tid)][0]
ws=websocket.create_connection(tb['webSocketDebuggerUrl'],max_size=None,timeout=180); n_=0; hata=0; yuk=False
def cd(m,p={}):
    global n_,hata,yuk
    n_+=1; ws.send(json.dumps({'id':n_,'method':m,'params':p}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==n_:
            if 'error' in r: raise RuntimeError(r['error']['message'])
            return r['result']
        k=r.get('method')
        if k=='Runtime.exceptionThrown': hata+=1; print('HATA',r['params']['exceptionDetails'].get('exception',{}).get('description','')[:400],flush=True)
        elif k=='Runtime.consoleAPICalled': print('>',*[a.get('value',a.get('description')) for a in r['params']['args']],flush=True)
        elif k=='Page.loadEventFired': yuk=True
def ev(x):
    r=cd('Runtime.evaluate',{'expression':x,'awaitPromise':True,'returnByValue':True})
    if 'exceptionDetails' in r: raise RuntimeError(r['exceptionDetails'].get('exception',{}).get('description','?')[:700])
    return r['result'].get('value')
TIK=[1000.]
def cek(js,q=94):
    if not BFC: ev(js+'.then(kareBekle)'); return ck(q)
    ev(js); 
    for _ in range(3):
        TIK[0]+=16.7; r=cd('HeadlessExperimental.beginFrame',{'frameTimeTicks':TIK[0],'interval':16.6,'screenshot':{'format':'jpeg','quality':q,'optimizeForSpeed':True}})
        if 'screenshotData' in r: son_[0]=base64.b64decode(r['screenshotData']); return son_[0]
    return son_[0]
son_=[None]
def ck(q=95): return base64.b64decode(cd('Page.captureScreenshot',{'format':'jpeg','quality':q,'optimizeForSpeed':True})['data'])
LUT=(np.arange(256)/255.)**2.2; LUT=LUT.astype(np.float32); TER=np.clip((np.linspace(0,1,65536)**(1/2.2))*255+.5,0,255).astype(np.uint8)
def coz(d): return cv2.LUT(cv2.imdecode(np.frombuffer(d,np.uint8),1),LUT)
kod=0
try:
    cd('Runtime.enable'); cd('Page.enable'); (None if BFC else cd('Emulation.setDeviceMetricsOverride',{'width':1920,'height':1080,'deviceScaleFactor':dpr,'mobile':False})); cd('Page.navigate',{'url':f'http://127.0.0.1:{port}/kod/film/{film}.html?dpr={dpr}'})
    t=time.time()
    while not yuk and time.time()-t<30: ev('1'); time.sleep(.05)
    if opt['--ek']: ev(opt['--ek'])
    os.makedirs(out,exist_ok=True); t0=time.time(); top=0; ex=ThreadPoolExecutor(3)
    def sirala():
        if opt['--kuyruk']=='0': yield from enumerate(F); return
        kd=out+'_kuyruk'; os.makedirs(kd,exist_ok=True); j=0
        for b in range(0,len(F),40):
            if float(opt['--sure']) and time.time()-t0>float(opt['--sure']): return   # süre doldu: yeni blok alma, sıradakine yer aç
            if all(os.path.exists(f'{out}/{f:05d}.jpg') for f in F[b:b+40]): continue
            try: os.mkdir(f'{kd}/{F[b]:05d}')
            except FileExistsError: continue
            for f in F[b:b+40]: yield j,f; j+=1
    say=0
    for j,f in sirala():
        say+=1
        o=f'{out}/{f:05d}.jpg'
        try:
            if not BL: open(o,'wb').write(cek(f'seek({f})',93)); top+=1; continue
            ev(f'window.KARE={f}'); d=ev(f'hareket({f-PO},{f+PO})'); n=1 if d<1.6 else int(min(MAKS,max(3,np.ceil(d/3.2))))
            if opt['--olc']!='0': top+=n; OL.append((f,round(d))); continue
            if n==1: open(o,'wb').write(cek(f'seek({f})')); top+=1; continue
            J=[]
            for k in range(n): J.append(ex.submit(coz,cek(f'seek({f-PO+2*PO*(k+.5)/n})')))
            t_=J[0].result().copy()
            for x in J[1:]: t_+=x.result()
            t_=TER[np.clip(t_/n*65535,0,65535).astype(np.uint16)]; cv2.imwrite(o,t_,[1,94]); top+=n
        except RuntimeError as e: print('HATA kare',f,str(e)[:420],flush=True); kod=1; break
        if j%60==59: print(f'{f} · {j+1}/{len(F)} · {(time.time()-t0)/(j+1):.2f} sn/kare · ort {top/(j+1):.1f} ornek',flush=True)
    print(say,'kare',f'{(time.time()-t0)/max(1,say):.2f} sn/kare · {top} ornek',flush=True)
    if OL:
        dd=np.array([x[1] for x in OL],float)
        for mk in (16,20,24,32): print('maks',mk,'ortalama ornek',np.where(dd<1.6,1,np.clip(np.ceil(dd/3.2),3,mk)).mean().round(2))
        print('yuzdelik',np.percentile(dd,[25,50,75,90,97]).round(),'· en buyuk',sorted(OL,key=lambda x:-x[1])[:14])
finally:
    try: ws.close()
    except Exception: pass
    ch.kill(); ch.wait(); shutil.rmtree(ud,ignore_errors=True); sv.shutdown()
sys.exit(kod)
