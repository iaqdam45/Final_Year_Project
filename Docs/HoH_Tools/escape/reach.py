import zlib, struct, math, sys, array, collections, re, ast, time, json
T0=time.time()
SRC=sys.argv[1]; GV=sys.argv[2]; OUT=sys.argv[3]
N=2017; HALF=1008
def readpng(p):
    d=open(p,'rb').read(); pos=8; idat=b''
    while pos<len(d):
        L,=struct.unpack('>I',d[pos:pos+4]); t=d[pos+4:pos+8]; c=d[pos+8:pos+8+L]; pos+=12+L
        if t==b'IHDR': w,h,bd,ct=struct.unpack('>IIBB',c[:10])
        elif t==b'IDAT': idat+=c
    raw=zlib.decompress(idat); bpp={6:4,2:3,0:1,4:2}[ct]*(bd//8); st=w*bpp
    out=bytearray(h*st); prev=bytearray(st); p=0
    for y in range(h):
        f=raw[p]; line=bytearray(raw[p+1:p+1+st]); p+=1+st
        if f==1:
            for i in range(bpp,st): line[i]=(line[i]+line[i-bpp])&255
        elif f==2:
            for i in range(st): line[i]=(line[i]+prev[i])&255
        elif f==3:
            for i in range(st): line[i]=(line[i]+((line[i-bpp] if i>=bpp else 0)+prev[i])//2)&255
        elif f==4:
            for i in range(st):
                a=line[i-bpp] if i>=bpp else 0; b=prev[i]; c=prev[i-bpp] if i>=bpp else 0
                pa=abs(b-c); pb=abs(a-c); pc=abs(a+b-2*c)
                pr=a if pa<=pb and pa<=pc else (b if pb<=pc else c); line[i]=(line[i]+pr)&255
        out[y*st:(y+1)*st]=line; prev=line
    return w,h,bpp,bd,out
w,h,bpp,bd,px=readpng(SRC); assert w==N and h==N, (w,h)
H=array.array('f',[0.0])*(N*N)
for i in range(N*N):
    o=i*bpp; H[i]=((px[o]<<8|px[o+1])-32768)/32.0
print("decoded",round(time.time()-T0,1),"bpp",bpp,"bd",bd, "zrange",min(H),max(H)); sys.stdout.flush()
TW=math.tan(math.radians(44.765))
# walkable standing cells (central-diff slope)
W=bytearray(N*N)
for j in range(1,N-1):
    r=j*N
    for i in range(1,N-1):
        k=r+i; gx=(H[k+1]-H[k-1])*0.5; gy=(H[k+N]-H[k-N])*0.5
        if gx*gx+gy*gy<=TW*TW: W[k]=1
print("walk",sum(W),round(time.time()-T0,1)); sys.stdout.flush()
# moves: radius <=2 m
OFF=[]
for dj in range(-2,3):
    for di in range(-2,3):
        if (di or dj) and di*di+dj*dj<=4.5: OFF.append((dj*N+di, math.hypot(di,dj)))
JUMP=1.1
R=bytearray(N*N)
s=(600+HALF)*N+(250+HALF); assert W[s]
R[s]=1; q=collections.deque([s])
while q:
    k=q.popleft(); hk=H[k]
    for o,dd in OFF:
        b=k+o
        if R[b] or not W[b]: continue
        bi=b%N; bj=b//N
        if bi<2 or bj<2 or bi>N-3 or bj>N-3: continue
        if abs(bi-k%N)>2: continue
        dh=H[b]-hk
        if dh<=JUMP or (dd<=1.5 and dh<=TW*dd):
            R[b]=1; q.append(b)
print("reach",sum(R),round(time.time()-T0,1)); sys.stdout.flush()
# distance to intended area (paths + platforms + zones core) via BFS on grid (m)
src=open(GV).read()
def lit(name):
    m=re.search(r'^'+name+r' = (\[|\{)',src,re.M); i=m.end()-1; depth=0
    for e in range(i,len(src)):
        c=src[e]
        if c in '[{(': depth+=1
        elif c in ']})':
            depth-=1
            if depth==0: return src[i:e+1]
PATHS=ast.literal_eval(lit('PATHS')); PLAT=ast.literal_eval(lit('PLAT'))
DI=array.array('i',[1<<30])*(N*N); q=collections.deque()
def mark(x,y):
    i=int(round(x+HALF)); j=int(round(y+HALF))
    if 0<=i<N and 0<=j<N:
        k=j*N+i
        if DI[k]: DI[k]=0; q.append(k)
for pts in PATHS.values():
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L)+1
        for t in range(n+1):
            mark(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n)
for name,kind,p,z,sh in PLAT:
    if kind=='disc':
        cx,cy,r=p
        for dy in range(-int(r),int(r)+1):
            for dx in range(-int(r),int(r)+1):
                if dx*dx+dy*dy<=r*r: mark(cx+dx,cy+dy)
    else:
        cx,cy,hx,hy=p
        for dy in range(-int(hy),int(hy)+1):
            for dx in range(-int(hx),int(hx)+1): mark(cx+dx,cy+dy)
# village/fan/terraces/forest are intended open areas: mark their polygons
def inpoly(x,y,pg):
    c=False; n=len(pg)
    for i in range(n):
        x1,y1=pg[i]; x2,y2=pg[(i+1)%n]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
AREAS={"fan":[(-290,10),(-70,-5),(140,10),(162,140),(120,260),(70,345),(-150,352),(-300,350)],
 "terraces":[(-300,345),(55,345),(40,440),(-150,455),(-320,470)],
 "forest_valley":[(-150,-120),(-20,-112),(90,-120),(150,-210),(170,-300),(140,-470),(0,-490),(-130,-470),(-160,-380),(-150,-300)],
 "dark_basin":[(735,-200),(810,-185),(880,-200),(880,-380),(825,-392),(752,-320)]}
for pg in AREAS.values():
    xs=[p[0] for p in pg]; ys=[p[1] for p in pg]
    for y in range(int(min(ys)),int(max(ys))+1):
        for x in range(int(min(xs)),int(max(xs))+1):
            if inpoly(x,y,pg): mark(x,y)
while q:
    k=q.popleft(); d=DI[k]+1; i=k%N
    for o,ok in ((1,i<N-1),(-1,i>0),(N,k+N<N*N),(-N,k-N>=0)):
        if ok and DI[k+o]>d: DI[k+o]=d; q.append(k+o)
print("dist done",round(time.time()-T0,1))
# stats + clusters of far reachable cells
FAR=40
far=bytearray(N*N)
for k in range(N*N):
    if R[k] and DI[k]>FAR: far[k]=1
seen=bytearray(N*N); clusters=[]
for k in range(N*N):
    if far[k] and not seen[k]:
        seen[k]=1; st=[k]; cells=[]
        while st:
            c=st.pop(); cells.append(c); ci=c%N
            for o,ok in ((1,ci<N-1),(-1,ci>0),(N,c+N<N*N),(-N,c-N>=0)):
                if ok and far[c+o] and not seen[c+o]: seen[c+o]=1; st.append(c+o)
        if len(cells)>=200:
            xs=[c%N-HALF for c in cells]; ys=[c//N-HALF for c in cells]
            dm=max(DI[c] for c in cells); best=max(cells,key=lambda c:DI[c])
            # entry: cell in cluster with min DI (closest to intended)
            ent=min(cells,key=lambda c:DI[c])
            clusters.append(dict(n=len(cells),bbox=[min(xs),min(ys),max(xs),max(ys)],maxd=dm,
                far=[best%N-HALF,best//N-HALF,round(H[best],1)],entry=[ent%N-HALF,ent//N-HALF,round(H[ent],1)],
                zmax=round(max(H[c] for c in cells),1)))
clusters.sort(key=lambda c:-c['n'])
json.dump(clusters,open(OUT+'.json','w'),indent=0)
for c in clusters: print(c)
# image (downsample 2x): grey=height, green=reach&near, red=far reach, blue=paths
S=2; M=N//S+1; img=bytearray()
for J in range(0,N,S):
    img.append(0)
    for I in range(0,N,S):
        k=J*N+I; g=int(max(0,min(255,40+H[k]*0.5)))
        if DI[k]==0: c=(60,120,255)
        elif far[k]: c=(255,40,40)
        elif R[k]: c=(g//2,min(255,g//2+110),g//2)
        else: c=(g,g,g)
        img+=bytes(c)
w2=len(range(0,N,S))
def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xFFFFFFFF)
with open(OUT+'.png','wb') as f:
    f.write(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w2,w2,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(bytes(img),6))+chunk(b"IEND",b""))
# save arrays for later
open(OUT+'_R.bin','wb').write(bytes(R)); open(OUT+'_W.bin','wb').write(bytes(W))
print("done",round(time.time()-T0,1))
