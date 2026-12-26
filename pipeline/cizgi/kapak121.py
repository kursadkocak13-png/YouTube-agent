import sys; sys.argv=['x','.','yatay']; sys.path.insert(0,'/home/user/youtube-agent/pipeline/cizgi')
import film121 as f; from film121 import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); frame(1.0)
c.save(); c.translate(960,540); c.scale(1.18,1.18); c.translate(-560,-1090); gok(c,1); daglar(c,0,-60); tepe(c,0,960,46,.0042,'#a9c36a'); tepe(c,0,1090,30,.005,'#8bb257'); yol(c,1210)
fil(c,130,1470,1.12,dict(t=1,sapka=1,kulak=.15,look=(.7,.1),lid=.35,hortum=[(96,30),(180,60),(232,0),(214,-80)]))
c.save(); c.translate(1040,1470); fil(c,0,0,1.08,dict(t=1,kulak=.15,look=(.7,.1),lid=.35,hortum=[(96,30),(180,60),(232,0),(214,-80)]),-1,True); c.restore()
human(c,585,1690,1.18,KEL,dict(golge=0,t=1,wide=1.6,lid=0,brow=1,m=.95,mw=.3,smile=-1,look=(0,-.3),ter=.4,el=((-112,-640,'acik',.9),(112,-640,'acik',-.9)),elonde=1)); c.restore()
text(c,'BİR TANE DAHA MI?!',960,205,176,'#ffe08a',34)
s.write_to_png('qa/kapak.png')
