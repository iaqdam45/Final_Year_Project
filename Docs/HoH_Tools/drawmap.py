import json, math
D=json.load(open("layout.json")); P=D["P"]; PA=D["paths"]
X0,X1,Y0,Y1=-1000,1000,-1000,1000; DX,DY=25,50
W=(X1-X0)//DX+1; H=(Y1-Y0)//DY+1
C=[[' ']*W for _ in range(H)]
def cell(x,y): return int(round((y-Y0)/DY)), int(round((x-X0)/DX))
def put(x,y,ch,force=True):
    i,j=cell(x,y)
    if 0<=i<H and 0<=j<W and (force or C[i][j] in ' ,'): C[i][j]=ch
def seg(a,b,ch,force=False):
    n=int(max(abs(b[0]-a[0])/DX,abs(b[1]-a[1])/DY)*2)+1
    for k in range(n+1):
        t=k/n; put(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,ch,force)
def poly(pts,ch,force=False):
    for a,b in zip(pts,pts[1:]): seg(a,b,ch,force)
def inpoly(x,y,pg):
    c=False
    for (x1,y1),(x2,y2) in zip(pg,pg[1:]+pg[:1]):
        if (y1>y)!=(y2>y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def fill(pg,ch):
    for i in range(H):
        for j in range(W):
            x=X0+j*DX; y=Y0+i*DY
            if inpoly(x,y,pg) and C[i][j]==' ': C[i][j]=ch
# --- terrain zones (drawn first = background)
# outer mountain walls (non-playable)
for i in range(H):
    for j in range(W):
        x=X0+j*DX; y=Y0+i*DY
        if x<-820 or x>900 or y<-640 or y>720: C[i][j]='^'
# west mountain face (trail side) above the terraces
fill([(-820,-640),(-300,-640),(-260,-250),(-420,-160),(-660,-160),(-680,260),(-820,260)],',')
# ridge between forest valley and dark valley + E-W arm south of dark valley
fill([(380,-640),(520,-640),(540,-160),(900,-180),(900,-40),(620,-20),(540,30),(480,60),(420,-120),(360,-520)],'^')
# dark valley floor (NE)
fill([(560,-640),(900,-640),(900,-200),(560,-170)],'%')
# forest side valley (N)
fill([(-150,-130),(80,-130),(170,-300),(150,-470),(-120,-470),(-130,-300)],'T')
# village fan + terraces
fill([(-270,20),(130,20),(150,140),(60,340),(-270,340)],'#')
fill([(-280,340),(60,340),(40,430),(-300,470)],'=')
# south bank snowy slope
fill([(-200,560),(700,330),(900,250),(900,720),(-200,720)],'*')
# river
poly([(-1000,620),(-600,560),(-200,520),(100,470),(300,380),(500,230),(750,120),(1000,60)],'~',True)
poly([(-1000,640),(-600,580),(-200,540),(100,490),(300,400),(500,250),(750,140),(1000,80)],'~',True)
# river gorge walls (cliff path drop)
poly([(170,150),(300,165),(420,140),(540,85)],'|',True)
# paths
for k in ["start","entr_center","warehouse","forest_in","forest_loop","trail_in","trail","descent","cliff","dark","gate","arena"]:
    poly(PA[k],'.' if k not in ("cliff",) else ':',True)
seg((-57,-356),(-130,-420),'.',True)  # stash side path
# bridge
seg(P["Bridge_S"][:2],P["Bridge_N"][:2],'=',True)
# labels
L=[("S","StartCube"),("a","FirstApple"),("E","VillageEntrance"),("C","VillageCenter"),("K","KarimHouse"),
   ("G","VillageEastGate"),("W","Warehouse"),("F","Fort"),("f","ForestEdge"),("t","TrailStart"),("H","BabaHut"),
   ("1","Shelter_1"),("2","Shelter_2"),("3","Shelter_3"),("n","Nightfall"),("A","StaffAltar"),("g","GorgeEntrance"),
   ("X","AmbushClearing"),("V","ValleyGate"),("B","BossArena"),("P","Vista_Prologue"),("D","Vista_Dawn")]
for ch,n in L: put(P[n][0],P[n][1],ch)
for ch,(x,y) in [("l",(22,-219)),("l",(4,-409)),("l",(-62,-264)),("s",(-130,-420)),("c",(94,-371)),("r",(273,141)),("k",(397,119))]: put(x,y,ch)
put(-100,-2600*0+ -980,'N')
print("        N (-Y)")
print("        ^          x = -1000 m " + " "*45 + "x = +1000 m")
for i,row in enumerate(C):
    y=Y0+i*DY
    print(f"{y:+6d} |"+"".join(row)+"|")
print("        1 char = 25 m east-west, 1 row = 50 m north-south. Origin (0,0) = landscape centre.")
