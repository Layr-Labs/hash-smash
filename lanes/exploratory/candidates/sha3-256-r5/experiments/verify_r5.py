"""v5.1 r=5 verifier: 15.49873b, CAP=46300, M1+Reg16RAM K1..K6+sparse K7""";import hashlib as hl,heapq as hq,json,math,struct as st_,sys;UP,S2,IF=st_.unpack,hl.shake_256,int.from_bytes;from types import SimpleNamespace as NS;Z,J,L_,S_,N_,T_,F0,l_,o_,Q_=range,enumerate,len,sum,None,True,False,list,sorted,round;F_,R5,R7,R8,H,T,U=Z(4),Z(5),Z(7),Z(8),Z(25),Z(32),Z(64);Q3,Q6,M2,M7,Mk=(1<<32)-1,(1<<64)-1,(1<<256)-1,(1<<128)-1,(1<<1080)-1;C5,Cw,Ir,Ln=1355,46300*1355,14000,0xFFFC;Rh=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);Pd=tuple(y+5*((2*x+3*y)%5)for y in R5 for x in R5);Px1,Py1=[0]*25,[0]*25
for _i in Z(25):Px1[Pd[_i]],Py1[Pd[_i]]=_i%5,_i//5
Px=[[Px1[bx+5*by]for by in R5]for bx in R5];Pf=[[(64-Rh[Px1[bx+5*by]+5*bx])&63 for by in R5]for bx in R5];R4=(1,0x8082,0x800000000000808A,0x8000000080008000,0x808B,0x80000001,0x8000000080008081,0x8000000000008009,0x8A,0x88,0x80008009,0x8000000A,0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008);RC=R4[:5];VL=(0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,2,-1,-1,-1,3,3,-1,-1,3,-1,3,-1,4,4,4,4);C_=tuple(sum((((v>>x)&1)^((1-((v>>((x+1)%5))&1))&((v>>((x+2)%5))&1)))<<x for x in R5)for v in T);K10=((2,8,16),(4,16,1),(8,1,2),(16,2,4),(1,4,8),(2,16,12),(1,4,24),(4,16,3),(2,8,17),(1,8,6));YQ=tuple(16*i*i for i in Z(24));BM=tuple((M7,sum(1<<k for k in Z(128)if not((k>>i)&1)),sum(1<<k for k in Z(128)if(k>>i)&1))for i in R7);E_=tuple(sum(1<<k for k in Z(256)if(k>>i)&1)for i in R8)
def cz(x):return(x&-x).bit_length()-1
bc=int.bit_count
def r6(x,r):r&=63;return((x<<r|x>>64-r)&Q6)if r else x&Q6
def r5(A,y,z):b=5*y;return((A[b]>>z)&1)|(((A[b+1]>>z)&1)<<1)|(((A[b+2]>>z)&1)<<2)|(((A[b+3]>>z)&1)<<3)|(((A[b+4]>>z)&1)<<4)
def xs(vs,m):
 v=0
 while m:b=cz(m);m&=m-1;v^=vs[b]
 return v
def pa(a,m):return(a&m).bit_count()&1
def cbz(a,b):return all((((a>>((x+1)%5))&1)&((b>>((x+2)%5))&1))^(((b>>((x+1)%5))&1)&((a>>((x+2)%5))&1))==0 for x in R5)
def cpr_(A):return[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in R5]
def ix(a,b):
 for i in Z(L_(b)):a[i]^=b[i]
def u25(v):return[(v>>(64*l))&Q6 for l in H]
def p64(v):return S_(x<<(64*i)for i,x in J(v))
def b17(v):return b"".join(x.to_bytes(8,"little")for x in v)
def aL(A):
 C=cpr_(A);D=[C[(x+4)%5]^r6(C[(x+1)%5],1)for x in R5];B=[0]*25
 for i in H:B[Pd[i]]=r6(A[i]^D[i%5],Rh[i])
 return B
def cI(B,rd=N_):
 A=[B[5*y+x]^((~B[5*y+(x+1)%5]&Q6)&B[5*y+(x+2)%5])for y in R5 for x in R5]
 if rd is not N_:A[0]^=R4[rd]
 return A
def kcp(st,rounds):
 A=l_(st)
 for rd in Z(rounds):A=cI(aL(A),rd)
 return A
def s3r(m):
 st=[IF(m[8*i:8*i+8],"little")for i in Z(17)]+[0]*8;st=kcp(st,5);b2=m[136:271]+b"\x86"
 for i in Z(17):st[i]^=IF(b2[8*i:8*i+8],"little")
 return b"".join(kcp(st,5)[i].to_bytes(8,"little")for i in F_)
def bL(am,bx,by,bz):
 bp=bx+5*by;ax,ay=Px1[bp],Py1[bp];az=(bz-Rh[ax+5*ay])&63;am[ax+5*ay]^=1<<az;xm,xp,zm=(ax+4)%5,(ax+1)%5,(az-1)&63
 for yy in R5:am[xm+5*yy]^=1<<az;am[xp+5*yy]^=1<<zm
def r4(b1,c):B=aL(cI(aL(cI(b1,1)),2));D=aL([x^y for x,y in zip(cI(B,3),cI([a^b for a,b in zip(B,c)],3))]);return((~D[4]&Q6)&(D[0]|D[1]|D[2]|D[3]))|(D[0]&~D[2]&Q6)|(D[1]&~D[3]&Q6)
def g0(piv,v,c=N_):
 while v:
  p=cz(v)
  if p in piv:
   v^=piv[p]
   if c is not N_:c[0]+=1
  else:break
 return v
def g1(piv,v):
 v=g0(piv,v)
 if v:piv[cz(v)]=v
 return 1 if v else 0
def g2(piv,row,msk,comb=0,pc=N_,c=N_):
 while row&msk:
  p=cz(row)
  if p in piv:
   row^=piv[p]
   if pc is not N_:comb^=pc[p]
   if c is not N_:c[0]+=1
  else:
   piv[p]=row
   if pc is not N_:pc[p]=comb
   return T_,0
 return(row==0),comb
def g3(piv,vecs,lim=99):
 tp,add={},0
 for v in vecs:
  r=g0(piv,v)
  while r:
   p=cz(r)
   if p in piv:r^=piv[p]
   elif p in tp:r^=tp[p]
   else:
    tp[p]=r;add+=1
    if add>=lim:return lim
    break
 return add
def g4(piv,c=N_):
 ks=o_(piv,reverse=T_)
 for p in ks:
  pv=piv[p]
  for q in ks:
   if q<p and((piv[q]>>p)&1):
    piv[q]^=pv
    if c is not N_:c[0]+=1
 return piv
def g5(piv,n,cap=128):
 g4(piv);out=[]
 for c in Z(n):
  if c in piv:continue
  if L_(out)==cap:break
  out.append((1<<c)|S_(1<<p for p,pv in piv.items()if p<c and((pv>>c)&1)))
 return out
def rv_(piv,n,vecs,cap=999,cn=N_):
 out=[]
 for c in Z(n):
  if c in piv:continue
  if L_(out)==cap:break
  v=l_(vecs[c])
  for p,pv in piv.items():
   if p<c and((pv>>c)&1):
    ix(v,vecs[p])
    if cn is not N_:cn[0]+=1
  out.append(v)
 return out
def sx(vals):
 out=[0]*(1<<L_(vals))
 for p,vp in J(vals):
  bit=1<<p
  for m in Z(bit):out[m|bit]=out[m]^vp
 return out
def pc_(rows,Bs,n,st=N_):
 a={}
 for y,z,d,j in rows:
  q=5*y;f=[]
  for x in R5:
   v=S_(1<<i for i in Z(n)if(Bs[i][x+q]>>z)&1)
   if st is not N_:
    for p in o_(a):
     if(v>>p)&1:v^=a[p];st[0]+=1
   f.append(v)
  if d:
   c=-1
   for h in d:
    if not g0(a,xs(f,h)):c=-2;break
    if c<0:c=h
   if c>=0:g1(a,xs(f,c))
  else:
   g,b=99,N_
   for o,m in j:
    if st is not N_:st[1]+=1
    l,k=xs(f,o),xs(f,m);e=g3(a,(l,k),g)
    if e<g:
     g,b=e,(l,k)
     if g==0:break
   if b:g1(a,b[0]);g1(a,b[1])
 return a
def nw(N):
 LM=(1<<64*N)-1;RL,RH=[0]*64,[0]*64
 for r in U:lo=((1<<(64-r))-1)if r else Q6;hi=Q6^lo;RL[r]=S_(lo<<(64*k)for k in Z(N));RH[r]=S_(hi<<(64*k)for k in Z(N))
 j6=[S_(RC[rd]<<(64*k)for k in Z(N))for rd in R5]
 def j4(x,r):return(((x&RL[r])<<r)|((x&RH[r])>>(64-r)))if r else x
 def Lnw(A):
  C=cpr_(A);D=[C[(x+4)%5]^j4(C[(x+1)%5],1)for x in R5];B=[0]*25
  for i in H:B[Pd[i]]=j4(A[i]^D[i%5],Rh[i])
  return B
 def cnw(B,rd):A=[B[5*y+x]^((LM^B[5*y+(x+1)%5])&B[5*y+(x+2)%5])for y in R5 for x in R5];A[0]^=j6[rd];return A
 return LM,j4,Lnw,cnw
def lt4():mx=[S_(1<<l for l in Z(256)if(l>>a)&1)for a in R8];mxx=[[mx[a]&mx[b]for b in R8]for a in R8];p28=[mxx[a][b]for a in R8 for b in Z(a+1,8)];return[xs(mx[:4],m)for m in Z(16)],[xs(mx[4:],m)for m in Z(16)],[[xs(p28[4*g:4*g+4],m)for m in Z(16)]for g in R7],mxx
def sP():
 ic_=[1,0,0,0,0]
 for _ in Z(191):ic_=[ic_[x]^ic_[(x+4)%5]^r6(ic_[(x+1)%5],1)for x in R5]
 f1=[[r6(ic_[(t-x)%5],z)for t in R5]for x in R5 for z in U];e5=[[f1[(x<<6)+z][t]^((1<<z)if t==x else 0)for t in R5]for x in R5 for z in U];SL=[[[]for _ in T]for _ in T]
 for d in T:
  for v in T:SL[d][C_[v]^C_[v^d]].append(v)
 Y,cw_,I,mw_,cq_=[],[0]*32,[[]for _ in T],[9]*32,[[[]for _ in T]for _ in T]
 for d in T:
  W=[o for o in T if SL[d][o]];Y.append(W);w=(L_(W)-1).bit_length();cw_[d]=w
  for o in W:
   I[o]+=[d];mw_[o]=min(mw_[o],w);ss=SL[d][o];pv={}
   for s in ss:g1(pv,s^ss[0])
   cq_[d][o]=[(m,pa(ss[0],m))for m in g5(pv,5)]
 for o in T:I[o].sort(key=lambda d:cw_[d])
 alw,bbt,af_,h1_=[[0]*32 for _ in Z(2)],[[1]*5]+[[0]*5 for _ in Z(31)],[[0]*5 for _ in T],[[1]*5]+[[0]*5 for _ in Z(31)];pok=[[[3,3]]+[[0,0]for _ in Z(31)]for _ in Z(2)]
 for d in Z(1,32):
  for b in T:
   o=C_[b]^C_[b^d];g7=1<<(d+(((b>>3)&1)<<5)+(((b>>4)&1)<<6));alw[0][o]|=g7
   if cw_[d]!=4:alw[1][o]|=g7
   for x in R5:bbt[o][x]|=1<<((d>>x)&1)
 for o in Z(1,32):
  for f7 in(0,1):
   m3=m4=0;a=alw[f7][o]
   for v4 in(0,1):
    for v3 in(0,1):
     dm=(a>>(32*v3+64*v4))&Q3
     if dm&0x00FF00FF:m3|=1<<v3
     if dm&0xFF00FF00:m3|=1<<(2|v3)
     if dm&0x0000FFFF:m4|=1<<v4
     if dm&0xFFFF0000:m4|=1<<(2|v4)
   pok[f7][o]=[m3,m4]
  for d in I[o]:
   for n in R5:
    if L_({(C_[v]>>n)&1 for v in SL[d][o]})==2:af_[o][n]|=1<<d
  a=alw[0][o];i7=(a|(a>>32)|(a>>64)|(a>>96))&Q3
  for n in R5:h1_[o][n]=1 if(af_[o][n]&i7)else 0
 wk_,wf_=[[]for _ in T],[[[[0,0]for _ in R8]for _ in T]for _ in T]
 for d in Z(1,32):
  if cw_[d]!=2:continue
  K=[u for u in T if cbz(d,u)];ks=[m for m in Z(1,32)if S_(1 for u in K if not pa(u,m))==4 and all(cbz(a,b)for a in K if not pa(a,m)for b in K if not pa(b,m))][:8];wk_[d]=ks
  for o in Y[d]:
   for ki,km in J(ks):
    for rc in(0,1):
     d_=[v for v in SL[d][o]if pa(v,km)==rc]
     if d_:wf_[d][o][ki][rc]=S_(1<<n for n in R5 if L_({(C_[v]>>n)&1 for v in d_})==2)
 kf_=[[S_(1<<n for n in R5 if L_({(C_[b]>>n)&1 for b in T if(pa(b,m0)|(pa(b,m1)<<1)|(pa(b,m2)<<2))==cs})==2)for cs in R8]for m0,m1,m2 in K10];A,e9=[[[]for _ in U]for _ in R5],[[]for _ in Z(320)]
 for y in(3,4):
  for x in R5:
   ln=x+5*y;yp,a1=(2*x+3*y)%5,Rh[ln]
   for z in U:
    if ln>=17 or(x==1 and y==3 and z>=56):r=(yp<<6)+((z+a1)&63);A[x][z]+=[(r,y)];e9[r]+=[(y,x,z)]
 i_=[(A[x][z][0][0],A[x][z][1][0],A[x][z][0][1]-3,A[x][z][1][1]-3,x+15,x+20,z)for x in R5 for z in U if L_(A[x][z])==2];i1={((x<<6)+z):(A[x][z][0][0],A[x][z][1][0])for x in R5 for z in U if L_(A[x][z])==2};c6=[Rh[6*x]for x in R5];c1=[[(p//5!=q//5)and bool((set(Y[1<<(p%5)])&set(Y[1<<(q%5)]))-{0})for q in H]for p in H];f=[(x,a,b,Pd[x+5*a],Pd[x+5*b],Rh[x+5*a],Rh[x+5*b],(Rh[x+5*b]-Rh[x+5*a])&63)for x in R5 for y1 in R5 for y2 in Z(y1+1,5)for a,b in((y1,y2),(y2,y1))];L=L_(f);f2,c0,c3=[[]for _ in Z(L)],[[]for _ in Z(L)],[[[]for _ in U]for _ in Z(L)]
 for i in Z(L):
  for j in Z(L):
   if(i>>1)!=(j>>1)and c1[f[i][4]][f[j][3]]:f2[i]+=[j];c0[j]+=[i];c3[i][f[j][7]].append(j)
 def j0(n0,n1,n2,n3,a6):
  w4=0
  while a6:
   z=cz(a6);a6&=a6-1;w=VL[((n0>>z)&1)|(((n1>>z)&1)<<1)|(((n2>>z)&1)<<2)|(((n3>>z)&1)<<3)|16]
   if w<0 or w4+w>4:return-1
   w4+=w
  return w4
 h6,G=set(),[]
 for O in Z(L):
  j1,b5,h_,d7=(-f[O][7])&63,f[O][5],f[O][6],f[O][3]//5
  for e2 in c3[O][j1]:
   if O>=(e2^1):continue
   f0=f[e2][4]//5;i0=(d7==f0)
   for e0 in c0[O]:
    if(e0>>1)==(e2>>1):continue
    d9=f[e0][4]//5;e_=i0 or(d9==f0);i2=(b5-f[e0][7])&63
    for e3 in f2[e2]:
     if(e3>>1)in(e0>>1,O>>1):continue
     f6=f[e3][3]//5
     if not e_ and f6!=d7 and f6!=d9:continue
     for e4 in c3[e3][(-(f[e0][7]+f[e3][7]))&63]:
      if(e4>>1)in(e0>>1,O>>1,e2>>1)or not c1[f[e4][4]][f[e0][3]]:continue
      ku=tuple(o_((e0>>1,O>>1,e2>>1,e3>>1,e4>>1)))
      if ku in h6:continue
      es,g_,c9=(e0,O,e2,e3,e4),(b5,h_,b5,(b5+f[e3][7])&63,i2),{}
      for t in R5:
       for p in(f[es[t]][4],f[es[(t+1)%5]][3]):c9[(p//5,g_[t])]=c9.get((p//5,g_[t]),0)^(1<<(p%5))
      F=[(y,z,g)for(y,z),g in c9.items()if g]
      if S_(bc(g)for _,_,g in F)!=10:continue
      w3=S_(cw_[g]for _,_,g in F)
      if w3>19:continue
      h6.add(ku);nr,Q=L_(F),[]
      for y,z,g in F:
       ro=[]
       for o in Y[g]:
        b4=[0]*5
        for x in R5:
         if(o>>x)&1:
          xp,xm=(x+1)%5,(x+4)%5;b4[xp]^=1<<((z+c6[xp])&63);b4[xm]^=1<<((z+1+c6[xm])&63)
          if x==y:b4[x]^=1<<((z+c6[x])&63)
        ro.append(tuple(b4))
       Q.append(ro)
      b8=[[0]*5 for _ in Z(nr+1)]
      for i in Z(nr-1,-1,-1):
       for b4 in Q[i]:
        for x in R5:b8[i][x]|=b4[x]
       for x in R5:b8[i][x]|=b8[i+1][x]
      def h9(a0):
       B,a9=(F0 if a0 else 0),[(0,0,0,0,0,0)]
       while a9:
        sp,s0,s1,s2,s3,s4=a9.pop()
        if sp==nr:
         if a0:
          if not(s0|s1|s2|s3|s4):return T_
         elif not((s0|s1|s2|s3)&~s4):
          w4=j0(s0,s1,s2,s3,s4)
          if w4>=0:B+=16>>w4
         continue
        sf=b8[sp+1];ch=sf[0]|sf[1]|sf[2]|sf[3]|sf[4]
        for b0,b1,b2,b3,b4 in Q[sp]:
         n0,n1,n2,n3,n4=s0^b0,s1^b1,s2^b2,s3^b3,s4^b4
         if a0:
          if not((n0&~sf[0])|(n1&~sf[1])|(n2&~sf[2])|(n3&~sf[3])|(n4&~sf[4])):a9.append((sp+1,n0,n1,n2,n3,n4))
         elif not(((n0|n1|n2|n3)&~n4)&~ch)and j0(n0,n1,n2,n3,n4&~ch)>=0:a9.append((sp+1,n0,n1,n2,n3,n4))
       return B
      if not h9(T_):continue
      e8=h9(F0)
      if e8:
       rm=min(R5,key=lambda i:es[i]);cc=(e8<<(20-w3),w3,tuple(es[(rm+i)%5]for i in R5))
       if L_(G)<16 or cc[0]>G[-1][0]:G=o_(G+[cc],key=lambda c:-c[0])[:16]
 bz=(0,10,21,32,42,53)
 def i3(a1,wo,ko):
  B=[(0,0,())]
  for s,i9 in J((5,7,9,11,13)):B=[(w+wo[a1+s][a],k^ko[a1+s][a],d0+(a,))for w,k,d0 in B for a in Z(9)if w+wo[a1+s][a]<=i9]
  return B
 h3=N_
 for rank,(_,w3,es)in J(G):
  az=[0]*5
  for t in Z(1,5):az[t]=(az[t-1]+f[es[t-1]][6]-f[es[t]][5])&63
  V=[p for t in R5 for p in((f[es[t]][0],f[es[t]][1],az[t]),(f[es[t]][0],f[es[t]][2],az[t]))];wo,ko,f_,xb=[[0]*9 for _ in Z(10)],[[0]*9 for _ in Z(10)],[[[0]*5 for _ in Z(9)]for _ in Z(10)],[[[]for _ in Z(9)]for _ in Z(10)]
  for i,(px,py,pz)in J(V):
   for k in Z(9):
    d6=I[1<<px][k];wo[i][k]=cw_[d6];c2,d2=[0]*5,[0]*5
    for C in R5:
     if(d6>>C)&1:bp=C+5*py;n,ay=Px1[bp],Py1[bp];D=(pz-Rh[n+5*ay])&63;f9=(n<<6)+D;xb[i][k]+=[(n+5*ay,D)];ix(c2,f1[f9]);ix(d2,e5[f9])
    f_[i][k]=d2;ko[i][k]=S_(((((c2[0]>>z)&1)|(((c2[1]>>z)&1)<<1)|(((c2[2]>>z)&1)<<2)|(((c2[3]>>z)&1)<<3)|(((c2[4]>>z)&1)<<4))<<(5*s))for s,z in J(bz))
  g6={}
  for w,key,d0 in i3(0,wo,ko):g6.setdefault(key,[]).append((w,d0))
  N,f5,cb3,a8=999,N_,N_,N_
  for w,key,e6 in i3(5,wo,ko):
   for lw,g9 in g6.get(key,()):
    if lw+w>24:continue
    ks=g9+e6;d=[0]*5
    for i in Z(10):ix(d,f_[i][ks[i]])
    if(d[0]|d[1]|d[2]|d[3]|d[4]).bit_count()>13:continue
    X=[0]*25
    for i in Z(10):
     for ln,D in xb[i][ks[i]]:X[ln]^=1<<D
    a2=[X[x+5*y]^d[x]for y in R5 for x in R5];m1=S_(mw_[r5(a2,y,z)]for y in R5 for z in U if r5(a2,y,z))
    if m1<N:
     N,f5,a8=m1,ks,a2;a3=[0]*25
     for px,py,pz in V:a3[px+5*py]|=1<<pz
     cb3=aL(a3)
  if N<=128:h3=(rank,w3,es,V,f5,N,cb3,a8);break
 rank,w3,es,V,ks,N,cb3,a8=h3;d3=[[r5(a8,y,z)for z in U]for y in R5];eqs,ea2,el=[],[],[]
 for i,(x3,y3,z3)in J(V):
  for m5,rv in cq_[I[1<<x3][ks[i]]][1<<x3]:
   eqs.append((y3,z3,m5,rv));c8=[0]*25
   for C in R5:
    if(m5>>C)&1:bL(c8,C,y3,z3)
   ea2.append(c8);el.append([l for l in H if c8[l]])
 ar=[]
 for y in R5:
  for z in U:
   g=d3[y][z]
   if not g:continue
   h4=[d for d in I[g]if cw_[d]==mw_[g]];g8,b_=[],[]
   for d in h4:
    c7,b9=[0]*25,[0]*5
    for C in R5:
     if(d>>C)&1:n,ay,D=Px[C][y],C,(z+Pf[C][y])&63;c7[n+5*ay]^=1<<D;ix(b9,e5[(n<<6)+D])
    for yy in R5:
     for t in R5:c7[t+5*yy]^=b9[t]
    g8.append(c7);b_.append([((Px[cz(m5)][y]<<6)+((z+Pf[cz(m5)][y])&63),cz(m5))for m5,_ in cq_[d][g]if bc(m5)==1])
   ar.append((y,z,g,h4,g8,b_))
 b6=[(h1,h2)for h1 in Z(1,32)for h2 in Z(h1+1,32)if(h1^h2)>h2];a7,a_=[0]*32,[0]*32
 for g in Z(1,32):
  def i8(v0):return all(not pa(C_[a]^C_[b]^C_[a^b]^C_[0],g)for a in v0 for b in v0)
  for h in Z(1,32):
   if i8([u for u in T if not pa(u,h)]):a7[g]|=1<<h
  for pi,(h1,h2)in J(b6):
   if i8([u for u in T if not(pa(u,h1)or pa(u,h2))]):a_[g]|=1<<pi
 c4,c_=[],[[]for _ in Z(24)]
 for y in R5:
  for z in U:
   if d3[y][z]:continue
   er=[(e,g)for e in Z(24)if(g:=r5(ea2[e],y,z))]
   if er:
    i6=L_(c4);c4.append((y,z,er))
    for e,g in er:c_[e]+=[(i6,g)]
 d1,c5=(1<<32)-1,(1<<L_(b6))-1;E,bm9,f3=[(0,0)],0,{}
 for m in Z(1,13):
  nb=[]
  for bm,f8 in E:
   d4,d5,e7,a5={},{},{},bm
   while a5:
    e=cz(a5);a5&=a5-1
    for r,rm in c_[e]:b7=d4.get(r,d1)&a7[rm];d4[r]=b7;h5=d5.get(r,c5)&a_[rm];d5[r]=h5;e7[r]=1 if b7 else(2 if h5 else 3)
   a4=(~bm)&0xFFFFFF
   while a4:
    e=cz(a4);a4&=a4-1;h0=f8
    for r,rm in c_[e]:b7=d4.get(r,d1)&a7[rm];h0+=(1 if b7 else(2 if(d5.get(r,c5)&a_[rm])else 3))-e7.get(r,0)
    nb.append((h0,bm|(1<<e)))
  nb.sort(key=lambda x:x[0]);sm,nx=set(),[]
  for c,mk in nb:
   if mk not in sm:
    sm.add(mk);nx.append((mk,c))
    if L_(nx)==16:break
  E=nx
  if m==9:bm9=E[0][0]
  if m in(10,11,12):f3[m]=l_(E)
 ef=[e for e in Z(24)if(bm9>>e)&1];er=[e for e in Z(24)if not((bm9>>e)&1)];ec=[x for m in(10,11,12)for x in([[e for e in Z(24)if((mk^bm9)>>e)&1]for mk,_ in f3[m]if(mk&bm9)==bm9][:2])]
 def i5(f4):
  i4,B=set(f4),[]
  for y,z,h8 in c4:
   h1,h2,S=d1,c5,F0
   for e,g in h8:
    if e in i4:S=T_;h1&=a7[g];h2&=a_[g]
   if S:d8=[h for h in Z(1,32)if(h1>>h)&1];B.append((y,z,d8,[]if d8 else[b6[i]for i in Z(L_(b6))if(h2>>i)&1]))
  return B
 Cb=[S_(1<<(((x+5*y)<<6)+z)for y in F_ if(x+5*y)<16 or(x+5*y==16 and z<56))for x in R5 for z in U]
 def _bmb(C,by,bz):n,az=Px[C][by],(bz+Pf[C][by])&63;ln=n+5*C;return Cb[(((n+4)%5)<<6)+az]^Cb[(((n+1)%5)<<6)+((az-1)&63)]^(1<<((ln<<6)+az)if ln<16 or ln==16 and az<56 else 0)
 h7=[[[_bmb(C,by,bz)for bz in U]for by in R5]for C in R5];return NS(B=ic_,l=rank,F=w3,J=es,h=N,K=L_(G),o=bm9,f=51,E=L_(ec),q=cb3,d=d3,x=eqs,v=ea2,I=el,m=ar,w=ef,y=er,a={e:ri for ri,e in J(er)},j=ec,z=i5(ef),L=[i5(x)for x in ec],g=cq_,t=cw_,b=alw,n=bbt,e=af_,A=h1_,c=pok,H=wk_,G=wf_,C=kf_,s=i_,u=i1,i=e9,D=lt4(),k=nw(64),r=Cb,p=h7,)
def sE(sd,P,rf=N_):
 n9,q,CL=bytes.fromhex(sd),[6488156],Cw-Ir
 def ov(x):return q[0]+x>CL
 c3,e4,e9,b3=P.k;k8=[UP("<96Q",S2(n9+bytes([k])).digest(768))for k in F_];q[0]+=6*12600+48*6420;c4=[]
 for r7 in Z(3):
  c0=c1=0;j0=[]
  for s in U:i=64*r7+s;v0,v1=k8[i&3][2*(i>>2)],k8[i&3][2*(i>>2)+1];c0|=v0<<(64*s);c1|=v1<<(64*s);j0.append((v0,v1))
  st=[c0,c1]+[0]*23
  for rd in R5:st=b3(e9(st),rd)
  for s in U:
   sh=64*s;o=[(st[l]>>sh)&Q6 for l in Z(16,25)];m3=200-(((~(o[1]^o[6])&Q6)|r6(~(o[3]^o[8])&Q6,14)).bit_count()+(~(o[2]^o[7])&Q6).bit_count()+((~((0x86^(o[0]>>56))^(o[5]>>56)))&255).bit_count())
   if L_(c4)<8 or m3>c4[-1][0]:c4=o_(c4+[(m3,[j0[s][0],j0[s][1]]+[0]*23,[(st[l]>>sh)&Q6 for l in H])],key=lambda t:-t[0])[:8]
 cb,cp=S2(n9+b"\x04").digest(65536),[0];q[0]+=6600
 def j5():
  p=cp[0];cp[0]=p+1
  if p and(p%136)==0:q[0]+=6600
  return cb[p]
 def rmd(n):
  r=j5()&15
  while r>=n:r-=n
  return r
 ar,na=P.m,L_(P.m);bA,vr=[0]*25,[]
 for i,(_,_,_,t_,s8,_)in J(ar):
  if L_(t_)<=1:ix(bA,s8[0])
  else:vr.append(i)
 def s1(A1,c_,V=N_):
  b0=b1=0
  for i,(r0,r1,x0,x1,_,_,_)in J(P.s):
   K,d1,cd=r5(A1,r0>>6,r0&63),r5(A1,r1>>6,r1&63),c_[i];m0,m1=P.c[0][K][x0],P.c[0][d1][x1]
   if cd:m1=((m1&5)<<1)|((m1&10)>>1)
   if not(m0&m1):
    b0+=1
    if V is N_:return b0,b1
    continue
   q0,q1=P.c[1][K][x0],P.c[1][d1][x1]
   if cd:q1=((q1&5)<<1)|((q1&10)>>1)
   if q0&q1:continue
   b1+=1
   if V is not N_:
    if m0&q1:V[r0]=0
    elif q0&m1:V[r1]=0
    else:V[r0]=V[r1]=0
  return b0,b1
 def sA(A1,tc,c_):
  nz=w3=0
  for y in R5:a0,a1,a2,a3,a4=A1[5*y:5*y+5];nz+=bc(a0|a1|a2|a3|a4);w3+=((a0|a1)&(a1|a2)&(a2|a3)&(a3|a4)&(a4|a0)).bit_count()
  if 320-nz>28:return N_
  b0,b1=s1(A1,c_)
  if b0>0:return N_
  c6={}
  for i in Z(na):
   for b8,ay in ar[i][5][tc[i]]:c6.setdefault(b8,[]).append(ay)
  q7=S_(1 for b8,e1 in c6.items()if L_(e1)>=2 and S_(1 for ay in e1 if(d:=r5(A1,ay,b8&63))and not P.A[d][b8>>6])>=2);return(nz<<1)+w3+6*b1+(q7<<10)
 def ssol(A1,C1,d3,V,c2):
  D0=[[(64*x+z)<<1 for z in U]for x in R5];C0=[[(320+64*x+z)<<1 for z in U]for x in R5];nv=640;B0=[[[0]*64 for _ in R5]for _ in R5]
  for y in R5:
   for x in R5:
    ln=x+5*y;xp,yp,j7=y,(2*x+3*y)%5,Rh[ln]
    for z in U:
     zp=(z+j7)&63
     if ln>=17 or(x==1 and y==3 and z>=56):B0[xp][yp][zp]=D0[x][z]
     else:B0[xp][yp][zp]=nv<<1;nv+=1
  Dm=[[Ln]*64 for _ in R5]
  for x in R5:
   for z in U:
    if x>=2 or(x==1 and z>=56):Dm[x][z]=nv<<1;nv+=1
  d4,o2=[[Ln]*64 for _ in R5],[[Ln]*64 for _ in R5]
  for r in Z(320):
   for y,x,z in P.i[r]:
    if Dm[x][z]!=Ln:ln=x+5*y;(d4 if y==3 else o2)[r>>6][r&63]=Dm[x][z]^(((C1[ln-17]>>z)&1)if ln>=17 else((d3>>(z-56))&1))
  fz,fo=[0]*5,[0]*5
  for r in Z(320):
   do=r5(A1,r>>6,r&63)
   for xp,dx,dz in P.i[r]:
    bm=P.n[do][xp]
    if bm==1:fz[dx]|=1<<dz
    elif bm==2:fo[dx]|=1<<dz
  I,iu=[],[]
  for r in Z(320):
   y,z=r>>6,r&63;do=r5(A1,y,z);G=[B0[x][y][z]for x in R5]+[d4[y][z],o2[y][z]]
   if do==0:
    I.append(N_)
    for x in R5:
     if G[x]<Ln:iu.append(G[x]^1)
   else:
    g9,e5=V[r],M7
    for xp,dx,dz in P.i[r]:
     if(fz[dx]>>dz)&1:e5&=BM[xp][1]
     if(fo[dx]>>dz)&1:e5&=BM[xp][2]
    if g9 and not(P.b[1][do]&e5):g9=0
    W,nf=P.b[g9][do],c2[r]
    if nf:
     fm=Q3
     for ax in R5:
      if(nf>>ax)&1:fm&=P.e[do][ax]
     d6=fm|(fm<<32)|(fm<<64)|(fm<<96)
     if W&d6&e5:W&=d6
     elif g9 and(P.b[0][do]&d6&e5):W=P.b[0][do]&d6
    for i,mk,sh in((5,BM[5][1],32),(6,Q6,64)):
     if G[i]==Ln:W=(W|(W>>sh))&mk;W|=W<<sh
    I.append([W,G])
  for _ in(0,1):
   dg=[0]*nv
   for br in I:
    if br is N_:continue
    W,G=br
    for i,mk,sh in((6,Q6,64),(5,BM[5][1],32)):
     if G[i]!=Ln and(W&mk)==((W>>sh)&mk):G[i]=Ln
     if G[i]!=Ln:dg[G[i]>>1]+=1
   for br in I:
    if br is N_:continue
    for i,mk,sh in((5,BM[5][1],32),(6,Q6,64)):
     if br[1][i]!=Ln and dg[br[1][i]>>1]==1:W=(br[0]|(br[0]>>sh))&mk;br[0]=W|(W<<sh);br[1][i]=Ln
  for br in I:
   if br is not N_:br.append([i for i in R7 if br[1][i]!=Ln])
  vf,e0,tp,rk,n0=[0]*nv,[0]*nv,[0]*nv,[0]*nv,[0]*nv;tr,tl,qh,dl,h4,S,ws=[],[],[0],[0],[N_],[],[[]for _ in Z(2*nv)]
  def lv(l):f=vf[l>>1]&3;return((f-1)^(l&1))if f else-1
  def a7(l,k,i):
   v,i6=l>>1,(l&1)^1;f=vf[v]&3
   if f:return(f-1)==i6
   vf[v]=(vf[v]&~7)|(i6+1)|(i6<<2);e0[v]=dl[0];tp[v]=L_(tr);rk[v]=k;n0[v]=i;tr.append(l);return T_
  def bu(W,ac,vs,dr=-1):
   q[0]+=134;m=W
   for i in ac:
    if i!=dr and vs[i]>=0:m&=BM[i][vs[i]+1]
   return m==0
  def pb(f4):
   br=I[f4]
   if br is N_:return T_
   W,G,ac=br;m=W;vs=[-1]*7
   for i in ac:
    v=lv(G[i]);vs[i]=v
    if v>=0:m&=BM[i][v+1]
   if not m:
    for i in ac:
     if vs[i]>=0 and bu(W,ac,vs,i):vs[i]=-1
    h4[0]=[G[i]^vs[i]for i in ac if vs[i]>=0];return F0
   for i in ac:
    if vs[i]<0:
     if not(m&BM[i][2]):a7(G[i]^1,3,f4)
     elif not(m&BM[i][1]):a7(G[i],3,f4)
   return T_
  q[0]+=320000
  for u in iu:
   if not a7(u,0,0):return N_
  q[0]+=50000
  for r in Z(320):
   if not pb(r):return N_
  q[0]+=110000;x3,x5,xw,dg=[],[],[[]for _ in Z(nv)],[0]*nv
  def r8(g,l7,j7):
   for v in g:dg[v]+=1
   wp=0
   for k in Z(L_(g)):
    if wp<2 and not(vf[g[k]]&3):g[wp],g[k]=g[k],g[wp];wp+=1
   X=j7+L_(l7);l7.append(g);xw[g[0]].append((X,0));xw[g[1]].append((X,1))
  for x in R5:
   for z in U:r8([C0[(x+4)%5][z]>>1,C0[(x+1)%5][(z-1)&63]>>1,D0[x][z]>>1],x3,0);r8([C0[x][z]>>1]+[B0[y][(2*x+3*y)%5][(z+Rh[x+5*y])&63]>>1 for y in Z(3)]+[(D0[x][z]if(x>=2 or(x==1 and z>=56))else B0[3][(2*x+9)%5][(z+Rh[x+15])&63])>>1],x5,320)
  go=[[]for _ in Z(nv)]
  for r,br in J(I):
   if br is not N_:
    for i in br[2]:v=br[1][i]>>1;dg[v]+=1;go[v]+=[r]
  def n1():
   while qh[0]<L_(tr):
    if ov(25000):return-1
    q[0]+=118;l=tr[qh[0]];qh[0]+=1;v,fl=l>>1,l^1;wl,i=ws[fl],0
    while i<L_(wl):
     if ov(25000):return-1
     q[0]+=104;a9=wl[i];G=S[a9];sl=1 if G[1]==fl else 0;k0=G[sl^1]
     if lv(k0)==1:i+=1;continue
     for k in Z(2,L_(G)):
      if lv(G[k])!=0:nl=G[k];G[k]=fl;G[sl]=nl;wl[i]=wl[-1];wl.pop();ws[nl]+=[a9];break
     else:
      i+=1
      if not a7(k0,4,a9):h4[0]=l_(G[:32]);return 0
    wl,i=xw[v],0
    while i<L_(wl):
     X,sl=wl[i];g=x3[X]if X<320 else x5[X-320];q[0]+=102 if X<320 else 134
     for k in Z(2,L_(g)):
      vk=g[k]
      if not(vf[vk]&3):g[sl],g[k]=vk,g[sl];wl[i]=wl[-1];wl.pop();xw[vk]+=[(X,sl)];break
     else:
      i+=1;vo=g[sl^1];fo=vf[vo]&3;p=0
      for k in Z(L_(g)):
       if k!=(sl^1):p^=(vf[g[k]]&3)-1
      if not fo:a7((vo<<1)|(p^1),1 if X<320 else 2,X if X<320 else X-320)
      elif(p^(fo-1))&1:h4[0]=[(u<<1)|((vf[u]&3)-1)for u in g];return 0
    for f4 in go[v]:
     if ov(25000):return-1
     q[0]+=320
     if not pb(f4):return 0
   return 1
  if n1()<=0 or ov(165000):return N_
  q[0]+=165000;c8,hp,an,ab,f0=[0]*nv,[],0,0,[256]
  for v in Z(nv):
   if dg[v]and not(vf[v]&3):
    if not an:ab=j5();j=ab&15;an=1
    else:j=ab>>4;an=0
    pr=0
    if v<320 and v in P.u:r0,r1=P.u[v];b0,b1=I[r0],I[r1];pr=max(16384,24000-(((b0[0].bit_count()if b0 else 1)+(b1[0].bit_count()if b1 else 1))<<4))
    elif 640<=v<1720:pr=2048
    c8[v]=(dg[v]<<2)+pr+j;hp.append((-c8[v],v))
  hq.heapify(hp)
  def bt(h6):
   if dl[0]<=h6:return
   g8=tl[h6];del tl[h6:]
   while L_(tr)>g8:v=tr.pop()>>1;vf[v]&=~3;hq.heappush(hp,(-c8[v],v));q[0]+=40
   qh[0]=g8;dl[0]=h6
  def i2(v):
   c8[v]+=f0[0]
   if c8[v]>60000:
    for i in Z(nv):c8[i]>>=4
    f0[0]=max(1,f0[0]>>4)
   hq.heappush(hp,(-c8[v],v))
  def rs_(pl):
   v=pl>>1;k,i=rk[v],n0[v]
   if k in(1,2):return[(u<<1)|((vf[u]&3)-1)for u in(x3[i]if k==1 else x5[i])if u!=v]
   if k==4:return[x for x in S[i]if(x>>1)!=v]
   if k==3:
    W,G,ac=I[i];pp=tp[v];vs=[-1]*7;bi=-1
    for j in ac:
     u=G[j]>>1
     if u==v:bi=j;vs[j]=lv(G[j])^1
     elif(vv:=lv(G[j]))>=0 and tp[u]<pp:vs[j]=vv
    for j in ac:
     if j!=bi and vs[j]>=0 and bu(W,ac,vs,j):vs[j]=-1
    return[G[j]^vs[j]for j in ac if j!=bi and vs[j]>=0]
   return[]
  def i9(mc):
   pr=n1()
   if pr<=0:return pr
   cf=0
   while cf<mc:
    if ov(25000):return-2
    pr=n1()
    if pr<0:return-2
    if pr==0:
     cf+=1
     if dl[0]==0:return 0
     p8,h2,lc,sn=dl[0],[0],[0],set()
     def al(G):
      for l in G:
       vv=l>>1
       if e0[vv]==0 or vv in sn:continue
       sn.add(vv);q[0]+=160;i2(vv)
       if q[0]>CL:return
       if e0[vv]==p8:h2[0]+=1
       else:lc.append(l)
     al(h4[0])
     if q[0]>CL:return-2
     e3,pl=L_(tr)-1,0
     while h2[0]>0:
      while e3>=0 and(tr[e3]>>1)not in sn:e3-=1;q[0]+=20
      if q[0]+620>CL:return-2
      if e3<0:break
      pl=tr[e3];e3-=1;sn.remove(pl>>1);h2[0]-=1
      if h2[0]==0:break
      al(rs_(pl))
     lc[0]=pl^1;b=0;q[0]+=620
     if L_(lc)>1:bi=max(Z(1,L_(lc)),key=lambda i:e0[lc[i]>>1]);lc[1],lc[bi]=lc[bi],lc[1];b=e0[lc[1]>>1]
     bt(b)
     if L_(lc)==1:a7(lc[0],0,0)
     else:a9=L_(S);S.append(lc);ws[lc[0]].append(a9);ws[lc[1]].append(a9);a7(lc[0],4,a9)
     f0[0]+=(f0[0]>>4)+1
    else:
     dv=-1
     while hp:
      _,v=hq.heappop(hp)
      if not(vf[v]&3):dv=v;break
     if dv<0:return 1
     tl.append(L_(tr));dl[0]+=1;ph=0 if(dv<320 or(640<=dv<1720))else((vf[dv]>>2)&1)
     if(j5()&63)==0:ph^=1
     a7((dv<<1)|(ph^1),0,0)
   return-1
  return(B0,D0,lv,e0,bt,a7,i2,S,ws,i9)if i9(50)==1 else N_
 def exv(DM,A1,h0,C1,d3,c2):
  M0=[0]*16+[d3<<56]+l_(C1);B0,Bm=aL(DM),aL(M0);q[0]+=8000
  if ov(2200000):return 0,N_
  f8,u3={},{}
  for y in R5:
   for z in U:
    d=r5(B0,y,z)
    if not d:continue
    for m5,rr in P.g[d][r5(A1,y,z)]:
     g7=0
     for bx in R5:
      if(m5>>bx)&1:rr^=(Bm[bx+5*y]>>z)&1;g7^=P.p[bx][y][z]
     ok,cm=g2(f8,g7|((rr&1)<<1080),Mk,1<<((y<<6)+z),u3)
     if not ok:
      rs=[]
      while cm and L_(rs)<16:ri=cz(cm);cm&=cm-1;rs.append(ri)
      q[0]+=1405000;return-1,rs
  q[0]+=1980000;g4(f8);fc=[c for c in Z(1080)if c not in f8];dk=min(319,L_(fc))
  if dk<170:return 0,N_
  fc=fc[:dk]
  for p,pv in f8.items():
   if pv>>1080:M0[p>>6]^=1<<(p&63)
  VT=[0]*1080
  for bi,c in J(fc):VT[c]=1<<bi
  for p,pv in f8.items():VT[p]=xs(VT,pv&Mk&~(1<<p))
  cv=[xs(VT,P.r[i])for i in Z(320)]
  def s7(bx,by,bz):ax,ay=Px[bx][by],bx;az=(bz+Pf[bx][by])&63;ln=ax+5*ay;v=cv[(((ax+4)%5)<<6)+az]^cv[(((ax+1)%5)<<6)+((az-1)&63)];return(v^VT[(ln<<6)+az])if(ln<16 or(ln==16 and az<56))else v
  Bc,wp,l9,k3,i4=aL(M0),{},0,0,[0]
  if ov(500000):return 0,N_
  for ps in(0,1):
   for y in R5:
    for z in U:
     d=r5(B0,y,z)
     if ps==0 and d==0:
      l9+=1;nf=c2[(y<<6)+z];bc=r5(Bc,y,z)if nf else 0;rd=[g0(wp,s7(x,y,z),i4)for x in R5];br,ba=0,99
      for rt,ms in J(K10):
       if nf and(P.C[rt][pa(bc,ms[0])|(pa(bc,ms[1])<<1)|(pa(bc,ms[2])<<2)]&nf)!=nf:continue
       ad=g3(wp,[xs(rd,m5)for m5 in ms],ba)
       if ad<ba:
        ba,br=ad,rt
        if ad==0:break
      for m5 in K10[br]:g1(wp,xs(rd,m5))
     elif ps==1 and P.t[d]==2:
      k3+=1;nf=c2[(y<<6)+z];do=r5(A1,y,z)if nf else 0;bc=r5(Bc,y,z)if nf else 0;rd=[g0(wp,s7(x,y,z),i4)for x in R5];ff,bk,bs=F0,N_,F0
      for ki,m5 in J(P.H[d]):
       sf=(not nf)or((P.G[d][do][ki][pa(bc,m5)]&nf)==nf);kr=xs(rd,m5)
       if sf and not g0(wp,kr):ff=T_;break
       if bk is N_ or(sf and not bs):bk,bs=kr,sf
      if not ff and bk is not N_:g1(wp,bk)
  q[0]+=20000+1024*l9+352*k3+50*i4[0];b7=dk-L_(wp)
  if b7<170 or ov(400000):return 0,N_
  m7,k6=[0],[0];g4(wp,m7);VM=[[0]*17 for _ in Z(dk)]
  for mb in Z(1080):
   m,ln,b6=VT[mb],mb>>6,1<<(mb&63)
   while m:bi=cz(m);m&=m-1;VM[bi][ln]|=b6
  VF=rv_(wp,dk,VM,999,k6);q[0]+=75000+36*m7[0]+56*k6[0];h8=o_(wp)[:128];m8=[(y,z,m5,rr)for y in R5 for z in U if P.d[y][z]for m5,rr in P.g[r5(h0,y,z)][P.d[y][z]]];cM,f7,S=l_(M0),F0,[]
  def q8(cm):
   mk=[0]*25
   while cm:
    ei=cz(cm);cm&=cm-1;y,z,m5,_=m8[ei]
    for x in R5:
     if(m5>>x)&1:mk[x+5*y]^=1<<z
   return mk
  def o8(e7,a6=N_):
   k7=[]
   for i0 in Z(0,L_(e7),64):
    lm=min(64,L_(e7)-i0);st=[S_((cM[l]^e7[i0+k][l])<<(64*k)for k in Z(lm))for l in Z(17)]+[S_(cM[l]<<(64*k)for k in Z(lm))for l in Z(17,25)];aw=b3(e9(st),0)
    if a6 is not N_:
     for l in H:aw[l]^=S_(a6[l]<<(64*k)for k in Z(lm))
    bw=e9(aw)
    for k in Z(lm):sh=64*k;k7.append([(bw[l]>>sh)&Q6 for l in H])
   return k7
  for o0 in(0,1):
   if ov(1300000):return 0,N_
   Ab=kcp(cM,1);Bb=aL(Ab);Bs=o8(VF,Ab);q[0]+=((b7+3)//4)*1500;p1,s2,i3,n2,m2,Md={},{},[],N_,N_,(1<<b7)-1
   for ei,(y,z,m5,rr)in J(m8):
    by=5*y
    if(y,z)!=n2:n2=(y,z);m2=[S_(1<<bi for bi in Z(b7)if(Bs[bi][x+by]>>z)&1)for x in R5]
    ok,cm=g2(p1,xs(m2,m5)|(((rr^pa(r5(Bb,y,z),m5))&1)<<b7),Md,1<<ei,s2)
    if not ok:i3.append(cm)
   q[0]+=470000;S=i3[:16]
   if not i3:f7=T_;break
   if o0==1 or not h8:break
   j8=[q8(cm)for cm in S];nc=L_(j8);r2=o8([VM[ci]for ci in h8]);q[0]+=((L_(h8)+3)//4)*(1500+(nc<<8));sp,sr={},{}
   for k,bk in J(r2):g2(sp,S_(1<<ci for ci in Z(nc)if S_(((bk[l]^Bb[l])&j8[ci][l]).bit_count()for l in H)&1),(1<<nc)-1,1<<k,sr)
   rm,ch=(1<<nc)-1,0
   while rm:
    p=cz(rm)
    if p in sp:rm^=sp[p];ch^=sr[p]
    else:break
   if rm==0 and ch:
    while ch:k=cz(ch);ch&=ch-1;ix(cM,VM[h8[k]])
   else:break
  if not f7:
   I=N_
   for cm in S:
    mk,W=q8(cm),[0]*25
    for by in R5:
     for bx in R5:
      mm=mk[bx+5*by]
      while mm:bz=cz(mm);mm&=mm-1;bL(W,bx,by,bz)
    rs=[(y<<6)+z for y in R5 for z in U if r5(W,y,z)]
    if rs and(I is N_ or L_(rs)<L_(I)):I=rs[:16]
   q[0]+=55000;return-1,I
  d2=b7-L_(p1)
  if d2<68:q[0]+=10000;return d2,N_
  g4(p1);V0=l_(cM)
  for p,pv in p1.items():
   if pv>>b7:ix(V0,VF[p])
  Vb,Vd=rv_(p1,b7,VF,128),rv_(p1,b7,Bs,128);q[0]+=350000;return L_(Vb),(V0,DM,Vb,Vd)
 f1,j3=N_,0
 for e_ in Z(80):
  if f1 is not N_ or ov(2600000):break
  mi=(e_>>1)&7;M1,f5=c4[mi][1],c4[mi][2];C1=f5[17:25];d3=0x86^(f5[16]>>56);c_=[(((d3>>(z-56))&1)if l0==16 else((C1[l0-17]>>z)&1))^((C1[l1-17]>>z)&1)for _,_,_,_,l0,l1,z in P.s];d8,A1,ch=1<<29,N_,N_
  for _ in Z(16):
   tc,cA=[0]*na,l_(bA)
   for i in vr:k=rmd(L_(ar[i][3]));tc[i]=k;ix(cA,ar[i][4][k])
   sc=sA(cA,tc,c_)
   if sc is not N_ and sc<d8:d8,A1,ch=sc,cA,tc
  q[0]+=220000
  if A1 is N_:continue
  for i in vr:
   ok,bk,k_=ch[i],ch[i],ar[i][4][ch[i]]
   for k in Z(L_(ar[i][3])):
    if k==ok:continue
    nv=ar[i][4][k];ch[i]=k;sc=sA([A1[l]^k_[l]^nv[l]for l in H],ch,c_);ch[i]=ok
    if sc is not N_ and sc<d8:d8,bk=sc,k
   if bk!=ok:ix(A1,k_);ix(A1,ar[i][4][bk]);ch[i]=bk
  q[0]+=320000;h0=[0]*25
  for i in Z(na):
   y,z,d=ar[i][0],ar[i][1],ar[i][3][ch[i]]
   for x in R5:
    if(d>>x)&1:h0[x+5*y]|=1<<z
  c2,c6,h_=[0]*320,{},F0
  for i in Z(na):
   for b8,ay in ar[i][5][ch[i]]:c6.setdefault(b8,[]).append(ay)
  for b8,e1 in c6.items():
   if L_(e1)<2:continue
   ax,az,sj,mf,nz=b8>>6,b8&63,0,999,0
   for j,ay in J(e1[:5]):
    do=r5(A1,ay,az);a=P.b[0][do]if do else 1;nf=((P.e[do][ax]&((a|(a>>32)|(a>>64)|(a>>96))&Q3))if do else 1).bit_count()
    if nf==0:nz+=1
    if nf<mf:mf,sj=nf,j
   if nz>=2:h_=T_;break
   for j,ay in J(e1[:5]):
    if j!=sj:c2[(ay<<6)+az]|=1<<ax
  if h_:continue
  V=[1]*320;s1(A1,c_,V);s6=28 if e_<16 else(38 if e_<32 else 48)
  for r in Z(320):
   if P.i[r]and(j5()&127)<s6:V[r]=0
  if ov(2200000):break
  sr=ssol(A1,C1,d3,V,c2)
  if sr is N_:continue
  Bv,Dv,lv,d7,bt,a7,i2,S,ws,i9=sr
  for wr in Z(6):
   if f1 is not N_ or ov(3600000):break
   DM=[S_(1<<z for z in Z(56 if ln==16 else 64)if lv(Bv[ln//5][(2*(ln%5)+3*(ln//5))%5][(z+Rh[ln])&63])^lv(Dv[ln%5][z]))for ln in Z(17)]+[0]*8;d2,er=exv(DM,A1,h0,C1,d3,c2)
   if d2>=68:
    if ov(350000):break
    i_=[0,0];kp=pc_(P.z,er[3],d2,i_);q[0]+=35000+352*L_(P.z)+36*i_[0]+28*i_[1];K=d2-L_(kp)
    if(33 if e_<12 else(29 if e_<24 else 25))<=K<=62:f1=(er,kp,K);j3=mi;break
    break
   if d2!=-1 or not er or wr==5:break
   a5,sn=[],set()
   for g7 in er:
    for x in R5:
     L=Bv[x][g7>>6][g7&63]
     if L<Ln and d7[L>>1]>0 and(L>>1)not in sn:sn.add(L>>1);a5.append(L^lv(L))
   if not a5 or ov(1000000):break
   if L_(a5)==1:
    bt(0)
    if not a7(a5[0],0,0):break
   else:
    a5.sort(key=lambda l:-d7[l>>1]);l0,l1=d7[a5[0]>>1],d7[a5[1]>>1];a9=L_(S);S.append(a5);ws[a5[0]].append(a9);ws[a5[1]].append(a9)
    for l in a5:i2(l>>1)
    if l0>l1:bt(l1);a7(a5[0],4,a9)
    else:bt(l0-1 if l0>0 else 0)
   if i9(10)!=1:break
 if f1 is N_ or ov(7100000):return N_,q[0]//C5,0,0
 (V0,g6,Vb,Vd),kp,K=f1;M1,f5=c4[j3][1],c4[j3][2];N=L_(Vb);l0=next((l for l in Z(17)if g6[l]),-1)
 if l0>=0:
  z0=cz(g6[l0]);bp,j2={},{}
  for k in Z(N):
   r,cc=p64(Vb[k]),1<<k
   while r:
    p=cz(r)
    if p in bp:r^=bp[p];cc^=j2[p]
    else:bp[p]=r;j2[p]=cc;break
  dv,dc,iv=p64(g6[:17]),0,T_
  while dv:
   p=cz(dv)
   if p in bp:dv^=bp[p];dc^=j2[p]
   else:iv=F0;break
  if iv and all(not pa(pv,dc)for pv in kp.values()):
   if(V0[l0]>>z0)&1:ix(V0,g6)
   fl=S_(1<<k for k in Z(N)if(Vb[k][l0]>>z0)&1);g1(kp,fl)
 q[0]+=220000;K=N-L_(kp)
 if not 11<K<=62:q[0]+=120000;return N_,q[0]//C5,0,0
 K0=g5(kp,N);yo=o_(kp)[:8];m9=[p64(v)for v in Vb];m_=[p64(v)for v in Vd];dM=[xs(m9,kv)for kv in K0];i5=[xs(m_,kv)for kv in K0];c7=[u25(v)for v in i5];h9=aL(kcp(V0,1))
 def j_(B1):k7[0]+=2200;B2=aL(cI(B1,1));return S_(1<<e for e,(y,z,m5,b6)in J(P.x)if(b6^(r5(B2,y,z)&m5).bit_count())&1)
 k7=[1000000]
 P.T=[[((5*y+(x+1)%5)<<6|z,(5*y+(x+2)%5)<<6|z)for y in R5 for x in R5 for z in U if(P.v[e][5*y+x]>>z)&1]for e in Z(24)];P.CO=o_({x for t in P.T for c1,c2 in t for x in(c1,c2)})
 u0={};u1={}
 for c in P.CO:
  l,z=c>>6,c&63;u0[c]=S_(1<<i for i in Z(K)if(c7[i][l]>>z)&1);u1[c]=S_(1<<i for i in Z(8)if(Vd[yo[i]][l]>>z)&1)
 k7[0]+=2*(K+8)*L_(u0)
 qk=[[0]*K for _ in Z(15)]
 for ri,e in J(P.y):
  for c1,c2 in P.T[e]:
   for ma,b in((u0[c1],u0[c2]),(u0[c2],u0[c1])):
    while ma:i=cz(ma);ma&=ma-1;qk[ri][i]^=b;k7[0]+=18
 f_=j_(h9);e6=L_(yo);lK=[j_([h9[l]^c7[i][l]for l in H])^f_ for i in Z(K)];lO=[j_([h9[l]^Vd[vk][l]for l in H])^f_ for vk in yo]
 q9=[[0]*K for _ in Z(8)];qo=[[0]*8 for _ in Z(8)]
 for e in Z(24):
  ck=[0]*8;qq=[0]*8;eb=1<<e
  for c1,c2 in P.T[e]:
   for o1,b,o2 in((u1[c1],u0[c2],u1[c2]),(u1[c2],u0[c1],u1[c1])):
    while o1:i=cz(o1);o1&=o1-1;ck[i]^=b;qq[i]^=o2;k7[0]+=20
  for i in Z(8):
   m=ck[i]
   while m:j=cz(m);m&=m-1;q9[i][j]|=eb;k7[0]+=12
   m=qq[i]
   while m:j=cz(m);m&=m-1;qo[i][j]|=eb;k7[0]+=8
 n7=[]
 for ci,ec in J(P.j):
  um=g5(pc_(P.L[ci],c7,K),K);up,ep={},{}
  def p0(v):
   g1(up,v)
   for e in ec:g1(ep,xs(qk[P.a[e]],v))
  for v in um:p0(v)
  while T_:
   bv,ba=0,999
   for cv in g5(dict(ep),K):
    if not g0(up,cv):continue
    ad=g3(ep,[xs(qk[P.a[e]],cv)for e in ec],ba)
    if ad<ba:
     ba,bv=ad,cv
     if ba==0:break
   if not bv:break
   um.append(bv);p0(bv)
  n7.append(um)
 q[0]+=k7[0]
 def n5(ef,D=5):return(55 if ef<=11 else(61 if ef==12 else(65 if ef==13 else 70)))if D>=7 else((57 if ef<=11 else(63 if ef==12 else(68 if ef==13 else 73)))if D==6 else(65 if ef<=11 else(70 if ef==12 else(76 if ef==13 else 82))))
 def yw_(np,C,E,ef,D):return 3200+YQ[min(E,23)]+C*(192 if np<=1 else(288 if np==2 else(448 if np==3 else 640)))+36*ef*(D+1)+5*ef*D*(D-1)+80*ef+400+36*(1<<np)+48*E+(800 if D>=9 else 0)
 def m4(m,k,dw,p6):er=24-m;E=min(dw,22);D=E-8;cs=3200+480*k+16*E*E+36*er*(D+1)+5*er*D*(D-1)+80*er+400+36*(1<<k)+48*E+(800 if D>=9 else 0)+(n5(er,D)<<max(5,D));return(cs<<(er-E)if E<er else cs>>(E-er))+(10000000 if p6<4 else 0)
 def o7(Q,Up):return[S_(1<<b for b in Z(L_(Up))if pa(xs(Q,Up[a]),Up[b]))for a in Z(L_(Up))]
 def o6(rs,g8):
  pv,rk={},0
  for r in rs:
   rk+=g1(pv,r)
   if rk>=g8:return g8
  return rk
 def u2(d,A):
  bs,b2=[1<<i for i in Z(d)],[]
  while bs:
   pi=pj=-1
   for i in Z(L_(bs)):
    ri=xs(A,bs[i])
    for j in Z(i+1,L_(bs)):
     if pa(ri,bs[j]):pi,pj=i,j;break
    if pi>=0:break
   if pi<0:b2.extend(bs);break
   u,v=bs[pi],bs[pj];b2.append(u);ru,rv=xs(A,u),xs(A,v);bs=[w^(v if pa(ru,w)else 0)^(u if pa(rv,w)else 0)for i,w in J(bs)if i not in(pi,pj)]
  return b2
 d4=P.q;h3=[S_(d4[l]<<(64*k)for k in U)for l in H];p3,r3,r_,_=P.D
 def s_(hb,Mo,s9,YK,UK):
  n=L_(hb)
  if not n:return N_
  q[0]+=((n+3)//4)*1650
  def p_(k9,ym,u0,wb,Wv):
   q[0]+=1800
   if cI(aL(cI(k9,3)),4)[:4]!=cI(aL(cI([k9[l]^d4[l]for l in H],3)),4)[:4]:return N_
   q[0]+=9500;Mw=Mo^xs(dM,s9^xs(YK,ym)^xs(UK,u0^xs(Wv,wb)));b1=b17(M1[:17]);k5=b17([((Mw>>(64*l))&Q6)^f5[l]for l in Z(17)]);l5=b17([((Mw>>(64*l))&Q6)^g6[l]^f5[l]for l in Z(17)])
   if k5[135]==0x86 and l5[135]==0x86:
    ma,mb=b1+k5[:135],b1+l5[:135]
    if ma!=mb and s3r(ma)==s3r(mb):return(ma,mb)
  if rf is not N_ and n>=4:
   j1=F0
   for b0 in Z(0,n,4):
    a6=hb[b0:b0+4];j4=rf([u25(h[0])for h in a6],d4)if L_(a6)==4 else N_
    if j4 is N_:
     if not j1:break
     j4=[r4(u25(h[0]),d4)for h in a6]
    else:j1=T_
    for j,(bi,ym,u0,wb,Wv)in J(a6):
     if not j4[j]:
      a8=p_(aL(cI(aL(cI(u25(bi),1)),2)),ym,u0,wb,Wv)
      if a8 is not N_:return a8
   if j1:return N_
  for b0 in Z(0,n,64):
   a6=hb[b0:b0+64];m=L_(a6);st=[S_(((a6[j][0]>>(64*l))&Q6)<<(64*j)for j in Z(m))for l in H];st=e9(b3(st,1));st=e9(b3(st,2));A4=[0]*25
   for y in R5:
    b=5*y;a=st[b:b+5];c=[a[x]^h3[b+x]for x in R5]
    for x in R5:x1,x2=(x+1)%5,(x+2)%5;A4[b+x]=(a[x]^((c3^a[x1])&a[x2]))^(c[x]^((c3^c[x1])&c[x2]))
   C4=cpr_(A4);D4=[C4[(x+4)%5]^e4(C4[(x+1)%5],1)for x in R5];By=[e4(A4[6*x]^D4[x],Rh[6*x])for x in R5];u5=(((c3^By[4])&(By[0]|By[1]|By[2]|By[3]))|(By[0]&(c3^By[2]))|(By[1]&(c3^By[3])))
   for j in Z(m):
    if not u5>>64*j&Q6:
     _,ym,u0,wb,Wv=a6[j];a8=p_([(st[l]>>(64*j))&Q6 for l in H],ym,u0,wb,Wv)
     if a8 is not N_:return a8
 b5,f9,h1,m6=-1,0,0,F0;Fm,qp,k2=[],N_,N_;Mo,Bo,j6,h5,mc,k4=p64(V0[:17]),p64(h9),0,0,0,(1<<K)-1
 for i1 in Z(1<<e6):
  if ov(2500000 if b5<0 else 800000):break
  if i1:og=i1^(i1>>1);ob=cz(og^j6);f_^=lO[ob]^xs(qo[ob],j6);j6=og;ix(lK,q9[ob]);vk=yo[ob];Mo^=m9[vk];Bo^=m_[vk]
  lp,j9={},T_
  for e in P.w:
   if not g2(lp,S_(1<<i for i in Z(K)if(lK[i]>>e)&1)|(((f_>>e)&1)<<K),k4)[0]:j9=F0;break
  if not j9:q[0]+=12000;continue
  g4(lp);s9=S_(1<<p for p,pv in lp.items()if pv>>K);S9=g5({p:pv&k4 for p,pv in lp.items()},K);d9=L_(S9)
  if d9<12:q[0]+=45000;continue
  p2=[S_(1<<i for i in Z(K)if(lK[i]>>e)&1)for e in P.w];F=N_
  for ci in([b5]if b5>=0 else Z(L_(P.j))):
   ec,um=P.j[ci],n7[ci];k,i7=L_(ec),L_(um)
   if i7<=9:continue
   fp={}
   for fr in p2:g1(fp,S_(1<<i for i in Z(i7)if pa(um[i],fr)))
   UK=[xs(um,cv)for cv in g5(fp,i7,32)];C=L_(UK);dw=C-k
   if dw>=13 and(b5<0 or not f9):
    cc=m4(9+k,k,dw,d9-C)
    if F is N_ or cc<F[0]:F=(cc,k,UK,ci,0,0,[1<<P.a[e]for e in ec])
   if C>=14 and(b5<0 or f9):
    if b5>=0 and f9:
     b2=u2(C,o7(k2,UK))
     if L_(b2)-(k+1)>=13:F=(0,k+1,[xs(UK,mv)for mv in b2],ci,1,h1,[1<<P.a[e]for e in ec]+[h1])
    else:
     if F is not N_ and m4(10+k,k+1,C-(k+1),d9-C)>=F[0]:continue
     f2=[ri for ri in Z(15)if ri not in{P.a[e]for e in ec}];Rm=[o7(qk[ri],UK)for ri in f2];d5,e2,d_=99,-1,-1
     for a in Z(L_(f2)):
      rk=o6(Rm[a],d5-1)
      if rk<d5-1:d5,e2,d_=rk,a,-1
      for b in Z(a+1,L_(f2)):
       rk=o6([Rm[a][i]^Rm[b][i]for i in Z(C)],d5-1)
       if rk<d5-1:d5,e2,d_=rk,a,b
     f6=C-(d5>>1);n3=f6-(k+1)
     if n3>=13 and e2>=0:
      cc=m4(10+k,k+1,n3,d9-f6)
      if F is N_ or cc<F[0]:
       b2=u2(C,Rm[e2]if d_<0 else[Rm[e2][i]^Rm[d_][i]for i in Z(C)])
       if L_(b2)==f6:k1=(1<<f2[e2])|((1<<f2[d_])if d_>=0 else 0);F=(cc,k+1,[xs(UK,mv)for mv in b2],ci,1,k1,[1<<P.a[e]for e in ec]+[k1])
  if F is N_:q[0]+=2300000 if b5<0 else 720000;continue
  _,k,UK,q6,u1,s0,l2=F
  if b5<0:b5,f9,h1=q6,u1,s0;q[0]+=2300000
  else:q[0]+=720000
  if not mc:mc=9+k
  C,c5=L_(UK),15-k
  if not m6:
   m6=T_;bp,Fm={},l_(l2)
   for fm in l2:g1(bp,fm)
   for ri in Z(15):
    if g1(bp,1<<ri):Fm.append(1<<ri)
   qp=[[0]*K for _ in Z(K)]
   for fi,fm in J(Fm):
    qr=[xs([qk[ri][b]for ri in Z(15)],fm)for b in Z(K)];b6=1<<fi
    for a in Z(K):
     m=qr[a]
     while m:c=cz(m);m&=m-1;qp[a][c]|=b6
   if f9:k2=[xs([qk[ri][i]for ri in Z(15)],h1)for i in Z(K)]
  up={}
  for v in UK:g1(up,v)
  YK=[s for s in S9 if g1(up,s)][:20];dy=L_(YK)
  def o9(t8):return S_(1<<fi for fi,fm in J(Fm)if S_((t8>>P.y[ri])&1 for ri in Z(15)if(fm>>ri)&1)&1)
  lF=[o9(lk)for lk in lK];l6=o9(f_);sm=s9
  while sm:a=cz(sm);sm&=sm-1;l6^=lF[a]^xs(qp[a],sm)
  for i in Z(K):lF[i]^=xs(qp[i],s9)
  o5=Bo^xs(i5,s9)
  def t9(vs):
   G,bs,rs=[],[],[]
   for v in vs:
    o1,t,r=0,v,[0]*K
    while t:b=cz(t);t&=t-1;o1^=lF[b]^xs(qp[b],t);ix(r,qp[b])
    G.append(o1);bs.append(xs(i5,v));rs.append(r)
   return G,bs,rs
  lu,dU,rU=t9(UK);ly,dY,rY=t9(YK);g_=[[xs(rU[a],UK[b])>>k if a!=b else 0 for b in Z(C)]for a in Z(C)];n4=[[xs(rU[a],YK[j])for a in Z(C)]for j in Z(dy)];q_=[[S_(1<<a for a in Z(C)if(n4[j][a]>>t)&1)for t in Z(k)]for j in Z(dy)];p9=[[xs(rY[a],YK[b])if a!=b else 0 for b in Z(dy)]for a in Z(dy)];Lk=[S_(1<<a for a in Z(C)if(lu[a]>>t)&1)for t in Z(k)];f3,cu,n6,ym,hb,a_=l6,l_(lu),o5,0,[],F0
  for ys in Z(1<<dy):
   if ov(4000):a_=T_;break
   if ys:yg=ys^(ys>>1);jb=cz(yg^ym);f3^=ly[jb]^xs(p9[jb],ym);ym=yg;n6^=dY[jb];ix(Lk,q_[jb]);ix(cu,n4[jb])
   b4,e8,b_,f7=[],[],[],T_
   for t in Z(k):
    v,rh=Lk[t],(f3>>t)&1
    for p in Z(L_(b4)):
     if(v>>b_[p])&1:v^=b4[p];rh^=e8[p]
    if not v:
     if rh:f7=F0;break
     continue
    pc=cz(v)
    for p in Z(L_(b4)):
     if(b4[p]>>pc)&1:b4[p]^=v;e8[p]^=rh
    b4.append(v);e8.append(rh);b_.append(pc)
   if not f7:q[0]+=1800;continue
   b9=L_(b4);r9=S_(1<<pc for pc in b_);u0=S_(1<<b_[p]for p in Z(b9)if e8[p]);fc=[c for c in Z(C)if not((r9>>c)&1)];dw=L_(fc)
   if dw<13:q[0]+=2600;continue
   Wv=[(1<<c)|S_(1<<b_[p]for p in Z(b9)if(b4[p]>>c)&1)for c in fc];pm=[S_(1<<p for p in Z(b9)if(b4[p]>>c)&1)for c in fc];D=min(14,dw-8);E=8+D;yc=yw_(b9,C,E,c5,D)
   if ov(yc+4000):q[0]+=2800;a_=T_;break
   q[0]+=yc;cw,t=f3>>k,u0
   while t:a=cz(t);t&=t-1;cw^=(cu[a]>>k)^xs(g_[a],t)
   PS,i8=[[0]*C for _ in Z(1<<b9)],[0]*(1<<b9)
   for p in Z(b9):
    b6,rp=1<<p,b_[p]
    for mk in Z(b6):PS[mk|b6]=[PS[mk][c]^g_[rp][c]for c in Z(C)];i8[mk|b6]=i8[mk]^PS[mk][rp]
   n_=sx([dU[rp]for rp in b_]);q5=[sx([PS[m1][rp]for rp in b_])for m1 in Z(1<<b9)];le=[(cu[c]>>k)^xs(g_[c],u0)for c in Z(C)];LS=sx([le[rp]for rp in b_]);lw=[le[fc[a]]^LS[pm[a]]^PS[pm[a]][fc[a]]^i8[pm[a]]for a in Z(E)];qw=[[g_[fc[a]][fc[b]]^PS[pm[a]][fc[b]]^PS[pm[b]][fc[a]]^q5[pm[a]][pm[b]]if a!=b else 0 for b in Z(E)]for a in Z(E)]
   def s3(vs,e,o4):lm=S_(((vs[a]>>e)&1)<<a for a in R8);return(M2 if o4 else 0)^p3[lm&15]^r3[lm>>4]
   h7=[]
   for e in Z(c5):
    fv=s3(lw,e,(cw>>e)&1);s4=S_((((qw[a][b]>>e)&1)<<i)for i,(a,b)in J((a,b)for a in R8 for b in Z(a+1,8)))
    for g in R7:
     nb=(s4>>(4*g))&15
     if nb:fv^=r_[g][nb]
    h7.append(fv)
   O=[[0]*D for _ in Z(c5)]
   for bi in Z(D):
    wi=8+bi;s5=lw[wi]^(qw[wi][wi-1]if bi>=1 else 0)
    for e in Z(c5):O[e][bi]=s3(qw[wi],e,(s5>>e)&1)
   Bw=n6^n_[S_(1<<p for p in Z(b9)if e8[p])];dW=[dU[fc[a]]^n_[pm[a]]for a in Z(E)];l3,ns=n5(c5,D)<<5,1<<D;Y=[[M2 if(qw[8+a][8+b]>>e)&1 else 0 for e in Z(c5)]for a in Z(D)for b in Z(D)]
   for c9 in Z(0,ns,32):
    if ov(l3+4000):a_=T_;break
    if c9:
     b0=cz(c9);sh=c9&(c9-1);b1=cz(sh)if sh else-1
     for e in Z(c5):
      if b1>=0:O[e][b0]^=Y[b1*D+b0][e]
      h7[e]^=O[e][b0]
      for j in R5:O[e][j]^=Y[j*D+b0][e]
    q[0]+=l3
    for hh in F_:
     ha=N_
     for e in Z(c5):
      f,u,v,w=h7[e],O[e][0],O[e][1],O[e][2]
      if hh&1:
       if hh==3:O[e][3]^=Y[3*D+4][e]
       f^=O[e][3];u^=Y[3*D][e];v^=Y[D+3][e];w^=Y[2*D+3][e]
      elif hh:f^=O[e][4];u^=Y[4*D][e];v^=Y[D+4][e];w^=Y[2*D+4][e]
      q1,q2,q3=Y[1][e],Y[2][e],Y[D+2][e];t0=f;f^=u;t1=f;f^=v;t2=f;u^=q1;f^=u;t3=f;f^=w;t4=f;u^=q2;f^=u;t5=f;v^=q3;f^=v;t6=f;u^=q1;f^=u;t7=f;ts=t0,t1,t2,t3,t4,t5,t6,t7;ha=[x|y for x,y in zip(ha,ts)]if ha else l_(ts);h7[e],O[e][0],O[e][1]=f,u,v
      if hh:O[e][2]=w
     if(ha[0]&ha[1]&ha[2]&ha[3]&ha[4]&ha[5]&ha[6]&ha[7])!=M2:
      q[0]+=(48 if D==5 else 36)+(68 if(D>=7 and(c9&96)==0)else(36 if(D==6 and(c9&32)==0)else 0))
      for bi,ac in J(ha):
       if ac==M2:continue
       l8=c9+(hh<<3)+bi;q4=l8^(l8>>1);sv=M2^ac
       while sv:
        if ov(4000):a_=T_;break
        ln=cz(sv);sv&=sv-1;wb=ln|(q4<<8);q[0]+=(155+28*(S_(1 for ch in R7 if(wb>>(3*ch))&7)+((wb>>21)&1)))if D>=9 else(220+22*bc(wb));hb.append((Bw^xs(dW,wb),ym,u0,wb,Wv[:E]));h5+=1
        if L_(hb)==(4 if rf is not N_ else 64):
         if ov(5000 if rf is not N_ else 28000):a_=T_;break
         a8=s_(hb,Mo,s9,YK,UK);hb.clear()
         if a8 is not N_:return a8,q[0]//C5,h5,mc
       if a_:break
     if a_:break
    if a_:break
   if a_:break
  if hb and not ov(28000):
   a8=s_(hb,Mo,s9,YK,UK);hb.clear()
   if a8 is not N_:return a8,q[0]//C5,h5,mc
  if a_:break
 return N_,q[0]//C5,h5,mc
def lH(sd,P,rf=N_,lim=4):
 comps=r2h=mc=0
 for att in Z(lim):
  sh=sd if att==0 else hl.sha256(bytes.fromhex(sd)+bytes([att])).hexdigest();res,comps,r2h,mc=sE(sh,P,rf)
  if res is not N_:return res[0],res[1],comps,r2h,mc,att+1
 return N_,N_,comps,r2h,mc,lim
class R_:
 def __init__(s,n=9000):s.M,s.r,s.q=[0]*n,[0]*16,0
 def _s(s,d,v):s.q+=1;s.r[d]=v&M2
 def d(s,d,a):s._s(d,s.M[s.r[a]])
 def i(s,d,a):s._s(d,s.M[a])
 def t(s,a,v):s.q+=1;s.M[s.r[a]]=s.r[v]&M2
 def S(s,a,v):s.q+=1;s.M[a]=s.r[v]&M2
 def m(s,d,v):s._s(d,v)
 def p(s,d,a,b):s._s(d,s.r[a]+s.r[b])
 def A(s,d,a,v):s._s(d,s.r[a]+v)
 def u(s,d,a,b):s._s(d,s.r[a]-s.r[b])
 def g(s,d,a):s._s(d,-s.r[a])
 def a(s,d,a,b):s._s(d,s.r[a]&s.r[b])
 def k(s,d,a,v):s._s(d,s.r[a]&v)
 def o(s,d,a,b):s._s(d,s.r[a]|s.r[b])
 def x(s,d,a,b):s._s(d,s.r[a]^s.r[b])
 def N(s,d,a):s._s(d,~s.r[a])
 def l(s,d,a,v):s._s(d,s.r[a]<<v)
 def R(s,d,a,v):s._s(d,s.r[a]>>v)
 def v(s,d,a,b):s._s(d,s.r[a]>>(s.r[b]&255))
 def n(s,d,a,v):s._s(d,1 if s.r[a]!=v else 0)
 def L(s,d,a,b):s._s(d,1 if s.r[a]<s.r[b]else 0)
 def b(s,a):s.q+=1;return bool(s.r[a])
def lcn(v):return(v&Q6)*(1|(1<<64)|(1<<128)|(1<<192))
def p4(a,l):return a[0][l]|(a[1][l]<<64)|(a[2][l]<<128)|(a[3][l]<<192)
def p5(a):return[a[4*g]|a[4*g+1]<<64|a[4*g+2]<<128|a[4*g+3]<<192 for g in Z(6)]+[a[24]]
def iR(R):
 M=R.M
 for r in U:M[50+r],M[114+r]=lcn(((1<<64)-(1<<r))&Q6 if r else Q6),lcn(((1<<r)-1)&Q6)
 for i in Z(24):M[178+i]=lcn(R4[i])
 for k in F_:M[240+k]=Q6<<64*k
 for i,v in J((Q6//3,Q6//5,Q6//17,0x7F,0xFF,0x86)):M[250+i]=lcn(v)
 for i,v in J((Q3,Q6//65537,Q6//257,Q6//17,Q6//5,Q6//3)):M[270+i]=lcn(v)
 d,c,f,e=lt4()
 for m in Z(16):M[300+m],M[316+m]=d[m],c[m]
 for i,v in J([e[a][b]for a in R8 for b in Z(a+1,8)]):M[332+i]=v
 for g in R7:
  for m in Z(16):M[360+16*g+m]=f[g][m]
 for i in Z(1,256):M[500+i]=cz(i)
def rL(R,d,s,r,lr=N_,hr=N_):
 if not r:
  if d!=s:R.A(d,s,0)
  return
 if lr is N_:R.i(13,50+r);lr=13
 if hr is N_:R.i(14,114+r);hr=14
 R.l(15,s,r);R.a(15,15,lr);R.R(d,s,64-r);R.a(d,d,hr);R.o(d,d,15)
def tD(R,sb):
 for x in R5:
  R.i(x,sb+x)
  for y in(5,10,15,20):R.i(10,sb+x+y);R.x(x,x,10)
 for x in R5:rL(R,12,(x+1)%5,1,5,6);R.x(7+x,(x+4)%5,12)
def L16(R,sb,db):
 tD(R,sb)
 for i in H:R.i(12,sb+i);R.x(12,12,7+i%5);rL(R,12,12,Rh[i]);R.S(db+Pd[i],12)
def cL(R,sb,db,rd):
 for y in R5:
  b=5*y
  for x in R5:R.i(x,sb+b+x)
  for x in R5:
   R.N(10,(x+1)%5);R.a(10,10,(x+2)%5);R.x(10,x,10)
   if y==0 and x==0 and rd is not N_:R.i(11,178+rd);R.x(10,10,11)
   R.S(db+b+x,10)
def u4(R,src,tmp,msk,fn):
 for k in F_:
  if k:R.R(tmp,src,64*k);R.a(tmp,tmp,msk)
  else:R.a(tmp,src,msk)
  fn(k)
def p7(R,sbs,db):
 R.m(12,Q6)
 for g in Z(6):
  for k in F_:R.i(k,sbs[k]+g)
  for j in Z(3):
   R.a(4,0,12);R.a(5,1,12);R.l(5,5,64);R.o(4,4,5);R.a(5,2,12);R.l(5,5,128);R.o(4,4,5);R.l(5,3,192);R.o(4,4,5);R.S(db+4*g+j,4)
   for k in F_:R.R(k,k,64)
  R.l(5,1,64);R.o(0,0,5);R.l(5,2,128);R.o(0,0,5);R.l(5,3,192);R.o(0,0,5);R.S(db+4*g+3,0)
 R.i(0,sbs[0]+6)
 for k in(1,2,3):R.i(1,sbs[k]+6);R.l(1,1,64*k);R.o(0,0,1)
 R.S(db+24,0)
def v2(R,b4,cb3):
 for k in F_:
  for g,w in J(p5(b4[k])):R.M[1000+7*k+g]=w
 for l in H:R.M[210+l]=lcn(cb3[l])
 R.q=0;p7(R,(1000,1007,1014,1021),0);R.i(5,51);R.i(6,115);cL(R,0,25,1);L16(R,25,0);cL(R,0,25,2);L16(R,25,0)
 for y in R5:
  b=5*y
  for x in R5:R.i(x,b+x);R.i(12,210+b+x);R.x(7+x,x,12)
  for x in R5:x1,x2=(x+1)%5,(x+2)%5;R.N(12,x1);R.a(12,12,x2);R.x(12,x,12);R.N(13,7+x1);R.a(13,13,7+x2);R.x(13,7+x,13);R.x(12,12,13);R.S(25+b+x,12)
 tD(R,25)
 for x in R5:R.i(12,25+6*x);R.x(12,12,7+x);rL(R,x,12,Rh[6*x])
 R.o(10,0,1);R.o(10,10,2);R.o(10,10,3);R.N(11,4);R.a(10,10,11);R.N(11,2);R.a(11,0,11);R.o(10,10,11);R.N(11,3);R.a(11,1,11);R.o(10,10,11);R.i(12,240);u4(R,10,11,12,lambda k:(R.n(11,11,0),R.S(1030+k,11)));return[R.M[1030+k]for k in F_],R.q
def evp(c,lw,qw,dw,e,go):
 r=M2 if(c>>e)&1 else 0;w=go<<8;m=E_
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
def wA(sd):
 R=R_(9000);iR(R);M=R.M;A,C,E,G,I,K,N,O,P,Q,S,V,W,X,Y,z,sv,ne,lt,x=(getattr(R,k)for k in'i d S t m p A u g a k o x N l R v n L b'.split());h0=l_(UP("<4096Q",S2(bytes.fromhex(sd)+b"\x09").digest(32768)));ri=[0]
 def f():v=h0[ri[0]];ri[0]+=1;return v
 def a_(a,b,fn,t=14):
  while T_:
   lt(t,a,b)
   if not x(t):break
   fn()
 c0=[[f()for _ in Z(17)]+[0]*8 for _ in F_]
 for l in H:M[5100+l]=p4(c0,l)
 M[5140],M[5141],R.q=150,0,0;A(5,51);A(6,115)
 for l in H:A(0,5100+l);E(l,0)
 for rd in R5:L16(R,0,25);cL(R,25,0,rd)
 A(0,17);A(1,22);W(0,0,1);X(0,0);A(1,19);A(2,24);W(1,1,2);X(1,1);rL(R,1,1,14);V(0,0,1);A(1,18);A(2,23);W(1,1,2);X(1,1);A(2,16);z(2,2,56);A(3,254);Q(2,2,3);A(4,255);W(2,2,4);A(4,21);z(4,4,56);Q(4,4,3);W(2,2,4);X(2,2);Q(2,2,3)
 for i in F_:A(7+i,250+i)
 for g in(0,1,2):
  z(11,g,1);Q(11,11,7);O(g,g,11);Q(11,g,8);z(12,g,2);Q(12,12,8);K(g,11,12);z(11,g,4);K(g,g,11);Q(g,g,9)
  if g<2:
   for sh in(8,16,32):z(11,g,sh);K(g,g,11)
  Q(g,g,10)
 K(0,0,1);K(0,0,2);A(11,240);A(12,5140);I(14,200);u4(R,0,13,11,lambda k:(O(13,14,13),E(5150+k,13),lt(15,12,13),x(15)));A(13,5141);N(13,13,1);E(5141,13);I(14,48);lt(15,13,14);x(15);e9=R.q
 for k in F_:co=kcp(c0[k],5);b2,b3,b4=(~(co[17]^co[22]))&Q6,(~(co[18]^co[23]))&Q6,(~(co[19]^co[24]))&Q6;assert M[5150+k]==200-((b2|r6(b4,14)).bit_count()+bc(b3)+((~((0x86^(co[16]>>56))^(co[21]>>56)))&255).bit_count())
 a3=[[f()for _ in H]for _ in F_]
 for l in H:M[l]=p4(a3,l)
 R.q=0;A(5,51);A(6,115)
 for rd in Z(24):L16(R,0,25);cL(R,25,0,rd)
 e7=R.q
 for k in F_:
  h5=kcp(a3[k],24)
  for l in H:assert((M[l]>>(64*k))&Q6)==h5[l]
 b7=[f()for _ in H]
 for k in F_:
  for l in H:M[5200+25*k+l]=a3[k][l]
 for l in H:M[5300+l]=lcn(b7[l])
 R.q=0;A(5,51);A(6,115)
 for l in H:
  A(0,5200+l)
  for k in(1,2,3):A(1,5200+25*k+l);Y(1,1,64*k);V(0,0,1)
  E(l,0)
 L16(R,0,25);cL(R,25,0,0)
 for l in H:A(0,l);A(1,5300+l);W(0,0,1);E(l,0)
 L16(R,0,25);A(10,240)
 for l in H:A(0,25+l);u4(R,0,1,10,lambda k,ll=l:E(5350+25*k+ll,1))
 g9=R.q
 for k in F_:a1=kcp(a3[k],1);assert[M[5350+25*k+l]for l in H]==aL([a1[l]^b7[l]for l in H])
 e1=[f()for _ in H];f6,e6=v2(R,a3,e1)
 for k in F_:assert(f6[k]==0)==(r4(a3[k],e1)==0)
 def g6(d,s):sv(s,s,0);S(s,s,1);P(d,s)
 def l8():S(14,1,15);N(14,14,300);C(15,14);W(8,8,15);z(14,1,4);N(14,14,316);C(15,14);W(8,8,15)
 def f8(d,s):
  S(d,s,255);ne(15,d,0)
  if x(15):N(15,d,500);C(d,15)
  else:z(15,s,8);S(15,15,255);N(15,15,500);C(d,15);N(d,d,8)
 def e8(y,L,ck,ws):
  bl=7 if L>=7 else(6 if L==6 else 5);B,nh,dw,F,D,QP,PT,HA=1<<bl,1<<(bl-3),8+L,5500,5516,6000,7500,8000;cw=(1<<y)-1 if ws else f()&((1<<y)-1);lw=[(1<<y)-1 if ws else f()&((1<<y)-1)for _ in Z(dw)];qw=[[0]*dw for _ in Z(dw)]
  for a in Z(dw):
   for b in Z(a+1,dw):qw[a][b]=qw[b][a]=(1<<y)-1 if ws else f()&((1<<y)-1)
  M[1500]=cw
  for a in Z(dw):
   M[1501+a]=lw[a]
   for b in Z(dw):M[1540+24*a+b]=qw[a][b]
  for e in Z(y):
   M[2120+e]=S_(((lw[a]>>e)&1)<<a for a in R8);M[2136+e]=S_(((qw[a][b]>>e)&1)<<i for i,(a,b)in J((a,b)for a in R8 for b in Z(a+1,8)))
   for bi in Z(L):M[2160+16*bi+e]=S_(((qw[8+bi][a]>>e)&1)<<a for a in R8)
  R.q=0;I(0,0)
  while T_:
   A(14,1500);g6(8,14);N(14,0,2120);C(1,14);l8();N(14,0,2136);C(1,14)
   for g in R7:
    if g:z(14,1,4*g);S(14,14,15)
    else:S(14,1,15)
    N(14,14,360+(g<<4));C(15,14);W(8,8,15)
   N(14,0,F);G(14,8);I(3,0);I(4,1732);N(6,0,2160);I(11,L)
   while T_:
    N(14,3,1509);C(9,14);ne(14,3,0)
    if x(14):N(14,3,7);K(14,4,14);C(15,14);W(9,9,15)
    g6(8,9);C(1,6);l8();Y(14,3,4);K(14,14,0);N(14,14,D);G(14,8);N(6,6,16);N(4,4,24);N(3,3,1);lt(14,3,11)
    if not x(14):break
   N(0,0,1);I(15,y);lt(14,0,15)
   if not x(14):break
  I(12,QP);I(3,0);I(11,L)
  while T_:
   N(4,3,1)
   while T_:
    lt(14,4,11)
    if not x(14):break
    for u,v in((3,4),(4,3)):Y(14,u,4);K(14,14,v);N(14,14,PT);G(14,12)
    N(14,3,8);Y(15,14,4);Y(14,14,3);K(14,14,15);K(14,14,4);N(14,14,1548);C(9,14);I(0,0);I(10,y)
    while T_:
     S(8,9,1);P(8,8);G(12,8);z(9,9,1);N(12,12,1);N(0,0,1);lt(14,0,10)
     if not x(14):break
    N(12,12,16-y);N(4,4,1)
   N(3,3,1);lt(14,3,11)
   if not x(14):break
  f0=[(a,b)for b in Z(1,bl)for a in Z(b)];a6={}
  for d2,(a,b)in J(f0):
   a6[(a,b)]=5700+16*d2;g8=M[PT+(a<<4)+b]
   for e in Z(y):M[5700+16*d2+e]=M[g8+e]
  oi=R.q+3*L_(f0)*y+40
  def g_(b6):
   R.q=0;I(14,b6<<bl);ne(15,14,0)
   if x(15):
    f8(13,14);Y(0,13,4);N(0,0,D)
    for j in Z(bl):N(2+j,13,PT+(j<<4));C(2+j,2+j)
    N(15,14,-1);Q(14,14,15);ne(15,14,0);c3=x(15)
    if c3:f8(14,14);Y(14,14,4);K(14,14,13);N(14,14,PT);C(1,14)
    for e in Z(y):
     C(12,0)
     if c3:C(13,1);W(12,12,13);G(0,12)
     A(14,F+e);W(14,14,12);E(F+e,14)
     for b in Z(bl):A(14,D+b*16+e);C(15,2+b);W(14,14,15);E(D+b*16+e,14)
     if e<y-1:
      for f3 in Z(2,2+bl):N(f3,f3,1)
      N(0,0,1)
      if c3:N(1,1,1)
   c2,b0,d4=[],y,0
   while b0>0:c_=2 if b0==4 else min(3,b0);c2.append([d4+j for j in Z(c_)]);d4+=c_;b0-=c_
   d1=F0
   for gi,es in J(c2):
    a4,c5,f5=L_(es),gi==0,gi==L_(c2)-1;c4=f5 and a4<=2;a5=11 if a4==2 else 7;b5,d9,e3=a6[(0,1)],a6[(0,2)],a6[(1,2)]
    if c4:d1=T_;I(a5,M2)
    for j,e in J(es):b=4*j;A(b,F+e);A(b+1,D+e);A(b+2,D+16+e);A(b+3,D+32+e)
    qr=({0:(4,5,6)}if a4==1 else({0:(14,8,9),1:(15,10,-1 if c4 else 11)}if a4==2 else{0:(14,-1,-1),1:(15,-1,-1),2:(13 if c5 else-1,-1,-1)}))
    for j,e in J(es):
     for k_,q_ in J((b5,d9,e3)):
      if qr[j][k_]>=0:A(qr[j][k_],q_+e)
    def n(a0):
     if a4==3:V(12,0,4);V(12,12,8)
     elif a4==2:V(12,0,4)
     else:N(12,0,0)
     if c5:E(HA+a0,12)
     else:A(13,HA+a0);V(12,12,13);E(HA+a0,12)
     if c4:Q(a5,a5,12)
    def c8(d_,k_,q_):
     for j,e in J(es):
      rg=qr[j][k_]
      if rg<0:A(12,q_+e);rg=12
      W(4*j+d_,4*j+d_,rg);W(4*j,4*j,4*j+d_)
    fx=lambda o:[W(4*j,4*j,4*j+o)for j in Z(a4)]
    for h in Z(nh):
     if h>0:
      b1=cz(h)+3;e4=h&(h-1);c1=(cz(e4)+3)if e4 else-1
      for j,e in J(es):
       b=4*j;A(12,D+16*b1+e)
       if c1>=0:A(13,a6[(b1,c1)]+e);W(12,12,13);E(D+16*b1+e,12)
       W(b,b,12)
       for r_,q_ in((1,0),(2,1),(3,2)):A(12,a6[(q_,b1)]+e);W(b+r_,b+r_,12)
      if c5 and a4==3 and c1>=0:A(13,b5+es[2])
     s0=h<<3;n(s0);fx(1);n(s0+1);fx(2);n(s0+2);c8(1,0,b5);n(s0+3);fx(3);n(s0+4);c8(1,1,d9);n(s0+5);c8(2,2,e3);n(s0+6);c8(1,0,b5);n(s0+7)
    for j,e in J(es):b=4*j;E(F+e,b);E(D+e,b+1);E(D+16+e,b+2);E(D+32+e,b+3)
   if d1:X(a5,a5);ne(1,a5,0);x(1)
   else:
    A(0,HA)
    for s in Z(1,B):A(1,HA+s);Q(0,0,1)
    X(0,0);ne(1,0,0);x(1)
   return R.q,[M[HA+s]for s in Z(B)]
  if ck:
   for b6 in Z(min(3,1<<(L-bl))):
    _,hs=g_(b6)
    for bi in Z(B):
     e0=b6*B+bi;ex=0
     for e in Z(y):ex|=evp(cw,lw,qw,dw,e,e0^(e0>>1))
     assert hs[bi]==ex
   return oi,0
  return oi,max(g_(b)[0]for b in(0,min(1,(1<<(L-bl))-1),min(3,(1<<(L-bl))-1)))/B
 ir=[]
 for y,L,ck in((11,5,T_),(14,5,T_),(11,6,T_),(14,6,T_),(11,10,T_),(12,10,F0),(13,10,F0),(14,10,T_),(11,14,F0),(14,14,F0)):
  if ck:e8(y,L,T_,F0)
  ir.append((y,L,*e8(y,L,F0,T_)))
 for y,L,oi,_ in ir:assert oi<=36*y*(L+1)+5*y*L*(L-1)+80*y
 f_=max(oi/(36*y*(L+1)+5*y*L*(L-1)+80*y)for y,L,oi,_ in ir);a2={y:Q_(bg,3)for y,L,_,bg in ir if L==10};assert a2[11]<=55 and a2[12]<=61 and a2[13]<=65 and a2[14]<=70 and ir[0][3]<=65 and ir[1][3]<=82 and ir[2][3]<=57 and ir[3][3]<=73 and ir[8][3]<=55 and ir[9][3]<=70;R.q=0
 for bi in R8:E(5000+bi,bi)
 for bi in R8:A(14,5000+bi);X(14,14);ne(15,14,0);x(15)
 g7=R.q;assert g7<=48
 def a9():
  I(13,0);I(12,Q6)
  for w in F_:
   if w==0:Q(11,14,12)
   elif w<3:z(11,14,64*w);Q(11,11,12)
   else:z(11,14,192)
   ne(10,11,0)
   if x(10):
    for sh,mk in((32,Q3),(16,0xFFFF),(8,0xFF)):
     S(10,11,mk);ne(10,10,0)
     if not x(10):z(11,11,sh);N(13,13,sh)
    S(10,11,255);N(10,10,500);C(10,10);K(13,13,10);N(13,13,64*w);break
 c6=0
 for ln in(0,63,64,127,128,191,192,255):R.q=0;R.r[14]=(1<<ln)|((1<<255)if ln<255 else 0);a9();assert R.r[13]==ln;c6=max(c6,R.q)
 assert c6<=45;dU=[[f()for _ in H]for _ in Z(26)];By=[f()for _ in H]
 for i in Z(26):
  for g,w in J(p5(dU[i])):M[4200+7*i+g]=w
 for g,w in J(p5(By)):M[4800+g]=w
 d3,b8=[i&15 for i in Z(22)],11
 for p in F_:M[4830+p]=4200+7*p
 for a in Z(22):M[4840+a]=4200+7*(4+a);M[4870+a]=7*d3[a]
 M[4900],M[4901],M[4902]=7*b8,4,22;f7=l_(M[4830:4903]);R.q=0;I(0,0);I(1,4450);I(2,4457);a_(1,2,lambda:(G(1,0),N(1,1,1)));I(0,0);A(1,4901);I(2,7)
 def b1p():
  N(4,0,4830);C(4,4)
  for g in R7:
   C(8+g,4)
   if g<6:N(4,4,1)
  I(4,4450);K(5,4,2);N(6,5,0);a_(4,6,lambda:[((C(7,4),W(7,7,8+g),G(5,7),N(4,4,1),N(5,5,1)))for g in R7],15);K(2,2,2);N(0,0,1)
 a_(0,1,b1p);I(0,4800);A(1,4900);N(1,1,4450);I(2,4807);I(4,4814);a_(2,4,lambda:(C(5,0),C(6,1),W(5,5,6),G(2,5),N(0,0,1),N(1,1,1),N(2,2,1)));I(0,0);A(1,4902);I(2,4570)
 def b1w():
  N(4,0,4840);C(4,4);N(5,0,4870);C(5,5);N(5,5,4450)
  for g in R7:
   C(6,4);C(7,5);W(6,6,7);G(2,6);N(2,2,1)
   if g<6:N(4,4,1);N(5,5,1)
  N(0,0,1)
 a_(0,1,b1w);h3=R.q;assert h3<=400+36*16+48*22;rP=[[0]*25 for _ in Z(16)]
 for mk in Z(16):
  for p in F_:
   if(mk>>p)&1:ix(rP[mk],dU[p])
 f4=[By[l]^rP[b8][l]for l in H];assert[M[4807+g]for g in R7]==p5(f4);mb=[f()&Q6,f(),f(),f()]
 for i in F_:M[4910+i]=mb[i]
 def ginv(g):
  s,m=g,g>>1
  while m:s^=m;m>>=1
  return s
 def a7(wv,m3=0):
  M[5013],M[5014],R.q=1<<(wv&255),ginv(wv>>8),0;A(9,5014);z(10,9,1);W(9,9,10);Y(9,9,8);A(14,5013);a9();V(0,13,9);N(3,0,0);N(10,14,-1);Q(14,14,10);E(5013,14);ne(15,14,0);x(15)
  for g in R7:A(8+g,4807+g)
  if m3:
   for ch in R7:
    if ch:z(1,0,3*ch);S(1,1,7)
    else:S(1,0,7)
    ne(2,1,0)
    if x(2):
     Y(2,1,3);O(1,2,1);N(1,1,8200+56*ch)
     for g in R7:
      C(4,1);W(8+g,8+g,4)
      if g<6:N(1,1,1)
   z(1,0,21);S(1,1,1);ne(2,1,0)
   if x(2):
    for g in R7:A(4,4717+g);W(8+g,8+g,4)
  else:
   I(4,4570)
   if x(0):
    while T_:
     S(6,0,1)
     if x(6):
      for g in R7:C(7,4);W(8+g,8+g,7);N(4,4,1)
     else:N(4,4,7)
     z(0,0,1)
     if not x(0):break
  A(1,5010)
  for g in R7:G(1,8+g);N(1,1,1)
  E(5010,1);A(7,4910);Y(6,3,64);V(7,7,6);A(1,5011);G(1,7);N(1,1,1)
  for i in(1,2,3):A(7,4910+i);G(1,7);N(1,1,1)
  E(5011,1);A(1,5012);N(1,1,1);E(5012,1);ne(2,1,4);x(2);return R.q
 M[5010],M[5011],M[5012]=4950,4980,0;o9,h1=a7((1<<21)|255),a7((1<<21)|(1<<8)|255);d5=h1-o9;h2=o9-9*d5;assert h2<=220 and d5<=22;M[5010],M[5011],M[5012]=4950,4980,0;c9=[]
 for a0,wt in J((0x2AA555,0x155AA0,(1<<21)|255,0x003C07)):
  assert a7(wt)<=220+22*bc(wt);eb=l_(f4)
  for a in Z(22):
   if(wt>>a)&1:ix(eb,dU[4+a]);ix(eb,rP[d3[a]])
  c9.append(eb);assert[M[4950+7*a0+g]for g in R7]==p5(eb)and M[4980+4*a0]==(mb[0]|(wt<<64))
 assert M[5010]==4978 and M[5011]==4996 and M[5012]==4 and l_(M[4830:4903])==f7;p7(R,(4950,4957,4964,4971),0)
 for l in H:assert M[l]==p4(c9,l)
 d0=[[f()for _ in H]for _ in F_]
 for l in H:M[1100+l],M[1125+l]=p4(a3,l),lcn(b7[l])
 for ci in F_:
  for l in H:M[1200+25*ci+l]=lcn(d0[ci][l])
 R.q=0
 for l in H:A(0,1100+l);A(1,1125+l);W(0,0,1);E(1150+l,0)
 for ci in F_:
  I(0,0)
  for l in H:A(1,1150+l);A(2,1200+25*ci+l);Q(1,1,2);W(0,0,1)
  for a0,sh in J((32,16,8,4,2,1)):z(1,0,sh);W(0,0,1);A(2,270+a0);Q(0,0,2)
  for k in F_:
   if k:z(1,0,64*k);S(1,1,1)
   else:S(1,0,1)
   E(1300+4*ci+k,1)
 h4=R.q
 for ci in F_:
  for k in F_:assert M[1300+4*ci+k]==(S_(((a3[k][l]^b7[l])&d0[ci][l]).bit_count()for l in H)&1)
 R.q=0
 for ch in R7:
  w0,n=4570+21*ch,8200+56*ch
  for g in R7:I(0,0);E(n+g,0);A(1,w0+g);E(n+7+g,1);A(2,w0+7+g);E(n+14+g,2);W(3,1,2);E(n+21+g,3);A(4,w0+14+g);E(n+28+g,4);W(5,1,4);E(n+35+g,5);W(6,2,4);E(n+42+g,6);W(7,3,4);E(n+49+g,7)
 e5=R.q;assert e5<=800;M[5010],M[5011],M[5012],c7=4950,4980,0,0
 for a0,wt in J((0x2AA555,0x155AA0,(1<<21)|255,0x003C07)):d8=a7(wt,1);assert d8<=155+28*(S_(1 for ch in R7 if(wt>>(3*ch))&7)+((wt>>21)&1))and[R.r[8+g]for g in R7]==p5(c9[a0]);c7=max(c7,d8)
 for i,mk in J((Q6//3,Q6//5,Q6//17,Q6//257,Q6//65537,Q3)):M[3500+i]=lcn(mk)
 for p in Z(256):M[3520+p]=1<<p
 o4=[[f()for _ in U]for _ in F_]
 for rw in U:M[3800+rw]=o4[0][rw]|(o4[1][rw]<<64)|(o4[2][rw]<<128)|(o4[3][rw]<<192)
 R.q=0
 for s in Z(6):
  a8=1<<s;A(10,3500+s)
  for bk in Z(0,64,2*a8):
   for of in Z(a8):ia,ib=3800+bk+of,3800+bk+of+a8;A(0,ia);A(1,ib);z(2,0,a8);W(2,2,1);Q(2,2,10);W(1,1,2);Y(3,2,a8);W(0,0,3);E(ia,0);E(ib,1)
 d6=R.q;assert d6<=1930
 for k in F_:
  for r in U:assert((M[3800+r]>>(64*k))&Q6)==S_((((o4[k][c]>>r)&1)<<c)for c in U)
 f1,e2=(1<<210)-1,[((f()|(f()<<64)|(f()<<128)|(f()<<192))&((1<<211)-1))for _ in Z(24)]
 for i,v in J(e2):M[3900+i]=v
 e_,f9={},{}
 for i,v in J(e2):g2(e_,v,f1,1<<i,f9)
 R.q,b_=0,0;I(0,0);I(1,f1);I(2,Q6);I(5,0);I(6,24);I(9,1)
 while T_:
  lt(15,5,6)
  if not x(15):break
  N(14,5,3900);C(3,14);N(4,9,0)
  while T_:
   Q(7,3,0);ne(15,7,0)
   if not x(15):break
   N(14,7,0);a9();N(14,13,3950);C(10,14);W(3,3,10);N(14,13,4210);C(10,14);W(4,4,10);b_+=1
  Q(7,3,1);ne(15,7,0)
  if x(15):N(14,7,0);a9();N(14,13,3950);G(14,3);N(14,13,4210);G(14,4);N(14,13,3520);C(10,14);V(0,0,10)
  Y(9,9,1);N(5,5,1)
 d7=R.q;assert R.r[0].bit_count()==L_(e_)and d7<=80*24+48*b_;R.q=0;I(7,1<<99);N(14,7,0);Q(15,14,2);ne(15,15,0)
 if x(15):I(13,0);N(12,14,0)
 else:I(13,64);z(12,14,64)
 P(15,12);Q(15,12,15);O(15,15,1);Q(15,15,2);z(14,15,32);ne(14,14,0)
 if x(14):N(13,13,32);z(15,15,32)
 z(14,15,16);ne(14,14,0)
 if x(14):N(13,13,16);z(15,15,16)
 z(14,15,8);ne(14,14,0)
 if x(14):N(13,13,8);z(15,15,8)
 N(14,15,500);C(14,14);K(13,13,14);b9=R.q;assert R.r[13]==99 and b9<=26;R.q=0;N(14,13,3950);C(10,14);W(3,3,10);N(14,13,4210);C(10,14);W(4,4,10);f2=R.q;assert f2<=50;assert e9<=3200>=0 and e7<=12600 and g9<=1500 and e6<=1650 and h4<=1024;return R,{"ops_m1_4w":e9,"ops_shake24_4w":e7,"ops_r2_4w":e6,"init_max_ratio":Q_(f_,4),"b128_e11":a2[11],"b128_e12":a2[12],"b128_e13":a2[13],"b128_e14":a2[14],"b64_e14":Q_(ir[3][3],3),"b3_setup":e5,"b3_hit_max":c7,"t4x64_ops":d6,"r1g_ops":d7,"ctz128":b9,"kb10_2w":f2}
def cC(k,n,a):
 j=math.lgamma(n+1);h=[j-math.lgamma(i+1)-math.lgamma(n-i+1)for i in Z(n+1)]
 def g(p,d,e):
  if p<=0:return 1.0 if d==0 else 0.0
  if p>=1:return 1.0 if e==n else 0.0
  l,o=math.log(p),math.log(1-p);return S_(math.exp(h[i]+i*l+(n-i)*o)for i in Z(d,e+1))
 def q(f):
  b,c=0.0,1.0
  for _ in Z(60):
   m=0.5*(b+c)
   if f(m):b=m
   else:c=m
  return b,c
 return q(lambda m:g(m,k,n)<a/2)[0],q(lambda m:g(m,0,k)>a/2)[1]
def lM():
 c=[]
 for m in T:
  s=any(((C_[v]^C_[v^m])&15)==0 for v in T);r,o,p,q,x=[(m>>i)&1 for i in R5];assert((((1-x)&(r|o|p|q))|(r&(1-p))|(o&(1-q)))==0)==s
  if s:c.append(m);assert VL[m]==(L_({C_[v]^C_[v^m]for v in T})-1).bit_length()
  else:assert VL[m]==-1
 assert c==[0,16,20,21,24,26,28,29,30,31]
 for y,t,w in K10:
  for z in R8:h=[b for b in T if(pa(b,y)|(pa(b,t)<<1)|(pa(b,w)<<2))==z];assert L_(h)==4 and(C_[h[0]]^C_[h[1]]^C_[h[2]]^C_[h[3]])==0
 f=0
 for d in Z(1,32):
  if L_({C_[v]^C_[v^d]for v in T})!=4:continue
  f+=1;K=[u for u in T if cbz(d,u)];assert L_(K)==8 and any(S_(1 for u in K if not pa(u,m))==4 and all(cbz(a,b)for a in K if not pa(a,m)for b in K if not pa(b,m))for m in Z(1,32))
 j,k=cC(2151,4800,0.01);n,l=cC(2151,4800,0.05);g,u_u=cC(1085,2400,0.01);e,u_s=cC(1066,2400,0.01);assert j>0.42 and g>0.42 and e>0.41 and math.log2(46300)<15.49873;return{"can_collide_valid_cnt":L_(c),"kb10_verified":L_(K10),"w2_inputs_verified":f,"cp99_4800_lb":Q_(j,6),"cp99_4800_ub":Q_(k,6),"cp95_4800_lb":Q_(n,6),"cp95_4800_ub":Q_(l,6),"cp99_u2400_lb":Q_(g,6),"cp99_s2400_lb":Q_(e,6),"claimed_time_log2":15.49873}
def main():
 m=json.loads(sys.stdin.read());d,c=m["experiment_id"],m["trials"];P=sP();k=[]
 def l(E):
  for h in c:g,i,b=E(h["seed"])if not h["trial"]else(N_,N_,N_);k.append({"trial":h["trial"],"message_a_hex":g.hex()if g else N_,"message_b_hex":i.hex()if i else N_,**({"observations":b}if b else{})})
 def re(sd):
  f,a,e,A=sE(sd,P);return f[0]if f else N_,f[1]if f else N_,{"comps":a,"r2_hits":e,"m":A,"under_cap":a<=46300}
 if d.startswith("r5-e2e-live-batch-"):l(re)
 elif d=="r5-stage-p-zero-advice":
  def rp(sd):
   s=l_(UP("<25Q",S2(bytes.fromhex(sd)).digest(200)));C=cpr_(s);D=[C[(x+4)%5]^r6(C[(x+1)%5],1)for x in R5];u=[s[x+5*y]^D[x]for y in R5 for x in R5];B=cpr_(u);n=[0]*5
   for x in R5:
    for z in U:
     if(B[x]>>z)&1:
      for t in R5:n[t]^=r6(P.B[(t-x)%5],z)
   v=[n[(x+4)%5]^r6(n[(x+1)%5],1)for x in R5];assert[u[x+5*y]^v[x]for y in R5 for x in R5]==s;assert P.F==19 and P.h==127 and P.J==(6,57,14,71,41)and P.o==0xea2049 and P.f==51 and P.E==6;g,i,a,e,_,j=lH(sd,P);return g,i,{"theta_inv_exact":T_,"core_rank_0idx":P.l,"core_w3":P.F,"core_min_w1":P.h,"m9_codim":P.f,"n_ext_cands":P.E,"n_hull_cands":P.K,"comps":a,"r2_hits":e,"attempts":j}
  l(rp)
 elif d=="r5-wordram256-kernel-audit":
  def rw(sd):
   R,b=wA(sd);p=[0]
   def vmf(w,o):
    if p[0]>=8:return N_
    q,r=v2(R,w,o);assert r<=1650;p[0]+=1;return q
   g,i,_,_,_,_=lH(sd,P,vmf,3);b["vm_r2_batches_audited"]=p[0];return g,i,b
  l(rw)
 elif d=="r5-algebraic-lemmas-and-stats":
  def rl(sd):b=lM();g,i,a,e,_,j=lH(sd,P);b["comps"],b["r2_hits"],b["attempts"]=a,e,j;return g,i,b
  l(rl)
 else:raise ValueError(f"unknown experiment_id: {d}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":k},separators=(",",":"))+"\n")
if __name__=="__main__":main()
