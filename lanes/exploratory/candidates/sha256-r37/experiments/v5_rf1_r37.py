import sys,base64,json,math,zlib,hashlib,struct as _u,random;from decimal import Decimal as Dc,getcontext;getcontext().prec=80;rg=range;en=enumerate;R3=rg(32);R6=rg(16);R0=rg(30);J=rg(8);_B=lambda x,k:(x>>k)&1;IC=lambda x:type(x)is _C;R8=37;_t=tuple;_r=round;_s=sorted;_l=len;_q=list;_n=int;_x=max;_y=sum;_z=set;Je=2644;Jf="50.5145";_HS=20261200
_N=None;No=float
_0=0x747559FC;_1=432856834;_2=0x990A7AF6;_4=0x9DD8E59F;_5=0x517CC1B727220A95;_6=67108863;_7=0x8E7ED88F;_9=0xC2745B13;_a=65535;_b=135168;_c=836633152;_m=16383;_3=0xFFFFFFFF;_U=lambda s:_u.unpack(f'>{len(b:=base64.b85decode(s))//4}I',b);M4=(1<<64)-1;_8=(1<<256)-1;_pr=[x for x in rg(2,312)if all(x%q for q in rg(2,x))][:64];_K=_t(_n(math.cbrt(x)%1*2**32)for x in _pr);_IV=_U('Y6<3NyJxP2JZ|%HrBC%bQ4Ugnn+0f$AA{MeTj0$Z');_GH=_U('&<l@g6lU!MNx`QRd}O~xy@FJszzYn<p*Sa)Um+<i');_dm=lambda m,ds:_t((x+ds.get(i,0))&_3 for i,x in en(m));_G1=_U('y$5ECgFonwXrKO#r6O6{6uE_7?ol|ph&5kG2G!49793CkOly694t}_Zbah$$nF@OLo!I4{SJ(EV!28fU');G1P=_dm(_G1,{7:_c,8:-4,10:163840,15:4});_50=(0x504C454D,0x4F4E3235,0x4C495645,842019382)+(0,)*11+(1421,);_51=_U('YS>gJ2*8#;PzWhGq8*GB?t}KmdQ6)KQ28<}VjKD0j~Ebv@elTm1WJt~uU}{C+S6^9-|{cvnHhlGI2S(k');_5P=_dm(_51,{8:0xE203C000,9:503070720,11:0xE7F66000});_40=(0x504C454D,0x4F4E3234,0x4C495645,842019382)+(0,)*11+(2675,);_41=_U('XJU7H!F)TYZ1EwkS1osy#OitpqWkbzaSN|+;ZgGAP^11{P1g<l_yrqH70RWw)YZg7L`YdE*+Os<vwy)C');_4P=_dm(_41,{8:0x5DFC4000,9:0xA203C000,11:403267584});_A=_U('JE}@^??de7ta8a%vA6%yJwl#4liS@Ri1MuXm7b_om~q=)YB1st+So53');_P=_U('JE}@^??de7ta8a%vA6%yZy=z1<1s?}DyK1y*)^lInUU+CW3li@(s?~0');_E=_U('K5@cNkh@7hAo8z79ytAE=5Ks*sgy^a!Wx|o');_Q=_U('a8JaK%CCvw$<J{!g{|P5AQ$#HulC25hFA{>');Jd=(370692097,370823169,370954241,371085313);J1=_E[0]^_Q[0];_e=0x8426BD20&J1;Jb,Ja=0x3E661EC0,105123392
J8,DD,J7,Jc=_c,163840,0xF8010000,134152192;J4,J2,J9=0xFFFDF000,0xFFDFFE24,0xF77FFE00;J5,J6=0x6001FB3F,0x6002033F;_T1,_T2=_7,243185800;_Y1,_Y2=0x84F60A14,373427019;GP=(0x5BDE5962,0x9B3A6D8A);_WQ=_U('tcg-SytSaB&1oW-QP?ZzE&ybwC!&Qxn(&);MGTS4');_WM=_U('kx*Wt9lCbZ>MrHx$rD?iZ{pgdyl;V^<$plfM@%kg78+0i%WBq!j()g^bah$$nF@OLo!I4{PuKH<AXTmV');_WP=_dm(_WM,{7:_c,8:-4,10:163840,15:4});_TC=(0xE7469EE2,0x5DEA02A0,65343);J3=(10,11,20,31);H=_t(_y(_B(m,b)<<J3[b]for b in rg(4))for m in R6);_CR=_t(t[i:i+5]for t in(_U('Ti#h>n>uZZ0008Y77zdcg|+C#-^Q83Dm0)%0008D8Eyao!1M-iZ^lx<4rIze000BpAYK3f-d?m$'),)for i in rg(0,15,5));Jj=_t((t[i],t[i+1],t[i+2:i+10])for t in(_U('HxYI4@BRe<bUXM(^gH-R6)KbebUXY7qe8sABRaglV?w-s^h5kc!`hW%+HeGt6xx110>Hkt#=yk&Q_2DS)Y5_fg2=+O#>l~R6w-b@XB9QlJL=8Y5V$HJVYg+Nkhmrwfv@Tv{io*OEx%J&eXr)7y|3n-)7@S`8ZyejD>3~)Y$05KEGb}s>oNR)D>?wcYcc^p>oNU5EGb~X<6W6T`r?eh%{`cuZBH1QUQO519!1m>n>ADu?MD<_A3al&UQN@|?;bw#I;y9@4JIPpu@uG?5hfxXtsI{gQ7#@F%`P7tF%-rXZ5*Fg'),)for i in rg(0,60,10))
Jg={h:(m,n)for h,m,n in _u.iter_unpack('>HQQ',zlib.decompress(base64.b85decode('c-mc3p-u!b5PiMdcC*=JcRdQpU*Hf}90|Dq27v)fg26&+5f?(hvwuMF7z~1hP(jXcqL5&3na<4Z0^MvoeKVbTeI2X@(5T@$S%Hl-d$AG8gB_G=r%_BQ>|q(5en<0ulaLAp{o*^}H8Lv5spO<#q$aKuiHvvzJn;#S8CpI4$`Lb)Wvb}tYx~^nGh1aUq69IiqPeIW2`RO_xfLsF9F=@*I7QTJ5b`W37ZA?`X7(Q$9Z{OHzdz|Qn!<#dS!?R?F#&BDMDyd%fP1A6zDTyznfECydte=WPY2nYS0UL@ab({V5%mzOVAlsKSX8lq-4t<`V%M;T`1fG;GFg(ygg`~@6uqc5KZSi6Bu>R6?8kt}^Vs=-2u(-x3aNsAxNS~Zd)>y`?b2HI1gUG>0cA8yjfr}=GYG|kW65^@SD`A+?wWhaYiA_nP37%)Pkoddy?Ia%^0jnIi-)9Be*U)&9r7Ep+8KtD`CTeIG$G}AZ@42mjaeZ7LT`)b2L_#jQ~')))};Jh=_t((i,k<<10)for i,k in en((256,32,477,32,128,8,2,4,2,4,4,1,24,6,1,27,13,2,1)));PB=_y(Sz for _,Sz in Jh)
assert PB==2**20;TD=lambda t,o=_N:{"trial":t,"message_a_hex":_N,"message_b_hex":_N,**({"observations":o}if o is not _N else{})};ah=lambda x,n:((x>>n)|(x<<(32-n)))&_3;S0=lambda x:ah(x,2)^ah(x,13)^ah(x,22);S1=lambda x:ah(x,6)^ah(x,11)^ah(x,25);s0=lambda x:ah(x,7)^ah(x,18)^(x>>3);s1=lambda x:ah(x,17)^ah(x,19)^(x>>10);ch=lambda x,y,z:z^(x&(y^z));MJ=lambda x,y,z:(x&y)|(z&(x|y))
def _h(cv,m,rd=R8):
 w=_q(m)+[0]*_x(0,rd-16)
 for i in rg(16,rd):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&_3
 a=_q(cv[3::-1])+[0]*rd;e=_q(cv[7:3:-1])+[0]*rd
 for r in rg(rd):t1=(e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+_K[r]+w[r])&_3;e[r+4]=(a[r]+t1)&_3;a[r+4]=(t1+S0(a[r+3])+MJ(a[r+3],a[r+2],a[r+1]))&_3
 return _t([(cv[i]+a[rd+3-i])&_3 for i in rg(4)]+[(cv[4+i]+e[rd+3-i])&_3 for i in rg(4)]),w,a,e
def ar(mb,rd=R8,iv=_IV):
 pad=mb+b"\x80"+bytes((55-_l(mb))%64)+_u.pack(">Q",_l(mb)*8);cv=iv
 for o in rg(0,_l(pad),64):cv=_h(cv,_u.unpack(">16I",pad[o:o+64]),rd)[0]
 return"".join(f"{x:08x}"for x in cv)
aJ=lambda w:_u.pack(f">{len(w)}I",*w)
def vt(m0,m1,mp,rd=R8):
 cv1,_,_,_=_h(_IV,m0,rd);h1,w1,a1,e1=_h(cv1,m1,rd);h2,w2,a2,e2=_h(cv1,mp,rd);p1=ar(aJ(m0)+aJ(m1),rd);p2=ar(aJ(m0)+aJ(mp),rd);return(h1==h2 and p1==p2 and m1!=mp),cv1,h1,p1,(w1,a1,e1,w2,a2,e2)
class _SR:
 def __init__(Z,tag,sd):Z.tag=f"{tag}:{sd}".encode();Z.ctr=0
 def aI(Z,n):
  d=hashlib.shake_256(Z.tag+_u.pack(">I",Z.ctr)).digest(4*n);Z.ctr+=1
  return _u.unpack(f">{n}I",d)
 def u32(Z):return Z.aI(1)[0]
class _SM:
 def __init__(Z,tag,sd):Z.s=_n.from_bytes(hashlib.shake_256(f"{tag}:{sd}".encode()).digest(8),"big")|1
 def u32s(Z,n):
  ou=[];s=Z.s
  for _ in rg(n):s=(s+0x9E3779B97F4A7C15)&M4;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M4;z=((z^(z>>27))*0x94D049BB133111EB)&M4;ou+=[(z^(z>>31))&_3]
  Z.s=s;return ou
class _W:
 def __init__(Z,lm=PB):Z.o=0;Z.mem={};Z.lm=lm
 def A(Z,a,b):Z.o+=1;return(a+b)&_8
 def S(Z,a,b):Z.o+=1;return(a-b)&_8
 def B(Z,a,b):Z.o+=1;return a&b
 def O(Z,a,b):Z.o+=1;return a|b
 def X(Z,a,b):Z.o+=1;return a^b
 def N(Z,a):Z.o+=1;return a^_8
 def L(Z,a,s):Z.o+=1;return(a<<s)&_8
 def R(Z,a,s):Z.o+=1;return a>>s
 def Br(Z,c):Z.o+=1;return bool(c)
 def rand256(Z,v):Z.o+=1;return v&_8
 def _k(Z,a):
  if(a&31)or a<0 or a+32>Z.lm:raise ValueError(a)
  Z.o+=1
 def Ld(Z,a):Z._k(a);return Z.mem.get(a,0)
 def St(Z,a,v):Z._k(a);Z.mem[a]=v&_8
_S=[]
for _v in R3:
 t,h,j=_B(_v,4),_B(_v,3),_v&7;d=j+(h<<31)+(t<<13);e=(_1+d)&_3;a=(_9+d)&_3;w0=(_7-j+(h<<31)-(t<<13))&_3
 for w8 in Jd:c4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8)&_3;c0=(S0(_A[0])-_A[1])&_3;_S+=[(e,a,w8,(S0(_A[1])+MJ(_A[1],_A[0],a)-_A[2])&_3,c4,c0,(_E[0]-2*_A[0]-S1(e)-_K[7]+S0(a))&_3,(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e)-_K[9])&_3,(c4-(e&_E[0])+_E[0]+1)&_3,(c0+(_A[0]&a))&_3,_A[0]^a,w0)]
_D2=[((p[4]+p[5]-(_E[0]&p[0])+(_A[0]&p[1]))&_8,_A[0]^p[1],(p[1]-_K[2])&_8)for p in _S]
def Q1(i):
 m=0
 for p in _S:m|=p[i]^_S[0][i]
 return m
_VE,_BE=Q1(0),_S[0][0];_V2,_BA=Q1(1),_S[0][1];_V1,_B1=Q1(3),_S[0][3];_V4,_B4=Q1(4),_S[0][4];_VK,_BK=Q1(8),_S[0][8];_VA,_BO=Q1(9),_S[0][9];_V3,_B3=Q1(10),_S[0][10];_CC=_S[0][5];CM=_t(_y(_B(L,b)<<L for L in rg(256))for b in J);_P1=_t(_a<<(16*i)for i in R6);_BM=_t(_y((1<<bit)for bit in rg(256)if not((bit//(1<<s))&1))for s in rg(5));_F=_t(b for b in rg(31)if not _B(J1,b));_FA={k:CM[i]for i,k in en((0,1,2,3,4,5,8,11))};_F3={k:CM[i]for i,k in en((13,14,15,16))};_CP={22:13,23:14,24:15,28:16,29:17};M55=_n("55"*32,16);M33=_n("33"*32,16);M0F=_n("0f"*32,16)
def X7(Q,e5,e6,a2,w8):
 a1=(e5+S0(_A[1])+MJ(_A[1],_A[0],a2)-_A[2])&_3;e4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8-ch(_E[0],e6,e5))&_3;a0=(e4+S0(_A[0])-_A[1]+MJ(_A[0],a2,a1))&_3;e0=(a0+Q[3]-S0(Q[0])-MJ(Q[0],Q[1],Q[2]))&_3;e1=(a1+Q[2]-S0(a0)-MJ(a0,Q[0],Q[1]))&_3;w0=(e0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-_K[0])&_3;w1=(e1-Q[2]-Q[6]-S1(e0)-ch(e0,Q[4],Q[5])-_K[1])&_3;w9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e6)-_K[9]-e5)&_3;return(w9+s0(w1)+w0)&_3
def gk(c):
 c^=((c&1)<<19);return((c>>2)&15)|(_B(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
W7=lambda c:((c>>2)&15)|(_B(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
def W5(c):k=gk(c);k^=(k>>21)&3;return(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
_C4_=(_A[7]-S0(_A[10])-MJ(_A[10],_A[9],_A[8]))&_3;_C4K=(_C4_-(_A[7]+_E[3]+S1(_E[6])+ch(_E[6],_E[5],_E[4])+_K[14]))&_3;_C6K=(_A[9]+_E[5]+_K[16])&_3
def _a5(z,Z5):aB=(z+_C4_)&_3;v5=(Z5+_A[8]-S0(z)-MJ(z,_A[10],_A[9]))&_3;return aB,(z+_C4K)&_3,v5,(v5-_A[8]-_E[4]-S1(aB)-ch(aB,_E[6],_E[5])-_K[15])&_3
def F(V,x,a,b,c,s=0):q=V.O(x,V.L(x,32));return V.X(V.X(V.R(q,a),V.R(q,b)),V.R(x,c)if s else V.R(q,c))
def _rp(Q,e5,w7,e6,a2,w8,aq,Z4,Z5):
 a1=(e5+S0(_A[1])+MJ(_A[1],_A[0],a2)-_A[2])&_3;e4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8-ch(_E[0],e6,e5))&_3;a0=(e4+S0(_A[0])-_A[1]+MJ(_A[0],a2,a1))&_3;w9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e6)-_K[9]-e5)&_3;ab=[Q[3],Q[2],Q[1],Q[0],a0,a1,a2]+_q(_A[:5]);eb=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,e4,e5,e6,_E[0]]
 for r in rg(3,-1,-1):eb[r+4]=(ab[r+4]+ab[r]-S0(ab[r+3])-MJ(ab[r+3],ab[r+2],ab[r+1]))&_3
 m1=[(eb[r+4]-ab[r]-eb[r]-S1(eb[r+3])-ch(eb[r+3],eb[r+2],eb[r+1])-_K[r])&_3 for r in rg(7)];aB,aj,v5,x5=_a5(Z4,Z5);m1+=[w7,w8,w9,aq,_0,_2,_4,aj,x5];mp=_q(m1);mp[7]=(mp[7]+J8)&_3;mp[8]=(mp[8]-4)&_3;mp[10]=(mp[10]+DD)&_3;mp[15]=(mp[15]+4)&_3
 return _t(m1),_t(mp)
class _C:
 __slots__=("v",)
 def __init__(s,v):s.v=v
C0,C1=_C(0),_C(_8);M7=lambda v:_y(v<<(36*i)for i in rg(7));_L3=M7(_3);G2=M7(1<<32)
def NT(V,x):return(C0 if x.v else C1)if IC(x)else V.N(x)
def AS(V,a,b):return(C0 if a.v==0 else b)if IC(a) else((C0 if b.v==0 else a)if IC(b)else V.B(a,b))
def _ot(V,a,b):return(b if a.v==0 else C1)if IC(a) else((a if b.v==0 else C1)if IC(b)else V.O(a,b))
def XT(V,a,b):return(b if a.v==0 else NT(V,b))if IC(a) else((a if b.v==0 else NT(V,a))if IC(b)else V.X(a,b))
UW=lambda x:x.v if IC(x)else x
def f1(V,q,n,h=1):
 vs=[x for x in q if type(x)is not _C];o=_y(1 for x in q if IC(x)and x.v)+n
 if not vs:return(C1 if o&1 else C0),(C1 if o>=2 else C0)
 if _l(vs)==1:x=vs[0];return(C0 if h>1 else(V.N(x)if o&1 else x)),(C1 if o==2 else(x if o==1 else C0))
 if _l(vs)==2:return(C0,(V.O(vs[0],vs[1])if o else V.B(vs[0],vs[1])))if h>1 else(AR(V,vs[0],vs[1],o)if h else((V.N(V.X(vs[0],vs[1]))if o else V.X(vs[0],vs[1])),C0))
 return(C0,V.X(vs[0],V.B(V.X(vs[0],vs[1]),V.X(vs[0],vs[2]))))if h>1 else(Q8(V,vs[0],vs[1],vs[2])if h else(V.X(V.X(vs[0],vs[1]),vs[2]),C0))
def W2(V,A,B,C,nb=32):
 S,Co=[C0]*nb,[C0]*nb
 for i in rg(nb):
  S[i],co=f1(V,(A[i],B[i],C[i]),0,i+1<nb)
  if i+1<nb:Co[i+1]=co
 return S,Co
def W1(V,A,B,nb=32,raw=1,km=-1):
 S=[C0]*nb;c=C0
 for i in rg(nb):S[i],c=f1(V,(A[i],B[i],c),0,(1 if(km<0 or _B(km,i))else 2)if i+1<nb else 0)
 return[x.v if IC(x)else x for x in S]if raw else S
def W0(V,A,B,K):
 U,Y=[C0]*32,[C0]*32
 for i in R3:
  U[i],co=f1(V,(A[i],B[i]),_B(K,i),i<31)
  if i<31:Y[i+1]=co
 return W1(V,U,Y,32,0)
def X9(V,W,nz=32):
 W=_q(W);z=lambda x:IC(x)and not x.v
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
_s0=lambda V,x:V.X(V.X(wR(V,x,2),wR(V,x,13)),wR(V,x,22));_s1=lambda V,x:V.X(V.X(wR(V,x,6),wR(V,x,11)),wR(V,x,25));_g0=lambda V,x:V.X(V.X(wR(V,x,7),wR(V,x,18)),V.B(V.R(x,3),M7((1<<29)-1)))
def _wm(V,x,y,z):return V.O(V.B(x,y),V.B(z,V.X(x,y)))
def _wp(V,v32):v=V.O(v32,V.L(v32,36));v=V.O(v,V.L(v,72));return V.B(V.O(v,V.L(v,144)),_L3)
def X6(V,v,k):return V.S(0,V.B(V.R(v,k)if k else v,1))
def _sb(V,vl,n=32,k=0):return[C1 if _B(vl,i)else C0 for i in rg(n)]if k else[X6(V,vl,i)for i in rg(n)]
def _vb(G):
 V=_W();J0,WB=967680,975872;ss=[_N]*8;ws=[_N]*16
 def sw(b,ix,P):
  o=b+(ix<<10);(ss if b==J0 else ws)[ix]=P
  for k in R3:
   if type(P[k])is not _C:V.St(o+(k<<5),P[k])
 def lw(b,ix):o=b+(ix<<10);P=(ss if b==J0 else ws)[ix];return[P[k]if IC(P[k])else V.Ld(o+(k<<5))for k in R3]
 Mp=[[V.rand256(_y(w<<(32*j)for j,w in en(G.aI(8))))for _ in R3]for _ in J]+[[C0]*32 for _ in J]
 for i in J:sw(J0,i,[C1 if _B(_IV[i],k)else C0 for k in R3])
 for i in R6:sw(WB,i,Mp[i])
 ix=[0,1,2,3,4,5,6,7]
 for r in rg(R8):
  if r>=16:w2,w7,x5,ao=lw(WB,(r-2)&15),lw(WB,(r-7)&15),lw(WB,(r-15)&15),lw(WB,(r-16)&15);s1_=[XT(V,XT(V,w2[(k+17)&31],w2[(k+19)&31]),w2[k+10])if k<22 else XT(V,w2[(k+17)&31],w2[(k+19)&31])for k in R3];s0_=[XT(V,XT(V,x5[(k+7)&31],x5[(k+18)&31]),x5[k+3])if k<29 else XT(V,x5[(k+7)&31],x5[(k+18)&31])for k in R3];u1,v1=W2(V,s1_,w7,s0_);u2,v2=W2(V,u1,v1,ao);wr=W1(V,u2,v2,32,0);sw(WB,r&15,wr)
  else:wr=lw(WB,r)
  e,f,j,h=lw(J0,ix[4]),lw(J0,ix[5]),lw(J0,ix[6]),lw(J0,ix[7]);P1=[XT(V,XT(V,e[(k+6)&31],e[(k+11)&31]),e[(k+25)&31])for k in R3];PC=[XT(V,j[k],AS(V,e[k],XT(V,f[k],j[k])))for k in R3];u1,v1=W2(V,h,P1,PC);u2,v2=W2(V,u1,v1,wr);t1=W0(V,u2,v2,_K[r]);a,bw,c,d=lw(J0,ix[0]),lw(J0,ix[1]),lw(J0,ix[2]),lw(J0,ix[3]);P0=[XT(V,XT(V,a[(k+2)&31],a[(k+13)&31]),a[(k+22)&31])for k in R3];PM=[_ot(V,AS(V,a[k],bw[k]),AS(V,c[k],XT(V,a[k],bw[k])))for k in R3];t2=W1(V,P0,PM,32,0);sw(J0,ix[7],W1(V,t1,t2,32,0));sw(J0,ix[3],W1(V,d,t1,32,0));ix=[ix[7]]+ix[:7]
 Qw=[X9(V,W1(V,lw(J0,ix[i]),[C1 if _B(_IV[i],k)else C0 for k in R3]),32)for i in J];mm=0
 for ln in rg(256):
  ml=_t(_y(_B(Mp[wi][k],ln)<<k for k in R3)for wi in J)+(0,)*8;rq,_,_,_=_h(_IV,ml,R8);ri,ci=ln&31,ln>>5
  for i in J:
   if((Qw[i][ri]>>(32*ci))&_3)!=rq[i]:mm+=1
 return mm,V.o,_r(V.o/(256.0*209.33),4)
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
  for c in J:
   if not v.Br(t):break
   b=v.B(t,255)
   if v.Br(b):w=q*64+c*8;o+=[w+p for p in J if v.Br(v.B(b,1<<p))]
   t=v.R(t,8)
 return o
class _D(_n):pass
class _FV:
 T=_z()
 def __init__(Z,v,t=0):Z.v,Z.W,Z.t=v,Z.T if t else _z(),t
 def __getattr__(Z,n):return(lambda a,b=C0:Z._g(n,a,b))if n in"XBOSNR"else getattr(Z.v,n)
 def _g(Z,n,a,b):
  da,db=[type(z)is _D or not(Z.t or hasattr(z,"v"))for z in(a,b)];x,y=[getattr(z,"v",z)for z in(a,b)];r=x^_8 if n=="N"else x^y if n=="X"else x&y if n=="B"else x|y if n=="O"else x-y&_8 if n=="S"else x>>y
  if not da|db:return C0 if r==0 else C1 if r==_8 else r
  if da!=db and n in"XBOS":
   c,d=(y,a)if da else(x,b);i=_8*(n=="B")
   if c==i and n!="S":return d
   if c==_8-i and n in"BO":return C0 if n=="B"else C1
   if c%_8 and c not in Z.W:Z.W|={c};Z.v.o+=2
  Z.v.o+=1;return _D(r)
def AR(f,x,y,c):
 if IC(y):x,y=y,x
 if IC(x):
  s=(x.v>0)+c
  if IC(y):t=s+(y.v>0);return(C1 if t&1 else C0),(C1 if t>1 else C0)
  return(y,C0)if s==0 else((f.N(y),y)if s==1 else(y,C1))
 return(f.X(x,y),f.B(x,y))if c==0 else(f.N(f.X(x,y)),f.O(x,y))
def Q8(f,x,y,z):
 for a,b,c in((x,y,z),(y,x,z),(z,x,y)):
  if IC(a):return AR(f,b,c,a.v>0)
 t=f.X(x,y);return f.X(t,z),f.X(x,f.B(t,f.X(x,z)))
def _qu(f,u,c1,cc):
 if u in(0,_8):return AR(f,c1,cc,u>0)
 return Q8(f,u,c1,cc)
def _bs(V,al,c1,c4,c0,c2,w0,w1,w5,w8,w3,k,ek,em,pc,ec,s3=_N,sv=_N,s4=_N):
 f=_FV(V,k<7);k or f.T.clear();e7,a3,ca=_B(_E[0],k),_B(_A[0],k),_B(_CC,k);e6,a2,_,cb,cc=pc[:5];h=sv[k]if sv else 0
 if not _B(_V1,k):ck=_B(_B1,k);a1,n1=AR(f,c1,C1 if em else C0,ck)if em in(0,1)else AR(f,ek,c1,ck)
 else:cm=h[0]if h else(s3[0]if s3 and k==13 else X6(f,cb,k));a1,n1=AR(f,cm,c1,em)if em in(0,1)else Q8(f,ek,cm,c1)
 cv,ev=_B(_V4,k),_B(_VE,k);e6_=h[1]if h else C0
 if e7:
  if not cv and not ev:e4,n4=AR(f,c4,C1 if _B(_BE,k)==0 else C0,_B(_B4,k))
  else:aD=(s4[k]if s4 else X6(f,cc,k))if cv else C0;e6_=(h[1]if h else(s3[1]if s3 and k==13 else X6(f,e6,k)))if ev else C0;n8=f.N(e6_)if ev else C0;e4,n4=AR(f,n8,c4,_B(_B4,k))if not cv else(AR(f,aD,c4,_B(_BE,k)^1)if not ev else Q8(f,aD,n8,c4))
 elif not cv:ck=_B(_B4,k);e4,n4=AR(f,c4,C0 if em else C1,ck)if em in(0,1)else AR(f,(ek^_8),c4,ck)
 else:aD=s4[k]if s4 else X6(f,cc,k);e4,n4=AR(f,aD,c4,em^1)if em in(0,1)else Q8(f,aD,(ek^_8),c4)
 av=_B(_V2,k);am=h[2]if h else((s3[2]if s3 and k==13 else X6(f,a2,k))if av else C0)
 if h:em_=h[3]
 else:e6_=(s3[1]if s3 and k==13 else X6(f,e6,k))if(ev and not e7)else e6_;em_=C1 if _B(ec,k)else C0;f.v.o+=2
 return _bl(f,al,a1,n1,e4,n4,em,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,ek)
def _bl(f,al,a1,n1,e4,n4,em,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,ek=_N,n7=_N,shu=_N):
 if shu is not _N:a0,nc0,nc2=shu;ab=_N
 else:
  if not av:a2k=_B(_BA,k);ab=_N;u0,u1=AR(f,e4,C1 if a3 else C0,ca)if a3==a2k else AR(f,e4,a1,ca)
  else:ab=f.O(am,a1)if a3 else f.B(am,a1);u0,u1=AR(f,e4,ab,ca)
  a0,cc=f.X(u0,c0),f.B(u0,c0);nc0,nc2=_qu(f,u1,c2,cc)if k<29 else(C0,C0)
 m3=(f.O(a1,a0)if _B(_BA,k)else f.B(a1,a0))if not av else(f.X(ab,f.B(a0,f.X(am,a1)))if not a3 else f.X(am,f.B(f.X(am,a1),f.X(am,a0))));nc7=((C1 if em==0 else(C0 if em==1 else(ek^_8)))if _B(_BE,k)else(n7 if n7 is not _N else f.N(e4)))if not ev else f.N(f.B(f.N(e6_),e4)if em==0 else(f.O(e6_,e4)if em==1 else f.X(e4,f.B(e6_,f.X(ek,e4)))))
 if k==29:v0,_=Q8(f,m3,nc7,em_);wk=f.X(v0,w0);return f.B(al,wk if _B(Ja,k)else f.N(wk)),C0,C0,C0,C0,C0,C0,w5,w8,w3
 v0,v1=Q8(f,m3,nc7,em_);wk,c11=f.X(v0,w0),f.B(v0,w0);nw0,nw1=_qu(f,v1,w1,c11);na=al
 if _B(Jb,k):na=f.B(na,wk if _B(Ja,k)else f.N(wk))
 nw5,nw8,nw3=(wk if k==5 else w5),(wk if k==8 else w8),(wk if k==13 else w3)
 if k==20:na=f.B(na,f.X(wk,w5))
 if k==23:na=f.B(na,f.N(f.X(wk,w8)))
 if k==24:na=f.B(na,f.N(f.X(wk,w3)))
 return na,n1,n4,nc0,nc2,nw0,nw1,nw5,nw8,nw3
def _bp(V,al,c1,c4,c0,c2,w0,w1,w5,w8,w3,k,pc,ec,s3=_N,sv=_N,s4=_N):
 f=_FV(V);e7,a3,ca=_B(_E[0],k),_B(_A[0],k),_B(_CC,k);e6,a2,_,cb,cc=pc[:5];h=sv[k]if sv else 0
 if not _B(_V1,k):
  ck=_B(_B1,k)
  if IC(c1):ai,n10=AR(f,c1,C0,ck);aC,n11=AR(f,c1,C1,ck)
  else:nc=f.N(c1);ai,n10,aC,n11=(c1,C0,nc,c1)if ck==0 else(nc,c1,c1,C1)
 else:
  cm=h[0]if h else X6(f,cb,k)
  if IC(c1):ai,n10=AR(f,cm,c1,0);aC,n11=AR(f,cm,c1,1)
  else:x1=f.X(cm,c1);ai,n10,aC,n11=x1,f.B(cm,c1),f.N(x1),f.O(cm,c1)
 cv,ev=_B(_V4,k),_B(_VE,k);e6_=h[1]if h else(X6(f,e6,k)if ev else C0)
 if e7:
  if not cv and not ev:es,ns=AR(f,c4,C1 if _B(_BE,k)==0 else C0,_B(_B4,k))
  else:aD=(s4[k]if s4 else X6(f,cc,k))if cv else C0;n8=f.N(e6_)if ev else C0;es,ns=AR(f,n8,c4,_B(_B4,k))if not cv else(AR(f,aD,c4,_B(_BE,k)^1)if not ev else Q8(f,aD,n8,c4))
  e40=e41=es;n40=n41=ns
 elif not cv:
  ck=_B(_B4,k)
  if IC(c4):e40,n40=AR(f,c4,C1,ck);e41,n41=AR(f,c4,C0,ck)
  else:nc=f.N(c4);e40,n40,e41,n41=(nc,c4,c4,C0)if ck==0 else(c4,C1,nc,c4)
 else:
  aD=s4[k]if s4 else X6(f,cc,k)
  if IC(c4):e40,n40=AR(f,aD,c4,1);e41,n41=AR(f,aD,c4,0)
  else:x4=f.X(aD,c4);e40,n40,e41,n41=f.N(x4),f.O(aD,c4),x4,f.B(aD,c4)
 av=_B(_V2,k);am=h[2]if h else(X6(f,a2,k)if av else C0)
 if h:em_=h[3]
 else:em_=C1 if _B(ec,k)else C0;f.v.o+=2
 n7=f.N(es)if(not ev and not _B(_BE,k)and e7)else _N;shu=_N
 if e7 and not av and a3==_B(_BA,k):u0,u1=AR(f,e40,C1 if a3 else C0,ca);a0,cc=f.X(u0,c0),f.B(u0,c0);nc0,nc2=_qu(f,u1,c2,cc)if k<29 else(C0,C0);shu=(a0,nc0,nc2)
 return _bl(f,al,ai,n10,e40,n40,0,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,_N,n7,shu),_bl(f,al,aC,n11,e41,n41,1,av,am,ev,e6_,a3,ca,c0,c2,w0,w1,w5,w8,w3,k,em_,_N,n7,shu)
def W4(v,ps):
 W=[0]*32
 for ix,x in en(ps):r,c=ix&31,ix>>5;W[r]=v.O(W[r],x)if c else x
 P=X9(v,W,18);o=[_8 if _B(_e,b)else 0 for b in R3]
 for j,b in en(_F):p=P[j];o[b]=p.v if IC(p)else p
 o[31]=0;return o
def Q4(v,x,m,b):v.o+=2*bin(m&_3).count('1');return[(C1 if _B(x,i)else C0)if _B(m,i)else(C1 if _B(b,i)else C0)for i in R3]
def _w2(v,A0,B0,C0l,A1,B1,C1l,S0l,Co0,st=6):
 S,Co=_q(S0l),_q(Co0)
 for i in rg(st,32):
  if A1[i]is A0[i]and B1[i]is B0[i]and C1l[i]is C0l[i]:continue
  S[i],co=f1(v,(A1[i],B1[i],C1l[i]),0,i<31)
  if i<31:Co[i+1]=co
 return S,Co
def _x9(v,P):
 P=[UW(x)for x in P];K=[P[2],P[3],P[4],P[5],P[9],P[11],P[12],P[13],P[14],P[15],P[16],P[17],P[18],v.X(P[19],P[0]),P[20],P[21],P[22],P[23],P[25],P[26],P[27],P[28],P[29]]
 K[0]=v.X(K[0],K[21]);K[1]=v.X(K[1],K[22]);return X9(v,[K[21],K[22],C0,C0,C0]+K[8:21]+K[:8]+[C0]*6,26)
def _ad(v,A,B,s=0):
 R=[C0]*32;c=s[1]if s else C0;ca=C0
 for i in rg(17 if s else 0,32):
  if i==17:ca=c
  R[i],c=f1(v,(A[i],B[i],c),0,i<31)
 return(_q(s[0])+R[17:],0)if s else(R,(R[:17],ca))
def _wf(v,u0,v0,Qp,et,at,n5,hi,st=0):
 k0,k1,p0,p4,q4,kc=Qp;Pa,sa=_ad(v,u0,v0,st[:2]if st else 0);Pe,se=_ad(v,Pa,k0,st[2:]if st else 0);na=[NT(v,x)for x in Pa];n0=[XT(v,XT(v,Pa[(i+2)&31],Pa[(i+13)&31]),na[(i+22)&31])for i in R3];ne=[NT(v,x)for x in Pe];n1=[XT(v,XT(v,Pe[(i+6)&31],Pe[(i+11)&31]),ne[(i+25)&31])for i in R3];PM=[AS(v,p0[i],na[i])for i in R3];PC=[AS(v,p4[i],XT(v,Pe[i],q4[i]))for i in R3];u1,v1=W2(v,at,n0,n1);u2,v2=W2(v,PM,PC,k1);u3,v3=W2(v,u1,v1,u2);u4,v4=W2(v,u3,v3,v2);pw=[C0]*32;c=c6=C0
 for i in R3:
  if i==6:c6=c
  pw[i],c=f1(v,(u4[i],v4[i],c),0,i<31)
 _p=lambda w:[XT(v,XT(v,w[(i+7)&31],w[(i+18)&31]),w[i+3])if i<29 else XT(v,w[(i+7)&31],w[(i+18)&31])for i in R0];ps=_p(pw);n53=[NT(v,et[i])if _B(_E[0],i)else n5[i]for i in R0];_pc=lambda q,m:W1(v,*W2(v,*W2(v,Pa[:30],n53,q,30),kc,30),30,0,m)
 if not hi:
  P0=_pc(ps,1073740349);P1=_q(P0);P1[13]=NT(v,P0[13]);c=P0[13]
  for i in rg(14,30):P1[i],c=f1(v,(P0[i],ps[13],c),0,i<29)
  c2=P1[24];P1[24]=C0
  for i in rg(25,30):P1[i],c2=f1(v,(P1[i],ps[24],c2),0,i<29)
  c3=P1[28];P1[28]=NT(v,P1[28]);P1[29],_=f1(v,(P1[29],ps[28],c3),0,0)
 else:
  P0=_pc(ps,1056963133);a11=_q(at);a11[31]=NT(v,at[31]);n01,n11=_q(n0),_q(n1)
  for b in(9,18,29):n01[b]=NT(v,n0[b])
  for b in(6,20,25):n11[b]=NT(v,n1[b])
  u11,v11=_q(u1),_q(v1)
  for b in(6,9,18,20,25,29,31):
   u11[b],co=f1(v,(a11[b],n01[b],n11[b]),0,b<31)
   if b<31:v11[b+1]=co
  M1,C1_=_q(PM),_q(PC);M1[31]=AS(v,p0[31],Pa[31]);C1_[31]=AS(v,p4[31],XT(v,NT(v,Pe[31]),q4[31]));u21,v21=_q(u2),_q(v2);u21[31],_=f1(v,(M1[31],C1_[31],k1[31]),0,0);u31,v31=_w2(v,u1,v1,u2,u11,v11,u21,u3,v3);u41,v41=_w2(v,u3,v3,v2,u31,v31,v21,u4,v4);p1_=_q(pw);c=c6
  for i in rg(6,32):p1_[i],c=f1(v,(u41[i],v41[i],c),0,i<31)
  P1=_pc(_p(p1_),1056963133)
 return _x9(v,P0),_x9(v,P1),0 if st else sa+se
def W3(v,Qp,pa,P5,hi,pb=0):
 et=[P5[b]if b in _F else(C1 if _B(_e,b)else C0)for b in R3];at=W1(v,et,Q4(v,pa[3],_V1,_B1),32,0);n5=[C0 if _B(_E[0],i)else NT(v,et[i])for i in R3];ma=[AS(v,x,at[i])for i,x in en(Q4(v,pa[10],_V3,_B3))];ka=Q4(v,pa[8],_VK,_BK);ks=Q4(v,pa[9],_VA,_BO);u1,v1=W2(v,ka,n5,ma);ua,va=W2(v,u1,v1,ks);a0,a1,st=_wf(v,ua,va,Qp,et,at,n5,hi)
 if not pb:return a0,a1
 kb=Q4(v,pb[8],_VK,_BK);ub1,vb1=_w2(v,ka,n5,ma,kb,n5,ma,u1,v1,17);ub,vb=_w2(v,u1,v1,ks,ub1,vb1,ks,ua,va,17)
 return(a0,a1)+_wf(v,ub,vb,Qp,et,at,n5,hi,st)[:2]
_NE7,_MB0,_M3,_MW1,_MW2,_MB1,_MB2,_MB3=map(M7,((~_E[0])&_3,1,3,1023<<5,7<<15,15<<18,1<<22,7<<23));_P16=_t((1<<(16*k))-1 for k in rg(17));_B49=_t(b<<9 for b in R6);_B49S=_t(_t(b<<(9+s)for b in R6)for s in rg(0,256,16));_M7F=M7(_e);_R0,_R1,_R2,_R3,_R4,_M7B,_M7S=map(M7,(63,64,63<<7,7<<13,3<<16,1<<31,285220864))
def _sp(v,Q,K0,K1,K2,q1,q4,pa,pb,ps,hi):
 A,S,B,O,X,N,L,R=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R;_f=lambda c:(lambda t,r:X(O(r,O(O(B(R(t,9),_MW1),B(R(t,10),_MW2)),O(O(B(L(t,16),_MB1),B(L(t,13),_MB2)),B(L(t,12),_MB3)))),L(r,18)))(*[(t:=X(c,L(B(c,_MB0),19))),B(R(t,28),_M3)]);c1,ka,a3=_wp(v,pa[3]),_wp(v,pa[9]),_wp(v,pa[10]);k0,wk,kc=_wp(v,K0),_wp(v,B(S(K2,B(Q[0],Q[1])),_3)),_wp(v,B(A(pa[7],K1),_3));s01,s45,sq5=_wp(v,q1),_wp(v,q4),_wp(v,Q[5]);ks=(_wp(v,pa[8]),)+((_wp(v,pb[8]),)if pb else());os_=[[]for _ in ks]
 for i in rg(0,_l(ps),7):
  s2=ps[i:i+7];p=s2[0]
  for l in rg(1,_l(s2)):p=O(p,L(s2[l],36*l))
  e=O(O(B(p,_R0),L(B(p,_R1),2)),L(B(p,_R2),4));e=O(O(e,L(B(p,_R3),9)),O(L(B(p,_R4),12),_M7F));a1=_wa(v,e,c1);ne=B(N(e),_NE7);ma=A(ka,B(a3,a1));wt=A(a1,wk)
  if hi:e1=O(e,_M7B);wt1=A(X(a1,_M7B),wk)
  for k4,o in zip(ks,os_):
   a0=_wa(v,A(k4,ne),ma);e0=_wa(v,a0,k0);w1=_ws(v,wt,_wa(v,A(_s0(v,a0),B(a0,s01)),A(_s1(v,e0),X(sq5,B(e0,s45)))));g=_g0(v,w1);C0o=_wa(v,_ws(v,A(kc,a0),e),g)
   if hi:a01=X(a0,_M7B);e01=X(e0,_M7B);w11=_ws(v,wt1,_wa(v,A(_s0(v,a01),B(a01,s01)),A(_s1(v,e01),X(sq5,B(e01,s45)))));C1o=_wa(v,_ws(v,A(kc,a01),e1),_g0(v,w11))
   else:C1o=_ws(v,A(C0o,_M7S),L(B(g,_M7S),1))
   f0,f1_=_f(C0o),_f(C1o)
   for l in rg(_l(s2)):o+=[B(R(f0,36*l),_6)if l else B(f0,_6),B(R(f1_,36*l),_6)if l else B(f1_,_6)]
 return os_ if pb else os_[0]
def X8(h0,pc):
 e6,a2,_,q1c,e4c,c0c,chc=pc[:7];ou=[];sk=[(0,0,0,1,0,1,1,0)]
 while sk:
  k,e5,c1a,ka,c0a,cta,cwa,w7=sk.pop()
  if k==32:
   if(((w7>>20)^(w7>>5))&1)==1 and(((w7>>23)^(w7>>8))&1)==0 and(((w7>>24)^(w7>>13))&1)==0:ou+=[(e5,w7)]
   continue
  lo=_B(_e,k)if _B(J1,k)else 0;hi=lo if _B(J1,k)else 1
  for bit in rg(lo,hi+1):
   v1_=bit+_B(q1c,k)+c1a;ak_=v1_&1;c8=_B(e6,k)if _B(_E[0],k)else bit;v4_=_B(e4c,k)+(c8^1)+ka;ek_=v4_&1;a3k,a2k=_B(_A[0],k),_B(a2,k);v0_=ek_+_B(c0c,k)+((a3k&a2k)|(ak_&(a3k|a2k)))+c0a;a0k=v0_&1;m3=(a2k&ak_)|(a0k&(a2k|ak_));c7=bit if _B(e6,k)else ek_;tv=_B(chc,k)+m3+(c7^1)+cta;v7_=(tv&1)+(_B(h0,k)^1)+cwa;wk_=v7_&1
   if _B(Jb,k)and wk_!=_B(Ja,k):continue
   sk+=[(k+1,e5|(bit<<k),v1_>>1,v4_>>1,v0_>>1,tv>>1,v7_>>1,w7|(wk_<<k))]
 return ou
def _up(v,ap,ws,Ws,nh):
 for r in rg(min(32,nh)):
  ks=[W[r]for W in Ws]
  for c in J:
   ih=(c<<5)+r
   if ih>=nh:break
   v.o+=1
   for wi,k in zip(ws,ks):ap((wi,k))
   if ih+32<nh:ks=[v.R(k,32)for k in ks]
def _m4(md):
 V=_W();D=[];c=1029120;S=[];M=V.mem;G=M.get
 for q in rg(4):
  s={};a=[]
  for u,v in md.values():
   x=((u|v<<64)>>q*32)&_3
   if x not in s:s[x]=_l(a);a+=[x]
  D+=[c];S+=[s];assert _l(a)<=(131,131,168,174)[q]
  for i in rg(0,_l(a),8):M[c+(i>>3<<5)]=_y(a[i+j]<<32*j for j in rg(min(8,_l(a)-i)))
  c+=(136,136,168,176)[q]*4
 for h,(u,v)in md.items():w=u|v<<64;a=947200+(h>>3<<5);M[a]=G(a,0)|_y(S[q][(w>>q*32)&_3]<<q*8 for q in rg(4))<<((h&7)<<5)
 return M,D
def _h4(Q,md=Jg,v=0,cp=1,chk=0,m4=0):
 if not v:v=_W()
 A,S,B,O,X_,N,L,R,Br=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R,v.Br;fv=_FV(v);h0=Q[0];o0=v.o;ht=B(R(h0,19),2047)
 if m4:
  Ld=v.Ld;om=v.mem;v.mem=m4[0];T=lambda b,k:B(R(Ld(A(b,L(R(k,3),5))),L(B(k,7),5)),_3);pk=T(947200,ht);mw=0
  for q in rg(4):u=T(m4[1][q],B(R(pk,q*8),255)if q else B(pk,255));mw=O(mw,L(u,q*32))if q else u
  v.mem=om;assert mw==md[ht][0]|md[ht][1]<<64
 else:mw=md[ht][0]|md[ht][1]<<64;v.o+=2
 if not Br(mw):return[],v.o-o0,0,0,0
 v.o+=45;K0=(Q[3]-S0(Q[0])-MJ(Q[0],Q[1],Q[2]))&_3;K1=(K0-Q[3]-Q[7]-S1(Q[4])-ch(Q[4],Q[5],Q[6])-_K[0])&_3;K2=(-Q[6]-_K[1])&_3;q1,q4=Q[0]^Q[1],Q[4]^Q[5];Kw=(-Q[6]-_K[1]-(Q[0]&Q[1])+(~q1&_3)+((~Q[4]&~Q[5])&_3)+4)&_3;Qp=[0];ak=[];X=[];cd=0;ap=ak.append
 for u in R3:
  nib=(mw>>(u*4))&15
  if not nib:continue
  v.o+=2
  if X or v.o-o0>=500000:X+=[2];break
  hi=_B(u,3);v.o+=5;p0=_S[u*4];ef=_D(S(p0[6],h0));st=(_8,C0,C1,C0,C0,C1,C0,C0,C0,C0)
  for k in rg(12):
   ek,em=(_FA[k],2)if k in _FA else(C1 if _B(_e,k)else C0,_B(_e,k));st=_bs(v,*st,k,ek,em,p0,ef)
   if k>5 and not Br(UW(st[0])):break
  if not UW(st[0]):continue
  r0,r1=_bp(v,*st,12,p0,ef);aE=[];c8=[0]*8;sb8=[];sl=0
  for bv,rr in((0,r0),(256,r1)):
   au=UW(rr[0])
   if not Br(au):continue
   s8=[UW(x)for x in rr[1:9]];nm=[];a1r=[]
   for ri in J:
    Mr=B(s8[ri],au)
    if Br(Mr):(a1r if not Br(X_(Mr,au))else nm).append(ri)
   ss=sl
   for ln in _z1(v,au):
    v.o+=2
    if nm:
     rm=_P1[sl];mk=L(1,ln);v.o+=1
     for ri in nm:
      if Br(B(s8[ri],mk)):c8[ri]=O(c8[ri],rm)
    sb8+=[O(ln,bv)if bv else ln];sl+=1
    if sl==16:
     if a1r:
      pf=S(_8,_P16[ss])if ss else _8
      for ri in a1r:c8[ri]=O(c8[ri],pf)if ss else pf
     aE+=[(_8,c8,sb8)];c8=[0]*8;sb8=[];sl=ss=0
   if a1r and sl>ss:
    pf=S(_P16[sl],_P16[ss])if ss else _P16[sl]
    for ri in a1r:c8[ri]=O(c8[ri],pf)if ss else pf
  if sl:v.o+=2;aE+=[((1<<(sl<<4))-1,c8,sb8)]
  if not aE:continue
  s3=(X6(v,p0[3],13),X6(v,p0[0],13),X6(v,p0[1],13));bo=[]
  for al,r8,sb in aE:
   st=(al,*r8,C0)
   for k in rg(13,17):st=_bs(v,*st,k,_F3[k],2,p0,ef,s3)
   if Br(UW(st[0])):bo+=[st+(sb,)]
  if not bo:continue
  sv={k:(X6(v,p0[3],k)if _B(_V1,k)else C0,X6(v,p0[0],k)if _B(_VE,k)else C0,X6(v,p0[1],k)if _B(_V2,k)else C0,C1 if _B(ef,k)else C0)for k in rg(17,30)};v.o+=26;sc={}
  def _g4(wi):
   if wi not in sc:pi=_S[u*4+wi];sc[wi]={k:(X6(v,pi[4],k)if _B(_V4,k)else C0)for k in rg(17,30)}
   return sc[wi]
  k17={}
  for wp in(0,1):
   if nib&(5<<wp):pp=_S[u*4+wp];sp=_g4(wp);em=_B(_e,17);k17[wp]=[_bs(v,*b[:10],17,C1 if em else C0,em,pp,ef,0,sv,sp)for b in bo]
  wk={}
  for wi in rg(4):
   if X:break
   if not _B(nib,wi):continue
   pc=_S[u*4+wi];s4=_g4(wi);kl=k17[wi&1];km={}
   for bi in rg(_l(bo)):
    st=kl[bi]
    if Br(UW(st[0])):
     for k in(18,19,20):
      em=_B(_e,k);st=_bs(v,*st,k,C1 if em else C0,em,pc,ef,0,sv,s4)
      if not Br(UW(st[0])):break
    if UW(st[0]):km[bi]=st
   if km:wk[wi]=km
  def _eq(p7):
   if not Qp[0]:Qp[0]=(_sb(v,K0,32,1),_sb(v,Kw,32,1),_sb(v,q1,32,1),_sb(v,q4,32,1),_sb(v,Q[4],32,0))
   return Qp[0]+(_sb(v,A(A(p7,K1),1),30,1),)
  def _cc():
   if cp:v.o+=6
   if _l(ak)>=_m or v.o-o0>=500000:X.append(1);return
  def FS(wi,s2):
   nh=_l(s2);pc=_S[u*4+wi]
   if nh<(182 if hi==0 else 102):
    for ka in _sp(v,Q,K0,K1,K2,q1,q4,pc,0,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi):ap((u*4+wi,ka))
   else:Ws=W3(v,_eq(pc[7]),pc,W4(v,s2),hi);v.o+=(1040 if hi else 720);_up(v,ap,(u*4+wi,u*4+wi),Ws,nh)
   _cc()
  def _fp(wa,wb,s2):
   nh=_l(s2);pa,pb=_S[u*4+wa],_S[u*4+wb]
   if nh<(140 if hi==0 else 128):
    oa,ob=_sp(v,Q,K0,K1,K2,q1,q4,pa,pb,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi)
    for w,oo in((wa,oa),(wb,ob)):
     for ka in oo:ap((u*4+w,ka))
   else:Ws=W3(v,_eq(pa[7]),pa,W4(v,s2),hi,pb);v.o+=(2144 if hi else 1516);_up(v,ap,(u*4+wa,u*4+wa,u*4+wb,u*4+wb),Ws,nh)
   _cc()
  def _ea(sb,aF,eh,po,fn):
   aG=0;vh=[]
   for kk,pl in eh:
    v.o+=1;pp=_CP[kk]
    if pl==_8:aG=O(aG,L(1,pp))
    elif pl:vh+=[(pp,pl)]
   n2=_l(sb)
   for qi in rg((n2+3)>>2):
    q64=B(R(aF,qi*64),M4)if qi else B(aF,M4)
    if not Br(q64):continue
    for ss in rg(4):
     si=qi*4+ss
     if si>=n2:break
     ao=B(R(q64,ss<<4),_a)if ss else B(q64,_a)
     if not Br(ao):continue
     sb0=O(sb[si],aG)if aG else sb[si];bl=si<<4;gq=[]
     for pp,pl in vh:
      sm=B(R(pl,bl)if bl else pl,ao)
      if Br(sm):
       if not Br(X_(sm,ao)):sb0=O(sb0,L(1,pp))
       else:gq+=[(pp,L(sm,pp))]
     sbc={}
     for b4 in _z2(v,ao):
      sh=((_l(po)&255)>>5)<<5
      if gq:
       p8=O(sb0,_B49[b4])
       for pp,g in gq:p8=O(p8,B(R(g,b4),1<<pp))
       if sh:p8=L(p8,sh)
      else:
       if sh not in sbc:sbc[sh]=L(sb0,sh)if sh else sb0
       p8=O(sbc[sh],_B49S[sh>>4][b4])
      v.o+=1;po+=[p8]
   v.o+=2
   while _l(po)>=256 and not X:v.o+=2;fn(po[:256]);po[:]=po[256:]
  def _rk(wr,st0,sb,po,fn):
   pc=_S[u*4+wr];s4=_g4(wr);em=_B(_e,21);st=_bs(v,*st0,21,C1 if em else C0,em,pc,ef,0,sv,s4)
   if not Br(UW(st[0])):return
   sk=[(22,st,())];c31=[]
   while sk:
    k,st,eh=sk.pop()
    while k<30:
     v.o+=1
     if _B(J1,k):
      em=_B(_e,k);st=_bs(v,*st,k,C1 if em else C0,em,pc,ef,0,sv,s4)
      if not Br(UW(st[0])):break
      k+=1
     else:
      z0,z1=_bp(v,*st,k,pc,ef,0,sv,s4);a0,a1=UW(z0[0]),UW(z1[0]);o0,o1=Br(a0),Br(a1)
      if not o0 and not o1:st=(0,);break
      elif o0 and not o1:st=z0;eh+=(k,0),;k+=1
      elif o1 and not o0:st=z1;eh+=(k,_8),;k+=1
      elif not Br(B(a0,a1)):m1=a1;n1=N(m1);st=(O(a0,m1),)+_t(fv.O(fv.B(a,n1),fv.B(b,m1))for a,b in zip(z0[1:],z1[1:]));eh+=(k,m1),;k+=1
      else:v.o+=18;sk+=[(k+1,z1,eh+((k,_8),))];st=z0;eh+=(k,0),;k+=1
    if k==30 and UW(st[0]):c31+=[(UW(st[0]),eh)]
   for aF,eh in c31:
    if X:break
    _ea(sb,aF,eh,po,fn)
  for wa,wb in((0,3),(1,2)):
   ma=wk.get(wa);mb=wk.get(wb)
   if not ma and not mb:continue
   pp=[];pa_=[];pb_=[]
   for bi in _s((_z(ma)if ma else _z())|(_z(mb)if mb else _z())):
    sb=bo[bi][10];sa=ma.get(bi)if ma else 0;sb_=mb.get(bi)if mb else 0
    if sa and not sb_:_rk(wa,sa,sb,pa_,lambda s:FS(wa,s))
    elif sb_ and not sa:_rk(wb,sb_,sb,pb_,lambda s:FS(wb,s))
    else:
     aa,ab=UW(sa[0]),UW(sb_[0]);ac=B(aa,ab);oa=B(aa,N(ac));ob=B(ab,N(ac))
     if Br(ac):
      if wa==0 and Br(B(O(X_(UW(sa[5]),UW(sb_[5])),X_(UW(sa[6]),UW(sb_[6]))),ac)):
       cd+=1;_rk(wa,sa,sb,pa_,lambda s:FS(wa,s))
       if not X:_rk(wb,sb_,sb,pb_,lambda s:FS(wb,s))
       continue
      _rk(wa,(ac,)+sa[1:],sb,pp,lambda s:_fp(wa,wb,s))
     if not X and Br(oa):_rk(wa,(oa,)+sa[1:],sb,pa_,lambda s:FS(wa,s))
     if not X and Br(ob):_rk(wb,(ob,)+sb_[1:],sb,pb_,lambda s:FS(wb,s))
    if X:break
   if pp and not X:_fp(wa,wb,pp)
   if pa_ and not X:FS(wa,pa_)
   if pb_ and not X:FS(wb,pb_)
   if X:break
  if X:break
 if cp:v.o+=1
 mm=0
 if chk and not X:
  Rk=[(ix,W5(X7(Q,e5,pc[0],pc[1],pc[2])))for ix,pc in en(_S)for e5,_ in X8(h0,pc)]
  if _s((w,k&_6)for w,k in ak)!=_s(Rk):mm=1
 return ak,v.o-o0,(1 if X else 0),mm,cd
def _vh():
 G=random.Random(_HS);v=_W();ts=mm=cd=0;m4=_m4(Jg)
 for blk in rg(48):Q,_,_,_=_h(_IV,[G.getrandbits(32)for _ in R6],R8);ak,_,_,m,d=_h4(Q,Jg,v,1,blk<4,m4);ts+=min(_l(ak),_m);mm+=m+_y((ka>>26)&63 for _,ka in ak);cd+=d
 return mm+cd,ts,_r(v.o/_x(1,ts),3)
def _zh(v,t,w=256,b=0):
 if w<2:return[b]
 h=w//2;l=v.B(t,(1<<h)-1);u=v.R(t,h)
 return(_zh(v,l,h,b)if v.Br(l)else[])+(_zh(v,u,h,b+h)if v.Br(u)else[])
def _vz():
 m=0
 for i in rg(256):v=_W();m=_x(m,v.o if _zh(v,1<<i)==[i]else 999)
 return m
def _vr(G):
 V=_W();A,S,B,O,X,L,R,Br,Ld=V.A,V.S,V.B,V.O,V.X,V.L,V.R,V.Br,V.Ld;RNK,CLD=262144,294912;M1=(1<<128)-1;NM=_8^M1;pl={}
 for i,u in en(G.aI(5000)):
  k=u&8388607;h=k&2097151;ka=(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
  if h not in pl:pl[h]=(k>>21,i%14336,ka)
 sh=_s(pl);wb=[0]*8192
 for h in sh:wb[h>>8]|=1<<(h&255)
 for i,w in en(wb):
  if w:V.mem[i<<5]=w
 c=0;rk=[0]*8192
 for i in rg(8192):w=wb[i];rk[i]=c+(w&M1).bit_count()+CLD//2;c+=w.bit_count()
 for i in rg(0,8192,8):V.mem[RNK+((i>>3)<<5)]=_y(rk[i+j]<<(32*j)for j in J)
 for i,h in en(sh):rm,g,_=pl[h];a=CLD+((i>>4)<<5);V.mem[a]=V.mem.get(a,0)|(((g<<2)|rm)<<((i&15)<<4))
 def mk(ka):a=B(ka,262112);w=Ld(a);s_=R(ka,18);m1=L(1,s_);return(ka,a,w,s_,m1)if Br(B(w,m1))else _N
 def r2(h0,h1):
  (k0,a0,w0,s0,m0),(k1,a1,w1,s1,m1)=h0,h1;u0=Br(B(s0,128));x0=R(B(w0,S(m0,1)),128)if u0 else B(B(w0,S(0,m0)),M1);u1=Br(B(s1,128));x1=B(B(w1,S(m1,1)),NM)if u1 else L(B(w1,S(0,m1)),128);P=O(x0,x1);P=S(P,B(R(P,1),M55));P=A(B(P,M33),B(R(P,2),M33));P=B(A(P,R(P,4)),M0F)
  for hn in(8,16,32,64):P=A(P,R(P,hn))
  ou=[]
  for j,((ka,a,_,_,_),up)in en(zip((h0,h1),(u0,u1))):pc=B(R(P,128)if j else P,255);rv=R(Ld(A(RNK,B(R(a,3),32736))),B(a,224));ix=A(rv,pc)if up else S(rv,pc);er=R(Ld(B(L(ix,1),1048544)),L(B(ix,15),4));ou+=[-1 if Br(B(X(er,ka),3))else B(er,_a)]
  return ou
 mm=0;ms,fs,os_=_z(),_z(),_z();it=_q(pl.items())[:400]
 for i in rg(0,400,2):o0=V.o;g0,g1=r2(mk(it[i][1][2]),mk(it[i+1][1][2]));os_.add((V.o-o0)//2);mm+=((g0>>2)!=it[i][1][1])+((g1>>2)!=it[i+1][1][1]);o0=V.o;g0,g1=r2(mk(it[i][1][2]^1),mk(it[i+1][1][2]^1));fs.add((V.o-o0)//2);mm+=(g0!=-1)+(g1!=-1)
 for u in G.aI(800):
  k=u&8388607;h=k&2097151;ka=(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18);o0=V.o;r=mk(ka)
  if h not in pl:mm+=r is not _N;ms.add(V.o-o0)
 wb=0x5A5A5A5A<<160|0xA5A5A5A5<<32|1<<255|1<<254|1<<129|1<<128|1<<127|3;V.mem[0]=wb;V.mem[RNK]=244160+(wb&M1).bit_count()+CLD//2;sb=[b for b in rg(256)if wb>>b&1]
 for j,b in en(sb):ax=CLD+((244160+j>>4)<<5);V.mem[ax]=V.mem.get(ax,0)|((900+j<<2|b&3)<<((244160+j&15)<<4))
 for j in rg(0,_l(sb)-1,2):a,b=sb[j],sb[j+1];g0,g1=r2((a<<18|a&3,0,wb,a,1<<a),(b<<18|b&3,0,wb,b,1<<b));mm+=((g0>>2)!=900+j)+((g1>>2)!=901+j)
 return mm,_x(ms),_x(fs),_x(os_)
def _vpr():
 V=_W();RB=964608;wo=ro=RB;pw=c=st=ld=0;ho=[]
 for x in rg(400):
  pw=V.O(pw,V.L(x,c<<5))if c else x;c+=1
  if c==8:o0=V.o;V.St(wo,pw);wo=V.O(RB,V.B(V.A(wo,32),2016));st+=V.o-o0;pw=c=0
  if x%128==127:o0=V.o;W=[V.Ld(ro)]+[V.Ld(V.A(ro,32*r))for r in rg(1,16)];ro=V.O(RB,V.B(V.A(ro,512),1536));ld+=V.o-o0;ho+=[(W[r]>>(32*k))&_3 for r in R6 for k in J]
 assert st==200 and ld==102 and ho==_q(rg(384))
def CR(V,bs,h=1):
 vs=[x for x in bs if not IC(x)];o=_y(1 for x in bs if IC(x)and x.v);ca=[C1]*(o>>1)if h else[]
 while _l(vs)>=3:
  s,co=f1(V,(vs.pop(),vs.pop(),vs.pop()),0,h if not(vs or(o&1))else 1);vs+=[s]
  if h and not(IC(co)and not co.v):ca+=[co]
 s,co=f1(V,vs,o&1,h)
 if h and not(IC(co)and not co.v):ca+=[co]
 return s,ca
def _vc(G,ne=1,fm=0,bk=[]):
 CX,CM,n2,q3,e3=_A[10]^_A[9],(_A[8]-(_A[10]&_A[9]))&_3,(-_A[9])&_3,_A[10],_E[6];d3,cb=(_Q[6]-e3)&_3,_y(1<<b for b in J3);ME=_y(_3<<(64*k)for k in rg(4));MO=ME<<32;M6=(1<<64)-1
 def _sc(z,ba,vv,cx):
  e4,s4=(z+_C4_)&_3,s1((z+_C4K)&_3);u4=e4^_b;Rf=[]
  for m in R6:
   if not _B(vv,m):continue
   Z5=ba|H[m];v5=(Z5+_A[8]-S0(z)-MJ(z,q3,_A[9]))&_3;v6=(_C6K+S1(v5)+ch(v5,e4,e3)+s4+cx)&_3;a6=(v6+n2+S0(Z5)+MJ(Z5,z,q3))&_3;ep,u6=(v6+J2)&_3,(a6+4)&_3
   if((_Q[6]+S1(ep)+ch(ep,v5^512,u4)+S0(u6)+MJ(u6,(Z5+J7)&_3,z)-e3-S1(v6)-ch(v6,v5,e4)-S0(a6)-MJ(a6,Z5,z))&_3)==0:Rf+=[m]
  return Rf
 def _run(hs,nb=0):
  V=_W();A,S,B,O,X,N,L,R,Br,Ld,St=V.A,V.S,V.B,V.O,V.X,V.N,V.L,V.R,V.Br,V.Ld,V.St;sl=[];o_=985216
  for n in(32,22,30)+(32,)*4+(16,32,30)+(32,)*5+(30,30,32,32):sl+=[o_];o_+=n*32
  g=lambda s,i:Ld(sl[s]+(i<<5));p=lambda s,i,v:St(sl[s]+(i<<5),UW(v));nv=lambda x,c:N(x)if c else x;r0=lambda r,i:X(X(r[(i+2)&31],r[(i+13)&31]),r[(i+22)&31]);r1=lambda r,i:X(X(r[(i+6)&31],r[(i+11)&31]),r[(i+25)&31])
  H3=M6^_3;zt={}
  for k,(z,ba,vm,_,_)in en(hs):
   if z not in zt:ix=8191 if not zt else _l(zt)-1;zt[z]=ix;az=783360+((ix>>3)<<5);V.mem[az]=V.mem.get(az,0)|(z<<((ix&7)<<5))
   ix=zt[z];pk=(ix&7)|((ix>>3)<<5)|(vm<<16)|(ba<<32);a=816128+((k>>2)<<5);V.mem[a]=V.mem.get(a,0)|(pk<<((k&3)<<6))
  for i in rg(0,256,4):V.mem[1045504+((i>>2)<<5)]=_y((hs[i+k][3]|(hs[i+k][4]<<32))<<(k<<6)for k in rg(4))
  for i in rg(0,256,8):V.mem[1047552+((i>>3)<<5)]=_y((((i+k)<<6)|(((i+k)&127)<<20))<<(k<<5)for k in rg(8))
  t0=V.o
  for rl in rg(0,16,2):
   AE=[0]*4;AO=[0]*4;WC=[0]*4;WV=[0,0]
   for c in J:
    sh=c<<5;s6=(c>>1)<<6
    for h1 in(0,1):
     ix=(c<<5)|rl|(h1<<4);qw=Ld(1045504+((ix>>2)<<5));mw=Ld(1047552+((ix>>3)<<5))
     for k in(0,1):
      j=(h1<<1)|k;es_=R(qw,((rl&2)|k)<<6)if((rl&2)|k)else qw;u6=R(mw,((rl&6)|k)<<5)if((rl&6)|k)else mw;pk=R(Ld(A(816128,B(R(u6,3),131040))),B(u6,192));vm=B(R(pk,16),_a);ab=O(B(R(Ld(A(783360,B(pk,32736))),L(B(pk,7),5)),_3),B(pk,H3));cx=B(es_,_3)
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
   h_=_n(i<31);e4,ce=f1(V,(Zr[i],ce),_B(_C4_,i),h_);ev=UW(e4)
   if i>=2:p(2,i-2,ev)
   p(3,i,nv(ev,_B(e3,i)));p(10,i,nv(Zr[i],_B(q3,i)));ti,cc=f1(V,(Zr[i],cc),_B(_C4K,i),h_);p(11,i,ti);c5i,c5c=CR(V,[N(r0(Zr,i)),N(Zr[i])if _B(CX,i)else C1,C1 if _B(cm2,i)else C0]+c5c,h_);p(13 if i<10 else 1,i if i<10 else i-10,c5i);nmi,cn=f1(V,(Zr[i]if _B(q3,i)else C0,cn),_B(n2,i),h_);p(12,i,nmi)
  for i in rg(2,32):p(16,i-2,X(g(0,i),Zr[i]))
  for b2,sg in((0,17),(1,18)):
   c=C0;dc=[]
   for i in rg(16,32):
    z5=C1 if(i==20 and b2)else g(0,i);p5,c=f1(V,(z5,c),_B(J7,i),i<31);pv=UW(p5);p(sg,i,X(pv,Zr[i]));bz=B(pv,Zr[i]);di=C1 if _B(d3,i)else C0
    if i<31:zz=(Zr[20]if b2 else C0)if i==20 else B(z5,Zr[i]);d_,dc=CR(V,[di,bz,NT(V,zz)]+([C1]if i==16 else[])+dc,1);p(sg,i-16,d_)
    else:p(sg,15,CR(V,[di,bz,C1]+dc,0)[0])
  Z4={b:Zr[b]for b in J3};del Zr;Y4={b:g(10,b)for b in J3};Tr=[g(11,i)for i in R3];kp=[]
  for i in R3:t_=X(Tr[(i+17)&31],Tr[(i+19)&31]);ki,kp=CR(V,[X(t_,Tr[i+10])if i<22 else t_,g(4,i),C1 if _B(_C6K,i)else C0]+kp,_n(i<31));p(4,i,ki)
  del Tr;Br_=[g(0,i)for i in R3];cnb=c10=C0
  for i in R3:
   p(6,i,r0(Br_,i));ni,cnb=f1(V,(g(12,i),C0 if i in J3 else B(Br_[i],g(10,i)),cnb),0,i<31);p(5,i,ni)
   if i<10:
    s,c10=f1(V,(Br_[i],g(13,i),c10),0,1);sv=UW(s);p(8,i,sv)
    if i>=2:p(9,i-2,X(sv,g(2,i-2)))
  c10=UW(c10);del Br_;hf=[[]for _ in rg(256)]
  def _e5(lo,hi,bi,cc,st=1):
   o=[]
   for i in rg(lo,hi):
    si,cc=f1(V,(C1 if(i==lo and bi)else g(0,i),g(1,i-10),cc),0,i<31);sv=UW(si);p(9,i-2,X(sv,g(2,i-2)))
    if st:p(8,i,sv)
    else:o+=[sv]
   return UW(cc),o
  for b10 in(0,1):
   c11,_=_e5(10,11,b10,c10)
   for b11 in(0,1):
    c20,_=_e5(11,20,b11,c11)
    for b20 in(0,1):
     _,e2=_e5(20,32,b20,c20,0);m0=b10|(b11<<1)|(b20<<2);cm0=H[m0];sg=18 if b20 else 17;Er=[g(8,i)for i in rg(20)]+e2;s0c=S0(cm0);ke0=[];ke1=[];kq0=[];kq1=[]
     for i in R3:
      h_=_n(i<31);s1i,x4i,kpi=r1(Er,i),g(3,i),g(4,i);ch0=nv(B(Er[i],x4i),_B(e3,i))
      if i<6:
       e60,ke0=CR(V,[kpi,s1i,ch0]+ke0,1);e61=e60;p(10,i,e60)
       if i==5:ke1=_q(ke0)
      elif i in(6,20,25,31):e60,ke0=CR(V,[kpi,s1i,ch0]+ke0,h_);p(10,i,e60);e61,ke1=CR(V,[kpi,nv(s1i,i!=31),nv(B(N(Er[31]),x4i),_B(e3,31))if i==31 else ch0]+ke1,h_);p(11,i,e61)
      else:hsb,hcb=f1(V,(kpi,s1i,ch0),0,1);e60,ke0=CR(V,[hsb]+ke0,1);ke0+=[hcb];p(10,i,e60);e61,ke1=CR(V,[hsb]+ke1,1);ke1+=[hcb];p(11,i,e61)
      nbi,s0i=g(5,i),nv(g(6,i),_B(s0c,i));y4i=Y4[i]if _B(cm0,i)else C0
      if i<6:
       q60,kq0=CR(V,[e60,nbi,s0i,y4i]+kq0,1);p(12,i,q60)
       if i==5:kq1=_q(kq0)
      elif i in(9,18,29,31):q60,kq0=CR(V,[e60,nbi,s0i,y4i]+kq0,h_);p(12,i,q60);q61,kq1=CR(V,[e61,nbi,nv(s0i,i!=31),Y4[31]if i==31 else y4i]+kq1,h_);p(13,i,q61)
      else:hsb,hcb=f1(V,(nbi,s0i,y4i),0,1);hc_=[]if(IC(hcb)and not hcb.v)else[hcb];q60,kq0=CR(V,[e60,hsb]+kq0,1);kq0+=hc_;p(12,i,q60);q61,kq1=CR(V,[e61,hsb]+kq1,1);kq1+=hc_;p(13,i,q61)
     del Er
     for b31,sE,sQ in((0,10,12),(1,11,13)):
      m=m0|(b31<<3);vm_=g(7,m)
      if ne!=1 and not Br(vm_):continue
      cm=H[m];gE=lambda j:g(10 if j<6 else sE,j);gQ=lambda j:g(12 if j<6 else sQ,j);cv=[C0]*32;cv[2]=C1;c=C1
      for i in rg(2,31):
       c=AS(V,gQ(i),c)
       if not nb and not Br(UW(c)):break
       cv[i+1]=c
       if i>=13:p(14,i+1,c)
      cvg=lambda j:(g(14,j)if(j>=14 and not(IC(cv[j])and not cv[j].v))else cv[j]);sEc=[gE(0),gE(1)]+[0]*10;ep2=[0]*30;c=C0
      for i in rg(2,32):
       ei=gE(i)
       if i<12:sEc[i]=ei
       ep2[i-2],c=f1(V,(ei,c),_B(J2,i),i<31)
      eg=lambda j:sEc[j]if j<12 else gE(j);epg=lambda j:sEc[j]if j<2 else ep2[j-2];kL=[];kR=[];bad=C0;hv=0
      for i in R3:
       h_=_n(i<31);dc=XT(V,XT(V,cvg((i+2)&31),cvg((i+13)&31)),cvg((i+22)&31));bL=[X(X(eg((i+6)&31),eg((i+11)&31)),eg((i+25)&31))]+kL;bR=[X(X(epg((i+6)&31),epg((i+11)&31)),epg((i+25)&31)),g(sg,i-16)if i>=16 else(C1 if _B(d3,i)else C0)]+kR
       if not(IC(dc)and not dc.v):sq=X(X(gQ((i+2)&31),gQ((i+13)&31)),gQ((i+22)&31));bL+=[sq];bR+=[XT(V,sq,dc)]
       if i>=2:
        e4i,d5i=g(2,i-2),nv(g(9,i-2),i==31 and b31);bL+=[X(e4i,B(eg(i),d5i))];bR+=[X(nv(e4i,_B(_b,i)),B(ep2[i-2],nv(d5i,_B(135680,i))))];ci=cvg(i)
        if i<16:
         if not(IC(ci)and not ci.v):qi=gQ(i);pi=N(Z4[i])if _B(cm,i)else g(16,i-2);bL+=[B(qi,pi)];bR+=[B(XT(V,qi,ci),pi)]
        else:qi=gQ(i);bL+=[B(qi,N(Z4[i])if _B(cm,i)else g(16,i-2))];bR+=[B(XT(V,qi,ci),N(g(sg,i))if(i==31 and b31)else g(sg,i))]
       li,kL=CR(V,bL,h_);ri,kR=CR(V,bR,h_);bad=XT(V,li,ri)if i==0 else _ot(V,bad,XT(V,li,ri))
       if i==31:hv=UW(AS(V,NT(V,bad),vm_))
      del ep2,sEc
      if Br(hv):
       for ln in _zh(V,hv):hf[ln].append(m)
  return _y(1 for i,h in en(hs)if _s(hf[i])!=_sc(*h[:4])),V.o-t0,_y(_l(x)for x in hf),V
 at,bt,vm14=_TC;hs0=[(G.u32(),G.u32()&~cb,[G.u32()&_a,_a][fm&1],G.u32(),G.u32())for _ in rg(256)]
 if fm==2:
  if not bk:
   for cr in R6:
    if _B(vm14,cr):bk+=[(at,bt,c)for c in _q(Q0(at,bt|H[cr])[0].keys())[:16]]
  for j in rg(57):z,ba,cx=bk[G.u32()%_l(bk)];hs0[j]=(z,ba,_a,cx,G.u32())
  return _run(hs0)[:3]
 m0,o0,_,_=_run(hs0,1)
 if fm==3:return m0,o0,0
 hs1=_q(hs0);hs1[0]=(at,bt,vm14,0xC2F3659D,G.u32());bc,_=Q0(GP[0],GP[1]);gb=GP[1]&~cb;gv=(1<<_y(_B(GP[1],b)<<i for i,b in en(J3)))|1365
 for j,cx in en(_q(bc.keys())[:57]):hs1[j+1]=(GP[0],gb,gv,cx,G.u32())
 m1,o1,fc,V1=_run(hs1,1);oH=V1.o;A,S,B,O,X,L,R,Ld=V1.A,V1.S,V1.B,V1.O,V1.X,V1.L,V1.R,V1.Ld;ln=1;qw=Ld(A(1045504,L(R(ln,2),5)));ew=R(qw,B(L(ln,6),192));cx,e5h=B(ew,_3),B(R(ew,32),_3);mw=Ld(A(1047552,L(R(ln,3),5)));u6=R(mw,B(L(ln,5),224));pk=R(Ld(A(816128,B(R(u6,3),131040))),B(u6,192));z=B(R(Ld(A(783360,B(pk,32736))),L(B(pk,7),5)),_3);ba=B(R(pk,32),_3);Z5,aB=O(ba,H[4]),B(A(z,_C4_),_3);v5=B(S(S(A(Z5,CM),F(V1,z,2,13,22)),B(z,CX)),_3);v6=B(A(A(A(_C6K,F(V1,v5,6,11,25)),X(e3,B(v5,X(aB,e3)))),A(B(F(V1,B(A(z,_C4K),_3),17,19,10,1),_3),cx)),_3);a6=B(A(A(v6,n2),A(F(V1,Z5,2,13,22),O(B(Z5,z),B(q3,X(Z5,z))))),_3);ho=V1.o-oH
 assert z==hs1[1][0]and ba==hs1[1][1]and cx==hs1[1][3]and e5h==hs1[1][4]and fc>=58 and o1<=58736+32*fc and ho<=87 and(((_m<<6)>>3)&131040)==((_m>>2)<<5);_vpr()
 return m0+m1,o0,ho
def _v8(G):
 V=_W();A,S,B,O,X,Br=V.A,V.S,V.B,V.O,V.X,V.Br;S0k=lambda x:F(V,x,2,13,22);S1k=lambda x:F(V,x,6,11,25);S0a=lambda x:S0k(B(x,_3));S1a=lambda x:S1k(B(x,_3));fs0=lambda x:F(V,B(x,_3),7,18,3,1);fs1=lambda x:F(V,B(x,_3),17,19,10,1);cK=lambda x,y,z:X(z,B(x,X(y,z)));mj=lambda x,y,z:O(B(x,y),B(z,X(x,y)))
 def ker(Q,e5,pc,Z4,Z5,aB,v5,a6,v6):
  q1c=pc[3];aq=pc[11];a1=A(e5,q1c);a0=A(S(V0_,B(e5,_8^_E[0])),B(a1,K1));p0=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p0,X(Q[1],Q[2])))));pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p0))));e1=A(D1,Q[2]);w2=S(S(S(S(S(A2_,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),S1a(e1)),cK(e1,e0,Q[4]));xq_=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq);tq_=A(A(S1k(v6),X(aB,B(v6,DV))),xq_);z7=A(A(tq_,A(S0k(a6),B(a6,KB_))),CZ)
  if Br(B(X(mj(z7,a6,Z5),mj(z7,A(a6,4),ZP_)),_3)):return False
  ep6=B(A(v6,J2),_3);u7=A(A(A(S1k(ep6),X(E4_,B(ep6,DKE))),xq_),CU);v7=A(tq_,CV);de_=B(S(A(A(CD,S1a(u7)),cK(u7,ep6,U5)),A(S1a(v7),cK(v7,v6,v5))),_3)
  return not Br(de_)
 Z4,Z5=0x678A36D0,0x5E28A3C8;B5=(Z5+J7)&_3;pc=_S[0];aB=(Z4+_A[7]-S0(_A[10])-MJ(_A[10],_A[9],_A[8]))&_3;v5=(Z5+_A[8]-S0(Z4)-MJ(Z4,_A[10],_A[9]))&_3;rej,pas=_z(),_z();mm=0;X5=V.S(V.S(v5,(_A[8]+_E[4]+_K[15])&_3),V.A(S1k(aB),cK(aB,_E[6],_E[5])));F1=fs1(X5);V0_,K1,A2_=_D2[0];DV=v5^aB;KB_=Z5^Z4;K2_=Z5&Z4;E4_=aB^_b;U5=v5^512;DKE=U5^E4_;CD=(E4_-aB)&_8;ZP_=(Z5+J7)&_8;K7_=(_E[6]+_K[17])&_3;KP=(_Q[6]+_K[17])&_3;CX=(F1-_K[1])&_8;CZ=(K7_+CX+K2_)&_8;CV=(_A[10]+K7_+CX)&_8;CU=(KP+_P[10]+CX)&_8
 for _ in rg(128):
  Q=G.aI(8);e5=(G.u32()&(~J1&_3))|_e;a1=(e5+pc[3])&_3;e4=(pc[4]-ch(_E[0],pc[0],e5))&_3;a0=(e4+pc[5]+MJ(_A[0],pc[1],a1))&_3;e3=(_A[0]+Q[0]-S0(pc[1])-MJ(pc[1],a1,a0))&_3;w7=(_E[0]-_A[0]-e3-S1(pc[0])-ch(pc[0],e5,e4)-_K[7])&_3;m1,mp=_rp(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],Z4,Z5);_,_,aa,ea=_h(Q,m1,R8);_,_,ab,eb=_h(Q,mp,R8);a6,v6=aa[20],ea[20];o0=V.o;g=ker(Q,e5,pc,Z4,Z5,aB,v5,a6,v6);d=V.o-o0;rm=(MJ(aa[21],a6,Z5)==MJ(aa[21],(a6+4)&_3,B5));(pas if rm else rej).add(d);rd=(((aB^_b)-aB+S1(eb[21])-S1(ea[21])+ch(eb[21],(v6+J2)&_3,v5^512)-ch(ea[21],v6,v5))&_3)==0
  if g!=(rm and rd):mm+=1
 return mm,_x(rej),_x(pas)
def _cl(x=0):
 T=Dc(1<<32);Cr=Dc(Je);L2=Dc(2).ln();SQ=Dc("2427.4970")*Dc("1.0477");q19=Dc("0.015594");qt=Dc("2.68622e-11");ws=Dc("1.0001");ys=Dc("0.99995");ps=(SQ/T)*q19*qt;SB=Dc("4662.9");E=Dc(5000)/T*SB;Mu=(-Dc("0.61").ln()/((1-E)*ys)).quantize(Dc("0.00001"),rounding="ROUND_CEILING");Ns=Mu/ps;M=Dc(58736);ptc=Dc(2)**Dc(Jf);hn=Dc("24.57");ho_=119;bh=Dc(244224)/Dc(1<<21)+Dc("0.000124");cr=Dc(244224)/Dc(1<<23)+Dc("0.0000705");sr=Dc("0.006399")*(cr/Dc("0.028635"))
 def op(h,m=M):return h+Dc(53)/Dc("251.5")+(Dc(6)+bh*Dc(32)+cr*Dc(15)+Dc("0.0003"))+(cr*(m/256)+sr*Dc(ho_))+sr*Dc("123.410819")+Dc("0.0032")+Dc("0.375")
 ops=op(hn);lg=lambda o,N=Ns:(N*o*ws/Cr+ptc).ln()/L2;sc=lambda o,N=Ns:_r(No(lg(o,N)),5);c5=lambda z:No(((z*Dc(100000)).to_integral_value(rounding="ROUND_CEILING"))/Dc(100000));ppe=(Dc("2446.8465")*Dc("1.0477")/T)*Dc("0.015662")*Dc("2.797874e-11")
 if x:return{"cs_m":No(M),"sens_fl":sc(ops+M/(Dc(256)*Dc("251.5")*ys)),"sens_sb_x2":sc(ops,(-Dc("0.61").ln()/((1-2*E)*ys)).quantize(Dc("0.00001"),rounding="ROUND_CEILING")/ps),"sens_hot_x2":sc(ops+hn),"sens_h3_m1":sc(ops,Ns*2),"sens_zero":sc(ops,Ns*SQ/Dc("1488")),"sens_sp75":sc(ops+Dc("0.75"))}
 pr=lg(ops);prim=c5(pr);Mb=No(Ns)/251.5;hw=2.0*Mb*((0.0001*251.5*No(ops))/1850000.0)**2;hy=2.0*Mb*((0.00005*251.5)/16383.0)**2
 return{"peak_ram_bytes":PB,"memory_log2_bytes":20.0,"preprocessing_log2":No(Jf),"ops_per_sol":No(ops),"hot_np":No(hn),"b_max":_m,"sb":No(SB),"mu_req":No(Mu),"primary_time_log2":prim,"primary_scalar_score":prim,"base_ledger":55.15529,"sens_pt":sc(op(Dc("24.28"),M),Mu/ppe),"h_work_exp_log10":_r(math.log10(hw),3),"h_yield_exp_log10":_r(math.log10(hy),3),"p_succ_bonferroni_lb":_r(No(Dc(1)-(-(Mu*(1-E)*ys)).exp()),6)}
def _dc():
 if _t((_E[r-7]-_A[r-7]-_E[r-11]-S1(_E[r-8])-ch(_E[r-8],_E[r-9],_E[r-10])-_K[r])&_3 for r in(11,12,13))!=(_0,_2,_4)or not all(((s0((w-4)&_3)-s0(w))&_3)==((Jc-J8)&_3)for w in Jd):return 0
 d8=((_Q[1]-_E[1])-(_P[1]-_A[1])-(S1(_Q[0])-S1(_E[0]))+4)&_3;dp=[_z()for _ in rg(33)];dp[32]={0,1}
 for i in rg(31,-1,-1):x,xp,y,ti=_B(_E[0],i),_B(_Q[0],i),_B(_1,i),_B(d8,i);dp[i]={c for c in(0,1)for z in(0,1)if(((s:=(y if x else z)+ti+c)&1)==(y if xp else z)and(s>>1)in dp[i+1])}
 m0=m1=0;rc={0}
 for i in R3:
  x,xp,y,ti=_B(_E[0],i),_B(_Q[0],i),_B(_1,i),_B(d8,i);o=[0,0];nr=_z()
  for c in rc:
   for z in(0,1):
    if((s:=(y if x else z)+ti+c)&1)==(y if xp else z)and(s>>1)in dp[i+1]:nr.add(s>>1);o[z]=1
  m0|=(not o[1])<<i;m1|=(not o[0])<<i;rc=nr
 if(m0|m1)!=J1 or m1!=_e:return 0
 for v in R3:
  ti,hi,j=_B(v,4),_B(v,3),v&7;dt=j+(hi<<31)+(ti<<13);w0=(_7-j+(hi<<31)-(ti<<13))&_3
  if(((_1+dt)&_3)-((_9+dt)&_3))&_3!=((_1-_9)&_3)or((s0(w0)-s0((w0+DD)&_3))&_3)!=(J6 if ti else J5):return 0
 for r in _SM("v7der",1).u32s(32):
  w=(r&~Jb&_3)|Ja
  for a,b,t_ in((20,5,1),(23,8,0),(24,13,0)):w^=(_B(w,a)^_B(w,b)^t_)<<b
  if((s0((w+J8)&_3)-s0(w))&_3)!=_3-3:return 0
 return 1
def _br(cbs,ns=16,nlc=239616):
 z2,z3,aH=_A[9],_A[10],_E[6];recs=[];cp=[]
 for gid,(Z4,base,V)in en(cbs):
  aB,aj,_,_=_a5(Z4,0);ep4,s4_,t215=aB^_b,s1(aj),(S0(Z4)+MJ(Z4,z3,z2))&_3;cmap={};cs=[]
  for m in R6:
   if not _B(V,m):continue
   Z5=base|H[m];v5=(Z5+_A[8]-t215)&_3;px=(_C6K+S1(v5)+ch(v5,aB,aH)+s4_)&_3;qx=(px-z2+S0(Z5)+MJ(Z5,Z4,z3))&_3;cs+=[(Z5,(Z5+J7)&_3,v5,v5^512,px,qx)];bc,_=Q0(Z4,Z5)
   for cx,st in bc.items():
    ct=Q2(st,ns)
    if ct:k=gk(cx);cmap[k]=cmap.get(k,0)+ct
  cp+=[(Z4,aB,ep4,cs)]
  for k,sc in cmap.items():recs+=[(sc,gid,k)]
 recs.sort(key=lambda x:(-x[0],x[1],x[2]));tb={}
 for sc,gid,k in recs:
  if _l(tb)>=nlc:break
  h=(k^(k>>21))&2097151
  if h not in tb:tb[h]=(gid<<2)|(k>>21)
 return tb,cp
def _rc(tb,cp,bls,rd=R8,icv=False):
 z3,ap13,aH,ep13=_A[10],_P[10],_E[6],_Q[6]
 for blk in bls:
  Q=blk if icv else _h(_IV,blk,rd)[0]
  for pc in _S:
   for e5,w7 in X8(Q[0],pc):
    cx=X7(Q,e5,pc[0],pc[1],pc[2]);k=W5(cx);h=(((k>>5)&8191)<<8)|(k>>18);ent=tb.get(h)
    if ent is _N or(ent&3)!=(k&3):continue
    Z4,aB,ep4,cs=cp[ent>>2]
    for Z5,B5,v5,u5,px,qx in cs:
     v6=(px+cx)&_3;a6=(qx+cx)&_3;ep6=(v6+J2)&_3;u6=(a6+4)&_3;t7_=(aH+S1(v6)+ch(v6,v5,aB)+_K[17])&_3;p7_=(ep13+S1(ep6)+ch(ep6,u5,ep4)+_K[17])&_3;t2_=(S0(a6)+MJ(a6,Z5,Z4))&_3;p2__=(S0(u6)+MJ(u6,B5,Z4))&_3
     if((p7_+p2__-t7_-t2_)&_3):continue
     m1,mp=_rp(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],Z4,Z5);x7=(s1(m1[15])+m1[10]+s0(m1[2])+m1[1])&_3;z7=(t7_+x7+t2_)&_3;v7=(z3+t7_+x7)&_3;u7=(ap13+p7_+x7)&_3
     if MJ(z7,a6,Z5)!=MJ(z7,u6,B5):continue
     if(((ep4-aB)+S1(u7)-S1(v7)+ch(u7,ep6,u5)-ch(v7,v6,v5))&_3):continue
     h1,_,_,_=_h(Q,m1,rd);h2,_,_,_=_h(Q,mp,rd)
     if h1==h2 and m1!=mp:
      if(ar(aJ(m1),rd,Q)==ar(aJ(mp),rd,Q)if icv else vt(blk,m1,mp,rd)[0]):return(Q if icv else blk,m1,mp)
 return _N
def _vs():
 cdr=_dc();V=_W();Sr=_5;xm=0
 for _ in rg(64):Rf=Sr;Rf^=(Rf<<13)&M4;Rf^=Rf>>7;Rf^=(Rf<<17)&M4;t=V.X(Sr,V.B(V.L(Sr,13),M4));t=V.X(t,V.R(t,7));Sr=V.X(t,V.B(V.L(t,17),M4));xm+=Sr!=Rf
 vr=_W();off=0;rok=1
 for _,Sz in Jh:
  if Sz&31:rok=0
  vr.St(off,42405);vr.St(off+Sz-32,23130);rok&=(vr.Ld(off)==42405 and vr.Ld(off+Sz-32)==23130);off+=Sz
 rok&=off==PB;gzb=GP[1]&~(_y(1<<b for b in J3));gz_m=_y(_B(GP[1],b)<<i for i,b in en(J3));tb,cp=_br([(GP[0],gzb,1<<gz_m)],ns=16);rs=_rc(tb,cp,[_GH],R8,True);e2e_ok=_n(rs is not _N and rs[1]==_G1 and rs[2]==G1P)
 return{"cdr_ok":cdr,"e2e_ok":e2e_ok,"mini_cl":_l(tb),"n_reg":_l(Jh),"disj_ok":rok,"peak_ram_bytes":PB,"slack_b":PB-off,"s0_peak":524288,"s2_scr":16384,"ovl_b":15360,"s2_load":.6743,"xs_mism":xm,"xs_ops":V.o//64,"s12_l2":_r(math.log2((1<<44)/Je),4),"s0_l2":_r(math.log2(52300*3600*2.8e9*8/Je),5),"pre_l2":No(Jf)}
_SR1=[_y(_B(S1(1<<j),b)<<j for j in R3)for b in R3]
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
  if m==0 and r!=0:return _N
 for p in rg(31,-1,-1):
  if not hp[p]:continue
  for q in rg(p):
   if hp[q]and _B(pm[q],p):pm[q]^=pm[p];pr[q]^=pr[p]
 x0=_y((1<<p)for p in R3 if hp[p]and pr[p])
 return x0,[(1<<f)|_y((1<<p)for p in R3 if hp[p]and _B(pm[p],f))for f in R3 if not hp[f]]
_X6=Q9(J2,1);_X7=Q9(J9,0)
def _gf(tb,cm,fm0,fv0,mfb,df):
 for dx,fm,fv in tb:
  if fm0 and(fm&fm0)and((fv&fm0)!=fv0):continue
  yx=S1(dx);cK=cm&~fm&_3;fb=[b for b in R3 if _B(cK,b)]
  if _l(fb)>mfb:continue
  ff=fm|fm0|cK
  for ci in rg(1<<_l(fb)):
   xr=fv|fv0
   for k,b in en(fb):
    if _B(ci,k):xr|=1<<b
   d=(yx-df(xr,dx))&_3
   if d&1:continue
   v0=d>>1
   for v in(v0,v0|0x80000000):
    if v&~yx&_3:continue
    sl=Q5([(1<<b,_B(xr,b))for b in R3 if _B(ff,b)]+[(_SR1[b],_B(v,b))for b in R3 if _B(yx,b)])
    if sl is not _N:yield sl
def Q0(Z4,Z5):
 z2,z3,aH=_A[9],_A[10],_E[6];aB,aj,v5,_=_a5(Z4,Z5);ep4,u5,B5=aB^_b,v5^512,(Z5+J7)&_3;px=(_C6K+S1(v5)+ch(v5,aB,aH)+s1(aj))&_3;qx=(px-z2+S0(Z5)+MJ(Z5,Z4,z3))&_3;p6=(_P[9]+_Q[5]+S1(u5)+ch(u5,ep4,_Q[6])+_K[16]+s1(aj))&_3;q6=(p6-_P[9]+S0(B5)+MJ(B5,Z4,_P[10]))&_3;vok=(((p6-px)&_3)==J2 and((q6-qx)&_3)==4);qm,da,de=(qx-px)&_3,(_P[10]-z3)&_3,(_Q[6]-aH)&_3;b7=_B(v5,27);ou={}
 for x0,bs in _gf(_X6,135680,1<<27,b7<<27,32,lambda xr,dx:(J9-da-de-(ch(xr^dx,u5,ep4)-ch(xr,v5,aB)))&_3):
  if _l(bs)>18:continue
  x=x0
  for g in rg(1<<_l(bs)):
   if g:x^=bs[(g&-g).bit_length()-1]
   a6=(x+qm)&_3;u6=(a6+4)&_3
   if((da-(S0(u6)-S0(a6)+MJ(u6,B5,Z4)-MJ(a6,Z5,Z4)))&_3)==J9:
    xp=(x+J2)&_3
    if((da+de+S1(xp)-S1(x)+ch(xp,u5,ep4)-ch(x,v5,aB))&_3)==J9:
     cx=(x-px)&_3
     if cx not in ou:ce=(z3+aH+S1(x)+ch(x,v5,aB)+_K[17])&_3;ca=(ce-z3+S0(a6)+MJ(a6,Z5,Z4))&_3;ou[cx]=(Z5,B5,a6,u6,v5,u5,x,xp,(ce-ca)&_3,(ca-ce)&_3)
 return ou,vok
def Q2(st,NS):
 Z5,B5,a6,u6,v5,u5,v6,ep6,_,cd=st
 if(~(u6^B5)&~(a6^Z5)&_3)&(u6^a6):return 0
 mf=mv=tt=0
 for b in R3:
  x,y,xp,yp=_B(a6,b),_B(Z5,b),_B(u6,b),_B(B5,b)
  if xp!=yp and x==y:mf|=1<<b;mv|=x<<b
  elif xp==yp and x!=y:mf|=1<<b;mv|=xp<<b
 for x0,bs in _gf(_X7,(v6^ep6)|(v5^u5),0,0,7,lambda xr,dx:(-(J4+(ch(xr^dx,ep6,u5)-ch(xr,v6,v5))))&_3):
  nb=_l(bs);Sr=(_5^x0^((cd<<13)&M4))&M4 or 1;hs=0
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
  v7=(((r&inv)|mv)+dc_)&_3;u7=(v7+J9)&_3
  if((J4+S1(u7)-S1(v7)+ch(u7,ep6,u5)-ch(v7,v6,v5))&_3)==0:h+=1
 return(h/n)*(2.0**-bin(mm).count("1"))
def rv(q):
 ei=q["experiment_id"];ou=[]
 for r in q["trials"]:
  t,sd=r["trial"],r["seed"]
  if t==0:G=_SR(f"{ei}:t0",sd);h1,w1,a1,e1=_h(_GH,_G1,37);h2,w2,a2,e2=_h(_GH,G1P,37);cok=_n(h1==h2 and ar(aJ(_G1),37,_GH)==ar(aJ(G1P),37,_GH)and _t(a1[7:18])==_A and _t(a2[7:18])==_P and _t(e1[11:18])==_E and _t(e2[11:18])==_Q and[i for i in rg(37)if w1[i]!=w2[i]]==[7,8,10,15,23,24]and all(a1[r]==a2[r]and e1[r]==e2[r]for r in rg(28,41)));s25=_n(vt(_50,_51,_5P,25)[0]);s24=_n(vt(_40,_41,_4P,24)[0]);b0m,b0o,b0ps=_vb(G);hm,_,hps=_vh();rfm,rfmi,rff,rfo=_vr(G);csm,csb,csh=_vc(G);s18m,_,s18w=_v8(G);zw=_vz();Ok=_n(cok and s25 and s24 and b0m==0 and b0o==75520 and hm==0 and rfm==0 and csm==0 and s18m==0 and(hps+b0ps)<29.00 and rfmi==6 and rff<=38 and rfo<=39 and csb<=58736 and csh<=87 and s18w<=161 and zw==32);ou+=[TD(t,{"all_checks_ok":Ok,"table5_witness_ok":cok,"std25_and_std24_ok":_n(s25 and s24),"bs_block0_mism":b0m,"bs_block0_ops_per_sol":b0ps,"hot_static_mism":hm,"hot_static_ops_per_sol":_r(hps+b0ps,3),"rf1_mism":rfm,"rf1_miss_ops":rfmi,"rf1_hit_fail_ops":rff,"rf1_hit_ok_ops":rfo,"cs_cube_mism":csm,"cs_cube_bs_256_ops":csb,"cs_cube_handoff_ops":csh+zw,"step18_abort_mism":s18m,"step18_worst_ops":s18w})]
  elif t==1:ou+=[TD(t,_cl())]
  elif t==15:ou+=[TD(t,_cl(1))]
  elif 2<=t<=5:
   G=_SR(f"{ei}:live:{t}",sd);Q,_,_,_=_h(_IV,G.aI(16),R8);ss_=[];cs_=_z();mm=0;Rn=0
   for ix,pc in en(_S):
    for e5,w7 in X8(Q[0],pc):
     cx=X7(Q,e5,pc[0],pc[1],pc[2]);cs_.add(cx);ss_+=[cx]
     if Rn<8:
      m1,mp=_rp(Q,e5,w7,pc[0],pc[1],pc[2],pc[11],GP[0],GP[1]);_,_,aa,ea=_h(Q,m1,R8);_,_,ab,eb=_h(Q,mp,R8)
      if not(_t(aa[7:18])==_A and _t(ab[7:18])==_P and _t(ea[11:18])==_E and _t(eb[11:18])==_Q):mm+=1
      Rn+=1
   ou+=[TD(t,{"live_sols":_l(ss_),"live_unique_c16":_l(cs_),"e2e_checked":Rn,"e2e_mismatches":mm})]
  elif t==6:ou+=[TD(t,_vs())]
  elif 7<=t<=10:G=_SR(f"{ei}:zj:{t}",sd);m0=G.aI(16);Q,_,_,_=_h(_IV,m0,R8);cs=[X7(Q,e5,pc[0],pc[1],pc[2])for pc in _S for e5,_ in X8(Q[0],pc)];u=_l(_z(cs));ou+=[TD(t,{"epoch_l_cnt":1,"epoch_sols":_l(cs),"epoch_unique_c16":u,"epoch_extra_same_c16":_l(cs)-u,"gz_c16_present":0,"bonferroni_ub_per_sol":0.005})]
  elif 11<=t<=12:G=_SR(f"{ei}:csf:{t}",sd);r=[_vc(G,1,2)for _ in rg(6)];ou+=[TD(t,{"csf_n":_l(r),"csf_min":min(o:=[x[1]for x in r]),"csf_max":_x(o),"csf_hits":min(x[2]for x in r),"csf_mism":_y(x[0]for x in r)})]
  elif t<=14:G=_SR(f"{ei}:csf:{t}",sd);dm,do,_=_vc(G,1,3);ou+=[TD(t,{"det_ops":do,"det_mism":dm})]
  else:ou+=[TD(t)]
 return ou
def ru(q):
 ei=q["experiment_id"];pk=pn=0
 for Z4,Z5,nl,sc,crc in _CR:bc,_=Q0(Z4,Z5);e=_s((c,Q2(st,16))for c,st in bc.items());e=[(c,n)for c,n in e if n];pn+=_l(e);pk+=_n(_l(e)==nl and _y(n for _,n in e)==sc and zlib.crc32((",".join("%08x:%d"%(c,n)for c,n in e)).encode())==crc)
 af,ag,cv2=_TC;ck2=cvb=cc=0;kf,knf=_z(),_z()
 for m in R6:
  if not _B(cv2,m):continue
  cc+=1;bc,vok=Q0(af,ag|H[m])
  if not vok:cvb+=1
  ck2+=_l(bc)
  for cx in bc:kf.add(gk(cx));knf.add(W7(cx))
 prs=[GP]+[(x[0],x[1])for x in Jj];TN=24;Rk=[];Ur=[];gzc=0
 for pi,(Z4,Z5)in en(prs):
  bc,_=Q0(Z4,Z5);es=[(c,Q2(st,32),st)for c,st in bc.items()];es=[x for x in es if x[1]]
  if pi==0:gzc=_n(any(c==11863576 for c,_,_ in es))
  es.sort(key=lambda x:(-x[1],x[0]));Rk.extend(x[2]for x in es[:TN]);Ur.extend(x[2]for x in es[::_x(1,_l(es)//TN)][:TN])
 ou=[]
 for r in q["trials"]:
  t,sd=r["trial"],r["seed"]
  if t<8:G=_SM(f"{ei}:ho:{t}",sd);Qr=[Q3(s,G,512)for s in Rk];Qu=[Q3(s,G,128)for s in Ur];Mr=_y(Qr)/_l(Qr);Mu=_y(Qu)/_l(Qu);ou+=[TD(t,{"cpp_ok":pk,"cpp_n":pn,"gz_ok":gzc,"c1_corners":cc,"c1_vbad":cvb,"c1_kpi":ck2,"c1_cl":_l(kf),"c1_nofold":_l(knf),"c1_saved":_l(knf)-_l(kf),"c1_ratio":_r(ck2/_l(kf),2),"n_ranked":_l(Rk),"ho_draws":512*_l(Rk)+128*_l(Ur),"ho_r_e6":_r(Mr*1e6,3),"ho_u_e6":_r(Mu*1e6,3),"r_over_u":_r(Mr/Mu,3)if Mu>0 else 0.0})]
  else:ou+=[TD(t)]
 return ou
def Q6():
 M=[_y(_B(s0(1<<j),r)<<j for j in R3)for r in R3];I=[1<<j for j in R3]
 for c in R3:
  p=next(k for k in rg(c,32)if _B(M[k],c));M[c],M[p]=M[p],M[c];I[c],I[p]=I[p],I[c]
  for r in R3:
   if r!=c and _B(M[r],c):M[r]^=M[c];I[r]^=I[c]
 return _t(I)
_SI=Q6();Z0=lambda y:_y(((_SI[r]&y).bit_count()&1)<<r for r in R3)
def _iQ(e5,w7,e6,a2,w8,aq,Z4,Z5,cx,x7,w1,w3,w4,w5,w6):
 a1=(e5+S0(_A[1])+MJ(_A[1],_A[0],a2)-_A[2])&_3;e4=(_E[1]-_A[1]-S1(_E[0])-_K[8]-w8-ch(_E[0],e6,e5))&_3;a0=(e4+S0(_A[0])-_A[1]+MJ(_A[0],a2,a1))&_3;th=(_E[0]-2*_A[0]-S1(e6)-_K[7]+S0(a2)+MJ(a2,a1,a0)-ch(e6,e5,e4))&_3;q0=(th-w7)&_3;e7b=(_A[0]+q0-S0(a2)-MJ(a2,a1,a0))&_3;e6b=(e6-a2-S1(e5)-ch(e5,e4,e7b)-_K[6]-w6)&_3;q1=(e6b-a2+S0(a1)+MJ(a1,a0,q0))&_3;e5b=(e5-a1-S1(e4)-ch(e4,e7b,e6b)-_K[5]-w5)&_3;q2=(e5b-a1+S0(a0)+MJ(a0,q0,q1))&_3;e4b=(e4-a0-S1(e7b)-ch(e7b,e6b,e5b)-_K[4]-w4)&_3;q3=(e4b-a0+S0(q0)+MJ(q0,q1,q2))&_3;q4=(e7b-q0-S1(e6b)-ch(e6b,e5b,e4b)-_K[3]-w3)&_3;aB,aj,v5,x5=_a5(Z4,Z5);w9=(_E[2]-_A[2]-S1(_E[1])-ch(_E[1],_E[0],e6)-_K[9]-e5)&_3;w0=(cx-w9-s0(w1))&_3;w2=Z0((x7-s1(x5)-aq-w1)&_3);q5=(e6b-q1-S1(e5b)-ch(e5b,e4b,q4)-_K[2]-w2)&_3;q6=(e5b-q2-S1(e4b)-ch(e4b,q4,q5)-_K[1]-w1)&_3;q7=(e4b-q3-S1(q4)-ch(q4,q5,q6)-_K[0]-w0)&_3;Q=(q0,q1,q2,q3,q4,q5,q6,q7);m1=(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,aq,_0,_2,_4,aj,x5);mp=_q(m1);mp[7]=(mp[7]+J8)&_3;mp[8]=(mp[8]-4)&_3;mp[10]=(mp[10]+DD)&_3;mp[15]=(mp[15]+4)&_3
 return Q,m1,_t(mp)
def rt(q):
 ei=q["experiment_id"];c8=_n(all(((s0((w-4)&_3)-s0(w))&_3)==((Jc-J8)&_3)for w in Jd));tok=_n(((s0(_T1)-s0((_T1+DD)&_3))&_3)==J5 and((s0(_T2)-s0((_T2+DD)&_3))&_3)==J6 and((s1((_Y2+Jc)&_3)-s1(_Y2))&_3)==J6 and((s1((_Y1+Jc)&_3)-s1(_Y1))&_3)==J5);wok=_n(_h(_WQ,_WM,R8)[0]==_h(_WQ,_WP,R8)[0]and _WM!=_WP and ar(aJ(_WM),R8,_WQ)==ar(aJ(_WP),R8,_WQ));z3,aH=_A[10],_E[6];ts=[]
 for Z4,Z5,cl in[(GP[0],GP[1],(11863576,))]+_q(Jj):
  bc,_=Q0(Z4,Z5);aB,aj,v5,x5=_a5(Z4,Z5)
  for cx in cl:
   if cx in bc:ts+=[(Z4,Z5,aB,aj,x5,cx,(s1(aj)+cx)&_3,bc[cx])]
 p25,p26=3293184.0/2**32.0,637534208.0/2**32.0;ou=[]
 for r in q["trials"]:
  t,sd=r["trial"],r["seed"]
  if t<8:
   G=_SR(f"{ei}:smc:{t}",sd);dp=[]
   for ie in rg(_l(ts)):
    Z4,Z5,aB,aj,x5,cx,ao,st=ts[(ie+t*7)%_l(ts)];a5_,b5_,a6_,b6_,ac,u5_,e6s,u6_,dc_,_=st;p0_,u0_=b6_^b5_,a6_^a5_
    if(~p0_&~u0_&(b6_^a6_))&_3:continue
    mm=p0_^u0_;mv=(p0_&~u0_&a6_)|(~p0_&u0_&b6_);inv=_3^mm;t7_=(aH+S1(e6s)+ch(e6s,ac,aB)+_K[17])&_3
    for r in G.aI(1536):
     z7=(r&inv)|mv;v7=(z7+dc_)&_3;u7=(v7+J9)&_3
     if((J4+S1(u7)-S1(v7)+ch(u7,u6_,u5_)-ch(v7,e6s,ac))&_3)==0:
      x7=(v7-z3-t7_)&_3;pc=_S[G.u32()&127];e5=(G.u32()&~J1&_3)|_e;w7=(G.u32()&~Jb&_3)|Ja
      for a,b,t_ in((20,5,1),(23,8,0),(24,13,0)):w7^=((_B(w7,a)^_B(w7,b)^t_)<<b)
      w1=G.u32();dp+=[(e5,w7,pc[0],pc[1],pc[2],(pc[7]-e5)&_3,pc[11],Z4,Z5,aB,aj,x5,cx,ao,x7,w1,Z0((x7-s1(x5)-pc[11]-w1)&_3),a6_,z7,ac,u5_,e6s,u6_,v7,u7)];break
    if _l(dp)>=16:break
   p0=dp[0];q_,b1_,p1_=_iQ(p0[0],p0[1],p0[2],p0[3],p0[4],p0[6],p0[7],p0[8],p0[12],p0[14],p0[15],286331153,572662306,858993459,0x44444444);_,bw,ba,be=_h(q_,b1_,20);_,bwp,bap,bep=_h(q_,p1_,20);bok=_n(bw[16]==p0[13]and bw[17]==p0[14]and bwp[16]==bw[16]and bwp[17]==bw[17]and ba[21]==p0[18]and be[21]==p0[23]and bep[21]==p0[24]and ba[22]==bap[22]and be[22]==bep[22]);r9,r0t,r1t,r2t,pl=3072,32768,12288,24576,_l(dp);z9=[];q9=G.aI(r9*2)
   for i in rg(r9):
    p=dp[q9[2*i]%pl];w3=q9[2*i+1];x8=(s1(p[13])+_0+s0(w3)+p[16])&_3;t1=(p[9]+S1(p[23])+ch(p[23],p[21],p[19])+_K[18]+x8)&_3;v8=(p[7]+t1)&_3;u8=(t1+S0(p[18])+MJ(p[18],p[17],p[8]))&_3
    if MJ(u8,p[18],(p[17]+4)&_3)==MJ(u8,p[18],p[17])and((p[20]-p[19]+ch(v8,p[24],p[22])-ch(v8,p[23],p[21]))&_3)==0:z9+=[(p,w3,x8,u8,v8)]
   M_=[]
   if z9:
    q0,m9=G.aI(r0t),_l(z9)
    for i in rg(r0t):
     p,w3,x8,u8,v8=z9[i%m9];w4=q0[i];x9=(s1(p[14])+_2+s0(w4)+w3)&_3;t1=(p[19]+S1(v8)+ch(v8,p[23],p[21])+_K[19]+x9)&_3;v9=(p[8]+t1)&_3;q9_=(v9+J7)&_3
     if((p[22]-p[21]+S1(q9_)-S1(v9)+ch(q9_,v8,p[24])-ch(v9,v8,p[23]))&_3)==0:M_+=[(p,w3,w4,x8,x9,u8,v8,v9,q9_)]
   L_=[]
   if M_:
    q1_,m0=G.aI(r1t),_l(M_)
    for i in rg(r1t):
     p,w3,w4,x8,x9,u8,v8,v9,q9_=M_[i%m0];w5=q1_[i];y0=(s1(x8)+_4+s0(w5)+w4)&_3;ax=(p[17]+p[21]+S1(v9)+ch(v9,v8,p[23])+_K[20]+y0)&_3;qp0=(ax+4)&_3
     if((p[24]-p[23]+S1(qp0)-S1(ax)+ch(qp0,q9_,v8)-ch(ax,v9,v8))&_3)==0:L_+=[(p,w3,w4,w5,x8,x9,y0,u8,v8,v9,q9_,ax,qp0)]
   j2=j5=j6=hb=fc=0
   if L_:
    q2_,m1_=G.aI(r2t),_l(L_)
    for i in rg(r2t):
     p,w3,w4,w5,x8,x9,y0,u8,v8,v9,q9_,ax,qp0=L_[i%m1_];w6=q2_[i];y1=(s1(x9)+p[10]+s0(w6)+w5)&_3;ay=(p[18]+p[23]+S1(ax)+ch(ax,v9,v8)+_K[21]+y1)&_3
     if ch(ay,qp0,q9_)!=ch(ay,ax,v9):continue
     y2=(s1(y0)+p[11]+s0(p[1])+w6)&_3;aA=(u8+v8+S1(ay)+ch(ay,ax,v9)+_K[22]+y2)&_3
     if ch(aA,ay,qp0)!=ch(aA,ay,ax):continue
     j2+=1;y3=(s1(y1)+p[13]+s0(p[4])+p[1])&_3;x3=(s1(y1)+p[13]+s0((p[4]-4)&_3)+((p[1]+J8)&_3))&_3;y4=(s1(y2)+p[14]+s0(p[5])+p[4])&_3;x4=(s1(y2)+p[14]+s0(p[5])+((p[4]-4)&_3))&_3;k5=(((s1(x3)+x8+s0((p[6]+DD)&_3)+p[5])&_3)==((s1(y3)+x8+s0(p[6])+p[5])&_3));k6=(((s1(x4)+x9+s0(_0)+((p[6]+DD)&_3))&_3)==((s1(y4)+x9+s0(_0)+p[6])&_3));j5+=k5;j6+=k6
     if k5 and k6:
      hb+=1;Q_,c1_,P1_=_iQ(p[0],p[1],p[2],p[3],p[4],p[6],p[7],p[8],p[12],p[14],p[15],w3,w4,w5,w6)
      if _h(Q_,c1_,R8)[0]==_h(Q_,P1_,R8)[0]and c1_!=P1_:fc+=1
   q20=(_l(M_)/r0t)*(_l(L_)/r1t)*(j2/r2t)if(M_ and L_ and j2)else 0.0;qt=q20*p25*p26;ou+=[TD(t,{"cnt8_ok":c8,"tau_ok":tok,"witness_ok":wok,"bijection_ok":bok,"pool19":pl,"h19":_l(z9),"r19":_r(_l(z9)/r9,6),"h20":_l(M_),"h21":_l(L_),"h22":j2,"dw25":j5,"dw26":j6,"dw26_r":_r(j6/j2,5)if j2 else 0.0,"joint":hb,"sfs_ver":fc,"qtail_l2":_r(math.log2(qt),4)if qt>0 else -99.0})]
  else:ou+=[TD(t)]
 return ou
def main():
 D={'gz37-v5-rf1-verify':rv,'gz37-v5-rf1-upper-q18':ru,'gz37-v5-rf1-tail':rt};W=lambda o:sys.stdout.write(json.dumps(o,separators=(',',':'))+'\n')
 if _l(sys.argv)>1 and sys.argv[1]=='--self-test':W({k:D[f'gz37-v5-rf1-{e}']({'experiment_id':f'gz37-v5-rf1-{e}','trials':[{'trial':i,'seed':s+i}for i in rg(n)]})for k,e,s,n in(('verify','verify',100,16),('upper_q18','upper-q18',200,8),('tail','tail',300,8))});return 0
 q=json.loads(sys.stdin.read());W({'schema_version':1,'trials':D[q['experiment_id']](q)});return 0
if __name__=='__main__':raise SystemExit(main())
