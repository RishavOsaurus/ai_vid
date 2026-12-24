"""Close-up people for thumbnails. Draw on a 1920x1080 cairo layer (see thumb.py). Head centre is about (540,480), chest at the bottom.
bust(c, skin, mood, look, hair, shirt): moods angry shock sad smug firm. Add a hat, helmet or props in the video's own thumb_art.py."""
from thumb import *
SKINS4={'light':('f2bd95','cf8d66','8a4f38','ffdcc0'),'tan':('d9a072','b57a50','6e4028','f0c49c'),'brown':('8f5836','6b3d25','4d2a1a','b87a50'),'dark':('6a3f28','4c2a1a','331a10','925c3c')}
def torso(c,skin,col,dark,trim=None,lapel=None):
    S,D,_,_=map(rgb,SKINS4[skin])
    fill(c,lambda:spline(c,[(395,640),(385,860),(500,960),(660,900),(690,640)],True,.9),S,13,lambda:patch(c,[(380,640),(420,770),(540,840),(700,760),(720,980),(560,900),(400,860)],D))
    def body():c.move_to(-60,1120);c.line_to(-20,960);c.curve_to(60,850,240,830,390,790);c.curve_to(440,900,600,930,690,790);c.curve_to(830,830,960,850,1020,950);c.line_to(1060,1120);c.close_path()
    def det():
        patch(c,[(760,780),(700,960),(720,1140),(1120,1140),(1100,900)],rgb(dark));patch(c,[(0,950),(90,1000),(130,1140),(-80,1140)],rgb(dark))
        if trim:line(c,[(385,790),(450,900),(560,960),(640,900),(700,790)],34,rgb(trim))
        if lapel:
            poly=[(385,790),(540,1120),(700,790)];c.new_path();c.move_to(*poly[0]);[c.line_to(*q) for q in poly[1:]];c.close_path();c.set_source_rgb(.96,.95,.92);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke()
            c.move_to(510,900);c.line_to(572,900);c.line_to(590,1120);c.line_to(492,1120);c.close_path();c.set_source_rgb(*rgb(lapel));c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
    fill(c,body,rgb(col),14,det)
def head(c,skin,mood='angry',look=26,hair=None,brow='17120f',jaw=1.0,must=False,shadow=True):
    S,D,DD,L=map(rgb,SKINS4[skin]);BR=rgb(brow)
    for s,x in((-1,268),(1,812)):fill(c,lambda:spline(c,[(x+s*2,400),(x+s*42,385),(x+s*50,450),(x+s*24,530),(x-s*8,540)],True,1),S if s<0 else D,12);line(c,[(x+s*12,425),(x+s*28,440),(x+s*12,500)],8,DD)
    drop=45 if mood=='shock' else 0
    P=[(275,300),(268,430),(288,560),(340,668+drop),(430,742+drop),(540,764+drop),(650,742+drop),(738,668+drop),(792,560),(812,430),(805,300),(540,160)]
    P=[(540+(x-540)*(jaw if y>600 else 1),y) for x,y in P]
    def det():
        patch(c,[(700,200),(720,420),(690,560),(700,660),(600,820),(760,850),(900,500),(860,200)],D)
        if shadow:patch(c,[(250,330),(400,372),(690,372),(830,330),(830,200),(250,200)],DD,.6)
        patch(c,[(300,480),(330,500),(395,560),(370,610),(320,580)],L,.5)
        if mood in('sad','shock'):radial(c,370,590,95,(1,.35,.3),.4);radial(c,715,590,95,(1,.3,.25),.35)
    fill(c,lambda:spline(c,P,True,1),S,15,det);wide=mood=='shock'
    for s,cx in((-1,428),(1,652)):
        if wide:ey=lambda:(c.save(),c.translate(cx,462),c.scale(72,68),c.arc(0,0,1,0,6.3),c.close_path(),c.restore())
        else:ey=lambda:(c.move_to(cx-68,455),c.curve_to(cx-40,414-s*8,cx+40,414+s*8,cx+68,455),c.curve_to(cx+40,502,cx-40,502,cx-68,455),c.close_path())
        def iris():
            c.arc(cx+look,458,30,0,6.3);c.set_source_rgb(*rgb('3a2114'));c.fill();c.arc(cx+look,458,16,0,6.3);c.set_source_rgb(.02,.02,.02);c.fill();c.arc(cx+look-12,446,9,0,6.3);c.set_source_rgb(1,1,1);c.fill()
            if not wide:c.rectangle(cx-80,400,160,34);c.set_source_rgba(0,0,0,.28);c.fill()
        fill(c,ey,(.98,.97,.95),9,iris)
    A={'angry':((345,360),(352,398),(430,404),(510,440),(516,398),(440,352)),'firm':((338,374),(346,404),(430,398),(512,418),(516,380),(436,358)),'smug':((338,350),(346,382),(430,366),(512,392),(516,354),(436,330)),'sad':((338,408),(360,370),(430,346),(506,330),(510,362),(440,380)),'shock':((338,380),(360,340),(430,316),(506,312),(510,342),(440,350))}[mood]
    patch(c,A,BR);patch(c,[(1080-x+(18 if mood=='smug' else 0),y-(30 if mood=='smug' else 0)) for x,y in A],BR)
    patch(c,[(552,440),(590,560),(604,590),(560,604),(540,560)],DD if skin in('brown','dark') else D,.55);line(c,[(478,590),(484,560),(500,552)],10);line(c,[(604,590),(598,560),(584,552)],10);line(c,[(502,604),(541,616),(580,604)],11);patch(c,[(520,470),(530,550),(516,572),(508,540)],L,.6)
    if must:patch(c,[(440,654),(490,622),(541,634),(592,622),(642,654),(590,656),(541,650),(492,656)],BR)
    LIP=rgb('5c2f26') if skin in('brown','dark') else rgb('b0604e')
    if mood=='shock':fill(c,lambda:spline(c,[(448,745),(478,680),(541,655),(604,680),(634,745),(596,765),(541,756),(486,765)],True,1),rgb('5a1420'),13,lambda:(patch(c,[(480,785),(541,715),(602,785)],rgb('e0606a')),patch(c,[(470,655),(612,655),(596,698),(541,688),(486,698)],(1,1,1))))
    elif mood=='smug':line(c,[(450,680),(541,700),(620,680),(652,652)],13);line(c,[(662,640),(664,668)],8);patch(c,[(500,708),(541,720),(600,704),(545,730)],D,.8)
    else:
        q=8 if mood=='sad' else 0;patch(c,[(455,676+q),(500,652),(541,658),(585,652),(630,676+q),(585,700),(541,706),(498,700)],LIP,.9);line(c,[(446,684+q*2),(500,670),(541,672),(585,670),(638,684+q*2)] if mood!='firm' else [(450,676),(500,674),(541,677),(585,674),(634,676)],11)
    if hair:hair()
def shorthair(c,col='17120f'):fill(c,lambda:spline(c,[(262,400),(250,240),(330,110),(540,66),(750,110),(830,240),(818,400),(790,300),(700,236),(540,224),(380,236),(292,300)],True,1),rgb(col),14,lambda:patch(c,[(320,220),(360,150),(450,110),(400,170),(345,250)],(1,1,1),.12))
