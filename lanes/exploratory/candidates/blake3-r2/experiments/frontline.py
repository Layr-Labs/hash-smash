"""frontline.py - Executable verification and organizer witness generator for our
Gen-3 Nuclear L=2 (56 vs 58 byte) CandB_2beta6 (S2, 6 disjoint outcomes across beta_0 and beta_1)
BLAKE3-r2 collision search (proof.md Sections 2-9).
Standard library only; no BLAKE3 library.
 python3 frontline.py              organizer JSON request on stdin -> response on stdout
 python3 frontline.py --selftest   full deterministic self-test + exact integer certificates
"""
import hashlib
import json
import math
import struct
import sys
from collections import Counter
M = 0xFFFFFFFF
IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
   0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
GCALLS = ((0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15),
     (0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14))
# Exact 64-byte CandB_2beta6 advice record (proof.md Section 2)
LEN_A, LEN_B = 56, 58
X3, X7, X11, X15 = 0xEA76A837, 0x158957C8, 0xE0000040, 0xFFB0F9F9
W4, W13 = 0x00000000, 0x83FA7FF8
W4B = 0x00000002
DELTA5 = (W4 - W4B) & M
ETA = 0x7E297112
BETAS = (0x0A3141F0, 0x3A3141F0)
EPSS = (0x263951AE, 0x063951AE)
MUS = (0xBC581020, 0xBC781020)
TAUS = (0x1E314112, 0x1E314312, 0x1A314112, 0x1A314312)
SIGMAS = (0x1129E19B, 0x1129E29B, 0x1729E19B, 0x1729E29B)
THETAS = (0x9E19B112, 0x9E29B112, 0x9E19B172, 0x9E29B172)
OUTCOMES_S2 = ((0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, 3))
FLAGS, ROOT_FLAGS = 3, 11
def ror(v, n):
  n &= 31
  return ((v >> n) | (v << (32 - n))) & M if n else v
def rol(v, n):
  return ror(v, 32 - (n & 31))
def maj(a, b, c):
  return (a & b) | (a & c) | (b & c)
def g_fn(a, b, c, d, x, y):
  a = (a + b + x) & M; d = ror(d ^ a, 16); c = (c + d) & M; b = ror(b ^ c, 12)
  a = (a + b + y) & M; d = ror(d ^ a, 8);  c = (c + d) & M; b = ror(b ^ c, 7)
  return a, b, c, d
def compress_r2(cv, w, t, blen, flags):
  v = list(cv) + list(IV[:4]) + [t & M, (t >> 32) & M, blen, flags]
  s = list(w)
  for r in range(2):
    for i, (a, b, c, d) in enumerate(GCALLS):
      v[a], v[b], v[c], v[d] = g_fn(v[a], v[b], v[c], v[d], s[2 * i], s[2 * i + 1])
    if r == 0:
      s = [s[p] for p in PERM]
  return [v[i] ^ v[i + 8] for i in range(8)]
Y3, Y7, Y11, Y15 = g_fn(X3, X7, X11, X15, W4, W13)
Y3B, Y7B, Y11B, Y15B = g_fn(X3, X7, X11, X15, W4B, W13)
DY3, DY11 = (Y3B - Y3) & M, (Y11B - Y11) & M
K2A = (IV[2] + IV[6] + W4) & M
K2D = ror(LEN_A ^ K2A, 16)
K2C = (IV[2] + K2D) & M
K2B = ror(IV[6] ^ K2C, 12)
RX15 = rol(X15, 8)
RX15_24 = rol(X15, 24)
BCS = tuple(rol(b, 12) for b in BETAS)
QCS = tuple(((bc - DY11) & M) >> 1 for bc in BCS)
ME, QE = rol(ETA, 16), ((rol(ETA, 16) - DY3) & M) >> 1
BASE_YH = (QE - Y3) & M
BASE_HI = (BASE_YH >> 25) & 0x7F
BASE_B0 = BASE_YH & 1
assert (Y7, Y15) == (Y7B, Y15B) and (Y3, DY3, Y11, DY11) == (0xF879B8EC, 0x0F0D8E27, 0x8A048047, 0xF3F2FF61)
assert (K2A ^ LEN_A) == (((IV[2] + IV[6] + W4B) & M) ^ LEN_B) and DELTA5 == (-2) & M
assert all(ror(ETA ^ EPSS[bi], 8) == MUS[bi] and ror(BETAS[bi] ^ EPSS[bi], 7) == MUS[bi] for bi in (0, 1))
assert BCS == (0x141F00A3, 0x141F03A3) and QCS == (0x101600A1, 0x10160221)
assert (ME, QE) == (0x71127E29, 0x31027801) and ((QCS[0] ^ QCS[1]) & BCS[0] & BCS[1]) != 0
HI_OUTER = (25, 26, 27, 31)
SUPER_BITS = (1, 2, 4)
MID_BITS = (6, 7, 8, 15)
LOW_OUTER = (1, 2, 4, 6, 7, 8, 15)
QUAD_BITS = (18, 19, 21, 22)
CLUST_BITS = (16, 18, 19, 21, 22, 23)
HI_E = tuple(QE | sum(((h >> b) & 1) << HI_OUTER[b] for b in range(4)) for h in range(16))
SUPER_DE = tuple(sum(((s >> b) & 1) << SUPER_BITS[b] for b in range(3)) for s in range(8))
MID_DE = tuple(sum(((m >> b) & 1) << MID_BITS[b] for b in range(4)) for m in range(16))
LOW_E = tuple(sum(((lo >> b) & 1) << LOW_OUTER[b] for b in range(7)) for lo in range(128))
QUAD_DE = tuple(sum(((q >> b) & 1) << QUAD_BITS[b] for b in range(4)) for q in range(16))
QUAD_DU = tuple(rol(d, 7) for d in QUAD_DE)
CLUST_DE = tuple(sum(((j >> b) & 1) << CLUST_BITS[b] for b in range(6)) for j in range(64))
CLUST_DU = tuple(rol(d, 7) for d in CLUST_DE)
Q5_TAB = (0, 1, 2, 3, 8, 9, 10, 11)
# Exact integer ledger constants for Gen-3 Nuclear CandB_2beta6 (proof.md Sections 7-8)
_cd = lambda a, b: (a + b - 1) // b
R_B0 = 7_650_410_496
R_B1 = 5_368_709_120
R_S = R_B0 + R_B1
STEP_RATE_NUM = ((1 << 21) - 1) * (R_B0 << 11) + ((1 << 19) - 1) * (R_B1 << 13)
FACTOR_NUM = 97 * 260859 * STEP_RATE_NUM
FACTOR_DEN = 100 * 262144
STEPS_PER_CTX = 1 << 17
RUN_CONTEXTS = _cd(49594 * (FACTOR_DEN << 128), 100000 * STEPS_PER_CTX * FACTOR_NUM)
RUN_STEPS = RUN_CONTEXTS * STEPS_PER_CTX
S_HOEFF = math.isqrt(10 * RUN_CONTEXTS - 1) + 1
E_COUNT = 123_404_288
N1_NZ = 78_343_200
SHARE = 7_240_547_775_283_200
# Zero-placeholder audited Gen-3 Nuclear unit weights (proof.md Section 7)
U_CTX_FIXED = 13800
U_O64, U_O32, U_EX_DRAIN, U_Y9_DIRECT = 48, 68, 190, 82
U_Y9_FAST_HIT, U_M1, U_PRE_T29, U_PRE_D03, U_PASS_ALIVE = 36, 32, 26, 26, 116
U_PASS_KEY_BASE, U_SWAR_BUILD, U_FAM_SETUP_3x4 = 98, 44, 18
U_LO3_4_DEAD, U_LO3_4_ALIVE, U_G7_JOINT4 = 12, 30, 28
U_LO2_7_FUSED, U_LO2_7_CH = 18, 10
U_G_4LANE, U_G17_4LANE = 22, 28
U_LO2_9, U_LO2_9_CH, U_LO1_11, U_T12_DEAD, U_T12_ALIVE, U_LO3_15, U_LO1_18 = 30, 12, 16, 12, 34, 26, 44
U_LO_PUSH_REG, U_LO_POP_REG = 16, 18
U_HI_STEP_1TBL, U_HI_PUSH, U_HI_POP = 52, 24, 16
U_G26, U_G28, U_LEAF, U_CERT = 18, 18, 27, 56
CM_MAX = 22_000_000
CAP_O64, CAP_O32, CAP_EX_DRAIN = 512, 1024, 147
CAP_Y9_FL = 2 * (CAP_O32 + CAP_EX_DRAIN)
O64_BUDGET = _cd(RUN_STEPS * 2055, 1_000_000) + CAP_O64 * S_HOEFF
O32_BUDGET = _cd(RUN_STEPS * 2065, 1_000_000) + CAP_O32 * S_HOEFF
EX_DRAIN_BUDGET = _cd(RUN_STEPS * 115, 1_000_000) + CAP_EX_DRAIN * S_HOEFF
Y9_FL_BUDGET = 2 * (O32_BUDGET + EX_DRAIN_BUDGET)
Y9_HIT_BUDGET = _cd(RUN_STEPS * 452, 1_000_000) + STEPS_PER_CTX * S_HOEFF
M1_BUDGET = _cd(RUN_STEPS * 264, 1_000_000) + STEPS_PER_CTX * S_HOEFF
PASS_B14_BUDGET = _cd(RUN_STEPS * 198, 1_000_000) + STEPS_PER_CTX * S_HOEFF
PASS_T29_BUDGET = _cd(RUN_STEPS * 113, 1_000_000) + STEPS_PER_CTX * S_HOEFF
PASS_ALIVE_BUDGET = _cd(RUN_STEPS * 755, 10_000_000) + STEPS_PER_CTX * S_HOEFF
WB = (U_O64 * O64_BUDGET + U_O32 * O32_BUDGET + U_EX_DRAIN * EX_DRAIN_BUDGET
   + U_Y9_DIRECT * Y9_FL_BUDGET + U_Y9_FAST_HIT * Y9_HIT_BUDGET
   + U_M1 * M1_BUDGET + U_PRE_T29 * PASS_B14_BUDGET
   + U_PRE_D03 * PASS_T29_BUDGET + U_PASS_ALIVE * PASS_ALIVE_BUDGET)
W_CTX = (U_O64 * CAP_O64 + U_O32 * CAP_O32 + U_EX_DRAIN * CAP_EX_DRAIN
    + U_Y9_DIRECT * CAP_Y9_FL
    + (U_Y9_FAST_HIT + U_M1 + U_PRE_T29 + U_PRE_D03 + U_PASS_ALIVE) * STEPS_PER_CTX)
M_C = _cd(260 * RUN_STEPS, 1000)
L_C = 16384 * CM_MAX
T_BERN = (math.isqrt(40 * L_C * M_C - 1) + 1) + 14 * L_C
CREDIT = M_C + T_BERN + CM_MAX
S_ONCE, S_PREP, S_OUT = 1 << 30, 1 << 44, 430 << 38
N_TOTAL = (RUN_CONTEXTS + 1) * U_CTX_FIXED + WB + W_CTX + CREDIT + S_ONCE + S_PREP + S_OUT
M_PEAK = 1_040_384
def bcast7(v):
  v &= M
  r = 0
  for k in range(7):
    r |= v << (36 * k)
  return r
M32_P = bcast7(M)
B_GUARD33 = sum((1 << 33) << (36 * k) for k in range(7))
B_M5 = bcast7(0x0E009000)
B_T5 = bcast7(0x08001000)
B_BIT14 = bcast7(1 << 14)
B_ONE = bcast7(1)
B_BIT31 = bcast7(1 << 31)
B_BIT23 = bcast7(1 << 23)
B_BITS30_31 = bcast7(0xC0000000)
ROR_LO = {r: bcast7((1 << (32 - r)) - 1) for r in (7, 8, 12, 16, 24, 25)}
ROR_HI = {r: bcast7(M ^ ((1 << (32 - r)) - 1)) for r in (7, 8, 12, 16, 24, 25)}
M36 = (1 << 36) - 1
def pror7(x, r):
  return ((x >> r) & ROR_LO[r]) | ((x << (32 - r)) & ROR_HI[r])
def mb_add_ok(a, b, c=0):
  s = a + b + c
  if s >> 252:
    return False
  for k in range(7):
    sh = 36 * k
    if ((a >> sh) & M36) + ((b >> sh) & M36) + ((c >> sh) & M36) >= (1 << 36):
      return False
  return True
def mb_sub_ok(a, b):
  for k in range(7):
    sh = 36 * k
    if ((a >> sh) & M36) < ((b >> sh) & M36):
      return False
  return True
def b5_scalar(om):
  return ((0xEFE0000F >> ((om >> 17) & 31)) & 1) == 1
def _build_dfa(mode, eps_val=EPSS[0], j_indices=(0, 1, 2, 3)):
  nj = len(j_indices)
  states = [[(0, (1,) * nj)]]
  trans = []
  for i in range(32):
    nm = {}; nl = []; ti = []
    dyi = (DY3 >> i) & 1; epi = (eps_val >> i) & 1; etai = (ETA >> i) & 1
    for cD, sms in states[i]:
      row = []
      for xi in (0, 1):
        if mode == 2:
          xd = xi + dyi + cD; xdi = xd & 1; ncD = xd >> 1
        else:
          ncD = 0
        nsms = []
        for idx_j, j in enumerate(j_indices):
          sm = sms[idx_j]; nsm = 0
          if mode == 2:
            sj = (SIGMAS[j] >> i) & 1
            for cp in range(4):
              if not ((sm >> cp) & 1): continue
              c0, c1 = cp & 1, cp >> 1
              for f in (0, 1):
                s0 = xi + f + c0; s1 = xdi + (f ^ sj) + c1
                if ((s0 ^ s1) & 1) == epi:
                  nsm |= 1 << ((s0 >> 1) | ((s1 >> 1) << 1))
          else:
            tj = (THETAS[j] >> i) & 1
            for cp in range(4):
              if not ((sm >> cp) & 1): continue
              c0, c1 = cp & 1, cp >> 1
              for h in (0, 1):
                s0 = xi + h + c0; s1 = xi + (h ^ etai) + c1
                if ((s0 ^ s1) & 1) == tj:
                  nsm |= 1 << ((s0 >> 1) | ((s1 >> 1) << 1))
          nsms.append(nsm)
        nst = (ncD, tuple(nsms))
        if nst not in nm:
          nm[nst] = len(nl); nl.append(nst)
        row.append(nm[nst])
      ti.append(row)
    states.append(nl); trans.append(ti)
  cls = [None] * 33
  cls[32] = [sum((1 << j_indices[idx_j]) for idx_j in range(nj) if st[1][idx_j]) for st in states[32]]
  dead = [None] * 33; dead[32] = 0
  for i in range(31, -1, -1):
    sm = {}; ci = []
    for s in range(len(states[i])):
      sig = (cls[i + 1][trans[i][s][0]], cls[i + 1][trans[i][s][1]])
      if sig not in sm: sm[sig] = len(sm)
      ci.append(sm[sig])
    cls[i] = ci
    dead[i] = sm.get((dead[i + 1], dead[i + 1]), -1)
  return states, trans, cls, dead
_S2, _T2, _C2, _D2 = _build_dfa(2, EPSS[0], (0, 1, 2, 3))
_S1, _T1, _C1, _D1 = _build_dfa(1, EPSS[0], (0, 1, 2, 3))
def _alive_map(cls_row, dead_c):
  m = {}; rep = {}
  for s, c in enumerate(cls_row):
    if c == dead_c:
      m[c] = 0
    elif c not in m:
      m[c] = len(rep) + 1; rep[m[c]] = s
  return m, rep
_AM2, _REP2 = _alive_map(_C2[17], _D2[17])
_AM1, _REP1 = _alive_map(_C1[14], _D1[14])
assert len(_REP2) == 3 and len(_REP1) == 3
_GR2_CACHE, _R2_CACHE, _L2_CACHE, _R1_CACHE, _L1_CACHE = {}, {}, {}, {}, {}
def r2_get(lo17):
  v = _R2_CACHE.get(lo17)
  if v is None:
    st = 0
    for i in range(17): st = _T2[i][st][(lo17 >> i) & 1]
    v = _AM2[_C2[17][st]]
    _R2_CACHE[lo17] = v
  return v
def gr2_get(lo15):
  v = _GR2_CACHE.get(lo15)
  if v is None:
    st15 = 0
    for i in range(15): st15 = _T2[i][st15][(lo15 >> i) & 1]
    pack = 0
    for hi2 in range(4):
      st = _T2[16][_T2[15][st15][hi2 & 1]][(hi2 >> 1) & 1]
      pack |= _AM2[_C2[17][st]] << (2 * hi2)
    v = pack
    _GR2_CACHE[lo15] = v
  return v
def l2_get(s17, hi10):
  key = (s17 << 10) | hi10
  v = _L2_CACHE.get(key)
  if v is None:
    st20 = _REP2[s17]
    for b in range(3): st20 = _T2[17 + b][st20][(hi10 >> b) & 1]
    cD20, sms20 = _S2[20][st20]
    st32 = st20
    for b in range(3, 10): st32 = _T2[17 + b][st32][(hi10 >> b) & 1]
    for i in range(27, 32): st32 = _T2[i][st32][0]
    m2 = _C2[32][st32]; a20 = 0
    if m2:
      valid = 0
      for cp_pick in (0, 1):
        for j in range(4):
          if not ((m2 >> j) & 1): continue
          sm = sms20[j] & (5 if cp_pick == 0 else 10)
          if not sm: continue
          cD = cD20
          for b in range(3, 10):
            xi = (hi10 >> b) & 1; idx = 17 + b
            xd = xi + ((DY3 >> idx) & 1) + cD; xdi = xd & 1; cD = xd >> 1
            epi = (EPSS[0] >> idx) & 1; sj = (SIGMAS[j] >> idx) & 1; nsm = 0
            for cp in range(4):
              if not ((sm >> cp) & 1): continue
              c0, c1 = cp & 1, cp >> 1
              for f in (0, 1):
                s0 = xi + f + c0; s1 = xdi + (f ^ sj) + c1
                if ((s0 ^ s1) & 1) == epi:
                  nsm |= 1 << ((s0 >> 1) | ((s1 >> 1) << 1))
            sm = nsm
          if sm: valid |= 1 << cp_pick
      assert valid in (1, 2)
      a20 = 1 if valid == 2 else 0
    v = (a20 << 4) | m2
    _L2_CACHE[key] = v
  return v
def r1_get(lo14):
  v = _R1_CACHE.get(lo14)
  if v is None:
    st = 0
    for i in range(14): st = _T1[i][st][(lo14 >> i) & 1]
    v = _AM1[_C1[14][st]]
    _R1_CACHE[lo14] = v
  return v
def l1_get(s14, hi15):
  key = (s14 << 15) | hi15
  v = _L1_CACHE.get(key)
  if v is None:
    st = _REP1[s14]
    for b in range(15): st = _T1[14 + b][st][(hi15 >> b) & 1]
    for i in range(29, 32): st = _T1[i][st][0]
    v = _C1[32][st]
    _L1_CACHE[key] = v
  return v
def bitserial_m1(x):
  st = 0
  for i in range(32): st = _T1[i][st][(x >> i) & 1]
  return _C1[32][st]
def bitserial_m2(x):
  st = 0
  for i in range(32): st = _T2[i][st][(x >> i) & 1]
  return _C2[32][st]
# Exact primitive solver tables TJ1, TJ2, TJ3 + lazy/cached Gen-3 Nuclear tables
TJ1 = [0] * 32
for _i in range(32):
  _q, _e, _g, _g1, _u = _i & 1, (_i >> 1) & 1, (_i >> 2) & 1, (_i >> 3) & 1, (_i >> 4) & 1
  _up = _u ^ _g; _n0 = maj(_q, 0, _u); _n1 = maj(_q, 1, _u)
  TJ1[_i] = (int((_n0 ^ maj(_q, _e, _up)) == _g1) | (int((_n1 ^ maj(_q, 1 ^ _e, _up)) == _g1) << 1)
       | (_n0 << 2) | (_n1 << 3) | ((_q ^ _u) << 4) | ((_q ^ _u ^ 1) << 5))
TJ2 = [0] * 128
for _i in range(128):
  _ek, _epk, _sgk = _i & 1, (_i >> 1) & 1, (_i >> 2) & 1
  _kk, _kk1, _a, _yq = (_i >> 3) & 1, (_i >> 4) & 1, (_i >> 5) & 1, (_i >> 6) & 1
  _ap = _a ^ _kk; _n0 = maj(_ek, _yq, _a); _n1 = maj(_ek, _yq ^ 1, _a)
  TJ2[_i] = (int((_n0 ^ maj(_epk, _yq ^ _sgk, _ap)) == _kk1)
       | (int((_n1 ^ maj(_epk, _yq ^ 1 ^ _sgk, _ap)) == _kk1) << 1)
       | (_n0 << 2) | (_n1 << 3) | ((_ek ^ _yq ^ _a) << 4) | ((_ek ^ _yq ^ 1 ^ _a) << 5))
TJ3 = [0] * 64
for _i in range(64):
  _g, _t, _m = _i & 1, (_i >> 1) & 1, (_i >> 2) & 1
  _x0, _x1, _c = (_i >> 3) & 1, (_i >> 4) & 1, (_i >> 5) & 1
  _cp = _c ^ _x0; _b0 = maj(_g, 0, _c); _b1 = maj(_g, 1, _c)
  TJ3[_i] = (int((_b0 ^ maj(_g ^ _t, _m, _cp)) == _x1)
       | (int((_b1 ^ maj(_g ^ _t, 1 ^ _m, _cp)) == _x1) << 1)
       | (_b0 << 2) | (_b1 << 3))
_FAM_GAM = (ETA ^ THETAS[0], ETA ^ THETAS[2])
_FAM_SGR = (ror(SIGMAS[0], 20), ror(SIGMAS[2], 20))
_BI_EPSR = (ror(EPSS[0], 20), ror(EPSS[1], 20))
_JA_GAM = tuple(ETA ^ THETAS[ja] for ja in range(4))
_JA_SGR = tuple(ror(SIGMAS[ja], 20) for ja in range(4))
_TJ2_CACHE, _TJ3_CACHE, _TJ03_CACHE, _TJ12x2_CACHE, _TJ1_CACHE, _TJHI_CACHE = {}, {}, {}, {}, {}, {}
T29_31 = [0] * 2048
for _k in range(2048):
  _q3, _y3, _e3, _c17, _a20 = _k & 7, (_k >> 3) & 7, (_k >> 6) & 7, (_k >> 9) & 1, (_k >> 10) & 1
  _es = _e3 + ((DY3 >> 17) & 7) + _c17
  _ep3, _c20 = _es & 7, (_es >> 3) & 1
  _ee0 = ((DY3 >> 20) & 1) ^ _c20; _yq3 = _y3 ^ _q3
  _cur = 0xF
  for _o in range(3):
    _dk = 29 + _o
    _q, _er, _epr, _yq = (_q3 >> _o) & 1, (_e3 >> _o) & 1, (_ep3 >> _o) & 1, (_yq3 >> _o) & 1
    _een = (((_e3 ^ _ep3) >> (_o + 1)) & 1) if _o < 2 else _ee0
    _k1b = _q | (((ETA >> _dk) & 1) << 1) | (((_FAM_GAM[0] >> _dk) & 1) << 2) | ((((_FAM_GAM[0] >> (_dk + 1)) & 1) << 3) if _dk < 31 else 0)
    _kap = ((_FAM_SGR[0] >> _dk) & 1) ^ ((_BI_EPSR[0] >> _dk) & 1) ^ _er ^ _epr
    _kapn = ((_FAM_SGR[0] >> ((_dk + 1) & 31)) & 1) ^ ((_BI_EPSR[0] >> ((_dk + 1) & 31)) & 1) ^ _een
    _k2b = _er | (_epr << 1) | (((_FAM_SGR[0] >> _dk) & 1) << 2) | (_kap << 3) | (_kapn << 4)
    _nxt = 0
    for _st in range(4):
      if not ((_cur >> _st) & 1): continue
      _u, _a = _st & 1, (_st >> 1) & 1
      _o1, _o2 = TJ1[_k1b | (_u << 4)], TJ2[_k2b | (_a << 5) | ((_yq ^ _u) << 6)]
      if _dk == 31:
        _ok = (int(bool(_o2 & 1) and ((_o2 >> 2) & 1) == _a20)
           | (int(bool(_o2 & 2) and ((_o2 >> 3) & 1) == _a20) << 1))
      else:
        _ok = _o1 & _o2 & 3
      for _hb in (0, 1):
        if (_ok >> _hb) & 1:
          _nxt |= 1 << (((_o1 >> (2 + _hb)) & 1) | (((_o2 >> (2 + _hb)) & 1) << 1))
    _cur = _nxt
  T29_31[_k] = 1 if _cur else 0
def tj12_2_eval(fam, bi, d, idx):
  key = (fam, bi, d, idx)
  v = _TJ2_CACHE.get(key)
  if v is not None: return v
  gam, sg_r, ep_r = _FAM_GAM[fam], _FAM_SGR[fam], _BI_EPSR[bi]
  st0 = idx & 3
  q0, er0, epr0, yq0 = (idx >> 2) & 1, (idx >> 3) & 1, (idx >> 4) & 1, (idx >> 5) & 1
  q1, er1, epr1, yq1 = (idx >> 6) & 1, (idx >> 7) & 1, (idx >> 8) & 1, (idx >> 9) & 1
  ee2 = (idx >> 10) & 1
  k10 = q0 | (((ETA >> d) & 1) << 1) | (((gam >> d) & 1) << 2) | (((gam >> (d + 1)) & 1) << 3)
  kap0 = ((sg_r >> d) & 1) ^ ((ep_r >> d) & 1) ^ er0 ^ epr0
  kap1 = ((sg_r >> (d + 1)) & 1) ^ ((ep_r >> (d + 1)) & 1) ^ er1 ^ epr1
  k20 = er0 | (epr0 << 1) | (((sg_r >> d) & 1) << 2) | (kap0 << 3) | (kap1 << 4)
  u0, a0 = st0 & 1, (st0 >> 1) & 1
  o10, o20 = TJ1[k10 | (u0 << 4)], TJ2[k20 | (a0 << 5) | ((yq0 ^ u0) << 6)]
  ok0 = o10 & o20 & 3
  k11 = q1 | (((ETA >> (d + 1)) & 1) << 1) | (((gam >> (d + 1)) & 1) << 2) | (((gam >> (d + 2)) & 1) << 3)
  kap2 = ((sg_r >> (d + 2)) & 1) ^ ((ep_r >> (d + 2)) & 1) ^ ee2
  k21 = er1 | (epr1 << 1) | (((sg_r >> (d + 1)) & 1) << 2) | (kap1 << 3) | (kap2 << 4)
  out = cnt = 0
  for h0 in (0, 1):
    if not ((ok0 >> h0) & 1): continue
    u1, a1, g0 = (o10 >> (2 + h0)) & 1, (o20 >> (2 + h0)) & 1, (o10 >> (4 + h0)) & 1
    o11, o21 = TJ1[k11 | (u1 << 4)], TJ2[k21 | (a1 << 5) | ((yq1 ^ u1) << 6)]
    ok1 = o11 & o21 & 3
    for h1 in (0, 1):
      if not ((ok1 >> h1) & 1): continue
      nst = ((o11 >> (2 + h1)) & 1) | (((o21 >> (2 + h1)) & 1) << 1)
      ch = h0 | (h1 << 1) | (g0 << 2) | (((o11 >> (4 + h1)) & 1) << 3) | (nst << 4)
      out |= ch << (3 + 6 * cnt); cnt += 1
  v = out | cnt
  _TJ2_CACHE[key] = v
  return v
def tj12_3_list(fam, bi, d0, key):
  ck = (fam, bi, d0, key)
  v = _TJ3_CACHE.get(ck)
  if v is not None: return v
  gam, sg_r, ep_r = _FAM_GAM[fam], _FAM_SGR[fam], _BI_EPSR[bi]
  cur = [(key & 3, 0, 0)]
  for k in range(3):
    bk = (key >> (2 + 4 * k)) & 15
    q, er, epr, yq = bk & 1, (bk >> 1) & 1, (bk >> 2) & 1, (bk >> 3) & 1
    een = ((((key >> (2 + 4 * (k + 1))) >> 1) ^ ((key >> (2 + 4 * (k + 1))) >> 2)) & 1) if k < 2 else ((key >> 14) & 1)
    dk = d0 + k
    k1b = q | (((ETA >> dk) & 1) << 1) | (((gam >> dk) & 1) << 2) | (((gam >> (dk + 1)) & 1) << 3)
    kap = ((sg_r >> dk) & 1) ^ ((ep_r >> dk) & 1) ^ er ^ epr
    kapn = ((sg_r >> (dk + 1)) & 1) ^ ((ep_r >> (dk + 1)) & 1) ^ een
    k2b = er | (epr << 1) | (((sg_r >> dk) & 1) << 2) | (kap << 3) | (kapn << 4)
    nxt = []
    for st, hv, gv in cur:
      u, a = st & 1, (st >> 1) & 1
      o1, o2 = TJ1[k1b | (u << 4)], TJ2[k2b | (a << 5) | ((yq ^ u) << 6)]
      ok = o1 & o2 & 3
      for hb in (0, 1):
        if (ok >> hb) & 1:
          nst = ((o1 >> (2 + hb)) & 1) | (((o2 >> (2 + hb)) & 1) << 1)
          nxt.append((nst, hv | (hb << k), gv | (((o1 >> (4 + hb)) & 1) << k)))
    cur = nxt
    if not cur: break
  v = tuple(cur)
  _TJ3_CACHE[ck] = v
  return v
def tj12_03_eval(K):
  v = _TJ03_CACHE.get(K)
  if v is not None: return v
  q4, y4, e5, c20, a20 = K & 15, (K >> 4) & 15, (K >> 8) & 31, (K >> 13) & 1, (K >> 14) & 1
  ep5 = (e5 + ((DY3 >> 20) & 31) + c20) & 31
  yq4, ee5 = y4 ^ q4, e5 ^ ep5
  pk0 = (((q4 & 1) << 2) | ((e5 & 1) << 3) | ((ep5 & 1) << 4) | ((yq4 & 1) << 5)
     | (((q4 >> 1) & 1) << 6) | (((e5 >> 1) & 1) << 7) | (((ep5 >> 1) & 1) << 8)
     | (((yq4 >> 1) & 1) << 9) | (((ee5 >> 2) & 1) << 10))
  pk2 = ((((q4 >> 2) & 1) << 2) | (((e5 >> 2) & 1) << 3) | (((ep5 >> 2) & 1) << 4) | (((yq4 >> 2) & 1) << 5)
     | (((q4 >> 3) & 1) << 6) | (((e5 >> 3) & 1) << 7) | (((ep5 >> 3) & 1) << 8)
     | (((yq4 >> 3) & 1) << 9) | (((ee5 >> 4) & 1) << 10))
  w0 = tj12_2_eval(0, 0, 0, pk0 | (a20 << 1))
  cnt = h0_sv = 0; st_arr = [0] * 8
  for c0 in range(w0 & 7):
    ch0 = (w0 >> (3 + 6 * c0)) & 63
    w2 = tj12_2_eval(0, 0, 2, pk2 | ((ch0 >> 4) & 3))
    for c2 in range(w2 & 7):
      ch2 = (w2 >> (3 + 6 * c2)) & 63
      h4 = (ch0 & 3) | ((ch2 & 3) << 2)
      if cnt == 0: h0_sv = h4 & 1
      st_arr[h4 >> 1] = (ch2 >> 4) & 3; cnt += 1
  if cnt:
    assert cnt == 8
    pack = 1 | (h0_sv << 1)
    for j in range(8): pack |= st_arr[j] << (2 + 2 * j)
  else:
    pack = 0
  _TJ03_CACHE[K] = pack
  return pack
def tj12_1_eval(d, idx):
  ck = (d, idx)
  v = _TJ1_CACHE.get(ck)
  if v is not None: return v
  q, er, epr, yq, een, st = idx & 1, (idx >> 1) & 1, (idx >> 2) & 1, (idx >> 3) & 1, (idx >> 4) & 1, (idx >> 5) & 3
  gam, sg_r, ep_r = _FAM_GAM[0], _FAM_SGR[0], _BI_EPSR[0]
  k1b = q | (((ETA >> d) & 1) << 1) | (((gam >> d) & 1) << 2) | (((gam >> (d + 1)) & 1) << 3)
  u, a = st & 1, (st >> 1) & 1
  o1 = TJ1[k1b | (u << 4)]
  if d == 11:
    ok, o2 = o1 & 3, 0
  else:
    kap = ((sg_r >> d) & 1) ^ ((ep_r >> d) & 1) ^ er ^ epr
    kapn = ((sg_r >> (d + 1)) & 1) ^ ((ep_r >> (d + 1)) & 1) ^ een
    k2b = er | (epr << 1) | (((sg_r >> d) & 1) << 2) | (kap << 3) | (kapn << 4)
    o2 = TJ2[k2b | (a << 5) | ((yq ^ u) << 6)]
    ok = o1 & o2 & 3
  out = cnt = 0
  for hb in (0, 1):
    if not ((ok >> hb) & 1): continue
    na = 0 if d == 11 else ((o2 >> (2 + hb)) & 1)
    nst = ((o1 >> (2 + hb)) & 1) | (na << 1)
    out |= (hb | (((o1 >> (4 + hb)) & 1) << 1) | (nst << 2)) << (2 + 4 * cnt); cnt += 1
  v = out | cnt
  _TJ1_CACHE[ck] = v
  return v
def tj12_12x2_eval(pk12):
  v = _TJ12x2_CACHE.get(pk12)
  if v is not None: return v
  word = 0
  for s in (0, 1):
    chs = tj12_3_list(0, 0, 12, (pk12 << 2) | s)
    if chs:
      assert len(chs) == 2 and (chs[0][1] ^ chs[1][1]) == 6 and (chs[0][2] ^ chs[1][2]) == 2
      dst_b1 = ((chs[0][0] ^ chs[1][0]) >> 1) & 1
      ent = 1 | (chs[0][1] << 1) | (chs[0][2] << 4) | (chs[0][0] << 7) | (dst_b1 << 9)
      word |= ent << (16 * s)
  _TJ12x2_CACHE[pk12] = word
  return word
def tj123_hi_eval(ja, bi, d, idx):
  ck = (ja, bi, d, idx)
  v = _TJHI_CACHE.get(ck)
  if v is not None: return v
  q, er, epr, yq, een = idx & 1, (idx >> 1) & 1, (idx >> 2) & 1, (idx >> 3) & 1, (idx >> 4) & 1
  if d == 19:
    st, gm, hm8, c3, a20 = (idx >> 5) & 3, 0, 0, 0, 0
  else:
    gm, hm8, st, c3 = (idx >> 5) & 1, (idx >> 6) & 1, (idx >> 7) & 3, (idx >> 9) & 1
    a20 = (idx >> 10) & 1 if d == 31 else 0
  gam, sg_r, ep_r = _JA_GAM[ja], _JA_SGR[ja], _BI_EPSR[bi]
  k1b = q | (((ETA >> d) & 1) << 1) | (((gam >> d) & 1) << 2) | ((((gam >> (d + 1)) & 1) << 3) if d < 31 else 0)
  kap = ((sg_r >> d) & 1) ^ ((ep_r >> d) & 1) ^ er ^ epr
  kapn = ((sg_r >> ((d + 1) & 31)) & 1) ^ ((ep_r >> ((d + 1) & 31)) & 1) ^ een
  k2b = er | (epr << 1) | (((sg_r >> d) & 1) << 2) | (kap << 3) | (kapn << 4)
  u, a = st & 1, (st >> 1) & 1
  o1, o2 = TJ1[k1b | (u << 4)], TJ2[k2b | (a << 5) | ((yq ^ u) << 6)]
  if d == 31:
    ok = (int(bool(o2 & 1) and ((o2 >> 2) & 1) == a20)
       | (int(bool(o2 & 2) and ((o2 >> 3) & 1) == a20) << 1))
  else:
    ok = o1 & o2 & 3
  o3 = h2m0 = 0
  if ok and d >= 20:
    m = d - 20; th, mu, tau = THETAS[ja], MUS[bi], TAUS[ja]; chi = th ^ mu ^ tau
    k3 = (((th >> m) & 1) << 1) | (((mu >> m) & 1) << 2) | (((chi >> m) & 3) << 3)
    o3 = TJ3[k3 | gm | (c3 << 5)]
    h2m0 = hm8 ^ ((o2 >> 4) & 1)
    ok = (int(bool(ok & 1) and bool((o3 >> h2m0) & 1))
       | (int(bool(ok & 2) and bool((o3 >> (h2m0 ^ 1)) & 1)) << 1))
  if ok in (1, 2):
    hv = 0 if ok == 1 else 1
    gb = (o1 >> (4 + hv)) & 1
    nst = ((o1 >> (2 + hv)) & 1) | (((o2 >> (2 + hv)) & 1) << 1)
    nc3 = ((o3 >> (2 + (h2m0 ^ hv))) & 1) if d >= 20 else 0
    ent = ok | (hv << 2) | (gb << 3) | (nst << 4) | (nc3 << 6)
  elif ok == 3:
    gb0, gb1 = (o1 >> 4) & 1, (o1 >> 5) & 1
    st0 = ((o1 >> 2) & 1) | (((o2 >> 2) & 1) << 1)
    st1 = ((o1 >> 3) & 1) | (((o2 >> 3) & 1) << 1)
    c30 = ((o3 >> (2 + h2m0)) & 1) if d >= 20 else 0
    c31 = ((o3 >> (2 + (h2m0 ^ 1))) & 1) if d >= 20 else 0
    ent = 3 | (gb0 << 3) | (st0 << 4) | (c30 << 6) | (gb1 << 8) | (st1 << 9) | (c31 << 11)
  else:
    ent = 0
  _TJHI_CACHE[ck] = ent
  return ent
def bcast4_20(v):
  r = 0
  for k in range(4): r |= v << (20 * k)
  return r
B4_C16 = sum((k >> 1) << (20 * k) for k in range(4))
B4_C9 = sum((k & 1) << (20 * k) for k in range(4))
B4_ONE = bcast4_20(1)
B4_B19 = bcast4_20(1 << 19)
M4_7 = bcast4_20(0x7F)
M4_9 = bcast4_20(0x1FF)
M4_15 = bcast4_20(0x7FFF)
M4_16 = bcast4_20(0xFFFF)
M4_2 = bcast4_20(0x3)
M4_8 = bcast4_20(0xFF)
M4_10 = bcast4_20(0x3FF)
M4_0A = bcast4_20(0x0A)
B4_08 = bcast4_20(0x08)
B4_Y11_H7 = bcast4_20((Y11 >> 25) & 0x7F)
B4_Y11_H7P1 = bcast4_20(((Y11 >> 25) & 0x7F) + 1)
B4_Y11_2 = bcast4_20(Y11 & 0x3)
B4_Y11_8 = bcast4_20(Y11 & 0xFF)
B4_Y11_10 = bcast4_20(Y11 & 0x3FF)
B4_M_LO9 = bcast4_20(BCS[0] & 0x3)
B4_T9 = bcast4_20(QCS[0] & 0x3)
B4_M_LO15 = tuple(bcast4_20(BCS[bi] & 0xFF) for bi in (0, 1))
B4_T15 = tuple(bcast4_20(QCS[bi] & 0xFF) for bi in (0, 1))
B4_M_LO17 = tuple(bcast4_20(BCS[bi] & 0x3FF) for bi in (0, 1))
B4_T17 = tuple(bcast4_20(QCS[bi] & 0x3FF) for bi in (0, 1))
B4_Z16_LUT = (0, bcast4_20(1 << 16))
def guard_g7_4lane(h7, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12_h7):
  t = bcast4_20(h7 & 0x7F) ^ b4_e1
  z = ((t + b4_c2c) & M4_7) ^ b4_c2b
  ed = ((z + b4_y1w) & M4_7) ^ b4_y12_h7
  d0 = ((ed + B4_Y11_H7) & M4_0A) ^ B4_08
  z0 = (d0 - B4_ONE) & (~d0) & B4_B19
  d1 = ((ed + B4_Y11_H7P1) & M4_0A) ^ B4_08
  z1 = (d1 - B4_ONE) & (~d1) & B4_B19
  return z0 | z1
def guard_4lane(h, m_nb, m_kb, m_lo, b4_y11, b4_tgt, am, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12):
  t = bcast4_20(h) ^ b4_e1
  z = ((t + b4_c2c) & m_nb) ^ b4_c2b
  lo = (((((z + b4_y1w) >> 7) & m_kb) ^ b4_y12) + b4_y11) & m_lo
  d = lo ^ b4_tgt
  return am & (d - B4_ONE) & (~d)
def guard_g17_4lane(h, bi, am, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12, z16_b):
  t = bcast4_20(h & 0xFFFF) ^ b4_e1
  z = (((t + b4_c2c) & M4_16) ^ b4_c2b) | B4_Z16_LUT[((h >> 16) & 1) ^ z16_b]
  lo = (((((z + b4_y1w) >> 7) & M4_10) ^ b4_y12) + B4_Y11_10) & B4_M_LO17[bi]
  d = lo ^ B4_T17[bi]
  return am & (d - B4_ONE) & (~d)
def guard_hi_bits(h, depth, e1, c2c, c2b, y1w, y12):
  nb, kb = depth - 16, depth - 23
  m_nb, m_kb = (1 << nb) - 1, (1 << kb) - 1
  y14 = ((h >> 16) & m_nb) ^ (e1 & m_nb)
  z = ((y14 + (c2c & m_nb)) & m_nb) ^ (c2b & m_nb)
  ed1 = ((((z >> 7) & m_kb) + (y1w & m_kb)) & m_kb) ^ (y12 & m_kb)
  c0 = ((Y11 >> 16) + ed1) & m_kb
  tgt = 0x16 & m_kb
  return c0 == tgt or c0 == ((tgt - 1) & m_kb)
# Step CO context lines (43 member-free lines + SC1024 & B5_QUAD LUTs)
def co_ctx(ow, flags=FLAGS):
  c0d1, d2a1, d2b1, s11, s4, x9, w6 = ow
  x2 = (d2a1 + d2b1 + W13) & M
  x8 = rol(X7, 7) ^ d2b1
  c0c1 = (x8 + c0d1) & M
  k3a1 = (IV[3] + IV[7] + w6) & M
  k3d1 = ror(k3a1 ^ flags, 16)
  k3c1 = (IV[3] + k3d1) & M
  s15 = (s11 - k3c1) & M
  s3 = rol(s15, 8) ^ k3d1
  k3b1 = ror(IV[7] ^ k3c1, 12)
  d3a1 = (s3 + s4) & M
  s7 = ror(k3b1 ^ s11, 7)
  d3b1 = (X3 - d3a1) & M
  d2c1 = rol(d2b1, 12) ^ s7
  d3c1 = rol(d3b1, 12) ^ s4
  x4 = ror(d3b1 ^ x9, 7)
  x13 = (x8 - d2c1) & M
  x14 = (x9 - d3c1) & M
  c0b1 = ror(x4 ^ c0c1, 12)
  d2d1 = rol(x13, 8) ^ x2
  d3d1 = rol(x14, 8) ^ X3
  s13 = rol(d2d1, 16) ^ d2a1
  s9 = (d3c1 - d3d1) & M
  k1c1 = (s9 - s13) & M
  k1d1 = (k1c1 - IV[1]) & M
  k1a1 = rol(k1d1, 16)
  w2 = (k1a1 - IV[1] - IV[5]) & M
  s14 = rol(d3d1, 16) ^ d3a1
  k1b1 = ror(IV[5] ^ k1c1, 12)
  s10 = (K2C + s14) & M
  s5 = ror(k1b1 ^ s9, 7)
  s1 = rol(s13, 8) ^ k1d1
  w3 = (s1 - k1a1 - k1b1) & M
  s8 = (d2c1 - d2d1) & M
  k0b1 = rol(s4, 7) ^ s8
  s2 = rol(s14, 8) ^ K2D
  s6 = ror(K2B ^ s10, 7)
  k0c1 = rol(k0b1, 12) ^ IV[4]
  s12 = (s8 - k0c1) & M
  w7 = (s3 - k3a1 - k3b1) & M
  w12 = (d2a1 - s2 - s7) & M
  k0d1 = (k0c1 - IV[0]) & M
  s0 = rol(s12, 8) ^ k0d1
  w5 = (s2 - K2A - K2B) & M
  A = (c0b1 + w6 + x4 + w2) & M
  L = RX15_24 ^ s15
  S05 = (s0 + s5) & M
  RC0D1 = rol(c0d1, 16)
  cb4, cc4, cd4, A4, L4, S4 = (c0b1 >> 8) & 15, (c0c1 >> 8) & 15, (c0d1 >> 16) & 15, (A >> 16) & 15, L & 15, S05 & 15
  sc4 = []
  for bo in range(4):
    bo8, bo16 = bo >> 1, bo & 1
    wins = []
    for s in range(4):
      y4 = (((1 + SUPER_DE[s] - 12) & 31) >> 1) & 15
      om4 = (((((((y4 ^ cb4) - cc4 - bo8) & 15) ^ cd4) - A4 - bo16) & 15) ^ L4) + ((1 + SUPER_DE[s]) & 15) - S4
      if (om4 & 2):
        wins.append(s | (4 if (om4 & 8) else 0))
    assert len(wins) == 2
    sc4.append(tuple(wins))
  cb5, cc5, cd5, A5, L5, S5 = (c0b1 >> 25) & 31, (c0c1 >> 25) & 31, (c0d1 >> 1) & 31, (A >> 1) & 31, (L >> 17) & 31, (S05 >> 17) & 31
  b5_lut = [None] * 16
  for bo25 in (0, 1):
    for bo1 in (0, 1):
      for c17i in (0, 1, 2):
        k12 = (bo25 << 3) | (bo1 << 2) | c17i
        base5 = (1 - S5 + c17i - 1) & 31
        qs = []
        for ql in range(8):
          q5 = Q5_TAB[ql]
          t = ((((((2 + q5) & 31) ^ cb5) - cc5 - bo25) & 31) ^ cd5)
          t = ((t - A5 - bo1) & 31) ^ L5
          om5 = (t + base5 + (q5 << 1)) & 31
          if (om5 & 7) == 4: continue
          qv = ql if ((0xEFE0000F >> om5) & 1) else (ql | 8)
          qs.append((QUAD_DE[qv], QUAD_DU[qv]))
        assert len(qs) in (6, 8)
        b5_lut[k12] = tuple(qs)
  return dict(
    c0d1=c0d1, c0c1=c0c1, c0b1=c0b1, A=A, L=L, S05=S05, RC0D1=RC0D1,
    w2=w2, w3=w3, w5=w5, w6=w6, w7=w7, w12=w12,
    s0=s0, s1=s1, s5=s5, s6=s6, s10=s10, s11=s11, s12=s12, s15=s15,
    x2=x2, x9=x9, x13=x13, x14=x14, k0b1=k0b1, k0d1=k0d1,
    cb_xor_cc=c0b1 ^ c0c1, L5=L5, ctx_b5c=S5, sc4=tuple(sc4), b5_lut=tuple(b5_lut),
    B_c0b1=bcast7(c0b1), B_nc0c1=bcast7((-c0c1) & M), B_c0d1=bcast7(c0d1),
    B_nA=bcast7((-A) & M), B_L=bcast7(L), B_nS05=bcast7((-S05) & M),
    B_nY3=bcast7((-Y3) & M), B_nc0b1w6=bcast7((-(c0b1 + w6)) & M),
    B_RX15=bcast7(RX15), B_RC0D1=bcast7(RC0D1), B_K=bcast7((X11 - s11) & M) + B_GUARD33,
    B_s12=bcast7(s12), B_ns1s6=bcast7((-(s1 + s6)) & M), B_s10=bcast7(s10),
    B_s5=bcast7(s5), B_X15=bcast7(X15), B_w3=bcast7(w3), B_x13=bcast7(x13), B_x9=bcast7(x9),
  )
def detect_straddle_slice(ctx):
  y12_t = ((ctx['A'] >> 8) & 0xFF) ^ ((ctx['c0d1'] >> 8) & 0xFF)
  y8_t = (y12_t + (ctx['c0c1'] & 0xFF)) & 0xFF
  yh_t = y8_t ^ (ctx['c0b1'] & 0xFF)
  hi_diff = ((yh_t & 0x7F) - BASE_HI) & 0x7F
  if (yh_t >> 7) == BASE_B0 and (hi_diff & 0x38) == 0:
    return (hi_diff & 7) | ((hi_diff >> 3) & 8)
  return -1
def detect_straddle_loop(ctx):
  a_b1 = (ctx['A'] >> 8) & 0xFF
  c0b_lo, c0c_lo, c0d_b1 = ctx['c0b1'] & 0xFF, ctx['c0c1'] & 0xFF, (ctx['c0d1'] >> 8) & 0xFF
  for h in range(16):
    yh = (HI_E[h] - Y3) & M
    y8_lo = (((yh >> 25) & 0x7F) | ((yh & 1) << 7)) ^ c0b_lo
    if (((y8_lo - c0c_lo) & 0xFF) ^ c0d_b1) == a_b1:
      return h
  return -1
def scalar_member(ctx, e1):
  y = (e1 - Y3) & M; u = rol(y, 7)
  y8 = u ^ ctx['c0b1']; y12 = (y8 - ctx['c0c1']) & M
  y0 = rol(y12, 8) ^ ctx['c0d1']; x0 = (y0 - ctx['A']) & M
  om = ((rol(x0, 16) ^ ctx['L']) + e1 - ctx['S05']) & M
  c0a1 = (y0 - ctx['c0b1'] - ctx['w6']) & M; d0d1 = x0 ^ RX15
  x12 = c0a1 ^ ctx['RC0D1']; d1c1 = (X11 - x12) & M; d1d1 = (d1c1 - ctx['s11']) & M
  x1 = rol(x12, 8) ^ d1d1; d1a1 = rol(d1d1, 16) ^ ctx['s12']
  w10 = (d1a1 - ctx['s1'] - ctx['s6']) & M; d0c1 = (ctx['s10'] + d0d1) & M
  d0b1 = ror(ctx['s5'] ^ d0c1, 12); x10 = (d0c1 + X15) & M; x5 = ror(d0b1 ^ x10, 7)
  c1a1 = (x1 + x5 + ctx['w3']) & M; c1d1 = ror(ctx['x13'] ^ c1a1, 16)
  c1c1 = (ctx['x9'] + c1d1) & M; c1b1 = ror(x5 ^ c1c1, 12)
  y1 = (c1a1 + c1b1 + w10) & M; y13 = ror(c1d1 ^ y1, 8); y9 = (c1c1 + y13) & M
  d1b1 = ror(ctx['s6'] ^ d1c1, 12); x6 = ror(d1b1 ^ X11, 7)
  c2a1 = (ctx['x2'] + x6 + ctx['w7']) & M; c2d1 = ror(ctx['x14'] ^ c2a1, 16)
  c2c1 = (x10 + c2d1) & M; c2b1 = ror(x6 ^ c2c1, 12)
  d0a1 = rol(d0d1, 16) ^ ctx['s15']
  w8 = (d0a1 - ctx['S05']) & M; w9 = (x0 - d0a1 - d0b1) & M; w11 = (x1 - d1a1 - d1b1) & M
  return dict(e1=e1, y=y, u=u, y12=y12, y0=y0, x0=x0, om=om, y1=y1, y9=y9,
        x12=x12, d0c1=d0c1, c2a1=c2a1, c2b1=c2b1, c2c1=c2c1, c2d1=c2d1,
        w8=w8, w9=w9, w10=w10, w11=w11)
def packed_omega_batch(ctx, pe, pu):
  y8 = pu ^ ctx['B_c0b1']
  ok = mb_add_ok(y8, ctx['B_nc0c1']); y12 = y8 + ctx['B_nc0c1']
  y0 = pror7(y12, 24) ^ ctx['B_c0d1']
  ok = ok and mb_add_ok(y0, ctx['B_nA']); x0 = y0 + ctx['B_nA']
  d0a1 = pror7(x0, 16) ^ ctx['B_L']
  ok = ok and mb_add_ok(d0a1, pe, ctx['B_nS05']); om = d0a1 + pe + ctx['B_nS05']
  return y12, y0, x0, om, ok
def packed_y9_direct(ctx, pu):
  """Gen-3 Y9_DIRECT: y0x0_7 (9 ops, NO om, NO px0 mask) + y9_body_allreg (55 ops, guarded SUB!)."""
  y8 = pu ^ ctx['B_c0b1']
  ok = mb_add_ok(y8, ctx['B_nc0c1']); y12 = y8 + ctx['B_nc0c1']
  y0 = pror7(y12, 24) ^ ctx['B_c0d1']
  ok = ok and mb_add_ok(y0, ctx['B_nA']); x0 = y0 + ctx['B_nA']
  ok = ok and mb_add_ok(y0, ctx['B_nc0b1w6']); c0a1 = y0 + ctx['B_nc0b1w6']
  d0d1 = x0 ^ ctx['B_RX15']
  x12 = c0a1 ^ ctx['B_RC0D1']
  ok = ok and mb_sub_ok(ctx['B_K'], x12); d1d1 = ctx['B_K'] - x12
  x1 = pror7(x12, 24) ^ d1d1
  d1a1 = pror7(d1d1, 16) ^ ctx['B_s12']
  ok = ok and mb_add_ok(d1a1, ctx['B_ns1s6']); w10 = d1a1 + ctx['B_ns1s6']
  ok = ok and mb_add_ok(d0d1, ctx['B_s10']); d0c1 = d0d1 + ctx['B_s10']
  d0b1 = pror7(ctx['B_s5'] ^ d0c1, 12)
  ok = ok and mb_add_ok(d0c1, ctx['B_X15']); x10 = d0c1 + ctx['B_X15']
  x5 = pror7(d0b1 ^ x10, 7)
  ok = ok and mb_add_ok(x1, x5, ctx['B_w3']); c1a1 = x1 + x5 + ctx['B_w3']
  c1d1 = pror7(ctx['B_x13'] ^ c1a1, 16)
  ok = ok and mb_add_ok(c1d1, ctx['B_x9']); c1c1 = c1d1 + ctx['B_x9']
  c1b1 = pror7(x5 ^ c1c1, 12)
  ok = ok and mb_add_ok(c1a1, c1b1, w10); y1 = c1a1 + c1b1 + w10
  y13 = pror7(c1d1 ^ y1, 8)
  ok = ok and mb_add_ok(c1c1, y13); y9 = c1c1 + y13
  return y9, y1, x12, d0c1, y0, x0, ok
def build_messages_ct(ctx, mv, c1):
  e1d1 = (c1 - Y11) & M; e1a1 = rol(e1d1, 16) ^ mv['y12']
  y6 = (e1a1 - mv['y1'] - ctx['w12']) & M; y10 = rol(y6, 7) ^ mv['c2b1']
  y14 = (y10 - mv['c2c1']) & M; y2 = rol(y14, 8) ^ mv['c2d1']
  w0 = (y2 - mv['c2a1'] - mv['c2b1']) & M; k0a1 = (IV[0] + IV[4] + w0) & M
  t = rol(ctx['k0d1'], 16) ^ k0a1; w1 = (ctx['s0'] - k0a1 - ctx['k0b1']) & M
  wA = [w0, w1, ctx['w2'], ctx['w3'], W4, ctx['w5'], ctx['w6'], ctx['w7'],
     mv['w8'], mv['w9'], mv['w10'], mv['w11'], ctx['w12'], W13, 0, 0]
  wB = list(wA); wB[4] = W4B; wB[5] = (ctx['w5'] + DELTA5) & M
  return t, wA, wB
def root_pair_for_t0(ow, e1):
  ctx = co_ctx(ow, ROOT_FLAGS); mv = scalar_member(ctx, e1)
  k0a1 = rol(ctx['k0d1'], 16); w0 = (k0a1 - IV[0] - IV[4]) & M
  y2 = (mv['c2a1'] + mv['c2b1'] + w0) & M; y14 = ror(y2 ^ mv['c2d1'], 8)
  y10 = (y14 + mv['c2c1']) & M; y6 = ror(y10 ^ mv['c2b1'], 7)
  e1a1 = (y6 + mv['y1'] + ctx['w12']) & M; e1d1 = ror(e1a1 ^ mv['y12'], 16)
  c1 = (Y11 + e1d1) & M
  t, wA, wB = build_messages_ct(ctx, mv, c1)
  assert t == 0
  return struct.pack('<14I', *wA[:14]), struct.pack('<14I', *wB[:14]) + b'\x00\x00'
def run_solver_gen3(Q, y, E, e1, c2c, c2b, y1w, y12, X, a20, d4_pack, use_guards=True, max_nodes=None):
  """Audited Gen-3 Nuclear S2 solver: TJ12_03 -> TJ12_3x4 -> G7_JOINT4 -> TJ12_2_7 -> G9 ->
  TJ12_2_9 -> TJ12_1_11 + in-reg TJ12_12x4 -> G15 -> TJ12_15 -> G17_4LANE -> TJ12_1_18 -> TJ123_HI."""
  debit = U_PASS_KEY_BASE
  Ep = (E + DY3) & M; E_r, Ep_r = ror(E, 20), ror(Ep, 20); yq_w, ee_w = y ^ Q, E_r ^ Ep_r
  b4 = lambda d: ((Q >> d) & 1) | (((E_r >> d) & 1) << 1) | (((Ep_r >> d) & 1) << 2) | (((yq_w >> d) & 1) << 3)
  pk4 = b4(4) | (b4(5) << 4) | (b4(6) << 8) | (((ee_w >> 7) & 1) << 12)
  pk7 = (b4(7) << 2) | (b4(8) << 6) | (((ee_w >> 9) & 1) << 10)
  pk9 = (b4(9) << 2) | (b4(10) << 6) | (((ee_w >> 11) & 1) << 10)
  pk11 = b4(11) | (((ee_w >> 12) & 1) << 4)
  pk12 = b4(12) | (b4(13) << 4) | (b4(14) << 8) | (((ee_w >> 15) & 1) << 12)
  pk15 = (b4(15) << 2) | (b4(16) << 6) | (b4(17) << 10) | (((ee_w >> 18) & 1) << 14)
  pk18 = b4(18) | (((ee_w >> 19) & 1) << 4)
  t12_w = tj12_12x2_eval(pk12)
  h0_bit = (d4_pack >> 1) & 1
  swar_init = False
  b4_e1 = b4_c2c = b4_c2b = b4_y1w = b4_y12 = b4_y12_h7 = z16_b = 0
  c_fam = c_lv = nodes = 0
  roots, certs = [], []
  truncated = False
  def ensure_swar():
    nonlocal debit, swar_init, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12, b4_y12_h7, z16_b
    if not swar_init:
      debit += U_SWAR_BUILD; swar_init = True
      b4_e1 = bcast4_20(e1 >> 16)
      b4_c2c = bcast4_20(c2c >> 16) + B4_C16
      b4_c2b = bcast4_20(c2b >> 16)
      b4_y1w = bcast4_20((y1w >> 9) & 0x1FFFF) + B4_C9
      b4_y12 = bcast4_20((y12 >> 16) & 0x3FF)
      b4_y12_h7 = bcast4_20((y12 >> 9) & 0x7F)
      z16_b = (e1 ^ c2c ^ c2b) & 1
  def run_hi(fam, bi, jb, st0, h0, g0):
    nonlocal debit, c_lv, nodes, truncated
    ja = 2 * fam + jb
    th, tau, mu, bc, qc = THETAS[ja], TAUS[ja], MUS[bi], BCS[bi], QCS[bi]
    stk_h = []; i, st, c3, h, g = 19, st0, 0, h0, g0
    while True:
      if max_nodes is not None and nodes >= max_nodes:
        truncated = True; return
      if i == 32:
        c_lv += 1; debit += U_LEAF
        gv = (Q + h) & M; fv = ror(y ^ gv, 12); e2v = (E + fv) & M; h2v = ror(h ^ e2v, 8)
        if (((gv + h2v) & M) ^ (((gv ^ th) + (h2v ^ mu)) & M)) == tau:
          roots.append((bi, ja, h)); debit += U_CERT
          Y14 = rol(h, 16) ^ e1; Z = ((Y14 + c2c) & M) ^ c2b; Y6 = ror(Z, 7)
          ea1 = (Y6 + y1w) & M; c1 = (Y11 + ror(ea1 ^ y12, 16)) & M
          if (c1 & bc) == qc: certs.append((bi, ja, h, c1))
        debit += U_HI_POP
        if not stk_h: return
        i, st, c3, h, g = stk_h.pop(); continue
      if use_guards and i in (26, 28):
        debit += U_G26 if i == 26 else U_G28
        if not guard_hi_bits(h, i, e1, c2c, c2b, y1w, y12):
          debit += U_HI_POP
          if not stk_h: return
          i, st, c3, h, g = stk_h.pop(); continue
      nodes += 1; debit += U_HI_STEP_1TBL
      idx = b4(i) | (((ee_w >> ((i + 1) & 31)) & 1) << 4)
      if i == 19:
        idx |= st << 5
      else:
        m = i - 20
        idx |= (((g >> m) & 1) << 5) | (((h >> (m + 8)) & 1) << 6) | (st << 7) | (c3 << 9)
        if i == 31: idx |= a20 << 10
      ent = tj123_hi_eval(ja, bi, i, idx)
      ok = ent & 3
      if not ok:
        debit += U_HI_POP
        if not stk_h: return
        i, st, c3, h, g = stk_h.pop(); continue
      if ok == 3:
        debit += U_HI_PUSH
        stk_h.append((i + 1, (ent >> 9) & 3, (ent >> 11) & 1, h | (1 << i), g | (((ent >> 8) & 1) << i)))
        assert len(stk_h) <= 5
      h |= ((ent >> 2) & 1) << i; g |= ((ent >> 3) & 1) << i
      st = (ent >> 4) & 3; c3 = (ent >> 6) & 1; i += 1
  for fam in (0, 1):
    debit += U_FAM_SETUP_3x4
    sub = (X >> (2 * fam)) & 3
    if not sub: continue
    t4 = [tj12_3_list(fam, 0, 4, (pk4 << 2) | s) for s in range(4)]
    if not any(t4): continue
    c_fam += 1
    stk_lo, stk_b1 = [], []
    for j in range(8):
      st4 = (d4_pack >> (2 + 2 * j)) & 3
      chs4 = t4[st4]
      if not chs4:
        debit += U_LO3_4_DEAD; continue
      debit += U_LO3_4_ALIVE
      st7, dh4, dg4 = chs4[0]
      h4 = h0_bit | (j << 1); g4 = (Q + h4) & 15
      h7, g7 = h4 | (dh4 << 4), g4 | (dg4 << 4)
      if use_guards:
        ensure_swar()
        debit += U_G7_JOINT4
        am = guard_g7_4lane(h7, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12_h7)
        if not am: continue
      else:
        am = B4_B19
      debit += U_LO2_7_FUSED
      w7_b0 = tj12_2_eval(fam, 0, 7, pk7 | st7)
      for cc in range(w7_b0 & 7):
        debit += U_LO2_7_CH
        ch = (w7_b0 >> (3 + 6 * cc)) & 63
        h9, g9, st9 = h7 | ((ch & 3) << 7), g7 | (((ch >> 2) & 3) << 7), (ch >> 4) & 3
        if use_guards:
          debit += U_G_4LANE
          am9 = guard_4lane(h9, M4_9, M4_2, B4_M_LO9, B4_Y11_2, B4_T9, am, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12)
        else:
          am9 = am
        if am9:
          debit += U_LO_PUSH_REG; stk_lo.append((9, st9, h9, g9, am9))
      if sub & 2:
        w7_b1 = tj12_2_eval(fam, 1, 7, pk7 | st7)
        for cc in range(w7_b1 & 7):
          debit += U_LO2_7_CH
          ch = (w7_b1 >> (3 + 6 * cc)) & 63
          h9, g9, st9 = h7 | ((ch & 3) << 7), g7 | (((ch >> 2) & 3) << 7), (ch >> 4) & 3
          if use_guards:
            debit += U_G_4LANE
            am9 = guard_4lane(h9, M4_9, M4_2, B4_M_LO9, B4_Y11_2, B4_T9, am, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12)
          else:
            am9 = am
          if am9:
            debit += U_LO_PUSH_REG; stk_b1.append((9, st9, h9, g9, am9))
    for bi in (0, 1):
      stk = stk_lo if bi == 0 else stk_b1
      if not stk: continue
      while True:
        debit += U_LO_POP_REG
        if not stk or truncated: break
        i, st, h, g, am = stk.pop()
        if i >= 19:
          run_hi(fam, bi, i - 19, st, h, g); continue
        while True:
          if max_nodes is not None and nodes >= max_nodes:
            truncated = True; break
          if i == 9:
            nodes += 1; debit += U_LO2_9
            w9 = tj12_2_eval(fam, bi, 9, pk9 | st)
            cnt = w9 & 7
            if not cnt: break
            for cc in range(1, cnt):
              ch = (w9 >> (3 + 6 * cc)) & 63
              debit += U_LO2_9_CH + U_LO_PUSH_REG
              stk.append((11, (ch >> 4) & 3, h | ((ch & 3) << 9), g | (((ch >> 2) & 3) << 9), am))
            ch0 = (w9 >> 3) & 63
            h |= (ch0 & 3) << 9; g |= ((ch0 >> 2) & 3) << 9; st = (ch0 >> 4) & 3; i = 11
          elif i == 11:
            nodes += 1; debit += U_LO1_11
            e11 = tj12_1_eval(11, pk11 | (st << 5))
            cnt11 = e11 & 3
            if not cnt11: break
            first_f = None
            for cc in range(cnt11):
              ch = (e11 >> (2 + 4 * cc)) & 15
              s12 = (ch >> 2) & 3
              t12 = (t12_w >> (16 * s12)) & 0xFFFF
              if not (t12 & 1):
                debit += U_T12_DEAD; continue
              debit += U_T12_ALIVE
              bh, bg = h | ((ch & 1) << 11), g | (((ch >> 1) & 1) << 11)
              h12, g12, s15, ds = (t12 >> 1) & 7, (t12 >> 4) & 7, (t12 >> 7) & 3, 1 | (((t12 >> 9) & 1) << 1)
              f0 = (15, s15, bh | (h12 << 12), bg | (g12 << 12), am)
              f1 = (15, s15 ^ ds, bh | ((h12 ^ 6) << 12), bg | ((g12 ^ 2) << 12), am)
              if first_f is None: first_f = f0
              else: debit += U_LO_PUSH_REG; stk.append(f0)
              debit += U_LO_PUSH_REG; stk.append(f1)
            if first_f is None: break
            i, st, h, g, am = first_f
          elif i == 15:
            if use_guards:
              debit += U_G_4LANE
              am = guard_4lane(h, M4_15, M4_8, B4_M_LO15[bi], B4_Y11_8, B4_T15[bi], am, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12)
              if not am: break
            nodes += 1; debit += U_LO3_15
            chs15 = tj12_3_list(0, 0, 15, pk15 | st)
            if not chs15: break
            st, dh15, dg15 = chs15[0]
            h |= dh15 << 15; g |= dg15 << 15; i = 18
          elif i == 18:
            if use_guards:
              debit += U_G17_4LANE
              am = guard_g17_4lane(h, bi, am, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12, z16_b)
              if not am: break
            nodes += 1; debit += U_LO1_18
            e18 = tj12_1_eval(18, pk18 | (st << 5))
            cnt = e18 & 3
            if not cnt: break
            for cc in range(cnt):
              ch = (e18 >> (2 + 4 * cc)) & 15
              nh, ng, nst = h | ((ch & 1) << 18), g | (((ch >> 1) & 1) << 18), (ch >> 2) & 3
              jbs = (1,) if bi == 1 else tuple(jv for jv in (0, 1) if (sub >> jv) & 1)
              for jv in jbs:
                debit += U_LO_PUSH_REG; stk.append((19 + jv, nst, nh, ng, am))
            break
  return debit, c_fam, c_lv, roots, certs, truncated
_E2_LU = {}
for _bi, _ja in OUTCOMES_S2:
  _sg, _ep = SIGMAS[_ja], EPSS[_bi]; _tbl = []
  for _d in range(32):
    _dyi, _sgi, _epsi = (DY3 >> _d) & 1, (_sg >> _d) & 1, (_ep >> _d) & 1; _pair = []
    for _e2i in (0, 1):
      _e2pi = _e2i ^ _epsi; _nxt = [0] * 8
      for _s in range(8):
        _c1, _c2, _c3 = _s & 1, (_s >> 1) & 1, (_s >> 2) & 1; _m = 0
        for _eb in (0, 1):
          _fb = _e2i ^ _eb ^ _c1; _nc1 = maj(_eb, _fb, _c1)
          _ep2 = _eb + _dyi + _c2; _epb = _ep2 & 1; _nc2 = _ep2 >> 1
          _s2 = _epb + (_fb ^ _sgi) + _c3
          if (_s2 & 1) == _e2pi: _m |= 1 << (_nc1 | (_nc2 << 1) | ((_s2 >> 1) << 2))
        _nxt[_s] = _m
      _pair.append(tuple(_nxt))
    _tbl.append(tuple(_pair))
  _E2_LU[(_bi, _ja)] = tuple(_tbl)
def _e2_ok_fast(bi, ja, e2):
  tbl = _E2_LU[(bi, ja)]; st = 1
  for d in range(32):
    nxt = tbl[d][(e2 >> d) & 1]; nst = 0; t = st
    while t:
      lb = t & -t; nst |= nxt[lb.bit_length() - 1]; t ^= lb
    if not nst: return False
    st = nst
  return True
def plant_root_check(seed_bytes, outcome_idx=None):
  """Plant a deterministic real 32-bit E3 root for ANY of the 6 S2 outcomes and verify
  B14, T29_31, TJ12_03, and BOTH guarded & unguarded Gen-3 Nuclear solvers recover it."""
  r = hashlib.shake_256(b'plant3:' + seed_bytes).digest(40)
  oidx = (r[0] % 6) if outcome_idx is None else (outcome_idx % 6)
  bi, ja = OUTCOMES_S2[oidx]
  th, sg, tau, eps, mu, bc, qc = THETAS[ja], SIGMAS[ja], TAUS[ja], EPSS[bi], MUS[bi], BCS[bi], QCS[bi]
  gam = ETA ^ th; chi = th ^ mu ^ tau
  for outer in range(512):
    ab_int = int.from_bytes(hashlib.shake_256(b'qh3:' + seed_bytes + struct.pack('<IB', outer, oidx)).digest(8), 'little')
    c0 = Q = h = 0
    for i in range(32):
      gi = (gam >> i) & 1; gi1 = (gam >> (i + 1)) & 1 if i < 31 else 0; ei = (ETA >> i) & 1
      opts = [(qb, hb, maj(qb, hb, c0)) for qb in (0, 1) for hb in (0, 1)
          if i == 31 or (maj(qb, hb, c0) ^ maj(qb, hb ^ ei, c0 ^ gi)) == gi1]
      qb, hb, c0 = opts[((ab_int >> (2 * i)) & 3) % len(opts)]
      Q |= qb << i; h |= hb << i
    g = (Q + h) & M
    ok3 = [0] * 33; ok3[32] = 3; opts3 = [None] * 32
    for i in range(31, -1, -1):
      gb, ti, mi = (g >> i) & 1, (th >> i) & 1, (mu >> i) & 1
      ci, ci1 = (chi >> i) & 1, ((chi >> (i + 1)) & 1 if i < 31 else 0); msk = 0; oc = ([], [])
      for c in (0, 1):
        for hb in (0, 1):
          nc = maj(gb, hb, c)
          if i < 31 and (nc ^ maj(gb ^ ti, hb ^ mi, c ^ ci)) != ci1: continue
          if (ok3[i + 1] >> nc) & 1: oc[c].append((hb, nc))
        if oc[c]: msk |= 1 << c
      ok3[i] = msk; opts3[i] = oc
    if not (ok3[0] & 1): continue
    raw_h2 = hashlib.shake_256(b'h2c:' + seed_bytes + struct.pack('<IB', outer, oidx)).digest(512 * 4)
    for k in range(512):
      v = struct.unpack_from('<I', raw_h2, 4 * k)[0]; c0 = h2 = 0
      for i in range(32):
        oc = opts3[i][c0]; hb, c0 = oc[0] if len(oc) == 1 else oc[(v >> i) & 1]; h2 |= hb << i
      e2 = h ^ rol(h2, 8)
      if not _e2_ok_fast(bi, ja, e2): continue
      e2p = e2 ^ eps; ok2 = [0] * 33; ok2[32] = 255
      for i in range(31, -1, -1):
        e2i, e2pi, dyi, sgi = (e2 >> i) & 1, (e2p >> i) & 1, (DY3 >> i) & 1, (sg >> i) & 1; msk = 0
        for st in range(8):
          c1_, c2_, c3_ = st & 1, (st >> 1) & 1, (st >> 2) & 1
          for eb in (0, 1):
            fb = e2i ^ eb ^ c1_; nc1 = maj(eb, fb, c1_)
            ep2 = eb + dyi + c2_; epb = ep2 & 1; nc2 = ep2 >> 1
            s2 = epb + (fb ^ sgi) + c3_
            if (s2 & 1) == e2pi and ((ok2[i + 1] >> (nc1 | (nc2 << 1) | ((s2 >> 1) << 2))) & 1):
              msk |= 1 << st; break
        ok2[i] = msk
      if not (ok2[0] & 1): continue
      c1_ = c2_ = c3_ = E = f = 0
      for i in range(32):
        e2i, e2pi, dyi, sgi = (e2 >> i) & 1, (e2p >> i) & 1, (DY3 >> i) & 1, (sg >> i) & 1; opts = []
        for eb in (0, 1):
          fb = e2i ^ eb ^ c1_; nc1 = maj(eb, fb, c1_)
          ep2 = eb + dyi + c2_; epb = ep2 & 1; nc2 = ep2 >> 1
          s2 = epb + (fb ^ sgi) + c3_
          if (s2 & 1) == e2pi and ((ok2[i + 1] >> (nc1 | (nc2 << 1) | ((s2 >> 1) << 2))) & 1):
            opts.append((eb, fb, nc1, nc2, s2 >> 1))
        eb, fb, c1_, c2_, c3_ = opts[((v >> i) & 1) % len(opts)]
        E |= eb << i; f |= fb << i
      y = rol(f, 12) ^ g
      a20 = 0
      for d in range(20): a20 = maj((E >> d) & 1, (f >> d) & 1, a20)
      s17_p = r2_get(E & 0x1FFFF)
      if not s17_p or ((l2_get(s17_p, (E >> 17) & 0x3FF) >> 4) != a20): return False
      if (((y >> 14) ^ (Q >> 14) ^ (E >> 2)) & 1) != 1: return False
      if ((Q ^ (Q >> 1)) & 0x0E009000) != 0x08001000: return False
      c17 = ((E & 0x1FFFF) + (DY3 & 0x1FFFF)) >> 17
      k29 = (Q >> 29) | (((y >> 29) & 7) << 3) | (((E >> 17) & 7) << 6) | (c17 << 9) | (a20 << 10)
      if not T29_31[k29]: return False
      c20 = (((E >> 17) & 7) + ((DY3 >> 17) & 7) + c17) >> 3
      K = (Q & 15) | ((y & 15) << 4) | (((E >> 20) & 31) << 8) | (c20 << 13) | (a20 << 14)
      d4_pack = tj12_03_eval(K)
      if not d4_pack: return False
      e1, c2c, c2b, y1w = struct.unpack('<4I', hashlib.shake_256(b'p3b:' + seed_bytes).digest(16))
      Y14 = rol(h, 16) ^ e1; Z = ((Y14 + c2c) & M) ^ c2b; Y6 = ror(Z, 7); ea1 = (Y6 + y1w) & M
      c1_t = qc | (struct.unpack('<I', r[33:37])[0] & ~bc)
      y12 = ea1 ^ rol((c1_t - Y11) & M, 16)
      _, _, _, r_g, c_g, _ = run_solver_gen3(Q, y, E, e1, c2c, c2b, y1w, y12, 1 << ja, a20, d4_pack, True)
      _, _, _, r_u, c_u, _ = run_solver_gen3(Q, y, E, e1, c2c, c2b, y1w, y12, 1 << ja, a20, d4_pack, False)
      return (bi, ja, h) in r_g and (bi, ja, h) in r_u and len(c_g) >= 1 and len(c_g) == len(c_u)
  return False
TRIAL_CLUSTERS = 16
def walk(seed_bytes, trial_idx=0, wr_init=0, credit_init=CREDIT, force_gate=None, n_clusters=TRIAL_CLUSTERS):
  """Run audited Gen-3 Nuclear search on n_clusters (default 16 spanning all 16 HI_OUTER slices)."""
  ow = struct.unpack('<7I', hashlib.shake_256(seed_bytes).digest(28))
  wr, credit = wr_init, credit_init
  units = U_CTX_FIXED
  halted_flag = False
  obs = dict(members=0, opened64=0, opened32=0, strad_skip=0, y9_flushes=0, y9_hits=0,
       m1_lanes=0, passes_b14=0, passes_alive=0, solver_fams=0, leaves=0, roots=0,
       units=U_CTX_FIXED, solver_units=0, skipped_pass=0, checks=0, mismatches=0, halted=0)
  if wr > WB:
    obs['halted'] = 1
    a, b = root_pair_for_t0(ow, HI_E[0] | LOW_E[0])
    return a, b, obs, wr
  ctx = co_ctx(ow, FLAGS)
  h_strad = detect_straddle_slice(ctx)
  obs['checks'] += 1
  if h_strad != detect_straddle_loop(ctx): obs['mismatches'] += 1
  coords = []
  sc_checked = False
  for k in range(n_clusters):
    h_s = k & 15
    if h_s == h_strad:
      obs['strad_skip'] += 1
      continue
    yh = (HI_E[h_s] - Y3) & M; uh = rol(yh, 7)
    y8_lo8 = (uh ^ ctx['c0b1']) & 0xFF
    bo8 = 1 if y8_lo8 < (ctx['c0c1'] & 0xFF) else 0
    y12_lo8 = (y8_lo8 - (ctx['c0c1'] & 0xFF)) & 0xFF
    bo16 = 1 if (y12_lo8 ^ ((ctx['c0d1'] >> 8) & 0xFF)) < ((ctx['A'] >> 8) & 0xFF) else 0
    wins = ctx['sc4'][(bo8 << 1) | bo16]
    if not sc_checked:
      sc_checked = True
      obs['checks'] += 1
      true_w = tuple(s for s in range(8) if (scalar_member(ctx, HI_E[h_s] | SUPER_DE[s])['om'] & 0xA) == 0x2)
      if sorted(wins) != list(true_w): obs['mismatches'] += 1
    s_pick = wins[(trial_idx + k) & 1]
    m_pick = (trial_idx * 5 + k * 3) & 15
    coords.append((h_s, SUPER_DE[s_pick] | MID_DE[m_pick]))
  default_e1 = HI_E[0] | LOW_E[0]
  first_pass_e1 = default_e1
  ex_stk = []
  def run_y9_direct_batch(items):
    nonlocal wr, credit, units, first_pass_e1, halted_flag
    if not items or halted_flag: return
    k_cnt = len(items)
    pe = sum((items[k][0] & M) << (36 * k) for k in range(k_cnt))
    pu = sum((items[k][1] & M) << (36 * k) for k in range(k_cnt))
    py9, py1, px12, pd0c1, py0, px0, mb = packed_y9_direct(ctx, pu)
    obs['checks'] += 1
    if not mb: obs['mismatches'] += 1
    obs['y9_flushes'] += 1; wr += U_Y9_DIRECT; units += U_Y9_DIRECT
    bt5_14 = B_T5 | sum((items[k][3] << (36 * k + 14)) for k in range(k_cnt))
    fl_b31 = sum((1 << (36 * k + 31)) for k in range(k_cnt))
    t_chk = ((py9 ^ (py9 >> 1)) & B_M5) | (py9 & B_BIT14)
    d_chk = t_chk ^ bt5_14
    hit_mask = (d_chk - B_ONE) & (~d_chk) & fl_b31
    for k in range(k_cnt):
      if halted_flag: break
      e1, _, s17, t14 = items[k]
      y9 = (py9 >> (36 * k)) & M
      mv = scalar_member(ctx, e1)
      obs['checks'] += 1
      if mv['y9'] != y9: obs['mismatches'] += 1
      hbit = (hit_mask >> (36 * k + 31)) & 1
      exact_h = int((((y9 ^ (y9 >> 1)) & 0x0E009000) == 0x08001000) and (((y9 >> 14) & 1) == t14))
      if hbit != exact_h: obs['mismatches'] += 1
      if not hbit:
        if bitserial_m1(y9) and (((mv['y'] >> 14) ^ (y9 >> 14) ^ (mv['om'] >> 2)) & 1) == 1:
          obs['skipped_pass'] += 1
        continue
      obs['y9_hits'] += 1; wr += U_Y9_FAST_HIT; units += U_Y9_FAST_HIT
      s14 = r1_get(y9 & 0x3FFF)
      if not s14:
        obs['checks'] += 1
        if bitserial_m1(y9) != 0: obs['mismatches'] += 1
        continue
      m1 = l1_get(s14, (y9 >> 14) & 0x7FFF)
      obs['checks'] += 1
      if m1 != bitserial_m1(y9): obs['mismatches'] += 1
      if not m1: continue
      obs['m1_lanes'] += 1; wr += U_M1; units += U_M1
      x0k = (px0 >> (36 * k)) & M
      om = ((rol(x0k, 16) ^ ctx['L']) + e1 - ctx['S05']) & M
      e2 = l2_get(s17, (om >> 17) & 0x3FF)
      m2, a20 = e2 & 0xF, (e2 >> 4) & 1
      obs['checks'] += 1
      if om != mv['om'] or m2 != bitserial_m2(om): obs['mismatches'] += 1
      X = m1 & m2
      if not X: continue
      obs['passes_b14'] += 1; wr += U_PRE_T29; units += U_PRE_T29
      if first_pass_e1 == default_e1: first_pass_e1 = e1
      y_mem = (e1 - Y3) & M
      c17 = ((om & 0x1FFFF) + (DY3 & 0x1FFFF)) >> 17
      k29 = (y9 >> 29) | (((y_mem >> 29) & 7) << 3) | (((om >> 17) & 7) << 6) | (c17 << 9) | (a20 << 10)
      if not T29_31[k29]: continue
      wr += U_PRE_D03; units += U_PRE_D03
      c20 = (((om >> 17) & 7) + ((DY3 >> 17) & 7) + c17) >> 3
      K = (y9 & 15) | ((y_mem & 15) << 4) | (((om >> 20) & 31) << 8) | (c20 << 13) | (a20 << 14)
      d4_pack = tj12_03_eval(K)
      if not d4_pack: continue
      obs['passes_alive'] += 1; wr += U_PASS_ALIVE; units += U_PASS_ALIVE
      if credit < CM_MAX:
        obs['halted'] = 3; halted_flag = True; break
      y1k = (py1 >> (36 * k)) & M; x12k = (px12 >> (36 * k)) & M
      d0c1k = (pd0c1 >> (36 * k)) & M; y0k = (py0 >> (36 * k)) & M
      my12 = ror(y0k ^ ctx['c0d1'], 8)
      d1c1 = (X11 - x12k) & M; x10 = (d0c1k + X15) & M
      d1b1 = ror(ctx['s6'] ^ d1c1, 12); x6 = ror(d1b1 ^ X11, 7)
      c2a1 = (ctx['x2'] + x6 + ctx['w7']) & M; c2d1 = ror(ctx['x14'] ^ c2a1, 16)
      c2c1 = (x10 + c2d1) & M; c2b1 = ror(x6 ^ c2c1, 12)
      obs['checks'] += 1
      if (my12, c2c1, c2b1) != (mv['y12'], mv['c2c1'], mv['c2b1']): obs['mismatches'] += 1
      y1w = (y1k + ctx['w12']) & M
      deb, fams, lvs, rts, cts, _ = run_solver_gen3(y9, y_mem, om, e1, c2c1, c2b1, y1w, my12, X, a20, d4_pack, True)
      obs['checks'] += 1
      if deb > CM_MAX: obs['mismatches'] += 1
      if deb <= 20000:
        _, _, _, _, cts_u, trunc = run_solver_gen3(y9, y_mem, om, e1, c2c1, c2b1, y1w, my12, X, a20, d4_pack, False, max_nodes=4096)
        if not trunc:
          obs['checks'] += 1
          if len(cts) != len(cts_u): obs['mismatches'] += 1
      credit -= deb; units += deb
      obs['solver_units'] += deb; obs['solver_fams'] += fams
      obs['leaves'] += lvs; obs['roots'] += len(rts)
  def run_prim_and_twin(prim_items):
    run_y9_direct_batch(prim_items)
    twin_items = [(e ^ (1 << 23), u ^ 0xC0000000, s17, t14) for (e, u, s17, t14) in prim_items]
    run_y9_direct_batch(twin_items)
  b5_checked = False
  for b_start in range(0, len(coords), 7):
    if halted_flag: break
    batch_c = coords[b_start:b_start + 7]
    es = [HI_E[h_s] | de for h_s, de in batch_c]
    us = [rol((e - Y3) & M, 7) for e in es]
    pe = sum(es[k] << (36 * k) for k in range(len(es)))
    pu = sum(us[k] << (36 * k) for k in range(len(us)))
    py12, py0, px0, pom, mb = packed_omega_batch(ctx, pe, pu)
    obs['checks'] += 1
    if not mb: obs['mismatches'] += 1
    for k in range(len(es)):
      if halted_flag: break
      e0, u0 = es[k], us[k]
      om0 = (pom >> (36 * k)) & M
      gr_b = gr2_get(om0 & 0x7FFF)
      gate_ok = (gr_b != 0) if force_gate is None else bool(force_gate(int(gr_b != 0)))
      if not gate_ok:
        if b_start == 0 or force_gate is not None:
          for j in range(64):
            mv = scalar_member(ctx, (e0 + CLUST_DE[j]) & M)
            obs['checks'] += 1
            if bitserial_m2(mv['om']) != 0: obs['skipped_pass'] += 1
        continue
      obs['opened64'] += 1; wr += U_O64; units += U_O64
      t14 = ((u0 >> 21) ^ (om0 >> 2) ^ 1) & 1
      for half in (0, 1):
        if halted_flag: break
        if half == 0:
          eh, uh, y12h, y0h, x0h, omh = e0, u0, (py12 >> (36 * k)) & M, (py0 >> (36 * k)) & M, (px0 >> (36 * k)) & M, om0
        else:
          eh, uh = e0 | 0x10000, (u0 + 0x800000) & M
          mv1 = scalar_member(ctx, eh)
          y12h, y0h, x0h, omh = mv1['y12'], mv1['y0'], mv1['x0'], mv1['om']
        s17 = (gr_b >> (((omh >> 15) & 3) << 1)) & 3
        if s17 == 0:
          if b_start == 0 or force_gate is not None:
            for q in range(16):
              for tw in (0, 1):
                mv = scalar_member(ctx, eh | QUAD_DE[q] | (tw << 23))
                obs['checks'] += 1
                if bitserial_m2(mv['om']) != 0: obs['skipped_pass'] += 1
          continue
        obs['opened32'] += 1; wr += U_O32; units += U_O32
        obs['members'] += 32
        bo25 = ((uh ^ ctx['cb_xor_cc'] ^ y12h) >> 22) & 8
        bo1 = ((y0h ^ x0h ^ ctx['A']) << 1) & 4
        d0_5 = ((x0h >> 1) ^ ctx['L5']) & 31
        c17 = ((omh >> 17) - d0_5 + ctx['ctx_b5c']) & 3
        qs = ctx['b5_lut'][bo25 | bo1 | c17]
        if not b5_checked:
          b5_checked = True; obs['checks'] += 1
          lut_des = {de for de, _ in qs}
          true_des = {QUAD_DE[q] for q in range(16) if b5_scalar(scalar_member(ctx, eh | QUAD_DE[q])['om'])}
          if lut_des != true_des: obs['mismatches'] += 1
        prim = [(eh | de, (uh + du) & M, s17, t14) for de, du in qs[:6]]
        if len(qs) == 8:
          prim.append((eh | qs[6][0], (uh + qs[6][1]) & M, s17, t14))
          ex_stk.append((eh | qs[7][0], (uh + qs[7][1]) & M, s17, t14))
        elif ex_stk:
          prim.append(ex_stk.pop())
        run_prim_and_twin(prim)
        if len(ex_stk) == 64:
          wr += U_EX_DRAIN; units += U_EX_DRAIN
          drain = ex_stk[-7:]; del ex_stk[-7:]
          run_prim_and_twin(drain)
  while ex_stk and not halted_flag:
    wr += U_EX_DRAIN; units += U_EX_DRAIN
    n = min(7, len(ex_stk))
    drain = ex_stk[-n:]; del ex_stk[-n:]
    run_prim_and_twin(drain)
  mv_chk = scalar_member(ctx, first_pass_e1)
  for qc_val in QCS:
    t_c, wA_c, wB_c = build_messages_ct(ctx, mv_chk, qc_val)
    cvA = compress_r2(IV, wA_c, t_c, LEN_A, FLAGS)
    cvB = compress_r2(IV, wB_c, t_c, LEN_B, FLAGS)
    obs['checks'] += 1
    if any(cvA[idx] != cvB[idx] for idx in (0, 2, 5, 7)): obs['mismatches'] += 1
  if (trial_idx & 7) == 0:
    obs['checks'] += 1
    if not plant_root_check(seed_bytes, (trial_idx >> 3) % 6): obs['mismatches'] += 1
  obs['units'] = units
  msg_a, msg_b = root_pair_for_t0(ow, first_pass_e1)
  return msg_a, msg_b, obs, wr
def selftest():
  rep = {}
  k_t, k_m = 5272901, 1998869
  t_cert = (pow(430, 100000) << (k_t - 1)) <= pow(N_TOTAL, 100000) < (pow(430, 100000) << k_t)
  m_cert = (1 << (k_m - 1)) <= pow(M_PEAK, 100000) < (1 << k_m)
  rep['power_certs'] = bool(t_cert and m_cert and M_PEAK < (1 << 20))
  rep['time_log2'] = k_t / 100000
  rep['memory_log2_bytes'] = k_m / 100000
  gr2_all = [gr2_get(lo) for lo in range(1 << 15)]
  r2_all = [r2_get(lo) for lo in range(1 << 17)]
  rc2 = Counter(r2_all); cnt2 = Counter(); b5_ok = True
  for a in (1, 2, 3):
    for hi in range(1 << 10):
      v = l2_get(a, hi); m2 = v & 0xF
      if (m2 != 0) != b5_scalar(hi << 17): b5_ok = False
      if m2: cnt2[m2] += rc2[a] << 5
  r1_all = [r1_get(lo) for lo in range(1 << 14)]
  rc1 = Counter(r1_all); cnt1 = Counter()
  for a in (1, 2, 3):
    for hi in range(1 << 15):
      m1 = l1_get(a, hi)
      if m1: cnt1[m1] += rc1[a] << 3
  ec = sum(cnt2.values()); n1 = sum(cnt1.values())
  sh = sum(c1 * c2 for m1, c1 in cnt1.items() for m2, c2 in cnt2.items() if m1 & m2)
  s2b1, t2b1, c2b1, _ = _build_dfa(2, EPSS[1], (1, 3))
  qset = {(0, 0)}
  for i in range(32):
    qset = {(_T2[i][u0][xi], t2b1[i][u1][xi]) for u0, u1 in qset for xi in (0, 1)}
  contain_ok = (len(qset) == 34 and all((c2b1[32][u1] & ~_C2[32][u0]) == 0 for u0, u1 in qset))
  M5, T5 = 0x0E009000, 0x08001000
  cur_dfa = {(0, 0)}; y9f_viol = 0
  for i in range(29):
    nxt_dfa = set()
    for st, pb in cur_dfa:
      for b in (0, 1):
        nst = _T1[i][st][b]
        if _C1[i + 1][nst] != _D1[i + 1]:
          if i >= 1 and ((M5 >> (i - 1)) & 1) and (pb ^ b) != ((T5 >> (i - 1)) & 1):
            y9f_viol += 1
          nxt_dfa.add((nst, b))
    cur_dfa = nxt_dfa
  b14_ok = True
  for bi, ja in OUTCOMES_S2:
    sg_r, ep_r, gam = _JA_SGR[ja], _BI_EPSR[bi], _JA_GAM[ja]
    for q in (0, 1):
      for e2 in (0, 1):
        for y14 in (0, 1):
          k1b = q | (((ETA >> 14) & 1) << 1) | (((gam >> 14) & 1) << 2) | (((gam >> 15) & 1) << 3)
          kap = ((sg_r >> 14) & 1) ^ ((ep_r >> 14) & 1)
          kapn = ((sg_r >> 15) & 1) ^ ((ep_r >> 15) & 1) ^ 1
          k2b = e2 | (e2 << 1) | (((sg_r >> 14) & 1) << 2) | (kap << 3) | (kapn << 4)
          if any(TJ1[k1b | ((st & 1) << 4)] & TJ2[k2b | (((st >> 1) & 1) << 5) | (((y14 ^ q) ^ (st & 1)) << 6)] & 3 for st in range(4)):
            if (y14 ^ q ^ e2) != 1: b14_ok = False
  sc_ok = True
  for cfg in range(16384):
    cb2, cc2, cd2, a2, l2, s2, bo8, bo16 = (cfg & 3, (cfg >> 2) & 3, (cfg >> 4) & 3, (cfg >> 6) & 3,
                        (cfg >> 8) & 3, (cfg >> 10) & 3, (cfg >> 12) & 1, (cfg >> 13) & 1)
    cnt_w = 0
    for s in range(4):
      y2 = (((1 + SUPER_DE[s] - 12) & 7) >> 1) & 3
      om2 = ((((((y2 ^ cb2) - cc2 - bo8) & 3) ^ cd2) - a2 - bo16) & 3 ^ l2) + ((1 + SUPER_DE[s]) & 3) - s2
      if (om2 >> 1) & 1: cnt_w += 1
    if cnt_w != 2: sc_ok = False; break
  twin_ok = all(rol(((HI_E[h] | LOW_E[lo] | (hf << 16) | QUAD_DE[q] | (1 << 23)) - Y3) & M, 7)
         == (rol(((HI_E[h] | LOW_E[lo] | (hf << 16) | QUAD_DE[q]) - Y3) & M, 7) ^ 0xC0000000)
         for h in range(16) for lo in range(128) for hf in (0, 1) for q in range(16))
  t29_ok = (sum(T29_31) == 256 and all(
    ((_JA_GAM[ja] >> 29) & 7) == ((_JA_GAM[0] >> 29) & 7)
    and ((_JA_SGR[ja] >> 29) & 7) == ((_JA_SGR[0] >> 29) & 7) and (_JA_SGR[ja] & 1) == (_JA_SGR[0] & 1)
    and ((_BI_EPSR[bi] >> 29) & 7) == ((_BI_EPSR[0] >> 29) & 7) and (_BI_EPSR[bi] & 1) == (_BI_EPSR[0] & 1)
    for bi, ja in OUTCOMES_S2))
  rep['gen3_theorems'] = bool(
    ec == E_COUNT and n1 == N1_NZ and sh == SHARE
    and sum(1 for x in gr2_all if x) == 4304 and sum(1 for x in r2_all if x) == 8608
    and b5_ok and contain_ok and y9f_viol == 0 and b14_ok and sc_ok and twin_ok and t29_ok
  )
  rep['planted_all6'] = all(plant_root_check(b'selftest_g3_%d' % k, k) for k in range(6))
  _, _, o_w, _ = walk(b'drill_w', 0, wr_init=WB + 1)
  _, _, o_wb, w_end = walk(b'drill_wb', 0, wr_init=WB)
  o_c = None
  for s in range(64):
    _, _, o_try, _ = walk(b'drill_c_%d' % s, s, credit_init=0)
    if o_try['passes_alive'] > 0: o_c = o_try; break
  rep['halt_drills'] = (o_w['halted'] == 1 and o_w['members'] == 0
             and o_wb['halted'] == 0 and WB <= w_end <= WB + W_CTX and o_wb['mismatches'] == 0
             and o_c is not None and o_c['halted'] == 3 and o_c['solver_fams'] == 0)
  g_norm = [walk(b'gd3_%d' % s, s, n_clusters=16)[2] for s in range(6)]
  g_open = [walk(b'gd3_%d' % s, s, force_gate=lambda _: 1, n_clusters=16)[2] for s in range(6)]
  g_clos = [walk(b'gd3_%d' % s, s, force_gate=lambda _: 0, n_clusters=16)[2] for s in range(6)]
  o_strad = None
  for s in range(64):
    _, _, os_try, _ = walk(b'strad3_%d' % s, s, n_clusters=16)
    if os_try['strad_skip'] > 0: o_strad = os_try; break
  rep['gate_drills'] = (
    sum(o['passes_b14'] for o in g_norm) == sum(o['passes_b14'] for o in g_open)
    and sum(o['passes_alive'] for o in g_norm) == sum(o['passes_alive'] for o in g_open)
    and sum(o['skipped_pass'] for o in g_norm) == 0
    and sum(o['mismatches'] for o in g_norm) == 0
    and sum(o['opened64'] for o in g_clos) == 0
    and sum(o['skipped_pass'] for o in g_clos) > 0
    and o_strad is not None and o_strad['strad_skip'] == 1
    and o_strad['mismatches'] == 0 and o_strad['skipped_pass'] == 0
  )
  a0, b0, o0, _ = walk(b'\x00' * 32, 0)
  dA = compress_r2(IV, list(struct.unpack('<14I', a0)) + [0, 0], 0, LEN_A, ROOT_FLAGS)
  dB = compress_r2(IV, list(struct.unpack('<14I', b0[:56])) + [0, 0], 0, LEN_B, ROOT_FLAGS)
  rep['smoke_ok'] = (len(a0) == 56 and len(b0) == 58 and a0 != b0
           and all(dA[i] == dB[i] for i in (0, 2, 5, 7))
           and o0['mismatches'] == 0 and o0['skipped_pass'] == 0 and o0['halted'] == 0)
  rep['smoke_obs'] = o0
  rep['ok'] = all(rep[k] for k in ('power_certs', 'gen3_theorems', 'planted_all6', 'halt_drills', 'gate_drills', 'smoke_ok'))
  json.dump(rep, sys.stdout, separators=(',', ':'), sort_keys=True)
  sys.stdout.write('\n')
  return 0 if rep['ok'] else 1
def main():
  if len(sys.argv) > 1:
    if sys.argv[1] != '--selftest':
      raise SystemExit('usage: frontline.py [--selftest]')
    raise SystemExit(selftest())
  req = json.load(sys.stdin)
  if req['schema_version'] != 1 or req['target_profile'] != 'blake3-r2-prefix-v1':
    raise ValueError('unexpected organizer target')
  if req['event'].get('kind') != 'digest-xor-mask' or req['experiment_id'] != 'frontline-search':
    raise ValueError('unexpected organizer event or experiment')
  trials = []
  for tr in req['trials']:
    a, b, obs, _ = walk(bytes.fromhex(tr['seed']), tr['trial'])
    trials.append({'trial': tr['trial'], 'message_a_hex': a.hex(), 'message_b_hex': b.hex(), 'observations': obs})
  json.dump({'schema_version': 1, 'trials': trials}, sys.stdout, separators=(',', ':'), sort_keys=True)
  sys.stdout.write('\n')
if __name__ == '__main__':
  main()
