# sh.py <cikti.png> s0 s1 ... : önizleme karelerini tek tabloda toplar
import sys,glob
from PIL import Image
L=[f for s in sys.argv[2:] for f in sorted(glob.glob(f'pv/{s}_????.png'))]; o=Image.new('RGB',(270*6,480*((len(L)+5)//6)))
for i,f in enumerate(L): o.paste(Image.open(f).convert('RGB').resize((270,480)),(270*(i%6),480*(i//6)))
o.save(sys.argv[1]); print(o.size,L)
