#!/usr/bin/env python3
import base64,hashlib,json,math,os,random,struct,sys,zlib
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
MY0=h8('4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 2fe12cad 6aa26b0c 9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81')
MX0=h8('4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 0fe12cad 6ee2630c bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81')
W14X=0xbd1d3f7b;LW15=[0x7dd41680+((l&16)<<27)-((l&16)<<17)+((l&8)<<10)+((l&4)<<8)+((l&2)<<4)+(l&1)for l in rn(32)]
lstar=lambda l:((W14X,LW15[l]),(W14X^0x04400800,LW15[l]^0x20000000))
D6,T6,D7,T7,D8,T8=0x20000000,0x03c00800,0xfbc00800,0x017f8000,0xe0000000,0x043ff800
inF=lambda w,d,t:((s0((w+d)&M32)-s0(w))&M32)==t;F6,F7=lambda w:inF(w,D6,T6),lambda w:inF(w,D7,T7)
_tx0=trace(CV0,MX0,14);_ty0=trace(CV0,MY0,14)
SA0=[_tx0[0][i]for i in rn(14)];SE0=_tx0[1];SAy0=[_ty0[0][i]for i in rn(14)]
E5,E6=0xe5f2a81f,0xfb0b9e2d
A2=(SA0[2]+E6-SE0[6])&M32;A1=(E5-SA0[5]+S0(SA0[4])+MAJ(SA0[4],SA0[3],A2))&M32
SA=list(SA0);SA[1],SA[2]=A1,A2;SAy=list(SAy0);SAy[1],SAy[2]=A1,A2
A3,A4,E7=SA[3],SA[4],SE0[7]
W9X=(SE0[9]-SA[5]-E5-S1(SE0[8])-CH(SE0[8],E7,E6)-K[9])&M32
W10X=(SE0[10]-SA[6]-E6-S1(SE0[9])-CH(SE0[9],SE0[8],E7)-K[10])&M32
W9Y=(W9X+MY0[9]-MX0[9])&M32;W10Y=(W10X+MY0[10]-MX0[10])&M32;DW9=(W9X-MX0[9])&M32
MX=list(MX0);MX[9],MX[10]=W9X,W10X;MY=list(MY0);MY[9],MY[10]=W9Y,W10Y
C4=(A4-S0(A3)-MAJ(A3,A2,A1))&M32;W8C=(SE0[8]-A4-S1(E7)-CH(E7,E6,E5)-K[8])&M32
C6=(E6-2*A2+S0(A1)-S1(E5)-K[6])&M32;K3C=(A3-S0(A2))&M32
def in_G(a0):
 e4=(a0+C4)&M32
 if e4>>29:return 0
 w=(W8C-e4)&M32;b=lambda k:(w>>k)&1
 return b(29)and b(1)!=b(12)and b(8)!=b(25)and b(14)==b(18)
k3of=lambda a0:(K3C-MAJ(A2,A1,a0))&M32
c7of=lambda a0:(E7-A3-k3of(a0)-S1(E6)-CH(E6,E5,(a0+C4)&M32)-K[7])&M32
w6of=lambda a0,a1,a2:(C6-a2+MAJ(A1,a0,a1)-CH(E5,(a0+C4)&M32,(k3of(a0)+a1)&M32))&M32
def rep_members(c7,base,rmask):
 o,s=[],0
 while 1:
  a=base|s
  if in_G(a)and c7of(a)==c7:o.append(s)
  s=(s-rmask)&rmask
  if not s:return sorted(o)
CUBES=(0x828d,0x1000028d,0x1000808d,0x1000820d,0x1000828d)
RG_RMASK=(0x3fe6000,0x3fe6000,0x3fe6000,0x3fe6000,0x3fe2000,0x3fea000,0x3fea000,0x3fe2000)
RG_NREPS=(186,186,180,180,124,246,240,120)
_CLS_Z='eNod1TGK22gchvGMNgdYxMLuwg6Yb3wAIXSAxUwxCc4yMySQQo1UuzIqdQQdQUfQEXSCWE0y5AIpVahw4Xqf59/9wIr9vfreeTM8vV0Pf98d348gFxNIYgalWEAm6g9v19e/7o5/nEArenAWAziIEeRiAknMoBQLyOLhIw/f+6MgFxNIYgalWEAm6k/86D/+KGhFD85iAAcxglxMIIkZlGIBWTz8dImk+xGYdD8Bk+5nYNL9Aky6rz9cIml1AiatemDSagAmrUZg0moCJq1mYNJqAVk8fLxE0v0ITLqfgEn3MzDpfgEm3defLpG0OgGTVj0waTUAk1YjMGk1AZNWMzBptQCTVvULb+zfu+PjCbSiB2cxgIMYQS4mkMQMSrGATNRf+J5Hvwe0ogdnMYCDGEEuJpDEDEqxgEzU339cX9/dHV9OoBU9OIsBHMQIcjGBJGZQigVkov7J97z3e0ArenAWAziIEeRiAknMoBQLyET9/VucpzkBz9P0wPM0A/A8zQg8TzMBz9PMwPM0C/A8Tf3zW5ynOQHP0/TA8zQD8DzNCDxPMwHP08zA8zQL8DxN/XKJ++pOwPvqeuB9dQPwvroReF/dBLyvbgbeV7cA76urv1zivroT8L66Hnhf3QC8r24E3lc3Ae+rm4H31S0gi4ef3lb+Uj6/YxPWXLAJaxJswloKNmHNBJuw8pfy+Xc2YW0Fm7CeBZuwHgSbsOaCTViTYBPWUrAJaxYPH3n43h8FuWAT1iTYhLUUbMKaCTZh5S+FHwWtYBPWs2AT1oNgE9ZcsAlrEmzCWgo2Yc3i4ae3jaTPJt1yQdItCZJupSDplgmSbiR9NunWCpJuZ0HS7SBIuuWCpFsSJN1KQdIti4ePPHzvj4JckHRLgqRbKUi6ZYKkG0mfTbq1gqTbWZB0OwiSbrkg6ZYESbdSkHTL4uFH/mD/vDtmI8jFBJKYQSkWkImawX9lBn87gVb04Czqj2/XH/ER+BUfgWt8xGK/3vsRaEUPzqL+j38VH4Ff8RG4Cq7gxhV89QpuueAKbklwBbdScAW3TPDqbry6r766Wy54dbckeHW3UvDqbplg8KPGOwY/arxj8KPGOwY/arxj8KPGOwY/alww+FHjgsGPGhcMftS4YPCjxgWDHzUuGPyoccHgR40LBj9qvGPwo8Y7Bj9qvGPwo8Y7Bj9qvGPwo8YFgx81Lhj8qHHB4EeNCwY/alww+FHjgsGPGhcMftS4IGnU2KRRY5NGjU0aNTZp1NikUWOTRo1NGjU2adTYpFFjk0aNTRo1NmnU2KRRY5NGjU0aNTZp1NikUWOTRo1NGjU2adTYpFFjk0aNTRo1NmnU2KRR42J4vESN0wiscZqANU4zsMZpAdY41fxvbo0fTsAaP/TAGj/UHy9R44f/AdbBgYQ='
_raw=zlib.decompress(base64.b64decode(_CLS_Z))
CLASSES=[(c7,bs,RG_RMASK[f>>4]|CUBES[f&15],RG_NREPS[f>>4]<<bc(CUBES[f&15]),f>>4,CUBES[f&15])for c7,bs,f in struct.iter_unpack('<IIB',_raw)]
NCLS=len(CLASSES)
new_rows=lambda tx,ty:[({**t[0]},{**t[1]},{i:t[2][i]for i in rn(16)})for t in(tx,ty)]
def step_rows(X,Y,t):_st(*X,t);_st(*Y,t)
def setup_l():
 L=[]
 for l in rn(32):
  (x14,x15),(y14,y15)=lstar(l);tx,ty=trace(CV0,MX0[:14]+[x14,x15],16),trace(CV0,MY0[:14]+[y14,y15],16)
  tx[2][9],ty[2][9],tx[2][10],ty[2][10]=W9X,W9Y,W10X,W10Y
  bs=(tx[0][12]+tx[1][12]+S1(tx[1][15])+CH(tx[1][15],tx[1][14],tx[1][13])+K[16])&M32
  L.append(dict(l=l,tx=tx,ty=ty,base=bs,C16=(bs+s1(x14)+MX0[9])&M32,C16_raw=(bs+s1(x14)+W9X)&M32,dW16=(s1(y14)-s1(x14)+W9Y-W9X)&M32))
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
 a1,a2,a3,a4,e1,e2,e3,e4=cv;e0b=(a4-S0(a1)-((a1&a2)|(a3&(a1|a2))))&M32;k0=(e0b-a4-e4-S1(e1)-((e1&(e2^e3))^e3)-K[0])&M32;n12=a1&a2;mc.n+=82
 return dict(e0b=e0b,C=(k0-e0b+DW9)&M32,x12=a1^a2,X=e1^e2,Em2=e2,kap1=(A1-K[1]-e3-n12)&M32)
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
   if t>=EXR:continue
   mc.n+=ROWCOMP+ROWCHECK+1
   if not(row_ok(X,Y,t)and x2_ok(X,t)):ok=0;break
  if ok:
   mc.n+=2*C_REF+OUTCMP+1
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
L_Q12=((13,(13,14,15,17)),(18,rn(18,23)),(23,(23,24,25)))
L_CB13=((13,rn(13,18)),(18,rn(18,23)),(23,rn(23,28)),(28,(28,29,30,31)))
L_KZ13=((13,rn(13,18)),(18,rn(18,23)),(23,rn(23,28)),(-1,(28,)))
L_32=((0,rn(0,5)),(5,rn(5,10)),(10,rn(10,15)),(15,rn(15,20)),(20,rn(20,25)),(25,rn(25,30)),(30,(30,31)))
L_27=((0,(0,2,3,4)),(5,rn(5,10)),(10,rn(10,15)),(15,(15,17,18,19)),(20,rn(20,25)),(25,(25,26,27,28)))
L_24=((0,rn(0,5)),(5,rn(5,10)),(10,rn(10,15)),(15,rn(15,20)),(20,rn(20,24)))
pfv=lambda vs:[sum(((v>>j)&1)<<L for L,v in en(vs))for j in rn(32)]
FA,AA=A1^A2,A1&A2;NEEDF7=(0,1,2,9,10,11,12,18,19,22,23,26,27,28,29,30,31)
A0CM,A0CV=0xe0010002,0x40010002
A0RB=[j for j in rn(32)if not(A0CM>>j)&1 and j not in(0,2,3)];A0P27=A0RB+[0,2,3]
IDX_B9,IDX_B28=A0RB.index(9),A0RB.index(28)
S0VB,S1VB=(0,1,10,12,13,19,21,22,30),(7,8,9,10,21,22,23,24,26,27,28,29);S0VS=frozenset(S0VB)
CLR31=sum(((1<<31)-1)<<(32*k)for k in rn(8));B31=sum((1<<31)<<(32*k)for k in rn(8))
rep8=lambda x:sum(x<<(32*k)for k in rn(8))
pack24=lambda a:((a>>4)&0xfff)|(((a>>17)&0xfff)<<12)
unpack24=lambda p,c:A0CV|((p&0xfff)<<4)|((p&0xfff000)<<5)|c
cu3=lambda c:(c&1)|((c>>1)&6);pack27=lambda a:pack24(a)|(cu3(a)<<24);unpack27=lambda p:unpack24(p,((p>>24)&1)|(((p>>25)&3)<<2))
B7X8,B9X8,B15X8,B28X8=rep8(pack24(1<<7)),rep8(pack24(1<<9)),rep8(pack24(1<<15)),rep8(pack24(1<<28))
def f7_test(w):
 c1=or_(or_(xor(w[1],w[18]),xor(w[0],w[28])),xor(w[9],w[30]));c2=or_(or_(xor(w[2],w[19]),xor(w[1],w[29])),xor(w[10],w[31]))
 return and_(inv(c1),or_(and1(and_(w[22],w[26]),inv(w[11])),and1(and_(and_(w[11],w[23]),w[27]),and_(and_(inv(w[12]),inv(w[22])),and_(inv(w[26]),inv(c2))))))
BM={s:sum(((1<<s)-1)<<i for i in rn(0,256,2*s))for s in(1,2,4,8,16)}
def _bf(A,i,j,s):t=((A[i]>>s)^A[j])&BM[s];A[j]^=t;A[i]^=(t<<s)&ONE
def transpose_in(W32,Kb):
 A=list(W32);ops=37
 for i in rn(16):_bf(A,i,i+16,16);ops+=6
 for i in rn(8):_bf(A,i,i+8,8);ops+=6
 for i in rn(16,24):
  if i+8<((Kb+7)&~7):_bf(A,i,i+8,8);ops+=6
  else:A[i]|=(A[i+8]<<8)&ONE;ops+=2
 for b in(0,8,16,24):
  if b>=Kb:break
  for i in rn(4):
   if b+i+4<((Kb+3)&~3):_bf(A,b+i,b+i+4,4);ops+=6
   else:A[b+i]|=(A[b+i+4]<<4)&ONE;ops+=2
 for b in rn(0,Kb,4):
  for i in rn(2):
   if b+i+2<((Kb+1)&~1):_bf(A,b+i,b+i+2,2);ops+=6
   else:A[b+i]|=(A[b+i+2]<<2)&ONE;ops+=2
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
TR_IN24,TR_IN27=transpose_in([0]*32,24)[1],transpose_in([0]*32,27)[1]
TR_OUT16,TR_OUT8=212,80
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
ZE,ZX,ZXX,ZEM,ZK,ZC,M_NS0,M_A0I,M_E0,M_INVS,M_ECH,M_SP,UM_LEN=0,32,60,92,124,156,180,189,221,249,281,301,334
_r=lambda xs:[('R',x)for x in xs];_m=lambda b,n:[('M',b+i)for i in rn(n)];_rn=lambda n:[('R',-1)]*n;cr_=compile_reg
def compile_u_reg(PF):
 nr_in=len(A0RB)
 def f_com():
  A0=_mk_a0(dvec(nr_in),A0RB);zx={j:dyn(0,0,nr_in+i)for i,j in en(A0RB)};zk=dvec(32,2*nr_in);ns0=[None]*9;s0i={j:k for k,j in en(S0VB)}
  def g(j):
   n0=inv(_r3(A0,j,2,13,22))
   if j in s0i:ns0[s0i[j]]=force(n0);n0=Z0
   return zk[j],inv(and_(A0[j],zx[j]))if j in zx else Z0,n0
  return ns0+add3(32,g)
 PC=_cp(2*nr_in+32,f_com);a0f=PC.flips[9:]
 RC=cr_(PC,_r(rn(nr_in))+_m(ZX,nr_in)+_m(ZK,32),_m(M_NS0,9)+_rn(32),M_SP,rn(nr_in));a0r=RC.out_regs[9:41]
 fc4=next(r for r in rn(nr_in,64)if r not in a0r)
 PE=_cp(nr_in+29,lambda:add(_mk_a0(dvec(nr_in),A0RB)[4:],dvec(28,nr_in),dyn(0,0,nr_in+28)));e0f=PE.flips
 RE=cr_(PE,_r(rn(nr_in))+_m(ZE+4,28)+[('R',fc4)],_rn(28),M_SP,a0r);e0r=RE.out_regs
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
  A0=_mk_a0(dvec(27),A0P27);ze=dvec(32,27);zx={j:dyn(0,0,59+i)for i,j in en(A0P27)};zX,zEm,zk,zC=dvec(32,86),dvec(32,118),dvec(32,150),dvec(24,182)
  AI=add3(32,lambda j:(zk[j],inv(_r3(A0,j,2,13,22)),inv(and_(A0[j],zx[j]))if j in zx else Z0))
  E0=add(A0,ze);W1=add3(32,lambda j:(AI[j],inv(_r3(E0,j,6,11,25)),inv(xor(and_(E0[j],zX[j]),zEm[j]))),Z1)
  return add3(24,lambda j:(E0[j],_r3(W1,j,7,18,3),zC[j]),Z0,1)
 PFL=_cp(206,f_fl);assert not any(PFL.flips)
 RFL=cr_(PFL,_r(rn(27))+_m(ZE,32)+_m(ZX,27)+_m(ZXX,32)+_m(ZEM,32)+_m(ZK,32)+_m(ZC,24),_rn(24),M_NS0);urf=RFL.out_regs
 RFF=cr_(PF,_r(urf),_rn(1),M_NS0,urf)
 uk=dict(com=RC,e0=RE,e0i=REI,c4_0=R40,c4_1=R41,eci=RCI,step=RS,fpre_c=RFC,flat=RFL,fpre_f=RFF,a0r=a0r,e0r=e0r,s1r=s1r,ns0r=ns0r,zpr=zpr,zer=zer,fc4=fc4,fec0=fec0,urc=urc,urf=urf)
 for k in('com','e0','e0i','c4_0','c4_1','eci','step','fpre_c','flat','fpre_f'):assert uk[k].max_slot<308 and(k=='flat'or not uk[k].n_spills)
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
Q12_BITS=(13,14,15,17,18,19,20,21,22,23,24,25)
E4D_BITS=(13,15,17,20,21,22,23,24);E4D_MASK=sum(1<<(j-13)for j in E4D_BITS)
def compile_w6_reg():
 def f_wpre():
  KZ={13+i:dyn(0,0,i)for i in rn(16)};b13=dyn(0,0,16)
  Q={j:dyn(0,0,17+i)for i,j in en(Q12_BITS)};S={j:dyn(0,0,29+i)for i,j in en(Q12_BITS)};E4={j:dyn(0,0,41+i)for i,j in en(E4D_BITS)}
  brw=b13;K3={}
  for j in rn(13,29):
   aj=S[j]if(((FA>>j)&1)and j in S)else Z0
   ns=not((E5>>j)&1);kj,brw=fa2(inv(KZ[j]),aj,brw,ns,j<28)
   if ns:K3[j]=kj
  SUM=[];c=Z0
  for j in rn(13,29):
   sq=and_(S[j],Q[j])if j in Q else Z0
   nch=(inv(E4[j])if j in E4 else Z0)if((E5>>j)&1)else K3[j]
   sj,c=fa2(sq,nch,c,1,j<28);SUM.append(sj)
  assert all(p.c<0 for p in SUM);return SUM
 pr_pre=_cp(49,f_wpre);sf=tuple(pr_pre.flips)
 rp_pre=cr_(pr_pre,_r(rn(17))+_m(0,12)+_m(12,12)+_m(24,8),_r(rn(19,35)),40);assert not rp_pre.n_spills
 def f_wadd():
  CB={13+i:dyn(0,0,i)for i in rn(19)};SM={13+i:dyn(0,sf[i],19+i)for i in rn(16)}
  nd={13,14,15,16,18,19,20,25,26,27,28,29,30,31};W={};c=Z0
  for j in rn(13,32):W[j],c=fa2(CB[j],SM[j]if j<29 else Z0,c,j in nd,j<31)
  return[xor(W[14],W[18]),xor(W[15],W[19]),xor(xor(W[16],W[20]),W[31]),W[25],W[26],xor(W[27],W[31]),W[13],xor(W[14],W[31]),W[29],W[30],W[28]]
 pr_add=_cp(35,f_wadd);af=tuple(pr_add.flips)
 rp_add=cr_(pr_add,_r(rn(35)),_r(rn(38,49)),0,rn(19,35));assert not rp_add.n_spills and rp_add.n_ld==rp_add.n_st==0
 f6_up={};f6_cm0={};f6_cm28={}
 for w89 in rn(8):
  def fup(w8=w89&1,w9=(w89>>1)&1,w10=(w89>>2)&1):
   u1,x15,x16,w25,w26,w27,w30=(dyn(0,af[idx],i)for i,idx in en((0,1,2,3,4,5,9)))
   x8=inv(w25)if w8 else w25;x9=w26 if w9 else inv(w26);x10=w27 if w10 else inv(w27)
   u3=orf(x16,x10,w30.f);u2=orf(x15,x9,0);t2=orf(u2,andf(w30,u3,u2.f),0);bok=andf(x8,inv(u1),0)
   return[force(bok),force(t2)]
  rp=cr_(_cp(7,fup),_r((38,39,40,41,42,43,47)),_r((50,51)),0,rn(19,49));assert not rp.n_spills and rp.n_ld==rp.n_st==0;f6_up[w89]=rp
 for w23 in rn(4):
  def fcm0(w2=w23&1,w3=(w23>>1)&1):
   bok,t2,w13,w14,w29,w30=dyn(0,0,0),dyn(0,0,1),dyn(0,af[6],2),dyn(0,af[7],3),dyn(0,af[8],4),dyn(0,af[9],5)
   x13=inv(w13)if w2 else w13;x14=inv(w14)if w3 else w14
   c2=orf(t2,orf(x13,andf(w30,x14,x13.f),t2.f),0);return[force(andf(bok,inv(andf(w29,c2,0)),0))]
  r0=cr_(_cp(6,fcm0),_r((50,51,44,45,46,47)),_r((52,)),0,rn(19,52));assert not r0.n_spills and r0.n_ld==r0.n_st==0;f6_cm0[w23]=r0
  def fcm28(w2=w23&1,w3=(w23>>1)&1):
   bok,t2,w13,w14,w29,w30,w28=dyn(0,0,0),dyn(0,0,1),dyn(0,af[6],2),dyn(0,af[7],3),dyn(0,af[8],4),dyn(0,af[9],5),dyn(0,af[10],6)
   x13=inv(w13)if w2 else w13;x14=inv(w14)if w3 else w14
   c2=orf(t2,orf(x13,andf(w30,x14,x13.f),t2.f),0);f0=andf(bok,inv(andf(w29,c2,0)),0)
   return[force(andf(f0,inv(w28),0)),force(andf(f0,w28,0)),force(andf(andf(w28,bok,0),orf(w29,inv(c2),0),0))]
  r28=cr_(_cp(7,fcm28),_r((50,51,44,45,46,47,48)),_r((52,53,54)),0,rn(19,52));assert not r28.n_spills and r28.n_ld==r28.n_st==0;f6_cm28[w23]=r28
 return rp_pre,rp_add,f6_up,f6_cm0,f6_cm28
class RgData:
 def __init__(s,rg,c7,base,rmask):
  reps=rep_members(c7,base,rmask);assert len(reps)==RG_NREPS[rg]
  s.rg,s.reps,s.nl=rg,reps,len(reps);ln=reps+[reps[0]]*(256-s.nl);pv_s=pfv(ln)
  e4v=[((((base|t)+C4)&E5)>>13)for t in ln];pv_e4=pfv(e4v)
  s.s_pl=[pv_s[j]for j in Q12_BITS];s.e4_pl=[pv_e4[j-13]for j in E4D_BITS]
  s.rep24=[pack24(t)|(1<<31)for t in ln]
class Env:
 def __init__(s):
  s.Lt=setup_l();s.rgs={};s.rep={};s.cls=[]
  for ci,(c7,b,m,n,rg,cb)in en(CLASSES):
   s.rep.setdefault(rg,ci)
   s.cls.append(dict(c7=c7,base=b,b24=pack24(b),b24x8=rep8(pack24(b)),mask=m,n=n,rg=rg,cube=cb,e4st=0))
  for rg in rn(len(RG_NREPS)):
   ci=s.rep[rg];c7,b,_,_,_,_=CLASSES[ci];s.rgs[rg]=RgData(rg,c7,b,RG_RMASK[rg])
  e5hi=(E5>>13)&0x7ffff;stm=e5hi&~E4D_MASK
  for c in s.cls:
   r0=s.rgs[c['rg']].reps[0];c['e4st']=(~((((c['base']|r0)+C4)&E5)>>13))&stm
   c['d9e4']=(((c['base']+C4)&E5)-(((c['base']|0x200)+C4)&E5))&M32 if(c['cube']&0x200)else 0
  c7s=[c['c7']for c in s.cls];pv=pfv(c7s)
  s.C7_dyn=[j for j in rn(32)if pv[j]not in(0,ONE)];s.C7_const=sum(1<<j for j in rn(32)if pv[j]==ONE)
  s.C7_raw=[pv[j]for j in s.C7_dyn];ctb=[j for j in rn(32)if j!=3]
  def ff7():
   C7p,Tp=[Z0]*32,[Z0]*32
   for i,j in en(s.C7_dyn):C7p[j]=dyn(0,0,i)
   for i,j in en(ctb):Tp[j]=dyn(0,0,len(s.C7_dyn)+i)
   W=add(C7p,Tp,need=set(NEEDF7));return[force(f7_test({j:W[j]for j in NEEDF7}))]
  s.F7_reg=cr_(_cp(len(s.C7_dyn)+len(ctb),ff7),_m(0,len(s.C7_dyn))+_r(rn(len(ctb))),[('R',0)],len(s.C7_dyn));assert not s.F7_reg.n_spills
  s.build_r16();pf,s.valid_u=compile_fpre_ssa(s.FIRST,s.SECOND);s.UKER=compile_u_reg(pf)
  s.W_PRE,s.W_ADD,s.f6_up,s.f6_cm0,s.f6_cm28=compile_w6_reg()
 def members(s,ci):
  c=s.cls[ci];bs,cb=c['base'],c['cube'];reps=s.rgs[c['rg']].reps;cs=[];x=0
  while 1:
   cs.append(x);x=(x-cb)&cb
   if not x:break
  return sorted(bs|r|x for r in reps for x in cs)
 def f7_plane(s,x,R_):
  T=tpl_int((s.C7_const-x)&M32,L_CT)
  for i,j in en(j for j in rn(32)if j!=3):R_[i]=T[j]
  s.F7_reg.run(R_,s.C7_raw);return R_[0]&ONE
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
W_PRE_OPS,W_ADD_OPS=len(_E0.W_PRE.ops),len(_E0.W_ADD.ops)
STEP_SC,BATCH_SC,CTRL_FB,PARTCH=26,24,16,[(0,13),(13,13),(26,13),(39,13),(52,12)]
ROW_FIX={120:Fr(22),124:Fr(20),180:Fr(25),186:Fr(26),240:Fr(36),246:Fr(32),256:Fr(50)}
ROW_MAX={120:54,124:54,180:74,186:74,240:88,246:88,256:90}
sfix,smax,SCAN_FIX=ROW_FIX.__getitem__,ROW_MAX.__getitem__,ROW_FIX[256]
SCAN_LANE,CLS_LANE,SURV_LANE,EX_OPS,SURV_FIX_V2=5,5,6,13,69
GATH_REP,UNP_PEN=Fr(39,4),Fr(6)
TC_CB13,TC_KZ13,CPREP_13=tc(L_CB13),tc(L_KZ13),55
CV_PL=4*tc(L_32)+tc(L_27)+tc(L_24)+179;FB_DET_V2=111+tc(L_Q12)+CV_PL
CT_DET=3+tc(L_CT)+F7_OPS;CT_SCAN=ROW_FIX[NCLS];FB_SKIP=1;PPASS=Fr(667500544,1<<32);FIXED=30+CTRL_FB+FB_SKIP+CT_DET
RARE_LU,RECOMP,ROWCHECK,ROWCOMP,OUTCMP,EXR,C_REF,SB_FB=2,35,53,106,16,22,2644,2644
P7,P6,R16F,NSURV,MU,PNZ=Fr(68157440,1<<32),Fr(287309824,1<<32),Fr(2097152,1<<32),32,Fr(1,256),Fr(63512,1<<24)
Q3_DIRECT_LOG2=-70.1151;PRE_OPS,AS,SLACK,NVAR=1<<38,2707315195888,Fr(1,1000),sum(c[3]for c in CLASSES)
P_FPRE,P_FPRE15=Fr(485,8192),Fr(9011,524288);P_NZ16=Fr(1)-(Fr(1)-P_FPRE)**16;TAIL_PASS=Fr(8500)
POST_U_256=Fr(F_PRE_OPS+TR_OUT16+TR_OUT8+48)+Fr(64)*P_NZ16+Fr(256*9)*P_FPRE+Fr(256*12)*P_FPRE15
POST_U_MAX=F_PRE_OPS+TR_OUT16+TR_OUT8+48+64+256*21
def _cube_tabs():
 ce,cm={},{}
 for I in(1,4,5,8,9,12,13):
  iis,cus=subs(I),subs(0xd^I);tc_=den=mx=0
  for cu in cus:
   cf=3*bc(cu)
   for e0l in rn(16):
    blo=2+e0l+cu;c4v=sorted({(blo+ii)>>4 for ii in iis});c42=len(c4v)-1
    for cl in rn(16):
     co=BATCH_SC+K_COM+K_E0+K_C4_0+9+cf+(60+K_E0I+K_C4_1+9+cf if c42 else 0)
     for v in c4v:
      bri=[ii for ii in iis if((blo+ii)>>4)==v];cecs=sorted({(((blo+ii)&0xf)+cl)>>4 for ii in bri})
      if len(cecs)==2:co+=K_ECI
      cii=cel=0
      for ecv in cecs:
       si=[ii for ii in bri if((((blo+ii)&0xf)+cl)>>4)==ecv];oi,fc=best_sub(si,blo,cii,cel);cii=oi[-1];cel=(blo+cii)&0xf;co+=fc+len(si)*(K_STEP+STEP_SC)
     tc_+=co;den+=1;mx=max(mx,co)
  ce[I]=Fr(tc_,den);cm[I]=mx
 return ce,cm
CUBE_BODY_EXP,CUBE_BODY_MAX=_cube_tabs()
C_FLAT_G=lambda ex:(Fr(TR_IN27)+Fr(ex)*(Fr(K_FLAT)+POST_U_256)+Fr(ex-1))/Fr(256*ex)
C_CUBE_G=lambda I,ex:(Fr(TR_IN24)+Fr(ex)*(CUBE_BODY_EXP[I]+(1<<bc(I))*POST_U_256)+Fr(ex-1))/Fr((256<<bc(I))*ex)
T_OPT={(I,ex):int(round(float((Fr(TR_IN24)+Fr(ex)*(CUBE_BODY_EXP[I]+(1<<bc(I))*POST_U_256))/(Fr(ex<<bc(I))*(C_FLAT_G(1)+UNP_PEN)))))for I in CUBE_BODY_EXP for ex in(1,2,4)}
P_I={0:Fr(1,16),1:Fr(3,16),4:Fr(1,16),8:Fr(1,16),5:Fr(3,16),9:Fr(3,16),12:Fr(1,16),13:Fr(3,16)}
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
 E[0]=_stE(A,0);W0=_stW(A,E,0);E[1]=_stE(A,1);W1=_stW(A,E,1);return(W0+s0(W1)+DW9)&M32
def u_sc(p,a0):e0=(a0+p['e0b'])&M32;return(e0+s0((p['kap1']-S0(a0)-(a0&p['x12'])-S1(e0)-((e0&p['X'])^p['Em2']))&M32)+p['C'])&M32
def _inc(d,k,v=1):d[k]=d.get(k,0)+v
def process_cv(mc,cv,env,st,chk=None,only=None):
 fd=[];x,am2=cv[0],cv[1];R_=[0]*64;SP_=[0]*36;ma,mn=mc.add,mc.count;ma('ct',CT_DET)
 pl=env.f7_plane(x,R_)
 if chk:chk('classes',cv,None,pl)
 if only is not None:pl&=sum(1<<c for c in only);ma('ct',1)
 if not pl:return fd
 cls=[64*r+i for r,i in scan_parts(mc,'ct',pl,CLS_LANE,sfix(NCLS))];_inc(st,'classes',len(cls))
 if not cls:return fd
 q=A1^x;CB2=(C6-am2+(A1&x))&M32;KXA=(K3C-AA+x)&M32;ma('fb',FB_DET_V2)
 Tq=tpl_int(q,L_Q12);q12=[Tq[j]for j in Q12_BITS];pre=cv_pre(Mach(),cv)
 x12=pre['x12'];zkv=(pre['kap1']+3+(A0CM&~A0CV)+((~x12)&A0CV))&M32
 ze,zx,zX,zEm,zk,zC=tpl_int(pre['e0b'],L_32),tpl_int(x12,L_27),tpl_int(pre['X'],L_32),tpl_int(pre['Em2'],L_32),tpl_int(zkv,L_32),tpl_int(pre['C'],L_24)
 M_=[0]*UM_LEN
 for i in rn(32):M_[ZE+i],M_[ZXX+i],M_[ZEM+i],M_[ZK+i]=ze[i],zX[i],zEm[i],zk[i]
 for i,j in en(A0P27):M_[ZX+i]=zx[j]
 for i in rn(24):M_[ZC+i]=zC[i]
 uk=env.UKER;e0l0,cl0=pre['e0b']&0xf,pre['C']&0xf;gs=set();st['goodset']=gs;bks={};flb=[[],0]
 ns0r,s1r,zpr,zer=uk['ns0r'],uk['s1r'],uk['zpr'],uk['zer']
 def rpost(ur,fp,vm,b32,isf,cui,xm):
  fp.run(R_,M_);pm=R_[fp.out_regs[0]];ma('postu',F_PRE_OPS)
  if vm!=ONE:pm&=vm;ma('postu',2)
  M_[308:324]=tr_out16([R_[ur[j]]for j in rn(9,24)]+[R_[ur[8]]]);M_[324:332]=tr_out8([R_[ur[j]]for j in rn(8)]);ma('postu',TR_OUT16+TR_OUT8+48)
  mn('fpre_lanes',bc(vm));mn('fpre_pass',bc(pm))
  if chk:
   for p in rn(256):
    if(vm>>p)&1:pk=(b32[p&31]>>(32*(p>>5)))&0x7ffffff;chk('u24',cv,((unpack27(pk)if isf else unpack24(pk,cui))^xm,sum(((R_[ur[j]]>>p)&1)<<j for j in rn(24))),(pm>>p)&1)
  for j in rn(16):
   s16=16*j;c16=(pm>>s16)&0xffff
   if not c16:continue
   ma('postu',4)
   for ih,by in((0,c16&0xff),(1,c16>>8)):
    b,bk,s8=by,8*ih,s16+8*ih
    while b:
     ix=(b&-b).bit_length()-1;b&=b-1;t=M_[308+bk+ix]>>s16;f=env.FIRST[t&0x7fff];ma('postu',9)
     if not f:continue
     mn('fpre_first15_pass');ma('postu',12);G=env.filt_mid(f,((t>>7)&0x100)|((M_[324+ix]>>s8)&0xff))
     if not G:continue
     p=s16+bk+ix;pk=(b32[p&31]>>(32*(p>>5)))&0x7ffffff;a0=(unpack27(pk)if isf else unpack24(pk,cui))^xm;u=u_sc(pre,a0)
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
 def _rcube_body(I,cu,b32,nr,xm):
  iis=subs(I);blo=2+e0l0+cu
  uk['com'].run(R_,M_);ma('ubatch',BATCH_SC+K_COM)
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
     uk['step'].run(R_,M_);ma('ubatch',K_STEP+STEP_SC+3*(bc(dii)+bc(de)));rpost(uk['urc'],uk['fpre_c'],vm,b32,0,cui,xm)
  mn('cube_batches')
 def rcube(I,cu,exm,b32,nr):
  T24,tp=transpose_in(b32,24);assert tp==TR_IN24;ma('ubatch',TR_IN24)
  xs=[0]
  if exm&1:xs=[0,1<<9]
  if exm&2:xs=xs+[z|(1<<28)for z in reversed(xs)]
  for idx,xm in en(xs):
   R_[:24]=T24
   if xm&(1<<9):R_[IDX_B9]^=ONE
   if xm&(1<<28):R_[IDX_B28]^=ONE
   if idx:ma('ubatch',1)
   _rcube_body(I,cu,b32,nr,xm)
 def rflat(exm,b32,nl):
  T27,tp=transpose_in(b32,27);assert tp==TR_IN27;ma('ubatch',TR_IN27)
  xs=[0]
  if exm&1:xs=[0,1<<9]
  if exm&2:xs=xs+[z|(1<<28)for z in reversed(xs)]
  vm=mkvm(nl)
  for idx,xm in en(xs):
   R_[:27]=T27
   if xm&(1<<9):R_[IDX_B9]^=ONE
   if xm&(1<<28):R_[IDX_B28]^=ONE
   if idx:ma('ubatch',1)
   uk['flat'].run(R_,M_);ma('ubatch',K_FLAT);rpost(uk['urf'],uk['fpre_f'],vm,b32,1,0,xm);mn('flat_batches')
 def gath(rgd,ci,I,m,cu,exm,pv,bx8,bxor):
  nonlocal flt
  exk=1<<bc(exm)
  if m==1 and exm==0:bk=flb;bx=bx8^rep8(cu3(cu)<<24);b27=bxor|(cu3(cu)<<24);ma('gather',2)
  elif m==1:bk=bks.setdefault((0,0,exm),[[],0]);bx=bx8^rep8(cu3(cu)<<24);ma('gather',2)
  else:bk=bks.setdefault((I,cu,exm),[[],0]);bx=bx8
  occ=bk[1]&B31;bk[1]^=bx&(occ-(occ>>31));ma('gather',5);rt=rgd.rep24
  for r,i in scan_parts(mc,'scan',pv,SCAN_LANE,sfix(rgd.nl)):
   rs=rt[64*r+i];ma('gather',4);mn('reps')
   if m==1 and exm==0:
    flt+=1;_inc(st,'pairs')
    if chk:gs.add((ci,unpack27((rs^b27)&0x7ffffff)))
   else:
    _inc(byI,(0 if m==1 else I,0 if m==1 else cu,exm));_inc(st,'pairs',m*exk)
    if chk:
     r24=(rs^bxor)&0xffffff;xms=[0]
     if exm&1:xms=[0,1<<9]
     if exm&2:xms=xms+[z|(1<<28)for z in xms]
     for ii in subs(I):
      a_base=unpack24(r24,cu|ii)
      for xm in xms:gs.add((ci,a_base^xm))
   bk[1]=((bk[1]<<32)|rs)&ONE
   if bk[1]>>255:
    ma('gather',6);bk[0].append((bk[1]&CLR31)^bx);bk[1]=0
    if len(bk[0])==32:
     SP_[:36]=R_[19:55];ma('gather',72)
     if m==1:rflat(exm,bk[0],256)
     else:rcube(I,cu,exm,bk[0],256)
     R_[19:55]=SP_[:36];bk[0]=[]
  occ=bk[1]&B31;bk[1]^=bx&(occ-(occ>>31));ma('gather',5)
 ub0=mc.cat.get('ubatch',0)+mc.cat.get('postu',0);byI={};flt=0
 q9,q15,q28=(q>>9)&1,(q>>15)&1,(q>>28)&1;WM=[0]*40;WM[:12]=q12
 for ci in cls:
  c=env.cls[ci];rgd=env.rgs[c['rg']];bs,b24,bx8,cb,d9e=c['base'],c['b24'],c['b24x8'],c['cube'],c['d9e4']
  has7,has9,has15,has28=(cb>>7)&1,(cb>>9)&1,(cb>>15)&1,(cb>>28)&1
  CB_b=(CB2+(bs&q))&M32;KZ_b=(KXA-(bs&FA))&M32
  ch0=CH(E5,(bs+C4)&M32,KZ_b)&0x1fff;wls0=(CB_b&0x1fff)+((~ch0)&0x1fff)+1
  I=(q&0xd)|(wls0&1);Q0=0xd^I;m=1<<bc(I);cus=subs(Q0)
  b9f=1 if(has9 and q9==0 and d9e==0)else 0;b28f0=1 if(has28 and q28==0)else 0
  b9v=(0,)if(not has9 or b9f)else(0,1);b7v=(0,1)if has7 else(0,);b15v=(0,1)if has15 else(0,)
  ma('cprep',CPREP_13+12*len(b7v)*len(b9v)*len(cus));hg={}
  for b7 in b7v:
   b13i=1 if(b7 and(KZ_b&0x1fff)<0x80)else 0
   if b7:ch_=CH(E5,(bs+C4)&M32,(KZ_b-0x80)&M32)&0x1fff;wls=(CB_b&0x1fff)+((0x80 if(q>>7)&1 else 0))+((~ch_)&0x1fff)+1
   else:wls=wls0
   lo0,c130=wls&0x1fff,wls>>13
   for b9 in b9v:
    d9=((0x200 if q9 else 0)+d9e)if b9 else 0
    for cu in cus:
     wc=lo0+d9-cu;w13=wc&0x1fff;c13=c130+(wc>>13)
     if((w13>>1)^(w13>>12))&1:continue
     w89=(w13>>8)&7;w23=((w13>>2)&3)
     for b15 in b15v:
      d15h=(8 if q15 else 4)if b15 else 0
      hg.setdefault(b13i,{}).setdefault(c13+d15h,{}).setdefault(w89,[]).append((b7,b9,b15,cu,w23))
  if not hg:continue
  WM[12:24]=rgd.s_pl;WM[24:32]=rgd.e4_pl;ml=(1<<rgd.nl)-1
  Tk=tpl_int(KZ_b,L_KZ13);ma('w6',TC_KZ13)
  cb_hi_base=((CB_b>>13)+c['e4st'])&0x7ffff
  for b13i,by_cb in hg.items():
   R_[:16]=[Tk[13+i]for i in rn(16)];R_[16]=ONE if b13i else 0
   env.W_PRE.run(R_,WM);ma('w6',W_PRE_OPS);mn('wpre_calls')
   for c13h,by_w8 in by_cb.items():
    Tc=tpl_int(((cb_hi_base+c13h)&0x7ffff)<<13,L_CB13);R_[:19]=[Tc[13+i]for i in rn(19)]
    env.W_ADD.run(R_,WM);ma('w6',TC_CB13+W_ADD_OPS);mn('wadd_calls')
    for w89,items in by_w8.items():
     fu=env.f6_up[w89];fu.run(R_,WM);ma('w6',len(fu.ops))
     for b7,b9,b15,cu,w23 in items:
      bx_c=bx8^(B7X8 if b7 else 0)^(B9X8 if b9 else 0)^(B15X8 if b15 else 0)
      b24_c=b24^(pack24(1<<7)if b7 else 0)^(pack24(1<<9)if b9 else 0)^(pack24(1<<15)if b15 else 0)
      if has28 and q28==1:
       fc=env.f6_cm28[w23];fc.run(R_,WM);ma('w6',15+len(fc.ops))
       pvb,pv0,pv1=R_[52]&ml,R_[53]&ml,R_[54]&ml
       gath(rgd,ci,I,m,cu,b9f|2,pvb,bx_c,b24_c)
       gath(rgd,ci,I,m,cu,b9f,pv0,bx_c,b24_c)
       gath(rgd,ci,I,m,cu,b9f,pv1,bx_c^B28X8,b24_c^pack24(1<<28))
      else:
       fc=env.f6_cm0[w23];fc.run(R_,WM);pv=R_[52]&ml;ma('w6',12+len(fc.ops))
       gath(rgd,ci,I,m,cu,b9f|(2 if b28f0 else 0),pv,bx_c,b24_c)
 mn('max_bks',max(mc.cnt.get('max_bks',0),len(bks)))
 for(I,cu,exm),(ws,acc)in bks.items():
  na=bc(acc&B31);rem=8*len(ws)+na
  if not rem:continue
  exk=1<<bc(exm);ma('ubatch',10)
  if I==0:
   if rem>=128:
    if na:ws.append(acc&CLR31)
    rflat(exm,ws+[0]*(32-len(ws)),rem)
   else:
    xms=[0]
    if exm&1:xms=[0,pack24(1<<9)]
    if exm&2:xms=xms+[z|pack24(1<<28)for z in xms]
    for r27 in[(w>>(32*k))&0x7ffffff for w in ws for k in rn(8)]+[(acc>>(32*(na-1-k)))&0x7ffffff for k in rn(na)]:
     for xm in xms:
      ma('ubatch',int(UNP_PEN));flb[1]=((flb[1]<<32)|(r27^xm)|(1<<31))&ONE
      if flb[1]>>255:
       ma('gather',5);flb[0].append(flb[1]&CLR31);flb[1]=0
       if len(flb[0])==32:rflat(0,flb[0],256);flb[0]=[]
  elif rem>=T_OPT[(I,exk)]:
   if na:ws.append(acc&CLR31)
   rcube(I,cu,exm,ws+[0]*(32-len(ws)),rem)
  else:
   iis=subs(I);xms=[0]
   if exm&1:xms=[0,pack24(1<<9)]
   if exm&2:xms=xms+[z|pack24(1<<28)for z in xms]
   for r24 in[(w>>(32*k))&0xffffff for w in ws for k in rn(8)]+[(acc>>(32*(na-1-k)))&0xffffff for k in rn(na)]:
    for ii in iis:
     for xm in xms:
      ma('ubatch',int(UNP_PEN));flb[1]=((flb[1]<<32)|(r24^xm)|(cu3(cu|ii)<<24)|(1<<31))&ONE
      if flb[1]>>255:
       ma('gather',5);flb[0].append(flb[1]&CLR31);flb[1]=0
       if len(flb[0])==32:rflat(0,flb[0],256);flb[0]=[]
 naf=bc(flb[1]&B31)
 if flb[0]or naf:
  rf=8*len(flb[0])+naf;ma('ubatch',10)
  if naf:flb[0].append(flb[1]&CLR31)
  rflat(0,flb[0]+[0]*(32-len(flb[0])),rf)
 ideal=flt*float(C_FLAT_G(1))+sum(cnt*(1<<bc(I))*(1<<bc(exm))*float(C_FLAT_G(1<<bc(exm))if I==0 else C_CUBE_G(I,1<<bc(exm)))for(I,_,exm),cnt in byI.items())
 mn('tail_extra_x100',int(round(((mc.cat.get('ubatch',0)+mc.cat.get('postu',0))-ub0-ideal)*100)))
 return fd
_CC={}
def exact_cube_counts(cube,d9e=0):
 key=(cube,d9e)
 if key in _CC:return _CC[key]
 h7,h9,h15,h28=(cube>>7)&1,(cube>>9)&1,(cube>>15)&1,(cube>>28)&1;d7d={}
 if h7:
  for q7 in(0,1):
   for kz7 in rn(64):
    c0,c1=(~kz7)&0x2f,(~((kz7-1)&63))&0x2f;k=((q7<<7)+((c1-c0)<<7),int(kz7==0));d7d[k]=d7d.get(k,0)+1
  d7t=128
 else:d7d[(0,0)]=1;d7t=1
 ep=ewp=ewa=efu=efc=enz=Fr(0)
 b9c=((0,Fr(1,2)),(1,Fr(1,2)))if h9 else((0,Fr(1)),);b15c=((0,Fr(1,2)),(1,Fr(1,2)))if h15 else((0,Fr(1)),)
 for Q0 in subs(0xd):
  wq=Fr(1 if Q0&1 else 3,16);cus=tuple(subs(Q0))
  for par,wp in(((0,Fr(1)),)if Q0&1 else((0,Fr(1,3)),(1,Fr(2,3)))):
   wqp=wq*wp
   for q9,w9 in b9c:
    b9v=(0,1)if(h9 and(q9 or d9e))else(0,)
    for q15,w15 in b15c:
     d15v=(0,8 if q15 else 4)if h15 else(0,)
     for(d7,b13_1),c7 in d7d.items():
      wt=wqp*w9*w15*Fr(c7,d7t)*Fr(1,4096);ep+=wt*4096*len(cus)*(2 if h7 else 1)*len(b9v)
      cp=ca=cu_=cf=cz=0
      for k in rn(4096):
       lo=2*k+par;b7l=((lo,0,0),((lo+d7)&0x1fff,(lo+d7)>>13,b13_1))if h7 else((lo,0,0),)
       hp=0;ha=set();hu=set();fk=0
       for lb,cb0,b13i in b7l:
        for b9 in b9v:
         d9=((0x200 if q9 else 0)+d9e)if b9 else 0
         for cu in cus:
          wc=lb+d9-cu;w13=wc&0x1fff
          if((w13>>1)^(w13>>12))&1:continue
          c13=cb0+(wc>>13);w8=(w13>>8)&7;hp|=(1<<b13i)
          for d15h in d15v:ak=(b13i,c13+d15h);ha.add(ak);hu.add((ak,w8));fk+=1
       if hp:cz+=1;cp+=bc(hp);ca+=len(ha);cu_+=len(hu);cf+=fk
      enz+=wt*cz;ewp+=wt*cp;ewa+=wt*ca;efu+=wt*cu_;efc+=wt*cf
 _CC[key]=(ep,enz,ewp,ewa,efu,efc);return _CC[key]
def class_costs(rg,cube,d9e=0):
 nl=RG_NREPS[rg];n=nl<<bc(cube);h7,h9,h15,h28=(cube>>7)&1,(cube>>9)&1,(cube>>15)&1,(cube>>28)&1
 ep,enz,ewp,ewa,efu,efc=exact_cube_counts(cube,d9e)
 mfu=max(len(r.ops)for r in _E0.f6_up.values());mf0=max(len(r.ops)for r in _E0.f6_cm0.values());mf28=max(len(r.ops)for r in _E0.f6_cm28.values())
 p9=Fr(1,2)if(h9 and d9e==0)else Fr(0);p28=Fr(3,4)if h28 else Fr(0)
 w1,w2,w4=(1-p9)*(1-p28),p9*(1-p28)+(1-p9)*p28,p9*p28
 eg=Fr(n)*P6;epu=eg*Fr(45,128)*(w1+w2/2+w4/4);gm=Fr(2)if h28 else Fr(1)
 fco=(Fr(12+mf0)+Fr(15+mf28))/2 if h28 else Fr(12+mf0);sr=Fr(72,256)
 ec=Fr(CPREP_13)+12*ep+enz*TC_KZ13+ewp*W_PRE_OPS+ewa*(TC_CB13+W_ADD_OPS)+efu*mfu+efc*(fco+gm*(Fr(12)+sfix(nl)))+epu*(GATH_REP+sr)
 mf=8*(2 if h7 else 1)*(2 if h9 else 1)*(2 if h15 else 1)
 mc=Fr(CPREP_13+12*mf+TC_KZ13+2*W_PRE_OPS+mf*(TC_CB13+W_ADD_OPS+mfu+15+mf28+3*(12+smax(nl)))+n*(11+sr))
 ux={k:P_I[0]*C_FLAT_G(k)+sum(P_I[I]*C_CUBE_G(I,k)for I in CUBE_BODY_EXP)for k in(1,2,4)}
 return ec,mc,eg,w1*ux[1]+w2*ux[2]+w4*ux[4]
C3R=ROWCOMP+ROWCHECK+1;C3P=201+RECOMP+1+RARE_LU;C3L=8+2*C3R;C3T=4*C3R+2*C_REF+OUTCMP+1
def expected(tp=TAIL_PASS):
 ct=CLS_LANE*NCLS*P7;pc=pr=up_id=Fr(0);bt={}
 for c in _E0.cls:k=(c['rg'],c['cube'],c['d9e4']);bt[k]=bt.get(k,0)+1
 for(rg,cb,d9e),cnt in bt.items():
  ec,_,eg,uid=class_costs(rg,cb,d9e);pc+=cnt*P7*ec;pr+=cnt*P7*eg;up_id+=cnt*P7*eg*uid
 up=up_id+PPASS*tp;sv=pr*(PNZ*SURV_FIX_V2+MU*(SURV_LANE+EX_OPS));rr=pr*R16F*(C3P+C3L+Fr(1,512)*C3T);fb=PPASS*(FB_DET_V2+CT_SCAN)
 return dict(ct_var=ct,fbset=fb,perclass=pc,u_post=up,surv=sv,rare=rr,g=pr,vbar=ct+fb+pc+up+sv+rr)
def vmax_fb_value():
 bt={}
 for c in _E0.cls:k=(c['rg'],c['cube'],c['d9e4']);bt[k]=bt.get(k,0)+1
 tot=sum(cnt*class_costs(rg,cb,d9e)[1]for(rg,cb,d9e),cnt in bt.items())
 mu=max(Fr(TR_IN27+K_FLAT+POST_U_MAX),max(Fr(TR_IN24+CUBE_BODY_MAX[I]+(1<<bc(I))*POST_U_MAX)/Fr(1<<bc(I))for I in CUBE_BODY_MAX))
 return tot+Fr((NVAR+255)//256+25)*(mu+12)+Fr(NVAR)*(UNP_PEN+SURV_FIX_V2+NSURV*(SURV_LANE+EX_OPS)+Fr(11,10)*(C3P+NSURV*(C3L+C3T)))+24+CLS_LANE*NCLS+FB_DET_V2+CT_SCAN
def ledger(q3_log2=Q3_DIRECT_LOG2,show=True,ac_log2=48,slack=SLACK,pre_ops=PRE_OPS,tail_pass=TAIL_PASS):
 C=C_REF;ex=expected(tail_pass);g,vb=ex['g'],ex['vbar'];vm=vmax_fb_value();dd=lambda f:Dec(f.numerator)/Dec(f.denominator)
 fl=math.floor(q3_log2);q3=Fr(2)**fl*Fr(math.floor(2**(q3_log2-fl)*2**40),2**40);getcontext().prec=60
 q3_ub=Dec(2)**Dec('-70.05')
 delta_h3=Dec(2)**Dec(-11)+(Dec(2)**Dec(35))*Dec(NVAR)*Dec(32)*q3_ub
 bonf_h3=Dec(1)-delta_h3/Dec(2)
 mr=lambda pc:Fr(int(math.floor(-(Dec('0.61')-dd(pc)-Dec(2)**-60).ln()/bonf_h3*10**8))+1,10**8)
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
 out=dict(g=float(g),vbar=float(vb),fixed=FIXED,sb_fb=SB_FB,ops_per_good=float((SB_FB+FIXED+vb)/g),mu_req=float(XR),h3_delta_log2=float(delta_h3.ln()/Dec(2).ln()),nfb=nfb,log2_nfb=math.log2(nfb),VMAX=VMAX,vmax_fb=float(vm),pcap_log2=math.log2(float(pc)),
  time_log2=tl,log2_T=math.log2(T),T_num=TN,T_den=C,tight_up=TN**100000<=(2**p5)*C**100000,tight_down=TN**100000>(2**(p5-1))*C**100000,
  success_lower_bound=float(Dec(1)-(-bonf_h3*dd(XR)).exp()-dd(pa)-Dec(2)**-60),pcap_assumed=pa,
  per_fb_units=float(Fr(SB_FB,C)+Fr(FIXED,C)+vb/C),preprocessing_log2=math.log2(2**ac_log2+AS+2**40+Fr(pre_ops,C)),
  slack=str(slack),parts={k:float(v)for k,v in ex.items()if k not in('g','vbar')})
 assert out['tight_up']and out['tight_down']and out['success_lower_bound']>0.39
 if show:
  for k,v in out.items():print('%-20s %s'%(k,v))
 return out
def mk_chk(env,bad):
 def chk(kind,cv,a,b):
  if kind=='classes':bad['cls']+=sum(((b>>c)&1)!=int(F7((env.cls[c]['c7']-cv[0])&M32))for c in rn(NCLS))
  elif kind=='u24':
   a0,u24=a;ur=u_ref(cv,a0);bad['addr']+=u24!=(ur&0xffffff)
   if not b:bad['row16']+=int(env.filt(ur)!=0)
  else:
   a0,u=a;G=b;bad['addr']+=u!=u_ref(cv,a0)
   for l in FL:r=r16_ref(env,u,l);bad['row16']+=(r and not(G>>l)&1)or bool((G>>l)&1 and env.exact(u,l)[0])!=r
 return chk
def code_ops_sep(env=None):
 e=env or _E0;o=lambda ps:sum(len(p.ops)for p in ps)
 w6=len(e.W_PRE.ops)+len(e.W_ADD.ops)+o(e.f6_up.values())+o(e.f6_cm0.values())+o(e.f6_cm28.values())
 uft=o([e.UKER[k]for k in('com','e0','e0i','c4_0','c4_1','eci','step','fpre_c','flat','fpre_f')])+F7_OPS+TR_IN24+TR_IN27+TR_OUT16+TR_OUT8+300
 return w6+uft,w6,uft
BYTES_PER_OP=8
def memory_bytes(env=None):
 e=env or _E0;W=32;sl,_,_=code_ops_sep(e)
 sp_w=len(e.rgs)*(len(Q12_BITS)+len(E4D_BITS));se_w=sum(e.rgs[rg].nl for rg in e.rgs)
 tab=dict(s_planes=sp_w*W,s_entries=se_w*W,sum_spill=36*W,register_file=64*W,c7_planes=len(e.C7_dyn)*W,plane_table=256*W,first15_table=32768*8,second9_table=512*8,
  scan_table=8192*W,succ_table=8192*W,class_descriptors=NCLS*4*W,row16_constants=len(FL)*4*W,z_planes=40*W,
  cv_planes_and_scratch=UM_LEN*W,rep_buffers=(24*33+33)*W,characteristic_and_Lstar=1280*W,chaining_value_constants=64*W,code=sl*BYTES_PER_OP+2500*8+2048)
 return tab,sum(tab.values())
def selftest():
 rr=random.Random(1);gb=rr.getrandbits;e=_E0;tot=ao=0;aa=M32
 for ci,(c7,bs,m,n,rg,cb)in en(CLASSES):
  mem=e.members(ci);tot+=len(mem)
  for a in mem:ao|=a;aa&=a
  assert len(mem)==n and all(in_G(a)and c7of(a)==c7 and(a&m)==(a^bs)and unpack24(pack24(a),a&0xd)==a and unpack27(pack27(a))==a for a in mem)
 assert(~(ao^aa)&M32)==A0CM and(aa&A0CM)==A0CV
 for Kb in(24,27):
  mkb=rep8((1<<Kb)-1);ws=[gb(256)&mkb for _ in rn(32)];T,_=transpose_in(ws,Kb)
  for b in rn(Kb):
   ref=sum((((ws[p&31]>>(32*(p>>5)+b))&1)<<p)for p in rn(256))
   assert T[b]==ref
 sl,w6,uft=code_ops_sep(e);tab,mem_tot=memory_bytes(e)
 print(f"cls={NCLS} var={tot} F7={F7_OPS} W_PRE={W_PRE_OPS} W_ADD={W_ADD_OPS} UKER={K_COM}/{K_E0}/{K_E0I}/{K_C4_0}/{K_C4_1}/{K_ECI}/{K_STEP} FLAT={K_FLAT}(sp={UKER['flat'].n_spills}) code_ops={sl}={w6}+{uft} RAM={mem_tot} B (headroom {(1<<20)-mem_tot} B)")
 bd=dict(cls=0,addr=0,row16=0);chk=mk_chk(e,bd)
 tested_pairs=0
 for ci in sorted(set([e.rep[rg]for rg in rn(8)]+[0,15,50,100,150,200,255])):
  for _ in rn(3):
   cv=[(e.cls[ci]['c7']-draw_F7(Shake(str(rr.random()))))&M32]+[gb(32)for _ in rn(7)]
   st={};process_cv(Mc(),cv,e,st,chk,[ci])
   assert st['goodset']=={(ci,a0)for a0 in e.members(ci)if F6(w6of(a0,cv[0],cv[1]))}
   tested_pairs+=len(st['goodset'])
 assert not sum(bd.values())
 R_=[0]*64;UM=[0]*UM_LEN;fp=UKER['fpre_c']
 for i in rn(0,len(e.valid_u),256):
  bk=e.valid_u[i:i+256]
  for j in rn(24):R_[UKER['urc'][j]]=sum(((bk[L]>>j)&1)<<L for L in rn(len(bk)))
  fp.run(R_,UM);assert bc(R_[fp.out_regs[0]]&((1<<len(bk))-1))==len(bk)
 for pat in rn(8):
  r=sfs_trial(Shake(f'sfs|{pat}'),e.Lt,(17*pat)%NCLS,e,pat=pat);assert r and r[3]['checks_passed']==1
  cv,mx,my,obs=r;a0=e.members(obs['class_index'])[obs['variant_index']]
  fnd=process_cv(Mc(),cv,e,{},None,[obs['class_index']])
  assert any(f[0]==a0 and f[1][1]==mx and f[1][2]==my for f in fnd)
 print(f"ALL OK! F_pre={len(e.valid_u)} tested_good_pairs={tested_pairs}, bd={bd}, sfs_detected=8/8")
def online_trial(rng,env,mfb=64,samp=12,ncls=3,ufb=64):
 bad=dict(cls=0,goodset=0,addr=0,row16=0,cells=0);st={};mc=Mc();fp=[];chk=mk_chk(env,bad)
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
  good_pairs=st.get('pairs',0),survivors=mc.cnt.get('survl',0),counted_ops=mc.n,class_lane_mismatches=bad['cls'],
  goodset_mismatches=bad['goodset'],address_mismatches=bad['addr'],row16_mismatches=int(bad['row16']),cell_mismatches=bad['cells'])
def ladder_trial(rng,env,nblk=4,scan=3000):
 nm=('w6','lo','mid','r16');lv={k:[0,0,0,0]for k in nm};bl=cl=0;kp=None
 for _ in rn(scan):
  w=first_block(Mach(),rng);cv=compress(IV,w);x,am2=cv[0],cv[1];pc=[c for c in rn(16)if F7((env.cls[c]['c7']-x)&M32)]
  if len(pc)<2:continue
  bl+=1;cl+=len(pc);nv=0;S=dict.fromkeys(nm,0);kp=w
  for c in pc[:2]:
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
ORG_KEYS=('runs120','runs124','runs180','runs186','runs240','runs246','runs','pass_fbs','wpre_calls','wadd_calls','tail_extra_x100','fpre_lanes','fpre_pass','fpre_first15_pass','r16_pass')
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
   n=[0]*len(ORG_KEYS);fm={sfix(nl):i for i,nl in en((120,124,180,186,240,246))};sv=globals()['scan_parts']
   def wr(mc,cat,pl,per,fix=None):
    r=sv(mc,cat,pl,per,fix)
    if cat=='scan':
     fx=SCAN_FIX if fix is None else fix
     if fx in fm:n[fm[fx]]+=len(r)
     n[6]+=len(r)
    return r
   globals()['scan_parts']=wr
   try:
    for i in rn(20):
     mc=Mc();st={};process_cv(mc,_blk(tr['seed'],i),env,st)
     if st.get('classes',0)>0:
      n[7]+=1
      for j_,k_ in en(ORG_KEYS[8:]):n[8+j_]+=int(mc.cnt.get(k_,0))
   finally:globals()['scan_parts']=sv
   rc['observations']=dict(zip(ORG_KEYS,n))
  o.append(rc)
 return dict(schema_version=1,trials=o)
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
