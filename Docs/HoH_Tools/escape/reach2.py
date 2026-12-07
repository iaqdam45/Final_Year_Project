import zlib, struct, math, sys, array, collections, os, json, time
N=2017; HALF=1008
WALLS=json.load(open(sys.argv[1])); OUT=sys.argv[2]; FAR=float(sys.argv[3]) if len(sys.argv)>3 else 40
if not os.path.exists('H.bin'):
    exec(open('reach.py').read().split("print(\"dist done\"")[0].replace("SRC=sys.argv[1]; GV=sys.argv[2]; OUT=sys.argv[3]",
      "SRC='C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/T_HV_Heightmap_phase5.png'; GV='C:/Users/iaqda/OneDrive/Documents/Unreal Engine Projects/Final_Year_Project/Docs/HoH_Tools/gen_valley.py'; OUT='x'"))
    H.tofile(open('H.bin','wb')); open('W.bin','wb').write(bytes(W)); DI.tofile(open('DI.bin','wb'))
H=array.array('f'); H.fromfile(open('H.bin','rb'),N*N)
W=bytearray(open('W.bin','rb').read())
DI=array.array('i'); DI.fromfile(open('DI.bin','rb'),N*N)
B=bytearray(N*N)
def rast(x1,y1,x2,y2,th=1.6):
    L=math.hypot(x2-x1,y2-y1); n=int(L*2)+1
    r=int(math.ceil(th))
    for t in range(n+1):
        x=x1+(x2-x1)*t/n; y=y1+(y2-y1)*t/n
        for dy in range(-r,r+1):
            for dx in range(-r,r+1):
                if dx*dx+dy*dy<=th*th:
                    i=int(round(x+dx+HALF)); j=int(round(y+dy+HALF))
                    if 0<=i<N and 0<=j<N: B[j*N+i]=1
for w in WALLS: rast(*w[:4])
TW=math.tan(math.radians(44.765)); JUMP=1.1
OFF=[]
for dj in range(-2,3):
    for di in range(-2,3):
        if (di or dj) and di*di+dj*dj<=4.5: OFF.append((dj*N+di, math.hypot(di,dj), (dj//2 if abs(dj)==2 else 0)*N+(di//2 if abs(di)==2 else 0)))
R=bytearray(N*N); q=collections.deque()
for k in range(N*N):
    if DI[k]==0 and W[k] and not B[k]: R[k]=1; q.append(k)
while q:
    k=q.popleft(); hk=H[k]; ki=k%N
    for o,dd,mid in OFF:
        b=k+o
        if R[b] or not W[b] or B[b]: continue
        if mid and B[k+mid]: continue
        bi=b%N
        if abs(bi-ki)>2 or bi<2 or bi>N-3 or b<2*N or b>=N*N-2*N: continue
        dh=H[b]-hk
        if dh<=JUMP or (dd<=1.5 and dh<=TW*dd): R[b]=1; q.append(b)
far=bytearray(N*N); seen=bytearray(N*N); cl=[]
for k in range(N*N):
    if R[k] and DI[k]>FAR: far[k]=1
for k in range(N*N):
    if far[k] and not seen[k]:
        seen[k]=1; st=[k]; cells=[]
        while st:
            c=st.pop(); cells.append(c); ci=c%N
            for o,ok in ((1,ci<N-1),(-1,ci>0),(N,c+N<N*N),(-N,c-N>=0)):
                if ok and far[c+o] and not seen[c+o]: seen[c+o]=1; st.append(c+o)
        if len(cells)>=60:
            ent=min(cells,key=lambda c:DI[c]); best=max(cells,key=lambda c:DI[c])
            cl.append((len(cells),max(DI[c] for c in cells),(ent%N-HALF,ent//N-HALF,round(H[ent])),(best%N-HALF,best//N-HALF,round(H[best]))))
cl.sort(reverse=True)
print("reach",sum(R),"far clusters",len(cl))
for c in cl[:40]: print(c)
# image crop
X0,Y0,X1,Y1,S=[int(v) for v in (sys.argv[4].split(',') if len(sys.argv)>4 else (-1008,-1008,1008,1008,2))]
img=bytearray(); wpx=0
for y in range(Y0,Y1,S):
    img.append(0); wpx=0
    for x in range(X0,X1,S):
        k=(y+HALF)*N+(x+HALF); wpx+=1
        g=int(max(0,min(255,40+H[k]*0.5)))
        if x%100==0 or y%100==0: c=(0,0,0) if (x%500==0 or y%500==0) else (90,90,90)
        elif B[k]: c=(255,230,0)
        elif DI[k]==0: c=(60,120,255)
        elif far[k]: c=(255,40,40)
        elif R[k]: c=(g//2,min(255,g//2+110),g//2)
        else: c=(g,g,g)
        img+=bytes(c)
hpx=len(range(Y0,Y1,S))
def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xFFFFFFFF)
open(OUT+'.png','wb').write(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",wpx,hpx,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(bytes(img),6))+chunk(b"IEND",b""))
open(OUT+'_R.bin','wb').write(bytes(R))
