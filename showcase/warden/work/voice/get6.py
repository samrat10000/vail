import glob, os, subprocess
D=os.path.expanduser('~/Downloads/')
B={'13_53_45':'Bram1','13_54_58':'Bram2','13_57_38':'Tess1','13_58_40':'Tess2','14_01_31':'Tess3','14_06_50':'Kit2','14_08_55':'Kit3','14_15_01':'VO1','14_15_51':'VO2','14_16_30':'VO3','14_17_30':'VO4','14_18_03':'Veil1','14_18_36':'Veil2','14_19_10':'Veil3','14_22_40':'Ines1','14_25_09':'Mira1','14_25_52':'Mira2','14_26_24':'Mira3','14_27_28':'Judge1'}
for t,n in B.items():
    for f in glob.glob(D+'ElevenLabs_2026-12-26T%s_*.mp3'%t):
        o='v6/%s_%s.wav'%(n,'b' if '(1)' in f else 'a')
        if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','44100','-c:a','pcm_s16le',o],check=True)
print(len(glob.glob('v6/*.wav')))
