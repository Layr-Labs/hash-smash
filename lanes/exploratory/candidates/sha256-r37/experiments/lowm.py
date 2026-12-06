#!/usr/bin/env python3
import hashlib,json,math,os,random,struct,sys
from fractions import Fraction as Fr
from decimal import Decimal as Dec,getcontext
M32,M64,ONE=0xffffffff,(1<<64)-1,(1<<256)-1
rn,en,bc=range,enumerate,int.bit_count
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,
 0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,
 0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
R=37
_rr=lambda x,r:((x>>r)|(x<<(32-r)))&M32
S0=lambda x:_rr(x,2)^_rr(x,13)^_rr(x,22);S1=lambda x:_rr(x,6)^_rr(x,11)^_rr(x,25)
s0=lambda x:_rr(x,7)^_rr(x,18)^(x>>3);s1=lambda x:_rr(x,17)^_rr(x,19)^(x>>10)
CH=lambda x,y,z:(x&y)^(~x&z&M32);MAJ=lambda x,y,z:(x&y)^(x&z)^(y&z)
def _st(A,E,W,t):
 E[t]=(A[t-4]+E[t-4]+S1(E[t-1])+CH(E[t-1],E[t-2],E[t-3])+K[t]+W[t])&M32
 A[t]=(E[t]-A[t-4]+S0(A[t-1])+MAJ(A[t-1],A[t-2],A[t-3]))&M32
def _stW(A,E,i):return(E[i]-A[i-4]-E[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i])&M32
def _stE(A,i):return(A[i]+A[i-4]-S0(A[i-1])-MAJ(A[i-1],A[i-2],A[i-3]))&M32
def trace(cv,w16,n=R):
 A={-1-i:cv[i]for i in rn(4)};E={-1-i:cv[4+i]for i in rn(4)};W=list(w16)
 for i in rn(16,max(n,16)):W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M32)
 for i in rn(n):_st(A,E,W,i)
 return A,E,W
def compress(cv,w16):A,E,_=trace(cv,w16);return[(c+o)&M32 for c,o in zip(cv,[A[R-1],A[R-2],A[R-3],A[R-4],E[R-1],E[R-2],E[R-3],E[R-4]])]
def digest(msg):
 m=msg+b'\x80'+b'\x00'*((55-len(msg))%64)+struct.pack('>Q',8*len(msg));h=IV
 for k in rn(0,len(m),64):h=compress(h,list(struct.unpack('>16I',m[k:k+64])))
 return struct.pack('>8I',*h)
CHA={6:'=nu',7:'==========n====n====n======n',10:'======u===========u',11:'====u=====u=========u=n====u==n',12:'=nu',13:'====u=========u=u=======n==u',14:'======u=n=======n',16:'==u'}
CHE={4:'000',5:'111=0=====1==0=====01===++01',6:'uuu=1011=00=10111=0111=0++1011',7:'10n=u01001n00n00010nu110unuu0001',8:'011=1n+1=n11u1101=001u1u1010=u=1',
 9:'1=0110+=001=1100=+110100111u=0=+',10:'10n001u110101==01+u1101011=1110+',11:'=01un000011101=n0n0u1uu101011u1u',12:'01101uuuuunu010110110n1u0u0uu0n0',
 13:'0+10n110111unn+0n101110110001001',14:'=+0=1000000111+=1==1n010u0=0101',15:'=u==01===n=011n01==u0=u=1==+',16:'=0=====+=0===11=+==01=0=0==+',
 17:'=0======01===u1=+==0==1===1u',18:'=======uu=======n=====1====1',19:'=======00====1==0==========1',20:'==u====10=======1===00',21:'==0',22:'==1'}
CHW={6:'==n',7:'=====u===u==========n',8:'==u',9:'=====u=u=======n===u==n=u=n=u=n',10:'============n======u=n',14:'=0===u===n=1=1====1=u=1=====1=1',15:'==u',22:'=====0=nn=====1=u=1',24:'==n'}
X2=[(a,int(b),int(c),d,e,int(f),int(g))for a,b,c,d,e,f,g in(s.split()for s in
 'A 15 15 ! A 16 15,A 15 23 = A 16 23,A 15 25 = A 16 25,A 16 9 ! A 16 20,A 16 18 ! A 16 6,A 16 8 = A 16 17,A 15 29 = A 17 29,A 17 29 = A 18 29,'
 'E 15 4 = E 16 4,E 17 0 ! E 17 13,E 16 15 = E 17 15,E 18 6 ! E 18 19,E 18 2 = E 18 20,E 20 2 ! E 20 16,W 6 1 = W 6 12,W 6 8 ! W 6 25,'
 'W 6 14 = W 6 18,W 7 0 = W 7 28,W 7 9 = W 7 30,W 7 1 = W 7 18,W 8 1 ! W 8 12,W 8 8 ! W 8 25,W 8 14 = W 8 18,W 22 31 ! W 22 1,'
 'W 22 30 ! W 22 0,W 22 16 ! W 22 25,W 22 14 ! W 22 21,W 24 4 ! W 24 6,W 24 22 = W 24 31,W 24 20 ! W 24 27'.split(','))]
def cell(s):
 m=v=d=p=0
 for c,y in en(s):
  b=1<<(31-c)
  if y in'01un':m|=b
  if y in'1u':v|=b
  if y in'un':d|=b
  if y=='+':p|=b
 return m,v,d,p
CELLS={k:{i:cell(t.get(i,''))for i in rn(-4,R)}for k,t in(('A',CHA),('E',CHE),('W',CHW))}
def row_ok(x,y,i,cW=1):
 for k,X,Y in(('A',x[0],y[0]),('E',x[1],y[1])):
  m,v,d,p=CELLS[k][i]
  if(X[i]&m)!=v or(X[i]^Y[i])!=d:return 0
  if k=='E' and i>-4 and((X[i]^X[i-1])&p&CELLS['E'][i-1][3]):return 0
 if cW and i>=0:
  m,v,d,_=CELLS['W'][i]
  if(x[2][i]&m)!=v or(x[2][i]^y[2][i])!=d:return 0
 return 1
def x2_ok(x,r):D={'A':x[0],'E':x[1],'W':x[2]};return all((op=='=')==(((D[a][i]>>b)&1)==((D[e][j]>>f)&1))for a,i,b,op,e,j,f in X2 if max(i,j)==r)
h8=lambda s:[int(t,16)for t in s.split()]
CV0=h8('63b4986c 35d83dc0 c98894e4 784e08fc 78a7f752 5ed877a8 315a2db3 d5614eb4')
MY=h8('4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 2fe12cad 6aa26b0c 9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81')
MX=h8('4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 0fe12cad 6ee2630c bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81')
W14X=0xbd1d3f7b;LW15=[0x7dd41680+((l&16)<<27)-((l&16)<<17)+((l&8)<<10)+((l&4)<<8)+((l&2)<<4)+(l&1)for l in rn(32)]
lstar=lambda l:((W14X,LW15[l]),(W14X^0x04400800,LW15[l]^0x20000000))
D6,T6,D7,T7,D8,T8=0x20000000,0x03c00800,0xfbc00800,0x017f8000,0xe0000000,0x043ff800
inF=lambda w,d,t:((s0((w+d)&M32)-s0(w))&M32)==t;F6,F7=lambda w:inF(w,D6,T6),lambda w:inF(w,D7,T7)
_tx=trace(CV0,MX,14);SA=[_tx[0][i]for i in rn(14)];SE=_tx[1];A1,A2,A3,A4=SA[1:5];E5,E6,E7=SE[5],SE[6],SE[7]
C4=(A4-S0(A3)-MAJ(A3,A2,A1))&M32;W8C=(SE[8]-A4-S1(E7)-CH(E7,E6,E5)-K[8])&M32;C6=(E6-2*A2+S0(A1)-S1(E5)-K[6])&M32;K3C=(A3-S0(A2))&M32
def in_G(a0):
 e4=(a0+C4)&M32
 if e4>>29:return 0
 w=(W8C-e4)&M32;b=lambda k:(w>>k)&1
 return b(29)and b(1)!=b(12)and b(8)!=b(25)and b(14)==b(18)
k3of=lambda a0:(K3C-MAJ(A2,A1,a0))&M32
c7of=lambda a0:(E7-A3-k3of(a0)-S1(E6)-CH(E6,E5,(a0+C4)&M32)-K[7])&M32
w6of=lambda a0,a1,a2:(C6-a2+MAJ(A1,a0,a1)-CH(E5,(a0+C4)&M32,(k3of(a0)+a1)&M32))&M32
def class_members(c7,base,mask):
 o,s=[],0
 while 1:
  a=base^s
  if in_G(a)and c7of(a)==c7:o.append(a)
  s=(s-mask)&mask
  if not s:return sorted(o)
LMASK=(0x01fec08d,0x01fec48d,0x01fec09d,0x01fec09d,0x01fec0dd)*2;LSIZE=(3456,)*5+(3600,3600,3584,3584,3584)
LISTID='0'*13+'1'*3+'0'*5+'5'*13+'6'*3+'5'*5+('0'*32+'5'*32)*2;_BS=(0x52,0x62,0x72,0x42,0x12,0x22,0x32,0x02)
_C1=[(0x8c0c+0x200*r+0x10*(k+1),(0x100 if r==2 and k<3 else 0x100+0x200*r)+_BS[k])for r in rn(3)for k in rn(8)if r or k>=3]
_C2=[(0x8d0c+0x200*r+0x10*(k+1),0x200*r+_BS[k])for r in rn(4)for k in rn(8)]
_PR=[(hi|c,0x1c010000|b)for hi in(0xcc8e0000,0xcc960000)for c,b in _C1]+[(hi|c,bhi|b)for hi,bhi in((0xce8e0000,0x1e010000),(0xce960000,0x1e010000),(0xd28e0000,0x1a010000),(0xd2960000,0x1a010000))for c,b in _C2]
CLASSES=[(c,b,LMASK[int(l)],LSIZE[int(l)])for(c,b),l in zip(_PR,LISTID)];NCLS=len(CLASSES)
new_rows=lambda tx,ty:[({**t[0]},{**t[1]},{i:t[2][i]for i in rn(16)})for t in(tx,ty)]
def step_rows(X,Y,t):_st(*X,t);_st(*Y,t)
def setup_l():
 L=[]
 for l in rn(32):
  (x14,x15),(y14,y15)=lstar(l);tx,ty=trace(CV0,MX[:14]+[x14,x15],16),trace(CV0,MY[:14]+[y14,y15],16)
  bs=(tx[0][12]+tx[1][12]+S1(tx[1][15])+CH(tx[1][15],tx[1][14],tx[1][13])+K[16])&M32
  L.append(dict(l=l,tx=tx,ty=ty,base=bs,C16=(bs+s1(x14)+MX[9])&M32,dW16=(s1(y14)-s1(x14)+MY[9]-MX[9])&M32))
 return L
def row16_ok(Ld,e16):
 X,Y=new_rows(Ld['tx'],Ld['ty']);X[2][16]=(e16-Ld['base'])&M32;Y[2][16]=(X[2][16]+Ld['dW16'])&M32
 step_rows(X,Y,16);return row_ok(X,Y,16)and x2_ok(X,16)
E16M,E16V=CELLS['E'][16][:2];FL=list(rn(32))
class Shake:
 def __init__(s,sd=None):s.sd=sd.encode()if sd else None;s.k=s.p=0;s.b=b''
 def __call__(s):
  if s.sd is None:return int.from_bytes(os.urandom(32),'little')
  if s.p+32>len(s.b):s.b=hashlib.shake_256(s.sd+b'|'+str(s.k).encode()).digest(1<<14);s.k+=1;s.p=0
  v=int.from_bytes(s.b[s.p:s.p+32],'little');s.p+=32;return v
 def below(s,n):return s()%n
class Mach:
 def __init__(s):s.n=0
def first_block(mc,rng):
 r=[rng(),rng()];mc.n+=2;w=[]
 for k in rn(16):
  x=r[k>>3]
  if k&7:x>>=32*(k&7);mc.n+=1
  if(k&7)!=7:x&=M32;mc.n+=1
  w.append(x&M32)
 return w
def cv_pre(mc,cv):
 a1,a2,a3,a4,e1,e2,e3,e4=cv;e0b=(a4-S0(a1)-((a1&a2)|(a3&(a1|a2))))&M32;k0=(e0b-a4-e4-S1(e1)-((e1&(e2^e3))^e3)-K[0])&M32;n12=a1&a2;mc.n+=81
 return dict(e0b=e0b,C=(k0-e0b)&M32,x12=a1^a2,X=e1^e2,Em2=e2,kap1=(A1-K[1]-e3-n12)&M32)
def step3b(mc,cv,a0,w6,w7,ls,Lt):
 Ar={-1-i:cv[i]for i in rn(4)};Er={-1-i:cv[4+i]for i in rn(4)};Ar[0]=a0
 for i in rn(1,6):Ar[i]=SA[i]
 for i in rn(6):Er[i]=_stE(Ar,i)
 W=[_stW(Ar,Er,i)for i in rn(6)];mc.n+=201;w8=(W8C-(a0+C4))&M32
 for l in ls:
  mc.n+=8;Ld=Lt[l];(x14,x15),(y14,y15)=lstar(l)
  Wx,Wy=W+[w6,w7,w8]+MX[9:14]+[x14,x15],W+[(w6+D6)&M32,(w7+D7)&M32,(w8+D8)&M32]+MY[9:14]+[y14,y15]
  X,Y=new_rows(Ld['tx'],Ld['ty'])
  for i in rn(16):X[2][i],Y[2][i]=Wx[i],Wy[i]
  ok=1
  for t in rn(16,R):
   for _,_,Ww in(X,Y):Ww[t]=(s1(Ww[t-2])+Ww[t-7]+s0(Ww[t-15])+Ww[t-16])&M32
   step_rows(X,Y,t)
   if t>=EXR:mc.n+=ROWCOMP;continue
   mc.n+=ROWCOMP+ROWCHECK+1
   if not(row_ok(X,Y,t)and x2_ok(X,t)):ok=0;break
  if ok:
   mc.n+=OUTCMP+1
   if all(X[k][t]==Y[k][t]for k in(0,1)for t in rn(R-4,R)):return l,Wx[:16],Wy[:16]
def draw_F7(rng):
 r=rng();w=r&M32;sb=lambda w,k,v:(w&~(1<<k))|(v<<k);m=(r>>32)%65
 for k,v in(((11,0),(22,1),(26,1))if m else((11,1),(12,0),(22,0),(23,1),(26,0),(27,1))):w=sb(w,k,v)
 for d,sc in(((18,1),(30,9),(28,0))if m else((18,1),(19,2),(30,9),(31,10),(28,0),(29,1))):w=sb(w,d,(w>>sc)&1)
 assert F7(w);return w
def invert_cv(Av,Ev,W):
 a={i:Av[i]for i in rn(4,8)};e={i:Ev[i]for i in rn(4,8)}
 for i in rn(7,-1,-1):T1=(a[i]-S0(a[i-1])-MAJ(a[i-1],a[i-2],a[i-3]))&M32;a[i-4]=(e[i]-T1)&M32;e[i-4]=(T1-S1(e[i-1])-CH(e[i-1],e[i-2],e[i-3])-K[i]-W[i])&M32
 return[a[-1-i]for i in rn(4)]+[e[-1-i]for i in rn(4)]
def words_from_cv(cv,a0):
 o=[]
 for Sx in(SA,SAy):
  A={-1-i:cv[i]for i in rn(4)};E={-1-i:cv[4+i]for i in rn(4)}
  for i in rn(14):A[i]=a0 if i==0 else Sx[i]
  for i in rn(14):E[i]=_stE(A,i)
  o.append([_stW(A,E,i)for i in rn(14)])
 return o
SAy=[trace(CV0,MY,14)[0][i]for i in rn(14)]
IMP={18:(0x30040c22,0x20000c02),19:(1<<29,1<<29)}
PAT=((0,0),(0x20040420,1<<29),(0x10040822,0),(0x30000c02,1<<29),(0x10040820,0),(0x30000c00,1<<29),(2,0),(0x20040422,1<<29))
L28=[l for l in rn(32)if l not in(0,2,16,18)]
def sfs_trial(rng,Lt,cls=None,env=None,cap=1<<11,rst=12,tcap=1<<14,pat=0):
 c=rng.below(NCLS)if cls is None else cls;mem=env.members(c);a0=mem[rng.below(len(mem))]
 LL=FL if pat>3 else L28;l=LL[rng.below(len(LL))];Ld=Lt[l]
 for att in rn(rst):
  X,Y=new_rows(Ld['tx'],Ld['ty']);tr=[];dead=0
  for t in rn(16,22):
   m,v=CELLS['E'][t][:2]
   if t==16:m|=1<<23;v|=(pat>3)<<23
   if t==17:m|=1<<24;v|=(((X[1][16]>>24)&1)^(pat>3))<<24
   if t in IMP:m|=IMP[t][0];v|=IMP[t][1]^PAT[pat][t-18]
   dW=(s1(Y[2][t-2])-s1(X[2][t-2])+Y[2][t-7]-X[2][t-7]+(T6 if t==21 else 0))&M32
   bs=(X[0][t-4]+X[1][t-4]+S1(X[1][t-1])+CH(X[1][t-1],X[1][t-2],X[1][t-3])+K[t])&M32;n=0
   while 1:
    n+=1
    if n>cap:dead=1;break
    X[2][t]=(((rng()&M32)&~m|v)-bs)&M32;Y[2][t]=(X[2][t]+dW)&M32;step_rows(X,Y,t)
    if row_ok(X,Y,t)and x2_ok(X,t):break
   if dead:break
   tr.append(n)
  if not dead:break
 if dead:return None
 w8x=(W8C-((a0+C4)&M32))&M32;mw,vw=CELLS['W'][22][:2];n=0
 while 1:
  n+=1
  if n>tcap:return None
  w22=((rng()&M32)&~mw)|vw;b=lambda k:(w22>>k)&1
  w22=(w22&~0x02200003)|((1-b(31))<<1)|(1-b(30))|((1-b(16))<<25)|((1-b(14))<<21)
  w7=draw_F7(rng);w6=(w22-s1(X[2][20])-X[2][15]-s0(w7))&M32
  if not F6(w6):continue
  Xc,Yc=[dict(d)for d in X],[dict(d)for d in Y];Xc[2][6],Xc[2][7],Xc[2][8]=w6,w7,w8x;Yc[2][6],Yc[2][7],Yc[2][8]=(w6+D6)&M32,(w7+D7)&M32,(w8x+D8)&M32;ok=1
  for t in rn(22,R):
   for _,_,W_ in(Xc,Yc):W_[t]=(s1(W_[t-2])+W_[t-7]+s0(W_[t-15])+W_[t-16])&M32
   step_rows(Xc,Yc,t)
   if not(row_ok(Xc,Yc,t)and x2_ok(Xc,t)):ok=0;break
  if ok:break
 tr.append(n);W=dict(Xc[2])
 for i in rn(5,-1,-1):W[i]=(W[i+16]-s1(W[i+14])-W[i+9]-s0(W[i+1]))&M32
 mx=[W[i]for i in rn(16)];my=mx[:6]+[Yc[2][i]for i in rn(6,16)];cv=invert_cv({i:a0 if i==0 else SA[i]for i in rn(14)},{4:(a0+C4)&M32,5:E5,6:E6,7:E7},W)
 wx,wy=words_from_cv(cv,a0);tx,ty=trace(cv,mx),trace(cv,my)
 ok=(wx==mx[:14]and wy==my[:14]and compress(cv,mx)==compress(cv,my)and mx!=my and in_G(a0)and c7of(a0)==CLASSES[c][0]and mx[8]!=MX[8]and F6(mx[6])and F7(mx[7])
  and all(row_ok(tx,ty,i,i not in(6,7))for i in rn(-4,R))and all(x2_ok(tx,r)for r in rn(8,R)))
 return cv,mx,my,dict(class_index=c,variant_index=mem.index(a0),l=l,pattern=pat,checks_passed=int(ok),restarts=att,proposals_row16=tr[0],proposals_tail=tr[-1])
class Prog:
 __slots__=('n_in','nr','ops','outs','flips')
 def __init__(s,n_in):s.n_in=s.nr=n_in;s.ops=[];s.outs=[];s.flips=[]
 def emit(s,op,a,b=0):d=s.nr;s.nr+=1;s.ops.append((op,d,a,b));return d
 def finish(s,pls):s.outs=[p.r for p in pls];s.flips=[p.f if p.c<0 else 0 for p in pls];return s
class RegProg:
 __slots__=('ops','out_regs','flips','n_gates','n_ld','n_st','n_mov','n_spills','max_slot')
 def __init__(s,*a):s.ops,s.out_regs,s.flips,s.n_gates,s.n_ld,s.n_st,s.n_mov,s.n_spills,s.max_slot=a;assert len(s.ops)==s.n_gates+s.n_ld+s.n_st+s.n_mov
 def run(s,R_,M_):
  assert len(R_)==64
  for o,d,a,b in s.ops:
   if o==0:R_[d]=R_[a]^R_[b]
   elif o==1:R_[d]=R_[a]&R_[b]
   elif o==2:R_[d]=R_[a]|R_[b]
   elif o==3:R_[d]=R_[a]^ONE
   elif o==4:R_[d]=M_[a]
   elif o==5:M_[d]=R_[a]
   else:R_[d]=R_[a]
def compile_reg(pr,il,os_,spb,pres=(),nr=64):
 N,ops=pr.nr,pr.ops;no=len(ops);U=[[]for _ in rn(N)]
 for i,(o,d,a,b)in en(ops):
  U[a].append(i)
  if o<3:U[b].append(i)
 om={};ft=set()
 for oi,(ssa,(k,l))in en(zip(pr.outs,os_)):
  om.setdefault(ssa,[]).append((oi,k,l))
  if k=='R':
   U[ssa].append(no)
   if l>=0:ft.add(l)
 rv=[-1]*nr;vr=[-1]*N;vm=[-1]*N;up=[0]*N;pin=set(pres)
 for v,(k,l)in en(il):
  if k=='R':
   rv[l]=v;vr[v]=l
   if l in pin:U[v].append(no+1)
  else:vm[v]=l
 for r in pin:
  if rv[r]<0:rv[r]=-2
 em=[];ea=em.append;ng=nl=ns=nm=nsp=0;fsp=[];nx=spb;ms=max([spb-1]+[l for k,l in list(il)+list(os_)if k=='M'])
 def nu(v,ci):
  if v==-2:return 10**9
  u,p=U[v],up[v]
  while p<len(u)and u[p]<ci:p+=1
  up[v]=p;return u[p]if p<len(u)else-1
 def alloc(ci,pr_=(),pf=-1):
  nonlocal ns,nsp,nx,ms
  if pf>=0 and pf not in pr_ and pf not in pin and(rv[pf]==-1 or nu(rv[pf],ci)<0):
   if rv[pf]>=0:vr[rv[pf]]=-1
   rv[pf]=-1;return pf
  for ph in(0,1):
   for af in(0,1):
    for r in rn(nr):
     if r in pr_ or(not af and r in ft):continue
     v=rv[r]
     if(ph==0 and v==-1)or(ph and r not in pin and nu(v,ci)<0):
      if v>=0:vr[v]=-1;rv[r]=-1
      return r
  br=max((r for r in rn(nr)if r not in pr_ and r not in pin and rv[r]>=0),key=lambda r:(nu(rv[r],ci),vm[rv[r]]>=0))
  ev=rv[br]
  if vm[ev]<0:sl=fsp.pop()if fsp else nx;nx+=(sl==nx);ms=max(ms,sl);vm[ev]=sl;ea((5,sl,br,0));ns+=1;nsp+=1
  vr[ev]=rv[br]=-1;return br
 def ens(v,ci,pr_=()):
  nonlocal nl
  if vr[v]>=0:return vr[v]
  r=alloc(ci,pr_);ea((4,r,vm[v],0));nl+=1;rv[r]=v;vr[v]=r;return r
 for v in rn(pr.n_in):
  for _,k,l in om.get(v,()):
   if k=='M'and vm[v]!=l:ea((5,l,ens(v,0),0));ns+=1
 for i,(o,d,a,b)in en(ops):
  ra=ens(a,i);rb=ens(b,i,(ra,))if o<3 else 0;fd=next((l for _,k,l in om.get(d,())if k=='R'and l>=0),-1)
  ad=(ra not in pin)and nu(a,i+1)<0;bd=(o<3)and(rb not in pin)and nu(b,i+1)<0 and b!=a;pr_=(ra,rb)if o<3 else(ra,)
  if fd>=0:rd=ra if(fd==ra and ad)else(rb if(fd==rb and bd)else alloc(i+1,pr_,fd))
  else:rd=ra if(ad and ra not in ft)else(rb if(bd and rb not in ft)else(ra if ad else(rb if bd else alloc(i+1,pr_))))
  ea((o,rd,ra,rb));ng+=1
  for fl_,v_,r_ in((ad,a,ra),(bd,b,rb)):
   if fl_:
    if vr[v_]==r_:vr[v_]=-1
    if rv[r_]==v_:rv[r_]=-1
    if vm[v_]>=spb:fsp.append(vm[v_]);vm[v_]=-1
  if rv[rd]>=0:vr[rv[rd]]=-1
  rv[rd]=d;vr[d]=rd
  if d in om:
   for _,k,l in om[d]:
    if k=='M':
     ea((5,l,rd,0));ns+=1
     if vm[d]<0:vm[d]=l
   if nu(d,i+1)<0:rv[rd]=vr[d]=-1
 cr={};po=set(pin)
 for oi,(ssa,(k,l))in en(zip(pr.outs,os_)):
  if k=='R':r=ens(ssa,no,tuple(po));cr[oi]=r;po.add(r)
 mv={l:cr[oi]for oi,(k,l)in en(os_)if k=='R'and l>=0 and cr[oi]!=l}
 while mv:
  ss=set(mv.values());rdy=[ds for ds in mv if ds not in ss]
  if rdy:
   ds=rdy[0];sc=mv.pop(ds);ea((6,ds,sc,0));nm+=1
   for k in list(mv):
    if mv[k]==sc:mv[k]=ds
   for oi,(k,l)in en(os_):
    if k=='R'and cr[oi]==sc and(l<0 or l==ds):cr[oi]=ds
  else:
   tmp=next(r for r in rn(nr)if r not in(set(mv)|ss|pin));sc0=mv[next(iter(mv))];ea((6,tmp,sc0,0));nm+=1
   for k in list(mv):
    if mv[k]==sc0:mv[k]=tmp
 return RegProg(em,[l if(k=='R'and l>=0)else(cr[oi]if k=='R'else-1)for oi,(k,l)in en(os_)],list(pr.flips),ng,nl,ns,nm,nsp,ms)
class CN:n=0;rec=None
class Pl:
 __slots__=('v','c','f','r')
 def __init__(s,v,c=-1,f=0,r=-1):s.v,s.c,s.f,s.r=v,c,f,r
 def tv(s):return s.v^(ONE if s.f else 0)
Z0,Z1=Pl(0,0),Pl(ONE,1)
dyn=lambda v,f=0,r=-1:Pl(v,-1,f,r);dvec=lambda n,o=0,fl=None:[dyn(0,fl[i]if fl else 0,o+i)for i in rn(n)]
inv=lambda a:(Z1 if a.c==0 else Z0)if a.c>=0 else Pl(a.v,-1,a.f^1,a.r)
_em=lambda o,a,b=0:CN.rec.emit(o,a,b)if CN.rec is not None else-1
def xor(a,b):
 if a.c>=0:return b if a.c==0 else inv(b)
 if b.c>=0:return a if b.c==0 else inv(a)
 CN.n+=1;return Pl(a.v^b.v,-1,a.f^b.f,_em(0,a.r,b.r))
def and_(a,b):
 if a.c>=0:return Z0 if a.c==0 else b
 if b.c>=0:return Z0 if b.c==0 else a
 if a.f and b.f:CN.n+=1;return Pl(a.v|b.v,-1,1,_em(2,a.r,b.r))
 if not(a.f or b.f):CN.n+=1;return Pl(a.v&b.v,-1,0,_em(1,a.r,b.r))
 CN.n+=2;return Pl(a.tv()&b.tv(),-1,0,_em(1,_em(3,a.r)if a.f else a.r,_em(3,b.r)if b.f else b.r))
def or_(a,b):
 if a.c>=0:return Z1 if a.c==1 else b
 if b.c>=0:return Z1 if b.c==1 else a
 if a.f and b.f:CN.n+=1;return Pl(a.v&b.v,-1,1,_em(1,a.r,b.r))
 if not(a.f or b.f):CN.n+=1;return Pl(a.v|b.v,-1,0,_em(2,a.r,b.r))
 CN.n+=2;return Pl(a.tv()|b.tv(),-1,0,_em(2,_em(3,a.r)if a.f else a.r,_em(3,b.r)if b.f else b.r))
def force(a):
 if a.c>=0 or not a.f:return a
 CN.n+=1;return Pl(a.v^ONE,-1,0,_em(3,a.r))
to_f1=lambda a:a if(a.c>=0 or a.f)else inv(force(inv(a)))
and1=lambda a,b:(Z0 if a.c==0 else b)if a.c>=0 else((Z0 if b.c==0 else a)if b.c>=0 else and_(to_f1(a),to_f1(b)))
or1=lambda a,b:(b if a.c==0 else Z1)if a.c>=0 else((a if b.c==0 else Z1)if b.c>=0 else or_(to_f1(a),to_f1(b)))
andf=lambda a,b,f=0:(and1(a,b)if f else and_(a,b))if(a.c<0 and b.c<0 and a.f!=b.f)else and_(a,b)
orf=lambda a,b,f=0:(or1(a,b)if f else or_(a,b))if(a.c<0 and b.c<0 and a.f!=b.f)else or_(a,b)
def fa2(a,b,c,ns=1,nc=1):
 if c.c>=0:b,c=c,b
 if a.c>=0:a,b=b,a
 if b.c>=0:
  s=xor(a if b.c==0 else inv(a),c)if ns else None
  if not nc:return s,Z0
  if not ns or a.c>=0 or c.c>=0 or a.f==c.f:return s,(and_(a,c)if b.c==0 else or_(a,c))
  return s,(and_(c if a.f else a,inv(s))if b.c==0 else or_(a if a.f else c,inv(s)))
 if b.f!=c.f:
  if a.f==b.f:a,c=c,a
  else:a,b=b,a
 yc=xor(b,c);s=xor(a,yc)if ns else None
 return s,((xor(b,and_(yc,xor(a,b)))if a.f==b.f else xor(c,and_(yc,xor(inv(a),b))))if nc else Z0)
fa_c=lambda a,b,c:fa2(a,b,c,0,1)[1]
def add(A,B,cin=Z0,need=None):
 n=len(A);o=[None]*n;c=cin;top=max(need)if need is not None else n-1
 for j in rn(top+1):o[j],c=fa2(A[j],B[j],c,need is None or j in need,j<top)
 return o
def add3(n,fn,cin=Z0,frc=0):
 o=[];cc=cin;cp=Z0
 for j in rn(n):a,b,c=fn(j);sc,c2=fa2(a,b,c,1,j<n-1);sj,cc=fa2(sc,cp,cc,1,j<n-1);o.append(force(sj)if frc else sj);cp=c2
 return o
def bs_inc4(Ah,n,tf):
 o=[Z0]*n;o[4]=inv(Ah[4]);c=Ah[4]
 for j in rn(5,n):o[j],c=fa2(Ah[j],Z0,c,1,j<n-1)
 for j in rn(4,n):
  if o[j].c<0 and o[j].f!=tf[j-4]:o[j]=force(o[j])if tf[j-4]==0 else to_f1(o[j])
 return o
_r3=lambda X,j,a,b,c:xor(xor(X[(j+a)&31],X[(j+b)&31]),X[(j+c)&31])
PT=[ONE*((n>>i)&1)*(i<5)for n in rn(32)for i in rn(8)]
def tpl_int(s,L):
 o={}
 for a,js in L:
  if a<0:o[js[0]]=ONE*((s>>js[0])&1)
  else:
   i=((s>>a-3)if a>2 else s<<3-a)&248
   for j in js:o[j]=PT[i+j-a]
 return o
tc=lambda L:sum((2 if js[0]==0 else 3)if a<0 else 2+(a!=3)+len(js)for a,js in L)
L_CT=((0,(0,1,2,4)),(3,(5,6,7)),(7,(8,9,10,11)),(12,rn(12,17)),(17,rn(17,22)),(22,rn(22,27)),(27,rn(27,32)))
L_Q13=((6,(6,7,10)),(14,(14,15,17,18)),(19,rn(19,24)),(-1,(24,)))
L_CB6=((6,rn(6,11)),(11,rn(11,16)),(16,rn(16,21)),(21,rn(21,26)),(26,rn(26,31)),(-1,(31,)))
L_CB14=((14,rn(14,19)),(19,rn(19,24)),(24,rn(24,29)),(29,(29,30,31)))
L_KZ=(((-1,(10,)),(14,(14,15,16,18)),(19,rn(19,24))),((-1,(11,)),),((-1,(17,)),(-1,(28,))),((8,(8,12)),(-1,(25,))))
L_KZ14=(((14,(14,15,16,18)),(19,rn(19,24))),((-1,(17,)),(-1,(28,))),((-1,(25,)),))
L_32=((0,rn(0,5)),(5,rn(5,10)),(10,rn(10,15)),(15,rn(15,20)),(20,rn(20,25)),(25,rn(25,30)),(30,(30,31)))
L_22=((0,(0,2,3,4)),(5,(5,6,7,8,9)),(10,(10,14)),(15,(15,17,18,19)),(20,rn(20,25)),(25,(25,26)))
L_24=((0,rn(0,5)),(5,rn(5,10)),(10,rn(10,15)),(15,rn(15,20)),(20,rn(20,24)))
def zNKZt(KZ,hi=0):
 N=(~KZ)&M32;N2=(N&(N<<1))&M32;o={}
 for v,L in zip((N,N2,(N2&(N>>1))&M32)if hi else(N,KZ,N2,(N2&(N>>1))&M32),L_KZ14 if hi else L_KZ):o.update(tpl_int(v,L))
 return o
pfv=lambda vs:[sum(((v>>j)&1)<<L for L,v in en(vs))for j in rn(32)]
FA,AA=A1^A2,A1&A2;MASK17,A1_EFF,M_KZ=0x01fec4dd,A1^(0x01fec4dd^(1<<6)^(1<<19)),((~E5)^(1<<16)^(1<<11))&M32
NEEDW=(8,9,10,12,13,14,15,16,18,19,20,25,26,27,29,30,31);NEEDF7=(0,1,2,9,10,11,12,18,19,22,23,26,27,28,29,30,31)
MB_S=[j for j in rn(32)if(MASK17>>j)&1 and j!=19]
ZNQ_13=(6,7,10,14,15,17,18,19,20,21,22,23,24);ZNQ_HI=ZNQ_13[3:];SP_HI=(14,15,17,18,20,21,22,23,24)
KZB=[8,10,11,12,14,15,16,17,18,19,20,21,22,23,25,28];KZB_HI=KZB[4:]
C7_CONST,C7_DYN=0xc086800c,[4,5,6,7,8,9,10,11,12,19,20,25,26,27,28];A0CM,A0CV=0xf8013802,0x18010002
A0RB=[j for j in rn(32)if not(A0CM>>j)&1 and j not in(0,2,3)];A0P22=A0RB+[0,2,3]
S0VB,S1VB=(0,1,10,12,13,19,21,22,30),(7,8,9,10,21,22,23,24,26,27,28,29);S0VS=frozenset(S0VB)
CLR31=sum(((1<<31)-1)<<(32*k)for k in rn(8));B31=sum((1<<31)<<(32*k)for k in rn(8))
rep8=lambda x:sum(x<<(32*k)for k in rn(8));R8B3=rep8(8)
pack19=lambda a:((a>>4)&0x7f)|(((a>>14)&3)<<7)|(((a>>17)&0x3ff)<<9)
unpack19=lambda p,c:A0CV|((p&0x7f)<<4)|((p&0x180)<<7)|((p&0x7fe00)<<8)|c
cu3=lambda c:(c&1)|((c>>1)&6);pack22=lambda a:pack19(a)|(cu3(a)<<19);unpack22=lambda p:unpack19(p,((p>>19)&1)|(((p>>20)&3)<<2))
def CB3_of(CB2,base,q,KZ,lid,B):
 h4=(((base+C4)&M32)^(0x800 if lid in(1,6)else 0))&E5
 neg=sum(1<<j for j in(2,3,14,15,17,18,20,21,22,23,24)if not((B>>j)&1))|(16 if lid in(2,7)else 0)
 return(CB2+(((base|(1<<19))if lid<5 else base)&q)-h4-neg-((2<<19)if lid<5 else 0)-0x20114000-(KZ&M_KZ))&M32
def f7_test(w):
 c1=or_(or_(xor(w[1],w[18]),xor(w[0],w[28])),xor(w[9],w[30]));c2=or_(or_(xor(w[2],w[19]),xor(w[1],w[29])),xor(w[10],w[31]))
 return and_(inv(c1),or_(and1(and_(w[22],w[26]),inv(w[11])),and1(and_(and_(w[11],w[23]),w[27]),and_(and_(inv(w[12]),inv(w[22])),and_(inv(w[26]),inv(c2))))))
def f6_m(u1,x15,x16,x8,x9,x10,w29,w30):
 u3=orf(x16,x10,w30.f);u2=orf(x15,x9,w30.f if w30.f==u3.f else 0);t2=orf(u2,andf(w30,u3,u2.f),w29.f)
 return force(andf(x8,inv(orf(u1,andf(w29,t2,u1.f),x8.f^1)),0))
def scalar_lo14(CB3,KZ,qe):
 N=(~KZ)&M32;N3=N&(N<<1)&(N>>1);k11=(KZ>>11)&1;c14=CB3&0x3fff;s0=c14+(k11<<11)
 b11=((N3>>8)&1)&((N>>10)&1);b14=b11&((N3>>12)&1);s1=c14+(0x100-(((qe>>7)&1)<<7))+((b11^k11)<<11)
 return s0&0x3fff,s0>>14,s1&0x3fff,s1>>14,b14
def w6_core(SP,znq,zCB,zNK,lid,j0=6,b14=None,nw1=0):
 nd={14,15,16,18,19,20,25,26,27,29,30,31}if j0==14 else(set(rn(6,32))if nw1 else set(NEEDW))
 W=[None]*32;W1={};c=c2=c1=Z0;s18=SP[18];T={}
 for j in rn(j0,32):
  ns=j in nd;nc=j<31;b2=None;aj=Z0
  if j==6:aj=and_(SP[6],znq[6])
  elif j==7:t7=and_(SP[7],znq[7]);aj=t7
  elif j==8:aj=xor(SP[7],t7)
  elif j==10:b11=fa_c(SP[10],zNK[10],and_(SP[7],zNK[8]));t10=and_(SP[10],znq[10]);aj=t10
  elif j==11:x11=xor(SP[10],t10);y11=xor(b11,zNK[11]);aj=xor(x11,y11)
  elif j==12:aj=and_(x11,y11)
  elif j==14:
   if b14 is None:b14=and_(b11,zNK[12])
   b2=(inv(and_(SP[14],znq[14])),inv(b14))
  elif j==15:b15=fa_c(SP[14],zNK[14],b14);aj=inv(and_(SP[15],znq[15]))
  elif j==16:b16=and_(b15,zNK[15]);aj=xor(b16,zNK[16])
  elif j==17:aj=inv(and_(SP[17],znq[17]))
  elif j==18:b18=and_(b16,zNK[17]);b2=(inv(and_(s18,znq[18])),b18)
  elif j==19:t19=and_(s18,znq[19]);aj=inv(t19)if lid<5 else t19
  elif j==20:
   bc_=xor(s18,or_(xor(s18,zNK[19]),and_(xor(s18,b18),xor(s18,zNK[18]))))if lid<5 else xor(s18,and_(xor(s18,b18),and_(xor(s18,zNK[18]),xor(s18,zNK[19]))))
   b2=(inv(and_(SP[20],znq[20])),inv(bc_))
  elif 21<=j<=24:bc_=fa_c(SP[j-1],zNK[j-1],bc_);aj=inv(and_(SP[j],znq[j]))
  elif j==27:b27=and_(bc_,zNK[25]);aj=b27
  elif j==29:aj=inv(and_(b27,zNK[28]))
  if b2 is not None:s1_,ca=fa2(b2[0],b2[1],c,1,nc);W[j],c2=fa2(s1_,zCB[j],c2,ns,nc);c=ca
  elif c2.c==0:W[j],c=fa2(aj,zCB[j],c,ns,nc)
  elif aj.c==0:W[j],c=fa2(c2,zCB[j],c,ns,nc);c2=Z0
  else:s1_,ca=fa2(aj,c2,c,1,nc);W[j],c2=fa2(s1_,zCB[j],Z0,ns,nc);c=ca
  if nw1:
   if j==6:c1=W[6]
   elif j in NEEDW:W1[j],c1=fa2(W[j],Z1,c1,1,j<31)
   elif j<31:c1=or_(W[j],c1)
  if j in(18,19,20):T[j]=(xor(W[j-4],W[j]),xor(W1[j-4],W1[j])if nw1 else None)
  elif j0==6 and j in(25,26,27):f_=inv if j==26 else(lambda z:z);T[j]=(f_(xor(W[j-17],W[j])),f_(xor(W1[j-17],W1[j]))if nw1 else None)
 if j0==14:return[T[18][0],T[19][0],xor(T[20][0],W[31]),W[25],W[26],xor(W[27],W[31]),xor(W[14],W[31]),W[29],W[30]]
 fin=lambda W_,k:[f6_m(T[18][k],T[19][k],xor(T[20][k],W_[31]),T[25][k],T[26][k],inv(xor(T[27][k],W_[31])),W_[29],W_[30]),W_[12],W_[13],xor(W_[14],W_[31]),W_[29],W_[30]]
 return fin(W,0)+(fin(W1,1)if nw1 else[])
def f6_comb(m,s3,w12,w13,w14,w29,w30):
 x1,x2,x3=(inv(w12)if s3&1 else w12),(inv(w13)if s3&2 else w13),(inv(w14)if s3&4 else w14)
 return force(andf(m,inv(orf(x1,andf(w29,orf(x2,andf(w30,x3,x2.f),w29.f),x1.f),m.f^1)),0))
BM={s:sum(((1<<s)-1)<<i for i in rn(0,256,2*s))for s in(1,2,4,8,16)}
def _bf(A,i,j,s):t=((A[i]>>s)^A[j])&BM[s];A[j]^=t;A[i]^=(t<<s)&ONE
def transpose_in(W32,Kb):
 A=list(W32);ops=37
 for i in rn(16):_bf(A,i,i+16,16);ops+=6
 for i in rn(8):_bf(A,i,i+8,8);ops+=6
 for i in rn(16,24):A[i]|=(A[i+8]<<8)&ONE;ops+=2
 for b in(0,8):
  for i in rn(4):_bf(A,b+i,b+i+4,4);ops+=6
 for i in rn(16,20):
  if Kb<=20:A[i]|=(A[i+4]<<4)&ONE;ops+=2
  else:_bf(A,i,i+4,4);ops+=6
 for b in(0,4,8,12,16):
  for i in rn(2):_bf(A,b+i,b+i+2,2);ops+=6
 if Kb>20:
  for i in rn(20,22):A[i]|=(A[i+2]<<2)&ONE;ops+=2
 for b in rn(0,Kb-(Kb&1),2):_bf(A,b,b+1,1);ops+=6
 if Kb&1:A[Kb-1]|=(A[Kb]<<1)&ONE;ops+=2
 return A[:Kb],ops
def _tro(P,k):
 A=list(P);s=1
 while s<k:
  for b in rn(0,k,2*s):
   for i in rn(s):_bf(A,b+i,b+i+s,s)
  s*=2
 return A
tr_out16,tr_out8=lambda P:_tro(P,16),lambda P:_tro(P,8)
TR_IN19,TR_IN22,TR_OUT16,TR_OUT8=369,399,212,80
def _mk_a0(pl,bits):
 A=[Z1 if(A0CM>>j)&1 and(A0CV>>j)&1 else Z0 for j in rn(32)]
 for i,j in en(bits):A[j]=pl[i]
 return A
def _cp(n_in,fn):p=Prog(n_in);CN.n=0;CN.rec=p;outs=fn();p.finish(outs);CN.rec=None;assert len(p.ops)==CN.n;return p
F_LO,F_MID=(9,8,6,5,7,4,12,11),(8,9,11,17,18,10,7,12,16,14,15)
def compile_fpre_ssa(f15,s9):
 vu=[(h<<9)|l for h in rn(32768)if f15[h]for l in rn(512)if f15[h]&s9[l]]
 def mk(od,U):
  k=len(od);tt=0
  for idx in{sum(((u>>b)&1)<<(k-1-i)for i,b in en(od))for u in vu}:tt|=1<<idx
  dg={}
  def rc(rem,m):
   if not m:return(0,0),0
   fl=(1<<(1<<rem))-1
   if m==fl:return(0,0),1
   ng=m&1;cm=(fl^m)if ng else m;key=(rem,cm)
   if key in dg:return key,ng
   h=1<<(rem-1);lm,hm=cm&((1<<h)-1),cm>>h
   if hm==lm:kk,nn=rc(rem-1,lm);return kk,nn^ng
   hk,hn=rc(rem-1,hm);lk,ln=rc(rem-1,lm);dg[key]=(k-rem,hk,hn,lk,ln);return key,ng
  rk,rn_=rc(k,tt);ec={(0,0):Z0}
  def ev(key):
   if key in ec:return ec[key]
   vi,hk,hn,lk,ln=dg[key];v=U[od[vi]];hi,lo=(inv(ev(hk))if hn else ev(hk)),(inv(ev(lk))if ln else ev(lk))
   if hi.c==1 and lo.c==0:r=v
   elif hi.c==0 and lo.c==1:r=inv(v)
   elif hi.c==1:r=orf(v,lo,0)
   elif lo.c==0:r=andf(v,hi,0)
   elif hi.c==0:r=andf(inv(v),lo,1)
   elif lo.c==1:r=orf(inv(v),hi,1)
   elif hk==lk and hn!=ln:r=xor(v,lo)
   else:d=xor(hi,lo);r=xor(lo,and_(v,d))if d.f==0 else xor(hi,and_(inv(v),d))
   ec[key]=r;return r
  r=ev(rk);return inv(r)if rn_ else r
 U=dvec(24);return _cp(24,lambda:[force(andf(mk(F_LO,U),mk(F_MID,U),0))]),vu
ZE,ZX,ZXX,ZEM,ZK,ZC,M_NS0,M_A0I,M_E0,M_INVS,M_ECH,M_SP,UM_LEN=0,32,54,86,118,150,174,183,215,243,275,295,326
_r=lambda xs:[('R',x)for x in xs];_m=lambda b,n:[('M',b+i)for i in rn(n)];_rn=lambda n:[('R',-1)]*n;cr_=compile_reg
def compile_u_reg(PF):
 def f_com():
  A0=_mk_a0(dvec(19),A0RB);zx={j:dyn(0,0,19+i)for i,j in en(A0RB)};zk=dvec(32,38);ns0=[None]*9;s0i={j:k for k,j in en(S0VB)}
  def g(j):
   n0=inv(_r3(A0,j,2,13,22))
   if j in s0i:ns0[s0i[j]]=force(n0);n0=Z0
   return zk[j],inv(and_(A0[j],zx[j]))if j in zx else Z0,n0
  return ns0+add3(32,g)
 PC=_cp(70,f_com);a0f=PC.flips[9:]
 RC=cr_(PC,_r(rn(19))+_m(ZX,19)+_m(ZK,32),_m(M_NS0,9)+_rn(32),M_SP,rn(19));a0r=RC.out_regs[9:41]
 fc4=next(r for r in rn(19,64)if r not in a0r)
 PE=_cp(48,lambda:add(_mk_a0(dvec(19),A0RB)[4:],dvec(28,19),dyn(0,0,47)));e0f=PE.flips
 RE=cr_(PE,_r(rn(19))+_m(ZE+4,28)+[('R',fc4)],_rn(28),M_SP,a0r);e0r=RE.out_regs
 PEI=_cp(28,lambda:bs_inc4([Z0]*4+dvec(28,0,e0f),32,e0f)[4:]);assert PEI.flips==e0f
 REI=cr_(PEI,_m(M_E0,28),_r(rn(28)),M_SP);e0ir=REI.out_regs
 def f_c4():
  Eh=[Z0]*4+dvec(28,0,e0f);AI=dvec(32,28,a0f);zX,zEm,zC=[Z0]*4+dvec(28,60),[Z0]*4+dvec(28,88),[Z0]*4+dvec(20,116);ns1=[None]*12;s1i={j:k for k,j in en(S1VB)}
  def g(j):
   n1=inv(_r3(Eh,j,6,11,25))
   if j in s1i:ns1[s1i[j]]=n1;n1=Z0
   return AI[j],Z0 if j<4 else inv(xor(and_(Eh[j],zX[j]),zEm[j])),n1
  return ns1+add3(32,g)+add(Eh[4:24],zC[4:24],dyn(0,0,136))
 P4=_cp(137,f_c4);s1f,invf,ecf=P4.flips[:12],P4.flips[12:44],P4.flips[44:]
 s1r,ns0r,zpr,zer=list(rn(32,44)),list(rn(44,53)),list(rn(53,58)),list(rn(58,62))
 fec0=next(r for r in rn(64)if r not in e0r and r not in a0r);c4t=_m(ZXX+4,28)+_m(ZEM+4,28)+_m(ZC+4,20);c4o=_r(s1r)+_m(M_INVS,32)+_m(M_ECH,20)
 R40=cr_(P4,_r(e0r)+_r(a0r)+c4t+[('R',fec0)],c4o,M_SP);R41=cr_(P4,_r(e0ir)+_m(M_A0I,32)+c4t+[('R',28)],c4o,M_SP)
 PCI=_cp(20,lambda:bs_inc4([Z0]*4+dvec(20,0,ecf),24,ecf)[4:]);assert PCI.flips==ecf
 RCI=cr_(PCI,_m(M_ECH,20),_m(M_ECH,20),M_SP,s1r+ns0r)
 def f_st():
  IV_=dvec(32,0,invf);cs0={j:dyn(0,0,32+k)for k,j in en(S0VB)};s1v={j:dyn(0,s1f[k],41+k)for k,j in en(S1VB)}
  EC=dvec(4,78)+dvec(20,53,ecf);Vs=[cs0[j]if j in S0VS else Z0 for j in rn(32)];Vp=dvec(5,73)+[Z0]*27
  for j in S1VB:Vp[j]=s1v[j]
  W1=[None]*32;P3=[None]*24;U=[None]*24;cc=cp=cu_=Z0
  for j in rn(32):
   sc,c2=fa2(IV_[j],Vs[j],Vp[j],1,j<31);W1[j],cc=fa2(sc,cp,cc,1,j<31);cp=c2
   if 7<=j<=30:P3[j-7]=xor(W1[j-4],W1[j])
   if j>=18:k=j-18;uk,cu_=fa2(EC[k],xor(P3[k],W1[j]),cu_,1,1);U[k]=force(uk)
  for k in rn(14,24):uk,cu_=fa2(EC[k],xor(P3[k],W1[(k+18)&31]),cu_,1,k<23);U[k]=force(uk)
  return U
 PS=_cp(82,f_st);assert not any(PS.flips)
 RS=cr_(PS,_m(M_INVS,32)+_r(ns0r)+_r(s1r)+_m(M_ECH,20)+_r(zpr)+_r(zer),_rn(24),M_SP,s1r+ns0r);urc=RS.out_regs
 RFC=cr_(PF,_r(urc),_rn(1),M_SP,urc+s1r+ns0r)
 def f_fl():
  A0=_mk_a0(dvec(22),A0P22);ze=dvec(32,22);zx={j:dyn(0,0,54+i)for i,j in en(A0P22)};zX,zEm,zk,zC=dvec(32,76),dvec(32,108),dvec(32,140),dvec(24,172)
  AI=add3(32,lambda j:(zk[j],inv(_r3(A0,j,2,13,22)),inv(and_(A0[j],zx[j]))if j in zx else Z0))
  E0=add(A0,ze);W1=add3(32,lambda j:(AI[j],inv(_r3(E0,j,6,11,25)),inv(xor(and_(E0[j],zX[j]),zEm[j]))),Z1)
  return add3(24,lambda j:(E0[j],_r3(W1,j,7,18,3),zC[j]),Z0,1)
 PFL=_cp(196,f_fl);assert not any(PFL.flips)
 RFL=cr_(PFL,_r(rn(22))+_m(ZE,32)+_m(ZX,22)+_m(ZXX,32)+_m(ZEM,32)+_m(ZK,32)+_m(ZC,24),_rn(24),M_NS0);urf=RFL.out_regs
 RFF=cr_(PF,_r(urf),_rn(1),M_NS0,urf)
 uk=dict(com=RC,e0=RE,e0i=REI,c4_0=R40,c4_1=R41,eci=RCI,step=RS,fpre_c=RFC,flat=RFL,fpre_f=RFF,a0r=a0r,e0r=e0r,s1r=s1r,ns0r=ns0r,zpr=zpr,zer=zer,fc4=fc4,fec0=fec0,urc=urc,urf=urf)
 for k in('com','e0','e0i','c4_0','c4_1','eci','step','fpre_c','flat','fpre_f'):assert uk[k].max_slot<302 and(k=='flat'or not uk[k].n_spills)
 assert uk['flat'].n_spills<=6;return uk
subs=lambda m:[s for s in rn(16)if not(s&~m)]
S0FI={b:tuple(i for i,j in en(S0VB)if(S0(b)>>j)&1)for b in(1,4,8)}
def best_sub(si,blo,cii,cel):
 b_=[10**9,None]
 def rc(rem,ci,ce,cost,p):
  if cost>=b_[0]:return
  if not rem:b_[0],b_[1]=cost,p;return
  for i,ii in en(rem):el=(blo+ii)&0xf;rc(rem[:i]+rem[i+1:],ii,el,cost+3*(bc(ci^ii)+bc(ce^el)),p+(ii,))
 rc(tuple(si),cii,cel,0,());return b_[1],b_[0]
CCAND=(0,2,3,7)
RORD={0:[19,10,20,7,4,18,22,17,15,6,21,23,14,24],1:[10,18,20,22,17,15,7,23,24,6,4,14,19,21],5:[19,15,24,6,4,23,7,14,17,18,10,20,22,21],6:[10,22,21,20,19,15,17,14,18,6,4,23,24,7]}
class ListData:
 def __init__(s,mask,sv,lid):
  Ss=set(sv);s.cube=sum(1<<b for b in CCAND if all((t^(1<<b))in Ss for t in sv))
  s.mask,s.s,s.n,s.k,s.lid=mask,sv,len(sv),bc(s.cube),lid;reps=[t for t in sv if not t&s.cube];assert len(reps)<<s.k==s.n
  if lid in RORD:reps.sort(key=lambda t:tuple((t>>j)&1 for j in RORD[lid]))
  s.reps,s.nr,s.nb=reps,len(reps),(len(reps)+255)//256;s.nl=[min(256,s.nr-256*b)for b in rn(s.nb)];s.planes=[];s.rep19=[]
  for b in rn(s.nb):
   ln=[reps[256*b+L]if L<s.nl[b]else reps[256*b]for L in rn(256)];pv=pfv(ln)
   s.planes.append({j:(Z0 if pv[j]==0 else(Z1 if pv[j]==ONE else dyn(pv[j])))for j in MB_S if not(s.cube>>j)&1})
   s.rep19.append([pack19(t)|(1<<31)for t in ln])
  s.dyn=[sum(p.c<0 for p in P.values())for P in s.planes]
  if s.k==4:s.nr*=2;s.nb=2;s.nl*=2;s.planes+=s.planes;s.dyn*=2;s.k=3;s.rep19.append(s.rep19[0])
  if lid in(0,5):
   s.whi={};s.sp_hi_v=[s.planes[0][j].v for j in SP_HI];assert len(s.sp_hi_v)==9
   for b14 in(0,1):
    pr=_cp(49,lambda b14=b14:w6_core({j:dyn(0,0,40+i)for i,j in en(SP_HI)},{j:dyn(0,0,30+i)for i,j in en(ZNQ_HI)},{14+i:dyn(0,0,i)for i in rn(18)},{j:dyn(0,0,18+i)for i,j in en(KZB_HI)},lid,14,Z1 if b14 else Z0))
    rp=cr_(pr,_r(rn(30))+_m(0,19),_r(rn(9)),32);assert not rp.n_spills;s.whi[b14]=rp
  else:
   s.w6r={};s.sp_dyn=[];qi={j:i for i,j in en(ZNQ_13)};ci={j:13+i for i,j in en(rn(6,32))};ki={j:39+i for i,j in en(KZB)}
   for b in rn(s.nb):
    dj=[j for j in sorted(s.planes[b])if s.planes[b][j].c<0];s.sp_dyn.append(dj);si={j:55+i for i,j in en(dj)}
    for nw1 in(0,1):
     def fw(nw1=nw1,b=b,si=si):
      SP={j:(pl if pl.c>=0 else dyn(0,0,si[j]))for j,pl in s.planes[b].items()}
      for bb in CCAND:
       if(s.cube>>bb)&1:SP[bb]=Z1 if(b and bb==7)else Z0
      return w6_core(SP,{j:dyn(0,0,qi[j])if j in qi else Z0 for j in rn(32)},{j:dyn(0,0,ci[j])for j in rn(6,32)},{j:dyn(0,0,ki[j])for j in KZB},lid,6,None,nw1)
     pr=_cp(55+len(dj),fw);rp=cr_(pr,_m(12,13)+_r(rn(42))+_m(25,len(dj)),_m(0,len(pr.outs))if b==0 else _r(rn(12,12+len(pr.outs))),48,rn(42)if b==0 else())
     assert not rp.n_spills;s.w6r[(b,nw1)]=rp
class Env:
 def __init__(s):
  s.Lt=setup_l();s.lid=[int(c)for c in LISTID];s.lists={};s.rep={}
  s.cls=[dict(c7=c7,base=b,b19=pack19(b),b19x8=rep8(pack19(b)),mask=m,n=n,lid=s.lid[ci])for ci,(c7,b,m,n)in en(CLASSES)]
  for ci,l in en(s.lid):s.rep.setdefault(l,ci)
  c7s=[c['c7']for c in s.cls];pv=pfv(c7s+[c7s[0]]*(256-NCLS));s.C7_raw=[pv[j]for j in C7_DYN]
  assert[j for j in rn(32)if pv[j]not in(0,ONE)]==C7_DYN and sum(1<<j for j in rn(32)if pv[j]==ONE)==C7_CONST
  ctb=[j for j in rn(32)if j!=3]
  def ff7():
   C7p,Tp=[Z0]*32,[Z0]*32
   for i,j in en(C7_DYN):C7p[j]=dyn(0,0,i)
   for i,j in en(ctb):Tp[j]=dyn(0,0,15+i)
   W=add(C7p,Tp,need=set(NEEDF7));return[force(f7_test({j:W[j]for j in NEEDF7}))]
  s.F7_reg=cr_(_cp(46,ff7),_m(0,15)+_r(rn(31)),[('R',0)],15);assert not s.F7_reg.n_spills and len(s.F7_reg.ops)==121
  s.build_r16();pf,s.valid_u=compile_fpre_ssa(s.FIRST,s.SECOND);s.UKER=compile_u_reg(pf)
  for lid in(0,1,5,6):s.getlist(lid)
  s.f6_up={};s.f6_cm={};s.comb_reg={}
  for fl9 in sorted({tuple(s.lists[l].whi[b].flips)for l in(0,5)for b in(0,1)}):
   for w89 in rn(8):
    def fup(fl9=fl9,w8=w89&1,w9=(w89>>1)&1,w10=(w89>>2)&1):
     u1,x15,x16,w25,w26,w27,_,w29,w30=dvec(9,0,fl9)
     return[f6_m(u1,x15,x16,inv(w25)if w8 else w25,w26 if w9 else inv(w26),w27 if w10 else inv(w27),w29,w30)]
    rp=cr_(_cp(9,fup),_r(rn(9)),[('R',9)],0,rn(9));assert rp.n_spills==rp.n_ld==rp.n_st==0;s.f6_up[(fl9,w89)]=rp
   for x2w in(0,1,2):
    def fcm(fl9=fl9,x2w=x2w):
     m,w14,w29,w30=dyn(0,0,0),dyn(0,fl9[6],1),dyn(0,fl9[7],2),dyn(0,fl9[8],3)
     return[force(andf(m,inv(w29),0))]if x2w==2 else[force(andf(m,inv(andf(w29,andf(w30,inv(w14)if x2w else w14,w29.f),0)),0))]
    rp=cr_(_cp(4,fcm),_r((9,6,7,8)),[('R',10)],0,rn(10));assert rp.n_spills==rp.n_ld==rp.n_st==0;s.f6_cm[(fl9,x2w)]=rp
  for lid in(1,6):
   for b in(0,1):
    fl=s.lists[lid].w6r[(b,1)].flips;assert s.lists[lid].w6r[(b,0)].flips==fl[:6]
    for sd in(0,1):
     bk=2*b+sd;fl6=tuple(fl[6*sd:6*sd+6])
     if(bk,fl6,0)not in s.comb_reg:
      for s3 in rn(8):
       rp=cr_(_cp(6,lambda s3=s3,fl6=fl6:[f6_comb(dyn(0,fl6[0],0),s3,*dvec(5,1,fl6[1:]))]),_r(rn(6*bk,6*bk+6)),[('R',24)],0,rn(24))
       assert rp.n_spills==rp.n_ld==rp.n_st==0;s.comb_reg[(bk,fl6,s3)]=rp
 def getlist(s,lid):
  if lid not in s.lists:c7,b,m,_=CLASSES[s.rep[lid]];s.lists[lid]=ListData(m,sorted(a^b for a in class_members(c7,b,m)),lid)
  return s.lists[lid]
 def members(s,ci):return[s.cls[ci]['base']|x for x in s.getlist(s.lid[ci]).s]
 def f7_plane(s,x,R_):
  T=tpl_int((C7_CONST-x)&M32,L_CT)
  for i,j in en(j for j in rn(32)if j!=3):R_[i]=T[j]
  s.F7_reg.run(R_,s.C7_raw);return R_[0]&((1<<NCLS)-1)
 def build_r16(s):
  s.LC={};s.VA={};s.FIRST=[0]*32768;s.SECOND=[0]*512
  ML,VL,MM,VM=E16M&0x1ff,E16V&0x1ff,(E16M>>9)&0x7fff,(E16V>>9)&0x7fff;EVM=[e for e in rn(32768)if(e&MM)==VM]
  for l in FL:
   L=s.Lt[l];tx=L['tx'];a12,a13,a14,a15=(tx[0][i]for i in(12,13,14,15))
   c=s.LC[l]=dict(C=L['C16'],cxA=(-a12+S0(a15)+MAJ(a15,a14,a13))&M32,Ex15=tx[1][15])
   s.VA[l]=0x20000000|(a15&0x02000000);Clo,Chi,Al,Am0=c['C']&0x1ff,c['C']>>9,c['cxA']&0x1ff,c['cxA']>>9;los={};his={}
   for lo in rn(512):
    t=lo+Clo;el=t&0x1ff;tA=el+Al;Alo=tA&0x1ff
    if(el&ML)==VL and not((el^c['Ex15'])&0x10):los[lo]=(t>>9,tA>>9,(Alo>>6)&1,(Alo>>8)&1)
   for st in sorted(set(los.values())):
    cin,cA,a6,a8=st;wA=(((~a15>>15)&1)<<6)|(((a15>>23)&1)<<14)|((a6^1)<<9)|(a8<<8);ms=[]
    for m in sorted((e-Chi-cin)&0x7fff for e in EVM):
     v=((m+Chi+cin)&0x7fff)+Am0+cA
     if(v&0x4340)==wA and(v>>11^v)&1:ms.append(m)
    if ms:his[st]=ms
   assert len(his)<=2
   for idx,(st,ms)in en(his.items()):
    b=1<<(32*idx+l)
    for lo,state in los.items():
     if state==st:s.SECOND[lo]|=b
    for m in ms:s.FIRST[m]|=b
  assert sum(map(bool,s.FIRST))==2207
 def filt_mid(s,f,mid):T=f&s.SECOND[mid];return(T|(T>>32))&M32
 def filt(s,u):return s.filt_mid(s.FIRST[(u>>9)&0x7fff],u&0x1ff)
 def exact(s,u,l):c=s.LC[l];e=u+c['C'];A=e+c['cxA'];return((e&0x40000000)|((A&0x22000000)^s.VA[l]))==0,EX_OPS
r16_ref=lambda E_,u,l:(((E_.LC[l]['C']+u)&M32)&E16M)==E16V and row16_ok(E_.Lt[l],(E_.LC[l]['C']+u)&M32)
_E0=Env();UKER=_E0.UKER;F7_OPS=len(_E0.F7_reg.ops);F_PRE_OPS=len(UKER['fpre_c'].ops)
K_COM,K_E0,K_E0I,K_C4_0,K_C4_1,K_ECI,K_STEP,K_FLAT=(len(UKER[k].ops)for k in('com','e0','e0i','c4_0','c4_1','eci','step','flat'))
STEP_SC,BATCH_SC,CTRL_FB,PARTCH=26,24,16,[(0,13),(13,13),(26,13),(39,13),(52,12)]
ROW_FIX={170:42,176:Fr(179297,10000),194:Fr(208133,10000),216:Fr(10161979,500000),225:Fr(20196831,1000000),256:Fr(244081,10000)}
ROW_MAX={170:74,176:74,194:79,216:82,225:85,256:90}
sfix,smax,SCAN_FIX=ROW_FIX.__getitem__,ROW_MAX.__getitem__,ROW_FIX[256]
SCAN_LANE,CLS_LANE,SURV_LANE,EX_OPS,ZLOADS,SURV_FIX_V2=5,5,6,13,len(ZNQ_13),69
RUN_CU_R,GATH_REP,UNP_PEN=5,Fr(39,4),Fr(6)
TC_CB14,TC_KZ14,CPREP_14,CPREP_16=tc(L_CB14),5+sum(map(tc,L_KZ14)),51,30+tc(L_CB6)+sum(map(tc,L_KZ))
CV_PL=4*tc(L_32)+tc(L_22)+tc(L_24)+174;FB_DET_V2=111+tc(L_Q13)+CV_PL
CT_DET=3+tc(L_CT)+F7_OPS;CT_SCAN=ROW_FIX[NCLS];FB_SKIP=1;PPASS=Fr(549066752,1<<32);FIXED=30+CTRL_FB+FB_SKIP+CT_DET
RARE_LU,RECOMP,ROWCHECK,ROWCOMP,OUTCMP,EXR,C_REF,SB_FB=2,35,53,106,16,22,2644,2644
P7,P6,R16F,NSURV,MU,PNZ=Fr(68157440,1<<32),Fr(287309824,1<<32),Fr(2097152,1<<32),32,Fr(1,256),Fr(63512,1<<24)
Q3_LOG2,EXQ,PRE_OPS,AS,SLACK,NVAR=-71.4162,Fr(2482,1000),1<<38,2707315195888,Fr(1,15000),sum(c[3]for c in CLASSES)
P_FPRE,P_FPRE15=Fr(485,8192),Fr(9011,524288);P_NZ16=Fr(1)-(Fr(1)-P_FPRE)**16;TAIL_PASS=Fr(2400)
POST_U_256=Fr(F_PRE_OPS+TR_OUT16+TR_OUT8+48)+Fr(64)*P_NZ16+Fr(256*9)*P_FPRE+Fr(256*12)*P_FPRE15
POST_U_MAX=F_PRE_OPS+TR_OUT16+TR_OUT8+48+64+256*21;C_FLAT_G=(Fr(TR_IN22+K_FLAT)+POST_U_256)/Fr(256)
def _cube_tabs():
 ce,cm={},{}
 for I in(1,4,5,8,9,12,13):
  iis,cus=subs(I),subs(0xd^I);tc_=den=mx=0
  for cu in cus:
   cf=3*bc(cu)
   for e0l in rn(16):
    blo=2+e0l+cu;c4v=sorted({(blo+ii)>>4 for ii in iis});c42=len(c4v)-1
    for cl in rn(16):
     co=TR_IN19+BATCH_SC+K_COM+K_E0+K_C4_0+9+cf+(60+K_E0I+K_C4_1+9+cf if c42 else 0)
     for v in c4v:
      bri=[ii for ii in iis if((blo+ii)>>4)==v];cecs=sorted({(((blo+ii)&0xf)+cl)>>4 for ii in bri})
      if len(cecs)==2:co+=K_ECI
      cii=cel=0
      for ecv in cecs:
       si=[ii for ii in bri if((((blo+ii)&0xf)+cl)>>4)==ecv];oi,fc=best_sub(si,blo,cii,cel);cii=oi[-1];cel=(blo+cii)&0xf;co+=fc+len(si)*(K_STEP+STEP_SC)
     tc_+=co;den+=1;mx=max(mx,co)
  ce[I]=Fr(tc_,den);cm[I]=mx
 return ce,cm
CUBE_EXP,CUBE_MAX=_cube_tabs()
C_CUBE_G={I:(CUBE_EXP[I]+(1<<bc(I))*POST_U_256)/Fr(256<<bc(I))for I in CUBE_EXP}
T_OPT={I:int(round(float((CUBE_EXP[I]+(1<<bc(I))*POST_U_256)/((1<<bc(I))*(C_FLAT_G+UNP_PEN)))))for I in CUBE_EXP}
class Mc:
 def __init__(s):s.n=0;s.cat={};s.cnt={}
 def add(s,c,k):s.n+=k;s.cat[c]=s.cat.get(c,0)+k
 def count(s,c,k=1):s.cnt[c]=s.cnt.get(c,0)+k
def scan_parts(mc,cat,pl,per,fix=None):
 fix=SCAN_FIX if fix is None else fix;o=[]
 for r in rn(4):
  pt=(pl>>(64*r))&M64
  for sh,w in PARTCH:
   c=(pt>>sh)&((1<<w)-1)
   while c:o.append((r,sh+(c&-c).bit_length()-1));c&=c-1
 mc.add(cat,math.ceil(fix)+per*len(o));return o
def u_ref(cv,a0):
 A={-1-i:cv[i]for i in rn(4)};E={-1-i:cv[4+i]for i in rn(4)};A[0],A[1]=a0,A1
 E[0]=_stE(A,0);W0=_stW(A,E,0);E[1]=_stE(A,1);W1=_stW(A,E,1);return(W0+s0(W1))&M32
def u_sc(p,a0):e0=(a0+p['e0b'])&M32;return(e0+s0((p['kap1']-S0(a0)-(a0&p['x12'])-S1(e0)-((e0&p['X'])^p['Em2']))&M32)+p['C'])&M32
def _inc(d,k,v=1):d[k]=d.get(k,0)+v
def process_cv(mc,cv,env,st,chk=None,only=None):
 fd=[];x,am2=cv[0],cv[1];R_=[0]*64;SP_=[0]*24;ma,mn=mc.add,mc.count;ma('ct',CT_DET)
 pl=env.f7_plane(x,R_)
 if chk:chk('classes',cv,None,pl)
 if only is not None:pl&=sum(1<<c for c in only);ma('ct',1)
 if not pl:return fd
 cls=[64*r+i for r,i in scan_parts(mc,'ct',pl,CLS_LANE,sfix(NCLS))];_inc(st,'classes',len(cls))
 if not cls:return fd
 q=A1^x;qe=A1_EFF^x;CB2=((C6-am2)+(A1&x))&M32;KXA=(K3C-AA+x)&M32;ma('fb',FB_DET_V2)
 Tq=tpl_int(qe,L_Q13);q13=[Tq[j]for j in ZNQ_13];qhi=[Tq[j]for j in ZNQ_HI];pre=cv_pre(Mach(),cv)
 x12=pre['x12'];zkv=(pre['kap1']+3+0xe0003800+((~x12)&0x18010002))&M32
 ze,zx,zX,zEm,zk,zC=tpl_int(pre['e0b'],L_32),tpl_int(x12,L_22),tpl_int(pre['X'],L_32),tpl_int(pre['Em2'],L_32),tpl_int(zkv,L_32),tpl_int(pre['C'],L_24)
 M_=[0]*UM_LEN
 for i in rn(32):M_[ZE+i],M_[ZXX+i],M_[ZEM+i],M_[ZK+i]=ze[i],zX[i],zEm[i],zk[i]
 for i,j in en(A0P22):M_[ZX+i]=zx[j]
 for i in rn(24):M_[ZC+i]=zC[i]
 uk=env.UKER;e0l0,cl0=pre['e0b']&0xf,pre['C']&0xf;gs=set();st['goodset']=gs;bks={};flb=[[],0]
 ns0r,s1r,zpr,zer=uk['ns0r'],uk['s1r'],uk['zpr'],uk['zer']
 def rpost(ur,fp,vm,b32,isf,cui):
  fp.run(R_,M_);pm=R_[fp.out_regs[0]];ma('postu',F_PRE_OPS)
  if vm!=ONE:pm&=vm;ma('postu',2)
  M_[302:318]=tr_out16([R_[ur[j]]for j in rn(9,24)]+[R_[ur[8]]]);M_[318:326]=tr_out8([R_[ur[j]]for j in rn(8)]);ma('postu',TR_OUT16+TR_OUT8+48)
  mn('fpre_lanes',bc(vm));mn('fpre_pass',bc(pm))
  if chk:
   for p in rn(256):
    if(vm>>p)&1:pk=(b32[p&31]>>(32*(p>>5)))&0x3fffff;chk('u24',cv,(unpack22(pk)if isf else unpack19(pk,cui),sum(((R_[ur[j]]>>p)&1)<<j for j in rn(24))),(pm>>p)&1)
  for j in rn(16):
   s16=16*j;c16=(pm>>s16)&0xffff
   if not c16:continue
   ma('postu',4)
   for ih,by in((0,c16&0xff),(1,c16>>8)):
    b,bk,s8=by,8*ih,s16+8*ih
    while b:
     ix=(b&-b).bit_length()-1;b&=b-1;t=M_[302+bk+ix]>>s16;f=env.FIRST[t&0x7fff];ma('postu',9)
     if not f:continue
     mn('fpre_first15_pass');ma('postu',12);G=env.filt_mid(f,((t>>7)&0x100)|((M_[318+ix]>>s8)&0xff))
     if not G:continue
     p=s16+bk+ix;pk=(b32[p&31]>>(32*(p>>5)))&0x3fffff;a0=unpack22(pk)if isf else unpack19(pk,cui);u=u_sc(pre,a0)
     if chk:chk('filt',cv,(a0,u),G)
     ma('surv',SURV_FIX_V2);mn('survlanes');ls=[]
     for l in FL:
      if(G>>l)&1:
       ok,ops=env.exact(u,l);ma('surv',SURV_LANE+ops);mn('survl')
       if ok:ls.append(l)
     if ls:
      _inc(st,'r16');mn('r16_pass');ma('rare',1+RARE_LU+RECOMP)
      r=step3b(mc,cv,a0,w6of(a0,x,am2),(c7of(a0)-x)&M32,ls,env.Lt)
      if r:fd.append((a0,r))
 mkvm=lambda n:ONE if n==256 else sum(1<<(32*(i&7)+(i>>3))for i in rn(n))
 def fls0(m):
  for bb in(1,4,8):
   if m&bb:
    for si in S0FI[bb]:R_[ns0r[si]]^=ONE
 def rcube(I,cu,b32,nr):
  iis=subs(I);blo=2+e0l0+cu;R_[:19],tp=transpose_in(b32,19);assert tp==TR_IN19
  uk['com'].run(R_,M_);ma('ubatch',TR_IN19+BATCH_SC+K_COM)
  c4v=sorted({(blo+ii)>>4 for ii in iis});R_[uk['fc4']]=ONE if c4v[0]else 0;uk['e0'].run(R_,M_);ma('ubatch',K_E0)
  if len(c4v)==2:
   for i,r in en(uk['a0r']):M_[M_A0I+i]=R_[r]
   for i,r in en(uk['e0r']):M_[M_E0+i]=R_[r]
   ma('ubatch',60)
  vm=mkvm(nr);cf=3*bc(cu)
  for bi,v in en(c4v):
   bri=[ii for ii in iis if((blo+ii)>>4)==v];cecs=sorted({(((blo+ii)&0xf)+cl0)>>4 for ii in bri})
   if bi==0:R_[uk['fec0']]=ONE if cecs[0]else 0;uk['c4_0'].run(R_,M_);ma('ubatch',K_C4_0+9+cf)
   else:uk['e0i'].run(R_,M_);R_[28]=ONE if cecs[0]else 0;uk['c4_1'].run(R_,M_);ma('ubatch',K_E0I+K_C4_1+9+cf)
   for i,r in en(ns0r):R_[r]=M_[M_NS0+i]
   fls0(cu);cii=cel=0
   for ei,ecv in en(cecs):
    if ei:uk['eci'].run(R_,M_);ma('ubatch',K_ECI)
    oi,_=best_sub([ii for ii in bri if((((blo+ii)&0xf)+cl0)>>4)==ecv],blo,cii,cel)
    for ii in oi:
     dii=cii^ii;fls0(dii);e0l=(blo+ii)&0xf;de=cel^e0l
     for bt in rn(4):
      if(de>>bt)&1:
       for o_ in(0,4,8):R_[s1r[o_+bt]]^=ONE
     cii,cel=ii,e0l;cui=cu|ii;plo=29-(cui&x12&0xd)-(((e0l&pre['X'])^pre['Em2'])&0xf);ecl=(e0l+cl0)&0xf
     for j in rn(5):R_[zpr[j]]=ONE if(plo>>j)&1 else 0
     for j in rn(4):R_[zer[j]]=ONE if(ecl>>j)&1 else 0
     uk['step'].run(R_,M_);ma('ubatch',K_STEP+STEP_SC+3*(bc(dii)+bc(de)));rpost(uk['urc'],uk['fpre_c'],vm,b32,0,cui)
  mn('cube_batches')
 def rflat(b32,nl):
  R_[:22],tp=transpose_in(b32,22);assert tp==TR_IN22
  uk['flat'].run(R_,M_);ma('ubatch',TR_IN22+K_FLAT);rpost(uk['urf'],uk['fpre_f'],mkvm(nl),b32,1,0);mn('flat_batches')
 def gath(lst,ci,I,m,cu,nl,b,pv,bx8,bxor,nsv):
  nonlocal flt
  if m==1:bk=flb;bx=bx8^rep8(cu3(cu)<<19);b22=bxor|(cu3(cu)<<19);ma('gather',2)
  else:bk=bks.setdefault((I,cu),[[],0]);bx=bx8
  occ=bk[1]&B31;bk[1]^=bx&(occ-(occ>>31));ma('gather',5);rt=lst.rep19[b]
  for r,i in scan_parts(mc,'scan',pv,SCAN_LANE,sfix(nl)):
   rs=rt[64*r+i];ma('gather',4);mn('reps')
   if m==1:
    flt+=1;_inc(st,'pairs')
    if chk:gs.add((ci,unpack22((rs^b22)&0x3fffff)))
   else:
    _inc(byI,(I,cu));_inc(st,'pairs',m)
    if chk:
     r19=(rs^bxor)&0x7ffff
     for ii in subs(I):gs.add((ci,unpack19(r19,cu|ii)))
   bk[1]=((bk[1]<<32)|rs)&ONE
   if bk[1]>>255:
    ma('gather',6);bk[0].append((bk[1]&CLR31)^bx);bk[1]=0
    if len(bk[0])==32:
     SP_[:nsv]=R_[:nsv];ma('gather',2*nsv);(rflat(bk[0],256)if m==1 else rcube(I,cu,bk[0],256));R_[:nsv]=SP_[:nsv];bk[0]=[]
  occ=bk[1]&B31;bk[1]^=bx&(occ-(occ>>31));ma('gather',5)
 ub0=mc.cat.get('ubatch',0)+mc.cat.get('postu',0);byI={};flt=0
 for ci in cls:
  c=env.cls[ci];lid=c['lid'];lst=env.getlist(lid);bs,b19,bx8=c['base'],c['b19'],c['b19x8']
  KZ=(KXA-(bs&FA))&M32;CB3=CB3_of(CB2,bs,q,KZ,lid,0xd);I=(q&0xd)|(CB3&1);Q0=0xd^I;m=1<<bc(I);cus=subs(Q0)
  if lid in(0,5):
   mn('lid05_cls');w0,c0,w1,c1,b14_1=scalar_lo14(CB3,KZ,qe);ma('cprep',CPREP_14+12*len(cus));hg={}
   for b,wlo,c14,b4 in((0,w0,c0,0),(1,w1,c1,b14_1)):
    for cu in cus:
     wc=wlo-cu;w14=wc&0x3fff
     if(((w14>>1)^(w14>>12))&1)==0:hg.setdefault((c14-(wc<0),b4),{}).setdefault((w14>>8)&7,[]).append((b,cu,2 if(((w14>>13)^(w14>>2))&1)else((w14>>3)&1)))
     elif chk:chk('plane',cv,(ci,b,cu),0)
   if hg:
    WM=qhi+lst.sp_hi_v;nl=lst.nl[0];ml=(1<<nl)-1;Tk=zNKZt(KZ,1)
    for(hd,b4),wm in hg.items():
     mn('lid05_whi14');Tc=tpl_int((((CB3>>14)+hd)&0x3ffff)<<14,L_CB14)
     R_[:18]=[Tc[14+i]for i in rn(18)];R_[18:30]=[Tk[j]for j in KZB_HI]
     rp=lst.whi[b4];rp.run(R_,WM);fl=tuple(rp.flips);ma('w6',TC_KZ14+TC_CB14+len(rp.ops))
     for w8,it in wm.items():
      ur=env.f6_up[(fl,w8)];ur.run(R_,WM);ma('w6',len(ur.ops))
      for b,cu,x2 in it:
       mn('lid05_survbcu');cr=env.f6_cm[(fl,x2)];cr.run(R_,WM);pv=R_[10]&ml;ma('w6',15+len(cr.ops))
       if chk:chk('plane',cv,(ci,b,cu),pv)
       gath(lst,ci,I,m,cu,nl,b,pv,bx8^(R8B3 if b else 0),b19^(8 if b else 0),10)
  else:
   cb6=CB3&0x3e;nw1=(Q0!=0)and(cb6<2*(Q0&1)+(Q0&12));ma('cprep',CPREP_16);Tc,Tk=tpl_int(CB3,L_CB6),zNKZt(KZ);WM=[0]*48;WM[12:25]=q13
   R_[:26]=[Tc[6+i]for i in rn(26)];R_[26:42]=[Tk[j]for j in KZB]
   for b in(0,1):
    WM[25:25+len(lst.sp_dyn[b])]=[lst.planes[b][j].v for j in lst.sp_dyn[b]];rb=lst.w6r[(b,nw1)];rb.run(R_,WM);ma('w6',len(rb.ops))
   nld=12 if nw1 else 6;R_[:nld]=WM[:nld];ma('w6',nld);f0,f1=lst.w6r[(0,1)].flips,lst.w6r[(1,1)].flips
   for cu in cus:
    sv_=2*(cu&1)+(cu&12);b6=int(cb6<sv_);s3=((cb6-sv_)>>1)&7
    if cu:ma('runs',RUN_CU_R)
    for b,fl_ in((0,f0),(1,f1)):
     cp=env.comb_reg[(2*b+b6,tuple(fl_[6*b6:6*b6+6]),s3)];cp.run(R_,WM);pv=R_[24]&((1<<lst.nl[b])-1);ma('w6',len(cp.ops)+1)
     if chk:chk('plane',cv,(ci,b,cu),pv)
     gath(lst,ci,I,m,cu,lst.nl[b],b,pv,bx8,b19,24)
 for(I,cu),(ws,acc)in bks.items():
  na=bc(acc&B31);rem=8*len(ws)+na
  if not rem:continue
  ma('ubatch',10)
  if rem>=T_OPT[I]:
   if na:ws.append(acc&CLR31)
   rcube(I,cu,ws+[0]*(32-len(ws)),rem)
  else:
   iis=subs(I)
   for r19 in[(w>>(32*k))&0x7ffff for w in ws for k in rn(8)]+[(acc>>(32*(na-1-k)))&0x7ffff for k in rn(na)]:
    for ii in iis:
     ma('ubatch',int(UNP_PEN));flb[1]=((flb[1]<<32)|r19|(cu3(cu|ii)<<19)|(1<<31))&ONE
     if flb[1]>>255:
      ma('gather',5);flb[0].append(flb[1]&CLR31);flb[1]=0
      if len(flb[0])==32:rflat(flb[0],256);flb[0]=[]
 naf=bc(flb[1]&B31)
 if flb[0]or naf:
  rf=8*len(flb[0])+naf;ma('ubatch',10)
  if naf:flb[0].append(flb[1]&CLR31)
  rflat(flb[0]+[0]*(32-len(flb[0])),rf)
 ideal=flt*float(C_FLAT_G)+sum(cnt*(1<<bc(I))*float(C_CUBE_G[I])for(I,_),cnt in byI.items())
 mn('tail_extra_x100',int(round(((mc.cat.get('ubatch',0)+mc.cat.get('postu',0))-ub0-ideal)*100)))
 return fd
def mk_chk(env,bad):
 def chk(kind,cv,a,b):
  if kind=='classes':bad['cls']+=sum(((b>>c)&1)!=int(F7((env.cls[c]['c7']-cv[0])&M32))for c in rn(NCLS))+int((b>>NCLS)!=0)
  elif kind=='plane':
   ci,bi,cc=a;lst=env.getlist(env.cls[ci]['lid']);bs=env.cls[ci]['base'];f4=lst.cube>0xd
   for L in rn(256):
    rep=(lst.reps[L]if f4 else lst.reps[256*bi+L])if L<lst.nl[bi]else lst.reps[0]
    bad['plane']+=((b>>L)&1)!=(int(F6(w6of(bs|rep|(0x80 if f4 and bi else 0)|cc,cv[0],cv[1])))if L<lst.nl[bi]else 0)
  elif kind=='u24':
   a0,u24=a;ur=u_ref(cv,a0);bad['addr']+=u24!=(ur&0xffffff)
   if not b:bad['row16']+=int(env.filt(ur)!=0)
  else:
   a0,u=a;G=b;bad['addr']+=u!=u_ref(cv,a0)
   for l in FL:r=r16_ref(env,u,l);bad['row16']+=(r and not(G>>l)&1)or bool((G>>l)&1 and env.exact(u,l)[0])!=r
 return chk
def online_trial(rng,env,mfb=64,samp=12,ncls=3,ufb=64):
 bad=dict(cls=0,plane=0,goodset=0,addr=0,row16=0,cells=0);st={};mc=Mc();fp=[];chk=mk_chk(env,bad)
 for _ in rn(mfb):
  w=first_block(Mach(),rng);cv=compress(IV,w);_inc(st,'fb');mc.add('fixed',30+CTRL_FB+FB_SKIP)
  pc=[c for c in rn(NCLS)if F7((env.cls[c]['c7']-cv[0])&M32)]
  if not pc:mc.add('fixed',CT_DET);continue
  use=pc[:ncls];st['m0']=w;process_cv(mc,cv,env,st,chk,use)
  want={(c,a0)for c in use for a0 in env.members(c)if F6(w6of(a0,cv[0],cv[1]))};got=st['goodset'];bad['goodset']+=want!=got
  for c,a0 in sorted(got)[:2]:
   wx,wy=words_from_cv(cv,a0);bad['cells']+=not(F7(wx[7])and F6(wx[6])and F7((c7of(a0)-cv[0])&M32))
   if len(fp)<samp:
    for l in rn(32):
     (x14,x15),(y14,y15)=lstar(l);tx,ty=trace(cv,wx+[x14,x15],16),trace(cv,wy+[y14,y15],16)
     bad['cells']+=not all(row_ok(tx,ty,i,i not in(6,7))for i in rn(-4,16))
    fp.append((wx,wy))
  break
 up=uh=0;R_=[0]*64
 for _ in rn(ufb):cv=compress(IV,first_block(Mach(),rng));pl=env.f7_plane(cv[0],R_);chk('classes',cv,None,pl);up+=bc(pl);uh+=pl!=0
 if fp:fp[0]=(st['m0'],)+fp[0]
 return(fp[0]if fp else None),dict(uncond_first_blocks=ufb,uncond_class_passes=up,uncond_blocks_with_pass=uh,first_blocks=st.get('fb',0),classes=st.get('classes',0),
  good_pairs=st.get('pairs',0),survivors=mc.cnt.get('survl',0),counted_ops=mc.n,class_lane_mismatches=bad['cls'],pass_lane_mismatches=bad['plane'],
  goodset_mismatches=bad['goodset'],address_mismatches=bad['addr'],row16_mismatches=int(bad['row16']),cell_mismatches=bad['cells'])
def ladder_trial(rng,env,nblk=4,scan=3000):
 nm=('w6','lo','mid','r16');lv={k:[0,0,0,0]for k in nm};bl=cl=0;kp=None
 for _ in rn(scan):
  w=first_block(Mach(),rng);cv=compress(IV,w);x,am2=cv[0],cv[1];pc=[c for c in rn(16)if F7((env.cls[c]['c7']-x)&M32)]
  if len(pc)<2:continue
  bl+=1;cl+=len(pc);nv=0;S=dict.fromkeys(nm,0);kp=w
  for c in pc[:4]:
   for a0 in env.members(c):
    nv+=1
    if not F6(w6of(a0,x,am2)):continue
    S['w6']+=1;u=u_ref(cv,a0)
    if not env.FIRST[(u>>9)&0x7fff]:continue
    S['lo']+=1;G=env.filt(u)
    if not G:continue
    S['mid']+=1;S['r16']+=any(env.exact(u,l)[0]for l in FL if(G>>l)&1)
  pv=nv
  for k in nm:v=lv[k];v[0]+=pv;v[1]+=S[k];v[2]+=S[k]*(S[k]-1)//2;v[3]+=pv*(pv-1)//2;pv=S[k]
  if bl>=nblk:break
 obs=dict(first_blocks=bl,classes=cl,w6_cand=lv['w6'][0],w6_candpairs=lv['w6'][3])
 for k in nm:obs[k+'_pass'],obs[k+'_copairs']=lv[k][1],lv[k][2]
 return kp,obs
def ladder_witness(m0):
 a=m0+bytes(64);da=digest(a)
 for i in rn(1,4096):
  b=m0+bytes(60)+struct.pack('>I',i)
  if(digest(b)[-1]^da[-1])&15==0:return a,b
def detect(env,cv,mx,my,c,a0):mc=Mc();fnd=process_cv(mc,cv,env,{},None,[c]);return int(any(f[0]==a0 and f[1][1]==mx and f[1][2]==my for f in fnd)),mc.n
ORG_KEYS=('runs176','runs194','runs216','runs225','runs256','runs','pass_fbs','lid05_cls','lid05_whi14','lid05_survbcu','tail_extra_x100','fpre_lanes','fpre_pass','fpre_first15_pass','r16_pass')
_blk=lambda sd,i:compress(IV,[int.from_bytes(hashlib.shake_256((sd+str(i)).encode()).digest(64)[j:j+4],'big')for j in rn(0,64,4)])
def run_request(req):
 env=_E0;eid=req['experiment_id'];o=[];m4=[];pk=struct.pack;sw=eid.startswith
 def sp(rc,a,b):rc['message_a_hex'],rc['message_b_hex']=a,b
 for tr in req['trials']:
  t=tr['trial'];rng=Shake(eid+'|'+tr['seed']);rc=dict(trial=t,message_a_hex=None,message_b_hex=None)
  if sw('a0-sfs')and t<128:
   r=sfs_trial(rng,env.Lt,(7*t)%NCLS,env,pat=t%8)
   if r:
    cv,mx,my,obs=r
    if t<16:obs['detected_by_counted_program'],obs['counted_ops']=detect(env,cv,mx,my,obs['class_index'],env.members(obs['class_index'])[obs['variant_index']])
    sp(rc,pk('>24I',*(cv+mx)).hex(),pk('>24I',*(cv+my)).hex());rc['observations']=obs
  elif sw('a0-online')and t<8:
   pr,obs=online_trial(rng,env);rc['observations']=obs
   if pr and not any(v for k,v in obs.items()if'mis'in k):m0,wx,wy=pr;(x14,x15),(y14,y15)=lstar(13);sp(rc,pk('>32I',*(m0+wx+[x14,x15])).hex(),pk('>32I',*(m0+wy+[y14,y15])).hex())
  elif sw('h3-ladder')and t<16:
   w,obs=ladder_trial(rng,env);rc['observations']=obs
   if obs['r16_copairs']:a,b=ladder_witness(pk('>16I',*w));sp(rc,a.hex(),b.hex())
  elif sw(('h1-cv1','h3-cowpass'))and t<100:
   n=[0]*6
   if not m4:m4.extend(env.members(0)[:4])
   for i in rn(150):
    cv=_blk(tr['seed'],i);x=cv[0];p=F7((env.cls[0]['c7']-x)&M32);k=sum(F6(w6of(a,x,cv[1]))for a in m4)
    n[0]+=1;n[1]+=p;n[2]+=k;n[3]+=k>1;n[4]+=p*(k>0);n[5]+=p*k
   rc['observations']=dict(zip(('blocks','w7','w6','coW6','w7_and_w6','w7_w6_pairs'),n))
  elif sw('h6-orgstat')and t<64:
   n=[0]*len(ORG_KEYS);fm={sfix(nl):i for i,nl in en((176,194,216,225,256))};sv=globals()['scan_parts']
   def wr(mc,cat,pl,per,fix=None):
    r=sv(mc,cat,pl,per,fix)
    if cat=='scan':n[fm[SCAN_FIX if fix is None else fix]]+=len(r);n[5]+=len(r)
    return r
   globals()['scan_parts']=wr
   try:
    for i in rn(20):
     mc=Mc();st={};process_cv(mc,_blk(tr['seed'],i),env,st)
     if st.get('classes',0)>0:
      n[6]+=1
      for j_,k_ in en(ORG_KEYS[7:]):n[7+j_]+=int(mc.cnt.get(k_,0))
   finally:globals()['scan_parts']=sv
   rc['observations']=dict(zip(ORG_KEYS,n))
  o.append(rc)
 return dict(schema_version=1,trials=o)
LST=lambda lid:_E0.getlist(lid);lid_types=lambda:[(int(l),LISTID.count(l))for l in sorted(set(LISTID))];_L05C=None
def _lid05_counts():
 global _L05C
 if _L05C is not None:return _L05C
 eql=eh0=eh1=esv=Fr(0);eu0,eu1,ec0,ec1=[Fr(0)]*8,[Fr(0)]*8,[Fr(0)]*3,[Fr(0)]*3
 for Q0 in subs(0xd):
  wq=Fr(1 if Q0&1 else 3,16);cus=tuple(subs(Q0))
  for par,wp in(((0,Fr(1)),)if Q0&1 else((0,Fr(1,3)),(1,Fr(2,3)))):
   wqp=wq*wp;eql+=wqp*len(cus)
   for k11,b11,b41,wk in((0,0,0,Fr(15,32)),(1,0,0,Fr(15,32)),(1,1,0,Fr(1,32)),(0,1,0,Fr(3,128)),(0,1,1,Fr(1,128))):
    d0=k11<<11
    for q7 in(0,1):
     w=wqp*wk*Fr(1,16384);d1=(0x80 if q7 else 0x100)+((b11^k11)<<11);ch0=ch1=csv=0;cu0,cu1,cm0,cm1=[0]*8,[0]*8,[0]*3,[0]*3
     for k in rn(8192):
      cb=2*k+par;s0,s1=cb+d0,cb+d1;sh=su=0
      for b4,wlo,c14 in((0,s0&0x3fff,s0>>14),(b41,s1&0x3fff,s1>>14)):
       for cu in cus:
        wc=wlo-cu;w14=wc&0x3fff
        if((w14>>1)^(w14>>12))&1==0:
         csv+=1;hd=(b4<<2)|(c14-(wc<0)+1);bh=1<<hd
         if not(sh&bh):sh|=bh;ch1+=b4;ch0+=1-b4
         w8=(w14>>8)&7;bu=1<<((hd<<3)|w8)
         if not(su&bu):su|=bu;(cu1 if b4 else cu0)[w8]+=1
         (cm1 if b4 else cm0)[2 if(((w14>>13)^(w14>>2))&1)else((w14>>3)&1)]+=1
     eh0+=w*ch0;eh1+=w*ch1;esv+=w*csv
     for i in rn(8):eu0[i]+=w*cu0[i];eu1[i]+=w*cu1[i]
     for i in rn(3):ec0[i]+=w*cm0[i];ec1[i]+=w*cm1[i]
 _L05C=(eql,eh0,eh1,eu0,eu1,ec0,ec1,esv);return _L05C
def class_costs(lid):
 L=LST(lid);sr=Fr(20 if lid in(0,5)else 48,256)
 if lid in(0,5):
  eql,eh0,eh1,eu0,eu1,ec0,ec1,esv=_lid05_counts();nl=L.nl[0]
  h0,h1=len(L.whi[0].ops),len(L.whi[1].ops);f0,f1=tuple(L.whi[0].flips),tuple(L.whi[1].flips)
  u0,u1=[len(_E0.f6_up[(f0,k)].ops)for k in rn(8)],[len(_E0.f6_up[(f1,k)].ops)for k in rn(8)]
  c0,c1=[len(_E0.f6_cm[(f0,k)].ops)for k in rn(3)],[len(_E0.f6_cm[(f1,k)].ops)for k in rn(3)]
  return(Fr(CPREP_14)+12*eql+eh0*(TC_KZ14+TC_CB14+h0)+eh1*(TC_KZ14+TC_CB14+h1)+sum(eu0[i]*u0[i]+eu1[i]*u1[i]for i in rn(8))+sum(ec0[i]*c0[i]+ec1[i]*c1[i]for i in rn(3))+esv*(Fr(27)+sfix(nl))+eql*P6*L.nr*(GATH_REP+sr),
   Fr(CPREP_14+96+3*(TC_KZ14+TC_CB14+max(h0,h1))+16*(max(u0+u1)+max(c0+c1)+27+smax(nl))+8*L.nr*(11+sr)))
 tot=mx=Fr(0);f0,f1=L.w6r[(0,1)].flips,L.w6r[(1,1)].flips;ff=(tuple(f0[:6]),tuple(f0[6:]),tuple(f1[:6]),tuple(f1[6:]))
 for Q0 in subs(0xd):
  wq=Fr(1 if Q0&1 else 3,16);cus=subs(Q0);ms=2*(Q0&1)+(Q0&12)
  for cb5 in rn(32):
   cb6=2*cb5;nw1=(Q0!=0)and(cb6<ms);ce=cm=Fr(CPREP_16+len(L.w6r[(0,nw1)].ops)+len(L.w6r[(1,nw1)].ops)+(12 if nw1 else 6))
   for cu in cus:
    sv_=2*(cu&1)+(cu&12);b6=int(cb6<sv_);s3=((cb6-sv_)>>1)&7;rc=(RUN_CU_R if cu else 0)+len(_E0.comb_reg[(b6,ff[b6],s3)].ops)+len(_E0.comb_reg[(2+b6,ff[2+b6],s3)].ops)+24
    ce+=rc+sfix(L.nl[0])+sfix(L.nl[1]);cm+=rc+smax(L.nl[0])+smax(L.nl[1])
   ce+=len(cus)*P6*L.nr*(GATH_REP+sr);cm+=len(cus)*L.nr*(11+sr);tot+=wq*Fr(1,32)*ce;mx=max(mx,cm)
 return tot,mx
P_I={0:Fr(1,16),1:Fr(3,16),4:Fr(1,16),8:Fr(1,16),5:Fr(3,16),9:Fr(3,16),12:Fr(1,16),13:Fr(3,16)}
C3R=ROWCOMP+ROWCHECK+1;C3P=201+RECOMP+1+RARE_LU;C3L=8+2*C3R;C3T=4*C3R+15*ROWCOMP+OUTCMP+1
def expected(tp=TAIL_PASS):
 ct=CLS_LANE*NCLS*P7;pc=pr=Fr(0)
 for lid,cnt in lid_types():pc+=cnt*P7*class_costs(lid)[0];pr+=cnt*P7*P6*LST(lid).n
 up=pr*(P_I[0]*C_FLAT_G+sum(P_I[I]*C_CUBE_G[I]for I in C_CUBE_G))+PPASS*tp
 sv=pr*(PNZ*SURV_FIX_V2+MU*(SURV_LANE+EX_OPS));rr=pr*R16F*(C3P+C3L+Fr(1,512)*C3T);fb=PPASS*(FB_DET_V2+CT_SCAN)
 return dict(ct_var=ct,fbset=fb,perclass=pc,u_post=up,surv=sv,rare=rr,g=pr,vbar=ct+fb+pc+up+sv+rr)
def vmax_fb_value():
 tot=sum(cnt*class_costs(lid)[1]for lid,cnt in lid_types())
 mu=max(Fr(TR_IN22+K_FLAT+POST_U_MAX),max(Fr(CUBE_MAX[I]+(1<<bc(I))*POST_U_MAX)/Fr(1<<bc(I))for I in CUBE_MAX))
 return tot+Fr((NVAR+255)//256+16)*(mu+12)+Fr(NVAR)*(UNP_PEN+SURV_FIX_V2+NSURV*(SURV_LANE+EX_OPS)+Fr(11,10)*(C3P+NSURV*(C3L+C3T)))+24+CLS_LANE*NCLS+FB_DET_V2+CT_SCAN
def ledger(q3_log2=Q3_LOG2,show=True,ac_log2=48,slack=SLACK,pre_ops=PRE_OPS,tail_pass=TAIL_PASS):
 C=C_REF;ex=expected(tail_pass);g,vb=ex['g'],ex['vbar'];vm=vmax_fb_value();dd=lambda f:Dec(f.numerator)/Dec(f.denominator)
 fl=math.floor(q3_log2);q3=Fr(2)**fl*Fr(math.floor(2**(q3_log2-fl)*2**40),2**40)*EXQ;getcontext().prec=60
 mr=lambda pc:Fr(int(math.floor(-(Dec('0.61')-dd(pc)-Dec(2)**-60).ln()/(Dec(1)-(Dec(-10.4)*Dec(2).ln()).exp())*10**8))+1,10**8)
 pa=Fr(1,1<<24)
 def cb(nfb):
  mS=nfb*vb;t=slack*mS;k=t*t/(2*(nfb*Fr(vm)*vb+Fr(vm)*t/3))
  return Fr(int(((-dd(k)).exp()*10**30).to_integral_value(rounding='ROUND_CEILING')),10**30)
 for _ in rn(8):
  XR=mr(pa);nfb=int(-(-XR//(g*32*q3)));pc=cb(nfb);pa2=Fr(math.ceil(pc*10**8),10**8)
  if pa2==pa:break
  pa=pa2
 assert pc<=pa and XR>=mr(pa);VMAX=math.ceil((1+slack)*nfb*vb)
 T=Fr(2**ac_log2+AS+2**40)+Fr(nfb*SB_FB,C)+Fr(nfb*FIXED+VMAX+math.ceil(vm)+pre_ops+1600,C)+6
 TN=(T*C).numerator;assert(T*C).denominator==1;tl=math.ceil(math.log2(T)*1e5)/1e5;p5=int(round(tl*100000))
 out=dict(g=float(g),vbar=float(vb),fixed=FIXED,sb_fb=SB_FB,mu_req=float(XR),nfb=nfb,log2_nfb=math.log2(nfb),VMAX=VMAX,vmax_fb=float(vm),pcap_log2=math.log2(float(pc)),
  time_log2=tl,log2_T=math.log2(T),T_num=TN,T_den=C,tight_up=TN**100000<=(2**p5)*C**100000,tight_down=TN**100000>(2**(p5-1))*C**100000,
  success_lower_bound=1-math.exp(-(1-2.0**-10.4)*float(XR))-float(pa)-2.0**-60,pcap_assumed=pa,
  per_fb_units=float(Fr(SB_FB,C)+Fr(FIXED,C)+vb/C),preprocessing_log2=math.log2(2**ac_log2+AS+2**40+Fr(pre_ops,C)),
  slack=str(slack),parts={k:float(v)for k,v in ex.items()if k not in('g','vbar')})
 assert out['tight_up']and out['tight_down']and out['success_lower_bound']>0.39
 if show:
  for k,v in out.items():print('%-20s %s'%(k,v))
 return out
BYTES_PER_OP=8
def code_ops_sep(env=None):
 e=env or _E0;o=lambda ps:sum(len(p.ops)for p in ps)
 w05=o([e.lists[l].whi[b]for l in(0,5)for b in(0,1)])+o(e.f6_up.values())+o(e.f6_cm.values())
 w16=o([e.lists[l].w6r[(b,nw)]for l in(1,6)for b in(0,1)for nw in(0,1)])+o(e.comb_reg.values())
 uft=o([e.UKER[k]for k in('com','e0','e0i','c4_0','c4_1','eci','step','fpre_c','flat','fpre_f')])+F7_OPS+TR_IN19+TR_IN22+TR_OUT16+TR_OUT8+300
 return w05+w16+uft,w05,w16,uft
def memory_bytes(env=None):
 e=env or _E0;W=32;sl,_,_,_=code_ops_sep(e)
 sp_w=18+sum(sum(e.lists[l].dyn)for l in(1,6));se_w=sum(e.lists[l].nl[0]for l in(0,5))+sum(e.lists[l].nr for l in(1,6))
 tab=dict(s_planes=sp_w*W,s_entries=se_w*W,sum_spill=24*W,c7_planes=len(C7_DYN)*W,plane_table=256*W,first15_table=32768*8,second9_table=512*8,
  scan_table=8192*W,succ_table=8192*W,class_descriptors=NCLS*4*W,row16_constants=len(FL)*4*W,z_planes=(ZLOADS+12)*W,
  cv_planes_and_scratch=UM_LEN*W,rep_buffers=(6*33+33)*W,characteristic_and_Lstar=1280*W,chaining_value_constants=64*W,code=sl*BYTES_PER_OP+2500*8+2048)
 return tab,sum(tab.values())
def selftest():
 rr=random.Random(1);gb=rr.getrandbits;e=_E0;tot=ao=0;aa=M32
 for ci,(c7,bs,m,n)in en(CLASSES):
  mem=e.members(ci);tot+=len(mem)
  for a in mem:ao|=a;aa&=a
  assert len(mem)==n and all(in_G(a)and c7of(a)==c7 and(a&m)==(a^bs)and unpack19(pack19(a),a&0xd)==a and unpack22(pack22(a))==a for a in mem)
 assert(~(ao^aa)&M32)==A0CM and(aa&A0CM)==A0CV
 for l in(0,5):assert e.lists[l].rep19[0]is e.lists[l].rep19[1]and len(e.lists[l].sp_hi_v)==9
 sl,w05,w16,uft=code_ops_sep(e)
 print('cls=%d var=%d F7=%d FPRE=%d FLAT=%d(sp=%d) UKER=%d/%d/%d/%d/%d/%d/%d code_ops=%d=%d+%d+%d'%(NCLS,tot,F7_OPS,F_PRE_OPS,K_FLAT,UKER['flat'].n_spills,K_COM,K_E0,K_E0I,K_C4_0,K_C4_1,K_ECI,K_STEP,sl,w05,w16,uft))
 assert all(F7(draw_F7(Shake(str(rr.random()))))for _ in rn(20000))
 bd=dict(cls=0,plane=0,goodset=0,addr=0,row16=0,cells=0);chk=mk_chk(e,bd)
 for ci in(0,13,21,35,62,88,117,169):
  for _ in rn(4):
   cv=[(e.cls[ci]['c7']-draw_F7(Shake(str(rr.random()))))&M32]+[gb(32)for _ in rn(7)];st={};process_cv(Mc(),cv,e,st,chk,[ci])
   assert st['goodset']=={(ci,a0)for a0 in e.members(ci)if F6(w6of(a0,cv[0],cv[1]))}
 assert not sum(bd.values())
 R_=[0]*64;UM=[0]*UM_LEN;fp=UKER['fpre_c']
 for i in rn(0,len(e.valid_u),256):
  bk=e.valid_u[i:i+256]
  for j in rn(24):R_[UKER['urc'][j]]=sum(((bk[L]>>j)&1)<<L for L in rn(len(bk)))
  fp.run(R_,UM);assert bc(R_[fp.out_regs[0]]&((1<<len(bk))-1))==len(bk)
 Wp=0xffe00380|(0x3f800<<64);d1=Wp|(Wp<<32);su=(d1>>7)^(d1>>18)^(Wp>>3);sm=su&(M32|(M32<<64))
 assert((su>>32)&M32)==M32 and((M32+su+M32)>>64&M32)==0xfe0078f1 and((M32+sm+M32)>>64&M32)==0xfe0078f0
 _,obs=online_trial(Shake('test|online|4'),e,mfb=64,samp=2,ncls=3,ufb=64);assert not any(v for k,v in obs.items()if'mis'in k)
 n=20000;h=sum(any(F7((c['c7']-x)&M32)for c in e.cls)for x in(gb(32)for _ in rn(n)))
 print('ALL OK: F_pre=%d online(pairs=%d,surv=%d) P_PASS=%d/%d(z=%.2f)'%(len(e.valid_u),obs['good_pairs'],obs['survivors'],h,n,float((h-n*PPASS)/math.sqrt(n*PPASS*(1-PPASS)))))
def attack(nfb,vmax,seed=None):
 env=_E0;rng=Shake(seed);V=f=0
 while f<nfb:
  w=first_block(Mach(),rng);cv=compress(IV,w);mc=Mc()
  for a0,(l,bx,by)in process_cv(mc,cv,env,{}):
   ma,mb=struct.pack('>32I',*(w+bx)),struct.pack('>32I',*(w+by))
   if ma!=mb and digest(ma)==digest(mb):return ma,mb
  V+=mc.n-CT_DET;f+=1
  if V>vmax:return None
if __name__=='__main__':
 a=sys.argv[1:]
 if a[:1]==['ledger']:ledger()
 elif len(a)>2 and a[0]=='attack':r=attack(int(a[1]),int(a[2]),a[3]if a[3:]else None);print('collision'if r else'none',r)
 elif a[:1]==['memory']:
  tab,tot=memory_bytes()
  for k,v in tab.items():print('%-26s %9d'%(k,v))
  print('total %d B = 2^%.4f (headroom %d B)'%(tot,math.log2(tot),(1<<20)-tot))
 elif a[:1]==['selftest']:selftest()
 else:sys.stdout.write(json.dumps(run_request(json.loads(sys.stdin.read())),separators=(',',':')))
