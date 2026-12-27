# Story format (owner's example, 2026-12-26): title bar, picture window, counter bar, reacting host, one-word captions.
import math,os,random,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as c, kit, stick
from kit import run, ease, W, H
kit.VOICE,kit.PITCH='narrator_deep.flac',(75,185)  # "Jeremy Q", voice donation, CC0; livelier and deeper
LINES=[
 "At midnight, time stops for everyone on Earth. Everyone, except you.",
 "The first night, it only lasts one minute. The whole world is frozen, and only you can move.",
 "So you eat a cookie. Nobody sees. Best minute of your life!",
 "The next night, time stops for two minutes. Then four. Then eight. It keeps doubling.",
 "By day eleven, you get seventeen hours all to yourself. You learn the drums. You fix the fence. People think you're magic.",
 "Then on day fifteen, you find footprints that aren't yours.",
 "They lead to an old man on a park bench. And he is moving too.",
 "I couldn't stop using it, he says. My last night lasted thirty years, all alone.",
 "Here's the rule. If you do anything while time is stopped, the next night is twice as long. To end it, you have to sit still the whole time.",
 "And tonight, time stops for twenty-two days.",
 "So you sit. No phone. No snacks. After one hour, your nose itches. After nine days, you're naming the floorboards.",
 "Then, finally, the clock moves. You did it! Time is back to normal.",
 "But at the next midnight, your little brother walks in and asks, why is Mom frozen?",
 "He can move too. He is four years old. He has never sat still in his life.",
]
def rgb(x,col,a=1): x.set_source_rgba(*col,a)
def shade(col,k): return tuple(min(1,v*k) for v in col)
def ell(x,cx,cy,rx,ry):
    x.save(); x.translate(cx,cy); x.scale(rx,ry); x.new_sub_path(); x.arc(0,0,1,0,7); x.restore()
def rr(x,a,b,w,h,r): stick.rr(x,a,b,w,h,r)
def grad(x,x0,y0,x1,y1,a,b):
    g=c.LinearGradient(x0,y0,x1,y1); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); x.set_source(g)
def ball(x,cx,cy,rx,ry,col,line=5):  # soft 3D look: light from upper left, dark rim
    g=c.RadialGradient(cx-rx*.4,cy-ry*.45,1,cx,cy,max(rx,ry)*1.25)
    g.add_color_stop_rgb(0,*shade(col,1.35)); g.add_color_stop_rgb(.55,*col); g.add_color_stop_rgb(1,*shade(col,.6))
    ell(x,cx,cy,rx,ry); x.set_source(g)
    if line: x.fill_preserve(); rgb(x,(.10,.07,.12)); x.set_line_width(line); x.stroke()
    else: x.fill()
def box(x,a,b,w,h,r,col,line=5):
    rr(x,a,b,w,h,r); grad(x,a,b,a+w*.35,b+h,shade(col,1.18),shade(col,.72))
    if line: x.fill_preserve(); rgb(x,(.10,.07,.12)); x.set_line_width(line); x.stroke()
    else: x.fill()
def tube(x,pts,w,col):
    x.set_line_cap(c.LINE_CAP_ROUND); x.set_line_join(c.LINE_JOIN_ROUND)
    for dw,cl,off in((10,(.10,.07,.12),0),(0,shade(col,.82),0),(-w*.55,shade(col,1.12),-w*.14)):
        x.move_to(pts[0][0]+off,pts[0][1]+off)
        for p in pts[1:]: x.line_to(p[0]+off,p[1]+off)
        rgb(x,cl); x.set_line_width(max(2,w+dw)); x.stroke()
SKIN=(.98,.78,.60)
LOOK=dict(you=((.98,.76,.14),(.95,.38,.10),(.22,.30,.62)), old=((.36,.55,.45),(.95,.95,.97),(.30,.24,.30)),
          bro=((.28,.70,.95),(.95,.38,.10),(.28,.70,.95)), mom=((.85,.30,.55),(.40,.18,.10),(.35,.22,.45)))
def person(x,px,py,s,kind,t=0,arms='down',eyes='open',mouth='smile',sit=False,look=0):
    """(px,py) = between the feet, or the seat when sitting. s = scale (1 is about 520 px tall)."""
    top,hair,legs=LOOK[kind]; x.save(); x.translate(px,py); x.scale(s,s)
    if not sit:
        rgb(x,(0,0,0),.25); ell(x,0,6,120,22); x.fill()
    hip=-60 if sit else -150; by=hip-150+math.sin(t*3)*3
    for side in(-1,1):
        if sit: tube(x,[(side*35,hip),(side*105,hip+5),(side*100,hip+120)],52,legs); ball(x,side*108,hip+132,42,24,(.25,.18,.20))
        else: tube(x,[(side*35,hip),(side*42,-22)],56,legs); ball(x,side*50,-14,46,24,(.25,.18,.20))
    box(x,-85,by,170,hip-by+28,60,top)
    hands=dict(down=((-125,by+150),(125,by+150)), up=((-150,by-120),(150,by-120)), hips=((-95,by+125),(95,by+125)),
               point=((-120,by+150),(215,by+20)), hold=((-30,by+100),(30,by+100)), mouth=((-120,by+150),(20,by-35)),
               strum=((-60+math.sin(t*14)*14,by+115),(120,by+75)), hammer=((-110,by+130),(165,by+20+math.sin(t*12)*70)))[arms]
    head=by-105
    def arm(side,h): tube(x,[(side*68,by+40),((side*68+h[0])/2+side*38,(by+40+h[1])/2+18),h],40,top); ball(x,h[0],h[1],28,28,SKIN)
    arm(-1,hands[0])
    if arms!='mouth': arm(1,hands[1])
    ball(x,0,head,122,116,SKIN)
    if kind=='old':
        for dx,dy,r in((-105,-35,38),(105,-35,38),(0,75,50),(-45,62,38),(45,62,38),(0,110,34)): ball(x,dx,head+dy,r,r*.85,hair,3)
    else:
        for dx,dy,r in((-60,-92,52),(0,-112,62),(62,-90,50),(-100,-55,36),(100,-55,36)): ball(x,dx,head+dy,r,r*.8,hair,3)
        if kind=='mom': ball(x,0,head-175,48,45,hair,3)
    blink=(t%3.3)<.12
    for side in(-1,1):
        ex,ey=side*46+look*16,head-12
        if eyes=='closed' or blink and eyes!='wide':
            x.move_to(ex-24,ey); x.curve_to(ex-8,ey+14,ex+8,ey+14,ex+24,ey); rgb(x,(.10,.07,.12)); x.set_line_width(9); x.stroke()
        elif eyes=='happy':
            x.move_to(ex-24,ey+8); x.curve_to(ex-8,ey-20,ex+8,ey-20,ex+24,ey+8); rgb(x,(.10,.07,.12)); x.set_line_width(10); x.stroke()
        else:
            k=1.3 if eyes=='wide' else 1
            ell(x,ex,ey,28*k,33*k); rgb(x,(1,1,1)); x.fill_preserve(); rgb(x,(.10,.07,.12)); x.set_line_width(5); x.stroke()
            rgb(x,(.10,.07,.12)); ell(x,ex+look*9,ey+3,14,17); x.fill(); rgb(x,(1,1,1)); ell(x,ex+look*9+6,ey-5,5,6); x.fill()
        brow=-22 if eyes=='wide' else 0
        x.move_to(ex-22,ey-48+brow+side*(-6 if eyes=='wide' else 0)); x.line_to(ex+22,ey-48+brow); rgb(x,shade(hair,.55)); x.set_line_width(11); x.stroke()
    ball(x,look*20,head+22,17,14,shade(SKIN,.95),0)
    rgb(x,(.35,.08,.10))
    mx,my=look*14,head+56
    if mouth=='talk': mouth='o' if int(t*9)%2 else 'smile'
    if mouth=='o': ell(x,mx,my,18,22); x.fill()
    elif mouth=='grin': x.move_to(mx-42,my-10); x.curve_to(mx-30,my+44,mx+30,my+44,mx+42,my-10); x.close_path(); x.fill()
    elif mouth=='flat': x.set_line_width(9); x.move_to(mx-28,my); x.line_to(mx+28,my); x.stroke()
    else: x.set_line_width(9); x.move_to(mx-30,my-6); x.curve_to(mx-12,my+18,mx+12,my+18,mx+30,my-6); x.stroke()
    if arms=='mouth': arm(1,(20,head+70))
    x.restore()
# ---- scene window is 1080 x 930 ----
def window(x,a,b,w,h,night=True):
    x.rectangle(a,b,w,h); grad(x,a,b,a,b+h,(.05,.07,.30) if night else (.35,.70,1),(.22,.20,.55) if night else (.80,.94,1)); x.fill()
    if night:
        ball(x,a+w*.72,b+h*.28,42,42,(1,.93,.65),0)
        for i in range(14): ball(x,a+(i*97)%w,b+(i*61)%h,3,3,(1,1,1),0)
    x.set_line_width(20); rgb(x,(.96,.90,.78)); x.rectangle(a,b,w,h); x.stroke(); x.move_to(a+w/2,b); x.line_to(a+w/2,b+h); x.move_to(a,b+h/2); x.line_to(a+w,b+h/2); x.stroke()
def room(x,wall,floor,night=True,win=True):
    grad(x,0,0,0,650,shade(wall,1.15),shade(wall,.75)); x.rectangle(-200,-200,1500,880); x.fill()
    if win: window(x,90,90,290,330,night)
    x.rectangle(-200,650,1500,500); grad(x,0,650,0,930,shade(floor,1.1),shade(floor,.65)); x.fill()
    rgb(x,(.10,.07,.12),.5); x.set_line_width(5)
    for i in range(-6,14): x.move_to(540+(i*110-540)*.55,650); x.line_to(540+(i*110-540)*1.9,1100); x.stroke()
    x.move_to(-200,650); x.line_to(1300,650); x.stroke()
def outside(x,night=False):
    grad(x,0,0,0,640,(.08,.10,.34) if night else (.20,.62,1),(.45,.30,.60) if night else (.78,.93,1)); x.rectangle(-200,-200,1500,900); x.fill()
    if night:
        ball(x,850,160,70,70,(1,.93,.65),0)
        for i in range(40): ball(x,(i*137)%1080,(i*71)%420,4,4,(1,1,1),0)
    else:
        for cx,cy in((180,140),(760,90)):
            for dx,r in((0,70),(70,50),(-70,48)): ball(x,cx+dx,cy,r,r*.7,(.97,.98,1),0)
    for cx,r,col in((100,330,(.25,.66,.30)),(620,420,(.20,.55,.30)),(1050,300,(.28,.70,.32))): ball(x,cx,760,r,r*.75,shade(col,.7 if night else 1),0)
    x.rectangle(-200,650,1500,500); grad(x,0,650,0,930,(.45,.78,.28),(.24,.48,.18)); x.fill()
def clock(x,cx,cy,r,mins,glow=False):
    if glow: ball(x,cx,cy,r*1.25,r*1.25,(.35,.75,1),0)
    ball(x,cx,cy,r,r,(.93,.30,.30)); ball(x,cx,cy,r*.84,r*.84,(.98,.97,.93),3)
    rgb(x,(.10,.07,.12)); x.set_line_cap(c.LINE_CAP_ROUND)
    for i in range(12):
        a=i*math.pi/6; x.set_line_width(r*.04); x.move_to(cx+math.sin(a)*r*.68,cy-math.cos(a)*r*.68); x.line_to(cx+math.sin(a)*r*.77,cy-math.cos(a)*r*.77); x.stroke()
    for val,ln,w in((mins/60*math.pi/6,.42,.08),(mins/60*2*math.pi,.66,.05)):
        x.set_line_width(r*w); x.move_to(cx,cy); x.line_to(cx+math.sin(val)*r*ln,cy-math.cos(val)*r*ln); x.stroke()
    ball(x,cx,cy,r*.07,r*.07,(.10,.07,.12),0)
def frost(x,a=.28):
    rgb(x,(.35,.62,1),a); x.rectangle(-200,-200,1500,1400); x.fill()
def drops(x):  # spilled juice hanging in the air
    ball(x,830,430,55,70,(.95,.95,1),5)
    for i,(dx,dy,r) in enumerate(((0,90,22),(-30,140,16),(20,185,26),(-8,245,14),(40,120,12))): ball(x,830+dx,430+dy,r,r*1.3,(1,.62,.10),4)
def bird(x,px,py):
    ball(x,px,py,40,28,(.95,.35,.30)); ball(x,px+38,py-20,22,22,(.95,.35,.30)); tube(x,[(px-10,py-5),(px-55,py-55)],18,(.75,.22,.22))
def cookie(x,px,py,r,bites=0):
    ball(x,px,py,r,r*.92,(.86,.60,.30))
    for dx,dy in((-.4,-.3),(.3,-.45),(.45,.2),(-.1,.15),(-.45,.4),(.1,.55)): ball(x,px+dx*r,py+dy*r,r*.13,r*.11,(.32,.16,.08),0)
def bed(x,a,b):
    box(x,a,b,520,130,30,(.62,.36,.22)); box(x,a+15,b-55,490,100,40,(.35,.55,.95)); box(x,a+20,b-110,160,75,35,(.97,.97,1)); box(x,a-30,b-190,55,330,18,(.52,.30,.18))
def bench(x,cy=640):
    for dy in(-170,-105): box(x,230,cy+dy,620,48,14,(.66,.42,.22))
    box(x,210,cy-20,660,50,16,(.72,.47,.26))
    for dx in(270,780): box(x,dx,cy+20,36,130,8,(.25,.25,.30))
def big(x,text,cx,cy,size,col):
    x.select_font_face('Inter Display',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(size); w=x.text_extents(text)[4]
    x.move_to(cx-w/2,cy); x.text_path(text); x.set_line_join(c.LINE_JOIN_ROUND); rgb(x,(.08,.05,.10)); x.set_line_width(size*.18); x.stroke_preserve(); rgb(x,col); x.fill()
# ---- shots: each gets (x, u) where u counts seconds since the shot began ----
NIGHT=(.38,.34,.78); WARM=(1,.72,.36); TEAL=(.30,.78,.75); FLOOR=(.78,.50,.30)
def s_hook(x,u):
    room(x,NIGHT,FLOOR); clock(x,790,230,120,719); drops(x)
    person(x,540,760,1.15,'you',0,'down','wide','flat',sit=True); frost(x)
def s_only(x,u):
    room(x,NIGHT,FLOOR); drops(x); person(x,230,860,1.0,'mom',0,'point','wide','o'); person(x,850,860,.75,'bro',0,'up','wide','o'); frost(x,.5)
    person(x,540,880,1.15,'you',u,'up' if int(u*3)%2 else 'hips','open','smile',look=1 if int(u*1.5)%2 else -1)
    for t_,px,py in(('FROZEN',230,250),('FROZEN',850,370),('YOU',540,150)): big(x,t_,px,py,84 if t_=='YOU' else 62,(1,.82,.20) if t_=='YOU' else (.72,.90,1))
def s_finger(x,u):
    room(x,NIGHT,FLOOR,win=False); tube(x,[(-60,720),(330,640)],240,LOOK['you'][0]); ball(x,430,620,150,135,SKIN)
    for i in range(3): tube(x,[(470,650+i*62),(600,680+i*62)],62,SKIN)
    tube(x,[(500,560),(760,560-max(0,math.sin(u*5))*70)],72,SKIN); big(x,'DON\'T MOVE',540,230,120,(1,.25,.22)); frost(x,.18)
def s_clock(x,u):
    room(x,NIGHT,FLOOR,win=False); clock(x,540,490,250,720,True); big(x,'+1 MINUTE',540,160,120,(.55,.95,1))
def s_hours(x,u):
    room(x,NIGHT,FLOOR,win=False); clock(x,540,490,250,720+u*300,True); big(x,'17 HOURS',540,165,140,(1,.82,.20))
def s_stopped(x,u):
    outside(x,True); bird(x,720,300); bird(x,360,190); drops(x); person(x,260,850,.9,'you',u,'up','wide','o',look=1); frost(x,.2)
def s_cookie(x,u):
    room(x,WARM,FLOOR); box(x,560,520,470,240,26,(.30,.62,.66)); ball(x,790,490,120,45,(.75,.90,1))
    for dx,dy in((-50,-30),(40,-45),(5,-5)): cookie(x,790+dx,490+dy,50)
    person(x,330,840,1.1,'you',u,'point' if u<1 else 'mouth','happy','o',look=1)
def s_bliss(x,u):
    room(x,WARM,FLOOR,win=False); person(x,540,1010+math.sin(u*9)*6,1.55,'you',u,'hold','happy','grin'); cookie(x,540,800,85)
    for i in range(9): a=i*.7+u; ball(x,540+math.cos(a)*380,380+math.sin(a)*280,16,16,(1,.95,.45),0)
def s_double(x,u):
    room(x,NIGHT,FLOOR,win=False)
    n=2**min(3,int(u/1.0))*1
    n={0:2,1:2,2:4,3:8}.get(min(3,int(u/.9)),8)
    clock(x,540,300,200,720+n,True); big(x,f'{n} MIN',540,720,170,(1,.82,.20))
    person(x,190,900,.75,'you',u,'up','wide','grin'); person(x,900,900,.75,'you',u+1,'hips','happy','smile')
def s_drums(x,u):
    room(x,TEAL,FLOOR); person(x,540,800,1.15,'you',u,'up' if int(u*6)%2 else 'hips','happy','grin')
    for side in(-1,1):
        box(x,540+side*300-100,640,200,170,30,(.92,.25,.30)); ball(x,540+side*300,640,105,30,(.97,.95,.90)); ball(x,540+side*370,430+math.sin(u*22+side)*8,110,18,(1,.82,.25))
        tube(x,[(540+side*370,445),(540+side*370,830)],14,(.55,.58,.66))
    ball(x,540,760,150,150,(.20,.55,.95)); ball(x,540,760,100,100,(.97,.95,.90))
    for i in range(3): big(x,('BOOM','BAP','TSS')[i],200+i*340,200+(i%2)*90,80+20*(int(u*6+i)%2),(1,.95,.45))
def s_fence(x,u):
    outside(x)
    for i in range(9): box(x,40+i*120,430+(70*max(0,1-u) if i==5 else 0),80,300,20,(.97,.93,.84))
    box(x,20,520,1060,42,10,(.85,.78,.66))
    person(x,480,880,1.05,'you',u,'hammer','open','smile',look=1); box(x,640,540+math.sin(u*12)*70,110,60,12,(.55,.58,.66)); drops(x)
def s_genius(x,u):
    outside(x)
    for px,k in((150,'mom'),(930,'mom'),(330,'old'),(760,'old')): person(x,px,800,.75,k,u,'up','happy','grin')
    person(x,540,880,1.0,'you',u,'hips','happy','grin'); big(x,'MAGIC!',540,190,150,(1,.82,.20))
    for i in range(30): ball(x,(i*89+40)%1080,(u*260+i*57)%700,11,15,((1,.3,.3),(.3,.8,1),(1,.85,.2))[i%3],0)
def prints(x,u,n=9):
    for i in range(min(n,int(u*4)+1)):
        px,py=300+i*85,760-i*40; k=1.25-i*.06
        for side in(-1,1):
            ball(x,px+side*38*k,py+side*14,30*k,48*k,(.55,.85,1),4)
def s_prints(x,u):
    outside(x,True); x.rectangle(-200,650,1500,500); rgb(x,(.16,.17,.28)); x.fill(); prints(x,u); person(x,120,700,.55,'you',u,'down','wide','o',look=1); frost(x,.15)
def s_shock(x,u):
    outside(x,True); person(x,540,1180,2.0,'you',u,'down','wide','o'); frost(x,.15)
def s_oldfar(x,u):
    outside(x,True); bench(x); person(x,540,628,.85,'old',u,'hold','open','smile',sit=True); frost(x,.18); person(x,110,900,.7,'you',u,'down','wide','o',look=1)
def s_oldnear(x,u):
    outside(x,True); bench(x,900); person(x,540,880,1.75,'old',u,'down','open' if u>.8 else 'closed','flat' if u<.8 else 'smile',sit=True)
def s_oldtalk(x,u):
    outside(x,True); bench(x,900); person(x,540,880,1.7,'old',u,'hold','open','talk',sit=True)
def s_thirty(x,u):
    outside(x,True); ball(x,540,400,330,330,(.55,.75,1),0); clock(x,540,480,230,720+u*400); big(x,'30 YEARS',540,165,150,(1,.30,.25))
def s_rule(x,u):
    outside(x,True); bench(x); person(x,690,628,.85,'old',u,'point','open','talk',sit=True,look=-1); person(x,280,640,.8,'you',u,'hold','wide','flat',sit=True,look=1)
    box(x,190,50,700,200,30,(.98,.95,.82)); big(x,'DO ANYTHING = DOUBLES',540,135,52,(.95,.30,.22)); big(x,'SIT STILL = IT ENDS',540,215,58,(.20,.65,.35))
def s_calendar(x,u):
    room(x,NIGHT,FLOOR,win=False); box(x,250,120,580,600,36,(.98,.97,.93)); box(x,250,120,580,140,36,(.93,.28,.28)); big(x,'TONIGHT',540,225,88,(1,1,1))
    big(x,str(min(22,1+int(u*16))),540,540,300,(.15,.12,.30)); big(x,'DAYS',540,665,100,(.15,.12,.30))
def s_sit(x,u):
    room(x,NIGHT,FLOOR); bed(x,480,620); person(x,400,800,1.0,'you',u,'hold','open','flat',sit=True)
    for i,(t_,px) in enumerate((('PHONE',820),('SNACKS',960))):
        if u>i*.9: box(x,px-90,330+i*170,190,100,24,(.97,.97,1)); big(x,t_,px+5,398+i*170,42,(.2,.2,.3)); tube(x,[(px-70,345+i*170),(px+80,415+i*170)],16,(1,.22,.2))
    frost(x)
def s_nose(x,u):
    room(x,NIGHT,FLOOR,win=False); person(x,540+math.sin(u*40)*3,1190,2.1,'you',0,'down','wide','flat')
    ball(x,540,600,44,36,(1,.42,.38),4); big(x,'1 HOUR IN',540,150,120,(1,.82,.20)); frost(x,.2)
def s_boards(x,u):
    grad(x,0,0,0,930,(.80,.52,.32),(.55,.34,.20)); x.rectangle(-200,-200,1500,1400); x.fill()
    rgb(x,(.25,.13,.08)); x.set_line_width(12)
    for i in range(6):
        x.move_to(-100,120+i*180); x.line_to(1180,120+i*180); x.stroke()
    for i,n in enumerate(('GARY','LINDA','SIR CREAKS')):
        if u>i*.5:
            px,py=(260,800,500)[i],(260,400,600)[i]
            for side in(-1,1): ball(x,px+side*80,py,55,65,(1,1,1)); ball(x,px+side*80+math.sin(u*3+i)*14,py+8,24,28,(.1,.07,.12),0)
            big(x,n,px,py+150,90,(1,.95,.80))
    big(x,'9 DAYS IN',540,130,100,(1,.82,.20))
def s_tick(x,u):
    room(x,(.98,.66,.42),FLOOR,win=False); clock(x,540,420,300,720+(1 if u>.6 else 0),u>.6)
def s_yay(x,u):
    room(x,WARM,FLOOR,night=False); person(x,540,860-abs(math.sin(u*7))*90,1.25,'you',u,'up','happy','grin')
    for i in range(34): ball(x,(i*89+40)%1080,(u*330+i*57)%930,12,17,((1,.3,.3),(.3,.8,1),(1,.85,.2))[i%3],0)
def s_hug(x,u):
    room(x,WARM,FLOOR); bed(x,520,660); person(x,430,850,1.1,'you',u,'point','happy','smile',look=1); person(x,640,850,.68,'bro',u,'up','happy','grin',look=-1)
def s_whisper(x,u):
    room(x,WARM,FLOOR,win=False); person(x,330,1110,1.6,'bro',u,'mouth','open','talk',look=1); person(x,860,1190,1.9,'you',u,'down','wide','flat',look=-1)
def s_mom(x,u):
    room(x,NIGHT,FLOOR,win=False); box(x,330,90,420,640,16,(.99,.85,.50)); person(x,540,800,1.1,'mom',0,'point','wide','o'); drops(x); frost(x,.3)
def s_four(x,u):
    room(x,WARM,FLOOR)
    for i,dx in enumerate((-260,0,260)):
        if i==1: person(x,540+math.sin(u*5)*260,860-abs(math.sin(u*9))*130,.95,'bro',u,'up','happy','grin',look=1 if math.cos(u*5)>0 else -1)
    for i in range(3): ball(x,180+i*330+math.sin(u*7+i)*60,200+abs(math.sin(u*6+i*2))*200,45,45,((1,.3,.3),(.3,.8,1),(1,.85,.2))[i])
def s_end(x,u):
    room(x,NIGHT,FLOOR,win=False); clock(x,540,330,230,719,True); person(x,540,1010,1.25,'you',u,'mouth','wide','o')
def plan(S,say,D):
    """(start, shot, zoom from, zoom to): a new picture every few seconds."""
    def w(word,line):  # the word as spoken in that line
        n=1
        while say(word,n)<S[line]-.05: n+=1
        return say(word,n)-.1
    return [(0,s_only,1.0,1.1),(S[1],s_clock,1.0,1.2),(w('whole',1),s_stopped,1.15,1.0),(S[2],s_cookie,1.0,1.15),(w('best',2),s_bliss,1.0,1.1),
     (S[3],s_double,1.1,1.0),(S[4],s_hours,1.15,1.0),(w('learn',4),s_drums,1.0,1.15),(w('fix',4),s_fence,1.15,1.0),(w('people',4),s_genius,1.0,1.12),
     (S[5],s_prints,1.0,1.12),(w('footprints',5)+.5,s_shock,1.0,1.2),(S[6],s_oldfar,1.0,1.18),(w('and',6),s_oldnear,1.0,1.12),(S[7],s_oldtalk,1.05,1.15),(w('my',7),s_thirty,1.0,1.12),
     (S[8],s_rule,1.0,1.08),(w('to',8),s_sit,1.2,1.3),(S[9],s_calendar,1.0,1.12),(S[10],s_sit,1.0,1.15),(w('after',10),s_nose,1.0,1.18),(w('nine',10)-.4,s_boards,1.1,1.0),
     (S[11],s_tick,1.0,1.2),(w('did',11)-.3,s_yay,1.0,1.1),(S[12],s_hug,1.0,1.14),(w('asks',12),s_whisper,1.0,1.1),(w('why',12),s_mom,1.0,1.2),(S[13],s_four,1.05,1.0),(w('never',13),s_end,1.0,1.2)]
BAR=['MIDNIGHT']+['DAY 1: 1 MINUTE']*2+['DAY 4: 8 MINUTES','DAY 11: 17 HOURS']+['DAY 15: 11 DAYS']*4+['DAY 16: 22 DAYS']*2+['TIME IS BACK']+['MIDNIGHT AGAIN']*2
MOOD=['shock','think','happy','point','happy','shock','point','think','point','shock','think','happy','shock','shock']
def host(x,t,mood):
    """Our teal stick figure, reacting to each line."""
    pose=dict(shock='cheer',think='look',happy='stand',point='reach')[mood]
    if mood=='shock': pose='shrug'
    if mood=='point': pose='up'
    x.save(); x.translate(540,1885); x.scale(1.02,1.02)
    rgb(x,(0,0,0),.35); ell(x,0,4,90,14); x.fill()
    j=stick.joints((0,0,list(stick.P[pose]),1,0)); stick.figure(x,j,stick.TEAL,'teal')
    hx,hy=j['head']; hy+=math.sin(t*4)*1.5
    rgb(x,(.05,.10,.12))
    for dx in(-15,15):
        if mood=='happy': x.set_line_width(5); x.move_to(hx+dx-9,hy-4); x.curve_to(hx+dx-3,hy-15,hx+dx+3,hy-15,hx+dx+9,hy-4); x.stroke()
        else:
            rgb(x,(1,1,1)); ell(x,hx+dx,hy-7,12 if mood=='shock' else 9,14 if mood=='shock' else 11); x.fill(); rgb(x,(.05,.10,.12)); ell(x,hx+dx+(5 if mood=='think' else 0),hy-(11 if mood=='think' else 6),5,6); x.fill()
    talk=int(t*8)%2
    ell(x,hx,hy+19,8 if talk else 11,11 if talk else 4); x.fill()
    x.restore()
def make(D_holder={}):
    cache={}
    def draw(x,t,S,say):
        if not cache: cache['plan']=plan(S,say,0)
        p=cache['plan']; i=max(k for k,q in enumerate(p) if q[0]<=t or k==0); t0,shot,z0,z1=p[i]; t1=p[i+1][0] if i+1<len(p) else t0+3.5
        line=max([k for k,s in enumerate(S) if s<=t] or [0])
        g=c.RadialGradient(540,1650,50,540,1400,1100); g.add_color_stop_rgb(0,.30,.17,.55); g.add_color_stop_rgb(1,.07,.04,.17); x.set_source(g); x.paint()
        x.save(); x.rectangle(0,350,1080,930); x.clip(); x.translate(0,350)
        z=z0+(z1-z0)*ease((t-t0)/max(.5,t1-t0)); x.translate(540,465); x.scale(z,z); x.translate(-540,-465)
        x.save(); shot(x,max(0,t-t0)); x.restore(); x.restore()
        x.rectangle(0,160,1080,190); rgb(x,(.96,.95,.92)); x.fill()
        x.select_font_face('Inter Display',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(52)
        for row,parts in enumerate(((('What If Time Stopped For All But ',0),('YOU',1)),(('...And It Kept ',0),('DOUBLING',1),('?',0)))):
            px=540-sum(x.text_extents(s)[4] for s,_ in parts)/2
            for s,red in parts:
                x.move_to(px,240+row*72); rgb(x,(.86,.08,.10) if red else (.07,.06,.09)); x.show_text(s); px+=x.text_extents(s)[4]
        x.rectangle(0,1280,1080,130); rgb(x,(.96,.95,.92)); x.fill()
        big_day=BAR[line]; x.set_font_size(72); x.move_to(540-x.text_extents(big_day)[4]/2,1372); rgb(x,(.07,.06,.09)); x.show_text(big_day)
        if line!=11:
            box(x,24,1812,430,84,24,(.10,.14,.32),4)
            for dx in(58,88): box(x,dx,1832,18,44,5,(.55,.95,1),0)
            x.set_font_size(46); x.move_to(130,1870); rgb(x,(1,1,1)); x.show_text('TIME STOPPED')
        host(x,t,MOOD[line])
    return draw
def captions(x,t,tm):
    """One or two words at a time, big, inside the picture."""
    groups=[]
    for w in tm:
        g=groups[-1] if groups else None
        if g and len(g)<2 and g[-1][2][-1] not in '.!?,' and g[-1][3]==w[3] and len(g[0][2])+len(w[2])<=8: g.append(w)
        else: groups.append([w])
    for i,g in enumerate(groups):
        end=groups[i+1][0][0] if i+1<len(groups) else g[-1][1]+.5
        if g[0][0]-.03<=t<end-.03:
            pop=1+.18*(1-ease((t-g[0][0])/.12))
            big(x,' '.join(q[2] for q in g).upper(),540,1215,118*pop,((1,.86,.15),(1,1,1),(.25,.95,1))[i%3]); return
keys='midnight everyone except minute frozen cookie drums magic footprints bench thirty twice still floorboards clock brother mom four'
run('003_extra_minute_v2',LINES,make(),keys,cap=captions)

# quiet music bed, a tick under the frozen parts and a swish on each picture change, mixed under the verified narration
import json,subprocess,numpy as np,soundfile as sf
_,tm,D=json.load(open(f'{kit.ROOT}/003_extra_minute_v2.wav.json'))
if 'stills' not in sys.argv:
    mix,put=stick.soundtrack(D)
    for i,at in enumerate(np.arange(0,D-1,.33)):
        n=(196,233,294,233,175,220,262,220)[i%8]; put(at,stick.tone(n,n,.34,7)+.3*stick.tone(2*n,2*n,.34,12),.5)
        if i%3==0: put(at,stick.tone(2400,2400,.04,60),.25)
    S=[next(q[0] for q in tm if q[3]==i) for i in range(len(LINES))]
    for at in S[1:]: put(max(0,at-.15),stick.whoosh(),.8)
    out=f'{kit.ROOT}/videos/003_extra_minute_v2.mp4'; bed=f'{kit.ROOT}/003_bed_v2.wav'
    for n in (6,7):  # no music under these two lines: it blurred "bench" and "thirty" last time
        w=[q for q in tm if q[3]==n]; mix[int((w[0][0]-.2)*stick.SR):int((w[-1][1]+.25)*stick.SR)]=0
    peak=np.abs(mix).max(); sf.write(bed,mix/peak*.035,stick.SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-i',bed,'-filter_complex','[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]',
        '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart',out+'.tmp.mp4'],check=True)
    os.replace(out+'.tmp.mp4',out)
    bad=kit.said(out,tm,LINES,keys.split())
    assert not bad, f'Music hides words, do not publish: {bad}'
    print('music mixed, words still clear')
