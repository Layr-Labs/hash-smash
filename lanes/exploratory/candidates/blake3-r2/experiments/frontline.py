"""frontline.py - LeanC3_k1_BEST Gen-4 Nuclear counter search (56 vs 58 B, flags 3, counter t by Step CT).
Executes the audited 256-bit word-RAM outer walk (Lemma STRAD, Lemma SC1024, GR2_17, H1_BATCH,
Lemma B5_QUAD, Lemma PX0_DIRECT, 7-lane packed Y9_PAIR with Lemma MB & borrow-free B_BIT32 Y9_FAST+B14,
R1_14/L1_25/L2_HI, 10-window M_BACK, TJ12_03), fused Gen-4 metered solver (G9/G15/G17/G24/G25/G26/G28 +
HI d=20..31), work register W, credit meter CREDIT, deterministic halts, and exhaustive in-run cross-checks.
Standard library only, no BLAKE3 library, deterministic exact 32-bit/256-bit arithmetic.
 python3 frontline.py              organizer request on stdin, response on stdout
 python3 frontline.py --selftest   full theorem, count, planted-root, halt, gate & power-cert suite
"""
import hashlib
import json
import struct
import sys
from math import isqrt
M = 0xFFFFFFFF
IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
   0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
K_CONST = (IV[2] + IV[6]) & M
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
GCALLS = ((0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15),
     (0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14))
LEN_A, LEN_B = 56, 58
FLAGS, ROOT_FLAGS = 3, 11
X3, X7, X11, X15 = 0x25873856, 0xDA78C7A8, 0x60000040, 0xFFAFF608
W4, W4B, W13 = 0x00000000, 0x00000002, 0x83FE8009
DELTA5 = (W4 - W4B) & M
ETA = 0x7E297112
BETA0, EPS0 = 0x0A3141F0, 0x263951AE
BETA1, EPS1 = 0x3A3141F0, 0x063951AE
TAUS = (0x1E314112, 0x1E314312, 0x1A314112, 0x1A314312, 0x1E314312, 0x1A314312)
EPSS = (EPS0, EPS0, EPS0, EPS0, EPS1, EPS1)
BETAS = (BETA0, BETA0, BETA0, BETA0, BETA1, BETA1)
def ror(v, n):
  n &= 31
  return ((v >> n) | (v << (32 - n))) & M if n else v
def rol(v, n):
  return ror(v, 32 - (n & 31))
def bit(x, i):
  return (x >> i) & 1
def maj(a, b, c):
  return (a & b) | (a & c) | (b & c)
def g_fn(a, b, c, d, x, y):
  a = (a + b + x) & M; d = ror(d ^ a, 16); c = (c + d) & M; b = ror(b ^ c, 12)
  a = (a + b + y) & M; d = ror(d ^ a, 8);  c = (c + d) & M; b = ror(b ^ c, 7)
  return a, b, c, d
Y3, Y7, Y11, Y15 = g_fn(X3, X7, X11, X15, W4, W13)
Y3B, Y7B, Y11B, Y15B = g_fn(X3, X7, X11, X15, W4B, W13)
DY3, DY11 = (Y3B - Y3) & M, (Y11B - Y11) & M
K2A = (K_CONST + W4) & M
K2D = ror(K2A ^ LEN_A, 16)
K2C = (IV[2] + K2D) & M
K2B = ror(IV[6] ^ K2C, 12)
assert (Y7, Y15) == (Y7B, Y15B) and (((K_CONST + W4) & M) ^ LEN_A) == (((K_CONST + W4B) & M) ^ LEN_B)
assert (Y3, DY3, Y11, DY11) == (0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F)
assert DELTA5 == (-2) & M
A16 = rol(ETA, 16)
CLASS_MASK, CLASS_VALUE, FREE_MASK = A16, 0x30127808, (~A16) & M
Y_BASE = (CLASS_VALUE - Y3) & M
assert (CLASS_MASK, FREE_MASK, Y_BASE) == (0x71127E29, 0x8EED81D6, 0x3888BF15)
BC0, QC0 = rol(BETA0, 12), 0x140600A2
BC1, QC1 = rol(BETA1, 12), 0x14060222
BCS = (BC0, BC0, BC0, BC0, BC1, BC1)
QCS = (QC0, QC0, QC0, QC0, QC1, QC1)
assert (BC0, BC1) == (0x141F00A3, 0x141F03A3)
assert ((BC0 - 2 * QC0) & M) == DY11 and ((BC1 - 2 * QC1) & M) == DY11
assert ((QC0 ^ QC1) & (BC0 & BC1)) == 0x00000080
SIGS = tuple(t ^ ror(t, 1) for t in TAUS)
THETAS = tuple(rol(s, 12) for s in SIGS)
GAMMAS = tuple(ETA ^ th for th in THETAS)
MUS = tuple(ror(ETA ^ ep, 8) for ep in EPSS)
GAM3S = tuple(THETAS[i] ^ MUS[i] ^ TAUS[i] for i in range(6))
HI_BITS = (25, 26, 27, 31)
SUPER_BITS = (1, 2, 4)
MID_BITS = (6, 7, 8, 15)
QUAD_BITS = (18, 19, 21, 22)
assert sum(1 << b for b in HI_BITS + SUPER_BITS + MID_BITS + QUAD_BITS + (16, 23)) == FREE_MASK
def _expand(bits):
  return tuple(sum(((k >> i) & 1) << b for i, b in enumerate(bits)) for k in range(1 << len(bits)))
E_HI = _expand(HI_BITS)
E_SUPER = _expand(SUPER_BITS)
E_MID = _expand(MID_BITS)
E_QUAD = _expand(QUAD_BITS)
U_LO8 = tuple(rol((Y_BASE + E_HI[h]) & M, 7) & 0xFF for h in range(16))
B5_LIVE_SET = (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 29, 30, 31)
B5_LIVE = tuple(1 if i in B5_LIVE_SET else 0 for i in range(32))
U_CTX_SETUP, U_SLICE_HDR, U_REP_B7, U_REP_B4 = 1353, 31, 54, 45
U_CTX_FIXED = U_CTX_SETUP + 16 * U_SLICE_HDR + 64 * U_REP_B7 + 16 * U_REP_B4
assert U_CTX_FIXED == 6025
U_O64, U_H1_BATCH, U_O32_POP8, U_O32_POP6 = 21, 68, 52, 48
U_P6_DRAIN, U_EX_DRAIN, U_Y9_PAIR, U_Y9_HIT = 50, 24, 130, 24
U_M1_CHECK, U_MB_M29, U_MB_WIN, U_MB_TJ03 = 26, 38, 26, 20
U_PASS_SPILL_SETUP, U_SLV_FAM, U_SLV_D7, U_SLV_G9 = 125, 15, 17, 24
U_SLV_D9_BRANCH, U_SLV_D11, U_SLV_D12, U_SLV_D15 = 11, 11, 13, 13
U_SLV_G15, U_SLV_G17, U_SLV_D18, U_SLV_HI_ENTER = 26, 33, 16, 11
U_SLV_G24, U_SLV_G25, U_SLV_G26, U_SLV_G28 = 27, 17, 17, 17
U_SLV_HI_DET, U_SLV_HI_BR_PUSH, U_SLV_HI_POP = 20, 37, 11
U_SLV_LEAF, U_SLV_ROOT = 54, 113
R_S6 = 13824425984
E_COUNT = 123404288
SHARE = 7240547775283200
FACTOR = (97 * R_S6) // 100
STRAD_NUM, STRAD_DEN = 32603, 32768  # H1'(iii): Pr(strad) <= 33/512 (+12.2 SE), share <= 5/4
T_NUM, T_DEN = (1 << 19) - 1, 1 << 19
_NUM_CTX = (1 << 17) * FACTOR * STRAD_NUM * T_NUM
_DEN_CTX = (1 << 96) * STRAD_DEN * T_DEN
RUN_CONTEXTS = (49594 * _DEN_CTX + 100000 * _NUM_CTX - 1) // (100000 * _NUM_CTX)
RUN_STEPS = RUN_CONTEXTS << 17
S_HOEFF = isqrt(10 * RUN_CONTEXTS - 1) + 1
W_CTX_CAP = 7000000
CM_MAX = 19500000
L_C = 16384 * CM_MAX
WVAR_NUM, WVAR_DEN = 4922, 10000   # PREREG_38_LEANC3_V2 +12 SE H4' bound
SLV_NUM, SLV_DEN = 669, 10000
M_WVAR = (RUN_STEPS * WVAR_NUM + WVAR_DEN - 1) // WVAR_DEN
WB = M_WVAR + W_CTX_CAP * S_HOEFF
M_C = (RUN_STEPS * SLV_NUM + SLV_DEN - 1) // SLV_DEN
T_BERN = isqrt(40 * L_C * M_C - 1) + 1 + 14 * L_C
CREDIT = M_C + T_BERN + CM_MAX
FIXED_TOTAL = (RUN_CONTEXTS + 1) * U_CTX_FIXED
S_PREP = 1 << 44
S_ONCE = 1 << 30
S_OUT = 430 << 38
N_TOTAL = FIXED_TOTAL + WB + W_CTX_CAP + CREDIT + S_PREP + S_ONCE + S_OUT
M_PEAK = 1040384
K_T, K_M = 5188143, 1998869
assert RUN_CONTEXTS == 22468452028846 and N_TOTAL == 1783745458115880830
LANE_SHIFTS = (0, 36, 72, 108, 144, 180, 216)
M32_7 = sum(M << s for s in LANE_SHIFTS)
def bcast7(x):
  x &= M
  return sum(x << s for s in LANE_SHIFTS)
def _rot_masks(r):
  lo = (1 << (32 - r)) - 1
  hi = M ^ lo
  return sum(lo << s for s in LANE_SHIFTS), sum(hi << s for s in LANE_SHIFTS)
_RM = {r: _rot_masks(r) for r in (7, 8, 12, 16, 24)}
def pror7(x, r):
  lo, hi = _RM[r]
  return ((x >> r) & lo) | ((x << (32 - r)) & hi)
B_M5 = bcast7(0x0E009000)
B_M14 = bcast7(1 << 14)
B_BIT32 = sum((1 << 32) << s for s in LANE_SHIFTS)
B_T5_0 = bcast7(0x08001000)
B_T5_1 = bcast7(0x08005000)
B_2P34 = sum((1 << 34) << s for s in LANE_SHIFTS)
TRIAL_SLICES = 2
def compress_2r(msg_words, t_lo, blen, flags):
  v = [IV[0], IV[1], IV[2], IV[3], IV[4], IV[5], IV[6], IV[7],
    IV[0], IV[1], IV[2], IV[3], t_lo & M, 0, blen & M, flags & M]
  m = list(msg_words)
  for rnd in range(2):
    for i, (a, b, c, d) in enumerate(GCALLS):
      v[a], v[b], v[c], v[d] = g_fn(v[a], v[b], v[c], v[d], m[2 * i], m[2 * i + 1])
    if rnd == 0: m = [m[p] for p in PERM]
  return [(v[i] ^ v[i + 8]) & M for i in range(8)]
def step_t2(mask, oi, o2i, si, ei):
  if not mask: return 0
  nm = 0
  for st in range(4):
    if not (mask & (1 << st)): continue
    c0, c1 = st & 1, st >> 1
    if (oi ^ o2i ^ si ^ c0 ^ c1) != ei: continue
    for f in (0, 1):
      nm |= 1 << (((oi + f + c0) >> 1) | (((o2i + (f ^ si) + c1) >> 1) << 1))
  return nm
def step_t1(mask, xi, ei, ti):
  if not mask: return 0
  nm = 0
  for st in range(4):
    if not (mask & (1 << st)): continue
    c0, c1 = st & 1, st >> 1
    if (ei ^ c0 ^ c1) != ti: continue
    for h in (0, 1):
      nm |= 1 << (((xi + h + c0) >> 1) | (((xi + (h ^ ei) + c1) >> 1) << 1))
  return nm
def tj12_step_bit(d, st, Qd, yd, Ek, Epk, kap_k, kap_k1, oi):
  k = (d + 20) & 31
  u, a = st >> 1, st & 1
  etad = bit(ETA, d); gamd = bit(GAMMAS[oi], d)
  gamd1 = bit(GAMMAS[oi], d + 1) if d < 31 else 0
  sigk = bit(SIGS[oi], k)
  res = []
  for hd in (0, 1):
    gd = Qd ^ hd ^ u
    u1 = maj(Qd, hd, u)
    up1 = maj(Qd, hd ^ etad, u ^ gamd)
    if d < 31 and up1 != (u1 ^ gamd1): continue
    fk = yd ^ gd
    e2k = Ek ^ fk ^ a
    a1 = maj(Ek, fk, a)
    ap1 = maj(Epk, fk ^ sigk, a ^ kap_k)
    if k < 31 and ap1 != (a1 ^ kap_k1): continue
    nst = ((0 if d == 31 else u1) << 1) | (0 if k == 31 else a1)
    res.append((hd, e2k, nst))
  return res
def enum_paths(d0, L, qv, yv, ev, ck0, oi, st0):
  k0 = (d0 + 20) & 31
  c = ck0; Epk = [0] * L; kap = [0] * (L + 1)
  for j in range(L):
    kj = (k0 + j) & 31; ej = (ev >> j) & 1; s = ej + bit(DY3, kj) + c
    Epk[j] = s & 1
    kap[j] = bit(SIGS[oi], kj) ^ bit(EPSS[oi], kj) ^ ej ^ Epk[j]
    c = s >> 1
  k_last = (k0 + L - 1) & 31; k_after = (k0 + L) & 31
  kap[L] = (bit(SIGS[oi], k_after) ^ bit(EPSS[oi], k_after) ^ bit(DY3, k_after) ^ c) if k_last < 31 else 0
  cur = [(st0, 0, 0)]
  for j in range(L):
    nxt = []
    qd = (qv >> j) & 1; yd = (yv >> j) & 1; ej = (ev >> j) & 1
    epj = Epk[j]; kj0 = kap[j]; kj1 = kap[j + 1]
    for st, hb, eb in cur:
      for oh, oe, onst in tj12_step_bit(d0 + j, st, qd, yd, ej, epj, kj0, kj1, oi):
        nxt.append((onst, hb | (oh << j), eb | (oe << j)))
    cur = nxt
    if not cur: break
  return cur
def build_mat_entry(d0, L, qv, yv, ev, ck0, oi):
  k0 = (d0 + 20) & 31
  c = ck0; Epk = [0] * L; kap = [0] * (L + 1)
  for j in range(L):
    kj = (k0 + j) & 31; ej = (ev >> j) & 1; s = ej + bit(DY3, kj) + c
    Epk[j] = s & 1
    kap[j] = bit(SIGS[oi], kj) ^ bit(EPSS[oi], kj) ^ ej ^ Epk[j]
    c = s >> 1
  k_last = (k0 + L - 1) & 31; k_after = (k0 + L) & 31
  kap[L] = (bit(SIGS[oi], k_after) ^ bit(EPSS[oi], k_after) ^ bit(DY3, k_after) ^ c) if k_last < 31 else 0
  mat = 0
  for r in range(4):
    reach = 1 << r
    for j in range(L):
      nr = 0
      qd = (qv >> j) & 1; yd = (yv >> j) & 1; ej = (ev >> j) & 1
      for st in range(4):
        if reach & (1 << st):
          for _, _, onst in tj12_step_bit(d0 + j, st, qd, yd, ej, Epk[j], kap[j], kap[j + 1], oi):
            nr |= 1 << onst
      reach = nr
      if not reach: break
    for col in range(4):
      if reach & (1 << col): mat |= 1 << (4 * col + r)
  return mat
def mat_back(mat, ok_out):
  res = 0
  if ok_out & 1: res |= mat & 0xF
  if ok_out & 2: res |= (mat >> 4) & 0xF
  if ok_out & 4: res |= (mat >> 8) & 0xF
  if ok_out & 8: res |= (mat >> 12) & 0xF
  return res
class Tables:
  """Lazy-cached exact tables matching the static 953,600 B Phase-1 word-RAM layout."""
  def __init__(self):
    st_map = {(0, 1, 1, 1, 1): 0}
    trans = []
    for i in range(17):
      dyi = bit(DY3, i); ei = bit(EPS0, i)
      sis = (bit(SIGS[0], i), bit(SIGS[1], i), bit(SIGS[2], i), bit(SIGS[3], i))
      nxt = {}; tr = {}
      for st, sid in st_map.items():
        co, s0, s1, s2, s3 = st
        for oi in (0, 1):
          sm = oi + dyi + co; o2i = sm & 1; nco = sm >> 1
          ns = (nco, step_t2(s0, oi, o2i, sis[0], ei), step_t2(s1, oi, o2i, sis[1], ei),
             step_t2(s2, oi, o2i, sis[2], ei), step_t2(s3, oi, o2i, sis[3], ei))
          if ns[1] | ns[2] | ns[3] | ns[4]:
            if ns not in nxt: nxt[ns] = len(nxt)
            tr[(sid, oi)] = nxt[ns]
          else: tr[(sid, oi)] = -1
      trans.append(tr); st_map = nxt
    live17 = {}
    for st, sid in st_map.items():
      cur_s = {st}
      for i in range(17, 32):
        dyi = bit(DY3, i); ei = bit(EPS0, i)
        sis = (bit(SIGS[0], i), bit(SIGS[1], i), bit(SIGS[2], i), bit(SIGS[3], i))
        nxt_s = set()
        for c_co, c0, c1, c2, c3 in cur_s:
          for oi in (0, 1):
            sm = oi + dyi + c_co; o2i = sm & 1; nco = sm >> 1
            ns = (nco, step_t2(c0, oi, o2i, sis[0], ei), step_t2(c1, oi, o2i, sis[1], ei),
               step_t2(c2, oi, o2i, sis[2], ei), step_t2(c3, oi, o2i, sis[3], ei))
            if ns[1] | ns[2] | ns[3] | ns[4]: nxt_s.add(ns)
        cur_s = nxt_s
        if not cur_s: break
      if cur_s: live17[st] = sid
    assert len(live17) == 3 and all(k[0] == 1 for k in live17)
    self.st17_init = [None] * 4
    id_map = {}
    for st, sid in live17.items():
      code = 1 if st[1:] == (0, 6, 0, 6) else (2 if st[1:] == (6, 0, 6, 0) else 3)
      self.st17_init[code] = st[1:]
      id_map[sid] = code
    cur = {0: 0}
    for i in range(15):
      tr = trans[i]; nxt = {}
      for pref, sid in cur.items():
        for oi in (0, 1):
          ns = tr[(sid, oi)]
          if ns >= 0: nxt[pref | (oi << i)] = ns
      cur = nxt
    gr2 = [0] * 32768
    tr15, tr16 = trans[15], trans[16]
    for lo15, sid in cur.items():
      p = 0
      for b15 in (0, 1):
        s16 = tr15[(sid, b15)]
        if s16 < 0: continue
        for b16 in (0, 1):
          s17 = tr16[(s16, b16)]
          if s17 >= 0:
            if s17 in id_map: p |= id_map[s17] << (2 * (b15 | (b16 << 1)))
      gr2[lo15] = p
    self.GR2_17 = gr2
    r1_cur = {0: (1, 1, 1, 1)}
    for i in range(14):
      ei = bit(ETA, i); tis = tuple(bit(THETAS[j], i) for j in range(4)); nxt = {}
      for pref, st in r1_cur.items():
        for yi in (0, 1):
          if i == 13 and (((pref >> 12) ^ yi) & 1) == 0: continue
          ns = (step_t1(st[0], yi, ei, tis[0]), step_t1(st[1], yi, ei, tis[1]),
                step_t1(st[2], yi, ei, tis[2]), step_t1(st[3], yi, ei, tis[3]))
          if ns[0] | ns[1] | ns[2] | ns[3]: nxt[pref | (yi << i)] = ns
      r1_cur = nxt
    st14_map = {}; self.r1_init = [None]; r1 = [0] * 16384
    for lo14, st in sorted(r1_cur.items()):
      sid = st14_map.get(st)
      if sid is None: sid = len(self.r1_init); st14_map[st] = sid; self.r1_init.append(st)
      r1[lo14] = sid
    assert len(st14_map) == 3
    self.R1_14 = r1
    self._l1 = {}; self._l2 = {}; self._m29 = {}; self._mwin = {}
    self._tj03 = {}; self._tj3x4 = {}; self._tj15 = {}; self._tj2 = {}
    self._tj1_11 = {}; self._tj12 = {}; self._tjhi = {}
  def l1_25(self, st14, yhi):
    key = (st14, yhi)
    v = self._l1.get(key)
    if v is not None: return v
    st = list(self.r1_init[st14])
    for k in range(12):
      xi = (yhi >> k) & 1; ei = bit(ETA, 14 + k)
      for j in range(4):
        st[j] = step_t1(st[j], xi, ei, bit(THETAS[j], 14 + k))
    b25 = (yhi >> 11) & 1
    for k, xi in enumerate((b25, b25, b25 ^ 1, 0, 0, 0)):
      ei = bit(ETA, 26 + k)
      for j in range(4):
        st[j] = step_t1(st[j], xi, ei, bit(THETAS[j], 26 + k))
    v = sum((1 << j) for j in range(4) if st[j])
    self._l1[key] = v
    return v
  def l2_hi(self, s17, v10):
    key = (s17, v10)
    v = self._l2.get(key)
    if v is not None: return v
    if not B5_LIVE[v10 & 31]:
      self._l2[key] = 0
      return 0
    co = 1; st = list(self.st17_init[s17])
    for k in range(3):
      oi = (v10 >> k) & 1; s = oi + bit(DY3, 17 + k) + co; o2i = s & 1; co = s >> 1
      ei = bit(EPS0, 17 + k)
      for j in range(4):
        st[j] = step_t2(st[j], oi, o2i, bit(SIGS[j], 17 + k), ei)
    m0 = [x & 0x5 for x in st]; m1 = [x & 0xA for x in st]
    for k in range(3, 15):
      oi = ((v10 >> k) & 1) if k < 10 else 0
      s = oi + bit(DY3, 17 + k) + co; o2i = s & 1; co = s >> 1
      ei = bit(EPS0, 17 + k)
      for j in range(4):
        m0[j] = step_t2(m0[j], oi, o2i, bit(SIGS[j], 17 + k), ei)
        m1[j] = step_t2(m1[j], oi, o2i, bit(SIGS[j], 17 + k), ei)
    m2 = 0; a20 = 0
    for j in range(4):
      if m0[j]: m2 |= 1 << j
      if m1[j]: m2 |= 1 << j; a20 = 1
    v = m2 | (a20 << 4)
    self._l2[key] = v
    return v
  def m29(self, k29):
    v = self._m29.get(k29)
    if v is None:
      a20 = k29 >> 10
      mat = build_mat_entry(29, 3, (k29 >> 7) & 7, (k29 >> 4) & 7, (k29 >> 1) & 7, k29 & 1, 0)
      v = (mat >> (4 * a20)) & 0xF
      self._m29[k29] = v
    return v
  def mwin(self, tag, d0, L, key, oi):
    ckey = (tag, key)
    v = self._mwin.get(ckey)
    if v is None:
      if L == 3 and d0 == 12: v = build_mat_entry(12, 3, (key >> 6) & 7, (key >> 3) & 7, key & 7, 0, oi)
      elif L == 3: v = build_mat_entry(d0, 3, (key >> 7) & 7, (key >> 4) & 7, (key >> 1) & 7, key & 1, oi)
      else: v = build_mat_entry(d0, 2, (key >> 5) & 3, (key >> 3) & 3, (key >> 1) & 3, key & 1, oi)
      self._mwin[ckey] = v
    return v
  def tj03(self, k00):
    v = self._tj03.get(k00)
    if v is None:
      ps = enum_paths(0, 4, (k00 >> 9) & 15, (k00 >> 5) & 15, (k00 >> 1) & 15, k00 & 1, 0, k00 >> 13)
      st4_mask = 0; ch = []
      for nst, hb, eb in ps:
        st4_mask |= 1 << nst
        ch.append((hb, eb, nst))
      v = (st4_mask, tuple(ch))
      self._tj03[k00] = v
    return v
  def tj3x4(self, fam, k04, st4):
    key = (fam, k04, st4)
    v = self._tj3x4.get(key)
    if v is None:
      ps = enum_paths(4, 3, (k04 >> 7) & 7, (k04 >> 4) & 7, (k04 >> 1) & 7, k04 & 1, 2 if fam else 0, st4)
      v = ps[0] if ps else None
      self._tj3x4[key] = v
    return v
  def tj15(self, k15, st15):
    key = (k15, st15)
    v = self._tj15.get(key)
    if v is None:
      ps = enum_paths(15, 3, (k15 >> 7) & 7, (k15 >> 4) & 7, (k15 >> 1) & 7, k15 & 1, 0, st15)
      v = ps[0] if ps else None
      self._tj15[key] = v
    return v
  def tj2(self, d0, oi, key, st):
    ckey = (d0, oi, key, st)
    v = self._tj2.get(ckey)
    if v is None:
      v = tuple(enum_paths(d0, 2, (key >> 5) & 3, (key >> 3) & 3, (key >> 1) & 3, key & 1, oi, st))
      self._tj2[ckey] = v
    return v
  def tj1_11(self, k11, st11):
    ckey = (k11, st11)
    v = self._tj1_11.get(ckey)
    if v is None:
      v = tuple(enum_paths(11, 1, (k11 >> 3) & 1, (k11 >> 2) & 1, (k11 >> 1) & 1, k11 & 1, 0, st11))
      self._tj1_11[ckey] = v
    return v
  def tj12(self, k12, u12):
    ckey = (k12, u12)
    v = self._tj12.get(ckey)
    if v is None:
      v = tuple(enum_paths(12, 3, (k12 >> 6) & 7, (k12 >> 3) & 7, k12 & 7, 0, 0, u12 << 1))
      self._tj12[ckey] = v
    return v
  def tjhi(self, oi, d, key, st8):
    ckey = (oi, d, key, st8)
    v = self._tjhi.get(ckey)
    if v is None:
      k = d - 12; j = d - 20
      Qd = (key >> 5) & 1; yd = (key >> 4) & 1; Ek = (key >> 3) & 1
      ck = (key >> 2) & 1; gj = (key >> 1) & 1; h_dm12 = key & 1
      s = Ek + bit(DY3, k) + ck; Epk = s & 1; nc = s >> 1
      kap_k = bit(SIGS[oi], k) ^ bit(EPSS[oi], k) ^ Ek ^ Epk
      kap_k1 = bit(SIGS[oi], k + 1) ^ bit(EPSS[oi], k + 1) ^ bit(DY3, k + 1) ^ nc
      st4, w = st8 >> 1, st8 & 1
      out = []
      for oh, oe, onst in tj12_step_bit(d, st4, Qd, yd, Ek, Epk, kap_k, kap_k1, oi):
        h2j = h_dm12 ^ oe
        w1 = maj(gj, h2j, w)
        wp1 = maj(gj ^ bit(THETAS[oi], j), h2j ^ bit(MUS[oi], j), w ^ bit(GAM3S[oi], j))
        if wp1 != (w1 ^ bit(GAM3S[oi], j + 1)): continue
        out.append((oh, oe, (onst << 1) | w1))
      v = tuple(out)
      self._tjhi[ckey] = v
    return v
_TAB = None
def get_tables():
  global _TAB
  if _TAB is None: _TAB = Tables()
  return _TAB
def outer_words_from_seed(seed_bytes):
  raw = hashlib.shake_256(seed_bytes).digest(28)
  return struct.unpack('<7I', raw)
def build_ctx(ow, fl=FLAGS):
  C0_d1, D2_a1, D2_b1, S11, S4, X9, w6 = ow
  X2 = (D2_a1 + D2_b1 + W13) & M
  X8 = rol(X7, 7) ^ D2_b1
  C0_c1 = (X8 + C0_d1) & M
  K3_a1 = (IV[3] + IV[7] + w6) & M
  K3_d1 = ror(K3_a1 ^ fl, 16)
  K3_c1 = (IV[3] + K3_d1) & M
  S15 = (S11 - K3_c1) & M
  S3 = rol(S15, 8) ^ K3_d1
  K3_b1 = ror(IV[7] ^ K3_c1, 12)
  D3_a1 = (S3 + S4) & M
  S7 = ror(K3_b1 ^ S11, 7)
  D3_b1 = (X3 - D3_a1) & M
  D2_c1 = rol(D2_b1, 12) ^ S7
  D3_c1 = rol(D3_b1, 12) ^ S4
  X4 = ror(D3_b1 ^ X9, 7)
  X13 = (X8 - D2_c1) & M
  X14 = (X9 - D3_c1) & M
  C0_b1 = ror(X4 ^ C0_c1, 12)
  D2_d1 = rol(X13, 8) ^ X2
  D3_d1 = rol(X14, 8) ^ X3
  S13 = rol(D2_d1, 16) ^ D2_a1
  S9 = (D3_c1 - D3_d1) & M
  K1_c1 = (S9 - S13) & M
  K1_d1 = (K1_c1 - IV[1]) & M
  K1_a1 = rol(K1_d1, 16)
  w2 = (K1_a1 - IV[1] - IV[5]) & M
  S14 = rol(D3_d1, 16) ^ D3_a1
  K1_b1 = ror(IV[5] ^ K1_c1, 12)
  S10 = (K2C + S14) & M
  S5 = ror(K1_b1 ^ S9, 7)
  S1 = rol(S13, 8) ^ K1_d1
  w3 = (S1 - K1_a1 - K1_b1) & M
  S8 = (D2_c1 - D2_d1) & M
  K0_b1 = rol(S4, 7) ^ S8
  S2 = rol(S14, 8) ^ K2D
  S6 = ror(K2B ^ S10, 7)
  K0_c1 = rol(K0_b1, 12) ^ IV[4]
  S12 = (S8 - K0_c1) & M
  K0_d1 = (K0_c1 - IV[0]) & M
  S0 = rol(S12, 8) ^ K0_d1
  w7 = (S3 - K3_a1 - K3_b1) & M
  w12 = (D2_a1 - S2 - S7) & M
  w5 = (S2 - K2A - K2B) & M
  Kp = (-(C0_b1 + w6 + X4 + w2)) & M
  x4w2 = (X4 + w2) & M
  rC0d1 = rol(C0_d1, 16)
  K5 = (X11 - S11) & M
  nS1S6 = (-(S1 + S6)) & M
  S15p = S15 ^ ror(X15, 8)
  nS0S5 = (-(S0 + S5)) & M
  RX15 = rol(X15, 8)
  target_u8 = (((((~Kp >> 8) ^ (C0_d1 >> 8)) + C0_c1) & 0xFF) ^ (C0_b1 & 0xFF))
  h_strad = -1
  if target_u8 & 0x80:
    vv = (target_u8 & 0x3F) - 0x1C
    if 0 <= vv < 8: h_strad = vv | (((target_u8 >> 6) & 1) << 3)
  u8_base = (rol(Y_BASE, 7) >> 8) & 0xFF
  sc4 = []
  for bo8 in (0, 1):
    for c16 in (0, 1):
      live = []
      for s_i in range(8):
        e_s = CLASS_VALUE | E_SUPER[s_i]
        u_b = (u8_base + (E_SUPER[s_i] >> 1)) & 0xFF
        y12_1 = ((u_b ^ ((C0_b1 >> 8) & 0xFF)) - ((C0_c1 >> 8) & 0xFF) - bo8) & 0xFF
        y0_2 = y12_1 ^ ((C0_d1 >> 16) & 0xFF)
        x0_2 = (y0_2 + ((Kp >> 16) & 0xFF) + c16) & 0xFF
        om4 = ((x0_2 ^ (S15p & 0xFF)) + e_s + nS0S5) & 0xF
        if om4 in (9, 10, 13, 14): live.append(s_i)
      assert len(live) == 2
      sc4.append(tuple(live))
  b1_7, c1_7, d1_7 = (C0_b1 >> 25) & 0x7F, (C0_c1 >> 25) & 0x7F, (C0_d1 >> 1) & 0x7F
  kp_5, s15_5, ns_5, e17_b = (Kp >> 1) & 31, (S15p >> 17) & 31, (nS0S5 >> 17) & 31, (CLASS_VALUE >> 17) & 31
  y0p = [[0] * 16, [0] * 16]; y0t = [[0] * 16, [0] * 16]
  b5_q = []; b5_pxp = []; b5_pxt = []; b5_b7 = []
  for bo25 in (0, 1):
    for q in range(16):
      u_p7 = (0x22 + (q & 3) + ((q >> 2) << 3)) & 0x7F
      y0p[bo25][q] = ((((u_p7 ^ b1_7) - c1_7 - bo25) & 0x7F) ^ d1_7) << 1
      y0t[bo25][q] = (((((u_p7 ^ 0x60) ^ b1_7) - c1_7 - bo25) & 0x7F) ^ d1_7) << 1
    for c1 in (0, 1):
      for c17s in (0, 1, 2):
        qs = []
        for q in range(16):
          om_5 = (((((y0p[bo25][q] >> 1) & 31) + kp_5 + c1) & 31) ^ s15_5) + ((e17_b + ((q & 3) << 1) + (((q >> 2) & 1) << 4)) & 31) + ns_5 + c17s
          if B5_LIVE[om_5 & 31]: qs.append(q)
        assert len(qs) in (6, 8)
        b5_q.append(tuple(qs))
        b5_pxp.append(sum(y0p[bo25][q] << LANE_SHIFTS[i] for i, q in enumerate(qs[:7])))
        b5_pxt.append(sum(y0t[bo25][q] << LANE_SHIFTS[i] for i, q in enumerate(qs[:7])))
        b5_b7.append((y0p[bo25][qs[7]], y0t[bo25][qs[7]]) if len(qs) == 8 else (0, 0))
  p_ctx = {
    'B_x4w2': bcast7(x4w2), 'RX15': bcast7(RX15), 'rC0d1': bcast7(rC0d1),
    'B_K34': bcast7(K5) + B_2P34, 'S12': bcast7(S12), 'nS1S6': bcast7(nS1S6),
    'S10': bcast7(S10), 'S5': bcast7(S5), 'PX15': bcast7(X15),
    'w3': bcast7(w3), 'X13': bcast7(X13), 'X9': bcast7(X9),
  }
  return {
    'ow': ow, 'fl': fl, 'C0_d1': C0_d1, 'D2_a1': D2_a1, 'D2_b1': D2_b1, 'S11': S11, 'S4': S4, 'X9': X9, 'w6': w6,
    'X2': X2, 'X8': X8, 'C0_c1': C0_c1, 'S15': S15, 'S3': S3, 'D3_a1': D3_a1, 'S7': S7, 'D3_b1': D3_b1,
    'D2_c1': D2_c1, 'D3_c1': D3_c1, 'X4': X4, 'X13': X13, 'X14': X14, 'C0_b1': C0_b1,
    'D2_d1': D2_d1, 'D3_d1': D3_d1, 'S13': S13, 'S9': S9, 'K1_c1': K1_c1, 'K1_d1': K1_d1, 'K1_a1': K1_a1,
    'w2': w2, 'S14': S14, 'K1_b1': K1_b1, 'S10': S10, 'S5': S5, 'S1': S1, 'w3': w3, 'S8': S8,
    'K0_b1': K0_b1, 'S2': S2, 'S6': S6, 'K0_c1': K0_c1, 'S12': S12, 'K0_d1': K0_d1, 'S0': S0,
    'w7': w7, 'w12': w12, 'w5': w5, 'Kp': Kp, 'x4w2': x4w2, 'rC0d1': rC0d1, 'K5': K5,
    'nS1S6': nS1S6, 'S15p': S15p, 'nS0S5': nS0S5, 'RX15': RX15,
    'h_strad': h_strad, 'sc4': sc4, 'y0p': y0p, 'y0t': y0t,
    'b5_q': b5_q, 'b5_pxp': b5_pxp, 'b5_pxt': b5_pxt, 'b5_b7': b5_b7, 'p': p_ctx,
  }
def eval_scalar_full(c, e1):
  y = (e1 - Y3) & M
  u = rol(y, 7)
  Y8 = u ^ c['C0_b1']
  Y12 = (Y8 - c['C0_c1']) & M
  Y0 = rol(Y12, 8) ^ c['C0_d1']
  C0_a1 = (Y0 - c['C0_b1'] - c['w6']) & M
  X0 = (C0_a1 - c['X4'] - c['w2']) & M
  D0_d1 = c['RX15'] ^ X0
  D0_c1 = (c['S10'] + D0_d1) & M
  D0_b1 = ror(c['S5'] ^ D0_c1, 12)
  X10 = (D0_c1 + X15) & M
  X5 = ror(D0_b1 ^ X10, 7)
  X12 = c['rC0d1'] ^ C0_a1
  D1_c1 = (X11 - X12) & M
  D1_d1 = (D1_c1 - c['S11']) & M
  X1 = rol(X12, 8) ^ D1_d1
  D1_b1 = ror(c['S6'] ^ D1_c1, 12)
  C1_a1 = (X1 + X5 + c['w3']) & M
  X6 = ror(D1_b1 ^ X11, 7)
  C1_d1 = ror(c['X13'] ^ C1_a1, 16)
  D1_a1 = rol(D1_d1, 16) ^ c['S12']
  C1_c1 = (c['X9'] + C1_d1) & M
  C2_a1 = (c['X2'] + X6 + c['w7']) & M
  w10 = (D1_a1 + c['nS1S6']) & M
  C1_b1 = ror(X5 ^ C1_c1, 12)
  C2_d1 = ror(c['X14'] ^ C2_a1, 16)
  Y1 = (C1_a1 + C1_b1 + w10) & M
  C2_c1 = (X10 + C2_d1) & M
  Y13 = ror(C1_d1 ^ Y1, 8)
  C2_b1 = ror(X6 ^ C2_c1, 12)
  Y9 = (C1_c1 + Y13) & M
  D0_a1 = rol(D0_d1, 16) ^ c['S15']
  w8 = (D0_a1 + c['nS0S5']) & M
  om = (w8 + e1) & M
  w9 = (X0 - D0_a1 - D0_b1) & M
  w11 = (X1 - D1_a1 - D1_b1) & M
  return {
    'e1': e1, 'y': y, 'u': u, 'x0': X0, 'y12': Y12, 'y9': Y9, 'om': om,
    'C2_a1': C2_a1, 'C2_b1': C2_b1, 'C2_c1': C2_c1, 'C2_d1': C2_d1,
    'Y1': Y1, 'A': (Y1 + c['w12']) & M, 'w8': w8, 'w9': w9, 'w10': w10, 'w11': w11,
  }
def build_pair_step_ct(c, pd, c1):
  E1_a1 = rol((c1 - Y11) & M, 16) ^ pd['y12']
  Y6 = (E1_a1 - pd['Y1'] - c['w12']) & M
  Y10 = rol(Y6, 7) ^ pd['C2_b1']
  Y14 = (Y10 - pd['C2_c1']) & M
  Y2 = rol(Y14, 8) ^ pd['C2_d1']
  w0 = (Y2 - pd['C2_a1'] - pd['C2_b1']) & M
  K0_a1 = (IV[0] + IV[4] + w0) & M
  t = rol(c['K0_d1'], 16) ^ K0_a1
  w1 = (c['S0'] - K0_a1 - c['K0_b1']) & M
  wa = [w0, w1, c['w2'], c['w3'], W4, c['w5'], c['w6'], c['w7'],
     pd['w8'], pd['w9'], pd['w10'], pd['w11'], c['w12'], W13, 0, 0]
  wb = list(wa)
  wb[4] = W4B
  wb[5] = (wa[5] + DELTA5) & M
  pa = struct.pack('<16I', *wa)
  pb = struct.pack('<16I', *wb)
  assert not any(pa[LEN_A:]) and not any(pb[LEN_B:])
  return pa[:LEN_A], pb[:LEN_B], wa, wb, t
def c1_for_root_t0(c, pd):
  w0 = (rol(c['K0_d1'], 16) - IV[0] - IV[4]) & M
  y14 = ror(((w0 + pd['C2_a1'] + pd['C2_b1']) & M) ^ pd['C2_d1'], 8)
  y6 = ror(((y14 + pd['C2_c1']) & M) ^ pd['C2_b1'], 7)
  return (Y11 + ror(((y6 + pd['A']) & M) ^ pd['y12'], 16)) & M
def is_joint_root_exact(Q, y, om, h, oi):
  g = (Q + h) & M
  if (g ^ ((Q + (h ^ ETA)) & M)) != THETAS[oi]: return False
  f = ror(y ^ g, 12)
  e2 = (om + f) & M
  if (e2 ^ ((((om + DY3) & M) + (f ^ SIGS[oi])) & M)) != EPSS[oi]: return False
  h2 = ror(h ^ e2, 8)
  return (((g + h2) & M) ^ (((g ^ THETAS[oi]) + (h2 ^ MUS[oi])) & M)) == TAUS[oi]
def c1_from_h(pd, h):
  y14 = rol(h, 16) ^ pd['e1']
  y10 = (y14 + pd['C2_c1']) & M
  y6 = ror(y10 ^ pd['C2_b1'], 7)
  return (Y11 + ror(((y6 + pd['A']) & M) ^ pd['y12'], 16)) & M
def is_full_root(pd, h, oi):
  return is_joint_root_exact(pd['y9'], pd['y'], pd['om'], h, oi) and ((c1_from_h(pd, h) & BCS[oi]) == QCS[oi])
def eval_e1_guard(pd, h_pref, d, am, check_mask, want_val):
  nam = 0
  e1, c2c, c2b, A, y12 = pd['e1'], pd['C2_c1'], pd['C2_b1'], pd['A'], pd['y12']
  for lane in range(4):
    if not (am & (1 << lane)): continue
    c16, c9 = lane >> 1, lane & 1
    if d < 16:
      m_hi = (1 << (d + 1)) - 1
      y10_hi = (((h_pref ^ (e1 >> 16)) & m_hi) + ((c2c >> 16) & m_hi) + c16) & m_hi
      e1a_hi = ((y10_hi ^ ((c2b >> 16) & m_hi)) + ((A >> 9) & m_hi) + c9) & m_hi
      nb_c1 = d - 6
      d1_full = ((e1a_hi >> 7) ^ (y12 >> 16)) & ((1 << nb_c1) - 1)
    else:
      y6_mid = ((((h_pref ^ (e1 >> 16)) & 0xFFFF) + (c2c >> 16) + c16) & 0xFFFF) ^ (c2b >> 16)
      m_lo = (1 << (d - 15)) - 1
      y10_lo = ((((h_pref >> 16) ^ e1) & m_lo) + (c2c & m_lo)) & m_lo
      y6_all_hi = y6_mid | (((y10_lo ^ (c2b & m_lo)) & 0x7F) << 16)
      nb_hi = min(d + 1, 23); m_y6hi = (1 << nb_hi) - 1
      e1a_hi = ((y6_all_hi & m_y6hi) + ((A >> 9) & m_y6hi) + c9) & m_y6hi
      d1_lo = ((e1a_hi >> 7) ^ (y12 >> 16)) & ((1 << (nb_hi - 7)) - 1)
      if d >= 23:
        nb_y6lo = d - 22; m_y6lo = (1 << nb_y6lo) - 1
        d1_16 = (((((y10_lo ^ (c2b & m_lo)) >> 7) & m_y6lo) + (A & m_y6lo)) ^ y12) & m_y6lo
        d1_full = d1_lo | (d1_16 << 16); nb_c1 = 16 + nb_y6lo
      else: d1_full = d1_lo; nb_c1 = nb_hi - 7
    c1_lo = (Y11 + d1_full) & ((1 << nb_c1) - 1)
    if (c1_lo & check_mask) == (want_val & check_mask): nam |= 1 << lane
  return nam
def eval_y9_7lane(p, px0, t14):
  """Exact 256-bit 7-lane packed Y9 + borrow-free B_BIT32 Y9_FAST+B14 check.
  Returns (y9_7, hit_mask_7, mb_ok). Verifies Lemma MB guard-bit safety at runtime!
  """
  c0a1 = px0 + p['B_x4w2']
  d0d1 = px0 ^ p['RX15']
  x12 = c0a1 ^ p['rC0d1']
  d1d1 = p['B_K34'] - x12
  x1 = pror7(x12, 24) ^ d1d1
  d1a1 = pror7(d1d1, 16) ^ p['S12']
  w10 = d1a1 + p['nS1S6']
  d0c1 = d0d1 + p['S10']
  d0b1 = pror7(p['S5'] ^ d0c1, 12)
  x10 = d0c1 + p['PX15']
  x5 = pror7(d0b1 ^ x10, 7)
  c1a1 = x1 + x5 + p['w3']
  c1d1 = pror7(p['X13'] ^ c1a1, 16)
  c1c1 = p['X9'] + c1d1
  c1b1 = pror7(x5 ^ c1c1, 12)
  y1 = c1a1 + c1b1 + w10
  y13 = pror7(c1d1 ^ y1, 8)
  y9 = c1c1 + y13
  mb_ok = (d1d1 >= 0) and (y1 < (1 << 252))
  z = ((y9 ^ (y9 >> 1)) & B_M5) | (y9 & B_M14)
  d = z ^ (B_T5_1 if t14 else B_T5_0)
  hit = (B_BIT32 - d) & B_BIT32
  return y9, hit, mb_ok
def run_mback_and_solver(pd, tab, credit_ref, obs, use_guards=True):
  """Returns (w_var_add, slv_debit, roots_found, halted_code)."""
  Q, y, E = pd['y9'], pd['y'], pd['om']
  cv = E ^ DY3 ^ ((E + DY3) & M)
  a20 = pd['a20']; m12 = pd['m12']
  wv = U_MB_M29
  k29 = (a20 << 10) | (((Q >> 29) & 7) << 7) | (((y >> 29) & 7) << 4) | (((E >> 17) & 7) << 1) | bit(cv, 17)
  ok29 = tab.m29(k29)
  if not ok29: return wv, 0, [], 0
  wv += U_MB_WIN
  k26 = (((Q >> 26) & 7) << 7) | (((y >> 26) & 7) << 4) | (((E >> 14) & 7) << 1) | bit(cv, 14)
  ok26 = mat_back(tab.mwin('26', 26, 3, k26, 0), ok29)
  if not ok26: return wv, 0, [], 0
  wv += U_MB_WIN
  k23 = (((Q >> 23) & 7) << 7) | (((y >> 23) & 7) << 4) | (((E >> 11) & 7) << 1) | bit(cv, 11)
  ok23 = mat_back(tab.mwin('23', 23, 3, k23, 0), ok26)
  if not ok23: return wv, 0, [], 0
  k20 = (((Q >> 20) & 7) << 7) | (((y >> 20) & 7) << 4) | (((E >> 8) & 7) << 1) | bit(cv, 8)
  k18 = (((Q >> 18) & 3) << 5) | (((y >> 18) & 3) << 3) | (((E >> 6) & 3) << 1) | bit(cv, 6)
  ok20 = [0, 0]; ok18 = [0, 0]
  if m12 & 0x5:
    wv += U_MB_WIN
    ok20[0] = mat_back(tab.mwin('20_0', 20, 3, k20, 0), ok23)
    if ok20[0]:
      wv += U_MB_WIN
      ok18[0] = mat_back(tab.mwin('18_0', 18, 2, k18, 0), ok20[0])
  if m12 & 0xA:
    wv += U_MB_WIN
    ok20[1] = mat_back(tab.mwin('20_1', 20, 3, k20, 1), ok23)
    if ok20[1]:
      wv += U_MB_WIN
      ok18[1] = mat_back(tab.mwin('18_1', 18, 2, k18, 1), ok20[1])
  ok18_u = ok18[0] | ok18[1]
  if not ok18_u: return wv, 0, [], 0
  wv += U_MB_WIN
  k15 = (((Q >> 15) & 7) << 7) | (((y >> 15) & 7) << 4) | (((E >> 3) & 7) << 1) | bit(cv, 3)
  ok15 = mat_back(tab.mwin('15', 15, 3, k15, 0), ok18_u)
  if not ok15: return wv, 0, [], 0
  wv += U_MB_WIN
  k12 = (((Q >> 12) & 7) << 6) | (((y >> 12) & 7) << 3) | (E & 7)
  ok12 = mat_back(tab.mwin('12', 12, 3, k12, 0), ok15) & 0x5
  if not ok12: return wv, 0, [], 0
  ok12_b0 = ok12; ok12_b1 = 0
  if ok18[1]:
    if ok18[1] == ok18_u: ok12_b1 = ok12
    else:
      wv += U_MB_WIN
      ok15_1 = mat_back(tab.mwin('15', 15, 3, k15, 0), ok18[1])
      if ok15_1:
        wv += U_MB_WIN
        ok12_b1 = mat_back(tab.mwin('12', 12, 3, k12, 0), ok15_1) & 0x5
  k09 = (((Q >> 9) & 7) << 7) | (((y >> 9) & 7) << 4) | (((E >> 29) & 7) << 1) | bit(cv, 29)
  k07 = (((Q >> 7) & 3) << 5) | (((y >> 7) & 3) << 3) | (((E >> 27) & 3) << 1) | bit(cv, 27)
  ok09 = [0, 0]; ok07 = [0, 0]
  if ok12_b0:
    wv += U_MB_WIN
    ok09[0] = mat_back(tab.mwin('09_0', 9, 3, k09, 0), ok12_b0)
    if ok09[0]:
      wv += U_MB_WIN
      ok07[0] = mat_back(tab.mwin('07_0', 7, 2, k07, 0), ok09[0])
  if ok12_b1:
    wv += U_MB_WIN
    ok09[1] = mat_back(tab.mwin('09_1', 9, 3, k09, 4), ok12_b1)
    if ok09[1]:
      wv += U_MB_WIN
      ok07[1] = mat_back(tab.mwin('07_1', 7, 2, k07, 4), ok09[1])
  ok07_u = ok07[0] | ok07[1]
  if not ok07_u: return wv, 0, [], 0
  k04 = (((Q >> 4) & 7) << 7) | (((y >> 4) & 7) << 4) | (((E >> 24) & 7) << 1) | bit(cv, 24)
  ok04 = [0, 0]
  if m12 & 0x3:
    wv += U_MB_WIN
    ok04[0] = mat_back(tab.mwin('04_0', 4, 3, k04, 0), ok07_u)
  if m12 & 0xC:
    wv += U_MB_WIN
    ok04[1] = mat_back(tab.mwin('04_1', 4, 3, k04, 2), ok07_u)
  ok04_u = ok04[0] | ok04[1]
  if not ok04_u: return wv, 0, [], 0
  wv += U_MB_TJ03
  k00 = (a20 << 13) | ((Q & 15) << 9) | ((y & 15) << 5) | (((E >> 20) & 15) << 1) | bit(cv, 20)
  st4_mask, ch03 = tab.tj03(k00)
  if not (st4_mask & ok04_u): return wv, 0, [], 0
  if credit_ref[0] < CM_MAX: return wv, 0, [], 2
  obs['solver_calls'] += 1
  slv = U_PASS_SPILL_SETUP
  k09_2 = (((Q >> 9) & 3) << 5) | (((y >> 9) & 3) << 3) | (((E >> 29) & 3) << 1) | bit(cv, 29)
  k11 = (bit(Q, 11) << 3) | (bit(y, 11) << 2) | (bit(E, 31) << 1) | bit(cv, 31)
  hi_base = [(bit(Q, d) << 5) | (bit(y, d) << 4) | (bit(E, d - 12) << 3) | (bit(cv, d - 12) << 2)
       for d in range(20, 32)]
  roots = []
  for fam in (0, 1):
    if not (st4_mask & ok04[fam]): continue
    slv += U_SLV_FAM
    for hb0, _, st4 in ch03:
      if not (ok04[fam] & (1 << st4)): continue
      det4 = tab.tj3x4(fam, k04, st4)
      if det4 is None: continue
      st7, hb4, _ = det4
      if not (ok07_u & (1 << st7)): continue
      h7 = hb0 | (hb4 << 4)
      slv += U_SLV_D7
      for bi in (0, 1):
        if not (ok07[bi] & (1 << st7)): continue
        om_fb = (0x3 if fam == 0 else 0xC) if bi == 0 else (0x2 if fam == 0 else 0x8)
        if not (m12 & om_fb): continue
        oi_b = 4 if bi else 0
        for st9, hb7, _ in tab.tj2(7, oi_b, k07, st7):
          if not (ok09[bi] & (1 << st9)): continue
          h9 = h7 | (hb7 << 7)
          slv += U_SLV_G9
          am9 = eval_e1_guard(pd, h9, 8, 0xF, 0x3, QC0) if use_guards else 0xF
          if not am9: continue
          for st11, hb9, _ in tab.tj2(9, oi_b, k09_2, st9):
            h11 = h9 | (hb9 << 9)
            slv += U_SLV_D9_BRANCH
            for st12, hb11, _ in tab.tj1_11(k11, st11):
              u12 = st12 >> 1
              if not ((ok12_b1 if bi else ok12_b0) & (1 << (u12 << 1))): continue
              h12 = h11 | (hb11 << 11)
              slv += U_SLV_D11
              for st15, hb12, _ in tab.tj12(k12, u12):
                if not (ok15 & (1 << st15)): continue
                h15 = h12 | (hb12 << 12)
                slv += U_SLV_D12
                if bi == 0:
                  slv += U_SLV_G15
                  am18 = eval_e1_guard(pd, h15, 14, am9, 0xA0, QC0) if use_guards else 0xF
                  if not am18: continue
                  slv += U_SLV_D15
                  det15 = tab.tj15(k15, st15)
                  if det15 is None: continue
                  st18, hb15, _ = det15
                  if not (ok18_u & (1 << st18)): continue
                  h18 = h15 | (hb15 << 15)
                else:
                  slv += U_SLV_D15
                  det15 = tab.tj15(k15, st15)
                  if det15 is None: continue
                  st18, hb15, _ = det15
                  if not (ok18[1] & (1 << st18)): continue
                  h18 = h15 | (hb15 << 15)
                  slv += U_SLV_G17
                  am18 = eval_e1_guard(pd, h18, 16, am9, 0x3A0, QC1) if use_guards else 0xF
                  if not am18: continue
                for jb in ((1,) if bi == 1 else (0, 1)):
                  if not (ok18[jb] & (1 << st18)): continue
                  oi = (fam * 2 + jb) if bi == 0 else (4 + fam)
                  if bi == 0 and not (m12 & (1 << oi)): continue
                  if bi == 1 and not (m12 & (1 << (fam * 2 + 1))): continue
                  slv += U_SLV_D18
                  for st20, hb18, _ in tab.tj2(18, jb, k18, st18):
                    if not (ok20[jb] & (1 << st20)): continue
                    h20 = h18 | (hb18 << 18)
                    g12 = (Q + h20) & 0xFFF
                    slv += U_SLV_HI_ENTER
                    stk = [(20, st20 << 1, am18, h20)]
                    while stk:
                      d, st8, am, hcur = stk.pop()
                      if stk: slv += U_SLV_HI_POP
                      while d < 32:
                        if d == 23 and not (ok23 & (1 << (st8 >> 1))): break
                        if d == 26 and not (ok26 & (1 << (st8 >> 1))): break
                        if d == 29 and not (ok29 & (1 << (st8 >> 1))): break
                        if use_guards:
                          if d == 24:
                            slv += U_SLV_G24
                            am = eval_e1_guard(pd, hcur, 23, am, 1 << 16, QCS[oi])
                            if not am: break
                          elif d == 25:
                            slv += U_SLV_G25
                            am = eval_e1_guard(pd, hcur, 24, am, 1 << 17, QCS[oi])
                            if not am: break
                          elif d == 26:
                            slv += U_SLV_G26
                            am = eval_e1_guard(pd, hcur, 25, am, 1 << 18, QCS[oi])
                            if not am: break
                          elif d == 28:
                            slv += U_SLV_G28
                            am = eval_e1_guard(pd, hcur, 27, am, 3 << 19, QCS[oi])
                            if not am: break
                        j = d - 20
                        hkey = hi_base[j] | (bit(g12, j) << 1) | bit(hcur, d - 12)
                        hc = tab.tjhi(oi, d, hkey, st8)
                        if not hc: break
                        if len(hc) == 1:
                          slv += U_SLV_HI_DET
                          oh, _, nst8 = hc[0]
                          hcur |= oh << d; st8 = nst8; d += 1
                        else:
                          slv += U_SLV_HI_BR_PUSH
                          oh1, _, nst8_1 = hc[1]
                          stk.append((d + 1, nst8_1, am, hcur | (oh1 << d)))
                          oh0, _, nst8_0 = hc[0]
                          hcur |= oh0 << d; st8 = nst8_0; d += 1
                      if d == 32 and (((st8 >> 1) & 1) == a20):
                        obs['leaves'] += 1
                        slv += U_SLV_LEAF
                        if is_full_root(pd, hcur, oi):
                          slv += U_SLV_ROOT
                          obs['roots'] += 1
                          roots.append((oi, hcur))
  if slv > CM_MAX: obs['mismatches'] += 1
  credit_ref[0] -= slv
  obs['solver_units'] += slv
  return wv, slv, roots, 0
def walk_context(seed_bytes, n_slices=TRIAL_SLICES, WR=0, CR=CREDIT, verify_all=True):
  tab = get_tables()
  obs = {k: 0 for k in ("members", "o64", "o32", "y9_pairs", "y9_hits", "pass_b14",
             "solver_calls", "leaves", "roots", "units", "solver_units",
             "skipped_pass", "checks", "mismatches", "strad_ctx", "halted")}
  ow = outer_words_from_seed(seed_bytes)
  if WR > WB:
    obs['units'] = U_CTX_FIXED
    obs['halted'] = 1
    return ow, None, obs, WR + U_CTX_FIXED
  c = build_ctx(ow, FLAGS)
  obs['strad_ctx'] = 1 if c['h_strad'] >= 0 else 0
  w_var = 0
  credit_ref = [CR]
  first_pass_e1 = None
  h1_q = []
  p6_q = [[], []]
  ex_q = [[], []]
  def handle_y9_hits(y9_7, hit_7, metas, t14):
    nonlocal w_var, first_pass_e1
    if not hit_7: return
    for lane_i, meta in enumerate(metas):
      if not (hit_7 & (1 << (LANE_SHIFTS[lane_i] + 32))): continue
      y9_v = (y9_7 >> LANE_SHIFTS[lane_i]) & M
      e1, s17, x0_v = meta
      obs['y9_hits'] += 1
      w_var += U_Y9_HIT
      st14 = tab.R1_14[y9_v & 0x3FFF]
      if not st14: continue
      m1 = tab.l1_25(st14, (y9_v >> 14) & 0xFFF)
      if not m1: continue
      w_var += U_M1_CHECK
      om_v = ((rol(x0_v, 16) ^ c['S15p']) + e1 + c['nS0S5']) & M
      l2 = tab.l2_hi(s17, (om_v >> 17) & 0x3FF)
      m12 = m1 & (l2 & 0xF)
      if not m12: continue
      obs['pass_b14'] += 1
      if first_pass_e1 is None: first_pass_e1 = e1
      pd = eval_scalar_full(c, e1)
      if verify_all:
        obs['checks'] += 1
        if pd['y9'] != y9_v or pd['om'] != om_v or (bit(pd['y'], 14) ^ bit(y9_v, 14) ^ bit(om_v, 2)) != 1: obs['mismatches'] += 1
      pd['m12'] = m12; pd['a20'] = l2 >> 4
      wv_mb, _, _, hcode = run_mback_and_solver(pd, tab, credit_ref, obs)
      w_var += wv_mb
      if hcode:
        obs['halted'] = hcode
        return
  def run_y9_pair(pxp, pxt, metas_p, metas_t, t14):
    nonlocal w_var
    obs['y9_pairs'] += 1
    w_var += U_Y9_PAIR
    y9p, hitp, okp = eval_y9_7lane(c['p'], pxp, t14)
    y9t, hitt, okt = eval_y9_7lane(c['p'], pxt, t14)
    if not (okp and okt): obs['mismatches'] += 1
    if verify_all:
      for i, (e1, _, x0_v) in enumerate(metas_p):
        obs['checks'] += 1
        if ((y9p >> LANE_SHIFTS[i]) & M) != eval_scalar_full(c, e1)['y9']: obs['mismatches'] += 1
      for i, (e1, _, x0_v) in enumerate(metas_t):
        obs['checks'] += 1
        if ((y9t >> LANE_SHIFTS[i]) & M) != eval_scalar_full(c, e1)['y9']: obs['mismatches'] += 1
    handle_y9_hits(y9p, hitp, metas_p, t14)
    if not obs['halted']: handle_y9_hits(y9t, hitt, metas_t, t14)
  def drain_p6(t14):
    nonlocal w_var
    if not p6_q[t14]: return
    w_var += U_P6_DRAIN
    flat_p = []; flat_t = []
    for l_p, l_t in p6_q[t14]:
      flat_p.extend(l_p); flat_t.extend(l_t)
    p6_q[t14].clear()
    for off in range(0, len(flat_p), 7):
      ch_p = flat_p[off:off + 7]; ch_t = flat_t[off:off + 7]
      pxp = sum(m[2] << LANE_SHIFTS[i] for i, m in enumerate(ch_p))
      pxt = sum(m[2] << LANE_SHIFTS[i] for i, m in enumerate(ch_t))
      run_y9_pair(pxp, pxt, ch_p, ch_t, t14)
      if obs['halted']: return
  def drain_ex(t14):
    nonlocal w_var
    if not ex_q[t14]: return
    w_var += U_EX_DRAIN
    ch_p = [it[0] for it in ex_q[t14]]
    ch_t = [it[1] for it in ex_q[t14]]
    ex_q[t14].clear()
    pxp = sum(m[2] << LANE_SHIFTS[i] for i, m in enumerate(ch_p))
    pxt = sum(m[2] << LANE_SHIFTS[i] for i, m in enumerate(ch_t))
    run_y9_pair(pxp, pxt, ch_p, ch_t, t14)
  def open_32(e_h, u_h, Y8_h, Y12_h, Y0_h, X0_h, D0_h, om_h, s17, t14):
    nonlocal w_var
    obs['o32'] += 1
    bo25 = 1 if (Y8_h & 0x1FFFFFF) < (c['C0_c1'] & 0x1FFFFFF) else 0
    c1 = (Y0_h & 1) & (c['Kp'] & 1)
    x0_hi = (X0_h - (Y0_h & 0xFE)) & M
    cg_lo = (e_h & 0x1FFFF) + (c['nS0S5'] & 0x1FFFF)
    om_lo = (D0_h & 0x1FFFF) + (cg_lo & 0x1FFFF)
    c17_sum = (cg_lo >> 17) + (om_lo >> 17)
    k12 = bo25 * 6 + c1 * 3 + c17_sum
    qs = c['b5_q'][k12]
    if verify_all:
      qs_set = set(qs)
      for q in range(16):
        e_q = e_h | E_QUAD[q]
        pd_q = eval_scalar_full(c, e_q)
        obs['checks'] += 1
        if q in qs_set:
          if pd_q['x0'] != ((x0_hi + c['y0p'][bo25][q]) & M): obs['mismatches'] += 1
          pd_t = eval_scalar_full(c, e_q | (1 << 23))
          if pd_t['x0'] != ((x0_hi + c['y0t'][bo25][q]) & M): obs['mismatches'] += 1
        else:
          if B5_LIVE[(pd_q['om'] >> 17) & 31]: obs['skipped_pass'] += 1
    obs['members'] += 2 * len(qs)
    if len(qs) == 8:
      w_var += U_O32_POP8
      mp = [(e_h | E_QUAD[q], s17, (x0_hi + c['y0p'][bo25][q]) & M) for q in qs[:7]]
      mt = [(e_h | E_QUAD[q] | (1 << 23), s17, (x0_hi + c['y0t'][bo25][q]) & M) for q in qs[:7]]
      pxp = bcast7(x0_hi) + c['b5_pxp'][k12]
      pxt = bcast7(x0_hi) + c['b5_pxt'][k12]
      run_y9_pair(pxp, pxt, mp, mt, t14)
      if obs['halted']: return
      q7 = qs[7]
      ex_q[t14].append(((e_h | E_QUAD[q7], s17, (x0_hi + c['y0p'][bo25][q7]) & M),
               (e_h | E_QUAD[q7] | (1 << 23), s17, (x0_hi + c['y0t'][bo25][q7]) & M)))
      if len(ex_q[t14]) == 7: drain_ex(t14)
    else:
      w_var += U_O32_POP6
      mp = [(e_h | E_QUAD[q], s17, (x0_hi + c['y0p'][bo25][q]) & M) for q in qs]
      mt = [(e_h | E_QUAD[q] | (1 << 23), s17, (x0_hi + c['y0t'][bo25][q]) & M) for q in qs]
      p6_q[t14].append((mp, mt))
      if len(p6_q[t14]) == 7: drain_p6(t14)
  slices_done = 0
  for h in range(16):
    if h == c['h_strad']: continue
    if slices_done >= n_slices: break
    slices_done += 1
    e_hi = CLASS_VALUE | E_HI[h]
    y8_0 = U_LO8[h] ^ (c['C0_b1'] & 0xFF)
    bo8 = 1 if y8_0 < (c['C0_c1'] & 0xFF) else 0
    y12_0 = (y8_0 - (c['C0_c1'] & 0xFF)) & 0xFF
    y0_hi = y12_0 ^ ((c['C0_d1'] >> 8) & 0xFF)
    c16 = ((y0_hi << 8) + (c['Kp'] & 0xFFFF)) >> 16
    live_sc = c['sc4'][bo8 * 2 + c16]
    if verify_all:
      for s in range(8):
        if s in live_sc: continue
        e_dead = e_hi | E_SUPER[s]
        om_dead = eval_scalar_full(c, e_dead)['om']
        obs['checks'] += 1
        if tab.GR2_17[om_dead & 0x7FFF]: obs['skipped_pass'] += 1
    for s in live_sc:
      e_s = e_hi | E_SUPER[s]
      for m in range(16):
        e_rep = e_s | E_MID[m]
        u_rep = rol((e_rep - Y3) & M, 7)
        Y8 = u_rep ^ c['C0_b1']; Y12 = (Y8 - c['C0_c1']) & M
        Y0 = rol(Y12, 8) ^ c['C0_d1']; X0 = (Y0 + c['Kp']) & M
        D0 = rol(X0, 16) ^ c['S15p']; om0 = (D0 + e_rep + c['nS0S5']) & M
        gr = tab.GR2_17[om0 & 0x7FFF]
        if not gr: continue
        obs['o64'] += 1
        w_var += U_O64
        t14 = bit(u_rep, 21) ^ bit(om0, 2) ^ 1
        s17_0 = (gr >> (2 * ((om0 >> 15) & 3))) & 3
        if s17_0:
          open_32(e_rep, u_rep, Y8, Y12, Y0, X0, D0, om0, s17_0, t14)
          if obs['halted']: break
        h1_q.append((e_rep | (1 << 16), (u_rep + (1 << 23)) & M, gr, t14))
        if len(h1_q) == 7:
          w_var += U_H1_BATCH
          for e1_h, u1_h, gr_h, t14_h in h1_q:
            Y8_1 = u1_h ^ c['C0_b1']; Y12_1 = (Y8_1 - c['C0_c1']) & M
            Y0_1 = rol(Y12_1, 8) ^ c['C0_d1']; X0_1 = (Y0_1 + c['Kp']) & M
            D0_1 = rol(X0_1, 16) ^ c['S15p']; om1 = (D0_1 + e1_h + c['nS0S5']) & M
            s17_1 = (gr_h >> (2 * ((om1 >> 15) & 3))) & 3
            if s17_1:
              open_32(e1_h, u1_h, Y8_1, Y12_1, Y0_1, X0_1, D0_1, om1, s17_1, t14_h)
              if obs['halted']: break
          h1_q.clear()
          if obs['halted']: break
      if obs['halted']: break
    if obs['halted']: break
  if not obs['halted'] and h1_q:
    w_var += U_H1_BATCH
    for e1_h, u1_h, gr_h, t14_h in h1_q:
      Y8_1 = u1_h ^ c['C0_b1']; Y12_1 = (Y8_1 - c['C0_c1']) & M
      Y0_1 = rol(Y12_1, 8) ^ c['C0_d1']; X0_1 = (Y0_1 + c['Kp']) & M
      D0_1 = rol(X0_1, 16) ^ c['S15p']; om1 = (D0_1 + e1_h + c['nS0S5']) & M
      s17_1 = (gr_h >> (2 * ((om1 >> 15) & 3))) & 3
      if s17_1:
        open_32(e1_h, u1_h, Y8_1, Y12_1, Y0_1, X0_1, D0_1, om1, s17_1, t14_h)
        if obs['halted']: break
    h1_q.clear()
  for t14 in (0, 1):
    if not obs['halted']: drain_p6(t14)
    if not obs['halted']: drain_ex(t14)
  obs['units'] = U_CTX_FIXED + w_var
  if obs['units'] > W_CTX_CAP: obs['mismatches'] += 1
  return ow, first_pass_e1, obs, WR + w_var
def trial(seed_bytes, trial_idx):
  ow, first_e1, obs, _ = walk_context(seed_bytes, n_slices=TRIAL_SLICES, verify_all=True)
  c_root = build_ctx(ow, ROOT_FLAGS)
  e1_w = first_e1 if first_e1 is not None else (CLASS_VALUE | E_HI[trial_idx & 15])
  pd_root = eval_scalar_full(c_root, e1_w)
  c1_root = c1_for_root_t0(c_root, pd_root)
  pa, pb, wa, wb, t_chk = build_pair_step_ct(c_root, pd_root, c1_root)
  assert t_chk == 0
  return pa, pb, obs
def _pats(X, d):
  w = (X - d) & M
  if (w & 1) or ((w >> 1) & ~X): return ()
  b = w >> 1
  return (b, b | 0x80000000) if (X >> 31) else (b,)
def _submasks(mask):
  p = mask
  while True:
    yield p
    if p == 0: break
    p = (p - 1) & mask
def _exact_e1_dp(Y11_v, Bc, qc, tau, need, R8, pd, eps, pc):
  S = [1, 0, 0, 0]
  for i in range(32):
    T = [0, 0, 0, 0]; y11 = (Y11_v >> i) & 1
    xs = ((qc >> i) & 1,) if (Bc >> i) & 1 else (0, 1)
    zs = ((pd >> i) & 1,) if (R8 >> i) & 1 else (0, 1)
    ht, nd = (tau >> i) & 1, (need >> i) & 1
    he, ep = (eps >> i) & 1, (pc >> i) & 1
    for st, w in enumerate(S):
      if not w: continue
      bo, ca = st >> 1, st & 1
      for x in xs:
        v = x - y11 - bo
        if ht and ((v & 1) != nd): continue
        nbo = 1 if v < 0 else 0
        for z in zs:
          s = x + z + ca
          if he and ((s & 1) != ep): continue
          T[(nbo << 1) | (s >> 1)] += w
    S = T
  return sum(S)
def exact_L_count(beta, tau, eps):
  Bc, R8 = rol(beta, 12), ror(tau, 8)
  mult = {}
  for q in _submasks(beta):
    for pa in _pats(tau, ((beta - 2 * q) + DELTA5) & M):
      mult[pa] = mult.get(pa, 0) + 1
  qcs = _pats(Bc, DY11)
  pds = [(pd, pc) for pd in _submasks(R8) for pc in _pats(eps, (DY11 + R8 - 2 * pd) & M)]
  tot = 0
  for qc in qcs:
    for pa, w in mult.items():
      for pd, pc in pds:
        tot += w * _exact_e1_dp(Y11, Bc, qc, tau, rol(pd, 8) ^ pa, R8, pd, eps, pc)
  return tot << (32 - beta.bit_count())
def exact_N3_count(tau, eps):
  fm, fv = CLASS_MASK & 0x7FFFFFFF, CLASS_VALUE & 0x7FFFFFFF
  psi = tau ^ ror(tau, 1); Psi = rol(psi, 12)
  B8 = ror(ETA ^ eps, 8); AE, X = ETA | eps, ETA & eps
  D1 = {}
  for ph in _submasks(ETA):
    d = (ETA - 2 * ph) & M
    if d in D1: D1[d][0].append(ph)
    else:
      pg = _pats(Psi, d)
      if pg: D1[d] = ([ph], pg)
  D2 = [(pf, pe) for pf in _submasks(psi) for pe in _pats(eps, (DY3 + psi - 2 * pf) & M)]
  yc = {}; W = {}
  for _, (_, pgs) in D1.items():
    for pg in pgs:
      if pg in W: continue
      Wg = {}
      for pf, pe in D2:
        v = rol(pf, 12) ^ pg
        if v not in yc:
          d0, d1 = 1, 0
          for i in range(32):
            n0 = n1 = 0; y3i = (Y3 >> i) & 1
            xs = ((fv >> i) & 1,) if (fm >> i) & 1 else (0, 1)
            hp, pv = (Psi >> i) & 1, (v >> i) & 1
            for bo, ww in ((0, d0), (1, d1)):
              if not ww: continue
              for x in xs:
                df = x - y3i - bo
                if hp and ((df & 1) != pv): continue
                if df < 0: n1 += ww
                else: n0 += ww
            d0, d1 = n0, n1
          yc[v] = d0 + d1
        if yc[v]: k = pe & X; Wg[k] = Wg.get(k, 0) + yc[v]
      W[pg] = Wg
  gc = {}; tot = 0
  for d1, (phs, pgs) in D1.items():
    if not any(W[pg] for pg in pgs): continue
    D3 = [(pb, pt) for pt in _submasks(tau) for pb in _pats(B8, ((tau - 2 * pt) - d1) & M)]
    if not D3: continue
    for ph in phs:
      for pg in pgs:
        Wg = W[pg]
        if not Wg: continue
        for x, ycnt in Wg.items():
          kmid = (ph ^ x) & X
          for pb, pt in D3:
            key = (pg, rol(pb, 8) | kmid, pt)
            gv = gc.get(key)
            if gv is None:
              s0, s1 = 1, 0; kf = key[1]
              for i in range(32):
                j = (i + 8) & 31; n0 = n1 = 0
                xs = ((pg >> i) & 1,) if (Psi >> i) & 1 else (0, 1)
                zs = ((kf >> j) & 1,) if (AE >> j) & 1 else (0, 1)
                ht, pv = (tau >> i) & 1, (pt >> i) & 1
                for ca, ww in ((0, s0), (1, s1)):
                  if not ww: continue
                  for xv in xs:
                    for zv in zs:
                      ss = xv + zv + ca
                      if ht and ((ss & 1) != pv): continue
                      if ss >> 1: n1 += ww
                      else: n0 += ww
                s0, s1 = n0, n1
              gv = s0 + s1; gc[key] = gv
            tot += ycnt * gv
  return tot << (32 - AE.bit_count())
def _sample_planted_root(oi, seed_i):
  raw = hashlib.shake_256(b'plant%d_%d' % (oi, seed_i)).digest(48)
  rw = struct.unpack('<12I', raw)
  Q = h = g = u = up = 0
  for i in range(32):
    et, gm1 = bit(ETA, i), (bit(GAMMAS[oi], i + 1) if i < 31 else 0)
    cs = [(qi, hi) for qi in (0, 1) for hi in (0, 1)
          if i == 31 or (maj(qi, hi, u) ^ maj(qi, hi ^ et, up)) == gm1]
    if not cs: return None
    qi, hi = cs[(rw[i >> 4] >> ((i & 15) * 2)) % len(cs)]
    Q |= qi << i; h |= hi << i; g |= (qi ^ hi ^ u) << i
    u = maj(qi, hi, u); up = maj(qi, hi ^ et, up)
  h2 = w = wp = 0
  for i in range(32):
    gi, thi, mui = bit(g, i), bit(THETAS[oi], i), bit(MUS[oi], i)
    g31 = bit(GAM3S[oi], i + 1) if i < 31 else 0
    cs = [hi for hi in (0, 1) if i == 31 or (maj(gi, hi, w) ^ maj(gi ^ thi, hi ^ mui, wp)) == g31]
    if not cs: return None
    hi = cs[(rw[2 + (i >> 4)] >> ((i & 15) * 2)) % len(cs)]
    h2 |= hi << i; w = maj(gi, hi, w); wp = maj(gi ^ thi, hi ^ mui, wp)
  e2 = h ^ rol(h2, 8)
  reach = [0] * 33; reach[32] = 0xFF
  for k in range(31, -1, -1):
    e2k = bit(e2, k); e2pk = e2k ^ bit(EPSS[oi], k); sk = bit(SIGS[oi], k); dyk = bit(DY3, k)
    for st in range(8):
      co, ca, cap = st >> 2, (st >> 1) & 1, st & 1
      for ek in (0, 1):
        fk = e2k ^ ek ^ ca; sm = ek + dyk + co; epk = sm & 1; nco = sm >> 1
        if (epk ^ (fk ^ sk) ^ cap) != e2pk: continue
        if reach[k + 1] & (1 << ((nco << 2) | (maj(ek, fk, ca) << 1) | maj(epk, fk ^ sk, cap))):
          reach[k] |= 1 << st; break
  if not (reach[0] & 1): return None
  E = f = st = 0
  for k in range(32):
    e2k = bit(e2, k); e2pk = e2k ^ bit(EPSS[oi], k); sk = bit(SIGS[oi], k); dyk = bit(DY3, k)
    co, ca, cap = st >> 2, (st >> 1) & 1, st & 1
    cs = []
    for ek in (0, 1):
      fk = e2k ^ ek ^ ca; sm = ek + dyk + co; epk = sm & 1; nco = sm >> 1
      if (epk ^ (fk ^ sk) ^ cap) != e2pk: continue
      nst = (nco << 2) | (maj(ek, fk, ca) << 1) | maj(epk, fk ^ sk, cap)
      if reach[k + 1] & (1 << nst): cs.append((ek, fk, nst))
    ek, fk, st = cs[(rw[4 + (k >> 4)] >> ((k & 15) * 2)) % len(cs)]
    E |= ek << k; f |= fk << k
  y = g ^ rol(f, 12)
  e1_s, c2c, c2b, A_s = rw[6], rw[7], rw[8], rw[9]
  c1_t = (rw[10] & ~BCS[oi]) | QCS[oi]
  y6 = ror((((rol(h, 16) ^ e1_s) + c2c) & M) ^ c2b, 7)
  y12_s = ((y6 + A_s) & M) ^ rol((c1_t - Y11) & M, 16)
  pd_p = {'e1': e1_s, 'y': y, 'y9': Q, 'om': E, 'C2_c1': c2c, 'C2_b1': c2b, 'A': A_s, 'y12': y12_s}
  assert is_full_root(pd_p, h, oi)
  tab = get_tables()
  s17 = (tab.GR2_17[E & 0x7FFF] >> (2 * ((E >> 15) & 3))) & 3
  l2 = tab.l2_hi(s17, (E >> 17) & 0x3FF)
  m1 = tab.l1_25(tab.R1_14[Q & 0x3FFF], (Q >> 14) & 0xFFF)
  pd_p['m12'] = m1 & (l2 & 0xF); pd_p['a20'] = l2 >> 4
  assert pd_p['m12'] != 0
  return pd_p, h

def selftest():
  tab = get_tables()
  rep = {}
  rep['constants'] = ((Y7, Y15) == (Y7B, Y15B) and (Y3, DY3, Y11, DY11) == (0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F)
            and Y_BASE == 0x3888BF15 and ((QC0 ^ QC1) & (BC0 & BC1)) == 0x80)
  shift = 96 - (CLASS_MASK & 0x7FFFFFFF).bit_count()
  r0_4 = sum((exact_L_count(BETA0, TAUS[j], EPS0) * exact_N3_count(TAUS[j], EPS0)) >> shift for j in range(4))
  r1_2 = sum((exact_L_count(BETA1, TAUS[j], EPS1) * exact_N3_count(TAUS[j], EPS1)) >> shift for j in (4, 5))
  dp2 = {(0, 1, 1, 1, 1): 1}
  for i in range(32):
    ndp = {}; dyi = bit(DY3, i); ei = bit(EPS0, i)
    sis = tuple(bit(SIGS[j], i) for j in range(4))
    for (co, s0, s1, s2, s3), w in dp2.items():
      for oi in (0, 1):
        sm = oi + dyi + co; o2i = sm & 1; nco = sm >> 1
        ns = (nco, step_t2(s0, oi, o2i, sis[0], ei), step_t2(s1, oi, o2i, sis[1], ei),
           step_t2(s2, oi, o2i, sis[2], ei), step_t2(s3, oi, o2i, sis[3], ei))
        if ns[1] | ns[2] | ns[3] | ns[4]: ndp[ns] = ndp.get(ns, 0) + w
    dp2 = ndp
  t2_by_m = {}
  for st, w in dp2.items():
    m = sum((1 << j) for j in range(4) if st[j + 1])
    t2_by_m[m] = t2_by_m.get(m, 0) + w
  e_cnt = sum(t2_by_m.values())
  dp1 = {(1, 1, 1, 1): 1}
  for i in range(32):
    ndp = {}; ei = bit(ETA, i); tis = tuple(bit(THETAS[j], i) for j in range(4))
    for st, w in dp1.items():
      for yi in (0, 1):
        ns = tuple(step_t1(st[j], yi, ei, tis[j]) for j in range(4))
        if ns[0] | ns[1] | ns[2] | ns[3]: ndp[ns] = ndp.get(ns, 0) + w
    dp1 = ndp
  t1_by_m = {}
  for st, w in dp1.items():
    m = sum((1 << j) for j in range(4) if st[j])
    t1_by_m[m] = t1_by_m.get(m, 0) + w
  share_cnt = sum(w1 * w2 for m1, w1 in t1_by_m.items() for m2, w2 in t2_by_m.items() if m1 & m2)
  rep['exact_counts'] = (r0_4 == 8455716864 and r1_2 == 5368709120 and (r0_4 + r1_2) == R_S6
             and e_cnt == E_COUNT and share_cnt == SHARE)
  ac_dp = {(0, 1, 1, 1, 1, 1, 1): 1}
  for i in range(32):
    ndp = {}; dyi = bit(DY3, i); e0i = bit(EPS0, i); e1i = bit(EPS1, i)
    sis = tuple(bit(SIGS[j], i) for j in range(6))
    for st, w in ac_dp.items():
      co = st[0]
      for oi in (0, 1):
        sm = oi + dyi + co; o2i = sm & 1; nco = sm >> 1
        ns = (nco,
           step_t2(st[1], oi, o2i, sis[0], e0i), step_t2(st[2], oi, o2i, sis[1], e0i),
           step_t2(st[3], oi, o2i, sis[2], e0i), step_t2(st[4], oi, o2i, sis[3], e0i),
           step_t2(st[5], oi, o2i, sis[4], e1i), step_t2(st[6], oi, o2i, sis[5], e1i))
        if i == 19: pass
        if any(ns[1:]): ndp[ns] = ndp.get(ns, 0) + w
    ac_dp = ndp
  auto2_viol = sum(w for st, w in ac_dp.items() if (st[5] and not st[2]) or (st[6] and not st[4]))
  l2_live = sum(1 for s17 in range(1, 4) for v10 in range(1024) if tab.l2_hi(s17, v10))
  rep['lemma_ac'] = (auto2_viol == 0 and l2_live == 3 * 14 * 32)
  max_lo25 = (Y_BASE & 0x1FFFFFF) + (FREE_MASK & 0x1FFFFFF)
  gr2_live15 = sum(1 for x in tab.GR2_17 if x)
  hi_ch = (1, 1, 2, 2, 1, 1, 2, 1, 1, 1, 1, 2)
  nodes = 1; hi_cost = U_SLV_HI_ENTER
  for off, ch in enumerate(hi_ch):
    d = 20 + off
    if d == 24: hi_cost += nodes * U_SLV_G24
    if d == 25: hi_cost += nodes * U_SLV_G25
    if d == 26: hi_cost += nodes * U_SLV_G26
    if d == 28: hi_cost += nodes * U_SLV_G28
    if ch == 1: hi_cost += nodes * U_SLV_HI_DET
    else: hi_cost += nodes * (U_SLV_HI_BR_PUSH + U_SLV_HI_POP); nodes *= 2
  hi_cost += nodes * (U_SLV_LEAF + U_SLV_ROOT)
  lo_fb = (U_SLV_FAM + 8 * U_SLV_D7 + 16 * U_SLV_G9 + 64 * U_SLV_D9_BRANCH + 128 * U_SLV_D11
      + 256 * U_SLV_D12 + 256 * U_SLV_D15 + 256 * max(U_SLV_G15, U_SLV_G17) + 1024 * U_SLV_D18)
  cm_tot = U_PASS_SPILL_SETUP + 4 * lo_fb + 4096 * hi_cost
  w_ctx_wc = (U_CTX_FIXED + 512 * U_O64 + 74 * U_H1_BATCH + 1024 * (U_O32_POP8 + U_Y9_PAIR)
        + 148 * (U_EX_DRAIN + U_Y9_PAIR)
        + 16384 * (U_Y9_HIT + U_M1_CHECK + U_MB_M29 + 11 * U_MB_WIN + U_MB_TJ03))
  rep['gen4_theorems'] = (max_lo25 == 0x17640EB < 0x2000000 and gr2_live15 == 4304
              and hi_cost == 4623 and cm_tot == 19072473 < CM_MAX
              and w_ctx_wc == 6686265 < W_CTX_CAP)
  planted_ok = 0
  for oi in range(6):
    found = 0; attempt = 0
    while found < 2 and attempt < 10000:
      attempt += 1
      res = _sample_planted_root(oi, attempt)
      if res is None: continue
      pd_p, h_true = res
      obs_p = {'solver_calls': 0, 'leaves': 0, 'roots': 0, 'solver_units': 0, 'mismatches': 0}
      cr = [CREDIT]
      _, slv, rts, hc = run_mback_and_solver(pd_p, tab, cr, obs_p, use_guards=True)
      assert hc == 0 and slv <= CM_MAX and (oi, h_true) in rts
      found += 1; planted_ok += 1
  rep['planted_all6'] = (planted_ok == 12)
  _, _, o_w, w_after = walk_context(b'halt_w', n_slices=1, WR=WB + 1, CR=CREDIT, verify_all=False)
  _, _, o_wb, w_wb = walk_context(b'halt_wb', n_slices=1, WR=WB, CR=CREDIT, verify_all=True)
  cr_halted = False
  for s in range(64):
    _, _, o_c, _ = walk_context(b'halt_c_%d' % s, n_slices=4, WR=0, CR=CM_MAX - 1, verify_all=False)
    if o_c['halted'] == 2 and o_c['solver_calls'] == 0:
      cr_halted = True
      break
  rep['halt_drills'] = (o_w['halted'] == 1 and o_w['members'] == 0 and o_w['units'] == U_CTX_FIXED
             and o_wb['halted'] == 0 and WB <= w_wb <= WB + W_CTX_CAP and o_wb['mismatches'] == 0
             and cr_halted)
  g_skip = g_mis = g_chk = 0
  for s in range(4):
    _, _, o_g, _ = walk_context(b'gate_%d' % s, n_slices=2, verify_all=True)
    g_skip += o_g['skipped_pass']; g_mis += o_g['mismatches']; g_chk += o_g['checks']
  rep['gate_drills'] = (g_skip == 0 and g_mis == 0 and g_chk > 1000)
  c_t = (pow(430, 100000) << (K_T - 1)) <= pow(N_TOTAL, 100000) < (pow(430, 100000) << K_T)
  c_m = (1 << (K_M - 1)) <= pow(M_PEAK, 100000) < (1 << K_M)
  c_lam = RUN_CONTEXTS * _NUM_CTX * 100000 >= 49594 * _DEN_CTX
  c_hoeff = S_HOEFF * S_HOEFF >= 10 * RUN_CONTEXTS
  c_bern = T_BERN * T_BERN * 3 >= 20 * (6 * L_C * M_C + 2 * L_C * T_BERN)
  rep['power_certs'] = (c_t and c_m and c_lam and c_hoeff and c_bern)
  smoke_ok = True
  seen = set()
  for tid in range(4):
    pa, pb, o_s = trial(bytes([tid]) + b'\x00' * 31, tid)
    wa = struct.unpack('<16I', pa + b'\x00' * (64 - len(pa)))
    wb = struct.unpack('<16I', pb + b'\x00' * (64 - len(pb)))
    da = compress_2r(wa, 0, LEN_A, ROOT_FLAGS)
    db = compress_2r(wb, 0, LEN_B, ROOT_FLAGS)
    half_match = all(da[i] == db[i] for i in (0, 2, 5, 7))
    if not (len(pa) == LEN_A and len(pb) == LEN_B and half_match and (pa, pb) not in seen
        and o_s['skipped_pass'] == 0 and o_s['mismatches'] == 0 and o_s['halted'] == 0):
      smoke_ok = False
    seen.add((pa, pb))
  rep['smoke_ok'] = smoke_ok
  rep['time_log2'] = K_T / 100000.0
  rep['memory_log2_bytes'] = K_M / 100000.0
  rep['ok'] = all(rep[k] for k in ('constants', 'exact_counts', 'lemma_ac', 'gen4_theorems',
                  'planted_all6', 'halt_drills', 'gate_drills', 'power_certs', 'smoke_ok'))
  json.dump(rep, sys.stdout, separators=(',', ':'))
  sys.stdout.write('\n')
  return 0 if rep['ok'] else 1
def main():
  if len(sys.argv) > 1:
    if sys.argv[1] != '--selftest': raise SystemExit('usage: frontline.py [--selftest]   (else: organizer request on stdin)')
    raise SystemExit(selftest())
  request = json.load(sys.stdin)
  if request['schema_version'] != 1 or request['target_profile'] != 'blake3-r2-prefix-v1': raise ValueError('unexpected organizer target')
  if request['event'].get('kind') != 'digest-xor-mask' or request['experiment_id'] != 'frontline-search': raise ValueError('unexpected organizer event or experiment')
  trials = []
  for tr in request['trials']:
    a, b, obs = trial(bytes.fromhex(tr['seed']), tr['trial'])
    trials.append({'trial': tr['trial'], 'message_a_hex': a.hex(), 'message_b_hex': b.hex(), 'observations': obs})
  json.dump({'schema_version': 1, 'trials': trials}, sys.stdout, separators=(',', ':'), sort_keys=True)
  sys.stdout.write('\n')
if __name__ == '__main__':
  main()
