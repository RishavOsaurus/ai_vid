"""Scene patterns to copy from. This is a reference, not a finished video: the shot numbers
have gaps on purpose, so do not run it. See SHOT_GUIDE.md for how to write shots.py."""
from film import *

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
@shot(7,8,bg=info('5a2430','14080e'),z=(1,1.06))
def _(c,t,s):
    spot(c,960,430,420,.42);ring(c,960,290+math.sin(t*1.5)*10,1.35*min(1,pop(t,.05,.5)),t)
    yield
    bigword(c,t,.15,960,800,'THE SUPER BOWL RINGS',74,WHITE,0,s(8)-.05);bigword(c,t,.6,960,900,'THAT TOOK 30 YEARS',88,GOLD,0,s(8)-.05)
    bigword(c,t,s(8)+.3,960,810,'You took his job. You won.',62,WHITE,0);bigword(c,t,s(8)+2.2,960,920,'DID YOU EARN IT?',104,GOLD,0)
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
@shot(26,27,bg=locker(False))
def _(c,t,s):
    q=t>s(27)
    for i,x in enumerate((360,660,960,1260,1560)):
        k=pop(t,.7+i*.22)
        if t>.7+i*.22:c.save();c.translate(x,1040);c.scale(S(k),S(k));player(c,'WAS',0,0,1.05,t,str([39,14,49,87,66][i]),'eadca'[i],'idle','neutral',helm=False,seed=i);c.restore()
    yield
    for i in range(5):fx('pop',.7+i*.22)
    bigword(c,t,1.2,960,110,'5 PLAYERS',92,GOLD,-.02,s(27));bigword(c,t,s(27)+.1,960,110,'WANTED: EVERYONE ELSE',80,WHITE,-.02)
@shot(46,47,bg=HOME)
def _(c,t,s):
    window(c,1250,160,380,300,MOODS['dusk'],t);frame_pic(c,300,220,240,180,hexc('8ab0c0'));who(c,'reg3',740,960,1.25,t,'think','worried');who(c,'mom',1130,960,1.2,t,'sad','sad',flip=True);table(c,420,1130,1000)
    for i in range(4):icon(c,t,s(47)+.3+i*.25,560+i*220,860,'bill',.6)
    yield
    if t>s(47):counter(c,t,s(47)+1.6,s(47)+4.2,960,190,0,45000,'-$',150,RED);caption(c,t,s(47)+2.6,99,'Average pay lost per striker',1010,46)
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
@shot(62,bg=D)
def _(c,t,s):
    yards(c);player(c,'WAS',560,1040,1.5,t,'89','e','up','happy');
    yield
    counter(c,t,.6,3.2,1290,430,0,255,'',260);bigword(c,t,1.4,1290,540,'RECEIVING YARDS',58,WHITE,0);stamp(c,t,3.4,1290,720,'TEAM RECORD',-.04,size=64)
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
@shot(94,bg=DD)
def _(c,t,s):
    yards(c);k=ease((t-.75)/.35);runner(c,'DAL',1020+k*70,1020+k*10,1.5,.3,'11','a',arm=(2.4,-.6),still=True,lean=.06,rot=k*1.25);runner(c,'WAS',lerp(260,850,ease(t/.85)),1020,1.6,t*12,'78','e',arm=(-1.35,-.15),arm_b=(-1.2,-.1))
    yield
    fx('hit',.8)
    for i in range(6):
        t0=.9+i*.17;fx('tock',t0)
        if t>t0:k=pop(t,t0);c.save();c.translate(480+i*190,240);c.scale(S(k),S(k));c.new_path();c.arc(0,0,74,0,6.3);fs(c,BURG,5);text_c(c,str(i+1),0,30,84,WHITE);c.restore()
@shot(96,bg=DD,z=(1,1.06))
def _(c,t,s):
    yards(c,-t*380);k=t>1.3
    if not k:runner(c,'WAS',900+t*160,1020,1.65,t*12,'80','e',ball=True);runner(c,'DAL',480,1000,1.4,t*11,'24','c')
    else:player(c,'WAS',960,1055,1.32,t,'80','e','up','happy');confetti(c,t,40)
    yield
    fx('crowd',1.1);bigword(c,t,1.15,960,190,'TOUCHDOWN!',130,GOLD)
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
@shot(112,113,bg=N)
def _(c,t,s):
    yards(c);dim(c,.35);L=(('REPLACEMENT WINS',.3),('CONFERENCE TITLE GAME',2.0),('SUPER BOWL',s(113)))
    for i,(l,tt) in enumerate(L):
        if t>tt:k=pop(t,tt);c.save();c.translate(420+i*540,850-i*200);c.scale(S(k),S(k));rrect(c,-270,-60,540,600,10);fs(c,(hexc('5a4a6a'),BURG,GOLD)[i],5);font(c,30);text_c(c,l,0,10,38,WHITE if i<2 else BURG);c.restore();fx('thud',tt)
    if t>s(113)+.3:trophy(c,1500,250,1.15*pop(t,s(113)+.3),t);confetti(c,t,60)
    yield
    caption(c,t,2.4,s(113),'One of the reasons they played it at home',180,42)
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
def thumbnail(c):
    """1920x1080 canvas, saved as 1280x720"""
    c.set_source_surface(bgsurf(*N),-120,-67);c.paint();glow(c,1380,420,240,(1,.75,.3),.75,3.2);who(c,'reg1',557,1330,2.35,1.2,'sad','sad');ring(c,1390,320,1.75,1.2);thumb_text(c,'2-5 WORDS HERE')
finish()
