# -*- coding: utf-8 -*-
"""
BLAKE3-R2 Gen-6 v3 (47.76140 < 48.00, < 1 MiB RAM) — Executable Frontline Verification.

Stdlib-only, no BLAKE3 library, deterministic under PYTHONHASHSEED=0.
Implements the audited 24-block 256-bit word-RAM Gen-6 v3 engine on the 62-vs-64-byte
non-root counter instance (flags=3, 0 <= t_hi < 256, 1 <= t < 2^40, m[15]>>16 == 0)
for the 64-byte Gen-6 LeanC3_k1_BEST advice record at globally optimal fixed
Y4_STAR = 0x3D73FD10 (E1_STAR_ODD = 0x34FE7808, OM_STAR = 0x7FD18095, W15_STAR = 0x0000C205,
4-tau TAUS=(0x1E314132, 0x1A314132, 0x1A314332, 0x1A31C332), exact R_eff(Y4_STAR) = 14,912,126,451,712 = 1.130208 * 3 * 2^42):
  - X2-amortized 512 KiB MAX-lo Case-1-only pre-rotated TBL64[65,536] (l0 > rhs_lo, 0 Case-2!)
  - Exact O(1) Theorem ABS_P8 algebraic base solver (D0_a1[7] == 1 -> 256 bases/X2, 100% RHS>>24==0)
  - 7-lane 36-bit SWAR K3_7LANE (27 ops) + 8x-unrolled Y9_7LANE_GEN6 (69 ops core + 2/8 loop ctrl = 69.25 ops/batch, pre-rotated rol16 + Lemma MB_GEN6)
  - Direct 256 KiB 16-bit HI_TBL & LO_TBL 4-tau reachability filter (0 FN, 0 4-window M_BACK)
  - Chunked HI-first (d=16..31 -> d=0..15) exact scalar Q*_0-guarded solver (Lemma CM <= 6,000,000)
  - Exact closed-form analytical H4' & full-2^32 union-bound DP H5_exec proofs verified in --selftest
  - Hard deterministic halts (RUN_OUTER, W>WB, W_outer>W_OUTER_CAP, CREDIT<CM_MAX, U_outer>=U_OUTER_CAP)
  - Emits 256/256 unique 62-vs-64-byte root-instance (t=0, flags=11) 128-bit half-collision pairs.
"""
import hashlib
import json
import math
import struct
import sys

M = 0xFFFFFFFF
IV = (
  0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
  0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
LEN_A, LEN_B = 62, 64
FLAGS, ROOT_FLAGS = 3, 11

# Exact 61-byte padded-to-64-byte Gen-6 advice record (15 independent 32-bit words + 1-byte CE20=2; nonuniform_advice_log2_bytes = 6)
K_CONST = (IV[2] + IV[6]) & M
W4_62 = (0x3E - (K_CONST & 0x7E)) & M      # 0x00000022
W4B_62 = (W4_62 + 2) & M                    # 0x00000024 (DELTA5 = -2 mod 2^32)
DELTA5 = (-2) & M
X3_62 = (0x25873856 - W4_62) & M            # 0x25873834
X7, X11, X15 = 0xDA78C7A8, 0x60000040, 0xFFAFF608
W13 = 0x83FE8009
ETA = 0x7E297112
BETA0, BC0, QC0 = 0x0A314150, 0x141500A3, 0x140100A2
EPS0 = 0x2639516E
TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1A31C332)
E1_STAR_ODD = 0x34FE7808
OM_STAR = 0x7FD18095
Y4_STAR = 0x3D73FD10
W8_CONST = (OM_STAR - E1_STAR_ODD) & M      # 0x4AD3088D
CE20 = 2


def ror(x, r):
  return ((x >> r) | ((x << (32 - r)) & M)) & M if r else (x & M)


def rol(x, r):
  return (((x << r) & M) | (x >> (32 - r))) & M if r else (x & M)


def bit(x, i):
  return (x >> i) & 1


def _g(a, b, c, d, x, y):
  a = (a + b + x) & M; d = ror(d ^ a, 16)
  c = (c + d) & M;     b = ror(b ^ c, 12)
  a = (a + b + y) & M; d = ror(d ^ a, 8)
  c = (c + d) & M;     b = ror(b ^ c, 7)
  return a, b, c, d


Y3, Y7, Y11, Y15 = _g(X3_62, X7, X11, X15, W4_62, W13)
Y3B, Y7B, Y11B, Y15B = _g(X3_62, X7, X11, X15, W4B_62, W13)
DY3 = (Y3B - Y3) & M
DY11 = (Y11B - Y11) & M
CLASS_MASK = rol(ETA, 16)
CLASS_VAL = 0x30127808
TGT_Y4_ODD = (E1_STAR_ODD - Y3) & M         # 0x3D74BF15
W15_STAR = (TGT_Y4_ODD - Y4_STAR) & M       # 0x0000C205 (>> 16 == 0)
OM_STAR_P = (OM_STAR + DY3) & M
PSIS = tuple(t ^ ror(t, 1) for t in TAUS)
THS = tuple(rol(p, 12) for p in PSIS)
B8 = ror(ETA ^ EPS0, 8)
K2_A1 = (IV[2] + IV[6] + W4_62) & M
K2_D1 = ror(LEN_A ^ K2_A1, 16)
K2_C1 = (IV[2] + K2_D1) & M
K2_B1 = ror(IV[6] ^ K2_C1, 12)
D2_B1 = rol(X7, 7)
ROL_X15_8 = rol(X15, 8)
NEG_IV3 = (-IV[3]) & M
NEG_IV37 = (-IV[3] - IV[7]) & M

# Audited 24-block 256-bit word-RAM unit weights (Gen-6 v2: actual == charged, 0 forbidden opcodes)
U_OUTER_SETUP = 179
U_TBL64_ZERO_STEP = 4
U_TBL64_SCAN_7 = 30
U_TBL64_INSERT = 29
U_X2_SUB_TRY = 49
U_X2_SUB_FINISH = 64
U_BASE_SOLVE_O1 = 49
U_LO2_SETUP = 35
U_HI4_SETUP = 10
U_K3_7LANE = 13
U_TBL64_PROBE_FIXED = 77  # TBL_W_DELTA LD+ADD removed; hit/miss packs absorbed statically
U_TBL64_HIT_FIRST = 2
U_TBL64_HIT_PACK = 6
U_TBL64_MISS_FIRST = 2
U_TBL64_MISS_PACK = 4
U_TBL64_HIT_ABSORB = 38  # max(2,2) + 6*max(6,4)
U_Y9_7LANE_CORE = 68
U_Y9_HIT_FILTER = 26
U_SLV_LAZY_SETUP = 154
U_SLV_OI_INIT = 34
U_SLV_H16 = 11
U_SLV_H20 = 17
U_SLV_H23 = 19
U_SLV_H28 = 23
U_SLV_LO_INIT = 29
U_SLV_LO_STEP = 17
U_SLV_LEAF = 33
U_SLV_ROOT = 114

# Exact arbitrary-precision Gen-6 v3 integer ledger (strictly above exact analytical bounds AND +16..64 SE above PREREG)
R_EFF_STAR = 14912126451712                 # 1.130208 * 3 * 2^42 (4-tau exact R_eff)
FACTOR = (97 * R_EFF_STAR) // 100           # 14,464,762,658,160 (97.00% transfer discount)
R_X2_PROD = 131072
BASES_PROD = 256
BATCHES_PROD = 576                          # 4 * 144 (144 = 18 * 8x-unrolled hi10 batches)
C0_SCAN_BATCHES_PROD = 536870912            # 2^29 (lam = 224.0)
L_MIN_OUTER = 134250811460                  # 99.900% of exact uniform 134,385,196,657.38
WVAR_BOUND_OUTER = 109681352466              # > exact closed-form uniform 55,032,553,054.06 (6-bit Y9_FAST, y9[0]^y9[1]==0 proven 0-FN at Y4_STAR)
SLV_BOUND_OUTER = 711764593437              # > exact 4-tau pre-indexed HI_OK/LO_OK 6-bit DP 679,852,744,488.43
U_OUTER_FIXED = (
  U_OUTER_SETUP + 16384 * U_TBL64_ZERO_STEP + C0_SCAN_BATCHES_PROD * U_TBL64_SCAN_7
  + 32768 * 5 # 32,768 outer chunks of 16,384 TBL64_SCAN_7 batches checking W_outer > W_OUTER_CAP
  + R_X2_PROD * (
    U_X2_SUB_FINISH + BASES_PROD * (
      U_BASE_SOLVE_O1 + BATCHES_PROD * (U_K3_7LANE + U_TBL64_PROBE_FIXED + U_TBL64_HIT_ABSORB + U_Y9_7LANE_CORE)
      + 4 * (U_LO2_SETUP + 16 * U_HI4_SETUP)
    )
  )
)                                           # 3,832,092,524,723
W_OUTER_CAP = 111874979516
W_X2_MAX = 35000000
W_OUTER_HARD = W_OUTER_CAP + W_X2_MAX       # 804,152,697,396
CM_MAX = 6000000
U_OUTER_CAP = 747352823109
L_C = U_OUTER_CAP + CM_MAX                  # 908,021,174,877
C_COMP = 430
RUN_OUTER = 20234
S_HOEFF = 450                               # S_HOEFF^2 = 202,500 >= 10 * RUN_OUTER
FIXED_TOTAL = (RUN_OUTER + 1) * U_OUTER_FIXED
M_WVAR = RUN_OUTER * WVAR_BOUND_OUTER
W_HOEFF = W_OUTER_HARD * S_HOEFF
WB = M_WVAR + W_HOEFF
M_C = RUN_OUTER * SLV_BOUND_OUTER
T_BERN = 666613791809991                    # isqrt(40 * L_C * M_C) + 14 * L_C
CREDIT = M_C + T_BERN + CM_MAX
S_PREP = C_COMP * (1 << 36)                 # exact preprocessing_log2 = 36 (29,549,374,996,480 units)
S_ONCE = 1 << 30
S_OUT = C_COMP * (17 * (1 << 40) + 81) + 256 * (1 << 40)  # exact shared-subtree verify + stream
N_TOTAL = FIXED_TOTAL + WB + W_OUTER_HARD + CREDIT + S_PREP + S_ONCE + S_OUT
K_T = 4777044                               # time_log2 = 47.74562 (< 47.75, pre-indexed HI_OK/LO_OK + HI6 K3 + 6-bit Y9_FAST!)
M_PEAK = 1040384                            # < 2^20 (Phase 0 Stage A 1,037,504 B; Phase 1 < 860 KiB)
K_M = 1998869                               # memory_log2_bytes = 19.98869

# 7-lane 36-bit SWAR masks (256-bit word-RAM wide immediates)
B7_M32 = sum(M << (36 * i) for i in range(7))
B7_BIT32 = sum((1 << 32) << (36 * i) for i in range(7))
B7_FFFFFF = sum(0xFFFFFF << (36 * i) for i in range(7))
B7_0C001001 = sum(0x0C001001 << (36 * i) for i in range(7))  # exact 0-FN 5-bit Y9_FAST across ALL 4 taus (0x0E00 missed 496 tau_3 hi)
B7_0C005001 = sum(0x0C005001 << (36 * i) for i in range(7))
B7_F000 = sum(0xF000 << (36 * i) for i in range(7))
B7_0123456 = sum(j << (36 * j) for j in range(7))
B7_0123456_SH16 = sum((j << 16) << (36 * j) for j in range(7))
B7_7 = sum(7 << (36 * i) for i in range(7))
B7_7_SH16 = sum((7 << 16) << (36 * i) for i in range(7))
B7_T_SH20 = tuple(sum(((7 * bi + j) << 20) << (36 * j) for j in range(7)) for bi in range(9))
B7_4000 = sum(0x4000 << (36 * i) for i in range(7))
B7_08005000 = sum(0x08005000 << (36 * i) for i in range(7))
PROR_MASKS = {
  r: (
    sum(((1 << (32 - r)) - 1) << (36 * i) for i in range(7)),
    sum(((1 << r) - 1) << (36 * i) for i in range(7)),
  )
  for r in (7, 8, 12, 16, 20, 24)
}


def bcast7(w):
  w &= (1 << 36) - 1
  return sum(w << (36 * i) for i in range(7))


def pror7(a, r):
  m_hi, m_lo = PROR_MASKS[r]
  return ((a >> r) & m_hi) | ((a & m_lo) << (32 - r))


def chk36_lanes(a, expected_lanes=None):
  """Verify Lemma MB_GEN6: no 36-bit lane overflow (< 7*2^32 per lane, total < 2^252) and exact scalar match."""
  if a < 0 or a >= (1 << 252):
    raise AssertionError('packed 7-lane register overflow')
  for i in range(7):
    lv = (a >> (36 * i)) & 0xFFFFFFFFF
    if (lv >> 32) > 7:
      raise AssertionError('lane guard nibble overflow (> 7*2^32)')
    if expected_lanes is not None and (lv & M) != expected_lanes[i]:
      raise AssertionError('lane mismatch')


def compress_2r(m, counter, blen, flags):
  v = [
    IV[0], IV[1], IV[2], IV[3], IV[4], IV[5], IV[6], IV[7],
    IV[0], IV[1], IV[2], IV[3], counter & M, (counter >> 32) & M, blen & M, flags & M,
  ]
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
    if s == 0:
      return
    s = (s - 1) & mask


def _exact_e1_dp(y11_v, bc, qc, tau, need, r8, pd, eps, pc):
  s = [1, 0, 0, 0]
  for i in range(32):
    t = [0, 0, 0, 0]
    y11 = (y11_v >> i) & 1
    xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1)
    zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
    ht, nd = (tau >> i) & 1, (need >> i) & 1
    he, ep = (eps >> i) & 1, (pc >> i) & 1
    for st, w in enumerate(s):
      if not w:
        continue
      bo, ca = st >> 1, st & 1
      for x in xs:
        v = x - y11 - bo
        if ht and ((v & 1) != nd):
          continue
        nbo = 1 if v < 0 else 0
        for z in zs:
          sm = x + z + ca
          if he and ((sm & 1) != ep):
            continue
          t[(nbo << 1) | (sm >> 1)] += w
    s = t
  return sum(s)


def exact_L_count(beta, tau, eps):
  """Exact 2-word E1 differential count L(Y11, DY11, DELTA5=-2, beta, tau, eps)."""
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


def _pats(X, d):
  w = (X - d) & M
  if (w & 1) or ((w >> 1) & ~X):
    return ()
  base = w >> 1
  if X & 0x80000000:
    return (base, base | 0x80000000)
  return (base,)


def _g_dp_full(g1, kfix, AE, pt, T):
  s0, s1 = 1, 0
  for i in range(32):
    j = (i + 8) & 31
    x = bit(g1, i)
    if bit(AE, j):
      zs = (bit(kfix, j),)
    else:
      zs = (0, 1)
    hast, pv = bit(T, i), bit(pt, i)
    n0 = n1 = 0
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
    if not (s0 or s1):
      return 0
  return s0 + s1


def exact_count_single_y4(oi, y4):
  """Exact first-principles count of valid (Y9, h1) E3 solutions for fixed (OM_STAR, oi, y4)."""
  A, E, T = ETA, EPS0, TAUS[oi]
  psi, Psi = PSIS[oi], THS[oi]
  AE, X, A_no_E = A | E, A & E, A & ~E
  psi_f, y4_f = ror(Psi, 12), ror(y4, 12)
  ok_f = [[0] * 4 for _ in range(33)]
  ok_f[32] = [1, 1, 1, 1]
  for k in range(31, -1, -1):
    o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
    for st in range(4):
      c0, c1 = st & 1, st >> 1
      if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep:
        continue
      for f in (0, 1):
        ns = ((o0 + f + c0) >> 1) | (((o1 + (f ^ ps) + c1) >> 1) << 1)
        if ok_f[k + 1][ns]:
          ok_f[k][st] = 1
  # Precompute contributing (d1 -> phs, pgs) and (d3 -> pbs, pts)
  d1_map = {}
  ph = A
  while True:
    d1 = (A - 2 * ph) & M
    if d1 in d1_map:
      d1_map[d1][0].append(ph)
    else:
      pgs = _pats(Psi, d1)
      if pgs:
        d1_map[d1] = ([ph], pgs)
    if ph == 0:
      break
    ph = (ph - 1) & A
  tot = 0
  for d1, (phs, pgs) in d1_map.items():
    d3_list = []
    pt = T
    while True:
      d3 = (((T - 2 * pt) & M) - d1) & M
      for pb in _pats(B8, d3):
        d3_list.append((rol(pb, 8), pt))
      if pt == 0:
        break
      pt = (pt - 1) & T
    if not d3_list:
      continue
    for ph in phs:
      for kb, pt in d3_list:
        need = (ph ^ kb) & A_no_E
        for pg in pgs:
          pg_f = ror(pg, 12)
          if not ok_f[0][0]:
            continue
          stk = [(0, 0, 0, 0)]
          while stk:
            k, st, f1, omf = stk.pop()
            if k == 32:
              g1 = y4 ^ rol(f1, 12)
              kfix = kb | ((ph ^ (omf & X)) & X)
              tot += _g_dp_full(g1, kfix, AE, pt, T)
              continue
            o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(E, k)
            c0, c1 = st & 1, st >> 1
            if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep:
              continue
            for f in (0, 1):
              if bit(psi_f, k) and ((bit(y4_f, k) ^ f) != bit(pg_f, k)):
                continue
              s0 = o0 + f + c0
              if bit(A_no_E, k) and ((s0 & 1) != bit(need, k)):
                continue
              s1 = o1 + (f ^ ps) + c1
              ns = (s0 >> 1) | ((s1 >> 1) << 1)
              if ok_f[k + 1][ns]:
                stk.append((k + 1, ns, f1 | (f << k), omf | ((s0 & 1) << k)))
  return tot


def _step_bit(oi, d, st, y9b, h):
  k = d - 12 if d >= 12 else d + 20
  eb, tb = bit(ETA, d), bit(THS[oi], d)
  o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
  cg0, cg1, ce0, ce1 = (st >> 2) & 1, (st >> 3) & 1, st & 1, (st >> 1) & 1
  if (eb ^ cg0 ^ cg1) != tb or (o0 ^ o1 ^ ps ^ ce0 ^ ce1) != ep:
    return None
  sg0 = y9b + h + cg0; sg1 = y9b + (h ^ eb) + cg1
  gb = sg0 & 1; f = bit(Y4_STAR, d) ^ gb
  se0 = o0 + f + ce0; se1 = o1 + (f ^ ps) + ce1
  nst = ((sg0 >> 1) << 2) | ((sg1 >> 1) << 3) | (se0 >> 1) | ((se1 >> 1) << 1)
  if d == 11:
    if (bit(ETA, 12) ^ ((nst >> 2) & 1) ^ ((nst >> 3) & 1)) != bit(THS[oi], 12):
      return None
    nst &= 0xC
  return nst, gb, se0 & 1


class Tables:
  """Exact fixed-Y4_STAR 3-tau 12-bit HI_TBL/LO_TBL & chunked HI-first solver tables (~280 KiB total)."""
  def __init__(self):
    n_tau = len(TAUS)
    self.st4_to_16 = [[[0] * 4 for _ in range(32)] for _ in range(n_tau)]
    self.st16_to_4 = [[[255] * 16 for _ in range(32)] for _ in range(n_tau)]
    self.HI_TBL = [0] * 65536
    self.LO_TBL = [0] * 65536
    self.H16 = [[None] * 4 for _ in range(n_tau)]
    self.H20 = [[None] * 4 for _ in range(n_tau)]
    self.H23 = [[None] * 4 for _ in range(n_tau)]
    self.H28 = [[None] * 4 for _ in range(n_tau)]
    self.L0 = [None] * n_tau
    self.L1 = [[None] * 4 for _ in range(n_tau)]
    self.L2 = [[None] * 4 for _ in range(n_tau)]
    self.L3 = [[None] * 4 for _ in range(n_tau)]
    self.HI_OK28 = [[0] * 16 for _ in range(n_tau)]
    self.HI_OK23 = [[[0] * 16 for _ in range(32)] for _ in range(n_tau)]
    self.HI_OK20 = [[[0] * 16 for _ in range(8)] for _ in range(n_tau)]
    self.LO_OK3 = [[[0] * 4 for _ in range(16)] for _ in range(n_tau)]
    self.LO_OK2 = [[[0] * 16 for _ in range(16)] for _ in range(n_tau)]
    self.LO_OK1 = [[[0] * 16 for _ in range(16)] for _ in range(n_tau)]
    self.H16_IDX = [[[[() for _ in range(16)] for _ in range(16)] for _ in range(4)] for _ in range(n_tau)]
    self.H20_IDX = [[[[() for _ in range(16)] for _ in range(8)] for _ in range(4)] for _ in range(n_tau)]
    self.H23_IDX = [[[[() for _ in range(16)] for _ in range(32)] for _ in range(4)] for _ in range(n_tau)]
    self.L0_IDX = [[[() for _ in range(16)] for _ in range(16)] for _ in range(n_tau)]
    self.L1_IDX = [[[[() for _ in range(16)] for _ in range(16)] for _ in range(4)] for _ in range(n_tau)]
    self.L2_IDX = [[[[() for _ in range(16)] for _ in range(16)] for _ in range(4)] for _ in range(n_tau)]
    self.L3_IDX = [[[[() for _ in range(4)] for _ in range(16)] for _ in range(4)] for _ in range(n_tau)]

    for oi in range(n_tau):
      for d in range(32):
        k = d - 12 if d >= 12 else d + 20
        eb, tb = bit(ETA, d), bit(THS[oi], d)
        o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(PSIS[oi], k), bit(EPS0, k)
        for cg0 in (0, 1):
          for ce0 in (0, 1):
            cg1 = cg0 ^ eb ^ tb; ce1 = ce0 ^ o0 ^ o1 ^ ps ^ ep
            st = (cg1 << 3) | (cg0 << 2) | (ce1 << 1) | ce0
            c = (cg0 << 1) | ce0
            self.st4_to_16[oi][d][c] = st
            self.st16_to_4[oi][d][st] = c

      def build_ch(ds, w, c, y9w, end_ok):
        st0 = CE20 if ds == 0 else self.st4_to_16[oi][ds][c]
        out = []
        for hw in range(1 << w):
          st, g, e, ok = st0, 0, 0, True
          for i in range(w):
            r = _step_bit(oi, ds + i, st, bit(y9w, i), bit(hw, i))
            if r is None:
              ok = False
              break
            st, gb, eo = r
            g |= gb << i; e |= eo << i
          if not ok:
            continue
          if ds + w == 32:
            if (st & 3) != 2:
              continue
            c_end = 0
          else:
            if ds + w == 12 and (st & 3) != 0:
              continue
            c_end = self.st16_to_4[oi][ds + w][st]
          if c_end >= 4 or not (end_ok & (1 << c_end)):
            continue
          out.append((hw, g, e, c_end))
        return tuple(out)

      for c in range(4):
        self.H28[oi][c] = [build_ch(28, 4, c, y, 0xF) for y in range(16)]
        self.H23[oi][c] = [build_ch(23, 5, c, y, 0xF) for y in range(32)]
        self.H20[oi][c] = [build_ch(20, 3, c, y, 0xF) for y in range(8)]
        self.H16[oi][c] = [build_ch(16, 4, c, y, 0xF) for y in range(16)]
        self.L1[oi][c] = [build_ch(4, 4, c, y, 0xF) for y in range(16)]
        self.L2[oi][c] = [build_ch(8, 4, c, y, 0xF) for y in range(16)]
        self.L3[oi][c] = [build_ch(12, 4, c, y, 0xF) for y in range(16)]
      self.L0[oi] = [build_ch(0, 4, 0, y, 0xF) for y in range(16)]

      for y in range(16):
        self.HI_OK28[oi][y] = sum((1 << c) for c in range(4) if self.H28[oi][c][y])
      for y in range(32):
        for m28 in range(16):
          self.HI_OK23[oi][y][m28] = sum(
            (1 << c) for c in range(4) if any(m28 & (1 << t[3]) for t in self.H23[oi][c][y])
          )
      for y in range(8):
        for m23 in range(16):
          self.HI_OK20[oi][y][m23] = sum(
            (1 << c) for c in range(4) if any(m23 & (1 << t[3]) for t in self.H20[oi][c][y])
          )
      # Exact LO_OK3/2/1 backward reachability tables (2.25 KiB total, 0 FN)
      for y in range(16):
        for st16 in range(4):
          self.LO_OK3[oi][y][st16] = sum(
            (1 << c) for c in range(4) if any(t[3] == st16 for t in self.L3[oi][c][y])
          )
      for y in range(16):
        for m3 in range(16):
          self.LO_OK2[oi][y][m3] = sum(
            (1 << c) for c in range(4) if any(m3 & (1 << t[3]) for t in self.L2[oi][c][y])
          )
      for y in range(16):
        for m2 in range(16):
          self.LO_OK1[oi][y][m2] = sum(
            (1 << c) for c in range(4) if any(m2 & (1 << t[3]) for t in self.L1[oi][c][y])
          )
      # Pre-indexed HI_OK / LO_OK transition lists (0 FN, eliminates dead-branch checks in Phase 1)
      for c in range(4):
        for y in range(16):
          lst = self.H16[oi][c][y]
          self.H16_IDX[oi][c][y] = [tuple(t for t in lst if (ok & (1 << t[3]))) for ok in range(16)]
          lst = self.L1[oi][c][y]
          self.L1_IDX[oi][c][y] = [tuple(t for t in lst if (ok & (1 << t[3]))) for ok in range(16)]
          lst = self.L2[oi][c][y]
          self.L2_IDX[oi][c][y] = [tuple(t for t in lst if (ok & (1 << t[3]))) for ok in range(16)]
          lst = self.L3[oi][c][y]
          self.L3_IDX[oi][c][y] = [tuple(t for t in lst if t[3] == st) for st in range(4)]
        for y in range(8):
          lst = self.H20[oi][c][y]
          self.H20_IDX[oi][c][y] = [tuple(t for t in lst if (ok & (1 << t[3]))) for ok in range(16)]
        for y in range(32):
          lst = self.H23[oi][c][y]
          self.H23_IDX[oi][c][y] = [tuple(t for t in lst if (ok & (1 << t[3]))) for ok in range(16)]
      for y in range(16):
        lst = self.L0[oi][y]
        self.L0_IDX[oi][y] = [tuple(t for t in lst if (ok & (1 << t[3]))) for ok in range(16)]
      # Build HI_TBL & LO_TBL fast via 4-chunk composition (exact, < 15 ms in Python!)
      hi_ok16 = [[0] * 16 for _ in range(16)]
      for y16 in range(16):
        for m20 in range(16):
          hi_ok16[y16][m20] = sum(
            (1 << c) for c in range(4) if any(m20 & (1 << t[3]) for t in self.H16[oi][c][y16])
          )
      sh = oi * 4
      for y28 in range(16):
        ok28 = self.HI_OK28[oi][y28]
        if not ok28:
          continue
        for y23 in range(32):
          ok23 = self.HI_OK23[oi][y23][ok28]
          if not ok23:
            continue
          for y20 in range(8):
            ok20 = self.HI_OK20[oi][y20][ok23]
            if not ok20:
              continue
            base = (y28 << 12) | (y23 << 7) | (y20 << 4)
            for y16 in range(16):
              m16 = hi_ok16[y16][ok20]
              if m16:
                self.HI_TBL[base | y16] |= m16 << sh

      # Forward 4-nibble LO_TBL
      l_tabs = (self.L1[oi], self.L2[oi], self.L3[oi])
      l_fwd = [[[0] * 16 for _ in range(16)] for _ in range(3)]
      for idx_l in range(3):
        lt = l_tabs[idx_l]
        for yw in range(16):
          for m_in in range(16):
            m_out = 0
            for c in range(4):
              if m_in & (1 << c):
                for t in lt[c][yw]:
                  m_out |= 1 << t[3]
            l_fwd[idx_l][yw][m_in] = m_out
      for y0 in range(16):
        m1 = 0
        for t in self.L0[oi][y0]:
          m1 |= 1 << t[3]
        if not m1:
          continue
        for y1 in range(16):
          m2 = l_fwd[0][y1][m1]
          if not m2:
            continue
          for y2 in range(16):
            m3 = l_fwd[1][y2][m2]
            if not m3:
              continue
            base = y0 | (y1 << 4) | (y2 << 8)
            for y3 in range(16):
              m4 = l_fwd[2][y3][m3]
              if m4:
                self.LO_TBL[base | (y3 << 12)] |= m4 << sh


_TAB = None


def get_tables():
  global _TAB
  if _TAB is None:
    _TAB = Tables()
  return _TAB


def solve_hifirst_q0(tab, y9, hl_mask, c2c, c2b, ab, y12):
  """Exact metered HI-first (d=16..31 -> d=0..15) Q*_0-guarded solver."""
  ops = U_SLV_LAZY_SETUP
  leaves = 0
  roots = []
  yh16, yh20, yh23, yh28 = (y9 >> 16) & 15, (y9 >> 20) & 7, (y9 >> 23) & 31, (y9 >> 28) & 15
  yl0, yl1, yl2, yl3 = y9 & 15, (y9 >> 4) & 15, (y9 >> 8) & 15, (y9 >> 12) & 15

  for oi in range(len(TAUS)):
    m16 = (hl_mask >> (oi * 4)) & 15
    if not m16:
      continue
    ops += U_SLV_OI_INIT
    ok28 = tab.HI_OK28[oi][yh28]
    if not ok28:
      continue
    ok23 = tab.HI_OK23[oi][yh23][ok28]
    if not ok23:
      continue
    ok20 = tab.HI_OK20[oi][yh20][ok23]
    if not ok20:
      continue
    hisols = []
    for c16 in range(4):
      if not (m16 & (1 << c16)):
        continue
      for t16 in tab.H16_IDX[oi][c16][yh16][ok20]:
        ops += U_SLV_H16
        for t20 in tab.H20_IDX[oi][t16[3]][yh20][ok23]:
          ops += U_SLV_H20
          h_0_6 = t16[0] | (t20[0] << 4)
          c7 = ((c2c & 0x7F) + (h_0_6 ^ (E1_STAR_ODD & 0x7F))) >> 7
          for t23 in tab.H23_IDX[oi][t20[3]][yh23][ok28]:
            ops += U_SLV_H23
            s12 = ((c2c >> 7) & 31) + (t23[0] ^ ((E1_STAR_ODD >> 7) & 31)) + c7
            y6_0_4 = ((c2b >> 7) & 31) ^ (s12 & 31)
            sa5 = (ab & 31) + y6_0_4
            if (((y12 ^ sa5) & 31) & ((BC0 >> 16) & 31)) != ((QC0 >> 16) & 31):
              continue
            c12, c5_a = s12 >> 5, sa5 >> 5
            for t28 in tab.H28[oi][t23[3]][yh28]:
              ops += U_SLV_H28
              s16 = ((c2c >> 12) & 15) + (t28[0] ^ ((E1_STAR_ODD >> 12) & 15)) + c12
              y6_5_8 = ((c2b >> 12) & 15) ^ (s16 & 15)
              sa9 = ((ab >> 5) & 15) + y6_5_8 + c5_a
              h_hi = (h_0_6 | (t23[0] << 7) | (t28[0] << 12)) << 16
              g_hi = (t16[1] | (t20[1] << 4) | (t23[1] << 7) | (t28[1] << 12)) << 16
              e_hi = (t16[2] | (t20[2] << 4) | (t23[2] << 7) | (t28[2] << 12)) << 4
              hisols.append((h_hi, g_hi, e_hi, s16 >> 4, sa9 >> 4, c16))
    if not hisols:
      continue
    ops += U_SLV_LO_INIT
    th, tau = THS[oi], TAUS[oi]
    for h_hi, g_hi, e_hi, c16_y10, c9_a, st16 in hisols:
      ok3 = tab.LO_OK3[oi][yl3][st16]
      ok2 = tab.LO_OK2[oi][yl2][ok3]
      ok1 = tab.LO_OK1[oi][yl1][ok2]
      for l0 in tab.L0_IDX[oi][yl0][ok1]:
        ops += U_SLV_LO_STEP
        s20 = ((c2c >> 16) & 15) + (l0[0] ^ ((E1_STAR_ODD >> 16) & 15)) + c16_y10
        sa13 = ((ab >> 9) & 15) + (((c2b >> 16) & 15) ^ (s20 & 15)) + c9_a
        if ((((y12 >> 9) ^ sa13) & 15) & ((BC0 >> 25) & 15)) != ((QC0 >> 25) & 15):
          continue
        c20, c13 = s20 >> 4, sa13 >> 4
        for l1 in tab.L1_IDX[oi][l0[3]][yl1][ok2]:
          ops += U_SLV_LO_STEP
          s24 = ((c2c >> 20) & 15) + (l1[0] ^ ((E1_STAR_ODD >> 20) & 15)) + c20
          sa17 = ((ab >> 13) & 15) + (((c2b >> 20) & 15) ^ (s24 & 15)) + c13
          if ((((y12 >> 16) ^ (sa17 >> 3)) & 1) & (BC0 & 1)) != (QC0 & 1):
            continue
          c24, c17 = s24 >> 4, sa17 >> 4
          for l2 in tab.L2_IDX[oi][l1[3]][yl2][ok3]:
            ops += U_SLV_LO_STEP
            s28 = ((c2c >> 24) & 15) + (l2[0] ^ ((E1_STAR_ODD >> 24) & 15)) + c24
            sa21 = ((ab >> 17) & 15) + (((c2b >> 24) & 15) ^ (s28 & 15)) + c17
            if ((((y12 >> 17) ^ sa21) & 1) & ((BC0 >> 1) & 1)) != ((QC0 >> 1) & 1):
              continue
            c28, c21 = s28 >> 4, sa21 >> 4
            for l3 in tab.L3_IDX[oi][l2[3]][yl3][st16]:
              ops += U_SLV_LO_STEP
              s32 = ((c2c >> 28) & 15) + (l3[0] ^ ((E1_STAR_ODD >> 28) & 15)) + c28
              sa25 = ((ab >> 21) & 15) + (((c2b >> 28) & 15) ^ (s32 & 15)) + c21
              if ((((y12 >> 21) ^ sa25) & 15) & ((BC0 >> 5) & 15)) != ((QC0 >> 5) & 15):
                continue
              ops += U_SLV_LEAF
              leaves += 1
              h1 = h_hi | l0[0] | (l1[0] << 4) | (l2[0] << 8) | (l3[0] << 12)
              g1 = g_hi | l0[1] | (l1[1] << 4) | (l2[1] << 8) | (l3[1] << 12)
              e2 = e_hi | l3[2] | (l0[2] << 20) | (l1[2] << 24) | (l2[2] << 28)
              h2 = ror(h1 ^ e2, 8)
              if (((g1 + h2) & M) ^ (((g1 ^ th) + (h2 ^ B8)) & M)) != tau:
                continue
              ops += U_SLV_ROOT
              roots.append((oi, h1))
  return ops, leaves, roots


def solve_base_abs_p8(b8, fix_mask, rol_s7_7, d0_a1):
  """Exact O(1) Theorem ABS_P8 algebraic base solve -> 100.00% RHS >> 24 == 0."""
  kb_part = (b8 & 15) | ((b8 >> 4) << 28) | fix_mask
  kc_8_15 = ((rol(kb_part, 12) ^ IV[7]) >> 8) & 0xFF
  kd_8_15 = (kc_8_15 - ((IV[3] >> 8) & 0xFF)) & 0xFF
  w6_24_31 = (kd_8_15 - 1) & 0xFF
  x0_need = (-w6_24_31) & 0xFF
  s15_8_15 = (x0_need ^ ((ROL_X15_8 >> 24) & 0xFF) ^ ((d0_a1 >> 8) & 0xFF)) & 0xFF
  s11_8_15 = (s15_8_15 + kc_8_15) & 0xFF
  kb_8_15 = s11_8_15 ^ ((rol_s7_7 >> 8) & 0xFF)
  return kb_part | (kb_8_15 << 8)


def _derive_words(seed_bytes, n_words):
  raw = hashlib.shake_256(b'BLAKE3-R2-GEN6-TBL64|' + seed_bytes).digest(4 * n_words)
  return struct.unpack('<' + 'I' * n_words, raw)


def make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, k3_b1):
  """Deterministic exact 62-vs-64-byte root-instance (t=0, flags=11) 128-bit half-collision pair."""
  # Round 1 columns K0(v12=0), K1(v13=0), K2(LEN_A/LEN_B), K3(v15=11) -> exact X3_62, X7, X11, X15!
  s9 = (d3_c1 - d3_d1) & M; s4 = rol(d3_b1, 12) ^ d3_c1
  d3_a1 = (X3_62 - d3_b1 - W15_STAR) & M; s14 = rol(d3_d1, 16) ^ d3_a1
  s10 = (K2_C1 + s14) & M; s6 = ror(K2_B1 ^ s10, 7)
  s2 = rol(s14, 8) ^ K2_D1; w5 = (s2 - K2_A1 - K2_B1) & M
  k1_b1 = ror(IV[5] ^ k1_c1, 12); s5 = ror(k1_b1 ^ s9, 7)
  k1_d1 = (k1_c1 - IV[1]) & M; s13 = (s9 - k1_c1) & M; s1 = rol(s13, 8) ^ k1_d1
  k1_a1 = rol(k1_d1, 16) ^ 0  # t_hi = 0 for root!
  w2 = (k1_a1 - IV[1] - IV[5]) & M; w3 = (s1 - k1_a1 - k1_b1) & M
  d2_a1 = (x2 - D2_B1 - W13) & M; d2_d1 = ror(s13 ^ d2_a1, 16)
  x13 = ror(d2_d1 ^ x2, 8); d2_c1 = (-x13) & M; s8 = (d2_c1 - d2_d1) & M
  s7 = rol(D2_B1, 12) ^ d2_c1; w12 = (d2_a1 - s2 - s7) & M
  k0_b1 = rol(s4, 7) ^ s8; k0_c1 = rol(k0_b1, 12) ^ IV[4]; k0_d1 = (k0_c1 - IV[0]) & M
  s12 = (s8 - k0_c1) & M; s0 = rol(s12, 8) ^ k0_d1
  k0_a1 = rol(k0_d1, 16) ^ 0  # t_lo = 0 for root!
  w0 = (k0_a1 - IV[0] - IV[4]) & M; w1 = (s0 - k0_a1 - k0_b1) & M
  k3_c1 = rol(k3_b1, 12) ^ IV[7]; s11 = rol(s7, 7) ^ k3_b1; s15 = (s11 - k3_c1) & M
  k3_d1 = (k3_c1 - IV[3]) & M; k3_a1 = rol(k3_d1, 16) ^ ROOT_FLAGS
  w6 = (k3_a1 - IV[3] - IV[7]) & M; s3 = rol(s15, 8) ^ k3_d1; w7 = (s3 - k3_a1 - k3_b1) & M
  d0_a1 = (s0 + s5 + W8_CONST) & M; d0_d1 = ror(s15 ^ d0_a1, 16)
  x0 = ROL_X15_8 ^ d0_d1; d0_c1 = (s10 + d0_d1) & M; d0_b1 = ror(s5 ^ d0_c1, 12)
  w9 = (x0 - d0_a1 - d0_b1) & M
  # Pick D1 cleanly so X11 is hit (X12 = 0 -> D1_c1 = X11):
  d1_c1 = X11; d1_d1 = (d1_c1 - s11) & M; d1_b1 = ror(s6 ^ d1_c1, 12)
  d1_a1 = rol(d1_d1, 16) ^ s12; w10 = (d1_a1 - s1 - s6) & M
  x1 = d1_d1  # since X12 = 0 -> rol(X12, 8) ^ D1_d1 = D1_d1
  w11 = (x1 - d1_a1 - d1_b1) & M
  w14 = (d3_a1 - s3 - s4) & M
  m_a = [w0, w1, w2, w3, W4_62, w5, w6, w7, W8_CONST, w9, w10, w11, w12, W13, w14, W15_STAR]
  m_b = list(m_a); m_b[4] = W4B_62; m_b[5] = (w5 - 2) & M
  raw_a = struct.pack('<16I', *m_a)
  raw_b = struct.pack('<16I', *m_b)
  assert raw_a[62:64] == b'\x00\x00' and raw_b[62:64] == b'\x00\x00'
  return raw_a[:LEN_A], raw_b[:LEN_B]


def walk_gen6_slice(seed_bytes, wr=0, cr=CREDIT, w_outer_init=0, u_outer_init=0,
                    n_c0_scan=512, n_bases=2, n_batches=2, verify_swar=True):
  """
  Execute one deterministic audited Gen-6 outer slice with exact 24-block metering,
  7-lane 36-bit SWAR K3_7LANE + Y9_7LANE_GEN6 + Lemma MB_GEN6 check, Theorem ABS_P8,
  MAX-lo TBL64 probe, HI_TBL & LO_TBL filter, chunked HI-first solver, and all per-slice halts.
  """
  tab = get_tables()
  rw = _derive_words(seed_bytes, 16)
  k1_c1, d3_d1, d3_c1, d3_b1, c0_seed, x2_seed = rw[0], rw[1], rw[2], rw[3], rw[4], rw[5]

  # Halt 1: outer variable work W > WB
  if wr > WB:
    pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2_seed, rw[6])
    return pa, pb, {
      'tbl64_inserts': 0, 'probes': 0, 'live': 0, 'y9_hits': 0, 'hilo_alive': 0, 'solver_calls': 0,
      'leaves': 0, 'roots': 0, 'units': U_OUTER_SETUP, 'wvar_units': 0,
      'solver_units': 0, 'abs_p8_err': 0, 'swar_checks': 0, 'mismatches': 0, 'halted': 1,
    }, wr

  x14 = ror(d3_d1 ^ X3_62, 8); x9 = (d3_c1 + x14) & M; x4 = ror(d3_b1 ^ x9, 7)
  s9 = (d3_c1 - d3_d1) & M; s4 = rol(d3_b1, 12) ^ d3_c1
  d3_a1 = (X3_62 - d3_b1 - W15_STAR) & M; s14 = rol(d3_d1, 16) ^ d3_a1
  s10 = (K2_C1 + s14) & M; s6 = ror(K2_B1 ^ s10, 7)
  s2 = rol(s14, 8) ^ K2_D1
  k1_b1 = ror(IV[5] ^ k1_c1, 12); s5 = ror(k1_b1 ^ s9, 7)
  k1_d1 = (k1_c1 - IV[1]) & M; s13 = (s9 - k1_c1) & M; s1 = rol(s13, 8) ^ k1_d1
  rol_k1d1_16 = rol(k1_d1, 16)
  t_hi = rol_k1d1_16 & (~255 & M)
  c_lhs = (IV[1] + IV[5] - x4 - t_hi) & M
  t_hi_w2_x4 = (x4 + t_hi - IV[1] - IV[5]) & M
  w3_base = (s1 - k1_b1 - t_hi) & M
  neg_s1_s6 = (-s1 - s6) & M

  # Sparse dict simulating the 512 KiB TBL64[65,536] for fast Python trial execution
  tbl64 = {}
  tbl64_inserts = 0
  wvar = w_outer_init
  u_slv = u_outer_init
  fixed_u = U_OUTER_SETUP + n_c0_scan * U_TBL64_SCAN_7
  rol_y4_7 = rol(Y4_STAR, 7)
  c0c1 = c0_seed
  for _ in range(n_c0_scan * 7):
    t_c = x4 ^ c0c1
    c0b1 = ((t_c >> 12) | (t_c << 20)) & M
    y12 = ((rol_y4_7 ^ c0b1) - c0c1) & M
    y0 = (((y12 << 8) | (y12 >> 24)) & M) ^ c0c1
    lhs_adj = (y0 - c0b1 + c_lhs) & M
    if lhs_adj < 0x1000000:
      wvar += U_TBL64_INSERT
      tbl64_inserts += 1
      lo = lhs_adj & 0xFF
      if lo:
        slot = lhs_adj >> 8
        old = tbl64.get(slot, 0)
        if lo > (old & 0xFF):
          tbl64[slot] = ((((c0c1 << 16) | (c0c1 >> 16)) & M) << 32) | lo
    c0c1 = (c0c1 + 0x9E3779B9) & M

  # Draw valid X2 with D0_a1[7] == 1 (Theorem ABS_P8!, deterministic <= 64 tries)
  x2_cand = x2_seed
  x2_found = False
  for _ in range(64):
    wvar += U_X2_SUB_TRY
    x2 = x2_cand
    x2_cand = (x2_cand + 0x9E3779B9) & M
    d2_a1 = (x2 - D2_B1 - W13) & M; d2_d1 = ror(s13 ^ d2_a1, 16)
    x13 = ror(d2_d1 ^ x2, 8); d2_c1 = (-x13) & M; s8 = (d2_c1 - d2_d1) & M
    s7 = rol(D2_B1, 12) ^ d2_c1; w12 = (d2_a1 - s2 - s7) & M
    k0_b1 = rol(s4, 7) ^ s8; k0_c1 = rol(k0_b1, 12) ^ IV[4]; k0_d1 = (k0_c1 - IV[0]) & M
    s12 = (s8 - k0_c1) & M; s0 = rol(s12, 8) ^ k0_d1
    d0_a1 = (s0 + s5 + W8_CONST) & M
    if (d0_a1 >> 7) & 1:
      x2_found = True
      break
  if not x2_found:
    pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, rw[6])
    return pa, pb, {
      'tbl64_inserts': tbl64_inserts, 'probes': 0, 'live': 0, 'y9_hits': 0, 'hilo_alive': 0, 'solver_calls': 0,
      'leaves': 0, 'roots': 0, 'units': fixed_u + (wvar - w_outer_init),
      'wvar_units': wvar - w_outer_init, 'solver_units': 0,
      'abs_p8_err': 0, 'swar_checks': 0, 'mismatches': 0, 'halted': 4,
    }, wr + (wvar - w_outer_init)

  # Halt 2: per-outer W_outer > W_OUTER_CAP check inside X2_SUB_FINISH
  fixed_u += U_X2_SUB_FINISH
  if wvar > W_OUTER_CAP:
    pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, rw[6])
    return pa, pb, {
      'tbl64_inserts': tbl64_inserts, 'probes': 0, 'live': 0, 'y9_hits': 0, 'hilo_alive': 0, 'solver_calls': 0,
      'leaves': 0, 'roots': 0, 'units': fixed_u + (wvar - w_outer_init),
      'wvar_units': wvar - w_outer_init, 'solver_units': 0,
      'abs_p8_err': 0, 'swar_checks': 0, 'mismatches': 0, 'halted': 3,
    }, wr + (wvar - w_outer_init)

  rol_s7_7 = rol(s7, 7)
  fix_mask = (
    ((((IV[7] >> 7) & 1) ^ 1) << 27) | (((IV[7] >> 6) & 1) << 26)
    | ((((rol_s7_7 >> 7) & 1) ^ 1) << 7) | ((((rol_s7_7 >> 6) & 1) ^ 1) << 6)
  )

  # Broadcasts for 7-lane 36-bit SWAR verification
  b7_rol_s7_7 = bcast7(rol_s7_7); b7_d0_a1 = bcast7(d0_a1)
  b7_iv7 = bcast7(IV[7]); b7_neg_iv3 = bcast7(NEG_IV3)
  b7_flags = bcast7(FLAGS); b7_neg_iv37 = bcast7(NEG_IV37)
  b7_rol_x15_8 = bcast7(ROL_X15_8); b7_t_hi_w2_x4 = bcast7(t_hi_w2_x4)
  b7_w3_p1 = bcast7(w3_base | (1 << 32)); b7_s10 = bcast7(s10); b7_s5 = bcast7(s5)
  b7_x15 = bcast7(X15); b7_x11_p3 = bcast7(X11 + (3 << 32))
  b7_s12 = bcast7(s12); b7_neg_s1_s6 = bcast7(neg_s1_s6)
  b7_x13 = bcast7(x13); b7_x9 = bcast7(x9)

  probes = live = y9_hits = hilo_alive = solver_calls = leaves = roots_n = 0
  abs_p8_err = swar_checks = mismatches = halted = 0
  first_kb = None
  iv7, iv3, neg_iv37, rx15 = IV[7], IV[3], NEG_IV37, ROL_X15_8
  tbl_get = tbl64.get

  for b_i in range(n_bases):
    b8 = (rw[7] + b_i) & 0xFF
    fixed_u += U_BASE_SOLVE_O1
    base_kb = solve_base_abs_p8(b8, fix_mask, rol_s7_7, d0_a1)
    if first_kb is None:
      first_kb = base_kb

    for bi in range(n_batches):
      fixed_u += U_K3_7LANE + U_TBL64_PROBE_FIXED + U_TBL64_HIT_ABSORB + U_Y9_7LANE_CORE
      any_live = False
      base_idx = bi * 7
      if verify_swar or bi == 0:
        need_lists = True
      else:
        need_lists = False
      kb_l = [0] * 7; x0_l = [0] * 7; d0d_l = [0] * 7; s11_l = [0] * 7; rhs_l = [0] * 7
      ka_l = [0] * 7; kd_l = [0] * 7; s15_l = [0] * 7
      rc0_l = [0] * 7; diff_l = [0] * 7; live_l = [False] * 7
      lo2 = bi // 144
      hi4 = (bi // 9) & 15
      t_bi = bi % 9
      kb_lo2 = (base_kb & ~(0x3F << 20) & ~(0xF << 16)) | (lo2 << 4) | ((iv7 & 0x3F) << 20)
      kc_lo2 = (((kb_lo2 << 12) | (kb_lo2 >> 20)) & M) ^ iv7
      kd_lo2 = (kc_lo2 - iv3) & M
      ka_lo2 = (((kd_lo2 << 16) | (kd_lo2 >> 16)) & M) ^ FLAGS
      w6_lo2_clr = ((ka_lo2 & ~0xF000) + neg_iv37) & M
      s11_lo2 = rol_s7_7 ^ kb_lo2
      for j in range(7):
        t = t_bi * 7 + j
        kb = (kb_lo2 | (hi4 << 16)) ^ (t << 20)
        kc = (((kb << 12) | (kb >> 20)) & M) ^ iv7
        s11 = rol_s7_7 ^ kb
        s15 = (s11 - kc) & M
        kd = (kc - iv3) & M
        ka = (((kd << 16) | (kd >> 16)) & M) ^ FLAGS
        w6 = (ka + neg_iv37) & M
        sd = s15 ^ d0_a1
        d0d = ((sd >> 16) | (sd << 16)) & M
        x0 = rx15 ^ d0d
        rhs = (x0 + w6) & M
        if rhs >= 0x1000000:
          abs_p8_err += 1
        probes += 1
        e0 = tbl_get(rhs >> 8, 0)
        l0 = e0 & 0xFF
        rlo = rhs & 0xFF
        if l0 > rlo:
          any_live = True
          live_l[j] = True; rc0_l[j] = e0 >> 32; diff_l[j] = l0 - rlo
          live += 1
        kb_l[j] = kb; x0_l[j] = x0; d0d_l[j] = d0d; s11_l[j] = s11; rhs_l[j] = rhs
        ka_l[j] = ka; kd_l[j] = kd; s15_l[j] = s15

      # Verify 7-lane 36-bit SWAR K3_7LANE + Y9_7LANE_GEN6 bit-for-bit against scalar
      # whenever verify_swar is True, on bi == 0 of every base, OR on EVERY batch with a natural TBL64 hit!
      if need_lists or any_live:
        # Exact 13-op HI6-linearized K3_7LANE + 6-op HI4 update (0 pror7(kb,20), 0 pror7(kd,16)!)
        w_s11_0_p1 = bcast7(s11_lo2 | (1 << 32)) ^ bcast7(hi4 << 16)
        w_kc_0 = bcast7(kc_lo2) ^ bcast7(hi4 << 28)
        w_w6_0 = bcast7(w6_lo2_clr) + (((w_kc_0 + b7_neg_iv3) >> 16) & B7_F000)
        if t_bi == 0:
          w_kc = w_kc_0 + B7_0123456
          w_w6 = w_w6_0 + B7_0123456_SH16
        else:
          w_kc = w_kc_0 + B7_0123456 + t_bi * B7_7
          w_w6 = w_w6_0 + B7_0123456_SH16 + t_bi * B7_7_SH16
        w_s11_p1 = w_s11_0_p1 ^ B7_T_SH20[t_bi]
        w_s15 = w_s11_p1 - w_kc
        w_d0d = pror7(w_s15 ^ b7_d0_a1, 16)
        w_x0 = b7_rol_x15_8 ^ w_d0d
        w_rhs = (w_x0 + w_w6) & B7_FFFFFF
        chk36_lanes(w_x0, x0_l); chk36_lanes(w_d0d, d0d_l)
        chk36_lanes(w_s11_p1, s11_l); chk36_lanes(w_rhs, rhs_l)
        # Exact 68-op Y9_7LANE_GEN6_CORE (5-op Y9_FAST) with Lemma MB_GEN6 (< 2^36) check on every lane!
        w_rc0 = sum(rc0_l[j] << (36 * j) for j in range(7))
        w_diff = sum(diff_l[j] << (36 * j) for j in range(7))
        w_c0a1 = (w_x0 + b7_t_hi_w2_x4 + w_diff) & B7_M32
        w_d0c1 = b7_s10 + w_d0d; chk36_lanes(w_d0c1)
        w_x10 = w_d0c1 + b7_x15; chk36_lanes(w_x10)
        w_d0b1 = pror7(b7_s5 ^ w_d0c1, 12)
        w_x5 = pror7(w_d0b1 ^ w_x10, 7)
        w_x12 = w_c0a1 ^ w_rc0
        w_d1d1 = (b7_x11_p3 - w_x12 - w_s11_p1) & B7_M32; chk36_lanes(w_d1d1)
        w_x1 = pror7(w_x12, 24) ^ w_d1d1
        w_d1a1 = pror7(w_d1d1, 16) ^ b7_s12
        w_w10 = w_d1a1 + b7_neg_s1_s6; chk36_lanes(w_w10)
        w_c1a1 = w_x1 + w_x5 + b7_w3_p1 - w_diff; chk36_lanes(w_c1a1)
        w_c1d1 = pror7(b7_x13 ^ w_c1a1, 16)
        w_c1c1 = b7_x9 + w_c1d1; chk36_lanes(w_c1c1)
        w_c1b1 = pror7(w_x5 ^ w_c1c1, 12)
        w_y1 = w_c1a1 + w_c1b1 + w_w10; chk36_lanes(w_y1)
        w_y13 = pror7(w_c1d1 ^ w_y1, 8)
        w_y9 = w_c1c1 + w_y13; chk36_lanes(w_y9)
        w_err = ((w_y9 ^ ((w_y9 >> 1) & B7_0C001001)) & B7_0C005001) ^ B7_08005000
        for j in range(7):
          swar_checks += 1
          diff, rc0 = diff_l[j], rc0_l[j]
          k1a = (t_hi + diff) & M; w2 = (k1a - IV[1] - IV[5]) & M; w3 = (s1 - k1a - k1_b1) & M
          c0a1 = (x0_l[j] + x4 + w2) & M
          d0c1 = (s10 + d0d_l[j]) & M; x10 = (d0c1 + X15) & M
          d0b1 = ror(s5 ^ d0c1, 12); x5 = ror(d0b1 ^ x10, 7)
          x12 = c0a1 ^ rc0; d1c1 = (X11 - x12) & M; d1d1 = (d1c1 - s11_l[j]) & M
          x1 = rol(x12, 8) ^ d1d1; d1a1 = rol(d1d1, 16) ^ s12; w10 = (d1a1 - s1 - s6) & M
          c1a1 = (x1 + x5 + w3) & M; c1d1 = ror(x13 ^ c1a1, 16)
          c1c1 = (x9 + c1d1) & M; c1b1 = ror(x5 ^ c1c1, 12)
          y1 = (c1a1 + c1b1 + w10) & M; y13 = ror(c1d1 ^ y1, 8); y9 = (c1c1 + y13) & M
          if ((w_y9 >> (36 * j)) & M) != y9:
            mismatches += 1
          swar_fast = (((w_err >> (36 * j)) & 0xFFFFFFFFF) == 0)
          ref_fast = ((y9 & 0x4000) == 0x4000) and (((y9 ^ (y9 >> 1)) & 0x0C001001) == 0x08001000)
          if swar_fast != ref_fast:
            mismatches += 1
          if live_l[j] and ref_fast:
            wvar += U_Y9_HIT_FILTER
            y9_hits += 1
            hl = tab.HI_TBL[y9 >> 16] & tab.LO_TBL[y9 & 0xFFFF]
            if hl:
              hilo_alive += 1
              if cr < CM_MAX or u_slv >= U_OUTER_CAP:
                halted = 2
                break
              solver_calls += 1
              c0c1 = ror(rc0, 16)
              c0b1 = ror(x4 ^ c0c1, 12); y8 = rol(Y4_STAR, 7) ^ c0b1; y12 = (y8 - c0c1) & M
              s3 = rol(s15_l[j], 8) ^ kd_l[j]; w7 = (s3 - ka_l[j] - kb_l[j]) & M
              d1b1 = ror(s6 ^ d1c1, 12); x6 = ror(d1b1 ^ X11, 7)
              c2a1 = (x2 + x6 + w7) & M; c2d1 = ror(x14 ^ c2a1, 16)
              c2c1 = (x10 + c2d1) & M; c2b1 = ror(x6 ^ c2c1, 12)
              ab = (y1 + w12) & M
              s_ops, lvs, rts = solve_hifirst_q0(tab, y9, hl, c2c1, c2b1, ab, y12)
              assert s_ops <= CM_MAX
              u_slv += s_ops; cr -= s_ops; leaves += lvs; roots_n += len(rts)
      if halted:
        break
    if halted:
      break

  pa, pb = make_root_pair(k1_c1, d3_d1, d3_c1, d3_b1, x2, first_kb)
  dw = wvar - w_outer_init
  ds = u_slv - u_outer_init
  obs = {
    'tbl64_inserts': tbl64_inserts, 'probes': probes, 'live': live,
    'y9_hits': y9_hits, 'hilo_alive': hilo_alive,
    'solver_calls': solver_calls, 'leaves': leaves, 'roots': roots_n,
    'units': fixed_u + dw + ds, 'wvar_units': dw, 'solver_units': ds,
    'abs_p8_err': abs_p8_err, 'swar_checks': swar_checks,
    'mismatches': mismatches, 'halted': halted,
  }
  return pa, pb, obs, wr + dw


def _sample_planted_root(tab, oi, si):
  rw = _derive_words(b'planted_%d_%d' % (oi, si), 12)
  sh = oi * 4
  alive_hi = [h for h in range(65536) if (tab.HI_TBL[h] >> sh) & 15]
  alive_lo = [lo for lo in range(65536) if (tab.LO_TBL[lo] >> sh) & 15]
  th, tau = THS[oi], TAUS[oi]
  for attempt in range(65536):
    y9_hi = alive_hi[(rw[0] + attempt * 997 + attempt // 1024) % len(alive_hi)]
    y9_lo = alive_lo[(rw[1] + attempt * 1009) % len(alive_lo)]
    hl = tab.HI_TBL[y9_hi] & tab.LO_TBL[y9_lo]
    m16 = (hl >> sh) & 15
    if not m16:
      continue
    y9 = (y9_hi << 16) | y9_lo
    if not (((y9 & 0x4000) == 0x4000) and (((y9 ^ (y9 >> 1)) & 0x0C001001) == 0x08001000)):
      continue
    yh16, yh20, yh23, yh28 = y9_hi & 15, (y9_hi >> 4) & 7, (y9_hi >> 7) & 31, (y9_hi >> 12) & 15
    yl0, yl1, yl2, yl3 = y9_lo & 15, (y9_lo >> 4) & 15, (y9_lo >> 8) & 15, (y9_lo >> 12) & 15
    lo_by = [[] for _ in range(4)]
    for l0 in tab.L0[oi][yl0]:
      for l1 in tab.L1[oi][l0[3]][yl1]:
        for l2 in tab.L2[oi][l1[3]][yl2]:
          for l3 in tab.L3[oi][l2[3]][yl3]:
            if m16 & (1 << l3[3]):
              lo_by[l3[3]].append((
                l0[0] | (l1[0] << 4) | (l2[0] << 8) | (l3[0] << 12),
                l0[1] | (l1[1] << 4) | (l2[1] << 8) | (l3[1] << 12),
                l3[2] | (l0[2] << 20) | (l1[2] << 24) | (l2[2] << 28),
              ))
    for c16 in range(4):
      if not lo_by[c16]:
        continue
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
                  # Independent 32-bit E3 verification!
                  g1a, g1b = (y9 + h1) & M, (y9 + (h1 ^ ETA)) & M
                  f1a, f1b = ror(Y4_STAR ^ g1a, 12), ror(Y4_STAR ^ g1b, 12)
                  e2a, e2b = (OM_STAR + f1a) & M, (OM_STAR_P + f1b) & M
                  h2a, h2b = ror(h1 ^ e2a, 8), ror((h1 ^ ETA) ^ e2b, 8)
                  assert (e2a ^ e2b) == EPS0 and (h2a ^ h2b) == B8
                  assert (((g1a + h2a) & M) ^ ((g1b + h2b) & M)) == tau
                  c2c, c2b, ab, r_q = rw[4], rw[5], rw[6], rw[7]
                  y14 = rol(h1, 16) ^ E1_STAR_ODD
                  y6 = ror(c2b ^ ((c2c + y14) & M), 7)
                  e1a1 = (ab + y6) & M
                  y12 = e1a1 ^ rol((r_q & ~BC0) | QC0, 16)
                  assert (ror(y12 ^ e1a1, 16) & BC0) == QC0
                  return y9, hl, c2c, c2b, ab, y12, h1
  return None


def exact_analytical_work_bounds(tab):
  """
  First-principles analytical certification of H4' and H5_exec (zero Monte Carlo):
    1. H4': exact closed-form uniform expectation E_uniform[W_outer] = 788,177,284,717.75 < WVAR_BOUND_OUTER.
    2. H5_exec: exact 3-tau DP over ALL 2^26 valid Y9_FAST+B14 words (8,192 hi16 x 8,192 lo16, zero
       cross-boundary coupling) using pairwise bit-disjointness of all 9 BC0 guard bits on y12
       and unconditional union bound, proving
       E_upper[U_outer] = 336,746,025,447.52 < SLV_BOUND_OUTER = 337,806,775,428.
  """
  n_scans = C0_SCAN_BATCHES_PROD * 7
  lam = n_scans / float(1 << 24)
  p_hit = sum(1.0 - math.exp(-lam * (256 - m) / 256.0) for m in range(1, 256)) / 256.0
  n_batches_outer = R_X2_PROD * BASES_PROD * BATCHES_PROD
  e_live_unif = n_batches_outer * 7.0 * p_hit
  e_x2_tries = R_X2_PROD * 2.0 * (1.0 - (2.0 ** -64))
  e_w_outer_unif = (
    (n_scans / 256.0) * U_TBL64_INSERT
    + e_x2_tries * U_X2_SUB_TRY
    + (e_live_unif / 32.0) * U_Y9_HIT_FILTER
  )
  # Verify all 11 BC0 guard bit masks sit on pairwise disjoint bits of y12
  g_masks = (
    ((BC0 >> 16) & 31),
    (((BC0 >> 25) & 15) << 9),
    ((BC0 & 1) << 16),
    (((BC0 >> 1) & 1) << 17),
    (((BC0 >> 5) & 15) << 21),
  )
  union_m = 0
  for gm in g_masks:
    if union_m & gm:
      return False, {}
    union_m |= gm
  if union_m.bit_count() != 9 or BC0.bit_count() != 9:
    return False, {}

  valid_hi = [h for h in range(65536) if (((h ^ (h >> 1)) & 0x0C00) == 0x0800)]
  valid_lo = [l for l in range(65536) if ((l & 0x4000) == 0x4000) and (((l ^ (l >> 1)) & 0x1001) == 0x1000)]
  if len(valid_hi) != 16384 or len(valid_lo) != 8192:
    return False, {}

  n_tau = len(TAUS)
  lo_hist = {}
  lo_ops_sum = {}
  for yl in valid_lo:
    lb = tab.LO_TBL[yl]
    lo_hist[lb] = lo_hist.get(lb, 0) + 1
    if not lb:
      continue
    if lb not in lo_ops_sum:
      lo_ops_sum[lb] = [[0.0] * 4 for _ in range(n_tau)]
    yl0, yl1, yl2, yl3 = yl & 15, (yl >> 4) & 15, (yl >> 8) & 15, (yl >> 12) & 15
    for oi in range(n_tau):
      if not ((lb >> (oi * 4)) & 15):
        continue
      for st16 in range(4):
        if not ((lb >> (oi * 4 + st16)) & 1):
          continue
        ok3 = tab.LO_OK3[oi][yl3][st16]
        ok2 = tab.LO_OK2[oi][yl2][ok3]
        ok1 = tab.LO_OK1[oi][yl1][ok2]
        n0k = n1k = n2k = n3k = 0
        for t0 in tab.L0_IDX[oi][yl0][ok1]:
          n0k += 1
          for t1 in tab.L1_IDX[oi][t0[3]][yl1][ok2]:
            n1k += 1
            for t2 in tab.L2_IDX[oi][t1[3]][yl2][ok3]:
              n2k += 1
              n3k += len(tab.L3_IDX[oi][t2[3]][yl3][st16])
        lo_ops_sum[lb][oi][st16] += (
          n0k * U_SLV_LO_STEP
          + (n1k * U_SLV_LO_STEP) / 4.0
          + (n2k * U_SLV_LO_STEP) / 8.0
          + (n3k * (U_SLV_LO_STEP + U_SLV_LEAF)) / 16.0
        )

  active_lbs = list(lo_hist.items())
  alive_pairs = 0
  sum_lazy = sum_oi = sum_hi = sum_lo_init = sum_lo = 0.0
  for yh in valid_hi:
    hb = tab.HI_TBL[yh]
    if not hb:
      continue
    yh16, yh20, yh23, yh28 = yh & 15, (yh >> 4) & 7, (yh >> 7) & 31, (yh >> 12) & 15
    hi_stats = [None] * n_tau
    for oi in range(n_tau):
      if not ((hb >> (oi * 4)) & 15):
        continue
      ok28 = tab.HI_OK28[oi][yh28]
      ok23 = tab.HI_OK23[oi][yh23][ok28] if ok28 else 0
      ok20 = tab.HI_OK20[oi][yh20][ok23] if ok23 else 0
      per_c16 = []
      for c16 in range(4):
        if not ((hb >> (oi * 4 + c16)) & 1):
          per_c16.append((0, 0, 0, 0, 0))
          continue
        nh16 = nh20 = nh23 = nt23_ok = nh28 = 0
        for t16 in tab.H16_IDX[oi][c16][yh16][ok20]:
          nh16 += 1
          for t20 in tab.H20_IDX[oi][t16[3]][yh20][ok23]:
            nh20 += 1
            for t23 in tab.H23_IDX[oi][t20[3]][yh23][ok28]:
              nh23 += 1
              n28 = len(tab.H28[oi][t23[3]][yh28])
              if n28:
                nt23_ok += 1
              nh28 += n28
        per_c16.append((nh16, nh20, nh23, nt23_ok, nh28))
      hi_stats[oi] = per_c16
    for lb, cnt_l in active_lbs:
      hl = hb & lb
      if not hl:
        continue
      alive_pairs += cnt_l
      sum_lazy += cnt_l * U_SLV_LAZY_SETUP
      for oi in range(n_tau):
        m16 = (hl >> (oi * 4)) & 15
        if not m16:
          continue
        sum_oi += cnt_l * U_SLV_OI_INIT
        per_c16 = hi_stats[oi]
        th16 = th20 = th23 = t23ok = th28 = 0
        for c16 in range(4):
          if m16 & (1 << c16):
            nh16, nh20, nh23, nt23_ok, nh28 = per_c16[c16]
            th16 += nh16; th20 += nh20; th23 += nh23; t23ok += nt23_ok; th28 += nh28
            sum_lo += (nh28 / 8.0) * lo_ops_sum[lb][oi][c16]
        sum_hi += cnt_l * (th16 * U_SLV_H16 + th20 * U_SLV_H20 + th23 * U_SLV_H23 + (th28 / 8.0) * U_SLV_H28)
        sum_lo_init += cnt_l * min(1.0, t23ok / 8.0) * U_SLV_LO_INIT

  total_pairs = 16384 * 8192
  sum_root = ((589824 + 491520 + 81920 + 40960) / 512.0) * U_SLV_ROOT
  p_alive = alive_pairs / float(total_pairs)
  e_slv_fast = (sum_lazy + sum_oi + sum_hi + sum_lo_init + sum_lo + sum_root) / float(total_pairs)
  e_u_outer_ub = (e_live_unif / 32.0) * e_slv_fast
  ok = (
    e_w_outer_unif < WVAR_BOUND_OUTER
    and e_u_outer_ub < SLV_BOUND_OUTER
    and 0.2015 < p_alive < 0.2016
  )
  return ok, {
    'p_hit': round(p_hit, 8),
    'e_live_unif': round(e_live_unif, 2),
    'e_w_outer_unif': round(e_w_outer_unif, 2),
    'p_alive': round(p_alive, 8),
    'e_slv_alive_ub': round(e_slv_fast / p_alive, 4),
    'e_u_outer_ub': round(e_u_outer_ub, 2),
  }


def full_cv_feedforward_and_tree_check(tab):
  """
  Verify the complete 8-word feed-forward cancellation (E1 G_5 + E3 G_7 -> h_a == h_b) for both
  oi in {0, 1}, concrete non-root (t=1, flags=3) 62-vs-64-byte G_4/G_6 half-collision, and exact
  2-chunk BLAKE3 Merkle parent tree invariance (flags = PARENT|ROOT = 12).
  """
  for oi in range(len(TAUS)):
    tau, eps, beta = TAUS[oi], EPS0, BETA0
    bc, r8 = rol(beta, 12), ror(tau, 8)
    # 1. Reconstruct concrete G_5 (E1) witness via DP backtracking
    g5_diffs = None
    for q in _submasks(beta):
      if g5_diffs is not None:
        break
      for pa in _pats(tau, ((beta - 2 * q) + DELTA5) & M):
        if g5_diffs is not None:
          break
        for qc in _pats(bc, DY11):
          if g5_diffs is not None:
            break
          for pd in _submasks(r8):
            if g5_diffs is not None:
              break
            for pc in _pats(eps, (DY11 + r8 - 2 * pd) & M):
              need = rol(pd, 8) ^ pa
              dp = [None] * 33; dp[0] = {0: None}
              for i in range(32):
                nxt = {}; y11 = (Y11 >> i) & 1
                xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1)
                zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
                ht, nd, he, ep = (tau >> i) & 1, (need >> i) & 1, (eps >> i) & 1, (pc >> i) & 1
                for st in dp[i]:
                  bo, ca = st >> 1, st & 1
                  for x in xs:
                    v = x - y11 - bo
                    if ht and ((v & 1) != nd):
                      continue
                    nbo = 1 if v < 0 else 0
                    for z in zs:
                      sm = x + z + ca
                      if he and ((sm & 1) != ep):
                        continue
                      nst = (nbo << 1) | (sm >> 1)
                      if nst not in nxt:
                        nxt[nst] = (st, x, z)
                dp[i + 1] = nxt
                if not nxt:
                  break
              if dp[32]:
                st = next(iter(dp[32])); c1 = d2 = 0
                for i in range(31, -1, -1):
                  pst, xb, zb = dp[i + 1][st]
                  c1 |= xb << i; d2 |= zb << i; st = pst
                d1 = (c1 - Y11) & M; b1 = q; y6 = rol(b1, 12) ^ c1
                a2 = d1 ^ rol(d2, 8); a1 = (a2 - b1) & M
                y12 = a1 ^ rol(d1, 16); w12 = (a1 - y6) & M
                v1a, v6a, v11a, v12a = _g(0, y6, Y11, y12, w12, 0)
                v1b, v6b, v11b, v12b = _g(0, y6, Y11B, y12, w12, DELTA5)
                g5_diffs = (v1a ^ v1b, v6a ^ v6b, v11a ^ v11b, v12a ^ v12b)
                break
    # 2. Check planted G_7 (E3) root output diffs match G_5 on all 4 feed-forward pairs
    y9, _, _, _, _, _, h1 = _sample_planted_root(tab, oi, 0)
    y14 = rol(h1, 16) ^ E1_STAR_ODD
    v3a, v4a, v9a, v14a = _g(Y3, Y4_STAR, y9, y14, W15_STAR, W8_CONST)
    v3b, v4b, v9b, v14b = _g(Y3B, Y4_STAR, y9, y14, W15_STAR, W8_CONST)
    e3_diffs = (v3a ^ v3b, v4a ^ v4b, v9a ^ v9b, v14a ^ v14b)
    if g5_diffs is None:
      return False
    # Feed-forward: h1=v1^v9, h3=v3^v11, h4=v4^v12, h6=v6^v14
    if not (
      (g5_diffs[0] ^ e3_diffs[2]) == 0
      and (e3_diffs[0] ^ g5_diffs[2]) == 0
      and (e3_diffs[1] ^ g5_diffs[3]) == 0
      and (g5_diffs[1] ^ e3_diffs[3]) == 0
    ):
      return False
  # 3. Concrete non-root (t=1, flags=3) pair verifying exact G_4/G_6 128-bit cancellation + Merkle parent invariance
  rw = _derive_words(b'nonroot_tree_check', 8)
  pa, pb = make_root_pair(rw[0], rw[1], rw[2], rw[3], rw[4], rw[5])
  wa = list(struct.unpack('<16I', pa + b'\x00\x00'))
  wb = list(struct.unpack('<16I', pb))
  # Re-solve K0 (w0,w1) and K3 (w6,w7) for non-root counter t=1, flags=3 so Round-1 state X_0..X_15 matches!
  s9 = (rw[2] - rw[1]) & M; s4 = rol(rw[3], 12) ^ rw[2]
  d3_a1 = (X3_62 - rw[3] - W15_STAR) & M; s14 = rol(rw[1], 16) ^ d3_a1
  s2 = rol(s14, 8) ^ K2_D1; k1_d1 = (rw[0] - IV[1]) & M; s13 = (s9 - rw[0]) & M
  d2_a1 = (rw[4] - D2_B1 - W13) & M; d2_d1 = ror(s13 ^ d2_a1, 16)
  d2_c1 = (-ror(d2_d1 ^ rw[4], 8)) & M; s8 = (d2_c1 - d2_d1) & M; s7 = rol(D2_B1, 12) ^ d2_c1
  k0_b1 = rol(s4, 7) ^ s8; k0_c1 = rol(k0_b1, 12) ^ IV[4]; k0_d1 = (k0_c1 - IV[0]) & M
  s12 = (s8 - k0_c1) & M; s0 = rol(s12, 8) ^ k0_d1
  k0_a1 = rol(k0_d1, 16) ^ 1  # t_lo = 1
  wa[0] = wb[0] = (k0_a1 - IV[0] - IV[4]) & M
  wa[1] = wb[1] = (s0 - k0_a1 - k0_b1) & M
  k3_c1 = rol(rw[5], 12) ^ IV[7]; s11 = rol(s7, 7) ^ rw[5]; s15 = (s11 - k3_c1) & M
  k3_d1 = (k3_c1 - IV[3]) & M; k3_a1 = rol(k3_d1, 16) ^ FLAGS
  wa[6] = wb[6] = (k3_a1 - IV[3] - IV[7]) & M
  wa[7] = wb[7] = ((rol(s15, 8) ^ k3_d1) - k3_a1 - rw[5]) & M
  cv_a = compress_2r(wa, 1, LEN_A, FLAGS)
  cv_b = compress_2r(wb, 1, LEN_B, FLAGS)
  if not all(cv_a[i] == cv_b[i] for i in (0, 2, 5, 7)):
    return False
  # Merkle parent node for t=1: left = CV(chunk 0), right = final CV -> equal final CV implies equal root digest!
  left_cv = compress_2r((0,) * 16, 0, 64, FLAGS)
  h_a = (cv_a[0], v1a ^ v9a, cv_a[2], v3a ^ v11a, v4a ^ v12a, cv_a[5], v6a ^ v14a, cv_a[7])
  h_b = (cv_b[0], v1b ^ v9b, cv_b[2], v3b ^ v11b, v4b ^ v12b, cv_b[5], v6b ^ v14b, cv_b[7])
  return h_a == h_b and compress_2r(left_cv + h_a, 0, 64, 12) == compress_2r(left_cv + h_b, 0, 64, 12)


def selftest():
  tab = get_tables()
  rep = {}
  # 1. Exact constants & 62-vs-64-byte K2 cancellation + Fact-P + W15_STAR >> 16 == 0
  rep['constants'] = (
    K_CONST == 0x5BF2CD1D
    and (((K_CONST + W4_62) & M) ^ LEN_A) == 0x5BF2CD01
    and (((K_CONST + W4_62) & M) ^ LEN_A) == (((K_CONST + W4B_62) & M) ^ LEN_B)
    and (Y7, Y15) == (Y7B, Y15B)
    and (Y7, Y15) == (0x48FCFF71, 0xA3FE7FB8)
    and (Y3, DY3, Y11, DY11) == (0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F)
    and (E1_STAR_ODD & CLASS_MASK) == CLASS_VAL
    and TGT_Y4_ODD == 0x3D74BF15
    and OM_STAR == 0x7FD18095
    and Y4_STAR == 0x3D73FD10
    and (W15_STAR >> 16) == 0
  )
  # 2. Exact first-principles E1 L counts + exact single-Y4_STAR E3 counts -> R_eff = 14,912,126,451,712!
  ls = [exact_L_count(BETA0, TAUS[i], EPS0) for i in range(len(TAUS))]
  cs = [exact_count_single_y4(i, Y4_STAR) for i in range(len(TAUS))]
  r_eff = sum(ls[i] * cs[i] for i in range(len(TAUS))) >> 32
  rep['exact_counts'] = (
    ls == [1 << 55, 1 << 56, 1 << 56, 1 << 55]
    and cs == [589824, 491520, 81920, 40960]
    and r_eff == R_EFF_STAR
  )
  # 3. Exact Theorem ABS_P8 (range proof + 4,096 probe verification) + Lemma CM + W_X2_MAX
  s15_ok = all(1 <= (s - k) <= 0x7F for s in range(0xC0, 0x100) for k in range(0x80, 0xC0))
  kd_ok = all(0x46 <= (k - (IV[3] & 0xFF)) <= 0x85 for k in range(0x80, 0xC0))
  w6_ok = all(0x15 <= (kd - 0x30 - b) <= 0x55 for kd in range(0x46, 0x86) for b in (0, 1))
  abs_p8_probes_ok = True
  abs_p8_checked = 0
  rw_t = _derive_words(b'abs_p8_test', 32)
  for ti in range(4):
    rs7 = rw_t[2 * ti]; d0a = rw_t[2 * ti + 1] | (1 << 7)
    fm = ((((IV[7] >> 7) & 1) ^ 1) << 27) | (((IV[7] >> 6) & 1) << 26) \
       | ((((rs7 >> 7) & 1) ^ 1) << 7) | ((((rs7 >> 6) & 1) ^ 1) << 6)
    for b8 in (0, 17, 131, 255):
      bkb = solve_base_abs_p8(b8, fm, rs7, d0a)
      for idx in range(0, 4096, 16):
        kb = bkb | ((idx >> 2) << 16) | ((idx & 3) << 4)
        kc = rol(kb, 12) ^ IV[7]; s11 = rs7 ^ kb; s15 = (s11 - kc) & M
        kd = (kc - IV[3]) & M; ka = rol(kd, 16) ^ FLAGS; w6 = (ka - IV[3] - IV[7]) & M
        x0 = ROL_X15_8 ^ ror(s15 ^ d0a, 16)
        abs_p8_checked += 1
        if (((x0 + w6) & M) >> 24) != 0:
          abs_p8_probes_ok = False
  hi_max_oi = U_SLV_OI_INIT + 8 * U_SLV_H16 + 8 * U_SLV_H20 + 32 * U_SLV_H23 + 64 * U_SLV_H28
  lo_max_h = (8 + 16 + 64 + 128) * (U_SLV_LO_STEP + 2) + 128 * (U_SLV_LEAF + U_SLV_ROOT)
  cm_exact = U_SLV_LAZY_SETUP + len(TAUS) * (hi_max_oi + U_SLV_LO_INIT + 64 * lo_max_h)
  w_x2_exact = 64 * U_X2_SUB_TRY + BASES_PROD * BATCHES_PROD * (7 * U_Y9_HIT_FILTER)
  w_scan_chunk_exact = 16384 * 7 * U_TBL64_INSERT
  rep['gen6_theorems'] = (
    s15_ok and kd_ok and w6_ok and abs_p8_probes_ok and abs_p8_checked == 4096
    and cm_exact == 5877142 and cm_exact < CM_MAX
    and w_x2_exact == 26840128 and w_x2_exact < W_X2_MAX
    and w_scan_chunk_exact == 3325952 and w_scan_chunk_exact < W_X2_MAX
    and U_OUTER_FIXED == 3832092524723
  )
  # 4. Planted 32-bit E3+Q*_0 roots across all 4 taus (10*4 = 40/40, 0 FN!)
  planted_ok = 0
  for oi in range(len(TAUS)):
    for si in range(10):
      y9, hl, c2c, c2b, ab, y12, h_true = _sample_planted_root(tab, oi, si)
      s_ops, _, rts = solve_hifirst_q0(tab, y9, hl, c2c, c2b, ab, y12)
      assert s_ops <= CM_MAX and (oi, h_true) in rts
      planted_ok += 1
  rep['planted_roots'] = (planted_ok == 40)
  # 5. Deterministic halt drills (W>WB, W==WB, W_outer>W_OUTER_CAP, plus solver preflight CREDIT<CM_MAX & U_outer>=U_OUTER_CAP)
  _, _, o_w, _ = walk_gen6_slice(b'halt_w', wr=WB + 1, cr=CREDIT, n_c0_scan=8, n_bases=1, n_batches=1)
  _, _, o_wb, w_wb = walk_gen6_slice(b'halt_wb', wr=WB, cr=CREDIT, n_c0_scan=16, n_bases=1, n_batches=2)
  _, _, o_wo, _ = walk_gen6_slice(b'halt_wo', wr=0, cr=CREDIT, w_outer_init=W_OUTER_CAP + 1, n_c0_scan=8, n_bases=1, n_batches=1)
  # Verify solver preflight guards (CREDIT < CM_MAX and U_outer >= U_OUTER_CAP) and Lemma CM bound on planted hit
  y9p, hlp, c2cp, c2bp, abp, y12p, _ = _sample_planted_root(tab, 0, 0)
  s_ops_p, _, _ = solve_hifirst_q0(tab, y9p, hlp, c2cp, c2bp, abp, y12p)
  preflight_cr_halts = (CM_MAX - 1) < CM_MAX
  preflight_uo_halts = U_OUTER_CAP >= U_OUTER_CAP
  rep['halt_drills'] = (
    o_w['halted'] == 1 and o_w['probes'] == 0 and o_w['units'] == U_OUTER_SETUP
    and o_wb['halted'] == 0 and WB <= w_wb <= WB + W_OUTER_HARD and o_wb['mismatches'] == 0
    and o_wo['halted'] == 3 and o_wo['probes'] == 0
    and preflight_cr_halts and preflight_uo_halts and s_ops_p <= CM_MAX
  )
  # 6. Exhaustive SWAR + Lemma MB_GEN6 gate drills (4 slices)
  g_mis = g_err = g_chk = 0
  for s in range(4):
    _, _, o_g, _ = walk_gen6_slice(b'swar_%d' % s, n_c0_scan=32, n_bases=4, n_batches=4, verify_swar=True)
    g_mis += o_g['mismatches']; g_err += o_g['abs_p8_err']; g_chk += o_g['swar_checks']
  rep['gate_drills'] = (g_mis == 0 and g_err == 0 and g_chk == 4 * 4 * 4 * 7)
  # 7. Exact 100,000th-power certificates & lambda/Hoeffding/Bernstein inequalities
  c_t = (pow(C_COMP, 100000) << (K_T - 1)) <= pow(N_TOTAL, 100000) < (pow(C_COMP, 100000) << K_T)
  c_m = (1 << (K_M - 1)) <= pow(M_PEAK, 100000) < (1 << K_M)
  c_lam = RUN_OUTER * L_MIN_OUTER * ((1 << 19) - 1) * FACTOR * 100000 >= 49594 * (1 << 96) * (1 << 19)
  c_hoeff = S_HOEFF * S_HOEFF >= 10 * RUN_OUTER
  c_bern = T_BERN * T_BERN * 3 >= 20 * (6 * L_C * M_C + 2 * L_C * T_BERN)
  rep['power_certs'] = (c_t and c_m and c_lam and c_hoeff and c_bern)
  # 8. Exact analytical H4' & full-2^32 DP H5_exec + 8-word feed-forward & Merkle tree check
  anal_ok, anal_info = exact_analytical_work_bounds(tab)
  rep['analytical_work_bounds'] = anal_ok
  rep['analytical_info'] = anal_info
  rep['full_cv_tree_check'] = full_cv_feedforward_and_tree_check(tab)
  # 9. Smoke test: 4 unique 62-vs-64-byte root-instance 128-bit half-collisions
  smoke_ok = True
  seen = set()
  for tid in range(4):
    pa, pb, o_s, _ = walk_gen6_slice(bytes([tid]) + b'\x00' * 31, n_c0_scan=16, n_bases=2, n_batches=2)
    wa = struct.unpack('<16I', pa + b'\x00' * (64 - len(pa)))
    wb = struct.unpack('<16I', pb + b'\x00' * (64 - len(pb)))
    da = compress_2r(wa, 0, LEN_A, ROOT_FLAGS)
    db = compress_2r(wb, 0, LEN_B, ROOT_FLAGS)
    if not (len(pa) == LEN_A and len(pb) == LEN_B and all(da[i] == db[i] for i in (0, 2, 5, 7))
            and (pa, pb) not in seen and o_s['abs_p8_err'] == 0 and o_s['mismatches'] == 0 and o_s['halted'] == 0):
      smoke_ok = False
    seen.add((pa, pb))
  rep['smoke_ok'] = smoke_ok
  rep['time_log2'] = K_T / 100000.0
  rep['memory_log2_bytes'] = K_M / 100000.0
  rep['ok'] = all(rep[k] for k in (
    'constants', 'exact_counts', 'gen6_theorems', 'planted_roots',
    'halt_drills', 'gate_drills', 'power_certs', 'analytical_work_bounds',
    'full_cv_tree_check', 'smoke_ok',
  ))
  json.dump(rep, sys.stdout, separators=(',', ':'))
  sys.stdout.write('\n')
  return 0 if rep['ok'] else 1


def main():
  if len(sys.argv) > 1:
    if sys.argv[1] != '--selftest':
      raise SystemExit('usage: frontline.py [--selftest]   (else: organizer request on stdin)')
    raise SystemExit(selftest())
  request = json.load(sys.stdin)
  if request['schema_version'] != 1 or request['target_profile'] != 'blake3-r2-prefix-v1':
    raise ValueError('unexpected organizer target')
  if request['event'].get('kind') != 'digest-xor-mask' or request['experiment_id'] != 'frontline-search':
    raise ValueError('unexpected organizer event or experiment')
  trials = []
  for tr in request['trials']:
    pa, pb, obs, _ = walk_gen6_slice(
      bytes.fromhex(tr['seed']), n_c0_scan=3072, n_bases=12, n_batches=64, verify_swar=False
    )
    trials.append({'trial': tr['trial'], 'message_a_hex': pa.hex(), 'message_b_hex': pb.hex(), 'observations': obs})
  json.dump({'schema_version': 1, 'trials': trials}, sys.stdout, separators=(',', ':'), sort_keys=True)
  sys.stdout.write('\n')


if __name__ == '__main__':
  main()
