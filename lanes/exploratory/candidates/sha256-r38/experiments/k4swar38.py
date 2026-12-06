#!/usr/bin/env python3
"""Bounded deterministic organizer evidence for sha256-r38-exploratory (R38 v2):
P8 + k=4 (K_c=3) + Split128 u15_lo13_t2 + Straight-Line BS256-a0 + 16x16 CSA-Fused Hypercube +
Step-17 Early Filter + Direct recover_u14t4-Bijection Epoch Build in All-Phases <= 1 MiB RAM.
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
TOP_BASE29_K3=(0x0317D807,0x0316D807,0x0315D807)
TOP4_A3=(0x0A693DBC,0x0A693FBC,0x0A893DDC,0x0A893FDC)
TOP5_T10=(0xF0005F30,0x10005F30,0xEFFF9F30,0x0FFF9F30,0x90005F30)
TOP5_T10_SET=frozenset(TOP5_T10)
TOP5_T10_CUM_K3=(944,1840,2336,2784,2832)
EPOCH_R_REF=0x15A3B039&0x1FFFFFFF;U_ROWS=28672
D7,T7,MASK7=0x20000000,0x03BFF800,0xEE1DF70E
D8,T8,MASK8=0xFBC00800,0xFE808000,0xFCCC1E07
D9,T9=0xE0000000,0x043FF800
LIVE_PAIRS_32=(
 (2,0x00400610,0xA946717C,0x7BE0BA54,0x0A693FBC,0xC82AD321),(2,0x00401831,0xAC54C62C,0x7BF29A4F,0x0A693FBC,0xC812D724),
 (2,0x00401831,0xAC54C62C,0x7DF29A4F,0x0A693FBC,0xC812D724),(2,0x00402DA1,0xA9540F7F,0xBD90BA50,0x0A893FDC,0xCB1AF720),
 (2,0x00402DA1,0xA9540F7F,0xBE10B950,0x0A893FDC,0xCB1AF720),(1,0x00004315,0x5A0CD76E,0x8BC0D853,0x0A693DBC,0xCB1AF724),
 (1,0x00004315,0x5A0CD76E,0x8BC0F84F,0x0A693DBC,0xCB1AF724),(1,0x00004315,0x5A0CD76E,0x8BC0F853,0x0A693DBC,0xCB1AF724),
 (1,0x00004315,0x5A0CD76E,0x8DC0F84F,0x0A693DBC,0xCB1AF724),(2,0x0040483A,0x39592710,0xFE02994F,0x0A893FDC,0xC80AD721),
 (2,0x0040483A,0x39592710,0xFE029953,0x0A893FDC,0xC80AD721),(2,0x00404AD7,0xAB4B09D9,0xBDD09854,0x0A693DBC,0xC80AD725),
 (2,0x00404AD7,0xAB4B09D9,0xBDD0B854,0x0A693DBC,0xC80AD725),(2,0x004053BD,0xAD3DD573,0x7BE0F850,0x0A693DBC,0xCB1AF325),
 (2,0x00405628,0xA28EC3AA,0x7D92B850,0x0A893DDC,0xCB12F320),(1,0x00006E38,0xCAA3C39C,0xCBE29853,0x0A693DBC,0xC82AD721),
 (1,0x00006E38,0xCAA3C39C,0xCDE2B853,0x0A693DBC,0xC82AD721),(2,0x004079C3,0xB5E2AF68,0x7BE0D854,0x0A693DBC,0xC82AD724),
 (2,0x004079C3,0xB5E2AF68,0x7DC0D854,0x0A693DBC,0xC82AD724),(2,0x00407BC0,0x36677B1C,0xFBF09A50,0x0A693FBC,0xCB12F325),
 (2,0x00407BC0,0x36677B1C,0xFDD0BA50,0x0A693FBC,0xCB12F325),(2,0x00407E6D,0xB95CCB3C,0x7BD2BA53,0x0A693FBC,0xCB3AD320),
 (2,0x004081F8,0xDCD184EC,0xCDC29A53,0x0A693FBC,0x7B1AB720),(1,0x00009C44,0x5686ECD4,0x8BD2B850,0x0A693DBC,0xC80AD321),
 (1,0x00009D05,0xDAA1FCE0,0x0DF0B853,0x0A693DBC,0xCB12F724),(2,0x00409D07,0x555EDAEB,0x8EE0BB0C,0x0A693FBC,0xC812D724),
 (1,0x0000E14B,0xB1302D1E,0xBDC2BA4F,0x0A693FBC,0xCB12F720),(2,0x0040C7F7,0x5C5BC5DF,0x4BF29A4F,0x0A693FBC,0xCB3AD324),
 (1,0x0000F9B8,0x2C0DBDB0,0x3DC0D84F,0x0A693DBC,0xFB02B324),(2,0x0040E6B4,0xBB095BF3,0xBD90B853,0x0A893DDC,0xFB02B724),
 (2,0x0040F90A,0xD4DA7F18,0x0DD09A4F,0x0A693FBC,0xCB12F325),(2,0x0040FA67,0xD9D2BAE6,0x0BD0D84F,0x0A693DBC,0xC82AD725),
)
K3_REP_BKT=(
 (0,0x8BD2984F),(0,0x8BD29853),(0,0x8BD2B84F),(0,0x8BD2B853),(0,0x8BF2984F),(0,0x8BF29853),(0,0x8BF2B84F),(0,0x8BF2B853),
 (0,0x8DD2984F),(0,0x8DD29853),(0,0x8DD2B84F),(0,0x8DD2B853),(0,0x8DF2984F),(0,0x8DF29853),(0,0x8DF2B84F),(0,0x8DF2B853),
 (0,0x8ED2B90B),(0,0x8EF2B90B),(1,0x8BD29A4F),(1,0x8BD29A53),(1,0x8BD2BA4F),(1,0x8BD2BA53),(1,0x8BF29A4F),(1,0x8BF29A53),
 (1,0x8BF2BA4F),(1,0x8BF2BA53),(1,0x8DD29A4F),(1,0x8DD29A53),(1,0x8DD2BA4F),(1,0x8DD2BA53),(1,0x8DF29A4F),(1,0x8DF29A53),
 (1,0x8DF2BA4F),(1,0x8DF2BA53),(1,0x8ED2990B),(1,0x8ED2BB0B),(1,0x8EF2990B),(1,0x8EF2BB0B),(2,0x8B92984F),(2,0x8B929853),
 (2,0x8B92B84F),(2,0x8B92B853),(2,0x8D92984F),(2,0x8D929853),(2,0x8D92B84F),(2,0x8D92B853),(3,0x8B929A4F),(3,0x8B929A53),
 (3,0x8B92BA4F),(3,0x8B92BA53),(3,0x8C12994F),(3,0x8C129953),(3,0x8C12B94F),(3,0x8C12B953),(3,0x8D929A4F),(3,0x8D929A53),
 (3,0x8D92BA4F),(3,0x8D92BA53),(3,0x8E12994F),(3,0x8E129953),(3,0x8E12B94F),(3,0x8E12B953),
)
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
def recover_u14t4(y_lo14:int,u14:int,utop4:int)->int:
  z=(y_lo14+u14)&0x3FFF;u18_24=(z^(u14>>7)^(u14>>3))&0x7F;u17=((z>>10)^utop4^(u14>>13))&1
  u14_16=((z>>11)^u18_24^(utop4>>1))&7;u25_27=((z>>7)^u14_16^(u14>>10))&7
  return (utop4<<28)|u14|(u14_16<<14)|(u17<<17)|(u18_24<<18)|(u25_27<<25)
def recover_u15t2(Y28:int,u13:int,u29_30:int)->int:
  sum13=u13+(Y28&0x1FFF);Z13=sum13&0x1FFF;c13=(sum13>>13)&1
  u18_23=(Z13^(u13>>7)^(u13>>3))&0x3F;u14_15=((Z13>>11)^u18_23^u29_30)&3
  u25_26=((Z13>>7)^u14_15^(u13>>10))&3;u15=(u14_15>>1)&1
  s0_15=((u18_23>>4)^(u13>>1)^u18_23)&1;c15=(s0_15^u15^(Y28>>15))&1
  c16=((u15+((Y28>>15)&1)+c15)>>1)&1;s0_16=((u18_23>>5)^(u13>>2)^(u18_23>>1))&1
  u16=(s0_16^(Y28>>16)^c16)&1;u27=((Z13>>9)^u16^(u13>>12))&1
  s0_18=(u25_26^(u13>>4)^(u18_23>>3))&1;c18=(s0_18^u18_23^(Y28>>18))&1
  s0_21=((u18_23+((Y28>>18)&0x3F)+c18)>>3)&1;s0_26=((u13>>1)^(u13>>12)^u29_30)&1
  c26=(s0_26^(u25_26>>1)^(Y28>>26))&1;c27=(((u25_26>>1)+((Y28>>26)&1)+c26)>>1)&1
  s0_27=(u27^(Y28>>27)^c27)&1;u13_b=(s0_27^(u13>>2)^(u29_30>>1))&1
  u24=((Z13>>6)^u13_b^(u13>>9))&1;u28=(s0_21^(u13>>7)^u24)&1
  u17=((Z13>>10)^u28^u13_b)&1;s0_13=(u13_b^(Y28>>13)^c13)&1;u31=(s0_13^(u18_23>>2)^u16)&1
  return u13|(u13_b<<13)|(u14_15<<14)|(u16<<16)|(u17<<17)|(u18_23<<18)|(u24<<24)|(u25_26<<25)|(u27<<27)|(u28<<28)|(u29_30<<29)|(u31<<31)
WX0,AX0,EX0,OUTX0=trace38(P8_CV,P8_MX);WY0,AY0,EY0,OUTY0=trace38(P8_CV,P8_MY)
DW=tuple((WY0[i]-WX0[i])&M32 for i in range(38))
A4,A5,A6,A7X,E8X,E9X,E10X=AX0[8],AX0[9],AX0[10],AX0[11],EX0[12],EX0[13],EX0[14]
RX16=(AX0[16]+EX0[16]+S1(EX0[19])+ch(EX0[19],EX0[18],EX0[17])+K38[16])&M32
CX16=(-AX0[16]+S0(AX0[19])+maj(AX0[19],AX0[18],AX0[17]))&M32
C_W9_BASE0=(EX0[13]-A5-(A5-S0(A4))-S1(E8X)-K38[9])&M32
C5_BASE=(A5-S0(A4))&M32;E7_OFF=(A7X-S0(A6)-maj(A6,A5,A4))&M32
DE16,DW16,DW10=(EY0[20]-EX0[20])&M32,(WY0[16]-WX0[16])&M32,(P8_MY[10]-P8_MX[10])&M32
HEAD_W16_ALL=tuple((h-RX16)&M32 for h in HEADS9_E16)
HW_B=(tuple(w for w in HEAD_W16_ALL if ((w>>13)&1)==0),tuple(w for w in HEAD_W16_ALL if ((w>>13)&1)==1))
REM_LUT=tuple(tuple((oi,p2) for oi in range(8) for p2 in range(2) if ((((idx-5) if idx<9 else (idx-9-5-0x400))+OFFS8[oi]-2*p2)&0x1FFF)<2) for idx in range(18))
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
def make_live_b0(cv_idx:int): return (0x52333856,0x32303236,cv_idx&M32,(cv_idx*0x9E3779B9)&M32)+(0,)*12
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
def rep14(val:int)->int:
  lo=sum(val<<(18*i) for i in range(7));return lo|(lo<<128)
M_LO,M_HI,M8_1,M8_4=bcast8(0x7FFFFFFF),bcast8(0x80000000),bcast8(1),bcast8(4)
M14,M7,M3,M1,M16_LO=bcast8(0x3FFF),bcast8(0x7F),bcast8(7),bcast8(1),bcast8(0xFFFF)
M_LO29,M_B29,M_ROW_MASK,M_ROW_OFF=bcast8(0x1FFFFFFF),bcast8(1<<29),bcast8(0x1FFFC000),bcast8((32768-U_ROWS)<<14)
M_SHR={r:bcast8((1<<(32-r))-1) for r in (2,3,6,7,11,13,18,22,25)}
M_SHL={r:bcast8(((1<<r)-1)<<(32-r)) for r in (2,6,7,11,13,18,22,25)}
M18_3B,M18_2B,M18_B3,M18_B0,M18_B1=rep14(7),rep14(3),rep14(8),rep14(1),rep14(2)
M18_U13,M18_B13,M18_LO17=rep14(0x1FFF),rep14(0x2000),rep14(0x1FFFF)
B18_LO7=tuple(sum(v<<(18*i) for i in range(7)) for v in range(8))
B18_HI7=tuple(sum(v<<(128+18*i) for i in range(7)) for v in range(8))
B18_2B=tuple(rep14(v) for v in range(4))
SH_LUT=tuple(0 if m==0 else 18*((m&-m).bit_length()-1) for m in range(128))
LANE_BITS=tuple(sum(((l>>b)&1)<<l for l in range(256)) for b in range(8))
INTER7=tuple(sum(((v>>k)&1)<<(3*k) for k in range(7)) for v in range(128))
M_TR=tuple(bcast8(x) for x in (0x0000FFFF,0x00FF00FF,0x0F0F0F0F,0x33333333,0x55555555))
OR_NE7=0;AND_NE7=M32
for _a3 in TOP4_A3:
  _n=(~((_a3+E7_OFF)&M32))&M32;OR_NE7|=_n;AND_NE7&=_n
NE7_VB=tuple(b for b in range(32) if ((OR_NE7>>b)&1) and not ((AND_NE7>>b)&1))
OR_X32,AND_X32=0xF7BBE7FF,0x00080480
X32_VB=tuple(b for b in range(32) if ((OR_X32>>b)&1) and not ((AND_X32>>b)&1))
A1_USED=tuple(b for b in range(32) if (OR_X32>>b)&1)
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
  def bs256_a0_straightline(self,sc,a0_lo20:int,sum_tbl,carry_tbl)->int:
    ld,ad,sb,ba,bo,bx,bn,sl,sr,cb=self.ld,self.ad,self.sb,self.ba,self.bo,self.bx,self.bn,self.sl,self.sr,self.cb
    e0_20=ba(ad(a0_lo20,sc["c0_e0_20"]),0xFFFFF)
    maj13=bx(sc["cv_ab13"],ba(a0_lo20,sc["cv_axb13"]))
    ch13=bx(sc["cv_f13"],ba(e0_20,sc["cv_exf13"]))
    Ke=ba(ad(sb(ad(sc["base_c"],maj13),a0_lo20),ch13),0x1FFF)
    M0=ba(bx(bx(sr(a0_lo20,2),sr(a0_lo20,13)),sl(a0_lo20,10)),0x1FFF)
    M1=ba(bx(bx(sr(e0_20,6),sr(e0_20,11)),bo(sl(e0_20,7),sc["hi4_sh3"])),0x1FFF)
    sp=lambda x: bo(ld(INTER7[ba(x,0x7F)]),sl(ld(INTER7[sr(x,7)]),21))
    i39=bo(bo(sl(sp(M0),2),sl(sp(M1),1)),sp(Ke))
    Sc,Cc=[0]*13,[0]*12
    for i in range(13):
      idx=ba(i39,7) if i<12 else i39
      Sc[i]=ld(sum_tbl[i][idx])
      if i<12: Cc[i]=ld(carry_tbl[i][idx]);i39=sr(i39,3)
    S=[0]*13;S[0]=Sc[0];S[1]=bx(Sc[1],Cc[0]);car=ba(Sc[1],Cc[0])
    for i in range(2,12):
      p=bx(Sc[i],Cc[i-1]);S[i]=bx(p,car);car=bo(ba(Sc[i],Cc[i-1]),ba(p,car))
    S[12]=bx(bx(Sc[12],Cc[11]),car)
    o49=bo(bo(bo(S[4],S[5]),bo(S[6],S[7])),bo(S[8],S[9]))
    hit=bn(bo(bo(o49,ba(S[3],bo(bo(S[0],S[1]),S[2]))),bo(bx(S[10],S[11]),bx(S[10],S[12]))))
    cb(hit!=0);ad(a0_lo20,1);cb(True);return hit
  def swar8_cand_fast(self,wf_v:int,X_v:int,ep_v:int):
    Yt=self.swar8_sub32(wf_v,X_v)
    Ys=self.ba(self.sb(self.bo(self.ba(Yt,M_LO29),M_B29),ep_v),M_LO29)
    ok=self.ba(self.bn(self.ad(self.ba(Ys,M_ROW_MASK),M_ROW_OFF)),M_B29)
    return Yt,Ys,ok
  def swar14_dualprobe_step(self,rowA:int,rowB:int,res:int,ytA:int,ytB:int,A13_or_B13:int,c5_2b:int):
    ld,ad,sb,ba,bo,bx,bn,sl,sr,cb=self.ld,self.ad,self.sb,self.ba,self.bo,self.bx,self.bn,self.sl,self.sr,self.cb
    R=bo(ba(ld(rowA),M_LO128),sl(ld(rowB),128)) if res==0 else bo(sr(ld(rowA),128),ba(ld(rowB),M_HI128))
    nz=sr(bo(R,ad(ba(R,M18_LO17),M18_LO17)),16)
    yt=bo(ld(B18_LO7[(ytA-2)&7]),ld(B18_HI7[(ytB-2)&7]))
    km2=sb(bo(yt,M18_B3),ba(sr(R,15),M18_3B));kb=sr(bn(km2),1)
    d13=sb(A13_or_B13,ba(R,M18_U13));f9=bx(d13,sr(d13,11))
    s2=ad(ad(ba(sr(R,13),M18_2B),c5_2b),ba(km2,M18_B0));u2=bn(ba(s2,sl(s2,1)))
    ok=ba(ba(ba(nz,kb),ba(f9,u2)),M18_B1)
    t=sr(ok,1);t=bo(t,sr(t,17));t=bo(t,sr(t,34));t=bo(t,sr(t,68))
    mA,mB=ba(t,0x7F),ba(sr(t,128),0x7F)
    cb(mA!=0);cb(mB!=0);ad(0,1);ad(0,1);return mA,mB,R,km2
  def extract_u15t2_one(self,m:int,Rh:int,kh:int,Yhr:int,Ak,pm16:int,auY:int,aA:int,am:int,r8:int):
    ld,st,sb,ba,bo,sl,sr,cb=self.ld,self.st,self.sb,self.ba,self.bo,self.sl,self.sr,self.cb
    sh=ld(SH_LUT[m]);m=ba(m,sb(m,1));e15=ba(sr(Rh,sh),0x7FFF);ki=ba(sr(kh,sh),3)
    auY=bo(sl(auY,32),bo(e15,Yhr));aA=bo(sl(aA,32),ld(Ak[ki]));am=bo(sl(am,16),pm16);r8=sb(r8,1)
    if cb(r8==0): st(auY);st(aA);r8=8
    cb(m!=0);return m,auY,aA,am,r8
  def bs256_transpose_32x32(self,words32:list[int])->list[int]:
    ba,bx,sl,sr=self.ba,self.bx,self.sl,self.sr;a=list(words32)
    for st,sh in enumerate((16,8,4,2,1)):
      m=M_TR[st];step=1<<(4-st)
      for base in range(0,32,2*step):
        for j in range(step):
          x,y=a[base+j],a[base+j+step];t=ba(bx(sr(x,sh),y),m);a[base+j+step]=bx(y,t);a[base+j]=bx(x,sl(t,sh))
    return a
  def bs256_recover_u15t2_f9(self,Yp,u_in,Ap):
    ba,bo,bx,bn=self.ba,self.bo,self.bx,self.bn;u=dict(u_in);c={};Z=[0]*13
    Z[0]=bx(u[0],Yp[0]);c[1]=ba(u[0],Yp[0])
    for i in range(1,13): p=bx(u[i],Yp[i]);Z[i]=bx(p,c[i]);c[i+1]=bo(ba(u[i],Yp[i]),ba(p,c[i]))
    for k in range(6): u[18+k]=bx(bx(Z[k],u[k+7]),u[k+3])
    for k in range(2): u[14+k]=bx(bx(Z[11+k],u[18+k]),u[29+k])
    for k in range(2): u[25+k]=bx(bx(Z[7+k],u[14+k]),u[10+k])
    c15=bx(bx(bx(bx(u[22],u[1]),u[18]),u[15]),Yp[15])
    c16=bo(ba(u[15],Yp[15]),ba(c15,bo(u[15],Yp[15])))
    u[16]=bx(bx(bx(bx(u[23],u[2]),u[19]),Yp[16]),c16);u[27]=bx(bx(Z[9],u[16]),u[12])
    car=bx(bx(bx(bx(u[25],u[4]),u[21]),u[18]),Yp[18])
    for i in range(18,21): p=bx(u[i],Yp[i]);car=bo(ba(u[i],Yp[i]),ba(p,car))
    s21=bx(bx(u[21],Yp[21]),car)
    c26=bx(bx(bx(bx(u[1],u[12]),u[29]),u[26]),Yp[26])
    c27=bo(ba(u[26],Yp[26]),ba(c26,bo(u[26],Yp[26])))
    u[13]=bx(bx(bx(bx(u[27],Yp[27]),c27),u[2]),u[30])
    u[24]=bx(bx(Z[6],u[13]),u[9]);u[28]=bx(bx(s21,u[7]),u[24]);u[17]=bx(bx(Z[10],u[28]),u[13])
    u[31]=bx(bx(bx(bx(u[13],Yp[13]),c[13]),u[20]),u[16])
    upl=[u[b] for b in range(32)];w=[0]*32;w[0]=bx(Ap[0],upl[0]);bor=ba(bn(Ap[0]),upl[0])
    for i in range(1,32):
      p=bx(Ap[i],upl[i]);w[i]=bx(p,bor)
      if i<31: bor=bo(ba(bn(Ap[i]),upl[i]),ba(bor,bn(p)))
    inv31=bn(w[31]);C=[0,0,0]
    for i in range(3):
      xa,xb,xc=bx(w[i+1],w[i+12]),bx(w[i+8],w[i+25]),bx(w[i+14],w[i+18])
      if i==2: xa,xb,xc=bx(xa,inv31),bx(xb,inv31),bx(xc,inv31)
      C[i]=ba(ba(xa,xb),bn(xc))
    return upl,w,ba(C[0],bo(w[29],ba(C[1],bo(w[30],C[2]))))
  def rep32(self,p32:int)->int:
    w=self.ld(p32);w=self.bo(w,self.sl(w,32));w=self.bo(w,self.sl(w,64));return self.bo(w,self.sl(w,128))
  def rep16(self,p16:int)->int:
    w=self.ld(p16);w=self.bo(w,self.sl(w,16));w=self.bo(w,self.sl(w,32));w=self.bo(w,self.sl(w,64));return self.bo(w,self.sl(w,128))
  def m16(self,wA:int,wB:int)->int: return self.bo(self.ba(wA,M16_LO),self.sl(self.ba(wB,M16_LO),16))
  def w8_planes(self,w256:int,bits)->dict[int,int]:
    return {b:self.bx(self.sb(M_HI,self.ba(w256 if b==0 else self.sr(w256,b),M8_1)),M_HI) for b in bits}
  def eval_ck4(self,lo:int,hi:int,a1c5,na0,a1,nmaj,ck4,x32,ne7,st=None):
    ba,bo,bx,bn=self.ba,self.bo,self.bx,self.bn
    c_e5,c1,c2,cpa=(M256,0,0,0) if st is None else st;e5b,w8b={},{}
    for i in range(lo,hi):
      if i==0: e5i=bn(bx(a1c5[0],nmaj[0]));c_e5=bo(a1c5[0],nmaj[0])
      else:
        p=bx(a1c5[i],nmaj[i]);e5i=bx(p,c_e5)
        if i<31: c_e5=bo(ba(a1c5[i],nmaj[i]),ba(p,c_e5))
      e5b[i]=e5i
      ui=None if not ((OR_X32>>i)&1) else (a1[i] if ((AND_X32>>i)&1) else ba(a1[i],x32[i]))
      nvi=M256 if not ((OR_NE7>>i)&1) else (bn(e5i) if ((AND_NE7>>i)&1) else bn(ba(ne7[i],e5i)))
      ai=ck4[i]
      if i>=28:
        if ui is None: s1i=bn(ai);c1n=ai if i<31 else 0
        else: s1i=bn(bx(ai,ui));c1n=bo(ai,ui) if i<31 else 0
      else:
        bi=na0[i]
        if ui is None: s1i=bx(ai,bi);c1n=ba(ai,bi) if i<31 else 0
        else: p1=bx(ai,bi);s1i=bx(p1,ui);c1n=bo(ba(ai,bi),ba(p1,ui)) if i<31 else 0
      if i==0: s2i,c2n=(bn(s1i),s1i) if nvi==M256 else (bx(s1i,nvi),ba(s1i,nvi))
      elif nvi==M256: s2i=bn(bx(s1i,c1));c2n=bo(s1i,c1) if i<31 else 0
      else: p2=bx(s1i,c1);s2i=bx(p2,nvi);c2n=bo(ba(s1i,c1),ba(p2,nvi)) if i<31 else 0
      if i==0: w8b[0]=s2i;cpan=0
      elif i==1: w8b[1]=bx(s2i,c2);cpan=ba(s2i,c2)
      else: p3=bx(s2i,c2);w8b[i]=bx(p3,cpa);cpan=bo(ba(s2i,c2),ba(p3,cpa)) if i<31 else 0
      c1,c2,cpa=c1n,c2n,cpan
    return e5b,w8b,(c_e5,c1,c2,cpa)
  def check_e5_f8(self,e5h,w,e6p,vmask:int)->int:
    ba,bo,bx,bn=self.ba,self.bo,self.bx,self.bn
    ok=bn(bo(bo(bx(e5h[29],e6p[0]),bx(e5h[30],e6p[1])),bx(e5h[31],e6p[2])))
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
  def swar8_direct_build_step(self,ylo_v:int,u14_v:int,u4_v:int,ep_v:int):
    ad,ba,bo,bx,sl,sr=self.ad,self.ba,self.bo,self.bx,self.sl,self.sr
    z=ba(ad(ylo_v,u14_v),M14);uk=bo(sl(u4_v,28),u14_v)
    u18=ba(bx(bx(z,sr(u14_v,7)),sr(u14_v,3)),M7);u17=ba(bx(bx(sr(z,10),u4_v),sr(u14_v,13)),M1)
    u1416=ba(bx(bx(sr(z,11),u18),sr(u4_v,1)),M3);u2527=ba(bx(bx(sr(z,7),u1416),sr(u14_v,10)),M3)
    uv=bo(bo(bo(uk,sl(u1416,14)),sl(u17,17)),bo(sl(u18,18),sl(u2527,25)))
    yv=self.swar8_sub32(self.swar8_s0(uv),uv);ysv=self.swar8_sub32(yv,ep_v)
    ad(0,1);self.cb(True);return uv,yv,ysv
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
def make_cv_sc(cv,epoch_r:int):
  t2_0=(S0(cv[0])+maj(cv[0],cv[1],cv[2]))&M32;c0_e0=(cv[3]-t2_0)&M32
  c0_w0=(-t2_0-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K38[0])&M32
  cv_g_k1=(cv[6]+K38[1])&M32;s1w14=(s1(WX0[14])+C_W9_BASE0+c0_w0)&M32
  return {"c0_e0":c0_e0,"c0_e0_20":c0_e0&0xFFFFF,"hi4_sh3":((c0_e0>>28)&0xF)<<3,"cv_ab":cv[0]&cv[1],"cv_axb":cv[0]^cv[1],"cv_f":cv[5],"cv_exf":cv[4]^cv[5],"cv_ab13":(cv[0]&cv[1])&0x1FFF,"cv_axb13":(cv[0]^cv[1])&0x1FFF,"cv_f13":cv[5]&0x1FFF,"cv_exf13":(cv[4]^cv[5])&0x1FFF,"cv_g_k1":cv_g_k1,"s1w14_cw9_w0":s1w14,"base_c":(0x1010-0x1807-epoch_r+5-s1w14+cv_g_k1)&0x1FFF}
def build_c20_tables(c0_e0:int,c20:int):
  ke=((c0_e0>>20)&0xFF)+c20;ep=[0]*8;c28=0
  for l in range(256):
    s=l+ke;v=s&0xFF
    for b in range(8):
      if (v>>b)&1: ep[b]|=1<<l
    if s>=256: c28|=1<<l
  h0=(c0_e0>>28)&0xF;dh=h0^((h0+1)&0xF)
  rA=[LANE_BITS[i+2] if i<=5 else (0 if i==6 else LANE_BITS[i-7]) for i in range(13)];rB=[0]*13
  for i in range(3): rB[i]=ep[i+5]
  for i in range(3,7): rB[i]=c28 if ((dh>>(i-3))&1) else 0
  for i in range(9,13): rB[i]=ep[i-9]
  st,ct=[],[]
  for i in range(13):
    sr_,cr_=[],[]
    for idx in range(8):
      a=((~rA[i])&M256) if ((idx>>2)&1) else rA[i];b=((~rB[i])&M256) if ((idx>>1)&1) else rB[i];c=M256 if (idx&1) else 0
      sr_.append((a^b^c)&M256);cr_.append((a&b)|(c&(a|b)))
    st.append(sr_)
    if i<12: ct.append(cr_)
  return st,ct
def scalar_a0_rem(a0:int,sc,epoch_r:int):
  e0=(a0+sc["c0_e0"])&M32;t2_1=(S0(a0)+(sc["cv_ab"]^(a0&sc["cv_axb"])))&M32
  c1=(-t2_1-sc["cv_g_k1"]-S1(e0)-(sc["cv_f"]^(e0&sc["cv_exf"])))&M32
  x=(sc["s1w14_cw9_w0"]+a0+c1)&M32;rem=(0x1010-0x1807-x-epoch_r)&0x1FFF;rp0=(rem+5)&0x1FFF
  if rp0<9: return rp0,x,c1
  rp1=(rem+5+0x400)&0x1FFF;return (9+rp1 if rp1<9 else -1),x,c1
def build_rep_k3_bucket():
  by_lo:dict[tuple[int,int],list[tuple[int,int]]]={}
  for ai,a2 in K3_REP_BKT: by_lo.setdefault((ai,a2&0x1FFFFF),[]).append((ai,a2))
  grps=[]
  for gvs in by_lo.values():
    gvs.sort(key=lambda e:e[1])
    grps.append((0 if any((e[1]^gvs[0][1]) in (0x200000,0x6200000) for e in gvs[1:]) else 1,gvs[0][0],gvs[0][1],gvs))
  grps.sort();layers=[[None]*32 for _ in range(4)];masks=[0,0,0,0]
  def ef(ai,a2):
    at=A3_TBL[ai];a3=at["a3"];e7x=at["e7x"];e6=(a2+at["c6"])&M32
    return (a3,a2,(~maj(A4,a3,a2))&M32,(at["cW8_eff"]-at["cE4_base"]+(a3&a2)-(e7x&e6)+2)&M32,a3^a2,(~e7x)&M32,((e6>>29)+1)&7)
  for gi,(_,_,_,gvs) in enumerate(grps):
    a2_0=gvs[0][1];layers[0][gi]=ef(*gvs[0]);masks[0]|=1<<gi
    for ai,a2 in gvs[1:]:
      dx=a2^a2_0;li=1 if dx in (0x6000000,0x2000000) else (2 if dx==0x200000 else 3)
      layers[li][gi]=ef(ai,a2);masks[li]|=1<<gi
  pk=lambda ly,fi,bits,w:{b:sum((1<<gi) for gi in range(w) if ly[gi] is not None and ((ly[gi][fi]>>b)&1)) for b in bits}
  return {"n_grp":len(grps),"masks":masks,"raw":layers,
    "L0_nm":pk(layers[0],2,range(32),32),"L0_ck":pk(layers[0],3,range(32),32),"L0_x3":pk(layers[0],4,X32_VB,32),"L0_n7":pk(layers[0],5,NE7_VB,32),"L0_e6":pk(layers[0],6,range(3),32),
    "L1_nm":pk(layers[1],2,range(25,32),32),"L1_ck":pk(layers[1],3,range(25,32),32),"L1_x3":pk(layers[1],4,[b for b in X32_VB if b>=25],32),
    "L2_nm":pk(layers[2],2,range(21,32),16),"L2_ck":pk(layers[2],3,range(21,32),16),"L2_x3":pk(layers[2],4,[b for b in X32_VB if b>=21],16),
    "L3_nm":pk(layers[3],2,range(25,32),16),"L3_ck":pk(layers[3],3,range(25,32),16),"L3_x3":pk(layers[3],4,[b for b in X32_VB if b>=25],16)}
def check_exact_ledger(ops_a0_256:int,ops_cand_8:int,ops_prb_2:int,ops_rec_256:int,ops_k4_32:int,ops_f7_8:int,ops_step17:int,ops_deb8:int):
  C38=2728;n_a0,n_res,n_cand,n_prb,n_surv,n_f9,n_k4e,n_f8,n_good=268435456,589494,14145960,12378505,14767642,1724835,77667002,863483,57942
  g_lcb99=Decimal("53993");ops_ext=Decimal("21");ops_k4_e=Decimal(ops_k4_32)/Decimal(32*59)
  ops_3b=Decimal(ops_step17)+Decimal(3106)/Decimal(1<<17);flush_cv=48*ops_k4_32+ops_rec_256
  scan_ops=(Decimal(n_a0//256)*Decimal(ops_a0_256)+Decimal(n_res)*Decimal(66)+Decimal(n_cand)*Decimal(ops_cand_8+4)/Decimal(8)
    +Decimal(n_prb)*Decimal(ops_prb_2)/Decimal(2)+Decimal(n_surv)*(ops_ext+Decimal(ops_rec_256)/Decimal(256))
    +Decimal(n_f9)*Decimal(26)+Decimal(n_k4e)*ops_k4_e+Decimal(n_f8)*(Decimal(ops_f7_8)/Decimal(8)+Decimal(12))
    +Decimal(n_good)*ops_3b+Decimal(flush_cv))
  M_cvs=16;build_ops=28672*5+(524288//8)*(ops_deb8+8)+524288*28+32;fb_fixed=2800
  vmax_cv=(1<<28)*(1+66+30*(3+25+14*(21+8+26+221+62*(31+ops_step17+3106))))+flush_cv
  q3r=Decimal(2)**Decimal("-70.949028");bonf=Decimal(1)-(Decimal(2)**Decimal("-5.1"))/Decimal(2)-Decimal(2)**Decimal("-31")
  eps=Decimal(1)/Decimal(64);p_cap_bound=Decimal("0.0001");lam=-(Decimal(1)-(Decimal("0.39")+p_cap_bound+Decimal(2)**Decimal(-60))).ln()
  n_e=int(lam/(Decimal(M_cvs)*g_lcb99*q3r*bonf))+1;n_fb=n_e*M_cvs
  actual_p_cap=(Decimal(n_e)*Decimal(M_cvs*vmax_cv)*(Decimal(M_cvs)*scan_ops))/((eps*Decimal(n_fb)*scan_ops)**2)
  assert actual_p_cap<p_cap_bound
  v_max_ops=int(Decimal(n_fb)*scan_ops*(Decimal(1)+eps))+1
  tot_ops=((1<<65)+n_fb+6)*C38+n_fb*fb_fixed+v_max_ops+vmax_cv+n_e*build_ops+(1<<32)*340+262144+1600
  t_log2=float((Decimal(tot_ops)/Decimal(C38)).ln()/Decimal(2).ln())
  mem_bytes=917504+27552+6192+12288+1536+2048+512+256+3328+3072+512+128+90+152+1024+1152+1536+2048+65536
  return (mem_bytes<=1048576 and t_log2<=73.17369),t_log2,mem_bytes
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
  for e19t,tot in ((((15,-1),(23,1),(24,1)),32),(((15,1),(16,-1),(23,1),(24,1)),64)):
    bits=sorted({4,18}|{b for b,_ in e19t})
    h0=sum(1 for mk in range(1<<len(bits)) if (((0 if (mk>>bits.index(4))&1 else 16)+(0 if (mk>>bits.index(18))&1 else (1<<18))+sum(sg*(1<<b) for b,sg in e19t if (mk>>bits.index(b))&1))&M32)==0)
    if h0!=1 or (1<<len(bits))!=tot: return False
  for e19t in (((15,-1),(23,1),(24,1)),((15,1),(16,-1),(23,1),(24,1))):
    for c29 in (-(1<<29),0,1<<29):
      if sum(1 for sm in range(8) for cm in range(1<<len(e19t)) if (((1<<18)+16+((1<<23) if (sm&1) else -(1<<23))+((1<<18) if (sm&2) else -(1<<18))+(16 if (sm&4) else -16)+c29+sum(sg*(1<<b) for i,(b,sg) in enumerate(e19t) if not ((cm>>i)&1)))&M32)==0)>1: return False
  o21=[4,5,18,19,23,24];c21={}
  for sm in range(64):
    sv=sum((1<<o21[i]) if ((sm>>i)&1) else -(1<<o21[i]) for i in range(6))
    for cm in range(8):
      v=(sv+(-(1<<15) if not (cm&1) else 0)+((1<<23) if not (cm&2) else 0)+((1<<24) if not (cm&4) else 0))&M32;c21[v]=c21.get(v,0)+1
  return max(c21.values())<=2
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
  return bool(eax[8:20]==AX0[8:20] and eex[12:20]==EX0[12:20] and eey[12:20]==EY0[12:20] and ewx[12:16]==WX0[12:16] and eax[20]==eay[20] and eex[20]!=eey[20] and c5b==C5_BASE and cw9b==C_W9_BASE0 and rx16==RX16 and ((eey[20]-eex[20])&M32)==DE16 and (eex[11]>>29)==7 and (((eex[9]>>29)-(eex[10]>>29))&7)==1)
def verify_h3_within_cv(rng:ShakeRng):
  w17s=set()
  for ci,a0,a1,a2,a3,_ in LIVE_PAIRS_32:
    cv=compress38(FIPS_IV,make_live_b0(ci));mx,_=step2_reconstruct(cv,a0,a1,a2,a3);w17s.add(trace38(cv,mx)[0][17])
  if len(w17s)!=len(LIVE_PAIRS_32): return False,0,0,0.0
  hs=hc=tc=0
  for ci,a0,a1,_,_,_ in LIVE_PAIRS_32[:8]:
    cv=compress38(FIPS_IV,make_live_b0(ci));cw=set();vecs=[]
    for a3r,a2r,_,_ in K4_T10_REPS:
      mx,my=step2_reconstruct(cv,a0,a1,a2r,a3r);wx,_,_,ox=trace38(cv,mx);_,_,_,oy=trace38(cv,my)
      if ox==oy and mx!=my: tc+=1
      cw.add(wx[17]);vecs.append(wx[17:22])
    if len(cw)!=len(K4_T10_REPS): return False,0,0,0.0
    for i in range(len(vecs)):
      for j in range(i+1,len(vecs)): hs+=sum((vecs[i][k]^vecs[j][k]).bit_count() for k in range(5));hc+=1
  mhd=hs/max(1,hc);xc=xr=chk=0
  for idx in range(512):
    a3r,a2r,_,_=K4_T10_REPS[idx%5];a0c,a1c=(AX0[4],AX0[5]) if idx<5 else (rng.u32(),rng.u32())
    mx,my=step2_reconstruct(P8_CV,a0c,a1c,a2r,a3r)
    if mx==P8_MX and my==P8_MY: continue
    chk+=1;_,ax,ex,ox=trace38(P8_CV,mx);_,ay,ey,oy=trace38(P8_CV,my)
    if ax[20]==ay[20] and ex[20] in HEADS9_ALL72 and ((ey[20]-ex[20])&M32)==DE16: xr+=1
    if ox==oy and mx!=my: xc+=1
  return (tc==0 and xc==0 and xr<=2 and 60.0<=mhd<=100.0 and chk>=510),chk,xc,mhd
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
      for x14 in range(1<<14):
        truth={(w,oi,p2) for w in HEAD_W16_ALL for oi in range(8) for p2 in range(2) if ((w+OFFS8[oi]-(0x1807+2*p2)-x14-EPOCH_R_REF)&0x3FFF)<2}
        rem=(0x1010-0x1807-x14-EPOCH_R_REF)&0x1FFF;rp0,rp1=(rem+5)&0x1FFF,(rem+5+0x400)&0x1FFF
        li=rp0 if rp0<9 else (9+rp1 if rp1<9 else -1);fast=set()
        if li>=0:
          for oi,p2 in REM_LUT[li]:
            pb=(0x1010+OFFS8[oi]-(0x1807+2*p2)-x14-EPOCH_R_REF)&0x3FFF
            for w in HW_B[1 if pb>=2 else 0]: fast.add((w,oi,p2))
        if truth!=fast: mm+=1
      vmu=WordRAM256()
      for _ in range(32):
        us,ys=[rng.u32() for _ in range(8)],[rng.u32() for _ in range(8)]
        if unpack8(vmu.swar8_add32(pack8(us),pack8(ys)))!=[(a+b)&M32 for a,b in zip(us,ys)]: mm+=1
        if unpack8(vmu.swar8_sub32(pack8(us),pack8(ys)))!=[(a-b)&M32 for a,b in zip(us,ys)]: mm+=1
        for u in us:
          yv=(s0(u)-u)&M32
          if recover_u14t4(yv&0x3FFF,u&0x3FFF,u>>28)!=u or recover_u15t2(yv&0x0FFFFFFF,u&0x1FFF,(u>>29)&3)!=u: mm+=1
          c1=rng.u32();ki=rng.below(4);top=((u-c1+C5_BASE)&M32)>>29
          if ((top in (1,2,5,6)) if (ki&1)==0 else (top in (0,1,4,5))) and ((((u>>29)&3)+(((C5_BASE-c1)&M32)>>29)+(ki&1))&3)==3: mm+=1
      vmc=WordRAM256();wfs,Xs=[rng.u32() for _ in range(8)],[rng.u32() for _ in range(8)]
      Ytv,Ysv,okv=vmc.swar8_cand_fast(pack8(wfs),pack8(Xs),bcast8(EPOCH_R_REF));ops_cand_8=vmc.ops
      for i in range(8):
        yt=(wfs[i]-Xs[i])&M32;ys=(yt-EPOCH_R_REF)&0x1FFFFFFF
        if unpack8(Ytv)[i]!=yt or unpack8(Ysv)[i]!=ys or ((unpack8(okv)[i]>>29)&1)!=int((ys>>14)<U_ROWS): mm+=1
      vmeb=WordRAM256();reb=rng.below(2);ylo=(EPOCH_R_REF+reb)&0x3FFF
      u14s,u4s=[rng.u32()&0x3FFF for _ in range(8)],[rng.below(16) for _ in range(8)]
      uve,yve,ysve=vmeb.swar8_direct_build_step(bcast8(ylo),pack8(u14s),pack8(u4s),bcast8(EPOCH_R_REF));ops_deb8=vmeb.ops
      for j in range(8):
        ug=(uve>>(32*j))&M32
        if ((yve>>(32*j))&M32)!=((s0(ug)-ug)&M32) or ((ysve>>(32*j))&0x3FFF)!=reb: mm+=1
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
              and ((wy[23]-wx[23])&M32)==0xFE808000 and (((s0(wy[10])-s0(wx[10]))&M32) in TOP5_T10_SET))
        if good: live_ok+=1
        else: mm+=1
        vms=WordRAM256();_,w17g=vms.step17_early_filter(cv,a0,a1,a2,a3,HEADS9_MAP[e16],s17);ops_step17=vms.ops
        if w17g!=wx[17]: mm+=1
      vmp8=WordRAM256();okp8,w17p8=vmp8.step17_early_filter(P8_CV,AX0[4],AX0[5],AX0[6],AX0[7],HEADS9_MAP[EX0[20]],s17)
      if not okp8 or w17p8!=WX0[17]: mm+=1
      ci,a0,a1,a2,a3,e16=LIVE_PAIRS_32[0];cv0=compress38(FIPS_IV,make_live_b0(ci));sc0=make_cv_sc(cv0,EPOCH_R_REF)
      lut,xsc,c1sc=scalar_a0_rem(a0,sc0,EPOCH_R_REF);ut=(a1+c1sc)&M32;yt0=(s0(ut)-ut)&M32;rt=((yt0-EPOCH_R_REF)&0x1FFFFFFF)&0x3FFF
      if lut<0 or rt>=2: mm+=1
      ft=fib_of(a2,a3);ytA=((e16-RX16-(ft&0x1FFFFFFF)-xsc)&M32)>>29;ytB=rng.below(8)
      e18t=(ut&0x1FFF)|(((ut>>29)&3)<<13)|((yt0>>29)<<15)
      sA=[e18t if i==3 else (0 if i==6 else (rng.u32()&0x3FFFF)|1) for i in range(7)]
      sB=[0 if i==5 else (rng.u32()&0x3FFFF)|1 for i in range(7)]
      rA=sum(sA[i]<<(18*i) for i in range(7))<<(128*rt);rB=sum(sB[i]<<(18*i) for i in range(7))<<(128*rt)
      A13=(C_W9_BASE0+(ft&0x1FFFFFFF)+c1sc)&0x1FFF;c52=(((C5_BASE-c1sc)&M32)>>29)&3
      vmp=WordRAM256();mA,mB,Rp,kp=vmp.swar14_dualprobe_step(rA,rB,rt,ytA,ytB,rep14(A13)|M18_B13,B18_2B[c52]);ops_prb_2=vmp.ops
      for i in range(14):
        e=sA[i] if i<7 else sB[i-7];yt=ytA if i<7 else ytB;u13,u2,y3=e&0x1FFF,(e>>13)&3,(e>>15)&7;k=(yt-y3)&7;d13=(A13-u13)&0x1FFF
        ref=int(e!=0 and 2<=k<=5 and (((d13>>1)^(d13>>12))&1)==1 and (((u2+c52+(k&1))&3)!=3))
        if (((mA>>i)&1) if i<7 else ((mB>>(i-7))&1))!=ref: mm+=1
      if not ((mA>>3)&1): mm+=1
      vmx=WordRAM256();Akt=tuple((C_W9_BASE0+(ft&0x1FFFFFFF)+((k+2)<<29)+c1sc)&M32 for k in range(4))
      tm=mA;auY=aA=am=0;r8=8
      while tm: tm,auY,aA,am,r8=vmx.extract_u15t2_one(tm,Rp&M_LO128,kp&M_LO128,0,Akt,0,auY,aA,am,r8)
      us256=[ut]+[rng.u32() for _ in range(255)];Ys256=[(s0(u)-u)&M32 for u in us256];As256=[(C_W9_BASE0+ft+c1sc)&M32]+[rng.u32() for _ in range(255)]
      wuY=[sum(((us256[32*g+r]&0x1FFF)|(((us256[32*g+r]>>29)&3)<<13)|(((Ys256[32*g+r]>>14)&0x3FFF)<<15))<<(32*g) for g in range(8)) for r in range(32)]
      wA=[sum(As256[32*g+r]<<(32*g) for g in range(8)) for r in range(32)]
      vmr=WordRAM256();puY=vmr.bs256_transpose_32x32(wuY);pA=vmr.bs256_transpose_32x32(wA)
      Yp=[sum(((Ys256[l]>>b)&1)<<l for l in range(256)) for b in range(14)]+[puY[15+k] for k in range(14)]
      uin={b:puY[b] for b in range(13)};uin[29]=puY[13];uin[30]=puY[14]
      upl,_,f9m=vmr.bs256_recover_u15t2_f9(Yp,uin,pA);uw=vmr.bs256_transpose_32x32(upl);ops_rec_256=vmr.ops+47
      for l in range(256):
        if ((uw[l&31]>>(32*(l>>5)))&M32)!=us256[l] or ((f9m>>l)&1)!=int(pass_f9((As256[l]-us256[l])&M32)): mm+=1
      if not (f9m&1): mm+=1
      bkt=build_rep_k3_bucket();vmk=WordRAM256()
      p0nm={b:vmk.rep32(v) for b,v in bkt["L0_nm"].items()};p0ck={b:vmk.rep32(v) for b,v in bkt["L0_ck"].items()}
      p0x3={b:vmk.rep32(v) for b,v in bkt["L0_x3"].items()};p0n7={b:vmk.rep32(v) for b,v in bkt["L0_n7"].items()}
      p0e6={b:vmk.rep32(v) for b,v in bkt["L0_e6"].items()};p1nm={b:vmk.rep32(v) for b,v in bkt["L1_nm"].items()}
      p1ck={b:vmk.rep32(v) for b,v in bkt["L1_ck"].items()};p1x3={b:vmk.rep32(v) for b,v in bkt["L1_x3"].items()}
      pm0,pm1=vmk.rep32(bkt["masks"][0]),vmk.rep32(bkt["masks"][1])
      p2nm={b:vmk.rep16(v) for b,v in bkt["L2_nm"].items()};p2ck={b:vmk.rep16(v) for b,v in bkt["L2_ck"].items()};p2x3={b:vmk.rep16(v) for b,v in bkt["L2_x3"].items()}
      p3nm={b:vmk.rep16(v) for b,v in bkt["L3_nm"].items()};p3ck={b:vmk.rep16(v) for b,v in bkt["L3_ck"].items()};p3x3={b:vmk.rep16(v) for b,v in bkt["L3_x3"].items()}
      p2n7={b:vmk.m16(v,v) for b,v in p0n7.items()};p2e6={b:vmk.m16(v,v) for b,v in p0e6.items()}
      pm2,pm3=vmk.rep16(bkt["masks"][2]),vmk.rep16(bkt["masks"][3])
      for _ in range(2):
        chs=[]
        for _ in range(2):
          a08=[rng.u32()&0x0FFFFFFF for _ in range(8)];a18=[rng.u32() for _ in range(8)]
          wa0,wa1=vmk.ld(pack8(a08)),vmk.ld(pack8(a18));wna0,wa1c5=vmk.bn(wa0),vmk.swar8_add32(wa1,bcast8(C5_BASE))
          a1c5p=vmk.w8_planes(wa1c5,range(32));na0p=vmk.w8_planes(wna0,range(28));a1p=vmk.w8_planes(wa1,A1_USED)
          _,w0l,st21=vmk.eval_ck4(0,21,a1c5p,na0p,a1p,p0nm,p0ck,p0x3,p0n7)
          _,w0m,st25=vmk.eval_ck4(21,25,a1c5p,na0p,a1p,p0nm,p0ck,p0x3,p0n7,st21)
          e0h,w0h,_=vmk.eval_ck4(25,32,a1c5p,na0p,a1p,p0nm,p0ck,p0x3,p0n7,st25)
          h0=vmk.check_e5_f8(e0h,{**w0l,**w0m,**w0h},p0e6,pm0)
          e1h,w1h,_=vmk.eval_ck4(25,32,a1c5p,na0p,a1p,p1nm,p1ck,p1x3,p0n7,st25)
          h1=vmk.check_e5_f8(e1h,{**w0l,**w0m,**w1h},p0e6,pm1)
          chs.append((a08,a18,a1c5p,na0p,a1p,w0l,st21,h0,h1))
        Ac,Bc=chs[0],chs[1]
        ma1c5={b:vmk.m16(Ac[2][b],Bc[2][b]) for b in range(21,32)};mna0={b:vmk.m16(Ac[3][b],Bc[3][b]) for b in range(21,28)}
        ma1={b:vmk.m16(Ac[4][b],Bc[4][b]) for b in A1_USED if b>=21};mst21=tuple(vmk.m16(Ac[6][k],Bc[6][k]) for k in range(4))
        mwlo={b:vmk.m16(Ac[5][b],Bc[5][b]) for b in (0,1,2,9,10,11,12,18,19)}
        _,w2m,st252=vmk.eval_ck4(21,25,ma1c5,mna0,ma1,p2nm,p2ck,p2x3,p2n7,mst21)
        e2h,w2h,_=vmk.eval_ck4(25,32,ma1c5,mna0,ma1,p2nm,p2ck,p2x3,p2n7,st252)
        h2m=vmk.check_e5_f8(e2h,{**mwlo,**w2m,**w2h},p2e6,pm2)
        e3h,w3h,_=vmk.eval_ck4(25,32,ma1c5,mna0,ma1,p3nm,p3ck,p3x3,p2n7,st252)
        h3m=vmk.check_e5_f8(e3h,{**mwlo,**w2m,**w3h},p2e6,pm3);vmk.ad(0,1);vmk.cb(True);vmk.ad(0,1)
        for si in range(2):
          a08,a18,h0,h1=chs[si][0],chs[si][1],chs[si][7],chs[si][8]
          for sj in range(8):
            for gi in range(bkt["n_grp"]):
              for li in range(4):
                ef=bkt["raw"][li][gi]
                got=((h0 if li==0 else h1)>>(32*sj+gi))&1 if li<2 else (((h2m if li==2 else h3m)>>(32*sj+16*si+gi))&1 if gi<16 else 0)
                if ef is None:
                  if got!=0: mm+=1
                else:
                  a3k,a2k=ef[0],ef[1];atk=A3_TBL[A3_IDX_MAP[a3k]];e6k=(a2k+atk["c6"])&M32
                  e5k=(a18[sj]+C5_BASE-maj(A4,a3k,a2k))&M32;e4k=(a08[sj]+atk["cE4_base"]-maj(a3k,a2k,a18[sj]))&M32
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
      led_ok,t_cert,mem_b=check_exact_ledger(167,ops_cand_8,ops_prb_2,ops_rec_256,ops_k4_32,ops_f7_8,ops_step17,ops_deb8)
      l31=verify_lemma31_and_71();pa=verify_phase_a_bounded_cdcl();h3,_,h3x,_=verify_h3_within_cv(rng)
      if not (led_ok and l31 and pa and h3): mm+=1
      obs.update({"live_pairs_replayed":live_ok,"ops_prb_2":ops_prb_2,"ops_rec_256":ops_rec_256,"ops_k4_32":ops_k4_32,"ops_f7_8":ops_f7_8,"ops_step17":ops_step17,"ledger_time_log2":round(t_cert,5),"mem_bytes":mem_b,"lemma31_71_ok":int(l31),"phase_a_ok":int(pa),"h3_within_cv_ok":int(h3),"h3_cond_extra_coll":h3x})
      t1_extra={"ops_cand_8":ops_cand_8,"ops_deb_8":ops_deb8}
    vma=WordRAM256();ures=0
    for _ in range(32):
      w0,w1=rng.u256(),rng.u256()
      b0r=tuple((w0>>(32*i))&M32 for i in range(8))+tuple((w1>>(32*i))&M32 for i in range(8))
      scr=make_cv_sc(compress38(FIPS_IV,b0r),EPOCH_R_REF);alo=rng.u32()&0xFFFFF
      str_,ctr_=build_c20_tables(scr["c0_e0"],(alo+scr["c0_e0_20"])>>20);ob=vma.ops
      hm=vma.bs256_a0_straightline(scr,alo,str_,ctr_)
      if (vma.ops-ob)!=167: mm+=1
      for ln in range(256):
        ls,_,_=scalar_a0_rem(alo|(ln<<20),scr,EPOCH_R_REF)
        if bool((hm>>ln)&1)!=(ls>=0): mm+=1
        if ls>=0: ures+=1
    if t==0: obs.update({"uncond_res_pass":ures,"ops_a0_256":vma.ops//32,"mismatches":mm})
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
    w=rng.u32()
    if ((s0((w+D7)&M32)-s0(w))&M32)==T7: return w
K4_T10_REPS=((0x0A693DBC,0x82C0B90B,0x3A5A1A31,0xF0005F30),(0x0A893DDC,0x8B5ED84F,0x3A5A1A31,0x10005F30),(0x0A693DBC,0x82D2B90B,0x3A5A1A31,0xEFFF9F30),(0x0A893DDC,0x0B62984F,0xAA66D2B0,0x0FFF9F30),(0x0A693DBC,0x02CF390B,0xA708A81E,0x90005F30))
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
  return (ox==oy and mx!=my and etx[20]==e16_exp and e16_exp in HEADS9_ALL72 and pass_f7(mx[7]) and pass_f8(mx[8]) and pass_f9(mx[9]) and (((s0(my[10])-s0(mx[10]))&M32) in TOP5_T10_SET) and wtx[7:23]==wx[7:23]),cv,tuple(mx),tuple(my)
def run_q3_replica(req:dict)->list[dict]:
  exp_id=req["experiment_id"];pat8=enum_f8_pats();n8=len(pat8);im8=(~MASK8)&M32
  disj=int(carriers_disjoint_ok());NP=48;DR=(48,24,24,16,24,4);FTR=16384
  out,ests,frb,fv=[], [], 0, None
  for row in req["trials"]:
    t,seed=row["trial"],row["seed"]
    if t<8:
      rng=ShakeRng(f"{exp_id}:t{t}",seed);ti0=rng.below(72)
      e16x=(HEADS9_E16[ti0//8]+OFFS8[ti0%8])&M32;w16x,a16x=(e16x-RX16)&M32,(e16x+CX16)&M32
      ut=rng.below(2832);ti=0
      while ut>=TOP5_T10_CUM_K3[ti]: ti+=1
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
          if ((w25y-w25x)&M32)!=DW[25] or ((s1(w25x)+c27x)&M32)!=((s1(w25y)+c27y)&M32): continue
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
      passed=(frb==0 and disj==1 and l2m>=-73.5 and fv is not None)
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
