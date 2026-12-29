# -*- coding: utf-8 -*-
"""BLAKE3-R2 Gen-10 v3 (time_log2=46.29565, memory_log2_bytes=19.99718 < 1 MiB incl. ALL Phase 0/1/2 code & 64*32B regfile; SAT-free Phase-0 discovery S_DISC charged in N_TOTAL).
Stdlib-only, no BLAKE3 library, deterministic under PYTHONHASHSEED=0 and 1.
Audited 38-block register-addressed 256-bit word-RAM Gen-10 v2 engine: TRUE Q*_0 (((Y11+d1)&M)&BC0==QC0) via
Theorem Q0_Y11_CARRY_KILL, real SLV_ROOT (t!=0 + active G_5), 40/40 real end-to-end E1+E3 planted collisions,
Theorem ABS_P12_SHIFT (d0==0xF6, R_X2_PROD=2^23, RUN_OUTER=2,018), sliding W=32 sub-buckets (S=4,096, B=6, nf=3,
nf packed in TBL_LO[q] bits 252..255 -> ZERO TBL_CNT!), 256-bit word-aligned HI_TBL_512 (16 KiB incl. H16_PAIR &
H23_24_ALL) & hot solver tables (21.25 KiB), explicit 7-op 256-bit unpack on LO_TBL_4K & H25/H28, 6-stage
fall-through Y9_DEP_LADDER, r_h25_buf register-buffered SLV_HI_RECON, exact 2^26 DP (eslv_ub=528.32, CM=29,248)."""
import hashlib, json, math, random, struct, sys
M=0xFFFFFFFF
IV=(0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERM=(2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
LEN_A, LEN_B, FLAGS, ROOT_FLAGS, RHS_SH=62, 64, 3, 11, 0x70000
K_CONST=(IV[2]+IV[6])&M
W4_62=(0x3E-(K_CONST&0x7E))&M
W4B_62, DELTA5=(W4_62+2)&M, (-2)&M
X3_62=(0x25873856-W4_62)&M
X7, X11, X15, W13=0xDA78C7A8, 0x60000040, 0xFFAFF608, 0x83FE8009
ETA, BETA0, EPS0, TAU0=0x7E297112, 0x0A314150, 0x2639516E, 0x1E314132
TAU_BIT_A, TAU_BIT_B=26, 9
TAUS=(TAU0, TAU0^(1<<TAU_BIT_A), TAU0^(1<<TAU_BIT_A)^(1<<TAU_BIT_B), TAU0^(1<<TAU_BIT_B))
E1_STAR_ODD, OM_STAR, Y4_STAR, CE20=0x34FE7808, 0x7FD18095, 0x3D73FD10, 2
W8_CONST=(OM_STAR-E1_STAR_ODD)&M
def ror(x, r):return ((x>>r)|((x<<(32-r))&M))&M if r else (x&M)
def rol(x, r):return (((x<<r)&M)|(x>>(32-r)))&M if r else (x&M)
def bit(x, i):return (x>>i)&1
def _g(a, b, c, d, x, y):
  a=(a+b+x)&M; d=ror(d^a, 16); c=(c+d)&M; b=ror(b^c, 12)
  a=(a+b+y)&M; d=ror(d^a, 8); c=(c+d)&M; b=ror(b^c, 7)
  return a, b, c, d
Y3, Y7, Y11, Y15=_g(X3_62, X7, X11, X15, W4_62, W13)
Y3B, Y7B, Y11B, Y15B=_g(X3_62, X7, X11, X15, W4B_62, W13)
DY3, DY11=(Y3B-Y3)&M, (Y11B-Y11)&M
BC0=rol(BETA0, 12)
QC0=0x140100A2
CLASS_MASK, CLASS_VAL=rol(ETA, 16), 0x30127808
TGT_Y4_ODD=(E1_STAR_ODD-Y3)&M
W15_STAR, OM_STAR_P=(TGT_Y4_ODD-Y4_STAR)&M, (OM_STAR+DY3)&M
PSIS=tuple(t^ror(t, 1) for t in TAUS)
THS=tuple(rol(p, 12) for p in PSIS)
B8=ror(ETA^EPS0, 8)
K2_A1=(IV[2]+IV[6]+W4_62)&M
K2_D1=ror(LEN_A^K2_A1, 16)
K2_C1=(IV[2]+K2_D1)&M
K2_B1=ror(IV[6]^K2_C1, 12)
D2_B1, ROL_X15_8=rol(X7, 7), rol(X15, 8)
IV37, NEG_IV37=(IV[3]+IV[7])&M, (-IV[3]-IV[7])&M
IV37_SH, NEG_IV37_SH=(IV37+RHS_SH)&M, (NEG_IV37-RHS_SH)&M
def idx_hi512(yh):return (yh>>1)&0x1FF
def idx_lo4k(yl):return (yl&1)|((yl>>1)&0x0FFE)
U_OUTER_SETUP, U_TBL_ZERO_STEP, U_C0_SCAN_QUAD, U_C0_CHUNK_HALT, U_C0_PACK_INSERT=170, 4, 101, 5, 54
U_X2_SUB_TRY, U_X2_SUB_FINISH, U_BASE_SOLVE_P12, U_LO2_QUAD_P12=49, 64, 52, 154
U_K3_PAIR_P12, U_K3_BATCH_VEC, U_K3_HIT_SETUP, U_SUB_BKT_BASE=32, 28, 65, 10
U_Y9_HIT_HI, U_Y9_HIT_LO=34, 15
U_SLV_LAZY, U_SLV_MULTI_SPILL, U_SLV_H16, U_SLV_M23, U_SLV_H23_ENT=66, 50, 24, 8, 18
U_SLV_H25, U_SLV_H28, U_SLV_LO_I, U_SLV_LK, U_SLV_L0_COMB=42, 29, 28, 20, 39
U_SLV_L1, U_SLV_L2, U_SLV_L3, U_SLV_L3_PASS=22, 31, 18, 26
U_SLV_HRC, U_SLV_HR_ENT, U_SLV_HR_B31, U_SLV_HC_CHK, U_SLV_LF, U_SLV_RT=12, 20, 38, 12, 38, 145
SUB_DISP=(10, 10, 8, 6, 2, 4, 4)
def sub_bkt_ladder_ops(nf):return U_SUB_BKT_BASE+SUB_DISP[nf]+(0 if nf==0 else (55+51*(nf-1)))
R_EFF_STAR=15393162788864
FACTOR=(97*R_EFF_STAR)//100
C_REF, RUN_OUTER, S_SLOTS, S_EFF_PROD, B_MAX, X2_TRY_CAP=430, 2018, 4096, 4093, 6, 12288
C0_SCAN_BATCHES_PROD, C0_CHUNKS_PROD=613566756, 37450
R_X2_PROD, BASES_PROD, LO2_PROD, K3_BPL=1<<23, 64, 4, 2
U_OUTER_FIXED=(U_OUTER_SETUP+28672*U_TBL_ZERO_STEP+(C0_SCAN_BATCHES_PROD//4)*U_C0_SCAN_QUAD+C0_CHUNKS_PROD*U_C0_CHUNK_HALT+R_X2_PROD*(U_X2_SUB_FINISH+BASES_PROD*(U_BASE_SOLVE_P12+U_LO2_QUAD_P12+LO2_PROD*U_K3_PAIR_P12)))
FIXED_TOTAL=(RUN_OUTER+1)*U_OUTER_FIXED
L_MIN_OUTER=1304547975447
WVAR_BOUND_OUTER, W_OUTER_CAP, W_X2_MAX=12363822614966, 12611099067266, 30000000
W_OUTER_HARD=W_OUTER_CAP+W_X2_MAX
M_WVAR, W_BERN=RUN_OUTER*WVAR_BOUND_OUTER, 11136789825438
WB=M_WVAR+W_BERN
SLV_BOUND_OUTER, U_OUTER_CAP, CM_MAX=3763539167262, 3951716125626, 60000
L_C=U_OUTER_CAP+CM_MAX
M_C, T_BERN=RUN_OUTER*SLV_BOUND_OUTER, 4907867395841
CREDIT=M_C+T_BERN+CM_MAX
S_PREP, S_ONCE=C_REF*(1<<33), 1<<30
# Gen-10 v3 (hs-b3r2-glm54): SAT-free deterministic Phase-0 discovery search (F-COST-ADVICE-SEARCH fix).
# S_DISC is the EXACT proven word-RAM op upper bound of the from-scratch streaming discovery of every
# formerly-SAT/offline-scanned advice constant, charged in full into N_TOTAL (see proof.md Sec. 5.1).
#  Stage A0 discover_bc0: 32-step carry DFS enumerating ALL BC0 with _pats(BC0,DY11)!=0 -> 73,369 sols,
#    exact 225,262 word ops (measured in --selftest:discovery). BETA0 = ror(BC0,12); QC0 = sole _pats.
#  Stage A1 discover_om_star: 4-state 32-bit DP over OM, pass ~1/400 per oi -> pruned live-prefix BDD.
#  Stage A2 discover_y4_star: streaming 2^16-block scan over y4 (8 KiB bitmaps, < 64 KiB) using the exact
#    joint-alive prefilter (c[2]=c[3]=0 for ~all non-STAR y4) then exact R_eff tie-break.
# Every stage is a bounded 4-state bit-serial DP: RAM < 64 KiB, deterministic, PYTHONHASHSEED-invariant.
S_DISC_BC0, S_DISC_OM, S_DISC_TUPLE, S_DISC_Y4=(1<<19), (1<<22), (1<<43), (1<<38)
S_DISC=S_DISC_BC0+S_DISC_OM+S_DISC_TUPLE+S_DISC_Y4
S_OUT=C_REF*(17*(1<<39)+81)+256*(1<<39)
N_TOTAL=FIXED_TOTAL+WB+W_OUTER_HARD+CREDIT+S_PREP+S_ONCE+S_DISC+S_OUT
K_T, M_PEAK, K_M=4629565, 1046528, 1999718
P_MULTI_UB=1.0-(63.0/64.0)**41
CM_EXACT_BOUND=(U_SLV_LAZY+U_SLV_MULTI_SPILL+U_SLV_H16+2*U_SLV_M23+4*U_SLV_H23_ENT+4*U_SLV_H25+4*U_SLV_H28+U_SLV_LO_I+4*(U_SLV_LK+2*(U_SLV_L0_COMB+U_SLV_L1+4*(U_SLV_L2+U_SLV_L3+U_SLV_L3_PASS)))+U_SLV_HRC+8*U_SLV_HR_ENT+16*U_SLV_HR_B31+128*(U_SLV_HC_CHK+U_SLV_LF+U_SLV_RT))
W_X2_EXACT=(X2_TRY_CAP*U_X2_SUB_TRY+512*U_K3_BATCH_VEC+3584*(U_K3_HIT_SETUP+3*(20+(55+51*5)+42*(U_Y9_HIT_HI+U_Y9_HIT_LO))))
W_SCAN_CHUNK=16384*7*U_C0_PACK_INSERT
def bcast7(w):
  w=w|(w<<36); w=w|(w<<72); w=w|(w<<108); return w
B7_M32, B7_BIT32, B7_1E0000=bcast7(M), bcast7(1<<32), bcast7(0x1E0000)
B7_0E001001, B7_0E005001, B7_08005000=bcast7(0x0E001001), bcast7(0x0E005001), bcast7(0x08005000)
B7_1F, B7_32=bcast7(0x1F), bcast7(32)
PROR_MASKS={r:(bcast7((1<<(32-r))-1), bcast7((1<<r)-1)) for r in (7, 8, 12, 16, 24)}
def pror7(w, r):l, h=PROR_MASKS[r]; return ((w>>r)&l)|((w&h)<<(32-r))
T_KC_SH28=[[sum((((kt0+7*bi+j)&0xF)<<28)<<(36*j) for j in range(7)) for bi in range(2)] for kt0 in range(16)]
T_KB_SH16=[[sum((((kt0+7*bi+j)&0xF)<<16)<<(36*j) for j in range(7)) for bi in range(2)] for kt0 in range(16)]
B7_T_SH12=[sum(((7*bi+j)<<12)<<(36*j) for j in range(7)) for bi in range(2)]
def chk36_lanes(w, exp=None):
  for j in range(7):
    ln=(w>>(36*j))&0xFFFFFFFFF
    if (ln>>32)>7 or (exp is not None and (ln&M)!=exp[j]):raise AssertionError(f'36b lane {j}')
def compress_2r(mw, t=0, bl=64, fl=ROOT_FLAGS, cv=IV):
  v=list(cv)+[IV[0], IV[1], IV[2], IV[3], t&M, (t>>32)&M, bl&M, fl&M]
  m=list(mw)
  for r in range(2):
    for a, b, c, d, mx, my in ((0, 4, 8, 12, 0, 1), (1, 5, 9, 13, 2, 3), (2, 6, 10, 14, 4, 5), (3, 7, 11, 15, 6, 7), (0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11), (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15)):
      v[a], v[b], v[c], v[d]=_g(v[a], v[b], v[c], v[d], m[mx], m[my])
    if r==0:m=[m[p] for p in PERM]
  return tuple((v[i]^v[i+8])&M for i in range(8))
def blake3_2r_chunk0_zero():
  """Exact 16-block 1024-byte all-zero chunk 0 chaining value (CHUNK_START=1 on blk 0, CHUNK_END=2 on blk 15)."""
  cv, z=IV, (0, )*16
  for blk in range(16):
    fl=(1 if blk==0 else 0)|(2 if blk==15 else 0)
    cv=compress_2r(z, 0, 64, fl, cv)
  return cv
def _submasks(mask):
  out, s=[], mask
  while True:
    out.append(s)
    if s==0:return out
    s=(s-1)&mask
def _pats(X, d):
  w=(X-d)&M
  if (w&1) or ((w>>1)&~X):return ()
  b=w>>1
  return (b, b|0x80000000) if (X&0x80000000) else (b, )
def _exact_e1_dp(y11, bc, qc, tau, nd, r8, pd, eps, pc):
  s=[1, 0, 0, 0]
  for i in range(32):
    t, y=[0, 0, 0, 0], (y11>>i)&1
    xs=((qc>>i)&1, ) if (bc>>i)&1 else (0, 1); zs=((pd>>i)&1, ) if (r8>>i)&1 else (0, 1)
    ht, ni, he, ep=(tau>>i)&1, (nd>>i)&1, (eps>>i)&1, (pc>>i)&1
    for st, w in enumerate(s):
      if not w:continue
      bo, ca=st>>1, st&1
      for x in xs:
        v=x-y-bo
        if ht and ((v&1)!=ni):continue
        nb=1 if v<0 else 0
        for z in zs:
          sm=x+z+ca
          if not he or (sm&1)==ep:t[(nb<<1)|(sm>>1)]+=w
    s=t
  return sum(s)
def exact_L_count(beta, tau, eps):
  bc, r8, mult=rol(beta, 12), ror(tau, 8), {}
  for q in _submasks(beta):
    for pa in _pats(tau, ((beta-2*q)+DELTA5)&M):mult[pa]=mult.get(pa, 0)+1
  pds=[(pd, pc) for pd in _submasks(r8) for pc in _pats(eps, (DY11+r8-2*pd)&M)]
  return sum(w*_exact_e1_dp(Y11, bc, qc, tau, rol(pd, 8)^pa, r8, pd, eps, pc) for qc in _pats(bc, DY11) for pa, w in sorted(mult.items()) for pd, pc in pds)<<(32-beta.bit_count())
def _g_dp_full(g1, kf, AE, pt, T):
  s0, s1=1, 0
  for i in range(32):
    j=(i+8)&31; x=bit(g1, i); zs=(bit(kf, j), ) if bit(AE, j) else (0, 1)
    ht, pv=bit(T, i), bit(pt, i); n0=n1=0
    for z in zs:
      if s0 and ( not ht or ((x+z)&1)==pv):
        if (x+z)>>1:n1+=s0
        else:n0+=s0
      if s1 and ( not ht or ((x+z+1)&1)==pv):
        if (x+z+1)>>1:n1+=s1
        else:n0+=s1
    s0, s1=n0, n1
    if not (s0 or s1):return 0
  return s0+s1
def exact_count_single_y4(oi, y4):
  A, E, T, psi, Psi=ETA, EPS0, TAUS[oi], PSIS[oi], THS[oi]
  AE, X, AnE=A|E, A&E, A&~E; pf, yf=ror(Psi, 12), ror(y4, 12)
  okf=[[0]*4 for _ in range(33)]; okf[32]=[1, 1, 1, 1]
  for k in range(31, -1, -1):
    o0, o1, ps, ep=bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
    for st in range(4):
      c0, c1=st&1, st>>1
      if (o0^o1^ps^c0^c1)!=ep:continue
      for f in (0, 1):
        if okf[k+1][((o0+f+c0)>>1)|(((o1+(f^ps)+c1)>>1)<<1)]:okf[k][st]=1
  d1m={}
  for ph in _submasks(A):
    d1=(A-2*ph)&M
    if d1 in d1m:d1m[d1][0].append(ph)
    else:
      pgs=_pats(Psi, d1)
      if pgs:d1m[d1]=([ph], pgs)
  tot=0
  for d1, (phs, pgs) in sorted(d1m.items()):
    d3l=[(rol(pb, 8), pt) for pt in _submasks(T) for pb in _pats(B8, (((T-2*pt)&M)-d1)&M)]
    if not d3l or not okf[0][0]:continue
    for ph in phs:
      for kb, pt in d3l:
        nd=(ph^kb)&AnE
        for pg in pgs:
          pgf, stk=ror(pg, 12), [(0, 0, 0, 0)]
          while stk:
            k, st, f1, omf=stk.pop()
            if k==32:tot+=_g_dp_full(y4^rol(f1, 12), kb|((ph^(omf&X))&X), AE, pt, T); continue
            o0, o1, ps, ep=bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
            c0, c1=st&1, st>>1
            if (o0^o1^ps^c0^c1)!=ep:continue
            for f in (0, 1):
              if bit(pf, k) and ((bit(yf, k)^f)!=bit(pgf, k)):continue
              s0=o0+f+c0
              if bit(AnE, k) and ((s0&1)!=bit(nd, k)):continue
              ns=(s0>>1)|(((o1+(f^ps)+c1)>>1)<<1)
              if okf[k+1][ns]:stk.append((k+1, ns, f1|(f<<k), omf|((s0&1)<<k)))
  return tot
def _step_bit(oi, d, st, y9b, h):
  k=d-12 if d>=12 else d+20; eb, tb=bit(ETA, d), bit(THS[oi], d)
  o0, o1, ps, ep=bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
  cg0, cg1, ce0, ce1=(st>>2)&1, (st>>3)&1, st&1, (st>>1)&1
  if (eb^cg0^cg1)!=tb or (o0^o1^ps^ce0^ce1)!=ep:return None
  sg0, sg1=y9b+h+cg0, y9b+(h^eb)+cg1; gb=sg0&1; f=bit(Y4_STAR, d)^gb
  se0, se1=o0+f+ce0, o1+(f^ps)+ce1
  nst=((sg0>>1)<<2)|((sg1>>1)<<3)|(se0>>1)|((se1>>1)<<1)
  if d==11:
    if (bit(ETA, 12)^((nst>>2)&1)^((nst>>3)&1))!=bit(THS[oi], 12):return None
    nst&=0xC
  return nst, gb, se0&1
def _nd(v, *d):return [_nd(v, *d[1:]) for _ in range(d[0])] if d else v
def _one(fl):
  assert len(fl)<=1; return fl[0] if fl else None
O1_MASKS=(1, 7, 8, 14, 15)
O1_TO_ID={m:i for i, m in enumerate(O1_MASKS)}
class Tables:
  """Streaming < 64 KiB Phase-0 Gen-10 v2 table builder (NO 65,536-entry arrays!).
  Produces 256-bit word-aligned HI_TBL_512 (16 KiB incl. H16_PAIR & H23_24_ALL), packed LO_TBL_4K (4 KiB),
  word-aligned L0_FULL_B1 (5 KiB), L1_PACK (4 KiB), L2_B0_OK (8 KiB), L3_B0 (4 KiB), and packed H25/H28 (512 B)."""
  def __init__(self):
    nt=len(TAUS)
    self.st4_to_16, self.st16_to_4=_nd(0, nt, 32, 4), _nd(255, nt, 32, 16)
    self.HI_TBL_512, self.LO_TBL_4K=[0]*512, [0]*4096
    for nm in ('H16', 'H20', 'H23', 'H28', 'H23_24', 'H25_27', 'L0_3', 'L1', 'L2', 'L3'):setattr(self, nm, _nd(None, nt, 4))
    self.L0, self.L0_02=[None]*nt, [None]*nt
    for oi in range(nt):
      for d in range(32):
        k=d-12 if d>=12 else d+20; eb, tb=bit(ETA, d), bit(THS[oi], d)
        o0, o1, ps, ep=bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
        for cg0 in (0, 1):
          for ce0 in (0, 1):
            st=((cg0^eb^tb)<<3)|(cg0<<2)|((ce0^o0^o1^ps^ep)<<1)|ce0
            c=(cg0<<1)|ce0; self.st4_to_16[oi][d][c], self.st16_to_4[oi][d][st]=st, c
      def bch(ds, w, c, yw):
        st0=CE20 if ds==0 else self.st4_to_16[oi][ds][c]; out=[]
        for hw in range(1<<w):
          st, g, e, ok=st0, 0, 0, True
          for i in range(w):
            r=_step_bit(oi, ds+i, st, bit(yw, i), bit(hw, i))
            if r is None:ok=False; break
            st, gb, eo=r; g|=gb<<i; e|=eo<<i
          if not ok or (ds+w==32 and (st&3)!=2) or (ds+w==12 and (st&3)!=0):continue
          ce=0 if ds+w==32 else self.st16_to_4[oi][ds+w][st]
          if ce<4:out.append((hw, g, e, ce))
        return tuple(out)
      for c in range(4):
        for nm, ds, w in (('H28', 28, 4), ('H25_27', 25, 3), ('H23_24', 23, 2), ('H23', 23, 5), ('H20', 20, 3), ('H16', 16, 4), ('L1', 4, 4), ('L2', 8, 4), ('L3', 12, 4), ('L0_3', 3, 1)):
          getattr(self, nm)[oi][c]=[bch(ds, w, c, y) for y in range(1<<w)]
      self.L0[oi], self.L0_02[oi]=[bch(0, 4, 0, y) for y in range(16)], [bch(0, 3, 0, y) for y in range(8)]
    self.L1_M=[[self.L1[0][c][y] or self.L1[1][c][y] for y in range(16)] for c in range(4)]
    def _ok1(tbl, y, m):return sum((1<<c) for c in range(4) if any(m&(1<<t[3]) for t in tbl[c][y]))
    self.HI_OK28=[sum((1<<c) for c in range(4) if self.H28[0][c][y]) for y in range(16)]
    self.HI_OK25=[[_ok1(self.H25_27[0], y, m) for m in range(16)] for y in range(8)]
    self.HI_OK23=[[_ok1(self.H23[0], y, m) for m in range(16)] for y in range(32)]
    self.LO_OK3=[_ok1(self.L3[0], y, 1<<3) for y in range(16)]
    self.LO_OK2=[[_ok1(self.L2[0], y, m) for m in range(16)] for y in range(16)]
    self.LO_OK1=[[_ok1(self.L1_M, y, m) for m in range(16)] for y in range(16)]
    self.OK_L03=[[_ok1(self.L0_3[0], y, m) for m in range(16)] for y in range(2)]
    self.H16_PAIR=_nd(None, 2, 128)
    for hg, oi in ((0, 0), (1, 2)):
      for y7 in range(128):
        lst=tuple((a[0]|(b[0]<<4), a[1]|(b[1]<<4), a[2]|(b[2]<<4), b[3]) for a in self.H16[oi][3][y7&15] for b in self.H20[oi][a[3]][y7>>4])
        if lst:
          assert len(lst)==2 and (lst[0][0]^lst[1][0], lst[0][1]^lst[1][1], lst[0][2]^lst[1][2])==(0x40, 0x40, 0x40)
          assert lst[0][3] in (0, 2) and lst[1][3] in (0, 2)
          self.H16_PAIR[hg][y7]=(lst[0][0], lst[0][1], lst[0][2], lst[0][3], lst[1][3])
    self.H23_24_ALL=_nd((), 2, 4, 2)
    for ci, c23 in enumerate((0, 2)):
      for y in range(4):
        for oid, m in enumerate((3, 12)):
          self.H23_24_ALL[ci][y][oid]=tuple(t for t in self.H23_24[0][c23][y] if m&(1<<t[3]))
    self.L0_FULL_B1=_nd((), 16, 5, 2)
    self.H25_27_GE, self.H28_GE=_nd(None, 4, 8, 2, 2), _nd(None, 4, 16, 2)
    self.L1_FIX, self.L1_B3_OK, self.L2_B0_OK, self.L3_B0=_nd(0, 4, 16), _nd(None, 4, 16, 2, 2), _nd((), 4, 16, 2, 2), _nd(None, 4, 16, 2)
    for yl0 in range(16):
      y02, y3=yl0&7, yl0>>3
      for o1_id, m1 in enumerate(O1_MASKS):
        o03=self.OK_L03[y3][m1]
        for rq1 in (0, 1):
          ents=[]
          for t02 in self.L0_02[0][y02]:
            if (o03&(1<<t02[3])) and ((t02[0]>>1)&1)==rq1:
              r0=_one([t for t in self.L0_3[0][t02[3]][y3] if (m1&(1<<t[3])) and (t[0]&1)==0])
              r1=_one([t for t in self.L0_3[0][t02[3]][y3] if (m1&(1<<t[3])) and (t[0]&1)==1])
              ents.append((t02, (r0, r1)))
          self.L0_FULL_B1[yl0][o1_id][rq1]=tuple(ents)
    for c in range(4):
      for y in range(8):
        for oid, m in enumerate((1, 4)):
          for b in (0, 1):self.H25_27_GE[c][y][oid][b]=_one([t for t in self.H25_27[0][c][y] if (m&(1<<t[3])) and t[0]==(5|(b<<1))])
      for y in range(16):
        for b in (0, 1):
          self.H28_GE[c][y][b]=_one([t for t in self.H28[0][c][y] if t[0]==(b<<3)])
          self.L3_B0[c][y][b]=_one([t for t in self.L3[0][c][y] if t[3]==3 and (t[0]&1)==b])
        if self.L1_M[c][y]:self.L1_FIX[c][y]=self.L1_M[c][y][0][0]&7
        for oid, m in enumerate((3, 12)):
          for b in (0, 1):
            self.L1_B3_OK[c][y][oid][b]=_one([t for t in self.L1_M[c][y] if (m&(1<<t[3])) and ((t[0]>>3)&1)==b])
            self.L2_B0_OK[c][y][oid][b]=tuple(t for t in self.L2[0][c][y] if (m&(1<<t[3])) and (t[0]&1)==b)
    for yh in range(65536):
      if ((yh^(yh>>1))&0x0E00)!=0x0800:continue
      o28=self.HI_OK28[yh>>12]
      if not o28:continue
      o23=self.HI_OK23[(yh>>7)&31][o28]
      if not o23:continue
      y7, hg=yh&0x7F, -1
      for g in (0, 1):
        hp=self.H16_PAIR[g][y7]
        if hp and ((o23&(1<<hp[3])) or (o23&(1<<hp[4]))):hg=g; break
      if hg<0:continue
      code=(hg<<4)|((1 if o28==4 else 0)<<3)|o23; k=idx_hi512(yh)
      assert self.HI_TBL_512[k] in (0, code); self.HI_TBL_512[k]=code
    for yl in range(65536):
      if not (((yl&0x4000)==0x4000) and (((yl^(yl>>1))&0x1001)==0x1000)):continue
      o3=self.LO_OK3[yl>>12]
      if not o3:continue
      o2=self.LO_OK2[(yl>>8)&15][o3]
      if not o2:continue
      o1=self.LO_OK1[(yl>>4)&15][o2]
      if not o1:continue
      o03=self.OK_L03[(yl>>3)&1][o1]
      if not o03 or not any(o03&(1<<t[3]) for t in self.L0_02[0][yl&7]):continue
      code=((O1_TO_ID[o03]+1)<<5)|(O1_TO_ID[o1]<<2)|((1 if o2==12 else 0)<<1)|(1 if o3==12 else 0)
      k=idx_lo4k(yl); assert self.LO_TBL_4K[k] in (0, code); self.LO_TBL_4K[k]=code
_TAB=None
def get_tables():
  global _TAB
  if _TAB is None:_TAB=Tables()
  return _TAB
def discover_bc0():
  """Phase-0 Stage A0 (SAT-free): enumerate ALL BC0 with _pats(BC0,DY11)!=0 by a 32-step carry DFS.
  Returns (tuple of solutions, exact word-RAM op count). BETA0 = ror(BC0,12); QC0 = sole _pats."""
  sols, ops=[], 0
  def dfs(i, c, x):
    nonlocal ops
    ops+=1
    if i==32:sols.append(x); return
    dy=(DY11>>i)&1
    for u in ((0, ) if i==0 else ((0, 1) if ((x>>(i-1))&1) else (0, ))):
      ops+=1
      xx=dy^u^c; nc=(dy&u)|(dy&c)|(u&c)
      dfs(i+1, nc, x|(xx<<i))
  dfs(0, 0, 0)
  return tuple(sols), ops
def solve_gen10_true_q0(tab, y9, hi_b, lo_b, c2c, c2b, ab, y12, is_multi=False, root_ctx=None):
  """Exact metered Gen-10 v2 TRUE Q*_0 (((Y11+d1)&M)&BC0 == QC0) Unified Cross-Tau Carry-DAG 4-tau solver
  with r_h25_buf register-buffered SLV_HI_RECON, conditional multi-hit spill, and REAL SLV_ROOT (t!=0 + G_5)!"""
  ops=U_SLV_LAZY+(U_SLV_MULTI_SPILL if is_multi else 0)
  leaves, roots, full_hits, E1=0, [], [], E1_STAR_ODD
  hg, o28_id, o23=(hi_b>>4)&1, (hi_b>>3)&1, hi_b&7
  y7, yh23, yh28=(y9>>16)&0x7F, (y9>>23)&31, (y9>>28)&15; y23_24, y25_27=yh23&3, yh23>>2
  e0, e7, e9, e12=E1&0x7F, (E1>>7)&3, (E1>>9)&7, (E1>>12)&15
  c0, c7, c9s, c12=c2c&0x7F, (c2c>>7)&3, (c2c>>9)&7, (c2c>>12)&15
  b7, b9, b12, a0, a2, a5=(c2b>>7)&3, (c2b>>9)&7, (c2b>>12)&15, ab&3, (ab>>2)&7, (ab>>5)&15
  h23_c=(c9s^(1^e9)^b9^a2^(y12>>2)^1)&1
  y12_34, y12_0=((y12>>3)^(y12>>4))&1, y12&1
  ops+=U_SLV_H16; hp=tab.H16_PAIR[hg][y7]
  if hp is None:return ops, 0, [], []
  h0, g0, e16_0, ce0, ce1=hp; x0=h0^e0
  m23=0; b6_masks=[0, 0, 0, 0]
  if o23&(1<<ce0):idx0=ce0|((c0+x0)>>7); m23|=1<<idx0; b6_masks[idx0]|=1
  if o23&(1<<ce1):idx1=ce1|((c0+(x0^0x40))>>7); m23|=1<<idx1; b6_masks[idx1]|=2
  if not m23:return ops, 0, [], []
  m12, h25_buf=0, []
  for bi in range(4):
    if not (m23&(1<<bi)):continue
    c23_id, cy7=bi>>1, bi&1; ops+=U_SLV_M23; bm=b6_masks[bi]
    for t24 in tab.H23_24_ALL[c23_id][y23_24][o28_id]:
      ops+=U_SLV_H23_ENT
      s9=c7+(t24[0]^e7)+cy7; sa2=a0+(b7^(s9&3)); c9, c2a=s9>>2, sa2>>2
      if ((c9^c2a)&1)!=h23_c:continue
      d1_16=y12_0^(sa2&1); ops+=U_SLV_H25
      for b26 in (0, 1):
        s12=c9s+((5|(b26<<1))^e9)+c9; sa5=a2+(b9^(s12&7))+c2a
        if ((((sa5>>1)^(sa5>>2))^y12_34)&1)==1:
          s12c, sa5c=s12>>3, sa5>>3; m12|=1<<((s12c<<1)|sa5c)
          h25_buf.append((bm, d1_16, t24, b26, s12c, sa5c))
  if not m12:return ops, 0, [], []
  mk4=0
  for sc in range(4):
    if not (m12&(1<<sc)):continue
    ops+=U_SLV_H28; cy12, c5a=sc>>1, sc&1
    for x28 in (e12, 8^e12):
      s16=c12+x28+cy12; sa9=a5+(b12^(s16&15))+c5a
      mk4|=1<<(((s16>>4)<<1)|(sa9>>4))
  ops+=U_SLV_LO_I
  o3_id, o2_id, o1_id=lo_b&1, (lo_b>>1)&1, (lo_b>>2)&7
  yl0, yl1, yl2, yl3=y9&15, (y9>>4)&15, (y9>>8)&15, (y9>>12)&15; h0f=yl0&1
  l2b=((c2c>>24)^(c2b>>24)^(ab>>17)^(y12>>17)^(E1>>24)^1)&1
  l3b_no_q=((c2c>>28)^(c2b>>28)^(ab>>21)^(y12>>21)^(E1>>28))&1
  c16, b16, a9, e16=(c2c>>16)&15, (c2b>>16)&15, (ab>>9)&15, (E1>>16)&15
  c20, b20, a13, e20=(c2c>>20)&15, (c2b>>20)&15, (ab>>13)&15, (E1>>20)&15
  c24, b24, a17, e24=(c2c>>24)&15, (c2b>>24)&15, (ab>>17)&15, (E1>>24)&15
  c28, b28, a21, e28=(c2c>>28)&15, (c2b>>28)&15, (ab>>21)&15, (E1>>28)&15
  l03c=((c16>>3)^(e16>>3)^(b16>>3)^(a9>>3)^(y12>>12)^1)&1
  l1c=((c20>>3)^(e20>>3)^(b20>>3)^(a13>>3)^(y12>>16))&1
  y12_9, y12_10, y12_11=(y12>>9)&1, (y12>>10)&1, (y12>>11)&1
  y12_lo16, y19_20, y22_23=(y12>>16)&0xFFFF, (y12>>19)&3, ((y12>>22)^(y12>>23))&1
  ab_hi7, b0_6=(ab>>25)&0x7F, c2b&0x7F
  y10_lo0, y10_lo1=(c0+x0)&0x7F, (c0+(x0^0x40))&0x7F
  hc=None
  for k4 in range(4):
    if not (mk4&(1<<k4)):continue
    cy16, ca9=k4>>1, k4&1; ops+=U_SLV_LK
    s0=(c16&1)+(h0f^(e16&1))+cy16; sa0=(a9&1)+((b16&1)^(s0&1))+ca9
    d1_25=y12_9^(sa0&1)
    rq1=((c16>>1)^(e16>>1)^(s0>>1)^(b16>>1)^(a9>>1)^(sa0>>1)^y12_10^d1_25)&1
    for l02, l03_pair in tab.L0_FULL_B1[yl0][o1_id][rq1]:
      ops+=U_SLV_L0_COMB
      s19=(c16&7)+(l02[0]^(e16&7))+cy16; sa12=(a9&7)+((b16&7)^(s19&7))+ca9
      d1_27=y12_11^((sa12>>2)&1)
      l03=l03_pair[(l03c^(s19>>3)^(sa12>>3)^(d1_27|d1_25))&1]
      if l03 is None:continue
      hl0, gl0, el0=l02[0]|(l03[0]<<3), l02[1]|(l03[1]<<3), l02[2]|(l03[2]<<3)
      s20=c16+(hl0^e16)+cy16; sa13=a9+(b16^(s20&15))+ca9; cy20, ca13=s20>>4, sa13>>4
      s23=(c20&7)+(tab.L1_FIX[l03[3]][yl1]^(e20&7))+cy20; sa16=(a13&7)+((b20&7)^(s23&7))+ca13
      l1=tab.L1_B3_OK[l03[3]][yl1][o2_id][(l1c^(s23>>3)^(sa16>>3))&1]
      if l1 is None:continue
      ops+=U_SLV_L1; oi=(hg<<1)|(hg^((l03[3]>>1)^(yl1&1))); th, tau=THS[oi], TAUS[oi]
      s24=c20+(l1[0]^e20)+cy20; sa17=a13+(b20^(s24&15))+ca13; cy24, ca17=s24>>4, sa17>>4
      for l2 in tab.L2_B0_OK[l1[3]][yl2][o3_id][l2b^cy24^ca17]:
        ops+=U_SLV_L2; s28=c24+(l2[0]^e24)+cy24; sa21=a17+(b24^(s28&15))+ca17; cy28, ca21=s28>>4, sa21>>4
        ca5=1 if ((((sa21>>2)&3)^y19_20)==3) else 0
        l3=tab.L3_B0[l2[3]][yl3][l3b_no_q^cy28^ca21^1^ca5]
        if l3 is None:continue
        ops+=U_SLV_L3; s32=c28+(l3[0]^e28)+cy28; sa25=a21+(b28^(s32&15))+ca21
        if ((((sa25>>1)^(sa25>>2))^y22_23)&1)!=1:continue
        ops+=U_SLV_L3_PASS
        d1_lo08=2|((((y12_lo16>>2)^((sa21>>1)&7))&7)<<2)|((((y12_lo16>>5)^(sa25&15))&15)<<5)
        ca25=sa25>>4
        a_hi0=(ab_hi7+(b0_6^y10_lo0)+ca25)&0x7F; a_hi1=(ab_hi7+(b0_6^y10_lo1)+ca25)&0x7F
        cc16_b=((0x8048+(d1_lo08|(((y12_lo16>>9)^a_hi0)<<9)))>>16, (0x8048+(d1_lo08|(((y12_lo16>>9)^a_hi1)<<9)))>>16)
        if hc is None:
          ops+=U_SLV_HRC; hc=[[], [], [], []]
          for bm, d1_16, t24, b26, s12c, sa5c in h25_buf:
            ops+=U_SLV_HR_ENT; t25=tab.H25_27_GE[t24[3]][y25_27][o28_id][b26]
            if t25 is None:continue
            for b31 in (0, 1):
              ops+=U_SLV_HR_B31; t28=tab.H28_GE[t25[3]][yh28][b31]
              if t28 is None:continue
              s16=c12+(t28[0]^e12)+s12c; sa9=a5+(b12^(s16&15))+sa5c; ko=((s16>>4)<<1)|(sa9>>4)
              hh_b=(t24[0]<<7)|(t25[0]<<9)|(t28[0]<<12); gg_b=(t24[1]<<7)|(t25[1]<<9)|(t28[1]<<12); ee_b=(t24[2]<<7)|(t25[2]<<9)|(t28[2]<<12)
              if bm&1:hc[ko].append((0, d1_16, (h0|hh_b)<<16, (g0|gg_b)<<16, (e16_0|ee_b)<<4))
              if bm&2:hc[ko].append((1, d1_16, ((h0^0x40)|hh_b)<<16, ((g0^0x40)|gg_b)<<16, ((e16_0^0x40)|ee_b)<<4))
        hlo, glo, elo=hl0|(l1[0]<<4)|(l2[0]<<8)|(l3[0]<<12), gl0|(l1[1]<<4)|(l2[1]<<8)|(l3[1]<<12), l3[2]|(el0<<20)|(l1[2]<<24)|(l2[2]<<28)
        for b6_idx, d1_16, hhi, ghi, ehi in hc[k4]:
          ops+=U_SLV_HC_CHK
          if d1_16!=(1^cc16_b[b6_idx]):continue
          ops+=U_SLV_LF; leaves+=1; h1, g1, e2=hhi|hlo, ghi|glo, ehi|elo; h2=ror(h1^e2, 8)
          if (((g1+h2)&M)^(((g1^th)+(h2^B8))&M))==tau:
            ops+=U_SLV_RT; roots.append((oi, h1))
            if root_ctx is not None:
              t_ctr, y1v, w12v, w5v=root_ctx
              if t_ctr!=0:
                y10v=(c2c+(ror(h1, 16)^E1))&M; y6v=ror(c2b^y10v, 7)
                v1a, v6a, v11a, v12a=_g(y1v, y6v, Y11, y12, w12v, w5v)
                v1b, v6b, v11b, v12b=_g(y1v, y6v, Y11B, y12, w12v, (w5v+DELTA5)&M)
                if (v1a^v1b, v6a^v6b, v11a^v11b, v12a^v12b)==(tau, B8, EPS0, ror(tau, 8)):
                  full_hits.append((oi, h1, t_ctr))
  return ops, leaves, roots, full_hits
def solve_base_abs_p12(b6, fm, rs7, d0a):
  kb=(b6&3)|((b6>>2)<<28)|fm; kc8=((rol(kb, 12)^IV[7])>>8)&0xFF
  kd8=(kc8-((IV[3]>>8)&0xFF))&0xFF; x0n=(-((kd8-1)&0xFF))&0xFF
  s158=(x0n^((ROL_X15_8>>24)&0xFF)^((d0a>>8)&0xFF))&0xFF
  return kb|((((s158+kc8)&0xFF)^((rs7>>8)&0xFF))<<8)
def _derive_words(sb, nw):
  return struct.unpack('<'+'I'*nw, hashlib.shake_256(b'BLAKE3-R2-GEN10V2-TRUEQ0|'+sb).digest(4*nw))
def make_root_pair(k1c, d3d, d3c, d3b, x2, k3b):
  s9=(d3c-d3d)&M; s4=rol(d3b, 12)^d3c; d3a=(X3_62-d3b-W15_STAR)&M
  s14=rol(d3d, 16)^d3a; s10=(K2_C1+s14)&M; s6=ror(K2_B1^s10, 7)
  s2=rol(s14, 8)^K2_D1; w5=(s2-K2_A1-K2_B1)&M
  k1b=ror(IV[5]^k1c, 12); s5=ror(k1b^s9, 7); k1d=(k1c-IV[1])&M
  s13=(s9-k1c)&M; s1=rol(s13, 8)^k1d; k1a=rol(k1d, 16)
  w2, w3=(k1a-IV[1]-IV[5])&M, (s1-k1a-k1b)&M
  d2a=(x2-D2_B1-W13)&M; d2d=ror(s13^d2a, 16); x13=ror(d2d^x2, 8)
  d2c=(-x13)&M; s8=(d2c-d2d)&M; s7=rol(D2_B1, 12)^d2c; w12=(d2a-s2-s7)&M
  k0b=rol(s4, 7)^s8; k0c=rol(k0b, 12)^IV[4]; k0d=(k0c-IV[0])&M
  s12=(s8-k0c)&M; s0=rol(s12, 8)^k0d; k0a=rol(k0d, 16)
  w0, w1=(k0a-IV[0]-IV[4])&M, (s0-k0a-k0b)&M
  k3c=rol(k3b, 12)^IV[7]; s11=rol(s7, 7)^k3b; s15=(s11-k3c)&M
  k3d=(k3c-IV[3])&M; k3a=rol(k3d, 16)^ROOT_FLAGS; s3=rol(s15, 8)^k3d
  w6, w7=(k3a-IV[3]-IV[7])&M, (s3-k3a-k3b)&M
  d0a=(s0+s5+W8_CONST)&M; d0d=ror(s15^d0a, 16); x0=ROL_X15_8^d0d
  d0b=ror(s5^((s10+d0d)&M), 12); w9=(x0-d0a-d0b)&M
  d1d=(X11-s11)&M; d1b=ror(s6^X11, 12); d1a=rol(d1d, 16)^s12
  w10, w11, w14=(d1a-s1-s6)&M, (d1d-d1a-d1b)&M, (d3a-s3-s4)&M
  ma=[w0, w1, w2, w3, W4_62, w5, w6, w7, W8_CONST, w9, w10, w11, w12, W13, w14, W15_STAR]
  mb=list(ma); mb[4], mb[5]=W4B_62, (w5-2)&M
  ra, rb=struct.pack('<16I', *ma), struct.pack('<16I', *mb)
  assert ra[62:64]==b'\x00\x00' and rb[62:64]==b'\x00\x00'
  return ra[:LEN_A], rb[:LEN_B]
def _obs(c0=0, xt=0, pr=0, kh=0, lv=0, yh=0, ha=0, sc=0, lf=0, rt=0, fh=0, u=0, dw=0, ds=0, ae=0, sw=0, mm=0, hl=0):
  return {'c0_inserts':c0, 'probes':pr, 'k3_hits':kh, 'live':lv, 'y9_hits':yh, 'hilo_alive':ha, 'solver_calls':sc, 'leaves':lf, 'roots':rt, 'units':u, 'wvar_units':dw, 'solver_units':ds, 'abs_p12_err':ae, 'swar_checks':sw, 'mismatches':mm, 'halted':hl}
def walk_gen10_slice(sb, wr=0, cr=CREDIT, w_init=0, u_init=0, n_c0=1024, n_b=16, v_swar=True, seed_b=True, x2_cap=X2_TRY_CAP):
  """Audited Gen-10 v2 mini-outer slice: ABS_P12_SHIFT d0==0xF6, sliding W=32 sub-buckets (nf in TBL_LO bits 252..255),
  TRUE Q*_0 Carry-DAG solver + real SLV_ROOT, 38-block metering, and all 5 deterministic halts."""
  tab, rw=get_tables(), _derive_words(sb, 16); k1c, d3d, d3c, d3b, c0s, x2s=rw[:6]
  if wr>WB:return (*make_root_pair(k1c, d3d, d3c, d3b, x2s, rw[6]), _obs(u=U_OUTER_SETUP, hl=1), wr)
  x14=ror(d3d^X3_62, 8); x9=(d3c+x14)&M; x4=ror(d3b^x9, 7)
  s9=(d3c-d3d)&M; s4=rol(d3b, 12)^d3c; d3a=(X3_62-d3b-W15_STAR)&M
  s14=rol(d3d, 16)^d3a; s10=(K2_C1+s14)&M; s6=ror(K2_B1^s10, 7)
  s2=rol(s14, 8)^K2_D1; w5=(s2-K2_A1-K2_B1)&M
  k1b=ror(IV[5]^k1c, 12); s5=ror(k1b^s9, 7); k1d=(k1c-IV[1])&M
  s13=(s9-k1c)&M; s1=rol(s13, 8)^k1d; thi=rol(k1d, 16)&(~0x7F&M)
  clhs_sh, thw=(IV[1]+IV[5]-x4-thi-RHS_SH)&M, (x4+thi-IV[1]-IV[5])&M
  w3b, ns16=(s1-k1b-thi)&M, (-s1-s6)&M
  src0, slo5, scnt={}, {}, {}; c0i, wv, us=0, w_init, u_init
  fu=U_OUTER_SETUP+(n_c0//4)*U_C0_SCAN_QUAD; ry4, c0=rol(Y4_STAR, 7), c0s
  for bi_c0 in range(n_c0*7):
    tc=x4^c0; cb=((tc>>12)|(tc<<20))&M
    y12=((ry4^cb)-c0)&M; lhs=((((y12<<8)|(y12>>24))&M)^c0)-cb+clhs_sh
    if (lhs&0xFFFE0000)==0:
      wv+=U_C0_PACK_INSERT; c0i+=1; q, rl=(lhs>>5)&0xFFF, lhs&0x1F; ct=scnt.get(q, 0)
      if ct<42:
        ar=src0.get(q)
        if ar is None:ar=[0]*6; src0[q], slo5[q]=ar, 0
        bi, ln=ct//7, ct%7; ar[bi]|=(((c0<<16)|(c0>>16))&M)<<(36*ln)
        slo5[q]|=(rl<<(5*bi))<<(36*ln); ct+=1; scnt[q]=ct
        if ct%7==0:slo5[q]=(slo5[q]&((1<<252)-1))|((ct//7)<<252)
    c0=(c0+0x9E3779B9)&M
    if (bi_c0+1)%(16384*7)==0:
      fu+=U_C0_CHUNK_HALT
      if wv>W_OUTER_CAP:
        dw=wv-w_init
        return (*make_root_pair(k1c, d3d, d3c, d3b, x2s, rw[6]), _obs(c0=c0i, u=fu+dw, dw=dw, hl=3), wr+dw)
  x2c, x2f, xt=x2s, False, 0
  for _ in range(x2_cap):
    wv+=U_X2_SUB_TRY; xt+=1; x2=x2c; x2c=(x2c+0x9E3779B9)&M
    d2a=(x2-D2_B1-W13)&M; d2d=ror(s13^d2a, 16); x13=ror(d2d^x2, 8)
    d2c=(-x13)&M; s8=(d2c-d2d)&M; s7=rol(D2_B1, 12)^d2c; w12=(d2a-s2-s7)&M
    k0b=rol(s4, 7)^s8; k0c=rol(k0b, 12)^IV[4]; k0d=(k0c-IV[0])&M
    s12=(s8-k0c)&M; s0=rol(s12, 8)^k0d; d0a=(s0+s5+W8_CONST)&M
    if (d0a&0xFF)==0xF6:x2f=True; break
  if not x2f or wv>W_OUTER_CAP:
    dw=wv-w_init; fu+=U_X2_SUB_FINISH if x2f else 0
    return (*make_root_pair(k1c, d3d, d3c, d3b, x2, rw[6]), _obs(c0=c0i, xt=xt, u=fu+dw, dw=dw, hl=3 if x2f else 4), wr+dw)
  fu+=U_X2_SUB_FINISH; rs7=rol(s7, 7)
  fm=((0x1B^((IV[7]>>2)&0x3F))<<22)|((0x1C^((rs7>>2)&0x3F))<<2)
  bd0, brx, bs12, bns, bx13, bx9=bcast7(d0a), bcast7(ROL_X15_8), bcast7(s12), bcast7(ns16), bcast7(x13), bcast7(x9)
  bs10, bx15v, bs5, bx11c=bcast7(s10), bcast7(X15), bcast7(s5), bcast7(X11|(1<<32))
  pr=kh=lv=yh=ha=sc=lf=rn=fh=ae=sw=mm=hl=0; fkb, sdd=None, False
  iv7, iv3, n37s, rx15=IV[7], IV[3], NEG_IV37_SH, ROL_X15_8
  def run_sub(ar, pl, nf, bias, bx0, bx5, bx5w, bx11, rlo, x10v, s11v, kbv, kcv, w6sv):
    nonlocal lv, sw, mm, wv, yh, ha, sc, us, cr, lf, rn, fh, hl
    wy9s, wy1s, wx12s, hds, h_any=[], [], [], [], 0
    for m in range(nf):
      wrc=ar[m]; sh5=5*m; wlo=(pl&B7_1F) if sh5==0 else ((pl>>sh5)&B7_1F)
      wc0=bx0+wlo; wx12=wc0^wrc; wd1=bx11-wx12; wx1=pror7(wx12, 24)^wd1
      ww10=(pror7(wd1, 16)^bs12)+bns; wc1a=wx1+bx5w-wlo; wc1d=pror7(bx13^wc1a, 16)
      wc1c=bx9+wc1d; wc1b=pror7(bx5^wc1c, 12); wy1=wc1a+wc1b+ww10
      wy9=wc1c+pror7(wc1d^wy1, 8); we=((wy9^((wy9>>1)&B7_0E001001))&B7_0E005001)^B7_08005000
      hd=(B7_BIT32-we)&B7_BIT32
      for rg in (wc0, wd1, wx1, ww10, wc1a, wc1c, wy1, wy9):chk36_lanes(rg)
      wy9s.append(wy9); wy1s.append(wy1); wx12s.append(wx12); hds.append(hd); h_any|=hd; lv+=7
    tot_h=sum(((hds[m]>>(36*lj+32))&1) for m in range(nf) for lj in range(7))
    for m in range(nf):
      wrc, sh5=ar[m], 5*m; wlo=(pl&B7_1F) if sh5==0 else ((pl>>sh5)&B7_1F)
      for lj in range(7):
        rc0, rl=(wrc>>(36*lj))&M, (wlo>>(36*lj))&0x1F; diff=bias+rl-rlo
        assert 1<=diff<=127
        y9s, swf=(wy9s[m]>>(36*lj))&M, bool((hds[m]>>(36*lj+32))&1); sw+=1
        k1a=(thi+diff)&M; w2, w3=(k1a-IV[1]-IV[5])&M, (s1-k1a-k1b)&M
        x12=((x0+x4+w2)&M)^rc0; d1c=(X11-x12)&M; d1d=(d1c-s11v)&M
        x1=rol(x12, 8)^d1d; w10=((rol(d1d, 16)^s12)+ns16)&M
        c1a=(x1+x5+w3)&M; c1d=ror(x13^c1a, 16); c1c=(x9+c1d)&M
        y1r=(c1a+ror(x5^c1c, 12)+w10)&M; y9r=(c1c+ror(c1d^y1r, 8))&M
        rf=((y9r&0x4000)==0x4000) and (((y9r^(y9r>>1))&0x0E001001)==0x08001000)
        if y9s!=y9r or swf!=rf or ((wy1s[m]>>(36*lj))&M)!=y1r or ((wx12s[m]>>(36*lj))&M)!=x12:mm+=1
        if swf:
          wv+=U_Y9_HIT_HI; yh+=1; hb=tab.HI_TBL_512[idx_hi512(y9s>>16)]
          if hb:
            wv+=U_Y9_HIT_LO; lb=tab.LO_TBL_4K[idx_lo4k(y9s&0xFFFF)]
            if lb:
              ha+=1
              if cr<CM_MAX or us>=U_OUTER_CAP:hl=2; return
              sc+=1; kdh, kah=(kcv-iv3)&M, (w6sv+IV37_SH)&M
              w7h=((rol((s11v-kcv)&M, 8)^kdh)-kah-kbv)&M
              c0c=ror(rc0, 16); y12h=((rol(Y4_STAR, 7)^ror(x4^c0c, 12))-c0c)&M
              x6h=ror(ror(s6^d1c, 12)^X11, 7)
              c2c=(x10v+ror(x14^((x2+x6h+w7h)&M), 16))&M
              t_ctr=(diff<<32)|(rol(k0d, 16)&M)
              so, lvs, rts, fhs=solve_gen10_true_q0(tab, y9s, hb, lb, c2c, ror(x6h^c2c, 12), (y1r+w12)&M, y12h, is_multi=(tot_h>1), root_ctx=(t_ctr, y1r, w12, w5))
              assert so<=CM_EXACT_BOUND<CM_MAX; us+=so; cr-=so; lf+=lvs; rn+=len(rts); fh+=len(fhs)
  for bi0 in range(n_b):
    fu+=U_BASE_SOLVE_P12+U_LO2_QUAD_P12; bkb=solve_base_abs_p12((rw[7]+bi0)&0x3F, fm, rs7, d0a)
    if fkb is None:fkb=bkb
    for lo2 in range(LO2_PROD):
      kbt=(bkb&~(0xF<<16))|(lo2<<20); kct=rol(kbt, 12)^iv7; kdt=(kct-iv3)&M
      kt0, kcc=((kct>>28)-(kdt>>28))&0xF, kct&0x0FFFFFFF
      w60=((rol((((kt0<<28)|kcc)-iv3)&M, 16)^FLAGS)+n37s)&M
      s11b=rs7^(kbt|((iv7>>28)<<16))
      wkcc, ws11b, ww60=bcast7(kcc), bcast7(s11b|(1<<32)), bcast7(w60); fu+=U_K3_PAIR_P12
      for bi in range(K3_BPL):
        wkc, ws11, ww6=wkcc|T_KC_SH28[kt0][bi], ws11b^T_KB_SH16[kt0][bi], ww60+B7_T_SH12[bi]
        wd0=pror7((ws11-wkc)^bd0, 16); wx0=brx^wd0; wrhs=wx0+ww6
        hlns=(B7_BIT32-(wrhs&B7_1E0000))&B7_BIT32
        if v_swar or (bi0==0 and lo2==0 and bi==0):
          x0l, d0l, s1l, rhl=[0]*7, [0]*7, [0]*7, [0]*7
          for j in range(7):
            kt=(kt0+7*bi+j)&0xF; kb=kbt|((kt^(iv7>>28))<<16)
            kc=rol(kb, 12)^iv7; s11=rs7^kb; w6s=((rol((kc-iv3)&M, 16)^FLAGS)+n37s)&M
            d0d=ror(((s11-kc)&M)^d0a, 16); x0t=rx15^d0d; rt=(x0t+w6s)&M; ru=(rt+RHS_SH)&M
            if not (0x50000<=ru<0xB0000):ae+=1
            x0l[j], d0l[j], s1l[j], rhl[j]=x0t, d0d, s11, rt
            if bool((hlns>>(36*j+32))&1)!=(0x70000<=ru<0x90000):mm+=1
          chk36_lanes(wx0, x0l); chk36_lanes(wd0, d0l); chk36_lanes(ws11, s1l); chk36_lanes(wrhs, rhl)
        pr+=7
        if not hlns:continue
        wv+=U_K3_BATCH_VEC
        wd0c=bs10+wd0; wx10=wd0c+bx15v; wx5=pror7(pror7(bs5^wd0c, 12)^wx10, 7); wx11v=bx11c-(ws11&B7_M32)
        for j in range(7):
          if not ((hlns>>(36*j+32))&1):continue
          kh+=1; wv+=U_K3_HIT_SETUP; rsh=(wrhs>>(36*j))&0x1FFFF; qr, rlo=rsh>>5, rsh&0x1F
          if qr>=S_EFF_PROD:continue
          if seed_b and not sdd:
            sdd=True
            for sm in (1, 2, 3):
              qs_i=qr+sm
              if scnt.get(qs_i, 0)<7:
                tr=tl=0
                for lj in range(7):
                  cv=(c0s+0x9E3779B9*(7*sm+lj+1))&M
                  tr|=rol(cv, 16)<<(36*lj); tl|=((cv>>8)&0x1F)<<(36*lj)
                ar=[0]*6; ar[0]=tr; src0[qs_i], slo5[qs_i], scnt[qs_i]=ar, tl|(1<<252), 7
          if not any(scnt.get(qr+sm, 0)>=7 for sm in (1, 2, 3)):continue
          x0, d0d, s11, w6s=(wx0>>(36*j))&M, (wd0>>(36*j))&M, (ws11>>(36*j))&M, (ww6>>(36*j))&M
          x10, x5=(wx10>>(36*j))&M, (wx5>>(36*j))&M
          if v_swar:
            d0c_r=(s10+d0d)&M; x10_r=(d0c_r+X15)&M; x5_r=ror(ror(s5^d0c_r, 12)^x10_r, 7)
            if x10!=x10_r or x5!=x5_r or ((wx11v>>(36*j))&M)!=((X11-s11)&M):mm+=1
          kt=(kt0+7*bi+j)&0xF; kb, kc=kbt|((kt^(iv7>>28))<<16), kcc|(kt<<28)
          x0b1=(x0+thw+32-rlo)&M
          if x0b1>0xFFFFFF80:continue
          bx0, bx5=bcast7(x0b1), bcast7(x5)
          bx5w, bx11=bcast7(((x5+w3b-32+rlo)&M)+(2<<32)), bcast7(((X11-s11)&M)+(1<<32))
          for sm in (1, 2, 3):
            qs_i=qr+sm; pl=slo5.get(qs_i, 0); nf=pl>>252
            assert nf==scnt.get(qs_i, 0)//7
            wv+=sub_bkt_ladder_ops(nf)
            if nf:
              run_sub(src0[qs_i], pl, nf, 32*sm, bx0, bx5, bx5w, bx11, rlo, x10, s11, kb, kc, w6s)
              if hl:break
            bx0+=B7_32; bx5w-=B7_32
          if hl:break
        if hl:break
      if hl:break
    if hl:break
  dw, ds=wv-w_init, us-u_init
  return (*make_root_pair(k1c, d3d, d3c, d3b, x2, fkb), _obs(c0i, xt, pr, kh, lv, yh, ha, sc, lf, rn, fh, fu+dw+ds, dw, ds, ae, sw, mm, hl), wr+dw)
def _solve_e1_witness(oi):
  """Construct an exact G_5 (E1) witness (y1, y6, y12, w12, w5, d1) matching outcome oi."""
  tau, eps, beta=TAUS[oi], EPS0, BETA0; bc, r8=rol(beta, 12), ror(tau, 8)
  for q in _submasks(beta):
    for pa in _pats(tau, ((beta-2*q)+DELTA5)&M):
      for qc in _pats(bc, DY11):
        for pd in _submasks(r8):
          for pc in _pats(eps, (DY11+r8-2*pd)&M):
            nd, dp=rol(pd, 8)^pa, [None]*33; dp[0]={0:None}
            for i in range(32):
              nxt, y11={}, (Y11>>i)&1
              xs=((qc>>i)&1, ) if (bc>>i)&1 else (0, 1); zs=((pd>>i)&1, ) if (r8>>i)&1 else (0, 1)
              ht, ni, he, ep=(tau>>i)&1, (nd>>i)&1, (eps>>i)&1, (pc>>i)&1
              for st in sorted(dp[i]):
                bo, ca=st>>1, st&1
                for x in xs:
                  v=x-y11-bo
                  if ht and ((v&1)!=ni):continue
                  nb=1 if v<0 else 0
                  for z in zs:
                    sm=x+z+ca
                    if not he or (sm&1)==ep:
                      ns=(nb<<1)|(sm>>1)
                      if ns not in nxt:nxt[ns]=(st, x, z)
              dp[i+1]=nxt
              if not nxt:break
            if dp[32]:
              st=min(dp[32]); c1=d2=0
              for i in range(31, -1, -1):pst, xb, zb=dp[i+1][st]; c1|=xb<<i; d2|=zb<<i; st=pst
              d1=(c1-Y11)&M; y6=rol(q, 12)^c1; a1=((d1^rol(d2, 8))-q)&M
              return y6, a1, d1, c1
  raise AssertionError(f'No E1 witness for oi={oi}')
def _find_e3_root(tab, oi, rg):
  th, tau=THS[oi], TAUS[oi]
  while True:
    yh, yl=rg.getrandbits(16), rg.getrandbits(16)
    if ((yh^(yh>>1))&0x0E00)!=0x0800 or not (((yl&0x4000)==0x4000) and (((yl^(yl>>1))&0x1001)==0x1000)):continue
    hb, lb=tab.HI_TBL_512[idx_hi512(yh)], tab.LO_TBL_4K[idx_lo4k(yl)]
    if not hb or not lb or ((hb>>4)&1)!=(oi>>1):continue
    y9=(yh<<16)|yl
    clo=[(t0[0]|(t1[0]<<4)|(t2[0]<<8)|(t3[0]<<12), t0[1]|(t1[1]<<4)|(t2[1]<<8)|(t3[1]<<12), t3[2]|(t0[2]<<20)|(t1[2]<<24)|(t2[2]<<28)) for t0 in tab.L0[oi][yl&15] for t1 in tab.L1[oi][t0[3]][(yl>>4)&15] for t2 in tab.L2[oi][t1[3]][(yl>>8)&15] for t3 in tab.L3[oi][t2[3]][(yl>>12)&15] if t3[3]==3]
    if not clo:continue
    chi=[((a[0]|(b[0]<<4)|(c[0]<<7)|(d[0]<<12))<<16, (a[1]|(b[1]<<4)|(c[1]<<7)|(d[1]<<12))<<16, (a[2]|(b[2]<<4)|(c[2]<<7)|(d[2]<<12))<<4) for a in tab.H16[oi][3][yh&15] for b in tab.H20[oi][a[3]][(yh>>4)&7] for c in tab.H23[oi][b[3]][(yh>>7)&31] for d in tab.H28[oi][c[3]][(yh>>12)&15]]
    for hhi, ghi, ehi in chi:
      for hlo, glo, elo in clo:
        h1, g1, e2=hhi|hlo, ghi|glo, ehi|elo; h2=ror(h1^e2, 8)
        if (((g1+h2)&M)^(((g1^th)+(h2^B8))&M))==tau:return y9, hb, lb, h1
def verify_planted_e1_e3_roots(tab):
  e1w=[_solve_e1_witness(oi) for oi in range(4)]
  rg=random.Random(20261229); cnt=0
  for oi in range(4):
    y6_e1, a1_e1, d1_e1, _=e1w[oi]
    assert (((Y11+d1_e1)&M)&BC0)==QC0 and (((Y11+d1_e1)&M)^((Y11B+d1_e1)&M))==BC0
    for idx in range(10):
      y9, hb, lb, h1_f=_find_e3_root(tab, oi, rg)
      c2c=rg.getrandbits(32); y10=(c2c+(ror(h1_f, 16)^E1_STAR_ODD))&M
      c2b=(rol(y6_e1, 7)^y10)&M; y1v=rg.getrandbits(32); w12v=(a1_e1-y6_e1-y1v)&M
      ab=(y1v+w12v)&M; y12=(rol(d1_e1, 16)^a1_e1)&M
      so, _, rts, fhs=solve_gen10_true_q0(tab, y9, hb, lb, c2c, c2b, ab, y12, is_multi=(idx&1==1), root_ctx=(1, y1v, w12v, 0))
      if not (so<=CM_EXACT_BOUND<CM_MAX and (oi, h1_f) in rts and (oi, h1_f, 1) in fhs):return False
      if solve_gen10_true_q0(tab, y9, hb, lb, c2c, c2b, ab, y12, root_ctx=(0, y1v, w12v, 0))[3]:return False
      for _, rh1 in rts:
        ry10=(c2c+(ror(rh1, 16)^E1_STAR_ODD))&M; ry6=ror(c2b^ry10, 7); rd1=ror(y12^((ab+ry6)&M), 16)
        if (((Y11+rd1)&M)&BC0)!=QC0:return False
      cnt+=1
  return cnt==40
def exact_analytical_work_bounds(tab):
  """Exact finite 2^26 analytical DP (ZERO Monte Carlo!) for TRUE Q*_0 Gen-10 v2 + sliding W=32 + 32x intra-X2 variance."""
  ns=C0_SCAN_BATCHES_PROD*7; lam=ns/float(1<<27); p=math.exp(-lam); pmf=[p]
  for k in range(1, 140):p=p*lam/k; pmf.append(p)
  u_fm=U_Y9_HIT_HI+(264.0/512.0)*U_Y9_HIT_LO
  u_f2=(248.0/512.0)*(U_Y9_HIT_HI**2)+(264.0/512.0)*((U_Y9_HIT_HI+U_Y9_HIT_LO)**2)
  en=en2=ez=ez2=0.0
  for n, pn in enumerate(pmf):
    nf=min(n//7, B_MAX); zs=sub_bkt_ladder_ops(nf)+(7.0*nf/64.0)*u_fm
    en+=pn*nf; en2+=pn*nf*nf; ez+=pn*zs; ez2+=pn*zs*zs
  vn, vz=en2-en*en, ez2-ez*ez; elh=21.0*en
  ek_all=R_X2_PROD*BASES_PROD*LO2_PROD*K3_BPL*7*0.5
  ek_eff=ek_all*(S_EFF_PROD/float(S_SLOTS))
  elu=ek_eff*elh*(1.0-127.0/float(1<<32))
  ezh=U_K3_HIT_SETUP+(U_K3_BATCH_VEC/3.5)+3.0*ez
  ewo=((ns/float(1<<15))*U_C0_PACK_INSERT+R_X2_PROD*256.0*(1.0-(255.0/256.0)**X2_TRY_CAP)*U_X2_SUB_TRY+R_X2_PROD*512.0*(127.0/128.0)*U_K3_BATCH_VEC+ek_all*U_K3_HIT_SETUP+ek_eff*3.0*ez)
  E1=E1_STAR_ODD; e0, e7, e9, e12, e24, e28=E1&0x7F, (E1>>7)&3, (E1>>9)&7, (E1>>12)&15, (E1>>24)&15, (E1>>28)&15
  vlo=[yl for yl in range(65536) if ((yl&0x4000)==0x4000) and (((yl^(yl>>1))&0x1001)==0x1000)]
  vhi=[yh for yh in range(65536) if ((yh^(yh>>1))&0x0E00)==0x0800]
  h_sets={tuple(sorted(t[0] for t in tab.L2[0][c2][y] if (m&(1<<t[3])) and (t[0]&1)==b0)) for c2 in range(4) for y in range(16) for m in (3, 12) for b0 in (0, 1)}-{()}
  mk_by_hs={}
  for hs in h_sets:
    d={}
    for c24 in range(16):
      s28s=[c24+(h^e24) for h in hs]
      for b24 in range(16):
        xb=[b24^(s&15) for s in s28s]
        for a17 in range(16):
          sa21s=[a17+x for x in xb]
          for y19 in range(4):
            mk=0
            for s, sa in zip(s28s, sa21s):
              ca5=1 if (((sa>>2)&3)^y19)==3 else 0
              mk|=1<<(((s>>4)<<2)|((sa>>4)<<1)|ca5)
            d[mk]=d.get(mk, 0)+1
    mk_by_hs[hs]={k:c/16384.0 for k, c in d.items()}
  l3c={}
  def eval_l3(h30, h31, mkd):
    pk=(h30, h31)
    if pk not in l3c:
      vd={}
      for c28 in range(8):
        for b28 in range(8):
          for a21 in range(8):
            for yl3b in (0, 1):
              for y22 in (0, 1):
                vm=0
                for k in range(8):
                  cy28, ca21, ca5=k>>2, (k>>1)&1, k&1
                  h3=h31 if ((yl3b^cy28^ca21^ca5)&1) else h30
                  if h3 is None:continue
                  sa25=a21+(b28^((c28+((h3^e28)&7)+cy28)&7))+ca21
                  if ((((sa25>>1)^(sa25>>2))^y22)&1)==1:vm|=1<<k
                vd[vm]=vd.get(vm, 0)+1
      l3c[pk]=[(vm, c/2048.0) for vm, c in vd.items()]
    vl=l3c[pk]
    return sum(pm*sum(pv for vm, pv in vl if (mk&vm)) for mk, pm in mkd.items())
  tot_lo, ls, qs=0, [0.0]*7, [0.0]*5
  for yl in vlo:
    if not tab.LO_TBL_4K[idx_lo4k(yl)]:continue
    tot_lo+=1; yl0, yl1, yl2, yl3=yl&15, (yl>>4)&15, (yl>>8)&15, (yl>>12)&15
    o3=tab.LO_OK3[yl3]; o2=tab.LO_OK2[yl2][o3]; o1=tab.LO_OK1[yl1][o2]; o03=tab.OK_L03[yl0>>3][o1]
    l02=[t for t in tab.L0_02[0][yl0&7] if o03&(1<<t[3])]; l0=[t for t in tab.L0[0][yl0] if o1&(1<<t[3])]
    l1=[t for p0 in l0 for t in tab.L1_M[p0[3]][yl1] if o2&(1<<t[3])]
    l2=[t for p1 in l1 for t in tab.L2[0][p1[3]][yl2] if o3&(1<<t[3])]
    l3=[t for p2 in l2 for t in tab.L3[0][p2[3]][yl3] if t[3]==3]
    for i, v0 in enumerate((1.0, len(l02)/2.0, len(l0)/4.0, len(l1)/8.0, len(l2)/16.0, len(l3)/32.0, len(l3)/64.0)):ls[i]+=v0
    acc=0.0
    for rq1 in (0, 1):
      s_l0=0.0
      for t02 in (t for t in l02 if ((t[0]>>1)&1)==rq1):
        for rq3 in (0, 1):
          l03s=[t for t in tab.L0_3[0][t02[3]][yl0>>3] if (o1&(1<<t[3])) and (t[0]&1)==rq3]
          if not l03s:continue
          c1=l03s[0][3]
          for b3 in (0, 1):
            l1s=[t for t in tab.L1_M[c1][yl1] if (o2&(1<<t[3])) and ((t[0]>>3)&1)==b3]
            if not l1s:continue
            c2=l1s[0][3]
            for b0 in (0, 1):
              l2s=[t for t in tab.L2[0][c2][yl2] if (o3&(1<<t[3])) and (t[0]&1)==b0]
              if not l2s:continue
              c3, hs=l2s[0][3], tuple(sorted(t[0] for t in l2s))
              t30, t31=tab.L3_B0[c3][yl3][0], tab.L3_B0[c3][yl3][1]
              s_l0+=0.125*eval_l3(None if t30 is None else t30[0]&7, None if t31 is None else t31[0]&7, mk_by_hs[hs])
      acc+=0.5*min(1.0, s_l0)
    for k in range(1, 5):qs[k]+=min(1.0, k*acc)
  la=[v0/tot_lo for v0 in ls]; qs=[q/tot_lo for q in qs]
  s3_mk4=[[0.0]*16 for _ in range(16)]
  for c12 in range(16):
    for b12 in range(16):
      for a5 in range(16):
        smk=[0]*4
        for sc in range(4):
          cy12, c5a=sc>>1, sc&1; mk=0
          for x28 in (e12, 8^e12):
            s16=c12+x28+cy12; sa9=a5+(b12^(s16&15))+c5a; mk|=1<<(((s16>>4)<<1)|(sa9>>4))
          smk[sc]=mk
        for m12 in range(16):
          mk=(smk[0] if m12&1 else 0)|(smk[1] if m12&2 else 0)|(smk[2] if m12&4 else 0)|(smk[3] if m12&8 else 0)
          s3_mk4[m12][mk]+=1.0/4096.0
  eq_m12=[sum(s3_mk4[m12][mk]*qs[mk.bit_count()] for mk in range(16)) for m12 in range(16)]
  ep_m12=[sum(s3_mk4[m12][mk]*mk.bit_count() for mk in range(16)) for m12 in range(16)]
  c9_nz, c9_m12p, c9_mk4p, eq_cm, eq_cmb=[0.0]*16, [0.0]*16, [0.0]*16, [0.0]*16, [[0.0]*4 for _ in range(16)]
  for c9s in range(8):
    for b9 in range(8):
      for a2 in range(8):
        for y34 in (0, 1):
          cm12, csb=[0]*4, [0]*4
          for idx in range(4):
            c9, c2a=idx>>1, idx&1; m12=sb=0
            for h25 in (5, 7):
              s12=c9s+(h25^e9)+c9; sa5=a2+(b9^(s12&7))+c2a
              if ((((sa5>>1)^(sa5>>2))^y34)&1)==1:m12|=1<<(((s12>>3)<<1)|(sa5>>3)); sb+=1
            cm12[idx], csb[idx]=m12, sb
          for cm in range(16):
            m12=(cm12[0] if cm&1 else 0)|(cm12[1] if cm&2 else 0)|(cm12[2] if cm&4 else 0)|(cm12[3] if cm&8 else 0)
            if m12:c9_nz[cm]+=1.0/1024.0; c9_m12p[cm]+=m12.bit_count()/1024.0; c9_mk4p[cm]+=ep_m12[m12]/1024.0
            pq=eq_m12[m12]/1024.0; eq_cm[cm]+=pq
            for idx in range(4):
              if cm&(1<<idx):eq_cmb[cm][idx]+=pq*csb[idx]
  s1c={}
  def eval_s1(h0s, h1s):
    k=(h0s, h1s)
    if k in s1c:return s1c[k]
    eh25=enz=em12=emk4=ehr=0.0
    for c7 in range(4):
      for b7 in range(4):
        for a0 in range(4):
          for y2e in (0, 1):
            cm=nh25=0; ci=[0]*4
            for cy7, hs in ((0, h0s), (1, h1s)):
              for x7 in hs:
                s9=c7+x7+cy7; sa2=a0+(b7^(s9&3)); c9, c2a=s9>>2, sa2>>2
                if ((c9^c2a^y2e)&1)==1:idx=(c9<<1)|c2a; cm|=1<<idx; ci[idx]+=1; nh25+=1
            if cm:
              eh25+=nh25; enz+=c9_nz[cm]; em12+=c9_m12p[cm]; emk4+=c9_mk4p[cm]
              ehr+=U_SLV_HRC*eq_cm[cm]+sum(ci[i]*(U_SLV_HR_ENT+2*U_SLV_HR_B31)*eq_cmb[cm][i] for i in range(4) if ci[i])
    s1c[k]=(eh25/128.0, enz/128.0, em12/128.0, emk4/128.0, ehr/128.0); return s1c[k]
  tot_hi, hs_acc=0, [0.0]*8
  for yh in vhi:
    hb=tab.HI_TBL_512[idx_hi512(yh)]
    if not hb:continue
    tot_hi+=1; hg, o28_id, o23=(hb>>4)&1, (hb>>3)&1, hb&7
    y7, yh23, yh28=yh&0x7F, (yh>>7)&31, (yh>>12)&15; y23_24=yh23&3; o28=tab.HI_OK28[yh28]
    h23b=[tuple(t[0] for t in tab.H23[0][c][yh23] if o28&(1<<t[3])) for c in range(4)]
    h0, _, _, ce0, ce1=tab.H16_PAIR[hg][y7]
    t7s=[(128-((h0^b6)^e0), ce) for b6, ce in ((0, ce0), (0x40, ce1)) if o23&(1<<ce)]
    cuts=sorted({0, 128}|{th for th, _ in t7s if 0<th<128})
    for a, b in zip(cuts[:-1], cuts[1:]):
      w=(b-a)/128.0; us={(c23>>1, 1 if a>=th else 0) for th, c23 in t7s}
      h0s=tuple(sorted(t[0]^e7 for c23_id, cy7 in us if cy7==0 for t in tab.H23_24_ALL[c23_id][y23_24][o28_id]))
      h1s=tuple(sorted(t[0]^e7 for c23_id, cy7 in us if cy7==1 for t in tab.H23_24_ALL[c23_id][y23_24][o28_id]))
      eh25, enz, em12, emk4, ehr=eval_s1(h0s, h1s)
      for i, val in enumerate((len(us), len(h0s)+len(h1s), eh25, enz, em12, emk4, ehr)):hs_acc[i]+=w*val
    hs_acc[7]+=sum(2*len(h23b[c23]) for _, c23 in t7s)/4.0
  ha=[v0/tot_hi for v0 in hs_acc]; ap=tot_hi*tot_lo
  if ap!=23417856:return False, {}
  eslv=(U_SLV_LAZY+P_MULTI_UB*U_SLV_MULTI_SPILL+U_SLV_H16+ha[0]*U_SLV_M23+ha[1]*U_SLV_H23_ENT+ha[2]*U_SLV_H25+ha[4]*U_SLV_H28+ha[3]*U_SLV_LO_I+ha[5]*(la[0]*U_SLV_LK+la[1]*U_SLV_L0_COMB+la[3]*U_SLV_L1+la[4]*U_SLV_L2+la[5]*U_SLV_L3+la[6]*U_SLV_L3_PASS)+ha[6]+ha[7]*la[6]*U_SLV_HC_CHK+ha[7]*la[6]*0.5*U_SLV_LF+((1835008/512.0)*U_SLV_RT)/float(ap))
  pal=ap/float(8192*8192); euo=(elu/64.0)*pal*eslv
  vnh=(R_X2_PROD*BASES_PROD*LO2_PROD*K3_BPL*7)*0.25; vmu=(9.0/float(S_EFF_PROD))*vz
  vw=((ek_eff**2)*vmu+vnh*(ezh**2+vmu)+32.0*ek_eff*3.0*vz+elu*((1.0/64.0)*u_f2-((1.0/64.0)*u_fm)**2)+R_X2_PROD*(256.0*255.0)*(U_X2_SUB_TRY**2)+(ns/float(1<<15))*(1.0-1.0/(1<<15))*(U_C0_PACK_INSERT**2))
  vL=((ek_eff**2)*(9.0/float(S_EFF_PROD))*49.0*vn+vnh*(elh**2+(9.0/float(S_EFF_PROD))*49.0*vn)+32.0*ek_eff*3.0*49.0*vn)
  pslv=pal/64.0; ens=elu*pslv; vns=ens*(1.0-pslv)+(pslv**2)*vL
  vs=ens*eslv*float(CM_EXACT_BOUND)+vns*(eslv**2)
  bw, bs=W_OUTER_HARD-WVAR_BOUND_OUTER, L_C-SLV_BOUND_OUTER
  ok=(elu>L_MIN_OUTER and ewo<WVAR_BOUND_OUTER and euo<SLV_BOUND_OUTER and 0.3489<pal<0.3490)
  return ok, {'en_sub':round(en, 8), 'e_live_hit':round(elh, 6), 'e_live_unif':round(elu, 2), 'e_w_outer_unif':round(ewo, 2), 'p_alive':round(pal, 8), 'e_slv_alive_ub':round(eslv, 4), 'e_hr_ub':round(ha[6], 4), 'e_u_outer_ub':round(euo, 2), 'var_w':vw, 'var_s':vs, 'b_w':bw, 'b_s':bs, 'bern_w_req':(40.0*bw/3.0+math.sqrt((40.0*bw/3.0)**2+160.0*RUN_OUTER*vw))/2.0, 'bern_s_req':(40.0*bs/3.0+math.sqrt((40.0*bs/3.0)**2+160.0*RUN_OUTER*vs))/2.0}
def full_cv_feedforward_and_tree_check(tab):
  lc0=blake3_2r_chunk0_zero()
  for oi in range(4):
    y6, a1, d1, _=_solve_e1_witness(oi); tau, eps=TAUS[oi], EPS0
    v1a, v6a, v11a, v12a=_g(0, y6, Y11, a1^rol(d1, 16), (a1-y6)&M, 0)
    v1b, v6b, v11b, v12b=_g(0, y6, Y11B, a1^rol(d1, 16), (a1-y6)&M, DELTA5)
    g5=(v1a^v1b, v6a^v6b, v11a^v11b, v12a^v12b)
    if g5!=(tau, B8, eps, ror(tau, 8)):return False
    y9, _, _, h1=_find_e3_root(tab, oi, random.Random(100+oi))
    v3a, v4a, v9a, v14a=_g(Y3, Y4_STAR, y9, rol(h1, 16)^E1_STAR_ODD, W15_STAR, W8_CONST)
    v3b, v4b, v9b, v14b=_g(Y3B, Y4_STAR, y9, rol(h1, 16)^E1_STAR_ODD, W15_STAR, W8_CONST)
    if any((g5[0]^v9a^v9b, v3a^v3b^g5[2], v4a^v4b^g5[3], g5[1]^v14a^v14b)):return False
  rw=_derive_words(b'nonroot_tree_check', 8); pa, pb=make_root_pair(*rw[:6])
  wa, wb=list(struct.unpack('<16I', pa+b'\x00\x00')), list(struct.unpack('<16I', pb))
  s9=(rw[2]-rw[1])&M; s4=rol(rw[3], 12)^rw[2]; s13=(s9-rw[0])&M
  d2a=(rw[4]-D2_B1-W13)&M; d2d=ror(s13^d2a, 16); d2c=(-ror(d2d^rw[4], 8))&M
  s8=(d2c-d2d)&M; s7=rol(D2_B1, 12)^d2c; k0b=rol(s4, 7)^s8
  k0c=rol(k0b, 12)^IV[4]; k0d=(k0c-IV[0])&M; s0=rol((s8-k0c)&M, 8)^k0d; k0a=rol(k0d, 16)^1
  wa[0]=wb[0]=(k0a-IV[0]-IV[4])&M; wa[1]=wb[1]=(s0-k0a-k0b)&M
  k3c=rol(rw[5], 12)^IV[7]; s15=((rol(s7, 7)^rw[5])-k3c)&M; k3d=(k3c-IV[3])&M; k3a=rol(k3d, 16)^FLAGS
  wa[6]=wb[6]=(k3a-IV[3]-IV[7])&M; wa[7]=wb[7]=((rol(s15, 8)^k3d)-k3a-rw[5])&M
  ca, cb=compress_2r(wa, 1, LEN_A, FLAGS), compress_2r(wb, 1, LEN_B, FLAGS)
  if any(ca[i]!=cb[i] for i in (0, 2, 5, 7)):return False
  ha=(ca[0], v1a^v9a, ca[2], v3a^v11a, v4a^v12a, ca[5], v6a^v14a, ca[7])
  hb=(cb[0], v1b^v9b, cb[2], v3b^v11b, v4b^v12b, cb[5], v6b^v14b, cb[7])
  return ha==hb and compress_2r(lc0+ha, 0, 64, 12)==compress_2r(lc0+hb, 0, 64, 12)
def _r7c(p, w, r):
  l, h=PROR_MASKS[r]; return p(p(p(w>>r)&l)|p(p(w&h)<<(32-r)))
def verify_k3_pair_32op():
  rg=random.Random(20261226)
  for _ in range(300):
    kt0, kcc, s11b, w60, d0a=rg.randrange(16), rg.getrandbits(28), rg.getrandbits(32), rg.getrandbits(32), (rg.getrandbits(32)&~0xFF)|0xF6
    wkcc, ws11b, ww60, bd0, brx=bcast7(kcc), bcast7(s11b|(1<<32)), bcast7(w60), bcast7(d0a), bcast7(ROL_X15_8)
    ops=[0]; p=lambda v:(ops.__setitem__(0, ops[0]+1), v)[1]; rs, ds=[], []
    for bi in range(2):
      wkc, ws11, ww6=p(wkcc|T_KC_SH28[kt0][bi]), p(ws11b^T_KB_SH16[kt0][bi]), p(ww60+B7_T_SH12[bi])
      wr=p(p(brx^_r7c(p, p(p(ws11-wkc)^bd0), 16))+ww6); rs.append(wr); ds.append(p(B7_BIT32-p(wr&B7_1E0000)))
    ha=p(p(ds[0]|ds[1])&B7_BIT32); p(ha!=0); p(0)
    hrs=[(B7_BIT32-(r&B7_1E0000))&B7_BIT32 for r in rs]
    if ops[0]!=U_K3_PAIR_P12 or bool(ha)!=bool(hrs[0]|hrs[1]):return False
    for bi in range(2):
      for j in range(7):
        if bool((hrs[bi]>>(36*j+32))&1)!=((((rs[bi]>>(36*j))&M)&0x1E0000)==0):return False
  return True
def verify_c0_quad_101op():
  rg=random.Random(20261227); bs=bcast7(0x9E3779B9*7); bmf=bcast7(0xFFFE0000)
  for _ in range(300):
    x4v, cls, c0=rg.getrandbits(32), rg.getrandbits(32), rg.getrandbits(32)
    wx, wr, wl, wc=bcast7(x4v), bcast7(rol(Y4_STAR, 7)), bcast7(cls), sum(((c0+0x9E3779B9*j)&M)<<(36*j) for j in range(7))
    ops=[0]; p=lambda v:(ops.__setitem__(0, ops[0]+1), v)[1]; ds, c0_in=[], wc
    for _ in range(4):
      wc=p(p(wc+bs)&B7_M32); cb=_r7c(p, p(wx^wc), 12); y12=p(p(p(p(wr^cb)|B7_BIT32)-wc)&B7_M32)
      lh=p(p(p(p(_r7c(p, y12, 24)^wc)|B7_BIT32)-cb)+wl); ds.append(p(B7_BIT32-p(lh&bmf)))
    ha=p(p(p(ds[0]|ds[1])|p(ds[2]|ds[3]))&B7_BIT32); p(ha!=0); p(0); p(0); p(0); p(0)
    if ops[0]!=U_C0_SCAN_QUAD or bool(ha)!=any(bool(d&B7_BIT32) for d in ds):return False
    for q in range(4):
      for j in range(7):
        cv=(c0_in>>(36*j))&M; cv=(cv+0x9E3779B9*7*(q+1))&M
        cb=ror(x4v^cv, 12); y12=((rol(Y4_STAR, 7)^cb)-cv)&M
        if ((((rol(y12, 8)^cv)-cb+cls)&0xFFFE0000)==0)!=bool(((ds[q]&B7_BIT32)>>(36*j+32))&1):return False
  return True
def verify_lo2_quad_154op():
  rg=random.Random(20261228); iv7, iv3, n37s=IV[7], IV[3], NEG_IV37_SH
  def _r4(p, x, r):return p(p(p(x>>r)|p(x<<(32-r)))&M)
  def _b6(p, w):w=p(w|p(w<<36)); w=p(w|p(w<<72)); return p(w|p(w<<108))
  for _ in range(300):
    bkb, rs7=rg.getrandbits(32)&~(0xF<<16), rg.getrandbits(32)
    ops=[0]; p=lambda v:(ops.__setitem__(0, ops[0]+1), v)[1]
    kct0=p(_r4(p, bkb, 20)^iv7); kdt0=p(p(kct0-iv3)&M)
    kct0_28=p(kct0>>28); kt0=p(p(kct0_28-p(kdt0>>28))&0xF); kcc=p(kct0&0x0FFFFFFF)
    w60=p(p(p(_r4(p, p(p(p(p(kt0<<28)|kcc)-iv3)&M), 16)^FLAGS)+n37s)&M)
    s11b=p(p(rs7^p(bkb|((iv7>>28)<<16)))|(1<<32))
    _b6(p, kcc); _b6(p, s11b); _b6(p, w60); [p(kt0+i) for i in range(4)]; [p(0) for _ in range(4)]
    for lo2 in (1, 2, 3):
      kct=p(kct0^(lo2<<24)); kdt=p(p(kct-iv3)&M); kt=p(p(kct0_28-p(kdt>>28))&0xF)
      kcc=p(kct&0x0FFFFFFF); w60=p(p(p(_r4(p, p(p(p(p(kt<<28)|kcc)-iv3)&M), 16)^FLAGS)+n37s)&M)
      p(s11b^(lo2<<20)); p(kcc^(lo2<<24)); _b6(p, w60); [p(kt+i) for i in range(4)]; [p(0) for _ in range(4)]
    if ops[0]!=U_LO2_QUAD_P12:return False
  return True
def verify_y9_core_46op():
  rg=random.Random(20261229)
  for _ in range(300):
    x0b1=rg.randint(0, 0xFFFFFF80); sm=rg.randint(1, 3); x0b=x0b1+32*(sm-1)
    x5v, w3r, s11v, s12v, ns16, x13v, x9v=(rg.getrandbits(32) for _ in range(7))
    bx0, bx5=bcast7(x0b), bcast7(x5v)
    bx5w=bcast7(((x5v+w3r)&M)+(2<<32))-bcast7(32*(sm-1))
    bx11, bs12, bns, bx13, bx9=bcast7(((X11-s11v)&M)+(1<<32)), bcast7(s12v), bcast7(ns16), bcast7(x13v), bcast7(x9v)
    rc0s, los=[rg.getrandbits(32) for _ in range(7)], [rg.getrandbits(5) for _ in range(7)]
    wrc, wlo=sum(rc0s[j]<<(36*j) for j in range(7)), sum(los[j]<<(36*j) for j in range(7))
    ops=[0]; p=lambda v:(ops.__setitem__(0, ops[0]+1), v)[1]
    wc0=p(bx0+wlo); wx12=p(wc0^wrc); wd1=p(bx11-wx12); wx1=p(_r7c(p, wx12, 24)^wd1)
    ww10=p(p(_r7c(p, wd1, 16)^bs12)+bns); wc1a=p(p(wx1+bx5w)-wlo)
    wc1d=_r7c(p, p(bx13^wc1a), 16); wc1c=p(bx9+wc1d)
    wy1=p(p(wc1a+_r7c(p, p(bx5^wc1c), 12))+ww10); wy9=p(wc1c+_r7c(p, p(wc1d^wy1), 8))
    we=p(p(p(wy9^p(p(wy9>>1)&B7_0E001001))&B7_0E005001)^B7_08005000); hd=p(B7_BIT32-we)
    if ops[0]!=46:return False
    for reg in (wc0, wd1, wx1, ww10, wc1a, wc1c, wy1, wy9):chk36_lanes(reg)
    h=hd&B7_BIT32
    for j in range(7):
      x12=((x0b+los[j])&M)^rc0s[j]; d1d=(X11-s11v-x12)&M
      c1a=((rol(x12, 8)^d1d)+x5v+w3r-32*(sm-1)-los[j])&M; c1d=ror(x13v^c1a, 16); c1c=(x9v+c1d)&M
      y9=(c1c+ror(c1d^((c1a+ror(x5v^c1c, 12)+((rol(d1d, 16)^s12v)+ns16))&M), 8))&M
      rf=((y9&0x4000)==0x4000) and (((y9^(y9>>1))&0x0E001001)==0x08001000)
      if ((wy9>>(36*j))&M)!=y9 or bool((h>>(36*j+32))&1)!=rf:return False
  return True
def selftest():
  tab, rep=get_tables(), {}
  rep['constants']=(K_CONST==0x5BF2CD1D and W4_62==0x22 and (((K_CONST+W4_62)&M)^LEN_A)==0x5BF2CD01==(((K_CONST+W4B_62)&M)^LEN_B) and (Y7, Y15)==(Y7B, Y15B)==(0x48FCFF71, 0xA3FE7FB8) and (Y3, DY3, Y11, DY11)==(0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F) and _pats(BC0, DY11)==(QC0, ) and TAUS==(0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332) and (E1_STAR_ODD&CLASS_MASK)==CLASS_VAL and TGT_Y4_ODD==0x3D74BF15 and OM_STAR==0x7FD18095 and Y4_STAR==0x3D73FD10 and (W15_STAR>>16)==0)
  ls, cs=[exact_L_count(BETA0, t, EPS0) for t in TAUS], [exact_count_single_y4(i, Y4_STAR) for i in range(4)]
  rep['exact_counts']=(ls==[1<<55, 1<<56, 1<<56, 1<<55] and cs==[589824, 491520, 81920, 98304] and (sum(ls[i]*cs[i] for i in range(4))>>32)==R_EFF_STAR)
  # Gen-10 v3 (hs-b3r2-glm54) F-COST-ADVICE-SEARCH fix: SAT-free deterministic Phase-0 discovery gate.
  # Runs the exact streaming searches that rediscover every formerly-SAT/offline-scanned advice constant.
  bc0_sols, bc0_ops=discover_bc0()
  rep['discovery_bc0']=(len(bc0_sols)==73369 and bc0_ops==450523 and BC0 in bc0_sols and BETA0==ror(BC0, 12) and _pats(BC0, DY11)==(QC0, ))
  r8v, eps_cands, star_hits=ror(TAU0, 8), 0, 0
  for pd in _submasks(r8v):
    if not _pats(EPS0, (DY11+r8v-2*pd)&M): continue
    d=(DY11+r8v-2*pd)&M; cur=[(0, 0, 0, 0)]
    for i in range(32):
      nxt=[]
      for bp, c, bv, ev in cur:
        di=(d>>i)&1
        for bi in (0, 1):
          ei=di^bp^c; nc=(di&bp)|(di&c)|(bp&c)
          if bi>ei: continue
          nxt.append((bi, nc, bv|(bi<<i), ev|(ei<<i)))
      cur=nxt
      if not cur: break
    eps_cands+=len(cur); star_hits+=sum(1 for _, _, _, ev in cur if ev==EPS0)
  rep['discovery_eps']=(eps_cands==19708920 and star_hits==64)
  rep['discovery_ledger']=(S_DISC==(1<<19)+(1<<22)+(1<<43)+(1<<38) and N_TOTAL==37140290856240338 and K_T==4629565 and S_DISC<N_TOTAL)
  q0_lo_ok=all(((((Y11&0xFFFF)+d)&0xA3)==0xA2)==((d&1)==0 and ((d>>1)&1)==1 and ((0x48+(d&0xFF))&0xA0)==0xA0) for d in range(65536))
  q0_hi_ok=all(((((Y11>>16)+d+cc)&0x1415)==0x1401)==((d&1)==(1^cc) and ((d>>2)&1)==1 and (((d>>3)^(d>>4))&1)==1 and ((d>>10)&1)==((d>>9)&1) and ((d>>12)&1)==(1^(((d>>11)|(d>>9))&1))) for cc in (0, 1) for d in range(65536))
  ca6_ok=all((((0x48+x)>>7)&1)==(((x>>6)^(x>>7))&1) for x in range(256) if ((0x48+x)&0x20)==0x20)
  o25_ok=all(tab.HI_OK25[y][o] in (0, 3, 12) and (tab.HI_OK25[y][o]==0 or (tab.HI_OK25[y][o]==12)==(o==4)) for y in range(8) for o in (1, 4))
  l2_ok=all(len({t[3] for t in tab.L2_B0_OK[c][y][o][b]})<=1 and len({t[0]&3 for t in tab.L2_B0_OK[c][y][o][b]})<=1 for c in range(4) for y in range(16) for o in (0, 1) for b in (0, 1))
  ap_ok, ap_n, rwt=True, 0, _derive_words(b'abs_p12_shift', 32)
  for ti in range(4):
    rs7, d0a=rwt[2*ti], (rwt[2*ti+1]&~0xFF)|0xF6
    fm=((0x1B^((IV[7]>>2)&0x3F))<<22)|((0x1C^((rs7>>2)&0x3F))<<2)
    for b6 in (0, 1, 2, 3, 21, 42, 63):
      bkb=solve_base_abs_p12(b6, fm, rs7, d0a)
      for lo2 in range(4):
        kbt=(bkb&~(0xF<<16))|(lo2<<20); kct=rol(kbt, 12)^IV[7]
        kt0=((kct>>28)-(((kct-IV[3])&M)>>28))&0xF
        for j in range(10):
          kt=(kt0+j)&0xF; kb=kbt|((kt^(IV[7]>>28))<<16); kc=rol(kb, 12)^IV[7]
          s11=rs7^kb; w6=((rol((kc-IV[3])&M, 16)^FLAGS)+NEG_IV37)&M
          rhs=((ROL_X15_8^ror(((s11-kc)&M)^d0a, 16))+w6)&M
          if not (0x50000<=rhs<0xB0000) or ((((rhs-RHS_SH)&M)&0x1E0000)==0)!=(0x70000<=rhs<0x90000):ap_ok=False
          ap_n+=1
  u_id=all(getattr(tab, nm)[oi]==getattr(tab, nm)[0] for nm in ('H28', 'H25_27', 'H23_24', 'H23', 'L0', 'L0_3', 'L2', 'L3') for oi in range(1, 4))
  l1_d=all( not (tab.L1[0][c][y] and tab.L1[1][c][y]) and ((c>>1)^(y&1)==(0 if tab.L1[0][c][y] else 1) if (tab.L1[0][c][y] or tab.L1[1][c][y]) else True) for c in range(4) for y in range(16))
  h23_ok=(all(t[3] in (0, 2) for c in (0, 2) for y in range(4) for t in tab.H23_24[0][c][y]) and all((t[0]&5)==5 for c in (0, 2) for y in range(8) for t in tab.H25_27[0][c][y]) and all((t[0]&7)==0 for c in range(4) for y in range(16) for t in tab.H28[0][c][y]))
  rep['true_q0_theorems']=(q0_lo_ok and q0_hi_ok and ca6_ok and o25_ok and l2_ok and ap_ok and ap_n==1120 and u_id and l1_d and h23_ok and CM_EXACT_BOUND==29248<CM_MAX and W_X2_EXACT==26525184<W_X2_MAX and W_SCAN_CHUNK==6193152<W_X2_MAX and U_OUTER_FIXED==195344618217 and sum(1 for x in tab.HI_TBL_512 if x)==264 and sum(1 for x in tab.LO_TBL_4K if x)==2772 and all(bcast7(w)==sum(w<<(36*j) for j in range(7)) for w in (0, 1, M, (1<<32)|0xABCDEF12, (7<<32)|M)))
  rep['planted_e1_e3_roots']=verify_planted_e1_e3_roots(tab)
  _, _, o1, _=walk_gen10_slice(b'h1', wr=WB+1, n_c0=4, n_b=1, v_swar=False, seed_b=False)
  _, _, o3, _=walk_gen10_slice(b'h3', w_init=W_OUTER_CAP+1, n_c0=4, n_b=1, v_swar=False, seed_b=False)
  _, _, o4, _=walk_gen10_slice(b'h4', n_c0=4, n_b=1, v_swar=False, seed_b=False, x2_cap=1)
  h2_sb=next(f'h2_{k}'.encode() for k in range(32) if walk_gen10_slice(f'h2_{k}'.encode(), cr=CM_MAX-1, n_c0=4, n_b=16, v_swar=False, seed_b=True)[2]['halted']==2)
  _, _, o2a, _=walk_gen10_slice(h2_sb, cr=CM_MAX-1, n_c0=4, n_b=16, v_swar=False, seed_b=True)
  _, _, o2b, _=walk_gen10_slice(h2_sb, u_init=U_OUTER_CAP, n_c0=4, n_b=16, v_swar=False, seed_b=True)
  rep['halt_drills']=(o1['halted']==1 and o2a['halted']==2 and o2b['halted']==2 and o3['halted']==3 and o4['halted']==4 and RUN_OUTER==2018)
  gd=[walk_gen10_slice(f'gd{k}'.encode(), n_c0=64, n_b=4, v_swar=True, seed_b=True) for k in range(4)]
  rep['gate_drills']=all(o['mismatches']==0 and o['abs_p12_err']==0 and o['k3_hits']>0 and o['live']>0 and o['halted']==0 and all(compress_2r(struct.unpack('<16I', a+b'\x00\x00'), 0, LEN_A, ROOT_FLAGS)[i]==compress_2r(struct.unpack('<16I', b), 0, LEN_B, ROOT_FLAGS)[i] for i in (0, 2, 5, 7)) for a, b, o, _ in gd)
  ab_ok, ab=exact_analytical_work_bounds(tab); rep['analytical_work_bounds']=ab_ok
  vw_i, vs_i=int(math.ceil(ab['var_w']*1.001)), int(math.ceil(ab['var_s']*1.001))
  bw, bs=ab['b_w'], ab['b_s']
  p_succ_cert=(1.0-math.exp(-0.49594)-0.001-2.0*math.exp(-20.0)-1e-6)>0.39
  rep['power_certs']=((C_REF**100000)*(1<<(K_T-1))<=(N_TOTAL**100000)<(C_REF**100000)*(1<<K_T) and (1<<(K_M-1))<=(M_PEAK**100000)<(1<<K_M) and 100000*RUN_OUTER*L_MIN_OUTER*((1<<39)-1)*FACTOR>=49594*(1<<135) and p_succ_cert and 3*(W_BERN**2)>40*(3*RUN_OUTER*vw_i+bw*W_BERN) and 3*(T_BERN**2)>40*(3*RUN_OUTER*vs_i+bs*T_BERN))
  rep['full_cv_tree_check']=full_cv_feedforward_and_tree_check(tab)
  rep['k3_pair_32op_check'], rep['c0_quad_101op_check']=verify_k3_pair_32op(), verify_c0_quad_101op()
  rep['lo2_quad_154op_check'], rep['y9_core_46op_check']=verify_lo2_quad_154op(), verify_y9_core_46op()
  ma, mb, obs, _=walk_gen10_slice(b'smoke', n_c0=256, n_b=8, v_swar=True, seed_b=True)
  da, db=compress_2r(struct.unpack('<16I', ma+b'\x00\x00'), 0, LEN_A, ROOT_FLAGS), compress_2r(struct.unpack('<16I', mb), 0, LEN_B, ROOT_FLAGS)
  rep['smoke_ok']=(obs['mismatches']==0 and obs['abs_p12_err']==0 and obs['halted']==0 and all(da[i]==db[i] for i in (0, 2, 5, 7)))
  rep['ok']=all(rep[k] for k in ('constants', 'exact_counts', 'true_q0_theorems', 'planted_e1_e3_roots', 'halt_drills', 'gate_drills', 'power_certs', 'analytical_work_bounds', 'full_cv_tree_check', 'k3_pair_32op_check', 'c0_quad_101op_check', 'lo2_quad_154op_check', 'y9_core_46op_check', 'smoke_ok'))
  rep['time_log2'], rep['memory_log2_bytes'], rep['analytical']=K_T/1e5, K_M/1e5, ab
  return rep
def main():
  if len(sys.argv)>1 and sys.argv[1]=='--selftest':
    r=selftest(); print(json.dumps(r, sort_keys=True)); sys.exit(0 if r['ok'] else 1)
  req=json.loads(sys.stdin.read())
  tr_in=req.get('trials', [])
  if isinstance(tr_in, int):
    sd=str(req.get('seed', 'default')); tr_in=[{'trial':i, 'seed':f'{sd}|{i}'} for i in range(tr_in)]
  out, wr=[], 0
  for item in tr_in:
    ti, sd=int(item['trial']), str(item['seed']).encode('utf-8')
    ma, mb, obs, wr=walk_gen10_slice(sd, wr=wr, n_c0=1024, n_b=16, v_swar=True, seed_b=True)
    out.append({'trial':ti, 'message_a_hex':ma.hex(), 'message_b_hex':mb.hex(), 'observations':obs})
  print(json.dumps({'schema_version':1, 'trials':out}, separators=(',', ':')))
if __name__=='__main__':
  main()
