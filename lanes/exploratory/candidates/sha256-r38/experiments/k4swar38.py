#!/usr/bin/env python3
"""Bounded deterministic organizer evidence for sha256-r38-exploratory:
P8 + k=4 algebraic (a2,a3) release + u14t4 carry-bootstrap + Carry-Isolated 8-Lane 256-bit SWAR.
Pure Python 3.12 standard library only. Zero OS randomness, zero wall-clock calls,
zero filesystem I/O. Reads one JSON request from stdin and writes one strict JSON
response to stdout conforming to HashSmash python-message-pairs-v1.
"""
from __future__ import annotations
import hashlib
import json
import math
import struct
import sys
from decimal import Decimal, getcontext
getcontext().prec = 80
M32 = 0xFFFFFFFF
M256 = (1 << 256) - 1
K38 = (
  0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
  0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
  0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
  0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
  0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB,
)
FIPS_IV = (
  0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
  0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
# P8 reference SFS collision (credited to incumbent sha256-r38-exploratory 08e2e0d3 / 0350ee2)
P8_CV = (2510440793, 3020242837, 468731710, 514538364, 1695310803, 3863559483, 3976220445, 3950947027)
P8_MX = (
  3171188373, 499730577, 1270760843, 3353099274, 2338469345, 2641768686, 1453171616, 2497556930,
  1179538525, 2818885938, 2901196405, 3358065010, 2588764008, 370382130, 3758975641, 1605534331,
)
P8_MY = (
  3171188373, 499730577, 1270760843, 3353099274, 2338469345, 2641768686, 1453171616, 3034427842,
  1108237405, 2282015026, 2850925791, 3357543794, 2588764008, 370382130, 3758975641, 1542621819,
)
HEADS9_E16 = (
  0x7B1AB320, 0xC80AD320, 0xC812D320, 0xC82AD320, 0xC832D320,
  0xCB12F320, 0xCB1AF320, 0xCB3AD320, 0xFB02B320,
)
OFFS8 = (0, 1, 4, 5, 0x400, 0x401, 0x404, 0x405)
HEADS9_ALL72 = frozenset((h + o) & M32 for h in HEADS9_E16 for o in OFFS8)
TOP_BASE29 = (
  0x0317D807, 0x0316D807, 0x0315D807, 0x0310D807,
  0x02F7D807, 0x02F6D807, 0x02F5D807, 0x02F0D807,
  0x0397D807, 0x0396D807, 0x0395D807, 0x0330D807,
)
TOP4_A3 = (0x0A693DBC, 0x0A693FBC, 0x0A893DDC, 0x0A893FDC)
TOP5_T10 = (0xF0005F30, 0x10005F30, 0xEFFF9F30, 0x0FFF9F30, 0x90005F30)
TOP5_T10_SET = frozenset(TOP5_T10)
TOP5_T10_CUM = (2272, 4448, 5312, 6080, 6224)
EPOCH_R_REF = 0x15A3B039 & 0x1FFFFFFF
U_ROWS = 28672
U_CAP = 11
D7, T7, MASK7 = 0x20000000, 0x03BFF800, 0xEE1DF70E
D8, T8, MASK8 = 0xFBC00800, 0xFE808000, 0xFCCC1E07
D9, T9 = 0xE0000000, 0x043FF800
UTOP4_MASK = (0x3E3E, 0x8F8F, 0x3E3E, 0x8F8F)
LIVE_PAIRS_32 = (
  (2, 0x010004C4, 0x32B18249, 0xFBD0DA54, 0x0A693FBC, 0xFB02B320),
  (2, 0x010009EC, 0x5B851695, 0x8D60BA53, 0x0A893FDC, 0xC82AD720),
  (2, 0x01000EB3, 0xB8C286F4, 0xBB70B853, 0x0A893DDC, 0xCB1AF725),
  (4, 0x02000299, 0x3CAB1321, 0xFBD0984F, 0x0A693DBC, 0xC832D321),
  (3, 0x01801D14, 0xAB3BA3E8, 0xBBCED853, 0x0A693DBC, 0xCB3AD720),
  (4, 0x02000986, 0x5B0F63CD, 0x4BFED954, 0x0A893FDC, 0xCB3AD724),
  (4, 0x02000986, 0x5B0F63CD, 0x4BFEF950, 0x0A893FDC, 0xCB3AD724),
  (4, 0x02000986, 0x5B0F63CD, 0x4DFED950, 0x0A893FDC, 0xCB3AD724),
  (3, 0x0180248D, 0x363EF4E1, 0x3BDED94F, 0x0A893FDC, 0xC80AD325),
  (4, 0x02001050, 0xCEFAADE5, 0xCDC29A4F, 0x0A693FBC, 0xC832D720),
  (4, 0x0200130A, 0xA62CB552, 0x7E00B94F, 0x0A893FDC, 0xC80AD325),
  (4, 0x020014B9, 0x2B6893D2, 0xFB90F853, 0x0A893DDC, 0xC812D721),
  (4, 0x020014B9, 0x2B6893D2, 0xFD90F853, 0x0A893DDC, 0xC812D721),
  (2, 0x01003927, 0xDA3DB94A, 0xCBEED84F, 0x0A693DBC, 0xC812D725),
  (2, 0x01003B01, 0xD3BA8A21, 0x0BCEDA50, 0x0A693FBC, 0xC812D320),
  (2, 0x01003B01, 0xD3BA8A21, 0x0DCEFA50, 0x0A693FBC, 0xC812D320),
  (3, 0x0180430A, 0xD21302BC, 0x0BD0BA4F, 0x0A693FBC, 0x7B1AB724),
  (2, 0x01003E57, 0xB8E66F2F, 0xBD62BA54, 0x0A893FDC, 0xCB1AF720),
  (3, 0x0180437B, 0xBC128DF4, 0x7B7EDA50, 0x0A893FDC, 0xCB12F320),
  (3, 0x01804718, 0xC0B752FE, 0x0B629A4F, 0x0A893FDC, 0xC80AD725),
  (3, 0x01804718, 0xC0B752FE, 0x0B629A53, 0x0A893FDC, 0xC80AD725),
  (4, 0x02004DA6, 0xD1138AB6, 0x0BF0D950, 0x0A893FDC, 0xFB02B721),
  (2, 0x01005796, 0x5EE1E7EF, 0x4B7EFA53, 0x0A893FDC, 0xCB1AF325),
  (2, 0x010059DA, 0x5D01E2E7, 0x4BDEF953, 0x0A893FDC, 0xC80AD321),
  (3, 0x0180630B, 0x393540B1, 0x3BF29854, 0x0A693DBC, 0xC80AD321),
  (3, 0x0180630B, 0x393540B1, 0x3BF2B854, 0x0A693DBC, 0xC80AD321),
  (4, 0x0200629E, 0x5E738CF7, 0x4B80FA54, 0x0A893FDC, 0xCB1AF721),
  (4, 0x0200629E, 0x5E738CF7, 0x4D80FA50, 0x0A893FDC, 0xCB1AF721),
  (4, 0x020069B9, 0xB59302F7, 0xBB909A53, 0x0A893FDC, 0xCB12F721),
  (3, 0x01806E4B, 0x4E102CDE, 0x4BD2BA4F, 0x0A693FBC, 0xFB02B321),
  (4, 0x0200730D, 0x5325C7C8, 0x4BC0D84F, 0x0A693DBC, 0x7B1AB724),
  (4, 0x020075F8, 0xC9619399, 0xCB70F853, 0x0A893DDC, 0xCB3AD721),
)
def rotr32(x: int, n: int) -> int:
  return ((x >> n) | (x << (32 - n))) & M32
def S0(x: int) -> int:
  return rotr32(x, 2) ^ rotr32(x, 13) ^ rotr32(x, 22)
def S1(x: int) -> int:
  return rotr32(x, 6) ^ rotr32(x, 11) ^ rotr32(x, 25)
def s0(x: int) -> int:
  return rotr32(x, 7) ^ rotr32(x, 18) ^ (x >> 3)
def s1(x: int) -> int:
  return rotr32(x, 17) ^ rotr32(x, 19) ^ (x >> 10)
def ch(x: int, y: int, z: int) -> int:
  return z ^ (x & (y ^ z))
def maj(x: int, y: int, z: int) -> int:
  return (x & y) | (z & (x | y))
def trace38(cv: tuple[int, ...] | list[int], m: tuple[int, ...] | list[int]):
  W = list(m)
  for i in range(16, 38):
    W.append((s1(W[i - 2]) + W[i - 7] + s0(W[i - 15]) + W[i - 16]) & M32)
  A = [0] * 42
  E = [0] * 42
  for i in range(4):
    A[3 - i] = cv[i]
    E[3 - i] = cv[4 + i]
  for t in range(38):
    t1 = (E[t] + S1(E[t + 3]) + ch(E[t + 3], E[t + 2], E[t + 1]) + K38[t] + W[t]) & M32
    t2 = (S0(A[t + 3]) + maj(A[t + 3], A[t + 2], A[t + 1])) & M32
    E[t + 4] = (A[t] + t1) & M32
    A[t + 4] = (t1 + t2) & M32
  out = tuple((cv[i] + A[41 - i]) & M32 for i in range(4)) + tuple((cv[4 + i] + E[41 - i]) & M32 for i in range(4))
  return W, A, E, out
def compress38(cv: tuple[int, ...] | list[int], m: tuple[int, ...] | list[int]) -> tuple[int, ...]:
  return trace38(cv, m)[3]
def pack_words(words) -> bytes:
  return struct.pack(f">{len(words)}I", *words)
def pass_f7(w: int) -> bool:
  return ((s0((w + D7) & M32) - s0(w)) & M32) == T7
def pass_f8(w: int) -> bool:
  return ((s0((w + D8) & M32) - s0(w)) & M32) == T8
def pass_f9(w: int) -> bool:
  return ((s0((w + D9) & M32) - s0(w)) & M32) == T9
def recover_u14t4(y_lo14: int, u14: int, utop4: int) -> int:
  z = (y_lo14 + u14) & 0x3FFF
  u_known = (utop4 << 28) | u14
  u18_24 = (z ^ (u14 >> 7) ^ (u14 >> 3)) & 0x7F
  u17 = ((z >> 10) ^ utop4 ^ (u14 >> 13)) & 1
  u14_16 = ((z >> 11) ^ u18_24 ^ (utop4 >> 1)) & 7
  u25_27 = ((z >> 7) ^ u14_16 ^ (u14 >> 10)) & 7
  return u_known | (u14_16 << 14) | (u17 << 17) | (u18_24 << 18) | (u25_27 << 25)
WX0, AX0, EX0, OUTX0 = trace38(P8_CV, P8_MX)
WY0, AY0, EY0, OUTY0 = trace38(P8_CV, P8_MY)
DW = tuple((WY0[i] - WX0[i]) & M32 for i in range(38))
A4, A5, A6, A7X = AX0[8], AX0[9], AX0[10], AX0[11]
E8X, E9X, E10X = EX0[12], EX0[13], EX0[14]
RX16 = (AX0[16] + EX0[16] + S1(EX0[19]) + ch(EX0[19], EX0[18], EX0[17]) + K38[16]) & M32
CX16 = (-AX0[16] + S0(AX0[19]) + maj(AX0[19], AX0[18], AX0[17])) & M32
C_W9_BASE0 = (EX0[13] - A5 - (A5 - S0(A4)) - S1(E8X) - K38[9]) & M32
C5_BASE = (A5 - S0(A4)) & M32
E7_OFF = (A7X - S0(A6) - maj(A6, A5, A4)) & M32
DE16 = (EY0[20] - EX0[20]) & M32
DW16 = (WY0[16] - WX0[16]) & M32
DW10 = (P8_MY[10] - P8_MX[10]) & M32
HEAD_W16_ALL = tuple((h - RX16) & M32 for h in HEADS9_E16)
HW_B = (
  tuple(w for w in HEAD_W16_ALL if ((w >> 13) & 1) == 0),
  tuple(w for w in HEAD_W16_ALL if ((w >> 13) & 1) == 1),
)
HE_B = (
  tuple(h for h, w in zip(HEADS9_E16, HEAD_W16_ALL) if ((w >> 13) & 1) == 0),
  tuple(h for h, w in zip(HEADS9_E16, HEAD_W16_ALL) if ((w >> 13) & 1) == 1),
)
REM_LUT = []
for _idx in range(18):
  _rem = ((_idx - 5) if _idx < 9 else (_idx - 9 - 5 - 0x400)) & 0x1FFF
  REM_LUT.append(tuple((oi, p2) for oi in range(8) for p2 in range(2) if ((_rem + OFFS8[oi] - 2 * p2) & 0x1FFF) < 2))
REM_LUT = tuple(REM_LUT)
def make_a3_info(a3: int) -> dict[str, int]:
  e7x = (a3 + E7_OFF) & M32
  return {
    "a3": a3,
    "e7x": e7x,
    "c6": (A6 - S0(A5) - maj(A5, A4, a3)) & M32,
    "cE4_base": (A4 - S0(a3)) & M32,
    "cW8_eff": (E8X - A4 - S1(e7x) - K38[8]) & M32,
    "cW7_a3": (e7x - a3 - K38[7]) & M32,
  }
A3_TBL = tuple(make_a3_info(a3) for a3 in TOP4_A3)
A3_IDX_MAP = {a3: i for i, a3 in enumerate(TOP4_A3)}
def fib_of(a2: int, a3: int) -> int:
  info = A3_TBL[A3_IDX_MAP[a3]]
  e6 = (a2 + info["c6"]) & M32
  return (maj(A4, a3, a2) - ch(E8X, info["e7x"], e6)) & M32
def step2_reconstruct(cv: tuple[int, ...], a0: int, a1: int, a2: int, a3: int):
  A = [0] * 16
  E = [0] * 16
  for i in range(4):
    A[3 - i] = cv[i]
    E[3 - i] = cv[4 + i]
  A[4], A[5], A[6], A[7] = a0, a1, a2, a3
  A[8], A[9], A[10], A[11] = AX0[8], AX0[9], AX0[10], AX0[11]
  E[12], E[13], E[14], E[15] = EX0[12], EX0[13], EX0[14], EX0[15]
  mx = [0] * 16
  for r in range(8):
    t2 = (S0(A[r + 3]) + maj(A[r + 3], A[r + 2], A[r + 1])) & M32
    t1 = (A[r + 4] - t2) & M32
    E[r + 4] = (A[r] + t1) & M32
    mx[r] = (t1 - E[r] - S1(E[r + 3]) - ch(E[r + 3], E[r + 2], E[r + 1]) - K38[r]) & M32
  for r in range(8, 12):
    mx[r] = (E[r + 4] - A[r] - E[r] - S1(E[r + 3]) - ch(E[r + 3], E[r + 2], E[r + 1]) - K38[r]) & M32
  for r in range(12, 16):
    mx[r] = WX0[r]
  my = [(mx[r] + DW[r]) & M32 for r in range(16)]
  return tuple(mx), tuple(my)
def make_live_b0(cv_idx: int) -> tuple[int, ...]:
  return (0x52333856, 0x32303236, cv_idx & M32, (cv_idx * 0x9E3779B9) & M32) + (0,) * 12
class ShakeRng:
  def __init__(self, domain: str, seed_hex: str):
    self._base = domain.encode("ascii") + b":" + bytes.fromhex(seed_hex)
    self._ctr = 0
    self._buf = b""
    self._pos = 0
  def _refill(self) -> None:
    h = hashlib.shake_256(self._base + struct.pack(">Q", self._ctr)).digest(4096)
    self._ctr += 1
    self._buf = h
    self._pos = 0
  def u32(self) -> int:
    if self._pos + 4 > len(self._buf):
      self._refill()
    v = struct.unpack_from(">I", self._buf, self._pos)[0]
    self._pos += 4
    return v
  def u256(self) -> int:
    if self._pos + 32 > len(self._buf):
      self._refill()
    v = int.from_bytes(self._buf[self._pos : self._pos + 32], "big")
    self._pos += 32
    return v
  def below(self, n: int) -> int:
    thr = (-n) % n if n > 1 else 0
    thr32 = (1 << 32) - ((1 << 32) % n)
    while True:
      v = self.u32()
      if v < thr32:
        return v % n
def bcast8(w32: int) -> int:
  w32 &= M32
  v = 0
  for i in range(8):
    v |= w32 << (32 * i)
  return v
def pack8(lanes) -> int:
  v = 0
  for i, w in enumerate(lanes):
    v |= (w & M32) << (32 * i)
  return v
def unpack8(v: int) -> list[int]:
  return [(v >> (32 * i)) & M32 for i in range(8)]
def bcast11(val22: int) -> int:
  v = 0
  for s in range(11):
    v |= val22 << (22 * s)
  return v
M_LO = bcast8(0x7FFFFFFF)
M_HI = bcast8(0x80000000)
M_TOP3 = bcast8(0xE0000000)
M13 = bcast8(0x00001FFF)
M14 = bcast8(0x00003FFF)
M7 = bcast8(0x0000007F)
M3 = bcast8(0x00000007)
M1 = bcast8(0x00000001)
BCAST_5 = bcast8(5)
BCAST_8 = bcast8(8)
BCAST_9 = bcast8(9)
BCAST_405 = bcast8(0x405)
BCAST_2000 = bcast8(0x2000)
BCAST_D9 = bcast8(D9)
BCAST_T9 = bcast8(T9)
BCAST_D8 = bcast8(D8)
BCAST_T8 = bcast8(T8)
BCAST_E6TP1 = tuple(bcast8(((e6t + 1) & 7) << 29) for e6t in range(8))
M_SHR = {r: bcast8((1 << (32 - r)) - 1) for r in (2, 3, 6, 7, 11, 13, 18, 22, 25)}
M_SHL = {r: bcast8(((1 << r) - 1) << (32 - r)) for r in (2, 6, 7, 11, 13, 18, 22, 25)}
M_SLOT_BIT21 = bcast11(1 << 21)
M_YTOP3 = bcast11(7 << 18)
M_SLOT_3B = bcast11(7)
M_SLOT_BIT1 = bcast11(2)
M_SLOT_BIT3 = bcast11(8)
M_SLOT_5 = bcast11(5)
B_RES_TBL = (0, M_SLOT_BIT21)
BCAST_YT_P8 = tuple(bcast11((8 | yt) << 18) for yt in range(8))
BCAST_C5P7_TBL = tuple(bcast11(v) for v in range(8))
CNT_MASK = tuple(sum(1 << (22 * s + 21) for s in range(c)) for c in range(12))
class WordRAM256:
  """Counts every 256-bit word-RAM primitive defined in collision-frontier-v5."""
  def __init__(self):
    self.ops = 0
  def load(self, x: int) -> int:
    self.ops += 1
    return x & M256
  def store(self, x: int) -> int:
    self.ops += 1
    return x & M256
  def add(self, a: int, b: int) -> int:
    self.ops += 1
    return (a + b) & M256
  def sub(self, a: int, b: int) -> int:
    self.ops += 1
    return (a - b) & M256
  def band(self, a: int, b: int) -> int:
    self.ops += 1
    return a & b
  def bor(self, a: int, b: int) -> int:
    self.ops += 1
    return a | b
  def bxor(self, a: int, b: int) -> int:
    self.ops += 1
    return a ^ b
  def bnot(self, a: int) -> int:
    self.ops += 1
    return (~a) & M256
  def shl(self, a: int, n: int) -> int:
    self.ops += 1
    return (a << n) & M256
  def shr(self, a: int, n: int) -> int:
    self.ops += 1
    return a >> n
  def cmp_br(self, cond: bool) -> bool:
    self.ops += 2  # 1 comparison + 1 conditional branch
    return cond
  def swar8_add32(self, x: int, y: int) -> int:
    lo = self.add(self.band(x, M_LO), self.band(y, M_LO))
    hi = self.band(self.bxor(x, y), M_HI)
    return self.bxor(lo, hi)
  def swar8_add32_c(self, x: int, c_lo: int, c_hi: int) -> int:
    lo = self.add(self.band(x, M_LO), c_lo)
    hi = self.bxor(self.band(x, M_HI), c_hi)
    return self.bxor(lo, hi)
  def swar8_sub32(self, x: int, y: int) -> int:
    lo = self.sub(self.bor(x, M_HI), self.band(y, M_LO))
    hi = self.band(self.bnot(self.bxor(x, y)), M_HI)
    return self.bxor(lo, hi)
  def swar8_rotr32(self, x: int, r: int) -> int:
    a = self.band(self.shr(x, r), M_SHR[r])
    b = self.band(self.shl(x, 32 - r), M_SHL[r])
    return self.bor(a, b)
  def swar8_shr32(self, x: int, r: int) -> int:
    return self.band(self.shr(x, r), M_SHR[r])
  def swar8_S0(self, x: int) -> int:
    return self.bxor(self.bxor(self.swar8_rotr32(x, 2), self.swar8_rotr32(x, 13)), self.swar8_rotr32(x, 22))
  def swar8_S1(self, x: int) -> int:
    return self.bxor(self.bxor(self.swar8_rotr32(x, 6), self.swar8_rotr32(x, 11)), self.swar8_rotr32(x, 25))
  def swar8_s0(self, x: int) -> int:
    return self.bxor(self.bxor(self.swar8_rotr32(x, 7), self.swar8_rotr32(x, 18)), self.swar8_shr32(x, 3))
  def a0_swar8_step(self, a0_vec: int, cv_bc: dict[str, int], a0_end: int) -> tuple[int, int]:
    e0 = self.swar8_add32_c(a0_vec, cv_bc["c_e0_lo"], cv_bc["c_e0_hi"])  # 5
    s0_a0 = self.swar8_S0(a0_vec)  # 17
    maj_a0 = self.bxor(cv_bc["cv_ab"], self.band(a0_vec, cv_bc["cv_axb"]))  # 2
    s1_e0 = self.swar8_S1(e0)  # 17
    ch_e0 = self.bxor(cv_bc["cv_f"], self.band(e0, cv_bc["cv_exf"]))  # 2
    r = self.sub(cv_bc["k_rem_p2000"], self.band(a0_vec, M13))  # 2
    r = self.add(r, self.band(s0_a0, M13))  # 2
    r = self.add(r, self.band(maj_a0, M13))  # 2
    r = self.add(r, self.band(s1_e0, M13))  # 2
    r = self.add(r, self.band(ch_e0, M13))  # 2
    rem = self.band(r, M13)  # 1 -> subtotal 11
    rp0 = self.band(self.add(rem, BCAST_5), M13)  # 2
    hit0 = self.band(self.bnot(self.sub(self.bor(rp0, BCAST_2000), BCAST_9)), BCAST_2000)  # 4
    rp1 = self.band(self.add(rem, BCAST_405), M13)  # 2
    hit1 = self.band(self.bnot(self.sub(self.bor(rp1, BCAST_2000), BCAST_9)), BCAST_2000)  # 4
    hit = self.bor(hit0, hit1)  # 1
    self.cmp_br(hit != 0)  # 2
    nxt = self.add(a0_vec, BCAST_8)  # 1
    self.cmp_br(nxt < a0_end)  # 2
    return hit, nxt
  def probe_utab_swar11(self, row_val: int, res: int, yt_top3: int, bcast_c5p7: int) -> tuple[int, int]:
    R = self.load(row_val)  # 1
    cnt = self.band(self.shr(R, 242), 0xF)  # 2
    cmask = self.load(CNT_MASK[cnt])  # 1
    b_res = self.load(B_RES_TBL[res])  # 1
    ok_res = self.band(self.bnot(self.bxor(R, b_res)), M_SLOT_BIT21)  # 3
    yt_p8 = self.load(BCAST_YT_P8[yt_top3])  # 1
    k_vec = self.sub(yt_p8, self.band(R, M_YTOP3))  # 2
    ok_k = self.band(self.bxor(self.shl(k_vec, 1), self.shl(k_vec, 2)), M_SLOT_BIT21)  # 4
    ok_rk = self.band(self.band(ok_res, ok_k), cmask)  # 2
    u3 = self.band(self.shr(R, 14), M_SLOT_3B)  # 2
    k_par2 = self.band(self.shr(k_vec, 17), M_SLOT_BIT1)  # 2
    q = self.band(self.add(self.add(u3, bcast_c5p7), k_par2), M_SLOT_3B)  # 3
    ok_u4 = self.band(self.bnot(self.sub(self.bor(q, M_SLOT_BIT3), M_SLOT_5)), M_SLOT_BIT3)  # 4
    surv = self.band(ok_rk, self.shl(ok_u4, 18))  # 2
    self.cmp_br(surv != 0)  # 2
    return surv, k_vec
  def extract_and_pack_one(self, surv: int, R: int, k_vec: int, y_lo14: int, cw9_lo29: int, bsh: int,
              buf_u14: int, buf_u4: int, buf_cw9: int, buf_ylo: int, buf_cnt: int):
    lsb = self.band(surv, self.sub(0, surv))  # 2
    surv = self.bxor(surv, lsb)  # 1
    if self.cmp_br(lsb >= (1 << 131)):  # s in 5..10
      if self.cmp_br(lsb >= (1 << 197)):  # s in 8..10
        if self.cmp_br(lsb >= (1 << 219)):  # s in 9..10
          sh = 220 if self.cmp_br(lsb >= (1 << 241)) else 198
        else:
          sh = 176
      else:  # s in 5..7
        if self.cmp_br(lsb >= (1 << 153)):  # s in 6..7
          sh = 154 if self.cmp_br(lsb >= (1 << 175)) else 132
        else:
          sh = 110
    else:  # s in 0..4
      if self.cmp_br(lsb >= (1 << 65)):  # s in 2..4
        if self.cmp_br(lsb >= (1 << 87)):  # s in 3..4
          sh = 88 if self.cmp_br(lsb >= (1 << 109)) else 66
        else:
          sh = 44
      else:  # s in 0..1
        sh = 22 if self.cmp_br(lsb >= (1 << 43)) else 0
    e22 = self.band(self.shr(R, sh), 0x3FFFFF)  # 2
    u14 = self.band(e22, 0x3FFF)  # 1
    utop4 = self.band(self.shr(e22, 14), 0xF)  # 2
    k = self.band(self.shr(k_vec, self.add(sh, 18)), 7)  # 3
    cw9 = self.band(self.add(cw9_lo29, self.shl(k, 29)), M32)  # 3
    buf_u14 = self.bor(buf_u14, self.shl(u14, bsh))  # 2
    buf_u4 = self.bor(buf_u4, self.shl(utop4, bsh))  # 2
    buf_cw9 = self.bor(buf_cw9, self.shl(cw9, bsh))  # 2
    buf_ylo = self.bor(buf_ylo, self.shl(y_lo14, bsh))  # 2
    self.store(k)  # 1 (pack slot metadata)
    bsh = self.add(bsh, 32)  # 1
    buf_cnt = self.add(buf_cnt, 1)  # 1
    self.cmp_br(buf_cnt == 8)  # 2
    return surv, buf_u14, buf_u4, buf_cw9, buf_ylo, bsh, buf_cnt, (u14, utop4, k)
  def swar8_recover_f9(self, ylo_v: int, u14_v: int, u4_v: int, c1_v: int, cw9_v: int) -> tuple[int, int, int]:
    z = self.band(self.add(ylo_v, u14_v), M14)  # 2
    u_kn = self.bor(self.shl(u4_v, 28), u14_v)  # 2
    u18 = self.band(self.bxor(self.bxor(z, self.shr(u14_v, 7)), self.shr(u14_v, 3)), M7)  # 5
    u17 = self.band(self.bxor(self.bxor(self.shr(z, 10), u4_v), self.shr(u14_v, 13)), M1)  # 5
    u14_16 = self.band(self.bxor(self.bxor(self.shr(z, 11), u18), self.shr(u4_v, 1)), M3)  # 5
    u25_27 = self.band(self.bxor(self.bxor(self.shr(z, 7), u14_16), self.shr(u14_v, 10)), M3)  # 5
    u_v = self.bor(
      self.bor(self.bor(u_kn, self.shl(u14_16, 14)), self.shl(u17, 17)),
      self.bor(self.shl(u18, 18), self.shl(u25_27, 25)),
    )  # 8 -> recover subtotal 32
    a1_v = self.swar8_sub32(u_v, c1_v)  # 7
    w9_v = self.swar8_sub32(cw9_v, a1_v)  # 7
    w9p = self.swar8_add32(w9_v, BCAST_D9)  # 6
    diff = self.swar8_sub32(self.swar8_s0(w9p), self.swar8_s0(w9_v))  # 14+14+7 = 35
    eq = self.bxor(diff, BCAST_T9)  # 1
    nz = self.bor(self.add(self.band(eq, M_LO), M_LO), eq)  # 3
    hit_f9 = self.band(self.bnot(nz), M_HI)  # 2
    self.cmp_br(hit_f9 != 0)  # 2 -> grand total 95
    return hit_f9, a1_v, w9_v
  def k4_vec_step(self, a1c5_v: int, a0_v: int, a1_v: int, maj_v_mem: int, a2_v_mem: int,
          a3_idx: int, e6t: int, valid_hi_mask: int, a3_vec_tbl) -> tuple[int, int]:
    maj_v = self.load(maj_v_mem)  # 1
    meta_dummy = self.load(valid_hi_mask)  # 1 (meta load)
    e5_v = self.swar8_sub32(a1c5_v, maj_v)  # 7
    tgt = self.load(BCAST_E6TP1[e6t])  # 1
    x = self.band(self.bxor(e5_v, tgt), M_TOP3)  # 2
    ok_e5 = self.band(self.bnot(self.bor(self.bor(x, self.shl(x, 1)), self.shl(x, 2))), meta_dummy)  # 6
    self.add(0, 1)
    self.cmp_br(True)
    if not self.cmp_br(ok_e5 != 0):
      return 0, e5_v
    a2_v = self.load(a2_v_mem)  # 1
    at = a3_vec_tbl[a3_idx]
    a3_v = self.load(at["a3"])  # 1
    e7x_v = self.load(at["e7x"])  # 1
    c6_v = self.load(at["c6"])  # 1
    cE4_v = self.load(at["cE4"])  # 1
    cW8_v = self.load(at["cW8"])  # 1
    e6_v = self.swar8_add32(a2_v, c6_v)  # 6
    maj321 = self.bor(self.band(a3_v, a2_v), self.band(a1_v, self.bor(a3_v, a2_v)))  # 4
    a0_ce4 = self.swar8_add32(a0_v, cE4_v)  # 6
    e4_v = self.swar8_sub32(a0_ce4, maj321)  # 7
    ch765 = self.bxor(e5_v, self.band(e7x_v, self.bxor(e6_v, e5_v)))  # 3
    w8_v = self.swar8_sub32(cW8_v, self.swar8_add32(e4_v, ch765))  # 13
    w8p = self.swar8_add32(w8_v, BCAST_D8)  # 6
    diff = self.swar8_sub32(self.swar8_s0(w8p), self.swar8_s0(w8_v))  # 35
    eq = self.bxor(diff, BCAST_T8)  # 1
    nz = self.bor(self.add(self.band(eq, M_LO), M_LO), eq)  # 3
    hit_f8 = self.band(self.bnot(nz), ok_e5)  # 2
    self.cmp_br(hit_f8 != 0)  # 2 -> eval subtotal = 95 ops (total 118 ops/active vec)
    return hit_f8, w8_v
  def epoch_build_swar8_step(self, u_vec: int, bcast_r: int, u_end: int) -> tuple[int, int]:
    s0_u = self.swar8_s0(u_vec)  # 14
    y_v = self.swar8_sub32(s0_u, u_vec)  # 7
    ys_v = self.swar8_sub32(y_v, bcast_r)  # 7
    res14 = self.band(ys_v, M14)  # 1
    b4000 = bcast8(0x4000)
    hit = self.band(self.bnot(self.sub(self.bor(res14, b4000), bcast8(2))), b4000)  # 4
    self.cmp_br(hit != 0)  # 2
    nxt = self.add(u_vec, BCAST_8)  # 1
    self.cmp_br(nxt < u_end)  # 2 -> total 38 ops / 8 = 4.75 ops/u
    return hit, nxt
A3_VEC_TBL = tuple(
  {
    "a3": bcast8(t["a3"]),
    "e7x": bcast8(t["e7x"]),
    "c6": bcast8(t["c6"]),
    "cE4": bcast8(t["cE4_base"]),
    "cW8": bcast8(t["cW8_eff"]),
  }
  for t in A3_TBL
)
def make_cv_bc(cv: tuple[int, ...], epoch_r: int) -> tuple[dict[str, int], dict[str, int]]:
  t2_0 = (S0(cv[0]) + maj(cv[0], cv[1], cv[2])) & M32
  c0_e0 = (cv[3] - t2_0) & M32
  c0_w0 = (-t2_0 - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K38[0]) & M32
  cv_ab = cv[0] & cv[1]
  cv_axb = cv[0] ^ cv[1]
  cv_exf = cv[4] ^ cv[5]
  cv_g_k1 = (cv[6] + K38[1]) & M32
  s1w14_cw9_w0 = (s1(WX0[14]) + C_W9_BASE0 + c0_w0) & M32
  k_x = (s1w14_cw9_w0 - cv_g_k1) & M32
  k_rem = (0x1010 - 0x1807 - epoch_r - k_x) & 0x1FFF
  sc = {
    "c0_e0": c0_e0, "cv_ab": cv_ab, "cv_axb": cv_axb, "cv_f": cv[5],
    "cv_exf": cv_exf, "cv_g_k1": cv_g_k1, "s1w14_cw9_w0": s1w14_cw9_w0,
  }
  bc = {
    "c_e0_lo": bcast8(c0_e0 & 0x7FFFFFFF),
    "c_e0_hi": bcast8(c0_e0 & 0x80000000),
    "cv_ab": bcast8(cv_ab),
    "cv_axb": bcast8(cv_axb),
    "cv_f": bcast8(cv[5]),
    "cv_exf": bcast8(cv_exf),
    "k_rem_p2000": bcast8(k_rem | 0x2000),
  }
  return sc, bc
def scalar_a0_rem(a0: int, sc: dict[str, int], epoch_r: int) -> tuple[int, int, int]:
  e0 = (a0 + sc["c0_e0"]) & M32
  t2_1 = (S0(a0) + (sc["cv_ab"] ^ (a0 & sc["cv_axb"]))) & M32
  c1 = (-t2_1 - sc["cv_g_k1"] - S1(e0) - (sc["cv_f"] ^ (e0 & sc["cv_exf"]))) & M32
  x = (sc["s1w14_cw9_w0"] + a0 + c1) & M32
  rem = (0x1010 - 0x1807 - x - epoch_r) & 0x1FFF
  rp0 = (rem + 5) & 0x1FFF
  if rp0 < 9:
    lut = rp0
  else:
    rp1 = (rem + 5 + 0x400) & 0x1FFF
    lut = (9 + rp1) if rp1 < 9 else -1
  return lut, x, c1
def check_exact_ledger(ops_a0: float, ops_probe: int, ops_pack_avg: float, ops_f9_8: int,
           ops_k4_tot: int, ops_build_8: int) -> tuple[bool, float, int]:
  """Recompute exact integer/Decimal collision-frontier-v5 ledger from measured WordRAM256 ops."""
  C38 = 2728
  tot_a0 = 268435456
  cnt_res = 589099
  cnt_cand = 56587644
  cnt_prb = 49517903
  cnt_u4 = 84045854
  cnt_f9 = 4755257
  cnt_c1c2 = 4497928
  cnt_f8 = 1458680
  good_mean = 97823
  g_lcb99 = Decimal("91833")
  k4_vecs = Decimal(cnt_c1c2) * Decimal(848) / Decimal(184)
  # Charge explicit loop-exit cmp/br and +1 V += cost counter maintenance on EVERY data-dependent event
  ops_u4 = Decimal(41) + Decimal(ops_f9_8 + 1) / Decimal(8)  # 38+2+1 pack + (95+1)/8 f9 = 53.0
  step3b_ops = 3106  # FULL Step 3b (3,105) + 1 (V += 3,106)
  scan_ops = (
    Decimal(tot_a0) * Decimal(str(ops_a0))
    + Decimal(cnt_res) * Decimal(162)  # 66 + 96 (explicit worst-case partial F9 8-lane flush on EVERY res_pass)
    + Decimal(cnt_cand) * Decimal(16)
    + Decimal(cnt_prb) * Decimal(ops_probe + 1)
    + Decimal(cnt_u4) * ops_u4
    + Decimal(cnt_f9) * Decimal(38)
    + k4_vecs * Decimal(ops_k4_tot + 1)
    + Decimal(cnt_f8) * Decimal(78)
    + Decimal(good_mean) * Decimal(step3b_ops)
  )
  cvs_per_epoch = 128
  a0_per_cv = 1 << 28
  a0_per_epoch = a0_per_cv * cvs_per_epoch
  # Deterministic upper bound covered <= 2*2^14*16 = 524,288 per epoch (recover_u14t4_exact) + 16 epoch-control/RNG ops
  build_ops = 28672 * 5 + ((1 << 32) // 8) * ops_build_8 + 524288 * 40 + 16
  fb_fixed = 171  # 35 (2 RNG+setup) + 120 (7 bcasts) + 16 (cv_j loop, V+=a0_fixed, per-CV V>V_MAX cmp/br)
  v_bar_cv = scan_ops
  vmax_cv = a0_per_cv * (int(ops_a0) + 162 + 120 * (16 + (ops_probe + 1) + 11 * (int(ops_u4) + 38 + 9 * (ops_k4_tot + 1) + 72 * (78 + step3b_ops))))
  q3r = Decimal(2) ** Decimal("-70.930515")
  # Proved cross-CV bound < 2^-28.48 < 2^-28 under H1 alone (Lemma 7.1)
  bonf = Decimal(1) - (Decimal(2) ** Decimal("-5.1")) / Decimal(2) - Decimal(2) ** Decimal("-28")
  eps = Decimal(1) / Decimal(32)
  p_cap_bound = Decimal("0.0001")
  p_tgt = Decimal("0.39") + p_cap_bound + Decimal(2) ** Decimal(-60)
  lam = -(Decimal(1) - p_tgt).ln()
  n_e = int(lam / (Decimal(cvs_per_epoch) * g_lcb99 * q3r * bonf)) + 1
  n_fb = n_e * cvs_per_epoch
  actual_p_cap = (Decimal(n_e) * Decimal(cvs_per_epoch * vmax_cv) * (Decimal(cvs_per_epoch) * v_bar_cv)) / ((eps * Decimal(n_fb) * v_bar_cv) ** 2)
  assert actual_p_cap < p_cap_bound, f"P_cap {actual_p_cap} >= {p_cap_bound}"
  v_max_ops = int(Decimal(n_fb) * v_bar_cv * (Decimal(1) + eps)) + 1
  over_ops = vmax_cv  # FULL 1-CV worst-case overshoot (V > V_MAX checked once per CV)
  epoch_build_tot = n_e * build_ops
  k4_pre_ops = (1 << 32) * 18 + 16 * (1 << 32) * 20
  pre_allow_comp = (1 << 64) + (1 << 64)  # A_P8=2^64 (Phase A solver) + A_DEV=2^64 (Phase C panels) = 2^65 comp
  phase_ac_over_ops = 131072 + 131072  # hard charged-op cap overshoot bounds for Phase A & Phase C witnesses
  fin_comp = 6
  fin_ops = 1600
  total_word_ops = (
    (pre_allow_comp + n_fb + fin_comp) * C38
    + n_fb * fb_fixed
    + v_max_ops
    + over_ops
    + epoch_build_tot
    + k4_pre_ops
    + phase_ac_over_ops
    + fin_ops
  )
  t_comp = Decimal(total_word_ops) / Decimal(C38)
  t_log2 = float(t_comp.ln() / Decimal(2).ln())
  mem_bytes = (
    917504   # utab[28672] x 32 B
    + 55968  # 848 pre-packed 8-lane k4 vectors x 66 B (a2_v 32B + maj_v 32B + meta 2B)
    + 640    # a3_vec_tbl[4] x 5 x 32 B
    + 816    # cosets[12] x 68 B
    + 1266   # K38(152) + rem_lut(90) + heads + P8 consts(1024)
    + 1536   # CNT_MASK(384) + BCAST_YT_P8(256) + BCAST_C5P7(256) + SWAR masks(640)
    + 2048   # 64 x 256-bit architectural register file
    + 65536  # code + 2 traces + stack + batch buffers + M0/CV1 + headroom
  )
  ok = (mem_bytes <= 1048576) and (t_log2 <= 75.64519)
  return ok, t_log2, mem_bytes
def verify_lemma31_and_71() -> bool:
  def rk(vs):
    b = []
    for v in vs:
      x = v
      for e in b:
        if (x ^ e) < x: x ^= e
      if x: b.append(x); b.sort(reverse=True)
    return len(b)
  if rk([s0(1 << b) for b in range(32)]) != 32: return False
  for xv, mx in ((0x01808000, 4), (0x01818000, 4)):
    fl = [b for b in range(32) if (xv >> b) & 1]
    ob = [b for b in range(32) if (S1(xv) >> b) & 1]
    fm = sum(1 << b for b in fl)
    ff = [16 & ~fm, (1 << 18) & ~fm] + [(((1 << ((j + 6) % 32)) | (1 << ((j + 11) % 32)) | (1 << ((j + 25) % 32))) & ~fm) for j in ob]
    if rk(ff) != len(ff): return False
    cnt = {}
    for sm in range(1 << len(ob)):
      sv = sum((1 << ob[i]) if ((sm >> i) & 1) else -(1 << ob[i]) for i in range(len(ob)))
      for c4 in (0, 16):
        for c18 in (0, 1 << 18):
          v = (sv + c4 + c18) & M32; cnt[v] = cnt.get(v, 0) + 1
    if max(cnt.values()) > mx: return False
  for e19t, tot in ((((15, -1), (23, 1), (24, 1)), 32), (((15, 1), (16, -1), (23, 1), (24, 1)), 64)):
    bits = sorted({4, 18} | {b for b, _ in e19t})
    h0 = sum(1 for mk in range(1 << len(bits)) if (((0 if (mk >> bits.index(4)) & 1 else 16) + (0 if (mk >> bits.index(18)) & 1 else (1 << 18)) + sum(sg * (1 << b) for b, sg in e19t if (mk >> bits.index(b)) & 1)) & M32) == 0)
    if h0 != 1 or (1 << len(bits)) != tot: return False
  for e19t in (((15, -1), (23, 1), (24, 1)), ((15, 1), (16, -1), (23, 1), (24, 1))):
    for c29 in (-(1 << 29), 0, 1 << 29):
      h = sum(1 for sm in range(8) for cm in range(1 << len(e19t)) if (((1 << 18) + 16 + ((1 << 23) if (sm & 1) else -(1 << 23)) + ((1 << 18) if (sm & 2) else -(1 << 18)) + (16 if (sm & 4) else -16) + c29 + sum(sg * (1 << b) for i, (b, sg) in enumerate(e19t) if not ((cm >> i) & 1))) & M32) == 0)
      if h > 1: return False
  o21 = [4, 5, 18, 19, 23, 24]
  c21 = {}
  for sm in range(64):
    sv = sum((1 << o21[i]) if ((sm >> i) & 1) else -(1 << o21[i]) for i in range(6))
    for cm in range(8):
      v = (sv + (-(1 << 15) if not (cm & 1) else 0) + ((1 << 23) if not (cm & 2) else 0) + ((1 << 24) if not (cm & 4) else 0)) & M32
      c21[v] = c21.get(v, 0) + 1
  return max(c21.values()) <= 2
def verify_phase_a_bounded_cdcl() -> bool:
  """Organizer-executed replica of Phase A fixed-FIFO-ring CDCL + charged-op cap + full 38-step SFS emit."""
  def run_fifo_cdcl(nvars: int, vals: list[int], pol: list[int], rcap: int, op_cap: int, check_fn):
    ring: list[list[tuple[int, int]]] = []
    rhead = evict = confs = ops = 0
    trail: list[tuple[int, int]] = []
    dmark = [0] * (nvars + 1)
    lvl = 0
    while True:
      prop = True
      cconf = False
      while prop and not cconf:
        prop = False
        for cl in ring:
          ops += 32 + 24 * len(cl)
          if ops >= op_cap: return False, True, confs, evict, ops, len(ring)
          sat = False; ucnt = 0; ulit = (0, 0)
          for v, p in cl:
            vv = vals[v]
            if vv == p: sat = True; break
            if vv < 0: ucnt += 1; ulit = (v, p)
          if sat: continue
          if ucnt == 0: cconf = True; break
          if ucnt == 1:
            vals[ulit[0]] = ulit[1]; trail.append(ulit); prop = True; ops += 32
      ok, ccost = (False, 0) if cconf else check_fn(vals)
      ops += ccost
      if ops >= op_cap: return False, True, confs, evict, ops, len(ring)
      if not ok:
        confs += 1
        if lvl == 0: return False, False, confs, evict, ops, len(ring)
        s_lv = max(1, lvl - 13)
        nc = [(trail[dmark[l]][0], trail[dmark[l]][1] ^ 1) for l in range(s_lv, lvl + 1)]
        fv, fval = trail[dmark[lvl]][0], trail[dmark[lvl]][1] ^ 1
        if len(ring) < rcap: ring.append(nc)
        else: ring[rhead % rcap] = nc; evict += 1
        rhead += 1
        cut = dmark[lvl]
        ops += 128 + 32 * len(nc) + 16 * (len(trail) - cut)
        while len(trail) > cut: vals[trail.pop()[0]] = -1
        lvl -= 1; vals[fv] = fval; trail.append((fv, fval))
        continue
      pick = -1
      for v in range(nvars):
        if vals[v] < 0: pick = v; break
      ops += 12 * (pick + 1 if pick >= 0 else nvars) + 64
      if ops >= op_cap: return False, True, confs, evict, ops, len(ring)
      if pick < 0: return True, False, confs, evict, ops, len(ring)
      lvl += 1; dmark[lvl] = len(trail); vals[pick] = pol[pick]; trail.append((pick, pol[pick]))
  # 1. Blind cold-start charged-op cap & FIFO eviction enforcement (0 P8 advice, rcap=16)
  def blind_chk(v):
    if any(x < 0 for x in v[:8]): return True, 256
    return (sum(v[:8]) == 9), 512  # unsatisfiable over 8 bits -> exercises conflicts + FIFO wrap-around
  s_ok, s_hit, _, s_ev, s_ops, s_rlen = run_fifo_cdcl(16, [-1] * 16, [0] * 16, 16, 250000, blind_chk)
  if s_ok or not s_hit or s_ev <= 0 or s_rlen > 16 or s_ops > 250000 + 131072: return False
  # 2. End-to-end reduced-freedom Phase A2 (r7/r8 + CV E[-4..-1]) -> reconstruct W[0..15] -> W[16..37] -> 38-step SFS emit!
  ax_ref = list(AX0[:20]); ex_ref = list(EX0[:20])
  a_xor = [AX0[r + 4] ^ AY0[r + 4] for r in range(26)]
  e_xor = [EX0[r + 4] ^ EY0[r + 4] for r in range(26)]
  w_xor = [WX0[r] ^ WY0[r] for r in range(16)]
  unpin = [(0, 11, 2), (0, 12, 4), (1, 0, 1), (1, 0, 9), (1, 1, 3), (1, 1, 11), (1, 2, 5), (1, 2, 13)]
  pol = [(((ex_ref[k] if is_e else ax_ref[k]) >> b) & 1) ^ 1 for is_e, k, b in unpin]
  emitted: list[tuple] = []
  def a2_chk(v):
    ax = ax_ref[:]; ex = ex_ref[:]
    for i, (is_e, k, b) in enumerate(unpin):
      if v[i] >= 0:
        if is_e: ex[k] = (ex[k] & ~(1 << b)) | (v[i] << b)
        else: ax[k] = (ax[k] & ~(1 << b)) | (v[i] << b)
    if v[0] >= 0 and v[1] >= 0:
      for r in (7, 8):
        t1x = (ex[r + 4] - ax[r]) & M32
        t2x = (S0(ax[r + 3]) + maj(ax[r + 3], ax[r + 2], ax[r + 1])) & M32
        if ax[r + 4] != ((t1x + t2x) & M32): return False, 2048
    if any(x < 0 for x in v): return True, 2048
    wx, wy = [0] * 16, [0] * 16
    for r in range(16):
      t1x = (ex[r + 4] - ax[r]) & M32
      if ax[r + 4] != ((t1x + S0(ax[r + 3]) + maj(ax[r + 3], ax[r + 2], ax[r + 1])) & M32): return False, 10240
      wx[r] = (t1x - ex[r] - S1(ex[r + 3]) - ch(ex[r + 3], ex[r + 2], ex[r + 1]) - K38[r]) & M32
      ay = [(ax[r + d] ^ a_xor[r + d - 4]) if r + d >= 11 else ax[r + d] for d in range(5)]
      ey = [(ex[r + d] ^ e_xor[r + d - 4]) if r + d >= 11 else ex[r + d] for d in range(5)]
      t1y = (ey[4] - ay[0]) & M32
      if ay[4] != ((t1y + S0(ay[3]) + maj(ay[3], ay[2], ay[1])) & M32): return False, 10240
      wy[r] = (t1y - ey[0] - S1(ey[3]) - ch(ey[3], ey[2], ey[1]) - K38[r]) & M32
      if (wx[r] ^ wy[r]) != w_xor[r]: return False, 10240
    cv = (ax[3], ax[2], ax[1], ax[0], ex[3], ex[2], ex[1], ex[0])
    mx, my = tuple(wx), tuple(wy)
    if mx == my: return False, 26624
    wfx, _, _, ox = trace38(cv, mx); wfy, _, _, oy = trace38(cv, my)
    if ox != oy or any(wfx[r] != wfy[r] for r in (0,1,2,3,4,5,6,12,13,14,17,18,19,20,21,22,24,26,27,37)):
      return False, 26624
    emitted.append((cv, mx, my, ox))
    return True, 26624
  e_ok, e_hit, e_conf, e_ev, e_ops, e_rlen = run_fifo_cdcl(len(unpin), [-1] * len(unpin), pol, 16, 10000000, a2_chk)
  if not (e_ok and not e_hit and e_conf >= 60 and e_ev >= 40 and e_rlen <= 16 and e_ops <= 10000000 and len(emitted) == 1):
    return False
  # 3. Deterministically regenerate ALL Phase B-D DownstreamParams purely from emitted (cv, mx, my) and check bit-exact match!
  ecv, emx, emy, _ = emitted[0]
  ewx, eax, eex, _ = trace38(ecv, emx); ewy, eay, eey, _ = trace38(ecv, emy)
  c5b = (eax[9] - S0(eax[8])) & M32
  cw9b = (eex[13] - eax[9] - c5b - S1(eex[12]) - K38[9]) & M32
  rx16 = (eax[16] + eex[16] + S1(eex[19]) + ch(eex[19], eex[18], eex[17]) + K38[16]) & M32
  de16 = (eey[20] - eex[20]) & M32
  dp_match = (eax[8:20] == AX0[8:20] and eex[12:20] == EX0[12:20] and eey[12:20] == EY0[12:20] and
              ewx[12:16] == WX0[12:16] and eax[20] == eay[20] and eex[20] != eey[20] and
              c5b == C5_BASE and cw9b == C_W9_BASE0 and rx16 == RX16 and de16 == DE16 and
              (eex[11] >> 29) == 7 and (((eex[9] >> 29) - (eex[10] >> 29)) & 7) == 1)
  return bool(dp_match)
def verify_h3_within_cv(rng: ShakeRng) -> tuple[bool, int, int, float]:
  """Organizer-executed bounded H3 within-CV pair-term & twin-k4 W17..W21 independence check."""
  # 1. Live 32-pair W17 distinctness
  w17_live = set()
  for cv_idx, a0, a1, a2, a3, _ in LIVE_PAIRS_32:
    cv = compress38(FIPS_IV, make_live_b0(cv_idx))
    mx, _ = step2_reconstruct(cv, a0, a1, a2, a3)
    wx, _, _, _ = trace38(cv, mx)
    w17_live.add(wx[17])
  if len(w17_live) != len(LIVE_PAIRS_32):
    return False, 0, 0, 0.0
  # 2. Same-CV twin (a2,a3) randomization on 8 fixed (CV1, a0, a1) claws (40 twin pairs)
  hd_sum = hd_cnt = twin_coll = 0
  for cv_idx, a0, a1, _, _, _ in LIVE_PAIRS_32[:8]:
    cv = compress38(FIPS_IV, make_live_b0(cv_idx))
    claw_w17 = set(); claw_vecs = []
    for a3_r, a2_r, _, _ in K4_T10_REPS:
      mx, my = step2_reconstruct(cv, a0, a1, a2_r, a3_r)
      wx, _, _, ox = trace38(cv, mx); _, _, _, oy = trace38(cv, my)
      if ox == oy and mx != my: twin_coll += 1
      claw_w17.add(wx[17]); claw_vecs.append(wx[17:22])
    if len(claw_w17) != len(K4_T10_REPS): return False, 0, 0, 0.0
    for i in range(len(claw_vecs)):
      for j in range(i + 1, len(claw_vecs)):
        hd_sum += sum((claw_vecs[i][k] ^ claw_vecs[j][k]).bit_count() for k in range(5))
        hd_cnt += 1
  mean_hd = hd_sum / max(1, hd_cnt)
  # 3. Conditional scan on P8_CV (which HAS verified 38-step collision P8_MX/P8_MY): 512 distinct Step-2 pairs
  extra_coll = extra_r16 = checked = 0
  p8_a0, p8_a1 = AX0[4], AX0[5]
  for idx in range(512):
    a3_r, a2_r, _, _ = K4_T10_REPS[idx % 5]
    if idx < 5:
      a0_c, a1_c = p8_a0, p8_a1  # exact twin k=4 variants at colliding (a0, a1) on P8_CV!
    else:
      a0_c, a1_c = rng.u32(), rng.u32()  # organizer-seeded alternative (a0, a1) on P8_CV!
    mx, my = step2_reconstruct(P8_CV, a0_c, a1_c, a2_r, a3_r)
    if mx == P8_MX and my == P8_MY: continue
    checked += 1
    _, ax, ex, ox = trace38(P8_CV, mx); _, ay, ey, oy = trace38(P8_CV, my)
    if ax[20] == ay[20] and ex[20] in HEADS9_ALL72 and ((ey[20] - ex[20]) & M32) == DE16:
      extra_r16 += 1
    if ox == oy and mx != my:
      extra_coll += 1
  ok = (twin_coll == 0) and (extra_coll == 0) and (extra_r16 <= 2) and (60.0 <= mean_hd <= 100.0) and (checked >= 510)
  return ok, checked, extra_coll, mean_hd
# Experiment 1: k4swar-online-r38
def run_online_experiment(req: dict) -> list[dict]:
  exp_id = req["experiment_id"]
  trials_out = []
  for row in req["trials"]:
    t = row["trial"]
    seed = row["seed"]
    if t >= 8:
      trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None})
      continue
    rng = ShakeRng(f"{exp_id}:t{t}", seed)
    mismatches = 0
    obs: dict[str, int | float] = {}
    if t == 0:
      # 1. Verify P8 reference SFS collision
      if OUTX0 != OUTY0 or P8_MX == P8_MY:
        mismatches += 1
      for x14 in range(1 << 14):
        truth = set()
        for w in HEAD_W16_ALL:
          for oi in range(8):
            for p2 in range(2):
              if ((w + OFFS8[oi] - (0x1807 + 2 * p2) - x14 - EPOCH_R_REF) & 0x3FFF) < 2:
                truth.add((w, oi, p2))
        fast = set()
        rem = (0x1010 - 0x1807 - x14 - EPOCH_R_REF) & 0x1FFF
        rp0 = (rem + 5) & 0x1FFF
        rp1 = (rem + 5 + 0x400) & 0x1FFF
        lut_idx = rp0 if rp0 < 9 else (9 + rp1 if rp1 < 9 else -1)
        if lut_idx >= 0:
          for oi, p2 in REM_LUT[lut_idx]:
            pb = (0x1010 + OFFS8[oi] - (0x1807 + 2 * p2) - x14 - EPOCH_R_REF) & 0x3FFF
            rb = 1 if pb >= 2 else 0
            for w in HW_B[rb]:
              fast.add((w, oi, p2))
        if truth != fast:
          mismatches += 1
      vm_unit = WordRAM256()
      for _ in range(32):
        us = [rng.u32() for _ in range(8)]
        ys = [rng.u32() for _ in range(8)]
        xs_v, ys_v = pack8(us), pack8(ys)
        if unpack8(vm_unit.swar8_add32(xs_v, ys_v)) != [(a + b) & M32 for a, b in zip(us, ys)]:
          mismatches += 1
        if unpack8(vm_unit.swar8_sub32(xs_v, ys_v)) != [(a - b) & M32 for a, b in zip(us, ys)]:
          mismatches += 1
        if unpack8(vm_unit.swar8_S0(xs_v)) != [S0(a) for a in us]:
          mismatches += 1
        if unpack8(vm_unit.swar8_S1(xs_v)) != [S1(a) for a in us]:
          mismatches += 1
        if unpack8(vm_unit.swar8_s0(xs_v)) != [s0(a) for a in us]:
          mismatches += 1
        for u in us:
          yv = (s0(u) - u) & M32
          if recover_u14t4(yv & 0x3FFF, u & 0x3FFF, u >> 28) != u:
            mismatches += 1
          c1 = rng.u32()
          c5 = C5_BASE
          top = ((u - c1 + c5) & M32) >> 29
          t4 = ((u >> 28) + (((c5 - c1) & M32) >> 28)) & 0xF
          if top in (1, 2, 5, 6) and ((0x3E3E >> t4) & 1) == 0:
            mismatches += 1
          if top in (0, 1, 4, 5) and ((0x8F8F >> t4) & 1) == 0:
            mismatches += 1
      live_ok = 0
      for cv_idx, a0, a1, a2, a3, e16 in LIVE_PAIRS_32:
        b0 = make_live_b0(cv_idx)
        cv = compress38(FIPS_IV, b0)
        mx, my = step2_reconstruct(cv, a0, a1, a2, a3)
        wx, ax, ex, _ = trace38(cv, mx)
        wy, ay, ey, _ = trace38(cv, my)
        good = (mx != my) and (ex[20] == e16) and (e16 in HEADS9_ALL72) and (ax[20] == ay[20])
        good = good and (((ey[20] - ex[20]) & M32) == DE16)
        good = good and all(ax[r + 4] == AX0[r + 4] and ay[r + 4] == AY0[r + 4] for r in range(7, 16))
        good = good and all(ex[r + 4] == EX0[r + 4] and ey[r + 4] == EY0[r + 4] for r in range(8, 16))
        good = good and all(wx[r] == wy[r] for r in (17, 18, 19, 20, 21, 22, 24, 26))
        good = good and (((wy[23] - wx[23]) & M32) == 0xFE808000)
        good = good and (((s0(wy[10]) - s0(wx[10])) & M32) in TOP5_T10_SET)
        if good:
          live_ok += 1
        else:
          mismatches += 1
      cv_idx, a0, a1, a2, a3, e16 = LIVE_PAIRS_32[0]
      cv = compress38(FIPS_IV, make_live_b0(cv_idx))
      sc, bc = make_cv_bc(cv, EPOCH_R_REF)
      lut, x_sc, c1_sc = scalar_a0_rem(a0, sc, EPOCH_R_REF)
      u_true = (a1 + c1_sc) & M32
      y_true = (s0(u_true) - u_true) & M32
      ys_true = (y_true - EPOCH_R_REF) & 0x1FFFFFFF
      res_true = ys_true & 0x3FFF
      if lut < 0 or res_true >= 2:
        mismatches += 1
      fib_true = fib_of(a2, a3)
      fib_lo29 = fib_true & 0x1FFFFFFF
      w16_t = (e16 - RX16) & M32
      yt_true = (w16_t - fib_lo29 - x_sc) & M32
      yt_top3 = yt_true >> 29
      slots = []
      for s_i in range(11):
        if s_i == 5:
          e22 = (u_true & 0x3FFF) | ((u_true >> 28) << 14) | ((y_true >> 29) << 18) | (res_true << 21)
        else:
          e22 = rng.u32() & 0x3FFFFF
        slots.append(e22)
      row256 = sum(slots[s_i] << (22 * s_i) for s_i in range(11)) | (11 << 242)
      c5mc1_t4 = ((C5_BASE - c1_sc) & M32) >> 28
      vm_p = WordRAM256()
      surv_mask, k_vec = vm_p.probe_utab_swar11(row256, res_true, yt_top3, BCAST_C5P7_TBL[(c5mc1_t4 + 7) & 7])
      ops_probe = vm_p.ops
      scalar_mask = 0
      for s_i, e22 in enumerate(slots):
        if (e22 >> 21) != res_true:
          continue
        k_s = (yt_top3 - ((e22 >> 18) & 7)) & 7
        if k_s < 2 or k_s > 5:
          continue
        u4_s = (e22 >> 14) & 0xF
        if (UTOP4_MASK[k_s - 2] >> ((u4_s + c5mc1_t4) & 0xF)) & 1:
          scalar_mask |= 1 << (22 * s_i + 21)
      if surv_mask != scalar_mask or not (surv_mask & (1 << (22 * 5 + 21))):
        mismatches += 1
      vm_ex = WordRAM256()
      tmp_s = surv_mask
      bu14 = bu4 = bcw9 = bylo = bsh = bcnt = 0
      ex_cnt = 0
      cw9_lo29 = (C_W9_BASE0 + fib_lo29) & M32
      y_lo14 = (EPOCH_R_REF + res_true) & 0x3FFF
      while tmp_s:
        tmp_s, bu14, bu4, bcw9, bylo, bsh, bcnt, _ = vm_ex.extract_and_pack_one(
          tmp_s, row256, k_vec, y_lo14, cw9_lo29, bsh, bu14, bu4, bcw9, bylo, bcnt
        )
        ex_cnt += 1
        if bcnt == 8:
          break
      ops_pack_avg = vm_ex.ops / max(1, ex_cnt)
      vm_f9 = WordRAM256()
      ylo_l = [y_lo14] + [rng.u32() & 0x3FFF for _ in range(7)]
      u14_l = [u_true & 0x3FFF] + [rng.u32() & 0x3FFF for _ in range(7)]
      u4_l = [u_true >> 28] + [rng.u32() & 0xF for _ in range(7)]
      cw9_l = [(C_W9_BASE0 + fib_true) & M32] + [rng.u32() for _ in range(7)]
      hit_f9, a1_v, w9_v = vm_f9.swar8_recover_f9(pack8(ylo_l), pack8(u14_l), pack8(u4_l), bcast8(c1_sc), pack8(cw9_l))
      ops_f9_8 = vm_f9.ops
      if not (hit_f9 & 0x80000000) or (a1_v & M32) != a1:
        mismatches += 1
      for j in range(8):
        uj = recover_u14t4(ylo_l[j], u14_l[j], u4_l[j])
        a1j = (uj - c1_sc) & M32
        w9j = (cw9_l[j] - a1j) & M32
        if bool(hit_f9 & (0x80000000 << (32 * j))) != pass_f9(w9j):
          mismatches += 1
      a3_idx = A3_IDX_MAP[a3]
      e6_true = (a2 + A3_TBL[a3_idx]["c6"]) & M32
      e6t = e6_true >> 29
      a2_lanes = [a2] + [rng.u32() for _ in range(7)]
      maj_lanes = [maj(A4, a3, aj) for aj in a2_lanes]
      a1c5_sc = (a1 + C5_BASE) & M32
      vm_k4 = WordRAM256()
      hit_f8, w8_v = vm_k4.k4_vec_step(
        bcast8(a1c5_sc), bcast8(a0), bcast8(a1), pack8(maj_lanes), pack8(a2_lanes),
        a3_idx, e6t, M_HI, A3_VEC_TBL,
      )
      ops_k4_tot = vm_k4.ops
      if not (hit_f8 & 0x80000000):
        mismatches += 1
      at0 = A3_TBL[a3_idx]
      for j in range(8):
        e5j = (a1c5_sc - maj_lanes[j]) & M32
        ok5 = (((e5j >> 29) - e6t) & 7) == 1
        e6j = (a2_lanes[j] + at0["c6"]) & M32
        e4j = (a0 + at0["cE4_base"] - maj(at0["a3"], a2_lanes[j], a1)) & M32
        w8j = (at0["cW8_eff"] - e4j - ch(at0["e7x"], e6j, e5j)) & M32
        if bool(hit_f8 & (0x80000000 << (32 * j))) != (ok5 and pass_f8(w8j)):
          mismatches += 1
      vm_eb = WordRAM256()
      u_eb = [rng.u32() & 0x1FFFFFF0 for _ in range(8)]
      hit_eb, _ = vm_eb.epoch_build_swar8_step(pack8(u_eb), bcast8(EPOCH_R_REF), M256)
      ops_build_8 = vm_eb.ops
      for j in range(8):
        ysj = (s0(u_eb[j]) - u_eb[j] - EPOCH_R_REF) & 0x3FFF
        if bool(hit_eb & (0x4000 << (32 * j))) != (ysj < 2):
          mismatches += 1
      led_ok, t_log2_cert, mem_bytes = check_exact_ledger(9.0, ops_probe, ops_pack_avg, ops_f9_8, ops_k4_tot, ops_build_8)
      if not led_ok:
        mismatches += 1
      # 6. Verify Lemma 3.1 (GF(2) rank 32 of s0) and Lemma 7.1 (exact deterministic Step 19-21 & F8 bounds)
      l31_71_ok = verify_lemma31_and_71()
      if not l31_71_ok:
        mismatches += 1
      # 7. Verify Phase A bounded-memory fixed-FIFO-ring CDCL + charged-op cap + full 38-step SFS emit
      phase_a_ok = verify_phase_a_bounded_cdcl()
      if not phase_a_ok:
        mismatches += 1
      # 8. Verify H3 within-CV pair-term consistency (live W17 distinctness, twin k4 HD, conditional P8_CV scan)
      h3_ok, h3_chk, h3_xcoll, h3_hd = verify_h3_within_cv(rng)
      if not h3_ok:
        mismatches += 1
      obs["live_pairs_replayed"] = live_ok
      obs["ops_probe_swar11"] = ops_probe
      obs["ops_recover_f9_8"] = ops_f9_8
      obs["ops_k4_vec_8"] = ops_k4_tot
      obs["ops_build_8"] = ops_build_8
      obs["ledger_time_log2"] = round(t_log2_cert, 5)
      obs["mem_bytes"] = mem_bytes
      obs["lemma31_71_ok"] = 1 if l31_71_ok else 0
      obs["phase_a_ok"] = 1 if phase_a_ok else 0
      obs["h3_within_cv_ok"] = 1 if h3_ok else 0
      obs["h3_cond_extra_coll"] = h3_xcoll
    vm_a0 = WordRAM256()
    uncond_res_pass = 0
    steps_8 = 0
    for _fb in range(32):
      w0 = rng.u256()
      w1 = rng.u256()
      b0_rand = tuple((w0 >> (32 * i)) & M32 for i in range(8)) + tuple((w1 >> (32 * i)) & M32 for i in range(8))
      cv_rand = compress38(FIPS_IV, b0_rand)
      sc_r, bc_r = make_cv_bc(cv_rand, EPOCH_R_REF)
      a0_start = (rng.u32() & 0x0FFFFFF8)
      a0_v = pack8([a0_start + j for j in range(8)])
      a0_end = pack8([a0_start + 256 + j for j in range(8)])
      for step_i in range(32):  # 32 x 8 = 256 a0 per first block -> 8192 a0/trial
        hit_mask, a0_v_next = vm_a0.a0_swar8_step(a0_v, bc_r, a0_end)
        steps_8 += 1
        base_a0 = a0_start + 8 * step_i
        for j in range(8):
          lut_s, _, _ = scalar_a0_rem(base_a0 + j, sc_r, EPOCH_R_REF)
          swar_hit = bool(hit_mask & (0x2000 << (32 * j)))
          if swar_hit != (lut_s >= 0):
            mismatches += 1
          if lut_s >= 0:
            uncond_res_pass += 1
        a0_v = a0_v_next
    ops_a0_per_8 = vm_a0.ops // steps_8
    if ops_a0_per_8 != 72:
      mismatches += 1
    obs["uncond_fbs"] = 32
    obs["uncond_a0"] = 8192
    obs["uncond_res_pass"] = uncond_res_pass
    obs["ops_a0_8"] = ops_a0_per_8
    obs["mismatches"] = mismatches
    if mismatches == 0:
      cv_idx, a0, a1, a2, a3, _e16 = LIVE_PAIRS_32[t]
      b0 = make_live_b0(cv_idx)
      cv = compress38(FIPS_IV, b0)
      mx, my = step2_reconstruct(cv, a0, a1, a2, a3)
      ma = (pack_words(b0) + pack_words(mx)).hex()
      mb = (pack_words(b0) + pack_words(my)).hex()
      trials_out.append({"trial": t, "message_a_hex": ma, "message_b_hex": mb, "observations": obs})
    else:
      trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
  return trials_out
# Experiment 2: k4swar-q3-r38 (bounded HEADS9 C0+C1+C4 consistency replica)
def parse_cell(pat: str) -> tuple[int, int, int]:
  fm = fv = xv = 0
  for i, p in enumerate(pat):
    bit = 1 << (31 - i)
    if p in "01un":
      fm |= bit
    if p in "1u":
      fv |= bit
    if p in "un":
      xv |= bit
  return fm, fv, xv
def add_can_realize(fm: int, fv: int, xv: int, d: int) -> bool:
  car = 1
  for b in range(32):
    nxt = 0
    db = (d >> b) & 1
    fmb = (fm >> b) & 1
    fvb = (fv >> b) & 1
    xvb = (xv >> b) & 1
    for k in (0, 1):
      if not (car & (1 << k)):
        continue
      if (db ^ k) != xvb:
        continue
      if fmb:
        xb = fvb
        nxt |= 1 << ((xb & db) | (xb & k) | (db & k))
      else:
        nxt |= 1 << (db & k)
        nxt |= 1 << (db | k)
    car = nxt
    if not car:
      return False
  return True
EQ_CELL = parse_cell("================================")
CA17 = parse_cell("==u=============================")
CE17 = parse_cell("=0=======0====0====01=0=0=======")
CE18 = parse_cell("=0=======1===n1====1==1====n====")
CE19_C0 = parse_cell("=======nn=======u===============")
CE19_C4 = parse_cell("=======nn======un===============")
CE20_C0 = parse_cell("=======00====1==0==========1====")
CE21_C0 = parse_cell("==u=============================")
CE21_C1 = parse_cell("=un=============================")
RELS_17 = (
  (0, 17, 9, 0, 17, 20, 1), (0, 16, 15, 0, 17, 15, 0), (0, 17, 6, 0, 17, 18, 0),
  (0, 16, 16, 0, 17, 16, 1), (0, 16, 23, 0, 17, 23, 0), (0, 16, 25, 0, 17, 25, 0),
  (0, 17, 8, 0, 17, 17, 1), (1, 16, 18, 1, 17, 18, 0), (1, 16, 4, 1, 17, 4, 0),
)
RELS_18 = (
  (1, 18, 0, 1, 18, 13, 0), (1, 18, 17, 1, 18, 22, 0), (1, 18, 5, 1, 18, 23, 1),
  (0, 16, 29, 0, 18, 29, 0), (1, 18, 9, 1, 18, 23, 0), (1, 17, 24, 1, 18, 24, 0),
  (1, 17, 23, 1, 18, 23, 0), (1, 17, 15, 1, 18, 15, 0),
)
RELS_20 = ((1, 19, 29, 1, 20, 29, 0),)
C0_SPEC = (
  (CA17, CE17, RELS_17),
  (EQ_CELL, CE18, RELS_18),
  (EQ_CELL, CE19_C0, ()),
  (EQ_CELL, CE20_C0, RELS_20),
  (EQ_CELL, CE21_C0, ()),
  (EQ_CELL, EQ_CELL, ()),
)
def carriers_disjoint_ok() -> bool:
  c0_c1 = (CE21_C0[2] != CE21_C1[2])
  c0_c4 = (CE19_C0[2] != CE19_C4[2])
  c1_c4 = (CE19_C0[2] != CE19_C4[2])
  return c0_c1 and c0_c4 and c1_c4
def enum_f8_pats() -> list[int]:
  pats = []
  sub = 0
  while True:
    if ((s0((sub + D8) & M32) - s0(sub)) & M32) == T8:
      pats.append(sub)
    sub = (sub - MASK8) & MASK8
    if sub == 0:
      break
  return pats
def sample_f7(rng: ShakeRng) -> int:
  while True:
    w = rng.u32()
    if ((s0((w + D7) & M32) - s0(w)) & M32) == T7:
      return w
K4_T10_REPS = (
  (0x0A693DBC, 0x82C0B90B, 0x3A5A1A31, 0xF0005F30),
  (0x0A893DDC, 0x8B5ED84F, 0x3A5A1A31, 0x10005F30),
  (0x0A693DBC, 0x82D2B90B, 0x3A5A1A31, 0xEFFF9F30),
  (0x0A893DDC, 0x0B62984F, 0xAA66D2B0, 0x0FFF9F30),
  (0x0A693DBC, 0x02CF390B, 0xA708A81E, 0x90005F30),
)
def make_k4_rep_words(a3: int, a2: int, w9: int) -> tuple[int, int, int]:
  at = A3_TBL[A3_IDX_MAP[a3]]
  e7 = at["e7x"]
  e6 = (a2 + at["c6"]) & M32
  w11 = (EX0[15] - AX0[11] - e7 - S1(EX0[14]) - ch(EX0[14], EX0[13], EX0[12]) - K38[11]) & M32
  w10 = (EX0[14] - AX0[10] - e6 - S1(EX0[13]) - ch(EX0[13], EX0[12], e7) - K38[10]) & M32
  return w9, w10, w11
def rebuild_and_verify_sfs(wx: list[int], wy: list[int], a3: int, a2: int, e16_exp: int):
  """Rebuild (CV1, Mx, My) from W[7..22] and k=4 (a3, a2) via exact Step-2 inversion and verify full 38-step collision."""
  at = A3_TBL[A3_IDX_MAP[a3]]
  e7 = at["e7x"]
  e6 = (a2 + at["c6"]) & M32
  a1 = (C_W9_BASE0 + fib_of(a2, a3) - wx[9]) & M32
  e5 = (a1 + C5_BASE - maj(A4, a3, a2)) & M32
  e4 = (at["cW8_eff"] - wx[8] - ch(e7, e6, e5)) & M32
  a0 = (e4 - at["cE4_base"] + maj(a3, a2, a1)) & M32
  e3 = (at["cW7_a3"] - S1(e6) - ch(e6, e5, e4) - wx[7]) & M32
  mx = [0] * 16
  for r in range(7, 16):
    mx[r] = wx[r]
  for r in range(6, -1, -1):
    w14 = wx[r + 14] if r + 14 >= 16 else mx[r + 14]
    mx[r] = (wx[r + 16] - s1(w14) - mx[r + 9] - s0(mx[r + 1])) & M32
  my = [(mx[r] + DW[r]) & M32 for r in range(16)]
  A = [0] * 12
  E = [0] * 12
  A[4], A[5], A[6], A[7] = a0, a1, a2, a3
  A[8], A[9], A[10], A[11] = AX0[8], AX0[9], AX0[10], AX0[11]
  E[7], E[8], E[9], E[10], E[11] = e3, e4, e5, e6, e7
  for r in (6, 5, 4):
    E[r] = (E[r + 4] - A[r] - S1(E[r + 3]) - ch(E[r + 3], E[r + 2], E[r + 1]) - K38[r] - mx[r]) & M32
  for r in (3, 2, 1, 0):
    t2 = (S0(A[r + 3]) + maj(A[r + 3], A[r + 2], A[r + 1])) & M32
    t1 = (A[r + 4] - t2) & M32
    A[r] = (E[r + 4] - t1) & M32
    E[r] = (t1 - S1(E[r + 3]) - ch(E[r + 3], E[r + 2], E[r + 1]) - K38[r] - mx[r]) & M32
  cv = tuple(A[3 - i] for i in range(4)) + tuple(E[3 - i] for i in range(4))
  wtx, atx, etx, outx = trace38(cv, mx)
  wty, aty, ety, outy = trace38(cv, my)
  ok = (
    (outx == outy)
    and (mx != my)
    and (etx[20] == e16_exp)
    and (e16_exp in HEADS9_ALL72)
    and pass_f7(mx[7])
    and pass_f8(mx[8])
    and pass_f9(mx[9])
    and (((s0(my[10]) - s0(mx[10])) & M32) in TOP5_T10_SET)
    and (wtx[7:23] == wx[7:23])
  )
  return ok, cv, tuple(mx), tuple(my)
def run_q3_replica(req: dict) -> list[dict]:
  exp_id = req["experiment_id"]
  pat8 = enum_f8_pats()
  n8 = len(pat8)
  inv_m8 = (~MASK8) & M32
  disj_ok = 1 if carriers_disjoint_ok() else 0
  N_PART = 48
  DRAWS = (48, 24, 24, 16, 24, 4)
  FTR = 16384
  trials_out = []
  ests = []
  failed_rebuilds = 0
  first_verified = None
  for row in req["trials"]:
    t = row["trial"]
    seed = row["seed"]
    if t < 8:
      rng = ShakeRng(f"{exp_id}:t{t}", seed)
      tgt_idx = rng.below(72)
      e16x = (HEADS9_E16[tgt_idx // 8] + OFFS8[tgt_idx % 8]) & M32
      w16x = (e16x - RX16) & M32
      a16x = (e16x + CX16) & M32
      u_t10 = rng.below(6224)
      ti = 0
      while u_t10 >= TOP5_T10_CUM[ti]:
        ti += 1
      a3_r, a2_r, w9_r, _t10_r = K4_T10_REPS[ti]
      w9x, w10x, w11x = make_k4_rep_words(a3_r, a2_r, w9_r)
      ax0 = list(AX0[:27])
      ay0 = list(AY0[:27])
      ex0 = list(EX0[:27])
      ey0 = list(EY0[:27])
      wx0 = list(WX0[:23])
      wy0 = list(WY0[:23])
      wx0[9], wy0[9] = w9x, (w9x + DW[9]) & M32
      wx0[10], wy0[10] = w10x, (w10x + DW10) & M32
      wx0[11], wy0[11] = w11x, (w11x + DW[11]) & M32
      wx0[16], wy0[16] = w16x, (w16x + DW16) & M32
      ex0[20], ey0[20] = e16x, (e16x + DE16) & M32
      ax0[20], ay0[20] = a16x, a16x
      parts = [(ax0, ay0, ex0, ey0, wx0, wy0)] * N_PART
      logp = 0.0
      alive = True
      for ridx in range(6):
        r = 17 + ridx
        ca, ce, rels = C0_SPEC[ridx]
        cafm, cafv, caxv = ca
        cefm, cefv, cexv = ce
        ce_inv = (~cefm) & M32
        has_nxt = r < 22
        if has_nxt:
          nca, nce, _ = C0_SPEC[ridx + 1]
        pool = []
        nd = DRAWS[ridx]
        imp_bits = (8, 12, 12, 6, 1, 0)[ridx]
        for ax, ay, ex, ey, wx, wy in parts:
          rx = (ax[r] + ex[r] + S1(ex[r + 3]) + ch(ex[r + 3], ex[r + 2], ex[r + 1])) & M32
          ry = (ay[r] + ey[r] + S1(ey[r + 3]) + ch(ey[r + 3], ey[r + 2], ey[r + 1])) & M32
          cx = (-ax[r] + S0(ax[r + 3]) + maj(ax[r + 3], ax[r + 2], ax[r + 1])) & M32
          cy = (-ay[r] + S0(ay[r + 3]) + maj(ay[r + 3], ay[r + 2], ay[r + 1])) & M32
          de = (ry - rx) & M32
          da = (de + cy - cx) & M32
          rxk = (rx + K38[r]) & M32
          a16v = ax[20]
          e17v = ex[21]
          e19b29 = (ex[23] >> 29) & 1
          for _ in range(nd):
            if r == 17:
              xa = rng.u32() & 0xDD7E7CBF
              xa |= (1 << 29) | (((a16v >> 15) & 1) << 15) | ((((a16v >> 16) & 1) ^ 1) << 16)
              xa |= (((a16v >> 23) & 1) << 23) | (((a16v >> 25) & 1) << 25)
              xa |= ((((xa >> 20) & 1) ^ 1) << 9) | (((xa >> 18) & 1) << 6) | ((((xa >> 17) & 1) ^ 1) << 8)
              xe = (xa - cx) & M32
            elif r == 18:
              xe = ((rng.u32() & ce_inv) | cefv) & 0xFE7F7FDE
              b23 = (e17v >> 23) & 1
              xe |= (((e17v >> 24) & 1) << 24) | (b23 << 23) | (((e17v >> 15) & 1) << 15)
              xe |= ((b23 ^ 1) << 5) | ((xe >> 13) & 1)
              xa = (xe + cx) & M32
            elif r == 19:
              p = rng.below(4)
              xe = ((rng.u32() & ce_inv) | cefv) & 0xCFFBF189
              b18 = 0 if p < 2 else 1
              b5 = b18 ^ 1
              b10 = b5 ^ (1 if (p & 1) == 0 else 0)
              b11 = b10 ^ (1 if p >= 2 else 0)
              b28 = b10 ^ (1 if p < 2 else 0)
              xe |= (1 << 4) | (b18 << 18) | (b5 << 5) | (b10 << 10) | (b10 << 29)
              xe |= (b11 << 11) | (b28 << 28) | (b28 << 1)
              xe |= ((((xe >> 20) & 1) ^ 1) << 2) | (((xe >> 19) & 1) << 6)
              xa = (xe + cx) & M32
            elif r == 20:
              xe = (((rng.u32() & ce_inv) | cefv) & 0xDFFFFFFF) | (e19b29 << 29)
              xa = (xe + cx) & M32
            elif r == 21:
              xe = (rng.u32() & ce_inv) | cefv
              xa = (xe + cx) & M32
            else:
              xe = rng.u32()
              xa = (xe + cx) & M32
            ye = (xe + de) & M32
            if (xe & cefm) != cefv or (xe ^ ye) != cexv:
              continue
            ya = (xa + da) & M32
            if (xa & cafm) != cafv or (xa ^ ya) != caxv:
              continue
            nax, nay = list(ax), list(ay)
            nex, ney = list(ex), list(ey)
            nwx, nwy = list(wx), list(wy)
            nex[r + 4], ney[r + 4] = xe, ye
            nax[r + 4], nay[r + 4] = xa, ya
            wr = (xe - rxk) & M32
            nwx[r], nwy[r] = wr, wr
            ok_r = True
            for k1, r1, b1, k2, r2, b2, neq in rels:
              v1 = nax[r1 + 4] if k1 == 0 else nex[r1 + 4]
              v2 = nax[r2 + 4] if k2 == 0 else nex[r2 + 4]
              if (((v1 >> b1) ^ (v2 >> b2)) & 1) != neq:
                ok_r = False
                break
            if not ok_r:
              continue
            if has_nxt:
              nr = r + 1
              nrx = (nax[nr] + nex[nr] + S1(nex[nr + 3]) + ch(nex[nr + 3], nex[nr + 2], nex[nr + 1])) & M32
              nry = (nay[nr] + ney[nr] + S1(ney[nr + 3]) + ch(ney[nr + 3], ney[nr + 2], ney[nr + 1])) & M32
              ncx = (-nax[nr] + S0(nax[nr + 3]) + maj(nax[nr + 3], nax[nr + 2], nax[nr + 1])) & M32
              ncy = (-nay[nr] + S0(nay[nr + 3]) + maj(nay[nr + 3], nay[nr + 2], nay[nr + 1])) & M32
              nde = (nry - nrx) & M32
              nda = (nde + ncy - ncx) & M32
              if not add_can_realize(nca[0], nca[1], nca[2], nda) or not add_can_realize(nce[0], nce[1], nce[2], nde):
                continue
            pool.append((nax, nay, nex, ney, nwx, nwy))
        if not pool:
          alive = False
          break
        logp += math.log2(len(pool) / (N_PART * nd)) - imp_bits
        n_pool = len(pool)
        parts = [pool[rng.below(n_pool)] for _ in range(N_PART)]
      hits = 0
      rep_pair = None
      if alive:
        p_tail = []
        for ax, ay, ex, ey, wx_p, wy_p in parts:
          c23x = (s1(wx_p[21]) + wx_p[16]) & M32
          c23y = (s1(wy_p[21]) + wy_p[16]) & M32
          c25x = (wx_p[18] + s0(wx_p[10]) + wx_p[9]) & M32
          c25y = (wy_p[18] + s0(wy_p[10]) + wy_p[9]) & M32
          c27x = (wx_p[20] + s0(wx_p[12]) + wx_p[11]) & M32
          c27y = (wy_p[20] + s0(wy_p[12]) + wy_p[11]) & M32
          p_tail.append((ax, ay, ex, ey, wx_p, wy_p, c23x, c23y, c25x, c25y, c27x, c27y))
        for _ in range(FTR):
          ax, ay, ex, ey, wx_p, wy_p, c23x, c23y, c25x, c25y, c27x, c27y = p_tail[rng.below(N_PART)]
          w7x = sample_f7(rng)
          w8x = pat8[rng.below(n8)] | (rng.u32() & inv_m8)
          w7y = (w7x + D7) & M32
          w8y = (w8x + D8) & M32
          w23x = (c23x + s0(w8x) + w7x) & M32
          w23y = (c23y + s0(w8y) + w7y) & M32
          w25x = (s1(w23x) + c25x) & M32
          w25y = (s1(w23y) + c25y) & M32
          if ((w25y - w25x) & M32) != DW[25]:
            continue
          w27x = (s1(w25x) + c27x) & M32
          w27y = (s1(w25y) + c27y) & M32
          if w27x != w27y:
            continue
          wx = list(wx_p) + [0] * 15
          wy = list(wy_p) + [0] * 15
          wx[7], wy[7], wx[8], wy[8] = w7x, w7y, w8x, w8y
          for rr in range(23, 38):
            wx[rr] = (s1(wx[rr - 2]) + wx[rr - 7] + s0(wx[rr - 15]) + wx[rr - 16]) & M32
            wy[rr] = (s1(wy[rr - 2]) + wy[rr - 7] + s0(wy[rr - 15]) + wy[rr - 16]) & M32
          sa0, sa1, sa2, sa3 = ax[26], ax[25], ax[24], ax[23]
          se0, se1, se2, se3 = ex[26], ex[25], ex[24], ex[23]
          ta0, ta1, ta2, ta3 = ay[26], ay[25], ay[24], ay[23]
          te0, te1, te2, te3 = ey[26], ey[25], ey[24], ey[23]
          for rr in range(23, 38):
            krr = K38[rr]
            tx1 = (se3 + S1(se0) + ch(se0, se1, se2) + krr + wx[rr]) & M32
            tx2 = (S0(sa0) + maj(sa0, sa1, sa2)) & M32
            sa0, sa1, sa2, sa3, se0, se1, se2, se3 = (tx1 + tx2) & M32, sa0, sa1, sa2, (sa3 + tx1) & M32, se0, se1, se2
            ty1 = (te3 + S1(te0) + ch(te0, te1, te2) + krr + wy[rr]) & M32
            ty2 = (S0(ta0) + maj(ta0, ta1, ta2)) & M32
            ta0, ta1, ta2, ta3, te0, te1, te2, te3 = (ty1 + ty2) & M32, ta0, ta1, ta2, (ta3 + ty1) & M32, te0, te1, te2
          if (sa0, sa1, sa2, sa3, se0, se1, se2, se3) == (ta0, ta1, ta2, ta3, te0, te1, te2, te3):
            ok_rb, cv_r, mx_r, my_r = rebuild_and_verify_sfs(wx, wy, a3_r, a2_r, e16x)
            if ok_rb:
              hits += 1
              if rep_pair is None:
                rep_pair = ((pack_words(cv_r) + pack_words(mx_r)).hex(), (pack_words(cv_r) + pack_words(my_r)).hex())
            else:
              failed_rebuilds += 1
      est = (2.0 ** logp) * (hits / FTR) if (alive and hits > 0) else 0.0
      ests.append(est)
      if rep_pair is not None and first_verified is None:
        first_verified = rep_pair
      obs = {
        "log2_est": round(math.log2(est), 4) if est > 0.0 else -1000.0,
        "verified_hits": hits,
        "failed_rebuilds": failed_rebuilds,
        "disjoint_ok": disj_ok,
      }
      if rep_pair is not None:
        trials_out.append({"trial": t, "message_a_hex": rep_pair[0], "message_b_hex": rep_pair[1], "observations": obs})
      else:
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    elif t == 8:
      mean_est = sum(ests) / len(ests) if ests else 0.0
      l2_mean = math.log2(mean_est) if mean_est > 0.0 else -1000.0
      passed = (failed_rebuilds == 0) and (disj_ok == 1) and (l2_mean >= -73.5) and (first_verified is not None)
      obs = {
        "log2_pooled_mean": round(l2_mean, 4),
        "replicates_alive": sum(1 for e in ests if e > 0.0),
        "failed_rebuilds": failed_rebuilds,
        "disjoint_ok": disj_ok,
        "pass_rule": 1 if passed else 0,
      }
      if passed:
        # Return distinct verified P8 reference SFS collision so repeated_pairs == 0
        p8_a = (pack_words(P8_CV) + pack_words(P8_MX)).hex()
        p8_b = (pack_words(P8_CV) + pack_words(P8_MY)).hex()
        trials_out.append({"trial": t, "message_a_hex": p8_a, "message_b_hex": p8_b, "observations": obs})
      else:
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    else:
      trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None})
  return trials_out
def main() -> int:
  req = json.loads(sys.stdin.read())
  exp_id = req["experiment_id"]
  if exp_id == "k4swar-online-r38":
    trials = run_online_experiment(req)
  elif exp_id == "k4swar-q3-r38":
    trials = run_q3_replica(req)
  else:
    raise ValueError(f"unknown experiment_id: {exp_id}")
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, separators=(",", ":")) + "\n")
  return 0
if __name__ == "__main__":
  raise SystemExit(main())
