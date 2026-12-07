# -*- coding: utf-8 -*-
"""
BLAKE3-R2 Gen-5 Nuclear (49.80910, < 1 MiB RAM): executable frontline verification (stdlib only, no BLAKE3
library, deterministic). One trial = one audited Gen-5 context of proof.md Sections 4-8 on the 62-vs-64-byte
counter instance: executed SLAB_HOIST/INNER_28 listings (4.8), 25-op C0_EVAL_7, MRG2 merger (4.5-4.7), 81-op
Y9_7LANE, Y9_HI_ST16 + M_BACK, HI-first solver (Lemma CM = 709,213), W > WB / CREDIT halts, live scalar
cross-checks; emits root-instance (t=0, flags=11) 128-bit half-collision pairs. --selftest checks the ledger.
"""
import hashlib
import json
import struct
import sys
from math import isqrt as _isqrt


def _ceil_isqrt(n):
	r = _isqrt(n)
	return r if r * r == n else r + 1

M = 0xFFFFFFFF
IV = (
	0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
	0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
LEN_A, LEN_B = 62, 64
FLAGS, ROOT_FLAGS = 3, 11

# Fixed 64-byte Gen-5 Nuclear advice record (LeanC3_k1_BEST shifted to 62 vs 64 B)
K_CONST = (IV[2] + IV[6]) & M
W4_62 = (0x3E - (K_CONST & 0x7E)) & M      # 0x00000022
W4B_62 = (W4_62 + 2) & M                    # 0x00000024 (DELTA5 = -2 mod 2^32)
DELTA5 = 0xFFFFFFFE
X3_62 = (0x25873856 - W4_62) & M            # 0x25873834
X7, X11, X15 = 0xDA78C7A8, 0x60000040, 0xFFAFF608
W13 = 0x83FE8009
ETA = 0x7E297112
BETA0, BC0, QC0 = 0x0A3141F0, 0x141F00A3, 0x140600A2
EPS0 = 0x263951AE
TAUS = (0x1E314112, 0x1A314112)
E1_STAR_ODD = 0x301379DE
OM_STAR = 0x000100E9
W8_CONST = (OM_STAR - E1_STAR_ODD) & M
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
TGT_Y4_ODD = (E1_STAR_ODD - Y3) & M         # 0x3889C0EB
OM_STAR_P = (OM_STAR + DY3) & M
PSIS = tuple(t ^ ror(t, 1) for t in TAUS)
THS = tuple(rol(p, 12) for p in PSIS)
B8 = ror(ETA ^ EPS0, 8)
K2_A1 = (IV[2] + IV[6] + W4_62) & M
K2_D1 = ror(LEN_A ^ K2_A1, 16)
K2_C1 = (IV[2] + K2_D1) & M
K2_B1 = ror(IV[6] ^ K2_C1, 12)

# Audited 24-block 256-bit word-RAM unit weights (actual == charged, 0 forbidden opcodes)
U_CTX_SETUP_PRE = 174
U_D3_BATCH_7 = 30
U_CTX_SETUP_POST = 237  # 201 + 36 (P_CTX, 4.8)
U_SLAB_HOIST = 101  # self-contained P_SLAB 98 + 3-op slab loop tail (4.8)
U_INNER_28 = 42  # P_INNER (4.8), replaces 59
U_C0_EVAL_7 = 25  # 4.6
U_MRG_INIT = 10                             # per context: zero A/B (4) + A_e=B_e=ALL (2) + 2 tail CMP/BR (4)
U_Y9_7LANE = 81
U_Y9_OCC = 1  # 4.6
U_MRG_A = 10  # 4.6-4.7: all 128 groups, in U_CTX_FIXED
U_MRG_B = 9
U_MRG_RESET = 4  # 4.7: + XOR R2
U_Y9_HIT_EXTRACT = 22
U_M_BACK_WIN = 11
U_SLV_LAZY_SETUP = 152
U_SLV_RET = 3   # MRG2 code-copy return dispatch per solver call (Section 4.5)
U_SLV_OI_INIT = 37
U_SLV_H16 = 10
U_SLV_H20 = 16
U_SLV_H1620 = 20
U_SLV_H1620_ROW = 15
U_SLV_H23 = 18  # Section 5.4
U_SLV_H23X_PRE = 40  # Section 5.4
U_SLV_H23X = 10  # Section 5.4
U_SLV_H23M = 14  # Section 5.4
U_SLV_H28 = 22
U_SLV_LO_INIT = 28
U_SLV_LO_STEP = 16
U_SLV_LO_MINIT = 2
U_SLV_LO_HS = 21
U_SLV_LO_MEMO = 9
U_SLV_LO_PUSH = 8
U_SLV_LO_SCAN = 6
U_SLV_LO_HIT = 4
U_SLV_LEAF = 32
U_SLV_ROOT = 113

# Exact arbitrary-precision integer ledger constants (verified by power_certs in --selftest)
R_EFF_LIVE = 1 << 42                        # 4,398,046,511,104
FACTOR = (97 * R_EFF_LIVE) // 100           # 4,266,105,115,770
L_NUM, L_DEN = 29728, 100                   # PREREG_PY100M_L (fresh 10^8 contexts)
WVAR_BOUND = 6462  # PREREG_LZR: ceil(pooled mean + 6 SE)
SLV_BOUND = 572                             # ceil(mean + 6 SE) of PREREG_FUSE4 (pooled 570.145 +/- 0.181)
U_CTX_FIXED = U_CTX_SETUP_PRE + U_CTX_SETUP_POST + 4 * U_SLAB_HOIST + 32 * U_INNER_28 + 128 * U_C0_EVAL_7 + U_MRG_INIT + 128 * U_MRG_A
W_CTX_CAP = 130000
CM_MAX = 710000                             # > Lemma CM = 709,213 (Sections 5.4-5.6)
L_C = 896 * CM_MAX
C_COMP = 430
RUN_CONTEXTS = 30985952024014
S_HOEFF = _ceil_isqrt(10 * RUN_CONTEXTS)        # derived
FIXED_TOTAL = (RUN_CONTEXTS + 1) * U_CTX_FIXED
M_WVAR = RUN_CONTEXTS * WVAR_BOUND
W_HOEFF = W_CTX_CAP * S_HOEFF
WB = M_WVAR + W_HOEFF
M_C = RUN_CONTEXTS * SLV_BOUND
T_BERN = _ceil_isqrt(40 * L_C * M_C) + 14 * L_C   # derived, never hand-copied
CREDIT = M_C + T_BERN + CM_MAX
S_PREP = 1 << 43
S_ONCE = 1 << 30
S_OUT = C_COMP * (1 << 38)
N_TOTAL = FIXED_TOTAL + WB + W_CTX_CAP + CREDIT + S_PREP + S_ONCE + S_OUT
N_TOTAL_PROOF = 424131310507784548   # proof.md Section 8.2
M_PEAK = 1040384
K_T = 4980910  # time_log2 = 49.80910
K_M = 1998869                               # memory_log2_bytes = 19.98869

# 256-bit 7-lane (36-bit/lane) & 28-lane (9-bit/lane) SWAR constants
M256 = (1 << 256) - 1
def bcast7(v):
	r = 0
	for j in range(7):
		r |= v << (36 * j)
	return r

def bcast28(v):
	r = 0
	for k in range(28):
		r |= v << (9 * k)
	return r

def rep4(v):
	a = v | (v << 9)
	return a | (a << 18)

def pror7(a, r, b_hi, b_lo):
	return ((a >> r) & b_hi) | ((a & b_lo) << (32 - r))

B7_7 = bcast7(0x7)
B7_FF = bcast7(0xFF)
B7_7F = bcast7(0x7F)
B7_FFF = bcast7(0xFFF)
B7_FFFF = bcast7(0xFFFF)
B7_1FFFF = bcast7(0x1FFFF)
B7_FFFFF = bcast7(0xFFFFF)
B7_FFFFFF = bcast7(0xFFFFFF)
B7_1FFFFFF = bcast7(0x1FFFFFF)
B7_3F14_SH7 = bcast7(0x3F14 << 7)
B7_FF80007F = bcast7(0xFF80007F)
B7_4480001C = bcast7(0x4480001C)
B7_800 = bcast7(0x800)
B7_BIT32 = bcast7(1 << 32)
B7_ALL32 = bcast7(0xFFFFFFFF)
B7_0E009000 = bcast7(0x0E009000)
B7_08005000 = bcast7(0x08005000)
B7_4000 = bcast7(0x4000)
B7_V02_C = bcast7(0xF | (0xF << 18))            # c0_1518 of groups 0 and 2 (28-lane slots 4j, 4j+2)
B7_V02_W = bcast7(0x1FF | (0x1FF << 18))
B7_V13_C = bcast7((0xF << 9) | (0xF << 27))      # c0_1518 of groups 1 and 3 (28-lane slots 4j+1, 4j+3)
B7_V13_W = bcast7((0x1FF << 9) | (0x1FF << 27))
B7_EXT0 = bcast7(0xF | (0x1FF << 8))
B7_EXT1 = bcast7((0xF << 1) | (0x1FF << 9))
B7_EXT23 = bcast7((0xF << 15) | (0x1FF << 23))
B7_F_S = tuple(bcast7(0xF) << (9 * g) for g in range(4))
B7_1FF_S = tuple(bcast7(0x1FF) << (9 * g) for g in range(4))
B28_M1 = bcast28(1)
B28_M7 = bcast28(7)
B28_MF = bcast28(0xF)
B28_M1F = bcast28(0x1F)
B28_16 = bcast28(16)
B28_32 = bcast28(32)
L02 = sum(j << (36 * j) for j in range(7))
R_LO02 = rep4(L02)
B7_K2C1 = bcast7(K2_C1)
B7_K2B1 = bcast7(K2_B1)
TGT_HI16 = TGT_Y4_ODD >> 16                 # 0x3889
TGT_XOR_0_6 = (TGT_HI16 >> 9) & 0x7F        # 0x1C
B28_TGT02 = bcast28(TGT_XOR_0_6 & 7)
B28_TGT36 = bcast28((TGT_XOR_0_6 >> 3) & 0xF)

# Section 4.8: executed listings, one charged op per `;` statement (`d = a OP b`, or CMP/BR); operands are
# registers (R) or wide immediates (IMM); ST/LD: register <-> memory; `d = i LDT T` = one LD of word i>>5 of
# constant table T (register offset, immediate base). len = 36/98/42/3 (selftest).
# After P_SLAB and every step R is pruned to LOOP, so P_INNER/C0_EVAL_7 read only these (+ b7_x4, k0, BIT32).
IMM = dict(B28_M1=B28_M1, B28_MF=B28_MF, B28_M1F=B28_M1F, B28_TGT36=B28_TGT36, B28_256=bcast28(256),
	B28_FF=bcast28(255), B28_31=bcast28(31), C0101=bcast7((1 << 9) | (1 << 27)),
	K2=bcast7((1 << 18) | (1 << 27)), TGT4=bcast28((TGT_HI16 & 15) | 16),
	DS0=bcast7((1 << 18) | (1 << 27)), DS1=bcast28(16), B7_8=bcast7(8),
	IMM_B=bcast7(1 << 23) ^ sum(1 << (36 * j + 27) for j in range(6)), V02_C=B7_V02_C, V02_W=B7_V02_W,
	V13_C=B7_V13_C, V13_W=B7_V13_W, LSTEP=bcast28(2), L3STEP=bcast7(16), L3END=bcast7(128),
	B28_M7=B28_M7, R_LO02=R_LO02, TGT02=B28_TGT02, L02=L02, G0M=B7_7 << 12, MH=bcast7(7 << 20),
	MH8=bcast7(7 << 20) | bcast7(8), B19=bcast7(1 << 19), B7_FFF=B7_FFF, PB7=bcast7((1 << 18) | (1 << 27)))
TBL = dict(T28=[bcast28(v) for v in range(512)], T7=[bcast7(v << 7) for v in range(32)])  # 16 KiB + 1 KiB constants
P_CTX = ('k = k0 >> 23; klo = k & 255; i = klo << 5; KFA = i LDT T28; KFB = B28_256 - KFA; KX = KFA ^ KFB; k8 = k0 >> 31; KC11 = k011 + c11; ST KFA; ST KX; ST k8; '
	't = x4 >> 7; t = t ^ 8; LB = t & 15; t = x4 >> 11; XB = t & 1; t = x4 >> 3; X43 = t & 511; X4F = bx4 & B7_FFF; '
	't = k0 >> 7; u = x4 >> 19; t = t ^ u; t = t & 1; t = 0 - t; MA = t & B19; S = t & 0; '
	'ST S; ST LB; ST XB; ST X43; ST X4F; ST MA; ST P28; ST X412; ST K002; ST K037')
P_SLAB = ('LD S; LD LB; LD XB; LD X43; LD X4F; LD MA; LD P28; LD X412; LD K002; LD k8; LD KFA; LD KX; LD K037; '
	't = S >> 1; t47 = t | 14; lo11 = S & 1; l = LB ^ t47; lo7 = l & 1; l810 = l >> 1; lh5 = lo11 << 4; lh5 = lh5 | l; '
	'tb = XB ^ lo11; th = tb << 4; th = th | t47; yp = tb ^ lo7; i = th << 5; R5m = i LDT T28; R5m = R5m + B28_31; '
	'i = l810 << 5; y = i LDT T28; y = y ^ P28; s8 = y + R_LO02; y8 = s8 & B28_M7; c = s8 >> 3; c3y8 = c & B28_M1; '
	'b02 = y8 ^ TGT02; c1214 = b02 ^ X412; s0 = b02 + K002; y0 = s0 & B28_M7; c = s0 >> 3; c3y0 = c & B28_M1; '
	'y12s = y0 ^ R_LO02; y12s = y12s << 1; m11 = 0 - lo11; t = m11 & B28_M1; u = c1214 << 1; D1114 = u | t; '
	'i = lh5 << 5; L5 = i LDT T7; base = L5 | L02; BM = base | MA; C12 = c1214 << 12; '
	'bg0 = C12 & G0M; bg0 = bg0 | BM; t = C12 >> 9; t = t & G0M; bg1 = t | BM; bg1 = bg1 | MH; '
	't = C12 >> 18; t = t & G0M; bg2 = t | BM; bg2 = bg2 | B7_8; t = c1214 >> 15; t = t & G0M; bg3 = t | BM; bg3 = bg3 | MH8; '
	'X = base ^ X4F; X = X << 20; t = X >> 32; Tslab = X ^ t; b1 = lh5 << 4; b1 = b1 ^ X43; '
	'Yp = y12s + C0101; y = b1 >> 8; y = y ^ yp; y = y ^ k8; m = 0 - y; bl = b1 & 255; i = bl << 5; B1F0 = i LDT T28; '
	'B1F0 = B1F0 ^ PB7; RT4P = B1F0 & B28_MF; RT4P = RT4P ^ TGT4; t = m & B28_FF; B1F = B1F0 ^ t; t = KX & m; KF = KFA ^ t; '
	'm7 = 0 - lo7; t = m7 & DS1; DL = t ^ DS0; B1F = B1F ^ DL; RT4P = RT4P ^ DL; K37 = K037 + c3y0; CY8 = c3y8 + K2; '
	'CY8 = CY8 - DL; LA3 = m & 0; S = S + 1; ST S')
P_STAIL = 'LD S; CMP S, 4; BR'  # slab loop tail (3 ops; CMP/BR are charged no-ops for the interpreter)
P_INNER = ('T = B1F ^ DL; S = T + KF; S = S >> 8; Cy = S & B28_M1; Q = RT4P ^ DL; Q = Q - Yp; D = Q - Cy; '
	'c2326 = D & B28_MF; d4 = D >> 4; d4 = d4 & B28_M1; b = c2326 ^ X423; y0 = b + KC11; y0 = y0 & B28_MF; '
	'y12 = y0 ^ D1114; y8 = y12 + CY8; y8 = y8 + DL; y8 = y8 & B28_MF; b36 = y8 ^ B28_TGT36; c1518 = b36 ^ X415; '
	'y037 = b36 + K37; y037 = y037 & B28_M1F; r = y037 ^ DL; c = R5m - r; c = c + d4; c = c & B28_M1F; '
	'wb = c << 4; wb = wb | c2326; L23 = LA3 << 20; tloa = Tslab ^ L23; tlob = tloa ^ IMM_B; '
	'a = c1518 & V02_C; bb = wb & V02_W; bb = bb << 8; v02 = a | bb; a = c1518 & V13_C; a = a >> 8; '
	'bb = wb & V13_W; v13 = a | bb; DL = DL + LSTEP; LA3 = LA3 + L3STEP; CMP LA3, L3END; BR')
_OPS = {'+': int.__add__, '-': int.__sub__, '^': int.__xor__, '&': int.__and__, '|': int.__or__,
	'<<': int.__lshift__, '>>': int.__rshift__}
LOOP = ('Yp', 'D1114', 'CY8', 'K37', 'R5m', 'B1F', 'KF', 'RT4P', 'DL', 'Tslab', 'LA3', 'X423', 'X415', 'KC11',
	'bg0', 'bg1', 'bg2', 'bg3')
def _asm(src):
	return [tuple(t) if len(t) in (2, 5) else None for t in (st.split() for st in src.split(';'))]
P_CTX, P_SLAB, P_INNER, P_STAIL = _asm(P_CTX), _asm(P_SLAB), _asm(P_INNER), _asm(P_STAIL)
def _x(prog, R, mem):
	for t in prog:
		if t and len(t) == 2:
			if t[0] == 'ST':
				mem[t[1]] = R.pop(t[1])
			else:
				R[t[1]] = mem[t[1]]
		elif t:
			v = [R[o] if o in R else IMM[o] if o in IMM else TBL[o] if o in TBL else int(o) for o in (t[2], t[4])]
			R[t[0]] = v[1][v[0] >> 5] if t[3] == 'LDT' else _OPS[t[3]](v[0], v[1]) & M256


def compress_2r(m_words, t_lo, blen, flags):
	v = [
		IV[0], IV[1], IV[2], IV[3], IV[4], IV[5], IV[6], IV[7],
		IV[0], IV[1], IV[2], IV[3], t_lo & M, 0, blen & M, flags & M,
	]
	m = list(m_words)
	for r in range(2):
		v[0], v[4], v[8], v[12] = _g(v[0], v[4], v[8], v[12], m[0], m[1])
		v[1], v[5], v[9], v[13] = _g(v[1], v[5], v[9], v[13], m[2], m[3])
		v[2], v[6], v[10], v[14] = _g(v[2], v[6], v[10], v[14], m[4], m[5])
		v[3], v[7], v[11], v[15] = _g(v[3], v[7], v[11], v[15], m[6], m[7])
		v[0], v[5], v[10], v[15] = _g(v[0], v[5], v[10], v[15], m[8], m[9])
		v[1], v[6], v[11], v[12] = _g(v[1], v[6], v[11], v[12], m[10], m[11])
		v[2], v[7], v[8], v[13] = _g(v[2], v[7], v[8], v[13], m[12], m[13])
		v[3], v[4], v[9], v[14] = _g(v[3], v[4], v[9], v[14], m[14], m[15])
		if r == 0:
			m = [m[PERM[i]] for i in range(16)]
	return [(v[i] ^ v[i + 8]) & M for i in range(8)]


class Gen5Tables:
	"""Builds the exact Phase-1 tables (Y9_HI_ST16, M_BACK, chunked HI-first, H23X)."""
	def __init__(self):
		self.TBL_C0_MASK = [
			sum((0xFFFFFFFF << (36 * j)) for j in range(7) if (m >> j) & 1)
			for m in range(128)
		]

		self.st4_to_16 = [[[0] * 4 for _ in range(32)] for _ in range(2)]
		self.st16_to_4 = [[[-1] * 16 for _ in range(32)] for _ in range(2)]
		self.bwd16 = [[[[0] * 16 for _ in range(4)] for _ in range(32)] for _ in range(2)]
		self.Y9_HI_ST16 = bytearray(65536)
		self.ST16_MASKS = [[[0, 0, 0] for _ in range(2)] for _ in range(2)]
		self.M12_15 = [[[[0] * 256 for _ in range(2)] for _ in range(2)] for _ in range(2)]
		self.M08_11 = [[[0] * 256 for _ in range(4)] for _ in range(2)]
		self.M04_07 = [[[0] * 256 for _ in range(16)] for _ in range(2)]
		self.M00_03 = [[[0] * 256 for _ in range(16)] for _ in range(2)]
		self.FWD16_FROM12 = [[[0] * 256 for _ in range(4)] for _ in range(2)]
		self.HI_OK28 = [[[0] * 16 for _ in range(2)] for _ in range(2)]
		self.HI_OK23 = [[[[0] * 32 for _ in range(16)] for _ in range(2)] for _ in range(2)]
		self.HI_OK20 = [[[[0] * 8 for _ in range(16)] for _ in range(2)] for _ in range(2)]
		self.H16_19 = [[[[() for _ in range(16)] for _ in range(4)] for _ in range(2)] for _ in range(2)]
		self.H20_22 = [[[[() for _ in range(8)] for _ in range(4)] for _ in range(2)] for _ in range(2)]
		self.H23_27 = [[[[() for _ in range(32)] for _ in range(4)] for _ in range(2)] for _ in range(2)]
		self.H28_31 = [[[[() for _ in range(16)] for _ in range(4)] for _ in range(2)] for _ in range(2)]
		self.H23X = [[[[None for _ in range(32)] for _ in range(4)] for _ in range(2)] for _ in range(2)]
		self.H1620 = [[[[[] for _ in range(16)] for _ in range(4)] for _ in range(2)] for _ in range(2)]
		self.L0 = [[[() for _ in range(256)] for _ in range(4)] for _ in range(2)]
		self.L1 = [[[() for _ in range(256)] for _ in range(4)] for _ in range(2)]
		self.L2 = [[[() for _ in range(256)] for _ in range(4)] for _ in range(2)]
		self.L3 = [[[() for _ in range(256)] for _ in range(4)] for _ in range(2)]

		for oi in range(2):
			th, psi = THS[oi], PSIS[oi]
			for d in range(32):
				k = d - 12 if d >= 12 else d + 20
				eb, tb = bit(ETA, d), bit(th, d)
				o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(EPS0, k)
				for cg0 in (0, 1):
					for ce0 in (0, 1):
						st = ((cg0 ^ eb ^ tb) << 3) | (cg0 << 2) | ((ce0 ^ o0 ^ o1 ^ ps ^ ep) << 1) | ce0
						c = (cg0 << 1) | ce0
						self.st4_to_16[oi][d][c] = st
						self.st16_to_4[oi][d][st] = c
				for idx in range(4):
					y9b, y4b = idx >> 1, idx & 1
					for c in range(4):
						st = self.st4_to_16[oi][d][c]
						cg0, cg1, ce0, ce1 = (st >> 2) & 1, (st >> 3) & 1, st & 1, (st >> 1) & 1
						for h in (0, 1):
							sg0, sg1 = y9b + h + cg0, y9b + (h ^ eb) + cg1
							gb = sg0 & 1; f = y4b ^ gb
							se0, se1 = o0 + f + ce0, o1 + (f ^ ps) + ce1
							nst = ((sg0 >> 1) << 2) | ((sg1 >> 1) << 3) | (se0 >> 1) | ((se1 >> 1) << 1)
							self.bwd16[oi][d][idx][nst] |= 1 << st

			def bwd_step(cur, d, idx):
				nxt = 0
				tbl = self.bwd16[oi][d][idx]
				for n in range(16):
					if cur & (1 << n):
						nxt |= tbl[n]
				return nxt

			def build_chunk(d0, length, c_in, y9_w, y4_w):
				res = []
				for hw in range(1 << length):
					st = self.st4_to_16[oi][d0][c_in]
					gw = ew = 0; ok = True
					for b in range(length):
						d = d0 + b
						k = d - 12 if d >= 12 else d + 20
						eb, tb = bit(ETA, d), bit(th, d)
						o0, o1, ps, ep = bit(OM_STAR, k), bit(OM_STAR_P, k), bit(psi, k), bit(EPS0, k)
						cg0, cg1, ce0, ce1 = (st >> 2) & 1, (st >> 3) & 1, st & 1, (st >> 1) & 1
						if (eb ^ cg0 ^ cg1) != tb or (o0 ^ o1 ^ ps ^ ce0 ^ ce1) != ep:
							ok = False; break
						h = (hw >> b) & 1; y9b = (y9_w >> b) & 1; y4b = (y4_w >> b) & 1
						sg0, sg1 = y9b + h + cg0, y9b + (h ^ eb) + cg1
						gb = sg0 & 1; f = y4b ^ gb
						se0, se1 = o0 + f + ce0, o1 + (f ^ ps) + ce1
						gw |= gb << b; ew |= (se0 & 1) << b
						st = ((sg0 >> 1) << 2) | ((sg1 >> 1) << 3) | (se0 >> 1) | ((se1 >> 1) << 1)
						if d == 11:
							if (bit(ETA, 12) ^ ((st >> 2) & 1) ^ ((st >> 3) & 1)) != bit(th, 12):
								ok = False; break
							st &= 0xC
					if not ok:
						continue
					if d0 + length == 32:
						if (st & 3) != CE20:
							continue
						sto = 0
					else:
						sto = self.st16_to_4[oi][d0 + length][st]
						if sto < 0:
							continue
					res.append((hw, gw, ew, sto))
				return tuple(res)

			# Build HI backward masks & Y9_HI_ST16 using fast 4-bit/5-bit composition!
			end_mask = (1 << 2) | (1 << 6) | (1 << 10) | (1 << 14)
			for b16 in (0, 1):
				yhi = 0x3888 | b16
				for y in range(16):
					cur = end_mask
					for d in range(31, 27, -1):
						cur = bwd_step(cur, d, (bit(y, d - 28) << 1) | bit(yhi, d - 16))
					self.HI_OK28[oi][b16][y] = sum((1 << c) for c in range(4) if cur & (1 << self.st4_to_16[oi][28][c]))
				for m28 in range(16):
					init_c = sum((1 << self.st4_to_16[oi][28][c]) for c in range(4) if m28 & (1 << c))
					for y in range(32):
						cur = init_c
						for d in range(27, 22, -1):
							cur = bwd_step(cur, d, (bit(y, d - 23) << 1) | bit(yhi, d - 16))
						self.HI_OK23[oi][b16][m28][y] = sum((1 << c) for c in range(4) if cur & (1 << self.st4_to_16[oi][23][c]))
				for m23 in range(16):
					init_c = sum((1 << self.st4_to_16[oi][23][c]) for c in range(4) if m23 & (1 << c))
					for y in range(8):
						cur = init_c
						for d in range(22, 19, -1):
							cur = bwd_step(cur, d, (bit(y, d - 20) << 1) | bit(yhi, d - 16))
						self.HI_OK20[oi][b16][m23][y] = sum((1 << c) for c in range(4) if cur & (1 << self.st4_to_16[oi][20][c]))
				# d=16..19 backward table from m20 (256 entries) fills all 65536 Y9_HI_ST16
				hi_ok16 = [[0] * 16 for _ in range(16)]
				for m20 in range(16):
					init_c = sum((1 << self.st4_to_16[oi][20][c]) for c in range(4) if m20 & (1 << c))
					for y in range(16):
						cur = init_c
						for d in range(19, 15, -1):
							cur = bwd_step(cur, d, (bit(y, d - 16) << 1) | bit(yhi, d - 16))
						hi_ok16[m20][y] = sum((1 << c) for c in range(4) if cur & (1 << self.st4_to_16[oi][16][c]))
				uniq = []
				shift = (b16 * 2 + oi) * 2
				ok28_t, ok23_t, ok20_t = self.HI_OK28[oi][b16], self.HI_OK23[oi][b16], self.HI_OK20[oi][b16]
				for y28 in range(16):
					m28 = ok28_t[y28]
					if not m28:
						continue
					for y23 in range(32):
						m23 = ok23_t[m28][y23]
						if not m23:
							continue
						for y20 in range(8):
							m20 = ok20_t[m23][y20]
							if not m20:
								continue
							base_hi = (y28 << 12) | (y23 << 7) | (y20 << 4)
							row16 = hi_ok16[m20]
							for y16 in range(16):
								m4 = row16[y16]
								if not m4:
									continue
								if m4 not in uniq:
									uniq.append(m4)
								idx_id = uniq.index(m4) + 1
								self.ST16_MASKS[oi][b16][idx_id] = m4
								self.Y9_HI_ST16[base_hi | y16] |= idx_id << shift
				assert len(uniq) == 2
				for c in range(4):
					for y in range(16):
						self.H16_19[oi][b16][c][y] = build_chunk(16, 4, c, y, (yhi >> 0) & 15)
						self.H28_31[oi][b16][c][y] = build_chunk(28, 4, c, y, (yhi >> 12) & 15)
					for y in range(8):
						self.H20_22[oi][b16][c][y] = build_chunk(20, 3, c, y, (yhi >> 4) & 7)
					for y in range(32):
						self.H23_27[oi][b16][c][y] = build_chunk(23, 5, c, y, (yhi >> 7) & 31)
						# H23X: the same transitions keyed by their 5-bit h1[23..27] (unique within every row; checked in selftest)
						row = [None] * 32
						for t23 in self.H23_27[oi][b16][c][y]:
							assert row[t23[0]] is None
							row[t23[0]] = t23
						self.H23X[oi][b16][c][y] = row
				# H1620: fused H16_19 x H20_22 rows in the inherited nested order (Section 5.6)
				for c in range(4):
					for y in range(16):
						self.H1620[oi][b16][c][y] = [
							[(t16, t20) for t16 in self.H16_19[oi][b16][c][y] for t20 in self.H20_22[oi][b16][t16[3]][y20]]
							for y20 in range(8)]
				for id16 in (1, 2):
					m4 = self.ST16_MASKS[oi][b16][id16]
					init_c = sum((1 << self.st4_to_16[oi][16][c]) for c in range(4) if m4 & (1 << c))
					for p in range(256):
						cur = init_c
						for d in range(15, 11, -1):
							cur = bwd_step(cur, d, (bit(p >> 4, d - 12) << 1) | bit(p & 15, d - 12))
						cm = 0
						for cg0 in (0, 1):
							st = self.st4_to_16[oi][12][cg0 << 1]
							if (st & 3) == 0 and (cur & (1 << st)):
								cm |= 1 << cg0
						self.M12_15[oi][b16][id16 - 1][p] = cm

			for c in range(4):
				for p in range(256):
					y9_4, y4_4 = p >> 4, p & 15
					self.L0[oi][c][p] = build_chunk(0, 4, c, y9_4, y4_4)
					self.L1[oi][c][p] = build_chunk(4, 4, c, y9_4, y4_4)
					self.L2[oi][c][p] = build_chunk(8, 4, c, y9_4, y4_4)
					self.L3[oi][c][p] = build_chunk(12, 4, c, y9_4, y4_4)

			for cm in range(4):
				init_c = 0
				for cg0 in (0, 1):
					if cm & (1 << cg0):
						cg = (self.st4_to_16[oi][12][cg0 << 1] >> 2) & 3
						for ce in range(4):
							init_c |= 1 << ((cg << 2) | ce)
				for p in range(256):
					cur = init_c
					for d in range(11, 7, -1):
						cur = bwd_step(cur, d, (bit(p >> 4, d - 8) << 1) | bit(p & 15, d - 8))
					self.M08_11[oi][cm][p] = sum((1 << c) for c in range(4) if cur & (1 << self.st4_to_16[oi][8][c]))
					f = 0
					for cg0 in (0, 1):
						if cm & (1 << cg0):
							for tr in self.L3[oi][cg0 << 1][p]:
								f |= 1 << tr[3]
					self.FWD16_FROM12[oi][cm][p] = f

			for m8 in range(16):
				init_c = sum((1 << self.st4_to_16[oi][8][c]) for c in range(4) if m8 & (1 << c))
				for p in range(256):
					cur = init_c
					for d in range(7, 3, -1):
						cur = bwd_step(cur, d, (bit(p >> 4, d - 4) << 1) | bit(p & 15, d - 4))
					self.M04_07[oi][m8][p] = sum((1 << c) for c in range(4) if cur & (1 << self.st4_to_16[oi][4][c]))

			for m4 in range(16):
				init_c = sum((1 << self.st4_to_16[oi][4][c]) for c in range(4) if m4 & (1 << c))
				for p in range(256):
					cur = init_c
					for d in range(3, -1, -1):
						cur = bwd_step(cur, d, (bit(p >> 4, d) << 1) | bit(p & 15, d))
					self.M00_03[oi][m4][p] = 1 if (cur & (1 << CE20)) else 0


_TABLES = None
def get_tables():
	global _TABLES
	if _TABLES is None:
		_TABLES = Gen5Tables()
	return _TABLES


def ref_mback_alive(tab, oi, y4, y9):
	hi = [0] * 21
	hi[20] = (1 << 2) | (1 << 6) | (1 << 10) | (1 << 14)
	bwd = tab.bwd16[oi]
	for d in range(31, 11, -1):
		idx = (bit(y9, d) << 1) | bit(y4, d)
		nxt = hi[d - 11]; cur = 0; tbl = bwd[d][idx]
		for n in range(16):
			if nxt & (1 << n):
				cur |= tbl[n]
		hi[d - 12] = cur
		if not cur:
			return False
	cg12 = sum((1 << cg) for cg in range(4) if hi[0] & (1 << (cg * 4)))
	if not cg12:
		return False
	lo = [0] * 13
	for cg in range(4):
		if cg12 & (1 << cg):
			for ce in range(4):
				lo[12] |= 1 << (cg * 4 + ce)
	for d in range(11, -1, -1):
		idx = (bit(y9, d) << 1) | bit(y4, d)
		nxt = lo[d + 1]; cur = 0; tbl = bwd[d][idx]
		for n in range(16):
			if nxt & (1 << n):
				cur |= tbl[n]
		lo[d] = cur
		if not cur:
			return False
	return (lo[0] & (1 << CE20)) != 0


def solve_hifirst_q0(tab, oi, b16, y4, y9, c2_c1, c2_b1, a_base, y12, m16_bwd, cg12_m, m8, m4, ref=False):
	# ref=True: inherited per-transition H23_27 walk + Q*_0 guard (SLV_H23), used only for verify_all cross-checks.
	ops = U_SLV_OI_INIT
	y9_28, y9_23, y9_20, y9_16 = (y9 >> 28) & 15, (y9 >> 23) & 31, (y9 >> 20) & 7, (y9 >> 16) & 15
	ok28 = tab.HI_OK28[oi][b16][y9_28]
	ok23 = tab.HI_OK23[oi][b16][ok28][y9_23]
	ok20 = tab.HI_OK20[oi][b16][ok23][y9_20]
	if not ok20:
		return ops, 0, []
	p3 = (((y9 >> 12) & 15) << 4) | ((y4 >> 12) & 15)
	m16 = m16_bwd & tab.FWD16_FROM12[oi][cg12_m][p3]
	if not m16:
		return ops, 0, []

	e1_0_6, e1_7_11, e1_12_15 = E1_STAR_ODD & 0x7F, (E1_STAR_ODD >> 7) & 0x1F, (E1_STAR_ODD >> 12) & 0xF
	c2c_0_6, c2c_7_11, c2c_12_15 = c2_c1 & 0x7F, (c2_c1 >> 7) & 0x1F, (c2_c1 >> 12) & 0xF
	c2b_7_11, c2b_12_15 = (c2_b1 >> 7) & 0x1F, (c2_b1 >> 12) & 0xF
	ab_0_4, ab_5_8 = a_base & 0x1F, (a_base >> 5) & 0xF
	y12_0_4_q = (y12 ^ (QC0 >> 16)) & 0x1F

	# SLV_H23X_PRE (once per oi call): required s10_7 & 0x1F and the (constant) carry c5 out of sa_0_4.
	ops += 0 if ref else U_SLV_H23X_PRE
	t_req = (y12_0_4_q - ab_0_4) & 0x1F       # c2b_7_11 ^ (s10_7 & 0x1F) required by BC0[16..20]
	s_req = c2b_7_11 ^ t_req                  # required s10_7 & 0x1F
	c5 = (ab_0_4 + t_req) >> 5                # sa_0_4 = ab_0_4 + t_req for every surviving node
	sp = s_req - c2c_7_11
	hisols = []
	h16_t, h20_t, h23x_t, h28_t = tab.H16_19[oi][b16], tab.H20_22[oi][b16], tab.H23X[oi][b16], tab.H28_31[oi][b16]
	h23_t, h1620_t = tab.H23_27[oi][b16], tab.H1620[oi][b16]
	for c16 in range(4):
		if not (m16 & (1 << c16)):
			continue
		if ref:
			pairs = []
			for t16 in h16_t[c16][y9_16]:
				ops += U_SLV_H16
				if ok20 & (1 << t16[3]):
					for t20 in h20_t[t16[3]][y9_20]:
						ops += U_SLV_H20
						pairs.append((t16, t20))
		else:
			ops += U_SLV_H1620_ROW
			pairs = h1620_t[c16][y9_16][y9_20]     # fused H16_19 x H20_22 row (Section 5.6)
		for t16, t20 in pairs:
			ops += 0 if ref else U_SLV_H1620
			if not (ok23 & (1 << t20[3])):
				continue
			h_0_6 = t16[0] | (t20[0] << 4)
			c7 = (c2c_0_6 + (h_0_6 ^ e1_0_6)) >> 7
			# SLV_H23X: the Q*_0 guard BC0[16..20] fixes h1[23..27] uniquely (Lemma H23X), so look it up directly.
			if ref:
				cands = []
				for t23 in h23_t[t20[3]][y9_23]:
					ops += U_SLV_H23
					if ok28 & (1 << t23[3]):
						s10_7 = c2c_7_11 + (t23[0] ^ e1_7_11) + c7
						sa_0_4 = ab_0_4 + (c2b_7_11 ^ (s10_7 & 0x1F))
						if (sa_0_4 & 0x1F) == y12_0_4_q:
							cands.append((t23, s10_7 >> 5, sa_0_4 >> 5))
			else:
				ops += U_SLV_H23X
				hx = (sp - c7) & 0x1F                 # = h1[23..27] ^ e1_7_11
				t23 = h23x_t[t20[3]][y9_23][hx ^ e1_7_11]
				if t23 is None:
					continue
				ops += U_SLV_H23M
				if not (ok28 & (1 << t23[3])):
					continue
				cands = ((t23, (c2c_7_11 + hx + c7) >> 5, c5),)  # s10_7 & 0x1F == s_req by construction
			for t23, c12, c5x in cands:
				for t28 in h28_t[t23[3]][y9_28]:
					ops += U_SLV_H28
					s10_12 = c2c_12_15 + (t28[0] ^ e1_12_15) + c12
					sa_5_8 = ab_5_8 + (c2b_12_15 ^ (s10_12 & 15)) + c5x
					hisols.append((
						(h_0_6 << 16) | (t23[0] << 23) | (t28[0] << 28),
						(t16[1] << 16) | (t20[1] << 20) | (t23[1] << 23) | (t28[1] << 28),
						(t16[2] << 4) | (t20[2] << 8) | (t23[2] << 11) | (t28[2] << 16),
						c16, s10_12 >> 4, sa_5_8 >> 4,
					))

	if not hisols:
		return ops, 0, []

	ops += U_SLV_LO_INIT
	p0 = (((y9 >> 0) & 15) << 4) | ((y4 >> 0) & 15)
	p1 = (((y9 >> 4) & 15) << 4) | ((y4 >> 4) & 15)
	p2 = (((y9 >> 8) & 15) << 4) | ((y4 >> 8) & 15)
	c0_in = tab.st16_to_4[oi][0][CE20]
	e1_16, e1_20, e1_24, e1_28 = (E1_STAR_ODD >> 16) & 15, (E1_STAR_ODD >> 20) & 15, (E1_STAR_ODD >> 24) & 15, (E1_STAR_ODD >> 28) & 15
	c2c_16, c2c_20, c2c_24, c2c_28 = (c2_c1 >> 16) & 15, (c2_c1 >> 20) & 15, (c2_c1 >> 24) & 15, (c2_c1 >> 28) & 15
	c2b_16, c2b_20, c2b_24, c2b_28 = (c2_b1 >> 16) & 15, (c2_b1 >> 20) & 15, (c2_b1 >> 24) & 15, (c2_b1 >> 28) & 15
	ab_9, ab_13, ab_17, ab_21 = (a_base >> 9) & 15, (a_base >> 13) & 15, (a_base >> 17) & 15, (a_base >> 21) & 15
	q9 = ((y12 >> 9) ^ 0xA) & 0xA
	q13 = ((y12 >> 13) ^ 0x0) & 0x8
	q17 = ((y12 >> 17) ^ 0x1) & 0x1
	q21 = ((y12 >> 21) ^ 0x5) & 0x5
	l0_row, l1_t, l2_t, l3_t = tab.L0[oi][c0_in][p0], tab.L1[oi], tab.L2[oi], tab.L3[oi]
	th, tau = THS[oi], TAUS[oi]
	leaves = 0
	roots = []

	def lo_walk(c16_in, c9_in, st16):
		# L0..L3 walk for carries (c16_in, c9_in); st16 = None keeps every st16 (memo). Returns (#steps, chains).
		n = 0
		ch = []
		for t0 in l0_row:
			n += 1
			if not (m4 & (1 << t0[3])):
				continue
			s10_0 = c2c_16 + (t0[0] ^ e1_16) + c16_in
			sa_0 = ab_9 + (c2b_16 ^ (s10_0 & 15)) + c9_in
			if (sa_0 & 0xA) != q9:
				continue
			cy1, ca1 = s10_0 >> 4, sa_0 >> 4
			for t1 in l1_t[t0[3]][p1]:
				n += 1
				if not (m8 & (1 << t1[3])):
					continue
				s10_1 = c2c_20 + (t1[0] ^ e1_20) + cy1
				sa_1 = ab_13 + (c2b_20 ^ (s10_1 & 15)) + ca1
				if (sa_1 & 0x8) != q13:
					continue
				cy2, ca2 = s10_1 >> 4, sa_1 >> 4
				for t2 in l2_t[t1[3]][p2]:
					n += 1
					if not (cg12_m & (1 << (t2[3] >> 1))):
						continue
					s10_2 = c2c_24 + (t2[0] ^ e1_24) + cy2
					sa_2 = ab_17 + (c2b_24 ^ (s10_2 & 15)) + ca2
					if (sa_2 & 0x1) != q17:
						continue
					cy3, ca3 = s10_2 >> 4, sa_2 >> 4
					for t3 in l3_t[t2[3]][p3]:
						n += 1
						if st16 is not None and t3[3] != st16:
							continue
						s10_3 = c2c_28 + (t3[0] ^ e1_28) + cy3
						sa_3 = ab_21 + (c2b_28 ^ (s10_3 & 15)) + ca3
						if (sa_3 & 0x5) == q21:
							ch.append((t3[3], t0, t1, t2, t3))
		return n, ch

	# ref=True: inherited per-hisol LO walk; else LO memo (5.5): one walk per (c16_in, c9_in) key, chains tagged t3[3].
	if not ref:
		ops += U_SLV_LO_MINIT
	memo = [None] * 8
	for h1_hi, g1_hi, e2_hi, st16_req, c16_in, c9_in in hisols:
		if ref:
			n, chains = lo_walk(c16_in, c9_in, st16_req)
			ops += n * U_SLV_LO_STEP
		else:
			ops += U_SLV_LO_HS
			k = (c16_in << 1) | c9_in
			if memo[k] is None:
				n, memo[k] = lo_walk(c16_in, c9_in, None)
				ops += U_SLV_LO_MEMO + n * U_SLV_LO_STEP + len(memo[k]) * U_SLV_LO_PUSH
			chains = memo[k]
		for st, t0, t1, t2, t3 in chains:
			if not ref:
				ops += U_SLV_LO_SCAN
				if st != st16_req:
					continue
				ops += U_SLV_LO_HIT
			ops += U_SLV_LEAF
			leaves += 1
			fh = h1_hi | t0[0] | (t1[0] << 4) | (t2[0] << 8) | (t3[0] << 12)
			fg = g1_hi | t0[1] | (t1[1] << 4) | (t2[1] << 8) | (t3[1] << 12)
			fe = e2_hi | (t0[2] << 20) | (t1[2] << 24) | (t2[2] << 28) | t3[2]
			h2 = ror(fh ^ fe, 8)
			if (((fg + h2) & M) ^ (((fg ^ th) + (h2 ^ B8)) & M)) == tau:
				ops += U_SLV_ROOT
				roots.append(fh)
	return ops, leaves, roots


def build_root_pair(ctx, c0_c1, y4):
	"""Build exact 62-vs-64-byte root-instance (t=0, flags=11) 128-bit half-collision pair."""
	# Root instance uses ROOT_FLAGS=11 in K3 and t=0 in K0!
	k3_a1 = rol(ctx['K3_d1'], 16) ^ ROOT_FLAGS
	w6_r = (k3_a1 - IV[3] - IV[7]) & M
	w7_r = (ctx['S3'] - k3_a1 - ctx['K3_b1']) & M
	k0_a1 = rol(ctx['K0_d1'], 16)  # t = 0
	w0_r = (k0_a1 - IV[0] - IV[4]) & M
	w1_r = (ctx['S0'] - k0_a1 - ctx['K0_b1']) & M

	w15 = (TGT_Y4_ODD - y4) & M
	assert (w15 >> 16) == 0
	d3_a1 = (X3_62 - ctx['D3_b1'] - w15) & M
	s14 = rol(ctx['D3_d1'], 16) ^ d3_a1
	s10 = (K2_C1 + s14) & M
	s6 = ror(K2_B1 ^ s10, 7)
	d0_c1 = (s10 + ctx['D0_d1']) & M
	d0_b1 = ror(ctx['S5'] ^ d0_c1, 12)
	x12 = rol(c0_c1, 16) ^ ctx['C0_a1']
	d1_c1 = (X11 - x12) & M
	d1_d1 = (d1_c1 - ctx['S11']) & M
	x1 = rol(x12, 8) ^ d1_d1
	d1_a1 = rol(d1_d1, 16) ^ ctx['S12']
	d1_b1 = ror(s6 ^ d1_c1, 12)
	w10 = (d1_a1 - ctx['S1'] - s6) & M
	w11 = (x1 - d1_a1 - d1_b1) & M
	s2 = rol(s14, 8) ^ K2_D1
	w5 = (s2 - K2_A1 - K2_B1) & M
	w12 = (ctx['D2_a1'] - s2 - ctx['S7']) & M
	w9 = (ctx['X0'] - ctx['D0_a1'] - d0_b1) & M
	w14 = (d3_a1 - ctx['S3'] - ctx['S4']) & M

	mA = [w0_r, w1_r, ctx['w2'], ctx['w3'], W4_62, w5, w6_r, w7_r,
			W8_CONST, w9, w10, w11, w12, W13, w14, w15]
	mB = list(mA)
	mB[4] = W4B_62
	mB[5] = (w5 - 2) & M
	return struct.pack('<16I', *mA)[:LEN_A], struct.pack('<16I', *mB)[:LEN_B]


def walk_context(seed_bytes, wr=0, cr=CREDIT, verify_all=True, tgt47_list=(0xE, 0xF)):
	"""Execute one complete Gen-5 Nuclear context with exact audited word-RAM metering & halts."""
	tab = get_tables()
	obs = {
		'c0_lanes': 0, 'live': 0, 'y9_calls': 0, 'y9_hits': 0, 'y9_hi': 0,
		'mback': 0, 'solver_calls': 0, 'leaves': 0, 'roots': 0,
		'units': U_CTX_FIXED, 'wvar_units': 0, 'solver_units': 0,
		'skipped_pass': 0, 'checks': 0, 'mismatches': 0, 'halted': 0,
	}
	if wr > WB:
		obs['halted'] = 1
		return None, None, obs, wr

	raw = hashlib.shake_256(seed_bytes).digest(24)
	k0_c1, k1_c1, k3_b1, x13, x2, d3_d1 = struct.unpack('<6I', raw)

	# X8 = 0 exact context setup
	d2_b1 = rol(X7, 7)
	d2_c1 = (-x13) & M
	d2_d1 = rol(x13, 8) ^ x2
	d2_a1 = (x2 - d2_b1 - W13) & M
	s8 = (d2_c1 - d2_d1) & M
	s13 = rol(d2_d1, 16) ^ d2_a1
	s7 = rol(d2_b1, 12) ^ d2_c1
	s12 = (s8 - k0_c1) & M
	k0_d1 = (k0_c1 - IV[0]) & M
	k0_b1 = ror(IV[4] ^ k0_c1, 12)
	s0 = rol(s12, 8) ^ k0_d1
	s4 = ror(k0_b1 ^ s8, 7)
	k1_b1 = ror(IV[5] ^ k1_c1, 12)
	s9 = (k1_c1 + s13) & M
	s5 = ror(k1_b1 ^ s9, 7)
	k1_d1 = (k1_c1 - IV[1]) & M
	k1_a1 = rol(k1_d1, 16)
	w2 = (k1_a1 - IV[1] - IV[5]) & M
	s1 = rol(s13, 8) ^ k1_d1
	w3 = (s1 - k1_a1 - k1_b1) & M
	k3_c1 = rol(k3_b1, 12) ^ IV[7]
	s11 = rol(s7, 7) ^ k3_b1
	s15 = (s11 - k3_c1) & M
	k3_d1 = (k3_c1 - IV[3]) & M
	k3_a1 = rol(k3_d1, 16) ^ FLAGS
	w6 = (k3_a1 - IV[3] - IV[7]) & M
	s3 = rol(s15, 8) ^ k3_d1
	w7 = (s3 - k3_a1 - k3_b1) & M
	d0_a1 = (s0 + s5 + W8_CONST) & M
	d0_d1 = ror(s15 ^ d0_a1, 16)
	x0 = rol(X15, 8) ^ d0_d1
	k0_base = (x0 + w2 + w6) & M

	# 7-lane D3_BATCH_7 scan (bounded deterministically by D3_MAX_BATCHES = 32!)
	found_d3 = False
	x14 = x9 = d3_b1 = x4 = k0 = 0
	for _ in range(32):
		obs['wvar_units'] += U_D3_BATCH_7
		for j in range(7):
			cand = (d3_d1 + j * 0x9E3779B9) & M
			c1 = (s9 + cand) & M
			tx14 = ror(cand ^ X3_62, 8)
			tx9 = (c1 + tx14) & M
			tb1 = ror(s4 ^ c1, 12)
			tx4 = ror(tb1 ^ tx9, 7)
			tk0 = (k0_base + tx4) & M
			if (tk0 & 0x78) == 0:
				d3_d1, x14, x9, d3_b1, x4, k0 = cand, tx14, tx9, tb1, tx4, tk0
				found_d3 = True
				break
		if found_d3:
			break
		d3_d1 = (d3_d1 + 7 * 0x9E3779B9) & M

	if not found_d3:
		obs['units'] += obs['wvar_units']
		return None, None, obs, wr + obs['wvar_units']

	c0_a1 = (x0 + x4 + w2) & M
	c8 = (k0 >> 7) & 1
	mid4_bit0 = c8 ^ ((x4 >> 19) & 1)
	ctx = {
		'K0_d1': k0_d1, 'K0_b1': k0_b1, 'K3_d1': k3_d1, 'K3_b1': k3_b1,
		'S0': s0, 'S1': s1, 'S3': s3, 'S4': s4, 'S5': s5, 'S7': s7, 'S11': s11, 'S12': s12,
		'D0_a1': d0_a1, 'D0_d1': d0_d1, 'D2_a1': d2_a1, 'D3_b1': d3_b1, 'D3_d1': d3_d1,
		'X0': x0, 'C0_a1': c0_a1, 'w2': w2, 'w3': w3,
	}

	mhi_sub = (0, 7, 0, 7)
	v_y0 = v_c11 = 0
	b7_mid4_sh19 = [0] * 4
	for g in range(4):
		mhi = mhi_sub[g]
		s8_v = ((k0 >> 8) & 7) + (mhi ^ ((x4 >> 20) & 7)) + c8
		v_y0 |= (s8_v & 7) << (9 * g)
		v_c11 |= (s8_v >> 3) << (9 * g)
		b7_mid4_sh19[g] = bcast7((mid4_bit0 | (mhi << 1)) << 19)

	p28_y0_810, p28_c11 = bcast7(v_y0), bcast7(v_c11)
	b28_x4_12, b28_x4_15, b28_x4_23 = bcast28((x4 >> 12) & 7), bcast28((x4 >> 15) & 15), bcast28((x4 >> 23) & 15)
	b28_k0_02, b28_k0_11 = bcast28(k0 & 7), bcast28((k0 >> 11) & 15)
	b28_k0_37_b17 = bcast28(((k0 >> 3) & 31) + (c8 << 4))
	b7_x4, b7_k0 = bcast7(x4), bcast7(k0)
	R, mem = dict(k0=k0, x4=x4, bx4=b7_x4, k011=b28_k0_11, c11=p28_c11, P28=p28_y0_810, X412=b28_x4_12,
		K002=b28_k0_02, K037=b28_k0_37_b17), {}
	_x(P_CTX, R, mem)  # CTX_SETUP_POST +36 (4.8)
	R = dict(KC11=R['KC11'], X423=b28_x4_23, X415=b28_x4_15)
	b7_kd3y4 = bcast7((X3_62 - d3_b1 - TGT_Y4_ODD + 0x38880000) & M)
	b7_rd3d1 = bcast7(rol(d3_d1, 16))
	b7_k2d0 = bcast7((K2_C1 + d0_d1) & M)
	b7_k2d0x15 = bcast7((K2_C1 + d0_d1 + X15) & M)
	b7_s5, b7_c0a1 = bcast7(s5), bcast7(c0_a1)
	b7_kd1_p = bcast7((1 << 32) + ((X11 - s11) & M))
	b7_s12, b7_w3, b7_x13, b7_x9 = bcast7(s12), bcast7(w3), bcast7(x13), bcast7(x9)
	b7_y1guard = bcast7((1 << 32) + ((-s1) & M))

	a_c = a_x = b_c = b_x = 0
	a_e = b_e = B7_ALL32
	first_live = None
	cr_rem = cr

	def run_y9(in_c0, in_x, in_e):
		lane_mask = sum(1 << j for j in range(7) if not (in_e >> (36 * j)) & 1)
		nonlocal cr_rem
		obs['wvar_units'] += U_Y9_7LANE + U_Y9_OCC
		obs['y9_calls'] += 1
		obs['live'] += lane_mask.bit_count()
		in_y4lo17 = (in_x >> 7) & B7_1FFFF
		d3_a1 = b7_kd3y4 + in_y4lo17
		s14_v = b7_rd3d1 ^ d3_a1
		s10_v = B7_K2C1 + s14_v
		s6_v = pror7(B7_K2B1 ^ s10_v, 7, B7_1FFFFFF, B7_7F)
		d0_c1_v = b7_k2d0 + s14_v
		x10_v = b7_k2d0x15 + s14_v
		d0_b1_v = pror7(b7_s5 ^ d0_c1_v, 12, B7_FFFFF, B7_FFF)
		x5_v = pror7(d0_b1_v ^ x10_v, 7, B7_1FFFFFF, B7_7F)
		x12_v = b7_c0a1 ^ pror7(in_c0, 16, B7_FFFF, B7_FFFF)
		d1_d1_v = b7_kd1_p - x12_v
		x1_v = pror7(x12_v, 24, B7_FF, B7_FFFFFF) ^ d1_d1_v
		d1_a1_v = pror7(d1_d1_v, 16, B7_FFFF, B7_FFFF) ^ b7_s12
		c1_a1_v = x1_v + x5_v + b7_w3
		c1_d1_v = pror7(b7_x13 ^ c1_a1_v, 16, B7_FFFF, B7_FFFF)
		c1_c1_v = b7_x9 + c1_d1_v
		c1_b1_v = pror7(x5_v ^ c1_c1_v, 12, B7_FFFFF, B7_FFF)
		y1_v = c1_a1_v + c1_b1_v + d1_a1_v + b7_y1guard - s6_v
		y13_v = pror7(c1_d1_v ^ y1_v, 8, B7_FFFFFF, B7_FF)
		y9_v = c1_c1_v + y13_v
		e1_v = (y9_v ^ (y9_v >> 1)) & B7_0E009000
		e2_v = (in_y4lo17 ^ y9_v) & B7_4000
		err_v = (e1_v | e2_v) ^ B7_08005000
		# Y9_OCC (4.6): OR err,err,E
		hit_v = (B7_BIT32 - (err_v | in_e)) & B7_BIT32
		if verify_all:
			obs['checks'] += 1
			if hit_v != (((B7_BIT32 - err_v) & B7_BIT32) & ~(in_e << 1) & M256):
				obs['mismatches'] += 1

		if verify_all:
			for j in range(7):
				if not ((lane_mask >> j) & 1):
					continue
				obs['checks'] += 1
				if ((y1_v >> (36 * j + 35)) & 1) != 0:
					obs['mismatches'] += 1
				sc_c0 = (in_c0 >> (36 * j)) & M
				sc_y4lo17 = (in_y4lo17 >> (36 * j)) & 0x1FFFF
				sc_b1 = ror(x4 ^ sc_c0, 12)
				sc_y12 = ror(sc_c0 ^ ((k0 + sc_b1) & M), 8)
				sc_y4 = ror(sc_b1 ^ ((sc_c0 + sc_y12) & M), 7)
				if (0x38880000 | sc_y4lo17) != sc_y4:
					obs['mismatches'] += 1
				sc_w15 = (TGT_Y4_ODD - sc_y4) & M
				sc_d3a1 = (X3_62 - d3_b1 - sc_w15) & M
				sc_s14 = rol(d3_d1, 16) ^ sc_d3a1
				sc_s10 = (K2_C1 + sc_s14) & M
				sc_s6 = ror(K2_B1 ^ sc_s10, 7)
				sc_d0c1 = (sc_s10 + d0_d1) & M
				sc_x10 = (sc_d0c1 + X15) & M
				sc_d0b1 = ror(s5 ^ sc_d0c1, 12)
				sc_x5 = ror(sc_d0b1 ^ sc_x10, 7)
				sc_x12 = rol(sc_c0, 16) ^ c0_a1
				sc_d1d1 = (X11 - sc_x12 - s11) & M
				sc_x1 = rol(sc_x12, 8) ^ sc_d1d1
				sc_d1a1 = rol(sc_d1d1, 16) ^ s12
				sc_w10 = (sc_d1a1 - s1 - sc_s6) & M
				sc_c1a1 = (sc_x1 + sc_x5 + w3) & M
				sc_c1d1 = ror(x13 ^ sc_c1a1, 16)
				sc_c1c1 = (x9 + sc_c1d1) & M
				sc_c1b1 = ror(sc_x5 ^ sc_c1c1, 12)
				sc_y1 = (sc_c1a1 + sc_c1b1 + sc_w10) & M
				sc_y9 = (sc_c1c1 + ror(sc_c1d1 ^ sc_y1, 8)) & M
				if sc_y9 != ((y9_v >> (36 * j)) & M):
					obs['mismatches'] += 1

		if hit_v == 0:
			return
		for j in range(7):
			if not (((lane_mask >> j) & 1) and ((hit_v >> (36 * j + 32)) & 1)):
				continue
			obs['wvar_units'] += U_Y9_HIT_EXTRACT
			obs['y9_hits'] += 1
			y9 = (y9_v >> (36 * j)) & M
			y4lo17 = (in_y4lo17 >> (36 * j)) & 0x1FFFF
			b16 = y4lo17 >> 16
			y4 = 0x38880000 | y4lo17
			hi_n = (tab.Y9_HI_ST16[y9 >> 16] >> (b16 * 4)) & 0xF
			if not hi_n:
				if verify_all and (ref_mback_alive(tab, 0, y4, y9) or ref_mback_alive(tab, 1, y4, y9)):
					obs['skipped_pass'] += 1
				continue
			obs['y9_hi'] += 1
			alv = []
			for oi in (0, 1):
				id16 = (hi_n >> (oi * 2)) & 3
				if not id16:
					continue
				obs['wvar_units'] += U_M_BACK_WIN
				cg12 = tab.M12_15[oi][b16][id16 - 1][(((y9 >> 12) & 15) << 4) | ((y4 >> 12) & 15)]
				if not cg12:
					continue
				obs['wvar_units'] += U_M_BACK_WIN
				m8 = tab.M08_11[oi][cg12][(((y9 >> 8) & 15) << 4) | ((y4 >> 8) & 15)]
				if not m8:
					continue
				obs['wvar_units'] += U_M_BACK_WIN
				m4 = tab.M04_07[oi][m8][(((y9 >> 4) & 15) << 4) | ((y4 >> 4) & 15)]
				if not m4:
					continue
				obs['wvar_units'] += U_M_BACK_WIN
				if not tab.M00_03[oi][m4][(((y9 >> 0) & 15) << 4) | ((y4 >> 0) & 15)]:
					continue
				alv.append((oi, id16, cg12, m8, m4))
			if not alv:
				if verify_all and (ref_mback_alive(tab, 0, y4, y9) or ref_mback_alive(tab, 1, y4, y9)):
					obs['skipped_pass'] += 1
				continue
			obs['mback'] += 1
			if cr_rem < CM_MAX:
				obs['halted'] = 2
				return
			obs['solver_calls'] += 1
			sc_c0 = (in_c0 >> (36 * j)) & M
			sc_w15 = (TGT_Y4_ODD - y4) & M
			sc_b1 = ror(x4 ^ sc_c0, 12)
			sc_y0 = (k0 + sc_b1) & M
			sc_y12 = ror(sc_c0 ^ sc_y0, 8)
			sc_d3a1 = (X3_62 - d3_b1 - sc_w15) & M
			sc_s14 = rol(d3_d1, 16) ^ sc_d3a1
			sc_s10 = (K2_C1 + sc_s14) & M
			sc_s6 = ror(K2_B1 ^ sc_s10, 7)
			sc_d0c1 = (sc_s10 + d0_d1) & M
			sc_x10 = (sc_d0c1 + X15) & M
			sc_d0b1 = ror(s5 ^ sc_d0c1, 12)
			sc_x5 = ror(sc_d0b1 ^ sc_x10, 7)
			sc_x12 = rol(sc_c0, 16) ^ c0_a1
			sc_d1c1 = (X11 - sc_x12) & M
			sc_d1d1 = (sc_d1c1 - s11) & M
			sc_x1 = rol(sc_x12, 8) ^ sc_d1d1
			sc_d1a1 = rol(sc_d1d1, 16) ^ s12
			sc_w10 = (sc_d1a1 - s1 - sc_s6) & M
			sc_c1a1 = (sc_x1 + sc_x5 + w3) & M
			sc_c1d1 = ror(x13 ^ sc_c1a1, 16)
			sc_c1c1 = (x9 + sc_c1d1) & M
			sc_c1b1 = ror(sc_x5 ^ sc_c1c1, 12)
			sc_y1 = (sc_c1a1 + sc_c1b1 + sc_w10) & M
			sc_s2 = rol(sc_s14, 8) ^ K2_D1
			sc_w12 = (d2_a1 - sc_s2 - s7) & M
			sc_d1b1 = ror(sc_s6 ^ sc_d1c1, 12)
			sc_x6 = ror(sc_d1b1 ^ X11, 7)
			sc_c2a1 = (x2 + sc_x6 + w7) & M
			sc_c2d1 = ror(x14 ^ sc_c2a1, 16)
			sc_c2c1 = (sc_x10 + sc_c2d1) & M
			sc_c2b1 = ror(sc_x6 ^ sc_c2c1, 12)
			sc_a_base = (sc_y1 + sc_w12) & M

			pass_slv = U_SLV_LAZY_SETUP + U_SLV_RET
			for oi, id16, cg12, m8, m4 in alv:
				s_ops, s_lf, s_rts = solve_hifirst_q0(
					tab, oi, b16, y4, y9, sc_c2c1, sc_c2b1, sc_a_base, sc_y12,
					tab.ST16_MASKS[oi][b16][id16], cg12, m8, m4,
				)
				if verify_all:
					# reference check against the inherited solver (not charged)
					_r_ops, _r_lf, _r_rts = solve_hifirst_q0(
						tab, oi, b16, y4, y9, sc_c2c1, sc_c2b1, sc_a_base, sc_y12,
						tab.ST16_MASKS[oi][b16][id16], cg12, m8, m4, ref=True,
					)
					obs['checks'] += 1
					if (_r_lf, _r_rts) != (s_lf, s_rts):
						obs['mismatches'] += 1
				pass_slv += s_ops
				obs['leaves'] += s_lf
				obs['roots'] += len(s_rts)
			assert pass_slv <= CM_MAX
			obs['solver_units'] += pass_slv
			cr_rem -= pass_slv

	lo_7_10_base = ((x4 >> 7) ^ (TGT_HI16 >> 4)) & 0xF
	for tgt47 in tgt47_list:
		lo_7_10 = lo_7_10_base ^ tgt47
		lo7, lo_8_10 = lo_7_10 & 1, (lo_7_10 >> 1) & 7
		for lo11 in (0, 1):
			lo_hi5 = lo_7_10 | (lo11 << 4)
			tgt_hi5_val = tgt47 | ((((x4 >> 11) ^ (TGT_HI16 >> 8) ^ lo11) & 1) << 4)
			r_tgt5 = bcast28(tgt_hi5_val)
			y12_02 = bcast28(lo_8_10) ^ p28_y0_810
			s8_v = R_LO02 + y12_02
			y8_02 = s8_v & B28_M7
			c3_y8 = (s8_v >> 3) & B28_M1
			b1_02 = B28_TGT02 ^ y8_02
			c0_1214 = b1_02 ^ b28_x4_12
			s0_v = b28_k0_02 + b1_02
			y0_02 = s0_v & B28_M7
			c3_y0 = (s0_v >> 3) & B28_M1
			y12_2426_sh1 = (R_LO02 ^ y0_02) << 1
			d1_1114 = bcast28(lo11) | (c0_1214 << 1)
			b7_lo5 = bcast7(lo_hi5 << 7)
			base_lo = L02 | b7_lo5
			b7_base_g = [
				base_lo | b7_mid4_sh19[g] | (((c0_1214 >> (9 * g)) & B7_7) << 12)
				for g in range(4)
			]
			b7_x4_lo12_sh20 = (base_lo ^ (b7_x4 & B7_FFF)) << 20
			# reference slab values (verify_all checks the P_SLAB outputs against them)
			b7_t_slab = b7_x4_lo12_sh20 ^ (b7_x4_lo12_sh20 >> 32)
			b1_base = ((x4 >> 3) ^ (lo_hi5 << 4)) & 0x1FF
			yp_const = ((tgt_hi5_val >> 4) & 1) ^ lo7
			k0_23 = (k0 >> 23) & 0x1FF

			_x(P_SLAB, R, mem)  # self-contained SLAB_HOIST (98, 4.8)
			R = {k: R[k] for k in LOOP}
			bgs = (R['bg0'], R['bg1'], R['bg2'], R['bg3'])
			if verify_all:
				obs['checks'] += 1
				if bgs != (b7_base_g[0], b7_base_g[1], b7_base_g[2] | IMM['B7_8'], b7_base_g[3] | IMM['B7_8']) or R['Tslab'] != b7_t_slab \
						or R['D1114'] != d1_1114 or R['R5m'] != r_tgt5 + IMM['B28_31']:
					obs['mismatches'] += 1
			for la in range(0, 16, 2):
				lb = la ^ 1
				b1a = b1_base ^ la
				b1b = b1a ^ 1
				t4a = (TGT_HI16 ^ b1a) & 0xF
				t4b = t4a ^ 1
				ypa = yp_const ^ (((k0_23 + b1a) >> 8) & 1)
				ypb = yp_const ^ (((k0_23 + b1b) >> 8) & 1)
				r_tgt4 = bcast7(t4a | (t4a << 9) | (t4b << 18) | (t4b << 27))
				r_lo36 = bcast7(la | (la << 9) | (lb << 18) | (lb << 27))
				r_d1_37 = bcast7((la | (lo7 << 4)) | ((la | (lo7 << 4)) << 9) | ((lb | (lo7 << 4)) << 18) | ((lb | (lo7 << 4)) << 27))
				r_sc = bcast7(ypa | ((1 + ypa) << 9) | (ypb << 18) | ((1 + ypb) << 27))
				y12_p = y12_2426_sh1 + r_sc
				c0_2326 = (r_tgt4 + B28_16 - y12_p) & B28_MF
				c27 = ((c0_2326 + y12_p) >> 4) & B28_M1
				b1_1114 = b28_x4_23 ^ c0_2326
				y0_1114 = (b28_k0_11 + b1_1114 + p28_c11) & B28_MF
				y12_36 = d1_1114 ^ y0_1114
				y8_36 = (r_lo36 + y12_36 + c3_y8) & B28_MF
				b1_36 = B28_TGT36 ^ y8_36
				c0_1518 = b1_36 ^ b28_x4_15
				y0_37 = (b28_k0_37_b17 + b1_36 + c3_y0) & B28_M1F
				y12_2731 = r_d1_37 ^ y0_37
				c0_2731 = (r_tgt5 + B28_32 - y12_2731 - c27) & B28_M1F
				w_b = c0_2326 | (c0_2731 << 4)
				b7_la = bcast7(la << 3); b7_lb = bcast7(lb << 3)
				b7_tlo_a = b7_t_slab ^ (b7_la << 20)
				# reference packing of (c0_1518, w_b) into v02/v13 (7.1)
				v02 = (c0_1518 & B7_V02_C) | ((w_b & B7_V02_W) << 8)
				v13 = ((c0_1518 & B7_V13_C) >> 8) | (w_b & B7_V13_W)
				_x(P_INNER[:-4], R, mem)  # INNER_28 body (4.8); the 4-op loop tail runs after the groups
				if verify_all:
					obs['checks'] += 1
					if (R['v02'], R['v13'], R['tloa'], R['LA3']) != (v02, v13, b7_tlo_a, b7_la):
						obs['mismatches'] += 1
				v02, v13 = R['v02'], R['v13']

				for g in range(4):
					obs['c0_lanes'] += 7
					b7_lo36 = b7_la if g < 2 else b7_lb  # reference only
					b7_tlo = R['tloa'] if g < 2 else R['tlob']
					# C0_EVAL_7 (25 ops, 7.1/4.6): ext (2), h_v (1), c0c1 (1), c0b1 = ((h_v ^ x4) >> 12) ^ tlo (3)
					if g == 0:
						ext = (v02 & B7_EXT0) << 15
					elif g == 1:
						ext = (v13 & B7_EXT1) << 14
					elif g == 2:
						ext = (v02 >> 3) & B7_EXT23
					else:
						ext = (v13 >> 4) & B7_EXT23
					h_v = bgs[g] | ext  # 4.8: groups 2, 3 carry the lb bit 3 in bg2/bg3, tlob cancels it
					c0c1 = h_v | R['LA3']
					c0b1 = ((h_v ^ b7_x4) >> 12) ^ b7_tlo
					if verify_all:
						# reference check against the inherited 31-op formulas (not charged)
						_sa, _sb = ((15, 23), (6, 14), (-3, 5), (-12, -4))[g]
						_pa = c0_1518 & B7_F_S[g]; _pb = w_b & B7_1FF_S[g]
						_pa = (_pa << _sa) if _sa >= 0 else (_pa >> -_sa)
						_pb = (_pb << _sb) if _sb >= 0 else (_pb >> -_sb)
						_c0 = b7_base_g[g] | b7_lo36 | _pa | _pb
						_tl = b7_x4_lo12_sh20 ^ ((b7_la if g < 2 else b7_lb) << 20)
						if _c0 != c0c1 or c0b1 != ((((_c0 ^ b7_x4) >> 12) & B7_FFFFF) | _tl):
							obs['mismatches'] += 1
					y0_v = b7_k0 + c0b1
					u_v = c0c1 ^ y0_v
					y12_v = ((u_v >> 8) & B7_FFFFFF) | ((u_v & B7_FF) << 24)
					y8_v = c0c1 + y12_v
					x_v = c0b1 ^ y8_v
					z_v = x_v + B7_3F14_SH7
					err_hi = (z_v & B7_FF80007F) ^ B7_4480001C
					err_p = (x_v ^ (x_v >> 8)) & B7_800
					pass_v = (B7_BIT32 - (err_hi | err_p)) & B7_BIT32

					if verify_all:
						for j in range(7):
							obs['checks'] += 1
							sc_c0 = (c0c1 >> (36 * j)) & M
							sc_b1 = ror(x4 ^ sc_c0, 12)
							sc_y12 = ror(sc_c0 ^ ((k0 + sc_b1) & M), 8)
							sc_y4 = ror(sc_b1 ^ ((sc_c0 + sc_y12) & M), 7)
							tru = (((TGT_Y4_ODD - sc_y4) & M) >> 16 == 0) and ((((sc_y4 >> 4) ^ (sc_y4 >> 12)) & 1) == 0)
							fst = ((pass_v >> (36 * j + 32)) & 1) == 1
							if tru != fst:
								obs['mismatches'] += 1
					# 4.6: MRG_A on pass = 0 changes nothing (fixed charge)
					if pass_v == 0:
						continue
					# MRG_A (10 ops, 4.7): L = pass - (pass >> 32), F = L & A_e, A |= (c, x) & F, A_e ^= F, CMP L,F
					l_v = pass_v - (pass_v >> 32)
					m = sum(1 << j for j in range(7) if (pass_v >> (36 * j + 32)) & 1)   # bookkeeping only
					if verify_all and l_v != tab.TBL_C0_MASK[m]:
						obs['mismatches'] += 1
					if first_live is None:
						j0 = (m & -m).bit_length() - 1
						first_live = ((c0c1 >> (36 * j0)) & M, 0x38880000 | (((x_v >> (36 * j0 + 7)) & 0x1FFFF)))
					f_v = l_v & a_e
					a_c |= c0c1 & f_v; a_x |= x_v & f_v
					a_e ^= f_v
					r_v = l_v ^ f_v
					if r_v == 0:
						continue
					# MRG_B (9 ops): same placement into buffer B
					obs['wvar_units'] += U_MRG_B
					g_v = r_v & b_e
					b_c |= c0c1 & g_v; b_x |= x_v & g_v
					b_e ^= g_v
					r2_v = r_v ^ g_v
					if r2_v == 0:
						continue
					# MRG_FLUSH: Y9_7LANE on A (+1 Y9_OCC); A <- B (role swap); B <- (c, x) & R2, B_e = ALL ^ R2 (4 ops)
					run_y9(a_c, a_x, a_e)
					if obs['halted']:
						obs['units'] += obs['wvar_units']
						return None, None, obs, wr + obs['wvar_units']
					obs['wvar_units'] += U_MRG_RESET
					a_c, a_x, a_e = b_c, b_x, b_e
					b_c, b_x, b_e = c0c1 & r2_v, x_v & r2_v, B7_ALL32 ^ r2_v
				_x(P_INNER[-4:], R, mem)  # INNER_28 loop tail: DL, LA3 += step; CMP LA3, L3END; BR
				R = {k: R[k] for k in LOOP}
			_x(P_STAIL, R, mem)  # slab loop tail: LD S; CMP S, 4; BR

	for _c, _xx, _e in ((a_c, a_x, a_e), (b_c, b_x, b_e)):
		if _e != B7_ALL32 and not obs['halted']:
			run_y9(_c, _xx, _e)
	obs['units'] += obs['wvar_units']
	assert obs['wvar_units'] <= W_CTX_CAP
	if first_live is None:
		return None, None, obs, wr + obs['wvar_units']
	pa, pb = build_root_pair(ctx, first_live[0], first_live[1])
	return pa, pb, obs, wr + obs['wvar_units']


def trial(seed_bytes, trial_id):
	pa, pb, obs, _ = walk_context(seed_bytes, wr=0, cr=CREDIT, verify_all=True)
	if pa is None:
		# Rare fallback if 32 D3 batches miss (~8e-6): advance deterministic sub-seed
		pa, pb, obs, _ = walk_context(seed_bytes + b'\x01', wr=0, cr=CREDIT, verify_all=True)
	return pa, pb, obs


# EXACT ARBITRARY-PRECISION COUNTERS & SELF-TEST (--selftest)
def _pats(X, d):
	w = (X - d) & M
	if (w & 1) or ((w >> 1) & ~X):
		return ()
	b = w >> 1
	return (b, b | 0x80000000) if (X & 0x80000000) else (b,)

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
		t = [0, 0, 0, 0]; y11 = (y11_v >> i) & 1
		xs = ((qc >> i) & 1,) if (bc >> i) & 1 else (0, 1)
		zs = ((pd >> i) & 1,) if (r8 >> i) & 1 else (0, 1)
		ht, nd = (tau >> i) & 1, (need >> i) & 1
		he, ep = (eps >> i) & 1, (pc >> i) & 1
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


def exact_pinned_om_counts(oi):
	"""Exact 128-bit count of (Y4, Y9, h1) at pinned OM_STAR over all 2^32 Y4."""
	psi, tau = PSIS[oi], TAUS[oi]
	Psi = rol(psi, 12)
	A, E = ETA, EPS0
	B8_v = ror(A ^ E, 8)
	AE, X, AnE = A | E, A & E, A & ~E
	ok = [[0] * 4 for _ in range(33)]
	for st in range(4):
		ok[32][st] = 1
	for i in range(31, -1, -1):
		o0, o1, ps, ep = bit(OM_STAR, i), bit(OM_STAR_P, i), bit(psi, i), bit(E, i)
		for st in range(4):
			c0, c1 = st & 1, st >> 1
			if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep:
				continue
			for f in (0, 1):
				if ok[i + 1][((o0 + f + c0) >> 1) | (((o1 + (f ^ ps) + c1) >> 1) << 1)]:
					ok[i][st] = 1
	dp_k = {(0, 0, 0, 0): 1}
	for i in range(32):
		ndp = {}
		o0, o1, ps, ep, ai = bit(OM_STAR, i), bit(OM_STAR_P, i), bit(psi, i), bit(E, i), bit(A, i)
		for (st, km, f0, f24), w in dp_k.items():
			c0, c1 = st & 1, st >> 1
			if (o0 ^ o1 ^ ps ^ c0 ^ c1) != ep:
				continue
			for f in (0, 1):
				s0, s1 = o0 + f + c0, o1 + (f ^ ps) + c1
				nst = (s0 >> 1) | ((s1 >> 1) << 1)
				if not ok[i + 1][nst]:
					continue
				key = (nst, km | (((s0 & 1) << i) if ai else 0), f if i == 0 else f0, f if i == 24 else f24)
				ndp[key] = ndp.get(key, 0) + w
		dp_k = ndp
	kcnt = {}
	f_par_set = set()
	for (_, km, f0, f24), w in dp_k.items():
		kcnt[km] = kcnt.get(km, 0) + w
		f_par_set.add(f0 ^ f24)
	assert len(f_par_set) == 1
	f_par = next(iter(f_par_set))
	by_ne = {}
	for k, c in kcnt.items():
		by_ne.setdefault(k & AnE, []).append((k & X, c))
	D1 = {}
	for ph in _submasks(A):
		d = (A - 2 * ph) & M
		if d in D1:
			D1[d][0].append(ph)
		else:
			pgs = _pats(Psi, d)
			if pgs:
				D1[d] = ([ph], pgs)
	# per-bit carry-DP transition tables
	tr_bit = []
	for i in range(32):
		hp = bit(Psi, i); ha = bit(AE, (i + 8) & 31); ht = bit(tau, i)
		tb = []
		for code in range(8):
			xf, zf, pf = (code >> 2) & 1, (code >> 1) & 1, code & 1
			xs = (xf,) if hp else (0, 1)
			zs = (zf,) if ha else (0, 1)
			m = [0, 0, 0, 0]
			for ca in (0, 1):
				for xv in xs:
					for zv in zs:
						ss = xv + zv + ca
						if not ht or ((ss & 1) == pf):
							m[ca * 2 + (ss >> 1)] += 1
			tb.append(tuple(m))
		tr_bit.append((hp, ha, ht, tb))
	gc = {}
	tot = 0
	y4_4_12_ok = True
	for d1, (phs, pgs) in D1.items():
		D3 = [(pb, pt) for pt in _submasks(tau) for pb in _pats(B8_v, ((tau - 2 * pt) - d1) & M)]
		if not D3:
			continue
		for ph in phs:
			for pb, pt in D3:
				kb = rol(pb, 8)
				lst = by_ne.get((ph ^ kb) & AnE)
				if not lst:
					continue
				for pg in pgs:
					if (bit(pg, 4) ^ bit(pg, 12) ^ f_par) != 0:
						y4_4_12_ok = False
					for kx, cnt in lst:
						kf = kb | ((ph ^ kx) & X)
						key = (pg, kf, pt)
						gv = gc.get(key)
						if gv is None:
							s0, s1 = 1, 0
							kf_r = ror(kf, 8)
							for i in range(32):
								hp, ha, ht, tb = tr_bit[i]
								a00, a01, a10, a11 = tb[(((pg >> i) & hp) << 2) | (((kf_r >> i) & ha) << 1) | ((pt >> i) & ht)]
								s0, s1 = s0 * a00 + s1 * a10, s0 * a01 + s1 * a11
							gv = s0 + s1
							gc[key] = gv
						tot += cnt * gv
	return sum(kcnt.values()), tot, y4_4_12_ok


def _sample_planted_root(tab, oi, seed_i):
	"""Fast deterministic planted 32-bit E3+Q*_0 root via alive Y9_HI_ST16 + M_BACK + exact E3."""
	rw = struct.unpack('<12I', hashlib.shake_256(b'g5p_%d_%d' % (oi, seed_i)).digest(48))
	y4 = 0x3888C0EC + (rw[0] & 0xFFFF)
	if ((y4 >> 4) ^ (y4 >> 12)) & 1:
		y4 ^= 16
	b16 = (y4 >> 16) & 1
	sh = (b16 * 2 + oi) * 2
	alive_hi = [h for h in range(65536) if (tab.Y9_HI_ST16[h] >> sh) & 3]
	th, tau = THS[oi], TAUS[oi]
	y4_n = [(y4 >> (4 * w)) & 15 for w in range(4)]
	c0_in = tab.st16_to_4[oi][0][CE20]
	for attempt in range(4096):
		y9_hi = alive_hi[(rw[1] + attempt * 997) % len(alive_hi)]
		id16 = (tab.Y9_HI_ST16[y9_hi] >> sh) & 3
		y9_lo = ((rw[2] + attempt * 0x9E37) & 0xFFFF)
		# match Y9_FAST+B14 (y9[14] = y4[14]^1)
		y9_lo = (y9_lo & ~0x4000) | ((y4 ^ 0x4000) & 0x4000)
		p3 = (((y9_lo >> 12) & 15) << 4) | y4_n[3]
		cg12 = tab.M12_15[oi][b16][id16 - 1][p3]
		if not cg12:
			continue
		p2 = (((y9_lo >> 8) & 15) << 4) | y4_n[2]
		m8 = tab.M08_11[oi][cg12][p2]
		if not m8:
			continue
		p1 = (((y9_lo >> 4) & 15) << 4) | y4_n[1]
		m4 = tab.M04_07[oi][m8][p1]
		if not m4:
			continue
		p0 = ((y9_lo & 15) << 4) | y4_n[0]
		if not tab.M00_03[oi][m4][p0]:
			continue
		m16 = tab.ST16_MASKS[oi][b16][id16] & tab.FWD16_FROM12[oi][cg12][p3]
		if not m16:
			continue
		y9 = (y9_hi << 16) | y9_lo
		y9_16, y9_20, y9_23, y9_28 = y9_hi & 15, (y9_hi >> 4) & 7, (y9_hi >> 7) & 31, (y9_hi >> 12) & 15
		ok28 = tab.HI_OK28[oi][b16][y9_28]
		ok23 = tab.HI_OK23[oi][b16][ok28][y9_23]
		ok20 = tab.HI_OK20[oi][b16][ok23][y9_20]
		if not ok20:
			continue
		lo_by = [[] for _ in range(4)]
		for t0 in tab.L0[oi][c0_in][p0]:
			if not (m4 & (1 << t0[3])): continue
			for t1 in tab.L1[oi][t0[3]][p1]:
				if not (m8 & (1 << t1[3])): continue
				for t2 in tab.L2[oi][t1[3]][p2]:
					if not (cg12 & (1 << (t2[3] >> 1))): continue
					for t3 in tab.L3[oi][t2[3]][p3]:
						if not (m16 & (1 << t3[3])): continue
						lo_by[t3[3]].append((
							t0[0] | (t1[0] << 4) | (t2[0] << 8) | (t3[0] << 12),
							t0[1] | (t1[1] << 4) | (t2[1] << 8) | (t3[1] << 12),
							(t0[2] << 20) | (t1[2] << 24) | (t2[2] << 28) | t3[2],
						))
		for c16 in range(4):
			if not lo_by[c16]: continue
			for t16 in tab.H16_19[oi][b16][c16][y9_16]:
				if not (ok20 & (1 << t16[3])): continue
				for t20 in tab.H20_22[oi][b16][t16[3]][y9_20]:
					if not (ok23 & (1 << t20[3])): continue
					for t23 in tab.H23_27[oi][b16][t20[3]][y9_23]:
						if not (ok28 & (1 << t23[3])): continue
						for t28 in tab.H28_31[oi][b16][t23[3]][y9_28]:
							hh = (t16[0] << 16) | (t20[0] << 20) | (t23[0] << 23) | (t28[0] << 28)
							gh = (t16[1] << 16) | (t20[1] << 20) | (t23[1] << 23) | (t28[1] << 28)
							eh = (t16[2] << 4) | (t20[2] << 8) | (t23[2] << 11) | (t28[2] << 16)
							for hl, gl, el in lo_by[c16]:
								h1 = hh | hl; g1 = gh | gl; e2 = eh | el; h2 = ror(h1 ^ e2, 8)
								if (((g1 + h2) & M) ^ (((g1 ^ th) + (h2 ^ B8)) & M)) == tau:
									# Direct independent 32-bit E3 verification!
									g1a, g1b = (y9 + h1) & M, (y9 + (h1 ^ ETA)) & M
									f1a, f1b = ror(y4 ^ g1a, 12), ror(y4 ^ g1b, 12)
									e2a, e2b = (OM_STAR + f1a) & M, (OM_STAR_P + f1b) & M
									h2a, h2b = ror(h1 ^ e2a, 8), ror((h1 ^ ETA) ^ e2b, 8)
									assert (e2a ^ e2b) == EPS0 and (h2a ^ h2b) == B8
									assert (((g1a + h2a) & M) ^ ((g1b + h2b) & M)) == tau
									assert (((y9 ^ (y9 >> 1)) & 0x0E009000) | ((y4 ^ y9) & 0x4000)) == 0x08005000
									c2c, c2b, ab, r_q = rw[6], rw[7], rw[8], rw[9]
									y14 = rol(h1, 16) ^ E1_STAR_ODD
									y6 = ror(c2b ^ ((c2c + y14) & M), 7)
									e1a1 = (ab + y6) & M
									y12 = e1a1 ^ rol((r_q & ~BC0) | QC0, 16)
									assert (ror(y12 ^ e1a1, 16) & BC0) == QC0
									return (b16, y4, y9, c2c, c2b, ab, y12, id16, cg12, m8, m4, h1)
	return None


def selftest():
	tab = get_tables()
	rep = {}
	# 1. Exact constants & 62-vs-64-byte K2 cancellation + Fact-P
	rep['constants'] = (
		((K_CONST + W4_62) & M) ^ LEN_A == ((K_CONST + W4B_62) & M) ^ LEN_B
		and (Y7, Y15) == (Y7B, Y15B)
		and (Y3, DY3, Y11, DY11) == (0xF789B8F3, 0x10ED8E19, 0x0DF48048, 0xEC12FF5F)
		and (E1_STAR_ODD & CLASS_MASK) == CLASS_VAL
		and TGT_Y4_ODD == 0x3889C0EB
		and OM_STAR == 0x000100E9
	)
	# 2. Exact coupled pinned-OM_STAR counts (oi=0, oi=2) + exact_L_count + exhaustive Lemma Y4_4_12!
	l0 = exact_L_count(BETA0, TAUS[0], EPS0)
	l2 = exact_L_count(BETA0, TAUS[1], EPS0)
	f0, tot0, p412_0 = exact_pinned_om_counts(0)
	f2, tot2, p412_2 = exact_pinned_om_counts(1)
	r_all = (l0 * tot0 + l2 * tot2) >> 64
	rep['exact_counts'] = (
		l0 == (2 << 52) and l2 == (4 << 52)
		and f0 == (1 << 17) and f2 == (1 << 19)
		and tot0 == (1 << 51) and tot2 == (1 << 50)
		and r_all == (1 << 41) and 2 * r_all == R_EFF_LIVE and p412_0 and p412_2
	)
	# 3. Gen-5 structural theorems: Lemma CM, W_CTX_CAP, Y9_HI_ST16
	# Lemma CM (H23X): exhaustive HI-walk worst case over (oi, b16, alive y9[16..31]), full ST16 mask.
	h23x_unique = all(
		len(set(t[0] for t in tab.H23_27[oi][b16][c][y])) == len(tab.H23_27[oi][b16][c][y])
		for oi in range(2) for b16 in range(2) for c in range(4) for y in range(32)
	)
	hi_cnt = [0, 0, 0, 0]
	for oi in range(2):
		for b16 in range(2):
			sh = (b16 * 2 + oi) * 2
			for yhi in range(65536):
				id16 = (tab.Y9_HI_ST16[yhi] >> sh) & 3
				if not id16:
					continue
				m16f = tab.ST16_MASKS[oi][b16][id16]
				y16_, y20_, y23_, y28_ = yhi & 15, (yhi >> 4) & 7, (yhi >> 7) & 31, (yhi >> 12) & 15
				k28 = tab.HI_OK28[oi][b16][y28_]
				k23 = tab.HI_OK23[oi][b16][k28][y23_]
				k20 = tab.HI_OK20[oi][b16][k23][y20_]
				if not k20:
					continue
				n16 = n20 = n23 = n28 = 0
				for c16 in range(4):
					if not (m16f >> c16) & 1:
						continue
					n20 += len(tab.H1620[oi][b16][c16][y16_][y20_])        # fused H16 x H20 pairs (Section 5.6)
					for t16 in tab.H16_19[oi][b16][c16][y16_]:
						n16 += 1
						if not (k20 >> t16[3]) & 1:
							continue
						for t20 in tab.H20_22[oi][b16][t16[3]][y20_]:
							if not (k23 >> t20[3]) & 1:
								continue
							n23 += 1
							n28 += max([len(tab.H28_31[oi][b16][t23[3]][y28_])
													for t23 in tab.H23_27[oi][b16][t20[3]][y23_] if (k28 >> t23[3]) & 1] or [0])
				for i_, v_ in enumerate((n16, n20, n23, n28)):
					hi_cnt[i_] = max(hi_cnt[i_], v_)
	hi_max_oi = (U_SLV_OI_INIT + U_SLV_H23X_PRE + 2 * U_SLV_H1620_ROW + 8 * U_SLV_H1620
							 + 8 * (U_SLV_H23X + U_SLV_H23M) + 16 * U_SLV_H28)
	# LO memo: <= 8 keys walked (<= 216 steps, <= 128 chains each), <= 16 hisols scanning <= 128 chains each
	lo_walk_max = U_SLV_LO_MEMO + (8 + 16 + 64 + 128) * U_SLV_LO_STEP + 128 * U_SLV_LO_PUSH
	lo_hs_max = U_SLV_LO_HS + 128 * U_SLV_LO_SCAN + 128 * (U_SLV_LO_HIT + U_SLV_LEAF + U_SLV_ROOT)
	cm_exact = U_SLV_LAZY_SETUP + U_SLV_RET + 2 * (hi_max_oi + U_SLV_LO_INIT + U_SLV_LO_MINIT + 8 * lo_walk_max + 16 * lo_hs_max)
	w_ctx_exact = (
		32 * U_D3_BATCH_7
		+ 128 * (U_MRG_B + U_MRG_RESET)
		+ 130 * (U_Y9_7LANE + U_Y9_OCC)
		+ 896 * (U_Y9_HIT_EXTRACT + 8 * U_M_BACK_WIN)
	)
	y9_hi_alive0 = sum(1 for x in tab.Y9_HI_ST16 if x & 0x3)
	rep['gen5_theorems'] = (
		cm_exact == 709213 and cm_exact < CM_MAX
		and h23x_unique and hi_cnt == [8, 8, 8, 16]
		and all(tab.ST16_MASKS[o][b][i].bit_count() <= 2 for o in (0, 1) for b in (0, 1) for i in (1, 2))
		and w_ctx_exact == 111844 and w_ctx_exact < W_CTX_CAP
		and U_CTX_FIXED == 6649 and (len(P_CTX), len(P_SLAB), len(P_INNER), len(P_STAIL)) == (36, 98, 42, 3)
		and y9_hi_alive0 == 4224
	)
	# 4. Planted 32-bit E3+Q*_0 roots across both oi=0 and oi=2 (10+10 = 20/20, 0 FN!)
	planted_ok = 0
	for oi in (0, 1):
		for si in range(10):
			res = _sample_planted_root(tab, oi, si)
			assert res is not None
			b16, y4, y9, c2c, c2b, ab, y12, id16, cg12, m8, m4, h_true = res
			s_ops, _, rts = solve_hifirst_q0(
				tab, oi, b16, y4, y9, c2c, c2b, ab, y12, tab.ST16_MASKS[oi][b16][id16], cg12, m8, m4
			)
			assert s_ops <= CM_MAX and h_true in rts
			planted_ok += 1
	rep['planted_roots'] = (planted_ok == 20)
	# 5. Deterministic halt drills (W > WB, W == WB, CREDIT < CM_MAX)
	_, _, o_w, _ = walk_context(b'halt_w', wr=WB + 1, cr=CREDIT, verify_all=False)
	_, _, o_wb, w_wb = walk_context(b'halt_wb', wr=WB, cr=CREDIT, verify_all=True)
	cr_halted = False
	for s in range(64):
		_, _, o_c, _ = walk_context(b'halt_c_%d' % s, wr=0, cr=CM_MAX - 1, verify_all=False)
		if o_c['halted'] == 2 and o_c['solver_calls'] == 0:
			cr_halted = True
			break
	rep['halt_drills'] = (
		o_w['halted'] == 1 and o_w['live'] == 0 and o_w['units'] == U_CTX_FIXED
		and o_wb['halted'] == 0 and WB <= w_wb <= WB + W_CTX_CAP and o_wb['mismatches'] == 0
		and cr_halted
	)
	# 6. Exhaustive scalar gate drills (4 full contexts = 3,584 C0_EVAL_7 lanes)
	g_skip = g_mis = g_chk = 0
	for s in range(4):
		_, _, o_g, _ = walk_context(b'gate_%d' % s, wr=0, cr=CREDIT, verify_all=True)
		g_skip += o_g['skipped_pass']; g_mis += o_g['mismatches']; g_chk += o_g['checks']
	rep['gate_drills'] = (g_skip == 0 and g_mis == 0 and g_chk > 4000)
	# 7. Exact 100,000th-power certificates & Hoeffding/Bernstein/lambda inequalities
	c_t = (pow(C_COMP, 100000) << (K_T - 1)) <= pow(N_TOTAL, 100000) < (pow(C_COMP, 100000) << K_T)
	c_m = (1 << (K_M - 1)) <= pow(M_PEAK, 100000) < (1 << K_M)
	c_lam = RUN_CONTEXTS * L_NUM * ((1 << 19) - 1) * FACTOR * 100000 >= 49600 * (1 << 96) * L_DEN * (1 << 19)
	c_hoeff = S_HOEFF * S_HOEFF >= 10 * RUN_CONTEXTS
	c_bern = T_BERN * T_BERN * 3 >= 20 * (6 * L_C * M_C + 2 * L_C * T_BERN)
	# H1'(ii) Bonferroni bound: Pr(N_c >= 1) >= E[N_c] * (1 - rho_c / 2) with rho_c <= 0.0065, plus explicit slack
	from math import exp as _exp
	c_ps = 1.0 - _exp(-0.49600 * (1.0 - 0.00325)) - 2.0 * _exp(-20.0) > 0.39 + 5e-05
	c_ledger = (N_TOTAL == N_TOTAL_PROOF)
	rep['power_certs'] = (c_t and c_m and c_lam and c_hoeff and c_bern and c_ps and c_ledger)
	# 8. Smoke test: 4 unique 62-vs-64-byte root-instance 128-bit half-collisions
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
	rep['ok'] = all(rep[k] for k in (
		'constants', 'exact_counts', 'gen5_theorems', 'planted_roots',
		'halt_drills', 'gate_drills', 'power_certs', 'smoke_ok',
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
		a, b, obs = trial(bytes.fromhex(tr['seed']), tr['trial'])
		trials.append({'trial': tr['trial'], 'message_a_hex': a.hex(), 'message_b_hex': b.hex(), 'observations': obs})
	json.dump({'schema_version': 1, 'trials': trials}, sys.stdout, separators=(',', ':'), sort_keys=True)
	sys.stdout.write('\n')


if __name__ == '__main__':
	main()
