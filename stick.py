"""Stick figure format: rig, poses, drawing, synthesized sound and rendering. No narrator.
See episodes/stick_example.py for how an episode uses it, and the PLAYBOOK for the style."""
import math,os,subprocess,sys,numpy as np,soundfile as sf
import cairocffi as c
ROOT=os.path.dirname(os.path.abspath(__file__))
W,H,FPS,GY=1080,1920,30,1360  # GY = ground line
SR=44100; rng=np.random.default_rng(1)
TEAL=(.05,.78,.70); PINK=(.98,.33,.62)
def R(a): return math.radians(a)
P=dict(
 stand=(4,0, 18,22,-18,22, 14,6,-14,4,196),
 runA=(30,-8, 75,85,-60,80, 62,35,-38,75,188),
 runB=(30,-8, -60,80,75,85, -38,75,62,35,188),
 skid=(-28,12, 80,20,-75,15, 55,5,5,55,165),
 look=(16,14, 10,30,-12,30, 14,8,-14,6,192),
 stiff=(-12,-6, -38,10,-52,10, 22,0,-22,0,200),
 windup=(-18,8, -70,60,-90,50, 45,95,-20,75,140),
 grab=(42,-12, 88,5,75,10, 60,30,-45,15,162),
 tug=(-38,10, 92,4,84,4, 52,4,20,45,152),
 yank=(-55,-10, 150,30,135,30, 30,20,-30,40,170),
 flat=(92,20, 120,30,95,40, -80,15,-100,25,34),
 sit=(-8,10, -30,40,45,30, 88,20,75,35,46),
 crouch=(30,-10, -55,70,-70,60, 80,130,55,125,112),
 jump=(6,-6, 150,30,130,30, 40,90,-10,100,190),
 stomp=(10,10, -20,40,-40,40, 12,4,-18,30,196),
 ball=(70,35, 70,110,55,115, 110,135,95,135,100),
 fly=(85,-30, 170,10,155,15, -70,10,-95,25,110),
 reach=(55,-20, 120,5,-40,30, -30,70,-80,40,150),
 cheer=(-10,-14, 168,8,35,60, 24,0,-24,0,200),
 slump=(30,34, 8,4,-4,4, 10,14,-10,12,186),
 shrug=(2,-16, 50,95,-50,-95, 14,4,-14,4,196),
 up=(-18,-38, 20,20,-20,20, 16,6,-16,4,194),
)
def clamp(v,a=0,b=1): return max(a,min(b,v))
def sm(u): u=clamp(u); return u*u*(3-2*u)
def track(keys,t):
    """keys: (time,x,y,pose,face,spin). ease between neighbours"""
    if t<=keys[0][0]: a=b=keys[0]; u=0
    else:
        a=b=keys[-1]; u=0
        for p,q in zip(keys,keys[1:]):
            if p[0]<=t<q[0]: a,b=p,q; u=(t-p[0])/(q[0]-p[0]); break
    e=sm(u)
    pose=[m+(n-m)*e for m,n in zip(P[a[3]],P[b[3]])]
    arc=(b[6] if len(b)>6 else 0)*4*u*(1-u)
    return a[1]+(b[1]-a[1])*(u if arc else e), a[2]+(b[2]-a[2])*(u if arc else e)-arc, pose, a[4], a[5]+(b[5]-a[5])*u
def K(t,x,pose,face=1,y=GY,spin=0,arc=0): return (t,x,y,pose,face,spin,arc)
def run(t0,t1,x0,x1,face,end):
    n=max(2,int((t1-t0)/.14)); ks=[K(t0+(t1-t0)*i/n,x0+(x1-x0)*i/n,'runA' if i%2 else 'runB',face,GY-(14 if i%2 else 0)) for i in range(n)]
    return ks+[K(t1,x1,end,face)]
def limb(x,a,m,b):
    x.move_to(*a); x.curve_to(a[0]+(m[0]-a[0])*.95,a[1]+(m[1]-a[1])*.95,b[0]+(m[0]-b[0])*.95,b[1]+(m[1]-b[1])*.95,*b); x.stroke()
def step(p,ang,l): return (p[0]+math.sin(R(ang))*l,p[1]+math.cos(R(ang))*l)
def joints(k):
    px,py,q,face,spin=k
    lean,head,a1,b1,a2,b2,t1,k1,t2,k2,hip=q
    hp=(0,-hip); nk=step(hp,180-lean,125); hd=step(nk,180-lean-head,50)
    sh=(nk[0]*.9+hp[0]*.1,nk[1]*.9+hp[1]*.1)
    out=dict(hip=hp,neck=nk,head=hd,sh=sh)
    for n,a,b in((1,a1,b1),(2,a2,b2)):
        e=step(sh,a,82); out['e%d'%n]=e; out['h%d'%n]=step(e,a+b,82)
    for n,a,b in((1,t1,k1),(2,t2,k2)):
        kn=step(hp,a,102); out['k%d'%n]=kn; out['f%d'%n]=step(kn,a-b,102)
    cy=-hip-50; s=R(spin)
    def tr(p):
        x0,y0=p[0]*face,p[1]-cy; s2=s*face
        return (px+x0*math.cos(s2)-y0*math.sin(s2), py+cy+x0*math.sin(s2)+y0*math.cos(s2))
    return {n:tr(p) for n,p in out.items()}
def figure(x,j,col,who,alpha=1,face=1):
    x.set_line_cap(c.LINE_CAP_ROUND); x.set_line_join(c.LINE_JOIN_ROUND); x.set_line_width(29)
    far=tuple(v*.78 for v in col)
    for n,cl in((2,far),(1,None)):
        cl=cl or col; x.set_source_rgba(*cl,alpha); limb(x,j['hip'],j['k%d'%n],j['f%d'%n])
        if n==1: x.set_source_rgba(*col,alpha); x.move_to(*j['hip']); x.line_to(*j['neck']); x.stroke(); x.set_source_rgba(*col,alpha)
        x.set_source_rgba(*cl,alpha); limb(x,j['sh'],j['e%d'%n],j['h%d'%n])
    hx,hy=j['head']; nx,ny=j['neck']; ux,uy=hx-nx,hy-ny; l=math.hypot(ux,uy) or 1; ux/=l; uy/=l; sx,sy=-uy*face,ux*face
    x.set_source_rgba(*col,alpha)
    if who=='teal':
        tip=(hx+ux*92-sx*10,hy+uy*92-sy*10); x.set_line_width(12); x.move_to(hx,hy); x.curve_to(hx+ux*60,hy+uy*60,tip[0]+sx*18,tip[1]+sy*18,*tip); x.stroke(); x.arc(*tip,15,0,7); x.fill()
    else:
        x.set_line_width(26); x.move_to(hx-sx*30,hy-sy*30); x.curve_to(hx-sx*90+ux*30,hy-sy*90+uy*30,hx-sx*105,hy-sy*105,hx-sx*85-ux*65,hy-sy*85-uy*65); x.stroke()
    x.arc(hx,hy,47,0,7); x.fill()
def rr(x,a,b,w,h,r):
    x.new_sub_path()
    for cx,cy,s in((a+w-r,b+r,-.5),(a+w-r,b+h-r,0),(a+r,b+h-r,.5),(a+r,b+r,1)): x.arc(cx,cy,r,s*math.pi,(s+.5)*math.pi)
    x.close_path()
def fill(x,col,line=0):
    x.set_source_rgb(*col)
    if line: x.fill_preserve(); x.set_source_rgb(.14,.09,.09); x.set_line_width(line); x.stroke()
    else: x.fill()
def mid(a,b): return ((a[0]+b[0])/2,(a[1]+b[1])/2)
def tt(d): return np.arange(int(d*SR))/SR
def tone(f0,f1,d,decay=8):
    t=tt(d); f=f0+(f1-f0)*t/d; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-decay*t)*np.minimum(1,t*300)
def noise(d,lo,hi):
    a=rng.standard_normal(int(d*SR)); F=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/SR); F[(f<lo)|(f>hi)]=0; a=np.fft.irfft(F,len(a)); return a/np.abs(a).max()
def whoosh(d=.3): t=tt(d); return noise(d,300,3500)[:len(t)]*np.sin(np.pi*t/d)**2
def thud(): return tone(160,45,.3,12)+noise(.3,40,900)*np.exp(-30*tt(.3))*.6
def soundtrack(D):
    """put(second, samples, volume) adds a sound; pass mix to render()."""
    mix=np.zeros(int(D*SR))
    def put(at,a,g=1):
        i=int(at*SR); a=a[:len(mix)-i]; mix[i:i+len(a)]+=a*g
    return mix,put
def render(name,frame,mix,D):
    """python episodes/X.py -> videos/NAME.mp4
    python episodes/X.py sheet 0.5 2 4 -> NAME-sheet.png with a still at each time, to look at first"""
    assert D<60 and np.abs(mix).max()>0
    if 'sheet' in sys.argv:
        ts=[float(a) for a in sys.argv[sys.argv.index('sheet')+1:]]
        sh=c.ImageSurface(c.FORMAT_RGB24,1800,533*((len(ts)+5)//6)); x=c.Context(sh); x.scale(300/W,300/W)
        for i,t in enumerate(ts): x.set_source_surface(frame(t),(i%6)*W,(i//6)*1919); x.paint()
        return sh.write_to_png(f'{ROOT}/{name}-sheet.png')
    wav,out=f'{ROOT}/{name}.wav',f'{ROOT}/videos/{name}.mp4'
    sf.write(wav,mix*.9/np.abs(mix).max(),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-af','loudnorm=I=-15:TP=-1.5',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    for i in range(int(D*FPS)): p.stdin.write(bytes(frame(i/FPS).get_data()))
    p.stdin.close(); assert p.wait()==0
    got=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]))
    assert abs(got-D)<.3, got
    print(out,round(got,1),'s')
