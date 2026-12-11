# T3D_selimiye - 3D (Blender) test: timeline plan + overlays for compose3d.py
import json, os, math
from anim_lib import *
NO_CAPTION = set()
CG = os.environ.get('CG_DIR', '')
SHOTS = ['A', 'E', 'D', 'C', 'B', 'G', 'G', 'R']        # R = drone shot A reversed: ends on the opening frame (loop)
CG_FPS = 12; HOOK = 2.0
def plan(SEG, TOTAL):
    P = []; n = len(SEG)
    cuts = [0.0] + [(SEG[i]['end'] + SEG[i + 1]['start']) / 2 for i in range(n - 1)] + [TOTAL]
    for i in range(n):
        s = SHOTS[i]
        if P and P[-1]['set'] == s: P[-1]['end'] = cuts[i + 1]; continue
        P.append(dict(set=s, start=cuts[i], end=cuts[i + 1], clip_off=HOOK if s == 'A' else 0.0, align_end=(s == 'R')))
    return P
_PROJ = None
def _proj():
    global _PROJ
    if _PROJ is None:
        f = os.path.join(CG, 'D', 'D_proj.json'); _PROJ = json.load(open(f)) if os.path.exists(f) else {}
    return _PROJ
def dim(ctx, a, b, y, lab, name, al):
    rgb(ctx, PAL['gold'], al); ctx.set_line_width(3)
    w = (b - a) * ease(al)
    ctx.move_to((a + b) / 2 - w / 2, y); ctx.line_to((a + b) / 2 + w / 2, y); ctx.stroke()
    for x in ((a + b) / 2 - w / 2, (a + b) / 2 + w / 2): ctx.move_to(x, y - 12); ctx.line_to(x, y + 12); ctx.stroke()
    text(ctx, lab, (a + b) / 2, y - 22, 34, PAL['gold'], alpha=al, stroke=5)
    text(ctx, name, (a + b) / 2, y - 66, 26, PAL['cream'], alpha=al, stroke=4, track=3)
def overlay(ctx, p, t, dur):
    if p['set'] != 'D': return
    pr = _proj();
    if not pr: return
    f = str(min(len(pr), max(1, int((t + p.get('clip_off', 0)) * CG_FPS) + 1))); d = pr[f]
    X = lambda u: u * W; Y = lambda v: (1 - v) * H
    al1 = ease((t - 0.3) / 0.6); al2 = ease((t - 1.2) / 0.6)
    a, s = d['a'], d['s']
    dim(ctx, X(a[0][0]), X(a[1][0]), min(Y(a[2][1]), Y(s[2][1])) - 30, '≈31 m', 'AYASOFYA', al1)
    dim(ctx, X(s[0][0]), X(s[1][0]), min(Y(a[2][1]), Y(s[2][1])) - 30, '≈31 m', 'SELİMİYE', al2)
