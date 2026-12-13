"""Reproducible verification harness for 5-round prefix SHA3-256 collision attack (17.28772 bits).
Four python-message-pairs-v1 experiments:
  1. r5-stage-e-fes-collision    : Live EqMajor LUT4+LUT_XX + B=8 Blocked-Gray FES + 4-way R2/R4 on 4 subspaces (m=10..13).
  2. r5-stage-p-zero-advice      : Zero-advice T^191 + 5-cycle core + exact Pass 1/2 + MitM (#593) + beam=16 (codim=51, 6 ext).
  3. r5-wordram256-kernel-audit  : Literal 16-reg (r[0..15]) 7-prim WordRAM256 VM auditing all vectorized/rolled kernels + equiv.
  4. r5-algebraic-lemmas-and-stats: Exhaustive chi_5 lemmas (CAN_COLLIDE_R4, KB10, W2_KILL) + 277/600 CP CI.
"""
import base64
import json
import math
import struct
import sys
import zlib
M64 = (1 << 64) - 1
M256 = (1 << 256) - 1
RHO = (0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45, 15, 21, 8, 18, 2, 61, 56, 14)
PI_DST = tuple(y + 5 * ((2 * x + 3 * y) % 5) for y in range(5) for x in range(5))
PI_INV_X=[0]*25
PI_INV_Y=[0]*25
for _y in range(5):
 for _x in range(5):
  _p=PI_DST[_x+5*_y]
  PI_INV_X[_p],PI_INV_Y[_p]=_x,_y
RC=(0x0000000000000001,0x0000000000008082,0x800000000000808A,0x8000000080008000,0x000000000000808B)
VL002_WT=(
 0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,
 2,-1,-1,-1,3,3,-1,-1,3,-1,3,-1,4,4,4,4,
)
CHI5=tuple(
 sum((((v>>x)&1)^((1-((v>>((x+1)%5))&1))&((v>>((x+2)%5))&1)))<<x for x in range(5))
 for v in range(32)
)
SUBSPACE_B85 = """
c-pO)c~leE`~UAuCSejnoGf5Kz{vsx1Purjk@}e|KnSQqKm=SG5EOC4wJu#IAz%VX!zxh3fS`aIAX>Gp4FM5xDIm4Dv_-_V8(RCRwcC&H_ngn~pWivZ^F6=wn{%Fj?#w;+-se8g`*}TsxPHwCE*xhV0Dw#zK5f*rf&UDk(}qnO@t+qM=$VrpiH^RO-46a}XEXcG_OQCw
C80TkdPNLPo&Li2#{*O5JtY+py8<&gcVyj`Jx_Ob{!n#3N<!OII@^6@nUj0s`NrAz_9B18M(+ISsW!X&<n33xzYdiB{NtaCLQT>0UVZfQhKHM^Ro@5w^5<6{RPV_fu0J7HcQHn~_ql&D)*7|&Esf~ody7tV@ApajC#C*mcAej!3+JXye%BBh?svBG{eIu$JD$CmW0-wq
RJHE!ws{^?p@V|-6!}{0%JUpSPU~rE$ye?3ObK{#WLS4o?Mdg0UT*7j51l<7DJGSw3na^~kL*orFol{f&$`K$UK##wr`?g!Q>d#dpUUtXt@_mR=eg)z@rs2pwv@UV@!;RZ0Qyb3XYb4}wXOVB(a`+VCpR6h=s6~J=0DKl<Q@L11r5jX@txPtZT_Pzf&3`QK5x-3?&(-=
c&z=|lecb3Jl%e2n))!^sj6;1qw3m3_~B0`d(V8#PqIHvgadv{@#^3`T7I0fc73|{yOqmskM3!nyWpSa0Ue*^)BSEPe->gR{I%-hCwE_;&?|I0)A1h84MGsG=eGw)V17U#RU4Dr*2El=AoCPvO8l_lZz^J&F(h3bid2<oV?ZkILM?#;{Eb43D!>=FSu16j#RS929G1D<
i9w79dJYs5>xj}2zB#)XSa^3sU_{iSP@LL*yAZ?IDQA~h;A)&q^AVfOKnmi()mB=~Psu%gCR-!P3?<4k*rDQ<PSjSw5l;d+L~&qcZ*~FC>)?P8m8KSFt}O#3>Z-31QEWRpPdR4E=N*&dST_jZlt)A7g*8u&<!hC50ze6!^jK9M9;G<}Hr7<8ygsNuz7BtOIys&(ML1nf
y+m~!^hr4^hRpz+cO^hdG!$EeWaG%xwU_h5^!%Nr!897qNrl<1P3vD|jQc42Y0^G^^?`8@v=zNVOvIrYu|O#-0IUKaQEHwUJbVzUtb@bb@9=?sF%}SRw9UL@G9j3&3r*$;W}uBUK!;0$U5WXAia35U-^>GyD=bl~eC7tmJ-rG=L5F|<*y3zQ2<*eA#!OxG`H)~+sQ?Zu
0lVYbkP!qcANUwJ_O;<$iis{6>|hlT{q{l-!-cKwK+Ry$W30IpD<8+9ssJ1rUCKLC52Gmz6)@nM<|a&uRWj%aE76T~LCW^(1w+jM{hY9)BOue+9S7qK5io%^GX)R~0>zi5S5^z?1qHAAWSJaRrgsg51fccr6=cpaS`?ZLc7X>Z%?j)&9SYFYV@`sjDQcluz_K;jG(%#R
qYuv)PU{2e51WNU2yO5H5ckt^vHi&XQ=6!_1nJ%LKpv(=vD86EG;e~)x!`N{=z=n%ziI-1BQpg2>;NSJ#t{^V17esx$&rZ7<UB6Kd4_)%q0O=mfoSPkbZwlRNzT50QyG1uwccfS1gkyOnx*H&Pq4V+ngE>TX7evZK{4J^2@B7QZBD!_1zrizLjGb!9(zo?$vAhFF4Ube
U_}Q)Tvx<L74HX)k$dl(Nj>9!iVyRgtN#u&eIc6-PzZp?PxJ-Vx+il%a(`|RGq`$EAjHiA1~emJj?JPMX9Zr<!fUpc7O)A8(OXB?`z|Sbvl+<E6s}Z?Q6)hrLu?pM;q<0i)oXZqiqeD14LSu{<1jij&~53z5{AvW^=@||r@%It7;p!pf)2eTmV`tX862HJAHWy~Q4j>4
X5b|b@>+p{_3)+ZBG%AFE0?ygwbaby9LJvquYVx1^wUITA8)F#xhb1cnOJ587-Y}`P#A{=U{1fr&<k1++`W-mQ#Inxf4i&<=H>el>+!xqgoM>&42H>K4LDHlv7MH>;3&?VL$VrRKwqjjh-17=(iQNH05S<s0Q+Y2<?GG`K6vwe`xbHHx%Ug{pLo6vm&LN$M#iVsbpFes
bf^Xb9PWghu_%3I)`apJz8UCSTWm-H<&T&Z+Q_O7BUZ*~qN;OMlhx(+<U+0Dd?0FkrhIR)o7l~Cpt#iR3weAKJYiHQLUaN^=;^Cb*S42uSb2)95MYK^LJFXpq9auTe&gi1>($|JZzEOJ5y&Ar#|u*1DA5a1rvM$LL9O)XE*&0lsPNtn)9l68EI}rE4A)#PVyRc!HLQH9
38FjO5TlIvo<=oQQ_-|f1Min+jgX|{+$=DV-{;=F-{W5D9BIb-16g02aUkJhxTTx#8~$AuglZ7ebl!${WokqzQ>U|x;#Q|wtVidC!A>Us@*E4Rb?t-3^`T)DV$b^K%&!%sT-&4@+3~ns)y@DBID*47%|W0hqZqeQ#@Z5pSuK^7)LAkUkYyr87hAwk8R=>v5{NFSxaoP0
dHm*rB0rGfDX0>XB4y=wd?=+#vSWnqZYEF!L&1Qb&&nq$hgsu}fY<t&{`+Tp1QxWE)HN3oxUVfkY{DG6-nFY{UOs3KG)r|}U^4#NxLy#6N^FdNGs~WwKOo1OVaU_3E}yZM{0HL`F;%gNX|e(F6W(^=5*sa{()@#`Jnfh7wqDEEn_V<coIIRZReXl|rZ9U4qK`xduqgo(
=){@)8!7WoH@~4$WnRkuPXOBwDswx}(zi06^~f&sm;^0Dv#`rFgs>3Z3VGih#Z&;IGw-Ju!>u#a)SxB8*wJJ;iCXhVGKl4ejbaQFC4G#i=44?)$RYK(URCkDq&YS&E~`VG@w6&n7AnqA@W%j!mdEURhro*nqIFu=s}8Oe+ydXW_~_PMTpcxQ&8OuusZU4s9+Py=WDln5
5$^Bnm7Fr|th34O5vW_9G4+a!?HV9EPHB)PzrvagOrf+=jMXyR84Ori>T*!2bBpJ8$x_viuz<908Fch_v=3@_s`+vm6b%}?R-2|5_8aOw1HH_b;m&~1vV(72nILi+o!A`q{~Vo={~oCD+83#r&5z0Xx!vMWe)rcoef}FxE_?28#VJwId)EAoFYH39PaJ?#4*s=i-)Im2
^`5krN0x1R=d)Sw4}YZI-ng1P>HZg#wsP0jpbk#JdmZ`TL~JiPc<+<Z(Wz@2f<OMYBcSbT!SHAQ;&m=Mt#aLdZ}y(y)924((tY#j*Cr>MMm8?|DHXe6pEz4|-*a(Qt>RMq)sml<3S!H*ANtGm;Bv*0L%VjrvwxB6<Dw^ffAx8F*dy`Y%6)GK6*Pp<^R{FTnbC-``@UN~
`0(ATxVO*sef@iG*e174mhms#-aRm!_s0-7dLp>?oz7ec*rH<0X6F^}m)+mJV_Brf19(|){po?8l8l|Pn$-pScCEiRJE0TI=6cWYkIZ?VvJ%<SCN69ENw+$<@RMhjtGD7e{oOHg@L9_weQCjq87F%nPlspnp6xlEq7UPESMz#)@ySf^KJmi|l~3Ws*^~G2Wsx?+a^>3_
u+N;ump{C;WqXX*>!pr6GlsrfcS@%mWYYzQ_pRHjSoe_+8R+{*SbRdN_r2lnfZsOyfADe7U$GNqON!Nnwe}Mo6gn777ch7>ZnMplZ=mu)9O5B2LR+m=z$-~IrdXOM@@IX^gJipDb^`DyvT%-RRu?G7V31T}<VtGLVi66TXH0L>3j4g|!rH`#1c6HxjqcVJG8_d-F&;-G
AQ22a6)uTf54oU9!xBBlrD@6l`zl7itG;aRF&ovwekaP9NBbtOTA}GorSb{qQefK(I#TTcE%G{&=Dl6vUssBQylphQf`G@ynj!lp9NDj?o1CuZV{5F;BAZ~O-o-gj(!p?Ql9!E?8K)x^B3dy@u^U116ojuZ6OdpU-F$8JwD)l*!#V)EF%km)*Q{oEI*7lH0X5c96-H#i
5AY(0-GP}zHkE<VZ8ZR@j46U@t%Cr#Km`!$nYT@17yz(=UI>pS%aJSN);<=u726K0&@%4V9n}V64k+=}1eGs)0oe&WT0wE^uFHXT%0WjAVn{($qGdh@ri?347JUgsY~_<&pxRKj)Tn1Ue|f1ZS%bz~`*Cn+U8q9cSwn?dSCm9qJE2B9A+o(C93&FL3fee_Jh*s}STUV!
WyS3bcF+hwDl6=)-z{7@r<5Az^9cU69X)c3v_np-xoVic7gPZtn!iShb->9UkvQOz6g-?g9*4YxIFL-3JPXh=FlQfDZ-%^USbf&On!p(XhMdUQ8(;&}Q}#o>H^f1PsF|ce`oQ;&;ntF!5hv>kA_5~8NVb{*?4KgTd1x2t&#Oj~p(1=&eF3$VG3;Vov12dg4Lzk-xJ;h`
fDAPNEGkuc9hA``#7anDM<#1#B%x<ku~(VA5$xX>O9Y(CvHS5^L~-0)cmU1hG>#(J4;V`H@tAB(J`3^<RX~HvGT95s&GZ_lyhj$+VX+HP!wL%l8=!X0>ebs2dniyNLKqUmfXd((kq!Jj8f93QBcRl+_WuG_AQH}+D??HVzEikF0i}{dcp_)DXZ8E|eyU$iC?FjU{96se
Vnq#Dl`8&oU?SnHE+uL5z0z?<#qTCUj?iH#pw?=w>_i0NlFo5*ldD-4ipD}6Oai_TeQJwip%tNtW+KUrHn}TeFmn-gnYS5K;Jn`SKw2y*A_%!0n$DM{a!{04u^g$LhHVG=C6m?H)3ICQMjss~z6Qz;;B$)-a@iJ-!O`+QA<k^!g>$ps>3Cq4)Pic9UyN101i90`O%7fR
(pJrAY5ll20udsBG6T&2mMsX~XGap`NZ+zf0Fp{f<{l`q)gu)Vf&Iv9gwI>hJ3V(jVnN*x5>h2LygbBR0Z?opH!a{{#7u#-02<KqM!7r)u=BV}9X_tL-}&P2fg)9>6;?zq42Sx7ZAi2{#R6CMfYl>qK0Be=vjDO(tmMEj{<eOuB-l(~{*F>@%w7symse9zqC}KcZ33P2
xLSHy@)=4%k6;^waT9icsTCq7D_jqf^UCQV=T#7!N=2x7N4UOz$jpMhIDVTZ3<f#v7_%;VjFou1={?e_^%>$3JEGeg3!5&K4BMjjM^^Sgu^I^Z)u%dNlf3j*Aa)s!B59Hi4FSvJ=FYp$7)MNv5cN((qkLy+zS$0$*VBj9XTVIw>rgJ1cZ4Ev*|a}u`$?pR8sbMbDuBA&
v@|W-8fBZUu7E}W@g*OYgT{}FZuM(8=*`fJoqa#3gSkz?FMbjLX7GqtXpXy!Th%gFWaK0>+Y)0QQ3v6z`8{wbmafP^H34Q$Va%Jj>@tSz960d$DLvAABL!Vp0+(vC40&{70;|=6q8`G!7{;x&ZL7{&b9O8bG1%eM9{a>_W4YIeTOf=)$KCV1wH-jioYrM}gSoGjmqk=7
<OD%<Za4ukxDo6O!rLUY(hNRB_IcSN?JOg<HOi%aAW}ropeaDW=V1n|Is+gu;bwyF%)xh7n^-Tn+OvnOc^^|e1<s|p-ckNnX{R@0)*BI09uBF63viG;L<Dj-qY+0nz_TC^Cub5oE`V+sobGK}Rf8VoWuc=Gu!E#}0b8Lh>p&k9%L_3Z1btRV&h3#>SL3~w?{-1^LvTQf
f(ZgE!`K8btYf;1GEnH%<G8Q&Iy{aIGTm#EJ*?FkxWD0cn`oLdd>|&*gA1f=azu$O5Ca!bBc<lmeC3lI=xz86kbaa70_x+G%3XS;JmILkWUOZCbk1W||B}WSia^T&C`70U2qn2JL{5OXB*taKVPy!2h?E$n{n5IrL{hqv07mSfJxyVR6c|$c0)r7K5qV&9LUbtCdr$B5
ek0TttfG&^fj%DzY0QK)L!@RbM{lKV2)tsNBrpW?ECatz<C8PT<v+Ca--HDH-|z|g-w2gZ{VnjgvS3OdvAuD9S@KD&|JLQ_m%S?LA0>VL`J|*`d5ilJ)4x8?|3>oXnPZoAAKWcj*|2$P^o~lkx>x5>o<(08@Z>M>qvPIQQSOqp{~r43r@)fW-~FQd%=PZq+{(&dpFa!z
%$l}$!-b0rc6;@C9x91_`YN!AeTw$#$-B;FC)UkbAsL#G?TXs>W5iYG+=G|?_*whU1KWzR>+#wq(7QpBANQPp(}FMZtvXzMMBv_YitAmaocO1E)q=0=TQ|Nja<U(c*#CVpAY5?zMdgg2h)*_@!~eL~x!ce5f4%QnWUBMY(+|U%zukP{lb{=>JLOLIknPc1te@+%E+&n5
tq)p?Z(lR!sr~+g#5hmh^RH^a*uT0NF`sYAS&ltMF9fR(SnIQbw~9jM|MW9m{9BXf@;}6%hK@GRK5^#t>G32`6nX5@tj=pWt1dW>TMg-l{nCnOw1mCDqFfGav^~557r{@q7cQ1}ZB(cu{&-xygTw;Y6dn3N>h0#uI6c{SQ}T2Fx0_vh?P)FtJUaXPRu0l=!{o*NJwDZu
Cs-T=M`8>t+EjnOcH(+*Ce^Bnxah|nSpfUU++w`ySnEkhJy$MFS!pvZ$&Xw*79LXsyW!&_<4RGx&1L33Ak#yiWQrN*vjL}|i%7UCFj8@--|_C5J$45!bC9Te)kC_103{mLrpO#(r3gYrA;1+$hK>0w8bdz>fIuN;9(wO+X~t|Qpl^>73sRy0<*AB%T;7CeC_GFGN@%$R
O1MDY?kGFF@5&+-{`kDZIL{6db~lT>lg{4`0trP`P6&8QLyekf4E}-VGT5a-;ZObE8=3>r)mGBzblyEq5!b3Xk`S~2B;tYT%oUk5R49XQd8x#<>3(3QjnV71JDW%=G~AC#ViHI%4BPnnrUG<)zVfLoLn<;jvoKWIf_n^;^{3U#;a>cuJJpeb9O2oNvWuU9MimUqgpUHi
6<l-jWn62ZH*C*cEX^?c_V;`c50;|k1gITx->r;0L5b;3xnL_3kD<%7MG2|?3B9x=%!Z&q!1NwK1I{GWaa1#;D);9>ahc-Qq&zO*b}+RMWEokm3ytjnLQZqhZ)@f*K&csn=3U>WcK8trFsW~BDtC!$B%zH^vmRqSccFL(AWfnAyo9Aa<#_IwoOquwu6G`Zt1Z9Cma~;7
)DJg>@~m_5MmHQn9oIel*<ePJbdtnCASE8V8lIu-rEv-Xm%mra%n?&cvJGL{{LR^57ei11V3G+gVeE#!%tq}U#(vrM{JM~pKuPq;p{`11ckvJ^gWi%E8EhfY2u9TR|5WX1kEazs6mv(`k|1}fjpQEefMg6~GZPPr5MfbqC%px_tN~$?e^DYLWK04fh#C)f5TMXo-$Kud
IiDDr)hp&9+=a7n!E_aDlewzpQZNA^7?E>EOrx-y28opw9ubCc=ro<l6$hbA?i$$F1S%Cxa1&(qPLOlV>N1cFoD{Q=wsh$>FfV~1`HU$x=A2n_l7_f30q{S-Lvl8of!dT}r>opd%@~;T2&wiIH~AJVvHSxW-REx7;Bpz9+GrCL$p|*SaIHB4o#rtR77UMQ&Rxnyy$_Nv
8fuRE=qcr720+Cw4aGX3hR$iGC2|MqsBhGc_?T>kF()=XfU3qK$;Rk-J5%T~jtl8Il=@);qQcfftyJ)O?d61&z@vZ@4@<2=z)O&li@j6&BWH5DGjeowh+{hN6KNKc%bN(Lzs$|o$CqVHW)cj{Gsb?G8Z4r*>;+<7(;}OLP={02E|m5{C)E?5pmN6DohbW2d4jj5ZUkRa
wRs<XJ+FSNM52Ndi%r77)TK&O9I?@|0!x?CjqLQmc#Q|bFeYhXHI4yETWB#m<>77SdDDtxgHRm=P}mIb1`PT(zC8yGiNV{7SpX<M6Jdt?|2|T4DC)9xEoYFIaXDW%KC`X$9K_paWM2p2b9ms88g(Q~G!^yTf7~|A^0{#AYVpxohWG?)YHd|IlBRu#Pd<qD*HO;;R!-Ey
9JA1E&WOQV5H76*K>ReqUV!$pQk{se^aHd=g%aigETTrl&W!*GD5h?-m|K%kq)ILvVV~zJ$6(4lGk-8-4%MX8yV>LrG$)auCn(MW48FJw6$o(6fGqXa2@|4UAc^a3<{Fd<a;%1~W$%s;0MYpgrma*Yio^(ZZ@dN)pwc1Q5Kd7j@Vw4e*8~)@pB-YId~%VrpVScL6gkUM
$bFNib&;vWC%vhwYKRB{-fqG=_L6&nRbx)S)#0<HYpj3)B1K4eB*C79Xf%L$rlHzl9wR2_jrsZ2MPCkdw-5br2H#@Dn0&s(D?_U^->_$t_}im!m-M&Ol>!Y19=PSLiRybL1mTZD8WIDRtCferz6TZVAz2PQq?M1>B22RaWZ|$c>TjODmzWX}%M1o*#SF|T)SO|G*yb#o
vN_K{bwmCSNVEhnL_An62W<5j*o-Eu*tq2LX7t!W-cj<%#>Hf!#hMQM83DEffIcV9s`oc>m}}PFP-~qMNFi?*ZW02|AK*%NM!)sJ{QgPX_i4GJqFlI@m_@@~Q2pQu0Q(9WU`h?t3>=s=F>XUWz8{a%AK#TP6seTs(Nq&a3sx8d^@^i_$3TVVYQ(0wE_^v6FQ{<Jp#H4=
Hp3RL5u+7lS{JVKbCA)q$u$_P)RbubbJ%^JIv7iI1BhZu2xKB@e3j-`#u1qIz3MqZf?_4^pSbTL14P8zb3iEa`E1$%35ZL<EY}kB0{W4k8C>~5%fsyo*c8^*brk*lkMf`#P$lLu;$2a+@(hdKz52z8FPr*pqBrqB?1iJ9hurH-)1r+$02;~0FCwk0*0*|x&ffr$o<T)?
rzElC6#(2ZK45V;|HmJw{~<;dHCB%8N8Rzb_ERCwfj{@GiY_0j6L&EWR{J&QwpteKtv}Iq^g-8S$H$MR-Z?vXedqWTeVq2U`Pa|<?)N4%#a!RKYxl3{yB2QeWBlzG!-o07r3H6xHQeZZPD}dS=UB|`w~zmPy>R&Npl?^ivi~Z+Gpvk$*U|UkBf&~b$a`et!4uaqMqj#o
eSCLb46;2@k#CMQgnE5Eb$0mor-xrnF`kmi<vz1-3?6nn_}OV_W2a-Tp1&)s*O}jTq4>^>ch7zC{>_Z~imtOEOTP*aQ(tRwT*Z@MmmQhkeNmd~l>Dx)f2)37>Mh3kIh|KFbieZ%I^}xc!&O7=9gFjp!cRO3KVnYFu6ATL>|_#-U)rA(?g7mC(rA~v7dLKki)><#o~2(q
`;$uVg^qE5^nd(%<W_m=LR;Tj_*A(OS+{lm*pI*QJdUkDKICUxwQNA5{CxxMQpu|C9q+&SRlcGRySxT}XY#H5p!|P!FxuX<eSIXVWdF!QDcx(XKI910Ksxu1t{R**>({Hx&MYp8-5b=?sPy~@d-7ykeE1#k|MkKDpTA?vm7?G<-7oFK`3>Bexn4@jhW7|q&8c+melM$<
F0HC>K9g)i+wmmDKHoGyYHjfd)8KpYeO893-P$Nu(S>e;S_Cj{*!a?$<6Au*kMYN_Je}|dr&e+Az?^lB3QX)3sV7~$=SyY0UK}TGq`RRs7yaN66r#&+?188Z7zH2Xjb?0h;~V_17-a0imtKk4;4OW$IN=@4xzJ^Vs&n~De!M*^%$G?BCuSc_A2!rL7m%YNbQdKE!f6Fq
e1Q=`29G%?y{e!6_oEqYVqp?vZHQX(N|gIBc0{CCWD4S3SlBIt!ap##OD$(8zsFbaFKt1&S$q5EAApp>W~xvQT*%uQyfwNChc%yt@$xLD;ep!)iE{R05YfcbAmtH9UvJ6(0C^rr7#%w=lZ8!pX%{(<Bf_?-(c0EZe^}ddCX7fu;uzHPeZ?Pu>d$fWR%|VKEVJlQ`^Sab
z(jO_ZALvd#V~|<PvK3R^ttfdh!S8d1FV9O9pn;V;#%ws3_K%;ND-l`d`<!zs3M!GVVMr$qUv-q!gukCo0vShz71k@GunwButW)!1qeY1P(-yz)&AUe0cO)wxldD@fx^bQwvCZbwg(uQ1TRl-5GThdwf2|z*(?-?%9;qQ$8CLyh63pOpe-VWb1VmUekHjZd*k6WV(Tdk
_+tubB+d1aWYSpb>LCi^#cBTN5iOD?MYqBUv1T{9X(%D`JppLNHBN7f$tkA*Fy#V^XD+kH*(_2n9B(+_BuFb%PWQPckdiM#myiOtZ25!vuN+0UdRa7N+(N|#p*UuNwyYdCYG4eL${S2a*qV62cME<)8wXVHbbPSnq+St%m?WJr3``CbXoxM*RlrU}^N|@!Q$yI3yIK_n
aXtckJCp8A&HV{ZWrL=Z?<o~g;<CUdjiSmmSqYR@JrCX(1ubgWcop;94(FvFU`#wU=$UU3xL`d`MiPq!D>Paw3x~<v00yn~bk1O?=Bbm=PKlY0X>A?FM_uFQCw6}SfEEFY#^lgq`)v6#Axe+_G#?o$GKH5tecXn%Xe4+=cO13iSNsrdJ=hi5EweLGUUjz-8lCN`c1Wlx
A_<PK&UQbu*{s&C$xH@U3Y3!mArPG@#zL&(yq@c;XXPk6`nNHZPjYVVKk)@I%bq*6_7P#<iYiOxU_w7r?yrwMlizGO2QiXt2NfWtWn8w=Lv22{e6-YCesCL09)dqF)N7%Qeae^lgS1p9H@Q<DL9j)Q5is2@@fA!<S}p*EzTJ4kO!nATBuRNN_!6z7osmbI=xLG$i9D=s
C6Wbwl#P@6E>A+-MvC^y6jeOAN+zMonE4zzK*@uU^Da{9n4)zsu|%^q0X^2eGa_d-S#I;ZQbKo6$=#68?nqz}ce`8^{QZ`*&RVGdqHm~1aiQXz5LQHo%aezWQTuF({VcaN3l_%IW{hQL{+9S>3ky>ZNvvzyJIJo0p<(6+Z~tj;Ql&@hHbf{3Ta$9QE%NSl(fI_|S;3Zr
m3gDweO%S$#zYEc(_6V%iROG|bR_#7dYga_7kUH{+t}LO!S<8-JJ<@y*}DG<^@1_8h`Rtrn|YuBj^~~bBs+^8N<A<w(YDlju?XP6wz>Mhua6k%gGK5i#g*^OsI!$r{_B!6<pX=e;e^cU{U3#cd)7qjHcuKMZ*)wT+$RKIt=!3Atg#t+o~#jyx=b7-3WRDWfjC^%!}9Ro
MqQ!U^wJh0eKJ8$Q=Q5JcNs9|3J6U-FnZ!hUlC69(%}d@(Z6I7qez;=Okrfe6Z)1+>?LhX)YT(u-ZY&JCQ9>OHw-&i7}-yf^m#ae;Yqt`Gny#eQpgg5PcZ~f3Xa}dYy~D)w`WY{H`L>u4<cn6#75IBfj?Rxn(~WG^+DV4w2Bm*7;oKazC(`@S7+bUocz>>-W2<l6b3pR
9=6d6{gboh7BH5X8cqs?)Of(1{m*IKE0W5zQx`i7J+i>$39(8S&s$2?(3-zOb(7m)Eqf^ja&ylN8KCq9Sx|B`W)B5&uNt`0k(x83g=DnC%R>B|?m2|~yuY9C3&+Ji`VqgmnX0eAUGyU4YdTHzt!G=x%~lueQkcMgl*ptKn_}fpR)?Ligx^k9R*@0?WJW=N^JVo0se<P*
#7KB|K?xzY>!RRmD5u2iC37wl$7C1h1I)6fUIzXb_O|?d
""".replace("\n", "")

def rol64(x,r):
 r &= 63
 return (((x<<r)|(x>>(64-r)))&M64) if r else (x&M64)

def apply_L(A):
 C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
 D=[C[(x+4)%5]^rol64(C[(x+1)%5],1) for x in range(5)]
 B=[0]*25
 for y in range(5):
  by=5*y
  for x in range(5):
   idx=x+by
   B[PI_DST[idx]]=rol64(A[idx]^D[x],RHO[idx])
 return B

def chi_iota(B,rd=None):
 A=[0]*25
 for y in range(5):
  b=5*y
  b0,b1,b2,b3,b4=B[b],B[b+1],B[b+2],B[b+3],B[b+4]
  A[b]=b0^((~b1&M64)&b2)
  A[b+1]=b1^((~b2&M64)&b3)
  A[b+2]=b2^((~b3&M64)&b4)
  A[b+3]=b3^((~b4&M64)&b0)
  A[b+4]=b4^((~b0&M64)&b1)
 if rd is not None: A[0] ^= RC[rd]
 return A

def keccak_p(st,rounds):
 A=list(st)
 for rd in range(rounds): A=chi_iota(apply_L(A),rd)
 return A

def sha3_256_r5_271(msg):
 st = [int.from_bytes(msg[8 * i:8 * i + 8], "little") for i in range(17)] + [0] * 8
 st=keccak_p(st,5)
 b2 = msg[136:271] + b"\x86"
 for i in range(17): st[i] ^= int.from_bytes(b2[8 * i:8 * i + 8], "little")
 st=keccak_p(st,5)
 return b"".join(st[i].to_bytes(8, "little") for i in range(4))

def chi_trans_eqs(din,dout):
 sols=[v for v in range(32) if (CHI5[v]^CHI5[v^din])==dout]
 v0,piv=sols[0],[0]*5
 for s in sols:
  t=s^v0
  while t:
   p=(t&-t).bit_length()-1
   if piv[p]: t ^= piv[p]
   else: piv[p]=t;break
 for p in range(4,-1,-1):
  if piv[p]:
   for q in range(p):
    if piv[q] and ((piv[q]>>p)&1): piv[q] ^= piv[p]
 eqs=[]
 for c in range(5):
  if piv[c]: continue
  m=(1<<c)|sum((1<<p) for p in range(c) if piv[p] and ((piv[p]>>c)&1))
  eqs.append((m,(v0&m).bit_count()&1))
 return eqs

def stage_p_discover():
 """Zero-advice Stage P discovery matching sha3_r5_solver.c:stage_p_init_static() identically."""
 invc=[1,0,0,0,0]
 for _ in range(191):
  invc=[invc[x]^invc[(x+4)%5]^rol64(invc[(x+1)%5],1) for x in range(5)]
 tinv_col=[[rol64(invc[(t-x)%5],z) for t in range(5)] for x in range(5) for z in range(64)]
 d2_col=[[tinv_col[(x<<6)+z][t]^((1<<z) if t==x else 0) for t in range(5)] for x in range(5) for z in range(64)]
 chi_outs,chi_wt,pre,min_w1_row=[],[0]*32,[[] for _ in range(32)],[9]*32
 for din in range(32):
  outs=sorted({CHI5[v]^CHI5[v^din] for v in range(32)})
  chi_outs.append(outs)
  w=(len(outs)-1).bit_length()
  chi_wt[din]=w
  for o in outs:
   pre[o].append(din)
   if w<min_w1_row[o]: min_w1_row[o]=w
 diag_rho=[RHO[x+5*x] for x in range(5)]
 pair_ok=[[(p//5!=q//5) and bool((set(chi_outs[1<<(p%5)])&set(chi_outs[1<<(q%5)]))-{0})
       for q in range(25)] for p in range(25)]
 de=[]
 for x in range(5):
  for y1 in range(5):
   for y2 in range(y1+1,5):
    p1,p2=PI_DST[x+5*y1],PI_DST[x+5*y2]
    r1,r2=RHO[x+5*y1],RHO[x+5*y2]
    de.append((x,y1,y2,p1,p2,r1,r2,(r2-r1)&63))
    de.append((x,y2,y1,p2,p1,r2,r1,(r1-r2)&63))
 nde=len(de)
 adj,pred=[[] for _ in range(nde)],[[] for _ in range(nde)]
 adj_dr=[[[] for _ in range(64)] for _ in range(nde)]
 for i in range(nde):
  for j in range(nde):
   if (i>>1)!=(j>>1) and pair_ok[de[i][4]][de[j][3]]:
    adj[i].append(j);pred[j].append(i);adj_dr[i][de[j][7]].append(j)
 seen_cyc,best_cands=set(),[]
 for e1 in range(nde):
  need2,bz0,bz1,yp1=(-de[e1][7])&63,de[e1][5],de[e1][6],de[e1][3]//5
  for e2 in adj_dr[e1][need2]:
   if e1>=(e2^1): continue
   yp2=de[e2][4]//5;same12=(yp1==yp2)
   for e0 in pred[e1]:
    if (e0>>1)==(e2>>1): continue
    yp0=de[e0][4]//5;same012=same12 or (yp0==yp2);bz4=(bz0-de[e0][7])&63
    for e3 in adj[e2]:
     if (e3>>1) in (e0>>1,e1>>1): continue
     yp3=de[e3][3]//5
     if not same012 and yp3!=yp1 and yp3!=yp0: continue
     for e4 in adj_dr[e3][(-(de[e0][7]+de[e3][7]))&63]:
      if (e4>>1) in (e0>>1,e1>>1,e2>>1) or not pair_ok[de[e4][4]][de[e0][3]]: continue
      key_u=tuple(sorted((e0>>1,e1>>1,e2>>1,e3>>1,e4>>1)))
      if key_u in seen_cyc: continue
      es=(e0,e1,e2,e3,e4)
      bzs=(bz0,bz1,bz0,(bz0+de[e3][7])&63,bz4)
      b3m={}
      for t in range(5):
       for p in (de[es[t]][4],de[es[(t+1)%5]][3]):
        b3m[(p//5,bzs[t])]=b3m.get((p//5,bzs[t]),0)^(1<<(p%5))
      rows=[(y,z,mm) for (y,z),mm in b3m.items() if mm]
      if sum(mm.bit_count() for _,_,mm in rows)!=10: continue
      w3=sum(chi_wt[mm] for _,_,mm in rows)
      if w3>19: continue
      seen_cyc.add(key_u)
      nr,opts=len(rows),[]
      for y,z,mm in rows:
       ro=[]
       for o in chi_outs[mm]:
        b4=[0,0,0,0,0]
        for x in range(5):
         if (o>>x)&1:
          xp,xm=(x+1)%5,(x+4)%5
          b4[xp] ^= 1<<((z+diag_rho[xp])&63)
          b4[xm] ^= 1<<((z+1+diag_rho[xm])&63)
          if x==y: b4[x] ^= 1<<((z+diag_rho[x])&63)
        ro.append(tuple(b4))
       opts.append(ro)
      suf=[[0,0,0,0,0] for _ in range(nr+1)]
      for i in range(nr-1,-1,-1):
       for b4 in opts[i]:
        for x in range(5): suf[i][x] |= b4[x]
       for x in range(5): suf[i][x] |= suf[i+1][x]
      has0,stk=False,[(0,0,0,0,0,0)]
      while stk:
       sp,s0,s1,s2,s3,s4=stk.pop()
       if sp==nr:
        if (s0|s1|s2|s3|s4)==0: has0=True;break
        continue
       sf=suf[sp+1]
       for b0,b1,b2,b3,b4 in opts[sp]:
        n0,n1,n2,n3,n4=s0^b0,s1^b1,s2^b2,s3^b3,s4^b4
        if not ((n0&~sf[0])|(n1&~sf[1])|(n2&~sf[2])|(n3&~sf[3])|(n4&~sf[4])):
         stk.append((sp+1,n0,n1,n2,n3,n4))
      if not has0: continue
      p_sc,stk=0,[(0,0,0,0,0,0)]
      while stk:
       sp,s0,s1,s2,s3,s4=stk.pop()
       if sp==nr:
        if not ((s0|s1|s2|s3)&~s4):
         act,w4,ok=s4,0,True
         while act:
          z=(act&-act).bit_length()-1;act &= act-1
          m5=(((s0>>z)&1)|(((s1>>z)&1)<<1)|(((s2>>z)&1)<<2)|(((s3>>z)&1)<<3)|16)
          w=VL002_WT[m5]
          if w<0 or w4+w>4: ok=False;break
          w4 += w
         if ok: p_sc += 16>>w4
        continue
       sf=suf[sp+1]
       ch=sf[0]|sf[1]|sf[2]|sf[3]|sf[4]
       for b0,b1,b2,b3,b4 in opts[sp]:
        n0,n1,n2,n3,n4=s0^b0,s1^b1,s2^b2,s3^b3,s4^b4
        if ((n0|n1|n2|n3)&~n4)&~ch: continue
        fz,fw4,ok=n4&~ch,0,True
        while fz:
         z=(fz&-fz).bit_length()-1;fz &= fz-1
         m5=(((n0>>z)&1)|(((n1>>z)&1)<<1)|(((n2>>z)&1)<<2)|(((n3>>z)&1)<<3)|16)
         w=VL002_WT[m5]
         if w<0 or fw4+w>4: ok=False;break
         fw4 += w
        if ok: stk.append((sp+1,n0,n1,n2,n3,n4))
      if p_sc:
       rmin=min(range(5),key=lambda i: es[i])
       cc=(p_sc<<(20-w3),w3,tuple(es[(rmin+i)%5] for i in range(5)))
       if len(best_cands)<16 or cc[0]>best_cands[-1][0]:
        if len(best_cands)<16: best_cands.append(cc)
        else: best_cands[-1]=cc
        pos=len(best_cands)-1
        while pos>0 and best_cands[pos][0]>best_cands[pos-1][0]:
         best_cands[pos],best_cands[pos-1]=best_cands[pos-1],best_cands[pos];pos -= 1
 base_z=(0,10,21,32,42,53)
 def enum_half(off,w_opt,kopt):
  res=[(0,0,())]
  for s,lim in enumerate((5,7,9,11,13)):
   wo,ko=w_opt[off+s],kopt[off+s]
   res=[(w+wo[a],k^ko[a],tup+(a,)) for w,k,tup in res for a in range(9) if w+wo[a]<=lim]
  return res
 win=None
 for rank,(_,w3,es) in enumerate(best_cands):
  az=[0]*5
  for t in range(1,5): az[t]=(az[t-1]+de[es[t-1]][6]-de[es[t]][5])&63
  pts=[p for t in range(5) for p in ((de[es[t]][0],de[es[t]][1],az[t]),(de[es[t]][0],de[es[t]][2],az[t]))]
  w_opt=[[0]*9 for _ in range(10)]
  kopt=[[0]*9 for _ in range(10)]
  d2_opt=[[[0]*5 for _ in range(9)] for _ in range(10)]
  for i,(px,py,pz) in enumerate(pts):
   for k in range(9):
    din=pre[1<<px][k];w_opt[i][k]=chi_wt[din]
    c2,d2=[0]*5,[0]*5
    for bx in range(5):
     if (din>>bx)&1:
      bp=bx+5*py;ax,ay=PI_INV_X[bp],PI_INV_Y[bp]
      col=(ax<<6)+((pz-RHO[ax+5*ay])&63)
      for t in range(5): c2[t] ^= tinv_col[col][t];d2[t] ^= d2_col[col][t]
    d2_opt[i][k]=d2
    kopt[i][k]=sum(((((c2[0]>>z)&1)|(((c2[1]>>z)&1)<<1)|(((c2[2]>>z)&1)<<2) |
                           (((c2[3]>>z)&1)<<3)|(((c2[4]>>z)&1)<<4))<<(5*s))
                         for s,z in enumerate(base_z))
  tbl={}
  for w,key,tup in enum_half(0,w_opt,kopt): tbl.setdefault(key,[]).append((w,tup))
  best_w1,best_ks,core_b3,core_a2=999,None,None,None
  for w,key,rtup in enum_half(5,w_opt,kopt):
   for lw,ltup in tbl.get(key,()):
    if lw+w>24: continue
    ks=ltup+rtup;d=[0]*5
    for i in range(10):
     di=d2_opt[i][ks[i]]
     for t in range(5): d[t] ^= di[t]
    if (d[0]|d[1]|d[2]|d[3]|d[4]).bit_count()>13: continue
    X=[0]*25
    for i in range(10):
     din=pre[1<<pts[i][0]][ks[i]]
     for bx in range(5):
      if (din>>bx)&1:
       bp=bx+5*pts[i][1];ax,ay=PI_INV_X[bp],PI_INV_Y[bp]
       X[ax+5*ay] ^= 1<<((pts[i][2]-RHO[ax+5*ay])&63)
    mw1=0
    for y in range(5):
     rl=[X[x+5*y]^d[x] for x in range(5)]
     nz=rl[0]|rl[1]|rl[2]|rl[3]|rl[4]
     while nz:
      z=(nz&-nz).bit_length()-1;nz &= nz-1
      m5=(((rl[0]>>z)&1)|(((rl[1]>>z)&1)<<1)|(((rl[2]>>z)&1)<<2) |
         (((rl[3]>>z)&1)<<3)|(((rl[4]>>z)&1)<<4))
      mw1 += min_w1_row[m5]
    if mw1<best_w1:
     best_w1,best_ks=mw1,ks
     core_a3=[0]*25
     for px,py,pz in pts: core_a3[px+5*py] |= 1<<pz
     core_b3=apply_L(core_a3)
     core_a2=[X[x+5*y]^d[x] for y in range(5) for x in range(5)]
  if best_w1<=128:
   win=(rank,es,w3,best_w1,pts,best_ks,core_b3,core_a2)
   break
 assert win is not None
 rank,es,w3,best_w1,pts,best_ks,core_b3,core_a2=win
 r2_eq_a2,r2_eq_rhs=[],[]
 for i,(x3,y3,z3) in enumerate(pts):
  for m5,r5 in chi_trans_eqs(pre[1<<x3][best_ks[i]],1<<x3):
   a2m=[0]*25
   for bx in range(5):
    if (m5>>bx)&1:
     bp=bx+5*y3;ax,ay=PI_INV_X[bp],PI_INV_Y[bp];azi=(z3-RHO[ax+5*ay])&63
     a2m[ax+5*ay] ^= 1<<azi
     xm,xp,zm=(ax+4)%5,(ax+1)%5,(azi+63)&63
     for yy in range(5): a2m[xm+5*yy] ^= 1<<azi;a2m[xp+5*yy] ^= 1<<zm
   r2_eq_a2.append(a2m);r2_eq_rhs.append(r5)
 assert len(r2_eq_a2)==24
 bs=[[sum(((((u>>((x+1)%5))&1)&((v>>((x+2)%5))&1)) ^
       (((v>>((x+1)%5))&1)&((u>>((x+2)%5))&1)))<<x for x in range(5))
         for v in range(32)] for u in range(32)]
 def sub_basis(masks,dim):
  bas,piv=[],[0]*5
  for v in range(1,32):
   if any((v&m).bit_count()&1 for m in masks): continue
   t=v
   while t:
    p=(t&-t).bit_length()-1
    if piv[p]: t ^= piv[p]
    else: piv[p]=t;bas.append(v);break
   if len(bas)==dim: break
  return [bs[bas[i]][bas[j]] for i in range(dim) for j in range(i+1,dim)]
 h1_sigs=[(h,sub_basis((h,),4)) for h in range(1,32)]
 h2_pairs=[(h1,h2) for h1 in range(1,32) for h2 in range(h1+1,32) if (h1^h2)>h2]
 h2_sigs=[(i,sub_basis(pair,3)) for i,pair in enumerate(h2_pairs)]
 full_h2=(1<<len(h2_pairs))-1
 single_h1=[(1<<32)-2]+[sum((1<<h) for h,sigs in h1_sigs if all(((s&mm).bit_count()&1)==0 for s in sigs)) for mm in range(1,32)]
 single_h2=[full_h2]+[sum((1<<pid) for pid,sigs in h2_sigs if all(((s&mm).bit_count()&1)==0 for s in sigs)) for mm in range(1,32)]
 eq_rows,npr=[[] for _ in range(24)],0
 for y in range(5):
  by=5*y
  for z in range(64):
   if any((core_a2[x+by]>>z)&1 for x in range(5)): continue
   any_e=False
   for e in range(24):
    mm=sum((1<<x) for x in range(5) if (r2_eq_a2[e][x+by]>>z)&1)
    if mm: eq_rows[e].append((npr,mm));any_e=True
   if any_e: npr += 1
 cur_b,best_m9,top_ext=[(0,0)],(0,999),{10: [],11: [],12: []}
 for m in range(1,13):
  nxt=[]
  for bm,bcod in cur_b:
   bh1,bh2,bc=[(1<<32)-1]*npr,[full_h2]*npr,[0]*npr
   for e in range(24):
    if (bm>>e)&1:
     for r,rm in eq_rows[e]:
      bh1[r] &= single_h1[rm];bh2[r] &= single_h2[rm]
      bc[r]=1 if bh1[r] else (2 if bh2[r] else 3)
   for e in range(24):
    if (bm>>e)&1: continue
    tot=bcod
    for r,rm in eq_rows[e]:
     nc=1 if (bh1[r]&single_h1[rm]) else (2 if (bh2[r]&single_h2[rm]) else 3)
     tot += nc-bc[r]
    nxt.append((bm|(1<<e),tot))
  nxt.sort(key=lambda t: t[1])
  dedup,seen_m=[],set()
  for bm,cod in nxt:
   if bm not in seen_m:
    seen_m.add(bm);dedup.append((bm,cod))
    if len(dedup)==16: break
  cur_b=dedup
  if m==9: best_m9=cur_b[0]
  elif m in top_ext: top_ext[m]=cur_b[:16]
 e_froz=best_m9[0]
 n_ext=sum(min(2,sum(1 for bm,_ in top_ext[m] if (bm&e_froz)==e_froz)) for m in (10,11,12))
 return {
  "invc": invc, "rank": rank, "es": es, "w3": w3, "min_w1": best_w1,
  "core_b3": core_b3, "r2_eq_a2": r2_eq_a2, "r2_eq_rhs": r2_eq_rhs,
  "m9_mask": e_froz, "m9_codim": best_m9[1], "n_ext": n_ext, "n_cands": len(best_cands),
 }

def load_subspaces():
 raw=zlib.decompress(base64.b85decode(SUBSPACE_B85))
 off,cnt,out=1,raw[0],[]
 for _ in range(cnt):
  s, m, dw, er = struct.unpack_from("<IBBB", raw, off); off += 7
  eqs = list(struct.unpack_from(f"<{er}I", raw, off)); off += 4 * er
  vecs = [list(struct.unpack_from("<17Q", raw, off + 136 * j)) for j in range(3 + dw)]
  off += 136*(3+dw)
  out.append((s,m,dw,eqs,vecs[0],vecs[1],vecs[2],vecs[3:]))
 return out

def eval_r2_from_b1(B1,r2_eq_a2,r2_eq_rhs):
 A2=chi_iota(B1,1)
 res=0
 for e in range(24):
  acc,ae=0,r2_eq_a2[e]
  for l in range(25): acc ^= A2[l]&ae[l]
  if (acc.bit_count()&1)!=r2_eq_rhs[e]: res |= 1<<e
 return res

def build_lut4():
 mx=[sum((1<<lane) for lane in range(256) if (lane>>a)&1) for a in range(8)]
 mxx=[[mx[a]&mx[b] for b in range(8)] for a in range(8)]
 llo=[0]*16;lhi=[0]*16
 for m in range(16):
  for a in range(4):
   if (m>>a)&1: llo[m] ^= mx[a];lhi[m] ^= mx[4+a]
 p28=[mxx[a][b] for a in range(8) for b in range(a+1,8)]
 lxx=[[0]*16 for _ in range(7)]
 for g in range(7):
  for m in range(16):
   acc=0
   for bit in range(4):
    if (m>>bit)&1: acc ^= p28[(g<<2)+bit]
   lxx[g][m]=acc
 return mx,mxx,llo,lhi,lxx

def can_collide_r4(B3,core_b3):
 A4d=[a^b for a,b in zip(chi_iota(B3),chi_iota([B3[l]^core_b3[l] for l in range(25)]))]
 C4=[A4d[x]^A4d[x+5]^A4d[x+10]^A4d[x+15]^A4d[x+20] for x in range(5)]
 D4=[C4[(x+4)%5]^rol64(C4[(x+1)%5],1) for x in range(5)]
 b0,b1,b2,b3,b4=[rol64(A4d[x+5*x]^D4[x],RHO[x+5*x]) for x in range(5)]
 return ((((~b4&M64)&(b0|b1|b2|b3))|(b0&(~b2&M64))|(b1&(~b3&M64))))==0

def solve_subspace_fes(inst,seed_hex,disc,ram_filter=None):
 """Solve 2^14 Stage-E subspace LIVE via LUT4 + B=8 Blocked-Gray 256-lane FES (e_fast=e_rem, 0 residual checks)."""
 _,_,dw,eqs,M1,DM,M_base,dM_W=inst
 r2_eq_a2, r2_eq_rhs, core_b3 = disc["r2_eq_a2"], disc["r2_eq_rhs"], disc["core_b3"]
 ST1=keccak_p(M1+[0]*8,5)
 u_shift=int(seed_hex[:4],16)&((1<<dw)-1)
 M0=list(M_base)+ST1[17:25]
 for j in range(dw):
  if (u_shift>>j)&1:
   for l in range(17): M0[l] ^= dM_W[j][l]
 B1_0=apply_L(keccak_p(M0,1))
 dB1_W=[]
 for j in range(dw):
  Mt=[M0[l]^dM_W[j][l] for l in range(17)]+M0[17:25]
  Bt=apply_L(keccak_p(Mt,1))
  dB1_W.append([Bt[l]^B1_0[l] for l in range(25)])
 e_fast=len(eqs)  # e_fast==e_rem (11..14) -> ZERO residual scalar quadratic checks!
 def proj(val24):
  return sum((1<<fi) for fi,m24 in enumerate(eqs) if (val24&m24).bit_count()&1)
 r2_0=eval_r2_from_b1(B1_0,r2_eq_a2,r2_eq_rhs)
 c_w=proj(r2_0)
 l_w=[proj(eval_r2_from_b1([B1_0[l]^dB1_W[j][l] for l in range(25)],r2_eq_a2,r2_eq_rhs)^r2_0) for j in range(dw)]
 q_w=[[0]*dw for _ in range(dw)]
 for i in range(dw):
  bi=dB1_W[i]
  for j in range(i+1,dw):
   bj=dB1_W[j]
   dA2=[0]*25
   for y in range(5):
    b=5*y
    for x in range(5):
     x1,x2=(x+1)%5,(x+2)%5
     dA2[b+x]=(bi[b+x1]&bj[b+x2])^(bj[b+x1]&bi[b+x2])
   m24=0
   for e in range(24):
    acc,ae=0,r2_eq_a2[e]
    for l in range(25): acc ^= dA2[l]&ae[l]
    if acc.bit_count()&1: m24 |= 1<<e
   q_w[i][j]=q_w[j][i]=proj(m24)
 _,_,llo,lhi,lxx=build_lut4()
 d_blk=dw-8
 f_v=[0]*e_fast
 for e in range(e_fast):
  lm=sum((1<<a) for a in range(8) if (l_w[a]>>e)&1)
  fv=(M256 if ((c_w>>e)&1) else 0)^llo[lm&15]^lhi[lm>>4]
  q28,pi=0,0
  for a in range(8):
   for b in range(a+1,8):
    if (q_w[a][b]>>e)&1: q28 |= 1<<pi
    pi += 1
  for g in range(7): fv ^= lxx[g][(q28>>(g<<2))&15]
  f_v[e]=fv
 d_v=[[0]*d_blk for _ in range(e_fast)]
 for bi in range(d_blk):
  wi=8+bi;df0=l_w[wi]^(q_w[wi][wi-1] if bi>=1 else 0)
  for e in range(e_fast):
   lm=sum((1<<a) for a in range(8) if (q_w[wi][a]>>e)&1)
   d_v[e][bi]=(M256 if ((df0>>e)&1) else 0)^llo[lm&15]^lhi[lm>>4]
 n_steps,r2_hits,r2_buf=1<<d_blk,0,[]
 def flush_batch(buf):
  nonlocal r2_hits
  r2_hits += len(buf)
  if ram_filter is not None and len(buf)==4:
   bads=ram_filter([x[2] for x in buf],core_b3)
  else:
   bads=[0 if can_collide_r4(apply_L(chi_iota(apply_L(chi_iota(B1k,1)),2)),core_b3) else 1 for _,_,B1k in buf]
  for idx,(wb,Mw,_) in enumerate(buf):
   if bads[idx]!=0: continue
   b1_b = b"".join(M1[l].to_bytes(8, "little") for l in range(17))
   b2a = b"".join((Mw[l] ^ ST1[l]).to_bytes(8, "little") for l in range(17))
   b2b = b"".join(((Mw[l] ^ DM[l]) ^ ST1[l]).to_bytes(8, "little") for l in range(17))
   if b2a[135]!=0x86 or b2b[135]!=0x86: continue
   ma,mb=b1_b+b2a[:135],b1_b+b2b[:135]
   if ma!=mb and sha3_256_r5_271(ma)==sha3_256_r5_271(mb):
    return (ma,mb,wb,r2_hits,u_shift)
  return None
 for base_s in range(0,n_steps,8):
  end_s=min(base_s+8,n_steps)
  hit_acc,blk_and=[],M256
  for step in range(base_s,end_s):
   if step>0:
    b0=(step&-step).bit_length()-1;sh=step&(step-1)
    if sh:
     qm=q_w[8+b0][8+(sh&-sh).bit_length()-1]
     for e in range(e_fast):
      if (qm>>e)&1: d_v[e][b0] ^= M256
      f_v[e] ^= d_v[e][b0]
    else:
     for e in range(e_fast): f_v[e] ^= d_v[e][b0]
   acc=f_v[0]
   for e in range(1,e_fast): acc |= f_v[e]
   hit_acc.append(acc);blk_and &= acc
  if blk_and!=M256:
   for bi,acc in enumerate(hit_acc):
    if acc==M256: continue
    g_out=(base_s+bi)^((base_s+bi)>>1)
    surv=(~acc)&M256
    while surv:
     lane=(surv&-surv).bit_length()-1;surv &= surv-1
     wb=lane|(g_out<<8)
     Mw,B1w,wm=list(M0),list(B1_0),wb
     while wm:
      a=(wm&-wm).bit_length()-1;wm &= wm-1
      for l in range(17): Mw[l] ^= dM_W[a][l]
      for l in range(25): B1w[l] ^= dB1_W[a][l]
     r2_buf.append((wb,Mw,B1w))
     if len(r2_buf)==4:
      res=flush_batch(r2_buf);r2_buf=[]
      if res is not None: return res
 return flush_batch(r2_buf) if r2_buf else None
class Reg16RAM:
 """Literal 16-register (r[0..15]) flat-1D 7-primitive 256-bit Word-RAM (impossible to spill silently)."""
 def __init__(self,n=8192):
  self.mem=[0]*n
  self.r=[0]*16
  self.ops=0
 def ld(self,d,a): self.ops += 1;self.r[d]=self.mem[self.r[a]]
 def ldi(self,d,addr): self.ops += 1;self.r[d]=self.mem[addr]
 def st(self,a,s): self.ops += 1;self.mem[self.r[a]]=self.r[s]&M256
 def sti(self,addr,s): self.ops += 1;self.mem[addr]=self.r[s]&M256
 def mi(self,d,imm): self.ops += 1;self.r[d]=imm&M256
 def add(self,d,a,b): self.ops += 1;self.r[d]=(self.r[a]+self.r[b])&M256
 def ai(self,d,a,imm): self.ops += 1;self.r[d]=(self.r[a]+imm)&M256
 def sub(self,d,a,b): self.ops += 1;self.r[d]=(self.r[a]-self.r[b])&M256
 def nb(self,d,a): self.ops += 1;self.r[d]=(-self.r[a])&M256
 def an(self,d,a,b): self.ops += 1;self.r[d]=self.r[a]&self.r[b]
 def ani(self,d,a,imm): self.ops += 1;self.r[d]=self.r[a]&imm
 def orr(self,d,a,b): self.ops += 1;self.r[d]=self.r[a]|self.r[b]
 def xr(self,d,a,b): self.ops += 1;self.r[d]=self.r[a]^self.r[b]
 def nt(self,d,a): self.ops += 1;self.r[d]=(~self.r[a])&M256
 def sl(self,d,a,s): self.ops += 1;self.r[d]=(self.r[a]<<s)&M256
 def sr(self,d,a,s): self.ops += 1;self.r[d]=self.r[a]>>s
 def srr(self,d,a,b): self.ops += 1;self.r[d]=self.r[a]>>(self.r[b]&255)
 def ne(self,d,a,imm): self.ops += 1;self.r[d]=1 if self.r[a]!=imm else 0
 def lt(self,d,a,b): self.ops += 1;self.r[d]=1 if self.r[a]<self.r[b] else 0
 def br(self,a): self.ops += 1;return bool(self.r[a])

def lane_const(v64):
 v=v64&M64
 return v|(v<<64)|(v<<128)|(v<<192)

def setup_reg16(R):
 for r in range(64):
  R.mem[50+r]=lane_const(((1<<64)-(1<<r))&M64 if r else M64)
  R.mem[114+r]=lane_const(((1<<r)-1)&M64)
 for i in range(5): R.mem[178+i]=lane_const(RC[i])
 for k in range(4): R.mem[240+k]=M64<<(64*k)
 for i,v in enumerate((0x5555555555555555,0x3333333333333333,0x0F0F0F0F0F0F0F0F,0x7F,0xFF,0x86)):
  R.mem[250+i]=lane_const(v)
 for i,m64 in enumerate((0xFFFFFFFF,0x0000FFFF0000FFFF,0x00FF00FF00FF00FF,
                           0x0F0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)):
  R.mem[270+i]=lane_const(m64)
 _,mxx,llo,lhi,lxx=build_lut4()
 for m in range(16): R.mem[300+m],R.mem[316+m]=llo[m],lhi[m]
 p28=[mxx[a][b] for a in range(8) for b in range(a+1,8)]
 for idx,v in enumerate(p28): R.mem[332+idx]=v
 for g in range(7):
  for m in range(16): R.mem[360+(g<<4)+m]=lxx[g][m]
 R.mem[500]=8
 for i in range(1,256):
  c,t=0,i
  while (t&1)==0: c += 1;t >>= 1
  R.mem[500+i]=c

def rol64_r16(R,dst,src,r,lr=None,hr=None):
 if r==0:
  if dst!=src: R.ai(dst,src,0)
  return
 if lr is None: R.ldi(13,50+r);lr=13
 if hr is None: R.ldi(14,114+r);hr=14
 R.sl(15,src,r);R.an(15,15,lr)
 R.sr(dst,src,64-r);R.an(dst,dst,hr)
 R.orr(dst,dst,15)

def apply_L_r16(R,sb,db):
 for x in range(5):
  R.ldi(x,sb+x)
  for y in (5,10,15,20): R.ldi(10,sb+x+y);R.xr(x,x,10)
 for x in range(5):
  rol64_r16(R,12,(x+1)%5,1,lr=5,hr=6);R.xr(7+x,(x+4)%5,12)
 for y in range(5):
  for x in range(5):
   idx=x+5*y;R.ldi(12,sb+idx);R.xr(12,12,7+x)
   rol64_r16(R,12,12,RHO[idx]);R.sti(db+PI_DST[idx],12)

def chi_iota_r16(R,sb,db,rd):
 for y in range(5):
  b=5*y
  for x in range(5): R.ldi(x,sb+b+x)
  for x in range(5):
   R.nt(10,(x+1)%5);R.an(10,10,(x+2)%5);R.xr(10,x,10)
   if y==0 and x==0 and rd is not None: R.ldi(11,178+rd);R.xr(10,10,11)
   R.sti(db+b+x,10)

def pack25(a):
 return [a[4*g]|(a[4*g+1]<<64)|(a[4*g+2]<<128)|(a[4*g+3]<<192) for g in range(6)]+[a[24]]

def pack4_r16(R,sbs,db):
 for l in range(25):
  R.ldi(0,sbs[0]+l)
  for k in (1,2,3): R.ldi(1,sbs[k]+l);R.sl(1,1,64*k);R.orr(0,0,1)
  R.sti(db+l,0)

def pack4_7w_r16(R,sbs,db):
 R.mi(12,M64)
 for g in range(6):
  for k in range(4): R.ldi(k,sbs[k]+g)
  for j in range(3):
   R.an(4,0,12);R.an(5,1,12);R.sl(5,5,64);R.orr(4,4,5)
   R.an(5,2,12);R.sl(5,5,128);R.orr(4,4,5);R.sl(5,3,192);R.orr(4,4,5)
   R.sti(db+4*g+j,4)
   for k in range(4): R.sr(k,k,64)
  R.sl(5,1,64);R.orr(0,0,5);R.sl(5,2,128);R.orr(0,0,5);R.sl(5,3,192);R.orr(0,0,5)
  R.sti(db+4*g+3,0)
 R.ldi(0,sbs[0]+6)
 for k in (1,2,3): R.ldi(1,sbs[k]+6);R.sl(1,1,64*k);R.orr(0,0,1)
 R.sti(db+24,0)

def run_r16_r2_filter(R,b1_4,core_b3):
 for k in range(4):
  p=pack25(b1_4[k])
  for g in range(7): R.mem[1000+k*7+g]=p[g]
 for l in range(25): R.mem[183+l]=lane_const(core_b3[l])
 R.ops=0
 pack4_7w_r16(R,(1000,1007,1014,1021),0)
 R.ldi(5,51);R.ldi(6,115)
 chi_iota_r16(R,0,25,1);apply_L_r16(R,25,0)
 chi_iota_r16(R,0,25,2);apply_L_r16(R,25,0)
 for y in range(5):
  b=5*y
  for x in range(5): R.ldi(x,b+x);R.ldi(12,183+b+x);R.xr(7+x,x,12)
  for x in range(5):
   x1,x2=(x+1)%5,(x+2)%5
   R.nt(12,x1);R.an(12,12,x2);R.xr(12,x,12)
   R.nt(13,7+x1);R.an(13,13,7+x2);R.xr(13,7+x,13)
   R.xr(12,12,13);R.sti(208+b+x,12)
 for x in range(5):
  R.ldi(x,208+x)
  for y in (5,10,15,20): R.ldi(10,208+x+y);R.xr(x,x,10)
 for x in range(5):
  rol64_r16(R,12,(x+1)%5,1,lr=5,hr=6);R.xr(7+x,(x+4)%5,12)
 for x in range(5):
  R.ldi(12,208+x+5*x);R.xr(12,12,7+x);rol64_r16(R,x,12,RHO[x+5*x])
 R.orr(7,0,1);R.orr(8,2,3);R.orr(7,7,8)
 R.nt(8,4);R.an(7,8,7)
 R.nt(8,2);R.an(8,0,8);R.orr(7,7,8)
 R.nt(8,3);R.an(8,1,8);R.orr(7,7,8)
 bads=[]
 for k in range(4):
  R.ldi(8,240+k);R.an(8,7,8);R.ne(9,8,0);R.br(9);bads.append(R.r[9])
 return bads,R.ops

def eval_poly_256(c_w,l_w,q_w,dw,e,g_out):
 out=0
 for lane in range(256):
  w=lane|(g_out<<8);val=(c_w>>e)&1;wm=w
  while wm:
   a=(wm&-wm).bit_length()-1;wm &= wm-1;val ^= (l_w[a]>>e)&1;wm2=wm
   while wm2:
    b=(wm2&-wm2).bit_length()-1;wm2 &= wm2-1;val ^= (q_w[a][b]>>e)&1
  if val: out |= 1<<lane
 return out

def run_wordram_audit(seed_hex):
 R=Reg16RAM(8192);setup_reg16(R)
 st_rng=int(seed_hex[:16],16) or 1
 def nxt64():
  nonlocal st_rng
  st_rng ^= (st_rng<<13)&M64;st_rng ^= st_rng>>7;st_rng ^= (st_rng<<17)&M64
  return st_rng
 R.mem[999]=st_rng;R.mem[260]=110;R.mem[261]=0
 ref_rng=st_rng
 ref_m1=[[0]*25 for _ in range(4)]
 for l in range(17):
  for k in range(4):
   ref_rng ^= (ref_rng<<13)&M64;ref_rng ^= ref_rng>>7;ref_rng ^= (ref_rng<<17)&M64
   ref_m1[k][l]=ref_rng
 R.ops=0;R.ldi(0,999);R.mi(1,M64)
 for l in range(17):
  R.mi(2,0)
  for k in range(4):
   R.sl(3,0,13);R.an(3,3,1);R.xr(0,0,3)
   R.sr(3,0,7);R.xr(0,0,3)
   R.sl(3,0,17);R.an(3,3,1);R.xr(0,0,3)
   if k==0: R.ai(2,0,0)
   else: R.sl(3,0,64*k);R.orr(2,2,3)
  R.sti(l,2)
 R.mi(2,0)
 for l in range(17,25): R.sti(l,2)
 R.sti(999,0);R.ldi(5,51);R.ldi(6,115)
 for rd in range(5): apply_L_r16(R,0,25);chi_iota_r16(R,25,0,rd)
 got5=[[(R.mem[l]>>(64*k))&M64 for l in range(25)] for k in range(4)]
 for k in range(4): assert got5[k]==keccak_p(ref_m1[k],5)
 for i in range(6): R.ldi(i,250+i)
 def pop64_r(rd):
  R.sr(12,rd,1);R.an(12,12,0);R.sub(rd,rd,12)
  R.sr(12,rd,2);R.an(12,12,1);R.an(rd,rd,1);R.add(rd,rd,12)
  R.sr(12,rd,4);R.add(rd,rd,12);R.an(rd,rd,2)
  R.sr(12,rd,8);R.add(rd,rd,12);R.sr(12,rd,16);R.add(rd,rd,12)
  R.sr(12,rd,32);R.add(rd,rd,12);R.an(rd,rd,3)
 R.ldi(7,17);R.ldi(12,22);R.xr(7,7,12);R.nt(7,7)
 R.ldi(8,18);R.ldi(12,23);R.xr(8,8,12);R.nt(8,8)
 R.ldi(9,19);R.ldi(12,24);R.xr(9,9,12);R.nt(9,9)
 rol64_r16(R,9,9,14);R.orr(7,7,9)
 R.ldi(9,16);R.sr(9,9,56);R.an(9,9,4);R.xr(9,9,5)
 R.ldi(12,21);R.sr(12,12,56);R.an(12,12,4);R.xr(9,9,12);R.nt(9,9);R.an(9,9,4)
 pop64_r(7);pop64_r(8);pop64_r(9);R.add(7,7,8);R.add(7,7,9)
 R.ldi(10,260);R.mi(13,200)
 for k in range(4):
  if k: R.sr(11,7,64*k);R.an(11,11,4)
  else: R.an(11,7,4)
  R.sub(11,13,11);R.lt(12,10,11);R.br(12)
 R.ldi(14,261);R.ai(14,14,1);R.sti(261,14);R.mi(15,384);R.lt(14,14,15);R.br(14)
 ops_m1=R.ops
 for k in range(4):
  sb2,sb3,sb4=(~(got5[k][17]^got5[k][22]))&M64,(~(got5[k][18]^got5[k][23]))&M64,(~(got5[k][19]^got5[k][24]))&M64
  su3=(~((0x86^((got5[k][16]>>56)&0xFF))^((got5[k][21]>>56)&0xFF)))&0xFF
  assert ((R.r[7]>>(64*k))&0xFF)==(sb2|rol64(sb4,14)).bit_count()+sb3.bit_count()+su3.bit_count()
 sts=[[nxt64() for _ in range(25)] for _ in range(4)]
 a1b=[nxt64() for _ in range(25)]
 for k in range(4):
  for l in range(25): R.mem[1000+k*25+l]=sts[k][l]
 for l in range(25): R.mem[1200+l]=lane_const(a1b[l])
 R.ops=0;pack4_r16(R,(1000,1025,1050,1075),0);R.ldi(5,51);R.ldi(6,115)
 apply_L_r16(R,0,25);chi_iota_r16(R,25,0,0)
 for l in range(25): R.ldi(10,l);R.ldi(11,1200+l);R.xr(10,10,11);R.sti(l,10)
 apply_L_r16(R,0,25);R.mi(1,M64)
 for l in range(25):
  R.ldi(0,25+l)
  for k in range(4):
   if k: R.sr(2,0,64*k);R.an(2,2,1)
   else: R.an(2,0,1)
   R.sti(1300+k*25+l,2)
 ops_1rl=R.ops
 for k in range(4):
  exp1=apply_L([x^y for x,y in zip(keccak_p(sts[k],1),a1b)])
  assert [R.mem[1300+k*25+l] for l in range(25)]==exp1
 cb3=[nxt64() for _ in range(25)]
 bads_vm,ops_r2=run_r16_r2_filter(R,sts,cb3)
 for k in range(4):
  b3k=apply_L(chi_iota(apply_L(chi_iota(sts[k],1)),2))
  a4d=[a^b for a,b in zip(chi_iota(b3k),chi_iota([b3k[l]^cb3[l] for l in range(25)]))]
  c4=[a4d[x]^a4d[x+5]^a4d[x+10]^a4d[x+15]^a4d[x+20] for x in range(5)]
  d4=[c4[(x+4)%5]^rol64(c4[(x+1)%5],1) for x in range(5)]
  b0,b1,b2,b3,b4=[rol64(a4d[x+5*x]^d4[x],RHO[x+5*x]) for x in range(5)]
  exp_bad=(((~b4&M64)&(b0|b1|b2|b3))|(b0&(~b2&M64))|(b1&(~b3&M64)))
  assert ((R.r[7]>>(64*k))&M64)==exp_bad and (bads_vm[k]==0)==(exp_bad==0)
 def audit_fes_16reg(ef,db=8,check_equiv=False):
  dw=8+db
  c_w=nxt64()&((1<<ef)-1)
  l_w=[nxt64()&((1<<ef)-1) for _ in range(dw)]
  q_w=[[0]*dw for _ in range(dw)]
  for a in range(dw):
   for b in range(a+1,dw): q_w[a][b]=q_w[b][a]=nxt64()&((1<<ef)-1)
  R.mem[1500]=c_w
  for a in range(dw): R.mem[1501+a]=l_w[a]
  for a in range(dw):
   for b in range(dw): R.mem[1540+a*24+b]=q_w[a][b]
  for e in range(ef):
   R.mem[2120+e]=sum(((l_w[a]>>e)&1)<<a for a in range(8))
   q28_e,pi=0,0
   for a in range(8):
    for b in range(a+1,8):
     if (q_w[a][b]>>e)&1: q28_e |= 1<<pi
     pi += 1
   R.mem[2136+e]=q28_e
   for bi in range(db):
    R.mem[2160+bi*16+e]=sum(((q_w[8+bi][a]>>e)&1)<<a for a in range(8))
  R.ops=0;R.mi(12,2500);R.mi(0,0)
  while True:
   R.ldi(14,1500);R.srr(14,14,0);R.ani(14,14,1);R.nb(8,14)
   R.ai(14,0,2120);R.ld(1,14)
   R.ani(14,1,15);R.ai(14,14,300);R.ld(15,14);R.xr(8,8,15)
   R.sr(14,1,4);R.ai(14,14,316);R.ld(15,14);R.xr(8,8,15)
   R.ai(14,0,2136);R.ld(1,14)
   for g in range(7):
    if g==0: R.ani(14,1,15)
    else: R.sr(14,1,4*g);R.ani(14,14,15)
    R.ai(14,14,360+(g<<4));R.ld(15,14);R.xr(8,8,15)
   R.st(12,8)
   for slot,(qa,qb) in ((4,(8,9)),(5,(8,10)),(6,(9,10))):
    R.ldi(14,1540+qa*24+qb);R.srr(14,14,0);R.ani(14,14,1);R.nb(15,14)
    R.ai(14,12,slot);R.st(14,15)
   R.mi(3,0);R.mi(4,1540+8*24);R.ai(6,0,2160);R.mi(7,3);R.mi(11,db)
   while True:
    R.ai(14,3,1509);R.ld(9,14);R.ne(14,3,0)
    if R.br(14): R.ai(14,3,7);R.add(14,4,14);R.ld(15,14);R.xr(9,9,15)
    R.srr(9,9,0);R.ani(9,9,1);R.nb(8,9)
    R.ld(1,6)
    R.ani(14,1,15);R.ai(14,14,300);R.ld(15,14);R.xr(8,8,15)
    R.sr(14,1,4);R.ai(14,14,316);R.ld(15,14);R.xr(8,8,15)
    R.lt(14,3,7)
    if R.br(14):
     R.ai(14,3,1);R.add(14,12,14);R.st(14,8)
    else:
     R.ai(14,3,4);R.add(14,12,14);R.st(14,8)
     R.sl(15,3,5);R.sl(14,3,4);R.add(14,14,15)
     R.sl(15,0,1);R.add(15,15,0);R.add(14,14,15);R.ai(14,14,3356)
     for kk in range(3):
      R.ai(15,4,8+kk);R.ld(15,15);R.srr(15,15,0);R.ani(15,15,1);R.nb(15,15)
      R.st(14,15);R.ai(14,14,1)
    R.ai(6,6,16);R.ai(4,4,24);R.ai(3,3,1);R.lt(14,3,11)
    if not R.br(14): break
   R.ai(12,12,24);R.ai(0,0,1);R.mi(15,ef);R.lt(14,0,15)
   if not R.br(14): break
  ops_init=R.ops
  def run_blk(blk):
   R.ops=0;R.mi(14,blk<<3);R.sti(264,14);R.ne(15,14,0)
   if R.br(15):
    R.ani(13,14,255);R.ne(15,13,0)
    if R.br(15): R.ai(15,13,500);R.ld(13,15)
    else: R.sr(15,14,8);R.ani(15,15,255);R.ai(15,15,500);R.ld(13,15);R.ai(13,13,8)
    R.ai(15,13,4);R.sti(260,15)
    R.ai(15,14,-1);R.an(14,14,15);R.ne(15,14,0)
    if R.br(15):
     R.ani(12,14,255);R.ne(15,12,0)
     if R.br(15): R.ai(15,12,500);R.ld(14,15)
     else: R.sr(15,14,8);R.ani(15,15,255);R.ai(15,15,500);R.ld(14,15);R.ai(14,14,8)
     R.ai(15,13,8);R.sl(12,15,4);R.sl(15,15,3);R.add(15,15,12)
     R.add(15,15,14);R.ai(15,15,1548);R.ld(15,15);R.sti(261,15)
    else: R.mi(15,0);R.sti(261,15)
    R.sl(12,13,5);R.sl(15,13,4);R.add(13,15,12);R.ai(13,13,3356)
    for bi in range(8): R.mi(bi,0)
    R.mi(12,2500);R.mi(14,2500+ef*24);R.sti(265,14)
    while True:
     R.ldi(14,260);R.add(14,12,14);R.ld(15,14)
     R.ldi(8,261);R.ani(9,8,1);R.nb(9,9);R.xr(15,15,9);R.st(14,15)
     R.sr(8,8,1);R.sti(261,8)
     R.ld(8,12);R.xr(8,8,15)
     R.ai(14,12,1);R.ld(9,14);R.ld(15,13);R.xr(9,9,15);R.ai(13,13,1)
     R.ai(14,14,1);R.ld(10,14);R.ld(15,13);R.xr(10,10,15);R.ai(13,13,1)
     R.ai(14,14,1);R.ld(11,14);R.ld(15,13);R.xr(11,11,15);R.st(14,11);R.ai(13,13,1)
     R.orr(0,0,8);R.xr(8,8,9);R.orr(1,1,8);R.xr(8,8,10);R.orr(2,2,8)
     R.ai(14,12,4);R.ld(15,14);R.xr(9,9,15);R.xr(8,8,9);R.orr(3,3,8)
     R.xr(8,8,11);R.orr(4,4,8)
     R.ai(14,12,5);R.ld(15,14);R.xr(9,9,15);R.xr(8,8,9);R.orr(5,5,8)
     R.ai(14,12,6);R.ld(15,14);R.xr(10,10,15);R.xr(8,8,10);R.orr(6,6,8)
     R.ai(14,12,4);R.ld(15,14);R.xr(9,9,15);R.xr(8,8,9);R.orr(7,7,8)
     R.st(12,8);R.ai(14,12,1);R.st(14,9);R.ai(14,14,1);R.st(14,10);R.ai(12,12,24)
     R.ldi(14,265);R.lt(14,12,14)
     if not R.br(14): break
   else:
    for bi in range(8): R.mi(bi,0)
    R.mi(12,2500);R.mi(14,2500+ef*24);R.sti(265,14)
    while True:
     R.ld(8,12);R.ai(14,12,1);R.ld(9,14);R.ai(14,14,1);R.ld(10,14);R.ai(14,14,1);R.ld(11,14)
     R.orr(0,0,8);R.xr(8,8,9);R.orr(1,1,8);R.xr(8,8,10);R.orr(2,2,8)
     R.ai(14,12,4);R.ld(15,14);R.xr(9,9,15);R.xr(8,8,9);R.orr(3,3,8)
     R.xr(8,8,11);R.orr(4,4,8)
     R.ai(14,12,5);R.ld(15,14);R.xr(9,9,15);R.xr(8,8,9);R.orr(5,5,8)
     R.ai(14,12,6);R.ld(15,14);R.xr(10,10,15);R.xr(8,8,10);R.orr(6,6,8)
     R.ai(14,12,4);R.ld(15,14);R.xr(9,9,15);R.xr(8,8,9);R.orr(7,7,8)
     R.st(12,8);R.ai(14,12,1);R.st(14,9);R.ai(14,14,1);R.st(14,10);R.ai(12,12,24)
     R.ldi(14,265);R.lt(14,12,14)
     if not R.br(14): break
   R.an(8,0,1);R.an(9,2,3);R.an(10,4,5);R.an(11,6,7)
   R.an(8,8,9);R.an(10,10,11);R.an(14,8,10)
   R.nt(14,14);R.ne(15,14,0);R.br(15)
   R.ldi(14,264);R.ai(14,14,8);R.mi(15,1<<db);R.lt(15,14,15);R.br(15)
   return R.ops
  op0=run_blk(0)
  if db<3: return ops_init,op0 / 8
  max_blk_ops=op0
  for blk in range(4):
   op=op0 if blk==0 else run_blk(blk)
   if op>max_blk_ops: max_blk_ops=op
   if check_equiv:
    for bi in range(8):
     step=blk*8+bi;g_out=step^(step>>1);exp=0
     for e in range(ef): exp |= eval_poly_256(c_w,l_w,q_w,dw,e,g_out)
     assert R.r[bi]==exp
  op96=run_blk(96)
  if op96>max_blk_ops: max_blk_ops=op96
  return ops_init,max_blk_ops / 8
 init_11_1,bg11_1=audit_fes_16reg(11,1,check_equiv=False)
 init_14_2,bg14_2=audit_fes_16reg(14,2,check_equiv=False)
 init_11_10,bg11=audit_fes_16reg(11,10,check_equiv=True)
 _,bg12=audit_fes_16reg(12,10,check_equiv=False)
 _,bg13=audit_fes_16reg(13,10,check_equiv=False)
 init_14_10,bg14=audit_fes_16reg(14,10,check_equiv=True)
 init_11_14,_=audit_fes_16reg(11,14,check_equiv=False)
 init_14_14,_=audit_fes_16reg(14,14,check_equiv=False)
 R.ops=0
 for bi in range(8): R.sti(5000+bi,bi)
 for bi in range(8): R.ldi(14,5000+bi);R.nt(14,14);R.ne(15,14,0);R.br(15)
 ops_scan=R.ops
 def run_ctz256_body():
  R.mi(13,0);R.mi(12,M64)
  for w in range(4):
   if w==0: R.an(11,14,12)
   elif w<3: R.sr(11,14,64*w);R.an(11,11,12)
   else: R.sr(11,14,192)
   R.ne(10,11,0)
   if R.br(10):
    R.ani(10,11,0xFFFFFFFF);R.ne(10,10,0)
    if not R.br(10): R.sr(11,11,32);R.ai(13,13,32)
    R.ani(10,11,0xFFFF);R.ne(10,10,0)
    if not R.br(10): R.sr(11,11,16);R.ai(13,13,16)
    R.ani(10,11,0xFF);R.ne(10,10,0)
    if not R.br(10): R.sr(11,11,8);R.ai(13,13,8)
    R.ani(10,11,0xFF);R.ai(10,10,500);R.ld(10,10);R.add(13,13,10);R.ai(13,13,64*w);break
 R.mi(14,1<<255);R.ops=0;run_ctz256_body()
 assert R.r[13]==255
 ops_ctz256=R.ops
 dB1_U=[[nxt64() for _ in range(25)] for _ in range(32)]
 B1_y=[nxt64() for _ in range(25)]
 for a in range(32):
  p=pack25(dB1_U[a])
  for g in range(7): R.mem[4200+7*a+g]=p[g]
 p_by=pack25(B1_y)
 for g in range(7): R.mem[4800+g]=p_by[g]
 nr_p_t,dw_t=4,22
 pmasks_t=[nxt64()&15 for _ in range(dw_t)]
 rhs_m_t=nxt64()&15
 for p_i in range(nr_p_t): R.mem[4830+p_i]=4200+7*p_i
 for a in range(dw_t): R.mem[4840+a]=4200+7*(4+a);R.mem[4870+a]=7*pmasks_t[a]
 R.mem[4900]=7*rhs_m_t;R.mem[4901]=nr_p_t;R.mem[4902]=dw_t
 meta_base=[(nxt64()&((1<<64)-1))]+[nxt64()|(nxt64()<<64)|(nxt64()<<128)|(nxt64()<<192) for _ in range(3)]
 for m_i in range(4): R.mem[4910+m_i]=meta_base[m_i]
 snap_ptrs=list(R.mem[4830:4903])
 R.ops=0;R.mi(0,0);R.mi(1,4450);R.mi(2,4457)
 while True:
  R.lt(14,1,2)
  if not R.br(14): break
  R.st(1,0);R.ai(1,1,1)
 R.mi(0,0);R.ldi(1,4901);R.mi(2,7)
 while True:
  R.lt(14,0,1)
  if not R.br(14): break
  R.ai(4,0,4830);R.ld(4,4)
  for g in range(7):
   R.ld(8+g,4)
   if g<6: R.ai(4,4,1)
  R.mi(4,4450);R.add(5,4,2);R.ai(6,5,0)
  while True:
   R.lt(15,4,6)
   if not R.br(15): break
   for g in range(7): R.ld(7,4);R.xr(7,7,8+g);R.st(5,7);R.ai(4,4,1);R.ai(5,5,1)
  R.add(2,2,2);R.ai(0,0,1)
 R.mi(0,4800);R.ldi(1,4900);R.ai(1,1,4450);R.mi(2,4807);R.mi(4,4814)
 while True:
  R.lt(14,2,4)
  if not R.br(14): break
  R.ld(5,0);R.ld(6,1);R.xr(5,5,6);R.st(2,5);R.ai(0,0,1);R.ai(1,1,1);R.ai(2,2,1)
 R.mi(0,0);R.ldi(1,4902);R.mi(2,4570)
 while True:
  R.lt(14,0,1)
  if not R.br(14): break
  R.ai(4,0,4840);R.ld(4,4);R.ai(5,0,4870);R.ld(5,5);R.ai(5,5,4450)
  for g in range(7):
   R.ld(6,4);R.ld(7,5);R.xr(6,6,7);R.st(2,6);R.ai(2,2,1)
   if g<6: R.ai(4,4,1);R.ai(5,5,1)
  R.ai(0,0,1)
 ops_b1_build4=R.ops
 ref_P=[[0]*25 for _ in range(16)]
 for mk in range(16):
  for p_i in range(4):
   if (mk>>p_i)&1:
    for l in range(25): ref_P[mk][l] ^= dB1_U[p_i][l]
 ref_w0=[B1_y[l]^ref_P[rhs_m_t][l] for l in range(25)]
 assert [R.mem[4807+g] for g in range(7)]==pack25(ref_w0)
 for a in range(dw_t):
  ref_wa=[dB1_U[4+a][l]^ref_P[pmasks_t[a]][l] for l in range(25)]
  assert [R.mem[4570+7*a+g] for g in range(7)]==pack25(ref_wa)
 def gray_inv(g):
  s=g;m=g>>1
  while m: s ^= m;m >>= 1
  return s
 def run_r2_hit_full(w_val):
  lane_t,g_out_t=w_val&255,w_val>>8
  R.mem[5013]=1<<lane_t
  R.mem[5014]=gray_inv(g_out_t)
  R.ops=0
  R.ldi(9,5014);R.sr(10,9,1);R.xr(9,9,10);R.sl(9,9,8)
  R.ldi(14,5013);run_ctz256_body()
  R.orr(0,13,9);R.ai(3,0,0)
  R.ai(10,14,-1);R.an(14,14,10);R.sti(5013,14);R.ne(15,14,0);R.br(15)
  for g in range(7): R.ldi(8+g,4807+g)
  R.mi(4,4570)
  if R.br(0):
   while True:
    R.ani(6,0,1)
    if R.br(6):
     for g in range(7): R.ld(7,4);R.xr(8+g,8+g,7);R.ai(4,4,1)
    else:
     R.ai(4,4,7)
    R.sr(0,0,1)
    if not R.br(0): break
  R.ldi(1,5010)
  for g in range(7): R.st(1,8+g);R.ai(1,1,1)
  R.sti(5010,1)
  R.ldi(7,4910);R.sl(6,3,64);R.orr(7,7,6)
  R.ldi(1,5011);R.st(1,7);R.ai(1,1,1)
  for m_i in range(1,4): R.ldi(7,4910+m_i);R.st(1,7);R.ai(1,1,1)
  R.sti(5011,1)
  R.ldi(1,5012);R.ai(1,1,1);R.sti(5012,1);R.ne(2,1,4);R.br(2)
  return R.ops
 R.mem[5010]=4950;R.mem[5011]=4980;R.mem[5012]=0
 op_w9=run_r2_hit_full((1<<21)|255)
 op_w10=run_r2_hit_full((1<<21)|(1<<8)|255)
 dw_bit=op_w10-op_w9
 fix_hit=op_w9-9*dw_bit
 for wt in (0,1,255,1<<21,(1<<21)|128,(1<<21)|255,0x208080,0x2AA555,(1<<22)-1):
  R.mem[5010]=4950;R.mem[5011]=4980;R.mem[5012]=0
  assert run_r2_hit_full(wt)<=220+22*wt.bit_count()
 R.mem[5010]=4950;R.mem[5011]=4980;R.mem[5012]=0
 w_batch=(0x2AA555,0x155AA0,(1<<21)|255,0x003C07)
 exp_b1_batch=[]
 for sl_i,wt in enumerate(w_batch):
  op_sl=run_r2_hit_full(wt)
  assert op_sl<=220+22*wt.bit_count()
  exp_b1=list(ref_w0)
  for a in range(dw_t):
   if (wt>>a)&1:
    for l in range(25): exp_b1[l] ^= dB1_U[4+a][l]^ref_P[pmasks_t[a]][l]
  exp_b1_batch.append(exp_b1)
  assert [R.mem[4950+7*sl_i+g] for g in range(7)]==pack25(exp_b1)
  assert R.mem[4980+4*sl_i]==(meta_base[0]|(wt<<64))
  assert [R.mem[4980+4*sl_i+m_i] for m_i in range(1,4)]==meta_base[1:4]
 assert R.mem[5010]==4978 and R.mem[5011]==4996 and R.mem[5012]==4
 assert list(R.mem[4830:4903])==snap_ptrs
 pack4_7w_r16(R,(4950,4957,4964,4971),0)
 for l in range(25):
  assert R.mem[l]==(exp_b1_batch[0][l]|(exp_b1_batch[1][l]<<64)|(exp_b1_batch[2][l]<<128)|(exp_b1_batch[3][l]<<192))
 cmasks=[[nxt64() for _ in range(25)] for _ in range(4)]
 for l in range(25):
  R.mem[1000+l]=sts[0][l]|(sts[1][l]<<64)|(sts[2][l]<<128)|(sts[3][l]<<192)
  R.mem[1025+l]=lane_const(a1b[l])
 for ci in range(4):
  for l in range(25): R.mem[1100+25*ci+l]=lane_const(cmasks[ci][l])
 R.ops=0
 for l in range(25): R.ldi(0,1000+l);R.ldi(1,1025+l);R.xr(0,0,1);R.sti(1050+l,0)
 for ci in range(4):
  R.mi(0,0)
  for l in range(25): R.ldi(1,1050+l);R.ldi(2,1100+25*ci+l);R.an(1,1,2);R.xr(0,0,1)
  for si,sh in enumerate((32,16,8,4,2,1)):
   R.sr(1,0,sh);R.xr(0,0,1);R.ldi(2,270+si);R.an(0,0,2)
  for k in range(4):
   if k: R.sr(1,0,64*k);R.ani(1,1,1)
   else: R.ani(1,0,1)
   R.sti(1200+4*ci+k,1)
 ops_cm4=R.ops
 for ci in range(4):
  for k in range(4):
   acc=0
   for l in range(25): acc ^= (sts[k][l]^a1b[l])&cmasks[ci][l]
   assert R.mem[1200+4*ci+k]==(acc.bit_count()&1)
 assert ops_m1<=3200 and ops_1rl<=1500 and ops_r2<=1650
 assert init_11_1<=60*11*2 and init_14_2<=60*14*3
 assert init_11_10<=60*11*11 and init_14_10<=60*14*11
 assert init_11_14<=60*11*15 and init_14_14<=60*14*15
 assert bg11_1<=96.0 and bg14_2<=120.0
 assert bg11<=96.0 and bg12<=104.0 and bg13<=112.0 and bg14<=120.0
 assert ops_scan<=48 and ops_ctz256<=45
 assert ops_b1_build4<=400+36*16+48*22
 assert fix_hit<=220 and dw_bit<=22 and ops_cm4<=256*4
 init_max_r=max(init_11_1 / (60*11*2),init_14_2 / (60*14*3),init_11_10 / (60*11*11),
                   init_14_10 / (60*14*11),init_11_14 / (60*11*15),init_14_14 / (60*14*15))
 return R,{
  "ops_m1_4w": ops_m1, "ops_1rl_4w": ops_1rl, "ops_r2_4w": ops_r2,
  "init_e14_db14": init_14_14, "init_max_ratio": round(init_max_r, 4),
  "bg8_e11": round(bg11, 3), "bg8_e12": round(bg12, 3),
  "bg8_e13": round(bg13, 3), "bg8_e14": round(bg14, 3),
  "ops_scan": ops_scan, "ops_ctz256": ops_ctz256,
  "b1_build4": ops_b1_build4, "hit_fix": fix_hit, "hit_per_w": dw_bit, "cmask_4m": ops_cm4,
 }

def clopper_pearson_ci(k,n,alpha):
 comb=[math.comb(n,i) for i in range(n+1)]
 lo,hi=0.0,1.0
 for _ in range(60):
  mid=0.5*(lo+hi);q=1.0-mid
  if sum(comb[i]*(mid ** i)*(q ** (n-i)) for i in range(k,n+1))<alpha / 2.0: lo=mid
  else: hi=mid
 lb,lo,hi=lo,0.0,1.0
 for _ in range(60):
  mid=0.5*(lo+hi);q=1.0-mid
  if sum(comb[i]*(mid ** i)*(q ** (n-i)) for i in range(0,k+1))>alpha / 2.0: lo=mid
  else: hi=mid
 return lb,hi

def verify_algebraic_lemmas_and_stats():
 valid=[]
 for m in range(32):
  exact=any(((CHI5[v]^CHI5[v^m])&0x0F)==0 for v in range(32))
  b0,b1,b2,b3,b4=[(m>>i)&1 for i in range(5)]
  bad=((1-b4)&(b0|b1|b2|b3))|(b0&(1-b2))|(b1&(1-b3))
  assert (bad==0)==exact
  if exact:
   valid.append(m)
   outs={CHI5[v]^CHI5[v^m] for v in range(32)}
   assert VL002_WT[m]==(len(outs)-1).bit_length()
  else:
   assert VL002_WT[m]==-1
 assert valid==[0,16,20,21,24,26,28,29,30,31]
 kb10=((2,8,16),(4,16,1),(8,1,2),(16,2,4),(1,4,8),
     (2,16,12),(1,4,24),(4,16,3),(2,8,17),(1,8,6))
 for m0,m1,m2 in kb10:
  for cs in range(8):
   pts=[b for b in range(32) if (((b&m0).bit_count()&1)|(((b&m1).bit_count()&1)<<1) |
                   (((b&m2).bit_count()&1)<<2))==cs]
   assert len(pts)==4 and (CHI5[pts[0]]^CHI5[pts[1]]^CHI5[pts[2]]^CHI5[pts[3]])==0
 w2_cnt=0
 for din in range(1,32):
  if len({CHI5[v]^CHI5[v^din] for v in range(32)})!=4: continue
  w2_cnt += 1
  K=[u for u in range(32) if all((((din>>((x+1)%5))&1)&((u>>((x+2)%5))&1)) ^
                                     (((u>>((x+1)%5))&1)&((din>>((x+2)%5))&1))==0 for x in range(5))]
  assert len(K)==8
  kills=[m for m in range(1,32) if sum(1 for u in K if ((u&m).bit_count()&1)==0)==4 and
             all((((a>>((x+1)%5))&1)&((b>>((x+2)%5))&1)) ^
                 (((b>>((x+1)%5))&1)&((a>>((x+2)%5))&1))==0
                 for a in K if ((a&m).bit_count()&1)==0
                 for b in K if ((b&m).bit_count()&1)==0 for x in range(5))]
  assert len(kills)>=1
 lb99,ub99=clopper_pearson_ci(277,600,0.01)
 lb95,ub95=clopper_pearson_ci(277,600,0.05)
 t_log2=math.log2(160000)
 assert lb99>0.4088 and ub99<0.5151 and lb99>0.40>0.39 and t_log2<17.28772 and abs(t_log2-17.287712380)<1e-6
 return {
  "can_collide_valid_cnt": len(valid), "kb10_verified": len(kb10), "w2_inputs_verified": w2_cnt,
  "cp99_lb": round(lb99, 6), "cp99_ub": round(ub99, 6), "cp95_lb": round(lb95, 6), "cp95_ub": round(ub95, 6),
  "claimed_time_log2": 17.28772,
 }

def main():
 req=json.loads(sys.stdin.read())
 exp_id, trials = req["experiment_id"], req["trials"]
 disc=stage_p_discover()
 subspaces=load_subspaces()
 out_trials=[]
 if exp_id == "r5-stage-e-fes-collision":
  for tr in trials:
   idx, seed = tr["trial"], tr["seed"]
   if idx<len(subspaces):
    res=solve_subspace_fes(subspaces[idx],seed,disc)
    assert res is not None
    ma,mb,wb,r2h,ush=res
    s_id,m,dw,eqs,*_=subspaces[idx]
    out_trials.append({
     "trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(),
     "observations": {"seed_id": s_id, "m": m, "dw": dw, "e_rem": len(eqs),
                           "r2_hits": r2h, "u_shift": ush, "w_found": wb},
    })
   else:
    out_trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None})
 elif exp_id == "r5-stage-p-zero-advice":
  for tr in trials:
   idx, seed = tr["trial"], tr["seed"]
   if idx==0:
    st_r=int(seed[:16],16) or 1
    A_rand=[]
    for _ in range(25):
     st_r ^= (st_r<<13)&M64;st_r ^= st_r>>7;st_r ^= (st_r<<17)&M64;A_rand.append(st_r)
    C=[A_rand[x]^A_rand[x+5]^A_rand[x+10]^A_rand[x+15]^A_rand[x+20] for x in range(5)]
    D=[C[(x+4)%5]^rol64(C[(x+1)%5],1) for x in range(5)]
    T_A=[A_rand[x+5*y]^D[x] for y in range(5) for x in range(5)]
    Ct=[T_A[x]^T_A[x+5]^T_A[x+10]^T_A[x+15]^T_A[x+20] for x in range(5)]
    invc, C_rec = disc["invc"], [0] * 5
    for x in range(5):
     for z in range(64):
      if (Ct[x]>>z)&1:
       for t in range(5): C_rec[t] ^= rol64(invc[(t-x)%5],z)
    D_rec=[C_rec[(x+4)%5]^rol64(C_rec[(x+1)%5],1) for x in range(5)]
    assert [T_A[x+5*y]^D_rec[x] for y in range(5) for x in range(5)]==A_rand
    assert disc["w3"] == 19 and disc["min_w1"] == 127 and disc["es"] == (6, 57, 14, 71, 41)
    assert disc["m9_mask"] == 0xea2049 and disc["m9_codim"] == 51 and disc["n_ext"] == 6
    res=solve_subspace_fes(subspaces[0],seed,disc)
    assert res is not None
    ma,mb,wb,r2h,_=res
    out_trials.append({
     "trial": 0, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(),
     "observations": {"theta_inv_exact": True, "core_rank_0idx": disc["rank"], "core_w3": disc["w3"],
                           "core_min_w1": disc["min_w1"], "m9_codim": disc["m9_codim"],
                           "n_ext_cands": disc["n_ext"], "n_hull_cands": disc["n_cands"], "r2_hits": r2h, "w_found": wb},
    })
   else:
    out_trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None})
 elif exp_id == "r5-wordram256-kernel-audit":
  for tr in trials:
   idx, seed = tr["trial"], tr["seed"]
   if idx==0:
    R,obs=run_wordram_audit(seed)
    def vm_filter(b1_4,core_b3):
     bads,ops=run_r16_r2_filter(R,b1_4,core_b3)
     assert ops<=1650
     return bads
    res=solve_subspace_fes(subspaces[1],seed,disc,ram_filter=vm_filter)
    assert res is not None
    ma,mb,_,r2h,_=res
    obs["vm_r2_hits_checked"] = r2h
    out_trials.append({"trial": 0, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": obs})
   else:
    out_trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None})
 elif exp_id == "r5-algebraic-lemmas-and-stats":
  for tr in trials:
   idx, seed = tr["trial"], tr["seed"]
   if idx==0:
    obs=verify_algebraic_lemmas_and_stats()
    res=solve_subspace_fes(subspaces[2],seed,disc)
    assert res is not None
    ma,mb,_,r2h,_=res
    obs["r2_hits"] = r2h
    out_trials.append({"trial": 0, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": obs})
   else:
    out_trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None})
 else:
  raise ValueError(f"unknown experiment_id: {exp_id}")
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
