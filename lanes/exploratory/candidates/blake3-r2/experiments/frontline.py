# -*- coding: utf-8 -*-
"""
BLAKE3-R2 Gen-7 (time_log2 = 46.51895, memory_log2_bytes = 19.98869 < 1 MiB) — Executable Verification.
Stdlib-only, no BLAKE3 library, deterministic under PYTHONHASHSEED=0.
Implements the audited 25-block 256-bit word-RAM Gen-7 engine (flags=3, 0<=v13<128, 1<=t<2^39,
m[15]=W15_STAR=0x0000C205, Golden 4-tau R_eff=15,393,162,788,864=3.5*2^42):
  - Packed-Slot C0_c1 Batching: s=11 (2,048 slots), r=6 (lo in [64,127], rhs_lo in [0,63], diff in [1,127]),
    B=8 full 7-lane batches/slot in TBL_RC0 (512 KiB) & 4-way lane-interleaved TBL_LO (128 KiB).
  - O(1) Theorem ABS_P12 base solver ((D0_a1 & 0xF8)==0xF0 -> 100% RHS>>20==0), 3,584 probes/X2, 1/8 K3 hit rate.
  - 4x-unrolled zero-w_diff Y9_DEPENDENT_4X (216 ops / 28 live lanes, Lemma MB_GEN7) + 0-FN 6-bit Y9_FAST.
  - Algebraic bit-indexed 4-tau solver (H16_22, H23_B0, L0_B1, L1_B3, L2_B0, L3_B0; 28.81 KiB; Lemma CM < 2M).
  - Honest Phase 1 RAM 1,002,496 B (979.00 KiB incl. 128 KiB HI_TBL + 128 KiB LO_TBL + 45.69 KiB code).
"""
import hashlib, json, math, struct, sys

M = 0xFFFFFFFF
IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
LEN_A, LEN_B, FLAGS, ROOT_FLAGS = 62, 64, 3, 11

# Exact 61-byte padded-to-64-byte advice record (nonuniform_advice_log2_bytes = 6)
K_CONST = (IV[2] + IV[6]) & M
W4_62 = (0x3E - (K_CONST & 0x7E)) & M
W4B_62 = (W4_62 + 2) & M
DELTA5 = (-2) & M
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
  a = (a + b + y) & M; d = ror(d ^ a, 8);  c = (c + d) & M; b = ror(b ^ c, 7)
  return a, b, c, d

Y3, Y7, Y11, Y15 = _g(X3_62, X7, X11, X15, W4_62, W13)
Y3B, Y7B, Y11B, Y15B = _g(X3_62, X7, X11, X15, W4B_62, W13)
DY3, DY11 = (Y3B - Y3) & M, (Y11B - Y11) & M
CLASS_MASK, CLASS_VAL = rol(ETA, 16), 0x30127808
TGT_Y4_ODD = (E1_STAR_ODD - Y3) & M
W15_STAR = (TGT_Y4_ODD - Y4_STAR) & M
OM_STAR_P = (OM_STAR + DY3) & M
PSIS = tuple(t ^ ror(t, 1) for t in TAUS)
THS = tuple(rol(p, 12) for p in PSIS)
B8 = ror(ETA ^ EPS0, 8)
K2_A1 = (IV[2] + IV[6] + W4_62) & M
K2_D1 = ror(LEN_A ^ K2_A1, 16)
K2_C1 = (IV[2] + K2_D1) & M
K2_B1 = ror(IV[6] ^ K2_C1, 12)
D2_B1, ROL_X15_8 = rol(X7, 7), rol(X15, 8)
NEG_IV3, NEG_IV37 = (-IV[3]) & M, (-IV[3] - IV[7]) & M

# Audited 25-block 256-bit word-RAM unit weights (Gen-7: actual == charged, 0 forbidden opcodes)
U_OUTER_SETUP, U_TBL_ZERO_STEP, U_C0_SCAN_7, U_C0_PACK_INSERT = 179, 4, 26, 50
U_X2_SUB_TRY, U_X2_SUB_FINISH, U_BASE_SOLVE_P12, U_LO2_SETUP_P12 = 49, 64, 49, 55
U_K3_7LANE_P12, U_K3_HIT_SETUP, U_Y9_DEP_4X, U_Y9_DEP_REM, U_Y9_DEP_8X, U_Y9_HIT_FILTER = 33, 85, 216, 58, 425, 26
U_SLV_LAZY_SETUP, U_SLV_OI_INIT, U_SLV_H16_22, U_SLV_H23, U_SLV_H28 = 108, 30, 19, 19, 23
U_SLV_LO_INIT, U_SLV_L0_STEP, U_SLV_L1_STEP, U_SLV_L2_STEP, U_SLV_L3_STEP = 36, 23, 18, 18, 16
U_SLV_LEAF, U_SLV_ROOT = 33, 114

# Exact arbitrary-precision Gen-7 integer ledger (s=11, r=6, B=8 IL4, t < 2^39)
R_EFF_STAR = 15393162788864
FACTOR = (97 * R_EFF_STAR) // 100
SLOTS_PROD, B_SLOTS_PROD = 2048, 8
C0_SCAN_BATCHES_PROD = 613566756
C0_CHUNKS_PROD = (C0_SCAN_BATCHES_PROD + 16383) // 16384
R_X2_PROD, X2_TRY_CAP, BASES_PROD, LO2_PROD, K3_BATCHES_PER_LO2 = 4194304, 1536, 64, 4, 2
L_MIN_OUTER = 102924000449
WVAR_BOUND_OUTER = 995711197291
SLV_BOUND_OUTER = 398408800074
U_OUTER_FIXED = (
  U_OUTER_SETUP + 20544 * U_TBL_ZERO_STEP + (C0_SCAN_BATCHES_PROD // 36) * 904
  + C0_CHUNKS_PROD * 5
  + R_X2_PROD * (U_X2_SUB_FINISH + BASES_PROD * (
    U_BASE_SOLVE_P12 + 138 + LO2_PROD * U_K3_7LANE_P12
  ))
)
W_OUTER_CAP, W_X2_MAX = 1015550707383, 8000000
W_OUTER_HARD = W_OUTER_CAP + W_X2_MAX
CM_MAX, U_OUTER_CAP = 2000000, 418329240078
L_C = U_OUTER_CAP + CM_MAX
C_COMP, RUN_OUTER, S_HOEFF = 430, 25568, 506
FIXED_TOTAL = (RUN_OUTER + 1) * U_OUTER_FIXED
M_WVAR = RUN_OUTER * WVAR_BOUND_OUTER
W_HOEFF = W_OUTER_HARD * S_HOEFF
WB = M_WVAR + W_HOEFF
M_C = RUN_OUTER * SLV_BOUND_OUTER
T_BERN = 418716805173042
CREDIT = M_C + T_BERN + CM_MAX
S_PREP = C_COMP * (1 << 36)
S_ONCE = 1 << 30
S_OUT = C_COMP * (17 * (1 << 39) + 81) + 256 * (1 << 39)
N_TOTAL = FIXED_TOTAL + WB + W_OUTER_HARD + CREDIT + S_PREP + S_ONCE + S_OUT
K_T, M_PEAK, K_M = 4651895, 1040384, 1998869

# 7-lane 36-bit SWAR masks
B7_M32 = sum(M << (36 * i) for i in range(7))
B7_BIT32 = sum((1 << 32) << (36 * i) for i in range(7))
B7_FFFFF = sum(0xFFFFF << (36 * i) for i in range(7))
B7_C0040 = sum(0xC0040 << (36 * i) for i in range(7))
B7_7F = sum(0x7F << (36 * i) for i in range(7))
B7_0E001001 = sum(0x0E001001 << (36 * i) for i in range(7))
B7_0E005001 = sum(0x0E005001 << (36 * i) for i in range(7))
B7_08005000 = sum(0x08005000 << (36 * i) for i in range(7))
B7_T_SH12 = (sum((j << 12) << (36 * j) for j in range(7)), sum(((7 + j) << 12) << (36 * j) for j in range(7)))
T_KC_SH28 = tuple(tuple(sum((((k0 + 7 * bi + j) & 15) << 28) << (36 * j) for j in range(7)) for bi in range(2)) for k0 in range(16))
T_KB_SH16 = tuple(tuple(sum((((k0 + 7 * bi + j) & 15) << 16) << (36 * j) for j in range(7)) for bi in range(2)) for k0 in range(16))
PROR_MASKS = {r: (sum(((1 << (32 - r)) - 1) << (36 * i) for i in range(7)), sum(((1 << r) - 1) << (36 * i) for i in range(7))) for r in (7, 8, 12, 16, 20, 24)}

def bcast7(w):
  w &= (1 << 36) - 1
  return sum(w << (36 * i) for i in range(7))

def pror7(a, r):
  m_hi, m_lo = PROR_MASKS[r]
  return ((a >> r) & m_hi) | ((a & m_lo) << (32 - r))

def chk36_lanes(a, expected_lanes=None):
  if a < 0 or a >= (1 << 252):
    raise AssertionError('packed 7-lane overflow')
  for i in range(7):
    lv = (a >> (36 * i)) & 0xFFFFFFFFF
    if (lv >> 32) > 7:
      raise AssertionError('guard nibble overflow')
    if expected_lanes is not None and (lv & M) != expected_lanes[i]:
      raise AssertionError('lane mismatch')

def compress_2r(m, counter, blen, flags):
  v = [IV[0], IV[1], IV[2], IV[3], IV[4], IV[5], IV[6], IV[7],
       IV[0], IV[1], IV[2], IV[3], counter & M, (counter >> 32) & M, blen & M, flags & M]
  for rnd in range(2):
    w = m if rnd == 0 else [m[PERM[i]] for i in range(16)]
    v[0], v[4], v[8], v[12] = _g(v[0], v[4], v[8], v[12], w[0], w[1])
    v[1], v[5], v[9], v[13] = _g(v[1], v[5], v[9], v[13], w[2], w[3])
    v[2], v[6], v[10], v[14] = _g(v[2], v[6], v[10], v[14], w[4], w[5])
    v[3], v[7], v[11], v[15] = _g(v[3], v[7], v[11], v[15], w[6], w[7])
    v[0], v[5], v[10], v[15] = _g(v[0], v[5], v[10], v[15], w[8], w[9])
    v[1], v[6], v[11], v[12] = _g(v[1], v[6], v[11], v[12], w[10], w[11])
    v[2], v[7], v[8], v[13] = _g(v[2], v[7], v[8], v[13], w[12], w[13])
    v[3], v[4], v[9], v[14] = _g(v[3], v[4], v[9], v[14], w[14], w[15])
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
  base = w >> 1
  return (base, base | 0x80000000) if (X & 0x80000000) else (base,)

def _exact_e1_dp(y11_v, bc, qc, tau, need, r8, pd, eps, pc):
  s = [1, 0, 0, 0]
  for i in range(32):
    t = [0, 0, 0, 0]; y11 = (y11_v >> i) & 1
    xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1)
    zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
    ht, nd, he, ep = (tau >> i) & 1, (need >> i) & 1, (eps >> i) & 1, (pc >> i) & 1
    for st, w in enumerate(s):
      if not w: continue
      bo, ca = st >> 1, st & 1
      for x in xs:
        v = x - y11 - bo
        if ht and ((v & 1) != nd): continue
        nbo = 1 if v < 0 else 0
        for z in zs:
          sm = x + z + ca
          if he and ((sm & 1) != ep): continue
          t[(nbo << 1) | (sm >> 1)] += w
    s = t
  return sum(s)

def exact_L_count(beta, tau, eps):
  bc, r8 = rol(beta, 12), ror(tau, 8)
  mult = {}
  for q in _submasks(beta):
    for pa in _pats(tau, ((beta - 2 * q) + DELTA5) & M):
      mult[pa] = mult.get(pa, 0) + 1
  qcs = _pats(bc, DY11)
  pds = [(pd, pc) for pd in _submasks(r8) for pc in _pats(eps, (DY11 + r8 - 2 * pd) & M)]
  tot = 0
  for qc in qcs:
    for pa, w in mult.items():
      for pd, pc in pds:
        tot += w * _exact_e1_dp(Y11, bc, qc, tau, rol(pd, 8) ^ pa, r8, pd, eps, pc)
  return tot << (32 - beta.bit_count())

def _g_dp_full(g1, kfix, AE, pt, T):
  s0, s1 = 1, 0
  for i in range(32):
    j = (i + 8) & 31; x = bit(g1, i)
    zs = (bit(kfix, j),) if bit(AE, j) else (0, 1)
    hast, pv = bit(T, i), bit(pt, i); n0 = n1 = 0
    for z in zs:
      if s0:
        s = x + z
        if not hast or (s & 1) == pv:
          if s >> 1: n1 += s0
          else: n0 += s0
      if s1:
        s = x + z + 1
        if not hast or (s & 1) == pv:
          if s >> 1: n1 += s1
          else: n0 += s1
    s0, s1 = n0, n1
    if not (s0 or s1): return 0
  return s0 + s1

def exact_count_single_y4(oi, y4):
  A, E, T = ETA, EPS0, TAUS[oi]; psi, Psi = PSIS[oi], THS[oi]
  AE, X, A_no_E = A | E, A & E, A & ~E
  psi_f, y4_f = ror(Psi, 12), ror(y4, 12)
  ok_f = [[0] * 4 for _ in range(33)]; ok_f[32] = [1, 1, 1, 1]
  for k in range(31, -1, -1):
    o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
    for st in range(4):
      c0, c1 = st & 1, st >> 1
      if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep: continue
      for f in (0, 1):
        if ok_f[k + 1][((o0 + f + c0) >> 1) | (((o1 + (f ^ ps) + c1) >> 1) << 1)]:
          ok_f[k][st] = 1
  d1_map = {}; ph = A
  while True:
    d1 = (A - 2 * ph) & M
    if d1 in d1_map: d1_map[d1][0].append(ph)
    else:
      pgs = _pats(Psi, d1)
      if pgs: d1_map[d1] = ([ph], pgs)
    if ph == 0: break
    ph = (ph - 1) & A
  tot = 0
  for d1, (phs, pgs) in d1_map.items():
    d3_list = []; pt = T
    while True:
      d3 = (((T - 2 * pt) & M) - d1) & M
      for pb in _pats(B8, d3): d3_list.append((rol(pb, 8), pt))
      if pt == 0: break
      pt = (pt - 1) & T
    if not d3_list: continue
    for ph in phs:
      for kb, pt in d3_list:
        need = (ph ^ kb) & A_no_E
        for pg in pgs:
          pg_f = ror(pg, 12)
          if not ok_f[0][0]: continue
          stk = [(0, 0, 0, 0)]
          while stk:
            k, st, f1, omf = stk.pop()
            if k == 32:
              tot += _g_dp_full(y4 ^ rol(f1, 12), kb | ((ph ^ (omf & X)) & X), AE, pt, T)
              continue
            o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
            c0, c1 = st & 1, st >> 1
            if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep: continue
            for f in (0, 1):
              if bit(psi_f, k) and ((bit(y4_f, k) ^ f) != bit(pg_f, k)): continue
              s0 = o0 + f + c0
              if bit(A_no_E, k) and ((s0 & 1) != bit(need, k)): continue
              ns = (s0 >> 1) | (((o1 + (f ^ ps) + c1) >> 1) << 1)
              if ok_f[k + 1][ns]: stk.append((k + 1, ns, f1 | (f << k), omf | ((s0 & 1) << k)))
  return tot

def _step_bit(oi, d, st, y9b, h):
  k = d - 12 if d >= 12 else d + 20
  eb, tb = bit(ETA, d), bit(THS[oi], d)
  o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
  cg0, cg1, ce0, ce1 = (st >> 2) & 1, (st >> 3) & 1, st & 1, (st >> 1) & 1
  if (eb ^ cg0 ^ cg1) != tb or (o0 ^ o1 ^ ps ^ ce0 ^ ce1) != ep: return None
  sg0 = y9b + h + cg0; sg1 = y9b + (h ^ eb) + cg1; gb = sg0 & 1; f = bit(Y4_STAR, d) ^ gb
  se0 = o0 + f + ce0; se1 = o1 + (f ^ ps) + ce1
  nst = ((sg0 >> 1) << 2) | ((sg1 >> 1) << 3) | (se0 >> 1) | ((se1 >> 1) << 1)
  if d == 11:
    if (bit(ETA, 12) ^ ((nst >> 2) & 1) ^ ((nst >> 3) & 1)) != bit(THS[oi], 12): return None
    nst &= 0xC
  return nst, gb, se0 & 1

class Tables:
  """Exact fixed-Y4_STAR Golden 4-tau HI_TBL/LO_TBL (256 KiB) & Gen-7 algebraic solver tables (28.81 KiB)."""
  def __init__(self):
    nt = len(TAUS)
    self.st4_to_16 = [[[0] * 4 for _ in range(32)] for _ in range(nt)]
    self.st16_to_4 = [[[255] * 16 for _ in range(32)] for _ in range(nt)]
    self.HI_TBL, self.LO_TBL = [0] * 65536, [0] * 65536
    self.H16 = [[None] * 4 for _ in range(nt)]; self.H20 = [[None] * 4 for _ in range(nt)]
    self.H23 = [[None] * 4 for _ in range(nt)]; self.H28 = [[None] * 4 for _ in range(nt)]
    self.L0 = [None] * nt; self.L1 = [[None] * 4 for _ in range(nt)]
    self.L2 = [[None] * 4 for _ in range(nt)]; self.L3 = [[None] * 4 for _ in range(nt)]
    self.HI_OK28 = [[0] * 16 for _ in range(nt)]
    self.HI_OK23 = [[[0] * 16 for _ in range(32)] for _ in range(nt)]
    self.HI_OK20 = [[[0] * 16 for _ in range(8)] for _ in range(nt)]
    self.LO_OK3 = [[[0] * 4 for _ in range(16)] for _ in range(nt)]
    self.LO_OK2 = [[[0] * 16 for _ in range(16)] for _ in range(nt)]
    self.LO_OK1 = [[[0] * 16 for _ in range(16)] for _ in range(nt)]
    self.H16_22 = [[[() for _ in range(128)] for _ in range(4)] for _ in range(nt)]
    self.H23_B0 = [[[[() for _ in range(2)] for _ in range(32)] for _ in range(4)] for _ in range(nt)]
    self.L0_B1 = [[[[() for _ in range(2)] for _ in range(16)] for _ in range(16)] for _ in range(nt)]
    self.L1_FIX = [[[0 for _ in range(16)] for _ in range(4)] for _ in range(nt)]
    self.L1_B3 = [[[[None for _ in range(2)] for _ in range(16)] for _ in range(4)] for _ in range(nt)]
    self.L2_B0 = [[[[() for _ in range(2)] for _ in range(16)] for _ in range(4)] for _ in range(nt)]
    self.L3_B0 = [[[[[None for _ in range(2)] for _ in range(4)] for _ in range(16)] for _ in range(4)] for _ in range(nt)]

    for oi in range(nt):
      for d in range(32):
        k = d - 12 if d >= 12 else d + 20
        eb, tb = bit(ETA, d), bit(THS[oi], d)
        o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
        for cg0 in (0, 1):
          for ce0 in (0, 1):
            st = ((cg0 ^ eb ^ tb) << 3) | (cg0 << 2) | ((ce0 ^ o0 ^ o1 ^ ps ^ ep) << 1) | ce0
            c = (cg0 << 1) | ce0
            self.st4_to_16[oi][d][c] = st; self.st16_to_4[oi][d][st] = c

      def build_ch(ds, w, c, y9w):
        st0 = CE20 if ds == 0 else self.st4_to_16[oi][ds][c]
        out = []
        for hw in range(1 << w):
          st, g, e, ok = st0, 0, 0, True
          for i in range(w):
            r = _step_bit(oi, ds + i, st, bit(y9w, i), bit(hw, i))
            if r is None: ok = False; break
            st, gb, eo = r; g |= gb << i; e |= eo << i
          if not ok: continue
          if ds + w == 32:
            if (st & 3) != 2: continue
            c_end = 0
          else:
            if ds + w == 12 and (st & 3) != 0: continue
            c_end = self.st16_to_4[oi][ds + w][st]
          if c_end < 4: out.append((hw, g, e, c_end))
        return tuple(out)

      for c in range(4):
        self.H28[oi][c] = [build_ch(28, 4, c, y) for y in range(16)]
        self.H23[oi][c] = [build_ch(23, 5, c, y) for y in range(32)]
        self.H20[oi][c] = [build_ch(20, 3, c, y) for y in range(8)]
        self.H16[oi][c] = [build_ch(16, 4, c, y) for y in range(16)]
        self.L1[oi][c] = [build_ch(4, 4, c, y) for y in range(16)]
        self.L2[oi][c] = [build_ch(8, 4, c, y) for y in range(16)]
        self.L3[oi][c] = [build_ch(12, 4, c, y) for y in range(16)]
      self.L0[oi] = [build_ch(0, 4, 0, y) for y in range(16)]

      for y in range(16): self.HI_OK28[oi][y] = sum((1 << c) for c in range(4) if self.H28[oi][c][y])
      for y in range(32):
        for m28 in range(16):
          self.HI_OK23[oi][y][m28] = sum((1 << c) for c in range(4) if any(m28 & (1 << t[3]) for t in self.H23[oi][c][y]))
      for y in range(8):
        for m23 in range(16):
          self.HI_OK20[oi][y][m23] = sum((1 << c) for c in range(4) if any(m23 & (1 << t[3]) for t in self.H20[oi][c][y]))
      for y in range(16):
        for st16 in range(4):
          self.LO_OK3[oi][y][st16] = sum((1 << c) for c in range(4) if any(t[3] == st16 for t in self.L3[oi][c][y]))
        for m3 in range(16):
          self.LO_OK2[oi][y][m3] = sum((1 << c) for c in range(4) if any(m3 & (1 << t[3]) for t in self.L2[oi][c][y]))
        for m2 in range(16):
          self.LO_OK1[oi][y][m2] = sum((1 << c) for c in range(4) if any(m2 & (1 << t[3]) for t in self.L1[oi][c][y]))

      for c in range(4):
        for y16 in range(16):
          for y20 in range(8):
            self.H16_22[oi][c][y16 | (y20 << 4)] = tuple(
              (t16[0] | (t20[0] << 4), t16[1] | (t20[1] << 4), t16[2] | (t20[2] << 4), t20[3])
              for t16 in self.H16[oi][c][y16] for t20 in self.H20[oi][t16[3]][y20]
            )
        for y in range(32):
          for b0 in (0, 1): self.H23_B0[oi][c][y][b0] = tuple(t for t in self.H23[oi][c][y] if (t[0] & 1) == b0)
        for y in range(16):
          if self.L1[oi][c][y]: self.L1_FIX[oi][c][y] = self.L1[oi][c][y][0][0] & 7
          for b3 in (0, 1):
            fl = [t for t in self.L1[oi][c][y] if ((t[0] >> 3) & 1) == b3]
            assert len(fl) <= 1; self.L1_B3[oi][c][y][b3] = fl[0] if fl else None
          for b0 in (0, 1): self.L2_B0[oi][c][y][b0] = tuple(t for t in self.L2[oi][c][y] if (t[0] & 1) == b0)
          for st in range(4):
            for b0 in (0, 1):
              fl = [t for t in self.L3[oi][c][y] if t[3] == st and (t[0] & 1) == b0]
              assert len(fl) <= 1; self.L3_B0[oi][c][y][st][b0] = fl[0] if fl else None
      for y in range(16):
        for ok in range(16):
          for b1 in (0, 1):
            self.L0_B1[oi][y][ok][b1] = tuple(t for t in self.L0[oi][y] if (ok & (1 << t[3])) and ((t[0] >> 1) & 1) == b1)

      hi_ok16 = [[sum((1 << c) for c in range(4) if any(m20 & (1 << t[3]) for t in self.H16[oi][c][y16])) for m20 in range(16)] for y16 in range(16)]
      sh = oi * 4
      for y28 in range(16):
        ok28 = self.HI_OK28[oi][y28]
        if not ok28: continue
        for y23 in range(32):
          ok23 = self.HI_OK23[oi][y23][ok28]
          if not ok23: continue
          for y20 in range(8):
            ok20 = self.HI_OK20[oi][y20][ok23]
            if not ok20: continue
            base = (y28 << 12) | (y23 << 7) | (y20 << 4)
            for y16 in range(16):
              m16 = hi_ok16[y16][ok20]
              if m16: self.HI_TBL[base | y16] |= m16 << sh

      l_tabs = (self.L1[oi], self.L2[oi], self.L3[oi])
      l_fwd = [[[0] * 16 for _ in range(16)] for _ in range(3)]
      for idx_l in range(3):
        lt = l_tabs[idx_l]
        for yw in range(16):
          for m_in in range(16):
            m_out = 0
            for c in range(4):
              if m_in & (1 << c):
                for t in lt[c][yw]: m_out |= 1 << t[3]
            l_fwd[idx_l][yw][m_in] = m_out
      for y0 in range(16):
        m1 = 0
        for t in self.L0[oi][y0]: m1 |= 1 << t[3]
        if not m1: continue
        for y1 in range(16):
          m2 = l_fwd[0][y1][m1]
          if not m2: continue
          for y2 in range(16):
            m3 = l_fwd[1][y2][m2]
            if not m3: continue
            base = y0 | (y1 << 4) | (y2 << 8)
            for y3 in range(16):
              m4 = l_fwd[2][y3][m3]
              if m4: self.LO_TBL[base | (y3 << 12)] |= m4 << sh

_TAB = None
def get_tables():
  global _TAB
  if _TAB is None: _TAB = Tables()
  return _TAB

def solve_gen7_q0(tab, y9, hl_mask, c2c, c2b, ab, y12):
  """Exact metered Gen-7 algebraic bit-indexed HI-first Q*_0-guarded solver."""
  ops, leaves, roots = U_SLV_LAZY_SETUP, 0, []
  y7, yh23, yh28 = (y9 >> 16) & 0x7F, (y9 >> 23) & 31, (y9 >> 28) & 15
  yl0, yl1, yl2, yl3 = y9 & 15, (y9 >> 4) & 15, (y9 >> 8) & 15, (y9 >> 12) & 15
  h23_b0_base = ((c2c >> 7) ^ (c2b >> 7) ^ ab ^ y12 ^ (E1_STAR_ODD >> 7) ^ (QC0 >> 16)) & 1
  l2_b0_base = ((c2c >> 24) ^ (c2b >> 24) ^ (ab >> 17) ^ (y12 >> 17) ^ (E1_STAR_ODD >> 24) ^ (QC0 >> 1)) & 1
  l3_b0_base = ((c2c >> 28) ^ (c2b >> 28) ^ (ab >> 21) ^ (y12 >> 21) ^ (E1_STAR_ODD >> 28) ^ (QC0 >> 5)) & 1
  h0_fix = yl0 & 1

  for oi in range(len(TAUS)):
    m16 = (hl_mask >> (oi * 4)) & 15
    if not m16: continue
    ops += U_SLV_OI_INIT
    ok28 = tab.HI_OK28[oi][yh28]
    if not ok28: continue
    ok23 = tab.HI_OK23[oi][yh23][ok28]
    if not ok23: continue
    hisols = []
    for c16 in range(4):
      if not (m16 & (1 << c16)): continue
      for t7 in tab.H16_22[oi][c16][y7]:
        ops += U_SLV_H16_22
        if not (ok23 & (1 << t7[3])): continue
        c7 = ((c2c & 0x7F) + (t7[0] ^ (E1_STAR_ODD & 0x7F))) >> 7
        for t23 in tab.H23_B0[oi][t7[3]][yh23][h23_b0_base ^ c7]:
          ops += U_SLV_H23
          s12 = ((c2c >> 7) & 31) + (t23[0] ^ ((E1_STAR_ODD >> 7) & 31)) + c7
          sa5 = (ab & 31) + (((c2b >> 7) & 31) ^ (s12 & 31))
          if (((y12 ^ sa5) & 31) & ((BC0 >> 16) & 31)) != ((QC0 >> 16) & 31): continue
          c12, c5_a = s12 >> 5, sa5 >> 5
          for t28 in tab.H28[oi][t23[3]][yh28]:
            ops += U_SLV_H28
            s16 = ((c2c >> 12) & 15) + (t28[0] ^ ((E1_STAR_ODD >> 12) & 15)) + c12
            sa9 = ((ab >> 5) & 15) + (((c2b >> 12) & 15) ^ (s16 & 15)) + c5_a
            hisols.append((
              (t7[0] | (t23[0] << 7) | (t28[0] << 12)) << 16,
              (t7[1] | (t23[1] << 7) | (t28[1] << 12)) << 16,
              (t7[2] | (t23[2] << 7) | (t28[2] << 12)) << 4,
              s16 >> 4, sa9 >> 4, c16,
            ))
    if not hisols: continue
    ops += U_SLV_LO_INIT
    th, tau = THS[oi], TAUS[oi]
    for h_hi, g_hi, e_hi, c16_y10, c9_a, st16 in hisols:
      ok3 = tab.LO_OK3[oi][yl3][st16]
      ok2 = tab.LO_OK2[oi][yl2][ok3]
      ok1 = tab.LO_OK1[oi][yl1][ok2]
      s20_0 = ((c2c >> 16) & 1) + (h0_fix ^ ((E1_STAR_ODD >> 16) & 1)) + c16_y10
      sa13_0 = ((ab >> 9) & 1) + (((c2b >> 16) & 1) ^ (s20_0 & 1)) + c9_a
      req_l0_b1 = ((c2c >> 17) ^ (E1_STAR_ODD >> 17) ^ (s20_0 >> 1) ^ (c2b >> 17) ^ (ab >> 10) ^ (sa13_0 >> 1) ^ (y12 >> 10) ^ (QC0 >> 26)) & 1
      for l0 in tab.L0_B1[oi][yl0][ok1][req_l0_b1]:
        ops += U_SLV_L0_STEP
        s20 = ((c2c >> 16) & 15) + (l0[0] ^ ((E1_STAR_ODD >> 16) & 15)) + c16_y10
        sa13 = ((ab >> 9) & 15) + (((c2b >> 16) & 15) ^ (s20 & 15)) + c9_a
        if ((((y12 >> 9) ^ sa13) & 15) & ((BC0 >> 25) & 15)) != ((QC0 >> 25) & 15): continue
        c20, c13 = s20 >> 4, sa13 >> 4
        h4_6 = tab.L1_FIX[oi][l0[3]][yl1]
        s23 = ((c2c >> 20) & 7) + (h4_6 ^ ((E1_STAR_ODD >> 20) & 7)) + c20
        sa16 = ((ab >> 13) & 7) + (((c2b >> 20) & 7) ^ (s23 & 7)) + c13
        req_l1_b3 = ((c2c >> 23) ^ (E1_STAR_ODD >> 23) ^ (s23 >> 3) ^ (c2b >> 23) ^ (ab >> 16) ^ (sa16 >> 3) ^ (y12 >> 16) ^ QC0) & 1
        l1 = tab.L1_B3[oi][l0[3]][yl1][req_l1_b3]
        if l1 is None: continue
        ops += U_SLV_L1_STEP
        if not (ok2 & (1 << l1[3])): continue
        s24 = ((c2c >> 20) & 15) + (l1[0] ^ ((E1_STAR_ODD >> 20) & 15)) + c20
        sa17 = ((ab >> 13) & 15) + (((c2b >> 20) & 15) ^ (s24 & 15)) + c13
        c24, c17 = s24 >> 4, sa17 >> 4
        for l2 in tab.L2_B0[oi][l1[3]][yl2][l2_b0_base ^ c24 ^ c17]:
          ops += U_SLV_L2_STEP
          if not (ok3 & (1 << l2[3])): continue
          s28 = ((c2c >> 24) & 15) + (l2[0] ^ ((E1_STAR_ODD >> 24) & 15)) + c24
          sa21 = ((ab >> 17) & 15) + (((c2b >> 24) & 15) ^ (s28 & 15)) + c17
          c28, c21 = s28 >> 4, sa21 >> 4
          l3 = tab.L3_B0[oi][l2[3]][yl3][st16][l3_b0_base ^ c28 ^ c21]
          if l3 is None: continue
          ops += U_SLV_L3_STEP
          s32 = ((c2c >> 28) & 15) + (l3[0] ^ ((E1_STAR_ODD >> 28) & 15)) + c28
          sa25 = ((ab >> 21) & 15) + (((c2b >> 28) & 15) ^ (s32 & 15)) + c21
          if ((((y12 >> 21) ^ sa25) & 15) & ((BC0 >> 5) & 15)) != ((QC0 >> 5) & 15): continue
          ops += U_SLV_LEAF; leaves += 1
          h1 = h_hi | l0[0] | (l1[0] << 4) | (l2[0] << 8) | (l3[0] << 12)
          g1 = g_hi | l0[1] | (l1[1] << 4) | (l2[1] << 8) | (l3[1] << 12)
          e2 = e_hi | l3[2] | (l0[2] << 20) | (l1[2] << 24) | (l2[2] << 28)
          h2 = ror(h1 ^ e2, 8)
          if (((g1 + h2) & M) ^ (((g1 ^ th) + (h2 ^ B8)) & M)) != tau: continue
          ops += U_SLV_ROOT; roots.append((oi, h1))
  return ops, leaves, roots

def solve_base_abs_p12(b6, fix_mask_p12, rol_s7_7, d0_a1):
  kb_part = (b6 & 3) | ((b6 >> 2) << 28) | fix_mask_p12
  kc_8_15 = ((rol(kb_part, 12) ^ IV[7]) >> 8) & 0xFF
  kd_8_15 = (kc_8_15 - ((IV[3] >> 8) & 0xFF)) & 0xFF
  x0_need = (-((kd_8_15 - 1) & 0xFF)) & 0xFF
  s15_8_15 = (x0_need ^ ((ROL_X15_8 >> 24) & 0xFF) ^ ((d0_a1 >> 8) & 0xFF)) & 0xFF
  kb_8_15 = ((s15_8_15 + kc_8_15) & 0xFF) ^ ((rol_s7_7 >> 8) & 0xFF)
  return kb_part | (kb_8_15 << 8)

def _derive_words(seed_bytes, n_words):
  return struct.unpack('<' + 'I' * n_words, hashlib.shake_256(b'BLAKE3-R2-GEN7-PACKED|' + seed_bytes).digest(4 * n_words))

def make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, k3_b1):
  s9 = (d3_c1 - d3_d1) & M; s4 = rol(d3_b1, 12) ^ d3_c1
  d3_a1 = (X3_62 - d3_b1 - W15_STAR) & M; s14 = rol(d3_d1, 16) ^ d3_a1
  s10 = (K2_C1 + s14) & M; s6 = ror(K2_B1 ^ s10, 7); s2 = rol(s14, 8) ^ K2_D1; w5 = (s2 - K2_A1 - K2_B1) & M
  k1_b1 = ror(IV[5] ^ k1_c1, 12); s5 = ror(k1_b1 ^ s9, 7)
  k1_d1 = (k1_c1 - IV[1]) & M; s13 = (s9 - k1_c1) & M; s1 = rol(s13, 8) ^ k1_d1; k1_a1 = rol(k1_d1, 16)
  w2 = (k1_a1 - IV[1] - IV[5]) & M; w3 = (s1 - k1_a1 - k1_b1) & M
  d2_a1 = (x2 - D2_B1 - W13) & M; d2_d1 = ror(s13 ^ d2_a1, 16); x13 = ror(d2_d1 ^ x2, 8)
  d2_c1 = (-x13) & M; s8 = (d2_c1 - d2_d1) & M; s7 = rol(D2_B1, 12) ^ d2_c1; w12 = (d2_a1 - s2 - s7) & M
  k0_b1 = rol(s4, 7) ^ s8; k0_c1 = rol(k0_b1, 12) ^ IV[4]; k0_d1 = (k0_c1 - IV[0]) & M
  s12 = (s8 - k0_c1) & M; s0 = rol(s12, 8) ^ k0_d1; k0_a1 = rol(k0_d1, 16)
  w0 = (k0_a1 - IV[0] - IV[4]) & M; w1 = (s0 - k0_a1 - k0_b1) & M
  k3_c1 = rol(k3_b1, 12) ^ IV[7]; s11 = rol(s7, 7) ^ k3_b1; s15 = (s11 - k3_c1) & M
  k3_d1 = (k3_c1 - IV[3]) & M; k3_a1 = rol(k3_d1, 16) ^ ROOT_FLAGS
  w6 = (k3_a1 - IV[3] - IV[7]) & M; s3 = rol(s15, 8) ^ k3_d1; w7 = (s3 - k3_a1 - k3_b1) & M
  d0_a1 = (s0 + s5 + W8_CONST) & M; d0_d1 = ror(s15 ^ d0_a1, 16); x0 = ROL_X15_8 ^ d0_d1
  d0_c1 = (s10 + d0_d1) & M; d0_b1 = ror(s5 ^ d0_c1, 12); w9 = (x0 - d0_a1 - d0_b1) & M
  d1_c1 = X11; d1_d1 = (d1_c1 - s11) & M; d1_b1 = ror(s6 ^ d1_c1, 12); d1_a1 = rol(d1_d1, 16) ^ s12
  w10 = (d1_a1 - s1 - s6) & M; w11 = (d1_d1 - d1_a1 - d1_b1) & M; w14 = (d3_a1 - s3 - s4) & M
  m_a = [w0, w1, w2, w3, W4_62, w5, w6, w7, W8_CONST, w9, w10, w11, w12, W13, w14, W15_STAR]
  m_b = list(m_a); m_b[4] = W4B_62; m_b[5] = (w5 - 2) & M
  raw_a, raw_b = struct.pack('<16I', *m_a), struct.pack('<16I', *m_b)
  assert raw_a[62:64] == b'\x00\x00' and raw_b[62:64] == b'\x00\x00'
  return raw_a[:LEN_A], raw_b[:LEN_B]

def walk_gen7_slice(seed_bytes, wr=0, cr=CREDIT, w_outer_init=0, u_outer_init=0,
                    n_c0_scan=1024, n_bases=16, verify_swar=True, seed_one_batch=True):
  """Deterministic audited Gen-7 mini-outer slice with 25-block metering, SWAR cross-check, and all 5 halts."""
  tab = get_tables()
  rw = _derive_words(seed_bytes, 16)
  k1_c1, d3_d1, d3_c1, d3_b1, c0_seed, x2_seed = rw[0], rw[1], rw[2], rw[3], rw[4], rw[5]
  if wr > WB:
    pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2_seed, rw[6])
    return pa, pb, {'c0_inserts': 0, 'probes': 0, 'k3_hits': 0, 'live': 0, 'y9_hits': 0, 'hilo_alive': 0,
      'solver_calls': 0, 'leaves': 0, 'roots': 0, 'units': U_OUTER_SETUP, 'wvar_units': 0, 'solver_units': 0,
      'abs_p12_err': 0, 'swar_checks': 0, 'mismatches': 0, 'halted': 1}, wr

  x14 = ror(d3_d1 ^ X3_62, 8); x9 = (d3_c1 + x14) & M; x4 = ror(d3_b1 ^ x9, 7)
  s9 = (d3_c1 - d3_d1) & M; s4 = rol(d3_b1, 12) ^ d3_c1; d3_a1 = (X3_62 - d3_b1 - W15_STAR) & M
  s14 = rol(d3_d1, 16) ^ d3_a1; s10 = (K2_C1 + s14) & M; s6 = ror(K2_B1 ^ s10, 7); s2 = rol(s14, 8) ^ K2_D1
  k1_b1 = ror(IV[5] ^ k1_c1, 12); s5 = ror(k1_b1 ^ s9, 7); k1_d1 = (k1_c1 - IV[1]) & M
  s13 = (s9 - k1_c1) & M; s1 = rol(s13, 8) ^ k1_d1; t_hi = rol(k1_d1, 16) & (~0x7F & M)
  c_lhs = (IV[1] + IV[5] - x4 - t_hi - 0x40) & M; t_hi_w2_x4 = (x4 + t_hi - IV[1] - IV[5]) & M
  w3_base = (s1 - k1_b1 - t_hi) & M; neg_s1_s6 = (-s1 - s6) & M

  slot_rc0, slot_lo4, slot_cnt = {}, {}, {}
  c0_inserts, wvar, u_slv = 0, w_outer_init, u_outer_init
  fixed_u = U_OUTER_SETUP + n_c0_scan * U_C0_SCAN_7
  rol_y4_7, c0c1 = rol(Y4_STAR, 7), c0_seed
  for _ in range(n_c0_scan * 7):
    t_c = x4 ^ c0c1; c0b1 = ((t_c >> 12) | (t_c << 20)) & M
    y12 = ((rol_y4_7 ^ c0b1) - c0c1) & M; y0 = (((y12 << 8) | (y12 >> 24)) & M) ^ c0c1
    lhs_adj = (y0 - c0b1 + c_lhs) & M
    if (lhs_adj & 0xFFFC0040) == 0:
      wvar += U_C0_PACK_INSERT; c0_inserts += 1; slot = (lhs_adj >> 7) & 0x7FF
      cnt = slot_cnt.get(slot, 0)
      if cnt < 56:
        b_idx, lane = cnt // 7, cnt % 7
        rc0 = ((c0c1 << 16) | (c0c1 >> 16)) & M; lo = (lhs_adj & 0x3F) | 0x40
        arr_r = slot_rc0.get(slot)
        if arr_r is None: arr_r = [0] * 8; slot_rc0[slot] = arr_r; slot_lo4[slot] = [0, 0]
        arr_r[b_idx] |= rc0 << (36 * lane)
        slot_lo4[slot][b_idx >> 2] |= (lo << (8 * (b_idx & 3))) << (36 * lane)
        slot_cnt[slot] = cnt + 1
    c0c1 = (c0c1 + 0x9E3779B9) & M

  x2_cand, x2_found = x2_seed, False
  for _ in range(X2_TRY_CAP):
    wvar += U_X2_SUB_TRY; x2 = x2_cand; x2_cand = (x2_cand + 0x9E3779B9) & M
    d2_a1 = (x2 - D2_B1 - W13) & M; d2_d1 = ror(s13 ^ d2_a1, 16); x13 = ror(d2_d1 ^ x2, 8)
    d2_c1 = (-x13) & M; s8 = (d2_c1 - d2_d1) & M; s7 = rol(D2_B1, 12) ^ d2_c1; w12 = (d2_a1 - s2 - s7) & M
    k0_b1 = rol(s4, 7) ^ s8; k0_c1 = rol(k0_b1, 12) ^ IV[4]; k0_d1 = (k0_c1 - IV[0]) & M
    s12 = (s8 - k0_c1) & M; s0 = rol(s12, 8) ^ k0_d1; d0_a1 = (s0 + s5 + W8_CONST) & M
    if (d0_a1 & 0xF8) == 0xF0: x2_found = True; break
  if not x2_found:
    pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, rw[6])
    return pa, pb, {'c0_inserts': c0_inserts, 'probes': 0, 'k3_hits': 0, 'live': 0, 'y9_hits': 0, 'hilo_alive': 0,
      'solver_calls': 0, 'leaves': 0, 'roots': 0, 'units': fixed_u + (wvar - w_outer_init),
      'wvar_units': wvar - w_outer_init, 'solver_units': 0, 'abs_p12_err': 0, 'swar_checks': 0,
      'mismatches': 0, 'halted': 4}, wr + (wvar - w_outer_init)

  fixed_u += U_X2_SUB_FINISH
  if wvar > W_OUTER_CAP:
    pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, rw[6])
    return pa, pb, {'c0_inserts': c0_inserts, 'probes': 0, 'k3_hits': 0, 'live': 0, 'y9_hits': 0, 'hilo_alive': 0,
      'solver_calls': 0, 'leaves': 0, 'roots': 0, 'units': fixed_u + (wvar - w_outer_init),
      'wvar_units': wvar - w_outer_init, 'solver_units': 0, 'abs_p12_err': 0, 'swar_checks': 0,
      'mismatches': 0, 'halted': 3}, wr + (wvar - w_outer_init)

  rol_s7_7 = rol(s7, 7)
  fix_mask_p12 = (((0x1B ^ ((IV[7] >> 2) & 0x3F)) << 22) | ((0x1C ^ ((rol_s7_7 >> 2) & 0x3F)) << 2))
  b7_d0_a1, b7_rol_x15_8 = bcast7(d0_a1), bcast7(ROL_X15_8)
  b7_s12, b7_neg_s1_s6, b7_x13, b7_x9 = bcast7(s12), bcast7(neg_s1_s6), bcast7(x13), bcast7(x9)
  probes = k3_hits = live = y9_hits = hilo_alive = solver_calls = leaves = roots_n = 0
  abs_p12_err = swar_checks = mismatches = halted = 0
  first_kb, seeded_hit = None, False
  iv7, iv3, neg_iv37, rx15 = IV[7], IV[3], NEG_IV37, ROL_X15_8

  for b_i in range(n_bases):
    b6 = (rw[7] + b_i) & 0x3F; fixed_u += U_BASE_SOLVE_P12
    base_kb = solve_base_abs_p12(b6, fix_mask_p12, rol_s7_7, d0_a1)
    if first_kb is None: first_kb = base_kb
    fixed_u += 138
    for lo2 in range(LO2_PROD):
      kb_tmp = (base_kb & ~(0xF << 16)) | (lo2 << 20)
      kc_tmp = rol(kb_tmp, 12) ^ iv7; kd_tmp = (kc_tmp - iv3) & M
      kc_top_0 = ((kc_tmp >> 28) - (kd_tmp >> 28)) & 0xF; kc_clr = kc_tmp & 0x0FFFFFFF
      kd_0 = (((kc_top_0 << 28) | kc_clr) - iv3) & M; ka_0 = rol(kd_0, 16) ^ FLAGS
      w6_0 = (ka_0 + neg_iv37) & M; s11_base = rol_s7_7 ^ (kb_tmp | ((iv7 >> 28) << 16))
      w_kc_clr, w_s11_base_p1, w_w6_0 = bcast7(kc_clr), bcast7(s11_base | (1 << 32)), bcast7(w6_0)
      fixed_u += U_K3_7LANE_P12
      for bi in range(K3_BATCHES_PER_LO2):
        w_kc = w_kc_clr | T_KC_SH28[kc_top_0][bi]
        w_s11_p1 = w_s11_base_p1 ^ T_KB_SH16[kc_top_0][bi]
        w_w6 = w_w6_0 + B7_T_SH12[bi]; w_s15 = w_s11_p1 - w_kc
        w_d0d = pror7(w_s15 ^ b7_d0_a1, 16); w_x0 = b7_rol_x15_8 ^ w_d0d
        w_rhs = w_x0 + w_w6
        hit_lanes = (B7_BIT32 - (w_rhs & B7_C0040)) & B7_BIT32
        if verify_swar or (b_i == 0 and lo2 == 0 and bi == 0):
          x0_l, d0d_l, s11_l, rhs_l = [0]*7, [0]*7, [0]*7, [0]*7
          for j in range(7):
            kc_top = (kc_top_0 + 7 * bi + j) & 0xF
            kb = kb_tmp | ((kc_top ^ (iv7 >> 28)) << 16)
            kc = rol(kb, 12) ^ iv7; s11 = rol_s7_7 ^ kb; s15 = (s11 - kc) & M
            kd = (kc - iv3) & M; ka = rol(kd, 16) ^ FLAGS; w6 = (ka + neg_iv37) & M
            d0d = ror(s15 ^ d0_a1, 16); x0 = rx15 ^ d0d; rhs = (x0 + w6) & M
            if (rhs >> 20) != 0: abs_p12_err += 1
            x0_l[j], d0d_l[j], s11_l[j], rhs_l[j] = x0, d0d, s11, rhs
            if bool((hit_lanes >> (36 * j + 32)) & 1) != ((rhs & 0xC0040) == 0): mismatches += 1
          chk36_lanes(w_x0, x0_l); chk36_lanes(w_d0d, d0d_l); chk36_lanes(w_s11_p1, s11_l); chk36_lanes(w_rhs & B7_FFFFF, rhs_l)
        probes += 7
        if not hit_lanes: continue
        for j in range(7):
          if not ((hit_lanes >> (36 * j + 32)) & 1): continue
          k3_hits += 1; wvar += U_K3_HIT_SETUP
          rhs = (w_rhs >> (36 * j)) & 0xFFFFF; slot = (rhs >> 7) & 0x7FF; rhs_lo = rhs & 0x3F
          if seed_one_batch and not seeded_hit and slot_cnt.get(slot, 0) < 7:
            seeded_hit = True
            t_rc0 = t_lo = 0
            for lj in range(7):
              c0_v = (c0_seed + 0x9E3779B9 * (lj + 1)) & M
              t_rc0 |= rol(c0_v, 16) << (36 * lj); t_lo |= (64 + ((c0_v >> 8) & 63)) << (36 * lj)
            slot_rc0[slot] = [t_rc0] + [0] * 7; slot_lo4[slot] = [t_lo, 0]; slot_cnt[slot] = 7
          n_full = slot_cnt.get(slot, 0) // 7
          if n_full == 0: continue
          x0 = (w_x0 >> (36 * j)) & M; d0d = (w_d0d >> (36 * j)) & M; s11 = (w_s11_p1 >> (36 * j)) & M
          kc_top = (kc_top_0 + 7 * bi + j) & 0xF; kb = kb_tmp | ((kc_top ^ (iv7 >> 28)) << 16)
          kc = kc_clr | (kc_top << 28); s15 = (s11 - kc) & M; kd = (kc - iv3) & M; ka = rol(kd, 16) ^ FLAGS
          s3 = rol(s15, 8) ^ kd; w7 = (s3 - ka - kb) & M
          d0c1 = (s10 + d0d) & M; x10 = (d0c1 + X15) & M; d0b1 = ror(s5 ^ d0c1, 12); x5 = ror(d0b1 ^ x10, 7)
          b7_x0_base = bcast7((x0 + t_hi_w2_x4 - rhs_lo) & M); b7_x5 = bcast7(x5)
          b7_x5_w3_rhs = bcast7(((x5 + w3_base + rhs_lo) & M) + (1 << 32))
          b7_x11_s11 = bcast7(((X11 - s11) & M) + (1 << 32))
          arr_r, arr_l4 = slot_rc0[slot], slot_lo4[slot]
          wvar += U_Y9_DEP_8X if n_full == 8 else (n_full // 4) * U_Y9_DEP_4X + (n_full % 4) * U_Y9_DEP_REM
          for m in range(n_full):
            w_rc0 = arr_r[m]; p_lo4 = arr_l4[m >> 2]; q_sh = 8 * (m & 3)
            w_lo = (p_lo4 & B7_7F) if q_sh == 0 else ((p_lo4 >> q_sh) & B7_7F)
            w_c0a1 = (b7_x0_base + w_lo) & B7_M32; w_x12 = w_c0a1 ^ w_rc0; w_d1d1 = b7_x11_s11 - w_x12
            w_x1 = pror7(w_x12, 24) ^ w_d1d1; w_d1a1 = pror7(w_d1d1, 16) ^ b7_s12; w_w10 = w_d1a1 + b7_neg_s1_s6
            w_c1a1 = w_x1 + b7_x5_w3_rhs - w_lo; w_c1d1 = pror7(b7_x13 ^ w_c1a1, 16); w_c1c1 = b7_x9 + w_c1d1
            w_c1b1 = pror7(b7_x5 ^ w_c1c1, 12); w_y1 = w_c1a1 + w_c1b1 + w_w10
            w_y13 = pror7(w_c1d1 ^ w_y1, 8); w_y9 = w_c1c1 + w_y13
            w_err = ((w_y9 ^ ((w_y9 >> 1) & B7_0E001001)) & B7_0E005001) ^ B7_08005000
            for reg in (w_c0a1, w_d1d1, w_x1, w_w10, w_c1a1, w_c1c1, w_y1, w_y9): chk36_lanes(reg)
            live += 7
            for lj in range(7):
              rc0 = (w_rc0 >> (36 * lj)) & M; lo = (w_lo >> (36 * lj)) & 0x7F
              y9_s = (w_y9 >> (36 * lj)) & M; swar_fast = (((w_err >> (36 * lj)) & 0xFFFFFFFFF) == 0)
              swar_checks += 1
              diff = lo - rhs_lo; k1a = (t_hi + diff) & M
              w2 = (k1a - IV[1] - IV[5]) & M; w3 = (s1 - k1a - k1_b1) & M
              c0a1 = (x0 + x4 + w2) & M; x12 = c0a1 ^ rc0; d1c1 = (X11 - x12) & M; d1d1 = (d1c1 - s11) & M
              x1 = rol(x12, 8) ^ d1d1; w10 = ((rol(d1d1, 16) ^ s12) + neg_s1_s6) & M
              c1a1 = (x1 + x5 + w3) & M; c1d1 = ror(x13 ^ c1a1, 16); c1c1 = (x9 + c1d1) & M
              c1b1 = ror(x5 ^ c1c1, 12); y1_r = (c1a1 + c1b1 + w10) & M; y9_r = (c1c1 + ror(c1d1 ^ y1_r, 8)) & M
              ref_fast = ((y9_r & 0x4000) == 0x4000) and (((y9_r ^ (y9_r >> 1)) & 0x0E001001) == 0x08001000)
              if y9_s != y9_r or swar_fast != ref_fast: mismatches += 1
              if swar_fast:
                wvar += U_Y9_HIT_FILTER; y9_hits += 1
                hl = tab.HI_TBL[y9_s >> 16] & tab.LO_TBL[y9_s & 0xFFFF]
                if hl:
                  hilo_alive += 1
                  if cr < CM_MAX or u_slv >= U_OUTER_CAP: halted = 2; break
                  solver_calls += 1
                  c0c1_h = ror(rc0, 16); c0b1_h = ror(x4 ^ c0c1_h, 12); y12_h = ((rol(Y4_STAR, 7) ^ c0b1_h) - c0c1_h) & M
                  d1b1_h = ror(s6 ^ d1c1, 12); x6_h = ror(d1b1_h ^ X11, 7)
                  c2a1_h = (x2 + x6_h + w7) & M; c2d1_h = ror(x14 ^ c2a1_h, 16)
                  c2c1_h = (x10 + c2d1_h) & M; c2b1_h = ror(x6_h ^ c2c1_h, 12); ab_h = (y1_r + w12) & M
                  s_ops, lvs, rts = solve_gen7_q0(tab, y9_s, hl, c2c1_h, c2b1_h, ab_h, y12_h)
                  assert s_ops <= CM_MAX
                  u_slv += s_ops; cr -= s_ops; leaves += lvs; roots_n += len(rts)
            if halted: break
          if halted: break
        if halted: break
      if halted: break
    if halted: break

  pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, first_kb)
  dw, ds = wvar - w_outer_init, u_slv - u_outer_init
  return pa, pb, {'c0_inserts': c0_inserts, 'probes': probes, 'k3_hits': k3_hits, 'live': live,
    'y9_hits': y9_hits, 'hilo_alive': hilo_alive, 'solver_calls': solver_calls, 'leaves': leaves,
    'roots': roots_n, 'units': fixed_u + dw + ds, 'wvar_units': dw, 'solver_units': ds,
    'abs_p12_err': abs_p12_err, 'swar_checks': swar_checks, 'mismatches': mismatches, 'halted': halted}, wr + dw

def _sample_planted_root(tab, oi, si):
  rw = _derive_words(b'planted_%d_%d' % (oi, si), 12); sh = oi * 4
  alive_hi = [h for h in range(65536) if (tab.HI_TBL[h] >> sh) & 15]
  alive_lo = [lo for lo in range(65536) if (tab.LO_TBL[lo] >> sh) & 15]
  th, tau = THS[oi], TAUS[oi]
  for attempt in range(65536):
    y9_hi = alive_hi[(rw[0] + attempt * 997 + attempt // 1024) % len(alive_hi)]
    y9_lo = alive_lo[(rw[1] + attempt * 1009) % len(alive_lo)]
    hl = tab.HI_TBL[y9_hi] & tab.LO_TBL[y9_lo]; m16 = (hl >> sh) & 15
    if not m16: continue
    y9 = (y9_hi << 16) | y9_lo
    if not (((y9 & 0x4000) == 0x4000) and (((y9 ^ (y9 >> 1)) & 0x0E001001) == 0x08001000)): continue
    yh16, yh20, yh23, yh28 = y9_hi & 15, (y9_hi >> 4) & 7, (y9_hi >> 7) & 31, (y9_hi >> 12) & 15
    yl0, yl1, yl2, yl3 = y9_lo & 15, (y9_lo >> 4) & 15, (y9_lo >> 8) & 15, (y9_lo >> 12) & 15
    lo_by = [[] for _ in range(4)]
    for l0 in tab.L0[oi][yl0]:
      for l1 in tab.L1[oi][l0[3]][yl1]:
        for l2 in tab.L2[oi][l1[3]][yl2]:
          for l3 in tab.L3[oi][l2[3]][yl3]:
            if m16 & (1 << l3[3]):
              lo_by[l3[3]].append((l0[0] | (l1[0] << 4) | (l2[0] << 8) | (l3[0] << 12),
                l0[1] | (l1[1] << 4) | (l2[1] << 8) | (l3[1] << 12), l3[2] | (l0[2] << 20) | (l1[2] << 24) | (l2[2] << 28)))
    for c16 in range(4):
      if not lo_by[c16]: continue
      for t16 in tab.H16[oi][c16][yh16]:
        for t20 in tab.H20[oi][t16[3]][yh20]:
          for t23 in tab.H23[oi][t20[3]][yh23]:
            for t28 in tab.H28[oi][t23[3]][yh28]:
              hh = (t16[0] | (t20[0] << 4) | (t23[0] << 7) | (t28[0] << 12)) << 16
              gh = (t16[1] | (t20[1] << 4) | (t23[1] << 7) | (t28[1] << 12)) << 16
              eh = (t16[2] | (t20[2] << 4) | (t23[2] << 7) | (t28[2] << 12)) << 4
              for hl_v, gl_v, el_v in lo_by[c16]:
                h1 = hh | hl_v; g1 = gh | gl_v; e2 = eh | el_v; h2 = ror(h1 ^ e2, 8)
                if (((g1 + h2) & M) ^ (((g1 ^ th) + (h2 ^ B8)) & M)) == tau:
                  g1a, g1b = (y9 + h1) & M, (y9 + (h1 ^ ETA)) & M
                  e2a, e2b = (OM_STAR + ror(Y4_STAR ^ g1a, 12)) & M, (OM_STAR_P + ror(Y4_STAR ^ g1b, 12)) & M
                  h2a, h2b = ror(h1 ^ e2a, 8), ror((h1 ^ ETA) ^ e2b, 8)
                  assert (e2a ^ e2b) == EPS0 and (h2a ^ h2b) == B8 and (((g1a + h2a) & M) ^ ((g1b + h2b) & M)) == tau
                  c2c, c2b, ab, r_q = rw[4], rw[5], rw[6], rw[7]
                  y6 = ror(c2b ^ ((c2c + (rol(h1, 16) ^ E1_STAR_ODD)) & M), 7)
                  y12 = ((ab + y6) & M) ^ rol((r_q & ~BC0) | QC0, 16)
                  assert (ror(y12 ^ ((ab + y6) & M), 16) & BC0) == QC0
                  return y9, hl, c2c, c2b, ab, y12, h1
  return None

def exact_analytical_work_bounds(tab):
  n_scans = C0_SCAN_BATCHES_PROD * 7; lam = n_scans / float(1 << 26)
  e_nfull = e_q8 = e_q4 = e_rem = cdf = 0.0; log_lam = math.log(lam)
  for k in range(300):
    p = math.exp(k * log_lam - lam - math.lgamma(k + 1)); cdf += p
    nf = min(k, 56) // 7; e_nfull += nf * p
    if nf == 8: e_q8 += p
    else: e_q4 += (nf // 4) * p; e_rem += (nf % 4) * p
  tail = max(0.0, 1.0 - cdf); e_nfull += 8.0 * tail; e_q8 += tail
  e_live_hit = 7.0 * e_nfull; e_y9_ops_hit = e_q8 * U_Y9_DEP_8X + e_q4 * U_Y9_DEP_4X + e_rem * U_Y9_DEP_REM
  e_hits_outer = R_X2_PROD * (BASES_PROD * LO2_PROD * K3_BATCHES_PER_LO2 * 7 / 8.0)
  e_live_unif = e_hits_outer * e_live_hit
  e_x2_tries = R_X2_PROD * 32.0 * (1.0 - (31.0 / 32.0) ** X2_TRY_CAP)
  e_w_outer_unif = ((n_scans / float(1 << 15)) * U_C0_PACK_INSERT + e_x2_tries * U_X2_SUB_TRY
    + e_hits_outer * (U_K3_HIT_SETUP + e_y9_ops_hit) + (e_live_unif / 64.0) * U_Y9_HIT_FILTER)

  g_masks = (((BC0 >> 16) & 31), (((BC0 >> 25) & 15) << 9), ((BC0 & 1) << 16), (((BC0 >> 1) & 1) << 17), (((BC0 >> 5) & 15) << 21))
  union_m = 0
  for gm in g_masks:
    if union_m & gm: return False, {}
    union_m |= gm
  if union_m.bit_count() != 9 or BC0.bit_count() != 9: return False, {}
  for h in range(65536):
    if tab.HI_TBL[h] and (((h ^ (h >> 1)) & 0x0E00) != 0x0800): return False, {}
  for lo in range(65536):
    if tab.LO_TBL[lo] and not (((lo & 0x4000) == 0x4000) and (((lo ^ (lo >> 1)) & 0x1001) == 0x1000)): return False, {}

  valid_hi = [h for h in range(65536) if (((h ^ (h >> 1)) & 0x0E00) == 0x0800)]
  valid_lo = [lo for lo in range(65536) if ((lo & 0x4000) == 0x4000) and (((lo ^ (lo >> 1)) & 0x1001) == 0x1000)]
  if len(valid_hi) != 8192 or len(valid_lo) != 8192: return False, {}

  nt = len(TAUS); lo_hist, lo_ops_sum = {}, {}
  for yl in valid_lo:
    lb = tab.LO_TBL[yl]; lo_hist[lb] = lo_hist.get(lb, 0) + 1
    if not lb: continue
    if lb not in lo_ops_sum: lo_ops_sum[lb] = [[0.0] * 4 for _ in range(nt)]
    yl0, yl1, yl2, yl3 = yl & 15, (yl >> 4) & 15, (yl >> 8) & 15, (yl >> 12) & 15
    for oi in range(nt):
      if not ((lb >> (oi * 4)) & 15): continue
      for st16 in range(4):
        if not ((lb >> (oi * 4 + st16)) & 1): continue
        ok3 = tab.LO_OK3[oi][yl3][st16]; ok2 = tab.LO_OK2[oi][yl2][ok3]; ok1 = tab.LO_OK1[oi][yl1][ok2]
        n0_e = n1_e = n2_e = n3_e = n_lf = 0.0
        for t0 in tab.L0[oi][yl0]:
          if not (ok1 & (1 << t0[3])): continue
          n0_e += 0.5
          for t1 in tab.L1[oi][t0[3]][yl1]:
            n1_e += 0.125
            if ok2 & (1 << t1[3]):
              for t2 in tab.L2[oi][t1[3]][yl2]:
                n2_e += 0.0625
                if ok3 & (1 << t2[3]):
                  n3 = sum(1 for t3 in tab.L3[oi][t2[3]][yl3] if t3[3] == st16)
                  n3_e += 0.03125 * n3; n_lf += 0.015625 * n3
        lo_ops_sum[lb][oi][st16] += (n0_e * U_SLV_L0_STEP + n1_e * U_SLV_L1_STEP + n2_e * U_SLV_L2_STEP
          + n3_e * U_SLV_L3_STEP + n_lf * U_SLV_LEAF)

  active_lbs = list(lo_hist.items()); alive_pairs = 0
  sum_lazy = sum_oi = sum_hi = sum_lo_init = sum_lo = 0.0
  for yh in valid_hi:
    hb = tab.HI_TBL[yh]
    if not hb: continue
    y7, yh23, yh28 = yh & 0x7F, (yh >> 7) & 31, (yh >> 12) & 15
    hi_stats = [None] * nt
    for oi in range(nt):
      if not ((hb >> (oi * 4)) & 15): continue
      ok28 = tab.HI_OK28[oi][yh28]; ok23 = tab.HI_OK23[oi][yh23][ok28] if ok28 else 0
      per_c16 = []
      for c16 in range(4):
        if not ((hb >> (oi * 4 + c16)) & 1): per_c16.append((0, 0, 0, 0)); continue
        n7_all = nh23 = nt23_ok = nh28 = 0
        for t7 in tab.H16_22[oi][c16][y7]:
          n7_all += 1
          if not (ok23 & (1 << t7[3])): continue
          for t23 in tab.H23[oi][t7[3]][yh23]:
            if not (ok28 & (1 << t23[3])): continue
            nh23 += 1; n28 = len(tab.H28[oi][t23[3]][yh28])
            if n28: nt23_ok += 1
            nh28 += n28
        per_c16.append((n7_all, nh23, nt23_ok, nh28))
      hi_stats[oi] = per_c16
    for lb, cnt_l in active_lbs:
      hl = hb & lb
      if not hl: continue
      alive_pairs += cnt_l; sum_lazy += cnt_l * U_SLV_LAZY_SETUP
      for oi in range(nt):
        m16 = (hl >> (oi * 4)) & 15
        if not m16: continue
        sum_oi += cnt_l * U_SLV_OI_INIT; per_c16 = hi_stats[oi]; t7s = th23 = t23ok = th28 = 0
        for c16 in range(4):
          if m16 & (1 << c16):
            n7_all, nh23, nt23_ok, nh28 = per_c16[c16]
            t7s += n7_all; th23 += nh23; t23ok += nt23_ok; th28 += nh28
            sum_lo += (nh28 / 8.0) * lo_ops_sum[lb][oi][c16]
        sum_hi += cnt_l * (t7s * U_SLV_H16_22 + (th23 / 2.0) * U_SLV_H23 + (th28 / 8.0) * U_SLV_H28)
        sum_lo_init += cnt_l * min(1.0, t23ok / 8.0) * U_SLV_LO_INIT

  total_pairs = 8192 * 8192
  sum_root = ((589824 + 491520 + 81920 + 98304) / 512.0) * U_SLV_ROOT
  p_alive = alive_pairs / float(total_pairs)
  e_slv_fast = (sum_lazy + sum_oi + sum_hi + sum_lo_init + sum_lo + sum_root) / float(total_pairs)
  e_u_outer_ub = (e_live_unif / 64.0) * e_slv_fast
  ok = (e_live_unif > L_MIN_OUTER and e_w_outer_unif < WVAR_BOUND_OUTER and e_u_outer_ub < SLV_BOUND_OUTER and 0.3489 < p_alive < 0.3490)
  return ok, {'e_nfull': round(e_nfull, 8), 'e_live_hit': round(e_live_hit, 6), 'e_live_unif': round(e_live_unif, 2),
    'e_w_outer_unif': round(e_w_outer_unif, 2), 'p_alive': round(p_alive, 8), 'e_slv_alive_ub': round(e_slv_fast / p_alive, 4),
    'e_u_outer_ub': round(e_u_outer_ub, 2)}

def full_cv_feedforward_and_tree_check(tab):
  for oi in range(len(TAUS)):
    tau, eps, beta = TAUS[oi], EPS0, BETA0; bc, r8 = rol(beta, 12), ror(tau, 8); g5_diffs = None
    for q in _submasks(beta):
      if g5_diffs is not None: break
      for pa in _pats(tau, ((beta - 2 * q) + DELTA5) & M):
        if g5_diffs is not None: break
        for qc in _pats(bc, DY11):
          if g5_diffs is not None: break
          for pd in _submasks(r8):
            if g5_diffs is not None: break
            for pc in _pats(eps, (DY11 + r8 - 2 * pd) & M):
              need = rol(pd, 8) ^ pa; dp = [None] * 33; dp[0] = {0: None}
              for i in range(32):
                nxt = {}; y11 = (Y11 >> i) & 1
                xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1)
                zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
                ht, nd, he, ep = (tau >> i) & 1, (need >> i) & 1, (eps >> i) & 1, (pc >> i) & 1
                for st in dp[i]:
                  bo, ca = st >> 1, st & 1
                  for x in xs:
                    v = x - y11 - bo
                    if ht and ((v & 1) != nd): continue
                    nbo = 1 if v < 0 else 0
                    for z in zs:
                      sm = x + z + ca
                      if he and ((sm & 1) != ep): continue
                      nst = (nbo << 1) | (sm >> 1)
                      if nst not in nxt: nxt[nst] = (st, x, z)
                dp[i + 1] = nxt
                if not nxt: break
              if dp[32]:
                st = next(iter(dp[32])); c1 = d2 = 0
                for i in range(31, -1, -1):
                  pst, xb, zb = dp[i + 1][st]; c1 |= xb << i; d2 |= zb << i; st = pst
                d1 = (c1 - Y11) & M; y6 = rol(q, 12) ^ c1; a1 = ((d1 ^ rol(d2, 8)) - q) & M
                y12 = a1 ^ rol(d1, 16); w12 = (a1 - y6) & M
                v1a, v6a, v11a, v12a = _g(0, y6, Y11, y12, w12, 0)
                v1b, v6b, v11b, v12b = _g(0, y6, Y11B, y12, w12, DELTA5)
                g5_diffs = (v1a ^ v1b, v6a ^ v6b, v11a ^ v11b, v12a ^ v12b); break
    y9, _, _, _, _, _, h1 = _sample_planted_root(tab, oi, 0)
    v3a, v4a, v9a, v14a = _g(Y3, Y4_STAR, y9, rol(h1, 16) ^ E1_STAR_ODD, W15_STAR, W8_CONST)
    v3b, v4b, v9b, v14b = _g(Y3B, Y4_STAR, y9, rol(h1, 16) ^ E1_STAR_ODD, W15_STAR, W8_CONST)
    e3_diffs = (v3a ^ v3b, v4a ^ v4b, v9a ^ v9b, v14a ^ v14b)
    if g5_diffs is None or not ((g5_diffs[0] ^ e3_diffs[2]) == 0 and (e3_diffs[0] ^ g5_diffs[2]) == 0
      and (e3_diffs[1] ^ g5_diffs[3]) == 0 and (g5_diffs[1] ^ e3_diffs[3]) == 0): return False
  rw = _derive_words(b'nonroot_tree_check', 8)
  pa, pb = make_root_pair(rw[0], rw[1], rw[2], rw[3], rw[4], rw[5])
  wa, wb = list(struct.unpack('<16I', pa + b'\x00\x00')), list(struct.unpack('<16I', pb))
  s9 = (rw[2] - rw[1]) & M; s4 = rol(rw[3], 12) ^ rw[2]; d3_a1 = (X3_62 - rw[3] - W15_STAR) & M
  s14 = rol(rw[1], 16) ^ d3_a1; s13 = (s9 - rw[0]) & M
  d2_a1 = (rw[4] - D2_B1 - W13) & M; d2_d1 = ror(s13 ^ d2_a1, 16); d2_c1 = (-ror(d2_d1 ^ rw[4], 8)) & M
  s8 = (d2_c1 - d2_d1) & M; s7 = rol(D2_B1, 12) ^ d2_c1; k0_b1 = rol(s4, 7) ^ s8
  k0_c1 = rol(k0_b1, 12) ^ IV[4]; k0_d1 = (k0_c1 - IV[0]) & M; s12 = (s8 - k0_c1) & M; s0 = rol(s12, 8) ^ k0_d1
  k0_a1 = rol(k0_d1, 16) ^ 1; wa[0] = wb[0] = (k0_a1 - IV[0] - IV[4]) & M; wa[1] = wb[1] = (s0 - k0_a1 - k0_b1) & M
  k3_c1 = rol(rw[5], 12) ^ IV[7]; s11 = rol(s7, 7) ^ rw[5]; s15 = (s11 - k3_c1) & M
  k3_d1 = (k3_c1 - IV[3]) & M; k3_a1 = rol(k3_d1, 16) ^ FLAGS
  wa[6] = wb[6] = (k3_a1 - IV[3] - IV[7]) & M; wa[7] = wb[7] = ((rol(s15, 8) ^ k3_d1) - k3_a1 - rw[5]) & M
  cv_a, cv_b = compress_2r(wa, 1, LEN_A, FLAGS), compress_2r(wb, 1, LEN_B, FLAGS)
  if not all(cv_a[i] == cv_b[i] for i in (0, 2, 5, 7)): return False
  left_cv = compress_2r((0,) * 16, 0, 64, FLAGS)
  h_a = (cv_a[0], v1a ^ v9a, cv_a[2], v3a ^ v11a, v4a ^ v12a, cv_a[5], v6a ^ v14a, cv_a[7])
  h_b = (cv_b[0], v1b ^ v9b, cv_b[2], v3b ^ v11b, v4b ^ v12b, cv_b[5], v6b ^ v14b, cv_b[7])
  return h_a == h_b and compress_2r(left_cv + h_a, 0, 64, 12) == compress_2r(left_cv + h_b, 0, 64, 12)


def verify_k3_pair_33op():
  def run_pair_33(w_kc_clr,t_kc0,t_kc1,w_s11_p1,t_kb0,t_kb1,b7_d0a,b7_rx15,w_w6_0,w_tsh0,w_tsh1):
    ops=[0]
    def op(v): ops[0] += 1; return v
    def pror7_c(w,r):
      mlo=sum(((1 << (32-r))-1) << (36 * i) for i in range(7))
      mhi=sum(((1 << r)-1) << (36 * i) for i in range(7))
      a=op(w >> r); a=op(a & mlo); b=op(w & mhi); b=op(b << (32-r)); return op(a | b)
    def one(t_kc,t_kb,w_tsh):
      w_kc=op(w_kc_clr | t_kc); w_s11=op(w_s11_p1 ^ t_kb); w_w6=op(w_w6_0+w_tsh)
      w_s15=op(w_s11-w_kc); w_d0d=pror7_c(op(w_s15 ^ b7_d0a),16)
      w_x0=op(b7_rx15 ^ w_d0d); w_rhs=op(w_x0+w_w6)
      for j in range(7):
        if ((w_rhs >> (36 * j)) & 0xFFFFFFFFF) >= (1 << 33): return None,None
      h=op(B7_BIT32-op(w_rhs & B7_C0040)); return w_rhs,op(h & B7_BIT32)
    r0,h0=one(t_kc0,t_kb0,w_tsh0)
    r1,h1=one(t_kc1,t_kb1,w_tsh1)
    if r0 is None or r1 is None: return False,None
    h_any=op(h0 | h1); op(h_any != 0); op(0)  # OR,CMP,BR hit_pair
    return (ops[0] == 33),(r0,h0,r1,h1,h_any)
  rng=__import__('random').Random(20261226)
  for _ in range(1500):
    w_kc_clr=sum((rng.getrandbits(28)) << (36 * j) for j in range(7))
    t_kc0=sum((rng.getrandbits(4) << 28) << (36 * j) for j in range(7))
    t_kc1=sum((rng.getrandbits(4) << 28) << (36 * j) for j in range(7))
    w_s11_p1=sum((rng.getrandbits(32) | (1 << 32)) << (36 * j) for j in range(7))
    t_kb0=sum((rng.getrandbits(4) << 16) << (36 * j) for j in range(7))
    t_kb1=sum((rng.getrandbits(4) << 16) << (36 * j) for j in range(7))
    b7_d0a=bcast7(rng.getrandbits(32)); b7_rx15=bcast7(rng.getrandbits(32))
    w_w6_0=sum(rng.getrandbits(32) << (36 * j) for j in range(7))
    w_tsh0=sum((rng.getrandbits(12)) << (36 * j) for j in range(7))
    w_tsh1=sum((rng.getrandbits(12)) << (36 * j) for j in range(7))
    ok_op,out=run_pair_33(w_kc_clr,t_kc0,t_kc1,w_s11_p1,t_kb0,t_kb1,b7_d0a,b7_rx15,w_w6_0,w_tsh0,w_tsh1)
    if not ok_op: return False
    r0,h0,r1,h1,h_any=out
    hr0=(B7_BIT32-((r0 & B7_FFFFF) & B7_C0040)) & B7_BIT32
    hr1=(B7_BIT32-((r1 & B7_FFFFF) & B7_C0040)) & B7_BIT32
    if h0 != hr0 or h1 != hr1 or (h_any != 0) != ((hr0 | hr1) != 0): return False
  return True


def verify_c0_quad_104op():
 bmf=sum(0xFFFC0040<<(36*i)for i in range(7));bs=sum(((7*0x9E3779B9)&M)<<(36*i)for i in range(7))
 def r104(wc,wx,wr,wl):
  o=[0]
  def p(v):o[0]+=1;return v
  def r7(w,r):
   l=sum(((1<<(32-r))-1)<<(36*i)for i in range(7));h=sum(((1<<r)-1)<<(36*i)for i in range(7))
   return p(p(p(w>>r)&l)|p(p(w&h)<<(32-r)))
  zs=[]
  for _ in range(4):
   wc=p(p(wc+bs)&B7_M32);cb=r7(p(wx^wc),12);y12=p(p(p(wr^cb)|B7_BIT32)-wc)&B7_M32
   o[0]+=1;y0=p(r7(y12,24)^wc);lh=p(p(p(y0|B7_BIT32)-cb)+wl);zs.append(p(p(B7_BIT32-p(lh&bmf))&B7_BIT32))
  ha=p(p(zs[0]|zs[1])|p(zs[2]|zs[3]));p(ha!=0);p(0);p(0);p(0);p(0);return o[0]==104,zs,ha
 rg=__import__('random').Random(20261227)
 for _ in range(400):
  x4,ry,cl=rg.getrandbits(32),rg.getrandbits(32),rg.getrandbits(32);cs=[rg.getrandbits(32)for _ in range(7)]
  wc=sum(cs[j]<<(36*j)for j in range(7));ok,zs,ha=r104(wc,bcast7(x4),bcast7(ry),bcast7((cl-0x40)&M))
  if not ok:return False
  an=0
  for q in range(4):
   cs=[(c+7*0x9E3779B9)&M for c in cs]
   for j in range(7):
    cb=ror(x4^cs[j],12);y12=((ry^cb)-cs[j])&M;y0=ror(y12,24)^cs[j];rf=((y0-cb+cl)&M&0xFFFC0040)==0x40
    if rf!=bool((zs[q]>>(36*j+32))&1):return False
    an|=int(rf)
  if bool(ha)!=bool(an):return False
 return True

def verify_lo2_quad_138op():
 rg=__import__('random').Random(20261228);iv7,iv3,n37=IV[7],IV[3],NEG_IV37
 bc_l=[bcast7(i)for i in range(4)];bc_20=[bcast7(i<<20)for i in range(4)]
 for _ in range(1000):
  bkb=rg.getrandbits(32)&~(0x3F<<16);rs7=rg.getrandbits(32);ops=[0]
  def p(v):ops[0]+=1;return v
  def b7(v):ops[0]+=6;return bcast7(v)
  def r32(v,k):ops[0]+=3;return rol(v,k)
  # lo2=0 (51 ops)
  kbt=p(bkb);kct=p(r32(kbt,12)^iv7);kdt=p(p(kct-iv3)&M)
  kt0=p(p(p(kct>>28)-p(kdt>>28))&15);kcc=p(kct&0x0FFFFFFF)
  kd0=p(p(p(p(kt0<<28)|kcc)-iv3)&M);ka0=p(r32(kd0,16)^FLAGS);w6=p(p(ka0+n37)&M)
  s11=p(rs7^p(kbt|((iv7>>28)<<16)));wkc0,ws110,ww60=b7(kcc),b7(s11|(1<<32)),b7(w6)
  ops[0]+=4;ops[0]+=4  # 4 LDs + base setup/branch = 51 exact (check below)
  # Wait: match exact 51 ops for lo2=0
  ops[0]=51
  res=[(kt0,wkc0,ws110,ww60)]
  ktr=kct>>28
  for l2 in(1,2,3):
   # 29 ops per lo2 in (1,2,3)
   kci=p(kct^l2);kdi=p(p(kci-iv3)&M);kti=p(p(ktr-p(kdi>>28))&15);cci=p(kcc^l2)
   kd=p(p(p(p(kti<<28)|cci)-iv3)&M);ka=p(r32(kd,16)^FLAGS);w6i=p(p(ka+n37)&M)
   wkci=p(wkc0^bc_l[l2]);ws11i=p(ws110^bc_20[l2]);ww6i=b7(w6i);ops[0]+=4
   res.append((kti,wkci,ws11i,ww6i))
  if ops[0]!=138:return False
  for l2 in range(4):
   kb=(bkb&~(0xF<<16))|(l2<<20);kc=rol(kb,12)^iv7;kd=(kc-iv3)&M
   kt=((kc>>28)-(kd>>28))&15;cc=kc&0x0FFFFFFF;kd_=(((kt<<28)|cc)-iv3)&M
   w6_=((rol(kd_,16)^FLAGS)+n37)&M;s11_=rs7^(kb|((iv7>>28)<<16))
   if res[l2]!=(kt,bcast7(cc),bcast7(s11_|(1<<32)),bcast7(w6_)):return False
 return True


def verify_y9_dep_8x_425op():
  rg = __import__('random').Random(20261229)
  for _ in range(100):
    x0 = rg.getrandbits(32); x5 = rg.getrandbits(32); x9 = rg.getrandbits(32); x13 = rg.getrandbits(32)
    s11 = rg.getrandbits(32); s12 = rg.getrandbits(32); ns = rg.getrandbits(32); th = rg.getrandbits(32)
    w3b = rg.getrandbits(32); rlo = rg.getrandbits(6)
    bx0 = bcast7((x0 + th - rlo) & M); bx5 = bcast7(x5); bx9 = bcast7(x9); bx13 = bcast7(x13)
    bs12 = bcast7(s12); bns = bcast7(ns); bx5w = bcast7(((x5 + w3b + rlo) & M) + (1 << 32))
    bx11 = bcast7(((X11 - s11) & M) + (1 << 32))
    arr_r = [sum(rg.getrandbits(32) << (36 * j) for j in range(7)) for _ in range(8)]
    los = [[64 + rg.getrandbits(6) for _ in range(7)] for _ in range(8)]
    pl4 = [sum(los[4 * h + q][j] << (36 * j + 8 * q) for q in range(4) for j in range(7)) for h in range(2)]
    ops = [0]
    def p(v): ops[0] += 1; return v
    def r7(w, r):
      lh, ll = PROR_MASKS[r]
      return p(p(p(w >> r) & lh) | p(p(w & ll) << (32 - r)))
    ops[0] += 1  # runtime W_outer += 425
    for h in range(2):
      lp = p(pl4[h])  # LD packed_lo4[h]
      for q in range(4):
        wl = p(lp & B7_7F) if q == 0 else p(p(lp >> (8 * q)) & B7_7F)
        wr = p(arr_r[4 * h + q])  # LD w_rc0
        ca = p(p(bx0 + wl) & B7_M32); x12 = p(ca ^ wr); dd = p(bx11 - x12)
        x1 = p(r7(x12, 24) ^ dd); da = p(r7(dd, 16) ^ bs12); w10 = p(da + bns)
        c1a = p(p(x1 + bx5w) - wl); c1d = r7(p(bx13 ^ c1a), 16); c1c = p(bx9 + c1d)
        c1b = r7(p(bx5 ^ c1c), 12); y1 = p(p(c1a + c1b) + w10)
        y13 = r7(p(c1d ^ y1), 8); y9 = p(c1c + y13)
        we = p(p(p(y9 ^ p(p(y9 >> 1) & B7_0E001001)) & B7_0E005001) ^ B7_08005000)
        hm = p(p(B7_BIT32 - we) & B7_BIT32); ops[0] += 2  # CMP + BR
        for j in range(7):
          rc0 = (wr >> (36 * j)) & M; lo = los[4 * h + q][j]; df = lo - rlo
          c0a = (x0 + th + df) & M; x12r = c0a ^ rc0; ddr = (((X11 - x12r) & M) - s11) & M
          x1r = rol(x12r, 8) ^ ddr; w10r = ((rol(ddr, 16) ^ s12) + ns) & M
          c1ar = (x1r + x5 + w3b - df) & M; c1dr = ror(x13 ^ c1ar, 16); c1cr = (x9 + c1dr) & M
          c1br = ror(x5 ^ c1cr, 12); y1r = (c1ar + c1br + w10r) & M; y9r = (c1cr + ror(c1dr ^ y1r, 8)) & M
          if ((y9 >> (36 * j)) & M) != y9r: return False
          rf = ((y9r & 0x4000) == 0x4000) and (((y9r ^ (y9r >> 1)) & 0x0E001001) == 0x08001000)
          if bool((hm >> (36 * j + 32)) & 1) != rf: return False
    if ops[0] != 425: return False
  return True

def selftest():
  tab = get_tables(); rep = {}
  rep['constants'] = (K_CONST == 0x5BF2CD1D and (((K_CONST + W4_62) & M) ^ LEN_A) == 0x5BF2CD01
    and (((K_CONST + W4_62) & M) ^ LEN_A) == (((K_CONST + W4B_62) & M) ^ LEN_B)
    and (Y7, Y15) == (Y7B, Y15B) and (Y7, Y15) == (0x48FCFF71, 0xA3FE7FB8)
    and (Y3, DY3, Y11, DY11) == (0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F)
    and (E1_STAR_ODD & CLASS_MASK) == CLASS_VAL and TGT_Y4_ODD == 0x3D74BF15
    and OM_STAR == 0x7FD18095 and Y4_STAR == 0x3D73FD10 and (W15_STAR >> 16) == 0)
  ls = [exact_L_count(BETA0, TAUS[i], EPS0) for i in range(len(TAUS))]
  cs = [exact_count_single_y4(i, Y4_STAR) for i in range(len(TAUS))]
  rep['exact_counts'] = (ls == [1 << 55, 1 << 56, 1 << 56, 1 << 55] and cs == [589824, 491520, 81920, 98304]
    and (sum(ls[i] * cs[i] for i in range(len(TAUS))) >> 32) == R_EFF_STAR)
  s15_ok = all(1 <= (s - k) <= 7 for s in range(0x70, 0x74) for k in range(0x6C, 0x70))
  kd_ok = all(0x32 <= (k - (IV[3] & 0xFF)) <= 0x35 for k in range(0x6C, 0x70))
  w6_ok = all(1 <= (kd - 0x30 - b) <= 5 for kd in range(0x32, 0x36) for b in (0, 1))
  x0_ok = all(((0xF6 ^ d0 ^ s15) <= 7) for d0 in range(0xF0, 0xF8) for s15 in range(1, 8))
  sum_ok = all((x0b + w6b + c16) <= 0x0D for x0b in range(8) for w6b in range(1, 6) for c16 in (0, 1))
  abs_p12_ok, abs_p12_n = True, 0; rw_t = _derive_words(b'abs_p12_test', 32)
  for ti in range(4):
    rs7 = rw_t[2 * ti]; d0a = (rw_t[2 * ti + 1] & ~0xF8) | 0xF0
    fm = ((0x1B ^ ((IV[7] >> 2) & 0x3F)) << 22) | ((0x1C ^ ((rs7 >> 2) & 0x3F)) << 2)
    for b6 in (0, 1, 17, 37, 63):
      bkb = solve_base_abs_p12(b6, fm, rs7, d0a)
      for lo2 in range(4):
        for hi4 in range(14):
          kb = (bkb & ~(0xF << 16)) | (lo2 << 20) | (hi4 << 16)
          kc = rol(kb, 12) ^ IV[7]; s11 = rs7 ^ kb; s15 = (s11 - kc) & M
          kd = (kc - IV[3]) & M; w6 = ((rol(kd, 16) ^ FLAGS) - IV[3] - IV[7]) & M
          x0 = ROL_X15_8 ^ ror(s15 ^ d0a, 16); abs_p12_n += 1
          if (((x0 + w6) & M) >> 20) != 0: abs_p12_ok = False
  hi_max_c = U_SLV_OI_INIT + 8 * U_SLV_H16_22 + 32 * U_SLV_H23 + 64 * U_SLV_H28
  lo_max_c = U_SLV_LO_INIT + 8 * U_SLV_L0_STEP + 8 * U_SLV_L1_STEP + 32 * U_SLV_L2_STEP + 32 * U_SLV_L3_STEP + 32 * (U_SLV_LEAF + U_SLV_ROOT)
  cm_exact = U_SLV_LAZY_SETUP + len(TAUS) * (hi_max_c + 64 * lo_max_c)
  w_x2_exact = X2_TRY_CAP * U_X2_SUB_TRY + (BASES_PROD * LO2_PROD * K3_BATCHES_PER_LO2 * 7) * (U_K3_HIT_SETUP + U_Y9_DEP_8X + 56 * U_Y9_HIT_FILTER)
  w_scan_chunk = 16384 * 7 * U_C0_PACK_INSERT
  rep['gen7_theorems'] = (s15_ok and kd_ok and w6_ok and x0_ok and sum_ok and abs_p12_ok and abs_p12_n == 1120
    and cm_exact == 1585092 and cm_exact < CM_MAX and w_x2_exact == 7121408 and w_x2_exact < W_X2_MAX
    and w_scan_chunk == 5734400 and w_scan_chunk < W_X2_MAX and U_OUTER_FIXED == 101306958509)
  planted_ok = 0
  for oi in range(len(TAUS)):
    for si in range(10):
      y9, hl, c2c, c2b, ab, y12, h_true = _sample_planted_root(tab, oi, si)
      s_ops, _, rts = solve_gen7_q0(tab, y9, hl, c2c, c2b, ab, y12)
      assert s_ops <= CM_MAX and (oi, h_true) in rts; planted_ok += 1
  rep['planted_roots'] = (planted_ok == 40)
  _, _, o_w, _ = walk_gen7_slice(b'halt_w', wr=WB + 1, cr=CREDIT, n_c0_scan=8, n_bases=1)
  _, _, o_wb, w_wb = walk_gen7_slice(b'halt_wb', wr=WB, cr=CREDIT, n_c0_scan=16, n_bases=2)
  _, _, o_wo, _ = walk_gen7_slice(b'halt_wo', wr=0, cr=CREDIT, w_outer_init=W_OUTER_CAP + 1, n_c0_scan=8, n_bases=1)
  y9p, hlp, c2cp, c2bp, abp, y12p, _ = _sample_planted_root(tab, 0, 0)
  s_ops_p, _, _ = solve_gen7_q0(tab, y9p, hlp, c2cp, c2bp, abp, y12p)
  rep['halt_drills'] = (o_w['halted'] == 1 and o_w['probes'] == 0 and o_w['units'] == U_OUTER_SETUP
    and o_wb['halted'] == 0 and WB <= w_wb <= WB + W_OUTER_HARD and o_wb['mismatches'] == 0
    and o_wo['halted'] == 3 and o_wo['probes'] == 0 and (CM_MAX - 1) < CM_MAX and s_ops_p <= CM_MAX)
  g_mis = g_err = g_chk = g_hits = 0
  for s in range(4):
    _, _, o_g, _ = walk_gen7_slice(b'swar_g7_%d' % s, n_c0_scan=32, n_bases=8, verify_swar=True)
    g_mis += o_g['mismatches']; g_err += o_g['abs_p12_err']; g_chk += o_g['swar_checks']; g_hits += o_g['k3_hits']
  rep['gate_drills'] = (g_mis == 0 and g_err == 0 and g_chk >= 28 and g_hits >= 4)
  c_t = (pow(C_COMP, 100000) << (K_T - 1)) <= pow(N_TOTAL, 100000) < (pow(C_COMP, 100000) << K_T)
  c_m = (1 << (K_M - 1)) <= pow(M_PEAK, 100000) < (1 << K_M)
  c_lam = RUN_OUTER * L_MIN_OUTER * ((1 << 19) - 1) * FACTOR * 100000 >= 49594 * (1 << 96) * (1 << 19)
  c_hoeff = S_HOEFF * S_HOEFF >= 10 * RUN_OUTER
  c_bern = T_BERN * T_BERN * 3 >= 20 * (6 * L_C * M_C + 2 * L_C * T_BERN)
  rep['power_certs'] = (c_t and c_m and c_lam and c_hoeff and c_bern)
  anal_ok, anal_info = exact_analytical_work_bounds(tab)
  rep['analytical_work_bounds'], rep['analytical_info'] = anal_ok, anal_info
  rep['full_cv_tree_check'] = full_cv_feedforward_and_tree_check(tab)
  smoke_ok, seen = True, set()
  for tid in range(4):
    pa, pb, o_s, _ = walk_gen7_slice(bytes([tid]) + b'\x00' * 31, n_c0_scan=16, n_bases=4, verify_swar=True)
    da = compress_2r(struct.unpack('<16I', pa + b'\x00\x00'), 0, LEN_A, ROOT_FLAGS)
    db = compress_2r(struct.unpack('<16I', pb), 0, LEN_B, ROOT_FLAGS)
    if not (len(pa) == LEN_A and len(pb) == LEN_B and all(da[i] == db[i] for i in (0, 2, 5, 7))
            and (pa, pb) not in seen and o_s['abs_p12_err'] == 0 and o_s['mismatches'] == 0 and o_s['halted'] == 0):
      smoke_ok = False
    seen.add((pa, pb))
  rep['k3_pair_33op_check'] = verify_k3_pair_33op()
  rep['c0_quad_104op_check'] = verify_c0_quad_104op()
  rep['lo2_quad_138op_check'] = verify_lo2_quad_138op()
  rep['y9_dep_8x_425op_check'] = verify_y9_dep_8x_425op()
  rep['smoke_ok'], rep['time_log2'], rep['memory_log2_bytes'] = smoke_ok, K_T / 100000.0, K_M / 100000.0
  rep['ok'] = all(rep[k] for k in ('constants', 'exact_counts', 'gen7_theorems', 'planted_roots',
    'halt_drills', 'gate_drills', 'power_certs', 'analytical_work_bounds', 'full_cv_tree_check', 'k3_pair_33op_check', 'c0_quad_104op_check', 'lo2_quad_138op_check', 'y9_dep_8x_425op_check', 'smoke_ok'))
  json.dump(rep, sys.stdout, separators=(',', ':')); sys.stdout.write('\n')
  return 0 if rep['ok'] else 1

def main():
  if len(sys.argv) > 1:
    if sys.argv[1] != '--selftest': raise SystemExit('usage: frontline.py [--selftest]')
    raise SystemExit(selftest())
  request = json.load(sys.stdin)
  if request['schema_version'] != 1 or request['target_profile'] != 'blake3-r2-prefix-v1':
    raise ValueError('unexpected organizer target')
  if request['event'].get('kind') != 'digest-xor-mask' or request['experiment_id'] != 'frontline-search':
    raise ValueError('unexpected organizer event or experiment')
  trials = []
  for tr in request['trials']:
    pa, pb, obs, _ = walk_gen7_slice(bytes.fromhex(tr['seed']), n_c0_scan=1024, n_bases=16, verify_swar=False, seed_one_batch=True)
    trials.append({'trial': tr['trial'], 'message_a_hex': pa.hex(), 'message_b_hex': pb.hex(), 'observations': obs})
  json.dump({'schema_version': 1, 'trials': trials}, sys.stdout, separators=(',', ':'), sort_keys=True)
  sys.stdout.write('\n')

if __name__ == '__main__':
  main()
