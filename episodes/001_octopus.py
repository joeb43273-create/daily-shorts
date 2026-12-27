import os,sys,random,math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as c
from kit import W,H,on,mix,run
LINES=["So here's something weird. An octopus has three hearts.",
"Two of them just push blood through the gills.",
"The third one pumps it around the rest of the body.",
"But the moment an octopus starts swimming, that third heart just stops!",
"So swimming wears it out, fast. Most of the time, they would rather crawl.",
"And here's the best part. Octopus blood is blue! It carries oxygen with copper, instead of iron."]
random.seed(4); BUB=[(random.random()*W,random.random()*H,random.uniform(4,15),random.uniform(50,130)) for _ in range(34)]
bg=c.ImageSurface(c.FORMAT_RGB24,W,H); x=c.Context(bg)
g=c.LinearGradient(0,0,0,H)
for p,r in((0,(.10,.45,.55)),(.45,(.04,.24,.36)),(1,(.02,.09,.18))): g.add_color_stop_rgb(p,*r)
x.set_source(g); x.paint()
CORAL=(.95,.42,.33); DARK=(.72,.24,.24); RED=(.86,.10,.20); BLUE=(.16,.50,.98); GREY=(.50,.50,.56)
def heart(x,cx,cy,s,col,a=1):
    x.save(); x.translate(cx,cy); x.scale(s,s); x.move_to(0,.9)
    x.curve_to(-1.5,-.1,-.9,-1.1,0,-.45); x.curve_to(.9,-1.1,1.5,-.1,0,.9); x.close_path()
    x.set_source_rgba(*col,a); x.fill_preserve(); x.set_source_rgba(1,1,1,a); x.set_line_width(.1); x.stroke(); x.restore()
def arm(i,t,sw,cr):
    f=(i-3.5)/3.5; pts=[]
    for j in range(31):
        u=j/30; wv=math.sin(t*2.6+i*1.3-u*5)
        ax=f*150+f*285*u**.8+wv*48*u; ay=150+330*u-140*abs(f)*u*u+math.cos(t*2+i)*18*u
        bx=f*120+f*20*u+math.sin(t*7-u*4)*30*u; by=150+530*u
        gx=f*150+f*290*u+math.sin(t*4+i*2)*40*u; gy=150+230*min(1,u*1.5)-55*max(0,math.sin(t*4+i*2))*u
        px,py=ax+(bx-ax)*sw,ay+(by-ay)*sw; pts.append((px+(gx-px)*cr,py+(gy-py)*cr))
    return pts
def layout(t,S):
    sw=on(t,S[3],.8)*(1-on(t,S[4],.8)); cr=on(t,S[4],.8)*(1-on(t,S[5],.8)); return sw,cr
def draw(x,t,S,say):
    x.set_source_surface(bg); x.paint()
    sw,cr=layout(t,S)
    for bx,by,r,v in BUB:
        y=(by-v*t+ (sw*0))%(H+40)-20; x.arc(bx+math.sin(t+by)*12,y,r,0,7); x.set_source_rgba(1,1,1,.13); x.fill()
    sy=H-(H-1230)*cr
    if cr>0:
        x.move_to(0,sy+30)
        for q in range(0,W+1,40): x.line_to(q,sy+30+math.sin(q/130+t*1.2)*14)
        x.line_to(W,H); x.line_to(0,H); x.close_path(); x.set_source_rgb(.62,.50,.36); x.fill()
    bl=on(t,say('blue')-.1,.5); body=mix(CORAL,(.80,.62,.70),bl); dk=mix(DARK,(.62,.45,.58),bl)
    x.save(); x.translate(540+math.sin(t*1.1)*18+cr*math.sin((t-S[4])*1.1)*50, 800+math.sin(t*1.7)*16-sw*(110+45*math.sin(t*7))+cr*70); x.rotate(sw*.16)
    cover=1-on(t,1.4,.4); z0=1+.3*cover; x.translate(0,140*cover); x.scale(z0,z0)  # big subject in the opening frame
    x.set_line_cap(c.LINE_CAP_ROUND)
    arms=[arm(i,t,sw,cr) for i in range(8)]
    for i in (0,7,2,5,1,6,3,4):
        p=arms[i]
        for j in range(30):
            x.set_line_width(74*(1-j/30)+14); x.set_source_rgb(*(dk if i in(0,7,2,5) else body)); x.move_to(*p[j]); x.line_to(*p[j+1]); x.stroke()
        flow=max(on(t,S[2]+.8)*(1-on(t,S[3],.4)),bl)
        if flow:
            for k in range(5):
                q=p[int(((t*.55+k/5)%1)*30)]; x.arc(*q,9,0,7); x.set_source_rgba(*mix((1,.85,.8),BLUE,bl),flow); x.fill()
    # mantle, narrower and taller when swimming
    x.save(); x.scale(1-.12*sw,1+.1*sw); x.move_to(-215,120)
    x.curve_to(-250,0,-300,-90,-290,-230); x.curve_to(-280,-520,280,-520,290,-230); x.curve_to(300,-90,250,0,215,120); x.curve_to(120,230,-120,230,-215,120)
    x.set_source_rgb(*body); x.fill(); x.restore()
    for sx in(-1,1):
        x.save(); x.translate(sx*120,60); bk=.1 if ((t+2)%3.7)<.13 else 1; x.scale(1,bk); x.arc(0,0,56,0,7); x.set_source_rgb(1,.98,.92); x.fill()
        x.rectangle(-32,-13+0,64,26); x.set_source_rgb(.08,.08,.14); x.fill(); x.restore()
    beat=lambda ph: 1+.16*max(0,math.sin((t+ph)*2*math.pi*1.1))**3
    stop=on(t,say('stops'),.3)*(1-on(t,S[4]+.6,.6))
    two=on(t,S[1],.3)*(1-on(t,S[2],.3)); one=on(t,S[2],.3)*(1-on(t,S[3],.3))
    for k,(hx,hy) in enumerate(((-165,-200),(165,-200),(0,-270))):
        pop=max(cover,on(t,say('three')+k*.2,.3))
        if not pop: continue
        col=mix(RED,BLUE,bl); b=beat(k*.12)
        if k==2: col=mix(col,GREY,stop); b=1+(b-1)*(1-stop)
        z=62*pop*b*(1+.28*(two if k<2 else one)); al=1-.6*(one if k<2 else two)
        heart(x,hx,hy,z*(1+.3*cover),col,al)
    x.restore()
    if cover>0:  # cover text matches the title
        x.select_font_face('Inter Display',c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(170); w=x.text_extents('3 HEARTS?!')[4]
        x.move_to(540-w/2,300); x.text_path('3 HEARTS?!'); x.set_line_join(c.LINE_JOIN_ROUND); x.set_source_rgba(.02,.05,.12,cover); x.set_line_width(30); x.stroke_preserve(); x.set_source_rgba(1,.84,.2,cover); x.fill()
run('001_octopus',LINES,draw,'octopus three hearts blood gills pumps swimming copper oxygen')
