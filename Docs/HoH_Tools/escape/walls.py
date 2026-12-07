# compute wall segments on the DI==D+2 contour of terrain-reachable cells
import math, sys, array, collections, json
N=2017; HALF=1008; D=int(sys.argv[1]); OUT=sys.argv[2]
H=array.array('f'); H.fromfile(open('H.bin','rb'),N*N)
W=bytearray(open('W.bin','rb').read())
DI=array.array('i'); DI.fromfile(open('DI.bin','rb'),N*N)
TW=math.tan(math.radians(44.765)); JUMP=1.1
OFF=[]
for dj in range(-2,3):
    for di in range(-2,3):
        if (di or dj) and di*di+dj*dj<=4.5: OFF.append((dj*N+di, math.hypot(di,dj)))
# reach from every route cell (DI==0 & walkable)
R=bytearray(N*N); q=collections.deque()
for k in range(N*N):
    if DI[k]==0 and W[k]: R[k]=1; q.append(k)
while q:
    k=q.popleft(); hk=H[k]; ki=k%N
    for o,dd in OFF:
        b=k+o
        if R[b] or not W[b]: continue
        bi=b%N
        if abs(bi-ki)>2 or bi<2 or bi>N-3 or b<2*N or b>=N*N-2*N: continue
        dh=H[b]-hk
        if dh<=JUMP or (dd<=1.5 and dh<=TW*dd): R[b]=1; q.append(b)
open('R0.bin','wb').write(bytes(R))
# dilate reach by 4 cells (wall ends dig into unreachable terrain)
Rd=bytearray(R)
for it in range(4):
    nx=bytearray(Rd)
    for k in range(N,N*N-N):
        if Rd[k]: nx[k-1]=nx[k+1]=nx[k-N]=nx[k+N]=1
    Rd=nx
L=D+2
C=bytearray(N*N)
for k in range(N*N):
    if DI[k]==L and Rd[k]: C[k]=1
print("contour cells",sum(C))
N8=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
def nb(k):
    i=k%N; j=k//N; r=[]
    for dx,dy in N8:
        a=i+dx; b=j+dy
        if 0<=a<N and 0<=b<N and C[b*N+a]: r.append(b*N+a)
    return r
used=bytearray(N*N); chains=[]
cells=[k for k in range(N*N) if C[k]]
# start from endpoints first
cells.sort(key=lambda k: len(nb(k)))
for s in cells:
    if used[s]: continue
    ch=[s]; used[s]=1; cur=s; prevd=None
    while True:
        cand=[n for n in nb(cur) if not used[n]]
        if not cand: break
        if prevd:
            cand.sort(key=lambda n: -(((n%N-cur%N)*prevd[0]+(n//N-cur//N)*prevd[1])))
        else:
            cand.sort(key=lambda n: abs(n%N-cur%N)+abs(n//N-cur//N))
        n=cand[0]; prevd=(n%N-cur%N,n//N-cur//N); used[n]=1; ch.append(n); cur=n
    # try extend backwards from start too
    cur=s; prevd=None; back=[]
    while True:
        cand=[n for n in nb(cur) if not used[n]]
        if not cand: break
        n=cand[0]; used[n]=1; back.append(n); cur=n
    ch=back[::-1]+ch
    # link to touching used cell at ends so chains join (no gaps)
    for end in (0,-1):
        e=ch[end]; t=[n for n in nb(e) if n not in ch[-3:] and n not in ch[:3]]
        if t:
            if end==0: ch.insert(0,t[0])
            else: ch.append(t[0])
    chains.append(ch)
def dp(pts,eps):
    if len(pts)<3: return pts
    (x1,y1),(x2,y2)=pts[0],pts[-1]; L=math.hypot(x2-x1,y2-y1) or 1e-9; best=-1; bi=0
    for i in range(1,len(pts)-1):
        x,y=pts[i]; d=abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L
        if d>best: best=d; bi=i
    if best>eps: return dp(pts[:bi+1],eps)[:-1]+dp(pts[bi:],eps)
    return [pts[0],pts[-1]]
segs=[]
for ch in chains:
    pts=[(k%N-HALF,k//N-HALF) for k in ch]
    if len(pts)==1: pts=[pts[0],(pts[0][0]+0.5,pts[0][1])]
    sp=dp(pts,1.0)
    # split long segments to 40 m max (so z extents follow terrain)
    for a,b in zip(sp,sp[1:]):
        Lg=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(math.ceil(Lg/40)))
        for t in range(n):
            p=(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n); q2=(a[0]+(b[0]-a[0])*(t+1)/n,a[1]+(b[1]-a[1])*(t+1)/n)
            segs.append([round(p[0],2),round(p[1],2),round(q2[0],2),round(q2[1],2)])
# z extents from ground under each segment (+-2 m corridor)
out=[]
for x1,y1,x2,y2 in segs:
    Lg=math.hypot(x2-x1,y2-y1); n=int(Lg)+2; zs=[]
    for t in range(n+1):
        x=x1+(x2-x1)*t/n; y=y1+(y2-y1)*t/n
        for dx in (-2,0,2):
            for dy in (-2,0,2):
                i=int(round(x+dx+HALF)); j=int(round(y+dy+HALF))
                if 0<=i<N and 0<=j<N: zs.append(H[j*N+i])
    out.append([x1,y1,x2,y2,round(min(zs)-3,1),round(max(zs)+10,1)])
tot=sum(math.hypot(s[2]-s[0],s[3]-s[1]) for s in out)
print("chains",len(chains),"segments",len(out),"length m",round(tot))
json.dump(out,open(OUT,'w'))
