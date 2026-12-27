# Stick figures: a drink sticks in a vending machine; all that shaking comes back at the end.
import math,os,random,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as c
from stick import *
D=19.8
teal=[K(0,420,'grab'),K(.2,400,'tug'),K(.4,425,'grab'),K(.6,400,'tug'),K(.8,425,'grab'),K(1.0,400,'tug'),K(1.2,425,'grab'),K(1.4,400,'tug'),K(1.6,425,'grab'),K(1.8,400,'tug'),K(2.0,425,'grab'),
 K(2.6,380,'look'),K(3.1,380,'stiff'),*run(3.3,4.2,380,170,-1,'skid'),K(4.5,170,'windup'),*run(4.7,5.35,180,320,1,'crouch'),
 K(5.65,480,'sit',1,GY-170,0,90),K(6.25,230,'flat',1,GY-28,-360,200),K(7.0,230,'flat',1,GY-28,-360),K(7.6,230,'sit',1,GY-50,-360),
 K(9.9,230,'sit',1,GY-50,-360),K(10.5,330,'slump',1,GY,-360),K(11.0,330,'sit',1,GY-50,-360),K(11.9,330,'sit',1,GY-50,-360),K(12.3,330,'up',1,GY-40,-360),
 K(13.2,330,'stiff',1,GY,-360),K(13.7,260,'flat',1,GY-30,-360,120),K(14.6,260,'flat',1,GY-30,-360),K(15.1,310,'stand',1,GY,-360),K(15.7,330,'cheer',1,GY,-360),
 K(16.2,340,'look',1,GY,-360),K(16.55,340,'windup',1,GY,-360),K(16.75,310,'yank',1,GY,-360),K(17.6,300,'stiff',1,GY,-360),K(18.3,300,'slump',1,GY,-360),K(19.8,300,'slump',1,GY,-360)]
pink=[K(0,975,'tug',-1),K(.2,955,'grab',-1),K(.4,975,'tug',-1),K(.6,955,'grab',-1),K(.8,975,'tug',-1),K(1.0,955,'grab',-1),K(1.2,975,'tug',-1),K(1.4,955,'grab',-1),K(1.6,975,'tug',-1),K(1.8,955,'grab',-1),K(2.0,975,'tug',-1),
 K(2.6,985,'look',-1),K(4.5,985,'look',-1),K(5.8,985,'stiff',-1),K(6.4,985,'look',-1),K(7.0,985,'shrug',-1),K(7.6,990,'crouch',-1),
 K(8.2,700,'jump',-1,GY-770,0,230),K(8.55,700,'stomp',-1,GY-760),K(8.85,700,'jump',-1,GY-900),K(9.15,700,'stomp',-1,GY-760),K(9.7,700,'look',-1,GY-760),
 K(10.3,975,'stand',-1,GY,0,120),K(10.9,975,'sit',-1,GY-50),K(11.9,975,'sit',-1,GY-50),K(12.3,975,'up',-1,GY-40),
 K(13.2,975,'stiff',-1),K(13.7,990,'sit',-1,GY-50,0,120),K(15.2,990,'sit',-1,GY-50),K(15.7,970,'stand',-1),K(16.7,970,'look',-1),K(17.1,975,'stiff',-1),K(17.5,975,'cheer',-1),K(19.8,975,'cheer',-1)]
MX,TOP=700,GY-760  # machine centre and top
CANS=((.90,.24,.24),(.20,.55,.95),(.98,.75,.15),(.25,.75,.40))
def can(x,px,py,col,rot=0):
    x.save(); x.translate(px,py); x.rotate(rot)
    rr(x,-24,-37,48,74,12); fill(x,col,6); rr(x,-24,-37,48,13,6); fill(x,(.82,.84,.88),5); rr(x,-14,-14,9,40,4); x.set_source_rgba(1,1,1,.5); x.fill()
    x.restore()
def background():
    s=c.ImageSurface(c.FORMAT_RGB24,W,H); x=c.Context(s); random.seed(9)
    g=c.LinearGradient(0,0,0,GY); g.add_color_stop_rgb(0,.13,.12,.32); g.add_color_stop_rgb(1,.93,.52,.45); x.set_source(g); x.paint()
    for _ in range(45): x.arc(random.uniform(0,W),random.uniform(0,420),random.uniform(2,4),0,7); fill(x,(1,.95,.8))
    px=-20
    while px<W:  # city skyline
        w=random.randint(110,200); h=random.randint(260,640); x.rectangle(px,GY-h,w-8,h); fill(x,(.20,.16,.34))
        for wy in range(GY-h+30,GY-60,70):
            for wx in range(int(px)+20,int(px+w)-50,55):
                if random.random()<.4: x.rectangle(wx,wy,24,34); fill(x,(1,.82,.45))
        px+=w
    x.rectangle(120,GY-620,18,620); fill(x,(.12,.12,.16),5); x.arc(129,GY-640,44,0,7); fill(x,(1,.92,.6),8)
    x.rectangle(0,GY-6,W,70); fill(x,(.55,.55,.62),7)
    g=c.LinearGradient(0,GY+64,0,H); g.add_color_stop_rgb(0,.24,.24,.30); g.add_color_stop_rgb(1,.10,.10,.14); x.rectangle(0,GY+64,W,H); x.set_source(g); x.fill()
    for i in range(4): rr(x,40+i*290,GY+230,170,26,13); fill(x,(.93,.85,.35))
    return s
def wobble(t):
    if t<2.0: return math.sin(t*31)*.035
    for h,a in((5.65,.07),(8.55,.04),(9.15,.05),(13.2,.05)):
        if 0<=t-h<.6: return math.sin((t-h)*30)*a*(1-(t-h)/.6)
    return 0
def machine(x,t):
    x.save(); x.translate(MX,GY); x.rotate(wobble(t)); x.translate(-MX,-GY)
    rr(x,MX-175,TOP,350,752,34); fill(x,(.86,.20,.26),10)
    rr(x,MX-140,TOP+30,280,70,18); fill(x,(1,.95,.85),7)
    x.select_font_face('DejaVu Sans',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(48); x.move_to(MX-x.text_extents('DRINKS')[4]/2,TOP+83); x.set_source_rgb(.86,.20,.26); x.show_text('DRINKS')
    rr(x,MX-145,TOP+125,290,450,20); fill(x,(.72,.90,.96),9)
    for row in range(3):
        y=TOP+215+row*145
        x.rectangle(MX-140,y+40,280,14); fill(x,(.35,.38,.45))
        for i in range(4):
            if (row,i)!=(1,2) and t<13.2: can(x,MX-100+i*67,y,CANS[(row+i)%4])
    if t<12.75:  # the stuck one hangs tipped over the edge
        can(x,MX+42,TOP+378,CANS[0],.75+(math.sin(t*26)*.18 if t<2.0 else 0)+(math.sin(t*40)*.1 if wobble(t) else 0))
    elif t<13.05: can(x,MX+42,TOP+378+sm((t-12.75)/.3)*290,CANS[0],(t-12.75)*9)
    rr(x,MX-110,GY-130,220,70,14); fill(x,(.12,.08,.10),8)
    x.move_to(MX-140,TOP+140); x.line_to(MX-60,TOP+140); x.line_to(MX-140,TOP+300); x.close_path(); x.set_source_rgba(1,1,1,.35); x.fill()
    x.restore()
def butterfly(x,t):
    if t<10.9 or t>13.6: return
    u=sm((t-10.9)/1.25); px=1120+(MX+120-1120)*u+math.sin(t*9)*50*(1-u); py=250+(TOP+360-250)*u+math.cos(t*7)*60*(1-u)
    if t>13.05: px+=(t-13.05)*500; py-=(t-13.05)*700
    x.save(); x.translate(px,py); x.scale(1.6,1.6); x.translate(-px,-py)
    f=abs(math.sin(t*(18 if u<1 or t>13 else 3)))*.8+.2
    for s in(-1,1):
        x.save(); x.translate(px+s*26*f,py-12); x.scale(30*f,38); x.arc(0,0,1,0,7); x.restore(); fill(x,(1,.85,.2),6)
    rr(x,px-6,py-34,12,52,6); fill(x,(.15,.1,.1)); x.restore()
random.seed(3)
FLOOD=[(random.uniform(150,1060),random.uniform(0,.9),random.uniform(0,1),random.uniform(-1.6,1.6),CANS[i%4]) for i in range(78)]
def flood(x,t):
    for i,(tx,d,h,rot,col) in enumerate(FLOOD):
        u=(t-13.2-d)/.55
        if u<0: continue
        u=min(u,1); ty=GY-18-h*h*(150 if 420<tx<900 else 95)
        can(x,MX+(tx-MX)*u,GY-95+(ty-GY+95)*u-math.sin(math.pi*u)*220,col,rot*u+(1-u)*9)
BG=background()
HITS=[(5.65,35),(6.25,24),(8.55,26),(9.15,34),(12.95,18),(13.2,45),(16.75,22)]
def frame(t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H); x=c.Context(s)
    x.set_source_surface(BG); x.paint()
    u=1-sm((t-1.3)/.6); z=1.12+.18*u  # open close on the action, then hold the wide shot
    x.save(); x.translate(540,960); x.scale(z,z); x.translate(-580-80*u,-1000-10*u)
    for h,a in HITS:
        if 0<=t-h<.3: k=a*(1-(t-h)/.3); x.translate(math.sin(t*90)*k,math.cos(t*77)*k)
    x.set_source_surface(BG); x.paint()
    machine(x,t)
    kt,kp=track(teal,t),track(pink,t); jt,jp=joints(kt),joints(kp)
    for keys,k,j,col,who in((pink,kp,jp,PINK,'pink'),(teal,kt,jt,TEAL,'teal')):
        if k[1]>GY-300:
            x.save(); x.translate(k[0],GY+4); x.scale(115,17); x.arc(0,0,1,0,7); x.set_source_rgba(0,0,0,.25); x.fill(); x.restore()
        old=joints(track(keys,t-2/FPS))
        if t>2.1 and math.dist(old['neck'],j['neck'])+math.dist(old['h1'],j['h1'])>150:
            for back,al in((2.0,.16),(1.0,.3)): figure(x,joints(track(keys,t-back/FPS)),col,who,al,k[3])
        figure(x,j,col,who,1,k[3])
    butterfly(x,t); flood(x,t)
    if 15.3<t:  # teal opens one very shaken can
        h=jt['h1']; can(x,h[0]+10,h[1]-25,CANS[0],.2)
        if t>16.75:
            u=min(1,(t-16.75)/.12)*(1 if t<17.8 else max(0,1-(t-17.8)/.4))
            hx,hy=jt['head']
            for i in range(60):
                p=(t*2.6+i*.137)%1; side=math.sin(i*5.1)
                x.arc(h[0]+10+(hx-h[0]-10)*p+side*120*p,h[1]-60+(hy-h[1]+60)*p-math.sin(math.pi*p)*(120+i%5*30),(9+i%4*3)*u,0,7); fill(x,(.92,.98,1),3)
            if t>17.4:  # drips
                for i in range(7):
                    p=(t*1.3+i*.29)%1; x.arc(hx-60+i*20,hy-30+p*190,8,0,7); fill(x,(.75,.90,1),3)
    for h,a in HITS:
        u=(t-h)/.22
        if 0<=u<1:
            at={5.65:(530,GY-300),6.25:(230,GY-10),8.55:(MX,TOP),9.15:(MX,TOP),12.95:(MX,GY-95),13.2:(MX,GY-95),16.75:(400,GY-330)}[h]
            x.set_line_cap(c.LINE_CAP_ROUND); x.set_source_rgba(1,1,1,1-u); x.set_line_width(16*(1-u)+4)
            for i in range(9):
                an=i*.7+h; x.move_to(at[0]+math.cos(an)*(50+90*u),at[1]+math.sin(an)*(50+90*u)); x.line_to(at[0]+math.cos(an)*(100+130*u),at[1]+math.sin(an)*(100+130*u)); x.stroke()
    def mark(px,py,ch,size,col):
        x.select_font_face('DejaVu Sans',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(size); x.move_to(px-x.text_extents(ch)[4]/2,py); x.text_path(ch)
        x.set_source_rgb(.1,.06,.08); x.set_line_width(14); x.set_line_join(c.LINE_JOIN_ROUND); x.stroke_preserve(); x.set_source_rgb(*col); x.fill()
    if 2.6<t<3.3: mark(380,GY-420,'?',110,(1,1,1))
    if 9.7<t<10.2: mark(860,TOP-120,'?!',90,(1,1,1))
    if 12.3<t<12.75: mark(330,GY-330,'!',130,(1,.85,.1)); mark(975,GY-330,'!',130,(1,.85,.1))
    x.restore()
    title=1-sm((t-1.3)/.25) if t<3 else sm((t-18.6)/.25)
    if title>0:
        text='STUCK!' if t<3 else 'THE END?'
        x.select_font_face('DejaVu Sans',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(120 if t<3 else 90); w=x.text_extents(text)[4]
        rr(x,540-w/2-36,210,w+72,160,14); x.set_source_rgba(.06,.05,.08,.92*title); x.fill(); x.move_to(540-w/2,330); x.set_source_rgba(1,.85,.2,title); x.show_text(text)
    return s
mix,put=soundtrack(D)
for at in np.arange(0,2.0,.2): put(at,thud(),.35); put(at+.05,tone(900,860,.1,30),.15)
for at in(2.62,12.3): put(at,tone(700,1400,.14,14),.3)
for a,b in((3.35,4.2),(4.75,5.3)):
    for s_ in np.arange(a,b,.14): put(s_,noise(.06,100,1500)*np.exp(-60*tt(.06)),.3)
for at in(5.4,5.75,7.75,8.65,10.0,16.55): put(at,whoosh(),.45)
for at in(5.65,6.25,8.55,9.15,13.65): put(at,thud(),.8)
for at in np.arange(10.9,12.1,.18): put(at,tone(1500,1900,.1,20),.1)
put(12.75,tone(900,200,.3,5),.3); put(12.95,thud(),.9)
for i,(tx,d,h,rot,col) in enumerate(FLOOD): put(13.2+d+.5,tone(1300+i*23%700,1250+i*23%700,.12,30),.16)
put(13.2,noise(1.2,200,3000)*np.exp(-2.5*tt(1.2)),.35)
put(15.7,np.concatenate([tone(f,f,.13,5) for f in(523,659,784,1046)]),.3)
put(16.65,tone(2500,900,.06,40),.6); put(16.75,noise(1.3,2500,9000)*np.exp(-2.2*tt(1.3)),.55)
for at in(17.5,17.72,17.94): put(at,tone(600,900,.14,12),.25)
put(18.6,tone(330,300,.35,3),.3); put(18.95,tone(262,180,.8,2.5),.3)
for i,at in enumerate(np.arange(2.2,12.6,.34)):
    n=(220,262,330,262,196,247,294,247)[i%8]; put(at,tone(n,n,.3,10)+.3*tone(2*n,2*n,.3,15),.11)
render('002_stuck_drink',frame,mix,D)
