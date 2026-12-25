"""Animated like / subscribe shout-outs. Use with `from shoutout import *`.
panel()  the big version, for the seconds when the narrator asks
corner() a small version for the bottom corner while the story goes on"""
import json, math, os
from extras import *
from film import fx
__all__=['panel','corner','channel']
def channel():
    """channel name from config.json, or '' while it is still the placeholder"""
    try:n=json.load(open(os.path.join(os.path.dirname(__file__),'..','config.json'),encoding='utf8')).get('channel_name','')
    except (OSError,ValueError):return ''
    return '' if n.strip().lower() in('','my channel','your channel') else n.strip()
_RD,_GY,_LK=hexc('e0342c'),hexc('6a7078'),hexc('f2bd2e')
def _thumb(c,x,y,s,col,rot=0):
    def f():
        rrect(c,-62,-14,34,72,8);fs(c,hexc('e8ecf2'),6);c.new_path();c.move_to(-24,-10);c.line_to(-2,-30);c.curve_to(10,-52,6,-74,22,-78);c.curve_to(42,-78,42,-50,30,-20);c.line_to(58,-20);c.curve_to(76,-18,74,2,66,8);c.curve_to(76,16,70,30,62,32);c.curve_to(68,42,58,56,44,58);c.line_to(-24,58);c.close_path();fs(c,col,7)
    at(c,x,y,s,f,rot)
def _bell(c,x,y,s,col,rot=0):
    def f():
        circ(c,0,50,14,col,6);c.new_path();c.move_to(-58,44);c.curve_to(-38,24,-44,-10,-38,-28);c.curve_to(-30,-62,30,-62,38,-28);c.curve_to(44,-10,38,24,58,44);c.close_path();fs(c,col,7);circ(c,0,-58,9,col,5)
    at(c,x,y,s,f,rot)
def _hand(c,x,y,s,press):
    at(c,x,y,s*(1-.12*press),lambda:(poly(c,[(0,0),(0,92),(22,72),(40,112),(60,103),(42,64),(70,60)]),fs(c,WHT,7)))
def _tap(t,a):return max(0,1-abs(t-a)/.14)
def _ring(c,x,y,q,r=110):
    if 0<q<1:c.new_path();c.arc(x,y,20+r*q,0,6.3);stroke(c,9*(1-q)+1,(1,.9,.4,1-q))
def _row(c,t,t0,k_like,k_sub,k_bell):
    """like, subscribe and bell in one row, centred on 0,0 and about 900 wide"""
    L,S_,B=t>=k_like,t>=k_sub,t>=k_bell
    q=_tap(t,k_like);rrect(c,-450,-75,170,150,34);fs(c,hexc('2a3040') if not L else hexc('3a4660'),7);_thumb(c,-368,8,.85+.25*pop(t,k_like) *(t<k_like+.5) if L else .85-.1*q,_LK if L else hexc('c8ced8'),-.25*math.sin((t-k_like)*14)*clamp(1-(t-k_like)/.7) if L else 0)
    k=1-.06*_tap(t,k_sub);at(c,20,0,k,lambda:(rrect(c,-260,-75,520,150,40),fs(c,_GY if S_ else _RD,8),text_c(c,'SUBSCRIBED' if S_ else 'SUBSCRIBE',0,26,70,WHITE)))
    rrect(c,320,-75,150,150,34);fs(c,hexc('2a3040') if not B else hexc('3a4660'),7);_bell(c,395,0,.85,_LK if B else hexc('c8ced8'),math.sin((t-k_bell)*22)*.45*clamp(1-(t-k_bell)/1.1) if B else 0)
    for x,a in((-366,k_like),(20,k_sub),(395,k_bell)):_ring(c,x,0,(t-a)/.5)
    pts=[(t0+.3,(520,260)),(k_like-.15,(-350,20)),(k_like+.2,(-350,20)),(k_sub-.15,(60,30)),(k_sub+.2,(60,30)),(k_bell-.15,(410,30)),(k_bell+.25,(410,30)),(k_bell+.9,(620,330))]
    if pts[0][0]<=t<=pts[-1][0]:
        for (a,p),(b,r) in zip(pts,pts[1:]):
            if a<=t<=b:u=ease((t-a)/max(b-a,.01));_hand(c,lerp(p[0],r[0],u),lerp(p[1],r[1],u),1.1,max(_tap(t,k_like),_tap(t,k_sub),_tap(t,k_bell)));break
def panel(c,t,t0,x=1250,y=560,s=1.,head='',like=None,sub=None,bell=None,t1=None):
    """call after `yield`. like/sub/bell are the seconds of each tap, so match them to the spoken words"""
    like=like or t0+1.2;sub=sub or like+1.;bell=bell or sub+.9
    fx('swish',t0);fx('pop',like);fx('tick',sub);fx('ding',bell)
    if t<t0:return
    k=pop(t,t0,.4)*(1-ease((t-t1)/.3) if t1 else 1);n=channel();h=head or n
    if k<=.02:return
    def f():
        shadow_rect(c,-540,-200 if h else -130,1080,340 if h else 260,34);rrect(c,-540,-200 if h else -130,1080,340 if h else 260,34);fs(c,hexc('f7f1e3'),9)
        if h:text_c(c,h,0,-105,min(76,1500/max(len(h),1)))
        c.save();c.translate(-10,30 if h else 0);_row(c,t,t0,like,sub,bell);c.restore()
    at(c,x,y,S(k*s),f)
def corner(c,t,t0,t1,x=1500,y=950,s=.5):
    """small button row that slides up, is tapped and leaves"""
    fx('swish',t0);fx('tick',t0+1.7)
    if not t0<=t<=t1:return
    k=ease((t-t0)/.35)*(1-ease((t-t1+.35)/.35));c.save();c.translate(x,y+(1-k)*260);c.scale(s,s);_row(c,t,t0,t0+1,t0+1.7,t0+2.3);c.restore()
