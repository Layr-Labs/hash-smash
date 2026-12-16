import sys,json,math,zlib,hashlib,struct,random
from decimal import Decimal as Dc,getcontext
getcontext().prec=80;rg=range;en=enumerate
R8=38
_CF=2728
_PD="50.48"
HOT_SEED=20261213
M32=0xFFFFFFFF;M4=(1<<64)-1;M256=(1<<256)-1
K8=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB)
FIPS_IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
GZ_M0=(0x33EE28AC,0x5F8EF994,0xC787777C,0x079D17E1,0x1198D1BE,0xB527C855,0x4BFEFF01,0x4AB53195,0x1CF31BD2,0xBBFC637E,0x122DA4F9,0x48E6E447,0xD5A6B8B6,0xEA9E7AF5,0xAAC1AEAB,0xEEACEB0D)
_GH=(0xD00B8F69,0x1466ED03,0x49C1A713,0x7C64BF45,0xBD8254A1,0xC00B0CC6,0xA1382798,0x5F21292D)
def _dm(m,ds):
 r=list(m)
 for i,d in ds.items():r[i]=(r[i]+d)&M32
 return tuple(r)
GZ_M1=(0xBD07668B,0x833FE88E,0x689FFE8D,0xA52259DA,0x14B9855E,0xEE5138BA,0x88355F48,0x06D5CF5D,0x161C5001,0x4C6B7D7E,0x0E7EB888,0x747559FC,0x990A7AF6,0x9DD8E59F,0x57D7F6A3,0xC0FBD03B)
G1P=_dm(GZ_M1,{7:0x31DE0240,8:-4,10:0x28000,15:4})
_GU=(0x9F5936CA,0x5239E115,0xC1DB7DD9,0x11F2D688,0x10171E5F,0xE37FA366,0x79B07BA4,0x2BA4433C)
_GX="5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f"
_50=(0x504C454D,0x4F4E3235,0x4C495645,0x32303236,0,0,0,0,0,0,0,0,0,0,0,0x0000058D)
_51=(0x6AD85426,0x08C0963E,0x50082939,0xA21D8C14,0xEE83F6C6,0x7A4C9B07,0x50F9322C,0x621BF9DD,0x8F181081,0xF10FF68D,0x044A8D23,0xAF5F67EA,0xDAD36D97,0xDFF22FE1,0x991980DC,0x38173EF5)
_5P=_dm(_51,{8:0xE203C000,9:0x1DFC4000,11:0xE7F66000})
_40=(0x504C454D,0x4F4E3234,0x4C495645,0x32303236,0,0,0,0,0,0,0,0,0,0,0,0x00000A73)
_41=(0x6762777A,0xC17C3BA8,0x6CF121AE,0x572D7795,0xC4EA7A09,0xA2FBF058,0x710BAF6F,0xE151F2E3,0x50A3FE5E,0x4DD70DFC,0xF8051B4D,0x15CAA5B4,0xD4D5C442,0x44485928,0xD9427012,0xB37FC117)
_4P=_dm(_41,{8:0x5DFC4000,9:0xA203C000,11:0x18096000})
CORE_A=(0x3BAA4A73,0xEF43ECE6,0xAC72C958,0xB1B7FFD2,0x3D429E3B,0x93DBDD23,0x88F2ACF8,0x959EA855,0x9871DB5E,0x6A30E20F,0xDAD82F20)
CORE_AP=(0x3BAA4A73,0xEF43ECE6,0xAC72C958,0xB1B7FFD2,0x6F20A07B,0xE33142FB,0x2AA7318E,0xD935A3B4,0x9991EB9F,0x63B1F047,0xD2793D21)
CORE_E=(0x3E71C24F,0x90BB4940,0x20F2AF44,0x1E38FD64,0xE66F7C72,0xA994479E,0xC21A9D0D)
CORE_EP=(0x704FC48F,0xCAAF89E0,0xC9CF7133,0x85ADE09B,0x2017F638,0xAFF6C796,0x86580F08)
W8_T5=(0x16185001,0x161A5001,0x161C5001,0x161E5001)
F7_MASK=CORE_E[0]^CORE_EP[0];E5_FIX=0x8426BD20&F7_MASK
V7_MASK,V7_VAL=0x3E661EC0,0x06440E40
_WD,DD,A_DIFF,_ND=0x31DE0240,0x00028000,0xF8010000,0x07FF0000
DE14,DE16_DOM,DE17_DOM=0xFFFDF000,0xFFDFFE24,0xF77FFE00
TAU_T1,TAU_T2=0x6001FB3F,0x6002033F
_T1,_T2=0x8E7ED88F,0x0E7EB888
_Y1,_Y2=0x84F60A14,0x16420B4B
GP=(0x5BDE5962,0x9B3A6D8A)
WIT_Q=(0x687B6CA2,0x7690E3EF,0xA65AAD73,0x5292813C,0xC53D02CE,0x881917EE,0x1CF9EAFD,0x37F41E2D)
WIT_M1=(0xBBCED9CC,0xDD76AB73,0xD8F8936A,0xF0C1D5F2,0xBCAC76DB,0xA081816E,0xC4E2FC58,0x4755EE43,0x161C5001,0x2C6B7E89,0x0E7EB88E,0x747559FC,0x990A7AF6,0x9DD8E59F,0xDB8ED431,0x6E720308)
WIT_M1P=_dm(WIT_M1,{7:0x31DE0240,8:-4,10:0x28000,15:4})
_TC=(0xE7469EE2,0x5DEA02A0,0xFF3F)
CBITS=(10,11,20,31)
COFFS=tuple(sum(((m>>b)&1)<<CBITS[b]for b in rg(4))for m in rg(16))
_CR=((0x5BDE5962,0x9B3A6D8A,714,370147328,2243291333),(0xDFC699C2,0x2A34A042,693,426639360,3237217904),(0x6FC652C0,0x0E64CA40,986,543031296,3730748494))
_CT=((0x371175F0,0xEFFE0500,(0x743BF845,0xF43BF847,0x152A93FF,0x743BFC05,0xA342BCBC,0x233ABCBF,0x6342BC7E,0xF443FC46)),(0xC3DA9562,0xDA700492,(0x14DA7E3E,0x02C0BEB5,0xC6C0C4F5,0x53CA01FC,0xD4D281FF,0x82C8C2B4,0xC6C8C174,0x14D27E3D)),(0x671535D2,0x3BEACDD8,(0x10B82A20,0x61B76598,0x90B82620,0x81AFEA1D,0xFDA7E6E0,0x2DBF5357,0x7DAFE69D,0xBDAFE69D)),(0xD3DD5E40,0x1A32CAC0,(0x2B31FD3F,0x6C215C7F,0x2C296080,0xEB31FC7F,0x2B3A00C0,0x6B32013F,0xEB31FD3F,0x2C2960C0)),(0xE35D9942,0xFAE28CC0,(0xCD3D9894,0x6D4F189A,0x5E4DD7D2,0x1E45D413,0x9B355413,0xED47145B,0x1F3D5392,0x5E4DD3D2)),(0xEF1E3EF2,0x3AAAA7C0,(0x0D2622DD,0xB114C615,0x1126221D,0xAD1C9F16,0x512E1E1C,0xCD2E1F1C,0x3114C615,0x6D1C9F56)))
M11_DICT={87:(0xf00f00000000000f,0x10000f00f0006),164:(0xf00000,0xe0000006000f0),186:(0xf0000000ff0060,0xfe0000),238:(0x100000006000ff,0xfe),310:(0xf00000000600ef0,0x0),380:(0xb000e0000000f00,0xf0000000e00),416:(0xb0000006000,0xf10000000000000),442:(0xf0000000000,0xe000b000000f000),452:(0x1000f0000000ff00,0xfe00),521:(0xe000b00000000000,0xf000000000000000),549:(0xe0000000000f,0xff000000000f),602:(0xe000b00000000,0xf00000000f009),672:(0xf0000000000f0,0xb000e00000060),734:(0x1000f0000000ff,0xf0000000fe),761:(0xff00010f000000,0xbf00e000000000),778:(0xfe001b0e000000,0xff000000000000),784:(0xf000000f000000,0x1000fe0e000060),880:(0xef00b00f0000000,0xf10000000000000),917:(0xf0000f000000000,0x1e00fb090000000),947:(0xe6000000,0xf0000000000),954:(0xf00f0000000,0xe000b0060000000),992:(0xfe001000f0000000,0xf0000000fe000000),1072:(0x100000090000,0xf0000000000f0000),1078:(0x0,0xfe00f0090000),1086:(0xb000000000000,0x90000),1137:(0xf0001000f0000,0xf0000000f0000),1234:(0xf0001000f00000,0xf0000000f00000),1246:(0x1000f000600000,0xf000000000),1278:(0x1000fe09000000,0xf000000000),1312:(0xf000000,0x1000fe0e000900),1331:(0x6f00f00,0xe00f00),1366:(0x9600e00,0xf000000),1403:(0xf00e0000f00,0xf0000000f00),1418:(0xf00f0000000,0xb0060000f00),1456:(0xff006000,0xfe000000),1476:(0xf0006000ff00,0xfe00),1486:(0x900f000,0xe00ff006000),1531:(0xf00000000000,0xb00000000000),1566:(0xf,0xf00000090000),1654:(0xe0000000f,0xf0000000e),1686:(0xe006000f0,0xf0000000e),1733:(0xf00e00090,0xf000000f0),1748:(0xf000f00000,0xb006000f0),1936:(0xe000000f0006000,0xf000000f0000000),1971:(0xe6009f00,0xf000),1996:(0x100000006000f000,0x900f000),2047:(0xff00000000000000,0xbf00000000000000)}
RAM_REGIONS=(("rf_bitset",262144),("rf_rank_u32",32768),("rf_cold_u16",479232),("cube_a14_a15",114688),("cube_vmask",28672),("var_w8_mask",32768),("reg_file",2048),("table5_advice",4096),("swar_ctz_consts",2048),("e5_lut_sw7",4096),("huang_dfs_stack",4096),("rng_epoch_state",1024),("blk0_bs_scratch",24576),("c16_bs_scratch",6144),("stage2_cube_scratch",1024),("code_binary",32768),("pc_rows",13312))
PB=sum(sz for _,sz in RAM_REGIONS)
assert PB==1045504
def TD(t,o=None):
 d={"trial":t,"message_a_hex":None,"message_b_hex":None}
 if o is not None:d["observations"]=o
 return d
def ah(x,n):return((x>>n)|(x<<(32-n)))&M32
def S0(x):return ah(x,2)^ah(x,13)^ah(x,22)
def S1(x):return ah(x,6)^ah(x,11)^ah(x,25)
def s0(x):return ah(x,7)^ah(x,18)^(x>>3)
def s1(x):return ah(x,17)^ah(x,19)^(x>>10)
def ch(x,y,z):return z^(x&(y^z))
def maj(x,y,z):return(x&y)|(z&(x|y))
def _shc(cv,m,rounds=R8):
 w=list(m)+[0]*max(0,rounds-16)
 for i in rg(16,rounds):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
 a=[cv[3],cv[2],cv[1],cv[0]]+[0]*rounds;e=[cv[7],cv[6],cv[5],cv[4]]+[0]*rounds
 for r in rg(rounds):
  t1=(e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+K8[r]+w[r])&M32
  t2=(S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&M32
  e[r+4]=(a[r]+t1)&M32;a[r+4]=(t1+t2)&M32
 out=tuple([(cv[i]+a[rounds+3-i])&M32 for i in rg(4)]+[(cv[4+i]+e[rounds+3-i])&M32 for i in rg(4)])
 return out,w,a,e
def ar(mb,rounds=R8,iv=FIPS_IV):
 bl=len(mb)*8;pad=bytearray(mb)+b"\x80"
 while(len(pad)%64)!=56:pad.append(0)
 pad+=struct.pack(">Q",bl);cv=iv
 for off in rg(0,len(pad),64):cv,_,_,_=_shc(cv,struct.unpack(">16I",pad[off:off+64]),rounds)
 return "".join(f"{x:08x}" for x in cv)
def aJ(words):return struct.pack(f">{len(words)}I",*words)
def vt(m0,m1,mp,rounds=R8):
 cv1,_,_,_=_shc(FIPS_IV,m0,rounds)
 h1,w1,a1,e1=_shc(cv1,m1,rounds);h2,w2,a2,e2=_shc(cv1,mp,rounds)
 p1=ar(aJ(m0)+aJ(m1),rounds);p2=ar(aJ(m0)+aJ(mp),rounds)
 return(h1==h2 and p1==p2 and m1!=mp),cv1,h1,p1,(w1,a1,e1,w2,a2,e2)
class _SR:
 def __init__(Z,tag,seed):Z.tag=f"{tag}:{seed}".encode();Z.ctr=0
 def aI(Z,n):
  d=hashlib.shake_256(Z.tag+struct.pack(">I",Z.ctr)).digest(4*n);Z.ctr+=1
  return struct.unpack(f">{n}I",d)
 def u32(Z):return Z.aI(1)[0]
class _SM:
 def __init__(Z,tag,seed):Z.s=int.from_bytes(hashlib.shake_256(f"{tag}:{seed}".encode()).digest(8),"big")|1
 def u32s(Z,n):
  out=[];s=Z.s
  for _ in rg(n):
   s=(s+0x9E3779B97F4A7C15)&M4;z=s
   z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M4;z=((z^(z>>27))*0x94D049BB133111EB)&M4
   out.append((z^(z>>31))&M32)
  Z.s=s;return out
class WordRAM256:
 def __init__(Z,limit=PB):Z.ops=0;Z.mem={};Z.limit=limit
 def add(Z,a,b):Z.ops+=1;return(a+b)&M256
 def s2(Z,a,b):Z.ops+=1;return(a-b)&M256
 def band(Z,a,b):Z.ops+=1;return a&b
 def bor(Z,a,b):Z.ops+=1;return a|b
 def bxor(Z,a,b):Z.ops+=1;return a^b
 def bnot(Z,a):Z.ops+=1;return a^M256
 def shl(Z,a,s):Z.ops+=1;return(a<<s)&M256
 def shr(Z,a,s):Z.ops+=1;return a>>s
 def branch(Z,c):Z.ops+=1;return bool(c)
 def rand256(Z,val):Z.ops+=1;return val&M256
 def load256_checked(Z,addr):
  if(addr&31)!=0 or addr<0 or addr+32>Z.limit:raise ValueError(f"OOB load256: {addr}")
  Z.ops+=1;return Z.mem.get(addr,0)
 def store256_checked(Z,addr,val):
  if(addr&31)!=0 or addr<0 or addr+32>Z.limit:raise ValueError(f"OOB store256: {addr}")
  Z.ops+=1;Z.mem[addr]=val&M256
 A=add;S=s2;B=band;O=bor;X=bxor;N=bnot;L=shl;R=shr;Br=branch;Ld=load256_checked;St=store256_checked
PCS=[]
for _v in rg(32):
 _ti,_hi,_j=(_v>>4)&1,(_v>>3)&1,_v&7
 _e6=(0x19CCDF02+_j+(_hi<<31)+(_ti<<13))&M32;_a2=(0xC2745B13+_j+(_hi<<31)+(_ti<<13))&M32
 _w10=(0x8E7ED88F-_j+(_hi<<31)-(_ti<<13))&M32
 for _w8 in W8_T5:
  _ca1=(S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],_a2)-CORE_A[2])&M32
  _ce4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K8[8]-_w8)&M32
  _ca0=(S0(CORE_A[0])-CORE_A[1])&M32
  _cth=(CORE_E[0]-2*CORE_A[0]-S1(_e6)-K8[7]+S0(_a2))&M32
  _kw9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],_e6)-K8[9])&M32
  _ke4=(_ce4-(_e6&CORE_E[0])+CORE_E[0]+1)&M32;_ka0=(_ca0+(CORE_A[0]&_a2))&M32;_a32=CORE_A[0]^_a2
  PCS.append((_e6,_a2,_w8,_ca1,_ce4,_ca0,_cth,_kw9,_ke4,_ka0,_a32,_w10))
def Q1(idx):
 m=0
 for p in PCS:m|=(p[idx]^PCS[0][idx])
 return m
VM_E6,_BE=Q1(0),PCS[0][0];_V2,_BA=Q1(1),PCS[0][1]
_V1,_B1=Q1(3),PCS[0][3];_V4,_B4=Q1(4),PCS[0][4]
_VK,_BK=Q1(8),PCS[0][8];_VA,_BO=Q1(9),PCS[0][9]
_V3,_B3=Q1(10),PCS[0][10];_CC=PCS[0][5]
CM=tuple(sum(((L>>b)&1)<<L for L in rg(256))for b in rg(8))
REP16=tuple(0xFFFF<<(16*i)for i in rg(16))
CTZ6_REG=sum((((v&-v).bit_length()-1)if v else 6)<<(4*v)for v in rg(64))
BMASK=tuple(sum((1<<bit)for bit in rg(256)if not((bit//(1<<s))&1))for s in rg(5))
_F8=tuple(b for b in rg(31)if not((F7_MASK>>b)&1))
FREEA_MAP={k:CM[i]for i,k in en((0,1,2,3,4,5,8,11))}
FREEB13_MAP={k:CM[i]for i,k in en((13,14,15,16))}
_CP={22:13,23:14,24:15,28:16,29:17}
M55=int("55"*32,16);M33=int("33"*32,16);M0F=int("0f"*32,16)
def X7(Q,e5,e6,a2,w8):
 a1=(e5+S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],a2)-CORE_A[2])&M32
 e4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K8[8]-w8-ch(CORE_E[0],e6,e5))&M32
 a0=(e4+S0(CORE_A[0])-CORE_A[1]+maj(CORE_A[0],a2,a1))&M32
 e0=(a0+Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&M32
 e1=(a1+Q[2]-S0(a0)-maj(a0,Q[0],Q[1]))&M32
 w0=(e0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-K8[0])&M32
 w1=(e1-Q[2]-Q[6]-S1(e0)-ch(e0,Q[4],Q[5])-K8[1])&M32
 w9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],e6)-K8[9]-e5)&M32
 return(w9+s0(w1)+w0)&M32
def gk(c):
 c^=((c&1)<<19)
 return((c>>2)&0xF)|(((c>>9)&1)<<4)|(((c>>11)&0x1FFF)<<5)|(((c>>25)&0x1F)<<18)
def W7(c):return((c>>2)&0xF)|(((c>>9)&1)<<4)|(((c>>11)&0x1FFF)<<5)|(((c>>25)&0x1F)<<18)
def W6(c):k=gk(c);return k^((k>>21)&3)
def W5(c):k=W6(c);return(k>>21)|(((k>>8)&0x1FFF)<<5)|((k&255)<<18)
def recon_m1_pair(Q,e5,w7,e6,a2,w8,aq,z4,z5):
 a1=(e5+S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],a2)-CORE_A[2])&M32
 e4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K8[8]-w8-ch(CORE_E[0],e6,e5))&M32
 a0=(e4+S0(CORE_A[0])-CORE_A[1]+maj(CORE_A[0],a2,a1))&M32
 w9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],e6)-K8[9]-e5)&M32
 ab=[Q[3],Q[2],Q[1],Q[0],a0,a1,a2]+list(CORE_A[:5]);eb=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,e4,e5,e6,CORE_E[0]]
 for r in rg(3,-1,-1):eb[r+4]=(ab[r+4]+ab[r]-S0(ab[r+3])-maj(ab[r+3],ab[r+2],ab[r+1]))&M32
 m1=[(eb[r+4]-ab[r]-eb[r]-S1(eb[r+3])-ch(eb[r+3],eb[r+2],eb[r+1])-K8[r])&M32 for r in rg(7)]
 aB=(z4+CORE_A[7]-S0(CORE_A[10])-maj(CORE_A[10],CORE_A[9],CORE_A[8]))&M32
 aj=(aB-CORE_A[7]-CORE_E[3]-S1(CORE_E[6])-ch(CORE_E[6],CORE_E[5],CORE_E[4])-K8[14])&M32
 v5=(z5+CORE_A[8]-S0(z4)-maj(z4,CORE_A[10],CORE_A[9]))&M32
 x5=(v5-CORE_A[8]-CORE_E[4]-S1(aB)-ch(aB,CORE_E[6],CORE_E[5])-K8[15])&M32
 m1+=[w7,w8,w9,aq,0x747559FC,0x990A7AF6,0x9DD8E59F,aj,x5]
 mp=list(m1);mp[7]=(mp[7]+_WD)&M32;mp[8]=(mp[8]-4)&M32;mp[10]=(mp[10]+DD)&M32;mp[15]=(mp[15]+4)&M32
 return tuple(m1),tuple(mp)
class _C:
 __slots__=("v",)
 def __init__(s,v):s.v=v
C0,C1=_C(0),_C(M256)
M7=lambda v:sum(v<<(36*i)for i in rg(7));LANE32_M=M7(M32);G2=M7(1<<32);O6=M7(1);H6=G2
def nt(vm,x):return(C0 if x.v else C1)if type(x)is _C else vm.N(x)
def aS(vm,a,b):return(C0 if a.v==0 else b)if type(a)is _C else((C0 if b.v==0 else a)if type(b)is _C else vm.B(a,b))
def ot(vm,a,b):return(b if a.v==0 else C1)if type(a)is _C else((a if b.v==0 else C1)if type(b)is _C else vm.O(a,b))
def xt(vm,a,b):return(b if a.v==0 else nt(vm,b))if type(a)is _C else((a if b.v==0 else nt(vm,a))if type(b)is _C else vm.X(a,b))
_uw=lambda x:x.v if type(x)is _C else x
def f1(vm,q,n,h=1):
 vs=[x for x in q if type(x)is not _C];o=sum(1 for x in q if type(x)is _C and x.v)+n
 if not vs:return(C1 if o&1 else C0),(C1 if o>=2 else C0)
 if len(vs)==1:x=vs[0];return(C0 if h>1 else(vm.N(x)if o&1 else x)),(C1 if o==2 else(x if o==1 else C0))
 if len(vs)==2:return(C0,(vm.O(vs[0],vs[1])if o else vm.B(vs[0],vs[1])))if h>1 else(aR(vm,vs[0],vs[1],o)if h else((vm.N(vm.X(vs[0],vs[1]))if o else vm.X(vs[0],vs[1])),C0))
 return(C0,vm.X(vs[0],vm.B(vm.X(vs[0],vs[1]),vm.X(vs[0],vs[2]))))if h>1 else(q8(vm,vs[0],vs[1],vs[2])if h else(vm.X(vm.X(vs[0],vs[1]),vs[2]),C0))
def W2(vm,A,B,C,nb=32):
 S,Co=[C0]*nb,[C0]*nb
 for i in rg(nb):
  S[i],co=f1(vm,(A[i],B[i],C[i]),0,i+1<nb)
  if i+1<nb:Co[i+1]=co
 return S,Co
def W1(vm,A,B,nb=32,raw=1,km=-1):
 S=[C0]*nb;c=C0
 for i in rg(nb):S[i],c=f1(vm,(A[i],B[i],c),0,(1 if(km<0 or((km>>i)&1))else 2)if i+1<nb else 0)
 return[x.v if type(x)is _C else x for x in S]if raw else S
def W0(vm,A,B,K):
 U,V=[C0]*32,[C0]*32
 for i in rg(32):
  U[i],co=f1(vm,(A[i],B[i]),(K>>i)&1,i<31)
  if i<31:V[i+1]=co
 return W1(vm,U,V,32,0)
def X9(vm,W,nz=32):
 W=list(W);z=lambda x:type(x)is _C and not x.v
 for s in rg(5):
  d=1<<s;nM=BMASK[s]
  for q in rg(0,32,2*d):
   for k in rg(d):
    i,j=q+k,q+k+d;a,b=W[i],W[j];az,bz=z(a),z(b)
    if s==4 and nz==16 and i>=2:continue
    if az and bz:continue
    if az:t=vm.B(b,nM);W[i]=vm.L(t,d);W[j]=vm.X(b,t)
    elif bz:W[j]=vm.B(vm.R(a,d),nM);W[i]=vm.B(a,nM)
    else:t=vm.B(vm.X(vm.R(a,d),b),nM);W[i]=vm.X(a,vm.L(t,d));W[j]=vm.X(b,t)
 return W
def _wA(vm,a,b):return vm.B(vm.A(a,b),LANE32_M)
def _wS(vm,a,b):return vm.B(vm.S(vm.O(a,G2),b),LANE32_M)
def wR(vm,x,n):return vm.O(vm.B(vm.R(x,n),M7((1<<(32-n))-1)),vm.B(vm.L(x,32-n),M7(((1<<n)-1)<<(32-n))))
def _wS0(vm,x):return vm.X(vm.X(wR(vm,x,2),wR(vm,x,13)),wR(vm,x,22))
def _wS1(vm,x):return vm.X(vm.X(wR(vm,x,6),wR(vm,x,11)),wR(vm,x,25))
def _wG0(vm,x):return vm.X(vm.X(wR(vm,x,7),wR(vm,x,18)),vm.B(vm.R(x,3),M7((1<<29)-1)))
def _wM(vm,x,y,z):return vm.O(vm.B(x,y),vm.B(z,vm.X(x,y)))
def _wP(vm,v32):v=vm.O(v32,vm.L(v32,36));v=vm.O(v,vm.L(v,72));return vm.B(vm.O(v,vm.L(v,144)),LANE32_M)
def X6(vm,v,k):return vm.S(0,vm.B(vm.R(v,k)if k else v,1))
def splat_bits32(vm,val,n=32):return[X6(vm,val,i)for i in rg(n)]
def verify_bs_block0(rng):
 vm=WordRAM256();STB,WB=967680,975872;ss=[None]*8;ws=[None]*16
 def sw(b,ix,P):
  o=b+(ix<<10);(ss if b==STB else ws)[ix]=P
  for k in rg(32):
   if type(P[k])is not _C:vm.St(o+(k<<5),P[k])
 def lw(b,ix):o=b+(ix<<10);P=(ss if b==STB else ws)[ix];return[P[k]if type(P[k])is _C else vm.Ld(o+(k<<5))for k in rg(32)]
 Mp=[[vm.rand256(sum(w<<(32*j)for j,w in en(rng.aI(8))))for _ in rg(32)]for _ in rg(8)]+[[C0]*32 for _ in rg(8)]
 for i in rg(8):sw(STB,i,[C1 if((FIPS_IV[i]>>k)&1)else C0 for k in rg(32)])
 for i in rg(16):sw(WB,i,Mp[i])
 ix=[0,1,2,3,4,5,6,7]
 for r in rg(R8):
  if r>=16:
   w2,w7,x5,ao=lw(WB,(r-2)&15),lw(WB,(r-7)&15),lw(WB,(r-15)&15),lw(WB,(r-16)&15)
   s1w=[xt(vm,xt(vm,w2[(k+17)&31],w2[(k+19)&31]),w2[k+10])if k<22 else xt(vm,w2[(k+17)&31],w2[(k+19)&31])for k in rg(32)]
   s0w=[xt(vm,xt(vm,x5[(k+7)&31],x5[(k+18)&31]),x5[k+3])if k<29 else xt(vm,x5[(k+7)&31],x5[(k+18)&31])for k in rg(32)]
   u1,v1=W2(vm,s1w,w7,s0w);u2,v2=W2(vm,u1,v1,ao);wr=W1(vm,u2,v2,32,0);sw(WB,r&15,wr)
  else:wr=lw(WB,r)
  e,f,g,h=lw(STB,ix[4]),lw(STB,ix[5]),lw(STB,ix[6]),lw(STB,ix[7])
  PS1=[xt(vm,xt(vm,e[(k+6)&31],e[(k+11)&31]),e[(k+25)&31])for k in rg(32)]
  PCh=[xt(vm,g[k],aS(vm,e[k],xt(vm,f[k],g[k])))for k in rg(32)]
  u1,v1=W2(vm,h,PS1,PCh);u2,v2=W2(vm,u1,v1,wr);t1=W0(vm,u2,v2,K8[r])
  a,bw,c,d=lw(STB,ix[0]),lw(STB,ix[1]),lw(STB,ix[2]),lw(STB,ix[3])
  PS0=[xt(vm,xt(vm,a[(k+2)&31],a[(k+13)&31]),a[(k+22)&31])for k in rg(32)]
  PMj=[ot(vm,aS(vm,a[k],bw[k]),aS(vm,c[k],xt(vm,a[k],bw[k])))for k in rg(32)]
  t2=W1(vm,PS0,PMj,32,0);sw(STB,ix[7],W1(vm,t1,t2,32,0));sw(STB,ix[3],W1(vm,d,t1,32,0));ix=[ix[7]]+ix[:7]
 Qw=[X9(vm,W1(vm,lw(STB,ix[i]),[C1 if((FIPS_IV[i]>>k)&1)else C0 for k in rg(32)]),32)for i in rg(8)];mism=0
 for ln in rg(256):
  m0l=tuple(sum(((Mp[wi][k]>>ln)&1)<<k for k in rg(32))for wi in rg(8))+(0,)*8;rq,_,_,_=_shc(FIPS_IV,m0l,R8);ri,ci=ln&31,ln>>5
  for i in rg(8):
   if((Qw[i][ri]>>(32*ci))&M32)!=rq[i]:mism+=1
 return mism,vm.ops,round(vm.ops/(256.0*209.33),4)
def Z2(vm,ao):
 out=[];v=vm.B(ao,63)
 while vm.Br(v):out.append(vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7));v=vm.B(v,vm.S(v,1))
 t=vm.R(ao,6)
 if vm.Br(t):
  v=vm.B(t,63)
  while vm.Br(v):out.append(vm.A(6,vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7)));v=vm.B(v,vm.S(v,1))
  v=vm.R(t,6)
  while vm.Br(v):out.append(vm.A(12,vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7)));v=vm.B(v,vm.S(v,1))
 return out
def Z1(vm,mask):
 out=[]
 for qi in rg(4):
  q=vm.B(vm.R(mask,qi*64),M4)if qi else vm.B(mask,M4)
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
class _D(int):pass
class _FV:
 def __init__(Z,v,t=0):Z.v,Z.W,Z.t=v,set(),t
 def __getattr__(Z,n):return(lambda a,b=C0:Z._g(n,a,b))if n in"XBOSNR"else getattr(Z.v,n)
 def _g(Z,n,a,b):
  da,db=[type(z)is _D or not(Z.t or hasattr(z,"v"))for z in(a,b)];x,y=[getattr(z,"v",z)for z in(a,b)]
  r=x^M256 if n=="N"else x^y if n=="X"else x&y if n=="B"else x|y if n=="O"else x-y&M256 if n=="S"else x>>y
  if not da|db:return C0 if r==0 else C1 if r==M256 else r
  if da!=db and n in"XBOS":
   c,d=(y,a)if da else(x,b);i=M256*(n=="B")
   if c==i and n!="S":return d
   if c==M256-i and n in"BO":return C0 if n=="B"else C1
   if c%M256 and c not in Z.W:Z.W|={c};Z.v.ops+=2
  Z.v.ops+=1;return _D(r)
def aR(f,x,y,c):
 if type(y)is _C:x,y=y,x
 if type(x)is _C:
  s=(x.v>0)+c
  if type(y)is _C:t=s+(y.v>0);return(C1 if t&1 else C0),(C1 if t>1 else C0)
  return(y,C0)if s==0 else((f.N(y),y)if s==1 else(y,C1))
 return(f.X(x,y),f.B(x,y))if c==0 else(f.N(f.X(x,y)),f.O(x,y))
def q8(f,x,y,z):
 for a,b,c in((x,y,z),(y,x,z),(z,x,y)):
  if type(a)is _C:return aR(f,b,c,a.v>0)
 t=f.X(x,y);return f.X(t,z),f.X(x,f.B(t,f.X(x,z)))
def _q8u(f,u,c1,cc):
 if u in(0,M256):return aR(f,c1,cc,u>0)
 return q8(f,u,c1,cc)
def _bst(vm,al,c1,c4,c0,c2,w0,w1,w5,w8,w3,k,e5k,em,pc,ec,s3=None):
 f=_FV(vm,k<7);e7,a3,ca=(CORE_E[0]>>k)&1,(CORE_A[0]>>k)&1,(_CC>>k)&1;e6,a2,_,c1c,c4c=pc[:5]
 if not((_V1>>k)&1):ck=(_B1>>k)&1;a1,n1=aR(f,c1,C1 if em else C0,ck)if em in(0,1)else aR(f,e5k,c1,ck)
 else:cm=s3[0]if s3 and k==13 else X6(f,c1c,k);a1,n1=aR(f,cm,c1,em)if em in(0,1)else q8(f,e5k,cm,c1)
 cv,ev=(_V4>>k)&1,(VM_E6>>k)&1;e6m=C0
 if e7:
  if not cv and not ev:e4,n4=aR(f,c4,C1 if((_BE>>k)&1)==0 else C0,(_B4>>k)&1)
  else:
   aD=X6(f,c4c,k)if cv else C0;e6m=(s3[1]if s3 and k==13 else X6(f,e6,k))if ev else C0;n8=f.N(e6m)if ev else C0
   e4,n4=aR(f,n8,c4,(_B4>>k)&1)if not cv else(aR(f,aD,c4,((_BE>>k)&1)^1)if not ev else q8(f,aD,n8,c4))
 elif not cv:ck=(_B4>>k)&1;e4,n4=aR(f,c4,C0 if em else C1,ck)if em in(0,1)else aR(f,(e5k^M256),c4,ck)
 else:aD=X6(f,c4c,k);e4,n4=aR(f,aD,c4,em^1)if em in(0,1)else q8(f,aD,(e5k^M256),c4)
 av=(_V2>>k)&1;am=(s3[2]if s3 and k==13 else X6(f,a2,k))if av else C0;e6m=(s3[1]if s3 and k==13 else X6(f,e6,k))if(ev and not e7)else e6m;efm=s3[k-10]if s3 else X6(f,ec,k)
 return _btl(f,al,a1,n1,e4,n4,em,av,am,ev,e6m,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,efm,e5k)
def _btl(f,al,a1,n1,e4,n4,em,av,am,ev,e6m,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,efm,e5k=None,n7s=None,shu=None):
 if shu is not None:a0,nc0,nc2=shu;ab=None
 else:
  if not av:a2k=(_BA>>k)&1;ab=None;u0,u1=aR(f,e4,C1 if a3 else C0,ca)if a3==a2k else aR(f,e4,a1,ca)
  else:ab=f.O(am,a1)if a3 else f.B(am,a1);u0,u1=aR(f,e4,ab,ca)
  a0,cc=f.X(u0,c0),f.B(u0,c0);nc0,nc2=_q8u(f,u1,c2,cc)if k<29 else(C0,C0)
 m3=(f.O(a1,a0)if((_BA>>k)&1)else f.B(a1,a0))if not av else(f.X(ab,f.B(a0,f.X(am,a1)))if not a3 else f.X(am,f.B(f.X(am,a1),f.X(am,a0))))
 nc7=((C1 if em==0 else(C0 if em==1 else(e5k^M256)))if((_BE>>k)&1)else(n7s if n7s is not None else f.N(e4)))if not ev else f.N(f.B(f.N(e6m),e4)if em==0 else(f.O(e6m,e4)if em==1 else f.X(e4,f.B(e6m,f.X(e5k,e4)))))
 if k==29:v0,_=q8(f,m3,nc7,efm);wk=f.X(v0,w0);return f.B(al,wk if((V7_VAL>>k)&1)else f.N(wk)),C0,C0,C0,C0,C0,C0,w5,w8,w3
 v0,v1=q8(f,m3,nc7,efm);wk,c11=f.X(v0,w0),f.B(v0,w0);nw0,nw1=_q8u(f,v1,w1,c11);na=al
 if(V7_MASK>>k)&1:na=f.B(na,wk if((V7_VAL>>k)&1)else f.N(wk))
 nw5,nw8,nw3=(wk if k==5 else w5),(wk if k==8 else w8),(wk if k==13 else w3)
 if k==20:na=f.B(na,f.X(wk,w5))
 if k==23:na=f.B(na,f.N(f.X(wk,w8)))
 if k==24:na=f.B(na,f.N(f.X(wk,w3)))
 return na,n1,n4,nc0,nc2,nw0,nw1,nw5,nw8,nw3
def _bsp(vm,al,c1,c4,c0,c2,w0,w1,w5,w8,w3,k,pc,ec):
 f=_FV(vm);e7,a3,ca=(CORE_E[0]>>k)&1,(CORE_A[0]>>k)&1,(_CC>>k)&1;e6,a2,_,c1c,c4c=pc[:5]
 if not((_V1>>k)&1):
  ck=(_B1>>k)&1
  if type(c1)is _C:ai,n10=aR(f,c1,C0,ck);aC,n11=aR(f,c1,C1,ck)
  else:nc=f.N(c1);ai,n10,aC,n11=(c1,C0,nc,c1)if ck==0 else(nc,c1,c1,C1)
 else:
  cm=X6(f,c1c,k)
  if type(c1)is _C:ai,n10=aR(f,cm,c1,0);aC,n11=aR(f,cm,c1,1)
  else:x1=f.X(cm,c1);ai,n10,aC,n11=x1,f.B(cm,c1),f.N(x1),f.O(cm,c1)
 cv,ev=(_V4>>k)&1,(VM_E6>>k)&1;e6m=X6(f,e6,k)if ev else C0
 if e7:
  if not cv and not ev:es,ns=aR(f,c4,C1 if((_BE>>k)&1)==0 else C0,(_B4>>k)&1)
  else:
   aD=X6(f,c4c,k)if cv else C0;n8=f.N(e6m)if ev else C0
   es,ns=aR(f,n8,c4,(_B4>>k)&1)if not cv else(aR(f,aD,c4,((_BE>>k)&1)^1)if not ev else q8(f,aD,n8,c4))
  e40=e41=es;n40=n41=ns
 elif not cv:
  ck=(_B4>>k)&1
  if type(c4)is _C:e40,n40=aR(f,c4,C1,ck);e41,n41=aR(f,c4,C0,ck)
  else:nc=f.N(c4);e40,n40,e41,n41=(nc,c4,c4,C0)if ck==0 else(c4,C1,nc,c4)
 else:
  aD=X6(f,c4c,k)
  if type(c4)is _C:e40,n40=aR(f,aD,c4,1);e41,n41=aR(f,aD,c4,0)
  else:x4=f.X(aD,c4);e40,n40,e41,n41=f.N(x4),f.O(aD,c4),x4,f.B(aD,c4)
 av=(_V2>>k)&1;am=X6(f,a2,k)if av else C0;efm=X6(f,ec,k);n7s=f.N(es)if(not ev and not((_BE>>k)&1)and e7)else None
 shu=None
 if e7 and not av and a3==((_BA>>k)&1):
  u0,u1=aR(f,e40,C1 if a3 else C0,ca);a0,cc=f.X(u0,c0),f.B(u0,c0);nc0,nc2=_q8u(f,u1,c2,cc)if k<29 else(C0,C0);shu=(a0,nc0,nc2)
 return _btl(f,al,ai,n10,e40,n40,0,av,am,ev,e6m,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,efm,None,n7s,shu),_btl(f,al,aC,n11,e41,n41,1,av,am,ev,e6m,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,efm,None,n7s,shu)
def W4(vm,p18s):
 W=[0]*16+[C0]*16
 for ix,val in en(p18s):r,c=ix&15,ix>>4;W[r]=vm.O(W[r],vm.L(val,c<<5))if c else val
 P=X9(vm,W,16);Po=[M256 if((E5_FIX>>b)&1)else 0 for b in rg(32)]
 for j,b in en(_F8):p=P[j];p=p.v if type(p)is _C else p;Po[b]=vm.O(p,vm.L(p,16))
 Po[31]=sum(0xFFFF0000<<(32*c)for c in rg(8));return Po
def Q4(vm,val,vmm,b0):return[X6(vm,val,i)if((vmm>>i)&1)else(C1 if((b0>>i)&1)else C0)for i in rg(32)]
_pack128=W4
def W3(vm,Qpl,pc,Pe5):
 k0p,k1p,p01,p45,q4p,kcp=Qpl;q1c,k4c,kac,a32c=pc[3],pc[8],pc[9],pc[10]
 e5t=[Pe5[b]if(b in _F8 or b==31)else(C1 if((E5_FIX>>b)&1)else C0)for b in rg(32)]
 a1t=W1(vm,e5t,Q4(vm,q1c,_V1,_B1),32,0);k4s=Q4(vm,k4c,_VK,_BK);n5s=[C0 if((CORE_E[0]>>i)&1)else nt(vm,e5t[i])for i in rg(32)]
 ma=[aS(vm,x,a1t[i])for i,x in en(Q4(vm,a32c,_V3,_B3))];u0,v0=W2(vm,k4s,n5s,ma);u0,v0=W2(vm,u0,v0,Q4(vm,kac,_VA,_BO));Pa0=W1(vm,u0,v0);Pe0=W1(vm,Pa0,k0p)
 na0=[vm.N(x)for x in Pa0];ns0=[vm.X(vm.X(Pa0[(i+2)&31],Pa0[(i+13)&31]),na0[(i+22)&31])for i in rg(32)]
 ne0=[vm.N(x)for x in Pe0];ns1=[vm.X(vm.X(Pe0[(i+6)&31],Pe0[(i+11)&31]),ne0[(i+25)&31])for i in rg(32)]
 PM=[vm.B(p01[i],na0[i])for i in rg(32)];PC=[vm.B(p45[i],vm.X(Pe0[i],q4p[i]))for i in rg(32)]
 u1,v1=W2(vm,a1t,ns0,ns1);u2,v2=W2(vm,PM,PC,k1p);u3,v3=W2(vm,u1,v1,u2);u4,v4=W2(vm,u3,v3,v2)
 pw1=W1(vm,u4,v4);ps0=[vm.X(vm.X(pw1[(i+7)&31],pw1[(i+18)&31]),pw1[i+3])if i<29 else vm.X(pw1[(i+7)&31],pw1[(i+18)&31])for i in rg(30)]
 a1,b1=W2(vm,Pa0[:30],[n5s[i]if not((CORE_E[0]>>i)&1)else nt(vm,e5t[i])for i in rg(30)],ps0,30);a2,b2=W2(vm,a1,b1,kcp,30);Pc=W1(vm,a2,b2,30,1,0x3EFFFA3D)
 K3=[Pc[2],Pc[3],Pc[4],Pc[5],Pc[9],Pc[11],Pc[12],Pc[13],Pc[14],Pc[15],Pc[16],Pc[17],Pc[18],vm.X(Pc[19],Pc[0]),Pc[20],Pc[21],Pc[22],Pc[23],Pc[25],Pc[26],Pc[27],Pc[28],Pc[29]]
 K3[0]=vm.X(K3[0],K3[21]);K3[1]=vm.X(K3[1],K3[22]);return X9(vm,[K3[21],K3[22],C0,C0,C0]+K3[8:21]+K3[:8]+[C0]*6,26)
_NE7,_MB0,_M3,_MW1,_MW2,_MB1,_MB2,_MB3=map(M7,((~CORE_E[0])&M32,1,3,0x3FF<<5,0x7<<15,0xF<<18,1<<22,0x7<<23))
_bs_c16_k23=W3
def _sw7_resid(vm,Q,K0,K1,K2,q1t,q4t,pc,p18s):
 c1,k9,k4,ka,a3=pc[3],pc[7],pc[8],pc[9],pc[10]
 Sc1,Sk4,Ska,Sa3=_wP(vm,c1),_wP(vm,k4),_wP(vm,ka),_wP(vm,a3)
 Sk0,Swk,Skc=_wP(vm,K0),_wP(vm,vm.B(vm.S(K2,vm.B(Q[0],Q[1])),M32)),_wP(vm,vm.B(vm.A(k9,K1),M32))
 Sq01,Sq45,Sq5=_wP(vm,q1t),_wP(vm,q4t),_wP(vm,Q[5])
 e5s=[]
 for p18 in p18s:
  vm.ops+=5;e5=E5_FIX
  for j,b in en(_F8):
   if(p18>>j)&1:e5|=(1<<b)
  e5s.append(e5);e5s.append(e5|0x80000000)
 out=[]
 for ps2 in rg(0,len(e5s),7):
  s2=e5s[ps2:ps2+7];Se5=s2[0]
  for l in rg(1,len(s2)):Se5=vm.O(Se5,vm.L(s2[l],36*l))
  Sa1=_wA(vm,Se5,Sc1);Sa0=_wA(vm,vm.A(Sk4,vm.B(vm.N(Se5),_NE7)),vm.A(Ska,vm.B(Sa3,Sa1)));Se0=_wA(vm,Sa0,Sk0)
  Sw1=_wS(vm,vm.A(Sa1,Swk),_wA(vm,vm.A(_wS0(vm,Sa0),vm.B(Sa0,Sq01)),vm.A(_wS1(vm,Se0),vm.X(Sq5,vm.B(Se0,Sq45)))))
  Sc16=_wA(vm,_wS(vm,vm.A(Skc,Sa0),Se5),_wG0(vm,Sw1))
  Sc=vm.X(Sc16,vm.L(vm.B(Sc16,_MB0),19));Sr=vm.B(vm.R(Sc,28),_M3)
  Sk=vm.X(vm.O(Sr,vm.O(vm.O(vm.B(vm.R(Sc,9),_MW1),vm.B(vm.R(Sc,10),_MW2)),vm.O(vm.O(vm.B(vm.L(Sc,16),_MB1),vm.B(vm.L(Sc,13),_MB2)),vm.B(vm.L(Sc,12),_MB3)))),vm.L(Sr,18))
  for l in rg(len(s2)):out.append(vm.B(vm.R(Sk,36*l),0x3FFFFFF)if l else vm.B(Sk,0x3FFFFFF))
 return out
def X8(h0,pc):
 e6,a2,_,q1c,e4c,c0c,chc=pc[:7];out=[];sK=[(0,0,0,1,0,1,1,0)]
 while sK:
  k,e5,k1a,k4a,k0a,kta,kwa,w7=sK.pop()
  if k==32:
   if(((w7>>20)^(w7>>5))&1)==1 and(((w7>>23)^(w7>>8))&1)==0 and(((w7>>24)^(w7>>13))&1)==0:out.append((e5,w7))
   continue
  lo=((E5_FIX>>k)&1) if((F7_MASK>>k)&1)else 0;hi=lo if((F7_MASK>>k)&1)else 1
  for bit in rg(lo,hi+1):
   s1v=bit+((q1c>>k)&1)+k1a;a1k=s1v&1
   ch8=((e6>>k)&1) if((CORE_E[0]>>k)&1)else bit;s4v=((e4c>>k)&1)+(ch8^1)+k4a;e4k=s4v&1
   a3k,a2k=(CORE_A[0]>>k)&1,(a2>>k)&1;s0v=e4k+((c0c>>k)&1)+((a3k&a2k)|(a1k&(a3k|a2k)))+k0a;a0k=s0v&1
   m3=(a2k&a1k)|(a0k&(a2k|a1k));ch7=bit if((e6>>k)&1)else e4k
   stv=((chc>>k)&1)+m3+(ch7^1)+kta;s7v=(stv&1)+(((h0>>k)&1)^1)+kwa;w7k=s7v&1
   if((V7_MASK>>k)&1)and w7k!=((V7_VAL>>k)&1):continue
   sK.append((k+1,e5|(bit<<k),s1v>>1,s4v>>1,s0v>>1,stv>>1,s7v>>1,w7|(w7k<<k)))
 return out
def verify_hot_static_e2e():
 rng=random.Random(HOT_SEED);vm=WordRAM256();tot_s=0;mism=0;fv=_FV(vm);mxp=0
 for blk in rg(48):
  Q,_,_,_=_shc(FIPS_IV,[rng.getrandbits(32)for _ in rg(16)],R8)
  h0=Q[0];ht=vm.B(vm.R(h0,19),0x7FF);vm.ops+=2;mlo,mhi=M11_DICT[ht];m128=mlo|(mhi<<64)
  if not vm.Br(m128):continue
  vm.ops+=45;K0=(Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&M32
  K1=(K0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-K8[0])&M32;K2=(-Q[6]-K8[1])&M32
  q1t,q4t=Q[0]^Q[1],Q[4]^Q[5];Kw1e=(-Q[6]-K8[1]-(Q[0]&Q[1])+(~q1t&M32)+((~Q[4]&~Q[5])&M32)+4)&M32
  Qp=[None];ak=[]
  for v in rg(32):
   nib=(m128>>(v*4))&0xF
   if not nib:continue
   vm.ops+=5;pc0=PCS[v*4];ef=_D(vm.S(pc0[6],h0))
   al,c1,c4,c00,c01,w0,w1,w5,w8,w13=M256,C0,C1,C0,C0,C1,C0,C0,C0,C0
   for k in rg(12):
    e5k,em=(FREEA_MAP[k],2)if k in FREEA_MAP else(C1 if((E5_FIX>>k)&1)else C0,(E5_FIX>>k)&1)
    al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bst(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,e5k,em,pc0,ef)
    if k>5 and not vm.Br(_uw(al)):break
   if not _uw(al):continue
   r0,r1=_bsp(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,12,pc0,ef)
   aE=[];c8=[0]*8;sb8=[];sl=0
   for bv,rr in((0,r0),(1<<8,r1)):
    au=_uw(rr[0])
    if not vm.Br(au):continue
    s8=[_uw(x)for x in rr[1:9]];nz=[ri for ri in rg(8)if vm.Br(s8[ri])]
    for L in Z1(vm,au):
     rm=REP16[sl];mk=vm.L(1,L)
     for ri in nz:
      if vm.Br(vm.B(s8[ri],mk)):c8[ri]=vm.O(c8[ri],rm)
     sb8.append(vm.O(L,bv)if bv else L);sl+=1
     if sl==16:aE.append((M256,c8,sb8));c8=[0]*8;sb8=[];sl=0
   if sl>0:vm.ops+=2;aE.append(((1<<(sl<<4))-1,c8,sb8))
   if not aE:continue
   s13=(X6(vm,pc0[3],13),X6(vm,pc0[0],13),X6(vm,pc0[1],13),X6(vm,ef,13),X6(vm,ef,14),X6(vm,ef,15),X6(vm,ef,16))
   bo=[]
   for al,rg8,s_b in aE:
    c1,c4,c00,c01,w0,w1,w5,w8=rg8;w13=C0
    for k in rg(13,17):al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bst(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,FREEB13_MAP[k],2,pc0,ef,s13)
    if vm.Br(_uw(al)):bo.append((al,c1,c4,c00,c01,w0,w1,w5,w8,w13,s_b))
   if not bo:continue
   for wi in rg(4):
    if not((nib>>wi)&1):continue
    pc=PCS[v*4+wi];pb=[]
    def _fl(s2):
     nh=len(s2)
     if nh<40:
      for ka in _sw7_resid(vm,Q,K0,K1,K2,q1t,q4t,pc,s2):ak.append((v*4+wi,ka))
     else:
      Pe5=W4(vm,s2)
      if Qp[0]is None:Qp[0]=(splat_bits32(vm,K0),splat_bits32(vm,Kw1e),splat_bits32(vm,q1t),splat_bits32(vm,q4t),splat_bits32(vm,Q[4]))
      Wk=W3(vm,Qp[0]+(splat_bits32(vm,vm.A(vm.A(pc[7],K1),1),30),),pc,Pe5);vm.ops+=392
      ap=ak.append
      for ih in rg(nh):
       r,c=ih&15,ih>>4;w0k,w1k=Wk[r],Wk[r+16]
       ap((v*4+wi,vm.R(w0k,224)if c==7 else(vm.B(vm.R(w0k,c<<5),0x3FFFFFF)if c else vm.B(w0k,0x3FFFFFF))))
       ap((v*4+wi,vm.R(w1k,224)if c==7 else(vm.B(vm.R(w1k,c<<5),0x3FFFFFF)if c else vm.B(w1k,0x3FFFFFF))))
    for al,c1,c4,c00,c01,w0,w1,w5,w8,w13,s_b in bo:
     for k in rg(17,22):
      em=(E5_FIX>>k)&1
      al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bst(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,C1 if em else C0,em,pc,ef)
      if not vm.Br(_uw(al)):break
     if not _uw(al):continue
     sK=[(22,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,[])];c31=[]
     while sK:
      k,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,eh=sK.pop()
      while k<30:
       if(F7_MASK>>k)&1:
        em=(E5_FIX>>k)&1;al,c1,c4,c00,c01,w0,w1,w5,w8,w13=_bst(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,C1 if em else C0,em,pc,ef)
        if not vm.Br(_uw(al)):break
        k+=1
       else:
        z0,z1=_bsp(vm,al,c1,c4,c00,c01,w0,w1,w5,w8,w13,k,pc,ef)
        a0u,a1u=_uw(z0[0]),_uw(z1[0]);o0,o1=vm.Br(a0u),vm.Br(a1u)
        if not o0 and not o1:al=0;break
        elif o0 and not o1:al,c1,c4,c00,c01,w0,w1,w5,w8,w13=z0;eh=eh+[(k,0)];k+=1
        elif o1 and not o0:al,c1,c4,c00,c01,w0,w1,w5,w8,w13=z1;eh=eh+[(k,M256)];k+=1
        elif not vm.Br(vm.B(a0u,a1u)):
         m1=a1u;nm1=vm.N(m1);al=vm.O(a0u,m1)
         c1,c4,c00,c01,w0,w1,w5,w8,w13=[fv.O(fv.B(a,nm1),fv.B(b,m1))for a,b in zip(z0[1:],z1[1:])]
         eh=eh+[(k,m1)];k+=1
        else:
         vm.ops+=18;sK.append((k+1,)+z1+(eh+[(k,M256)],))
         al,c1,c4,c00,c01,w0,w1,w5,w8,w13=z0;eh=eh+[(k,0)];k+=1
      if k==30 and _uw(al):c31.append((_uw(al),eh))
     if not c31:continue
     ns2=len(s_b)
     for aF,eh in c31:
      aG=0;vh=[]
      for kk,pl in eh:
       pp=_CP[kk]
       if pl==M256:aG|=(1<<pp)
       elif pl!=0:vh.append((pp,pl))
      for qi in rg((ns2+3)>>2):
       q64=vm.B(vm.R(aF,qi*64),M4)if qi else vm.B(aF,M4)
       if not vm.Br(q64):continue
       for ss in rg(4):
        si=qi*4+ss
        if si>=ns2:break
        ao=vm.B(vm.R(q64,ss<<4),0xFFFF)if ss else vm.B(q64,0xFFFF)
        if not vm.Br(ao):continue
        sb=vm.O(s_b[si],aG)if aG else s_b[si];bl=si<<4
        for b4 in Z2(vm,ao):
         p18=vm.O(sb,vm.L(b4,9))
         if vh:
          ln=bl+b4
          for pp,pl in vh:p18=vm.O(p18,vm.L(vm.B(vm.R(pl,ln),1),pp))
         pb.append(p18)
      if len(pb)>mxp:mxp=len(pb)
      vm.ops+=2
      while len(pb)>=128:vm.ops+=2;_fl(pb[:128]);pb=pb[128:]
    if pb:_fl(pb)
  tot_s+=len(ak)
  if blk<4:
   rk=[(ix,W5(X7(Q,e5,pc[0],pc[1],pc[2])))for ix,pc in en(PCS)for e5,_ in X8(h0,pc)]
   if sorted(ak)!=sorted(rk):mism+=1
 assert mxp<=383
 return mism,tot_s,round(vm.ops/max(1,tot_s),3)
def verify_rf1_256k(rng):
 vm=WordRAM256();RNK,CLD=262144,294912;pl={}
 for i,u in en(rng.aI(5000)):
  k23=u&0x7FFFFF;h=k23&0x1FFFFF
  ka=(k23>>21)|(((k23>>8)&0x1FFF)<<5)|((k23&255)<<18)
  if h not in pl:pl[h]=(k23>>21,i%14336,ka)
 sh=sorted(pl.keys());wbs=[0]*8192
 for h in sh:wbs[h>>8]|=(1<<(h&255))
 for wi,wv in en(wbs):
  if wv:vm.mem[wi<<5]=wv
 cum=0;rnk=[0]*8192
 for wi in rg(8192):rnk[wi]=cum;cum+=wbs[wi].bit_count()
 for i in rg(0,8192,8):vm.mem[RNK+((i>>3)<<5)]=sum(rnk[i+j]<<(32*j)for j in rg(8))
 for ix,h in en(sh):
  rem,gid,_=pl[h];ad=CLD+((ix>>4)<<5);vm.mem[ad]=vm.mem.get(ad,0)|(((gid<<2)|rem)<<((ix&15)<<4))
 def probe(ka):
  ad=vm.B(ka,0x3FFE0);w=vm.Ld(ad);m1=vm.L(1,vm.R(ka,18))
  if not vm.Br(vm.B(w,m1)):return -1
  x=vm.B(w,vm.S(m1,1));x=vm.S(x,vm.B(vm.R(x,1),M55))
  x=vm.A(vm.B(x,M33),vm.B(vm.R(x,2),M33));x=vm.B(vm.A(x,vm.R(x,4)),M0F)
  for shn in(8,16,32,64,128):x=vm.A(x,vm.R(x,shn))
  rw=vm.Ld(vm.A(RNK,vm.B(vm.R(ad,3),0x7FE0)));ix=vm.A(vm.R(rw,vm.B(ad,0xE0)),vm.B(x,0xFF));cw=vm.Ld(vm.A(CLD,vm.B(vm.L(ix,1),0x7FFE0)))
  er=vm.R(cw,vm.L(vm.B(ix,15),4))
  if vm.Br(vm.B(vm.X(er,ka),3)):return -1
  return vm.B(vm.R(er,2),0x3FFF)
 mism=0;ms,fs,os_=set(),set(),set()
 for h,(rem,gid,ka)in list(pl.items())[:400]:
  o0=vm.ops;g=probe(ka);os_.add(vm.ops-o0)
  if g!=gid:mism+=1
 for u in rng.aI(800):
  k23=u&0x7FFFFF;h=k23&0x1FFFFF;ka=(k23>>21)|(((k23>>8)&0x1FFF)<<5)|((k23&255)<<18);o0=vm.ops;g=probe(ka);d=vm.ops-o0
  if h not in pl:
   if g!=-1:mism+=1
   ms.add(d)
  elif pl[h][0]==(k23>>21):
   if g!=pl[h][1]:mism+=1
   os_.add(d)
  else:
   if g!=-1:mism+=1
   fs.add(d)
 return mism,max(ms),max(fs,default=0),max(os_)
HI_M=tuple(sum((1<<32)<<(36*i)for i in rg(n))for n in rg(8))
def _vpr():
 vm=WordRAM256();RB=964608;wo=ro=RB;pw=c=st=ld=0;ho=[]
 for x in rg(400):
  pw=vm.O(pw,vm.L(x,c<<5))if c else x;c+=1
  if c==8:o0=vm.ops;vm.St(wo,pw);wo=vm.O(RB,vm.B(vm.A(wo,32),2016));st+=vm.ops-o0;pw=c=0
  if x%128==127:
   o0=vm.ops;W=[vm.Ld(ro)]+[vm.Ld(vm.A(ro,32*r))for r in rg(1,16)];ro=vm.O(RB,vm.B(vm.A(ro,512),1536));ld+=vm.ops-o0
   for r in rg(16):
    for k in rg(8):ho.append((W[r]>>(32*k))&M32)
 assert st==200 and ld==102 and ho==list(rg(384))
def verify_cs_cube_exact(rng):
 vm=WordRAM256();A,S,B,O,X,L,R,Br,Ld=vm.A,vm.S,vm.B,vm.O,vm.X,vm.L,vm.R,vm.Br,vm.Ld
 qa3=M7(CORE_A[10]);qe3=M7(CORE_E[6]);d3b=M7(((CORE_EP[6]-CORE_E[6])&M32)+(6<<32))
 qn2=M7((-CORE_A[9])&M32);q2k=M7(0x21000);SAD=M7(A_DIFF);S4=M7(4);qD6=M7(DE16_DOM)
 c4e=(CORE_A[7]-S0(CORE_A[10])-maj(CORE_A[10],CORE_A[9],CORE_A[8]))&M32
 Cw4=(c4e-(CORE_A[7]+CORE_E[3]+S1(CORE_E[6])+ch(CORE_E[6],CORE_E[5],CORE_E[4])+K8[14]))&M32
 Cp6=(CORE_A[9]+CORE_E[5]+K8[16])&M32
 CAD=CORE_A[10]&CORE_A[9];CXR=CORE_A[10]^CORE_A[9];C8M=(CORE_A[8]-CAD)&M32;Sc4=M7(c4e)
 PL=M7((1<<10)|(1<<11)|(1<<20));PH=M7((1<<10)|(1<<11)|(1<<20)|(1<<31))
 PLH=PL|H6;C8H=(1<<31)|(1<<32);ID7=M7(7);E7M=M7(8);C95=sum(COFFS[9+j]<<(36*j)for j in rg(7));I95=sum((9+j)<<(36*j)for j in rg(7));HI7=M7(1<<32);q21=M7(0x21200)
 for b in rg(256):
  cs=list(rg(7))if b==255 else[i for i in rg(8)if(b>>i)&1];k=8 if b==255 else len(cs);w=(k<<249)|((9*k)<<3)
  for j,c in en(cs):w|=(COFFS[8+c]|(1<<32)|c)<<(36*j)
  vm.mem[1017024+(b<<5)]=w
 def wP(v):u=O(v,L(v,36));u=O(u,L(u,72));return O(u,L(u,144))
 def ss0(x):x6=O(x,L(x,32));return X(X(R(x6,2),R(x6,13)),R(x6,22))
 def sg1(x):xm=B(x,M32);x6=O(xm,L(xm,32));return X(X(R(x6,17),R(x6,19)),R(xm,10))
 def cs_cube(gid,cx):
  d4=Ld(A(774144,B(L(gid,3),0x1FFE0)));ab=R(d4,L(B(gid,3),6));z4=B(ab,M32);base=B(R(ab,32),M32)
  d5=Ld(A(888832,B(L(gid,1),0x7FE0)));vmk=B(R(d5,L(B(gid,15),4)),0xFFFF)
  l8=B(vmk,0xFF);h8=R(vmk,8);w0=Ld(A(1017024,L(l8,5)));w1=Ld(A(1017024,L(h8,5)))
  sw4=sg1(A(z4,Cw4));c5e=B(S(S(C8M,ss0(z4)),B(z4,CXR)),M32);kp6=B(A(A(Cp6,sw4),cx),M32)
  qa4,Sc5,Sk6,Sb=wP(z4),wP(c5e),wP(kp6),wP(base)
  qe4=B(A(qa4,Sc4),LANE32_M);p4p=X(qe4,q2k);X4=X(qe4,qe3);Snm=A(qn2,B(qa4,qa3));Y4=X(qa4,qa3)
  hits=[]
  def aO(Sc,hm,ws,md,sh=0):
   qa5=O(Sb,Sc);q5p=A(qa5,SAD);qe5=A(qa5,Sc5)
   qe6=A(Sk6,A(_wS1(vm,qe5),X(qe3,B(qe5,X4))));qa6=A(qe6,A(Snm,A(_wS0(vm,qa5),B(qa5,Y4))))
   p6p=A(qe6,qD6);q6p=A(qa6,S4);d15=X(qe5,qe4)
   ps2=A(A(d3b,A(_wS1(vm,p6p),X(p4p,B(p6p,X(d15,q21))))),A(_wS0(vm,q6p),_wM(vm,q6p,q5p,qa4)))
   ng2=A(A(_wS1(vm,qe6),X(qe4,B(qe6,d15))),A(_wS0(vm,qa6),_wM(vm,qa6,qa5,qa4)))
   d=S(ps2,ng2);z=B(X(d,S(d,O6)),hm)
   if Br(z):
    if md==0:ib=B(ws,ID7)
    elif md==1:ib=O(7,L(O(B(ws,ID7),E7M),36))
    elif md==2:ib=O(B(ws,ID7),L(8,sh))
    elif md==3:ib=I95
    elif md==4:ib=O(B(ws,ID7),E7M)
    else:u0_,u1_=ws;ib=O(B(u0_,ID7),L(O(B(u1_,ID7),E7M),sh))
    t=R(z,32);t=O(t,R(t,35));t=O(t,R(t,70));m=B(O(t,R(t,140)),127)
    while Br(m):ln=B(R(CTZ6_REG,L(B(m,63),2)),7);hits.append(B(R(ib,A(L(ln,5),L(ln,2))),15));m=B(m,S(m,1))
  if Br(R(w0,252)):aO(B(w0,PL),B(w0,H6),w0,0);aO(O(COFFS[7],L(B(w1,PH),36)),O(1<<32,L(B(w1,H6),36)),w1,1)
  elif Br(R(w1,252)):sh=B(R(w0,1),0xFC);cb=O(B(w0,PLH),L(C8H,sh));aO(B(cb,PH),B(cb,H6),w0,2,sh);aO(C95,HI7,0,3)
  elif Br(R(A(w0,w1),252)):aO(B(w0,PL),B(w0,H6),w0,0);aO(B(w1,PH),B(w1,H6),w1,4)
  else:sh=B(R(w0,1),0xFC);aO(O(B(w0,PL),L(B(w1,PH),sh)),O(B(w0,H6),L(B(w1,H6),sh)),(w0,w1),5,sh)
  return hits
 at,bt,vm14=_TC;m7=0;cnt=0
 for m in rg(16):
  if(vm14>>m)&1:
   m7|=(1<<m);cnt+=1
   if cnt==7:break
 e4t=(at+c4e)&M32;u4t=e4t^0x21000;s4t=s1((at+Cw4)&M32);o1,o2,ho=set(),set(),set();mism=0
 wx=at|(bt<<32);vm.mem[774144+32]=wx|(wx<<64)|(wx<<128)|(wx<<192)
 vm.mem[888832]=(m7<<(4*16))|(vm14<<(5*16))|(0x7F7F<<(6*16))|(0x3FFF<<(7*16))
 for cx in list(rng.aI(80))+[0xC2F3659D]:
  for g,vv,st in((4,m7,o1),(5,vm14,o2),(6,0x7F7F,o2),(7,0x3FFF,o2)):
   t0=vm.ops;hh=cs_cube(g,cx);dd=vm.ops-t0;(ho if hh else st).add(dd)
   rf=[]
   for m in rg(16):
    if not((vv>>m)&1):continue
    z5=bt|COFFS[m];b5=(z5+A_DIFF)&M32;v5=(z5+CORE_A[8]-S0(at)-maj(at,CORE_A[10],CORE_A[9]))&M32;u5=v5^0x200
    v6=(Cp6+S1(v5)+ch(v5,e4t,CORE_E[6])+s4t+cx)&M32;a6=(v6-CORE_A[9]+S0(z5)+maj(z5,at,CORE_A[10]))&M32
    e16p=(v6+DE16_DOM)&M32;u6=(a6+4)&M32
    t17=(CORE_E[6]+S1(v6)+ch(v6,v5,e4t)+K8[17])&M32;tp7=(CORE_EP[6]+S1(e16p)+ch(e16p,u5,u4t)+K8[17])&M32
    t27=(S0(a6)+maj(a6,z5,at))&M32;t27p=(S0(u6)+maj(u6,b5,at))&M32
    if((tp7+t27p-t17-t27)&M32)==0:rf.append(m)
   if hh!=rf:mism+=1
 _vpr()
 assert ho and max(ho)<=max(o2)+26
 return mism,max(o1),max(o2)
def verify_step18_abort(rng):
 vm=WordRAM256();A,S,B,X,Br=vm.A,vm.S,vm.B,vm.X,vm.Br
 def S0k(x):x6=vm.O(x,vm.L(x,32));return vm.X(vm.X(vm.R(x6,2),vm.R(x6,13)),vm.R(x6,22))
 def S1k(x):x6=vm.O(x,vm.L(x,32));return vm.X(vm.X(vm.R(x6,6),vm.R(x6,11)),vm.R(x6,25))
 def S0a(x):return S0k(vm.B(x,M32))
 def S1a(x):return S1k(vm.B(x,M32))
 def fs0(x):xm=vm.B(x,M32);x6=vm.O(xm,vm.L(xm,32));return vm.X(vm.X(vm.R(x6,7),vm.R(x6,18)),vm.R(xm,3))
 def fs1(x):xm=vm.B(x,M32);x6=vm.O(xm,vm.L(xm,32));return vm.X(vm.X(vm.R(x6,17),vm.R(x6,19)),vm.R(xm,10))
 def cK(x,y,z):return vm.X(z,vm.B(x,vm.X(y,z)))
 def mj(x,y,z):return vm.O(vm.B(x,y),vm.B(z,vm.X(x,y)))
 def ker(Q,e5,pc,z4,z5,aB,v5,a6,v6):
  e6,a2,_,q1c,e4c,c0c=pc[:6];aq=pc[11]
  a1=A(e5,q1c);a0=A(A(S(e4c,cK(CORE_E[0],e6,e5)),c0c),mj(CORE_A[0],a2,a1))
  p01=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p01,X(Q[1],Q[2])))))
  pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p01))));e1=A(D1,Q[2])
  w2=S(S(S(S(S(S(a2,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),K8[2]),S1a(e1)),cK(e1,e0,Q[4]))
  x7q=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq)
  txq=A(A(S1k(v6),X(aB,B(v6,DV))),x7q)
  z7=A(A(txq,A(S0k(a6),B(a6,K1B))),CZ)
  if Br(B(X(mj(z7,a6,z5),mj(z7,A(a6,4),Z5P)),M32)):return False
  e16p=B(A(v6,DE16_DOM),M32)
  u7=A(A(A(S1k(e16p),X(E14P,B(e16p,DKE))),x7q),CU);v7=A(txq,CV)
  de18=B(S(A(A(CD,S1a(u7)),cK(u7,e16p,U5)),A(S1a(v7),cK(v7,v6,v5))),M32)
  return not Br(de18)
 z4,z5=0x678A36D0,0x5E28A3C8;b5=(z5+A_DIFF)&M32;pc=PCS[0]
 aB=(z4+CORE_A[7]-S0(CORE_A[10])-maj(CORE_A[10],CORE_A[9],CORE_A[8]))&M32
 v5=(z5+CORE_A[8]-S0(z4)-maj(z4,CORE_A[10],CORE_A[9]))&M32;rej,pas=set(),set();mism=0
 X5=vm.S(vm.S(v5,(CORE_A[8]+CORE_E[4]+K8[15])&M32),vm.A(S1k(aB),cK(aB,CORE_E[6],CORE_E[5])));F1=fs1(X5)
 DV=v5^aB;K1B=z5^z4;K2B=z5&z4;E14P=aB^0x21000;U5=v5^0x200;DKE=U5^E14P;CD=(E14P-aB)&M256;Z5P=(z5+A_DIFF)&M256
 K17=(CORE_E[6]+K8[17])&M32;KP=(CORE_EP[6]+K8[17])&M32;CX=(F1-K8[1])&M256
 CZ=(K17+CX+K2B)&M256;CV=(CORE_A[10]+K17+CX)&M256;CU=(KP+CORE_AP[10]+CX)&M256
 for _ in rg(128):
  Q=rng.aI(8);e5=(rng.u32()&(~F7_MASK&M32))|E5_FIX
  a1=(e5+pc[3])&M32;e4=(pc[4]-ch(CORE_E[0],pc[0],e5))&M32;a0=(e4+pc[5]+maj(CORE_A[0],pc[1],a1))&M32
  e3=(CORE_A[0]+Q[0]-S0(pc[1])-maj(pc[1],a1,a0))&M32
  w7=(CORE_E[0]-CORE_A[0]-e3-S1(pc[0])-ch(pc[0],e5,e4)-K8[7])&M32
  m1,mp=recon_m1_pair(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],z4,z5)
  _,_,aa,ea=_shc(Q,m1,R8);_,_,ab,eb=_shc(Q,mp,R8)
  a6,v6=aa[20],ea[20]
  o0=vm.ops;g=ker(Q,e5,pc,z4,z5,aB,v5,a6,v6);d=vm.ops-o0
  rm=(maj(aa[21],a6,z5)==maj(aa[21],(a6+4)&M32,b5));(pas if rm else rej).add(d)
  rd=(((aB^0x21000)-aB+S1(eb[21])-S1(ea[21])+ch(eb[21],(v6+DE16_DOM)&M32,v5^0x200)-ch(ea[21],v6,v5))&M32)==0
  if g!=(rm and rd):mism+=1
 return mism,max(rej),max(pas)
def compute_exact_ledger():
 T32=Dc(1<<32);Cr=Dc(_CF);LN2=Dc(2).ln()
 SQ=Dc("2427.4970");q19=Dc("0.015594");qt=Dc("2.68622e-11");mu=Dc("0.49564");ws=Dc("1.0004")
 psol=(SQ/T32)*q19*qt;Nsol=mu/psol
 ops=Dc("45.838541")+Dc("0.75")+(Dc(6)+Dc("0.114382")*Dc(42))+Dc("0.028635")*Dc("373.0")+Dc("0.006399")*Dc("194.0")+Dc("0.015")+Dc("0.375")
 ptc=Dc(2)**Dc(_PD)
 def sc(os_=ops,pm=Dc(1),po=None):
  pt=(Dc(2)**Dc(po))if po is not None else ptc
  return float(((Nsol/pm)*os_*ws/Cr+pt).ln()/LN2)
 pr=((Nsol*ops*ws/Cr+ptc).ln()/LN2)
 prim=float(((pr*Dc(100000)).to_integral_value(rounding="ROUND_CEILING"))/Dc(100000))
 h6tc=(Dc(52300)*Dc(3600)*Dc("2.8e9")*Dc(8))/Cr
 ppt=(Dc("2446.8465")/T32)*Dc("0.015662")*Dc("2.797874e-11")
 pt_est=float(((Dc("0.4945")/ppt)*Dc("69.30")/Cr+h6tc).ln()/LN2)
 Mb=float(Nsol)/209.33;hw=2.0*Mb*((0.0004*209.33*float(ops))/500000.0)**2;hy=2.0*Mb*((0.0003*209.33)/4095.0)**2
 return {
  "peak_ram_bytes":PB,"memory_log2_bytes":19.9958,"preprocessing_log2":float(_PD),
  "ops_per_sol":float(ops),"primary_time_log2":prim,"primary_scalar_score":prim,
  "sens_point_est":round(pt_est,5),"sens_2x_hot_np":round(sc(ops+Dc("45.838541")),5),
  "sens_scalar_nobitslice":round(sc(ops+Dc("116.0")),5),"sens_adverse_h3_m0p5b":round(sc(ops,Dc(2)**Dc("-0.5")),5),
  "sens_adverse_h3_m1p0b":round(sc(ops,Dc("0.5")),5),"sens_pre_58p17":round(sc(ops,Dc(1),"58.17"),5),
  "sens_zero_enrichment":round(sc(ops,Dc("1488")/SQ),5),
  "h_work_exp_log10":round(math.log10(hw),3),"h_yield_exp_log10":round(math.log10(hy),3),
  "p_succ_bonferroni_lb":round(float(Dc(1)-(-(mu*Dc("0.9976")*Dc("0.9997"))).exp()),6),
 }
def _derive_core_constants_ok():
 ae=tuple((CORE_E[r-7]-CORE_A[r-7]-CORE_E[r-11]-S1(CORE_E[r-8])-ch(CORE_E[r-8],CORE_E[r-9],CORE_E[r-10])-K8[r])&M32 for r in(11,12,13))
 if ae!=(0x747559FC,0x990A7AF6,0x9DD8E59F):return 0
 tr23=(_ND-_WD)&M32
 if not all(((s0((w-4)&M32)-s0(w))&M32)==tr23 for w in W8_T5):return 0
 dch8=((CORE_EP[1]-CORE_E[1])-(CORE_AP[1]-CORE_A[1])-(S1(CORE_EP[0])-S1(CORE_E[0]))+4)&M32
 dp=[set()for _ in rg(33)];dp[32]={0,1}
 for i in rg(31,-1,-1):
  x=(CORE_E[0]>>i)&1;xp=(CORE_EP[0]>>i)&1;y=(0x19CCDF02>>i)&1;ti=(dch8>>i)&1
  for c in(0,1):
   for z in(0,1):
    s=(y if x else z)+ti+c
    if(s&1)==(y if xp else z)and(s>>1)in dp[i+1]:dp[i].add(c)
 m0=m1=0;rc={0}
 for i in rg(32):
  x=(CORE_E[0]>>i)&1;xp=(CORE_EP[0]>>i)&1;y=(0x19CCDF02>>i)&1;ti=(dch8>>i)&1;o0=o1=False;nr=set()
  for c in rc:
   for z in(0,1):
    s=(y if x else z)+ti+c
    if(s&1)==(y if xp else z)and(s>>1)in dp[i+1]:nr.add(s>>1);o0=o0 or(z==0);o1=o1 or(z==1)
  if not o1:m0|=1<<i
  if not o0:m1|=1<<i
  rc=nr
 if(m0|m1)!=F7_MASK or m1!=E5_FIX:return 0
 for v in rg(32):
  ti,hi,j=(v>>4)&1,(v>>3)&1,v&7
  e6=(0x19CCDF02+j+(hi<<31)+(ti<<13))&M32;a2=(0xC2745B13+j+(hi<<31)+(ti<<13))&M32;aq=(0x8E7ED88F-j+(hi<<31)-(ti<<13))&M32
  if((e6-a2)&M32)!=((0x19CCDF02-0xC2745B13)&M32) or((s0(aq)-s0((aq+DD)&M32))&M32)!=(TAU_T2 if ti else TAU_T1):return 0
 rng=_SM("v7der",1)
 for r in rng.u32s(32):
  w=(r&~V7_MASK&M32)|V7_VAL
  if(((w>>20)^(w>>5))&1)!=1:w^=1<<5
  if(((w>>23)^(w>>8))&1)!=0:w^=1<<8
  if(((w>>24)^(w>>13))&1)!=0:w^=1<<13
  if((s0((w+_WD)&M32)-s0(w))&M32)!=((-4)&M32):return 0
 return 1
def build_rf1_table(cubes,ns=16,nlc=239616):
 ai,aC,z2,z3=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];aN,aK,an,aH=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 c4e=(ai-S0(z3)-maj(z3,z2,aC))&M32;recs=[];cp=[]
 for gid,(z4,base,vm)in en(cubes):
  aB=(z4+c4e)&M32;e14p=aB^0x21000;aj=(aB-ai-aN-S1(aH)-ch(aH,an,aK)-K8[14])&M32;sw4=s1(aj);t215=(S0(z4)+maj(z4,z3,z2))&M32
  cmap={};cs=[]
  for m in rg(16):
   if not((vm>>m)&1):continue
   z5=base|COFFS[m];v5=(z5+aC-t215)&M32;px=(z2+an+S1(v5)+ch(v5,aB,aH)+K8[16]+sw4)&M32;qx=(px-z2+S0(z5)+maj(z5,z4,z3))&M32
   cs.append((z5,(z5+A_DIFF)&M32,v5,v5^0x200,px,qx))
   bc,_=Q0(z4,z5)
   for cx,st in bc.items():
    cnt=Q2(st,ns)
    if cnt:k=gk(cx);cmap[k]=cmap.get(k,0)+cnt
  cp.append((z4,aB,e14p,cs))
  for k,sc in cmap.items():recs.append((sc,gid,k))
 recs.sort(key=lambda x:(-x[0],x[1],x[2]));tab={}
 for sc,gid,k in recs:
  if len(tab)>=nlc:break
  h=(k^(k>>21))&0x1FFFFF
  if h not in tab:tab[h]=(gid<<2)|(k>>21)
 return tab,cp
def run_online_collision_attack(tab,cp,bls,rounds=R8,icv=False):
 z3,ap13,aH,ep13=CORE_A[10],CORE_AP[10],CORE_E[6],CORE_EP[6]
 for blk in bls:
  Q=blk if icv else _shc(FIPS_IV,blk,rounds)[0]
  for pc in PCS:
   for e5,w7 in X8(Q[0],pc):
    cx=X7(Q,e5,pc[0],pc[1],pc[2]);k=W5(cx);h=(((k>>5)&0x1FFF)<<8)|(k>>18)
    ent=tab.get(h)
    if ent is None or(ent&3)!=(k&3):continue
    z4,aB,e14p,cs=cp[ent>>2]
    for z5,b5,v5,u5,px,qx in cs:
     v6=(px+cx)&M32;a6=(qx+cx)&M32;e16p=(v6+DE16_DOM)&M32;u6=(a6+4)&M32
     t17=(aH+S1(v6)+ch(v6,v5,aB)+K8[17])&M32;tp7=(ep13+S1(e16p)+ch(e16p,u5,e14p)+K8[17])&M32
     t27=(S0(a6)+maj(a6,z5,z4))&M32;t27p=(S0(u6)+maj(u6,b5,z4))&M32
     if((tp7+t27p-t17-t27)&M32)!=0:continue
     m1,mp=recon_m1_pair(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],z4,z5)
     x7=(s1(m1[15])+m1[10]+s0(m1[2])+m1[1])&M32
     z7=(t17+x7+t27)&M32;v7=(z3+t17+x7)&M32;u7=(ap13+tp7+x7)&M32
     if maj(z7,a6,z5)!=maj(z7,u6,b5):continue
     if(((e14p-aB)+S1(u7)-S1(v7)+ch(u7,e16p,u5)-ch(v7,v6,v5))&M32)!=0:continue
     h1,_,_,_=_shc(Q,m1,rounds);h2,_,_,_=_shc(Q,mp,rounds)
     if h1==h2 and m1!=mp:
      if icv:
       if ar(aJ(m1),rounds,Q)==ar(aJ(mp),rounds,Q):return(Q,m1,mp)
      else:
       if vt(blk,m1,mp,rounds)[0]:return(blk,m1,mp)
 return None
def verify_stage0_stage2():
 cdr=_derive_core_constants_ok()
 vm=WordRAM256();sr=0x517CC1B727220A95;xm=0
 for _ in rg(64):
  rf=sr;rf^=(rf<<13)&M4;rf^=rf>>7;rf^=(rf<<17)&M4
  t=vm.X(sr,vm.B(vm.L(sr,13),M4));t=vm.X(t,vm.R(t,7));sr=vm.X(t,vm.B(vm.L(t,17),M4))
  if sr!=rf:xm+=1
 vr=WordRAM256();off=0;rok=1
 for _,sz in RAM_REGIONS:
  if(sz&31)!=0:rok=0
  vr.store256_checked(off,0xA5A5);vr.store256_checked(off+sz-32,0x5A5A)
  if vr.load256_checked(off)!=0xA5A5 or vr.load256_checked(off+sz-32)!=0x5A5A:rok=0
  off+=sz
 if off!=PB:rok=0
 gzb=GP[1]&~(sum(1<<b for b in CBITS));gz_m=sum(((GP[1]>>b)&1)<<i for i,b in en(CBITS))
 tab,cp=build_rf1_table([(GP[0],gzb,1<<gz_m)],ns=16)
 res=run_online_collision_attack(tab,cp,[GZ_M0] if R8==38 else[_GH],R8,icv=(R8!=38))
 e2e_ok=int(res is not None and res[1]==GZ_M1 and res[2]==G1P)
 return {
  "core_derivation_ok":cdr,"e2e_online_loop_ok":e2e_ok,"mini_rf1_clusters":len(tab),
  "regions_count":len(RAM_REGIONS),"regions_disjoint_ram_ok":rok,
  "peak_ram_bytes":PB,"ram_slack_bytes":PB-off,
  "stage0_static_peak_bytes":524288,"stage2_cube_scratch_bytes":16384,"overlay_bytes":15360,
  "stage2_max_load_factor":round(1381/2048.0,4),"stage2_xorshift_mism":xm,"stage2_xorshift_ops":vm.ops//64,
  "stage12_comp_log2_ub":round(math.log2((1<<44)/float(_CF)),4),
  "h6_stage0_comp_log2":round(math.log2(52300*3600*2.8e9*8/float(_CF)),5),
  "pre_total_allowance_log2":float(_PD),
 }
S1R=[0]*32
for _j in rg(32):
 _col=S1(1<<_j)
 for _b in rg(32):
  if(_col>>_b)&1:S1R[_b]|=1<<_j
def Q9(de,mx):
 out=[]
 def rec(bit,cin,dx,fm,fv,u):
  if bit==32:out.append((dx,fm,fv));return
  di=(de>>bit)&1;ndx=dx|((di^cin)<<bit)
  if di==cin:rec(bit+1,di,ndx,fm,fv,u)
  else:
   pc=(de>>(bit+1))&1 if bit<31 else 0;rec(bit+1,pc,ndx,fm|(1<<bit),fv|(pc<<bit),u)
   if u<mx:rec(bit+1,1-pc,ndx,fm|(1<<bit),fv|((1-pc)<<bit),u+1)
 rec(0,0,0,0,0,0);return out
def Q5(eqs):
 pm=[0]*32;pr=[0]*32;hp=[False]*32
 for m,r in eqs:
  while m:
   lb=(m&-m).bit_length()-1
   if hp[lb]:m^=pm[lb];r^=pr[lb]
   else:pm[lb]=m;pr[lb]=r;hp[lb]=True;break
  if m==0 and r!=0:return None
 for p in rg(31,-1,-1):
  if not hp[p]:continue
  for q in rg(p):
   if hp[q] and(pm[q]>>p)&1:pm[q]^=pm[p];pr[q]^=pr[p]
 x0=sum((1<<p)for p in rg(32)if hp[p] and pr[p])
 return x0,[(1<<f)|sum((1<<p)for p in rg(32)if hp[p] and(pm[p]>>f)&1)for f in rg(32)if not hp[f]]
DX16=Q9(DE16_DOM,1);DX17=Q9(DE17_DOM,0)
def Q0(z4,z5):
 ai,aC,z2,z3=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];aN,aK,an,aH=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 aB=(z4+ai-S0(z3)-maj(z3,z2,aC))&M32;e14p=aB^0x21000
 aj=(aB-ai-aN-S1(aH)-ch(aH,an,aK)-K8[14])&M32
 v5=(z5+aC-S0(z4)-maj(z4,z3,z2))&M32;u5=v5^0x200;b5=(z5+A_DIFF)&M32
 px=(z2+an+S1(v5)+ch(v5,aB,aH)+K8[16]+s1(aj))&M32;qx=(px-z2+S0(z5)+maj(z5,z4,z3))&M32
 p16p=(CORE_AP[9]+CORE_EP[5]+S1(u5)+ch(u5,e14p,CORE_EP[6])+K8[16]+s1(aj))&M32
 q16p=(p16p-CORE_AP[9]+S0(b5)+maj(b5,z4,CORE_AP[10]))&M32
 vm_ok=(((p16p-px)&M32)==DE16_DOM and((q16p-qx)&M32)==4)
 qmp=(qx-px)&M32;da13=(CORE_AP[10]-z3)&M32;de13=(CORE_EP[6]-aH)&M32;b27=(v5>>27)&1;out={}
 for dx,fm,fv in DX16:
  if(fm&(1<<27))and((fv>>27)&1)!=b27:continue
  yx=S1(dx);cK=0x21200&~fm&M32;fb=[b for b in rg(32) if(cK>>b)&1];fmf=fm|(1<<27)|cK
  for ci in rg(1<<len(fb)):
   xr=fv|(b27<<27)
   for k,b in en(fb):
    if(ci>>k)&1:xr|=1<<b
   dch=(ch(xr^dx,u5,e14p)-ch(xr,v5,aB))&M32;diff=(yx-((DE17_DOM-da13-de13-dch)&M32))&M32
   if diff&1:continue
   v0=diff>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&M32:continue
    eqs=[(1<<b,(xr>>b)&1)for b in rg(32) if(fmf>>b)&1]+[(S1R[b],(v>>b)&1)for b in rg(32) if(yx>>b)&1]
    sol=Q5(eqs)
    if sol is None or len(sol[1])>18:continue
    x0,bs=sol;x=x0
    for g in rg(1<<len(bs)):
     if g:x^=bs[(g&-g).bit_length()-1]
     a6=(x+qmp)&M32;u6=(a6+4)&M32
     if((da13-(S0(u6)-S0(a6)+maj(u6,b5,z4)-maj(a6,z5,z4)))&M32)==DE17_DOM:
      xp=(x+DE16_DOM)&M32
      if((da13+de13+S1(xp)-S1(x)+ch(xp,u5,e14p)-ch(x,v5,aB))&M32)==DE17_DOM:
       cx=(x-px)&M32
       if cx not in out:
        ce17=(z3+aH+S1(x)+ch(x,v5,aB)+K8[17])&M32;ca17=(ce17-z3+S0(a6)+maj(a6,z5,z4))&M32
        out[cx]=(z5,b5,a6,u6,v5,u5,x,xp,(ce17-ca17)&M32,(ca17-ce17)&M32)
 return out,vm_ok
def Q2(st,NS):
 z5,b5,a6,u6,v5,u5,v6,e16p,_,cd=st
 if(~(u6^b5)&~(a6^z5)&M32)&(u6^a6):return 0
 chd=(v6^e16p)|(v5^u5);mf=mv=0
 for b in rg(32):
  x,y,xp,yp=(a6>>b)&1,(z5>>b)&1,(u6>>b)&1,(b5>>b)&1
  if xp!=yp and x==y:mf|=1<<b;mv|=x<<b
  elif xp==yp and x!=y:mf|=1<<b;mv|=xp<<b
 tot=0
 for dx,fm,fv in DX17:
  yx=S1(dx);cK=chd&~fm&M32;fb=[b for b in rg(32) if(cK>>b)&1]
  if len(fb)>7:continue
  fmf=fm|cK
  for ci in rg(1<<len(fb)):
   xr=fv
   for k,b in en(fb):
    if(ci>>k)&1:xr|=1<<b
   rn=(-(DE14+(ch(xr^dx,e16p,u5)-ch(xr,v6,v5))))&M32;diff=(yx-rn)&M32
   if diff&1:continue
   v0=diff>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&M32:continue
    eqs=[(1<<b,(xr>>b)&1)for b in rg(32) if(fmf>>b)&1]+[(S1R[b],(v>>b)&1)for b in rg(32) if(yx>>b)&1]
    sol=Q5(eqs)
    if sol is None:continue
    x0,bs=sol;nb=len(bs);sr=(0x517CC1B727220A95^x0^((cd<<13)&M4))&M4
    if sr==0:sr=1
    hits=0
    for _ in rg(NS):
     sr^=(sr<<13)&M4;sr^=sr>>7;sr^=(sr<<17)&M4;r=sr>>32;v7=x0;mk=r&((1<<nb)-1)
     while mk:k=(mk&-mk).bit_length()-1;mk&=mk-1;v7^=bs[k]
     if((v7+cd)&M32&mf)==mv:hits+=1
    tot+=(hits<<nb)//NS
 return tot
def Q3(st,rng,n):
 z5,b5,a6,u6,v5,u5,v6,e16p,dce,_=st;dp,du=u6^b5,a6^z5
 if(~dp&~du&(u6^a6))&M32:return 0.0
 mm=dp^du;mv=(dp&~du&a6)|(~dp&du&u6);inv=M32^mm;h=0
 for r in rng.u32s(n):
  v7=(((r&inv)|mv)+dce)&M32;u7=(v7+DE17_DOM)&M32
  if((DE14+S1(u7)-S1(v7)+ch(u7,e16p,u5)-ch(v7,v6,v5))&M32)==0:h+=1
 return(h/n)*(2.0**-bin(mm).count("1"))
def rv(req):
 ei=req["experiment_id"];out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t==0:
   rng=_SR(f"{ei}:t0",seed)
   if R8==38:
    gz_ok,cv1,gh,gp,(w1,a1,e1,w2,a2,e2)=vt(GZ_M0,GZ_M1,G1P,38)
    cok=int(gz_ok and cv1==_GH and gh==_GU and gp==_GX and tuple(a1[7:18])==CORE_A and tuple(a2[7:18])==CORE_AP and tuple(e1[11:18])==CORE_E and tuple(e2[11:18])==CORE_EP and[i for i in rg(38)if w1[i]!=w2[i]]==[7,8,10,15,23,24])
   else:
    h1,w1,a1,e1=_shc(_GH,GZ_M1,37);h2,w2,a2,e2=_shc(_GH,G1P,37)
    p1=ar(aJ(GZ_M1),37,_GH);p2=ar(aJ(G1P),37,_GH)
    cok=int(h1==h2 and p1==p2 and tuple(a1[7:18])==CORE_A and tuple(a2[7:18])==CORE_AP and tuple(e1[11:18])==CORE_E and tuple(e2[11:18])==CORE_EP and[i for i in rg(37)if w1[i]!=w2[i]]==[7,8,10,15,23,24] and all(a1[r]==a2[r] and e1[r]==e2[r]for r in rg(28,41)))
   s25=int(vt(_50,_51,_5P,25)[0]);s24=int(vt(_40,_41,_4P,24)[0])
   b0m,b0o,b0ps=verify_bs_block0(rng);hm,_,hps=verify_hot_static_e2e();rfm,rfmi,rff,rfo=verify_rf1_256k(rng)
   csm,cs1,cs2=verify_cs_cube_exact(rng);s18m,_,s18w=verify_step18_abort(rng)
   ok=int(cok and s25 and s24 and b0m==0 and b0o==77927 and hm==0 and rfm==0 and csm==0 and s18m==0 and(hps+b0ps)<45.838541 and rfmi==6 and rff<=46 and rfo<=48 and cs1<=240 and cs2<=373 and s18w<=168)
   out.append(TD(t,{"all_checks_ok":ok,"table5_witness_ok":cok,"std25_and_std24_ok":int(s25 and s24),"bs_block0_mism":b0m,"bs_block0_ops_per_sol":b0ps,"hot_static_mism":hm,"hot_static_ops_per_sol":round(hps+b0ps,3),"rf1_mism":rfm,"rf1_miss_ops":rfmi,"rf1_hit_fail_ops":rff,"rf1_hit_ok_ops":rfo,"cs_cube_mism":csm,"cs_cube_1batch_ops":cs1,"cs_cube_2batch_ops":cs2,"step18_abort_mism":s18m,"step18_worst_ops":s18w}))
  elif t==1:out.append(TD(t,compute_exact_ledger()))
  elif 2<=t<=5:
   rng=_SR(f"{ei}:live:{t}",seed);Q,_,_,_=_shc(FIPS_IV,rng.aI(16),R8)
   sols=[];c16s=set();mm=0;rn=0
   for ix,pc in en(PCS):
    for e5,w7 in X8(Q[0],pc):
     cx=X7(Q,e5,pc[0],pc[1],pc[2]);c16s.add(cx);sols.append(cx)
     if rn<8:
      m1,mp=recon_m1_pair(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],GP[0],GP[1])
      _,_,aa,ea=_shc(Q,m1,R8);_,_,ab,eb=_shc(Q,mp,R8)
      if not(tuple(aa[7:18])==CORE_A and tuple(ab[7:18])==CORE_AP and tuple(ea[11:18])==CORE_E and tuple(eb[11:18])==CORE_EP):mm+=1
      rn+=1
   out.append(TD(t,{"live_sols":len(sols),"live_unique_c16":len(c16s),"e2e_checked":rn,"e2e_mismatches":mm}))
  elif t==6:out.append(TD(t,verify_stage0_stage2()))
  elif 7<=t<=10:
   rng=_SR(f"{ei}:zj:{t}",seed);m0=GZ_M0 if(t==7 and R8==38)else rng.aI(16)
   Q,_,_,_=_shc(FIPS_IV,m0,R8)
   cs=[X7(Q,e5,pc[0],pc[1],pc[2])for pc in PCS for e5,_ in X8(Q[0],pc)]
   u=len(set(cs));out.append(TD(t,{"epoch_l_cnt":1,"epoch_sols":len(cs),"epoch_unique_c16":u,"epoch_extra_same_c16":len(cs)-u,"gz_c16_present":int(0x00B50618 in cs) if(t==7 and R8==38)else 0,"bonferroni_ub_per_sol":0.005}))
  else:out.append(TD(t))
 return out
def ru(req):
 ei=req["experiment_id"];pk=pn=0
 for z4,z5,nl,sc,crc in _CR:
  bc,_=Q0(z4,z5);e=sorted((c,Q2(st,16))for c,st in bc.items());e=[(c,n)for c,n in e if n]
  pn+=len(e);pk+=int(len(e)==nl and sum(n for _,n in e)==sc and zlib.crc32((",".join("%08x:%d"%(c,n)for c,n in e)).encode())==crc)
 af,ag,cv2=_TC;ck2=cvb=cc=0;kf,knf=set(),set()
 for m in rg(16):
  if not((cv2>>m)&1):continue
  cc+=1;bc,vok=Q0(af,ag|COFFS[m])
  if not vok:cvb+=1
  ck2+=len(bc)
  for cx in bc:kf.add(gk(cx));knf.add(W7(cx))
 pairs=[GP]+[(x[0],x[1])for x in _CT];TN=24;rk=[];ur=[];gzc=0
 for pi,(z4,z5)in en(pairs):
  bc,_=Q0(z4,z5);es=[(c,Q2(st,32),st)for c,st in bc.items()];es=[x for x in es if x[1]]
  if pi==0:gzc=int(any(c==0x00B50618 for c,_,_ in es))
  es.sort(key=lambda x:(-x[1],x[0]));rk.extend(x[2]for x in es[:TN]);ur.extend(x[2]for x in es[::max(1,len(es)//TN)][:TN])
 out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=_SM(f"{ei}:ho:{t}",seed);qr=[Q3(s,rng,512)for s in rk];qu=[Q3(s,rng,128)for s in ur]
   mr=sum(qr)/len(qr);mu=sum(qu)/len(qu)
   out.append(TD(t,{"cpp_parity_pairs_ok":pk,"cpp_parity_entries":pn,"gz_c16_recovered":gzc,"cube1_valid_corners":cc,"cube1_vmask_bad":cvb,"cube1_kpi_entries":ck2,"cube1_gf2k23_clusters":len(kf),"cube1_nofold_clusters":len(knf),"cube1_fold_saved":len(knf)-len(kf),"cube1_collapse_ratio":round(ck2/len(kf),2),"ranked_entries_audited":len(rk),"heldout_draws_per_trial":512*len(rk)+128*len(ur),"heldout_q18_ranked_e6":round(mr*1e6,3),"heldout_q18_unranked_e6":round(mu*1e6,3),"ranked_over_unranked":round(mr/mu,3)if mu>0 else 0.0}))
  else:out.append(TD(t))
 return out
def Q6():
 M=[0]*32;I=[1<<j for j in rg(32)]
 for j in rg(32):
  col=s0(1<<j)
  for r in rg(32):
   if(col>>r)&1:M[r]|=1<<j
 for c in rg(32):
  p=c
  while p<32 and not((M[p]>>c)&1):p+=1
  M[c],M[p]=M[p],M[c];I[c],I[p]=I[p],I[c]
  for r in rg(32):
   if r!=c and((M[r]>>c)&1):M[r]^=M[c];I[r]^=I[c]
 return tuple(I)
_SI=Q6()
def Z0(y):
 x=0
 for r in rg(32):
  if((_SI[r]&y).bit_count()&1):x|=1<<r
 return x
def invert_Q_from_W3456(e5,w7,e6,a2,w8,aq,z4,z5,cx,x7,w1,w3,w4,w5,w6):
 a1=(e5+S0(CORE_A[1])+maj(CORE_A[1],CORE_A[0],a2)-CORE_A[2])&M32
 e4=(CORE_E[1]-CORE_A[1]-S1(CORE_E[0])-K8[8]-w8-ch(CORE_E[0],e6,e5))&M32
 a0=(e4+S0(CORE_A[0])-CORE_A[1]+maj(CORE_A[0],a2,a1))&M32
 th=(CORE_E[0]-2*CORE_A[0]-S1(e6)-K8[7]+S0(a2)+maj(a2,a1,a0)-ch(e6,e5,e4))&M32
 q0=(th-w7)&M32;e7b=(CORE_A[0]+q0-S0(a2)-maj(a2,a1,a0))&M32
 e6b=(e6-a2-S1(e5)-ch(e5,e4,e7b)-K8[6]-w6)&M32;q1=(e6b-a2+S0(a1)+maj(a1,a0,q0))&M32
 e5b=(e5-a1-S1(e4)-ch(e4,e7b,e6b)-K8[5]-w5)&M32;q2=(e5b-a1+S0(a0)+maj(a0,q0,q1))&M32
 e4b=(e4-a0-S1(e7b)-ch(e7b,e6b,e5b)-K8[4]-w4)&M32;q3=(e4b-a0+S0(q0)+maj(q0,q1,q2))&M32
 q4=(e7b-q0-S1(e6b)-ch(e6b,e5b,e4b)-K8[3]-w3)&M32
 ai,aC,z2,z3=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];aN,aK,an,aH=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 aB=(z4+ai-S0(z3)-maj(z3,z2,aC))&M32;aj=(aB-ai-aN-S1(aH)-ch(aH,an,aK)-K8[14])&M32
 v5=(z5+aC-S0(z4)-maj(z4,z3,z2))&M32;x5=(v5-aC-aK-S1(aB)-ch(aB,aH,an)-K8[15])&M32
 w9=(CORE_E[2]-CORE_A[2]-S1(CORE_E[1])-ch(CORE_E[1],CORE_E[0],e6)-K8[9]-e5)&M32
 w0=(cx-w9-s0(w1))&M32;w2=Z0((x7-s1(x5)-aq-w1)&M32)
 q5=(e6b-q1-S1(e5b)-ch(e5b,e4b,q4)-K8[2]-w2)&M32
 q6=(e5b-q2-S1(e4b)-ch(e4b,q4,q5)-K8[1]-w1)&M32
 q7=(e4b-q3-S1(q4)-ch(q4,q5,q6)-K8[0]-w0)&M32
 Q=(q0,q1,q2,q3,q4,q5,q6,q7)
 m1=(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,aq,0x747559FC,0x990A7AF6,0x9DD8E59F,aj,x5)
 mp=list(m1);mp[7]=(mp[7]+_WD)&M32;mp[8]=(mp[8]-4)&M32;mp[10]=(mp[10]+DD)&M32;mp[15]=(mp[15]+4)&M32
 return Q,m1,tuple(mp)
def rt(req):
 ei=req["experiment_id"];tr23=(_ND-_WD)&M32
 c8=int(all(((s0((w-4)&M32)-s0(w))&M32)==tr23 for w in W8_T5))
 tok=int(((s0(_T1)-s0((_T1+DD)&M32))&M32)==TAU_T1 and((s0(_T2)-s0((_T2+DD)&M32))&M32)==TAU_T2 and((s1((_Y2+_ND)&M32)-s1(_Y2))&M32)==TAU_T2 and((s1((_Y1+_ND)&M32)-s1(_Y1))&M32)==TAU_T1)
 wh1,_,_,_=_shc(WIT_Q,WIT_M1,R8);wh2,_,_,_=_shc(WIT_Q,WIT_M1P,R8)
 wok=int(wh1==wh2 and WIT_M1!=WIT_M1P and ar(aJ(WIT_M1),R8,WIT_Q)==ar(aJ(WIT_M1P),R8,WIT_Q))
 ai,aC,z2,z3=CORE_A[7],CORE_A[8],CORE_A[9],CORE_A[10];aN,aK,an,aH=CORE_E[3],CORE_E[4],CORE_E[5],CORE_E[6]
 c4e=(ai-S0(z3)-maj(z3,z2,aC))&M32;ts=[]
 for z4,z5,cl in[(GP[0],GP[1],(0x00B50618,))]+list(_CT):
  bc,_=Q0(z4,z5);aB=(z4+c4e)&M32;aj=(aB-ai-aN-S1(aH)-ch(aH,an,aK)-K8[14])&M32
  v5=(z5+aC-S0(z4)-maj(z4,z3,z2))&M32;x5=(v5-aC-aK-S1(aB)-ch(aB,aH,an)-K8[15])&M32
  for cx in cl:
   if cx in bc:ts.append((z4,z5,aB,aj,x5,cx,(s1(aj)+cx)&M32,bc[cx]))
 p25=3293184.0/4294967296.0;p26=637534208.0/4294967296.0;out=[]
 for row in req["trials"]:
  t,seed=row["trial"],row["seed"]
  if t<8:
   rng=_SR(f"{ei}:smc:{t}",seed);dp=[]
   for ie in rg(len(ts)):
    z4,z5,aB,aj,x5,cx,ao,st=ts[(ie+t*7)%len(ts)]
    a5s,b5s,a6s,b6s,ac,u5s,e6s,u6s,dce,_=st;dp0,du0=b6s^b5s,a6s^a5s
    if(~dp0&~du0&(b6s^a6s))&M32:continue
    mm=dp0^du0;mv=(dp0&~du0&a6s)|(~dp0&du0&b6s);inv=M32^mm
    t17=(aH+S1(e6s)+ch(e6s,ac,aB)+K8[17])&M32
    for r in rng.aI(1536):
     z7=(r&inv)|mv;v7=(z7+dce)&M32;u7=(v7+DE17_DOM)&M32
     if((DE14+S1(u7)-S1(v7)+ch(u7,u6s,u5s)-ch(v7,e6s,ac))&M32)==0:
      x7=(v7-z3-t17)&M32;pc=PCS[rng.u32()&127]
      e5=(rng.u32()&~F7_MASK&M32)|E5_FIX;w7=(rng.u32()&~V7_MASK&M32)|V7_VAL
      if(((w7>>20)^(w7>>5))&1)!=1:w7^=1<<5
      if(((w7>>23)^(w7>>8))&1)!=0:w7^=1<<8
      if(((w7>>24)^(w7>>13))&1)!=0:w7^=1<<13
      w9=(pc[7]-e5)&M32;w1=rng.u32();w2=Z0((x7-s1(x5)-pc[11]-w1)&M32)
      dp.append((e5,w7,pc[0],pc[1],pc[2],w9,pc[11],z4,z5,aB,aj,x5,cx,ao,x7,w1,w2,a6s,z7,ac,u5s,e6s,u6s,v7,u7))
      break
    if len(dp)>=16:break
   p0=dp[0];bQ,bm1,bm1p=invert_Q_from_W3456(p0[0],p0[1],p0[2],p0[3],p0[4],p0[6],p0[7],p0[8],p0[12],p0[14],p0[15],0x11111111,0x22222222,0x33333333,0x44444444)
   _,bw,ba,be=_shc(bQ,bm1,20);_,bwp,bap,bep=_shc(bQ,bm1p,20)
   bok=int(bw[16]==p0[13] and bw[17]==p0[14] and bwp[16]==bw[16] and bwp[17]==bw[17] and ba[21]==p0[18] and be[21]==p0[23] and bep[21]==p0[24] and ba[22]==bap[22] and be[22]==bep[22])
   r9,r0t,r1t,r2t=3072,32768,12288,24576;pl=len(dp)
   z9s=[];r19=rng.aI(r9*2)
   for i in rg(r9):
    p=dp[r19[2*i]%pl];w3=r19[2*i+1];x8=(s1(p[13])+0x747559FC+s0(w3)+p[16])&M32
    t1=(p[9]+S1(p[23])+ch(p[23],p[21],p[19])+K8[18]+x8)&M32;t2=(S0(p[18])+maj(p[18],p[17],p[8]))&M32
    v8=(p[7]+t1)&M32;u8=(t1+t2)&M32
    if maj(u8,p[18],(p[17]+4)&M32)==maj(u8,p[18],p[17])and((p[20]-p[19]+ch(v8,p[24],p[22])-ch(v8,p[23],p[21]))&M32)==0:
     z9s.append((p,w3,x8,u8,v8))
   aM=[]
   if z9s:
    r20=rng.aI(r0t);m19=len(z9s)
    for i in rg(r0t):
     p,w3,x8,u8,v8=z9s[i%m19];w4=r20[i];x9=(s1(p[14])+0x990A7AF6+s0(w4)+w3)&M32
     t1=(p[19]+S1(v8)+ch(v8,p[23],p[21])+K8[19]+x9)&M32;t2=(S0(u8)+maj(u8,p[18],p[17]))&M32
     v9=(p[8]+t1)&M32;q9=(v9+A_DIFF)&M32;a19=(t1+t2)&M32
     if((p[22]-p[21]+S1(q9)-S1(v9)+ch(q9,v8,p[24])-ch(v9,v8,p[23]))&M32)==0:
      aM.append((p,w3,w4,x8,x9,u8,v8,a19,v9,q9))
   aL=[]
   if aM:
    r21=rng.aI(r1t);m20=len(aM)
    for i in rg(r1t):
     p,w3,w4,x8,x9,u8,v8,a19,v9,q9=aM[i%m20];w5=r21[i];y0=(s1(x8)+0x9DD8E59F+s0(w5)+w4)&M32
     t1=(p[21]+S1(v9)+ch(v9,v8,p[23])+K8[20]+y0)&M32;ax=(p[17]+t1)&M32;qp0=(ax+4)&M32
     if((p[24]-p[23]+S1(qp0)-S1(ax)+ch(qp0,q9,v8)-ch(ax,v9,v8))&M32)==0:
      aL.append((p,w3,w4,w5,x8,x9,y0,u8,v8,v9,q9,ax,qp0))
   j2=j5=j6=hb=fc=0
   if aL:
    r22=rng.aI(r2t);m21=len(aL)
    for i in rg(r2t):
     p,w3,w4,w5,x8,x9,y0,u8,v8,v9,q9,ax,qp0=aL[i%m21];w6=r22[i]
     y1=(s1(x9)+p[10]+s0(w6)+w5)&M32;ay=(p[18]+p[23]+S1(ax)+ch(ax,v9,v8)+K8[21]+y1)&M32
     if ch(ay,qp0,q9)!=ch(ay,ax,v9):continue
     y2=(s1(y0)+p[11]+s0(p[1])+w6)&M32;aA=(u8+v8+S1(ay)+ch(ay,ax,v9)+K8[22]+y2)&M32
     if ch(aA,ay,qp0)!=ch(aA,ay,ax):continue
     j2+=1
     y3=(s1(y1)+p[13]+s0(p[4])+p[1])&M32;w23p=(s1(y1)+p[13]+s0((p[4]-4)&M32)+((p[1]+_WD)&M32))&M32
     y4=(s1(y2)+p[14]+s0(p[5])+p[4])&M32;w24p=(s1(y2)+p[14]+s0(p[5])+((p[4]-4)&M32))&M32
     k25=(((s1(w23p)+x8+s0((p[6]+DD)&M32)+p[5])&M32)==((s1(y3)+x8+s0(p[6])+p[5])&M32))
     k26=(((s1(w24p)+x9+s0(0x747559FC)+((p[6]+DD)&M32))&M32)==((s1(y4)+x9+s0(0x747559FC)+p[6])&M32))
     if k25:j5+=1
     if k26:j6+=1
     if k25 and k26:
      hb+=1
      cQ,cm1,cm1p=invert_Q_from_W3456(p[0],p[1],p[2],p[3],p[4],p[6],p[7],p[8],p[12],p[14],p[15],w3,w4,w5,w6)
      ch1,_,_,_=_shc(cQ,cm1,R8);ch2,_,_,_=_shc(cQ,cm1p,R8)
      if ch1==ch2 and cm1!=cm1p:fc+=1
   q20=(len(aM)/r0t)*(len(aL)/r1t)*(j2/r2t) if(aM and aL and j2)else 0.0;qt=q20*p25*p26
   out.append(TD(t,{"cnt8_ok":c8,"tau_t1_t2_ok":tok,"wit_rf1_collision_ok":wok,"bijection_ok":bok,"d19_pool_size":pl,"smc_q19_hits":len(z9s),"smc_q19_rate":round(len(z9s)/r9,6),"smc_s20_hits":len(aM),"smc_s21_hits":len(aL),"smc_s22_hits":j2,"real_dw25_hits":j5,"real_dw26_hits":j6,"real_dw26_rate":round(j6/j2,5)if j2 else 0.0,"real_joint_hits":hb,"live_sfs_verified":fc,"smc_qtail_ref_log2":round(math.log2(qt),4)if qt>0 else -99.0}))
  else:out.append(TD(t))
 return out
def main():
 V,U,T='gz38-v3-rf1-verify','gz38-v3-rf1-upper-q18','gz38-v3-rf1-tail'
 if len(sys.argv)>1 and sys.argv[1]=='--self-test':
  r1=rv({'experiment_id':V,'trials':[{'trial':i,'seed':100+i}for i in rg(11)]})
  r2=ru({'experiment_id':U,'trials':[{'trial':i,'seed':200+i}for i in rg(8)]})
  r3=rt({'experiment_id':T,'trials':[{'trial':i,'seed':300+i}for i in rg(8)]})
  sys.stdout.write(json.dumps({'verify':r1,'upper_q18':r2,'tail':r3},separators=(',',':'))+'\n');return 0
 req=json.loads(sys.stdin.read());ei=req['experiment_id']
 if ei==V:tr=rv(req)
 elif ei==U:tr=ru(req)
 elif ei==T:tr=rt(req)
 else:raise ValueError(f'unknown experiment_id: {ei}')
 sys.stdout.write(json.dumps({'schema_version':1,'trials':tr},separators=(',',':'))+'\n');return 0
if __name__=='__main__':raise SystemExit(main())
