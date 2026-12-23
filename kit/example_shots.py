from film import *

@shot(0,bg=N,z=(1,1.12),f=(960,500))
def _(c,t,s):
    yards(c)
    for i,(x,nm,sk) in enumerate(((330,'81','e'),(1590,'72','a'),(600,'28','c'),(1320,'44','e'))):player(c,'WAS',x,1000+20*(i>1),1.12,t,nm,sk,'up','happy',helm=i%2==0,seed=i)
    player(c,'WAS',960,1060,1.22,t,'17','e','up','happy',helm=False);trophy(c,960,222+math.sin(t*3)*8,1.0,t);confetti(c,t)
    yield
    fx('crowd',0);tag(c,t,.9,330,170,'JANUARY 31, 1988','the Super Bowl')
    if t>3.4:
        fx('thud',3.4);scoreboard(c,1500,200,'WASHINGTON',42,'DENVER',10,.68*pop(t,3.4),k=(t-3.4)/1)
@shot(1,bg=N,z=(1.02,1.14),f=(960,430))
def _(c,t,s):
    yards(c);spot(c,960,500);player(c,'WAS',960,1050,1.55,t,pose='hips',ball=False,**TR)
    yield
    tag(c,t,.4,1400,380,'TONY ROBINSON','quarterback, No. 16',rot=.05)
@shot(2,bg=DD,z=(1.02,1.1))
def _(c,t,s):
    o=t*430;yards(c,-o);runner(c,'DAL',330+t*40,1000,1.45,t*11,'54','c');runner(c,'DAL',620+t*30,960,1.3,t*11+2,'77','a')
    runner(c,'WAS',1230+t*30,1010,1.55,t*11.5,'16','e',ball=True)
    yield
    stamp(c,t,1.2,1360,220,'BEAT DALLAS ON NATIONAL TV',-.03,size=42)
@shot(3,bg=cell(),z=(1.0,1.13),f=(640,430),d=.25)
def _(c,t,s):
    tv(c,370,370,1.05,t);who(c,'tony',850,1040,1.35,t,'sad','sad',flip=True)
    yield
    bars(c);c.set_source_rgba(0,0,.05,.18);c.paint();tag(c,t,1.5,1500,820,'HIS OWN ACCOUNT','told to NPR in 2018',rot=.03)
@shot(4,5,bg=info('4a2430','160a12'))
def _(c,t,s):
    spot(c,960,480,340,.35)
    if t<s(5):ringbox(c,960,600,2.1)
    else:
        for i in range(7):
            k=pop(t,s(5)+i*.14);c.save();c.translate(240+i*240,850);c.scale(S(k),S(k));player(c,'GHOST' if i!=3 else 'WAS',0,100,.95,t,'16' if i==3 else '',['a','e','c','e','d','c','a'][i],'sad','sad',seed=i,helm=i!=3,mus=i==3);c.restore();ringbox(c,240+i*240,330,.62*k)
    yield
    if t<s(5):stamp(c,t,.55,960,240,'NO RING',-.04,size=70)
    else:
        for i in range(7):fx('pop',s(5)+i*.14)
@shot(6,bg=locker(),z=(1,1.09))
def _(c,t,s):
    for i,(n,x) in enumerate((('jacoby',1230),('grant',1460),('reg2',1690))):who(c,n,x,1040,1.2,t,'cross' if i!=1 else 'hips','angry',flip=True)
    for i,(x,nm,sk) in enumerate(((200,'39','e'),(430,'16','e'),(660,'14','a'))):player(c,'WAS',x,1040,1.12,t,nm,sk,'sad','worried',helm=False,mus=i==1,seed=i,hc=hexc('b98a4a') if i==2 else None)
    yield
    for i in range(3):
        fx('ding',.7+i*.35)
        if t>.7+i*.35:winbox(c,310+i*120,230,'W',hexc('3f8a5a'),pop(t,.7+i*.35))
    bigword(c,t,3.3,1450,240,'FURIOUS',92,RED)
@shot(7,8,bg=info('5a2430','14080e'),z=(1,1.06))
def _(c,t,s):
    spot(c,960,430,420,.42);ring(c,960,290+math.sin(t*1.5)*10,1.35*min(1,pop(t,.05,.5)),t)
    yield
    bigword(c,t,.15,960,800,'THE SUPER BOWL RINGS',74,WHITE,0,s(8)-.05);bigword(c,t,.6,960,900,'THAT TOOK 30 YEARS',88,GOLD,0,s(8)-.05)
    bigword(c,t,s(8)+.3,960,810,'You took his job. You won.',62,WHITE,0);bigword(c,t,s(8)+2.2,960,920,'DID YOU EARN IT?',104,GOLD,0)
@shot(9,bg=locker(),z=(1.0,1.1),f=(960,440))
def _(c,t,s):
    who(c,'reg3',620,1040,1.25,t,'hips','angry');who(c,'jacoby',960,1050,1.4,t,'cross','angry');who(c,'reg1',1300,1040,1.25,t,'hips','angry')
    yield
    bigword(c,t,1.7,960,200,'WHAT THEY WERE FIGHTING FOR',72,GOLD)
@shot(10,bg=OFF)
def _(c,t,s):
    who(c,'reg1',960,1040,1.25,t,'sad','sad');who(c,'owner1',350,1040,1.2,t,'cross','sly');who(c,'owner2',1570,1040,1.2,t,'present','happy',flip=True)
    for i in range(3):money(c,1330,620-i*30+math.sin(t*2)*6,.9)
    if t>2.6:
        for i in range(14):c.new_path();c.save();c.translate(480+i*31,690+math.sin(i*.24)*50);c.scale(1.5,.8);c.arc(0,0,13,0,6.3);c.restore();stroke(c,7,hexc('8a92a0'))
        padlock(c,690,745,.8*pop(t,2.6))
    yield
    tag(c,t,.4,960,170,'1987');tag(c,t,1.2,350,340,'HIS TEAM');tag(c,t,3.4,1570,340,'HIGHEST BIDDER',rot=.05)
    fx('lock',2.6)
@shot(11,12)
def _(c,t,s):
    for x,l,col,tt in((360,'OLD TEAM',BURG,.1),(1560,'NEW TEAM',hexc('2f5a8a'),.5)):
        k=pop(t,tt);c.save();c.translate(x,470);c.scale(S(k),S(k));rrect(c,-200,-150,400,300,24);fs(c,col,5);text_c(c,l,0,16,50,WHITE);c.restore()
    k=ease((t-.8)/1.2);player(c,'GHOST',lerp(560,960,k),700,.75,t,'24','c','idle')
    if t<s(12):
        if t>2.0:bigword(c,t,2.0,960,860,'OPTION 1:  MATCH THE OFFER',54,WHITE,0)
        if t>3.1:bigword(c,t,3.1,960,960,'OPTION 2:  TAKE DRAFT PICKS',54,GOLD,0)
    for i in range(3):
        q=ease((t-3.2-i*.2)/.8)
        if q>0:
            c.save();c.translate(lerp(1560,430+i*110,q),lerp(470,700,q)-120*math.sin(q*3.14));c.rotate((i-1)*.12);rrect(c,-62,-84,124,168,10);fs(c,CREAM,4);text_c(c,'PICK',0,-34,28,BURG);text_c(c,'#'+str(i+1),0,34,52);c.restore()
    yield
    if t>s(12):card(c,t,s(12)+.1,1320,860,'DRAFT PICKS',['Turns to choose new college players'],w=700)
    bigword(c,t,s(12)+2.6,560,920,'TEAMS HATE LOSING THEM',48,YW)
@shot(13,15,z=(1,1.03))
def _(c,t,s):
    n=int(500*ease((t-.2)/2.8));lit=t>s(15)+.2
    for i in range(500):
        if i>=n:break
        x=250+(i%40)*36.4;y=250+(i//40)*44
        if i==247 and lit:continue
        icon_man(c,x,y,1.25,hexc('8f93a8',.35 if lit else .95))
    if lit:
        x,y=250+(247%40)*36.4,250+(247//40)*44;k=pop(t,s(15)+.2);glow(c,x,y,60,(1,.8,.3),.8,3);icon_man(c,x,y,1.25+2.2*k,GOLD)
    yield
    if t<s(15):bigword(c,t,s(14)+1,960,150,'ABOUT 500 PLAYERS. 5 YEARS.',66,WHITE,0)
    fx('ding',s(15)+.2);bigword(c,t,s(15)+.2,960,150,'ONE OFFER FROM A NEW TEAM',70,GOLD,0);caption(c,t,s(14)+.2,99,"Source: the players' union",1010,32)
@shot(16,17,bg=facility())
def _(c,t,s):
    picket(c,'reg1',210,t,'FREE|AGENCY',ph=0);picket(c,'jacoby',640,t,'ON|STRIKE' if t>s(17) else 'FREE|AGENCY',ph=1);picket(c,'reg3',1070,t,'FREE|AGENCY',ph=2)
    if t>s(17):picket(c,'reg2',1500,t,'ON|STRIKE',ph=3)
    yield
    caption(c,t,1.1,s(17)-.1,'The right to choose where they worked',1000,48);stamp(c,t,s(17)+1.2,960,960,'STRIKE!',-.03,size=84);fx('crowd',s(17)+1)
@shot(18,19,bg=NE)
def _(c,t,s):
    yards(c);dim(c,.35)
    c.save();c.translate(960,900);football(c,0,0,.15,1.3);c.restore()
    yield
    tag(c,t,.4,330,200,'1982','the last strike');counter(c,t,s(19)+1.4,s(19)+4,960,480,0,57,'',230);bigword(c,t,s(19)+2,960,610,'DAYS WITH NO FOOTBALL',64)
@shot(20,bg=BR)
def _(c,t,s):
    glow(c,960,150,90,(1,.8,.45),.5,5);who(c,'owner2',480,1000,1.25,t,'point','sly');who(c,'owner1',960,1000,1.3,t,'cross','sly');who(c,'boss',1440,1000,1.25,t,'cross','sly')
    rrect(c,180,820,1560,60,16);fs(c,hexc('7a4a2c'),5);rrect(c,240,880,1440,240,0);fs(c,hexc('5a3420'),4)
    paper(c,960,800,300,120,'THE PLAN',1,.03)
    yield
    tag(c,t,.4,960,200,'THE OWNERS',rot=.03)
@shot(21,22,bg=N)
def _(c,t,s):
    yards(c);q=ease((t-s(22)+.1)/.9)
    for i,x in enumerate((320,640,960,1280,1600)):
        if q<1:
            c.push_group();player(c,'WAS',x,1030,1.1,t,str([28,81,17,44,72][i]),'aecec'[i],'hips');c.pop_group_to_source();c.paint_with_alpha(1-q*.9)
    yield
    bigword(c,t,.15,960,190,'THE GAMES WOULD GO ON',84,GOLD,0,s(22));bigword(c,t,s(22),960,190,'WITHOUT THE PLAYERS',84,RED,0);fx('whoosh',s(22))
@shot(23,24,bg=OFF)
def _(c,t,s):
    who(c,'owner2',620,1040,1.3,t,'idle','neutral',to='present',k=(t-1)/.5);who(c,'rep4',1290,1040,1.3,t,'idle','worried' if t<4 else 'happy',flip=True,to='present',k=(t-3.2)/.5)
    k=ease((t-3)/1.2);check(c,lerp(840,990,k),600,.55*min(1,pop(t,1.8)),'$1,000',to='CUT PLAYER')
    yield
    stamp(c,t,s(24)+.8,1500,190,'CUT',.08,size=60);card(c,t,s(24)+3.0,560,230,'THE DEAL',['Up to $1,000','Come back if there is a strike'],w=640)
@shot(25,bg=BRD)
def _(c,t,s):
    who(c,'beathard',560,1040,1.3,t,'hips');who(c,'casserly',1360,1040,1.3,t,'idle',flip=True,to='point',k=(t-3)/.5)
    yield
    tag(c,t,1.2,560,300,'BOBBY BEATHARD','general manager');tag(c,t,2.9,1360,300,'CHARLEY CASSERLY','his assistant',rot=.04);caption(c,t,4.7,99,'Tracking every player cut in the league',985,46)
@shot(26,27,bg=locker(False))
def _(c,t,s):
    q=t>s(27)
    for i,x in enumerate((360,660,960,1260,1560)):
        k=pop(t,.7+i*.22)
        if t>.7+i*.22:c.save();c.translate(x,1040);c.scale(S(k),S(k));player(c,'WAS',0,0,1.05,t,str([39,14,49,87,66][i]),'eadca'[i],'idle','neutral',helm=False,seed=i);c.restore()
    yield
    for i in range(5):fx('pop',.7+i*.22)
    bigword(c,t,1.2,960,110,'5 PLAYERS',92,GOLD,-.02,s(27));bigword(c,t,s(27)+.1,960,110,'WANTED: EVERYONE ELSE',80,WHITE,-.02)
@shot(28,bg=CLS)
def _(c,t,s):
    who(c,'cowne',760,1010,1.4,t,'idle','neutral',to='point',k=t/.5)
    for i in range(5):
        x=300+i*330;rrect(c,x-90,1000,180,120,8);fs(c,hexc('b8804a'),4);c.new_path();c.arc(x,930,52,0,6.3);fs(c,hexc(['3a2a22','8a5a30','1b1614','d0a860','5a3a22'][i]),4);rrect(c,x-60,970,120,60,24);fs(c,hexc(['5a9ad0','d84a3a','e8b83a','5a9a6a','a86ab0'][i]),4)
    yield
    tag(c,t,.3,1300,330,'JOHN COWNE','high school teacher, Virginia',rot=.04)
@shot(29,bg=OFF)
def _(c,t,s):
    who(c,'lane',760,1040,1.4,t,'hips','neutral');desk(c,1000,1060)
    yield
    tag(c,t,.3,420,300,'SKIP LANE','finance, Connecticut')
@shot(30,bg=STO)
def _(c,t,s):
    who(c,'guard',900,1000,1.4,t,'cross','neutral');rrect(c,-100,900,700,300,6);fs(c,hexc('8a9aa4'),5);rrect(c,-120,870,740,40,6);fs(c,hexc('d8dee2'),5)
    yield
    tag(c,t,.3,1340,850,'WILLARD SCISSUM','convenience store security guard',rot=.03)
@shot(31,bg=info('241a34','08060e'),z=(1,1.16),f=(960,480))
def _(c,t,s):
    glow(c,960,480,190,(1,.6,.25),.6,3.4);c.push_group();player(c,'WAS',960,1050,1.45,t,**TR);g=c.pop_group();c.set_source_rgb(.05,.03,.08);c.mask(g)
    yield
    fx('boom',.7);bigword(c,t,.75,960,180,'AND THEN...',80,WHITE)
@shot(32,bg=DU,z=(1,1.1))
def _(c,t,s):
    yards(c);player(c,'UT',760,1040,1.5,t,'12','e','idle','happy',helm=False,mus=True,to='up',k=(t-1.5)/.5)
    yield
    fx('crowd',.3);tag(c,t,.3,1330,260,'1985','Tennessee');tag(c,t,2.3,1330,420,'STAR QUARTERBACK',rot=.03)
@shot(33,bg=DU,z=(1,1.05))
def _(c,t,s):
    if t<2.9:
        yards(c,-t*380);runner(c,'UT',760+t*60,1010,1.6,t*11,'12','e',ball=True)
        for i in(0,1):runner(c,'NYG',330-i*130+t*30,1000-i*30,1.4,t*11+i*2,'5'+str(i+1),'ac'[i])
    else:
        dim(c,.55);k=pop(t,2.9,.4);c.save();c.translate(960,540);c.rotate(-.05);c.scale(S(k),S(k));shadow_rect(c,-300,-400,600,800,8,.4);rrect(c,-300,-400,600,800,8);fs(c,hexc('f0b04a'),5);c.save();rrect(c,-290,-390,580,780,6);c.clip();text_c(c,'SPORTS WEEKLY' if False else 'COVER STAR',0,-290,76,WHITE);player(c,'UT',0,560,1.55,t,'12','e','hips','happy',helm=False,mus=True);c.restore();text_c(c,'OCTOBER 1985',0,-235,30,WHITE);c.restore()
    yield
    if t<2.9:stamp(c,t,1.2,1420,200,'BEAT THE NO. 1 TEAM',.04,size=50)
    fx('paper',2.9);fx('shutter',3.2)
@shot(34,bg=stadium(False,.2,'e8802a'))
def _(c,t,s):
    yards(c);dim(c,.35);c.save()
    who(c,'tonycol',960,1040,1.4,t,'sad','sad')
    for d in(-1,1):c.move_to(960+d*150,1040);c.line_to(960+d*118,640);c.move_to(960+d*146,640);c.line_to(960+d*92,640);stroke(c,16,LINE);c.move_to(960+d*150,1040);c.line_to(960+d*118,640);c.move_to(960+d*146,640);c.line_to(960+d*92,640);stroke(c,9,hexc('d0a870'))
    rrect(c,968,850,56,74,10);fs(c,(1,1,1,1),4);c.restore()
    yield
    stamp(c,t,1.3,960,190,'KNEE INJURY. SEASON OVER.',-.03,size=54)
@shot(35,bg=(('st',),lambda c:(street(c,MOODS['night'],0),ground_street(c),streetlamp(c,1700))))
def _(c,t,s):
    who(c,'police',1220,1040,1.3,t,'hips','angry',flip=True);who(c,'tony',820,1040,1.3,t,'sad','sad')
    q=int(t*3)%2
    for i,(x,col) in enumerate(((330,(1,.15,.15)),(480,(.2,.4,1)))):
        if q==i:glow(c,x,830,80,col,.75,7)
    rrect(c,120,880,600,150,40);fs(c,hexc('28304a'),5);rrect(c,230,790,340,110,30);fs(c,hexc('28304a'),5);rrect(c,256,812,290,70,14);fs(c,hexc('7a94b0'),4);rrect(c,340,764,140,28,8);fs(c,hexc('d84a4a') if q==0 else hexc('4a6ae8'),4)
    for x in(230,610):c.new_path();c.arc(x,1030,54,0,6.3);fs(c,hexc('1c1c22'),4);c.new_path();c.arc(x,1030,24,0,6.3);fs(c,hexc('b4b8c0'))
    yield
    fx('siren',.3);tag(c,t,.4,1500,220,'JANUARY 1986','arrested');caption(c,t,2.2,99,'Accused of selling cocaine to an undercover officer',150,42) if False else None
@shot(36,bg=CRT)
def _(c,t,s):
    who(c,'judge',960,800,1.05,t,'idle');rrect(c,620,640,680,190,6);fs(c,hexc('8a5634'),5);who(c,'tony',430,1050,1.35,t,'sad','worried')
    yield
    fx('gavel',1.7);bubble(c,t,.3,1.75,600,240,'I am innocent.',tip=(-90,170),size=44) if False else None
    card(c,t,1.7,1440,700,'NO CONTEST',['Accepts a conviction','Does not admit guilt'],w=560)
@shot(37,bg=DLOW)
def _(c,t,s):
    yards(c);player(c,'VA',700,1040,1.4,t,'16','e','hips','neutral',mus=True);runner(c,'VA',1250+math.sin(t*.8)*120,980,1.1,t*8,'22','c');runner(c,'VA',1560+math.sin(t*.8+1)*90,950,1.0,t*8+1,'51','a')
    yield
    tag(c,t,.4,320,190,'FALL 1987');tag(c,t,1.7,1080,230,'STILL SERVING HIS SENTENCE','on a release program',rot=.02);caption(c,t,4.6,99,'Minor league football in Virginia',1005,46)
@shot(38,bg=info('4a2430','160a12'))
def _(c,t,s):
    k=ease((t-.8)/1.1);c.move_to(480,760);c.curve_to(760,560,1100,560,1400,640);stroke(c,14,hexc('6a4a58'))
    text_c(c,'MINOR LEAGUE',420,900,44,WHITE);text_c(c,'NFL',1500,900,70,GOLD)
    x=lerp(420,1500,k);player(c,'VA' if k<.5 else 'WAS',x,820-math.sin(k*3.14)*170,1.05,t,'16','e','hips','neutral' if k<.5 else 'happy',mus=True)
    if .4<k<.6:sparkle(c,x,420,180)
    yield
    fx('whoosh',.8);fx('ding',1.7);bigword(c,t,1.9,960,210,'WASHINGTON CALLS',88,GOLD)
@shot(39,41,bg=facility())
def _(c,t,s):
    for i,(n,x) in enumerate((('reg1',220),('jacoby',640),('grant',1090),('reg2',1530))):picket(c,n,x,t,('ON|STRIKE','UNION|YES','NO|SCABS','ON|STRIKE')[i],1060,1.08,ph=i)
    if t>s(40)-.05:dim(c,.6)
    yield
    if t<s(41):bigword(c,t,s(40),960,620,'SCABS',260,RED,-.05)
    else:card(c,t,s(41)-.1,960,540,'SCAB  (labor insult)',["Someone who takes a striker's job"],w=860,rot=-.02)
@shot(42,bg=facility(),z=(1,1.05))
def _(c,t,s):
    k=ease(t/2.6);bus(c,lerp(-700,620,k),985,1.0,t);picket(c,'grant',1430,t,'NO|SCABS',1050,1.05,flip=True);picket(c,'jacoby',1740,t,'ON|STRIKE',1060,1.08,flip=True,ph=1)
    yield
    fx('engine',0)
def busin(c,t):
    grad(c,-100,1200,'6a7078','42464e');c.save();rrect(c,120,150,1680,560,40);c.clip();s_=bgsurf(*facility());c.set_source_surface(s_,-120,-160);c.paint()
@shot(43,44,bg=info('5a6068','34383e'),z=(1,1.04))
def _(c,t,s):
    busin(c,t);T=(.35,.6,.85,1.4)
    who(c,'grant',640,960,1.2,t,'up','angry');who(c,'jacoby',1000,970,1.25,t,'up','angry');who(c,'reg3',1350,960,1.2,t,'up','angry')
    for i,(x,y) in enumerate(((430,330),(1190,290),(820,470),(1560,420))):
        q=(t-T[i])/.28
        if 0<q<1:c.save();c.translate(lerp(960,x,q),lerp(820,y,q));c.rotate(q*9);c.scale(.4+q,.5+q*1.2);c.arc(0,0,22,0,6.3);c.restore();fs(c,CREAM,3)
        if q>=1:egg(c,x,y+(q-1)*4,1.35)
    c.restore();rrect(c,120,150,1680,560,40);stroke(c,16,hexc('22262c'))
    for i,n in enumerate(('rep1','rep2','rep3','rep4')):
        d=CAST[n];x=330+i*420;c.save();c.translate(x,900+math.sin(t*5+i)*5);c.scale(2,2);rrect(c,-62,46,124,200,34);fs(c,d['shirt']);head(c,d,t,EXPR['shock'],False);c.restore()
    yield
    for q in T:fx('splat',q+.28)
@shot(45,bg=info('5a6068','34383e'),z=(1,1.08),f=(960,430))
def _(c,t,s):
    H=2.55;busin(c,t);k=ease((t-H+.45)/.45);who(c,'grant',960,1130,1.9,t,'idle','angry',to='point',k=ease(t/.8)*.5);c.restore()
    c.save();c.translate(1270,440);sc=lerp(.5,2.6,k)
    if t>H-.45:
        c.scale(sc,sc);rrect(c,-60,-50,120,100,34);fs(c,SK['e'],4)
        for i in range(4):rrect(c,-58+i*29,-54,29,46,12);fs(c,SK['e'],3)
        rrect(c,-66,-4,60,32,14);fs(c,darker(SK['e'],.9),3)
    c.restore()
    if t>H:c.save();rrect(c,120,150,1680,560,40);c.clip();c.set_source_rgba(.8,.92,1,.12);c.paint();cracks(c,1270,440,min(1,(t-H)/.09),R=1100);c.restore()
    rrect(c,120,150,1680,560,40);stroke(c,16,hexc('22262c'))
    yield
    flash(c,t,H);fx('smash',H);tag(c,t,.35,960,880,'DARRYL GRANT','defensive lineman, on strike')
@shot(46,47,bg=HOME)
def _(c,t,s):
    window(c,1250,160,380,300,MOODS['dusk'],t);frame_pic(c,300,220,240,180,hexc('8ab0c0'));who(c,'reg3',740,960,1.25,t,'think','worried');who(c,'mom',1130,960,1.2,t,'sad','sad',flip=True);table(c,420,1130,1000)
    for i in range(4):icon(c,t,s(47)+.3+i*.25,560+i*220,860,'bill',.6)
    yield
    if t>s(47):counter(c,t,s(47)+1.6,s(47)+4.2,960,190,0,45000,'-$',150,RED);caption(c,t,s(47)+2.6,99,'Average pay lost per striker',1010,46)
@shot(48,bg=info('3a2a34','120a10'))
def _(c,t,s):
    a=-.13*ease((t-.8)/1);c.save();c.translate(960,520);poly(c,[(-50,400),(50,400),(14,0),(-14,0)]);fs(c,hexc('8a6a2a'),4);c.rotate(-a);rrect(c,-620,-14,1240,28,10);fs(c,hexc('c8a24a'),4)
    who(c,'reg1',-480,-14,.62,t,'cross','angry');who(c,'jacoby',-330,-14,.65,t,'cross','angry')
    who(c,'owner1',520,-14,.65,t,'cross','sly');bus(c,300,-12,.2,t,False);c.restore()
    yield
    tag(c,t,.3,460,850,'STRIKERS');tag(c,t,1.4,1460,880,'OWNERS + REPLACEMENTS',rot=.04)
@shot(49,50,bg=info('5a6068','34383e'))
def _(c,t,s):
    grad(c,-100,1200,'6a7078','42464e')
    for i in range(4):rrect(c,90+i*450,120,390,330,30);fs(c,hexc('a8c8dc'),8);cloud(c,180+i*450-(t*30)%60,260,.8,(1,1,1,.7))
    for i,n in enumerate(('rep1','rep2','rep3','rep4')):
        x=300+i*440;rrect(c,x-170,520,340,640,50);fs(c,hexc('3a5470'),5);d=CAST[n];c.save();c.translate(x,600+math.sin(t*4+i)*4);c.scale(2.1,2.1);rrect(c,-66,48,132,240,38);fs(c,d['shirt']);head(c,d,t,EXPR['worried' if t<s(50) else 'happy'],blinkf(t,i));c.restore()
    yield
    if t<s(50):
        for i,l in enumerate(('CUT','OVERLOOKED','CUT','PASSED OVER')):stamp(c,t,1.0+i*.55,300+i*440,930,l,(-.08,.06,.07,-.05)[i],size=42)
    else:caption(c,t,s(50)+.8,99,'Kids looking for a chance',940,64,GOLD[:3])
@shot(51,bg=locker())
def _(c,t,s):
    who(c,'jacoby',330,1040,1.15,t,'cross','angry');who(c,'grant',560,1040,1.1,t,'hips','angry')
    for i,x in enumerate((1370,1600)):player(c,'WAS',x,1040,1.08,t,('14','39')[i],'ae'[i],'idle','worried',helm=False,seed=i,flip=True)
    spot(c,960,560,200,.25);who(c,'gibbs',960,1050,1.4,t,'shrug' if t>1.7 else 'hips','worried')
    yield
    tag(c,t,.5,960,170,'JOE GIBBS','head coach')
@shot(52,53,bg=locker())
def _(c,t,s):
    for i,(n,x) in enumerate((('reg1',1080),('reg3',1310),('jacoby',1560),('reg2',1790))):who(c,n,x,1040,1.1,t,'idle' if t<s(53) else 'cross','neutral',flip=True)
    who(c,'gibbs',420,1050,1.4,t,'idle','neutral',to='present',k=(t-3.8)/.5)
    yield
    tag(c,t,4.0,1560,330,'JOE JACOBY','remembered it',rot=.04);bubble(c,t,5.35,s(53)+.5,760,210,'Whatever you all decide to do, do it together.',tip=(-230,190),size=46,maxw=620)
    fx('ding',s(53))
@shot(54,55,z=(1,1.02))
def _(c,t,s):
    q=ease((t-1.8)/1.4);c.rectangle(1270,170,10,720);c.set_source_rgba(*YW,.9);c.fill();c.save();c.translate(1275,150);text_c(c,'PICKET LINE',0,0,34,YW);c.restore()
    for i in range(200):
        x=170+(i%20)*52;y=250+(i//20)*66;cr=(i*7)%20<3
        if cr:x=lerp(x,1340+(i*31%7)*66,q);y=lerp(y,260+(i*17%30)*20,q)
        icon_man(c,x,y,1.6,hexc('e06a5a') if cr and q>.05 else hexc('9aa0b8'))
    yield
    if t<s(55):bigword(c,t,1.4,1560,980,'ABOUT 15%',88,RED,0)
    else:
        c.set_source_rgba(.05,.02,.05,.72);c.paint();bigword(c,t,s(55)+.1,960,330,'WASHINGTON',90,WHITE,0);bigword(c,t,s(55)+.9,960,700,'0',380,GOLD,0);bigword(c,t,s(55)+1.2,960,850,'players crossed',64,WHITE,0)
@shot(56,57,bg=locker(True,True),z=(1.0,1.12),f=(960,520))
def _(c,t,s):
    spot(c,960,600,220,.4);who(c,'gibbs',960,1040,1.3,t,'sad','worried')
    yield
    if t>s(57):
        for i in range(5):
            k=pop(t,s(57)+.3+i*.12);c.save();c.translate(560+i*200,190);c.scale(S(k),S(k));star(c,0,0,60,hexc('5a5464'));c.move_to(-46,-46);c.line_to(46,46);stroke(c,12,RED);c.restore();fx('pop',s(57)+.3+i*.12)
@shot(58,59,bg=PB)
def _(c,t,s):
    who(c,'gibbs',420,1050,1.35,t,'idle','neutral',to='present',k=t/.5);k=ease((t-.8)/1.2);h=lerp(330,46,k);x=1060
    if t<s(59):
        rrect(c,x-190,960-h,400,h,8);fs(c,CREAM,4)
        for i in range(int(h/14)):c.move_to(x-186,960-h+i*14);c.line_to(x+206,960-h+i*14)
        stroke(c,1.6,hexc('b8a88e'));rrect(c,x-200,960-h-22,420,30,6);fs(c,BURG,4);rrect(c,x-200,952,420,22,6);fs(c,BURG,4);tag(c,t,.4,x+10,960-h-90,'PLAYBOOK',rot=0)
    else:
        for i,(xx,n,sk) in enumerate(((1000,'14','a'),(1290,'39','e'),(1580,'49','c'))):player(c,'WAS',xx,1040,1.1,t,n,sk,'hips','neutral',helm=False,seed=i,flip=True)
    yield
    fx('whoosh',.8);stamp(c,t,s(59)+2,960,300,'THESE GAMES COUNT',-.03,size=66)
@shot(60,bg=D)
def _(c,t,s):
    yards(c)
    for i in range(3):player(c,'WAS',230+i*250,1040,1.12,t,('14','39','87')[i],'aee'[i],'hips','neutral',seed=i);player(c,'STL',1190+i*250,1040,1.12,t,('15','56','72')[i],'eca'[i],'cross','angry',flip=True,seed=i+4)
    yield
    tag(c,t,.3,330,170,'GAME 1','October 4, 1987');fx('crowd',.2);bigword(c,t,1,960,330,'VS',110,GOLD);tag(c,t,3.1,1500,170,'ST. LOUIS','14 regulars back',rot=.04)
@shot(61,bg=D,z=(1,1.04))
def _(c,t,s):
    yards(c);p=t%1.95;q=clamp((p-.45)/.8);ar=lerp(2.7,-1.1,ease((p-.3)/.22));runner(c,'WAS',330,1010,1.5,.3,'14','a',arm=(ar,-.7*(1-ease((p-.3)/.2))),still=True,lean=.08)
    x=1180+p*190;runner(c,'WAS',x,1000,1.5,t*11,'89','e',arm=(-2.3,-.3) if p<1.25 else None,ball=p>1.25);runner(c,'STL',x-260,990,1.4,t*11+1,'23','c')
    if .45<p<1.25:bx,by=arc((420,610),(1180+1.25*190+70,560),300,q);football(c,bx,by,-.5+q*1.1,1)
    yield
    tag(c,t,.3,330,330,'ED RUBBERT','quarterback');tag(c,t,1.75,1330,330,'ANTHONY ALLEN','receiver',rot=.04)
    fx('whoosh',.45);fx('whoosh',2.4)
@shot(62,bg=D)
def _(c,t,s):
    yards(c);player(c,'WAS',560,1040,1.5,t,'89','e','up','happy');
    yield
    counter(c,t,.6,3.2,1290,430,0,255,'',260);bigword(c,t,1.4,1290,540,'RECEIVING YARDS',58,WHITE,0);stamp(c,t,3.4,1290,720,'TEAM RECORD',-.04,size=64)
@shot(63,bg=D)
def _(c,t,s):
    yards(c)
    for i in range(4):player(c,'WAS',300+i*440,1050,1.05,t,('14','89','39','87')[i],'aeea'[i],'up','happy',seed=i)
    yield
    dim(c,.2);scoreboard(c,960,215,'WASHINGTON',28,'ST. LOUIS',21,1.1*pop(t,.2),k=(t-.3)/.9);fx('crowd',.8)
@shot(64,66,bg=DP)
def _(c,t,s):
    yards(c);runner(c,'GHOST',500+t*70,900,.8,t*9,'31','c',ball=True);runner(c,'GHOST',330+t*70,900,.8,t*9+2,'55','a')
    if s(65)<t<s(66):dim(c,.6)
    yield
    if t<s(65):bigword(c,t,.6,960,150,'MOST SEATS WERE EMPTY',72)
    elif t<s(66):
        g=ease((t-s(65)-.3)/.7);bar(c,700,850,260,560*g,hexc('8a92a8'),'NORMAL CROWD');bar(c,1220,850,260,158*g,hexc('d84a3a'),'FIRST WEEKEND','LESS THAN 1/3' if g>.9 else None)
    else:tag(c,t,s(66)+.1,960,170,'PHILADELPHIA',rot=0);counter(c,t,s(66)+.2,s(66)+1.6,960,450,20000,4074,'',220);bigword(c,t,s(66)+1.5,960,560,'fans',60,WHITE,0)
@shot(67,bg=D,z=(1.02,1.08))
def _(c,t,s):
    c.rectangle(-300,570,2600,700);c.set_source_rgba(*hexc('6a6c76'));c.fill();c.move_to(-300,570);c.line_to(2300,570);stroke(c,5);rrect(c,-100,470,2200,130,0);fs(c,hexc('8a6a5a'),4)
    for i,(n,x) in enumerate((('reg2',210),('jacoby',650),('reg1',1090),('grant',1530))):picket(c,n,x,t,'ON|STRIKE',1050,1.0,expr='angry' if t<3 else 'worried',ph=i)
    yield
    fx('crowd',2.6);fx('chant',4.2);bubble(c,t,3.9,99,960,125,'STAY ON STRIKE! STAY ON STRIKE!',tip=(0,170),size=62,maxw=1500)
@shot(68,bg=NYS,z=(1,1.05))
def _(c,t,s):
    yards(c,-t*420);runner(c,'WAS',980+t*55,1010,1.6,t*11.5,'39','e',ball=True)
    for i in(0,1,2):runner(c,'NYG',560-i*190-t*14,1000-i*22,1.4,t*10+i*2,('56','70','29')[i],'eca'[i])
    yield
    tag(c,t,.3,330,170,'GAME 2','New York');stamp(c,t,2.6,960,180,'DEFENDING CHAMPIONS',.03,(.16,.3,.62,1),44) if t<4 else None
    if t>4:scoreboard(c,1480,170,'WASHINGTON',38,'NEW YORK',12,.8*pop(t,4),k=(t-4)/1);fx('thud',4)
@shot(69,70)
def _(c,t,s):
    for r_,(n,res,col,y) in enumerate((('NEW YORK','LLL',hexc('274a9c'),380),('WASHINGTON','WW',BURG,640))):
        if r_ and t<s(70):continue
        rrect(c,360,y-90,1200,180,20);fs(c,col,5);font(c,64);c.move_to(420,y+22);c.set_source_rgb(1,1,1);c.show_text(n)
        for i,l in enumerate(res):
            t0=(s(70)+.4 if r_ else .5)+i*.45;fx('tock' if l=='L' else 'ding',t0)
            if t>t0:winbox(c,1140+i*150,y,l,hexc('3f8a5a') if l=='W' else hexc('b8362e'),1.25*pop(t,t0))
    yield
    if t>s(70):
        k=ease((t-s(70)-.8)/1.5);c.move_to(480,900);c.line_to(480+900*k,900-120*k);stroke(c,14,GOLD);c.move_to(480,900);c.line_to(480+900*k,900+90*k);stroke(c,14,RED)
        if k>.9:text_c(c,'took it seriously',1560,790,38,GOLD);text_c(c,"didn't",1480,1000,38,(*RED,1))
@shot(71,72,bg=facility())
def _(c,t,s):
    q=ease((t-1.6)/.6)
    for i,(n,x) in enumerate((('reg1',300),('jacoby',760),('reg3',1240),('grant',1640))):
        if q<1:sign(c,x+175,280+q*700,1.05,'ON|STRIKE',q*(1.3+.2*i))
        else:sign(c,x+175,985,1.05,'ON|STRIKE',1.4+.2*i)
        who(c,n,x,1035,1.15,t,'wave' if q<.3 else 'sad','sad',to='sad',k=q)
    yield
    calendar(c,280,215,'OCT','15',.85*pop(t,.6));fx('paper',.6);fx('thud',2.1);bigword(c,t,s(72)+.2,1060,170,'24 DAYS',100,WHITE);stamp(c,t,s(72)+2.9,1060,310,'NO NEW CONTRACT',.03,size=54)
@shot(73,74,bg=facility('dusk'))
def _(c,t,s):
    if t<s(74):
        rrect(c,1180,420,420,440,8);fs(c,hexc('6a4a3a'),6);c.move_to(1390,420);c.line_to(1390,860);stroke(c,6);padlock(c,1390,650,1.1);who(c,'reg1',560,1040,1.25,t,'shrug','worried');who(c,'jacoby',860,1045,1.25,t,'shrug','worried')
    else:
        for i in range(4):player(c,'WAS',330+i*420,1045,1.25,t,('16','14','39','89')[i],'eaee'[i],'hips','happy',mus=i==0,seed=i)
    yield
    if t<s(74):stamp(c,t,1.2,1390,300,'TOO LATE',.05,size=60);fx('lock',.4)
    else:bigword(c,t,s(74)+.6,960,230,'ONE MORE GAME',110,GOLD)
@shot(75,77,bg=DD,z=(1.0,1.18),f=(960,300))
def _(c,t,s):
    yards(c)
    yield
    dim(c,.25);bigword(c,t,s(75),960,380,'MONDAY NIGHT',120,WHITE,0);bigword(c,t,s(76),960,560,'IN DALLAS',150,hexc('c8d4e4'),0);bigword(c,t,s(77)+.2,960,760,'FOR FIRST PLACE',120,GOLD,0)
@shot(78,79,bg=DD)
def _(c,t,s):
    yards(c)
    for i in range(6):
        x=960+i*158;k=pop(t,.2+i*.12)
        c.save();c.translate(x,1045);c.scale(S(k),S(k));player(c,'DAL',0,0,1.12,t,('11','33','54','72','63','77')[i],'aeaeca'[i],'cross','angry',flip=True,seed=i);c.restore()
    for i in range(3):player(c,'WAS',180+i*210,1045,1.0,t,('14','39','16')[i],'aee'[i],'sad','worried',seed=i,mus=i==2)
    yield
    if t<s(79):bigword(c,t,.5,960,210,'NOT CLOSE',120,RED)
    else:tag(c,t,s(79)+.4,1400,230,'VETERANS WHO CAME BACK',rot=.03);tag(c,t,s(79)+1.4,390,260,'REPLACEMENTS ONLY')
@shot(80,bg=DD)
def _(c,t,s):
    yards(c);runner(c,'DAL',900,1020,1.75,.3,'11','a',arm=(2.7,-.9+.1*math.sin(t*3)),still=True,lean=.06,ball=True)
    yield
    tag(c,t,.9,1400,330,'DANNY WHITE','starting quarterback',rot=.04)
@shot(81,82,bg=DD)
def _(c,t,s):
    yards(c)
    player(c,'DAL',600,1045,1.4,t,'33','e','hips','neutral',ball=False)
    if t>3:player(c,'DAL',1320,1045,1.45*min(1.04,pop(t,3)),t,'54','a','cross','angry',flip=True)
    yield
    tag(c,t,.4,600,220,'TONY DORSETT','running back');tag(c,t,3.1,1320,200,'RANDY WHITE','defensive lineman',rot=.04)
    if t>s(82):
        for x in(600,1320):
            k=pop(t,s(82)+.1);c.save();c.translate(x,940);c.scale(S(k),S(k));rrect(c,-190,-42,380,84,14);fs(c,GOLD,4);text_c(c,'HALL OF FAME',0,14,40);c.restore()
        fx('ding',s(82)+.1)
@shot(83,85,bg=DD)
def _(c,t,s):
    yards(c)
    if t<s(84):
        for i in range(4):player(c,'WAS',360+i*400,1040,1.2,t,('14','39','89','87')[i],'aeea'[i],'idle','neutral',seed=i)
    else:
        dim(c,.3);h=t>s(84)+.9;player(c,'WAS',960,1045,1.45,t,'14','a','think' if h else 'idle','sad' if h else 'neutral',helm=not h,hc=hexc('6a4326'))
        if h:
            for i in range(3):a=t*3+i*2.1;star(c,1075+math.cos(a)*70,470+math.sin(a)*24,17)
    yield
    if t<s(84):bigword(c,t,.4,960,210,'REGULARS: 0',110,RED)
    else:stamp(c,t,s(85)-.6,960,190,'QUARTERBACK DOWN',-.03,size=66);fx('hit',s(84)+.9);tag(c,t,s(85)+.2,1410,420,'ED RUBBERT','hurt shoulder',rot=.04)
@shot(86,87,bg=DD,z=(1.04,1.16),f=(960,520))
def _(c,t,s):
    q=t<2.0
    if q:yards(c,-t*300);runner(c,'WAS',lerp(-150,960,ease(t/2.0)),1030,1.75,t*11,'16','e')
    else:yards(c);spot(c,960,500,300,.4);player(c,'WAS',960,1050,1.6,t,pose='hips',**TR)
    yield
    fx('crowd',.3);tag(c,t,2.1,1420,330,'TONY ROBINSON','first snap in the NFL',rot=.05)
@shot(88,89,bg=DD)
def _(c,t,s):
    yards(c);p=(t-s(89)+.9)
    if t<s(89)-.2:player(c,'WAS',960,1045,1.4,t,pose='shrug',expr='worried',**TR)
    else:
        u=(t-s(89)+.2);k=clamp(u/.7);runner(c,'WAS',360,1020,1.5,.3,'16','e',arm=(lerp(2.7,-1.1,ease(u/.2)),-.3),still=True,lean=.08);runner(c,'DAL',1440+u*50,1010,1.5,t*10,'42','c',flip=True,ball=k>=1,arm=None if k>=1 else(-2.2,-.4))
        if k<1:football(c,*arc((450,610),(1420,600),240,k),.4,1)
    yield
    if t>s(89):stamp(c,t,s(89)+.55,960,230,'INTERCEPTED  x 2',-.04,size=66)
@shot(90,bg=DD,z=(1,1.04))
def _(c,t,s):
    yards(c,-t*160);p=t%1.8;q=clamp((p-.4)/.75);runner(c,'WAS',330,1020,1.5,.3 if p>.2 else t*9,'16','e',arm=(lerp(2.7,-1.1,ease((p-.28)/.2)),-.4),still=True,lean=.08,ball=False)
    x=1250+p*170;runner(c,'WAS',x,1000,1.5,t*11,('87','49','80')[int(t/1.8)%3],'aee'[int(t/1.8)%3],arm=(-2.3,-.3) if p<1.15 else None,ball=p>1.15)
    if .4<p<1.15:football(c,*arc((420,620),(1250+1.15*170+70,560),260,q),-.5+q,1)
    yield
    for i in range(3):fx('whoosh',.4+i*1.8)
    if t>.5:
        k=clamp((t-.5)/1.5);
        for i in range(18):
            x=420+i*64;c.new_path();c.arc(x,130,24,0,6.3);fs(c,GOLD if i<11 and i<k*18 else hexc('39415c'),3)
    bigword(c,t,1.0,960,250,'11 of 18 passes',66,WHITE,0);
    if t>2.6:counter(c,t,2.6,4.4,880,390,0,152,'',120);bigword(c,t,2.8,1120,385,'yards',60,WHITE,0)
@shot(91,93,bg=DD,z=(1,1.04))
def _(c,t,s):
    yards(c,-t*430);runner(c,'WAS',1000+math.sin(t)*60,1020,1.65,t*12,'39','e',ball=True)
    for i in(0,1):runner(c,'DAL',560-i*220-t*18,1005-i*24,1.45,t*10.5+i*2,('54','72')[i],'ae'[i])
    yield
    if t<s(93):tag(c,t,.5,1420,280,'LIONEL VITAL','running back',rot=.04);stamp(c,t,s(92)+.4,480,220,'CUT IN THE SUMMER',-.05,size=50)
    else:
        k=ease((t-s(93))/.7);dim(c,.5);bar(c,760,840,250,136*4*k,GOLD,'VITAL','136 yds' if k>.9 else None);bar(c,1180,840,250,80*4*k,hexc('9fb0c8'),'DORSETT','80 yds' if k>.9 else None)
@shot(94,bg=DD)
def _(c,t,s):
    yards(c);k=ease((t-.75)/.35);runner(c,'DAL',1020+k*70,1020+k*10,1.5,.3,'11','a',arm=(2.4,-.6),still=True,lean=.06,rot=k*1.25);runner(c,'WAS',lerp(260,850,ease(t/.85)),1020,1.6,t*12,'78','e',arm=(-1.35,-.15),arm_b=(-1.2,-.1))
    yield
    fx('hit',.8)
    for i in range(6):
        t0=.9+i*.17;fx('tock',t0)
        if t>t0:k=pop(t,t0);c.save();c.translate(480+i*190,240);c.scale(S(k),S(k));c.new_path();c.arc(0,0,74,0,6.3);fs(c,BURG,5);text_c(c,str(i+1),0,30,84,WHITE);c.restore()
@shot(95,bg=PB,z=(1.0,1.02))
def _(c,t,s):
    c.save();rrect(c,150,90,1620,900,14);fs(c,hexc('2f6a42'),8)
    for i in range(1,8):c.move_to(150+i*202,96);c.line_to(150+i*202,984)
    stroke(c,4,(.6,.8,.65));
    for i in range(5):c.new_path();c.arc(960,330+i*105,30,0,6.3);fs(c,BURG,4)
    for i in range(5):text_c(c,'X',1060,352+i*105,64,hexc('c8d4e4'))
    a=clamp((t-3.7)/1.5);b=clamp((t-4.6)/2.9)
    c.move_to(780,540);c.curve_to(700,560,640,640,lerp(780,620,a),lerp(540,800,a)) if a>0 else None;stroke(c,9,GOLD)
    ax,ay=lerp(780,620,ease(a)),lerp(540,800,ease(a))
    if b<.45:u=ease(b/.45);bx,by=lerp(700,620,u),lerp(930,790,u)
    else:u=ease((b-.45)/.55);bx=lerp(620,1500,u);by=lerp(790,210,u)-math.sin(u*3.14)*90
    if b>.45:c.move_to(620,790);[c.line_to(lerp(620,1500,ease(v/20)),lerp(790,210,ease(v/20))-math.sin(ease(v/20)*3.14)*90) for v in range(int(20*(b-.45)/.55)+1)];stroke(c,11,YW)
    c.new_path();c.arc(ax,ay-(40 if b>.4 else 0),36,0,6.3);fs(c,BURG,4);c.new_path();c.arc(bx,by,36,0,6.3);fs(c,GOLD,4);text_c(c,'80',bx,by+12,32)
    hb=(bx,by) if b>.45 else(ax,ay);football(c,hb[0]+34,hb[1]-30,-.4,.6);c.restore()
    yield
    tag(c,t,.4,430,190,'3RD QUARTER');bigword(c,t,3.0,960,190,'THE REVERSE',84,GOLD,0);tag(c,t,1.4,560,930,'TED WILSON','receiver, No. 80',rot=.02) if t<4.4 else None
@shot(96,bg=DD,z=(1,1.06))
def _(c,t,s):
    yards(c,-t*380);k=t>1.3
    if not k:runner(c,'WAS',900+t*160,1020,1.65,t*12,'80','e',ball=True);runner(c,'DAL',480,1000,1.4,t*11,'24','c')
    else:player(c,'WAS',960,1055,1.32,t,'80','e','up','happy');confetti(c,t,40)
    yield
    fx('crowd',1.1);bigword(c,t,1.15,960,190,'TOUCHDOWN!',130,GOLD)
@shot(97,99,z=(1,1.02))
def _(c,t,s):
    X=lambda yd:180+yd*15.6
    rrect(c,120,330,1680,430,10);fs(c,hexc('2f7a46'),7);c.rectangle(X(100)-0,334,60,422);c.set_source_rgba(*BURG);c.fill()
    for i in range(0,11):c.move_to(X(i*10),334);c.line_to(X(i*10),756)
    stroke(c,4,(.75,.9,.78))
    for i,l in enumerate(('10','20','30','40','50','40','30','20','10')):text_c(c,l,X((i+1)*10),730,36,(1,1,1,.85))
    k=ease((t-s(98)-1.6)/2.6);x=X(lerp(35,84,k));c.move_to(X(35),540);c.line_to(x,540);stroke(c,16,hexc('dfe6ef'));football(c,x,540,0,1.2)
    yield
    if t<s(98)+0:bigword(c,t,.6,960,190,'ONE LAST CHANCE',100,RED,0)
    else:
        c.save();c.translate(960,170);c.scale(.8,.8);scoreboard(c,0,20,'WASHINGTON',13,'DALLAS',7,1,'4TH QUARTER');c.restore()
        if t>s(98)+1:rrect(c,1480,90,280,130,14);fs(c,hexc('1c2030'),5);text_c(c,'0:%02d'%max(2,int(20-(t-s(98)-1)*4)),1620,182,84,RED)
    bigword(c,t,s(99)+.2,700,880,'TOUCHDOWN: 6',58,WHITE,0);bigword(c,t,s(99)+.9,1240,880,'+ KICK: 1',58,WHITE,0);bigword(c,t,s(99)+1.2,960,990,'= DALLAS WINS',76,RED,0)
    for i in range(6):fx('tick',s(98)+1+i*.5)
@shot(100,101,bg=DD,z=(1.05,1.16),f=(960,520))
def _(c,t,s):
    yards(c);
    for i in range(4):runner(c,'WAS',240+i*150,1010,1.25,.4,('78','66','95','58')[i],'eaec'[i],still=True,lean=.75,arm=(-.9,-.1));runner(c,'DAL',1110+i*150,1010,1.25,.4,('63','72','68','77')[i],'aeca'[i],still=True,lean=.75,arm=(-.9,-.1),flip=True)
    yield
    dim(c,.2);bigword(c,t,.05,960,280,'4TH DOWN',160,WHITE,0);bigword(c,t,s(101),960,430,'LAST TRY',110,RED,0);fx('heart',0);fx('heart',.8)
@shot(102,103,bg=DD,z=(1,1.03))
def _(c,t,s):
    yards(c);u=t-.3;k=clamp(u/1.9);runner(c,'DAL',300,1020,1.5,.3,'11','a',arm=(lerp(2.7,-1.1,ease(u/.2)),-.4),still=True,lean=.08)
    j=clamp((t-1.1)/.8);runner(c,'DAL',1330,1010-90*math.sin(j*3.14),1.5,.8,'81','c',arm=(-2.75,-.15),still=True,lean=.12);runner(c,'WAS',1150,1010-60*math.sin(j*3.14),1.5,.8,'43','e',arm=(-2.6,-.1),still=True,lean=.1)
    if k>0:football(c,lerp(400,2080,k),600-330*math.sin(k*2.6)-60*k,-.5+k*.9,1.15)
    yield
    fx('whoosh',.3);bigword(c,t,s(103)+.7,960,230,'INCOMPLETE',110,YW,0)
@shot(104,bg=DD)
def _(c,t,s):
    yards(c)
    for i in range(5):player(c,'WAS',240+i*360,1050,1.15,t,('39','80','16','78','89')[i],'eeeae'[i],'up','happy',seed=i,mus=i==2,helm=i!=2)
    confetti(c,t,60)
    yield
    fx('crowd',0);scoreboard(c,960,215,'WASHINGTON',13,'DALLAS',7,1.05*pop(t,.1),k=1)
@shot(105,106,bg=info('3a2a3c','120a14'))
def _(c,t,s):
    q=t>s(106)
    k=pop(t,.5);c.save();c.translate(560,520);c.scale(S(k*2.6),S(k*2.6));star(c,0,0,100,hexc('9fb0c8'));c.restore();sp=ease((t-2)/.6)
    if sp>0:c.move_to(600,270);[c.line_to(560+d*34*sp,270+i*78*sp) for i,d in enumerate((1,-1,1,-1,1,-1,0))];stroke(c,16,hexc('2a1c2c'));
    if q:
        k=pop(t,s(106)+.1);c.save();c.translate(1360,520);c.scale(S(k),S(k));c.new_path();c.arc(0,0,250,0,6.3);fs(c,BURG,7);c.new_path();c.arc(0,0,225,0,6.3);stroke(c,6,GOLD);c.restore()
        if k>.9:
            for i in range(3):icon_man(c,1240+i*120,430,4,GOLD);icon_man(c,1240+i*120,610,4,CREAM)
    yield
    text_c(c,'DALLAS',560,900,56,WHITE);
    if t>2:text_c(c,'better players, divided',560,960,38,(*RED,1));fx('crack',2)
    if q:text_c(c,'WASHINGTON',1360,900,56,WHITE);text_c(c,'whole, on the field and on strike',1360,960,38,GOLD)
@shot(107,bg=locker())
def _(c,t,s):
    for i,(n,x) in enumerate((('jacoby',420),('grant',760),('reg1',1100),('reg2',1440))):who(c,n,lerp(x-1500,x,ease((t-i*.1)/1.1)),1040,1.2,t,'idle','neutral')
    yield
    if t>1.9:k=pop(t,1.9);c.save();c.translate(960,190);c.scale(S(k),S(k));rrect(c,-330,-80,660,160,18);fs(c,GOLD,6);text_c(c,'1ST PLACE',0,34,96,BURG);c.restore();fx('ding',1.9)
@shot(108,109,bg=facility('dusk'))
def _(c,t,s):
    u=max(0,t-s(109));
    for i in range(4):player(c,'WAS',1180+i*190,1030,.95,t,('89','87','36','80')[i],'eaae'[i],'hips','happy',helm=False,seed=i) if i<4 else None
    for i in range(6):
        x=880-i*160-u*170;c.save();who(c,('rep1','rep2','rep3','rep4','cowne','lane')[i],x,1045,1.05,t,'idle','sad',flip=True);c.translate(x-66,860);rrect(c,-46,0,92,64,14);fs(c,hexc('4a5a7a'),4);c.restore()
    yield
    tag(c,t,.3,1470,240,'4 STAY');tag(c,t,s(109)+.05,460,240,'THE REST GO HOME',rot=.03)
@shot(110,111,z=(1,1.02))
def _(c,t,s):
    seq='WLWWWWWLWLWWLWW'
    seq=['W']*11+['L']*4
    for i in range(15):
        t0=.3+i*.1;gold=i in(1,2,3) and t>s(111)+.3
        if t>t0:winbox(c,344+(i%8)*176+(88 if i>7 else 0),430+(i//8)*180,seq[i],GOLD if gold else hexc('3f8a5a') if seq[i]=='W' else hexc('b8362e'),(1.75 if gold else 1.45)*pop(t,t0))
        fx('tick',t0)
    yield
    bigword(c,t,.5,960,220,'11 WINS   4 LOSSES',90,WHITE,0);bigword(c,t,s(111)+.4,960,850,'3 BELONG TO THE REPLACEMENTS',68,GOLD,0);fx('ding',s(111)+.3)
@shot(112,113,bg=N)
def _(c,t,s):
    yards(c);dim(c,.35);L=(('REPLACEMENT WINS',.3),('CONFERENCE TITLE GAME',2.0),('SUPER BOWL',s(113)))
    for i,(l,tt) in enumerate(L):
        if t>tt:k=pop(t,tt);c.save();c.translate(420+i*540,850-i*200);c.scale(S(k),S(k));rrect(c,-270,-60,540,600,10);fs(c,(hexc('5a4a6a'),BURG,GOLD)[i],5);font(c,30);text_c(c,l,0,10,38,WHITE if i<2 else BURG);c.restore();fx('thud',tt)
    if t>s(113)+.3:trophy(c,1500,250,1.15*pop(t,s(113)+.3),t);confetti(c,t,60)
    yield
    caption(c,t,2.4,s(113),'One of the reasons they played it at home',180,42)
@shot(114,115)
def _(c,t,s):
    if t<s(115):check(c,960,520,1.75*min(1.02,pop(t,.3,.4)),'$27,000')
    else:
        spot(c,960,500);ringbox(c,960,600,2.1)
    yield
    fx('coins',2.4);caption(c,t,2.6,s(115)-.05,'Amount as reported by ESPN',960,38);stamp(c,t,s(115)+.6,960,230,'ALMOST NO RINGS',-.03,size=66)
@shot(116,bg=locker(True,True))
def _(c,t,s):
    for i,(n,x) in enumerate((('jacoby',1120),('grant',1380),('reg3',1640))):who(c,n,x,1040,1.15,t,'cross','angry',flip=i%2==0)
    glow(c,1380,760,120,(1,.2,.15),.3,4);who(c,'casserly',500,1050,1.4,t,'shrug' if t>1.5 else 'idle','worried')
    yield
    tag(c,t,.3,500,240,'CHARLEY CASSERLY');bigword(c,t,3.4,1380,250,'TOO MUCH HOSTILITY',60,RED)
@shot(117,bg=facility('dusk'))
def _(c,t,s):
    for i,(n,x) in enumerate((('reg1',560),('jacoby',900),('reg3',1240))):who(c,n,x+t*45,1040,1.2,t,'sad','sad')
    for i in range(3):sign(c,250+i*600,1010,1.0,'ON|STRIKE',1.35+i*.15)
    yield
    if t>1.6:rrect(c,560,110,800,150,16);fs(c,CREAM,5);text_c(c,'WON AT THE TABLE:  0',960,206,60,hexc('a8282c'));fx('thud',1.6)
@shot(118,119,bg=CRT)
def _(c,t,s):
    who(c,'judge',960,800,1.05,t,'idle');rrect(c,620,640,680,190,6);fs(c,hexc('8a5634'),5);who(c,'reg3',340,1050,1.3,t,'point','angry');who(c,'owner1',1590,1050,1.3,t,'cross','sly',flip=True)
    paper(c,960,700,300,120,'LAWSUIT',1,-.03,pop(t,1.2))
    yield
    tag(c,t,.3,340,250,'THE UNION');tag(c,t,.6,1590,250,'THE NFL',rot=.04);fx('gavel',2.0)
    if t>s(119)-.1:
        yy=1987+int(clamp((t-s(119)+.1)/1.3)*5.9);calendar(c,960,300,'YEAR',str(yy),1.15*pop(t,s(119)-.1));[fx('paper',s(119)+i*.22) for i in range(6)]
@shot(120,bg=info('2a4a3a','0c1a14'))
def _(c,t,s):
    o=ease((t-1.5)/.5);spot(c,960,480,340,.25+.2*o);padlock(c,960,500,2.1,o)
    if o>.5:
        for i in range(12):a=i*.5236;c.move_to(960+math.cos(a)*400,470+math.sin(a)*330);c.line_to(960+math.cos(a)*(400+110*o),470+math.sin(a)*(330+60*o))
        stroke(c,10,GOLD)
    yield
    tag(c,t,.3,330,220,'1993','settlement');fx('unlock',1.6);bigword(c,t,2.9,960,1010,'TRUE FREE AGENCY',104,GOLD,0)
@shot(121,122,bg=info('2a2030','0a070c'))
def _(c,t,s):
    yield
    bigword(c,t,.15,960,440,'THE STRIKE LOST.',120,RED,0);bigword(c,t,s(122)+.1,960,650,'THE CAUSE WON.',140,GOLD,0)
@shot(123,124,bg=NE,z=(1.12,1.0),f=(960,560))
def _(c,t,s):
    yards(c);dim(c,.3);spot(c,960,640,170,.35);player(c,'WAS',960,1045,1.35,t,'16','e','sad','sad',helm=False,mus=True)
    yield
    stamp(c,t,s(124)+.7,960,220,'HIS ONLY NFL GAME',-.03,size=66)
@shot(125,126,bg=cell(),z=(1.0,1.12),f=(900,460),d=.3)
def _(c,t,s):
    who(c,'tony',857,1040,1.35,t,'sad','sad')
    if t>s(126):
        k=ease((t-s(126))/.8);c.push_group();ring(c,857,120,.46,t);c.pop_group_to_source();c.paint_with_alpha(.55*k)
    yield
    op=clamp(1-t/.8);bars(c,ease(op));fx('door',.65);c.set_source_rgba(0,0,.05,.2);c.paint()
    if 1.5<t<s(126):yy=1987+int(clamp((t-1.5)/2.2)*21);tag(c,t,1.5,1480,240,str(yy),'in and out of prison',rot=.03)
    caption(c,t,s(126)+1.2,99,'He said it hurt "a little bit"',960,48) if False else None
@shot(127,bg=HOME)
def _(c,t,s):
    glow(c,960,470,250,(.6,.75,1),.4,3);rrect(c,360,130,1200,640,14);fs(c,hexc('16161c'),8);c.save();rrect(c,380,150,1160,600,6);c.clip();g=bgsurf(*facility('dusk'));c.save();c.translate(380,150);c.scale(.62,.62);c.set_source_surface(g,-120,-100);c.paint();c.restore();bus(c,820,720,.62,t);picket(c,'grant',1330,t,'ON|STRIKE',760,.62,flip=True);c.set_source_rgba(.3,.2,.1,.22);c.paint();c.restore()
    for i,x in enumerate((560,960,1360)):
        d=CAST[('fan1','fan2','rep4')[i]];c.save();c.translate(x,955);c.scale(2,2);c.new_path();c.arc(0,-10,44,0,6.3);fs(c,d['hair_col'],3);rrect(c,-74,24,148,120,40);fs(c,d['shirt'],3);c.restore()
    yield
    tag(c,t,.3,230,200,'2017');bigword(c,t,2.4,960,250,'"YEAR OF THE SCAB"',72,WHITE,0);caption(c,t,3.4,99,'ESPN documentary',340,36)
@shot(128,bg=info('4a3a44','181016'))
def _(c,t,s):
    q=ease((t-2.3)/.7)
    for i,(n,x) in enumerate((('jacoby',480),('grant',960),('reg3',1440))):
        glow(c,x,620,110,(1,.2,.15) if q<.5 else(1,.8,.4),.4,3);who(c,n,x,1040,1.35,t,'cross','angry' if q<.5 else 'happy',to='idle',k=q)
    yield
    tag(c,t,.3,960,170,'1987' if q<.5 else 'YEARS LATER',rot=0);fx('whoosh',2.3)
@shot(129,130,bg=info('5a6068','34383e'),z=(1,1.06),f=(960,430))
def _(c,t,s):
    busin(c,t);who(c,'grantold',960,1130,1.9,t,'idle','neutral' if t<s(130) else 'happy');c.restore();k=1-ease((t-s(130)+.2)/1.4)
    if k>0:c.save();rrect(c,120,150,1680,560,40);c.clip();cracks(c,1270,440,k,R=1100);c.restore()
    rrect(c,120,150,1680,560,40);stroke(c,16,hexc('22262c'))
    if t>s(130)+1.1:ring(c,1480,320,.75*pop(t,s(130)+1.1),t)
    yield
    tag(c,t,.4,960,880,'DARRYL GRANT','the man who broke the glass');fx('unlock',s(130)+1.1)
@shot(131,132,bg=room('5a4a42','8a6e5c','6a4630','42291c',x_hall,'h2') if False else CRT)
def _(c,t,s):
    dim(c,.25);k=pop(t,1.4,.35)
    if t<s(132)-.1:
        if t>1.4:paper(c,960,540,680,640,'RESOLUTION',9,-.02,k,True)
    else:
        for i in range(5):ringbox(c,320+i*320,620,.95*min(1.05,pop(t,s(132)+i*.15)),True,t+i);fx('ding',s(132)+i*.15)
    yield
    tag(c,t,.3,330,200,'EARLY 2018','Virginia lawmakers');stamp(c,t,2.9,1330,840,'HONORED',.06,(.16,.42,.3,1),60) if t<s(132)-.1 else None
    bigword(c,t,s(132)+.9,960,400,'THE RINGS ARE COMING',88,GOLD,0)
@shot(133,134,bg=HALL,z=(1,1.06))
def _(c,t,s):
    L=('rep1','rep2','rep3','rep4','cowne','lane','guard')
    for i,n in enumerate(L):who(c,n,180+i*260,900,.92,t,'idle','happy')
    if t>s(134):
        for i,(n,x) in enumerate((('grantold',420),('jacoby',960),('reg3',1500))):who(c,n,lerp(x+(1500 if x>900 else -1500),x,ease((t-s(134))/1)),1070,1.15,t,'hips','happy')
    yield
    tag(c,t,.3,330,150,'JUNE 12, 2018','team headquarters');P_=s(134)+2.6
    for q in(P_,P_+.7):flash(c,t,q);fx('shutter',q)
    tag(c,t,s(134)+1.1,1500,190,'1987 REGULARS',rot=.04)
@shot(135,136,bg=stadium(False,.12,'3f7f8f',low=True))
def _(c,t,s):
    yards(c)
    if t<s(136)-.1:dim(c,.1);who(c,'tonyold',960,1050,1.5,t,'hips','happy')
    else:
        who(c,'tonycoach',960,1040,1.4,t,'point','happy');
        for i,(n,x) in enumerate((('kidA',430),('kidB',650),('kidA',1330),('kidB',1550))):who(c,n,x,1050+abs(math.sin(t*4+i))*-18,1.25,t,'up' if i%2 else 'idle','happy')
        football(c,1190,560+math.sin(t*3)*14,t*2,1)
    yield
    tag(c,t,.3,1420,300,'TONY ROBINSON','2018',rot=.04) if t<s(136)-.1 else tag(c,t,s(136)+.4,330,210,'KNOXVILLE');bigword(c,t,s(136)+2.9,1130,190,"A LIFE CAN TURN AROUND",70,GOLD,0)
@shot(137,bg=info('5a2430','14080e'),z=(1,1.1),f=(960,520))
def _(c,t,s):
    spot(c,960,520,380,.45);sk=SK['e'];k=ease(t/1.2)
    rrect(c,840,760,330,460,30);fs(c,hexc('2f3a55'),6);rrect(c,830,730,350,70,16);fs(c,hexc('f2efe8'),6)
    for i,(x,h) in enumerate(((800,250),(890,320),(985,340),(1080,300))):rrect(c,x,620-h,84,h+120,40);fs(c,sk,6)
    shade(c,lambda:rrect(c,795,560,376,220,70),lambda:c.rectangle(1080,540,120,260),sk,darker(sk,.85),6);c.save();c.translate(1160,700);c.rotate(.6);rrect(c,-36,-190,78,230,38);fs(c,sk,6);c.restore();rrect(c,810,580,340,160,50);c.set_source_rgba(*sk);c.fill()
    c.save();c.translate(0,lerp(-430,0,k));rrect(c,968,430,118,46,14);fs(c,hexc('e0a92e'),5);c.save();c.translate(1027,436);c.scale(.62,.62);c.translate(0,28);f=1
    c.restore();ring_top(c,1027,430,.62,t);c.restore()
    yield
    fx('unlock',1.1)
@shot(138,140,bg=info('3a2a3c','120a14'))
def _(c,t,s):
    if t>s(139)-.1:
        for i in range(3):
            t0=s(139)+i*.2;fx('ding',t0)
            if t>t0:winbox(c,560+i*400,560,'W',GOLD,3.1*pop(t,t0));text_c(c,('OCT 4','OCT 11','OCT 19')[i],560+i*400,770,46,WHITE)
    yield
    bigword(c,t,.05,960,560,'SO, DID THEY EARN IT?',110,WHITE,0,s(139)-.1);bigword(c,t,s(139)+.8,960,270,'THE STANDINGS SAID YES',90,GOLD,0);bigword(c,t,s(140)+.9,960,930,'FROM DAY ONE',70,WHITE,0)
@shot(141,bg=info('3a4048','14161a'),z=(1,1.1),f=(960,500))
def _(c,t,s):
    grad(c,-100,1200,'e8a060','5a3050');glow(c,960,420,150,(1,.8,.5),.6,4)
    who(c,'grantold',620,1120,1.75,t,'idle','happy',to='present',k=(t-1)/.8);who(c,'tonyold',1300,1120,1.75,t,'idle','happy',flip=True,to='present',k=(t-1.3)/.8)
    g=1-ease((t-1.6)/1.2)
    if g>0:c.rectangle(945,-100,30,1300);c.set_source_rgba(.85,.95,1,.65*g);c.fill_preserve();stroke(c,3,(.9,.97,1)) if g>.5 else c.new_path()
    if t>1.9:ring(c,960,300,.95*pop(t,1.9,.4),t)
    yield
    fx('unlock',1.9)
def thumbnail(c):
    """1920x1080 canvas, saved as 1280x720"""
    c.set_source_surface(bgsurf(*cell()),-120,-67);c.paint();glow(c,1380,420,240,(1,.75,.3),.75,3.2);who(c,'tony',557,1330,2.35,1.2,'sad','sad');bars(c);ring(c,1390,320,1.75,1.2);thumb_text(c,'30 YEARS LATE')
finish()
