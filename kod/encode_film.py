# kareler -> sessiz video -> ses karışımı. python kod/encode_film.py f1 KARE_KLASORU ÇIKTI_ADI
import subprocess as S,sys,time,os
ad,kl,cik=sys.argv[1:4]; t=time.time(); g=lambda m:print('%4d sn  %s'%(time.time()-t,m),flush=True); P=os.path.abspath('.').replace('\\','/')
def c(a,sus=False,**k):
    r=S.run(a,capture_output=True,text=True,encoding='utf8',errors='replace',**k); s=(r.stdout+r.stderr)
    if sus: s='\n'.join(l[:240] for l in s.splitlines() if any(w in l for w in('loudness','cues:','MISSING','rror','level:','overs','WARN')))
    print(s.strip()[-2500:],flush=True)
    if r.returncode: g('HATA'); sys.exit(1)
V=f'cikti/{ad}_sessiz.mp4'
if '--yalniz-ses' not in sys.argv:
    c(['ffmpeg','-y','-v','error','-framerate','60','-start_number','0','-i',f'{kl}/%05d.jpg','-vf','scale=2560:1440:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p','-c:v','h264_nvenc','-preset','p7','-tune','hq','-rc','vbr','-cq','17','-b:v','0','-maxrate','70M','-bufsize','140M','-spatial-aq','1','-temporal-aq','1','-bf','3','-profile:v','high','-g','120','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-movflags','+faststart',V]); g('goruntu')
c([sys.executable,'kod/ses_listesi.py',ad,V]); 
c([sys.executable,'scripts/mix.py',f'{P}/cikti/ses_{ad}.json','--out',f'{P}/cikti/{cik}.mp4','--target-lufs','-14','--voice-safe','--voice-depth','light','--duck-music','--music-ref',f'{P}/cikti/muzik_{ad}.wav']+[a for a in sys.argv[4:] if a!='--yalniz-ses'],True,cwd=os.path.expanduser('~/.claude/skills/real-sfx'),env={**os.environ,'PYTHONUTF8':'1'}); g('ses karisti')
