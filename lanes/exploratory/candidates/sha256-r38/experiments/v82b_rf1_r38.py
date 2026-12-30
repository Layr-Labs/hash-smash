import sys,base64,json,math,zlib,hashlib,struct as st,random;from decimal import Decimal as Dc,getcontext;getcontext().prec=80;J=range;en=enumerate;tu=tuple;rn=round;O=float;sr=sorted;ls=list;iN=int;P=len;su=sum;mn=min;mX=max;sT=set;M=J(32);R6=J(16);R0=J(30);R9=J(8);R4=J(4);R7=J(16,32);R2=J(2,32);R1=J(17,30);I=lambda x,k:(x>>k)&1;d=lambda x:type(x)is _C;R8=38;cF=2728;pD="50.4697166";hS=20261200;U=0xFFFFFFFF;SX=0x517CC1B727220A95;K6=(1<<26)-1;RC="ROUND_CEILING";E4=135168;E5=135680;BM=16383;M4=(1<<64)-1;g=(1<<256)-1;M2=(1<<128)-1;C2=1<<128;pR=[x for x in J(2,312)if all(x%q for q in J(2,x))][:64];F=tu(iN(math.cbrt(x)%1*(1<<32))for x in pR);zd=lambda x:zlib.decompress(base64.b85decode(x));A=st.unpack('>282I',zd('c-qV2e3rgDeO;?f-shsF{$H&E`GV?avu5<jH{V<x{ot(R1@8V#k+iqWo(Go;*QD%s-P;th@BlZ@v4s}uGvXCBb@#HTbvN6;=*yV@uXm|Z<Smh%t#R)HEp~O7#(S_`Js&G36Ts+`U0cUjx1*z^H1f|(uBvZyZ#<nJe*N3x1HUg=XWa-<<2W$QE`USRa*=G0$h+om$Etj0vj_Y%(n*s3dADCepz$OBw_X;nUgh=i>91~G&Ygb$lm5e*k_~q(#O=POCzV$ntg&8^^HFhKxNiB>Bd@AB7ybSaQOLbM|6$;##{rA~#ra<6{quuW+E?_{(k)l69&vK<h}5|0R3Nmu{-C(^DzD=A&TpQrDLNUkar^&Ewodb`C*QuS-0^A6kE!!kgw80u9hYVBi2v3NeFb#2`3eiF9~(OT)>>}Zchhw7mYEY@&rja?!TnODt)gAwA^!=xJslK2t#^^L_?z-9zouyA6!&?Dq~`J#_#f#%wZ8Mg$@7KAt!p35RuKPYvHsifX>Aew9BVp*?DlM3u;^^2(u}|x+RybEQkJVPYIU6TVRo4-&&1Oc1L79S?kc<TO7H2jlfu#S@*mw=vM0ZB!P9z&8}2@O8DdfajHk1%we_KexBvCe%?hDwe~U>3FoM*8;zdj@fbqH8yhpLGm=-WF{I`$37nwBMDz}S)f$5Z(00Tqo))z<bADekd%VdEQP;9GY9s|RHFKh+*$AS*<rJQnLU|_zb5XZo9FK&yUxnSvs_y1TKO00jlezE@HE~+*8e~I-U*2PYH_9$EJ*`MsRr|ygMAGgD|rY7AgV3{OxtIm$;z`m`=4jlO!e2VeUl}nBPn@$|sa_q#x5|K-Fw&|j#m#kl%y&<qeOCfQ4>Wm3H)D#-mzmomC{MiHD{lVe2>z~ct3&fZ2#yLnCojRax_}4y1F{WNeGoj(N;h%bKD~1EvMvV5af#N{11CL{8I{kXobKtD)j48SP60?Ab;*y-}72(;YA;NFnMWW?xgD1uLUcU5R&hC@ds^tfG)s*gT6geg;sHP;lR%X6fpq`w}Sv`3fL!el$%=|DGH5LZDG`Rz8E_@D#_m~_Qm>L*<FfuT({|AQT-wzD`@BdTzUjL6Ff$_I}0u!@+U)_y<P#$Rc#w8-=#O)0aYrZ`V418yR_yQ0=0OHRF82DKj82D9yI0cA1fY=3yzX0(MApXO^z_$d5mjcx;2huAJFz~Hfz`(ad0Xe=8l|&0mp1IEy;N$A+?`LG{;~C~^WME|Wi1`46>>me)=id?-VuAD`AYXzrfq{Vm7~u>|KrDBGfq?@^GadjENkHrXl?2g1hcPGsF(;G;i2;4h*Z`yx5bD5u0b~pS!ExBW'));IV,gH,_G1,_51,q4_,K,_P,H,_Q,wQ,wM,_W8,tC=A[:8],A[8:16],A[16:32],A[32:48],A[48:64],A[64:75],A[75:86],A[86:93],A[93:100],A[100:108],A[108:124],A[124:128],A[128:131];cR_=tu(A[131+5*i:136+5*i]for i in J(3));cT=tu((A[146+10*i],A[147+10*i],A[148+10*i:156+10*i])for i in J(6));EF,VM,VV,WD,DD,AF,ND,D4,D6,D7,T1,T2,_T1,_T2,_Y1,_Y2=A[206:222];GP=A[222:224];AH,AM,AL,A0,AQ,R,AW,AC,AR,AB,AX,A5,AT=A[224:237];DH=A[237:241];DM,DT=A[241:243];_J1,_J2,_J3,X,S=A[243:248];F7=H[0]^_Q[0];T={7:WD,8:-4,10:DD,15:4};dM=lambda m,ds:tu((x+ds.get(i,0))&U for i,x in en(m));_p0=lambda n:(A[248],A[249]-(n>2000),A[250],A[251])+(0,)*11+(n,);G1P=dM(_G1,T);_50=_p0(1421);r5=dM(_51,{8:A[252],9:A[253],11:A[254]});p4=_p0(2675);r4=dM(q4_,{8:A[255],9:A[256],11:A[257]});wP=dM(wM,T);CB=(10,11,20,31);CF=tu(su(I(m,b)<<CB[b]for b in R4)for m in R6);rR=tu((a,b*64)for a,b in zip(zd("c-l=*(T;;K4EvRQ!q{!-K498!SRoBiQ3{uqvEA2Sht$*F?AWp$>(Tj~G?Vo(juW=8^Bc<&9JZz<**e9_GO24X#LWenJ8~<WmrM^f?B5tYyn9wQd-qAh@-H-}LoglC`=C^!f?mPy;YBI!#U}Z;l*g149UFdTn2!Tl9H8qWBU0w9)P?DUE+L6=mXV}sKWQ-ydd9K7-o}kf$nBoq5i*s0r{(>~_M%l_%U(Mn&x-U~(X5&O01=sSzW").decode().split(),A[258:282]));PB=su(Sz for _,Sz in rR);assert PB==1048576;TD=lambda t,o=None:{"trial":t,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o is not None else{})};B=lambda x,n:((x>>n)|(x<<(32-n)))&U;S0=lambda x:B(x,2)^B(x,13)^B(x,22);E=lambda x:B(x,6)^B(x,11)^B(x,25);s0=lambda x:B(x,7)^B(x,18)^(x>>3);s1=lambda x:B(x,17)^B(x,19)^(x>>10);C=lambda x,y,z:z^(x&(y^z));D=lambda x,y,z:(x&y)|(z&(x|y))
def Sh(b,m,c=R8):
 w=ls(m)+[0]*mX(0,c-16)
 for i in J(16,c):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&U
 a=[b[3],b[2],b[1],b[0]]+[0]*c;e=[b[7],b[6],b[5],b[4]]+[0]*c
 for r in J(c):d=(e[r]+E(e[r+3])+C(e[r+3],e[r+2],e[r+1])+F[r]+w[r])&U;f=(S0(a[r+3])+D(a[r+3],a[r+2],a[r+1]))&U;e[r+4]=(a[r]+d)&U;a[r+4]=(d+f)&U
 return tu([(b[i]+a[c+3-i])&U for i in R4]+[(b[4+i]+e[c+3-i])&U for i in R4]),w,a,e
def ar(d,e=R8,f=IV):
 g=P(d)*8;a=bytearray(d)+b"\x80"
 while(P(a)%64)!=56:a.append(0)
 a+=st.pack(">Q",g);c=f
 for b in J(0,P(a),64):c,_,_,_=Sh(c,st.unpack(">16I",a[b:b+64]),e)
 return"".join(f"{x:08x}"for x in c)
aJ=lambda w:st.pack(f">{P(w)}I",*w)
def vt(c,d,e,b=R8):a,_,_,_=Sh(IV,c,b);f,h,i,j=Sh(a,d,b);k,l,m,n=Sh(a,e,b);g=ar(aJ(c)+aJ(d),b);o=ar(aJ(c)+aJ(e),b);return(f==k and g==o and d!=e),a,f,g,(h,i,j,l,m,n)
class sR:
 def __init__(Z,t,s):Z.t=f"{t}:{s}".encode();Z.c=0
 def aI(Z,n):d=hashlib.shake_256(Z.t+st.pack(">I",Z.c)).digest(4*n);Z.c+=1;return st.unpack(f">{n}I",d)
 def u32(Z):return Z.aI(1)[0]
class sM:
 def __init__(Z,t,s):Z.s=iN.from_bytes(hashlib.shake_256(f"{t}:{s}".encode()).digest(8),"big")|1
 def u32s(Z,n):
  o=[];s=Z.s
  for _ in J(n):s=(s+0x9E3779B97F4A7C15)&M4;z=s;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M4;z=((z^(z>>27))*0x94D049BB133111EB)&M4;o.append((z^(z>>31))&U)
  Z.s=s;return o
_wm=lambda m,a,v:m.__setitem__(a,m.get(a,0)|v)
class wR_:
 def __init__(Z,lm=PB):Z.o=0;Z.m={};Z.l=lm
 def A(Z,a,b):Z.o+=1;return(a+b)&g
 def S(Z,a,b):Z.o+=1;return(a-b)&g
 def B(Z,a,b):Z.o+=1;return a&b
 def O(Z,a,b):Z.o+=1;return a|b
 def X(Z,a,b):Z.o+=1;return a^b
 def N(Z,a):Z.o+=1;return a^g
 def L(Z,a,s):Z.o+=1;return(a<<s)&g
 def R(Z,a,s):Z.o+=1;return a>>s
 def Br(Z,c):Z.o+=1;return bool(c)
 def rand256(Z,v):Z.o+=1;return v&g
 def _k(Z,a):
  if(a&31)or a<0 or a+32>Z.l:raise ValueError(a)
  Z.o+=1
 def Ld(Z,a):Z._k(a);return Z.m.get(a,0)
 def St(Z,a,v):Z._k(a);Z.m[a]=v&g
_S=[]
for _v in M:
 _ti,_hi,_j=I(_v,4),I(_v,3),_v&7;_e6=(S+_j+(_hi<<31)+(_ti<<13))&U;_a2=(X+_j+(_hi<<31)+(_ti<<13))&U;_w10=(_T1-_j+(_hi<<31)-(_ti<<13))&U
 for _w8 in _W8:_ca1=(S0(K[1])+D(K[1],K[0],_a2)-K[2])&U;_ce4=(H[1]-K[1]-E(H[0])-F[8]-_w8)&U;_ca0=(S0(K[0])-K[1])&U;_cth=(H[0]-2*K[0]-E(_e6)-F[7]+S0(_a2))&U;_kw9=(H[2]-K[2]-E(H[1])-C(H[1],H[0],_e6)-F[9])&U;_ke4=(_ce4-(_e6&H[0])+H[0]+1)&U;_ka0=(_ca0+(K[0]&_a2))&U;_S.append((_e6,_a2,_w8,_ca1,_ce4,_ca0,_cth,_kw9,_ke4,_ka0,K[0]^_a2,_w10))
D2=[((p[4]+p[5]-(H[0]&p[0])+(K[0]&p[1]))&g,K[0]^p[1],(p[1]-F[2])&g)for p in _S]
def Q1(i):
 m=0
 for p in _S:m|=(p[i]^_S[0][i])
 return m
VE,bE=Q1(0),_S[0][0];V2,bA=Q1(1),_S[0][1];_V1,b1=Q1(3),_S[0][3];V4,_B4=Q1(4),_S[0][4];VK,bK=Q1(8),_S[0][8];VA,bO=Q1(9),_S[0][9];V3,b3=Q1(10),_S[0][10];cC=_S[0][5];CM=tu(su(I(L,b)<<L for L in J(256))for b in R9);_P1=tu(65535<<(16*i)for i in R6);_BM=tu(su((1<<b)for b in J(256)if not((b//(1<<s))&1))for s in J(5));_F=tu(b for b in J(31)if not I(F7,b));fA={k:CM[i]for i,k in en((0,1,2,3,4,5,8,11))};f3={k:CM[i]for i,k in en((13,14,15,16))};cP={22:13,23:14,24:15,28:16,29:17};M55=iN("55"*32,16);M33=iN("33"*32,16);M0F=iN("0f"*32,16);eI={b:i for i,b in en(_F)};dP=None
def l(g,y,U=0):
 H0=[0]*(1<<y)
 def i(V,k,W,q,e,c,h,j,l):
  I0=I(EF,k)if I(F7,k)else 0;X=I0 if I(F7,k)else 1;Y,Z,ck,z,m,b,A,n,B,C=I(q,k),I(e,k),I(c,k),I(h,k),I(j,k),I(l,k),I(H[0],k),I(K[0],k),I(VM,k),I(VV,k);J0=sT()
  for a in V:
   K3,o=a>>7,a&127;c1,ka,c0,ct,cw=o&1,(o>>1)&1,(o>>2)&3,(o>>4)&3,(o>>6)&1
   for D in J(I0,X+1):
    L=D+Y+c1;E=L&1;M=Z+((m if A else D)^1)+ka;N=M&1;O=N+ck+((n&b)|(E&(n|b)))+c0;a0=O&1;P=z+((b&E)|(a0&(b|E)))+((D if m else N)^1)+ct;t0=P&1
    for hk in W:
     Q=t0+(hk^1)+cw;p=Q&1
     if B and p!=C:continue
     f=K3
     if k==5:f=(f&6)|p
     elif k==8:f=(f&5)|(p<<1)
     elif k==13:f=(f&3)|(p<<2)
     elif k in(20,23,24):
      r=0 if k==20 else(1 if k==23 else 2)
      if(p^((K3>>r)&1))!=(k==20):continue
      f&=~(1<<r)
     J0.add((f<<7)|(L>>1)|((M>>1)<<1)|((O>>1)<<2)|((P>>1)<<4)|((Q>>1)<<6))
  return J0
 for R,pc in en(_S):
  j,l,_,q,e,c,h=pc[:7];t={82}
  for k in J(g):
   t=i(t,k,(0,1),q,e,c,h,j,l)
   if not t:break
  if not t:continue
  d={}
  def F(a):
   if a in d:return d[a]
   s={a}
   for k in J(g+y,32):
    s=i(s,k,(0,1),q,e,c,h,j,l)
    if not s:d[a]=0;return 0
   d[a]=1;return 1
  u={frozenset(t):[0]}
  for w in J(y):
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
    for v in x:H0[v]|=ob
 return H0
def d4():
 global dP
 if dP is None:dP=(l(20,10,0),l(13,10,0),l(3,10,1),l(10,8,0))
 return dP
def f4(h):a,b,d,c=d4();return a[(h>>20)&1023]&b[(h>>13)&1023]&c[(h>>10)&255],d[(h>>3)&1023]
N=1044480
Z=lambda x:su(x[j]<<(32*j)for j in R9)
_kk=lambda Q:((K:=(Q[3]-S0(Q[0])-D(Q[0],Q[1],Q[2]))&U),(K-Q[3]-Q[7]-E(Q[4])-C(Q[4],Q[5],Q[6])-F[0])&U)
def lp(V):
 a,b,d,c=d4();E=[{}for _ in R4];Q=[[]for _ in R4]
 for i,x in en(a):
  y=[]
  for j in R4:
   z=(x>>(32*j))&U
   if z not in E[j]:E[j][z]=P(Q[j]);Q[j]+=[z]
   y+=[E[j][z]]
  k=AH+((i&-8)<<2);_wm(V.m,k,su(y[j]<<(8*j)for j in R4)<<((i&7)<<5))
 for j in R4:
  for i,z in en(Q[j]):k=DH[j]+((i&-8)<<2);_wm(V.m,k,z<<((i&7)<<5))
 for z,e,h,n in((b,AM,DM,215),(c,A0,DT,66)):
  E={};Q=[]
  for i,x in en(z):
   if x not in E:E[x]=P(Q);Q+=[x]
   k=e+(i&-32);_wm(V.m,k,E[x]<<((i&31)<<3))
  for i,x in en(Q):k=h+((i&-2)<<4);_wm(V.m,k,x<<((i&1)<<7))
 for i in J(0,1024,8):V.m[AL+(i<<2)]=Z(d[i:])
 for g,f in((0,0),(4,6),(8,3),(12,7),(22,10)):
  for w in R4:V.m[N+((g+w)<<5)]=Z([_S[(w*8+j)*4][f]for j in R9])
 V.m[N+512]=Z([_S[j*4][8]for j in R9]);V.m[N+544]=Z([_S[(j&3)*4][9]for j in R9])
 for w in R4:V.m[N+576+(w<<5)]=Z([D2[(w*8+j)*4][0]&U for j in R9])
def _l4(V,a):
 A,B,O,L,R,d,c=V.A,V.B,V.O,V.L,V.R,V.Br,V.Ld;e=B(R(c(A(AH,B(R(a,18),4064))),B(R(a,15),224)),U);f=lambda j,x:R(c(A(DH[j],B(L(x,2),4064))),B(L(x,5),224));b=O(O(O(B(f(0,B(e,255)),U),L(B(f(1,B(R(e,8),255)),U),32)),L(B(f(2,B(R(e,16),255)),U),64)),L(f(3,R(e,24)),96));x=B(R(c(A(AM,B(R(a,13),992))),B(R(a,10),248)),255);b=B(b,R(c(A(DM,B(L(x,4),4064))),B(L(x,7),128)));x=B(R(c(A(A0,B(R(a,10),224))),B(R(a,7),248)),255);b=B(B(b,R(c(A(DT,B(L(x,4),4064))),B(L(x,7),128))),M2)
 return(b,B(R(c(A(AL,B(R(a,1),4064))),B(L(a,2),224)),U))if d(b)else(0,0)
def X7(Q,a,d,e,g):
 f=(a+S0(K[1])+D(K[1],K[0],e)-K[2])&U;h=(H[1]-K[1]-E(H[0])-F[8]-g-C(H[0],d,a))&U;b=(h+S0(K[0])-K[1]+D(K[0],e,f))&U;c=(b+Q[3]-S0(Q[0])-D(Q[0],Q[1],Q[2]))&U;i=(f+Q[2]-S0(b)-D(b,Q[0],Q[1]))&U;j=(c-Q[3]-Q[7]-E(Q[4])-C(Q[4],Q[5],Q[6])-F[0])&U;k=(i-Q[2]-Q[6]-E(c)-C(c,Q[4],Q[5])-F[1])&U;return(((H[2]-K[2]-E(H[1])-C(H[1],H[0],d)-F[9]-a)&U)+s0(k)+j)&U
def gk(c):c^=((c&1)<<19);return((c>>2)&15)|(I(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
W7=lambda c:((c>>2)&15)|(I(c,9)<<4)|(((c>>11)&8191)<<5)|(((c>>25)&31)<<18)
def W5(c):k=gk(c);k^=(k>>21)&3;return(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
C4=(K[7]-S0(K[10])-D(K[10],K[9],K[8]))&U;CK=(C4-(K[7]+H[3]+E(H[6])+C(H[6],H[5],H[4])+F[14]))&U;C6=(K[9]+H[5]+F[16])&U
def _a5(z,c):a=(z+C4)&U;b=(c+K[8]-S0(z)-D(z,K[10],K[9]))&U;return a,(z+CK)&U,b,(b-K[8]-H[4]-E(a)-C(a,H[6],H[5])-F[15])&U
def rk(V,x,a,b,c,s=0):q=V.O(x,V.L(x,32));return V.X(V.X(V.R(q,a),V.R(q,b)),V.R(x,c)if s else V.R(q,c))
def _rp(Q,d,k,e,f,h,l,m,n):
 i=(d+S0(K[1])+D(K[1],K[0],f)-K[2])&U;j=(H[1]-K[1]-E(H[0])-F[8]-h-C(H[0],e,d))&U;o=(j+S0(K[0])-K[1]+D(K[0],f,i))&U;p=(H[2]-K[2]-E(H[1])-C(H[1],H[0],e)-F[9]-d)&U;b=[Q[3],Q[2],Q[1],Q[0],o,i,f]+ls(K[:5]);c=[Q[7],Q[6],Q[5],Q[4],0,0,0,0,j,d,e,H[0]]
 for r in R4[::-1]:c[r+4]=(b[r+4]+b[r]-S0(b[r+3])-D(b[r+3],b[r+2],b[r+1]))&U
 g=[(c[r+4]-b[r]-c[r]-E(c[r+3])-C(c[r+3],c[r+2],c[r+1])-F[r])&U for r in J(7)];t,q,u,s=_a5(m,n);g+=[k,h,p,l,_J1,_J2,_J3,q,s];return tu(g),dM(g,T)
class _C:
 __slots__=("v",)
 def __init__(s,v):s.v=v
Y,G=_C(0),_C(g);_c1=lambda x,k:G if I(x,k)else Y;M7=lambda v:su(v<<(36*i)for i in J(7));l3=M7(U);G2=M7(1<<32);S7=M7(S0(1<<31));S8=M7(E(1<<31));nt=lambda V,x:(Y if x.v else G)if d(x)else V.N(x);aS=lambda V,a,b:(Y if a.v==0 else b)if d(a)else((Y if b.v==0 else a)if d(b)else V.B(a,b));ot=lambda V,a,b:(b if a.v==0 else G)if d(a)else((a if b.v==0 else G)if d(b)else V.O(a,b));xt=lambda V,a,b:(b if a.v==0 else nt(V,b))if d(a)else((a if b.v==0 else nt(V,a))if d(b)else V.X(a,b));h=lambda x:x.v if d(x)else x
def f1(V,q,n,h=1):
 a=[x for x in q if type(x)is not _C];o=su(1 for x in q if d(x)and x.v)+n
 if not a:return(G if o&1 else Y),(G if o>=2 else Y)
 if P(a)==1:x=a[0];return(Y if h>1 else(V.N(x)if o&1 else x)),(G if o==2 else(x if o==1 else Y))
 if P(a)==2:return(Y,(V.O(a[0],a[1])if o else V.B(a[0],a[1])))if h>1 else(aR(V,a[0],a[1],o)if h else((V.N(V.X(a[0],a[1]))if o else V.X(a[0],a[1])),Y))
 return(Y,V.X(a[0],V.B(V.X(a[0],a[1]),V.X(a[0],a[2]))))if h>1 else(q8(V,a[0],a[1],a[2])if h else(V.X(V.X(a[0],a[1]),a[2]),Y))
def cR(V,Z,h=1):
 b=[x for x in Z if not d(x)];o=su(1 for x in Z if d(x)and x.v);c=[G]*(o>>1)if h else[];ca,ba=c.append,b.append
 while P(b)>=3:
  s,a=f1(V,(b.pop(),b.pop(),b.pop()),0,h if not(b or(o&1))else 1)
  if h and not(d(a)and not a.v):ca(a)
  if h<=1 or b or(o&1):ba(s)
 if h>1:
  if b:
   _,a=f1(V,b,o&1,2)
   if not(d(a)and not a.v):ca(a)
  return Y,c
 s,a=f1(V,b,o&1,h)
 if h and not(d(a)and not a.v):ca(a)
 return s,c
def X9(V,W,g=32):
 W=ls(W);z=lambda x:d(x)and not x.v
 for s in J(5):
  h=1<<s;c=_BM[s]
  for q in J(0,32,2*h):
   for k in J(h):
    i,j=q+k,q+k+h;a,b=W[i],W[j];e,f=z(a),z(b)
    if e and f:continue
    if s==4 and 16<g<20 and i>=2:W[i]=V.L(V.B(b,c),h)if e else(V.B(a,c)if f else V.X(a,V.L(V.B(V.X(V.R(a,h),b),c),h)));continue
    if e:t=V.B(b,c);W[i]=V.L(t,h);W[j]=V.X(b,t)
    elif f:W[j]=V.B(V.R(a,h),c);W[i]=V.B(a,c)
    else:t=V.B(V.X(V.R(a,h),b),c);W[i]=V.X(a,V.L(t,h));W[j]=V.X(b,t)
 return W
Wa=lambda V,a,b:V.B(V.A(a,b),l3);wS=lambda V,a,b:V.B(V.S(V.O(a,G2),b),l3);W=lambda V,x,n:V.O(V.B(V.R(x,n),M7((1<<(32-n))-1)),V.B(V.L(x,32-n),M7(((1<<n)-1)<<(32-n))));S_=lambda V,x:V.X(V.X(W(V,x,2),W(V,x,13)),W(V,x,22));S2=lambda V,x:V.X(V.X(W(V,x,6),W(V,x,11)),W(V,x,25));G0=lambda V,x:V.X(V.X(W(V,x,7),W(V,x,18)),V.B(V.R(x,3),M7((1<<29)-1)))
def Wp(V,a):v=V.O(a,V.L(a,36));v=V.O(v,V.L(v,72));return V.B(V.O(v,V.L(v,144)),l3)
X6=lambda V,v,k:V.S(0,V.B(V.R(v,k)if k else v,1))
def _vb(G1):
 V=wR_();A=[None]*8;s=[None]*16
 def m(b,g,P):
  o=b+(g<<10);(A if b==R else s)[g]=P
  for k in M:
   if type(P[k])is not _C:V.St(o+(k<<5),P[k])
 l=lambda b,g:[P[k]if d(P[k])else V.Ld(b+(g<<10)+(k<<5))for P in((A if b==R else s)[g],)for k in M]
 def n(H,K=0):
  B=[Y]*32;C=[]
  for k in M:B[k],C=cR(V,[c[k]for c in H]+([G]if I(K,k)else[])+C,k<31)
  return B
 t=[[V.rand256(su(w<<(32*j)for j,w in en(G1.aI(8))))for _ in M]for _ in R9]+[[Y]*32 for _ in R9]
 for i in R9:m(R,i,[_c1(IV[i],k) for k in M]);m(AW,i,t[i])
 for i in J(8,16):s[i]=t[i]
 g=[0,1,2,3,4,5,6,7]
 for r in J(R8):
  if r>=16:
   p,I0,q,J0=l(AW,(r-2)&15),l(AW,(r-7)&15),l(AW,(r-15)&15),l(AW,(r-16)&15);Z=lambda w,a,b,c,m:[xt(V,xt(V,w[(k+a)&31],w[(k+b)&31]),w[k+c])if k<m else xt(V,w[(k+a)&31],w[(k+b)&31])for k in M];u,v=Z(p,17,19,10,22),Z(q,7,18,3,29);y=n((u,I0,v,J0))
   if r<R8-2:m(AW,r&15,y)
  else:y=l(AW,r)
  e,f,j,h2=l(R,g[4]),l(R,g[5]),l(R,g[6]),l(R,g[7]);Y0=lambda w,a,b,c:[xt(V,xt(V,w[(k+a)&31],w[(k+b)&31]),w[(k+c)&31])for k in M];D=n((h2,Y0(e,6,11,25),[xt(V,j[k],aS(V,e[k],xt(V,f[k],j[k])))for k in M],y),F[r]);a,E,c,d0=l(R,g[0]),l(R,g[1]),l(R,g[2]),l(R,g[3]);m(R,g[7],n((D,Y0(a,2,13,22),[ot(V,aS(V,a[k],E[k]),aS(V,c[k],xt(V,a[k],E[k])))for k in M])));m(R,g[3],n((d0,D)));g=[g[7]]+g[:7]
 L=[X9(V,[h(x)for x in n((l(R,g[i]),),IV[i])],32)for i in R9];F0=0
 for z in J(256):
  M0,_,_,_=Sh(IV,tu(su(I(t[N][k],z)<<k for k in M)for N in R9)+(0,)*8,R8);O,Q=z&31,z>>5
  for i in R9:F0+=(((L[i][O]>>(32*Q))&U)!=M0[i])
 return F0,V.o
def _z2(v,a):
 o=[]
 for h,b in((v.B(a,255),0),(v.R(a,8),8)):
  if v.Br(h):
   for n,d in((v.B(h,15),b),(v.R(h,4),b+4)):
    if v.Br(n):o+=[d,d+1,d+2,d+3]if not v.Br(v.X(n,15))else[d+p for p in R4 if v.Br(v.B(n,1<<p))]
 return o
def _z1(v,m):
 o=[]
 for q in R4:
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
 def __getattr__(Z,n):return(lambda a,b=Y:Z._g(n,a,b))if n in"XBOSNR"else getattr(Z.v,n)
 def _g(Z,n,a,b):
  da,db=[type(z)is _D or not(Z.t or hasattr(z,"v"))for z in(a,b)];x,y=[getattr(z,"v",z)for z in(a,b)];r=x^g if n=="N"else x^y if n=="X"else x&y if n=="B"else x|y if n=="O"else x-y&g if n=="S"else x>>y
  if not da|db:return Y if r==0 else G if r==g else r
  if da!=db and n in"XBOS":
   c,d=(y,a)if da else(x,b);i=g*(n=="B")
   if c==i and n!="S":return d
   if c==g-i and n in"BO":return Y if n=="B"else G
   if c%g and c not in Z.W:Z.W|={c};Z.v.o+=2
  Z.v.o+=1;return _D(r)
def aR(f,x,y,c):
 if d(y):x,y=y,x
 if d(x):
  s=(x.v>0)+c
  if d(y):t=s+(y.v>0);return(G if t&1 else Y),(G if t>1 else Y)
  return(y,Y)if s==0 else((f.N(y),y)if s==1 else(y,G))
 return(f.X(x,y),f.B(x,y))if c==0 else(f.N(f.X(x,y)),f.O(x,y))
def q8(f,x,y,z):
 for a,b,c in((x,y,z),(y,x,z),(z,x,y)):
  if d(a):return aR(f,b,c,a.v>0)
 t=f.X(x,y);return f.X(t,z),f.X(x,f.B(t,f.X(x,z)))
qu=lambda f,u,c1,cc:aR(f,c1,cc,u>0)if u in(0,g)else q8(f,u,c1,cc);qd=lambda f,a,b,c:aR(f,(c if a.v==0 else G)if d(a)else((a if c.v==0 else G)if d(c)else f.O(a,c)),b,0)
def so(f,a,b,c):
 h=[x for x in(a,b,c)if not d(x)];o=su(1 for x in(a,b,c)if d(x)and x.v)&1
 if not h:return G if o else Y
 if P(h)==1:return f.N(h[0])if o else h[0]
 t=f.X(h[0],h[1])if P(h)==2 else f.X(f.X(h[0],h[1]),h[2]);return f.N(t)if o else t
def Ac(f,e,y,a,g,b,k):
 if k==29:return so(f,so(f,e,y,G if a else Y),g,Y),Y,Y
 i,c=aR(f,e,y,a);h,d=aR(f,i,g,0)
 return(h,so(f,c,b,d),Y)if k==28 else(h,*(qd(f,c,b,d)if a==0 else qu(f,c,b,d)))
def _bs(V,A,m,c,B,C,D,E,F,G1,H0,k,g0,b,Z,J,d=None,r=None,n=None):
 f=fV(V,k<7);k or f.T.clear();gx=lambda i,x:d[i]if d and k==13 else X6(f,x,k);s,P,L=I(H[0],k),I(K[0],k),I(cC,k);t,M,_,N,u=Z[:5];h=r[k]if r else 0
 if not I(_V1,k):i=I(b1,k);v,w=aR(f,m,G if b else Y,i)if b in(0,1)else aR(f,g0,m,i)
 else:x=h[0]if h else gx(0,N);v,w=aR(f,x,m,b)if b in(0,1)else q8(f,g0,x,m)
 o,e=I(V4,k),I(VE,k);a=h[1]if h else Y
 if s:
  if not o and not e:p,q=aR(f,c,G if I(bE,k)==0 else Y,I(_B4,k))
  else:j=(n[k]if n else X6(f,u,k))if o else Y;a=(h[1]if h else gx(1,t))if e else Y;y=f.N(a)if e else Y;p,q=aR(f,y,c,I(_B4,k))if not o else(aR(f,j,c,I(bE,k)^1)if not e else q8(f,j,y,c))
 elif not o:i=I(_B4,k);p,q=aR(f,c,Y if b else G,i)if b in(0,1)else aR(f,(g0^g),c,i)
 else:j=n[k]if n else X6(f,u,k);p,q=aR(f,j,c,b^1)if b in(0,1)else q8(f,j,(g0^g),c)
 z=I(V2,k);O=h[2]if h else( gx(2,M)if z else Y)
 if h:l=h[3]
 else:a=gx(1,t)if(e and not s)else a;l=_c1(J,k);f.v.o+=2
 return _bl(f,A,v,w,p,q,b,z,O,e,a,P,L,B,C,D,E,F,G1,H0,k,l,g0)
def _bl(f,B,d0,G1,h,H,p,r,i,Z,e,q,J,K,L,s,t,u,v,w,k,b,C=None,D=None,j=None):
 if j is not None:l,m,n=j;x=None
 else:x=(f.O(i,d0)if q else f.B(i,d0))if r else None;l,m,n=Ac(f,h,x if r else((G if q else Y)if q==I(bA,k)else d0),J,K,L,k)
 E=(f.O(d0,l)if I(bA,k)else f.B(d0,l))if not r else(f.X(x,f.B(l,f.X(i,d0)))if not q else f.X(i,f.B(f.X(i,d0),f.X(i,l))));o=((G if p==0 else(Y if p==1 else(C^g)))if I(bE,k)else(D if D is not None else f.N(h)))if not Z else f.N(f.B(f.N(e),h)if p==0 else(f.O(e,h)if p==1 else f.X(h,f.B(e,f.X(C,h)))))
 if k==29:a=so(f,so(f,E,o,b),s,Y);return f.B(B,a if I(VV,k)else f.N(a)),Y,Y,Y,Y,Y,Y,u,v,w
 F,y=q8(f,E,o,b);a,g0=aR(f,F,s,0)if(I(VM,k)or k in(5,8,13,20,23,24))else(Y,aS(f,F,s));z,A=(so(f,y,t,g0),Y)if k==28 else(qd(f,y,t,g0)if(d(b)and b.v==0)else qu(f,y,t,g0));c=B
 if I(VM,k):c=f.B(c,a if I(VV,k)else f.N(a))
 if k==20:c=f.B(c,f.X(a,u))
 if k==23:c=f.B(c,f.N(f.X(a,v)))
 if k==24:c=f.B(c,f.N(f.X(a,w)))
 return c,G1,H,m,n,z,A,(a if k==5 else u),(a if k==8 else v),(a if k==13 else w)
def _bp(V,E,b,a,z,A,F,G1,H0,Z,J,k,S,T,Y0=None,K3=None,t=None):
 f=fV(V);B,u,C=I(H[0],k),I(K[0],k),I(cC,k);U,W,_,X,L=S[:5];h=K3[k]if K3 else 0
 if not I(_V1,k):
  m=I(b1,k)
  if d(b):v,i=aR(f,b,Y,m);w,j=aR(f,b,G,m)
  else:q=f.N(b);v,i,w,j=(b,Y,q,b)if m==0 else(q,b,b,G)
 else:
  r=h[0]if h else X6(f,X,k)
  if d(b):v,i=aR(f,r,b,0);w,j=aR(f,r,b,1)
  else:M=f.X(r,b);v,i,w,j=M,f.B(r,b),f.N(M),f.O(r,b)
 x,n=I(V4,k),I(VE,k);o=h[1]if h else(X6(f,U,k)if n else Y)
 if B:
  if not x and not n:D,N=aR(f,a,G if I(bE,k)==0 else Y,I(_B4,k))
  else:l=(t[k]if t else X6(f,L,k))if x else Y;O=f.N(o)if n else Y;D,N=aR(f,O,a,I(_B4,k))if not x else(aR(f,l,a,I(bE,k)^1)if not n else q8(f,l,O,a))
  c=d0=D;e=g=N
 elif not x:
  m=I(_B4,k)
  if d(a):c,e=aR(f,a,G,m);d0,g=aR(f,a,Y,m)
  else:q=f.N(a);c,e,d0,g=(q,a,a,Y)if m==0 else(a,G,q,a)
 else:
  l=t[k]if t else X6(f,L,k)
  if d(a):c,e=aR(f,l,a,1);d0,g=aR(f,l,a,0)
  else:P=f.X(l,a);c,e,d0,g=f.N(P),f.O(l,a),P,f.B(l,a)
 y=I(V2,k);Q=h[2]if h else(X6(f,W,k)if y else Y)
 if h:p=h[3]
 else:p=_c1(T,k);f.v.o+=2
 R=f.N(D)if(not n and not I(bE,k)and B)else None;s=Ac(f,c,G if u else Y,C,z,A,k)if(B and not y and u==I(bA,k))else None
 return _bl(f,E,v,i,c,e,0,y,Q,n,o,u,C,z,A,F,G1,H0,Z,J,k,p,None,R,s),_bl(f,E,w,j,d0,g,1,y,Q,n,o,u,C,z,A,F,G1,H0,Z,J,k,p,None,R,s)
def W4(v,h):
 W=[0]*32
 for a,x in en(h):r,c=a&31,a>>5;W[r]=v.O(W[r],x)if c else x
 P=X9(v,W,18);o=[g if I(EF,b)else 0 for b in M]
 for j,b in en(_F):p=P[j];o[b]=p.v if d(p)else p
 o[31]=0;return o
def _x9(v,P):
 P=[h(x)for x in P];K=[P[2],P[3],P[4],P[5],P[9],P[11],P[12],P[13],P[14],P[15],P[16],P[17],P[18],v.X(P[19],P[0]),P[20],P[21],P[22],P[23],P[25],P[26],P[27],P[28],P[29]];K[0]=v.X(K[0],K[21]);K[1]=v.X(K[1],K[22]);return X9(v,[K[21],K[22],Y,Y,Y]+K[8:21]+K[:8]+[Y]*6,26)
D0=(1,6,7,8,10);P7=(1,6,7,8,10,24)
def W3(v,Qs,pa,P5,j,pb=0):
 Ld,St,B,R,K=v.Ld,v.St,v.B,v.R,v.Br
 def g(o,x):
  if not d(x):St(AC+(o<<5),x)
  return x
 t=lambda o,x:x if d(x)else Ld(AC+(o<<5));u=lambda x,mk,bs:[(G if K(B(R(x,i)if i else x,1))else Y)if I(mk,i)else(_c1(bs,i))for i in M];x3=lambda A,i,a,b,c:xt(v,xt(v,A[(i+a)&31],A[(i+b)&31]),A[(i+c)&31]);K0s,Kws,q1s,q4s,Q4s,kcs=Qs;et=[P5[b]if b in _F else(_c1(EF,b))for b in M];qa1,qa3,qka,qks=u(pa[3],_V1,b1),u(pa[10],V3,b3),u(pa[8],VK,bK),u(pa[9],VA,bO);at=[Y]*32;Pa=[Y]*32;Pe=[Y]*32;ne=[Y]*32;cat=l=Y;m=[];plk=plc=None;k=K0s
 for i in M:
  h=iN(i<31);eti=et[i];d0,cat=f1(v,(eti,qa1[i],cat),0,h);at[i]=g(19+i,d0);w=nt(v,eti);ne[i]=g(eI[i],w)if(i in eI and(pb or i<30))else w;n5i=Y if I(H[0],i)else w;mai=aS(v,qa3[i],d0)
  if i==17 and pb:plk=ls(m);plc=l
  e,m=cR(v,[qka[i],n5i,mai,qks[i]]+m,h);Pa[i]=g(51+i,e)if i<30 else e;M0=K(B(k,1))
  if i<31:k=R(k,1)
  N,l=f1(v,(e,G if M0 else Y,l),0,h);Pe[i]=g(83+i,N)
 def wf(Pr,Pt):
  sA=[Y]*32;y=[Y]*32;L=[];n=[];O,Q=q1s,Kws
  for i in M:
   h=iN(i<31);z=nt(v,x3(Pr,i,2,13,22));p0b,k1b=K(B(O,1)),K(B(Q,1))
   if i<31:O=R(O,1);Q=R(Q,1)
   G1=nt(v,Pr[i])if p0b else Y;H0=G if k1b else Y;d0=t(19+i,at[i])
   if not j or i<9:
    si,L=cR(v,[d0,z,G1,H0]+L,h);sA[i]=si if(not j and i<24)else g(147+i,si);y[i]=sA[i]
    if j and i==8:n=ls(L)
   elif i in(9,18,29,31):S,L=cR(v,[d0,z,G1,H0]+L,h);T,n=cR(v,[nt(v,d0)if i==31 else d0,nt(v,z)if i!=31 else z,Pr[31]if(i==31 and p0b)else G1,H0]+n,h);sA[i]=g(147+i,S);y[i]=g(109+i,T)
   else:ssh,ksh=cR(v,[d0,z,G1,H0],1);S,L=cR(v,[ssh]+L,1);L+=ksh;T,n=cR(v,[ssh]+n,1);n+=ksh;sA[i]=g(147+i,S);y[i]=g(109+i,T)
  del Pr;p=[t(83+i,Pt[i])for i in M];q=[Y]*32;I0=[Y]*32;f=[];r=[];U=q4s
  for i in M:
   h=iN(i<31);C=nt(v,x3(p,i,6,11,25));p4b=K(B(U,1))
   if i<31:U=R(U,1)
   if p4b:V=K(B(R(Q4s,i)if i else Q4s,1));D=nt(v,p[i])if V else p[i]
   else:V=0;D=Y
   E=sA[i]if(not j and i<24)else t(147+i,sA[i])
   if not j or i<6:
    W,f=cR(v,[E,C,D]+f,h);q[i]=W if(not j and i<24)else(W if(j and i<6)else g((147 if j else 115)+i,W));I0[i]=q[i]
    if j and i==5:r=ls(f)
   elif i in(6,20,25,31):X=E if i<9 else t(109+i,y[i]);F,f=cR(v,[E,C,D]+f,h);Y0,r=cR(v,[X,nt(v,C)if i!=31 else C,(p[31]if V else nt(v,p[31]))if(i==31 and p4b)else D]+r,h);q[i]=F if i<20 else g(147+i,F);I0[i]=g(109+i,Y0)
   else:X=E if i<9 else t(109+i,y[i]);sb,cb=f1(v,(C,D,Y),0,1);cb_=[]if(d(cb)and not cb.v)else[cb];F,f=cR(v,[E,sb]+f,1);f+=cb_;Y0,r=cR(v,[X,sb]+r,1);r+=cb_;q[i]=F if i<20 else g(147+i,F);I0[i]=g(109+i,Y0)
  del p
  def fb(pt,bo_,lr):
   pw=[pt[i]if((not j and i<24)or(j and(i<6 or(not lr and i<20))))else t(bo_+i,pt[i])for i in M];P=[Y]*30;kp=[];Z=kcs;J0={}
   for i in R0:
    h=iN(i<29);psi=x3(pw,i,7,18,3)if i<29 else xt(v,pw[(i+7)&31],pw[(i+18)&31]);kcb=K(B(Z,1))
    if not j and i in(13,24,28):J0[i]=psi
    if i<29:Z=R(Z,1)
    P[i],kp=cR(v,[t(51+i,Pa[i]),t(eI[i],ne[i])if i in eI else ne[i],psi,G if kcb else Y]+kp,2 if i in(P7 if j else D0)else h)
   del pw
   if j:return _x9(v,P)
   s=ls(P[:13])+[Y]*17;s[13]=nt(v,P[13]);c=P[13]
   for i in J(14,30):s[i],c=f1(v,(P[i],J0[13],c),0,i<29)
   c2=s[24];s[24]=Y
   for i in J(25,30):s[i],c2=f1(v,(s[i],J0[24],c2),0,i<29)
   c3=s[28];s[28]=nt(v,s[28]);s[29],_=f1(v,(s[29],J0[28],c3),0,0);return _x9(v,P),_x9(v,s)
  return(fb(q,147,0),fb(I0,109,1))if j else fb(q,115,0)
 a0,a1=wf(ls(Pa),Pe)
 if not pb:return a0,a1
 qkb=u(pb[8],VK,bK);m=ls(plk);l=plc;Pb=[t(51+i,Pa[i])for i in J(17)]+[Y]*15;k=R(K0s,17)
 for i in J(17,32):
  h=iN(i<31);w=t(eI[i],ne[i])if i in eI else ne[i];e,m=cR(v,[qkb[i],Y if I(H[0],i)else w,aS(v,qa3[i],t(19+i,at[i])),qks[i]]+m,h);Pa[i]=g(51+i,e)if i<30 else e;Pb[i]=e;M0=K(B(k,1))
  if i<31:k=R(k,1)
  N,l=f1(v,(e,G if M0 else Y,l),0,h);Pe[i]=g(83+i,N)
 return(a0,a1)+wf(Pb,Pe)
N7,B0,_M3,W1,W2,B1,B2,B3=map(M7,((~H[0])&U,1,3,1023<<5,7<<15,15<<18,1<<22,7<<23));P6=tu((1<<(16*k))-1 for k in J(17));B9=tu(b<<9 for b in R6);BS=tu(tu(b<<(9+32*s)for b in R6)for s in R9);MF=M7(EF);_R0,_R1,_R2,_R3,_R4,MB,MS=map(M7,(63,64,63<<7,7<<13,3<<16,1<<31,285220864))
def _sp(v,Q,T,U0,V,W,Y,d,w,H,x):
 A,S,B,O,X,L,R=_op(v);N=v.N;I=lambda c:(lambda t,r:X(O(r,O(O(B(R(t,9),W1),B(R(t,10),W2)),O(O(B(L(t,16),B1),B(L(t,13),B2)),B(L(t,12),B3)))),L(r,18)))(*[(t:=X(c,L(B(c,B0),19))),B(R(t,28),_M3)]);Z,ka,a3=Wp(v,d[3]),Wp(v,d[9]),Wp(v,d[10]);k0,J0,K=Wp(v,T),Wp(v,B(S(V,B(Q[0],Q[1])),U)),Wp(v,B(A(d[7],U0),U));f,h,y=Wp(v,W),Wp(v,Y),Wp(v,Q[5]);M=(Wp(v,d[8]),)+((Wp(v,w[8]),)if w else());a=[[]for _ in M]
 if x:z,C=B(MB,f),B(MB,h)
 for i in J(0,P(H),7):
  u=H[i:i+7];p=u[0]
  for l in J(1,P(u)):p=O(p,L(u[l],36*l))
  e=O(O(O(O(B(p,_R0),L(B(p,_R1),2)),L(B(p,_R2),4)),L(B(p,_R3),9)),O(L(B(p,_R4),12),MF));D=Wa(v,e,Z);ne=B(N(e),N7);ma=A(ka,B(a3,D));wt=A(D,J0)
  if x:e1=O(e,MB);E=A(X(D,MB),J0)
  for k4,o in zip(M,a):
   j=Wa(v,A(k4,ne),ma);P1=Wa(v,j,k0);k,m,n,q=S_(v,j),B(j,f),S2(v,P1),X(y,B(P1,h));g=G0(v,wS(v,wt,Wa(v,A(k,m),A(n,q))));s=Wa(v,wS(v,A(K,j),e),g);F=Wa(v,wS(v,A(K,X(j,MB)),e1),G0(v,wS(v,E,Wa(v,A(X(k,S7),X(m,z)),A(X(n,S8),X(q,C))))))if x else wS(v,A(s,MS),L(B(g,MS),1));G,b=I(s),I(F)
   for l in J(P(u)):o+=[R(G,216)if l==6 else(B(R(G,36*l),K6)if l else B(G,K6)),R(b,216)if l==6 else(B(R(b,36*l),K6)if l else B(b,K6))]
 return a if w else a[0]
def X8(B,C):
 w,D,_,m,n,o,p=C[:7];x=[];q=[(0,0,0,1,0,1,1,0)]
 while q:
  k,y,r,E,s,t,u,c=q.pop()
  if k==32:
   if(((c>>20)^(c>>5))&1)==1 and(((c>>23)^(c>>8))&1)==0 and(((c>>24)^(c>>13))&1)==0:x.append((y,c))
   continue
  z=I(EF,k)if I(F7,k)else 0;F=z if I(F7,k)else 1
  for a in J(z,F+1):
   e=a+I(m,k)+r;d=e&1;f=I(n,k)+((I(w,k)if I(H[0],k)else a)^1)+E;g=f&1;h,b=I(K[0],k),I(D,k);i=g+I(o,k)+((h&b)|(d&(h|b)))+s;v=i&1;A=I(p,k)+((b&d)|(v&(b|d)))+((a if I(w,k)else g)^1)+t;j=(A&1)+(I(B,k)^1)+u;l=j&1
   if I(VM,k)and l!=I(VV,k):continue
   q.append((k+1,y|(a<<k),e>>1,f>>1,i>>1,A>>1,j>>1,c|(l<<k)))
 return x
def _up(v,e,f,g,a):
 for r in J(mn(32,a)):
  b=[W[r]for W in g]
  for c in R9:
   d=(c<<5)+r
   if d>=a:break
   v.o+=1
   for h,k in zip(f,b):e((h,k if c==7 else v.B(k,K6)))
   if d+32<a:b=[v.R(k,32)for k in b]
def _h4(Q,v=0,cp=1,chk=0):
 if not v:v=wR_();lp(v)
 A,S,B,O,X_,N,L,R,d=v.A,v.S,v.B,v.O,v.X,v.N,v.L,v.R,v.Br;fv=fV(v);h0=Q[0];o0=v.o;mw,um=_l4(v,h0)
 if not mw or not d(um):return[],v.o-o0,0,0,0
 Kq=0;ak=[];X=[];cd=0;ap,xp=ak.append,X.append
 def _kq():
  nonlocal Kq
  if not Kq:v.o+=45;M0,V=_kk(Q);P1,W=Q[0]^Q[1],Q[4]^Q[5];Kq=(M0,V,(-Q[6]-F[1])&U,P1,W,(-Q[6]-F[1]-(Q[0]&Q[1])+(~P1&U)+((~Q[4]&~Q[5])&U)+4)&U)
  return Kq
 for u in M:
  if not I(um,u):continue
  Y0=(mw>>(u*4))&15
  if not Y0:continue
  if cp and v.o-o0>=500000:xp(1);break
  hi,uo,uh,ue,ua,ut,u1=_p1(v,u);E=(ue,ua,0,u1,_B4,cC,ut);H=_D(S(ut,h0));pz=0;c=(g,Y,G,Y,Y,G,Y,Y,Y,Y)
  for k in J(12):
   ek,q=(fA[k],2)if k in fA else(_c1(EF,k),I(EF,k));c=_bs(v,*c,k,ek,q,E,H)
   if k>5 and not d(h(c[0])):break
  if not h(c[0]):continue
  r0,r1=_bp(v,*c,12,E,H);aE=[];I0=[0]*8;J0=[];F0=0;ae=aE.append
  for bv,rr in((0,r0),(256,r1)):
   au=h(rr[0])
   if not d(au):continue
   s8=[h(x)for x in rr[1:9]];nm=[];y=[];na=nm.append;ya=y.append
   for r in R9:
    Mr=B(s8[r],au)
    if d(Mr):(y if not d(X_(Mr,au))else nm).append(r)
   t=F0
   for ln in _z1(v,au):
    v.o+=2
    if nm:
     rm=_P1[F0];mk=L(1,ln);v.o+=1
     for r in nm:
      if d(B(s8[r],mk)):I0[r]=O(I0[r],rm)
    J0+=[O(ln,bv)if bv else ln];F0+=1
    if F0==16:
     if y:
      pf=S(g,P6[t])if t else g
      for r in y:I0[r]=O(I0[r],pf)if t else pf
     ae((g,I0,J0));I0=[0]*8;J0=[];F0=t=0
   if y and F0>t:
    pf=S(P6[F0],P6[t])if t else P6[F0]
    for r in y:I0[r]=O(I0[r],pf)if t else pf
  if F0:v.o+=2;ae(((1<<(F0<<4))-1,I0,J0))
  if not aE:continue
  s3=(X6(v,E[3],13),X6(v,E[0],13),X6(v,E[1],13));bo=[]
  for al,r8,j in aE:
   c=(al,*r8,Y)
   for k in J(13,17):c=_bs(v,*c,k,f3[k],2,E,H,s3)
   if d(h(c[0])):bo.append(c+(j,))
  if not bo:continue
  sv={k:(X6(v,E[3],k)if I(_V1,k)else Y,X6(v,E[0],k)if I(VE,k)else Y,X6(v,E[1],k)if I(V2,k)else Y,_c1(H,k))for k in R1};v.o+=26;sc={}
  def Z(l):
   if l not in sc:c4_=B(S(_B4,L(l,17)),U)if l else _B4;sc[l]={k:(X6(v,c4_,k)if I(V4,k)else Y)for k in R1}
   return sc[l]
  k17={}
  for wp in(0,1):
   if Y0&(5<<wp):o=E;sp=Z(wp);q=I(EF,17);k17[wp]=[_bs(v,*b[:10],17,G if q else Y,q,o,H,0,sv,sp)for b in bo]
  wk={}
  for l in R4:
   if not I(Y0,l):continue
   p=E;s4=Z(l);kl=k17[l&1];km={}
   for bi in J(P(bo)):
    c=kl[bi]
    if d(h(c[0])):
     for k in(18,19,20):
      q=I(EF,k);c=_bs(v,*c,k,G if q else Y,q,p,H,0,sv,s4)
      if not d(h(c[0])):break
    if h(c[0]):km[bi]=c
   if km:wk[l]=km
  def _cc():
   if cp:v.o+=6
   if P(ak)>=BM or(cp and v.o-o0>=500000):xp(1)
  def _pz(l):
   nonlocal pz
   if not pz:pz=_p1(v,u,ua,uo,uh)
   kw,ke,ka,oo=pz;return(0,0,0,u1,0,0,0,kw,B(S(ke,L(l,17)),U)if l else ke,ka,oo)
  def e(l,s2):
   M0,V,K2,P1,W,Kw=_kq();nh=P(s2);p=_pz(l)
   if nh<165:
    for ka in _sp(v,Q,M0,V,K2,P1,W,p,0,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi):ap((u*4+l,ka))
   else:_up(v,ap,(u*4+l,u*4+l),W3(v,(M0,Kw,P1,W,Q[4],A(A(p[7],V),1)),p,W4(v,s2),hi),nh)
   _cc()
  def _fp(f,m,s2):
   M0,V,K2,P1,W,Kw=_kq();nh=P(s2);pa,pb=_pz(f),_pz(m)
   if nh<(130 if hi==0 else 155):
    oa,ob=_sp(v,Q,M0,V,K2,P1,W,pa,pb,[R(x,(i>>5)<<5)if i>>5 else x for i,x in en(s2)],hi)
    for w,oo in((f,oa),(m,ob)):
     for ka in oo:ap((u*4+w,ka))
   else:_up(v,ap,(u*4+f,u*4+f,u*4+m,u*4+m),W3(v,(M0,Kw,P1,W,Q[4],A(A(pa[7],V),1)),pa,W4(v,s2),hi,pb),nh)
   _cc()
  def _ea(j,aF,G1,T,fn):
   aG=0;vh=[];va=vh.append
   for kk,pl in G1:
    v.o+=1;o=cP[kk]
    if pl==g:aG=O(aG,L(1,o))
    elif pl:va((o,pl))
   n2=P(j)
   for qi in J((n2+3)>>2):
    q64=B(R(aF,qi*64),M4)if qi else B(aF,M4)
    if not d(q64):continue
    for t in R4:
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
      U0=((P(T)&255)>>5)<<5
      if gq:
       p8=O(z,B9[b4])
       for o,g0 in gq:p8=O(p8,B(R(g0,b4),1<<o))
       if U0:p8=L(p8,U0)
      else:
       if U0 not in sbc:sbc[U0]=L(z,U0)if U0 else z
       p8=O(sbc[U0],BS[U0>>5][b4])
      v.o+=1;T.append(p8)
   v.o+=2
   while P(T)>=256 and not X:v.o+=2;fn(T[:256]);T[:]=T[256:]
  def n(wr,st0,j,T,fn):
   p=E;s4=Z(wr);q=I(EF,21);c=_bs(v,*st0,21,G if q else Y,q,p,H,0,sv,s4)
   if not d(h(c[0])):return
   sk=[(22,c,())];c31=[]
   while sk:
    k,c,G1=sk.pop()
    while k<30:
     v.o+=1
     if I(F7,k):
      q=I(EF,k);c=_bs(v,*c,k,G if q else Y,q,p,H,0,sv,s4)
      if not d(h(c[0])):break
      k+=1
     else:
      z0,z1=_bp(v,*c,k,p,H,0,sv,s4);a0,a1=h(z0[0]),h(z1[0]);o0_,o1_=d(a0),d(a1)
      if not o0_ and not o1_:c=(0,);break
      elif o0_ and not o1_:c=z0;G1+=(k,0),;k+=1
      elif o1_ and not o0_:c=z1;G1+=(k,g),;k+=1
      elif not d(B(a0,a1)):m1=a1;n1=N(m1);c=(O(a0,m1),)+tu(fv.O(fv.B(a,n1),fv.B(b,m1))for a,b in zip(z0[1:],z1[1:]));G1+=(k,m1),;k+=1
      else:v.o+=18;sk.append((k+1,z1,G1+((k,g),)));c=z0;G1+=(k,0),;k+=1
    if k==30 and h(c[0]):c31.append((h(c[0]),G1))
   for aF,G1 in c31:
    if X:break
    _ea(j,aF,G1,T,fn)
  for f,m in((0,3),(1,2)):
   ma,mb=wk.get(f),wk.get(m)
   if not ma and not mb:continue
   o=[];C=[];D=[]
   for bi in sr((sT(ma)if ma else sT())|(sT(mb)if mb else sT())):
    j=bo[bi][10];K=ma.get(bi)if ma else 0;h2=mb.get(bi)if mb else 0
    if K and not h2:n(f,K,j,C,lambda s:e(f,s))
    elif h2 and not K:n(m,h2,j,D,lambda s:e(m,s))
    else:
     aa,ab=h(K[0]),h(h2[0]);ac=B(aa,ab);oa=B(aa,N(ac));ob=B(ab,N(ac))
     if d(ac):
      if f==0 and d(B(O(X_(h(K[5]),h(h2[5])),X_(h(K[6]),h(h2[6]))),ac)):
       cd+=1;n(f,K,j,C,lambda s:e(f,s))
       if not X:n(m,h2,j,D,lambda s:e(m,s))
       continue
      n(f,(ac,)+K[1:],j,o,lambda s:_fp(f,m,s))
     if not X and d(oa):n(f,(oa,)+K[1:],j,C,lambda s:e(f,s))
     if not X and d(ob):n(m,(ob,)+h2[1:],j,D,lambda s:e(m,s))
    if X:break
   if o and not X:_fp(f,m,o)
   if C and not X:e(f,C)
   if D and not X:e(m,D)
   if X:break
  if X:break
 if cp:v.o+=1
 mm=iN(bool(chk and not X and sr(ak)!=sr([(ix,W5(X7(Q,e5,p[0],p[1],p[2])))for ix,p in en(_S)for e5,_ in X8(h0,p)])))
 return ak,v.o-o0,(1 if X else 0),mm,cd
def _vh():
 G=random.Random(hS);v=wR_();lp(v);b=c=e=0
 for f in J(48):
  Q,_,_,_=Sh(IV,[G.getrandbits(32)for _ in R6],R8);g,_,_,m,d=_h4(Q,v,1,iN(f<8));b+=mn(P(g),BM);c+=m;e+=d
  if f>=8:h=Q[0];i,j=f4(h);c+=iN(sr(g)!=sr([(a,W5(X7(Q,k,_S[a][0],_S[a][1],_S[a][2])))for a in J(128)if I(i,a)and I(j,a>>2)for k,_ in X8(h,_S[a])]))
 return c+e,b,rn(v.o/mX(1,b),3)
def _zh(v,t,w=256,b=0):
 if w<2:return[b]
 h=w//2;l=v.B(t,(1<<h)-1);u=v.R(t,h);return(_zh(v,l,h,b)if v.Br(l)else[])+(_zh(v,u,h,b+h)if v.Br(u)else[])
def rx(V,Q,a,c,d,h,i,j,k,l):
 A,S,B,O,X,L,_=_op(V);m=_S[d];n,o,_=D2[d];e=O(O(O(O(B(a,63),L(B(a,64),2)),L(B(a,63<<7),4)),L(B(a,7<<13),9)),O(L(B(a,3<<16),12),EF))
 if c:e=O(e,1<<31)
 f=A(e,m[3]);b=B(A(S(n,B(e,g^H[0])),B(f,o)),U);Z=B(A(b,h),U);p=B(S(A(f,i),A(A(rk(V,b,2,13,22),B(b,j)),A(rk(V,Z,6,11,25),X(Q[5],B(Z,k))))),U)
 return e,B(A(S(A(l,b),e),rk(V,p,7,18,3,1)),U)
_op=lambda V:(V.A,V.S,V.B,V.O,V.X,V.L,V.R)
def _p1(V,u,b=0,o=0,h=0):
 A,S,B,O,X,L,R=_op(V);g=lambda a:B(R(V.Ld(A(a,o)),h),U)
 if b:return g(N+384),B(R(V.Ld(N+512),h),U),B(R(V.Ld(N+544),h),U),X(K[0],b)
 o=L(R(u,3),5);h=L(B(u,7),5);e=g(N);return B(R(u,3),1),o,h,e,B(A(e,0xA8A77C11),U),g(N+128),g(N+256)
def _pr(V,d,b):
 A,S,B,O,X,L,R=_op(V);u=R(d,2);l=B(d,3);o=L(R(u,3),5);h=L(B(u,7),5);g=lambda a:B(R(V.Ld(A(a,o)),h),U);n=g(N+576)
 return g(N+256),B(A(g(N+384),b),U),B(S(n,L(l,17)),U)if V.Br(l)else n,g(N+704)
def _q0(V,Q):
 A,S,B,X=V.A,V.S,V.B,V.X;K=B(S(S(Q[3],rk(V,Q[0],2,13,22)),X(Q[1],B(X(Q[0],Q[1]),X(Q[1],Q[2])))),U);return K,B(S(S(S(S(S(K,Q[3]),Q[7]),rk(V,Q[4],6,11,25)),X(Q[6],B(Q[4],X(Q[5],Q[6])))),F[0]),U),B(S(S(S(0,Q[6]),F[1]),B(Q[0],Q[1])),U),X(Q[0],Q[1]),X(Q[4],Q[5])
M4L=lambda v:su(v<<(64*i)for i in R4)
def _xn(V,Z,K,H0,J,F,M,I,y,Q,G,w):
 A,S,B,O,X,L,R=_op(V);z=w==64;u=M4L(U)if z else l3;P=M4L(1<<32)if z else G2;d=lambda a,b:B(A(a,b),u);k=lambda a,b:B(S(O(a,P),b),u);j=n=C=0
 for i,(p,h,l)in en(G):
  j=O(j,L(p,w*i))if i else p;n=O(n,L(1,w*i+31))if h else n
  if l:C=O(C,L(l,w*i+17))
 y=k(y,C)if C else y;r=tu(map(M4L,(63,64,63<<7,7<<13,3<<16,EF,~H[0]&U)))if z else(_R0,_R1,_R2,_R3,_R4,MF,N7);e=O(O(O(O(O(B(j,r[0]),L(B(j,r[1]),2)),L(B(j,r[2]),4)),L(B(j,r[3]),9)),O(L(B(j,r[4]),12),r[5])),n);f=d(e,M);b=d(k(y,B(e,r[6])),B(f,Q));g=d(b,Z)
 if z:E=lambda x,a,b,c:(q:=O(x,L(x,32)),B(X(X(R(q,a),R(q,b)),R(q,c)if c!=3 else R(x,3)),u))[1];D=k(k(d(f,K),d(E(b,2,13,22),B(b,H0))),d(E(g,6,11,25),X(F,B(g,J))));return e,d(k(d(I,b),e),E(D,7,18,3))
 D=k(d(f,K),d(d(S_(V,b),B(b,H0)),d(S2(V,g),X(F,B(g,J)))));return e,d(k(d(I,b),e),G0(V,D))
def _vr(G):
 V=wR_();lp(V);A,S,B,O,X,L,R=_op(V);E,W,Y=V.Br,V.Ld,V.St;F0,H=PB//4,294912;o={}
 for i,u in en(G.aI(5000)):
  k=u&8388607;h=k&2097151;e=(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18)
  if h not in o:o[h]=(k>>21,i%16384,e)
 sh=sr(o);v=[0]*8192
 for h in sh:v[h>>8]|=1<<(h&255)
 for Z1,wv in en(v):
  if wv:V.m[Z1<<5]=wv
 c=252016;I0=c;J0=[0]*8192
 for Z1 in J(8192):w=v[Z1];J0[Z1]=I0+(w&M2).bit_count()+H//2;I0+=w.bit_count()
 for i in J(0,8192,8):V.m[F0+((i>>3)<<5)]=Z(J0[i:])
 for ix,h in en(sh):rem,gid,_=o[h];i2=ix+c;q=H+((i2>>4)<<5);_wm(V.m,q,((gid<<2)|rem)<<((i2&15)<<4))
 def pm(e):q=B(e,262112);w=W(q);p=R(e,18);K=L(1,p);return(q,w,p,K)if E(B(w,K))else None
 def pp(k0,k1,y,h1):
  ad0,w0,p0,m0=y;ad1,w1,p1,K=h1;M0=E(B(p0,128));N=E(B(p1,128));x=O(R(B(w0,S(m0,C2)),128)if M0 else B(w0,S(C2,m0)),B(w1,S(K,C2))if N else L(B(w1,S(C2,K)),128));x=S(x,B(R(x,1),M55));x=A(B(x,M33),B(R(x,2),M33));x=B(A(x,R(x,4)),M0F)
  for hn in(8,16,32,64):x=A(x,R(x,hn))
  P1=[]
  for q,e,hi,r in((ad0,k0,M0,B(x,255)),(ad1,k1,N,B(R(x,128),255))):bm=R(W(A(F0,B(R(q,3),32736))),B(q,224));ix=A(bm,r)if hi else S(bm,r);er=R(W(B(L(ix,1),1048544)),L(B(ix,15),4));P1.append(-1 if E(B(X(er,e),3))else B(er,65535))
  return P1
 D=0;ms=sT();T=sT();fs=sT();U0=ls(o.items())[:400]
 for i in J(0,400,2):
  (_,(_,s,k0)),(_,(_,t,k1))=U0[i],U0[i+1];z=V.o;y,h1=pm(k0),pm(k1)
  if not y or not h1:D+=2;continue
  r0,r1=pp(k0,k1,y,h1);T.add((V.o-z)/2.0);D+=((r0>>2)!=s)+((r1>>2)!=t)
 C=[]
 for u in G.aI(800):
  k=u&8388607;h=k&2097151;e=(k>>21)|(((k>>8)&8191)<<5)|((k&255)<<18);z=V.o;ht=pm(e)
  if ht is None:ms.add(V.o-z);D+=(h in o)
  elif h in o and o[h][0]!=(k>>21):
   C.append((e,ht))
   if P(C)==2:o1=V.o;r0,r1=pp(C[0][0],C[1][0],C[0][1],C[1][1]);fs.add(6.0+(V.o-o1)/2.0);D+=(r0!=-1)+(r1!=-1);C.clear()
 f=s=t=0
 while s<16 or t<16:
  Q,_,_,_=Sh(IV,G.aI(16),R8);y=Q[0];lm,um=f4(y)
  if not lm:continue
  K0,K1=_kk(Q);wk=(-Q[6]-F[1]-(Q[0]&Q[1]))&U;q1,q4=Q[0]^Q[1],Q[4]^Q[5]
  for pi,r in en(_S):
   if not(I(lm,pi)and I(um,pi>>2)):continue
   kc=(r[7]+K1)&U
   for e5,_ in X8(y,r):
    g=e5>>31
    if(g==0 and s>=16)or(g==1 and t>=16):continue
    p18=su(I(e5,b)<<j for j,b in en(_F));z=V.o;e_,c_=rx(V,Q,p18,g,pi,K0,wk,q1,q4,kc);f=mX(f,V.o-z);D+=(e_!=e5)+(c_!=X7(Q,e5,r[0],r[1],r[2]))
    if g:t+=1
    else:s+=1
    if s>=16 and t>=16:break
   if s>=16 and t>=16:break
 l=m=n=a=d=0;z=V.o
 for k in J(256):
  l=O(l,L(k,a));m=O(m,L(k+1,a));n=O(n,L(k<<4,a));a=A(a,32)
  if E(B(a,256)):Y(A(AX,d),l);Y(A(A5,d),m);Y(A(AT,d),n);d=A(d,32);l=m=n=a=0
 po=(V.o-z)/256.0;u=Z(wM);Y(AQ,Z(gH));Y(AQ+32,u);rQ=G.aI(8);z=V.o;rK,r1,rw,q1,q4=_q0(V,rQ);os_=V.o-z;u_=G.u32()&31;pm_,du_=_S[u_*4],D2[u_*4]
 for uu in M:_,uo,uh,ue,ua,ut,u1=_p1(V,uu);p_=_S[uu*4];D+=(ue!=p_[0])+(ua!=p_[1])+(ut!=p_[6])+(u1!=p_[3])+(_p1(V,uu,ua,uo,uh)!=(p_[7],p_[8],p_[9],p_[10]))
 z=V.o;_pr(V,u_*4+3,r1);op_=V.o-z
 for dd in J(128):p_=_S[dd];D+=(_pr(V,dd,r1)!=(p_[3],(p_[7]+r1)&U,D2[dd][0]&U,D2[dd][1]&U))
 rk_=(pm_[7]+r1)&U;rg_=[(G.u32()&262143,G.u32()&1,i%4)for i in J(7)];ag=lambda M0:map(M0,(rK,rw,q1,q4,rQ[5],pm_[3],rk_,du_[0]&U,du_[1]&U));z=V.o;e4,c4=_xn(V,*ag(M4L),rg_[:4],64);o4=V.o-z;z=V.o;e7,c7=_xn(V,*ag(M7),rg_,36);o7=V.o-z
 for l_,(p_,h_,ll)in en(rg_):
  e_,c_=rx(wR_(),rQ,p_,h_,u_*4+ll,rK,rw,q1,q4,rk_);D+=(B(R(e7,36*l_)if l_ else e7,U)!=e_)+(B(R(c7,36*l_)if l_ else c7,U)!=c_)
  if l_<4:D+=(B(R(e4,64*l_)if l_ else e4,U)!=e_)+(B(R(c4,64*l_)if l_ else c4,U)!=c_)
 assert(po,s,t,f,os_,op_,W(AQ+32))==(9.875,16,16,57,37,28,u)and o4<=96 and o7<=136
 return D,mX(ms),mX(fs,default=0.0),mX(T),o7
def _vc(G1,nb=0):
 CX,CM_,n2,q3,e3=K[10]^K[9],(K[8]-(K[10]&K[9]))&U,(-K[9])&U,K[10],H[6];d3,cb=(_Q[6]-e3)&U,su(1<<b for b in CB);ME=su(U<<(64*k)for k in R4);MO=ME<<32;M6=(1<<64)-1;QV=(7,8,9,10,11,18,20,21,29,30,31)
 def _sc(z,ba,vv,cx):
  e4,s4=(z+C4)&U,s1((z+CK)&U);u4=e4^E4;Rf=[]
  for mm in R6:
   if not I(vv,mm):continue
   Y0=ba|CF[mm];v5=(Y0+K[8]-S0(z)-D(z,q3,K[9]))&U;v6=(C6+E(v5)+C(v5,e4,e3)+s4+cx)&U;a6=(v6+n2+S0(Y0)+D(Y0,z,q3))&U;ep,u6=(v6+D6)&U,(a6+4)&U
   if((_Q[6]+E(ep)+C(ep,v5^512,u4)+S0(u6)+D(u6,(Y0+AF)&U,z)-e3-E(v6)-C(v6,v5,e4)-S0(a6)-D(a6,Y0,z))&U)==0:Rf.append(mm)
  return Rf
 def _run(hs):
  V=wR_();A,S,B,O,X,L,R=_op(V);N,Br,J0,St=V.N,V.Br,V.Ld,V.St;sl=[];o_=AB
  for n in(32,22,30,32,32,32,32,16,32,30,32,32,32,32,32,30,30,32):sl+=[o_];o_+=n*32
  g=lambda s,i:J0(sl[s]+(i<<5));p=lambda s,i,v:St(sl[s]+(i<<5),h(v));F=lambda x,c:N(x)if c else x;r0=lambda r,i:X(X(r[(i+2)&31],r[(i+13)&31]),r[(i+22)&31]);r1=lambda r,i:X(X(r[(i+6)&31],r[(i+11)&31]),r[(i+25)&31])
  for k,(z,ba,vm,cx,e5)in en(hs):a=799744+((k>>2)<<5);_wm(V.m,a,((k&7)|(((k&255)>>3)<<5)|(vm<<16)|(ba<<32))<<((k&3)<<6));a2=930816+(((k&255)>>3)<<5);_wm(V.m,a2,z<<((k&7)<<5));r,c=k>>3,k&7;_wm(V.m,AX+(r<<5),cx<<(32*c));_wm(V.m,A5+(r<<5),e5<<(32*c));_wm(V.m,AT+(r<<5),((k<<4)|((k&127)<<18)|((k&63)<<25))<<(32*c))
  for b_ in J(64):V.m[AQ+(b_<<6)]=Z(gH)
  t0=V.o
  for rl in R6:
   WV=0
   for h1 in(0,1):
    r_=rl|(h1<<4);mw=J0(AT+(r_<<5));AE=AO=0
    for c in R9:
     u4=mw if c==0 else R(mw,c<<5);pk=B(R(J0(A(799744,B(R(u4,1),131040))),B(L(u4,2),192)),M6);vm=B(R(pk,16),65535);U0=O(B(R(J0(A(930816,B(pk,32736))),L(B(pk,7),5)),U),B(pk,(U<<32)));s6=(c>>1)<<6
     if c&1:AO=O(AO,L(U0,s6))if c>1 else U0
     else:AE=O(AE,L(U0,s6))if c else U0
     vs_=(c<<5)+(h1<<4);WV=O(WV,L(vm,vs_))if vs_ else vm
    p(8,r_,O(B(AE,ME),L(B(AO,ME),32)));p(0,r_,O(B(R(AE,32),ME),B(AO,MO)))
   p(7,rl,WV)
  for s_ in(8,0):
   for i,w in en(X9(V,[g(s_,i)for i in M],32)):p(s_,i,w)
  for i,w in en(X9(V,[J0(AX+(r<<5))for r in M],32)):p(4,i,w)
  W=[g(7,i)for i in R6]
  for s in R4:
   d0=1<<s;nM=_BM[s]
   for q in J(0,16,2*d0):
    for k in J(d0):i,j=q+k,q+k+d0;a,b=W[i],W[j];t=B(X(R(a,d0),b),nM);W[i]=X(a,L(t,d0));W[j]=X(b,t)
  for i,w in en(W):p(7,i,w)
  del W;D3=[g(8,i)for i in M];ce=cc=cn=Y;c5c=[];cm2=(CM_+2)&U
  for i in M:
   Z1=iN(i<31);e4,ce=f1(V,(D3[i],ce),I(C4,i),Z1);ev=h(e4)
   if i>=2:p(2,i-2,ev)
   p(3,i,F(ev,I(e3,i)));p(10,i,F(D3[i],I(q3,i)));ti,cc=f1(V,(D3[i],cc),I(CK,i),Z1);p(11,i,ti);c5i,c5c=cR(V,[N(r0(D3,i)),N(D3[i])if I(CX,i)else G,_c1(cm2,i)]+c5c,Z1);p(13 if i<10 else 1,i if i<10 else i-10,c5i);nmi,cn=f1(V,(D3[i]if I(q3,i)else Y,cn),I(n2,i),Z1);p(12,i,nmi)
  for i in R2:p(16,i-2,D3[i]if i in CB else X(g(0,i),D3[i]))
  Z4={b:D3[b]for b in CB};del D3;Y4={b:g(10,b)for b in CB};Tr=[g(11,i)for i in M];kpc=[]
  for i in M:t_=X(Tr[(i+17)&31],Tr[(i+19)&31]);ki,kpc=cR(V,[X(t_,Tr[i+10])if i<22 else t_,g(4,i),_c1(C6,i)]+kpc,iN(i<31));p(4,i,ki)
  del Tr;a0=[g(0,i)for i in M];cnb=K3=Y
  for i in M:
   s0b=r0(a0,i);ni,cnb=f1(V,(g(12,i),Y if i in CB else B(a0[i],g(10,i)),cnb),0,i<31)
   if i not in QV:p(5,i,X(ni,s0b));p(6,i,B(ni,s0b))
   else:p(5,i,ni);p(6,i,s0b)
   if i<10:
    s,K3=f1(V,(a0[i],g(13,i),K3),0,1);sv=h(s);p(8,i,sv)
    if i>=2:p(9,i-2,X(sv,g(2,i-2)))
  K3=h(K3);del a0;hf=[[]for _ in J(256)]
  def _e5(lo,hi,bi,cc):
   for i in J(lo,hi):si,cc=f1(V,(G if(i==lo and bi)else g(0,i),g(1,i-10),cc),0,i<31);sv=h(si);p(8,i,sv);p(9,i-2,X(sv,g(2,i-2)))
   return h(cc)
  for b20 in(0,1):
   c=Y;dc=[G]
   for i in R7:Di=Z4[i]if i in CB else X(g(0,i),g(16,i-2));bi=G if(i==20 and b20)else(Y if i==31 else g(0,i));p5,c=f1(V,(bi,c),I(AF,i),i<31);pv=h(p5);p(17,i,X(pv,Di));d3i,dc=cR(V,[_c1(d3,i),B(pv,Di),nt(V,Y if i==31 else(Di if(i==20 and b20)else B(bi,Di)))]+dc,i<31);p(17,i-16,d3i)
   for b10 in(0,1):
    c11=_e5(10,11,b10,K3)
    for b11 in(0,1):
     c20=_e5(11,20,b11,c11)
     _e5(20,32,b20,c20);m0=b10|(b11<<1)|(b20<<2);cm0=CF[m0];sg=17;Er=[g(8,i)for i in M];s0c=S0(cm0);m=[];H0=[];e=[];f=[]
     for i in M:
      Z1=iN(i<31);y,x4i,a1=r1(Er,i),g(3,i),g(4,i);a3=F(B(Er[i],x4i),I(e3,i))
      if i<6:
       o,m=cR(V,[a1,y,a3]+m,1);p(10,i,o);M0,e=cR(V,[o,g(5,i)]+e,1);e.append(g(6,i));p(12,i,M0)
       if i==5:H0=ls(m);f=ls(e)
      else:
       if i in(6,20,25,31):o,m=cR(V,[a1,y,a3]+m,Z1);P1,H0=cR(V,[a1,F(y,i!=31),F(B(N(Er[31]),x4i),I(e3,31))if i==31 else a3]+H0,Z1)
       else:u,l=f1(V,(a1,y,a3),0,1);o,m=cR(V,[u]+m,1);m.append(l);P1,H0=cR(V,[u]+H0,1);H0.append(l)
       p(10,i,o);p(11,i,P1)
       if i not in QV:u,l=g(5,i),g(6,i);M0,e=cR(V,[o,u]+e,1);e.append(l);q61,f=cR(V,[P1,u]+f,1);f.append(l)
       else:
        nbi,s0i=g(5,i),F(g(6,i),I(s0c,i));y4i=Y4[i]if I(cm0,i)else Y
        if i in(9,18,29,31):M0,e=cR(V,[o,nbi,s0i,y4i]+e,Z1);q61,f=cR(V,[P1,nbi,F(s0i,i!=31),Y4[31]if i==31 else y4i]+f,Z1)
        else:u,l=f1(V,(nbi,s0i,y4i),0,1);hc_=[]if(d(l)and not l.v)else[l];M0,e=cR(V,[o,u]+e,1);e+=hc_;q61,f=cR(V,[P1,u]+f,1);f+=hc_
       p(12,i,M0);p(13,i,q61)
     del Er
     for a4,sE,sQ in((0,10,12),(1,11,13)):
      m_=m0|(a4<<3);vm_=g(7,m_);cm=CF[m_];E0=[g(10 if i<6 else sE,i)for i in M];e4c={};d5c={};lec={};cA=Y
      for i in M:
       y=r1(E0,i)
       if i>=2:
        a5,a7=g(2,i-2),F(g(9,i-2),i==31 and a4)
        if i<13:e4c[i]=a5;d5c[i]=a7
        li,cA=f1(V,(y,X(a5,B(E0[i],a7)),cA),0,i<31)
       else:li=y
       if i<4:lec[i]=li
       else:p(14,i,li)
      c=Y
      for i in R2:ei,c=f1(V,(E0[i],c),I(D6,i),i<31);E0[i]=h(ei)
      kB=[];rec={}
      for i in M:
       bs=[r1(E0,i),(_c1(d3,i))if i<16 else g(sg,i-16)]+kB
       if i>=2:a5=e4c[i]if i<13 else g(2,i-2);a7=d5c[i]if i<13 else F(g(9,i-2),i==31 and a4);bs.append(X(F(a5,I(E4,i)),B(E0[i],F(a7,I(E5,i)))))
       ri,kB=cR(V,bs,iN(i<31))
       if i<4:rec[i]=ri
       else:p(15,i-4,ri)
      del E0,e4c,d5c;Q=[g(12 if i<6 else sQ,i)for i in M];gxc={};T={};kC=[]
      for i in M:
       bs=[r0(Q,i),lec[i]if i<4 else g(14,i)]+kC
       if i>=2:
        gx=F(Z4[i],I(cm,i))if i in CB else g(16,i-2)
        if i<16 and i not in CB:gxc[i]=gx
        bs.append(B(Q[i],gx))
       li,kC=cR(V,bs,iN(i<31))
       if i<12:T[i]=li
       else:p(14,i,li)
      del lec;c=G
      for i in R2:qi,c=f1(V,(Q[i],c),0,i<31);Q[i]=h(qi)
      kD=[];bad=Y
      for i in M:
       bs=[r0(Q,i),rec[i]if i<4 else g(15,i-4)]+kD
       if i>=2:bs.append(B(Q[i],(F(Z4[i],I(cm,i))if i in CB else gxc[i])if i<16 else(N(g(sg,31))if(i==31 and a4)else g(sg,i))))
       ri,kD=cR(V,bs,iN(i<31));df=xt(V,T[i]if i<12 else g(14,i),ri);bad=df if i==0 else ot(V,bad,df)
      del Q,gxc,rec,T;hv=h(aS(V,nt(V,bad),vm_))
      if Br(hv):
       for ln in _zh(V,hv):hf[ln]+=[m_]
  return su(1 for k,h2 in en(hs)if sr(hf[((k&7)<<5)|(k>>3)])!=_sc(*h2[:4])),V.o-t0,su(P(x)for x in hf),V
 at,bt,vm14=tC;hs0=[(G1.u32(),G1.u32()&~cb,65535,G1.u32(),G1.u32())for _ in J(256)];m0,o0,h0,_=_run(hs0)
 if nb:return m0,o0,h0
 C3=ls(hs0);C3[0]=(at,bt,vm14,0xC2F3659D,G1.u32());bc,_=Q0(GP[0],GP[1]);gb=GP[1]&~cb;gv=(1<<su(I(GP[1],b)<<i for i,b in en(CB)))|1365
 for j,cx in en(ls(bc.keys())[:57]):C3[j+1]=(GP[0],gb,gv,cx,G1.u32())
 m1,o1,fc,I0=_run(C3);oH=I0.o;A,S,B,O,X,L,R=_op(I0);J0=I0.Ld;ln=1;ro=L(B(ln,31),5);sh=B(ln,224);cx=R(J0(A(AX,ro)),sh);e5h=B(R(J0(A(A5,ro)),sh),U);mt=R(J0(A(AT,ro)),sh);Qw=J0(A(AQ,L(B(R(mt,25),63),6)));pk=B(R(J0(A(799744,B(R(mt,1),131040))),B(L(mt,2),192)),M6);z,ba=B(R(J0(A(930816,B(pk,32736))),L(B(pk,7),5)),U),R(pk,32);Y0,aB=O(ba,CF[4]),B(A(z,C4),U);s02=rk(I0,O(z,L(Y0,64)),2,13,22);v5=B(S(S(A(Y0,CM_),s02),B(z,CX)),U);v6=B(A(A(A(C6,rk(I0,v5,6,11,25)),X(e3,B(v5,X(aB,e3)))),A(rk(I0,B(A(z,CK),U),17,19,10,1),cx)),U);a6=B(A(A(v6,n2),A(R(s02,64),X(z,B(X(Y0,z),X(z,q3))))),U);ho=I0.o-oH;k_=((ln&31)<<3)|(ln>>5);assert z==C3[k_][0]and ba==C3[k_][1]and(cx&U)==C3[k_][3]and e5h==C3[k_][4]and Qw==Z(gH)and fc>=58 and o1<=o0+32*fc and ho<=84;return m0+m1,o0,ho,o1
def _v8(G):
 V=wR_();A,S,B,O,X,L,R=_op(V);Br=V.Br;I=lambda x:rk(V,x,2,13,22);e=lambda x:rk(V,x,6,11,25);J0=lambda x:rk(V,B(x,U),7,18,3,1);K3=lambda x:rk(V,B(x,U),17,19,10,1);t=lambda x,y,z:X(z,B(x,X(y,z)));mj=lambda x,y,z:X(y,B(X(x,y),X(y,z)))
 def M(f,j,a,k,b,c,l,m,n):
  H0,N,q2,q3,q4,q5,q6=B(f,U),R(f,32),R(f,64),R(f,96),R(f,128),R(f,160),R(f,192);o=B(A(j,a[3]),U);p=B(A(S(P,B(j,g^H[0])),B(o,K1)),U);h=I(O(O(H0,L(m,64)),O(L(p,128),L(o,192))));p0=X(H0,N);T=B(A(p,S(S(q3,h),X(N,B(p0,X(N,q2))))),U);u=X(p,H0);D1=S(o,A(R(h,128),X(H0,B(u,p0))));e1=B(A(D1,q2),U);q=e(O(O(T,L(e1,64)),L(n,128)));w2=S(S(S(S(S(U0,R(h,192)),X(p,B(X(o,p),u))),q5),R(q,64)),t(e1,T,q4));v=A(S(S(S(A(J0(w2),D1),q6),q),t(T,q4,q5)),a[11]);w=A(A(R(q,128),X(c,B(n,DV))),v);z7=A(A(w,A(R(h,64),B(m,W))),CZ)
  if Br(B(X(mj(z7,m,b),mj(z7,A(m,4),Y)),U)):return False
  r=B(A(n,D6),U);u7=B(A(A(A(e(r),X(s,B(r,Z1))),v),CU),U);v7=B(A(w,CV),U);C3=e(O(u7,L(v7,64)));return not Br(B(S(A(A(CD,C3),t(u7,r,U5)),A(R(C3,64),t(v7,n,l))),U))
 k,b=0x678A36D0,0x5E28A3C8;B5=(b+AF)&U;a=_S[0];c=(k+K[7]-S0(K[10])-D(K[10],K[9],K[8]))&U;l=(b+K[8]-S0(k)-D(k,K[10],K[9]))&U;D3,E0=sT(),sT();mm=0;F1=K3(V.S(V.S(l,(K[8]+H[4]+F[15])&U),V.A(e(c),t(c,H[6],H[5]))));P,K1,U0=D2[0];DV=l^c;W=b^k;a2=b&k;s=c^E4;U5=l^512;Z1=U5^s;CD=(s-c)&g;Y=(b+AF)&g;F0=(H[6]+F[17])&U;KP=(_Q[6]+F[17])&U;CX=(F1-F[1])&g;CZ=(F0+CX+a2)&g;CV=(K[10]+F0+CX)&g;CU=(KP+_P[10]+CX)&g
 for _ in J(128):Q=G.aI(8);f=Z(Q);j=(G.u32()&(~F7&U))|EF;o=(j+a[3])&U;e4=(a[4]-C(H[0],a[0],j))&U;p=(e4+a[5]+D(K[0],a[1],o))&U;e3=(K[0]+Q[0]-S0(a[1])-D(a[1],o,p))&U;w7=(H[0]-K[0]-e3-E(a[0])-C(a[0],j,e4)-F[7])&U;m1,mp=_rp(Q,j,w7,a[0],a[1],a[2],a[11],k,b);_,_,aa,ea=Sh(Q,m1,R8);_,_,ab,eb=Sh(Q,mp,R8);m,n=aa[20],ea[20];o0=V.o;g0=M(f,j,a,k,b,c,l,m,n);d=V.o-o0;rm=(D(aa[21],m,b)==D(aa[21],(m+4)&U,B5));(E0 if rm else D3).add(d);mm+=g0!=(rm and(((c^E4)-c+E(eb[21])-E(ea[21])+C(eb[21],(n+D6)&U,l^512)-C(ea[21],n,l))&U)==0)
 return mm,mX(D3),mX(E0)
def _cl(x=0):
 Q=Dc;T=Q(1<<32);v=Q(cF);y=Q(2).ln();p=Q("2427.497")*Q("1.0574");i=Q(".015594");A=Q("2.68622e-11");B=Q("1.0002");q=(p/T)*i*A;d=(Q("2425.0")/T)*Q(".015460")*Q("2.61398e-11");r=Q("4587.9");E=Q(5000)/T*r;H=Q(".9998");e=(-Q(".61").ln()/((1-E)*H)).quantize(Q(".00001"),rounding=RC);f=e/q;M=Q(56500);j=Q(2)**Q(pD);k=Q("22.16");g=Q("246.6");G=Q(256)*g*H;F=Q(".028635");J=Q(".085747")+Q(8192)/Q(1<<21)-Q(8192)/Q(1<<23);I=F+Q(8192)/Q(1<<23);sr=Q(".006399")*(I/F);s=lambda h,m=M:h+(Q(6)+J*Q(32)+I*(Q("24.8")+Q("44.5")))+(I*(m/256)+sr*Q(116))+sr*Q("109.9719")+Q(".3782")+M*(-Q(".01").ln()/1500+G/Q(2)**61)/G;a=s(k);l=lambda o,N=f,w=B:(N*o*w/v+j).ln()/y;b=lambda o,N=f:rn(O(l(o,N)),5);t=lambda z:O(((z*Q(100000)).to_integral_value(rounding=RC))/Q(100000));n=(Q("2446.8465")/T)*Q(".015662")*Q("2.797874e-11")
 if x:return{"cs_m":O(M),"sens_fl":b(a+M/G),"sens_sb_x2":b(a,(-Q(".61").ln()/((1-2*E)*H)).quantize(Q(".00001"),rounding=RC)/q),"sens_hot_x2":b(a+k),"sens_h3_m1":b(a,f*2),"sens_zero":b(a,f*p/Q("1488")),"sens_rf1_nomix":b(a+J),"sens_s18_nomix":b(a+sr*Q("34.0281")),"sens_c7_tail":b(a,e/d),"sens_h15_lcb999":b(a,f*Q("1.0574")/Q("1.04373")),"sens_cold_cap":b(a+4*M/G),"sens_joint":b(a+k,f*Q(2)*Q("1.0574")/Q("1.04373"))}
 c=t(l(a));u=O(f)/O(g);C=2.0*u*((0.0002*O(g)*O(a))/1670000.0)**2;D=2.0*u*((0.0002*O(g))/BM)**2
 return{"peak_ram_bytes":PB,"memory_log2_bytes":20.0,"preprocessing_log2":O(pD),"ops_per_sol":O(a),"hot_np":O(k),"b_max":BM,"sb":O(r),"mu_req":O(e),"primary_time_log2":c,"primary_scalar_score":c,"base_ledger":t(l(Q("43.813714643281"),Q(".49702")/d,Q("1.0001"))),"sens_pt":b(s(Q("21.98")),e/n),"h_work_exp_log10":rn(math.log10(C),3),"h_yield_exp_log10":rn(math.log10(D),3),"p_succ_bonferroni_lb":rn(O(Q(1)-(-(e*(1-E)*H)).exp()),6)}
_w8k=lambda:all(((s0((w-4)&U)-s0(w))&U)==((ND-WD)&U)for w in _W8)
def _dc():
 if tu((H[r-7]-K[r-7]-H[r-11]-E(H[r-8])-C(H[r-8],H[r-9],H[r-10])-F[r])&U for r in(11,12,13))!=(_J1,_J2,_J3)or not _w8k():return 0
 k=((_Q[1]-H[1])-(_P[1]-K[1])-(E(_Q[0])-E(H[0]))+4)&U;e=[sT()for _ in J(33)];e[32]={0,1};f=lambda i,u:[(c,z,s>>1)for c in u for z in(0,1)for y in(I(S,i),)for s in((y if I(H[0],i)else z)+I(k,i)+c,)if(s&1)==(y if I(_Q[0],i)else z)and(s>>1)in e[i+1]]
 for i in M[::-1]:e[i]={c for c,_,_ in f(i,(0,1))}
 l=g=0;m={0}
 for i in M:o=[0,0];n=sT();[n.add(q)or o.__setitem__(z,1)for _,z,q in f(i,m)];l|=(not o[1])<<i;g|=(not o[0])<<i;m=n
 if(l|g)!=F7 or g!=EF:return 0
 for v in M:
  d,h,j=I(v,4),I(v,3),v&7;p=j+(h<<31)+(d<<13)
  if(((S+p)&U)-((X+p)&U))&U!=((S-X)&U)or((s0(x:=(_T1-j+(h<<31)-(d<<13))&U)-s0((x+DD)&U))&U)!=(T2 if d else T1):return 0
 for r in sM("v7der",1).u32s(32):
  w=(r&~VM&U)|VV
  for a,b,q in((20,5,1),(23,8,0),(24,13,0)):w^=((I(w,a)^I(w,b)^q)<<b)
  if((s0((w+WD)&U)-s0(w))&U)!=((-4)&U):return 0
 return 1
def _br(l,z=16,n=252416):
 r,s,A=K[9],K[10],H[6];a=[];t=[]
 for c,(d,f,V)in en(l):
  o,B,_,_=_a5(d,0);p,q,g=o^E4,s1(B),(S0(d)+D(d,s,r))&U;b={};u=[]
  for m in R6:
   if not I(V,m):continue
   e=f|CF[m];i=(e+K[8]-g)&U;v=(C6+E(i)+C(i,o,A)+q)&U;Z=(v-r+S0(e)+D(e,d,s))&U;u.append((e,(e+AF)&U,i,i^512,v,Z));D3,_=Q0(d,e)
   for G,F in D3.items():
    w=Q2(F,z)
    if w:k=gk(G);b[k]=b.get(k,0)+w
  t.append((d,o,p,u))
  for k,y in b.items():a.append((y,c,k))
 a.sort(key=lambda x:(-x[0],x[1],x[2]));j={}
 for y,c,k in a:
  if P(j)>=n:break
  h=(k^(k>>21))&2097151
  if h not in j:j[h]=(c<<2)|(k>>21)
 return j,t
def _rc(G,H0,s,h=R8,d=False):
 I,i,J,j=K[10],_P[10],H[6],_Q[6]
 for a in s:
  Q=a if d else Sh(IV,a,h)[0]
  for c in _S:
   for y,Z in X8(Q[0],c):
    t=X7(Q,y,c[0],c[1],c[2]);k=W5(t);e=G.get((((k>>5)&8191)<<8)|(k>>18))
    if e is None or(e&3)!=(k&3):continue
    u,z,l,L=H0[e>>2]
    for v,A,B,C3,M,N in L:
     q=(M+t)&U;r=(N+t)&U;f=(q+D6)&U;w=(r+4)&U;g=(J+E(q)+C(q,B,z)+F[17])&U;m=(j+E(f)+C(f,C3,l)+F[17])&U;n=(S0(r)+D(r,v,u))&U;o=(S0(w)+D(w,A,u))&U
     if((m+o-g-n)&U):continue
     b,p=_rp(Q,y,Z,c[0],c[1],c[2],c[11],u,v);x=(s1(b[15])+b[10]+s0(b[2])+b[1])&U;D3=(g+x+n)&U;E0=(I+g+x)&U;F0=(i+m+x)&U
     if D(D3,r,v)!=D(D3,w,A)or(((l-z)+E(F0)-E(E0)+C(F0,f,C3)-C(E0,q,B))&U):continue
     O,_,_,_=Sh(Q,b,h);P,_,_,_=Sh(Q,p,h)
     if O==P and b!=p and(ar(aJ(b),h,Q)==ar(aJ(p),h,Q)if d else vt(a,b,p,h)[0]):return(Q if d else a,b,p)
 return None
def _vs():
 k=_dc()
 h=wR_();a=0;c=1
 for _,j in rR:
  if j&31:c=0
  h.St(a,42405);h.St(a+j-32,23130);c&=(h.Ld(a)==42405 and h.Ld(a+j-32)==23130);a+=j
 c&=a==PB;p,q,r,s=d4();e=zlib.crc32(b"".join(x.to_bytes(16,"big")for x in p+q+s)+b"".join(x.to_bytes(4,"big")for x in r));l=GP[1]&~(su(1<<b for b in CB));g=su(I(GP[1],b)<<i for i,b in en(CB));o,u=_br([(GP[0],l,1<<g)],16);m=_rc(o,u,[gH],R8,True)
 return{"cdr_ok":k,"e2e_ok":iN(m is not None and m[1]==_G1 and m[2]==G1P),"mini_cl":P(o),"n_reg":P(rR),"disj_ok":c,"peak_ram_bytes":PB,"slack_b":PB-a,"dp4_crc":e,"s0_peak":PB//2,"s2_scr":16384,"ovl_b":15360,"s2_load":rn(1381/2048.0,4),"dp_dict_bytes":6272,"dp_dec_worst_ops":61,"s0_l2":rn(math.log2(52300*3600*2.8e9*8/O(cF)),5),"pre_l2":O(pD)}
SR=[0]*32
for _j in M:
 _col=E(1<<_j)
 for _b in M:
  if I(_col,_b):SR[_b]|=1<<_j
def Q9(i,l):
 j=[]
 def b(a,d,k,e,f,u):
  if a==32:j.append((k,e,f));return
  h=I(i,a);c=k|((h^d)<<a)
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
 for p in M[::-1]:
  if a[p]:
   for q in J(p):
    if a[q]and I(b[q],p):b[q]^=b[p];d[q]^=d[p]
 return su((1<<p)for p in M if a[p]and d[p]),[(1<<f)|su((1<<p)for p in M if a[p]and I(b[p],f))for f in M if not a[f]]
_X6=Q9(D6,1);_X7=Q9(D7,0)
def _gf(p,q,a,c,e,r):
 for j,f,l in p:
  if a and(f&a)and((l&a)!=c):continue
  g=E(j);m=q&~f&U;h=[b for b in M if I(m,b)]
  if P(h)>e:continue
  s=f|a|m
  for t in J(1<<P(h)):
   i=l|c
   for k,b in en(h):
    if I(t,k):i|=1<<b
   d=(g-r(i,j))&U
   if d&1:continue
   n=d>>1
   for v in(n,n|(1<<31)):
    if v&~g&U:continue
    o=Q5([(1<<b,I(i,b))for b in M if I(s,b)]+[(SR[b],I(v,b))for b in M if I(g,b)])
    if o is not None:yield o
def Q0(d,b):
 B,i,l=K[9],K[10],H[6];f,t,a,_=_a5(d,b);c,h,j=f^E4,a^512,(b+AF)&U;k=(C6+E(a)+C(a,f,l)+s1(t))&U;u=(k-B+S0(b)+D(b,d,i))&U;v=(_P[9]+_Q[5]+E(h)+C(h,c,_Q[6])+F[16]+s1(t))&U;Z=(v-_P[9]+S0(j)+D(j,d,_P[10]))&U;m=(((v-k)&U)==D6 and((Z-u)&U)==4);D3,n,w=(u-k)&U,(_P[10]-i)&U,(_Q[6]-l)&U;E0=I(a,27);o={}
 for F0,p in _gf(_X6,E5,1<<27,E0<<27,32,lambda y,G:(D7-n-w-(C(y^G,h,c)-C(y,a,f)))&U):
  if P(p)>18:continue
  x=F0
  for g in J(1<<P(p)):
   if g:x^=p[(g&-g).bit_length()-1]
   e=(x+D3)&U;q=(e+4)&U
   if((n-(S0(q)-S0(e)+D(q,j,d)-D(e,b,d)))&U)==D7:
    r=(x+D6)&U
    if((n+w+E(r)-E(x)+C(r,h,c)-C(x,a,f))&U)==D7:
     z=(x-k)&U
     if z not in o:s=(i+l+E(x)+C(x,a,f)+F[17])&U;A=(s-i+S0(e)+D(e,b,d))&U;o[z]=(b,j,e,q,a,h,x,r,(s-A)&U,(A-s)&U)
 return o,m
def Q2(B,j):
 l,m,e,f,n,o,p,c,_,q=B
 if(~(f^m)&~(e^l)&U)&(f^e):return 0
 g=h=r=0
 for b in M:
  x,y,i,s=I(e,b),I(l,b),I(f,b),I(m,b)
  if i!=s and x==y:g|=1<<b;h|=x<<b
  elif i==s and x!=y:g|=1<<b;h|=i<<b
 for t,u in _gf(_X7,(p^c)|(n^o),0,0,7,lambda v,Z:(-(D4+(C(v^Z,c,o)-C(v,p,n))))&U):
  w=P(u);a=(SX^t^((q<<13)&M4))&M4 or 1;z=0
  for _ in J(j):
   a^=(a<<13)&M4;a^=a>>7;a^=(a<<17)&M4;A=t;d=(a>>32)&((1<<w)-1)
   while d:k=(d&-d).bit_length()-1;d&=d-1;A^=u[k]
   if((A+q)&U&g)==h:z+=1
  r+=(z<<w)//j
 return r
def Q3(l,G,n):
 m,o,c,d,p,q,s,e,f,_=l;a,b=d^o,c^m
 if(~a&~b&(d^c))&U:return 0.0
 j=a^b;t=(a&~b&c)|(~a&b&d);g=U^j;h=0
 for r in G.u32s(n):
  i=(((r&g)|t)+f)&U;k=(i+D7)&U
  if((D4+E(k)-E(i)+C(k,e,q)-C(i,s,p))&U)==0:h+=1
 return(h/n)*(2.0**-bin(j).count("1"))
_ok4=lambda a,b,e,f:tu(a[7:18])==K and tu(b[7:18])==_P and tu(e[11:18])==H and tu(f[11:18])==_Q
def rv(h):
 ei=h["experiment_id"];b=[];bp=b.append
 for j in h["trials"]:
  t,F=j["trial"],j["seed"]
  if t==0:G=sR(f"{ei}:t0",F);W,X,N,O=Sh(gH,_G1,38);Y,Z,P1,R=Sh(gH,G1P,38);k=iN(W==Y and ar(aJ(_G1),38,gH)==ar(aJ(G1P),38,gH)and _ok4(N,P1,O,R) and[i for i in J(38)if X[i]!=Z[i]]==[7,8,10,15,23,24]and all(N[r]==P1[r]and O[r]==R[r]for r in J(28,42)));l=iN(vt(_50,_51,r5,25)[0]);m=iN(vt(p4,q4_,r4,24)[0]);n,g=_vb(G);S,_,p=_vh();q,c,I0,s,v=_vr(G);w,y,z,_=_vc(G);d,A,e=_v8(G);T=32;f=rn(g/(256.0*255.0),4);Ok=iN(k and l and m and n==0 and g==76006 and S==0 and q==0 and w==0 and d==0 and(p+f)<26.0 and c==6 and I0<=38.0 and s<=39.0 and v<=136 and y==56500 and z<=84 and A==105 and e==144 and T==32);bp(TD(t,{"all_checks_ok":Ok,"table5_witness_ok":k,"std25_and_std24_ok":iN(l and m),"bs_block0_mism":n,"bs_block0_ops":g,"hot_static_mism":S,"hot_static_ops_per_sol":rn(p+f,3),"rf1_mism":q,"rf1_miss_ops":c,"rf1_hit_ok_max":s,"rx7_core_ops":v,"cs_cube_mism":w,"cs_cube_det_ops":y,"cs_cube_handoff_ops":z+T,"step18_abort_mism":d,"step18_worst_ops":e}))
  elif t==1:bp(TD(t,_cl()))
  elif t==15:bp(TD(t,_cl(1)))
  elif 2<=t<=5 or 7<=t<=10:
   tg="live"if t<6 else"zj";G=sR(f"{ei}:{tg}:{t}",F);Q,_,_,_=Sh(IV,G.aI(16),R8);B=Q[0];J0,K=f4(B);C=[];D=sT();U=L=0
   for E,a in en(_S):
    if I(J0,E)and I(K,E>>2):
     for H,w7 in X8(B,a):
      V=X7(Q,H,a[0],a[1],a[2]);D.add(V);C.append(V)
      if t<6 and L<8:m1,mp=_rp(Q,H,w7,a[0],a[1],a[2],a[11],GP[0],GP[1]);_,_,aa,ea=Sh(Q,m1,R8);_,_,ab,eb=Sh(Q,mp,R8);U+=not _ok4(aa,ab,ea,eb);L+=1
   u=P(D);M=P(C);bp(TD(t,{"live_sols":M,"live_unique_c16":u,"e2e_checked":L,"e2e_mismatches":U}if t<6 else{"epoch_l_cnt":1,"epoch_sols":M,"epoch_unique_c16":u,"epoch_extra_same_c16":M-u,"gz_c16_present":0,"bonferroni_ub_per_sol":0.005}))
  elif t==6:bp(TD(t,_vs()))
  elif 11<=t<=14:G=sR(f"{ei}:det:{t}",F);r=[_vc(G,1)for _ in R4];o=[x[1]for x in r];bp(TD(t,{"det_n":P(r),"det_min":mn(o),"det_max":mX(o),"det_mism":su(x[0]for x in r),"det_hits":su(x[2]for x in r)}))
  else:bp(TD(t))
 return b
def ru(f):
 Q=f["experiment_id"];C=D=0
 for p,q,K,L,r in cR_:d,_=Q0(p,q);e=[(c,n)for c,n in sr((c,Q2(k,16))for c,k in d.items())if n];D+=P(e);C+=iN(P(e)==K and su(n for _,n in e)==L and zlib.crc32((",".join("%08x:%d"%(c,n)for c,n in e)).encode())==r)
 M,N,u=tC;a=g=E=0;l,b=sT(),sT()
 for m in R6:
  if not I(u,m):continue
  E+=1;d,v=Q0(M,N|CF[m]);g+=not v;a+=P(d)
  for F in d:l.add(gk(F));b.add(W7(F))
 w=[GP]+[(x[0],x[1])for x in cT];y=24;o=[];z=[];h=0
 for O,(p,q)in en(w):
  d,_=Q0(p,q);i=[x for x in((c,Q2(k,32),k)for c,k in d.items())if x[1]]
  if O==0:h=iN(any(c==11863576 for c,_,_ in i))
  i.sort(key=lambda x:(-x[1],x[0]));o.extend(x[2]for x in i[:y]);z.extend(x[2]for x in i[::mX(1,P(i)//y)][:y])
 A=[]
 for j in f["trials"]:
  t,P1=j["trial"],j["seed"]
  if t<8:G=sM(f"{Q}:ho:{t}",P1);H=[Q3(s,G,512)for s in o];Z=[Q3(s,G,128)for s in z];J=su(H)/P(H);B=su(Z)/P(Z);A.append(TD(t,{"cpp_ok":C,"cpp_n":D,"gz_ok":h,"c1_corners":E,"c1_vbad":g,"c1_kpi":a,"c1_cl":P(l),"c1_nofold":P(b),"c1_saved":P(b)-P(l),"c1_ratio":rn(a/P(l),2),"n_ranked":P(o),"ho_draws":512*P(o)+128*P(z),"ho_r_e6":rn(J*1e6,3),"ho_u_e6":rn(B*1e6,3),"r_over_u":rn(J/B,3)if B>0 else 0.0}))
  else:A.append(TD(t))
 return A
def Q6():
 g=[0]*32;h=[1<<j for j in M]
 for j in M:
  a=s0(1<<j)
  for r in M:
   if I(a,r):g[r]|=1<<j
 for c in M:
  p=c
  while p<32 and not I(g[p],c):p+=1
  g[c],g[p]=g[p],g[c];h[c],h[p]=h[p],h[c]
  for r in M:
   if r!=c and I(g[r],c):g[r]^=g[c];h[r]^=h[c]
 return tu(h)
_SI=Q6();Z0=lambda y:su((1<<r)for r in M if((_SI[r]&y).bit_count()&1))
def _iQ(g,r,l,f,s,t,F0,G,H0,I,n,u,v,w,x):
 P=lambda a,b,c:(S0(a)+D(a,b,c))&U;Q=lambda a,b,c:(E(a)+C(a,b,c))&U;J=lambda a,b,c,d,e,k,w:(a-b-Q(c,d,e)-F[k]-w)&U;h=(g+P(K[1],K[0],f)-K[2])&U;k=(H[1]-K[1]-E(H[0])-F[8]-s-C(H[0],l,g))&U;i=(k+P(K[0],f,h)-K[1])&U;j=(H[0]-2*K[0]-E(l)-F[7]+P(f,h,i)-C(l,g,k)-r)&U;d=(K[0]+j-P(f,h,i))&U;a=J(l,f,g,k,d,6,x);o=(a-f+P(h,i,j))&U;b=J(g,h,k,d,a,5,w);p=(b-h+P(i,j,o))&U;c=J(k,i,d,a,b,4,v);y=(c-i+P(j,o,p))&U;m=J(d,j,a,b,c,3,u);M,Z,N,z=_a5(F0,G);A=J(H[2],K[2],H[1],H[0],l,9,g);B=(H0-A-s0(n))&U;C3=Z0((I-s1(z)-t-n)&U);q=J(a,o,b,c,m,2,C3);D3=J(b,p,c,m,q,1,n);L=J(c,y,m,q,D3,0,B);E0=(B,n,C3,u,v,w,x,r,s,A,t,_J1,_J2,_J3,Z,z);return(j,o,p,y,m,q,D3,L),E0,dM(E0,T)
def rt(I0):
 ei=I0["experiment_id"];c8=iN(_w8k());tok=iN(((s0(_T1)-s0((_T1+DD)&U))&U)==T1 and((s0(_T2)-s0((_T2+DD)&U))&U)==T2 and((s1((_Y2+ND)&U)-s1(_Y2))&U)==T2 and((s1((_Y1+ND)&U)-s1(_Y1))&U)==T1);wok=iN(Sh(wQ,wM,R8)[0]==Sh(wQ,wP,R8)[0]and wM!=wP and ar(aJ(wM),R8,wQ)==ar(aJ(wP),R8,wQ));z3,aH=K[10],H[6];V=[]
 for J0,K3,cl in[(GP[0],GP[1],(11863576,))]+ls(cT):
  bc,_=Q0(J0,K3);W,X,v5,Y=_a5(J0,K3)
  for C3 in cl:
   if C3 in bc:V.append((J0,K3,W,X,Y,C3,(s1(X)+C3)&U,bc[C3]))
 p25,p26=3293184.0/(1<<32),637534208.0/(1<<32);ou=[];oa=ou.append
 for L in I0["trials"]:
  t,sd=L["trial"],L["seed"]
  if t<8:
   G=sR(f"{ei}:smc:{t}",sd);M=[];ma=M.append
   for ie in J(P(V)):
    J0,K3,W,X,Y,C3,ao,st=V[(ie+t*7)%P(V)];a5_,b5_,k,u,ac,N,l,O,dc_,_=st;m,n=u^b5_,k^a5_
    if(~m&~n&(u^k))&U:continue
    mm=m^n;mv=(m&~n&k)|(~m&n&u);inv=U^mm;t7_=(aH+E(l)+C(l,ac,W)+F[17])&U
    for r in G.aI(1536):
     z7=(r&inv)|mv;P1=(z7+dc_)&U;u7=(P1+D7)&U
     if((D4+E(u7)-E(P1)+C(u7,O,N)-C(P1,l,ac))&U)==0:
      x7=(P1-z3-t7_)&U;D3=_S[G.u32()&127];e5=(G.u32()&~F7&U)|EF;Z=(G.u32()&~VM&U)|VV
      for a,b,t_ in((20,5,1),(23,8,0),(24,13,0)):Z^=((I(Z,a)^I(Z,b)^t_)<<b)
      w1=G.u32();ma((e5,Z,D3[0],D3[1],D3[2],(D3[7]-e5)&U,D3[11],J0,K3,W,X,Y,C3,ao,x7,w1,Z0((x7-s1(Y)-D3[11]-w1)&U),k,z7,ac,N,l,O,P1,u7));break
    if P(M)>=16:break
   e=M[0];q_,b1_,p1_=_iQ(e[0],e[1],e[2],e[3],e[4],e[6],e[7],e[8],e[12],e[14],e[15],286331153,572662306,858993459,0x44444444);_,bw,ba,be=Sh(q_,b1_,20);_,Q,bap,R=Sh(q_,p1_,20);bok=iN(bw[16]==e[13]and bw[17]==e[14]and Q[16]==bw[16]and Q[17]==bw[17]and ba[21]==e[18]and be[21]==e[23]and R[21]==e[24]and ba[22]==bap[22]and be[22]==R[22]);r9,v,x,y,pl=3072,32768,12288,24576,P(M);E0=[];ea=E0.append;q9=G.aI(r9*2)
   ws=lambda a,b,c,d:(s1(a)+b+s0(c)+d)&U;tt=lambda a,b,c,d,k,w:(a+E(b)+C(b,c,d)+F[k]+w)&U
   for i in J(r9):
    p=M[q9[2*i]%pl];o=q9[2*i+1];h=ws(p[13],_J1,o,p[16]);t1=tt(p[9],p[23],p[21],p[19],18,h);c=(p[7]+t1)&U;q=(t1+S0(p[18])+D(p[18],p[17],p[8]))&U
    if D(q,p[18],(p[17]+4)&U)==D(q,p[18],p[17])and((p[20]-p[19]+C(c,p[24],p[22])-C(c,p[23],p[21]))&U)==0:ea((p,o,h,q,c))
   z=[];za=z.append
   if E0:
    q0,m9=G.aI(v),P(E0)
    for i in J(v):
     p,o,h,q,c=E0[i%m9];A=q0[i];s=ws(p[14],_J2,A,o);f=(p[8]+tt(p[19],c,p[23],p[21],19,s))&U;d=(f+AF)&U
     if((p[22]-p[21]+E(d)-E(f)+C(d,c,p[24])-C(f,c,p[23]))&U)==0:za((p,o,A,h,s,q,c,f,d))
   B=[];ba=B.append
   if z:
    q1_,m0=G.aI(x),P(z)
    for i in J(x):
     p,o,A,h,s,q,c,f,d=z[i%m0];S=q1_[i];y0=ws(h,_J3,S,A);j=(p[17]+tt(p[21],f,c,p[23],20,y0))&U;g=(j+4)&U
     if((p[24]-p[23]+E(g)-E(j)+C(g,d,c)-C(j,f,c))&U)==0:ba((p,o,A,S,h,s,y0,q,c,f,d,j,g))
   F0=j5=j6=hb=fc=0
   if B:
    q2_,m1_=G.aI(y),P(B)
    for i in J(y):
     p,o,A,S,h,s,y0,q,c,f,d,j,g=B[i%m1_];w6=q2_[i];y1=ws(s,p[10],w6,S);H0=(p[18]+tt(p[23],j,f,c,21,y1))&U
     if C(H0,g,d)!=C(H0,j,f):continue
     y2=ws(y0,p[11],p[1],w6);aA=(q+tt(c,H0,j,f,22,y2))&U
     if C(aA,H0,g)!=C(aA,H0,j):continue
     F0+=1;k5=(ws(ws(y1,p[13],(p[4]-4)&U,p[1]+WD),h,(p[6]+DD)&U,p[5])==ws(ws(y1,p[13],p[4],p[1]),h,p[6],p[5]));k6=(ws(ws(y2,p[14],p[5],(p[4]-4)&U),s,_J1,p[6]+DD)==ws(ws(y2,p[14],p[5],p[4]),s,_J1,p[6]));j5+=k5;j6+=k6
     if k5 and k6:
      hb+=1;Q_,T,U0=_iQ(*p[:5],p[6],p[7],p[8],p[12],p[14],p[15],o,A,S,w6)
      if Sh(Q_,T,R8)[0]==Sh(Q_,U0,R8)[0]and T!=U0:fc+=1
   q20=(P(z)/v)*(P(B)/x)*(F0/y)if(z and B and F0)else 0.0;qt=q20*p25*p26;oa(TD(t,{"cnt8_ok":c8,"tau_ok":tok,"witness_ok":wok,"bijection_ok":bok,"pool19":pl,"h19":P(E0),"r19":rn(P(E0)/r9,6),"h20":P(z),"h21":P(B),"h22":F0,"dw25":j5,"dw26":j6,"dw26_r":rn(j6/F0,5)if F0 else 0.0,"joint":hb,"sfs_ver":fc,"qtail_l2":rn(math.log2(qt),4)if qt>0 else -99.0}))
  else:oa(TD(t))
 return ou
def main():
 D={'gz38-v82b-rf1-verify':rv,'gz38-v82b-rf1-upper-q18':ru,'gz38-v82b-rf1-tail':rt};W=lambda o:sys.stdout.write(json.dumps(o,separators=(',',':'))+'\n');q=json.loads(sys.stdin.read());W({'schema_version':1,'trials':D[q['experiment_id']](q)});return 0
if __name__=='__main__':raise SystemExit(main())
