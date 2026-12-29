import sys,base64,json,math,zlib,hashlib,struct;from decimal import Decimal as Dc,getcontext;getcontext().prec=80;rg=range;en=enumerate;tu=tuple;rn=round;fl=float;sr=sorted;ls=list;iN=int;lN=len;su=sum;mn=min;mX=max;sT=set;R3=rg(32);R6=rg(16);R0=rg(30);R9=rg(8);_B=lambda x,k:(x>>k)&1;ic=lambda x:type(x)is _C;R8=37;cF=2644;pD="50.5145"
_3=0xFFFFFFFF;SX=0x517CC1B727220A95;K6=(1<<26)-1;RC="ROUND_CEILING";E4=135168;E5=135680;BM=16383;_U=lambda s:struct.unpack(f'>{lN(b:=base64.b85decode(s))//4}I',b);M4=(1<<64)-1;M8=(1<<256)-1;M2=(1<<128)-1;C2=1<<128;pR=[x for x in rg(2,312)if all(x%q for q in rg(2,x))][:64];_K=tu(iN(math.cbrt(x)%1*(1<<32))for x in pR);IV=_U('Y6<3NyJxP2JZ|%HrBC%bQ4Ugnn+0f$AA{MeTj0$Z');gH=_U('&<l@g6lU!MNx`QRd}O~xy@FJszzYn<p*Sa)Um+<i')
dM=lambda m,ds:tu((x+ds.get(i,0))&_3 for i,x in en(m));_G1=_U('y$5ECgFonwXrKO#r6O6{6uE_7?ol|ph&5kG2G!49793CkOly694t}_Zbah$$nF@OLo!I4{SJ(EV!28fU');G1P=dM(_G1,{7:836633152,8:-4,10:163840,15:4})
_50=(0x504C454D,0x4F4E3235,0x4C495645,842019382)+(0,)*11+(1421,);_51=_U('YS>gJ2*8#;PzWhGq8*GB?t}KmdQ6)KQ28<}VjKD0j~Ebv@elTm1WJt~uU}{C+S6^9-|{cvnHhlGI2S(k');r5=dM(_51,{8:0xE203C000,9:503070720,11:0xE7F66000});p4=(0x504C454D,0x4F4E3234,0x4C495645,842019382)+(0,)*11+(2675,)
q4_=_U('XJU7H!F)TYZ1EwkS1osy#OitpqWkbzaSN|+;ZgGAP^11{P1g<l_yrqH70RWw)YZg7L`YdE*+Os<vwy)C');r4=dM(q4_,{8:0x5DFC4000,9:0xA203C000,11:403267584});_A=_U('JE}@^??de7ta8a%vA6%yJwl#4liS@Ri1MuXm7b_om~q=)YB1st+So53')
_P=_U('JE}@^??de7ta8a%vA6%yZy=z1<1s?}DyK1y*)^lInUU+CW3li@(s?~0');_E=_U('K5@cNkh@7hAo8z79ytAE=5Ks*sgy^a!Wx|o');_Q=_U('a8JaK%CCvw$<J{!g{|P5AQ$#HulC25hFA{>');_W8=(370692097,370823169,370954241,371085313);F7=_E[0]^_Q[0];EF=0x8426BD20&F7;VM,VV=0x3E661EC0,105123392
WD,DD,AF,ND=836633152,163840,0xF8010000,134152192;D4,D6,D7=0xFFFDF000,0xFFDFFE24,0xF77FFE00;T1,T2=0x6001FB3F,0x6002033F;_T1,_T2=0x8E7ED88F,243185800;_Y1,_Y2=0x84F60A14,373427019;GP=(0x5BDE5962,0x9B3A6D8A);wQ=_U('tcg-SytSaB&1oW-QP?ZzE&ybwC!&Qxn(&);MGTS4')
wM=_U('kx*Wt9lCbZ>MrHx$rD?iZ{pgdyl;V^<$plfM@%kg78+0i%WBq!j()g^bah$$nF@OLo!I4{PuKH<AXTmV');wP=dM(wM,{7:836633152,8:-4,10:163840,15:4});tC=(0xE7469EE2,0x5DEA02A0,65343);CB=(10,11,20,31);CF=tu(su(_B(m,b)<<CB[b]for b in rg(4))for m in R6);cR_=((0x5BDE5962,0x9B3A6D8A,714,370147328,2243291333),(0xDFC699C2,708091970,693,426639360,3237217904),(0x6FC652C0,241486400,986,543031296,3730748494))
cT=((923891184,4026402048,_U('bUXM(^gH-R6)KbebUXY7qe8sABRaglV?w-s^h5kc')),(3285882210,3664774290,_U('6xx110>Hkt#=yk&Q_2DS)Y5_fg2=+O#>l~R6w-b@')),(1729443282,1005243864,_U('5V$HJVYg+Nkhmrwfv@Tv{io*OEx%J&eXr)7y|3n-')),(3554500160,439536320,_U('D>3~)Y$05KEGb}s>oNR)D>?wcYcc^p>oNU5EGb~X')),(3814562114,4209151168,_U('%{`cuZBH1QUQO519!1m>n>ADu?MD<_A3al&UQN@|')),(4011736818,984262592,_U('4JIPpu@uG?5hfxXtsI{gQ7#@F%`P7tF%-rXZ5*Fg')))
rR=tu((n,k<<10)for n,k in(("rf_bitset",256),("rf_rank_u32",32),("rf_cold_u16",468),("cube_a14_a15",112),("cube_vmask",28),("var_w8_hi",16),("var_w8_mid",16),("var_w8_lo",4),("var_w8_m10",4),("reg_file",2),("table5_advice",4),("swar_ctz_consts",2),("cold_qm_ring",4),("rng_epoch_state",1),("blk0_bs_scratch",24),("c16_bs_scratch",6),("stage2_cube_scratch",1),("huang_dfs_stack",4),("code_binary",24),("pc_rows",13),("cold_q_cx",1),("cold_q_e5",1),("cold_q_meta",1)))
PB=su(Sz for _,Sz in rR);assert PB==1048576;AH,AM,AL,A0,AQ,AS,AW,AC,AR,AB,AX,A5,AT=917504,933888,950272,954368,966656,971776,979968,996352,1005568,988160,1045504,1046528,1047552;TD=lambda t,o=None:{"trial":t,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o is not None else{})}
ah=lambda x,n:((x>>n)|(x<<(32-n)))&_3;S0=lambda x:ah(x,2)^ah(x,13)^ah(x,22);S1=lambda x:ah(x,6)^ah(x,11)^ah(x,25);s0=lambda x:ah(x,7)^ah(x,18)^(x>>3);s1=lambda x:ah(x,17)^ah(x,19)^(x>>10);cH=lambda x,y,z:z^(x&(y^z));Mj=lambda x,y,z:(x&y)|(z&(x|y))
def Sh(b,m,c=R8):
 w=ls(m)+[0]*mX(0,c-16)
 for i in rg(16,c):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&_3
 a=[b[3],b[2],b[1],b[0]]+[0]*c;e=[b[7],b[6],b[5],b[4]]+[0]*c
 for r in rg(c):d=(e[r]+S1(e[r+3])+cH(e[r+3],e[r+2],e[r+1])+_K[r]+w[r])&_3;f=(S0(a[r+3])+Mj(a[r+3],a[r+2],a[r+1]))&_3;e[r+4]=(a[r]+d)&_3;a[r+4]=(d+f)&_3
 return tu([(b[i]+a[c+3-i])&_3 for i in rg(4)]+[(b[4+i]+e[c+3-i])&_3 for i in rg(4)]),w,a,e
def ar(d,e=R8,f=IV):
 g=lN(d)*8;a=bytearray(d)+b"\x80"
 while(lN(a)%64)!=56:a.append(0)
 a+=struct.pack(">Q",g);c=f
 for b in rg(0,lN(a),64):c,_,_,_=Sh(c,struct.unpack(">16I",a[b:b+64]),e)
 return"".join(f"{x:08x}"for x in c)
aJ=lambda w:struct.pack(f">{lN(w)}I",*w)
def vt(c,d,e,b=R8):a,_,_,_=Sh(IV,c,b);f,h,i,j=Sh(a,d,b);k,l,m,n=Sh(a,e,b);g=ar(aJ(c)+aJ(d),b);o=ar(aJ(c)+aJ(e),b);return(f==k and g==o and d!=e),a,f,g,(h,i,j,l,m,n)
class sR:
 def __init__(Z,t,s):Z.t=f"{t}:{s}".encode();Z.c=0
 def aI(Z,n):d=hashlib.shake_256(Z.t+struct.pack(">I",Z.c)).digest(4*n);Z.c+=1;return struct.unpack(f">{n}I",d)
 def u32(Z):return Z.aI(1)[0]
class sM:
 def __init__(Z,t,s):Z.s=iN.from_bytes(hashlib.shake_256(f"{t}:{s}".encode()).digest(8),"big")|1
 def u32s(Z,n):
  o=[];s=Z.s
  for _ in rg(n):s=(s+0x9E3779B97F4A7C15)&M4;z=s;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M4;z=((z^(z>>27))*0x94D049BB133111EB)&M4;o.append((z^(z>>31))&_3)
  Z.s=s;return o
class wR_:
 def __init__(Z,lm=PB):Z.ops=0;Z.mem={};Z.lm=lm;Z.fl=0;Z.fe=0
 def A(Z,a,b):Z.ops+=1;return(a+b)&M8
 def S(Z,a,b):Z.ops+=1;return(a-b)&M8
 def B(Z,a,b):Z.ops+=1;return a&b
 def O(Z,a,b):Z.ops+=1;return a|b
 def X(Z,a,b):Z.ops+=1;return a^b
 def N(Z,a):Z.ops+=1;return a^M8
 def L(Z,a,s):Z.ops+=1;return(a<<s)&M8
 def R(Z,a,s):Z.ops+=1;return a>>s
 def Br(Z,c):Z.ops+=1;return bool(c)
 def rand256(Z,v):Z.ops+=1;return v&M8
 def Ld(Z,a):
  if(a&31)or a<0 or a+32>Z.lm:raise ValueError(a)
  Z.ops+=1;return Z.mem.get(a,0)
 def St(Z,a,v):
  if(a&31)or a<0 or a+32>Z.lm:raise ValueError(a)
  Z.ops+=1;Z.mem[a]=v&M8
_S=[]
for _v in R3:
 _ti,_hi,_j=_B(_v,4),_B(_v,3),_v&7;_e6=(432856834+_j+(_hi<<31)+(_ti<<13))&_3;_a2=(0xC2745B13+_j+(_hi<<31)+(_ti<<13))&_3;_w10=(0x8E7ED88F-_j+(_hi<<31)-(_ti<<13))&_3
 for _w8 in _W8:
  _ca1=(S0(_A[1])+Mj(_A[1],_A[0],_a2)-_A[2])&_3;_ce4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-_w8)&_3;_ca0=(S0(_A[0])-_A[1])&_3;_cth=(_E[0]-2*_A[0]-S1(_e6)-_K[7]+S0(_a2))&_3;_kw9=(_E[2]-_A[2]-S1(_E[1])-cH(_E[1],_E[0],_e6)-_K[9])&_3;_ke4=(_ce4-(_e6&_E[0])+_E[0]+1)&_3;_ka0=(_ca0+(_A[0]&_a2))&_3;_S.append((_e6,_a2,_w8,_ca1,_ce4,_ca0,_cth,_kw9,_ke4,_ka0,_A[0]^_a2,_w10))
D2=[((p[4]+p[5]-(_E[0]&p[0])+(_A[0]&p[1]))&M8,_A[0]^p[1],(p[1]-_K[2])&M8)for p in _S]
def Q1(i):
 m=0
 for p in _S:m|=(p[i]^_S[0][i])
 return m
VE,bE=Q1(0),_S[0][0];V2,bA=Q1(1),_S[0][1];_V1,b1=Q1(3),_S[0][3];V4,_B4=Q1(4),_S[0][4];VK,bK=Q1(8),_S[0][8];VA,bO=Q1(9),_S[0][9];V3,b3=Q1(10),_S[0][10];cC=_S[0][5];CM=tu(su(_B(L,b)<<L for L in rg(256))for b in R9);_P1=tu(65535<<(16*i)for i in R6);_BM=tu(su((1<<b)for b in rg(256)if not((b//(1<<s))&1))for s in rg(5))
_F=tu(b for b in rg(31)if not _B(F7,b));fA={k:CM[i]for i,k in en((0,1,2,3,4,5,8,11))};f3={k:CM[i]for i,k in en((13,14,15,16))};cP={22:13,23:14,24:15,28:16,29:17};M55=iN("55"*32,16);M33=iN("33"*32,16);M0F=iN("0f"*32,16);eI={b:i for i,b in en(_F)};dP=None
def _bw(g,y,U=0):
 H=[0]*(1<<y)
 def i(V,k,W,q,e,c,h,j,l):
  I=_B(EF,k)if _B(F7,k)else 0;X=I if _B(F7,k)else 1;Y,Z,ck,z,m,b,A,n,B,C=_B(q,k),_B(e,k),_B(c,k),_B(h,k),_B(j,k),_B(l,k),_B(_E[0],k),_B(_A[0],k),_B(VM,k),_B(VV,k);J=sT()
  for a in V:
   K,o=a>>7,a&127;c1,ka,c0,ct,cw=o&1,(o>>1)&1,(o>>2)&3,(o>>4)&3,(o>>6)&1
   for D in rg(I,X+1):
    L=D+Y+c1;E=L&1;M=Z+((m if A else D)^1)+ka;N=M&1;O=N+ck+((n&b)|(E&(n|b)))+c0;a0=O&1;P=z+((b&E)|(a0&(b|E)))+((D if m else N)^1)+ct;t0=P&1
    for hk in W:
     Q=t0+(hk^1)+cw;p=Q&1
     if B and p!=C:continue
     f=K
     if k==5:f=(f&6)|p
     elif k==8:f=(f&5)|(p<<1)
     elif k==13:f=(f&3)|(p<<2)
     elif k in(20,23,24):
      r=0 if k==20 else(1 if k==23 else 2)
      if(p^((K>>r)&1))!=(k==20):continue
      f&=~(1<<r)
     J.add((f<<7)|(L>>1)|((M>>1)<<1)|((O>>1)<<2)|((P>>1)<<4)|((Q>>1)<<6))
  return J
 for R,pc in en(_S):
  j,l,_,q,e,c,h=pc[:7];t={82}
  for k in rg(g):
   t=i(t,k,(0,1),q,e,c,h,j,l)
   if not t:break
  if not t:continue
  d={}
  def F(a):
   if a in d:return d[a]
   s={a}
   for k in rg(g+y,32):
    s=i(s,k,(0,1),q,e,c,h,j,l)
    if not s:d[a]=0;return 0
   d[a]=1;return 1
  u={frozenset(t):[0]}
  for w in rg(y):
   k=g+w;S={}
   for G,x in u.items():
    for r in(0,1):
     T=i(G,k,(r,),q,e,c,h,j,l)
     if T:S.setdefault(frozenset(T),[]).extend((v|(1<<w)for v in x)if r else x)
   u=S
   if not u:break
  ob=1<<(R>>2)if U else 1<<R
  for G,x in u.items():
   if any(F(a)for a in G):
    for v in x:H[v]|=ob
 return H
def d4():
 global dP
 if dP is None:dP=(_bw(20,10,0),_bw(13,10,0),_bw(3,10,1),_bw(10,8,0))
 return dP
def f4(h):a,b,d,c=d4();return a[(h>>20)&1023]&b[(h>>13)&1023]&c[(h>>10)&255],d[(h>>3)&1023]
def lp(V):
 a,b,d,c=d4()
 for i in rg(0,1024,2):V.mem[AH+(i<<4)]=a[i]|(a[i+1]<<128);V.mem[AM+(i<<4)]=b[i]|(b[i+1]<<128)
 for i in rg(0,1024,8):V.mem[AL+(i<<2)]=su(d[i+j]<<(32*j)for j in R9)
 for i in rg(0,256,2):V.mem[A0+(i<<4)]=c[i]|(c[i+1]<<128)
def _l4(V,a):
 A,B,L,R,d,c=V.A,V.B,V.L,V.R,V.Br,V.Ld;b=B(B(R(c(A(AH,B(R(a,16),16352))),B(R(a,13),128)),R(c(A(AM,B(R(a,9),16352))),B(R(a,6),128))),M2)
 if not d(b):return 0,0
 b=B(b,R(c(A(A0,B(R(a,6),4064))),B(R(a,3),128)))
 return(b,B(R(c(A(AL,B(R(a,1),4064))),B(L(a,2),224)),_3))if d(b)else(0,0)
def X7(Q,a,d,e,g):
 f=(a+S0(_A[1])+Mj(_A[1],_A[0],e)-_A[2])&_3;h=(_E[1]-_A[1]-S1(_E[0])-_K[8]-g-cH(_E[0],d,a))&_3;b=(h+S0(_A[0])-_A[1]+Mj(_A[0],e,f))&_3;c=(b+Q[3]-S0(Q[0])-Mj(Q[0],Q[1],Q[2]))&_3;i=(f+Q[2]-S0(b)-Mj(b,Q[0],Q[1]))&_3;j=(c-Q[3]-Q[7]-S1(Q[4])-cH(Q[4],Q[5],Q[6])-_K[0])&_3;k=(i-Q[2]-Q[6]-S1(c)-cH(c,Q[4],Q[5])-_K[1])&_3;return(((_E[2]-_A[2]-S1(_E[1])-cH(_E[1],_E[0],d)-_K[9]-a)&_3)+s0(k)+j)&_3
def gk(c):c^=((c&1)<<19);return((c>>2)&15)|(_B(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
W7=lambda c:((c>>2)&15)|(_B(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
def W5(c):k=gk(c);k^=(k>>21)&3;return(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
C4=(_A[7]-S0(_A[10])-Mj(_A[10],_A[9],_A[8]))&_3;CK=(C4-(_A[7]+_E[3]+S1(_E[6])+cH(_E[6],_E[5],_E[4])+_K[14]))&_3;C6=(_A[9]+_E[5]+_K[16])&_3
def _a5(z,c):a=(z+C4)&_3;b=(c+_A[8]-S0(z)-Mj(z,_A[10],_A[9]))&_3;return a,(z+CK)&_3,b,(b-_A[8]-_E[4]-S1(a)-cH(a,_E[6],_E[5])-_K[15])&_3
def rk(V,x,a,b,c,s=0):q=V.O(x,V.L(x,32));return V.X(V.X(V.R(q,a),V.R(q,b)),V.R(x,c)if s else V.R(q,c))
def _rp(Q,d,k,e,f,h,l,m,n):
 i=(d+S0(_A[1])+Mj(_A[1],_A[0],f)-_A[2])&_3;j=(_E[1]-_A[1]-S1(_E[0])-_K[8]-h-cH(_E[0],e,d))&_3;o=(j+S0(_A[0])-_A[1]+Mj(_A[0],f,i))&_3;p=(_E[2]-_A[2]-S1(_E[1])-cH(_E[1],_E[0],e)-_K[9]-d)&_3;b=[Q[3],Q[2],Q[1],Q[0],o,i,f]+ls(_A[:5]);c=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,j,d,e,_E[0]]
 for r in rg(3,-1,-1):c[r+4]=(b[r+4]+b[r]-S0(b[r+3])-Mj(b[r+3],b[r+2],b[r+1]))&_3
 g=[(c[r+4]-b[r]-c[r]-S1(c[r+3])-cH(c[r+3],c[r+2],c[r+1])-_K[r])&_3 for r in rg(7)];t,q,u,s=_a5(m,n);g+=[k,h,p,l,0x747559FC,0x990A7AF6,0x9DD8E59F,q,s];a=ls(g);a[7]=(a[7]+WD)&_3;a[8]=(a[8]-4)&_3;a[10]=(a[10]+DD)&_3;a[15]=(a[15]+4)&_3;return tu(g),tu(a)
class _C:
 __slots__=("v",)
 def __init__(s,v):s.v=v
C0,C1=_C(0),_C(M8);M7=lambda v:su(v<<(36*i)for i in rg(7));l3=M7(_3);G2=M7(1<<32);S7=M7(S0(1<<31));S8=M7(S1(1<<31));nt=lambda V,x:(C0 if x.v else C1)if ic(x)else V.N(x);aS=lambda V,a,b:(C0 if a.v==0 else b)if ic(a)else((C0 if b.v==0 else a)if ic(b)else V.B(a,b));ot=lambda V,a,b:(b if a.v==0 else C1)if ic(a)else((a if b.v==0 else C1)if ic(b)else V.O(a,b))
xt=lambda V,a,b:(b if a.v==0 else nt(V,b))if ic(a)else((a if b.v==0 else nt(V,a))if ic(b)else V.X(a,b));uw=lambda x:x.v if ic(x)else x
def f1(V,q,n,h=1):
 a=[x for x in q if type(x)is not _C];o=su(1 for x in q if ic(x)and x.v)+n
 if not a:return(C1 if o&1 else C0),(C1 if o>=2 else C0)
 if lN(a)==1:x=a[0];return(C0 if h>1 else(V.N(x)if o&1 else x)),(C1 if o==2 else(x if o==1 else C0))
 if lN(a)==2:return(C0,(V.O(a[0],a[1])if o else V.B(a[0],a[1])))if h>1 else(aR(V,a[0],a[1],o)if h else((V.N(V.X(a[0],a[1]))if o else V.X(a[0],a[1])),C0))
 return(C0,V.X(a[0],V.B(V.X(a[0],a[1]),V.X(a[0],a[2]))))if h>1 else(q8(V,a[0],a[1],a[2])if h else(V.X(V.X(a[0],a[1]),a[2]),C0))
def cR(V,d,h=1):
 b=[x for x in d if not ic(x)];o=su(1 for x in d if ic(x)and x.v);c=[C1]*(o>>1)if h else[]
 while lN(b)>=3:
  s,a=f1(V,(b.pop(),b.pop(),b.pop()),0,h if not(b or(o&1))else 1)
  if h and not(ic(a)and not a.v):c.append(a)
  if h<=1 or b or(o&1):b.append(s)
 if h>1:
  if b:
   _,a=f1(V,b,o&1,2)
   if not(ic(a)and not a.v):c.append(a)
  return C0,c
 s,a=f1(V,b,o&1,h)
 if h and not(ic(a)and not a.v):c.append(a)
 return s,c
def X9(V,W,g=32):
 W=ls(W);z=lambda x:ic(x)and not x.v
 for s in rg(5):
  d=1<<s;c=_BM[s]
  for q in rg(0,32,2*d):
   for k in rg(d):
    i,j=q+k,q+k+d;a,b=W[i],W[j];e,f=z(a),z(b)
    if e and f:continue
    if s==4 and 16<g<20 and i>=2:W[i]=V.L(V.B(b,c),d)if e else(V.B(a,c)if f else V.X(a,V.L(V.B(V.X(V.R(a,d),b),c),d)));continue
    if e:t=V.B(b,c);W[i]=V.L(t,d);W[j]=V.X(b,t)
    elif f:W[j]=V.B(V.R(a,d),c);W[i]=V.B(a,c)
    else:t=V.B(V.X(V.R(a,d),b),c);W[i]=V.X(a,V.L(t,d));W[j]=V.X(b,t)
 return W
Wa=lambda V,a,b:V.B(V.A(a,b),l3);wS=lambda V,a,b:V.B(V.S(V.O(a,G2),b),l3);wR=lambda V,x,n:V.O(V.B(V.R(x,n),M7((1<<(32-n))-1)),V.B(V.L(x,32-n),M7(((1<<n)-1)<<(32-n))));S_=lambda V,x:V.X(V.X(wR(V,x,2),wR(V,x,13)),wR(V,x,22));S2=lambda V,x:V.X(V.X(wR(V,x,6),wR(V,x,11)),wR(V,x,25));G0=lambda V,x:V.X(V.X(wR(V,x,7),wR(V,x,18)),V.B(V.R(x,3),M7((1<<29)-1)))
def Wp(V,a):v=V.O(a,V.L(a,36));v=V.O(v,V.L(v,72));return V.B(V.O(v,V.L(v,144)),l3)
X6=lambda V,v,k:V.S(0,V.B(V.R(v,k)if k else v,1))
def _vb(G):
 V=wR_();A=[None]*8;s=[None]*16
 def m(b,g,P):
  o=b+(g<<10);(A if b==AS else s)[g]=P
  for k in R3:
   if type(P[k])is not _C:V.St(o+(k<<5),P[k])
 l=lambda b,g:[P[k]if ic(P[k])else V.Ld(b+(g<<10)+(k<<5))for P in((A if b==AS else s)[g],)for k in R3]
 def n(H,K=0):
  B=[C0]*32;C=[]
  for k in R3:B[k],C=cR(V,[c[k]for c in H]+([C1]if _B(K,k)else[])+C,k<31)
  return B
 t=[[V.rand256(su(w<<(32*j)for j,w in en(G.aI(8))))for _ in R3]for _ in R9]+[[C0]*32 for _ in R9]
 for i in R9:m(AS,i,[C1 if _B(IV[i],k)else C0 for k in R3]);m(AW,i,t[i])
 for i in rg(8,16):s[i]=t[i]
 g=[0,1,2,3,4,5,6,7]
 for r in rg(R8):
  if r>=16:
   p,I,q,J=l(AW,(r-2)&15),l(AW,(r-7)&15),l(AW,(r-15)&15),l(AW,(r-16)&15);u=[xt(V,xt(V,p[(k+17)&31],p[(k+19)&31]),p[k+10])if k<22 else xt(V,p[(k+17)&31],p[(k+19)&31])for k in R3];v=[xt(V,xt(V,q[(k+7)&31],q[(k+18)&31]),q[k+3])if k<29 else xt(V,q[(k+7)&31],q[(k+18)&31])for k in R3];y=n((u,I,v,J))
   if r<R8-2:m(AW,r&15,y)
  else:y=l(AW,r)
  e,f,j,h=l(AS,g[4]),l(AS,g[5]),l(AS,g[6]),l(AS,g[7]);D=n((h,[xt(V,xt(V,e[(k+6)&31],e[(k+11)&31]),e[(k+25)&31])for k in R3],[xt(V,j[k],aS(V,e[k],xt(V,f[k],j[k])))for k in R3],y),_K[r]);a,E,c,d=l(AS,g[0]),l(AS,g[1]),l(AS,g[2]),l(AS,g[3]);m(AS,g[7],n((D,[xt(V,xt(V,a[(k+2)&31],a[(k+13)&31]),a[(k+22)&31])for k in R3],[ot(V,aS(V,a[k],E[k]),aS(V,c[k],xt(V,a[k],E[k])))for k in R3])));m(AS,g[3],n((d,D)));g=[g[7]]+g[:7]
 L=[X9(V,[uw(x)for x in n((l(AS,g[i]),),IV[i])],32)for i in R9];F=0
 for z in rg(256):
  M,_,_,_=Sh(IV,tu(su(_B(t[N][k],z)<<k for k in R3)for N in R9)+(0,)*8,R8);O,Q=z&31,z>>5
  for i in R9:F+=(((L[i][O]>>(32*Q))&_3)!=M[i])
 return F,V.ops
def _z2(v,a):
 o=[]
 for h,b in((v.B(a,255),0),(v.R(a,8),8)):
  if v.Br(h):
   for n,d in((v.B(h,15),b),(v.R(h,4),b+4)):
    if v.Br(n):o+=[d,d+1,d+2,d+3]if not v.Br(v.X(n,15))else[d+p for p in rg(4)if v.Br(v.B(n,1<<p))]
 return o
def _z1(v,m):
 o=[]
 for q in rg(4):
  t=v.B(v.R(m,q*64),M4)if q else v.B(m,M4)
  for c in R9:
   if not v.Br(t):break
   b=v.B(t,255)
   if v.Br(b):w=q*64+c*8;o+=[w+p for p in R9 if v.Br(v.B(b,1<<p))]
   t=v.R(t,8)
 return o
class _D(iN):pass
class fV:
 T=sT()
 def __init__(Z,v,t=0):Z.v,Z.W,Z.t=v,Z.T if t else sT(),t
 def __getattr__(Z,n):return(lambda a,b=C0:Z._g(n,a,b))if n in"XBOSNR"else getattr(Z.v,n)
 def _g(Z,n,a,b):
  da,db=[type(z)is _D or not(Z.t or hasattr(z,"v"))for z in(a,b)];x,y=[getattr(z,"v",z)for z in(a,b)];r=x^M8 if n=="N"else x^y if n=="X"else x&y if n=="B"else x|y if n=="O"else x-y&M8 if n=="S"else x>>y
  if not da|db:return C0 if r==0 else C1 if r==M8 else r
  if da!=db and n in"XBOS":
   c,d=(y,a)if da else(x,b);i=M8*(n=="B")
   if c==i and n!="S":return d
   if c==M8-i and n in"BO":return C0 if n=="B"else C1
   if c%M8 and c not in Z.W:Z.W|={c};Z.v.ops+=2
  Z.v.ops+=1;return _D(r)
def aR(f,x,y,c):
 if ic(y):x,y=y,x
 if ic(x):
  s=(x.v>0)+c
  if ic(y):t=s+(y.v>0);return(C1 if t&1 else C0),(C1 if t>1 else C0)
  return(y,C0)if s==0 else((f.N(y),y)if s==1 else(y,C1))
 return(f.X(x,y),f.B(x,y))if c==0 else(f.N(f.X(x,y)),f.O(x,y))
def q8(f,x,y,z):
 for a,b,c in((x,y,z),(y,x,z),(z,x,y)):
  if ic(a):return aR(f,b,c,a.v>0)
 t=f.X(x,y);return f.X(t,z),f.X(x,f.B(t,f.X(x,z)))
qu=lambda f,u,c1,cc:aR(f,c1,cc,u>0)if u in(0,M8)else q8(f,u,c1,cc);qd=lambda f,a,b,c:aR(f,(c if a.v==0 else C1)if ic(a)else((a if c.v==0 else C1)if ic(c)else f.O(a,c)),b,0)
def so(f,a,b,c):
 d=[x for x in(a,b,c)if not ic(x)];o=su(1 for x in(a,b,c)if ic(x)and x.v)&1
 if not d:return C1 if o else C0
 if lN(d)==1:return f.N(d[0])if o else d[0]
 t=f.X(d[0],d[1])if lN(d)==2 else f.X(f.X(d[0],d[1]),d[2]);return f.N(t)if o else t
def Ac(f,e,y,a,g,b,k):
 if k==29:return so(f,so(f,e,y,C1 if a else C0),g,C0),C0,C0
 i,c=aR(f,e,y,a);h,d=aR(f,i,g,0)
 return(h,so(f,c,b,d),C0)if k==28 else(h,*(qd(f,c,b,d)if a==0 else qu(f,c,b,d)))
def _bs(V,A,m,c,B,C,D,E,F,G,H,k,g,b,I,J,d=None,r=None,n=None):
 f=fV(V,k<7);k or f.T.clear();s,K,L=_B(_E[0],k),_B(_A[0],k),_B(cC,k);t,M,_,N,u=I[:5];h=r[k]if r else 0
 if not _B(_V1,k):i=_B(b1,k);v,w=aR(f,m,C1 if b else C0,i)if b in(0,1)else aR(f,g,m,i)
 else:x=h[0]if h else(d[0]if d and k==13 else X6(f,N,k));v,w=aR(f,x,m,b)if b in(0,1)else q8(f,g,x,m)
 o,e=_B(V4,k),_B(VE,k);a=h[1]if h else C0
 if s:
  if not o and not e:p,q=aR(f,c,C1 if _B(bE,k)==0 else C0,_B(_B4,k))
  else:
   j=(n[k]if n else X6(f,u,k))if o else C0;a=(h[1]if h else(d[1]if d and k==13 else X6(f,t,k)))if e else C0;y=f.N(a)if e else C0;p,q=aR(f,y,c,_B(_B4,k))if not o else(aR(f,j,c,_B(bE,k)^1)if not e else q8(f,j,y,c))
 elif not o:i=_B(_B4,k);p,q=aR(f,c,C0 if b else C1,i)if b in(0,1)else aR(f,(g^M8),c,i)
 else:j=n[k]if n else X6(f,u,k);p,q=aR(f,j,c,b^1)if b in(0,1)else q8(f,j,(g^M8),c)
 z=_B(V2,k);O=h[2]if h else((d[2]if d and k==13 else X6(f,M,k))if z else C0)
 if h:l=h[3]
 else:a=(d[1]if d and k==13 else X6(f,t,k))if(e and not s)else a;l=C1 if _B(J,k)else C0;f.v.ops+=2
 return _bl(f,A,v,w,p,q,b,z,O,e,a,K,L,B,C,D,E,F,G,H,k,l,g)
def _bl(f,B,d,G,h,H,p,r,i,I,e,q,J,K,L,s,t,u,v,w,k,b,C=None,D=None,j=None):
 if j is not None:l,m,n=j;x=None
 else:x=(f.O(i,d)if q else f.B(i,d))if r else None;l,m,n=Ac(f,h,x if r else((C1 if q else C0)if q==_B(bA,k)else d),J,K,L,k)
 E=(f.O(d,l)if _B(bA,k)else f.B(d,l))if not r else(f.X(x,f.B(l,f.X(i,d)))if not q else f.X(i,f.B(f.X(i,d),f.X(i,l))));o=((C1 if p==0 else(C0 if p==1 else(C^M8)))if _B(bE,k)else(D if D is not None else f.N(h)))if not I else f.N(f.B(f.N(e),h)if p==0 else(f.O(e,h)if p==1 else f.X(h,f.B(e,f.X(C,h)))))
 if k==29:a=so(f,so(f,E,o,b),s,C0);return f.B(B,a if _B(VV,k)else f.N(a)),C0,C0,C0,C0,C0,C0,u,v,w
 F,y=q8(f,E,o,b);a,g=aR(f,F,s,0)if(_B(VM,k)or k in(5,8,13,20,23,24))else(C0,aS(f,F,s));z,A=(so(f,y,t,g),C0)if k==28 else(qd(f,y,t,g)if(ic(b)and b.v==0)else qu(f,y,t,g));c=B
 if _B(VM,k):c=f.B(c,a if _B(VV,k)else f.N(a))
 if k==20:c=f.B(c,f.X(a,u))
 if k==23:c=f.B(c,f.N(f.X(a,v)))
 if k==24:c=f.B(c,f.N(f.X(a,w)))
 return c,G,H,m,n,z,A,(a if k==5 else u),(a if k==8 else v),(a if k==13 else w)
def _bp(V,E,b,a,z,A,F,G,H,I,J,k,S,T,Y=None,K=None,t=None):
 f=fV(V);B,u,C=_B(_E[0],k),_B(_A[0],k),_B(cC,k);U,W,_,X,L=S[:5];h=K[k]if K else 0
 if not _B(_V1,k):
  m=_B(b1,k)
  if ic(b):v,i=aR(f,b,C0,m);w,j=aR(f,b,C1,m)
  else:q=f.N(b);v,i,w,j=(b,C0,q,b)if m==0 else(q,b,b,C1)
 else:
  r=h[0]if h else X6(f,X,k)
  if ic(b):v,i=aR(f,r,b,0);w,j=aR(f,r,b,1)
  else:M=f.X(r,b);v,i,w,j=M,f.B(r,b),f.N(M),f.O(r,b)
 x,n=_B(V4,k),_B(VE,k);o=h[1]if h else(X6(f,U,k)if n else C0)
 if B:
  if not x and not n:D,N=aR(f,a,C1 if _B(bE,k)==0 else C0,_B(_B4,k))
  else:l=(t[k]if t else X6(f,L,k))if x else C0;O=f.N(o)if n else C0;D,N=aR(f,O,a,_B(_B4,k))if not x else(aR(f,l,a,_B(bE,k)^1)if not n else q8(f,l,O,a))
  c=d=D;e=g=N
 elif not x:
  m=_B(_B4,k)
  if ic(a):c,e=aR(f,a,C1,m);d,g=aR(f,a,C0,m)
  else:q=f.N(a);c,e,d,g=(q,a,a,C0)if m==0 else(a,C1,q,a)
 else:
  l=t[k]if t else X6(f,L,k)
  if ic(a):c,e=aR(f,l,a,1);d,g=aR(f,l,a,0)
  else:P=f.X(l,a);c,e,d,g=f.N(P),f.O(l,a),P,f.B(l,a)
 y=_B(V2,k);Q=h[2]if h else(X6(f,W,k)if y else C0)
 if h:p=h[3]
 else:p=C1 if _B(T,k)else C0;f.v.ops+=2
 R=f.N(D)if(not n and not _B(bE,k)and B)else None;s=Ac(f,c,C1 if u else C0,C,z,A,k)if(B and not y and u==_B(bA,k))else None
 return _bl(f,E,v,i,c,e,0,y,Q,n,o,u,C,z,A,F,G,H,I,J,k,p,None,R,s),_bl(f,E,w,j,d,g,1,y,Q,n,o,u,C,z,A,F,G,H,I,J,k,p,None,R,s)
def W4(v,d):
 W=[0]*32
 for a,x in en(d):r,c=a&31,a>>5;W[r]=v.O(W[r],x)if c else x
 P=X9(v,W,18);o=[M8 if _B(EF,b)else 0 for b in R3]
 for j,b in en(_F):p=P[j];o[b]=p.v if ic(p)else p
 o[31]=0;return o
def _x9(v,P):
 P=[uw(x)for x in P];K=[P[2],P[3],P[4],P[5],P[9],P[11],P[12],P[13],P[14],P[15],P[16],P[17],P[18],v.X(P[19],P[0]),P[20],P[21],P[22],P[23],P[25],P[26],P[27],P[28],P[29]];K[0]=v.X(K[0],K[21]);K[1]=v.X(K[1],K[22]);return X9(v,[K[21],K[22],C0,C0,C0]+K[8:21]+K[:8]+[C0]*6,26)
D0=(1,6,7,8,10);P7=(1,6,7,8,10,24)
def W3(v,Qs,pa,P5,j,pb=0):
 Ld,St,B,R,K=v.Ld,v.St,v.B,v.R,v.Br
 def g(o,x):
  if not ic(x):St(AC+(o<<5),x)
  return x
 t=lambda o,x:x if ic(x)else Ld(AC+(o<<5));u=lambda x,mk,bs:[(C1 if K(B(R(x,i)if i else x,1))else C0)if _B(mk,i)else(C1 if _B(bs,i)else C0)for i in R3];x3=lambda A,i,a,b,c:xt(v,xt(v,A[(i+a)&31],A[(i+b)&31]),A[(i+c)&31]);K0s,Kws,q1s,q4s,Q4s,kcs=Qs;et=[P5[b]if b in _F else(C1 if _B(EF,b)else C0)for b in R3];qa1,qa3,qka,qks=u(pa[3],_V1,b1),u(pa[10],V3,b3),u(pa[8],VK,bK),u(pa[9],VA,bO)
 at=[C0]*32;Pa=[C0]*32;Pe=[C0]*32;ne=[C0]*32;cat=l=C0;m=[];plk=plc=None;k=K0s
 for i in R3:
  h=iN(i<31);eti=et[i];d,cat=f1(v,(eti,qa1[i],cat),0,h);at[i]=g(19+i,d);w=nt(v,eti);ne[i]=g(eI[i],w)if(i in eI and(pb or i<30))else w;n5i=C0 if _B(_E[0],i)else w;mai=aS(v,qa3[i],d)
  if i==17 and pb:plk=ls(m);plc=l
  e,m=cR(v,[qka[i],n5i,mai,qks[i]]+m,h);Pa[i]=g(51+i,e)if i<30 else e;M=K(B(k,1))
  if i<31:k=R(k,1)
  N,l=f1(v,(e,C1 if M else C0,l),0,h);Pe[i]=g(83+i,N)
 def wf(Pr,Pt):
  sA=[C0]*32;y=[C0]*32;L=[];n=[];O,Q=q1s,Kws
  for i in R3:
   h=iN(i<31);z=nt(v,x3(Pr,i,2,13,22));p0b,k1b=K(B(O,1)),K(B(Q,1))
   if i<31:O=R(O,1);Q=R(Q,1)
   G=nt(v,Pr[i])if p0b else C0;H=C1 if k1b else C0;d=t(19+i,at[i])
   if not j or i<9:
    si,L=cR(v,[d,z,G,H]+L,h);sA[i]=si if(not j and i<24)else g(147+i,si);y[i]=sA[i]
    if j and i==8:n=ls(L)
   elif i in(9,18,29,31):S,L=cR(v,[d,z,G,H]+L,h);T,n=cR(v,[nt(v,d)if i==31 else d,nt(v,z)if i!=31 else z,Pr[31]if(i==31 and p0b)else G,H]+n,h);sA[i]=g(147+i,S);y[i]=g(109+i,T)
   else:ssh,ksh=cR(v,[d,z,G,H],1);S,L=cR(v,[ssh]+L,1);L+=ksh;T,n=cR(v,[ssh]+n,1);n+=ksh;sA[i]=g(147+i,S);y[i]=g(109+i,T)
  del Pr;p=[t(83+i,Pt[i])for i in R3];q=[C0]*32;I=[C0]*32;f=[];r=[];U=q4s
  for i in R3:
   h=iN(i<31);C=nt(v,x3(p,i,6,11,25));p4b=K(B(U,1))
   if i<31:U=R(U,1)
   if p4b:V=K(B(R(Q4s,i)if i else Q4s,1));D=nt(v,p[i])if V else p[i]
   else:V=0;D=C0
   E=sA[i]if(not j and i<24)else t(147+i,sA[i])
   if not j or i<6:
    W,f=cR(v,[E,C,D]+f,h);q[i]=W if(not j and i<24)else(W if(j and i<6)else g((147 if j else 115)+i,W));I[i]=q[i]
    if j and i==5:r=ls(f)
   elif i in(6,20,25,31):X=E if i<9 else t(109+i,y[i]);F,f=cR(v,[E,C,D]+f,h);Y,r=cR(v,[X,nt(v,C)if i!=31 else C,(p[31]if V else nt(v,p[31]))if(i==31 and p4b)else D]+r,h);q[i]=F if i<20 else g(147+i,F);I[i]=g(109+i,Y)
   else:X=E if i<9 else t(109+i,y[i]);sb,cb=f1(v,(C,D,C0),0,1);cb_=[]if(ic(cb)and not cb.v)else[cb];F,f=cR(v,[E,sb]+f,1);f+=cb_;Y,r=cR(v,[X,sb]+r,1);r+=cb_;q[i]=F if i<20 else g(147+i,F);I[i]=g(109+i,Y)
  del p
  def fb(pt,bo_,lr):
   pw=[pt[i]if((not j and i<24)or(j and(i<6 or(not lr and i<20))))else t(bo_+i,pt[i])for i in R3];P=[C0]*30;kp=[];Z=kcs;J={}
   for i in R0:
    h=iN(i<29);psi=x3(pw,i,7,18,3)if i<29 else xt(v,pw[(i+7)&31],pw[(i+18)&31]);kcb=K(B(Z,1))
    if not j and i in(13,24,28):J[i]=psi
    if i<29:Z=R(Z,1)
    P[i],kp=cR(v,[t(51+i,Pa[i]),t(eI[i],ne[i])if i in eI else ne[i],psi,C1 if kcb else C0]+kp,2 if i in(P7 if j else D0)else h)
   del pw
   if j:return _x9(v,P)
   s=ls(P[:13])+[C0]*17;s[13]=nt(v,P[13]);c=P[13]
   for i in rg(14,30):s[i],c=f1(v,(P[i],J[13],c),0,i<29)
   c2=s[24];s[24]=C0
   for i in rg(25,30):s[i],c2=f1(v,(s[i],J[24],c2),0,i<29)
   c3=s[28];s[28]=nt(v,s[28]);s[29],_=f1(v,(s[29],J[28],c3),0,0);return _x9(v,P),_x9(v,s)
  return(fb(q,147,0),fb(I,109,1))if j else fb(q,115,0)
 a0,a1=wf(ls(Pa),Pe)
 if not pb:return a0,a1
 qkb=u(pb[8],VK,bK);m=ls(plk);l=plc;Pb=[t(51+i,Pa[i])for i in rg(17)]+[C0]*15;k=R(K0s,17)
 for i in rg(17,32):
  h=iN(i<31);w=t(eI[i],ne[i])if i in eI else ne[i];e,m=cR(v,[qkb[i],C0 if _B(_E[0],i)else w,aS(v,qa3[i],t(19+i,at[i])),qks[i]]+m,h);Pa[i]=g(51+i,e)if i<30 else e;Pb[i]=e;M=K(B(k,1))
  if i<31:k=R(k,1)
  N,l=f1(v,(e,C1 if M else C0,l),0,h);Pe[i]=g(83+i,N)
 return(a0,a1)+wf(Pb,Pe)
N7,B0,_M3,W1,W2,B1,B2,B3=map(M7,((~_E[0])&_3,1,3,1023<<5,7<<15,15<<18,1<<22,7<<23));P6=tu((1<<(16*k))-1 for k in rg(17));B9=tu(b<<9 for b in R6);BS=tu(tu(b<<(9+32*s)for b in R6)for s in R9);MF=M7(EF);_R0,_R1,_R2,_R3,_R4,MB,MS=map(M7,(63,64,63<<7,7<<13,3<<16,1<<31,285220864))
def _sp(v,Q,T,U,V,W,Y,d,w,H,x):
 A,S,B,O,X,N,L,R=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R;I=lambda c:(lambda t,r:X(O(r,O(O(B(R(t,9),W1),B(R(t,10),W2)),O(O(B(L(t,16),B1),B(L(t,13),B2)),B(L(t,12),B3)))),L(r,18)))(*[(t:=X(c,L(B(c,B0),19))),B(R(t,28),_M3)]);Z,ka,a3=Wp(v,d[3]),Wp(v,d[9]),Wp(v,d[10]);k0,J,K=Wp(v,T),Wp(v,B(S(V,B(Q[0],Q[1])),_3)),Wp(v,B(A(d[7],U),_3));f,h,y=Wp(v,W),Wp(v,Y),Wp(v,Q[5]);M=(Wp(v,d[8]),)+((Wp(v,w[8]),)if w else());a=[[]for _ in M]
 if x:z,C=B(MB,f),B(MB,h)
 for i in rg(0,lN(H),7):
  u=H[i:i+7];p=u[0]
  for l in rg(1,lN(u)):p=O(p,L(u[l],36*l))
  e=O(O(O(O(B(p,_R0),L(B(p,_R1),2)),L(B(p,_R2),4)),L(B(p,_R3),9)),O(L(B(p,_R4),12),MF));D=Wa(v,e,Z);ne=B(N(e),N7);ma=A(ka,B(a3,D));wt=A(D,J)
  if x:e1=O(e,MB);E=A(X(D,MB),J)
  for k4,o in zip(M,a):
   j=Wa(v,A(k4,ne),ma);P=Wa(v,j,k0);k,m,n,q=S_(v,j),B(j,f),S2(v,P),X(y,B(P,h));g=G0(v,wS(v,wt,Wa(v,A(k,m),A(n,q))));s=Wa(v,wS(v,A(K,j),e),g);F=Wa(v,wS(v,A(K,X(j,MB)),e1),G0(v,wS(v,E,Wa(v,A(X(k,S7),X(m,z)),A(X(n,S8),X(q,C))))))if x else wS(v,A(s,MS),L(B(g,MS),1));G,b=I(s),I(F)
   for l in rg(lN(u)):o+=[R(G,216)if l==6 else(B(R(G,36*l),K6)if l else B(G,K6)),R(b,216)if l==6 else(B(R(b,36*l),K6)if l else B(b,K6))]
 return a if w else a[0]
def X8(B,C):
 w,D,_,m,n,o,p=C[:7];x=[];q=[(0,0,0,1,0,1,1,0)]
 while q:
  k,y,r,E,s,t,u,c=q.pop()
  if k==32:
   if(((c>>20)^(c>>5))&1)==1 and(((c>>23)^(c>>8))&1)==0 and(((c>>24)^(c>>13))&1)==0:x.append((y,c))
   continue
  z=_B(EF,k)if _B(F7,k)else 0;F=z if _B(F7,k)else 1
  for a in rg(z,F+1):
   e=a+_B(m,k)+r;d=e&1;f=_B(n,k)+((_B(w,k)if _B(_E[0],k)else a)^1)+E;g=f&1;h,b=_B(_A[0],k),_B(D,k);i=g+_B(o,k)+((h&b)|(d&(h|b)))+s;v=i&1;A=_B(p,k)+((b&d)|(v&(b|d)))+((a if _B(w,k)else g)^1)+t;j=(A&1)+(_B(B,k)^1)+u;l=j&1
   if _B(VM,k)and l!=_B(VV,k):continue
   q.append((k+1,y|(a<<k),e>>1,f>>1,i>>1,A>>1,j>>1,c|(l<<k)))
 return x
def _up(v,e,f,g,a):
 for r in rg(mn(32,a)):
  b=[W[r]for W in g]
  for c in R9:
   d=(c<<5)+r
   if d>=a:break
   v.ops+=1
   for h,k in zip(f,b):e((h,k if c==7 else v.B(k,K6)))
   if d+32<a:b=[v.R(k,32)for k in b]
def _h4(Q,v=0,cp=1,chk=0):
 if not v:v=wR_();lp(v)
 A,S,B,O,X_,N,L,R,d=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R,v.Br;fv=fV(v);h0=Q[0];o0=v.ops;mw,um=_l4(v,h0)
 if not mw or not d(um):return[],v.ops-o0,0,0,0
 Kq=0;ak=[];X=[];cd=0;ap=ak.append
 def _kq():
  nonlocal Kq
  if not Kq:v.ops+=45;M=(Q[3]-S0(Q[0])-Mj(Q[0],Q[1],Q[2]))&_3;V=(M-Q[3]-Q[7]-S1(Q[4])-cH(Q[4],Q[5],Q[6])-_K[0])&_3;P,W=Q[0]^Q[1],Q[4]^Q[5];Kq=(M,V,(-Q[6]-_K[1])&_3,P,W,(-Q[6]-_K[1]-(Q[0]&Q[1])+(~P&_3)+((~Q[4]&~Q[5])&_3)+4)&_3)
  return Kq
 for u in R3:
  if not _B(um,u):continue
  Y=(mw>>(u*4))&15
  if not Y:continue
  if cp and v.ops-o0>=500000:X.append(1);break
  hi=_B(u,3);v.ops+=5;E=_S[u*4];H=_D(S(E[6],h0));c=(M8,C0,C1,C0,C0,C1,C0,C0,C0,C0)
  for k in rg(12):
   ek,q=(fA[k],2)if k in fA else(C1 if _B(EF,k)else C0,_B(EF,k));c=_bs(v,*c,k,ek,q,E,H)
   if k>5 and not d(uw(c[0])):break
  if not uw(c[0]):continue
  r0,r1=_bp(v,*c,12,E,H);aE=[];I=[0]*8;J=[];F=0
  for bv,rr in((0,r0),(256,r1)):
   au=uw(rr[0])
   if not d(au):continue
   s8=[uw(x)for x in rr[1:9]];nm=[];y=[]
   for r in R9:
    Mr=B(s8[r],au)
    if d(Mr):(y if not d(X_(Mr,au))else nm).append(r)
   t=F
   for ln in _z1(v,au):
    v.ops+=2
    if nm:
     rm=_P1[F];mk=L(1,ln);v.ops+=1
     for r in nm:
      if d(B(s8[r],mk)):I[r]=O(I[r],rm)
    J.append(O(ln,bv)if bv else ln);F+=1
    if F==16:
     if y:
      pf=S(M8,P6[t])if t else M8
      for r in y:I[r]=O(I[r],pf)if t else pf
     aE.append((M8,I,J));I=[0]*8;J=[];F=t=0
   if y and F>t:
    pf=S(P6[F],P6[t])if t else P6[F]
    for r in y:I[r]=O(I[r],pf)if t else pf
  if F:v.ops+=2;aE.append(((1<<(F<<4))-1,I,J))
  if not aE:continue
  s3=(X6(v,E[3],13),X6(v,E[0],13),X6(v,E[1],13));bo=[]
  for al,r8,j in aE:
   c=(al,*r8,C0)
   for k in rg(13,17):c=_bs(v,*c,k,f3[k],2,E,H,s3)
   if d(uw(c[0])):bo.append(c+(j,))
  if not bo:continue
  sv={k:(X6(v,E[3],k)if _B(_V1,k)else C0,X6(v,E[0],k)if _B(VE,k)else C0,X6(v,E[1],k)if _B(V2,k)else C0,C1 if _B(H,k)else C0)for k in rg(17,30)};v.ops+=26;sc={}
  def Z(l):
   if l not in sc:pi=_S[u*4+l];sc[l]={k:(X6(v,pi[4],k)if _B(V4,k)else C0)for k in rg(17,30)}
   return sc[l]
  k17={}
  for wp in(0,1):
   if Y&(5<<wp):o=_S[u*4+wp];sp=Z(wp);q=_B(EF,17);k17[wp]=[_bs(v,*b[:10],17,C1 if q else C0,q,o,H,0,sv,sp)for b in bo]
  wk={}
  for l in rg(4):
   if not _B(Y,l):continue
   p=_S[u*4+l];s4=Z(l);kl=k17[l&1];km={}
   for bi in rg(lN(bo)):
    c=kl[bi]
    if d(uw(c[0])):
     for k in(18,19,20):
      q=_B(EF,k);c=_bs(v,*c,k,C1 if q else C0,q,p,H,0,sv,s4)
      if not d(uw(c[0])):break
    if uw(c[0]):km[bi]=c
   if km:wk[l]=km
  def _cc():
   if cp:v.ops+=6
   if lN(ak)>=BM or(cp and v.ops-o0>=500000):X.append(1)
  def e(l,s2):
   M,V,K2,P,W,Kw=_kq();nh=lN(s2);p=_S[u*4+l]
   if nh<165:
    for ka in _sp(v,Q,M,V,K2,P,W,p,0,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi):ap((u*4+l,ka))
   else:_up(v,ap,(u*4+l,u*4+l),W3(v,(M,Kw,P,W,Q[4],A(A(p[7],V),1)),p,W4(v,s2),hi),nh)
   _cc()
  def _fp(f,m,s2):
   M,V,K2,P,W,Kw=_kq();nh=lN(s2);pa,pb=_S[u*4+f],_S[u*4+m]
   if nh<(130 if hi==0 else 155):
    oa,ob=_sp(v,Q,M,V,K2,P,W,pa,pb,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi)
    for w,oo in((f,oa),(m,ob)):
     for ka in oo:ap((u*4+w,ka))
   else:_up(v,ap,(u*4+f,u*4+f,u*4+m,u*4+m),W3(v,(M,Kw,P,W,Q[4],A(A(pa[7],V),1)),pa,W4(v,s2),hi,pb),nh)
   _cc()
  def _ea(j,aF,G,T,fn):
   aG=0;vh=[]
   for kk,pl in G:
    v.ops+=1;o=cP[kk]
    if pl==M8:aG=O(aG,L(1,o))
    elif pl:vh.append((o,pl))
   n2=lN(j)
   for qi in rg((n2+3)>>2):
    q64=B(R(aF,qi*64),M4)if qi else B(aF,M4)
    if not d(q64):continue
    for t in rg(4):
     si=qi*4+t
     if si>=n2:break
     ao=B(R(q64,t<<4),65535)if t else B(q64,65535)
     if not d(ao):continue
     z=O(j[si],aG)if aG else j[si];bl=si<<4;gq=[]
     for o,pl in vh:
      sm=B(R(pl,bl)if bl else pl,ao)
      if d(sm):
       if not d(X_(sm,ao)):z=O(z,L(1,o))
       else:gq.append((o,L(sm,o)))
     sbc={}
     for b4 in _z2(v,ao):
      U=((lN(T)&255)>>5)<<5
      if gq:
       p8=O(z,B9[b4])
       for o,g in gq:p8=O(p8,B(R(g,b4),1<<o))
       if U:p8=L(p8,U)
      else:
       if U not in sbc:sbc[U]=L(z,U)if U else z
       p8=O(sbc[U],BS[U>>5][b4])
      v.ops+=1;T.append(p8)
   v.ops+=2
   while lN(T)>=256 and not X:v.ops+=2;v.fl+=1;v.fe+=mX(0,32-(lN(T)>>3));fn(T[:256]);T[:]=T[256:]
  def n(wr,st0,j,T,fn):
   p=_S[u*4+wr];s4=Z(wr);q=_B(EF,21);c=_bs(v,*st0,21,C1 if q else C0,q,p,H,0,sv,s4)
   if not d(uw(c[0])):return
   sk=[(22,c,())];c31=[]
   while sk:
    k,c,G=sk.pop()
    while k<30:
     v.ops+=1
     if _B(F7,k):
      q=_B(EF,k);c=_bs(v,*c,k,C1 if q else C0,q,p,H,0,sv,s4)
      if not d(uw(c[0])):break
      k+=1
     else:
      z0,z1=_bp(v,*c,k,p,H,0,sv,s4);a0,a1=uw(z0[0]),uw(z1[0]);o0_,o1_=d(a0),d(a1)
      if not o0_ and not o1_:c=(0,);break
      elif o0_ and not o1_:c=z0;G+=(k,0),;k+=1
      elif o1_ and not o0_:c=z1;G+=(k,M8),;k+=1
      elif not d(B(a0,a1)):m1=a1;n1=N(m1);c=(O(a0,m1),)+tu(fv.O(fv.B(a,n1),fv.B(b,m1))for a,b in zip(z0[1:],z1[1:]));G+=(k,m1),;k+=1
      else:v.ops+=18;sk.append((k+1,z1,G+((k,M8),)));c=z0;G+=(k,0),;k+=1
    if k==30 and uw(c[0]):c31.append((uw(c[0]),G))
   for aF,G in c31:
    if X:break
    _ea(j,aF,G,T,fn)
  for f,m in((0,3),(1,2)):
   ma,mb=wk.get(f),wk.get(m)
   if not ma and not mb:continue
   o=[];C=[];D=[]
   for bi in sr((sT(ma)if ma else sT())|(sT(mb)if mb else sT())):
    j=bo[bi][10];K=ma.get(bi)if ma else 0;h=mb.get(bi)if mb else 0
    if K and not h:n(f,K,j,C,lambda s:e(f,s))
    elif h and not K:n(m,h,j,D,lambda s:e(m,s))
    else:
     aa,ab=uw(K[0]),uw(h[0]);ac=B(aa,ab);oa=B(aa,N(ac));ob=B(ab,N(ac))
     if d(ac):
      if f==0 and d(B(O(X_(uw(K[5]),uw(h[5])),X_(uw(K[6]),uw(h[6]))),ac)):
       cd+=1;n(f,K,j,C,lambda s:e(f,s))
       if not X:n(m,h,j,D,lambda s:e(m,s))
       continue
      n(f,(ac,)+K[1:],j,o,lambda s:_fp(f,m,s))
     if not X and d(oa):n(f,(oa,)+K[1:],j,C,lambda s:e(f,s))
     if not X and d(ob):n(m,(ob,)+h[1:],j,D,lambda s:e(m,s))
    if X:break
   if o and not X:_fp(f,m,o)
   if C and not X:e(f,C)
   if D and not X:e(m,D)
   if X:break
  if X:break
 if cp:v.ops+=1
 mm=iN(bool(chk and not X and sr(ak)!=sr([(ix,W5(X7(Q,e5,p[0],p[1],p[2])))for ix,p in en(_S)for e5,_ in X8(h0,p)])))
 return ak,v.ops-o0,(1 if X else 0),mm,cd
def _hs(h,t0,K,n=24,ck=0):
 K=mn(K,mX(0,lN(h["trials"])-t0));v=wR_();lp(v);ei=h["experiment_id"];o=[];W=S=mm=0
 for j in h["trials"][t0:t0+K]:
  t,F=j["trial"],j["seed"];G=sR(f"{ei}:hs:{t}",F);w=s_=fl=0
  for i in rg(n):
   Q,_,_,_=Sh(IV,G.aI(16),R8);v.fl=0;g,op,c,m,cd=_h4(Q,v,1,iN(i<ck));k=mn(lN(g),BM);s_+=k;w+=op+mX(0,32*v.fl-(k>>3))+73589/256;fl+=v.fl;mm+=m
  W+=w;S+=s_;o.append(TD(t,{"w":w,"s":s_,"fl":fl,"mm":mm}))
 if K>1:
  R=W/S;J=[]
  for r in o:J.append((W-r["observations"]["w"])/(S-r["observations"]["s"]))
  se=(su((x-R)**2 for x in J)*(K-1)/K)**0.5;lc=R-2.576*se
  o[-1]["observations"].update({"K":K,"nb":K*n,"R":rn(R,4),"se":rn(se,4),"lcb99":rn(lc,4),"ok":iN(lc<21.90)})
 return o
def _zh(v,t,w=256,b=0):
 if w<2:return[b]
 h=w//2;l=v.B(t,(1<<h)-1);u=v.R(t,h);return(_zh(v,l,h,b)if v.Br(l)else[])+(_zh(v,u,h,b+h)if v.Br(u)else[])
def rx(V,Q,a,c,d,h,i,j,k,l):
 A,S,B,O,X,L=V.A,V.S,V.B,V.O,V.X,V.L;m=_S[d];n,o,_=D2[d];e=O(O(O(O(B(a,63),L(B(a,64),2)),L(B(a,63<<7),4)),L(B(a,7<<13),9)),O(L(B(a,3<<16),12),EF))
 if c:e=O(e,1<<31)
 f=A(e,m[3]);b=B(A(S(n,B(e,M8^_E[0])),B(f,o)),_3);g=B(A(b,h),_3);p=B(S(A(f,i),A(A(rk(V,b,2,13,22),B(b,j)),A(rk(V,g,6,11,25),X(Q[5],B(g,k))))),_3)
 return e,B(A(S(A(l,b),e),rk(V,p,7,18,3,1)),_3)
def _vr(G):
 V=wR_();A,S,B,O,X,L,R,E,W,Y=V.A,V.S,V.B,V.O,V.X,V.L,V.R,V.Br,V.Ld,V.St;F,H=262144,294912;o={}
 for i,u in en(G.aI(5000)):
  k=u&8388607;h=k&2097151;e=(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
  if h not in o:o[h]=(k>>21,i%14336,e)
 sh=sr(o);v=[0]*8192
 for h in sh:v[h>>8]|=1<<(h&255)
 for Z,wv in en(v):
  if wv:V.mem[Z<<5]=wv
 c=150000;I=c;J=[0]*8192
 for Z in rg(8192):w=v[Z];J[Z]=I+(w&M2).bit_count()+H//2;I+=w.bit_count()
 for i in rg(0,8192,8):V.mem[F+((i>>3)<<5)]=su(J[i+j]<<(32*j)for j in R9)
 for ix,h in en(sh):rem,gid,_=o[h];i2=ix+c;q=H+((i2>>4)<<5);V.mem[q]=V.mem.get(q,0)|(((gid<<2)|rem)<<((i2&15)<<4))
 def pm(e):q=B(e,262112);w=W(q);p=R(e,18);K=L(1,p);return(q,w,p,K)if E(B(w,K))else None
 def pp(k0,k1,y,h1):
  ad0,w0,p0,m0=y;ad1,w1,p1,K=h1;M=E(B(p0,128));N=E(B(p1,128));x=O(R(B(w0,S(m0,C2)),128)if M else B(w0,S(C2,m0)),B(w1,S(K,C2))if N else L(B(w1,S(C2,K)),128));x=S(x,B(R(x,1),M55));x=A(B(x,M33),B(R(x,2),M33));x=B(A(x,R(x,4)),M0F)
  for hn in(8,16,32,64):x=A(x,R(x,hn))
  P=[]
  for q,e,hi,r in((ad0,k0,M,B(x,255)),(ad1,k1,N,B(R(x,128),255))):
   bm=R(W(A(F,B(R(q,3),32736))),B(q,224));ix=A(bm,r)if hi else S(bm,r);er=R(W(B(L(ix,1),1048544)),L(B(ix,15),4));P.append(-1 if E(B(X(er,e),3))else B(er,65535))
  return P
 D=0;ms=sT();T=sT();fs=sT();U=ls(o.items())[:400]
 for i in rg(0,400,2):
  (_,(_,s,k0)),(_,(_,t,k1))=U[i],U[i+1];z=V.ops;y,h1=pm(k0),pm(k1)
  if not y or not h1:D+=2;continue
  r0,r1=pp(k0,k1,y,h1);T.add((V.ops-z)/2.0);D+=((r0>>2)!=s)+((r1>>2)!=t)
 C=[]
 for u in G.aI(800):
  k=u&8388607;h=k&2097151;e=(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18);z=V.ops;ht=pm(e)
  if ht is None:ms.add(V.ops-z);D+=(h in o)
  elif h in o and o[h][0]!=(k>>21):
   C.append((e,ht))
   if lN(C)==2:o1=V.ops;r0,r1=pp(C[0][0],C[1][0],C[0][1],C[1][1]);fs.add(6.0+(V.ops-o1)/2.0);D+=(r0!=-1)+(r1!=-1);C.clear()
 f=s=t=0
 while s<16 or t<16:
  Q,_,_,_=Sh(IV,G.aI(16),R8);y=Q[0];lm,um=f4(y)
  if not lm:continue
  K0=(Q[3]-S0(Q[0])-Mj(Q[0],Q[1],Q[2]))&_3;K1=(K0-Q[3]-Q[7]-S1(Q[4])-cH(Q[4],Q[5],Q[6])-_K[0])&_3;wk=(-Q[6]-_K[1]-(Q[0]&Q[1]))&_3;q1,q4=Q[0]^Q[1],Q[4]^Q[5]
  for pi,r in en(_S):
   if not(_B(lm,pi)and _B(um,pi>>2)):continue
   kc=(r[7]+K1)&_3
   for e5,_ in X8(y,r):
    g=e5>>31
    if(g==0 and s>=16)or(g==1 and t>=16):continue
    p18=su(_B(e5,b)<<j for j,b in en(_F));z=V.ops;e_,c_=rx(V,Q,p18,g,pi,K0,wk,q1,q4,kc);f=mX(f,V.ops-z);D+=(e_!=e5)+(c_!=X7(Q,e5,r[0],r[1],r[2]))
    if g:t+=1
    else:s+=1
    if s>=16 and t>=16:break
   if s>=16 and t>=16:break
 l=m=n=a=d=0;z=V.ops
 for k in rg(256):
  l=O(l,L(k,a));m=O(m,L(k+1,a));n=O(n,L(k<<4,a));a=A(a,32)
  if E(B(a,256)):Y(A(AX,d),l);Y(A(A5,d),m);Y(A(AT,d),n);d=A(d,32);l=m=n=a=0
 po=(V.ops-z)/256.0;Y(AQ,su(gH[j]<<(32*j)for j in R9));assert po==9.875 and s==16 and t==16 and f==57 and W(AQ)==su(gH[j]<<(32*j)for j in R9)
 return D,mX(ms),mX(fs,default=0.0),mX(T),f+10
def vp():
 V=wR_();d=a=AR;b=c=f=g=0;h=[]
 for x in rg(400):
  b=V.O(b,V.L(x,c<<5))if c else x;c+=1
  if c==8:e=V.ops;V.St(d,b);d=V.O(AR,V.B(V.A(d,32),2016));f+=V.ops-e;b=c=0
  if x%128==127:e=V.ops;W=[V.Ld(a)]+[V.Ld(V.A(a,32*r))for r in rg(1,16)];a=V.O(AR,V.B(V.A(a,512),1536));g+=V.ops-e;h+=[(W[r]>>(32*k))&_3 for r in R6 for k in R9]
 assert f==200 and g==102 and h==ls(rg(384))
def _vc(G,nb=0):
 CX,CM_,n2,q3,e3=_A[10]^_A[9],(_A[8]-(_A[10]&_A[9]))&_3,(-_A[9])&_3,_A[10],_E[6];d3,cb=(_Q[6]-e3)&_3,su(1<<b for b in CB);ME=su(_3<<(64*k)for k in rg(4));MO=ME<<32;M6=(1<<64)-1;QV=(7,8,9,10,11,18,20,21,29,30,31)
 def _sc(z,ba,vv,cx):
  e4,s4=(z+C4)&_3,s1((z+CK)&_3);u4=e4^E4;Rf=[]
  for mm in R6:
   if not _B(vv,mm):continue
   Y=ba|CF[mm];v5=(Y+_A[8]-S0(z)-Mj(z,q3,_A[9]))&_3;v6=(C6+S1(v5)+cH(v5,e4,e3)+s4+cx)&_3;a6=(v6+n2+S0(Y)+Mj(Y,z,q3))&_3;ep,u6=(v6+D6)&_3,(a6+4)&_3
   if((_Q[6]+S1(ep)+cH(ep,v5^512,u4)+S0(u6)+Mj(u6,(Y+AF)&_3,z)-e3-S1(v6)-cH(v6,v5,e4)-S0(a6)-Mj(a6,Y,z))&_3)==0:Rf.append(mm)
  return Rf
 def _run(hs):
  V=wR_();A,S,B,O,X,N,L,R,Br,J,St=V.A,V.S,V.B,V.O,V.X,V.N,V.L,V.R,V.Br,V.Ld,V.St;sl=[];o_=AB
  for n in(32,22,30,32,32,32,32,16,32,30,32,32,32,32,32,30,30,32,32):sl.append(o_);o_+=n*32
  g=lambda s,i:J(sl[s]+(i<<5));p=lambda s,i,v:St(sl[s]+(i<<5),uw(v));F=lambda x,c:N(x)if c else x;r0=lambda r,i:X(X(r[(i+2)&31],r[(i+13)&31]),r[(i+22)&31]);r1=lambda r,i:X(X(r[(i+6)&31],r[(i+11)&31]),r[(i+25)&31])
  for k,(z,ba,vm,cx,e5)in en(hs):
   a=774144+((k>>2)<<5);V.mem[a]=V.mem.get(a,0)|((z|(ba<<32))<<((k&3)<<6));a2=888832+((k>>4)<<5);V.mem[a2]=V.mem.get(a2,0)|(vm<<((k&15)<<4));r,c=k>>3,k&7;V.mem[AX+(r<<5)]=V.mem.get(AX+(r<<5),0)|(cx<<(32*c));V.mem[A5+(r<<5)]=V.mem.get(A5+(r<<5),0)|(e5<<(32*c));V.mem[AT+(r<<5)]=V.mem.get(AT+(r<<5),0)|(((k<<4)|((k&127)<<18)|((k&63)<<25))<<(32*c))
  for b_ in rg(64):V.mem[AQ+(b_<<6)]=su(gH[j]<<(32*j)for j in R9)
  t0=V.ops
  for rl in R6:
   WV=0
   for h1 in(0,1):
    r_=rl|(h1<<4);mw=J(AT+(r_<<5));AE=AO=0
    for c in R9:
     u4=mw if c==0 else R(mw,c<<5);U=R(J(A(774144,B(R(u4,1),131040))),B(L(u4,2),192));U=U if c>=6 else B(U,M6);vm=R(J(A(888832,B(R(u4,3),32736))),B(u4,240));vm=vm if(h1==1 and c==7)else B(vm,65535);s6=(c>>1)<<6
     if c&1:AO=O(AO,L(U,s6))if c>1 else U
     else:AE=O(AE,L(U,s6))if c else U
     vs_=(c<<5)+(h1<<4);WV=O(WV,L(vm,vs_))if vs_ else vm
    p(8,r_,O(B(AE,ME),L(B(AO,ME),32)));p(0,r_,O(B(R(AE,32),ME),B(AO,MO)))
   p(7,rl,WV)
  for s_ in(8,0):
   for i,w in en(X9(V,[g(s_,i)for i in R3],32)):p(s_,i,w)
  for i,w in en(X9(V,[J(AX+(r<<5))for r in R3],32)):p(4,i,w)
  W=[g(7,i)for i in R6]
  for s in rg(4):
   d=1<<s;nM=_BM[s]
   for q in rg(0,16,2*d):
    for k in rg(d):i,j=q+k,q+k+d;a,b=W[i],W[j];t=B(X(R(a,d),b),nM);W[i]=X(a,L(t,d));W[j]=X(b,t)
  for i,w in en(W):p(7,i,w)
  del W;D=[g(8,i)for i in R3];ce=cc=cn=C0;c5c=[];cm2=(CM_+2)&_3
  for i in R3:
   Z=iN(i<31);e4,ce=f1(V,(D[i],ce),_B(C4,i),Z);ev=uw(e4)
   if i>=2:p(2,i-2,ev)
   p(3,i,F(ev,_B(e3,i)));p(10,i,F(D[i],_B(q3,i)));ti,cc=f1(V,(D[i],cc),_B(CK,i),Z);p(11,i,ti);c5i,c5c=cR(V,[N(r0(D,i)),N(D[i])if _B(CX,i)else C1,C1 if _B(cm2,i)else C0]+c5c,Z);p(13 if i<10 else 1,i if i<10 else i-10,c5i);nmi,cn=f1(V,(D[i]if _B(q3,i)else C0,cn),_B(n2,i),Z);p(12,i,nmi)
  for i in rg(2,32):p(16,i-2,D[i]if i in CB else X(g(0,i),D[i]))
  for b2,sg in((0,17),(1,18)):
   c=C0;dc=[C1]
   for i in rg(16,32):bi=C1 if(i==20 and b2)else(C0 if i==31 else g(0,i));p5,c=f1(V,(bi,c),_B(AF,i),i<31);pv=uw(p5);p(sg,i,X(pv,D[i]));d3i,dc=cR(V,[C1 if _B(d3,i)else C0,B(pv,D[i]),nt(V,C0 if i==31 else(D[i]if(i==20 and b2)else B(bi,D[i])))]+dc,i<31);p(sg,i-16,d3i)
  Z4={b:D[b]for b in CB};del D;Y4={b:g(10,b)for b in CB};Tr=[g(11,i)for i in R3];kpc=[]
  for i in R3:t_=X(Tr[(i+17)&31],Tr[(i+19)&31]);ki,kpc=cR(V,[X(t_,Tr[i+10])if i<22 else t_,g(4,i),C1 if _B(C6,i)else C0]+kpc,iN(i<31));p(4,i,ki)
  del Tr;a0=[g(0,i)for i in R3];cnb=K=C0
  for i in R3:
   s0b=r0(a0,i);ni,cnb=f1(V,(g(12,i),C0 if i in CB else B(a0[i],g(10,i)),cnb),0,i<31)
   if i not in QV:p(5,i,X(ni,s0b));p(6,i,B(ni,s0b))
   else:p(5,i,ni);p(6,i,s0b)
   if i<10:
    s,K=f1(V,(a0[i],g(13,i),K),0,1);sv=uw(s);p(8,i,sv)
    if i>=2:p(9,i-2,X(sv,g(2,i-2)))
  K=uw(K);del a0;hf=[[]for _ in rg(256)]
  def _e5(lo,hi,bi,cc):
   for i in rg(lo,hi):si,cc=f1(V,(C1 if(i==lo and bi)else g(0,i),g(1,i-10),cc),0,i<31);sv=uw(si);p(8,i,sv);p(9,i-2,X(sv,g(2,i-2)))
   return uw(cc)
  for b10 in(0,1):
   c11=_e5(10,11,b10,K)
   for b11 in(0,1):
    c20=_e5(11,20,b11,c11)
    for b20 in(0,1):
     _e5(20,32,b20,c20);m0=b10|(b11<<1)|(b20<<2);cm0=CF[m0];sg=18 if b20 else 17;Er=[g(8,i)for i in R3];s0c=S0(cm0);m=[];H=[];e=[];f=[]
     for i in R3:
      Z=iN(i<31);y,x4i,a1=r1(Er,i),g(3,i),g(4,i);a3=F(B(Er[i],x4i),_B(e3,i))
      if i<6:
       o,m=cR(V,[a1,y,a3]+m,1);p(10,i,o);M,e=cR(V,[o,g(5,i)]+e,1);e.append(g(6,i));p(12,i,M)
       if i==5:H=ls(m);f=ls(e)
      else:
       if i in(6,20,25,31):o,m=cR(V,[a1,y,a3]+m,Z);P,H=cR(V,[a1,F(y,i!=31),F(B(N(Er[31]),x4i),_B(e3,31))if i==31 else a3]+H,Z)
       else:u,l=f1(V,(a1,y,a3),0,1);o,m=cR(V,[u]+m,1);m.append(l);P,H=cR(V,[u]+H,1);H.append(l)
       p(10,i,o);p(11,i,P)
       if i not in QV:u,l=g(5,i),g(6,i);M,e=cR(V,[o,u]+e,1);e.append(l);q61,f=cR(V,[P,u]+f,1);f.append(l)
       else:
        nbi,s0i=g(5,i),F(g(6,i),_B(s0c,i));y4i=Y4[i]if _B(cm0,i)else C0
        if i in(9,18,29,31):M,e=cR(V,[o,nbi,s0i,y4i]+e,Z);q61,f=cR(V,[P,nbi,F(s0i,i!=31),Y4[31]if i==31 else y4i]+f,Z)
        else:u,l=f1(V,(nbi,s0i,y4i),0,1);hc_=[]if(ic(l)and not l.v)else[l];M,e=cR(V,[o,u]+e,1);e+=hc_;q61,f=cR(V,[P,u]+f,1);f+=hc_
       p(12,i,M);p(13,i,q61)
     del Er
     for a4,sE,sQ in((0,10,12),(1,11,13)):
      m_=m0|(a4<<3);vm_=g(7,m_);cm=CF[m_];E=[g(10 if i<6 else sE,i)for i in R3];e4c={};d5c={};lec={};cA=C0
      for i in R3:
       y=r1(E,i)
       if i>=2:
        a5,a7=g(2,i-2),F(g(9,i-2),i==31 and a4)
        if i<13:e4c[i]=a5;d5c[i]=a7
        li,cA=f1(V,(y,X(a5,B(E[i],a7)),cA),0,i<31)
       else:li=y
       if i<4:lec[i]=li
       else:p(14,i,li)
      c=C0
      for i in rg(2,32):ei,c=f1(V,(E[i],c),_B(D6,i),i<31);E[i]=uw(ei)
      kB=[];rec={}
      for i in R3:
       bs=[r1(E,i),(C1 if _B(d3,i)else C0)if i<16 else g(sg,i-16)]+kB
       if i>=2:a5=e4c[i]if i<13 else g(2,i-2);a7=d5c[i]if i<13 else F(g(9,i-2),i==31 and a4);bs.append(X(F(a5,_B(E4,i)),B(E[i],F(a7,_B(E5,i)))))
       ri,kB=cR(V,bs,iN(i<31))
       if i<4:rec[i]=ri
       else:p(15,i-4,ri)
      del E,e4c,d5c;Q=[g(12 if i<6 else sQ,i)for i in R3];gxc={};T={};kC=[]
      for i in R3:
       bs=[r0(Q,i),lec[i]if i<4 else g(14,i)]+kC
       if i>=2:
        gx=F(Z4[i],_B(cm,i))if i in CB else g(16,i-2)
        if i<16 and i not in CB:gxc[i]=gx
        bs.append(B(Q[i],gx))
       li,kC=cR(V,bs,iN(i<31))
       if i<12:T[i]=li
       else:p(14,i,li)
      del lec;c=C1
      for i in rg(2,32):qi,c=f1(V,(Q[i],c),0,i<31);Q[i]=uw(qi)
      kD=[];bad=C0
      for i in R3:
       bs=[r0(Q,i),rec[i]if i<4 else g(15,i-4)]+kD
       if i>=2:bs.append(B(Q[i],(F(Z4[i],_B(cm,i))if i in CB else gxc[i])if i<16 else(N(g(sg,31))if(i==31 and a4)else g(sg,i))))
       ri,kD=cR(V,bs,iN(i<31));df=xt(V,T[i]if i<12 else g(14,i),ri);bad=df if i==0 else ot(V,bad,df)
      del Q,gxc,rec,T;hv=uw(aS(V,nt(V,bad),vm_))
      if Br(hv):
       for ln in _zh(V,hv):hf[ln].append(m_)
  return su(1 for k,h in en(hs)if sr(hf[((k&7)<<5)|(k>>3)])!=_sc(*h[:4])),V.ops-t0,su(lN(x)for x in hf),V
 at,bt,vm14=tC;hs0=[(G.u32(),G.u32()&~cb,65535,G.u32(),G.u32())for _ in rg(256)];m0,o0,h0,_=_run(hs0)
 if nb:return m0,o0,h0
 C=ls(hs0);C[0]=(at,bt,vm14,0xC2F3659D,G.u32());bc,_=Q0(GP[0],GP[1]);gb=GP[1]&~cb;gv=(1<<su(_B(GP[1],b)<<i for i,b in en(CB)))|1365
 for j,cx in en(ls(bc.keys())[:57]):C[j+1]=(GP[0],gb,gv,cx,G.u32())
 m1,o1,fc,I=_run(C);oH=I.ops;A,S,B,O,X,L,R,J=I.A,I.S,I.B,I.O,I.X,I.L,I.R,I.Ld;ln=1;ro=L(B(ln,31),5);sh=B(ln,224);cx=R(J(A(AX,ro)),sh);e5h=B(R(J(A(A5,ro)),sh),_3);mt=R(J(A(AT,ro)),sh);Qw=J(A(AQ,L(B(R(mt,25),63),6)));U=R(J(A(774144,B(R(mt,1),131040))),B(L(mt,2),192));z,ba=B(U,_3),B(R(U,32),_3);Y,aB=O(ba,CF[4]),B(A(z,C4),_3)
 s02=rk(I,O(z,L(Y,64)),2,13,22);v5=B(S(S(A(Y,CM_),s02),B(z,CX)),_3);v6=B(A(A(A(C6,rk(I,v5,6,11,25)),X(e3,B(v5,X(aB,e3)))),A(rk(I,B(A(z,CK),_3),17,19,10,1),cx)),_3);a6=B(A(A(v6,n2),A(R(s02,64),X(z,B(X(Y,z),X(z,q3))))),_3);ho=I.ops-oH;k_=((ln&31)<<3)|(ln>>5);assert z==C[k_][0]and ba==C[k_][1]and(cx&_3)==C[k_][3]and e5h==C[k_][4]and Qw==su(gH[j]<<(32*j)for j in R9)and fc>=58 and o1<=o0+32*fc and ho<=78
 vp();return m0+m1,o0,ho,o1
def _v8(G):
 V=wR_();A,S,B,O,X,L,R,Br=V.A,V.S,V.B,V.O,V.X,V.L,V.R,V.Br;I=lambda x:rk(V,x,2,13,22);e=lambda x:rk(V,x,6,11,25);J=lambda x:rk(V,B(x,_3),7,18,3,1);K=lambda x:rk(V,B(x,_3),17,19,10,1);t=lambda x,y,z:X(z,B(x,X(y,z)));mj=lambda x,y,z:X(y,B(X(x,y),X(y,z)))
 def M(f,j,a,k,b,c,l,m,n):
  H,N,q2,q3,q4,q5,q6=B(f,_3),R(f,32),R(f,64),R(f,96),R(f,128),R(f,160),R(f,192);o=B(A(j,a[3]),_3);p=B(A(S(P,B(j,M8^_E[0])),B(o,K1)),_3);h=I(O(O(H,L(m,64)),O(L(p,128),L(o,192))));p0=X(H,N);T=B(A(p,S(S(q3,h),X(N,B(p0,X(N,q2))))),_3);u=X(p,H);D1=S(o,A(R(h,128),X(H,B(u,p0))));e1=B(A(D1,q2),_3);q=e(O(O(T,L(e1,64)),L(n,128)));w2=S(S(S(S(S(U,R(h,192)),X(p,B(X(o,p),u))),q5),R(q,64)),t(e1,T,q4));v=A(S(S(S(A(J(w2),D1),q6),q),t(T,q4,q5)),a[11]);w=A(A(R(q,128),X(c,B(n,DV))),v);z7=A(A(w,A(R(h,64),B(m,W))),CZ)
  if Br(B(X(mj(z7,m,b),mj(z7,A(m,4),Y)),_3)):return False
  r=B(A(n,D6),_3);u7=B(A(A(A(e(r),X(s,B(r,Z))),v),CU),_3);v7=B(A(w,CV),_3);C=e(O(u7,L(v7,64)));return not Br(B(S(A(A(CD,C),t(u7,r,U5)),A(R(C,64),t(v7,n,l))),_3))
 k,b=0x678A36D0,0x5E28A3C8;B5=(b+AF)&_3;a=_S[0];c=(k+_A[7]-S0(_A[10])-Mj(_A[10],_A[9],_A[8]))&_3;l=(b+_A[8]-S0(k)-Mj(k,_A[10],_A[9]))&_3;D,E=sT(),sT();mm=0;F1=K(V.S(V.S(l,(_A[8]+_E[4]+_K[15])&_3),V.A(e(c),t(c,_E[6],_E[5]))));P,K1,U=D2[0];DV=l^c;W=b^k;a2=b&k;s=c^E4;U5=l^512;Z=U5^s;CD=(s-c)&M8;Y=(b+AF)&M8;F=(_E[6]+_K[17])&_3;KP=(_Q[6]+_K[17])&_3;CX=(F1-_K[1])&M8;CZ=(F+CX+a2)&M8;CV=(_A[10]+F+CX)&M8;CU=(KP+_P[10]+CX)&M8
 for _ in rg(128):
  Q=G.aI(8);f=su(Q[i]<<(32*i)for i in R9);j=(G.u32()&(~F7&_3))|EF;o=(j+a[3])&_3;e4=(a[4]-cH(_E[0],a[0],j))&_3;p=(e4+a[5]+Mj(_A[0],a[1],o))&_3;e3=(_A[0]+Q[0]-S0(a[1])-Mj(a[1],o,p))&_3;w7=(_E[0]-_A[0]-e3-S1(a[0])-cH(a[0],j,e4)-_K[7])&_3;m1,mp=_rp(Q,j,w7,a[0],a[1],a[2],a[11],k,b);_,_,aa,ea=Sh(Q,m1,R8);_,_,ab,eb=Sh(Q,mp,R8);m,n=aa[20],ea[20];o0=V.ops;g=M(f,j,a,k,b,c,l,m,n);d=V.ops-o0;rm=(Mj(aa[21],m,b)==Mj(aa[21],(m+4)&_3,B5));(E if rm else D).add(d);mm+=g!=(rm and(((c^E4)-c+S1(eb[21])-S1(ea[21])+cH(eb[21],(n+D6)&_3,l^512)-cH(ea[21],n,l))&_3)==0)
 return mm,mX(D),mX(E)
def _cl(x=0):
 T=Dc(1<<32);v=Dc(cF);y=Dc(2).ln();p=Dc("2427.4970");i=Dc("0.015594");A=Dc("2.68622e-11");B=Dc("1.0002");q=(p/T)*i*A;d=(Dc("2425.0")/T)*Dc("0.015460")*Dc("2.61398e-11");r=Dc("4747.1");E=Dc(5000)/T*r;c9=Dc("0.9998");e=(-Dc("0.61").ln()/((1-E)*c9)).quantize(Dc("0.00001"),rounding=RC);f=e/q;M=Dc(54903);j=Dc(2)**Dc(pD);k=Dc("21.90");g=Dc("248.3");G=256*g*c9;cW=M*(-Dc("0.01").ln()/1500+G/Dc(1<<61))/G
 pC=Dc("0.028635");s6=Dc("0.006399");pB=Dc("0.085747");s=lambda h,m=M:h+(Dc(6)+pB*Dc("32.0")+pC*(Dc("33.0")+Dc("68.5")))+(pC*(m/256)+s6*Dc("110.0")+cW)+s6*Dc("109.9719")+Dc("0.0032")+Dc("0.375");a=s(k);l=lambda o,N=f,w=B:(N*o*w/v+j).ln()/y;b=lambda o,N=f:rn(fl(l(o,N)),5);t=lambda z:fl(((z*Dc(100000)).to_integral_value(rounding=RC))/Dc(100000));n=(Dc("2446.8465")/T)*Dc("0.015662")*Dc("2.797874e-11")
 if x:return{"cs_m":fl(M),"sens_fl":b(a+M/G),"sens_sb_x2":b(a,(-Dc("0.61").ln()/((1-2*E)*c9)).quantize(Dc("0.00001"),rounding=RC)/q),"sens_hot_x2":b(a+k),"sens_h3_m1":b(a,f*2),"sens_zero":b(a,f*p/Dc("1488")),"sens_rf1_nomix":b(a+pB),"sens_s18_nomix":b(a+s6*Dc("34.0281")),"sens_c7_tail":b(a,e/d),"sens_cold_cap":b(a+4*M/G)}
 c=t(l(a));u=fl(f)/fl(g);C=2.0*u*((0.0002*fl(g)*fl(a))/1650000.0)**2;D=2.0*u*((0.0002*fl(g))/BM)**2
 return{"peak_ram_bytes":PB,"memory_log2_bytes":20.0,"preprocessing_log2":fl(pD),"ops_per_sol":fl(a),"hot_np":fl(k),"b_max":BM,"sb":fl(r),"mu_req":fl(e),"primary_time_log2":c,"primary_scalar_score":c,"base_ledger":t(l(Dc("43.813714643281"),Dc("0.49702")/d,Dc("1.0001"))),"sens_pt":b(s(Dc("21.48")),e/n),"h_work_exp_log10":rn(math.log10(C),3),"h_yield_exp_log10":rn(math.log10(D),3),"p_succ_bonferroni_lb":rn(fl(Dc(1)-(-(e*(1-E)*c9)).exp()),6)}
def _dc():
 if tu((_E[r-7]-_A[r-7]-_E[r-11]-S1(_E[r-8])-cH(_E[r-8],_E[r-9],_E[r-10])-_K[r])&_3 for r in(11,12,13))!=(0x747559FC,0x990A7AF6,0x9DD8E59F)or not all(((s0((w-4)&_3)-s0(w))&_3)==((ND-WD)&_3)for w in _W8):return 0
 k=((_Q[1]-_E[1])-(_P[1]-_A[1])-(S1(_Q[0])-S1(_E[0]))+4)&_3;e=[sT()for _ in rg(33)];e[32]={0,1}
 for i in rg(31,-1,-1):
  x,f,y,d=_B(_E[0],i),_B(_Q[0],i),_B(432856834,i),_B(k,i)
  for c in(0,1):
   for z in(0,1):
    s=(y if x else z)+d+c
    if(s&1)==(y if f else z)and(s>>1)in e[i+1]:e[i].add(c)
 l=g=0;m={0}
 for i in R3:
  x,f,y,d=_B(_E[0],i),_B(_Q[0],i),_B(432856834,i),_B(k,i);o=[0,0];n=sT()
  for c in m:
   for z in(0,1):
    s=(y if x else z)+d+c
    if(s&1)==(y if f else z)and(s>>1)in e[i+1]:n.add(s>>1);o[z]=1
  l|=(not o[1])<<i;g|=(not o[0])<<i;m=n
 if(l|g)!=F7 or g!=EF:return 0
 for v in R3:
  d,h,j=_B(v,4),_B(v,3),v&7;p=j+(h<<31)+(d<<13)
  if(((432856834+p)&_3)-((0xC2745B13+p)&_3))&_3!=((432856834-0xC2745B13)&_3)or((s0((0x8E7ED88F-j+(h<<31)-(d<<13))&_3)-s0(((0x8E7ED88F-j+(h<<31)-(d<<13))&_3)+DD&_3))&_3)!=(T2 if d else T1):return 0
 for r in sM("v7der",1).u32s(32):
  w=(r&~VM&_3)|VV
  for a,b,q in((20,5,1),(23,8,0),(24,13,0)):w^=((_B(w,a)^_B(w,b)^q)<<b)
  if((s0((w+WD)&_3)-s0(w))&_3)!=((-4)&_3):return 0
 return 1
def _br(l,z=16,n=239616):
 r,s,A=_A[9],_A[10],_E[6];a=[];t=[]
 for c,(d,f,V)in en(l):
  o,B,_,_=_a5(d,0);p,q,g=o^E4,s1(B),(S0(d)+Mj(d,s,r))&_3;b={};u=[]
  for m in R6:
   if not _B(V,m):continue
   e=f|CF[m];i=(e+_A[8]-g)&_3;v=(C6+S1(i)+cH(i,o,A)+q)&_3;C=(v-r+S0(e)+Mj(e,d,s))&_3;u.append((e,(e+AF)&_3,i,i^512,v,C));D,_=Q0(d,e)
   for E,F in D.items():
    w=Q2(F,z)
    if w:k=gk(E);b[k]=b.get(k,0)+w
  t.append((d,o,p,u))
  for k,y in b.items():a.append((y,c,k))
 a.sort(key=lambda x:(-x[0],x[1],x[2]));j={}
 for y,c,k in a:
  if lN(j)>=n:break
  h=(k^(k>>21))&2097151
  if h not in j:j[h]=(c<<2)|(k>>21)
 return j,t
def _rc(G,H,s,h=R8,d=False):
 I,i,J,j=_A[10],_P[10],_E[6],_Q[6]
 for a in s:
  Q=a if d else Sh(IV,a,h)[0]
  for c in _S:
   for y,K in X8(Q[0],c):
    t=X7(Q,y,c[0],c[1],c[2]);k=W5(t);e=G.get((((k>>5)&8191)<<8)|(k>>18))
    if e is None or(e&3)!=(k&3):continue
    u,z,l,L=H[e>>2]
    for v,A,B,C,M,N in L:
     q=(M+t)&_3;r=(N+t)&_3;f=(q+D6)&_3;w=(r+4)&_3;g=(J+S1(q)+cH(q,B,z)+_K[17])&_3;m=(j+S1(f)+cH(f,C,l)+_K[17])&_3;n=(S0(r)+Mj(r,v,u))&_3;o=(S0(w)+Mj(w,A,u))&_3
     if((m+o-g-n)&_3):continue
     b,p=_rp(Q,y,K,c[0],c[1],c[2],c[11],u,v);x=(s1(b[15])+b[10]+s0(b[2])+b[1])&_3;D=(g+x+n)&_3;E=(I+g+x)&_3;F=(i+m+x)&_3
     if Mj(D,r,v)!=Mj(D,w,A)or(((l-z)+S1(F)-S1(E)+cH(F,f,C)-cH(E,q,B))&_3):continue
     O,_,_,_=Sh(Q,b,h);P,_,_,_=Sh(Q,p,h)
     if O==P and b!=p and(ar(aJ(b),h,Q)==ar(aJ(p),h,Q)if d else vt(a,b,p,h)[0]):return(Q if d else a,b,p)
 return None
def _vs():
 k=_dc();V=wR_();f=SX;n=0
 for _ in rg(64):d=f;d^=(d<<13)&M4;d^=d>>7;d^=(d<<17)&M4;t=V.X(f,V.B(V.L(f,13),M4));t=V.X(t,V.R(t,7));f=V.X(t,V.B(V.L(t,17),M4));n+=f!=d
 h=wR_();a=0;c=1
 for _,j in rR:
  if j&31:c=0
  h.St(a,42405);h.St(a+j-32,23130);c&=(h.Ld(a)==42405 and h.Ld(a+j-32)==23130);a+=j
 c&=a==PB;p,q,r,s=d4();e=zlib.crc32(b"".join(x.to_bytes(16,"big")for x in p+q+s)+b"".join(x.to_bytes(4,"big")for x in r));l=GP[1]&~(su(1<<b for b in CB));g=su(_B(GP[1],b)<<i for i,b in en(CB));o,u=_br([(GP[0],l,1<<g)],16);m=_rc(o,u,[gH],R8,True)
 return{"cdr_ok":k,"e2e_ok":iN(m is not None and m[1]==_G1 and m[2]==G1P),"mini_cl":lN(o),"n_reg":lN(rR),"disj_ok":c,"peak_ram_bytes":PB,"slack_b":PB-a,"dp4_crc":e,"s0_peak":524288,"s2_scr":16384,"ovl_b":15360,"s2_load":rn(1381/2048.0,4),"xs_mism":n,"xs_ops":V.ops//64,"s0_l2":rn(math.log2(52300*3600*2.8e9*8/fl(cF)),5),"pre_l2":fl(pD)}
SR=[0]*32
for _j in R3:
 _col=S1(1<<_j)
 for _b in R3:
  if _B(_col,_b):SR[_b]|=1<<_j
def Q9(i,l):
 j=[]
 def b(a,d,k,e,f,u):
  if a==32:j.append((k,e,f));return
  h=_B(i,a);c=k|((h^d)<<a)
  if h==d:b(a+1,h,c,e,f,u)
  else:
   g=(i>>(a+1))&1 if a<31 else 0;b(a+1,g,c,e|(1<<a),f|(g<<a),u)
   if u<l:b(a+1,1-g,c,e|(1<<a),f|((1-g)<<a),u+1)
 b(0,0,0,0,0,0);return j
def Q5(e):
 b=[0]*32;d=[0]*32;a=[False]*32
 for m,r in e:
  while m:
   c=(m&-m).bit_length()-1
   if a[c]:m^=b[c];r^=d[c]
   else:b[c]=m;d[c]=r;a[c]=True;break
  if m==0 and r!=0:return None
 for p in rg(31,-1,-1):
  if a[p]:
   for q in rg(p):
    if a[q]and _B(b[q],p):b[q]^=b[p];d[q]^=d[p]
 return su((1<<p)for p in R3 if a[p]and d[p]),[(1<<f)|su((1<<p)for p in R3 if a[p]and _B(b[p],f))for f in R3 if not a[f]]
_X6=Q9(D6,1);_X7=Q9(D7,0)
def _gf(p,q,a,c,e,r):
 for j,f,l in p:
  if a and(f&a)and((l&a)!=c):continue
  g=S1(j);m=q&~f&_3;h=[b for b in R3 if _B(m,b)]
  if lN(h)>e:continue
  s=f|a|m
  for t in rg(1<<lN(h)):
   i=l|c
   for k,b in en(h):
    if _B(t,k):i|=1<<b
   d=(g-r(i,j))&_3
   if d&1:continue
   n=d>>1
   for v in(n,n|(1<<31)):
    if v&~g&_3:continue
    o=Q5([(1<<b,_B(i,b))for b in R3 if _B(s,b)]+[(SR[b],_B(v,b))for b in R3 if _B(g,b)])
    if o is not None:yield o
def Q0(d,b):
 B,i,l=_A[9],_A[10],_E[6];f,t,a,_=_a5(d,b);c,h,j=f^E4,a^512,(b+AF)&_3;k=(C6+S1(a)+cH(a,f,l)+s1(t))&_3;u=(k-B+S0(b)+Mj(b,d,i))&_3;v=(_P[9]+_Q[5]+S1(h)+cH(h,c,_Q[6])+_K[16]+s1(t))&_3;C=(v-_P[9]+S0(j)+Mj(j,d,_P[10]))&_3;m=(((v-k)&_3)==D6 and((C-u)&_3)==4);D,n,w=(u-k)&_3,(_P[10]-i)&_3,(_Q[6]-l)&_3;E=_B(a,27);o={}
 for F,p in _gf(_X6,E5,1<<27,E<<27,32,lambda y,G:(D7-n-w-(cH(y^G,h,c)-cH(y,a,f)))&_3):
  if lN(p)>18:continue
  x=F
  for g in rg(1<<lN(p)):
   if g:x^=p[(g&-g).bit_length()-1]
   e=(x+D)&_3;q=(e+4)&_3
   if((n-(S0(q)-S0(e)+Mj(q,j,d)-Mj(e,b,d)))&_3)==D7:
    r=(x+D6)&_3
    if((n+w+S1(r)-S1(x)+cH(r,h,c)-cH(x,a,f))&_3)==D7:
     z=(x-k)&_3
     if z not in o:s=(i+l+S1(x)+cH(x,a,f)+_K[17])&_3;A=(s-i+S0(e)+Mj(e,b,d))&_3;o[z]=(b,j,e,q,a,h,x,r,(s-A)&_3,(A-s)&_3)
 return o,m
def Q2(B,j):
 l,m,e,f,n,o,p,c,_,q=B
 if(~(f^m)&~(e^l)&_3)&(f^e):return 0
 g=h=r=0
 for b in R3:
  x,y,i,s=_B(e,b),_B(l,b),_B(f,b),_B(m,b)
  if i!=s and x==y:g|=1<<b;h|=x<<b
  elif i==s and x!=y:g|=1<<b;h|=i<<b
 for t,u in _gf(_X7,(p^c)|(n^o),0,0,7,lambda v,C:(-(D4+(cH(v^C,c,o)-cH(v,p,n))))&_3):
  w=lN(u);a=(SX^t^((q<<13)&M4))&M4 or 1;z=0
  for _ in rg(j):
   a^=(a<<13)&M4;a^=a>>7;a^=(a<<17)&M4;A=t;d=(a>>32)&((1<<w)-1)
   while d:k=(d&-d).bit_length()-1;d&=d-1;A^=u[k]
   if((A+q)&_3&g)==h:z+=1
  r+=(z<<w)//j
 return r
def Q3(l,G,n):
 m,o,c,d,p,q,s,e,f,_=l;a,b=d^o,c^m
 if(~a&~b&(d^c))&_3:return 0.0
 j=a^b;t=(a&~b&c)|(~a&b&d);g=_3^j;h=0
 for r in G.u32s(n):
  i=(((r&g)|t)+f)&_3;k=(i+D7)&_3
  if((D4+S1(k)-S1(i)+cH(k,e,q)-cH(i,s,p))&_3)==0:h+=1
 return(h/n)*(2.0**-bin(j).count("1"))
def rv(h):
 ei=h["experiment_id"];b=[];HS=_hs(h,16,40,24);HE=_hs(h,7,4,30)
 for j in h["trials"]:
  t,F=j["trial"],j["seed"]
  if t==0:
   G=sR(f"{ei}:t0",F);W,X,N,O=Sh(gH,_G1,37);Y,Z,P,R=Sh(gH,G1P,37);k=iN(W==Y and ar(aJ(_G1),37,gH)==ar(aJ(G1P),37,gH)and tu(N[7:18])==_A and tu(P[7:18])==_P and tu(O[11:18])==_E and tu(R[11:18])==_Q and[i for i in rg(37)if X[i]!=Z[i]]==[7,8,10,15,23,24]and all(N[r]==P[r]and O[r]==R[r]for r in rg(28,41)));l=iN(vt(_50,_51,r5,25)[0]);m=iN(vt(p4,q4_,r4,24)[0])
   n,g=_vb(G);S,p=su(r["observations"]["mm"]for r in HS),rn(HS[-1]["observations"]["R"],3);q,c,I,s,v=_vr(G);w,y,z,_=_vc(G);d,A,e=_v8(G);f=rn(g/(256.0*255.0),4);Ok=iN(k and l and m and n==0 and g==73589 and S==0 and q==0 and w==0 and d==0 and HS[-1]["observations"]["ok"]==1 and p<21.90 and c==6 and I<=38.0 and s<=39.0 and v==67 and y==54903 and z<=78 and A==105 and e==144)
   b.append(TD(t,{"all_checks_ok":Ok,"table5_witness_ok":k,"std25_and_std24_ok":iN(l and m),"bs_block0_mism":n,"bs_block0_ops":g,"hot_static_mism":S,"hot_static_ops_per_sol":p,"rf1_mism":q,"rf1_miss_ops":c,"rf1_hit_ok_max":s,"cold_recon_push_ops":v,"cs_cube_mism":w,"cs_cube_det_ops":y,"cs_cube_handoff_ops":z+32,"step18_abort_mism":d,"step18_worst_ops":e}))
  elif t==1:b.append(TD(t,_cl()))
  elif t==15:b.append(TD(t,_cl(1)))
  elif 2<=t<=5:
   G=sR(f"{ei}:live:{t}",F);Q,_,_,_=Sh(IV,G.aI(16),R8);B=Q[0];J,K=f4(B);C=[];D=sT();U=L=0
   for E,a in en(_S):
    if not(_B(J,E)and _B(K,E>>2)):continue
    for H,w7 in X8(B,a):
     V=X7(Q,H,a[0],a[1],a[2]);D.add(V);C.append(V)
     if L<8:
      m1,mp=_rp(Q,H,w7,a[0],a[1],a[2],a[11],GP[0],GP[1]);_,_,aa,ea=Sh(Q,m1,R8);_,_,ab,eb=Sh(Q,mp,R8);U+=not(tu(aa[7:18])==_A and tu(ab[7:18])==_P and tu(ea[11:18])==_E and tu(eb[11:18])==_Q);L+=1
   b.append(TD(t,{"live_sols":lN(C),"live_unique_c16":lN(D),"e2e_checked":L,"e2e_mismatches":U}))
  elif t==6:b.append(TD(t,_vs()))
  elif 7<=t<11:b.append(HE[t-7])
  elif 11<=t<=14:
   G=sR(f"{ei}:det:{t}",F);r=[_vc(G,1)for _ in rg(4)];o=[x[1]for x in r];b.append(TD(t,{"det_n":lN(r),"det_min":mn(o),"det_max":mX(o),"det_mism":su(x[0]for x in r),"det_hits":su(x[2]for x in r)}))
  elif 16<=t<56:b.append(HS[t-16])
  else:b.append(TD(t))
 return b
def ru(f):
 ei=f["experiment_id"];C=D=0
 for p,q,K,L,r in cR_:d,_=Q0(p,q);e=[(c,n)for c,n in sr((c,Q2(k,16))for c,k in d.items())if n];D+=lN(e);C+=iN(lN(e)==K and su(n for _,n in e)==L and zlib.crc32((",".join("%08x:%d"%(c,n)for c,n in e)).encode())==r)
 M,N,u=tC;a=g=E=0;l,b=sT(),sT()
 for m in R6:
  if not _B(u,m):continue
  E+=1;d,v=Q0(M,N|CF[m]);g+=not v;a+=lN(d)
  for F in d:l.add(gk(F));b.add(W7(F))
 w=[GP]+[(x[0],x[1])for x in cT];y=24;o=[];z=[];h=0
 for O,(p,q)in en(w):
  d,_=Q0(p,q);i=[x for x in((c,Q2(k,32),k)for c,k in d.items())if x[1]]
  if O==0:h=iN(any(c==11863576 for c,_,_ in i))
  i.sort(key=lambda x:(-x[1],x[0]));o.extend(x[2]for x in i[:y]);z.extend(x[2]for x in i[::mX(1,lN(i)//y)][:y])
 A=[];HU=_hs(f,8,24,16)
 for j in f["trials"]:
  t,P=j["trial"],j["seed"]
  if t<8:
   G=sM(f"{ei}:ho:{t}",P);H=[Q3(s,G,256)for s in o];I=[Q3(s,G,64)for s in z];J=su(H)/lN(H);B=su(I)/lN(I);A.append(TD(t,{"cpp_ok":C,"cpp_n":D,"gz_ok":h,"c1_corners":E,"c1_vbad":g,"c1_kpi":a,"c1_cl":lN(l),"c1_nofold":lN(b),"c1_saved":lN(b)-lN(l),"c1_ratio":rn(a/lN(l),2),"n_ranked":lN(o),"ho_draws":256*lN(o)+64*lN(z),"ho_r_e6":rn(J*1e6,3),"ho_u_e6":rn(B*1e6,3),"r_over_u":rn(J/B,3)if B>0 else 0.0}))
  elif 8<=t<32:A.append(HU[t-8])
  else:A.append(TD(t))
 return A
def Q6():
 M=[0]*32;I=[1<<j for j in R3]
 for j in R3:
  a=s0(1<<j)
  for r in R3:
   if _B(a,r):M[r]|=1<<j
 for c in R3:
  p=c
  while p<32 and not _B(M[p],c):p+=1
  M[c],M[p]=M[p],M[c];I[c],I[p]=I[p],I[c]
  for r in R3:
   if r!=c and _B(M[r],c):M[r]^=M[c];I[r]^=I[c]
 return tu(I)
_SI=Q6();Z0=lambda y:su((1<<r)for r in R3 if((_SI[r]&y).bit_count()&1))
def _iQ(g,r,l,f,s,t,F,G,H,I,n,u,v,w,x):
 h=(g+S0(_A[1])+Mj(_A[1],_A[0],f)-_A[2])&_3;k=(_E[1]-_A[1]-S1(_E[0])-_K[8]-s-cH(_E[0],l,g))&_3;i=(k+S0(_A[0])-_A[1]+Mj(_A[0],f,h))&_3;J=(_E[0]-2*_A[0]-S1(l)-_K[7]+S0(f)+Mj(f,h,i)-cH(l,g,k))&_3;j=(J-r)&_3;d=(_A[0]+j-S0(f)-Mj(f,h,i))&_3;a=(l-f-S1(g)-cH(g,k,d)-_K[6]-x)&_3;o=(a-f+S0(h)+Mj(h,i,j))&_3;b=(g-h-S1(k)-cH(k,d,a)-_K[5]-w)&_3;p=(b-h+S0(i)+Mj(i,j,o))&_3;c=(k-i-S1(d)-cH(d,a,b)-_K[4]-v)&_3;y=(c-i+S0(j)+Mj(j,o,p))&_3;m=(d-j-S1(a)-cH(a,b,c)-_K[3]-u)&_3;M,K,N,z=_a5(F,G);A=(_E[2]-_A[2]-S1(_E[1])-cH(_E[1],_E[0],l)-_K[9]-g)&_3;B=(H-A-s0(n))&_3;C=Z0((I-s1(z)-t-n)&_3);q=(a-o-S1(b)-cH(b,c,m)-_K[2]-C)&_3;D=(b-p-S1(c)-cH(c,m,q)-_K[1]-n)&_3;L=(c-y-S1(m)-cH(m,q,D)-_K[0]-B)&_3;E=(B,n,C,u,v,w,x,r,s,A,t,0x747559FC,0x990A7AF6,0x9DD8E59F,K,z);e=ls(E);e[7]=(e[7]+WD)&_3;e[8]=(e[8]-4)&_3;e[10]=(e[10]+DD)&_3;e[15]=(e[15]+4)&_3;return(j,o,p,y,m,q,D,L),E,tu(e)
def rt(I):
 ei=I["experiment_id"];c8=iN(all(((s0((w-4)&_3)-s0(w))&_3)==((ND-WD)&_3)for w in _W8));tok=iN(((s0(_T1)-s0((_T1+DD)&_3))&_3)==T1 and((s0(_T2)-s0((_T2+DD)&_3))&_3)==T2 and((s1((_Y2+ND)&_3)-s1(_Y2))&_3)==T2 and((s1((_Y1+ND)&_3)-s1(_Y1))&_3)==T1);wok=iN(Sh(wQ,wM,R8)[0]==Sh(wQ,wP,R8)[0]and wM!=wP and ar(aJ(wM),R8,wQ)==ar(aJ(wP),R8,wQ));z3,aH=_A[10],_E[6];V=[]
 for J,K,cl in[(GP[0],GP[1],(11863576,))]+ls(cT):
  bc,_=Q0(J,K);W,X,v5,Y=_a5(J,K)
  for C in cl:
   if C in bc:V.append((J,K,W,X,Y,C,(s1(X)+C)&_3,bc[C]))
 p25,p26=3293184.0/(1<<32),637534208.0/(1<<32);ou=[];HT=_hs(I,8,48,24)
 for L in I["trials"]:
  t,sd=L["trial"],L["seed"]
  if t<8:
   G=sR(f"{ei}:smc:{t}",sd);M=[]
   for ie in rg(lN(V)):
    J,K,W,X,Y,C,ao,st=V[(ie+t*7)%lN(V)];a5_,b5_,k,u,ac,N,l,O,dc_,_=st;m,n=u^b5_,k^a5_
    if(~m&~n&(u^k))&_3:continue
    mm=m^n;mv=(m&~n&k)|(~m&n&u);inv=_3^mm;t7_=(aH+S1(l)+cH(l,ac,W)+_K[17])&_3
    for r in G.aI(1536):
     z7=(r&inv)|mv;P=(z7+dc_)&_3;u7=(P+D7)&_3
     if((D4+S1(u7)-S1(P)+cH(u7,O,N)-cH(P,l,ac))&_3)==0:
      x7=(P-z3-t7_)&_3;D=_S[G.u32()&127];e5=(G.u32()&~F7&_3)|EF;Z=(G.u32()&~VM&_3)|VV
      for a,b,t_ in((20,5,1),(23,8,0),(24,13,0)):Z^=((_B(Z,a)^_B(Z,b)^t_)<<b)
      w1=G.u32();M.append((e5,Z,D[0],D[1],D[2],(D[7]-e5)&_3,D[11],J,K,W,X,Y,C,ao,x7,w1,Z0((x7-s1(Y)-D[11]-w1)&_3),k,z7,ac,N,l,O,P,u7));break
    if lN(M)>=16:break
   e=M[0];q_,b1_,p1_=_iQ(e[0],e[1],e[2],e[3],e[4],e[6],e[7],e[8],e[12],e[14],e[15],286331153,572662306,858993459,0x44444444);_,bw,ba,be=Sh(q_,b1_,20);_,Q,bap,R=Sh(q_,p1_,20);bok=iN(bw[16]==e[13]and bw[17]==e[14]and Q[16]==bw[16]and Q[17]==bw[17]and ba[21]==e[18]and be[21]==e[23]and R[21]==e[24]and ba[22]==bap[22]and be[22]==R[22]);r9,v,x,y,pl=3072,32768,12288,24576,lN(M);E=[];q9=G.aI(r9*2)
   for i in rg(r9):
    p=M[q9[2*i]%pl];o=q9[2*i+1];h=(s1(p[13])+0x747559FC+s0(o)+p[16])&_3;t1=(p[9]+S1(p[23])+cH(p[23],p[21],p[19])+_K[18]+h)&_3;c=(p[7]+t1)&_3;q=(t1+S0(p[18])+Mj(p[18],p[17],p[8]))&_3
    if Mj(q,p[18],(p[17]+4)&_3)==Mj(q,p[18],p[17])and((p[20]-p[19]+cH(c,p[24],p[22])-cH(c,p[23],p[21]))&_3)==0:E.append((p,o,h,q,c))
   z=[]
   if E:
    q0,m9=G.aI(v),lN(E)
    for i in rg(v):
     p,o,h,q,c=E[i%m9];A=q0[i];s=(s1(p[14])+0x990A7AF6+s0(A)+o)&_3;t1=(p[19]+S1(c)+cH(c,p[23],p[21])+_K[19]+s)&_3;f=(p[8]+t1)&_3;d=(f+AF)&_3
     if((p[22]-p[21]+S1(d)-S1(f)+cH(d,c,p[24])-cH(f,c,p[23]))&_3)==0:z.append((p,o,A,h,s,q,c,f,d))
   B=[]
   if z:
    q1_,m0=G.aI(x),lN(z)
    for i in rg(x):
     p,o,A,h,s,q,c,f,d=z[i%m0];S=q1_[i];y0=(s1(h)+0x9DD8E59F+s0(S)+A)&_3;j=(p[17]+p[21]+S1(f)+cH(f,c,p[23])+_K[20]+y0)&_3;g=(j+4)&_3
     if((p[24]-p[23]+S1(g)-S1(j)+cH(g,d,c)-cH(j,f,c))&_3)==0:B.append((p,o,A,S,h,s,y0,q,c,f,d,j,g))
   F=j5=j6=hb=fc=0
   if B:
    q2_,m1_=G.aI(y),lN(B)
    for i in rg(y):
     p,o,A,S,h,s,y0,q,c,f,d,j,g=B[i%m1_];w6=q2_[i];y1=(s1(s)+p[10]+s0(w6)+S)&_3;H=(p[18]+p[23]+S1(j)+cH(j,f,c)+_K[21]+y1)&_3
     if cH(H,g,d)!=cH(H,j,f):continue
     y2=(s1(y0)+p[11]+s0(p[1])+w6)&_3;aA=(q+c+S1(H)+cH(H,j,f)+_K[22]+y2)&_3
     if cH(aA,H,g)!=cH(aA,H,j):continue
     F+=1;y3=(s1(y1)+p[13]+s0(p[4])+p[1])&_3;x3=(s1(y1)+p[13]+s0((p[4]-4)&_3)+((p[1]+WD)&_3))&_3;y4=(s1(y2)+p[14]+s0(p[5])+p[4])&_3;x4=(s1(y2)+p[14]+s0(p[5])+((p[4]-4)&_3))&_3;k5=(((s1(x3)+h+s0((p[6]+DD)&_3)+p[5])&_3)==((s1(y3)+h+s0(p[6])+p[5])&_3));k6=(((s1(x4)+s+s0(0x747559FC)+((p[6]+DD)&_3))&_3)==((s1(y4)+s+s0(0x747559FC)+p[6])&_3));j5+=k5;j6+=k6
     if k5 and k6:
      hb+=1;Q_,T,U=_iQ(p[0],p[1],p[2],p[3],p[4],p[6],p[7],p[8],p[12],p[14],p[15],o,A,S,w6)
      if Sh(Q_,T,R8)[0]==Sh(Q_,U,R8)[0]and T!=U:fc+=1
   q20=(lN(z)/v)*(lN(B)/x)*(F/y)if(z and B and F)else 0.0;qt=q20*p25*p26;ou.append(TD(t,{"cnt8_ok":c8,"tau_ok":tok,"witness_ok":wok,"bijection_ok":bok,"pool19":pl,"h19":lN(E),"r19":rn(lN(E)/r9,6),"h20":lN(z),"h21":lN(B),"h22":F,"dw25":j5,"dw26":j6,"dw26_r":rn(j6/F,5)if F else 0.0,"joint":hb,"sfs_ver":fc,"qtail_l2":rn(math.log2(qt),4)if qt>0 else -99.0}))
  elif 8<=t<56:ou.append(HT[t-8])
  else:ou.append(TD(t))
 return ou
def main():
 D={f'gz37-v8-rf1-{e}':f for e,f in(('verify',rv),('upper-q18',ru),('tail',rt))};W=lambda o:sys.stdout.write(json.dumps(o,separators=(',',':'))+'\n')
 if lN(sys.argv)>1 and sys.argv[1]=='--self-test':W({k:D[f'gz37-v8-rf1-{e}']({'experiment_id':f'gz37-v8-rf1-{e}','trials':[{'trial':i,'seed':s+i}for i in rg(n)]})for k,e,s,n in(('verify','verify',100,64),('upper_q18','upper-q18',200,8),('tail','tail',300,8))});return 0
 q=json.loads(sys.stdin.read());W({'schema_version':1,'trials':D[q['experiment_id']](q)});return 0
if __name__=='__main__':raise SystemExit(main())
