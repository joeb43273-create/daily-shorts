# The owner-approved test (2026-12-26). Learn the technique from it; never reuse its story, gags or set.
import math,os,random,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as c
from stick import *
D=19.5
# pose = lean, head, armA up,bend, armB up,bend, legA thigh,bend, legB thigh,bend, hip height
teal=[*run(.5,1.6,-160,330,1,'skid'), K(1.95,350,'stand'),K(2.3,350,'look'),K(2.9,350,'look'),K(3.15,350,'stiff'),K(3.6,330,'windup'),K(3.85,410,'grab'),
 K(4.15,350,'tug'),K(4.6,310,'tug'),K(5.0,370,'tug'),K(5.45,300,'tug'),K(5.9,360,'tug'),K(6.25,330,'tug'),
 K(6.45,420,'yank'),K(6.95,150,'flat',1,GY-30,-360,300),K(7.7,150,'flat',1,GY-30,-360),K(8.3,150,'sit',1,GY-52,-360),K(9.25,150,'look',1,GY-52,-360),
 K(9.4,150,'sit',1,GY-52,-360),
 K(9.55,190,'ball',1,1000,-300),K(10.15,850,'ball',1,1060,720,520), K(10.35,850,'flat',1,1090,630),K(10.55,850,'crouch',1,1085,720),
 K(10.75,850,'ball',1,900,720),K(11.45,690,'fly',-1,560,720,260),K(12.0,610,'reach',-1,1080,720),K(12.45,330,'crouch',-1,GY,720),
 K(12.85,330,'cheer',1,GY,720),K(14.0,330,'cheer',1,GY,720),K(14.3,330,'up',1,GY,720),K(15.6,330,'up',1,GY,720),K(16.4,340,'look',1,GY,720),
 K(17.2,340,'shrug',1,GY,720),K(17.9,340,'slump',1,GY,720),K(18.6,340,'sit',1,GY,720),K(19.5,340,'sit',1,GY,720)]
pink=[*run(1.0,1.9,1240,760,-1,'skid'), K(2.2,740,'stand',-1),K(2.5,740,'look',-1),K(2.9,740,'look',-1),K(3.15,740,'stiff',-1),K(3.6,760,'windup',-1),K(3.85,670,'grab',-1),
 K(4.15,730,'tug',-1),K(4.6,690,'tug',-1),K(5.0,750,'tug',-1),K(5.45,680,'tug',-1),K(5.9,740,'tug',-1),K(6.25,720,'tug',-1),
 K(6.45,780,'yank',-1),K(7.0,780,'stand',-1),K(7.4,780,'cheer',-1),K(8.0,760,'stand',-1),K(8.3,640,'look',-1),K(8.75,600,'crouch',-1),
 K(9.05,520,'jump',-1,870,0,120),K(9.4,455,'stomp',-1,GY-22),K(9.9,455,'cheer',-1,GY-22),K(10.3,560,'stand',1),K(10.8,620,'up',1),K(11.55,620,'up',1),
 K(11.95,640,'stiff',-1),K(12.1,700,'yank',-1),K(12.6,790,'sit',-1),K(14.0,790,'sit',-1),K(14.3,790,'up',-1),K(15.6,790,'up',-1),K(16.4,760,'look',-1),
 K(17.2,760,'shrug',-1),K(17.9,760,'slump',-1),K(18.6,750,'sit',-1),K(19.5,750,'sit',-1)]
def background():
    s=c.ImageSurface(c.FORMAT_RGB24,W,H); x=c.Context(s); random.seed(5)
    g=c.LinearGradient(0,0,0,GY); g.add_color_stop_rgb(0,.55,.72,.80); g.add_color_stop_rgb(1,.80,.88,.88); x.set_source(g); x.paint()
    for row in range(10):
        for col in range(-1,7):
            rr(x,col*200+(row%2)*100+6,row*140+6,188,128,12); v=random.uniform(-.03,.03); x.set_source_rgba(.93+v,.96+v,.95+v,.6); x.fill()
    rr(x,60,230,360,420,20); fill(x,(.16,.22,.42),14)
    x.arc(310,340,55,0,7); fill(x,(1,.95,.75))
    for _ in range(25): x.arc(random.uniform(80,400),random.uniform(250,630),3,0,7); fill(x,(1,1,.9))
    x.rectangle(232,230,14,420); fill(x,(.95,.93,.88)); x.rectangle(60,434,360,14); fill(x,(.95,.93,.88))
    x.rectangle(600,520,480,26); fill(x,(.50,.33,.20),6)
    for i,(cl,hh) in enumerate((((.86,.35,.28),170),((.35,.62,.45),130),((.95,.75,.3),150))):
        rr(x,640+i*140,520-hh,105,hh,22); fill(x,cl,7); rr(x,655+i*140,520-hh-28,75,30,8); fill(x,(.3,.25,.22),6)
    x.rectangle(0,GY-6,W,70); fill(x,(.86,.66,.45),7)
    g=c.LinearGradient(0,GY+64,0,H); g.add_color_stop_rgb(0,.55,.36,.22); g.add_color_stop_rgb(1,.28,.17,.10); x.rectangle(0,GY+64,W,H); x.set_source(g); x.fill()
    for i in range(3):
        rr(x,30+i*350,GY+100,320,420,18); x.set_source_rgba(0,0,0,.35); x.set_line_width(9); x.stroke(); rr(x,140+i*350,GY+140,100,24,12); fill(x,(.85,.8,.7))
    return s
def toaster(x,t):
    hit=clamp(1-(t-10.15)/.5) if t>=10.15 else 0
    sq=math.sin(hit*18)*hit*.12; pop=sm((t-10.55)/.1)*(1-sm((t-11.6)/.5))
    x.save(); x.translate(930,GY); x.scale(1+sq,1-sq)
    for i,dx in enumerate((-70,40)):
        rr(x,dx-45,-285-pop*(120+i*25),95,120,28); fill(x,(.87,.62,.30),8)
    rr(x,-140,-250,280,240,60); fill(x,(.80,.83,.88),9); rr(x,-110,-225,60,190,30); x.set_source_rgba(1,1,1,.55); x.fill()
    rr(x,55,-190+(0 if pop>.3 else 80),60,34,12); fill(x,(.2,.2,.24))
    for dx in(-100,100): rr(x,dx-20,-18,40,20,6); fill(x,(.2,.2,.24))
    x.restore()
def spoon(x,t):
    ang=R(-7)+R(18)*sm((t-9.4)/.09)+R(2)*math.sin((t-9.5)*30)*clamp(1-(t-9.5)/.7)*(t>9.5)  # stomp end goes down, bowl flips up
    rr(x,285,GY-62,62,62,12); fill(x,(.95,.95,.96),7); rr(x,292,GY-80,48,22,8); fill(x,(.55,.57,.62),6)
    x.save(); x.translate(316,GY-72); x.rotate(ang)
    rr(x,-175,-9,345,18,9); fill(x,(.78,.80,.86),6)
    x.save(); x.translate(-180,-2); x.scale(78,26); x.arc(0,0,1,0,7); x.restore(); fill(x,(.82,.84,.90),6)
    x.restore()
def pizza(x,px,py,rot=0,s=1):
    x.save(); x.translate(px,py); x.rotate(rot); x.scale(s,s)
    x.move_to(-85,-38); x.line_to(95,-6); x.line_to(-78,44); x.close_path(); fill(x,(1,.80,.25),8)
    rr(x,-108,-52,34,108,17); fill(x,(.80,.52,.24),7)
    for dx,dy in((-48,-12),(-10,14),(30,-4)): x.arc(dx,dy,14,0,7); fill(x,(.82,.18,.14),4)
    x.restore()
def plate(x):
    x.save(); x.translate(540,GY-4); x.scale(130,22); x.arc(0,0,1,0,7); x.restore(); fill(x,(.97,.97,1),6)
def paw(x,t):
    u=sm((t-13.75)/.18); out=sm((t-14.45)/.7)
    if u<=0 or out>=1: return
    x.save(); x.translate(470+out*200,-300+u*1180-out*1400+math.sin(t*9)*5)
    rr(x,-105,-900,210,900,100); fill(x,(.93,.55,.22),10)
    for y in range(-820,-100,150): rr(x,-100,y,200,45,20); fill(x,(.78,.40,.14))
    for dx,dy in((-105,35),(-37,75),(37,75),(105,35)): x.arc(dx,dy,56,0,7); fill(x,(.98,.90,.80),9)
    x.arc(0,-5,115,0,7); fill(x,(.98,.90,.80),9)
    for dx,dy,r in((-68,35,24),(0,62,24),(68,35,24),(0,0,52)): x.arc(dx,dy,r,0,7); fill(x,(.98,.55,.62))
    x.restore()
def pizza_at(t,jt,jp):
    if t<3.82: return (540,GY-38,0,1)
    if t<6.4:
        a,b=mid(jt['h1'],jt['h2']),mid(jp['h1'],jp['h2']); m=mid(a,b); return (m[0],m[1],math.sin(t*14)*.09,1)
    if t<8.2: h=mid(jp['h1'],jp['h2']); return (h[0],h[1]-20,-.2,1)
    if t<8.45: u=sm((t-8.2)/.25); h=mid(jp['h1'],jp['h2']); return (h[0]+(540-h[0])*u,h[1]+(GY-38-h[1])*u,-.2*(1-u),1)
    if t<9.9: return (540,GY-38,0,1)
    if t<10.6: u=sm((t-9.9)/.3); h=mid(jp['h1'],jp['h2']); return (540+(h[0]-540)*u,GY-38+(h[1]-GY+38)*u,0,1)
    if t<11.98: return (*mid(jp['h1'],jp['h2']),-.1,1)
    if t<13.93: h=jt['h1']; return (h[0],h[1]-30,-.25,1)
    out=sm((t-14.45)/.7); return (470+out*200,900-out*1400+math.sin(t*9)*5,.4,1.05)
HITS=[(3.85,10),(6.45,14),(6.95,30),(9.42,28),(10.15,45),(10.55,20),(12.0,22),(12.45,18),(13.93,40)]
BG=background()
def frame(t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H); x=c.Context(s)
    x.set_source_surface(BG); x.paint()
    x.save()
    for h,a in HITS:
        if 0<=t-h<.3: k=a*(1-(t-h)/.3); x.translate(math.sin(t*90)*k,math.cos(t*77)*k)
    x.set_source_surface(BG); x.paint()
    toaster(x,t); spoon(x,t); plate(x)
    kt,kp=track(teal,t),track(pink,t); jt,jp=joints(kt),joints(kp)
    for keys,k,j,col,who in((pink,kp,jp,PINK,'pink'),(teal,kt,jt,TEAL,'teal')):
        x.save(); x.translate(k[0],GY+4); sc=clamp(1-(GY-k[1])/900,.25,1); x.scale(120*sc,18*sc); x.arc(0,0,1,0,7); x.set_source_rgba(0,0,0,.18); x.fill(); x.restore()
        old=joints(track(keys,t-2/FPS))
        if math.dist(old['neck'],j['neck'])+math.dist(old['h1'],j['h1'])>150:  # smear: fading copies along the path
            for back,al in((2.0,.16),(1.0,.3)): figure(x,joints(track(keys,t-back/FPS)),col,who,al,k[3])
        figure(x,j,col,who,1,k[3])
    px,py,rot,sc=pizza_at(t,jt,jp)
    if 3.85<t<6.45:  # stretching cheese
        for dy in(-18,14):
            x.move_to(*mid(jt['h1'],jt['h2'])); x.curve_to(px-40,py+dy+45,px+40,py+dy+45,*mid(jp['h1'],jp['h2'])); x.set_source_rgb(1,.86,.35); x.set_line_width(9); x.stroke()
    paw(x,t); pizza(x,px,py,rot,sc)
    for h,a in HITS:  # impact star and dust
        u=(t-h)/.22
        if 0<=u<1 and a>=18:
            at={9.42:(455,GY-40),10.15:(810,1040),10.55:(850,1090),12.0:(640,1010),13.93:(470,890),6.95:(150,GY-10),12.45:(330,GY-10)}[h]
            x.set_line_cap(c.LINE_CAP_ROUND); x.set_source_rgba(1,1,1,1-u); x.set_line_width(16*(1-u)+4)
            for i in range(9):
                an=i*.7+h; x.move_to(at[0]+math.cos(an)*(50+90*u),at[1]+math.sin(an)*(50+90*u)); x.line_to(at[0]+math.cos(an)*(100+130*u),at[1]+math.sin(an)*(100+130*u)); x.stroke()
    for at,when in((( 330,GY),1.6),((760,GY),1.9),((150,GY),6.95),((330,GY),12.45),((790,GY),12.6)):
        u=(t-when)/.45
        if 0<=u<1:
            for i in(-2,-1,1,2): x.arc(at[0]+i*(30+70*u),at[1]-12-30*u*abs(i),24*(1-u)+6,0,7); x.set_source_rgba(1,1,1,.75*(1-u)); x.fill()
    def mark(px,py,ch,size,col):
        x.select_font_face('DejaVu Sans',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(size); x.move_to(px-x.text_extents(ch)[4]/2,py); x.text_path(ch)
        x.set_source_rgb(.1,.06,.08); x.set_line_width(14); x.set_line_join(c.LINE_JOIN_ROUND); x.stroke_preserve(); x.set_source_rgb(*col); x.fill()
    if 3.1<t<3.6: mark(350,GY-450,'!',130,(1,.85,.1)); mark(740,GY-450,'!',130,(1,.85,.1))
    if 7.75<t<8.3: mark(180,GY-260,'?!',90,(1,1,1))
    if 14.6<t<15.9:
        for dx in(340,790):
            for i in range(3): x.arc(dx-44+i*44,GY-485,13,0,7); fill(x,(1,1,1),6)
    x.restore()
    title=1-sm((t-1.7)/.25) if t<3 else sm((t-18.3)/.25)
    if title>0:
        text='THE LAST SLICE' if t<3 else 'THE END?'
        x.select_font_face('DejaVu Sans',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(78); w=x.text_extents(text)[4]
        rr(x,540-w/2-36,330,w+72,130,14); x.set_source_rgba(.06,.05,.08,.92*title); x.fill(); x.move_to(540-w/2,422); x.set_source_rgba(1,1,1,title); x.show_text(text)
    return s
mix,put=soundtrack(D)
for a,b in((.5,1.55),(1.0,1.85)):
    for s_ in np.arange(a,b,.14): put(s_,noise(.06,100,1500)*np.exp(-60*tt(.06)),.25)
for at in(1.5,1.82): put(at,noise(.3,1500,6000)*np.exp(-9*tt(.3)),.18)
for at in(3.12,3.14,7.75): put(at,tone(700,1400,.14,14),.3)
for at in(3.6,6.35,6.5,8.95,9.45,10.75,11.55,13.65): put(at,whoosh(),.45)
for at in(3.85,6.95,9.42,12.0,12.45,12.6): put(at,thud(),.7)
for at in(4.15,4.6,5.0,5.45,5.9): put(at,tone(180,330,.3,5)*(1+.5*np.sin(2*np.pi*18*tt(.3))),.22)
put(6.45,tone(300,1200,.25,6),.35)
put(9.45,tone(250,900,.45,4)*(1+.7*np.sin(2*np.pi*22*tt(.45))),.45)
put(10.15,thud(),1); put(10.15,tone(1900,1880,.7,5),.25)
put(10.55,tone(2100,2100,.8,4),.4); put(10.55,tone(200,700,.2,8),.4)
put(12.9,np.concatenate([tone(f,f,.13,5) for f in(523,659,784,1046)]),.35)
put(13.93,thud(),1)
t_=tt(.7); f=520+330*np.sin(np.pi*t_/.7)**.6-150*t_/.7; ph=2*np.pi*np.cumsum(f)/SR
put(14.35,(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*t_/.7),.28)
put(17.2,tone(330,300,.35,3),.3); put(17.55,tone(262,180,.8,2.5),.3)
for i,at in enumerate(np.arange(0,13.6,.3)):
    n=(196,247,294,247,220,262,330,262)[i%8]; put(at,tone(n,n,.28,11)+.3*tone(2*n,2*n,.28,16),.12)
render('stick_example',frame,mix,D)
