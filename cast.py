"""Recurring characters (see CAST.md) and the drawing helpers they need."""
import math,random
import cairocffi as c
from kit import W,H,on,mix
INK=(.16,.08,.07)
def grad(x,x0,y0,x1,y1,*cols):
    g=c.LinearGradient(x0,y0,x1,y1)
    for i,col in enumerate(cols): g.add_color_stop_rgb(i/(len(cols)-1),*col)
    x.set_source(g)
def ell(x,cx,cy,rx,ry,rot=0):
    x.save(); x.translate(cx,cy); x.rotate(rot); x.scale(rx,ry); x.new_sub_path(); x.arc(0,0,1,0,6.2832); x.restore()
def shade(x,col,cx,cy,r,line=7):
    """fill the current path as a soft 3D ball lit from the upper left, with an outline"""
    g=c.RadialGradient(cx-r*.4,cy-r*.45,r*.05,cx,cy,r*1.25)
    g.add_color_stop_rgb(0,*mix(col,(1,1,1),.42)); g.add_color_stop_rgb(.55,*col); g.add_color_stop_rgb(1,*mix(col,(.08,0,.1),.38))
    x.set_source(g)
    if line: x.fill_preserve(); x.set_source_rgb(*INK); x.set_line_width(line); x.stroke()
    else: x.fill()
def ball(x,col,cx,cy,rx,ry,rot=0,line=7): ell(x,cx,cy,rx,ry,rot); shade(x,col,cx,cy,max(rx,ry),line)
def eye(x,cx,cy,r,iris,t,look=(0,0),lash=False,wide=1):
    blink=.08 if (t+.4)%3.3<.12 else 1
    x.save(); x.translate(cx,cy); x.scale(1,blink*wide)
    ell(x,0,0,r,r*1.12); x.set_source_rgb(1,1,1); x.fill_preserve(); x.set_source_rgb(*INK); x.set_line_width(6); x.stroke()
    ix,iy=look[0]*r*.3,look[1]*r*.3
    ball(x,iris,ix,iy,r*.66,r*.72,line=0); ell(x,ix,iy,r*.34,r*.4); x.set_source_rgb(.05,.02,.04); x.fill()
    for dx,dy,q in((-.22,-.3,.2),(.2,.22,.1)): ell(x,ix+dx*r,iy+dy*r,r*q,r*q); x.set_source_rgb(1,1,1); x.fill()
    if lash:
        x.set_source_rgb(*INK); x.set_line_width(9); x.set_line_cap(c.LINE_CAP_ROUND)
        x.arc(0,0,r*1.08,math.pi*1.12,math.pi*1.88); x.stroke()
        s=-1 if look[0]>=0 else 1
        for a in(1.18,1.3,1.82):
            x.move_to(math.cos(math.pi*a)*r,math.sin(math.pi*a)*r*1.1); x.line_to(math.cos(math.pi*a)*r*1.42,math.sin(math.pi*a)*r*1.45); x.stroke()
    x.restore()
def mouth(x,cx,cy,w,open_,smile=1):
    x.set_line_cap(c.LINE_CAP_ROUND)
    if open_<.08:
        x.move_to(cx-w,cy); x.curve_to(cx-w*.4,cy+w*.55*smile,cx+w*.4,cy+w*.55*smile,cx+w,cy); x.set_source_rgb(*INK); x.set_line_width(9); x.stroke(); return
    h=w*1.2*open_
    x.move_to(cx-w,cy); x.curve_to(cx-w*.4,cy-w*.25*smile,cx+w*.4,cy-w*.25*smile,cx+w,cy); x.curve_to(cx+w*.6,cy+h,cx-w*.6,cy+h,cx-w,cy); x.close_path()
    x.set_source_rgb(.35,.04,.08); x.fill_preserve(); x.save(); x.clip_preserve(); p=x.copy_path(); x.new_path(); ell(x,cx,cy+h*.75,w*.55,h*.3); x.set_source_rgb(.95,.4,.45); x.fill(); x.restore(); x.new_path(); x.append_path(p)
    x.set_source_rgb(*INK); x.set_line_width(8); x.stroke()
def talk(t,words):
    """mouth opening while the narrator is on these words"""
    return .25+.6*abs(math.sin(t*13)) if any(a<=t<b for a,b,*_ in words) else 0
def steam(x,cx,cy,t,n=4):
    x.set_line_cap(c.LINE_CAP_ROUND)
    for i in range(n):
        u=(t*.45+i/n)%1; px=cx+(i-n/2+.5)*60; py=cy-u*230
        x.move_to(px,py); x.curve_to(px-35,py-45,px+35,py-80,px+math.sin(t*2+i)*15,py-130)
        x.set_source_rgba(1,1,1,.5*math.sin(math.pi*u)); x.set_line_width(20); x.stroke()
def glow(x,cx,cy,r,col,a):
    g=c.RadialGradient(cx,cy,0,cx,cy,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); x.set_source(g); x.arc(cx,cy,r,0,6.3); x.fill()
def rrect(x,a,b,w,h,r):
    x.new_sub_path()
    for cx,cy,s in((a+w-r,b+r,-.5),(a+w-r,b+h-r,0),(a+r,b+h-r,.5),(a+r,b+r,1)): x.arc(cx,cy,r,s*math.pi,(s+.5)*math.pi)
    x.close_path()
def hat(x,cy):
    for dx,dy,r in((-120,0,105),(120,0,105),(0,-55,135)): ball(x,(.97,.96,.94),540+dx,cy+dy,r,r)
    rrect(x,540-150,cy+20,300,105,30); shade(x,(.97,.96,.94),540,cy+60,190)
def body(x,fur,coat):
    ball(x,coat,540,1180,330,300)
    for s in(-1,1): ball(x,coat,540+s*290,1090,95,170,s*.5); ball(x,fur,540+s*330,1215,82,72)
    x.move_to(440,920); x.line_to(540,1060); x.line_to(640,920); x.set_source_rgb(.8,.2,.18); x.set_line_width(34); x.stroke()
    for y in(1070,1125): ball(x,(.3,.3,.35),600,y,15,15,line=4)
def bear(x,t,m,happy=True):
    fur=(.62,.38,.20); body(x,fur,(.95,.95,.97))
    for s in(-1,1): ball(x,fur,540+s*225,520,100,100); ball(x,(.9,.65,.5),540+s*225,525,52,52,line=0)
    ball(x,fur,540,710,290,260); ball(x,(.93,.76,.55),540,800,160,125)
    ball(x,(.18,.08,.07),540,742,62,42,line=0); ell(x,518,728,18,9); x.set_source_rgba(1,1,1,.6); x.fill()
    for s in(-1,1): eye(x,540+s*115,645,52,(.45,.25,.1),t); ball(x,(.95,.45,.4),540+s*215,775,45,27,line=0)
    mouth(x,540,815,68,m); hat(x,400)
def fox(x,t,m):
    fur=(.95,.48,.14); body(x,fur,(.45,.75,.72))
    for s in(-1,1):
        x.move_to(540+s*90,540); x.curve_to(540+s*190,360,540+s*300,290,540+s*330,300); x.curve_to(540+s*345,420,540+s*320,580,540+s*260,660); x.close_path(); shade(x,fur,540+s*220,440,180)
        x.move_to(540+s*180,530); x.line_to(540+s*300,360); x.line_to(540+s*270,570); x.close_path(); x.set_source_rgb(1,.8,.7); x.fill()
    x.move_to(540,480); x.curve_to(800,480,850,640,920,770); x.curve_to(760,820,680,950,540,950); x.curve_to(400,950,320,820,160,770); x.curve_to(230,640,280,480,540,480); shade(x,fur,540,700,360)
    x.move_to(540,720); x.curve_to(620,790,760,730,880,775); x.curve_to(740,820,660,935,540,935); x.curve_to(420,935,340,820,200,775); x.curve_to(320,730,460,790,540,720); x.set_source_rgb(1,.97,.92); x.fill()
    ball(x,(.18,.08,.07),540,768,45,32,line=0)
    for s in(-1,1): eye(x,540+s*125,660,56,(.2,.55,.3),t,lash=True); ball(x,(.95,.4,.4),540+s*230,745,40,23,line=0)
    mouth(x,540,825,62,m); hat(x,400)
def panda(x,t,m):
    dark=(.16,.14,.17); body(x,dark,(.93,.76,.35))
    for q in(-1,1): ball(x,dark,540+q*225,520,105,105)
    ball(x,(.97,.96,.93),540,710,290,260)
    for q in(-1,1):
        ball(x,dark,540+q*125,655,88,108,q*.5,0); eye(x,540+q*118,650,48,(.35,.2,.1),t); ball(x,(.95,.5,.5),540+q*220,780,42,25,line=0)
    ball(x,dark,540,750,48,32,line=0); mouth(x,540,815,62,m); hat(x,400)
def person(x,col,shirt,t,kind,mood,m,look,tear=0):
    """fruit head on a slim body; origin is the centre of the head"""
    skin=mix(col,(1,.9,.8),.3)
    x.set_line_cap(c.LINE_CAP_ROUND)
    for s in(-1,1):
        x.move_to(s*70,610); x.line_to(s*80,830); x.set_source_rgb(.18,.2,.36); x.set_line_width(80); x.stroke(); ball(x,(.95,.95,.95),s*95,850,65,32)
    x.move_to(-95,250); x.curve_to(-160,420,-130,560,-140,630); x.line_to(140,630); x.curve_to(130,560,160,420,95,250); x.close_path(); shade(x,shirt,0,420,260)
    for s in(-1,1):
        hy=300 if (mood=='proud' and s==look[0]) else 570
        x.move_to(s*100,310); x.curve_to(s*190,380,s*200,430,s*185,hy); x.set_source_rgb(*INK); x.set_line_width(58); x.stroke_preserve(); x.set_source_rgb(*shirt); x.set_line_width(46); x.stroke(); ball(x,skin,s*185,hy,36,36,line=5)
    if kind=='berry':
        x.move_to(0,-220); x.curve_to(330,-290,300,110,0,270); x.curve_to(-300,110,-330,-290,0,-220); shade(x,col,0,-30,300)
        for i in range(30):
            a=i*2.4; r=60+(i*37)%190; px,py=math.cos(a)*r,-30+math.sin(a)*r*.85
            if abs(px)<190 and -80<py<130: continue
            ell(x,px,py,7,11); x.set_source_rgb(1,.85,.4); x.fill()
    else: ball(x,col,0,-10,245,262)
    for a in(-1.1,-.45,.2,.85,1.45) if kind=='berry' else (.5,1.2): ball(x,(.25,.62,.2),math.sin(a)*90,-222-math.cos(a)*25,32,95,a,5)
    for s in(-1,1):
        eye(x,s*88,-30,58,(.25,.5,.75) if kind=='berry' else (.45,.3,.1),t,look,True,1.12 if mood=='sad' else 1)
        lift={'sad':(-30,20),'proud':(5,-10),'happy':(0,0)}[mood]
        x.move_to(s*45,-112+lift[0]); x.line_to(s*140,-112+lift[1]); x.set_source_rgb(*INK); x.set_line_width(14); x.stroke()
        ball(x,(.98,.45,.55),s*160,55,42,24,line=0)
    mouth(x,0,95,52,m,-1 if mood=='sad' else 1)
    if tear:
        for s in(-1,1):
            u=(t*.7+(s>0)*.5)%1; ball(x,(.55,.82,1),s*105,45+u*150,17,27,line=3)
