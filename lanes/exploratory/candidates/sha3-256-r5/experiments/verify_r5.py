"""v4.6 SHA3-256 r=5 verifier (15.84108b, CAP=58700, unit-priced M1)."""
import hashlib as hl,heapq as hq,json,math,struct as st_,sys
UP,S2,IF=st_.unpack,hl.shake_256,int.from_bytes
from types import SimpleNamespace as NS
Z,J=range,enumerate;F_,R5,R7,R8,H,T,U=Z(4),Z(5),Z(7),Z(8),Z(25),Z(32),Z(64);M64,M2,M7,Mk=(1<<64)-1,(1<<256)-1,(1<<128)-1,(1<<1080)-1;C5,Cw,Ir,Ln=1355,58700*1355,14000,0xFFFC;Rh=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);Pd=tuple(y+5*((2*x+3*y)%5)for y in R5 for x in R5);Px1,Py1=[0]*25,[0]*25
for _y in R5:
 for _x in R5:_p=Pd[_x+5*_y];Px1[_p],Py1[_p]=_x,_y
Px=[[Px1[bx+5*by]for by in R5]for bx in R5];Pf=[[(64-Rh[Px1[bx+5*by]+5*bx])&63 for by in R5]for bx in R5]
Rc24=(1,0x8082,0x800000000000808A,0x8000000080008000,0x808B,0x80000001,0x8000000080008081,0x8000000000008009,0x8A,0x88,0x80008009,0x8000000A,0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008);RC=Rc24[:5]
VL=(0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,2,-1,-1,-1,3,3,-1,-1,3,-1,3,-1,4,4,4,4);C5_=tuple(sum((((v>>x)&1)^((1-((v>>((x+1)%5))&1))&((v>>((x+2)%5))&1)))<<x for x in R5)for v in T);K10=((2,8,16),(4,16,1),(8,1,2),(16,2,4),(1,4,8),(2,16,12),(1,4,24),(4,16,3),(2,8,17),(1,8,6));YQ=tuple(16*i*i for i in Z(24))
BM=tuple((M7,sum(1<<k for k in Z(128)if not((k>>i)&1)),sum(1<<k for k in Z(128)if(k>>i)&1))for i in R7);EV_=tuple(sum(1<<k for k in Z(256)if(k>>i)&1)for i in R8)
def ctz(x):return(x&-x).bit_length()-1
bc=int.bit_count
def r64(x,r):r&=63;return((x<<r|x>>64-r)&M64)if r else x&M64
def r5(A,y,z):b=5*y;return((A[b]>>z)&1)|(((A[b+1]>>z)&1)<<1)|(((A[b+2]>>z)&1)<<2)|(((A[b+3]>>z)&1)<<3)|(((A[b+4]>>z)&1)<<4)
def xs(vs,m):
 v=0
 while m:b=ctz(m);m&=m-1;v^=vs[b]
 return v
def par(a,m):return(a&m).bit_count()&1
def cbz(a,b):return all((((a>>((x+1)%5))&1)&((b>>((x+2)%5))&1))^(((b>>((x+1)%5))&1)&((a>>((x+2)%5))&1))==0 for x in R5)
def cpr_(A):return[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in R5]
def ix(a,b):
 for i in Z(len(b)):a[i]^=b[i]
def u25(v):return[(v>>(64*l))&M64 for l in H]
def p64(v):return sum(x<<(64*i)for i,x in J(v))
def b17(v):return b"".join(x.to_bytes(8,"little")for x in v)
def aL(A):
 C=cpr_(A);D=[C[(x+4)%5]^r64(C[(x+1)%5],1)for x in R5];B=[0]*25
 for i in H:B[Pd[i]]=r64(A[i]^D[i%5],Rh[i])
 return B
def chI(B,rd=None):
 A=[B[5*y+x]^((~B[5*y+(x+1)%5]&M64)&B[5*y+(x+2)%5])for y in R5 for x in R5]
 if rd is not None:A[0]^=Rc24[rd]
 return A
def kcp(st,rounds):
 A=list(st)
 for rd in Z(rounds):A=chI(aL(A),rd)
 return A
def s3r(m):
 st=[IF(m[8*i:8*i+8],"little")for i in Z(17)]+[0]*8;st=kcp(st,5);b2=m[136:271]+b"\x86"
 for i in Z(17):st[i]^=IF(b2[8*i:8*i+8],"little")
 return b"".join(kcp(st,5)[i].to_bytes(8,"little")for i in F_)
def bpL(am,bx,by,bz):
 bp=bx+5*by;ax,ay=Px1[bp],Py1[bp];az=(bz-Rh[ax+5*ay])&63;am[ax+5*ay]^=1<<az;xm,xp,zm=(ax+4)%5,(ax+1)%5,(az-1)&63
 for yy in R5:am[xm+5*yy]^=1<<az;am[xp+5*yy]^=1<<zm
def r4b(b1,c):B=aL(chI(aL(chI(b1,1)),2));D=aL([x^y for x,y in zip(chI(B,3),chI([a^b for a,b in zip(B,c)],3))]);return((~D[4]&M64)&(D[0]|D[1]|D[2]|D[3]))|(D[0]&~D[2]&M64)|(D[1]&~D[3]&M64)
def grd(piv,v):
 while v:
  p=ctz(v)
  if p in piv:v^=piv[p]
  else:break
 return v
def gad(piv,v):
 v=grd(piv,v)
 if v:piv[ctz(v)]=v
 return 1 if v else 0
def grh(piv,row,msk,comb=0,pc=None):
 while row&msk:
  p=ctz(row)
  if p in piv:
   row^=piv[p]
   if pc is not None:comb^=pc[p]
  else:
   piv[p]=row
   if pc is not None:pc[p]=comb
   return True,0
 return(row==0),comb
def gin(piv,vecs,lim=99):
 tp,add={},0
 for v in vecs:
  r=grd(piv,v)
  while r:
   p=ctz(r)
   if p in piv:r^=piv[p]
   elif p in tp:r^=tp[p]
   else:
    tp[p]=r;add+=1
    if add>=lim:return lim
    break
 return add
def grr(piv):
 ks=sorted(piv,reverse=True)
 for p in ks:
  pv=piv[p]
  for q in ks:
   if q<p and((piv[q]>>p)&1):piv[q]^=pv
 return piv
def gnl(piv,n,cap=128):
 grr(piv);out=[]
 for c in Z(n):
  if c in piv:continue
  if len(out)==cap:break
  out.append((1<<c)|sum(1<<p for p,pv in piv.items()if p<c and((pv>>c)&1)))
 return out
def rv_(piv,n,vecs,cap=999):
 out=[]
 for c in Z(n):
  if c in piv:continue
  if len(out)==cap:break
  v=list(vecs[c])
  for p,pv in piv.items():
   if p<c and((pv>>c)&1):ix(v,vecs[p])
  out.append(v)
 return out
def sx(vals):
 out=[0]*(1<<len(vals))
 for p,vp in J(vals):
  bit=1<<p
  for m in Z(bit):out[m|bit]=out[m]^vp
 return out
def pc_(rows,Bs,n):
 piv={}
 for y,z,h1l,h2l in rows:
  by=5*y;bf=[sum(1<<i for i in Z(n)if(Bs[i][x+by]>>z)&1)for x in R5]
  if h1l:
   bh=-1
   for h in h1l:
    if not grd(piv,xs(bf,h)):bh=-2;break
    if bh<0:bh=h
   if bh>=0:gad(piv,xs(bf,bh))
  else:
   ba,best=99,None
   for h1,h2 in h2l:
    f1,f2=xs(bf,h1),xs(bf,h2);add=gin(piv,(f1,f2),ba)
    if add<ba:
     ba,best=add,(f1,f2)
     if ba==0:break
   if best:gad(piv,best[0]);gad(piv,best[1])
 return piv
def nwy(N):
 LM=(1<<64*N)-1;RL,RH=[0]*64,[0]*64
 for r in U:lo=((1<<(64-r))-1)if r else M64;hi=M64^lo;RL[r]=sum(lo<<(64*k)for k in Z(N));RH[r]=sum(hi<<(64*k)for k in Z(N))
 RCN=[sum(RC[rd]<<(64*k)for k in Z(N))for rd in R5]
 def rnw(x,r):return(((x&RL[r])<<r)|((x&RH[r])>>(64-r)))if r else x
 def Lnw(A):
  C=cpr_(A);D=[C[(x+4)%5]^rnw(C[(x+1)%5],1)for x in R5];B=[0]*25
  for i in H:B[Pd[i]]=rnw(A[i]^D[i%5],Rh[i])
  return B
 def cnw(B,rd):A=[B[5*y+x]^((LM^B[5*y+(x+1)%5])&B[5*y+(x+2)%5])for y in R5 for x in R5];A[0]^=RCN[rd];return A
 return LM,rnw,Lnw,cnw
def lt4():mx=[sum(1<<l for l in Z(256)if(l>>a)&1)for a in R8];mxx=[[mx[a]&mx[b]for b in R8]for a in R8];p28=[mxx[a][b]for a in R8 for b in Z(a+1,8)];return[xs(mx[:4],m)for m in Z(16)],[xs(mx[4:],m)for m in Z(16)],[[xs(p28[4*g:4*g+4],m)for m in Z(16)]for g in R7],mxx
def stgp():
 ic_=[1,0,0,0,0]
 for _ in Z(191):ic_=[ic_[x]^ic_[(x+4)%5]^r64(ic_[(x+1)%5],1)for x in R5]
 tv_=[[r64(ic_[(t-x)%5],z)for t in R5]for x in R5 for z in U];dc_=[[tv_[(x<<6)+z][t]^((1<<z)if t==x else 0)for t in R5]for x in R5 for z in U];SL=[[[]for _ in T]for _ in T]
 for d in T:
  for v in T:SL[d][C5_[v]^C5_[v^d]].append(v)
 co_,cw_,pr_,mw_,cq_=[],[0]*32,[[]for _ in T],[9]*32,[[[]for _ in T]for _ in T]
 for d in T:
  outs=[o for o in T if SL[d][o]];co_.append(outs);w=(len(outs)-1).bit_length();cw_[d]=w
  for o in outs:
   pr_[o].append(d);mw_[o]=min(mw_[o],w);ss=SL[d][o];pv={}
   for s in ss:gad(pv,s^ss[0])
   cq_[d][o]=[(m,par(ss[0],m))for m in gnl(pv,5)]
 for o in T:pr_[o].sort(key=lambda d:cw_[d])
 alw,bbt,af_,h1_=[[0]*32 for _ in Z(2)],[[1]*5]+[[0]*5 for _ in Z(31)],[[0]*5 for _ in T],[[1]*5]+[[0]*5 for _ in Z(31)];pok=[[[3,3]]+[[0,0]for _ in Z(31)]for _ in Z(2)]
 for d in Z(1,32):
  for b in T:
   o=C5_[b]^C5_[b^d];bit=1<<(d+(((b>>3)&1)<<5)+(((b>>4)&1)<<6));alw[0][o]|=bit
   if cw_[d]!=4:alw[1][o]|=bit
   for x in R5:bbt[o][x]|=1<<((d>>x)&1)
 for o in Z(1,32):
  for ban in(0,1):
   m3=m4=0;a=alw[ban][o]
   for v4 in(0,1):
    for v3 in(0,1):
     dm=(a>>(32*v3+64*v4))&0xFFFFFFFF
     if dm&0x00FF00FF:m3|=1<<v3
     if dm&0xFF00FF00:m3|=1<<(2|v3)
     if dm&0x0000FFFF:m4|=1<<v4
     if dm&0xFFFF0000:m4|=1<<(2|v4)
   pok[ban][o]=[m3,m4]
  for d in pr_[o]:
   for ax in R5:
    if len({(C5_[v]>>ax)&1 for v in SL[d][o]})==2:af_[o][ax]|=1<<d
  a=alw[0][o];m32=(a|(a>>32)|(a>>64)|(a>>96))&0xFFFFFFFF
  for ax in R5:h1_[o][ax]=1 if(af_[o][ax]&m32)else 0
 wk_,wf_=[[]for _ in T],[[[[0,0]for _ in R8]for _ in T]for _ in T]
 for d in Z(1,32):
  if cw_[d]!=2:continue
  K=[u for u in T if cbz(d,u)];ks=[m for m in Z(1,32)if sum(1 for u in K if not par(u,m))==4 and all(cbz(a,b)for a in K if not par(a,m)for b in K if not par(b,m))][:8];wk_[d]=ks
  for o in co_[d]:
   for ki,km in J(ks):
    for rc in(0,1):
     sub=[v for v in SL[d][o]if par(v,km)==rc]
     if sub:wf_[d][o][ki][rc]=sum(1<<ax for ax in R5 if len({(C5_[v]>>ax)&1 for v in sub})==2)
 kf_=[[sum(1<<ax for ax in R5 if len({(C5_[b]>>ax)&1 for b in T if(par(b,m0)|(par(b,m1)<<1)|(par(b,m2)<<2))==cs})==2)for cs in R8]for m0,m1,m2 in K10];d0p,rcp=[[[]for _ in U]for _ in R5],[[]for _ in Z(320)]
 for y in(3,4):
  for x in R5:
   ln=x+5*y;yp,off=(2*x+3*y)%5,Rh[ln]
   for z in U:
    if ln>=17 or(x==1 and y==3 and z>=56):r=(yp<<6)+((z+off)&63);d0p[x][z].append((r,y));rcp[r].append((y,x,z))
 cpr=[(d0p[x][z][0][0],d0p[x][z][1][0],d0p[x][z][0][1]-3,d0p[x][z][1][1]-3,x+15,x+20,z)for x in R5 for z in U if len(d0p[x][z])==2];dpr={((x<<6)+z):(d0p[x][z][0][0],d0p[x][z][1][0])for x in R5 for z in U if len(d0p[x][z])==2};dr_=[Rh[6*x]for x in R5];pok_=[[(p//5!=q//5)and bool((set(co_[1<<(p%5)])&set(co_[1<<(q%5)]))-{0})for q in H]for p in H]
 de=[(x,a,b,Pd[x+5*a],Pd[x+5*b],Rh[x+5*a],Rh[x+5*b],(Rh[x+5*b]-Rh[x+5*a])&63)for x in R5 for y1 in R5 for y2 in Z(y1+1,5)for a,b in((y1,y2),(y2,y1))];nde=len(de);adj,pred,adr=[[]for _ in Z(nde)],[[]for _ in Z(nde)],[[[]for _ in U]for _ in Z(nde)]
 for i in Z(nde):
  for j in Z(nde):
   if(i>>1)!=(j>>1)and pok_[de[i][4]][de[j][3]]:adj[i].append(j);pred[j].append(i);adr[i][de[j][7]].append(j)
 def vlw(n0,n1,n2,n3,ac_):
  w4=0
  while ac_:
   z=ctz(ac_);ac_&=ac_-1;w=VL[((n0>>z)&1)|(((n1>>z)&1)<<1)|(((n2>>z)&1)<<2)|(((n3>>z)&1)<<3)|16]
   if w<0 or w4+w>4:return-1
   w4+=w
  return w4
 snc,bsc=set(),[]
 for e1 in Z(nde):
  n2_,bz0,bz1,yp1=(-de[e1][7])&63,de[e1][5],de[e1][6],de[e1][3]//5
  for e2 in adr[e1][n2_]:
   if e1>=(e2^1):continue
   yp2=de[e2][4]//5;s12=(yp1==yp2)
   for e0 in pred[e1]:
    if(e0>>1)==(e2>>1):continue
    yp0=de[e0][4]//5;s012=s12 or(yp0==yp2);bz4=(bz0-de[e0][7])&63
    for e3 in adj[e2]:
     if(e3>>1)in(e0>>1,e1>>1):continue
     yp3=de[e3][3]//5
     if not s012 and yp3!=yp1 and yp3!=yp0:continue
     for e4 in adr[e3][(-(de[e0][7]+de[e3][7]))&63]:
      if(e4>>1)in(e0>>1,e1>>1,e2>>1)or not pok_[de[e4][4]][de[e0][3]]:continue
      ku=tuple(sorted((e0>>1,e1>>1,e2>>1,e3>>1,e4>>1)))
      if ku in snc:continue
      es,bzs,bm3=(e0,e1,e2,e3,e4),(bz0,bz1,bz0,(bz0+de[e3][7])&63,bz4),{}
      for t in R5:
       for p in(de[es[t]][4],de[es[(t+1)%5]][3]):bm3[(p//5,bzs[t])]=bm3.get((p//5,bzs[t]),0)^(1<<(p%5))
      rows=[(y,z,mm)for(y,z),mm in bm3.items()if mm]
      if sum(bc(mm)for _,_,mm in rows)!=10:continue
      w3=sum(cw_[mm]for _,_,mm in rows)
      if w3>19:continue
      snc.add(ku);nr,opts=len(rows),[]
      for y,z,mm in rows:
       ro=[]
       for o in co_[mm]:
        b4=[0]*5
        for x in R5:
         if(o>>x)&1:
          xp,xm=(x+1)%5,(x+4)%5;b4[xp]^=1<<((z+dr_[xp])&63);b4[xm]^=1<<((z+1+dr_[xm])&63)
          if x==y:b4[x]^=1<<((z+dr_[x])&63)
        ro.append(tuple(b4))
       opts.append(ro)
      suf=[[0]*5 for _ in Z(nr+1)]
      for i in Z(nr-1,-1,-1):
       for b4 in opts[i]:
        for x in R5:suf[i][x]|=b4[x]
       for x in R5:suf[i][x]|=suf[i+1][x]
      def dfs(chk0):
       res,stk=(False if chk0 else 0),[(0,0,0,0,0,0)]
       while stk:
        sp,s0,s1,s2,s3,s4=stk.pop()
        if sp==nr:
         if chk0:
          if not(s0|s1|s2|s3|s4):return True
         elif not((s0|s1|s2|s3)&~s4):
          w4=vlw(s0,s1,s2,s3,s4)
          if w4>=0:res+=16>>w4
         continue
        sf=suf[sp+1];ch=sf[0]|sf[1]|sf[2]|sf[3]|sf[4]
        for b0,b1,b2,b3,b4 in opts[sp]:
         n0,n1,n2,n3,n4=s0^b0,s1^b1,s2^b2,s3^b3,s4^b4
         if chk0:
          if not((n0&~sf[0])|(n1&~sf[1])|(n2&~sf[2])|(n3&~sf[3])|(n4&~sf[4])):stk.append((sp+1,n0,n1,n2,n3,n4))
         elif not(((n0|n1|n2|n3)&~n4)&~ch)and vlw(n0,n1,n2,n3,n4&~ch)>=0:stk.append((sp+1,n0,n1,n2,n3,n4))
       return res
      if not dfs(True):continue
      psc=dfs(False)
      if psc:
       rm=min(R5,key=lambda i:es[i]);cc=(psc<<(20-w3),w3,tuple(es[(rm+i)%5]for i in R5))
       if len(bsc)<16 or cc[0]>bsc[-1][0]:bsc=sorted(bsc+[cc],key=lambda c:-c[0])[:16]
 bz=(0,10,21,32,42,53)
 def ehf(off,wo,ko):
  res=[(0,0,())]
  for s,lim in J((5,7,9,11,13)):res=[(w+wo[off+s][a],k^ko[off+s][a],tup+(a,))for w,k,tup in res for a in Z(9)if w+wo[off+s][a]<=lim]
  return res
 win=None
 for rank,(_,w3,es)in J(bsc):
  az=[0]*5
  for t in Z(1,5):az[t]=(az[t-1]+de[es[t-1]][6]-de[es[t]][5])&63
  pts=[p for t in R5 for p in((de[es[t]][0],de[es[t]][1],az[t]),(de[es[t]][0],de[es[t]][2],az[t]))];wo,ko,d2o,xb=[[0]*9 for _ in Z(10)],[[0]*9 for _ in Z(10)],[[[0]*5 for _ in Z(9)]for _ in Z(10)],[[[]for _ in Z(9)]for _ in Z(10)]
  for i,(px,py,pz)in J(pts):
   for k in Z(9):
    din=pr_[1<<px][k];wo[i][k]=cw_[din];c2,d2=[0]*5,[0]*5
    for bx in R5:
     if(din>>bx)&1:bp=bx+5*py;ax,ay=Px1[bp],Py1[bp];azi=(pz-Rh[ax+5*ay])&63;col=(ax<<6)+azi;xb[i][k].append((ax+5*ay,azi));ix(c2,tv_[col]);ix(d2,dc_[col])
    d2o[i][k]=d2;ko[i][k]=sum(((((c2[0]>>z)&1)|(((c2[1]>>z)&1)<<1)|(((c2[2]>>z)&1)<<2)|(((c2[3]>>z)&1)<<3)|(((c2[4]>>z)&1)<<4))<<(5*s))for s,z in J(bz))
  tbl={}
  for w,key,tup in ehf(0,wo,ko):tbl.setdefault(key,[]).append((w,tup))
  bw1,bks,cb3,ca2=999,None,None,None
  for w,key,rtup in ehf(5,wo,ko):
   for lw,ltup in tbl.get(key,()):
    if lw+w>24:continue
    ks=ltup+rtup;d=[0]*5
    for i in Z(10):ix(d,d2o[i][ks[i]])
    if(d[0]|d[1]|d[2]|d[3]|d[4]).bit_count()>13:continue
    X=[0]*25
    for i in Z(10):
     for ln,azi in xb[i][ks[i]]:X[ln]^=1<<azi
    a2=[X[x+5*y]^d[x]for y in R5 for x in R5];m1=sum(mw_[r5(a2,y,z)]for y in R5 for z in U if r5(a2,y,z))
    if m1<bw1:
     bw1,bks,ca2=m1,ks,a2;a3=[0]*25
     for px,py,pz in pts:a3[px+5*py]|=1<<pz
     cb3=aL(a3)
  if bw1<=128:win=(rank,w3,es,pts,bks,bw1,cb3,ca2);break
 rank,w3,es,pts,ks,bw1,cb3,ca2=win;acs=[[r5(ca2,y,z)for z in U]for y in R5];eqs,ea2,el=[],[],[]
 for i,(x3,y3,z3)in J(pts):
  for m5,rv in cq_[pr_[1<<x3][ks[i]]][1<<x3]:
   eqs.append((y3,z3,m5,rv));a2m=[0]*25
   for bx in R5:
    if(m5>>bx)&1:bpL(a2m,bx,y3,z3)
   ea2.append(a2m);el.append([l for l in H if a2m[l]])
 ar=[]
 for y in R5:
  for z in U:
   mm=acs[y][z]
   if not mm:continue
   cds=[d for d in pr_[mm]if cw_[d]==mw_[mm]];lvs,r1s_=[],[]
   for d in cds:
    dst,dout=[0]*25,[0]*5
    for bx in R5:
     if(d>>bx)&1:ax,ay,azi=Px[bx][y],bx,(z+Pf[bx][y])&63;dst[ax+5*ay]^=1<<azi;ix(dout,dc_[(ax<<6)+azi])
    for yy in R5:
     for t in R5:dst[t+5*yy]^=dout[t]
    lvs.append(dst);r1s_.append([((Px[ctz(m5)][y]<<6)+((z+Pf[ctz(m5)][y])&63),ctz(m5))for m5,_ in cq_[d][mm]if bc(m5)==1])
   ar.append((y,z,mm,cds,lvs,r1s_))
 hp2=[(h1,h2)for h1 in Z(1,32)for h2 in Z(h1+1,32)if(h1^h2)>h2];s1_,s2_=[0]*32,[0]*32
 for mm in Z(1,32):
  def iln(v0):return all(not par(C5_[a]^C5_[b]^C5_[a^b]^C5_[0],mm)for a in v0 for b in v0)
  for h in Z(1,32):
   if iln([u for u in T if not par(u,h)]):s1_[mm]|=1<<h
  for pi,(h1,h2)in J(hp2):
   if iln([u for u in T if not(par(u,h1)or par(u,h2))]):s2_[mm]|=1<<pi
 prq,erq=[],[[]for _ in Z(24)]
 for y in R5:
  for z in U:
   if acs[y][z]:continue
   er=[(e,mm)for e in Z(24)if(mm:=r5(ea2[e],y,z))]
   if er:
    rid=len(prq);prq.append((y,z,er))
    for e,mm in er:erq[e].append((rid,mm))
 FH1,FH2=(1<<32)-1,(1<<len(hp2))-1;curb,bm9,tps=[(0,0)],0,{}
 for m in Z(1,13):
  nb=[]
  for bm,bcod in curb:
   bh1,bh2,bcr,tbm={},{},{},bm
   while tbm:
    e=ctz(tbm);tbm&=tbm-1
    for r,rm in erq[e]:nh1=bh1.get(r,FH1)&s1_[rm];bh1[r]=nh1;nh2=bh2.get(r,FH2)&s2_[rm];bh2[r]=nh2;bcr[r]=1 if nh1 else(2 if nh2 else 3)
   rem=(~bm)&0xFFFFFF
   while rem:
    e=ctz(rem);rem&=rem-1;tot=bcod
    for r,rm in erq[e]:nh1=bh1.get(r,FH1)&s1_[rm];tot+=(1 if nh1 else(2 if(bh2.get(r,FH2)&s2_[rm])else 3))-bcr.get(r,0)
    nb.append((tot,bm|(1<<e)))
  nb.sort(key=lambda x:x[0]);sm,nx=set(),[]
  for c,mk in nb:
   if mk not in sm:
    sm.add(mk);nx.append((mk,c))
    if len(nx)==16:break
  curb=nx
  if m==9:bm9=curb[0][0]
  if m in(10,11,12):tps[m]=list(curb)
 ef=[e for e in Z(24)if(bm9>>e)&1];er=[e for e in Z(24)if not((bm9>>e)&1)];ec=[x for m in(10,11,12)for x in([[e for e in Z(24)if((mk^bm9)>>e)&1]for mk,_ in tps[m]if(mk&bm9)==bm9][:2])]
 def prw(elst):
  es_,res=set(elst),[]
  for y,z,er_ in prq:
   h1,h2,any_e=FH1,FH2,False
   for e,mm in er_:
    if e in es_:any_e=True;h1&=s1_[mm];h2&=s2_[mm]
   if any_e:h1l=[h for h in Z(1,32)if(h1>>h)&1];res.append((y,z,h1l,[]if h1l else[hp2[i]for i in Z(len(hp2))if(h2>>i)&1]))
  return res
 Cb=[sum(1<<(((x+5*y)<<6)+z)for y in F_ if(x+5*y)<16 or(x+5*y==16 and z<56))for x in R5 for z in U]
 def _bmb(bx,by,bz):ax,az=Px[bx][by],(bz+Pf[bx][by])&63;ln=ax+5*bx;return Cb[(((ax+4)%5)<<6)+az]^Cb[(((ax+1)%5)<<6)+((az-1)&63)]^(1<<((ln<<6)+az)if ln<16 or ln==16 and az<56 else 0)
 Bb_=[[[_bmb(bx,by,bz)for bz in U]for by in R5]for bx in R5]
 return NS(ic_=ic_,rank=rank,w3=w3,es=es,mw_=bw1,nc=len(bsc),bm9=bm9,cod=51,ne=len(ec),cb3=cb3,acts=acs,eqs=eqs,ea2=ea2,el=el,ar=ar,ef=ef,er=er,e2r={e:ri for ri,e in J(er)},ec=ec,fr=prw(ef),xr=[prw(x)for x in ec],cq_=cq_,cw_=cw_,alw=alw,bbt=bbt,af_=af_,h1_=h1_,pok=pok,wk_=wk_,wf_=wf_,kf_=kf_,cp=cpr,dp=dpr,rc=rcp,lt4=lt4(),nw64=nwy(64),cmb=Cb,bmb=Bb_,)
def se2e(sd,P,rf=None):
 s32,tw,CL=bytes.fromhex(sd),[6488156],Cw-Ir
 def ov(x):return tw[0]+x>CL
 LM64,rnw64,L64,chi64=P.nw64;m1s=[UP("<96Q",S2(s32+bytes([k])).digest(768))for k in F_];tw[0]+=6*12600+48*6420;top=[]
 for b64 in Z(3):
  c0=c1=0;m64=[]
  for s in U:i=64*b64+s;v0,v1=m1s[i&3][2*(i>>2)],m1s[i&3][2*(i>>2)+1];c0|=v0<<(64*s);c1|=v1<<(64*s);m64.append((v0,v1))
  st=[c0,c1]+[0]*23
  for rd in R5:st=chi64(L64(st),rd)
  for s in U:
   sh=64*s;o=[(st[l]>>sh)&M64 for l in Z(16,25)];dec=200-(((~(o[1]^o[6])&M64)|r64(~(o[3]^o[8])&M64,14)).bit_count()+(~(o[2]^o[7])&M64).bit_count()+((~((0x86^(o[0]>>56))^(o[5]>>56)))&255).bit_count())
   if len(top)<8 or dec>top[-1][0]:top=sorted(top+[(dec,[m64[s][0],m64[s][1]]+[0]*23,[(st[l]>>sh)&M64 for l in H])],key=lambda t:-t[0])[:8]
 cb,cp=S2(s32+b"\x04").digest(65536),[0];tw[0]+=6600
 def nu8():
  p=cp[0];cp[0]=p+1
  if p and(p%136)==0:tw[0]+=6600
  return cb[p]
 def rmd(n):
  r=nu8()&15
  while r>=n:r-=n
  return r
 ar,na=P.ar,len(P.ar);bA,vr=[0]*25,[]
 for i,(_,_,_,cds,lvs,_)in J(ar):
  if len(cds)<=1:ix(bA,lvs[0])
  else:vr.append(i)
 def ecp(A1,cdf,rb_=None):
  b0=b1=0
  for i,(r0,r1,x0,x1,_,_,_)in J(P.cp):
   d0,d1,cd=r5(A1,r0>>6,r0&63),r5(A1,r1>>6,r1&63),cdf[i];m0,m1=P.pok[0][d0][x0],P.pok[0][d1][x1]
   if cd:m1=((m1&5)<<1)|((m1&10)>>1)
   if not(m0&m1):
    b0+=1
    if rb_ is None:return b0,b1
    continue
   q0,q1=P.pok[1][d0][x0],P.pok[1][d1][x1]
   if cd:q1=((q1&5)<<1)|((q1&10)>>1)
   if q0&q1:continue
   b1+=1
   if rb_ is not None:
    if m0&q1:rb_[r0]=0
    elif q0&m1:rb_[r1]=0
    else:rb_[r0]=rb_[r1]=0
  return b0,b1
 def sA(A1,tc,cdf):
  nz=w3=0
  for y in R5:a0,a1,a2,a3,a4=A1[5*y:5*y+5];nz+=(a0|a1|a2|a3|a4).bit_count();w3+=((a0|a1)&(a1|a2)&(a2|a3)&(a3|a4)&(a4|a0)).bit_count()
  if 320-nz>28:return None
  b0,b1=ecp(A1,cdf)
  if b0>0:return None
  cols={}
  for i in Z(na):
   for col,ay in ar[i][5][tc[i]]:cols.setdefault(col,[]).append(ay)
  dr1=sum(1 for col,ays in cols.items()if len(ays)>=2 and sum(1 for ay in ays if(d:=r5(A1,ay,col&63))and not P.h1_[d][col>>6])>=2);return(nz<<1)+w3+6*b1+(dr1<<10)
 def ssol(A1,C1,pad,rb_,cnf):
  D0=[[(64*x+z)<<1 for z in U]for x in R5];C0=[[(320+64*x+z)<<1 for z in U]for x in R5];nv=640;B0=[[[0]*64 for _ in R5]for _ in R5]
  for y in R5:
   for x in R5:
    ln=x+5*y;xp,yp,off=y,(2*x+3*y)%5,Rh[ln]
    for z in U:
     zp=(z+off)&63
     if ln>=17 or(x==1 and y==3 and z>=56):B0[xp][yp][zp]=D0[x][z]
     else:B0[xp][yp][zp]=nv<<1;nv+=1
  Dm=[[Ln]*64 for _ in R5]
  for x in R5:
   for z in U:
    if x>=2 or(x==1 and z>=56):Dm[x][z]=nv<<1;nv+=1
  cb3,cb4=[[Ln]*64 for _ in R5],[[Ln]*64 for _ in R5]
  for r in Z(320):
   for y,x,z in P.rc[r]:
    if Dm[x][z]!=Ln:ln=x+5*y;(cb3 if y==3 else cb4)[r>>6][r&63]=Dm[x][z]^(((C1[ln-17]>>z)&1)if ln>=17 else((pad>>(z-56))&1))
  fz,fo=[0]*5,[0]*5
  for r in Z(320):
   do=r5(A1,r>>6,r&63)
   for xp,dx,dz in P.rc[r]:
    bm=P.bbt[do][xp]
    if bm==1:fz[dx]|=1<<dz
    elif bm==2:fo[dx]|=1<<dz
  br_,iu=[],[]
  for r in Z(320):
   y,z=r>>6,r&63;do=r5(A1,y,z);ls=[B0[x][y][z]for x in R5]+[cb3[y][z],cb4[y][z]]
   if do==0:
    br_.append(None)
    for x in R5:
     if ls[x]<Ln:iu.append(ls[x]^1)
   else:
    ban,fkm=rb_[r],M7
    for xp,dx,dz in P.rc[r]:
     if(fz[dx]>>dz)&1:fkm&=BM[xp][1]
     if(fo[dx]>>dz)&1:fkm&=BM[xp][2]
    if ban and not(P.alw[1][do]&fkm):ban=0
    am,nf=P.alw[ban][do],cnf[r]
    if nf:
     fm=0xFFFFFFFF
     for ax in R5:
      if(nf>>ax)&1:fm&=P.af_[do][ax]
     f128=fm|(fm<<32)|(fm<<64)|(fm<<96)
     if am&f128&fkm:am&=f128
     elif ban and(P.alw[0][do]&f128&fkm):am=P.alw[0][do]&f128
    for i,mk,sh in((5,BM[5][1],32),(6,M64,64)):
     if ls[i]==Ln:am=(am|(am>>sh))&mk;am|=am<<sh
    br_.append([am,ls])
  for _ in(0,1):
   dg=[0]*nv
   for br in br_:
    if br is None:continue
    am,ls=br
    for i,mk,sh in((6,M64,64),(5,BM[5][1],32)):
     if ls[i]!=Ln and(am&mk)==((am>>sh)&mk):ls[i]=Ln
     if ls[i]!=Ln:dg[ls[i]>>1]+=1
   for br in br_:
    if br is None:continue
    for i,mk,sh in((5,BM[5][1],32),(6,M64,64)):
     if br[1][i]!=Ln and dg[br[1][i]>>1]==1:am=(br[0]|(br[0]>>sh))&mk;br[0]=am|(am<<sh);br[1][i]=Ln
  for br in br_:
   if br is not None:br.append([i for i in R7 if br[1][i]!=Ln])
  vf,lv_,tp,rk,ra_=[0]*nv,[0]*nv,[0]*nv,[0]*nv,[0]*nv;tr,tl,qh,dl,cf_,lc_,ws=[],[],[0],[0],[None],[],[[]for _ in Z(2*nv)]
  def lv(l):f=vf[l>>1]&3;return((f-1)^(l&1))if f else-1
  def eq_(l,k,i):
   v,val=l>>1,(l&1)^1;f=vf[v]&3
   if f:return(f-1)==val
   vf[v]=(vf[v]&~7)|(val+1)|(val<<2);lv_[v]=dl[0];tp[v]=len(tr);rk[v]=k;ra_[v]=i;tr.append(l);return True
  def bu(am,ac,vs,dr=-1):
   tw[0]+=134;m=am
   for i in ac:
    if i!=dr and vs[i]>=0:m&=BM[i][vs[i]+1]
   return m==0
  def pb(rid):
   br=br_[rid]
   if br is None:return True
   am,ls,ac=br;m=am;vs=[-1]*7
   for i in ac:
    v=lv(ls[i]);vs[i]=v
    if v>=0:m&=BM[i][v+1]
   if not m:
    for i in ac:
     if vs[i]>=0 and bu(am,ac,vs,i):vs[i]=-1
    cf_[0]=[ls[i]^vs[i]for i in ac if vs[i]>=0];return False
   for i in ac:
    if vs[i]<0:
     if not(m&BM[i][2]):eq_(ls[i]^1,3,rid)
     elif not(m&BM[i][1]):eq_(ls[i],3,rid)
   return True
  tw[0]+=320000
  for u in iu:
   if not eq_(u,0,0):return None
  tw[0]+=50000
  for r in Z(320):
   if not pb(r):return None
  tw[0]+=110000;x3,x5,xw,dg=[],[],[[]for _ in Z(nv)],[0]*nv
  def ax_(g,lst,off):
   for v in g:dg[v]+=1
   wp=0
   for k in Z(len(g)):
    if wp<2 and not(vf[g[k]]&3):g[wp],g[k]=g[k],g[wp];wp+=1
   gid=off+len(lst);lst.append(g);xw[g[0]].append((gid,0));xw[g[1]].append((gid,1))
  for x in R5:
   for z in U:ax_([C0[(x+4)%5][z]>>1,C0[(x+1)%5][(z-1)&63]>>1,D0[x][z]>>1],x3,0);ax_([C0[x][z]>>1]+[B0[y][(2*x+3*y)%5][(z+Rh[x+5*y])&63]>>1 for y in Z(3)]+[(D0[x][z]if(x>=2 or(x==1 and z>=56))else B0[3][(2*x+9)%5][(z+Rh[x+15])&63])>>1],x5,320)
  go=[[]for _ in Z(nv)]
  for r,br in J(br_):
   if br is not None:
    for i in br[2]:v=br[1][i]>>1;dg[v]+=1;go[v].append(r)
  def prp():
   while qh[0]<len(tr):
    if ov(25000):return-1
    tw[0]+=118;l=tr[qh[0]];qh[0]+=1;v,fl=l>>1,l^1;wl,i=ws[fl],0
    while i<len(wl):
     if ov(25000):return-1
     tw[0]+=104;cid=wl[i];ls=lc_[cid];sl=1 if ls[1]==fl else 0;oth=ls[sl^1]
     if lv(oth)==1:i+=1;continue
     for k in Z(2,len(ls)):
      if lv(ls[k])!=0:nl=ls[k];ls[k]=fl;ls[sl]=nl;wl[i]=wl[-1];wl.pop();ws[nl].append(cid);break
     else:
      i+=1
      if not eq_(oth,4,cid):cf_[0]=list(ls[:32]);return 0
    wl,i=xw[v],0
    while i<len(wl):
     gid,sl=wl[i];g=x3[gid]if gid<320 else x5[gid-320];tw[0]+=102 if gid<320 else 134
     for k in Z(2,len(g)):
      vk=g[k]
      if not(vf[vk]&3):g[sl],g[k]=vk,g[sl];wl[i]=wl[-1];wl.pop();xw[vk].append((gid,sl));break
     else:
      i+=1;vo=g[sl^1];fo=vf[vo]&3;p=0
      for k in Z(len(g)):
       if k!=(sl^1):p^=(vf[g[k]]&3)-1
      if not fo:eq_((vo<<1)|(p^1),1 if gid<320 else 2,gid if gid<320 else gid-320)
      elif(p^(fo-1))&1:cf_[0]=[(u<<1)|((vf[u]&3)-1)for u in g];return 0
    for rid in go[v]:
     if ov(25000):return-1
     tw[0]+=320
     if not pb(rid):return 0
   return 1
  if prp()<=0 or ov(165000):return None
  tw[0]+=165000;ac_,hp,an,ab,ai_=[0]*nv,[],0,0,[256]
  for v in Z(nv):
   if dg[v]and not(vf[v]&3):
    if not an:ab=nu8();j=ab&15;an=1
    else:j=ab>>4;an=0
    pr=0
    if v<320 and v in P.dp:
     r0,r1=P.dp[v];b0,b1=br_[r0],br_[r1];pr=max(16384,24000-(((b0[0].bit_count()if b0 else 1)+(b1[0].bit_count()if b1 else 1))<<4))
    elif 640<=v<1720:pr=2048
    ac_[v]=(dg[v]<<2)+pr+j;hp.append((-ac_[v],v))
  hq.heapify(hp)
  def bt(tlv):
   if dl[0]<=tlv:return
   lim=tl[tlv];del tl[tlv:]
   while len(tr)>lim:v=tr.pop()>>1;vf[v]&=~3;hq.heappush(hp,(-ac_[v],v));tw[0]+=40
   qh[0]=lim;dl[0]=tlv
  def bmp(v):
   ac_[v]+=ai_[0]
   if ac_[v]>60000:
    for i in Z(nv):ac_[i]>>=4
    ai_[0]=max(1,ai_[0]>>4)
   hq.heappush(hp,(-ac_[v],v))
  def rs_(pl):
   v=pl>>1;k,i=rk[v],ra_[v]
   if k in(1,2):return[(u<<1)|((vf[u]&3)-1)for u in(x3[i]if k==1 else x5[i])if u!=v]
   if k==4:return[x for x in lc_[i]if(x>>1)!=v]
   if k==3:
    am,ls,ac=br_[i];pp=tp[v];vs=[-1]*7;bi=-1
    for j in ac:
     u=ls[j]>>1
     if u==v:bi=j;vs[j]=lv(ls[j])^1
     elif(vv:=lv(ls[j]))>=0 and tp[u]<pp:vs[j]=vv
    for j in ac:
     if j!=bi and vs[j]>=0 and bu(am,ac,vs,j):vs[j]=-1
    return[ls[j]^vs[j]for j in ac if j!=bi and vs[j]>=0]
   return[]
  def srn(mc):
   pr=prp()
   if pr<=0:return pr
   cf=0
   while cf<mc:
    if ov(25000):return-2
    pr=prp()
    if pr<0:return-2
    if pr==0:
     cf+=1
     if dl[0]==0:return 0
     clv,cnt,lc,sn=dl[0],[0],[0],set()
     def al(ls):
      for l in ls:
       vv=l>>1
       if lv_[vv]==0 or vv in sn:continue
       sn.add(vv);tw[0]+=160;bmp(vv)
       if lv_[vv]==clv:cnt[0]+=1
       else:lc.append(l)
     al(cf_[0]);idx,pl=len(tr)-1,0
     while cnt[0]>0:
      while idx>=0 and(tr[idx]>>1)not in sn:idx-=1;tw[0]+=20
      if idx<0:break
      pl=tr[idx];idx-=1;sn.remove(pl>>1);cnt[0]-=1
      if cnt[0]==0:break
      al(rs_(pl))
     lc[0]=pl^1;b=0;tw[0]+=620
     if len(lc)>1:bi=max(Z(1,len(lc)),key=lambda i:lv_[lc[i]>>1]);lc[1],lc[bi]=lc[bi],lc[1];b=lv_[lc[1]>>1]
     bt(b)
     if len(lc)==1:eq_(lc[0],0,0)
     else:cid=len(lc_);lc_.append(lc);ws[lc[0]].append(cid);ws[lc[1]].append(cid);eq_(lc[0],4,cid)
     ai_[0]+=(ai_[0]>>4)+1
    else:
     dv=-1
     while hp:
      _,v=hq.heappop(hp)
      if not(vf[v]&3):dv=v;break
     if dv<0:return 1
     tl.append(len(tr));dl[0]+=1;ph=0 if(dv<320 or(640<=dv<1720))else((vf[dv]>>2)&1)
     if(nu8()&63)==0:ph^=1
     eq_((dv<<1)|(ph^1),0,0)
   return-1
  return(B0,D0,lv,lv_,bt,eq_,bmp,lc_,ws,srn)if srn(50)==1 else None
 def exv(DM,A1,B1d,C1,pad,cnf):
  M0=[0]*16+[pad<<56]+list(C1);B0,Bm=aL(DM),aL(M0);tw[0]+=180000
  if ov(2200000):return 0,None
  piv,prc={},{}
  for y in R5:
   for z in U:
    d=r5(B0,y,z)
    if not d:continue
    for m5,rr in P.cq_[d][r5(A1,y,z)]:
     row=0
     for bx in R5:
      if(m5>>bx)&1:rr^=(Bm[bx+5*y]>>z)&1;row^=P.bmb[bx][y][z]
     ok,cm=grh(piv,row|((rr&1)<<1080),Mk,1<<((y<<6)+z),prc)
     if not ok:
      rs=[]
      while cm and len(rs)<16:ri=ctz(cm);cm&=cm-1;rs.append(ri)
      tw[0]+=1405000;return-1,rs
  tw[0]+=1980000;grr(piv);fc=[c for c in Z(1080)if c not in piv];dk=min(319,len(fc))
  if dk<170:return 0,None
  fc=fc[:dk]
  for p,pv in piv.items():
   if pv>>1080:M0[p>>6]^=1<<(p&63)
  VT=[0]*1080
  for bi,c in J(fc):VT[c]=1<<bi
  for p,pv in piv.items():VT[p]=xs(VT,pv&Mk&~(1<<p))
  cv=[xs(VT,P.cmb[i])for i in Z(320)]
  def b0v(bx,by,bz):ax,ay=Px[bx][by],bx;az=(bz+Pf[bx][by])&63;ln=ax+5*ay;v=cv[(((ax+4)%5)<<6)+az]^cv[(((ax+1)%5)<<6)+((az-1)&63)];return(v^VT[(ln<<6)+az])if(ln<16 or(ln==16 and az<56))else v
  Bc,wp=aL(M0),{}
  if ov(2200000):return 0,None
  for ps in(0,1):
   for y in R5:
    for z in U:
     d=r5(B0,y,z)
     if ps==0 and d==0:
      nf=cnf[(y<<6)+z];bc=r5(Bc,y,z)if nf else 0;rd=[grd(wp,b0v(x,y,z))for x in R5];br,ba=0,99
      for rt,ms in J(K10):
       if nf and(P.kf_[rt][par(bc,ms[0])|(par(bc,ms[1])<<1)|(par(bc,ms[2])<<2)]&nf)!=nf:continue
       ad=gin(wp,[xs(rd,m5)for m5 in ms],ba)
       if ad<ba:
        ba,br=ad,rt
        if ad==0:break
      for m5 in K10[br]:gad(wp,xs(rd,m5))
     elif ps==1 and P.cw_[d]==2:
      nf=cnf[(y<<6)+z];do=r5(A1,y,z)if nf else 0;bc=r5(Bc,y,z)if nf else 0;rd=[grd(wp,b0v(x,y,z))for x in R5];ff,bk,bs=False,None,False
      for ki,m5 in J(P.wk_[d]):
       sf=(not nf)or((P.wf_[d][do][ki][par(bc,m5)]&nf)==nf);kr=xs(rd,m5)
       if sf and not grd(wp,kr):ff=True;break
       if bk is None or(sf and not bs):bk,bs=kr,sf
      if not ff and bk is not None:gad(wp,bk)
  tw[0]+=1160000;dv0=dk-len(wp)
  if dv0<170 or ov(1200000):return 0,None
  grr(wp);VM=[[0]*17 for _ in Z(dk)]
  for mb in Z(1080):
   m,ln,bit=VT[mb],mb>>6,1<<(mb&63)
   while m:bi=ctz(m);m&=m-1;VM[bi][ln]|=bit
  VF=rv_(wp,dk,VM);tw[0]+=980000;cx_=sorted(wp)[:128];r1_=[(y,z,m5,rr)for y in R5 for z in U if P.acts[y][z]for m5,rr in P.cq_[r5(B1d,y,z)][P.acts[y][z]]];cM,rk_,lc_=list(M0),False,[]
  def cmk(cm):
   mk=[0]*25
   while cm:
    ei=ctz(cm);cm&=cm-1;y,z,m5,_=r1_[ei]
    for x in R5:
     if(m5>>x)&1:mk[x+5*y]^=1<<z
   return mk
  def r1l(vecs,sub=None):
   out=[]
   for i0 in Z(0,len(vecs),64):
    lm=min(64,len(vecs)-i0);st=[sum((cM[l]^vecs[i0+k][l])<<(64*k)for k in Z(lm))for l in Z(17)]+[sum(cM[l]<<(64*k)for k in Z(lm))for l in Z(17,25)];aw=chi64(L64(st),0)
    if sub is not None:
     for l in H:aw[l]^=sum(sub[l]<<(64*k)for k in Z(lm))
    bw=L64(aw)
    for k in Z(lm):sh=64*k;out.append([(bw[l]>>sh)&M64 for l in H])
   return out
  for resc in(0,1):
   if ov(1300000):return 0,None
   Ab=kcp(cM,1);Bb=aL(Ab);Bs=r1l(VF,Ab);tw[0]+=((dv0+3)//4)*1500;p1,pc1,cn_,lyz,cb1,Md={},{},[],None,None,(1<<dv0)-1
   for ei,(y,z,m5,rr)in J(r1_):
    by=5*y
    if(y,z)!=lyz:lyz=(y,z);cb1=[sum(1<<bi for bi in Z(dv0)if(Bs[bi][x+by]>>z)&1)for x in R5]
    ok,cm=grh(p1,xs(cb1,m5)|(((rr^par(r5(Bb,y,z),m5))&1)<<dv0),Md,1<<ei,pc1)
    if not ok:cn_.append(cm)
   tw[0]+=470000;lc_=cn_[:16]
   if not cn_:rk_=True;break
   if resc==1 or not cx_:break
   cms=[cmk(cm)for cm in lc_];nc=len(cms);bc1=r1l([VM[ci]for ci in cx_]);tw[0]+=((len(cx_)+3)//4)*(1500+(nc<<8));sp,sr={},{}
   for k,bk in J(bc1):grh(sp,sum(1<<ci for ci in Z(nc)if sum(((bk[l]^Bb[l])&cms[ci][l]).bit_count()for l in H)&1),(1<<nc)-1,1<<k,sr)
   rm,ch=(1<<nc)-1,0
   while rm:
    p=ctz(rm)
    if p in sp:rm^=sp[p];ch^=sr[p]
    else:break
   if rm==0 and ch:
    while ch:k=ctz(ch);ch&=ch-1;ix(cM,VM[cx_[k]])
   else:break
  if not rk_:
   br_=None
   for cm in lc_:
    mk,am=cmk(cm),[0]*25
    for by in R5:
     for bx in R5:
      mm=mk[bx+5*by]
      while mm:bz=ctz(mm);mm&=mm-1;bpL(am,bx,by,bz)
    rs=[(y<<6)+z for y in R5 for z in U if r5(am,y,z)]
    if rs and(br_ is None or len(rs)<len(br_)):br_=rs[:16]
   tw[0]+=55000;return-1,br_
  nin=dv0-len(p1)
  if nin<68:tw[0]+=10000;return nin,None
  grr(p1);V0=list(cM)
  for p,pv in p1.items():
   if pv>>dv0:ix(V0,VF[p])
  Vb,Vd=rv_(p1,dv0,VF,128),rv_(p1,dv0,Bs,128);tw[0]+=350000;return len(Vb),(V0,DM,Vb,Vd)
 got,umi=None,0
 for att in Z(80):
  if got is not None or ov(2600000):break
  mi=(att>>1)&7;M1,St1=top[mi][1],top[mi][2];C1=St1[17:25];pad=0x86^(St1[16]>>56);cdf=[(((pad>>(z-56))&1)if l0==16 else((C1[l0-17]>>z)&1))^((C1[l1-17]>>z)&1)for _,_,_,_,l0,l1,z in P.cp];bgsc,A1,ch=1<<29,None,None
  for _ in Z(16):
   tc,cA=[0]*na,list(bA)
   for i in vr:k=rmd(len(ar[i][3]));tc[i]=k;ix(cA,ar[i][4][k])
   sc=sA(cA,tc,cdf)
   if sc is not None and sc<bgsc:bgsc,A1,ch=sc,cA,tc
  tw[0]+=220000
  if A1 is None:continue
  for i in vr:
   ok,bk,ov_=ch[i],ch[i],ar[i][4][ch[i]]
   for k in Z(len(ar[i][3])):
    if k==ok:continue
    nv=ar[i][4][k];ch[i]=k;sc=sA([A1[l]^ov_[l]^nv[l]for l in H],ch,cdf);ch[i]=ok
    if sc is not None and sc<bgsc:bgsc,bk=sc,k
   if bk!=ok:ix(A1,ov_);ix(A1,ar[i][4][bk]);ch[i]=bk
  tw[0]+=320000;B1d=[0]*25
  for i in Z(na):
   y,z,d=ar[i][0],ar[i][1],ar[i][3][ch[i]]
   for x in R5:
    if(d>>x)&1:B1d[x+5*y]|=1<<z
  cnf,cols,dead=[0]*320,{},False
  for i in Z(na):
   for col,ay in ar[i][5][ch[i]]:cols.setdefault(col,[]).append(ay)
  for col,ays in cols.items():
   if len(ays)<2:continue
   ax,az,sj,mf,nz=col>>6,col&63,0,999,0
   for j,ay in J(ays[:5]):
    do=r5(A1,ay,az);a=P.alw[0][do]if do else 1;nf=((P.af_[do][ax]&((a|(a>>32)|(a>>64)|(a>>96))&0xFFFFFFFF))if do else 1).bit_count()
    if nf==0:nz+=1
    if nf<mf:mf,sj=nf,j
   if nz>=2:dead=True;break
   for j,ay in J(ays[:5]):
    if j!=sj:cnf[(ay<<6)+az]|=1<<ax
  if dead:continue
  rb_=[1]*320;ecp(A1,cdf,rb_);slk=28 if att<16 else(38 if att<32 else 48)
  for r in Z(320):
   if P.rc[r]and(nu8()&127)<slk:rb_[r]=0
  if ov(2200000):break
  sr=ssol(A1,C1,pad,rb_,cnf)
  if sr is None:continue
  Bv,Dv,lv,slvl,bt,eq_,bmp,lc_,ws,srn=sr
  for wr in Z(6):
   if got is not None or ov(6800000):break
   DM=[sum(1<<z for z in Z(56 if ln==16 else 64)if lv(Bv[ln//5][(2*(ln%5)+3*(ln//5))%5][(z+Rh[ln])&63])^lv(Dv[ln%5][z]))for ln in Z(17)]+[0]*8;nin,er=exv(DM,A1,B1d,C1,pad,cnf)
   if nin>=68:
    if ov(850000):break
    kp=pc_(P.fr,er[3],nin);tw[0]+=660000;d0=nin-len(kp)
    if(33 if att<12 else(29 if att<24 else 25))<=d0<=62:got=(er,kp,d0);umi=mi;break
    break
   if nin!=-1 or not er or wr==5:break
   blk,sn=[],set()
   for row in er:
    for x in R5:
     L=Bv[x][row>>6][row&63]
     if L<Ln and slvl[L>>1]>0 and(L>>1)not in sn:sn.add(L>>1);blk.append(L^lv(L))
   if not blk or ov(1000000):break
   if len(blk)==1:
    bt(0)
    if not eq_(blk[0],0,0):break
   else:
    blk.sort(key=lambda l:-slvl[l>>1]);l0,l1=slvl[blk[0]>>1],slvl[blk[1]>>1];cid=len(lc_);lc_.append(blk);ws[blk[0]].append(cid);ws[blk[1]].append(cid)
    for l in blk:bmp(l>>1)
    if l0>l1:bt(l1);eq_(blk[0],4,cid)
    else:bt(l0-1 if l0>0 else 0)
   if srn(10)!=1:break
 if got is None or ov(7100000):return None,tw[0]//C5,0,0
 (V0,Vd0,Vb,Vd),kp,d0=got;M1,St1=top[umi][1],top[umi][2];N=len(Vb)
 l0=next((l for l in Z(17)if Vd0[l]),-1)
 if l0>=0:
  z0=ctz(Vd0[l0]);bp,bc_={},{}
  for k in Z(N):
   r,cc=p64(Vb[k]),1<<k
   while r:
    p=ctz(r)
    if p in bp:r^=bp[p];cc^=bc_[p]
    else:bp[p]=r;bc_[p]=cc;break
  dv,dc,iv=p64(Vd0[:17]),0,True
  while dv:
   p=ctz(dv)
   if p in bp:dv^=bp[p];dc^=bc_[p]
   else:iv=False;break
  if iv and all(not par(pv,dc)for pv in kp.values()):
   if(V0[l0]>>z0)&1:ix(V0,Vd0)
   fl=sum(1<<k for k in Z(N)if(Vb[k][l0]>>z0)&1);gad(kp,fl)
 tw[0]+=220000;d0=N-len(kp)
 if not 11<d0<=62:tw[0]+=120000;return None,tw[0]//C5,0,0
 K0=gnl(kp,N);yo=sorted(kp)[:8];Vbi=[p64(v)for v in Vb];Vdi=[p64(v)for v in Vd];dM=[xs(Vbi,kv)for kv in K0];dBK=[xs(Vdi,kv)for kv in K0];dB1K=[u25(v)for v in dBK];Bv0=aL(kcp(V0,1))
 def ev2(B1):B2=aL(chI(B1,1));return sum(1<<e for e,(y,z,m5,bit)in J(P.eqs)if(bit^(r5(B2,y,z)&m5).bit_count())&1)
 def qcr(A,B,elst):dA=[(A[5*y+(x+1)%5]&B[5*y+(x+2)%5])^(B[5*y+(x+1)%5]&A[5*y+(x+2)%5])for y in R5 for x in R5];return sum(1<<i for i,e in J(elst)if sum((dA[l]&P.ea2[e][l]).bit_count()for l in P.el[e])&1)
 qk=[[0]*d0 for _ in Z(15)]
 for i in Z(d0):
  for j in Z(i+1,d0):
   t=qcr(dB1K[i],dB1K[j],P.er)
   while t:ri=ctz(t);t&=t-1;qk[ri][i]|=1<<j;qk[ri][j]|=1<<i
 r2_=ev2(Bv0);e24=list(Z(24));ny_=len(yo);lK=[ev2([Bv0[l]^dB1K[i][l]for l in H])^r2_ for i in Z(d0)];lO=[ev2([Bv0[l]^Vd[vk][l]for l in H])^r2_ for vk in yo];cok=[[qcr(Vd[vk],dB1K[i],e24)for i in Z(d0)]for vk in yo];qo=[[0]*ny_ for _ in Z(ny_)]
 for a in Z(ny_):
  for b in Z(a+1,ny_):qo[a][b]=qo[b][a]=qcr(Vd[yo[a]],Vd[yo[b]],e24)
 umc=[]
 for ci,ec in J(P.ec):
  um=gnl(pc_(P.xr[ci],dB1K,d0),d0);up,ep={},{}
  def aue(v):
   gad(up,v)
   for e in ec:gad(ep,xs(qk[P.e2r[e]],v))
  for v in um:aue(v)
  while True:
   bv,ba=0,999
   for cv in gnl(dict(ep),d0):
    if not grd(up,cv):continue
    ad=gin(ep,[xs(qk[P.e2r[e]],cv)for e in ec],ba)
    if ad<ba:
     ba,bv=ad,cv
     if ba==0:break
   if not bv:break
   um.append(bv);aue(bv)
  umc.append(um)
 tw[0]+=4300000
 def b32s(ef):return 65 if ef<=11 else(70 if ef==12 else(76 if ef==13 else 82))
 def yw_(np,dup,dwu,ef,db):return 3200+YQ[min(dwu,23)]+dup*(192 if np<=1 else(288 if np==2 else(448 if np==3 else 640)))+36*ef*(db+1)+5*ef*db*(db-1)+40*ef+400+36*(1<<np)+48*dwu
 def ec_(m,k,dw,dyc):er=24-m;dwu=min(dw,22);db=dwu-8;cs=3200+480*k+16*dwu*dwu+36*er*(db+1)+5*er*db*(db-1)+40*er+400+36*(1<<k)+48*dwu+(b32s(er)<<max(5,db));return(cs<<(er-dwu)if dwu<er else cs>>(dwu-er))+(10000000 if dyc<4 else 0)
 def smt(Q,Up):return[sum(1<<b for b in Z(len(Up))if par(xs(Q,Up[a]),Up[b]))for a in Z(len(Up))]
 def rkl(rs,lim):
  pv,rk={},0
  for r in rs:
   rk+=gad(pv,r)
   if rk>=lim:return lim
  return rk
 def dck(d,A):
  bs,iso=[1<<i for i in Z(d)],[]
  while bs:
   pi=pj=-1
   for i in Z(len(bs)):
    ri=xs(A,bs[i])
    for j in Z(i+1,len(bs)):
     if par(ri,bs[j]):pi,pj=i,j;break
    if pi>=0:break
   if pi<0:iso.extend(bs);break
   u,v=bs[pi],bs[pj];iso.append(u);ru,rv=xs(A,u),xs(A,v);bs=[w^(v if par(ru,w)else 0)^(u if par(rv,w)else 0)for i,w in J(bs)if i not in(pi,pj)]
  return iso
 cb3=P.cb3;cb3_64=[sum(cb3[l]<<(64*k)for k in U)for l in H];LLO,LHI,LXX,_=P.lt4
 def c4_(hb,Mo,s9,YK,UK):
  n=len(hb)
  if not n:return None
  tw[0]+=((n+3)//4)*1650
  def fin(B3k,ym,u0,wb,Wv):
   tw[0]+=1800
   if chI(aL(chI(B3k,3)),4)[:4]!=chI(aL(chI([B3k[l]^cb3[l]for l in H],3)),4)[:4]:return None
   tw[0]+=9500;Mw=Mo^xs(dM,s9^xs(YK,ym)^xs(UK,u0^xs(Wv,wb)));b1=b17(M1[:17]);b2a=b17([((Mw>>(64*l))&M64)^St1[l]for l in Z(17)]);b2b=b17([((Mw>>(64*l))&M64)^Vd0[l]^St1[l]for l in Z(17)])
   if b2a[135]==0x86 and b2b[135]==0x86:
    ma,mb=b1+b2a[:135],b1+b2b[:135]
    if ma!=mb and s3r(ma)==s3r(mb):return(ma,mb)
  if rf is not None and n>=4:
   uvm=False
   for b0 in Z(0,n,4):
    sub=hb[b0:b0+4];bds=rf([u25(h[0])for h in sub],cb3)if len(sub)==4 else None
    if bds is None:
     if not uvm:break
     bds=[r4b(u25(h[0]),cb3)for h in sub]
    else:uvm=True
    for j,(bi,ym,u0,wb,Wv)in J(sub):
     if not bds[j]:
      hit=fin(aL(chI(aL(chI(u25(bi),1)),2)),ym,u0,wb,Wv)
      if hit is not None:return hit
   if uvm:return None
  for b0 in Z(0,n,64):
   sub=hb[b0:b0+64];m=len(sub);st=[sum(((sub[j][0]>>(64*l))&M64)<<(64*j)for j in Z(m))for l in H];st=L64(chi64(st,1));st=L64(chi64(st,2));A4=[0]*25
   for y in R5:
    b=5*y;a=st[b:b+5];c=[a[x]^cb3_64[b+x]for x in R5]
    for x in R5:x1,x2=(x+1)%5,(x+2)%5;A4[b+x]=(a[x]^((LM64^a[x1])&a[x2]))^(c[x]^((LM64^c[x1])&c[x2]))
   C4=cpr_(A4);D4=[C4[(x+4)%5]^rnw64(C4[(x+1)%5],1)for x in R5];By=[rnw64(A4[6*x]^D4[x],Rh[6*x])for x in R5];bad=(((LM64^By[4])&(By[0]|By[1]|By[2]|By[3]))|(By[0]&(LM64^By[2]))|(By[1]&(LM64^By[3])))
   for j in Z(m):
    if not bad>>64*j&M64:
     _,ym,u0,wb,Wv=sub[j];hit=fin([(st[l]>>(64*j))&M64 for l in H],ym,u0,wb,Wv)
     if hit is not None:return hit
 wc_,wd_,wm_,wq_=-1,0,0,False;Fm,qp,qdc=[],None,None;Mo,Bo,pg_,rt_,mc,M0_=p64(V0[:17]),p64(Bv0),0,0,0,(1<<d0)-1
 for ost in Z(1<<ny_):
  if ov(2500000 if wc_<0 else 800000):break
  if ost:og=ost^(ost>>1);ob=ctz(og^pg_);r2_^=lO[ob]^xs(qo[ob],pg_);pg_=og;ix(lK,cok[ob]);vk=yo[ob];Mo^=Vbi[vk];Bo^=Vdi[vk]
  lp,ok9={},True
  for e in P.ef:
   if not grh(lp,sum(1<<i for i in Z(d0)if(lK[i]>>e)&1)|(((r2_>>e)&1)<<d0),M0_)[0]:ok9=False;break
  if not ok9:tw[0]+=12000;continue
  grr(lp);s9=sum(1<<p for p,pv in lp.items()if pv>>d0);S9=gnl({p:pv&M0_ for p,pv in lp.items()},d0);d9=len(S9)
  if d9<12:tw[0]+=45000;continue
  fr_=[sum(1<<i for i in Z(d0)if(lK[i]>>e)&1)for e in P.ef];best=None
  for ci in([wc_]if wc_>=0 else Z(len(P.ec))):
   ec,um=P.ec[ci],umc[ci];k,dum=len(ec),len(um)
   if dum<=9:continue
   fp={}
   for fr in fr_:gad(fp,sum(1<<i for i in Z(dum)if par(um[i],fr)))
   UK=[xs(um,cv)for cv in gnl(fp,dum,32)];dup=len(UK);dw=dup-k
   if dw>=13 and(wc_<0 or not wd_):
    cc=ec_(9+k,k,dw,d9-dup)
    if best is None or cc<best[0]:best=(cc,k,UK,ci,0,0,[1<<P.e2r[e]for e in ec])
   if dup>=14 and(wc_<0 or wd_):
    if wc_>=0 and wd_:
     iso=dck(dup,smt(qdc,UK))
     if len(iso)-(k+1)>=13:best=(0,k+1,[xs(UK,mv)for mv in iso],ci,1,wm_,[1<<P.e2r[e]for e in ec]+[wm_])
    else:
     if best is not None and ec_(10+k,k+1,dup-(k+1),d9-dup)>=best[0]:continue
     rri=[ri for ri in Z(15)if ri not in{P.e2r[e]for e in ec}];Rm=[smt(qk[ri],UK)for ri in rri];mrk,bai,bbi=99,-1,-1
     for a in Z(len(rri)):
      rk=rkl(Rm[a],mrk-1)
      if rk<mrk-1:mrk,bai,bbi=rk,a,-1
      for b in Z(a+1,len(rri)):
       rk=rkl([Rm[a][i]^Rm[b][i]for i in Z(dup)],mrk-1)
       if rk<mrk-1:mrk,bai,bbi=rk,a,b
     dupn=dup-(mrk>>1);dwn=dupn-(k+1)
     if dwn>=13 and bai>=0:
      cc=ec_(10+k,k+1,dwn,d9-dupn)
      if best is None or cc<best[0]:
       iso=dck(dup,Rm[bai]if bbi<0 else[Rm[bai][i]^Rm[bbi][i]for i in Z(dup)])
       if len(iso)==dupn:dmk=(1<<rri[bai])|((1<<rri[bbi])if bbi>=0 else 0);best=(cc,k+1,[xs(UK,mv)for mv in iso],ci,1,dmk,[1<<P.e2r[e]for e in ec]+[dmk])
  if best is None:tw[0]+=2300000 if wc_<0 else 720000;continue
  _,k,UK,cin,dkn,dmn,lms=best
  if wc_<0:wc_,wd_,wm_=cin,dkn,dmn;tw[0]+=2300000
  else:tw[0]+=720000
  if not mc:mc=9+k
  dup,ef_=len(UK),15-k
  if not wq_:
   wq_=True;bp,Fm={},list(lms)
   for fm in lms:gad(bp,fm)
   for ri in Z(15):
    if gad(bp,1<<ri):Fm.append(1<<ri)
   qp=[[0]*d0 for _ in Z(d0)]
   for fi,fm in J(Fm):
    qr=[xs([qk[ri][b]for ri in Z(15)],fm)for b in Z(d0)];bit=1<<fi
    for a in Z(d0):
     m=qr[a]
     while m:c=ctz(m);m&=m-1;qp[a][c]|=bit
   if wd_:qdc=[xs([qk[ri][i]for ri in Z(15)],wm_)for i in Z(d0)]
  up={}
  for v in UK:gad(up,v)
  YK=[s for s in S9 if gad(up,s)][:20];dy=len(YK)
  def t15(m24):return sum(1<<fi for fi,fm in J(Fm)if sum((m24>>P.er[ri])&1 for ri in Z(15)if(fm>>ri)&1)&1)
  lF=[t15(lk)for lk in lK];cS9=t15(r2_);sm=s9
  while sm:a=ctz(sm);sm&=sm-1;cS9^=lF[a]^xs(qp[a],sm)
  for i in Z(d0):lF[i]^=xs(qp[i],s9)
  Bs9=Bo^xs(dBK,s9)
  def euy(vs):
   ls,bs,rs=[],[],[]
   for v in vs:
    l15,t,r=0,v,[0]*d0
    while t:b=ctz(t);t&=t-1;l15^=lF[b]^xs(qp[b],t);ix(r,qp[b])
    ls.append(l15);bs.append(xs(dBK,v));rs.append(r)
   return ls,bs,rs
  lu,dU,rU=euy(UK);ly,dY,rY=euy(YK);qus=[[xs(rU[a],UK[b])>>k if a!=b else 0 for b in Z(dup)]for a in Z(dup)];cuy=[[xs(rU[a],YK[j])for a in Z(dup)]for j in Z(dy)];cln=[[sum(1<<a for a in Z(dup)if(cuy[j][a]>>t)&1)for t in Z(k)]for j in Z(dy)];qyy=[[xs(rY[a],YK[b])if a!=b else 0 for b in Z(dy)]for a in Z(dy)]
  Lk=[sum(1<<a for a in Z(dup)if(lu[a]>>t)&1)for t in Z(k)];cc15,cu,B1y,ym,hb,scp=cS9,list(lu),Bs9,0,[],False
  for ys in Z(1<<dy):
   if ov(4000):scp=True;break
   if ys:yg=ys^(ys>>1);jb=ctz(yg^ym);cc15^=ly[jb]^xs(qyy[jb],ym);ym=yg;B1y^=dY[jb];ix(Lk,cln[jb]);ix(cu,cuy[jb])
   rw_,rh_,rp_,rk_=[],[],[],True
   for t in Z(k):
    v,rh=Lk[t],(cc15>>t)&1
    for p in Z(len(rw_)):
     if(v>>rp_[p])&1:v^=rw_[p];rh^=rh_[p]
    if not v:
     if rh:rk_=False;break
     continue
    pc=ctz(v)
    for p in Z(len(rw_)):
     if(rw_[p]>>pc)&1:rw_[p]^=v;rh_[p]^=rh
    rw_.append(v);rh_.append(rh);rp_.append(pc)
   if not rk_:tw[0]+=1800;continue
   nrp=len(rw_);pm_=sum(1<<pc for pc in rp_);u0=sum(1<<rp_[p]for p in Z(nrp)if rh_[p]);fc=[c for c in Z(dup)if not((pm_>>c)&1)];dw=len(fc)
   if dw<13:tw[0]+=2600;continue
   Wv=[(1<<c)|sum(1<<rp_[p]for p in Z(nrp)if(rw_[p]>>c)&1)for c in fc];pm=[sum(1<<p for p in Z(nrp)if(rw_[p]>>c)&1)for c in fc];db=min(14,dw-8);dwu=8+db;yc=yw_(nrp,dup,dwu,ef_,db)
   if ov(yc+4000):tw[0]+=2800;scp=True;break
   tw[0]+=yc;cw,t=cc15>>k,u0
   while t:a=ctz(t);t&=t-1;cw^=(cu[a]>>k)^xs(qus[a],t)
   PS,psl=[[0]*dup for _ in Z(1<<nrp)],[0]*(1<<nrp)
   for p in Z(nrp):
    bit,rp=1<<p,rp_[p]
    for mk in Z(bit):PS[mk|bit]=[PS[mk][c]^qus[rp][c]for c in Z(dup)];psl[mk|bit]=psl[mk]^PS[mk][rp]
   pb1=sx([dU[rp]for rp in rp_]);pps=[sx([PS[m1][rp]for rp in rp_])for m1 in Z(1<<nrp)];le=[(cu[c]>>k)^xs(qus[c],u0)for c in Z(dup)];LS=sx([le[rp]for rp in rp_]);lw=[le[fc[a]]^LS[pm[a]]^PS[pm[a]][fc[a]]^psl[pm[a]]for a in Z(dwu)]
   qw=[[qus[fc[a]][fc[b]]^PS[pm[a]][fc[b]]^PS[pm[b]][fc[a]]^pps[pm[a]][pm[b]]if a!=b else 0 for b in Z(dwu)]for a in Z(dwu)]
   def l8_(vs,e,cb_):lm=sum(((vs[a]>>e)&1)<<a for a in R8);return(M2 if cb_ else 0)^LLO[lm&15]^LHI[lm>>4]
   fv_=[]
   for e in Z(ef_):
    fv=l8_(lw,e,(cw>>e)&1);q28=sum((((qw[a][b]>>e)&1)<<i)for i,(a,b)in J((a,b)for a in R8 for b in Z(a+1,8)))
    for g in R7:
     nb=(q28>>(4*g))&15
     if nb:fv^=LXX[g][nb]
    fv_.append(fv)
   dv_=[[0]*db for _ in Z(ef_)]
   for bi in Z(db):
    wi=8+bi;df0=lw[wi]^(qw[wi][wi-1]if bi>=1 else 0)
    for e in Z(ef_):dv_[e][bi]=l8_(qw[wi],e,(df0>>e)&1)
   Bw=B1y^pb1[sum(1<<p for p in Z(nrp)if rh_[p])];dW=[dU[fc[a]]^pb1[pm[a]]for a in Z(dwu)];bw_,ns=b32s(ef_)<<5,1<<db;qp_=[[M2 if(qw[8+a][8+b]>>e)&1 else 0 for e in Z(ef_)]for a in Z(db)for b in Z(db)]
   for bs_ in Z(0,ns,32):
    if ov(bw_+4000):scp=True;break
    if bs_:
     b0=ctz(bs_);sh=bs_&(bs_-1);b1=ctz(sh)if sh else-1
     for e in Z(ef_):
      if b1>=0:dv_[e][b0]^=qp_[b1*db+b0][e]
      fv_[e]^=dv_[e][b0]
      for j in R5:dv_[e][j]^=qp_[j*db+b0][e]
    tw[0]+=bw_
    for hh in F_:
     ha=None
     for e in Z(ef_):
      f,u,v,w=fv_[e],dv_[e][0],dv_[e][1],dv_[e][2]
      if hh&1:
       if hh==3:dv_[e][3]^=qp_[3*db+4][e]
       f^=dv_[e][3];u^=qp_[3*db][e];v^=qp_[db+3][e];w^=qp_[2*db+3][e]
      elif hh:f^=dv_[e][4];u^=qp_[4*db][e];v^=qp_[db+4][e];w^=qp_[2*db+4][e]
      q1,q2,q3=qp_[1][e],qp_[2][e],qp_[db+2][e];t0=f;f^=u;t1=f;f^=v;t2=f;u^=q1;f^=u;t3=f;f^=w;t4=f;u^=q2;f^=u;t5=f;v^=q3;f^=v;t6=f;u^=q1;f^=u;t7=f;ts=t0,t1,t2,t3,t4,t5,t6,t7;ha=[x|y for x,y in zip(ha,ts)]if ha else list(ts);fv_[e],dv_[e][0],dv_[e][1]=f,u,v
      if hh:dv_[e][2]=w
     if(ha[0]&ha[1]&ha[2]&ha[3]&ha[4]&ha[5]&ha[6]&ha[7])!=M2:
      tw[0]+=48
      for bi,ac in J(ha):
       if ac==M2:continue
       stp=bs_+(hh<<3)+bi;go_=stp^(stp>>1);sv=M2^ac
       while sv:
        if ov(4000):scp=True;break
        ln=ctz(sv);sv&=sv-1;wb=ln|(go_<<8);tw[0]+=220+22*bc(wb);hb.append((Bw^xs(dW,wb),ym,u0,wb,Wv[:dwu]));rt_+=1
        if len(hb)==(4 if rf is not None else 64):
         if ov(5000 if rf is not None else 28000):scp=True;break
         hit=c4_(hb,Mo,s9,YK,UK);hb.clear()
         if hit is not None:return hit,tw[0]//C5,rt_,mc
       if scp:break
     if scp:break
    if scp:break
   if scp:break
  if hb and not ov(28000):
   hit=c4_(hb,Mo,s9,YK,UK);hb.clear()
   if hit is not None:return hit,tw[0]//C5,rt_,mc
  if scp:break
 return None,tw[0]//C5,rt_,mc
def lhit(sd,P,rf=None,lim=4):
 comps=r2h=mc=0
 for att in Z(lim):
  sh=sd if att==0 else hl.sha256(bytes.fromhex(sd)+bytes([att])).hexdigest();res,comps,r2h,mc=se2e(sh,P,rf)
  if res is not None:return res[0],res[1],comps,r2h,mc,att+1
 return None,None,comps,r2h,mc,lim
class R16:
 def __init__(s,n=9000):s.mem,s.r,s.ops=[0]*n,[0]*16,0
 def _s(s,d,v):s.ops+=1;s.r[d]=v&M2
 def ld(s,d,a):s._s(d,s.mem[s.r[a]])
 def li(s,d,a):s._s(d,s.mem[a])
 def st(s,a,v):s.ops+=1;s.mem[s.r[a]]=s.r[v]&M2
 def si(s,a,v):s.ops+=1;s.mem[a]=s.r[v]&M2
 def mi(s,d,v):s._s(d,v)
 def ad(s,d,a,b):s._s(d,s.r[a]+s.r[b])
 def ai(s,d,a,v):s._s(d,s.r[a]+v)
 def sb(s,d,a,b):s._s(d,s.r[a]-s.r[b])
 def ng(s,d,a):s._s(d,-s.r[a])
 def an(s,d,a,b):s._s(d,s.r[a]&s.r[b])
 def ak(s,d,a,v):s._s(d,s.r[a]&v)
 def or_(s,d,a,b):s._s(d,s.r[a]|s.r[b])
 def xr(s,d,a,b):s._s(d,s.r[a]^s.r[b])
 def nt(s,d,a):s._s(d,~s.r[a])
 def sl(s,d,a,v):s._s(d,s.r[a]<<v)
 def sr(s,d,a,v):s._s(d,s.r[a]>>v)
 def sv(s,d,a,b):s._s(d,s.r[a]>>(s.r[b]&255))
 def ne(s,d,a,v):s._s(d,1 if s.r[a]!=v else 0)
 def lt(s,d,a,b):s._s(d,1 if s.r[a]<s.r[b]else 0)
 def br(s,a):s.ops+=1;return bool(s.r[a])
def lcn(v):return(v&M64)*0x0000000000000001000000000000000100000000000000010000000000000001
def pk4(a,l):return a[0][l]|(a[1][l]<<64)|(a[2][l]<<128)|(a[3][l]<<192)
def p25(a):return[a[4*g]|a[4*g+1]<<64|a[4*g+2]<<128|a[4*g+3]<<192 for g in Z(6)]+[a[24]]
def ir16(R):
 M=R.mem
 for r in U:M[50+r],M[114+r]=lcn(((1<<64)-(1<<r))&M64 if r else M64),lcn(((1<<r)-1)&M64)
 for i in Z(24):M[178+i]=lcn(Rc24[i])
 for k in F_:M[240+k]=M64<<64*k
 for i,v in J((M64//3,M64//5,M64//17,0x7F,0xFF,0x86)):M[250+i]=lcn(v)
 for i,v in J((0xFFFFFFFF,M64//65537,M64//257,M64//17,M64//5,M64//3)):M[270+i]=lcn(v)
 llo,lhi,lxx,mxx=lt4()
 for m in Z(16):M[300+m],M[316+m]=llo[m],lhi[m]
 for i,v in J([mxx[a][b]for a in R8 for b in Z(a+1,8)]):M[332+i]=v
 for g in R7:
  for m in Z(16):M[360+16*g+m]=lxx[g][m]
 for i in Z(1,256):M[500+i]=ctz(i)
def rl16(R,d,s,r,lr=None,hr=None):
 if not r:
  if d!=s:R.ai(d,s,0)
  return
 if lr is None:R.li(13,50+r);lr=13
 if hr is None:R.li(14,114+r);hr=14
 R.sl(15,s,r);R.an(15,15,lr);R.sr(d,s,64-r);R.an(d,d,hr);R.or_(d,d,15)
def thD(R,sb):
 for x in R5:
  R.li(x,sb+x)
  for y in(5,10,15,20):R.li(10,sb+x+y);R.xr(x,x,10)
 for x in R5:rl16(R,12,(x+1)%5,1,5,6);R.xr(7+x,(x+4)%5,12)
def L16(R,sb,db):
 thD(R,sb)
 for i in H:R.li(12,sb+i);R.xr(12,12,7+i%5);rl16(R,12,12,Rh[i]);R.si(db+Pd[i],12)
def ch16(R,sb,db,rd):
 for y in R5:
  b=5*y
  for x in R5:R.li(x,sb+b+x)
  for x in R5:
   R.nt(10,(x+1)%5);R.an(10,10,(x+2)%5);R.xr(10,x,10)
   if y==0 and x==0 and rd is not None:R.li(11,178+rd);R.xr(10,10,11)
   R.si(db+b+x,10)
def up4(R,src,tmp,msk,fn):
 for k in F_:
  if k:R.sr(tmp,src,64*k);R.an(tmp,tmp,msk)
  else:R.an(tmp,src,msk)
  fn(k)
def p47(R,sbs,db):
 R.mi(12,M64)
 for g in Z(6):
  for k in F_:R.li(k,sbs[k]+g)
  for j in Z(3):
   R.an(4,0,12);R.an(5,1,12);R.sl(5,5,64);R.or_(4,4,5);R.an(5,2,12);R.sl(5,5,128);R.or_(4,4,5);R.sl(5,3,192);R.or_(4,4,5);R.si(db+4*g+j,4)
   for k in F_:R.sr(k,k,64)
  R.sl(5,1,64);R.or_(0,0,5);R.sl(5,2,128);R.or_(0,0,5);R.sl(5,3,192);R.or_(0,0,5);R.si(db+4*g+3,0)
 R.li(0,sbs[0]+6)
 for k in(1,2,3):R.li(1,sbs[k]+6);R.sl(1,1,64*k);R.or_(0,0,1)
 R.si(db+24,0)
def vr2(R,b4,cb3):
 for k in F_:
  for g,w in J(p25(b4[k])):R.mem[1000+7*k+g]=w
 for l in H:R.mem[210+l]=lcn(cb3[l])
 R.ops=0;p47(R,(1000,1007,1014,1021),0);R.li(5,51);R.li(6,115);ch16(R,0,25,1);L16(R,25,0);ch16(R,0,25,2);L16(R,25,0)
 for y in R5:
  b=5*y
  for x in R5:R.li(x,b+x);R.li(12,210+b+x);R.xr(7+x,x,12)
  for x in R5:x1,x2=(x+1)%5,(x+2)%5;R.nt(12,x1);R.an(12,12,x2);R.xr(12,x,12);R.nt(13,7+x1);R.an(13,13,7+x2);R.xr(13,7+x,13);R.xr(12,12,13);R.si(25+b+x,12)
 thD(R,25)
 for x in R5:R.li(12,25+6*x);R.xr(12,12,7+x);rl16(R,x,12,Rh[6*x])
 R.or_(10,0,1);R.or_(10,10,2);R.or_(10,10,3);R.nt(11,4);R.an(10,10,11);R.nt(11,2);R.an(11,0,11);R.or_(10,10,11);R.nt(11,3);R.an(11,1,11);R.or_(10,10,11);R.li(12,240);up4(R,10,11,12,lambda k:(R.ne(11,11,0),R.si(1030+k,11)));return[R.mem[1030+k]for k in F_],R.ops
def evp(c,lw,qw,dw,e,go):
 r=M2 if(c>>e)&1 else 0;w=go<<8;m=EV_
 for a in R8:
  if(lw[a]>>e)&1:r^=m[a]
  for b in Z(a+1,8):
   if(qw[a][b]>>e)&1:r^=m[a]&m[b]
 for a in Z(8,dw):
  if(w>>a)&1:
   if(lw[a]>>e)&1:r^=M2
   for b in R8:
    if(qw[a][b]>>e)&1:r^=m[b]
   for b in Z(a+1,dw):
    if(w>>b)&((qw[a][b]>>e)&1):r^=M2
 return r
def waud(sd):
 R=R16(9000);ir16(R);M=R.mem;li,ld,si,st,mi,ad,ai,sb,ng,an,ak,or_,xr,nt,sl,sr,sv,ne,lt,br=(getattr(R,k)for k in'li ld si st mi ad ai sb ng an ak or_ xr nt sl sr sv ne lt br'.split());rng=list(UP("<4096Q",S2(bytes.fromhex(sd)+b"\x09").digest(32768)));ri=[0]
 def n64():v=rng[ri[0]];ri[0]+=1;return v
 def wlt(a,b,fn,t=14):
  while True:
   lt(t,a,b)
   if not br(t):break
   fn()
 m1_4=[[n64()for _ in Z(17)]+[0]*8 for _ in F_]
 for l in H:M[5100+l]=pk4(m1_4,l)
 M[5140],M[5141],R.ops=150,0,0;li(5,51);li(6,115)
 for l in H:li(0,5100+l);si(l,0)
 for rd in R5:L16(R,0,25);ch16(R,25,0,rd)
 li(0,17);li(1,22);xr(0,0,1);nt(0,0);li(1,19);li(2,24);xr(1,1,2);nt(1,1);rl16(R,1,1,14);or_(0,0,1);li(1,18);li(2,23);xr(1,1,2);nt(1,1);li(2,16);sr(2,2,56);li(3,254);an(2,2,3);li(4,255);xr(2,2,4);li(4,21);sr(4,4,56);an(4,4,3);xr(2,2,4);nt(2,2);an(2,2,3)
 for i in F_:li(7+i,250+i)
 for g in(0,1,2):
  sr(11,g,1);an(11,11,7);sb(g,g,11);an(11,g,8);sr(12,g,2);an(12,12,8);ad(g,11,12);sr(11,g,4);ad(g,g,11);an(g,g,9)
  if g<2:
   for sh in(8,16,32):sr(11,g,sh);ad(g,g,11)
  an(g,g,10)
 ad(0,0,1);ad(0,0,2);li(11,240);li(12,5140);mi(14,200);up4(R,0,13,11,lambda k:(sb(13,14,13),si(5150+k,13),lt(15,12,13),br(15)));li(13,5141);ai(13,13,1);si(5141,13);mi(14,48);lt(15,13,14);br(15);om1=R.ops
 for k in F_:co=kcp(m1_4[k],5);b2,b3,b4=(~(co[17]^co[22]))&M64,(~(co[18]^co[23]))&M64,(~(co[19]^co[24]))&M64;assert M[5150+k]==200-((b2|r64(b4,14)).bit_count()+bc(b3)+((~((0x86^(co[16]>>56))^(co[21]>>56)))&255).bit_count())
 sts=[[n64()for _ in H]for _ in F_]
 for l in H:M[l]=pk4(sts,l)
 R.ops=0;li(5,51);li(6,115)
 for rd in Z(24):L16(R,0,25);ch16(R,25,0,rd)
 osh=R.ops
 for k in F_:
  r24=kcp(sts[k],24)
  for l in H:assert((M[l]>>(64*k))&M64)==r24[l]
 a1b=[n64()for _ in H]
 for k in F_:
  for l in H:M[5200+25*k+l]=sts[k][l]
 for l in H:M[5300+l]=lcn(a1b[l])
 R.ops=0;li(5,51);li(6,115)
 for l in H:
  li(0,5200+l)
  for k in(1,2,3):li(1,5200+25*k+l);sl(1,1,64*k);or_(0,0,1)
  si(l,0)
 L16(R,0,25);ch16(R,25,0,0)
 for l in H:li(0,l);li(1,5300+l);xr(0,0,1);si(l,0)
 L16(R,0,25);li(10,240)
 for l in H:li(0,25+l);up4(R,0,1,10,lambda k,ll=l:si(5350+25*k+ll,1))
 o1r=R.ops
 for k in F_:a1=kcp(sts[k],1);assert[M[5350+25*k+l]for l in H]==aL([a1[l]^a1b[l]for l in H])
 cb3=[n64()for _ in H];bds,or2=vr2(R,sts,cb3)
 for k in F_:assert(bds[k]==0)==(r4b(sts[k],cb3)==0)
 def bmk(d,s):sv(s,s,0);ak(s,s,1);ng(d,s)
 def l8():ak(14,1,15);ai(14,14,300);ld(15,14);xr(8,8,15);sr(14,1,4);ai(14,14,316);ld(15,14);xr(8,8,15)
 def c16(d,s):
  ak(d,s,255);ne(15,d,0)
  if br(15):ai(15,d,500);ld(d,15)
  else:sr(15,s,8);ak(15,15,255);ai(15,15,500);ld(d,15);ai(d,d,8)
 def rh(ef,bf,a,b,c,dq=0,sd=0):
  F,D=5500,5516
  for e in Z(ef):
   li(8,F+e);li(9,D+e);li(10,D+16+e);li(11,D+32+e)
   if bf is not None:
    if dq:li(14,D+48+e);li(15,5944+e);xr(14,14,15);si(D+48+e,14);xr(8,8,14)
    else:li(15,D+bf*16+e);xr(8,8,15)
    for r_,q_ in((9,a),(10,b),(11,c)):li(15,q_+e);xr(r_,r_,15)
   li(12,5800+e);li(13,5816+e);li(14,5832+e);f_=((lambda d:ai(d,8,0))if e==0 else(lambda d:or_(d,d,8)));f_(0);xr(8,8,9);f_(1);xr(8,8,10);f_(2);xr(9,9,12);xr(8,8,9);f_(3);xr(8,8,11);f_(4);xr(9,9,13);xr(8,8,9);f_(5);xr(10,10,14);xr(8,8,10);f_(6);xr(9,9,12);xr(8,8,9);f_(7);si(F+e,8);si(D+e,9);si(D+16+e,10)
   if sd:si(D+32+e,11)
  an(8,0,1);an(9,2,3);an(10,4,5);an(11,6,7);an(8,8,9);an(10,10,11);an(14,8,10);nt(14,14);ne(15,14,0);br(15);return[R.r[i]for i in R8]
 def afes(ef,db,ck,ws):
  dw,F,D,QP,PT=8+db,5500,5516,6000,7500;cw=(1<<ef)-1 if ws else n64()&((1<<ef)-1);lw=[(1<<ef)-1 if ws else n64()&((1<<ef)-1)for _ in Z(dw)];qw=[[0]*dw for _ in Z(dw)]
  for a in Z(dw):
   for b in Z(a+1,dw):qw[a][b]=qw[b][a]=(1<<ef)-1 if ws else n64()&((1<<ef)-1)
  M[1500]=cw
  for a in Z(dw):
   M[1501+a]=lw[a]
   for b in Z(dw):M[1540+24*a+b]=qw[a][b]
  for e in Z(ef):
   M[2120+e]=sum(((lw[a]>>e)&1)<<a for a in R8);M[2136+e]=sum(((qw[a][b]>>e)&1)<<i for i,(a,b)in J((a,b)for a in R8 for b in Z(a+1,8)))
   for bi in Z(db):M[2160+16*bi+e]=sum(((qw[8+bi][a]>>e)&1)<<a for a in R8)
  R.ops=0;mi(0,0)
  while True:
   li(14,1500);bmk(8,14);ai(14,0,2120);ld(1,14);l8();ai(14,0,2136);ld(1,14)
   for g in R7:
    if g:sr(14,1,4*g);ak(14,14,15)
    else:ak(14,1,15)
    ai(14,14,360+(g<<4));ld(15,14);xr(8,8,15)
   ai(14,0,F);st(14,8);mi(3,0);mi(4,1732);ai(6,0,2160);mi(11,db)
   while True:
    ai(14,3,1509);ld(9,14);ne(14,3,0)
    if br(14):ai(14,3,7);ad(14,4,14);ld(15,14);xr(9,9,15)
    bmk(8,9);ld(1,6);l8();sl(14,3,4);ad(14,14,0);ai(14,14,D);st(14,8);ai(6,6,16);ai(4,4,24);ai(3,3,1);lt(14,3,11)
    if not br(14):break
   ai(0,0,1);mi(15,ef);lt(14,0,15)
   if not br(14):break
  mi(12,QP);mi(3,0);mi(11,db)
  while True:
   ai(4,3,1)
   while True:
    lt(14,4,11)
    if not br(14):break
    for u,v in((3,4),(4,3)):sl(14,u,4);ad(14,14,v);ai(14,14,PT);st(14,12)
    ai(14,3,8);sl(15,14,4);sl(14,14,3);ad(14,14,15);ad(14,14,4);ai(14,14,1548);ld(9,14);mi(0,0);mi(10,ef)
    while True:
     ak(8,9,1);ng(8,8);st(12,8);sr(9,9,1);ai(12,12,1);ai(0,0,1);lt(14,0,10)
     if not br(14):break
    ai(12,12,16-ef);ai(4,4,1)
   ai(3,3,1);lt(14,3,11)
   if not br(14):break
  for idx,(a,b)in J(((0,1),(0,2),(1,2),(0,3),(1,3),(2,3),(0,4),(1,4),(2,4),(3,4))):
   for e in Z(ef):M[5800+16*idx+e]=M[M[PT+(a<<4)+b]+e]
  oi=R.ops+30+30*ef
  def rbk(blk):
   R.ops=0;mi(14,blk<<5);ne(15,14,0)
   if br(15):
    c16(13,14);sl(0,13,4);ai(0,0,D)
    for j in R5:ai(2+j,13,PT+(j<<4));ld(2+j,2+j)
    ai(15,14,-1);an(14,14,15);ne(15,14,0);hb_=br(15)
    if hb_:c16(14,14);sl(14,14,4);ad(14,14,13);ai(14,14,PT);ld(1,14)
    for e in Z(ef):
     ld(8,0)
     if hb_:ld(9,1);xr(8,8,9);st(0,8)
     li(10,F+e);xr(10,10,8);si(F+e,10)
     for b in R5:li(10,D+b*16+e);ld(11,2+b);xr(10,10,11);si(D+b*16+e,10)
     if e<ef-1:
      for rg_ in(0,2,3,4,5,6):ai(rg_,rg_,1)
      if hb_:ai(1,1,1)
   hs=rh(ef,None,0,0,0)+rh(ef,3,5848,5864,5880,0,1)+rh(ef,4,5896,5912,5928,0,1)+rh(ef,3,5848,5864,5880,1,1);li(14,270);ai(14,14,32);mi(15,1<<db);lt(15,14,15);br(15);return R.ops,hs
  if ck:
   for blk in Z(min(4,1<<(db-5))):
    _,hs=rbk(blk)
    for bi in T:
     stp=blk*32+bi;ex=0
     for e in Z(ef):ex|=evp(cw,lw,qw,dw,e,stp^(stp>>1))
     assert hs[bi]==ex
   return oi,0
  return oi,rbk(0 if db==5 else(1 if db==6 else(6 if db==10 else 192)))[0]/32
 ir=[]
 for ef,db,ck in((11,5,True),(14,5,True),(11,6,True),(14,6,True),(11,10,True),(12,10,False),(13,10,False),(14,10,True),(11,14,False),(14,14,False)):
  if ck:afes(ef,db,True,False)
  ir.append((ef,db,*afes(ef,db,False,True)))
 for ef,db,oi,_ in ir:assert oi<=36*ef*(db+1)+5*ef*db*(db-1)+40*ef
 im_=max(oi/(36*ef*(db+1)+5*ef*db*(db-1)+40*ef)for ef,db,oi,_ in ir);bg_={ef:round(bg,3)for ef,db,_,bg in ir if db==10};assert bg_[11]<=65 and bg_[12]<=70 and bg_[13]<=76 and bg_[14]<=82 and ir[0][3]<=65 and ir[1][3]<=82 and ir[8][3]<=65 and ir[9][3]<=82;R.ops=0
 for bi in R8:si(5000+bi,bi)
 for bi in R8:li(14,5000+bi);nt(14,14);ne(15,14,0);br(15)
 osc=R.ops;assert osc<=48
 def c256():
  mi(13,0);mi(12,M64)
  for w in F_:
   if w==0:an(11,14,12)
   elif w<3:sr(11,14,64*w);an(11,11,12)
   else:sr(11,14,192)
   ne(10,11,0)
   if br(10):
    for sh,mk in((32,0xFFFFFFFF),(16,0xFFFF),(8,0xFF)):
     ak(10,11,mk);ne(10,10,0)
     if not br(10):sr(11,11,sh);ai(13,13,sh)
    ak(10,11,255);ai(10,10,500);ld(10,10);ad(13,13,10);ai(13,13,64*w);break
 ocz=0
 for ln in(0,63,64,127,128,191,192,255):R.ops=0;R.r[14]=(1<<ln)|((1<<255)if ln<255 else 0);c256();assert R.r[13]==ln;ocz=max(ocz,R.ops)
 assert ocz<=45;dU=[[n64()for _ in H]for _ in Z(26)];By=[n64()for _ in H]
 for i in Z(26):
  for g,w in J(p25(dU[i])):M[4200+7*i+g]=w
 for g,w in J(p25(By)):M[4800+g]=w
 pmt,rhst=[i&15 for i in Z(22)],11
 for p in F_:M[4830+p]=4200+7*p
 for a in Z(22):M[4840+a]=4200+7*(4+a);M[4870+a]=7*pmt[a]
 M[4900],M[4901],M[4902]=7*rhst,4,22;snp=list(M[4830:4903]);R.ops=0;mi(0,0);mi(1,4450);mi(2,4457);wlt(1,2,lambda:(st(1,0),ai(1,1,1)));mi(0,0);li(1,4901);mi(2,7)
 def b1p():
  ai(4,0,4830);ld(4,4)
  for g in R7:
   ld(8+g,4)
   if g<6:ai(4,4,1)
  mi(4,4450);ad(5,4,2);ai(6,5,0);wlt(4,6,lambda:[((ld(7,4),xr(7,7,8+g),st(5,7),ai(4,4,1),ai(5,5,1)))for g in R7],15);ad(2,2,2);ai(0,0,1)
 wlt(0,1,b1p);mi(0,4800);li(1,4900);ai(1,1,4450);mi(2,4807);mi(4,4814);wlt(2,4,lambda:(ld(5,0),ld(6,1),xr(5,5,6),st(2,5),ai(0,0,1),ai(1,1,1),ai(2,2,1)));mi(0,0);li(1,4902);mi(2,4570)
 def b1w():
  ai(4,0,4840);ld(4,4);ai(5,0,4870);ld(5,5);ai(5,5,4450)
  for g in R7:
   ld(6,4);ld(7,5);xr(6,6,7);st(2,6);ai(2,2,1)
   if g<6:ai(4,4,1);ai(5,5,1)
  ai(0,0,1)
 wlt(0,1,b1w);ob1=R.ops;assert ob1<=400+36*16+48*22;rP=[[0]*25 for _ in Z(16)]
 for mk in Z(16):
  for p in F_:
   if(mk>>p)&1:ix(rP[mk],dU[p])
 rw0=[By[l]^rP[rhst][l]for l in H];assert[M[4807+g]for g in R7]==p25(rw0);mb=[n64()&M64,n64(),n64(),n64()]
 for i in F_:M[4910+i]=mb[i]
 def ginv(g):
  s,m=g,g>>1
  while m:s^=m;m>>=1
  return s
 def r2ht(wv):
  M[5013],M[5014],R.ops=1<<(wv&255),ginv(wv>>8),0;li(9,5014);sr(10,9,1);xr(9,9,10);sl(9,9,8);li(14,5013);c256();or_(0,13,9);ai(3,0,0);ai(10,14,-1);an(14,14,10);si(5013,14);ne(15,14,0);br(15)
  for g in R7:li(8+g,4807+g)
  mi(4,4570)
  if br(0):
   while True:
    ak(6,0,1)
    if br(6):
     for g in R7:ld(7,4);xr(8+g,8+g,7);ai(4,4,1)
    else:ai(4,4,7)
    sr(0,0,1)
    if not br(0):break
  li(1,5010)
  for g in R7:st(1,8+g);ai(1,1,1)
  si(5010,1);li(7,4910);sl(6,3,64);or_(7,7,6);li(1,5011);st(1,7);ai(1,1,1)
  for i in(1,2,3):li(7,4910+i);st(1,7);ai(1,1,1)
  si(5011,1);li(1,5012);ai(1,1,1);si(5012,1);ne(2,1,4);br(2);return R.ops
 M[5010],M[5011],M[5012]=4950,4980,0;o9,o10=r2ht((1<<21)|255),r2ht((1<<21)|(1<<8)|255);dw_=o10-o9;fx_=o9-9*dw_;assert fx_<=220 and dw_<=22;M[5010],M[5011],M[5012]=4950,4980,0;ex_=[]
 for si_,wt in J((0x2AA555,0x155AA0,(1<<21)|255,0x003C07)):
  assert r2ht(wt)<=220+22*bc(wt);eb=list(rw0)
  for a in Z(22):
   if(wt>>a)&1:ix(eb,dU[4+a]);ix(eb,rP[pmt[a]])
  ex_.append(eb);assert[M[4950+7*si_+g]for g in R7]==p25(eb)and M[4980+4*si_]==(mb[0]|(wt<<64))
 assert M[5010]==4978 and M[5011]==4996 and M[5012]==4 and list(M[4830:4903])==snp;p47(R,(4950,4957,4964,4971),0)
 for l in H:assert M[l]==pk4(ex_,l)
 cms=[[n64()for _ in H]for _ in F_]
 for l in H:M[1100+l],M[1125+l]=pk4(sts,l),lcn(a1b[l])
 for ci in F_:
  for l in H:M[1200+25*ci+l]=lcn(cms[ci][l])
 R.ops=0
 for l in H:li(0,1100+l);li(1,1125+l);xr(0,0,1);si(1150+l,0)
 for ci in F_:
  mi(0,0)
  for l in H:li(1,1150+l);li(2,1200+25*ci+l);an(1,1,2);xr(0,0,1)
  for si_,sh in J((32,16,8,4,2,1)):sr(1,0,sh);xr(0,0,1);li(2,270+si_);an(0,0,2)
  for k in F_:
   if k:sr(1,0,64*k);ak(1,1,1)
   else:ak(1,0,1)
   si(1300+4*ci+k,1)
 oc4=R.ops
 for ci in F_:
  for k in F_:assert M[1300+4*ci+k]==(sum(((sts[k][l]^a1b[l])&cms[ci][l]).bit_count()for l in H)&1)
 assert om1<=3200>=0 and osh<=12600 and o1r<=1500 and or2<=1650 and oc4<=1024
 return R,{"ops_m1_4w":om1,"ops_shake24_4w":osh,"ops_1rl_4w":o1r,"ops_r2_4w":or2,"init_max_ratio":round(im_,4),"b32_e11":bg_[11],"b32_e12":bg_[12],"b32_e13":bg_[13],"b32_e14":bg_[14],"ops_scan":osc,"ops_ctz256":ocz,"b1_build4":ob1,"hit_fix":fx_,"hit_per_w":dw_,"cmask_4m":oc4,}
def cci(k,n,a):
 ln=math.lgamma(n+1);lc=[ln-math.lgamma(i+1)-math.lgamma(n-i+1)for i in Z(n+1)]
 def tl(p,i0,i1):
  if p<=0:return 1.0 if i0==0 else 0.0
  if p>=1:return 1.0 if i1==n else 0.0
  lp,lq=math.log(p),math.log(1-p);return sum(math.exp(lc[i]+i*lp+(n-i)*lq)for i in Z(i0,i1+1))
 def bs(fn):
  lo,hi=0.0,1.0
  for _ in Z(60):
   m=0.5*(lo+hi)
   if fn(m):lo=m
   else:hi=m
  return lo,hi
 return bs(lambda m:tl(m,k,n)<a/2)[0],bs(lambda m:tl(m,0,k)>a/2)[1]
def lm_():
 val=[]
 for m in T:
  ex=any(((C5_[v]^C5_[v^m])&15)==0 for v in T);b0,b1,b2,b3,b4=[(m>>i)&1 for i in R5];assert((((1-b4)&(b0|b1|b2|b3))|(b0&(1-b2))|(b1&(1-b3)))==0)==ex
  if ex:val.append(m);assert VL[m]==(len({C5_[v]^C5_[v^m]for v in T})-1).bit_length()
  else:assert VL[m]==-1
 assert val==[0,16,20,21,24,26,28,29,30,31]
 for m0,m1,m2 in K10:
  for cs in R8:ps=[b for b in T if(par(b,m0)|(par(b,m1)<<1)|(par(b,m2)<<2))==cs];assert len(ps)==4 and(C5_[ps[0]]^C5_[ps[1]]^C5_[ps[2]]^C5_[ps[3]])==0
 w2c=0
 for d in Z(1,32):
  if len({C5_[v]^C5_[v^d]for v in T})!=4:continue
  w2c+=1;K=[u for u in T if cbz(d,u)];assert len(K)==8 and any(sum(1 for u in K if not par(u,m))==4 and all(cbz(a,b)for a in K if not par(a,m)for b in K if not par(b,m))for m in Z(1,32))
 l99,u99=cci(1109,2400,0.01);l95,u95=cci(1109,2400,0.05);l_u,u_u=cci(553,1200,0.01);l_s,u_s=cci(556,1200,0.01);assert l99>0.43 and l_u>0.42 and l_s>0.42 and math.log2(58700)<15.84108
 return{"can_collide_valid_cnt":len(val),"kb10_verified":len(K10),"w2_inputs_verified":w2c,"cp99_2400_lb":round(l99,6),"cp99_2400_ub":round(u99,6),"cp95_2400_lb":round(l95,6),"cp95_2400_ub":round(u95,6),"cp99_u1200_lb":round(l_u,6),"cp99_s1200_lb":round(l_s,6),"claimed_time_log2":15.84108,}
def main():
 req=json.loads(sys.stdin.read());eid,trials=req["experiment_id"],req["trials"];P=stgp();out=[]
 def one(fn):
  for tr in trials:ma,mb,obs=fn(tr["seed"])if not tr["trial"]else(None,None,None);out.append({"trial":tr["trial"],"message_a_hex":ma.hex()if ma else None,"message_b_hex":mb.hex()if mb else None,**({"observations":obs}if obs else{})})
 if eid.startswith("r5-e2e-live-batch-"):
  for tr in trials:res,comps,r2h,mc=se2e(tr['seed'],P)if tr['trial']<3 else(None,0,0,0);out.append({'trial':tr['trial'],'message_a_hex':res[0].hex()if res else None,'message_b_hex':res[1].hex()if res else None,**({'observations':{'comps':comps,'r2_hits':r2h,'m':mc,'under_cap':comps<=58700}}if tr['trial']<3 else{})})
 elif eid=="r5-stage-p-zero-advice":
  def rp(sd):
   Ar=list(UP("<25Q",S2(bytes.fromhex(sd)).digest(200)));C=cpr_(Ar);D=[C[(x+4)%5]^r64(C[(x+1)%5],1)for x in R5];TA=[Ar[x+5*y]^D[x]for y in R5 for x in R5];Ct=cpr_(TA);Cr=[0]*5
   for x in R5:
    for z in U:
     if(Ct[x]>>z)&1:
      for t in R5:Cr[t]^=r64(P.ic_[(t-x)%5],z)
   Dr=[Cr[(x+4)%5]^r64(Cr[(x+1)%5],1)for x in R5];assert[TA[x+5*y]^Dr[x]for y in R5 for x in R5]==Ar;assert P.w3==19 and P.mw_==127 and P.es==(6,57,14,71,41)and P.bm9==0xea2049 and P.cod==51 and P.ne==6;ma,mb,comps,r2h,_,att=lhit(sd,P)
   return ma,mb,{"theta_inv_exact":True,"core_rank_0idx":P.rank,"core_w3":P.w3,"core_min_w1":P.mw_,"m9_codim":P.cod,"n_ext_cands":P.ne,"n_hull_cands":P.nc,"comps":comps,"r2_hits":r2h,"attempts":att}
  one(rp)
 elif eid=="r5-wordram256-kernel-audit":
  def rw(sd):
   R,obs=waud(sd);vc=[0]
   def vmf(b4,cb3):
    if vc[0]>=8:return None
    bds,ops=vr2(R,b4,cb3);assert ops<=1650;vc[0]+=1;return bds
   ma,mb,_,_,_,_=lhit(sd,P,vmf,3);obs["vm_r2_batches_audited"]=vc[0];return ma,mb,obs
  one(rw)
 elif eid=="r5-algebraic-lemmas-and-stats":
  def rl(sd):obs=lm_();ma,mb,comps,r2h,_,att=lhit(sd,P);obs["comps"],obs["r2_hits"],obs["attempts"]=comps,r2h,att;return ma,mb,obs
  one(rl)
 else:raise ValueError(f"unknown experiment_id: {eid}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
