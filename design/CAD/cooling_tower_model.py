"""Parametric CAD model: cross-flow induced-draft cooling tower test rig (mm).
X = air flow direction, Y = width, Z = up."""
import math, cadquery as cq

# ---------------- design parameters ----------------
FD, FW, FH = 300, 400, 600          # fill depth (air), width, height
STICK_D, PITCH_H, PITCH_V = 10, 30, 30  # jute stick dia, horizontal / vertical pitch
FILL_X0, FILL_Z0 = 100, 620
L_TOTAL = 900                       # casing length
W = FW + 40                         # casing outer width (frame posts 20)
BASIN_Z0, BASIN_H = 420, 160
TOP_Z = 1340                        # casing top
FAN_D, STACK_H = 350, 220
FAN_X = 680
PIPE_D = 27                         # ~3/4 inch pipe

parts = []   # (name, shape, rgb, opacity, group)
def add(name, shp, rgb, op=1.0, group="casing"):
    parts.append((name, shp, rgb, op, group))

def box(x, y, z, dx, dy, dz):
    return cq.Solid.makeBox(dx, dy, dz, cq.Vector(x, y, z))
def cyl(p0, p1, d):
    v = cq.Vector(*p1) - cq.Vector(*p0)
    return cq.Solid.makeCylinder(d/2, v.Length, cq.Vector(*p0), v.normalized())
def comp(s): return cq.Compound.makeCompound(s)
def pipe(name, pts, d=PIPE_D, rgb=(0.8,0.2,0.15)):
    s = [cyl(a, b, d) for a, b in zip(pts, pts[1:])]
    s += [cq.Solid.makeSphere(d/2, cq.Vector(*p), angleDegrees1=-90, angleDegrees2=90, angleDegrees3=360) for p in pts[1:-1]]
    add(name, comp(s), rgb, group="piping")

y0, y1 = -W/2, W/2
steel=(0.30,0.34,0.40); acrylic=(0.62,0.80,0.92); gi=(0.68,0.71,0.74)
jute=(0.72,0.53,0.26); blue=(0.10,0.40,0.80); red=(0.80,0.22,0.15); dark=(0.15,0.15,0.17)

# ---- frame (30x30 mild-steel section) ----
t=30; fr=[]
for x in (0, FILL_X0+FD+100, L_TOTAL-t):
    for y in (y0-t, y1):
        fr.append(box(x, y, 0, t, t, TOP_Z))
for z in (BASIN_Z0-t, TOP_Z):
    for y in (y0-t, y1): fr.append(box(0, y, z, L_TOTAL, t, t))
    for x in (0, L_TOTAL-t): fr.append(box(x, y0, z, t, W, t))
add("Frame", comp(fr), steel, group="frame")

# ---- cold water basin ----
b = box(0, y0, BASIN_Z0, L_TOTAL, W, BASIN_H).cut(box(4, y0+4, BASIN_Z0+4, L_TOTAL-8, W-8, BASIN_H))
add("Cold water basin", b, gi, group="basin")
add("Basin water", box(4, y0+4, BASIN_Z0+4, L_TOTAL-8, W-8, 60), blue, 0.35, "basin")

# ---- inlet louvres ----
lv=[]
for i in range(9):
    z = FILL_Z0 + 8 + i*68
    s = box(0, -FW/2, z, 90, FW, 4)
    lv.append(s.rotate(cq.Vector(45,0,z+2), cq.Vector(45,1,z+2), -35))   # outer edge low
add("Inlet louvres", comp(lv), gi, group="louvres")

# ---- jute stick fill (crossed layers) ----
sticks=[]; length=0.0
nlay = int(FH//PITCH_V)
for k in range(nlay):
    z = FILL_Z0 + PITCH_V/2 + k*PITCH_V
    if k % 2 == 0:   # sticks across the width
        n = int(FD//PITCH_H)
        for i in range(n):
            x = FILL_X0 + PITCH_H/2 + i*PITCH_H
            sticks.append(cyl((x,-FW/2,z), (x,FW/2,z), STICK_D)); length += FW
    else:            # sticks along the air direction
        n = int(FW//PITCH_H); off=(FW-(n-1)*PITCH_H)/2
        for i in range(n):
            y = -FW/2 + off + i*PITCH_H
            sticks.append(cyl((FILL_X0,y,z), (FILL_X0+FD,y,z), STICK_D)); length += FD
add("Jute stick fill", comp(sticks), jute, group="fill")
vol = FD*FW*FH*1e-9
area = math.pi*STICK_D*length*1e-6
FILL = dict(sticks=len(sticks), length_m=length/1000, area_m2=area, a_v=area/vol,
            voidage=1-math.pi/4*STICK_D**2*length*1e-9/vol)

# removable cassette rails
cs=[]
for x in (FILL_X0-8, FILL_X0+FD):
    for y in (-FW/2-8, FW/2):
        cs.append(box(x,y,FILL_Z0-8,8,8,FH+16))
for z in (FILL_Z0-8, FILL_Z0+FH):
    for y in (-FW/2-8, FW/2): cs.append(box(FILL_X0,y,z,FD,8,8))
    for x in (FILL_X0-8, FILL_X0+FD): cs.append(box(x,-FW/2,z,8,FW,8))
add("Fill cassette", comp(cs), (0.55,0.57,0.60), group="cassette")

# ---- drift eliminator (chevron blades) ----
de=[]; dx0=FILL_X0+FD+20
for i in range(14):
    y=-FW/2+8+i*29
    prof=[(dx0,y),(dx0+40,y+20),(dx0+80,y),(dx0+80,y+3),(dx0+40,y+23),(dx0,y+3)]
    de.append(cq.Workplane("XY").workplane(offset=FILL_Z0).polyline(prof).close().extrude(FH).val())
add("Drift eliminator", comp(de), (0.25,0.62,0.55), group="drift")

# ---- hot water distribution basin (perforated floor) ----
hz=FILL_Z0+FH+20
hb = box(FILL_X0-10,-FW/2-10,hz,FD+20,FW+20,90).cut(box(FILL_X0-6,-FW/2-6,hz+4,FD+12,FW+12,90))
holes=[cyl((FILL_X0+25+i*50,-FW/2+30+j*48.5,hz-2),(FILL_X0+25+i*50,-FW/2+30+j*48.5,hz+6),6) for i in range(6) for j in range(8)]
hb = hb.cut(comp(holes))
add("Hot water distribution basin", hb, gi, group="hotbasin")

# ---- casing panels (acrylic) ----
pz=BASIN_Z0+BASIN_H
for nm,y in (("Side panel front",y0),("Side panel rear",y1-5)):
    add(nm, box(FILL_X0,y,pz,L_TOTAL-FILL_X0-5,5,TOP_Z-pz), acrylic, 0.18, "front" if y<0 else "rear")
add("End panel", box(L_TOTAL-5,y0,pz,5,W,TOP_Z-pz), acrylic, 0.18)
top = box(FILL_X0+FD+20,y0,TOP_Z,L_TOTAL-FILL_X0-FD-20,W,5).cut(cyl((FAN_X,0,TOP_Z-5),(FAN_X,0,TOP_Z+15),FAN_D))
top = top.cut(box(L_TOTAL-30,y0,TOP_Z,30,W,30))
add("Top deck", top, gi)

# ---- fan stack, fan, motor ----
sz=TOP_Z+5
stack = cyl((FAN_X,0,sz),(FAN_X,0,sz+STACK_H),FAN_D+8).cut(cyl((FAN_X,0,sz),(FAN_X,0,sz+STACK_H),FAN_D))
add("Fan stack", stack, gi, 0.35, "fan")
fz=sz+90
blades=[]
for i in range(6):
    bl = box(FAN_X+30,-35,fz,135,70,4).rotate(cq.Vector(FAN_X,0,fz+2),cq.Vector(FAN_X+1,0,fz+2),22)
    blades.append(bl.rotate(cq.Vector(FAN_X,0,0),cq.Vector(FAN_X,0,1),60*i))
blades.append(cyl((FAN_X,0,fz-20),(FAN_X,0,fz+25),80))
add("Axial fan", comp(blades), dark, group="fan")
mot=[cyl((FAN_X,0,fz+25),(FAN_X,0,fz+55),20), cyl((FAN_X,0,fz+55),(FAN_X,0,fz+175),120),
     box(FAN_X-190,-12,sz+STACK_H,380,24,10), box(FAN_X-12,-190,sz+STACK_H,24,380,10)]
add("Fan motor and mount", comp(mot), (0.12,0.30,0.55), group="fan")

# ---- heater tank, immersion heaters, pump ----
TX,TY,TZ = 1050,-200,40
tank = box(TX,TY,TZ,400,400,320).cut(box(TX+4,TY+4,TZ+4,392,392,320))
add("Hot water tank", tank, (0.72,0.74,0.77), 0.45, "tank")
add("Tank water", box(TX+4,TY+4,TZ+4,392,392,240), (0.95,0.45,0.2), 0.30, "tank")
add("Tank legs", comp([box(TX+i,TY+j,0,30,30,TZ) for i in (0,370) for j in (0,370)]), steel, group="tank")
ht=[]
for y in (-80,80):
    ht += [cyl((TX+395,y,100),(TX+80,y,100),16), cyl((TX+396,y,100),(TX+440,y,100),50)]
add("Immersion heaters (2 x 4.5 kW)", comp(ht), (0.9,0.55,0.1), group="heater")

PX,PY = 960,-330
pump=[cyl((PX,PY,110),(PX+60,PY,110),130), cyl((PX+60,PY,110),(PX+220,PY,110),110),
      box(PX,PY-65,0,230,130,45)]
add("Circulation pump", comp(pump), (0.10,0.45,0.30), group="pump")

# ---- piping ----
pipe("Suction pipe", [(TX+30,TY,110),(TX+30,-230,110),(930,-230,110),(930,PY,110),(PX,PY,110)], rgb=red)
ry = y0-80
pipe("Delivery riser", [(PX+30,PY,170),(PX+30,ry,170),(940,ry,170),(940,ry,TOP_Z+60),
      (FILL_X0+FD/2,ry,TOP_Z+60),(FILL_X0+FD/2,0,TOP_Z+60),(FILL_X0+FD/2,0,hz+60)], rgb=red)
pipe("Spray header", [(FILL_X0+FD/2,-150,hz+60),(FILL_X0+FD/2,150,hz+60)], rgb=red)
pipe("Bypass line", [(940,ry,300),(1150,ry,300),(1150,ry,420),(1150,TY+60,420),(1150,TY+60,300)], rgb=red)
pipe("Cold water return", [(830,0,BASIN_Z0),(830,0,370),(1100,0,370),(1100,0,300)], d=34, rgb=blue)

# valves
def valve(name,p,axis):
    a={"x":(1,0,0),"z":(0,0,1)}[axis]
    body=cyl(tuple(p[i]-28*a[i] for i in range(3)),tuple(p[i]+28*a[i] for i in range(3)),42)
    stem=cyl(p,(p[0],p[1]-55,p[2]),10); wheel=cyl((p[0],p[1]-55,p[2]),(p[0],p[1]-63,p[2]),55)
    add(name, comp([body,stem,wheel]), (0.85,0.68,0.15), group="valve")
valve("Flow control valve",(940,ry,400),"z")
valve("Bypass valve",(1040,ry,300),"x")

# rotameter on riser
add("Rotameter", comp([cyl((940,ry,600),(940,ry,830),55),cyl((940,ry,590),(940,ry,605),70),cyl((940,ry,825),(940,ry,840),70)]),(0.55,0.85,0.95),0.8,"meter")

# control panel with fan speed controller and temperature indicator
cp=[box(915,y1-60,860,70,260,320)]
add("Control panel", comp(cp), (0.86,0.86,0.82), group="panel")

# temperature sensors
def probe(name,p):
    add(name, comp([cyl(p,(p[0],p[1]-60,p[2]),9), box(p[0]-16,p[1]-84,p[2]-16,32,24,32)]), (0.55,0.15,0.65), group="sensor")
probe("T1 hot water inlet",(940,ry,1000))
probe("T2 cold water outlet",(700,y0,BASIN_Z0+35))
probe("Air inlet DBT WBT",(40,y0,900))
probe("Air outlet DBT WBT",(600,y0,1230))

# ---- supports and air-bypass baffles ----
sup=[box(x,y0,z,20,W,20) for x in (FILL_X0-8, FILL_X0+FD-12) for z in (FILL_Z0-28, hz-20)]
sup+=[box(935,345,0,30,30,860), box(875,285,0,150,150,8)]
add("Supports and panel post", comp(sup), steel, group="frame")
bf=[box(FILL_X0+FD+12,-W/2+5,FILL_Z0+FH,4,W-10,TOP_Z-FILL_Z0-FH),
    box(FILL_X0+FD+12,-W/2+5,490,4,W-10,FILL_Z0-490),
    box(FILL_X0-12,-W/2+5,490,4,W-10,FILL_Z0-28-490)]
add("Air bypass baffles", comp(bf), gi, group="baffle")
lc=[box(0,y,FILL_Z0,90,4,FH+20) for y in (-FW/2-4, FW/2)]
add("Louvre side plates", comp(lc), acrylic, 0.25, "front")

def assembly():
    a = cq.Assembly(name="CrossFlow_Cooling_Tower_Test_Rig")
    for n,s,rgb,op,g in parts:
        a.add(cq.Workplane().add(s), name=n.replace(" ","_"), color=cq.Color(*rgb, op))
    return a
