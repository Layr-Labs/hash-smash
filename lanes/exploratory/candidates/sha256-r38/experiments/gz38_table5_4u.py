"""Organizer evidence."""
import hashlib,json,math,struct,sys
HS="103.31037038"
def TD(t,o=None):
 d={"trial":t,"message_a_hex":None,"message_b_hex":None}
 if o is not None:d["observations"]=o
 return d
from decimal import Decimal,ROUND_CEILING,getcontext
getcontext().prec=80
F=0xFFFFFFFF
M256=(1<<256)-1
K38=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,)
FIPS_IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19,)
GZ_M0=(0x33EE28AC,0x5F8EF994,0xC787777C,0x079D17E1,0x1198D1BE,0xB527C855,0x4BFEFF01,0x4AB53195,0x1CF31BD2,0xBBFC637E,0x122DA4F9,0x48E6E447,0xD5A6B8B6,0xEA9E7AF5,0xAAC1AEAB,0xEEACEB0D,)
GZ_H=(0xD00B8F69,0x1466ED03,0x49C1A713,0x7C64BF45,0xBD8254A1,0xC00B0CC6,0xA1382798,0x5F21292D,)
_z25=(0xBD07668B,0x833FE88E,0x689FFE8D,0xA52259DA,0x14B9855E,0xEE5138BA,0x88355F48,0x06D5CF5D,0x161C5001,0x4C6B7D7E,0x0E7EB888,0x747559FC,0x990A7AF6,0x9DD8E59F,0x57D7F6A3,0xC0FBD03B,)
_z37=(0xBD07668B,0x833FE88E,0x689FFE8D,0xA52259DA,0x14B9855E,0xEE5138BA,0x88355F48,0x38B3D19D,0x161C4FFD,0x4C6B7D7E,0x0E813888,0x747559FC,0x990A7AF6,0x9DD8E59F,0x57D7F6A3,0xC0FBD03F,)
_z9=(0x9F5936CA,0x5239E115,0xC1DB7DD9,0x11F2D688,0x10171E5F,0xE37FA366,0x79B07BA4,0x2BA4433C,)
_z22="5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f"
G=(0x3BAA4A73,0xEF43ECE6,0xAC72C958,0xB1B7FFD2,0x3D429E3B,0x93DBDD23,0x88F2ACF8,0x959EA855,0x9871DB5E,0x6A30E20F,0xDAD82F20,)
_z15=(0x3BAA4A73,0xEF43ECE6,0xAC72C958,0xB1B7FFD2,0x6F20A07B,0xE33142FB,0x2AA7318E,0xD935A3B4,0x9991EB9F,0x63B1F047,0xD2793D21,)
N=(0x3E71C24F,0x90BB4940,0x20F2AF44,0x1E38FD64,0xE66F7C72,0xA994479E,0xC21A9D0D,)
_z12=(0x704FC48F,0xCAAF89E0,0xC9CF7133,0x85ADE09B,0x2017F638,0xAFF6C796,0x86580F08,)
CORE_W11_13=(0x747559FC,0x990A7AF6,0x9DD8E59F)
_z20=0x31DE0240
_z17=0x00028000
A_DIFF=0xF8010000
_z19=0x07FF0000
W8_T5=(0x16185001,0x161A5001,0x161C5001,0x161E5001)
_z23=0x3E661EC0
_z28=0x06440E40
F7_MASK=N[0]^_z12[0]
TAU_T1,TAU_T2=0x6001FB3F,0x6002033F
_v14,_v34=0x8E7ED88F,0x0E7EB888
_v13,_v33=0x84F60A14,0x16420B4B
_z13=tuple(((0x19CCDF02+j+(hi<<31)+(tier<<13))&F,(0xC2745B13+j+(hi<<31)+(tier<<13))&F,(0x8E7ED88F-j+(hi<<31)-(tier<<13))&F,)for tier in(0,1)for hi in(0,1)for j in range(8))
GZ_PAIR=(0x5BDE5962,0x9B3A6D8A)
CLUSTER6_TOP_PAIRS=((0x371175F0,0xEFFE0500,(0x743BF845,0xF43BF847,0x152A93FF,0x743BFC05,0xA342BCBC,0x233ABCBF,0x6342BC7E,0xF443FC46)),(0xC3DA9562,0xDA700492,(0x14DA7E3E,0x02C0BEB5,0xC6C0C4F5,0x53CA01FC,0xD4D281FF,0x82C8C2B4,0xC6C8C174,0x14D27E3D)),(0x671535D2,0x3BEACDD8,(0x10B82A20,0x61B76598,0x90B82620,0x81AFEA1D,0xFDA7E6E0,0x2DBF5357,0x7DAFE69D,0xBDAFE69D)),(0xD3DD5E40,0x1A32CAC0,(0x2B31FD3F,0x6C215C7F,0x2C296080,0xEB31FC7F,0x2B3A00C0,0x6B32013F,0xEB31FD3F,0x2C2960C0)),(0xE35D9942,0xFAE28CC0,(0xCD3D9894,0x6D4F189A,0x5E4DD7D2,0x1E45D413,0x9B355413,0xED47145B,0x1F3D5392,0x5E4DD3D2)),(0xEF1E3EF2,0x3AAAA7C0,(0x0D2622DD,0xB114C615,0x1126221D,0xAD1C9F16,0x512E1E1C,0xCD2E1F1C,0x3114C615,0x6D1C9F56)),)
_z33=(0x504C454D,0x4F4E3235,0x4C495645,0x32303236,0,0,0,0,0,0,0,0,0,0,0,0x0000058D)
_z32=(0x6AD85426,0x08C0963E,0x50082939,0xA21D8C14,0xEE83F6C6,0x7A4C9B07,0x50F9322C,0x621BF9DD,0x8F181081,0xF10FF68D,0x044A8D23,0xAF5F67EA,0xDAD36D97,0xDFF22FE1,0x991980DC,0x38173EF5,)
_z29=(0x6AD85426,0x08C0963E,0x50082939,0xA21D8C14,0xEE83F6C6,0x7A4C9B07,0x50F9322C,0x621BF9DD,0x711BD081,0x0F0C368D,0x044A8D23,0x9755C7EA,0xDAD36D97,0xDFF22FE1,0x991980DC,0x38173EF5,)
_z35=(0x504C454D,0x4F4E3234,0x4C495645,0x32303236,0,0,0,0,0,0,0,0,0,0,0,0x00000A73)
_z34=(0x6762777A,0xC17C3BA8,0x6CF121AE,0x572D7795,0xC4EA7A09,0xA2FBF058,0x710BAF6F,0xE151F2E3,0x50A3FE5E,0x4DD70DFC,0xF8051B4D,0x15CAA5B4,0xD4D5C442,0x44485928,0xD9427012,0xB37FC117,)
_z30=(0x6762777A,0xC17C3BA8,0x6CF121AE,0x572D7795,0xC4EA7A09,0xA2FBF058,0x710BAF6F,0xE151F2E3,0xAEA03E5E,0xEFDACDFC,0xF8051B4D,0x2DD405B4,0xD4D5C442,0x44485928,0xD9427012,0xB37FC117,)
def rotr(x,n):
 return((x>>n)|(x<<(32-n)))&F
def S0(x):
 return((x>>2|x<<30)^(x>>13|x<<19)^(x>>22|x<<10))&F
def S1(x):
 return((x>>6|x<<26)^(x>>11|x<<21)^(x>>25|x<<7))&F
def s0(x):
 return(((x>>7|x<<25)^(x>>18|x<<14))&F)^(x>>3)
def s1(x):
 return(((x>>17|x<<15)^(x>>19|x<<13))&F)^(x>>10)
def ch(x,y,z):
 return z^(x&(y^z))
def maj(x,y,z):
 return(x&y)|(z&(x|y))
def _z21(words):
 return struct.pack(f">{len(words)}I",*words)
def _z14(cv,m,rounds):
 w=list(m)
 for i in range(16,rounds):
  w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&F)
 a,e=[0]*(rounds+4),[0]*(rounds+4)
 for i in range(4):
  a[3-i],e[3-i]=cv[i],cv[4+i]
 for r in range(rounds):
  t1=(e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+K38[r]+w[r])&F
  t2=(S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&F
  e[r+4],a[r+4]=(a[r]+t1)&F,(t1+t2)&F
 out=tuple((cv[i]+a[rounds+3-i])&F for i in range(4))+tuple((cv[4+i]+e[rounds+3-i])&F for i in range(4))
 return w,a,e,out
def _z1(m0,m1,m1p,rounds):
 _,_,_,Q=_z14(FIPS_IV,m0,rounds)
 w1,a1,e1,h1=_z14(Q,m1,rounds)
 w2,a2,e2,h2=_z14(Q,m1p,rounds)
 pad=(0x80000000,)+(0,)*14+(1024,)
 _,_,_,p1=_z14(h1,pad,rounds)
 _,_,_,p2=_z14(h2,pad,rounds)
 ok=(m1!=m1p and h1==h2 and p1==p2)
 return ok,Q,h1,_z21(p1).hex(),(w1,a1,e1,w2,a2,e2)
class _z16:
 def __init__(self,tag,seed):
  self._buf=hashlib.shake_256(f"{tag}:{seed}".encode()).digest(16384)
  self._pos=0
 def u32(self):
  if self._pos+4>len(self._buf):
   self._buf=hashlib.shake_256(self._buf).digest(16384)
   self._pos=0
  v=struct.unpack_from(">I",self._buf,self._pos)[0]
  self._pos+=4
  return v
 def u32_block(self,n):
  raw=bytearray()
  need=4*n
  while len(raw)<need:
   rem=len(self._buf)-self._pos
   take=min(rem,need-len(raw))
   raw.extend(self._buf[self._pos:self._pos+take])
   self._pos+=take
   if self._pos>=len(self._buf):
    self._buf=hashlib.shake_256(self._buf).digest(16384)
    self._pos=0
  return struct.unpack(f">{n}I",raw)
class WordRAM256:
 RAM_LIMIT=1_075_456
 def __init__(self):
  self.ops=0
  self.mem:dict[int,int]={}
 def op_add(self,x,y):
  self.ops+=1
  return(x+y)&M256
 def op_sub(self,x,y):
  self.ops+=1
  return(x-y)&M256
 def op_and(self,x,y):
  self.ops+=1
  return x&y
 def op_or(self,x,y):
  self.ops+=1
  return x|y
 def op_xor(self,x,y):
  self.ops+=1
  return x^y
 def op_shl(self,x,s):
  self.ops+=1
  return(x<<s)&M256
 def op_shr(self,x,s):
  self.ops+=1
  return x>>s
 def op_branch(self,c):
  self.ops+=1
  return bool(c)
 def store256_checked(self,V,val):
  if V<0 or(V&31)!=0 or V+32>self.RAM_LIMIT:
   raise AssertionError(f"store256_checked OOB/unaligned: {V}")
  self.ops+=1
  self.mem[V]=val&M256
 def load256_checked(self,V):
  if V<0 or(V&31)!=0 or V+32>self.RAM_LIMIT:
   raise AssertionError(f"load256_checked OOB/unaligned: {V}")
  self.ops+=1
  return self.mem.get(V,0)
def solve_huang_variant(h0,e6,a2,w8,limit=0):
 e5_fix=0x8426BD20&F7_MASK
 c_a1=(S0(G[1])+maj(G[1],G[0],a2)-G[2])&F
 c_e4=(N[1]-G[1]-S1(N[0])-K38[8]-w8)&F
 c_a0=(S0(G[0])-G[1])&F
 c_th=(N[0]-2*G[0]-S1(e6)-K38[7]+S0(a2))&F
 e7,a3=N[0],G[0]
 sols=[]
 PK=[(((e5_fix>>k)&1,)if((F7_MASK>>k)&1)else(0,1),(e7>>k)&1,(e6>>k)&1,(a3>>k)&1,(a2>>k)&1,(c_a1>>k)&1,(c_e4>>k)&1,(c_a0>>k)&1,(c_th>>k)&1,((h0>>k)&1)^1,((_z23>>k)&1)!=0,(_z28>>k)&1)for k in range(32)]
 def dfs(k,e5_acc,ca1,ce4,ca0,cth,cw7,w7_acc):
  if limit and len(sols)>=limit:
   return
  if k==32:
   if(((w7_acc>>20)^(w7_acc>>5))&1)==1 and(((w7_acc>>23)^(w7_acc>>8))&1)==0 and(((w7_acc>>24)^(w7_acc>>13))&1)==0:
    sols.append((e5_acc,w7_acc))
   return
  vals,e7k,e6k,a3k,a2k,ca1k,ce4k,ca0k,cthk,nh0,chk_v7,want_v7=PK[k]
  for b in vals:
   sa1=b+ca1k+ca1
   a1k,nca1=sa1&1,sa1>>1
   ch8k=e6k if e7k else b
   se4=ce4k+(ch8k^1)+ce4
   e4k,nce4=se4&1,se4>>1
   maj4k=(a3k&a2k)|(a1k&(a3k|a2k))
   sa0=e4k+ca0k+maj4k+ca0
   a0k,nca0=sa0&1,sa0>>1
   maj3k=(a2k&a1k)|(a0k&(a2k|a1k))
   ch7k=b if e6k else e4k
   sth=cthk+maj3k+(ch7k^1)+cth
   thk,ncth=sth&1,sth>>1
   sw7=thk+nh0+cw7
   w7k,ncw7=sw7&1,sw7>>1
   if chk_v7 and w7k!=want_v7:
    continue
   dfs(k+1,e5_acc|(b<<k),nca1,nce4,nca0,ncth,ncw7,w7_acc|(w7k<<k))
 dfs(0,0,0,1,0,1,1,0)
 return sols
def reconstruct_m1_pair(Q,e5,w7,e6,a2,w8,w10,a14,a15):
 c_a1=(S0(G[1])+maj(G[1],G[0],a2)-G[2])&F
 c_e4=(N[1]-G[1]-S1(N[0])-K38[8]-w8)&F
 c_a0=(S0(G[0])-G[1])&F
 w9c=(N[2]-G[2]-S1(N[1])-ch(N[1],N[0],e6)-K38[9])&F
 a1=(e5+c_a1)&F
 e4=(c_e4-ch(N[0],e6,e5))&F
 a0=(e4+c_a0+maj(G[0],a2,a1))&F
 ab=[Q[3],Q[2],Q[1],Q[0],a0,a1,a2]+list(G[:5])
 eb=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,e4,e5,e6,N[0]]
 for r in(3,2,1,0):
  t2=(S0(ab[r+3])+maj(ab[r+3],ab[r+2],ab[r+1]))&F
  eb[r+4]=(ab[r+4]+ab[r]-t2)&F
 m1=[0]*16
 for r in range(7):
  t1=(eb[r+4]-ab[r])&F
  m1[r]=(t1-eb[r]-S1(eb[r+3])-ch(eb[r+3],eb[r+2],eb[r+1])-K38[r])&F
 _,w14,_,w15=_z0(a14,a15)
 m1[7],m1[8],m1[9],m1[10]=w7,w8,(w9c-e5)&F,w10
 m1[11],m1[12],m1[13],m1[14],m1[15]=CORE_W11_13[0],CORE_W11_13[1],CORE_W11_13[2],w14,w15
 m1p=list(m1)
 m1p[7]=(m1[7]+_z20)&F
 m1p[8]=(m1[8]-4)&F
 m1p[10]=(m1[10]+_z17)&F
 m1p[15]=(m1[15]+4)&F
 c16=(m1[9]+s0(m1[1])+m1[0])&F
 return tuple(m1),tuple(m1p),c16
def _z26(Q,e5,e6,a2,w8):
 a1=(e5+S0(G[1])+maj(G[1],G[0],a2)-G[2])&F
 e4=(N[1]-G[1]-S1(N[0])-K38[8]-w8-ch(N[0],e6,e5))&F
 a0=(e4+S0(G[0])-G[1]+maj(G[0],a2,a1))&F
 e0=(a0+Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&F
 e1=(a1+Q[2]-S0(a0)-maj(a0,Q[0],Q[1]))&F
 w0=(e0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-K38[0])&F
 w1=(e1-Q[2]-Q[6]-S1(e0)-ch(e0,Q[4],Q[5])-K38[1])&F
 w9=(N[2]-G[2]-S1(N[1])-ch(N[1],N[0],e6)-K38[9]-e5)&F
 return(w9+s0(w1)+w0)&F
VAR_W8_BASE=889_408
FM12=sum(1<<p for p in list(range(17,24))+list(range(25,30)))
TMIN=24<<20
def k12_index(h0):
 return((h0>>17)&0x7F)|(((h0>>25)&0x1F)<<7)
def store_var_w8_mask_for_h0(vm,_v30,_v10=None,_v16=None):
 k12=k12_index(_v30)
 vis=range(len(_z13))if _v10 is None else _v10
 wis=range(len(W8_T5))if _v16 is None else _v16
 mask=0
 for vi in vis:
  e6,a2,_=_z13[vi]
  for wi in wis:
   if dpcnt(cell_consts(_v30,e6,a2,W8_T5[wi],G,N,K38,F7_MASK,S0,S1,maj),F7_MASK,_z23,_z28,0x8426BD20&F7_MASK,FM12,_v30&FM12)>=TMIN:
    mask|=1<<(4*vi+wi)
 addr=VAR_W8_BASE+((k12>>1)<<5)
 shift=128 if(k12&1)else 0
 cur=vm.load256_checked(addr)&~(((1<<128)-1)<<shift)
 vm.store256_checked(addr,cur|(mask<<shift))
 return k12,mask
def _z3():
 free_v7=[b for b in range(5,32)if((_z23>>b)&1)==0]
 bases=[]
 for idx in range(1<<len(free_v7)):
  x=_z28
  for k,b in enumerate(free_v7):
   if(idx>>k)&1:
    x|=1<<b
  if(((x>>20)^(x>>5))&1)==1 and(((x>>23)^(x>>8))&1)==0 and(((x>>24)^(x>>13))&1)==0:
   if((s0((x+_z20)&F)-s0(x))&F)==0xFFFFFFFC:
    bases.append(x)
 sols=solve_huang_variant(GZ_H[0],0x99CCFF09,0x42747B1A,0x161C5001)
 _v39=int(any(e5==0x8426BD20 and w7==0x06D5CF5D for e5,w7 in sols))
 return len(bases),len(sols),_v39
_z18=36
MASK32_7=sum(0xFFFFFFFF<<(_z18*i)for i in range(7))
_z36=sum((1<<32)<<(_z18*i)for i in range(7))
_z24={r:sum((0xFFFFFFFF>>r)<<(_z18*i)for i in range(7))for r in(2,3,6,7,11,13,18,22,25)}
_z31={r:sum(((0xFFFFFFFF<<(32-r))&0xFFFFFFFF)<<(_z18*i)for i in range(7))for r in(2,6,7,11,13,18,22,25)}
def splat7(c):
 c&=F
 return sum(c<<(_z18*i)for i in range(7))
def _z40(vals):
 return sum((vals[i]&F)<<(_z18*i)for i in range(7))
def _z38(vec):
 return [(vec>>(_z18*i))&F for i in range(7)]
def verify_swar7_wordram256(rng):
 vm=WordRAM256()
 def _v23(c):
  x=c&F
  x=vm.op_or(x,vm.op_shl(x,36));x=vm.op_or(x,vm.op_shl(x,72));x=vm.op_or(x,vm.op_shl(x,144))
  return vm.op_and(x,MASK32_7)
 def add7(x,y):
  return vm.op_and(vm.op_add(x,y),MASK32_7)
 def sub7(x,y):
  return vm.op_and(vm.op_sub(vm.op_or(x,_z36),y),MASK32_7)
 def rotr7(x,r):
  return vm.op_or(vm.op_and(vm.op_shr(x,r),_z24[r]),vm.op_and(vm.op_shl(x,32-r),_z31[r]))
 def shr7(x,r):
  return vm.op_and(vm.op_shr(x,r),_z24[r])
 a2,e6,w8,w9c=0x42747B1A,0x99CCFF09,0x161C5001,(0x4C6B7D7E+0x8426BD20)&F
 c_a1=(S0(G[1])+maj(G[1],G[0],a2)-G[2])&F
 c_e4=(N[1]-G[1]-S1(N[0])-K38[8]-w8)&F
 c_a0=(S0(G[0])-G[1])&F
 Q=GZ_H
 t2_0=(S0(Q[0])+maj(Q[0],Q[1],Q[2]))&F
 e0_base=(Q[3]-t2_0)&F
 c_w0=(Q[3]+Q[7]+S1(Q[4])+ch(Q[4],Q[5],Q[6])+K38[0])&F
 w0_base=(e0_base-c_w0)&F
 c_w1=(Q[2]+Q[6]+K38[1])&F
 s_ca1,s_ce4,s_ca0=splat7(c_a1),splat7(c_e4),splat7(c_a0)
 s_nE7,s_E7E6=splat7((~N[0])&F),splat7(N[0]&e6)
 s_A3xA2,s_A3aA2=splat7(G[0]^a2),splat7(G[0]&a2)
 s_e0b,s_c16b=splat7(e0_base),splat7((w9c+w0_base)&F)
 s_cv0x1,s_cv0a1=splat7(Q[0]^Q[1]),splat7(Q[0]&Q[1])
 s_cv2,s_cw1=splat7(Q[2]),splat7(c_w1)
 s_cv4x5,s_cv5=splat7(Q[4]^Q[5]),splat7(Q[5])
 for _c in [0,F,0x80000001]+[rng.u32() for _ in range(2000)]:
  _o=vm.ops;_v=_v23(_c)
  assert _v==splat7(_c) and vm.ops-_o==7,(_c,vm.ops-_o)
 checked,mism,ops_per_7=0,0,0
 for batch in range(40):
  e5s=[0x8426BD20 if(batch==0 and j==0)else rng.u32()for j in range(7)]
  e5_v=_z40(e5s)
  op0=vm.ops
  a1_v=add7(e5_v,s_ca1)
  ch8_v=vm.op_xor(vm.op_and(e5_v,s_nE7),s_E7E6)
  e4_v=sub7(s_ce4,ch8_v)
  maj4_v=vm.op_xor(vm.op_and(a1_v,s_A3xA2),s_A3aA2)
  a0_v=add7(add7(e4_v,s_ca0),maj4_v)
  e0_v=add7(a0_v,s_e0b)
  maj1_v=vm.op_xor(vm.op_and(a0_v,s_cv0x1),s_cv0a1)
  s0a0=vm.op_xor(vm.op_xor(rotr7(a0_v,2),rotr7(a0_v,13)),rotr7(a0_v,22))
  t2_1=add7(s0a0,maj1_v)
  e1_v=sub7(add7(a1_v,s_cv2),t2_1)
  s1e0=vm.op_xor(vm.op_xor(rotr7(e0_v,6),rotr7(e0_v,11)),rotr7(e0_v,25))
  chw1=vm.op_xor(vm.op_and(e0_v,s_cv4x5),s_cv5)
  w1_v=sub7(e1_v,add7(add7(s_cw1,s1e0),chw1))
  s0w1=vm.op_xor(vm.op_xor(rotr7(w1_v,7),rotr7(w1_v,18)),shr7(w1_v,3))
  c16_v=add7(sub7(add7(a0_v,s_c16b),e5_v),s0w1)
  ops_per_7=vm.ops-op0
  c16_lanes=_z38(c16_v)
  for j,e5 in enumerate(e5s):
   a1=(e5+c_a1)&F
   e4=(c_e4-ch(N[0],e6,e5))&F
   a0=(e4+c_a0+maj(G[0],a2,a1))&F
   e0=(a0+e0_base)&F
   e1=(a1+Q[2]-S0(a0)-maj(a0,Q[0],Q[1]))&F
   w0=(e0-c_w0)&F
   w1=(e1-c_w1-S1(e0)-ch(e0,Q[4],Q[5]))&F
   w9=(w9c-e5)&F
   c16_ref=(w9+s0(w1)+w0)&F
   if c16_lanes[j]!=c16_ref:
    mism+=1
   if batch==0 and j==0 and c16_ref!=0x00B50618:
    mism+=1
   checked+=1
 return checked,mism,ops_per_7
def verify_control_wordram256(rng):
 v=WordRAM256();r=1
 LIT=44;B_MAX_B=4095;R_BLK=B_MAX_B*LIT+128*13968+128*(65536+256);CAPV=1<<200
 for h in(rng.u32(),):
  k0,m=store_var_w8_mask_for_h0(v,h,range(1),range(4));o=v.ops
  k=v.op_or(v.op_and(v.op_shr(h,17),127),v.op_shl(v.op_and(v.op_shr(h,25),31),7))
  w=v.load256_checked(v.op_add(v.op_shl(v.op_shr(k,1),5),VAR_W8_BASE))
  x=v.op_and(v.op_shr(w,v.op_shl(v.op_and(k,1),7)),(1<<128)-1);b=v.ops-o;o=v.ops
  t=v.op_add(1<<99,R_BLK);u=v.op_sub(CAPV,t);sg=v.op_shr(u,255);v.op_branch(sg);[v.load256_checked(VAR_W8_BASE)for _ in(0,1,2)];hb=v.ops-o;o=v.ops
  n=0
  for _ in range(3):
   n7=v.op_add(n,7);u=v.op_sub(B_MAX_B,n7);sg=v.op_shr(u,255);v.op_branch(sg);v.op_branch(1);n=n7
  pb=v.ops-o;o=v.ops
  cc=v.op_add(v.op_add(v.op_shl(n,5),v.op_shl(n,3)),v.op_shl(n,2));v.op_add(1<<99,cc);assert cc==n*LIT;pc=v.ops-o;o=v.ops
  M7,O7,H7=splat7(0xFFFF),splat7(1),splat7(0xFFFF0000);zt=lambda m,C:m.op_and(m.op_sub(m.op_and(m.op_shr(C,16),M7),O7),H7)
  gb=lambda L:_z40(L)|sum((rng.u32()&15)<<36*i+32 for i in range(7))|rng.u32()%16<<252
  for _ in(0,1,2):v.op_branch(zt(v,gb([rng.u32()|65536 for _ in range(7)])))
  pz=v.ops-o;o=v.ops;qz=1;w=WordRAM256()
  for i in range(768):
   L=[rng.u32()for _ in range(7)];j=rng.u32()%7
   if i%4==1:L[j]&=65535
   if i%4==2:L[j]=L[j]&65535|65536
   if i%4==3:L[j]|=0xFFFF0000
   qz&=int((zt(w,gb(L))!=0)==any(x>>16==0 for x in L))
  for _ in range(7):v.op_branch(0)
  pl=v.ops-o;o=v.ops;y=1<<127
  for t in(64,32,16,8,4,2,1):
   if v.op_and(y,(1<<t)-1)==0:y=v.op_shr(y,t)
  v.op_and(x,v.op_sub(x,1))
  for _ in(0,1,2):v.load256_checked(VAR_W8_BASE)
  r&=int(k==k0==k12_index(h)and x==m and b==14 and hb==7 and pb==15 and pc==6 and pz==15 and qz and pl==7 and v.ops-o==19)
 return r&verify_cold_wordram256(rng)
def verify_cold_wordram256(rng):
 a0,a1,a2,a3=G[7],G[8],G[9],G[10];e0,e1,e2,e3=N[3],N[4],N[5],N[6];ap3,ep3,ap2=_z15[10],_z12[6],_z15[9]
 sp=lambda vs:sum((x&F)<<36*i for i,x in enumerate(vs));LM,G3,G4,Z1=MASK32_7,_z36,sp([4]*7),sp([1]*7)
 ML={k:sp([(1<<32-k)-1]*7)for k in(2,6,7,10,11,13,17,18,19,22,25)};MH={k:sp([((1<<k)-1)<<32-k]*7)for k in ML}
 V=tuple(sp([x]*7)for x in((a0-S0(a3)-maj(a3,a2,a1))&F,(a0+e0+S1(e3)+ch(e3,e2,e1)+K38[14])&F,a1,a2,a3,ap2,ap3,e3,ep3,A_DIFF,0x21000,0x200,(N[5]+K38[16])&F,(_z12[5]+K38[16])&F,(e3+K38[17])&F,(ep3+K38[17])&F))
 def cs7(v,cl,ch_,b1,b3,si,c6):
  n,o,x_,a_,s_,h,l,b=v.op_and,v.op_or,v.op_xor,v.op_add,v.op_sub,v.op_shr,v.op_shl,v.op_branch
  gl=n(h(v.load256_checked(cl),a_(l(si,3),b1)),255);gh=n(h(v.load256_checked(ch_),a_(l(si,1),b3)),3)
  pa=l(o(gl,l(gh,8)),6);a4,a5=v.load256_checked(pa),v.load256_checked(o(pa,32));c7=a_(c6,l(c6,36));c7=a_(c7,l(c7,72));c6=o(c7,o(l(c7,144),l(c6,216)))
  rr=lambda x,k:o(n(h(x,k),ML[k]),n(l(x,32-k),MH[k]));bs=lambda x,k:x_(x_(rr(x,k[0]),rr(x,k[1])),rr(x,k[2]));mj=lambda x,y,z:o(n(x,y),n(z,o(x,y)));cs=lambda x,y,z:x_(z,n(x,x_(y,z)));ad=lambda p,q:n(a_(p,q),LM);sb=lambda p,q:n(s_(o(p,G3),q),LM);B2,B1=(2,13,22),(6,11,25)
  e4=ad(a4,V[0]);e5=sb(ad(a5,V[2]),ad(bs(a4,B2),mj(a4,V[4],V[3])));w4=sb(e4,V[1]);f4,f5,b5=x_(e4,V[10]),x_(e5,V[11]),ad(a5,V[9]);w6=ad(c6,x_(x_(rr(w4,17),rr(w4,19)),n(h(w4,10),ML[10])))
  t=ad(ad(ad(bs(e5,B1),cs(e5,e4,V[7])),w6),V[12]);x=ad(ad(t,bs(a5,B2)),mj(a5,a4,V[4]));u=ad(ad(ad(bs(f5,B1),cs(f5,f4,V[8])),w6),V[13]);y=ad(ad(u,bs(b5,B2)),mj(b5,a4,V[6]))
  d=sb(y,x);q,r=ad(t,V[3]),ad(u,V[5]);T=ad(ad(bs(q,B1),cs(q,e5,e4)),V[14]);U=ad(ad(bs(r,B1),cs(r,f5,f4)),V[15]);z=sb(ad(ad(bs(y,B2),mj(y,b5,a4)),U),ad(T,ad(bs(x,B2),mj(x,a5,a4))))
  m=x_(n(s_(o(o(x_(d,G4),z),G3),Z1),G3),G3);b(m);return d,z,m
 ok=1
 for _ in range(80):
  xs=[rng.u32()for _ in range(7)];ys=[rng.u32()for _ in range(7)];c6=rng.u32();v=WordRAM256();v.store256_checked(0,sp(xs));v.store256_checked(32,sp(ys));v.store256_checked(64,0);v.store256_checked(96,0);v.ops=0;d,z,mh=cs7(v,64,96,0,0,0,c6);ok&=v.ops==294
  for k in range(7):
   a4,a5=xs[k],ys[k];e4,w4,e5,_=_z0(a4,a5);f4,f5,b5=e4^0x21000,e5^0x200,(a5+A_DIFF)&F;w=(c6+s1(w4))&F;t1=(N[5]+S1(e5)+ch(e5,e4,e3)+K38[16]+w)&F;t2=(_z12[5]+S1(f5)+ch(f5,f4,ep3)+K38[16]+w)&F;xr=(t1+S0(a5)+maj(a5,a4,a3))&F;yr=(t2+S0(b5)+maj(b5,a4,ap3))&F;e6,f6=(a2+t1)&F,(ap2+t2)&F;rr_=((ep3+S1(f6)+ch(f6,f5,f4)+K38[17])+S0(yr)+maj(yr,b5,a4)-(e3+S1(e6)+ch(e6,e5,e4)+K38[17])-S0(xr)-maj(xr,a5,a4))&F;dl,zl=(d>>36*k)&F,(z>>36*k)&F;ok&=dl==((yr-xr)&F)and zl==rr_ and((mh>>36*k+32)&1)==(dl==4 and zl==0)
 return ok
def verify_pairpack_wordram256(rng):
 A=dynamic_dfs_a14(1<<30);ok=len(A)==262144;v=WordRAM256()
 for g in range(585):v.store256_checked(851_968+(g<<6),sum((A[(1+g*7+k)&262143]&F)<<36*k for k in range(7)));v.store256_checked(851_968+(g<<6)+32,sum((((1+g*7+k)*2654435761)&F)<<36*k for k in range(7)))
 for i in range(0,4095,13):g,ln=divmod(i,7);s,b=i&15,i&0x3FFF;a0,a1=524_288+((b>>1)<<5),786_432+((b>>3)<<5);v.store256_checked(a0,(g&255)<<(b&1)*128+s*8);v.store256_checked(a1,(g>>8)<<(b&7)*32+s*2);gd=((v.load256_checked(a0)>>(b&1)*128+s*8)&255)|(((v.load256_checked(a1)>>(b&7)*32+s*2)&3)<<8);ok&=((v.load256_checked(851_968+(gd<<6))>>36*ln)&F,(v.load256_checked(851_968+(gd<<6)+32)>>36*ln)&F)==(A[(1+i)&262143],(1+i)*2654435761&F)
 return int(ok)
def verify_heapslot_clusters():
 a12,a13=G[9],G[10];e12,e13=N[5],N[6];bad=n=0
 for a14,a15,_ in CLUSTER6_TOP_PAIRS:
  ok,de16=verify_pair_equations(a14,a15);e14,w14,e15,_=_z0(a14,a15);e15p,a15p=e15^0x200,(a15+A_DIFF)&F
  p16=(a12+e12+S1(e15)+ch(e15,e14,e13)+K38[16]+s1(w14))&F;q16=(p16-a12+S0(a15)+maj(a15,a14,a13))&F;qm=(q16-p16)&F;L=scan_kpi_gf2(a14,a15,de16);bad+=len(L)>=65536
  for e in L:
   x=e["e16"];a16=(x+qm)&F;b16=(a16+4)&F;ce=(a13+e13+S1(x)+ch(x,e15,e14)+K38[17])&F;dp,du=b16^a15p,a16^a15;n+=1
   bad+=not(ok and len(e)==16 and e["c16"]==(x-p16)&F and e["e16p"]==(x+de16)&F and e["a16"]==a16 and e["a16p"]==b16 and e["c_e17"]==ce and e["c_a17"]==(ce-a13+S0(a16)+maj(a16,a15,a14))&F and e["mm"]==dp^du and e["mv"]==(dp&(F^du)&a16)|((F^dp)&du&b16) and e["e15p"]==e15p and e["a15p"]==a15p and e["de17"]==0xF77FFE00 and e["alive_maj"]==(((F^dp)&(F^du)&(b16^a16))==0) and e["pmaj"]==2.0**-bin(dp^du).count("1"))
 return bad,n
ONE16=sum(1<<(16*i)for i in range(16))
HIGH16=sum(0x8000<<(16*i)for i in range(16))
def _z0(a14,a15):
 a10,a11,a12,a13=G[7],G[8],G[9],G[10]
 e10,e11,e12,e13=N[3],N[4],N[5],N[6]
 e14=(a14+a10-S0(a13)-maj(a13,a12,a11))&F
 w14=(e14-a10-e10-S1(e13)-ch(e13,e12,e11)-K38[14])&F
 e15=(a15+a11-S0(a14)-maj(a14,a13,a12))&F
 w15=(e15-a11-e11-S1(e14)-ch(e14,e13,e12)-K38[15])&F
 return e14,w14,e15,w15
def verify_pair_equations(a14,a15):
 a10,a11,a12,a13=G[7],G[8],G[9],G[10]
 ap11,ap12,ap13=_z15[8],_z15[9],_z15[10]
 e10,e11,e12,e13=N[3],N[4],N[5],N[6]
 ep11,ep12,ep13=_z12[4],_z12[5],_z12[6]
 e14,w14,e15,w15=_z0(a14,a15)
 if((e14>>12)&1)!=1 or((e14>>17)&1)!=1:
  return False,0
 e14p=e14^0x00021000
 if((e15>>9)&1)!=0:
  return False,0
 t1_15=(e11+S1(e14)+ch(e14,e13,e12)+K38[15]+w15)&F
 t1_15p=(ep11+S1(e14p)+ch(e14p,ep13,ep12)+K38[15]+((w15+4)&F))&F
 t2_15=(S0(a14)+maj(a14,a13,a12))&F
 t2_15p=(S0(a14)+maj(a14,ap13,ap12))&F
 e15_chk,a15_chk=(a11+t1_15)&F,(t1_15+t2_15)&F
 e15p_chk,a15p_chk=(ap11+t1_15p)&F,(t1_15p+t2_15p)&F
 if e15_chk!=e15 or a15_chk!=a15 or((e15p_chk-e15)&F)!=0x200 or((a15p_chk-a15)&F)!=A_DIFF:
  return False,0
 if((s1((w15+4)&F)-s1(w15))&F)!=((-_z17)&F):
  return False,0
 if((s0((w15+4)&F)-s0(w15))&F)!=A_DIFF:
  return False,0
 e15p,a15p=e15^0x200,(a15+A_DIFF)&F
 dt1_16=(ep12-e12+S1(e15p)-S1(e15)+ch(e15p,e14p,ep13)-ch(e15,e14,e13))&F
 dt2_16=(S0(a15p)-S0(a15)+maj(a15p,a14,ap13)-maj(a15,a14,a13))&F
 if((dt1_16+dt2_16)&F)!=4:
  return False,0
 de16=((ap12-a12)+dt1_16)&F
 return True,de16
def verify_oneload16_wordram256(rng):
 vm=WordRAM256()
 regions=((0,524_288),(524_288,262_144),(786_432,65_536),(851_968,37_440),(889_408,65_536),(954_944,2_048),(956_992,1_024),(958_016,256),(958_272,2_048),(960_320,4_096),(964_416,1_024),(965_440,55_296),)
 pos=0
 for idx_r,(base,sz)in enumerate(regions):
  assert base==pos and(base&31)==0 and(sz&31)==0
  if base>=524_288:
   vm.store256_checked(base,0xA500+idx_r)
   vm.store256_checked(base+sz-32,0x5A00+idx_r)
   assert vm.load256_checked(base)==0xA500+idx_r and vm.load256_checked(base+sz-32)==0x5A00+idx_r
  pos+=sz
 _v28=pos
 assert _v28==1_020_736
 planted=[0x00B50618]
 while len(planted)<256:
  k=rng.u32()
  if(k>>16)&0xFFFF:
   planted.append(k)
 for k in planted:
  b=k&0x3FFF
  addr=b<<5
  cur=vm.load256_checked(addr)
  slot=next((i for i in range(16) if(cur>>(16*i))&0xFFFF==0),16)
  if slot<16:
   tag=(k>>16)&0xFFFF
   vm.store256_checked(addr,cur|(tag<<(16*slot)))
 def _v8(c16):
  b=vm.op_and(c16,0x3FFF)
  addr=vm.op_shl(b,5)
  w=vm.load256_checked(addr)
  t=vm.op_and(vm.op_shr(c16,16),0xFFFF)
  t=vm.op_or(t,vm.op_shl(t,16))
  t=vm.op_or(t,vm.op_shl(t,32))
  t=vm.op_or(t,vm.op_shl(t,64))
  t=vm.op_or(t,vm.op_shl(t,128))
  x=vm.op_xor(w,t)
  xm1=vm.op_sub(x,ONE16)
  nx=vm.op_xor(x,M256)
  z=vm.op_and(vm.op_and(xm1,nx),HIGH16)
  return z
 mism,probe_ops=0,0
 for k in planted:
  op0=vm.ops
  z=_v8(k)
  probe_ops=vm.ops-op0
  if z==0:
   mism+=1
 _v20=0
 while _v20<512:
  q=rng.u32()
  t=(q>>16)&0xFFFF
  if t==0:
   continue
  z=_v8(q)
  b=q&0x3FFF
  w_ref=vm.mem.get(b<<5,0)
  ref_hit=any(((w_ref>>(16*s))&0xFFFF)==t for s in range(16))
  if(z!=0)!=ref_hit:
   mism+=1
  _v20+=1
 _v4=0
 e14,w14,e15,w15=_z0(0x5BDE5962,0x9B3A6D8A)
 if e14!=0xE7FFB847 or w14!=0x57D7F6A3 or e15!=0xB4531C01 or w15!=0xC0FBD03B:
  _v4+=1
 if((0x00B50618+s1(w14))&F)!=0x06453B04:
  _v4+=1
 return probe_ops,mism,_v4,_v28
_z39=tuple(sum((1<<j)for j in range(32)if(S1(1<<j)>>b)&1)for b in range(32))
def dynamic_dfs_a14(limit=16):
 a10,a11,a12,a13=G[7],G[8],G[9],G[10]
 ap11,ap12,ap13=_z15[8],_z15[9],_z15[10]
 e11,e12,e13=N[4],N[5],N[6]
 ep11,ep12,ep13=_z12[4],_z12[5],_z12[6]
 c_e14=(a10-S0(a13)-maj(a13,a12,a11))&F
 tm_a14=(A_DIFF+ap11-a11-0x200)&F
 y_s1=S1(0x00021000)
 y_bits=(1,11,19,24)
 base_dch15=(0x200-4-(ap11-a11)-(ep11-e11))&F
 found=[]
 for s_mask in range(16):
  s1_y=sum((1<<b)for k,b in enumerate(y_bits)if(s_mask>>k)&1)
  tc=(base_dch15-(y_s1-2*s1_y))&F
  T=[]
  for i in range(32):
   u3,u2,b3,b2,f3,f2,g3,g2,ci,ti,ki=[(v>>i)&1 for v in(a13,a12,ap13,ap12,e13,e12,ep13,ep12,c_e14,tm_a14,tc)]
   z=i==12 or i==17;r=[]
   for x in(0,1):
    for st in range(8):
     sm=((x&u3)^(x&u2)^(u3&u2))+ti+(st&1);se=x+ci+((st>>1)&1);q=se&1;sc=(f3 if q else f2)+ki+(st>>2)
     r.append(-1 if(sm&1)!=((x&b3)^(x&b2)^(b3&b2))or(z and q!=1)or(sc&1)!=(g2 if z else(g3 if q else g2))else(sm>>1)|((se>>1)<<1)|((sc>>1)<<2))
   T.append(r)
  stk=[(0,0,0)]
  while stk:
   i,v,st=stk.pop()
   if i==32:
    z=(v+c_e14)&F
    if(((z>>6|z<<26)^(z>>11|z<<21)^(z>>25|z<<7))&F&y_s1)==s1_y:
     found.append(v)
     if len(found)>=limit:return found
    continue
   r=T[i]
   for x in(1,0):
    n=r[8*x+st]
    if n>=0:stk.append((i+1,v|(x<<i),n))
 return found
def dynamic_dfs_a15(a14,limit=0):
 a10,a11,a12,a13=G[7],G[8],G[9],G[10]
 ap12,ap13=_z15[9],_z15[10]
 e11,e12,e13,ep12,ep13=N[4],N[5],N[6],_z12[5],_z12[6]
 e14=(a14+a10-S0(a13)-maj(a13,a12,a11))&F
 e14p=e14^0x00021000
 c_e15=(a11-S0(a14)-maj(a14,a13,a12))&F
 c_w15=(c_e15-a11-e11-S1(e14)-ch(e14,e13,e12)-K38[15])&F
 da12,de12,neg_d=(ap12-a12)&F,(ep12-e12)&F,(-_z17)&F
 de16_tgts=[((-0x200)+s1*(1<<21)+s2*(1<<5)+s3*4)&F for s1 in(-1,1)for s2 in(-1,1)for s3 in(-1,1)]
 y_s1,y_s1_b=S1(0x200),(3,16,30)
 y_s0,y_s0_b=S0(0x08010000),(3,5,25,26)
 good_ch=[]
 for de16 in de16_tgts:
  for sm1 in range(8):
   s1_y=sum((1<<b)for k,b in enumerate(y_s1_b)if(sm1>>k)&1)
   tc=(de16-da12-de12-(y_s1-2*s1_y))&F
   reach=1
   for i in range(32):
    e14i,e14pi,e13i,e13pi,tci=(e14>>i)&1,(e14p>>i)&1,(e13>>i)&1,(ep13>>i)&1,(tc>>i)&1
    nr,hi=0,(0 if i==9 else 1)
    for c in(0,1):
     if not((reach>>c)&1):
      continue
     for e15i in range(hi+1):
      e15pi=1 if i==9 else e15i
      s=(e14i if e15i else e13i)+tci+c
      if(s&1)==(e14pi if e15pi else e13pi):
       nr|=1<<(s>>1)
    reach=nr
    if not reach:
     break
   if reach:
    good_ch.append((de16,s1_y,tc))
 out=[]
 for de16,s1_y,tc in good_ch:
  base_tm=(4-de16+da12)&F
  for sm0 in range(16):
   s0_y=sum((1<<b)for k,b in enumerate(y_s0_b)if(sm0>>k)&1)
   tm=(base_tm-(y_s0-2*s0_y))&F
   reach=1
   for i in range(32):
    a14i,a13i,a13pi,tmi=(a14>>i)&1,(a13>>i)&1,(ap13>>i)&1,(tm>>i)&1
    lo,hi,nr=(1 if i==27 else 0),(0 if i==16 else 1),0
    for c in(0,1):
     if not((reach>>c)&1):
      continue
     for x in range(lo,hi+1):
      xp=(x^1)if(i==16 or i==27)else x
      s=((x&a14i)^(x&a13i)^(a14i&a13i))+tmi+c
      if(s&1)==((xp&a14i)^(xp&a13pi)^(a14i&a13pi)):
       nr|=1<<(s>>1)
    reach=nr
    if not reach:
     break
   if not reach:
    continue
   def rec(i,ce,cc,cm,val):
    if limit and len(out)>=limit:
     return
    if i==32:
     e15=(val+c_e15)&F
     if(S1(e15)&y_s1)!=s1_y or(S0(val)&y_s0)!=s0_y:
      return
     w15=(val+c_w15)&F
     if((s1((w15+4)&F)-s1(w15))&F)!=neg_d or((s0((w15+4)&F)-s0(w15))&F)!=A_DIFF:
      return
     out.append((val,de16))
     return
    a14i,a13i,a13pi=(a14>>i)&1,(a13>>i)&1,(ap13>>i)&1
    e14i,e14pi,e13i,e13pi=(e14>>i)&1,(e14p>>i)&1,(e13>>i)&1,(ep13>>i)&1
    ce15i,tci,tmi=(c_e15>>i)&1,(tc>>i)&1,(tm>>i)&1
    lo,hi=(1 if i==27 else 0),(0 if i==16 else 1)
    for x in range(lo,hi+1):
     xp=(x^1)if(i==16 or i==27)else x
     sm=((x&a14i)^(x&a13i)^(a14i&a13i))+tmi+cm
     if(sm&1)!=((xp&a14i)^(xp&a13pi)^(a14i&a13pi)):
      continue
     se=x+ce15i+ce
     e15i=se&1
     if i==9 and e15i!=0:
      continue
     e15pi=1 if i==9 else e15i
     sc=(e14i if e15i else e13i)+tci+cc
     if(sc&1)!=(e14pi if e15pi else e13pi):
      continue
     rec(i+1,se>>1,sc>>1,sm>>1,val|(x<<i))
   rec(0,0,0,0,0)
   if limit and len(out)>=limit:
    return out
 return out
def _z8(de16,max_c=2):
 out=[]
 def rec(bit,cin,dx,fm,fv,uc):
  if bit==32:
   out.append((dx,fm,fv))
   return
  di=(de16>>bit)&1
  ndx=dx|((di^cin)<<bit)
  if di==cin:
   rec(bit+1,di,ndx,fm,fv,uc)
  else:
   rec(bit+1,0,ndx,fm|(1<<bit),fv,uc)
   if uc<max_c:
    rec(bit+1,1,ndx,fm|(1<<bit),fv|(1<<bit),uc+1)
 rec(0,0,0,0,0,0)
 return out
def _z27(eqs):
 pm,pr,has=[0]*32,[0]*32,[False]*32
 for m,r in eqs:
  while m:
   lb=(m&-m).bit_length()-1
   if has[lb]:
    m^=pm[lb]
    r^=pr[lb]
   else:
    pm[lb],pr[lb],has[lb]=m,r,True
    break
  if m==0 and r!=0:
   return None
 for p in range(31,-1,-1):
  if not has[p]:
   continue
  for q in range(p):
   if has[q]and((pm[q]>>p)&1):
    pm[q]^=pm[p]
    pr[q]^=pr[p]
 x0=sum((1<<p)for p in range(32)if has[p]and pr[p])
 basis=[(1<<f)|sum((1<<p)for p in range(32)if has[p]and((pm[p]>>f)&1))for f in range(32)if not has[f]]
 return x0,basis
def scan_kpi_gf2(a14,a15,de16,_v2=0,only_f77=True):
 a10,a11,a12,a13=G[7],G[8],G[9],G[10]
 ap13=_z15[10]
 e10,e11,e12,e13,ep13=N[3],N[4],N[5],N[6],_z12[6]
 e14,w14,e15,_=_z0(a14,a15)
 e14p,e15p,a15p=e14^0x00021000,e15^0x200,(a15+A_DIFF)&F
 p16=(a12+e12+S1(e15)+ch(e15,e14,e13)+K38[16]+s1(w14))&F
 q16=(p16-a12+S0(a15)+maj(a15,a14,a13))&F
 qmp=(q16-p16)&F
 da13,de13=(ap13-a13)&F,(ep13-e13)&F
 b27=(e15>>27)&1
 de17_list=(0xF77FFE00,)if only_f77 else(0xF77FFE00,0xF87FFE00,0x077FFE00,0x087FFE00)
 seen=set()
 out=[]
 for dx,fm,fv in _z8(de16,2):
  if(fm&(1<<27))and((fv>>27)&1)!=b27:
   continue
  yx=S1(dx)
  fc=0x00021200&(F^fm)
  fcb=[b for b in range(32)if(fc>>b)&1]
  fm_full=fm|(1<<27)|fc
  for ci in range(1<<len(fcb)):
   xr=fv|(b27<<27)
   for k,b in enumerate(fcb):
    if(ci>>k)&1:
     xr|=1<<b
   dch=(ch(xr^dx,e15p,e14p)-ch(xr,e15,e14))&F
   for de17 in de17_list:
    rn=(de17-da13-de13-dch)&F
    diff=(yx-rn)&F
    if diff&1:
     continue
    v0=diff>>1
    for v in(v0,v0|0x80000000):
     if v&(F^yx):
      continue
     eqs=[]
     m=fm_full
     while m:
      b=(m&-m).bit_length()-1
      m&=m-1
      eqs.append((1<<b,(xr>>b)&1))
     ym=yx
     while ym:
      b=(ym&-ym).bit_length()-1
      ym&=ym-1
      eqs.append((_z39[b],(v>>b)&1))
     sol=_z27(eqs)
     if sol is None:
      continue
     x0,basis=sol
     if len(basis)>15:
      continue
     x=x0
     for g in range(1<<len(basis)):
      if g>0:
       x^=basis[(g&-g).bit_length()-1]
      a16=(x+qmp)&F
      a16p=(a16+4)&F
      d17a=(S0(a16p)-S0(a16)+maj(a16p,a15p,a14)-maj(a16,a15,a14))&F
      if((da13-d17a)&F)==de17:
       xp=(x+de16)&F
       if((da13+de13+S1(xp)-S1(x)+ch(xp,e15p,e14p)-ch(x,e15,e14))&F)==de17:
        c16=(x-p16)&F
        if(c16,de17)not in seen:
         seen.add((c16,de17))
         c_e17=(a13+e13+S1(x)+ch(x,e15,e14)+K38[17])&F
         c_a17=(c_e17-a13+S0(a16)+maj(a16,a15,a14))&F
         dp,du=a16p^a15p,a16^a15
         alive_maj=(((F^dp)&(F^du)&(a16p^a16))==0)
         mm=dp^du
         mv=(dp&(F^du)&a16)|((F^dp)&du&a16p)
         out.append({"c16":c16,"de17":de17,"e15":e15,"e15p":e15p,"e16":x,"e16p":xp,"a15":a15,"a15p":a15p,"a16":a16,"a16p":a16p,"c_e17":c_e17,"c_a17":c_a17,"alive_maj":alive_maj,"mm":mm,"mv":mv,"pmaj":2.0**(-bin(mm).count("1")),})
         if _v2 and len(out)>=_v2:
          return out
 return out
def _z5(ent,rng,n_cond,_v5=0):
 if not ent["alive_maj"]:
  return 0.0,0,[]
 inv_mm,mv,pmaj=F^ent["mm"],ent["mv"],ent["pmaj"]
 delta_ce=(ent["c_e17"]-ent["c_a17"])&F
 de17=ent["de17"]
 e16,e16p,e15,e15p=ent["e16"],ent["e16p"],ent["e15"],ent["e15p"]
 a16,a16p=ent["a16"],ent["a16p"]
 de14=0xFFFDF000
 hits=0
 states=[]
 for r in rng.u32_block(n_cond):
  a17=(r&inv_mm)|mv
  e17=(a17+delta_ce)&F
  e17p=(e17+de17)&F
  if((de14+S1(e17p)-S1(e17)+ch(e17p,e16p,e15p)-ch(e17,e16,e15))&F)==0:
   hits+=1
   if _v5 and len(states)<_v5:
    states.append((e15,e15p,e16,e16p,e17,e17p,a16p,a16))
 return pmaj*(hits/n_cond),hits,states
P1_SEED_CONST=0x13572468AAAA5555
def _z7(state):
 state=(state+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=state
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return state,(z^(z>>31))&F
def build_oneload16_streaming(_v37,heap_cap=4095,m_keep=78,n_cond_p1=16):
 import heapq
 def det_q18(ent,pidx,ki,n_s):
  if not ent["alive_maj"]:
   return 0.0
  inv_mm,mv,pmaj=F^ent["mm"],ent["mv"],ent["pmaj"]
  delta_ce,de17=(ent["c_e17"]-ent["c_a17"])&F,ent["de17"]
  e16,e16p,e15,e15p=ent["e16"],ent["e16p"],ent["e15"],ent["e15p"]
  st=((pidx*0x9E3779B97F4A7C15)^(ki<<11)^P1_SEED_CONST)&0xFFFFFFFFFFFFFFFF
  h=0
  for _ in range(n_s):
   st,r=_z7(st)
   a17=(r&inv_mm)|mv
   e17=(a17+delta_ce)&F
   e17p=(e17+de17)&F
   if((0xFFFDF000+S1(e17p)-S1(e17)+ch(e17p,e16p,e15p)-ch(e17,e16,e15))&F)==0:
    h+=1
  return pmaj*(h/n_s)
 heap=[]
 for pidx,(a14,a15,de16)in enumerate(_v37):
  ents=[e for e in scan_kpi_gf2(a14,a15,de16,_v2=0)if e["alive_maj"]]
  if not ents:
   continue
  sc=sorted((det_q18(e,pidx,ki,n_cond_p1)for ki,e in enumerate(ents)),reverse=True)
  _v25=sum(sc[:m_keep])
  item=(_v25,pidx,a14,a15,de16)
  if len(heap)<heap_cap:
   heapq.heappush(heap,item)
  elif _v25>heap[0][0]:
   heapq.heapreplace(heap,item)
 winners=sorted(heap,key=lambda x:-x[0])
 vm=WordRAM256()
 pairs=[(0,0)]+[(a14,a15)for _,_,a14,a15,_ in winners]
 cold_pids={}
 kept=0
 bands=((3.0e-4,1.0),(1.7e-4,3.0e-4),(-1.0,1.7e-4))
 for lo_q,hi_q in bands:
  for pid,(_,pidx_w,a14,a15,de16)in enumerate(winners,start=1):
   ents=[e for e in scan_kpi_gf2(a14,a15,de16,_v2=0)if e["alive_maj"]]
   for ki in sorted(sorted(range(len(ents)),key=lambda k:(-det_q18(ents[k],pidx_w,k,n_cond_p1),k))[:m_keep]):
    e=ents[ki]
    qh=det_q18(e,pid,ki,max(4,n_cond_p1//2))
    if not(lo_q<=qh<hi_q):
     continue
    c16=e["c16"]
    t16=(c16>>16)&0xFFFF
    if t16==0:
     continue
    b=c16&0x3FFF
    addr=b<<5
    cur=vm.load256_checked(addr)
    s=next((i for i in range(16) if(cur>>(16*i))&0xFFFF==0),16)
    if s<16:
     vm.store256_checked(addr,cur|(t16<<(16*s)))
     cold_pids.setdefault(b,[]).append(pid)
     kept+=1
 return vm,pairs,cold_pids,kept
def run_full_attack_bounded(vm,pairs,cold_pids,n_epochs=1,l_cnt=1,b_max=4096,c_max=128,_v3=10**9,rng=None,_v12=None,):
 w_ops,st,th,eh=0,0,0,0
 LIT=44;b_max7=(b_max//7)*7;R_BLK=b_max7*LIT+c_max*13968+128*(65536+256)
 a12,a13,ap13=G[9],G[10],_z15[10]
 e12,e13,ep13=N[5],N[6],_z12[6]
 for _ in range(n_epochs):
  m0_base=list(_v12)if _v12 is not None else [rng.u32()for _ in range(16)]
  if w_ops+812>_v3:
   return None,st,th,eh
  w_ops+=812
  for cnt in range(l_cnt):
   m0=tuple(m0_base)if _v12 is not None else tuple(m0_base[:15]+[cnt])
   if w_ops+1918>_v3:
    return None,st,th,eh
   w_ops+=1918
   _,_,_,Q=_z14(FIPS_IV,m0,38)
   k12=k12_index(Q[0])
   word_m=vm.load256_checked(VAR_W8_BASE+((k12>>1)<<5))
   mask128=(word_m>>(128 if(k12&1)else 0))&((1<<128)-1)
   sb,cb=0,0
   mb=mask128
   if w_ops+R_BLK>_v3:
    return None,st,th,eh
   while mb:
    bit=(mb&-mb).bit_length()-1
    mb&=mb-1
    e6,a2,w10=_z13[bit>>2]
    w8=W8_T5[bit&3]
    sols,oc,cut=cell_run(vm,Q[0],e6,a2,w8,max(1,min(b_max7-sb,4096)))
    w_ops+=oc;sols=sols[:max(1,min(b_max7-sb,4096))]
    w_ops+=len(sols)*LIT
    for e5,w7 in sols:
     sb+=1
     st+=1
     _,_,c16=reconstruct_m1_pair(Q,e5,w7,e6,a2,w8,w10,pairs[1][0],pairs[1][1])
     t16=(c16>>16)&0xFFFF
     if t16==0:
      continue
     b=c16&0x3FFF
     w=vm.load256_checked(b<<5)
     if not any(((w>>(16*s))&0xFFFF)==t16 for s in range(16)):
      continue
     th+=1
     for s,pid in enumerate(cold_pids.get(b,())):
      if((w>>(16*s))&0xFFFF)!=t16:
       continue
      if cb>=c_max:
       break
      cb+=1
      a14,a15=pairs[pid]
      e14,w14,e15,_=_z0(a14,a15)
      e14p,e15p,a15p=e14^0x00021000,e15^0x200,(a15+A_DIFF)&F
      w16=(c16+s1(w14))&F
      t1_16=(e12+S1(e15)+ch(e15,e14,e13)+K38[16]+w16)&F
      e16,a16=(a12+t1_16)&F,(t1_16+S0(a15)+maj(a15,a14,a13))&F
      t1_16p=(_z12[5]+S1(e15p)+ch(e15p,e14p,ep13)+K38[16]+w16)&F
      e16p,a16p=(_z15[9]+t1_16p)&F,(t1_16p+S0(a15p)+maj(a15p,a14,ap13))&F
      if w_ops+328>_v3:
       return None,st,th,eh
      w_ops+=328
      if((a16p-a16)&F)!=4:
       continue
      t1_17=(e13+S1(e16)+ch(e16,e15,e14)+K38[17])&F
      t1_17p=(ep13+S1(e16p)+ch(e16p,e15p,e14p)+K38[17])&F
      t2_17=(S0(a16)+maj(a16,a15,a14))&F
      t2_17p=(S0(a16p)+maj(a16p,a15p,a14))&F
      if((t1_17p+t2_17p-t1_17-t2_17)&F)!=0:
       continue
      eh+=1
      if w_ops+2728>_v3:
       return None,st,th,eh
      w_ops+=2728
      m1,m1p,_=reconstruct_m1_pair(Q,e5,w7,e6,a2,w8,w10,a14,a15)
      w17=(s1(m1[15])+m1[10]+s0(m1[2])+m1[1])&F
      a17=(t1_17+t2_17+w17)&F
      if maj(a17,a16p,a15p)!=maj(a17,a16,a15):
       continue
      e17,e17p=(a13+t1_17+w17)&F,(ap13+t1_17p+w17)&F
      if((0xFFFDF000+S1(e17p)-S1(e17)+ch(e17p,e16p,e15p)-ch(e17,e16,e15))&F)!=0:
       continue
      if w_ops+4*2728>_v3:
       return None,st,th,eh
      w_ops+=4*2728
      _,_,_,ha=_z14(Q,m1,38)
      _,_,_,hb=_z14(Q,m1p,38)
      pad=(0x80000000,)+(0,)*14+(1024,)
      _,_,_,pa=_z14(ha,pad,38)
      _,_,_,pb=_z14(hb,pad,38)
      if m1!=m1p and ha==hb and pa==pb:
       return(m0,m1,m1p,_z21(pa).hex()),st,th,eh
     if sb>=b_max7:
      break
    if sb>=b_max7:
     break
 return None,st,th,eh
def compute_exact_decimal_ledger():
 C38=Decimal(2728)
 F23=Decimal(2728-15*54)
 assert F23==Decimal(1918)
 MU_REQ=Decimal("0.49679")
 CAP=Decimal(10002)/Decimal(10000)
 ln2=Decimal(2).ln()
 PRE_LOG2=Decimal("58.00007")
 PRE=(PRE_LOG2*ln2).exp()
 assert PRE>=Decimal(2)**58+Decimal(2**43+2**42)
 MEM_BYTES=1_020_736
 MEM_LOG2_CLAIM=Decimal("20.0")
 K_CONS=Decimal(253670)
 Q18_CONS=Decimal("1.80e-4")
 _v15=Decimal("1.93647029e-4")
 Q18_MEAN=Decimal("1.96139018e-4")
 Q18_UNSORT=Decimal("9.84081546e-5")
 Q19_LCB=Decimal("0.01536831")
 Q19_MEAN=Decimal("0.01551485")
 QT_GZ32_LCB=Decimal("2.74000000e-11")
 _v35=Decimal("2.74645420e-11")
 QT_T1_LCB=Decimal("2.65614003e-11")
 def S(ops_str,K,q18,q19,qt,pre=PRE,_v29=MEM_LOG2_CLAIM,fp_steps=Decimal(328*38)/Decimal(2728),_v26=Decimal(1),mu=MU_REQ,):
  mr=K/Decimal(2**32)
  fp_comp=(Decimal(16)/Decimal(65536))*(Decimal(fp_steps)/Decimal(38))
  tr_comp=mr*_v26+mr*q18*Decimal(4)
  cps=Decimal(ops_str)/C38+fp_comp+tr_comp
  p_hit=mr*q18*q19*qt
  t_tot=(mu/p_hit)*cps*CAP+pre
  tot_log2=t_tot.ln()/ln2
  _v27=tot_log2.quantize(Decimal("0.00001"),rounding=ROUND_CEILING)
  pen=max(Decimal("0"),_v29-Decimal("20.0"))
  return float(_v27),float(_v27+pen)
 p_t,p_s=S(HS,K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 f38_t,f38_s=S("125.0",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 s4_t,s4_s=S("135.0",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 s1_t,s1_s=S("160.0",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 t1_t,t1_s=S(HS,K_CONS,Q18_CONS,Q19_LCB,QT_T1_LCB)
 elcb_t,elcb_s=S(HS,K_CONS,_v15,Q19_LCB,QT_GZ32_LCB)
 mean_t,mean_s=S(HS,K_CONS,Q18_MEAN,Q19_MEAN,_v35)
 k240_t,k240_s=S(HS,Decimal(240000),Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 pre60_t,pre60_s=S(HS,K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB,pre=Decimal(2**60))
 noenr_t,noenr_s=S(HS,K_CONS,Q18_UNSORT,Q19_LCB,QT_GZ32_LCB)
 opt_t,opt_s=S("72.0",Decimal(254000),_v15,Q19_LCB,QT_GZ32_LCB,pre=(Decimal("56.95")*ln2).exp(),_v29=Decimal("20.0"),fp_steps=2,_v26=Decimal(4)/Decimal(38),mu=Decimal("0.55"),)
 return {"f23_exact_ops":int(F23),"peak_ram_bytes":MEM_BYTES,"memory_log2_bytes":float(MEM_LOG2_CLAIM),"preprocessing_log2":float(PRE_LOG2),"primary_time_log2":p_t,"primary_normalized_score":p_s,"sens_f38_125_score":f38_s,"sens_f38_swar4_135_score":s4_s,"sens_scalar_swar1_160_score":s1_s,"sens_tier1_tau_120_score":t1_s,"sens_entry_lcb_120_score":elcb_s,"sens_mean_120_score":mean_s,"sens_k240k_120_score":k240_s,"sens_pre_2_60_score":pre60_s,"sens_no_enr_120_score":noenr_s,"sens_optimistic_kernel_only_72_score":opt_s,}
def verify_preprocessing_witness():
 a6,a5=G[3],G[2]
 e7,e8,e9,e10=N[0],N[1],N[2],N[3]
 e7p,e8p,e9p,e10p=_z12[0],_z12[1],_z12[2],_z12[3]
 cw10=((e10-a6)-S1(e9)-ch(e9,e8,e7)-K38[10])&F
 tdch9=((e9p-a5-S1(e8p))-(e9-a5-S1(e8)))&F
 nt1,nt2=(-TAU_T1)&F,(-TAU_T2)&F
 var32_ok=int(all(((cw10-e6)&F)==w10 and((ch(e8p,e7p,e6)-ch(e8,e7,e6))&F)==tdch9 and((s0((w10+_z17)&F)-s0(w10))&F)in(nt1,nt2)for e6,_,w10 in _z13))
 base_e6,pin_mask=0x19CCDF02,0x7FFFCC00
 sols,nodes=[],0
 def dfs_e6(bit,val,carry):
  nonlocal nodes
  nodes+=1
  if bit==32:
   sols.append(val)
   return
  b8,b7=(e8>>bit)&1,(e7>>bit)&1
  b8p,b7p=(e8p>>bit)&1,(e7p>>bit)&1
  tb=(tdch9>>bit)&1
  for b in((((base_e6>>bit)&1),)if((pin_mask>>bit)&1)else(0,1)):
   s=((b8&b7)^((1-b8)&b))+tb+carry
   if(s&1)==((b8p&b7p)^((1-b8p)&b)):
    dfs_e6(bit+1,val|(b<<bit),s>>1)
 dfs_e6(0,0,0)
 t1={v for v in sols if((s0(((cw10-v)&F)+_z17)-s0((cw10-v)&F))&F)==nt1}
 t2={v for v in sols if((s0(((cw10-v)&F)+_z17)-s0((cw10-v)&F))&F)==nt2}
 e6_rec=int(len(t1)==16 and len(t2)==16 and(t1|t2)=={v[0]for v in _z13})
 vm0=WordRAM256()
 skel_ok=int(((s1((_z25[15]+4)&F)-s1(_z25[15])+_z17)&F)==0 and((s0((_z25[7]+_z20)&F)-s0(_z25[7])+4)&F)==0 and((s0((W8_T5[0]-4)&F)-s0(W8_T5[0])+_z20+A_DIFF)&F)==0 and((s1((_v13-A_DIFF)&F)-s1(_v13)+s0((_v14+_z17)&F)-s0(_v14))&F)==0 and((s0((_z25[15]+4)&F)-s0(_z25[15])-A_DIFF)&F)==0)
 def xdp_cnt(dx,tau):
  d0,d1=1,0
  for k in range(32):
   dk,tk=(dx>>k)&1,(tau>>k)&1
   n0=n1=0
   for c,w0 in((0,d0),(1,d1)):
    if w0:
     for yk in(0,1):
      sm=yk+tk+c
      if(sm&1)==(yk^dk):
       if sm>>1:n1+=w0
       else:n0+=w0
   d0,d1=n0,n1
  return d0+d1
 r25_dx={}
 for hi in range(65536):
  dx=s1(hi<<16)^s1(((hi+0x07FF)&0xFFFF)<<16)
  r25_dx[dx]=r25_dx.get(dx,0)+1
 p25_t1=sum(m0*xdp_cnt(dx,TAU_T1)for dx,m0 in r25_dx.items())
 p25_t2=sum(m0*xdp_cnt(dx,TAU_T2)for dx,m0 in r25_dx.items())
 skel_ok=int(skel_ok and xdp_cnt(s0(_z23),(-4)&F)==(1<<27)and xdp_cnt(s0(0x1FFC),(-A_DIFF-_z20)&F)==8192 and p25_t1>p25_t2>0)
 for slot in range(128):
  vm0.store256_checked(slot<<5,(slot<<64)|(base_e6&F))
 out_e6=sorted(t1|t2)
 for i in range(0,32,8):
  w=sum((out_e6[i+k]<<(32*k))for k in range(8))
  vm0.store256_checked(523_712+(i>>3)*32,w)
 s0_ram_ok=int(all(((vm0.load256_checked(523_712+(i>>3)*32)>>(32*(i&7)))&F)==out_e6[i]for i in range(32))and max(vm0.mem)+32<=524_288)
 m64=(1<<64)-1
 def vm_mul64(vm,x,c):
  acc,first=0,True
  for bit in range(64):
   if(c>>bit)&1:
    t=x if bit==0 else vm.op_shl(x,bit)
    acc,first=(t if first else vm.op_add(acc,t)),False
  return vm.op_and(acc,m64)
 def vm_r32(vm,x,n):
  return vm.op_and(vm.op_or(vm.op_shr(x,n),vm.op_shl(x,32-n)),F)
 def vm_s1(vm,x):
  return vm.op_xor(vm.op_xor(vm_r32(vm,x,6),vm_r32(vm,x,11)),vm_r32(vm,x,25))
 def vm_ch(vm,x,y,z):
  return vm.op_xor(vm.op_and(x,y),vm.op_and(vm.op_xor(x,F),z))
 _,de16_gz=verify_pair_equations(GZ_PAIR[0],GZ_PAIR[1])
 ent0=scan_kpi_gf2(GZ_PAIR[0],GZ_PAIR[1],de16_gz,_v2=1)[0]
 imm,mv=F^ent0["mm"],ent0["mv"]
 dce,de17=(ent0["c_e17"]-ent0["c_a17"])&F,ent0["de17"]
 e16,e16p,e15,e15p=ent0["e16"],ent0["e16p"],ent0["e15"],ent0["e15p"]
 vm,st_v,st_r,p1_mism=WordRAM256(),P1_SEED_CONST,P1_SEED_CONST,0
 for _ in range(64):
  st_r,rr=_z7(st_r)
  a17r=(rr&imm)|mv
  e17r=(a17r+dce)&F
  e17pr=(e17r+de17)&F
  okr=(((0xFFFDF000+S1(e17pr)-S1(e17r)+ch(e17pr,e16p,e15p)-ch(e17r,e16,e15))&F)==0)
  st_v=vm.op_and(vm.op_add(st_v,0x9E3779B97F4A7C15),m64)
  z=vm.op_and(vm.op_xor(st_v,vm.op_shr(st_v,30)),m64)
  z=vm_mul64(vm,z,0xBF58476D1CE4E5B9)
  z=vm.op_and(vm.op_xor(z,vm.op_shr(z,27)),m64)
  z=vm_mul64(vm,z,0x94D049BB133111EB)
  rv=vm.op_and(vm.op_xor(z,vm.op_shr(z,31)),F)
  a17v=vm.op_or(vm.op_and(rv,imm),mv)
  e17v=vm.op_and(vm.op_add(a17v,dce),F)
  e17pv=vm.op_and(vm.op_add(e17v,de17),F)
  tv=vm.op_add(0xFFFDF000,vm.op_sub(vm_s1(vm,e17pv),vm_s1(vm,e17v)))
  tv=vm.op_and(vm.op_add(tv,vm.op_sub(vm_ch(vm,e17pv,e16p,e15p),vm_ch(vm,e17v,e16,e15))),F)
  vm.ops+=2
  if rv!=rr or(tv==0)!=okr:
   p1_mism+=1
 p1_ops=vm.ops//64
 s12_ops=128*(1<<19)*64+8192+25_300_000*5596+2_345_000*258*4096*p1_ops+1_000_000_000
 s12_l2=round(math.log2(s12_ops/2728.0),4)
 return {"core_32var_eq_ok":var32_ok,"core_e6_dfs_nodes":nodes,"core_e6_all32_recovered":e6_rec,"stage0_static_peak_bytes":524288,"stage0_checked_ram_ok":s0_ram_ok,"stage2_p1_draws_checked":64,"stage2_p1_mismatches":p1_mism,"stage2_p1_zero_mul_ops":p1_ops,"stage12_exact_comp_log2":s12_l2,"pre_total_allowance_log2":58.00007,}
ONES = (1 << 256) - 1
M32 = 4294967295

class VM:

 def __init__(s):
  s.n = 0

 def AND(s, a, b):
  s.n += 1
  return a & b

 def OR(s, a, b):
  s.n += 1
  return a | b

 def XOR(s, a, b):
  s.n += 1
  return a ^ b

 def NOT(s, a):
  s.n += 1
  return a ^ ONES

def cell_consts(h0, e6, a2, w8, G, N, K38, F7, S0, S1, maj):
 e5 = 2217131296 & F7
 return dict(h0=h0, e6=e6, a2=a2, e7=N[0], a3=G[0], c_a1=S0(G[1]) + maj(G[1], G[0], a2) - G[2] & M32, c_e4=N[1] - G[1] - S1(N[0]) - K38[8] - w8 & M32, c_a0=S0(G[0]) - G[1] & M32, c_th=N[0] - 2 * G[0] - S1(e6) - K38[7] + S0(a2) & M32, e5_fix=e5)

def bs_level(vm, C, k, B, ca1, ce4, ca00, ca01, cth0, cth1, cw7):
 g = lambda x: x >> k & 1
 if g(C['c_a1']):
  a1k = vm.NOT(vm.XOR(B, ca1))
  nca1 = vm.OR(B, ca1)
 else:
  a1k = vm.XOR(B, ca1)
  nca1 = vm.AND(B, ca1)
 ch8 = (ONES if g(C['e6']) else 0) if g(C['e7']) else B
 x = vm.NOT(ch8) if g(C['e7']) == 0 else 0 if g(C['e6']) else ONES
 cek = g(C['c_e4'])
 if g(C['e7']):
  s0 = cek + (1 if not g(C['e6']) else 0)
  if s0 == 0:
   e4k = ce4
   nce4 = 0
  elif s0 == 1:
   e4k = vm.NOT(ce4)
   nce4 = ce4
  else:
   e4k = ce4
   nce4 = ONES
 elif cek:
  e4k = vm.NOT(vm.XOR(x, ce4))
  nce4 = vm.OR(x, ce4)
 else:
  e4k = vm.XOR(x, ce4)
  nce4 = vm.AND(x, ce4)
 a2k, a3k = (g(C['a2']), g(C['a3']))
 m4 = ONES if a3k and a2k else a1k if a3k or a2k else 0
 pq = vm.XOR(e4k, m4)
 if g(C['c_a0']):
  pq = vm.NOT(pq)
  mm = vm.OR(e4k, m4)
 else:
  mm = vm.AND(e4k, m4)
 a0k = vm.XOR(pq, ca00)
 gg = vm.AND(pq, ca00)
 n00 = vm.XOR(vm.XOR(mm, ca01), gg)
 n01 = vm.AND(mm, vm.OR(ca01, gg))
 m3 = vm.OR(a1k, a0k) if a2k else vm.AND(a1k, a0k)
 ch7 = B if g(C['e6']) else e4k
 nch = vm.NOT(ch7)
 pq = vm.XOR(m3, nch)
 if g(C['c_th']):
  pq = vm.NOT(pq)
  mm = vm.OR(m3, nch)
 else:
  mm = vm.AND(m3, nch)
 thk = vm.XOR(pq, cth0)
 gg = vm.AND(pq, cth0)
 nt0 = vm.XOR(vm.XOR(mm, cth1), gg)
 nt1 = vm.AND(mm, vm.OR(cth1, gg))
 if g(C['h0']):
  w7k = vm.XOR(thk, cw7)
  ncw = vm.AND(thk, cw7)
 else:
  w7k = vm.NOT(vm.XOR(thk, cw7))
  ncw = vm.OR(thk, cw7)
 return (nca1, nce4, n00, n01, nt0, nt1, ncw, w7k)
STK = 1015040

class Run:

 def __init__(s, wr, F7, CHK, WANT):
  s.vm = VM()
  s.wr = wr
  s.F7 = F7
  s.CHK = CHK
  s.WANT = WANT
  s.e5 = 2217131296 & F7
  s.lf = [k for k in range(10) if not F7 >> k & 1] + [11]
  s.kend = 12
  s.nl = 1 << len(s.lf)
  s.sols = []
  s.dw = 0
  s.lo_ops = 0
  s.cut = 0
  s.w0 = wr.ops
  s.lim = 1 << 60
  s.alive_tests = 0

 def fold(s, k, mask, w7k, w5, w8, w13):
  vm = s.vm
  if s.CHK >> k & 1:
   mask = vm.AND(mask, w7k) if s.WANT >> k & 1 else vm.AND(mask, vm.XOR(w7k, ONES))
  if k == 20:
   mask = vm.AND(mask, vm.XOR(w7k, w5))
  if k == 23:
   mask = vm.AND(mask, vm.XOR(vm.XOR(w7k, w8), ONES))
  if k == 24:
   mask = vm.AND(mask, vm.XOR(vm.XOR(w7k, w13), ONES))
  return mask

 def lo(s, C):
  vm = s.vm
  pl = (0, ONES, 0, 0, ONES, 0, ONES)
  mask = (1 << s.nl) - 1
  w5 = w8 = 0
  wl = []
  for k in range(s.kend):
   if s.F7 >> k & 1:
    B = ONES if s.e5 >> k & 1 else 0
   else:
    B = sum((1 << i for i in range(s.nl) if i >> s.lf.index(k) & 1))
   o = bs_level(vm, C, k, B, *pl)
   pl = tuple(o[:7])
   w7k = o[7]
   wl.append(w7k)
   if k == 5:
    w5 = w7k
   if k == 8:
    w8 = w7k
   mask = s.fold(k, mask, w7k, w5, w8, 0)
   vm.n += 1
   if mask == 0:
    return None
  return (pl, mask, 0, w5, w8, (wl, []))

 def child(s, C, k, st, b):
  pl, mask, w13, w5, w8, (wl, bl) = st
  o = bs_level(s.vm, C, k, ONES if b else 0, *pl)
  w7k = o[7]
  if k == 13:
   w13 = w7k
  mask = s.fold(k, mask, w7k, w5, w8, w13)
  s.vm.n += 1
  if mask == 0:
   return None
  return (tuple(o[:7]), mask, w13, w5, w8, (wl + [w7k], bl + [b]))

 def node(s, C, k, st):
  if len(s.sols) >= s.lim:
   return
  if s.vm.n + s.wr.ops - s.w0 > CELLCAP:
   s.cut = 1
   return
  if k == 32:
   pl, mask, w13, w5, w8, (wl, bl) = st
   for i in range(s.nl):
    if mask >> i & 1:
     e5 = s.e5 & (1 << s.kend) - 1
     for j, kk in enumerate(s.lf):
      e5 |= (i >> j & 1) << kk
     for j, b in enumerate(bl):
      e5 |= b << s.kend + j
     s.sols.append((e5, sum(((w >> i & 1) << kk for kk, w in enumerate(wl)))))
   return
  vals = (s.e5 >> k & 1,) if s.F7 >> k & 1 else (0, 1)
  ch = [(b, c) for b in vals for c in [s.child(C, k, st, b)] if c is not None]
  if k == 31:
   for b, c in ch:
    s.node(C, 32, c)
   return
  if len(ch) == 2:
   P = 8 + (1 if 14 <= k + 1 <= 24 else 0)
   c1 = ch[1][1]
   fr = list(c1[0]) + [c1[1]] + ([c1[2]] if P == 9 else [])
   base = STK + 32 * s.dw
   for i, w in enumerate(fr):
    s.wr.store256_checked(base + 32 * i, w)
   s.dw += P
   s.node(C, k + 1, ch[0][1])
   s.dw -= P
   base = STK + 32 * s.dw
   f2 = [s.wr.load256_checked(base + 32 * i) for i in range(P)]
   s.node(C, k + 1, (tuple(f2[:7]), f2[7], f2[8] if P == 9 else c1[2], c1[3], c1[4], c1[5]))
  elif len(ch) == 1:
   s.node(C, k + 1, ch[0][1])

CELLCAP=65536
def cell_run(wr, h0, e6, a2, w8, lim=1 << 60):
 C = cell_consts(h0, e6, a2, w8, G, N, K38, F7_MASK, S0, S1, maj)
 R = Run(wr, F7_MASK, _z23, _z28)
 R.lim = lim
 st = R.lo(C)
 if st is not None:
  R.node(C, R.kend, st)
 oc = R.vm.n + wr.ops - R.w0
 assert oc <= CELLCAP + 256
 return (R.sols, oc, R.cut)

def dpcnt(C,F7,CHK,WANT,E5,fixmask,fixval):
 cur={(0,1,0,1,1,0):1}
 for k in range(32):
   e7k=(C['e7']>>k)&1;e6k=(C['e6']>>k)&1;a3k=(C['a3']>>k)&1;a2k=(C['a2']>>k)&1
   c1=(C['c_a1']>>k)&1;c4=(C['c_e4']>>k)&1;c0=(C['c_a0']>>k)&1;ct=(C['c_th']>>k)&1
   bs=((E5>>k)&1,) if (F7>>k)&1 else (0,1); hs=((fixval>>k)&1,) if (fixmask>>k)&1 else (0,1)
   chk=(CHK>>k)&1; want=(WANT>>k)&1; nxt={}
   o1=a3k&a2k; o2=a3k|a2k
   for (ca1,ce4,ca0,cth,cw7,wb),n in cur.items():
    for b in bs:
      s=b+c1+ca1;a1k=s&1;n1=s>>1
      s=c4+((e6k if e7k else b)^1)+ce4;e4k=s&1;n4=s>>1
      s=e4k+c0+(o1|(a1k&o2))+ca0;a0k=s&1;n0=s>>1
      s=ct+((a2k&a1k)|(a0k&(a2k|a1k)))+((b if e6k else e4k)^1)+cth;thk=s&1;nt=s>>1
      for hk in hs:
        s=thk+(hk^1)+cw7;w=s&1
        if chk and w!=want: continue
        wbn=wb
        if k==5: wbn=(wbn&~1)|w
        elif k==8: wbn=(wbn&~2)|(w<<1)
        elif k==13: wbn=(wbn&~4)|(w<<2)
        elif k==20 and ((wbn&1)^w)!=1: continue
        elif k==23 and (((wbn>>1)&1)^w)!=0: continue
        elif k==24 and (((wbn>>2)&1)^w)!=0: continue
        key=(n1,n4,n0,nt,s>>1,wbn); nxt[key]=nxt.get(key,0)+n
   cur=nxt
   if not cur: return 0
 return sum(cur.values())

KLIVE=1000.0
def verify_counted_cells(rng,nh=10):
 CH=_z23;WN=_z28
 vis=live=sols=mx=0;ok=1;ad=sd=nd=0;al=sl=0
 n=0
 while n<nh or(live<3 and n<4*nh):
  n+=1;h=rng.u32();hv=WordRAM256();k,mk=store_var_w8_mask_for_h0(hv,h)
  ok&=int(((hv.load256_checked(VAR_W8_BASE+((k>>1)<<5))>>(128*(k&1)))&((1<<128)-1))==mk)
  for ci in range(128):
   if not(mk>>ci)&1:continue
   vi,wi=divmod(ci,4);e6,a2,_x=_z13[vi];w8=W8_T5[wi]
   C=cell_consts(h,e6,a2,w8,G,N,K38,F7_MASK,S0,S1,maj)
   vis+=1;wr=WordRAM256();S_,t,cut=cell_run(wr,h,e6,a2,w8)
   ref=solve_huang_variant(h,e6,a2,w8)
   if cut or sorted(S_)!=sorted(ref):ok=0
   mx=max(mx,t)
   if S_:live+=1;sols+=len(S_);al+=t
   else:ad+=t;nd+=1
 return {"counted_visited_cells":vis,"counted_live_cells":live,"counted_max_cell_ops":mx,"counted_sets_equal_scalar":ok,"counted_mean_dead_cell_ops":round(ad/max(nd,1),1),"counted_live_ops_per_sol":round(al/max(sols,1),3)}
def _z4(req):
 exp_id=req["experiment_id"]
 gz_ok,gz_cv1,gz_h,gz_pad,(w1,a1,e1,w2,a2,e2)=_z1(GZ_M0,_z25,_z37,38)
 core_ok=(gz_ok and gz_cv1==GZ_H and gz_h==_z9 and gz_pad==_z22 and tuple(a1[7:18])==G and tuple(a2[7:18])==_z15 and tuple(e1[11:18])==N and tuple(e2[11:18])==_z12 and [i for i in range(38)if w1[i]!=w2[i]]==[7,8,10,15,23,24])
 vm_gz=WordRAM256()
 b_gz=0x00B50618&0x3FFF
 vm_gz.store256_checked(b_gz<<5,(0x00B50618>>16)&0xFFFF)
 store_var_w8_mask_for_h0(vm_gz,GZ_H[0],_v10=(31,),_v16=(2,))
 hit_gz,gz_sols_seen,gz_tags,gz_ex=run_full_attack_bounded(vm_gz,[(0,0),GZ_PAIR],{b_gz:[1]},n_epochs=1,l_cnt=1,_v12=GZ_M0,)
 _v21=int(hit_gz is not None and hit_gz[1]==_z25 and hit_gz[2]==_z37 and hit_gz[3]==_z22 and gz_ex==1)
 s25_ok,_,_,_,_=_z1(_z33,_z32,_z29,25)
 s24_ok,_,_,_,_=_z1(_z35,_z34,_z30,24)
 v7_n,huang_sols,gz_e5_ok=_z3()
 rng0=_z16(exp_id,req["trials"][0]["seed"]if req["trials"]else 0)
 sw_n,sw_mism,sw_ops7=verify_swar7_wordram256(rng0)
 pp_ok=verify_pairpack_wordram256(rng0)
 hs_b,hs_n=verify_heapslot_clusters()
 ctl_ok=verify_control_wordram256(rng0)
 ol_ops,ol_mism,_v4,ram_b=verify_oneload16_wordram256(rng0)
 ledger=compute_exact_decimal_ledger()
 prep=verify_preprocessing_witness()
 cc=verify_counted_cells(rng0)
 all_ok=(core_ok and _v21==1 and s25_ok and s24_ok and v7_n==512 and gz_e5_ok==1 and sw_mism==0 and sw_ops7==88 and pp_ok and hs_b==0 and hs_n==15040 and ctl_ok and ol_mism==0 and _v4==0 and ol_ops==18 and ram_b==1_020_736 and prep["core_32var_eq_ok"]==1 and prep["core_e6_all32_recovered"]==1 and prep["stage0_checked_ram_ok"]==1 and prep["stage2_p1_mismatches"]==0 and prep["stage12_exact_comp_log2"]<42.0 and cc["counted_sets_equal_scalar"]==1 and cc["counted_mean_dead_cell_ops"]<=2793 and cc["counted_live_ops_per_sol"]<=KLIVE)
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t==0:
   obs={"all_checks_ok":int(all_ok),"goldzweig_t5_38r_verified":int(core_ok),"goldzweig_e2e_recon_ok":_v21,"std25_diagnostic_verified":int(s25_ok),"std24_diagnostic_verified":int(s24_ok),"v7_bases_verified":v7_n,"huang_t5_var2_sols":huang_sols,"huang_t5_e5_recovered":gz_e5_ok,"swar7_checked":sw_n,"swar7_mismatches":sw_mism,"swar7_ops_per_7lanes":sw_ops7,"heapslot_mismatches":hs_b,"oneload16_probe_ops":ol_ops,"oneload16_mismatches":ol_mism,"pair_recovery_mismatches":_v4,"f23_exact_ops":ledger["f23_exact_ops"],}
   out.append(TD(t,obs))
  elif t==1:
   obs={k:(ram_b if k=="peak_ram_bytes" else v)for k,v in ledger.items()if k!="f23_exact_ops"}
   out.append(TD(t,obs))
  elif 2<=t<=5:
   rng=_z16(f"{exp_id}:e2e:{t}",seed)
   e2e_ok,e2e_bad,_v18,_v0=0,0,0,0
   seen_c16=set()
   a14_t,a15_t,_=CLUSTER6_TOP_PAIRS[(t-2)%len(CLUSTER6_TOP_PAIRS)]
   m0_prefix=[rng.u32()for _ in range(15)]
   for cnt in range(32):
    m0=tuple(m0_prefix+[cnt])
    _v18+=1
    _,_,_,Q=_z14(FIPS_IV,m0,38)
    for e6,a2,w10 in _z13:
     for w8 in W8_T5:
      sols=solve_huang_variant(Q[0],e6,a2,w8,limit=8)
      if not sols:
       continue
      for e5,w7 in sols:
       _v0+=1
       m1,m1p,c16=reconstruct_m1_pair(Q,e5,w7,e6,a2,w8,w10,a14_t,a15_t)
       seen_c16.add(c16)
       wa,aa,ea,_=_z14(Q,m1,38)
       wb,ab,eb,_=_z14(Q,m1p,38)
       ok=(tuple(aa[7:18])==G and tuple(ab[7:18])==_z15 and tuple(ea[11:18])==N and tuple(eb[11:18])==_z12 and wa[16]==wb[16]and [i for i in range(16)if wa[i]!=wb[i]]==[7,8,10,15])
       if ok:
        e2e_ok+=1
       else:
        e2e_bad+=1
       if _v0>=8:
        break
      if _v0>=8:
       break
     if _v0>=8:
      break
    if _v0>=8:
     break
   obs={"e2e_blocks_tried":_v18,"e2e_sols_reconstructed":_v0,"e2e_unique_c16":len(seen_c16),"e2e_core_step16_ok":e2e_ok,"e2e_mismatches":e2e_bad,}
   out.append(TD(t,obs))
  elif t==6:
   out.append(TD(t,{**prep,**cc}))
  elif t==7:
   gz_c16s=[]
   base_c=GZ_M0[15]&~3
   for off in range(4):
    _,_,_,Q=_z14(FIPS_IV,tuple(list(GZ_M0[:15])+[(base_c+off)&F]),38)
    for e6,a2,_ in _z13:
     for w8 in W8_T5:
      for e5,_ in solve_huang_variant(Q[0],e6,a2,w8):
       gz_c16s.append(_z26(Q,e5,e6,a2,w8))
   gz_same=sum(1 for x in gz_c16s if x==0x00B50618)
   rng7=_z16(f"{exp_id}:h5gz",seed)
   kh=sum(1 for _ in range(32)for s7 in(rng7.u32(),)for x in gz_c16s if x!=0x00B50618 and(((x^s7)*0x9E3779B1)&F)<253670)
   obs={"gz_4blk_total_sols":len(gz_c16s),"gz_4blk_unique_c16":len(set(gz_c16s)),"gz_4blk_collision_key_hits":gz_same,"gz_4blk_extra_same_key":gz_same-1,"gz_4blk_k253k_probes":32,"gz_4blk_k253k_extra_rate":round(kh/32.0,5),}
   out.append(TD(t,obs))
  elif 8<=t<=10:
   rngh=_z16(f"{exp_id}:h5ep:{t}",seed)
   ts,tu,se,kh,pr=0,0,0,0,0
   for _ in range(2):
    pref=[rngh.u32()for _ in range(15)]
    c16s=[]
    for cnt in range(5):
     _,_,_,Q=_z14(FIPS_IV,tuple(pref+[cnt]),38)
     for e6,a2,_ in _z13:
      for w8 in W8_T5:
       for e5,_ in solve_huang_variant(Q[0],e6,a2,w8):
        c16s.append(_z26(Q,e5,e6,a2,w8))
    ts+=len(c16s)
    tu+=len(set(c16s))
    if c16s:
     u0,rest=c16s[0],c16s[1:]
     se+=sum(1 for x in rest if x==u0)
     for _ in range(64):
      sl=rngh.u32()
      pr+=1
      kh+=sum(1 for x in rest if(((x^sl)*0x9E3779B1)&F)<253670)
   obs={"h5_epochs_swept":2,"h5_total_sols":ts,"h5_unique_c16":tu,"h5_extra_same_key":se,"h5_k253k_probes":pr,"h5_emp_extra_per_epoch":round(kh/pr,5)if pr else 0.0,}
   out.append(TD(t,obs))
  else:
   out.append(TD(t))
 return out
def _z2(req):
 exp_id=req["experiment_id"]
 dyn_a14=dynamic_dfs_a14(limit=8)
 _v38=dynamic_dfs_a15(GZ_PAIR[0])
 _v32=int(any(a15==GZ_PAIR[1]for a15,_ in _v38))
 c0_a14=CLUSTER6_TOP_PAIRS[0][0]
 dyn_pairs=[(c0_a14,a15,de16)for a15,de16 in dynamic_dfs_a15(c0_a14,limit=3)]
 _,_,_,_v36=build_oneload16_streaming(dyn_pairs[:2]+[(GZ_PAIR[0],GZ_PAIR[1],verify_pair_equations(GZ_PAIR[0],GZ_PAIR[1])[1])],heap_cap=4,m_keep=16,n_cond_p1=8,)
 gz_ok,gz_de16=verify_pair_equations(GZ_PAIR[0],GZ_PAIR[1])
 gz_kpi=scan_kpi_gf2(GZ_PAIR[0],GZ_PAIR[1],gz_de16)
 _v31=int(any(e["c16"]==0x00B50618 for e in gz_kpi))
 _v19=int(gz_ok)
 cstr=[]
 _v11=[]
 _v9=0
 for a14,a15,_v42 in CLUSTER6_TOP_PAIRS:
  ok,de16=verify_pair_equations(a14,a15)
  if not ok:
   _v19=0
   continue
  ents=scan_kpi_gf2(a14,a15,de16)
  by_c16={e["c16"]:e for e in ents}
  grp=[]
  for c16 in _v42:
   if c16 in by_c16:
    grp.append(by_c16[c16])
    _v9+=1
  cstr.append(grp)
  f23=[e for e in ents if((e["e16"]^e["e15"])&(1<<23))==0]
  step=max(1,len(f23)//8)
  _v11.extend(f23[::step][:8])
 chk_rng=_z16(f"{exp_id}:majchk",req["trials"][0]["seed"]if req["trials"]else 0)
 _v22=0
 _v1=cstr[0][0]
 mm0,mv0=_v1["mm"],_v1["mv"]
 for a17 in chk_rng.u32_block(4096):
  ex=(maj(a17,_v1["a16p"],_v1["a15p"])==maj(a17,_v1["a16"],_v1["a15"]))
  if ex!=((a17&mm0)==mv0):
   _v22+=1
 vm=WordRAM256()
 inserted,probe_ok,probe_mism=0,0,0
 _v17=[e for grp in cstr for e in grp]
 for e in _v17:
  c16=e["c16"]
  t16=(c16>>16)&0xFFFF
  if t16==0:
   continue
  b=c16&0x3FFF
  addr=b<<5
  cur=vm.load256_checked(addr)
  s=next((i for i in range(16) if(cur>>(16*i))&0xFFFF==0),16)
  if s<16:
   vm.store256_checked(addr,cur|(t16<<(16*s)))
   inserted+=1
 for e in _v17:
  c16=e["c16"]
  t16=(c16>>16)&0xFFFF
  if t16==0:
   continue
  w=vm.load256_checked((c16&0x3FFF)<<5)
  if any(((w>>(16*s))&0xFFFF)==t16 for s in range(16)):
   probe_ok+=1
  else:
   probe_mism+=1
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=_z16(f"{exp_id}:p2:{t}",seed)
   n_cond=512
   cl_means=[]
   tot_hits=0
   for grp in cstr:
    qs=[]
    for ent in grp:
     qh,h,_=_z5(ent,rng,n_cond)
     qs.append(qh)
     tot_hits+=h
    cl_means.append(sum(qs)/len(qs))
   _v41=sum(cl_means)/len(cl_means)
   unr_qs=[_z5(ent,rng,128)[0]for ent in _v11]
   unr_mean=sum(unr_qs)/len(unr_qs)
   obs={"dyn_a14_found":len(dyn_a14),"dyn_a15_gz_found":_v32,"streaming_build_kept":_v36,"top_pairs_verified":_v19,"gz_kpi_exact_count":len(gz_kpi),"gz_c16_recovered":_v31,"strat78_verified_in_kpi":_v9,"maj_bijection_mism":_v22,"oneload16_probe_ok":probe_ok,"oneload16_probe_mism":probe_mism,"pubseed_cond_draws":len(_v17)*n_cond,"pubseed_d18_hits":tot_hits,"strat78_q18_rate":round(_v41,8),"min_cluster6_q18_rate":round(min(cl_means),8),"max_cluster6_q18_rate":round(max(cl_means),8),"unranked_f23_q18_rate":round(unr_mean,8),}
   out.append(TD(t,obs))
  else:
   out.append(TD(t))
 return out
def _z6(req):
 exp_id=req["experiment_id"]
 _v40=(_z19-_z20)&F
 cnt8_ok=int(all(((s0((w-4)&F)-s0(w))&F)==_v40 for w in W8_T5))
 tau_t1_t2_ok=int(((s0(_v14)-s0((_v14+_z17)&F))&F)==TAU_T1 and((s0(_v34)-s0((_v34+_z17)&F))&F)==TAU_T2 and((s1((_v33+_z19)&F)-s1(_v33))&F)==TAU_T2 and((s1((_v13+_z19)&F)-s1(_v13))&F)==TAU_T1)
 e14,w14,e15,w15=_z0(0x5BDE5962,0x9B3A6D8A)
 r14_17_mism=0
 if(e14,w14,e15,w15)!=(0xE7FFB847,0x57D7F6A3,0xB4531C01,0xC0FBD03B):
  r14_17_mism+=1
 if((s1((w15+4)&F)-s1(w15))&F)!=((-_z17)&F):
  r14_17_mism+=1
 if((s0((w15+4)&F)-s0(w15))&F)!=A_DIFF:
  r14_17_mism+=1
 _v6=[]
 pair_list=[(GZ_PAIR[0],GZ_PAIR[1],(0x00B50618,))]+list(CLUSTER6_TOP_PAIRS)
 for a14,a15,c16_list in pair_list:
  ok,de16=verify_pair_equations(a14,a15)
  if not ok:
   continue
  by_c16={e["c16"]:e for e in scan_kpi_gf2(a14,a15,de16)}
  for c16 in c16_list:
   ent=by_c16.get(c16)
   if ent is not None:
    _v6.append(ent)
 p_r25_gz32=3293184.0/4294967296.0
 p_r26=637534208.0/4294967296.0
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=_z16(f"{exp_id}:smc:{t}",seed)
   d19_pool=[]
   for idx_e in range(len(_v6)):
    ent=_v6[(idx_e+t*7)%len(_v6)]
    _,_,st=_z5(ent,rng,1536,_v5=1)
    d19_pool.extend(st)
    if len(d19_pool)>=24:
     break
   if not d19_pool:
    for ent in _v6:
     _,_,st=_z5(ent,rng,4096,_v5=2)
     d19_pool.extend(st)
     if len(d19_pool)>=8:
      break
   n19,n20,n21,n22=4096,32768,12288,4096
   s19=[]
   u19=rng.u32_block(n19*4)
   plen=len(d19_pool)
   for i in range(n19):
    e15_s,e15p_s,e16_s,e16p_s,e17_s,e17p_s,a16p_s,a16_s=d19_pool[u19[4*i]%plen]
    a18,a17,e18=u19[4*i+1],u19[4*i+2],u19[4*i+3]
    if maj(a18,a17,a16p_s)!=maj(a18,a17,a16_s):
     continue
    if((e15p_s-e15_s+ch(e18,e17p_s,e16p_s)-ch(e18,e17_s,e16_s))&F)==0:
     s19.append((e18,e16_s,e16p_s,e17_s,e17p_s))
   q19_hat=len(s19)/n19
   s20u=[]
   if s19:
    u20=rng.u32_block(n20)
    l19=len(s19)
    for i in range(n20):
     e18,e16_s,e16p_s,e17_s,e17p_s=s19[i%l19]
     e19=u20[i]
     e19p=(e19+A_DIFF)&F
     dt=(e16p_s-e16_s+S1(e19p)-S1(e19)+ch(e19p,e18,e17p_s)-ch(e19,e18,e17_s))&F
     if dt==0:
      s20u.append((e18,e19,e19p,(e17p_s-e17_s)&F))
   s21=[]
   if s20u:
    u21=rng.u32_block(n21)
    l20=len(s20u)
    for i in range(n21):
     e18,e19,e19p,de17_s=s20u[i%l20]
     e20=u21[i]
     e20p=(e20+4)&F
     dt=(de17_s+S1(e20p)-S1(e20)+ch(e20p,e19p,e18)-ch(e20,e19,e18))&F
     if dt==0:
      s21.append((e19,e19p,e20,e20p))
   h22=0
   if s21:
    u22=rng.u32_block(n22*2)
    l21=len(s21)
    for i in range(n22):
     e19,e19p,e20,e20p=s21[i%l21]
     e21=u22[2*i]
     if ch(e21,e20p,e19p)==ch(e21,e20,e19):
      e22=u22[2*i+1]
      if ch(e22,e21,e20p)==ch(e22,e21,e20):
       h22+=1
   q20_23=(len(s20u)/n20)*(len(s21)/n21)*(h22/n22)if(s20u and s21 and h22)else 0.0
   qtail_gz32=q20_23*p_r25_gz32*p_r26
   _v45=round(math.log2(qtail_gz32),4)if qtail_gz32>0.0 else -99.0
   n_rw,_v24,pass_min=2048,0,0
   urw=rng.u32_block(n_rw*2)
   for i in range(n_rw):
    w15_r,w24_r=urw[2*i],urw[2*i+1]
    r17=((s1((w15_r+4)&F)-s1(w15_r))&F)==((-_z17)&F)
    r26=((s1((w24_r-4)&F)-s1(w24_r))&F)==((-_z17)&F)
    r30=((s0((w15_r+4)&F)-s0(w15_r))&F)==A_DIFF
    if r17 and r26 and r30:
     _v24+=1
     if(w15_r&0x0C)==0 and(w24_r&0x04)!=0:
      pass_min+=1
   obs={"cnt8_ok":cnt8_ok,"tau_t1_t2_ok":tau_t1_t2_ok,"t5_r14_17_mismatches":r14_17_mism,"d19_pool_size":plen,"smc_q19_hits":len(s19),"smc_q19_rate":round(q19_hat,6),"smc_s20_union_hits":len(s20u),"smc_s21_hits":len(s21),"smc_s22_23_hits":h22,"smc_qtail_gz32_log2":_v45,"row17_26_30_union_hits":_v24,"row17_26_30_mincarry_hits":pass_min,}
   out.append(TD(t,obs))
  else:
   out.append(TD(t))
 return out
def main():
 if len(sys.argv)>1 and sys.argv[1]=="--self-test":
  r1=_z4({"experiment_id":"gz38-table5-4u-verify","trials":[{"trial":i,"seed":100+i}for i in range(11)]})
  r2=_z2({"experiment_id":"gz38-table5-4u-upper-q18","trials":[{"trial":i,"seed":200+i}for i in range(8)]})
  r3=_z6({"experiment_id":"gz38-table5-4u-tail","trials":[{"trial":i,"seed":300+i}for i in range(8)]})
  sys.stdout.write(json.dumps({"verify":r1,"upper_q18":r2,"tail":r3},separators=(",",":"))+"\n")
  return 0
 req=json.loads(sys.stdin.read())
 eid=req["experiment_id"]
 if eid=="gz38-table5-4u-verify":
  tr=_z4(req)
 elif eid=="gz38-table5-4u-upper-q18":
  tr=_z2(req)
 elif eid=="gz38-table5-4u-tail":
  tr=_z6(req)
 else:
  raise ValueError(f"unknown experiment_id: {eid}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"))+"\n")
 return 0
if __name__=="__main__":
 raise SystemExit(main())
