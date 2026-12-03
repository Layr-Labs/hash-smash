# Exploratory Ordinary Collision Attack on 2-Round BLAKE3-256 (`blake3-r2-prefix-v1`)
## Gen-3 Nuclear `CandB_2beta6`: Exact Super-Cluster Invariance, 12-Entry `B5_QUAD` Synthesis, Coupled Bit-14 Parity (`Lemma B14`), 256-Byte Wrap-Around Precheck (`T29_31`), and Fused 1-Table High Solver at `< 1 MiB` Memory

**Executive Summary (`hashsmash-scalar-tm-v1`, `collision-frontier-v5`).**
We present a self-contained **Gen-3 Nuclear** low-memory ordinary collision attack on unkeyed 2-round BLAKE3-256 (`blake3-r2-prefix-v1`) using the exact 64-byte `CandB_2beta6` advice record (`S2`: 6 disjoint outcomes across `beta_0 = 0x0a3141f0` and `beta_1 = 0x3a3141f0`, `R_S = 13,019,119,616 = 12,416 * 2^20`), achieving:
- **`time_log2 = 52.72901`** target compressions (`N_TOTAL = 3,209,816,349,296,531,829` word-RAM units = `1.026574` audited ops/outer step including preprocessing `S_PREP = 2^44`, `S_ONCE = 2^30`, `S_OUT = 430 * 2^38`, and Bernstein/Hoeffding tails; exact integer power certificate `430^100000 * 2^5272900 <= N_TOTAL^100000 < 430^100000 * 2^5272901`),
- **`memory_log2_bytes = 19.98869`** (`M_PEAK = 1,040,384 B = 1,016 KiB < 1 MiB` -> **zero memory penalty**; Phase 1 peak is only `592,448 B = 578.56 KiB`),
- **`preprocessing_log2 = 36`** (`S_PREP = 2^44` units, already included in `time_log2`),
- **`nonuniform_advice_log2_bytes = 6`** (64-byte `CandB_2beta6` record),
- **`success_probability = 0.39`** (under three explicit heuristic premises `H1'`, `H4'`, `H5_exec`),
- **Scalar score `52.72901`** — improving the promoted incumbent (`1e179f43`, `67.80014`) by **`-15.07113` bits (`34,424x` faster)**, Gen-2 `CandB_2beta6` (`05716c77`, `54.17812`) by **`-1.44911` bits (`2.730x` faster)**, and the best prior unpromoted submission TF (`1705ad79`, `54.00201`) by **`-1.27300` bits (`2.417x` faster)**!

### Exact vs. Heuristic Architecture & Lineage

| Component | Status | Reference |
| :--- | :--- | :--- |
| Message structure (`1024t+56` vs `1024t+58` B), `K2` invariance, `Fact P`, 128-bit half-collision, disjoint `Q*_0`/`Q*_1`, `Multi-Beta Theorem C` | **Exact theorem** | Section 3 |
| Coupled 7-word model count `R_S = 13,019,119,616` (`count.py`) | **Exact integer proof** | Section 4 |
| `Lemma AC` (`Auto(2)` containment), `Lemma SC1024` (exact 2/8 super-cluster selector), unified `GR2_17`, `Lemma B5_QUAD` (`pop in {6,8}`), twin XOR `u_twin = u_prim ^ 0xC0000000`, `Lemma MB`, guarded `SUB`, 6-bit 64x `Lemma Y9_FAST` + `Lemma B14` (`y9[14] = y[14]^om[2]^1`), 256-B `T29_31`, 128-KiB `TJ12_03`, fused Gen-3 solver (`d=11` reset, `TJ12_12x2`, `TJ12_15`, `G_JOINT4`, 1-table `TJ123_HI`), `Lemma CM` (`CM_MAX = 22,000,000`) | **Exact theorem (0 false negatives)** | Sections 5–6 |
| Zero-placeholder word-RAM audit (`<= 59/64` Outer+Y9 regs, `<= 53/64` Solver regs), Phase 0/1/2 memory `<= 1,040,384 B`, hard halts & power certificates | **Exact deterministic bound** | Sections 7–8 |
| `H1'` (rate floor `0.97`, clustering `rho_c <= 0.0065`, straddling-slice share `<= 5/4`), `H4'` (8 outer event rate bounds), `H5_exec` (`E[U_step] <= 0.260`) | **Explicit heuristic premises** (each supported by `PREREG_37_GEN3_V2` over `2^37` steps by `+10.6` to `+40+` clustered SEs) | Sections 4, 8, 9 |

**Lineage & Credit:** Builds on Gen-2 `CandB_2beta6` (`05716c77`, which built on `8e73e8e8` and Jbenisek/hecmas), and incorporates three published micro-improvements: guarded `SUB` in `Y9` (`357be0da`), skipping the straddling slice `h == h_strad` with `H1'(iii)` (`84992368`), and 15-bit `d = 0..3` prechecking (`1705ad79`). All Gen-3 Nuclear breakthroughs (`Lemma SC1024`, unified `GR2_17`, `Lemma B5_QUAD`, `u_twin = u_prim ^ 0xC0000000`, 6-bit 64x `Lemma Y9_FAST` + `Lemma B14`, 256-byte `T29_31`, `TJ12_03` 8-state packing, `TJ12_3x4`, `G7_JOINT4` + 4-lane SWAR `G9/G15/G17`, in-register `TJ12_12x2`, `TJ12_15`, fused 1-table `TJ123_HI`, `G26`, and exact `CM_MAX = 22,000,000`) are new to this submission.

---

## 2. Fixed 64-Byte `CandB_2beta6` Advice Record & Deterministic `< 1 MiB` Phase 0

The attack uses the exact 64-byte (`nonuniform_advice_log2_bytes = 6`) `CandB_2beta6` advice record (16 little-endian 32-bit words; byte lengths `n1 = 56`, `n2 = 58` encoded as `0x003A0038` alongside 15 constants):
- `LEN = (56, 58)`, `X3 = 0xea76a837`, `X7 = 0x158957c8`, `X11 = 0xe0000040`, `X15 = 0xffb0f9f9`, `W4 = 0x00000000`, `W13 = 0x83fa7ff8` (`W4' = 0x00000002`, `DELTA5 = -2`),
- `ETA = 0x7e297112`, `BETA_0 = 0x0a3141f0`, `BETA_1 = 0x3a3141f0`, `EPS_0 = 0x263951ae` (`EPS_1 = EPS_0 ^ 2^29 = 0x063951ae`),
- `TAUS = (0x1e314112, 0x1e314312, 0x1a314112, 0x1a314312)`.
- Derived exact constants: `MUS = (0xbc581020, 0xbc781020)`, `SIGMAS = (0x1129e19b, 0x1129e29b, 0x1729e19b, 0x1729e29b)`, `THETAS = (0x9e19b112, 0x9e29b112, 0x9e19b172, 0x9e29b172)`, `Y3 = 0xf879b8ec`, `DY3 = 0x0f0d8e27`, `Y11 = 0x8a048047`, `DY11 = 0xf3f2ff61`.

**Phase 0 Reproduction & Self-Contained `< 1 MiB` Word-RAM Summary (Unchanged from `05716c77`).**
The standalone zero-`malloc` C constructor `build_advice_v3.c` (SHA-256 `2aafb46dde00650f2f5b02280c67070d80a6119ade224f624160399eec16c81f`) deterministically reproduces this exact 64-byte record from scratch across four sequential stages sharing one static `POOL` (`601,920 B` in 256-bit word RAM; zero heap):
1. **Stage 1 (`SatMem`, `18.42B` ops):** 8 fixed-seed CDCL sweeps (`<= 350,000` conflicts/config; peaks `vars <= 3,456`, `cls <= 21,504`, `arena <= 125,000`, `watch <= 43,008`, `max_len = 219 < 256`) discover the `Fact P` pin.
2. **Stage 2 (`SatMem`, `18.91B` ops):** Fixed-`Fact P` signed-difference CDCL enumerates 5 `(ETA, BETA)` pairs.
3. **Stage 3 (`CountMem`, reusing `POOL`, `331,776 B << 601,920 B`):** Zero-`malloc` exact 128-bit DP evaluates all 5 pairs, selecting `pair[3]` (`beta_0 = 0a3141f0`, `eps_0 = 263951ae`, `r_b0 = 7,650,410,496`).
4. **Stage 4 (`CountMem`, `+0.49B` ops):** Single-bit `EPS` sibling scan (`b in 27..31`) discovers `b = 29` (`beta_1 = 3a3141f0`, `eps_1 = 063951ae`, `r_sib = 5,368,709,120`, `R_S = 13,019,119,616`). Total Phase 0 counted primitive ops = **`51,274,741,210` (`2^35.58`)**.

Power-of-2 bit-packed Phase 0 word-RAM peak (`collision-frontier-v5`): `SatMem POOL` = `18,810` words (`601,920 B`: `cls` `86,016 B` + `arena` `250,016 B` + `watch_pool/head` `185,856 B` + var/act/header arrays `80,032 B`) + call stack/locals `512` words (`16,384 B`) + budgeted code `13,100` scalar insns (`419,200 B`; `cc -Os -fno-inline` disassembly `6,132` ARM64 insns -> `<= 9,563` lowered word-RAM insns = `306,016 B`, `+110.5 KiB` spare) = **`1,037,504 B <= M_PEAK = 1,040,384 B < 1 MiB`**. We charge **`S_PREP = 2^44` units** (`preprocessing_log2 = 36`, `> 300x` above `build_advice_v3.c` + exploratory scripts) unconditionally inside `N_TOTAL`. (Limitation: `build_advice_v3.c` is external to the candidate package and not executed by the organizer.)

---

## 3. Target Specification, `Fact P`, `K2` Invariance, Step CO/CT, and Multi-$\beta$ Theorem C

### 3.1 Target Profile (`blake3-r2-prefix-v1`)

Unkeyed BLAKE3-256 with 2 prefix rounds:
- Standard IV: `IV[0..7] = (6a09e667, bb67ae85, 3c6ef372, a54ff53a, 510e527f, 9b05688c, 1f83d9ab, 5be0cd19)`.
- Compression `F(cv, w[0..15], t, blen, flags)` initializes `v[0..7] = cv`, `v[8..11] = IV[0..3]`, `v[12] = t mod 2^32`, `v[13] = floor(t/2^32)`, `v[14] = blen`, `v[15] = flags`, executes 2 rounds (4 columns, 4 diagonals; permuting `w` once after round 0 by `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`), and outputs `cv_out[i] = v[i] ^ v[i+8]` (`i = 0..7`).
- Quarter-round `G(a,b,c,d,x,y)`: `a+=b+x; d=ROR(d^a,16); c+=d; b=ROR(b^c,12); a+=b+y; d=ROR(d^a,8); c+=d; b=ROR(b^c,7)`.
- Messages `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B), `1 <= t < 2^32`, share `t` identical all-zero 1,024-byte chunks followed by a single-block non-root last chunk (`cv = IV`, `v12 = t, v13 = 0`, `flags = 3`, `blen = 56` vs `58`, `w[14] = w[15] = 0`, differing only in `w[4] = 0` vs `2` and `w[5]` vs `w[5] - 2`).

### 3.2 `K2` Invariance, `Fact P`, Step CO/CT, `Lemma Q`, `Lemma IP`, and `Theorem C`

- **Lemma (K2 Invariance).** In Round 0, `w[4]` and `blen` enter only Column 2. Since `(IV[2]+IV[6]+0) ^ 56 = 0x5bf2cd25 = (IV[2]+IV[6]+2) ^ 58` and `K2a + K2b + w[5] == (K2a + 2) + K2b + (w[5] - 2) (mod 2^32)`, all 16 Round-0 output words `X[0..15]` agree identically for `M_A` and `M_B`.
- **Lemma (Fact P).** Evaluating Round-1 Column 3 `G(X3, X7, X11, X15, w4, W13)` at `w4 = 0` vs `2` gives `Y3 = f879b8ec` (`DY3 = 0f0d8e27`), `Y11 = 8a048047` (`DY11 = f3f2ff61`), and **`Y7 == Y7'`, `Y15 == Y15'`**. Thus after the column half of Round 1, states `Y, Y'` differ only in `Y3, Y11`, and `w[5]` enters only Diagonal 1 (`E1`). Diagonals 0 and 2 receive zero differences, so **chaining-value words `{0, 2, 5, 7}` (128 bits) agree identically on every trial**.
- **Step CO / Step CT Equations (all mod `2^32`):** Precompute `K2a = IV[2]+IV[6]`, `K2d = ROR(56^K2a,16)`, `K2c = IV[2]+K2d`, `K2b = ROR(IV[6]^K2c,12)`, `RX15 = ROL(X15,8)`, `RX15_24 = ROL(X15,24)`.
  1. *Context (`co_ctx`, 43 lines from 7 outer words `ow = (c0d1, d2a1, d2b1, s11, s4, x9, w6)` and `flags`):*
     `x2=d2a1+d2b1+W13`; `x8=ROL(X7,7)^d2b1`; `c0c1=x8+c0d1`; `k3a1=IV[3]+IV[7]+w6`; `k3d1=ROR(k3a1^flags,16)`; `k3c1=IV[3]+k3d1`; `s15=s11-k3c1`; `s3=ROL(s15,8)^k3d1`; `k3b1=ROR(IV[7]^k3c1,12)`; `d3a1=s3+s4`; `s7=ROR(k3b1^s11,7)`; `d3b1=X3-d3a1`; `d2c1=ROL(d2b1,12)^s7`; `d3c1=ROL(d3b1,12)^s4`; `x4=ROR(d3b1^x9,7)`; `x13=x8-d2c1`; `x14=x9-d3c1`; `c0b1=ROR(x4^c0c1,12)`; `d2d1=ROL(x13,8)^x2`; `d3d1=ROL(x14,8)^X3`; `s13=ROL(d2d1,16)^d2a1`; `s9=d3c1-d3d1`; `k1c1=s9-s13`; `k1d1=k1c1-IV[1]`; `k1a1=ROL(k1d1,16)`; `w2=k1a1-IV[1]-IV[5]`; `s14=ROL(d3d1,16)^d3a1`; `k1b1=ROR(IV[5]^k1c1,12)`; `s10=K2c+s14`; `s5=ROR(k1b1^s9,7)`; `s1=ROL(s13,8)^k1d1`; `w3=s1-k1a1-k1b1`; `s8=d2c1-d2d1`; `k0b1=ROL(s4,7)^s8`; `s2=ROL(s14,8)^K2d`; `s6=ROR(K2b^s10,7)`; `k0c1=ROL(k0b1,12)^IV[4]`; `s12=s8-k0c1`; `w7=s3-k3a1-k3b1`; `w12=d2a1-s2-s7`; `k0d1=k0c1-IV[0]`; `s0=ROL(s12,8)^k0d1`; `w5=s2-K2a-K2b`; derived `A=c0b1+w6+x4+w2`, `L=RX15_24^s15`, `S05=s0+s5`, `RC0D1=ROL(c0d1,16)`.
  2. *Member (`scalar_member`, given `e1 in class(ETA)`):*
     `y=e1-Y3`; `u=ROL(y,7)`; `y8=u^c0b1`; `y12=y8-c0c1`; `y0=ROL(y12,8)^c0d1`; `x0=y0-A`; `omega=(ROL(x0,16)^L)+e1-S05`; `c0a1=y0-c0b1-w6`; `d0d1=x0^RX15`; `x12=c0a1^RC0D1`; `d1c1=X11-x12`; `d1d1=d1c1-s11`; `x1=ROL(x12,8)^d1d1`; `d1a1=ROL(d1d1,16)^s12`; `w10=d1a1-s1-s6`; `d0c1=s10+d0d1`; `d0b1=ROR(s5^d0c1,12)`; `x10=d0c1+X15`; `x5=ROR(d0b1^x10,7)`; `c1a1=x1+x5+w3`; `c1d1=ROR(x13^c1a1,16)`; `c1c1=x9+c1d1`; `c1b1=ROR(x5^c1c1,12)`; `y1=c1a1+c1b1+w10`; `y13=ROR(c1d1^y1,8)`; `y9=c1c1+y13`; pass extras `d1b1=ROR(s6^d1c1,12)`, `x6=ROR(d1b1^X11,7)`, `c2a1=x2+x6+w7`, `c2d1=ROR(x14^c2a1,16)`, `c2c1=x10+c2d1`, `c2b1=ROR(x6^c2c1,12)`, `w8=(ROL(d0d1,16)^s15)-S05`, `w9=x0-(ROL(d0d1,16)^s15)-d0b1`, `w11=x1-d1a1-d1b1`.
  3. *Trial (`build_messages_ct`, given `c1 in Q*_0 union Q*_1`):*
     `e1d1=c1-Y11`; `e1a1=ROL(e1d1,16)^y12`; `y6=e1a1-y1-w12`; `y10=ROL(y6,7)^c2b1`; `y14=y10-c2c1`; `y2=ROL(y14,8)^c2d1`; `w0=y2-c2a1-c2b1`; `k0a1=IV[0]+IV[4]+w0`; `t=ROL(k0d1,16)^k0a1`; `w1=s0-k0a1-k0b1`.
- **Lemma Q (Exact `class(ETA)` and 100% Disjoint Cubes `Q*_0`, `Q*_1`).**
  `class(ETA) = {e1 : (e1 & 0x71127e29) == 0x31027801}` has size `2^17 = 131,072`. `Q*_0 = {c1 : (c1 & 0x141f00a3) == 0x101600a1}` (`|Q*_0| = 2^21`, bit 7 = `1`) and `Q*_1 = {c1 : (c1 & 0x141f03a3) == 0x10160221}` (`|Q*_1| = 2^19`, bit 7 = `0`) satisfy **`Q*_0 intersect Q*_1 = empty`**, so all 6 outcomes `S2 = {(0,0),(0,1),(0,2),(0,3),(1,1),(1,3)}` are 100% disjoint.
- **Lemma IP & Multi-Beta Theorem C.** Step CO/CT is invertible on `(ow, e1, c1)`. Whenever `(ow, e1, c1)` has `t != 0`, `E1` realizes `(BETA_bi, tau_ja, EPS_bi)`, and `E3` realizes `(ETA, theta_ja, tau_ja, EPS_bi)` for `(bi, ja) in S2`, then `ROR(BETA_bi ^ EPS_bi, 7) == MU_bi == ROR(ETA ^ EPS_bi, 8)` forces `CV(M_A, chunk t) == CV(M_B, chunk t)` on all 256 bits, hence `blake3-r2(M_A) == blake3-r2(M_B)` with `|M_A| != |M_B|`.

---

## 4. Exact Coupled 7-Word Model Count (`count.py`) and Premise `H1'`

### 4.1 Exact 6-Outcome Count Table (`S2`)

| Outcome | `bi` | `ja` | `beta` | `eps` | `tau` | Exact `L` | Exact `N3` | Exact `L * N3 / 2^81` |
| :-: | :-: | :-: | :---: | :---: | :---: | ---: | ---: | ---: |
| 0 | 0 | 0 | `0a3141f0` | `263951ae` | `1e314112` | `2^53` | `7 * 2^57` | `3,758,096,384` |
| 1 | 0 | 1 | `0a3141f0` | `263951ae` | `1e314312` | `2^53` | `2^59` | `2,147,483,648` |
| 2 | 0 | 2 | `0a3141f0` | `263951ae` | `1a314112` | `2^54` | `9 * 2^54` | `1,207,959,552` |
| 3 | 0 | 3 | `0a3141f0` | `263951ae` | `1a314312` | `2^54` | `2^56` | `536,870,912` |
| *Sub `b0`* | — | — | — | — | — | `3 * 2^54` | — | **`7,650,410,496`** |
| 4 | 1 | 1 | `3a3141f0` | `063951ae` | `1e314312` | `2^52` | `2^61` | `4,294,967,296` |
| 5 | 1 | 3 | `3a3141f0` | `063951ae` | `1a314312` | `2^53` | `2^58` | `1,073,741,824` |
| *Sub `b1`* | — | — | — | — | — | `3 * 2^52` | — | **`5,368,709,120`** |
| **Total `S2`** | — | — | — | — | — | — | — | **`R_S = 13,019,119,616`** (`12,416 * 2^20`) |

Excluding at most one `t = 0` value per disjoint cube yields `STEP_RATE_NUM = (2^21 - 1)*(R_B0 << 11) + (2^19 - 1)*(R_B1 << 13) = 55,916,633,324,926,271,488` (`2^-62.400089`/step).

### 4.2 Verbatim Arbitrary-Precision `count.py`

```python
from collections import defaultdict
M = 0xFFFFFFFF
Y3, DY3, Y11, DY11, DELTA = 0xF879B8EC, 0x0F0D8E27, 0x8A048047, 0xF3F2FF61, (-2) & M
ETA = 0x7E297112
OUTCOMES = (
    (0x0A3141F0, 0x263951AE, 0x1E314112), (0x0A3141F0, 0x263951AE, 0x1E314312),
    (0x0A3141F0, 0x263951AE, 0x1A314112), (0x0A3141F0, 0x263951AE, 0x1A314312),
    (0x3A3141F0, 0x063951AE, 0x1E314312), (0x3A3141F0, 0x063951AE, 0x1A314312),
)
def ror(v, n): return ((v >> n) | (v << (32 - n))) & M
def rol(v, n): return ror(v, 32 - n)
def sgn(p, X): return (X - 2 * p) & M
def pats(X, d):
    w = (X - d) & M
    if (w & 1) or ((w >> 1) & ~X): return ()
    return (w >> 1, (w >> 1) | 0x80000000) if (X >> 31) else (w >> 1,)
def submasks(X):
    q = X
    while True:
        yield q
        if q == 0: break
        q = (q - 1) & X
def e1_dp(Bc, qc, tau, need, R8, pd, pc, eps):
    st = [1, 0, 0, 0]
    for i in range(32):
        nt = [0, 0, 0, 0]
        xs = ((qc >> i) & 1,) if ((Bc >> i) & 1) else (0, 1)
        zs = ((pd >> i) & 1,) if ((R8 >> i) & 1) else (0, 1)
        y11i, ti, ni = (Y11 >> i) & 1, (tau >> i) & 1, (need >> i) & 1
        ei, pi = (eps >> i) & 1, (pc >> i) & 1
        for s, w in enumerate(st):
            if not w: continue
            bo, ca = s >> 1, s & 1
            for x in xs:
                v = x - y11i - bo
                if ti and (v & 1) != ni: continue
                nbo = 1 if v < 0 else 0
                for z in zs:
                    sm = x + z + ca
                    if ei and (sm & 1) != pi: continue
                    nt[(nbo << 1) | (sm >> 1)] += w
        st = nt
    return sum(st)
def L_count(beta, eps, tau):
    Bc, R8 = rol(beta, 12), ror(tau, 8)
    mult = defaultdict(int)
    for q in submasks(beta):
        for pa in pats(tau, (sgn(q, beta) + DELTA) & M): mult[pa] += 1
    tot = 0
    for qc in pats(Bc, DY11):
        for pd in submasks(R8):
            rpd = rol(pd, 8)
            for pc in pats(eps, (DY11 + sgn(pd, R8)) & M):
                for pa, w in mult.items():
                    tot += w * e1_dp(Bc, qc, tau, rpd ^ pa, R8, pd, pc, eps)
    return tot << (32 - beta.bit_count())
def y4_dp(Me, qe, Psi, target):
    st = [1, 0]
    for i in range(32):
        nt = [0, 0]
        es = ((qe >> i) & 1,) if (i < 31 and ((Me >> i) & 1)) else (0, 1)
        y3i, pi, ti = (Y3 >> i) & 1, (Psi >> i) & 1, (target >> i) & 1
        for bo, w in enumerate(st):
            if not w: continue
            for e in es:
                v = e - y3i - bo
                if pi and (v & 1) != ti: continue
                nt[1 if v < 0 else 0] += w
        st = nt
    return st[0] + st[1]
def g_dp(pg, Psi, kfix, AE, pt, T):
    st = [1, 0]
    for i in range(32):
        j, nt = (i + 8) & 31, [0, 0]
        xs = ((pg >> i) & 1,) if ((Psi >> i) & 1) else (0, 1)
        zs = ((kfix >> j) & 1,) if ((AE >> j) & 1) else (0, 1)
        ti, pti = (T >> i) & 1, (pt >> i) & 1
        for ca, w in enumerate(st):
            if not w: continue
            for x in xs:
                for z in zs:
                    sm = x + z + ca
                    if ti and (sm & 1) != pti: continue
                    nt[sm >> 1] += w
        st = nt
    return st[0] + st[1]
def N3_count(eps, tau):
    A, E, T = ETA, eps, tau
    psi = T ^ ror(T, 1); Psi = rol(psi, 12); B8 = ror(A ^ E, 8); AE = A | E; X = A & E
    Me = rol(ETA, 16); qe = pats(Me, DY3)[0]
    d2 = [(pf, pe) for pf in submasks(psi) for pe in pats(E, (DY3 + sgn(pf, psi)) & M)]
    by_d1 = defaultdict(list)
    for ph in submasks(A):
        d1 = sgn(ph, A)
        if pats(Psi, d1): by_d1[d1].append(ph)
    tot = 0
    for d1, phs in by_d1.items():
        d3 = [(rol(pb, 8), pt) for pt in submasks(T) for pb in pats(B8, (sgn(pt, T) - d1) & M)]
        if not d3: continue
        for pg in pats(Psi, d1):
            wg = defaultdict(int)
            for pf, pe in d2: wg[pe & X] += y4_dp(Me, qe, Psi, rol(pf, 12) ^ pg)
            for xval, yw in wg.items():
                if not yw: continue
                for ph in phs:
                    phx = (ph ^ xval) & X
                    for kb, pt in d3: tot += yw * g_dp(pg, Psi, kb | phx, AE, pt, T)
    return tot << (32 - AE.bit_count())
r_S = 0
for beta, eps, tau in OUTCOMES:
    q, rem = divmod(L_count(beta, eps, tau) * N3_count(eps, tau), 1 << 81)
    assert rem == 0; r_S += q
assert r_S == 13_019_119_616
```

### 4.3 Score-Critical Premise `H1'` (Rate, Clustering, and Straddling-Slice Share)

Let `N_c` be the number of listed good valid trials (`t != 0, R = 0`, outcome `(bi, ja) in S2`, `e1 in class(ETA)`, `c1 in Q*_bi`) across all `2^17` outer steps of one fresh uniform context `C`, and let `N_c^(ns)` be the count on the non-straddling slices (`h != h_strad`).
- **`H1'(i)` (Rate floor):** For a uniform outer step `U`, `E[N_o(U)] >= (97 / 100) * STEP_RATE_NUM * 2^-128`.
- **`H1'(iii)` (Straddling-slice share, adapted from `84992368`):** Skipping `h == h_strad` (which occurs on at most `257/4096` of contexts by `Lemma STRAD`) forfeits at most `5/4` times the uniform `1/16` slice share of expected valid trials on straddling contexts, i.e., `E[N_c^(ns)] >= (1 - (257/4096)*(5/64)) * E[N_c] = (260859 / 262144) * E[N_c]`. Combined with `H1'(i)`:
  $$E[N_c^{(\text{ns})}] \ge \frac{97 \cdot 260859 \cdot 2^{17} \cdot \text{STEP\_RATE\_NUM}}{100 \cdot 262144 \cdot 2^{128}}.$$
  Setting **`RUN_CONTEXTS = 23,855,032,019,655`** (`RUN_STEPS = 3,126,726,756,880,220,160`) guarantees `E[N_run^(ns)] >= 0.49594`.
- **`H1'(ii)` (Dependence):** Define the within-context clustering factor $\rho_c := \mathbb{E}[N_c^{(\text{ns})}(N_c^{(\text{ns})} - 1)] / \mathbb{E}[N_c^{(\text{ns})}]$. Premise: $\Pr[N_{\text{run}}^{(\text{ns})} = 0] \le e^{-0.49594} + 0.001 = 0.609998$ (for which $\rho_c \le 0.0065$ suffices by Bonferroni's inequality: each context satisfies $\Pr[N_c^{(\text{ns})} \ge 1] \ge \mathbb{E}[N_c^{(\text{ns})}] (1 - \rho_c / 2)$).

---

## 5. Gen-3 Nuclear Outer Walk Theorems (100% Exact, Zero False Negatives)

The 17 free bits of `e1 in class(ETA)` are partitioned into:
- `HI_OUTER = (25, 26, 27, 31)` (16 slices `h = 0..15`, 8,192 members/slice),
- `SUPER_BITS = (1, 2, 4)` (8 super-clusters `s = 0..7`, 1,024 members/super-cluster),
- `MID_BITS = (6, 7, 8, 15)` (16 clusters `m = 0..15`, 64 members/cluster),
- `HALF_BIT = (16)` (2 half-clusters `half in {0, 1}`, 32 members/half-cluster),
- `QUAD_BITS = (18, 19, 21, 22)` (16 quads `q = 0..15`), and `TWIN_BIT = (23)` (2 twins `tw in {0, 1}`).

### 5.1 `Lemma AC` (`Auto(2)` Containment) and `Lemma STRAD` (Skipping `h_strad`)
- **Lemma AC (from `05716c77`, verified in `--selftest`):** Because `EPS_1 = EPS_0 ^ 2^29`, `EPS_0[28] = 0`, and `SIGMAS[1][28] = SIGMAS[3][28] = 1`, the minimized DFA for `beta_1` (`ja in {1, 3}`) is strictly contained in `Auto(2)` for `beta_0` (34 reachable product pairs, 0 escapes), with identical unique wrap-around carry `a20` across all 14 alive `beta_1` states at bit 17. Hence every filter table (`GR2_17`, `L2_17`, `R1_14`, `L1_14`) serves all 6 outcomes of `S2` with zero false negatives.
- **Lemma STRAD (Straddling-Slice Detection & Skip):** On any slice `h != h_strad`, `y0[8..15] != A[8..15]`, so `bo16 = 1[(y0 & 0xFFFF) < (A & 0xFFFF)] = 1[y0[8..15] < A[8..15]]` is **100% invariant** across all 8,192 members of slice `h`. `h_strad` is detected in `O(1)` (22 ops) per context and skipped completely (`<= 257/4096` of contexts have `h_strad in 0..15`), eliminating `STRAD_64` and `Y9_PARTIAL` entirely.

### 5.2 `Lemma SC1024` (1,024-Member Super-Cluster Invariance & Exact 4-Entry O(1) Selector)
**Theorem (`Lemma SC1024`).** On every non-straddling slice `h != h_strad`:
1. `MID_BITS = (6, 7, 8, 15)` and `CLUST_BITS = (16, 18, 19, 21, 22, 23)` enter `y` only at bits `>= 6`, so `u[7..11] = y[0..4]` is 100% invariant across all 1,024 members of a super-cluster `(h, s)`. Moreover, `SUPER_DE[s]` is always even, so `u[7] = y[0] = (1 - 12) & 1 = 1` is constant across all 8 super-clusters of slice `h`, making `bo8 = 1[(y8_h & 0xFF) < (c0c1 & 0xFF)]` invariant across all 8 super-clusters. Together with `bo16` invariance (`Lemma STRAD`), **`omega[0..3]` is 100% invariant across all 1,024 members of super-cluster `(h, s)`** and depends only on context nibbles + `(bo8, bo16, s)`.
2. Every passing word of `Auto(2)` satisfies `omega[1] == 1` and `omega[3] == 0`.
3. Toggling bit 2 of `s` (`e1[4]`, weight `+16`) flips bit 3 of `y[1..4]` -> `y12[8..11]` -> `y0[16..19]` -> `x0[16..19]` -> `omega[3]` with zero carry into `omega[0..2]`. Exhaustive enumeration over all `16,384` 2-bit configurations `(cb2, cc2, cd2, A2, L2, S2, bo8, bo16)` (verified in `frontline.py --selftest`) proves that **for EVERY context and EVERY `(bo8, bo16) in {0,1}^2`, EXACTLY `2` of the `8` super-clusters satisfy `(omega[1] == 1, omega[3] == 0)`**.

**Consequence:** Precomputing the 4-entry per-context LUT `CTX_SC4[0..3]` once in `CTX_SETUP` cuts `REP_BATCH` by **4x**: from 128 clusters/slice (`19` batches) to **32 clusters/slice (`4` full 7-lane batches + `1` 4-lane batch = `5` batches/slice)**!

### 5.3 Unified `GR2_17` (`32 KiB`) & Inlined Rolled `OPEN_64`
We replace BOTH `G15` (`4 KiB`) and `R2_17` (`32 KiB`) with ONE unified `32,768 x 8-bit` table **`GR2_17` (`32 KiB`)** packing all four 2-bit `R2_17` states `(s17_00, s17_01, s17_10, s17_11)` at `lo15 = om0 & 0x7FFF`. A single `LD` in `REP_BATCH`'s rolled lane loop tests `gr_b != 0` (exact `G15` equivalence: `4,304 / 32,768` non-zero) AND immediately supplies both `s17_0` (half 0) and `s17_1` (half 1) in `OPEN_64_INLINE` with **zero `R2_17` loads** and **zero return dispatch**!

### 5.4 `Lemma B5_QUAD` (Exact 12-Entry Per-Context LUT), Zero-Carry Twin XOR, and `EX_STK[64]`
**Theorem (`Lemma B5_QUAD`).**
1. Because `(e1 mod 2^18) >= 0x27801 > 0x1b8ec = (Y3 mod 2^18)` and `e1[18..22] == 0` when `q = 0`, we have **`y_h[18..22] == (0 - 30) mod 32 = 0x02` unconditionally** across all 8,192 half-clusters.
2. For any non-straddling half-cluster `(e_h, u_h, y12_h, y0_h, x0_h, om_h)`, all 16 `B5(om_q)` bits (`B5(om) = (0xEFE0000F >> ((om >> 17) & 31)) & 1`) depend ONLY on context 5-bit constants plus the 12-valued key `k12 = (bo25 << 3) | (bo1 << 2) | c17_idx` (`bo25 = ((u_h ^ c0b1 ^ c0c1 ^ y12_h) >> 25) & 1`, `bo1 = ((y0_h ^ x0_h ^ A) >> 1) & 1`, `c17_idx = ((om_h >> 17) - (((x0_h >> 1) ^ L5) & 31) + S5) & 3 in {0, 1, 2}`).
3. **Exact `{6, 8}` Popcount Theorem:** Toggling bit 4 of `q5` (`q ^= 8`, `e1[22]`) flips bit 4 of `om_q[17..21]` with zero carry. In `0xEFE0000F`, every pair `{v, v^16}` sums to `1` except `v in {4, 12}` (`(v & 7) == 4`), which sums to `0`. Toggling `q ^= 4` leaves `om_q[17..19]` unchanged. Exhaustive verification over all `8^6 = 262,144` 3-bit configs proves `#{q0 in 0..3 : om_q[17..19] == 4} in {0, 1}`, hence **`popcount(B5, q=0..15) in {6, 8}` unconditionally** (exact mean `7.000`).
4. **Zero-Carry Twin XOR Identity:** Exhaustively verified across all `65,536` primary/twin pairs (`0` exceptions, proved in `--selftest`): every primary `e1` (`tw = 0`) has `y_prim[23..24] == 0b01`, so `u_prim[30..31] == 0b01` and `y_twin = y_prim + 2^23` flips `y[23..24]` to `0b10` with zero carry into bit 25; hence **`pe_t = pe_p ^ B_BIT23`** and **`pu_t = pu_p ^ B_BITS30_31`** (`0xC0000000` broadcast) build all 7 twins in **2 packed XOR ops with zero inter-lane carry**!

**Consequence:** Precomputing the 12-entry `(DE_7, DU_7, EX)` LUT once in `CTX_SETUP` eliminates ALL dead-lane `omega7` work, `e15_buf`, `E15_FLUSH`, and `E_PUSH_PAIR`. On `pop == 8`, 7 primaries enter `Y9_DIRECT` directly and the 8th pushes `(e, u, s17, t14)` to a `64`-slot `EX_STK` (2 KiB); on `pop == 6`, lane 6 pops from `EX_STK` if non-empty, patching lane 6's `t14` bit (1 XOR at bit 230 of `r_bt5_14_b`, restoring after the flush) AND lane 6's `s17` tag in `s17_7` (2-bit clear+insert, already inside the 67-op `OPEN_32_B5QUAD` count). `EX_STK` drains 7 lanes whenever `ex_sp == 64` or in `<= 7`-lane batches at `CTX_END`.

### 5.5 Guarded `SUB` in `Y9_DIRECT`, 6-Bit 64x `Lemma Y9_FAST` + `Lemma B14`, `T29_31`, and `TJ12_03`
1. **`Y9_DIRECT` (`82` ops/7 lanes, down from `128` in Gen-2):** Drops `om` computation from the 7-lane path (recovering scalar `om` only on the `0.026%` `M1_CHECK` lanes), drops redundant `px0 & M32_P` (since `x0 < 2^33` -> `x10 < 2^34 < 2^36`, Lemma MB preserved), keeps all 18 context 7-lane broadcasts in registers, and uses guarded `SUB` (`d1d1 = B_K - x12` with `B_K = bcast7((X11 - s11) & M) + bcast7(2^33)`, adapted from `357be0da`).
2. **Lemma Y9_FAST (5-Bit DFA Prefilter):** Exhaustive DFA BFS over all `2^29` `Auto(1)` inputs (`0` violations, verified in `--selftest`) proves every passing `y9` satisfies `((y9 ^ (y9 >> 1)) & 0x0E009000) == 0x08001000`.
3. **Lemma B14 (Exact Bit-14 Coupled Parity Theorem — NEW!):**
   - For every `Auto(2)` word `E = omega`, `E[1] = 1` and `E[3] = 0`. Adding `DY3 & 0xF = 0b0111` forces `Ep[2] == E[2]` and `(E ^ Ep)[3] == 1` unconditionally.
   - Exhaustive check across all 6 `S2` outcomes and all 4 carry states `(u, a)` at bit `d = 14` (where `ETA[14]=1, gam[14..15]=0b11, sg_r[14..15]=0b10, ep_r[14..15]=0b11`, verified in `--selftest`) proves **`TJ1 & TJ2 != 0` at `d = 14` iff `y[14] ^ y9[14] ^ omega[2] == 1`**!
   - Since `y[14] = u0[21]` and `omega[2] = om0[2]` are **100% invariant across all 64 members of `OPEN_64`**, `T14 = ((u0 >> 21) ^ (om0 >> 2) ^ 1) & 1` is computed ONCE per `OPEN_64` and fused directly into `Y9_FAST` as a **6-bit (`64x`) packed prefilter** (`d = (((y9 ^ (y9 >> 1)) & B_M5) | (y9 & B_BIT14)) ^ r_bt5_14_b`, `hit = (d - B_ONE) & (~d) & r_fl_b31`).
   - This immediately cuts `Y9_FAST_HIT`, `M1_CHECK`, `PASS_PRE`, and `R1_14` queries in half, shrinking `R1_14` from `512 KiB` to 2-bit packed **`4 KiB`** (`-508 KiB` RAM freed!).
4. **`T29_31` (`256 B` Wrap-Around Precheck — NEW!):** All 6 `S2` outcomes share identical `(gam[29..31], sg_r[29..31,0], ep_r[29..31,0])`. Thus existence of any valid 3-bit path `d = 29..31` ending with carry `a20` depends only on the 11-bit key `k29 = (y9[29..31]) | (y[29..31]<<3) | (om[17..19]<<6) | (c17<<9) | (a20<<10)` (`2,048` bits = **`256 B`**, `256/2,048` alive). Evaluated in `PASS_PRE_T29` (`26` ops) BEFORE `TJ12_03`, it **kills `42.85%` of `B14`-passing steps** with zero false negatives!
5. **`TJ12_03` (`128 KiB` `d = 0..3` Precheck & 8-State Packing):** Adapted from `1705ad79`'s 15-bit key `K = (y9&15) | ((y&15)<<4) | (((om>>20)&31)<<8) | (c20<<13) | (a20<<14)`: exhaustive enumeration proves every alive key has **EXACTLY `8`** `d = 4` states `(h4 = h0 | (j<<1), st4[j])` for `j = 0..7`. Packing `1 | (h0<<1) | sum(st4[j]<<(2+2j))` into 32-bit `TJ12_03[K]` kills another `33.3%` BEFORE register spill (leaving only **`18.9%` of Gen-2 passes = `0.0000745` alive passes/step** entering the solver!) AND eliminates `d = (0,1)`, `d = (2,3)`, and `D4_STATES` completely.

---

## 6. Gen-3 Nuclear Solver & Worst-Case `Lemma CM` (`CM_MAX = 22,000,000`)

On each surviving pass (`PASS_SPILL_RESTORE`: saves 22 dynamic regs, recovers `y12 = ROR(y0^c0d1, 8)` + `c2c1, c2b1, y1w`, calls solver, restores 22 dynamic + 18 bcast regs = `116` ops):
1. **`U_PASS_KEY_BASE` (`98` ops):** Computes `Ep, E_r, Ep_r, yq_w, ee_w`, scatters `(Q, E_r, Ep_r, yq_w)` into 128-bit `r_QEEY`, builds `pk4` and `pk12`, and loads 32-bit `r_t12_word = TJ12_12x2[pk12]` ONCE per pass.
2. **`d = 4..6` (`TJ12_3x4`, `128 KiB`, `max_ch <= 1`):** Packs all 4 `st4 in {0..3}` entries into one 64-bit word per `(fam, pk4)` (`U_FAM_SETUP_3x4 = 18`). If `t3_w == 0`, skips the entire family in 1 `BRZ`; otherwise loops `j = 0..7` in-register (`U_LO3_4_DEAD = 12`, `U_LO3_4_ALIVE = 30`, zero `LD`).
3. **Lazy 4-Lane 20-Bit SWAR Guards (`G_JOINT4`):** Built lazily on the first alive `d = 7` state (`U_SWAR_BUILD = 44`). `U_G7_JOINT4` (`28` ops) checks `c1[26,28] == 0x08` across all 4 `(c16, c9)` lanes and both `c25 in {0, 1}`, producing a 4-lane bit-19 alive mask `am` carried down the tree and narrowed in-place by `U_G_4LANE` (`22` ops at `d = 9` and `d = 15`) and `U_G17_4LANE` (`28` ops at `d = 18` for **both** `beta_0` and `beta_1`, replacing Gen-2's 56-op scalar `G17_B1`). *(Note: `(d - B4_ONE) & (~d)` borrows across a zero lane into the next lane; if lane `k` is zero and lane `k+1` has `d == 1`, lane `k+1`'s bit 19 can receive a harmless false-positive `1` while every truly zero lane ALWAYS sets its own bit 19 to `1`, so false negatives are strictly impossible — verified across 50,000+ roots and 64 lossless contexts.)*
4. **Fused `d = 7..8` (`TJ12_2_7`, `8 KiB`) + `G9` Before Push:** Loads both `beta_0` and `beta_1` 16-bit entries in one 32-bit `LD` (`U_LO2_7_FUSED = 18`), filters each child with `G9` (`U_LO2_7_CH = 10` + `U_G_4LANE = 22`) BEFORE pushing onto `STK_LO` (`U_LO_PUSH_REG = 16`, 48-bit register-resident stack up to 5 frames + RAM spill fallback; `U_LO_POP_REG = 18`).
5. **Low-Bit Schedule `9 -> 11 -> 15 -> 18 -> 19`:**
   - `d = 9..10` (`TJ12_2_9`, `16 KiB`, `U_LO2_9 = 30`, plus `U_LO2_9_CH = 12` per pushed child `cc >= 1`),
   - **`d = 11` Carry Reset + In-Register `TJ12_12x2` (`32 KiB`, `0` `LD`!):** Because bit `11` of `E_r` is bit `31` of `E + f` (MSB mod `2^32`), `TJ12_1_11` (`256 B`, `U_LO1_11 = 16`) checks only `TJ1` and resets `a12 = 0` (`st12 in {0, 1}`). Each `d = 11` child looks up `st12` in ALREADY-LOADED `r_t12_word` (ZERO `LD`!): dead children charge `U_T12_DEAD = 12`, while alive children charge `U_T12_ALIVE = 34` to decode the compact 10-bit `d = 12..14` pair `(dh = 6, dg = 2, dst in {1, 3})` directly to `d = 15`!
   - `d = 15..17` (`TJ12_15`, `64 KiB`, `max_ch <= 1` deterministic -> ZERO push, `U_LO3_15 = 26`),
   - `d = 18` (`TJ12_1_18`, `256 B`, `U_LO1_18 = 44`, covering worst-case `cnt <= 2` child decode and `sub`-masked `jb` dispatch) -> pushes HI roots `(19 + jb)`.
6. **Fused 1-Table High Solver (`TJ123_HI`, 21 Unique Tables = `41,472 B = 40.50 KiB`) + `G26` + `G28`:** Eliminates Gen-2's `120`-op `U_HI_SETUP` completely! Each step `d = 19..31` is ONE lookup in `TJ123_HI` (`U_HI_STEP_1TBL = 52`, `U_HI_PUSH = 24`, `U_HI_POP = 16`, 16-word RAM `STK_HI`), guarded by `U_G26 = 18`, `U_G28 = 18`, `U_LEAF = 27`, `U_CERT = 56`.

**Lemma CM (Exact Worst-Case Per-Pass Cap `CM_MAX = 22,000,000`).**
Exhaustive enumeration over all `TJ123_HI` entries proves `max_hi_ch[19..31] = (2, 1, 1, 2, 2, 1, 1, 2, 1, 1, 1, 1, 2)`: only depths `{19, 22, 23, 26, 31}` can ever branch (`<= 32` leaves per HI root, `<= 115` HI steps, `<= 31` `HI_PUSH`, `<= 32` `HI_POP`, `<= 8` `G26`, `<= 16` `G28`, `<= 32` `LEAF`, `<= 32` `CERT`). Hence every HI root costs at most `115*52 + 31*24 + 32*16 + 8*18 + 16*18 + 32*(27+56) = 10,324` ops. In the low tree, exact exhaustive table maxima `(mc4=1, mc7_b0=2, mc7_b1=2, mc9_b0=2, mc9_b1=4, mc11=2, mc12=2, mc15=1, mc18=2)` yield across both families at most `16` `d7` nodes -> `64` `d9` (`32 b0 + 32 b1`) -> `192` `d11` (`64 b0 + 128 b1`) -> `384` `d12` -> `768` `d15/d18` (`256 b0 + 512 b1`) -> `256*2*2 + 512*2*1 = 2,048` HI roots, with at most `2,816` `STK_LO` pushes and `2,820` pops (`<= 211,002` LO ops under the upgraded weights). Therefore every pass terminates unconditionally within `211,002 + 2,048 * 10,324 = 21,354,554 < CM_MAX = 22,000,000` ops (over `89x` above the max `245,826` observed across `~10.2M` alive passes in `PREREG_37_GEN3_V2`!). Furthermore, at most `16 * 2 * 16 * 2 * 8 * 2 = 16,384` members per context ever reach `Y9_DIRECT`, proving the exact deterministic per-context solver cap **`L_C = 16,384 * CM_MAX = 360,448,000,000`**.

---

## 7. Zero-Placeholder Word-RAM Audit, Register Allocation, and `< 1 MiB` Memory

Machine model (`collision-frontier-v5`): 256-bit word RAM, 64 registers, `430` units/compression, `32 B`/word, `32 B`/scalar-imm insn, `64 B`/256-bit-imm insn, allowed ISA `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, CMP, BR*, RAND}`, zero `MUL`/`CALL`/`RET`/`ROR32`.

### 7.1 Audited Block Table (Zero Placeholders; Every Block `actual <= charged`)

| Block | Actual Ops | Charged Weight | Static Insns (sc/wd) | Static Code B |
| :--- | ---: | ---: | ---: | ---: |
| `CTX_SETUP` (co_ctx, `h_strad`, SC4, B5_12, 16 slice hdrs, `CTX_END`) | 5,303 | incl. in `U_CTX_FIXED` | 560 (558/2) | 17,984 |
| `REP_BATCH_FULL` (x64/ctx) & `REP_BATCH_LAST4` (x16/ctx) | 114 / 74 | `U_CTX_FIXED = 13,800` | 80 (68/12) | 2,944 |
| `OPEN_64_INLINE` (inlined in rolled lane loop) | 48 | `U_O64 = 48` | 48 (48/0) | 1,536 |
| `OPEN_32_B5QUAD` (12-entry LUT + `EX_STK` + twin XOR) | 67 | `U_O32 = 68` | 67 (65/2) | 2,208 |
| `EX_STK_DRAIN` (`<= 7` slots packed into `Y9_DIRECT`) | 189 | `U_EX_DRAIN = 190` | 39 (36/3) | 1,344 |
| `Y9_DIRECT` (`y0x0_7` + `y9_body` + 6-bit 64x `Y9_FAST+B14`) | 81 | `U_Y9_DIRECT = 82` | 81 (62/19) | 3,200 |
| `Y9_FAST_HIT` (binary hit-scan + 2b `R1_14` + 4b `L1_14`) | 35 | `U_Y9_FAST_HIT = 36` | 35 (31/4) | 1,248 |
| `M1_CHECK` (scalar `om` recovery + `L2_17`) | 31 | `U_M1 = 32` | 31 (31/0) | 992 |
| `PASS_PRE_T29` (256-B `T29_31` check) | 25 | `U_PRE_T29 = 26` | 25 (25/0) | 800 |
| `PASS_PRE_D03` (128-KiB `TJ12_03` check) | 25 | `U_PRE_D03 = 26` | 25 (25/0) | 800 |
| `PASS_SPILL_RESTORE` (22 ST, `y12/c2c/c2b`, 40 LD) | 114 | `U_PASS_ALIVE = 116` | 114 (114/0) | 3,648 |
| Solver: `U_PASS_KEY_BASE` / `U_SWAR_BUILD` / `U_FAM_SETUP_3x4` | 98 / 42 / 18 | `98 / 44 / 18` | 158 (136/22) | 5,760 |
| Solver: `U_LO3_4_DEAD` / `ALIVE` / `U_G7_JOINT4` / `U_LO2_7_FUSED` / `CH` | 12/29/28/17/9 | `12 / 30 / 28 / 18 / 10` | 82 (70/12) | 3,008 |
| Solver: `U_G_4LANE` / `U_G17_4LANE` / `U_LO2_9` / `U_LO2_9_CH` / `U_LO1_11` | 21/27/29/11/16 | `22 / 28 / 30 / 12 / 16` | 104 (99/5) | 3,488 |
| Solver: `U_T12_DEAD` / `U_T12_ALIVE` / `U_LO3_15` / `U_LO1_18` | 12/33/26/43 | `12 / 34 / 26 / 44` | 114 (114/0) | 3,648 |
| Solver: `U_LO_PUSH_REG` / `U_LO_POP_REG` | 16 / 18 | `16 / 18` | 34 (34/0) | 1,088 |
| Solver: `U_HI_STEP_1TBL` / `HI_PUSH` / `HI_POP` / `G26` / `G28` / `LEAF` / `CERT` | 51/19/14/18/18/26/56 | `52/24/16/18/18/27/56` | 204 (204/0) | 6,528 |
| Cold branch-arm stubs (`O32_POP8`, `H_HI3/23`, RAM spill, `d=31`) | — | charged above | ~140 (136/4) | 4,608 |
| **Total Phase 1 Static Code** | — | — | **~1,941** | **64,832 B** (`63.31 KiB`) |

*Key Hot/Upgraded Block Instruction Breakdowns (`actual <= charged`):*
- **`Y9_DIRECT` (81 <= 82):** `y0x0_7` (`9`: `XOR, ADD, 4-op PROR7_24, XOR, ADD` + `W+=82` omitted; charged in `W`) + `y9_body_allreg` (`55`: `ADD c0a1`, `XOR d0d1`, `XOR x12`, guarded `SUB d1d1 = B_K - x12`, `7` x 4-op `PROR7` (`28`), `9` `ADD`, `11` `XOR`, `3` mask/glue) + 6-bit 64x `Y9_FAST+B14` (`17`: `SHR, XOR, AND, AND, OR, XOR, SUB, NOT, AND, AND, BRZ` + `W+=82`, `LD/BR` return dispatch).
- **`OPEN_64_INLINE` (48 <= 48):** extract `(e0, u0, y12, y0, x0, om0)` (`12`), compute `T14` + `LD BT5_14[T14]` (`8`), half-0 `s17` check & `O32` jump (`10`), half-1 scalar `e1h, uh, y12h, y0h, x0h, omh` (`12`), half-1 `s17` check & `O32` jump (`6`).
- **`OPEN_32_B5QUAD` (67 <= 68):** `bo25/bo1/c17` key `k12` (`14`), `LD CTX_B5[k12]` (`DE_7, DU_7, flags`, `6`), build `pe_p, pu_p` (`8`), `pop==6` `EX_STK` pop + lane-6 `t14`/`s17` patch (or `pop==8` push to `EX_STK`) (`19`), primary `Y9_DIRECT` dispatch (`4`), twin XOR `pe_t = pe_p ^ B_BIT23`, `pu_t = pu_p ^ B_BITS30_31` + twin `Y9_DIRECT` dispatch (`10`), `W+=68` & return (`6`).
- **`U_LO2_9` (29 <= 30) & `U_LO2_9_CH` (11 <= 12):** base `LD TJ12_2_9[pk9|st]`, `cnt = w9 & 7`, `BRZ`, first child `ch0` decode into `(h, g, st)` and `i = 11` (`29`); each extra pushed child `cc >= 1` shifts/masks `ch`, ORs `h/g`, sets `st`, increments `cc`, loops (`11 <= 12`, plus `U_LO_PUSH_REG = 16`).
- **`U_T12_DEAD` (12 <= 12) & `U_T12_ALIVE` (33 <= 34):** extract `ch` from `e11`, `s12 = (ch>>2)&1`, shift/mask 16b `t12` from `r_t12_word`, test `t12 & 1`, `BRZ` (`12`); on alive, OR bit-11 `(bh, bg)`, unpack `(h12, g12, s15, ds)` (`10`), build `f0` & `f1 = (h12^6, g12^2, s15^ds)` (`11`), save `first_f` or push `f0` + loop (`12`; total `33 <= 34`, plus `U_LO_PUSH_REG = 16` per push).
- **`U_LO1_18` (43 <= 44):** `LD TJ12_1_18[pk18|(st<<5)]`, `cnt = e18 & 3`, `BRZ` (`11`), worst-case `cnt <= 2` child decode `(nh, ng, nst)` + `bi`/`sub`-masked `jb` loop (`32`; total `43 <= 44`, plus `U_LO_PUSH_REG = 16` per pushed HI root).
- **`U_HI_STEP_1TBL` (51 <= 52):** extract `b4(i)` + `ee_w[i+1]` (`12`), `i >= 20` index `(g[m], h[m+8], st, c3)` + `d==31` `a20` (`14`), `LD HI_PTR[slot] + LD TJ123_HI[idx]` (`9`), branch on `ok = ent & 3` (`0` dead / `1` single / `3` split) + advance `(h, g, st, c3, i)` (`16`; total `51 <= 52`).

### 7.2 Conflict-Free Register Allocation (`<= 64` Registers)
- **Outer + `Y9_DIRECT` (59 / 64 regs live, 5 spare):** 18 context 7-lane broadcasts (`B_c0b1..B_x9`), 10 hot context scalars (`c0b1, c0c1, c0d1, A, L, S05, cb_xor_cc, L5, ctx_b5c, hs`), 21 loop/batch state regs (`W, CREDIT, h, bi_rep, sh, ex_sp, b_sc1, gr_b, t14_cur, r_bt5_14, r_bt5_14_b, r_fl_b31, r_o32ret, r_y9ret, s17_7, pe, pu, om, y12, y0, x0`), 10 Y9/scratch temps (`y1, x12, d0c1, y9, hit, pe_t, pu_t, t0, t1, t2`).
- **Solver (53 / 64 regs live, 11 spare):** 12 pass inputs (`CREDIT, Q, y, E, e1, c2c, c2b, y1w, y12, X, a20, d4_pack`), 9 keys/preloaded words (`Ep, E_r, Ep_r, yq_w, ee_w, r_QEEY, pk4, r_t12_word, t3_w`), 9 SWAR regs (`swar_init, b4_e1, b4_c2c, b4_c2b, b4_y1w, b4_y12, b4_y12_h7, z16_b, am`), 14 traversal/stack regs (`fam, bi, jb, sub, j, i, st, c3, h, g, r_stk_lo, r_sp_lo, sp_hi, ptr_hi`), 9 scratch regs (`r_stk_b1, r_sp_b1, w7_b0, w7_b1, ent, t0..t3`).

### 7.3 Phase 0 / Phase 1 / Phase 2 Peak Memory Accounting (`< 1 MiB`)

| Region | Size (Bytes) | Size (KiB) |
| :--- | ---: | ---: |
| `GR2_17` (32,768 x 8b) + `R1_14` (16,384 x 2b) + `L1_14` (98,304 x 4b) + `L2_17` (4,096 x 8b) | 90,112 | 88.00 |
| `T29_31` (2,048 x 1b) + `TJ12_03` (32,768 x 32b) + `TJ12_3x4` (2 x 8,192 x 64b) | 262,400 | 256.25 |
| `TJ12_2_7` (8 KiB) + `TJ12_2_9` (16 KiB) + `TJ12_1_11` (256 B) + `TJ12_12x2` (32 KiB) + `TJ12_15` (64 KiB) + `TJ12_1_18` (256 B) | 123,392 | 120.50 |
| `TJ123_HI` (21 unique tables: `2 x 256 B (d=19) + 18 x 2,048 B (d=20..30) + 1 x 4,096 B (d=31, 16b)`) | 41,472 | 40.50 |
| Small LUTs (`MID_PACK, HI_E, QUAD, S17_BCAST, BT5_14, AM4, HI_PTR`) + Runtime scratch (`CTX_SC/BC/SC4/B5`, `EX_STK[64]`=2 KiB, `SPILL`, `STK_LO_RAM`, `STK_HI`=512 B) | 10,240 | 10.00 |
| *Phase 1 Data + Scratch Subtotal* | *527,616* | *515.25* |
| Phase 1 Static Code (audited, incl. cold stubs) | 64,832 | 63.31 |
| **Phase 1 Grand Total** | **592,448 B** | **578.56 KiB** (`445.44 KiB` below `1 MiB`!) |
| **Phase 0 Peak (`build_advice_v3.c`, itemized Section 2)** | **1,037,504 B** | **1,013.19 KiB** |
| **Phase 2 Output Peak (streaming BLAKE3 Merkle stack + 2 blocks + code)** | **208,384 B** | **203.50 KiB** |
| **Claimed Peak `M_PEAK`** (`memory_log2_bytes = 19.98869`) | **1,040,384 B** | **1,016.00 KiB** (`< 1 MiB`, zero penalty) |

*(Phase 2 derivation: outputting & verifying the colliding pair `M_A, M_B` of length `1024t + 56/58 B` for `t < 2^32` streams `t` identical all-zero 1,024-byte chunks with a 32-level Merkle CV stack `32 x 32 B = 1 KiB`, 2 message block buffers `128 B`, and `<= 200 KiB` verification/output code/scratch = `208,384 B`, taking at most `2 * (16t + t) < 2^38` compressions = `S_OUT = 430 * 2^38` units, charged unconditionally inside `N_TOTAL`.)*

---

## 8. Deterministic Halts, Exact Integer Ledger, and Power Certificates

### 8.1 Hard Deterministic Halt Gates
1. **Context cap:** Halt cleanly after `RUN_CONTEXTS = 23,855,032,019,655` contexts (`RUN_STEPS = 3,126,726,756,880,220,160`).
2. **Work gate (`W > WB`):** Checked at the start of every context (`W_CTX = 31,247,174` worst-case single in-flight context overshoot).
3. **Credit gate (`CREDIT < CM_MAX`):** Checked immediately before every alive-pass solver entry (`CM_MAX = 22,000,000`), guaranteeing zero negative credit.

### 8.2 Exact Arbitrary-Precision Ledger (`H4'` + `H5_exec`)

Under `H4'` (8 per-step rate bounds clearing BOTH `2^36`-step PRNG arms by `+10.6` to `+15.7` clustered SEs) and `H5_exec` (`E[U_step] <= 260 / 1000 = 0.260`, clearing Arm A by `+11.1 SE` and Arm B by `+14.4 SE`), with `S_HOEFF = isqrt(10 * RUN_CONTEXTS - 1) + 1 = 15,445,075`:
- `O64_BUDGET = ceil(RUN_STEPS * 2055 / 1e6) + 512 * S_HOEFF` (`U_O64 = 48`),
- `O32_BUDGET = ceil(RUN_STEPS * 2065 / 1e6) + 1024 * S_HOEFF` (`U_O32 = 68`),
- `EX_DRAIN_BUDGET = ceil(RUN_STEPS * 115 / 1e6) + 147 * S_HOEFF` (`U_EX_DRAIN = 190`),
- `Y9_FL_BUDGET = 2 * (O32_BUDGET + EX_DRAIN_BUDGET)` (exact deterministic identity `y9_fl == 2*(o32 + ex_drains)`, `U_Y9_DIRECT = 82`),
- `Y9_HIT_BUDGET = ceil(RUN_STEPS * 452 / 1e6) + 2^17 * S_HOEFF` (`U_Y9_FAST_HIT = 36`),
- `M1_BUDGET = ceil(RUN_STEPS * 264 / 1e6) + 2^17 * S_HOEFF` (`U_M1 = 32`),
- `PASS_B14_BUDGET = ceil(RUN_STEPS * 198 / 1e6) + 2^17 * S_HOEFF` (`U_PRE_T29 = 26`),
- `PASS_T29_BUDGET = ceil(RUN_STEPS * 113 / 1e6) + 2^17 * S_HOEFF` (`U_PRE_D03 = 26`),
- `PASS_ALIVE_BUDGET = ceil(RUN_STEPS * 755 / 1e7) + 2^17 * S_HOEFF` (`U_PASS_ALIVE = 116`).

Summing all terms:
- `WB = 2,064,103,514,126,372,532` (`0.660148` ops/step)
- `(RUN_CONTEXTS + 1) * U_CTX_FIXED = 329,199,441,871,252,800` (`0.105286` ops/step)
- `W_CTX = 31,247,174`
- `M_C = ceil(260 * RUN_STEPS / 1000) = 812,948,956,788,857,242` (`0.260000` ops/step)
- `L_C = 16,384 * CM_MAX = 360,448,000,000`
- `T_BERN = (isqrt(40 * L_C * M_C - 1) + 1) + 14 * L_C = 3,428,645,697,029,921` (`0.001097` ops/step)
- `CREDIT = M_C + T_BERN + CM_MAX = 816,377,602,507,887,163`
- `S_ONCE = 2^30`, `S_PREP = 2^44`, `S_OUT = 430 * 2^38`
- **`N_TOTAL = 3,209,816,349,296,531,829` units** (`1.026574` ops/outer step; `N_TOTAL / 430 = 7,464,689,184,410,539.14` compressions).

### 8.3 Tail Probability Budget & Exact Integer Power Certificates
- **Success probability:** By Hoeffding's inequality over the 8 bounded sums (`<= 8 * exp(-20)`) and Bernstein's inequality over `CREDIT` (`<= exp(-20)`), the total early-halt probability is `<= 9 * exp(-20) < 2 * 10^-8`. Under `H1'`, overall success probability is `>= 1 - exp(-0.49594) - 0.001 - 2 * 10^-8 > 0.39000 >= 0.39`.
- **Time certificate (`time_log2 = 52.72901`):** Verified in `frontline.py --selftest`:
  `430^100000 * 2^5272900 <= N_TOTAL^100000 < 430^100000 * 2^5272901` (`log2(N_TOTAL / 430) = 52.72900361...`).
- **Memory certificate (`memory_log2_bytes = 19.98869`):** Verified in `frontline.py --selftest`:
  `2^1998868 <= M_PEAK^100000 < 2^1998869` and `M_PEAK = 1,040,384 < 2^20`.

---

## 9. Experimental Evidence & Honest Limitations

### 9.1 Preregistered Two-PRNG `2^37`-Step Run (`PREREG_37_GEN3_V2`, Participant C Run Outside Organizer Sandbox)
Protocol sealed BEFORE compilation (`prereg_gen3_v3_protocol.txt`, SHA-256 `5dc9cae9da6792f7b99961c1214440ff2062c9e5e90daa5c2bd512742a2e7e7e`). Executed on 8 cores across **`1,048,576` full contexts = `2^37 = 137,438,953,472` real 32-bit outer steps** (`524,288` contexts each for `SplitMix64` and `20-round ChaCha20`, under the upgraded solver weights `U_LO2_9_CH=12, U_T12_DEAD=12, U_T12_ALIVE=34, U_LO1_18=44` and exact `d = 11` mod-`2^32` carry reset):

- **Exhaustive 64-context lossless audit (`8,355,840` non-strad members vs. independent scalar/bit-serial + unguarded 1-bit reference):** `ref_passes = 3,238`, `gen3_alive = 556`, **`sc_fn = gr2_fn = b5q_fn = twin_fn = y9f_fn = b14_fn = t29_fn = d03_fn = solver_fn = 0`**.

| Metric (per outer step) | Arm A (`SplitMix64`, `2^36` steps) | Arm B (`ChaCha20`, `2^36` steps) | Claim Bound (`H4'`/`H5_exec`) | Min-Arm Margin |
| :--- | ---: | ---: | ---: | ---: |
| `opened_64/step` | `0.002043278 ± 0.000000690` | `0.002045483 ± 0.000000691` | `0.002055000` | `+13.8 SE` |
| `opened_32/step` | `0.002045183 ± 0.000001632` | `0.002043718 ± 0.000001635` | `0.002065000` | `+12.1 SE` |
| `ex_drains/step` | `0.000111517 ± 0.000000222` | `0.000111444 ± 0.000000221` | `0.000115000` | `+15.7 SE` |
| `y9_flushes/step` (`= 2*(o32+ex)`) | `0.004313400 ± 0.000003439` | `0.004310324 ± 0.000003445` | `0.004360000` (exact) | `+13.5 SE` |
| `y9_hits/step` | `0.000447478 ± 0.000000376` | `0.000446942 ± 0.000000376` | `0.000452000` | `+12.0 SE` |
| `m1_lanes/step` | `0.000261224 ± 0.000000223` | `0.000260832 ± 0.000000223` | `0.000264000` | `+12.4 SE` |
| `pass_b14/step` | `0.000195663 ± 0.000000172` | `0.000195357 ± 0.000000172` | `0.000198000` | `+13.6 SE` |
| `pass_t29/step` | `0.000111824 ± 0.000000111` | `0.000111617 ± 0.000000110` | `0.000113000` | `+10.6 SE` |
| `pass_alive/step` | `0.000074538 ± 0.000000076` | `0.000074414 ± 0.000000076` | `0.000075500` | `+12.7 SE` |
| `outer_ops/step` | `0.758431837 ± 0.000460739` | `0.758112410 ± 0.000461479` | `0.765280` raw / `0.765434` incl. Hoeff. | `+14.85` / `+15.2 SE` |
| `u_U_solver/step` (`H5_exec`) | `0.256515204 ± 0.000313720` | `0.255488358 ± 0.000313703` | **`0.260000`** | **`+11.1 SE`** |
| **Total ops/step** | `1.014947041` | `1.013600768` | `1.026574` (incl. tails/prep) | — |
| `max_single_pass_debit` | `245,826` | `224,226` | `CM_MAX = 22,000,000` | `89.5x` below cap |
| `H1'(iii)` strad ratio (`32,764` / `32,962` strad ctxs) | `1.00375` pass / `1.00356` alive | `1.00893` pass / `1.01544` alive | `<= 1.25` | `> 40 SE` |

### 9.2 Prior `CandB_2beta6` E1 & 8-Bit Analog Evidence (Carried Unchanged from `05716c77`)
Because the 64-byte `CandB_2beta6` record and `S2` outcome set are 100% unchanged, all three prior sealed two-PRNG runs remain directly valid: `PREREG_E1_V2` (`2^38` real 32-bit `beta_1` trials: `404` vs `384.00` exact model, `1.0521 ± 0.0523`, `Rx(E1) = 1.530`, `0` check failures), `PREREG_E1` (`2^38` `beta_0` trials: `368` vs `384.00`, `0.9583 ± 0.0500`; combined `2^39`: `772` vs `768.00 = 1.0052 ± 0.0362`), and `PREREG_8` (exact 8-bit `L=2` multi-chunk analog over `2^38` trials: `3,121` complete multi-chunk collisions vs `3,060.00` model = `1.01993 ± 0.01826`, `0/401` tree failures).

### 9.3 Organizer-Executed Experiment (`experiments/frontline.py`)
`experiments/frontline.py` (`65,438 B`, SHA-256 `c2c9c12ceca6e26dd8249083cbc49d76f1c4dcbdbf4b9ec600369e022b8d5740`, stdlib-only, no BLAKE3 library) executes the audited Gen-3 Nuclear search on 16 clusters spanning all 16 `HI_OUTER` slices per trial (`flags = 3`), cross-checking `h_strad`, `Lemma SC1024`, unified `GR2_17`, `Lemma B5_QUAD`, `u_twin = u_prim ^ 0xC0000000` (exhaustively over all 65,536 pairs in `--selftest`), `Lemma MB`, guarded `SUB`, 6-bit 64x `Y9_FAST + B14`, `T29_31`, `TJ12_03`, and the full Gen-3 Nuclear solver, plus real `flags = 3` 128-bit half-collisions in both `Q*_0` and `Q*_1` and planted 32-bit E3 roots across all 6 `S2` outcomes, returning distinct 56 vs 58 B root-instance (`t = 0, flags = 11`) half-collisions.
- `--selftest`: `ok: true` (`power_certs: true` at `52.72901` / `19.98869`, `gen3_theorems: true`, `planted_all6: true`, `halt_drills: true`, `gate_drills: true`, `smoke_ok: true` with `425` checks and `0` mismatches).
- Participant 256-trial organizer-seed (`hashsmash-public-seed-v1`) run: `256/256` unique verified pairs in `1.56s`, byte-identical replay, `123,450` checks, `14` `strad_skip`, `2,179` `opened64`, `2,189` `opened32`, `4,748` `y9_flushes`, `474` `y9_hits`, `202` `passes_b14`, `71` `passes_alive`, `28` `leaves`, `281,300` `solver_units`, and **`0` mismatches / `0` skipped_pass / `0` halted**.

### 9.4 Honest Limitations
1. **No full 32-bit 2-round collision is exhibited:** the expected effort `~2^52.73` compressions is beyond direct execution.
2. **Heuristic premises (`H1'`, `H4'`, `H5_exec`) are unproved:** `H1'` transfers E1 marginals (`2^39` trials) and an 8-bit full analog (`PREREG_8`) to the 32-bit joint E1+E3 event (`~2^-62.40`/step), and assumes straddling-slice share `<= 5/4` (`H1'(iii)`). `H4'` and `H5_exec` are supported by participant C run `PREREG_37_GEN3_V2` (`2^37` steps, outside the organizer sandbox) rather than a proof of Step-CO uniformity. Failure of `H4'` or `H5_exec` can only cause an early clean halt (`W > WB` or `CREDIT < CM_MAX`), reducing success probability below `0.39` without ever violating the deterministic worst-case time (`52.72901`) or memory (`19.98869`) bounds.
3. **Organizer experiment scope:** organizer digest checks verify only the 128-bit masked root-instance (`t = 0, flags = 11`) half-collision; counter-instance half-collisions and attack cost are verified by the candidate's deterministic code and proof dossier, not by organizer digest verification.
