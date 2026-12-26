import json,os,sys
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4); o=json.load(open('v6/words.json'))
for n in sys.argv[1:]:
    s,_=m.transcribe('v6/%s.wav'%n,word_timestamps=True,beam_size=2,condition_on_previous_text=False); o[n]=[(round(x.start,2),round(x.end,2),x.word.strip()) for k in s for x in k.words]; print(n,' '.join(c[2] for c in o[n]))
json.dump(o,open('v6/words.json','w'))
