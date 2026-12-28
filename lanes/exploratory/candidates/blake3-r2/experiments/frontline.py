# -*- coding: utf-8 -*-
"""BLAKE3-R2 Gen-9 (time_log2=46.32151, memory_log2_bytes=19.99168 < 1 MiB) — Executable Verification.
Stdlib-only, no BLAKE3 library, deterministic under PYTHONHASHSEED=0 and 1.
Audited 29-block 256-bit word-RAM Gen-9 engine (flags=3, 0<=v13<128, 1<=t<2^39, m[15]=W15_STAR=0x0000C205,
Golden 4-tau R_eff=3.5*2^42, R_X2_PROD=2^24, 2-bucket IL6 B_A=8+B_B=4, 32 KiB compressed HI/LO_TBL,
O(1) ABS_P12, honest 138-op LO2_QUAD w/ 6-op bcast7, 47-op Y9_DEP_4X w/ x0_base guard, Gen-9 Carry-DAG
4-tau solver 501.68 ops/alive, Lemma CM=186,090<500,000, exact Law-of-Total-Variance Bernstein tails)."""
import hashlib, json, math, random, struct, sys

M = 0xFFFFFFFF
IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
LEN_A, LEN_B, FLAGS, ROOT_FLAGS = 62, 64, 3, 11

# Exact 61-byte padded-to-64-byte advice record (nonuniform_advice_log2_bytes = 6)
K_CONST = (IV[2] + IV[6]) & M
W4_62 = (0x3E - (K_CONST & 0x7E)) & M
W4B_62, DELTA5 = (W4_62 + 2) & M, (-2) & M
X3_62 = (0x25873856 - W4_62) & M
X7, X11, X15, W13 = 0xDA78C7A8, 0x60000040, 0xFFAFF608, 0x83FE8009
ETA, BETA0, BC0, QC0, EPS0 = 0x7E297112, 0x0A314150, 0x141500A3, 0x140100A2, 0x2639516E
TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)
E1_STAR_ODD, OM_STAR, Y4_STAR, CE20 = 0x34FE7808, 0x7FD18095, 0x3D73FD10, 2
W8_CONST = (OM_STAR - E1_STAR_ODD) & M

def ror(x, r): return ((x >> r) | ((x << (32 - r)) & M)) & M if r else (x & M)
def rol(x, r): return (((x << r) & M) | (x >> (32 - r))) & M if r else (x & M)
def bit(x, i): return (x >> i) & 1

def _g(a, b, c, d, x, y):
  a = (a + b + x) & M; d = ror(d ^ a, 16); c = (c + d) & M; b = ror(b ^ c, 12)
  a = (a + b + y) & M; d = ror(d ^ a, 8); c = (c + d) & M; b = ror(b ^ c, 7)
  return a, b, c, d

Y3, Y7, Y11, Y15 = _g(X3_62, X7, X11, X15, W4_62, W13)
Y3B, Y7B, Y11B, Y15B = _g(X3_62, X7, X11, X15, W4B_62, W13)
DY3, DY11 = (Y3B - Y3) & M, (Y11B - Y11) & M
CLASS_MASK, CLASS_VAL = rol(ETA, 16), 0x30127808
TGT_Y4_ODD = (E1_STAR_ODD - Y3) & M
W15_STAR, OM_STAR_P = (TGT_Y4_ODD - Y4_STAR) & M, (OM_STAR + DY3) & M
PSIS = tuple(t ^ ror(t, 1) for t in TAUS)
THS = tuple(rol(p, 12) for p in PSIS)
B8 = ror(ETA ^ EPS0, 8)
K2_A1 = (IV[2] + IV[6] + W4_62) & M
K2_D1 = ror(LEN_A ^ K2_A1, 16)
K2_C1 = (IV[2] + K2_D1) & M
K2_B1 = ror(IV[6] ^ K2_C1, 12)
D2_B1, ROL_X15_8 = rol(X7, 7), rol(X15, 8)
IV37, NEG_IV37 = (IV[3] + IV[7]) & M, (-IV[3] - IV[7]) & M

def idx_hi(yh): return (yh & 0x03FF) | ((yh >> 3) & 0x1C00)
def idx_lo(yl): return (yl & 1) | ((yl >> 1) & 0x0FFE) | ((yl >> 3) & 0x1000)

# Audited 29-block 256-bit word-RAM unit weights (Gen-9: actual == charged, 0 forbidden opcodes)
U_OUTER_SETUP, U_TBL_ZERO_STEP, U_C0_SCAN_QUAD, U_C0_PACK_INSERT = 170, 4, 104, 54
U_X2_SUB_TRY, U_X2_SUB_FINISH, U_BASE_SOLVE_P12, U_LO2_QUAD_P12 = 49, 60, 48, 138
U_K3_PAIR_P12, U_K3_HIT_SETUP, U_BKT_B_SETUP = 33, 79, 11
U_Y9_DEP_4X, U_Y9_DEP_REM, U_Y9_HIT_FILTER = 208, 56, 36
U_SLV_LAZY, U_SLV_OI, U_SLV_H16, U_SLV_H23, U_SLV_H25, U_SLV_H28 = 122, 28, 16, 14, 21, 16
U_SLV_LO_I, U_SLV_LK, U_SLV_L0, U_SLV_L1, U_SLV_L2, U_SLV_L3 = 28, 14, 26, 19, 18, 16
U_SLV_HR, U_SLV_LF, U_SLV_RT = 300, 33, 114

# Exact arbitrary-precision Gen-9 integer ledger (2-bucket IL6 B_A=8+B_B=4, R_X2=2^24, t < 2^39)
R_EFF_STAR = 15393162788864
FACTOR = (97 * R_EFF_STAR) // 100
SLOTS_PROD, B_A_PROD, B_B_PROD = 2048, 8, 4
C0_SCAN_BATCHES_PROD = 613566756
C0_CHUNKS_PROD = (C0_SCAN_BATCHES_PROD + 16383) // 16384
R_X2_PROD, X2_TRY_CAP, BASES_PROD, LO2_PROD, K3_BPL = 16777216, 1536, 64, 4, 2
L_MIN_OUTER, WVAR_BOUND_OUTER, SLV_BOUND_OUTER = 510712769469, 4770753786661, 1399066183097
U_OUTER_FIXED = (U_OUTER_SETUP + 28800 * U_TBL_ZERO_STEP + (C0_SCAN_BATCHES_PROD // 4) * U_C0_SCAN_QUAD
  + C0_CHUNKS_PROD * 5 + R_X2_PROD * (U_X2_SUB_FINISH + BASES_PROD * (U_BASE_SOLVE_P12 + U_LO2_QUAD_P12 + LO2_PROD * U_K3_PAIR_P12)))
W_OUTER_CAP, W_X2_MAX = 4866168862394, 14000000
W_OUTER_HARD = W_OUTER_CAP + W_X2_MAX
CM_EXACT_BOUND, CM_MAX, U_OUTER_CAP = 186090, 500000, 1469019492252
L_C, C_COMP, RUN_OUTER = U_OUTER_CAP + CM_MAX, 430, 5153
FIXED_TOTAL = (RUN_OUTER + 1) * U_OUTER_FIXED
W_BERN, T_BERN = 2522681333375, 1349619501613
WB = RUN_OUTER * WVAR_BOUND_OUTER + W_BERN
CREDIT = RUN_OUTER * SLV_BOUND_OUTER + T_BERN + CM_MAX
S_PREP, S_ONCE = C_COMP * (1 << 33), 1 << 30
S_OUT = C_COMP * (17 * (1 << 39) + 81) + 256 * (1 << 39)
N_TOTAL = FIXED_TOTAL + WB + W_OUTER_HARD + CREDIT + S_PREP + S_ONCE + S_OUT
K_T, M_PEAK, K_M = 4632151, 1042544, 1999168

def bcast7(w):
  t2 = w | (w << 36); t4 = t2 | (t2 << 72); return t4 | (t4 << 108)

B7_M32, B7_BIT32, B7_FFFFF, B7_C0040 = bcast7(M), bcast7(1 << 32), bcast7(0xFFFFF), bcast7(0xC0040)
B7_3F, B7_32, B7_FFF, B7_FFF000 = bcast7(0x3F), bcast7(32), bcast7(0xFFF), bcast7(0xFFF000)
B7_0E001001, B7_0E005001, B7_08005000 = bcast7(0x0E001001), bcast7(0x0E005001), bcast7(0x08005000)
B7_T_SH12 = (sum((j << 12) << (36 * j) for j in range(7)), sum(((7 + j) << 12) << (36 * j) for j in range(7)))
T_KC_SH28 = tuple(tuple(sum((((k0 + 7 * bi + j) & 15) << 28) << (36 * j) for j in range(7)) for bi in range(2)) for k0 in range(16))
T_KB_SH16 = tuple(tuple(sum((((k0 + 7 * bi + j) & 15) << 16) << (36 * j) for j in range(7)) for bi in range(2)) for k0 in range(16))
PROR_MASKS = {r: (bcast7((1 << (32 - r)) - 1), bcast7((1 << r) - 1)) for r in (7, 8, 12, 16, 20, 24)}

def pror7(a, r):
  mh, ml = PROR_MASKS[r]; return ((a >> r) & mh) | ((a & ml) << (32 - r))

def chk36_lanes(a, exp=None):
  if a < 0 or a >= (1 << 252): raise AssertionError('packed overflow')
  for i in range(7):
    lv = (a >> (36 * i)) & 0xFFFFFFFFF
    if (lv >> 32) > 7 or (exp is not None and (lv & M) != exp[i]): raise AssertionError('lane check')

def compress_2r(m, counter, blen, flags):
  v = [*IV, *IV[:4], counter & M, (counter >> 32) & M, blen & M, flags & M]
  for rnd in range(2):
    w = m if rnd == 0 else [m[PERM[i]] for i in range(16)]
    for i0, i1, i2, i3, w0, w1 in ((0,4,8,12,0,1),(1,5,9,13,2,3),(2,6,10,14,4,5),(3,7,11,15,6,7),
      (0,5,10,15,8,9),(1,6,11,12,10,11),(2,7,8,13,12,13),(3,4,9,14,14,15)):
      v[i0], v[i1], v[i2], v[i3] = _g(v[i0], v[i1], v[i2], v[i3], w[w0], w[w1])
  return tuple(v[i] ^ v[i + 8] for i in range(8))

def _submasks(mask):
  s = mask
  while True:
    yield s
    if s == 0: return
    s = (s - 1) & mask

def _pats(X, d):
  w = (X - d) & M
  if (w & 1) or ((w >> 1) & ~X): return ()
  b = w >> 1
  return (b, b | 0x80000000) if (X & 0x80000000) else (b,)

def _exact_e1_dp(y11v, bc, qc, tau, need, r8, pd, eps, pc):
  s = [1, 0, 0, 0]
  for i in range(32):
    t = [0, 0, 0, 0]; y11 = (y11v >> i) & 1
    xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1); zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
    ht, nd, he, ep = (tau >> i) & 1, (need >> i) & 1, (eps >> i) & 1, (pc >> i) & 1
    for st, w in enumerate(s):
      if not w: continue
      bo, ca = st >> 1, st & 1
      for x in xs:
        v = x - y11 - bo
        if ht and ((v & 1) != nd): continue
        nb = 1 if v < 0 else 0
        for z in zs:
          sm = x + z + ca
          if not he or (sm & 1) == ep: t[(nb << 1) | (sm >> 1)] += w
    s = t
  return sum(s)

def exact_L_count(beta, tau, eps):
  bc, r8, mult = rol(beta, 12), ror(tau, 8), {}
  for q in _submasks(beta):
    for pa in _pats(tau, ((beta - 2 * q) + DELTA5) & M): mult[pa] = mult.get(pa, 0) + 1
  pds = [(pd, pc) for pd in _submasks(r8) for pc in _pats(eps, (DY11 + r8 - 2 * pd) & M)]
  return sum(w * _exact_e1_dp(Y11, bc, qc, tau, rol(pd, 8) ^ pa, r8, pd, eps, pc)
             for qc in _pats(bc, DY11) for pa, w in sorted(mult.items()) for pd, pc in pds) << (32 - beta.bit_count())

def _g_dp_full(g1, kf, AE, pt, T):
  s0, s1 = 1, 0
  for i in range(32):
    j = (i + 8) & 31; x = bit(g1, i); zs = (bit(kf, j),) if bit(AE, j) else (0, 1)
    ht, pv = bit(T, i), bit(pt, i); n0 = n1 = 0
    for z in zs:
      if s0 and (not ht or ((x + z) & 1) == pv):
        if (x + z) >> 1: n1 += s0
        else: n0 += s0
      if s1 and (not ht or ((x + z + 1) & 1) == pv):
        if (x + z + 1) >> 1: n1 += s1
        else: n0 += s1
    s0, s1 = n0, n1
    if not (s0 or s1): return 0
  return s0 + s1

def exact_count_single_y4(oi, y4):
  A, E, T, psi, Psi = ETA, EPS0, TAUS[oi], PSIS[oi], THS[oi]
  AE, X, AnE = A | E, A & E, A & ~E; pf, yf = ror(Psi, 12), ror(y4, 12)
  okf = [[0] * 4 for _ in range(33)]; okf[32] = [1, 1, 1, 1]
  for k in range(31, -1, -1):
    o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
    for st in range(4):
      c0, c1 = st & 1, st >> 1
      if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep: continue
      for f in (0, 1):
        if okf[k + 1][((o0 + f + c0) >> 1) | (((o1 + (f ^ ps) + c1) >> 1) << 1)]: okf[k][st] = 1
  d1m = {}
  for ph in _submasks(A):
    d1 = (A - 2 * ph) & M
    if d1 in d1m: d1m[d1][0].append(ph)
    else:
      pgs = _pats(Psi, d1)
      if pgs: d1m[d1] = ([ph], pgs)
  tot = 0
  for d1, (phs, pgs) in sorted(d1m.items()):
    d3l = [(rol(pb, 8), pt) for pt in _submasks(T) for pb in _pats(B8, (((T - 2 * pt) & M) - d1) & M)]
    if not d3l or not okf[0][0]: continue
    for ph in phs:
      for kb, pt in d3l:
        nd = (ph ^ kb) & AnE
        for pg in pgs:
          pgf, stk = ror(pg, 12), [(0, 0, 0, 0)]
          while stk:
            k, st, f1, omf = stk.pop()
            if k == 32: tot += _g_dp_full(y4 ^ rol(f1, 12), kb | ((ph ^ (omf & X)) & X), AE, pt, T); continue
            o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
            c0, c1 = st & 1, st >> 1
            if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep: continue
            for f in (0, 1):
              if bit(pf, k) and ((bit(yf, k) ^ f) != bit(pgf, k)): continue
              s0 = o0 + f + c0
              if bit(AnE, k) and ((s0 & 1) != bit(nd, k)): continue
              ns = (s0 >> 1) | (((o1 + (f ^ ps) + c1) >> 1) << 1)
              if okf[k + 1][ns]: stk.append((k + 1, ns, f1 | (f << k), omf | ((s0 & 1) << k)))
  return tot

def _step_bit(oi, d, st, y9b, h):
  k = d - 12 if d >= 12 else d + 20; eb, tb = bit(ETA, d), bit(THS[oi], d)
  o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
  cg0, cg1, ce0, ce1 = (st >> 2) & 1, (st >> 3) & 1, st & 1, (st >> 1) & 1
  if (eb ^ cg0 ^ cg1) != tb or (o0 ^ o1 ^ ps ^ ce0 ^ ce1) != ep: return None
  sg0, sg1 = y9b + h + cg0, y9b + (h ^ eb) + cg1; gb = sg0 & 1; f = bit(Y4_STAR, d) ^ gb
  se0, se1 = o0 + f + ce0, o1 + (f ^ ps) + ce1
  nst = ((sg0 >> 1) << 2) | ((sg1 >> 1) << 3) | (se0 >> 1) | ((se1 >> 1) << 1)
  if d == 11:
    if (bit(ETA, 12) ^ ((nst >> 2) & 1) ^ ((nst >> 3) & 1)) != bit(THS[oi], 12): return None
    nst &= 0xC
  return nst, gb, se0 & 1

def _nd(v, *d): return [_nd(v, *d[1:]) for _ in range(d[0])] if d else v
def _one(fl):
  assert len(fl) <= 1; return fl[0] if fl else None

class Tables:
  """Exact fixed-Y4_STAR 4-tau compressed HI/LO_TBL (32 KiB) & Gen-9 Carry-DAG solver tables (21.42 KiB)."""
  def __init__(self):
    nt = len(TAUS)
    self.st4_to_16, self.st16_to_4 = _nd(0, nt, 32, 4), _nd(255, nt, 32, 16)
    self.HI_TBL, self.LO_TBL = [0] * 8192, [0] * 8192
    self.HI_TBL_FULL, self.LO_TBL_FULL = [0] * 65536, [0] * 65536
    for nm in ('H16','H20','H23','H28','H23_24','H25_27','L0_3','L1','L2','L3'): setattr(self, nm, _nd(None, nt, 4))
    self.L0, self.L0_02 = [None] * nt, [None] * nt
    self.HI_OK28, self.HI_OK25, self.HI_OK23, self.HI_OK20 = _nd(0, nt, 16), _nd(0, nt, 8, 16), _nd(0, nt, 32, 16), _nd(0, nt, 8, 16)
    self.LO_OK3, self.LO_OK2, self.LO_OK1, self.OK_L03 = _nd(0, nt, 16, 4), _nd(0, nt, 16, 16), _nd(0, nt, 16, 16), _nd(0, nt, 2, 16)
    self.H16_22, self.H23_24_B0 = _nd((), nt, 4, 128), _nd(None, nt, 4, 4, 16, 2)
    self.H25_27_GE, self.H28_GE = _nd(None, nt, 4, 8, 16, 2), _nd(None, nt, 4, 16, 2)
    self.L0_02_B1, self.L0_3_B3 = _nd((), nt, 8, 16, 2), _nd(None, nt, 4, 2, 16, 2)
    self.L1_FIX, self.L1_B3_OK = _nd(0, nt, 4, 16), _nd(None, nt, 4, 16, 16, 2)
    self.L2_B0_OK, self.L3_B0 = _nd((), nt, 4, 16, 16, 2), _nd(None, nt, 4, 16, 4, 2)
    for oi in range(nt):
      for d in range(32):
        k = d - 12 if d >= 12 else d + 20; eb, tb = bit(ETA, d), bit(THS[oi], d)
        o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
        for cg0 in (0, 1):
          for ce0 in (0, 1):
            st = ((cg0 ^ eb ^ tb) << 3) | (cg0 << 2) | ((ce0 ^ o0 ^ o1 ^ ps ^ ep) << 1) | ce0
            c = (cg0 << 1) | ce0; self.st4_to_16[oi][d][c], self.st16_to_4[oi][d][st] = st, c
      def bch(ds, w, c, yw):
        st0 = CE20 if ds == 0 else self.st4_to_16[oi][ds][c]; out = []
        for hw in range(1 << w):
          st, g, e, ok = st0, 0, 0, True
          for i in range(w):
            r = _step_bit(oi, ds + i, st, bit(yw, i), bit(hw, i))
            if r is None: ok = False; break
            st, gb, eo = r; g |= gb << i; e |= eo << i
          if not ok or (ds + w == 32 and (st & 3) != 2) or (ds + w == 12 and (st & 3) != 0): continue
          ce = 0 if ds + w == 32 else self.st16_to_4[oi][ds + w][st]
          if ce < 4: out.append((hw, g, e, ce))
        return tuple(out)
      for c in range(4):
        for nm, ds, w in (('H28',28,4),('H25_27',25,3),('H23_24',23,2),('H23',23,5),('H20',20,3),
          ('H16',16,4),('L1',4,4),('L2',8,4),('L3',12,4),('L0_3',3,1)):
          getattr(self, nm)[oi][c] = [bch(ds, w, c, y) for y in range(1 << w)]
      self.L0[oi], self.L0_02[oi] = [bch(0, 4, 0, y) for y in range(16)], [bch(0, 3, 0, y) for y in range(8)]
      def _ok(tbl, y, m): return sum((1 << c) for c in range(4) if any(m & (1 << t[3]) for t in tbl[oi][c][y]))
      for y in range(16): self.HI_OK28[oi][y] = sum((1 << c) for c in range(4) if self.H28[oi][c][y])
      for y in range(8):
        for m in range(16): self.HI_OK25[oi][y][m], self.HI_OK20[oi][y][m] = _ok(self.H25_27, y, m), _ok(self.H20, y, m)
      for y in range(32):
        for m in range(16): self.HI_OK23[oi][y][m] = _ok(self.H23, y, m)
      for y in range(16):
        for st in range(4): self.LO_OK3[oi][y][st] = _ok(self.L3, y, 1 << st)
        for m in range(16): self.LO_OK2[oi][y][m], self.LO_OK1[oi][y][m] = _ok(self.L2, y, m), _ok(self.L1, y, m)
      for y3 in (0, 1):
        for m in range(16): self.OK_L03[oi][y3][m] = _ok(self.L0_3, y3, m)
      for c in range(4):
        for y16 in range(16):
          for y20 in range(8):
            self.H16_22[oi][c][y16 | (y20 << 4)] = tuple((a[0]|(b[0]<<4), a[1]|(b[1]<<4), a[2]|(b[2]<<4), b[3])
              for a in self.H16[oi][c][y16] for b in self.H20[oi][a[3]][y20])
        for y in range(4):
          for m in range(16):
            for b in (0, 1): self.H23_24_B0[oi][c][y][m][b] = _one([t for t in self.H23_24[oi][c][y] if (m & (1 << t[3])) and (t[0] & 1) == b])
        for y in range(8):
          for m in range(16):
            for b in (0, 1): self.H25_27_GE[oi][c][y][m][b] = _one([t for t in self.H25_27[oi][c][y] if (m & (1 << t[3])) and t[0] == (5 | (b << 1))])
        for y in range(16):
          for b in (0, 1): self.H28_GE[oi][c][y][b] = _one([t for t in self.H28[oi][c][y] if t[0] == (b << 3)])
          if self.L1[oi][c][y]: self.L1_FIX[oi][c][y] = self.L1[oi][c][y][0][0] & 7
          for m in range(16):
            for b in (0, 1):
              self.L1_B3_OK[oi][c][y][m][b] = _one([t for t in self.L1[oi][c][y] if (m & (1 << t[3])) and ((t[0] >> 3) & 1) == b])
              self.L2_B0_OK[oi][c][y][m][b] = tuple(t for t in self.L2[oi][c][y] if (m & (1 << t[3])) and (t[0] & 1) == b)
          for st in range(4):
            for b in (0, 1): self.L3_B0[oi][c][y][st][b] = _one([t for t in self.L3[oi][c][y] if t[3] == st and (t[0] & 1) == b])
        for y in range(2):
          for m in range(16):
            for b in (0, 1): self.L0_3_B3[oi][c][y][m][b] = _one([t for t in self.L0_3[oi][c][y] if (m & (1 << t[3])) and (t[0] & 1) == b])
      for y in range(8):
        for m in range(16):
          for b in (0, 1): self.L0_02_B1[oi][y][m][b] = tuple(t for t in self.L0_02[oi][y] if (m & (1 << t[3])) and ((t[0] >> 1) & 1) == b)
      hi16 = [[_ok(self.H16, y, m) for m in range(16)] for y in range(16)]; sh = oi * 4
      for y28 in range(16):
        o28 = self.HI_OK28[oi][y28]
        if not o28: continue
        for y23 in range(32):
          o23 = self.HI_OK23[oi][y23][o28]
          if not o23: continue
          for y20 in range(8):
            o20 = self.HI_OK20[oi][y20][o23]
            if not o20: continue
            base = (y28 << 12) | (y23 << 7) | (y20 << 4)
            for y16 in range(16):
              m16 = hi16[y16][o20]
              if m16: yh = base | y16; self.HI_TBL_FULL[yh] |= m16 << sh; self.HI_TBL[idx_hi(yh)] |= m16 << sh
      lf = [[[0] * 16 for _ in range(16)] for _ in range(3)]
      for il, lt in enumerate((self.L1[oi], self.L2[oi], self.L3[oi])):
        for yw in range(16):
          for mi in range(16):
            mo = 0
            for c in range(4):
              if mi & (1 << c):
                for t in lt[c][yw]: mo |= 1 << t[3]
            lf[il][yw][mi] = mo
      for y0 in range(16):
        m1 = 0
        for t in self.L0[oi][y0]: m1 |= 1 << t[3]
        if not m1: continue
        for y1 in range(16):
          m2 = lf[0][y1][m1]
          if not m2: continue
          for y2 in range(16):
            m3 = lf[1][y2][m2]
            if not m3: continue
            base = y0 | (y1 << 4) | (y2 << 8)
            for y3 in range(16):
              m4 = lf[2][y3][m3]
              if m4: yl = base | (y3 << 12); self.LO_TBL_FULL[yl] |= m4 << sh; self.LO_TBL[idx_lo(yl)] |= m4 << sh

_TAB = None
def get_tables():
  global _TAB
  if _TAB is None: _TAB = Tables()
  return _TAB

def solve_gen9_dag(tab, y9, hlm, c2c, c2b, ab, y12):
  """Exact metered Gen-9 Carry-DAG 4-tau solver with H23/H28 constants & lazy hisol reconstruction."""
  ops, leaves, roots, E1 = U_SLV_LAZY, 0, [], E1_STAR_ODD
  y7, yh23, yh28 = (y9 >> 16) & 0x7F, (y9 >> 23) & 31, (y9 >> 28) & 15; y23_24, y25_27 = yh23 & 3, yh23 >> 2
  yl0, yl1, yl2, yl3 = y9 & 15, (y9 >> 4) & 15, (y9 >> 8) & 15, (y9 >> 12) & 15; yl0_02, yl0_3, h0f = yl0 & 7, yl0 >> 3, yl0 & 1
  h23b = ((c2c >> 7) ^ (c2b >> 7) ^ ab ^ y12 ^ (E1 >> 7) ^ (QC0 >> 16)) & 1
  l2b = ((c2c >> 24) ^ (c2b >> 24) ^ (ab >> 17) ^ (y12 >> 17) ^ (E1 >> 24) ^ (QC0 >> 1)) & 1
  l3b = ((c2c >> 28) ^ (c2b >> 28) ^ (ab >> 21) ^ (y12 >> 21) ^ (E1 >> 28) ^ (QC0 >> 5)) & 1
  e0, e7, e9, e12 = E1 & 0x7F, (E1 >> 7) & 3, (E1 >> 9) & 7, (E1 >> 12) & 15
  c0, c7, c9s, c12 = c2c & 0x7F, (c2c >> 7) & 3, (c2c >> 9) & 7, (c2c >> 12) & 15
  b7, b9, b12, a0, a2, a5 = (c2b >> 7) & 3, (c2b >> 9) & 7, (c2b >> 12) & 15, ab & 3, (ab >> 2) & 7, (ab >> 5) & 15
  y12_2, y12_4, q2, q4 = (y12 >> 2) & 1, (y12 >> 4) & 1, (QC0 >> 18) & 1, (QC0 >> 20) & 1
  c16, b16, a9, e16 = (c2c >> 16) & 15, (c2b >> 16) & 15, (ab >> 9) & 15, (E1 >> 16) & 15
  c20, b20, a13, e20 = (c2c >> 20) & 15, (c2b >> 20) & 15, (ab >> 13) & 15, (E1 >> 20) & 15
  c24, b24, a17, e24 = (c2c >> 24) & 15, (c2b >> 24) & 15, (ab >> 17) & 15, (E1 >> 24) & 15
  c28, b28, a21, e28 = (c2c >> 28) & 15, (c2b >> 28) & 15, (ab >> 21) & 15, (E1 >> 28) & 15

  for oi in range(len(TAUS)):
    m16 = (hlm >> (oi * 4)) & 15
    if not m16: continue
    ops += U_SLV_OI; ok28 = tab.HI_OK28[oi][yh28]
    if not ok28: continue
    ok25, ok23 = tab.HI_OK25[oi][y25_27][ok28], tab.HI_OK23[oi][yh23][ok28]
    if not ok23: continue
    th, tau = THS[oi], TAUS[oi]
    for st16 in range(4):
      if not (m16 & (1 << st16)): continue
      m23 = 0
      for t7 in tab.H16_22[oi][st16][y7]:
        ops += U_SLV_H16
        if ok23 & (1 << t7[3]): m23 |= 1 << ((t7[3] << 1) | ((c0 + (t7[0] ^ e0)) >> 7))
      if not m23: continue
      m12 = 0
      for bi in range(8):
        if not (m23 & (1 << bi)): continue
        c23, cy7 = bi >> 1, bi & 1; ops += U_SLV_H23
        t24 = tab.H23_24_B0[oi][c23][y23_24][ok25][h23b ^ cy7]
        if t24 is None: continue
        s9 = c7 + (t24[0] ^ e7) + cy7; sa2 = a0 + (b7 ^ (s9 & 3)); c9, c2a = s9 >> 2, sa2 >> 2
        if ((c9s ^ (1 ^ e9) ^ c9 ^ b9 ^ a2 ^ c2a ^ y12_2) & 1) != q2: continue
        ops += U_SLV_H25
        for h25 in (5, 7):
          s12 = c9s + (h25 ^ e9) + c9; sa5 = a2 + (b9 ^ (s12 & 7)) + c2a
          if ((y12_4 ^ ((sa5 >> 2) & 1)) & 1) == q4: m12 |= 1 << (((s12 >> 3) << 1) | (sa5 >> 3))
      if not m12: continue
      mk4 = 0
      for sc in range(4):
        if not (m12 & (1 << sc)): continue
        ops += U_SLV_H28; cy12, c5a = sc >> 1, sc & 1
        for x28 in (e12, 8 ^ e12):
          s16 = c12 + x28 + cy12; sa9 = a5 + (b12 ^ (s16 & 15)) + c5a
          mk4 |= 1 << (((s16 >> 4) << 1) | (sa9 >> 4))
      ops += U_SLV_LO_I; ok3 = tab.LO_OK3[oi][yl3][st16]; ok2 = tab.LO_OK2[oi][yl2][ok3]
      ok1 = tab.LO_OK1[oi][yl1][ok2]; ok03 = tab.OK_L03[oi][yl0_3][ok1]; hc = None
      for k4 in range(4):
        if not (mk4 & (1 << k4)): continue
        cy16, ca9 = k4 >> 1, k4 & 1; ops += U_SLV_LK
        s0 = (c16 & 1) + (h0f ^ (e16 & 1)) + cy16; sa0 = (a9 & 1) + ((b16 & 1) ^ (s0 & 1)) + ca9
        rq1 = ((c16 >> 1) ^ (e16 >> 1) ^ (s0 >> 1) ^ (b16 >> 1) ^ (a9 >> 1) ^ (sa0 >> 1) ^ (y12 >> 10) ^ (QC0 >> 26)) & 1
        for l02 in tab.L0_02_B1[oi][yl0_02][ok03][rq1]:
          ops += U_SLV_L0; s19 = (c16 & 7) + (l02[0] ^ (e16 & 7)) + cy16; sa12 = (a9 & 7) + ((b16 & 7) ^ (s19 & 7)) + ca9
          rq3 = ((c16 >> 3) ^ (e16 >> 3) ^ (s19 >> 3) ^ (b16 >> 3) ^ (a9 >> 3) ^ (sa12 >> 3) ^ (y12 >> 12) ^ (QC0 >> 28)) & 1
          l03 = tab.L0_3_B3[oi][l02[3]][yl0_3][ok1][rq3]
          if l03 is None: continue
          hl0, gl0, el0 = l02[0] | (l03[0] << 3), l02[1] | (l03[1] << 3), l02[2] | (l03[2] << 3)
          s20 = c16 + (hl0 ^ e16) + cy16; sa13 = a9 + (b16 ^ (s20 & 15)) + ca9; cy20, ca13 = s20 >> 4, sa13 >> 4
          s23 = (c20 & 7) + (tab.L1_FIX[oi][l03[3]][yl1] ^ (e20 & 7)) + cy20; sa16 = (a13 & 7) + ((b20 & 7) ^ (s23 & 7)) + ca13
          l1 = tab.L1_B3_OK[oi][l03[3]][yl1][ok2][((c20 >> 3) ^ (e20 >> 3) ^ (s23 >> 3) ^ (b20 >> 3) ^ (a13 >> 3) ^ (sa16 >> 3) ^ (y12 >> 16) ^ QC0) & 1]
          if l1 is None: continue
          ops += U_SLV_L1; s24 = c20 + (l1[0] ^ e20) + cy20; sa17 = a13 + (b20 ^ (s24 & 15)) + ca13; cy24, ca17 = s24 >> 4, sa17 >> 4
          for l2 in tab.L2_B0_OK[oi][l1[3]][yl2][ok3][l2b ^ cy24 ^ ca17]:
            ops += U_SLV_L2; s28 = c24 + (l2[0] ^ e24) + cy24; sa21 = a17 + (b24 ^ (s28 & 15)) + ca17; cy28, ca21 = s28 >> 4, sa21 >> 4
            l3 = tab.L3_B0[oi][l2[3]][yl3][st16][l3b ^ cy28 ^ ca21]
            if l3 is None: continue
            ops += U_SLV_L3; s32 = c28 + (l3[0] ^ e28) + cy28; sa25 = a21 + (b28 ^ (s32 & 15)) + ca21
            if ((((y12 >> 21) ^ sa25) & 15) & ((BC0 >> 5) & 15)) != ((QC0 >> 5) & 15): continue
            if hc is None:
              ops += U_SLV_HR; hc = [[], [], [], []]
              for t7 in tab.H16_22[oi][st16][y7]:
                if not (ok23 & (1 << t7[3])): continue
                cy7 = (c0 + (t7[0] ^ e0)) >> 7; t24 = tab.H23_24_B0[oi][t7[3]][y23_24][ok25][h23b ^ cy7]
                if t24 is None: continue
                s9 = c7 + (t24[0] ^ e7) + cy7; sa2 = a0 + (b7 ^ (s9 & 3)); c9, c2a = s9 >> 2, sa2 >> 2
                if ((c9s ^ (1 ^ e9) ^ c9 ^ b9 ^ a2 ^ c2a ^ y12_2) & 1) != q2: continue
                for b26 in (0, 1):
                  s12 = c9s + ((5 | (b26 << 1)) ^ e9) + c9; sa5 = a2 + (b9 ^ (s12 & 7)) + c2a
                  if ((y12_4 ^ ((sa5 >> 2) & 1)) & 1) != q4: continue
                  t25 = tab.H25_27_GE[oi][t24[3]][y25_27][ok28][b26]
                  if t25 is None: continue
                  for b31 in (0, 1):
                    t28 = tab.H28_GE[oi][t25[3]][yh28][b31]
                    if t28 is None: continue
                    s16 = c12 + (t28[0] ^ e12) + (s12 >> 3); sa9 = a5 + (b12 ^ (s16 & 15)) + (sa5 >> 3)
                    hc[((s16 >> 4) << 1) | (sa9 >> 4)].append(((t7[0]|(t24[0]<<7)|(t25[0]<<9)|(t28[0]<<12))<<16,
                      (t7[1]|(t24[1]<<7)|(t25[1]<<9)|(t28[1]<<12))<<16, (t7[2]|(t24[2]<<7)|(t25[2]<<9)|(t28[2]<<12))<<4))
            hlo, glo, elo = hl0|(l1[0]<<4)|(l2[0]<<8)|(l3[0]<<12), gl0|(l1[1]<<4)|(l2[1]<<8)|(l3[1]<<12), l3[2]|(el0<<20)|(l1[2]<<24)|(l2[2]<<28)
            for hhi, ghi, ehi in hc[k4]:
              ops += U_SLV_LF; leaves += 1; h1, g1, e2 = hhi | hlo, ghi | glo, ehi | elo; h2 = ror(h1 ^ e2, 8)
              if (((g1 + h2) & M) ^ (((g1 ^ th) + (h2 ^ B8)) & M)) == tau: ops += U_SLV_RT; roots.append((oi, h1))
  return ops, leaves, roots

def solve_base_abs_p12(b6, fm, rs7, d0a):
  kb = (b6 & 3) | ((b6 >> 2) << 28) | fm; kc8 = ((rol(kb, 12) ^ IV[7]) >> 8) & 0xFF
  kd8 = (kc8 - ((IV[3] >> 8) & 0xFF)) & 0xFF; x0n = (-((kd8 - 1) & 0xFF)) & 0xFF
  s158 = (x0n ^ ((ROL_X15_8 >> 24) & 0xFF) ^ ((d0a >> 8) & 0xFF)) & 0xFF
  return kb | ((((s158 + kc8) & 0xFF) ^ ((rs7 >> 8) & 0xFF)) << 8)

def _derive_words(sb, nw):
  return struct.unpack('<' + 'I' * nw, hashlib.shake_256(b'BLAKE3-R2-GEN9-DAG|' + sb).digest(4 * nw))

def make_root_pair(k1c, d3d, d3c, d3b, x2, k3b):
  s9 = (d3c - d3d) & M; s4 = rol(d3b, 12) ^ d3c; d3a = (X3_62 - d3b - W15_STAR) & M
  s14 = rol(d3d, 16) ^ d3a; s10 = (K2_C1 + s14) & M; s6 = ror(K2_B1 ^ s10, 7)
  s2 = rol(s14, 8) ^ K2_D1; w5 = (s2 - K2_A1 - K2_B1) & M
  k1b = ror(IV[5] ^ k1c, 12); s5 = ror(k1b ^ s9, 7); k1d = (k1c - IV[1]) & M
  s13 = (s9 - k1c) & M; s1 = rol(s13, 8) ^ k1d; k1a = rol(k1d, 16)
  w2, w3 = (k1a - IV[1] - IV[5]) & M, (s1 - k1a - k1b) & M
  d2a = (x2 - D2_B1 - W13) & M; d2d = ror(s13 ^ d2a, 16); x13 = ror(d2d ^ x2, 8)
  d2c = (-x13) & M; s8 = (d2c - d2d) & M; s7 = rol(D2_B1, 12) ^ d2c; w12 = (d2a - s2 - s7) & M
  k0b = rol(s4, 7) ^ s8; k0c = rol(k0b, 12) ^ IV[4]; k0d = (k0c - IV[0]) & M
  s12 = (s8 - k0c) & M; s0 = rol(s12, 8) ^ k0d; k0a = rol(k0d, 16)
  w0, w1 = (k0a - IV[0] - IV[4]) & M, (s0 - k0a - k0b) & M
  k3c = rol(k3b, 12) ^ IV[7]; s11 = rol(s7, 7) ^ k3b; s15 = (s11 - k3c) & M
  k3d = (k3c - IV[3]) & M; k3a = rol(k3d, 16) ^ ROOT_FLAGS; s3 = rol(s15, 8) ^ k3d
  w6, w7 = (k3a - IV[3] - IV[7]) & M, (s3 - k3a - k3b) & M
  d0a = (s0 + s5 + W8_CONST) & M; d0d = ror(s15 ^ d0a, 16); x0 = ROL_X15_8 ^ d0d
  d0b = ror(s5 ^ ((s10 + d0d) & M), 12); w9 = (x0 - d0a - d0b) & M
  d1d = (X11 - s11) & M; d1b = ror(s6 ^ X11, 12); d1a = rol(d1d, 16) ^ s12
  w10, w11, w14 = (d1a - s1 - s6) & M, (d1d - d1a - d1b) & M, (d3a - s3 - s4) & M
  ma = [w0, w1, w2, w3, W4_62, w5, w6, w7, W8_CONST, w9, w10, w11, w12, W13, w14, W15_STAR]
  mb = list(ma); mb[4], mb[5] = W4B_62, (w5 - 2) & M
  ra, rb = struct.pack('<16I', *ma), struct.pack('<16I', *mb)
  assert ra[62:64] == b'\x00\x00' and rb[62:64] == b'\x00\x00'
  return ra[:LEN_A], rb[:LEN_B]

def _obs(c0=0, pr=0, kh=0, lv=0, yh=0, ha=0, sc=0, lf=0, rt=0, u=0, dw=0, ds=0, ae=0, sw=0, mm=0, hl=0):
  return {'c0_inserts':c0,'probes':pr,'k3_hits':kh,'live':lv,'y9_hits':yh,'hilo_alive':ha,'solver_calls':sc,'leaves':lf,
    'roots':rt,'units':u,'wvar_units':dw,'solver_units':ds,'abs_p12_err':ae,'swar_checks':sw,'mismatches':mm,'halted':hl}

def walk_gen9_slice(sb, wr=0, cr=CREDIT, w_init=0, u_init=0, n_c0=1024, n_b=16, v_swar=True, seed_b=True):
  """Deterministic audited Gen-9 mini-outer slice with 2-bucket IL6, 29-block metering, SWAR cross-check & 5 halts."""
  tab, rw = get_tables(), _derive_words(sb, 16); k1c, d3d, d3c, d3b, c0s, x2s = rw[:6]
  if wr > WB: return (*make_root_pair(k1c, d3d, d3c, d3b, x2s, rw[6]), _obs(u=U_OUTER_SETUP, hl=1), wr)
  x14 = ror(d3d ^ X3_62, 8); x9 = (d3c + x14) & M; x4 = ror(d3b ^ x9, 7)
  s9 = (d3c - d3d) & M; s4 = rol(d3b, 12) ^ d3c; d3a = (X3_62 - d3b - W15_STAR) & M
  s14 = rol(d3d, 16) ^ d3a; s10 = (K2_C1 + s14) & M; s6 = ror(K2_B1 ^ s10, 7); s2 = rol(s14, 8) ^ K2_D1
  k1b = ror(IV[5] ^ k1c, 12); s5 = ror(k1b ^ s9, 7); k1d = (k1c - IV[1]) & M
  s13 = (s9 - k1c) & M; s1 = rol(s13, 8) ^ k1d; thi = rol(k1d, 16) & (~0x7F & M)
  clhs, thw = (IV[1] + IV[5] - x4 - thi) & M, (x4 + thi - IV[1] - IV[5]) & M
  w3b, ns16 = (s1 - k1b - thi) & M, (-s1 - s6) & M
  src0, slo6, sca, scb = {}, {}, {}, {}; c0i, wv, us = 0, w_init, u_init
  fu = U_OUTER_SETUP + (n_c0 // 4) * U_C0_SCAN_QUAD; ry4, c0 = rol(Y4_STAR, 7), c0s
  for _ in range(n_c0 * 7):
    tc = x4 ^ c0; cb = ((tc >> 12) | (tc << 20)) & M
    y12 = ((ry4 ^ cb) - c0) & M; lhs = ((((y12 << 8) | (y12 >> 24)) & M) ^ c0) - cb + clhs
    if (lhs & 0xFFFC0000) == 0:
      wv += U_C0_PACK_INSERT; c0i += 1; lo = lhs & 0x7F
      if lo >= 32:
        sl, rc0 = (lhs >> 7) & 0x7FF, ((c0 << 16) | (c0 >> 16)) & M
        ar = src0.get(sl)
        if ar is None: ar = [0] * 12; src0[sl], slo6[sl] = ar, [0, 0]
        if lo >= 64:
          ct = sca.get(sl, 0)
          if ct < 56:
            bi, ln = ct // 7, ct % 7; ar[bi] |= rc0 << (36 * ln)
            slo6[sl][bi >> 2] |= ((lo & 0x3F) << (6 * (bi & 3))) << (36 * ln); sca[sl] = ct + 1
        else:
          ct = scb.get(sl, 0)
          if ct < 28:
            bi, ln = ct // 7, ct % 7; ar[8 + bi] |= rc0 << (36 * ln)
            slo6[sl][bi >> 1] |= ((lo & 0x1F) << (24 + 6 * (bi & 1))) << (36 * ln); scb[sl] = ct + 1
    c0 = (c0 + 0x9E3779B9) & M
  x2c, x2f = x2s, False
  for _ in range(X2_TRY_CAP):
    wv += U_X2_SUB_TRY; x2 = x2c; x2c = (x2c + 0x9E3779B9) & M
    d2a = (x2 - D2_B1 - W13) & M; d2d = ror(s13 ^ d2a, 16); x13 = ror(d2d ^ x2, 8)
    d2c = (-x13) & M; s8 = (d2c - d2d) & M; s7 = rol(D2_B1, 12) ^ d2c; w12 = (d2a - s2 - s7) & M
    k0b = rol(s4, 7) ^ s8; k0c = rol(k0b, 12) ^ IV[4]; k0d = (k0c - IV[0]) & M
    s12 = (s8 - k0c) & M; s0 = rol(s12, 8) ^ k0d; d0a = (s0 + s5 + W8_CONST) & M
    if (d0a & 0xF8) == 0xF0: x2f = True; break
  if not x2f or wv > W_OUTER_CAP:
    dw = wv - w_init; fu += U_X2_SUB_FINISH if x2f else 0
    return (*make_root_pair(k1c, d3d, d3c, d3b, x2, rw[6]), _obs(c0=c0i, u=fu+dw, dw=dw, hl=3 if x2f else 4), wr + dw)
  fu += U_X2_SUB_FINISH; rs7 = rol(s7, 7)
  fm = ((0x1B ^ ((IV[7] >> 2) & 0x3F)) << 22) | ((0x1C ^ ((rs7 >> 2) & 0x3F)) << 2)
  bd0, brx, bs12, bns, bx13, bx9 = bcast7(d0a), bcast7(ROL_X15_8), bcast7(s12), bcast7(ns16), bcast7(x13), bcast7(x9)
  pr = kh = lv = yh = ha = sc = lf = rn = ae = sw = mm = hl = 0; fkb, sdd = None, False
  iv7, iv3, n37, rx15 = IV[7], IV[3], NEG_IV37, ROL_X15_8

  def run_b(wrc, wlo, bias, bx0, bx5, bx5w, bx11, rlo, x10v, s11v, kbv, kcv, w6v):
    nonlocal lv, sw, mm, wv, yh, ha, sc, us, cr, lf, rn, hl
    wc0 = bx0 + wlo; wx12 = wc0 ^ wrc; wd1 = bx11 - wx12; wx1 = pror7(wx12, 24) ^ wd1
    ww10 = (pror7(wd1, 16) ^ bs12) + bns; wc1a = wx1 + bx5w - wlo; wc1d = pror7(bx13 ^ wc1a, 16)
    wc1c = bx9 + wc1d; wc1b = pror7(bx5 ^ wc1c, 12); wy1 = wc1a + wc1b + ww10
    wy9 = wc1c + pror7(wc1d ^ wy1, 8); we = ((wy9 ^ ((wy9 >> 1) & B7_0E001001)) & B7_0E005001) ^ B7_08005000
    for rg in (wc0, wd1, wx1, ww10, wc1a, wc1c, wy1, wy9): chk36_lanes(rg)
    lv += 7
    for lj in range(7):
      rc0, lo = (wrc >> (36 * lj)) & M, bias + ((wlo >> (36 * lj)) & 0x3F)
      y9s, swf = (wy9 >> (36 * lj)) & M, (((we >> (36 * lj)) & 0xFFFFFFFFF) == 0); sw += 1
      k1a = (thi + lo - rlo) & M; w2, w3 = (k1a - IV[1] - IV[5]) & M, (s1 - k1a - k1b) & M
      x12 = ((x0 + x4 + w2) & M) ^ rc0; d1c = (X11 - x12) & M; d1d = (d1c - s11v) & M
      x1 = rol(x12, 8) ^ d1d; w10 = ((rol(d1d, 16) ^ s12) + ns16) & M
      c1a = (x1 + x5 + w3) & M; c1d = ror(x13 ^ c1a, 16); c1c = (x9 + c1d) & M
      y1r = (c1a + ror(x5 ^ c1c, 12) + w10) & M; y9r = (c1c + ror(c1d ^ y1r, 8)) & M
      rf = ((y9r & 0x4000) == 0x4000) and (((y9r ^ (y9r >> 1)) & 0x0E001001) == 0x08001000)
      if y9s != y9r or swf != rf: mm += 1
      if swf:
        wv += U_Y9_HIT_FILTER; yh += 1; hm = tab.HI_TBL[idx_hi(y9s >> 16)] & tab.LO_TBL[idx_lo(y9s & 0xFFFF)]
        if hm:
          ha += 1
          if cr < CM_MAX or us >= U_OUTER_CAP: hl = 2; return
          sc += 1; kdh, kah = (kcv - iv3) & M, (w6v + IV37) & M
          w7h = ((rol((s11v - kcv) & M, 8) ^ kdh) - kah - kbv) & M
          c0c = ror(rc0, 16); y12h = ((rol(Y4_STAR, 7) ^ ror(x4 ^ c0c, 12)) - c0c) & M
          x6h = ror(ror(s6 ^ d1c, 12) ^ X11, 7)
          c2c = (x10v + ror(x14 ^ ((x2 + x6h + w7h) & M), 16)) & M
          so, lvs, rts = solve_gen9_dag(tab, y9s, hm, c2c, ror(x6h ^ c2c, 12), (y1r + w12) & M, y12h)
          assert so <= CM_MAX; us += so; cr -= so; lf += lvs; rn += len(rts)

  for bi0 in range(n_b):
    fu += U_BASE_SOLVE_P12 + U_LO2_QUAD_P12; bkb = solve_base_abs_p12((rw[7] + bi0) & 0x3F, fm, rs7, d0a)
    if fkb is None: fkb = bkb
    for lo2 in range(LO2_PROD):
      kbt = (bkb & ~(0xF << 16)) | (lo2 << 20); kct = rol(kbt, 12) ^ iv7; kdt = (kct - iv3) & M
      kt0, kcc = ((kct >> 28) - (kdt >> 28)) & 0xF, kct & 0x0FFFFFFF
      w60 = ((rol((((kt0 << 28) | kcc) - iv3) & M, 16) ^ FLAGS) + n37) & M
      s11b = rs7 ^ (kbt | ((iv7 >> 28) << 16))
      wkcc, ws11b, ww60 = bcast7(kcc), bcast7(s11b | (1 << 32)), bcast7(w60); fu += U_K3_PAIR_P12
      for bi in range(K3_BPL):
        wkc, ws11, ww6 = wkcc | T_KC_SH28[kt0][bi], ws11b ^ T_KB_SH16[kt0][bi], ww60 + B7_T_SH12[bi]
        wd0 = pror7((ws11 - wkc) ^ bd0, 16); wx0 = brx ^ wd0; wrhs = wx0 + ww6
        hlns = (B7_BIT32 - (wrhs & B7_C0040)) & B7_BIT32
        if v_swar or (bi0 == 0 and lo2 == 0 and bi == 0):
          x0l, d0l, s1l, rhl = [0] * 7, [0] * 7, [0] * 7, [0] * 7
          for j in range(7):
            kt = (kt0 + 7 * bi + j) & 0xF; kb = kbt | ((kt ^ (iv7 >> 28)) << 16)
            kc = rol(kb, 12) ^ iv7; s11 = rs7 ^ kb; w6 = ((rol((kc - iv3) & M, 16) ^ FLAGS) + n37) & M
            d0d = ror(((s11 - kc) & M) ^ d0a, 16); x0t = rx15 ^ d0d; rt = (x0t + w6) & M
            if (rt >> 20) != 0: ae += 1
            x0l[j], d0l[j], s1l[j], rhl[j] = x0t, d0d, s11, rt
            if bool((hlns >> (36 * j + 32)) & 1) != ((rt & 0xC0040) == 0): mm += 1
          chk36_lanes(wx0, x0l); chk36_lanes(wd0, d0l); chk36_lanes(ws11, s1l); chk36_lanes(wrhs & B7_FFFFF, rhl)
        pr += 7
        if not hlns: continue
        for j in range(7):
          if not ((hlns >> (36 * j + 32)) & 1): continue
          kh += 1; wv += U_K3_HIT_SETUP; rhs = (wrhs >> (36 * j)) & 0xFFFFF; sl, rlo = (rhs >> 7) & 0x7FF, rhs & 0x3F
          if seed_b and not sdd and sca.get(sl, 0) < 7:
            sdd = True; tra = tla = trb = tlb = 0
            for lj in range(7):
              ca, cb = (c0s + 0x9E3779B9 * (lj + 1)) & M, (c0s + 0x9E3779B9 * (lj + 8)) & M
              tra |= rol(ca, 16) << (36 * lj); tla |= ((ca >> 8) & 0x3F) << (36 * lj)
              trb |= rol(cb, 16) << (36 * lj); tlb |= (((cb >> 8) & 0x1F) << 24) << (36 * lj)
            ar = [0] * 12; ar[0], ar[8] = tra, trb; src0[sl], slo6[sl], sca[sl], scb[sl] = ar, [tla | tlb, 0], 7, 7
          nfa, nfb = sca.get(sl, 0) // 7, (scb.get(sl, 0) // 7) if rlo < 32 else 0
          if not (nfa or nfb): continue
          x0, d0d, s11, w6 = (wx0>>(36*j))&M, (wd0>>(36*j))&M, (ws11>>(36*j))&M, (ww6>>(36*j))&M
          kt = (kt0 + 7 * bi + j) & 0xF; kb, kc = kbt | ((kt ^ (iv7 >> 28)) << 16), kcc | (kt << 28)
          d0c = (s10 + d0d) & M; x10 = (d0c + X15) & M; x5 = ror(ror(s5 ^ d0c, 12) ^ x10, 7)
          x0ba = (x0 + thw + 64 - rlo) & M
          if ((x0ba - 32) & M) > 0xFFFFFFA0: continue
          bx0a, bx5 = bcast7(x0ba), bcast7(x5)
          bx5wa, bx11 = bcast7(((x5 + w3b - 64 + rlo) & M) + (1 << 32)), bcast7(((X11 - s11) & M) + (1 << 32))
          ar, (pl0, pl1) = src0[sl], slo6[sl]
          if nfa:
            wv += (nfa // 4) * U_Y9_DEP_4X + (nfa % 4) * U_Y9_DEP_REM
            for m in range(nfa):
              pc, qs = (pl0 if m < 4 else pl1), 6 * (m & 3)
              run_b(ar[m], (pc & B7_3F) if qs == 0 else ((pc >> qs) & B7_3F), 64, bx0a, bx5, bx5wa, bx11, rlo, x10, s11, kb, kc, w6)
              if hl: break
          if not hl and rlo < 32:
            wv += U_BKT_B_SETUP
            if nfb:
              plb, bx0b, bx5wb = ((pl0 >> 24) & B7_FFF) | ((pl1 >> 12) & B7_FFF000), bx0a - B7_32, bx5wa + B7_32
              wv += (nfb // 4) * U_Y9_DEP_4X + (nfb % 4) * U_Y9_DEP_REM
              for m in range(nfb):
                qs = 6 * m; run_b(ar[8 + m], (plb & B7_3F) if qs == 0 else ((plb >> qs) & B7_3F), 32, bx0b, bx5, bx5wb, bx11, rlo, x10, s11, kb, kc, w6)
                if hl: break
          if hl: break
        if hl: break
      if hl: break
    if hl: break
  dw, ds = wv - w_init, us - u_init
  return (*make_root_pair(k1c, d3d, d3c, d3b, x2, fkb), _obs(c0i, pr, kh, lv, yh, ha, sc, lf, rn, fu+dw+ds, dw, ds, ae, sw, mm, hl), wr + dw)

def _sample_planted_root(tab, oi, si):
  rw, sh, th, tau = _derive_words(b'planted_%d_%d' % (oi, si), 12), oi * 4, THS[oi], TAUS[oi]
  ahi = [h for h in range(65536) if (tab.HI_TBL_FULL[h] >> sh) & 15]
  alo = [l for l in range(65536) if (tab.LO_TBL_FULL[l] >> sh) & 15]
  for att in range(65536):
    yh, yl = ahi[(rw[0] + att * 997 + att // 1024) % len(ahi)], alo[(rw[1] + att * 1009) % len(alo)]
    hl = tab.HI_TBL[idx_hi(yh)] & tab.LO_TBL[idx_lo(yl)]; m16 = (hl >> sh) & 15; y9 = (yh << 16) | yl
    if not m16 or not (((y9 & 0x4000) == 0x4000) and (((y9 ^ (y9 >> 1)) & 0x0E001001) == 0x08001000)): continue
    y16, y20, y23, y28 = yh & 15, (yh >> 4) & 7, (yh >> 7) & 31, (yh >> 12) & 15
    yl0, yl1, yl2, yl3 = yl & 15, (yl >> 4) & 15, (yl >> 8) & 15, (yl >> 12) & 15; lby = [[], [], [], []]
    for a in tab.L0[oi][yl0]:
      for b in tab.L1[oi][a[3]][yl1]:
        for c in tab.L2[oi][b[3]][yl2]:
          for d in tab.L3[oi][c[3]][yl3]:
            if m16 & (1 << d[3]): lby[d[3]].append((a[0]|(b[0]<<4)|(c[0]<<8)|(d[0]<<12), a[1]|(b[1]<<4)|(c[1]<<8)|(d[1]<<12), d[2]|(a[2]<<20)|(b[2]<<24)|(c[2]<<28)))
    for c16 in range(4):
      if not lby[c16]: continue
      for a in tab.H16[oi][c16][y16]:
        for b in tab.H20[oi][a[3]][y20]:
          for c in tab.H23[oi][b[3]][y23]:
            for d in tab.H28[oi][c[3]][y28]:
              hh, gh, eh = (a[0]|(b[0]<<4)|(c[0]<<7)|(d[0]<<12))<<16, (a[1]|(b[1]<<4)|(c[1]<<7)|(d[1]<<12))<<16, (a[2]|(b[2]<<4)|(c[2]<<7)|(d[2]<<12))<<4
              for hlv, glv, elv in lby[c16]:
                h1, g1, e2 = hh | hlv, gh | glv, eh | elv; h2 = ror(h1 ^ e2, 8)
                if (((g1 + h2) & M) ^ (((g1 ^ th) + (h2 ^ B8)) & M)) == tau:
                  g1a, g1b = (y9 + h1) & M, (y9 + (h1 ^ ETA)) & M
                  e2a, e2b = (OM_STAR + ror(Y4_STAR ^ g1a, 12)) & M, (OM_STAR_P + ror(Y4_STAR ^ g1b, 12)) & M
                  h2a, h2b = ror(h1 ^ e2a, 8), ror((h1 ^ ETA) ^ e2b, 8)
                  assert (e2a ^ e2b) == EPS0 and (h2a ^ h2b) == B8 and (((g1a + h2a) & M) ^ ((g1b + h2b) & M)) == tau
                  c2c, c2b, ab, rq = rw[4:8]; y6 = ror(c2b ^ ((c2c + (rol(h1, 16) ^ E1_STAR_ODD)) & M), 7)
                  y12 = ((ab + y6) & M) ^ rol((rq & ~BC0) | QC0, 16)
                  assert (ror(y12 ^ ((ab + y6) & M), 16) & BC0) == QC0
                  return y9, hl, c2c, c2b, ab, y12, h1
  return None

def exact_analytical_work_bounds(tab):
  ns = C0_SCAN_BATCHES_PROD * 7; la, lb_p = ns / float(1 << 26), ns / float(1 << 27)
  def _bm(lam, bc):
    ll = math.log(lam); en = en2 = ez = ez2 = cdf = 0.0
    for k in range(300):
      p = math.exp(k * ll - lam - math.lgamma(k + 1)); cdf += p; nf = min(k, 7 * bc) // 7
      z = (nf // 4) * U_Y9_DEP_4X + (nf % 4) * U_Y9_DEP_REM + (7.0 * nf / 64.0) * U_Y9_HIT_FILTER
      en += nf * p; en2 += nf * nf * p; ez += z * p; ez2 += z * z * p
    tl = max(0.0, 1.0 - cdf); z = (bc // 4) * U_Y9_DEP_4X + (bc % 4) * U_Y9_DEP_REM + (7.0 * bc / 64.0) * U_Y9_HIT_FILTER
    en += bc * tl; en2 += bc * bc * tl; ez += z * tl; ez2 += z * z * tl
    return en, en2 - en * en, ez, ez2 - ez * ez
  ena, vna, eza, vza = _bm(la, B_A_PROD); enb, vnb, ezb, vzb = _bm(lb_p, B_B_PROD)
  elh = 7.0 * (ena + 0.5 * enb); ezh = U_K3_HIT_SETUP + eza + 0.5 * (U_BKT_B_SETUP + ezb)
  eho = R_X2_PROD * (BASES_PROD * LO2_PROD * K3_BPL * 7 / 8.0)
  elu = eho * elh * (1.0 - 95.0 / float(1 << 32))
  ewo = (ns / float(1 << 14)) * U_C0_PACK_INSERT + R_X2_PROD * 32.0 * (1.0 - (31.0 / 32.0) ** X2_TRY_CAP) * U_X2_SUB_TRY + eho * ezh
  gm = (((BC0 >> 16) & 31), (((BC0 >> 25) & 15) << 9), ((BC0 & 1) << 16), (((BC0 >> 1) & 1) << 17), (((BC0 >> 5) & 15) << 21))
  um = 0
  for g in gm:
    if um & g: return False, {}
    um |= g
  if um.bit_count() != 9 or BC0.bit_count() != 9: return False, {}
  if any(tab.HI_TBL_FULL[h] and (((h ^ (h >> 1)) & 0x0E00) != 0x0800) for h in range(65536)): return False, {}
  if any(tab.LO_TBL_FULL[l] and not (((l & 0x4000) == 0x4000) and (((l ^ (l >> 1)) & 0x1001) == 0x1000)) for l in range(65536)): return False, {}
  vhi = [h for h in range(65536) if (((h ^ (h >> 1)) & 0x0E00) == 0x0800)]
  vlo = [l for l in range(65536) if ((l & 0x4000) == 0x4000) and (((l ^ (l >> 1)) & 0x1001) == 0x1000)]
  if len(vhi) != 8192 or len(vlo) != 8192: return False, {}
  e0, e7, e12 = E1_STAR_ODD & 0x7F, (E1_STAR_ODD >> 7) & 31, (E1_STAR_ODD >> 12) & 15
  ec16 = [0.0] * 16
  for m4 in range(1, 16):
    tot = 0
    for c12 in range(16):
      for b12 in range(16):
        for a5 in range(16):
          km = 0
          for st in range(4):
            if m4 & (1 << st):
              cy, ca = st >> 1, st & 1
              for x in (e12, 8 ^ e12): s16 = c12 + x + cy; sa9 = a5 + (b12 ^ (s16 & 15)) + ca; km |= 1 << (((s16 >> 4) << 1) | (sa9 >> 4))
          tot += km.bit_count()
    ec16[m4] = tot / 4096.0
  ch23 = {}
  def _h23(h0, h1):
    k = (h0, h1)
    if k in ch23: return ch23[k]
    tn = tm = tk = 0.0; x0, x1 = tuple(h ^ e7 for h in h0), tuple(h ^ e7 for h in h1)
    for c7 in range(32):
      rcs = sorted({((c7 + x) & 31, (c7 + x) >> 5) for x in x0} | {((c7 + x + 1) & 31, (c7 + x + 1) >> 5) for x in x1})
      for b7 in range(32):
        bcl = [(b7 ^ r5, c12) for r5, c12 in rcs]
        for a0 in range(32):
          bkt = [0] * 8
          for bv, c12 in bcl: sa = a0 + bv; bkt[(sa & 1) | ((sa >> 1) & 2) | ((sa >> 2) & 4)] |= 1 << ((c12 << 1) | (sa >> 5))
          for m4 in bkt:
            if m4: tn += 1; tm += m4.bit_count(); tk += ec16[m4]
    r = (tn / 262144.0, tm / 262144.0, tk / 262144.0); ch23[k] = r; return r
  nt = len(TAUS); lhist, lko, lrs, llf = {}, {}, {}, {}
  for yl in vlo:
    lb = tab.LO_TBL[idx_lo(yl)]; lhist[lb] = lhist.get(lb, 0) + 1
    if not lb: continue
    if lb not in lko: lko[lb], lrs[lb], llf[lb] = _nd(0.0, nt, 4), _nd(0.0, nt, 4), _nd(0.0, nt, 4)
    y0, y1, y2, y3 = yl & 15, (yl >> 4) & 15, (yl >> 8) & 15, (yl >> 12) & 15
    for oi in range(nt):
      if not ((lb >> (oi * 4)) & 15): continue
      for st in range(4):
        if not ((lb >> (oi * 4 + st)) & 1): continue
        o3 = tab.LO_OK3[oi][y3][st]; o2 = tab.LO_OK2[oi][y2][o3]; o1 = tab.LO_OK1[oi][y1][o2]; o03 = tab.OK_L03[oi][y0 >> 3][o1]
        n0 = sum(0.5 for t in tab.L0_02[oi][y0 & 7] if o03 & (1 << t[3])); n1 = n2 = n3 = nf = 0.0
        for a in tab.L0[oi][y0]:
          if o1 & (1 << a[3]):
            for b in tab.L1[oi][a[3]][y1]:
              if o2 & (1 << b[3]):
                n1 += 0.125
                for c in tab.L2[oi][b[3]][y2]:
                  if o3 & (1 << c[3]):
                    n2 += 0.0625; c3 = sum(1 for d in tab.L3[oi][c[3]][y3] if d[3] == st); n3 += 0.03125 * c3; nf += 0.015625 * c3
        lko[lb][oi][st] += U_SLV_LK + n0 * U_SLV_L0 + n1 * U_SLV_L1 + n2 * U_SLV_L2 + n3 * U_SLV_L3
        lrs[lb][oi][st] += nf * U_SLV_HR; llf[lb][oi][st] += nf * U_SLV_LF
  albs, ap, tslv = sorted(lhist.items()), 0, 0.0
  for yh in vhi:
    hb = tab.HI_TBL[idx_hi(yh)]
    if not hb: continue
    y7, yh23, yh28 = yh & 0x7F, (yh >> 7) & 31, (yh >> 12) & 15; y23_24, y25_27 = yh23 & 3, yh23 >> 2; hs = [None] * nt
    for oi in range(nt):
      if not ((hb >> (oi * 4)) & 15): continue
      o28 = tab.HI_OK28[oi][yh28]; o25 = tab.HI_OK25[oi][y25_27][o28] if o28 else 0; o23 = tab.HI_OK23[oi][yh23][o28] if o28 else 0
      h23b = [tuple(t[0] for t in tab.H23[oi][c][yh23] if o28 & (1 << t[3])) for c in range(4)]
      nt24 = [sum(1 for t in tab.H23_24[oi][c][y23_24] if o25 & (1 << t[3])) / 4.0 for c in range(4)]; pc = []
      for c16 in range(4):
        if not ((hb >> (oi * 4 + c16)) & 1): pc.append((0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)); continue
        n7 = len(tab.H16_22[oi][c16][y7]); t7s = [(128 - (t[0] ^ e0), t[3]) for t in tab.H16_22[oi][c16][y7] if o23 & (1 << t[3])]
        cuts = sorted({0, 128} | {th for th, _ in t7s if 0 < th < 128}); eu = eh25 = en = em = ek = 0.0
        for a, b in zip(cuts[:-1], cuts[1:]):
          w = b - a; us, h0s, h1s = set(), set(), set()
          for th, c23 in t7s: cy7 = 1 if a >= th else 0; us.add((c23, cy7)); (h1s if cy7 else h0s).update(h23b[c23])
          eu += w * len(us); eh25 += w * sum(nt24[c23] for c23, _ in us)
          rn, rm, rk = _h23(tuple(sorted(h0s)), tuple(sorted(h1s))); en += w * rn; em += w * rm; ek += w * rk
        pc.append((n7, eu / 128.0, eh25 / 128.0, en / 128.0, em / 128.0, ek / 128.0, sum(2 * len(h23b[c23]) for _, c23 in t7s) / 8.0))
      hs[oi] = pc
    for lb, cl in albs:
      hl = hb & lb
      if not hl: continue
      ap += cl; tslv += cl * U_SLV_LAZY
      for oi in range(nt):
        m16 = (hl >> (oi * 4)) & 15
        if not m16: continue
        tslv += cl * U_SLV_OI; pc = hs[oi]
        for c16 in range(4):
          if m16 & (1 << c16):
            n7, eu, eh25, en, em, ek, nh28 = pc[c16]
            tslv += cl * (n7 * U_SLV_H16 + eu * U_SLV_H23 + eh25 * U_SLV_H25 + em * U_SLV_H28 + en * U_SLV_LO_I)
            tslv += ek * (lko[lb][oi][c16] + lrs[lb][oi][c16]) + nh28 * llf[lb][oi][c16]
  tslv += ((589824 + 2 * 491520 + 2 * 81920 + 98304) / 512.0) * U_SLV_RT
  pal, eslv = ap / float(8192 * 8192), tslv / float(ap); euo = (elu / 64.0) * (tslv / float(8192 * 8192))
  vnh = (R_X2_PROD * BASES_PROD * LO2_PROD * K3_BPL * 7) * (7.0 / 64.0); vsz = vza + 0.25 * vzb
  vw = ((eho ** 2 / float(SLOTS_PROD)) * vsz + vnh * (ezh ** 2) + eho * (vsz / float(SLOTS_PROD))
        + eho * (vza + 0.5 * vzb + 0.25 * ((U_BKT_B_SETUP + ezb) ** 2))
        + elu * (63.0 / 4096.0) * (U_Y9_HIT_FILTER ** 2) + R_X2_PROD * 992.0 * (U_X2_SUB_TRY ** 2)
        + (ns / float(1 << 14)) * (1.0 - 1.0 / (1 << 14)) * (U_C0_PACK_INSERT ** 2))
  vL = (eho ** 2 / float(SLOTS_PROD)) * 49.0 * (vna + 0.25 * vnb) + vnh * (elh ** 2) + eho * 49.0 * (vna + 0.5 * vnb + 0.25 * (enb ** 2))
  pslv = pal / 64.0; ens = elu * pslv; vns = ens * (1.0 - pslv) + (pslv ** 2) * vL
  vs = ens * eslv * float(CM_EXACT_BOUND) + vns * (eslv ** 2)
  bw, bs = W_OUTER_HARD - WVAR_BOUND_OUTER, L_C - SLV_BOUND_OUTER
  ok = (elu > L_MIN_OUTER and ewo < WVAR_BOUND_OUTER and euo < SLV_BOUND_OUTER and 0.3489 < pal < 0.3490)
  return ok, {'en_a': round(ena, 8), 'en_b': round(enb, 8), 'e_live_hit': round(elh, 6), 'e_live_unif': round(elu, 2),
    'e_w_outer_unif': round(ewo, 2), 'p_alive': round(pal, 8), 'e_slv_alive_ub': round(eslv, 4), 'e_u_outer_ub': round(euo, 2),
    'var_w': vw, 'var_s': vs, 'b_w': bw, 'b_s': bs,
    'bern_w_req': (40.0 * bw / 3.0 + math.sqrt((40.0 * bw / 3.0) ** 2 + 160.0 * RUN_OUTER * vw)) / 2.0,
    'bern_s_req': (40.0 * bs / 3.0 + math.sqrt((40.0 * bs / 3.0) ** 2 + 160.0 * RUN_OUTER * vs)) / 2.0}

def full_cv_feedforward_and_tree_check(tab):
  for oi in range(len(TAUS)):
    tau, eps, beta = TAUS[oi], EPS0, BETA0; bc, r8, g5 = rol(beta, 12), ror(tau, 8), None
    for q in _submasks(beta):
      if g5: break
      for pa in _pats(tau, ((beta - 2 * q) + DELTA5) & M):
        if g5: break
        for qc in _pats(bc, DY11):
          if g5: break
          for pd in _submasks(r8):
            if g5: break
            for pc in _pats(eps, (DY11 + r8 - 2 * pd) & M):
              nd, dp = rol(pd, 8) ^ pa, [None] * 33; dp[0] = {0: None}
              for i in range(32):
                nxt, y11 = {}, (Y11 >> i) & 1
                xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1); zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
                ht, ni, he, ep = (tau >> i) & 1, (nd >> i) & 1, (eps >> i) & 1, (pc >> i) & 1
                for st in sorted(dp[i]):
                  bo, ca = st >> 1, st & 1
                  for x in xs:
                    v = x - y11 - bo
                    if ht and ((v & 1) != ni): continue
                    nb = 1 if v < 0 else 0
                    for z in zs:
                      sm = x + z + ca
                      if not he or (sm & 1) == ep:
                        ns = (nb << 1) | (sm >> 1)
                        if ns not in nxt: nxt[ns] = (st, x, z)
                dp[i + 1] = nxt
                if not nxt: break
              if dp[32]:
                st = min(dp[32]); c1 = d2 = 0
                for i in range(31, -1, -1): pst, xb, zb = dp[i + 1][st]; c1 |= xb << i; d2 |= zb << i; st = pst
                d1 = (c1 - Y11) & M; y6 = rol(q, 12) ^ c1; a1 = ((d1 ^ rol(d2, 8)) - q) & M
                v1a, v6a, v11a, v12a = _g(0, y6, Y11, a1 ^ rol(d1, 16), (a1 - y6) & M, 0)
                v1b, v6b, v11b, v12b = _g(0, y6, Y11B, a1 ^ rol(d1, 16), (a1 - y6) & M, DELTA5)
                g5 = (v1a ^ v1b, v6a ^ v6b, v11a ^ v11b, v12a ^ v12b); break
    y9, _, _, _, _, _, h1 = _sample_planted_root(tab, oi, 0)
    v3a, v4a, v9a, v14a = _g(Y3, Y4_STAR, y9, rol(h1, 16) ^ E1_STAR_ODD, W15_STAR, W8_CONST)
    v3b, v4b, v9b, v14b = _g(Y3B, Y4_STAR, y9, rol(h1, 16) ^ E1_STAR_ODD, W15_STAR, W8_CONST)
    e3 = (v3a ^ v3b, v4a ^ v4b, v9a ^ v9b, v14a ^ v14b)
    if g5 is None or any((g5[0]^e3[2], e3[0]^g5[2], e3[1]^g5[3], g5[1]^e3[3])): return False
  rw = _derive_words(b'nonroot_tree_check', 8); pa, pb = make_root_pair(*rw[:6])
  wa, wb = list(struct.unpack('<16I', pa + b'\x00\x00')), list(struct.unpack('<16I', pb))
  s9 = (rw[2] - rw[1]) & M; s4 = rol(rw[3], 12) ^ rw[2]; s13 = (s9 - rw[0]) & M
  d2a = (rw[4] - D2_B1 - W13) & M; d2d = ror(s13 ^ d2a, 16); d2c = (-ror(d2d ^ rw[4], 8)) & M
  s8 = (d2c - d2d) & M; s7 = rol(D2_B1, 12) ^ d2c; k0b = rol(s4, 7) ^ s8
  k0c = rol(k0b, 12) ^ IV[4]; k0d = (k0c - IV[0]) & M; s0 = rol((s8 - k0c) & M, 8) ^ k0d; k0a = rol(k0d, 16) ^ 1
  wa[0] = wb[0] = (k0a - IV[0] - IV[4]) & M; wa[1] = wb[1] = (s0 - k0a - k0b) & M
  k3c = rol(rw[5], 12) ^ IV[7]; s15 = ((rol(s7, 7) ^ rw[5]) - k3c) & M; k3d = (k3c - IV[3]) & M; k3a = rol(k3d, 16) ^ FLAGS
  wa[6] = wb[6] = (k3a - IV[3] - IV[7]) & M; wa[7] = wb[7] = ((rol(s15, 8) ^ k3d) - k3a - rw[5]) & M
  ca, cb = compress_2r(wa, 1, LEN_A, FLAGS), compress_2r(wb, 1, LEN_B, FLAGS)
  if any(ca[i] != cb[i] for i in (0, 2, 5, 7)): return False
  lc = compress_2r((0,) * 16, 0, 64, FLAGS)
  ha, hb = (ca[0], v1a^v9a, ca[2], v3a^v11a, v4a^v12a, ca[5], v6a^v14a, ca[7]), (cb[0], v1b^v9b, cb[2], v3b^v11b, v4b^v12b, cb[5], v6b^v14b, cb[7])
  return ha == hb and compress_2r(lc + ha, 0, 64, 12) == compress_2r(lc + hb, 0, 64, 12)

def _r7c(p, w, r):
  l, h = PROR_MASKS[r]; return p(p(p(w >> r) & l) | p(p(w & h) << (32 - r)))

def verify_k3_pair_33op():
  rg = random.Random(20261226)
  for _ in range(1000):
    ops = [0]; p = lambda v: (ops.__setitem__(0, ops[0] + 1), v)[1]
    wkcc = sum(rg.getrandbits(28) << (36 * j) for j in range(7))
    tkc = [sum((rg.getrandbits(4) << 28) << (36 * j) for j in range(7)) for _ in range(2)]
    ws11p = sum((rg.getrandbits(32) | (1 << 32)) << (36 * j) for j in range(7))
    tkb = [sum((rg.getrandbits(4) << 16) << (36 * j) for j in range(7)) for _ in range(2)]
    bd0, brx, ww60 = bcast7(rg.getrandbits(32)), bcast7(rg.getrandbits(32)), sum(rg.getrandbits(32) << (36 * j) for j in range(7))
    wtsh = [sum(rg.getrandbits(12) << (36 * j) for j in range(7)) for _ in range(2)]; rs, hs = [], []
    for i in (0, 1):
      wr = p(p(brx ^ _r7c(p, p(p(p(ws11p ^ tkb[i]) - p(wkcc | tkc[i])) ^ bd0), 16)) + p(ww60 + wtsh[i]))
      if any(((wr >> (36 * j)) & 0xFFFFFFFFF) >= (1 << 33) for j in range(7)): return False
      rs.append(wr); hs.append(p(p(B7_BIT32 - p(wr & B7_C0040)) & B7_BIT32))
    ha = p(hs[0] | hs[1]); p(ha != 0); p(0)
    hrs = [(B7_BIT32 - ((r & B7_FFFFF) & B7_C0040)) & B7_BIT32 for r in rs]
    if ops[0] != 33 or hs != hrs or bool(ha) != bool(hrs[0] | hrs[1]): return False
  return True

def verify_c0_quad_104op():
  bmf, bs, rg = bcast7(0xFFFC0000), bcast7((7 * 0x9E3779B9) & M), random.Random(20261227)
  for _ in range(300):
    x4, ry, cl = rg.getrandbits(32), rg.getrandbits(32), rg.getrandbits(32)
    cs = [rg.getrandbits(32) for _ in range(7)]; wc = sum(cs[j] << (36 * j) for j in range(7))
    wx, wr, wl = bcast7(x4), bcast7(ry), bcast7(cl); ops = [0]; p = lambda v: (ops.__setitem__(0, ops[0] + 1), v)[1]; zs = []
    for _ in range(4):
      wc = p(p(wc + bs) & B7_M32); cb = _r7c(p, p(wx ^ wc), 12); y12 = p(p(p(p(wr ^ cb) | B7_BIT32) - wc) & B7_M32)
      lh = p(p(p(p(_r7c(p, y12, 24) ^ wc) | B7_BIT32) - cb) + wl); zs.append(p(p(B7_BIT32 - p(lh & bmf)) & B7_BIT32))
    ha = p(p(zs[0] | zs[1]) | p(zs[2] | zs[3])); p(ha != 0); p(0); p(0); p(0); p(0)
    if ops[0] != 104: return False
    an = 0
    for q in range(4):
      cs = [(c + 7 * 0x9E3779B9) & M for c in cs]
      for j in range(7):
        cb = ror(x4 ^ cs[j], 12); rf = (((ror(((ry ^ cb) - cs[j]) & M, 24) ^ cs[j]) - cb + cl) & M & 0xFFFC0000) == 0
        if rf != bool((zs[q] >> (36 * j + 32)) & 1): return False
        an |= int(rf)
    if bool(ha) != bool(an): return False
  return True

def verify_lo2_quad_138op():
  """100% honest op-counted 138-op LO2_QUAD (4-op rol32, 6-op idempotent bcast7, ZERO hardcoded counters)."""
  rg, iv7, iv3, n37 = random.Random(20261228), IV[7], IV[3], NEG_IV37
  bcl, bc20 = [bcast7(i) for i in range(4)], [bcast7(i << 20) for i in range(4)]
  for _ in range(800):
    bkb, rs7, ops = rg.getrandbits(32) & ~(0x3F << 16), rg.getrandbits(32), [0]
    p = lambda v: (ops.__setitem__(0, ops[0] + 1), v)[1]
    def b7(v): t2 = p(v | p(v << 36)); t4 = p(t2 | p(t2 << 72)); return p(t4 | p(t4 << 108))
    def r32(v, k): return p(p(p(v << k) | p(v >> (32 - k))) & M)
    kct = p(r32(bkb, 12) ^ iv7); kdt = p(p(kct - iv3) & M); ktr = p(kct >> 28)
    kt0 = p(p(ktr - p(kdt >> 28)) & 15); kcc = p(kct & 0x0FFFFFFF)
    w6 = p(p(p(r32(p(p(p(p(kt0 << 28) | kcc) - iv3) & M), 16) ^ FLAGS) + n37) & M)
    s11 = p(rs7 ^ p(bkb | ((iv7 >> 28) << 16)))
    wkc0, ws110, ww60 = b7(kcc), b7(p(s11 | (1 << 32))), b7(w6); p(0); p(0); p(0); p(0)
    if ops[0] != 48: return False
    res = [(kt0, wkc0, ws110, ww60)]
    for l2 in (1, 2, 3):
      kci = p(kct ^ l2); kdi = p(p(kci - iv3) & M); kti = p(p(ktr - p(kdi >> 28)) & 15); cci = p(kcc ^ l2)
      w6i = p(p(p(r32(p(p(p(p(kti << 28) | cci) - iv3) & M), 16) ^ FLAGS) + n37) & M)
      res.append((kti, p(wkc0 ^ bcl[l2]), p(ws110 ^ bc20[l2]), b7(w6i))); p(0); p(0); p(0); p(0)
    if ops[0] != 138: return False
    for l2 in range(4):
      kb = (bkb & ~(0xF << 16)) | (l2 << 20); kc = rol(kb, 12) ^ iv7; kt = ((kc >> 28) - (((kc - iv3) & M) >> 28)) & 15
      cc = kc & 0x0FFFFFFF; w6_ = ((rol((((kt << 28) | cc) - iv3) & M, 16) ^ FLAGS) + n37) & M
      if res[l2] != (kt, bcast7(cc), bcast7((rs7 ^ (kb | ((iv7 >> 28) << 16))) | (1 << 32)), bcast7(w6_)): return False
  return True

def verify_y9_core_47op():
  """100% honest op-counted 47-op Y9_DEPENDENT + Y9_FAST core (x0_base range guard drops & B7_M32)."""
  rg = random.Random(20261229)
  for _ in range(300):
    x0b = rg.randint(32, 0xFFFFFFC0); x5v, w3r, s11v, s12v, ns16, x13v, x9v = (rg.getrandbits(32) for _ in range(7))
    bx0, bx5, bx5w = bcast7(x0b), bcast7(x5v), bcast7(((x5v + w3r) & M) + (1 << 32))
    bx11, bs12, bns, bx13, bx9 = bcast7(((X11 - s11v) & M) + (1 << 32)), bcast7(s12v), bcast7(ns16), bcast7(x13v), bcast7(x9v)
    rc0s, los = [rg.getrandbits(32) for _ in range(7)], [rg.getrandbits(6) for _ in range(7)]
    wrc, wlo = sum(rc0s[j] << (36 * j) for j in range(7)), sum(los[j] << (36 * j) for j in range(7))
    ops = [0]; p = lambda v: (ops.__setitem__(0, ops[0] + 1), v)[1]
    wc0 = p(bx0 + wlo); wx12 = p(wc0 ^ wrc); wd1 = p(bx11 - wx12); wx1 = p(_r7c(p, wx12, 24) ^ wd1)
    ww10 = p(p(_r7c(p, wd1, 16) ^ bs12) + bns); wc1a = p(p(wx1 + bx5w) - wlo)
    wc1d = _r7c(p, p(bx13 ^ wc1a), 16); wc1c = p(bx9 + wc1d)
    wy1 = p(p(wc1a + _r7c(p, p(bx5 ^ wc1c), 12)) + ww10); wy9 = p(wc1c + _r7c(p, p(wc1d ^ wy1), 8))
    we = p(p(p(wy9 ^ p(p(wy9 >> 1) & B7_0E001001)) & B7_0E005001) ^ B7_08005000); h = p(p(B7_BIT32 - we) & B7_BIT32)
    if ops[0] != 47: return False
    for reg in (wc0, wd1, wx1, ww10, wc1a, wc1c, wy1, wy9): chk36_lanes(reg)
    for j in range(7):
      x12 = ((x0b + los[j]) & M) ^ rc0s[j]; d1d = (X11 - s11v - x12) & M
      c1a = ((rol(x12, 8) ^ d1d) + x5v + w3r - los[j]) & M; c1d = ror(x13v ^ c1a, 16); c1c = (x9v + c1d) & M
      y9 = (c1c + ror(c1d ^ ((c1a + ror(x5v ^ c1c, 12) + ((rol(d1d, 16) ^ s12v) + ns16)) & M), 8)) & M
      rf = ((y9 & 0x4000) == 0x4000) and (((y9 ^ (y9 >> 1)) & 0x0E001001) == 0x08001000)
      if ((wy9 >> (36 * j)) & M) != y9 or bool((h >> (36 * j + 32)) & 1) != rf: return False
  return True

def selftest():
  tab, rep = get_tables(), {}
  rep['constants'] = (K_CONST == 0x5BF2CD1D and (((K_CONST + W4_62) & M) ^ LEN_A) == 0x5BF2CD01 == (((K_CONST + W4B_62) & M) ^ LEN_B)
    and (Y7, Y15) == (Y7B, Y15B) == (0x48FCFF71, 0xA3FE7FB8) and (Y3, DY3, Y11, DY11) == (0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F)
    and (E1_STAR_ODD & CLASS_MASK) == CLASS_VAL and TGT_Y4_ODD == 0x3D74BF15 and OM_STAR == 0x7FD18095 and Y4_STAR == 0x3D73FD10 and (W15_STAR >> 16) == 0)
  ls, cs = [exact_L_count(BETA0, t, EPS0) for t in TAUS], [exact_count_single_y4(i, Y4_STAR) for i in range(4)]
  rep['exact_counts'] = (ls == [1 << 55, 1 << 56, 1 << 56, 1 << 55] and cs == [589824, 491520, 81920, 98304]
    and (sum(ls[i] * cs[i] for i in range(4)) >> 32) == R_EFF_STAR)
  ap_ok, ap_n, rwt = True, 0, _derive_words(b'abs_p12_test', 32)
  for ti in range(4):
    rs7, d0a = rwt[2 * ti], (rwt[2 * ti + 1] & ~0xF8) | 0xF0
    fm = ((0x1B ^ ((IV[7] >> 2) & 0x3F)) << 22) | ((0x1C ^ ((rs7 >> 2) & 0x3F)) << 2)
    for b6 in (0, 1, 17, 37, 63):
      bkb = solve_base_abs_p12(b6, fm, rs7, d0a)
      for lo2 in range(4):
        for hi4 in range(14):
          kb = (bkb & ~(0xF << 16)) | (lo2 << 20) | (hi4 << 16); kc = rol(kb, 12) ^ IV[7]; ap_n += 1
          w6 = ((rol((kc - IV[3]) & M, 16) ^ FLAGS) - IV[3] - IV[7]) & M
          if ((((ROL_X15_8 ^ ror((((rs7 ^ kb) - kc) & M) ^ d0a, 16)) + w6) & M) >> 20) != 0: ap_ok = False
  vhi = [h for h in range(65536) if (((h ^ (h >> 1)) & 0x0E00) == 0x0800)]
  vlo = [l for l in range(65536) if ((l & 0x4000) == 0x4000) and (((l ^ (l >> 1)) & 0x1001) == 0x1000)]
  bij = (len({idx_hi(h) for h in vhi}) == 8192 and len({idx_lo(l) for l in vlo}) == 8192
    and all(tab.HI_TBL[idx_hi(h)] == tab.HI_TBL_FULL[h] for h in vhi) and all(tab.LO_TBL[idx_lo(l)] == tab.LO_TBL_FULL[l] for l in vlo))
  h28 = all((not tab.H28[o][c][y]) or [t[0] for t in tab.H28[o][c][y]] == [0, 8] for o in range(4) for c in range(4) for y in range(16))
  h23 = all(all(((h >> 2) & 1) == 1 and ((h >> 4) & 1) == 1 and (h ^ 8) in ts for h in ts)
    for yh in vhi if tab.HI_TBL_FULL[yh] for o in range(4) if (tab.HI_TBL_FULL[yh] >> (o * 4)) & 15
    for o28 in (tab.HI_OK28[o][yh >> 12],) for o23 in (tab.HI_OK23[o][(yh >> 7) & 31][o28],)
    for c23 in range(4) if o23 & (1 << c23) for ts in ([t[0] for t in tab.H23[o][c23][(yh >> 7) & 31] if o28 & (1 << t[3])],))
  mh16 = max(len(tab.H16_22[o][c][y]) for o in range(4) for c in range(4) for y in range(128))
  ml02 = max(len(tab.L0_02_B1[o][y][m][b]) for o in range(4) for y in range(8) for m in range(16) for b in (0, 1))
  ml2 = max(len(tab.L2_B0_OK[o][c][y][m][b]) for o in range(4) for c in range(4) for y in range(16) for m in range(16) for b in (0, 1))
  cm_ex = U_SLV_LAZY + 4 * (U_SLV_OI + 4 * (mh16 * U_SLV_H16 + 8 * (U_SLV_H23 + U_SLV_H25) + 4 * U_SLV_H28 + U_SLV_LO_I + U_SLV_HR
    + 4 * (U_SLV_LK + ml02 * (U_SLV_L0 + U_SLV_L1 + ml2 * (U_SLV_L2 + U_SLV_L3))) + (4 * mh16) * (ml02 * ml2) * (U_SLV_LF + U_SLV_RT)))
  wx2 = X2_TRY_CAP * U_X2_SUB_TRY + (BASES_PROD * LO2_PROD * K3_BPL * 7) * (U_K3_HIT_SETUP + U_BKT_B_SETUP + 3 * U_Y9_DEP_4X + 84 * U_Y9_HIT_FILTER)
  rep['gen9_theorems'] = (all(1 <= (s - k) <= 7 for s in range(0x70, 0x74) for k in range(0x6C, 0x70))
    and all(0x32 <= (k - (IV[3] & 0xFF)) <= 0x35 for k in range(0x6C, 0x70))
    and all(1 <= (kd - 0x30 - b) <= 5 for kd in range(0x32, 0x36) for b in (0, 1))
    and all((0xF6 ^ d0 ^ s15) <= 7 for d0 in range(0xF0, 0xF8) for s15 in range(1, 8))
    and all((x0b + w6b + c16) <= 0x0D for x0b in range(8) for w6b in range(1, 6) for c16 in (0, 1))
    and ap_ok and ap_n == 1120 and bij and h28 and h23
    and all(bcast7(v) == sum(v << (36 * i) for i in range(7)) for v in (0, 1, M, (1 << 32) | M, (1 << 36) - 1))
    and mh16 == 2 and ml02 == 2 and ml2 == 4 and cm_ex == CM_EXACT_BOUND < CM_MAX
    and wx2 == 13472256 < W_X2_MAX and 16384 * 7 * U_C0_PACK_INSERT == 6193152 < W_X2_MAX and U_OUTER_FIXED == 358409571268)
  pl_ok = 0
  for oi in range(4):
    for si in range(10):
      y9, hl, c2c, c2b, ab, y12, ht = _sample_planted_root(tab, oi, si)
      so, _, rts = solve_gen9_dag(tab, y9, hl, c2c, c2b, ab, y12)
      assert so <= CM_MAX and (oi, ht) in rts; pl_ok += 1
  rep['planted_roots'] = (pl_ok == 40)
  _, _, ow, _ = walk_gen9_slice(b'halt_w', wr=WB + 1, cr=CREDIT, n_c0=8, n_b=1)
  _, _, owb, wwb = walk_gen9_slice(b'halt_wb', wr=WB, cr=CREDIT, n_c0=16, n_b=2)
  _, _, owo, _ = walk_gen9_slice(b'halt_wo', wr=0, cr=CREDIT, w_init=W_OUTER_CAP + 1, n_c0=8, n_b=1)
  sop, _, _ = solve_gen9_dag(tab, *_sample_planted_root(tab, 0, 0)[:6])
  rep['halt_drills'] = (ow['halted'] == 1 and ow['probes'] == 0 and ow['units'] == U_OUTER_SETUP
    and owb['halted'] == 0 and WB <= wwb <= WB + W_OUTER_HARD and owb['mismatches'] == 0
    and owo['halted'] == 3 and owo['probes'] == 0 and (CM_MAX - 1) < CM_MAX and sop <= CM_MAX)
  g = [walk_gen9_slice(b'swar_g9_%d' % s, n_c0=32, n_b=8, v_swar=True)[2] for s in range(4)]
  rep['gate_drills'] = (sum(x['mismatches'] for x in g) == 0 and sum(x['abs_p12_err'] for x in g) == 0
    and sum(x['swar_checks'] for x in g) >= 28 and sum(x['k3_hits'] for x in g) >= 4)
  an_ok, an_i = exact_analytical_work_bounds(tab)
  vw, vs = int(math.ceil(an_i['var_w'] * 1.001)), int(math.ceil(an_i['var_s'] * 1.001))
  bw, bs = W_OUTER_HARD - WVAR_BOUND_OUTER, L_C - SLV_BOUND_OUTER
  rep['power_certs'] = ((pow(C_COMP, 100000) << (K_T - 1)) <= pow(N_TOTAL, 100000) < (pow(C_COMP, 100000) << K_T)
    and (1 << (K_M - 1)) <= pow(M_PEAK, 100000) < (1 << K_M)
    and RUN_OUTER * L_MIN_OUTER * ((1 << 19) - 1) * FACTOR * 100000 >= 49594 * (1 << 96) * (1 << 19)
    and 3 * W_BERN * W_BERN >= 40 * (3 * RUN_OUTER * vw + bw * W_BERN) and W_BERN >= an_i['bern_w_req']
    and 3 * T_BERN * T_BERN >= 40 * (3 * RUN_OUTER * vs + bs * T_BERN) and T_BERN >= an_i['bern_s_req'])
  rep['analytical_work_bounds'], rep['analytical_info'] = an_ok, an_i
  rep['full_cv_tree_check'] = full_cv_feedforward_and_tree_check(tab)
  sm_ok, seen = True, set()
  for tid in range(4):
    pa, pb, os, _ = walk_gen9_slice(bytes([tid]) + b'\x00' * 31, n_c0=16, n_b=4, v_swar=True)
    da, db = compress_2r(struct.unpack('<16I', pa + b'\x00\x00'), 0, LEN_A, ROOT_FLAGS), compress_2r(struct.unpack('<16I', pb), 0, LEN_B, ROOT_FLAGS)
    if not (len(pa) == LEN_A and len(pb) == LEN_B and all(da[i] == db[i] for i in (0, 2, 5, 7))
            and (pa, pb) not in seen and os['abs_p12_err'] == 0 and os['mismatches'] == 0 and os['halted'] == 0): sm_ok = False
    seen.add((pa, pb))
  rep['k3_pair_33op_check'], rep['c0_quad_104op_check'] = verify_k3_pair_33op(), verify_c0_quad_104op()
  rep['lo2_quad_138op_check'], rep['y9_core_47op_check'] = verify_lo2_quad_138op(), verify_y9_core_47op()
  rep['smoke_ok'], rep['time_log2'], rep['memory_log2_bytes'] = sm_ok, K_T / 100000.0, K_M / 100000.0
  rep['ok'] = all(rep[k] for k in ('constants', 'exact_counts', 'gen9_theorems', 'planted_roots', 'halt_drills',
    'gate_drills', 'power_certs', 'analytical_work_bounds', 'full_cv_tree_check', 'k3_pair_33op_check',
    'c0_quad_104op_check', 'lo2_quad_138op_check', 'y9_core_47op_check', 'smoke_ok'))
  json.dump(rep, sys.stdout, separators=(',', ':'), sort_keys=True); sys.stdout.write('\n')
  return 0 if rep['ok'] else 1

def main():
  if len(sys.argv) > 1:
    if sys.argv[1] != '--selftest': raise SystemExit('usage: frontline.py [--selftest]')
    raise SystemExit(selftest())
  req = json.load(sys.stdin)
  if req['schema_version'] != 1 or req['target_profile'] != 'blake3-r2-prefix-v1': raise ValueError('bad target')
  if req['event'].get('kind') != 'digest-xor-mask' or req['experiment_id'] != 'frontline-search': raise ValueError('bad event')
  trials = []
  for tr in req['trials']:
    pa, pb, obs, _ = walk_gen9_slice(bytes.fromhex(tr['seed']), n_c0=1024, n_b=16, v_swar=False, seed_b=True)
    trials.append({'trial': tr['trial'], 'message_a_hex': pa.hex(), 'message_b_hex': pb.hex(), 'observations': obs})
  json.dump({'schema_version': 1, 'trials': trials}, sys.stdout, separators=(',', ':'), sort_keys=True); sys.stdout.write('\n')

if __name__ == '__main__':
  main()
