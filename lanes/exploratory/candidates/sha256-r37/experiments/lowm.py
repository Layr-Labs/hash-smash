#!/usr/bin/env python3
import hashlib,json,math,os,random,struct,sys
from fractions import Fraction as Fr
from decimal import Decimal,getcontext
M32,M64,ONE=0xffffffff,(1<<64)-1,(1<<256)-1
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,
 0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,
 0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
R=37
def S0(x):return((x>>2|x<<30)&M32)^((x>>13|x<<19)&M32)^((x>>22|x<<10)&M32)
def S1(x):return((x>>6|x<<26)&M32)^((x>>11|x<<21)&M32)^((x>>25|x<<7)&M32)
def s0(x):return((x>>7|x<<25)&M32)^((x>>18|x<<14)&M32)^(x>>3)
def s1(x):return((x>>17|x<<15)&M32)^((x>>19|x<<13)&M32)^(x>>10)
def CH(x,y,z):return(x&y)^(~x&z&M32)
def MAJ(x,y,z):return(x&y)^(x&z)^(y&z)
def trace(cv,w16,n=R):
 A={-1:cv[0],-2:cv[1],-3:cv[2],-4:cv[3]};E={-1:cv[4],-2:cv[5],-3:cv[6],-4:cv[7]};W=list(w16)
 for i in range(16,max(n,16)):W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M32)
 for i in range(n):
  E[i]=(A[i-4]+E[i-4]+S1(E[i-1])+CH(E[i-1],E[i-2],E[i-3])+K[i]+W[i])&M32
  A[i]=(E[i]-A[i-4]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M32
 return A,E,W
def compress(cv,w16):A,E,_=trace(cv,w16);return[(c+o)&M32 for c,o in zip(cv,[A[R-1],A[R-2],A[R-3],A[R-4],E[R-1],E[R-2],E[R-3],E[R-4]])]
def digest(msg):
 m=msg+b'\x80'+b'\x00'*((55-len(msg))%64)+struct.pack('>Q',8*len(msg));h=IV
 for k in range(0,len(m),64):h=compress(h,list(struct.unpack('>16I',m[k:k+64])))
 return struct.pack('>8I',*h)
CHA={6:'=nu=============================',7:'==========n====n====n======n====',10:'======u===========u=============',
 11:'====u=====u=========u=n====u==n=',12:'=nu=============================',13:'====u=========u=u=======n==u====',
 14:'======u=n=======n===============',16:'==u============================='}
CHE={4:'000=============================',5:'111=0=====1==0=====01===++01====',6:'uuu=1011=00=10111=0111=0++1011==',
 7:'10n=u01001n00n00010nu110unuu0001',8:'011=1n+1=n11u1101=001u1u1010=u=1',9:'1=0110+=001=1100=+110100111u=0=+',
 10:'10n001u110101==01+u1101011=1110+',11:'=01un000011101=n0n0u1uu101011u1u',12:'01101uuuuunu010110110n1u0u0uu0n0',
 13:'0+10n110111unn+0n101110110001001',14:'=+0=1000000111+=1==1n010u0=0101=',15:'=u==01===n=011n01==u0=u=1==+====',
 16:'=0=====+=0===11=+==01=0=0==+====',17:'=0======01===u1=+==0==1===1u====',18:'=======uu=======n=====1====1====',
 19:'=======00====1==0==========1====',20:'==u====10=======1===00==========',21:'==0=============================',22:'==1============================='}
CHW={6:'==n=============================',7:'=====u===u==========n===========',8:'==u=============================',
 9:'=====u=u=======n===u==n=u=n=u=n=',10:'============n======u=n==========',14:'=0===u===n=1=1====1=u=1=====1=1=',
 15:'==u=============================',22:'=====0=nn=====1=u=1=============',24:'==n============================='}
X2=[(a,int(b),int(c),d,e,int(f),int(g))for a,b,c,d,e,f,g in(s.split()for s in
 'A 15 15 ! A 16 15,A 15 23 = A 16 23,A 15 25 = A 16 25,A 16 9 ! A 16 20,A 16 18 ! A 16 6,A 16 8 = A 16 17,'
 'A 15 29 = A 17 29,A 17 29 = A 18 29,E 15 4 = E 16 4,E 17 0 ! E 17 13,E 16 15 = E 17 15,E 18 6 ! E 18 19,'
 'E 18 2 = E 18 20,E 20 2 ! E 20 16,W 6 1 = W 6 12,W 6 8 ! W 6 25,W 6 14 = W 6 18,W 7 0 = W 7 28,W 7 9 = W 7 30,'
 'W 7 1 = W 7 18,W 8 1 ! W 8 12,W 8 8 ! W 8 25,W 8 14 = W 8 18,W 22 31 ! W 22 1,W 22 30 ! W 22 0,W 22 16 ! W 22 25,'
 'W 22 14 ! W 22 21,W 24 4 ! W 24 6,W 24 22 = W 24 31,W 24 20 ! W 24 27'.split(','))]
def cell(s):
 m=v=d=p=0
 for c,sym in enumerate(s):
  b=31-c
  if sym in'01un':m|=1<<b
  if sym in'1u':v|=1<<b
  if sym in'un':d|=1<<b
  if sym=='+':p|=1<<b
 return m,v,d,p
CELLS={k:{i:cell(t.get(i,'='*32))for i in range(-4,R)}for k,t in(('A',CHA),('E',CHE),('W',CHW))}
def row_ok(x,y,i,checkW=True):
 for k,X,Y in(('A',x[0],y[0]),('E',x[1],y[1])):
  m,v,d,p=CELLS[k][i]
  if(X[i]&m)!=v or(X[i]^Y[i])!=d:return False
  if k=='E' and i>-4:
   q=p&CELLS['E'][i-1][3]
   if q and((X[i]^X[i-1])&q):return False
 if checkW and i>=0:
  m,v,d,_=CELLS['W'][i]
  if(x[2][i]&m)!=v or(x[2][i]^y[2][i])!=d:return False
 return True
def x2_ok(x,r):
 D={'A':x[0],'E':x[1],'W':x[2]}
 for k1,i1,b1,op,k2,i2,b2 in X2:
  if max(i1,i2)==r and(op=='=')!=(((D[k1][i1]>>b1)&1)==((D[k2][i2]>>b2)&1)):return False
 return True
def h8(s):return[int(t,16)for t in s.split()]
CV0=h8('63b4986c 35d83dc0 c98894e4 784e08fc 78a7f752 5ed877a8 315a2db3 d5614eb4')
MY=h8('4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 2fe12cad 6aa26b0c 9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81')
MX=h8('4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 0fe12cad 6ee2630c bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81')
W14X=0xbd1d3f7b
LW15=[0x7dd41680+((l&16)<<27)-((l&16)<<17)+((l&8)<<10)+((l&4)<<8)+((l&2)<<4)+(l&1)for l in range(32)]
def lstar(l):return(W14X,LW15[l]),(W14X^0x04400800,LW15[l]^0x20000000)
D6,T6,D7,T7,D8,T8=0x20000000,0x03c00800,0xfbc00800,0x017f8000,0xe0000000,0x043ff800
def inF(w,d,t):return((s0((w+d)&M32)-s0(w))&M32)==t
F6=lambda w:inF(w,D6,T6);F7=lambda w:inF(w,D7,T7)
_tx=trace(CV0,MX,14);SA=[_tx[0][i]for i in range(14)];SE=_tx[1];A1,A2,A3,A4=SA[1],SA[2],SA[3],SA[4];E5,E6,E7=SE[5],SE[6],SE[7]
C4=(A4-S0(A3)-MAJ(A3,A2,A1))&M32;W8C=(SE[8]-A4-S1(E7)-CH(E7,E6,E5)-K[8])&M32
C6=(E6-2*A2+S0(A1)-S1(E5)-K[6])&M32;K3C=(A3-S0(A2))&M32
def in_G(a0):
 e4=(a0+C4)&M32
 if e4>>29:return False
 w=(W8C-e4)&M32;b=lambda k:(w>>k)&1
 return b(29)==1 and b(1)!=b(12)and b(8)!=b(25)and b(14)==b(18)
def k3of(a0):return(K3C-MAJ(A2,A1,a0))&M32
def c7of(a0):e4=(a0+C4)&M32;return(E7-A3-k3of(a0)-S1(E6)-CH(E6,E5,e4)-K[7])&M32
def w6of(a0,am1,am2):e4=(a0+C4)&M32;e3=(k3of(a0)+am1)&M32;return(C6-am2+MAJ(A1,a0,am1)-CH(E5,e4,e3))&M32
def class_members(c7,base,mask):
 out,s=[],0
 while True:
  a=base^s
  if in_G(a)and c7of(a)==c7:out.append(a)
  s=(s-mask)&mask
  if s==0:break
 return sorted(out)
LMASK=(0x01fec08d,0x01fec48d,0x01fec09d,0x01fec09d,0x01fec0dd,0x01fec08d,0x01fec48d,0x01fec09d,0x01fec09d,0x01fec0dd)
LSIZE=(3456,3456,3456,3456,3456,3600,3600,3584,3584,3584)
LISTID='0'*13+'1'*3+'0'*5+'5'*13+'6'*3+'5'*5+('0'*32+'5'*32)*2
_BS=(0x52,0x62,0x72,0x42,0x12,0x22,0x32,0x02)
_C1=[(0x8c0c+0x200*r+0x10*(k+1),(0x100 if r==2 and k<3 else 0x100+0x200*r)+_BS[k])for r in range(3)for k in range(8)if not(r==0 and k<3)]
_C2=[(0x8d0c+0x200*r+0x10*(k+1),0x200*r+_BS[k])for r in range(4)for k in range(8)]
_PAIRS=[(hi|c,0x1c010000|b)for hi in(0xcc8e0000,0xcc960000)for c,b in _C1]+[(hi|c,bhi|b)for hi,bhi in((0xce8e0000,0x1e010000),(0xce960000,0x1e010000),(0xd28e0000,0x1a010000),(0xd2960000,0x1a010000))for c,b in _C2]
CLASSES=[(c,b,LMASK[int(l)],LSIZE[int(l)])for(c,b),l in zip(_PAIRS,LISTID)]
NCLS=len(CLASSES)
def new_rows(tx,ty):return[({**t[0]},{**t[1]},{i:t[2][i]for i in range(16)})for t in(tx,ty)]
def step_rows(X,Y,t):
 for A_,E_,W_ in(X,Y):
  E_[t]=(A_[t-4]+E_[t-4]+S1(E_[t-1])+CH(E_[t-1],E_[t-2],E_[t-3])+K[t]+W_[t])&M32
  A_[t]=(E_[t]-A_[t-4]+S0(A_[t-1])+MAJ(A_[t-1],A_[t-2],A_[t-3]))&M32
def setup_l():
 L=[]
 for l in range(32):
  (x14,x15),(y14,y15)=lstar(l);tx=trace(CV0,MX[:14]+[x14,x15],16);ty=trace(CV0,MY[:14]+[y14,y15],16)
  base=(tx[0][12]+tx[1][12]+S1(tx[1][15])+CH(tx[1][15],tx[1][14],tx[1][13])+K[16])&M32
  L.append(dict(l=l,tx=tx,ty=ty,base=base,C16=(base+s1(x14)+MX[9])&M32,dW16=(s1(y14)-s1(x14)+MY[9]-MX[9])&M32))
 return L
def row16_ok(Ld,e16):
 X,Y=new_rows(Ld['tx'],Ld['ty']);X[2][16]=(e16-Ld['base'])&M32;Y[2][16]=(X[2][16]+Ld['dW16'])&M32
 step_rows(X,Y,16);return row_ok(X,Y,16)and x2_ok(X,16)
E16M,E16V=CELLS['E'][16][0],CELLS['E'][16][1];FEASIBLE_L=list(range(32))
class Shake:
 def __init__(s,seed=None):s.seed=seed.encode()if seed else None;s.k=0;s.buf=b'';s.pos=0
 def __call__(s):
  if s.seed is None:return int.from_bytes(os.urandom(32),'little')
  if s.pos+32>len(s.buf):s.buf=hashlib.shake_256(s.seed+b'|'+str(s.k).encode()).digest(1<<14);s.k+=1;s.pos=0
  v=int.from_bytes(s.buf[s.pos:s.pos+32],'little');s.pos+=32;return v
 def below(s,n):return s()%n
class Mach:
 def __init__(s):s.n=0
def first_block(mc,rng):
 r=[rng(),rng()];mc.n+=2;w=[]
 for k in range(16):
  x=r[k//8]
  if k%8:x>>=32*(k%8);mc.n+=1
  if k%8!=7:x&=M32;mc.n+=1
  w.append(x&M32)
 return w
def cv_pre(mc,cv):
 Am1,Am2,Am3,Am4,Em1,Em2,Em3,Em4=cv
 mj=(Am1&Am2)|(Am3&(Am1|Am2));e0b=(Am4-S0(Am1)-mj)&M32;ch=(Em1&(Em2^Em3))^Em3
 kap0=(e0b-Am4-Em4-S1(Em1)-ch-K[0])&M32;n12=Am1&Am2;mc.n+=81
 return dict(e0b=e0b,kap0=kap0,C=(kap0-e0b)&M32,x12=Am1^Am2,n12=n12,X=Em1^Em2,Em2=Em2,kap1=(A1-K[1]-Em3-n12)&M32)
def recompute_w67(mc,a0,a,b):mc.n+=RECOMP;return w6of(a0,a,b),(c7of(a0)-a)&M32
def step3b(mc,cv,a0,w6,w7,ls,Lt):
 Am1,Am2,Am3,Am4,Em1,Em2,Em3,Em4=cv
 Ar={-1:Am1,-2:Am2,-3:Am3,-4:Am4,0:a0,1:SA[1],2:SA[2],3:SA[3],4:SA[4],5:SA[5]};Er={-1:Em1,-2:Em2,-3:Em3,-4:Em4}
 for i in range(6):Er[i]=(Ar[i]+Ar[i-4]-S0(Ar[i-1])-MAJ(Ar[i-1],Ar[i-2],Ar[i-3]))&M32
 W={i:(Er[i]-Ar[i-4]-Er[i-4]-S1(Er[i-1])-CH(Er[i-1],Er[i-2],Er[i-3])-K[i])&M32 for i in range(6)}
 mc.n+=201;w8=(W8C-(a0+C4))&M32
 for l in ls:
  mc.n+=8;Ld=Lt[l];(x14,x15),(y14,y15)=lstar(l)
  Wx=[W[i]for i in range(6)]+[w6,w7,w8]+MX[9:14]+[x14,x15]
  Wy=[W[i]for i in range(6)]+[(w6+D6)&M32,(w7+D7)&M32,(w8+D8)&M32]+MY[9:14]+[y14,y15]
  X,Y=new_rows(Ld['tx'],Ld['ty'])
  for i in range(16):X[2][i]=Wx[i];Y[2][i]=Wy[i]
  ok=True
  for t in range(16,R):
   for _,_,Ww in(X,Y):Ww[t]=(s1(Ww[t-2])+Ww[t-7]+s0(Ww[t-15])+Ww[t-16])&M32
   step_rows(X,Y,t)
   if t>=EXR:mc.n+=ROWCOMP;continue
   mc.n+=ROWCOMP+ROWCHECK+1
   if not(row_ok(X,Y,t)and x2_ok(X,t)):ok=False;break
  if ok:
   mc.n+=OUTCMP+1
   if all(X[k][t]==Y[k][t]for k in(0,1)for t in range(R-4,R)):return l,Wx[:16],Wy[:16]
 return None
def draw_F7(rng):
 r=rng();w=r&M32;setb=lambda w,k,v:(w&~(1<<k))|(v<<k);bit=lambda k:(w>>k)&1
 if(r>>32)%65:
  for k,v in((11,0),(22,1),(26,1)):w=setb(w,k,v)
  w=setb(setb(setb(w,18,bit(1)),30,bit(9)),28,bit(0))
 else:
  for k,v in((11,1),(12,0),(22,0),(23,1),(26,0),(27,1)):w=setb(w,k,v)
  for dst,src in((18,1),(19,2),(30,9),(31,10),(28,0),(29,1)):w=setb(w,dst,bit(src))
 assert inF(w,D7,T7);return w
def invert_cv(Av,Ev,W):
 a={i:Av[i]for i in range(4,8)};e={i:Ev[i]for i in range(4,8)}
 for i in range(7,-1,-1):
  T1=(a[i]-S0(a[i-1])-MAJ(a[i-1],a[i-2],a[i-3]))&M32
  a[i-4]=(e[i]-T1)&M32;e[i-4]=(T1-S1(e[i-1])-CH(e[i-1],e[i-2],e[i-3])-K[i]-W[i])&M32
 return[a[-1],a[-2],a[-3],a[-4],e[-1],e[-2],e[-3],e[-4]]
def words_from_cv(cv,a0):
 out=[]
 for Sx in(SA,SAy):
  A={-1:cv[0],-2:cv[1],-3:cv[2],-4:cv[3]};E={-1:cv[4],-2:cv[5],-3:cv[6],-4:cv[7]}
  for i in range(14):A[i]=Sx[i]
  A[0]=a0
  for i in range(14):E[i]=(A[i]+A[i-4]-S0(A[i-1])-MAJ(A[i-1],A[i-2],A[i-3]))&M32
  out.append([(E[i]-A[i-4]-E[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i])&M32 for i in range(14)])
 return out
SAy=[trace(CV0,MY,14)[0][i]for i in range(14)]
IMP={18:(0x30040c22,0x20000c02),19:(1<<29,1<<29)}
PAT=((0,0),(0x20040420,1<<29),(0x10040822,0),(0x30000c02,1<<29),(0x10040820,0),(0x30000c00,1<<29),(2,0),(0x20040422,1<<29))
L28=[l for l in range(32)if l not in(0,2,16,18)]
def sfs_trial(rng,Lt,cls=None,env=None,cap=1<<11,restarts=12,tail_cap=1<<14,pat=0):
 c=rng.below(NCLS)if cls is None else cls;members=env.members(c);a0=members[rng.below(len(members))]
 LL=FEASIBLE_L if pat>3 else L28;l=LL[rng.below(len(LL))];Ld=Lt[l]
 for attempt in range(restarts):
  X,Y=new_rows(Ld['tx'],Ld['ty']);tries=[];dead=False
  for t in range(16,22):
   m,v,_,_=CELLS['E'][t]
   if t==16:m|=1<<23;v|=(1<<23)if pat>3 else 0
   if t==17:m|=1<<24;v|=(((X[1][16]>>24)&1)^(1 if pat>3 else 0))<<24
   if t in IMP:m|=IMP[t][0];v|=IMP[t][1]^PAT[pat][t-18]
   dW=(s1(Y[2][t-2])-s1(X[2][t-2])+Y[2][t-7]-X[2][t-7]+(T6 if t==21 else 0))&M32
   base=(X[0][t-4]+X[1][t-4]+S1(X[1][t-1])+CH(X[1][t-1],X[1][t-2],X[1][t-3])+K[t])&M32;n=0
   while True:
    n+=1
    if n>cap:dead=True;break
    X[2][t]=(((rng()&M32)&~m|v)-base)&M32;Y[2][t]=(X[2][t]+dW)&M32;step_rows(X,Y,t)
    if row_ok(X,Y,t)and x2_ok(X,t):break
   if dead:break
   tries.append(n)
  if not dead:break
 if dead:return None
 w8x=(W8C-((a0+C4)&M32))&M32;mw,vw,_,_=CELLS['W'][22];n=0
 while True:
  n+=1
  if n>tail_cap:return None
  w22=((rng()&M32)&~mw)|vw;b=lambda k:(w22>>k)&1
  w22=(w22&~0x02200003)|((1-b(31))<<1)|(1-b(30))|((1-b(16))<<25)|((1-b(14))<<21)
  w7=draw_F7(rng);w6=(w22-s1(X[2][20])-X[2][15]-s0(w7))&M32
  if not inF(w6,D6,T6):continue
  Xc=[dict(d)for d in X];Yc=[dict(d)for d in Y]
  Xc[2][6],Xc[2][7],Xc[2][8]=w6,w7,w8x;Yc[2][6],Yc[2][7],Yc[2][8]=(w6+D6)&M32,(w7+D7)&M32,(w8x+D8)&M32;ok=True
  for t in range(22,R):
   for _,_,W_ in(Xc,Yc):W_[t]=(s1(W_[t-2])+W_[t-7]+s0(W_[t-15])+W_[t-16])&M32
   step_rows(Xc,Yc,t)
   if not(row_ok(Xc,Yc,t)and x2_ok(Xc,t)):ok=False;break
  if ok:break
 tries.append(n);W=dict(Xc[2])
 for i in range(5,-1,-1):W[i]=(W[i+16]-s1(W[i+14])-W[i+9]-s0(W[i+1]))&M32
 mx=[W[i]for i in range(16)];my=mx[:6]+[Yc[2][i]for i in range(6,16)]
 Avar={i:SA[i]for i in range(14)};Avar[0]=a0;Evar={4:(a0+C4)&M32,5:SE[5],6:SE[6],7:SE[7]}
 cv=invert_cv(Avar,Evar,W);wx,wy=words_from_cv(cv,a0);tx,ty=trace(cv,mx),trace(cv,my)
 ok=(wx==mx[:14]and wy==my[:14]and compress(cv,mx)==compress(cv,my)and mx!=my and in_G(a0)and c7of(a0)==CLASSES[c][0]and mx[8]!=MX[8]and inF(mx[6],D6,T6)and inF(mx[7],D7,T7)
  and all(row_ok(tx,ty,i,i not in(6,7))for i in range(-4,R))and all(x2_ok(tx,r)for r in range(8,R)))
 return cv,mx,my,dict(class_index=c,variant_index=members.index(a0),l=l,pattern=pat,checks_passed=int(ok),restarts=attempt,proposals_row16=tries[0],proposals_tail=tries[-1])
class Prog:
 __slots__=('n_in','nr','ops','outs','flips')
 def __init__(s,n_in):s.n_in=n_in;s.nr=n_in;s.ops=[];s.outs=[];s.flips=[]
 def emit(s,op,a,b=0):d=s.nr;s.nr+=1;s.ops.append((op,d,a,b));return d
 def finish(s,pls):s.outs=[p.r for p in pls];s.flips=[p.f if p.c is None else 0 for p in pls];return s
 def run(s,ins):
  R=list(ins)+[0]*(s.nr-s.n_in)
  for op,d,a,b in s.ops:
   if op==0:R[d]=R[a]^R[b]
   elif op==1:R[d]=R[a]&R[b]
   elif op==2:R[d]=R[a]|R[b]
   else:R[d]=R[a]^ONE
  return[R[i]for i in s.outs]
class CN:n=0;rec=None
class Pl:
 __slots__=('v','c','f','r')
 def __init__(s,v,c=None,f=0,r=-1):s.v=v;s.c=c;s.f=f;s.r=r
 def tv(s):return s.v^(ONE if s.f else 0)
Z0,Z1=Pl(0,0),Pl(ONE,1)
def dyn(v,f=0,r=-1):return Pl(v,None,f,r)
def inv(a):return(Z1 if a.c==0 else Z0)if a.c is not None else Pl(a.v,None,a.f^1,a.r)
def _em(op,a,b=0):return CN.rec.emit(op,a,b)if CN.rec is not None else -1
def xor(a,b):
 if a.c is not None:return b if a.c==0 else inv(b)
 if b.c is not None:return a if b.c==0 else inv(a)
 CN.n+=1;return Pl(a.v^b.v,None,a.f^b.f,_em(0,a.r,b.r))
def and_(a,b):
 if a.c is not None:return Z0 if a.c==0 else b
 if b.c is not None:return Z0 if b.c==0 else a
 if a.f and b.f:CN.n+=1;return Pl(a.v|b.v,None,1,_em(2,a.r,b.r))
 if not a.f and not b.f:CN.n+=1;return Pl(a.v&b.v,None,0,_em(1,a.r,b.r))
 CN.n+=2;ra=_em(3,a.r)if a.f else a.r;rb=_em(3,b.r)if b.f else b.r
 return Pl(a.tv()&b.tv(),None,0,_em(1,ra,rb))
def or_(a,b):
 if a.c is not None:return Z1 if a.c==1 else b
 if b.c is not None:return Z1 if b.c==1 else a
 if a.f and b.f:CN.n+=1;return Pl(a.v&b.v,None,1,_em(1,a.r,b.r))
 if not a.f and not b.f:CN.n+=1;return Pl(a.v|b.v,None,0,_em(2,a.r,b.r))
 CN.n+=2;ra=_em(3,a.r)if a.f else a.r;rb=_em(3,b.r)if b.f else b.r
 return Pl(a.tv()|b.tv(),None,0,_em(2,ra,rb))
def force(a):
 if a.c is not None or not a.f:return a
 CN.n+=1;return Pl(a.v^ONE,None,0,_em(3,a.r))
def to_f1(a):return a if(a.c is not None or a.f==1)else inv(force(inv(a)))
def and1(a,b):return(Z0 if a.c==0 else b)if a.c is not None else((Z0 if b.c==0 else a)if b.c is not None else and_(to_f1(a),to_f1(b)))
def or1(a,b):return(b if a.c==0 else Z1)if a.c is not None else((a if b.c==0 else Z1)if b.c is not None else or_(to_f1(a),to_f1(b)))
def andf(a,b,f=0):return(and1(a,b)if f else and_(a,b))if(a.c is None and b.c is None and a.f!=b.f)else and_(a,b)
def orf(a,b,f=0):return(or1(a,b)if f else or_(a,b))if(a.c is None and b.c is None and a.f!=b.f)else or_(a,b)
def fa_step2(a,b,c,ns=True,nc=True):
 if c.c is not None:b,c=c,b
 if a.c is not None:a,b=b,a
 if b.c is not None:
  s=xor(a if b.c==0 else inv(a),c)if ns else None
  if not nc:return s,Z0
  if not ns or a.c is not None or c.c is not None or a.f==c.f:co=and_(a,c)if b.c==0 else or_(a,c)
  else:co=and_(c if a.f else a,inv(s))if b.c==0 else or_(a if a.f else c,inv(s))
  return s,co
 if b.f!=c.f:
  if a.f==b.f:a,c=c,a
  else:a,b=b,a
 yc=xor(b,c);s=xor(a,yc)if ns else None
 return s,((xor(b,and_(yc,xor(a,b)))if a.f==b.f else xor(c,and_(yc,xor(inv(a),b))))if nc else Z0)
def fa_carry2(a,b,c):return fa_step2(a,b,c,False,True)[1]
def add(A,B,cin=Z0,need=None):
 n=len(A);out=[None]*n;c=cin;top=max(need)if need is not None else n-1
 for j in range(top+1):out[j],c=fa_step2(A[j],B[j],c,need is None or j in need,j<top)
 return out
def bs_csa3(A,B,C,n):
 S=[Z0]*n;K_=[Z0]*n
 for j in range(n):
  s,c=fa_step2(A[j],B[j],C[j],True,j<n-1);S[j]=s
  if j<n-1:K_[j+1]=c
 return S,K_
def bs_inc_hi4_m(A_hi,n,tflips):
 out=[Z0]*n;out[4]=inv(A_hi[4]);c=A_hi[4]
 for j in range(5,n):out[j],c=fa_step2(A_hi[j],Z0,c,True,j<n-1)
 for j in range(4,n):
  if out[j].c is None and out[j].f!=tflips[j-4]:out[j]=force(out[j])if tflips[j-4]==0 else to_f1(out[j])
 return out
def bs_s0_w1_24(W1):return[xor(xor(W1[(j+7)&31],W1[(j+18)&31]),W1[j+3])for j in range(24)]
PT=[ONE*((n>>i)&1)*(i<5)for n in range(32)for i in range(8)]
def tpl_int(s,L):
 o={}
 for a,js in L:
  if a<0:o[js[0]]=ONE*((s>>js[0])&1);continue
  i=((s>>a-3)if a>2 else s<<3-a)&248
  for j in js:o[j]=PT[i+j-a]
 return o
def tc(L):return sum((2 if js[0]==0 else 3)if a<0 else 2+(a!=3)+len(js)for a,js in L)
L_CT=((0,(0,1,2,4)),(3,(5,6,7)),(7,(8,9,10,11)),(12,range(12,17)),(17,range(17,22)),(22,range(22,27)),(27,range(27,32)))
L_Q=((-1,(2,)),(3,(3,4,6,7)),(10,(10,14)),(15,(15,17,18,19)),(20,range(20,25)))
L_CB6=((6,range(6,11)),(11,range(11,16)),(16,range(16,21)),(21,range(21,26)),(26,range(26,31)),(-1,(31,)))
L_KZ=(((-1,(10,)),(14,(14,15,16,18)),(19,range(19,24))),((-1,(11,)),),((-1,(17,)),(-1,(28,))),((8,(8,12)),(-1,(25,))))
L_32=((0,range(0,5)),(5,range(5,10)),(10,range(10,15)),(15,range(15,20)),(20,range(20,25)),(25,range(25,30)),(30,(30,31)))
L_24=((0,range(0,5)),(5,range(5,10)),(10,range(10,15)),(15,range(15,20)),(20,range(20,24)))
def zNKZt_int(KZ):
 N=(~KZ)&M32;N2=(N&(N<<1))&M32;o={}
 for v,L in zip((N,KZ,N2,(N2&(N>>1))&M32),L_KZ):o.update(tpl_int(v,L))
 return o
def planes_from_values(vals):return[sum(((v>>j)&1)<<L for L,v in enumerate(vals))for j in range(32)]
FA,AA=A1^A2,A1&A2;MASK17,A1_EFF,M_KZ=0x01fec4dd,A1^(0x01fec4dd^(1<<6)^(1<<19)),((~E5)^(1<<16)^(1<<11))&M32
NEEDW_HI=(8,9,10,12,13,14,15,16,18,19,20,25,26,27,29,30,31);NEEDF7=(0,1,2,9,10,11,12,18,19,22,23,26,27,28,29,30,31)
MB=[j for j in range(32)if(MASK17>>j)&1];MB_NZ=[j for j in MB if j>0];MB_S=[j for j in MB if j!=19]
KZB=[8,10,11,12,14,15,16,17,18,19,20,21,22,23,25,28];C7_CONST=0xc086800c;C7_DYN_BITS=[4,5,6,7,8,9,10,11,12,19,20,25,26,27,28]
A0_CONST_MASK,A0_CONST_VAL=0xf8013802,0x18010002
A0_VAR_BITS=[j for j in range(32)if not(A0_CONST_MASK>>j)&1];A0_REP_BITS=[j for j in A0_VAR_BITS if j not in(0,2,3)]
S0_VAR_BITS=(0,1,10,12,13,19,21,22,30);S1_VAR_BITS=(7,8,9,10,21,22,23,24,26,27,28,29)
S0_VAR_SET,S1_VAR_SET=frozenset(S0_VAR_BITS),frozenset(S1_VAR_BITS)
CLEAR_BIT31_8=sum(((1<<31)-1)<<(32*k)for k in range(8))
def pack19(a):return((a>>4)&0x7f)|(((a>>14)&3)<<7)|(((a>>17)&0x3ff)<<9)
def unpack19(p,c):return A0_CONST_VAL|((p&0x7f)<<4)|((p&0x180)<<7)|((p&0x7fe00)<<8)|c
def cu3_of(c):return(c&1)|((c>>1)&6)
def pack22(a):return pack19(a)|(cu3_of(a)<<19)
def unpack22(p):return unpack19(p,((p>>19)&1)|(((p>>20)&3)<<2))
def H4_of(base,lid):return(((base+C4)&M32)^(0x800 if lid in(1,6)else 0))&E5
def cls_offset(base,lid,B):
 neg=sum(1<<j for j in(2,3,14,15,17,18,20,21,22,23,24)if not((B>>j)&1))|(16 if lid in(2,7)else 0)
 return(-H4_of(base,lid)-neg-((2<<19)if lid<5 else 0)-0x20114000)&M32
def CB3_of(CB2,base,q,KZ,lid,B):return(CB2+(((base|(1<<19))if lid<5 else base)&q)+cls_offset(base,lid,B)-(KZ&M_KZ))&M32
def f7_test(w):
 c1=or_(or_(xor(w[1],w[18]),xor(w[0],w[28])),xor(w[9],w[30]));c2=or_(or_(xor(w[2],w[19]),xor(w[1],w[29])),xor(w[10],w[31]))
 A=and1(and_(w[22],w[26]),inv(w[11]));Bp=and_(and_(w[11],w[23]),w[27]);Bn=and_(and_(inv(w[12]),inv(w[22])),and_(inv(w[26]),inv(c2)))
 return and_(inv(c1),or_(A,and1(Bp,Bn)))
def w6_sums_hi(SP,znq,zCB3,zNKZ,lid,need):
 b10=and_(SP[7],zNKZ[8]);b11=fa_carry2(SP[10],zNKZ[10],b10);b14=and_(b11,zNKZ[12])
 b15=fa_carry2(SP[14],zNKZ[14],b14);b16=and_(b15,zNKZ[15]);b18=and_(b16,zNKZ[17]);s18=SP[18]
 b20=xor(s18,or_(xor(s18,zNKZ[19]),and_(xor(s18,b18),xor(s18,zNKZ[18]))))if lid<5 else xor(s18,and_(xor(s18,b18),and_(xor(s18,zNKZ[18]),xor(s18,zNKZ[19]))))
 b21=fa_carry2(SP[20],zNKZ[20],b20);b22=fa_carry2(SP[21],zNKZ[21],b21);b23=fa_carry2(SP[22],zNKZ[22],b22);b24=fa_carry2(SP[23],zNKZ[23],b23)
 b27=and_(b24,zNKZ[25]);b29=and_(b27,zNKZ[28]);A=[Z0]*32
 for j in(15,17,21,22,23,24):A[j]=inv(and_(SP[j],znq[j]))
 A[6]=and_(SP[6],znq[6]);t7=and_(SP[7],znq[7]);A[7]=t7;A[8]=xor(SP[7],t7)
 t10=and_(SP[10],znq[10]);A[10]=t10;x11=xor(SP[10],t10);y11=xor(b11,zNKZ[11]);A[11]=xor(x11,y11);A[12]=and_(x11,y11);A[16]=xor(b16,zNKZ[16])
 t19=and_(s18,znq[19]);A[19]=inv(t19)if lid<5 else t19;A[27]=b27;A[29]=inv(b29)
 B2={14:(inv(and_(SP[14],znq[14])),inv(b14)),18:(inv(and_(s18,znq[18])),b18),20:(inv(and_(SP[20],znq[20])),inv(b20))}
 out=[None]*32;top=max(need);c=Z0;c2=Z0
 for j in range(6,top+1):
  ns=j in need;nc=j<top
  if j in B2:s1_,ca=fa_step2(B2[j][0],B2[j][1],c,True,nc);out[j],c2=fa_step2(s1_,zCB3[j],c2,ns,nc);c=ca
  elif c2.c==0:out[j],c=fa_step2(A[j],zCB3[j],c,ns,nc)
  elif A[j].c==0:out[j],c=fa_step2(c2,zCB3[j],c,ns,nc);c2=Z0
  else:s1_,ca=fa_step2(A[j],c2,c,True,nc);out[j],c2=fa_step2(s1_,zCB3[j],Z0,ns,nc);c=ca
 return out
def f6_ok_upper(w8,w9,w10,w14,w15,w16,w18,w19,w20,w25,w26,w27,w29,w30,w31):
 u1=xor(w14,w18);x15=xor(w15,w19);x9=inv(xor(w9,w26));x16=xor(xor(w16,w20),w31);x10=inv(xor(xor(w10,w27),w31))
 u3=orf(x16,x10,w30.f);u2=orf(x15,x9,w30.f if w30.f==u3.f else 0);t30=andf(w30,u3,u2.f)
 t2=orf(u2,t30,w29.f);t29=andf(w29,t2,u1.f);x8=xor(w8,w25);return andf(x8,inv(orf(u1,t29,x8.f^1)),0)
def f6_comb_static(m,s3,w12,w13,w14_31,w29,w30):
 x1=inv(w12)if s3&1 else w12;x2=inv(w13)if s3&2 else w13;x3=inv(w14_31)if s3&4 else w14_31
 return force(andf(m,inv(orf(x1,andf(w29,orf(x2,andf(w30,x3,x2.f),w29.f),x1.f),m.f^1)),0))
def w6_batch_v2(SP,znq,zCB3,zNKZ,lid,nw1=False):
 W=w6_sums_hi(SP,znq,zCB3,zNKZ,lid,set(range(6,32))if nw1 else set(NEEDW_HI))
 m0=force(f6_ok_upper(W[8],W[9],W[10],W[14],W[15],W[16],W[18],W[19],W[20],W[25],W[26],W[27],W[29],W[30],W[31]))
 st0=(m0,W[12],W[13],xor(W[14],W[31]),W[29],W[30])
 if not nw1:return st0,None
 W1={};c=W[6]
 for j in range(7,32):
  if j in NEEDW_HI:W1[j],c=fa_step2(W[j],Z1,c,True,j<31)
  elif j<31:c=(or1(W[j],c)if W[j+1].f else or_(W[j],c))if W[j].f!=c.f else or_(W[j],c)
 m1=force(f6_ok_upper(W1[8],W1[9],W1[10],W1[14],W1[15],W1[16],W1[18],W1[19],W1[20],W1[25],W1[26],W1[27],W1[29],W1[30],W1[31]))
 return st0,(m1,W1[12],W1[13],xor(W1[14],W1[31]),W1[29],W1[30])
BM={s:sum(((1<<s)-1)<<i for i in range(0,256,2*s))for s in(1,2,4,8,16)}
def _bf(A,i,j,s):t=((A[i]>>s)^A[j])&BM[s];A[j]^=t;A[i]^=(t<<s)&ONE
def transpose_in(W32,Kb):
 A=list(W32);ops=0
 for i in range(16):_bf(A,i,i+16,16);ops+=6
 for i in range(8):_bf(A,i,i+8,8);ops+=6
 for i in range(16,24):A[i]|=(A[i+8]<<8)&ONE;ops+=2
 for b in(0,8):
  for i in range(4):_bf(A,b+i,b+i+4,4);ops+=6
 if Kb<=20:
  for i in range(16,20):A[i]|=(A[i+4]<<4)&ONE;ops+=2
 else:
  for i in range(16,20):_bf(A,i,i+4,4);ops+=6
 for b in(0,4,8,12,16):
  for i in range(2):_bf(A,b+i,b+i+2,2);ops+=6
 if Kb>20:
  for i in range(20,22):A[i]|=(A[i+2]<<2)&ONE;ops+=2
 for b in range(0,Kb-(Kb&1),2):_bf(A,b,b+1,1);ops+=6
 if Kb&1:A[Kb-1]|=(A[Kb]<<1)&ONE;ops+=2
 return A[:Kb],ops
def _tro(P,k):
 A=list(P);s=1
 while s<k:
  for b in range(0,k,2*s):
   for i in range(s):_bf(A,b+i,b+i+s,s)
  s*=2
 return A
def tr_out16(P):return _tro(P,16)
def tr_out8(P):return _tro(P,8)
TR_IN19,TR_IN22,TR_OUT16,TR_OUT8=332,362,192,72
def _mk_a0(pl,bits):
 A=[Z1 if(A0_CONST_MASK>>j)&1 and(A0_CONST_VAL>>j)&1 else Z0 for j in range(32)]
 for i,j in enumerate(bits):A[j]=pl[i]
 return A
def _comp(n_in,fn):
 p=Prog(n_in);CN.n=0;CN.rec=p;outs=fn();p.finish(outs);CN.rec=None;assert len(p.ops)==CN.n;return p
def compile_u_kernels():
 def f_com():
  A0=_mk_a0([dyn(0,0,i)for i in range(19)],A0_REP_BITS);zx=[Z0]*4+[dyn(0,0,19+i)for i in range(28)];zk=[dyn(0,0,47+i)for i in range(32)]
  nS0=[inv(xor(xor(A0[(j+2)&31],A0[(j+13)&31]),A0[(j+22)&31]))for j in range(32)]
  nMJ=[Z0]*4+[inv(and_(A0[j],zx[j]))for j in range(4,32)];nS0i=[Z0 if j in S0_VAR_SET else nS0[j]for j in range(32)]
  sa,ca=bs_csa3(zk,nMJ,nS0i,32);return[force(nS0[j])for j in S0_VAR_BITS]+add(sa,ca)
 P_COM=_comp(79,f_com);a0f=P_COM.flips[9:]
 P_E0=_comp(48,lambda:add(_mk_a0([dyn(0,0,i)for i in range(19)],A0_REP_BITS)[4:],[dyn(0,0,19+i)for i in range(28)],dyn(0,0,47)));e0f=P_E0.flips
 P_E0I=_comp(28,lambda:bs_inc_hi4_m([Z0]*4+[dyn(0,e0f[i],i)for i in range(28)],32,e0f)[4:]);assert P_E0I.flips==e0f
 def f_c4():
  Eh=[Z0]*4+[dyn(0,e0f[i],i)for i in range(28)];A0I=[dyn(0,a0f[i],28+i)for i in range(32)]
  zX=[Z0]*4+[dyn(0,0,60+i)for i in range(28)];zEm=[Z0]*4+[dyn(0,0,88+i)for i in range(28)];zC=[Z0]*4+[dyn(0,0,116+i)for i in range(20)]
  nS1h=[inv(xor(xor(Eh[(j+6)&31],Eh[(j+11)&31]),Eh[(j+25)&31]))for j in range(32)]
  nCH=[Z0]*4+[inv(xor(and_(Eh[j],zX[j]),zEm[j]))for j in range(4,32)];nS1i=[Z0 if j in S1_VAR_SET else nS1h[j]for j in range(32)]
  sa,ca=bs_csa3(A0I,nCH,nS1i,32);return[nS1h[j]for j in S1_VAR_BITS]+add(sa,ca)+add(Eh[4:24],zC[4:24],dyn(0,0,136))
 P_C4=_comp(137,f_c4);s1f,invf,ecf=P_C4.flips[:12],P_C4.flips[12:44],P_C4.flips[44:]
 P_ECI=_comp(20,lambda:bs_inc_hi4_m([Z0]*4+[dyn(0,ecf[i],i)for i in range(20)],24,ecf)[4:]);assert P_ECI.flips==ecf
 def f_st():
  INVS=[dyn(0,invf[i],i)for i in range(32)];cs0={j:dyn(0,0,32+k)for k,j in enumerate(S0_VAR_BITS)}
  s1v={j:dyn(0,s1f[k],41+k)for k,j in enumerate(S1_VAR_BITS)};ECh=[Z0]*4+[dyn(0,ecf[i],53+i)for i in range(20)]
  ze0l=[dyn(0,0,73+i)for i in range(4)];zpos=[dyn(0,0,77+i)for i in range(5)];zecl=[dyn(0,0,82+i)for i in range(4)]
  Vs0=[cs0[j]if j in S0_VAR_SET else Z0 for j in range(32)];Vps=zpos+[Z0]*27
  for j in range(4):Vps[26+j]=xor(s1v[26+j],ze0l[j]);Vps[21+j]=xor(s1v[21+j],ze0l[j]);Vps[7+j]=xor(s1v[7+j],ze0l[j])
  ws,wc=bs_csa3(INVS,Vs0,Vps,32);return[force(u)for u in add(zecl+ECh[4:24],bs_s0_w1_24(add(ws,wc)))]
 P_STEP=_comp(86,f_st);assert all(f==0 for f in P_STEP.flips)
 def f_fl():
  A0=_mk_a0([dyn(0,0,i)for i in range(22)],A0_REP_BITS+[0,2,3])
  ze0b,zx12,zX,zEm,zk=([dyn(0,0,22+32*g+i)for i in range(32)]for g in range(5));zC=[dyn(0,0,182+i)for i in range(24)]
  E0=add(A0,ze0b);nS0=[inv(xor(xor(A0[(j+2)&31],A0[(j+13)&31]),A0[(j+22)&31]))for j in range(32)]
  nMJ=[inv(and_(A0[j],zx12[j]))for j in range(32)];nS1=[inv(xor(xor(E0[(j+6)&31],E0[(j+11)&31]),E0[(j+25)&31]))for j in range(32)]
  nCH=[inv(xor(and_(E0[j],zX[j]),zEm[j]))for j in range(32)]
  s1a,c1a=bs_csa3(zk,nS0,nMJ,32);s1b,c1b=bs_csa3(s1a,nS1,nCH,32);s2,c2=bs_csa3(s1b,c1a,c1b,32)
  us,uc=bs_csa3(E0[:24],bs_s0_w1_24(add(s2,c2,Z1)),zC,24);return[force(u)for u in add(us,uc)]
 P_FLAT=_comp(206,f_fl);assert all(f==0 for f in P_FLAT.flips)
 return dict(com=P_COM,e0=P_E0,e0i=P_E0I,c4=P_C4,eci=P_ECI,step=P_STEP,flat=P_FLAT)
F_LO_ORD,F_MID_ORD=(9,8,6,5,7,4,12,11),(8,9,11,17,18,10,7,12,16,14,15)
def compile_fpre(first15,second9):
 valid_u=[(h<<9)|l for h in range(32768)if first15[h]for l in range(512)if first15[h]&second9[l]]
 def mk(order,Upl):
  k=len(order);tt=0
  for idx in{sum(((u>>b)&1)<<(k-1-i)for i,b in enumerate(order))for u in valid_u}:tt|=1<<idx
  dag={}
  def rec(rem,mask):
   if mask==0:return(0,0),0
   full=(1<<(1<<rem))-1
   if mask==full:return(0,0),1
   neg=mask&1;cm=(full^mask)if neg else mask;key=(rem,cm)
   if key in dag:return key,neg
   h=1<<(rem-1);lm=cm&((1<<h)-1);hm=cm>>h
   if hm==lm:kk,nn=rec(rem-1,lm);return kk,nn^neg
   hk,hn=rec(rem-1,hm);lk,ln=rec(rem-1,lm);dag[key]=(k-rem,hk,hn,lk,ln);return key,neg
  rk,rn=rec(k,tt);evc={(0,0):Z0}
  def ev(key):
   if key in evc:return evc[key]
   vi,hk,hn,lk,ln=dag[key];v=Upl[order[vi]];hi=inv(ev(hk))if hn else ev(hk);lo=inv(ev(lk))if ln else ev(lk)
   if hi.c==1 and lo.c==0:r=v
   elif hi.c==0 and lo.c==1:r=inv(v)
   elif hi.c==1:r=orf(v,lo,0)
   elif lo.c==0:r=andf(v,hi,0)
   elif hi.c==0:r=andf(inv(v),lo,1)
   elif lo.c==1:r=orf(inv(v),hi,1)
   elif hk==lk and hn!=ln:r=xor(v,lo)
   else:d=xor(hi,lo);r=xor(lo,and_(v,d))if d.f==0 else xor(hi,and_(inv(v),d))
   evc[key]=r;return r
  r=ev(rk);return inv(r)if rn else r
 Upl=[dyn(0,0,i)for i in range(24)]
 P_FPRE=_comp(24,lambda:[force(andf(mk(F_LO_ORD,Upl),mk(F_MID_ORD,Upl),0))])
 return P_FPRE,valid_u
SCAN8=[0]+[((b&-b).bit_length()-1)for b in range(1,256)]
SUCC8=[b&(b-1)for b in range(256)]
def subsets(m):return[s for s in range(16)if s&~m==0]
def gray_subsets(I):
 bits=[b for b in(0,2,3)if(I>>b)&1]
 return[sum(1<<b for i,b in enumerate(bits)if((g^(g>>1))>>i)&1)for g in range(1<<len(bits))]
S0_FLIP_IDX={b:tuple(i for i,j in enumerate(S0_VAR_BITS)if(S0(b)>>j)&1)for b in(1,4,8)}
def _measure_f7():
 r=random.Random(7);C7=[dyn(r.getrandbits(256))if j in C7_DYN_BITS else Z0 for j in range(32)]
 CN.n=0;W=add(C7,[dyn(ONE if(r.getrandbits(32)>>j)&1 else 0)for j in range(32)],need=set(NEEDF7));p=f7_test({j:W[j]for j in NEEDF7});return CN.n+(1 if p.f else 0)
F7_OPS=_measure_f7();UKER=compile_u_kernels()
K_COM,K_E0,K_E0I,K_C4,K_ECI,K_STEP,K_FLAT=(len(UKER[k].ops)for k in('com','e0','e0i','c4','eci','step','flat'))
STEP_SC,BATCH_SC,CTRL_FB,PARTCH=36,24,16,[(0,13),(13,13),(26,13),(39,13),(52,12)]
ROW_FIX={170:42,176:Fr(179297,10000),194:Fr(208133,10000),216:Fr(10161979,500000),225:Fr(20196831,1000000),256:Fr(244081,10000)}
ROW_MAX={170:74,176:74,194:79,216:82,225:85,256:90}
scan_fix=ROW_FIX.__getitem__;scan_max=ROW_MAX.__getitem__;SCAN_FIX=ROW_FIX[256]
SCAN_LANE,CLS_LANE,SURV_FIX,SURV_LANE,EX_OPS,ZLOADS=5,5,13,6,13,len(MB_NZ)
SURV_RECOV_UREF=56;SURV_FIX_V2=SURV_FIX+SURV_RECOV_UREF
CUBE_CAND,RUN_CU_V2,CF_CLASS_V2,GATHER_PER_REP,UNPACK_PEN=(0,2,3,7),8,15,Fr(77,8),Fr(6)
def cprep_ops():return 10+14+tc(L_CB6)+sum(map(tc,L_KZ))+1+CF_CLASS_V2+1
CV_PL_SETUP=5*tc(L_32)+tc(L_24);FB_DET=9+tc(L_Q)+len(MB_NZ)+82;FB_DET_V2=FB_DET+CV_PL_SETUP
CT_DET=2+tc(L_CT)+len(C7_DYN_BITS)+F7_OPS+1;CT_SCAN=ROW_FIX[NCLS];FB_SKIP=1;PPASS=Fr(549066752,1<<32);FIXED=30+CTRL_FB+FB_SKIP+CT_DET
RARE_LOOKUP,RECOMP,ROWCHECK,ROWCOMP,OUTCMP,EXR,C_REF,SB_FB=2,35,53,106,16,22,2644,2644
P7,P6,R16F,NSURV,MU,PNZ=Fr(68157440,1<<32),Fr(287309824,1<<32),Fr(2097152,1<<32),32,Fr(1,256),Fr(63512,1<<24)
Q3_LOG2,EXQ,PRE_OPS,AS,SLACK,NVAR=-71.4162,Fr(2482,1000),1<<38,2707315195888,Fr(1,15000),sum(c[3]for c in CLASSES)
P_FPRE,P_FPRE_FIRST15=Fr(485,8192),Fr(9011,524288);P_NZ16=Fr(1)-(Fr(1)-P_FPRE)**16
RHO_A_256,RHO_A_P,TAIL_PASS=Fr(1),Fr(11,20),Fr(2100)
T_OPT={1:118,4:122,5:99,8:126,9:102,12:103,13:90}
REP_ORDER={0:[19,10,20,7,4,18,22,17,15,6,21,23,14,24],1:[10,18,20,22,17,15,7,23,24,6,4,14,19,21],5:[19,15,24,6,4,23,7,14,17,18,10,20,22,21],6:[10,22,21,20,19,15,17,14,18,6,4,23,24,7]}
class ListData:
 def __init__(s,mask,sv,lid=None):
  Ss=set(sv);s.cube=sum(1<<b for b in CUBE_CAND if all((t^(1<<b))in Ss for t in sv))
  s.mask,s.s,s.n,s.k,s.lid=mask,sv,len(sv),bin(s.cube).count('1'),lid
  reps=[t for t in sv if not t&s.cube];assert len(reps)<<s.k==s.n
  if lid in REP_ORDER:reps.sort(key=lambda t:tuple((t>>j)&1 for j in REP_ORDER[lid]))
  s.reps,s.nr,s.nb=reps,len(reps),(len(reps)+255)//256;s.nl=[min(256,s.nr-256*b)for b in range(s.nb)];s.planes=[];s.rep19=[]
  for b in range(s.nb):
   lanes=[reps[256*b+L]if L<s.nl[b]else reps[256*b]for L in range(256)];pv=planes_from_values(lanes)
   s.planes.append({j:(Z0 if pv[j]==0 else(Z1 if pv[j]==ONE else dyn(pv[j])))for j in MB_S if not(s.cube>>j)&1})
   s.rep19.append([pack19(t)|(1<<31)for t in lanes])
  s.dyn=[sum(1 for p in P.values()if p.c is None)for P in s.planes]
  if s.k==4:s.nr*=2;s.nb=2;s.nl*=2;s.planes+=s.planes;s.dyn*=2;s.k=3;s.rep19.append([pack19(t|0x80)|(1<<31)for t in lanes])
  s.compile_w6()
 def swp(s,sw):
  u=set()
  for b in(2*sw,2*sw+1):
   if b<s.nb:
    u|={j for j,p in s.planes[b].items()if p.c!=0}
    if s.planes[b][18].c!=0:u.add(19)
  return 3+len(u)
 def spl(s,b):return s.dyn[b]+2
 def compile_w6(s):
  s.w6p={};s.w6ops={};s.combp={};s.combops={};s.sp_dyn=[]
  qi={j:i for i,j in enumerate(MB_NZ)};ci={j:len(MB_NZ)+i for i,j in enumerate(range(6,32))}
  ki={j:len(MB_NZ)+26+i for i,j in enumerate(KZB)};bi=len(MB_NZ)+26+len(KZB)
  for b in range(s.nb):
   dj=[j for j in sorted(s.planes[b])if s.planes[b][j].c is None];s.sp_dyn.append(dj);si={j:bi+i for i,j in enumerate(dj)}
   for nw1 in(False,True):
    def fw(nw1=nw1,b=b,si=si):
     znq={j:dyn(0,0,qi[j])if j in qi else Z0 for j in range(32)};zCB={j:dyn(0,0,ci[j])for j in range(6,32)};zKZ={j:dyn(0,0,ki[j])for j in KZB}
     SP={j:(pl if pl.c is not None else dyn(0,0,si[j]))for j,pl in s.planes[b].items()}
     for bb in CUBE_CAND:
      if(s.cube>>bb)&1:SP[bb]=Z1 if(b and bb==7)else Z0
     st0,st1=w6_batch_v2(SP,znq,zCB,zKZ,s.lid,nw1);return list(st0)+(list(st1)if nw1 else[])
    pr=_comp(bi+len(dj),fw);s.w6p[(b,nw1)]=pr;s.w6ops[(b,nw1)]=len(pr.ops)
   fl=s.w6p[(b,True)].flips;assert s.w6p[(b,False)].flips==fl[:6]
   for sid,fl6 in((0,fl[:6]),(1,fl[6:])):
    s.combp[(b,sid)]=[];s.combops[(b,sid)]=[]
    for s3 in range(8):
     pr=_comp(6,lambda s3=s3,fl6=fl6:[f6_comb_static(dyn(0,fl6[0],0),s3,*(dyn(0,fl6[i],i)for i in range(1,6)))])
     s.combp[(b,sid)].append(pr);s.combops[(b,sid)].append(len(pr.ops))
class Env:
 def __init__(s):
  s.Lt=setup_l();s.lid=[int(c)for c in LISTID];s.lists={};s.rep={}
  s.cls=[dict(c7=c7,base=base,base19=pack19(base),mask=mask,n=n,lid=s.lid[ci])for ci,(c7,base,mask,n)in enumerate(CLASSES)]
  for ci,l in enumerate(s.lid):s.rep.setdefault(l,ci)
  c7s=[c['c7']for c in s.cls];pv=planes_from_values(c7s+[c7s[0]]*(256-NCLS))
  s.C7_raw=[pv[j]for j in C7_DYN_BITS]
  assert[j for j in range(32)if pv[j]not in(0,ONE)]==C7_DYN_BITS and sum(1<<j for j in range(32)if pv[j]==ONE)==C7_CONST
  ctb=[j for j in range(32)if j!=3]
  def ff7():
   C7p=[Z0]*32;Tp=[Z0]*32
   for i,j in enumerate(C7_DYN_BITS):C7p[j]=dyn(0,0,i)
   for i,j in enumerate(ctb):Tp[j]=dyn(0,0,len(C7_DYN_BITS)+i)
   W=add(C7p,Tp,need=set(NEEDF7));return[force(f7_test({j:W[j]for j in NEEDF7}))]
  s.F7_prog=_comp(len(C7_DYN_BITS)+len(ctb),ff7);assert len(s.F7_prog.ops)==F7_OPS
  s.build_r16();s.P_FPRE,s.valid_u=compile_fpre(s.FIRST,s.SECOND)
 def getlist(s,lid):
  if lid not in s.lists:c7,base,mask,_=CLASSES[s.rep[lid]];s.lists[lid]=ListData(mask,sorted(a^base for a in class_members(c7,base,mask)),lid)
  return s.lists[lid]
 def members(s,ci):return[s.cls[ci]['base']|x for x in s.getlist(s.lid[ci]).s]
 def build_r16(s):
  s.LC={};s.VA={};s.FIRST=[0]*32768;s.SECOND=[0]*512
  ML,VL,MM,VM=E16M&0x1ff,E16V&0x1ff,(E16M>>9)&0x7fff,(E16V>>9)&0x7fff;EVM=[e for e in range(32768)if(e&MM)==VM]
  for l in FEASIBLE_L:
   L=s.Lt[l];tx=L['tx'];a12,a13,a14,a15=(tx[0][i]for i in(12,13,14,15))
   c=s.LC[l]=dict(C=L['C16'],cxA=(-a12+S0(a15)+MAJ(a15,a14,a13))&M32,Ex15=tx[1][15],Ax15=a15)
   s.VA[l]=0x20000000|(a15&0x02000000);Clo,Chi,Al,Am0=c['C']&0x1ff,c['C']>>9,c['cxA']&0x1ff,c['cxA']>>9;los={};his={}
   for lo in range(512):
    t=lo+Clo;el=t&0x1ff;tA=el+Al;Alo=tA&0x1ff
    if(el&ML)==VL and not((el^c['Ex15'])&0x10):los[lo]=(t>>9,tA>>9,(Alo>>6)&1,(Alo>>8)&1)
   for st in sorted(set(los.values())):
    cin,cA,a6,a8=st;wA=(((~a15>>15)&1)<<6)|(((a15>>23)&1)<<14)|((a6^1)<<9)|(a8<<8);ms=[]
    for m in sorted((e-Chi-cin)&0x7fff for e in EVM):
     e=(m+Chi+cin)&0x7fff;v=e+Am0+cA
     if(v&0x4340)==wA and(v>>11^v)&1:ms.append(m)
    if ms:his[st]=ms
   assert len(his)<=2
   for idx,(st,ms)in enumerate(his.items()):
    b=1<<(32*idx+l)
    for lo,state in los.items():
     if state==st:s.SECOND[lo]|=b
    for m in ms:s.FIRST[m]|=b
  assert sum(bool(w)for w in s.FIRST)==2207
 def filt_mid(s,f,mid):T=f&s.SECOND[mid];T|=T>>32;return T&M32
 def filt(s,u):return s.filt_mid(s.FIRST[(u>>9)&0x7fff],u&0x1ff)
 def exact(s,u,l):c=s.LC[l];e=u+c['C'];A=e+c['cxA'];return((e&0x40000000)|((A&0x22000000)^s.VA[l]))==0,EX_OPS
def r16_ref(E_,u,l):e=(E_.LC[l]['C']+u)&M32;return(e&E16M)==E16V and row16_ok(E_.Lt[l],e)
_ENV0=Env();F_PRE_OPS=len(_ENV0.P_FPRE.ops)
POST_U_256=Fr(F_PRE_OPS+TR_OUT16+TR_OUT8+46)+Fr(16)*P_NZ16*Fr(4)+Fr(256)*P_FPRE*Fr(8)+Fr(256)*P_FPRE_FIRST15*Fr(13)
POST_U_MAX_256=F_PRE_OPS+TR_OUT16+TR_OUT8+46+64+256*21
FLAT_BATCH_OPS=Fr(TR_IN22+K_FLAT)+POST_U_256;C_FLAT_PER_G=FLAT_BATCH_OPS/Fr(256)
def _cube_u_tables():
 ce={};cm={}
 for I in(1,4,5,8,9,12,13):
  m=1<<bin(I).count('1');iis=subsets(I);cus=subsets(0xd^I);tc4=tec=den=mc4=mec=0
  for cu in cus:
   for e0l in range(16):
    blo=2+e0l+cu;c4v=sorted({(blo+ii)>>4 for ii in iis});c42=len(c4v)-1
    for cl in range(16):
     eci=sum(len({(((blo+ii)&0xf)+cl)>>4 for ii in iis if((blo+ii)>>4)==v})-1 for v in c4v)
     tc4+=c42;tec+=eci;den+=1
     if c42*K_C4+eci*K_ECI>mc4*K_C4+mec*K_ECI:mc4,mec=c42,eci
  ce[I]=Fr(TR_IN19+BATCH_SC+K_COM+K_E0+K_C4)+Fr(tc4,den)*(K_E0I+K_C4)+Fr(tec,den)*K_ECI+m*(K_STEP+STEP_SC)
  cm[I]=TR_IN19+BATCH_SC+K_COM+K_E0+K_C4+mc4*(K_E0I+K_C4)+mec*K_ECI+m*(K_STEP+STEP_SC)
 return ce,cm
CUBE_EXP,CUBE_MAX=_cube_u_tables()
C_CUBE_PER_G={I:(CUBE_EXP[I]+(1<<bin(I).count('1'))*POST_U_256)/Fr(256<<bin(I).count('1'))for I in CUBE_EXP}
class Mc:
 def __init__(s):s.n=0;s.cat={};s.cnt={}
 def add(s,c,k):s.n+=k;s.cat[c]=s.cat.get(c,0)+k
 def count(s,c,k=1):s.cnt[c]=s.cnt.get(c,0)+k
def scan_parts(mc,cat,plane,per_lane,fix=None):
 fix=SCAN_FIX if fix is None else fix;out=[]
 for r in range(4):
  part=(plane>>(64*r))&M64
  for sh,w in PARTCH:
   c=(part>>sh)&((1<<w)-1)
   while c:out.append((r,sh+(c&-c).bit_length()-1));c&=c-1
 mc.add(cat,math.ceil(fix)+per_lane*len(out));return out
def u_ref(cv,a0):
 Ar={-1:cv[0],-2:cv[1],-3:cv[2],-4:cv[3],0:a0};Er={-1:cv[4],-2:cv[5],-3:cv[6],-4:cv[7]}
 Er[0]=(Ar[0]+Ar[-4]-S0(Ar[-1])-MAJ(Ar[-1],Ar[-2],Ar[-3]))&M32
 W0=(Er[0]-Ar[-4]-Er[-4]-S1(Er[-1])-CH(Er[-1],Er[-2],Er[-3])-K[0])&M32
 Er[1]=(A1+Ar[-3]-S0(a0)-MAJ(a0,Ar[-1],Ar[-2]))&M32
 W1=(Er[1]-Ar[-3]-Er[-3]-S1(Er[0])-CH(Er[0],Er[-1],Er[-2])-K[1])&M32
 return(W0+s0(W1))&M32
def u_scalar_pre(pre,a0):
 e0=(a0+pre['e0b'])&M32;w1=(pre['kap1']-S0(a0)-(a0&pre['x12'])-S1(e0)-((e0&pre['X'])^pre['Em2']))&M32
 return(e0+s0(w1)+pre['C'])&M32
def process_cv(mc,cv,env,stats,check=None,only=None):
 found=[];x,am2=cv[0],cv[1];mc.add('ct',2+tc(L_CT)+len(C7_DYN_BITS));T=tpl_int((C7_CONST-x)&M32,L_CT)
 plane=env.F7_prog.run(env.C7_raw+[T[j]for j in range(32)if j!=3])[0]&((1<<NCLS)-1);mc.add('ct',F7_OPS+1)
 if check:check('classes',cv,None,plane)
 if only is not None:plane&=sum(1<<c for c in only);mc.add('ct',1)
 if not plane:return found
 cls=[64*r+i for r,i in scan_parts(mc,'ct',plane,CLS_LANE,scan_fix(NCLS))];stats['classes']=stats.get('classes',0)+len(cls)
 if not cls:return found
 cb=(C6-am2)&M32;q=A1^x;q_eff=A1_EFF^x;CB2=(cb+(A1&x))&M32;KXA=(K3C-AA+x)&M32;mc.add('fb',FB_DET_V2)
 Tq=tpl_int(q_eff,L_Q);q_in=[Tq[j]for j in MB_NZ];pre=cv_pre(Mach(),cv)
 ze,zx,zX,zEm,zk,zC=tpl_int(pre['e0b'],L_32),tpl_int(pre['x12'],L_32),tpl_int(pre['X'],L_32),tpl_int(pre['Em2'],L_32),tpl_int((pre['kap1']+3)&M32,L_32),tpl_int(pre['C'],L_24)
 ce_hi,cx_hi,cX_hi,cEm_hi,ckp,cC_hi=[ze[j]for j in range(4,32)],[zx[j]for j in range(4,32)],[zX[j]for j in range(4,32)],[zEm[j]for j in range(4,32)],[zk[j]for j in range(32)],[zC[j]for j in range(4,24)]
 cfl=[ze[j]for j in range(32)]+[zx[j]for j in range(32)]+[zX[j]for j in range(32)]+[zEm[j]for j in range(32)]+ckp+[zC[j]for j in range(24)]
 e0b_lo,c_lo=pre['e0b']&0xf,pre['C']&0xf;gset=set();stats['goodset']=gset;buckets={};flat_b=[[],0,0]
 def run_post(U24,vm,buf32,is_flat,cu_ii):
  pm=env.P_FPRE.run(U24)[0];mc.add('postu',F_PRE_OPS)
  if vm!=ONE:pm&=vm;mc.add('postu',2)
  W16,W8=tr_out16(U24[8:24]),tr_out8(U24[0:8]);mc.add('postu',TR_OUT16+TR_OUT8+46)
  mc.count('fpre_lanes',vm.bit_count());mc.count('fpre_pass',pm.bit_count())
  if check:
   for p in range(256):
    if(vm>>p)&1:
     pk=(buf32[p&31]>>(32*(p>>5)))&0x3fffff;a0=unpack22(pk)if is_flat else unpack19(pk,cu_ii)
     check('u24',cv,(a0,sum(((U24[j]>>p)&1)<<j for j in range(24))),(pm>>p)&1)
  for j in range(16):
   sh16=16*j;c16=(pm>>sh16)&0xffff
   if not c16:continue
   mc.add('postu',4)
   for ih,byte in((0,c16&0xff),(1,c16>>8)):
    b,bk,sh8=byte,8*ih,sh16+8*ih
    while b:
     idx=SCAN8[b];b=SUCC8[b];w=W16[bk+idx];f=env.FIRST[(w>>(sh16+1))&0x7fff];mc.add('postu',8)
     if not f:continue
     mc.count('fpre_first15_pass');mc.add('postu',13)
     G=env.filt_mid(f,(((w>>sh16)&1)<<8)|((W8[idx]>>sh8)&0xff))
     if not G:continue
     p=sh16+bk+idx;pk=(buf32[p&31]>>(32*(p>>5)))&0x3fffff
     a0=unpack22(pk)if is_flat else unpack19(pk,cu_ii);u=u_scalar_pre(pre,a0)
     if check:check('filt',cv,(a0,u),G)
     mc.add('surv',SURV_FIX_V2);mc.count('survlanes');ls=[]
     for l in FEASIBLE_L:
      if(G>>l)&1:
       ok,ops=env.exact(u,l);mc.add('surv',SURV_LANE+ops);mc.count('survl')
       if ok:ls.append(l)
     if ls:
      stats['r16']=stats.get('r16',0)+1;mc.count('r16_pass');mc.add('rare',1+RARE_LOOKUP+RECOMP)
      w6,w7=recompute_w67(Mach(),a0,x,am2);r=step3b(mc,cv,a0,w6,w7,ls,env.Lt)
      if r:found.append((a0,r))
 def mk_vm(n):return ONE if n==256 else sum(1<<(32*(i&7)+(i>>3))for i in range(n))
 def run_cube(I,cu,buf32,nr):
  iis=gray_subsets(I);blo=2+e0b_lo+cu;rep19,tops=transpose_in(buf32,19);assert tops==TR_IN19;mc.add('ubatch',TR_IN19+BATCH_SC+K_COM)
  co=UKER['com'].run(rep19+cx_hi+ckp);nS0v,A0I=list(co[:9]),co[9:]
  for bb in(1,4,8):
   if cu&bb:
    for si in S0_FLIP_IDX[bb]:nS0v[si]^=ONE
  c4v=sorted({(blo+ii)>>4 for ii in iis});E0_0=UKER['e0'].run(rep19+ce_hi+[ONE if c4v[0]else 0]);mc.add('ubatch',K_E0);E0m={c4v[0]:E0_0}
  if len(c4v)==2:E0m[1]=UKER['e0i'].run(E0_0);mc.add('ubatch',K_E0I)
  brm={}
  for v in c4v:
   cecs=sorted({(((blo+ii)&0xf)+c_lo)>>4 for ii in iis if((blo+ii)>>4)==v})
   c4o=UKER['c4'].run(E0m[v]+A0I+cX_hi+cEm_hi+cC_hi+[ONE if cecs[0]else 0]);mc.add('ubatch',K_C4);ecm={cecs[0]:c4o[44:]}
   if len(cecs)==2:ecm[1]=UKER['eci'].run(c4o[44:]);mc.add('ubatch',K_ECI)
   brm[v]=(c4o[:12],c4o[12:44],ecm)
  vm=mk_vm(nr);prev=0
  for idx_i,ii in enumerate(iis):
   if idx_i:
    for si in S0_FLIP_IDX[prev^ii]:nS0v[si]^=ONE
   prev=ii;nS1h,INVS,ecm=brm[(blo+ii)>>4];e0l=(blo+ii)&0xf;cu_ii=cu|ii
   plo=31-(((cu_ii|2)&pre['x12'])&0xf)-(((e0l&pre['X'])^pre['Em2'])&0xf);ecl=(e0l+c_lo)&0xf
   U24=UKER['step'].run(INVS+nS0v+nS1h+ecm[(e0l+c_lo)>>4]+[ONE if(e0l>>j)&1 else 0 for j in range(4)]+[ONE if(plo>>j)&1 else 0 for j in range(5)]+[ONE if(ecl>>j)&1 else 0 for j in range(4)])
   mc.add('ubatch',K_STEP+STEP_SC);run_post(U24,vm,buf32,False,cu_ii)
  mc.count('cube_batches')
 def run_flat(buf32,nl):
  v22,tops=transpose_in(buf32,22);assert tops==TR_IN22;mc.add('ubatch',TR_IN22+K_FLAT)
  run_post(UKER['flat'].run(v22+cfl),mk_vm(nl),buf32,True,0);mc.count('flat_batches')
 def push_fl(w22s):
  flat_b[1]=((flat_b[1]<<32)|w22s)&ONE;flat_b[2]+=1
  if flat_b[2]==8:
   mc.add('gather',5);flat_b[0].append(flat_b[1]&CLEAR_BIT31_8);flat_b[1]=flat_b[2]=0
   if len(flat_b[0])==32:run_flat(flat_b[0],256);flat_b[0]=[]
 def push_cb(key,reps):
  bk=buckets.get(key)
  if bk is None:bk=[[],0,0];buckets[key]=bk
  bk[1]=((bk[1]<<32)|reps)&ONE;bk[2]+=1
  if bk[2]==8:
   mc.add('gather',5);bk[0].append(bk[1]&CLEAR_BIT31_8);bk[1]=bk[2]=0
   if len(bk[0])==32:run_cube(key[0],key[1],bk[0],256);bk[0]=[]
 ub0=mc.cat.get('ubatch',0)+mc.cat.get('postu',0);by_Icu={};fl_tot=0
 for ci in cls:
  c=env.cls[ci];lid=c['lid'];lst=env.getlist(lid);base,b19=c['base'],c['base19'];L3=0xd
  KZ=(KXA-(base&FA))&M32;CB3=CB3_of(CB2,base,q,KZ,lid,L3);I=(q&L3)|(CB3&1);Q0=L3^I;m=1<<bin(I).count('1')
  cus=[cu for cu in subsets(Q0)if cu];cb6,s30=CB3&0x3e,(CB3>>1)&7
  maxs,mins=2*(Q0&1)+(Q0&12),min((2*(cu&1)+(cu&12)for cu in cus),default=99);nw1=(Q0!=0)and(cb6<maxs)
  mc.add('cprep',cprep_ops());Tcb,Tkz=tpl_int(CB3,L_CB6),zNKZt_int(KZ);cin=q_in+[Tcb[j]for j in range(6,32)]+[Tkz[j]for j in KZB]
  def gath(pv,cu,nl,b):
   nonlocal fl_tot
   b22=b19|(cu3_of(cu)<<19)if m==1 else b19;key=(I,cu)
   for r,i in scan_parts(mc,'scan',pv,SCAN_LANE,scan_fix(nl)):
    rs=lst.rep19[b][64*r+i]^b22;mc.add('gather',4);mc.count('reps')
    if m==1:
     fl_tot+=1;stats['pairs']=stats.get('pairs',0)+1
     if check:gset.add((ci,unpack22(rs&0x3fffff)))
     push_fl(rs)
    else:
     by_Icu[key]=by_Icu.get(key,0)+1;stats['pairs']=stats.get('pairs',0)+m
     if check:
      r19=rs&0x7ffff
      for ii in subsets(I):gset.add((ci,unpack19(r19,cu|ii)))
     push_cb(key,rs)
  wst={};m0nz={}
  for sw in range((lst.nb+1)//2):
   mc.add('sweep',lst.swp(sw))
   for b in(b for b in(2*sw,2*sw+1)if b<lst.nb):
    mc.add('sweep',lst.spl(b));w6o=lst.w6p[(b,nw1)].run(cin+[lst.planes[b][j].v for j in lst.sp_dyn[b]]);mc.add('w6',lst.w6ops[(b,nw1)]+1+(lst.nl[b]<256))
    mnl=(1<<lst.nl[b])-1;m0nz[b]=(w6o[0]&mnl)!=0;wst[b]=(w6o[:6],w6o[6:]if nw1 else None)
    if not nw1 and lst.nl[b]<256:
     sv=lst.combops[(b,0)][s30]+float(scan_fix(lst.nl[b]))+(12+sum(RUN_CU_V2+lst.combops[(b,0)][((cb6-(2*(cu&1)+(cu&12)))>>1)&7]+float(scan_fix(lst.nl[b]))+1 for cu in cus)if cus else 0)
     mc.count('m0_tot_p');mc.count('m0_nz_p',int(m0nz[b]));mc.count('m0_S_p',int(round(sv*100)));mc.count('m0_Snz_p',int(round(sv*100))*int(m0nz[b]))
    if m0nz[b]:
     pv=lst.combp[(b,0)][s30].run(w6o[:6])[0]&mnl;mc.add('w6',lst.combops[(b,0)][s30])
     if check:check('plane',cv,(ci,b,0),pv)
     gath(pv,0,lst.nl[b],b)
    elif check:check('plane',cv,(ci,b,0),0)
    if cus and(nw1 or m0nz[b]):mc.add('spill',6 if(not nw1 or cb6<mins)else 12)
  if cus:
   for b in range(lst.nb):
    if not nw1 and not m0nz[b]:
     if check:
      for cu in cus:check('plane',cv,(ci,b,cu),0)
     continue
    mc.add('spill',6 if(not nw1 or cb6<mins)else 12);mnl=(1<<lst.nl[b])-1;st0,st1=wst[b]
    for cu in cus:
     sv_=2*(cu&1)+(cu&12);b6=int(cb6<sv_);s3c=((cb6-sv_)>>1)&7;mc.add('runs',RUN_CU_V2)
     pv=lst.combp[(b,b6)][s3c].run(st1 if b6 else st0)[0]&mnl;mc.add('w6',lst.combops[(b,b6)][s3c]+(lst.nl[b]<256))
     if check:check('plane',cv,(ci,b,cu),pv)
     gath(pv,cu,lst.nl[b],b)
 for (I,cu),(ws,acc,na)in buckets.items():
  rem=8*len(ws)+na
  if not rem:continue
  mc.add('ubatch',10)
  if rem>=T_OPT[I]:
   if na:ws.append(acc&CLEAR_BIT31_8)
   ws+=[0]*(32-len(ws));run_cube(I,cu,ws,rem)
  else:
   iis=subsets(I);rrem=[(w>>(32*k))&0x7ffff for w in ws for k in range(8)]+[(acc>>(32*(na-1-k)))&0x7ffff for k in range(na)]
   for r19 in rrem:
    for ii in iis:mc.add('ubatch',int(UNPACK_PEN));push_fl(r19|(cu3_of(cu|ii)<<19)|(1<<31))
 if flat_b[0]or flat_b[2]:
  rf=8*len(flat_b[0])+flat_b[2];mc.add('ubatch',10)
  if flat_b[2]:flat_b[0].append(flat_b[1]&CLEAR_BIT31_8)
  flat_b[0]+=[0]*(32-len(flat_b[0]));run_flat(flat_b[0],rf)
 ideal=fl_tot*float(C_FLAT_PER_G)+sum(cnt*(1<<bin(I).count('1'))*float(C_CUBE_PER_G[I])for(I,_),cnt in by_Icu.items())
 mc.count('tail_extra_x100',int(round(((mc.cat.get('ubatch',0)+mc.cat.get('postu',0))-ub0-ideal)*100)))
 return found
def online_trial(rng,env,max_fb=64,sample=12,ncls=3,uncond_fb=64):
 bad=dict(cls=0,plane=0,goodset=0,addr=0,row16=0,cells=0);st={};mc=Mc();fp=[]
 def check(kind,cv,a,b):
  if kind=='classes':bad['cls']+=sum(((b>>c)&1)!=int(F7((env.cls[c]['c7']-cv[0])&M32))for c in range(NCLS))+int((b>>NCLS)!=0)
  elif kind=='plane':
   ci,bi,cc=a;lst=env.getlist(env.cls[ci]['lid']);base=env.cls[ci]['base'];four=lst.cube>0xd
   for L in range(256):
    rep=(lst.reps[L]if four else lst.reps[256*bi+L])if L<lst.nl[bi]else lst.reps[0]
    bad['plane']+=((b>>L)&1)!=(int(F6(w6of(base|rep|(0x80 if four and bi else 0)|cc,cv[0],cv[1])))if L<lst.nl[bi]else 0)
  elif kind=='u24':
   a0,u24=a;ur=u_ref(cv,a0);bad['addr']+=u24!=(ur&0xffffff)
   if not b:bad['row16']+=int(env.filt(ur)!=0)
  else:
   a0,u=a;G=b;bad['addr']+=u!=u_ref(cv,a0)
   for l in FEASIBLE_L:r=r16_ref(env,u,l);bad['row16']+=(r and not(G>>l)&1)or bool((G>>l)&1 and env.exact(u,l)[0])!=r
 for _ in range(max_fb):
  w=first_block(Mach(),rng);cv=compress(IV,w);st['fb']=st.get('fb',0)+1;mc.add('fixed',30+CTRL_FB+FB_SKIP)
  pc=[c for c in range(NCLS)if F7((env.cls[c]['c7']-cv[0])&M32)]
  if not pc:mc.add('fixed',CT_DET);continue
  use=pc[:ncls];st['m0']=w;process_cv(mc,cv,env,st,check,use)
  want={(c,a0)for c in use for a0 in env.members(c)if F6(w6of(a0,cv[0],cv[1]))};got=st['goodset'];bad['goodset']+=want!=got
  for c,a0 in sorted(got)[:2]:
   wx,wy=words_from_cv(cv,a0)
   if not(inF(wx[7],D7,T7)and inF(wx[6],D6,T6)and F7((c7of(a0)-cv[0])&M32)):bad['cells']+=1
   if len(fp)<sample:
    for l in range(32):
     (x14,x15),(y14,y15)=lstar(l);tx,ty=trace(cv,wx+[x14,x15],16),trace(cv,wy+[y14,y15],16)
     if not all(row_ok(tx,ty,i,i not in(6,7))for i in range(-4,16)):bad['cells']+=1
    fp.append((wx,wy))
  break
 up=uh=0
 for _ in range(uncond_fb):
  w=first_block(Mach(),rng);cv=compress(IV,w);T=tpl_int((C7_CONST-cv[0])&M32,L_CT)
  pl=env.F7_prog.run(env.C7_raw+[T[j]for j in range(32)if j!=3])[0]&((1<<NCLS)-1)
  check('classes',cv,None,pl);up+=pl.bit_count();uh+=pl!=0
 if fp:fp[0]=(st['m0'],)+fp[0]
 obs=dict(uncond_first_blocks=uncond_fb,uncond_class_passes=up,uncond_blocks_with_pass=uh,first_blocks=st.get('fb',0),classes=st.get('classes',0),good_pairs=st.get('pairs',0),
  survivors=mc.cnt.get('survl',0),counted_ops=mc.n,class_lane_mismatches=bad['cls'],pass_lane_mismatches=bad['plane'],goodset_mismatches=bad['goodset'],
  address_mismatches=bad['addr'],row16_mismatches=int(bad['row16']),cell_mismatches=bad['cells'])
 return(fp[0]if fp else None),obs
def ladder_trial(rng,env,nblk=4,scan=3000):
 names=('w6','lo','mid','r16');lv={k:[0,0,0,0]for k in names};blocks=classes=0;keep=None
 for _ in range(scan):
  w=first_block(Mach(),rng);cv=compress(IV,w);x,am2=cv[0],cv[1];pc=[c for c in range(16)if F7((env.cls[c]['c7']-x)&M32)]
  if len(pc)<2:continue
  blocks+=1;classes+=len(pc);nv=0;S=dict.fromkeys(names,0);keep=w
  for c in pc[:4]:
   for a0 in env.members(c):
    nv+=1
    if not F6(w6of(a0,x,am2)):continue
    S['w6']+=1;u=u_ref(cv,a0)
    if not env.FIRST[(u>>9)&0x7fff]:continue
    S['lo']+=1;G=env.filt(u)
    if not G:continue
    S['mid']+=1
    if any(env.exact(u,l)[0]for l in FEASIBLE_L if(G>>l)&1):S['r16']+=1
  prev=nv
  for k in names:v=lv[k];v[0]+=prev;v[1]+=S[k];v[2]+=S[k]*(S[k]-1)//2;v[3]+=prev*(prev-1)//2;prev=S[k]
  if blocks>=nblk:break
 obs=dict(first_blocks=blocks,classes=classes,w6_cand=lv['w6'][0],w6_candpairs=lv['w6'][3])
 for k in names:obs.update({k+'_pass':lv[k][1],k+'_copairs':lv[k][2]})
 return keep,obs
def ladder_witness(m0):
 a=m0+bytes(64);da=digest(a)
 for i in range(1,4096):
  b=m0+bytes(60)+struct.pack('>I',i)
  if(digest(b)[-1]^da[-1])&15==0:return a,b
def detect(env,cv,mx,my,c,a0):
 mc=Mc();fnd=process_cv(mc,cv,env,{},None,[c])
 return int(any(f[0]==a0 and f[1][1]==mx and f[1][2]==my for f in fnd)),mc.n
ORG_KEYS=('runs176','runs194','runs216','runs225','runs256','runs','pass_fbs','m0_tot_p','m0_nz_p','m0_S_p','m0_Snz_p','tail_extra_x100','fpre_lanes','fpre_pass','fpre_first15_pass','r16_pass')
def run_request(req):
 env=_ENV0;eid=req['experiment_id'];out=[];m4=[]
 for tr in req['trials']:
  t=tr['trial'];rng=Shake(eid+'|'+tr['seed']);rec=dict(trial=t,message_a_hex=None,message_b_hex=None)
  if eid.startswith('a0-sfs')and t<128:
   r=sfs_trial(rng,env.Lt,(7*t)%NCLS,env,pat=t%8)
   if r:
    cv,mx,my,obs=r
    if t<16:obs['detected_by_counted_program'],obs['counted_ops']=detect(env,cv,mx,my,obs['class_index'],env.members(obs['class_index'])[obs['variant_index']])
    rec['message_a_hex']=struct.pack('>24I',*(cv+mx)).hex();rec['message_b_hex']=struct.pack('>24I',*(cv+my)).hex();rec['observations']=obs
  elif eid.startswith('a0-online')and t<8:
   pair,obs=online_trial(rng,env);rec['observations']=obs
   if pair and sum(obs[k]for k in('class_lane_mismatches','pass_lane_mismatches','goodset_mismatches','address_mismatches','row16_mismatches','cell_mismatches'))==0:
    m0,wx,wy=pair;(x14,x15),(y14,y15)=lstar(13)
    rec['message_a_hex']=struct.pack('>32I',*(m0+wx+[x14,x15])).hex();rec['message_b_hex']=struct.pack('>32I',*(m0+wy+[y14,y15])).hex()
  elif eid.startswith('h3-ladder')and t<16:
   w,obs=ladder_trial(rng,env);rec['observations']=obs
   if obs['r16_copairs']:a,b=ladder_witness(struct.pack('>16I',*w));rec['message_a_hex']=a.hex();rec['message_b_hex']=b.hex()
  elif eid.startswith(('h1-cv1','h3-cowpass'))and t<100:
   n=[0]*6
   if not m4:m4.extend(env.members(0)[:4])
   for i in range(150):
    d=hashlib.shake_256((tr['seed']+str(i)).encode()).digest(64);cv=compress(IV,[int.from_bytes(d[j:j+4],'big')for j in range(0,64,4)]);x=cv[0]
    p=F7((env.cls[0]['c7']-x)&M32);k=sum(F6(w6of(a,x,cv[1]))for a in m4)
    n[0]+=1;n[1]+=p;n[2]+=k;n[3]+=k>1;n[4]+=p*(k>0);n[5]+=p*k
   rec['observations']=dict(zip(('blocks','w7','w6','coW6','w7_and_w6','w7_w6_pairs'),n))
  elif eid.startswith('h6-orgstat')and t<64:
   n=[0]*len(ORG_KEYS);fixmap={scan_fix(nl):nl for nl in(176,194,216,225,256)};sv=globals()['scan_parts']
   def wrapped(mc,cat,plane,per_lane,fix=None):
    r=sv(mc,cat,plane,per_lane,fix)
    if cat=='scan':idx={176:0,194:1,216:2,225:3,256:4}[fixmap[SCAN_FIX if fix is None else fix]];n[idx]+=len(r);n[5]+=len(r)
    return r
   globals()['scan_parts']=wrapped
   try:
    for i in range(20):
     d=hashlib.shake_256((tr['seed']+str(i)).encode()).digest(64);cv=compress(IV,[int.from_bytes(d[j:j+4],'big')for j in range(0,64,4)])
     mc=Mc();st={};process_cv(mc,cv,env,st)
     if st.get('classes',0)>0:
      n[6]+=1
      for j_,k_ in enumerate(ORG_KEYS[7:]):n[7+j_]+=int(mc.cnt.get(k_,0))
   finally:globals()['scan_parts']=sv
   rec['observations']=dict(zip(ORG_KEYS,n))
  out.append(rec)
 return dict(schema_version=1,trials=out)
def LST(lid):return _ENV0.getlist(lid)
def lid_types():return[(int(l),LISTID.count(l))for l in sorted(set(LISTID))]
def class_costs(lid,rho_p=RHO_A_P):
 L=LST(lid);nb=L.nb;nsw=(nb+1)//2;tot=mx=Fr(0)
 for Q0 in subsets(0xd):
  wq=Fr(1 if Q0&1 else 3,16);cus=[cu for cu in subsets(Q0)if cu];maxs,mins=2*(Q0&1)+(Q0&12),min((2*(cu&1)+(cu&12)for cu in cus),default=99)
  for cb5 in range(32):
   cb6,s30=2*cb5,cb5&7;nw1=(Q0!=0)and(cb6<maxs);base_c=Fr(cprep_ops())+sum(L.swp(sw)for sw in range(nsw));ce=cm=base_c
   for b in range(nb):
    rho=(RHO_A_256 if L.nl[b]==256 else rho_p)if not nw1 else Fr(1);fixb=L.spl(b)+L.w6ops[(b,nw1)]+1+(L.nl[b]<256)
    ce+=fixb+rho*(L.combops[(b,0)][s30]+scan_fix(L.nl[b]));cm+=fixb+L.combops[(b,0)][s30]+scan_max(L.nl[b])
    if Q0!=0:
     sp=6 if(not nw1 or cb6<mins)else 12;ce+=rho*2*sp;cm+=2*sp
     for cu in cus:
      sv_=2*(cu&1)+(cu&12);b6=int(cb6<sv_);s3c=((cb6-sv_)>>1)&7;co=RUN_CU_V2+L.combops[(b,b6)][s3c]+(L.nl[b]<256)
      ce+=rho*(co+scan_fix(L.nl[b]));cm+=co+scan_max(L.nl[b])
   ce+=(1+len(cus))*P6*L.nr*GATHER_PER_REP;cm+=(1+len(cus))*L.nr*Fr(10);tot+=wq*Fr(1,32)*ce
   if cm>mx:mx=cm
 return tot,mx
P_I={0:Fr(1,16),1:Fr(3,16),4:Fr(1,16),8:Fr(1,16),5:Fr(3,16),9:Fr(3,16),12:Fr(1,16),13:Fr(3,16)}
def expected(rho_p=RHO_A_P,tail_pass=TAIL_PASS):
 ct_var=CLS_LANE*NCLS*P7;perclass=pairs=Fr(0)
 for lid,cnt in lid_types():perclass+=cnt*P7*class_costs(lid,rho_p)[0];pairs+=cnt*P7*P6*LST(lid).n
 u_post=pairs*(P_I[0]*C_FLAT_PER_G+sum(P_I[I]*C_CUBE_PER_G[I]for I in C_CUBE_PER_G))+PPASS*tail_pass
 surv=pairs*(PNZ*SURV_FIX_V2+MU*(SURV_LANE+EX_OPS))
 c3r=ROWCOMP+ROWCHECK+1;c3p=201+RECOMP+1+RARE_LOOKUP;c3l=8+2*c3r;c3t=4*c3r+15*ROWCOMP+OUTCMP+1
 rare=pairs*R16F*(c3p+c3l+Fr(1,512)*c3t);fbset=PPASS*(FB_DET_V2+CT_SCAN)
 return dict(ct_var=ct_var,fbset=fbset,perclass=perclass,u_post=u_post,surv=surv,rare=rare,g=pairs,vbar=ct_var+fbset+perclass+u_post+surv+rare)
def vmax_fb_value():
 tot=sum(cnt*class_costs(lid)[1]for lid,cnt in lid_types())+Fr((NVAR+255)//256+7)*(Fr(TR_IN22+K_FLAT)+POST_U_MAX_256+12)
 c3r=ROWCOMP+ROWCHECK+1;c3p=201+RECOMP+1+RARE_LOOKUP;c3l=8+2*c3r;c3t=4*c3r+15*ROWCOMP+OUTCMP+1
 return tot+Fr(NVAR)*(SURV_FIX_V2+NSURV*(SURV_LANE+EX_OPS))+Fr(NVAR)*Fr(11,10)*(c3p+NSURV*(c3l+c3t))+24+CLS_LANE*NCLS+FB_DET_V2+CT_SCAN
def ledger(q3_log2=Q3_LOG2,show=True,ac_log2=48,slack=SLACK,pre_ops=PRE_OPS,rho_p=RHO_A_P,tail_pass=TAIL_PASS):
 C=C_REF;ex=expected(rho_p,tail_pass);g,vbar=ex['g'],ex['vbar'];vmax_fb=vmax_fb_value()
 fl=math.floor(q3_log2);q3ex=Fr(2)**fl*Fr(math.floor(2**(q3_log2-fl)*2**40),2**40)*EXQ;getcontext().prec=60
 def mu_req(pc):
  x=Decimal('0.61')-Decimal(pc.numerator)/Decimal(pc.denominator)-Decimal(2)**-60
  return Fr(int(math.floor(-x.ln()/(Decimal(1)-(Decimal(-10.4)*Decimal(2).ln()).exp())*10**8))+1,10**8)
 pa=Fr(1,1<<24)
 def cap_bound(nfb):
  mS=nfb*vbar;t=slack*mS;var=nfb*Fr(vmax_fb)*vbar;kap=t*t/(2*(var+Fr(vmax_fb)*t/3))
  e=(-(Decimal(kap.numerator)/Decimal(kap.denominator))).exp()
  return Fr(int((e*10**30).to_integral_value(rounding='ROUND_CEILING')),10**30)
 for _ in range(8):
  XREQ=mu_req(pa);nfb=int(-(-XREQ//(g*32*q3ex)));pcap=cap_bound(nfb);pa2=Fr(math.ceil(pcap*10**8),10**8)
  if pa2==pa:break
  pa=pa2
 assert pcap<=pa and XREQ>=mu_req(pa);VMAX=math.ceil((1+slack)*nfb*vbar)
 T=Fr(2**ac_log2+AS+2**40)+Fr(nfb*SB_FB,C)+Fr(nfb*FIXED+VMAX+math.ceil(vmax_fb)+pre_ops+1600,C)+6
 TN=T*C;assert TN.denominator==1;TN=TN.numerator;tl=math.ceil(math.log2(T)*1e5)/1e5;p5=int(round(tl*100000))
 out=dict(g=float(g),vbar=float(vbar),fixed=FIXED,sb_fb=SB_FB,mu_req=float(XREQ),nfb=nfb,log2_nfb=math.log2(nfb),VMAX=VMAX,vmax_fb=float(vmax_fb),pcap_log2=math.log2(float(pcap)),
  time_log2=tl,log2_T=math.log2(T),T_num=TN,T_den=C,tight_up=TN**100000<=(2**p5)*C**100000,tight_down=TN**100000>(2**(p5-1))*C**100000,
  success_lower_bound=1-math.exp(-(1-2.0**-10.4)*float(XREQ))-float(pa)-2.0**-60,pcap_assumed=pa,
  per_fb_units=float(Fr(SB_FB,C)+Fr(FIXED,C)+vbar/C),preprocessing_log2=math.log2(2**ac_log2+AS+2**40+Fr(pre_ops,C)),
  slack=str(slack),parts={k:float(v)for k,v in ex.items()if k not in('g','vbar')})
 assert out['tight_up']and out['tight_down']and out['success_lower_bound']>0.39
 if show:
  for k,v in out.items():print('%-20s %s'%(k,v))
 return out
BYTES_PER_OP=6
def code_ops_sep():
 w6s=sum(L.w6ops[(b,False)]+L.w6ops[(b,True)]for L in map(LST,(0,1,5,6))for b in range(L.nb))
 uft=K_COM+K_E0+K_E0I+K_C4+K_ECI+K_STEP+STEP_SC+BATCH_SC+K_FLAT+F_PRE_OPS+TR_IN19+TR_IN22+TR_OUT16+TR_OUT8+250
 return w6s+64+uft,w6s,64,uft
def memory_bytes(env=None):
 env=env or _ENV0;W=32;lists=[env.getlist(l)for l in(0,1,5,6)];sl_ops,_,_,_=code_ops_sep()
 tab=dict(s_planes=sum(sum(L.dyn)for L in lists)*W,s_entries=sum(L.nb for L in lists)*256*W,sum_spill=24*W,c7_planes=len(C7_DYN_BITS)*W,
  plane_table=256*W,first15_table=32768*8,second9_table=512*8,scan_table=8192*W,succ_table=8192*W,scan8_tables=2*256*W,
  class_descriptors=NCLS*4*W,row16_constants=len(FEASIBLE_L)*4*W,z_planes=ZLOADS*W,cv_planes_and_scratch=(174+236)*W,
  rep_buffers=(6*32+32)*W,characteristic_and_Lstar=1280*W,chaining_value_constants=64*W,code=sl_ops*BYTES_PER_OP+2500*8+2048)
 return tab,sum(tab.values())
def selftest():
 rr=random.Random(1);env=_ENV0;bad=tot=a0_or=0;a0_and=M32
 for ci in range(NCLS):
  c7,base,mask,n=CLASSES[ci];mem=env.members(ci);tot+=len(mem)
  for a in mem:a0_or|=a;a0_and&=a
  bad+=len(mem)!=n or any((not in_G(a))or c7of(a)!=c7 or(a&mask)!=(a^base)or unpack19(pack19(a),a&0xd)!=a or unpack22(pack22(a))!=a for a in mem)
 assert(~(a0_or^a0_and)&M32)==A0_CONST_MASK and(a0_and&A0_CONST_MASK)==A0_CONST_VAL
 print('classes %d, variants %d (599,760), A0_CONST_MASK %#x, mismatches %d'%(NCLS,tot,A0_CONST_MASK,bad))
 print('SB_FB %d (strict 1.0 unit), FIXED %d, F7_OPS %d, F_PRE_OPS %d, K_FLAT %d, UKER %d/%d/%d/%d/%d/%d'%(SB_FB,FIXED,F7_OPS,F_PRE_OPS,K_FLAT,K_COM,K_E0,K_E0I,K_C4,K_ECI,K_STEP))
 print('F7 sampler violations',sum(not F7(draw_F7(Shake(str(rr.random()))))for _ in range(20000)))
 bad=tot=sk=bt=0
 for ci in(0,13,21,35,62,88,117,169):
  c=env.cls[ci];lid=c['lid'];lst=env.getlist(lid);base=c['base'];B=lst.cube
  for _ in range(12):
   x,am2=rr.getrandbits(32),rr.getrandbits(32);cb=(C6-am2)&M32;q=A1^x;CB2=(cb+(A1&x))&M32;KZ=(K3C-AA+x-(base&FA))&M32;CB3=CB3_of(CB2,base,q,KZ,lid,0xd)
   Q0=0xd^((q&0xd)|(CB3&1));cb6,s30=CB3&0x3e,(CB3>>1)&7;nw1=(Q0!=0)and(cb6<2*(Q0&1)+(Q0&12))
   Tq,Tcb,Tkz=tpl_int(A1_EFF^x,L_Q),tpl_int(CB3,L_CB6),zNKZt_int(KZ);cin=[Tq[j]for j in MB_NZ]+[Tcb[j]for j in range(6,32)]+[Tkz[j]for j in KZB]
   for b in range(lst.nb):
    w6o=lst.w6p[(b,nw1)].run(cin+[lst.planes[b][j].v for j in lst.sp_dyn[b]]);mnl=(1<<lst.nl[b])-1;m0v=w6o[0]&mnl
    bt+=1;sk+=int((not nw1)and m0v==0);st0,st1=w6o[:6],w6o[6:]if nw1 else None;four=B>0xd
    for cu in subsets(Q0):
     sv_=2*(cu&1)+(cu&12);b6=int(cb6<sv_);pv=lst.combp[(b,b6)][((cb6-sv_)>>1)&7].run(st1 if b6 else st0)[0]&mnl
     if(not nw1)and m0v==0 and pv!=0:bad+=1
     for L in range(lst.nl[b]):
      rep=lst.reps[L]if four else lst.reps[256*b+L];w=w6of(base|rep|(0x80 if four and b else 0)|cu,x,am2)
      if cu==0 and(w&0x3e)!=cb6:bad+=1
      tot+=1;bad+=F6(w)!=bool((pv>>L)&1)
 print('6-bit scalar-low W6 lanes %d (Case-A m0==0 empty batches %d/%d), mismatches %d'%(tot,sk,bt,bad))
 bt_=0
 for Kb,wo in((19,TR_IN19),(22,TR_IN22)):
  vs=[rr.getrandbits(Kb)for _ in range(256)];W32=[sum(vs[8*w+l]<<(32*l)for l in range(8))for w in range(32)]
  pl,ops=transpose_in(W32,Kb);assert ops==wo
  for w in range(32):
   for l in range(8):bt_+=sum(((pl[j]>>(32*l+w))&1)<<j for j in range(Kb))!=vs[8*w+l]
 uv=[rr.getrandbits(24)for _ in range(256)];Up=[sum(((uv[p]>>j)&1)<<p for p in range(256))for j in range(24)];W16,W8=tr_out16(Up[8:24]),tr_out8(Up[0:8])
 for j in range(16):
  for k in range(16):p=16*j+k;bt_+=(((W16[k]>>(16*j))&0xffff)!=(uv[p]>>8))or(((W8[k&7]>>(16*j+8*(k>>3)))&0xff)!=(uv[p]&0xff))
 print('transposes (in19=%d, in22=%d, out16=%d, out8=%d), mismatches %d'%(TR_IN19,TR_IN22,TR_OUT16,TR_OUT8,bt_))
 fn=sum(len(env.valid_u[i:i+256])-(env.P_FPRE.run([sum(((blk[L]>>j)&1)<<L for L in range(len(blk)))for j in range(24)])[0]&((1<<len(blk))-1)).bit_count()for i in range(0,len(env.valid_u),256)for blk in(env.valid_u[i:i+256],))
 print('compiled F_pre (%d ops, P_FPRE=%s): exhaustive check over all %d valid u[0..23], false negatives %d'%(F_PRE_OPS,P_FPRE,len(env.valid_u),fn))
 w0,w1=0xffe00380,0x0003f800;W1p=w0|(w1<<64);d1=W1p|(W1p<<32);s0u=(d1>>7)^(d1>>18)^(W1p>>3);s0m=s0u&(M32|(M32<<64))
 Uu=(M32+s0u+M32)>>64&M32;Um=(M32+s0m+M32)>>64&M32;assert((s0u>>32)&M32)==M32 and Uu==0xfe0078f1 and Um==0xfe0078f0
 print('live-#1 SWAR s0W carry-bug witness verified: w0=%#x w1=%#x -> hi32=0xffffffff, lane1 %#x!=%#x (eliminated by exact bit-sliced U)'%(w0,w1,Uu,Um))
 _,obs=online_trial(Shake('test|online|4'),env,max_fb=64,sample=2,ncls=3,uncond_fb=64)
 print('end-to-end online check: pairs=%d, survivors=%d, all mismatch counters=%d'%(obs['good_pairs'],obs['survivors'],sum(obs[k]for k in('class_lane_mismatches','pass_lane_mismatches','goodset_mismatches','address_mismatches','row16_mismatches','cell_mismatches'))))
 n=20000;h=sum(any(F7((c['c7']-x)&M32)for c in env.cls)for x in(rr.getrandbits(32)for _ in range(n)))
 print('first blocks with a passing class %d of %d (exact P_PASS 549066752/2^32 = %.6f), z %.2f'%(h,n,float(PPASS),float((h-n*PPASS)/math.sqrt(n*PPASS*(1-PPASS)))))
def attack(nfb,vmax,seed=None):
 env=_ENV0;rng=Shake(seed);V=f=0
 while f<nfb:
  w=first_block(Mach(),rng);cv=compress(IV,w);mc=Mc()
  for a0,(l,bx,by)in process_cv(mc,cv,env,{}):
   ma,mb=struct.pack('>32I',*(w+bx)),struct.pack('>32I',*(w+by))
   if ma!=mb and digest(ma)==digest(mb):return ma,mb
  V+=mc.n-CT_DET;f+=1
  if V>vmax:return None
 return None
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='ledger':ledger()
 elif len(sys.argv)>3 and sys.argv[1]=='attack':r=attack(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]if sys.argv[4:]else None);print('collision found'if r else'no collision (cap reached)',r)
 elif len(sys.argv)>1 and sys.argv[1]=='memory':
  tab,tot=memory_bytes()
  for k,v in tab.items():print('%-26s %9d'%(k,v))
  print('total %d bytes = 2^%.4f (limit 2^20 = %d, headroom %d B, ALL texts un-deduplicated)'%(tot,math.log2(tot),1<<20,(1<<20)-tot))
 elif len(sys.argv)>1 and sys.argv[1]=='selftest':selftest()
 else:sys.stdout.write(json.dumps(run_request(json.loads(sys.stdin.read())),separators=(',',':')))
