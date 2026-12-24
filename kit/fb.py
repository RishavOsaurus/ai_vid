import math,random,cairo
import engine as E
from engine import *
WHITE=(1,1,1);GOLD=hexc('f0b83a');BURG=hexc('7a1f2b');CREAM=hexc('f6ecd6')
def tag(c,t,t0,x,y,title,sub=None,rot=-.05):
    if t<t0:return
    s=pop(t,t0);c.save();c.translate(x,y);c.rotate(rot);c.scale(S(s),S(s));font(c,44);w=c.text_extents(title).width
    if sub:font(c,29,False);w=max(w,c.text_extents(sub).width)
    w+=60;h=118 if sub else 78;shadow_rect(c,-w/2,-h/2,w,h,14);rrect(c,-w/2,-h/2,w,h,14);c.set_source_rgb(.98,.97,.94);c.fill_preserve();stroke(c,4)
    text_c(c,title,0,-6 if sub else 16,44)
    if sub:text_c(c,sub,0,38,29,(.35,.3,.28),False)
    c.restore()
def bigword(c,t,t0,x,y,txt,size=84,col=(1,1,1),rot=-.03,t1=None):
    if t<t0 or(t1 and t>t1):return
    s=pop(t,t0)
    if t1:s*=1-ease((t-(t1-.2))/.2)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(S(s),S(s));font(c,size);e=c.text_extents(txt);c.new_path();c.move_to(-e.width/2-e.x_bearing,0);c.text_path(txt)
    c.set_line_join(1);c.set_line_width(size*.17);c.set_source_rgba(.08,.05,.09,.92);c.stroke_preserve();c.set_source_rgba(*(col if len(col)==4 else(*col,1)));c.fill();c.restore()
# ---------- people
P=lambda **k:k
def add(n,**k):
    d=dict(skin='a',hair='short',hair_col=hexc('3a2a22'),shirt=hexc('e9e2d2'),pants=hexc('3a3f4c'),shoes=hexc('2d2a2a'));d.update(k);CAST[n]=d
BK=hexc('1b1614')
add('tony',skin='e',hair_col=BK,shirt=hexc('b9bec6'),pants=hexc('5a6474'),mustache=True)
add('tonycol',skin='e',hair_col=BK,shirt=hexc('e8802a'),pants=hexc('f0f0ea'),mustache=True)
add('tonyold',skin='e',hair_col=hexc('8d8a88'),shirt=hexc('f2efe8'),jacket=hexc('2f3a55'),tie=BURG,pants=hexc('2f3a55'),mustache=True)
add('tonycoach',skin='e',hair_col=hexc('8d8a88'),shirt=hexc('3f7f8f'),pants=hexc('3a3f4c'),mustache=True,cap=hexc('e8802a'))
add('gibbs',skin='d',hair_col=hexc('8a6a4a'),shirt=hexc('f2efe8'),jacket=BURG,pants=hexc('c9b48a'),glasses=True,cap=BURG)
add('beathard',skin='a',hair_col=hexc('d0a860'),shirt=hexc('cfe0ea'),jacket=hexc('6a5a44'),pants=hexc('4a4038'))
add('casserly',skin='d',hair_col=hexc('4a3326'),shirt=hexc('f2efe8'),tie=BURG,pants=hexc('3a3f4c'),glasses=True)
add('cowne',skin='a',hair_col=hexc('7a4a2a'),shirt=hexc('7f9a6a'),tie=hexc('4a3326'),pants=hexc('6a5a44'))
add('lane',skin='d',hair='slick',hair_col=hexc('5a3a22'),shirt=hexc('dfe8f2'),jacket=hexc('38445c'),tie=hexc('b8862a'),pants=hexc('38445c'))
add('guard',skin='c',hair_col=BK,shirt=hexc('5a7aa0'),pants=hexc('2a2f3c'),cap=hexc('2a2f3c'),star=True,chubby=True)
add('grant',skin='e',hair_col=BK,shirt=hexc('d0a23a'),jacket=hexc('5a2028'),pants=hexc('38404e'),stubble=True)
add('grantold',skin='e',hair='bald',hair_col=hexc('9a9896'),shirt=hexc('5a2028'),pants=hexc('38404e'),stubble=True)
add('jacoby',skin='a',hair_col=hexc('8a5a30'),shirt=hexc('a83a3a'),pants=hexc('3a4a6a'),mustache=True,stubble=True,chubby=True)
add('reg1',skin='c',hair_col=BK,shirt=hexc('4f7f6a'),pants=hexc('3a4a6a'),mustache=True)
add('reg2',skin='d',hair='curly',hair_col=hexc('6a4326'),shirt=hexc('3f5f94'),pants=hexc('6a5a44'))
add('reg3',skin='e',hair_col=BK,shirt=hexc('c9c2b2'),jacket=hexc('444a5a'),pants=hexc('2e2e3a'))
add('rep1',skin='a',hair_col=hexc('b98a4a'),shirt=hexc('8a94a4'),pants=hexc('4a4a54'))
add('rep2',skin='e',hair_col=BK,shirt=hexc('7a6aa0'),pants=hexc('3a3f4c'))
add('rep3',skin='c',hair='curly',hair_col=BK,shirt=hexc('b8864a'),pants=hexc('3a4a5c'))
add('rep4',skin='d',hair_col=hexc('4a3022'),shirt=hexc('5f8f94'),pants=hexc('4a4038'),stubble=True)
add('owner1',skin='d',hair='bald',hair_col=hexc('9a9a9a'),shirt=hexc('f2efe8'),jacket=hexc('2c2c3a'),tie=hexc('a8322c'),pants=hexc('2c2c3a'),chubby=True)
add('owner2',skin='a',hair='slick',hair_col=hexc('b9b4ae'),shirt=hexc('f2efe8'),jacket=hexc('4a3a2c'),tie=hexc('2f5a7a'),pants=hexc('4a3a2c'),glasses=True)
add('judge',skin='d',hair='slick',hair_col=hexc('c8c4be'),shirt=hexc('1f1c24'),pants=hexc('1f1c24'),glasses=True)
add('police',skin='a',hair_col=hexc('4a3022'),shirt=hexc('2f3f66'),pants=hexc('232c44'),cap=hexc('232c44'),star=True)
add('fan1',skin='c',hair='curly',hair_col=BK,shirt=GOLD,pants=hexc('3a3f4c'))
add('fan2',skin='a',hair='long',hair_col=hexc('8a5a30'),shirt=BURG,pants=hexc('3a3f4c'),female=True)
add('kidA',skin='e',hair_col=BK,shirt=hexc('e8802a'),pants=hexc('3a5a8a'),shoes=hexc('f0f0f0'),chibi=True)
add('kidB',skin='a',hair='curly',hair_col=hexc('8a5a30'),shirt=hexc('5a9ad0'),pants=hexc('4a4a54'),shoes=hexc('d84a3a'),chibi=True)
KIT=dict(WAS=(BURG,BURG,GOLD,hexc('e3b04a'),WHITE,BURG),DAL=(hexc('f1f1ee'),hexc('b4bdc8'),hexc('1d3a6e'),hexc('b4bdc8'),hexc('1d3a6e'),hexc('1d3a6e')),
 NYG=(hexc('274a9c'),hexc('274a9c'),hexc('c8323a'),hexc('eeeeea'),WHITE,hexc('c8323a')),STL=(hexc('f1f1ee'),hexc('f1f1ee'),hexc('b02a34'),hexc('f1f1ee'),hexc('b02a34'),hexc('b02a34')),
 UT=(hexc('e8802a'),hexc('f1f1ee'),hexc('e8802a'),hexc('f1f1ee'),WHITE,hexc('e8802a')),VA=(hexc('3f7a5a'),hexc('dfe3e0'),hexc('3f7a5a'),hexc('dfe3e0'),WHITE,hexc('3f7a5a')),GHOST=(hexc('8a8f9c'),hexc('8a8f9c'),hexc('b0b4be'),hexc('a2a6b2'),WHITE,hexc('8a8f9c')))
def blinkf(t,seed=0): return ((t+seed*1.3)%3.7)<0.13
def who(c,n,x,y=1035,s=1.2,t=0,pose='idle',expr='neutral',flip=False,to=None,k=0,talk=False,alpha=1):
    sd=(hash(n)%7) if False else sum(map(ord,n))%7
    c.save();c.translate(x,y);
    c.save();c.scale(1,.18);c.arc(0,0,95*s,0,6.3);c.restore();c.set_source_rgba(0,0,0,.22);c.fill()
    c.scale(s,s);ex=expr
    if talk and int(t*7)%2: ex='shock' if False else expr
    character(c,n,t,pose,ex,blinkf(t,sd),flip,to,ease(k),sd);c.restore()
def arm2(c,sx,sy,a1,a2,col,skin,w=30):
    c.save();c.translate(sx,sy);c.rotate(a1);
    shade(c,lambda:rrect(c,-w/2+2,20,w-4,76,12),lambda:c.rectangle(w*.15,0,w,110),skin,darker(skin,.82))
    shade(c,lambda:rrect(c,-w/2-5,-12,w+10,58,16),lambda:c.rectangle(w*.15,-20,w,90),col,darker(col))
    c.translate(0,84);c.rotate(a2)
    shade(c,lambda:rrect(c,-w/2+3,-6,w-6,80,12),lambda:c.rectangle(w*.12,-10,w,100),skin,darker(skin,.82))
    rrect(c,-w/2+1,54,w-2,16,5);fs(c,WHITE+(1,),2.4)
    c.arc(0,84,15,0,6.3);fs(c,skin);c.restore()
SHOES={}  # kit name -> shoe color, when a team is not in black shoes
MASK=True  # face masks; extras.old_era() turns them off and gives everyone leather helmets
def helmet(c,kit):
    j,h,st,_,_,_=KIT[kit]
    def shell():
        c.new_path();c.move_to(-58,18);c.curve_to(-70,-84,70,-84,58,18);c.curve_to(56,44,46,50,40,44)
        c.curve_to(42,10,40,-14,30,-24);c.line_to(-30,-24);c.curve_to(-40,-14,-42,10,-40,44);c.curve_to(-46,50,-56,44,-58,18);c.close_path()
    shade(c,shell,lambda:c.rectangle(18,-90,60,150),h,darker(h))
    c.save();shell();c.clip();c.rectangle(-8,-90,16,68);c.set_source_rgba(*st);c.fill();c.restore()
    for y in (22,38): c.move_to(-46,y-6);c.curve_to(-20,y+8,20,y+8,46,y-6)
    c.move_to(-14,28);c.line_to(-12,46);c.move_to(14,28);c.line_to(12,46)
    stroke(c,8,LINE)
    for y in (22,38): c.move_to(-46,y-6);c.curve_to(-20,y+8,20,y+8,46,y-6)
    c.move_to(-14,28);c.line_to(-12,46);c.move_to(14,28);c.line_to(12,46)
    stroke(c,4,(.86,.87,.88))
SK=SKINS
def player(c,kit,x,y=1035,s=1.2,t=0,num='10',skin='e',pose='hips',expr='neutral',helm=True,flip=False,to=None,k=0,hair='short',hc=None,mus=False,seed=0,ball=False,down=0):
    j,h,st,pn,nc,sock=KIT[kit];sk=SK[skin];p=dict(POSES[pose])
    if to:
        q=POSES[to]
        for a in('ba1','ba2','fa1','fa2'):p[a]=lerp(p[a],q[a],ease(k))
    c.save();c.translate(x,y)
    c.save();c.scale(1,.18);c.arc(0,0,105*s,0,6.3);c.restore();c.set_source_rgba(0,0,0,.25);c.fill()
    c.scale(-s if flip else s,s);ph=seed*1.7
    br=math.sin(t*2.1+ph)*.012;bob=math.sin(t*2.1+.6+ph)*1.6
    for lx in(-28,28):
        shade(c,lambda:rrect(c,lx-17,-104,34,86,8),lambda:c.rectangle(lx+4,-110,30,100),sock,darker(sock))
        shade(c,lambda:(c.move_to(lx-28,-232),c.line_to(lx+28,-232),c.line_to(lx+22,-92),c.line_to(lx-22,-92),c.close_path()),lambda:c.rectangle(lx+7,-240,34,160),pn,darker(pn))
        rrect(c,lx-24+(0 if lx>0 else -8),-28,48,28,12);fs(c,SHOES.get(kit,hexc('2a2628')))
    c.save();c.translate(0,-228);c.scale(1+br,1+br)
    bf=p.get('both_front') or (to and k>.5 and POSES[to].get('both_front'))
    if not bf:arm2(c,-76,-146,p['ba1'],p['ba2'],j,sk)
    body=lambda:(c.move_to(-46,8),c.curve_to(-52,-50,-62,-90,-94,-120),c.curve_to(-104,-160,-70,-182,-30,-182),c.line_to(30,-182),c.curve_to(70,-182,104,-160,94,-120),c.curve_to(62,-90,52,-50,46,8),c.close_path())
    shade(c,body,lambda:c.rectangle(24,-200,100,230),j,darker(j,.8))
    font(c,78);e=c.text_extents(num);c.save();c.scale(-1 if flip else 1,1);c.new_path();c.move_to(-e.width/2-e.x_bearing,-52);c.text_path(num);c.restore();c.set_source_rgba(*(nc if len(nc)==4 else nc+(1,)));c.fill_preserve();stroke(c,2,st)
    rrect(c,-46,-2,92,13,3);fs(c,hexc('2a2628'),2.4)
    rrect(c,-17,-200,34,30,8);fs(c,darker(sk,.86))
    c.save();c.translate(0,-238+bob*.5);c.rotate(math.sin(t*.9+ph)*.025+EXPR[expr].get('tilt',0)*.06)
    d=dict(skin=skin,hair=hair if not helm else 'none',hair_col=hc or BK,mustache=mus)
    head(c,d,t,EXPR[expr],blinkf(t,seed))
    if helm:helmet(c,kit)
    c.restore()
    if bf:arm2(c,-76,-146,p['ba1'],p['ba2'],j,sk)
    arm2(c,76,-146,p['fa1'],p['fa2'],j,sk)
    if ball:
        a1,a2=p['fa1'],p['fa1']+p['fa2'];hx=76-math.sin(a1)*84-math.sin(a2)*88;hy=-146+math.cos(a1)*84+math.cos(a2)*88
        football(c,hx,hy,-.4,.8)
    c.restore();c.restore()
TR=dict(num='16',skin='e',mus=True)
def football(c,x,y,a=0,s=1.):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    f=lambda:(c.move_to(-46,0),c.curve_to(-24,-34,24,-34,46,0),c.curve_to(24,34,-24,34,-46,0),c.close_path())
    shade(c,f,lambda:c.rectangle(-60,6,120,40),hexc('9a5a30'),hexc('75401f'))
    c.move_to(-14,-8);c.line_to(14,-8)
    for i in range(-2,3):c.move_to(i*6,-13);c.line_to(i*6,-3)
    stroke(c,3,WHITE);c.restore()
def limb(c,x,y,a1,l1,a2,l2,w1,w2,c1,c2,end,er=14):
    c.save();c.translate(x,y);c.rotate(a1);rrect(c,-w1/2,-w1/3,w1,l1+w1/2,w1/2);fs(c,c1);c.translate(0,l1);c.rotate(a2)
    rrect(c,-w2/2,-w2/3,w2,l2+w2/3,w2/2);fs(c,c2)
    if er>0:c.arc(0,l2+4,er,0,6.3);fs(c,end)
    else:rrect(c,-14,l2-2,46,20,9);fs(c,end)
    c.restore()
def runner(c,kit,x,y,s=1.,ph=0,num='20',skin='e',flip=False,ball=False,arm=None,lean=.24,still=False,arm_b=None,rot=0):
    """side view, facing right. y = ground."""
    j,h,st,pn,nc,sock=KIT[kit];sk=SK[skin];c.save();c.translate(x,y)
    c.save();c.scale(1,.16);c.arc(0,0,95*s,0,6.3);c.restore();c.set_source_rgba(0,0,0,.25);c.fill()
    c.scale(-s if flip else s,s);c.translate(0,-196-(0 if still else abs(math.sin(ph))*12));c.rotate(rot)
    def leg(p,sh):
        if still:a,k=(-.35,.3) if sh==1 else(.4,.15)
        else:a,k=-.85*math.sin(p)-.12,.25+1.05*max(0,math.cos(p))
        q=1 if sh==1 else .82;limb(c,0,0,a,92,k,88,46,32,darker(pn,q),darker(sock,q),SHOES.get(kit,hexc('2a2628')),0)
    leg(ph+math.pi,.8)
    c.save();c.rotate(lean)
    if arm_b is None:ab=(.9*math.sin(ph),-1.35)
    else:ab=arm_b
    limb(c,4,-122,ab[0],58,ab[1],54,32,26,darker(j,.8),darker(sk,.85),darker(sk,.85))
    c.restore();leg(ph,1)
    c.save();c.rotate(lean)
    body=lambda:(c.move_to(-30,8),c.curve_to(-40,-50,-60,-90,-48,-130),c.curve_to(-30,-160,40,-158,50,-128),c.curve_to(54,-90,34,-40,30,8),c.close_path())
    shade(c,body,lambda:c.rectangle(-70,-170,40,200),j,darker(j,.8))
    font(c,50);e=c.text_extents(num);c.save();c.translate(-2,0);c.scale(-1 if flip else 1,1);c.new_path();c.move_to(-e.width/2-e.x_bearing,-44);c.text_path(num);c.set_source_rgba(*(nc if len(nc)==4 else nc+(1,)));c.fill();c.restore()
    c.save();c.translate(16,-188);c.rotate(-lean*.8)
    c.arc(8,6,36,0,6.3);fs(c,sk)
    c.arc(26,-2,3.6,0,6.3);c.set_source_rgb(*LINE);c.fill()
    sh=lambda:(c.new_path(),c.move_to(20,-20),c.curve_to(34,-24,46,-26,44,-30),c.curve_to(20,-66,-50,-54,-48,2),c.curve_to(-48,30,-30,42,-6,40),c.curve_to(4,26,0,-8,20,-20),c.close_path())
    shade(c,sh,lambda:c.rectangle(-60,-60,34,120),h,darker(h));c.move_to(36,-36);c.curve_to(10,-58,-30,-46,-40,-10);stroke(c,7,st)
    c.new_path();c.arc(-18,8,6,0,6.3);c.set_source_rgba(0,0,0,.4);c.fill()
    for lw,cl in((8,LINE),(4,(.86,.87,.88))) if MASK else():
        c.move_to(0,20);c.line_to(50,16);c.line_to(46,34);c.line_to(0,34);c.move_to(50,16);c.line_to(46,-6);stroke(c,lw,cl)
    c.restore()
    if arm is None:ar=(-.5,-1.75) if ball else(-.9*math.sin(ph),-1.35)
    else:ar=arm
    limb(c,-2,-122,ar[0],60,ar[1],54,36,28,j,sk,sk)
    if ball:
        a1,a2=ar[0],ar[0]+ar[1];football(c,-2-math.sin(a1)*60-math.sin(a2)*62,-122+math.cos(a1)*60+math.cos(a2)*62,-.5,.62)
    c.restore();c.restore()
# ---------- cached sets, drawn over -120..2040
BG={}
def bgsurf(key,fn):
    if key not in BG:
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,2160,1215);c=cairo.Context(s);c.translate(120,67);fn(c);BG[key]=s
    return BG[key]
def grad(c,y0,y1,a,b,x=-300,w=2600):
    g=cairo.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,*hexc(a));g.add_color_stop_rgba(1,*hexc(b));c.rectangle(x,y0,w,y1-y0);c.set_source(g);c.fill()
CC=['d8b48a','c4705a','e8d8b8','7a8aa8','a8586a','e0a848','6a7a8a','8d5a3b','f0e8d8']
def stadium(night=True,dens=1.,team='7a1f2b',light=True,low=False):
    def f(c):
        if night:grad(c,-100,560,'0c1230','2a3768')
        else:grad(c,-100,560,'6fa8de','dcecf6')
        r=random.Random(5)
        if night:
            for _ in range(60):c.arc(r.uniform(-100,2040),r.uniform(-60,200),r.uniform(.8,2),0,6.3);c.set_source_rgba(1,1,1,.5);c.fill()
        else:
            cloud(c,300,110,1.2,(1,1,1,.8));cloud(c,1450,80,1.4,(1,1,1,.8))
        top=420 if low else 190;c.move_to(-200,560);c.line_to(-200,top-40);c.curve_to(500,top+50,1420,top+50,2120,top-40);c.line_to(2120,560);c.close_path();c.set_source_rgba(*hexc('3a4058' if night else '8b919e'));c.fill_preserve();stroke(c,4)
        y=top+44
        while y<530:
            for i in range(-6,74):
                xx=i*30+(15 if int(y/27)%2 else 0);bow=((xx-960)/960)**2*-46;yy=y+bow+14
                if yy<top-20:continue
                if r.random()<dens:
                    col=hexc(r.choice(CC+[team]*5));k=.62 if night else .95
                    rrect(c,xx-10,yy,20,20,6);c.set_source_rgba(*darker(col,k));c.fill();c.arc(xx,yy-5,7.5,0,6.3);c.set_source_rgba(*darker(hexc(r.choice(['e8b894','c98d68','8d5a3b','6b4430'])),k));c.fill()
                else:
                    rrect(c,xx-10,yy+4,20,14,3);c.set_source_rgba(*(hexc('555c78') if night else hexc('a9aeb9')));c.fill()
            y+=27
        c.rectangle(-200,528,2400,42);c.set_source_rgba(*hexc(team));c.fill();c.move_to(-200,528);c.line_to(2200,528);c.move_to(-200,570);c.line_to(2200,570);stroke(c,4)
        grad(c,570,1200,'2f7a46' if night else '58a050','1f5a36' if night else '3c8040')
        if night and light:
            for lx in(170,640,1290,1760):
                glow(c,lx,70,26,(.95,.97,1),.6,8);rrect(c,lx-5,90,10,190,2);c.set_source_rgba(*hexc('20263e'));c.fill();rrect(c,lx-66,30,132,66,6);fs(c,hexc('2a3048'))
                for a in range(4):
                    for b in range(2):c.arc(lx-48+a*32,48+b*30,11,0,6.3);c.set_source_rgb(1,1,.92);c.fill()
    return('stad',night,dens,team,low),f
def yards(c,off=0,nums=True):
    vx=960
    for i in range(-9,10):
        x0=vx+i*230+(off%230);xt=vx+(x0-vx)*.72;xb=vx+(x0-vx)*1.55
        c.move_to(xt-3,572);c.line_to(xt+3,572);c.line_to(xb+7,1200);c.line_to(xb-7,1200);c.close_path();c.set_source_rgba(1,1,1,.5);c.fill()
        for y in(690,900):
            q=(y-572)/628;xm=lerp(xt,xb,q)+115*lerp(.72,1.55,q);c.rectangle(xm-4,y,8,26);c.set_source_rgba(1,1,1,.4);c.fill()
def brick(c,a,b,fy=800):
    grad(c,-100,fy,a,b)
    for r_ in range(0,20):
        y=-80+r_*46;c.move_to(-200,y);c.line_to(2200,y)
        for i in range(-3,24):xx=i*110+(55 if r_%2 else 0);c.move_to(xx,y);c.line_to(xx,min(y+46,fy))
    stroke(c,2.5,darker(hexc(a),.75))
def floor(c,a,b,fy=800):
    grad(c,fy,1250,a,b);c.move_to(-300,fy);c.line_to(2300,fy);stroke(c,4)
def cell():
    def f(c):
        brick(c,'2b3448','3f4b63');floor(c,'2c3242','1a1e2a')
        rrect(c,1240,150,230,190,6);fs(c,hexc('1b2340'));c.arc(1390,210,26,0,6.3);c.set_source_rgba(1,1,.9,.9);c.fill()
        for i in range(1,5):c.move_to(1240+i*46,150);c.line_to(1240+i*46,340)
        stroke(c,9,hexc('6a7488'))
        rrect(c,1260,700,640,46,10);fs(c,hexc('8a94a8'));rrect(c,1260,660,640,52,16);fs(c,hexc('b8c0cc'));rrect(c,1740,626,150,56,20);fs(c,hexc('e4e8ee'))
        for x in(1290,1850):rrect(c,x,746,18,110,3);fs(c,hexc('5a6478'))
        rrect(c,150,470,400,24,4);fs(c,hexc('5a4a3a'))
    return('cell',),f
def bars(c,op=0,a=1):
    for i in range(-1,15):
        x=i*150+20+(op*2300 if i>=0 else 0);rrect(c,x,-80,24,1260,8);c.set_source_rgba(*hexc('10141e',a));c.fill();c.rectangle(x+4,-80,5,1260);c.set_source_rgba(.45,.52,.65,.6*a);c.fill()
    rrect(c,-100+op*2300,130,2300,26,4);c.set_source_rgba(*hexc('10141e',a));c.fill()
def tv(c,x,y,s,t,scene='win'):
    glow(c,x,y,110*s,(.55,.75,1),.34+.05*math.sin(t*9),4.5)
    c.save();c.translate(x,y);c.scale(S(s),S(s));rrect(c,-170,-130,340,250,18);fs(c,hexc('4a3a30'));c.save();rrect(c,-150,-112,236,206,22);c.clip()
    c.rectangle(-150,-112,236,206);c.set_source_rgba(*hexc('2f7a46'));c.fill();c.rectangle(-150,-112,236,90);c.set_source_rgba(*hexc('24305a'));c.fill()
    if scene=='win':
        c.save();c.scale(.27,.27);player(c,'WAS',-240,330,1,t,'17','c','up','happy');player(c,'WAS',20,330,1,t,'84','e','up','happy',seed=2);c.restore()
        for i in range(26):c.rectangle(-150+(i*53%236),-112+((i*37+t*60)%206),6,6);c.set_source_rgba(*(GOLD if i%2 else CREAM));c.fill()
    else:
        c.save();c.scale(.3,.3);runner(c,'WAS',-110+math.sin(t)*40,300,1,t*9,'16');c.restore()
    for i in range(0,206,6):c.rectangle(-150,-112+i,236,2);c.set_source_rgba(0,0,0,.14);c.fill()
    c.restore();rrect(c,-150,-112,236,206,22);stroke(c,4)
    for i in(0,1):c.arc(128,-70+i*56,18,0,6.3);fs(c,hexc('c8b89a'))
    c.move_to(-20,-130);c.line_to(-90,-220);c.move_to(0,-130);c.line_to(70,-220);stroke(c,5,hexc('9aa0aa'));c.restore()
def locker(full=True,dark=False):
    def f(c):
        grad(c,-100,800,'4a3a40' if not dark else '2a2430','6a545a' if not dark else '3e343e');floor(c,'8a5a5a' if not dark else '4a3238','5a363c' if not dark else '2c1e24')
        for i in range(-1,9):
            x=i*230;rrect(c,x,120,214,680,4);fs(c,hexc('9a6a44' if not dark else '5a4030'));rrect(c,x+14,190,186,590,2);fs(c,hexc('5e3e2a' if not dark else '33241c'),2.4)
            c.move_to(x+14,240);c.line_to(x+200,240);stroke(c,6,hexc('b8b8bc'));rrect(c,x+14,650,186,30,3);fs(c,hexc('9a6a44' if not dark else '5a4030'),2.4)
            rrect(c,x+50,140,114,34,3);fs(c,CREAM,2)
            if full:
                j=lambda:(c.move_to(x+70,262),c.line_to(x+144,262),c.line_to(x+186,310),c.line_to(x+164,340),c.line_to(x+154,326),c.line_to(x+154,470),c.line_to(x+60,470),c.line_to(x+60,326),c.line_to(x+50,340),c.line_to(x+28,310),c.close_path())
                shade(c,j,lambda:c.rectangle(x+124,250,80,240),BURG,darker(BURG));text_c(c,str([81,66,28,7,72,44,84,32,58,65][i+1]),x+107,400,60,WHITE)
                c.save();c.translate(x+107,622);c.scale(.62,.62);c.new_path();c.arc(0,-18,54,math.pi*.95,.15);c.line_to(44,28);c.line_to(-52,28);c.close_path();fs(c,BURG);c.restore()
            else:
                c.move_to(x+107,244);c.line_to(x+107,262);c.line_to(x+70,284);c.line_to(x+144,284);c.line_to(x+107,262);stroke(c,4,hexc('c8c8cc'))
        rrect(c,200,880,1500,34,6);fs(c,hexc('a87a50'))
        for x in(260,1620):rrect(c,x,914,24,90,3);fs(c,hexc('6a4a30'))
    return('lock',full,dark),f
def facility(mood='day'):
    def f(c):
        m=MOODS[mood];g=m['sky'];grad(c,-100,700,g[0],g[2]);cloud(c,300,120,1.2,(1,1,1,.6));cloud(c,1500,90,1.3,(1,1,1,.6))
        for i in range(-1,12):c.new_sub_path();c.arc(i*190,640,120,0,6.3)
        c.set_source_rgba(*hexc('5a8a5a' if mood=='day' else '4a3a52'));c.fill()
        rrect(c,980,330,1200,400,4);fs(c,hexc('b9785a' if mood=='day' else '7a4a52'));rrect(c,960,300,1240,44,4);fs(c,hexc('e6dcc8'))
        for i in range(5):rrect(c,1040+i*210,410,140,110,4);fs(c,hexc('a8d0e4' if mood=='day' else 'f6c46d'))
        rrect(c,1280,560,180,170,3);fs(c,hexc('5a4a44'));rrect(c,1060,560,190,60,4);fs(c,BURG);text_c(c,'TRAINING',1155,600,28,WHITE)
        grad(c,730,850,'b8b4ac','a09c94');grad(c,850,1250,'5a5c66','3a3c46');c.move_to(-300,850);c.line_to(2300,850);c.move_to(-300,730);c.line_to(2300,730);stroke(c,4)
        for i in range(-2,14):rrect(c,i*190,980,100,12,4);c.set_source_rgba(.95,.85,.5,.8);c.fill()
    return('fac',mood),f
def room(a,b,fa,fb,extra=None,key=''):
    def f(c):
        grad(c,-100,800,a,b);c.rectangle(-300,640,2600,160);c.set_source_rgba(0,0,0,.1);c.fill();c.move_to(-300,640);c.line_to(2300,640);stroke(c,3,darker(hexc(b),.7));floor(c,fa,fb)
        if extra:extra(c)
    return('room',a,b,key),f
def info(a='34223a',b='150d1a'):
    def f(c):
        g=cairo.RadialGradient(960,480,100,960,540,1200);g.add_color_stop_rgba(0,*hexc(a));g.add_color_stop_rgba(1,*hexc(b));c.set_source(g);c.paint()
        for i in range(-1,12):c.rectangle(i*190,-100,3,1400)
        for i in range(-1,45):
            for y in(300,780):c.rectangle(i*47.5,y,3,22)
        c.set_source_rgba(1,1,1,.05);c.fill()
    return('info',a,b),f
def x_none(c):pass
def x_class(c):
    rrect(c,420,130,1100,420,8);fs(c,hexc('8a5a3a'));rrect(c,444,154,1052,372,4);fs(c,hexc('2f4a3a'))
    for i,w in enumerate((520,700,430,620)):c.move_to(500,220+i*70);c.line_to(500+w,220+i*70)
    stroke(c,6,(.85,.9,.85));frame_pic(c,180,220,160,200,hexc('d0a070'));rrect(c,1600,200,190,140,4);fs(c,CREAM)
def x_store(c):
    for r_ in range(3):
        rrect(c,-60,150+r_*170,1240,18,2);fs(c,hexc('c8ccd2'))
        rr=random.Random(r_)
        for i in range(18):
            h=rr.randint(60,120);rrect(c,-30+i*66,150+r_*170-h,50,h,8);fs(c,hexc(rr.choice(['d85a4a','e8b83a','5a9a6a','4a7ab0','e8e0d0','c06a9a'])),2.4)
    rrect(c,1300,120,420,680,6);fs(c,hexc('dfe6ec'));rrect(c,1326,146,368,560,4);fs(c,hexc('1f2a4a'));rrect(c,1360,190,300,70,8);fs(c,hexc('e85a4a'));text_c(c,'OPEN 24 HRS',1510,238,34,WHITE)
def x_office(c):
    rrect(c,1220,130,560,400,4);fs(c,hexc('f0e6d6'))
    for i in range(6):rrect(c,1240+i*90,150+(i%2)*0,78,360,2);c.set_source_rgba(*hexc('9cc4de'));c.fill();rrect(c,1240+i*90,300+(i*47%130),78,510-300-(i*47%130),2);c.set_source_rgba(*hexc('5a7090'));c.fill()
    c.move_to(1220,330);c.line_to(1780,330);stroke(c,6,CREAM);frame_pic(c,240,200,260,180,hexc('8ab0c0'))
def x_board(c):
    rrect(c,240,90,1440,520,6);fs(c,hexc('8a6a4a'));rrect(c,262,112,1396,476,2);fs(c,hexc('d9b98a'))
    rr=random.Random(3)
    for i in range(44):
        x=300+(i%11)*122;y=136+(i//11)*112;c.save();c.translate(x+50,y+44);c.rotate(rr.uniform(-.05,.05));rrect(c,-50,-42,100,84,3);fs(c,CREAM,2);c.rectangle(-38,-26,rr.randint(40,74),8);c.rectangle(-38,-8,rr.randint(30,74),6);c.rectangle(-38,8,rr.randint(30,74),6);c.set_source_rgba(.4,.35,.35,.8);c.fill();c.arc(0,-40,6,0,6.3);fs(c,hexc('d84a3a'),2);c.restore()
def x_court(c):
    for i in range(7):rrect(c,120+i*280,60,60,740,4);fs(c,hexc('d8c8a8'),3)
    rrect(c,560,430,800,380,8);fs(c,hexc('7a4a2c'));rrect(c,530,400,860,46,6);fs(c,hexc('9a6440'));c.new_path();c.arc(960,620,86,0,6.3);fs(c,hexc('c8a24a'));c.save();c.translate(960,625);c.scale(.62,.62);icon(c,10,0,0,0,'scale');c.restore()
def x_hall(c):
    rrect(c,300,70,1320,470,6);fs(c,BURG)
    for i in range(6):
        for j in range(3):c.save();c.translate(410+i*220,150+j*150);c.scale(.5,.5);ring(c,0,0,.4,0);c.restore()
    for x in(130,1790):plant(c,x,800)
def x_board2(c):
    rrect(c,420,90,1080,480,8);fs(c,hexc('8a5a3a'));rrect(c,444,114,1032,432,4);fs(c,hexc('f4f4f0'))
    rr=random.Random(4)
    for i in range(7):text_c(c,'O',620+i*110,430,54,hexc('7a1f2b'));text_c(c,'X',620+i*110,290,54,hexc('2f5a8a'))
# ---------- props
def ring(c,x,y,s,t=0,shine=True):
    s=max(s,.001);c.save();c.translate(x,y);c.scale(S(s),S(s))
    c.save();c.translate(0,130);c.scale(1,.94);c.new_path();c.arc(0,0,150,0,6.3);c.new_sub_path();c.arc_negative(0,8,112,6.3,0);c.restore();fs(c,hexc('e0a92e'),5)
    c.new_path();c.arc(0,130,131,2.0,3.6);stroke(c,10,hexc('f8dc84'))
    f=lambda:(c.move_to(-120,20),c.line_to(-96,-86),c.line_to(96,-86),c.line_to(120,20),c.curve_to(70,60,-70,60,-120,20),c.close_path())
    shade(c,f,lambda:c.rectangle(30,-100,120,180),hexc('f0bf45'),hexc('cf942a'),5)
    c.save();c.translate(0,-28);c.scale(1.5,1);c.arc(0,0,46,0,6.3);c.restore();fs(c,BURG,4)
    football(c,0,-28,0,.95)
    for i in range(18):
        a=i*math.pi/9;c.new_path();c.arc(80*math.cos(a),-28+54*math.sin(a),8,0,6.3);fs(c,(1,1,1,1),2)
    if shine and t:
        for i,(sx,sy) in enumerate(((-88,-66),(92,-50),(30,40),(-60,250))):
            k=max(0,math.sin(t*2.6+i*1.7));sparkle(c,sx,sy,34*k)
    c.restore()
def sparkle(c,x,y,r):
    if r<1:return
    poly(c,[(x+(r if i%2==0 else r*.2)*math.cos(i*math.pi/4),y+(r if i%2==0 else r*.2)*math.sin(i*math.pi/4)) for i in range(8)]);c.set_source_rgba(1,1,1,.95);c.fill()
def star(c,x,y,r,col=GOLD):poly(c,[(x+(r if i%2==0 else r*.45)*math.cos(-math.pi/2+i*math.pi/5),y+(r if i%2==0 else r*.45)*math.sin(-math.pi/2+i*math.pi/5)) for i in range(10)]);fs(c,col,3)
def trophy(c,x,y,s,t=0):
    c.save();c.translate(x,y);c.scale(S(s),S(s));rrect(c,-90,70,180,40,6);fs(c,hexc('4a3226'));poly(c,[(-52,70),(52,70),(22,-40),(-22,-40)]);fs(c,hexc('d4dae2'));c.move_to(8,-40);c.line_to(30,70);stroke(c,8,hexc('aab2be'))
    c.save();c.translate(0,-92);c.rotate(-.5);c.scale(1.5,1.5);c.move_to(-46,0);c.curve_to(-24,-34,24,-34,46,0);c.curve_to(24,34,-24,34,-46,0);fs(c,hexc('e6ebf0'),3);c.move_to(-14,-8);c.line_to(14,-8);stroke(c,3,hexc('9aa4b0'));c.restore()
    if t:sparkle(c,30,-130,26*max(0,math.sin(t*3)))
    c.restore()
def paper(c,x,y,w,h,title,lines=6,rot=0,s=1,seal=False,col=CREAM):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(S(s),S(s));shadow_rect(c,-w/2,-h/2,w,h,6);rrect(c,-w/2,-h/2,w,h,6);fs(c,col,4);text_c(c,title,0,-h/2+58,34)
    for i in range(lines):c.rectangle(-w/2+40,-h/2+92+i*34,(w-80)*(1 if i%3!=2 else .6),9);c.set_source_rgba(.5,.44,.4,.55);c.fill()
    if seal:star(c,w/2-70,h/2-66,38)
    c.restore()
def padlock(c,x,y,s,op=0):
    c.save();c.translate(x,y);c.scale(S(s),S(s));c.save();c.translate(-46,-30);c.rotate(-op*.7);c.translate(46,-op*16);c.new_path();c.move_to(-46,0);c.line_to(-46,-40);c.arc(0,-40,46,math.pi,0);c.line_to(46,0);stroke(c,24,LINE)
    c.move_to(-46,0);c.line_to(-46,-40);c.arc(0,-40,46,math.pi,0);c.line_to(46,0);stroke(c,16,hexc('b4bdc8'));c.restore()
    shade(c,lambda:rrect(c,-76,-30,152,126,16),lambda:c.rectangle(20,-40,70,150),hexc('e8b43a'),hexc('c08e26'),4);c.new_path();c.arc(0,20,14,0,6.3);c.rectangle(-6,24,12,34);c.set_source_rgb(*LINE);c.fill();c.restore()
def calendar(c,x,y,top,big,s=1,rot=-.03,col=hexc('b8323a')):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(S(s),S(s));shadow_rect(c,-150,-170,300,340,14);rrect(c,-150,-170,300,340,14);fs(c,CREAM,4);rrect(c,-150,-170,300,84,14);fs(c,col,4);text_c(c,top,0,-112,42,WHITE)
    f=130 if len(big)<3 else 100;text_c(c,big,0,78+(f-100)*.3,f);
    for i in(-80,80):rrect(c,i-8,-192,16,44,7);fs(c,hexc('8a8a92'))
    c.restore()
def scoreboard(c,x,y,a,sa,b,sb,s=1,sub='FINAL',k=1):
    c.save();c.translate(x,y);c.scale(S(s),S(s));shadow_rect(c,-400,-150,800,300,18,.4);rrect(c,-400,-150,800,300,18);fs(c,hexc('1c2030'),6);rrect(c,-382,-132,764,264,12);stroke(c,3,GOLD)
    text_c(c,a,-200,-70,36,WHITE);text_c(c,b,200,-70,36,WHITE)
    text_c(c,str(int(round(sa*ease(k)))),-200,72,128,GOLD);text_c(c,str(int(round(sb*ease(k)))),200,72,128,(.86,.88,.92));text_c(c,sub,0,112,26,(.7,.74,.82));c.restore()
def icon_man(c,x,y,s,col):
    c.new_path();c.arc(x,y-13*s,6.5*s,0,6.3);c.set_source_rgba(*col);c.fill();rrect(c,x-9*s,y-4*s,18*s,20*s,7*s);c.fill()
def money(c,x,y,s,txt='$'):
    c.save();c.translate(x,y);c.scale(S(s),S(s));rrect(c,-80,-42,160,84,6);fs(c,hexc('7ab06a'));c.new_path();c.arc(0,0,26,0,6.3);fs(c,hexc('a8d098'),2.5);text_c(c,txt,0,12,34,hexc('3a6a2e'));c.restore()
def check(c,x,y,s,amt,rot=-.04,to='REPLACEMENT PLAYER'):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(S(s),S(s));shadow_rect(c,-330,-140,660,280,10);rrect(c,-330,-140,660,280,10);fs(c,hexc('dfeee0'),4);rrect(c,-316,-126,632,252,6);stroke(c,2.5,hexc('6a9a78'))
    font(c,24,False);c.move_to(-290,-70);c.set_source_rgb(*LINE);c.show_text('Pay to');font(c,28);c.move_to(-200,-70);c.show_text(to);rrect(c,60,-40,240,70,6);fs(c,(1,1,1,1),3);text_c(c,amt,180,10,40)
    c.move_to(-290,-10);c.line_to(20,-10);c.move_to(-290,30);c.line_to(20,30);c.move_to(60,90);c.line_to(300,90);stroke(c,3,hexc('6a9a78'));c.move_to(80,84);c.curve_to(120,40,130,110,170,70);c.curve_to(200,50,210,96,270,72);stroke(c,4,hexc('2f4a8a'));c.restore()
def sign(c,x,y,s,txt,rot=0,col=CREAM):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rrect(c,-7,0,14,330,3);fs(c,hexc('b08a5a'));rrect(c,-125,-150,250,160,6);fs(c,col,4)
    L=txt.split('|')
    for i,l in enumerate(L):
        f=46 if len(l)<8 else 36 if len(l)<10 else 30;text_c(c,l,0,-70+16+(i-(len(L)-1)/2)*52,f,hexc('a8282c'))
    c.restore()
def picket(c,n,x,t,txt,y=1035,s=1.15,expr='angry',flip=False,ph=0):
    b=math.sin(t*3.2+ph);d=-1 if flip else 1;sign(c,x+d*158*s,y-685*s+b*14,s*.95,txt,b*.05);who(c,n,x,y+min(0,b)*5,s,t,'wave',expr,flip)
def bus(c,x,y,s,t,faces=True,crack=False,eggs=()):
    c.save();c.translate(x,y);c.scale(S(s),S(s));b=math.sin(t*14)*1.5;c.translate(0,b)
    shade(c,lambda:rrect(c,-620,-420,1240,370,40),lambda:c.rectangle(-700,-140,1400,120),hexc('e8e4da'),hexc('c8c2b4'),5)
    c.rectangle(-618,-190,1236,34);c.set_source_rgba(*hexc('3f6f8f'));c.fill()
    F=['rep1','rep2','rep3','rep4','rep2','rep1']
    for i in range(6):
        wx=-570+i*165;c.save();rrect(c,wx,-380,145,160,10);c.set_source_rgba(*hexc('33475c'));c.fill_preserve();c.clip()
        if faces:
            d=CAST[F[i]];c.save();c.translate(wx+72,-268);c.scale(1.05,1.05);rrect(c,-60,50,120,80,30);fs(c,d['shirt']);head(c,d,t,EXPR['worried'],blinkf(t,i));c.restore()
        c.rectangle(wx,-380,145,160);c.set_source_rgba(.7,.85,1,.13);c.fill();c.restore();rrect(c,wx,-380,145,160,10);stroke(c,5)
    rrect(c,450,-380,140,300,10);fs(c,hexc('8ab0c8'),5);c.move_to(520,-380);c.line_to(520,-80);stroke(c,5)
    for wx in(-400,360):
        c.new_path();c.arc(wx,-46,62,0,6.3);fs(c,hexc('26262c'),5);c.new_path();c.arc(wx,-46,28,0,6.3);fs(c,hexc('b4b8c0'))
    c.restore()
def egg(c,x,y,s=1):
    s=max(s,.001);c.save();c.translate(x,y);c.scale(S(s),S(s))
    for i in range(8):a=i*.785;r=40+(i*37%28);c.new_sub_path();c.arc(r*math.cos(a)*.9,r*math.sin(a)*.8,20,0,6.3)
    c.new_sub_path();c.arc(0,0,50,0,6.3);rrect(c,-30,20,18,100,9);rrect(c,14,20,14,70,7);c.set_source_rgba(.98,.97,.9,.92);c.fill();c.new_path();c.arc(4,-4,24,0,6.3);c.set_source_rgba(*hexc('f6b82e'));c.fill();c.restore()
def cracks(c,x,y,k,n=13,seed=2,R=700):
    r=random.Random(seed);c.new_path()
    for i in range(n):
        a=i*2*math.pi/n+r.uniform(-.15,.15);px,py=x,y;c.move_to(px,py);L=R*r.uniform(.5,1)*k
        for j in range(5):a+=r.uniform(-.25,.25);px+=math.cos(a)*L/5;py+=math.sin(a)*L/5;c.line_to(px,py)
    for q in(.16,.34):
        for i in range(n+1):
            a=i*2*math.pi/n;rr=R*q*k*r.uniform(.85,1.1);(c.move_to if i==0 else c.line_to)(x+rr*math.cos(a),y+rr*math.sin(a))
    c.set_source_rgba(1,1,1,.92);c.set_line_width(4);c.stroke()
def confetti(c,t,n=90,cols=(GOLD,CREAM,BURG)):
    for i in range(n):
        x=(i*197.3+math.sin(t*1.3+i)*40)%1920;y=(i*113.7+t*(110+i%60))%1140-30;c.save();c.translate(x,y);c.rotate(t*3+i);c.rectangle(-8,-5,16,10);c.set_source_rgba(*cols[i%len(cols)]);c.fill();c.restore()
def spot(c,x,y,r=330,a=.35):glow(c,x,y,r*.4,(1,.9,.65),a,3.4)
def bar(c,x,base,w,h,col,lab,val=None):
    rrect(c,x-w/2,base-h,w,max(h,1),6);fs(c,col,4);text_c(c,lab,x,base+48,34,WHITE)
    if val:text_c(c,val,x,base-h-22,54,GOLD)
def winbox(c,x,y,l,col,s=1):
    c.save();c.translate(x,y);c.scale(S(s),S(s));rrect(c,-46,-46,92,92,12);fs(c,col,4);text_c(c,l,0,20,56,WHITE);c.restore()
def ringbox(c,x,y,s,full=False,t=0):
    c.save();c.translate(x,y);c.scale(S(s),S(s));poly(c,[(-110,-20),(110,-20),(90,-150),(-90,-150)]);fs(c,hexc('4a1a24'),4);poly(c,[(-92,-28),(92,-28),(76,-138),(-76,-138)]);fs(c,CREAM,3)
    shade(c,lambda:rrect(c,-120,-20,240,110,10),lambda:c.rectangle(-130,50,260,60),hexc('5a2028'),hexc('42161e'),4)
    c.save();c.scale(1,.3);c.new_path();c.arc(0,0,74,0,6.3);c.restore();fs(c,hexc('2a0e14'),3)
    if full:ring(c,0,-60,.42,t)
    c.restore()
