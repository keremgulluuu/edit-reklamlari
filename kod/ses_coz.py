import json,sys,subprocess,numpy as np
oku=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
sys.stdout.reconfigure(encoding='utf8')
from faster_whisper import WhisperModel
try: m=WhisperModel('large-v3-turbo',device='cuda',compute_type='int8_float16'); list(m.transcribe(oku('seslendirme/ham/f2.mp3')[:32000],language='tr')[0])
except Exception as e: print('cpu',e); m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=6)
for a in ('f1','f2'):
    W=[(round(w.start,2),round(w.end,2),w.word.strip()) for s in m.transcribe(oku(f'seslendirme/ham/{a}.mp3'),language='tr',word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
    json.dump(W,open(f'seslendirme/ham/{a}.json','w',encoding='utf8'),ensure_ascii=False); print(a,' '.join(f'{x}|{w}' for x,_,w in W))
