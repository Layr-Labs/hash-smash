import sys,base64,json,math,zlib,hashlib,struct,random;from decimal import Decimal as Dc,getcontext;getcontext().prec=80;rg=range;en=enumerate;R3=rg(32);R6=rg(16);R0=rg(30);R8_=rg(8);_B=lambda x,k:(x>>k)&1;_ic=lambda x:type(x)is _C;R8=37;_CF=2644;_PD="50.52";_HS=20261200
_3=0xFFFFFFFF;_U=lambda s:struct.unpack(f'>{len(b:=base64.b85decode(s))//4}I',b);M4=(1<<64)-1;_M8=(1<<256)-1
_K=_U('LW(b#aW_PfwZQw&>9yOXIab13S@99^l0Sl^s~ld{*axbZ5`$X-Br%1)RSbQ@a=u-3fZnnGo7@Jc!JF}P<eO>1@4iQd55b+rBn+X<E$J+8N_2#(T(GI!cKL|fm_AWbs4>QEumdN^zgd6B#^4L{)u)k12Fhbm6e%fZC$|cPE*l{@O)PEvQ#cJ1WeRgtc4`W{')
_IV=_U('Y6<3NyJxP2JZ|%HrBC%bQ4Ugnn+0f$AA{MeTj0$Z');_G0=_U('Gwvv?Uyk{d$A@=(2b~w;5tz}wwI|3`OaA`>O0_YS9P=B}yZmE*5-p_pNao~6)uy<%>YjS_s==<S?yTz#');_GH=_U('&<l@g6lU!MNx`QRd}O~xy@FJszzYn<p*Sa)Um+<i')
_dm=lambda m,ds:tuple((x+ds.get(i,0))&_3 for i,x in en(m))
_G1=_U('y$5ECgFonwXrKO#r6O6{6uE_7?ol|ph&5kG2G!49793CkOly694t}_Zbah$$nF@OLo!I4{SJ(EV!28fU');G1P=_dm(_G1,{7:836633152,8:-4,10:163840,15:4});_GU=_U('pIJ7_QaRxj!P|Y=5%SiE5EmX_<A0-Od9Zt=E2Kj_');_GX="5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f"
_50=(0x504C454D,0x4F4E3235,0x4C495645,842019382,0,0,0,0,0,0,0,0,0,0,0,1421);_51=_U('YS>gJ2*8#;PzWhGq8*GB?t}KmdQ6)KQ28<}VjKD0j~Ebv@elTm1WJt~uU}{C+S6^9-|{cvnHhlGI2S(k');_5P=_dm(_51,{8:0xE203C000,9:503070720,11:0xE7F66000});_40=(0x504C454D,0x4F4E3234,0x4C495645,842019382,0,0,0,0,0,0,0,0,0,0,0,2675)
_41=_U('XJU7H!F)TYZ1EwkS1osy#OitpqWkbzaSN|+;ZgGAP^11{P1g<l_yrqH70RWw)YZg7L`YdE*+Os<vwy)C');_4P=_dm(_41,{8:0x5DFC4000,9:0xA203C000,11:403267584});_A=_U('JE}@^??de7ta8a%vA6%yJwl#4liS@Ri1MuXm7b_om~q=)YB1st+So53')
_P=_U('JE}@^??de7ta8a%vA6%yZy=z1<1s?}DyK1y*)^lInUU+CW3li@(s?~0');_E=_U('K5@cNkh@7hAo8z79ytAE=5Ks*sgy^a!Wx|o');_Q=_U('a8JaK%CCvw$<J{!g{|P5AQ$#HulC25hFA{>');_W8=(370692097,370823169,370954241,371085313);_F7=_E[0]^_Q[0];_EF=0x8426BD20&_F7;_VM,_VV=0x3E661EC0,105123392
_WD,DD,_AF,_ND=836633152,163840,0xF8010000,134152192;DE14,_D6,_D7=0xFFFDF000,0xFFDFFE24,0xF77FFE00;_TT1,_TT2=0x6001FB3F,0x6002033F;_T1,_T2=0x8E7ED88F,243185800;_Y1,_Y2=0x84F60A14,373427019;GP=(0x5BDE5962,0x9B3A6D8A);_WQ=_U('tcg-SytSaB&1oW-QP?ZzE&ybwC!&Qxn(&);MGTS4')
_WM=_U('kx*Wt9lCbZ>MrHx$rD?iZ{pgdyl;V^<$plfM@%kg78+0i%WBq!j()g^bah$$nF@OLo!I4{PuKH<AXTmV');_WP=_dm(_WM,{7:836633152,8:-4,10:163840,15:4});_TC=(0xE7469EE2,0x5DEA02A0,65343);_CB=(10,11,20,31);_CF_=tuple(sum(_B(m,b)<<_CB[b]for b in rg(4))for m in R6)
_CR=((0x5BDE5962,0x9B3A6D8A,714,370147328,2243291333),(0xDFC699C2,708091970,693,426639360,3237217904),(0x6FC652C0,241486400,986,543031296,3730748494))
_CT=((923891184,4026402048,_U('bUXM(^gH-R6)KbebUXY7qe8sABRaglV?w-s^h5kc')),(3285882210,3664774290,_U('6xx110>Hkt#=yk&Q_2DS)Y5_fg2=+O#>l~R6w-b@')),(1729443282,1005243864,_U('5V$HJVYg+Nkhmrwfv@Tv{io*OEx%J&eXr)7y|3n-')),(3554500160,439536320,_U('D>3~)Y$05KEGb}s>oNR)D>?wcYcc^p>oNU5EGb~X')),(3814562114,4209151168,_U('%{`cuZBH1QUQO519!1m>n>ADu?MD<_A3al&UQN@|')),(4011736818,984262592,_U('4JIPpu@uG?5hfxXtsI{gQ7#@F%`P7tF%-rXZ5*Fg')))
_MD={int(a):(int(b,16),int(c,16))for a,b,c in(x.split(":")for x in zlib.decompress(base64.b85decode('c-oCrZH~nt2)v3%5Vce|P7}HR5f;SH-9P)1m$Wk|3{1(HTU<ZUKeEUL#P9<52O6Ng_0T|tzav(dFvb>$`~c6J(D(p~z|Llg=}d1Ssf<H^h?nI+_Dx<1JaqE1c<Px#ikt5cuF4$_DFHVvl;ln=AwAEQ>6bSQxx|jPDPC(b^%6s-$^usxcc}kDNf#!gU9w+8L02L1j@bckyqY2{-Y2j}Rs2U3ChWSG(CZ8ZL}F;`5Z%>=TC>yNQh5Yeyp7+-{T(+ix6M-;M$hFpx5B(kodClMFhkC!^aylFHVZ?i(`5R06}NDW$Yt74PdA&XWm5d{($FurX9a7w)@k+tCFfJW^`;F;M!Eu)>CcXuYkoT%=d9s@=cZ5p8huZh<)$+-e9Qik6~pmOi6M;AzcbAKP0MNwDOkY3X=%;mLJ;dxNxL8=sujR(&jjgZm~wfd@3S|6^u;p1PNgV&SUYz?fU2E^*;r#nivm#2_YR2H7VyE4j<ADjRCI#9MTC3BkoZ)VJ#~Sky>og>adQ}@J@e<2`~g$|DnI')).decode().split())}
_RR=(("rf_bitset",262144),("rf_rank_u32",32768),("rf_cold_u16",479232),("cube_a14_a15",114688),("cube_vmask",28672),("var_w8_mask",32768),("reg_file",2048),("table5_advice",4096),("swar_ctz_consts",2048),("e5_lut_sw7",4096),("huang_dfs_stack",4096),("rng_epoch_state",1024),("blk0_bs_scratch",24576),("c16_bs_scratch",6144),("stage2_cube_scratch",1024),("code_binary",32768),("pc_rows",13312))
PB=sum(Sz for _,Sz in _RR)
assert PB==1045504
TD=lambda t,o=None:{"trial":t,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o is not None else{})}
ah=lambda x,n:((x>>n)|(x<<(32-n)))&_3;S0=lambda x:ah(x,2)^ah(x,13)^ah(x,22);S1=lambda x:ah(x,6)^ah(x,11)^ah(x,25);s0=lambda x:ah(x,7)^ah(x,18)^(x>>3);s1=lambda x:ah(x,17)^ah(x,19)^(x>>10);ch=lambda x,y,z:z^(x&(y^z));maj=lambda x,y,z:(x&y)|(z&(x|y))
def _shc(cv,m,rd=R8):
 w=list(m)+[0]*max(0,rd-16)
 for i in rg(16,rd):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&_3
 a=[cv[3],cv[2],cv[1],cv[0]]+[0]*rd;e=[cv[7],cv[6],cv[5],cv[4]]+[0]*rd
 for r in rg(rd):
  t1=(e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+_K[r]+w[r])&_3;t2=(S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&_3;e[r+4]=(a[r]+t1)&_3;a[r+4]=(t1+t2)&_3
 ou=tuple([(cv[i]+a[rd+3-i])&_3 for i in rg(4)]+[(cv[4+i]+e[rd+3-i])&_3 for i in rg(4)])
 return ou,w,a,e
def ar(mb,rd=R8,iv=_IV):
 bl=len(mb)*8;pad=bytearray(mb)+b"\x80"
 while(len(pad)%64)!=56:pad.append(0)
 pad+=struct.pack(">Q",bl);cv=iv
 for off in rg(0,len(pad),64):cv,_,_,_=_shc(cv,struct.unpack(">16I",pad[off:off+64]),rd)
 return "".join(f"{x:08x}" for x in cv)
aJ=lambda w:struct.pack(f">{len(w)}I",*w)
def vt(m0,m1,mp,rd=R8):
 cv1,_,_,_=_shc(_IV,m0,rd);h1,w1,a1,e1=_shc(cv1,m1,rd);h2,w2,a2,e2=_shc(cv1,mp,rd);p1=ar(aJ(m0)+aJ(m1),rd);p2=ar(aJ(m0)+aJ(mp),rd);return(h1==h2 and p1==p2 and m1!=mp),cv1,h1,p1,(w1,a1,e1,w2,a2,e2)
class _SR:
 def __init__(Z,tag,sd):Z.tag=f"{tag}:{sd}".encode();Z.ctr=0
 def aI(Z,n):
  d=hashlib.shake_256(Z.tag+struct.pack(">I",Z.ctr)).digest(4*n);Z.ctr+=1
  return struct.unpack(f">{n}I",d)
 def u32(Z):return Z.aI(1)[0]
class _SM:
 def __init__(Z,tag,sd):Z.s=int.from_bytes(hashlib.shake_256(f"{tag}:{sd}".encode()).digest(8),"big")|1
 def u32s(Z,n):
  ou=[];s=Z.s
  for _ in rg(n):
   s=(s+0x9E3779B97F4A7C15)&M4;z=s;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M4;z=((z^(z>>27))*0x94D049BB133111EB)&M4;ou.append((z^(z>>31))&_3)
  Z.s=s;return ou
class _WR:
 def __init__(Z,lm=PB):Z.ops=0;Z.mem={};Z.lm=lm
 def A(Z,a,b):Z.ops+=1;return(a+b)&_M8
 def S(Z,a,b):Z.ops+=1;return(a-b)&_M8
 def B(Z,a,b):Z.ops+=1;return a&b
 def O(Z,a,b):Z.ops+=1;return a|b
 def X(Z,a,b):Z.ops+=1;return a^b
 def N(Z,a):Z.ops+=1;return a^_M8
 def L(Z,a,s):Z.ops+=1;return(a<<s)&_M8
 def R(Z,a,s):Z.ops+=1;return a>>s
 def Br(Z,c):Z.ops+=1;return bool(c)
 def rand256(Z,v):Z.ops+=1;return v&_M8
 def Ld(Z,a):
  if(a&31)or a<0 or a+32>Z.lm:raise ValueError(a)
  Z.ops+=1;return Z.mem.get(a,0)
 def St(Z,a,v):
  if(a&31)or a<0 or a+32>Z.lm:raise ValueError(a)
  Z.ops+=1;Z.mem[a]=v&_M8
_S=[]
for _v in R3:
 _ti,_hi,_j=_B(_v,4),_B(_v,3),_v&7;_e6=(432856834+_j+(_hi<<31)+(_ti<<13))&_3;_a2=(0xC2745B13+_j+(_hi<<31)+(_ti<<13))&_3;_w10=(0x8E7ED88F-_j+(_hi<<31)-(_ti<<13))&_3
 for _w8 in _W8:
  _ca1=(S0(_A[1])+maj(_A[1],_A[0],_a2)-_A[2])&_3;_ce4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-_w8)&_3;_ca0=(S0(_A[0])-_A[1])&_3;_cth=(_E[0]-2*_A[0]-S1(_e6)-_K[7]+S0(_a2))&_3;_kw9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],_e6)-_K[9])&_3;_ke4=(_ce4-(_e6&_E[0])+_E[0]+1)&_3;_ka0=(_ca0+(_A[0]&_a2))&_3;_a32=_A[0]^_a2
  _S.append((_e6,_a2,_w8,_ca1,_ce4,_ca0,_cth,_kw9,_ke4,_ka0,_a32,_w10))
_D2=[((p[4]+p[5]-(_E[0]&p[0])+(_A[0]&p[1]))&_M8,_A[0]^p[1],(p[1]-_K[2])&_M8)for p in _S];assert len(_S[0])+3<=16
def Q1(idx):
 m=0
 for p in _S:m|=(p[idx]^_S[0][idx])
 return m
_VE,_BE=Q1(0),_S[0][0];_V2,_BA=Q1(1),_S[0][1];_V1,_B1=Q1(3),_S[0][3];_V4,_B4=Q1(4),_S[0][4];_VK,_BK=Q1(8),_S[0][8];_VA,_BO=Q1(9),_S[0][9];_V3,_B3=Q1(10),_S[0][10];_CC=_S[0][5];CM=tuple(sum(_B(L,b)<<L for L in rg(256))for b in R8_);_P1=tuple(65535<<(16*i)for i in R6);_BM=tuple(sum((1<<bit)for bit in rg(256)if not((bit//(1<<s))&1))for s in rg(5))
_F=tuple(b for b in rg(31)if not _B(_F7,b));_FA={k:CM[i]for i,k in en((0,1,2,3,4,5,8,11))};_F3={k:CM[i]for i,k in en((13,14,15,16))};_CP={22:13,23:14,24:15,28:16,29:17};M55=int("55"*32,16);M33=int("33"*32,16);M0F=int("0f"*32,16)
def X7(Q,e5,e6,a2,w8):
 a1=(e5+S0(_A[1])+maj(_A[1],_A[0],a2)-_A[2])&_3;e4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8-ch(_E[0],e6,e5))&_3;a0=(e4+S0(_A[0])-_A[1]+maj(_A[0],a2,a1))&_3;e0=(a0+Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&_3;e1=(a1+Q[2]-S0(a0)-maj(a0,Q[0],Q[1]))&_3;w0=(e0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-_K[0])&_3;w1=(e1-Q[2]-Q[6]-S1(e0)-ch(e0,Q[4],Q[5])-_K[1])&_3
 w9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e6)-_K[9]-e5)&_3;return(w9+s0(w1)+w0)&_3
def gk(c):
 c^=((c&1)<<19);return((c>>2)&15)|(_B(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
W7=lambda c:((c>>2)&15)|(_B(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
def W5(c):k=gk(c);k^=(k>>21)&3;return(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
_C4_=(_A[7]-S0(_A[10])-maj(_A[10],_A[9],_A[8]))&_3;_C4K=(_C4_-(_A[7]+_E[3]+S1(_E[6])+ch(_E[6],_E[5],_E[4])+_K[14]))&_3;_C6K=(_A[9]+_E[5]+_K[16])&_3
def _a5(z,Z5):aB=(z+_C4_)&_3;v5=(Z5+_A[8]-S0(z)-maj(z,_A[10],_A[9]))&_3;return aB,(z+_C4K)&_3,v5,(v5-_A[8]-_E[4]-S1(aB)-ch(aB,_E[6],_E[5])-_K[15])&_3
def _rk2(V,x,a,b,c,s=0):q=V.O(x,V.L(x,32));return V.X(V.X(V.R(q,a),V.R(q,b)),V.R(x,c)if s else V.R(q,c))
def _rp(Q,e5,w7,e6,a2,w8,aq,Z4,Z5):
 a1=(e5+S0(_A[1])+maj(_A[1],_A[0],a2)-_A[2])&_3;e4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8-ch(_E[0],e6,e5))&_3;a0=(e4+S0(_A[0])-_A[1]+maj(_A[0],a2,a1))&_3;w9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e6)-_K[9]-e5)&_3;ab=[Q[3],Q[2],Q[1],Q[0],a0,a1,a2]+list(_A[:5]);eb=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,e4,e5,e6,_E[0]]
 for r in rg(3,-1,-1):eb[r+4]=(ab[r+4]+ab[r]-S0(ab[r+3])-maj(ab[r+3],ab[r+2],ab[r+1]))&_3
 m1=[(eb[r+4]-ab[r]-eb[r]-S1(eb[r+3])-ch(eb[r+3],eb[r+2],eb[r+1])-_K[r])&_3 for r in rg(7)];aB,aj,v5,x5=_a5(Z4,Z5);m1+=[w7,w8,w9,aq,0x747559FC,0x990A7AF6,0x9DD8E59F,aj,x5];mp=list(m1);mp[7]=(mp[7]+_WD)&_3;mp[8]=(mp[8]-4)&_3;mp[10]=(mp[10]+DD)&_3;mp[15]=(mp[15]+4)&_3
 return tuple(m1),tuple(mp)
class _C:
 __slots__=("v",)
 def __init__(s,v):s.v=v
C0,C1=_C(0),_C(_M8)
M7=lambda v:sum(v<<(36*i)for i in rg(7));_L3=M7(_3);G2=M7(1<<32);O6=M7(1);H6=G2
def _nt(V,x):return(C0 if x.v else C1)if _ic(x)else V.N(x)
def _as(V,a,b):return(C0 if a.v==0 else b)if _ic(a) else((C0 if b.v==0 else a)if _ic(b)else V.B(a,b))
def _ot(V,a,b):return(b if a.v==0 else C1)if _ic(a) else((a if b.v==0 else C1)if _ic(b)else V.O(a,b))
def _xt(V,a,b):return(b if a.v==0 else _nt(V,b))if _ic(a) else((a if b.v==0 else _nt(V,a))if _ic(b)else V.X(a,b))
_uw=lambda x:x.v if _ic(x)else x
def f1(V,q,n,h=1):
 vs=[x for x in q if type(x)is not _C];o=sum(1 for x in q if _ic(x)and x.v)+n
 if not vs:return(C1 if o&1 else C0),(C1 if o>=2 else C0)
 if len(vs)==1:x=vs[0];return(C0 if h>1 else(V.N(x)if o&1 else x)),(C1 if o==2 else(x if o==1 else C0))
 if len(vs)==2:return(C0,(V.O(vs[0],vs[1])if o else V.B(vs[0],vs[1])))if h>1 else(_ar(V,vs[0],vs[1],o)if h else((V.N(V.X(vs[0],vs[1]))if o else V.X(vs[0],vs[1])),C0))
 return(C0,V.X(vs[0],V.B(V.X(vs[0],vs[1]),V.X(vs[0],vs[2]))))if h>1 else(_q8(V,vs[0],vs[1],vs[2])if h else(V.X(V.X(vs[0],vs[1]),vs[2]),C0))
def W2(V,A,B,C,nb=32):
 S,Co=[C0]*nb,[C0]*nb
 for i in rg(nb):
  S[i],co=f1(V,(A[i],B[i],C[i]),0,i+1<nb)
  if i+1<nb:Co[i+1]=co
 return S,Co
def W1(V,A,B,nb=32,raw=1,km=-1):
 S=[C0]*nb;c=C0
 for i in rg(nb):S[i],c=f1(V,(A[i],B[i],c),0,(1 if(km<0 or _B(km,i))else 2)if i+1<nb else 0)
 return[x.v if _ic(x)else x for x in S]if raw else S
def W0(V,A,B,K):
 U,Y=[C0]*32,[C0]*32
 for i in R3:
  U[i],co=f1(V,(A[i],B[i]),_B(K,i),i<31)
  if i<31:Y[i+1]=co
 return W1(V,U,Y,32,0)
def X9(V,W,nz=32):
 W=list(W);z=lambda x:_ic(x)and not x.v
 for s in rg(5):
  d=1<<s;nM=_BM[s]
  for q in rg(0,32,2*d):
   for k in rg(d):
    i,j=q+k,q+k+d;a,b=W[i],W[j];az,bz=z(a),z(b)
    if az and bz:continue
    if s==4 and 16<nz<20 and i>=2:W[i]=V.L(V.B(b,nM),d)if az else(V.B(a,nM)if bz else V.X(a,V.L(V.B(V.X(V.R(a,d),b),nM),d)));continue
    if az:t=V.B(b,nM);W[i]=V.L(t,d);W[j]=V.X(b,t)
    elif bz:W[j]=V.B(V.R(a,d),nM);W[i]=V.B(a,nM)
    else:t=V.B(V.X(V.R(a,d),b),nM);W[i]=V.X(a,V.L(t,d));W[j]=V.X(b,t)
 return W
def _wa(V,a,b):return V.B(V.A(a,b),_L3)
def _ws(V,a,b):return V.B(V.S(V.O(a,G2),b),_L3)
def wR(V,x,n):return V.O(V.B(V.R(x,n),M7((1<<(32-n))-1)),V.B(V.L(x,32-n),M7(((1<<n)-1)<<(32-n))))
_s0=lambda V,x:V.X(V.X(wR(V,x,2),wR(V,x,13)),wR(V,x,22))
_s1=lambda V,x:V.X(V.X(wR(V,x,6),wR(V,x,11)),wR(V,x,25))
_g0=lambda V,x:V.X(V.X(wR(V,x,7),wR(V,x,18)),V.B(V.R(x,3),M7((1<<29)-1)))
def _wm(V,x,y,z):return V.O(V.B(x,y),V.B(z,V.X(x,y)))
def _wp(V,v32):v=V.O(v32,V.L(v32,36));v=V.O(v,V.L(v,72));return V.B(V.O(v,V.L(v,144)),_L3)
def X6(V,v,k):return V.S(0,V.B(V.R(v,k)if k else v,1))
def _sb(V,vl,n=32,k=0):return[C1 if _B(vl,i)else C0 for i in rg(n)]if k else[X6(V,vl,i)for i in rg(n)]
def _vb(G):
 V=_WR();STB,WB=967680,975872;ss=[None]*8;ws=[None]*16
 def sw(b,ix,P):
  o=b+(ix<<10);(ss if b==STB else ws)[ix]=P
  for k in R3:
   if type(P[k])is not _C:V.St(o+(k<<5),P[k])
 def lw(b,ix):o=b+(ix<<10);P=(ss if b==STB else ws)[ix];return[P[k]if _ic(P[k])else V.Ld(o+(k<<5))for k in R3]
 Mp=[[V.rand256(sum(w<<(32*j)for j,w in en(G.aI(8))))for _ in R3]for _ in R8_]+[[C0]*32 for _ in R8_]
 for i in R8_:sw(STB,i,[C1 if _B(_IV[i],k)else C0 for k in R3])
 for i in R6:sw(WB,i,Mp[i])
 ix=[0,1,2,3,4,5,6,7]
 for r in rg(R8):
  if r>=16:
   w2,w7,x5,ao=lw(WB,(r-2)&15),lw(WB,(r-7)&15),lw(WB,(r-15)&15),lw(WB,(r-16)&15)
   s1_=[_xt(V,_xt(V,w2[(k+17)&31],w2[(k+19)&31]),w2[k+10])if k<22 else _xt(V,w2[(k+17)&31],w2[(k+19)&31])for k in R3]
   s0_=[_xt(V,_xt(V,x5[(k+7)&31],x5[(k+18)&31]),x5[k+3])if k<29 else _xt(V,x5[(k+7)&31],x5[(k+18)&31])for k in R3]
   u1,v1=W2(V,s1_,w7,s0_);u2,v2=W2(V,u1,v1,ao);wr=W1(V,u2,v2,32,0);sw(WB,r&15,wr)
  else:wr=lw(WB,r)
  e,f,j,h=lw(STB,ix[4]),lw(STB,ix[5]),lw(STB,ix[6]),lw(STB,ix[7])
  P1=[_xt(V,_xt(V,e[(k+6)&31],e[(k+11)&31]),e[(k+25)&31])for k in R3]
  PC=[_xt(V,j[k],_as(V,e[k],_xt(V,f[k],j[k])))for k in R3]
  u1,v1=W2(V,h,P1,PC);u2,v2=W2(V,u1,v1,wr);t1=W0(V,u2,v2,_K[r])
  a,bw,c,d=lw(STB,ix[0]),lw(STB,ix[1]),lw(STB,ix[2]),lw(STB,ix[3])
  P0=[_xt(V,_xt(V,a[(k+2)&31],a[(k+13)&31]),a[(k+22)&31])for k in R3]
  PM=[_ot(V,_as(V,a[k],bw[k]),_as(V,c[k],_xt(V,a[k],bw[k])))for k in R3]
  t2=W1(V,P0,PM,32,0);sw(STB,ix[7],W1(V,t1,t2,32,0));sw(STB,ix[3],W1(V,d,t1,32,0));ix=[ix[7]]+ix[:7]
 Qw=[X9(V,W1(V,lw(STB,ix[i]),[C1 if _B(_IV[i],k)else C0 for k in R3]),32)for i in R8_];mm=0
 for ln in rg(256):
  ml=tuple(sum(_B(Mp[wi][k],ln)<<k for k in R3)for wi in R8_)+(0,)*8;rq,_,_,_=_shc(_IV,ml,R8);ri,ci=ln&31,ln>>5
  for i in R8_:
   if((Qw[i][ri]>>(32*ci))&_3)!=rq[i]:mm+=1
 return mm,V.ops,round(V.ops/(256.0*209.33),4)
def _z2(v,a):
 o=[]
 for h,b in((v.B(a,255),0),(v.R(a,8),8)):
  if v.Br(h):
   for n,d in((v.B(h,15),b),(v.R(h,4),b+4)):
    if v.Br(n):o+=[d+p for p in rg(4)if v.Br(v.B(n,1<<p))]
 return o
def _z1(v,m):
 o=[]
 for q in rg(4):
  t=v.B(v.R(m,q*64),M4)if q else v.B(m,M4)
  for c in R8_:
   if not v.Br(t):break
   b=v.B(t,255)
   if v.Br(b):w=q*64+c*8;o+=[w+p for p in R8_ if v.Br(v.B(b,1<<p))]
   t=v.R(t,8)
 return o
class _D(int):pass
class _FV:
 T=set()
 def __init__(Z,v,t=0):Z.v,Z.W,Z.t=v,Z.T if t else set(),t
 def __getattr__(Z,n):return(lambda a,b=C0:Z._g(n,a,b))if n in"XBOSNR"else getattr(Z.v,n)
 def _g(Z,n,a,b):
  da,db=[type(z)is _D or not(Z.t or hasattr(z,"v"))for z in(a,b)];x,y=[getattr(z,"v",z)for z in(a,b)]
  r=x^_M8 if n=="N"else x^y if n=="X"else x&y if n=="B"else x|y if n=="O"else x-y&_M8 if n=="S"else x>>y
  if not da|db:return C0 if r==0 else C1 if r==_M8 else r
  if da!=db and n in"XBOS":
   c,d=(y,a)if da else(x,b);i=_M8*(n=="B")
   if c==i and n!="S":return d
   if c==_M8-i and n in"BO":return C0 if n=="B"else C1
   if c%_M8 and c not in Z.W:Z.W|={c};Z.v.ops+=2
  Z.v.ops+=1;return _D(r)
def _ar(f,x,y,c):
 if _ic(y):x,y=y,x
 if _ic(x):
  s=(x.v>0)+c
  if _ic(y):t=s+(y.v>0);return(C1 if t&1 else C0),(C1 if t>1 else C0)
  return(y,C0)if s==0 else((f.N(y),y)if s==1 else(y,C1))
 return(f.X(x,y),f.B(x,y))if c==0 else(f.N(f.X(x,y)),f.O(x,y))
def _q8(f,x,y,z):
 for a,b,c in((x,y,z),(y,x,z),(z,x,y)):
  if _ic(a):return _ar(f,b,c,a.v>0)
 t=f.X(x,y);return f.X(t,z),f.X(x,f.B(t,f.X(x,z)))
def _qu(f,u,c1,cc):
 if u in(0,_M8):return _ar(f,c1,cc,u>0)
 return _q8(f,u,c1,cc)
def _bs(V,al,c1,c4,c0,c2,w0,w1,w5,w8,w3,k,ek,em,pc,ec,s3=None,sv=None,s4=None):
 f=_FV(V,k<7);k or f.T.clear();e7,a3,ca=_B(_E[0],k),_B(_A[0],k),_B(_CC,k);e6,a2,_,cb,cc=pc[:5];h=sv[k]if sv else 0
 if not _B(_V1,k):ck=_B(_B1,k);a1,n1=_ar(f,c1,C1 if em else C0,ck)if em in(0,1)else _ar(f,ek,c1,ck)
 else:cm=h[0]if h else(s3[0]if s3 and k==13 else X6(f,cb,k));a1,n1=_ar(f,cm,c1,em)if em in(0,1)else _q8(f,ek,cm,c1)
 cv,ev=_B(_V4,k),_B(_VE,k);e6_=h[1]if h else C0
 if e7:
  if not cv and not ev:e4,n4=_ar(f,c4,C1 if _B(_BE,k)==0 else C0,_B(_B4,k))
  else:
   aD=(s4[k]if s4 else X6(f,cc,k))if cv else C0;e6_=(h[1]if h else(s3[1]if s3 and k==13 else X6(f,e6,k)))if ev else C0;n8=f.N(e6_)if ev else C0
   e4,n4=_ar(f,n8,c4,_B(_B4,k))if not cv else(_ar(f,aD,c4,_B(_BE,k)^1)if not ev else _q8(f,aD,n8,c4))
 elif not cv:ck=_B(_B4,k);e4,n4=_ar(f,c4,C0 if em else C1,ck)if em in(0,1)else _ar(f,(ek^_M8),c4,ck)
 else:aD=s4[k]if s4 else X6(f,cc,k);e4,n4=_ar(f,aD,c4,em^1)if em in(0,1)else _q8(f,aD,(ek^_M8),c4)
 av=_B(_V2,k);am=h[2]if h else((s3[2]if s3 and k==13 else X6(f,a2,k))if av else C0)
 if h:em_=h[3]
 else:e6_=(s3[1]if s3 and k==13 else X6(f,e6,k))if(ev and not e7)else e6_;em_=C1 if _B(ec,k)else C0;f.v.ops+=2
 return _bl(f,al,a1,n1,e4,n4,em,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,ek)
def _bl(f,al,a1,n1,e4,n4,em,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,ek=None,n7=None,shu=None):
 if shu is not None:a0,nc0,nc2=shu;ab=None
 else:
  if not av:a2k=_B(_BA,k);ab=None;u0,u1=_ar(f,e4,C1 if a3 else C0,ca)if a3==a2k else _ar(f,e4,a1,ca)
  else:ab=f.O(am,a1)if a3 else f.B(am,a1);u0,u1=_ar(f,e4,ab,ca)
  a0,cc=f.X(u0,c0),f.B(u0,c0);nc0,nc2=_qu(f,u1,c2,cc)if k<29 else(C0,C0)
 m3=(f.O(a1,a0)if _B(_BA,k)else f.B(a1,a0))if not av else(f.X(ab,f.B(a0,f.X(am,a1)))if not a3 else f.X(am,f.B(f.X(am,a1),f.X(am,a0))))
 nc7=((C1 if em==0 else(C0 if em==1 else(ek^_M8)))if _B(_BE,k)else(n7 if n7 is not None else f.N(e4)))if not ev else f.N(f.B(f.N(e6_),e4)if em==0 else(f.O(e6_,e4)if em==1 else f.X(e4,f.B(e6_,f.X(ek,e4)))))
 if k==29:v0,_=_q8(f,m3,nc7,em_);wk=f.X(v0,w0);return f.B(al,wk if _B(_VV,k)else f.N(wk)),C0,C0,C0,C0,C0,C0,w5,w8,w3
 v0,v1=_q8(f,m3,nc7,em_);wk,c11=f.X(v0,w0),f.B(v0,w0);nw0,nw1=_qu(f,v1,w1,c11);na=al
 if _B(_VM,k):na=f.B(na,wk if _B(_VV,k)else f.N(wk))
 nw5,nw8,nw3=(wk if k==5 else w5),(wk if k==8 else w8),(wk if k==13 else w3)
 if k==20:na=f.B(na,f.X(wk,w5))
 if k==23:na=f.B(na,f.N(f.X(wk,w8)))
 if k==24:na=f.B(na,f.N(f.X(wk,w3)))
 return na,n1,n4,nc0,nc2,nw0,nw1,nw5,nw8,nw3
def _bp(V,al,c1,c4,c0,c2,w0,w1,w5,w8,w3,k,pc,ec,s3=None,sv=None,s4=None):
 f=_FV(V);e7,a3,ca=_B(_E[0],k),_B(_A[0],k),_B(_CC,k);e6,a2,_,cb,cc=pc[:5];h=sv[k]if sv else 0
 if not _B(_V1,k):
  ck=_B(_B1,k)
  if _ic(c1):ai,n10=_ar(f,c1,C0,ck);aC,n11=_ar(f,c1,C1,ck)
  else:nc=f.N(c1);ai,n10,aC,n11=(c1,C0,nc,c1)if ck==0 else(nc,c1,c1,C1)
 else:
  cm=h[0]if h else X6(f,cb,k)
  if _ic(c1):ai,n10=_ar(f,cm,c1,0);aC,n11=_ar(f,cm,c1,1)
  else:x1=f.X(cm,c1);ai,n10,aC,n11=x1,f.B(cm,c1),f.N(x1),f.O(cm,c1)
 cv,ev=_B(_V4,k),_B(_VE,k);e6_=h[1]if h else(X6(f,e6,k)if ev else C0)
 if e7:
  if not cv and not ev:es,ns=_ar(f,c4,C1 if _B(_BE,k)==0 else C0,_B(_B4,k))
  else:
   aD=(s4[k]if s4 else X6(f,cc,k))if cv else C0;n8=f.N(e6_)if ev else C0
   es,ns=_ar(f,n8,c4,_B(_B4,k))if not cv else(_ar(f,aD,c4,_B(_BE,k)^1)if not ev else _q8(f,aD,n8,c4))
  e40=e41=es;n40=n41=ns
 elif not cv:
  ck=_B(_B4,k)
  if _ic(c4):e40,n40=_ar(f,c4,C1,ck);e41,n41=_ar(f,c4,C0,ck)
  else:nc=f.N(c4);e40,n40,e41,n41=(nc,c4,c4,C0)if ck==0 else(c4,C1,nc,c4)
 else:
  aD=s4[k]if s4 else X6(f,cc,k)
  if _ic(c4):e40,n40=_ar(f,aD,c4,1);e41,n41=_ar(f,aD,c4,0)
  else:x4=f.X(aD,c4);e40,n40,e41,n41=f.N(x4),f.O(aD,c4),x4,f.B(aD,c4)
 av=_B(_V2,k);am=h[2]if h else(X6(f,a2,k)if av else C0)
 if h:em_=h[3]
 else:em_=C1 if _B(ec,k)else C0;f.v.ops+=2
 n7=f.N(es)if(not ev and not _B(_BE,k)and e7)else None
 shu=None
 if e7 and not av and a3==_B(_BA,k):
  u0,u1=_ar(f,e40,C1 if a3 else C0,ca);a0,cc=f.X(u0,c0),f.B(u0,c0);nc0,nc2=_qu(f,u1,c2,cc)if k<29 else(C0,C0);shu=(a0,nc0,nc2)
 return _bl(f,al,ai,n10,e40,n40,0,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,None,n7,shu),_bl(f,al,aC,n11,e41,n41,1,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,None,n7,shu)
def W4(v,ps):
 W=[0]*32
 for ix,x in en(ps):r,c=ix&31,ix>>5;W[r]=v.O(W[r],x)if c else x
 P=X9(v,W,18);o=[_M8 if _B(_EF,b)else 0 for b in R3]
 for j,b in en(_F):p=P[j];o[b]=p.v if _ic(p)else p
 o[31]=0;return o
def Q4(v,x,m,b):v.ops+=2*bin(m&_3).count('1');return[(C1 if _B(x,i)else C0)if _B(m,i)else(C1 if _B(b,i)else C0)for i in R3]
def _w2(v,A0,B0,C0l,A1,B1,C1l,S0l,Co0,st=6):
 S,Co=list(S0l),list(Co0)
 for i in rg(st,32):
  if A1[i]is A0[i]and B1[i]is B0[i]and C1l[i]is C0l[i]:continue
  S[i],co=f1(v,(A1[i],B1[i],C1l[i]),0,i<31)
  if i<31:Co[i+1]=co
 return S,Co
def _x9(v,P):
 P=[_uw(x)for x in P];K=[P[2],P[3],P[4],P[5],P[9],P[11],P[12],P[13],P[14],P[15],P[16],P[17],P[18],v.X(P[19],P[0]),P[20],P[21],P[22],P[23],P[25],P[26],P[27],P[28],P[29]]
 K[0]=v.X(K[0],K[21]);K[1]=v.X(K[1],K[22]);return X9(v,[K[21],K[22],C0,C0,C0]+K[8:21]+K[:8]+[C0]*6,26)
def _ad(v,A,B,s=0):
 R=[C0]*32;c=s[1]if s else C0;ca=C0
 for i in rg(17 if s else 0,32):
  if i==17:ca=c
  R[i],c=f1(v,(A[i],B[i],c),0,i<31)
 return(list(s[0])+R[17:],0)if s else(R,(R[:17],ca))
def _wf(v,u0,v0,Qp,et,at,n5,hi,st=0):
 k0,k1,p0,p4,q4,kc=Qp;Pa,sa=_ad(v,u0,v0,st[:2]if st else 0);Pe,se=_ad(v,Pa,k0,st[2:]if st else 0)
 na=[_nt(v,x)for x in Pa];n0=[_xt(v,_xt(v,Pa[(i+2)&31],Pa[(i+13)&31]),na[(i+22)&31])for i in R3]
 ne=[_nt(v,x)for x in Pe];n1=[_xt(v,_xt(v,Pe[(i+6)&31],Pe[(i+11)&31]),ne[(i+25)&31])for i in R3]
 PM=[_as(v,p0[i],na[i])for i in R3];PC=[_as(v,p4[i],_xt(v,Pe[i],q4[i]))for i in R3]
 u1,v1=W2(v,at,n0,n1);u2,v2=W2(v,PM,PC,k1);u3,v3=W2(v,u1,v1,u2);u4,v4=W2(v,u3,v3,v2)
 pw=[C0]*32;c=c6=C0
 for i in R3:
  if i==6:c6=c
  pw[i],c=f1(v,(u4[i],v4[i],c),0,i<31)
 _p=lambda w:[_xt(v,_xt(v,w[(i+7)&31],w[(i+18)&31]),w[i+3])if i<29 else _xt(v,w[(i+7)&31],w[(i+18)&31])for i in R0]
 ps=_p(pw);n53=[_nt(v,et[i])if _B(_E[0],i)else n5[i]for i in R0]
 _pc=lambda q,m:W1(v,*W2(v,*W2(v,Pa[:30],n53,q,30),kc,30),30,0,m)
 if not hi:
  P0=_pc(ps,1073740349);P1=list(P0);P1[13]=_nt(v,P0[13]);c=P0[13]
  for i in rg(14,30):P1[i],c=f1(v,(P0[i],ps[13],c),0,i<29)
  c2=P1[24];P1[24]=C0
  for i in rg(25,30):P1[i],c2=f1(v,(P1[i],ps[24],c2),0,i<29)
  c3=P1[28];P1[28]=_nt(v,P1[28]);P1[29],_=f1(v,(P1[29],ps[28],c3),0,0)
 else:
  P0=_pc(ps,1056963133);a11=list(at);a11[31]=_nt(v,at[31]);n01,n11=list(n0),list(n1)
  for b in(9,18,29):n01[b]=_nt(v,n0[b])
  for b in(6,20,25):n11[b]=_nt(v,n1[b])
  u11,v11=list(u1),list(v1)
  for b in(6,9,18,20,25,29,31):
   u11[b],co=f1(v,(a11[b],n01[b],n11[b]),0,b<31)
   if b<31:v11[b+1]=co
  M1,C1_=list(PM),list(PC);M1[31]=_as(v,p0[31],Pa[31]);C1_[31]=_as(v,p4[31],_xt(v,_nt(v,Pe[31]),q4[31]))
  u21,v21=list(u2),list(v2);u21[31],_=f1(v,(M1[31],C1_[31],k1[31]),0,0)
  u31,v31=_w2(v,u1,v1,u2,u11,v11,u21,u3,v3);u41,v41=_w2(v,u3,v3,v2,u31,v31,v21,u4,v4)
  p1_=list(pw);c=c6
  for i in rg(6,32):p1_[i],c=f1(v,(u41[i],v41[i],c),0,i<31)
  P1=_pc(_p(p1_),1056963133)
 return _x9(v,P0),_x9(v,P1),0 if st else sa+se
def W3(v,Qp,pa,P5,hi,pb=0):
 et=[P5[b]if b in _F else(C1 if _B(_EF,b)else C0)for b in R3]
 at=W1(v,et,Q4(v,pa[3],_V1,_B1),32,0);n5=[C0 if _B(_E[0],i)else _nt(v,et[i])for i in R3]
 ma=[_as(v,x,at[i])for i,x in en(Q4(v,pa[10],_V3,_B3))]
 ka=Q4(v,pa[8],_VK,_BK);ks=Q4(v,pa[9],_VA,_BO);u1,v1=W2(v,ka,n5,ma);ua,va=W2(v,u1,v1,ks)
 a0,a1,st=_wf(v,ua,va,Qp,et,at,n5,hi)
 if not pb:return a0,a1
 kb=Q4(v,pb[8],_VK,_BK);ub1,vb1=_w2(v,ka,n5,ma,kb,n5,ma,u1,v1,17);ub,vb=_w2(v,u1,v1,ks,ub1,vb1,ks,ua,va,17)
 return(a0,a1)+_wf(v,ub,vb,Qp,et,at,n5,hi,st)[:2]
_NE7,_MB0,_M3,_MW1,_MW2,_MB1,_MB2,_MB3=map(M7,((~_E[0])&_3,1,3,1023<<5,7<<15,15<<18,1<<22,7<<23))
_P16=tuple((1<<(16*k))-1 for k in rg(17));_B49=tuple(b<<9 for b in R6);_M7F=M7(_EF)
_R0,_R1,_R2,_R3,_R4,_M7B,_M7S=map(M7,(63,64,63<<7,7<<13,3<<16,1<<31,285220864))
def _sp(v,Q,K0,K1,K2,q1,q4,pa,pb,ps,hi):
 A,S,B,O,X,N,L,R=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R
 _f=lambda c:(lambda t,r:X(O(r,O(O(B(R(t,9),_MW1),B(R(t,10),_MW2)),O(O(B(L(t,16),_MB1),B(L(t,13),_MB2)),B(L(t,12),_MB3)))),L(r,18)))(*[(t:=X(c,L(B(c,_MB0),19))),B(R(t,28),_M3)])
 c1,ka,a3=_wp(v,pa[3]),_wp(v,pa[9]),_wp(v,pa[10])
 k0,wk,kc=_wp(v,K0),_wp(v,B(S(K2,B(Q[0],Q[1])),_3)),_wp(v,B(A(pa[7],K1),_3))
 s01,s45,sq5=_wp(v,q1),_wp(v,q4),_wp(v,Q[5]);ks=(_wp(v,pa[8]),)+((_wp(v,pb[8]),)if pb else());os_=[[]for _ in ks]
 for i in rg(0,len(ps),7):
  s2=ps[i:i+7];p=s2[0]
  for l in rg(1,len(s2)):p=O(p,L(s2[l],36*l))
  e=O(O(B(p,_R0),L(B(p,_R1),2)),L(B(p,_R2),4));e=O(O(e,L(B(p,_R3),9)),O(L(B(p,_R4),12),_M7F))
  a1=_wa(v,e,c1);ne=B(N(e),_NE7);ma=A(ka,B(a3,a1));wt=A(a1,wk)
  if hi:e1=O(e,_M7B);wt1=A(X(a1,_M7B),wk)
  for k4,o in zip(ks,os_):
   a0=_wa(v,A(k4,ne),ma);e0=_wa(v,a0,k0)
   w1=_ws(v,wt,_wa(v,A(_s0(v,a0),B(a0,s01)),A(_s1(v,e0),X(sq5,B(e0,s45)))))
   g=_g0(v,w1);C0o=_wa(v,_ws(v,A(kc,a0),e),g)
   if hi:a01=X(a0,_M7B);e01=X(e0,_M7B);w11=_ws(v,wt1,_wa(v,A(_s0(v,a01),B(a01,s01)),A(_s1(v,e01),X(sq5,B(e01,s45)))));C1o=_wa(v,_ws(v,A(kc,a01),e1),_g0(v,w11))
   else:C1o=_ws(v,A(C0o,_M7S),L(B(g,_M7S),1))
   f0,f1_=_f(C0o),_f(C1o)
   for l in rg(len(s2)):o+=[B(R(f0,36*l),67108863)if l else B(f0,67108863),B(R(f1_,36*l),67108863)if l else B(f1_,67108863)]
 return os_ if pb else os_[0]
def X8(h0,pc):
 e6,a2,_,q1c,e4c,c0c,chc=pc[:7];ou=[];sk=[(0,0,0,1,0,1,1,0)]
 while sk:
  k,e5,c1a,ka,c0a,cta,cwa,w7=sk.pop()
  if k==32:
   if(((w7>>20)^(w7>>5))&1)==1 and(((w7>>23)^(w7>>8))&1)==0 and(((w7>>24)^(w7>>13))&1)==0:ou.append((e5,w7))
   continue
  lo=_B(_EF,k) if _B(_F7,k)else 0;hi=lo if _B(_F7,k)else 1
  for bit in rg(lo,hi+1):
   v1_=bit+_B(q1c,k)+c1a;ak_=v1_&1
   c8=_B(e6,k) if _B(_E[0],k)else bit;v4_=_B(e4c,k)+(c8^1)+ka;ek_=v4_&1
   a3k,a2k=_B(_A[0],k),_B(a2,k);v0_=ek_+_B(c0c,k)+((a3k&a2k)|(ak_&(a3k|a2k)))+c0a;a0k=v0_&1
   m3=(a2k&ak_)|(a0k&(a2k|ak_));c7=bit if _B(e6,k)else ek_
   tv=_B(chc,k)+m3+(c7^1)+cta;v7_=(tv&1)+(_B(h0,k)^1)+cwa;wk_=v7_&1
   if _B(_VM,k)and wk_!=_B(_VV,k):continue
   sk.append((k+1,e5|(bit<<k),v1_>>1,v4_>>1,v0_>>1,tv>>1,v7_>>1,w7|(wk_<<k)))
 return ou
def _up(v,ap,ws,Ws,nh):
 for r in rg(min(32,nh)):
  ks=[W[r]for W in Ws]
  for c in R8_:
   ih=(c<<5)+r
   if ih>=nh:break
   v.ops+=1
   for wi,k in zip(ws,ks):ap((wi,k if c==7 else v.B(k,67108863)))
   if ih+32<nh:ks=[v.R(k,32)for k in ks]
def _h4(Q,md=_MD,v=0,cp=1,chk=0):
 if not v:v=_WR()
 A,S,B,O,X_,N,L,R,Br=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R,v.Br;fv=_FV(v);h0=Q[0];o0=v.ops
 ht=B(R(h0,19),2047);v.ops+=2;ml,mh=md[ht];mw=ml|(mh<<64)
 if not Br(mw):return[],v.ops-o0,0,0,0
 v.ops+=45;K0=(Q[3]-S0(Q[0])-maj(Q[0],Q[1],Q[2]))&_3
 K1=(K0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-_K[0])&_3;K2=(-Q[6]-_K[1])&_3
 q1,q4=Q[0]^Q[1],Q[4]^Q[5];Kw=(-Q[6]-_K[1]-(Q[0]&Q[1])+(~q1&_3)+((~Q[4]&~Q[5])&_3)+4)&_3
 Qp=[0];ak=[];X=[];cd=0;ap=ak.append
 for u in R3:
  nib=(mw>>(u*4))&15
  if not nib:continue
  hi=_B(u,3);v.ops+=5;p0=_S[u*4];ef=_D(S(p0[6],h0));st=(_M8,C0,C1,C0,C0,C1,C0,C0,C0,C0)
  for k in rg(12):
   ek,em=(_FA[k],2)if k in _FA else(C1 if _B(_EF,k)else C0,_B(_EF,k))
   st=_bs(v,*st,k,ek,em,p0,ef)
   if k>5 and not Br(_uw(st[0])):break
  if not _uw(st[0]):continue
  r0,r1=_bp(v,*st,12,p0,ef);aE=[];c8=[0]*8;sb8=[];sl=0
  for bv,rr in((0,r0),(256,r1)):
   au=_uw(rr[0])
   if not Br(au):continue
   s8=[_uw(x)for x in rr[1:9]];nm=[];a1r=[]
   for ri in R8_:
    Mr=B(s8[ri],au)
    if Br(Mr):(a1r if not Br(X_(Mr,au))else nm).append(ri)
   ss=sl
   for ln in _z1(v,au):
    v.ops+=2
    if nm:
     rm=_P1[sl];mk=L(1,ln);v.ops+=1
     for ri in nm:
      if Br(B(s8[ri],mk)):c8[ri]=O(c8[ri],rm)
    sb8.append(O(ln,bv)if bv else ln);sl+=1
    if sl==16:
     if a1r:
      pf=S(_M8,_P16[ss])if ss else _M8
      for ri in a1r:c8[ri]=O(c8[ri],pf)if ss else pf
     aE.append((_M8,c8,sb8));c8=[0]*8;sb8=[];sl=ss=0
   if a1r and sl>ss:
    pf=S(_P16[sl],_P16[ss])if ss else _P16[sl]
    for ri in a1r:c8[ri]=O(c8[ri],pf)if ss else pf
  if sl:v.ops+=2;aE.append(((1<<(sl<<4))-1,c8,sb8))
  if not aE:continue
  s3=(X6(v,p0[3],13),X6(v,p0[0],13),X6(v,p0[1],13));bo=[]
  for al,r8,sb in aE:
   st=(al,*r8,C0)
   for k in rg(13,17):st=_bs(v,*st,k,_F3[k],2,p0,ef,s3)
   if Br(_uw(st[0])):bo.append(st+(sb,))
  if not bo:continue
  sv={k:(X6(v,p0[3],k)if _B(_V1,k)else C0,X6(v,p0[0],k)if _B(_VE,k)else C0,X6(v,p0[1],k)if _B(_V2,k)else C0,C1 if _B(ef,k)else C0)for k in rg(17,30)};v.ops+=26;sc={}
  def _g4(wi):
   if wi not in sc:pi=_S[u*4+wi];sc[wi]={k:(X6(v,pi[4],k)if _B(_V4,k)else C0)for k in rg(17,30)}
   return sc[wi]
  k17={}
  for wp in(0,1):
   if nib&(5<<wp):pp=_S[u*4+wp];sp=_g4(wp);em=_B(_EF,17);k17[wp]=[_bs(v,*b[:10],17,C1 if em else C0,em,pp,ef,0,sv,sp)for b in bo]
  wk={}
  for wi in rg(4):
   if not _B(nib,wi):continue
   pc=_S[u*4+wi];s4=_g4(wi);kl=k17[wi&1];km={}
   for bi in rg(len(bo)):
    st=kl[bi]
    if Br(_uw(st[0])):
     for k in(18,19,20):
      em=_B(_EF,k);st=_bs(v,*st,k,C1 if em else C0,em,pc,ef,0,sv,s4)
      if not Br(_uw(st[0])):break
    if _uw(st[0]):km[bi]=st
   if km:wk[wi]=km
  def _eq(p7):
   if not Qp[0]:Qp[0]=(_sb(v,K0,32,1),_sb(v,Kw,32,1),_sb(v,q1,32,1),_sb(v,q4,32,1),_sb(v,Q[4],32,0))
   return Qp[0]+(_sb(v,A(A(p7,K1),1),30,1),)
  def _cc():
   if cp:v.ops+=4
   if len(ak)>=4095:X.append(1)
  def _fs(wi,s2):
   nh=len(s2);pc=_S[u*4+wi]
   if nh<(182 if hi==0 else 102):
    for ka in _sp(v,Q,K0,K1,K2,q1,q4,pc,0,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi):ap((u*4+wi,ka))
   else:Ws=W3(v,_eq(pc[7]),pc,W4(v,s2),hi);v.ops+=(1040 if hi else 720);_up(v,ap,(u*4+wi,u*4+wi),Ws,nh)
   _cc()
  def _fp(wa,wb,s2):
   nh=len(s2);pa,pb=_S[u*4+wa],_S[u*4+wb]
   if nh<(140 if hi==0 else 128):
    oa,ob=_sp(v,Q,K0,K1,K2,q1,q4,pa,pb,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi)
    for w,oo in((wa,oa),(wb,ob)):
     for ka in oo:ap((u*4+w,ka))
   else:Ws=W3(v,_eq(pa[7]),pa,W4(v,s2),hi,pb);v.ops+=(2144 if hi else 1516);_up(v,ap,(u*4+wa,u*4+wa,u*4+wb,u*4+wb),Ws,nh)
   _cc()
  def _ea(sb,aF,eh,po,fn):
   aG=0;vh=[]
   for kk,pl in eh:
    v.ops+=1;pp=_CP[kk]
    if pl==_M8:aG=O(aG,L(1,pp))
    elif pl:vh.append((pp,pl))
   n2=len(sb)
   for qi in rg((n2+3)>>2):
    q64=B(R(aF,qi*64),M4)if qi else B(aF,M4)
    if not Br(q64):continue
    for ss in rg(4):
     si=qi*4+ss
     if si>=n2:break
     ao=B(R(q64,ss<<4),65535)if ss else B(q64,65535)
     if not Br(ao):continue
     sb0=O(sb[si],aG)if aG else sb[si];bl=si<<4;gq=[]
     for pp,pl in vh:
      sm=B(R(pl,bl)if bl else pl,ao)
      if Br(sm):
       if not Br(X_(sm,ao)):sb0=O(sb0,L(1,pp))
       else:gq.append((pp,L(sm,pp)))
     sbc={}
     for b4 in _z2(v,ao):
      sh=((len(po)&255)>>5)<<5
      if gq:
       p8=O(sb0,_B49[b4])
       for pp,g in gq:p8=O(p8,B(R(g,b4),1<<pp))
       if sh:p8=L(p8,sh)
      else:
       if sh not in sbc:sbc[sh]=L(sb0,sh)if sh else sb0
       p8=O(sbc[sh],L(_B49[b4],sh)if sh else _B49[b4])
      v.ops+=1;po.append(p8)
   v.ops+=2
   while len(po)>=256 and not X:v.ops+=2;fn(po[:256]);po[:]=po[256:]
  def _rk(wr,st0,sb,po,fn):
   pc=_S[u*4+wr];s4=_g4(wr);em=_B(_EF,21);st=_bs(v,*st0,21,C1 if em else C0,em,pc,ef,0,sv,s4)
   if not Br(_uw(st[0])):return
   sk=[(22,st,())];c31=[]
   while sk:
    k,st,eh=sk.pop()
    while k<30:
     v.ops+=1
     if _B(_F7,k):
      em=_B(_EF,k);st=_bs(v,*st,k,C1 if em else C0,em,pc,ef,0,sv,s4)
      if not Br(_uw(st[0])):break
      k+=1
     else:
      z0,z1=_bp(v,*st,k,pc,ef,0,sv,s4);a0,a1=_uw(z0[0]),_uw(z1[0]);o0,o1=Br(a0),Br(a1)
      if not o0 and not o1:st=(0,);break
      elif o0 and not o1:st=z0;eh+=(k,0),;k+=1
      elif o1 and not o0:st=z1;eh+=(k,_M8),;k+=1
      elif not Br(B(a0,a1)):m1=a1;n1=N(m1);st=(O(a0,m1),)+tuple(fv.O(fv.B(a,n1),fv.B(b,m1))for a,b in zip(z0[1:],z1[1:]));eh+=(k,m1),;k+=1
      else:v.ops+=18;sk.append((k+1,z1,eh+((k,_M8),)));st=z0;eh+=(k,0),;k+=1
    if k==30 and _uw(st[0]):c31.append((_uw(st[0]),eh))
   for aF,eh in c31:
    if X:break
    _ea(sb,aF,eh,po,fn)
  for wa,wb in((0,3),(1,2)):
   ma=wk.get(wa);mb=wk.get(wb)
   if not ma and not mb:continue
   pp=[];pa_=[];pb_=[]
   for bi in sorted((set(ma)if ma else set())|(set(mb)if mb else set())):
    sb=bo[bi][10];sa=ma.get(bi)if ma else 0;sb_=mb.get(bi)if mb else 0
    if sa and not sb_:_rk(wa,sa,sb,pa_,lambda s:_fs(wa,s))
    elif sb_ and not sa:_rk(wb,sb_,sb,pb_,lambda s:_fs(wb,s))
    else:
     aa,ab=_uw(sa[0]),_uw(sb_[0]);ac=B(aa,ab);oa=B(aa,N(ac));ob=B(ab,N(ac))
     if Br(ac):
      if wa==0 and Br(B(O(X_(_uw(sa[5]),_uw(sb_[5])),X_(_uw(sa[6]),_uw(sb_[6]))),ac)):
       cd+=1;_rk(wa,sa,sb,pa_,lambda s:_fs(wa,s))
       if not X:_rk(wb,sb_,sb,pb_,lambda s:_fs(wb,s))
       continue
      _rk(wa,(ac,)+sa[1:],sb,pp,lambda s:_fp(wa,wb,s))
     if not X and Br(oa):_rk(wa,(oa,)+sa[1:],sb,pa_,lambda s:_fs(wa,s))
     if not X and Br(ob):_rk(wb,(ob,)+sb_[1:],sb,pb_,lambda s:_fs(wb,s))
    if X:break
   if pp and not X:_fp(wa,wb,pp)
   if pa_ and not X:_fs(wa,pa_)
   if pb_ and not X:_fs(wb,pb_)
   if X:break
  if X:break
 if cp:v.ops+=1
 mm=0
 if chk and not X:
  Rk=[(ix,W5(X7(Q,e5,pc[0],pc[1],pc[2])))for ix,pc in en(_S)for e5,_ in X8(h0,pc)]
  if sorted(ak)!=sorted(Rk):mm=1
 return ak,v.ops-o0,(1 if X else 0),mm,cd
def _vh():
 G=random.Random(_HS);v=_WR();ts=mm=cd=0
 for blk in rg(48):
  Q,_,_,_=_shc(_IV,[G.getrandbits(32)for _ in R6],R8)
  ak,_,_,m,d=_h4(Q,_MD,v,1,blk<4);ts+=min(len(ak),4095);mm+=m;cd+=d
 return mm+cd,ts,round(v.ops/max(1,ts),3)
def _zh(v,t,w=256,b=0):
 if w<2:return[b]
 h=w//2;l=v.B(t,(1<<h)-1);u=v.R(t,h)
 return(_zh(v,l,h,b)if v.Br(l)else[])+(_zh(v,u,h,b+h)if v.Br(u)else[])
def _vz():
 m=0
 for i in rg(256):v=_WR();m=max(m,v.ops if _zh(v,1<<i)==[i]else 999)
 return m
def _vr(G):
 V=_WR();A,S,B,L,R,Br,Ld=V.A,V.S,V.B,V.L,V.R,V.Br,V.Ld;RNK,CLD=262144,294912;pl={}
 for i,u in en(G.aI(5000)):
  k23=u&8388607;h=k23&2097151;ka=(k23>>21)|(((k23>>8)&8191)<<5)|((k23&255)<<18)
  if h not in pl:pl[h]=(k23>>21,i%14336,ka)
 sh=sorted(pl.keys());wbs=[0]*8192
 for h in sh:wbs[h>>8]|=(1<<(h&255))
 for wi,wv in en(wbs):
  if wv:V.mem[wi<<5]=wv
 cum=0;rnk=[0]*8192
 for wi in rg(8192):rnk[wi]=cum;cum+=wbs[wi].bit_count()
 for i in rg(0,8192,8):V.mem[RNK+((i>>3)<<5)]=sum(rnk[i+j]<<(32*j)for j in R8_)
 for ix,h in en(sh):
  rem,gid,_=pl[h];ad=CLD+((ix>>4)<<5);V.mem[ad]=V.mem.get(ad,0)|(((gid<<2)|rem)<<((ix&15)<<4))
 def prb(ka):
  ad=B(ka,262112);w=Ld(ad);m1=L(1,R(ka,18))
  if not Br(B(w,m1)):return -1
  x=B(w,S(m1,1));x=S(x,B(R(x,1),M55));x=A(B(x,M33),B(R(x,2),M33));x=B(A(x,R(x,4)),M0F)
  for hn in(8,16,32,64,128):x=A(x,R(x,hn))
  rw=Ld(A(RNK,B(R(ad,3),32736)));ix=A(R(rw,B(ad,224)),B(x,255));cw=Ld(A(CLD,B(L(ix,1),524256)));er=R(cw,L(B(ix,15),4))
  if Br(B(V.X(er,ka),3)):return -1
  return B(R(er,2),16383)
 mm=0;ms,fs,os_=set(),set(),set()
 for h,(rem,gid,ka)in list(pl.items())[:400]:
  o0=V.ops;g=prb(ka);os_.add(V.ops-o0)
  mm+=g!=gid
 for u in G.aI(800):
  k23=u&8388607;h=k23&2097151;ka=(k23>>21)|(((k23>>8)&8191)<<5)|((k23&255)<<18);o0=V.ops;g=prb(ka);d=V.ops-o0
  if h not in pl:
   mm+=g!=-1
   ms.add(d)
  elif pl[h][0]==(k23>>21):
   mm+=g!=pl[h][1]
   os_.add(d)
  else:
   mm+=g!=-1
   fs.add(d)
 return mm,max(ms),max(fs,default=0),max(os_)
def _vpr():
 V=_WR();RB=964608;wo=ro=RB;pw=c=st=ld=0;ho=[]
 for x in rg(400):
  pw=V.O(pw,V.L(x,c<<5))if c else x;c+=1
  if c==8:o0=V.ops;V.St(wo,pw);wo=V.O(RB,V.B(V.A(wo,32),2016));st+=V.ops-o0;pw=c=0
  if x%128==127:o0=V.ops;W=[V.Ld(ro)]+[V.Ld(V.A(ro,32*r))for r in rg(1,16)];ro=V.O(RB,V.B(V.A(ro,512),1536));ld+=V.ops-o0;ho+=[(W[r]>>(32*k))&_3 for r in R6 for k in R8_]
 assert st==200 and ld==102 and ho==list(rg(384))
def _cr(V,bs,h=1):
 vs=[x for x in bs if not _ic(x)];o=sum(1 for x in bs if _ic(x)and x.v);ca=[C1]*(o>>1)if h else[]
 while len(vs)>=3:
  s,co=f1(V,(vs.pop(),vs.pop(),vs.pop()),0,h if not(vs or(o&1))else 1);vs.append(s)
  if h and not(_ic(co)and not co.v):ca.append(co)
 s,co=f1(V,vs,o&1,h)
 if h and not(_ic(co)and not co.v):ca.append(co)
 return s,ca
def _vc(G,ne=0):
 CX,CM,n2,q3,e3=_A[10]^_A[9],(_A[8]-(_A[10]&_A[9]))&_3,(-_A[9])&_3,_A[10],_E[6];d3,cb=(_Q[6]-e3)&_3,sum(1<<b for b in _CB);ME=sum(_3<<(64*k)for k in rg(4));MO=ME<<32;M6=(1<<64)-1
 def _sc(z,ba,vv,cx):
  e4,s4=(z+_C4_)&_3,s1((z+_C4K)&_3);u4=e4^135168;Rf=[]
  for m in R6:
   if not _B(vv,m):continue
   Z5=ba|_CF_[m];v5=(Z5+_A[8]-S0(z)-maj(z,q3,_A[9]))&_3;v6=(_C6K+S1(v5)+ch(v5,e4,e3)+s4+cx)&_3;a6=(v6+n2+S0(Z5)+maj(Z5,z,q3))&_3;ep,u6=(v6+_D6)&_3,(a6+4)&_3
   if((_Q[6]+S1(ep)+ch(ep,v5^512,u4)+S0(u6)+maj(u6,(Z5+_AF)&_3,z)-e3-S1(v6)-ch(v6,v5,e4)-S0(a6)-maj(a6,Z5,z))&_3)==0:Rf.append(m)
  return Rf
 def _run(hs):
  V=_WR();A,S,B,O,X,N,L,R,Br,Ld,St=V.A,V.S,V.B,V.O,V.X,V.N,V.L,V.R,V.Br,V.Ld,V.St;sl=[];o_=979968
  for n in(32,22,30,32,32,32,32,16,32,30,32,32,32,32,32,30,30,32,32):sl.append(o_);o_+=n*32
  g=lambda s,i:Ld(sl[s]+(i<<5));p=lambda s,i,v:St(sl[s]+(i<<5),_uw(v));nv=lambda x,c:N(x)if c else x;r0=lambda r,i:X(X(r[(i+2)&31],r[(i+13)&31]),r[(i+22)&31]);r1=lambda r,i:X(X(r[(i+6)&31],r[(i+11)&31]),r[(i+25)&31]);g0=lambda s,i:X(X(g(s,(i+2)&31),g(s,(i+13)&31)),g(s,(i+22)&31));g1=lambda s,i:X(X(g(s,(i+6)&31),g(s,(i+11)&31)),g(s,(i+25)&31))
  for k,(z,ba,vm,_,_)in en(hs):a=774144+((k>>2)<<5);V.mem[a]=V.mem.get(a,0)|((z|(ba<<32))<<((k&3)<<6));a2=888832+((k>>4)<<5);V.mem[a2]=V.mem.get(a2,0)|(vm<<((k&15)<<4))
  t0=V.ops
  for i in rg(0,256,2):
   e=[O(O(hs[i+k][3],L(i+k,38)),O(L(hs[i+k][4],64),(((i+k)&127)<<96)|((i+k)<<103)))for k in(0,1)];St(975872+((i>>1)<<5),O(e[0],L(e[1],128)))
  for rl in rg(0,16,2):
   AE=[0]*4;AO=[0]*4;WC=[0]*4;WV=[0,0]
   for c in R8_:
    sh=c<<5;s6=(c>>1)<<6
    for h1 in(0,1):
     qw=Ld(975872+((((c<<5)|rl|(h1<<4))>>1)<<5))
     for k in(0,1):
      j=(h1<<1)|k;e=R(qw,128)if k else qw;u6=R(e,32);ab=B(R(Ld(A(774144,B(R(u6,3),131040))),B(u6,192)),M6);vm=B(R(Ld(A(888832,B(R(u6,5),32736))),B(R(u6,2),240)),65535);cx=B(e,_3)
      if c&1:AO[j]=O(AO[j],L(ab,s6))if c>1 else ab
      else:AE[j]=O(AE[j],L(ab,s6))if c else ab
      WC[j]=O(WC[j],L(cx,sh))if c else cx;vs_=sh+(h1<<4);WV[k]=O(WV[k],L(vm,vs_))if vs_ else vm
   for j,r_ in((0,rl),(1,rl+1),(2,rl+16),(3,rl+17)):ae_,ao_=AE[j],AO[j];p(8,r_,O(B(ae_,ME),L(B(ao_,ME),32)));p(0,r_,O(B(R(ae_,32),ME),B(ao_,MO)));p(4,r_,WC[j])
   p(7,rl,WV[0]);p(7,rl+1,WV[1])
  for s_ in(8,0,4):
   for i,w in en(X9(V,[g(s_,i)for i in R3],32)):p(s_,i,w)
  W=[g(7,i)for i in R6]
  for s in rg(4):
   d=1<<s;nM=_BM[s]
   for q in rg(0,16,2*d):
    for k in rg(d):i,j=q+k,q+k+d;a,b=W[i],W[j];t=B(X(R(a,d),b),nM);W[i]=X(a,L(t,d));W[j]=X(b,t)
  for i,w in en(W):p(7,i,w)
  del W;Zr=[g(8,i)for i in R3];ce=cc=cn=C0;c5c=[];cm2=(CM+2)&_3
  for i in R3:
   h_=int(i<31);e4,ce=f1(V,(Zr[i],ce),_B(_C4_,i),h_);ev=_uw(e4)
   if i>=2:p(2,i-2,ev)
   p(3,i,nv(ev,_B(e3,i)));p(10,i,nv(Zr[i],_B(q3,i)));ti,cc=f1(V,(Zr[i],cc),_B(_C4K,i),h_);p(11,i,ti);c5i,c5c=_cr(V,[N(r0(Zr,i)),N(Zr[i])if _B(CX,i)else C1,C1 if _B(cm2,i)else C0]+c5c,h_);p(13 if i<10 else 1,i if i<10 else i-10,c5i);nmi,cn=f1(V,(Zr[i]if _B(q3,i)else C0,cn),_B(n2,i),h_);p(12,i,nmi)
  for i in rg(2,32):bi=g(0,i);p(15,i-2,B(bi,Zr[i]));p(16,i-2,X(bi,Zr[i]))
  for b2,sg in((0,17),(1,18)):
   c=C0
   for i in rg(16,32):p5,c=f1(V,(C1 if(i==20 and b2)else g(0,i),c),_B(_AF,i),i<31);pv=_uw(p5);p(sg,i-16,B(pv,Zr[i]));p(sg,i,X(pv,Zr[i]))
  Z4={b:Zr[b]for b in _CB};del Zr;Y4={b:g(10,b)for b in _CB};Tr=[g(11,i)for i in R3];kpc=[]
  for i in R3:t_=X(Tr[(i+17)&31],Tr[(i+19)&31]);ki,kpc=_cr(V,[X(t_,Tr[i+10])if i<22 else t_,g(4,i),C1 if _B(_C6K,i)else C0]+kpc,int(i<31));p(4,i,ki)
  del Tr;Br_=[g(0,i)for i in R3];cnb=c10=C0
  for i in R3:
   p(6,i,r0(Br_,i));ni,cnb=f1(V,(g(12,i),C0 if i in _CB else B(Br_[i],g(10,i)),cnb),0,i<31);p(5,i,ni)
   if i<10:
    s,c10=f1(V,(Br_[i],g(13,i),c10),0,1);sv=_uw(s);p(8,i,sv)
    if i>=2:p(9,i-2,X(sv,g(2,i-2)))
  c10=_uw(c10);del Br_;hf=[[]for _ in rg(256)]
  def _e5(lo,hi,bi,cc):
   for i in rg(lo,hi):si,cc=f1(V,(C1 if(i==lo and bi)else g(0,i),g(1,i-10),cc),0,i<31);sv=_uw(si);p(8,i,sv);p(9,i-2,X(sv,g(2,i-2)))
   return _uw(cc)
  for b10 in(0,1):
   c11=_e5(10,11,b10,c10)
   for b11 in(0,1):
    c20=_e5(11,20,b11,c11)
    for b20 in(0,1):
     _e5(20,32,b20,c20);m0=b10|(b11<<1)|(b20<<2);cm0=_CF_[m0];sg=18 if b20 else 17;Er=[g(8,i)for i in R3];k0=[];k1=[]
     for i in R3:
      h_=int(i<31);s1i,x4i,kpi=r1(Er,i),g(3,i),g(4,i);ch0=nv(B(Er[i],x4i),_B(e3,i))
      if i<6:
       e60,k0=_cr(V,[kpi,s1i,ch0]+k0,1);p(10,i,e60);p(11,i,e60)
       if i==5:k1=list(k0)
      elif i in(6,20,25,31):
       e60,k0=_cr(V,[kpi,s1i,ch0]+k0,h_);p(10,i,e60);e61,k1=_cr(V,[kpi,nv(s1i,i!=31),nv(B(N(Er[31]),x4i),_B(e3,31))if i==31 else ch0]+k1,h_);p(11,i,e61)
      else:hsb,hcb=f1(V,(kpi,s1i,ch0),0,1);e60,k0=_cr(V,[hsb]+k0,1);k0.append(hcb);p(10,i,e60);e61,k1=_cr(V,[hsb]+k1,1);k1.append(hcb);p(11,i,e61)
     del Er;s0c=S0(cm0);k0=[];k1=[]
     for i in R3:
      h_=int(i<31);nbi,s0i=g(5,i),nv(g(6,i),_B(s0c,i));y4i=Y4[i]if _B(cm0,i)else C0
      if i<6:
       q60,k0=_cr(V,[g(10,i),nbi,s0i,y4i]+k0,1);p(12,i,q60);p(13,i,q60)
       if i==5:k1=list(k0)
      elif i in(9,18,29,31):
       q60,k0=_cr(V,[g(10,i),nbi,s0i,y4i]+k0,h_);p(12,i,q60);q61,k1=_cr(V,[g(11,i),nbi,nv(s0i,i!=31),Y4[31]if i==31 else y4i]+k1,h_);p(13,i,q61)
      else:hsb,hcb=f1(V,(nbi,s0i,y4i),0,1);hc_=[]if(_ic(hcb)and not hcb.v)else[hcb];q60,k0=_cr(V,[g(10,i),hsb]+k0,1);k0+=hc_;p(12,i,q60);q61,k1=_cr(V,[g(11,i),hsb]+k1,1);k1+=hc_;p(13,i,q61)
     for b31,sE,sQ in((0,10,12),(1,11,13)):
      m=m0|(b31<<3);vm_=g(7,m)
      if not ne and not Br(vm_):continue
      cm=_CF_[m];mj=lambda q,i:O(q,Z4[i])if _B(cm,i)else O(g(15,i-2),B(q,g(16,i-2)));c=C1
      for i in rg(2,32):qp,c=f1(V,(g(sQ,i),c),0,i<31);p(14,i,qp)
      e2=[0]*30;c=C0
      for i in rg(2,32):e2[i-2],c=f1(V,(g(sE,i),c),_B(_D6,i),i<31)
      Q_=lambda j:g(sQ if j<2 else 14,j);E_=lambda j:g(sE,j)if j<2 else e2[j-2];kL=[];kR=[];bad=C0;hv=0
      for i in R3:
       h_=int(i<31);bL=[g1(sE,i),g0(sQ,i)]+kL;bR=[X(X(E_(i+6&31),E_(i+11&31)),E_(i+25&31)),X(X(Q_(i+2&31),Q_(i+13&31)),Q_(i+22&31)),C1 if _B(d3,i)else C0]+kR
       if i>=2:
        e4,d5,q6,qp=g(2,i-2),nv(g(9,i-2),i==31 and b31),g(sQ,i),g(14,i)
        bL+=[X(e4,B(g(sE,i),d5)),mj(q6,i)]
        bR+=[X(nv(e4,_B(135168,i)),B(e2[i-2],nv(d5,_B(135680,i)))),mj(qp,i)if i<16 else(O(X(Z4[31],g(sg,i-16)),B(qp,N(g(sg,i))))if(i==31 and b31)else O(g(sg,i-16),B(qp,g(sg,i))))]
       li,kL=_cr(V,bL,h_);ri,kR=_cr(V,bR,h_);bad=_ot(V,bad,_xt(V,li,ri))if i else _xt(V,li,ri)
       if i==31 or(not ne and i in(5,7,9,11,14,19)):
        hv=_uw(_as(V,_nt(V,bad),vm_))
        if h_ and not Br(hv):break
      del e2
      if Br(hv):
       for ln in _zh(V,hv):hf[ln].append(m)
  return sum(1 for i,h in en(hs)if sorted(hf[i])!=_sc(*h[:4])),V.ops-t0,sum(len(x)for x in hf),V
 at,bt,vm14=_TC;hs0=[(G.u32(),G.u32()&~cb,G.u32()&65535,G.u32(),G.u32())for _ in rg(256)];m0,o0,_,_=_run(hs0)
 if ne:return m0,o0,0
 hs1=list(hs0);hs1[0]=(at,bt,vm14,0xC2F3659D,G.u32());bc,_=Q0(GP[0],GP[1]);gb=GP[1]&~cb;gv=(1<<sum(_B(GP[1],b)<<i for i,b in en(_CB)))|1365
 for j,cx in en(list(bc.keys())[:57]):hs1[j+1]=(GP[0],gb,gv,cx,G.u32())
 m1,o1,fc,V1=_run(hs1);oH=V1.ops;A,S,B,O,X,L,R,Ld=V1.A,V1.S,V1.B,V1.O,V1.X,V1.L,V1.R,V1.Ld;ln=1;qw=Ld(A(975872,L(R(ln,1),5)));ew=R(qw,128)if B(ln,1)else qw;u6=R(ew,32);cx,e5h=B(ew,_3),B(R(ew,64),_3);ab=R(Ld(A(774144,B(R(u6,3),131040))),B(u6,192));z,ba=B(ab,_3),B(R(ab,32),_3);Z5,aB=O(ba,_CF_[4]),B(A(z,_C4_),_3)
 v5=B(S(S(A(Z5,CM),_rk2(V1,z,2,13,22)),B(z,CX)),_3);v6=B(A(A(A(_C6K,_rk2(V1,v5,6,11,25)),X(e3,B(v5,X(aB,e3)))),A(B(_rk2(V1,B(A(z,_C4K),_3),17,19,10,1),_3),cx)),_3);a6=B(A(A(v6,n2),A(_rk2(V1,Z5,2,13,22),O(B(Z5,z),B(q3,X(Z5,z))))),_3);ho=V1.ops-oH
 assert z==hs1[1][0]and ba==hs1[1][1]and cx==hs1[1][3]and e5h==hs1[1][4]and fc>=58 and o0<42501and o1<46001 and ho<=74
 _vpr()
 return m0+m1,o0,ho
def _v8(G):
 V=_WR();A,S,B,O,X,Br=V.A,V.S,V.B,V.O,V.X,V.Br;S0k=lambda x:_rk2(V,x,2,13,22);S1k=lambda x:_rk2(V,x,6,11,25);S0a=lambda x:S0k(B(x,_3));S1a=lambda x:S1k(B(x,_3));fs0=lambda x:_rk2(V,B(x,_3),7,18,3,1);fs1=lambda x:_rk2(V,B(x,_3),17,19,10,1);cK=lambda x,y,z:X(z,B(x,X(y,z)));mj=lambda x,y,z:O(B(x,y),B(z,X(x,y)))
 def ker(Q,e5,pc,Z4,Z5,aB,v5,a6,v6):
  q1c=pc[3];aq=pc[11];a1=A(e5,q1c);a0=A(S(V0_,B(e5,_M8^_E[0])),B(a1,K1));p0=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p0,X(Q[1],Q[2])))));pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p0))));e1=A(D1,Q[2]);w2=S(S(S(S(S(A2_,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),S1a(e1)),cK(e1,e0,Q[4]));xq_=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq)
  tq_=A(A(S1k(v6),X(aB,B(v6,DV))),xq_);z7=A(A(tq_,A(S0k(a6),B(a6,KB_))),CZ)
  if Br(B(X(mj(z7,a6,Z5),mj(z7,A(a6,4),ZP_)),_3)):return False
  ep6=B(A(v6,_D6),_3);u7=A(A(A(S1k(ep6),X(E4_,B(ep6,DKE))),xq_),CU);v7=A(tq_,CV);de_=B(S(A(A(CD,S1a(u7)),cK(u7,ep6,U5)),A(S1a(v7),cK(v7,v6,v5))),_3)
  return not Br(de_)
 Z4,Z5=0x678A36D0,0x5E28A3C8;B5=(Z5+_AF)&_3;pc=_S[0];aB=(Z4+_A[7]-S0(_A[10])-maj(_A[10],_A[9],_A[8]))&_3;v5=(Z5+_A[8]-S0(Z4)-maj(Z4,_A[10],_A[9]))&_3;rej,pas=set(),set();mm=0;X5=V.S(V.S(v5,(_A[8]+_E[4]+_K[15])&_3),V.A(S1k(aB),cK(aB,_E[6],_E[5])));F1=fs1(X5)
 V0_,K1,A2_=_D2[0];DV=v5^aB;KB_=Z5^Z4;K2_=Z5&Z4;E4_=aB^135168;U5=v5^512;DKE=U5^E4_;CD=(E4_-aB)&_M8;ZP_=(Z5+_AF)&_M8;K7_=(_E[6]+_K[17])&_3;KP=(_Q[6]+_K[17])&_3;CX=(F1-_K[1])&_M8;CZ=(K7_+CX+K2_)&_M8;CV=(_A[10]+K7_+CX)&_M8;CU=(KP+_P[10]+CX)&_M8
 for _ in rg(128):
  Q=G.aI(8);e5=(G.u32()&(~_F7&_3))|_EF;a1=(e5+pc[3])&_3;e4=(pc[4]-ch(_E[0],pc[0],e5))&_3;a0=(e4+pc[5]+maj(_A[0],pc[1],a1))&_3;e3=(_A[0]+Q[0]-S0(pc[1])-maj(pc[1],a1,a0))&_3;w7=(_E[0]-_A[0]-e3-S1(pc[0])-ch(pc[0],e5,e4)-_K[7])&_3;m1,mp=_rp(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],Z4,Z5);_,_,aa,ea=_shc(Q,m1,R8);_,_,ab,eb=_shc(Q,mp,R8);a6,v6=aa[20],ea[20]
  o0=V.ops;g=ker(Q,e5,pc,Z4,Z5,aB,v5,a6,v6);d=V.ops-o0;rm=(maj(aa[21],a6,Z5)==maj(aa[21],(a6+4)&_3,B5));(pas if rm else rej).add(d);rd=(((aB^135168)-aB+S1(eb[21])-S1(ea[21])+ch(eb[21],(v6+_D6)&_3,v5^512)-ch(ea[21],v6,v5))&_3)==0
  if g!=(rm and rd):mm+=1
 return mm,max(rej),max(pas)
def _cl():
 T=Dc(1<<32);Cr=Dc(_CF);L2=Dc(2).ln();SQ=Dc("2425.0");q19=Dc("0.015460");qt=Dc("2.61398e-11");Mu=Dc("0.49683");ws=Dc("1.0004");ps=(SQ/T)*q19*qt;Ns=Mu/ps;ops=Dc("28.34")+Dc("0.00")+(Dc(6)+Dc("0.114382")*Dc("40.51"))+(Dc("0.028635")*Dc("166.015625")+Dc("0.821319")+Dc("0.006399")*Dc("106.0"))+Dc("0.006399")*Dc("149.48")+Dc("0.015")+Dc("0.375");ptc=Dc(2)**Dc(_PD)
 def sc(os_=ops,pm=Dc(1),po=None):
  pt=(Dc(2)**Dc(po))if po is not None else ptc
  return float(((Ns/pm)*os_*ws/Cr+pt).ln()/L2)
 pr=((Ns*ops*ws/Cr+ptc).ln()/L2);prim=float(((pr*Dc(100000)).to_integral_value(rounding="ROUND_CEILING"))/Dc(100000));h6tc=(Dc(52300)*Dc(3600)*Dc("2.8e9")*Dc(8))/Cr;ppt=(Dc("2446.8465")/T)*Dc("0.015530")*Dc("2.736491e-11");pe=float(((Dc("0.4945")/ppt)*Dc("49.50")/Cr+h6tc).ln()/L2)
 Mb=float(Ns)/209.33;hw=2.0*Mb*((0.0004*209.33*float(ops))/500000.0)**2;hy=2.0*Mb*((0.0003*209.33)/4095.0)**2
 return {"peak_ram_bytes":PB,"memory_log2_bytes":19.9958,"preprocessing_log2":float(_PD),"ops_per_sol":float(ops),"primary_time_log2":prim,"primary_scalar_score":prim,"sens_point_est":round(pe,5),"sens_2x_hot_np":round(sc(ops+Dc("28.34")),5),"sens_scalar_nobitslice":round(sc(ops+Dc("116.0")),5),"sens_adverse_h3_m0p5b":round(sc(ops,Dc(2)**Dc("-0.5")),5),"sens_adverse_h3_m1p0b":round(sc(ops,Dc("0.5")),5),"sens_pre_58p17":round(sc(ops,Dc(1),"58.17"),5),"sens_zero_enrichment":round(sc(ops,Dc("1488")/SQ),5),"h_work_exp_log10":round(math.log10(hw),3),"h_yield_exp_log10":round(math.log10(hy),3),"p_succ_bonferroni_lb":round(float(Dc(1)-(-(Mu*Dc("0.9952")*Dc("0.9997"))).exp()),6),}
def _dc():
 if tuple((_E[r-7]-_A[r-7]-_E[r-11]-S1(_E[r-8])-ch(_E[r-8],_E[r-9],_E[r-10])-_K[r])&_3 for r in(11,12,13))!=(0x747559FC,0x990A7AF6,0x9DD8E59F):return 0
 if not all(((s0((w-4)&_3)-s0(w))&_3)==((_ND-_WD)&_3)for w in _W8):return 0
 d8=((_Q[1]-_E[1])-(_P[1]-_A[1])-(S1(_Q[0])-S1(_E[0]))+4)&_3;dp=[set()for _ in rg(33)];dp[32]={0,1}
 for i in rg(31,-1,-1):
  x,xp,y,ti=_B(_E[0],i),_B(_Q[0],i),_B(432856834,i),_B(d8,i)
  for c in(0,1):
   for z in(0,1):
    s=(y if x else z)+ti+c
    if(s&1)==(y if xp else z)and(s>>1)in dp[i+1]:dp[i].add(c)
 m0=m1=0;rc={0}
 for i in R3:
  x,xp,y,ti=_B(_E[0],i),_B(_Q[0],i),_B(432856834,i),_B(d8,i);o=[0,0];nr=set()
  for c in rc:
   for z in(0,1):
    s=(y if x else z)+ti+c
    if(s&1)==(y if xp else z)and(s>>1)in dp[i+1]:nr.add(s>>1);o[z]=1
  m0|=(not o[1])<<i;m1|=(not o[0])<<i;rc=nr
 if(m0|m1)!=_F7 or m1!=_EF:return 0
 for v in R3:
  ti,hi,j=_B(v,4),_B(v,3),v&7;dt=j+(hi<<31)+(ti<<13)
  if(((432856834+dt)&_3)-((0xC2745B13+dt)&_3))&_3!=((432856834-0xC2745B13)&_3)or((s0((0x8E7ED88F-j+(hi<<31)-(ti<<13))&_3)-s0(((0x8E7ED88F-j+(hi<<31)-(ti<<13))&_3)+DD&_3))&_3)!=(_TT2 if ti else _TT1):return 0
 for r in _SM("v7der",1).u32s(32):
  w=(r&~_VM&_3)|_VV
  for a,b,t_ in((20,5,1),(23,8,0),(24,13,0)):w^=((_B(w,a)^_B(w,b)^t_)<<b)
  if((s0((w+_WD)&_3)-s0(w))&_3)!=((-4)&_3):return 0
 return 1
def _br(cbs,ns=16,nlc=239616):
 z2,z3,aH=_A[9],_A[10],_E[6];recs=[];cp=[]
 for gid,(Z4,base,V)in en(cbs):
  aB,aj,_,_=_a5(Z4,0);ep4,s4_,t215=aB^135168,s1(aj),(S0(Z4)+maj(Z4,z3,z2))&_3;cmap={};cs=[]
  for m in R6:
   if not _B(V,m):continue
   Z5=base|_CF_[m];v5=(Z5+_A[8]-t215)&_3;px=(_C6K+S1(v5)+ch(v5,aB,aH)+s4_)&_3;qx=(px-z2+S0(Z5)+maj(Z5,Z4,z3))&_3;cs.append((Z5,(Z5+_AF)&_3,v5,v5^512,px,qx));bc,_=Q0(Z4,Z5)
   for cx,st in bc.items():
    ct=Q2(st,ns)
    if ct:k=gk(cx);cmap[k]=cmap.get(k,0)+ct
  cp.append((Z4,aB,ep4,cs))
  for k,sc in cmap.items():recs.append((sc,gid,k))
 recs.sort(key=lambda x:(-x[0],x[1],x[2]));tb={}
 for sc,gid,k in recs:
  if len(tb)>=nlc:break
  h=(k^(k>>21))&2097151
  if h not in tb:tb[h]=(gid<<2)|(k>>21)
 return tb,cp
def _rc(tb,cp,bls,rd=R8,icv=False):
 z3,ap13,aH,ep13=_A[10],_P[10],_E[6],_Q[6]
 for blk in bls:
  Q=blk if icv else _shc(_IV,blk,rd)[0]
  for pc in _S:
   for e5,w7 in X8(Q[0],pc):
    cx=X7(Q,e5,pc[0],pc[1],pc[2]);k=W5(cx);h=(((k>>5)&8191)<<8)|(k>>18);ent=tb.get(h)
    if ent is None or(ent&3)!=(k&3):continue
    Z4,aB,ep4,cs=cp[ent>>2]
    for Z5,B5,v5,u5,px,qx in cs:
     v6=(px+cx)&_3;a6=(qx+cx)&_3;ep6=(v6+_D6)&_3;u6=(a6+4)&_3;t7_=(aH+S1(v6)+ch(v6,v5,aB)+_K[17])&_3;p7_=(ep13+S1(ep6)+ch(ep6,u5,ep4)+_K[17])&_3;t2_=(S0(a6)+maj(a6,Z5,Z4))&_3;p2__=(S0(u6)+maj(u6,B5,Z4))&_3
     if((p7_+p2__-t7_-t2_)&_3):continue
     m1,mp=_rp(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],Z4,Z5);x7=(s1(m1[15])+m1[10]+s0(m1[2])+m1[1])&_3
     z7=(t7_+x7+t2_)&_3;v7=(z3+t7_+x7)&_3;u7=(ap13+p7_+x7)&_3
     if maj(z7,a6,Z5)!=maj(z7,u6,B5):continue
     if(((ep4-aB)+S1(u7)-S1(v7)+ch(u7,ep6,u5)-ch(v7,v6,v5))&_3):continue
     h1,_,_,_=_shc(Q,m1,rd);h2,_,_,_=_shc(Q,mp,rd)
     if h1==h2 and m1!=mp:
      if(ar(aJ(m1),rd,Q)==ar(aJ(mp),rd,Q)if icv else vt(blk,m1,mp,rd)[0]):return(Q if icv else blk,m1,mp)
 return None
def _vs():
 cdr=_dc();V=_WR();Sr=0x517CC1B727220A95;xm=0
 for _ in rg(64):
  Rf=Sr;Rf^=(Rf<<13)&M4;Rf^=Rf>>7;Rf^=(Rf<<17)&M4;t=V.X(Sr,V.B(V.L(Sr,13),M4));t=V.X(t,V.R(t,7));Sr=V.X(t,V.B(V.L(t,17),M4))
  xm+=Sr!=Rf
 vr=_WR();off=0;rok=1
 for _,Sz in _RR:
  if Sz&31:rok=0
  vr.St(off,42405);vr.St(off+Sz-32,23130)
  rok&=(vr.Ld(off)==42405 and vr.Ld(off+Sz-32)==23130)
  off+=Sz
 rok&=off==PB
 gzb=GP[1]&~(sum(1<<b for b in _CB));gz_m=sum(_B(GP[1],b)<<i for i,b in en(_CB));tb,cp=_br([(GP[0],gzb,1<<gz_m)],ns=16);rs=_rc(tb,cp,[_GH],R8,True);e2e_ok=int(rs is not None and rs[1]==_G1 and rs[2]==G1P)
 return {"core_derivation_ok":cdr,"e2e_online_loop_ok":e2e_ok,"mini_rf1_clusters":len(tb),"regions_count":len(_RR),"regions_disjoint_ram_ok":rok,"peak_ram_bytes":PB,"ram_slack_bytes":PB-off,"stage0_static_peak_bytes":524288,"stage2_cube_scratch_bytes":16384,"overlay_bytes":15360,"stage2_max_load_factor":round(1381/2048.0,4),"stage2_xorshift_mism":xm,"stage2_xorshift_ops":V.ops//64,"stage12_comp_log2_ub":round(math.log2((1<<44)/float(_CF)),4),"h6_stage0_comp_log2":round(math.log2(52300*3600*2.8e9*8/float(_CF)),5),"pre_total_allowance_log2":float(_PD),}
_SR1=[0]*32
for _j in R3:
 _col=S1(1<<_j)
 for _b in R3:
  if _B(_col,_b):_SR1[_b]|=1<<_j
def Q9(de,mx):
 ou=[]
 def rec(bit,cin,dx,fm,fv,u):
  if bit==32:ou.append((dx,fm,fv));return
  di=_B(de,bit);ndx=dx|((di^cin)<<bit)
  if di==cin:rec(bit+1,di,ndx,fm,fv,u)
  else:
   pc=(de>>(bit+1))&1 if bit<31 else 0;rec(bit+1,pc,ndx,fm|(1<<bit),fv|(pc<<bit),u)
   if u<mx:rec(bit+1,1-pc,ndx,fm|(1<<bit),fv|((1-pc)<<bit),u+1)
 rec(0,0,0,0,0,0);return ou
def Q5(eq):
 pm=[0]*32;pr=[0]*32;hp=[False]*32
 for m,r in eq:
  while m:
   lb=(m&-m).bit_length()-1
   if hp[lb]:m^=pm[lb];r^=pr[lb]
   else:pm[lb]=m;pr[lb]=r;hp[lb]=True;break
  if m==0 and r!=0:return None
 for p in rg(31,-1,-1):
  if not hp[p]:continue
  for q in rg(p):
   if hp[q] and _B(pm[q],p):pm[q]^=pm[p];pr[q]^=pr[p]
 x0=sum((1<<p)for p in R3 if hp[p]and pr[p])
 return x0,[(1<<f)|sum((1<<p)for p in R3 if hp[p] and _B(pm[p],f))for f in R3 if not hp[f]]
_X6=Q9(_D6,1);_X7=Q9(_D7,0)
def _gf(tb,cm,fm0,fv0,mfb,df):
 for dx,fm,fv in tb:
  if fm0 and(fm&fm0)and((fv&fm0)!=fv0):continue
  yx=S1(dx);cK=cm&~fm&_3;fb=[b for b in R3 if _B(cK,b)]
  if len(fb)>mfb:continue
  ff=fm|fm0|cK
  for ci in rg(1<<len(fb)):
   xr=fv|fv0
   for k,b in en(fb):
    if _B(ci,k):xr|=1<<b
   d=(yx-df(xr,dx))&_3
   if d&1:continue
   v0=d>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&_3:continue
    sl=Q5([(1<<b,_B(xr,b))for b in R3 if _B(ff,b)]+[(_SR1[b],_B(v,b))for b in R3 if _B(yx,b)])
    if sl is not None:yield sl
def Q0(Z4,Z5):
 z2,z3,aH=_A[9],_A[10],_E[6];aB,aj,v5,_=_a5(Z4,Z5);ep4,u5,B5=aB^135168,v5^512,(Z5+_AF)&_3;px=(_C6K+S1(v5)+ch(v5,aB,aH)+s1(aj))&_3;qx=(px-z2+S0(Z5)+maj(Z5,Z4,z3))&_3;p6=(_P[9]+_Q[5]+S1(u5)+ch(u5,ep4,_Q[6])+_K[16]+s1(aj))&_3;q6=(p6-_P[9]+S0(B5)+maj(B5,Z4,_P[10]))&_3
 vok=(((p6-px)&_3)==_D6 and((q6-qx)&_3)==4);qm,da,de=(qx-px)&_3,(_P[10]-z3)&_3,(_Q[6]-aH)&_3;b7=_B(v5,27);ou={}
 for x0,bs in _gf(_X6,135680,1<<27,b7<<27,32,lambda xr,dx:(_D7-da-de-(ch(xr^dx,u5,ep4)-ch(xr,v5,aB)))&_3):
  if len(bs)>18:continue
  x=x0
  for g in rg(1<<len(bs)):
   if g:x^=bs[(g&-g).bit_length()-1]
   a6=(x+qm)&_3;u6=(a6+4)&_3
   if((da-(S0(u6)-S0(a6)+maj(u6,B5,Z4)-maj(a6,Z5,Z4)))&_3)==_D7:
    xp=(x+_D6)&_3
    if((da+de+S1(xp)-S1(x)+ch(xp,u5,ep4)-ch(x,v5,aB))&_3)==_D7:
     cx=(x-px)&_3
     if cx not in ou:ce=(z3+aH+S1(x)+ch(x,v5,aB)+_K[17])&_3;ca=(ce-z3+S0(a6)+maj(a6,Z5,Z4))&_3;ou[cx]=(Z5,B5,a6,u6,v5,u5,x,xp,(ce-ca)&_3,(ca-ce)&_3)
 return ou,vok
def Q2(st,NS):
 Z5,B5,a6,u6,v5,u5,v6,ep6,_,cd=st
 if(~(u6^B5)&~(a6^Z5)&_3)&(u6^a6):return 0
 mf=mv=tt=0
 for b in R3:
  x,y,xp,yp=_B(a6,b),_B(Z5,b),_B(u6,b),_B(B5,b)
  if xp!=yp and x==y:mf|=1<<b;mv|=x<<b
  elif xp==yp and x!=y:mf|=1<<b;mv|=xp<<b
 for x0,bs in _gf(_X7,(v6^ep6)|(v5^u5),0,0,7,lambda xr,dx:(-(DE14+(ch(xr^dx,ep6,u5)-ch(xr,v6,v5))))&_3):
  nb=len(bs);Sr=(0x517CC1B727220A95^x0^((cd<<13)&M4))&M4 or 1;hs=0
  for _ in rg(NS):
   Sr^=(Sr<<13)&M4;Sr^=Sr>>7;Sr^=(Sr<<17)&M4;v7=x0;mk=(Sr>>32)&((1<<nb)-1)
   while mk:k=(mk&-mk).bit_length()-1;mk&=mk-1;v7^=bs[k]
   if((v7+cd)&_3&mf)==mv:hs+=1
  tt+=(hs<<nb)//NS
 return tt
def Q3(st,G,n):
 Z5,B5,a6,u6,v5,u5,v6,ep6,dc_,_=st;dp,du=u6^B5,a6^Z5
 if(~dp&~du&(u6^a6))&_3:return 0.0
 mm=dp^du;mv=(dp&~du&a6)|(~dp&du&u6);inv=_3^mm;h=0
 for r in G.u32s(n):
  v7=(((r&inv)|mv)+dc_)&_3;u7=(v7+_D7)&_3
  if((DE14+S1(u7)-S1(v7)+ch(u7,ep6,u5)-ch(v7,v6,v5))&_3)==0:h+=1
 return(h/n)*(2.0**-bin(mm).count("1"))
def rv(req):
 ei=req["experiment_id"];ou=[]
 for row in req["trials"]:
  t,sd=row["trial"],row["seed"]
  if t==0:
   G=_SR(f"{ei}:t0",sd);h1,w1,a1,e1=_shc(_GH,_G1,37);h2,w2,a2,e2=_shc(_GH,G1P,37);cok=int(h1==h2 and ar(aJ(_G1),37,_GH)==ar(aJ(G1P),37,_GH)and tuple(a1[7:18])==_A and tuple(a2[7:18])==_P and tuple(e1[11:18])==_E and tuple(e2[11:18])==_Q and[i for i in rg(37)if w1[i]!=w2[i]]==[7,8,10,15,23,24]and all(a1[r]==a2[r]and e1[r]==e2[r]for r in rg(28,41)));s25=int(vt(_50,_51,_5P,25)[0]);s24=int(vt(_40,_41,_4P,24)[0])
   b0m,b0o,b0ps=_vb(G);hm,_,hps=_vh();rfm,rfmi,rff,rfo=_vr(G);csm,csb,csh=_vc(G);s18m,_,s18w=_v8(G);zw=_vz();Ok=int(cok and s25 and s24 and b0m==0 and b0o==75520 and hm==0 and rfm==0 and csm==0 and s18m==0 and(hps+b0ps)<28.34 and rfmi==6 and rff<=46 and rfo<=48 and csb<=44000 and csh<=74 and s18w<=161 and zw==32)
   ou.append(TD(t,{"all_checks_ok":Ok,"table5_witness_ok":cok,"std25_and_std24_ok":int(s25 and s24),"bs_block0_mism":b0m,"bs_block0_ops_per_sol":b0ps,"hot_static_mism":hm,"hot_static_ops_per_sol":round(hps+b0ps,3),"rf1_mism":rfm,"rf1_miss_ops":rfmi,"rf1_hit_fail_ops":rff,"rf1_hit_ok_ops":rfo,"cs_cube_mism":csm,"cs_cube_bs_256_ops":csb,"cs_cube_handoff_ops":csh+zw,"step18_abort_mism":s18m,"step18_worst_ops":s18w}))
  elif t==1:ou.append(TD(t,_cl()))
  elif 2<=t<=5:
   G=_SR(f"{ei}:live:{t}",sd);Q,_,_,_=_shc(_IV,G.aI(16),R8);ss_=[];cs_=set();mm=0;Rn=0
   for ix,pc in en(_S):
    for e5,w7 in X8(Q[0],pc):
     cx=X7(Q,e5,pc[0],pc[1],pc[2]);cs_.add(cx);ss_.append(cx)
     if Rn<8:
      m1,mp=_rp(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],GP[0],GP[1]);_,_,aa,ea=_shc(Q,m1,R8);_,_,ab,eb=_shc(Q,mp,R8)
      if not(tuple(aa[7:18])==_A and tuple(ab[7:18])==_P and tuple(ea[11:18])==_E and tuple(eb[11:18])==_Q):mm+=1
      Rn+=1
   ou.append(TD(t,{"live_sols":len(ss_),"live_unique_c16":len(cs_),"e2e_checked":Rn,"e2e_mismatches":mm}))
  elif t==6:ou.append(TD(t,_vs()))
  elif 7<=t<=10:
   G=_SR(f"{ei}:zj:{t}",sd);m0=G.aI(16);Q,_,_,_=_shc(_IV,m0,R8);cs=[X7(Q,e5,pc[0],pc[1],pc[2])for pc in _S for e5,_ in X8(Q[0],pc)];u=len(set(cs));ou.append(TD(t,{"epoch_l_cnt":1,"epoch_sols":len(cs),"epoch_unique_c16":u,"epoch_extra_same_c16":len(cs)-u,"gz_c16_present":0,"bonferroni_ub_per_sol":0.005}))
  else:ou.append(TD(t))
 return ou
def ru(req):
 ei=req["experiment_id"];pk=pn=0
 for Z4,Z5,nl,sc,crc in _CR:
  bc,_=Q0(Z4,Z5);e=sorted((c,Q2(st,16))for c,st in bc.items());e=[(c,n)for c,n in e if n];pn+=len(e);pk+=int(len(e)==nl and sum(n for _,n in e)==sc and zlib.crc32((",".join("%08x:%d"%(c,n)for c,n in e)).encode())==crc)
 af,ag,cv2=_TC;ck2=cvb=cc=0;kf,knf=set(),set()
 for m in R6:
  if not _B(cv2,m):continue
  cc+=1;bc,vok=Q0(af,ag|_CF_[m])
  if not vok:cvb+=1
  ck2+=len(bc)
  for cx in bc:kf.add(gk(cx));knf.add(W7(cx))
 prs=[GP]+[(x[0],x[1])for x in _CT];TN=24;Rk=[];Ur=[];gzc=0
 for pi,(Z4,Z5)in en(prs):
  bc,_=Q0(Z4,Z5);es=[(c,Q2(st,32),st)for c,st in bc.items()];es=[x for x in es if x[1]]
  if pi==0:gzc=int(any(c==11863576 for c,_,_ in es))
  es.sort(key=lambda x:(-x[1],x[0]));Rk.extend(x[2]for x in es[:TN]);Ur.extend(x[2]for x in es[::max(1,len(es)//TN)][:TN])
 ou=[]
 for row in req["trials"]:
  t,sd=row["trial"],row["seed"]
  if t<8:
   G=_SM(f"{ei}:ho:{t}",sd);Qr=[Q3(s,G,512)for s in Rk];Qu=[Q3(s,G,128)for s in Ur];Mr=sum(Qr)/len(Qr);Mu=sum(Qu)/len(Qu)
   ou.append(TD(t,{"cpp_parity_pairs_ok":pk,"cpp_parity_entries":pn,"gz_c16_recovered":gzc,"cube1_valid_corners":cc,"cube1_vmask_bad":cvb,"cube1_kpi_entries":ck2,"cube1_gf2k23_clusters":len(kf),"cube1_nofold_clusters":len(knf),"cube1_fold_saved":len(knf)-len(kf),"cube1_collapse_ratio":round(ck2/len(kf),2),"ranked_entries_audited":len(Rk),"heldout_draws_per_trial":512*len(Rk)+128*len(Ur),"heldout_q18_ranked_e6":round(Mr*1e6,3),"heldout_q18_unranked_e6":round(Mu*1e6,3),"ranked_over_unranked":round(Mr/Mu,3)if Mu>0 else 0.0}))
  else:ou.append(TD(t))
 return ou
def Q6():
 M=[0]*32;I=[1<<j for j in R3]
 for j in R3:
  col=s0(1<<j)
  for r in R3:
   if _B(col,r):M[r]|=1<<j
 for c in R3:
  p=c
  while p<32 and not _B(M[p],c):p+=1
  M[c],M[p]=M[p],M[c];I[c],I[p]=I[p],I[c]
  for r in R3:
   if r!=c and _B(M[r],c):M[r]^=M[c];I[r]^=I[c]
 return tuple(I)
_SI=Q6()
def Z0(y):
 x=0
 for r in R3:
  if((_SI[r]&y).bit_count()&1):x|=1<<r
 return x
def _iQ(e5,w7,e6,a2,w8,aq,Z4,Z5,cx,x7,w1,w3,w4,w5,w6):
 a1=(e5+S0(_A[1])+maj(_A[1],_A[0],a2)-_A[2])&_3;e4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8-ch(_E[0],e6,e5))&_3;a0=(e4+S0(_A[0])-_A[1]+maj(_A[0],a2,a1))&_3;th=(_E[0]-2*_A[0]-S1(e6)-_K[7]+S0(a2)+maj(a2,a1,a0)-ch(e6,e5,e4))&_3;q0=(th-w7)&_3;e7b=(_A[0]+q0-S0(a2)-maj(a2,a1,a0))&_3;e6b=(e6-a2-S1(e5)-ch(e5,e4,e7b)-_K[6]-w6)&_3;q1=(e6b-a2+S0(a1)+maj(a1,a0,q0))&_3
 e5b=(e5-a1-S1(e4)-ch(e4,e7b,e6b)-_K[5]-w5)&_3;q2=(e5b-a1+S0(a0)+maj(a0,q0,q1))&_3;e4b=(e4-a0-S1(e7b)-ch(e7b,e6b,e5b)-_K[4]-w4)&_3;q3=(e4b-a0+S0(q0)+maj(q0,q1,q2))&_3;q4=(e7b-q0-S1(e6b)-ch(e6b,e5b,e4b)-_K[3]-w3)&_3;aB,aj,v5,x5=_a5(Z4,Z5);w9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e6)-_K[9]-e5)&_3;w0=(cx-w9-s0(w1))&_3;w2=Z0((x7-s1(x5)-aq-w1)&_3)
 q5=(e6b-q1-S1(e5b)-ch(e5b,e4b,q4)-_K[2]-w2)&_3;q6=(e5b-q2-S1(e4b)-ch(e4b,q4,q5)-_K[1]-w1)&_3;q7=(e4b-q3-S1(q4)-ch(q4,q5,q6)-_K[0]-w0)&_3;Q=(q0,q1,q2,q3,q4,q5,q6,q7);m1=(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,aq,0x747559FC,0x990A7AF6,0x9DD8E59F,aj,x5);mp=list(m1);mp[7]=(mp[7]+_WD)&_3;mp[8]=(mp[8]-4)&_3;mp[10]=(mp[10]+DD)&_3;mp[15]=(mp[15]+4)&_3
 return Q,m1,tuple(mp)
def rt(req):
 ei=req["experiment_id"];c8=int(all(((s0((w-4)&_3)-s0(w))&_3)==((_ND-_WD)&_3)for w in _W8));tok=int(((s0(_T1)-s0((_T1+DD)&_3))&_3)==_TT1 and((s0(_T2)-s0((_T2+DD)&_3))&_3)==_TT2 and((s1((_Y2+_ND)&_3)-s1(_Y2))&_3)==_TT2 and((s1((_Y1+_ND)&_3)-s1(_Y1))&_3)==_TT1)
 wok=int(_shc(_WQ,_WM,R8)[0]==_shc(_WQ,_WP,R8)[0]and _WM!=_WP and ar(aJ(_WM),R8,_WQ)==ar(aJ(_WP),R8,_WQ));z3,aH=_A[10],_E[6];ts=[]
 for Z4,Z5,cl in[(GP[0],GP[1],(11863576,))]+list(_CT):
  bc,_=Q0(Z4,Z5);aB,aj,v5,x5=_a5(Z4,Z5)
  for cx in cl:
   if cx in bc:ts.append((Z4,Z5,aB,aj,x5,cx,(s1(aj)+cx)&_3,bc[cx]))
 p25,p26=3293184.0/4294967296.0,637534208.0/4294967296.0;ou=[]
 for row in req["trials"]:
  t,sd=row["trial"],row["seed"]
  if t<8:
   G=_SR(f"{ei}:smc:{t}",sd);dp=[]
   for ie in rg(len(ts)):
    Z4,Z5,aB,aj,x5,cx,ao,st=ts[(ie+t*7)%len(ts)];a5_,b5_,a6_,b6_,ac,u5_,e6s,u6_,dc_,_=st;p0_,u0_=b6_^b5_,a6_^a5_
    if(~p0_&~u0_&(b6_^a6_))&_3:continue
    mm=p0_^u0_;mv=(p0_&~u0_&a6_)|(~p0_&u0_&b6_);inv=_3^mm;t7_=(aH+S1(e6s)+ch(e6s,ac,aB)+_K[17])&_3
    for r in G.aI(1536):
     z7=(r&inv)|mv;v7=(z7+dc_)&_3;u7=(v7+_D7)&_3
     if((DE14+S1(u7)-S1(v7)+ch(u7,u6_,u5_)-ch(v7,e6s,ac))&_3)==0:
      x7=(v7-z3-t7_)&_3;pc=_S[G.u32()&127];e5=(G.u32()&~_F7&_3)|_EF;w7=(G.u32()&~_VM&_3)|_VV
      for a,b,t_ in((20,5,1),(23,8,0),(24,13,0)):w7^=((_B(w7,a)^_B(w7,b)^t_)<<b)
      w1=G.u32();dp.append((e5,w7,pc[0],pc[1],pc[2],(pc[7]-e5)&_3,pc[11],Z4,Z5,aB,aj,x5,cx,ao,x7,w1,Z0((x7-s1(x5)-pc[11]-w1)&_3),a6_,z7,ac,u5_,e6s,u6_,v7,u7));break
    if len(dp)>=16:break
   p0=dp[0];q_,b1_,p1_=_iQ(p0[0],p0[1],p0[2],p0[3],p0[4],p0[6],p0[7],p0[8],p0[12],p0[14],p0[15],286331153,572662306,858993459,0x44444444);_,bw,ba,be=_shc(q_,b1_,20);_,bwp,bap,bep=_shc(q_,p1_,20)
   bok=int(bw[16]==p0[13]and bw[17]==p0[14]and bwp[16]==bw[16]and bwp[17]==bw[17]and ba[21]==p0[18]and be[21]==p0[23]and bep[21]==p0[24]and ba[22]==bap[22]and be[22]==bep[22]);r9,r0t,r1t,r2t,pl=3072,32768,12288,24576,len(dp);z9=[];q9=G.aI(r9*2)
   for i in rg(r9):
    p=dp[q9[2*i]%pl];w3=q9[2*i+1];x8=(s1(p[13])+0x747559FC+s0(w3)+p[16])&_3;t1=(p[9]+S1(p[23])+ch(p[23],p[21],p[19])+_K[18]+x8)&_3;v8=(p[7]+t1)&_3;u8=(t1+S0(p[18])+maj(p[18],p[17],p[8]))&_3
    if maj(u8,p[18],(p[17]+4)&_3)==maj(u8,p[18],p[17])and((p[20]-p[19]+ch(v8,p[24],p[22])-ch(v8,p[23],p[21]))&_3)==0:z9.append((p,w3,x8,u8,v8))
   M_=[]
   if z9:
    q0,m9=G.aI(r0t),len(z9)
    for i in rg(r0t):
     p,w3,x8,u8,v8=z9[i%m9];w4=q0[i];x9=(s1(p[14])+0x990A7AF6+s0(w4)+w3)&_3;t1=(p[19]+S1(v8)+ch(v8,p[23],p[21])+_K[19]+x9)&_3;v9=(p[8]+t1)&_3;q9_=(v9+_AF)&_3
     if((p[22]-p[21]+S1(q9_)-S1(v9)+ch(q9_,v8,p[24])-ch(v9,v8,p[23]))&_3)==0:M_.append((p,w3,w4,x8,x9,u8,v8,v9,q9_))
   L_=[]
   if M_:
    q1_,m0=G.aI(r1t),len(M_)
    for i in rg(r1t):
     p,w3,w4,x8,x9,u8,v8,v9,q9_=M_[i%m0];w5=q1_[i];y0=(s1(x8)+0x9DD8E59F+s0(w5)+w4)&_3;ax=(p[17]+p[21]+S1(v9)+ch(v9,v8,p[23])+_K[20]+y0)&_3;qp0=(ax+4)&_3
     if((p[24]-p[23]+S1(qp0)-S1(ax)+ch(qp0,q9_,v8)-ch(ax,v9,v8))&_3)==0:L_.append((p,w3,w4,w5,x8,x9,y0,u8,v8,v9,q9_,ax,qp0))
   j2=j5=j6=hb=fc=0
   if L_:
    q2_,m1_=G.aI(r2t),len(L_)
    for i in rg(r2t):
     p,w3,w4,w5,x8,x9,y0,u8,v8,v9,q9_,ax,qp0=L_[i%m1_];w6=q2_[i];y1=(s1(x9)+p[10]+s0(w6)+w5)&_3;ay=(p[18]+p[23]+S1(ax)+ch(ax,v9,v8)+_K[21]+y1)&_3
     if ch(ay,qp0,q9_)!=ch(ay,ax,v9):continue
     y2=(s1(y0)+p[11]+s0(p[1])+w6)&_3;aA=(u8+v8+S1(ay)+ch(ay,ax,v9)+_K[22]+y2)&_3
     if ch(aA,ay,qp0)!=ch(aA,ay,ax):continue
     j2+=1;y3=(s1(y1)+p[13]+s0(p[4])+p[1])&_3;x3=(s1(y1)+p[13]+s0((p[4]-4)&_3)+((p[1]+_WD)&_3))&_3;y4=(s1(y2)+p[14]+s0(p[5])+p[4])&_3;x4=(s1(y2)+p[14]+s0(p[5])+((p[4]-4)&_3))&_3;k5=(((s1(x3)+x8+s0((p[6]+DD)&_3)+p[5])&_3)==((s1(y3)+x8+s0(p[6])+p[5])&_3));k6=(((s1(x4)+x9+s0(0x747559FC)+((p[6]+DD)&_3))&_3)==((s1(y4)+x9+s0(0x747559FC)+p[6])&_3));j5+=k5;j6+=k6
     if k5 and k6:
      hb+=1;Q_,c1_,P1_=_iQ(p[0],p[1],p[2],p[3],p[4],p[6],p[7],p[8],p[12],p[14],p[15],w3,w4,w5,w6)
      if _shc(Q_,c1_,R8)[0]==_shc(Q_,P1_,R8)[0]and c1_!=P1_:fc+=1
   q20=(len(M_)/r0t)*(len(L_)/r1t)*(j2/r2t)if(M_ and L_ and j2)else 0.0;qt=q20*p25*p26
   ou.append(TD(t,{"cnt8_ok":c8,"tau_t1_t2_ok":tok,"wit_rf1_collision_ok":wok,"bijection_ok":bok,"d19_pool_size":pl,"smc_q19_hits":len(z9),"smc_q19_rate":round(len(z9)/r9,6),"smc_s20_hits":len(M_),"smc_s21_hits":len(L_),"smc_s22_hits":j2,"real_dw25_hits":j5,"real_dw26_hits":j6,"real_dw26_rate":round(j6/j2,5)if j2 else 0.0,"real_joint_hits":hb,"live_sfs_verified":fc,"smc_qtail_ref_log2":round(math.log2(qt),4)if qt>0 else -99.0}))
  else:ou.append(TD(t))
 return ou
def main():
 D={'gz37-v5-rf1-verify':rv,'gz37-v5-rf1-upper-q18':ru,'gz37-v5-rf1-tail':rt};W=lambda o:sys.stdout.write(json.dumps(o,separators=(',',':'))+'\n')
 if len(sys.argv)>1 and sys.argv[1]=='--self-test':
  W({k:D[f'gz37-v5-rf1-{e}']({'experiment_id':f'gz37-v5-rf1-{e}','trials':[{'trial':i,'seed':s+i}for i in rg(n)]})for k,e,s,n in(('verify','verify',100,11),('upper_q18','upper-q18',200,8),('tail','tail',300,8))});return 0
 q=json.loads(sys.stdin.read());W({'schema_version':1,'trials':D[q['experiment_id']](q)});return 0
if __name__=='__main__':raise SystemExit(main())
