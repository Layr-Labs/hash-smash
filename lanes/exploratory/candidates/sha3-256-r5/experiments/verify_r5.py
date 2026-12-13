"""5-round prefix SHA3-256 collision verifier (v2.2, 17.28772 bits; zero stored subspaces/messages).
11 python-message-pairs-v1 experiments: r5-e2e-live-batch-0..7 (24 unselected live trials, CAP=160k),;r5-stage-p-zero-advice, r5-wordram256-kernel-audit (16-reg 7-prim VM, 12 kernels), r5-algebraic-lemmas-and-stats."""
import hashlib as hl,heapq as hq,json,math,struct as st_,sys
from types import SimpleNamespace as NS
rg,en=range,enumerate;R4,R5,R7,R8,R25,R32,R64=rg(4),rg(5),rg(7),rg(8),rg(25),rg(32),rg(64);M64,M2,MK7,M1K=(1<<64)-1,(1<<256)-1,(1<<128)-1,(1<<1080)-1;C5,CW,IOR,LN=1355,160000*1355,14000,0xFFFC;RHO=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PID=tuple(y+5*((2*x+3*y)%5)for y in R5 for x in R5);PIX,PIY=[0]*25,[0]*25
for _y in R5:
 for _x in R5:_p=PID[_x+5*_y];PIX[_p],PIY[_p]=_x,_y
PAX=[[PIX[bx+5*by]for by in R5]for bx in R5];POF=[[(64-RHO[PIX[bx+5*by]+5*bx])&63 for by in R5]for bx in R5]
RC24=(1,0x8082,0x800000000000808A,0x8000000080008000,0x808B,0x80000001,0x8000000080008081,0x8000000000008009,0x8A,0x88,0x80008009,0x8000000A,0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008);RC=RC24[:5]
VL=(0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,2,-1,-1,-1,3,3,-1,-1,3,-1,3,-1,4,4,4,4);CHI5=tuple(sum((((v>>x)&1)^((1-((v>>((x+1)%5))&1))&((v>>((x+2)%5))&1)))<<x for x in R5)for v in R32);KB10=((2,8,16),(4,16,1),(8,1,2),(16,2,4),(1,4,8),(2,16,12),(1,4,24),(4,16,3),(2,8,17),(1,8,6));YIN_Q=tuple(16*i*i for i in rg(24))
BM=tuple((MK7,sum(1<<k for k in rg(128)if not ((k>>i)&1)),sum(1<<k for k in rg(128)if(k>>i)&1))for i in R7)
def ctz(x):return(x&-x).bit_length()-1
def bc(x):return x.bit_count()
def r64(x,r):r&=63;return(((x<<r)|(x>>(64-r)))&M64)if r else(x&M64)
def r5(A,y,z):b=5*y;return((A[b]>>z)&1)|(((A[b+1]>>z)&1)<<1)|(((A[b+2]>>z)&1)<<2)|(((A[b+3]>>z)&1)<<3)|(((A[b+4]>>z)&1)<<4)
def xs(vs,m):
 v=0
 while m:b=ctz(m);m&=m-1;v^=vs[b]
 return v
def par(a,m):return(a&m).bit_count()&1
def chi_bz(a,b):return all((((a>>((x+1)%5))&1)&((b>>((x+2)%5))&1))^(((b>>((x+1)%5))&1)&((a>>((x+2)%5))&1))==0 for x in R5)
def cpar(A):return[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in R5]
def ixor(a,b):
 for i in rg(len(b)):a[i]^=b[i]
def u25(v):return[(v>>(64*l))&M64 for l in R25]
def p64(v):return sum(x<<(64*i)for i,x in en(v))
def b17(v):return b"".join(x.to_bytes(8,"little")for x in v)
def apL(A):
 C=cpar(A);D=[C[(x+4)%5]^r64(C[(x+1)%5],1)for x in R5];B=[0]*25
 for i in R25:B[PID[i]]=r64(A[i]^D[i%5],RHO[i])
 return B
def chiI(B,rd=None):
 A=[B[5*y+x]^((~B[5*y+(x+1)%5]&M64)&B[5*y+(x+2)%5])for y in R5 for x in R5]
 if rd is not None:A[0]^=RC24[rd]
 return A
def kecp(st,rounds):
 A=list(st)
 for rd in rg(rounds):A=chiI(apL(A),rd)
 return A
def sha3_r5(msg):
 st=[int.from_bytes(msg[8*i:8*i+8],"little")for i in rg(17)]+[0]*8;st=kecp(st,5);b2=msg[136:271]+b"\x86"
 for i in rg(17):st[i]^=int.from_bytes(b2[8*i:8*i+8],"little")
 return b"".join(kecp(st,5)[i].to_bytes(8,"little")for i in R4)
def bpL(am,bx,by,bz):
 bp=bx+5*by;ax,ay=PIX[bp],PIY[bp];az=(bz-RHO[ax+5*ay])&63;am[ax+5*ay]^=1<<az;xm,xp,zm=(ax+4)%5,(ax+1)%5,(az-1)&63
 for yy in R5:am[xm+5*yy]^=1<<az;am[xp+5*yy]^=1<<zm
def r4_bad(b1,cb3):B3=apL(chiI(apL(chiI(b1,1)),2));B4=apL([chiI(B3,3)[l]^chiI([B3[i]^cb3[i]for i in R25],3)[l]for l in R25]);return((~B4[4]&M64)&(B4[0]|B4[1]|B4[2]|B4[3]))|(B4[0]&(~B4[2]&M64))|(B4[1]&(~B4[3]&M64))
def gred(piv,v):
 while v:
  p=ctz(v)
  if p in piv:v^=piv[p]
  else:break
 return v
def gadd(piv,v):
 v=gred(piv,v)
 if v:piv[ctz(v)]=v;return 1
 return 0
def grhs(piv,row,msk,comb=0,pc=None):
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
def ginc(piv,vecs,lim=99):
 tp,add={},0
 for v in vecs:
  r=gred(piv,v)
  while r:
   p=ctz(r)
   if p in piv:r^=piv[p]
   elif p in tp:r^=tp[p]
   else:
    tp[p]=r;add+=1
    if add>=lim:return lim
    break
 return add
def grref(piv):
 ks=sorted(piv,reverse=True)
 for p in ks:
  pv=piv[p]
  for q in ks:
   if q<p and((piv[q]>>p)&1):piv[q]^=pv
 return piv
def gnull(piv,n,cap=128):
 grref(piv);out=[]
 for c in rg(n):
  if c in piv:continue
  if len(out)==cap:break
  out.append((1<<c)|sum(1<<p for p,pv in piv.items()if p<c and((pv>>c)&1)))
 return out
def rvec(piv,n,vecs,cap=999):
 out=[]
 for c in rg(n):
  if c in piv:continue
  if len(out)==cap:break
  v=list(vecs[c])
  for p,pv in piv.items():
   if p<c and((pv>>c)&1):ixor(v,vecs[p])
  out.append(v)
 return out
def sxor(vals):
 out=[0]*(1<<len(vals))
 for p,vp in en(vals):
  bit=1<<p
  for m in rg(bit):out[m|bit]=out[m]^vp
 return out
def pcut(rows,B1s,n):
 piv={}
 for y,z,h1l,h2l in rows:
  by=5*y;bf=[sum(1<<i for i in rg(n)if(B1s[i][x+by]>>z)&1)for x in R5]
  if h1l:
   bh=-1
   for h in h1l:
    if not gred(piv,xs(bf,h)):bh=-2;break
    if bh<0:bh=h
   if bh>=0:gadd(piv,xs(bf,bh))
  else:
   ba,best=99,None
   for h1,h2 in h2l:
    f1,f2=xs(bf,h1),xs(bf,h2);add=ginc(piv,(f1,f2),ba)
    if add<ba:
     ba,best=add,(f1,f2)
     if ba==0:break
   if best:gadd(piv,best[0]);gadd(piv,best[1])
 return piv
def nway(NW):
 LM=(1<<(64*NW))-1;RL,RH=[0]*64,[0]*64
 for r in R64:lo=((1<<(64-r))-1)if r else M64;hi=M64^lo;RL[r]=sum(lo<<(64*k)for k in rg(NW));RH[r]=sum(hi<<(64*k)for k in rg(NW))
 RCN=[sum(RC[rd]<<(64*k)for k in rg(NW))for rd in R5]
 def rnw(x,r):return(((x&RL[r])<<r)|((x&RH[r])>>(64-r)))if r else x
 def Lnw(A):
  C=cpar(A);D=[C[(x+4)%5]^rnw(C[(x+1)%5],1)for x in R5];B=[0]*25
  for i in R25:B[PID[i]]=rnw(A[i]^D[i%5],RHO[i])
  return B
 def cnw(B,rd):A=[B[5*y+x]^((LM^B[5*y+(x+1)%5])&B[5*y+(x+2)%5])for y in R5 for x in R5];A[0]^=RCN[rd];return A
 return LM,rnw,Lnw,cnw
def lut4():mx=[sum(1<<l for l in rg(256)if(l>>a)&1)for a in R8];mxx=[[mx[a]&mx[b]for b in R8]for a in R8];p28=[mxx[a][b]for a in R8 for b in rg(a+1,8)];return[xs(mx[:4],m)for m in rg(16)],[xs(mx[4:],m)for m in rg(16)],[[xs(p28[4*g:4*g+4],m)for m in rg(16)]for g in R7],mxx
def stage_p():
 invc=[1,0,0,0,0]
 for _ in rg(191):invc=[invc[x]^invc[(x+4)%5]^r64(invc[(x+1)%5],1)for x in R5]
 tinv=[[r64(invc[(t-x)%5],z)for t in R5]for x in R5 for z in R64];d2c=[[tinv[(x<<6)+z][t]^((1<<z)if t==x else 0)for t in R5]for x in R5 for z in R64];SOLS=[[[]for _ in R32]for _ in R32]
 for d in R32:
  for v in R32:SOLS[d][CHI5[v]^CHI5[v^d]].append(v)
 cout,cwt,pre,mw1,ceq=[],[0]*32,[[]for _ in R32],[9]*32,[[[]for _ in R32]for _ in R32]
 for d in R32:
  outs=[o for o in R32 if SOLS[d][o]];cout.append(outs);w=(len(outs)-1).bit_length();cwt[d]=w
  for o in outs:
   pre[o].append(d);mw1[o]=min(mw1[o],w);ss=SOLS[d][o];pv={}
   for s in ss:gadd(pv,s^ss[0])
   ceq[d][o]=[(m,par(ss[0],m))for m in gnull(pv,5)]
 for o in R32:pre[o].sort(key=lambda d:cwt[d])
 allow,bbit,a1f,ha1=[[0]*32 for _ in rg(2)],[[1]*5]+[[0]*5 for _ in rg(31)],[[0]*5 for _ in R32],[[1]*5]+[[0]*5 for _ in rg(31)];pok=[[[3,3]]+[[0,0]for _ in rg(31)]for _ in rg(2)]
 for d in rg(1,32):
  for b in R32:
   o=CHI5[b]^CHI5[b^d];bit=1<<(d+(((b>>3)&1)<<5)+(((b>>4)&1)<<6));allow[0][o]|=bit
   if cwt[d]!=4:allow[1][o]|=bit
   for x in R5:bbit[o][x]|=1<<((d>>x)&1)
 for o in rg(1,32):
  for ban in(0,1):
   m3=m4=0;a=allow[ban][o]
   for v4 in(0,1):
    for v3 in(0,1):
     dm=(a>>(32*v3+64*v4))&0xFFFFFFFF
     if dm&0x00FF00FF:m3|=1<<v3
     if dm&0xFF00FF00:m3|=1<<(2|v3)
     if dm&0x0000FFFF:m4|=1<<v4
     if dm&0xFFFF0000:m4|=1<<(2|v4)
   pok[ban][o]=[m3,m4]
  for d in pre[o]:
   for ax in R5:
    if len({(CHI5[v]>>ax)&1 for v in SOLS[d][o]})==2:a1f[o][ax]|=1<<d
  a=allow[0][o];m32=(a|(a>>32)|(a>>64)|(a>>96))&0xFFFFFFFF
  for ax in R5:ha1[o][ax]=1 if(a1f[o][ax]&m32)else 0
 w2k,w2f=[[]for _ in R32],[[[[0,0]for _ in R8]for _ in R32]for _ in R32]
 for d in rg(1,32):
  if cwt[d]!=2:continue
  K=[u for u in R32 if chi_bz(d,u)];ks=[m for m in rg(1,32)if sum(1 for u in K if not par(u,m))==4 and all(chi_bz(a,b)for a in K if not par(a,m)for b in K if not par(b,m))][:8];w2k[d]=ks
  for o in cout[d]:
   for ki,km in en(ks):
    for rc in(0,1):
     sub=[v for v in SOLS[d][o]if par(v,km)==rc]
     if sub:w2f[d][o][ki][rc]=sum(1<<ax for ax in R5 if len({(CHI5[v]>>ax)&1 for v in sub})==2)
 kbf=[[sum(1<<ax for ax in R5 if len({(CHI5[b]>>ax)&1 for b in R32 if(par(b,m0)|(par(b,m1)<<1)|(par(b,m2)<<2))==cs})==2)for cs in R8]for m0,m1,m2 in KB10];d0p,rcap=[[[]for _ in R64]for _ in R5],[[]for _ in rg(320)]
 for y in(3,4):
  for x in R5:
   ln=x+5*y;yp,off=(2*x+3*y)%5,RHO[ln]
   for z in R64:
    if ln>=17 or(x==1 and y==3 and z>=56):r=(yp<<6)+((z+off)&63);d0p[x][z].append((r,y));rcap[r].append((y,x,z))
 cpairs=[(d0p[x][z][0][0],d0p[x][z][1][0],d0p[x][z][0][1]-3,d0p[x][z][1][1]-3,x+15,x+20,z)for x in R5 for z in R64 if len(d0p[x][z])==2];drho=[RHO[6*x]for x in R5];pair_ok=[[(p//5!=q//5)and bool((set(cout[1<<(p%5)])&set(cout[1<<(q%5)]))-{0})for q in R25]for p in R25]
 de=[(x,a,b,PID[x+5*a],PID[x+5*b],RHO[x+5*a],RHO[x+5*b],(RHO[x+5*b]-RHO[x+5*a])&63)for x in R5 for y1 in R5 for y2 in rg(y1+1,5)for a,b in((y1,y2),(y2,y1))];nde=len(de);adj,pred,adr=[[]for _ in rg(nde)],[[]for _ in rg(nde)],[[[]for _ in R64]for _ in rg(nde)]
 for i in rg(nde):
  for j in rg(nde):
   if(i>>1)!=(j>>1)and pair_ok[de[i][4]][de[j][3]]:adj[i].append(j);pred[j].append(i);adr[i][de[j][7]].append(j)
 def vl_wt(n0,n1,n2,n3,act):
  w4=0
  while act:
   z=ctz(act);act&=act-1;w=VL[((n0>>z)&1)|(((n1>>z)&1)<<1)|(((n2>>z)&1)<<2)|(((n3>>z)&1)<<3)|16]
   if w<0 or w4+w>4:return-1
   w4+=w
  return w4
 seen_c,best_c=set(),[]
 for e1 in rg(nde):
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
      if(e4>>1)in(e0>>1,e1>>1,e2>>1)or not pair_ok[de[e4][4]][de[e0][3]]:continue
      ku=tuple(sorted((e0>>1,e1>>1,e2>>1,e3>>1,e4>>1)))
      if ku in seen_c:continue
      es,bzs,b3m=(e0,e1,e2,e3,e4),(bz0,bz1,bz0,(bz0+de[e3][7])&63,bz4),{}
      for t in R5:
       for p in(de[es[t]][4],de[es[(t+1)%5]][3]):b3m[(p//5,bzs[t])]=b3m.get((p//5,bzs[t]),0)^(1<<(p%5))
      rows=[(y,z,mm)for(y,z),mm in b3m.items()if mm]
      if sum(bc(mm)for _,_,mm in rows)!=10:continue
      w3=sum(cwt[mm]for _,_,mm in rows)
      if w3>19:continue
      seen_c.add(ku);nr,opts=len(rows),[]
      for y,z,mm in rows:
       ro=[]
       for o in cout[mm]:
        b4=[0]*5
        for x in R5:
         if(o>>x)&1:
          xp,xm=(x+1)%5,(x+4)%5;b4[xp]^=1<<((z+drho[xp])&63);b4[xm]^=1<<((z+1+drho[xm])&63)
          if x==y:b4[x]^=1<<((z+drho[x])&63)
        ro.append(tuple(b4))
       opts.append(ro)
      suf=[[0]*5 for _ in rg(nr+1)]
      for i in rg(nr-1,-1,-1):
       for b4 in opts[i]:
        for x in R5:suf[i][x]|=b4[x]
       for x in R5:suf[i][x]|=suf[i+1][x]
      def dfs(chk0):
       res,stk=(False if chk0 else 0),[(0,0,0,0,0,0)]
       while stk:
        sp,s0,s1,s2,s3,s4=stk.pop()
        if sp==nr:
         if chk0:
          if not (s0|s1|s2|s3|s4):return True
         elif not ((s0|s1|s2|s3)&~s4):
          w4=vl_wt(s0,s1,s2,s3,s4)
          if w4>=0:res+=16>>w4
         continue
        sf=suf[sp+1];ch=sf[0]|sf[1]|sf[2]|sf[3]|sf[4]
        for b0,b1,b2,b3,b4 in opts[sp]:
         n0,n1,n2,n3,n4=s0^b0,s1^b1,s2^b2,s3^b3,s4^b4
         if chk0:
          if not ((n0&~sf[0])|(n1&~sf[1])|(n2&~sf[2])|(n3&~sf[3])|(n4&~sf[4])):stk.append((sp+1,n0,n1,n2,n3,n4))
         elif not (((n0|n1|n2|n3)&~n4)&~ch)and vl_wt(n0,n1,n2,n3,n4&~ch)>=0:stk.append((sp+1,n0,n1,n2,n3,n4))
       return res
      if not dfs(True):continue
      psc=dfs(False)
      if psc:
       rm=min(R5,key=lambda i:es[i]);cc=(psc<<(20-w3),w3,tuple(es[(rm+i)%5]for i in R5))
       if len(best_c)<16 or cc[0]>best_c[-1][0]:best_c=sorted(best_c+[cc],key=lambda c:-c[0])[:16]
 bz=(0,10,21,32,42,53)
 def ehalf(off,wo,ko):
  res=[(0,0,())]
  for s,lim in en((5,7,9,11,13)):res=[(w+wo[off+s][a],k^ko[off+s][a],tup+(a,))for w,k,tup in res for a in rg(9)if w+wo[off+s][a]<=lim]
  return res
 win=None
 for rank,(_,w3,es)in en(best_c):
  az=[0]*5
  for t in rg(1,5):az[t]=(az[t-1]+de[es[t-1]][6]-de[es[t]][5])&63
  pts=[p for t in R5 for p in((de[es[t]][0],de[es[t]][1],az[t]),(de[es[t]][0],de[es[t]][2],az[t]))];wo,ko,d2o,xb=[[0]*9 for _ in rg(10)],[[0]*9 for _ in rg(10)],[[[0]*5 for _ in rg(9)]for _ in rg(10)],[[[]for _ in rg(9)]for _ in rg(10)]
  for i,(px,py,pz)in en(pts):
   for k in rg(9):
    din=pre[1<<px][k];wo[i][k]=cwt[din];c2,d2=[0]*5,[0]*5
    for bx in R5:
     if(din>>bx)&1:bp=bx+5*py;ax,ay=PIX[bp],PIY[bp];azi=(pz-RHO[ax+5*ay])&63;col=(ax<<6)+azi;xb[i][k].append((ax+5*ay,azi));ixor(c2,tinv[col]);ixor(d2,d2c[col])
    d2o[i][k]=d2;ko[i][k]=sum(((((c2[0]>>z)&1)|(((c2[1]>>z)&1)<<1)|(((c2[2]>>z)&1)<<2)|(((c2[3]>>z)&1)<<3)|(((c2[4]>>z)&1)<<4))<<(5*s))for s,z in en(bz))
  tbl={}
  for w,key,tup in ehalf(0,wo,ko):tbl.setdefault(key,[]).append((w,tup))
  bw1,bks,cb3,ca2=999,None,None,None
  for w,key,rtup in ehalf(5,wo,ko):
   for lw,ltup in tbl.get(key,()):
    if lw+w>24:continue
    ks=ltup+rtup;d=[0]*5
    for i in rg(10):ixor(d,d2o[i][ks[i]])
    if(d[0]|d[1]|d[2]|d[3]|d[4]).bit_count()>13:continue
    X=[0]*25
    for i in rg(10):
     for ln,azi in xb[i][ks[i]]:X[ln]^=1<<azi
    a2=[X[x+5*y]^d[x]for y in R5 for x in R5];m1=sum(mw1[r5(a2,y,z)]for y in R5 for z in R64 if r5(a2,y,z))
    if m1<bw1:
     bw1,bks,ca2=m1,ks,a2;a3=[0]*25
     for px,py,pz in pts:a3[px+5*py]|=1<<pz
     cb3=apL(a3)
  if bw1<=128:win=(rank,w3,es,pts,bks,bw1,cb3,ca2);break
 rank,w3,es,pts,ks,bw1,cb3,ca2=win;act_s=[[r5(ca2,y,z)for z in R64]for y in R5];eqs,ea2,el=[],[],[]
 for i,(x3,y3,z3)in en(pts):
  for m5,rv in ceq[pre[1<<x3][ks[i]]][1<<x3]:
   eqs.append((y3,z3,m5,rv));a2m=[0]*25
   for bx in R5:
    if(m5>>bx)&1:bpL(a2m,bx,y3,z3)
   ea2.append(a2m);el.append([l for l in R25 if a2m[l]])
 ar=[]
 for y in R5:
  for z in R64:
   mm=act_s[y][z]
   if not mm:continue
   cands=[d for d in pre[mm]if cwt[d]==mw1[mm]];linvs,r1s=[],[]
   for d in cands:
    dst,dout=[0]*25,[0]*5
    for bx in R5:
     if(d>>bx)&1:ax,ay,azi=PAX[bx][y],bx,(z+POF[bx][y])&63;dst[ax+5*ay]^=1<<azi;ixor(dout,d2c[(ax<<6)+azi])
    for yy in R5:
     for t in R5:dst[t+5*yy]^=dout[t]
    linvs.append(dst);r1s.append([((PAX[ctz(m5)][y]<<6)+((z+POF[ctz(m5)][y])&63),ctz(m5))for m5,_ in ceq[d][mm]if bc(m5)==1])
   ar.append((y,z,mm,cands,linvs,r1s))
 h2p=[(h1,h2)for h1 in rg(1,32)for h2 in rg(h1+1,32)if(h1^h2)>h2];sh1,sh2=[0]*32,[0]*32
 for mm in rg(1,32):
  def islin(v0):return all(not par(CHI5[a]^CHI5[b]^CHI5[a^b]^CHI5[0],mm)for a in v0 for b in v0)
  for h in rg(1,32):
   if islin([u for u in R32 if not par(u,h)]):sh1[mm]|=1<<h
  for pi,(h1,h2)in en(h2p):
   if islin([u for u in R32 if not (par(u,h1)or par(u,h2))]):sh2[mm]|=1<<pi
 prd,eqr=[],[[]for _ in rg(24)]
 for y in R5:
  for z in R64:
   if act_s[y][z]:continue
   er=[(e,mm)for e in rg(24)if(mm:=r5(ea2[e],y,z))]
   if er:
    rid=len(prd);prd.append((y,z,er))
    for e,mm in er:eqr[e].append((rid,mm))
 FH1,FH2=(1<<32)-1,(1<<len(h2p))-1;curb,bm9,tops=[(0,0)],0,{}
 for m in rg(1,13):
  nb=[]
  for bm,bcod in curb:
   bh1,bh2,bcr,tbm={},{},{},bm
   while tbm:
    e=ctz(tbm);tbm&=tbm-1
    for r,rm in eqr[e]:nh1=bh1.get(r,FH1)&sh1[rm];bh1[r]=nh1;nh2=bh2.get(r,FH2)&sh2[rm];bh2[r]=nh2;bcr[r]=1 if nh1 else(2 if nh2 else 3)
   rem=(~bm)&0xFFFFFF
   while rem:
    e=ctz(rem);rem&=rem-1;tot=bcod
    for r,rm in eqr[e]:nh1=bh1.get(r,FH1)&sh1[rm];tot+=(1 if nh1 else(2 if(bh2.get(r,FH2)&sh2[rm])else 3))-bcr.get(r,0)
    nb.append((tot,bm|(1<<e)))
  nb.sort(key=lambda x:x[0]);sm,nx=set(),[]
  for c,mk in nb:
   if mk not in sm:
    sm.add(mk);nx.append((mk,c))
    if len(nx)==16:break
  curb=nx
  if m==9:bm9=curb[0][0]
  if m in(10,11,12):tops[m]=list(curb)
 ef=[e for e in rg(24)if(bm9>>e)&1];er=[e for e in rg(24)if not ((bm9>>e)&1)];ec=[x for m in(10,11,12)for x in([[e for e in rg(24)if((mk^bm9)>>e)&1]for mk,_ in tops[m]if(mk&bm9)==bm9][:2])]
 def prows(elst):
  es_,res=set(elst),[]
  for y,z,er_ in prd:
   h1,h2,any_e=FH1,FH2,False
   for e,mm in er_:
    if e in es_:any_e=True;h1&=sh1[mm];h2&=sh2[mm]
   if any_e:h1l=[h for h in rg(1,32)if(h1>>h)&1];res.append((y,z,h1l,[]if h1l else[h2p[i]for i in rg(len(h2p))if(h2>>i)&1]))
  return res
 CMB=[sum(1<<(((x+5*y)<<6)+z)for y in R4 if(x+5*y)<16 or(x+5*y==16 and z<56))for x in R5 for z in R64]
 def _bmb(bx,by,bz):ax,az=PAX[bx][by],(bz+POF[bx][by])&63;ln=ax+5*bx;return CMB[(((ax+4)%5)<<6)+az]^CMB[(((ax+1)%5)<<6)+((az-1)&63)]^((1<<((ln<<6)+az))if ln<16 or(ln==16 and az<56)else 0)
 BMB=[[[_bmb(bx,by,bz)for bz in R64]for by in R5]for bx in R5]
 return NS(invc=invc,rank=rank,w3=w3,es=es,mw1=bw1,nc=len(best_c),bm9=bm9,cod=51,ne=len(ec),cb3=cb3,acts=act_s,eqs=eqs,ea2=ea2,el=el,ar=ar,ef=ef,er=er,e2r={e:ri for ri,e in en(er)},ec=ec,fr=prows(ef),xr=[prows(x)for x in ec],ceq=ceq,cwt=cwt,allow=allow,bbit=bbit,a1f=a1f,ha1=ha1,pok=pok,w2k=w2k,w2f=w2f,kbf=kbf,cp=cpairs,rc=rcap,lut4=lut4(),nw64=nway(64),cmb=CMB,bmb=BMB,)
def solve_e2e(seed_hex,P,rf=None):
 s32,tw,CL=bytes.fromhex(seed_hex),[11034590],CW-IOR
 def ov(x):return tw[0]+x>CL
 LM64,rnw64,L64,chi64=P.nw64;m1s=[st_.unpack("<768Q",hl.shake_256(s32+bytes([k])).digest(6144))for k in R4];tw[0]+=46*12600+384*3200;top=[]
 for b64 in rg(24):
  c0=c1=0;m64=[]
  for s in R64:i=64*b64+s;v0,v1=m1s[i&3][2*(i>>2)],m1s[i&3][2*(i>>2)+1];c0|=v0<<(64*s);c1|=v1<<(64*s);m64.append((v0,v1))
  st=[c0,c1]+[0]*23
  for rd in R5:st=chi64(L64(st),rd)
  for s in R64:
   sh=64*s;o=[(st[l]>>sh)&M64 for l in rg(16,25)];dec=200-(((~(o[1]^o[6])&M64)|r64(~(o[3]^o[8])&M64,14)).bit_count()+(~(o[2]^o[7])&M64).bit_count()+((~((0x86^(o[0]>>56))^(o[5]>>56)))&255).bit_count())
   if len(top)<8 or dec>top[-1][0]:top=sorted(top+[(dec,[m64[s][0],m64[s][1]]+[0]*23,[(st[l]>>sh)&M64 for l in R25])],key=lambda t:-t[0])[:8]
 cb,cp=hl.shake_256(s32+b"\x04").digest(65536),[0];tw[0]+=6600
 def nu8():
  p=cp[0];cp[0]=p+1
  if p>0 and(p%136)==0:tw[0]+=6600
  return cb[p]
 def rmod(n):
  r=nu8()&15
  while r>=n:r-=n
  return r
 ar,na=P.ar,len(P.ar);baseA,vrows=[0]*25,[]
 for i,(_,_,_,cands,linvs,_)in en(ar):
  if len(cands)<=1:ixor(baseA,linvs[0])
  else:vrows.append(i)
 def ecap(A1d,cdiff,rban=None):
  b0=b1=0
  for i,(r0,r1,x0,x1,_,_,_)in en(P.cp):
   d0,d1,cd=r5(A1d,r0>>6,r0&63),r5(A1d,r1>>6,r1&63),cdiff[i];m0,m1=P.pok[0][d0][x0],P.pok[0][d1][x1]
   if cd:m1=((m1&5)<<1)|((m1&10)>>1)
   if not (m0&m1):
    b0+=1
    if rban is None:return b0,b1
    continue
   q0,q1=P.pok[1][d0][x0],P.pok[1][d1][x1]
   if cd:q1=((q1&5)<<1)|((q1&10)>>1)
   if q0&q1:continue
   b1+=1
   if rban is not None:
    if m0&q1:rban[r0]=0
    elif q0&m1:rban[r1]=0
    else:rban[r0]=rban[r1]=0
  return b0,b1
 def scA(A1d,tc,cdiff):
  nz=w3=0
  for y in R5:a0,a1,a2,a3,a4=A1d[5*y:5*y+5];nz+=(a0|a1|a2|a3|a4).bit_count();w3+=((a0|a1)&(a1|a2)&(a2|a3)&(a3|a4)&(a4|a0)).bit_count()
  if 320-nz>28:return None
  b0,b1=ecap(A1d,cdiff)
  if b0>0:return None
  cols={}
  for i in rg(na):
   for col,ay in ar[i][5][tc[i]]:cols.setdefault(col,[]).append(ay)
  dr1=sum(1 for col,ays in cols.items()if len(ays)>=2 and sum(1 for ay in ays if(d:=r5(A1d,ay,col&63))and not P.ha1[d][col>>6])>=2);return(nz<<1)+w3+6*b1+(dr1<<10)
 def sat_solve(A1d,C1,pad,rban,cnf):
  D0d=[[(64*x+z)<<1 for z in R64]for x in R5];C0d=[[(320+64*x+z)<<1 for z in R64]for x in R5];nv=640;B0d=[[[0]*64 for _ in R5]for _ in R5]
  for y in R5:
   for x in R5:
    ln=x+5*y;xp,yp,off=y,(2*x+3*y)%5,RHO[ln]
    for z in R64:
     zp=(z+off)&63
     if ln>=17 or(x==1 and y==3 and z>=56):B0d[xp][yp][zp]=D0d[x][z]
     else:B0d[xp][yp][zp]=nv<<1;nv+=1
  D0m=[[LN]*64 for _ in R5]
  for x in R5:
   for z in R64:
    if x>=2 or(x==1 and z>=56):D0m[x][z]=nv<<1;nv+=1
  cb3,cb4=[[LN]*64 for _ in R5],[[LN]*64 for _ in R5]
  for r in rg(320):
   for y,x,z in P.rc[r]:
    if D0m[x][z]!=LN:ln=x+5*y;(cb3 if y==3 else cb4)[r>>6][r&63]=D0m[x][z]^(((C1[ln-17]>>z)&1)if ln>=17 else((pad>>(z-56))&1))
  fz,fo=[0]*5,[0]*5
  for r in rg(320):
   do=r5(A1d,r>>6,r&63)
   for xp,dx,dz in P.rc[r]:
    bm=P.bbit[do][xp]
    if bm==1:fz[dx]|=1<<dz
    elif bm==2:fo[dx]|=1<<dz
  brs,iu=[],[]
  for r in rg(320):
   y,z=r>>6,r&63;do=r5(A1d,y,z);ls=[B0d[x][y][z]for x in R5]+[cb3[y][z],cb4[y][z]]
   if do==0:
    brs.append(None)
    for x in R5:
     if ls[x]<LN:iu.append(ls[x]^1)
   else:
    ban,fkm=rban[r],MK7
    for xp,dx,dz in P.rc[r]:
     if(fz[dx]>>dz)&1:fkm&=BM[xp][1]
     if(fo[dx]>>dz)&1:fkm&=BM[xp][2]
    if ban and not (P.allow[1][do]&fkm):ban=0
    am,nf=P.allow[ban][do],cnf[r]
    if nf:
     fm=0xFFFFFFFF
     for ax in R5:
      if(nf>>ax)&1:fm&=P.a1f[do][ax]
     f128=fm|(fm<<32)|(fm<<64)|(fm<<96)
     if am&f128&fkm:am&=f128
     elif ban and(P.allow[0][do]&f128&fkm):am=P.allow[0][do]&f128
    for i,mk,sh in((5,BM[5][1],32),(6,M64,64)):
     if ls[i]==LN:am=(am|(am>>sh))&mk;am|=am<<sh
    brs.append([am,ls])
  for _ in rg(2):
   dg=[0]*nv
   for br in brs:
    if br is None:continue
    am,ls=br
    for i,mk,sh in((6,M64,64),(5,BM[5][1],32)):
     if ls[i]!=LN and(am&mk)==((am>>sh)&mk):ls[i]=LN
     if ls[i]!=LN:dg[ls[i]>>1]+=1
   for br in brs:
    if br is None:continue
    for i,mk,sh in((5,BM[5][1],32),(6,M64,64)):
     if br[1][i]!=LN and dg[br[1][i]>>1]==1:am=(br[0]|(br[0]>>sh))&mk;br[0]=am|(am<<sh);br[1][i]=LN
  for br in brs:
   if br is not None:br.append([i for i in R7 if br[1][i]!=LN])
  vf,lvl,tp,rk,ria=[0]*nv,[0]*nv,[0]*nv,[0]*nv,[0]*nv;tr,tl,qh,dl,cfl,lcs,ws=[],[],[0],[0],[None],[],[[]for _ in rg(2*nv)]
  def lv(l):f=vf[l>>1]&3;return((f-1)^(l&1))if f else-1
  def enq(l,k,i):
   v,val=l>>1,(l&1)^1;f=vf[v]&3
   if f:return(f-1)==val
   vf[v]=(vf[v]&~7)|(val+1)|(val<<2);lvl[v]=dl[0];tp[v]=len(tr);rk[v]=k;ria[v]=i;tr.append(l);return True
  def bu(am,ac,vs,dr=-1):
   tw[0]+=134;m=am
   for i in ac:
    if i!=dr and vs[i]>=0:m&=BM[i][vs[i]+1]
   return m==0
  def pb(rid):
   br=brs[rid]
   if br is None:return True
   am,ls,ac=br;m=am;vs=[-1]*7
   for i in ac:
    v=lv(ls[i]);vs[i]=v
    if v>=0:m&=BM[i][v+1]
   if not m:
    for i in ac:
     if vs[i]>=0 and bu(am,ac,vs,i):vs[i]=-1
    cfl[0]=[ls[i]^vs[i]for i in ac if vs[i]>=0];return False
   for i in ac:
    if vs[i]<0:
     if not (m&BM[i][2]):enq(ls[i]^1,3,rid)
     elif not (m&BM[i][1]):enq(ls[i],3,rid)
   return True
  tw[0]+=320000
  for u in iu:
   if not enq(u,0,0):return None
  tw[0]+=50000
  for r in rg(320):
   if not pb(r):return None
  tw[0]+=110000;x3,x5,xw,dg=[],[],[[]for _ in rg(nv)],[0]*nv
  def axg(g,lst,off):
   for v in g:dg[v]+=1
   wp=0
   for k in rg(len(g)):
    if wp<2 and not (vf[g[k]]&3):g[wp],g[k]=g[k],g[wp];wp+=1
   gid=off+len(lst);lst.append(g);xw[g[0]].append((gid,0));xw[g[1]].append((gid,1))
  for x in R5:
   for z in R64:axg([C0d[(x+4)%5][z]>>1,C0d[(x+1)%5][(z-1)&63]>>1,D0d[x][z]>>1],x3,0);axg([C0d[x][z]>>1]+[B0d[y][(2*x+3*y)%5][(z+RHO[x+5*y])&63]>>1 for y in rg(3)]+[(D0d[x][z]if(x>=2 or(x==1 and z>=56))else B0d[3][(2*x+9)%5][(z+RHO[x+15])&63])>>1],x5,320)
  go=[[]for _ in rg(nv)]
  for r,br in en(brs):
   if br is not None:
    for i in br[2]:v=br[1][i]>>1;dg[v]+=1;go[v].append(r)
  def prop():
   while qh[0]<len(tr):
    if ov(25000):return-1
    tw[0]+=118;l=tr[qh[0]];qh[0]+=1;v,fl=l>>1,l^1;wl,i=ws[fl],0
    while i<len(wl):
     if ov(25000):return-1
     tw[0]+=104;cid=wl[i];ls=lcs[cid];sl=1 if ls[1]==fl else 0;oth=ls[sl^1]
     if lv(oth)==1:i+=1;continue
     for k in rg(2,len(ls)):
      if lv(ls[k])!=0:nl=ls[k];ls[k]=fl;ls[sl]=nl;wl[i]=wl[-1];wl.pop();ws[nl].append(cid);break
     else:
      i+=1
      if not enq(oth,4,cid):cfl[0]=list(ls[:32]);return 0
    wl,i=xw[v],0
    while i<len(wl):
     gid,sl=wl[i];g=x3[gid]if gid<320 else x5[gid-320];tw[0]+=102 if gid<320 else 134
     for k in rg(2,len(g)):
      vk=g[k]
      if not (vf[vk]&3):g[sl],g[k]=vk,g[sl];wl[i]=wl[-1];wl.pop();xw[vk].append((gid,sl));break
     else:
      i+=1;vo=g[sl^1];fo=vf[vo]&3;p=0
      for k in rg(len(g)):
       if k!=(sl^1):p^=(vf[g[k]]&3)-1
      if not fo:enq((vo<<1)|(p^1),1 if gid<320 else 2,gid if gid<320 else gid-320)
      elif(p^(fo-1))&1:cfl[0]=[(u<<1)|((vf[u]&3)-1)for u in g];return 0
    for rid in go[v]:
     if ov(25000):return-1
     tw[0]+=320
     if not pb(rid):return 0
   return 1
  if prop()<=0 or ov(160000):return None
  tw[0]+=140000;act,hp,an,ab,ai_=[0]*nv,[],0,0,[256]
  for v in rg(nv):
   if dg[v]and not (vf[v]&3):
    if not an:ab=nu8();j=ab&15;an=1
    else:j=ab>>4;an=0
    act[v]=(dg[v]<<2)+(256 if v<320 else 0)+j;hp.append((-act[v],v))
  hq.heapify(hp)
  def bt(tlv):
   if dl[0]<=tlv:return
   lim=tl[tlv];del tl[tlv:]
   while len(tr)>lim:v=tr.pop()>>1;vf[v]&=~3;hq.heappush(hp,(-act[v],v));tw[0]+=40
   qh[0]=lim;dl[0]=tlv
  def bump(v):
   act[v]+=ai_[0]
   if act[v]>60000:
    for i in rg(nv):act[i]>>=4
    ai_[0]=max(1,ai_[0]>>4)
   hq.heappush(hp,(-act[v],v))
  def rsn(pl):
   v=pl>>1;k,i=rk[v],ria[v]
   if k in(1,2):return[(u<<1)|((vf[u]&3)-1)for u in(x3[i]if k==1 else x5[i])if u!=v]
   if k==4:return[x for x in lcs[i]if(x>>1)!=v]
   if k==3:
    am,ls,ac=brs[i];pp=tp[v];vs=[-1]*7;bi=-1
    for j in ac:
     u=ls[j]>>1
     if u==v:bi=j;vs[j]=lv(ls[j])^1
     elif(vv:=lv(ls[j]))>=0 and tp[u]<pp:vs[j]=vv
    for j in ac:
     if j!=bi and vs[j]>=0 and bu(am,ac,vs,j):vs[j]=-1
    return[ls[j]^vs[j]for j in ac if j!=bi and vs[j]>=0]
   return[]
  def srun(mc):
   pr=prop()
   if pr<=0:return pr
   cf=0
   while cf<mc:
    if ov(25000):return-2
    pr=prop()
    if pr<0:return-2
    if pr==0:
     cf+=1
     if dl[0]==0:return 0
     clv,cnt,lc,sn=dl[0],[0],[0],set()
     def al(ls):
      for l in ls:
       vv=l>>1
       if lvl[vv]==0 or vv in sn:continue
       sn.add(vv);tw[0]+=160;bump(vv)
       if lvl[vv]==clv:cnt[0]+=1
       else:lc.append(l)
     al(cfl[0]);idx,pl=len(tr)-1,0
     while cnt[0]>0:
      while idx>=0 and(tr[idx]>>1)not in sn:idx-=1;tw[0]+=20
      if idx<0:break
      pl=tr[idx];idx-=1;sn.remove(pl>>1);cnt[0]-=1
      if cnt[0]==0:break
      al(rsn(pl))
     lc[0]=pl^1;b=0;tw[0]+=620
     if len(lc)>1:bi=max(rg(1,len(lc)),key=lambda i:lvl[lc[i]>>1]);lc[1],lc[bi]=lc[bi],lc[1];b=lvl[lc[1]>>1]
     bt(b)
     if len(lc)==1:enq(lc[0],0,0)
     else:cid=len(lcs);lcs.append(lc);ws[lc[0]].append(cid);ws[lc[1]].append(cid);enq(lc[0],4,cid)
     ai_[0]+=(ai_[0]>>4)+1
    else:
     dv=-1
     while hp:
      _,v=hq.heappop(hp)
      if not (vf[v]&3):dv=v;break
     if dv<0:return 1
     tl.append(len(tr));dl[0]+=1;ph=0 if(dv<320 or(640<=dv<1720))else((vf[dv]>>2)&1)
     if(nu8()&63)==0:ph^=1
     enq((dv<<1)|(ph^1),0,0)
   return-1
  return(B0d,D0d,lv,lvl,bt,enq,bump,lcs,ws,srun)if srun(50)==1 else None
 def extract_v(DM,A1d,B1d,C1,pad,cnf):
  M0=[0]*16+[pad<<56]+list(C1);B0d,B0m=apL(DM),apL(M0);tw[0]+=180000
  if ov(2200000):return 0,None
  piv={}
  for y in R5:
   for z in R64:
    d=r5(B0d,y,z)
    if not d:continue
    for m5,rr in P.ceq[d][r5(A1d,y,z)]:
     row=0
     for bx in R5:
      if(m5>>bx)&1:rr^=(B0m[bx+5*y]>>z)&1;row^=P.bmb[bx][y][z]
     if not grhs(piv,row|((rr&1)<<1080),M1K)[0]:tw[0]+=1240000;return 0,None
  tw[0]+=1860000;grref(piv);fc=[c for c in rg(1080)if c not in piv];dk=min(319,len(fc))
  if dk<170:return 0,None
  fc=fc[:dk]
  for p,pv in piv.items():
   if pv>>1080:M0[p>>6]^=1<<(p&63)
  VT=[0]*1080
  for bi,c in en(fc):VT[c]=1<<bi
  for p,pv in piv.items():VT[p]=xs(VT,pv&M1K&~(1<<p))
  cv=[xs(VT,P.cmb[i])for i in rg(320)]
  def b0v(bx,by,bz):ax,ay=PAX[bx][by],bx;az=(bz+POF[bx][by])&63;ln=ax+5*ay;v=cv[(((ax+4)%5)<<6)+az]^cv[(((ax+1)%5)<<6)+((az-1)&63)];return(v^VT[(ln<<6)+az])if(ln<16 or(ln==16 and az<56))else v
  B0c,wp=apL(M0),{}
  if ov(2200000):return 0,None
  for ps in(0,1):
   for y in R5:
    for z in R64:
     d=r5(B0d,y,z)
     if ps==0 and d==0:
      nf=cnf[(y<<6)+z];bc=r5(B0c,y,z)if nf else 0;rd=[gred(wp,b0v(x,y,z))for x in R5];br,ba=0,99
      for rt,ms in en(KB10):
       if nf and(P.kbf[rt][par(bc,ms[0])|(par(bc,ms[1])<<1)|(par(bc,ms[2])<<2)]&nf)!=nf:continue
       ad=ginc(wp,[xs(rd,m5)for m5 in ms],ba)
       if ad<ba:
        ba,br=ad,rt
        if ad==0:break
      for m5 in KB10[br]:gadd(wp,xs(rd,m5))
     elif ps==1 and P.cwt[d]==2:
      nf=cnf[(y<<6)+z];do=r5(A1d,y,z)if nf else 0;bc=r5(B0c,y,z)if nf else 0;rd=[gred(wp,b0v(x,y,z))for x in R5];ff,bk,bs=False,None,False
      for ki,m5 in en(P.w2k[d]):
       sf=(not nf)or((P.w2f[d][do][ki][par(bc,m5)]&nf)==nf);kr=xs(rd,m5)
       if sf and not gred(wp,kr):ff=True;break
       if bk is None or(sf and not bs):bk,bs=kr,sf
      if not ff and bk is not None:gadd(wp,bk)
  tw[0]+=1240000;dv0=dk-len(wp)
  if dv0<170 or ov(1200000):return 0,None
  grref(wp);VM=[[0]*17 for _ in rg(dk)]
  for mb in rg(1080):
   m,ln,bit=VT[mb],mb>>6,1<<(mb&63)
   while m:bi=ctz(m);m&=m-1;VM[bi][ln]|=bit
  VF=rvec(wp,dk,VM);tw[0]+=1050000;cidx=sorted(wp)[:128];r1e=[(y,z,m5,rr)for y in R5 for z in R64 if P.acts[y][z]for m5,rr in P.ceq[r5(B1d,y,z)][P.acts[y][z]]];cM,rok,lcs=list(M0),False,[]
  def cmk(cm):
   mk=[0]*25
   while cm:
    ei=ctz(cm);cm&=cm-1;y,z,m5,_=r1e[ei]
    for x in R5:
     if(m5>>x)&1:mk[x+5*y]^=1<<z
   return mk
  def r1l(vecs,sub=None):
   out=[]
   for i0 in rg(0,len(vecs),64):
    lm=min(64,len(vecs)-i0);st=[sum((cM[l]^vecs[i0+k][l])<<(64*k)for k in rg(lm))for l in rg(17)]+[sum(cM[l]<<(64*k)for k in rg(lm))for l in rg(17,25)];aw=chi64(L64(st),0)
    if sub is not None:
     for l in R25:aw[l]^=sum(sub[l]<<(64*k)for k in rg(lm))
    bw=L64(aw)
    for k in rg(lm):sh=64*k;out.append([(bw[l]>>sh)&M64 for l in R25])
   return out
  for resc in(0,1):
   if ov(1300000):return 0,None
   A1b=kecp(cM,1);B1b=apL(A1b);B1s=r1l(VF,A1b);tw[0]+=((dv0+3)//4)*1500;p1,pc1,cons,lyz,cb1,Md={},{},[],None,None,(1<<dv0)-1
   for ei,(y,z,m5,rr)in en(r1e):
    by=5*y
    if(y,z)!=lyz:lyz=(y,z);cb1=[sum(1<<bi for bi in rg(dv0)if(B1s[bi][x+by]>>z)&1)for x in R5]
    ok,cm=grhs(p1,xs(cb1,m5)|(((rr^par(r5(B1b,y,z),m5))&1)<<dv0),Md,1<<ei,pc1)
    if not ok:cons.append(cm)
   tw[0]+=470000;lcs=cons[:16]
   if not cons:rok=True;break
   if resc==1 or not cidx:break
   cms=[cmk(cm)for cm in lcs];nc=len(cms);b1c=r1l([VM[ci]for ci in cidx]);tw[0]+=((len(cidx)+3)//4)*(1500+(nc<<8));sp,sr={},{}
   for k,bk in en(b1c):grhs(sp,sum(1<<ci for ci in rg(nc)if sum(((bk[l]^B1b[l])&cms[ci][l]).bit_count()for l in R25)&1),(1<<nc)-1,1<<k,sr)
   rm,ch=(1<<nc)-1,0
   while rm:
    p=ctz(rm)
    if p in sp:rm^=sp[p];ch^=sr[p]
    else:break
   if rm==0 and ch:
    while ch:k=ctz(ch);ch&=ch-1;ixor(cM,VM[cidx[k]])
   else:break
  if not rok:
   brs=None
   for cm in lcs:
    mk,am=cmk(cm),[0]*25
    for by in R5:
     for bx in R5:
      mm=mk[bx+5*by]
      while mm:bz=ctz(mm);mm&=mm-1;bpL(am,bx,by,bz)
    rs=[(y<<6)+z for y in R5 for z in R64 if r5(am,y,z)]
    if rs and(brs is None or len(rs)<len(brs)):brs=rs[:16]
   tw[0]+=55000;return-1,brs
  nin=dv0-len(p1)
  if nin<68:tw[0]+=10000;return nin,None
  grref(p1);VM0=list(cM)
  for p,pv in p1.items():
   if pv>>dv0:ixor(VM0,VF[p])
  Vb,Vd=rvec(p1,dv0,VF,128),rvec(p1,dv0,B1s,128);tw[0]+=350000;return len(Vb),(VM0,DM,Vb,Vd)
 got,umi=None,0
 for att in rg(80):
  if got is not None or ov(2600000):break
  mi=(att>>1)&7;M1,ST1=top[mi][1],top[mi][2];C1=ST1[17:25];pad=0x86^(ST1[16]>>56);cdiff=[(((pad>>(z-56))&1)if l0==16 else((C1[l0-17]>>z)&1))^((C1[l1-17]>>z)&1)for _,_,_,_,l0,l1,z in P.cp];bgsc,A1d,ch=1<<29,None,None
  for _ in rg(16):
   tc,cA=[0]*na,list(baseA)
   for i in vrows:k=rmod(len(ar[i][3]));tc[i]=k;ixor(cA,ar[i][4][k])
   sc=scA(cA,tc,cdiff)
   if sc is not None and sc<bgsc:bgsc,A1d,ch=sc,cA,tc
  tw[0]+=220000
  if A1d is None:continue
  for i in vrows:
   ok,bk,ov_=ch[i],ch[i],ar[i][4][ch[i]]
   for k in rg(len(ar[i][3])):
    if k==ok:continue
    nv=ar[i][4][k];ch[i]=k;sc=scA([A1d[l]^ov_[l]^nv[l]for l in R25],ch,cdiff);ch[i]=ok
    if sc is not None and sc<bgsc:bgsc,bk=sc,k
   if bk!=ok:ixor(A1d,ov_);ixor(A1d,ar[i][4][bk]);ch[i]=bk
  tw[0]+=320000;B1d=[0]*25
  for i in rg(na):
   y,z,d=ar[i][0],ar[i][1],ar[i][3][ch[i]]
   for x in R5:
    if(d>>x)&1:B1d[x+5*y]|=1<<z
  cnf,cols,dead=[0]*320,{},False
  for i in rg(na):
   for col,ay in ar[i][5][ch[i]]:cols.setdefault(col,[]).append(ay)
  for col,ays in cols.items():
   if len(ays)<2:continue
   ax,az,sj,mf,nz=col>>6,col&63,0,999,0
   for j,ay in en(ays[:5]):
    do=r5(A1d,ay,az);a=P.allow[0][do]if do else 1;nf=((P.a1f[do][ax]&((a|(a>>32)|(a>>64)|(a>>96))&0xFFFFFFFF))if do else 1).bit_count()
    if nf==0:nz+=1
    if nf<mf:mf,sj=nf,j
   if nz>=2:dead=True;break
   for j,ay in en(ays[:5]):
    if j!=sj:cnf[(ay<<6)+az]|=1<<ax
  if dead:continue
  rban=[1]*320;ecap(A1d,cdiff,rban);slk=28 if att<16 else(38 if att<32 else 48)
  for r in rg(320):
   if P.rc[r]and(nu8()&127)<slk:rban[r]=0
  if ov(2200000):break
  sr=sat_solve(A1d,C1,pad,rban,cnf)
  if sr is None:continue
  Bv,Dv,lv,slvl,bt,enq,bump,lcs,ws,srun=sr
  for wr in R4:
   if got is not None or ov(6800000):break
   DM=[sum(1<<z for z in rg(56 if ln==16 else 64)if lv(Bv[ln//5][(2*(ln%5)+3*(ln//5))%5][(z+RHO[ln])&63])^lv(Dv[ln%5][z]))for ln in rg(17)]+[0]*8;nin,er=extract_v(DM,A1d,B1d,C1,pad,cnf)
   if nin>=68:
    if ov(850000):break
    kp=pcut(P.fr,er[3],nin);tw[0]+=780000;d0=nin-len(kp)
    if(33 if att<12 else(29 if att<24 else 25))<=d0<=62:got=(er,kp,d0);umi=mi;break
    break
   if nin!=-1 or not er or wr==3:break
   blk,sn=[],set()
   for row in er:
    for x in R5:
     L=Bv[x][row>>6][row&63]
     if L<LN and slvl[L>>1]>0 and(L>>1)not in sn:sn.add(L>>1);blk.append(L^lv(L))
   if not blk or ov(1000000):break
   if len(blk)==1:
    bt(0)
    if not enq(blk[0],0,0):break
   else:
    blk.sort(key=lambda l:-slvl[l>>1]);l0,l1=slvl[blk[0]>>1],slvl[blk[1]>>1];cid=len(lcs);lcs.append(blk);ws[blk[0]].append(cid);ws[blk[1]].append(cid)
    for l in blk:bump(l>>1)
    if l0>l1:bt(l1);enq(blk[0],4,cid)
    else:bt(l0-1 if l0>0 else 0)
   if srun(40)!=1:break
 if got is None or ov(8000000):return None,tw[0]//C5,0,0
 (VM0,VDM,Vb,Vd),kp,d0=got;M1,ST1=top[umi][1],top[umi][2];N=len(Vb)
 if d0<=12 or d0>62:tw[0]+=120000;return None,tw[0]//C5,0,0
 K0=gnull(kp,N);yo=sorted(kp)[:8];Vbi=[p64(v)for v in Vb];Vdi=[p64(v)for v in Vd];dMK=[xs(Vbi,kv)for kv in K0];dBK=[xs(Vdi,kv)for kv in K0];dB1K=[u25(v)for v in dBK];BV0=apL(kecp(VM0,1))
 def ev2(B1):B2=apL(chiI(B1,1));return sum(1<<e for e,(y,z,m5,bit)in en(P.eqs)if(bit^(r5(B2,y,z)&m5).bit_count())&1)
 def qcr(A,B,elst):dA=[(A[5*y+(x+1)%5]&B[5*y+(x+2)%5])^(B[5*y+(x+1)%5]&A[5*y+(x+2)%5])for y in R5 for x in R5];return sum(1<<i for i,e in en(elst)if sum((dA[l]&P.ea2[e][l]).bit_count()for l in P.el[e])&1)
 QK=[[0]*d0 for _ in rg(15)]
 for i in rg(d0):
  for j in rg(i+1,d0):
   t=qcr(dB1K[i],dB1K[j],P.er)
   while t:ri=ctz(t);t&=t-1;QK[ri][i]|=1<<j;QK[ri][j]|=1<<i
 r2o=ev2(BV0);e24=list(rg(24));nyo=len(yo);lK=[ev2([BV0[l]^dB1K[i][l]for l in R25])^r2o for i in rg(d0)];lO=[ev2([BV0[l]^Vd[vk][l]for l in R25])^r2o for vk in yo];COK=[[qcr(Vd[vk],dB1K[i],e24)for i in rg(d0)]for vk in yo];QO=[[0]*nyo for _ in rg(nyo)]
 for a in rg(nyo):
  for b in rg(a+1,nyo):QO[a][b]=QO[b][a]=qcr(Vd[yo[a]],Vd[yo[b]],e24)
 Umc=[]
 for ci,ec in en(P.ec):
  um=gnull(pcut(P.xr[ci],dB1K,d0),d0);up,ep={},{}
  def aue(v):
   gadd(up,v)
   for e in ec:gadd(ep,xs(QK[P.e2r[e]],v))
  for v in um:aue(v)
  while True:
   bv,ba=0,999
   for cv in gnull(dict(ep),d0):
    if not gred(up,cv):continue
    ad=ginc(ep,[xs(QK[P.e2r[e]],cv)for e in ec],ba)
    if ad<ba:
     ba,bv=ad,cv
     if ba==0:break
   if not bv:break
   um.append(bv);aue(bv)
  Umc.append(um)
 tw[0]+=4800000
 def bg8s(ef):return 96 if ef<=11 else(104 if ef==12 else(112 if ef==13 else 120))
 def yinw(np,dup,dwu,ef,db):return 3200+YIN_Q[min(dwu,23)]+dup*(192 if np<=1 else(288 if np==2 else(448 if np==3 else 640)))+60*ef*(db+1)+400+36*(1<<np)+48*dwu
 def estc(m,k,dw,dyc):er=24-m;dwu=min(dw,22);db=dwu-8;cs=3200+480*k+16*dwu*dwu+60*er*(db+1)+400+36*(1<<k)+48*dwu+(bg8s(er)<<max(3,db));return(cs<<(er-dwu)if dwu<er else cs>>(dwu-er))+(10000000 if dyc<4 else 0)
 def smat(Q,Up):return[sum(1<<b for b in rg(len(Up))if par(xs(Q,Up[a]),Up[b]))for a in rg(len(Up))]
 def rklt(rs,lim):
  pv,rk={},0
  for r in rs:
   rk+=gadd(pv,r)
   if rk>=lim:return lim
  return rk
 def dickson(d,A):
  bs,iso=[1<<i for i in rg(d)],[]
  while bs:
   pi=pj=-1
   for i in rg(len(bs)):
    ri=xs(A,bs[i])
    for j in rg(i+1,len(bs)):
     if par(ri,bs[j]):pi,pj=i,j;break
    if pi>=0:break
   if pi<0:iso.extend(bs);break
   u,v=bs[pi],bs[pj];iso.append(u);ru,rv=xs(A,u),xs(A,v);bs=[w^(v if par(ru,w)else 0)^(u if par(rv,w)else 0)for i,w in en(bs)if i not in(pi,pj)]
  return iso
 cb3=P.cb3;cb3_64=[sum(cb3[l]<<(64*k)for k in R64)for l in R25];LLO,LHI,LXX,_=P.lut4
 def chk4(hb,Mo,s9,YK,UK):
  n=len(hb)
  if not n:return None
  tw[0]+=((n+3)//4)*1650
  def fin(B3k,ym,u0,wb,Wv):
   tw[0]+=1800
   if chiI(apL(chiI(B3k,3)),4)[:4]!=chiI(apL(chiI([B3k[l]^cb3[l]for l in R25],3)),4)[:4]:return None
   tw[0]+=9500;Mw=Mo^xs(dMK,s9^xs(YK,ym)^xs(UK,u0^xs(Wv,wb)));b1=b17(M1[:17]);b2a=b17([((Mw>>(64*l))&M64)^ST1[l]for l in rg(17)]);b2b=b17([((Mw>>(64*l))&M64)^VDM[l]^ST1[l]for l in rg(17)])
   if b2a[135]==0x86 and b2b[135]==0x86:
    ma,mb=b1+b2a[:135],b1+b2b[:135]
    if ma!=mb and sha3_r5(ma)==sha3_r5(mb):return(ma,mb)
  if rf is not None and n>=4:
   uvm=False
   for b0 in rg(0,n,4):
    sub=hb[b0:b0+4];bds=rf([u25(h[0])for h in sub],cb3)if len(sub)==4 else None
    if bds is None:
     if not uvm:break
     bds=[r4_bad(u25(h[0]),cb3)for h in sub]
    else:uvm=True
    for j,(bi,ym,u0,wb,Wv)in en(sub):
     if not bds[j]:
      hit=fin(apL(chiI(apL(chiI(u25(bi),1)),2)),ym,u0,wb,Wv)
      if hit is not None:return hit
   if uvm:return None
  for b0 in rg(0,n,64):
   sub=hb[b0:b0+64];m=len(sub);st=[sum(((sub[j][0]>>(64*l))&M64)<<(64*j)for j in rg(m))for l in R25];st=L64(chi64(st,1));st=L64(chi64(st,2));A4=[0]*25
   for y in R5:
    b=5*y;a=st[b:b+5];c=[a[x]^cb3_64[b+x]for x in R5]
    for x in R5:x1,x2=(x+1)%5,(x+2)%5;A4[b+x]=(a[x]^((LM64^a[x1])&a[x2]))^(c[x]^((LM64^c[x1])&c[x2]))
   C4=cpar(A4);D4=[C4[(x+4)%5]^rnw64(C4[(x+1)%5],1)for x in R5];By=[rnw64(A4[6*x]^D4[x],RHO[6*x])for x in R5];bad=(((LM64^By[4])&(By[0]|By[1]|By[2]|By[3]))|(By[0]&(LM64^By[2]))|(By[1]&(LM64^By[3])))
   for j in rg(m):
    if((bad>>(64*j))&M64)==0:
     _,ym,u0,wb,Wv=sub[j];hit=fin([(st[l]>>(64*j))&M64 for l in R25],ym,u0,wb,Wv)
     if hit is not None:return hit
 wci,wdk,wdm,wqr=-1,0,0,False;Fm,Qp,Qdc=[],None,None;Mo,Bo,pog,r2t,mc,Md0=p64(VM0[:17]),p64(BV0),0,0,0,(1<<d0)-1
 for ost in rg(1<<nyo):
  if ov(2800000 if wci<0 else 650000):break
  if ost>0:og=ost^(ost>>1);ob=ctz(og^pog);r2o^=lO[ob]^xs(QO[ob],pog);pog=og;ixor(lK,COK[ob]);vk=yo[ob];Mo^=Vbi[vk];Bo^=Vdi[vk]
  lp,ok9={},True
  for e in P.ef:
   if not grhs(lp,sum(1<<i for i in rg(d0)if(lK[i]>>e)&1)|(((r2o>>e)&1)<<d0),Md0)[0]:ok9=False;break
  if not ok9:tw[0]+=12000;continue
  grref(lp);s9=sum(1<<p for p,pv in lp.items()if pv>>d0);S9=gnull({p:pv&Md0 for p,pv in lp.items()},d0);d9=len(S9)
  if d9<12:tw[0]+=45000;continue
  frw=[sum(1<<i for i in rg(d0)if(lK[i]>>e)&1)for e in P.ef];best=None
  for ci in([wci]if wci>=0 else rg(len(P.ec))):
   ec,um=P.ec[ci],Umc[ci];k,dum=len(ec),len(um)
   if dum<=9:continue
   fp={}
   for fr in frw:gadd(fp,sum(1<<i for i in rg(dum)if par(um[i],fr)))
   UK=[xs(um,cv)for cv in gnull(fp,dum,32)];dup=len(UK);dw=dup-k
   if dw>=9 and(wci<0 or not wdk):
    cc=estc(9+k,k,dw,d9-dup)
    if best is None or cc<best[0]:best=(cc,k,UK,ci,0,0,[1<<P.e2r[e]for e in ec])
   if dup>=14 and(wci<0 or wdk):
    if wci>=0 and wdk:
     iso=dickson(dup,smat(Qdc,UK))
     if len(iso)-(k+1)>=9:best=(0,k+1,[xs(UK,mv)for mv in iso],ci,1,wdm,[1<<P.e2r[e]for e in ec]+[wdm])
    else:
     if best is not None and estc(10+k,k+1,dup-(k+1),d9-dup)>=best[0]:continue
     rri=[ri for ri in rg(15)if ri not in{P.e2r[e]for e in ec}];Rm=[smat(QK[ri],UK)for ri in rri];mrk,bai,bbi=99,-1,-1
     for a in rg(len(rri)):
      rk=rklt(Rm[a],mrk-1)
      if rk<mrk-1:mrk,bai,bbi=rk,a,-1
      for b in rg(a+1,len(rri)):
       rk=rklt([Rm[a][i]^Rm[b][i]for i in rg(dup)],mrk-1)
       if rk<mrk-1:mrk,bai,bbi=rk,a,b
     dupn=dup-(mrk>>1);dwn=dupn-(k+1)
     if dwn>=9 and bai>=0:
      cc=estc(10+k,k+1,dwn,d9-dupn)
      if best is None or cc<best[0]:
       iso=dickson(dup,Rm[bai]if bbi<0 else[Rm[bai][i]^Rm[bbi][i]for i in rg(dup)])
       if len(iso)==dupn:dmk=(1<<rri[bai])|((1<<rri[bbi])if bbi>=0 else 0);best=(cc,k+1,[xs(UK,mv)for mv in iso],ci,1,dmk,[1<<P.e2r[e]for e in ec]+[dmk])
  if best is None:tw[0]+=2600000 if wci<0 else 560000;continue
  _,k,UK,cin,dkn,dmn,lms=best
  if wci<0:wci,wdk,wdm=cin,dkn,dmn;tw[0]+=2600000
  else:tw[0]+=560000
  if not mc:mc=9+k
  dup,efa=len(UK),15-k
  if not wqr:
   wqr=True;bp,Fm={},list(lms)
   for fm in lms:gadd(bp,fm)
   for ri in rg(15):
    if gadd(bp,1<<ri):Fm.append(1<<ri)
   Qp=[[0]*d0 for _ in rg(d0)]
   for fi,fm in en(Fm):
    qr=[xs([QK[ri][b]for ri in rg(15)],fm)for b in rg(d0)];bit=1<<fi
    for a in rg(d0):
     m=qr[a]
     while m:c=ctz(m);m&=m-1;Qp[a][c]|=bit
   if wdk:Qdc=[xs([QK[ri][i]for ri in rg(15)],wdm)for i in rg(d0)]
  up={}
  for v in UK:gadd(up,v)
  YK=[s for s in S9 if gadd(up,s)][:20];dy=len(YK)
  def tf15(m24):return sum(1<<fi for fi,fm in en(Fm)if sum((m24>>P.er[ri])&1 for ri in rg(15)if(fm>>ri)&1)&1)
  lKF=[tf15(lk)for lk in lK];cS9=tf15(r2o);sm=s9
  while sm:a=ctz(sm);sm&=sm-1;cS9^=lKF[a]^xs(Qp[a],sm)
  for i in rg(d0):lKF[i]^=xs(Qp[i],s9)
  BS9=Bo^xs(dBK,s9)
  def euy(vs):
   ls,bs,rs=[],[],[]
   for v in vs:
    l15,t,r=0,v,[0]*d0
    while t:b=ctz(t);t&=t-1;l15^=lKF[b]^xs(Qp[b],t);ixor(r,Qp[b])
    ls.append(l15);bs.append(xs(dBK,v));rs.append(r)
   return ls,bs,rs
  lU,dBU,rU=euy(UK);lY,dBY,rY=euy(YK);QUs=[[xs(rU[a],UK[b])>>k if a!=b else 0 for b in rg(dup)]for a in rg(dup)];CUY=[[xs(rU[a],YK[j])for a in rg(dup)]for j in rg(dy)];Cln=[[sum(1<<a for a in rg(dup)if(CUY[j][a]>>t)&1)for t in rg(k)]for j in rg(dy)];QYY=[[xs(rY[a],YK[b])if a!=b else 0 for b in rg(dy)]for a in rg(dy)]
  Lk=[sum(1<<a for a in rg(dup)if(lU[a]>>t)&1)for t in rg(k)];cc15,clU,B1y,ym,hb,scap=cS9,list(lU),BS9,0,[],False
  for ys in rg(1<<dy):
   if ov(4000):scap=True;break
   if ys>0:yg=ys^(ys>>1);jb=ctz(yg^ym);cc15^=lY[jb]^xs(QYY[jb],ym);ym=yg;B1y^=dBY[jb];ixor(Lk,Cln[jb]);ixor(clU,CUY[jb])
   rrw,rrh,rpv,rok=[],[],[],True
   for t in rg(k):
    v,rh=Lk[t],(cc15>>t)&1
    for p in rg(len(rrw)):
     if(v>>rpv[p])&1:v^=rrw[p];rh^=rrh[p]
    if not v:
     if rh:rok=False;break
     continue
    pc=ctz(v)
    for p in rg(len(rrw)):
     if(rrw[p]>>pc)&1:rrw[p]^=v;rrh[p]^=rh
    rrw.append(v);rrh.append(rh);rpv.append(pc)
   if not rok:tw[0]+=1800;continue
   nrp=len(rrw);pmk=sum(1<<pc for pc in rpv);u0=sum(1<<rpv[p]for p in rg(nrp)if rrh[p]);fc=[c for c in rg(dup)if not ((pmk>>c)&1)];dw=len(fc)
   if dw<9:tw[0]+=2600;continue
   Wv=[(1<<c)|sum(1<<rpv[p]for p in rg(nrp)if(rrw[p]>>c)&1)for c in fc];pm=[sum(1<<p for p in rg(nrp)if(rrw[p]>>c)&1)for c in fc];db=min(14,dw-8);dwu=8+db;yc=yinw(nrp,dup,dwu,efa,db)
   if ov(yc+4000):tw[0]+=2800;scap=True;break
   tw[0]+=yc;cw,t=cc15>>k,u0
   while t:a=ctz(t);t&=t-1;cw^=(clU[a]>>k)^xs(QUs[a],t)
   PS,PSl=[[0]*dup for _ in rg(1<<nrp)],[0]*(1<<nrp)
   for p in rg(nrp):
    bit,rp=1<<p,rpv[p]
    for mk in rg(bit):PS[mk|bit]=[PS[mk][c]^QUs[rp][c]for c in rg(dup)];PSl[mk|bit]=PSl[mk]^PS[mk][rp]
   PB1=sxor([dBU[rp]for rp in rpv]);PPS=[sxor([PS[m1][rp]for rp in rpv])for m1 in rg(1<<nrp)];le=[(clU[c]>>k)^xs(QUs[c],u0)for c in rg(dup)];LS=sxor([le[rp]for rp in rpv]);lw=[le[fc[a]]^LS[pm[a]]^PS[pm[a]][fc[a]]^PSl[pm[a]]for a in rg(dwu)]
   qw=[[QUs[fc[a]][fc[b]]^PS[pm[a]][fc[b]]^PS[pm[b]][fc[a]]^PPS[pm[a]][pm[b]]if a!=b else 0 for b in rg(dwu)]for a in rg(dwu)]
   def lin8(vs,e,cb_):lm=sum(((vs[a]>>e)&1)<<a for a in R8);return(M2 if cb_ else 0)^LLO[lm&15]^LHI[lm>>4]
   fv_=[]
   for e in rg(efa):
    fv=lin8(lw,e,(cw>>e)&1);q28=sum((((qw[a][b]>>e)&1)<<i)for i,(a,b)in en((a,b)for a in R8 for b in rg(a+1,8)))
    for g in R7:
     nb=(q28>>(4*g))&15
     if nb:fv^=LXX[g][nb]
    fv_.append(fv)
   dv_=[[0]*db for _ in rg(efa)]
   for bi in rg(db):
    wi=8+bi;df0=lw[wi]^(qw[wi][wi-1]if bi>=1 else 0)
    for e in rg(efa):dv_[e][bi]=lin8(qw[wi],e,(df0>>e)&1)
   Bw0=B1y^PB1[sum(1<<p for p in rg(nrp)if rrh[p])];dBW=[dBU[fc[a]]^PB1[pm[a]]for a in rg(dwu)];bw_,ns=bg8s(efa)<<3,1<<db
   for bs_ in rg(0,ns,8):
    if ov(bw_+4000):scap=True;break
    ha,ba_=[],M2
    for stp in rg(bs_,min(bs_+8,ns)):
     if stp>0:
      b0=ctz(stp);sh=stp&(stp-1)
      if sh:
       qm=qw[8+b0][8+ctz(sh)]
       for e in rg(efa):
        if(qm>>e)&1:dv_[e][b0]^=M2
        fv_[e]^=dv_[e][b0]
      else:
       for e in rg(efa):fv_[e]^=dv_[e][b0]
     ac=fv_[0]
     for e in rg(1,efa):ac|=fv_[e]
     ha.append(ac);ba_&=ac
    tw[0]+=bw_
    if ba_!=M2:
     tw[0]+=48
     for bi,ac in en(ha):
      if ac==M2:continue
      stp=bs_+bi;go_=stp^(stp>>1);sv=M2^ac
      while sv:
       if ov(4000):scap=True;break
       ln=ctz(sv);sv&=sv-1;wb=ln|(go_<<8);tw[0]+=220+22*bc(wb);hb.append((Bw0^xs(dBW,wb),ym,u0,wb,Wv[:dwu]));r2t+=1
       if len(hb)==(4 if rf is not None else 64):
        if ov(5000 if rf is not None else 28000):scap=True;break
        hit=chk4(hb,Mo,s9,YK,UK);hb.clear()
        if hit is not None:return hit,tw[0]//C5,r2t,mc
      if scap:break
    if scap:break
   if scap:break
  if hb and not ov(5000):
   hit=chk4(hb,Mo,s9,YK,UK);hb.clear()
   if hit is not None:return hit,tw[0]//C5,r2t,mc
  if scap:break
 return None,tw[0]//C5,r2t,mc
def live_hit(seed_hex,P,rf=None,lim=4):
 comps=r2h=mc=0
 for att in rg(lim):
  sh=seed_hex if att==0 else hl.sha256(bytes.fromhex(seed_hex)+bytes([att])).hexdigest();res,comps,r2h,mc=solve_e2e(sh,P,rf)
  if res is not None:return res[0],res[1],comps,r2h,mc,att+1
 return None,None,comps,r2h,mc,lim
class Reg16RAM:
 def __init__(s,n=6000):s.mem,s.r,s.ops=[0]*n,[0]*16,0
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
def lconst(v):v&=M64;return v|(v<<64)|(v<<128)|(v<<192)
def pk4(a,l):return a[0][l]|(a[1][l]<<64)|(a[2][l]<<128)|(a[3][l]<<192)
def pack25(a):return[a[4*g]|(a[4*g+1]<<64)|(a[4*g+2]<<128)|(a[4*g+3]<<192)for g in rg(6)]+[a[24]]
def init_r16(R):
 M=R.mem
 for r in R64:M[50+r],M[114+r]=lconst(((1<<64)-(1<<r))&M64 if r else M64),lconst(((1<<r)-1)&M64)
 for i in rg(24):M[178+i]=lconst(RC24[i])
 for k in R4:M[240+k]=M64<<(64*k)
 for i,v in en((0x5555555555555555,0x3333333333333333,0x0F0F0F0F0F0F0F0F,0x7F,0xFF,0x86)):M[250+i]=lconst(v)
 for i,v in en((0xFFFFFFFF,0x0000FFFF0000FFFF,0x00FF00FF00FF00FF,0x0F0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)):M[270+i]=lconst(v)
 llo,lhi,lxx,mxx=lut4()
 for m in rg(16):M[300+m],M[316+m]=llo[m],lhi[m]
 for i,v in en([mxx[a][b]for a in R8 for b in rg(a+1,8)]):M[332+i]=v
 for g in R7:
  for m in rg(16):M[360+16*g+m]=lxx[g][m]
 for i in rg(1,256):M[500+i]=ctz(i)
def rol_r16(R,d,s,r,lr=None,hr=None):
 if r==0:
  if d!=s:R.ai(d,s,0)
  return
 if lr is None:R.li(13,50+r);lr=13
 if hr is None:R.li(14,114+r);hr=14
 R.sl(15,s,r);R.an(15,15,lr);R.sr(d,s,64-r);R.an(d,d,hr);R.or_(d,d,15)
def thD_r16(R,sb):
 for x in R5:
  R.li(x,sb+x)
  for y in(5,10,15,20):R.li(10,sb+x+y);R.xr(x,x,10)
 for x in R5:rol_r16(R,12,(x+1)%5,1,5,6);R.xr(7+x,(x+4)%5,12)
def L_r16(R,sb,db):
 thD_r16(R,sb)
 for i in R25:R.li(12,sb+i);R.xr(12,12,7+i%5);rol_r16(R,12,12,RHO[i]);R.si(db+PID[i],12)
def chi_r16(R,sb,db,rd):
 for y in R5:
  b=5*y
  for x in R5:R.li(x,sb+b+x)
  for x in R5:
   R.nt(10,(x+1)%5);R.an(10,10,(x+2)%5);R.xr(10,x,10)
   if y==0 and x==0 and rd is not None:R.li(11,178+rd);R.xr(10,10,11)
   R.si(db+b+x,10)
def unp4(R,src,tmp,msk,fn):
 for k in R4:
  if k:R.sr(tmp,src,64*k);R.an(tmp,tmp,msk)
  else:R.an(tmp,src,msk)
  fn(k)
def p4_7w(R,sbs,db):
 R.mi(12,M64)
 for g in rg(6):
  for k in R4:R.li(k,sbs[k]+g)
  for j in rg(3):
   R.an(4,0,12);R.an(5,1,12);R.sl(5,5,64);R.or_(4,4,5);R.an(5,2,12);R.sl(5,5,128);R.or_(4,4,5);R.sl(5,3,192);R.or_(4,4,5);R.si(db+4*g+j,4)
   for k in R4:R.sr(k,k,64)
  R.sl(5,1,64);R.or_(0,0,5);R.sl(5,2,128);R.or_(0,0,5);R.sl(5,3,192);R.or_(0,0,5);R.si(db+4*g+3,0)
 R.li(0,sbs[0]+6)
 for k in(1,2,3):R.li(1,sbs[k]+6);R.sl(1,1,64*k);R.or_(0,0,1)
 R.si(db+24,0)
def vm_r2f(R,b1_4,cb3):
 for k in R4:
  for g,w in en(pack25(b1_4[k])):R.mem[1000+7*k+g]=w
 for l in R25:R.mem[210+l]=lconst(cb3[l])
 R.ops=0;p4_7w(R,(1000,1007,1014,1021),0);R.li(5,51);R.li(6,115);chi_r16(R,0,25,1);L_r16(R,25,0);chi_r16(R,0,25,2);L_r16(R,25,0)
 for y in R5:
  b=5*y
  for x in R5:R.li(x,b+x);R.li(12,210+b+x);R.xr(7+x,x,12)
  for x in R5:x1,x2=(x+1)%5,(x+2)%5;R.nt(12,x1);R.an(12,12,x2);R.xr(12,x,12);R.nt(13,7+x1);R.an(13,13,7+x2);R.xr(13,7+x,13);R.xr(12,12,13);R.si(25+b+x,12)
 thD_r16(R,25)
 for x in R5:R.li(12,25+6*x);R.xr(12,12,7+x);rol_r16(R,x,12,RHO[6*x])
 R.or_(10,0,1);R.or_(10,10,2);R.or_(10,10,3);R.nt(11,4);R.an(10,10,11);R.nt(11,2);R.an(11,0,11);R.or_(10,10,11);R.nt(11,3);R.an(11,1,11);R.or_(10,10,11);R.li(12,240);unp4(R,10,11,12,lambda k:(R.ne(11,11,0),R.si(1030+k,11)));return[R.mem[1030+k]for k in R4],R.ops
def ev_poly(cw,lw,qw,dw,e,go):
 out=0
 for l in rg(256):
  w=l|(go<<8);v=(cw>>e)&1
  for a in rg(dw):
   if(w>>a)&1:
    v^=(lw[a]>>e)&1
    for b in rg(a+1,dw):
     if(w>>b)&1:v^=(qw[a][b]>>e)&1
  if v:out|=1<<l
 return out
def wram_audit(seed_hex):
 R=Reg16RAM(6000);init_r16(R);M=R.mem;li,ld,si,st,mi,ad,ai,sb,ng,an,ak,or_,xr,nt,sl,sr,sv,ne,lt,br=R.li,R.ld,R.si,R.st,R.mi,R.ad,R.ai,R.sb,R.ng,R.an,R.ak,R.or_,R.xr,R.nt,R.sl,R.sr,R.sv,R.ne,R.lt,R.br;rng=list(st_.unpack("<4096Q",hl.shake_256(bytes.fromhex(seed_hex)+b"\x09").digest(32768)));ri=[0]
 def n64():v=rng[ri[0]];ri[0]+=1;return v
 def wlt(a,b,fn,t=14):
  while True:
   lt(t,a,b)
   if not br(t):break
   fn()
 m1_4=[[n64()for _ in rg(17)]+[0]*8 for _ in R4]
 for l in R25:M[5100+l]=pk4(m1_4,l)
 M[5140],M[5141],R.ops=150,0,0;li(5,51);li(6,115)
 for l in R25:li(0,5100+l);si(l,0)
 for rd in R5:L_r16(R,0,25);chi_r16(R,25,0,rd)
 li(0,17);li(1,22);xr(0,0,1);nt(0,0);li(1,19);li(2,24);xr(1,1,2);nt(1,1);rol_r16(R,1,1,14);or_(0,0,1);li(1,18);li(2,23);xr(1,1,2);nt(1,1);li(2,16);sr(2,2,56);li(3,254);an(2,2,3);li(4,255);xr(2,2,4);li(4,21);sr(4,4,56);an(4,4,3);xr(2,2,4);nt(2,2);an(2,2,3)
 for i in R4:li(7+i,250+i)
 for g in(0,1,2):
  sr(11,g,1);an(11,11,7);sb(g,g,11);an(11,g,8);sr(12,g,2);an(12,12,8);ad(g,11,12);sr(11,g,4);ad(g,g,11);an(g,g,9)
  if g<2:
   for sh in(8,16,32):sr(11,g,sh);ad(g,g,11)
  an(g,g,10)
 ad(0,0,1);ad(0,0,2);li(11,240);li(12,5140);mi(14,200);unp4(R,0,13,11,lambda k:(sb(13,14,13),si(5150+k,13),lt(15,12,13),br(15)));li(13,5141);ai(13,13,1);si(5141,13);mi(14,384);lt(15,13,14);br(15);ops_m1=R.ops
 for k in R4:co=kecp(m1_4[k],5);b2,b3,b4=(~(co[17]^co[22]))&M64,(~(co[18]^co[23]))&M64,(~(co[19]^co[24]))&M64;assert M[5150+k]==200-((b2|r64(b4,14)).bit_count()+bc(b3)+((~((0x86^(co[16]>>56))^(co[21]>>56)))&255).bit_count())
 sts=[[n64()for _ in R25]for _ in R4]
 for l in R25:M[l]=pk4(sts,l)
 R.ops=0;li(5,51);li(6,115)
 for rd in rg(24):L_r16(R,0,25);chi_r16(R,25,0,rd)
 ops_sh24=R.ops
 for k in R4:
  r24=kecp(sts[k],24)
  for l in R25:assert((M[l]>>(64*k))&M64)==r24[l]
 a1b=[n64()for _ in R25]
 for k in R4:
  for l in R25:M[5200+25*k+l]=sts[k][l]
 for l in R25:M[5300+l]=lconst(a1b[l])
 R.ops=0;li(5,51);li(6,115)
 for l in R25:
  li(0,5200+l)
  for k in(1,2,3):li(1,5200+25*k+l);sl(1,1,64*k);or_(0,0,1)
  si(l,0)
 L_r16(R,0,25);chi_r16(R,25,0,0)
 for l in R25:li(0,l);li(1,5300+l);xr(0,0,1);si(l,0)
 L_r16(R,0,25);li(10,240)
 for l in R25:li(0,25+l);unp4(R,0,1,10,lambda k,ll=l:si(5350+25*k+ll,1))
 ops_1rl=R.ops
 for k in R4:a1=kecp(sts[k],1);assert[M[5350+25*k+l]for l in R25]==apL([a1[l]^a1b[l]for l in R25])
 cb3=[n64()for _ in R25];bds,ops_r2=vm_r2f(R,sts,cb3)
 for k in R4:assert(bds[k]==0)==(r4_bad(sts[k],cb3)==0)
 def bmsk(d,s):sv(s,s,0);ak(s,s,1);ng(d,s)
 def lut8():ak(14,1,15);ai(14,14,300);ld(15,14);xr(8,8,15);sr(14,1,4);ai(14,14,316);ld(15,14);xr(8,8,15)
 def ctz16(d,s):
  ak(d,s,255);ne(15,d,0)
  if br(15):ai(15,d,500);ld(d,15)
  else:sr(15,s,8);ak(15,15,255);ai(15,15,500);ld(d,15);ai(d,d,8)
 def gray8():
  or_(0,0,8);xr(8,8,9);or_(1,1,8);xr(8,8,10);or_(2,2,8)
  for slm,tg,bi in((4,9,3),(0,11,4),(5,9,5),(6,10,6),(4,9,7)):
   if slm:ai(14,12,slm);ld(15,14);xr(tg,tg,15)
   xr(8,8,tg);or_(bi,bi,8)
  st(12,8);ai(14,12,1);st(14,9);ai(14,14,1);st(14,10);ai(12,12,24);li(14,265);lt(14,12,14)
 def audit_fes(ef,db,chk):
  dw=8+db;cw=n64()&((1<<ef)-1);lw=[n64()&((1<<ef)-1)for _ in rg(dw)];qw=[[0]*dw for _ in rg(dw)]
  for a in rg(dw):
   for b in rg(a+1,dw):qw[a][b]=qw[b][a]=n64()&((1<<ef)-1)
  M[1500]=cw
  for a in rg(dw):
   M[1501+a]=lw[a]
   for b in rg(dw):M[1540+24*a+b]=qw[a][b]
  for e in rg(ef):
   M[2120+e]=sum(((lw[a]>>e)&1)<<a for a in R8);M[2136+e]=sum(((qw[a][b]>>e)&1)<<i for i,(a,b)in en((a,b)for a in R8 for b in rg(a+1,8)))
   for bi in rg(db):M[2160+16*bi+e]=sum(((qw[8+bi][a]>>e)&1)<<a for a in R8)
  R.ops=0;mi(12,2500);mi(0,0)
  while True:
   li(14,1500);bmsk(8,14);ai(14,0,2120);ld(1,14);lut8();ai(14,0,2136);ld(1,14)
   for g in R7:
    if g:sr(14,1,4*g);ak(14,14,15)
    else:ak(14,1,15)
    ai(14,14,360+(g<<4));ld(15,14);xr(8,8,15)
   st(12,8)
   for sl_,(qa,qb)in((4,(8,9)),(5,(8,10)),(6,(9,10))):li(14,1540+24*qa+qb);bmsk(15,14);ai(14,12,sl_);st(14,15)
   mi(3,0);mi(4,1732);ai(6,0,2160);mi(7,3);mi(11,db)
   while True:
    ai(14,3,1509);ld(9,14);ne(14,3,0)
    if br(14):ai(14,3,7);ad(14,4,14);ld(15,14);xr(9,9,15)
    bmsk(8,9);ld(1,6);lut8();lt(14,3,7)
    if br(14):ai(14,3,1);ad(14,12,14);st(14,8)
    else:
     ai(14,3,4);ad(14,12,14);st(14,8);sl(15,3,5);sl(14,3,4);ad(14,14,15);sl(15,0,1);ad(15,15,0);ad(14,14,15);ai(14,14,3356)
     for kk in rg(3):ai(15,4,8+kk);ld(15,15);bmsk(15,15);st(14,15);ai(14,14,1)
    ai(6,6,16);ai(4,4,24);ai(3,3,1);lt(14,3,11)
    if not br(14):break
   ai(12,12,24);ai(0,0,1);mi(15,ef);lt(14,0,15)
   if not br(14):break
  oi=R.ops
  def rblk(blk):
   R.ops=0;mi(14,blk<<3);si(264,14);ne(15,14,0);nz=br(15)
   if nz:
    ctz16(13,14);ai(15,13,4);si(260,15);ai(15,14,-1);an(14,14,15);ne(15,14,0)
    if br(15):ctz16(14,14);ai(15,13,8);sl(12,15,4);sl(15,15,3);ad(15,15,12);ad(15,15,14);ai(15,15,1548);ld(15,15);si(261,15)
    else:mi(15,0);si(261,15)
    sl(12,13,5);sl(15,13,4);ad(13,15,12);ai(13,13,3356)
   for bi in R8:mi(bi,0)
   mi(12,2500);mi(14,2500+ef*24);si(265,14)
   while True:
    if nz:
     li(14,260);ad(14,12,14);ld(15,14);li(8,261);ak(9,8,1);ng(9,9);xr(15,15,9);st(14,15);sr(8,8,1);si(261,8);ld(8,12);xr(8,8,15)
     for k_,rg_ in((0,9),(1,10),(2,11)):
      ai(14,12 if k_==0 else 14,1);ld(rg_,14);ld(15,13);xr(rg_,rg_,15)
      if k_==2:st(14,11)
      ai(13,13,1)
    else:ld(8,12);ai(14,12,1);ld(9,14);ai(14,14,1);ld(10,14);ai(14,14,1);ld(11,14)
    gray8()
    if not br(14):break
   an(8,0,1);an(9,2,3);an(10,4,5);an(11,6,7);an(8,8,9);an(10,10,11);an(14,8,10);nt(14,14);ne(15,14,0);br(15);li(14,264);ai(14,14,8);mi(15,1<<db);lt(15,14,15);br(15);return R.ops
  op0=rblk(0)
  if db<3:return oi,op0/8
  mx=op0
  for blk in R4:
   op=op0 if blk==0 else rblk(blk);mx=max(mx,op)
   if chk:
    for bi in R8:
     stp=blk*8+bi;go=stp^(stp>>1);exp=0
     for e in rg(ef):exp|=ev_poly(cw,lw,qw,dw,e,go)
     assert R.r[bi]==exp
  return oi,max(mx,rblk(96))/8
 ir=[(ef,db,*audit_fes(ef,db,eq))for ef,db,eq in((11,1,False),(14,2,False),(11,10,True),(12,10,False),(13,10,False),(14,10,True),(11,14,False),(14,14,False))]
 for ef,db,oi,_ in ir:assert oi<=60*ef*(db+1)
 imr=max(oi/(60*ef*(db+1))for ef,db,oi,_ in ir);bgr={ef:round(bg,3)for ef,db,_,bg in ir if db==10};assert bgr[11]<=96 and bgr[12]<=104 and bgr[13]<=112 and bgr[14]<=120 and ir[0][3]<=96 and ir[1][3]<=120;R.ops=0
 for bi in R8:si(5000+bi,bi)
 for bi in R8:li(14,5000+bi);nt(14,14);ne(15,14,0);br(15)
 ops_scan=R.ops;assert ops_scan<=48
 def ctz256():
  mi(13,0);mi(12,M64)
  for w in R4:
   if w==0:an(11,14,12)
   elif w<3:sr(11,14,64*w);an(11,11,12)
   else:sr(11,14,192)
   ne(10,11,0)
   if br(10):
    for sh,mk in((32,0xFFFFFFFF),(16,0xFFFF),(8,0xFF)):
     ak(10,11,mk);ne(10,10,0)
     if not br(10):sr(11,11,sh);ai(13,13,sh)
    ak(10,11,255);ai(10,10,500);ld(10,10);ad(13,13,10);ai(13,13,64*w);break
 ops_ctz=0
 for ln in(0,63,64,127,128,191,192,255):R.ops=0;R.r[14]=(1<<ln)|((1<<255)if ln<255 else 0);ctz256();assert R.r[13]==ln;ops_ctz=max(ops_ctz,R.ops)
 assert ops_ctz<=45;dBU=[[n64()for _ in R25]for _ in rg(26)];By=[n64()for _ in R25]
 for i in rg(26):
  for g,w in en(pack25(dBU[i])):M[4200+7*i+g]=w
 for g,w in en(pack25(By)):M[4800+g]=w
 pmt,rhst=[i&15 for i in rg(22)],11
 for p in R4:M[4830+p]=4200+7*p
 for a in rg(22):M[4840+a]=4200+7*(4+a);M[4870+a]=7*pmt[a]
 M[4900],M[4901],M[4902]=7*rhst,4,22;snap=list(M[4830:4903]);R.ops=0;mi(0,0);mi(1,4450);mi(2,4457);wlt(1,2,lambda:(st(1,0),ai(1,1,1)));mi(0,0);li(1,4901);mi(2,7)
 def b1_p():
  ai(4,0,4830);ld(4,4)
  for g in R7:
   ld(8+g,4)
   if g<6:ai(4,4,1)
  mi(4,4450);ad(5,4,2);ai(6,5,0);wlt(4,6,lambda:[((ld(7,4),xr(7,7,8+g),st(5,7),ai(4,4,1),ai(5,5,1)))for g in R7],15);ad(2,2,2);ai(0,0,1)
 wlt(0,1,b1_p);mi(0,4800);li(1,4900);ai(1,1,4450);mi(2,4807);mi(4,4814);wlt(2,4,lambda:(ld(5,0),ld(6,1),xr(5,5,6),st(2,5),ai(0,0,1),ai(1,1,1),ai(2,2,1)));mi(0,0);li(1,4902);mi(2,4570)
 def b1_w():
  ai(4,0,4840);ld(4,4);ai(5,0,4870);ld(5,5);ai(5,5,4450)
  for g in R7:
   ld(6,4);ld(7,5);xr(6,6,7);st(2,6);ai(2,2,1)
   if g<6:ai(4,4,1);ai(5,5,1)
  ai(0,0,1)
 wlt(0,1,b1_w);ops_b1=R.ops;assert ops_b1<=400+36*16+48*22;rP=[[0]*25 for _ in rg(16)]
 for mk in rg(16):
  for p in R4:
   if(mk>>p)&1:ixor(rP[mk],dBU[p])
 rw0=[By[l]^rP[rhst][l]for l in R25];assert[M[4807+g]for g in R7]==pack25(rw0);mb=[n64()&M64,n64(),n64(),n64()]
 for i in R4:M[4910+i]=mb[i]
 def ginv(g):
  s,m=g,g>>1
  while m:s^=m;m>>=1
  return s
 def r2hit(wv):
  M[5013],M[5014],R.ops=1<<(wv&255),ginv(wv>>8),0;li(9,5014);sr(10,9,1);xr(9,9,10);sl(9,9,8);li(14,5013);ctz256();or_(0,13,9);ai(3,0,0);ai(10,14,-1);an(14,14,10);si(5013,14);ne(15,14,0);br(15)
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
 M[5010],M[5011],M[5012]=4950,4980,0;o9,o10=r2hit((1<<21)|255),r2hit((1<<21)|(1<<8)|255);dwb=o10-o9;fxh=o9-9*dwb;assert fxh<=220 and dwb<=22;M[5010],M[5011],M[5012]=4950,4980,0;exb=[]
 for si_,wt in en((0x2AA555,0x155AA0,(1<<21)|255,0x003C07)):
  assert r2hit(wt)<=220+22*bc(wt);eb=list(rw0)
  for a in rg(22):
   if(wt>>a)&1:ixor(eb,dBU[4+a]);ixor(eb,rP[pmt[a]])
  exb.append(eb);assert[M[4950+7*si_+g]for g in R7]==pack25(eb)and M[4980+4*si_]==(mb[0]|(wt<<64))
 assert M[5010]==4978 and M[5011]==4996 and M[5012]==4 and list(M[4830:4903])==snap;p4_7w(R,(4950,4957,4964,4971),0)
 for l in R25:assert M[l]==pk4(exb,l)
 cms=[[n64()for _ in R25]for _ in R4]
 for l in R25:M[1100+l],M[1125+l]=pk4(sts,l),lconst(a1b[l])
 for ci in R4:
  for l in R25:M[1200+25*ci+l]=lconst(cms[ci][l])
 R.ops=0
 for l in R25:li(0,1100+l);li(1,1125+l);xr(0,0,1);si(1150+l,0)
 for ci in R4:
  mi(0,0)
  for l in R25:li(1,1150+l);li(2,1200+25*ci+l);an(1,1,2);xr(0,0,1)
  for si_,sh in en((32,16,8,4,2,1)):sr(1,0,sh);xr(0,0,1);li(2,270+si_);an(0,0,2)
  for k in R4:
   if k:sr(1,0,64*k);ak(1,1,1)
   else:ak(1,0,1)
   si(1300+4*ci+k,1)
 ops_cm4=R.ops
 for ci in R4:
  for k in R4:assert M[1300+4*ci+k]==(sum(((sts[k][l]^a1b[l])&cms[ci][l]).bit_count()for l in R25)&1)
 assert ops_m1<=3200 and ops_sh24<=12600 and ops_1rl<=1500 and ops_r2<=1650 and ops_cm4<=1024
 return R,{"ops_m1_4w":ops_m1,"ops_shake24_4w":ops_sh24,"ops_1rl_4w":ops_1rl,"ops_r2_4w":ops_r2,"init_max_ratio":round(imr,4),"bg8_e11":bgr[11],"bg8_e12":bgr[12],"bg8_e13":bgr[13],"bg8_e14":bgr[14],"ops_scan":ops_scan,"ops_ctz256":ops_ctz,"b1_build4":ops_b1,"hit_fix":fxh,"hit_per_w":dwb,"cmask_4m":ops_cm4,}
def cp_ci(k,n,a):
 ln=math.lgamma(n+1);lc=[ln-math.lgamma(i+1)-math.lgamma(n-i+1)for i in rg(n+1)]
 def tl(p,i0,i1):
  if p<=0:return 1.0 if i0==0 else 0.0
  if p>=1:return 1.0 if i1==n else 0.0
  lp,lq=math.log(p),math.log(1-p);return sum(math.exp(lc[i]+i*lp+(n-i)*lq)for i in rg(i0,i1+1))
 def bs(fn):
  lo,hi=0.0,1.0
  for _ in rg(60):
   m=0.5*(lo+hi)
   if fn(m):lo=m
   else:hi=m
  return lo,hi
 return bs(lambda m:tl(m,k,n)<a/2)[0],bs(lambda m:tl(m,0,k)>a/2)[1]
def lemmas():
 val=[]
 for m in R32:
  ex=any(((CHI5[v]^CHI5[v^m])&15)==0 for v in R32);b0,b1,b2,b3,b4=[(m>>i)&1 for i in R5];assert((((1-b4)&(b0|b1|b2|b3))|(b0&(1-b2))|(b1&(1-b3)))==0)==ex
  if ex:val.append(m);assert VL[m]==(len({CHI5[v]^CHI5[v^m]for v in R32})-1).bit_length()
  else:assert VL[m]==-1
 assert val==[0,16,20,21,24,26,28,29,30,31]
 for m0,m1,m2 in KB10:
  for cs in R8:ps=[b for b in R32 if(par(b,m0)|(par(b,m1)<<1)|(par(b,m2)<<2))==cs];assert len(ps)==4 and(CHI5[ps[0]]^CHI5[ps[1]]^CHI5[ps[2]]^CHI5[ps[3]])==0
 w2c=0
 for d in rg(1,32):
  if len({CHI5[v]^CHI5[v^d]for v in R32})!=4:continue
  w2c+=1;K=[u for u in R32 if chi_bz(d,u)];assert len(K)==8 and any(sum(1 for u in K if not par(u,m))==4 and all(chi_bz(a,b)for a in K if not par(a,m)for b in K if not par(b,m))for m in rg(1,32))
 l99,u99=cp_ci(549,1200,0.01);l95,u95=cp_ci(549,1200,0.05);l24,u24=cp_ci(1081,2400,0.01);assert l99>0.4202 and u99<0.4951 and l24>0.4241 and l99>0.40>0.39 and math.log2(160000)<17.28772
 return{"can_collide_valid_cnt":len(val),"kb10_verified":len(KB10),"w2_inputs_verified":w2c,"cp99_1200_lb":round(l99,6),"cp99_1200_ub":round(u99,6),"cp95_1200_lb":round(l95,6),"cp95_1200_ub":round(u95,6),"cp99_2400_lb":round(l24,6),"cp99_2400_ub":round(u24,6),"claimed_time_log2":17.28772,}
def main():
 req=json.loads(sys.stdin.read());eid,trials=req["experiment_id"],req["trials"];P=stage_p();out=[]
 def one(fn):
  for tr in trials:
   if tr["trial"]==0:ma,mb,obs=fn(tr["seed"]);out.append({"trial":0,"message_a_hex":ma.hex()if ma else None,"message_b_hex":mb.hex()if mb else None,"observations":obs})
   else:out.append({"trial":tr["trial"],"message_a_hex":None,"message_b_hex":None})
 if eid.startswith("r5-e2e-live-batch-"):
  for tr in trials:
   if tr["trial"]<3:res,comps,r2h,mc=solve_e2e(tr["seed"],P);out.append({"trial":tr["trial"],"message_a_hex":res[0].hex()if res else None,"message_b_hex":res[1].hex()if res else None,"observations":{"comps":comps,"r2_hits":r2h,"m":mc,"under_cap":comps<=160000}})
   else:out.append({"trial":tr["trial"],"message_a_hex":None,"message_b_hex":None})
 elif eid=="r5-stage-p-zero-advice":
  def run_p(seed):
   Ar=list(st_.unpack("<25Q",hl.shake_256(bytes.fromhex(seed)).digest(200)));C=cpar(Ar);D=[C[(x+4)%5]^r64(C[(x+1)%5],1)for x in R5];TA=[Ar[x+5*y]^D[x]for y in R5 for x in R5];Ct=cpar(TA);Cr=[0]*5
   for x in R5:
    for z in R64:
     if(Ct[x]>>z)&1:
      for t in R5:Cr[t]^=r64(P.invc[(t-x)%5],z)
   Dr=[Cr[(x+4)%5]^r64(Cr[(x+1)%5],1)for x in R5];assert[TA[x+5*y]^Dr[x]for y in R5 for x in R5]==Ar;assert P.w3==19 and P.mw1==127 and P.es==(6,57,14,71,41)and P.bm9==0xea2049 and P.cod==51 and P.ne==6;ma,mb,comps,r2h,_,att=live_hit(seed,P)
   return ma,mb,{"theta_inv_exact":True,"core_rank_0idx":P.rank,"core_w3":P.w3,"core_min_w1":P.mw1,"m9_codim":P.cod,"n_ext_cands":P.ne,"n_hull_cands":P.nc,"comps":comps,"r2_hits":r2h,"attempts":att}
  one(run_p)
 elif eid=="r5-wordram256-kernel-audit":
  def run_w(seed):
   R,obs=wram_audit(seed);vc=[0]
   def vmf(b4,cb3):
    if vc[0]>=8:return None
    bds,ops=vm_r2f(R,b4,cb3);assert ops<=1650;vc[0]+=1;return bds
   ma,mb,_,_,_,_=live_hit(seed,P,vmf,3);obs["vm_r2_batches_audited"]=vc[0];return ma,mb,obs
  one(run_w)
 elif eid=="r5-algebraic-lemmas-and-stats":
  def run_l(seed):obs=lemmas();ma,mb,comps,r2h,_,att=live_hit(seed,P);obs["comps"],obs["r2_hits"],obs["attempts"]=comps,r2h,att;return ma,mb,obs
  one(run_l)
 else:raise ValueError(f"unknown experiment_id: {eid}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
