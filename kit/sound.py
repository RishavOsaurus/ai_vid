"""Sound effects placed from the shot list, and captions."""
import wave,numpy as np
SR=44100
r=np.random.default_rng(1);T=lambda d:np.arange(int(d*SR))/SR;nz=lambda n:r.standard_normal(n)
lp=lambda x,k:np.convolve(x,np.ones(k)/k,'same');nm=lambda x:x/(np.abs(x).max()+1e-9);chirp=lambda f:np.sin(2*np.pi*np.cumsum(f)/SR)
def snd(k):
    if k=='pop':t=T(.12);return .4*chirp(900*np.exp(-t*25)+300)*np.exp(-t*30)
    if k in('whoosh','swish','cut'):
        d=dict(whoosh=.5,swish=.25,cut=.3)[k];t=T(d);return dict(whoosh=.38,swish=.16,cut=.13)[k]*nm(lp(nz(len(t)),24 if k!='swish' else 8))*np.sin(np.pi*t/d)**2
    if k=='thud':t=T(.35);return .75*chirp(140*np.exp(-t*12)+50)*np.exp(-t*14)
    if k in('boom','heart'):
        t=T(.7);b=.7*chirp(90*np.exp(-t*5)+40)*np.exp(-t*7);return b
    if k=='tick':t=T(.04);return .2*nz(len(t))*np.exp(-t*150)
    if k=='tock':t=T(.1);return .3*np.sin(2*np.pi*760*t)*np.exp(-t*50)
    if k in('ding','unlock'):t=T(.9);return .24*(np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*1980*t)+(.5*np.sin(2*np.pi*2640*t) if k=='unlock' else 0))*np.exp(-t*5.5)
    if k=='paper':t=T(.25);x=nz(len(t));return .2*nm(x-lp(x,4))*np.sin(np.pi*t/.25)
    if k=='coins':
        o=np.zeros(SR)
        for i in range(9):t=T(.12);s=int(i*.075*SR);o[s:s+len(t)]+=.09*np.sin(2*np.pi*r.uniform(2500,4200)*t)*np.exp(-t*32)
        return o
    if k in('crowd','chant'):
        d=3.2;t=T(d);x=nm(lp(nz(len(t)),18)-lp(nz(len(t)),160));e=np.minimum(1,t/.6)*np.minimum(1,(d-t)/1.6)
        if k=='chant':e=e*(.35+.65*np.maximum(0,np.sin(2*np.pi*t*1.9))**2)
        return .3*x*e
    if k=='gavel':
        o=np.zeros(int(.7*SR))
        for s in(0,.24):t=T(.18);i=int(s*SR);o[i:i+len(t)]+=.6*chirp(420*np.exp(-t*20)+160)*np.exp(-t*28)
        return o
    if k in('lock','door'):
        t=T(.45);return (.5 if k=='lock' else .8)*(chirp(np.full(len(t),190.))*.5+.4*np.sin(2*np.pi*913*t)+.25*nz(len(t))*np.exp(-t*60))*np.exp(-t*(16 if k=='lock' else 9))
    if k=='splat':t=T(.2);return .5*nm(lp(nz(len(t)),12))*np.exp(-t*24)
    if k=='smash':
        t=T(1.);x=nz(len(t));o=.7*nm(x-lp(x,3))*np.exp(-t*11)+.6*chirp(120*np.exp(-t*10)+45)*np.exp(-t*12)
        for i in range(14):s=int(r.uniform(.05,.6)*SR);u=T(.14);o[s:s+len(u)]+=.1*np.sin(2*np.pi*r.uniform(3000,6500)*u)*np.exp(-u*35)
        return o
    if k in('hit','crack'):t=T(.3);return .6*nm(lp(nz(len(t)),6))*np.exp(-t*30)+.5*chirp(130*np.exp(-t*12)+50)*np.exp(-t*15)
    if k=='siren':t=T(3.6);return .07*chirp(720+260*np.sin(2*np.pi*.8*t))*np.minimum(1,t/.4)*np.minimum(1,(3.6-t)/1)
    if k=='engine':t=T(3);return .22*nm(lp(nz(len(t)),90)*(1+.6*np.sin(2*np.pi*28*t)))*np.minimum(1,t/.4)*np.minimum(1,(3-t)/1.2)
    if k=='shutter':t=T(.12);x=nz(len(t));return .35*x*(np.exp(-t*120)+np.exp(-np.abs(t-.07)*160))*.6
    raise KeyError(k)
def make(F,path):
    import cairo;ev=[]
    for q in F.SH:
        o=F.design(q['t0']);d=F.design(q['t1'])-o;seen=set()
        for fr in(.15,.35,.55,.75,.95):
            F.EV=[];c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,64,36));c.scale(.03,.03)
            for _ in q['fn'](c,d*fr,lambda i:F.DT[i]['t0']-o):pass
            for t0,k in F.EV:
                if 0<=t0<d and(round(t0,2),k) not in seen:seen.add((round(t0,2),k));ev.append((F.real(o+t0),k))
        if q['n']:ev.append((q['t0']-.12,'cut'))
    F.EV=None;tr=np.zeros(int((F.END+.5)*SR));last={}
    for t,k in sorted(ev):
        if t<0 or t-last.get(k,-9)<.06:continue
        last[k]=t;x=snd(k);i=int(t*SR);x=x[:len(tr)-i];tr[i:i+len(x)]+=x
    with wave.open(path,'w') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(tr,-1,1)*30000).astype(np.int16).tobytes())
def ts(x):h=int(x//3600);m=int(x%3600//60);return f'{h:02d}:{m:02d}:{x%60:06.3f}'.replace('.',',')
def captions(F,path):
    out=[];n=1
    for o in F.TM:
        w=o['text'].split();N=max(1,-(-len(o['text'])//74));L=len(o['text']);pcs=[];cur='';tgt=L/N
        for x in w:
            if cur and len(pcs)<N-1 and len(cur)+len(x)/2>tgt:pcs.append(cur);cur=x
            else:cur=(cur+' '+x).strip()
        pcs.append(cur);a=o['t0'];D=o['t1']-a;tot=sum(map(len,pcs))
        for p in pcs:
            b=a+D*len(p)/tot;mid=p
            if len(p)>42:
                i=min((j for j,ch in enumerate(p) if ch==' '),key=lambda j:abs(j-len(p)/2));mid=p[:i]+'\n'+p[i+1:]
            out.append(f'{n}\n{ts(a)} --> {ts(b)}\n{mid}\n');n+=1;a=b
    open(path,'w',encoding='utf-8').write('\n'.join(out))
