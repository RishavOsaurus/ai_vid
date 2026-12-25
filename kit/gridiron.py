"""Football helpers shared by several videos. Use with `from gridiron import *` (it brings in extras and film)."""
from extras import *
import random as _r
sh=lambda s,p='3a3f4c',**k:dict(dict(shirt=hexc(s),pants=hexc(p)),**k)
def P(c,k,x,n,s=1.4,t=0,sk='a',pose='hips',ex='neutral',y=1045,**q):player(c,k,x,y,s,t,n,sk,pose,ex,**q)
def fans(cols,skins='aedba'):
    """five fans called fan0..fan4 in the given shirt colors"""
    for i,h in enumerate(cols):add('fan%d'%i,**sh(h,('3a3f4c','4a4a5a','6a5a4a')[i%3],skin=skins[i],hair_col=hexc(('5a3a22','1b1614','a8763a','2a2020','8a8278')[i]),**({'female':True,'hair':'bun'} if i in(1,3) else {})))
def crowdp(c,t,ex='happy',y=1050,s=1.15,up=True,n=5):[who(c,'fan%d'%i,180+i*390,y,s,t+i,'up' if up and (int(t*2)+i)%2 else 'hips',ex) for i in range(n)]
def posts(c,x,y,s,col='f2d23a'):
    for w,cl in((26,LINE),(15,hexc(col))):
        c.move_to(x-190*s,y);c.line_to(x-190*s,y-700*s);c.move_to(x+190*s,y);c.line_to(x+190*s,y-700*s);c.move_to(x-190*s,y-290*s);c.line_to(x+190*s,y-290*s);stroke(c,w*s,cl)
def arrow(c,x,y,w,lab,col,left=True,k=1):
    def f():
        d=-1 if left else 1;poly(c,[(-d*w/2,-50),(d*(w/2-90),-50),(d*(w/2-90),-105),(d*w/2,0),(d*(w/2-90),105),(d*(w/2-90),50),(-d*w/2,50)]);fs(c,hexc(col),9);text_c(c,lab,-d*30,22,60,WHITE)
    if k>0:at(c,x,y,S(k),f)
def clockbox(c,x,y,s,txt,sub='',col='ff5a3a'):at(c,x,y,s,lambda:(rrect(c,-360,-190,720,380,24),fs(c,hexc('16161c'),10),text_c(c,txt,0,(60 if sub else 95),(230 if len(txt)<5 else 200),hexc(col)[:3]),text_c(c,sub,0,150,54,WHITE) if sub else None))
def field(c,l='',r='',lc='4a2a7a',rc='b8242c',n=11):
    """overhead field, end zones left and right"""
    rrect(c,120,250,1680,640,12);fs(c,hexc('4a9a4c'),8);c.rectangle(124,254,190,632);fs(c,hexc(lc),4);c.rectangle(1606,254,190,632);fs(c,hexc(rc),4)
    for i in range(n):c.rectangle(312+i*(1294/(n-1)),254,6,632)
    c.set_source_rgba(1,1,1,.8);c.fill()
    for x,q,a in((219,l,-math.pi/2),(1701,r,math.pi/2)):
        if q:at(c,x,570,1,lambda:text_c(c,q,0,26,84,WHITE),a)
def dash(c,pts,k=1,col=GOLD,w=15):
    c.move_to(*pts[0]);tot=len(pts)-1
    for i in range(tot):
        q=clamp(k*tot-i)
        if q>0:c.line_to(lerp(pts[i][0],pts[i+1][0],q),lerp(pts[i][1],pts[i+1][1],q))
    c.set_dash([34,22]);stroke(c,w,col);c.set_dash([])
def bfly(c,k,x0,y0,x1,y1,h,t,s0=1.6,s1=.9):
    k=clamp(k);football(c,lerp(x0,x1,k),lerp(y0,y1,k)-math.sin(k*math.pi)*h,t*13,lerp(s0,s1,k))
def burst(c,x,y,r,col=GOLD,txt='',size=110,tc=None):
    if r<=.01:return
    poly(c,[(x+(420 if i%2 else 290)*r*math.cos(i*.3927),y+(320 if i%2 else 215)*r*math.sin(i*.3927)) for i in range(16)]);fs(c,col,9)
    if txt:text_c(c,txt,x,y+size*.36*r,size*r,tc or RED)
def plane(c,x,y,s,txt,t=0):
    """small plane flying left, pulling a banner"""
    def f():
        w=60*len(txt)*.62+120;c.move_to(150,0);c.line_to(300,0);stroke(c,5)
        c.move_to(300,-60)
        for i in range(21):c.line_to(300+i*w/20,-60+math.sin(i*.6-t*5)*10)
        for i in range(20,-1,-1):c.line_to(300+i*w/20,60+math.sin(i*.6-t*5)*10)
        c.close_path();fs(c,CREAM,6);text_c(c,txt,300+w/2,22,62,RED)
        poly(c,[(110,-10),(170,-80),(190,-80),(170,10)]);fs(c,hexc('c8443a'),6);shade(c,lambda:(c.new_path(),c.move_to(-150,0),c.curve_to(-140,-50,-40,-46,20,-34),c.line_to(170,-12),c.line_to(170,14),c.curve_to(60,40,-130,50,-150,0),c.close_path()),lambda:c.rectangle(-200,8,400,60),hexc('d85a4a'),hexc('a83a34'),7)
        rrect(c,-60,-62,90,34,12);fs(c,hexc('a8d0e4'),5);rrect(c,-90,-6,130,26,12);fs(c,hexc('f0e0c0'),6);c.save();c.translate(-156,0);c.scale(1,abs(math.sin(t*30))+.15);circ(c,0,0,60,(.3,.3,.3,.45),0);c.restore()
    at(c,x,y+math.sin(t*2)*10,s,f)
def tally(c,t,t0,n,x,y,dx=150,per=11,lab='L',col=RED,dur=2.4,r=58,dy=150):
    for i in range(int(clamp((t-t0)/dur)*n+.001)):circ(c,x+(i%per)*dx,y+(i//per)*dy,r,col,7);text_c(c,lab,x+(i%per)*dx,y+(i//per)*dy+r*.4,r*1.15,WHITE)
def bars2(c,rows,t,t0,x=460,w=1200,mx=None,y0=440,dy=240):
    """rows of (label,value,color,text)"""
    mx=mx or max(r[1] for r in rows)
    for i,(l,v,cl,tx) in enumerate(rows):
        k=ease((t-t0-i*.8)/.9);y=y0+i*dy;text_c(c,l,x-190,y+16,44,WHITE)
        if k>0:rrect(c,x,y-65,max(w*v/mx*k,4),130,12);fs(c,cl,8);(text_c(c,tx,x+max(w*v/mx/2,160),y+24,66,LINE if v/mx>.25 else WHITE) if k>.9 else None)
def news2(c,x,y,s,name,head,rot=0):
    """newspaper page with a small one-line story"""
    at(c,x,y,s,lambda:(shadow_rect(c,-270,-350,540,700,6),rrect(c,-270,-350,540,700,6),fs(c,hexc('f0ead8'),7),text_c(c,name,0,-280,50),c.move_to(-240,-255),c.line_to(240,-255),stroke(c,5),[(rrect(c,-240+(i%3)*165,-225+(i//3)*22,150,9,2),c.set_source_rgba(.4,.4,.4,.6),c.fill()) for i in range(69) if not(30<=i<54)],text_c(c,head,0,75,40)),rot)

def kneel(c,k,x,n,s,t,sk='d',ex='neutral',pose='present',flip=False):
    """a holder down on one knee; ground at 1045"""
    j,h,st,pn,nc,sock=KIT[k];g=1045;d=-1 if flip else 1;w=g-150*s
    rrect(c,x-d*30*s-(70*s if d>0 else 0),g-46*s,130*s,44*s,20*s) if d>0 else rrect(c,x-60*s,g-46*s,130*s,44*s,20*s);fs(c,pn,7)
    rrect(c,x-46*s,w-10*s,60*s,130*s,24*s);fs(c,darker(pn),7);rrect(c,x-20*s,w-14*s,118*s,56*s,26*s) if d>0 else rrect(c,x-98*s,w-14*s,118*s,56*s,26*s);fs(c,pn,7);rrect(c,x+d*70*s-22*s,w+16*s,44*s,130*s,14*s);fs(c,sock,7);rrect(c,x+d*76*s-34*s,g-26*s,72*s,28*s,12*s);fs(c,hexc('2a2628'),6)
    c.save();c.rectangle(-400,-400,2800,w+400+6);c.rectangle(-400,w,x-58*s+400,80*s);c.rectangle(x+58*s,w,2400,80*s);c.clip();player(c,k,x,w+228*s,s,t,n,sk,pose,ex,flip=flip);c.restore()
