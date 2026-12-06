#!/usr/bin/env python3
"""Bounded deterministic organizer evidence for sha256-r38-exploratory (R38 Zero-Band b_zero=12 MEGA-STACK):
P8 + Zero-Band b_zero=12 (M_cvs=1, ZERO online epoch rebuilds, optimal sub-Poisson W_START=22,649,
614,886/1,048,576 retained in 85,248 x 85b buckets = 909,312 B) + Straight-Line 12-bit BS256-a0 +
Hoisted 9b recover_u9 + Complemented Pruned W9/F9 + Exact (a1c5>>29) & maj_lo29 Pre-Filter +
K_c=1 (0x0316d807) T1+T2a (5,472 entries, 10 T10 classes, 16 buckets, 128b/64b Pruned CSA-Fused k4) +
SWAR8 F7 + Lossless Step-17 Early Filter in All-Phases <= 1 MiB RAM (1,044,064 B <= 2^20 B).
Pure Python 3.12 stdlib only. Zero OS randomness, zero wall-clock calls, zero filesystem I/O.
"""
from __future__ import annotations
import hashlib,json,math,struct,sys
from decimal import Decimal,getcontext
getcontext().prec=80
M32=0xFFFFFFFF;M256=(1<<256)-1;M_LO128=(1<<128)-1;M_HI128=M_LO128<<128
K38=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB)
FIPS_IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
P8_CV=(2510440793,3020242837,468731710,514538364,1695310803,3863559483,3976220445,3950947027)
P8_MX=(3171188373,499730577,1270760843,3353099274,2338469345,2641768686,1453171616,2497556930,1179538525,2818885938,2901196405,3358065010,2588764008,370382130,3758975641,1605534331)
P8_MY=(3171188373,499730577,1270760843,3353099274,2338469345,2641768686,1453171616,3034427842,1108237405,2282015026,2850925791,3357543794,2588764008,370382130,3758975641,1542621819)
HEADS9_E16=(0x7B1AB320,0xC80AD320,0xC812D320,0xC82AD320,0xC832D320,0xCB12F320,0xCB1AF320,0xCB3AD320,0xFB02B320)
OFFS8=(0,1,4,5,0x400,0x401,0x404,0x405)
HEADS9_ALL72=frozenset((h+o)&M32 for h in HEADS9_E16 for o in OFFS8)
HEADS9_MAP={(h+o)&M32:hi*8+oi for hi,h in enumerate(HEADS9_E16) for oi,o in enumerate(OFFS8)}
COSET_B29=0x0316D807;U_ROWS=28416;U_BKTS=85248;W_START=22649;U_CAP=9
MIN_MAJ_LO29=0x0B60D86D;MAX_MAJ_LO29=0x0E713B2C
TOP4_A3=(0x0A693DBC,0x0A693FBC,0x0A893DDC,0x0A893FDC)
T10_SET=(0xF0005F30,0x10005F30,0x90005F30,0x1000A130,0x10006130,0xF000A130,0xF0006130,0x10009F30,0xF0009F30,0x90009F30)
T10_FSET=frozenset(T10_SET)
T10_CUM=(448,896,944,1840,2736,3632,4528,4976,5424,5472)
GF2_B12=(0x20040001,0x00080002,0x00100004,0x20240008,0x00480010,0x00900020,0x01200040,0x22440080,0x04880100,0x09100200,0x12200400,0x24400800,0x08801000,0x11002000,0x22004000,0x04008000,0x08010000,0x10020000,0x40000000,0x80000000)
D7,T7,MASK7=0x20000000,0x03BFF800,0xEE1DF70E
D8,T8,MASK8=0xFBC00800,0xFE808000,0xFCCC1E07
D9,T9=0xE0000000,0x043FF800
Q3R_LOG2_MODEL="-71.865000"
Q3R_TIME_TARGET=71.89316
STORED_BITS=(1,7,12,13,14,15,16,17,26)
HOIST_DAG=((4,5),(17,6),(2,4),(19,7),(20,8),(21,10),(3,10),(2,3),(24,6),(25,13),(0,1),(27,6),(28,8),(29,11),(30,14),(31,16),(21,2),(33,6),(34,14),(3,4),(36,7),(37,14),(30,2),(39,3),(40,6),(41,16),(22,3),(43,14),(7,18),(3,14),(44,0),(47,7),(48,11),(45,0),(50,4),(51,11),(4,38),(0,4),(54,8),(55,11))
SLOT_DAG=((1,2,-1,0),(2,3,9,-2),(2,4,10,-3),(2,5,11,-4),(2,6,12,-5),(2,7,13,-6),(0,0,-19,0),(0,15,1,0),(0,16,2,0),(0,17,3,0),(0,18,4,0),(0,19,6,0),(0,20,7,0),(0,21,12,0),(0,22,13,0),(0,23,14,0),(2,24,14,-7),(0,24,-4,0),(0,26,1,0),(0,27,8,0),(0,28,11,0),(2,29,25,-8),(0,26,0,0),(0,31,5,0),(0,32,11,0),(0,2,-23,0),(0,34,4,0),(0,35,5,0),(0,36,7,0),(0,37,10,0),(0,38,12,0),(0,39,25,0),(0,40,30,0),(2,33,41,-11),(0,41,-24,0),(0,43,0,0),(0,44,4,0),(0,45,8,0),(0,46,11,0),(0,46,-27,0),(0,48,0,0),(0,49,3,0),(0,50,5,0),(0,51,10,0),(0,52,14,0),(2,47,53,-14),(0,47,1,0),(0,55,3,0),(0,56,4,0),(0,57,7,0),(0,45,-33,0),(0,59,2,0),(0,60,7,0),(0,61,9,0),(0,62,11,0),(0,63,14,0),(0,64,30,0),(0,65,42,0),(0,66,54,0),(2,58,67,-17),(0,21,-36,0),(0,69,0,0),(0,70,1,0),(0,71,13,0),(0,72,25,0),(0,73,30,0),(0,74,54,0),(0,4,-39,0),(0,76,6,0),(0,77,8,0),(0,78,11,0),(0,79,12,0),(0,80,25,0),(0,81,54,0),(0,61,-43,0),(0,83,5,0),(0,84,10,0),(0,85,14,0),(0,86,54,0),(0,36,-45,0),(0,88,1,0),(0,89,8,0),(0,90,11,0),(0,91,54,0),(0,16,-46,0),(0,93,5,0),(0,94,25,0),(0,33,-34,0),(0,96,2,0),(0,97,8,0),(0,98,12,0),(0,99,25,0),(0,100,30,0),(0,32,-47,0),(0,102,2,0),(0,103,4,0),(0,104,54,0),(0,36,-50,0),(0,106,11,0),(0,107,25,0),(0,108,42,0),(0,109,54,0),(0,3,57,0),(0,105,5,0),(0,112,8,0),(0,17,-53,0),(0,114,6,0),(0,115,8,0),(0,116,12,0),(0,117,25,0),(0,118,42,0),(0,75,-3,0),(0,120,4,0),(0,121,7,0),(0,122,10,0),(0,27,-54,0),(0,124,4,0),(0,125,25,0),(0,126,54,0),(0,113,-57,0),(0,128,2,0),(0,129,3,0),(0,130,12,0),(0,131,30,0),(0,132,42,0),(0,110,2,0),(0,134,6,0),(0,0,-15,0),(0,136,2,0),(0,137,8,0),(0,138,54,0),(0,29,-1,0),(0,140,2,0),(0,141,5,0),(0,119,-2,0),(0,143,3,0),(0,144,6,0),(0,145,9,0))
U_REFS=(75,0,82,87,92,95,101,1,105,110,111,113,2,3,4,5,6,7,24,29,119,123,33,127,133,47,8,135,58,139,142,146)
C29_REF=68
LIVE_PAIRS_32=(
 (0,0x00000CEF,0x4A3A7F3F,0x4E10D953,0x0A893FDC,0x7B1AB324),(0,0x00000CEF,0x4A3A7F3F,0x4E11394F,0x0A893FDC,0x7B1AB324),
 (0,0x000013D9,0xB4A93931,0x7B817A53,0x0A893FDC,0xC80AD320),(0,0x000013D9,0xB4A93931,0x7D80DA4F,0x0A893FDC,0xC80AD320),
 (0,0x000013D9,0xB4A93931,0x7D811A53,0x0A893FDC,0xC80AD320),(0,0x000013D9,0xB4A93931,0x7D813A4F,0x0A893FDC,0xC80AD320),
 (0,0x000013D9,0xB4A93931,0x7D815A53,0x0A893FDC,0xC80AD320),(0,0x000013D9,0xB4A93931,0x7D915A53,0x0A893FDC,0xC80AD320),
 (0,0x00001D35,0x51556B79,0x8E00F954,0x0A893FDC,0xCB3AD321),(0,0x000028F2,0xD4A06C89,0x0DC0F853,0x0A693DBC,0xFB02B321),
 (0,0x000028F2,0xD4A06C89,0x0DD11853,0x0A693DBC,0xFB02B321),(0,0x000028F2,0xD4A06C89,0x0DE11853,0x0A693DBC,0xFB02B321),
 (0,0x000028F2,0xD4A06C89,0x0DE1584F,0x0A693DBC,0xFB02B321),(0,0x000028F2,0xD4A06C89,0x0DF13853,0x0A693DBC,0xFB02B321),
 (1,0x00003105,0x597EED50,0x8BC11A50,0x0A693FBC,0xC812D320),(1,0x000035A5,0x2A7914BA,0x3D81584F,0x0A893DDC,0xFB02B325),
 (1,0x00003F8B,0xB9ADD4C4,0x7DF11850,0x0A693DBC,0xC812D321),(1,0x00005272,0x3E0FF6C5,0x3BC13A4F,0x0A693FBC,0xC832D724),
 (1,0x00005272,0x3E0FF6C5,0x3BC15A4F,0x0A693FBC,0xC832D724),(1,0x00005272,0x3E0FF6C5,0x3BD0DA4F,0x0A693FBC,0xC832D724),
 (1,0x00005272,0x3E0FF6C5,0x3BD13A4F,0x0A693FBC,0xC832D724),(1,0x0000546B,0x3862A034,0x3B917853,0x0A893DDC,0xFB02B720),
 (1,0x0000548E,0x4EB7D1B7,0x4BD0DA54,0x0A693FBC,0xCB3AD320),(0,0x000059DC,0x60974BDF,0x8E00D950,0x0A893FDC,0xC80AD725),
 (0,0x000059DC,0x60974BDF,0x8E113950,0x0A893FDC,0xC80AD725),(0,0x000059DC,0x60974BDF,0x8E117950,0x0A893FDC,0xC80AD725),
 (0,0x000059DC,0x34C12932,0x3D815854,0x0A893DDC,0xC812D725),(0,0x00005C7D,0x2F5B17DE,0x3BC0F853,0x0A693DBC,0xCB1AF721),
 (0,0x00005C7D,0x2F5B17DE,0x3BC1184F,0x0A693DBC,0xCB1AF721),(0,0x00005C7D,0x2F5B17DE,0x3BC1584F,0x0A693DBC,0xCB1AF721),
 (0,0x00005C7D,0x2F5B17DE,0x3BC1784F,0x0A693DBC,0xCB1AF721),(1,0x00006700,0xD164C11C,0x0E00F953,0x0A893FDC,0xC82AD324),
)
def make_k1_b0_entries():
  lo=(0xD84F,0xD853,0xF84F,0xF853,0x1184F,0x11853,0x1384F,0x13853,0x1584F,0x15853,0x1784F,0x17853)
  h8=(0x8BC0,0x8BD0,0x8BE0,0x8BF0,0x8DC0,0x8DD0,0x8DE0,0x8DF0)
  h4a=(0x8B80,0x8B90,0x8D80,0x8D90);h4b=(0x8C00,0x8C10,0x8E00,0x8E10)
  out=[(0,(h<<16)+l) for h in h8 for l in lo]+[(1,(h<<16)+l+0x200) for h in h8 for l in lo]
  out+=[(2,(h<<16)+l) for h in h4a for l in lo]+[(3,(h<<16)+l+0x200) for h in h4a for l in lo]+[(3,(h<<16)+l+0x100) for h in h4b for l in lo]
  return tuple(out)
K1_REP_BKT=make_k1_b0_entries()
def rotr32(x:int,n:int)->int: return ((x>>n)|(x<<(32-n)))&M32
def S0(x:int)->int: return rotr32(x,2)^rotr32(x,13)^rotr32(x,22)
def S1(x:int)->int: return rotr32(x,6)^rotr32(x,11)^rotr32(x,25)
def s0(x:int)->int: return rotr32(x,7)^rotr32(x,18)^(x>>3)
def s1(x:int)->int: return rotr32(x,17)^rotr32(x,19)^(x>>10)
def ch(x:int,y:int,z:int)->int: return z^(x&(y^z))
def maj(x:int,y:int,z:int)->int: return (x&y)|(z&(x|y))
def trace38(cv,m):
  W=list(m)
  for i in range(16,38): W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M32)
  A,E=[0]*42,[0]*42
  for i in range(4): A[3-i],E[3-i]=cv[i],cv[4+i]
  for t in range(38):
    t1=(E[t]+S1(E[t+3])+ch(E[t+3],E[t+2],E[t+1])+K38[t]+W[t])&M32
    t2=(S0(A[t+3])+maj(A[t+3],A[t+2],A[t+1]))&M32
    E[t+4],A[t+4]=(A[t]+t1)&M32,(t1+t2)&M32
  out=tuple((cv[i]+A[41-i])&M32 for i in range(4))+tuple((cv[4+i]+E[41-i])&M32 for i in range(4))
  return W,A,E,out
def compress38(cv,m): return trace38(cv,m)[3]
def pack_words(words)->bytes: return struct.pack(f">{len(words)}I",*words)
def pass_f7(w:int)->bool: return ((s0((w+D7)&M32)-s0(w))&M32)==T7
def pass_f8(w:int)->bool: return ((s0((w+D8)&M32)-s0(w))&M32)==T8
def pass_f9(w:int)->bool: return ((s0((w+D9)&M32)-s0(w))&M32)==T9
def pack_u9(u:int)->int: return sum(((u>>b)&1)<<i for i,b in enumerate(STORED_BITS))
def recover_u9_scalar(y:int,u9:int):
  H=[(y>>(12+i))&1 for i in range(17)]
  for a,b in HOIST_DAG: H.append(H[a]^H[b])
  S=[(u9>>i)&1 for i in range(9)]
  g=lambda r: H[-r-1] if r<0 else S[r]
  for op,a,b,c in SLOT_DAG:
    if op==0: S.append(g(a)^g(b))
    elif op==1: S.append(g(a)&g(b))
    else: u_,c_,y_=g(a),g(b),g(c);S.append((u_&y_)|(c_&(u_|y_)))
  return sum(g(U_REFS[b])<<b for b in range(32)),g(C29_REF)
WX0,AX0,EX0,OUTX0=trace38(P8_CV,P8_MX);WY0,AY0,EY0,OUTY0=trace38(P8_CV,P8_MY)
DW=tuple((WY0[i]-WX0[i])&M32 for i in range(38))
A4,A5,A6,A7X,E8X,E9X,E10X=AX0[8],AX0[9],AX0[10],AX0[11],EX0[12],EX0[13],EX0[14]
RX16=(AX0[16]+EX0[16]+S1(EX0[19])+ch(EX0[19],EX0[18],EX0[17])+K38[16])&M32
CX16=(-AX0[16]+S0(AX0[19])+maj(AX0[19],AX0[18],AX0[17]))&M32
C_W9_BASE0=(EX0[13]-A5-(A5-S0(A4))-S1(E8X)-K38[9])&M32
C5_BASE=(A5-S0(A4))&M32;E7_OFF=(A7X-S0(A6)-maj(A6,A5,A4))&M32
DE16,DW16,DW10=(EY0[20]-EX0[20])&M32,(WY0[16]-WX0[16])&M32,(P8_MY[10]-P8_MX[10])&M32
HEAD_W16_ALL=tuple((h-RX16)&M32 for h in HEADS9_E16)
RES_LUT_B12={((0x010+OFFS8[oi]-(COSET_B29+2*p2))&0xFFF):(oi,p2) for oi in range(8) for p2 in range(2)}
def make_a3_info(a3:int)->dict[str,int]:
  e7x=(a3+E7_OFF)&M32;c6=(A6-S0(A5)-maj(A5,A4,a3))&M32
  return {"a3":a3,"e7x":e7x,"c6":c6,"cE4_base":(A4-S0(a3))&M32,"cW8_eff":(E8X-A4-S1(e7x)-K38[8])&M32,"cW7_a3":(e7x-a3-K38[7])&M32,"cW10_s15":(E10X-A6-c6-S1(E9X)-ch(E9X,E8X,e7x)-K38[10]+s1(WX0[15]))&M32}
A3_TBL=tuple(make_a3_info(a3) for a3 in TOP4_A3);A3_IDX_MAP={a3:i for i,a3 in enumerate(TOP4_A3)}
def fib_of(a2:int,a3:int)->int:
  info=A3_TBL[A3_IDX_MAP[a3]];return (maj(A4,a3,a2)-ch(E8X,info["e7x"],(a2+info["c6"])&M32))&M32
def step2_reconstruct(cv,a0:int,a1:int,a2:int,a3:int):
  A,E,mx=[0]*16,[0]*16,[0]*16
  for i in range(4): A[3-i],E[3-i]=cv[i],cv[4+i]
  A[4:12]=[a0,a1,a2,a3,AX0[8],AX0[9],AX0[10],AX0[11]];E[12:16]=list(EX0[12:16])
  for r in range(8):
    t1=(A[r+4]-S0(A[r+3])-maj(A[r+3],A[r+2],A[r+1]))&M32;E[r+4]=(A[r]+t1)&M32
    mx[r]=(t1-E[r]-S1(E[r+3])-ch(E[r+3],E[r+2],E[r+1])-K38[r])&M32
  for r in range(8,12): mx[r]=(E[r+4]-A[r]-E[r]-S1(E[r+3])-ch(E[r+3],E[r+2],E[r+1])-K38[r])&M32
  for r in range(12,16): mx[r]=WX0[r]
  return tuple(mx),tuple((mx[r]+DW[r])&M32 for r in range(16))
def make_live_b0(cv_idx:int): return (0x52333842,0x31323236,cv_idx&M32,(cv_idx*0x9E3779B9)&M32)+(0,)*12
class ShakeRng:
  def __init__(self,domain:str,seed_hex:str):
    self._base=domain.encode("ascii")+b":"+bytes.fromhex(seed_hex);self._ctr=0;self._buf=b"";self._pos=0
  def _refill(self)->None:
    self._buf=hashlib.shake_256(self._base+struct.pack(">Q",self._ctr)).digest(4096);self._ctr+=1;self._pos=0
  def u32(self)->int:
    if self._pos+4>len(self._buf): self._refill()
    v=struct.unpack_from(">I",self._buf,self._pos)[0];self._pos+=4;return v
  def u256(self)->int:
    if self._pos+32>len(self._buf): self._refill()
    v=int.from_bytes(self._buf[self._pos:self._pos+32],"big");self._pos+=32;return v
  def below(self,n:int)->int:
    thr32=(1<<32)-((1<<32)%n)
    while True:
      v=self.u32()
      if v<thr32: return v%n
def bcast8(w32:int)->int: return sum((w32&M32)<<(32*i) for i in range(8))
def pack8(lanes)->int: return sum((w&M32)<<(32*i) for i,w in enumerate(lanes))
def unpack8(v:int)->list[int]: return [(v>>(32*i))&M32 for i in range(8)]
M_LO,M_HI,M8_1,M8_4=bcast8(0x7FFFFFFF),bcast8(0x80000000),bcast8(1),bcast8(4)
M_B17,M_LO17,M_WSTART,M_BOFF=bcast8(1<<17),bcast8(0x1FFFF),bcast8(W_START),bcast8((1<<17)-U_BKTS)
M2_1,M2_HI=1|(1<<128),(1<<127)|(1<<255)
M2_LO64=((1<<64)-1)|(((1<<64)-1)<<128)
M_SHR={r:bcast8((1<<(32-r))-1) for r in (2,3,6,7,11,13,18,22,25)}
M_SHL={r:bcast8(((1<<r)-1)<<(32-r)) for r in (2,6,7,11,13,18,22,25)}
LANE_BITS=tuple(sum(((l>>b)&1)<<l for l in range(256)) for b in range(8))
INTER7=tuple(sum(((v>>k)&1)<<(3*k) for k in range(7)) for v in range(128))
M_TR=tuple(bcast8(x) for x in (0x0000FFFF,0x00FF00FF,0x0F0F0F0F,0x33333333,0x55555555))
OR_NE7,AND_NE7=0x11EDEFF6,0x11CDED96
NE7_VB=tuple(b for b in range(29) if ((OR_NE7>>b)&1) and not ((AND_NE7>>b)&1))
OR_X32,AND_X32=0xF7B9E7FF,0x00080480
X32_VB=tuple(b for b in range(32) if ((OR_X32>>b)&1) and not ((AND_X32>>b)&1))
A1_USED=tuple(b for b in range(32) if (OR_X32>>b)&1)
OR_NM,AND_NM=0xF7FFE7FF,0x900E0482
NM_C0=frozenset(b for b in range(29) if not ((OR_NM>>b)&1))
NM_C1=frozenset(b for b in range(29) if ((AND_NM>>b)&1))
NM_VB=tuple(b for b in range(29) if ((OR_NM>>b)&1) and not ((AND_NM>>b)&1))
W8_USED=frozenset((0,1,2,9,10,11,12,18,19,22,23,26,27,28,29,30,31))
W9_USED=frozenset((1,2,3,8,9,10,12,13,14,15,16,18,19,20,25,26,27,29,30,31))
class WordRAM256:
  """Counts every 256-bit word-RAM primitive defined in collision-frontier-v5 (0 mul, 0 ctz)."""
  def __init__(self): self.ops=0
  def ld(self,x:int)->int: self.ops+=1;return x&M256
  def st(self,x:int)->int: self.ops+=1;return x&M256
  def ad(self,a:int,b:int)->int: self.ops+=1;return (a+b)&M256
  def sb(self,a:int,b:int)->int: self.ops+=1;return (a-b)&M256
  def ba(self,a:int,b:int)->int: self.ops+=1;return a&b
  def bo(self,a:int,b:int)->int: self.ops+=1;return a|b
  def bx(self,a:int,b:int)->int: self.ops+=1;return a^b
  def bn(self,a:int)->int: self.ops+=1;return (~a)&M256
  def sl(self,a:int,n:int)->int: self.ops+=1;return (a<<n)&M256
  def sr(self,a:int,n:int)->int: self.ops+=1;return a>>n
  def cb(self,c:bool)->bool: self.ops+=2;return c
  def swar8_add32(self,x:int,y:int)->int: return self.bx(self.ad(self.ba(x,M_LO),self.ba(y,M_LO)),self.ba(self.bx(x,y),M_HI))
  def swar8_sub32(self,x:int,y:int)->int: return self.bx(self.sb(self.bo(x,M_HI),self.ba(y,M_LO)),self.ba(self.bn(self.bx(x,y)),M_HI))
  def swar8_rotr32(self,x:int,r:int)->int: return self.bo(self.ba(self.sr(x,r),M_SHR[r]),self.ba(self.sl(x,32-r),M_SHL[r]))
  def swar8_S0(self,x:int)->int: return self.bx(self.bx(self.swar8_rotr32(x,2),self.swar8_rotr32(x,13)),self.swar8_rotr32(x,22))
  def swar8_S1(self,x:int)->int: return self.bx(self.bx(self.swar8_rotr32(x,6),self.swar8_rotr32(x,11)),self.swar8_rotr32(x,25))
  def swar8_s0(self,x:int)->int: return self.bx(self.bx(self.swar8_rotr32(x,7),self.swar8_rotr32(x,18)),self.ba(self.sr(x,3),M_SHR[3]))
  def bs256_a0_b12_straightline(self,sc,a0_lo20:int,sum_tbl,carry_tbl)->int:
    ld,ad,sb,ba,bo,bx,bn,sl,sr,cb=self.ld,self.ad,self.sb,self.ba,self.bo,self.bx,self.bn,self.sl,self.sr,self.cb
    e0_20=ba(ad(a0_lo20,sc["c0_e0_20"]),0xFFFFF)
    maj12=bx(sc["cv_ab12"],ba(a0_lo20,sc["cv_axb12"]))
    ch12=bx(sc["cv_f12"],ba(e0_20,sc["cv_exf12"]))
    Ke=ba(ad(sb(ad(sc["base_c"],maj12),a0_lo20),ch12),0xFFF)
    M0=ba(bx(bx(sr(a0_lo20,2),sr(a0_lo20,13)),sl(a0_lo20,10)),0xFFF)
    M1=ba(bx(bx(sr(e0_20,6),sr(e0_20,11)),bo(sl(e0_20,7),sc["hi4_sh3"])),0xFFF)
    sp=lambda x: bo(ld(INTER7[ba(x,0x7F)]),sl(ld(INTER7[sr(x,7)]),21))
    i36=bo(bo(sl(sp(M0),2),sl(sp(M1),1)),sp(Ke))
    Sc,Cc=[0]*12,[0]*11
    idx0=ba(i36,7);Cc[0]=ld(carry_tbl[0][idx0]);i36=sr(i36,3)
    for i in range(1,12):
      idx=ba(i36,7) if i<11 else i36
      Sc[i]=ld(sum_tbl[i][idx])
      if i<11: Cc[i]=ld(carry_tbl[i][idx]);i36=sr(i36,3)
    car=ba(Sc[1],Cc[0])
    car=bo(ba(Sc[2],Cc[1]),ba(car,bo(Sc[2],Cc[1])))
    S=[0]*12
    for i in range(3,10):
      p=bx(Sc[i],Cc[i-1]);S[i]=bx(p,car);car=bo(ba(Sc[i],Cc[i-1]),ba(p,car))
    car=bo(ba(Sc[10],Cc[9]),ba(car,bo(Sc[10],Cc[9])))
    S[11]=bx(bx(Sc[11],Cc[10]),car)
    hit=bn(bo(bo(bo(S[3],S[4]),bo(S[5],S[6])),bo(bo(S[7],S[8]),bo(S[9],S[11]))))
    cb(hit!=0);ad(a0_lo20,1);cb(True);return hit
  def swar8_cand_b12(self,wf_v:int,X_v:int):
    Yt=self.swar8_sub32(wf_v,X_v)
    bi=self.ba(self.sb(self.bo(self.ba(self.sr(Yt,12),M_LO17),M_B17),M_WSTART),M_LO17)
    ok=self.ba(self.bn(self.ad(bi,M_BOFF)),M_B17)
    return Yt,bi,ok
  def swar_fetch_b12_one(self,row256:int,lane:int,yt:int,c5_2b:int,A_base:int):
    ld,st,ba,bo,sr,sl=self.ld,self.st,self.ba,self.bo,self.sr,self.sl
    r=ld(row256);b85=ba(r if lane==0 else sr(r,85*lane),(1<<85)-1)
    w0=ba(b85,M32);w1=ba(sr(b85,32),M32);w2=sr(b85,64)
    wy=bo(sr(yt,12),sl(c5_2b,20))
    st(w0);st(w1);st(w2);st(wy);st(A_base);return w0,w1,w2,wy
  def bs256_transpose_32x32(self,words32:list[int])->list[int]:
    ba,bx,sl,sr=self.ba,self.bx,self.sl,self.sr;a=list(words32)
    for st,sh in enumerate((16,8,4,2,1)):
      m=M_TR[st];step=1<<(4-st)
      for base in range(0,32,2*step):
        for j in range(step):
          x,y=a[base+j],a[base+j+step];t=ba(bx(sr(x,sh),y),m);a[base+j+step]=bx(y,t);a[base+j]=bx(x,sl(t,sh))
    return a
  def bs256_probe_recover_u9_f9(self,w0_32,w1_32,w2_32,wy_32,wA_32):
    ba,bo,bx,bn,cb=self.ba,self.bo,self.bx,self.bn,self.cb
    p0=self.bs256_transpose_32x32(w0_32);p1=self.bs256_transpose_32x32(w1_32)
    p2=self.bs256_transpose_32x32(w2_32);pY=self.bs256_transpose_32x32(wy_32)
    pA=self.bs256_transpose_32x32(wA_32)
    bits85=p0+p1+p2[:21];cntp=bits85[:4];yt3p=pY[17:20];c5p=pY[20:22]
    H=list(pY[:17])
    for a,b in HOIST_DAG: H.append(bx(H[a],H[b]))
    nA=[bn(pA[i]) for i in range(29)]
    c0,c1,c2,c3=cntp
    g0=bo(bo(c0,c1),bo(c2,c3));g1=bo(bo(c1,c2),c3);g2=bo(ba(c0,c1),bo(c2,c3));g3=bo(c2,c3)
    g4=bo(ba(c2,bo(c0,c1)),c3);g5=bo(ba(c2,c1),c3);g6=bo(ba(c2,ba(c1,c0)),c3);g7=c3;g8=ba(c3,c0)
    sval=(g0,g1,g2,g3,g4,g5,g6,g7,g8)
    slot_hits=[];slot_k=[];slot_u=[]
    for sl_i in range(U_CAP):
      S=list(bits85[4+9*sl_i:4+9*(sl_i+1)])
      g=lambda r: H[-r-1] if r<0 else S[r]
      for op,a,b,c in SLOT_DAG:
        if op==0: S.append(bx(g(a),g(b)))
        elif op==1: S.append(ba(g(a),g(b)))
        else: u_,c_,y_=g(a),g(b),g(c);S.append(bo(ba(u_,y_),ba(c_,bo(u_,y_))))
      up=[g(U_REFS[b]) for b in range(32)];c29=g(C29_REF)
      s0_29=bx(up[4],up[15]);s0_30=bx(up[5],up[16]);s0_31=bx(up[6],up[17])
      d0=bx(s0_29,up[29]);yt0=bx(d0,c29);b0=bo(ba(bn(s0_29),up[29]),ba(c29,bn(d0)))
      d1=bx(s0_30,up[30]);yt1=bx(d1,b0);b1=bo(ba(bn(s0_30),up[30]),ba(b0,bn(d1)))
      yt2=bx(bx(s0_31,up[31]),b1)
      kd0=bx(yt3p[0],yt0);k0=kd0;kb0=ba(bn(yt3p[0]),yt0)
      kd1=bx(yt3p[1],yt1);k1=bx(kd1,kb0);kb1=bo(ba(bn(yt3p[1]),yt1),ba(kb0,bn(kd1)))
      k2=bx(bx(yt3p[2],yt2),kb1)
      kok=bx(k2,k1)
      s2_0=bx(up[29],c5p[0]);c2_0=ba(up[29],c5p[0])
      u2_0=bx(s2_0,k0);u2_c=bo(c2_0,ba(s2_0,k0))
      u2_1=bx(bx(up[30],c5p[1]),u2_c);u2ok=bn(ba(u2_0,u2_1))
      nw={};bor=ba(nA[0],up[0])
      for i in range(1,29):
        np=bx(nA[i],up[i])
        if i in W9_USED: nw[i]=bx(np,bor)
        bor=bo(ba(nA[i],up[i]),ba(bor,np))
      ae0=bx(pA[29],k0);ac0=ba(pA[29],k0)
      ap1=bx(pA[30],k1);ae1=bx(ap1,ac0);ac1=bo(ba(pA[30],k1),ba(ac0,ap1))
      ae2=bx(bx(pA[31],k2),ac1)
      p29=bx(ae0,up[29]);w29=bx(p29,bor);b29=bo(ba(bn(ae0),up[29]),ba(bor,bn(p29)))
      p30=bx(ae1,up[30]);w30=bx(p30,b29);b30=bo(ba(bn(ae1),up[30]),ba(b29,bn(p30)))
      w31=bx(bx(ae2,up[31]),b30)
      inv31=bn(w31)
      c0f=ba(ba(bx(nw[1],nw[12]),bx(nw[8],nw[25])),bn(bx(nw[14],nw[18])))
      c1f=ba(ba(bx(nw[2],nw[13]),bx(nw[9],nw[26])),bn(bx(nw[15],nw[19])))
      c2f=ba(ba(bx(bx(nw[3],nw[14]),inv31),bx(bx(nw[10],nw[27]),inv31)),bn(bx(bx(nw[16],nw[20]),inv31)))
      f9=ba(c0f,bo(w29,ba(c1f,bo(w30,c2f))))
      hm=ba(ba(f9,kok),ba(u2ok,sval[sl_i]))
      cb(hm!=0)
      slot_hits.append(hm);slot_k.append((k0,k1,k2));slot_u.append(up)
    self.ad(0,1);cb(True)
    return slot_hits,slot_k,slot_u
  def maj_lo29_prefilter_one(self,u:int,c1:int,ki:int,p2:int):
    ad,sb,ba,bx,sr,cb=self.ad,self.sb,self.ba,self.bx,self.sr,self.cb
    a1=ba(sb(u,c1),M32);a1c5=ba(ad(a1,C5_BASE),M32);top=sr(a1c5,29)
    tadj=ba(ad(top,ba(ki,1)),3)
    if not cb(tadj==1 or tadj==2): return False,0,0,0,0
    ec=sr(top,2);wb=ba(bx(bx(top,ki),1),1);lo29=ba(a1c5,0x1FFFFFFF)
    ok=cb((wb==0 and lo29>=MIN_MAJ_LO29) or (wb==1 and lo29<=MAX_MAJ_LO29))
    return ok,(p2<<3)|(ki<<1)|ec,a1,a1c5,wb
  def rep128(self,p128:int)->int:
    w=self.ld(p128);return self.bo(w,self.sl(w,128))
  def rep64(self,p64:int)->int:
    w=self.ld(p64);w=self.bo(w,self.sl(w,64));return self.bo(w,self.sl(w,128))
  def m64(self,wAB:int,wCD:int)->int:
    return self.bo(self.ba(wAB,M2_LO64),self.sl(self.ba(wCD,M2_LO64),64))
  def w2_planes(self,w256:int,bits)->dict[int,int]:
    return {b:self.bx(self.sb(M2_HI,self.ba(w256 if b==0 else self.sr(w256,b),M2_1)),M2_HI) for b in bits}
  def eval_ck4_b12(self,lo:int,hi:int,a1c5,na0,a1,nmaj,ck4,x32,ne7,st=None):
    ba,bo,bx,bn=self.ba,self.bo,self.bx,self.bn
    c_e5,c1,c2,cpa=(M256,0,0,0) if st is None else st;w8b={}
    for i in range(lo,hi):
      if i<=28:
        if i==0: e5i=bn(bx(a1c5[0],nmaj[0]));c_e5=bo(a1c5[0],nmaj[0])
        elif i in NM_C0: e5i=bx(a1c5[i],c_e5);c_e5=ba(a1c5[i],c_e5)
        elif i in NM_C1:
          if i==28: e5i=bx(a1c5[28],c_e5);c_e5=bo(a1c5[28],c_e5) # stores ~e5[28] directly for nvi[28]!
          else: e5i=bn(bx(a1c5[i],c_e5));c_e5=bo(a1c5[i],c_e5)
        else:
          p=bx(a1c5[i],nmaj[i]);e5i=bx(p,c_e5);c_e5=bo(ba(a1c5[i],nmaj[i]),ba(p,c_e5))
      ui=None if not ((OR_X32>>i)&1) else (a1[i] if ((AND_X32>>i)&1) else ba(a1[i],x32[i]))
      if i>=29: nvi_c,nvi=0,0
      elif i==28: nvi_c,nvi=-1,e5i
      elif not ((OR_NE7>>i)&1): nvi_c,nvi=1,M256
      else: nvi_c,nvi=-1,(bn(e5i) if ((AND_NE7>>i)&1) else bn(ba(ne7[i],e5i)))
      ai=ck4[i]
      if i>=28:
        if ui is None: s1i=bn(ai);c1n=ai if i<31 else 0
        else: s1i=bn(bx(ai,ui));c1n=bo(ai,ui) if i<31 else 0
      else:
        bi=na0[i]
        if ui is None: s1i=bx(ai,bi);c1n=ba(ai,bi) if i<31 else 0
        else: p1=bx(ai,bi);s1i=bx(p1,ui);c1n=bo(ba(ai,bi),ba(p1,ui)) if i<31 else 0
      if i==0: s2i,c2n=(bn(s1i),s1i) if nvi_c==1 else (bx(s1i,nvi),ba(s1i,nvi))
      elif nvi_c==0: s2i=bx(s1i,c1);c2n=ba(s1i,c1) if i<31 else 0
      elif nvi_c==1: s2i=bn(bx(s1i,c1));c2n=bo(s1i,c1) if i<31 else 0
      else: p2=bx(s1i,c1);s2i=bx(p2,nvi);c2n=bo(ba(s1i,c1),ba(p2,nvi)) if i<31 else 0
      if i==0: w8b[0]=s2i;cpan=0
      elif i==1: w8b[1]=bx(s2i,c2);cpan=ba(s2i,c2)
      elif i==31: w8b[31]=bx(bx(s2i,c2),cpa);cpan=0
      elif i in W8_USED: p3=bx(s2i,c2);w8b[i]=bx(p3,cpa);cpan=bo(ba(s2i,c2),ba(p3,cpa))
      else: cpan=bo(ba(s2i,c2),ba(cpa,bo(s2i,c2)))
      c1,c2,cpa=c1n,c2n,cpan
    return w8b,(c_e5,c1,c2,cpa)
  def check_ce5_f8_b12(self,c_e5_29:int,wbp:int,w,vmask:int)->int:
    ba,bo,bx,bn=self.ba,self.bo,self.bx,self.bn
    ok=bx(c_e5_29,wbp)
    c0=ba(ba(bx(w[1],w[18]),bx(w[9],w[30])),bx(w[0],w[28]))
    c1=ba(ba(bx(w[2],w[19]),bx(w[10],w[31])),bx(w[1],w[29]))
    d0=ba(ba(bn(w[11]),w[22]),w[26]);e0=ba(w[11],bn(bo(w[22],w[26])));d1=ba(ba(bn(w[12]),w[23]),w[27])
    h=ba(ba(ok,bo(ba(d0,c0),ba(ba(c0,e0),ba(d1,c1)))),vmask);self.cb(h!=0);return h
  def swar8_f7_step(self,cv0_v:int,a0_v:int,a1_v:int,a2_v:int,a3_v:int,c6_v:int,cE4_v:int,cW7_v:int):
    ba,bo,bx,bn,sr=self.ba,self.bo,self.bx,self.bn,self.sr
    m210=bo(ba(a2_v,a1_v),ba(a0_v,bo(a2_v,a1_v)))
    e3=self.swar8_sub32(self.swar8_add32(a3_v,cv0_v),self.swar8_add32(self.swar8_S0(a2_v),m210))
    m432=bo(ba(bcast8(A4),a3_v),ba(a2_v,bo(bcast8(A4),a3_v)))
    e5=self.swar8_sub32(self.swar8_add32(a1_v,bcast8(C5_BASE)),m432)
    e6=self.swar8_add32(a2_v,c6_v)
    m321=bo(ba(a3_v,a2_v),ba(a1_v,bo(a3_v,a2_v)))
    e4=self.swar8_sub32(self.swar8_add32(a0_v,cE4_v),m321)
    ch6=bx(e4,ba(e6,bx(e5,e4)))
    w7=self.swar8_sub32(self.swar8_sub32(cW7_v,self.swar8_add32(self.swar8_S1(e6),ch6)),e3)
    W29=sr(w7,29);w31=ba(W29,M8_4);nW=bn(W29)
    C=ba(ba(bn(bx(bx(sr(w7,1),sr(w7,12)),w31)),bx(bx(sr(w7,8),sr(w7,25)),w31)),bx(bx(sr(w7,14),sr(w7,18)),w31))
    hit=ba(ba(C,bo(ba(sr(C,1),bo(sr(C,2),sr(nW,1))),nW)),M8_1);self.cb(hit!=0);return hit,w7
  def step17_early_filter(self,cv,a0:int,a1:int,a2:int,a3:int,tgt72:int,s17_tbl):
    ld,ad,sb,ba,bo,bx,sl,sr,cb=self.ld,self.ad,self.sb,self.ba,self.bo,self.bx,self.sl,self.sr,self.cb
    r32=lambda x,n: ba(bo(sr(x,n),sl(x,32-n)),M32)
    S0v=lambda x: bx(bx(r32(x,2),r32(x,13)),r32(x,22))
    S1v=lambda x: bx(bx(r32(x,6),r32(x,11)),r32(x,25))
    s0v=lambda x: bx(bx(r32(x,7),r32(x,18)),sr(x,3))
    t2_0=(S0(cv[0])+maj(cv[0],cv[1],cv[2]))&M32
    e0=ba(ad(a0,(cv[3]-t2_0)&M32),M32)
    t2_1=ba(ad(S0v(a0),bx(cv[0]&cv[1],ba(a0,cv[0]^cv[1]))),M32)
    t1_1=ba(sb(a1,t2_1),M32);e1=ba(ad(cv[2],t1_1),M32)
    w1=ba(sb(sb(sb(t1_1,(cv[6]+K38[1])&M32),S1v(e0)),bx(cv[5],ba(e0,cv[4]^cv[5]))),M32)
    t2_2=ba(ad(S0v(a1),bo(ba(a1,a0),ba(cv[0],bo(a1,a0)))),M32)
    w2=ba(sb(sb(sb(sb(a2,t2_2),(cv[5]+K38[2])&M32),S1v(e1)),bx(cv[4],ba(e1,bx(e0,cv[4])))),M32)
    w17=ba(ad(ad(sb(ld(A3_TBL[A3_IDX_MAP[a3]]["cW10_s15"]),a2),s0v(w2)),w1),M32)
    rx17,cx17,e17_fm,e17_fv,a17_fm,a17_fv=s17_tbl[tgt72]
    e17=ba(ad(ld(rx17),w17),M32);a17=ba(ad(e17,ld(cx17)),M32)
    bad=bo(bx(ba(e17,ld(e17_fm)),ld(e17_fv)),bx(ba(a17,ld(a17_fm)),ld(a17_fv)))
    r9=ba(bx(bx(sr(a17,9),sr(a17,20)),1),1);r6=ba(bx(sr(a17,6),sr(a17,18)),1);r8=ba(bx(bx(sr(a17,8),sr(a17,17)),1),1)
    ok=cb(bo(bad,bo(bo(r9,r6),r8))==0);ad(0,1);return ok,w17
def make_cv_sc_b12(cv):
  t2_0=(S0(cv[0])+maj(cv[0],cv[1],cv[2]))&M32;c0_e0=(cv[3]-t2_0)&M32
  c0_w0=(-t2_0-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K38[0])&M32
  cv_g_k1=(cv[6]+K38[1])&M32;s1w14=(s1(WX0[14])+C_W9_BASE0+c0_w0)&M32
  return {"c0_e0":c0_e0,"c0_e0_20":c0_e0&0xFFFFF,"hi4_sh3":((c0_e0>>28)&0xF)<<3,"cv_ab":cv[0]&cv[1],"cv_axb":cv[0]^cv[1],"cv_f":cv[5],"cv_exf":cv[4]^cv[5],"cv_ab12":(cv[0]&cv[1])&0xFFF,"cv_axb12":(cv[0]^cv[1])&0xFFF,"cv_f12":cv[5]&0xFFF,"cv_exf12":(cv[4]^cv[5])&0xFFF,"cv_g_k1":cv_g_k1,"s1w14_cw9_w0":s1w14,"base_c":(0xC0E-s1w14+cv_g_k1)&0xFFF}
def build_c20_tables_b12(c0_e0:int,c20:int):
  ke=((c0_e0>>20)&0xFF)+c20;ep=[0]*8;c28=0
  for l in range(256):
    s=l+ke;v=s&0xFF
    for b in range(8):
      if (v>>b)&1: ep[b]|=1<<l
    if s>=256: c28|=1<<l
  h0=(c0_e0>>28)&0xF;dh=h0^((h0+1)&0xF)
  rA=[LANE_BITS[i+2] if i<=5 else (0 if i==6 else LANE_BITS[i-7]) for i in range(12)];rB=[0]*12
  for i in range(3): rB[i]=ep[i+5]
  for i in range(3,7): rB[i]=c28 if ((dh>>(i-3))&1) else 0
  for i in range(9,12): rB[i]=ep[i-9]
  st,ct=[],[]
  for i in range(12):
    sr_,cr_=[],[]
    for idx in range(8):
      a=((~rA[i])&M256) if ((idx>>2)&1) else rA[i];b=((~rB[i])&M256) if ((idx>>1)&1) else rB[i];c=M256 if (idx&1) else 0
      sr_.append((a^b^c)&M256);cr_.append((a&b)|(c&(a|b)))
    st.append(sr_)
    if i<11: ct.append(cr_)
  return st,ct
def scalar_a0_b12(a0:int,sc):
  e0=(a0+sc["c0_e0"])&M32;t2_1=(S0(a0)+(sc["cv_ab"]^(a0&sc["cv_axb"])))&M32
  c1=(-t2_1-sc["cv_g_k1"]-S1(e0)-(sc["cv_f"]^(e0&sc["cv_exf"])))&M32
  x=(sc["s1w14_cw9_w0"]+a0+c1)&M32;res=RES_LUT_B12.get(x&0xFFF)
  return (res is not None),res,x,c1
def build_rep_k1_bucket():
  by_lo:dict[tuple[int,int],list[tuple[int,int]]]={}
  for ai,a2 in K1_REP_BKT: by_lo.setdefault((ai,a2&0x1FFFFF),[]).append((ai,a2))
  grps=[]
  for gvs in by_lo.values():
    gvs.sort(key=lambda e:e[1])
    grps.append((0 if any((e[1]^gvs[0][1]) in (0x200000,0x6200000,0x2200000) for e in gvs[1:]) else 1,gvs[0][0],gvs[0][1],gvs))
  grps.sort();layers=[[None]*128 for _ in range(4)];masks=[0,0,0,0]
  def ef(ai,a2):
    at=A3_TBL[ai];a3=at["a3"];e7x=at["e7x"];e6=(a2+at["c6"])&M32
    e5_top_pass=(((e6>>29)+1)&7)<<29;s_top=((~e7x)&M32)&e5_top_pass
    ck4_base=(at["cW8_eff"]-at["cE4_base"]+(a3&a2)-(e7x&e6)+2)&M32
    ck4_f=(ck4_base+(((~s_top)&M32)&0xE0000000))&M32
    return (a3,a2,(~maj(A4,a3,a2))&M32,ck4_f,a3^a2,(~e7x)&M32,(e6>>29)&7)
  for gi,(_,_,_,gvs) in enumerate(grps):
    a2_0=gvs[0][1];layers[0][gi]=ef(*gvs[0]);masks[0]|=1<<gi
    for ai,a2 in gvs[1:]:
      dx=a2^a2_0;li=1 if dx in (0x6000000,0x2000000) else (2 if dx==0x200000 else 3)
      layers[li][gi]=ef(ai,a2);masks[li]|=1<<gi
  pk=lambda ly,fi,bits,w:{b:sum((1<<gi) for gi in range(w) if ly[gi] is not None and ((ly[gi][fi]>>b)&1)) for b in bits}
  return {"n_grp":len(grps),"n_l2":sum(1 for g in range(64) if layers[2][g] is not None),"masks":masks,"raw":layers,
    "L0_nm":pk(layers[0],2,NM_VB,128),"L0_ck":pk(layers[0],3,range(32),128),"L0_x3":pk(layers[0],4,X32_VB,128),"L0_n7":pk(layers[0],5,NE7_VB,128),
    "L1_nm":pk(layers[1],2,[b for b in NM_VB if b>=25],128),"L1_ck":pk(layers[1],3,range(25,32),128),"L1_x3":pk(layers[1],4,[b for b in X32_VB if b>=25],128),
    "L2_nm":pk(layers[2],2,[b for b in NM_VB if b>=21],64),"L2_ck":pk(layers[2],3,range(21,32),64),"L2_x3":pk(layers[2],4,[b for b in X32_VB if b>=21],64),
    "L3_nm":pk(layers[3],2,[b for b in NM_VB if b>=25],64),"L3_ck":pk(layers[3],3,range(25,32),64),"L3_x3":pk(layers[3],4,[b for b in X32_VB if b>=25],64)}
def check_exact_ledger(ops_a0_256:int,ops_cand_8:int,ops_fetch_1:int,ops_prb_256:int,ops_maj_1:int,ops_k4_32:int,ops_f7_8:int,ops_step17:int):
  C38=2728
  n_a0=268435456;n_res=Decimal("1048565.4");n_cand=Decimal("9437088.8");n_prb=Decimal("6137734.3")
  n_f9=Decimal("967520.4");n_k4e=Decimal("200022995.4");n_f8=Decimal("2811757.4");n_good=Decimal("188037.34")
  g_lcb99=Decimal("187369.91")
  ops_k4_e=Decimal(ops_k4_32)/Decimal(32*336) # conservative (336 < 342.0 average!)
  ops_3b=Decimal(ops_step17)+Decimal(3106)/Decimal(1<<17)
  flush_cv=16*(ops_k4_32//8)+ops_prb_256 # 16 buckets x 4-surv partial flush + 1 probe batch flush
  scan_ops=(Decimal(n_a0//256)*Decimal(ops_a0_256)+n_res*Decimal(62)+n_cand*Decimal(ops_cand_8+4)/Decimal(8)
    +n_prb*(Decimal(ops_fetch_1)+Decimal(ops_prb_256)/Decimal(256))
    +n_f9*Decimal(ops_maj_1+12)+n_k4e*ops_k4_e+n_f8*(Decimal(ops_f7_8)/Decimal(8)+Decimal(12))
    +n_good*ops_3b+Decimal(flush_cv))
  fb_fixed=2800 # 1 block compress + CV scalar setup
  vmax_cv=(1<<28)*(1+62+9*(3+ops_fetch_1+32+9*(ops_maj_1+12+348*(3+31+ops_step17+3106))))+flush_cv
  q3r=Decimal(2)**Decimal(Q3R_LOG2_MODEL)
  bonf=Decimal(1)-(Decimal(2)**Decimal("-5.1"))/Decimal(2)
  eps=Decimal(1)/Decimal(64);p_cap_bound=Decimal("0.0001")
  lam=-(Decimal(1)-(Decimal("0.39")+p_cap_bound+Decimal(2)**Decimal(-60))).ln()
  n_fb=int(lam/(g_lcb99*q3r*bonf))+1
  actual_p_cap=(Decimal(n_fb)*Decimal(vmax_cv)*scan_ops)/((eps*Decimal(n_fb)*scan_ops)**2)
  assert actual_p_cap<p_cap_bound
  v_max_ops=int(Decimal(n_fb)*scan_ops*(Decimal(1)+eps))+1
  utab_once_ops=(1<<20)*64+28416*5
  tot_ops=((1<<65)+n_fb+6)*C38+n_fb*fb_fixed+v_max_ops+vmax_cv+utab_once_ops+(1<<32)*340+262144+1600
  t_log2=float((Decimal(tot_ops)/Decimal(C38)).ln()/Decimal(2).ln())
  mem_bytes=909312+31872+11808+5120+8192+6400+5824+65536
  return (mem_bytes<=1048576 and t_log2<=Q3R_TIME_TARGET),t_log2,mem_bytes,float(scan_ops),float(ops_k4_e)
def verify_lemma31_and_71()->bool:
  def rk(vs):
    b=[]
    for v in vs:
      x=v
      for e in b:
        if (x^e)<x: x^=e
      if x: b.append(x);b.sort(reverse=True)
    return len(b)
  if rk([s0(1<<b) for b in range(32)])!=32: return False
  for xv,mx in ((0x01808000,4),(0x01818000,4)):
    fl=[b for b in range(32) if (xv>>b)&1];ob=[b for b in range(32) if (S1(xv)>>b)&1];fm=sum(1<<b for b in fl)
    ff=[16&~fm,(1<<18)&~fm]+[(((1<<((j+6)%32))|(1<<((j+11)%32))|(1<<((j+25)%32)))&~fm) for j in ob]
    if rk(ff)!=len(ff): return False
    cnt={}
    for sm in range(1<<len(ob)):
      sv=sum((1<<ob[i]) if ((sm>>i)&1) else -(1<<ob[i]) for i in range(len(ob)))
      for c4 in (0,16):
        for c18 in (0,1<<18): v=(sv+c4+c18)&M32;cnt[v]=cnt.get(v,0)+1
    if max(cnt.values())>mx: return False
  return True
def verify_phase_a_bounded_cdcl()->bool:
  def run_cdcl(nvars:int,vals:list[int],pol:list[int],rcap:int,op_cap:int,chk):
    ring:list[list[tuple[int,int]]]=[];rhead=ev=cf=ops=lvl=0;tr:list[tuple[int,int]]=[];dm=[0]*(nvars+1)
    while True:
      prop,cc=True,False
      while prop and not cc:
        prop=False
        for cl in ring:
          ops+=32+24*len(cl)
          if ops>=op_cap: return False,True,cf,ev,ops,len(ring)
          sat=False;uc=0;ul=(0,0)
          for v,p in cl:
            vv=vals[v]
            if vv==p: sat=True;break
            if vv<0: uc+=1;ul=(v,p)
          if sat: continue
          if uc==0: cc=True;break
          if uc==1: vals[ul[0]]=ul[1];tr.append(ul);prop=True;ops+=32
      ok,cost=(False,0) if cc else chk(vals);ops+=cost
      if ops>=op_cap: return False,True,cf,ev,ops,len(ring)
      if not ok:
        cf+=1
        if lvl==0: return False,False,cf,ev,ops,len(ring)
        nc=[(tr[dm[l]][0],tr[dm[l]][1]^1) for l in range(max(1,lvl-13),lvl+1)]
        fv,fval=tr[dm[lvl]][0],tr[dm[lvl]][1]^1
        if len(ring)<rcap: ring.append(nc)
        else: ring[rhead%rcap]=nc;ev+=1
        rhead+=1;cut=dm[lvl];ops+=128+32*len(nc)+16*(len(tr)-cut)
        while len(tr)>cut: vals[tr.pop()[0]]=-1
        lvl-=1;vals[fv]=fval;tr.append((fv,fval));continue
      pick=next((v for v in range(nvars) if vals[v]<0),-1);ops+=12*(pick+1 if pick>=0 else nvars)+64
      if ops>=op_cap: return False,True,cf,ev,ops,len(ring)
      if pick<0: return True,False,cf,ev,ops,len(ring)
      lvl+=1;dm[lvl]=len(tr);vals[pick]=pol[pick];tr.append((pick,pol[pick]))
  s_ok,s_hit,_,s_ev,s_ops,s_rl=run_cdcl(16,[-1]*16,[0]*16,16,250000,lambda v:(True,256) if any(x<0 for x in v[:8]) else (sum(v[:8])==9,512))
  if s_ok or not s_hit or s_ev<=0 or s_rl>16 or s_ops>250000+131072: return False
  axr,exr=list(AX0[:20]),list(EX0[:20])
  axor=[AX0[r+4]^AY0[r+4] for r in range(26)];exor=[EX0[r+4]^EY0[r+4] for r in range(26)];wxor=[WX0[r]^WY0[r] for r in range(16)]
  unp=[(0,11,2),(0,12,4),(1,0,1),(1,0,9),(1,1,3),(1,1,11),(1,2,5),(1,2,13)]
  pol=[(((exr[k] if ie else axr[k])>>b)&1)^1 for ie,k,b in unp];em=[]
  def a2_chk(v):
    ax,ex=axr[:],exr[:]
    for i,(ie,k,b) in enumerate(unp):
      if v[i]>=0:
        if ie: ex[k]=(ex[k]&~(1<<b))|(v[i]<<b)
        else: ax[k]=(ax[k]&~(1<<b))|(v[i]<<b)
    if v[0]>=0 and v[1]>=0:
      for r in (7,8):
        if ax[r+4]!=((ex[r+4]-ax[r]+S0(ax[r+3])+maj(ax[r+3],ax[r+2],ax[r+1]))&M32): return False,2048
    if any(x<0 for x in v): return True,2048
    wx,wy=[0]*16,[0]*16
    for r in range(16):
      t1x=(ex[r+4]-ax[r])&M32
      if ax[r+4]!=((t1x+S0(ax[r+3])+maj(ax[r+3],ax[r+2],ax[r+1]))&M32): return False,10240
      wx[r]=(t1x-ex[r]-S1(ex[r+3])-ch(ex[r+3],ex[r+2],ex[r+1])-K38[r])&M32
      ay=[(ax[r+d]^axor[r+d-4]) if r+d>=11 else ax[r+d] for d in range(5)]
      ey=[(ex[r+d]^exor[r+d-4]) if r+d>=11 else ex[r+d] for d in range(5)]
      t1y=(ey[4]-ay[0])&M32
      if ay[4]!=((t1y+S0(ay[3])+maj(ay[3],ay[2],ay[1]))&M32): return False,10240
      wy[r]=(t1y-ey[0]-S1(ey[3])-ch(ey[3],ey[2],ey[1])-K38[r])&M32
      if (wx[r]^wy[r])!=wxor[r]: return False,10240
    cv=(ax[3],ax[2],ax[1],ax[0],ex[3],ex[2],ex[1],ex[0]);mx,my=tuple(wx),tuple(wy)
    if mx==my: return False,26624
    wfx,_,_,ox=trace38(cv,mx);wfy,_,_,oy=trace38(cv,my)
    if ox!=oy or any(wfx[r]!=wfy[r] for r in (0,1,2,3,4,5,6,12,13,14,17,18,19,20,21,22,24,26,27,37)): return False,26624
    em.append((cv,mx,my,ox));return True,26624
  e_ok,e_hit,e_cf,e_ev,e_ops,e_rl=run_cdcl(len(unp),[-1]*len(unp),pol,16,10000000,a2_chk)
  if not (e_ok and not e_hit and e_cf>=60 and e_ev>=40 and e_rl<=16 and e_ops<=10000000 and len(em)==1): return False
  ecv,emx,emy,_=em[0];ewx,eax,eex,_=trace38(ecv,emx);_,eay,eey,_=trace38(ecv,emy)
  c5b=(eax[9]-S0(eax[8]))&M32;cw9b=(eex[13]-eax[9]-c5b-S1(eex[12])-K38[9])&M32
  rx16=(eax[16]+eex[16]+S1(eex[19])+ch(eex[19],eex[18],eex[17])+K38[16])&M32
  return bool(eax[8:20]==AX0[8:20] and eex[12:20]==EX0[12:20] and eey[12:20]==EY0[12:20] and ewx[12:16]==WX0[12:16] and eax[20]==eay[20] and eex[20]!=eey[20] and c5b==C5_BASE and cw9b==C_W9_BASE0 and rx16==RX16 and ((eey[20]-eex[20])&M32)==DE16)
def verify_h3_within_cv(rng:ShakeRng):
  w17s=set()
  for ci,a0,a1,a2,a3,_ in LIVE_PAIRS_32:
    cv=compress38(FIPS_IV,make_live_b0(ci));mx,_=step2_reconstruct(cv,a0,a1,a2,a3);w17s.add(trace38(cv,mx)[0][17])
  if len(w17s)!=len(LIVE_PAIRS_32): return False,0,0,0.0,0.0
  hs=hc=ohs=tc=0
  for ci,a0,a1,_,_,_ in LIVE_PAIRS_32[:8]:
    cv=compress38(FIPS_IV,make_live_b0(ci));cw=set();vecs=[];outs=[]
    for a3r,a2r,_,_ in K4_T10_REPS:
      mx,my=step2_reconstruct(cv,a0,a1,a2r,a3r);wx,_,_,ox=trace38(cv,mx);_,_,_,oy=trace38(cv,my)
      if ox==oy and mx!=my: tc+=1
      cw.add(wx[17]);vecs.append(wx[17:22]);outs.append(ox)
    if len(cw)!=len(K4_T10_REPS): return False,0,0,0.0,0.0
    for i in range(len(vecs)):
      for j in range(i+1,len(vecs)):
        hs+=sum((vecs[i][k]^vecs[j][k]).bit_count() for k in range(5))
        ohs+=sum((outs[i][k]^outs[j][k]).bit_count() for k in range(8));hc+=1
  mhd,ohd=hs/max(1,hc),ohs/max(1,hc);xc=xr=chk=0
  for idx in range(512):
    a3r,a2r,_,_=K4_T10_REPS[idx%10];a0c,a1c=(AX0[4],AX0[5]) if idx<10 else (rng.u32(),rng.u32())
    mx,my=step2_reconstruct(P8_CV,a0c,a1c,a2r,a3r)
    if mx==P8_MX and my==P8_MY: continue
    chk+=1;_,ax,ex,ox=trace38(P8_CV,mx);_,ay,ey,oy=trace38(P8_CV,my)
    if ax[20]==ay[20] and ex[20] in HEADS9_ALL72 and ((ey[20]-ex[20])&M32)==DE16: xr+=1
    if ox==oy and mx!=my: xc+=1
  return (tc==0 and xc==0 and xr<=2 and 60.0<=mhd<=100.0 and 100.0<=ohd<=156.0 and chk>=510),chk,xc,mhd,ohd
def build_step17_tbl():
  s17=[];bad=0
  for h in HEADS9_E16:
    for o in OFFS8:
      e16=(h+o)&M32;a16=(e16+CX16)&M32
      rx=(AX0[17]+EX0[17]+S1(e16)+ch(e16,EX0[19],EX0[18])+K38[17])&M32
      ry=(AY0[17]+EY0[17]+S1((e16+DE16)&M32)+ch((e16+DE16)&M32,EY0[19],EY0[18])+K38[17])&M32
      cx=(-AX0[17]+S0(a16)+maj(a16,AX0[19],AX0[18]))&M32
      cy=(-AY0[17]+S0(a16)+maj(a16,AY0[19],AY0[18]))&M32
      if ((ry-rx)&M32)!=0 or ((cy-cx)&M32)!=0xE0000000: bad+=1
      s17.append((rx,cx,CE17[0]|(1<<18)|(1<<4),CE17[1]|(e16&((1<<18)|(1<<4))),(1<<29)|(1<<15)|(1<<16)|(1<<23)|(1<<25),(1<<29)|(a16&((1<<15)|(1<<23)|(1<<25)))|((a16^(1<<16))&(1<<16))))
  return s17,bad
def run_online_experiment(req:dict)->list[dict]:
  exp_id=req["experiment_id"];trials_out=[];t1_extra={}
  for row in req["trials"]:
    t,seed=row["trial"],row["seed"]
    if t>=8: trials_out.append({"trial":t,"message_a_hex":None,"message_b_hex":None});continue
    rng=ShakeRng(f"{exp_id}:t{t}",seed);mm=0;obs:dict[str,int|float]={}
    if t==0:
      if OUTX0!=OUTY0 or P8_MX==P8_MY: mm+=1
      for x12 in range(4096):
        fast=(((0xC0E-x12)&0xBF8)==0);truth=(x12 in RES_LUT_B12)
        if fast!=truth: mm+=1
      vmu=WordRAM256()
      for _ in range(32):
        us,ys=[rng.u32() for _ in range(8)],[rng.u32() for _ in range(8)]
        if unpack8(vmu.swar8_add32(pack8(us),pack8(ys)))!=[(a+b)&M32 for a,b in zip(us,ys)]: mm+=1
        if unpack8(vmu.swar8_sub32(pack8(us),pack8(ys)))!=[(a-b)&M32 for a,b in zip(us,ys)]: mm+=1
        m20=rng.below(1<<20);ug=0
        for b in range(20):
          if (m20>>b)&1: ug^=GF2_B12[b]
        yg=(s0(ug)-ug)&M32
        if (yg&0xFFF)!=0: mm+=1
        ur,c29g=recover_u9_scalar(yg,pack_u9(ug))
        c29r=(((ug&0x1FFFFFFF)+(yg&0x1FFFFFFF))>>29)&1
        if ur!=ug or c29g!=c29r: mm+=1
      vmc=WordRAM256();wfs,Xs=[rng.u32() for _ in range(8)],[rng.u32() for _ in range(8)]
      Ytv,biv,okv=vmc.swar8_cand_b12(pack8(wfs),pack8(Xs));ops_cand_8=vmc.ops
      for i in range(8):
        yt=(wfs[i]-Xs[i])&M32;bi=((yt>>12)-W_START)&0x1FFFF
        if unpack8(Ytv)[i]!=yt or unpack8(biv)[i]!=bi or ((unpack8(okv)[i]>>17)&1)!=int(bi<U_BKTS): mm+=1
      vmf=WordRAM256();vmf.swar_fetch_b12_one(rng.u256(),1,rng.u32(),rng.below(4),rng.u32());ops_fetch_1=vmf.ops
      s17,s17_bad=build_step17_tbl()
      if s17_bad!=0: mm+=1
      live_ok=ops_step17=0
      for ci,a0,a1,a2,a3,e16 in LIVE_PAIRS_32:
        cv=compress38(FIPS_IV,make_live_b0(ci));mx,my=step2_reconstruct(cv,a0,a1,a2,a3)
        wx,ax,ex,_=trace38(cv,mx);wy,ay,ey,_=trace38(cv,my)
        good=(mx!=my and ex[20]==e16 and e16 in HEADS9_ALL72 and ax[20]==ay[20] and ((ey[20]-ex[20])&M32)==DE16
              and all(ax[r+4]==AX0[r+4] and ay[r+4]==AY0[r+4] for r in range(7,16))
              and all(ex[r+4]==EX0[r+4] and ey[r+4]==EY0[r+4] for r in range(8,16))
              and all(wx[r]==wy[r] for r in (17,18,19,20,21,22,24,26))
              and ((wy[23]-wx[23])&M32)==0xFE808000 and (((s0(wy[10])-s0(wx[10]))&M32) in T10_FSET))
        if good: live_ok+=1
        else: mm+=1
        vms=WordRAM256();_,w17g=vms.step17_early_filter(cv,a0,a1,a2,a3,HEADS9_MAP[e16],s17);ops_step17=vms.ops
        if w17g!=wx[17]: mm+=1
      vmp8=WordRAM256();okp8,w17p8=vmp8.step17_early_filter(P8_CV,AX0[4],AX0[5],AX0[6],AX0[7],HEADS9_MAP[EX0[20]],s17)
      if not okp8 or w17p8!=WX0[17]: mm+=1
      ci,a0,a1,a2,a3,e16=LIVE_PAIRS_32[0];cv0=compress38(FIPS_IV,make_live_b0(ci));sc0=make_cv_sc_b12(cv0)
      hit0,rp0,xsc,c1sc=scalar_a0_b12(a0,sc0);ut=(a1+c1sc)&M32;yt0=(s0(ut)-ut)&M32
      if (not hit0) or ((yt0&0xFFF)!=0): mm+=1
      oi0,p20=rp0;ft=fib_of(a2,a3);Yt_live=(e16-RX16-(COSET_B29+2*p20)-xsc)&M32
      c5_2b_live=(((C5_BASE-c1sc)&M32)>>29)&3;A_live=(C_W9_BASE0+COSET_B29+2*p20+c1sc)&M32
      prb_cnt=[rng.below(10) for _ in range(256)];prb_cnt[0]=5
      prb_yt=[rng.u32() for _ in range(256)];prb_yt[0]=Yt_live
      prb_c5=[rng.below(4) for _ in range(256)];prb_c5[0]=c5_2b_live
      prb_A=[rng.u32() for _ in range(256)];prb_A[0]=A_live
      prb_u=[[0]*9 for _ in range(256)]
      for l in range(256):
        yl=prb_yt[l]&0x1FFFF000
        for s in range(9):
          if l==0 and s==2: prb_u[l][s]=ut
          else:
            m20=rng.below(1<<20);ug=0
            for b in range(20):
              if (m20>>b)&1: ug^=GF2_B12[b]
            prb_u[l][s]=ug
            if s==0 and l>0: prb_yt[l]=(s0(ug)-ug)&M32
      for l in range(1,256):
        u_ok=prb_u[l][0];y_ok=(s0(u_ok)-u_ok)&M32
        prb_yt[l]=(y_ok&0x1FFFF000)|(rng.below(8)<<29)
        for s in range(1,9): prb_u[l][s]=u_ok
      for s in range(9):
        if s!=2: prb_u[0][s]=ut
      w0_32,w1_32,w2_32,wy_32,wA_32=[0]*32,[0]*32,[0]*32,[0]*32,[0]*32
      for l in range(256):
        b85=prb_cnt[l]
        for s in range(9): b85|=pack_u9(prb_u[l][s])<<(4+9*s)
        w0v=b85&M32;w1v=(b85>>32)&M32;w2v=b85>>64;wyv=(prb_yt[l]>>12)|(prb_c5[l]<<20)
        g,r=l>>5,l&31
        w0_32[r]|=w0v<<(32*g);w1_32[r]|=w1v<<(32*g);w2_32[r]|=w2v<<(32*g)
        wy_32[r]|=wyv<<(32*g);wA_32[r]|=prb_A[l]<<(32*g)
      vmr=WordRAM256();shits,sk,su=vmr.bs256_probe_recover_u9_f9(w0_32,w1_32,w2_32,wy_32,wA_32);ops_prb_256=vmr.ops
      for s in range(9):
        for l in range(256):
          ug=prb_u[l][s];yg=(s0(ug)-ug)&M32;kref=((prb_yt[l]>>29)-(yg>>29))&7
          urec=sum(((su[s][b]>>l)&1)<<b for b in range(32))
          krec=((sk[s][0]>>l)&1)|(((sk[s][1]>>l)&1)<<1)|(((sk[s][2]>>l)&1)<<2)
          u2ok=((((ug>>29)+prb_c5[l]+(kref&1))&3)!=3)
          w9ref=(prb_A[l]+(kref<<29)-ug)&M32
          href=int(s<prb_cnt[l] and 2<=kref<=5 and u2ok and pass_f9(w9ref))
          if urec!=ug or krec!=kref or ((shits[s]>>l)&1)!=href: mm+=1
      if not (shits[2]&1): mm+=1
      vmm=WordRAM256();ok_m,kbi_m,a1_m,a1c5_m,wb_m=vmm.maj_lo29_prefilter_one(ut,c1sc,(ft>>29)-2,p20);ops_maj_1=vmm.ops
      if not ok_m or a1_m!=a1: mm+=1
      bkt=build_rep_k1_bucket();vmk=WordRAM256()
      p0nm={b:vmk.rep128(v) for b,v in bkt["L0_nm"].items()};p0ck={b:vmk.rep128(v) for b,v in bkt["L0_ck"].items()}
      p0x3={b:vmk.rep128(v) for b,v in bkt["L0_x3"].items()};p0n7={b:vmk.rep128(v) for b,v in bkt["L0_n7"].items()}
      p1nm={b:vmk.rep128(v) for b,v in bkt["L1_nm"].items()};p1ck={b:vmk.rep128(v) for b,v in bkt["L1_ck"].items()}
      p1x3={b:vmk.rep128(v) for b,v in bkt["L1_x3"].items()}
      pm0,pm1=vmk.rep128(bkt["masks"][0]),vmk.rep128(bkt["masks"][1])
      p2nm={b:vmk.rep64(v) for b,v in bkt["L2_nm"].items()};p2ck={b:vmk.rep64(v) for b,v in bkt["L2_ck"].items()};p2x3={b:vmk.rep64(v) for b,v in bkt["L2_x3"].items()}
      p3nm={b:vmk.rep64(v) for b,v in bkt["L3_nm"].items()};p3ck={b:vmk.rep64(v) for b,v in bkt["L3_ck"].items()};p3x3={b:vmk.rep64(v) for b,v in bkt["L3_x3"].items()}
      p2n7={b:vmk.m64(v,v) for b,v in p0n7.items()};pm2,pm3=vmk.rep64(bkt["masks"][2]),vmk.rep64(bkt["masks"][3])
      for bidx in range(8):
        chs=[]
        for pi in range(2):
          a02,a12,a1c52,wb2=[],[],[],[]
          for sj in range(2):
            a0v=rng.u32()&0x0FFFFFFF
            wbv=rng.below(2);lo29v=rng.u32()&0x1FFFFFFF
            a1c5v=((1+wbv)<<29)|lo29v;a1v=(a1c5v-C5_BASE)&M32
            a02.append(a0v);a12.append(a1v);a1c52.append(a1c5v);wb2.append(wbv)
          wa0=vmk.ld(a02[0]|(a02[1]<<128));wa1=vmk.ld(a12[0]|(a12[1]<<128))
          wa1c5=vmk.ld(a1c52[0]|(a1c52[1]<<128));wwb=vmk.ld(wb2[0]|(wb2[1]<<128))
          wna0=vmk.bn(wa0);a1c5p=vmk.w2_planes(wa1c5,range(29));na0p=vmk.w2_planes(wna0,range(28))
          a1p=vmk.w2_planes(wa1,A1_USED);wbp=vmk.w2_planes(wwb,(0,))[0]
          w0l,st21=vmk.eval_ck4_b12(0,21,a1c5p,na0p,a1p,p0nm,p0ck,p0x3,p0n7)
          w0m,st25=vmk.eval_ck4_b12(21,25,a1c5p,na0p,a1p,p0nm,p0ck,p0x3,p0n7,st21)
          w0h,st0e=vmk.eval_ck4_b12(25,32,a1c5p,na0p,a1p,p0nm,p0ck,p0x3,p0n7,st25)
          h0=vmk.check_ce5_f8_b12(st0e[0],wbp,{**w0l,**w0m,**w0h},pm0)
          w1h,st1e=vmk.eval_ck4_b12(25,32,a1c5p,na0p,a1p,p1nm,p1ck,p1x3,p0n7,st25)
          h1=vmk.check_ce5_f8_b12(st1e[0],wbp,{**w0l,**w0m,**w1h},pm1)
          chs.append((a02,a12,a1c5p,na0p,a1p,wbp,w0l,st21,h0,h1))
        Ac,Bc=chs[0],chs[1]
        ma1c5={b:vmk.m64(Ac[2][b],Bc[2][b]) for b in range(21,29)};mna0={b:vmk.m64(Ac[3][b],Bc[3][b]) for b in range(21,28)}
        ma1={b:vmk.m64(Ac[4][b],Bc[4][b]) for b in A1_USED if b>=21};mwb=vmk.m64(Ac[5],Bc[5])
        mst21=tuple(vmk.m64(Ac[7][k],Bc[7][k]) for k in range(4))
        mwlo={b:vmk.m64(Ac[6][b],Bc[6][b]) for b in (0,1,2,9,10,11,12,18,19)}
        w2m,st252=vmk.eval_ck4_b12(21,25,ma1c5,mna0,ma1,p2nm,p2ck,p2x3,p2n7,mst21)
        w2h,st2e=vmk.eval_ck4_b12(25,32,ma1c5,mna0,ma1,p2nm,p2ck,p2x3,p2n7,st252)
        h2m=vmk.check_ce5_f8_b12(st2e[0],mwb,{**mwlo,**w2m,**w2h},pm2)
        w3h,st3e=vmk.eval_ck4_b12(25,32,ma1c5,mna0,ma1,p3nm,p3ck,p3x3,p2n7,st252)
        h3m=vmk.check_ce5_f8_b12(st3e[0],mwb,{**mwlo,**w2m,**w3h},pm3);vmk.ad(0,1);vmk.cb(True);vmk.ad(0,1)
        if bidx<2:
          for si in range(2):
            a02,a12,h0,h1=chs[si][0],chs[si][1],chs[si][8],chs[si][9]
            for sj in range(2):
              for gi in range(bkt["n_grp"]):
                for li in range(4):
                  ef=bkt["raw"][li][gi]
                  got=((h0 if li==0 else h1)>>(128*sj+gi))&1 if li<2 else (((h2m if li==2 else h3m)>>(128*sj+64*si+gi))&1 if gi<64 else 0)
                  if ef is None:
                    if got!=0: mm+=1
                  else:
                    a3k,a2k=ef[0],ef[1];atk=A3_TBL[A3_IDX_MAP[a3k]];e6k=(a2k+atk["c6"])&M32
                    e5k=(a12[sj]+C5_BASE-maj(A4,a3k,a2k))&M32;e4k=(a02[sj]+atk["cE4_base"]-maj(a3k,a2k,a12[sj]))&M32
                    if got!=int((((e5k>>29)-(e6k>>29))&7)==1 and pass_f8((atk["cW8_eff"]-e4k-ch(atk["e7x"],e6k,e5k))&M32)): mm+=1
      ops_k4_32=vmk.ops
      vmf7=WordRAM256()
      a07=[a0]+[rng.u32()&0x0FFFFFFF for _ in range(7)];a17=[a1]+[rng.u32() for _ in range(7)]
      a27=[a2]+[rng.u32() for _ in range(7)];a37=[a3]+[TOP4_A3[rng.below(4)] for _ in range(7)]
      c67=[A3_TBL[A3_IDX_MAP[x]]["c6"] for x in a37];ce7=[A3_TBL[A3_IDX_MAP[x]]["cE4_base"] for x in a37];cw7=[A3_TBL[A3_IDX_MAP[x]]["cW7_a3"] for x in a37]
      hf7,w7v=vmf7.swar8_f7_step(bcast8(cv0[0]),pack8(a07),pack8(a17),pack8(a27),pack8(a37),pack8(c67),pack8(ce7),pack8(cw7));ops_f7_8=vmf7.ops
      for j in range(8):
        e3=(a37[j]+cv0[0]-S0(a27[j])-maj(a27[j],a17[j],a07[j]))&M32;e5=(a17[j]+C5_BASE-maj(A4,a37[j],a27[j]))&M32
        e6=(a27[j]+c67[j])&M32;e4=(a07[j]+ce7[j]-maj(a37[j],a27[j],a17[j]))&M32
        w7r=(cw7[j]-S1(e6)-ch(e6,e5,e4)-e3)&M32
        if ((w7v>>(32*j))&M32)!=w7r or ((hf7>>(32*j))&1)!=int(pass_f7(w7r)): mm+=1
      if not (hf7&1): mm+=1
      vma0_t=WordRAM256();st_t,ct_t=build_c20_tables_b12(sc0["c0_e0"],0);vma0_t.bs256_a0_b12_straightline(sc0,0,st_t,ct_t);ops_a0_256=vma0_t.ops
      led_ok,t_cert,mem_b,scan_ops_f,k4_e_f=check_exact_ledger(ops_a0_256,ops_cand_8,ops_fetch_1,ops_prb_256,ops_maj_1,ops_k4_32,ops_f7_8,ops_step17)
      l31=verify_lemma31_and_71();pa=verify_phase_a_bounded_cdcl();h3,_,h3x,mhd,ohd=verify_h3_within_cv(rng)
      if not (led_ok and l31 and pa and h3): mm+=1
      obs.update({"live_pairs_replayed":live_ok,"ops_a0_256":ops_a0_256,"ops_prb_256":ops_prb_256,"ops_k4_32":ops_k4_32,"ops_f7_8":ops_f7_8,"ops_step17":ops_step17,"ledger_time_log2":round(t_cert,5),"mem_bytes":mem_b,"lemma31_71_ok":int(l31),"phase_a_ok":int(pa),"h3_within_cv_ok":int(h3),"h3_cond_extra_coll":h3x})
      t1_extra={"ops_cand_8":ops_cand_8,"ops_fetch_1":ops_fetch_1,"ops_maj_1":ops_maj_1,"ops_k4_ent":round(k4_e_f,4),"scan_mops_cv":round(scan_ops_f/1e6,2),"h3_w_hd":round(mhd,2),"h3_out_hd":round(ohd,2)}
    vma=WordRAM256();ures=0
    for _ in range(32):
      w0,w1=rng.u256(),rng.u256()
      b0r=tuple((w0>>(32*i))&M32 for i in range(8))+tuple((w1>>(32*i))&M32 for i in range(8))
      scr=make_cv_sc_b12(compress38(FIPS_IV,b0r));alo=rng.u32()&0xFFFFF
      str_,ctr_=build_c20_tables_b12(scr["c0_e0"],(alo+scr["c0_e0_20"])>>20);ob=vma.ops
      hm=vma.bs256_a0_b12_straightline(scr,alo,str_,ctr_)
      if t==0 and (vma.ops-ob)!=obs["ops_a0_256"]: mm+=1
      for ln in range(256):
        ls,_,_,_=scalar_a0_b12(alo|(ln<<20),scr)
        if bool((hm>>ln)&1)!=ls: mm+=1
        if ls: ures+=1
    if t==0: obs.update({"uncond_res_pass":ures,"mismatches":mm})
    else:
      if t==1: obs.update(t1_extra)
      obs.update({"uncond_fbs":32,"uncond_a0":8192,"uncond_res_pass":ures,"ops_a0_256":vma.ops//32,"mismatches":mm})
    if mm==0:
      ci,a0,a1,a2,a3,_=LIVE_PAIRS_32[t];b0=make_live_b0(ci);mx,my=step2_reconstruct(compress38(FIPS_IV,b0),a0,a1,a2,a3)
      trials_out.append({"trial":t,"message_a_hex":(pack_words(b0)+pack_words(mx)).hex(),"message_b_hex":(pack_words(b0)+pack_words(my)).hex(),"observations":obs})
    else: trials_out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  return trials_out
def parse_cell(pat:str):
  fm=fv=xv=0
  for i,p in enumerate(pat):
    b=1<<(31-i)
    if p in "01un": fm|=b
    if p in "1u": fv|=b
    if p in "un": xv|=b
  return fm,fv,xv
def add_can_realize(fm:int,fv:int,xv:int,d:int)->bool:
  car=1
  for b in range(32):
    nxt=0;db=(d>>b)&1;fmb=(fm>>b)&1;fvb=(fv>>b)&1;xvb=(xv>>b)&1
    for k in (0,1):
      if not (car&(1<<k)) or (db^k)!=xvb: continue
      nxt|=1<<((fvb&db)|(fvb&k)|(db&k)) if fmb else (1<<(db&k))|(1<<(db|k))
    car=nxt
    if not car: return False
  return True
EQ_CELL=parse_cell("================================");CA17=parse_cell("==u=============================")
CE17=parse_cell("=0=======0====0====01=0=0=======");CE18=parse_cell("=0=======1===n1====1==1====n====")
CE19_C0=parse_cell("=======nn=======u===============");CE19_C4=parse_cell("=======nn======un===============")
CE20_C0=parse_cell("=======00====1==0==========1====");CE21_C0=parse_cell("==u=============================")
CE21_C1=parse_cell("=un=============================")
RELS_17=((0,17,9,0,17,20,1),(0,16,15,0,17,15,0),(0,17,6,0,17,18,0),(0,16,16,0,17,16,1),(0,16,23,0,17,23,0),(0,16,25,0,17,25,0),(0,17,8,0,17,17,1),(1,16,18,1,17,18,0),(1,16,4,1,17,4,0))
RELS_18=((1,18,0,1,18,13,0),(1,18,17,1,18,22,0),(1,18,5,1,18,23,1),(0,16,29,0,18,29,0),(1,18,9,1,18,23,0),(1,17,24,1,18,24,0),(1,17,23,1,18,23,0),(1,17,15,1,18,15,0))
RELS_20=((1,19,29,1,20,29,0),)
C0_SPEC=((CA17,CE17,RELS_17),(EQ_CELL,CE18,RELS_18),(EQ_CELL,CE19_C0,()),(EQ_CELL,CE20_C0,RELS_20),(EQ_CELL,CE21_C0,()),(EQ_CELL,EQ_CELL,()))
def carriers_disjoint_ok()->bool: return (CE21_C0[2]!=CE21_C1[2]) and (CE19_C0[2]!=CE19_C4[2])
def enum_f8_pats()->list[int]:
  pats=[];sub=0
  while True:
    if ((s0((sub+D8)&M32)-s0(sub))&M32)==T8: pats.append(sub)
    sub=(sub-MASK8)&MASK8
    if sub==0: break
  return pats
def sample_f7(rng:ShakeRng)->int:
  while True:
    w=rng.u32()&0xFFFFBEFD;b31=(w>>31)&1
    w|=((((w>>12)&1)^b31)<<1)|((((w>>25)&1)^b31^1)<<8)|((((w>>18)&1)^b31^1)<<14)
    if ((s0((w+D7)&M32)-s0(w))&M32)==T7: return w
K4_T10_REPS=(
 (0x0A693DBC,0xBBD0D84F,0xFCC0B749,0xF0005F30),(0x0A693DBC,0x7BC0D84F,0x35076973,0x10005F30),
 (0x0A693DBC,0xBED1390B,0xE7313C91,0x90005F30),(0x0A693DBC,0x7BD1584F,0x2E7206FE,0x1000A130),
 (0x0A693DBC,0x7BC1584F,0x49833798,0x10006130),(0x0A693DBC,0x7BD1184F,0x2FFE7625,0xF000A130),
 (0x0A693DBC,0x7BC1184F,0x2D6FEF0E,0xF0006130),(0x0A693DBC,0x7BD0D84F,0x3A791C05,0x10009F30),
 (0x0A693DBC,0xBBC0D84F,0xF842B925,0xF0009F30),(0x0A693DBC,0xBEC1390B,0xF76A320D,0x90009F30),
)
def make_k4_rep_words(a3:int,a2:int,w9:int):
  at=A3_TBL[A3_IDX_MAP[a3]];e7=at["e7x"];e6=(a2+at["c6"])&M32
  return w9,(EX0[14]-AX0[10]-e6-S1(EX0[13])-ch(EX0[13],EX0[12],e7)-K38[10])&M32,(EX0[15]-AX0[11]-e7-S1(EX0[14])-ch(EX0[14],EX0[13],EX0[12])-K38[11])&M32
def rebuild_and_verify_sfs(wx,wy,a3:int,a2:int,e16_exp:int):
  at=A3_TBL[A3_IDX_MAP[a3]];e7=at["e7x"];e6=(a2+at["c6"])&M32
  a1=(C_W9_BASE0+fib_of(a2,a3)-wx[9])&M32;e5=(a1+C5_BASE-maj(A4,a3,a2))&M32
  e4=(at["cW8_eff"]-wx[8]-ch(e7,e6,e5))&M32;a0=(e4-at["cE4_base"]+maj(a3,a2,a1))&M32
  e3=(at["cW7_a3"]-S1(e6)-ch(e6,e5,e4)-wx[7])&M32;mx=[0]*16
  for r in range(7,16): mx[r]=wx[r]
  for r in range(6,-1,-1): mx[r]=(wx[r+16]-s1(wx[r+14] if r+14>=16 else mx[r+14])-mx[r+9]-s0(mx[r+1]))&M32
  my=[(mx[r]+DW[r])&M32 for r in range(16)];A,E=[0]*12,[0]*12
  A[4:12]=[a0,a1,a2,a3,AX0[8],AX0[9],AX0[10],AX0[11]];E[7:12]=[e3,e4,e5,e6,e7]
  for r in (6,5,4): E[r]=(E[r+4]-A[r]-S1(E[r+3])-ch(E[r+3],E[r+2],E[r+1])-K38[r]-mx[r])&M32
  for r in (3,2,1,0):
    t1=(A[r+4]-S0(A[r+3])-maj(A[r+3],A[r+2],A[r+1]))&M32;A[r]=(E[r+4]-t1)&M32
    E[r]=(t1-S1(E[r+3])-ch(E[r+3],E[r+2],E[r+1])-K38[r]-mx[r])&M32
  cv=tuple(A[3-i] for i in range(4))+tuple(E[3-i] for i in range(4))
  wtx,_,etx,ox=trace38(cv,mx);_,_,_,oy=trace38(cv,my)
  return (ox==oy and mx!=my and etx[20]==e16_exp and e16_exp in HEADS9_ALL72 and pass_f7(mx[7]) and pass_f8(mx[8]) and pass_f9(mx[9]) and (((s0(my[10])-s0(mx[10]))&M32) in T10_FSET) and wtx[7:23]==wx[7:23]),cv,tuple(mx),tuple(my)
def run_q3_replica(req:dict)->list[dict]:
  exp_id=req["experiment_id"];pat8=enum_f8_pats();n8=len(pat8);im8=(~MASK8)&M32
  disj=int(carriers_disjoint_ok());NP=64;DR=(64,32,32,24,24,4);FTR=49152
  out,ests,frb,fv=[],[],0,None
  for row in req["trials"]:
    t,seed=row["trial"],row["seed"]
    if t<8:
      rng=ShakeRng(f"{exp_id}:t{t}",seed);ti0=rng.below(72)
      e16x=(HEADS9_E16[ti0//8]+OFFS8[ti0%8])&M32;w16x,a16x=(e16x-RX16)&M32,(e16x+CX16)&M32
      ut=rng.below(5472);ti=0
      while ut>=T10_CUM[ti]: ti+=1
      a3r,a2r,w9r,_=K4_T10_REPS[ti];w9x,w10x,w11x=make_k4_rep_words(a3r,a2r,w9r)
      ax0,ay0,ex0,ey0,wx0,wy0=list(AX0[:27]),list(AY0[:27]),list(EX0[:27]),list(EY0[:27]),list(WX0[:23]),list(WY0[:23])
      wx0[9],wy0[9],wx0[10],wy0[10],wx0[11],wy0[11]=w9x,(w9x+DW[9])&M32,w10x,(w10x+DW10)&M32,w11x,(w11x+DW[11])&M32
      wx0[16],wy0[16],ex0[20],ey0[20],ax0[20],ay0[20]=w16x,(w16x+DW16)&M32,e16x,(e16x+DE16)&M32,a16x,a16x
      parts=[(ax0,ay0,ex0,ey0,wx0,wy0)]*NP;logp=0.0;alive=True
      for ridx in range(6):
        r=17+ridx;ca,ce,rels=C0_SPEC[ridx];cafm,cafv,caxv=ca;cefm,cefv,cexv=ce;cei=(~cefm)&M32;hn=r<22
        if hn: nca,nce,_=C0_SPEC[ridx+1]
        pool=[];nd=DR[ridx];imp=(8,12,12,6,1,0)[ridx]
        for ax,ay,ex,ey,wx,wy in parts:
          rx=(ax[r]+ex[r]+S1(ex[r+3])+ch(ex[r+3],ex[r+2],ex[r+1]))&M32
          ry=(ay[r]+ey[r]+S1(ey[r+3])+ch(ey[r+3],ey[r+2],ey[r+1]))&M32
          cx=(-ax[r]+S0(ax[r+3])+maj(ax[r+3],ax[r+2],ax[r+1]))&M32
          cy=(-ay[r]+S0(ay[r+3])+maj(ay[r+3],ay[r+2],ay[r+1]))&M32
          de=(ry-rx)&M32;da=(de+cy-cx)&M32;rxk=(rx+K38[r])&M32;a16v,e17v,e19b=ax[20],ex[21],(ex[23]>>29)&1
          for _ in range(nd):
            if r==17:
              xa=rng.u32()&0xDD7E7CBF
              xa|=(1<<29)|(((a16v>>15)&1)<<15)|((((a16v>>16)&1)^1)<<16)|(((a16v>>23)&1)<<23)|(((a16v>>25)&1)<<25)
              xa|=((((xa>>20)&1)^1)<<9)|(((xa>>18)&1)<<6)|((((xa>>17)&1)^1)<<8);xe=(xa-cx)&M32
            elif r==18:
              xe=((rng.u32()&cei)|cefv)&0xFE7F7FDE;b23=(e17v>>23)&1
              xe|=(((e17v>>24)&1)<<24)|(b23<<23)|(((e17v>>15)&1)<<15)|((b23^1)<<5)|((xe>>13)&1);xa=(xe+cx)&M32
            elif r==19:
              p=rng.below(4);xe=((rng.u32()&cei)|cefv)&0xCFFBF189
              b18=0 if p<2 else 1;b5=b18^1;b10=b5^(1 if (p&1)==0 else 0);b11=b10^(1 if p>=2 else 0);b28=b10^(1 if p<2 else 0)
              xe|=(1<<4)|(b18<<18)|(b5<<5)|(b10<<10)|(b10<<29)|(b11<<11)|(b28<<28)|(b28<<1)|((((xe>>20)&1)^1)<<2)|(((xe>>19)&1)<<6);xa=(xe+cx)&M32
            elif r==20: xe=(((rng.u32()&cei)|cefv)&0xDFFFFFFF)|(e19b<<29);xa=(xe+cx)&M32
            elif r==21: xe=(rng.u32()&cei)|cefv;xa=(xe+cx)&M32
            else: xe=rng.u32();xa=(xe+cx)&M32
            ye=(xe+de)&M32
            if (xe&cefm)!=cefv or (xe^ye)!=cexv: continue
            ya=(xa+da)&M32
            if (xa&cafm)!=cafv or (xa^ya)!=caxv: continue
            nax,nay,nex,ney,nwx,nwy=list(ax),list(ay),list(ex),list(ey),list(wx),list(wy)
            nex[r+4],ney[r+4],nax[r+4],nay[r+4]=xe,ye,xa,ya;nwx[r]=nwy[r]=(xe-rxk)&M32
            if any((((nax[r1+4] if k1==0 else nex[r1+4])>>b1)^((nax[r2+4] if k2==0 else nex[r2+4])>>b2))&1!=neq for k1,r1,b1,k2,r2,b2,neq in rels): continue
            if hn:
              nr=r+1
              nrx=(nax[nr]+nex[nr]+S1(nex[nr+3])+ch(nex[nr+3],nex[nr+2],nex[nr+1]))&M32
              nry=(nay[nr]+ney[nr]+S1(ney[nr+3])+ch(ney[nr+3],ney[nr+2],ney[nr+1]))&M32
              ncx=(-nax[nr]+S0(nax[nr+3])+maj(nax[nr+3],nax[nr+2],nax[nr+1]))&M32
              ncy=(-nay[nr]+S0(nay[nr+3])+maj(nay[nr+3],nay[nr+2],nay[nr+1]))&M32
              nde=(nry-nrx)&M32;nda=(nde+ncy-ncx)&M32
              if not add_can_realize(nca[0],nca[1],nca[2],nda) or not add_can_realize(nce[0],nce[1],nce[2],nde): continue
            pool.append((nax,nay,nex,ney,nwx,nwy))
        if not pool: alive=False;break
        logp+=math.log2(len(pool)/(NP*nd))-imp;np_=len(pool);parts=[pool[rng.below(np_)] for _ in range(NP)]
      hits=0;rp=None
      if alive:
        pt=[(ax,ay,ex,ey,wp,wyp,(s1(wp[21])+wp[16])&M32,(s1(wyp[21])+wyp[16])&M32,(wp[18]+s0(wp[10])+wp[9])&M32,(wyp[18]+s0(wyp[10])+wyp[9])&M32,(wp[20]+s0(wp[12])+wp[11])&M32,(wyp[20]+s0(wyp[12])+wyp[11])&M32) for ax,ay,ex,ey,wp,wyp in parts]
        for _ in range(FTR):
          ax,ay,ex,ey,wp,wyp,c23x,c23y,c25x,c25y,c27x,c27y=pt[rng.below(NP)]
          w7x=sample_f7(rng);w8x=pat8[rng.below(n8)]|(rng.u32()&im8);w7y,w8y=(w7x+D7)&M32,(w8x+D8)&M32
          w23x,w23y=(c23x+s0(w8x)+w7x)&M32,(c23y+s0(w8y)+w7y)&M32;w25x,w25y=(s1(w23x)+c25x)&M32,(s1(w23y)+c25y)&M32
          if ((w25y-w25x)&M32) not in (0x20000000,0xE0000000) or ((s1(w25x)+c27x)&M32)!=((s1(w25y)+c27y)&M32): continue
          wx,wy=list(wp)+[0]*15,list(wyp)+[0]*15;wx[7],wy[7],wx[8],wy[8]=w7x,w7y,w8x,w8y
          for rr in range(23,38):
            wx[rr]=(s1(wx[rr-2])+wx[rr-7]+s0(wx[rr-15])+wx[rr-16])&M32;wy[rr]=(s1(wy[rr-2])+wy[rr-7]+s0(wy[rr-15])+wy[rr-16])&M32
          sa0,sa1,sa2,sa3,se0,se1,se2,se3=ax[26],ax[25],ax[24],ax[23],ex[26],ex[25],ex[24],ex[23]
          ta0,ta1,ta2,ta3,te0,te1,te2,te3=ay[26],ay[25],ay[24],ay[23],ey[26],ey[25],ey[24],ey[23]
          for rr in range(23,38):
            krr=K38[rr]
            tx1=(se3+S1(se0)+ch(se0,se1,se2)+krr+wx[rr])&M32;tx2=(S0(sa0)+maj(sa0,sa1,sa2))&M32
            sa0,sa1,sa2,sa3,se0,se1,se2,se3=(tx1+tx2)&M32,sa0,sa1,sa2,(sa3+tx1)&M32,se0,se1,se2
            ty1=(te3+S1(te0)+ch(te0,te1,te2)+krr+wy[rr])&M32;ty2=(S0(ta0)+maj(ta0,ta1,ta2))&M32
            ta0,ta1,ta2,ta3,te0,te1,te2,te3=(ty1+ty2)&M32,ta0,ta1,ta2,(ta3+ty1)&M32,te0,te1,te2
          if (sa0,sa1,sa2,sa3,se0,se1,se2,se3)==(ta0,ta1,ta2,ta3,te0,te1,te2,te3):
            ok_rb,cvr,mxr,myr=rebuild_and_verify_sfs(wx,wy,a3r,a2r,e16x)
            if ok_rb:
              hits+=1
              if rp is None: rp=((pack_words(cvr)+pack_words(mxr)).hex(),(pack_words(cvr)+pack_words(myr)).hex())
            else: frb+=1
      est=(2.0**logp)*(hits/FTR) if (alive and hits>0) else 0.0;ests.append(est)
      if rp is not None and fv is None: fv=rp
      obs={"log2_est":round(math.log2(est),4) if est>0.0 else -1000.0,"verified_hits":hits,"failed_rebuilds":frb,"disjoint_ok":disj}
      out.append({"trial":t,"message_a_hex":rp[0] if rp else None,"message_b_hex":rp[1] if rp else None,"observations":obs})
    elif t==8:
      me=sum(ests)/len(ests) if ests else 0.0;l2m=math.log2(me) if me>0.0 else -1000.0
      passed=(frb==0 and disj==1 and l2m>=-74.0 and fv is not None)
      obs={"log2_pooled_mean":round(l2m,4),"replicates_alive":sum(1 for e in ests if e>0.0),"failed_rebuilds":frb,"disjoint_ok":disj,"pass_rule":int(passed)}
      out.append({"trial":t,"message_a_hex":(pack_words(P8_CV)+pack_words(P8_MX)).hex() if passed else None,"message_b_hex":(pack_words(P8_CV)+pack_words(P8_MY)).hex() if passed else None,"observations":obs})
    else: out.append({"trial":t,"message_a_hex":None,"message_b_hex":None})
  return out
def main()->int:
  req=json.loads(sys.stdin.read());eid=req["experiment_id"]
  if eid=="k4swar-online-r38": tr=run_online_experiment(req)
  elif eid=="k4swar-q3-r38": tr=run_q3_replica(req)
  else: raise ValueError(f"unknown experiment_id: {eid}")
  sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"))+"\n");return 0
if __name__=="__main__": raise SystemExit(main())
