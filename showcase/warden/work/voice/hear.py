import glob, json, os
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4); o={}
for f in sorted(glob.glob('v5/*.wav')):
    s,_=m.transcribe(f,word_timestamps=True,beam_size=2,condition_on_previous_text=False); w=[(round(x.start,2),round(x.end,2),x.word.strip()) for k in s for x in k.words]; o[os.path.basename(f)[:-4]]=w; print(os.path.basename(f)[:-4],' '.join('%s@%.1f'%(c,a) for a,b,c in w),flush=True)
json.dump(o,open('v5/words.json','w'))
