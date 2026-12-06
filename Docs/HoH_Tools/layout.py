import math, json
V=4.0
P={ # name: (x,y,z) meters; x=east, y=south (UE +Y), z above river level at the village (river ~0)
 "StartCube":(250,600,38),"FirstApple":(172,522,22),"Bridge_S":(168,505,18),"Bridge_N":(152,440,22),
 "VillageEntrance":(0,330,48),"VillageCenter":(-80,160,60),"KarimHouse":(-112,112,64),"ZarinaSpot":(-48,192,60),
 "VillageEastGate":(112,118,64),"VillageNorthExit":(-60,28,70),
 "Warehouse":(-222,62,86),"TrailStart":(-200,190,62),"BabaHut":(-380,-120,200),
 "ForestEdge":(-20,-150,108),"CliffPathStart":(140,122,66),"StaffAltar":(560,50,112),
 "GorgeEntrance":(592,-58,118),"AmbushClearing":(672,-275,96),"ValleyGate":(752,-437,104),"BossArena":(782,-523,100),
 "Fort":(-170,-92,128),"Vista_Prologue":(-470,-60,290),"Vista_Dawn":(610,10,165),
}
paths={
 "start":["StartCube",(200,545),"FirstApple","Bridge_S","Bridge_N",(80,390),"VillageEntrance"],
 "entr_center":["VillageEntrance",(-30,250),"VillageCenter"],
 "warehouse":["VillageCenter",(-140,120),(-190,90),"Warehouse"],
 "forest_in":["VillageNorthExit",(-50,-40),(-30,-100),"ForestEdge"],
 "forest_loop":["ForestEdge",(15,-205),(35,-245),(85,-290),(112,-338),(88,-382),(40,-405),(-8,-410),(-50,-378),(-68,-325),(-62,-262),(-45,-205),"ForestEdge"],
 "trail_in":["VillageCenter",(-140,180),"TrailStart"],
 "trail":["TrailStart",(-330,212),(-450,200),(-600,168),(-490,118),(-610,70),(-500,22),(-590,-38),(-480,-98),"BabaHut"],
 "descent":["BabaHut",(-330,-80),(-290,-40),(-250,0),(-215,40)],
 "cliff":["VillageEastGate","CliffPathStart",(250,142),(330,138),(400,118),(470,92),"StaffAltar"],
 "dark":["StaffAltar","GorgeEntrance",(612,-135),(645,-212),"AmbushClearing"],
 "gate":["AmbushClearing",(712,-355),"ValleyGate"],
 "arena":["ValleyGate",(767,-475),"BossArena"],
}
def pt(p): return P[p][:2] if isinstance(p,str) else p
def plen(seq):
    L=0; pts=[pt(p) for p in seq]
    for a,b in zip(pts,pts[1:]): L+=math.dist(a,b)
    return L,pts
def along(seq, d):
    L,pts=plen(seq); acc=0
    for a,b in zip(pts,pts[1:]):
        s=math.dist(a,b)
        if acc+s>=d: t=(d-acc)/s; return (round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))
        acc+=s
    return pts[-1]
out={}
for k,seq in paths.items():
    L,_=plen(seq); out[k]=L; print(f"{k:12s} {L:6.0f} m  {L/V:5.0f} s  ({L/V/60:.2f} min)")
tl=out["trail"]
for i,f in enumerate([0.25,0.5,0.75]): P[f"Shelter_{i+1}"]=along(paths["trail"],tl*f)+(0,); print("Shelter",i+1,along(paths["trail"],tl*f))
P["Nightfall"]=along(paths["trail"],tl*0.82); print("Nightfall",P["Nightfall"])
cl=out["cliff"]; print("Rockfall",along(paths["cliff"],cl*0.35),"Crumbling",along(paths["cliff"],cl*0.62))
fl=out["forest_loop"]
for f,n in [(0.12,"Log1"),(0.4,"Scare"),(0.55,"Log2"),(0.68,"StashFork"),(0.82,"Log3")]: print(n,along(paths["forest_loop"],fl*f))
json.dump({"P":{k:list(v) for k,v in P.items()},"paths":{k:[list(pt(p)) for p in s] for k,s in paths.items()}},open("layout.json","w"))
