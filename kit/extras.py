"""Shared people, props and sets from finished videos. Use with `from extras import *` in place of `from film import *`."""
from film import *
import random as _r
# ---------- colors, uniforms, people
BLUE=hexc('2a57a5');NAVY=hexc('1b2c52');SNOW=hexc('e6edf6');YEL=hexc('f2bd2e');GRN=hexc('2f7a4a');ORG=hexc('ee8434');AUO=hexc('dd6a2a');SIL=hexc('b8bec8');BLKC=hexc('24242a');BRN=hexc('5a3420');WHT=hexc('f1f3f6')
KIT['AUB']=(NAVY,WHT,AUO,WHT,WHITE,NAVY);KIT['TB']=(ORG,WHT,hexc('c8323a'),WHT,WHITE,ORG);KIT['RAI']=(BLKC,SIL,BLKC,SIL,WHITE,BLKC);KIT['SEA']=(hexc('2f5fa8'),SIL,hexc('3f8a5a'),SIL,WHITE,hexc('2f5fa8'));KIT['CIN']=(hexc('f1f1ee'),ORG,BLKC,WHT,BLKC,ORG);KIT['BAL']=KIT['AUB']
SUIT=lambda j,t,**k:dict(dict(shirt=hexc('f2efe8'),jacket=hexc(j),tie=hexc(t),pants=hexc(j)),**k)
BO=dict(skin='c',hair_col=BK)
add('bo',**BO,shirt=hexc('4a6a9a'),pants=hexc('3a3f4c'));add('bosuit',**SUIT('3a4256','c8642a',**BO));add('boaub',**BO,shirt=WHT,pants=WHT,cap=NAVY);add('bokc',**BO,shirt=WHT,pants=WHT,cap=BLUE);add('bokcs',**dict(SUIT('4a4a54','2a57a5',**BO),cap=BLUE));add('bomem',**BO,shirt=hexc('c9d2de'),pants=hexc('c9d2de'),cap=hexc('b8323a'));add('bosox',**BO,shirt=WHT,pants=WHT,cap=BLKC)
add('kidbo',skin='c',hair_col=BK,shirt=hexc('d8a03a'),pants=hexc('3a5a8a'),shoes=hexc('f0f0f0'),chibi=True)
add('mom',skin='c',hair='bun',hair_col=hexc('4a4240'),shirt=hexc('9a5a7a'),pants=hexc('5a3a52'),female=True)
add('culver',**SUIT('4a4438','ee8434',skin='d',hair_col=hexc('b0aaa2'),chubby=True));add('krue',**SUIT('5a4a3a','c8642a',skin='a',hair='slick',hair_col=hexc('7a5a3a')))
add('daughter',skin='d',hair='bun',hair_col=hexc('a87a4a'),shirt=hexc('5a8a94'),pants=hexc('3a3f4c'),female=True)
add('baird',skin='a',hair_col=hexc('6a4a30'),shirt=WHT,pants=WHT,cap=NAVY);add('commish',**SUIT('38445c','a8322c',skin='d',hair='bald',hair_col=hexc('b0aaa2'),glasses=True))
add('benn',skin='a',hair_col=hexc('7a5a3a'),shirt=ORG,pants=hexc('e6e0d0'),cap=WHT);add('gm',**SUIT('3a4a6a','2a57a5',skin='d',hair_col=hexc('6a5a4a')))
add('davis',skin='a',hair='slick',hair_col=hexc('8a6a4a'),shirt=hexc('f1f1f1'),jacket=hexc('d8dade'),pants=hexc('24242a'),glasses=True)
add('scout1',skin='a',hair_col=hexc('8a8078'),shirt=hexc('9ab0c4'),pants=hexc('5a5040'),cap=BLUE);add('scout2',skin='c',hair_col=BK,shirt=hexc('d8ccb0'),pants=hexc('3a3f4c'),mustache=True)
add('pitch',skin='a',hair_col=hexc('5a4030'),shirt=hexc('b9c0ca'),pants=hexc('b9c0ca'),cap=BLKC);add('fantb',skin='a',hair_col=hexc('6a4a30'),shirt=ORG,pants=hexc('4a4a54'),cap=WHT);add('fantb2',skin='e',hair='curly',hair_col=BK,shirt=ORG,pants=hexc('3a3f4c'),female=True)
add('press1',skin='a',hair_col=hexc('6a4a30'),shirt=hexc('d8ccb0'),jacket=hexc('6a6048'),pants=hexc('3a3a40'));add('press2',skin='e',hair_col=BK,shirt=hexc('e0e4ea'),jacket=hexc('4a5a4a'),pants=hexc('2e2e3a'))
# ---------- small drawing helpers
def circ(c,x,y,r,col,lw=4):c.new_path();c.arc(x,y,max(r,.01),0,6.3);fs(c,col,lw)
def at(c,x,y,s,fn,rot=0):
    if s<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(S(s),S(s));fn();c.restore()
def popat(c,t,t0,x,y,fn,s=1,rot=0):
    if t>t0:at(c,x,y,s*pop(t,t0),fn,rot)
def snow(c,t,n=130,a=.85):
    for i in range(n):
        d=.5+(i%7)/7;c.new_path();c.arc((i*173.7-t*70*d+math.sin(t+i)*20)%2160-120,(i*97.3+t*150*d)%1250-80,1.8+2.8*d,0,6.3);c.set_source_rgba(1,1,1,a*d*.8);c.fill()
def truck(c,x,y,s=1,t=0,lights=False,flip=False,moving=False):
    c.save();c.translate(x,y+(math.sin(t*17)*2 if moving else 0));c.scale(-s if flip else s,s);c.save();c.translate(0,4);c.scale(1,.06);c.new_path();c.arc(0,0,560,0,6.3);c.restore();c.set_source_rgba(0,0,0,.3);c.fill()
    if lights:
        g=cairo.LinearGradient(530,0,1050,0);g.add_color_stop_rgba(0,1,.93,.65,.5);g.add_color_stop_rgba(1,1,.93,.65,0);poly(c,[(530,-120),(1050,-250),(1050,30),(530,-80)]);c.set_source(g);c.fill()
    shade(c,lambda:rrect(c,-540,-420,790,340,12),lambda:c.rectangle(-560,-150,900,90),YEL,hexc('d09a1e'),5);c.rectangle(-538,-250,786,46);c.set_source_rgba(*GRN);c.fill()
    for i in range(1,7):c.move_to(-540+i*113,-418);c.line_to(-540+i*113,-82)
    stroke(c,2,hexc('b8861c'))
    shade(c,lambda:(c.move_to(268,-80),c.line_to(268,-370),c.line_to(420,-370),c.line_to(480,-230),c.line_to(540,-210),c.line_to(540,-80),c.close_path()),lambda:c.rectangle(260,-150,300,80),GRN,darker(GRN),5)
    poly(c,[(330,-345),(408,-345),(452,-235),(330,-235)]);fs(c,hexc('9cc4de' if lights or moving else '33475c'),4);rrect(c,508,-128,30,34,6);fs(c,hexc('fff0b0') if lights else hexc('8a8a80'),3)
    for wx in(-440,-330,150,330,460):
        circ(c,wx,-46,48,hexc('24242a'),4);circ(c,wx,-46,20,hexc('b4b8c0'),3)
        if moving:a=t*9;c.move_to(wx-16*math.cos(a),-46-16*math.sin(a));c.line_to(wx+16*math.cos(a),-46+16*math.sin(a));stroke(c,4)
    c.restore()
def box(c,x,y,w,lab='',s=1,h=None,op=False):
    h=h or w*.72
    def f():
        shade(c,lambda:rrect(c,-w/2,-h,w,h,5),lambda:c.rectangle(w*.22,-h,w,h),hexc('c8965a'),hexc('a87a44'),4)
        if op:poly(c,[(-w/2,-h),(-w/2-40,-h-46),(-w/2+w*.4,-h-30),(-w/2+w*.45,-h)]);fs(c,hexc('b8864c'));poly(c,[(w/2,-h),(w/2+40,-h-46),(w/2-w*.4,-h-30),(w/2-w*.45,-h)]);fs(c,hexc('b8864c'))
        else:c.rectangle(-w*.07,-h,w*.14,h*.4);c.set_source_rgba(*hexc('e6cf9a'));c.fill()
        if lab:text_c(c,lab,0,-h*.22,min(34,w/len(lab)*1.25))
    at(c,x,y,s,f)
def clock(c,x,y,r,h,m,s=1):
    def f():
        circ(c,0,0,r,CREAM,8)
        for i in range(12):a=i*math.pi/6;c.move_to(math.cos(a)*r*.82,math.sin(a)*r*.82);c.line_to(math.cos(a)*r*.93,math.sin(a)*r*.93)
        stroke(c,5);a=(h%12+m/60)*math.pi/6-math.pi/2;c.move_to(0,0);c.line_to(math.cos(a)*r*.5,math.sin(a)*r*.5);stroke(c,13);a=m*math.pi/30-math.pi/2;c.move_to(0,0);c.line_to(math.cos(a)*r*.76,math.sin(a)*r*.76);stroke(c,8,RED);circ(c,0,0,r*.06,LINE,2)
    at(c,x,y,s,f)
def phone(c,x,y,s=1,rot=.25):
    def f():
        c.move_to(0,-48);c.curve_to(34,-30,34,30,0,48);stroke(c,26);c.move_to(0,-48);c.curve_to(34,-30,34,30,0,48);stroke(c,18,hexc('d8d0c0'))
        for q in(-50,50):rrect(c,-24,q-15,38,30,9);fs(c,hexc('d8d0c0'),4)
    at(c,x,y,s,f,rot)
def cam(c,x,y,s,t,ph=0):
    def f():
        rrect(c,-46,-30,92,62,8);fs(c,hexc('2a2a32'),4);circ(c,0,2,22,hexc('8aa8c0'),4);rrect(c,-20,-52,40,24,4);fs(c,hexc('d8dce4'),3)
        if (t*1.3+ph)%1<.09:glow(c,0,-40,60,(1,1,1),.9,4)
    at(c,x,y,s,f)
def drum(c,x,y,s,lab=''):
    def f():
        shade(c,lambda:rrect(c,-95,-95,190,190,95),lambda:c.rectangle(30,-100,80,200),hexc('f4f1e8'),hexc('d8d2c4'),5);c.new_path();c.arc(0,0,94,0,6.3);stroke(c,14,BLUE);c.new_path();c.arc(0,0,103,0,6.3);stroke(c,4)
        if lab:text_c(c,lab,0,12,34,BLUE)
    at(c,x,y,s,f)
def horn(c,x,y,s,rot=0):
    def f():
        c.move_to(-70,0);c.line_to(50,0);stroke(c,20);c.move_to(-70,0);c.line_to(50,0);stroke(c,12,GOLD);poly(c,[(44,-8),(100,-42),(100,42),(44,8)]);fs(c,GOLD,4);rrect(c,-40,-4,60,34,14);stroke(c,8,GOLD)
        for q in(-26,-8,10):c.move_to(q,-4);c.line_to(q,-26);stroke(c,7,hexc('d8d0b0'))
    at(c,x,y,s,f,rot)
def band(c,t,x0=300,n=6,gap=260,y=1040,s=1.05,march=True,expr='happy'):
    for i in range(n):
        x=x0+i*gap;b=abs(math.sin(t*4+i*.5))*14 if march else 0;who(c,'band%d'%(i%4),x,y-b,s,t,'hold',expr)
        if i%3==1:drum(c,x+6,y-b-270*s,.95*s)
        else:horn(c,x+72*s,y-b-455*s,.8*s,-.12)
def shirt(c,x,y,s,num='',col=BLUE,rot=0,hang=True):
    def f():
        p=lambda:(c.move_to(-50,-80),c.line_to(50,-80),c.line_to(112,-30),c.line_to(82,14),c.line_to(60,-2),c.line_to(60,110),c.line_to(-60,110),c.line_to(-60,-2),c.line_to(-82,14),c.line_to(-112,-30),c.close_path())
        if hang:c.move_to(0,-80);c.line_to(0,-112);stroke(c,6,hexc('b8b8bc'))
        shade(c,p,lambda:c.rectangle(18,-90,120,220),col,darker(col),4)
        if num:text_c(c,num,0,50,62 if len(num)<3 else 34,WHITE if col!=WHITE+(1,) else BLUE)
    at(c,x,y,s,f,rot)
def pads(c,x,y,s=1):
    def f():
        for d in(-1,1):c.save();c.scale(d,1);shade(c,lambda:(c.move_to(4,-40),c.curve_to(60,-66,112,-40,120,14),c.line_to(74,24),c.line_to(66,58),c.line_to(6,58),c.close_path()),lambda:c.rectangle(60,-70,80,140),hexc('eef0f4'),hexc('c8ced8'),4);c.restore()
    at(c,x,y,s,f)
def news(c,x,y,s,head,rot=0,sub=3):
    def f():
        shadow_rect(c,-260,-190,520,380,4);rrect(c,-260,-190,520,380,4);fs(c,hexc('ece6d6'),4);font(c,58);text_c(c,head,0,-104,58*min(1,450/c.text_extents(head).width));c.move_to(-230,-76);c.line_to(230,-76);stroke(c,4);rrect(c,-230,-54,210,150,2);fs(c,hexc('a8a498'),3)
        for i in range(7):c.rectangle(6,-50+i*30,220 if i%3 else 170,9)
        for i in range(2):c.rectangle(-230,118+i*28,210,9)
        c.set_source_rgba(.4,.38,.35,.7);c.fill()
    at(c,x,y,s,f,rot)
def helm(c,x,y,s,kit='BAL'):at(c,x,y,s,lambda:helmet(c,kit))
def dome(c,x,y,s=1,built=1.,crane=False,t=0):
    def f():
        def roof():c.move_to(-420,-190);c.curve_to(-300,-400,300,-400,420,-190);c.close_path()
        c.save();c.rectangle(-460,-460,920*built+0,600);c.clip();shade(c,roof,lambda:c.rectangle(120,-420,340,300),hexc('eef1f6'),hexc('ccd4e0'),5)
        for i in range(-3,4):c.move_to(i*110,-190);c.curve_to(i*105,-260,i*80,-320,i*50,-346)
        stroke(c,3,hexc('aab4c4'));c.restore()
        if built<1:
            for i in range(-3,4):c.move_to(i*110+30,-190);c.curve_to(i*105+30,-260,i*80+20,-320,i*50+10,-346)
            stroke(c,7,hexc('b8803a'))
        shade(c,lambda:rrect(c,-450,-200,900,200,6),lambda:c.rectangle(180,-210,300,220),hexc('c8866a'),hexc('a86a52'),5)
        for i in range(8):rrect(c,-415+i*108,-160,74,100,4);fs(c,hexc('8ab4d0'),3)
        if crane:
            c.move_to(520,0);c.line_to(520,-520);c.move_to(300,-500);c.line_to(640,-500);c.move_to(520,-560);c.line_to(330,-500);stroke(c,12,YEL);h=60+30*math.sin(t);c.move_to(350,-500);c.line_to(350,-500+h);stroke(c,4);rrect(c,310,-500+h,80,18,3);fs(c,hexc('8a94a4'),3)
    at(c,x,y,s,f)
def judge(c,x,y,s,t,*a,**k):
    who(c,'judge',x,y,s,t,*a,**k);rrect(c,560,430,800,380,8);fs(c,hexc('7a4a2c'));rrect(c,530,400,860,46,6);fs(c,hexc('9a6440'));c.new_path();c.arc(960,620,86,0,6.3);fs(c,hexc('c8a24a'));c.save();c.translate(960,625);c.scale(.62,.62);icon(c,10,0,0,0,'scale');c.restore()
def house(c,x,y,s,col='c8a07a'):
    def f():
        rrect(c,-190,-230,380,230,4);fs(c,hexc(col),5);poly(c,[(-230,-226),(0,-380),(230,-226)]);fs(c,hexc('7a4a42'),5);rrect(c,-40,-130,80,130,4);fs(c,hexc('5a3a2a'),4)
        for q in(-130,80):rrect(c,q,-170,70,64,3);fs(c,hexc('ffe0a0'),4)
    at(c,x,y,s,f)
def cactus(c,x,y,s):
    def f():
        for a,b in(((0,0),(0,-260)),((-70,-190),(-70,-120)),((-70,-120),(0,-110)),((70,-220),(70,-150)),((70,-150),(0,-140))):c.move_to(*a);c.line_to(*b);stroke(c,50)
        for a,b in(((0,0),(0,-260)),((-70,-190),(-70,-120)),((-70,-120),(0,-110)),((70,-220),(70,-150)),((70,-150),(0,-140))):c.move_to(*a);c.line_to(*b);stroke(c,40,hexc('4a8a5a'))
    at(c,x,y,s,f)
def door(c,x,y,lab,inner,k=1,shut=0):
    """a framed view of a city. shut 0..1 closes it."""
    def f():
        rrect(c,-300,-330,600,620,12);fs(c,hexc('6a4a34'),6);c.save();rrect(c,-276,-306,552,572,6);c.clip();inner()
        if shut>0:c.rectangle(-276,-306,552*shut,572);c.set_source_rgba(*hexc('3a2a28'));c.fill();c.move_to(-276+552*shut,-306);c.line_to(-276+552*shut,266);stroke(c,8)
        c.restore();rrect(c,-276,-306,552,572,6);stroke(c,5);rrect(c,-230,300,460,84,10);fs(c,CREAM,5);text_c(c,lab,0,358,46)
    at(c,x,y,k,f)
def phx(c):
    grad(c,-306,266,'f08a4a','ffd890',-300,600);circ(c,120,-120,60,hexc('fff0b0'),3);c.rectangle(-300,130,600,200);c.set_source_rgba(*hexc('c87a4a'));c.fill();cactus(c,-120,190,.9);cactus(c,150,220,.55)
def indy(c,b=.6):
    grad(c,-306,266,'6fa8de','dcecf6',-300,600);c.rectangle(-300,150,600,200);c.set_source_rgba(*hexc('6a9a5a'));c.fill();dome(c,-10,190,.56,b)
# ---------- sets
SK1=info('2a4478','0a1024');SK2=info('6a3a2a','1c0e0a');SK3=info('2f5a48','0c1a16');SK4=info('8a4a22','241008');SK5=info('3c3c48','101014')
def outside(m='day'):
    def f(c):street(c,MOODS[m],0);ground_street(c)
    return('out',m),f
DAY=outside('day');NIGHT=outside('night')
def _ball(night,crowd,wall):
    def f(c):
        if night:grad(c,-100,560,'0c1230','2a3768')
        else:grad(c,-100,560,'6fa8de','dcecf6');cloud(c,300,130,1.2,(1,1,1,.8));cloud(c,1500,90,1.3,(1,1,1,.8))
        r=_r.Random(7)
        c.rectangle(-300,270,2600,250);c.set_source_rgba(*hexc('4a5268' if night else '8a94a4'));c.fill()
        for y in range(292,510,27):
            for i in range(-8,76):
                if r.random()>crowd:continue
                x=i*30+(15 if (y//27)%2 else 0);rrect(c,x-10,y,20,20,6);c.set_source_rgba(*hexc(r.choice(['2a57a5','f1f3f6','c4705a','e8d8b8','6a7a8a','8a9ab0'])));c.fill();c.new_path();c.arc(x,y-5,7.5,0,6.3);c.set_source_rgba(*hexc(r.choice(['e8b894','c98d68','8d5a3b','6b4430'])));c.fill()
        rrect(c,-300,505,2600,110,0);fs(c,hexc(wall),5);grad(c,612,1250,'4f9a4c' if not night else '2f6e42','2f6a34' if not night else '1c4a2c')
        poly(c,[(-300,1250),(-300,960),(700,800),(1220,800),(2300,960),(2300,1250)]);c.set_source_rgba(*hexc('b8824e' if not night else '8a6038'));c.fill()
        c.save();c.translate(960,905);c.scale(1,.2);c.new_path();c.arc(0,0,150,0,6.3);c.restore();c.set_source_rgba(1,1,1,.12);c.fill();poly(c,[(925,830),(995,830),(1005,845),(960,858),(915,845)]);fs(c,WHT,3)
    return('ball',night,crowd,wall),f
BB=_ball(False,.35,'1b2c52');BBN=_ball(True,.5,'1b2c52');BBE=_ball(False,0,'1b2c52');BBK=_ball(True,1,'2a57a5');BBM=_ball(False,.15,'a8443a');BBS=_ball(False,1,'24242a')
def _dug(c):
    grad(c,-100,420,'6fa8de','dcecf6');rrect(c,-300,330,2600,480,0);fs(c,hexc('4f6a52'),5)
    for i in range(-2,17):c.move_to(i*140,330);c.line_to(i*140,810)
    stroke(c,4,hexc('3f5642'));rrect(c,-300,300,2600,44,0);fs(c,NAVY,5);grad(c,808,1250,'a89a7a','6a5e48')
DUG=('dug',),_dug
def _dugin(c):
    grad(c,-100,800,'2e3a58','46587e');rrect(c,-300,60,2600,60,0);fs(c,hexc('1a2342'),5)
    for x in(120,900,1680):rrect(c,x,120,36,680,3);fs(c,hexc('27324f'),4)
    rrect(c,-300,690,2600,40,6);fs(c,hexc('a87a4a'),5);rrect(c,-300,560,2600,30,6);fs(c,hexc('a87a4a'),5);floor(c,'8a8074','5a5248')
DGI=('dugin',),_dugin
def _tar(c):
    grad(c,-100,700,'f0a868','fbe6c0');cloud(c,400,180,1.4,(1,1,1,.6));cloud(c,1500,130,1.1,(1,1,1,.6))
    for x in(100,1750):
        c.move_to(x,700);c.curve_to(x+10,560,x-10,480,x+16,400);stroke(c,20,hexc('6a4a30'))
        for a in(-2.7,-2.1,-1.2,-.5,0.1):c.move_to(x+16,400);c.curve_to(x+16+70*math.cos(a),390+80*math.sin(a),x+16+110*math.cos(a),400+80*math.sin(a),x+16+150*math.cos(a),440+90*math.sin(a));stroke(c,18,hexc('3f7a4a'))
    grad(c,700,1250,'8a8e98','5a5e68');c.move_to(-300,700);c.line_to(2300,700);stroke(c,4)
    for i in range(-1,9):c.rectangle(i*270,920,150,12);c.set_source_rgba(*hexc('f2d060',.8) if False else (.95,.82,.38,.8));c.fill()
TAR=('tar',),_tar
def _sky(c):
    grad(c,-100,1250,'4f8fd0','e6f1f8')
    for x,y,s in((240,860,2),(900,1010,2.4),(1600,900,2.1)):cloud(c,x,y,s,(1,1,1,.85))
SKY=('sky',),_sky
def _tun(c):
    grad(c,-100,1250,'15171f','2c303c');poly(c,[(-300,1250),(620,760),(1300,760),(2300,1250)]);fs(c,hexc('5a5e68'),5);rrect(c,620,300,680,462,60);fs(c,hexc('2f7a46'),8);c.save();rrect(c,624,304,672,454,56);c.clip();c.rectangle(600,300,700,190);c.set_source_rgba(*hexc('8a94b4'));c.fill()
    r=_r.Random(3)
    for i in range(300):c.new_path();c.arc(r.uniform(620,1300),r.uniform(310,485),7,0,6.3);c.set_source_rgba(*hexc(r.choice(['2f5fa8','f1f3f6','c4705a','3f8a5a','e8b894'])));c.fill()
    for i in range(6):c.move_to(960+(i-2.5)*70,490);c.line_to(960+(i-2.5)*230,770)
    stroke(c,5,(1,1,1,.6));c.restore()
    for a,b in(((620,310),(-300,-60)),((1300,310),(2300,-60))):c.move_to(*a);c.line_to(*b);stroke(c,6)
TUN=('tun',),_tun
def _cur(c):
    grad(c,-100,800,'2c3f66','48629a')
    for i in range(-3,26):
        g=cairo.LinearGradient(i*84,0,i*84+84,0);g.add_color_stop_rgba(0,0,0,0,.28);g.add_color_stop_rgba(.5,1,1,1,.06);g.add_color_stop_rgba(1,0,0,0,.28);c.rectangle(i*84,-100,84,900);c.set_source(g);c.fill()
    rrect(c,-300,-20,2600,70,0);fs(c,hexc('22314f'),5);floor(c,'8a6a4a','54402e')
CUR=('cur',),_cur
# ---------- more props
def jet(c,x,y,s,t=0,rot=0,flip=False,prop=True):
    def f():
        c.scale(-1 if flip else 1,1);b=math.sin(t*3)*6;c.translate(0,b)
        poly(c,[(-330,-20),(-420,-170),(-340,-170),(-240,-40)]);fs(c,ORG,5)
        shade(c,lambda:(c.move_to(-360,-20),c.curve_to(-300,-80,200,-90,300,-60),c.curve_to(380,-40,420,0,420,14),c.curve_to(400,50,-200,60,-360,-20),c.close_path()),lambda:c.rectangle(-400,10,900,80),WHT,hexc('c8d0dc'),5)
        c.move_to(-330,-4);c.line_to(410,6);stroke(c,9,ORG)
        for i in range(6):rrect(c,-150+i*66,-52,34,30,10);fs(c,hexc('6a94b4'),4)
        poly(c,[(290,-56),(345,-40),(372,-18),(300,-20)]);fs(c,hexc('6a94b4'),4);rrect(c,-270,-70,130,50,24);fs(c,hexc('d8dee6'),5);poly(c,[(40,20),(110,20),(-60,130),(-130,130)]);fs(c,hexc('d8dee6'),5)
    at(c,x,y,s,f,rot)
def bat(c,x,y,a,s=1,col='c8965a'):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.move_to(-7,20);c.line_to(-9,-90);c.curve_to(-20,-150,-22,-240,-14,-262);c.curve_to(-6,-274,6,-274,14,-262);c.curve_to(22,-240,20,-150,9,-90);c.line_to(7,20);c.close_path();fs(c,hexc(col),4);circ(c,0,22,11,hexc(col),4);c.restore()
def bball(c,x,y,r=18):
    circ(c,x,y,r,WHT,3)
    for d in(-1,1):c.new_path();c.arc(x+d*r*1.15,y,r*.8,2.2 if d>0 else -.9,4.1 if d>0 else .9);stroke(c,2.5,(.8,.2,.2,1))
def num(*a,**k):pass  # numbers are drawn by who() below
_who=who
JN={'boaub':('AU',NAVY,56),'baird':('AU',NAVY,56),'bokc':('16',BLUE,70),'bosox':('8',BLKC,74)}
def who(c,n,x,y=1035,s=1.2,t=0,pose='idle',expr='neutral',flip=False,to=None,k=0,**kw):
    _who(c,n,x,y,s,t,pose,expr,flip,to=to,k=k,**kw)
    if n in JN and pose!='cross':q=JN[n];text_c(c,q[0],x-(-6 if flip else 6)*s,y-318*s,q[2]*s,q[1])
_bub=bubble
def bubble(c,t,t0,t1,x,y,txt,tip=None,size=34,maxw=620):_bub(c,t,t0,t1,x,y,txt,(tip[0]-x,tip[1]-y) if tip else None,size,maxw)
def batter(c,n,x,y,s,t,ts,expr='neutral',txt='',col=NAVY,flip=False):
    """ts = time of the swing"""
    d=-1 if flip else 1;k=clamp((t-ts)/.16);p='hold' if t<ts else 'present'
    if t<ts:who(c,n,x,y,s,t,'hold',expr,flip);bat(c,x+d*45*s,y-265*s,d*(.35+.08*math.sin(t*5)),s)
    else:who(c,n,x,y,s,t,'present',expr,flip,k=1);bat(c,x+d*195*s,y-338*s,d*lerp(.35,1.9,ease(k)),s)
    if txt:num(c,x-d*6*s,y,s,txt,col,58)
def pick(c,x,y,s,top,big,col=CREAM,sub='',rot=0):
    def f():shadow_rect(c,-150,-190,300,380,16);rrect(c,-150,-190,300,380,16);fs(c,col,6);dk=col not in(NAVY,BLKC,BLUE);q=LINE if dk else WHITE;text_c(c,top,0,-120,40,q);text_c(c,big,0,40,min(120,430/max(1,len(big))),q);(text_c(c,sub,0,140,min(38,460/max(1,len(sub))),q) if sub else None)
    at(c,x,y,s,f,rot)
def cup(c,x,y,s):
    def f():
        rrect(c,-80,40,160,70,6);fs(c,hexc('4a3226'),5);b=hexc('b8843a')
        for a,q,w in(((0,-40),(-40,40),30),((0,-40),(44,34),30),((0,-130),(0,-40),46),((4,-116),(78,-150),20),((-4,-112),(-50,-60),20)):c.move_to(*a);c.line_to(*q);stroke(c,w+8);c.move_to(*a);c.line_to(*q);stroke(c,w,b)
        circ(c,4,-170,28,b,4)
    at(c,x,y,s,f)
def plate(c,x,y,s,l,col=CREAM,w=420,size=60):at(c,x,y,s,lambda:(shadow_rect(c,-w/2,-60,w,120,14),rrect(c,-w/2,-60,w,120,14),fs(c,col,5),text_c(c,l,0,size*.35,size,LINE if col in(CREAM,GOLD,YEL,WHT,ORG,SIL) else WHITE)))
def screen(c,x,y,s,fn):
    def f():
        rrect(c,-520,-340,1040,640,36);fs(c,hexc('3a2e28'),7);c.save();rrect(c,-480,-300,960,560,26);c.clip();fn();c.restore();rrect(c,-480,-300,960,560,26);stroke(c,6);c.move_to(-60,-340);c.line_to(-240,-470);c.move_to(60,-340);c.line_to(240,-470);stroke(c,9,hexc('9aa0aa'))
    at(c,x,y,s,f)
def bg_in(c,b,s=.5):
    c.save();c.scale(s,s);c.translate(-1080,-607);c.set_source_surface(bgsurf(*b),0,0);c.paint();c.restore()
def heart(c,x,y,s,col=RED):at(c,x,y,s,lambda:(c.move_to(0,40),c.curve_to(-90,-20,-50,-80,0,-36),c.curve_to(50,-80,90,-20,0,40),c.close_path(),fs(c,tuple(col[:3])+(1,),5)))
# ---------- map
def ll(lo,la):return 560+(lo+88.6)*92,60+(35.2-la)*96
ST={'ALABAMA':((-88.2,35),(-85.6,35),(-85.1,32.3),(-85,31),(-87.6,31),(-87.5,30.3),(-88.4,30.4),(-88.45,32)),'GEORGIA':((-85.6,35),(-83.1,35),(-81.1,32.1),(-81.4,30.7),(-82.2,30.6),(-84.9,30.7),(-85,31),(-85.1,32.3)),
 'FLORIDA':((-87.6,31),(-85,31),(-84.9,30.7),(-82.2,30.6),(-81.4,30.7),(-80.1,28.6),(-80.1,26),(-80.9,25.2),(-81.8,26.1),(-82.8,27.8),(-82.8,29),(-84,30.1),(-85.3,29.7),(-87.5,30.3))}
SL={'ALABAMA':(-86.8,33.4),'GEORGIA':(-83.4,33),'FLORIDA':(-81.6,28.5)}
AU=(-85.5,32.6);TP=(-82.45,27.95)
def semap(c):
    for n,p in ST.items():poly(c,[ll(*q) for q in p]);fs(c,hexc('5a7a9a'),5)
    for n,(a,b) in SL.items():x,y=ll(a,b);text_c(c,n,x,y,32,(1,1,1,.8))
    for n,p,dx in(('AUBURN',AU,-120),('TAMPA',TP,-120)):x,y=ll(*p);circ(c,x,y,14,GOLD,4);rrect(c,x+dx-90,y-26,180,50,8);c.set_source_rgba(.05,.05,.1,.8);c.fill();text_c(c,n,x+dx,y+12,36,GOLD)

ballpark=_ball
def split(c,l,r):
    c.save();c.rectangle(-300,-200,1254,1600);c.clip();c.set_source_rgba(*l);c.paint();c.restore();c.save();c.rectangle(966,-200,1400,1600);c.clip();c.set_source_rgba(*r);c.paint();c.restore();c.rectangle(952,-200,16,1600);c.set_source_rgba(1,1,1,.85);c.fill()
def _leather(c,kit):
    """soft leather helmet, front view, no face mask"""
    h=KIT[kit][1]
    def cap():
        c.new_path();c.move_to(-56,-8);c.curve_to(-70,-92,70,-92,56,-8);c.curve_to(30,-26,-30,-26,-56,-8);c.close_path()
    for d in(-1,1):
        f=lambda:(c.new_path(),c.move_to(d*57,-14),c.curve_to(d*66,14,d*58,34,d*46,36),c.curve_to(d*38,30,d*40,6,d*42,-14),c.close_path());f();fs(c,darker(h,.8));c.new_path();c.arc(d*51,10,5,0,6.3);c.set_source_rgba(0,0,0,.55);c.fill()
    c.move_to(-46,34);c.curve_to(-34,66,34,66,46,34);stroke(c,6);c.move_to(-46,34);c.curve_to(-34,66,34,66,46,34);stroke(c,3,darker(h,.75))
    shade(c,cap,lambda:c.rectangle(18,-100,60,150),h,darker(h));c.save();cap();c.clip();r=tuple(min(1,q*1.45) for q in h[:3])+(1,)
    for w,cl in((13,darker(h,.5)),(7,r)):
        c.move_to(0,-90);c.line_to(0,-10);c.move_to(-28,-80);c.curve_to(-38,-56,-40,-36,-38,-6);c.move_to(28,-80);c.curve_to(38,-56,40,-36,38,-6);stroke(c,w,cl)
    c.restore()
    c.move_to(-56,-10);c.curve_to(-30,-28,30,-28,56,-10);stroke(c,13);c.move_to(-56,-10);c.curve_to(-30,-28,30,-28,56,-10);stroke(c,7,darker(h,.85))
def lcup(c,x,y,s,col='e8b83a',d='c8922a'):
    """two-handled loving cup"""
    g=hexc(col)
    def f():
        for k in(-1,1):c.new_path();c.arc(k*84,-60,40,0,6.3);stroke(c,20);c.new_path();c.arc(k*84,-60,40,0,6.3);stroke(c,11,g)
        shade(c,lambda:(c.move_to(-90,-130),c.line_to(90,-130),c.curve_to(86,0,50,50,14,60),c.line_to(14,110),c.line_to(-14,110),c.line_to(-14,60),c.curve_to(-50,50,-86,0,-90,-130),c.close_path()),lambda:c.rectangle(25,-140,90,260),g,hexc(d),6);rrect(c,-75,108,150,46,6);fs(c,hexc('4a3226'),6)
    at(c,x,y,s,f)
def old_era():
    """call at the top of shots.py for games before about 1950"""
    import fb;fb.MASK=False;fb.helmet=_leather
