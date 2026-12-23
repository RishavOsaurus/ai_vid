"""Shot framework. A video's shots.py starts with `from film import *`."""
import json,math,os
import numpy as np
import engine as E
import fb
from fb import *
PROJECT=os.environ.get('VIDEO_DIR','.')
_d=json.load(open(os.path.join(PROJECT,'timing.json'),encoding='utf-8'));TM=_d['sentences'];END=_d['duration']
SH=[];EV=None
# Seconds written in shots.py belong to the voice the shots were designed for. If the voice is recorded
# again, design_timing.json keeps those times and the shots are stretched to follow the new audio.
DT,_dend=TM,END
_p=os.path.join(PROJECT,'design_timing.json')
if os.path.exists(_p):
    _o=json.load(open(_p,encoding='utf-8'))
    if [q['text'] for q in _o['sentences']]==[q['text'] for q in TM]:DT,_dend=_o['sentences'],_o['duration']
def _knots(S,end):return [0]+[q[k] for q in S for k in('t0','t1')]+[end]
_real,_plan=_knots(TM,END),_knots(DT,_dend)
def design(T):
    """Time in the finished video -> time in the audio the shots were designed for."""
    return float(np.interp(T,_real,_plan))
def real(T):
    """The reverse of design()."""
    return float(np.interp(T,_plan,_real))
def fx(k,t0):
    """Place a sound effect at t0 seconds into the shot."""
    if EV is not None:EV.append((t0,k))
def _logged(fn,kind,i=2):
    def f(*a,**k):
        if EV is not None:EV.append((a[i],kind))
        return fn(*a,**k)
    return f
for _n,_k in dict(tag='pop',stamp='thud',bigword='swish',caption='swish',card='paper',counter='coins',bubble='pop',icon='pop').items():globals()[_n]=_logged(globals()[_n],_k)
def shot(a,b=None,bg=None,z=(1,1.07),f=(960,560),d=0):
    """a..b = first and last sentence number this shot covers. z = zoom start, end. f = zoom focus."""
    b=a if b is None else b
    def w(fn):SH.append(dict(a=a,b=b,bg=bg or info(),z=z,f=f,d=d,fn=fn,n=len(SH)));return fn
    return w
def finish():
    """Call once at the end of shots.py. Checks that every sentence is covered exactly once."""
    want=0
    for i,q in enumerate(SH):
        if q['a']!=want:raise SystemExit(f"Shot {i} starts at sentence {q['a']} but should start at {want}")
        want=q['b']+1
        q['t0']=0 if i==0 else TM[q['a']]['t0']-.22
        q['t1']=END if i==len(SH)-1 else TM[SH[i+1]['a']]['t0']-.22
    if want!=len(TM):raise SystemExit(f"Shots cover sentences 0-{want-1} but the script has 0-{len(TM)-1}")
# ready-made backgrounds
N=stadium();NE=stadium(True,0);D=stadium(False);DU=stadium(False,.9,'e8802a');DLO=stadium(False,.22);DLOW=stadium(False,.35,'3f7a5a',low=True);DD=stadium(True,1,'1d3a6e');DP=stadium(False,.05,'2f6a5a');NYS=stadium(False,.45,'274a9c')
OFF=room('8f9aa6','b9c4cc','6a6a72','44444c',x_office,'o');CLS=room('b9a888','d8c8a8','9a6a44','6a4630',x_class,'c');STO=room('b8c8c4','dfe8e4','a8a49c','7a7670',x_store,'s');BRD=room('7a6a5a','a08a74','6a4a38','422c22',x_board,'b');CRT=room('8a7a68','b8a88e','6a4630','42291c',x_court,'j');HALL=room('4a3a44','6a4a54','8a6a4a','54402e',x_hall,'h');BR=room('3a2a24','5a4236','4a3428','2a1c16',x_none,'br');PB=room('8a7a70','b0a094','7a5a48','4a362a',x_board2,'pb');HOME=room('a88a72','cbb096','8a5f42','573a28',x_none,'hm')
CR=hexc('d84a3a');RED=(.93,.3,.26);YW=(1,.8,.3)
def flash(c,t,t0,a=.8):
    k=1-(t-t0)/.35
    if 0<k<=1:c.set_source_rgba(1,1,1,a*k);c.paint()
def arc(p,q,h,k):return lerp(p[0],q[0],k),lerp(p[1],q[1],k)-h*4*k*(1-k)
def dim(c,a=.4):c.set_source_rgba(.03,.02,.06,a);c.paint()
def crowd_line(c,t,x0=120,n=5,s=1.05):pass

def ring_top(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);shade(c,lambda:(c.move_to(-120,50),c.line_to(-100,-70),c.line_to(100,-70),c.line_to(120,50),c.close_path()),lambda:c.rectangle(30,-100,120,180),hexc('f0bf45'),hexc('cf942a'),6);c.save();c.scale(1.5,1);c.new_path();c.arc(0,-10,46,0,6.3);c.restore();fs(c,BURG,5);football(c,0,-10,0,.95)
    for i in range(18):a=i*math.pi/9;c.new_path();c.arc(80*math.cos(a),-10+54*math.sin(a),8,0,6.3);fs(c,(1,1,1,1),2)
    for i,(a,b) in enumerate(((-90,-60),(95,-40),(40,40))):sparkle(c,a,b,44*max(0,math.sin(t*2.6+i*1.7)))
    c.restore()
def thumb_text(c,txt,x=960,y=1000,size=190,col=GOLD):
    font(c,size);e=c.text_extents(txt);c.new_path();c.move_to(x-e.width/2-e.x_bearing,y);c.text_path(txt);c.set_line_join(1);c.set_line_width(size*.24);c.set_source_rgb(.05,.03,.06);c.stroke_preserve();c.set_source_rgba(*col);c.fill()
