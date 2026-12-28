# usage: st.sh EP t1 t2 ... -> sheet.jpg, six per row
ep=$1; shift; rm -f st*.jpg; node ../three001/shoot.js $ep.html x x "$@" 2>&1 | grep -a "ERR"
python3 - <<'P'
import glob
from PIL import Image
f=sorted(glob.glob('st[0-9]*.jpg')); im=Image.new('RGB',(6*360,((len(f)+5)//6)*640))
for i,n in enumerate(f): im.paste(Image.open(n).resize((360,640)),((i%6)*360,(i//6)*640))
im.save('sheet.jpg')
P
