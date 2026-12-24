"""Example thumbnail art. Copy to work/<slug>/thumb_art.py, keep the way it is built (big face, conflict, huge words),
and redraw the person, clothes, object, background and words for the new story."""
from thumb import *
SK,SD,SDD,SL=rgb('f2bd95'),rgb('cf8d66'),rgb('8a4f38'),rgb('ffdcc0');BL,BD,BH=rgb('1f55b0'),rgb('143a80'),rgb('4a86e0');WH,WHD=rgb('f6f7fa'),rgb('b9c6de');HR=rgb('5a3520')
def body(c):
    fill(c,lambda:spline(c,[(400,640),(390,860),(520,960),(660,900),(680,640)],True,.9),SK,13,lambda:patch(c,[(380,650),(430,780),(540,840),(700,760),(720,980),(560,920),(400,880)],SD))
    def coat():c.move_to(-60,1120);c.line_to(-20,980);c.curve_to(60,870,240,860,380,810);c.curve_to(440,930,620,940,700,810);c.curve_to(850,860,980,880,1030,980);c.line_to(1070,1120);c.close_path()
    fill(c,coat,BL,14,lambda:(patch(c,[(800,800),(740,960),(750,1140),(1140,1140),(1120,900)],BD),patch(c,[(40,900),(200,870),(120,960),(20,1000)],BH,.8)))
    sc=lambda:spline(c,[(345,800),(450,880),(550,900),(650,875),(735,800),(765,880),(660,975),(540,1000),(420,975),(318,880)],True,1)
    def stripes():
        for i in range(5):line(c,[(330+i*105,790),(345+i*98,1010)],44,BL)
        patch(c,[(640,780),(800,780),(800,1000),(620,1010)],(0,0,.1),.22)
    fill(c,sc,WH,13,stripes)
    fill(c,lambda:(c.move_to(590,950),c.line_to(710,930),c.line_to(745,1130),c.line_to(610,1130),c.close_path()),WH,13,lambda:(line(c,[(590,1010),(750,990)],40,BL),line(c,[(600,1095),(760,1075)],36,BL)))
def tear(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,-46);c.curve_to(10,-14,30,0,30,22);c.curve_to(30,58,-30,58,-30,22);c.curve_to(-30,0,-10,-14,0,-46);c.close_path();c.set_source_rgb(*rgb('7cc8ff'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();c.arc(-10,20,8,0,6.3);c.set_source_rgb(1,1,1);c.fill();c.restore()
def face(c):
    for s,x in((-1,268),(1,812)):fill(c,lambda:spline(c,[(x,410),(x+s*42,400),(x+s*50,460),(x+s*24,540),(x-s*8,550)],True,1.1),SK if s<0 else SD,12);line(c,[(x+s*12,435),(x+s*28,450),(x+s*12,510)],8,SDD)
    def det():
        patch(c,[(700,250),(725,420),(700,560),(705,680),(600,810),(780,840),(900,500),(860,240)],SD);patch(c,[(250,330),(400,366),(690,366),(830,330),(830,230),(250,230)],SDD,.55)
        radial(c,370,590,95,(1,.35,.3),.5);radial(c,715,590,95,(1,.3,.25),.45);patch(c,[(300,470),(330,490),(350,560),(320,580)],SL,.7)
    fill(c,lambda:spline(c,[(275,300),(266,440),(286,580),(340,700),(430,790),(540,815),(650,790),(740,700),(794,580),(814,440),(805,300),(540,200)],True,1.1),SK,15,det)
    for x,s in((300,1),(780,-1)):fill(c,lambda:spline(c,[(x-34*s,330),(x+22*s,335),(x+6*s,420),(x-16*s,500),(x-36*s,430)],True,1),HR,10)
    for cx in(425,655):  # wide eyes toward the truck
        def iris():c.arc(cx+30,474,29,0,6.3);c.set_source_rgb(*rgb('2f6fb5'));c.fill();c.arc(cx+33,474,15,0,6.3);c.set_source_rgb(.02,.02,.02);c.fill();c.arc(cx+20,461,9,0,6.3);c.set_source_rgb(1,1,1);c.fill();patch(c,[(cx-70,520),(cx,512),(cx+70,520),(cx+50,560),(cx-50,560)],rgb('9ad6ff'),.9)
        fill(c,lambda:(c.save(),c.translate(cx,470),c.scale(72,70),c.arc(0,0,1,0,6.3),c.close_path(),c.restore()),(.99,.99,.99),11,iris)
    patch(c,[(338,398),(360,362),(430,334),(506,322),(510,350),(440,366),(372,398)],HR);patch(c,[(742,398),(720,362),(650,334),(574,322),(570,350),(640,366),(708,398)],HR)
    line(c,[(515,590),(541,608),(570,588)],11);patch(c,[(548,470),(585,575),(560,590),(545,560)],SD,.8)
    M=lambda:spline(c,[(440,740),(470,665),(541,638),(612,665),(642,740),(600,752),(541,742),(482,752)],True,1)
    fill(c,M,rgb('5a1420'),13,lambda:(patch(c,[(480,770),(541,700),(602,770)],rgb('e0606a')),patch(c,[(470,640),(612,640),(596,682),(541,672),(486,682)],(1,1,1))))
    tear(c,352,590,1);tear(c,338,700,.7);tear(c,738,606,1)
    hat=lambda:(c.move_to(250,330),c.curve_to(235,110,380,75,540,75),c.curve_to(700,75,845,110,830,330),c.close_path())
    fill(c,hat,BL,15,lambda:(c.rectangle(200,190,700,56),c.set_source_rgb(*WH),c.fill(),patch(c,[(700,40),(770,170),(745,350),(900,360),(900,60)],(0,0,.12),.38),patch(c,[(300,180),(345,125),(420,100),(360,160),(325,185)],BH,.9)))
    def cuff():
        for i in range(13):line(c,[(262+i*47,262),(258+i*47,356)],6,WHD)
    fill(c,lambda:spline(c,[(236,268),(400,246),(680,246),(844,268),(856,315),(840,362),(680,338),(400,338),(240,362),(224,315)],True,1),WH,14,cuff)
    fill(c,lambda:(c.arc(540,62,50,0,6.3),c.close_path()),WH,13,lambda:patch(c,[(560,10),(610,60),(560,120),(640,120),(640,0)],WHD))
def ball(c,x,y,s,r):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);fill(c,lambda:(c.move_to(-90,0),c.curve_to(-40,-66,40,-66,90,0),c.curve_to(40,66,-40,66,-90,0),c.close_path()),rgb('9a5530'),11);line(c,[(-34,0),(34,0)],8,WH)
    for q in(-22,0,22):line(c,[(q,-14),(q,14)],7,WH)
    c.restore()
def helmet(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    fill(c,lambda:(c.move_to(-100,40),c.curve_to(-125,-110,95,-130,105,-10),c.line_to(40,0),c.line_to(35,70),c.line_to(-60,80),c.close_path()),WH,12,lambda:(patch(c,[(-120,30),(-60,40),(-20,100),(-120,100)],WHD),line(c,[(-85,-60),(0,-92),(90,-60)],22,BL)))
    line(c,[(40,10),(120,14),(112,62),(38,56)],10,BL);c.restore()
def carton(c,x,y,w,h,txt=''):
    fill(c,lambda:c.rectangle(x,y,w,h),rgb('cf9a5c'),10,lambda:(c.rectangle(x+w*.78,y,w,h),c.set_source_rgb(*rgb('a87840')),c.fill(),c.rectangle(x+w*.42,y,w*.14,h*.35),c.set_source_rgb(*rgb('ecd29a')),c.fill()))
def truck(c):
    """moving truck from behind, doors open"""
    c.save();c.translate(1475,1010);c.scale(1,.12);c.arc(0,0,390,0,6.3);c.restore();c.set_source_rgba(0,0,0,.5);c.fill()
    for x in(1240,1610):fill(c,lambda:c.rectangle(x,930,100,95),rgb('1c1c22'),11)
    Y,YD,G=rgb('f7bd2c'),rgb('cc8f14'),rgb('2a8350')
    fill(c,lambda:c.rectangle(1195,480,560,470),Y,14,lambda:(c.rectangle(1195,900,560,60),c.set_source_rgb(*G),c.fill()))
    def load():
        radial(c,1475,640,330,(1,.72,.35),.75);carton(c,1250,755,170,130);carton(c,1420,775,150,110);carton(c,1570,735,140,150);carton(c,1285,640,130,115);helmet(c,1500,712,.85);ball(c,1640,695,.62,-.35)
    fill(c,lambda:c.rectangle(1240,525,470,360),rgb('3a2618'),12,load)
    for s,x in((-1,1195),(1,1755)):fill(c,lambda:(c.move_to(x,480),c.line_to(x+s*105,515),c.line_to(x+s*105,930),c.line_to(x,900),c.close_path()),Y if s<0 else YD,13,lambda:(c.rectangle(x-130,790,260,46),c.set_source_rgb(*G),c.fill()))
    for x in(1228,1722):radial(c,x,926,130,(1,.1,.05),.85);c.new_path();c.arc(x,926,20,0,6.3);c.set_source_rgb(1,.25,.18);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
def flakes(seed,n,a,b):
    def d(c):
        R=random.Random(seed)
        for _ in range(n):c.arc(R.uniform(0,W),R.uniform(0,H),R.uniform(a,b),0,6.3);c.set_source_rgba(1,1,1,R.uniform(.5,.95));c.fill()
    return layer(d)
def make():
    def bg(c):
        g=cairo.LinearGradient(0,0,0,820);g.add_color_stop_rgb(0,*rgb('0a1030'));g.add_color_stop_rgb(1,*rgb('34508c'));c.set_source(g);c.paint();R=random.Random(3);x=-40
        while x<W:
            w=R.uniform(110,220);h=R.uniform(150,380);c.rectangle(x,800-h,w,h);c.set_source_rgb(*rgb('131c40'));c.fill()
            for i in range(int(w//44)):
                for j in range(int(h//56)):
                    if R.random()<.4:c.rectangle(x+14+i*44,820-h+j*56,20,26);c.set_source_rgb(*rgb('ffcf70'));c.fill()
            x+=w
        c.rectangle(0,800,W,300);c.set_source_rgb(*rgb('c3d2ee'));c.fill();c.move_to(1360,800);c.line_to(1590,800);c.line_to(2050,1090);c.line_to(900,1090);c.close_path();c.set_source_rgb(*rgb('55658c'));c.fill()
    im=layer(bg).filter(ImageFilter.GaussianBlur(8)).convert('RGB')
    f=layer(lambda c:(radial(c,1475,700,640,(1,.6,.2),.55),radial(c,520,420,760,(.25,.5,1),.4)));im.paste(f,(0,0),f)
    s=flakes(1,240,3,7);im.paste(s,(0,0),s)
    under(im,layer(truck),glow=30,gcol=(255,180,80),shadow=14)
    under(im,layer(lambda c:(body(c),face(c))),outline=22,glow=30,gcol=(120,180,255),shadow=20)
    s=flakes(2,45,7,14).filter(ImageFilter.GaussianBlur(2));im.paste(s,(0,0),s)
    under(im,words("THEY'RE",1400,102,180,'ffffff','dfe6f5',20,2),shadow=10)
    under(im,words('GONE.',1430,335,265,'fff04a','ffb400',26,2),shadow=12)
    return im
