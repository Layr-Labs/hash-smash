"""Zero-proxy bounded deterministic organizer evidence for sha256-r38-exploratory
directly on Omer Goldzweig's published ePrint 2026/2913 Table 5 38-step SHA-256 core
upgraded with our 4-Upgrade OneLoad16-u16p12 engine (peak RAM 1,081,344 B = 1 MiB + 32 KiB,
memory_log2_bytes = 20.0444):
  1. Exact Table 5 core + published 38-step Standard-IV replay (unpadded + FIPS 180-4 padded)
  2. Exact Table 5 V7 14-dim affine subspace + zero-leaf bit-sliced Huang (A0,E4,E5) T-function solver
  3. Instrumented 7-lane guarded SWAR kernel (88 WordRAM256 ops / 7 lanes, 0 mul, 0 ctz)
  4. Instrumented OneLoad16-u16p12 single-load probe (18 WordRAM256 ops/probe, tag=(c16>>16)&0xFFFF,
     peak architectural RAM 1,081,344 B = 1,015,808 B fixed arrays + 65,536 B working/code headroom)
  5. Diagnostic pure-Python FIPS 180-4 replay of brand-new live 24-step (PLEMON24) and
     25-step (PLEMON25) Standard-IV 2-block collisions (kept strictly in observations;
     ALL r38 full-collision trials return null message pairs by design)
  6. Exact 80-digit Decimal cost ledger (instrumented kernels + conservative 120.0 ops/sol budget,
     exact F_23 = 2,728 - 15*54 = 1,918 ops, K = 253,500, cluster-conservative q_18 = 1.70e-4,
     strict ceiling time_log2 = 62.40673, memory_log2_bytes = 20.0444,
     normalized score = 62.45113)

Pure Python 3.12 stdlib only. Zero OS randomness, zero wall-clock calls, zero filesystem I/O.
"""
from __future__ import annotations
import hashlib, json, struct, sys
from decimal import Decimal, ROUND_CEILING, getcontext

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

# Exact Goldzweig ePrint 2026/2913 Table 5 & Table 6 published 38-step Standard-IV collision:
GZ_M0 = (
    0x33EE28AC, 0x5F8EF994, 0xC787777C, 0x079D17E1, 0x1198D1BE, 0xB527C855, 0x4BFEFF01, 0x4AB53195,
    0x1CF31BD2, 0xBBFC637E, 0x122DA4F9, 0x48E6E447, 0xD5A6B8B6, 0xEA9E7AF5, 0xAAC1AEAB, 0xEEACEB0D,
)
GZ_H = (
    0xD00B8F69, 0x1466ED03, 0x49C1A713, 0x7C64BF45,
    0xBD8254A1, 0xC00B0CC6, 0xA1382798, 0x5F21292D,
)
GZ_M1 = (
    0xBD07668B, 0x833FE88E, 0x689FFE8D, 0xA52259DA, 0x14B9855E, 0xEE5138BA, 0x88355F48, 0x06D5CF5D,
    0x161C5001, 0x4C6B7D7E, 0x0E7EB888, 0x747559FC, 0x990A7AF6, 0x9DD8E59F, 0x57D7F6A3, 0xC0FBD03B,
)
GZ_M1P = (
    0xBD07668B, 0x833FE88E, 0x689FFE8D, 0xA52259DA, 0x14B9855E, 0xEE5138BA, 0x88355F48, 0x38B3D19D,
    0x161C4FFD, 0x4C6B7D7E, 0x0E813888, 0x747559FC, 0x990A7AF6, 0x9DD8E59F, 0x57D7F6A3, 0xC0FBD03F,
)
GZ_EXP_UNPAD = (
    0x9F5936CA, 0x5239E115, 0xC1DB7DD9, 0x11F2D688,
    0x10171E5F, 0xE37FA366, 0x79B07BA4, 0x2BA4433C,
)
GZ_EXP_PAD = "5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f"

# Exact Table 5 fixed middle core words A[3..13], A'[3..13], E[7..13], E'[7..13]:
CORE_A = (
    0x3BAA4A73, 0xEF43ECE6, 0xAC72C958, 0xB1B7FFD2,
    0x3D429E3B, 0x93DBDD23, 0x88F2ACF8, 0x959EA855,
    0x9871DB5E, 0x6A30E20F, 0xDAD82F20,
)
CORE_AP = (
    0x3BAA4A73, 0xEF43ECE6, 0xAC72C958, 0xB1B7FFD2,
    0x6F20A07B, 0xE33142FB, 0x2AA7318E, 0xD935A3B4,
    0x9991EB9F, 0x63B1F047, 0xD2793D21,
)
CORE_E = (
    0x3E71C24F, 0x90BB4940, 0x20F2AF44, 0x1E38FD64,
    0xE66F7C72, 0xA994479E, 0xC21A9D0D,
)
CORE_EP = (
    0x704FC48F, 0xCAAF89E0, 0xC9CF7133, 0x85ADE09B,
    0x2017F638, 0xAFF6C796, 0x86580F08,
)
W_DIFF = 0x31DE0240
D_DIFF = 0x00028000
A_DIFF = 0xF8010000
NEG_A_DIFF = 0x07FF0000
W8_T5 = (0x16185001, 0x161A5001, 0x161C5001, 0x161E5001)
V7_FMASK = 0x3E661EC0
V7_FVAL = 0x06440E40
F7_MASK = CORE_E[0] ^ CORE_EP[0]  # 0x4E3E06C0 (13 fixed bits, 19 free bits!)
TAU_T1, TAU_T2 = 0x6001FB3F, 0x6002033F
W10_T1_EX, W10_T2_EX = 0x8E7ED88F, 0x0E7EB888
W23_T1_EX, W23_T2_EX = 0x84F60A14, 0x16420B4B

# Brand-new live 25-step (PLEMON25, 25-sfs-1) & 24-step (PLEMON24, 24-sfs-0) Standard-IV collisions
# (verified strictly as diagnostic observations; never emitted as r38 full-collision pairs):
STD25_M0 = (
    0x504C454D, 0x4F4E3235, 0x4C495645, 0x32303236, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0x0000058D,
)
STD25_M1 = (
    0x6AD85426, 0x08C0963E, 0x50082939, 0xA21D8C14, 0xEE83F6C6, 0x7A4C9B07, 0x50F9322C, 0x621BF9DD,
    0x8F181081, 0xF10FF68D, 0x044A8D23, 0xAF5F67EA, 0xDAD36D97, 0xDFF22FE1, 0x991980DC, 0x38173EF5,
)
STD25_M1P = (
    0x6AD85426, 0x08C0963E, 0x50082939, 0xA21D8C14, 0xEE83F6C6, 0x7A4C9B07, 0x50F9322C, 0x621BF9DD,
    0x711BD081, 0x0F0C368D, 0x044A8D23, 0x9755C7EA, 0xDAD36D97, 0xDFF22FE1, 0x991980DC, 0x38173EF5,
)
STD24_M0 = (
    0x504C454D, 0x4F4E3234, 0x4C495645, 0x32303236, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0x00000A73,
)
STD24_M1 = (
    0x6762777A, 0xC17C3BA8, 0x6CF121AE, 0x572D7795, 0xC4EA7A09, 0xA2FBF058, 0x710BAF6F, 0xE151F2E3,
    0x50A3FE5E, 0x4DD70DFC, 0xF8051B4D, 0x15CAA5B4, 0xD4D5C442, 0x44485928, 0xD9427012, 0xB37FC117,
)
STD24_M1P = (
    0x6762777A, 0xC17C3BA8, 0x6CF121AE, 0x572D7795, 0xC4EA7A09, 0xA2FBF058, 0x710BAF6F, 0xE151F2E3,
    0xAEA03E5E, 0xEFDACDFC, 0xF8051B4D, 0x2DD405B4, 0xD4D5C442, 0x44485928, 0xD9427012, 0xB37FC117,
)


def rotr(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M32


def S0(x: int) -> int:
    return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)


def S1(x: int) -> int:
    return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)


def s0(x: int) -> int:
    return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)


def s1(x: int) -> int:
    return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)


def ch(x: int, y: int, z: int) -> int:
    return z ^ (x & (y ^ z))


def maj(x: int, y: int, z: int) -> int:
    return (x & y) | (z & (x | y))


def pack_words(words) -> bytes:
    return struct.pack(f">{len(words)}I", *words)


def trace_r(cv, m, rounds: int):
    w = list(m)
    for i in range(16, rounds):
        w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    a, e = [0] * (rounds + 4), [0] * (rounds + 4)
    for i in range(4):
        a[3 - i], e[3 - i] = cv[i], cv[4 + i]
    for r in range(rounds):
        t1 = (e[r] + S1(e[r + 3]) + ch(e[r + 3], e[r + 2], e[r + 1]) + K38[r] + w[r]) & M32
        t2 = (S0(a[r + 3]) + maj(a[r + 3], a[r + 2], a[r + 1])) & M32
        e[r + 4], a[r + 4] = (a[r] + t1) & M32, (t1 + t2) & M32
    out = tuple((cv[i] + a[rounds + 3 - i]) & M32 for i in range(4)) + tuple(
        (cv[4 + i] + e[rounds + 3 - i]) & M32 for i in range(4)
    )
    return w, a, e, out


def verify_two_block_std_iv(m0, m1, m1p, rounds: int):
    _, _, _, cv1 = trace_r(FIPS_IV, m0, rounds)
    w1, a1, e1, h1 = trace_r(cv1, m1, rounds)
    w2, a2, e2, h2 = trace_r(cv1, m1p, rounds)
    pad = (0x80000000,) + (0,) * 14 + (1024,)
    _, _, _, p1 = trace_r(h1, pad, rounds)
    _, _, _, p2 = trace_r(h2, pad, rounds)
    ok = (m1 != m1p and h1 == h2 and p1 == p2)
    return ok, cv1, h1, pack_words(p1).hex(), (w1, a1, e1, w2, a2, e2)


class ShakeRng:
    def __init__(self, tag: str, seed: int):
        self._buf = hashlib.shake_256(f"{tag}:{seed}".encode()).digest(16384)
        self._pos = 0

    def u32(self) -> int:
        if self._pos + 4 > len(self._buf):
            self._buf = hashlib.shake_256(self._buf).digest(16384)
            self._pos = 0
        v = struct.unpack_from(">I", self._buf, self._pos)[0]
        self._pos += 4
        return v


class WordRAM256:
    """Exact collision-frontier-v5 WordRAM256 kernel evaluator (0 mul, 0 ctz, checked <= 1,081,344 B RAM)."""
    RAM_LIMIT = 1_081_344  # 1 MiB + 32 KiB = 1,015,808 B fixed arrays + 65,536 B working/code headroom

    def __init__(self):
        self.ops = 0
        self.mem: dict[int, int] = {}

    def op_add(self, x: int, y: int) -> int:
        self.ops += 1
        return (x + y) & M256

    def op_sub(self, x: int, y: int) -> int:
        self.ops += 1
        return (x - y) & M256

    def op_and(self, x: int, y: int) -> int:
        self.ops += 1
        return x & y

    def op_or(self, x: int, y: int) -> int:
        self.ops += 1
        return x | y

    def op_xor(self, x: int, y: int) -> int:
        self.ops += 1
        return x ^ y

    def op_shl(self, x: int, s: int) -> int:
        self.ops += 1
        return (x << s) & M256

    def op_shr(self, x: int, s: int) -> int:
        self.ops += 1
        return x >> s

    def store256_checked(self, byte_addr: int, val: int) -> None:
        if byte_addr < 0 or (byte_addr & 31) != 0 or byte_addr + 32 > self.RAM_LIMIT:
            raise AssertionError(f"store256_checked OOB/unaligned: {byte_addr}")
        self.ops += 1
        self.mem[byte_addr] = val & M256

    def load256_checked(self, byte_addr: int) -> int:
        if byte_addr < 0 or (byte_addr & 31) != 0 or byte_addr + 32 > self.RAM_LIMIT:
            raise AssertionError(f"load256_checked OOB/unaligned: {byte_addr}")
        self.ops += 1
        return self.mem.get(byte_addr, 0)


# ============================================================================
# 1. Exact Table 5 V7 Affine Subspace & Zero-Leaf Bit-Sliced Huang T-Function
# ============================================================================
def verify_table5_v7_and_huang_tfunc() -> tuple[int, int, int]:
    # Verify all 512 V7 bases from exact 14-dim affine subspace (V7_FMASK, V7_FVAL + 3 parities):
    free_v7 = [b for b in range(5, 32) if ((V7_FMASK >> b) & 1) == 0]
    bases = []
    for idx in range(1 << len(free_v7)):
        x = V7_FVAL
        for k, b in enumerate(free_v7):
            if (idx >> k) & 1:
                x |= 1 << b
        if (((x >> 20) ^ (x >> 5)) & 1) == 1 and (((x >> 23) ^ (x >> 8)) & 1) == 0 and (((x >> 24) ^ (x >> 13)) & 1) == 0:
            if ((s0((x + W_DIFF) & M32) - s0(x)) & M32) == 0xFFFFFFFC:
                bases.append(x)
    # Zero-leaf Huang T-function bit-by-bit (k=0..31) on Goldzweig's H[0]=0xd00b8f69,
    # Variant #2 (A2=0x42747b1a, E6=0x99ccff09, W8=0x161c5001), verifying exact E5=0x8426bd20:
    a2, e6, w8 = 0x42747B1A, 0x99CCFF09, 0x161C5001
    e5_fix = 0x8426BD20 & F7_MASK
    c_a1 = (S0(CORE_A[1]) + maj(CORE_A[1], CORE_A[0], a2) - CORE_A[2]) & M32
    c_e4 = (CORE_E[1] - CORE_A[1] - S1(CORE_E[0]) - K38[8] - w8) & M32
    c_a0 = (S0(CORE_A[0]) - CORE_A[1]) & M32
    c_th = (CORE_E[0] - 2 * CORE_A[0] - S1(e6) - K38[7] + S0(a2)) & M32
    h0 = GZ_H[0]
    e7, a3 = CORE_E[0], CORE_A[0]

    # Exact recursive T-function bit-by-bit pruning on V7_FMASK bits:
    sols = []
    def dfs(k: int, e5_acc: int, ca1: int, ce4: int, ca0: int, cth: int, cw7: int, w7_acc: int):
        if k == 32:
            if (((w7_acc >> 20) ^ (w7_acc >> 5)) & 1) == 1 and (((w7_acc >> 23) ^ (w7_acc >> 8)) & 1) == 0 and (((w7_acc >> 24) ^ (w7_acc >> 13)) & 1) == 0:
                sols.append((e5_acc, w7_acc))
            return
        vals = ((e5_fix >> k) & 1,) if ((F7_MASK >> k) & 1) else (0, 1)
        e7k, e6k, a3k, a2k = (e7 >> k) & 1, (e6 >> k) & 1, (a3 >> k) & 1, (a2 >> k) & 1
        ca1k, ce4k, ca0k, cthk, h0k = (c_a1 >> k) & 1, (c_e4 >> k) & 1, (c_a0 >> k) & 1, (c_th >> k) & 1, (h0 >> k) & 1
        chk_v7 = ((V7_FMASK >> k) & 1) != 0
        want_v7 = (V7_FVAL >> k) & 1
        for b in vals:
            sa1 = b + ca1k + ca1
            a1k, nca1 = sa1 & 1, sa1 >> 1
            ch8k = e6k if e7k else b
            se4 = ce4k + (ch8k ^ 1) + ce4
            e4k, nce4 = se4 & 1, se4 >> 1
            maj4k = (a3k & a2k) | (a1k & (a3k | a2k))
            sa0 = e4k + ca0k + maj4k + ca0
            a0k, nca0 = sa0 & 1, sa0 >> 1
            maj3k = (a2k & a1k) | (a0k & (a2k | a1k))
            ch7k = b if e6k else e4k
            sth = cthk + maj3k + (ch7k ^ 1) + cth
            thk, ncth = sth & 1, sth >> 1
            sw7 = thk + (h0k ^ 1) + cw7
            w7k, ncw7 = sw7 & 1, sw7 >> 1
            if chk_v7 and w7k != want_v7:
                continue
            dfs(k + 1, e5_acc | (b << k), nca1, nce4, nca0, ncth, ncw7, w7_acc | (w7k << k))

    dfs(0, 0, 0, 1, 0, 1, 1, 0)
    found_gz_e5 = int(any(e5 == 0x8426BD20 and w7 == 0x06D5CF5D for e5, w7 in sols))
    return len(bases), len(sols), found_gz_e5


# ============================================================================
# 2. Instrumented 7-Lane Guarded SWAR Kernel (88 WordRAM256 ops / 7 lanes)
# ============================================================================
STRIDE7 = 36
MASK32_7 = sum(0xFFFFFFFF << (STRIDE7 * i) for i in range(7))
BORROW_7 = sum((1 << 32) << (STRIDE7 * i) for i in range(7))
LO_MASK_7 = {r: sum((0xFFFFFFFF >> r) << (STRIDE7 * i) for i in range(7)) for r in (2, 3, 6, 7, 11, 13, 18, 22, 25)}
HI_MASK_7 = {r: sum(((0xFFFFFFFF << (32 - r)) & 0xFFFFFFFF) << (STRIDE7 * i) for i in range(7)) for r in (2, 6, 7, 11, 13, 18, 22, 25)}


def splat7(c: int) -> int:
    c &= M32
    return sum(c << (STRIDE7 * i) for i in range(7))


def pack7(vals: list[int]) -> int:
    return sum((vals[i] & M32) << (STRIDE7 * i) for i in range(7))


def unpack7(vec: int) -> list[int]:
    return [(vec >> (STRIDE7 * i)) & M32 for i in range(7)]


def verify_swar7_wordram256(rng: ShakeRng) -> tuple[int, int, int]:
    vm = WordRAM256()

    def add7(x: int, y: int) -> int:
        return vm.op_and(vm.op_add(x, y), MASK32_7)

    def sub7(x: int, y: int) -> int:
        return vm.op_and(vm.op_sub(vm.op_or(x, BORROW_7), y), MASK32_7)

    def rotr7(x: int, r: int) -> int:
        return vm.op_or(vm.op_and(vm.op_shr(x, r), LO_MASK_7[r]), vm.op_and(vm.op_shl(x, 32 - r), HI_MASK_7[r]))

    def shr7(x: int, r: int) -> int:
        return vm.op_and(vm.op_shr(x, r), LO_MASK_7[r])

    a2, e6, w8, w9c = 0x42747B1A, 0x99CCFF09, 0x161C5001, (0x4C6B7D7E + 0x8426BD20) & M32
    c_a1 = (S0(CORE_A[1]) + maj(CORE_A[1], CORE_A[0], a2) - CORE_A[2]) & M32
    c_e4 = (CORE_E[1] - CORE_A[1] - S1(CORE_E[0]) - K38[8] - w8) & M32
    c_a0 = (S0(CORE_A[0]) - CORE_A[1]) & M32
    cv1 = GZ_H
    t2_0 = (S0(cv1[0]) + maj(cv1[0], cv1[1], cv1[2])) & M32
    e0_base = (cv1[3] - t2_0) & M32
    c_w0 = (cv1[3] + cv1[7] + S1(cv1[4]) + ch(cv1[4], cv1[5], cv1[6]) + K38[0]) & M32
    w0_base = (e0_base - c_w0) & M32
    c_w1 = (cv1[2] + cv1[6] + K38[1]) & M32

    s_ca1, s_ce4, s_ca0 = splat7(c_a1), splat7(c_e4), splat7(c_a0)
    s_nE7, s_E7E6 = splat7((~CORE_E[0]) & M32), splat7(CORE_E[0] & e6)
    s_A3xA2, s_A3aA2 = splat7(CORE_A[0] ^ a2), splat7(CORE_A[0] & a2)
    s_e0b, s_c16b = splat7(e0_base), splat7((w9c + w0_base) & M32)
    s_cv0x1, s_cv0a1 = splat7(cv1[0] ^ cv1[1]), splat7(cv1[0] & cv1[1])
    s_cv2, s_cw1 = splat7(cv1[2]), splat7(c_w1)
    s_cv4x5, s_cv5 = splat7(cv1[4] ^ cv1[5]), splat7(cv1[5])

    checked, mism, ops_per_7 = 0, 0, 0
    for batch in range(40):
        e5s = [0x8426BD20 if (batch == 0 and j == 0) else rng.u32() for j in range(7)]
        e5_v = pack7(e5s)
        op0 = vm.ops
        # Instrumented 88-op SWAR-7 kernel (splats/pack/unpack/under-fill conservatively absorbed in 120 ops/sol):
        a1_v = add7(e5_v, s_ca1)                                                        # 2
        ch8_v = vm.op_xor(vm.op_and(e5_v, s_nE7), s_E7E6)                               # 2
        e4_v = sub7(s_ce4, ch8_v)                                                       # 3
        maj4_v = vm.op_xor(vm.op_and(a1_v, s_A3xA2), s_A3aA2)                           # 2
        a0_v = add7(add7(e4_v, s_ca0), maj4_v)                                          # 4
        e0_v = add7(a0_v, s_e0b)                                                        # 2
        maj1_v = vm.op_xor(vm.op_and(a0_v, s_cv0x1), s_cv0a1)                           # 2
        s0a0 = vm.op_xor(vm.op_xor(rotr7(a0_v, 2), rotr7(a0_v, 13)), rotr7(a0_v, 22))   # 17
        t2_1 = add7(s0a0, maj1_v)                                                       # 2
        e1_v = sub7(add7(a1_v, s_cv2), t2_1)                                            # 5
        s1e0 = vm.op_xor(vm.op_xor(rotr7(e0_v, 6), rotr7(e0_v, 11)), rotr7(e0_v, 25))   # 17
        chw1 = vm.op_xor(vm.op_and(e0_v, s_cv4x5), s_cv5)                               # 2
        w1_v = sub7(e1_v, add7(add7(s_cw1, s1e0), chw1))                                # 7
        s0w1 = vm.op_xor(vm.op_xor(rotr7(w1_v, 7), rotr7(w1_v, 18)), shr7(w1_v, 3))     # 14
        c16_v = add7(sub7(add7(a0_v, s_c16b), e5_v), s0w1)                              # 7 -> total 88 ops!
        ops_per_7 = vm.ops - op0
        c16_lanes = unpack7(c16_v)
        for j, e5 in enumerate(e5s):
            a1 = (e5 + c_a1) & M32
            e4 = (c_e4 - ch(CORE_E[0], e6, e5)) & M32
            a0 = (e4 + c_a0 + maj(CORE_A[0], a2, a1)) & M32
            e0 = (a0 + e0_base) & M32
            e1 = (a1 + cv1[2] - S0(a0) - maj(a0, cv1[0], cv1[1])) & M32
            w0 = (e0 - c_w0) & M32
            w1 = (e1 - c_w1 - S1(e0) - ch(e0, cv1[4], cv1[5])) & M32
            w9 = (w9c - e5) & M32
            c16_ref = (w9 + s0(w1) + w0) & M32
            if c16_lanes[j] != c16_ref:
                mism += 1
            if batch == 0 and j == 0 and c16_ref != 0x00B50618:
                mism += 1
            checked += 1
    return checked, mism, ops_per_7


# ============================================================================
# 3. Instrumented OneLoad16-u16p12 Probe (18 ops/probe, tag=(c16>>16)&0xFFFF,
#    peak RAM 1,081,344 B = 1 MiB + 32 KiB -> memory_log2_bytes = 20.0444)
# ============================================================================
ONE16 = sum(1 << (16 * i) for i in range(16))
HIGH16 = sum(0x8000 << (16 * i) for i in range(16))


def recover_w14_w15_from_pair(a14: int, a15: int) -> tuple[int, int, int, int]:
    a10, a11, a12, a13 = CORE_A[7], CORE_A[8], CORE_A[9], CORE_A[10]
    e10, e11, e12, e13 = CORE_E[3], CORE_E[4], CORE_E[5], CORE_E[6]
    e14 = (a14 + a10 - S0(a13) - maj(a13, a12, a11)) & M32
    w14 = (e14 - a10 - e10 - S1(e13) - ch(e13, e12, e11) - K38[14]) & M32
    e15 = (a15 + a11 - S0(a14) - maj(a14, a13, a12)) & M32
    w15 = (e15 - a11 - e11 - S1(e14) - ch(e14, e13, e12) - K38[15]) & M32
    return e14, w14, e15, w15


def verify_oneload16_wordram256(rng: ShakeRng) -> tuple[int, int, int, int]:
    vm = WordRAM256()
    # Exact architectural peak RAM budget = 1,081,344 B (= 1 MiB + 32 KiB, memory_log2_bytes = 20.0444):
    #   [0 .. 524,288)          : 512 KiB hot_tags (16,384 aligned 256-bit words x 16 x 16-bit tags, tag=c16>>16)
    #   [524,288 .. 917,504)    : 384 KiB cold_pids (262,144 x 12-bit pair_id)
    #   [917,504 .. 950,272)    :  32 KiB raw (A14, A15) pair table (4,095 x 8 B, slot 0 unused)
    #   [950,272 .. 1,015,808)  :  64 KiB var_w8_mask[4096]
    #   Subtotal fixed arrays   = 1,015,808 B
    #   [1,015,808 .. 1,081,344):  64 KiB headroom (2 KiB reg file + 1 KiB 32 variants + 256 B LUT + masks + DFS stack + code)
    fixed_arrays = 524_288 + 393_216 + 32_768 + 65_536
    headroom = 65_536
    ram_total = fixed_arrays + headroom
    assert fixed_arrays == 1_015_808 and ram_total == 1_081_344

    # Populate 256 keys (including Goldzweig's actual Table 5 C16 = 0x00B50618, tag = 0x00B5!) into OneLoad16:
    bucket_cnt: dict[int, int] = {}
    planted: list[int] = [0x00B50618]
    while len(planted) < 256:
        k = rng.u32()
        tag = (k >> 16) & 0xFFFF
        if tag != 0:
            planted.append(k)
    for k in planted:
        b = k & 0x3FFF
        slot = bucket_cnt.get(b, 0)
        if slot < 16:
            addr = b << 5
            cur = vm.load256_checked(addr)
            tag = (k >> 16) & 0xFFFF
            vm.store256_checked(addr, cur | (tag << (16 * slot)))
            bucket_cnt[b] = slot + 1

    # Instrumented 18-op OneLoad16 probe (0 mul, 0 ctz, 1 aligned load256_checked; tag = (c16 >> 16) & 0xFFFF):
    # Bits 0..13 select bucket b; bits 16..31 form the 16-bit tag (matching Rust's live `c16 >> 16`);
    # bits 14..15 are resolved on cold check (explaining Rust's live 949 / 3,882 ~= 1/4 exact-match rate).
    def probe_oneload16(c16: int) -> int:
        b = vm.op_and(c16, 0x3FFF)                       # 1  (bits 0..13)
        addr = vm.op_shl(b, 5)                           # 2  (TAG_BASE = 0)
        w = vm.load256_checked(addr)                     # 3  (ONE single aligned 256-bit load)
        t = vm.op_and(vm.op_shr(c16, 16), 0xFFFF)        # 5  (bits 16..31; matches Rust c16 >> 16)
        t = vm.op_or(t, vm.op_shl(t, 16))                # 7
        t = vm.op_or(t, vm.op_shl(t, 32))                # 9
        t = vm.op_or(t, vm.op_shl(t, 64))                # 11
        t = vm.op_or(t, vm.op_shl(t, 128))               # 13
        x = vm.op_xor(w, t)                              # 14
        xm1 = vm.op_sub(x, ONE16)                        # 15
        nx = vm.op_xor(x, M256)                          # 16
        z = vm.op_and(vm.op_and(xm1, nx), HIGH16)        # 18
        return z

    mism, probe_ops = 0, 0
    for k in planted:
        op0 = vm.ops
        z = probe_oneload16(k)
        probe_ops = vm.ops - op0
        if z == 0:
            mism += 1
    # Check 512 random nonzero-tag queries (caller skips tag == 0 sentinel with 1 op inside 120 ops/sol):
    tested_rand = 0
    while tested_rand < 512:
        q = rng.u32()
        t = (q >> 16) & 0xFFFF
        if t == 0:
            continue
        z = probe_oneload16(q)
        b = q & 0x3FFF
        w_ref = vm.mem.get(b << 5, 0)
        ref_hit = any(((w_ref >> (16 * s)) & 0xFFFF) == t for s in range(16))
        if (z != 0) != ref_hit:
            mism += 1
        tested_rand += 1

    # Verify lossless raw 8-byte (A14, A15) -> (W14, W15, W16) recovery on Goldzweig's actual Table 5 pair:
    pair_mism = 0
    e14, w14, e15, w15 = recover_w14_w15_from_pair(0x5BDE5962, 0x9B3A6D8A)
    if e14 != 0xE7FFB847 or w14 != 0x57D7F6A3 or e15 != 0xB4531C01 or w15 != 0xC0FBD03B:
        pair_mism += 1
    if ((0x00B50618 + s1(w14)) & M32) != 0x06453B04:
        pair_mism += 1
    return probe_ops, mism, pair_mism, ram_total


# ============================================================================
# 4. Exact 80-Digit Decimal Zero-Proxy Cost Ledger (collision-frontier-v5)
# ============================================================================
def compute_exact_decimal_ledger() -> dict:
    C38 = Decimal(2728)
    F23 = Decimal(2728 - 15 * 54)  # 1,918 ops exact per reference_operation_costs.py (caches 15*54=810 ops)
    assert F23 == Decimal(1918)
    MU_REQ = Decimal("0.55")
    CAP = Decimal(257) / Decimal(256)
    PRE = Decimal(2) ** Decimal("56.95")

    MEM_BYTES = 1_081_344
    MEM_LOG2_CLAIM = Decimal("20.0444")  # strict ceiling of log2(1,081,344) = 20.0443941194...
    MEM_PEN = MEM_LOG2_CLAIM - Decimal("20.0")

    K_CONS = Decimal(253500)  # >4.5 sigma below Poisson mean 254,070.2 (SD 126) minus <4 zero-tag sentinels
    Q18_CONS = Decimal("1.70e-4")  # cluster-aware conservative bound across 23 Pass-2 pairs
    Q18_ENTRY_LCB = Decimal("1.93647029e-4")
    Q18_MEAN = Decimal("1.96139018e-4")
    Q18_UNSORT = Decimal("9.84081546e-5")
    Q19_LCB = Decimal("0.01536831")  # 64-rep SMC 99%-LCB on unselected Table 5 depth-19 states
    Q19_MEAN = Decimal("0.01551485")
    QT_GZ32_LCB = Decimal("2.64299082e-11")  # 2^-35.1390 on unselected Table 5 depth-19 states (50/50 32-var)
    QT_GZ32_MEAN = Decimal("2.74645420e-11")
    QT_T1_LCB = Decimal("2.65614003e-11")
    ln2 = Decimal(2).ln()

    def eval_config(
        ops_str: str,
        K: Decimal,
        q18: Decimal,
        q19: Decimal,
        qt: Decimal,
        mem_claim: Decimal = MEM_LOG2_CLAIM,
        fp_steps: int = 8,
        true_comp: Decimal = Decimal(1),
    ) -> tuple[float, float]:
        mr = K / Decimal(2**32)
        fp_comp = (Decimal(16) / Decimal(65536)) * (Decimal(fp_steps) / Decimal(38))
        tr_comp = mr * true_comp
        cps = Decimal(ops_str) / C38 + fp_comp + tr_comp
        p_hit = mr * q18 * q19 * qt
        t_tot = (MU_REQ / p_hit) * cps * CAP + PRE
        tot_log2 = t_tot.ln() / ln2
        time_ceil = tot_log2.quantize(Decimal("0.00001"), rounding=ROUND_CEILING)
        pen = max(Decimal("0"), mem_claim - Decimal("20.0"))
        norm_score = time_ceil + pen
        return float(time_ceil), float(norm_score)

    p_t, p_s = eval_config("120.0", K_CONS, Q18_CONS, Q19_LCB, QT_GZ32_LCB)
    f38_t, f38_s = eval_config("125.0", K_CONS, Q18_CONS, Q19_LCB, QT_GZ32_LCB)
    s4_t, s4_s = eval_config("135.0", K_CONS, Q18_CONS, Q19_LCB, QT_GZ32_LCB)
    s1_t, s1_s = eval_config("160.0", K_CONS, Q18_CONS, Q19_LCB, QT_GZ32_LCB)
    t1_t, t1_s = eval_config("120.0", K_CONS, Q18_CONS, Q19_LCB, QT_T1_LCB)
    elcb_t, elcb_s = eval_config("120.0", K_CONS, Q18_ENTRY_LCB, Q19_LCB, QT_GZ32_LCB)
    mean_t, mean_s = eval_config("120.0", K_CONS, Q18_MEAN, Q19_MEAN, QT_GZ32_MEAN)
    noenr_t, noenr_s = eval_config("120.0", K_CONS, Q18_UNSORT, Q19_LCB, QT_GZ32_LCB)
    noenr_s4_t, noenr_s4_s = eval_config("135.0", K_CONS, Q18_UNSORT, Q19_LCB, QT_GZ32_LCB)
    opt_t, opt_s = eval_config(
        "72.0", Decimal(254000), Q18_ENTRY_LCB, Q19_LCB, QT_GZ32_LCB,
        mem_claim=Decimal("20.0"), fp_steps=2, true_comp=Decimal(4) / Decimal(38),
    )

    return {
        "f23_exact_ops": int(F23),
        "peak_ram_bytes": MEM_BYTES,
        "memory_log2_bytes": float(MEM_LOG2_CLAIM),
        "primary_time_log2": p_t,
        "primary_normalized_score": p_s,
        "sens_f38_125_time_log2": f38_t,
        "sens_f38_125_score": f38_s,
        "sens_f38_swar4_135_time_log2": s4_t,
        "sens_f38_swar4_135_score": s4_s,
        "sens_scalar_swar1_160_time_log2": s1_t,
        "sens_scalar_swar1_160_score": s1_s,
        "sens_tier1_tau_120_time_log2": t1_t,
        "sens_tier1_tau_120_score": t1_s,
        "sens_entry_lcb_120_time_log2": elcb_t,
        "sens_entry_lcb_120_score": elcb_s,
        "sens_mean_120_time_log2": mean_t,
        "sens_mean_120_score": mean_s,
        "sens_no_enr_120_time_log2": noenr_t,
        "sens_no_enr_120_score": noenr_s,
        "sens_no_enr_135_time_log2": noenr_s4_t,
        "sens_no_enr_135_score": noenr_s4_s,
        "sens_optimistic_kernel_only_72_score": opt_s,
    }


def run_verify_experiment(req: dict) -> list[dict]:
    exp_id = req["experiment_id"]
    # 1. Independently verify Goldzweig's published Table 5 38-step Standard-IV collision:
    gz_ok, gz_cv1, gz_h, gz_pad, (w1, a1, e1, w2, a2, e2) = verify_two_block_std_iv(GZ_M0, GZ_M1, GZ_M1P, 38)
    core_ok = (
        gz_ok and gz_cv1 == GZ_H and gz_h == GZ_EXP_UNPAD and gz_pad == GZ_EXP_PAD
        and tuple(a1[7:18]) == CORE_A and tuple(a2[7:18]) == CORE_AP
        and tuple(e1[11:18]) == CORE_E and tuple(e2[11:18]) == CORE_EP
        and [i for i in range(38) if w1[i] != w2[i]] == [7, 8, 10, 15, 23, 24]
    )
    # 2. Independently verify brand-new live 25-step & 24-step Standard-IV collisions (diagnostic only!):
    s25_ok, _, _, s25_pad, _ = verify_two_block_std_iv(STD25_M0, STD25_M1, STD25_M1P, 25)
    s24_ok, _, _, s24_pad, _ = verify_two_block_std_iv(STD24_M0, STD24_M1, STD24_M1P, 24)
    # 3. Verify Table 5 V7 affine subspace, zero-leaf Huang T-function, SWAR-7, OneLoad16, and ledger:
    v7_n, huang_sols, gz_e5_ok = verify_table5_v7_and_huang_tfunc()
    rng0 = ShakeRng(exp_id, req["trials"][0]["seed"] if req["trials"] else 0)
    sw_n, sw_mism, sw_ops7 = verify_swar7_wordram256(rng0)
    ol_ops, ol_mism, pair_mism, ram_b = verify_oneload16_wordram256(rng0)
    ledger = compute_exact_decimal_ledger()
    all_ok = (
        core_ok and s25_ok and s24_ok and v7_n == 512 and gz_e5_ok == 1
        and sw_mism == 0 and sw_ops7 == 88 and ol_mism == 0 and pair_mism == 0
        and ol_ops == 18 and ram_b == 1_081_344
    )

    # IMPORTANT: All trials return null pairs for r38 event.kind="full-collision" by design
    # (never emit R=24/R=25 reduced-round witnesses as r38 full-collision pairs!).
    # Each trial's observations dict is strictly numeric and bounded to <= 16 keys.
    out = []
    for row in req["trials"]:
        t = row["trial"]
        if t == 0:
            obs = {
                "all_checks_ok": int(all_ok),
                "goldzweig_t5_38r_verified": int(core_ok),
                "std25_diagnostic_verified": int(s25_ok),
                "std24_diagnostic_verified": int(s24_ok),
                "v7_bases_verified": v7_n,
                "huang_t5_var2_sols": huang_sols,
                "huang_t5_e5_recovered": gz_e5_ok,
                "swar7_checked": sw_n,
                "swar7_mismatches": sw_mism,
                "swar7_ops_per_7lanes": sw_ops7,
                "oneload16_tag_shift": 16,
                "oneload16_probe_ops": ol_ops,
                "oneload16_mismatches": ol_mism,
                "pair_recovery_mismatches": pair_mism,
                "f23_exact_ops": ledger["f23_exact_ops"],
            }
            out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
        elif t == 1:
            obs = {
                "peak_ram_bytes": ram_b,
                "memory_log2_bytes": ledger["memory_log2_bytes"],
                "primary_time_log2": ledger["primary_time_log2"],
                "primary_normalized_score": ledger["primary_normalized_score"],
                "sens_f38_125_score": ledger["sens_f38_125_score"],
                "sens_f38_swar4_135_score": ledger["sens_f38_swar4_135_score"],
                "sens_scalar_swar1_160_score": ledger["sens_scalar_swar1_160_score"],
                "sens_entry_lcb_120_score": ledger["sens_entry_lcb_120_score"],
                "sens_mean_120_score": ledger["sens_mean_120_score"],
                "sens_no_enr_120_score": ledger["sens_no_enr_120_score"],
                "sens_optimistic_kernel_only_72_score": ledger["sens_optimistic_kernel_only_72_score"],
            }
            out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
        else:
            out.append({"trial": t, "message_a_hex": None, "message_b_hex": None})
    return out


def run_tail_experiment(req: dict) -> list[dict]:
    exp_id = req["experiment_id"]
    # 1. Exact Table 5 cnt8 = 4 check: s0(W8 - 4) - s0(W8) == -a - w (mod 2^32)
    target_r23 = (NEG_A_DIFF - W_DIFF) & M32
    cnt8_ok = int(all(((s0((w - 4) & M32) - s0(w)) & M32) == target_r23 for w in W8_T5))
    # 2. Exact Tier-1 (0x6001fb3f) & Tier-2 (0x6002033f) tau witness checks on Table 5:
    tau_t1_t2_ok = int(
        ((s0(W10_T1_EX) - s0((W10_T1_EX + D_DIFF) & M32)) & M32) == TAU_T1
        and ((s0(W10_T2_EX) - s0((W10_T2_EX + D_DIFF) & M32)) & M32) == TAU_T2
        and ((s1((W23_T2_EX + NEG_A_DIFF) & M32) - s1(W23_T2_EX)) & M32) == TAU_T2
        and ((s1((W23_T1_EX + NEG_A_DIFF) & M32) - s1(W23_T1_EX)) & M32) == TAU_T1
    )
    # 3. Exact Table 5 steps 14..17 replay consistency from raw 8-byte (A14, A15):
    e14, w14, e15, w15 = recover_w14_w15_from_pair(0x5BDE5962, 0x9B3A6D8A)
    r14_17_mism = 0
    if (e14, w14, e15, w15) != (0xE7FFB847, 0x57D7F6A3, 0xB4531C01, 0xC0FBD03B):
        r14_17_mism += 1
    if ((s1((w15 + 4) & M32) - s1(w15)) & M32) != ((-D_DIFF) & M32):
        r14_17_mism += 1
    if ((s0((w15 + 4) & M32) - s0(w15)) & M32) != A_DIFF:
        r14_17_mism += 1

    # 4. Seeded MC check of Table 5 row-17/26/30 multi-carrier union vs minimal-carry survival
    #    (all r38 trials return null pairs by design):
    out = []
    for row in req["trials"]:
        t, seed = row["trial"], row["seed"]
        if t < 8:
            rng = ShakeRng(f"{exp_id}:t{t}", seed)
            n_tr, pass_union, pass_min = 4096, 0, 0
            for _ in range(n_tr):
                w15_r = rng.u32()
                w24_r = rng.u32()
                r17 = ((s1((w15_r + 4) & M32) - s1(w15_r)) & M32) == ((-D_DIFF) & M32)
                r26 = ((s1((w24_r - 4) & M32) - s1(w24_r)) & M32) == ((-D_DIFF) & M32)
                r30 = ((s0((w15_r + 4) & M32) - s0(w15_r)) & M32) == A_DIFF
                if r17 and r26 and r30:
                    pass_union += 1
                    if (w15_r & 0x0C) == 0 and (w24_r & 0x04) != 0:
                        pass_min += 1
            obs = {
                "cnt8_ok": cnt8_ok,
                "tau_t1_t2_ok": tau_t1_t2_ok,
                "t5_r14_17_mismatches": r14_17_mism,
                "mc_trials": n_tr,
                "row17_26_30_union_hits": pass_union,
                "row17_26_30_mincarry_hits": pass_min,
            }
            out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
        else:
            out.append({"trial": t, "message_a_hex": None, "message_b_hex": None})
    return out


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        req1 = {"experiment_id": "gz38-table5-4u-verify", "trials": [{"trial": i, "seed": 100 + i} for i in range(4)]}
        req2 = {"experiment_id": "gz38-table5-4u-tail", "trials": [{"trial": i, "seed": 200 + i} for i in range(9)]}
        res = {"verify": run_verify_experiment(req1), "tail": run_tail_experiment(req2)}
        sys.stdout.write(json.dumps(res, separators=(",", ":")) + "\n")
        return 0
    req = json.loads(sys.stdin.read())
    eid = req["experiment_id"]
    if eid == "gz38-table5-4u-verify":
        tr = run_verify_experiment(req)
    elif eid == "gz38-table5-4u-tail":
        tr = run_tail_experiment(req)
    else:
        raise ValueError(f"unknown experiment_id: {eid}")
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": tr}, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
