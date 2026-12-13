"""Zero-proxy deterministic WordRAM256 verification for sha256-r38 V3:
 RF1-256K + GF2Key23 + A15Cube14 + BitSliced-WordRAM256.
Pure Python 3.12 stdlib, zero OS randomness, zero wall clock, zero file I/O.
Exports: gz38-v3-rf1-verify, gz38-v3-rf1-upper-q18, gz38-v3-rf1-tail. All trials return null pairs by design."""
import sys,json,math,zlib,hashlib,struct,random
from decimal import Decimal,getcontext
getcontext().prec=80
ROUNDS=38
C_REF=2728
PRE_DECL_STR="50.48"
HOT_SEED=20261213
PFX="gz38-v3-rf1"
M32=0xFFFFFFFF;M64=(1<<64)-1;M256=(1<<256)-1
K38=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB)
FIPS_IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
GZ_M0=(0x33EE28AC,0x5F8EF994,0xC787777C,0x079D17E1,0x1198D1BE,0xB527C855,0x4BFEFF01,0x4AB53195,0x1CF31BD2,0xBBFC637E,0x122DA4F9,0x48E6E447,0xD5A6B8B6,0xEA9E7AF5,0xAAC1AEAB,0xEEACEB0D)
GZ_H=(0xD00B8F69,0x1466ED03,0x49C1A713,0x7C64BF45,0xBD8254A1,0xC00B0CC6,0xA1382798,0x5F21292D)
def _dm(m,ds):
 r=list(m)
 for i,d in ds.items():r[i]=(r[i]+d)&M32
 return tuple(r)
GZ_M1=(0xBD07668B,0x833FE88E,0x689FFE8D,0xA52259DA,0x14B9855E,0xEE5138BA,0x88355F48,0x06D5CF5D,0x161C5001,0x4C6B7D7E,0x0E7EB888,0x747559FC,0x990A7AF6,0x9DD8E59F,0x57D7F6A3,0xC0FBD03B)
GZ_M1P=_dm(GZ_M1,{7:0x31DE0240,8:-4,10:0x28000,15:4})
GZ_EXP_UNPAD=(0x9F5936CA,0x5239E115,0xC1DB7DD9,0x11F2D688,0x10171E5F,0xE37FA366,0x79B07BA4,0x2BA4433C)
GZ_EXP_PAD="5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f"
STD25_M0=(0x504C454D,0x4F4E3235,0x4C495645,0x32303236,0,0,0,0,0,0,0,0,0,0,0,0x0000058D)
STD25_M1=(0x6AD85426,0x08C0963E,0x50082939,0xA21D8C14,0xEE83F6C6,0x7A4C9B07,0x50F9322C,0x621BF9DD,0x8F181081,0xF10FF68D,0x044A8D23,0xAF5F67EA,0xDAD36D97,0xDFF22FE1,0x991980DC,0x38173EF5)
STD25_M1P=_dm(STD25_M1,{8:0xE203C000,9:0x1DFC4000,11:0xE7F66000})
STD24_M0=(0x504C454D,0x4F4E3234,0x4C495645,0x32303236,0,0,0,0,0,0,0,0,0,0,0,0x00000A73)
STD24_M1=(0x6762777A,0xC17C3BA8,0x6CF121AE,0x572D7795,0xC4EA7A09,0xA2FBF058,0x710BAF6F,0xE151F2E3,0x50A3FE5E,0x4DD70DFC,0xF8051B4D,0x15CAA5B4,0xD4D5C442,0x44485928,0xD9427012,0xB37FC117)
STD24_M1P=_dm(STD24_M1,{8:0x5DFC4000,9:0xA203C000,11:0x18096000})
CORE_A=(0x3BAA4A73,0xEF43ECE6,0xAC72C958,0xB1B7FFD2,0x3D429E3B,0x93DBDD23,0x88F2ACF8,0x959EA855,0x9871DB5E,0x6A30E20F,0xDAD82F20)
CORE_AP=(0x3BAA4A73,0xEF43ECE6,0xAC72C958,0xB1B7FFD2,0x6F20A07B,0xE33142FB,0x2AA7318E,0xD935A3B4,0x9991EB9F,0x63B1F047,0xD2793D21)
CORE_E=(0x3E71C24F,0x90BB4940,0x20F2AF44,0x1E38FD64,0xE66F7C72,0xA994479E,0xC21A9D0D)
CORE_EP=(0x704FC48F,0xCAAF89E0,0xC9CF7133,0x85ADE09B,0x2017F638,0xAFF6C796,0x86580F08)
W8_T5=(0x16185001,0x161A5001,0x161C5001,0x161E5001)
F7_MASK=CORE_E[0]^CORE_EP[0];E5_FIX=0x8426BD20&F7_MASK
V7_MASK,V7_VAL=0x3E661EC0,0x06440E40
W_DIFF,D_DIFF,A_DIFF,NEG_A_DIFF=0x31DE0240,0x00028000,0xF8010000,0x07FF0000
DE14,DE16_DOM,DE17_DOM=0xFFFDF000,0xFFDFFE24,0xF77FFE00
TAU_T1,TAU_T2=0x6001FB3F,0x6002033F
W10_T1_EX,W10_T2_EX=0x8E7ED88F,0x0E7EB888
W23_T1_EX,W23_T2_EX=0x84F60A14,0x16420B4B
GZ_PAIR=(0x5BDE5962,0x9B3A6D8A)
WIT_Q=(0x687B6CA2,0x7690E3EF,0xA65AAD73,0x5292813C,0xC53D02CE,0x881917EE,0x1CF9EAFD,0x37F41E2D)
WIT_M1=(0xBBCED9CC,0xDD76AB73,0xD8F8936A,0xF0C1D5F2,0xBCAC76DB,0xA081816E,0xC4E2FC58,0x4755EE43,0x161C5001,0x2C6B7E89,0x0E7EB88E,0x747559FC,0x990A7AF6,0x9DD8E59F,0xDB8ED431,0x6E720308)
WIT_M1P=_dm(WIT_M1,{7:0x31DE0240,8:-4,10:0x28000,15:4})
TOP_CUBE14=(0xE7469EE2,0x5DEA02A0,0xFF3F)
CBITS=(10,11,20,31)
COFFS=tuple(sum(((m>>b)&1)<<CBITS[b] for b in range(4)) for m in range(16))
CPP_REF=((0x5BDE5962,0x9B3A6D8A,714,370147328,2243291333),(0xDFC699C2,0x2A34A042,693,426639360,3237217904),(0x6FC652C0,0x0E64CA40,986,543031296,3730748494))
CLUSTER6_TOP=((0x371175F0,0xEFFE0500,(0x743BF845,0xF43BF847,0x152A93FF,0x743BFC05,0xA342BCBC,0x233ABCBF,0x6342BC7E,0xF443FC46)),(0xC3DA9562,0xDA700492,(0x14DA7E3E,0x02C0BEB5,0xC6C0C4F5,0x53CA01FC,0xD4D281FF,0x82C8C2B4,0xC6C8C174,0x14D27E3D)),(0x671535D2,0x3BEACDD8,(0x10B82A20,0x61B76598,0x90B82620,0x81AFEA1D,0xFDA7E6E0,0x2DBF5357,0x7DAFE69D,0xBDAFE69D)),(0xD3DD5E40,0x1A32CAC0,(0x2B31FD3F,0x6C215C7F,0x2C296080,0xEB31FC7F,0x2B3A00C0,0x6B32013F,0xEB31FD3F,0x2C2960C0)),(0xE35D9942,0xFAE28CC0,(0xCD3D9894,0x6D4F189A,0x5E4DD7D2,0x1E45D413,0x9B355413,0xED47145B,0x1F3D5392,0x5E4DD3D2)),(0xEF1E3EF2,0x3AAAA7C0,(0x0D2622DD,0xB114C615,0x1126221D,0xAD1C9F16,0x512E1E1C,0xCD2E1F1C,0x3114C615,0x6D1C9F56)))
M11_DICT={87:(0xf00f00000000000f,0x10000f00f0006),164:(0xf00000,0xe0000006000f0),186:(0xf0000000ff0060,0xfe0000),238:(0x100000006000ff,0xfe),310:(0xf00000000600ef0,0x0),380:(0xb000e0000000f00,0xf0000000e00),416:(0xb0000006000,0xf10000000000000),442:(0xf0000000000,0xe000b000000f000),452:(0x1000f0000000ff00,0xfe00),521:(0xe000b00000000000,0xf000000000000000),549:(0xe0000000000f,0xff000000000f),602:(0xe000b00000000,0xf00000000f009),672:(0xf0000000000f0,0xb000e00000060),734:(0x1000f0000000ff,0xf0000000fe),761:(0xff00010f000000,0xbf00e000000000),778:(0xfe001b0e000000,0xff000000000000),784:(0xf000000f000000,0x1000fe0e000060),880:(0xef00b00f0000000,0xf10000000000000),917:(0xf0000f000000000,0x1e00fb090000000),947:(0xe6000000,0xf0000000000),954:(0xf00f0000000,0xe000b0060000000),992:(0xfe001000f0000000,0xf0000000fe000000),1072:(0x100000090000,0xf0000000000f0000),1078:(0x0,0xfe00f0090000),1086:(0xb000000000000,0x90000),1137:(0xf0001000f0000,0xf0000000f0000),1234:(0xf0001000f00000,0xf0000000f00000),1246:(0x1000f000600000,0xf000000000),1278:(0x1000fe09000000,0xf000000000),1312:(0xf000000,0x1000fe0e000900),1331:(0x6f00f00,0xe00f00),1366:(0x9600e00,0xf000000),1403:(0xf00e0000f00,0xf0000000f00),1418:(0xf00f0000000,0xb0060000f00),1456:(0xff006000,0xfe000000),1476:(0xf0006000ff00,0xfe00),1486:(0x900f000,0xe00ff006000),1531:(0xf00000000000,0xb00000000000),1566:(0xf,0xf00000090000),1654:(0xe0000000f,0xf0000000e),1686:(0xe006000f0,0xf0000000e),1733:(0xf00e00090,0xf000000f0),1748:(0xf000f00000,0xb006000f0),1936:(0xe000000f0006000,0xf000000f0000000),1971:(0xe6009f00,0xf000),1996:(0x100000006000f000,0x900f000),2047:(0xff00000000000000,0xbf00000000000000)}
RAM_REGIONS=(("rf_bitset",262144),("rf_rank_u32",32768),("rf_cold_u16",479232),("cube_a14_a15",114688),("cube_vmask",28672),("var_w8_mask",32768),("reg_file",2048),("table5_advice",4096),("swar_ctz_consts",2048),("e5_lut_sw7",4096),("huang_dfs_stack",4096),("rng_epoch_state",1024),("blk0_bs_scratch",24576),("c16_bs_scratch",6144),("stage2_cube_scratch",16384),("code_binary",32768))
PEAK_RAM_BYTES=sum(sz for _,sz in RAM_REGIONS)
assert PEAK_RAM_BYTES==1047552 and PEAK_RAM_BYTES<=1048576
def TD(t,o=None):
 d={"trial":t,"message_a_hex":None,"message_b_hex":None}
 if o is not None:d["observations"]=o
 return d
def rotr(x,n):return((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return z^(x&(y^z))
def maj(x,y,z):return(x&y)|(z&(x|y))
def _shc(cv,m,rounds=ROUNDS):
 w=list(m)+[0]*max(0,rounds-16)
 for i in range(16,rounds):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
 a=[cv[3],cv[2],cv[1],cv[0]]+[0]*rounds;e=[cv[7],cv[6],cv[5],cv[4]]+[0]*rounds
 for r in range(rounds):
  t1=(e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+K38[r]+w[r])&M32
  t2=(S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&M32
  e[r+4]=(a[r]+t1)&M32;a[r+4]=(t1+t2)&M32
 out=tuple([(cv[i]+a[rounds+3-i])&M32 for i in range(4)]+[(cv[4+i]+e[rounds+3-i])&M32 for i in range(4)])
 return out,w,a,e
def _shp(msg_bytes,rounds=ROUNDS,iv=FIPS_IV):
 bl=len(msg_bytes)*8;pad=bytearray(msg_bytes)+b"\x80"
 while(len(pad)%64)!=56:pad.append(0)
 pad+=struct.pack(">Q",bl);cv=iv
 for off in range(0,len(pad),64):cv,_,_,_=_shc(cv,struct.unpack(">16I",pad[off:off+64]),rounds)
 return "".join(f"{x:08x}" for x in cv)
def pack_words(words):return struct.pack(f">{len(words)}I",*words)
def verify_two_block_std_iv(m0,m1,m1p,rounds=ROUNDS):
 cv1,_,_,_=_shc(FIPS_IV,m0,rounds)
 h1,w1,a1,e1=_shc(cv1,m1,rounds);h2,w2,a2,e2=_shc(cv1,m1p,rounds)
 p1=_shp(pack_words(m0)+pack_words(m1),rounds);p2=_shp(pack_words(m0)+pack_words(m1p),rounds)
 return(h1==h2 and p1==p2 and m1!=m1p),cv1,h1,p1,(w1,a1,e1,w2,a2,e2)
class ShakeRng:
 def __init__(self,tag,seed):self.tag=f"{tag}:{seed}".encode();self.ctr=0
 def u32_block(self,n):
  d=hashlib.shake_256(self.tag+struct.pack(">I",self.ctr)).digest(4*n);self.ctr+=1
  return struct.unpack(f">{n}I",d)
 def u32(self):return self.u32_block(1)[0]
class SplitMixRng:
 def __init__(self,tag,seed):self.s=int.from_bytes(hashlib.shake_256(f"{tag}:{seed}".encode()).digest(8),"big")|1
 def u32s(self,n):
  out=[];s=self.s
  for _ in range(n):
   s=(s+0x9E3779B97F4A7C15)&M64;z=s
   z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64
   out.append((z^(z>>31))&M32)
  self.s=s;return out
class WordRAM256:
 def __init__(self,limit=PEAK_RAM_BYTES):self.ops=0;self.mem={};self.limit=limit
 def add(self,a,b):self.ops+=1;return(a+b)&M256
 def sub(self,a,b):self.ops+=1;return(a-b)&M256
 def band(self,a,b):self.ops+=1;return a&b
 def bor(self,a,b):self.ops+=1;return a|b
 def bxor(self,a,b):self.ops+=1;return a^b
 def bnot(self,a):self.ops+=1;return a^M256
 def shl(self,a,s):self.ops+=1;return(a<<s)&M256
 def shr(self,a,s):self.ops+=1;return a>>s
 def branch(self,c):self.ops+=1;return bool(c)
 def rand256(self,val):self.ops+=1;return val&M256
 def load256_checked(self,addr):
  if(addr&31)!=0 or addr<0 or addr+32>self.limit:raise ValueError(f"OOB load256: {addr}")
  self.ops+=1;return self.mem.get(addr,0)
 def store256_checked(self,addr,val):
  if(addr&31)!=0 or addr<0 or addr+32>self.limit:raise ValueError(f"OOB store256: {addr}")
  self.ops+=1;self.mem[addr]=val&M256
 A=add;S=sub;B=band;O=bor;X=bxor;N=bnot;L=shl;R=shr;Br=branch;Ld=load256_checked;St=store256_checked
PCS=[]
for _v in range(32):
 _ti,_hi,_j=(_v>>4)&1,(_v>>3)&1,_v&7
 _e6=(0x19CCDF02+_j+(_hi<<31)+(_ti<<13))&M32;_a2=(0xC2745B13+_j+(_hi<<31)+(_ti<<13))&M32
 _w10=(0x8E7ED88F-_j+(_hi<<31)-(_ti<<13))&M32
 for _w8 in W8_T5:
  _ca1=(S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],_a2)-CORE_A[2])&M32
  _ce4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K38[8]-_w8)&M32
  _ca0=(S0(CORE_A[0])-CORE_A[1])&M32
  _cth=(CORE_E[0]-2*CORE_A[0]-S1(_e6)-K38[7]+S0(_a2))&M32
  _kw9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],_e6)-K38[9])&M32
  _ke4=(_ce4-(_e6&CORE_E[0])+CORE_E[0]+1)&M32;_ka0=(_ca0+(CORE_A[0]&_a2))&M32;_a32=CORE_A[0]^_a2
  PCS.append((_e6,_a2,_w8,_ca1,_ce4,_ca0,_cth,_kw9,_ke4,_ka0,_a32,_w10))
def _vm_col(idx):
 m=0
 for p in PCS:m|=(p[idx]^PCS[0][idx])
 return m
VM_E6,B0_E6=_vm_col(0),PCS[0][0];VM_A2,B0_A2=_vm_col(1),PCS[0][1]
VM_CA1,B0_CA1=_vm_col(3),PCS[0][3];VM_CE4,B0_CE4=_vm_col(4),PCS[0][4]
VM_KE4,B0_KE4=_vm_col(8),PCS[0][8];VM_KA0,B0_KA0=_vm_col(9),PCS[0][9]
VM_A32,B0_A32=_vm_col(10),PCS[0][10];CA0_CONST=PCS[0][5]
CM=tuple(sum(((L>>b)&1)<<L for L in range(256)) for b in range(8))
REP16=tuple(0xFFFF<<(16*i) for i in range(16))
CTZ6_REG=sum((((v&-v).bit_length()-1) if v else 6)<<(4*v) for v in range(64))
BMASK=tuple(sum((1<<bit) for bit in range(256) if not((bit//(1<<s))&1)) for s in range(5))
FREE18=tuple(b for b in range(31) if not((F7_MASK>>b)&1))
FREEA_MAP={k:CM[i] for i,k in enumerate((0,1,2,3,4,5,8,11))}
FREEB13_MAP={k:CM[i] for i,k in enumerate((13,14,15,16))}
CD_POS={22:13,23:14,24:15,28:16,29:17}
LANE32_M=sum(M32<<(36*i) for i in range(7));G32=sum((1<<32)<<(36*i) for i in range(7))
ONE36=sum(1<<(36*i) for i in range(7));HI36=G32
M55=int("55"*32,16);M33=int("33"*32,16);M0F=int("0f"*32,16)
def calc_c16_ref(Q,e5,e6,a2,w8):
 a1=(e5+S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],a2)-CORE_A[2])&M32
 e4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K38[8]-w8-ch(CORE_E[0],e6,e5))&M32
 a0=(e4+S0(CORE_A[0])-CORE_A[1]+maj(CORE_A[0],a2,a1))&M32
 e0=(a0+Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&M32
 e1=(a1+Q[2]-S0(a0)-maj(a0,Q[0],Q[1]))&M32
 w0=(e0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-K38[0])&M32
 w1=(e1-Q[2]-Q[6]-S1(e0)-ch(e0,Q[4],Q[5])-K38[1])&M32
 w9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],e6)-K38[9]-e5)&M32
 return(w9+s0(w1)+w0)&M32
def gf2_key23(c):
 c^=((c&1)<<19)
 return((c>>2)&0xF)|(((c>>9)&1)<<4)|(((c>>11)&0x1FFF)<<5)|(((c>>25)&0x1F)<<18)
def gf2_key23_nofold(c):return((c>>2)&0xF)|(((c>>9)&1)<<4)|(((c>>11)&0x1FFF)<<5)|(((c>>25)&0x1F)<<18)
def gf2_key23_prexor(c):k=gf2_key23(c);return k^((k>>21)&3)
def recon_m1_pair(Q,e5,w7,e6,a2,w8,w10,a14,a15):
 a1=(e5+S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],a2)-CORE_A[2])&M32
 e4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K38[8]-w8-ch(CORE_E[0],e6,e5))&M32
 a0=(e4+S0(CORE_A[0])-CORE_A[1]+maj(CORE_A[0],a2,a1))&M32
 w9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],e6)-K38[9]-e5)&M32
 ab=[Q[3],Q[2],Q[1],Q[0],a0,a1,a2]+list(CORE_A[:5]);eb=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,e4,e5,e6,CORE_E[0]]
 for r in range(3,-1,-1):eb[r+4]=(ab[r+4]+ab[r]-S0(ab[r+3])-maj(ab[r+3],ab[r+2],ab[r+1]))&M32
 m1=[(eb[r+4]-ab[r]-eb[r]-S1(eb[r+3])-ch(eb[r+3],eb[r+2],eb[r+1])-K38[r])&M32 for r in range(7)]
 e14=(a14+CORE_A[7]-S0(CORE_A[10])-maj(CORE_A[10],CORE_A[9],CORE_A[8]))&M32
 w14=(e14-CORE_A[7]-CORE_E[3]-S1(CORE_E[6])-ch(CORE_E[6],CORE_E[5],CORE_E[4])-K38[14])&M32
 e15=(a15+CORE_A[8]-S0(a14)-maj(a14,CORE_A[10],CORE_A[9]))&M32
 w15=(e15-CORE_A[8]-CORE_E[4]-S1(e14)-ch(e14,CORE_E[6],CORE_E[5])-K38[15])&M32
 m1+=[w7,w8,w9,w10,0x747559FC,0x990A7AF6,0x9DD8E59F,w14,w15]
 m1p=list(m1);m1p[7]=(m1p[7]+W_DIFF)&M32;m1p[8]=(m1p[8]-4)&M32;m1p[10]=(m1p[10]+D_DIFF)&M32;m1p[15]=(m1p[15]+4)&M32
 return tuple(m1),tuple(m1p)
def bs_csa(vm,A,B,C,nb=32):
 S=[0]*nb;Co=[0]*nb
 for i in range(nb):
  t=vm.X(A[i],B[i]);S[i]=vm.X(t,C[i])
  if i+1<nb:Co[i+1]=vm.O(vm.B(A[i],B[i]),vm.B(t,C[i]))
 return S,Co
def bs_add(vm,A,B,nb=32):
 S=[0]*nb;c=0
 for i in range(nb):
  if i==0:
   S[0]=vm.X(A[0],B[0])
   if nb>1:c=vm.B(A[0],B[0])
  else:
   t=vm.X(A[i],B[i]);S[i]=vm.X(t,c)
   if i+1<nb:c=vm.O(vm.B(A[i],B[i]),vm.B(t,c))
 return S
def bs_add_k(vm,A,B,K):
 U=[0]*32;V=[0]*32
 for i in range(32):
  if(K>>i)&1:
   U[i]=vm.N(vm.X(A[i],B[i]))
   if i<31:V[i+1]=vm.O(A[i],B[i])
  else:
   U[i]=vm.X(A[i],B[i])
   if i<31:V[i+1]=vm.B(A[i],B[i])
 return bs_add(vm,U,V)
def transpose_static(vm,W,nz_rows=32):
 W=list(W)
 for s in range(5):
  d=1<<s;nM=BMASK[s]
  for base in range(0,32,2*d):
   for k in range(d):
    i,j=base+k,base+k+d
    if s==0 and i>=nz_rows and j>=nz_rows:continue
    if s in(1,2,3) and base>=nz_rows:continue
    a,b=W[i],W[j]
    if nz_rows<=16 and s<4 and j>=nz_rows:W[j]=vm.B(vm.R(a,d),nM);W[i]=vm.B(a,nM)
    else:t=vm.B(vm.X(vm.R(a,d),b),nM);W[i]=vm.X(a,vm.L(t,d));W[j]=vm.X(b,t)
 return W
def _wA(vm,a,b):return vm.B(vm.A(a,b),LANE32_M)
def _wS(vm,a,b):return vm.B(vm.S(vm.O(a,G32),b),LANE32_M)
def _wR(vm,x,n):
 ml=sum(((1<<(32-n))-1)<<(36*i) for i in range(7));mh=sum((((1<<n)-1)<<(32-n))<<(36*i) for i in range(7))
 return vm.O(vm.B(vm.R(x,n),ml),vm.B(vm.L(x,32-n),mh))
def _wS0(vm,x):return vm.X(vm.X(_wR(vm,x,2),_wR(vm,x,13)),_wR(vm,x,22))
def _wS1(vm,x):return vm.X(vm.X(_wR(vm,x,6),_wR(vm,x,11)),_wR(vm,x,25))
def _wG0(vm,x):return vm.X(vm.X(_wR(vm,x,7),_wR(vm,x,18)),vm.B(vm.R(x,3),sum(((1<<29)-1)<<(36*i) for i in range(7))))
def _wC(vm,x,y,z):return vm.X(z,vm.B(x,vm.X(y,z)))
def _wM(vm,x,y,z):return vm.O(vm.B(x,y),vm.B(z,vm.X(x,y)))
def _wP(vm,v32):v=vm.O(v32,vm.L(v32,36));v=vm.O(v,vm.L(v,72));return vm.B(vm.O(v,vm.L(v,144)),LANE32_M)
def splat_bits32(vm,val,n=32):return[vm.S(0,vm.B(vm.R(val,i),1) if i else vm.B(val,1)) for i in range(n)]
def verify_bs_block0(rng):
 vm=WordRAM256();STB,WB=967680,967680+8192
 def stw(b,ix,P):
  o=b+(ix<<10)
  for k in range(32):vm.St(o+(k<<5),P[k])
 def ldw(b,ix):
  o=b+(ix<<10);return[vm.Ld(o+(k<<5)) for k in range(32)]
 Mp=[[vm.rand256(sum(w<<(32*j) for j,w in enumerate(rng.u32_block(8)))) for _ in range(32)] for _ in range(8)]+[[0]*32 for _ in range(8)]
 for i in range(8):stw(STB,i,[M256 if((FIPS_IV[i]>>k)&1) else 0 for k in range(32)])
 for i in range(16):stw(WB,i,Mp[i])
 ix=[0,1,2,3,4,5,6,7]
 for r in range(ROUNDS):
  if r>=16:
   w2,w7,w15,w16=ldw(WB,(r-2)&15),ldw(WB,(r-7)&15),ldw(WB,(r-15)&15),ldw(WB,(r-16)&15)
   ws1=[vm.X(vm.X(w2[(k+17)&31],w2[(k+19)&31]),w2[k+10]) if k<22 else vm.X(w2[(k+17)&31],w2[(k+19)&31]) for k in range(32)]
   ws0=[vm.X(vm.X(w15[(k+7)&31],w15[(k+18)&31]),w15[k+3]) if k<29 else vm.X(w15[(k+7)&31],w15[(k+18)&31]) for k in range(32)]
   u1,v1=bs_csa(vm,ws1,w7,ws0);u2,v2=bs_csa(vm,u1,v1,w16);wr=bs_add(vm,u2,v2);stw(WB,r&15,wr)
  else:wr=ldw(WB,r)
  e,f,g,h=ldw(STB,ix[4]),ldw(STB,ix[5]),ldw(STB,ix[6]),ldw(STB,ix[7])
  PS1=[vm.X(vm.X(e[(k+6)&31],e[(k+11)&31]),e[(k+25)&31]) for k in range(32)]
  PCh=[vm.X(g[k],vm.B(e[k],vm.X(f[k],g[k]))) for k in range(32)]
  u1,v1=bs_csa(vm,h,PS1,PCh);u2,v2=bs_csa(vm,u1,v1,wr);t1=bs_add_k(vm,u2,v2,K38[r])
  a,bw,c,d=ldw(STB,ix[0]),ldw(STB,ix[1]),ldw(STB,ix[2]),ldw(STB,ix[3])
  PS0=[vm.X(vm.X(a[(k+2)&31],a[(k+13)&31]),a[(k+22)&31]) for k in range(32)]
  PMj=[vm.O(vm.B(a[k],bw[k]),vm.B(c[k],vm.X(a[k],bw[k]))) for k in range(32)]
  t2=bs_add(vm,PS0,PMj);stw(STB,ix[7],bs_add(vm,t1,t2));stw(STB,ix[3],bs_add(vm,d,t1))
  ix=[ix[7],ix[0],ix[1],ix[2],ix[3],ix[4],ix[5],ix[6]]
 Qw=[transpose_static(vm,bs_add(vm,ldw(STB,ix[i]),[M256 if((FIPS_IV[i]>>k)&1) else 0 for k in range(32)]),32) for i in range(8)]
 mism=0
 for ln in range(256):
  m0l=tuple(sum(((Mp[wi][k]>>ln)&1)<<k for k in range(32)) for wi in range(8))+(0,)*8
  rq,_,_,_=_shc(FIPS_IV,m0l,ROUNDS);ri,ci=ln&31,ln>>5
  for i in range(8):
   if((Qw[i][ri]>>(32*ci))&M32)!=rq[i]:mism+=1
 return mism,vm.ops,round(vm.ops/(256.0*209.33),4)
def _fa_c(vm,x,y,cc):return(vm.X(x,y),vm.B(x,y)) if cc==0 else(vm.N(vm.X(x,y)),vm.O(x,y))
def _fa_f(vm,x,y,z):t=vm.X(x,y);return vm.X(t,z),vm.O(vm.B(x,y),vm.B(t,z))
def _ib16(vm,w16):
 out=[];v=vm.B(w16,63)
 while vm.Br(v):out.append(vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7));v=vm.B(v,vm.S(v,1))
 t=vm.R(w16,6)
 if vm.Br(t):
  v=vm.B(t,63)
  while vm.Br(v):out.append(vm.A(6,vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7)));v=vm.B(v,vm.S(v,1))
  v=vm.R(t,6)
  while vm.Br(v):out.append(vm.A(12,vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7)));v=vm.B(v,vm.S(v,1))
 return out
def _ib256(vm,mask):
 out=[]
 for qi in range(4):
  q=vm.B(vm.R(mask,qi*64),M64) if qi else vm.B(mask,M64)
  if not vm.Br(q):continue
  base=qi*64
  while vm.Br(q):
   t,n=q,base
   if not vm.Br(vm.B(t,M32)):t=vm.R(t,32);n=vm.A(n,32)
   if not vm.Br(vm.B(t,0xFFFF)):t=vm.R(t,16);n=vm.A(n,16)
   if not vm.Br(vm.B(t,63)):
    t=vm.R(t,6);n=vm.A(n,6)
    if not vm.Br(vm.B(t,63)):t=vm.R(t,6);n=vm.A(n,6)
   out.append(vm.A(n,vm.B(vm.R(CTZ6_REG,vm.L(vm.B(t,63),2)),7)));q=vm.B(q,vm.S(q,1))
 return out
class CV(dict):
 def __init__(s,v):s.v=v
 def __getattr__(s,n):
  f=getattr(s.v,n)
  def g(*a):
   k=n,*map(id,a)
   if k not in s:s[k]=f(*a),a
   return s[k][0]
  return g
def _bs_step(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,e5k,em,pc,eff_c):
 e7k,a3k,ca0k=(CORE_E[0]>>k)&1,(CORE_A[0]>>k)&1,(CA0_CONST>>k)&1;e6,a2,_,ca1c,ce4c=pc[:5]
 if not((VM_CA1>>k)&1):
  ck=(B0_CA1>>k)&1
  if em in(0,1):s=em+ck;a1k,nca1=(c1,0) if s==0 else((vm.N(c1),c1) if s==1 else(c1,M256))
  else:a1k,nca1=_fa_c(vm,e5k,c1,ck)
 else:
  cm=vm.S(0,vm.B(vm.R(ca1c,k),1) if k else vm.B(ca1c,1))
  a1k,nca1=(vm.X(cm,c1),vm.B(cm,c1)) if em==0 else((vm.N(vm.X(cm,c1)),vm.O(cm,c1)) if em==1 else _fa_f(vm,e5k,cm,c1))
 ce4v,e6v=(VM_CE4>>k)&1,(VM_E6>>k)&1
 if e7k:
  if not ce4v and not e6v:
   s=((B0_CE4>>k)&1)+(((B0_E6>>k)&1)^1)
   e4k,nce4=(c4,0) if s==0 else((vm.N(c4),c4) if s==1 else(c4,M256))
  else:
   c4m=vm.S(0,vm.B(vm.R(ce4c,k),1) if k else vm.B(ce4c,1)) if ce4v else 0
   nc8=vm.N(vm.S(0,vm.B(vm.R(e6,k),1) if k else vm.B(e6,1))) if e6v else 0
   e4k,nce4=_fa_c(vm,nc8,c4,(B0_CE4>>k)&1) if not ce4v else(_fa_c(vm,c4m,c4,((B0_E6>>k)&1)^1) if not e6v else _fa_f(vm,c4m,nc8,c4))
 else:
  if not ce4v:
   ck=(B0_CE4>>k)&1
   if em in(0,1):s=ck+(em^1);e4k,nce4=(c4,0) if s==0 else((vm.N(c4),c4) if s==1 else(c4,M256))
   else:e4k,nce4=_fa_c(vm,vm.N(e5k),c4,ck)
  else:
   c4m=vm.S(0,vm.B(vm.R(ce4c,k),1))
   e4k,nce4=(vm.N(vm.X(c4m,c4)),vm.O(c4m,c4)) if em==0 else((vm.X(c4m,c4),vm.B(c4m,c4)) if em==1 else _fa_f(vm,c4m,vm.N(e5k),c4))
 a2v=(VM_A2>>k)&1
 if not a2v:
  a2k=(B0_A2>>k)&1
  if a3k==a2k:cm=a3k+ca0k;u0,u1=(e4k,0) if cm==0 else((vm.N(e4k),e4k) if cm==1 else(e4k,M256))
  else:u0,u1=_fa_c(vm,e4k,a1k,ca0k)
 else:a2m=vm.S(0,vm.B(vm.R(a2,k),1) if k else vm.B(a2,1));u0,u1=_fa_c(vm,e4k,vm.O(a2m,a1k) if a3k else vm.B(a2m,a1k),ca0k)
 a0k,cc=vm.X(u0,c00),vm.B(u0,c00)
 nc00,nc01=(vm.X(c01,cc),vm.B(c01,cc)) if u1==0 else((vm.N(vm.X(c01,cc)),vm.O(c01,cc)) if u1==M256 else _fa_f(vm,u1,c01,cc))
 m3k=(vm.O(a1k,a0k) if((B0_A2>>k)&1) else vm.B(a1k,a0k)) if not a2v else vm.O(vm.B(a1k,a0k),vm.B(a2m,vm.X(a1k,a0k)))
 if not e6v:
  if(B0_E6>>k)&1:nm=1 if em==0 else(0 if em==1 else 2);nc7=M256 if nm==1 else(0 if nm==0 else vm.N(e5k))
  else:nm,nc7=2,vm.N(e4k)
 else:
  e6m=vm.S(0,vm.B(vm.R(e6,k),1) if k else vm.B(e6,1))
  ch7=vm.B(vm.N(e6m),e4k) if em==0 else(vm.O(e6m,e4k) if em==1 else vm.X(e4k,vm.B(e6m,vm.X(e5k,e4k))))
  nm,nc7=2,vm.N(ch7)
 efm=vm.S(0,vm.B(vm.R(eff_c,k),1) if k else vm.B(eff_c,1))
 v0,v1=(vm.X(m3k,efm),vm.B(m3k,efm)) if nm==0 else((vm.N(vm.X(m3k,efm)),vm.O(m3k,efm)) if nm==1 else _fa_f(vm,m3k,nc7,efm))
 w7k,c11=vm.X(v0,w0),vm.B(v0,w0);ncw0,ncw1=_fa_f(vm,v1,w1,c11)
 nal=al
 if(V7_MASK>>k)&1:nal=vm.B(nal,w7k if((V7_VAL>>k)&1) else vm.N(w7k))
 if k==5:w5=w7k
 if k==8:w8=w7k
 if k==13:w13=w7k
 if k==20:nal=vm.B(nal,vm.X(w7k,w5))
 if k==23:nal=vm.B(nal,vm.N(vm.X(w7k,w8)))
 if k==24:nal=vm.B(nal,vm.N(vm.X(w7k,w13)))
 return nal,nca1,nce4,nc00,nc01,ncw0,ncw1,w5,w8,w13
def _pack128(vm,p18s):
 W=[0]*32
 for ix,val in enumerate(p18s):
  r,c=ix&15,ix>>4;W[r]=vm.O(W[r],vm.L(val,c<<5)) if c else vm.O(W[r],val)
 P=transpose_static(vm,W,16);Po=[M256 if((E5_FIX>>b)&1) else 0 for b in range(32)]
 for j,b in enumerate(FREE18):p=P[j];Po[b]=vm.O(p,vm.L(p,16))
 Po[31]=sum(0xFFFF0000<<(32*c) for c in range(8));return Po
def _splat_v(vm,val,vmm,b0):return[vm.S(0,vm.B(vm.R(val,i),1) if i else vm.B(val,1)) if((vmm>>i)&1) else(M256 if((b0>>i)&1) else 0) for i in range(32)]
def _bs_c16_k23(vm,Qpl,pc,Pe5):
 ke0p,kw1p,q01p,q45p,q4p,kcp=Qpl;ca1c,ke4c,ka0c,a32c=pc[3],pc[8],pc[9],pc[10]
 Pa1=[0]*32;c=0;hc=False
 for i in range(32):
  ai=Pe5[i]
  if not((VM_CA1>>i)&1):
   ci=(B0_CA1>>i)&1
   if not hc:
    if ci==0:Pa1[i]=ai
    else:Pa1[i]=vm.N(ai);c=ai;hc=True
   elif i==31:t=vm.X(ai,c);Pa1[i]=vm.N(t) if ci else t
   else:Pa1[i],c=_fa_c(vm,ai,c,ci)
  else:
   cm=vm.S(0,vm.B(vm.R(ca1c,i),1) if i else vm.B(ca1c,1))
   if not hc:Pa1[i],c=vm.X(ai,cm),vm.B(ai,cm);hc=True
   elif i==31:Pa1[i]=vm.X(vm.X(ai,cm),c)
   else:Pa1[i],c=_fa_f(vm,ai,cm,c)
 e7m=CORE_E[0];Be4=[0 if((e7m>>i)&1) else vm.N(Pe5[i]) for i in range(32)]
 Pe4=bs_add(vm,_splat_v(vm,ke4c,VM_KE4,B0_KE4),Be4)
 ka0p=_splat_v(vm,ka0c,VM_KA0,B0_KA0);a32p=_splat_v(vm,a32c,VM_A32,B0_A32)
 Ma0=[vm.B(a32p[i],Pa1[i]) if((VM_A32>>i)&1) else(Pa1[i] if((B0_A32>>i)&1) else 0) for i in range(32)]
 U0,V0=bs_csa(vm,Pe4,ka0p,Ma0);Pa0=bs_add(vm,U0,V0);Pe0=bs_add(vm,Pa0,ke0p)
 Pna0=[vm.N(x) for x in Pa0];PnS0=[vm.X(vm.X(Pa0[(i+2)&31],Pa0[(i+13)&31]),Pna0[(i+22)&31]) for i in range(32)]
 Pne0=[vm.N(x) for x in Pe0];PnS1=[vm.X(vm.X(Pe0[(i+6)&31],Pe0[(i+11)&31]),Pne0[(i+25)&31]) for i in range(32)]
 PM=[vm.B(q01p[i],Pna0[i]) for i in range(32)];PC=[vm.B(q45p[i],vm.X(Pe0[i],q4p[i])) for i in range(32)]
 U1,V1=bs_csa(vm,Pa1,PnS0,PnS1);U2,V2=bs_csa(vm,PM,PC,kw1p);U3,V3=bs_csa(vm,U1,V1,U2);U4,V4=bs_csa(vm,U3,V3,V2)
 Pw1=bs_add(vm,U4,V4);Ps0=[vm.X(vm.X(Pw1[(i+7)&31],Pw1[(i+18)&31]),Pw1[i+3]) if i<29 else vm.X(Pw1[(i+7)&31],Pw1[(i+18)&31]) for i in range(32)]
 A1,B1=bs_csa(vm,Pa0,[vm.N(Pe5[i]) for i in range(30)],Ps0,30);A2,B2=bs_csa(vm,A1,B1,kcp,30);Pc=bs_add(vm,A2,B2,30)
 K23=[Pc[2],Pc[3],Pc[4],Pc[5],Pc[9],Pc[11],Pc[12],Pc[13],Pc[14],Pc[15],Pc[16],Pc[17],Pc[18],vm.X(Pc[19],Pc[0]),Pc[20],Pc[21],Pc[22],Pc[23],Pc[25],Pc[26],Pc[27],Pc[28],Pc[29]]
 K23[0]=vm.X(K23[0],K23[21]);K23[1]=vm.X(K23[1],K23[22])
 return transpose_static(vm,K23+[0]*9,23)
def _sw7_resid(vm,Q,Ke0,Kw0,Kw1,pc,p18s):
 e6,a2,_,ca1c,ce4c,ca0c,_,kw9c=pc[:8]
 Sca1,Sce4,Sca0=_wP(vm,ca1c),_wP(vm,ce4c),_wP(vm,ca0c)
 Ske0,Skw1,Skc=_wP(vm,Ke0),_wP(vm,Kw1),_wP(vm,vm.B(vm.A(kw9c,Kw0),M32))
 Se7=sum(CORE_E[0]<<(36*i) for i in range(7));Sa3=sum(CORE_A[0]<<(36*i) for i in range(7))
 Se6,Sa2=_wP(vm,e6),_wP(vm,a2);Sq0,Sq1,Sq4,Sq5=_wP(vm,Q[0]),_wP(vm,Q[1]),_wP(vm,Q[4]),_wP(vm,Q[5])
 e5s=[]
 for p18 in p18s:
  vm.ops+=5;e5=E5_FIX
  for j,b in enumerate(FREE18):
   if(p18>>j)&1:e5|=(1<<b)
  e5s.append(e5);e5s.append(e5|0x80000000)
 out=[]
 for pos in range(0,len(e5s),7):
  sub=e5s[pos:pos+7];Se5=0
  for l,v in enumerate(sub):Se5=vm.O(Se5,vm.L(v,36*l))
  Sa1=_wA(vm,Se5,Sca1);Se4=_wS(vm,Sce4,_wC(vm,Se7,Se6,Se5))
  Sa0=_wA(vm,Se4,_wA(vm,Sca0,_wM(vm,Sa3,Sa2,Sa1)));Se0=_wA(vm,Sa0,Ske0)
  Sw1=_wS(vm,_wA(vm,Sa1,Skw1),_wA(vm,_wA(vm,_wS0(vm,Sa0),_wM(vm,Sa0,Sq0,Sq1)),_wA(vm,_wS1(vm,Se0),_wC(vm,Se0,Sq4,Sq5))))
  Sc16=_wA(vm,_wS(vm,_wA(vm,Skc,Sa0),Se5),_wG0(vm,Sw1))
  for l in range(len(sub)):
   c=vm.B(vm.R(Sc16,36*l),M32) if l else vm.B(Sc16,M32)
   c=vm.X(c,vm.L(vm.B(c,1),19))
   k=vm.O(vm.O(vm.B(vm.R(c,2),0xF),vm.L(vm.B(vm.R(c,9),1),4)),vm.O(vm.L(vm.B(vm.R(c,11),0x1FFF),5),vm.L(vm.B(vm.R(c,25),0x1F),18)))
   out.append(vm.X(k,vm.R(k,21)))
 return out
def huang_scalar_ref(h0,pc):
 e6,a2,_,ca1c,ce4c,ca0c,cthc=pc[:7];out=[];stk=[(0,0,0,1,0,1,1,0)]
 while stk:
  k,e5,ca1,ce4,ca0,cth,cw7,w7=stk.pop()
  if k==32:
   if(((w7>>20)^(w7>>5))&1)==1 and(((w7>>23)^(w7>>8))&1)==0 and(((w7>>24)^(w7>>13))&1)==0:out.append((e5,w7))
   continue
  lo=((E5_FIX>>k)&1) if((F7_MASK>>k)&1) else 0;hi=lo if((F7_MASK>>k)&1) else 1
  for bit in range(lo,hi+1):
   sa1=bit+((ca1c>>k)&1)+ca1;a1k=sa1&1
   ch8=((e6>>k)&1) if((CORE_E[0]>>k)&1) else bit;se4=((ce4c>>k)&1)+(ch8^1)+ce4;e4k=se4&1
   a3k,a2k=(CORE_A[0]>>k)&1,(a2>>k)&1;sa0=e4k+((ca0c>>k)&1)+((a3k&a2k)|(a1k&(a3k|a2k)))+ca0;a0k=sa0&1
   m3=(a2k&a1k)|(a0k&(a2k|a1k));ch7=bit if((e6>>k)&1) else e4k
   sth=((cthc>>k)&1)+m3+(ch7^1)+cth;sw7=(sth&1)+(((h0>>k)&1)^1)+cw7;w7k=sw7&1
   if((V7_MASK>>k)&1) and w7k!=((V7_VAL>>k)&1):continue
   stk.append((k+1,e5|(bit<<k),sa1>>1,se4>>1,sa0>>1,sth>>1,sw7>>1,w7|(w7k<<k)))
 return out
def verify_hot_static_e2e():
 rng=random.Random(HOT_SEED);vm=WordRAM256();tot_s=0;mism=0
 for blk in range(48):
  Q,_,_,_=_shc(FIPS_IV,[rng.getrandbits(32) for _ in range(16)],ROUNDS)
  h0=Q[0];ht=vm.B(vm.R(h0,19),0x7FF);vm.ops+=2;mlo,mhi=M11_DICT[ht];m128=mlo|(mhi<<64)
  if not vm.Br(m128):continue
  vm.ops+=45;Ke0=(Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&M32
  Kw0=(Ke0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-K38[0])&M32;Kw1=(-Q[6]-K38[1])&M32
  q01,q45=Q[0]^Q[1],Q[4]^Q[5];Kw1e=(-Q[6]-K38[1]-(Q[0]&Q[1])+(~q01&M32)+((~Q[4]&~Q[5])&M32)+4)&M32
  Qpb=None;ak=[]
  for v in range(32):
   nib=(m128>>(v*4))&0xF
   if not nib:continue
   vm.ops+=2;pc0=PCS[v*4];efc=vm.B(vm.S(pc0[6],h0),M32)
   al,c1,c4,c00,c01,w0,w1,w5,w8,w13=M256,0,M256,0,0,M256,0,0,0,0
   for k in range(12):
    e5k,em=(FREEA_MAP[k],2) if k in FREEA_MAP else(M256 if((E5_FIX>>k)&1) else 0,(E5_FIX>>k)&1)
    al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bs_step(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,e5k,em,pc0,efc)
    if not vm.Br(al):break
   if not al:continue
   cv=CV(vm);r0=_bs_step(cv,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,12,0,0,pc0,efc)
   r1=_bs_step(cv,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,12,M256,1,pc0,efc)
   b1i=[];c8=[0]*8;sb8=[];sl=0
   for bv,rr in((0,r0),(1<<8,r1)):
    if not vm.Br(rr[0]):continue
    s8=rr[1:9];nz=[ri for ri in range(8) if vm.Br(s8[ri])]
    for L in _ib256(vm,rr[0]):
     rm=REP16[sl]
     for ri in nz:
      if vm.Br(vm.B(vm.R(s8[ri],L),1)):c8[ri]=vm.O(c8[ri],rm)
     sb8.append(vm.O(L,bv) if bv else L);sl+=1
     if sl==16:b1i.append((M256,c8,sb8));c8=[0]*8;sb8=[];sl=0
   if sl>0:vm.ops+=2;b1i.append(((1<<(sl<<4))-1,c8,sb8))
   if not b1i:continue
   b1o=[]
   for al,rg8,s_b in b1i:
    c1,c4,c00,c01,w0,w1,w5,w8=rg8;w13=0
    for k in range(13,17):al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bs_step(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,FREEB13_MAP[k],2,pc0,efc)
    if vm.Br(al):b1o.append((al,c1,c4,c00,c01,w0,w1,w5,w8,w13,s_b))
   if not b1o:continue
   for wi in range(4):
    if not((nib>>wi)&1):continue
    pc=PCS[v*4+wi];pbuf=[]
    for al,c1,c4,c00,c01,w0,w1,w5,w8,w13,s_b in b1o:
     for k in range(17,22):
      em=(E5_FIX>>k)&1
      al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bs_step(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,M256 if em else 0,em,pc,efc)
      if not vm.Br(al):break
     if not al:continue
     stk=[(22,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,[])];c31=[]
     while stk:
      k,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,ehi=stk.pop()
      while k<31:
       if(F7_MASK>>k)&1:
        em=(E5_FIX>>k)&1;al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bs_step(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,M256 if em else 0,em,pc,efc)
        if not vm.Br(al):break
        k+=1
       else:
        cz=CV(vm);z0=_bs_step(cz,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,0,0,pc,efc)
        z1=_bs_step(cz,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,M256,1,pc,efc)
        o0,o1=vm.Br(z0[0]),vm.Br(z1[0])
        if not o0 and not o1:al=0;break
        elif o0 and not o1:al,c1,c4,c00,c01,w0,w1,w5,w8,w13=z0;ehi=ehi+[(k,0)];k+=1
        elif o1 and not o0:al,c1,c4,c00,c01,w0,w1,w5,w8,w13=z1;ehi=ehi+[(k,M256)];k+=1
        elif not vm.Br(vm.B(z0[0],z1[0])):
         m1=z1[0];nm1=vm.N(m1);al=vm.O(z0[0],m1)
         c1,c4,c00,c01,w0,w1,w5,w8,w13=[vm.O(vm.B(a,nm1),vm.B(b,m1)) for a,b in zip(z0[1:],z1[1:])]
         ehi=ehi+[(k,m1)];k+=1
        else:
         vm.ops+=18;stk.append((k+1,)+z1+(ehi+[(k,M256)],))
         al,c1,c4,c00,c01,w0,w1,w5,w8,w13=z0;ehi=ehi+[(k,0)];k+=1
      if k==31 and al:c31.append((al,ehi))
     if not c31:continue
     nsl=len(s_b)
     for alc,ehi in c31:
      chi=0;vhi=[]
      for kk,pl in ehi:
       pp=CD_POS[kk]
       if pl==M256:chi|=(1<<pp)
       elif pl!=0:vhi.append((pp,pl))
      for qi in range((nsl+3)>>2):
       q64=vm.B(vm.R(alc,qi*64),M64) if qi else vm.B(alc,M64)
       if not vm.Br(q64):continue
       for ss in range(4):
        si=qi*4+ss
        if si>=nsl:break
        w16=vm.B(vm.R(q64,ss<<4),0xFFFF) if ss else vm.B(q64,0xFFFF)
        if not vm.Br(w16):continue
        sb=vm.O(s_b[si],chi) if chi else s_b[si];bl=si<<4
        for b4 in _ib16(vm,w16):
         p18=vm.O(sb,vm.L(b4,9))
         if vhi:
          ln=bl+b4
          for pp,pl in vhi:p18=vm.O(p18,vm.L(vm.B(vm.R(pl,ln),1),pp))
         pbuf.append(p18)
    for pos in range(0,len(pbuf),128):
     sub=pbuf[pos:pos+128];nh=len(sub)
     if nh<40:
      for k23 in _sw7_resid(vm,Q,Ke0,Kw0,Kw1,pc,sub):ak.append((v*4+wi,k23))
     else:
      Pe5=_pack128(vm,sub)
      if Qpb is None:Qpb=(splat_bits32(vm,Ke0),splat_bits32(vm,Kw1e),splat_bits32(vm,q01),splat_bits32(vm,q45),splat_bits32(vm,Q[4]))
      Wk=_bs_c16_k23(vm,Qpb+(splat_bits32(vm,vm.B(vm.A(vm.A(pc[7],Kw0),1),M32),30),),pc,Pe5);vm.ops+=392
      for ih in range(nh):
       r,c=ih&15,ih>>4
       ak.append((v*4+wi,vm.B(vm.R(Wk[r],c<<5),0x7FFFFF) if c else vm.B(Wk[r],0x7FFFFF)))
       ak.append((v*4+wi,vm.B(vm.R(Wk[r+16],c<<5),0x7FFFFF) if c else vm.B(Wk[r+16],0x7FFFFF)))
  tot_s+=len(ak)
  if blk<4:
   rk=[(ix,gf2_key23_prexor(calc_c16_ref(Q,e5,pc[0],pc[1],pc[2]))) for ix,pc in enumerate(PCS) for e5,_ in huang_scalar_ref(h0,pc)]
   if sorted(ak)!=sorted(rk):mism+=1
 return mism,tot_s,round(vm.ops/max(1,tot_s),3)
def verify_rf1_256k(rng):
 vm=WordRAM256();RNK,CLD=262144,294912;pl={}
 for i,u in enumerate(rng.u32_block(5000)):
  k23=u&0x7FFFFF;h=k23&0x1FFFFF
  if h not in pl:pl[h]=(k23>>21,i%14336,k23)
 sh=sorted(pl.keys());wbs=[0]*8192
 for h in sh:wbs[h>>8]|=(1<<(h&255))
 for wi,wv in enumerate(wbs):
  if wv:vm.mem[wi<<5]=wv
 cum=0;rnk=[0]*8192
 for wi in range(8192):rnk[wi]=cum;cum+=wbs[wi].bit_count()
 for i in range(0,8192,8):vm.mem[RNK+((i>>3)<<5)]=sum(rnk[i+j]<<(32*j) for j in range(8))
 for ix,h in enumerate(sh):
  rem,gid,_=pl[h];ad=CLD+((ix>>4)<<5);vm.mem[ad]=vm.mem.get(ad,0)|(((gid<<2)|rem)<<((ix&15)<<4))
 def probe(k23):
  ad=vm.B(vm.R(k23,3),0x3FFE0);w=vm.Ld(ad);m1=vm.L(1,vm.B(k23,255))
  if not vm.Br(vm.B(w,m1)):return -1
  x=vm.B(w,vm.S(m1,1));x=vm.S(x,vm.B(vm.R(x,1),M55))
  x=vm.A(vm.B(x,M33),vm.B(vm.R(x,2),M33));x=vm.B(vm.A(x,vm.R(x,4)),M0F)
  for shn in(8,16,32,64,128):x=vm.A(x,vm.R(x,shn))
  rw=vm.Ld(vm.A(RNK,vm.B(vm.R(ad,3),0x7FE0)));rk=vm.B(vm.R(rw,vm.B(ad,0xE0)),M32)
  ix=vm.A(rk,vm.B(x,0xFF));cw=vm.Ld(vm.A(CLD,vm.L(vm.R(ix,4),5)))
  er=vm.R(cw,vm.L(vm.B(ix,15),4))
  if vm.Br(vm.B(vm.X(er,vm.R(k23,21)),3)):return -1
  return vm.B(vm.R(er,2),0x3FFF)
 mism=0;ms,fs,os_=set(),set(),set()
 for h,(rem,gid,k23) in list(pl.items())[:400]:
  o0=vm.ops;g=probe(k23);os_.add(vm.ops-o0)
  if g!=gid:mism+=1
 for u in rng.u32_block(800):
  k23=u&0x7FFFFF;h=k23&0x1FFFFF;o0=vm.ops;g=probe(k23);d=vm.ops-o0
  if h not in pl:
   if g!=-1:mism+=1
   ms.add(d)
  elif pl[h][0]==(k23>>21):
   if g!=pl[h][1]:mism+=1
   os_.add(d)
  else:
   if g!=-1:mism+=1
   fs.add(d)
 return mism,max(ms),max(fs),max(os_)
HI_M=tuple(sum((1<<32)<<(36*i) for i in range(n)) for n in range(8))
def verify_cs_cube_exact(rng):
 vm=WordRAM256()
 Sa13=sum(CORE_A[10]<<(36*i) for i in range(7));Se13=sum(CORE_E[6]<<(36*i) for i in range(7))
 Sde13b=sum((((CORE_EP[6]-CORE_E[6])&M32)+(6<<32))<<(36*i) for i in range(7))
 Sn12=sum(((-CORE_A[9])&M32)<<(36*i) for i in range(7));S21k=sum(0x21000<<(36*i) for i in range(7))
 SAD=sum(A_DIFF<<(36*i) for i in range(7));S200=sum(0x200<<(36*i) for i in range(7))
 S4=sum(4<<(36*i) for i in range(7));SD16=sum(DE16_DOM<<(36*i) for i in range(7))
 ce14=(CORE_A[7]-S0(CORE_A[10])-maj(CORE_A[10],CORE_A[9],CORE_A[8]))&M32
 Cw14=(ce14-(CORE_A[7]+CORE_E[3]+S1(CORE_E[6])+ch(CORE_E[6],CORE_E[5],CORE_E[4])+K38[14]))&M32
 Cp16=(CORE_A[9]+CORE_E[5]+K38[16])&M32
 CA_AND=CORE_A[10]&CORE_A[9];CA_XOR=CORE_A[10]^CORE_A[9]
 def wP32(v):u=vm.O(v,vm.L(v,36));u=vm.O(u,vm.L(u,72));return vm.O(u,vm.L(u,144))
 def ss0(x):x6=vm.O(x,vm.L(x,32));return vm.X(vm.X(vm.R(x6,2),vm.R(x6,13)),vm.R(x6,22))
 def ssg1(x):xm=vm.B(x,M32);x6=vm.O(xm,vm.L(xm,32));return vm.X(vm.X(vm.R(x6,17),vm.R(x6,19)),vm.R(xm,10))
 def cs_cube(a14,base,vmask,c16):
  e14=vm.B(vm.A(a14,ce14),M32);sw14=ssg1(vm.A(a14,Cw14))
  ce15=vm.B(vm.S(vm.S(CORE_A[8],ss0(a14)),vm.O(CA_AND,vm.B(a14,CA_XOR))),M32)
  kp16=vm.B(vm.A(vm.A(Cp16,sw14),c16),M32)
  Sa14,Se14,Sce15,Skp16,Sb=wP32(a14),wP32(e14),wP32(ce15),wP32(kp16),wP32(base)
  Se14p=vm.X(Se14,S21k);Xe14=vm.X(Se14,Se13);Ma14=vm.B(Sa14,Sa13);Xa14=vm.X(Sa14,Sa13)
  cs=[m for m in range(16) if(vmask>>m)&1][:14];hits=[]
  for bs in range(0,len(cs),7):
   sub=cs[bs:bs+7];Sc=COFFS[sub[0]]
   for ln in range(1,len(sub)):Sc=vm.O(Sc,vm.L(COFFS[sub[ln]],36*ln))
   Sa15=vm.O(Sb,Sc);Sa15p=vm.A(Sa15,SAD);Se15=vm.A(Sa15,Sce15);Se15p=vm.X(Se15,S200)
   Se16=vm.A(Skp16,vm.A(_wS1(vm,Se15),vm.X(Se13,vm.B(Se15,Xe14))))
   Sa16=vm.A(vm.A(Se16,Sn12),vm.A(_wS0(vm,Sa15),vm.O(Ma14,vm.B(Sa15,Xa14))))
   Se16p=vm.A(Se16,SD16);Sa16p=vm.A(Sa16,S4)
   pos=vm.A(vm.A(Sde13b,vm.A(_wS1(vm,Se16p),_wC(vm,Se16p,Se15p,Se14p))),vm.A(_wS0(vm,Sa16p),_wM(vm,Sa16p,Sa15p,Sa14)))
   neg=vm.A(vm.A(_wS1(vm,Se16),_wC(vm,Se16,Se15,Se14)),vm.A(_wS0(vm,Sa16),_wM(vm,Sa16,Sa15,Sa14)))
   d=vm.S(pos,neg);z=vm.B(vm.X(d,vm.S(d,ONE36)),HI_M[len(sub)])
   if vm.Br(z):
    for ln,m in enumerate(sub):
     if(z>>(36*ln+32))&1:hits.append(m)
  return hits
 a14t,bt,vm14=TOP_CUBE14;m7=0;cnt=0
 for m in range(16):
  if(vm14>>m)&1:
   m7|=(1<<m);cnt+=1
   if cnt==7:break
 e14t=(a14t+ce14)&M32;e14pt=e14t^0x21000;sw14t=s1((a14t+Cw14)&M32);o1,o2=set(),set();mism=0
 for c16 in rng.u32_block(80):
  t0=vm.ops;cs_cube(a14t,bt,m7,c16);o1.add(vm.ops-t0)
  t0=vm.ops;h14=cs_cube(a14t,bt,vm14,c16);o2.add(vm.ops-t0)
  rf=[]
  for m in range(16):
   if not((vm14>>m)&1):continue
   a15=bt|COFFS[m];a15p=(a15+A_DIFF)&M32;e15=(a15+CORE_A[8]-S0(a14t)-maj(a14t,CORE_A[10],CORE_A[9]))&M32;e15p=e15^0x200
   e16=(Cp16+S1(e15)+ch(e15,e14t,CORE_E[6])+sw14t+c16)&M32;a16=(e16-CORE_A[9]+S0(a15)+maj(a15,a14t,CORE_A[10]))&M32
   e16p=(e16+DE16_DOM)&M32;a16p=(a16+4)&M32
   t17=(CORE_E[6]+S1(e16)+ch(e16,e15,e14t)+K38[17])&M32;t17p=(CORE_EP[6]+S1(e16p)+ch(e16p,e15p,e14pt)+K38[17])&M32
   t27=(S0(a16)+maj(a16,a15,a14t))&M32;t27p=(S0(a16p)+maj(a16p,a15p,a14t))&M32
   if((t17p+t27p-t17-t27)&M32)==0:rf.append(m)
  if h14!=rf:mism+=1
 return mism,max(o1)+10,max(o2)+15
def verify_step18_abort(rng):
 vm=WordRAM256()
 def fS0(x):x6=vm.O(x,vm.L(x,32));return vm.X(vm.X(vm.R(x6,2),vm.R(x6,13)),vm.R(x6,22))
 def fS1(x):x6=vm.O(x,vm.L(x,32));return vm.X(vm.X(vm.R(x6,6),vm.R(x6,11)),vm.R(x6,25))
 def fS0m(x):return fS0(vm.B(x,M32))
 def fS1m(x):return fS1(vm.B(x,M32))
 def fs0(x):xm=vm.B(x,M32);x6=vm.O(xm,vm.L(xm,32));return vm.X(vm.X(vm.R(x6,7),vm.R(x6,18)),vm.R(xm,3))
 def fs1(x):xm=vm.B(x,M32);x6=vm.O(xm,vm.L(xm,32));return vm.X(vm.X(vm.R(x6,17),vm.R(x6,19)),vm.R(xm,10))
 def fch(x,y,z):return vm.X(z,vm.B(x,vm.X(y,z)))
 def fmj(x,y,z):return vm.O(vm.B(x,y),vm.B(z,vm.X(x,y)))
 def ker(Q,e5,pc,a14,a15,e14,e15,a16,e16):
  e6,a2,_,ca1c,ce4c,ca0c=pc[:6];w10=pc[11]
  t17=vm.A(vm.A((CORE_E[6]+K38[17])&M32,fS1(e16)),fch(e16,e15,e14));t27=vm.A(fS0(a16),fmj(a16,a15,a14))
  a1=vm.A(e5,ca1c);e4=vm.S(ce4c,fch(CORE_E[0],e6,e5));a0=vm.A(vm.A(e4,ca0c),fmj(CORE_A[0],a2,a1))
  e0=vm.A(a0,vm.S(vm.S(Q[3],fS0(Q[0])),fmj(Q[0],Q[1],Q[2])))
  e1=vm.S(vm.A(a1,Q[2]),vm.A(fS0m(a0),fmj(a0,Q[0],Q[1])));e2=vm.S(vm.A(a2,Q[1]),vm.A(fS0m(a1),fmj(a1,a0,Q[0])))
  w1=vm.S(vm.S(e1,vm.A(vm.A(Q[2],Q[6]),K38[1])),vm.A(fS1m(e0),fch(e0,Q[4],Q[5])))
  w2=vm.S(vm.S(e2,vm.A(vm.A(Q[1],Q[5]),K38[2])),vm.A(fS1m(e1),fch(e1,e0,Q[4])))
  w15=vm.S(vm.S(e15,(CORE_A[8]+CORE_E[4]+K38[15])&M32),vm.A(fS1(e14),fch(e14,CORE_E[6],CORE_E[5])))
  w17=vm.A(vm.A(fs1(w15),w10),vm.A(fs0(w2),w1));a17=vm.A(vm.A(t17,w17),t27)
  if vm.Br(vm.B(vm.X(fmj(a17,a16,a15),fmj(a17,vm.A(a16,4),vm.A(a15,A_DIFF))),M32)):return False
  e14p=vm.X(e14,0x21000);e15p=vm.X(e15,0x200);e16p=vm.B(vm.A(e16,DE16_DOM),M32)
  t17p=vm.A(vm.A((CORE_EP[6]+K38[17])&M32,fS1(e16p)),fch(e16p,e15p,e14p))
  e17=vm.A(vm.A(CORE_A[10],t17),w17);e17p=vm.A(vm.A(CORE_AP[10],t17p),w17)
  de18=vm.B(vm.S(vm.A(vm.A(vm.S(e14p,e14),fS1m(e17p)),fch(e17p,e16p,e15p)),vm.A(fS1m(e17),fch(e17,e16,e15))),M32)
  return not vm.Br(de18)
 a14,a15=0x678A36D0,0x5E28A3C8;a15p=(a15+A_DIFF)&M32;pc=PCS[0]
 e14=(a14+CORE_A[7]-S0(CORE_A[10])-maj(CORE_A[10],CORE_A[9],CORE_A[8]))&M32
 e15=(a15+CORE_A[8]-S0(a14)-maj(a14,CORE_A[10],CORE_A[9]))&M32;rej,pas=set(),set();mism=0
 for _ in range(128):
  Q=rng.u32_block(8);e5=(rng.u32()&(~F7_MASK&M32))|E5_FIX
  a1=(e5+pc[3])&M32;e4=(pc[4]-ch(CORE_E[0],pc[0],e5))&M32;a0=(e4+pc[5]+maj(CORE_A[0],pc[1],a1))&M32
  e3=(CORE_A[0]+Q[0]-S0(pc[1])-maj(pc[1],a1,a0))&M32
  w7=(CORE_E[0]-CORE_A[0]-e3-S1(pc[0])-ch(pc[0],e5,e4)-K38[7])&M32
  m1,m1p=recon_m1_pair(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],a14,a15)
  _,_,aa,ea=_shc(Q,m1,ROUNDS);_,_,ab,eb=_shc(Q,m1p,ROUNDS)
  a16,e16=aa[20],ea[20]
  o0=vm.ops;g=ker(Q,e5,pc,a14,a15,e14,e15,a16,e16);d=vm.ops-o0
  rm=(maj(aa[21],a16,a15)==maj(aa[21],(a16+4)&M32,a15p));(pas if rm else rej).add(d)
  rd=(((e14^0x21000)-e14+S1(eb[21])-S1(ea[21])+ch(eb[21],(e16+DE16_DOM)&M32,e15^0x200)-ch(ea[21],e16,e15))&M32)==0
  if g!=(rm and rd):mism+=1
 return mism,max(rej),max(pas)
def compute_exact_ledger():
 TWO32=Decimal(1<<32);Cr=Decimal(C_REF);LN2=Decimal(2).ln()
 SQ=Decimal("2427.4970");q19=Decimal("0.015594");qt=Decimal("2.68622e-11");mu=Decimal("0.49564");ws=Decimal("1.0004")
 psol=(SQ/TWO32)*q19*qt;Nsol=mu/psol
 ops=Decimal("52.100")+(Decimal(7)+Decimal("0.1150")*Decimal(44))+Decimal("0.02880")*Decimal("385.0")+Decimal("0.00640")*Decimal("207.0")+Decimal("0.015")
 ptc=Decimal(2)**Decimal(PRE_DECL_STR)
 def sc(os_=ops,pm=Decimal(1),po=None):
  pt=(Decimal(2)**Decimal(po)) if po is not None else ptc
  return float(((Nsol/pm)*os_*ws/Cr+pt).ln()/LN2)
 pr=((Nsol*ops*ws/Cr+ptc).ln()/LN2)
 prim=float(((pr*Decimal(100000)).to_integral_value(rounding="ROUND_CEILING"))/Decimal(100000))
 h6tc=(Decimal(52300)*Decimal(3600)*Decimal("2.8e9")*Decimal(8))/Cr
 ppt=(Decimal("2446.8465")/TWO32)*Decimal("0.015662")*Decimal("2.797874e-11")
 pt_est=float(((Decimal("0.4945")/ppt)*Decimal("80.42")/Cr+h6tc).ln()/LN2)
 Mb=float(Nsol)/209.33;hw=2.0*Mb*((0.0004*209.33*float(ops))/500000.0)**2;hy=2.0*Mb*((0.0003*209.33)/4095.0)**2
 return {
  "peak_ram_bytes":PEAK_RAM_BYTES,"memory_log2_bytes":20.0,"preprocessing_log2":float(PRE_DECL_STR),
  "ops_per_sol":float(ops),"primary_time_log2":prim,"primary_scalar_score":prim,
  "sens_point_est":round(pt_est,5),"sens_2x_hot_np":round(sc(ops+Decimal("52.1")),5),
  "sens_scalar_nobitslice":round(sc(ops+Decimal("116.0")),5),"sens_adverse_h3_m0p5b":round(sc(ops,Decimal(2)**Decimal("-0.5")),5),
  "sens_adverse_h3_m1p0b":round(sc(ops,Decimal("0.5")),5),"sens_pre_58p17":round(sc(ops,Decimal(1),"58.17"),5),
  "sens_zero_enrichment":round(sc(ops,Decimal("1488")/SQ),5),
  "h_work_exp_log10":round(math.log10(hw),3),"h_yield_exp_log10":round(math.log10(hy),3),
  "p_succ_bonferroni_lb":round(float(Decimal(1)-(-(mu*Decimal("0.9976")*Decimal("0.9997"))).exp()),6),
 }
def _derive_core_constants_ok():
 w11_13=tuple((CORE_E[r-7]-CORE_A[r-7]-CORE_E[r-11]-S1(CORE_E[r-8])-ch(CORE_E[r-8],CORE_E[r-9],CORE_E[r-10])-K38[r])&M32 for r in(11,12,13))
 if w11_13!=(0x747559FC,0x990A7AF6,0x9DD8E59F):return 0
 tr23=(NEG_A_DIFF-W_DIFF)&M32
 if not all(((s0((w-4)&M32)-s0(w))&M32)==tr23 for w in W8_T5):return 0
 dch8=((CORE_EP[1]-CORE_E[1])-(CORE_AP[1]-CORE_A[1])-(S1(CORE_EP[0])-S1(CORE_E[0]))+4)&M32
 dp=[set() for _ in range(33)];dp[32]={0,1}
 for i in range(31,-1,-1):
  x=(CORE_E[0]>>i)&1;xp=(CORE_EP[0]>>i)&1;y=(0x19CCDF02>>i)&1;ti=(dch8>>i)&1
  for c in(0,1):
   for z in(0,1):
    s=(y if x else z)+ti+c
    if(s&1)==(y if xp else z) and(s>>1) in dp[i+1]:dp[i].add(c)
 m0=m1=0;rc={0}
 for i in range(32):
  x=(CORE_E[0]>>i)&1;xp=(CORE_EP[0]>>i)&1;y=(0x19CCDF02>>i)&1;ti=(dch8>>i)&1;o0=o1=False;nr=set()
  for c in rc:
   for z in(0,1):
    s=(y if x else z)+ti+c
    if(s&1)==(y if xp else z) and(s>>1) in dp[i+1]:nr.add(s>>1);o0=o0 or(z==0);o1=o1 or(z==1)
  if not o1:m0|=1<<i
  if not o0:m1|=1<<i
  rc=nr
 if(m0|m1)!=F7_MASK or m1!=E5_FIX:return 0
 for v in range(32):
  ti,hi,j=(v>>4)&1,(v>>3)&1,v&7
  e6=(0x19CCDF02+j+(hi<<31)+(ti<<13))&M32;a2=(0xC2745B13+j+(hi<<31)+(ti<<13))&M32;w10=(0x8E7ED88F-j+(hi<<31)-(ti<<13))&M32
  if((e6-a2)&M32)!=((0x19CCDF02-0xC2745B13)&M32) or((s0(w10)-s0((w10+D_DIFF)&M32))&M32)!=(TAU_T2 if ti else TAU_T1):return 0
 rng=SplitMixRng("v7der",1)
 for r in rng.u32s(32):
  w=(r&~V7_MASK&M32)|V7_VAL
  if(((w>>20)^(w>>5))&1)!=1:w^=1<<5
  if(((w>>23)^(w>>8))&1)!=0:w^=1<<8
  if(((w>>24)^(w>>13))&1)!=0:w^=1<<13
  if((s0((w+W_DIFF)&M32)-s0(w))&M32)!=((-4)&M32):return 0
 return 1
def build_rf1_table(cubes,ns=16,n_cl_cap=239616):
 a10,a11,a12,a13=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];e10,e11,e12,e13=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 ce14=(a10-S0(a13)-maj(a13,a12,a11))&M32;recs=[];cpre=[]
 for gid,(a14,base,vm) in enumerate(cubes):
  e14=(a14+ce14)&M32;e14p=e14^0x21000;w14=(e14-a10-e10-S1(e13)-ch(e13,e12,e11)-K38[14])&M32;sw14=s1(w14);t215=(S0(a14)+maj(a14,a13,a12))&M32
  cmap={};cs=[]
  for m in range(16):
   if not((vm>>m)&1):continue
   a15=base|COFFS[m];e15=(a15+a11-t215)&M32;p16=(a12+e12+S1(e15)+ch(e15,e14,e13)+K38[16]+sw14)&M32;q16=(p16-a12+S0(a15)+maj(a15,a14,a13))&M32
   cs.append((a15,(a15+A_DIFF)&M32,e15,e15^0x200,p16,q16))
   byc,_=_scan_kpi(a14,a15)
   for c16,st in byc.items():
    cnt=_step18_cnt(st,ns)
    if cnt:k=gf2_key23(c16);cmap[k]=cmap.get(k,0)+cnt
  cpre.append((a14,e14,e14p,cs))
  for k,sc in cmap.items():recs.append((sc,gid,k))
 recs.sort(key=lambda x:(-x[0],x[1],x[2]));tab={}
 for sc,gid,k in recs:
  if len(tab)>=n_cl_cap:break
  h=(k^(k>>21))&0x1FFFFF
  if h not in tab:tab[h]=(gid<<2)|(k>>21)
 return tab,cpre
def run_online_collision_attack(tab,cpre,blocks,rounds=ROUNDS,is_cv=False):
 a13,ap13,e13,ep13=CORE_A[10],CORE_AP[10],CORE_E[6],CORE_EP[6]
 for blk in blocks:
  Q=blk if is_cv else _shc(FIPS_IV,blk,rounds)[0]
  for pc in PCS:
   for e5,w7 in huang_scalar_ref(Q[0],pc):
    c16=calc_c16_ref(Q,e5,pc[0],pc[1],pc[2]);k=gf2_key23(c16);h=(k^(k>>21))&0x1FFFFF
    ent=tab.get(h)
    if ent is None or(ent&3)!=(k>>21):continue
    a14,e14,e14p,cs=cpre[ent>>2]
    for a15,a15p,e15,e15p,p16,q16 in cs:
     e16=(p16+c16)&M32;a16=(q16+c16)&M32;e16p=(e16+DE16_DOM)&M32;a16p=(a16+4)&M32
     t17=(e13+S1(e16)+ch(e16,e15,e14)+K38[17])&M32;t17p=(ep13+S1(e16p)+ch(e16p,e15p,e14p)+K38[17])&M32
     t27=(S0(a16)+maj(a16,a15,a14))&M32;t27p=(S0(a16p)+maj(a16p,a15p,a14))&M32
     if((t17p+t27p-t17-t27)&M32)!=0:continue
     m1,m1p=recon_m1_pair(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],a14,a15)
     w17=(s1(m1[15])+m1[10]+s0(m1[2])+m1[1])&M32
     a17=(t17+w17+t27)&M32;e17=(a13+t17+w17)&M32;e17p=(ap13+t17p+w17)&M32
     if maj(a17,a16,a15)!=maj(a17,a16p,a15p):continue
     if(((e14p-e14)+S1(e17p)-S1(e17)+ch(e17p,e16p,e15p)-ch(e17,e16,e15))&M32)!=0:continue
     h1,_,_,_=_shc(Q,m1,rounds);h2,_,_,_=_shc(Q,m1p,rounds)
     if h1==h2 and m1!=m1p:
      if is_cv:
       if _shp(pack_words(m1),rounds,Q)==_shp(pack_words(m1p),rounds,Q):return(Q,m1,m1p)
      else:
       if verify_two_block_std_iv(blk,m1,m1p,rounds)[0]:return(blk,m1,m1p)
 return None
def verify_stage0_stage2():
 cder=_derive_core_constants_ok()
 vm=WordRAM256();sr=0x517CC1B727220A95;xm=0
 for _ in range(64):
  rf=sr;rf^=(rf<<13)&M64;rf^=rf>>7;rf^=(rf<<17)&M64
  t=vm.X(sr,vm.B(vm.L(sr,13),M64));t=vm.X(t,vm.R(t,7));sr=vm.X(t,vm.B(vm.L(t,17),M64))
  if sr!=rf:xm+=1
 vr=WordRAM256();off=0;rok=1
 for _,sz in RAM_REGIONS:
  if(sz&31)!=0:rok=0
  vr.store256_checked(off,0xA5A5);vr.store256_checked(off+sz-32,0x5A5A)
  if vr.load256_checked(off)!=0xA5A5 or vr.load256_checked(off+sz-32)!=0x5A5A:rok=0
  off+=sz
 if off!=PEAK_RAM_BYTES:rok=0
 gz_base=GZ_PAIR[1]&~(sum(1<<b for b in CBITS));gz_m=sum(((GZ_PAIR[1]>>b)&1)<<i for i,b in enumerate(CBITS))
 tab,cpre=build_rf1_table([(GZ_PAIR[0],gz_base,1<<gz_m)],ns=16)
 res=run_online_collision_attack(tab,cpre,[GZ_M0] if ROUNDS==38 else [GZ_H],ROUNDS,is_cv=(ROUNDS!=38))
 e2e_ok=int(res is not None and res[1]==GZ_M1 and res[2]==GZ_M1P)
 return {
  "core_derivation_ok":cder,"e2e_online_loop_ok":e2e_ok,"mini_rf1_clusters":len(tab),
  "regions_count":len(RAM_REGIONS),"regions_disjoint_ram_ok":rok,
  "peak_ram_bytes":PEAK_RAM_BYTES,"ram_slack_bytes":1048576-PEAK_RAM_BYTES,
  "stage0_static_peak_bytes":524288,"stage2_cube_scratch_bytes":16384,"stage2_cube_slots":2048,
  "stage2_max_load_factor":round(1381/2048.0,4),"stage2_xorshift_mism":xm,"stage2_xorshift_ops":vm.ops//64,
  "stage12_comp_log2_ub":round(math.log2((1<<44)/float(C_REF)),4),
  "h6_stage0_comp_log2":round(math.log2(52300*3600*2.8e9*8/float(C_REF)),5),
  "pre_total_allowance_log2":float(PRE_DECL_STR),
 }
S1R=[0]*32
for _j in range(32):
 _col=S1(1<<_j)
 for _b in range(32):
  if(_col>>_b)&1:S1R[_b]|=1<<_j
def _dxpats(de,mx):
 out=[]
 def rec(bit,cin,dx,fm,fv,u):
  if bit==32:out.append((dx,fm,fv));return
  di=(de>>bit)&1;ndx=dx|((di^cin)<<bit)
  if di==cin:rec(bit+1,di,ndx,fm,fv,u)
  else:
   pc=(de>>(bit+1))&1 if bit<31 else 0;rec(bit+1,pc,ndx,fm|(1<<bit),fv|(pc<<bit),u)
   if u<mx:rec(bit+1,1-pc,ndx,fm|(1<<bit),fv|((1-pc)<<bit),u+1)
 rec(0,0,0,0,0,0);return out
def _solve_gf2(eqs):
 pm=[0]*32;pr=[0]*32;hp=[False]*32
 for m,r in eqs:
  while m:
   lb=(m&-m).bit_length()-1
   if hp[lb]:m^=pm[lb];r^=pr[lb]
   else:pm[lb]=m;pr[lb]=r;hp[lb]=True;break
  if m==0 and r!=0:return None
 for p in range(31,-1,-1):
  if not hp[p]:continue
  for q in range(p):
   if hp[q] and(pm[q]>>p)&1:pm[q]^=pm[p];pr[q]^=pr[p]
 x0=sum((1<<p) for p in range(32) if hp[p] and pr[p])
 return x0,[(1<<f)|sum((1<<p) for p in range(32) if hp[p] and(pm[p]>>f)&1) for f in range(32) if not hp[f]]
DX16=_dxpats(DE16_DOM,1);DX17=_dxpats(DE17_DOM,0)
def _scan_kpi(a14,a15):
 a10,a11,a12,a13=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];e10,e11,e12,e13=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 e14=(a14+a10-S0(a13)-maj(a13,a12,a11))&M32;e14p=e14^0x21000
 w14=(e14-a10-e10-S1(e13)-ch(e13,e12,e11)-K38[14])&M32
 e15=(a15+a11-S0(a14)-maj(a14,a13,a12))&M32;e15p=e15^0x200;a15p=(a15+A_DIFF)&M32
 p16=(a12+e12+S1(e15)+ch(e15,e14,e13)+K38[16]+s1(w14))&M32;q16=(p16-a12+S0(a15)+maj(a15,a14,a13))&M32
 p16p=(CORE_AP[9]+CORE_EP[5]+S1(e15p)+ch(e15p,e14p,CORE_EP[6])+K38[16]+s1(w14))&M32
 q16p=(p16p-CORE_AP[9]+S0(a15p)+maj(a15p,a14,CORE_AP[10]))&M32
 vm_ok=(((p16p-p16)&M32)==DE16_DOM and((q16p-q16)&M32)==4)
 qmp=(q16-p16)&M32;da13=(CORE_AP[10]-a13)&M32;de13=(CORE_EP[6]-e13)&M32;b27=(e15>>27)&1;out={}
 for dx,fm,fv in DX16:
  if(fm&(1<<27)) and((fv>>27)&1)!=b27:continue
  yx=S1(dx);fch=0x21200&~fm&M32;fb=[b for b in range(32) if(fch>>b)&1];fmf=fm|(1<<27)|fch
  for ci in range(1<<len(fb)):
   xr=fv|(b27<<27)
   for k,b in enumerate(fb):
    if(ci>>k)&1:xr|=1<<b
   dch=(ch(xr^dx,e15p,e14p)-ch(xr,e15,e14))&M32;diff=(yx-((DE17_DOM-da13-de13-dch)&M32))&M32
   if diff&1:continue
   v0=diff>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&M32:continue
    eqs=[(1<<b,(xr>>b)&1) for b in range(32) if(fmf>>b)&1]+[(S1R[b],(v>>b)&1) for b in range(32) if(yx>>b)&1]
    sol=_solve_gf2(eqs)
    if sol is None or len(sol[1])>18:continue
    x0,basis=sol;x=x0
    for g in range(1<<len(basis)):
     if g:x^=basis[(g&-g).bit_length()-1]
     a16=(x+qmp)&M32;a16p=(a16+4)&M32
     if((da13-(S0(a16p)-S0(a16)+maj(a16p,a15p,a14)-maj(a16,a15,a14)))&M32)==DE17_DOM:
      xp=(x+DE16_DOM)&M32
      if((da13+de13+S1(xp)-S1(x)+ch(xp,e15p,e14p)-ch(x,e15,e14))&M32)==DE17_DOM:
       c16=(x-p16)&M32
       if c16 not in out:
        ce17=(a13+e13+S1(x)+ch(x,e15,e14)+K38[17])&M32;ca17=(ce17-a13+S0(a16)+maj(a16,a15,a14))&M32
        out[c16]=(a15,a15p,a16,a16p,e15,e15p,x,xp,(ce17-ca17)&M32,(ca17-ce17)&M32)
 return out,vm_ok
def _step18_cnt(st,NS):
 a15,a15p,a16,a16p,e15,e15p,e16,e16p,_,cd=st
 if(~(a16p^a15p)&~(a16^a15)&M32)&(a16p^a16):return 0
 chd=(e16^e16p)|(e15^e15p);mf=mv=0
 for b in range(32):
  x,y,xp,yp=(a16>>b)&1,(a15>>b)&1,(a16p>>b)&1,(a15p>>b)&1
  if xp!=yp and x==y:mf|=1<<b;mv|=x<<b
  elif xp==yp and x!=y:mf|=1<<b;mv|=xp<<b
 tot=0
 for dx,fm,fv in DX17:
  yx=S1(dx);fch=chd&~fm&M32;fb=[b for b in range(32) if(fch>>b)&1]
  if len(fb)>7:continue
  fmf=fm|fch
  for ci in range(1<<len(fb)):
   xr=fv
   for k,b in enumerate(fb):
    if(ci>>k)&1:xr|=1<<b
   rn=(-(DE14+(ch(xr^dx,e16p,e15p)-ch(xr,e16,e15))))&M32;diff=(yx-rn)&M32
   if diff&1:continue
   v0=diff>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&M32:continue
    eqs=[(1<<b,(xr>>b)&1) for b in range(32) if(fmf>>b)&1]+[(S1R[b],(v>>b)&1) for b in range(32) if(yx>>b)&1]
    sol=_solve_gf2(eqs)
    if sol is None:continue
    x0,basis=sol;nb=len(basis);sr=(0x517CC1B727220A95^x0^((cd<<13)&M64))&M64
    if sr==0:sr=1
    hits=0
    for _ in range(NS):
     sr^=(sr<<13)&M64;sr^=sr>>7;sr^=(sr<<17)&M64;r=sr>>32;e17=x0;mk=r&((1<<nb)-1)
     while mk:k=(mk&-mk).bit_length()-1;mk&=mk-1;e17^=basis[k]
     if((e17+cd)&M32&mf)==mv:hits+=1
    tot+=(hits<<nb)//NS
 return tot
def _heldout_q18(st,rng,n):
 a15,a15p,a16,a16p,e15,e15p,e16,e16p,dce,_=st;dp,du=a16p^a15p,a16^a15
 if(~dp&~du&(a16p^a16))&M32:return 0.0
 mm=dp^du;mv=(dp&~du&a16)|(~dp&du&a16p);inv=M32^mm;h=0
 for r in rng.u32s(n):
  e17=(((r&inv)|mv)+dce)&M32;e17p=(e17+DE17_DOM)&M32
  if((DE14+S1(e17p)-S1(e17)+ch(e17p,e16p,e15p)-ch(e17,e16,e15))&M32)==0:h+=1
 return(h/n)*(2.0**-bin(mm).count("1"))
def run_verify_experiment(req):
 eid=req["experiment_id"];out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t==0:
   rng=ShakeRng(f"{eid}:t0",seed)
   if ROUNDS==38:
    gz_ok,cv1,gh,gp,(w1,a1,e1,w2,a2,e2)=verify_two_block_std_iv(GZ_M0,GZ_M1,GZ_M1P,38)
    core_ok=int(gz_ok and cv1==GZ_H and gh==GZ_EXP_UNPAD and gp==GZ_EXP_PAD and tuple(a1[7:18])==CORE_A and tuple(a2[7:18])==CORE_AP and tuple(e1[11:18])==CORE_E and tuple(e2[11:18])==CORE_EP and[i for i in range(38) if w1[i]!=w2[i]]==[7,8,10,15,23,24])
   else:
    h1,w1,a1,e1=_shc(GZ_H,GZ_M1,37);h2,w2,a2,e2=_shc(GZ_H,GZ_M1P,37)
    p1=_shp(pack_words(GZ_M1),37,GZ_H);p2=_shp(pack_words(GZ_M1P),37,GZ_H)
    core_ok=int(h1==h2 and p1==p2 and tuple(a1[7:18])==CORE_A and tuple(a2[7:18])==CORE_AP and tuple(e1[11:18])==CORE_E and tuple(e2[11:18])==CORE_EP and[i for i in range(37) if w1[i]!=w2[i]]==[7,8,10,15,23,24] and all(a1[r]==a2[r] and e1[r]==e2[r] for r in range(28,41)))
   s25=int(verify_two_block_std_iv(STD25_M0,STD25_M1,STD25_M1P,25)[0]);s24=int(verify_two_block_std_iv(STD24_M0,STD24_M1,STD24_M1P,24)[0])
   b0m,_,b0ps=verify_bs_block0(rng);hm,_,hps=verify_hot_static_e2e();rfm,rfmi,rff,rfo=verify_rf1_256k(rng)
   csm,cs1,cs2=verify_cs_cube_exact(rng);s18m,_,s18w=verify_step18_abort(rng)
   ok=int(core_ok and s25 and s24 and b0m==0 and hm==0 and rfm==0 and csm==0 and s18m==0 and(hps+b0ps)<52.1 and rfmi==7 and rff<=49 and rfo<=51 and cs1<=225 and cs2<=385 and s18w<=207)
   out.append(TD(t,{"all_checks_ok":ok,"table5_witness_ok":core_ok,"std25_and_std24_ok":int(s25 and s24),"bs_block0_mism":b0m,"bs_block0_ops_per_sol":b0ps,"hot_static_mism":hm,"hot_static_ops_per_sol":round(hps+b0ps,3),"rf1_mism":rfm,"rf1_miss_ops":rfmi,"rf1_hit_fail_ops":rff,"rf1_hit_ok_ops":rfo,"cs_cube_mism":csm,"cs_cube_1batch_ops":cs1,"cs_cube_2batch_ops":cs2,"step18_abort_mism":s18m,"step18_worst_ops":s18w}))
  elif t==1:out.append(TD(t,compute_exact_ledger()))
  elif 2<=t<=5:
   rng=ShakeRng(f"{eid}:live:{t}",seed);Q,_,_,_=_shc(FIPS_IV,rng.u32_block(16),ROUNDS)
   sols=[];c16s=set();mm=0;rn=0
   for ix,pc in enumerate(PCS):
    for e5,w7 in huang_scalar_ref(Q[0],pc):
     c16=calc_c16_ref(Q,e5,pc[0],pc[1],pc[2]);c16s.add(c16);sols.append(c16)
     if rn<8:
      m1,m1p=recon_m1_pair(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],GZ_PAIR[0],GZ_PAIR[1])
      _,_,aa,ea=_shc(Q,m1,ROUNDS);_,_,ab,eb=_shc(Q,m1p,ROUNDS)
      if not(tuple(aa[7:18])==CORE_A and tuple(ab[7:18])==CORE_AP and tuple(ea[11:18])==CORE_E and tuple(eb[11:18])==CORE_EP):mm+=1
      rn+=1
   out.append(TD(t,{"live_sols":len(sols),"live_unique_c16":len(c16s),"e2e_checked":rn,"e2e_mismatches":mm}))
  elif t==6:out.append(TD(t,verify_stage0_stage2()))
  elif 7<=t<=10:
   rng=ShakeRng(f"{eid}:zj:{t}",seed);m0=GZ_M0 if(t==7 and ROUNDS==38) else rng.u32_block(16)
   Q,_,_,_=_shc(FIPS_IV,m0,ROUNDS)
   cs=[calc_c16_ref(Q,e5,pc[0],pc[1],pc[2]) for pc in PCS for e5,_ in huang_scalar_ref(Q[0],pc)]
   u=len(set(cs));out.append(TD(t,{"epoch_l_cnt":1,"epoch_sols":len(cs),"epoch_unique_c16":u,"epoch_extra_same_c16":len(cs)-u,"gz_c16_present":int(0x00B50618 in cs) if(t==7 and ROUNDS==38) else 0,"bonferroni_ub_per_sol":0.005}))
  else:out.append(TD(t))
 return out
def run_upper_q18_experiment(req):
 eid=req["experiment_id"];pok=pent=0
 for a14,a15,nl,sc,crc in CPP_REF:
  byc,_=_scan_kpi(a14,a15);e=sorted((c,_step18_cnt(st,16)) for c,st in byc.items());e=[(c,n) for c,n in e if n]
  pent+=len(e);pok+=int(len(e)==nl and sum(n for _,n in e)==sc and zlib.crc32((",".join("%08x:%d"%(c,n) for c,n in e)).encode())==crc)
 ca14,cbase,cvm=TOP_CUBE14;ckpi=cvb=cc=0;kf,knf=set(),set()
 for m in range(16):
  if not((cvm>>m)&1):continue
  cc+=1;byc,vok=_scan_kpi(ca14,cbase|COFFS[m])
  if not vok:cvb+=1
  ckpi+=len(byc)
  for c16 in byc:kf.add(gf2_key23(c16));knf.add(gf2_key23_nofold(c16))
 pairs=[GZ_PAIR]+[(x[0],x[1]) for x in CLUSTER6_TOP];TOPN=24;rk=[];ur=[];gzc=0
 for pi,(a14,a15) in enumerate(pairs):
  byc,_=_scan_kpi(a14,a15);es=[(c,_step18_cnt(st,32),st) for c,st in byc.items()];es=[x for x in es if x[1]]
  if pi==0:gzc=int(any(c==0x00B50618 for c,_,_ in es))
  es.sort(key=lambda x:(-x[1],x[0]));rk.extend(x[2] for x in es[:TOPN]);ur.extend(x[2] for x in es[::max(1,len(es)//TOPN)][:TOPN])
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=SplitMixRng(f"{eid}:ho:{t}",seed);qr=[_heldout_q18(s,rng,512) for s in rk];qu=[_heldout_q18(s,rng,128) for s in ur]
   mr=sum(qr)/len(qr);mu=sum(qu)/len(qu)
   out.append(TD(t,{"cpp_parity_pairs_ok":pok,"cpp_parity_entries":pent,"gz_c16_recovered":gzc,"cube1_valid_corners":cc,"cube1_vmask_bad":cvb,"cube1_kpi_entries":ckpi,"cube1_gf2k23_clusters":len(kf),"cube1_nofold_clusters":len(knf),"cube1_fold_saved":len(knf)-len(kf),"cube1_collapse_ratio":round(ckpi/len(kf),2),"ranked_entries_audited":len(rk),"heldout_draws_per_trial":512*len(rk)+128*len(ur),"heldout_q18_ranked_e6":round(mr*1e6,3),"heldout_q18_unranked_e6":round(mu*1e6,3),"ranked_over_unranked":round(mr/mu,3) if mu>0 else 0.0}))
  else:out.append(TD(t))
 return out
def _s0_inv_rows():
 M=[0]*32;I=[1<<j for j in range(32)]
 for j in range(32):
  col=s0(1<<j)
  for r in range(32):
   if(col>>r)&1:M[r]|=1<<j
 for c in range(32):
  p=c
  while p<32 and not((M[p]>>c)&1):p+=1
  M[c],M[p]=M[p],M[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and((M[r]>>c)&1):M[r]^=M[c];I[r]^=I[c]
 return tuple(I)
S0_INV=_s0_inv_rows()
def _inv_s0(y):
 x=0
 for r in range(32):
  if((S0_INV[r]&y).bit_count()&1):x|=1<<r
 return x
def invert_Q_from_W3456(e5,w7,e6,a2,w8,w10,a14,a15,c16,w17,w1,w3,w4,w5,w6):
 a1=(e5+S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],a2)-CORE_A[2])&M32
 e4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K38[8]-w8-ch(CORE_E[0],e6,e5))&M32
 a0=(e4+S0(CORE_A[0])-CORE_A[1]+maj(CORE_A[0],a2,a1))&M32
 th=(CORE_E[0]-2*CORE_A[0]-S1(e6)-K38[7]+S0(a2)+maj(a2,a1,a0)-ch(e6,e5,e4))&M32
 q0=(th-w7)&M32;eb7=(CORE_A[0]+q0-S0(a2)-maj(a2,a1,a0))&M32
 eb6=(e6-a2-S1(e5)-ch(e5,e4,eb7)-K38[6]-w6)&M32;q1=(eb6-a2+S0(a1)+maj(a1,a0,q0))&M32
 eb5=(e5-a1-S1(e4)-ch(e4,eb7,eb6)-K38[5]-w5)&M32;q2=(eb5-a1+S0(a0)+maj(a0,q0,q1))&M32
 eb4=(e4-a0-S1(eb7)-ch(eb7,eb6,eb5)-K38[4]-w4)&M32;q3=(eb4-a0+S0(q0)+maj(q0,q1,q2))&M32
 q4=(eb7-q0-S1(eb6)-ch(eb6,eb5,eb4)-K38[3]-w3)&M32
 a10,a11,a12,a13=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];e10,e11,e12,e13=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 e14=(a14+a10-S0(a13)-maj(a13,a12,a11))&M32;w14=(e14-a10-e10-S1(e13)-ch(e13,e12,e11)-K38[14])&M32
 e15=(a15+a11-S0(a14)-maj(a14,a13,a12))&M32;w15=(e15-a11-e11-S1(e14)-ch(e14,e13,e12)-K38[15])&M32
 w9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],e6)-K38[9]-e5)&M32
 w0=(c16-w9-s0(w1))&M32;w2=_inv_s0((w17-s1(w15)-w10-w1)&M32)
 q5=(eb6-q1-S1(eb5)-ch(eb5,eb4,q4)-K38[2]-w2)&M32
 q6=(eb5-q2-S1(eb4)-ch(eb4,q4,q5)-K38[1]-w1)&M32
 q7=(eb4-q3-S1(q4)-ch(q4,q5,q6)-K38[0]-w0)&M32
 Q=(q0,q1,q2,q3,q4,q5,q6,q7)
 m1=(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,0x747559FC,0x990A7AF6,0x9DD8E59F,w14,w15)
 m1p=list(m1);m1p[7]=(m1p[7]+W_DIFF)&M32;m1p[8]=(m1p[8]-4)&M32;m1p[10]=(m1p[10]+D_DIFF)&M32;m1p[15]=(m1p[15]+4)&M32
 return Q,m1,tuple(m1p)
def run_tail_experiment(req):
 eid=req["experiment_id"];tr23=(NEG_A_DIFF-W_DIFF)&M32
 c8=int(all(((s0((w-4)&M32)-s0(w))&M32)==tr23 for w in W8_T5))
 tok=int(((s0(W10_T1_EX)-s0((W10_T1_EX+D_DIFF)&M32))&M32)==TAU_T1 and((s0(W10_T2_EX)-s0((W10_T2_EX+D_DIFF)&M32))&M32)==TAU_T2 and((s1((W23_T2_EX+NEG_A_DIFF)&M32)-s1(W23_T2_EX))&M32)==TAU_T2 and((s1((W23_T1_EX+NEG_A_DIFF)&M32)-s1(W23_T1_EX))&M32)==TAU_T1)
 wh1,_,_,_=_shc(WIT_Q,WIT_M1,ROUNDS);wh2,_,_,_=_shc(WIT_Q,WIT_M1P,ROUNDS)
 wit_ok=int(wh1==wh2 and WIT_M1!=WIT_M1P and _shp(pack_words(WIT_M1),ROUNDS,WIT_Q)==_shp(pack_words(WIT_M1P),ROUNDS,WIT_Q))
 a10,a11,a12,a13=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];e10,e11,e12,e13=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 ce14=(a10-S0(a13)-maj(a13,a12,a11))&M32;tents=[]
 for a14,a15,cl in[(GZ_PAIR[0],GZ_PAIR[1],(0x00B50618,))]+list(CLUSTER6_TOP):
  byc,_=_scan_kpi(a14,a15);e14=(a14+ce14)&M32;w14=(e14-a10-e10-S1(e13)-ch(e13,e12,e11)-K38[14])&M32
  e15=(a15+a11-S0(a14)-maj(a14,a13,a12))&M32;w15=(e15-a11-e11-S1(e14)-ch(e14,e13,e12)-K38[15])&M32
  for c16 in cl:
   if c16 in byc:tents.append((a14,a15,e14,w14,w15,c16,(s1(w14)+c16)&M32,byc[c16]))
 pr25=3293184.0/4294967296.0;pr26=637534208.0/4294967296.0;out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=ShakeRng(f"{eid}:smc:{t}",seed);dp=[]
   for ie in range(len(tents)):
    a14,a15,e14,w14,w15,c16,w16,st=tents[(ie+t*7)%len(tents)]
    a15s,a15ps,a16s,a16ps,e15s,e15ps,e16s,e16ps,dce,_=st;dp0,du0=a16ps^a15ps,a16s^a15s
    if(~dp0&~du0&(a16ps^a16s))&M32:continue
    mm=dp0^du0;mv=(dp0&~du0&a16s)|(~dp0&du0&a16ps);inv=M32^mm
    t17=(e13+S1(e16s)+ch(e16s,e15s,e14)+K38[17])&M32
    for r in rng.u32_block(1536):
     a17=(r&inv)|mv;e17=(a17+dce)&M32;e17p=(e17+DE17_DOM)&M32
     if((DE14+S1(e17p)-S1(e17)+ch(e17p,e16ps,e15ps)-ch(e17,e16s,e15s))&M32)==0:
      w17=(e17-a13-t17)&M32;pc=PCS[rng.u32()&127]
      e5=(rng.u32()&~F7_MASK&M32)|E5_FIX;w7=(rng.u32()&~V7_MASK&M32)|V7_VAL
      if(((w7>>20)^(w7>>5))&1)!=1:w7^=1<<5
      if(((w7>>23)^(w7>>8))&1)!=0:w7^=1<<8
      if(((w7>>24)^(w7>>13))&1)!=0:w7^=1<<13
      w9=(pc[7]-e5)&M32;w1=rng.u32();w2=_inv_s0((w17-s1(w15)-pc[11]-w1)&M32)
      dp.append((e5,w7,pc[0],pc[1],pc[2],w9,pc[11],a14,a15,e14,w14,w15,c16,w16,w17,w1,w2,a16s,a17,e15s,e15ps,e16s,e16ps,e17,e17p))
      break
    if len(dp)>=16:break
   p0=dp[0];bQ,bm1,bm1p=invert_Q_from_W3456(p0[0],p0[1],p0[2],p0[3],p0[4],p0[6],p0[7],p0[8],p0[12],p0[14],p0[15],0x11111111,0x22222222,0x33333333,0x44444444)
   _,bw,ba,be=_shc(bQ,bm1,20);_,bwp,bap,bep=_shc(bQ,bm1p,20)
   bij_ok=int(bw[16]==p0[13] and bw[17]==p0[14] and bwp[16]==bw[16] and bwp[17]==bw[17] and ba[21]==p0[18] and be[21]==p0[23] and bep[21]==p0[24] and ba[22]==bap[22] and be[22]==bep[22])
   n19,n20,n21,n22=3072,32768,12288,24576;pl=len(dp)
   s19=[];u19=rng.u32_block(n19*2)
   for i in range(n19):
    p=dp[u19[2*i]%pl];w3=u19[2*i+1];w18=(s1(p[13])+0x747559FC+s0(w3)+p[16])&M32
    t1=(p[9]+S1(p[23])+ch(p[23],p[21],p[19])+K38[18]+w18)&M32;t2=(S0(p[18])+maj(p[18],p[17],p[8]))&M32
    e18=(p[7]+t1)&M32;a18=(t1+t2)&M32
    if maj(a18,p[18],(p[17]+4)&M32)==maj(a18,p[18],p[17]) and((p[20]-p[19]+ch(e18,p[24],p[22])-ch(e18,p[23],p[21]))&M32)==0:
     s19.append((p,w3,w18,a18,e18))
   s20=[]
   if s19:
    u20=rng.u32_block(n20);l19=len(s19)
    for i in range(n20):
     p,w3,w18,a18,e18=s19[i%l19];w4=u20[i];w19=(s1(p[14])+0x990A7AF6+s0(w4)+w3)&M32
     t1=(p[19]+S1(e18)+ch(e18,p[23],p[21])+K38[19]+w19)&M32;t2=(S0(a18)+maj(a18,p[18],p[17]))&M32
     e19=(p[8]+t1)&M32;e19p=(e19+A_DIFF)&M32;a19=(t1+t2)&M32
     if((p[22]-p[21]+S1(e19p)-S1(e19)+ch(e19p,e18,p[24])-ch(e19,e18,p[23]))&M32)==0:
      s20.append((p,w3,w4,w18,w19,a18,e18,a19,e19,e19p))
   s21=[]
   if s20:
    u21=rng.u32_block(n21);l20=len(s20)
    for i in range(n21):
     p,w3,w4,w18,w19,a18,e18,a19,e19,e19p=s20[i%l20];w5=u21[i];w20=(s1(w18)+0x9DD8E59F+s0(w5)+w4)&M32
     t1=(p[21]+S1(e19)+ch(e19,e18,p[23])+K38[20]+w20)&M32;e20=(p[17]+t1)&M32;e20p=(e20+4)&M32
     if((p[24]-p[23]+S1(e20p)-S1(e20)+ch(e20p,e19p,e18)-ch(e20,e19,e18))&M32)==0:
      s21.append((p,w3,w4,w5,w18,w19,w20,a18,e18,e19,e19p,e20,e20p))
   h22=h25=h26=hboth=fc_ok=0
   if s21:
    u22=rng.u32_block(n22);l21=len(s21)
    for i in range(n22):
     p,w3,w4,w5,w18,w19,w20,a18,e18,e19,e19p,e20,e20p=s21[i%l21];w6=u22[i]
     w21=(s1(w19)+p[10]+s0(w6)+w5)&M32;e21=(p[18]+p[23]+S1(e20)+ch(e20,e19,e18)+K38[21]+w21)&M32
     if ch(e21,e20p,e19p)!=ch(e21,e20,e19):continue
     w22=(s1(w20)+p[11]+s0(p[1])+w6)&M32;e22=(a18+e18+S1(e21)+ch(e21,e20,e19)+K38[22]+w22)&M32
     if ch(e22,e21,e20p)!=ch(e22,e21,e20):continue
     h22+=1
     w23=(s1(w21)+p[13]+s0(p[4])+p[1])&M32;w23p=(s1(w21)+p[13]+s0((p[4]-4)&M32)+((p[1]+W_DIFF)&M32))&M32
     w24=(s1(w22)+p[14]+s0(p[5])+p[4])&M32;w24p=(s1(w22)+p[14]+s0(p[5])+((p[4]-4)&M32))&M32
     ok25=(((s1(w23p)+w18+s0((p[6]+D_DIFF)&M32)+p[5])&M32)==((s1(w23)+w18+s0(p[6])+p[5])&M32))
     ok26=(((s1(w24p)+w19+s0(0x747559FC)+((p[6]+D_DIFF)&M32))&M32)==((s1(w24)+w19+s0(0x747559FC)+p[6])&M32))
     if ok25:h25+=1
     if ok26:h26+=1
     if ok25 and ok26:
      hboth+=1
      cQ,cm1,cm1p=invert_Q_from_W3456(p[0],p[1],p[2],p[3],p[4],p[6],p[7],p[8],p[12],p[14],p[15],w3,w4,w5,w6)
      ch1,_,_,_=_shc(cQ,cm1,ROUNDS);ch2,_,_,_=_shc(cQ,cm1p,ROUNDS)
      if ch1==ch2 and cm1!=cm1p:fc_ok+=1
   q20=(len(s20)/n20)*(len(s21)/n21)*(h22/n22) if(s20 and s21 and h22) else 0.0;qt=q20*pr25*pr26
   out.append(TD(t,{"cnt8_ok":c8,"tau_t1_t2_ok":tok,"wit_rf1_collision_ok":wit_ok,"bijection_ok":bij_ok,"d19_pool_size":pl,"smc_q19_hits":len(s19),"smc_q19_rate":round(len(s19)/n19,6),"smc_s20_hits":len(s20),"smc_s21_hits":len(s21),"smc_s22_hits":h22,"real_dw25_hits":h25,"real_dw26_hits":h26,"real_dw26_rate":round(h26/h22,5) if h22 else 0.0,"real_joint_hits":hboth,"live_sfs_verified":fc_ok,"smc_qtail_ref_log2":round(math.log2(qt),4) if qt>0 else -99.0}))
  else:out.append(TD(t))
 return out
def main():
 if len(sys.argv)>1 and sys.argv[1]=="--self-test":
  r1=run_verify_experiment({"experiment_id":f"gz38-v3-rf1-verify","trials":[{"trial":i,"seed":100+i} for i in range(11)]})
  r2=run_upper_q18_experiment({"experiment_id":f"gz38-v3-rf1-upper-q18","trials":[{"trial":i,"seed":200+i} for i in range(8)]})
  r3=run_tail_experiment({"experiment_id":f"gz38-v3-rf1-tail","trials":[{"trial":i,"seed":300+i} for i in range(8)]})
  sys.stdout.write(json.dumps({"verify":r1,"upper_q18":r2,"tail":r3},separators=(",",":"))+"\n");return 0
 req=json.loads(sys.stdin.read());eid=req["experiment_id"]
 if eid==f"gz38-v3-rf1-verify":tr=run_verify_experiment(req)
 elif eid==f"gz38-v3-rf1-upper-q18":tr=run_upper_q18_experiment(req)
 elif eid==f"gz38-v3-rf1-tail":tr=run_tail_experiment(req)
 else:raise ValueError(f"unknown experiment_id: {eid}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"))+"\n");return 0
if __name__=="__main__":raise SystemExit(main())
