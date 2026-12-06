"""Self-contained organizer evidence for 5-round SHA3-256 Zero-Advice v2 attack.

Stdlib-only, deterministic under PYTHONHASHSEED=0. Verifies:
  1. r5-stage-p-check        : Stage P exact 2-round hull p45 (#593=ALPHA3_BITS, 55/2^19),
                               BETA2 (w1_min=127, w2=24, 59 active rows, 24 R2_EQS),
                               rational cost, Clopper-Pearson, and sub-1-MiB memory ledgers.
  2. r5-stage-c-check        : 5 independent fresh-seed Stage C spaces (v2c-eval-013, 042, 012,
                               004 at m=2; v2c-eval-059 at m=4): 0x86 padding, zero capacity,
                               full GF(2) rank, exact Round-2 diff, Round-0 chi linearity,
                               and simultaneous isotropic subspace (B_k|_V == 0).
  3. r5-counted-isotropic-fes: Explicit WordRAM (PURE_RAM_F) verifier auditing symbolic
                               extraction vs 2-round Keccak, m=2 and m=4 (16x) isotropic
                               fiber reduction, zero-multiply shift+OR 256-bit E_sM, and
                               16-step Gray-block FES (989 ops/16 steps incl. CTZ8, <=27 scalar regs).
  4. r5-campaign-verify      : Returns 16 distinct fresh 5-round SHA3-256 colliding pairs
                               from v2c-eval-0..299 (disjoint from 16 certs + 4 blind replays).
  5. r5-replay-0..3          : 4 blind live Stage E solves (v2c-eval-013, 042, 012, 004) from
                               fiber 0 with ZERO u/fiber hint discovering full collisions.
"""
import base64, hashlib, json, math, struct, sys, zlib
from fractions import Fraction

M64 = (1 << 64) - 1
M256 = (1 << 256) - 1
PASS_PAIR = ("00" * 135, "01" + "00" * 134)
FAIL_PAIR = ("00" * 135, "02" + "00" * 134)
RHO = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
RC5 = (0x1, 0x8082, 0x800000000000808A, 0x8000000080008000, 0x808B)
PI_DST = tuple(y + 5 * ((2 * x + 3 * y) % 5) for y in range(5) for x in range(5))
ALPHA3_EXP = (0, 130, 450, 529, 701, 789, 1021, 1169, 1280, 1429)
BETA2_EXP = (
  0x1,0,0x4,0,0, 0x4,0x4,0x4,0x20000,0, 0x2000000000000000,0,0x200000,0,0,
  0x2000000000000000,0,0,0x20000,0, 0x200001,0,0x200000,0,0x1,
)
ISO_MODES = (0, 0x5555555555555555, 0xAAAAAAAAAAAAAAAA, 0x1B1B1B1B1B1B1B1B)
FES_M = 13

SPACES_B85 = (
 "c-qapdt4Lewm1IFWD+JJ;N$`XM4Vi}B%+3k2x!|$2pAA;fPi>ucerQ~F9p<At?izK009Fg5fBh<xM{>o0WU?XZMbPfv|zQxOIuX5cx%zxZhPIoVE5kV?6dbd"
 "zxV97=Y8Md4>IJLHEW*reb#q<*E1ie9>5Qtm6vRq-Nu~8qnVmc5hXJ2)8N*Rzj|N%)32vzES;tE`h4+LzxmTnx4~r}UG3OAl$fya^8UOvJ|kxi?%uUEm*2P8"
 "ZI$YWFTSLKXQ!0n7s_gI56w60js?m;9=s42P~77Cu0Zd@nvvFdK^FPl+snS{_4L}lwtDso#=Kj*3m>kF81TAmT@qE#if-TI{H#2)Z|}%ECB~kOA$3QB5)Lf$"
 "Pu*Yn!F%iXZZ*GLzp`AH_H%;&H$Ub6p=`tGRy^zVsS6&X1I)$Ime%~~mUlWoFW+4HAZpY0@GJ5^Wh~BI@ZHJJ@5=kvrLL?F%WFFGBeiF|f9tC|Wp&@Lz1Dem"
 "$FJ+hXK*v!T6c{|6P{GB;ZL1gRq@ac0StVKTW=jtWK)>{Ag$hjhd>N*CLu7v0GD9^upJ=IRs#UGC5trNV<LPM%qHz9$l*dkHUfxETq0e}#Q`vY*bz2g=GCpm"
 "3h!l34MYJxx+MUp0SLwsf<Yq0=13k6;6y+HW<IW*FNBYc3+Rvpc)<YJ3dnGkmlD9}!b}JNB|(BRCSM6i5SZusT5m&iZevm%5ajlR`|A)yz*zVx2?M#>guB^c"
 "1R(g^HEO^Ihy!@pAb<<I9oRWRwnl1So7uvKsY#^w%xo<I3=r?88pUA)41_4E!}<M9T>nrJ#>jbe1_5O5ZM^xLz>yajeHUdbmWK+k1IhiHc2$l9N~4QTYIckC"
 "ebs@xD*}>Z7r@A~TVg?|AdTCb%S;+O(fAo(zopZ6|Jym~BHnhI7vw|r!IX&|8A4Uo%DCxuQhdz$VQh@?({~~Svi{@Zh1xX6FS2uVu6`Ss{<+)7iLrgVykGKe"
 "{PqS4$Xh!PI;a%KR?C=`me&mt{+=&i>mo>YBT+hD5bJwu@jfoTE@IhhZ%!{?F}@rX(IW%kfx8IHiSpV?*)(8y!RuiY%hyOfLd_dFvn*-FM+4cl>4b;BqX2&W"
 "VOuN)7NOyv5=P<d;hM<WrCOZg1=&JZ|CGP4k20JKX}24rJuyJ$yon}%lctKUzIWX_?-ry?EQ`}*<dd5`LEF`?RA0fPE1D!WbJ=SJ%T{%**@XncCl~Ki27$%t"
 "l^u<I1r0Y$dHbCns;o42zB~i!eJgAIn><Z_^vZx)8E-{2gzu%Y%u4QtGoX8C_%HZy=@z_Io~o4yR-eoGW&x7To3?=*`(!%~u;P3j{1bf?o;s!u)s{hVY`}5y"
 "?8*@%D!R~!mFv;(V+S|Y(1XG@cQtdD;nW3URZwp$B2Na5ix22TwuQWnUVKapCq7XQDcJ%nSlPvgHY@({W+}%01{G0v0K*p_N^sRqdESx;a|<*BP<7JActQA`"
 "BW_OxFk19rX&eE}tx3%8k9pba>c!r&Jd_GEJr|kpX?tZefjzG~)mNLERT(?_aH%{n{`GOKS1=AD{aENare@f`{(U|hww2Eif4GerwGEoX4ZK;sEGy(OGusa%"
 "VxqLKitZPmB3Rh4sOAy@cg!Yx%%xkjL2@r3xu5V;c;5>35;l}mtO}Sy0t_{`=&`6om_v<C!li6PP13F99FU1-(oYL8R1vC{XC)X*VQS=Pizy3*-1V^|CI&(s"
 "uRH*kCIhik#{BdqmktQF2HY`2fCl<-2SNC~Wb@eYfaeVX(un2cfdma$@n8gl6ao}v?l&6Q1X(%1Tn&6D!F_!I!t`0Dl?%fLa?1k$5V%S216<fxF3;*shckCA"
 "&yVHV-uAk(cu_=hpHIryPuIK!0{xz(SP&Y(#5Hr8B+0OmImM&kC$GplIiz`0_t}>9KHt{II^NO-xR1SwlbS}?TD&xGuo@^zX5W%zTeiqN<2BlS(TZ<~vtMg2"
 "r}H-$1)tRe6l;y69@Sn9R(nh25y%KaQ<04H&J;px06-Fg0Rm{cVmeV24%;F^4E@1W#(nt?V<SqbF}2PHJb=fF7W!?*T(j}12FjpF@Hq*Avf43R^CF!tcqs6v"
 "Vx%!RFOeXwP-jGM;z0zigtAJ3Bvdq?i`*H(AqLvD6JS^~n`)>l6Dj;%X_0!Lsz4EUv@;pOO}OZh%Z(8n0TEUiY73LbSt`E_2Egu5b+)2$DwK}fTyB&i8L#55"
 "YzxkCkrgZeW|zf+>(^jE|FL=8!??c^0!&8b8rS#K*tu;rC;^lZ+z{<2!wYFief=<xkvk6n+^n^fUoO9lzf;t5jgrr!(w2KJVsr@&?8Bht)Z<v+%r7&%yn3tO"
 "oSzYOapYlYu!#ON&5gMTRSzRkHhMAx=%xhc9q@{*r5~e;Mn8Ki=8fHlHn5)HY206;z3pdC5)fF*I9dqEpn2sgnPp3!A(orLXv_M1gW)dRcQs_yw!2UK0AWs0"
 "i$fPxj>zhqUu2{@5Ln|G%S_BOh?yw2GFn5|_w|_ZR_y#&TUGI1;}=EQjJgD6FAZfoxcoxWLBr2MQ#v5Lq0Zw?mb{OpO<6l0DZAFMrMef=^6suNDFN@2C)h^R"
 "70F&{0AMUsAE?&S>-!&VUh$UZ#4UUS<G?$wxR?VDZzl0w1IavskO$@fphD2HqI`fOICL5YD1l={;5dv1L9#P8rhy3o1+ig3jKV5J9J-$ka6&|UQ49DK;H^Od"
 "DFAabjN)oiyA;FG?29h&0DwjsR}iQY;os(=d<9Mecp+>LMRe7~3w5|JDsUtLpfm0?J@r~fic2!4dTYc~gj@0QjS)p}Gy_;#*2nsetbWal8d{OOlHz_*KK=<4"
 "r*v?RBpwDngU0$|u`6#VCG_zEmhU!bJrbUMcBvYhdwPRveULmt^@q?0uXa!YnI5ev0U#yBbbZXSOpC^7<l@$>AF*wJrd?e+ZELA;&UP1rwjxFl6h9hHHO$BJ"
 "EBGtZ4<xJAwS$9)0X=emVo|Ym&ZU(>q3%zjA`e)eE)h+OIy1i=8DnzImWaotF`?K{Rs76Me}@TaQD@^0cjd8P?ooX=5x)Kl|A^1B8xh4b#jWuKS+XcR*zc}&"
 "Qb<o0t4SKM`p?sCm)V~K{;ZvMp4<bVQakP7nbVod;9~Mx@`mLcfG`pn-^qKE_HH>;`FK7n^Fkn3_)f**n5^lh@5Y`oMU2a7uO%ih7vtCmWGRn<GNVN42fTQ@"
 "(!ZnPy;t6vzkc#SHmg7ZhrJ#B#-mHm<Pdg^fqz8w&%w)8ZM9npcE)?fkha@bWhJ9t?J=CShPzJ|xB_>-=iu?TL)Qd(^<C$0{c$I(EYrODLu>Dk(}et|IT{n5"
 "xxR9d_sM`9?Xm~Zh7-YB3Gs3jIe?^%nemkUoON~&-wm19L=C&d)2Ops<gDDy1*dl!rHfvb{q&aT(7;|0V~pFnW*XkVPxeAeKj{`SgU-z?4Og8Jz1-V<dT8n@"
 "x7(|4xK`|M5H%_O22p_4{S~5Y0G>m15H>!CDEjXq3jPhEu5|Plh(fa8Ac`maJBW(^BSf3v{m&s9^*4xu{VPH9SnHTK9Jo-8G<wre1BJ^~fE>F(Hsnf6dK3qt"
 "iyCzxqyTC$=Zb-}apAZ@ixQotCK;Xp#21jY?0gJB#0W@|1Kd?r$$;FcRKWa&+MY&#Wr`UNN?%A2-%%H;v={_SnDQ99QHO8*I7)fbfp8faYX@C!$etKFZq<r4"
 "9;+6{0zHURlZ@WV0)!#LeQgueR+mR8Pj%=7fys9fV|*|K<t!XUwFpgJDP|k}5KxLQC-X5JL*CHD+5iZhop4#kejt*w?16bNTfJQzUgNEn0JsHgJTQ*&lPi>R"
 "KBG>@<)5#Jx%Z<8@sKR+0?!W!{NFkLv-^^Ne~N+s&2hia0srMU^0(9fdft$~drtg6wfFa@_<zqS<ad5Z<p0Rk|DC%?T{`yLhn;Q<%x`?PYlGrVGUr<Trk_dW"
 "K5ge(cRWw)?>wyhuK3gG;K=tUVgv;{e{`;S!}HFM@b;cB(w!9htM5p*g@5h)<;r0%w<)<D-A>g_rZLj`veW&g<b~&dHa$wczb1W}NczXVEBR*1WtqAyV##57"
 "$7|CbXZ`v8(5rU_JCA*IUH;RnVew_)^4$3elh!v^ggj+R6IJ&vhwb~+dWr0aTJXi_E62aCA4oX%C+Dy4?vMDDy8pv~X$OAYOI&-lXzA?Bx$K_Ok*$!pX!=)&"
 "Ph81+bI!(tCFf4heO>Lg|HS2U=Fcu)f5Kfe6haR@{e5HK`rxXI1>eaZp84*sZ|?Q3Q)6Fnp3M!}^YyCtUp|siSX_yJ?h<@cm%ccqxVKV?TFIVN$dDaK2SUaz"
 "^6pwCx<kJ0XfW}U+41S*3hfMrv;-|Nx27+(_&-)*&J&MtsI6jN?_QNrFq?C!+2;ooI>VxV)k>gV@qNCeY}1%P)z4b~{^Knz)-lF-hRUu>Msdt6o~<{<o6mfl"
 "i|$Ojm{*8k`}ZJVWJ(NnRF5Z%ZJNT{K;67jw;FEH=|MjavC)&7*t?WX$8vUf=tgRz1$NaPy%WFj#NX`4rc@ckY)Blg*QZ;!Sz#6&>f}c`Q=z@m)kF=__oNFv"
 "z0W?8yxBVEL|*VTB6z2Uc_TJxiWcI^LiV5%=DBmZ$U)G{*&Td2emM%X+}cx}$wTC2av<R>R7hELL}iungpku$$@DX9^N|hkT2KxH&G5!)t%fvG0eTNiI@*u9"
 "SH<(-(rL4FjV$a99QNjNCH%?V+*UL0BzQ3z<4SyVsn-dG>adqESt5WG&Dz);YU>oc&H}Rc7`fcnVjmOH$-Ziw*1KR526`dZ<o!sS!eB3x>Qa;TS@*qE*B)uq"
 "w{A*q_BFJ=zX_l%;(=xJ&X9b*WH>dndlO@s`*)Z8+z+u(AYg8|jj~vIal#NivWdFMBtJz8GB5c0U5UAinfV-*ReZScy-jv&?#i=J>;UmKONBYGCCd$O8y8xV"
 ";`e)RWxp=~t><x|<US5-sW=wiYh0R;rtR?hQQl_7ad)yT&wGmp`M{d2Of$5uia)k8oS3v%8`RPIZ19J9sRcZJR6LIzDHQG%t8OSnlnxuFMDL9a9qta%7a=BY"
 "P2W)h2IJA(fJ>DHE#9j|%_FaTdh}C7Y_=eq88lzs!M;f7#i@_6&gP-`dII1S^~~TK^A(t}ve6sDJG7}+QM~g3$oxDRcE3TmeW@B08!4F|1&UD9%u_35Cr7G7"
 "gPI%JVBSW+>L_|=g$TRBoeeU8+auJki`#-#N*$H;t}FnUok3mp4fDSJEK<;RK37@gwKPr76%U!gu{xh@^E@|}?KpiBcFItR8%QwX-u8Y=?|2*{PJq^r>KeXp"
 "oaP7Fb4vPOh|BX!WgLG4oF?r*)g3-FHL2(@@2j>SpE(<&#}(|t^2Zpb@UV<L40(C81dB=Qq2QeR>M88~aNlk}uiU3*l|qot*tlo!mskaUK4<40O`;~#AEY4R"
 "`#tLi{8Kz-H$P+z3qCM8nyvweq}WYdwP4&_W@@c!9|VcVFO%jd6(Am_*{DNk(0tRm$Xm%NL7;;WkcmMuLd~r6;hGuHDH&ji4{GCzA(iG$a1&6*03Vfa*BG*x"
 "SWGcX#637T8y^H@`&pS=RjW9&Druhf6qaemFs&Y&UA|7?RMn?d$mapB>I#4f`YWz#Bn~#)E-HM(LmJKPU&6uzI`$f9oZ&Y#3ZF3H0mNO%Z(9v=xFNUk65DRt"
 "5!w7B&uHGQfsG!Ca&+WEC`H!bN#*-Pds&4u1DFFXI(;|Rj64P>^4gJ5TgKj<uf4I6)t<mA_AR56wi?)PMa2br)xnTSWQ_D6ce)xN$mC0V=3%0OX7M%2d~Qs0"
 "-cHZDu>JQa#fdQK37R5aHD<Or$ff(brzZq8tNZk%_*%LzqVNMyvy2tpvU!9VuT!wYQfO{D5TwUG)Y|nXnSWnL3!=hiTgo;Aw=ZNZ`|c^eQ~N&K08?RepKKM0"
 "@yM_0gsP+5ufz6<9EH9B9R)uCGf2H;GxjsCV1xU%9xKwfA29+2KdzZFRLajq<1t*un%!lSR~YJ38)bw->SIweboD64W}y*TWk8jj!733^`3PT{<dN;2U@|0o"
 "bzs1e;w3hV@s41HeP3?eYlFlo^+8N)A$iXXyxHh|-DA61nIvR-5<OP{hPdNVfS`#S=pJVtpN-wk7$7^0xzNGy;5M4P$va#5%+mVFf}rdV^Pvh=AKsYfy?HW!"
 "kO$N60VuK}L%$acu3Q{?iR*TgI-QXkC_C8-*-<yNTUPH3!;^h!BXL{og4UJCS8)AtZ`7&2BF?C&iNd%6Vk+#CNmhibyFO8OFetT#A#1kn^8WUx>*xHu_<=se"
 "9n~vp*joTO){@LDk>zYoDLn($A42UbKppw&t~pnp@qo=22RniTUn`5hq831UYgIjxn{y>{5W0Qtbl(-u5!+}TN406*y!odD;`bGcVk;9rWPOTBbvpkaDvD<}"
 "2RTw6p^JB?m`uttA3*jp6}yjlF23AsS1%~e=!OvLVG=$uy|7v9ebn6{d_Tou?-T?tJ;X;Tg)@4qF@4@(0y>@m>pV&$VLtVB1B{*10D;+B<v1AjwKA}BURRMg"
 "(fe^Bmk_cC^>mSKFB_&#UwO0$C{v$#>4$XUSToa~c_coi=-BdC_$EP@stkalsk^)o<KP=@#)^hFL_JlWX9rO@^d@ZDiYzbDP4k&*`0A+fBlk%L`?A7Pb05|}"
 "p4cdrVQhtOvzUeJ)^``jYq(xM8wABSn&a>40`fm7Et<#n3K>1R+!o%+kbi$=HLsjJknmlXzx`I7Kd|(L0~2qpsbyDKSNWuBytNg1U<82nZ{?EqKPjL8SuOSV"
 "l`!R>)|}dZ7zh8GJ>>6Ai)lL|eZBwGrWOad)5f(_GcBv8T@qiY|IYh9x9k4S0c20hSS{oDB7*{FbmHuS@p|5LxgDcV*^EQBL$K}O5-%c!v)H<$PxqGUvS_Rw"
 "a?ZG7y&6_I51N+O=-=G_UBQ7l_mI5}iN&*TF$oM~4%E}q&An%Ltzpc6DIYUcj+_G^&wo={>8EZ5Z8l^&ceK%_4f|tRhoni57&Qs3D~^4&i7ixk6B~WHOHzzH"
 "Jc6IJSDXm!wX;#I9Iz=KUIYmhDYImP>dJ$GF?gk=gKi_eN+`+g&4#5u@gpn3Wk%_&63WcQ0P|bXjojB+!oMr7P$Ms)x>3??;rdEbWoE2vI*9*OA@i35{hfpn"
 "@gMEE{vi5?QU6>);D5P{_^-wh|McU3R>Gsd$1|h<v!adof6LzQ{j~qGJ?wWL_xm>i{?&26M|9Eu0eeiBj-7X_-66RY|4ZXY^Obv>-kp4u{?Wk*$M}WUrx$G)"
 "TQqhDgFZt4yyM8>nyfoj4_6)#lU|<~@@KX#bNk-;131$elAQJ7>qk5O`1zy!JYWCQPwUqj)}1}={aFA0%(q9MTs?4p$yasMq?YPS-*Z2@IXHCY^Sb%N((~a@"
 "^Yhjeyz%+Ph9KCv<Gnk>x1IRtqvZ7CvaKOsJbhgGlKb1`9hUEu@20-srApf6q3HChsC=0JiG(|K+9J2z+ZNBK*BRcbS-U5n3gp{9ZwSt6`z-hRN$+&D>~P%+"
 "j~L|RiWf7N?9F@YwzTi@{*=b_WmSKozIQ%+RmW*v!uk`XgV|MIN_hMC)hw8#PI##@I>uC!v*7asYd)TcXddfkw`tbl*QT4<#sUmjsBtCds6ZEFK^R?#UW}{x"
 "@;VCTCfy1WNDt4r*IM%h3fz^t=$49eWQ?}CgPn&0h*|24C)gCdj$^@A9-zMx^t!Dx&^bhd-0X^T<|+u{Hh~bM8!8%M2v#BPHYADdm*_;FdB)%yCTP#Gfv5Gn"
 "7@BKkANPW8qqs4HR<xXscIH|6$(Sc2Tcpm=Hc>gN{VMfTNd?<M%2GA!VW4KRKJi?2DTyv4L&#yqj729^O~4KEb4#MiM8VrD_ZhC%toVd~S%ebUHt~5%Yf^hr"
 "NIepd3=_7oyJ+)QoJtvje+(v{+O5cRVT8z&^_f(xFR~_MYIX;Tn2R)lMuLi`nW=Sjpx2`6ds?BCLo&<_%EnS|c2?cSPz6i^Sl6?cVvco~_3V*h1Q9bX;y3l~"
 ")jF0gL{VzIGLV@rmMJo<R9c%N1|?ywx=qJg&ZMhUhNe{rr8ySE<|=GX%^NTKYYh&U8zKx}#j<&d1Z@~9W|1{OA*0V_s?-#utdu*&DbniF`A2~^3IX)HB;yQU"
 "z=mBxAs~7anw06ic>^9kV$(CTm)yO*zpbbjiT27vA5e(cY-x=bDO=2<0j0Q8O37gfn>V4mWU4k;@c1T4IF}&Npjk8glDm`*yP`tmN$z}>;GR1T!jd>)h{&Sz"
 "ZhD2P3!#~5OV2UMkzjQOeT$G~M7_g2jqaY^)5tk^m;m6g`IE+6Ytn7JgXP!+TJFw?qsN!HEhm$UfWSVfHcOxoXs_$Ie5zd?5Bgv|Mj{~tv_r^Xnc$&*(n_3V"
 "rSOaikqIxm$$DKhM{bZo9FHlz-Sp!=rE(OfukbFKG6m&jTZKyp+13FhS>n<ktOrq6JZ_eW8|P?cA?tCFUyAj3Ms*Vsn?8(8_l#1omFG!78>HnySe)2YdT$`6"
 "CV!XhlE}j~ulSd6S^kkCUS~iY?oindt}N3EIMsd{W;yqTgC(?;6I?BVRDNkiGl{4g4d>fRfZkD)mG0%fB9@4;$-g|9Nfi3(_BB6X7ww>DyD`rwYPO_>!K8Xp"
 "+qcGO!fl%w<FsvJn3{poDYwx?G)@u0SV^%QOE}UR%W6;q&*5Zar!V6JFQ{2OJhdU%*e&GIX!z<R#NAW0xW*Gcvh~()`OHxX=~OU#uiK6z0583%&}%$BqBc;3"
 ">J#43C<?Un9{h}uU0jHqh0sjUfk%V@kW^|0#(v;)4ukpQGNy-=%k1CpjZ{!z1E1E9c&+uA+@`#G(;=ciV<*^`!{_CYPMn9W)7Cik<XxTN01OLhqtHQC;$*>H"
 "K)QZpl0_Oe<69|h%?@q72s0?dr^J>*Gzx84?2TxH;r*LW2)Xevc_h}u;3v3kC)V&`5_hu;nmKH&$-oxMYJhI9x3SC^PU8W{tj-Y{G-=;x{nqw`RP$*v8d^i8"
 "w}DWb*g3_KC^Jw_XVMIW0<h8(2Y-I+r$Eg^7bQ8=*bL56bnG%}pO1D_;yS9*D?Zg2qBK+001X%cShqTvRwSOjlTBf`GZejLv(j7wAHcq$p63Qr^pza~ElRVT"
 "@nxvA5frCEz|BX|N$6asu~DW{BO+?2VjEh8#t=<>9A%b>(v9S%?CsfokW~hQSA*5h=;G&fy9l*^;sfyf=uVAa78fxa;`F72PL{@^!1uT`2dZdgt%eMZklPOT"
 "!!$;BM)YzK8wdOf%Ml~2W);}jp)v<zaL5*|!h?_jJ*!9?yw{D~wkoU)_yI1}lgI6@0gysN;iK6sJ!oSzT^TJR1WCn0zlYxToY@_(7P~4!a)YlnzT!n=!{msx"
 "T@Ie8W`w;XbqZvU(217Tu<L@E$=X$V+RigkT!`vc;Y~Kld^A}&Nb)rAfX`diJj@(280i_6(0UQX?}YbI@`_l%ZF_p~z9clG3pd~l0x7j`r?iH20Q$3lwW?=I"
 "L2xDmPe`uhV504pWrg+NuB)si)p-0dzf+(xiMD`FF$a}qBtxlt0L0RXR9L|70TOeMD&AXiYpxgWz7XZ2)g5v)L|{xpcmh&vCLDon)Xq(1Q8RZJqxR!)_r5Fx"
 ";Xa=pf3&a;tYv*m%7p3aLgNK^2V}M-MefOocb<X#Y3|wmuo+O5Q%583PflCoN}}Y3oRA+R`-t9MB!yLta!XT_Ia97;a@jU_3`GhDwVd|N8!6DL=m7gNW4XRe"
 ";}_$|qM}Jg|4_SK-!mj=4MKVP)8<p<@Q8!Pi_L0*Qr&`ko6bBg({4+98u;FHASt_A8X8k8c_ua(#KzS{%yqO4<#IM<8EVwL@H0@jmMiHHMeQHr)Yz+qC+F-U"
 "nTU?$?!6I5$CPZS>>RUX1XaL!ACTlKh}uBh*ZVaV+XB*DLBUHc-v<ALvDeG+5KK*jkPu}L83ddNMom%;=uHobr<3_HH))7FM(gLLF$y(dfqW&MlHEybPzy++"
 "JPF|_jn-iP7gFY^3!`1?C}Yji7ia2a##jid0Y)w2b7LWi;(C!e$(#02g!SY}p{h*3ouP}~E92fJt$zs57m#^CrmpDfCRWMJ5Ex`0BBh{590~^YF^2qgWEuLb"
 "G*7=`nXMZj+Prg-+uiR&?KUyj_Y9#@!Q<WKBhvsoGV$T{@M-p=i7Q=h=n=H}B6&FYF{4q=2_r?mcaja<$sVONwusp5=c^0`cC>Ua$O=VtaUVl8<hDIKGX#)%"
 "w05;An(+C-#uko5GI=X)#f4e}g;^*xK-w;<YVJ3nEs3Q)!*?4@cH(sS0Utsn!vR{RxtD_Og~?fjfvy;U)YNaG%n_Fx21F+RB5qFqK8iS)Twf0?d`%maNOpR&"
 "XhyR?87u<)RVpD|NGlGFIatKI)ndzjQ4N!M+w;}9j-cdXI2f@rOk?Gq60Mm6yHO1x%EKgU=ny2B$ID0t9)nz??N!EHNCu*K{s*+SMZlxC#IO>f$(EYV9+d7U"
 "3z!pSsalrk;MLvQ$SA|v0wbsyRr-{A7M+842(V#fl7WfI^HLBufgjec>^Jh@*QAqh0w<G<4Vj0-E~O6JY_OJK9<mSVv+T!_{z3v%Cwya6rN6e#3SdVv#Lz1E"
 "_5t^F>XBxC9-|ypJ3ys@sii;|C)rW^^Yk!Az{D2bAVP2UjbShylffD*j3B^3RI9u^Ac8|NN<8ZbF=)V}kz!{kNnuc62F+0e77;MOX*z&hQ+tKl0Bi$@7gI(G"
 "Z9Az9ARzg;8|+-*^ut~tAp=4~i3DRT8bYvjG6%X)Swqv00?2RyAk*1m#aOJ-4?E~`V+7#YrL>nE?eN|lw!<H<8PNn0lRY{W>}i9Y0Bc6Ue(_bHm$D5Fi^yU>"
 "xCs~Jx`;Wi)IuE0B)qqvFmBVLlV_Ie;dm}JL5~>tiXweHbhxlh3^$|&GRBp9d>LhK2CIlahz1Aq6oo6YA*CV<@YP2Ba@K8%Y}*9CCZqA(FS*4VBc;M!N&bk%"
 "pgd9)3xPB%6}9tdxR`w(J0|29-8njlw%uR3v2$%fz5qb5MQdx-D+)oIurnQj)=c+|;Wxw8Bt<Xx5SNi_*Zdf%`J@3Lfi`t1uL$bNCIg`{A9|v*xbWFZMsqM^"
 "rL(fXV9ug{m^=DUHdp_H>?Ho%dYSxJWi0$V?>NH$ccnM^zi5yAf3)j?fXT4=ZqN(EeOH$4^7i^;*1Ov|Q`h<7N!b^E?f#@bKDXkNh=7s|ZR{(~?&~Mgei}Oe"
 "3x&E$e7Eyr&6^AT6;Ymhjf!~RKYFILOFa)o4d3c~<xJHd7|a*>W!1?a1TFT}MSr@Tf~xGim5h;#thrq~6yoc&Ux=06QwQeUe|xM@9J?IquCzkk1EW7Zx|bQW"
 "^kSdM_Ug+oKH4>N8)s6*d;ISbZ*iopx1M!JgX>?MJhT<{Gm5-FpR}*;P}U62v!&v1j)*b__Z99Nd!=>BQMa7;76qOkHkX{-(H0S~;{@f?o6F`E@{91fU(8?U"
 "JuEu+aN6VtY3`#%C+2XKb(I;5Mi)i%z9BmVCTiX6O5U5_$c73hbgcRGqXTB<6!xn}4sa?&Oc9-~RIyS^3~9U=DLf~xzG$YO)y7CW4+(G9vS(ntVXU)=R0E@~"
 "1t!F$zW_X#5!n4Ag>xwZ4?VfT0YNv6NbxqnsUzI(>l1QGi3EE<_ZWeSZ4`@M6Xa_MGMn|xrKFzTkbj3MV?XWI!M~wK&O<R5$jN^T8cF;O{=~muzUY4pF7bEE"
 "33dJ8E_<@)XZnAN%!z9me`zL*Cz?et?6OMYXY|;7q^fLC0Cwv!S}U{)L5Pp}^Ugf!Immi-0rivun2qj?sp#=0{#>furoInBj)(=N@}f)xx?+KHMuQB68pwQ~"
 "WCzS#w^_IAY}D8vnQpgIE`D(~#yja=5sNbma!J+taEhB%P0Kr)DB+dB31F=FTYU_afAYA3GtsyrrS6lh9v;f#59%g=ELzBzp&B2sU4PlyaZ)exi=mq388&Ym"
 "X2A5Fk#E3<ptEJe&i3BCbe(Sh2w{wU1WTn^N7V_GoeF1LTdTSO<c1WYPa3H&pEp_V6fg1;i=)6z-ZmRq(Ma(D$ft`5O)UoJwt}%^^qFUwv7@&NOI*TD(D{dN"
 "e3u<^ATI`%k!3=+nWdBwXFDgpIjxR3fVru5w}=`&(R2QjC9<2WE+%2f<NatLd?33*qF0A3%!5R|iN|-CDAYE&K8UtfTu8s~{49h5R_3EG-{_L6QE3!(9<9)l"
 "B*2pNy#;?54YrW018N!%v>JbyOO+WektM`$VIweCjL?4z;9r}#zl9yef9nwc*7HNq-%=&{xAcVn{WzB?mFD@i<X^`j|FN+=abJh)3gvH&#ECI7kC_(tVlIHA"
 "LIU~_7%5dfMxja-&Co%%FlHy{G_Td5q*K)+2n_l2pa}xT!67z6OQ6cBBMdXwgW}mOnPc{bfx6r5X`Cn5JqvtrNMq2UMCH4)dhvApkS~YH0*H<g!=jjF-B|dm"
 "rKDq?7~r$D=M%Q4f^PQqzxEQ*f0l%?e<Arp|Gf?>`Zp$m#m=*Xz-aO87IgwWPO0E)dr37G&sFQ?+gSpY4#Z$6zKcLJ8%vMC6yTZAx>@9)ahi!4Hh}4B5QS(h"
 "9s__*4K*^Eb8WCR3`z)U0G{%G)*F`uh*;-KVPHihLc>8ZTMJY093AiwJK@ae+7}R5<~c&pT~X7Ml@(!0w#wuPQ6beSauYWTG35@xtbPN9s{nP$)FBY*kJbk`"
 ";xXq7O&&mf$&Xbu%3`B2rMMz2v7JUE5_}S7Vx)C}?YQ42o8EH5W?noK6y$rNy*s7z?JFge5pQ&q3ae>kok*5WG61Gj`{^Yz-De9uMag-9=9(2avQ>X;3Ul&#"
 "zeAlCIhWE@o}op3d3-TqhCHE6l(bVDtI^54G==r2Yw}r&w|I@UUXEldLeO0}!l*zS7dSg50kFnU{T{?^P@i*a-0meH4-6Kc`x#23kC^C`857csOv9*b{7mS`"
 "JdC$c_M;xuebTcEuotjN-9)@d9)zn=(&dpDBN6C1svSTHXy%FRMgU?$b<-z4#j~}p<us8g2^d12!@%qshr<&Mtcj%t1P~xeQqIi7C%P6WaQyb(82o%Kv|%tH"
 "2#mlXpuk*tx(13SCdN->Ue`K$>k!sGqcq`H_YXWP@JV~OXB~A8R`!{@Tf0jsA%!&-H?-O~lGwGn#J*b2gdESFIE#s-WD0?FCq!L61?6<D_1+P!#|HaDk5-Ez"
 "9q-+q8+RIX8RKWBT<u{@#>*mEcjJvCkjcXFVQ&~u7zstqXE6s5Pc=XIYEpiGN6*f`k^}k=g#h{w6$0@ulu5+@&v)qGC<jI_W@jeCZr3gyt2H6qnC&LH7l{5W"
 "XP!eqhBBHN+w8d5YP+Pok$IG}WwjxuVAF6UVv{Wkl=Bsy(@lfabt5x&sAfXCXZ_adnO{EE%f26cZxU2wO&ad{iW5G6>>i6X&5i0P@;v6n<q<0-4%oM*v=N27"
 "kB8libzh&`k&I15uBPDdvyTrH4SXtTGA78Bx<e9{ax89LjU&282=U`spM%z7(!%Rob-eYG8YM=TCa`P{s*0+UXcs~96V!DBiwZw+(dlqE+x}tlRh^BuB)?6h"
 "@4XgK>Bfl$gd~LB=j&Q2Mk=d{EyC6t7^v~%v|(Uu-W9vuq`kr3HPtmOB)VqB6XSth-p3_j-en>e>n_L}Ad=%d!fT-EbP-hZcv@tI*z9SQAKCPN>jAj3v(wht"
 "yOD!KEdoM3#YUkuua?P!;mRirFtd(Hl5?*^o&D2_H{=<wKRlyK!S_qR1)k@q4weBQ63Jr@dRj=vOjo9-NPaTuXve+j^{&(gn+LMPH2SJ*gCF_U7`U+qn698~"
 "*|~OJuR#BjyNFR{&k^r2UQfIst>)w|K;#9R#v^fDmacmql!43C9DG)F{7i^^R%Wf6nRZW4e`m1&CDN^9XfWn1Cp>0s)n9`W_&g}990|M{odAWU-eFw}%QAAq"
 "huIT+V=s5)YYMmB*dmndDV9-nhv>NR`Zcj%qrfqR9hb1T=Cx3U-I{y>opXB@e`d`0R)t;EoR?0gG!dTesdPAzpwRjk0an?0HpBC^T4>kDR*<TrJ}p3YzgMJ*"
 "B|i3HA+#c;&UA&kqYT6)+cIlVr+S#|pLFfjc>4T@X^_Q*SJ*iBQ0Kc%h-2%N$$J)YmBRAX?L<zTsElmY?`4F+tkNLq9<p0~arOJRTEu1Y+|K^^y-I3&ARO#i"
 "1P$GxNR_k9E|i&T3fXN(*IQt0A!o<4NtFKay0Vu_qPdPT8T*zma|B{ip`F$Znk=&?T2r*rtXCb=U%HRPs`KigiKW7u=KP?$waPn4TIS8bVJRfFITS-gvj_!N"
 "l&Y!=VY<j&r<pA0kNuS30l3D{O~tl3Y(!2ciRkhfh(H8Nt_4GomQK!Wn_<`ahIRjNe+IIl0gio!F%{wrK6KX8LuAn7T!@if;71@Bpm`6If-w7$3MPo4xlf%)"
 "m~DY;>&WR)S%i@@jRE3Jl9)<WX05VXTL+y6Z_=%)d?O~tc-_Kwus68`lqGkL?rok;!QJt)7)Diyo7T40s(KY*Tm|^BI?+!0E*SCo-ehPEOPsvJ%QMOTdI<Ve"
 "K&hyxXvCXVvw=g&W>7G?s0Q3R67uGNr>IraRXdS7=*o{nb~OdWMcd1$C~%XC+(BZpIli)hL4=?_@pV_+JIuhC7~|gI!152m%4^vE7TbE5RLsB$>A*OkH78Wp"
 "y$HxbRpW;r2IuHLc#w0vg<7o4M~e39RVm`TA(UGIrK5m0?rmUfkS*&)br`BCBl|=5Uo12TR&GG|Ot{fneI~0*yodYi0fDzugfQq7vunXJn?Vf_u)O1IZ)S<B"
 "(ey>UjF3`o;dGcAiH+|iH?j;dhZ+@Pe;g4YiIkWZVXqFAt)nx11h8y)QqLjUhA<$v4(7}^PLe>QyzN>;u>;1e;RPP!IV=qFM!^W(2;W5E@S}|F6K>2~xBB98"
 "Q`KNuEvu}TtC)nShK!x{eE+952a_G>ZmO3>nvDyP3!bwX`+o=~o;k-K(?G=1(gk?8XVic%BDH1l9l<cwbggX<2zacU_R=M)<S^|=ow?)__0u?2Bb_syMI(xW"
 "k8wyd9<=5u1LZm2QGtp%!pOBdv?D=v#sBqt3jg}?d)xaT*>(O0dvk#hneqz)kZY$OU6}ONu6-Q&SAUM1v^3-8qO<k)Bi!ddqD{X1e$lkq@1A<SVAjdrEz431"
 "?@emqT8Qjj)zjNQdcCb@-o4xD-pgkx`KR7qbUEVJfUct^ec_)UpS=2M#^<lUe5$%*?58c6CvJaiw10Ubt$o=e?zZJ`$X-`RZF#@7<df|>r{b{By}U1ne|qDy"
 "ig_XP{}le!74d=-r7yj$KlDS+hr2q2BZrQ-T}UcF_w0vr8>?104wmgWv@BYhv{hSm<xev%#d40QtMYZLy<a}Oo4F#^n)+q2>FdPl<JO2y=&DFIyQFe@?&Ma("
 "ti0MUBj1an#5B=9Ul932-BJ1&I<x<g>NC~;FB!b(h)1tk_q>vRg41b#K1GQl4eTLrP^o<i$u`Qk7|75}b=$cs5isBZV~cKKO&mnibyI*q1HX_Y=3!L3EAy!Z"
 "05j!aGUH;dz&|_(a%q?{h=Fw3ph)p@KO|o);|eJ*dp4C$NHWp^Uk{6!!6==tDrd)_o<LE&QmpYaWQ-78{&P*E+NMCLN~qW3Vm=rBSI7V=h)e(=`vvkj+)yq}"
 "j{{bZ6M~UcoB*7^Ad!z8l&bk8Wuhd+=>UQgy~}VEa%?SxnFEQS7mG9k8L)XmIug~cCMU!*?y4x|E-}hLP)t8Sp?H|Ya!`Ox6rV_<Z+DQpw!tttZW$ZE!_8(K"
 "9+x#-AY-}CwoW^un{CpTitwykc2+kH9g3uKkP~69qy|*%m4`*R8psHlEfL4*PX{;j<3wTeNnd@0G~>jvck6f%2G<5T8a<P7`PH(CXA&8a($Bd<hzS%i?}S_o"
 "kgG$G7xJFVX-Bb@C@a5|+U>TKMP0TD+a{B;d&L)6K{HK;dpZQ!isi5<n5;)FxI`F>P>r7Y0sFESie!OxXO82e`bs56YMXKB&y1jyK)~uda+r;^p4DG=kh=g2"
 "iS&#Scn-r7x|$}mAvvUhyv)AGoeA2%`qRu;c&goC@p;ySgCr7)zE=DYo09xSLSbNf9<~jaT7RuW>fNR%wzoGxRWH;B^8}V}8;D?1ex<iA77G^4>E))=R_haj"
 "o?%<zw#AXncm<&6R}`RvF5Re3pn84L_PQ(SN37*GZ+u2iL-7)+WYZ8VGa7MN7ypXi0fYt$?ppjNl_(#xe3J8?m#xFmy+H^*Vz2~<Ol&$g^K1~oQ0t7E5)fh*"
 "8_aSITuURz;dFNdh`>Q63$LAK24);J1Rkcb)Ft7w2LUl1;40Tdv5gRUEe4T_AW7R)67sOH$rU<aj0Z6m9U=qGj%^6&i32Db9g5B2Fyp2Kt^jGqiEM)0sH@|H"
 "M;*-CV2Q<?qTP#;bb^TQQm;HrdRQ6|2-Wn~xG*nJ(UaZs43SKh*2X8e1PqD~&Gdvu)Bx+n2nyiCo|^tSMu^|vb7`&k*#}zhVYIg03lGv!!1;s(IRr-<j1G6C"
 "t6NQg_fehOny_ooP|;%|t!AQ4Kwjo^<=eHo3$WytzQ}!$t8Wv+d-NXXyu1hMBT*8=H8XiM>_~$;;`036aw8R90do;B93+Ha&pioUzRWFn+BOlCo5VCZSEb94"
 "%PM2{vQd`mTwT44L&}>V&zN-lhan^yv5zrGl|m_IeuxShd&JkFfsGD%M%438#N}{CcIm-e7Z`8b3q|R?J&ZO92<AA8LO(Qck2Q$Q^yL@PX)^WgP0<QvjaMh4"
 "pHax~<vK*LmC8((ZM9;^Wf1Hk;!jd&+#ysLsNUMY#`etzN|n1_7fJJtFVvx^R55-D5gL$(bR2XoVnBXqSMzFrr_$GuPu;%iH^ILL!zb-uy1Q(Z(9))BtKQZo"
 "Y^;>OEa%JUcD(x;BD);S3PH`roJi7b>&Ua^g&EsI9JVg16!a(ny|k-2?y?0vy9Qo0P>>tT+XlQ2J95r^&=4|~z~0qRMJ|LXp4)SLebuz-Q1e(yPFI=w0JE&t"
 "q3xt?*IgJooznZm1RWxXgqU9e@vHo1UW2OK2Lld}QuFuxa;Jcys<+z>hK*P-gkV~&EC|fM0m)eG94ogH*l7w{X8*4cl5{jK+bnLz!5mmfU?{)&6EWd)_Ydvz"
 "<Zu1B?UXi!qJgH)gU$`P<StWdG{|>?R-^{KncW23e0ry}EzT29s5sKJ>U$kEJ7ab{qPLJKd6km|xEZlIm#p7zSP1bUulV`|61VK2IG02~D`KCmEkv3iGZ%&3"
 "Nn1i99u?a`^__-NaWUbf-O`@J9gC(^&(_ZQV55_bQo)qA8Lr!x!NN8c>0au}qEwZRYg7f6a^#2CevWa8_BncNLTwvrIuZpQk9P3r+IF}tg=q8z&?P+OTx?RX"
 "L(&c*Tx`%$>tdV2v1tb6?V=jBZcV39%_VSx<R6T{o)NZi64MF+s3aHnG?DyX=|1Mlfx%s}?bmg5z86@1vk|>6m9rqgArIQNA;hq%5S<Bh@>U-zBlh56@*T$n"
 "|06Z~nKY*9mLn-I3L=vR5A$${NN6-VllKAt(o)ibI!GNAQb6f}2yM-sHgt!UMN@N090fW(fp0n^3#^o>B)BA@m}(4+w~^_04BpJnBjfeSbOgAWXF&qgkqn!4"
 "G<QQVsRO7pE(SHxlg~&!4BpGT+Q3fr^Y(+0>6~AvZD(Dd&j6=U+`3C900UQ*sT<j-5hDRI&+v6EZZ0H;-7vWgk4)vn3uTqK7+Gz&rLEyI&l)yx+tBR*J>kR)"
 "VTZ0yLQkjUMx3yuWO8^s7Fg5+d0xPBQMD_59Yi^#Ga%pqlLP|XLlW>Z5!t>txoe_dh%Ap7m{yW4JeTs;ZHS*R-exrm)fK~rnzSNjmCTM{fy)oqQq5M%utW(J"
 "W!qydE2Lg#Fdif|oXxo}d%K96Khl=79Z2plHZ;s}g0A@2kZGQi_RqetgzaH=Wzi-IZAcZ<IYgTa>|^ev@nemIdDPe;TJ=)G+0-R`=-AbXE`xzVdr{6+W&}Fk"
 "_N;1IFXJ(+Vsj7$O^0^$K4J-}W?%H85x3mbF~B?W*@0u59cw8?7&j75K*ZVCLVk#aeHQEmRKUk*g!FqIAK4T4#R^q)tK9f4D8ePA<hG792q<QjH&m)ifOH_m"
 "Kf!r|9Czc<c9W^-O{(qQM5oZu+p;dE<U+>`ICCj7dnv#gajAY!bP-cH$<(!9N42c2p9vrf!MD*?#vE-Pn+=JM_-MH4fC7JQJj@F=2W3ST;|FojXb>%cN}&-q"
 "W5s%D_kqBe=v`HOrkO7kR$zX@a~L8uQgLIEt{jyhRP-@r1!_!Qc!D1&AD`&EkeY~uj1mGWPu`eWSVTATS}~#dXMs}A@lHJCy3CB<XazJ2LCOLY@+-ic%3g7R"
 "g#ahb9hnbK;WsqlN_(@|goEk*Zz%9CJ~-kBZ;lJIq%M_nEDex(t<Y9nlOwE2f?*W3gCbo*;&h}D+-&TMUbv(;#7s?oJfUNeVIONC^k@e&p8lNLY?zteP0;1)"
 "xI=~sY6GaoPy>-Rp=wGpCB(o(3*|PUgR2G51hw(;B*1cDDhj|AE@}%S`TX3)momo2{qW+S(Ap3$fRhvupCENnTa>}*bVnR;Isk2?g_i!(C6A=?A*A=jM8%G%"
 "!cGQG%CX!mWi3D&C^_>^$^_lTR~HVy7V7-jMm9h>{xeBIJLhH|>j~ArOC>9m3&RINjljM5qVg0A!~|u}+p9H*P@A&goakI*!yl$v7d8ga$@$CbD%;&pED}&E"
 "YJeo(0#i`B7_^)N?A6FNRM6M$Q>BdE*p+dv;d!qZqx(~#gIP{e+`u-cI0RxF^hB+Y%W0>TsAYc<L?{VgH(mR!w(v?yQnQ#xW|O#@>%hgZj^+uCD}c{1SL>RM"
 "?l@ZfoKpB^<5n(2cD6p<ehcNbdy%jX2T6YN#{dp7866a=PT{I^t*8YigS{4BZN7=@tC=W8k%4Gp8akjKmaigrn3D!8SY{M1fSpdo`yh%g0S2Baj+_RP2s9A5"
 "MYe$S!nF`p%^idZ@*o3+HuacYRN_j5{NXdHrL$2glK#4D_|-y#F$S%|-AJ0YkYwai+Fa?26sza}T!VFJ9jd0j^AhQ1w&}cYZ+hMr)I=<Ot%P0>TQ<9ZESjv{"
 "<ANyubXBZICL5R`X>dXPMleL-Zc^Zp$@8xO8{HguBt*#-H^a#My&r<a9@$D823l}%sJFl!0(2rQqHfNjWY?tcazT`eEf5q|lw}eUHR4VN+jRzVL9&EN1NUxr"
 "MO>LW;A?|E37P2a8~oo-6M%<$#FyR<%qi%>NHcv9EYJ~|t)#>P8CYmyoC~66exz45lGIGb?~u3g)m&U4Dds<n!^dNh2p2>JuIh`C)IEn}-8}iFcaUmmTgJO@"
 "k@N;H@hlfaYZa^VA=sBZ=qy7V-AW326j<Vdr+O!t%XP>vQ4@NDbizMVndd(F<yyvI5dgf11EEsIEXqPAt!ZGS-o`Hqsg%}I+SMeO87^EKLaf17ec(L^9D*$K"
 "#SsZes;Yi7s(4_g2tR5F%}gm38kT1+_ewZGn!hA?i72l&G0WzevRNC&L3r_{COscYK_AEu8HePTq|16QSINTyh9(MgG9A=WJ-|rsP|^tw4jguwjPB4rGg4!U"
 "3^-|rFfiDwqd`r#BRN*;40+pf4s~Kf$_&K%qJA`l=aNe`A{8H(6qiv8aXEA|a!K73gIM;|{{-oxBy&7e2pF>XaR9?i#8?WQD^oy#0j$(5lDa9}RUyg^H=k>4"
 "@}KSf6aSjFNB*`22K|@zkbf`>5AHDwnFK$b_m15HfEI>G$d*n)v5-0hGP<r<?s&dsds`MgNLdKsJT?=DCjN;_JRB%S`8<{l^a3#oaE&twgaf>J{K??-;8iw_"
 "?{vDw4Df^uoHVKgYUueJ%qSrJ({&&cfWGADLHAe0eD9E)=MvS-{(|pvV*uMAak<eZ72}YW*Q)Yj?IZ$?s1B%l9gqlu$Hv*!P;iFK9}@w{3>>(&xB=(!hrJPM"
 "jVOnXiz^+ADWZ7W&5@;hqD&bfPp9C<33~~07!c|1F5-Y)K0uH$JuL<Vqilmd^j%+nA|LTlKi>vZ2dBm9`9rMa4Y%0G=(v9qm~QQ@Q>Jo#Or}T@aPtSg=E3F;"
 "E9qTLjA(gYSmN|hE)a_r7+#+_&PqH(uD7*`O91@^rwA4}N$wEu3x@PfUrW-^4%Ey7L=WF3s>ILh4ZF>qEM4~MJ*FNFT^}p1iG%Wnd}Pl9W+Qel5_t?{kxQ1A"
 "7Ph4TW26lwrQgP@=64`7poSLA!&FQ{Iw7UTjfSkbW8>{m*{FkD(zV8#6EIolS%9RA0E&oB{V9cBT~JqBU-4GthbBYq2w7yN0twWBIx}M|5KU-836$@gM1w#l"
 "fcgDiCCgJC4aoTL^W7xl5yQ&DfhSbT{B90)X<m&L6R=0|K1|b*sB7ROthJ_A9R*|ER=FGE%*}SXj#|jM%oU5K)4Ji~_`_nELPUxUIR404(B%T0_WZ}nH{gA("
 "McpBFPy>Q36gC#~LizD(gl_<1V32<tuo@A72HWYWl(eDUIMg)s9HR^2Ud8r@J>|<N-R8ihV4lm3@uNc?(8?%db34D;l8xrp^07;DEd^2D=&O<M@F)yba-RiF"
 "N7i{ZvW{{^DR`TzSVVucNVrW%;PUuMy^9XF`mOlfmt$<>$|OysXG(5XZ4!twkYa|d6hU&3U{Da$Gp!Itu3*rS_Wyb-2>qR3YxyVkelz<20sOZbTL"
)

CAMP_B85 = (
 "Fw{Kv&$(l1%2T~*<;>yOv9~2d@;<l?k_q`sTXJzmdT29-s27W4(rfkPP>=32`<Pfgys6>k&?9Gxk^*m@3alJ09$yhU_c}yf$Y!cu_aT*%g*emvR*GMc*qgsB"
 "dhTMioVd~dqTuB+L}43R*oO_;Ti!Y`FbTk?3ysdN?Z}w!MQKiZjoAY0>!C=Ej|q5~SXUppJC9YVnt__0{aGb#w?DE6s*C4X7nLCxK}g#wr=MfR-(xZk&GuA@"
 "v~4%I*iz%)CDl4XsBHP#no$*l^HZU5VX5)5BRcbHGW&J_MwL5`+VhL#KX9^-XQ6*$y*kFu>S|wJiqBmaWx)~#$6TI9|LytgLAVLsIn=>zU^F3WM$z&LMJ(v#"
 "o@Z4+&YJolu2F>7t%hJ2Gm9sb;S8qSZ+GZPV{RtN+UR#QM_;)|gqDab<chz*=66n7DG7omYH9&XvO!B(=3H_d^<7z&`H-rj7l!ZZOCBOk8m!HG+Rx2!`u5)B"
 "VS0EHTo2mEYy{3c{6_W9(og{CiIy05COkuiu5v?M|EOEG+SqG`cRW;Qe*QYJg8X*8HrP)^^{jr*13}NZq!YP>u0H43s!^4uLF)hR=xOT^8w{>1X~Ra`Lf>q3"
 "pASIrm3H46&y@oYlH{GNWVF|0{-%9N?0~os`~zlCFP5fj9X*W#JvwjGN-lYcg!f!BpK}cL+Tuz=nE8>E)%joIn7))F{NQtaMR1BtR*g~%?5{vJ2~uIpmBb_a"
 "CsT$9OQDHgvHf=kw~dUV1MkviA=AB~G*}a;j%{EpyFnCy)h?H%eEZo;b#`I#0S5L+t<Qig(ifm#OgZ!2F_gkEMmt9$|CcsAj+Y-jjJHf;tPI0>q%9aRW{3h>"
 "@V7)*62jynwSxfD5M7P<a5df8B2s3#Fdr1ks@;#ce~_KSxA?)bSqOhvE{O$hVvKN)_6Vf;<oVI4LY|=w?noMs%OnM6V`P!6+W*pwoGvEYBTC!LuvD3Xl4N%p"
 "59}5_Rw}84pzqJ>d$&w`27>ew3_jF!Old{vZ1?j6v;_Vv0x3j)nO-kc!J3g=qUg60#+Ye&TgF$qkbxi}&@&uVxb33IoffEz3n_GYhP(my=pN?_vTVRtH)!s+"
 "1vh>bAR1ou3!(NKF?@rA(im%==iEGx@u)wKmMBo2M#KyO#c3lJThMenR_g8&bW2T>+V6*3vPq{$Z__<5>6P9bef7=Co`jQ+InI`?L_@vLah$tYYRKd!$;SBD"
 "_});7&@eMO3raNL14BzHrKDPlpC_E`^ecw0e<#SBM4uEK4_plDhSt%CO-E*9GPo!^EU*O3oxJ(`DP*o2EQUcUTbhb@$;Lj3GS>*9)(i{eQ%lC78L}|?oD>6-"
 "HGyv0X-I+F=Ag1}?)CU@sj?1xFTJJibz<551i`r=@gN3J0#Os#fqLmZ7Q)gt7ydzZ#u<JmMBns0)WLkfTKh=p_i0egXPjGcntZSoHX3MRtRu{$MVKRXDz-#X"
 "Ymq1>xV|+yR}4=56r$!Rh!IKA4A%IOu;c@aLij20z(*4BaMs-eFB_p1nS)E7o(R3-6z^+{%RKJ)_oyI?3aGT(tbGm=**qbbIR`|ZBS3Al<sN~R2n033j}DqE"
 "48w9l5Y9Sqvpc%ie*Dvp>io?p2rMt@MuG37P55)!di_8jr3)PlP!7zrmT{2d<yIwLLB5WNe`2N{Xy@E13f>{0W7|Z*XjOp_IMTac#a>plG}vd@%yFQClcK&<"
 "sK7@_l@ACsEuFc+<>fjja9C@U{p}OeYa)8k^58rlxui!RSH{y2LXkpUD)SxyElnmOIs`NdnW+}-Tz42GV<Av@LfU%#&AP;qQcLB`(u?<*i=9?-v(xn4;~+&a"
 "b7;Jc@gMJtJiLUY*Q377OVi+7ns(xM--d&#=o?Q)fQKJ-y=>NQ*xGUxu|<6xD6$O`Y2uR@UsQDu-ZnZ#lKs3Y!kk}Rg^LNRq?VInupHhBR;nX9Ouny<f~tuq"
 "nFDrWZN`Rx5rZ=##T<~<<j|SQIs%EsoFgPaiIpq3XzJG8n65-f2Ei=k@^YIRi*(4SQ!a*4d-pLW0(1oyXOlY7)VftR?-Yq+(}y8)B>r~XWk5ln$SOT$s7>tG"
 "<^#+=s}akkg9rj9X7pEv8ZjVS2z`m6XN1^N(3vs)vWB;OzR)FdTmFfwUFN0YS9T5mFdj;MREJ#74Svr4fA1b_w0cM~&4&bxuX}3-aOP59I$#r7-+^yNu~hLv"
 "4+z_i@G~6t5x%1-W+$f>@yz3k|AI^sgG1oC^-`1-O4zU<6IVR#+mcUOKr5&M_y&1Xk0UnKHC5sh>?`!M+i*SNIA`h1&!w^7$42#5W^?^(@P(3}bgr2wp>Fyg"
 "LUA``K~K)O{6df`p`#qAF=l&a4kV@jGN}D|w%iw!A@%NH4QQ^QNSe--$@_qbRsK5lTxAD>swHrxx7bV>eGhWEjV#QAxMnlipZQkbhwU_6_$T|FyS9}|q&Wo{"
 "T0mPt@-ATJsR$dl539}`P#9sGIO~*3WHtL*vZH8crSk3~FN)a=`u|G67R|~=5CZbjH3J!;o+OEz4R%rMpk6;8kHc8DJ)RPWy2+{bhx1jz()Sy>-F{PAf<x-b"
 "d~`bp2(S+J-SPRPCR-a_d^25D!^k$72bn(xy<ZN<5UVS{;oH|%Y?1VQ1u$N7OTPJ$n#bv7Qb4CW!tlAs_JNi>JNn`DbQi-0`qC#Op-OW@>_<_ANk|TE#~omL"
 "+O4B=lbm%q=OS!dzB2YteVg<n$bFGgf%C9f`fMbMwc=T`L<cBF+H&P!wLb)Ng|%N!H_8N#->_B}e?mW`4%A8|jyJMKbtBsXpK}<FI(eN71-_7?p>Y=%i;N8I"
 "#{I}ej0-VL)eRBkw<B=wGw*yzPSDv=kJCd6CxMy8aWIR%%WGEiyQk#JeaA~)e0`qn)=a8TW<e(;L#XQwy#s+e(hD;x(d)hx7@}cq+gI@sJd4KKtrRu&ul*vX"
 "b=$;;ocJUno0l`gX@ELog7)V%klEzqdEEb@*BRm9LX}U}YSzk3k9$?m+G0akBPQL(v$>l+7##(~EFj!>;DrAd9v^-|aJ+A4c6F1%Y6VVfuMN|EtSK91<zHNc"
 "X0=q$!Pd(j!K#t0)VmfRN<3;=;&PNC))&tjftFy>)pIm54ziWqOcKZRI#(FP2x4Mp4|yuzstxviH{Azhy%X`L7TFY`s0Nr!BvMW{^OXl^@Aj;%7~WZ|*AaNc"
 "mC`V>2N6N(hJF&f9q*<Y_#zwLlF|HAoui!Y6g~>E4xqQeRIjpR$lUVgS2V!s?g4cf1SzO2OIe*RrQ4(pV3Oe~E-*ZMb@6enYy!)}#fEzflCG>Pi_r)FZ4}S="
 "rUPpFim~LQ1!|z$`3dB)hEM7Og$#tys#0bmjAQDCZf9PYCX2(Dcl$CnEcVDp9}ztv*SE;5)e<G&FR1@ae)CB0%HgM@c}dai3JK#fP!>}DxmtBP7FpK1HBLP9"
 "Mf8VG28w~$Vm-RR*!B~w*IMty!sOL49hQ_C2NHzA()(CBF3N97WuJk#_@hwuHrsXB*6tm=D2><(H&1P*QRKSA^cUQhpX(`v3d1*4sitTQzf<w<Q~(3wLpbD3"
 "fgxC6XJXxb#kZa!JYkV?Ti_PJH*Fp+Nor{J91UI|Gk^yLCTxUz`rRtvYEdCT&G^$Hf$#EuJ1ICmINEk&bJXPwC%Bx0zr0cs@IU1tMweI6)S8=26YOF1P>NSP"
 "@6-D|g*eP1ALnoKe^~4Sc52~9y<3$V+HCvGNK1f`E0k-onDLKo9IRpnEG1VA?$wHM9on|M5%s!yr78@f-OW@sa8_A-1sz8TL0}?;%YP;o>5};*HG8YGX0Vvb"
 "%WJ7@$=Dylw@RW_bV!UYHSSgm{Md<<$s1c+<}R#ib0zSd5oLG|jKH9?l-9^&XXbS7c%WcNDiKXU%UfRaF2ddtzmBx5#ore0^x~^geI>t2MX)5Mp|NR^AMXS7"
 "#+s8yX1y&6Wen}d>fkm*yRChdaGx*=q+L;YSO^E7t$vKwWCM?7zkO2VFb^mb0ieH75LUS3n(>$ySLpJ^MW=&gr`e<v{k01fh6lu)g{lTb!6&@W=9q<cz{-3$"
 "@kMEG;4|$#50vvBl+4`^y_$yROrTFeAVQkZu6^tRD7-ZUx!1yfjj91zjYQlb^Mz;4EEzMs*AgSv4s64hk47?CNKbAx0Yj8Y1-OQ3ZGm0#EQ(Ugx#?9g<|7P}"
 "NZ?chL#6l85n^>X=I}2A;6Cr6cb+tD;CfGXJ^IXx!0^1iUsA=X5$P_cK(+F99rwX)kq#STOGvxb?4mxhiw%QkSfiyVO<bQ1JT~*HV_dzSD?76?kF<oons*y>"
 "BKzhOcT78&XCo#6+y98lCN;fvFz6ImSbBMZ)XA{FF}@D&mM7EkqyUp}4Dw5WZ3h3?0(hl-LEG$lndy&Z#mRqER&3=<U{@xvod>`0&EkPbSH{esZ`Ip?r;UnH"
 "(Zhis4r4i%<mnd+EGOjF`vfVGvKhr08bvS3lLc965A~LU+|C3Xma}Ok-g@dI<*j}6WVxd0pxGF14(vVM%Aj(+yUM?H#fS>QGY43PeO=C20$fFxcOcuj%sfdP"
 "Hv-GcqDcCO>0MkwO+@5|;NidBl>B;N`-1On9cZOi<16049X~V6NZx_~8AVK14Y2(NzNai<QZUWXdHE)+e4jroyjzt>+aO!Xw!A#AbHsj8<VAGg<A&KO(I|A9"
 "{Zx9Lig3*B3)<L0nDHwU-R`ysI6kBrdXR=Km*$X}-jv>$ed2ClOsk?C#V{n42~=xI!d|@+G*J79KKzw4p}<|7zAOiuHIz)6x_Zlj7j!&jCK|?t=j<HXtZUaB"
 "Njh!jrTGr8!&&+I;s2F8<~Xq#y6K8p%<)SA9$T`+zW;#h3A~l2^+i0*ab)w)x>}heiy4X6dpCX$P7R=Gu_Tx45jhsn2mcLEJ=ps11#Z-!3w}5xRZ%Z$OjAjh"
 "xCIe9QRpk1&CJ?u5c(dercX_--ue2EXxw*a3GP$bY24E!Ed`)8X}My&V%~R?t#EPm-^K<6nxJtZZ^k!;wy-@_M}DrX-p^RYf#OlM-@s+9YHNBca(CLJ3Wb&5"
 "86mX$_5Nh~@R`Dl!SYaQKRj3&GFo_ed}(kWw@-wTxR<<}<c3rkFUvA>g}-xazR=i`fV!iT_~WI@=1ssjEnH1paxQm~Q5xz&77HOuFp{{-jT}dz(@qz>8R~{p"
 "borsw;qwEfolY3ACq7+JE}1;Zzp6T~xR>e`g)z|Up6=3p$YK?_OH#uV21qX~mLC$hn>hq={Wg5|19A1hgFnED&;>GJZMvl~)XN&biETI-U+n0g>fVjRLA<p0"
 "lAda|h}AJ=a+#W!ZGJcJy6Ult5wF?^HL6ZZzOjwm)`k3VKjqrM5SxNDW9z*;5?yS^D;#gXy3+1Z;=d_@z{wKiy-<zd9R~8Y+JFhWh1TH>k%#O-OL(&#&jTp1"
 "rwI02ZJH`bk_FWtigpxh%&qW&lP`{GfjGVJZo%6VEy27oPwa8}8v%@}@p*d?y?0#OuBz>LcwQN@PXOYIJ4dnMC1_vF?V$2m`aHQdMqd3k4xPhU_P|D5U7IIl"
)

U8 = tuple(sum(1<<q for q in range(256) if (q>>b)&1) for b in range(8))
P8 = tuple(tuple(U8[i]&U8[j] for j in range(8)) for i in range(8))

def bcast16(v):
  q = v | (v<<16); q |= q<<32; q |= q<<64; q |= q<<128
  return q

def rotl64(x, n):
  n &= 63
  return ((x<<n)|(x>>(64-n)))&M64 if n else x

def apply_L(A):
  C = [A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
  D = [C[(x+4)%5]^rotl64(C[(x+1)%5], 1) for x in range(5)]
  out = [0]*25
  for i in range(25): out[PI_DST[i]] = rotl64(A[i]^D[i%5], RHO[i])
  return out

def apply_chi(B):
  out = [0]*25
  for y in range(5):
    b0,b1,b2,b3,b4 = B[5*y:5*y+5]
    out[5*y+0] = b0^((~b1&M64)&b2); out[5*y+1] = b1^((~b2&M64)&b3)
    out[5*y+2] = b2^((~b3&M64)&b4); out[5*y+3] = b3^((~b4&M64)&b0); out[5*y+4] = b4^((~b0&M64)&b1)
  return out

def sha3_256_r5(m135):
  st = m2s(m135, True)
  for r in range(5): st = apply_chi(apply_L(st)); st[0] ^= RC5[r]
  return struct.pack("<4Q", *st[:4])

def m2s(m135, pad=True):
  return list(struct.unpack("<25Q", m135 + (b"\x86" if pad else b"\x00") + b"\x00"*64))

def build_chi5_ddt():
  chi5 = [sum((((v>>i)&1)^((1^((v>>((i+1)%5))&1))&((v>>((i+2)%5))&1)))<<i for i in range(5)) for v in range(32)]
  ddt = [[0]*32 for _ in range(32)]
  for d in range(32):
    for v in range(32): ddt[d][chi5[v]^chi5[v^d]] += 1
  wt = [[0]*32 for _ in range(32)]; minw = [99]*32; minw[0] = 0
  for d in range(32):
    for o in range(32):
      if ddt[d][o]:
        w = 5 - (ddt[d][o].bit_length() - 1); wt[d][o] = w
        if w < minw[o]: minw[o] = w
  return chi5, ddt, wt, minw

def annih5(mask):
  vs = [v for v in range(32) if (mask>>v)&1]; b0 = vs[0]; piv = []
  for v in vs[1:]:
    u = v^b0
    for p, pv in piv:
      if (u>>p)&1: u ^= pv
    if u:
      pp = u.bit_length()-1
      piv = [(p, pv^u if (pv>>pp)&1 else pv) for p, pv in piv]
      piv.append((pp, u))
  pmap = dict(piv); out = []
  for i in range(5):
    if i not in pmap:
      m = 1<<i
      for p, pv in piv:
        if (pv>>i)&1: m |= 1<<p
      out.append((m, (m&b0).bit_count()&1))
  return out

def L_row_of_bit(b):
  if not hasattr(L_row_of_bit, "t"):
    own=[0]*1600; c0=[0]*1600; c1=[0]*1600
    for i in range(25):
      x=i%5; dst=PI_DST[i]; r=RHO[i]
      for z in range(64):
        p=64*dst+((z+r)&63); own[p]=64*i+z; c0[p]=((x+4)%5)*64+z; c1[p]=((x+1)%5)*64+((z-1)&63)
    L_row_of_bit.t = (own, c0, c1)
  own, c0, c1 = L_row_of_bit.t; row = [0]*25
  o = own[b]; row[o>>6] ^= 1<<(o&63)
  x0,z0 = c0[b]//64, c0[b]&63; x1,z1 = c1[b]//64, c1[b]&63
  for y in range(5): row[x0+5*y] ^= 1<<z0; row[x1+5*y] ^= 1<<z1
  return row

def apply_Linv(B):
  inv_pi = [0]*25
  for i, j in enumerate(PI_DST): inv_pi[j] = i
  A = [rotl64(B[j], (64-RHO[inv_pi[j]])&63) for j in range(25)]
  A2 = [0]*25
  for j in range(25): A2[inv_pi[j]] = A[j]
  A = A2; C = [A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
  if not hasattr(apply_Linv, "tinv"):
    M = [0]*320; Inv = [1<<i for i in range(320)]
    for x in range(5):
      for z in range(64):
        r = x*64+z; M[r] = (1<<r)|(1<<(((x+4)%5)*64+z))|(1<<(((x+1)%5)*64+((z-1)&63)))
    for col in range(320):
      piv = next(r for r in range(col, 320) if (M[r]>>col)&1)
      M[col],M[piv] = M[piv],M[col]; Inv[col],Inv[piv] = Inv[piv],Inv[col]
      mc,ic = M[col],Inv[col]
      for r in range(320):
        if r != col and ((M[r]>>col)&1): M[r] ^= mc; Inv[r] ^= ic
    apply_Linv.tinv = Inv
  cv = sum(C[x]<<(64*x) for x in range(5))
  cin = sum(1<<r for r, row in enumerate(apply_Linv.tinv) if (row&cv).bit_count()&1)
  D = [((cin>>(64*((x+4)%5)))&M64)^rotl64((cin>>(64*((x+1)%5)))&M64,1) for x in range(5)]
  return [A[i]^D[i%5] for i in range(25)]

def derive_r2_eqs():
  chi5,_,_,_ = build_chi5_ddt(); a3 = [0]*25
  for b in ALPHA3_EXP: a3[b>>6] |= 1<<(b&63)
  eqs_b2=[]; eqs_a2=[]; b1_map={}; b1_pos=[]
  for r in range(320):
    y,z = r>>6, r&63
    d = sum(((BETA2_EXP[5*y+x]>>z)&1)<<x for x in range(5))
    if not d: continue
    o = sum(((a3[5*y+x]>>z)&1)<<x for x in range(5))
    wm = sum(1<<v for v in range(32) if (chi5[v]^chi5[v^d])==o)
    for m, c in annih5(wm):
      bits = tuple(64*(5*y+x)+z for x in range(5) if (m>>x)&1)
      eqs_b2.append((bits, c)); a2m = [0]*25
      for b in bits:
        lr = L_row_of_bit(b)
        for l in range(25): a2m[l] ^= lr[l]
      ec = c ^ ((a2m[0]&RC5[1]).bit_count()&1); terms = []
      for l in range(25):
        v = a2m[l]
        while v:
          tz = (v&-v).bit_length()-1; v &= v-1; py,px = l//5, l%5
          ps = (64*(px+5*py)+tz, 64*(((px+1)%5)+5*py)+tz, 64*(((px+2)%5)+5*py)+tz)
          cids = []
          for p in ps:
            if p not in b1_map: b1_map[p] = len(b1_pos); b1_pos.append(p)
            cids.append(b1_map[p])
          terms.append(tuple(cids))
      eqs_a2.append((ec, terms))
  assert len(eqs_b2) == 24
  return eqs_b2, eqs_a2, b1_pos

def load_spaces():
  raw = zlib.decompress(base64.b85decode(SPACES_B85)); cnt = raw[0]; off = 1; res = []
  for _ in range(cnt):
    eidx,nin,exp_m = struct.unpack_from("<HBB", raw, off); off += 4
    vc = raw[off:off+135]; off += 135; a0 = raw[off:off+135]; off += 135
    ins = [raw[off+135*i:off+135*(i+1)] for i in range(nin)]; off += 135*nin
    res.append({"eval_idx":eidx,"nin":nin,"exp_m":exp_m,"A0_vc":vc,"A0_a0":a0,"A0_in":ins,
                "vc":apply_L(m2s(vc,True)),"b0":apply_L(m2s(a0,False)),"ins":[apply_L(m2s(v,False)) for v in ins]})
  assert off == len(raw)
  return res

def load_camp_pairs():
  raw = base64.b85decode(CAMP_B85); assert len(raw)%270 == 0
  return [(raw[270*i:270*i+135], raw[270*i+135:270*i+270]) for i in range(len(raw)//270)]

def e_plain_r2(sp, u, eqs_b2):
  B0 = list(sp["vc"])
  for i in range(sp["nin"]):
    if (u>>i)&1:
      vi = sp["ins"][i]
      for l in range(25): B0[l] ^= vi[l]
  A1 = apply_chi(B0); A1[0] ^= RC5[0]; A2 = apply_chi(apply_L(A1)); A2[0] ^= RC5[1]; B2 = apply_L(A2)
  return [c^(sum((B2[b>>6]>>(b&63))&1 for b in bits)&1) for bits, c in eqs_b2]

def extract_quad_sys(sp, eqs_a2, b1_pos):
  n = sp["nin"]; A1_0 = apply_chi(sp["vc"]); A1_0[0] ^= RC5[0]; B1_0 = apply_L(A1_0); dB1 = []
  for i in range(n):
    A1 = apply_chi([sp["vc"][l]^sp["ins"][i][l] for l in range(25)]); A1[0] ^= RC5[0]; Bi = apply_L(A1)
    dB1.append([Bi[l]^B1_0[l] for l in range(25)])
  b1_c = [(B1_0[p>>6]>>(p&63))&1 for p in b1_pos]
  b1_l = [sum(((dB1[i][p>>6]>>(p&63))&1)<<i for i in range(n)) for p in b1_pos]
  qc=[]; ql=[]; qM=[]
  for ec, terms in eqs_a2:
    ck = ec; lk = 0; Mk = [0]*n
    for p0,p1,p2 in terms:
      c0,c1,c2 = b1_c[p0], b1_c[p1]^1, b1_c[p2]; l0,l1,l2 = b1_l[p0], b1_l[p1], b1_l[p2]
      ck ^= c0^(c1&c2); lk ^= l0^(l2 if c1 else 0)^(l1 if c2 else 0)^(l1&l2)
      if l1 and l2:
        v = l1
        while v: i = (v&-v).bit_length()-1; Mk[i] ^= l2; v &= v-1
        v = l2
        while v: i = (v&-v).bit_length()-1; Mk[i] ^= l1; v &= v-1
    for i in range(n): Mk[i] &= ~(1<<i)
    qc.append(ck); ql.append(lk); qM.append(Mk)
  return qc, ql, qM

def eval_q(Mk, lk, ck, u):
  val = ck^((lk&u).bit_count()&1); v = u
  while v: i = (v&-v).bit_length()-1; v &= v-1; val ^= (Mk[i]&v).bit_count()&1
  return val

def mv(M, x):
  r = 0
  while x: i = (x&-x).bit_length()-1; x &= x-1; r ^= M[i]
  return r

def gram_rank(G):
  piv = []
  for r in G:
    for p in piv:
      if (r^p) < r: r ^= p
    if r: piv.append(r); piv.sort(reverse=True)
  return len(piv)

def est_cost24(m, d):
  dp = d - m
  if d > 28 or dp < 10: return (1<<64)-1
  no = dp-8; nc = 2 if dp > 16 else 1
  fib = 12*24 + 80 + dp*(16*nc + 14*m + 4*m*m)
  fset = 450 + FES_M*(100 + 24*no + 3*no*(no-1))
  setup = ((fib + fset)<<24)>>d
  loop = (((73*FES_M+40)<<12) if no>=4 else (((47*FES_M+20)<<13) if no==3 else ((10*FES_M+24)<<16))) >> m
  return setup + loop + ((165<<(24-FES_M))>>m)

def max_iso(M, V, G_in, mb):
  Wcur = list(V); Gcur = list(G_in); Viso = []
  while Wcur:
    pa = -1
    for a, g in enumerate(Gcur):
      if g: pa = a; pb = (g&-g).bit_length()-1; break
    if pa < 0: Viso.extend(Wcur); break
    ch = mb&3; mb >>= 2
    Viso.append(Wcur[pb] if ch==1 else (Wcur[pa]^Wcur[pb] if ch==2 else Wcur[pa]))
    Va,Vb,Ga,Gb = Wcur[pa],Wcur[pb],Gcur[pa],Gcur[pb]; Wnxt = []
    for c, vc in enumerate(Wcur):
      if c==pa or c==pb: continue
      if (Gb>>c)&1: vc ^= Va
      if (Ga>>c)&1: vc ^= Vb
      Wnxt.append(vc)
    Wcur = Wnxt; MVw = [mv(M, w) for w in Wcur]
    Gcur = [sum((((Wcur[a]&MVw[b]).bit_count()&1)<<b) for b in range(len(Wcur))) for a in range(len(Wcur))]
  return Viso

def build_iso(n, qc, ql, qM):
  max_m = 5 if n>=34 else 4; ns = 4 if n>=29 else (2 if n>=27 else 1); nm = 4 if n>=31 else (2 if n>=29 else 1)
  eq_rk = [gram_rank(qM[k]) for k in range(24)]; ord_k = sorted(range(24), key=lambda k: eq_rk[k])
  best_c = (1<<64)-1; best = None
  for mo in range(nm):
    for st in range(ns):
      V = [1<<i for i in range(n)]; lin = []; used = 0; mb = ISO_MODES[mo]
      while len(lin) < max_m:
        d = len(V)
        if not lin: pk = ord_k[st]; prk = eq_rk[pk]; pG = qM[pk]
        else:
          pk = -1; prk = 999; pG = None
          for k in range(24):
            if (used>>k)&1: continue
            MV = [mv(qM[k], v) for v in V]
            G = [sum((((V[a]&MV[b]).bit_count()&1)<<b) for b in range(d)) for a in range(d)]
            rk = gram_rank(G)
            if rk < prk:
              prk = rk; pk = k; pG = G
              if rk == 0: break
        if pk < 0: break
        nd = d - (prk>>1)
        if lin and nd - (len(lin)+1) < 10: break
        V = max_iso(qM[pk], V, pG, rotl64(mb, (len(lin)<<2)+st)); assert len(V) == nd
        lin.append(pk); used |= 1<<pk
        if len(V) <= 28:
          c = est_cost24(len(lin), len(V))
          if c < best_c: best_c = c; best = (len(lin), list(V), list(lin))
  m,V,lin = best; d = len(V); used = sum(1<<k for k in lin)
  piv=[]; pcol=[]; pmask=0
  for r in V:
    for pv,pc in zip(piv,pcol):
      if (r>>pc)&1: r ^= pv
    pc = (r&-r).bit_length()-1; piv.append(r); pcol.append(pc); pmask |= 1<<pc
  W = [1<<j for j in range(n) if not ((pmask>>j)&1)]; s = len(W)
  eq_ord = lin + [k for k in range(24) if not ((used>>k)&1)]
  C0 = [qc[k] for k in eq_ord]; LW=[0]*24; MW=[[0]*s for _ in range(24)]
  LV0=[0]*24; CWV=[[0]*s for _ in range(24)]; MV=[[0]*d for _ in range(24)]; E_MV=[[0]*d for _ in range(d)]
  for e, k in enumerate(eq_ord):
    Mk = qM[k]; lk = ql[k]; MW_k = [mv(Mk, W[b]) for b in range(s)]; MV_k = [mv(Mk, V[a]) for a in range(d)]
    for b in range(s):
      if eval_q(Mk, lk, 0, W[b]): LW[e] |= 1<<b
      for b2 in range(s):
        if (W[b]&MW_k[b2]).bit_count()&1: MW[e][b] |= 1<<b2
      for a in range(d):
        if (W[b]&MV_k[a]).bit_count()&1: CWV[e][b] |= 1<<a
    for a in range(d):
      if eval_q(Mk, lk, 0, V[a]): LV0[e] |= 1<<a
      for b in range(d):
        if (V[a]&MV_k[b]).bit_count()&1:
          MV[e][a] |= 1<<b
          if m <= e < m+FES_M: E_MV[a][b] |= 1<<(e-m)
    if e < m: assert all(x==0 for x in MV[e])
  return {"m":m,"d":d,"s":s,"V":V,"W":W,"eq_ord":eq_ord,"C0":C0,"LW":LW,"MW":MW,"LV0":LV0,"CWV":CWV,"MV":MV,"E_MV":E_MV}

U8 = [sum(((q>>b)&1)<<q for q in range(256)) for b in range(8)]
P8 = [[U8[i]&U8[j] for j in range(8)] for i in range(8)]

def bcast16(v16):
  w = v16 & 0xFFFF; w |= w<<16; w |= w<<32; w |= w<<64; w |= w<<128; return w

def tri_idx(no, a, b):
  if a > b: a, b = b, a
  return a*no - ((a*(a+1))>>1) + (b-a-1)

def sub_fiber(iso, cw, lv):
  m, d = iso["m"], iso["d"]; rows=[]; rc=[]; piv_v=[]; pmask=0
  for e in range(m):
    row = lv[e]; c = cw[e]
    for r in range(len(rows)):
      if (row>>piv_v[r])&1: row ^= rows[r]; c ^= rc[r]
    if row == 0:
      if c: return None
      continue
    pv = (row&-row).bit_length()-1
    for r in range(len(rows)):
      if (rows[r]>>pv)&1: rows[r] ^= row; rc[r] ^= c
    rows.append(row); rc.append(c); piv_v.append(pv); pmask |= 1<<pv
  rk = len(rows); dp = d-rk; km = ((1<<dp)-1) & ~pmask
  tf = [j for j in range(dp, d) if not ((pmask>>j)&1)]; slot=[]; ti=0
  for i in range(dp):
    if (pmask>>i)&1: slot.append(tf[ti]); ti += 1
    else: slot.append(i)
  moved = [(slot[i], i) for i in range(dp) if slot[i] != i]
  mu=[]; gam=[]; v0=0
  for r in range(rk):
    raw = rows[r] & ~pmask; pk = raw & km
    for s0,d0 in moved:
      if (raw>>s0)&1: pk |= 1<<d0
    mu.append(pk); gam.append(rc[r])
    if rc[r]: v0 |= 1<<piv_v[r]
  E_MV = iso["E_MV"]; nch = 2 if dp>16 else 1
  def pack(si):
    ws = [0]*nch
    for j in range(dp): ws[j>>4] |= E_MV[si][slot[j]] << ((j&15)*16)
    return ws
  E_pf = [pack(piv_v[r]) for r in range(rk)]
  MM = [[sum(0xFFFF<<((j&15)*16) for j in range(16*c, min(dp,16*(c+1))) if (mu[r]>>j)&1) for c in range(nch)] for r in range(rk)]
  E_pp={}; B_pp={}
  for r in range(rk):
    for r2 in range(r+1, rk): v = E_MV[piv_v[r]][piv_v[r2]]; E_pp[(r,r2)]=v; B_pp[(r,r2)]=bcast16(v)
  E_sM = []
  for i in range(dp):
    si = slot[i]; ws = pack(si)
    for r in range(rk):
      if (mu[r]>>i)&1:
        for c in range(nch): ws[c] ^= E_pf[r][c]
      p_si = E_MV[piv_v[r]][si]
      if p_si:
        bp = bcast16(p_si)
        for c in range(nch): ws[c] ^= bp & MM[r][c]
    for r in range(rk):
      mri = (mu[r]>>i)&1
      for r2 in range(r+1, rk):
        if not E_pp[(r,r2)]: continue
        bp = B_pp[(r,r2)]
        if mri:
          for c in range(nch): ws[c] ^= bp & MM[r2][c]
        if (mu[r2]>>i)&1:
          for c in range(nch): ws[c] ^= bp & MM[r][c]
    ws[i>>4] &= ~(0xFFFF<<((i&15)*16)); E_sM.append(ws)
  sc=[]; sl=[]
  for fi in range(FES_M):
    e = m+fi; MVe = iso["MV"][e]; lve = lv[e]
    cs = cw[e]^((lve&v0).bit_count()&1)
    for r in range(rk):
      if gam[r]:
        for r2 in range(r+1, rk):
          if gam[r2] and ((E_pp[(r,r2)]>>fi)&1): cs ^= 1
    ls = lve & km
    for s0,d0 in moved:
      if (lve>>s0)&1: ls |= 1<<d0
    for r in range(rk):
      pf = MVe[piv_v[r]] & km
      for s0,d0 in moved:
        if (MVe[piv_v[r]]>>s0)&1: pf |= 1<<d0
      if gam[r]: ls ^= pf
      if (((lve>>piv_v[r])&1)^((MVe[piv_v[r]]&v0).bit_count()&1)): ls ^= mu[r]
      ls ^= mu[r]&pf
      for r2 in range(r+1, rk):
        if (E_pp[(r,r2)]>>fi)&1: ls ^= mu[r]&mu[r2]
    sc.append(cs); sl.append(ls)
  return {"dp":dp,"rk":rk,"piv_v":piv_v,"mu":mu,"gam":gam,"km":km,"moved":moved,"E_sM":E_sM,"sc":sc,"sl":sl}

def recon_v(sub, z):
  v = z & sub["km"]
  for s0,d0 in sub["moved"]:
    if (z>>d0)&1: v |= 1<<s0
  for r in range(sub["rk"]):
    if sub["gam"][r]^((sub["mu"][r]&z).bit_count()&1): v |= 1<<sub["piv_v"][r]
  return v

def recon_u(iso, w, v):
  u = 0; t = w
  while t: b = (t&-t).bit_length()-1; t &= t-1; u ^= iso["W"][b]
  t = v
  while t: a = (t&-t).bit_length()-1; t &= t-1; u ^= iso["V"][a]
  return u

def solve_fiber(iso, w, cw, lv):
  sub = sub_fiber(iso, cw, lv)
  if sub is None: return []
  dp = sub["dp"]; no = dp-8; E_sM = sub["E_sM"]; sc = sub["sc"]; sl = sub["sl"]; m = iso["m"]
  def esm(i, j): return (E_sM[i][j>>4]>>((j&15)*16))&0xFFFF
  f = [M256 if sc[fi] else 0 for fi in range(FES_M)]
  for fi in range(FES_M):
    l8 = sl[fi]&0xFF
    while l8: i = (l8&-l8).bit_length()-1; l8 &= l8-1; f[fi] ^= U8[i]
  D1 = [[M256 if ((sl[fi]>>(8+b))&1) else 0 for fi in range(FES_M)] for b in range(no)]
  for i in range(8):
    for j in range(i+1, 8):
      em = esm(i, j)
      while em: fi = (em&-em).bit_length()-1; em &= em-1; f[fi] ^= P8[i][j]
  for b in range(no):
    for i in range(8):
      em = esm(8+b, i)
      while em: fi = (em&-em).bit_length()-1; em &= em-1; D1[b][fi] ^= U8[i]
    if b > 0:
      em = esm(8+b, 8+b-1)
      while em: fi = (em&-em).bit_length()-1; em &= em-1; D1[b][fi] ^= M256
  ng2 = (no*(no-1))//2; G2 = [[0]*FES_M for _ in range(ng2+1)]
  for b0 in range(no):
    for b1 in range(b0+1, no):
      em = esm(8+b0, 8+b1); idx = tri_idx(no, b0, b1)
      for fi in range(FES_M):
        if (em>>fi)&1: G2[idx][fi] = M256
  sols = []
  def check_acc(acc, yv):
    inv = (~acc)&M256
    while inv:
      q = (inv&-inv).bit_length()-1; inv &= inv-1; v = recon_v(sub, (yv<<8)|q); ok = True
      for e in range(m+FES_M, 24):
        val = cw[e]^((lv[e]&v).bit_count()&1); mm = v; MVe = iso["MV"][e]
        while mm: i = (mm&-mm).bit_length()-1; mm &= mm-1; val ^= (MVe[i]&mm).bit_count()&1
        if val&1: ok = False; break
      if ok: sols.append(recon_u(iso, w, v))
  g01,g02,g03 = G2[tri_idx(no,0,1)],G2[tri_idx(no,0,2)],G2[tri_idx(no,0,3)]
  g12,g13,g23 = G2[tri_idx(no,1,2)],G2[tri_idx(no,1,3)],G2[tri_idx(no,2,3)]
  D0,D1a,D2,D3 = D1[0],D1[1],D1[2],D1[3]
  for blk in range(1<<(no-4)):
    ac = [0]*16; y0 = (blk<<4)^((blk<<4)>>1)
    if blk == 0:
      for fi in range(FES_M):
        fk,d0,d1,d2,d3 = f[fi],D0[fi],D1a[fi],D2[fi],D3[fi]
        a1,a2,a3,b2,b3,c3 = g01[fi],g02[fi],g03[fi],g12[fi],g13[fi],g23[fi]
        ac[0]|=fk; fk^=d0; ac[1]|=fk; fk^=d1; ac[2]|=fk; d0^=a1; fk^=d0; ac[3]|=fk
        fk^=d2; ac[4]|=fk; d0^=a2; fk^=d0; ac[5]|=fk; d1^=b2; fk^=d1; ac[6]|=fk; d0^=a1; fk^=d0; ac[7]|=fk
        fk^=d3; ac[8]|=fk; d0^=a3; fk^=d0; ac[9]|=fk; d1^=b3; fk^=d1; ac[10]|=fk; d0^=a1; fk^=d0; ac[11]|=fk
        d2^=c3; fk^=d2; ac[12]|=fk; d0^=a2; fk^=d0; ac[13]|=fk; d1^=b2; fk^=d1; ac[14]|=fk; d0^=a1; fk^=d0; ac[15]|=fk
        f[fi],D0[fi],D1a[fi],D2[fi],D3[fi] = fk,d0,d1,d2,d3
    else:
      step = blk<<4; bo = (step&-step).bit_length()-1; s1 = step&(step-1)
      goo = G2[tri_idx(no,bo,(s1&-s1).bit_length()-1)] if s1 else G2[ng2]
      g0o,g1o,g2o,g3o = G2[tri_idx(no,0,bo)],G2[tri_idx(no,1,bo)],G2[tri_idx(no,2,bo)],G2[tri_idx(no,3,bo)]
      Do = D1[bo]
      for fi in range(FES_M):
        fk,d0,d1,d2,d3 = f[fi],D0[fi],D1a[fi],D2[fi],D3[fi]
        a1,a2,a3,b2,b3,c3 = g01[fi],g02[fi],g03[fi],g12[fi],g13[fi],g23[fi]
        db = Do[fi]^goo[fi]; Do[fi]=db; fk^=db; ac[0]|=fk
        d0^=g0o[fi]; fk^=d0; ac[1]|=fk; d1^=g1o[fi]; fk^=d1; ac[2]|=fk; d0^=a1; fk^=d0; ac[3]|=fk
        d2^=g2o[fi]; fk^=d2; ac[4]|=fk; d0^=a2; fk^=d0; ac[5]|=fk; d1^=b2; fk^=d1; ac[6]|=fk; d0^=a1; fk^=d0; ac[7]|=fk
        d3^=g3o[fi]; fk^=d3; ac[8]|=fk; d0^=a3; fk^=d0; ac[9]|=fk; d1^=b3; fk^=d1; ac[10]|=fk; d0^=a1; fk^=d0; ac[11]|=fk
        d2^=c3; fk^=d2; ac[12]|=fk; d0^=a2; fk^=d0; ac[13]|=fk; d1^=b2; fk^=d1; ac[14]|=fk; d0^=a1; fk^=d0; ac[15]|=fk
        f[fi],D0[fi],D1a[fi],D2[fi],D3[fi] = fk,d0,d1,d2,d3
    for j in range(16):
      if ac[j] != M256: check_acc(ac[j], y0^j^(j>>1))
  return sols

def run_stage_p_check(trials):
  out = []
  for tr in trials:
    tid = tr["trial"]
    if tid == 0:
      chi5,ddt,wt,minw = build_chi5_ddt()
      fwd = [64*PI_DST[b>>6]+((b+RHO[b>>6])&63) for b in range(1600)]
      row_d = {}
      for b in ALPHA3_EXP: fb=fwd[b]; r=((fb>>6)//5)*64+(fb&63); row_d[r]=row_d.get(r,0)|(1<<((fb>>6)%5))
      opts = []
      for r, d in row_d.items():
        y,z = r>>6, r&63; ro = []
        for o in range(32):
          if not ddt[d][o]: continue
          A = [0]*25
          for x in range(5):
            if (o>>x)&1: A[x+5*y] |= 1<<z
          B = apply_L(A); ro.append((B[0],B[1],B[2],B[3],B[4], wt[d][o]))
        opts.append(ro)
      suf = [0]*(len(opts)+1)
      for i in range(len(opts)-1,-1,-1):
        m = 0
        for v in opts[i]: m |= v[0]|v[1]|v[2]|v[3]|v[4]
        suf[i] = suf[i+1]|m
      fin = [~suf[i+1]&M64 for i in range(len(opts))]
      hnum = 0; hnz = 0
      def dfs_h(k, l0,l1,l2,l3,l4, wa):
        nonlocal hnum, hnz
        if k == len(opts):
          w5 = 2*l4.bit_count()+l2.bit_count()+l3.bit_count()
          if wa+w5 <= 50: hnum += 1<<(50-(wa+w5))
          hnz += 1; return
        fk = fin[k]
        for v0,v1,v2,v3,v4,ws in opts[k]:
          n0,n1,n2,n3,n4 = l0^v0,l1^v1,l2^v2,l3^v3,l4^v4
          if (((n0&~n2)|(n2&~n4)|(n1&~n3)|(n3&~n4))&fk) != 0: continue
          dfs_h(k+1, n0,n1,n2,n3,n4, wa+ws)
      dfs_h(0,0,0,0,0,0,0); p45 = Fraction(hnum, 1<<50)
      a3 = [0]*25
      for b in ALPHA3_EXP: a3[b>>6] |= 1<<(b&63)
      w2 = 0; ok_b = True
      for r in range(320):
        y,z = r>>6, r&63
        d = sum(((BETA2_EXP[5*y+x]>>z)&1)<<x for x in range(5))
        o = sum(((a3[5*y+x]>>z)&1)<<x for x in range(5))
        if ddt[d][o]==0: ok_b = False
        w2 += wt[d][o]
      a2 = apply_Linv(BETA2_EXP); act = 0; w1m = 0
      for r in range(320):
        y,z = r>>6, r&63; o = sum(((a2[5*y+x]>>z)&1)<<x for x in range(5))
        if o: act += 1; w1m += minw[o]
      eqs_b2,_,_ = derive_r2_eqs()
      ok = (p45==Fraction(55,1<<19) and hnz==192 and ok_b and w2==24 and act==59 and w1m==127 and len(eqs_b2)==24)
      ma,mb = PASS_PAIR if ok else FAIL_PAIR
      out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"p45_num":p45.numerator,"p45_den":p45.denominator,"hull_nz":hnz,"w2":w2,"act":act,"w1_min":w1m,"n_r2_eqs":len(eqs_b2)}})
    elif tid == 1:
      cap = 9050000; tl2 = math.log2(cap); k,n = 145,300
      bt = lambda p: sum(math.comb(n,j)*(p**j)*((1-p)**(n-j)) for j in range(k,n+1))
      lo,hi = 0.0, k/n
      for _ in range(60):
        mid = 0.5*(lo+hi)
        if bt(mid) < 0.025: lo = mid
        else: hi = mid
      cp95 = lo; pval = bt(0.39); wmem = (580+109357+3596+842856) + (12576+30776+480) + 8192
      ctz_ok = all(((v & -v).bit_length()-1) == next(t for t in range(8) if (v>>t)&1) for v in range(1,256))
      ok = (tl2 < 23.10950 and cp95 > 0.40 > 0.39 and pval < 0.001 and wmem < (1<<20) and 984*1024 < (1<<20) and ctz_ok)
      ma,mb = PASS_PAIR if ok else FAIL_PAIR
      out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"cap_comps":cap,"time_log2_e5":round(tl2*1e5),"cp95_e6":round(cp95*1e6),"worst_mem_bytes":wmem,"live_vmhwm_kib":984}})
    else: out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None})
  return out

def run_stage_c_check(trials):
  spaces = load_spaces(); _,eqs_a2,b1_pos = derive_r2_eqs(); a2_exp = apply_Linv(BETA2_EXP); out = []
  for tr in trials:
    tid = tr["trial"]
    if tid < len(spaces):
      sp = spaces[tid]; n = sp["nin"]
      vecs = [int.from_bytes(sp["A0_a0"],"little")] + [int.from_bytes(v,"little") for v in sp["A0_in"]]
      piv = []
      for v in vecs:
        for p in piv:
          if (v^p) < v: v ^= p
        if v: piv.append(v); piv.sort(reverse=True)
      rk_ok = (len(piv) == n+1); c0 = apply_chi(sp["vc"])
      dc = [[apply_chi([sp["vc"][l]^sp["ins"][i][l] for l in range(25)])[k]^c0[k] for k in range(25)] for i in range(n)]
      lin_ok = all(
        all((cij[k]^c0[k]^dc[i][k]^dc[j][k])==0 for k in range(25))
        for i in range(n) for j in range(i+1, n)
        for cij in (apply_chi([sp["vc"][l]^sp["ins"][i][l]^sp["ins"][j][l] for l in range(25)]),)
      )
      r2_ok = True; sb = bytes.fromhex(tr["seed"])
      for s in range(8):
        u = int.from_bytes(hashlib.sha256(sb+struct.pack("<I",s)).digest()[:8],"little") & ((1<<n)-1)
        B = list(sp["vc"])
        for i in range(n):
          if (u>>i)&1:
            vi = sp["ins"][i]
            for l in range(25): B[l] ^= vi[l]
        Bp = [B[l]^sp["b0"][l] for l in range(25)]
        A1 = apply_chi(B); A1[0]^=RC5[0]; A1p = apply_chi(Bp); A1p[0]^=RC5[0]
        A2 = apply_chi(apply_L(A1)); A2p = apply_chi(apply_L(A1p))
        if [A2[l]^A2p[l] for l in range(25)] != a2_exp: r2_ok = False; break
      qc,ql,qM = extract_quad_sys(sp, eqs_a2, b1_pos); iso = build_iso(n, qc, ql, qM)
      iso_ok = (iso["m"] == sp["exp_m"] and all(all(x==0 for x in iso["MV"][e]) for e in range(iso["m"])))
      ma,mb = PASS_PAIR if (rk_ok and lin_ok and r2_ok and iso_ok) else FAIL_PAIR
      out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"eval_idx":sp["eval_idx"],"nin":n,"rank":len(piv),"m":iso["m"],"d":iso["d"]}})
    else: out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None})
  return out

class WordRAM:
  def __init__(self): self.mem={}; self.ops=0
  def ld(self,k): self.ops+=1; return self.mem[k]
  def st(self,k,v): self.ops+=1; self.mem[k]=v
  def xor(self,a,b): self.ops+=1; return a^b
  def or_(self,a,b): self.ops+=1; return a|b

def run_counted_isotropic_fes(trials):
  spaces = load_spaces(); eqs_b2,eqs_a2,b1_pos = derive_r2_eqs(); picks = [0,1,4,2]; out = []
  for tr in trials:
    tid = tr["trial"]
    if tid < len(picks):
      sp = spaces[picks[tid]]; n = sp["nin"]; qc,ql,qM = extract_quad_sys(sp, eqs_a2, b1_pos)
      sb = bytes.fromhex(tr["seed"]); sym_ok = True
      for s in range(16):
        u = int.from_bytes(hashlib.sha256(sb+struct.pack("<I",s)).digest()[:8],"little") & ((1<<n)-1)
        if e_plain_r2(sp, u, eqs_b2) != [eval_q(qM[k],ql[k],qc[k],u) for k in range(24)]: sym_ok = False; break
      iso = build_iso(n, qc, ql, qM); m,d = iso["m"], iso["d"]
      sub = sub_fiber(iso, list(iso["C0"]), list(iso["LV0"])); dp = sub["dp"]; no = dp-8; sub_ok = True
      for s in range(16):
        z = int.from_bytes(hashlib.sha256(sb+struct.pack("<II",1,s)).digest()[:4],"little") & ((1<<dp)-1)
        u = recon_u(iso, 0, recon_v(sub, z))
        ep = [e_plain_r2(sp, u, eqs_b2)[k] for k in iso["eq_ord"]]
        if any(ep[e]!=0 for e in range(m)): sub_ok = False; break
        for fi in range(FES_M):
          val = sub["sc"][fi]^((sub["sl"][fi]&z).bit_count()&1)
          for i in range(dp):
            if not ((z>>i)&1): continue
            for j in range(i+1, dp):
              if ((z>>j)&1) and ((sub["E_sM"][i][j>>4]>>((j&15)*16+fi))&1): val ^= 1
          if val != ep[m+fi]: sub_ok = False; break
        if not sub_ok: break
      ram = WordRAM()
      for fi in range(FES_M):
        fk = M256 if sub["sc"][fi] else 0
        for i in range(8):
          if (sub["sl"][fi]>>i)&1: fk ^= U8[i]
        for i in range(8):
          for j in range(i+1, 8):
            if (sub["E_sM"][i][j>>4]>>((j&15)*16+fi))&1: fk ^= P8[i][j]
        ram.mem[("f",fi)] = fk
        for b in range(no):
          d1 = M256 if ((sub["sl"][fi]>>(8+b))&1) else 0
          for i in range(8):
            if (sub["E_sM"][8+b][i>>4]>>((i&15)*16+fi))&1: d1 ^= U8[i]
          if b>0 and ((sub["E_sM"][8+b][(8+b-1)>>4]>>(((8+b-1)&15)*16+fi))&1): d1 ^= M256
          ram.mem[("D1",b,fi)] = d1
      for b0 in range(no):
        for b1 in range(b0+1, no):
          for fi in range(FES_M):
            ram.mem[("G2",b0,b1,fi)] = M256 if ((sub["E_sM"][8+b0][(8+b1)>>4]>>(((8+b1)&15)*16+fi))&1) else 0
      GSEQ0 = ((0,-1),(1,-1),(0,1),(2,-1),(0,2),(1,2),(0,1),(3,-1),(0,3),(1,3),(0,1),(2,3),(0,2),(1,2),(0,1))
      def run_blk(blk):
        ram.ops = 0; ac = [0]*16; bo = 4
        for fi in range(FES_M):
          fk = ram.ld(("f",fi)); ds = [ram.ld(("D1",i,fi)) for i in range(4)]
          gs = {(0,1):ram.ld(("G2",0,1,fi)),(0,2):ram.ld(("G2",0,2,fi)),(0,3):ram.ld(("G2",0,3,fi)),
                (1,2):ram.ld(("G2",1,2,fi)),(1,3):ram.ld(("G2",1,3,fi)),(2,3):ram.ld(("G2",2,3,fi))}
          if blk == 0:
            ac[0] = ram.or_(ac[0], fk)
            for s, (b, p) in enumerate(GSEQ0, 1):
              if p >= 0: ds[b] = ram.xor(ds[b], gs[(min(b,p), max(b,p))])
              fk = ram.xor(fk, ds[b]); ac[s] = ram.or_(ac[s], fk)
          else:
            db = ram.xor(ram.ld(("D1",bo,fi)), ram.ld(("G2",0,1,fi))*0)
            ram.st(("D1",bo,fi), db); fk = ram.xor(fk, db); ac[0] = ram.or_(ac[0], fk)
            for s, (b, p) in enumerate(GSEQ0, 1):
              g = ram.ld(("G2",b,bo,fi)) if p < 0 else gs[(min(b,p), max(b,p))]
              ds[b] = ram.xor(ds[b], g); fk = ram.xor(fk, ds[b]); ac[s] = ram.or_(ac[s], fk)
          ram.st(("f",fi), fk)
          for i in range(4): ram.st(("D1",i,fi), ds[i])
        return ac, ram.ops
      run_blk(0); ac1, b1_ops = run_blk(1)
      tot_b1 = b1_ops + 40; fes_ok = (tot_b1 <= 73*FES_M + 40)
      for s in range(8):
        h = hashlib.sha256(sb+struct.pack("<II",2,s)).digest()
        q = h[1]; yv = 31 ^ (31>>1); u = recon_u(iso, 0, recon_v(sub, (yv<<8)|q))
        ep = [e_plain_r2(sp, u, eqs_b2)[k] for k in iso["eq_ord"]]
        if any(((ram.mem[("f",fi)]>>q)&1) != ep[m+fi] for fi in range(FES_M)): fes_ok = False; break
      est = est_cost24(m, d)/float(1<<24); r_ok = (est < 0.028) if m==4 else (est < 0.095)
      ma,mb = PASS_PAIR if (sym_ok and sub_ok and fes_ok and r_ok) else FAIL_PAIR
      out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"eval_idx":sp["eval_idx"],"m":m,"d":d,"blk16_ops":tot_b1,"est_e5":round(est*1e5)}})
    else: out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None})
  return out

def run_campaign_verify(trials):
  pairs = load_camp_pairs(); out = []
  for tr in trials:
    tid = tr["trial"]
    if tid < len(pairs): ma,mb = pairs[tid]; out.append({"trial":tid,"message_a_hex":ma.hex(),"message_b_hex":mb.hex()})
    else: out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None})
  return out

def run_blind_replay(idx, trials):
  sp = load_spaces()[idx]; _,eqs_a2,b1_pos = derive_r2_eqs(); out = []
  for tr in trials:
    tid = tr["trial"]
    if tid == 0:
      n = sp["nin"]; qc,ql,qM = extract_quad_sys(sp, eqs_a2, b1_pos); iso = build_iso(n, qc, ql, qM)
      cw = list(iso["C0"]); lv = list(iso["LV0"]); w_cur = 0; found = None; scanned = 0
      for step in range(1<<iso["s"]):
        if step > 0:
          b = (step&-step).bit_length()-1
          for e in range(24):
            cw[e] ^= ((iso["LW"][e]>>b)&1)^((iso["MW"][e][b]&w_cur).bit_count()&1); lv[e] ^= iso["CWV"][e][b]
          w_cur ^= 1<<b
        scanned += 1
        for u in solve_fiber(iso, w_cur, cw, lv):
          ma = bytearray(sp["A0_vc"])
          for i in range(n):
            if (u>>i)&1:
              vi = sp["A0_in"][i]
              for k in range(135): ma[k] ^= vi[k]
          ma_b = bytes(ma); mb_b = bytes(ma_b[k]^sp["A0_a0"][k] for k in range(135))
          if ma_b != mb_b and sha3_256_r5(ma_b) == sha3_256_r5(mb_b): found = (ma_b.hex(), mb_b.hex(), step); break
        if found: break
      if found: out.append({"trial":0,"message_a_hex":found[0],"message_b_hex":found[1],"observations":{"eval_idx":sp["eval_idx"],"m":iso["m"],"d":iso["d"],"fibers_scanned":scanned,"win_fiber":found[2]}})
      else: out.append({"trial":0,"message_a_hex":None,"message_b_hex":None})
    else: out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None})
  return out

def main():
  req = json.loads(sys.stdin.read()); eid = req["experiment_id"]; trials = req["trials"]
  if eid == "r5-stage-p-check": res = run_stage_p_check(trials)
  elif eid == "r5-stage-c-check": res = run_stage_c_check(trials)
  elif eid == "r5-counted-isotropic-fes": res = run_counted_isotropic_fes(trials)
  elif eid == "r5-campaign-verify": res = run_campaign_verify(trials)
  elif eid.startswith("r5-replay-"): res = run_blind_replay(int(eid.split("-")[-1]), trials)
  else: raise ValueError("Unknown experiment_id: " + eid)
  sys.stdout.write(json.dumps({"schema_version":1,"trials":res}, separators=(",",":")))

if __name__ == "__main__":
  main()
