"""Organizer evidence for sha256-r38-exploratory, Goldzweig Table 5 (OneLoad16-u16p12, 1,075,456 B RAM, 92.002 ops/sol, pre=2^50.48)."""
import hashlib,json,math,struct,sys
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
W10_T1_EX,W10_T2_EX=0x8E7ED88F,0x0E7EB888
W23_T1_EX,W23_T2_EX=0x84F60A14,0x16420B4B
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
 return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):
 return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):
 return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):
 return rotr(x,17)^rotr(x,19)^(x>>10)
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
 sols:list[tuple[int,int]]=[]
 def dfs(k,e5_acc,ca1,ce4,ca0,cth,cw7,w7_acc):
  if limit and len(sols)>=limit:
   return
  if k==32:
   if(((w7_acc>>20)^(w7_acc>>5))&1)==1 and(((w7_acc>>23)^(w7_acc>>8))&1)==0 and(((w7_acc>>24)^(w7_acc>>13))&1)==0:
    sols.append((e5_acc,w7_acc))
   return
  vals=((e5_fix>>k)&1,)if((F7_MASK>>k)&1)else(0,1)
  e7k,e6k,a3k,a2k=(e7>>k)&1,(e6>>k)&1,(a3>>k)&1,(a2>>k)&1
  ca1k,ce4k,ca0k,cthk,h0k=(c_a1>>k)&1,(c_e4>>k)&1,(c_a0>>k)&1,(c_th>>k)&1,(h0>>k)&1
  chk_v7=((_z23>>k)&1)!=0
  want_v7=(_z28>>k)&1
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
   sw7=thk+(h0k^1)+cw7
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
VAR_W8_BASE=944_128
def k12_index(h0):
 return((h0>>17)&0x7F)|(((h0>>25)&0x1F)<<7)
def store_var_w8_mask_for_h0(vm,h0_sample,var_indices=None,w8_indices=None):
 k12=k12_index(h0_sample)
 vis=range(len(_z13))if var_indices is None else var_indices
 wis=range(len(W8_T5))if w8_indices is None else w8_indices
 mask=0
 for vi in vis:
  e6,a2,_=_z13[vi]
  for wi in wis:
   if solve_huang_variant(h0_sample,e6,a2,W8_T5[wi],limit=1):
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
 found_gz_e5=int(any(e5==0x8426BD20 and w7==0x06D5CF5D for e5,w7 in sols))
 return len(bases),len(sols),found_gz_e5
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
 def splat7_machine(c):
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
  _o=vm.ops;_v=splat7_machine(_c)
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
 LIT=82;B_MAX_B=4095;R_BLK=B_MAX_B*LIT+64*14215;CAPV=1<<200
 for h in(rng.u32(),):
  k0,m=store_var_w8_mask_for_h0(v,h,range(1),range(4));o=v.ops
  k=v.op_or(v.op_and(v.op_shr(h,17),127),v.op_shl(v.op_and(v.op_shr(h,25),31),7))
  w=v.load256_checked(v.op_add(v.op_shl(v.op_shr(k,1),5),VAR_W8_BASE))
  x=v.op_and(v.op_shr(w,v.op_shl(v.op_and(k,1),7)),(1<<128)-1);b=v.ops-o;o=v.ops
  t=v.op_add(1<<99,R_BLK);u=v.op_sub(CAPV,t);sg=v.op_shr(u,255);v.op_branch(sg);hb=v.ops-o;o=v.ops
  n=0
  for _ in range(3):
   n7=v.op_add(n,7);u=v.op_sub(B_MAX_B,n7);sg=v.op_shr(u,255);v.op_branch(sg);v.op_branch(1);n=n7
  pb=v.ops-o;o=v.ops
  cc=v.op_add(v.op_add(v.op_shl(n,6),v.op_shl(n,4)),v.op_shl(n,1));v.op_add(1<<99,cc);assert cc==n*LIT;pc=v.ops-o;o=v.ops
  for _ in range(7):v.op_branch(0);v.op_branch(0)
  pl=v.ops-o;o=v.ops;y=1<<127
  for t in(64,32,16,8,4,2,1):
   if v.op_and(y,(1<<t)-1)==0:y=v.op_shr(y,t)
  v.op_and(x,v.op_sub(x,1))
  for _ in(0,1,2):v.load256_checked(VAR_W8_BASE)
  r&=int(k==k0==k12_index(h)and x==m and b==14 and hb==4 and pb==15 and pc==6 and pl==14 and v.ops-o==19)
 return r
def verify_pairpack_wordram256(rng):
 O=0x43429240;R=((0,1,1),(1,5,1),(2,9,3),(5,13,3),(8,17,4),(12,22,2),(14,26,6));A=dynamic_dfs_a14(1<<30);v=WordRAM256();en=lambda a:sum(((a^O)>>p&(1<<n)-1)<<j for j,p,n in R)
 def dc(c):
  x=O
  for j,p,n in R:t=v.op_and(v.op_shr(c,j)if j else c,(1<<n)-1);x=v.op_xor(x,v.op_shl(t,p)if p else t)
  for j,q in((14,7),(12,4),(8,16),(2,8)):x=v.op_xor(x,v.op_shl(v.op_and(v.op_shr(c,j),1),q))
  return x
 T=[dc(c)for c in range(1024)];U=[dc(c<<10)^O for c in range(1024)];ok=len(A)==262144 and all(T[(c:=en(a))&1023]^U[c>>10]==a for a in A)and all(dc(c)==T[c&1023]^U[c>>10]for c in range(0,1<<20,4093));m=0;g=sum((en(A[i])|(i*2654435761&F)<<20)<<52*i for i in range(1,4096))
 for k in range(832):v.store256_checked(917504+32*k,g>>256*k&M256)
 for i in range(1,4096):
  o=v.ops;b=v.op_add(v.op_add(v.op_shl(i,5),v.op_shl(i,4)),v.op_shl(i,2));d=v.op_add(v.op_shl(v.op_shr(b,8),5),917504);s=v.op_and(b,255)
  f=v.op_and(v.op_or(v.op_shr(v.load256_checked(d),s),v.op_shl(v.load256_checked(v.op_add(d,32)),v.op_sub(256,s))),(1<<52)-1);x=dc(v.op_and(f,0xFFFFF));m=max(m,v.ops-o+1);ok=ok and(x,v.op_shr(f,20))==(A[i],i*2654435761&F)
 return int(ok and m<=64)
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
 regions=((0,524_288),(524_288,393_216),(917504,26_624),(944_128,65_536),(1_009_664,2_048),(1_011_712,1_024),(1_012_736,256),(1_012_992,2_048),(1_015_040,4_096),(1_019_136,1_024),(1_020_160,55_296),)
 pos=0
 for idx_r,(base,sz)in enumerate(regions):
  assert base==pos and(base&31)==0 and(sz&31)==0
  if base>=524_288:
   vm.store256_checked(base,0xA500+idx_r)
   vm.store256_checked(base+sz-32,0x5A00+idx_r)
   assert vm.load256_checked(base)==0xA500+idx_r and vm.load256_checked(base+sz-32)==0x5A00+idx_r
  pos+=sz
 ram_total=pos
 assert ram_total==1_075_456
 planted:list[int]=[0x00B50618]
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
 def probe_oneload16(c16):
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
  z=probe_oneload16(k)
  probe_ops=vm.ops-op0
  if z==0:
   mism+=1
 tested_rand=0
 while tested_rand<512:
  q=rng.u32()
  t=(q>>16)&0xFFFF
  if t==0:
   continue
  z=probe_oneload16(q)
  b=q&0x3FFF
  w_ref=vm.mem.get(b<<5,0)
  ref_hit=any(((w_ref>>(16*s))&0xFFFF)==t for s in range(16))
  if(z!=0)!=ref_hit:
   mism+=1
  tested_rand+=1
 pair_mism=0
 e14,w14,e15,w15=_z0(0x5BDE5962,0x9B3A6D8A)
 if e14!=0xE7FFB847 or w14!=0x57D7F6A3 or e15!=0xB4531C01 or w15!=0xC0FBD03B:
  pair_mism+=1
 if((0x00B50618+s1(w14))&F)!=0x06453B04:
  pair_mism+=1
 return probe_ops,mism,pair_mism,ram_total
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
 found:list[int]=[]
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
    if(S1((v+c_e14)&F)&y_s1)==s1_y:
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
 out:list[tuple[int,int]]=[]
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
 out:list[tuple[int,int,int]]=[]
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
def _z27(eqs:list[tuple[int,int]]):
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
def scan_kpi_gf2(a14,a15,de16,max_entries=0,only_f77=True):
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
 seen:set[tuple[int,int]]=set()
 out:list[dict]=[]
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
     eqs:list[tuple[int,int]]=[]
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
         if max_entries and len(out)>=max_entries:
          return out
 return out
def _z5(ent,rng,n_cond,harvest_cap=0):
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
   if harvest_cap and len(states)<harvest_cap:
    states.append((e15,e15p,e16,e16p,e17,e17p,a16p,a16))
 return pmaj*(hits/n_cond),hits,states
P1_SEED_CONST=0x13572468AAAA5555
def _z7(state):
 state=(state+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=state
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return state,(z^(z>>31))&F
def build_oneload16_streaming(pair_stream,heap_cap=4095,m_keep=78,n_cond_p1=16):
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
 heap:list[tuple[float,int,int,int,int]]=[]
 for pidx,(a14,a15,de16)in enumerate(pair_stream):
  ents=[e for e in scan_kpi_gf2(a14,a15,de16,max_entries=0)if e["alive_maj"]]
  if not ents:
   continue
  sc=sorted((det_q18(e,pidx,ki,n_cond_p1)for ki,e in enumerate(ents)),reverse=True)
  pair_score=sum(sc[:m_keep])
  item=(pair_score,pidx,a14,a15,de16)
  if len(heap)<heap_cap:
   heapq.heappush(heap,item)
  elif pair_score>heap[0][0]:
   heapq.heapreplace(heap,item)
 winners=sorted(heap,key=lambda x:-x[0])
 vm=WordRAM256()
 pairs:list[tuple[int,int]]=[(0,0)]+[(a14,a15)for _,_,a14,a15,_ in winners]
 cold_pids:dict[int,list[int]]={}
 kept=0
 bands=((3.0e-4,1.0),(1.7e-4,3.0e-4),(-1.0,1.7e-4))
 for lo_q,hi_q in bands:
  for pid,(_,pidx_w,a14,a15,de16)in enumerate(winners,start=1):
   ents=[e for e in scan_kpi_gf2(a14,a15,de16,max_entries=0)if e["alive_maj"]]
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
def run_full_attack_bounded(vm:WordRAM256,pairs:list[tuple[int,int]],cold_pids:dict[int,list[int]],n_epochs:int=1,l_cnt:int=1,b_max:int=4096,c_max:int=64,w_cap_ops:int=10**9,rng:_z16|None=None,forced_m0=None,):
 w_ops,st,th,eh=0,0,0,0
 LIT=82;b_max7=(b_max//7)*7;R_BLK=b_max7*LIT+c_max*14215
 a12,a13,ap13=G[9],G[10],_z15[10]
 e12,e13,ep13=N[5],N[6],_z12[6]
 for _ in range(n_epochs):
  m0_base=list(forced_m0)if forced_m0 is not None else [rng.u32()for _ in range(16)]
  if w_ops+812>w_cap_ops:
   return None,st,th,eh
  w_ops+=812
  for cnt in range(l_cnt):
   m0=tuple(m0_base)if forced_m0 is not None else tuple(m0_base[:15]+[cnt])
   if w_ops+1918>w_cap_ops:
    return None,st,th,eh
   w_ops+=1918
   _,_,_,Q=_z14(FIPS_IV,m0,38)
   k12=k12_index(Q[0])
   word_m=vm.load256_checked(VAR_W8_BASE+((k12>>1)<<5))
   mask128=(word_m>>(128 if(k12&1)else 0))&((1<<128)-1)
   sb,cb=0,0
   mb=mask128
   if w_ops+R_BLK>w_cap_ops:
    return None,st,th,eh
   while mb:
    bit=(mb&-mb).bit_length()-1
    mb&=mb-1
    e6,a2,w10=_z13[bit>>2]
    w8=W8_T5[bit&3]
    sols=solve_huang_variant(Q[0],e6,a2,w8,limit=max(1,min(b_max7-sb,4096)))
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
      if w_ops+575>w_cap_ops:
       return None,st,th,eh
      w_ops+=575
      if((a16p-a16)&F)!=4:
       continue
      t1_17=(e13+S1(e16)+ch(e16,e15,e14)+K38[17])&F
      t1_17p=(ep13+S1(e16p)+ch(e16p,e15p,e14p)+K38[17])&F
      t2_17=(S0(a16)+maj(a16,a15,a14))&F
      t2_17p=(S0(a16p)+maj(a16p,a15p,a14))&F
      if((t1_17p+t2_17p-t1_17-t2_17)&F)!=0:
       continue
      eh+=1
      if w_ops+2728>w_cap_ops:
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
      if w_ops+4*2728>w_cap_ops:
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
 MU_REQ=Decimal("0.58153")
 CAP=Decimal(10002)/Decimal(10000)
 ln2=Decimal(2).ln()
 PRE_LOG2=Decimal("50.48")
 PRE=(PRE_LOG2*ln2).exp()
 assert PRE>=Decimal(2)**Decimal("50.46")+Decimal(2**43+2**42)
 MEM_BYTES=1_075_456
 MEM_LOG2_CLAIM=Decimal("20.0366")
 K_CONS=Decimal(253670)
 Q18_CONS=Decimal("1.80e-4")
 Q18_ENTRY_LCB=Decimal("1.93647029e-4")
 Q18_MEAN=Decimal("1.96139018e-4")
 Q18_UNSORT=Decimal("9.84081546e-5")
 Q19_LCB=Decimal("0.01536831")
 Q19_MEAN=Decimal("0.01551485")
 QT_GZ32_LCB=Decimal("2.74000000e-11")
 QT_GZ32_MEAN=Decimal("2.74645420e-11")
 QT_T1_LCB=Decimal("2.65614003e-11")
 def S(ops_str:str,K:Decimal,q18:Decimal,q19:Decimal,qt:Decimal,pre:Decimal=PRE,mem_claim:Decimal=MEM_LOG2_CLAIM,fp_steps:int=8,true_comp:Decimal=Decimal(1),mu:Decimal=MU_REQ,)->tuple[float,float]:
  mr=K/Decimal(2**32)
  fp_comp=(Decimal(16)/Decimal(65536))*(Decimal(fp_steps)/Decimal(38))
  tr_comp=mr*true_comp+mr*q18*Decimal(4)
  cps=Decimal(ops_str)/C38+fp_comp+tr_comp
  p_hit=mr*q18*q19*qt
  t_tot=(mu/p_hit)*cps*CAP+pre
  tot_log2=t_tot.ln()/ln2
  time_ceil=tot_log2.quantize(Decimal("0.00001"),rounding=ROUND_CEILING)
  pen=max(Decimal("0"),mem_claim-Decimal("20.0"))
  return float(time_ceil),float(time_ceil+pen)
 p_t,p_s=S("92.00192308",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 f38_t,f38_s=S("125.0",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 s4_t,s4_s=S("135.0",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 s1_t,s1_s=S("160.0",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 t1_t,t1_s=S("92.00192308",K_CONS,Q18_CONS,Q19_LCB,QT_T1_LCB)
 elcb_t,elcb_s=S("92.00192308",K_CONS,Q18_ENTRY_LCB,Q19_LCB,QT_GZ32_LCB)
 mean_t,mean_s=S("92.00192308",K_CONS,Q18_MEAN,Q19_MEAN,QT_GZ32_MEAN)
 k240_t,k240_s=S("92.00192308",Decimal(240000),Q18_CONS,Q19_LCB,QT_GZ32_LCB)
 pre60_t,pre60_s=S("92.00192308",K_CONS,Q18_CONS,Q19_LCB,QT_GZ32_LCB,pre=Decimal(2**60))
 noenr_t,noenr_s=S("92.00192308",K_CONS,Q18_UNSORT,Q19_LCB,QT_GZ32_LCB)
 opt_t,opt_s=S("72.0",Decimal(254000),Q18_ENTRY_LCB,Q19_LCB,QT_GZ32_LCB,pre=(Decimal("56.95")*ln2).exp(),mem_claim=Decimal("20.0"),fp_steps=2,true_comp=Decimal(4)/Decimal(38),mu=Decimal("0.55"),)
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
 skel_ok=int(((s1((_z25[15]+4)&F)-s1(_z25[15])+_z17)&F)==0 and((s0((_z25[7]+_z20)&F)-s0(_z25[7])+4)&F)==0 and((s0((W8_T5[0]-4)&F)-s0(W8_T5[0])+_z20+A_DIFF)&F)==0 and((s1((W23_T1_EX-A_DIFF)&F)-s1(W23_T1_EX)+s0((W10_T1_EX+_z17)&F)-s0(W10_T1_EX))&F)==0 and((s0((_z25[15]+4)&F)-s0(_z25[15])-A_DIFF)&F)==0)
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
 A={t:G[t-3]for t in range(3,14)}
 AP={t:_z15[t-3]for t in range(3,14)}
 E={t:N[t-7]for t in range(7,14)}
 EP={t:_z12[t-7]for t in range(7,14)}
 W={11:CORE_W11_13[0],12:CORE_W11_13[1],13:CORE_W11_13[2]}
 wb,nxt={},1
 def alloc(nm):
  nonlocal nxt
  wb[nm]=nxt;nxt+=32
 for t in range(3,14):alloc(f"A{t}")
 for t in range(7,14):alloc(f"AP{t}")
 for t in range(7,14):alloc(f"E{t}")
 for t in range(7,14):alloc(f"EP{t}")
 for t in range(11,14):alloc(f"W{t}")
 for t in range(3,7):wb[f"AP{t}"]=wb[f"A{t}"]
 for t in range(7,14):
  alloc(f"S0A{t}");alloc(f"MA{t}");alloc(f"S0AP{t}");alloc(f"MAP{t}")
 for t in range(9,14):
  alloc(f"S1E{t}");alloc(f"CE{t}");alloc(f"S1EP{t}");alloc(f"CEP{t}")
 nvars=nxt-1
 cnf=[]
 for t in range(7,14):
  for pfx,sfx in(("A",f"A{t}"),("AP",f"AP{t}")):
   ba,ba1,ba2=wb[f"{pfx}{t}"],wb[f"{pfx}{t-1}"],wb[f"{pfx}{t-2}"]
   bs0,bm=wb[f"S0{sfx}"],wb[f"M{sfx}"]
   for k in range(32):
    o,x,y,z=bs0+k,ba+((k+2)&31),ba+((k+13)&31),ba+((k+22)&31)
    cnf.extend([(-o,x,y,z),(-o,-x,-y,z),(-o,-x,y,-z),(-o,x,-y,-z),(o,-x,y,z),(o,x,-y,z),(o,x,y,-z),(o,-x,-y,-z)])
    o,x,y,z=bm+k,ba+k,ba1+k,ba2+k
    cnf.extend([(-o,x,y),(-o,x,z),(-o,y,z),(o,-x,-y),(o,-x,-z),(o,-y,-z)])
 for t in range(9,14):
  for pfx,sfx in(("E",f"E{t}"),("EP",f"EP{t}")):
   be,be1,be2=wb[f"{pfx}{t}"],wb[f"{pfx}{t-1}"],wb[f"{pfx}{t-2}"]
   bs1,bc=wb[f"S1{sfx}"],wb[f"C{sfx}"]
   for k in range(32):
    o,x,y,z=bs1+k,be+((k+6)&31),be+((k+11)&31),be+((k+25)&31)
    cnf.extend([(-o,x,y,z),(-o,-x,-y,z),(-o,-x,y,-z),(-o,x,-y,-z),(o,-x,y,z),(o,x,-y,z),(o,x,y,-z),(o,-x,-y,-z)])
    o,x,y,z=bc+k,be+k,be1+k,be2+k
    cnf.extend([(-o,x,z),(-o,-x,y),(o,x,-z),(o,-x,-y),(-o,y,z),(o,-y,-z)])
 meq=[([wb["AP7"]],0,[wb["A7"]],_z20),([wb["EP7"]],0,[wb["E7"]],_z20)]
 for t in range(8,14):
  meq.append(([wb[f"A{t}"],wb[f"A{t-4}"]],0,[wb[f"E{t}"],wb[f"S0A{t-1}"],wb[f"MA{t-1}"]],0))
  meq.append(([wb[f"AP{t}"],wb[f"AP{t-4}"]],0,[wb[f"EP{t}"],wb[f"S0AP{t-1}"],wb[f"MAP{t-1}"]],0))
 for t in range(11,14):
  meq.append(([wb[f"E{t}"]],0,[wb[f"A{t-4}"],wb[f"E{t-4}"],wb[f"S1E{t-1}"],wb[f"CE{t-1}"],wb[f"W{t}"]],K38[t]))
  meq.append(([wb[f"EP{t}"]],0,[wb[f"AP{t-4}"],wb[f"EP{t-4}"],wb[f"S1EP{t-1}"],wb[f"CEP{t-1}"],wb[f"W{t}"]],K38[t]))
 meq.append(([wb["EP10"],wb["S1E9"],wb["CE9"]],0,[wb["E10"],wb["S1EP9"],wb["CEP9"]],_z17))
 meq.append(([wb["EP10"],wb["S1EP13"],wb["CEP13"],wb["S0AP13"],wb["MAP13"]],0,[wb["E10"],wb["S1E13"],wb["CE13"],wb["S0A13"],wb["MA13"]],0))
 val={}
 for t in range(3,14):val[f"A{t}"]=A[t]
 for t in range(7,14):val[f"AP{t}"]=AP[t];val[f"E{t}"]=E[t];val[f"EP{t}"]=EP[t]
 for t in range(11,14):val[f"W{t}"]=W[t]
 af=[0]*(nvars+1)
 for nm,w0 in val.items():
  b=wb[nm]
  for k in range(32):af[b+k]=1 if((w0>>k)&1)else -1
 for t in range(7,14):
  for nm,w0 in((f"S0A{t}",S0(A[t])),(f"MA{t}",maj(A[t],A[t-1],A[t-2])),(f"S0AP{t}",S0(AP[t])),(f"MAP{t}",maj(AP[t],AP[t-1],AP[t-2]))):
   b=wb[nm]
   for k in range(32):af[b+k]=1 if((w0>>k)&1)else -1
 for t in range(9,14):
  for nm,w0 in((f"S1E{t}",S1(E[t])),(f"CE{t}",ch(E[t],E[t-1],E[t-2])),(f"S1EP{t}",S1(EP[t])),(f"CEP{t}",ch(EP[t],EP[t-1],EP[t-2]))):
   b=wb[nm]
   for k in range(32):af[b+k]=1 if((w0>>k)&1)else -1
 fcnf_ok=int(skel_ok and nvars==2656 and len(cnf)==10752 and len(meq)==22 and all(any(af[abs(l)]==(1 if l>0 else -1)for l in cl)for cl in cnf)and all(((sum(sum(((1 if af[b+k]==1 else 0)<<k)for k in range(32))for b in lb)+lc)&F)==((sum(sum(((1 if af[b+k]==1 else 0)<<k)for k in range(32))for b in rb)+rc)&F)for lb,lc,rb,rc in meq))
 occ=[[]for _ in range(nvars+1)]
 for ci,cl in enumerate(cnf):
  for l in cl:occ[abs(l)].append(ci)
 eocc=[[]for _ in range(nvars+1)]
 for ei,(lb,_,rb,_)in enumerate(meq):
  sn=set()
  for b in lb+rb:
   for k in range(32):
    if b+k not in sn:sn.add(b+k);eocc[b+k].append(ei)
 def luby(i):
  k=1
  while(1<<k)-1<i:k+=1
  return(1<<(k-1))if i==(1<<k)-1 else luby(i-(1<<(k-1))+1)
 def s0a_cdcl(pins,rcap,ocap):
  asg,lvl,rsn=[0]*(nvars+1),[0]*(nvars+1),[None]*(nvars+1)
  act,phs,inc=[0]*(nvars+1),[0]*(nvars+1),256
  tr,qh,dl=[],0,0
  rg,hd,ev,cf,op,ri,nr=[None]*rcap,0,0,0,0,1,256
  deq=set(range(len(meq)))
  def enq(v,v0,r):
   if asg[v]!=0:return asg[v]==v0
   asg[v]=v0;lvl[v]=dl;rsn[v]=r;tr.append(v);return True
  for v,v0 in pins.items():
   if not enq(v,v0,()):return 0,asg,op,cf,ev
  def peq(ei):
   nonlocal op
   lb,lc,rb,rc=meq[ei]
   cmn,cmx=[0]*33,[0]*33
   for k in range(32):
    op+=1
    lo=cmn[k]+((lc>>k)&1)-((rc>>k)&1);hi=cmx[k]+((lc>>k)&1)-((rc>>k)&1)
    for b in lb:
     a=asg[b+k]
     if a==1:lo+=1;hi+=1
     elif a==0:hi+=1
    for b in rb:
     a=asg[b+k]
     if a==1:lo-=1;hi-=1
     elif a==0:lo-=1
    if lo&1:lo+=1
    if hi&1:hi-=1
    if lo>hi:
     cl=[]
     for kk in range(k+1):
      for b in lb+rb:
       a=asg[b+kk]
       if a!=0:cl.append(-(b+kk)if a==1 else(b+kk))
     return tuple(dict.fromkeys(cl))
    cmn[k+1]=lo>>1;cmx[k+1]=hi>>1
   for k in range(32):
    if cmn[k]!=cmx[k]:break
    unk,s=[],cmn[k]+((lc>>k)&1)-((rc>>k)&1)
    for b in lb:
     a=asg[b+k]
     if a==1:s+=1
     elif a==0:unk.append(b+k)
    for b in rb:
     a=asg[b+k]
     if a==1:s-=1
     elif a==0:unk.append(b+k)
    if len(unk)==1:
     uv=unk[0];nd=1 if(s&1)else -1
     cl=[uv if nd==1 else -uv]
     for kk in range(k+1):
      for b in lb+rb:
       v2=b+kk
       if v2!=uv and asg[v2]!=0:cl.append(-v2 if asg[v2]==1 else v2)
     enq(uv,nd,tuple(dict.fromkeys(cl)))
     return None
    elif len(unk)>1:break
   return None
  while True:
   cfl=None
   while cfl is None:
    while qh<len(tr)and cfl is None:
     v=tr[qh];qh+=1
     for ei in eocc[v]:deq.add(ei)
     for ci in occ[v]:
      op+=1
      if op>=ocap:return 2,asg,op,cf,ev
      cl=cnf[ci];un,sat,ul=0,False,0
      for l in cl:
       v0=asg[abs(l)]
       if v0==(1 if l>0 else -1):sat=True;break
       if v0==0:un+=1;ul=l
      if sat:continue
      if un==0:cfl=cl;break
      if un==1:enq(abs(ul),1 if ul>0 else -1,cl)
     if cfl is not None:break
     for rcl in rg:
      if rcl is None:continue
      op+=1
      if op>=ocap:return 2,asg,op,cf,ev
      un,sat,ul=0,False,0
      for l in rcl:
       v0=asg[abs(l)]
       if v0==(1 if l>0 else -1):sat=True;break
       if v0==0:un+=1;ul=l
      if sat:continue
      if un==0:cfl=rcl;break
      if un==1:enq(abs(ul),1 if ul>0 else -1,rcl)
    if cfl is not None or not deq:break
    if op>=ocap:return 2,asg,op,cf,ev
    dlst=sorted(deq);deq.clear()
    for ei in dlst:
     cfl=peq(ei)
     if cfl is not None or qh<len(tr):break
   if cfl is not None:
    cf+=1
    if dl==0:return 0,asg,op,cf,ev
    sn,lrn,cc,ti,cd,p=set(),[],cfl,len(tr)-1,0,0
    while True:
     for l in cc:
      v=abs(l)
      if v==p or v in sn or lvl[v]==0:continue
      sn.add(v);act[v]+=inc
      if lvl[v]==dl:cd+=1
      else:lrn.append(l)
     while tr[ti]not in sn:ti-=1
     p=tr[ti];ti-=1;sn.remove(p);cd-=1
     if cd<=0:break
     cc=rsn[p]
    uip=-p if asg[p]==1 else p
    lrn.insert(0,uip)
    inc=(inc*269)>>8
    if inc>(1<<20):
     for vv in range(1,nvars+1):act[vv]>>=20
     inc>>=20
    bj=max((lvl[abs(l)]for l in lrn[1:]),default=0)
    lt=tuple(lrn)
    dr=(cf>=nr)or(len(lrn)>30)
    tlv=0 if dr else bj
    if cf>=nr:ri+=1;nr=cf+256*luby(ri)
    while tr and lvl[tr[-1]]>tlv:
     v=tr.pop();phs[v]=1 if asg[v]==1 else 0;asg[v]=0;lvl[v]=0;rsn[v]=None
    dl=tlv;qh=len(tr);deq.update(range(len(meq)))
    if len(lrn)<=30:
     lk={rsn[v]for v in tr if rsn[v]is not None}
     pl=False
     for off in range(rcap):
      idx=(hd+off)%rcap
      if rg[idx]not in lk:
       if rg[idx]is not None:ev+=1
       rg[idx]=lt
       vm0.store256_checked(262_144+(idx<<6),(len(lt)<<16)|cf)
       vm0.store256_checked(262_144+(idx<<6)+32,abs(lt[0]))
       hd=(idx+1)%rcap;pl=True;break
     if pl and not dr:enq(abs(uip),1 if uip>0 else -1,lt)
     else:
      while tr and lvl[tr[-1]]>0:
       v=tr.pop();phs[v]=1 if asg[v]==1 else 0;asg[v]=0;lvl[v]=0;rsn[v]=None
      dl=0;qh=len(tr);phs[p]^=1
    else:phs[p]^=1
   else:
    bv,ba=0,-1
    for v in range(1,nvars+1):
     if asg[v]==0 and act[v]>ba:ba=act[v];bv=v
    if bv==0:return 1,asg,op,cf,ev
    dl+=1;enq(bv,1 if phs[bv]==1 else -1,None)
 st_c,_,_,_,_=s0a_cdcl({},4,500)
 fv={wb[wn]+k for wn in("A13","E13","W13")for k in range(32)}|{wb[wn]+k for wn in("AP13","EP13")for k in range(6)}
 pins={wb[nm]+k:(1 if((w0>>k)&1)else -1)for nm,w0 in val.items()for k in range(32)if(wb[nm]+k)not in fv}
 st_s,asg_s,_,cf_s,ev_s=s0a_cdcl(pins,4,500_000)
 def rd32(nm):
  b=wb[nm]
  return sum(((1 if asg_s[b+k]==1 else 0)<<k)for k in range(32))
 s0a_cap_ok=int(st_c==2)
 s0a_solved=int(st_s==1 and ev_s>0 and rd32("A13")==A[13]and rd32("E13")==E[13]and rd32("W13")==W[13]and rd32("AP13")==AP[13]and rd32("EP13")==EP[13])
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
 ent0=scan_kpi_gf2(GZ_PAIR[0],GZ_PAIR[1],de16_gz,max_entries=1)[0]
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
 return {"core_32var_eq_ok":var32_ok,"core_e6_dfs_nodes":nodes,"core_e6_all32_recovered":e6_rec,"stage0a_full_vars":nvars,"stage0a_full_clauses_ok":fcnf_ok,"stage0a_cap_ok":s0a_cap_ok,"stage0a_cdcl_solved":s0a_solved,"stage0a_conflicts":cf_s,"stage0a_fifo_evictions":ev_s,"stage0_static_peak_bytes":524288,"stage0_checked_ram_ok":s0_ram_ok,"stage2_p1_draws_checked":64,"stage2_p1_mismatches":p1_mism,"stage2_p1_zero_mul_ops":p1_ops,"stage12_exact_comp_log2":s12_l2,"pre_total_allowance_log2":50.48,}
def _z4(req):
 exp_id=req["experiment_id"]
 gz_ok,gz_cv1,gz_h,gz_pad,(w1,a1,e1,w2,a2,e2)=_z1(GZ_M0,_z25,_z37,38)
 core_ok=(gz_ok and gz_cv1==GZ_H and gz_h==_z9 and gz_pad==_z22 and tuple(a1[7:18])==G and tuple(a2[7:18])==_z15 and tuple(e1[11:18])==N and tuple(e2[11:18])==_z12 and [i for i in range(38)if w1[i]!=w2[i]]==[7,8,10,15,23,24])
 vm_gz=WordRAM256()
 b_gz=0x00B50618&0x3FFF
 vm_gz.store256_checked(b_gz<<5,(0x00B50618>>16)&0xFFFF)
 store_var_w8_mask_for_h0(vm_gz,GZ_H[0],var_indices=(31,),w8_indices=(2,))
 hit_gz,gz_sols_seen,gz_tags,gz_ex=run_full_attack_bounded(vm_gz,[(0,0),GZ_PAIR],{b_gz:[1]},n_epochs=1,l_cnt=1,forced_m0=GZ_M0,)
 recon_gz_ok=int(hit_gz is not None and hit_gz[1]==_z25 and hit_gz[2]==_z37 and hit_gz[3]==_z22 and gz_ex==1)
 s25_ok,_,_,_,_=_z1(_z33,_z32,_z29,25)
 s24_ok,_,_,_,_=_z1(_z35,_z34,_z30,24)
 v7_n,huang_sols,gz_e5_ok=_z3()
 rng0=_z16(exp_id,req["trials"][0]["seed"]if req["trials"]else 0)
 sw_n,sw_mism,sw_ops7=verify_swar7_wordram256(rng0)
 pp_ok=verify_pairpack_wordram256(rng0)
 hs_b,hs_n=verify_heapslot_clusters()
 ctl_ok=verify_control_wordram256(rng0)
 ol_ops,ol_mism,pair_mism,ram_b=verify_oneload16_wordram256(rng0)
 ledger=compute_exact_decimal_ledger()
 prep=verify_preprocessing_witness()
 all_ok=(core_ok and recon_gz_ok==1 and s25_ok and s24_ok and v7_n==512 and gz_e5_ok==1 and sw_mism==0 and sw_ops7==88 and pp_ok and hs_b==0 and hs_n==15040 and ctl_ok and ol_mism==0 and pair_mism==0 and ol_ops==18 and ram_b==1_075_456 and prep["core_32var_eq_ok"]==1 and prep["core_e6_all32_recovered"]==1 and prep["stage0a_full_vars"]==2656 and prep["stage0a_full_clauses_ok"]==1 and prep["stage0a_cap_ok"]==1 and prep["stage0a_cdcl_solved"]==1 and prep["stage0_checked_ram_ok"]==1 and prep["stage2_p1_mismatches"]==0 and prep["stage12_exact_comp_log2"]<42.0)
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t==0:
   obs={"all_checks_ok":int(all_ok),"goldzweig_t5_38r_verified":int(core_ok),"goldzweig_e2e_recon_ok":recon_gz_ok,"std25_diagnostic_verified":int(s25_ok),"std24_diagnostic_verified":int(s24_ok),"v7_bases_verified":v7_n,"huang_t5_var2_sols":huang_sols,"huang_t5_e5_recovered":gz_e5_ok,"swar7_checked":sw_n,"swar7_mismatches":sw_mism,"swar7_ops_per_7lanes":sw_ops7,"heapslot_mismatches":hs_b,"oneload16_probe_ops":ol_ops,"oneload16_mismatches":ol_mism,"pair_recovery_mismatches":pair_mism,"f23_exact_ops":ledger["f23_exact_ops"],}
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  elif t==1:
   obs={"peak_ram_bytes":ram_b,"memory_log2_bytes":ledger["memory_log2_bytes"],"preprocessing_log2":ledger["preprocessing_log2"],"primary_time_log2":ledger["primary_time_log2"],"primary_normalized_score":ledger["primary_normalized_score"],"sens_f38_125_score":ledger["sens_f38_125_score"],"sens_f38_swar4_135_score":ledger["sens_f38_swar4_135_score"],"sens_scalar_swar1_160_score":ledger["sens_scalar_swar1_160_score"],"sens_tier1_tau_120_score":ledger["sens_tier1_tau_120_score"],"sens_entry_lcb_120_score":ledger["sens_entry_lcb_120_score"],"sens_mean_120_score":ledger["sens_mean_120_score"],"sens_k240k_120_score":ledger["sens_k240k_120_score"],"sens_pre_2_60_score":ledger["sens_pre_2_60_score"],"sens_no_enr_120_score":ledger["sens_no_enr_120_score"],"sens_optimistic_kernel_only_72_score":ledger["sens_optimistic_kernel_only_72_score"],}
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  elif 2<=t<=5:
   rng=_z16(f"{exp_id}:e2e:{t}",seed)
   e2e_ok,e2e_bad,blocks_tried,sols_found=0,0,0,0
   seen_c16:set[int]=set()
   a14_t,a15_t,_=CLUSTER6_TOP_PAIRS[(t-2)%len(CLUSTER6_TOP_PAIRS)]
   m0_prefix=[rng.u32()for _ in range(15)]
   for cnt in range(32):
    m0=tuple(m0_prefix+[cnt])
    blocks_tried+=1
    _,_,_,Q=_z14(FIPS_IV,m0,38)
    for e6,a2,w10 in _z13:
     for w8 in W8_T5:
      sols=solve_huang_variant(Q[0],e6,a2,w8,limit=8)
      if not sols:
       continue
      for e5,w7 in sols:
       sols_found+=1
       m1,m1p,c16=reconstruct_m1_pair(Q,e5,w7,e6,a2,w8,w10,a14_t,a15_t)
       seen_c16.add(c16)
       wa,aa,ea,_=_z14(Q,m1,38)
       wb,ab,eb,_=_z14(Q,m1p,38)
       ok=(tuple(aa[7:18])==G and tuple(ab[7:18])==_z15 and tuple(ea[11:18])==N and tuple(eb[11:18])==_z12 and wa[16]==wb[16]and [i for i in range(16)if wa[i]!=wb[i]]==[7,8,10,15])
       if ok:
        e2e_ok+=1
       else:
        e2e_bad+=1
       if sols_found>=8:
        break
      if sols_found>=8:
       break
     if sols_found>=8:
      break
    if sols_found>=8:
     break
   obs={"e2e_blocks_tried":blocks_tried,"e2e_sols_reconstructed":sols_found,"e2e_unique_c16":len(seen_c16),"e2e_core_step16_ok":e2e_ok,"e2e_mismatches":e2e_bad,}
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  elif t==6:
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":prep})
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
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  elif 8<=t<=10:
   rngh=_z16(f"{exp_id}:h5ep:{t}",seed)
   ts,tu,se,kh,pr=0,0,0,0,0
   for _ in range(2):
    pref=[rngh.u32()for _ in range(15)]
    c16s=[]
    for cnt in range(4):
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
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  else:
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None})
 return out
def _z2(req):
 exp_id=req["experiment_id"]
 dyn_a14=dynamic_dfs_a14(limit=8)
 gz_a15_list=dynamic_dfs_a15(GZ_PAIR[0])
 gz_a15_found=int(any(a15==GZ_PAIR[1]for a15,_ in gz_a15_list))
 c0_a14=CLUSTER6_TOP_PAIRS[0][0]
 dyn_pairs=[(c0_a14,a15,de16)for a15,de16 in dynamic_dfs_a15(c0_a14,limit=3)]
 _,_,_,stream_kept=build_oneload16_streaming(dyn_pairs[:2]+[(GZ_PAIR[0],GZ_PAIR[1],verify_pair_equations(GZ_PAIR[0],GZ_PAIR[1])[1])],heap_cap=4,m_keep=16,n_cond_p1=8,)
 gz_ok,gz_de16=verify_pair_equations(GZ_PAIR[0],GZ_PAIR[1])
 gz_kpi=scan_kpi_gf2(GZ_PAIR[0],GZ_PAIR[1],gz_de16)
 gz_c16_found=int(any(e["c16"]==0x00B50618 for e in gz_kpi))
 all_pairs_ok=int(gz_ok)
 cluster_strat:list[list[dict]]=[]
 unranked_pool:list[dict]=[]
 strat_verified=0
 for a14,a15,strat_c16s in CLUSTER6_TOP_PAIRS:
  ok,de16=verify_pair_equations(a14,a15)
  if not ok:
   all_pairs_ok=0
   continue
  ents=scan_kpi_gf2(a14,a15,de16)
  by_c16={e["c16"]:e for e in ents}
  grp=[]
  for c16 in strat_c16s:
   if c16 in by_c16:
    grp.append(by_c16[c16])
    strat_verified+=1
  cluster_strat.append(grp)
  f23=[e for e in ents if((e["e16"]^e["e15"])&(1<<23))==0]
  step=max(1,len(f23)//8)
  unranked_pool.extend(f23[::step][:8])
 chk_rng=_z16(f"{exp_id}:majchk",req["trials"][0]["seed"]if req["trials"]else 0)
 maj_eq_mism=0
 sample_ent=cluster_strat[0][0]
 mm0,mv0=sample_ent["mm"],sample_ent["mv"]
 for a17 in chk_rng.u32_block(4096):
  ex=(maj(a17,sample_ent["a16p"],sample_ent["a15p"])==maj(a17,sample_ent["a16"],sample_ent["a15"]))
  if ex!=((a17&mm0)==mv0):
   maj_eq_mism+=1
 vm=WordRAM256()
 inserted,probe_ok,probe_mism=0,0,0
 flat_strat=[e for grp in cluster_strat for e in grp]
 for e in flat_strat:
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
 for e in flat_strat:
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
   for grp in cluster_strat:
    qs=[]
    for ent in grp:
     qh,h,_=_z5(ent,rng,n_cond)
     qs.append(qh)
     tot_hits+=h
    cl_means.append(sum(qs)/len(qs))
   strat_mean=sum(cl_means)/len(cl_means)
   unr_qs=[_z5(ent,rng,128)[0]for ent in unranked_pool]
   unr_mean=sum(unr_qs)/len(unr_qs)
   obs={"dyn_a14_found":len(dyn_a14),"dyn_a15_gz_found":gz_a15_found,"streaming_build_kept":stream_kept,"top_pairs_verified":all_pairs_ok,"gz_kpi_exact_count":len(gz_kpi),"gz_c16_recovered":gz_c16_found,"strat78_verified_in_kpi":strat_verified,"maj_bijection_mism":maj_eq_mism,"oneload16_probe_ok":probe_ok,"oneload16_probe_mism":probe_mism,"pubseed_cond_draws":len(flat_strat)*n_cond,"pubseed_d18_hits":tot_hits,"strat78_q18_rate":round(strat_mean,8),"min_cluster6_q18_rate":round(min(cl_means),8),"max_cluster6_q18_rate":round(max(cl_means),8),"unranked_f23_q18_rate":round(unr_mean,8),}
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  else:
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None})
 return out
def _z6(req):
 exp_id=req["experiment_id"]
 target_r23=(_z19-_z20)&F
 cnt8_ok=int(all(((s0((w-4)&F)-s0(w))&F)==target_r23 for w in W8_T5))
 tau_t1_t2_ok=int(((s0(W10_T1_EX)-s0((W10_T1_EX+_z17)&F))&F)==TAU_T1 and((s0(W10_T2_EX)-s0((W10_T2_EX+_z17)&F))&F)==TAU_T2 and((s1((W23_T2_EX+_z19)&F)-s1(W23_T2_EX))&F)==TAU_T2 and((s1((W23_T1_EX+_z19)&F)-s1(W23_T1_EX))&F)==TAU_T1)
 e14,w14,e15,w15=_z0(0x5BDE5962,0x9B3A6D8A)
 r14_17_mism=0
 if(e14,w14,e15,w15)!=(0xE7FFB847,0x57D7F6A3,0xB4531C01,0xC0FBD03B):
  r14_17_mism+=1
 if((s1((w15+4)&F)-s1(w15))&F)!=((-_z17)&F):
  r14_17_mism+=1
 if((s0((w15+4)&F)-s0(w15))&F)!=A_DIFF:
  r14_17_mism+=1
 tail_ents=[]
 pair_list=[(GZ_PAIR[0],GZ_PAIR[1],(0x00B50618,))]+list(CLUSTER6_TOP_PAIRS)
 for a14,a15,c16_list in pair_list:
  ok,de16=verify_pair_equations(a14,a15)
  if not ok:
   continue
  by_c16={e["c16"]:e for e in scan_kpi_gf2(a14,a15,de16)}
  for c16 in c16_list:
   ent=by_c16.get(c16)
   if ent is not None:
    tail_ents.append(ent)
 p_r25_gz32=3293184.0/4294967296.0
 p_r26=637534208.0/4294967296.0
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=_z16(f"{exp_id}:smc:{t}",seed)
   d19_pool=[]
   for idx_e in range(len(tail_ents)):
    ent=tail_ents[(idx_e+t*7)%len(tail_ents)]
    _,_,st=_z5(ent,rng,1536,harvest_cap=1)
    d19_pool.extend(st)
    if len(d19_pool)>=24:
     break
   if not d19_pool:
    for ent in tail_ents:
     _,_,st=_z5(ent,rng,4096,harvest_cap=2)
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
   qtail_log2=round(math.log2(qtail_gz32),4)if qtail_gz32>0.0 else -99.0
   n_rw,pass_union,pass_min=2048,0,0
   urw=rng.u32_block(n_rw*2)
   for i in range(n_rw):
    w15_r,w24_r=urw[2*i],urw[2*i+1]
    r17=((s1((w15_r+4)&F)-s1(w15_r))&F)==((-_z17)&F)
    r26=((s1((w24_r-4)&F)-s1(w24_r))&F)==((-_z17)&F)
    r30=((s0((w15_r+4)&F)-s0(w15_r))&F)==A_DIFF
    if r17 and r26 and r30:
     pass_union+=1
     if(w15_r&0x0C)==0 and(w24_r&0x04)!=0:
      pass_min+=1
   obs={"cnt8_ok":cnt8_ok,"tau_t1_t2_ok":tau_t1_t2_ok,"t5_r14_17_mismatches":r14_17_mism,"d19_pool_size":plen,"smc_q19_hits":len(s19),"smc_q19_rate":round(q19_hat,6),"smc_s20_union_hits":len(s20u),"smc_s21_hits":len(s21),"smc_s22_23_hits":h22,"smc_qtail_gz32_log2":qtail_log2,"row17_26_30_union_hits":pass_union,"row17_26_30_mincarry_hits":pass_min,}
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  else:
   out.append({"trial":t,"message_a_hex":None,"message_b_hex":None})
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
