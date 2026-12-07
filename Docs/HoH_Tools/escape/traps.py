import math, sys, array, collections, json
N=2017; HALF=1008; WALLS=json.load(open(sys.argv[1]))
H=array.array('f'); H.fromfile(open('H.bin','rb'),N*N)
W=bytearray(open('W.bin','rb').read())
DI=array.array('i'); DI.fromfile(open('DI.bin','rb'),N*N)
B=bytearray(N*N)
def rast(x1,y1,x2,y2,th=1.6):
    L=math.hypot(x2-x1,y2-y1); n=int(L*2)+1; r=2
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
def ok(a,b,dd,mid):
    if not W[b] or B[b] or (mid and B[a+mid]): return False
    bi=b%N
    if abs(bi-a%N)>2 or bi<2 or bi>N-3 or b<2*N or b>=N*N-2*N: return False
    dh=H[b]-H[a]; return dh<=JUMP or (dd<=1.5 and dh<=TW*dd)
seed=[k for k in range(N*N) if DI[k]==0 and W[k] and not B[k]]
R=bytearray(N*N); q=collections.deque(seed)
for k in seed: R[k]=1
while q:
    k=q.popleft()
    for o,dd,mid in OFF:
        b=k+o
        if not R[b] and ok(k,b,dd,mid): R[b]=1; q.append(b)
C=bytearray(N*N); q=collections.deque(seed)
for k in seed: C[k]=1
while q:
    b=q.popleft()
    for o,dd,mid in OFF:
        a=b-o
        if a<0 or a>=N*N or C[a] or not R[a]: continue
        # mid for reverse: the midpoint from a toward b is a+mid
        if ok(a,b,dd,mid): C[a]=1; q.append(a)
T=bytearray(N*N)
for k in range(N*N):
    if R[k] and not C[k]: T[k]=1
seen=bytearray(N*N); cl=[]
for k in range(N*N):
    if T[k] and not seen[k]:
        seen[k]=1; st=[k]; cells=[]
        while st:
            c=st.pop(); cells.append(c); ci=c%N
            for o,okk in ((1,ci<N-1),(-1,ci>0),(N,c+N<N*N),(-N,c-N>=0)):
                if okk and T[c+o] and not seen[c+o]: seen[c+o]=1; st.append(c+o)
        if len(cells)>=30:
            xs=[c%N-HALF for c in cells]; ys=[c//N-HALF for c in cells]
            cl.append((len(cells),(min(xs),min(ys),max(xs),max(ys)),round(min(H[c] for c in cells)),round(max(DI[c] for c in cells))))
cl.sort(reverse=True); print("trap clusters",len(cl))
for c in cl[:30]: print(c)
locs=json.load(open('locs.json'))
for n,(x,y,z) in sorted(locs.items()):
    k=int(round(y+HALF))*N+int(round(x+HALF))
    near=any(R[k+dy*N+dx] for dy in range(-3,4) for dx in range(-3,4))
    if DI[k]>30 or not near: print("LOC", n, x,y,z, "DI",DI[k], "reach",near, "ground",round(H[k],1))
