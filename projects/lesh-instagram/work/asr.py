import sys,json
from faster_whisper import WhisperModel
import numpy as np
from scipy.io import wavfile
a,b,out,model=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3],sys.argv[4]
x=(wavfile.read('t16.wav')[1].astype('float32')/32768)[int(a*16000):int(b*16000)]
m=WhisperModel(model,device='cpu',compute_type='int8',cpu_threads=2)
segs,_=m.transcribe(x,language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
W=[]
for s in segs:
    print(f'[{a+s.start:8.2f} {a+s.end:8.2f}] {s.text}',flush=True)
    W+=[dict(w=w.word.strip(),s=round(a+w.start,3),e=round(a+w.end,3),p=round(w.probability,3)) for w in s.words]
json.dump(W,open(out,'w'))
