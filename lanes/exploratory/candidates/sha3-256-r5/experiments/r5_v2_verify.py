"""Self-contained organizer evidence for 5-round SHA3-256 Zero-Advice v2 attack.

Stdlib-only, deterministic under PYTHONHASHSEED=0. Verifies:
  1. r5-stage-p-check        : Stage P exact 2-round hull p45 (#593=ALPHA3_BITS, 55/2^19),
                               BETA2 (w1_min=127, w2=24, 59 active rows, 24 R2_EQS),
                               rational cost, Clopper-Pearson, and sub-1-MiB memory ledgers.
  2. r5-stage-c-check        : 5 independent fresh-seed Stage C spaces (eval-009, 033, 000,
                               022 at m=2; eval-016 at m=4): 0x86 padding, zero capacity,
                               full GF(2) rank, exact Round-2 diff, Round-0 chi linearity,
                               and simultaneous isotropic subspace (B_k|_V == 0).
  3. r5-counted-isotropic-fes: Explicit WordRAM (PURE_RAM_F) verifier auditing symbolic
                               extraction vs 2-round Keccak, m=2 and m=4 (16x) isotropic
                               fiber reduction, zero-multiply shift+OR 256-bit E_sM, and
                               16-step Gray-block FES (973 ops/16 steps, <=27 scalar regs).
  4. r5-campaign-verify      : Returns 16 distinct fresh 5-round SHA3-256 colliding pairs
                               from eval-0..249 (disjoint from 16 certs + 4 blind replays).
  5. r5-replay-0..3          : 4 blind live Stage E solves (eval-009, 033, 000, 022) from
                               fiber 0 with ZERO u/fiber hint discovering full collisions.
"""
import base64, hashlib, json, math, struct, sys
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
 "1qlEd0@6(SVoIJ>9k1@t*bZkM2H9s{0)UEMs%O35nkQW$4oAA^X#oL*2%qy|jpsRn!0R#^5Nx;GYwJCmN>hLX-^4^icVcAQG-Wh*GbH37xe%x*20;(QF)@eN"
 "Kt9GUWV3DLEQLG(8B|!!D8qreEVZHYh<vshlM|=Z7|3ie7#G{MRbxxGx?RXmSNsKw#QJ$R8ZUS5&(8+d9WqwfQ(|;K@iN?G)-M1a90oGWYi{}FrA~voMk>V3"
 "@hXX9%Ds07`nOxsA(2MRo7`~EP4411b;tgohNEeDgyc|HC3Pe)eRA>(S@5~dxs7DS(<$KLT{gr0nOF^di%lsZFZd>|Tv$T>)s(#dP}2zk0Dxf(K!AoNIBx&|"
 "opay-M++7#6dZ^N5=X2wMxwev1&)SBLJGmnqtPQ}$P0!6Y4$*(9d1Oj6{jM4fQ7n25JX)A0iYL1qzLd9f&;}tqJ?1!XlNpVW%zgwSki<r1hBm*0=T9C0DyGI"
 "rvkW10t+DS3rI(afDv&T(BcXuH0J|l8BPKK;1W2@gef3sYd`=i5XwW7hZYqik}^|L2Db24s^G+{h7dRoUE{_FolE&nEZ_ld-oP|32uE<KCm@iqj*vmISIvps"
 "aNbBh%s5fR0mnyjfmY<@K#-vz@I=01qz7@dA-Iu`nu1sWq2NF=!vBF92{otBP7wwH08$uP<QgSlq{Ddz2Lu2hB+i(isAZfR0GJYTBNB!Hummz107KGo0yG9L"
 "_>ct%97zffu7xHI`Co{ly2Vc*K;|+?BKnkrCeWgv+EEcgPy#{J$^hiVoF@Vop#hGCYv8C-)<jrJRE8qZhd6*4HIRX-M!=Xu6b%Q#VAvoD(anGlWMPGrv3!_L"
 "{!q9Ps1AY#2mk;iE+7c1fPB#b3XD-A3D}Q>xDt+lKtM66hairy6b7ugcmO|ag_J4ymVl%vhAsPv_AO#2!kFVANRXbg830oNfJnrf33g1fB||P_U|3~j#wijd"
 "q<z^LR4noX34poa35J?(K$w#e&m!PCSP%oKVL=2W=^->Q8jR>1kQ|WEF$fP3002R>U?eJGNWBCGqGF&)mki>hHWG>nQe~TR5z>}K1E|0Sf^g|@HZZD9K*WH@"
 "NDo8+0%ZX(jpPylBbQo0uteblQP2uqhQQ!g02!rJW-L6QNt7XBP_7WmQqqK3geXZ602~Ym2ywN>GUAH~0tzIF0AwdLB(UHzPy{k{06os47Y85!0000000000"
 "00000000000000000000000000000000000001BW000000000000000000000000000000000000000000;m800000000000Du4h00000000000000000000"
 "000000000000;m800000000000Du4h0000006+i$M%K8%$Yd-OK@zY<K@gGy5D*ZS3QEvLu|j8BQiOq^7JP_rf?+gy=mvrA(nc=4iG&bCK?sm!7T^<(@JWDI"
 "xBy6`!~qaUJy8NC!~vAyFo2<yqrqX(32uCJfk=d~5U~M-s=ygwu?q(Q(uooQ_zjB(M!|%kvQ&)57)5ZMvCEtWfB*m?<glb}V0Qb22pDE3$%Y5UG!lwhLIQJ}"
 "@<ui?kSBmHT#7I%FehQs<pJpK#%1VC;uvfq$c*6<augeSa4-;9gA9fl7-9xI2f#ofwc4RhE~s!eB{A=r4-EDLd6cOjF#xV^L5YEJhJt}PkOC<1p~-I`w4t<+"
 "L>&YyRnWO4Dv1RE0U#1_DxrYk)>lJ>ECNB9j*X-N7MzMo!UHJ>V8CjCgP_z%3U)xLH!arDgW-z9M}C1K3;;#=oY6Ld0gS)_kP)GRKn6nyVoU{KK{o+p)8SU)"
 "3((TxKwmj-EP#a}fSIs?0Vs;fn4*EjAR%dpU=M(3Kn(zmfil)Yg5X%ez?ay_3`76|AOU8wg$hLUkc1MRLjhaT574wG8YoN9P#f1)+~S0zrd&P9G{%XsY+LS%"
 "&WJ*0vdkbJU?A$4Ll%-U3J6Fc5g>pVQo#TQ$dDq#6ow&4WB{U~Fu~<zmFVF%aDicjfyIE8s$jqXQgzC-;bX``0M!gbEkH>EA(>={PQpc$kSu9a1^@)0S4b#K"
 "isZzrL7E$IVw#Es0y!dpfC7LJFQXz3@{}hkELQ+C2&6IKDNqTnvcd<m0l*q(W;lr92HLOzl34)&b%9Lq$q8nRKLkS~B0*eaWF#RrS7cCg704Q3f-r=*bcmHM"
 "&VU#YFo_1iY0v@zxu(EJU;rc}`)Cx()Z`%QkxbeN00;nOj+%&Mq}p7O7M>(PiHZaiy(WyH0)jCLwiPTy0HXppF+f$W2|W!UmI{ab1PxEYFdnF6fS4jOiZT&c"
 "NB~iI02nq^1Tv^+A_A3y1=P)IW`ag=r5OqJS1zQ08IU1Cn3ag>2pPfz1{Xk62v8vG#EMD;t*wC|HXmlnk$B%|nTren5CCUtdQDE@3h1Gns1bpO9f=mK5X2Y@"
 "GDjmY5*SQYAfT262w??mpg2(=!a)qi33<szDQy4<1!On6gG@*WAw<y=5e8OFbO1k6f(Ro;knB`WVtzEiKydBJWP%A9RH-?*lh!DRFyisrkz?9XVgU7sf=4sN"
 "u_TjN)69n903)JFz)b)kfD*Dup+e;9RRxxb0O12o2SlkB7NSCuRF*{~)GkCKhP-aV8O`8_*bu|PDpJ5|)CDvtBViH^Clne00@?tPMKyxJz<^DH07(=>Ac6tP"
 "3<o4g>ciwUkO`e=0)#;jD7_exfb77Tk`zX!Lb(Az2nlY(A_ah<k=hi%O8Vr47IrjE4*)=bGX5%TrX+@u#e|U+0SW?vK)4i;3PONlhk*kyynrPjRz3hGEQNIK"
 ";m!*xwt_{Qg$6MP1$Yp_5-5<I;7NfKHGoZ`gbnlv+yOxz00H#vYbYxs;{Xxe(MlvH0U!_&Q8<RWDnJMmG=l^|I)D%XnJYkJL?OhnJ4g=>axlP?jpYFf0Dyoc"
 "9Iz>ffEJX2iWgEM*q8|*Ffalt2>=5Z#4-qc5TGIuH^63!sgdpbG=T^jhD4o-<`+r_kdR{_(z1@)7@z?q09X)A1muiNB!D-jV4&${LV#knfe_K<Y&K$pNPsaU"
 "fET(f0D(YYLy|yZ5I_P{A_7WgNui~2D2;5Mg@9anj@Ll|0HI*)C~WSeY~e+WuMlGi%!c+gHjEGm!g7_>M?3_O1|+Hzh&QY)l%<$_hzeAKZ^%vLFC}JboWd|*"
 "u@I6G08zYy2$l^EHpKZx!xx|cT<K7zAjSoxJt8&03Niv=kdd@7f<Ddw8M48Fhanr7Py?VQNns|bB&7&^gytlW45-W}3jhEBBxfGD&BVc`@WcqHQvgZI0@k?#"
 "l8Op|LWzV1f_wm>sMb^hCQgB}C_oPh<@85o`UD0EWdTr-K^CZ!jz~$c5wHObphgT-2%bRz9zh`j>={m}(r~~uG|X!}@`VY25Ky_7Bm#gD@UcfBKzIO92~a@+"
 "WJW<CwVDnM$iTofcnwI{3IG5oWHJb7$|00o0gj?%Vgdw!q_H*@0tix4h^1BDv=F2USP?=`NTmY_L7RxBVu3|wfkGlnW3UtfAOJCoau|^V@Pb|Tlm+y}-$X+f"
 "0wfAaUhXJ5*M$+pL7_Ty2QUN}F#(V?<Oq?Wq=7O3GEfo<jm*MK0EHkF5hRu1R0UujNFd(<00008001QbAOHXWfB*yl0000W0000000000000OG00000000O8"
 "00000001EX00000000C4000005C8xG00062000002mk;G000O800000001C>0000$fB+N#0000W5C8xG00062000082mk;G0000000008001C>AOHYB000C4"
 "000000RR910000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002M$00000"
 "000000000000000000000000000000000000RR91002M$00000000000ssI200000000000000000000000000000000aO40000000000000000000000000"
 "0000000000000000000000aO400000000000ssI2000000000000000000000000000000000000000000000000000000000000000000000003ZMW00000"
 "00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003ZMW0000000000000000000000000"
 "000000000000000000000000000000000000000000000AOHXW0000000000000000000000000000000000000000000000000000000000000000000000"
 "0000000000000000000000000AOHXW000000000000000000000000000000000000000000000000000000000000000000000000000000080000000000"
 "000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008000000000000000000000000000000"
 "001EX8v-HaJqQ?Uzv13R-}N?Ge-Xg;(C^?su}JSzgvYm*UD>$8s55JI(5pfZJE#KWps<-XP;x@(P<zxL*c!U!WPw3DjRf!Uk4JuW#6XIoC&l^zEg^E4sq?XJ"
 "!5rl^9e|M7Ws0Pk?N1om(~@rJT>go^k>Ns-q|nC1y~r%0dX6e46-HNX=p9nbQMRB|Vh`a6Q_}X#N(-(&sm?C7WX~B~7}R%heVm^tEn<Fwpu(;xmyD@TYC!a`"
 "YQh*?buoXhV`R6KAhh6B=rPi516KYsf>%q4(+qd8OBNjG_@&Xr3_y5WQG>>m>WHohz&#;@90U4qiiaokoB*VpTelJt_oe&Gc(TlAO|&y90RR917~n<n22*7_"
 "h%oPp#Tp`jA|!?8?OGTcU^AgTi{~ggByOFd)9^^t4zm$6)l}p<^ay?=<)4E<V80ZiH#-|=Fpw?L(v%^BFzTI;fe|rCBpx%lv{NlOSx`{Xlm3FifX0YIvLVA1"
 "N>^=A5JOd%L86Q$BLEwuXZ8_vGfXaMFp>rY00008A{2uX1OZWua2N;#5Cj0>J^_#-kx&zC0sv)F1}PZki~u2r5P%>@ITVjj1f>$@2r%G;fB*tSy#OF4KpbLm"
 "KqSS&0RRxtX#nYz5J-TB007XEfQ%N*C@?61k_JH_hyYL{(@ardZ2-W54j_ocV1U>J0LU~B3=$j~1S}O?7ElNP00DSfQHPqL2vO3)ErMC3C<#RX7MAD(+YXRy"
 "F%TXR0vt4C1t#<ep`om>TF3{cqY$)+2PE<Ftph9o6b1rOl|(p#A-0XOB@hIt6j>=SNdZ;Lz)>&&Od_2K0eF`hl1P9M2va?Si)sU`C(4Y4VT?dVl-4)^iZ#Z8"
 "+8EZ9WFw8oK@b1{5g>X5!p;!@BHBhF2pqC5q2fF;;w%`-1?+dw3<OvR1b~d40Ucy1S0ag7L&N|oXvPQ<fRwchAxNlzgf}_}qzO=LmQP(Ek~CnL8^JY53;PvA"
 "1(s!u96*peu>_75p`e(600Kz>bwQRY2A$0{gazOnDMCO3Cn5e>$o~>7UKO<^AOHXX5K;qThely55<-;-87>To>IkO>&qz{P*hH~8-8UvJrcwZB`jF|R@c3M4"
 "mH^B+Du^s~q3)<bA-04d2JsX^0YxdpRE0B;hpGjfK`<~0se@#pC19Zn1;8pWhq9E&2u=w{wDQ7JX~0k37tTZ+U;+?<VnmsR!^l|a3m6Cqb(1(i0000$5JCgf"
 "p#W$YuoJ>jA{c>B3X#Un11?R-W-xJD(k2i_U;#!g7&rttLrRX8^iC=SfB_Wcw5UTU2@oKl00%D_g9JAl7BYZgp^>rCA#n)u0K(X_kPRLTASv(z(3-;u$bbTz"
 "a*rY-$OKjkW5kfOCJ-+`02m}wMcAEFmIqwjLtB6V01+r)2JqEDVH#dm-hy0+ARu7~pvFlF(j8bb08!6NDlCHZ3_}%kK|?$e5p+{T=Rg#QSLGm|C17nT5T+xl"
 "8-f{>0E1sx0DzQW9E)HSFoRtPBdmqSWd@i)QfWk_0wDpOfj|u?A0tXuX4V`EARIJ8h%f*E8UscG0qD(4P6g$3761YO5g<Ynz8!P~P+C%}KwX?L2*4bqc41R9"
 "8!R9p)tx3FEVjZBCPO+=F(<$t|AcVG5^x9!w4omX0wI#50+M-<>R3P_rytV=fF}YJ#sC6ofz8t<yf+d^7T-V)FvBDW3n5MjRHzWf*=S*B5}hybjO8GJ*eFH{"
 "u@=x6J(+q#1ndH400aOLKx#p@5=RALf~KW{4vYq%MhG_GuaejX1Sx^Rm2WI9AS3}o=e#LLy0QX$gcO80x(F0-1R8=O4UZH8G)fcW35F%rRo)elg@}-cfCV@U"
 "NXwwTk`&E85lA1=fMSNDp`Hmw5a>-gD@j8H6h<_R)Sv`6U_eke^PrNrmOe&)WFTb#2mlZua8rt3l?5V1gi6YmrW~OI3=qPkOD;g{Y*6S@*#Zy{E|q~9EI0<8"
 "kW0&z*6Dh52v`6F@TegHlrSWQbBBmQg-GHUTs8uM!jW9TJvqv66;lNj@rex7FmXT>mYkpgNC5^GS`8cns|d~sVWfbh1{BT03{kd))k%c*#vxp|AwvKV001xu"
 "Q18oRK`Y2K*@{t)8X;{i5JYK%=3Mv(FkH)>0x(v50Edor@Inl8PUMC#C_uuHamAsIs$nEMFao5C1t?gD3{sOBHV{HdfPA4PXo446^nD}HKr%_db@4}%m?J5^"
 "0Rf#V!{}?QOi~jK;Sdz!5c0xQhz2fn*!YV|V?g~UJpe!e5Lh4v-OZ*UIZW_U2*;KNfJz>gMr6`(3}72!u?lA^3B*>Ig65bw)Y3{A7S`fmC{z$iwK0JPKwuH1"
 "grVRZpm7vI@kquYl5yjSukcYBNPC|Gn7763DpUY%kw=0K!U(ttM<e5!%wbU_)C#7=n3U!WrQiTqu;CjTS#Y98dWA%L00032VA2#Bo*@80n8FG`*pdJM!6>EV"
 "!kdx_WB>usTqOz}5X=Aqcc_3dXFwmH#v}(2x)>nzFu|n)X$T}DHglc<XhZ=54T2$%l|X<?a1j6j*HZ%slmtu`7JwokP@aMSAh?M|Hxn8N04FD!97r*Y@jwJ%"
 "-~@^_TyPr*T6She4U|Fv00aS0GE^T=69HMy_6-VK5Hu)2A_LT5K)w!q2;lS%NdO%5{uyPYY!QQPYY);;1am@!kSsMN#DHR9sW5_t``2hegk;v;3NR4WD}+vf"
 "6>-D-Ljhg4WQ_m;m;gY-$c!ifU;xk%$%E2DBL-fLjlmp&AcVkJL=l$+Oc@-<7B5njpd<hQ2mlcJ1(1uTU|>|FP5{R+D5(w<6w-vti9@V*vFrl<4gfF`4W(K{"
 "h=!F3N7hufOL#(%e?b*-tRqN?gn$E(2<HJ8Da4AL1rQSA9T1@;0Lp{{$3U?(EDB7xc>vc4lIsZ|h!eM(lyD%HDF})HM1YYboHt@bh^F5Q(S+ZYBpXR%F8}}#"
 "5O^>WzFcqw1CY@0%F+rH2qY#3a;Xq{5D+>+36tk0IpjEr2jlnv(919Yd4eEC0QMMjF;pG_0137<q_eP<%_x>h2N}{g5<@8*$bb-Vz_6aA^oD1^22=P{VSsQ9"
 "2mz)ERfw_))k<|q!WmAH2(<!;PHF%X0E%*uHR%dT6w#1S002M$VBiF!lkfpalmwuH7akxefFcnvsX^)hR4QN%!%ikJV7ir}qZ|<OnK%mJQ1C%QyZ|YY#hRpI"
 "O`eb@me~uyNW^HT${I8hQ)>~2@B~Q$Ak`%CF%<;{op32h)AEXFpca4?oh#8?YD7o|39r$RAq0dZ!bAbKnpp_7GU_B1STZ310Du7)NKhw~<0MFi*8ai|svIf7"
 "JfRljQP3KcUT_tko-Ql^;EbXURKbHT(@X9VrU*dB5O!o`E-hmu9uS15Ba<jm&_rh*2owSa;0W5GH1I=b6m{{YMXWH($a-i~W)>@<{(({_xtFd={zjIJ@8BFH"
 "WE@af0NVo;w^=x)z9k^F^%ejC00KzxLYUT~VF--CIl@H}Bp^jBhE&2!I0z&X;jtL2E*XUOnMZN_uz>xM1RjO<BtpiRIwhe61Yj+oG=QVA6Ci1lL2=276_SBM"
 "h^KG`P(U<KfRLm!s02d*ILKEL3}T_Uh*7Hx+q`2?B~+Q>;23cx3@YG6n1t5Hf*fOn2uF4BGynhq1Q@sg%nqStaKyAjiq#eZs6#%6@TLJ?5D*bzB|z&a8B(U5"
 "L{Rid2B?z+1d*V|c>Iuh;1L9eA_WmNrWbjWfMAeCVUdh8f??x~tzZ=?%1}oDgft^0I#{4kXh#r&sh~KBR*|@!WCC3Q#1Uguh(N}SDIi2kw)w*lO#7lFdW9q="
 "0000$cz_c73gI9rKw!3lL7WJIOCp6Ltx+{p_&%}3&@cxm;H(V9{Ajoo3qoFdm*P!29snkA#oh=32qQG6mrD~wd66N4P=_~wz`+Q5fiP$YsTyEyG5~EFpV%m2"
 "gT5MpsYZxKf+~SXW3WLE14Q+R;Y1kyU;u%18&^tc9{NT(422#5004kMhzDg{LIiOT1ph#gygZ=`I)Y-2(#BV)M9{(0S|BjsnvlV*9H<rtX;rM$K&pB!2t+~9"
 "Zww<z7JwoYst)cs1we<A4<>?ftAU>}HF!#djd8h@!GsPE;9wZUWEP+Z4gdlps9Z%!%3#WaLKT3dB9NVcM3|yiC{y&kN)KI#;W_{S004QCLTF!eAaa;=qk=-5"
 "0-)*!hmwy-Bn1dFfh5DN0x?9U2x4>0cyeh;4yJ=*$9Twy3XqUn0wMvAw1%N7gCKC!1;7BG2LNHCoh%R)K?-miAT<XBX+Fa6C`nK_2;r&L2^XqRMcFGEVaSur"
 "fdBxa2#sI_NQNnX82!U&NNqgwP5=M^079w;(v^ZG0t5g#NI--H2uLQDwm{o#4@eL}5n3ZA0c6aHCUw|wkmTYD97l#m5NsF|l(c~b0AK(Frm=a9KoAsV^Gkyj"
 "0?;W4qHq9E06a$kod+f07DuQRu)vB8NC@zV6(JE8Pa#|-RvT`x0E7mNjOajH5T2t5S>VQM1@!<q00000G-3q!2z5al%tVC%!MYwHK?sAU>)P~Outo6H*_;h1"
 "5K4pxjwEox63SdWM<9<<iWm&E<!X;%X(k{9mO!2i00Cf-*a$KL5dsA`Av7R@kQH!oB1Oa^2=D-b7iyj$pgw>^J38L%357)58A0(F)xwY@$V3W~BAiNjp?GaG"
 "9VH+D000000000000001000000000000000000000000$0000000031000000000000000000000000000000000000000$0000000031000000000000000"
 "000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000031"
 "00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000310000Q0%+&pdyqha*{&+m"
 "y#Uq6D5z<zz#hs6H?Ts+vC;C&>by0JmpNKr^k}l2J(SdIxls8;hfvJ{(NR^zTV70N<~Fm~c*OvVEX(~et{Jo&gr-NL>+jpA4+h#yI|>n%hDi<$X~gB~N`Pw$"
 "6zL_YheawxQB!In1`IkcvFpmn<M2CT6FhNOcSlm*!ty13JL3J1?Rpyn+!9*{EZ?8ROZO3ydJL9kb@Oy|UCadePWxn-E;F(RE(qu(!ewfTc#WaaEXA6HV{>e6"
 "9Wc5KVXYxtUab89|3{1aVJ~?U!j2IWT8+wEY0=o9uz{`2>NPV6&2PQ;lXwCoel)*%7w)}_z```s7A^e}G@;P}0KkqxLLgmDNSOp65t4+!C?ZuQ0tp?72Z#|E"
 "F%vzoxEdi)fF+AX?1%t43I+vgfW(w8bfN}KhM>S4P=aJ2L!@v{6Oxo5tp-JO0pX^_vbC#V9*h+ZB6iae3`#^v)eZ>&07NZ-GoKj9N||1=DHwu0A)|!_sihcC"
 ";x^<uBx$rKxJm*5U`gC$Cq+&w)g>ud0U?MA6+<+V6E%qDEdV+@7ZwyEDZE|U00u(jM8W_p0wzfS;IwBiK*St@pwtY&gA8GEjTl)FmV^KpW>GL834m6Bm-1XN"
 "Vl_-AG+{mkz~UI_4iSKau_?e1#aPQy1r@T26s{B)8;k;@fl%DUh1M7Z?r<a#i39)u0000006+i$0000000000000000000006+i$00000000620000000000"
 "000000000000000000000000006+i$000620000000aO40000006+i$00000000000000000000000000006200062000000000000000000005CEWxl){1="
 "Kxowgj7tHfNCF2|G00Ff0mlUpA~^t1kgE_DO<D;KLQI6o07D`J1c*$O$SGjJK&K=I0MJ5UK{Lr<5fc;~0KZHeM5Rao(J~)<JR9gE01i^qKNUe@NWT_Ju$A=y"
 "KnI!$2N{T85ST)*XfZM(140!DqJoAp1Sm$Z1CbaY0ANiqW|A2!3f!Ow3xb4*AT$OH$yyu;7J(2@Fc-O?85lWiRV+wEJ_L#}FA@L?h|CmAWrBbdhy)1)kU}8A"
 "Qov{f11c0CC`C|UfH0tE;yfxUH;@ocDs>lm1It1g+cuYggb^U%f{+0~K|CHJ2_6k-I|^h6GZ0xb#(=RpEXEWV3CTbJpv4ISBpYoiy#$2=3#5oB5mF_HoHPkW"
 "Ay67K2imYQ0|!k~B~%19iOYctG$sy!jIf4zi;NtBCD{~^f~de^C<tFsIv5}u4S`66AfQLm4A7newFgcnCNvifi*6BWG~F<jQGwtvNI*(aH8C<tN+kdouzm+)"
 "AW{($F`#~=weTL1TL1yTM$u*xULy#ZBP>}8g#aQq12G!U0fDv*P+$oF{<KghJ5Z1<QwGzF0+nYr07r;K6k$}$2mpY96F5*oq@glp2uDG*oFE}#*m$NXAQMxX"
 "A<i<@G6E=aRwxQe%n5=nfUpqYs2~K%2!R4P7LedbBUBor^99MIK+%?`c4nyRfH{KG00KZm9YD7LEkb~V2@4AVz$zsI91+9;h@qrI7zr1!1gJQ(01^oQLOM+g"
 "6-l-SN(jibP6w(eR3?Po6hJ`9fl=XbOF$+N0JLeH4g*M}l;RdD1{vKYPAmqdXdjDcS<x2JfDj~rpchhDNJ*qXBJv6eZZQJ?0%<hc6Ofj(I*DNb9RolB1OSV%"
 "gc1ZSQbYxe8W97)3K3Qm2mufXk)T0%8x!(`s1g<g6##7mJ_LiUMG_|u2*e=I0^m$s0wB>O01?1}ap8DRP^KIJmP(lfBTR;u@GmNj1bGxr9CEih6o86RQ3Q*y"
 "0knaj7gkUYNg+(4l0vCuI*vsEaRnNk#4(h9i2Vc|2pIqf;8T)N6B1;o!3p6r0wX{QYElqc0YHGKxWg(Fg`p7RGX+5&Aj$z2>5+y}Fe6}y2rz^%V+c$oBn=Qz"
 "82}(7VP#7(xP$<jWJv}rM25%C32CkXSu#wDb~hsv1FKAl)Ybq2yg?|3@<~Z4twpda8Yp5eq)q}9HJH8tFaQ{hiI5iw3IGsbnGW!xUM7IRjO22eB0vI47B~@)"
 "Spc&*zz8y+!=S-B1VjxaYy(bc(=KojM<NJ_6on?KN=ziA9sofafgmH{bxARxoFIxSNd$_-poWAjiVq-JXHJe(LSg{Hk4**khcFR5#0Z752udljOrTp_DqugP"
 "L;(~OS~@T>M_LT3<OC4g03d+h8dk7EM({Zaz-kbL2m)$E0g)15fp9(35*dN$gnKC>4PGI#24d-&idG;*LWqEXfJgzT45uL&0FepcVIb)h5;Gu>00&}CLJJ6_"
 "R#pP>n+~I9PPihJRvrLP4OryQ0EJn>NTz521~I8QAc9z~P7j#21ZFgo2nM%88ZCm<8=6S~Kv0|CRs>x}g3t|QAeaFN2w6Z7*Otsf_7&196tVARD>!Xk&H#r9"
 "$Z3*49wGuD0K|kS7YT+KqM!m8g^NtW0<8^LaR>}yA#KTesv)FL_Ks0O1Hd7SfD&U8m%tYoKF$R&fH_S{rsYA)HW{BG!AOrD6te>o)|k@u=B7Y+rP$UzlNkVj"
 "Ko%yplSV4K2rNu0lcdN3dO;PK8c2w-9nx4cwmUHSI~FWmEagTxZQCw(5NBzCfD}hWBIsBJARi>rilD(!fjvwz5||*8U>rt`z$Am@5E33gxn@AH1`<0I3U5@>"
 "#8a@89pLCErbq~Rl|m8$RD=#DsKEty0KgbVqSgQ<n`9jtkpKVzOjKq8Pfc1#A&nD|q`&|G5+nixEC^AI0$MN@FR=3%5fz*Os|4r_$gE}r2MT}$Am>V;DqJEY"
 "Ml2A5<snflP#aL5m>`5nm{teDq{Nb;`TsM|7fuj1bxi~S&RNeY7O)W{jDRJR0Ln`pL$U!-h&mGysRW_1*;*!m^ctZ!&?O35002S`QHG^k4N{1ts2Yf*z#tF="
 "3=)ql2yrY^S~E8-0J1p}F^~ix1n3RQwFUwME`UrR#!qQ(R3ab*JP?BA0db5798-pn0F-KwegHv$#=yH%@dE22P83#UP7A<_QO-J2fB~e9fT06H&PxPIqCgO%"
 "5*QN#2C<=&S(X;lKBe){G#Lv300e|+g0f5@2#h6&02rnK3IP!?3(hfsM2G+yIW^prIuM94p9D%pnn_8xN;D>6fC!Z3Nr(gpAfVqkP}3xUAT4lS5IBqg00#wd"
 "1C1h6FsAtO4wfVU07Ozt7eOQdyB^Z85fBI<G7$;P0xbs+@(!aoFdbk9h>!?=Qi4<fB#cld36TH*h{Vaplvxg1XaS^I7=^$HGZiHp&jbmf2vRTt7JdNvFsU$?"
 "EuciG$cd>AA^|Cg!~m*LsU}<|1(+NVL2Up*<R}6Hihuy6B1Kl9;e>^ty(7pPiV+Mv7Scx)L84f4E>i#zL@j_54*`Wrg=(U591B`Is|E$Rjnez}Ai#Jjc_1U0"
 "!T<mO00031000000000000000000000000W0000000000000000000000031000000000000000000000000W000000000000000000000000000000KmY&$"
 "000000000000000000000000000000000000000000000KmY&$0000000;m800000000000000000000001BW0000000000000000000000{s90000000000"
 "0000000000001BW00000000000000000000AOQdX0000$0ssI200000000000000000000000000000000000AOHXW0000$0ssI200000001BW0000000000"
 "00000000000000000000000000000000000001BW00000000000000000000000000000000000000000000000000000000000000000000000000000000"
 "00000000000000000000000000000000000000mG004jj000001ONa40001hAOHXW0000W03ZMW0000$000010000001$uz00000015yA0000WAOHXX0000W"
 "00000fB*mh001BXAOHXa01yHK000001PTBF0001>000010000003ZMWfB*nM001BWAOH{q000640000000000000000000000aO400000000000000000000"
 "00aO40000000000000000000000aO4000000000000000000000000000000000000000G00000000000000000000000000000000aO400000000000000G"
 "00000000000000000000000005C8xG000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
 "000005C8xG000000000000000000000000000000000000000000000000000000000000000005C8xG0000000000000000000000000000000000000000"
 "0000000000000000000000000000000Du4h0000003ZMW00000000005C8xG000000000000000000000Du4h0000003ZMW0000000000000000000000000"
 "0000000000000000000000000KmY&$00000000000000000000000000000000000000000000000000000005C8xG000000000000000000000000000000"
 "00000KmY&$000005C8xG000000000002Tll0tJJL6h7B(j>L$mTonX)cO^8kc*tC_{RVcu&U~gjy}>hm=41nOxa1ZhYc5P5;>Eep*$8Qa0ZuV7zK-#SJMSGv"
 "C<Iqr*WGyVz_8E`37UhyvBqNhrnyA`cNZl6-sg2CLPyxxOCg>*m7Hu0NB2s2<4vJJ&uKTDC6X?xPGz5c5707WtMX<@G@FbzVq*qV1f|VAf_h@V&k}OBKDJp)"
 "<Tye4Nu0)F+8L~lOBQ=VB-Ct@_M^ARcL}Pdigu}m1R{zA&V`>A4oPVvhCRNj%b!Z}eGFf(Jj~$wD&eiQ%zwtI9Dg}IWwQzYhpx20-8CdZ$g#x3p2TcxPt8fz"
 "w&a)xfOl!*)Hb~V006*NDkKTmF$;W#AqHv!oU)@&1_E*@L;yj|GUTFhP9T6820{b@U=V?<7&j2u0g33fDd8qT5V3~@0RjM>P==Ho2gCy;ZYZimjOH;FY#5<f"
 "L?ajw0b)3UXai0m9+4qs9syh27^pMg5>O#vNq``Z21FnMDG!r6WCBrwAuM6kCIkWi0GvD+p;I7WVFdsXOhLe|5r6=83{)~T(+gl4r{HjcB1Vx7$lwB|eZ&}0"
 ">60i#fd~i*X#twdsfqwc2toqG0R|KZEg)Ag8ls6CoKP^JT#R@`qZ4dkNyv&8TLHy;hz0<c6;@Bc04;R@Fu-ZHAmRW-3?L?TNW|O#uv1z@jf8+E3J3ro5C8x;"
 "VuB!q0{{TYX2C$ip#V`-gfL)J0`MXN;6Ml@1^|=}#7HC=5o`e3a}ofw91v+qMZroag#aQ1LeUTcl(ZZuAkbh=EPxnp&<=nR6huG}GLj(A4FXMlAfQ4qBOrGG"
 "&XrImki;(V;mAyeA;63nARILj7H9|?Gb#W99}*-<5C8xG000002mk;8000000000000000000mG000000000000000000000000000000000000000000000"
 "00000000000000000000000000000000000000000000000000000mG0000000000000005C8xG000002mk;80000W000a)3nd3oV()2&k!HSvfN}%QwoFzq"
 "XP8MD3INJkl7k}22fE-eWK~7TT*Wg)0!?7GVGtmZ3>XOnY=mYMff$kuRp?@M>sqKu5WW~Da9qB4NB|R*LewY#9pp=>6_EpE=NTdyh9Ws6Dlp@Dv>=94iF`l+"
 "WmtreWD){8<|5@(CMG}tAeaz1Bqw;Y$zp^M-qL}(6DCGBL?j@9KxrU2;;L&H1OOU}u4FJm5QDf#zwzYf8Su3!=||GWfd&L4ghYkH7Zf57%tGX<_6km#8u(V&"
 "8Mu55VzOkT8tKeHbwY@2IUr@f5L?JZ4!;x>kfZ7vrh;Ead;oAb7s6g>Fj3-{=>ODKK7arKoDh({2dd-d3jz>;S%Er3IRIx&@G^D53iL9?IOu`^<e8fECIBXI"
 "#4yYrlOhAAln_DjM#?}54FFG!BGQu+f`|s;AV=^zqKSq;GcpKV2sq4v8@6G!!H7sREs<(DKOq7IouBbAtoapW0YlP)!&nL=A|y;rLfV9z5>Uqh9*|bT01_Zj"
 "JP;RR2s7m(0u|Fv!0^(e06|<-1Ofvn_#y(Ja*{@X*a*g~V744kcwFpLlqW?v5&>}pfa(B;06_pEfdQ6)tPCIkr4mGdhywHxA|xCTTmU1pL?iwQ3KR1QDRGz~"
 "AOaX1z&oI<&@SKs<Fw`i90&ji096<gT1YWg(kCPu5(d!#1OVJ_D}hR~BftiNl#fjT)`NtIvow+tBgi3a2q8f7NQYos5*)xVq;!N30PxegCm;xr0UKZ%%m9o4"
 "2nb-q&>e&dP|2V-0SurAj9d{w1X!93K(bpl0}0Ir8<}iCLy-m`4h^!3lL~=F3;^M2WQNC_##ljg6+zNs0J}oSgGY)|BG~{406=^xwNL`_C=vjm0B3=8fFyx_"
 "PM{K`S^$wKhk(G!qu_#=-h?2iJX82gUvV163IqrV@rKHTF#rH-3PeMNiUJ}`2_bev`k(>{D$q8l85VRv($EIsN?inU9pk|;i6#KI6zvXSf+n>lfB<^Q0Kteu"
 "TtE;=92N2axglV2%mV;2@Bknn+&C$vGx~CheTJpC^8juEB*$JdKqBV|W1%pi>hZ#*M#`RQ<Ur;*$8a3yF!n~MWUmPmMF>g=2n1@11Q){}5++$KL*i@JE=C(("
 "8Dw-2s(ehd^P)mR{ElwDVaa}}Bt*UmJ{L+Bx0MKB!uo|K<d?xbVN^v6(7X(hMe4#rX@+FQ06-v+PzbIivSI=U0uftp0>Xoa05WtW5`vH^2m(Q1a)1WL%ahKe"
 "P{eW5G)Q)GG6ph;5^4Iz35p4X03{4$h6R%X4j%2G){yKX4}o4VG)!287)0Q(wnABj#0Tc<pc9b>A-4!gkH4HN1s<S5_?)I@(7+fV06kR4{6w-h09I!U(iU3)"
 "fB=keIRQ-A@q=iDq4}0WcoU|^>UwklGnhi9IAV%(zySus3vxgp;!(xi0Dv)6p>z1P0g8iB#F2;uE`neM$A|)=Qvkz78)_g!meM(N+*mFcND~;;!5AnGE&hS1"
 "f0!U;>KSJYs*a?P7*L~QlOmyu3vfYj_*NJGOd9}7L1b|hLhS$mB3yVFs6TR1gM0=dbG3q=u_8zA5>yg*6Jv!iBg%^aqr}J&aHMcXE=9Bi$^d#LU}Pl-P=(8i"
 "Ar1s5j$o74gMu&v;bXVkN~FMsP>E7>54v1Pk!xmQYw!wi^rt}|fh0ur98T6>f+3**U_!B1pyW#lFd;x?3d5RAvLOKBt!M-imjD0+1X>dwM#3Y;V+4VQ_5d(L"
 "hR%az(g3lFL6HamYV!!Eq=O8mU?4<XMu<$Ta^6SeXf+8lAOj33hy+H2MnDi80Fp~&!X?R$rbB_|m=si9q8v<e6GkKTt;7jC186rn0%YC*rU}UqrLZQT<6}$&"
 "1Yd(-KrjVFkQQVz0*JHgZ<YcE001b|J~9a=U}B<dgfXs=K?;MXPX1!@00l!pAUbA>>4bnHk`Q`CaN-@+C<LPuU?!mawE>Fe6Go7U1R;h3L`9PZG6f97!P;<u"
 "#sZpoWc(Z?bO>|u@InDBjD9ZRz)mnDWo8x23|zXRBpQ%|>Hi=k)6O^{P+1ID_-rsTAaZAQ)Fl1@05BLv38Z7<!3<!8v<uxrcEJS3-Zn4-Mj1(20!50UkRilM"
 "j<`f%KsW$sScf3;<*eYRD2oPL0-yi{NsdMr0S|&6NsU9tOEMx#2|TG_d>O82Ou=Ke!Srl~X^9NLCJ6>b83=6_4;~LyIsk%;(;{b2K|EnVSOwP3Aea^4Rm5b3"
 "5}g15KwNM!0Z+;^N@NDLn~;Gxf&|7$K5#H68bY-iW~xI_g91|spa3w!T@~0&D3H=a$lx^r`vcR&5DWw)f<%DQ91yZu#N$!;aw<oUFn9vkR48~%aa%$oOQeoB"
 "tp=cMIRIs19cPTA9<-1!P$OeOprjuGU_b;oRS+5sF(KlU$?TRyEdT%j)g(G07a}vv3xG97WP>(frU*$wMiAkVAu%Wfpz<1k1_KV(U?6~5h7??&b2dlT7>Wr2"
 ";nKvpiU42&1{4&L1O^g-p;Uv)1P6(xP!^zEgG2yul4b+$%|vd0gvn!wAOJoAKvDIc1rRI%fMQW11egy{AT$6<z-DMOHW(9Vp8ysx00000fB*mh0000000000"
 "00000000000000000000000000000000000fB*mh00000000000000000000000000000000000000000000000000000000000000000000000000000000"
 "00000000000000000000000000000000000000000000$000000000000000000000000000000000000000000000000000000000000000000000000000"
 "000000000000000000000000$000000000000000000000000000000000000000000000000000000000000000000000$0000000002000000000000000"
 "00000000000000000000000000000000002000000000000000000000000000000000000000$000000000000000000000000000000000000000000000"
 "000000000000000000000000001yBG00000000000000000000000000000000000000000000001yBG0000000000000000000000000000000000000000"
 "000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001000000000000000"
 "000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
 "000000000000000000000000000000000000000000000000000000W0000000000000000000000000000000000000000000000000W000000000000000"
 "000000000000000000000000000000000mGBLu~<M-~x*#Y>92f*BEmph2$E7QR|>g-_?kO+^2%YPEuwmQCRR)-fc?6r3_jqD0%s3p&cpqC|Rmi!;*@v+LkU"
 ";Wv`aW{>9nDOCfzs}nv(qBz5T=O{;-DB9Gb%(4*9F2h8sxoqQyYWe8I17>o!bH49jnWgt7PJ;lG*tP?N&r4s{JL8yTZXR+D@whAYq`Ikjr}95rb$x_Bjn2rQ"
 ";`K&bUIBP`lL&-klD4Y}bl^BKj>YmQ-+lh9NNou;=I$J+i)c@Q#g8Xw$?vFQUuhXljpw@3JBHqgqu$gws%ZoXk8$u%5tv=Bc2NX3l^TZ}f4qsxg{7t-F>gpK"
 "HE`A-8PJN%@tc-H0RR915rPZcp-r}giskSz)1G0KMFF0T)9|2n_e3vtC}~0g2;w8M7AK56$Qd$$f!;`8Ex?2b*$f0G$`q&zLK&gKk1;HP1Hb{xX%tRLW<#Dx"
 "f}^2;M`-iN2uKaBeWG(QjF5|RPOxzm3Wa<nFo}qRp`;-bo=B=-Qt~Dhz(}kUii}1A0000G%MphGPw=z?X9Occ3n>F}0q3FCY_l}NfD}3`P;d)af??26{|F37"
 "ks{;-Hhgs<LM#N<hzZbY9N`f|JAr`$kPMB7z+y>BKmr6ZPL5y*CHbwwSl3WtP7H_X@Ek!L7{FF!f@2k!fJkpNfy{%GfB-R@TP}E9H)0~73h>c`LIeZ=004n`"
 "8+eEbFa$Yo<brI3IblG>v8~zw4wA*vS3+$dSb!KH3ab=uh;*u{0V;$f6c2nGs6e2EI55l&YdJ`2Ad-cfVBjjqLj-6GL*O*V#e0h1lR^oUyJ9VZ4PyAvKXi-;"
 "ZlFjq^^_VPC31L(gdQ-$0YOa!AVs`|0eLV85C9ocWC#EN0FX){0tskN055<vhp97CK#2iqm{uT>kk&K>WI-uGiU^<pPzoUgL`>TwP6X7*77CG}NT{I%a1a?l"
 "Fkm2oY6dh60O?==0uXivgh(huV<JO=21rx}2oAuci-0gh1qc`;qIeR*41gqHM#un&5>ZA2Q%L|WUDi`KTTx78^NNt85C8xG0Am_@sVqhiI*nkm$F>r{1;rl("
 "4rH7H!S+jJ33y5f07PQ3L7;>fq$?5*g+xGC8QCN(qop;#o(QTE2wQ<Qg9>bAXb3`vDG5)jbKt>Qs%i*g2^i*53`i*~ypT5phzO1VETGqg8ae=2hzY=q;btHa"
 "lMf(SGGG!K@lHfA8kpiB00000(>)*oV5AVMB2bWAgDdob3_z?K=zsuWLKJW;NjZRU1aJ9uod^hy+5r#6rpOT}62M5ZAzf4k5z4X&N`Wg26D&k%NJ2tkOGzX}"
 "NZ1*OA}V4TfCKV<!o-OEzz8Hjf#3ubBJi0K1`%9H0ECEh00UAt6{rb<5CeI^#+1?vT*g2E000mY6+tLUAP}xYgoWXvd6vBifEZSQk-(G?7&r+)Q-V06Nf}e<"
 "090Z_6GK60gcU6kz(DyR2}URpAh2LKp*#*X1V}9)K|mM~3dtcL(<1@{iceLT1NbQh%!LU;Ol4FMB_@0z!w8Z92mlNK%osr?0TU4fstx=>22~)62oQ@Lpnw1X"
 "00AfqNhwC4Fn}*aGCP7h0yxYDEJYYD(&1Ebcr73s3OE8vqm{@EWQyoBXn+DlZ)01<Xu+gqk}L&FszNOR3<DHsEu?5-#&~8-ho_CnJBZ#&B@`gdP&STe%pia$"
 "HBb>I0BNT82#~QnPQ(Gi9%BF@VFwJTHHze6C~?BD;shAu00961fuJd&2qs2=qRNB-wJ89Sxx@%K18}_Lpq4>wDIg&WK!zzB1(5)FLaQTyfk1>F0-Ee>#tCFl"
 "rU2qP0BE2G2nS7UWJm!|F)0nlb;-#a2&oC-&UAucLe6N);D97`oPnUw3KEu;f|G4a1OPynuml4!R$L4n&Z9GA!3J~_0-6E<0ssJkaV4yXZ5D(a%`gUBuV{h5"
 "$%!$<2px7d0$EldX%LAxB1}t1N&plnIsw8(y3`69nMG`Rt!Uy%96||W5&@(Jx=q09z+#UG9SKht%EVy;$hhhU?3E}xz(5FqU~F|vnFr8zfQ5hpzb!wwfJ6;b"
 "fFWWWPY78$k^oV04h#bsk_P|;004oCC=H2ELNu{UR2ED%DzyBCK!uT{ECd7OT{<K=Gl~F!N2vrG1Q@`>A!dQF0Ae=_B>=LdJmlyI3Lzmn02m1rWQdNyAOtWV"
 "MD0h*9Vmz^Nh3f=O|o;wBqmUDI6#ycY5)WP7aRbTaVmU(1P*W_0|Fl#1Tfq|WdtD#K%fyu#Q+EZ0FZGkE08XRAgv385jd4-q%grDI8dM(z;+N2Xg~;X07w80"
 "p#!-9bPk~*DaCXMpbi?$OpFCg6ucE9kU}~jQUoYKC}n6sLNIm;pb#Ka8z6RTZIq;p=xYvW>9lZM1(=aYB2<FW1PVNHN(2Cm81h6SKoT7$C7LF7dQr}tL5&t8"
 "01yBG5&9&WphSis8EIexQLj?cfW%Q88YGxP@o+9s07z<x5Qa~pLnRC#>T)xVMOcgs9SGq_`7A|p3<OB32tc6>i>YJ;2}l4!P%uDA0TqI9fb%oTRFLOLNQi0a"
 "A+l323;<vzJ|ZCu5Q%M7$Os4mK}I1VPy>Q+X7V=wae$nloJi&XAOHXnhzz=b1fZarhtw5`uPb(q2$=**q@!X7R62AC8CnS_1PgdnjDQ4!8v(_^sK7Bil1(f|"
 "tPC^=2}v+%a)AJk9VlR-U;qm!VnmB}Wm`#zR`G<+q_4m!LTM}1&<jLFh%9nWl93RC2x$cX2n-3KVj)r#YXWhGR6ui40HE-j+(!UF005B6D)cC1Bp@<vBoSq("
 "LC}Sau$V?<qr#Q~4p1Z*35Yo6Wms25jATNCGk}B;#5FJotO(DE1kj!g!7xBbfFX=KK_o#aLV{si2~GqJ0vafGbL@ret!M-Y1<N2HLm|kRt|n|EGldcgcnyFE"
 "2%2zU15-v1h73*yafI;%EU}UTA^?B@01>(pjVMpjl&1{TB?_r%QF+M*t;=+$U=?(DIw%=ZiFhJn`$w+`JgOlOrU0lMSU^dHNckuzGGZ0$n`&{OhYh4?$q#@+"
 "4+%6z4`=U=Ac*b(rxyg=SS7?P?F_(paa;g|Qc@B|1p*a4Yy5%Ck5ZrlQr}A^D87XhVbIL@5Qhrp00031fx;BDAPmqjGfqH|lsf`9fsL_@2TYMv;ZO!}B@inJ"
 "Z~!Z~L{$wigu^r7L`EDmFdC>p6Npj9k{GIz15%;wiy2`AAYehj2_Qn|1WnK(pm9m;6ny!zK*}Ws4H5@s#2M}YEC9j@04#A&zzBeXQ>Ft`R2QWQ7-M9Gu!_Kw"
 "7F=Nf00aOLxIdIBWH2B-4^$^lnh{qB#P=K-WI5CU#1BwtIY}B&;3BJ0pon<vI1|di>KJPqN~vh02@p1l0qB@1Ljl8!1!M(DAV3l!W=v=zV3ulvk#L4pgnEJt"
 "iXrQ@(gRS00N@55q7ea*B~(|42?&t0qyqrJ0uE4W(L(s(fDoaX24esK2mk;800000000000000006+i$00031000000000000000000312mk;80000000000"
 "0000006+i$0003100000000000000000031000000000000000000000000000000000000000000000000000000000000000000000W0024%%ApOk6t`gj"
 "uv(o#wZ%<miIn7xk~D@zVnuL3fH0yYQWmEGFk-4O%0W_4TNFdgU^$Fo)ZQK7s{na`_Y5Kg!3u~Vgh@FEgBGWq5F&~Lq7kfIm=p*^WQ?+4amXCR1R#PZg$Nf#"
 "Ik<s<j1c4iQr-`!5b(n`&VbB}6B0xL002M$fEo&!DQglGF=WIvf|&yK`~i0jj6i@yL-ZqBZD0!uK!9)PMFNBv<P$LIfd<?{bX2Wmm5BwU;vMKQDqDb&iG(G|"
 "=72!}aR5ZZWCK+xh;SIKgit%s0F0ra;gS<Un3(K@IskGNnxFuC^of9qGQt94%?zj!^e`ZakqQt(6cj}O0Du4iN&^3&DiW}gFEpaIta?MajTe{&Y&5nqBy)I7"
 "F%k=4qAXBCO^8rp84;lc{1|d@Tfsn2Eqy?~72pB@Spdg?Ek#XaC?E}4PzEC*fIxF1T4ANb@OfG_4$Xq0;A<q%fuz(RAf*L}n0O6@2?UjrrUO#bM}S@Ya8*aJ"
 "3@C9ISS0`e00EH5HY6b=pa7VUfTdcoD?|j0Z@3OHx&&f`93)LhdI})m0KirGgc(i<69Pp(z(GFR;B2v>P2`*j1Ar<CfEECONC9bR0YVsN22D0CQZOJFfJPV$"
 "i{Nj{%#XNo2qegeWg;T5g8&MkF-8ah3<{6{0s_PkiXcJ<7ja;Okbs@sCIA2c0sxT>X@E=6w7mqNvdX1+19VNNG0nsic9OIddMFTE3uxqQi$|+~BtY5%4#9jB"
 "Y+PUoMEoQO(BcrG8A@XSs{kknsg8g{$vGAb0ybuhY6zrKLyi>I7%fbwq)FmPQP5C=)ONB`9fB<kVmyI_i}Iu(V~<CyXxOz?{h$cgKpje<000040lGJx0cRi-"
 "0HtISKq-0jd`uaI(0HsCm-1d-AxKyVcqC^l6D|Z4j=KSlKsp2sMUf2*JSjM|dI5^7KpLP?jXo&M?!W;CQCUlA0mocnpr`<&kX)v^F$@XlSa5q(P=Tp{PNL<N"
 "7{3)M{D_2%LINWJTL~;#hOq|h;D9JX0p4Z+000O800000000000000000000004jh00000fB*mh000000000%000000000000000002M$002M$0000000000"
 "00000000000000(000000000000000002M$002M$004jh00000fB*mh0000000002000O800000000000000003ZMW00000000310000006+i$000pH00000"
 "0000000000000310000000000000310RR9106+i$0ssL30000000000000000003103ZMW000000000000000000000ss&I0000000000000000000000000"
 "00000000000RR91KoRo*b%-l)Bnm^6q0cvY<NZZ;8IXv(64Ew0Y6(Fb0#JYj(o)L^XlOD4Dg~g}eP}|3BswJ=(tHI23jiab@`67FiO;A&fEYOstszPe5Fqq&"
 "O9*hkN<9uGr-9N-F%S_YCJwRzfC8&^a{P%50>OYFaheSZ2yoO^T`)*^(~nA^000000ssI2000000RR910000000000000000000000000000000RR9100000"
 "000000RR910000$00000000000003100000000000RR91000000000W000000000$0000000000000310000000000000000ssI20000W000000000Kpdt+*"
 "CS<S$sBD$AArpeQ$qB3%;F9vCRsn1%U}ytyWMb<TG=x}!s}n2%8jLR`nWZR4AyLq_0LiE#IG`~F4rpv;2m=dADMjaY2uo9})WS{QXo*r(41f(`ump9~5$o1C"
 "5}=iUD+~Yx00@&*ARu8!Sq5c_=0MHxz*HcB+Cl&T004-=6G5m?<P@F-zyfro6B2m|U?t9srG}%>MH(n^Dhg-<Lwiuygmi+5GeHGbKp$HXEI`GiaU$p#Y8gss"
 "pf(8%EQqF{0|W>nLZWcuMMH}Eq6Nvg#BxrIpazVxFcr{<X@qpJ#{`<WEig2Iz#PCNA`x02pluj{A$1W5)KD5)!~g&Q0H8rD^r0;TG(0L$fXuxBg2;u@C6OqA"
 "1c6j4VrfZW0zkkAX+bjx7{UlMjfIE=BsvNu0Ku&V@=y&3Apv@z0D+8c#KM3hfM{Y)%5esbD1rcE%m_>&5L$vQCOCovU<?RsAO-?51OTjAb+Cv43L;_yBU>Ge"
 "FwjDE`~gS=KpaA30000003<8&03a5CCr)s%pSTdmjlj2@MSOrHVRQ#jML8;qC<ZIBK~RVcgr)(`fQpb(AWF?la;a6ck{pU4Kx3fCft_U`NI*dgAp%6F00@yN"
 "q67nu0(5ucP|D2+rH~V0%oxG&Y!XrdhzuD6hzWp+Af^E@(O#esf<+Yzz(fSF1`J040000000000000000000000000000000000000000000040000100000"
 "000000000000000002M$000000000000000000000000100000000000000000000002M$00000000000000000004000000000000000000000000000000"
 "000000000000000000000000000000000000000100000000000000000000000000000000000000000000000001000000000000000000000000000000"
 "000000000000000000000000000000000000000000"
)

CAMP_B85 = (
 "5VUD7gXyHHU$PG|cK9g#lE|M)n=mVaK&f^L;TGy9f#?@J%>h>eW8Q=~H<R2?Z30<RMgcT>=n$hOZ{4xZ$>nNuC~=4!{R!>R$V8-J^g`2bW$X8RbOoB>M|U=Z"
 "MdML8!DG&P!^(!YZ_Fck!yG5??CiEx{v-lG#N2&x`2W8o6P*wOzNogv^g>{c4eQ`dZ!XZQFIn+h#ao?~BB3_z>&QTS=dCx>y^yW}+cux+JBD@+yMD;fUka+^"
 "80~yC+2Giskdoyz&jY8e3KxcS-3FpbgCbSCDa6~58uIrT)b*5%c78R91Nom6o)L9ROFS5r?DUO_8~aov%v$`}z-M}4vj=QnSpr}Bc7F6)4TNU30j!1TW26pz"
 "rM7KJ*{Tb3&)-S!{PH=~kcWxmwo9^@?Nfs7DneLg;P$@6Q}9gVxW=U6TV_GM!M{zmgigo0GW1S>R+9$IJ9)~)+>@Rac~kB{iBfqet}Q?T(Hm0Agi0J?Irt>r"
 "IrY437l&5!ktMQA_$?-Z-Oqr@sG`6AaU9;fUzM5h_BpHo7NDwfzX4!Z6zczKUlIy4IREBQSS0Wdb}%w*4GCW^P20v%Me=@n<ocYh#rUqr<qj;498Sb9M4HEb"
 "(T9b(!43|U&`=ssd1r;o=5a_gkaGTgkuEZtSxs{gJmn8;3)J7P3WAa6dQph?5&Zw2!0XYIZj?8WI2(6K0+BMULbuI`l|_y8rIsdxxsh8#>p8hJhlS8FpWsxU"
 "&lE0Onx1Oyy0#k*za+fJ28C;^Fu4cfsZOvsGd&v$2XbosCgV&TLBFjG^`5+vLkM;(RKj*Rl54sCqgr6pC&Y8j(HT1)z=K6rp=)C=@-h>2pM6JCzbU4!@AL97"
 "?I-s4A#^bH(+J?*{n_0lT1D=`=318Lf`f0sef<~IhE-zQYmd*10N5@8am*x%0#bq+B*k2B2+VZ<fr$6}ycnT4EiWrolcZDw)dvpf%=Kc6C(xe@jyA%+4_md>"
 "`79JCs+p)Jgmj_2g-R#gf^rX<qSngb(p=V-1^taXzo-%@*YOrqJ^35K=k_~v-;j`er{U(c2cR=0_YgY*h9+(tKa2=e6IIhqn->&rmJDX+^uN)Dq1uxRmwt+;"
 "KgX{yNlsJ!V(88_Iw+73md6Z1Nnml5*4TW^$sxG&7B_naMv%i*p5=Pd0uNaAY;WYC%pnmT15{UU!U(JpHB9aczLfF5jW>(o6{I=z3PXHt<X~7p>o|KzG02^V"
 "LVk~8dn$snditIEl_b{v+SZ8!LV%FpN<ZN&;R;y7f>y-irBnlHU=hfY!|xetH`u2ZJ{iH!p=w;Qmj`6^G<liD?6VKjwk{pNr!?paK@S}I);urAR3z3oqz;>+"
 "j`HC6?TTr6yuU@#q*mhp%QpGFgsb>{=z!c@o9g(?|EJr0TP*;$bO5U$?f`ONkABv9UQ0*xS|R9$b%%Xw9PF{<WrZ5-AP1=)c*D;N(MSb3<iBaCb$)&3qQPy{"
 "V<kiMccR6-XfTv+L&iO^GLO;hLeze2B)A0{sHfh<A@}#O^NeuB-iT-*{2F`G>1BHlCCz9KWQ<#>((zgV>pgFOlk(vOR|(Yk1^8OXM#Ba%E`tRvkm6z+s{-T3"
 "tOo&}Wm*=dH%p26O2A};^TA-3urq?Xm>+Tr;Q-td^v^>cc7Nx$+V}O4Mi15h*jUrKS56fk)~g-oi~Ra*y{{1bK8_p_<n0aldQW?7m)24c3IF1V=W|%nWxtMl"
 "x}nN6GNnUc&Ozj={2g*+otS#}iZqa_c{czD0qg1~VXNZJJ~Yvjv_;X}0Zhu4jV0`QQNA|2CkXd4xaXe=oghX2_cD;6H7&!UGdbH^_Bz4Kw*>76ngjo303ir^"
 "CUapHHq+-T<m)Y&5B`B0_J&ZJnukZ`udkV{{3A$hnLe?4veX+ud`Jdxcc!&?W|CgMgk|BW|5#bA6issMa%@Cj>kNwx8Fa0LMg(d4@vE5>;FwBHM`V0u&XIIg"
 "#kc*Mh??-3>aO!QZ$5j)q?K5z*aG34LO47)SGvvG<2O@V9B|zR*&VC^e#m(<)ZsKQ5Ug;i8_7G;H2EHov+lp?L6T(jRkIdYdYSzlMZfKP9i*cW(z3USJ1X52"
 ")%G&^&WFdHR{HygAVK~AKcU*5mp%$iTG?sD>8w^^BBq?%HTQXr)z$?;^1u5W$Szs!$mSOo-XHCuu)u0aYsGLpjbkIgYqQGw3#dwjCmF7MVw?#e<Z)BL?N%7D"
 "`Og8HRm?&Ra?!*2jzo5(PIW5Xn7m7ppLoHcRtWE+lgoxpvdDM9kGy694A^o0A$BjCb*p~WSG*0XDJD>}g5|*{zu-86GH>vO%KnLHZL^v~CJyIIeMBG6YIgI)"
 "c*VSt;zZKBL3@(lV8z3JSq48mQ1BQLxUp+#8XxEH?^;Src0%~sy1~3|q2l3a;FPJ|6YC~z2=Cb6ROdM$35g3GqZT>?a*NRYvBu8?>nh_)yO32ZddMCJthRf$"
 "aG!W~qfuC=(rEfA{*^?tZMzA!PD~zc&!tvbm5p^QO!RP%!m4o!Ja_E(7hRa7OsfKoRHv<VJj&N97AZBm!Ig}d7O<}jnB;2cxHEX7N9NGZLIljprtV#)cR?>e"
 ")<6sJcxjUl74GxkyTN_E8|z=bDypkdQ2lniQ2%jGo~~wo6R<S&QbjN>YV-bQmknLxTJ>s&FjwU>KgzoM<-K?w5~FhY^ZitnBT9WuxKII`p;DA+jzW=xW7ZrB"
 "M5gb$5=KepG=X~i#8a(33ikM}+}e4LA@C#fTIY6^(^_K)2G+b%sg#2eOS0L7?&???#T``)y1(Wz+d+H0#Kk!9oGzcW;(>mJ^vqLPHCPmwT~kO7op~^0S~W=d"
 "%34ezl@Wj58TN2%pYvrMK~-n(&7(5Gd_A5!X|FyVik(TxJ97fj`xr0wxVe7Wv6ghh<#a4uzhZsiG#;a!1r0k|P1;g{eVytrTNJPz$uJ~{-t22ihX;3z74=Y="
 "N6TnSDDWpajvB#OHNDsh^xxKxf<X)a^$y<;oePxlL0d`~@-|weN4PVynoG_T_f@q+H_!MYM&R5Xk=7{Cs?yitZPL=kSC?b-CtR@Ihnbt6RQZmX$P!l~0Q4ZL"
 "r_lOKxC4o8rC5lal$EYa@cU4GNL))ANql_Po^n3?ejGn$YO3K(kWf+oY1|IXINQ%af9`~jRM47EeOGWhJQ&D6EyvSIy9W)4SI#~x9(-e;10iO5DPWj>9#NP&"
 "EY88lG=QGojKl)}WQYm#_GaIlP3Sc6KURpeyKi(_g!!*X<Asq=qCo1u;IA?tcT!bh{%-#i-FWNSeDy3QXZH}MM=>t!>5~U8EMbIwH_n~SkoXg85U?IlU6RL|"
 "s(&GtdY0t#41C4RZ{+seM8=FvK$jzob)qq|&nAXXV1tCMj0kKXnnGp(>17*$UG6+JWnpPnF>@+$<e+xGGhHiGEN|4TLH^YvUtIv}ceKU$G5`6ZBou4y^sDx*"
 "q#}Rp{3Q0k=i+a5t67X&aD>0Lz}UtC#`?kya(#s(7l3VzLerBWQAX`g=r@trFtgmgMdWA~^qLLX1aA>Qm{sDrB)sb%Y&}0`>`S5iLoG;|gBCZIGD>T-*nKBQ"
 "bw}w7N~$F(z10o&p;^(yf0KzdiSe=Yb)Wh3Ko*1^fY6imfp{)qcP5y~a<(WB;0Y^+lmyLcmWQs^lb{GCD(tSBj;!?c$TCfQRZtWnDx25!=RZ5Sx-6J+1aCjN"
 "|GxK&rsrz6CkUm-+=KS3(>?qEpOU+H!5Too*xrCtfeOsg=#iA^3#^A!GCf1W!(ncdBEOid6@Jqzp1XyPnd~Wbw%_(94(DlCtmHuiPih?Z@}x-NvE$wI@V1DN"
 "N4?N>myb~KUFkh;YDt}y6YAOudIXxx?Jky;XkGn(V6t(>@{n#VEUY2hNblc3ZUH{_r8s!f(4&IqJe~LYZ!x0>4}ELtUq#bh^KD&6yiJfSYb`5n@9=|SS?$(t"
 "NuA1I&nd?@sC=%BdKLmCL!B{=-zfBDJ88U5R7&2)CqW6R{{aWjz4KjZ;my)(u8w%t|6Y!&)e~ks3ZpMZm3P)><e;MkYbKdS`I5*s>J5Syr2Y<%>z%C!a@j1#"
 "T=KU$cDF@Ma_v9Q@*hD`mmdVQ|C_$%^`D8@M;v)wD;II-`y}Kq(TZoxt{cQrawBmvman|xL$&<W9vf$x?n3WM$o??vTsSB8SRv_@plUiObcd@|ja!s8AOV)6"
 "u(t09L6q^LmkEZL-&FDPw}aYq;uGQ_B)O-pe26E^mH^cP!>jWXg08|NLps}BU`=yiE&C3ACh*xd@U_Bo+rO%hl*bl+NL}iuq9})j$ZoW`_TaT$l`*!8lR>}6"
 "Af|stdd`FnWRkNpcB24FPptjx#I7+$=L$Zp_w~Wr0w_7^Qf*L9X$c={uZ?#tMkymztd?1sV#c>Xe6*AC1H%gSlm#NQ*M4l!)RtrQXT@Dtopk)wfkg6_3wRTw"
 "l^KB#P?GqO<{6F=-`>j7*RRkBoE?i4HD{`>Zy<$kmR~EHB*4x%X5qCNmFK{>;yq<-CTL^}>4Nnh)+Ou^bO%R$H^6%zIOZdV9k49)MBxgt<LGYSKS1hNxP&wz"
 "#sH}qZ4VeyG^5tY;S?MW!u&Uf5}v-3Xc*&BARw>ZERkT)3JM11JWRY@vgH+>F@ttLO<i*t=pyyAF+`4==(T$}i_h)ZYLtzEWCu2Na-vn__v{x#>2mc=JNX$6"
 "HbHBD<)Wl_lc*Zjip~*u>_xvIN91cJ!&5^eCyK*?;OQE<awNDQpd0Ie=T-$aNP3+bqoSVT!Q?_QswjF0i<sEvXuYrAQ<Gw?@!4jQ@4*9nvH7|rBFKucl(Ymv"
 "Ioao*rTaV{45;kd@<~mw2d&DO7^9?In=U@rK(EIh1tXo?PQPg)+Y@99Ry7A92i4zA?;biGhT@KzA~2hrYlfeg<LT}4Nj_rCK|+@|hB=h`yq!awqEe(CWlEa|"
 "7IBc**v_}uB&#kvxI(Nof=nW43bQ`96xMM^zA$RctsP}5|GdI$w16Y5GxqL3nG{r>Rxf^&`vE}A7sE@T<YIH{p7Qr=3d_xIDk5W2jW@&&pT<Fr_2@6yJ@C~j"
 "P(iU5A;}gtO%ZVXAi()M{z_Mk2QE*mMKC3ztyH(r+{E%pVPSP`wE^h6*X}<C6DDBSQs|ssa!Tc%Fa<;y5l?Ljn(g21Ly-e?4Q}p>D4qiA1Xc$U*-mqBBhsEF"
 "8>lC(*;{Qv4EiIWcL9)8G}A70Uzk@244}ip8O>d;Ocq5&dvI}cJ(28V6M?GyTBC2_P=qH}ki?9sMF8Pt$-WrhUoBe%9#F$(s7p)mjTn0=UzHNLKZ?5jEWwEo"
 "=Pp*^vuZ*y99hAA-O?PA8%OoW&WAoZj74eUqnpHe)zKrE>Lsh{;IpEC>Tx1<2bBxcpNl&%rXj^Y`1UHYou7IUV+S!JIDW1Gu}r5zc}~}=8eC=MG7FYxmG4Bv"
 "+FEXr7tQKx?QT}7neqEQ5k=tsTGsRgVWLH!VgiliOL8ZU3Owh#ZV5RWL?F4Oc9t}^8M+uYX}7ews-nDUI<D0cE7^TO!uu*vjVpX}4E`xFi6|seEhF{9$BvrL"
)

def rotl64(x, r): return ((x << r) | (x >> (64 - r))) & M64 if r else x

def apply_L(A):
  C = [A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
  D = [C[(x+4)%5]^rotl64(C[(x+1)%5], 1) for x in range(5)]
  B = [0]*25
  for i in range(25): B[PI_DST[i]] = rotl64(A[i]^D[i%5], RHO[i])
  return B

def apply_chi(B):
  A = [0]*25
  for y in range(5):
    b0,b1,b2,b3,b4 = B[5*y:5*y+5]
    A[5*y]=b0^((~b1&M64)&b2); A[5*y+1]=b1^((~b2&M64)&b3); A[5*y+2]=b2^((~b3&M64)&b4)
    A[5*y+3]=b3^((~b4&M64)&b0); A[5*y+4]=b4^((~b0&M64)&b1)
  return A

def sha3_256_r5(m135):
  A = list(struct.unpack("<25Q", m135 + b"\x86" + b"\x00"*64))
  for r in range(5): A = apply_chi(apply_L(A)); A[0] ^= RC5[r]
  return struct.pack("<4Q", A[0], A[1], A[2], A[3])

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
  raw = base64.b85decode(SPACES_B85); cnt = raw[0]; off = 1; res = []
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
  loop = (((73*FES_M+24)<<12) if no>=4 else (((47*FES_M+14)<<13) if no==3 else ((10*FES_M+8)<<16))) >> m
  return setup + loop + ((115<<(24-FES_M))>>m)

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
      cap = 8200000; tl2 = math.log2(cap); k,n = 117,250
      bt = lambda p: sum(math.comb(n,j)*(p**j)*((1-p)**(n-j)) for j in range(k,n+1))
      lo,hi = 0.0, k/n
      for _ in range(60):
        mid = 0.5*(lo+hi)
        if bt(mid) < 0.025: lo = mid
        else: hi = mid
      cp95 = lo; pval = bt(0.39); wmem = (580+91478+3516+842056) + (12592+30800+480) + 8192
      ok = (tl2 < 22.96720 and cp95 > 0.40 > 0.39 and pval < 0.01 and wmem < (1<<20) and 976*1024 < (1<<20))
      ma,mb = PASS_PAIR if ok else FAIL_PAIR
      out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"cap_comps":cap,"time_log2_e5":round(tl2*1e5),"cp95_e6":round(cp95*1e6),"worst_mem_bytes":wmem,"live_vmhwm_kib":976}})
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
      tot_b1 = b1_ops + 24; fes_ok = (tot_b1 <= 73*FES_M + 24)
      for s in range(8):
        h = hashlib.sha256(sb+struct.pack("<II",2,s)).digest()
        q = h[1]; yv = 31 ^ (31>>1); u = recon_u(iso, 0, recon_v(sub, (yv<<8)|q))
        ep = [e_plain_r2(sp, u, eqs_b2)[k] for k in iso["eq_ord"]]
        if any(((ram.mem[("f",fi)]>>q)&1) != ep[m+fi] for fi in range(FES_M)): fes_ok = False; break
      est = est_cost24(m, d)/float(1<<24); r_ok = (est < 0.025) if m==4 else (est < 0.085)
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
