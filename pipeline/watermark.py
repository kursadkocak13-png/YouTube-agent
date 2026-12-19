# watermark.py <out.png>  -> 1080x1920 transparent watermark (top-left, outside Shorts UI zones)
import cairo, math, sys, os
W,H=(1920,1080) if os.environ.get('ORIENT')=='land' else (1080,1920); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
x,y=(60,80) if W>H else (62,150); gold=(0.93,0.78,0.42); A=0.38
def draw(dx,dy,col,a):
    c.new_path(); c.set_source_rgba(*col,a); c.set_line_width(3); c.arc(x+dx+18,y+dy-14,17,0,2*math.pi); c.stroke()   # clock
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(3)
    c.move_to(x+dx+18,y+dy-14); c.line_to(x+dx+18,y+dy-25); c.stroke(); c.move_to(x+dx+18,y+dy-14); c.line_to(x+dx+26,y+dy-10); c.stroke()
    c.select_font_face("DejaVu Serif",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(30)
    px=x+dx+48
    for ch in "DİVAN DEFTERİ": c.move_to(px,y+dy-3); c.show_text(ch); px+=c.text_extents(ch).x_advance+4
draw(2,2,(0,0,0),A*0.6); draw(0,0,gold,A)
s.write_to_png(sys.argv[1])
