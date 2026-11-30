import sys, math, random, bpy
sys.path.insert(0,'.'); from bl_lib import *; from props_1960s import f100, hgu2p
shot,out=sys.argv[1:3]; R=(768,1344)
if shot=='jet_cutout': pass
if shot=='parked':
    sc=reset(R,64); sky(4,70,0.35,dust=2.5); sun(4,70,4.5,(1,0.62,0.38))
    box((0,0,-0.05),(600,600,0.1),mat("tarmac",(0.32,0.31,0.3),0.8,noise=0.4,noise_scale=6,bump=0.3))
    f100((18,0,0),(0,0,math.radians(200)))
    fog(0.0003,(1,0.8,0.62),800); camera((2,-15,1.8),(14.5,-1.5,2.2),lens=32,dof=16,fstop=8)
elif shot=='flight':
    sc=reset(R,64); sky(12,250,0.5,dust=1.5); sun(12,250,4.0,(1,0.85,0.7))
    terrain(3000,160,120,0.002,4,(0,0,-600),mat("land",(0.16,0.22,0.1),0.95,noise=0.4,noise_scale=0.01))
    water(-560,6000)
    f100((0,0,0),(math.radians(25),math.radians(-8),math.radians(20)),gear=False)
    camera((-9,24,5),(0,0,0),lens=45)
elif shot=='formation':
    sc=reset(R,64); sky(5,95,0.4,dust=2.0); sun(5,95,4.5,(1,0.66,0.42)); water(-300,8000)
    terrain(4000,140,180,0.0015,8,(0,2600,-320),mat("isl",(0.3,0.27,0.2),0.95))
    for k,(x,y,z) in enumerate(((0,0,0),(-12,9,-1.5),(-12,-9,-1.5),(-24,0,-3))): f100((x,y,z),(0,math.radians(-3),math.radians(90)),gear=False)
    fog(0.0004,(1,0.82,0.65),6000); camera((-60,-28,6),(-8,40,-6),lens=40)
elif shot=='helmet':
    sc=reset(R,96); sky(3,260,0.35,dust=2.5); sun(3,260,4.0,(1,0.6,0.35)); water(-40,4000)
    terrain(60,80,1.2,0.25,3,(0,0,-0.6),mat("rock",(0.35,0.3,0.25),0.9,noise=0.5,noise_scale=2,bump=0.6))
    hgu2p((0,0,0.12),(0,math.radians(8),math.radians(200)),1.0)
    camera((-1.25,-0.55,0.42),(0,0,0.1),lens=60,dof=1.38,fstop=4)
if shot=='jet_cutout':   # side view, transparent background, for 2D animation
    sc=reset((1400,700),48); sc.render.film_transparent=True; sky(25,160,0.6,dust=1.0); sun(35,150,4.5,(1,0.9,0.8))
    f100((0,0,0),(math.radians(-8),0,0),gear=False); camera((1.5,-26,1.2),(0.6,0,0),lens=50)
render(f"{out}/{shot}.png")
