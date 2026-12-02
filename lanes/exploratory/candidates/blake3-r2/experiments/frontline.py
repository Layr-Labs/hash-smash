"""frontline.py - Executable verification and organizer witness generator for our
Gen-2 L=2 (56 vs 58 byte) CandB_2beta6 (S2, 6 disjoint outcomes across beta_0 and beta_1)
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
DELTA5 = (W4 - W4B) & M  # 0xFFFFFFFE = -2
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

# Partition of the 17 free bits of e1 (M_e = 0x71127E29)
HI_OUTER = (25, 26, 27, 31)
LOW_OUTER = (1, 2, 4, 6, 7, 8, 15)
QUAD_BITS = (18, 19, 21, 22)
CLUST_BITS = (16, 18, 19, 21, 22, 23)
HI_E = tuple(QE | sum(((h >> b) & 1) << HI_OUTER[b] for b in range(4)) for h in range(16))
LOW_E = tuple(sum(((lo >> b) & 1) << LOW_OUTER[b] for b in range(7)) for lo in range(128))
QUAD_DE = tuple(sum(((q >> b) & 1) << QUAD_BITS[b] for b in range(4)) for q in range(16))
QUAD_DU = tuple(rol(d, 7) for d in QUAD_DE)
CLUST_DE = tuple(sum(((j >> b) & 1) << CLUST_BITS[b] for b in range(6)) for j in range(64))
CLUST_DU = tuple(rol(d, 7) for d in CLUST_DE)

# Exact integer ledger constants for Gen-2 CandB_2beta6 (proof.md Sections 7-8)
R_B0 = 7_650_410_496
R_B1 = 5_368_709_120
R_S = R_B0 + R_B1  # 13,019,119,616 = 12,416 * 2^20
STEP_RATE_NUM = ((1 << 21) - 1) * (R_B0 << 11) + ((1 << 19) - 1) * (R_B1 << 13)
FACTOR = (97 * STEP_RATE_NUM) // 100
STEPS_PER_CTX = 1 << 17
CTX_RATE_NUM = STEPS_PER_CTX * FACTOR
RUN_CONTEXTS = -(-(49594 << 128) // (100000 * CTX_RATE_NUM))
RUN_STEPS = RUN_CONTEXTS * STEPS_PER_CTX
S_HOEFF = math.isqrt(10 * RUN_CONTEXTS - 1) + 1

E_COUNT = 123_404_288
N1_NZ = 78_343_200
SHARE = 7_240_547_775_283_200

# Zero-placeholder audited 32-block unit weights (proof.md Section 7)
U_CTX, U_REP_FULL, U_REP_LAST = 613, 83, 40
U_REP_SLICE = 18 * U_REP_FULL + U_REP_LAST  # 1,534
U_CTX_TOTAL = U_CTX + 16 * U_REP_SLICE      # 25,204
U_O64, U_O32, U_E15_FL, U_STRAD64 = 65, 101, 38, 1822
U_E_LANE, U_Y9_FLUSH = 16, 127
U_E14, U_M1, U_PASS = 11, 21, 141
U_PASS_KEY, U_FAM_SETUP, U_HI_SETUP = 128, 10, 114
U_LO2_STEP, U_LO3_STEP, U_LO_B1_HARVEST = 28, 20, 11
U_LO_PUSH, U_LO_POP = 22, 18
U_G9_SWAR, U_G15_SWAR, U_G17_B1, U_G28 = 29, 29, 56, 15
U_HI_STEP, U_HI_PUSH, U_HI_POP = 61, 26, 19
U_LEAF, U_CERT = 27, 56
CM_MAX = 54_190_068

_cd = lambda a, b: (a + b - 1) // b
TA_DEN = 10 ** 12  # TC: measured rates (proof.md Section 10)
TA_R64, TA_R32, TA_RE, TA_RE14, TA_RP, TA_UU = 130903293801, 65489419728, 28764504777, 9242341200, 393819392, 885751720191
O64_BUDGET = _cd(RUN_CONTEXTS * 2048 * TA_R64, TA_DEN) + 2048 * S_HOEFF
O32_BUDGET = _cd(RUN_CONTEXTS * 4096 * TA_R32, TA_DEN) + 4096 * S_HOEFF
E15_FL_BUDGET = (O32_BUDGET // 7) + RUN_CONTEXTS
STRAD_BUDGET = _cd(RUN_CONTEXTS * 257, 32) + 128 * S_HOEFF
E_BUDGET = _cd(RUN_STEPS * TA_RE, TA_DEN) + STEPS_PER_CTX * S_HOEFF
Y9_FL_BUDGET = (E_BUDGET // 7) + 2 * RUN_CONTEXTS + 3 * _cd(STRAD_BUDGET, 128)
E14_BUDGET = _cd(RUN_STEPS * TA_RE14, TA_DEN) + STEPS_PER_CTX * S_HOEFF
M1_BUDGET = _cd(RUN_STEPS * 1022 * E_COUNT * N1_NZ, 1000 << 64) + STEPS_PER_CTX * S_HOEFF
PASS_BUDGET = _cd(RUN_STEPS * TA_RP, TA_DEN) + STEPS_PER_CTX * S_HOEFF
WB = (U_O64 * O64_BUDGET + U_O32 * O32_BUDGET + U_E15_FL * E15_FL_BUDGET + U_STRAD64 * STRAD_BUDGET
      + U_E_LANE * E_BUDGET + U_Y9_FLUSH * Y9_FL_BUDGET
      + U_E14 * E14_BUDGET + U_M1 * M1_BUDGET + U_PASS * PASS_BUDGET)
W_CTX = (U_O64 * 2048 + U_O32 * 4096 + U_E15_FL * 586 + U_STRAD64 * 128 + U_E_LANE * STEPS_PER_CTX
         + U_Y9_FLUSH * (STEPS_PER_CTX // 7 + 5) + (U_E14 + U_M1 + U_PASS) * STEPS_PER_CTX)
M_C = _cd(TA_UU * RUN_STEPS, TA_DEN)
L_C = STEPS_PER_CTX * CM_MAX
TC_Q2 = 1 << 27  # TC H5var: E[trial debit^2] bound
V_B = RUN_CONTEXTS * 128 * 128 * TC_Q2  # >= sum of Var(context debit)
T_BERN = (math.isqrt(40 * V_B - 1) + 1) + 14 * L_C
assert 3 * T_BERN ** 2 >= 40 * (3 * V_B + L_C * T_BERN)
CREDIT = M_C + T_BERN + CM_MAX
S_ONCE, S_PREP, S_OUT = 1 << 30, 1 << 44, 430 << 38
N_TOTAL = (RUN_CONTEXTS + 1) * U_CTX_TOTAL + WB + W_CTX + CREDIT + S_ONCE + S_PREP + S_OUT
M_PEAK = 1_040_384  # 1,016 KiB < 1 MiB (memory_log2_bytes = 19.98869 < 20.0)


# Packed 7-lane (36-bit lane) helpers (Lemma MB)
def bcast7(v):
    v &= M
    r = 0
    for k in range(7):
        r |= v << (36 * k)
    return r


M32_P = bcast7(M)
B_11_17 = bcast7(11 << 17)
M_BIT17 = bcast7(1 << 17)
ROR_LO = {r: bcast7((1 << (32 - r)) - 1) for r in (7, 8, 12, 16, 24, 25)}
ROR_HI = {r: bcast7(M ^ ((1 << (32 - r)) - 1)) for r in (7, 8, 12, 16, 24, 25)}
M36 = (1 << 36) - 1


def pror7(x, r):
    return ((x >> r) & ROR_LO[r]) | ((x << (32 - r)) & ROR_HI[r])


def mb_add_ok(a, b, c=0):
    """Genuine Lemma MB check: verify no 36-bit lane sum reaches 2^36 and top 4 bits stay 0."""
    s = a + b + c
    if s >> 252:
        return False
    for k in range(7):
        sh = 36 * k
        if ((a >> sh) & M36) + ((b >> sh) & M36) + ((c >> sh) & M36) >= (1 << 36):
            return False
    return True


def b5_packed_hit(om):
    x = om + B_11_17
    bad = ((x >> 4) | (x & (x >> 1) & (x >> 2))) & M_BIT17
    return bad ^ M_BIT17


def b5_scalar(om):
    x = (om + (11 << 17)) & M
    return (((x >> 4) | (x & (x >> 1) & (x >> 2))) & (1 << 17)) == 0


# Minimized exact DFAs for Auto(1) and Auto(2) (supports both eps_0 and eps_1!)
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

_AM2 = {_D2[17]: 0}; _REP2 = {}
for _s in range(len(_S2[17])):
    _c = _C2[17][_s]
    if _c not in _AM2:
        _aid = len(_AM2); _AM2[_c] = _aid; _REP2[_aid] = _s

_AM1 = {_D1[14]: 0}; _REP1 = {}
for _s in range(len(_S1[14])):
    _c = _C1[14][_s]
    if _c not in _AM1:
        _aid = len(_AM1); _AM1[_c] = _aid; _REP1[_aid] = _s

_G15_CACHE, _R2_CACHE, _L2_CACHE = {}, {}, {}
_R1_CACHE, _L1_CACHE = {}, {}


def g15_get(lo15):
    v = _G15_CACHE.get(lo15)
    if v is None:
        st = 0
        for i in range(15): st = _T2[i][st][(lo15 >> i) & 1]
        v = 1 if _C2[15][st] != _D2[15] else 0
        _G15_CACHE[lo15] = v
    return v


def r2_get(lo17):
    v = _R2_CACHE.get(lo17)
    if v is None:
        st = 0
        for i in range(17): st = _T2[i][st][(lo17 >> i) & 1]
        v = _AM2[_C2[17][st]]
        _R2_CACHE[lo17] = v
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


# Exact Gen-2 Solver transition tables: TJ1, TJ2, TJ3 + lazy/cached TJ12_2 & TJ12_3(4,5,6)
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
    _ap = _a ^ _kk
    _n0 = maj(_ek, _yq, _a); _n1 = maj(_ek, _yq ^ 1, _a)
    TJ2[_i] = (int((_n0 ^ maj(_epk, _yq ^ _sgk, _ap)) == _kk1)
               | (int((_n1 ^ maj(_epk, _yq ^ 1 ^ _sgk, _ap)) == _kk1) << 1)
               | (_n0 << 2) | (_n1 << 3) | ((_ek ^ _yq ^ _a) << 4) | ((_ek ^ _yq ^ 1 ^ _a) << 5))

TJ3 = [0] * 64
for _i in range(64):
    _gm, _th, _mu = _i & 1, (_i >> 1) & 1, (_i >> 2) & 1
    _cm, _cm1, _c3 = (_i >> 3) & 1, (_i >> 4) & 1, (_i >> 5) & 1
    _gp, _c3p = _gm ^ _th, _c3 ^ _cm
    _n0 = maj(_gm, 0, _c3); _n1 = maj(_gm, 1, _c3)
    TJ3[_i] = (int((_n0 ^ maj(_gp, _mu, _c3p)) == _cm1)
               | (int((_n1 ^ maj(_gp, 1 ^ _mu, _c3p)) == _cm1) << 1) | (_n0 << 2) | (_n1 << 3))

PAIR_DEPTHS = (0, 2, 7, 9, 11, 13, 15, 17)
DEPTH_TO_SL = {d: idx for idx, d in enumerate(PAIR_DEPTHS)}
_FAM_GAM = tuple(ETA ^ THETAS[2 * f] for f in (0, 1))
_FAM_SGR = tuple(ror(SIGMAS[2 * f], 20) for f in (0, 1))
_BI_EPSR = tuple(ror(EPSS[b], 20) for b in (0, 1))
_PAIR_CACHE = {}
_TRIP_CACHE = {}


def tj12_2_eval(fam, bi, d, idx):
    """Exact 2-bit-stride transition entry: cnt[3b] | child0[6b] | ... | child3[6b]."""
    # Deduplicate identically to the 9 unique Phase 1 RAM tables ((9,10)_0 == (17,18)!)
    cf = 0
    cb = bi if d in (7, 9) else 0
    cd = 9 if (d == 17 and cb == 0) else d
    key = (cf, cb, cd, idx)
    res = _PAIR_CACHE.get(key)
    if res is not None:
        return res
    gam = _FAM_GAM[cf]; sg_r = _FAM_SGR[cf]; se = sg_r ^ _BI_EPSR[cb]
    u0 = idx & 1; a0 = (idx >> 1) & 1
    q0 = (idx >> 2) & 1; e0 = (idx >> 3) & 1; ep0 = (idx >> 4) & 1; yq0 = (idx >> 5) & 1
    q1 = (idx >> 6) & 1; e1 = (idx >> 7) & 1; ep1 = (idx >> 8) & 1; yq1 = (idx >> 9) & 1
    ee2 = (idx >> 10) & 1
    eta0 = (ETA >> d) & 1; g0 = (gam >> d) & 1; g1 = (gam >> (d + 1)) & 1; sg0 = (sg_r >> d) & 1
    k0 = ((se >> d) & 1) ^ e0 ^ ep0; k1 = ((se >> (d + 1)) & 1) ^ e1 ^ ep1
    d1 = d + 1
    eta1 = (ETA >> d1) & 1; g1_0 = (gam >> d1) & 1; g1_1 = (gam >> (d1 + 1)) & 1; sg1 = (sg_r >> d1) & 1
    k1_1 = ((se >> (d1 + 1)) & 1) ^ ee2
    cnt = 0; packed = 0
    for m in range(4):
        hv0, hv1 = m & 1, m >> 1
        gb0 = q0 ^ hv0 ^ u0; nu0 = maj(q0, hv0, u0)
        if (nu0 ^ maj(q0, hv0 ^ eta0, u0 ^ g0)) != g1: continue
        f0 = yq0 ^ hv0 ^ u0; na0 = 0 if d == 11 else maj(e0, f0, a0)
        if d != 11 and (na0 ^ maj(ep0, f0 ^ sg0, a0 ^ k0)) != k1: continue
        gb1 = q1 ^ hv1 ^ nu0; nu1 = maj(q1, hv1, nu0)
        if (nu1 ^ maj(q1, hv1 ^ eta1, nu0 ^ g1_0)) != g1_1: continue
        f1 = yq1 ^ hv1 ^ nu0; na1 = 0 if d1 == 11 else maj(e1, f1, na0)
        if d1 != 11 and (na1 ^ maj(ep1, f1 ^ sg1, na0 ^ k1)) != k1_1: continue
        ch = m | ((gb0 | (gb1 << 1)) << 2) | ((nu1 | (na1 << 1)) << 4)
        packed |= ch << (3 + 6 * cnt)
        cnt += 1
    res = cnt | packed
    _PAIR_CACHE[key] = res
    return res


def tj12_3_eval(fam, idx):
    """Exact 3-bit deterministic (4,5,6) entry: ok[1b] | m[3b]<<1 | gb[3b]<<4 | st[2b]<<7."""
    key = (fam, idx)
    res = _TRIP_CACHE.get(key)
    if res is not None:
        return res
    gam = _FAM_GAM[fam]; sg_r = _FAM_SGR[fam]; se = sg_r ^ _BI_EPSR[0]
    u0 = idx & 1; a0 = (idx >> 1) & 1
    qs = ((idx >> 2) & 1, (idx >> 6) & 1, (idx >> 10) & 1)
    es = ((idx >> 3) & 1, (idx >> 7) & 1, (idx >> 11) & 1)
    eps = ((idx >> 4) & 1, (idx >> 8) & 1, (idx >> 12) & 1)
    yqs = ((idx >> 5) & 1, (idx >> 9) & 1, (idx >> 13) & 1)
    ees = (es[0] ^ eps[0], es[1] ^ eps[1], es[2] ^ eps[2], (idx >> 14) & 1)
    nc = 0; ent = 0
    for m in range(8):
        u, a, gbits, ok = u0, a0, 0, True
        for step in range(3):
            ds = 4 + step; hv = (m >> step) & 1
            gb = qs[step] ^ hv ^ u; nu = maj(qs[step], hv, u)
            if (nu ^ maj(qs[step], hv ^ ((ETA >> ds) & 1), u ^ ((gam >> ds) & 1))) != ((gam >> (ds + 1)) & 1):
                ok = False; break
            fv = yqs[step] ^ hv ^ u; na = maj(es[step], fv, a)
            k0 = ((se >> ds) & 1) ^ ees[step]; k1 = ((se >> (ds + 1)) & 1) ^ ees[step + 1]
            if (na ^ maj(eps[step], fv ^ ((sg_r >> ds) & 1), a ^ k0)) != k1:
                ok = False; break
            gbits |= gb << step; u, a = nu, na
        if ok:
            nc += 1
            ent = 1 | (m << 1) | (gbits << 4) | (u << 7) | (a << 8)
    assert nc <= 1
    _TRIP_CACHE[key] = ent
    return ent


# 8-lane SWAR guards (exact 256-bit word-RAM operations!)
def bcast8_20(v):
    r = 0
    for k in range(8): r |= v << (20 * k)
    return r


B8_C16 = sum((((k >> 2) & 1) << (20 * k)) for k in range(8))
B8_C9 = sum((((k >> 1) & 1) << (20 * k)) for k in range(8))
B8_Y11_H7_C25 = bcast8_20((Y11 >> 25) & 0x7F) + sum(((k & 1) << (20 * k)) for k in range(8))
M8_9, M8_15, M8_2, M8_8, M8_7 = bcast8_20(0x1FF), bcast8_20(0x7FFF), bcast8_20(3), bcast8_20(0xFF), bcast8_20(0x7F)
M8_A3, M8_0A = bcast8_20(0xA3), bcast8_20(0x0A)
B8_Y11_2, B8_Y11_8 = bcast8_20(Y11 & 3), bcast8_20(Y11 & 0xFF)
B8_T9 = bcast8_20(1 | (0x08 << 8))
B8_T15 = (bcast8_20(0xA1 | (0x08 << 8)), bcast8_20(0x21 | (0x08 << 8)))
M8_ONE, M8_MSB = bcast8_20(1), bcast8_20(1 << 19)


def guard_swar(h, mask_h, mask_lo, mask_bc, b8_y11_lo, b8_tgt,
               b8_e1, b8_c2c_c16, b8_c2b, b8_y1w_c9, b8_y12_lo, b8_y12_h7):
    bh = h | (h << 20); bh |= bh << 40; bh |= bh << 80
    y14 = bh ^ b8_e1
    z = ((y14 + b8_c2c_c16) & mask_h) ^ b8_c2b
    sc = z + b8_y1w_c9
    lo = (((sc >> 7) & mask_lo) ^ b8_y12_lo) + b8_y11_lo
    hi = ((sc & M8_7) ^ b8_y12_h7) + B8_Y11_H7_C25
    comb = (lo & mask_bc) | ((hi & M8_0A) << 8)
    diff = comb ^ b8_tgt
    return ((diff - M8_ONE) & (~diff) & M8_MSB) != 0


def guard17_b1(h17, e1, c2c, c2b, y1w, y12):
    y14_hi = (h17 & 0xFFFF) ^ (e1 >> 16)
    z0 = (((((h17 >> 16) & 1) ^ (e1 & 1)) + (c2c & 1)) & 1) ^ (c2b & 1)
    c2c_hi, c2b_hi = c2c >> 16, c2b >> 16
    y1w_17, y12_10, y12_hi7 = (y1w >> 9) & 0x1FFFF, (y12 >> 16) & 0x3FF, (y12 >> 9) & 0x7F
    y11_10, y11_hi = Y11 & 0x3FF, (Y11 >> 25) & 0x7F
    for c16 in (0, 1):
        z_hi = ((y14_hi + c2c_hi + c16) & 0xFFFF) ^ c2b_hi
        s0 = (z_hi | (z0 << 16)) + y1w_17
        for c9 in (0, 1):
            sc = s0 + c9
            if (((y11_10 + (((sc >> 7) & 0x3FF) ^ y12_10)) & 0x3FF) & 0x3A3) != 0x221: continue
            ed_hi = (sc & 0x7F) ^ y12_hi7
            if ((y11_hi + ed_hi) & 0x0A) == 0x08 or ((y11_hi + ed_hi + 1) & 0x0A) == 0x08: return True
    return False


def guard28_v2(h28, e1_12, c2c_12, c2b_12, y1w_5, y12_5):
    y14_lo = ((h28 >> 16) & 0xFFF) ^ e1_12
    z_lo = ((y14_lo + c2c_12) & 0xFFF) ^ c2b_12
    ed1 = ((((z_lo >> 7) & 0x1F) + y1w_5) & 0x1F) ^ y12_5
    c0 = ((Y11 >> 16) + ed1) & 0x1F
    return c0 == 0x16 or c0 == 0x15


# Step CO context lines (43 member-free lines + 4 derived)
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
    return dict(
        c0d1=c0d1, c0c1=c0c1, c0b1=c0b1, A=A, L=L, S05=S05, RC0D1=RC0D1,
        w2=w2, w3=w3, w5=w5, w6=w6, w7=w7, w12=w12,
        s0=s0, s1=s1, s5=s5, s6=s6, s10=s10, s11=s11, s12=s12, s15=s15,
        x2=x2, x9=x9, x13=x13, x14=x14, k0b1=k0b1, k0d1=k0d1,
        B_c0b1=bcast7(c0b1), B_nc0c1=bcast7((-c0c1) & M), B_c0d1=bcast7(c0d1),
        B_nA=bcast7((-A) & M), B_L=bcast7(L), B_nS05=bcast7((-S05) & M),
        B_nY3=bcast7((-Y3) & M), B_nc0b1w6=bcast7((-(c0b1 + w6)) & M),
        B_RX15=bcast7(RX15), B_RC0D1=bcast7(RC0D1), B_K=bcast7((X11 - s11) & M) + (bcast7(1) << 33),
        B_s12=bcast7(s12), B_ns1s6=bcast7((-(s1 + s6)) & M), B_s10=bcast7(s10),
        B_s5=bcast7(s5), B_X15=bcast7(X15), B_w3=bcast7(w3), B_x13=bcast7(x13), B_x9=bcast7(x9),
    )


def detect_straddle_slice(ctx):
    """Exact O(1) algebraic straddle-slice detection (verified against 16-loop in walk())."""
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
    y = (e1 - Y3) & M
    u = rol(y, 7)
    y8 = u ^ ctx['c0b1']
    y12 = (y8 - ctx['c0c1']) & M
    y0 = rol(y12, 8) ^ ctx['c0d1']
    x0 = (y0 - ctx['A']) & M
    om = ((rol(x0, 16) ^ ctx['L']) + e1 - ctx['S05']) & M
    c0a1 = (y0 - ctx['c0b1'] - ctx['w6']) & M
    d0d1 = x0 ^ RX15
    x12 = c0a1 ^ ctx['RC0D1']
    d1c1 = (X11 - x12) & M
    d1d1 = (d1c1 - ctx['s11']) & M
    x1 = rol(x12, 8) ^ d1d1
    d1a1 = rol(d1d1, 16) ^ ctx['s12']
    w10 = (d1a1 - ctx['s1'] - ctx['s6']) & M
    d0c1 = (ctx['s10'] + d0d1) & M
    d0b1 = ror(ctx['s5'] ^ d0c1, 12)
    x10 = (d0c1 + X15) & M
    x5 = ror(d0b1 ^ x10, 7)
    c1a1 = (x1 + x5 + ctx['w3']) & M
    c1d1 = ror(ctx['x13'] ^ c1a1, 16)
    c1c1 = (ctx['x9'] + c1d1) & M
    c1b1 = ror(x5 ^ c1c1, 12)
    y1 = (c1a1 + c1b1 + w10) & M
    y13 = ror(c1d1 ^ y1, 8)
    y9 = (c1c1 + y13) & M
    d1b1 = ror(ctx['s6'] ^ d1c1, 12)
    x6 = ror(d1b1 ^ X11, 7)
    c2a1 = (ctx['x2'] + x6 + ctx['w7']) & M
    c2d1 = ror(ctx['x14'] ^ c2a1, 16)
    c2c1 = (x10 + c2d1) & M
    c2b1 = ror(x6 ^ c2c1, 12)
    d0a1 = rol(d0d1, 16) ^ ctx['s15']
    w8 = (d0a1 - ctx['S05']) & M
    w9 = (x0 - d0a1 - d0b1) & M
    w11 = (x1 - d1a1 - d1b1) & M
    return dict(e1=e1, y=y, u=u, y12=y12, y0=y0, x0=x0, om=om, y1=y1, y9=y9,
                x12=x12, d0c1=d0c1, c2a1=c2a1, c2b1=c2b1, c2c1=c2c1, c2d1=c2d1,
                w8=w8, w9=w9, w10=w10, w11=w11)


def packed_omega_batch(ctx, pe, pu):
    y8 = pu ^ ctx['B_c0b1']
    ok = mb_add_ok(y8, ctx['B_nc0c1'])
    y12 = y8 + ctx['B_nc0c1']
    r12 = pror7(y12, 24)
    y0 = r12 ^ ctx['B_c0d1']
    ok = ok and mb_add_ok(y0, ctx['B_nA'])
    x0 = y0 + ctx['B_nA']
    rx0 = pror7(x0, 16)
    d0a1 = rx0 ^ ctx['B_L']
    ok = ok and mb_add_ok(d0a1, pe, ctx['B_nS05'])
    om = d0a1 + pe + ctx['B_nS05']
    return y12, y0, x0, om, ok


def packed_y9_batch(ctx, py0, px0):
    ok = mb_add_ok(py0, ctx['B_nc0b1w6'])
    c0a1 = py0 + ctx['B_nc0b1w6']
    d0d1 = px0 ^ ctx['B_RX15']
    x12 = c0a1 ^ ctx['B_RC0D1']
    ok = ok and all((ctx['B_K'] >> 36 * i & M36) >= (x12 >> 36 * i & M36) for i in range(7))  # TC: no borrow
    d1d1 = ctx['B_K'] - x12
    x1 = pror7(x12, 24) ^ d1d1
    d1a1 = pror7(d1d1, 16) ^ ctx['B_s12']
    ok = ok and mb_add_ok(d1a1, ctx['B_ns1s6'])
    w10 = d1a1 + ctx['B_ns1s6']
    ok = ok and mb_add_ok(d0d1, ctx['B_s10'])
    d0c1 = d0d1 + ctx['B_s10']
    d0b1 = pror7(ctx['B_s5'] ^ d0c1, 12)
    ok = ok and mb_add_ok(d0c1, ctx['B_X15'])
    x10 = d0c1 + ctx['B_X15']
    x5 = pror7(d0b1 ^ x10, 7)
    ok = ok and mb_add_ok(x1, x5, ctx['B_w3'])
    c1a1 = x1 + x5 + ctx['B_w3']
    c1d1 = pror7(ctx['B_x13'] ^ c1a1, 16)
    ok = ok and mb_add_ok(c1d1, ctx['B_x9'])
    c1c1 = c1d1 + ctx['B_x9']
    c1b1 = pror7(x5 ^ c1c1, 12)
    ok = ok and mb_add_ok(c1a1, c1b1, w10)
    y1 = c1a1 + c1b1 + w10
    y13 = pror7(c1d1 ^ y1, 8)
    ok = ok and mb_add_ok(c1c1, y13)
    y9 = c1c1 + y13
    return y9, y1, x12, d0c1, ok


def build_messages_ct(ctx, mv, c1):
    e1d1 = (c1 - Y11) & M
    e1a1 = rol(e1d1, 16) ^ mv['y12']
    y6 = (e1a1 - mv['y1'] - ctx['w12']) & M
    y10 = rol(y6, 7) ^ mv['c2b1']
    y14 = (y10 - mv['c2c1']) & M
    y2 = rol(y14, 8) ^ mv['c2d1']
    w0 = (y2 - mv['c2a1'] - mv['c2b1']) & M
    k0a1 = (IV[0] + IV[4] + w0) & M
    t = rol(ctx['k0d1'], 16) ^ k0a1
    w1 = (ctx['s0'] - k0a1 - ctx['k0b1']) & M
    wA = [w0, w1, ctx['w2'], ctx['w3'], W4, ctx['w5'], ctx['w6'], ctx['w7'],
          mv['w8'], mv['w9'], mv['w10'], mv['w11'], ctx['w12'], W13, 0, 0]
    wB = list(wA); wB[4] = W4B; wB[5] = (ctx['w5'] + DELTA5) & M
    return t, wA, wB


def root_pair_for_t0(ow, e1):
    ctx = co_ctx(ow, ROOT_FLAGS)
    mv = scalar_member(ctx, e1)
    k0a1 = rol(ctx['k0d1'], 16)
    w0 = (k0a1 - IV[0] - IV[4]) & M
    y2 = (mv['c2a1'] + mv['c2b1'] + w0) & M
    y14 = ror(y2 ^ mv['c2d1'], 8)
    y10 = (y14 + mv['c2c1']) & M
    y6 = ror(y10 ^ mv['c2b1'], 7)
    e1a1 = (y6 + mv['y1'] + ctx['w12']) & M
    e1d1 = ror(e1a1 ^ mv['y12'], 16)
    c1 = (Y11 + e1d1) & M
    t, wA, wB = build_messages_ct(ctx, mv, c1)
    assert t == 0
    return struct.pack('<14I', *wA[:14]), struct.pack('<14I', *wB[:14]) + b'\x00\x00'


def run_solver_metered(Q, y, E, e1, c2c, c2b, y1w, y12, w5, X, a20, use_guards=True, max_nodes=None):
    """Gen-2 9-step 2-bit/3-bit fused S2 solver with 8-lane SWAR guards & exact metered debit."""
    debit = U_PASS_KEY
    Ep = (E + DY3) & M
    E_r, Ep_r = ror(E, 20), ror(Ep, 20)
    yq_w, ee_w = y ^ Q, E_r ^ Ep_r

    b8_e1 = bcast8_20((e1 >> 16) & 0x7FFF)
    b8_c2c_c16 = bcast8_20((c2c >> 16) & 0x7FFF) + B8_C16
    b8_c2b = bcast8_20((c2b >> 16) & 0x7FFF)
    b8_y1w_c9 = bcast8_20((y1w >> 9) & 0x7FFF) + B8_C9
    b8_y12_8 = bcast8_20((y12 >> 16) & 0xFF)
    b8_y12_h7 = bcast8_20((y12 >> 9) & 0x7F)
    e1_12, c2c_12, c2b_12, y1w_5, y12_5 = e1 & 0xFFF, c2c & 0xFFF, c2b & 0xFFF, y1w & 0x1F, y12 & 0x1F

    pk = {}
    for d in PAIR_DEPTHS:
        pk[d] = ((((Q >> d) & 1) << 2) | (((E_r >> d) & 1) << 3) | (((Ep_r >> d) & 1) << 4) | (((yq_w >> d) & 1) << 5)
                 | (((Q >> (d + 1)) & 1) << 6) | (((E_r >> (d + 1)) & 1) << 7) | (((Ep_r >> (d + 1)) & 1) << 8)
                 | (((yq_w >> (d + 1)) & 1) << 9) | (((ee_w >> (d + 2)) & 1) << 10))
    pk4 = ((((Q >> 4) & 1) << 2) | (((E_r >> 4) & 1) << 3) | (((Ep_r >> 4) & 1) << 4) | (((yq_w >> 4) & 1) << 5)
           | (((Q >> 5) & 1) << 6) | (((E_r >> 5) & 1) << 7) | (((Ep_r >> 5) & 1) << 8) | (((yq_w >> 5) & 1) << 9)
           | (((Q >> 6) & 1) << 10) | (((E_r >> 6) & 1) << 11) | (((Ep_r >> 6) & 1) << 12) | (((yq_w >> 6) & 1) << 13)
           | (((ee_w >> 7) & 1) << 14))

    c_fam = c_hi_set = c_lo2 = c_lo3 = c_b1h = c_lo_pu = c_lo_po = 0
    c_hi_st = c_hi_pu = c_hi_po = c_g9 = c_g15 = c_g17 = c_g28 = c_lv = 0
    roots, certs = [], []
    truncated = False

    # 1. Shared d=0..3 (run ONCE per pass!)
    d4_states, stk0 = [], []
    i, st, h, g = 0, a20 << 1, 0, 0
    while True:
        c_lo2 += 1; debit += U_LO2_STEP
        w = tj12_2_eval(0, 0, i, pk[i] | st)
        cnt = w & 7
        if cnt:
            if i == 2:
                for c in range(cnt):
                    ch = (w >> (3 + 6 * c)) & 63
                    c_lo_pu += 1; debit += U_LO_PUSH
                    d4_states.append((4, (ch >> 4) & 3, h | ((ch & 3) << 2), g | (((ch >> 2) & 3) << 2)))
            else:
                for c in range(1, cnt):
                    ch = (w >> (3 + 6 * c)) & 63
                    c_lo_pu += 1; debit += U_LO_PUSH
                    stk0.append((2, (ch >> 4) & 3, h | (ch & 3), g | ((ch >> 2) & 3)))
                ch0 = (w >> 3) & 63
                i, st, h, g = 2, (ch0 >> 4) & 3, h | (ch0 & 3), g | ((ch0 >> 2) & 3)
                continue
        c_lo_po += 1; debit += U_LO_POP
        if not stk0: break
        i, st, h, g = stk0.pop()

    def run_hi(fam, bi, jb, st0, h0, g0, key_hi):
        nonlocal debit, c_hi_set, c_hi_st, c_hi_pu, c_hi_po, c_g28, c_lv, truncated
        ja = 2 * fam + jb
        th, tau, eps, mu = THETAS[ja], TAUS[ja], EPSS[bi], MUS[bi]
        bc, qc, beta = BCS[bi], QCS[bi], BETAS[bi]
        if key_hi[jb] is None:
            c_hi_set += 1; debit += U_HI_SETUP
            sg = SIGMAS[ja]; gam = ETA ^ th; kap = sg ^ eps ^ E ^ Ep; chi = th ^ mu ^ tau
            sg_r, kap_r = ror(sg, 20), ror(kap, 20)
            arr = []
            for d in range(19, 32):
                k1 = ((Q >> d) & 1) | (((ETA >> d) & 1) << 1) | (((gam >> d) & 1) << 2) | ((((gam >> (d + 1)) & 1) if d < 31 else 0) << 3)
                k2 = ((E_r >> d) & 1) | (((Ep_r >> d) & 1) << 1) | (((sg_r >> d) & 1) << 2) | (((kap_r >> d) & 1) << 3) | (((kap_r >> ((d + 1) & 31)) & 1) << 4)
                k3 = 0 if d < 20 else ((((th >> (d - 20)) & 1) << 1) | (((mu >> (d - 20)) & 1) << 2) | (((chi >> (d - 20)) & 3) << 3))
                arr.append(k1 | (k2 << 8) | (((yq_w >> d) & 1) << 15) | (k3 << 16))
            key_hi[jb] = arr
        kh = key_hi[jb]
        stk_h = []
        i, st, c3, h, g = 19, st0, 0, h0, g0
        while True:
            if max_nodes is not None and (c_lo2 + c_lo3 + c_hi_st) >= max_nodes:
                truncated = True
                return
            if i == 32:
                c_lv += 1; debit += U_LEAF
                gv = (Q + h) & M; fv = ror(y ^ gv, 12); e2 = (E + fv) & M; h2 = ror(h ^ e2, 8)
                if (((gv + h2) & M) ^ (((gv ^ th) + (h2 ^ mu)) & M)) == tau:
                    roots.append((bi, ja, h)); debit += U_CERT
                    Y14 = rol(h, 16) ^ e1; Z = ((Y14 + c2c) & M) ^ c2b; Y6 = ror(Z, 7)
                    ea1 = (Y6 + y1w) & M; ed1 = ror(ea1 ^ y12, 16); c1 = (Y11 + ed1) & M
                    if (c1 & bc) == qc:
                        eb1 = ror(Y6 ^ c1, 12); ea2 = (ea1 + eb1 + w5) & M
                        p = ((tau - beta + 2 + 2 * (eb1 & beta)) & M) >> 1
                        if (ea2 & tau) == p:
                            z = ror(ed1 ^ ea2, 8)
                            if (((c1 + z) & M) ^ (((c1 + DY11) & M) + (z ^ ror(tau, 8)) & M)) == eps:
                                certs.append((bi, ja, h, c1))
                c_hi_po += 1; debit += U_HI_POP
                if not stk_h: break
                i, st, c3, h, g = stk_h.pop()
                continue
            if use_guards and i == 28:
                c_g28 += 1; debit += U_G28
                if not guard28_v2(h, e1_12, c2c_12, c2b_12, y1w_5, y12_5):
                    c_hi_po += 1; debit += U_HI_POP
                    if not stk_h: break
                    i, st, c3, h, g = stk_h.pop()
                    continue
            c_hi_st += 1; debit += U_HI_STEP
            kv = kh[i - 19]; u, a = st & 1, (st >> 1) & 1
            o1 = TJ1[(kv & 15) | (u << 4)]
            o2 = TJ2[((kv >> 8) & 31) | (a << 5) | ((((kv >> 15) ^ u) & 1) << 6)]
            if i == 31:
                ok = (int(bool(o2 & 1) and ((o2 >> 2) & 1) == a20)
                      | (int(bool(o2 & 2) and ((o2 >> 3) & 1) == a20) << 1))
            else:
                ok = o1 & o2 & 3
            o3 = h2m0 = 0
            if ok and i >= 20:
                m = i - 20; gm = (g >> m) & 1; hm8 = (h >> (m + 8)) & 1
                o3 = TJ3[((kv >> 16) & 30) | gm | (c3 << 5)]
                h2m0 = hm8 ^ ((o2 >> 4) & 1)
                ok = (int(bool(ok & 1) and bool((o3 >> h2m0) & 1))
                      | (int(bool(ok & 2) and bool((o3 >> (h2m0 ^ 1)) & 1)) << 1))
            if not ok:
                c_hi_po += 1; debit += U_HI_POP
                if not stk_h: break
                i, st, c3, h, g = stk_h.pop()
                continue
            if ok == 3:
                c_hi_pu += 1; debit += U_HI_PUSH
                nst1 = ((o1 >> 3) & 1) | (((o2 >> 3) & 1) << 1)
                nc31 = ((o3 >> (2 + (h2m0 ^ 1))) & 1) if i >= 20 else 0
                stk_h.append((i + 1, nst1, nc31, h | (1 << i), g | (((o1 >> 5) & 1) << i)))
                hv = 0
            else:
                hv = 0 if (ok & 1) else 1
            st = ((o1 >> (2 + hv)) & 1) | (((o2 >> (2 + hv)) & 1) << 1)
            c3 = ((o3 >> (2 + (h2m0 ^ hv))) & 1) if i >= 20 else 0
            h |= hv << i; g |= ((o1 >> (4 + hv)) & 1) << i; i += 1

    # 2. Per active family (only if shared d=0..3 produced depth-4 states!)
    if d4_states:
        for fam in (0, 1):
            debit += U_FAM_SETUP
            sub = (X >> (2 * fam)) & 3
            if not sub: continue
            c_fam += 1
            b1_seeds = []
            for bi in (0, 1):
                if bi == 0:
                    stk_lo = list(d4_states)
                else:
                    if not b1_seeds: continue
                    stk_lo = list(b1_seeds)
                key_hi = [None, None]
                while True:
                    if truncated: break
                    c_lo_po += 1; debit += U_LO_POP
                    if not stk_lo: break
                    i, st, h, g = stk_lo.pop()
                    if i in (19, 20):
                        run_hi(fam, bi, i - 19, st, h, g, key_hi)
                        continue
                    while True:
                        if max_nodes is not None and (c_lo2 + c_lo3 + c_hi_st) >= max_nodes:
                            truncated = True
                            break
                        if use_guards and i == 9:
                            c_g9 += 1; debit += U_G9_SWAR
                            if not guard_swar(h, M8_9, M8_2, M8_2, B8_Y11_2, B8_T9,
                                              b8_e1, b8_c2c_c16, b8_c2b, b8_y1w_c9, b8_y12_8, b8_y12_h7):
                                break
                        elif use_guards and i == 15:
                            c_g15 += 1; debit += U_G15_SWAR
                            if not guard_swar(h, M8_15, M8_8, M8_A3, B8_Y11_8, B8_T15[bi],
                                              b8_e1, b8_c2c_c16, b8_c2b, b8_y1w_c9, b8_y12_8, b8_y12_h7):
                                break
                        elif use_guards and i == 17 and bi == 1:
                            c_g17 += 1; debit += U_G17_B1
                            if not guard17_b1(h, e1, c2c, c2b, y1w, y12): break
                        if i == 4:
                            c_lo3 += 1; debit += U_LO3_STEP
                            ent = tj12_3_eval(fam, pk4 | st)
                            if not (ent & 1): break
                            i, st, h, g = 7, (ent >> 7) & 3, h | (((ent >> 1) & 7) << 4), g | (((ent >> 4) & 7) << 4)
                        else:
                            idx = pk[i] | st
                            if i == 7 and bi == 0 and (sub & 2):
                                c_b1h += 1; debit += U_LO_B1_HARVEST
                                w1 = tj12_2_eval(fam, 1, 7, idx)
                                for c in range(w1 & 7):
                                    ch = (w1 >> (3 + 6 * c)) & 63
                                    c_lo_pu += 1; debit += U_LO_PUSH
                                    b1_seeds.append((9, (ch >> 4) & 3, h | ((ch & 3) << 7), g | (((ch >> 2) & 3) << 7)))
                            c_lo2 += 1; debit += U_LO2_STEP
                            w = tj12_2_eval(fam, bi, i, idx)
                            cnt = w & 7
                            if not cnt: break
                            if i == 17:
                                jbs = (1,) if bi == 1 else tuple(jv for jv in (0, 1) if (sub >> jv) & 1)
                                first_hi = None
                                for c in range(cnt):
                                    ch = (w >> (3 + 6 * c)) & 63
                                    nh, ng, nst = h | ((ch & 3) << 17), g | (((ch >> 2) & 3) << 17), (ch >> 4) & 3
                                    for jv in jbs:
                                        if first_hi is None:
                                            first_hi = (jv, nst, nh, ng)
                                        else:
                                            c_lo_pu += 1; debit += U_LO_PUSH
                                            stk_lo.append((19 + jv, nst, nh, ng))
                                if first_hi is not None:
                                    run_hi(fam, bi, first_hi[0], first_hi[1], first_hi[2], first_hi[3], key_hi)
                                break
                            for c in range(1, cnt):
                                ch = (w >> (3 + 6 * c)) & 63
                                c_lo_pu += 1; debit += U_LO_PUSH
                                stk_lo.append((i + 2, (ch >> 4) & 3, h | ((ch & 3) << i), g | (((ch >> 2) & 3) << i)))
                            ch0 = (w >> 3) & 63
                            h |= (ch0 & 3) << i; g |= ((ch0 >> 2) & 3) << i; st = (ch0 >> 4) & 3; i += 2

    if not truncated:
        fam_calls = 2 if d4_states else 0
        ledger = (U_PASS_KEY + fam_calls * U_FAM_SETUP + c_hi_set * U_HI_SETUP
                  + c_lo2 * U_LO2_STEP + c_lo3 * U_LO3_STEP + c_b1h * U_LO_B1_HARVEST
                  + c_lo_pu * U_LO_PUSH + c_lo_po * U_LO_POP
                  + c_g9 * U_G9_SWAR + c_g15 * U_G15_SWAR + c_g17 * U_G17_B1 + c_g28 * U_G28
                  + c_hi_st * U_HI_STEP + c_hi_pu * U_HI_PUSH + c_hi_po * U_HI_POP
                  + c_lv * U_LEAF + len(roots) * U_CERT)
        assert debit == ledger
    return debit, c_fam, c_lv, roots, certs, truncated


# Prebuilt E2 lookup for deterministic planted 32-bit E3 root verification across ALL 6 outcomes!
_E2_LU = {}
for _bi, _ja in OUTCOMES_S2:
    _sg, _ep = SIGMAS[_ja], EPSS[_bi]
    _tbl = []
    for _d in range(32):
        _dyi, _sgi, _epsi = (DY3 >> _d) & 1, (_sg >> _d) & 1, (_ep >> _d) & 1
        _pair = []
        for _e2i in (0, 1):
            _e2pi = _e2i ^ _epsi; _nxt = [0] * 8
            for _s in range(8):
                _c1, _c2, _c3 = _s & 1, (_s >> 1) & 1, (_s >> 2) & 1
                _m = 0
                for _eb in (0, 1):
                    _fb = _e2i ^ _eb ^ _c1; _nc1 = maj(_eb, _fb, _c1)
                    _ep2 = _eb + _dyi + _c2; _epb = _ep2 & 1; _nc2 = _ep2 >> 1
                    _s2 = _epb + (_fb ^ _sgi) + _c3
                    if (_s2 & 1) == _e2pi:
                        _m |= 1 << (_nc1 | (_nc2 << 1) | ((_s2 >> 1) << 2))
                _nxt[_s] = _m
            _pair.append(tuple(_nxt))
        _tbl.append(tuple(_pair))
    _E2_LU[(_bi, _ja)] = tuple(_tbl)


def _e2_ok_fast(bi, ja, e2):
    tbl = _E2_LU[(bi, ja)]
    st = 1
    for d in range(32):
        nxt = tbl[d][(e2 >> d) & 1]
        nst = 0; t = st
        while t:
            lb = t & -t
            nst |= nxt[lb.bit_length() - 1]
            t ^= lb
        if not nst: return False
        st = nst
    return True


def plant_root_check(seed_bytes, outcome_idx=None):
    """Plant a deterministic real 32-bit E3 root for ANY of the 6 S2 outcomes (beta_0 or beta_1)
    and confirm BOTH guarded & unguarded Gen-2 9-step solvers recover it."""
    r = hashlib.shake_256(b'plant2:' + seed_bytes).digest(40)
    oidx = (r[0] % 6) if outcome_idx is None else (outcome_idx % 6)
    bi, ja = OUTCOMES_S2[oidx]
    th, sg, tau = THETAS[ja], SIGMAS[ja], TAUS[ja]
    eps, mu, bc, qc = EPSS[bi], MUS[bi], BCS[bi], QCS[bi]
    gam = ETA ^ th; chi = th ^ mu ^ tau
    for outer in range(512):
        ab_int = int.from_bytes(hashlib.shake_256(b'qh2:' + seed_bytes + struct.pack('<IB', outer, oidx)).digest(8), 'little')
        c0 = 0; Q = h = 0
        for i in range(32):
            gi = (gam >> i) & 1; gi1 = (gam >> (i + 1)) & 1 if i < 31 else 0; ei = (ETA >> i) & 1
            opts = [(qb, hb, maj(qb, hb, c0)) for qb in (0, 1) for hb in (0, 1)
                    if i == 31 or (maj(qb, hb, c0) ^ maj(qb, hb ^ ei, c0 ^ gi)) == gi1]
            qb, hb, c0 = opts[((ab_int >> (2 * i)) & 3) % len(opts)]
            Q |= qb << i; h |= hb << i
        g = (Q + h) & M
        ok3 = [0] * 33; ok3[32] = 3; opts3 = [None] * 32
        for i in range(31, -1, -1):
            gb = (g >> i) & 1; ti = (th >> i) & 1; mi = (mu >> i) & 1
            ci = (chi >> i) & 1; ci1 = (chi >> (i + 1)) & 1 if i < 31 else 0; msk = 0; oc = ([], [])
            for c in (0, 1):
                for hb in (0, 1):
                    nc = maj(gb, hb, c)
                    if i < 31 and (nc ^ maj(gb ^ ti, hb ^ mi, c ^ ci)) != ci1: continue
                    if (ok3[i + 1] >> nc) & 1: oc[c].append((hb, nc))
                if oc[c]: msk |= 1 << c
            ok3[i] = msk; opts3[i] = oc
        if not (ok3[0] & 1): continue
        raw_h2 = hashlib.shake_256(b'h2b:' + seed_bytes + struct.pack('<IB', outer, oidx)).digest(512 * 4)
        for k in range(512):
            v = struct.unpack_from('<I', raw_h2, 4 * k)[0]
            c0 = 0; h2 = 0
            for i in range(32):
                oc = opts3[i][c0]
                hb, c0 = oc[0] if len(oc) == 1 else oc[(v >> i) & 1]
                h2 |= hb << i
            e2 = h ^ rol(h2, 8)
            if not _e2_ok_fast(bi, ja, e2): continue
            e2p = e2 ^ eps
            ok2 = [0] * 33; ok2[32] = 255
            for i in range(31, -1, -1):
                e2i = (e2 >> i) & 1; e2pi = (e2p >> i) & 1; dyi = (DY3 >> i) & 1; sgi = (sg >> i) & 1; msk = 0
                for st in range(8):
                    c1_, c2_, c3_ = st & 1, (st >> 1) & 1, (st >> 2) & 1
                    for eb in (0, 1):
                        fb = e2i ^ eb ^ c1_; nc1 = maj(eb, fb, c1_)
                        ep2 = eb + dyi + c2_; epb = ep2 & 1; nc2 = ep2 >> 1
                        s2 = epb + (fb ^ sgi) + c3_
                        if (s2 & 1) != e2pi: continue
                        if (ok2[i + 1] >> (nc1 | (nc2 << 1) | ((s2 >> 1) << 2))) & 1:
                            msk |= 1 << st; break
                ok2[i] = msk
            if not (ok2[0] & 1): continue
            c1_ = c2_ = c3_ = 0; E = f = 0
            for i in range(32):
                e2i = (e2 >> i) & 1; e2pi = (e2p >> i) & 1; dyi = (DY3 >> i) & 1; sgi = (sg >> i) & 1; opts = []
                for eb in (0, 1):
                    fb = e2i ^ eb ^ c1_; nc1 = maj(eb, fb, c1_)
                    ep2 = eb + dyi + c2_; epb = ep2 & 1; nc2 = ep2 >> 1
                    s2 = epb + (fb ^ sgi) + c3_
                    if (s2 & 1) != e2pi: continue
                    if (ok2[i + 1] >> (nc1 | (nc2 << 1) | ((s2 >> 1) << 2))) & 1:
                        opts.append((eb, fb, nc1, nc2, s2 >> 1))
                eb, fb, c1_, c2_, c3_ = opts[((v >> i) & 1) % len(opts)]
                E |= eb << i; f |= fb << i
            y = rol(f, 12) ^ g
            a20 = 0
            for d in range(20): a20 = maj((E >> d) & 1, (f >> d) & 1, a20)
            s17_p = r2_get(E & 0x1FFFF)
            if not s17_p or ((l2_get(s17_p, (E >> 17) & 0x3FF) >> 4) != a20): return False
            e1, c2c, c2b, y1w, w5 = struct.unpack('<5I', hashlib.shake_256(b'p2b:' + seed_bytes).digest(20))
            Y14 = rol(h, 16) ^ e1; Z = ((Y14 + c2c) & M) ^ c2b; Y6 = ror(Z, 7); ea1 = (Y6 + y1w) & M
            c1_t = qc | (struct.unpack('<I', r[33:37])[0] & ~bc)
            y12 = ea1 ^ rol((c1_t - Y11) & M, 16)
            _, _, _, r_g, _, _ = run_solver_metered(Q, y, E, e1, c2c, c2b, y1w, y12, w5, 1 << ja, a20, True)
            _, _, _, r_u, _, _ = run_solver_metered(Q, y, E, e1, c2c, c2b, y1w, y12, w5, 1 << ja, a20, False)
            return (bi, ja, h) in r_g and (bi, ja, h) in r_u
    return False


TRIAL_CLUSTERS = 16


def walk(seed_bytes, trial_idx=0, wr_init=0, credit_init=CREDIT, force_gate=None, n_clusters=TRIAL_CLUSTERS):
    ow = struct.unpack('<7I', hashlib.shake_256(seed_bytes).digest(28))
    wr = wr_init
    credit = credit_init
    full_b, rem_b = divmod(n_clusters, 7)
    units = U_CTX + full_b * U_REP_FULL + (U_REP_LAST if rem_b else 0)
    halted_flag = False
    obs = dict(members=0, opened64=0, opened32=0, strad64=0, e_lanes=0, e14_lanes=0,
               passes=0, solver_fams=0, leaves=0, roots=0, units=U_CTX,
               solver_units=0, skipped_pass=0, checks=0, mismatches=0, halted=0)
    if wr > WB:
        obs['halted'] = 1
        a, b = root_pair_for_t0(ow, HI_E[0] | LOW_E[0])
        return a, b, obs, wr

    ctx = co_ctx(ow, FLAGS)
    h_strad = detect_straddle_slice(ctx)
    obs['checks'] += 1
    if h_strad != detect_straddle_loop(ctx):
        obs['mismatches'] += 1

    cluster_coords = [(k & 15, (trial_idx * 17 + k * 7) & 127) for k in range(n_clusters)]
    default_e1 = HI_E[cluster_coords[0][0]] | LOW_E[cluster_coords[0][1]]
    first_pass_e1 = default_e1

    # Gen-2 buffers: 7-lane e15_buf + dual-7-lane Y9 buffer (buf0 primaries, buf1 twins)
    e15_buf = []
    buf0, buf1 = [], []

    def run_y9_half(items):
        nonlocal wr, credit, units, first_pass_e1, halted_flag
        if not items or halted_flag: return
        k_cnt = len(items)
        pe = sum((items[k][0] & M) << (36 * k) for k in range(k_cnt))
        pu = sum((items[k][1] & M) << (36 * k) for k in range(k_cnt))
        py12, py0, px0, pom, mb1 = packed_omega_batch(ctx, pe, pu)
        py9, py1, px12, pd0c1, mb2 = packed_y9_batch(ctx, py0 & M32_P, px0 & M32_P)
        obs['checks'] += 1
        if not (mb1 and mb2): obs['mismatches'] += 1
        wr += U_Y9_FLUSH; units += U_Y9_FLUSH
        for k in range(k_cnt):
            if halted_flag: break
            e1, _, s17 = items[k]
            om = (pom >> (36 * k)) & M
            my12 = (py12 >> (36 * k)) & M
            y9 = (py9 >> (36 * k)) & M
            y1 = (py1 >> (36 * k)) & M
            x12 = (px12 >> (36 * k)) & M
            d0c1 = (pd0c1 >> (36 * k)) & M
            mv = scalar_member(ctx, e1)
            obs['checks'] += 1
            if (mv['om'], mv['y9'], mv['y1']) != (om, y9, y1): obs['mismatches'] += 1
            if r2_get(om & 0x1FFFF) != s17 or not b5_scalar(om): obs['mismatches'] += 1
            s14 = r1_get(y9 & 0x3FFF)
            if not s14:
                obs['checks'] += 1
                if bitserial_m1(y9) != 0: obs['mismatches'] += 1
                continue
            obs['e14_lanes'] += 1; wr += U_E14; units += U_E14
            m1 = l1_get(s14, (y9 >> 14) & 0x7FFF)
            obs['checks'] += 1
            if m1 != bitserial_m1(y9): obs['mismatches'] += 1
            if not m1: continue
            wr += U_M1; units += U_M1
            e2 = l2_get(s17, (om >> 17) & 0x3FF)
            m2, a20 = e2 & 0xF, (e2 >> 4) & 1
            obs['checks'] += 1
            if m2 != bitserial_m2(om): obs['mismatches'] += 1
            X = m1 & m2
            if not X: continue
            obs['passes'] += 1; wr += U_PASS; units += U_PASS
            if first_pass_e1 == default_e1: first_pass_e1 = e1
            if credit < CM_MAX:
                obs['halted'] = 3; halted_flag = True; break
            d1c1 = (X11 - x12) & M; x10 = (d0c1 + X15) & M
            d1b1 = ror(ctx['s6'] ^ d1c1, 12); x6 = ror(d1b1 ^ X11, 7)
            c2a1 = (ctx['x2'] + x6 + ctx['w7']) & M; c2d1 = ror(ctx['x14'] ^ c2a1, 16)
            c2c1 = (x10 + c2d1) & M; c2b1 = ror(x6 ^ c2c1, 12)
            obs['checks'] += 1
            if (c2c1, c2b1) != (mv['c2c1'], mv['c2b1']): obs['mismatches'] += 1
            y1w = (y1 + ctx['w12']) & M; y_mem = (e1 - Y3) & M
            deb, fams, lvs, rts, cts, _ = run_solver_metered(
                y9, y_mem, om, e1, c2c1, c2b1, y1w, my12, ctx['w5'], X, a20, True)
            obs['checks'] += 1
            if deb > CM_MAX: obs['mismatches'] += 1
            if deb <= 25000:
                _, _, _, _, cts_u, trunc = run_solver_metered(
                    y9, y_mem, om, e1, c2c1, c2b1, y1w, my12, ctx['w5'], X, a20, False, max_nodes=4096)
                if not trunc:
                    obs['checks'] += 1
                    if len(cts) != len(cts_u): obs['mismatches'] += 1
            credit -= deb; units += deb
            obs['solver_units'] += deb; obs['solver_fams'] += fams
            obs['leaves'] += lvs; obs['roots'] += len(rts)

    def flush_dual():
        if buf0:
            b0 = list(buf0); buf0.clear()
            run_y9_half(b0)
        if buf1:
            b1 = list(buf1); buf1.clear()
            run_y9_half(b1)

    def push_e_pair(e1, u, s17):
        nonlocal wr, units
        if halted_flag: return
        obs['e_lanes'] += 2; wr += 2 * U_E_LANE; units += 2 * U_E_LANE
        buf0.append((e1, u, s17))
        buf1.append(((e1 + (1 << 23)) & M, (u + (1 << 30)) & M, s17))
        if len(buf0) == 7: flush_dual()

    def flush_e15():
        nonlocal wr, units
        if not e15_buf or halted_flag: return
        batch = list(e15_buf); e15_buf.clear()
        k_cnt = len(batch)
        pe = sum((batch[k][0] & M) << (36 * k) for k in range(k_cnt))
        pu = sum((batch[k][1] & M) << (36 * k) for k in range(k_cnt))
        _, _, _, pom, mb = packed_omega_batch(ctx, pe, pu)
        obs['checks'] += 1
        if not mb: obs['mismatches'] += 1
        wr += U_E15_FL; units += U_E15_FL
        hit = b5_packed_hit(pom)
        for k in range(k_cnt):
            if halted_flag: break
            oml = (pom >> (36 * k)) & M
            hbit = (hit >> (36 * k + 17)) & 1
            if hbit != int(b5_scalar(oml)): obs['mismatches'] += 1
            if hbit:
                e15, u15, s17 = batch[k]
                push_e_pair(e15, u15, s17)

    for b_start in range(0, n_clusters, 7):
        if halted_flag: break
        cnt = min(7, n_clusters - b_start)
        coords = cluster_coords[b_start:b_start + cnt]
        es = [HI_E[h] | LOW_E[lo] for h, lo in coords]
        us = [rol((e - Y3) & M, 7) for e in es]
        pe = sum(es[k] << (36 * k) for k in range(cnt))
        pu = sum(us[k] << (36 * k) for k in range(cnt))
        _, _, _, pom, mb = packed_omega_batch(ctx, pe, pu)
        obs['checks'] += 1
        if not mb: obs['mismatches'] += 1

        for k in range(cnt):
            if halted_flag: break
            h_cur, _ = coords[k]
            e0, u0 = es[k], us[k]
            om0 = (pom >> (36 * k)) & M
            if h_cur == h_strad:
                # Flush dual buffer before straddling slice (Lemma FB!)
                flush_dual()
                if halted_flag: break
                obs['strad64'] += 1; wr += U_STRAD64; units += U_STRAD64
                obs['members'] += 64
                for j in range(64):
                    if halted_flag: break
                    ej, uj = (e0 + CLUST_DE[j]) & M, (u0 + CLUST_DU[j]) & M
                    mv = scalar_member(ctx, ej)
                    s17 = r2_get(mv['om'] & 0x1FFFF)
                    obs['checks'] += 1
                    is_e = bool(s17 and b5_scalar(mv['om']))
                    if is_e != (bitserial_m2(mv['om']) != 0): obs['mismatches'] += 1
                    if is_e:
                        obs['e_lanes'] += 1; wr += U_E_LANE; units += U_E_LANE
                        buf0.append((ej, uj, s17))
                        if len(buf0) == 7: flush_dual()
                flush_dual()
                continue

            g15_bit = g15_get(om0 & 0x7FFF) if force_gate is None else force_gate(g15_get(om0 & 0x7FFF))
            if g15_bit == 0:
                if b_start == 0 or force_gate is not None:
                    for j in range(64):
                        mv = scalar_member(ctx, (e0 + CLUST_DE[j]) & M)
                        obs['checks'] += 1
                        if bitserial_m2(mv['om']) != 0: obs['skipped_pass'] += 1
                continue

            obs['opened64'] += 1; wr += U_O64; units += U_O64
            for half in (0, 1):
                if halted_flag: break
                eh = (e0 + (half << 16)) & M; uh = (u0 + (half << 23)) & M
                omh = om0 if half == 0 else scalar_member(ctx, eh)['om']
                s17 = r2_get(omh & 0x1FFFF)
                if s17 == 0:
                    if b_start == 0 or force_gate is not None:
                        for q in range(16):
                            for tw in (0, 1):
                                mv = scalar_member(ctx, (eh + QUAD_DE[q] + (tw << 23)) & M)
                                obs['checks'] += 1
                                if bitserial_m2(mv['om']) != 0: obs['skipped_pass'] += 1
                    continue
                obs['opened32'] += 1; wr += U_O32; units += U_O32
                obs['members'] += 32
                if b5_scalar(omh): push_e_pair(eh, uh, s17)
                for qs in (1, 8):
                    if halted_flag: break
                    p_e = sum(((eh + QUAD_DE[qs + l]) & M) << (36 * l) for l in range(7))
                    p_u = sum((uh + QUAD_DU[qs + l]) << (36 * l) for l in range(7))
                    _, _, _, qom, qmb = packed_omega_batch(ctx, p_e, p_u)
                    obs['checks'] += 1
                    if not qmb: obs['mismatches'] += 1
                    hit = b5_packed_hit(qom)
                    for l in range(7):
                        if halted_flag: break
                        oml = (qom >> (36 * l)) & M
                        hbit = (hit >> (36 * l + 17)) & 1
                        if hbit != int(b5_scalar(oml)): obs['mismatches'] += 1
                        if hbit:
                            push_e_pair((eh + QUAD_DE[qs + l]) & M, (uh + QUAD_DU[qs + l]) & M, s17)
                if halted_flag: break
                e15_buf.append(((eh + QUAD_DE[15]) & M, (uh + QUAD_DU[15]) & M, s17))
                if len(e15_buf) == 7: flush_e15()

    flush_e15()
    flush_dual()

    # In-run flags=3 half-collision checks (Q*_0 and Q*_1)
    mv_chk = scalar_member(ctx, first_pass_e1)
    for qc_val in QCS:
        t_c, wA_c, wB_c = build_messages_ct(ctx, mv_chk, qc_val)
        cvA = compress_r2(IV, wA_c, t_c, LEN_A, FLAGS)
        cvB = compress_r2(IV, wB_c, t_c, LEN_B, FLAGS)
        obs['checks'] += 1
        if any(cvA[idx] != cvB[idx] for idx in (0, 2, 5, 7)): obs['mismatches'] += 1

    # Every 8th trial: planted 32-bit E3 root cycling through ALL 6 S2 outcomes (beta_0 + beta_1)!
    if (trial_idx & 7) == 0:
        obs['checks'] += 1
        if not plant_root_check(seed_bytes, (trial_idx >> 3) % 6):
            obs['mismatches'] += 1

    obs['units'] = units
    msg_a, msg_b = root_pair_for_t0(ow, first_pass_e1)
    return msg_a, msg_b, obs, wr


def selftest():
    rep = {}
    # 1. Exact integer power certificates
    k_t = 5411344
    t_cert = (pow(430, 100000) << (k_t - 1)) <= pow(N_TOTAL, 100000) < (pow(430, 100000) << k_t)
    k_m = 1998869
    m_cert = (1 << (k_m - 1)) <= pow(M_PEAK, 100000) < (1 << k_m)
    rep['power_certs'] = bool(t_cert and m_cert and M_PEAK < (1 << 20))
    rep['time_log2'] = k_t / 100000
    rep['memory_log2_bytes'] = k_m / 100000

    # 2. Exhaustive Auto(1)/Auto(2) counts, B5 equivalence, Auto(2) Containment
    r2_all = [r2_get(lo) for lo in range(1 << 17)]
    g15_all = [g15_get(lo) for lo in range(1 << 15)]
    rc2 = Counter(r2_all); cnt2 = Counter(); b5_ok_all = True
    for a in (1, 2, 3):
        for hi in range(1 << 10):
            v = l2_get(a, hi); m2 = v & 0xF
            if (m2 != 0) != b5_scalar(hi << 17): b5_ok_all = False
            if m2: cnt2[m2] += rc2[a] << 5
    r1_all = [r1_get(lo) for lo in range(1 << 14)]
    rc1 = Counter(r1_all); cnt1 = Counter()
    for a in (1, 2, 3):
        for hi in range(1 << 15):
            m1 = l1_get(a, hi)
            if m1: cnt1[m1] += rc1[a] << 3
    ec = sum(cnt2.values()); n1 = sum(cnt1.values())
    sh = sum(c1 * c2 for m1, c1 in cnt1.items() for m2, c2 in cnt2.items() if m1 & m2)

    # Verify Auto(2) Containment, a20 and top-bit invariance, R1_14[0]==0, (9,10)_0==(17,18)
    s2b1, t2b1, c2b1, d2b1 = _build_dfa(2, EPSS[1], (1, 3))
    q = {(0, 0)}
    for i in range(32):
        q = {(_T2[i][u0][xi], t2b1[i][u1][xi]) for u0, u1 in q for xi in (0, 1)}
    a20_b1_ok = True
    for u17 in range(len(_S2[17])):
        a = _AM2[_C2[17][u17]]
        if not a: continue
        for hi in range(1 << 10):
            v0 = l2_get(a, hi); m20, a20_0 = v0 & 0xF, v0 >> 4
            if not (m20 & 0xA): continue
            st20 = u17
            for b in range(3): st20 = _T2[17 + b][st20][(hi >> b) & 1]
            cD20, sms20 = _S2[20][st20]
            cp_pick = a20_0 ^ 1
            for j in (1, 3):
                sm = sms20[j] & (5 if cp_pick == 0 else 10)
                if not sm: continue
                cD = cD20
                for b in range(3, 10):
                    xi = (hi >> b) & 1; idx = 17 + b
                    xd = xi + ((DY3 >> idx) & 1) + cD; xdi, cD = xd & 1, xd >> 1
                    epi, sj, nsm = (EPSS[1] >> idx) & 1, (SIGMAS[j] >> idx) & 1, 0
                    for cp in range(4):
                        if not ((sm >> cp) & 1): continue
                        c0, c1 = cp & 1, cp >> 1
                        for f in (0, 1):
                            s0, s1 = xi + f + c0, xdi + (f ^ sj) + c1
                            if ((s0 ^ s1) & 1) == epi: nsm |= 1 << ((s0 >> 1) | ((s1 >> 1) << 1))
                    sm = nsm
                if sm: a20_b1_ok = False
    top_ok = (all(_C1[i + 1][_T1[i][u][0]] == _C1[i + 1][_T1[i][u][1]] for i in range(29, 32) for u in range(len(_S1[i])))
              and all(_C2[i + 1][_T2[i][u][0]] == _C2[i + 1][_T2[i][u][1]] for i in range(27, 32) for u in range(len(_S2[i]))))
    dedup_ok = (all((((ETA >> (9 + o)) & 1) == ((ETA >> (17 + o)) & 1)
                     and ((_FAM_GAM[0] >> (9 + o)) & 3) == ((_FAM_GAM[0] >> (17 + o)) & 3)
                     and ((_FAM_SGR[0] >> (9 + o)) & 1) == ((_FAM_SGR[0] >> (17 + o)) & 1)
                     and (((_FAM_SGR[0] ^ _BI_EPSR[0]) >> (9 + o)) & 3) == (((_FAM_SGR[0] ^ _BI_EPSR[0]) >> (17 + o)) & 3))
                    for o in (0, 1)) and r1_all[0] == 0)
    contain_ok = (len(q) == 34 and all((c2b1[32][u1] & ~_C2[32][u0]) == 0 for u0, u1 in q)
                  and a20_b1_ok and top_ok and dedup_ok
                  and ((THETAS[0] ^ THETAS[2]) == 0x60) and ((ror(SIGMAS[0], 20) ^ ror(SIGMAS[2], 20)) == 0x60)
                  and ((EPSS[0] ^ EPSS[1]) == (1 << 29)) and (((SIGMAS[1] & SIGMAS[3]) >> 28) & 1) == 1
                  and ((EPSS[0] >> 28) & 1) == 0)
    # Also verify exact deterministic (4,5,6) and (15,16) + 9 unique 2-bit tables!
    d456_ok = True
    for fam in (0, 1):
        for idx in range(32768):
            tj12_3_eval(fam, idx)  # asserts nc <= 1 on all 65,536 entries!
    d15_ok = all((tj12_2_eval(0, 0, 15, idx) & 7) <= 1 for idx in range(2048))
    rep['exact_counts'] = (ec == E_COUNT and n1 == N1_NZ and sh == SHARE
                           and sum(g15_all) == 4304 and sum(1 for x in r2_all if x) == 8608
                           and b5_ok_all and contain_ok and d456_ok and d15_ok)

    # 3. Planted 32-bit E3 root test across ALL 6 disjoint outcomes (4 beta_0 + 2 beta_1)!
    rep['planted_all6'] = all(plant_root_check(b'selftest_o%d' % k, k) for k in range(6))

    # 4. Halt drills (W > WB, W == WB, credit == 0)
    _, _, o_w, _ = walk(b'drill_w', 0, wr_init=WB + 1)
    _, _, o_wb, w_end = walk(b'drill_wb', 0, wr_init=WB)
    o_c = None
    for s in range(32):
        _, _, o_try, _ = walk(b'drill_c_%d' % s, s, credit_init=0)
        if o_try['passes'] > 0: o_c = o_try; break
    rep['halt_drills'] = (o_w['halted'] == 1 and o_w['members'] == 0
                          and o_wb['halted'] == 0 and WB <= w_end <= WB + W_CTX and o_wb['mismatches'] == 0
                          and o_c is not None and o_c['halted'] == 3 and o_c['solver_fams'] == 0)

    # 5. Gate drills (normal vs forced-open vs forced-closed) + straddle drill
    g_norm = [walk(b'gd_%d' % s, s, n_clusters=16)[2] for s in range(6)]
    g_open = [walk(b'gd_%d' % s, s, force_gate=lambda _: 1, n_clusters=16)[2] for s in range(6)]
    g_clos = [walk(b'gd_%d' % s, s, force_gate=lambda _: 0, n_clusters=16)[2] for s in range(6)]
    o_strad = None
    for s in range(64):
        _, _, os_try, _ = walk(b'strad_%d' % s, s, n_clusters=16)
        if os_try['strad64'] > 0: o_strad = os_try; break
    rep['gate_drills'] = (
        sum(o['e_lanes'] for o in g_norm) == sum(o['e_lanes'] for o in g_open)
        and sum(o['passes'] for o in g_norm) == sum(o['passes'] for o in g_open)
        and sum(o['skipped_pass'] for o in g_norm) == 0
        and sum(o['mismatches'] for o in g_norm) == 0
        and sum(o['opened64'] for o in g_clos) == 0
        and sum(o['skipped_pass'] + o['e_lanes'] for o in g_clos) == sum(o['e_lanes'] for o in g_open) > 0
        and o_strad is not None and o_strad['strad64'] == 1
        and o_strad['mismatches'] == 0 and o_strad['skipped_pass'] == 0
    )

    # 6. Smoke trial (seed = 32 zero bytes, trial 0)
    a0, b0, o0, _ = walk(b'\x00' * 32, 0)
    dA = compress_r2(IV, list(struct.unpack('<14I', a0)) + [0, 0], 0, LEN_A, ROOT_FLAGS)
    dB = compress_r2(IV, list(struct.unpack('<14I', b0[:56])) + [0, 0], 0, LEN_B, ROOT_FLAGS)
    rep['smoke_ok'] = (len(a0) == 56 and len(b0) == 58 and a0 != b0
                       and all(dA[i] == dB[i] for i in (0, 2, 5, 7))
                       and o0['mismatches'] == 0 and o0['skipped_pass'] == 0 and o0['halted'] == 0)
    rep['smoke_obs'] = o0
    rep['ok'] = all(rep[k] for k in ('power_certs', 'exact_counts', 'planted_all6', 'halt_drills', 'gate_drills', 'smoke_ok'))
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
