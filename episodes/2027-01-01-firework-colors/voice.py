import sys,json,re,numpy as np,soundfile as sf,os
from scipy.signal import resample_poly
sys.path.insert(0,'/home/user/tts')
import tts; from script import LINES; from opencc import OpenCC
FIX={'一种':'y i zh ong 4 4 3 3','不够':'b u g ou 2 2 4 4','火太':None}
def lex():
    p='/home/user/tts/zh/lexicon.txt'; s=open(p,encoding='utf8').read()
    if '#fixed' not in s:
        out=[]
        for l in s.splitlines():
            w=l.split(' ')[0]
            if FIX.get(w): l=w+' '+FIX[w]
            out.append(l)
        open(p,'w',encoding='utf8').write('\n'.join(out)+'\n')
def run(lang,sid=1,speed=1.0):
    out=f'/home/user/tts/out/{lang}'; os.makedirs(out,exist_ok=True)
    if lang=='zh': lex(); cc=OpenCC('t2s'); g=tts.zh(); f=lambda x:g(cc.convert(x),speed)
    else: g=tts.en(sid); f=lambda x:g(x,speed)
    d={}
    for id_,zs,zv,es,ev,_ in LINES:
        t=(zv if zv is not None else zs) if lang=='zh' else (ev if ev is not None else es)
        t=t.replace('\n','' if lang=='zh' else ' ').replace('「','').replace('」','')
        if not t: d[id_]=0; continue
        a=f(t); x=np.array(a.samples,dtype='f8')
        on=np.where(abs(x)>.012)[0]; x=x[max(0,on[0]-1500):on[-1]+3500]; n=300; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
        assert a.sample_rate==44100
        sf.write(f'{out}/{id_}.wav',x*.7/abs(x).max(),44100); d[id_]=round(len(x)/44100,3)
    json.dump(d,open(f'/home/user/tts/out/{lang}.json','w'))
    print(lang,d,'speech',round(sum(d.values()),1),'total',round(sum(d.values())+sum(l[5] for l in LINES),1))
run('zh',speed=1.0); run('en',sid=int(sys.argv[1]) if len(sys.argv)>1 else 1,speed=1.0)
