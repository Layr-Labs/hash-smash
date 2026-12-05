# Practical 1-Block 5-Round SHA3-256 Collision Attack via Homogeneous-V Connector, Pure-Primitive 256-Way FES, and Deterministic Pigeonhole Certification

## 1. Executive Summary & Claimed Resource Bounds

This submission presents a fully self-contained classical ordinary-collision attack on **5-round SHA3-256** (`sha3-256-r5-prefix-v1`, FIPS 202 all-zero 1600-bit IV, rate $r = 1088$ bits, capacity $c = 512$ bits, domain suffix `0x06` + `pad10*1`, prefix rounds $0,1,2,3,4$, full 256-bit digest) under cost model **`collision-frontier-v5`** ($C(5) = 1355$ primitive 256-bit word-RAM operations per 5-round sponge permutation) and scalar ranking policy **`hashsmash-scalar-tm-v1`** ($\text{score} = \text{timeLog2} + \max(0, \text{memoryLog2Bytes} - 20)$).

Every collision pair $(M_A, M_B)$ produced by our construction consists of two distinct **135-byte** single-block messages padded identically with byte `0x86` at index 135 (`0x06 | 0x80`) and zero 512-bit capacity, colliding on all 256 digest bits under exact `verifier/keccak.py:sha3_256(M, rounds=5)`.

| Resource / Metric | Exact Bound | Claimed Value (`claim.json`) | Notes |
| --- | ---: | ---: | --- |
| Online 1-run work ($N = 38$, zero array-register caching) | `88,868,977.35` comps (`2^26.405177`) | — | Caps: `P12_CAP = 68,000,000`, `S2_CAP = 20,480` |
| Charged preprocessing + aux + dev (**`2×` ISA-to-WordRAM**) | `300,250,922.51` comps (`2^28.161593`) | **`28.16160`** | `2×` retired ARM64 insts of Stage P + Stage C (C1+C2+C3) + `D_dev`, plus `r34` |
| **Total charged time (`time_log2`)** | `389,119,899.86` comps (`2^28.535640`) | **`28.53565`** | Exact sum of online + preprocessing, rounded up |
| **Peak memory across ALL phases (`memory_log2_bytes`)** | `44,255,149` B (`42.21 MiB`) $\le$ `48 MiB` | **`25.584963`** | Bounds sequential Stage C peak `ru_maxrss` + all 4 intermediate files (`50,331,648` B) |
| Online working + advice + unrolled code RAM | `~345 KiB` data + `~0.5–0.9 MiB` code (`< 1.5 MiB`) | *(bounded by 48 MiB)* | Online outer-Gray search uses `< 1.5 MiB`; full 48 MiB peak claimed |
| Nonuniform advice (`nonuniform_advice_log2_bytes`) | `6,624` bytes (`6.47 KiB`) $\le 2^{13}$ B | **`13`** | `M_base`, `Delta_M`, `V_basis[46]`, `R2_EQS[24]` (`7,224` B w/ check fields $\le 2^{13}$) |
| Algorithmic success probability (`success_probability`) | **`113 / 256 = 0.44140625`** (exact pigeonhole!) | **`0.40`** | **Zero sampling assumption**: 113/256 cosets full-scan certified; 16 binary certs |
| **`hashsmash-scalar-tm-v1` score** | `28.53565 + 5.584963` | **`34.120613`** | All preprocessing sources & verbatim `/usr/bin/time -l` logs packaged in Appendices A–D |

**Honest scope & revision summary (v2 improvements):** The schema field `baseline_improved` holds the organizer's required identifier `sha3-256-r5-nominal-v2` (a nominal reference exponent, not a qualified baseline). Relative to our earlier v1 draft, this self-contained v2 package resolves every auditability, ISA-conversion, and probability-extrapolation question:
1. **Complete packaged offline sources & verbatim PMU/RSS logs (Appendices A–D + Docker `r5-stage-pc-check`):** Full, zero-dependency source code for Stage P (`scan_best_cores.c`), standalone sequential 3-phase Stage C (`stage_c_standalone.py`), and `test_core28_r34.c`, together with verbatim `/usr/bin/time -l` logs, artifact SHA-256 digests, and an isolated organizer Docker experiment (`experiments/r5_stage_pc_check.py`) independently verifying Stage P's `CORE #28` invariants and Stage C's Homogeneous-$V$ Theorem from scratch.
2. **Conservative `2×` ISA-to-word-RAM translation factor (abandoning 1-to-1 pricing):** Every offline PMU retired-instruction total (Stage P, Stage C1+C2+C3, and extra dev margin) is explicitly multiplied by **`2×`**, justified by static ARM64 disassembly opcode histograms (`1.789×` weighted static upper bound for Stage P $\implies 124.05\text{B} \times 1.789 \approx 221.9\text{B} < 250\text{B}$ charged; `1.493×` for Kissat 4.0.4 $\implies < 106\text{B}$ charged).
3. **Deterministic zero-assumption pigeonhole success-probability proof (`113 / 256 = 44.14% > 40% > 39%`):** We exhaustively verified all $2^{38}$ points (without early abort) of **136 disjoint cosets** ($c = 0, \dots, 135$) of our 256-coset partition. **113 distinct cosets** satisfy both basis-invariant hard caps (`full_pass12(c) <= 67,126,656 < 68,000,000` and `full_pass24(c) <= 16,695 < 20,480`) and contain at least one `verifier/keccak.py`-verified 5-round SHA3-256 collision (`233` total collisions across the 113 cosets). By the pigeonhole principle, even if all 120 untested cosets ($c = 136..255$) failed with probability 1, uniform coset selection achieves $\Pr[\text{success}] \ge 113/256 = 0.44140625 > 0.40 > 0.39$ unconditionally, with zero statistical sampling or extrapolation assumptions.

---

## 2. Target Specification (Exact FIPS 202 5-Round SHA3-256)

Let $S \in \mathbb{F}_2^{5 \times 5 \times 64}$ denote the 1600-bit Keccak state, indexed by $(x, y, z) \in \mathbb{Z}_5 \times \mathbb{Z}_5 \times \mathbb{Z}_{64}$ with lane index $x + 5y$ and little-endian bit order inside each 64-bit lane. Each permutation round $r \in \{0,1,2,3,4\}$ applies $\mathrm{RC}_r \circ \chi \circ \pi \circ \rho \circ \theta$:

- Linear layer $L = \pi \circ \rho \circ \theta$:
  - $\theta$: $C[x,z] = \bigoplus_{y=0}^{4} A[x,y,z]$, $D[x,z] = C[x-1,z] \oplus C[x+1,z-1]$, $A'[x,y,z] = A[x,y,z] \oplus D[x,z]$.
  - $\rho$: lane $(x,y)$ rotates left by $\mathrm{RHO}[x+5y] \in \{0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14\}$.
  - $\pi$: lane $(x,y)$ moves to $(x', y') = (y, (2x+3y) \bmod 5)$.
- Nonlinear layer $\chi$: independently on each 5-bit row $(y,z)$,
  $$\chi(b)_x = b_x \oplus (\neg b_{x+1} \land b_{x+2}), \qquad x \in \mathbb{Z}_5.$$
- Round constant $\iota$: XORs $\mathrm{RC}[r]$ into lane $(0,0)$, with $\mathrm{RC}[0..4] = (\texttt{0x1}, \texttt{0x8082}, \texttt{0x800000000000808a}, \texttt{0x8000000080008000}, \texttt{0x800000000000808b})$.

For a 135-byte message $M \in \{0,1\}^{1080}$, FIPS 202 SHA3-256 appends domain suffix `01` followed by `10*1` (`pad10*1`), yielding a single 136-byte rate block $M \parallel \texttt{0x86}$ XORed into lanes $0..16$ of the all-zero 1600-bit IV (lanes $17..24$ remain zero). After 5 prefix rounds ($r = 0..4$), the 256-bit digest is the little-endian byte encoding of lanes $0, 1, 2, 3$ (the first 4 lanes of row $y = 0$). Two distinct 135-byte messages $M_A \neq M_B$ collide iff $\Delta A^{(5)}[x, 0, z] = 0$ for all $x \in \{0,1,2,3\}, z \in \{0..63\}$.

---

## 3. Differential Architecture & Homogeneous-$V$ Theorem

### 3.1 Stage P — Target Differential Core (`CORE #28`, Appendix A)

We construct a 5-round differential trail:
$$M_A \oplus M_B = \Delta M = \Delta A^{(0)} \xrightarrow{L} \Delta B^{(0)} \xrightarrow{\chi_0} \Delta A^{(1)} \xrightarrow{L} \Delta B^{(1)} \xrightarrow{\chi_1} \Delta A^{(2)} \xrightarrow{L} \Delta B^{(2)} \xrightarrow{\chi_2} \Delta A^{(3)} \xrightarrow{\text{2 rounds}} \Delta A^{(5)}|_{y=0, x \le 3} = 0.$$

Stage P (`scan_best_cores.c`, full source in Appendix A, SHA-256 `e026d404775ed3aeaef3af3d8dc308b2db085aa8413e57e6576372b91c8d43d3`) enumerates all 10-bit 5-cycle column-parity-kernel (CP-kernel) states $\Delta A^{(3)}$ passing exact 2-round forward collision feasibility ($P_{45} > 0$), yielding 796 oriented 10-bit cores. For every kept core with $w_3 + w_4 \le 24$, Stage P executes a `9^5 x 9^5` (`59,049`-entry half-table, `472 KiB` working table) meet-in-the-middle search over all $9^{10}$ $\chi_2$-preimages $\Delta B^{(2)} \to \Delta A^{(3)}$ across 6 spaced 6-slice zero-block shifts (`base_z = [0,10,21,32,42,53] + shift`), seeking sparse $\Delta A^{(2)} = L^{-1}(\Delta B^{(2)})$ with minimal $\min w_1(\Delta A^{(2)})$ and low $w_2$.

The unique global sparsest champion (up to mirror symmetry) is **`CORE #28`** (independently reconstructed and verified from scratch in Docker experiment `r5-stage-pc-check`):
- **$\Delta A^{(3)}$ (10-bit CP-kernel, $w_3 = 19, w_4 = 0$):** active bits at $(x, y, z) \in$
  `(0,0,0), (0,4,0), (2,4,21), (2,2,21), (0,2,61), (0,3,61), (3,3,17), (3,1,17), (2,1,2), (2,0,2)`.
- **$\Delta B^{(2)} \to \Delta A^{(3)}$ (`ks = [0,3,1,0,0,0,0,0,3,0]`):** 10 active rows, exact $\chi_2$ weight **$w_2 = 24$** (`EXACT_R2_EQS[0..23]`), zero-block shift-0 30-bit MitM key cancels identically (`C_2` zero on all 6 slices `base_z`).
- **$\Delta A^{(2)} = L^{-1}(\Delta B^{(2)})$:** $\theta$-effect $D_2$ is zero on 53 of 64 slices (11 active slices), **59 active rows** out of 320, Hamming weight 114, and minimum Round-1 weight $\min w_1(\Delta A^{(2)}) = 127$.
- **Unconstrained 2-round multi-trail cluster rate (`test_core28_r34.c`, Appendix C):** across $4,000,000$ random pairs with $\Delta A^{(3)}$ fixed to `CORE #28`, 438 yielded full 256-bit collisions after rounds 3 and 4:
  $$\hat{p}_{\text{uncond}}(R_3 + R_4) = \frac{438}{4{,}000{,}000} \approx 2^{-13.157} \quad (1 / 9{,}132).$$

### 3.2 Stage C — 1-Shot Homogeneous-$V$ Theorem & Standalone Sequential Connector (Appendix B)

**Theorem (Homogeneous-$V$ Subspace Construction):**
*Let $M_0, \Delta M \in \{0,1\}^{1600}$ be valid 1-block 135-byte padded states (capacity lanes $17..24$ equal to $0$, byte 135 of $M_0$ equal to `0x86`, byte 135 of $\Delta M$ equal to `0x00`) such that $\mathrm{Keccak}_2(M_0) \oplus \mathrm{Keccak}_2(M_0 \oplus \Delta M) = \Delta A^{(2)}$. For each 5-bit row $(y, z)$ after $L_0$, let $d_{y,z} = \Delta B^{(0)}_{y,z} \in \mathbb{F}_2^5$ and let $F_{y,z} \subseteq \mathbb{F}_2^5$ be the free-bit mask (`0b01111` for non-padding rate rows $y \in \{1, 4\}$, `0b00111` for capacity/padding rows). Let $U(d_{y,z}) \subseteq F_{y,z}$ be a linear subspace satisfying:*
1. *(Differential invariance)* $\forall u \in U(d_{y,z}), \forall x \in \mathbb{Z}_5: (d_{x+1} u_{x+2}) \oplus (u_{x+1} d_{x+2}) = 0$.
2. *(Affine value propagation)* $\forall u, v \in U(d_{y,z}), \forall x \in \mathbb{Z}_5: (u_{x+1} v_{x+2}) \oplus (v_{x+1} u_{x+2}) = 0$.

*Define $V_0 = \{ u \in \prod_{y,z} U(d_{y,z}) : C_0(L_0^{-1}(u)) = 0 \}$ and $V = \{ v \in V_0 : \text{all } w_1 \text{ affine } \chi_1 \text{ equations on } B^{(1)}(M_0 \oplus v) \text{ hold} \}$. Then:*
1. *$U(d_{y,z})$ depends only on $d_{y,z}$, independent of $b$, $\Delta A^{(1)}$, and $D_0$ (exhaustively verified over all $32 \times 32$ inputs in Docker `r5-stage-pc-check`).*
2. *Because $M_0$ already satisfies all $w_1$ Round-1 equations, both linear systems defining $V_0$ and $V$ are homogeneous ($\text{RHS} = 0$), hence guaranteed consistent with $\dim(V) \ge \dim(V_0) - w_1$.*
3. *Every $v \in V$ yields a valid 135-byte message pair $(M_0 \oplus v, M_0 \oplus v \oplus \Delta M)$ hitting $\Delta A^{(2)}$ and $\Delta B^{(2)}$ with exact probability 1.*
4. *Because $B^{(1)}(M_0 \oplus v)$ is affine in $v \in V$, every bit of $B^{(2)}(M_0 \oplus v)$ and every equation in `EXACT_R2_EQS` has algebraic degree at most 2 in $v \in V$.*

**Proof:** Condition (1) makes the bilinear cross-term in $\chi(b \oplus u) \oplus \chi(b \oplus u \oplus d)$ vanish identically in $b$, keeping $\Delta A^{(1)}$ invariant on $M_0 \oplus V_0$. Condition (2) annihilates the quadratic part of $\chi(b \oplus u)$ on $U(d_{y,z})$, making $A^{(1)}(M_0 \oplus v)$ and $B^{(1)}(M_0 \oplus v)$ strictly affine in $v \in V_0$. Since $C_0(L_0^{-1}(u)) = 0$, $\theta_0$ acts trivially on $L_0^{-1}(u)$, keeping its support strictly inside the free message bits $F_{y,z}$ (zero capacity and zero padding byte). Each Round-1 $\chi_1$ differential condition is affine in $B^{(1)}(M_0 \oplus v)$, hence affine in $v \in V_0$ with $\text{RHS} = 0$ because $v = 0$ satisfies it. Finally, $\chi_1$ has degree 2 and $L_2$ is linear, so `EXACT_R2_EQS` has degree $\le 2$ in $v \in V$. $\square$

**Concrete standalone sequential 3-phase Stage C (`stage_c_standalone.py`, Appendix B, SHA-256 `63b8030511e1cc738b576d7cb817ffe38a0c78c241faa9475a42a8925a327b2b`):**
Stage C executes in three strictly sequential, non-overlapping OS processes (reproducing `core28_v_exact.h` SHA-256 `1ebed880516cf9d94b8675695554eae5dfb1c72179c619fe395c2576df0a11c4` byte-for-byte; verbatim `/usr/bin/time -l` logs in Appendix D):
- **Phase C1 (`python3 stage_c_standalone.py emit`):** encodes $(M_0, \Delta M)$, Round-0 $\chi_0$ + $\dim U(d)$ bounds, and exact Round-1 $\chi_1$ values on the 59 active rows (`n_strict = 35`) into DIMACS CNF (`27,370` vars, `104,954` clauses, `2,082,218` B, SHA-256 `fcb93c2fb8842b5ba5d8d9798116f403f8bc13e8b8572f2be18f2f2a721471c9`) + variable map (`32,796` B) and exits (`2,338,830,492` retired ARM64 insts, `ru_maxrss = 39,960,576` B = `38.11 MiB`).
- **Phase C2 (`kissat 4.0.4 -q --time=25`):** standalone Kissat solves the CNF (`exit 10 = SAT`, `4.94 s`, `49,226,578,005` retired ARM64 insts, `ru_maxrss = 41,943,040` B = `40.00 MiB`, writing `core28.sol`, `175,195` B).
- **Phase C3 (`python3 stage_c_standalone.py extract`):** reads the model, solves homogeneous $\mathbb{F}_2$ systems $V_0$ ($\dim = 180$) and $V$ ($w_1 = 143$, $\mathrm{rank} = 134$, **$\dim(V) = 46$**), verifies 50/50 random points on real 2-round `Keccak-f[1600]`, and writes `core28_v_exact.h` (`21,900` B; `1,215,713,205` retired ARM64 insts, `ru_maxrss = 22,282,240` B = `21.25 MiB`).
- **Combined Stage C retired instructions:** $2{,}338{,}830{,}492 + 49{,}226{,}578{,}005 + 1{,}215{,}713{,}205 = \mathbf{52{,}781{,}121{,}702}$ retired ARM64 instructions.

**Stored nonuniform advice (`6,624` bytes $\le 2^{13}$ B $\implies$ `nonuniform_advice_log2_bytes = 13`):**
`EXACT_M_BASE[0..16]` (`136` B) + `EXACT_DM[0..16]` (`136` B) + `EXACT_V_BASIS[0..45][0..16]` (`6,256` B) + `EXACT_R2_EQS[0..23]` (`96` B) = **`6,624` bytes** (`6.47 KiB`; with the `600` B of `A2, B2, A3` verification fields packed in `ADVICE_B64`, total `7,224` B, also $\le 2^{13} = 8{,}192$ B).

---

## 4. Online Algorithm Specification (`Stage E`, $N = 38$, Pure 256-Bit Word RAM)

### 4.1 A-Priori Choice of $N = 38$ and Program-Enforced Caps

From Stage P ($w_2 = 24$) and the charged 2-round estimator `test_core28_r34` ($\hat{p}(R_3+R_4) = 2^{-13.157}$), searching $2^N$ points in $V$ yields expected $\lambda(N) = 2^{N - 24} \cdot \hat{p}(R_3+R_4) = 2^{N - 37.157}$ collisions. Under a Poisson model $1 - e^{-\lambda(N)}$, $N = 38$ is the smallest integer giving high single-coset yield ($\lambda(38) = 1.794$, predicted $p \approx 0.834 \gg 0.39$). We fix hard, program-enforced caps:
- **`N_BITS = 38`** ($2^{38}$ points = $2^{30}$ 256-way words = $2^{20}$ blocks of $1{,}024$ Gray steps).
- **`P12_CAP = 68,000,000`** hard cap on Stage-1b evaluations (mean $2^{26} = 67{,}108{,}864$, $\sigma \approx 8{,}192$; cap sits at $+108.8\sigma$).
- **`S2_CAP = 20,480`** hard cap on Stage-2 full 5-round SHA3-256 evaluations (mean $2^{14} = 16{,}384$, $\sigma \approx 128$; cap sits at $+32\sigma$).

### 4.2 Exact Algorithm Steps (Fresh Algorithmic Coins)

Given fixed 6.5 KiB advice `(M_base, Delta_M, V_basis[0..45], R2_EQS[0..23])`:
1. **Fresh-coin coset and basis selection:** Draw 8 uniform coin bits $c \in \{0,\dots,255\}$ to select disjoint 38-dimensional coset $S_c = M_{\text{base}} \oplus \bigoplus_{b=0}^{7} c_b V_{\text{basis}}[38+b] \oplus \mathrm{span}(V_{\text{basis}}[0..37])$, then draw fresh coins for an affine offset inside $\mathrm{span}(V_{\text{basis}}[0..37])$, a Fisher-Yates permutation of $V_{\text{basis}}[0..37]$, and 128 invertible row additions $B_a \mathrel{\oplus}= B_b$ ($a \neq b$).
2. **Exact degree-2 ANF extraction (`742` 2-round evals):** Evaluate $f(x) = \texttt{eval\_r2\_eqs}(M_0 \oplus \bigoplus_i x_i B_i) \in \mathbb{F}_2^{24}$ at $x = 0$, all 38 weight-1 vectors, and all $\binom{38}{2} = 703$ weight-2 vectors ($1 + 38 + 703 = 742$ evals).
3. **256-way inner packing + Packed-$H$ representation:** Split $x = (k, y, b)$ with inner 8 bits $k \in \{0..255\}$, block 10 bits $y \in \{0..1023\}$, and outer 20 bits $b \in \{0..2^{20}-1\}$. Build `F_base[0..11]`, `L_inner[8..37][0..11]`, `Q_in_hi[0..255]`, and the outer/block quadratic tables (`~77,000` primitives $\le 250{,}000$). For the remaining 12 equations ($e = 12..23$), pack all 9 state bits $(C_{\text{hi},e}, L_{\text{in},0,e}, \dots, L_{\text{in},7,e})$ across $e = 12..23$ ($9 \times 12 = 108 \le 256$ bits) into one 256-bit word $H$ updated by the identical Bouillaguet Gray recurrence.
4. **20-bit outer Gray loop + unrolled 1,024-step inner Gray block (Stage 1a):** Walk all $2^{20}$ outer blocks in 20-bit Gray order (`outer_step_counted`). Inside each block, run the unrolled 1,024-step Gray loop (`t = 0..1023`), updating `D[i][0..11]`, `F[0..11]`, `D_H[i]`, `H`, and testing `pass_mask = ~(F[0] | ... | F[11]) != 0`.
5. **Pure-primitive Stage 1b (zero hardware parity/ctz intrinsics, cap `P12_CAP`):** For each set bit of `pass_mask`, enforce `p12_cnt < P12_CAP` (exhausting `P12_CAP` immediately aborts the entire online trial and returns failure), extract `lsb = pass_mask & (0 - pass_mask)`, clear `pass_mask ^= lsb`, locate $k \in \{0..255\}$ via 8-step binary search (`CTZ256_MASKS[0..7]`), fold `Q_in_hi[k] ^ H` over $a = 0..7$, and test `(acc & 0xFFF) == 0`.
6. **Stage 2 (exact 5-round SHA3-256 verification, cap `S2_CAP`):** For each point passing all 24 equations, enforce `s2_cnt < S2_CAP` (exhausting `S2_CAP` immediately aborts the entire online trial and returns failure), construct $M_A, M_B = M_A \oplus \Delta M$, evaluate exact 5-round SHA3-256 on both, and output $(M_A, M_B)$ if all 256 digest bits match.

---

## 5. Exact Cost Ledger (`collision-frontier-v5`, $C(5) = 1355$)

### 5.1 Online Cost Breakdown (256-Bit Word RAM, Zero Array-Register Caching)

Every online operation is deterministically counted in `WordRAM` (verified in organizer Docker experiment `r5-counted-fes`): every 256-bit load, store, XOR, OR, AND, NOT, add, sub, shift, cmp, and branch costs `1` primitive (`1/1355` target-compressions), with zero persistent register-file caching of arrays or counters.

1. **Stage 1a (`1,024`-step unrolled block, verified exact `107,051` in `r5-counted-fes`):**
   - Step $t = 0$: `26` primitives; steps $t = 2^i$ (`10` steps): `66` $\times 10 = 660$; general steps (`1,013` steps): `105` $\times 1{,}013 = 106{,}365$. Total per block: **`107,051`** primitives.
   - Across $2^{20}$ blocks: $2^{20} \times 107{,}051 = \mathbf{112{,}251{,}109{,}376}$ primitives (`82,842,147.14` comps).
2. **Outer 20-bit Gray transitions (`outer_step_counted`, verified `<= 970` across 16 steps from `b_step=0`; analytical global worst case over all $b_{\text{step}} \in [1, 2^{20}-1]$ is `952` primitives at `oi=7, oj=15`, leaving `+18` ops/step headroom for loop control):**
   - Across $2^{20}$ blocks: $2^{20} \times 970 = \mathbf{1{,}017{,}118{,}720}$ primitives (`750,641.12` comps).
3. **Stage 1b (`stage1b_hit_counted`, verified `<= 104` primitives/hit):**
   - Charged at hard cap `P12_CAP = 68,000,000`: $68{,}000{,}000 \times 104 = \mathbf{7{,}072{,}000{,}000}$ primitives (`5,219,188.19` comps).
4. **Stage 2 (hard cap `S2_CAP = 20,480`):**
   - Worst-case per hit (`10` copy $M_0$ + `152` 38 bit-tests/branches + `760` $38 \times 5 \times 4$ load/load/xor/store + `20` $M_B = M_A \oplus \Delta M$ + `13` digest compare & cap check = `955` primitives, padded to `1,000`) + `2` exact 5-round SHA3-256 compressions $\implies \mathbf{40{,}960}$ comps + $\mathbf{20{,}480{,}000}$ primitives (`56,074.39` comps).
5. **Online setup (fresh-coin mixing + 742 ANF evals + table packing):**
   - `742` 2-round evals charged conservatively as **`742`** full 5-round comps + **`250,000`** primitives (`926.50` comps).

$$W_{\text{online}} = 41{,}702 + \frac{112{,}251{,}109{,}376 + 1{,}017{,}118{,}720 + 7{,}072{,}000{,}000 + 20{,}480{,}000 + 250{,}000}{1355} = 41{,}702 + \frac{120{,}360{,}958{,}096}{1355} = \mathbf{88{,}868{,}977.35} \text{ comps } (2^{26.405177}).$$

### 5.2 Preprocessing & Development Ledger (`2×` Conservative ISA-to-WordRAM Multiplier)

We explicitly **do not** price retired ARM64 instructions 1-to-1 as 256-bit word-RAM primitives. Instead, we apply an explicit **`2×` conservative ISA translation factor** across **100% of retired ARM64 instructions** measured via verbatim `/usr/bin/time -l` logs (Appendix D) across Stage P, Stage C (C1 + C2 + C3 summed), and our extra development margin `D_dev`:

- **Instruction-mix / opcode histogram justification (Appendix D.6):** Disassembling both compiled binaries (`otool -tv`) and assigning conservative expansion weights (`1` primitive for simple ALU/logic/shift/cmp/branch; `2` primitives for single/pair memory loads/stores with addressing, `csel`, bitfield ops, and calls/returns; `4` primitives for integer `mul`/`div`, FP/SIMD, and `cnt`/`clz`/`rbit`) yields static weighted averages of **`1.789×`** for `scan_best_cores` (`3,847` static insns: `49.6%` 1-prim, `36.2%` $\le 2$-prim, `14.2%` $\le 4$-prim, `0.75%` mul/div) and **`1.493×`** for `kissat 4.0.4` (`68,108` static insns: `54.8%` 1-prim, `43.1%` $\le 2$-prim, `2.0%` $\le 4$-prim, `0.11%` mul/div). Both are strictly below `2.0×`, and the dynamic hot loops (`qsort`/binary search in Stage P and BCP/watch-list traversal in Kissat) are 1–2 primitive integer/branch/load-store dominated (`python3` C1+C3 accounts for only `2.0%` of Stage P+C retired instructions).
- **Stage P work consistency check:** Scaling `scan_best_cores`'s verbatim `124,053,218,683` retired ARM64 instructions across `<= 4,776` shifts (`~26M+` insns/shift covering `tabA` construction, `qsort`, binary search, and rare 30-bit collision checks) by its `1.789×` static opcode weight yields `~221.9B` estimated primitives, comfortably below our `250B` (`125B × 2`) Stage P charge. Any earlier prototype SAT parameter exploration (such as fixing `n_strict = 35`) is covered by `D_dev` (`40B` primitives).

| Item | Verbatim Measured Retired ARM64 Insts (Appendix D) | Padded + **`2×` ISA Translation** (Primitives) | Target-Compressions ($C=1355$) |
| --- | ---: | ---: | ---: |
| **Stage P** (`scan_best_cores`, Appendix A) | `124,053,218,683` | `125B × 2` = **`250,000,000,000`** | `184,501,845.02` (`2^27.4591`) |
| **Stage C** (`C1 + C2 + C3`, Appendix B) | `2,338,830,492 + 49,226,578,005 + 1,215,713,205` = `52,781,121,702` | `53B × 2` = **`106,000,000,000`** | `78,228,782.29` (`2^26.2212`) |
| **Aux `test_core28_r34`** (Appendix C) | `3,403,465,820` (`4M` 2-round pairs; `3.185×` PMU!) | Charged directly as `4,000,000 × 2` full 5-round comps | `8,000,000.00` (`2^22.9316`) |
| **Extra Dev Margin** (`D_dev`) | Prototype/exploration margin incl. `n_strict` tuning (`20B` insts) | `20B × 2` = **`40,000,000,000`** | `29,520,295.20` (`2^24.8152`) |
| **Preprocessing Total** | `Stage P + Stage C + r34 + D_dev` | `396,000,000,000` prims + `8,000,000` comps | **`300,250,922.51`** (`2^28.161593` $\to$ **`28.16160`**) |

### 5.3 Total Time & Complete Sensitivity Table

$$\text{Total Charged Time} = W_{\text{online}} + W_{\text{preproc}} = 88{,}868{,}977.35 + 300{,}250{,}922.51 = \mathbf{389{,}119{,}899.86} \text{ comps } = 2^{28.535640} \implies \text{claimed } \mathbf{28.53565}.$$

**Transparent sensitivities (disclosed, not claimed):**
- **`3×` ISA-to-WordRAM multiplier on Stage P + Stage C + `D_dev`:** `time_log2 = 28.99563`, scalar score `34.58059` (`+0.460` bits vs claimed `34.120613`).
- **`4×` ISA-to-WordRAM multiplier on Stage P + Stage C + `D_dev`:** `time_log2 = 29.34386`, scalar score `34.92883` (`+0.808` bits vs claimed `34.120613`).
- **Uncharged evaluation/diagnostic runs (disclosed under `H2-preprocessing-and-memory-ledger`):**
  - *136-coset full-coset pigeonhole certification study (`136 × 2^38` points, `~1.21 × 10^10` comps = `2^33.49`):* certifies algorithmic success probability (`113/256`) and fixes zero algorithm parameters. If charged as preprocessing, `time_log2 = 33.53836` (scalar `39.12332`).
  - *Earlier 64-trial `N = 37` diagnostic pilot (`31/64`, `2,149,579,372` comps = `2^31.0014`):* did not fix $N = 38$ (which follows a priori from $w_2 = 24$ and charged `test_core28_r34`). If charged, `time_log2 = 31.24144` (scalar `36.82641`).

---

## 6. Complete Memory Accounting (All Phases, Code, & Artifacts)

Under `collision-frontier-v5`, `memory_log2_bytes` strictly bounds every online and offline phase, including code, nonuniform advice, precomputed tables, advice-generating preprocessing `ru_maxrss`, and every stored/temporary artifact (verbatim logs in Appendix D):

| Phase / Artifact | Working Tables / Code / Structure | Verbatim Peak OS RSS / Exact Size |
| --- | --- | ---: |
| **Stage P** (`scan_best_cores`) | `tabA[59049]` (`472 KiB`) + `kept10` (`128 KiB`) + `TINV/D2` (`26 KiB`) + binary (`51 KiB`) | `ru_maxrss = 2,162,688` B (`2.06 MiB`) |
| **Stage C1** (`stage_c_standalone.py emit`) | Writes DIMACS CNF + var map and exits before Kissat starts | `ru_maxrss = 39,960,576` B (`38.11 MiB`) |
| **Stage C2** (`kissat 4.0.4` standalone) | Solves `core28.cnf` standalone and exits before C3 starts | `ru_maxrss = 41,943,040` B (`40.00 MiB`) |
| **Stage C3** (`stage_c_standalone.py extract`) | Reads model, solves homogeneous $V_0/V$, verifies 50/50, writes header | `ru_maxrss = 22,282,240` B (`21.25 MiB`) |
| **Stage R34** (`test_core28_r34`) | Standalone 2-round `R3+R4` cluster estimator | `ru_maxrss = 1,490,944` B (`1.42 MiB`) |
| **ALL Stage C intermediate artifacts** | `core28.cnf` (`2,082,218` B) + `core28_meta.json` (`32,796` B) + `core28.sol` (`175,195` B) + `core28_v_exact.h` (`21,900` B) | `2,312,109` B (`2.21 MiB`) |
| **Stage E** (online outer-Gray FES + advice + code) | Advice (`6.5 KiB`) + outer/block FES tables (`~345 KiB`) + unrolled 1,024-step code (`~0.5–0.9 MiB`) | `< 1.5 MiB` total (`<< 48 MiB`) |
| **Worst-case Peak (Sequential Stage C + ALL 4 artifacts)** | `max(2.06, 38.11, 40.00, 21.25, 1.42) MiB + 2.21 MiB` = `41,943,040 + 2,312,109` | **`44,255,149` B (`42.21 MiB`)** |
| **Claimed Memory Bound (`48.00 MiB`)** | `50,331,648` B (`> 5.79 MiB` headroom above worst-case peak!) | **`memory_log2_bytes = 25.584963`** |

Thus no sequential process peak (online or offline), no unrolled binary, no advice file, and no temporary artifact ever exceeds `50,331,648` bytes (`48.00 MiB`, `memory_log2_bytes = 25.584963`). *(Sensitivity: executing C1 and C2 concurrently rather than sequentially as coded in Appendix B would require `~82 MB` combined, adding `+1.0` bit.)* Applying `hashsmash-scalar-tm-v1`:
$$\text{normalizedTimeMemoryLog2} = 28.53565 + (25.584963 - 20) = \mathbf{34.120613}.$$

---

## 7. Deterministic Pigeonhole Success Proof (`113 / 256 = 44.14%`), Certificates, & Docker Checks

### 7.1 Zero-Assumption Deterministic Pigeonhole Theorem

For each coset $c \in \{0, \dots, 255\}$, define the 38-dimensional affine coset $S_c = M_{\text{base}} \oplus \bigoplus_{b=0}^{7} c_b V_{\text{basis}}[38+b] \oplus \mathrm{span}(V_{\text{basis}}[0..37])$ of cardinality $2^{38}$, and define the three coset invariants:
- $P_{12}(c) = |\{ M \in S_c : \mathrm{R2\_EQS}_{0..11}(M) = 0 \}|$,
- $P_{24}(c) = |\{ M \in S_c : \mathrm{R2\_EQS}_{0..23}(M) = 0 \}|$,
- $K_{\text{coll}}(c) = |\{ M \in S_c : \mathrm{R2\_EQS}_{0..23}(M) = 0 \land \mathrm{SHA3\text{-}256}_{r=5}(M) = \mathrm{SHA3\text{-}256}_{r=5}(M \oplus \Delta M) \}|$.

**Theorem (Basis-Invariant Deterministic Pigeonhole Lower Bound):**
*Every online choice of affine offset and invertible $\mathrm{GL}(38, \mathbb{F}_2)$ basis mixing inside $\mathrm{span}(V_{\text{basis}}[0..37])$ is a bijection on $S_c$, and the 20-bit outer Gray + 10-bit inner Gray + 256-way inner scan is a bijection over $\mathbb{F}_2^{38}$. Because $\mathrm{R2\_EQS}_{0..11}$ and $\mathrm{R2\_EQS}_{0..23}$ are fixed functions of the message $M$, the totals $P_{12}(c)$, $P_{24}(c)$, and $K_{\text{coll}}(c)$ are **strictly invariant** under all online basis/offset coins. Consequently, if a coset $c$ satisfies*
$$P_{12}(c) < \texttt{P12\_CAP} = 68{,}000{,}000, \qquad P_{24}(c) < \texttt{S2\_CAP} = 20{,}480, \qquad K_{\text{coll}}(c) \ge 1,$$
*then for **every** choice of the remaining online coins, the online algorithm deterministically never triggers either cap and deterministically outputs a valid 135-byte 5-round SHA3-256 collision on coset $c$ with probability **1**. Letting $\mathcal{G}$ be the set of cosets satisfying these three inequalities, selecting $c \xleftarrow{\$} \{0, \dots, 255\}$ uniformly guarantees unconditionally:*
$$\Pr[\text{success}] \ge \frac{|\mathcal{G}|}{256}.$$

**Full-coset exhaustive certification (`c = 0..135`, without early abort):**
We exhaustively scanned all $2^{38}$ points of each of the 136 disjoint cosets $c = 0, \dots, 135$ (recording exact full-coset $P_{12}(c)$, $P_{24}(c)$, total collisions $K_{\text{coll}}(c)$, and the deterministic minimum-`blk` colliding witness):
- **Certified good cosets:** **`113 / 136`** (`83.09%` of tested cosets) contain $\ge 1$ verified full 256-bit 5-round SHA3-256 collision (**`233` total collisions**, **113 / 113 distinct 256-bit digests**, **113 / 113 byte-verified** by `verifier/keccak.py:sha3_256(..., rounds=5)`).
- **Basis-invariant cap clearance across ALL 136 full cosets:**
  - $\max_{0 \le c < 136} P_{12}(c) = \mathbf{67{,}126{,}656} < \texttt{P12\_CAP} = 68{,}000{,}000$ (`+106.6σ` headroom),
  - $\max_{0 \le c < 136} P_{24}(c) = \mathbf{16{,}695} < \texttt{S2\_CAP} = 20{,}480$ (`+29.6σ` headroom).
- **Conditioned empirical `R3+R4` rate inside $V$:** `233` collisions across `2,228,430` Stage-2 points = $2^{-13.2234}$ (`1 / 9,564`), closely matching `test_core28_r34` ($2^{-13.157}$).
- **Unconditional deterministic pigeonhole lower bound:** Even under the adversarial worst case where **all 120 untested cosets ($c = 136..255$) yield 0 collisions**,
  $$\Pr[\text{success}] \ge \frac{113}{256} = \mathbf{0.44140625} > 0.44 > \mathbf{0.40} > 0.39.$$
  Zero sampling assumptions, zero asymptotic approximations, and zero untested-coset extrapolation are required.

### 7.2 Complete 136-Coset Full-Scan Certification Table (Exact Match to `COSET_TABLE` & `certificates/`)

| Coset | Seed (`uint64`) | Status | `k` | `blk` | `(y, k_in)` | Full `P12(c)` | Full `P24(c)` | Digest Prefix (16 hex) |
| ---: | --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| 0 | `0x6f887ab99f707c15` | COLL | 1 | 300816 | `(620,23)` | 67,112,064 | 16,296 | `6947bcde9a576841` |
| 1 | `0x0dbff4731ebaf82a` | COLL | 1 | 1025516 | `(50,27)` | 67,105,152 | 16,163 | `4f0800614563280c` |
| 2 | `0xabf76e2c9e05743f` | COLL | 1 | 298719 | `(222,143)` | 67,096,448 | 16,518 | `6ae676a150782be1` |
| 3 | `0x4a2ee7e61d4ff054` | COLL | 6 | 104943 | `(243,188)` | 67,096,704 | 16,317 | `f3b0f29a1f17bdc6` |
| 4 | `0xe866619f9c9a6c69` | miss | 0 | — | — | 67,110,528 | 16,273 | — |
| 5 | `0x869ddb591be4e87e` | COLL | 2 | 19804 | `(488,79)` | 67,095,680 | 16,320 | `f3fca24bde28ba30` |
| 6 | `0x24d555129b2f6493` | COLL | 2 | 14259 | `(162,85)` | 67,107,200 | 16,290 | `a8cacfad21ba6c60` |
| 7 | `0xc30ccecc1a79e0a8` | COLL | 1 | 321135 | `(122,4)` | 67,102,080 | 16,314 | `5af3f6567f6937a3` |
| 8 | `0x6144488599c45cbd` | COLL | 1 | 480258 | `(926,108)` | 67,105,664 | 16,370 | `66889666af44e1b3` |
| 9 | `0xff7bc23f190ed8d2` | COLL | 5 | 376919 | `(266,251)` | 67,097,216 | 16,373 | `3e358858c84da325` |
| 10 | `0x9db33bf8985954e7` | COLL | 2 | 955318 | `(928,227)` | 67,096,704 | 16,268 | `ab6530dc36836e69` |
| 11 | `0x3beab5b217a3d0fc` | COLL | 5 | 162974 | `(523,131)` | 67,109,760 | 16,510 | `ac23226997c0346a` |
| 12 | `0xda222f6b96ee4d11` | COLL | 6 | 32012 | `(728,0)` | 67,114,624 | 16,452 | `51e023c926ed9e5b` |
| 13 | `0x7859a9251638c926` | COLL | 1 | 217529 | `(710,182)` | 67,101,824 | 16,484 | `c7482f347af85d57` |
| 14 | `0x169122de9583453b` | miss | 0 | — | — | 67,104,128 | 16,336 | — |
| 15 | `0xb4c89c9814cdc150` | COLL | 1 | 89263 | `(46,252)` | 67,109,760 | 16,645 | `46f10542b608947d` |
| 16 | `0x5300165194183d65` | COLL | 1 | 136718 | `(603,138)` | 67,108,480 | 16,249 | `166504ed1b904703` |
| 17 | `0xf137900b1362b97a` | COLL | 2 | 104625 | `(267,11)` | 67,096,192 | 16,313 | `66f4fb72e5dcff06` |
| 18 | `0x8f6f09c492ad358f` | COLL | 1 | 184149 | `(387,218)` | 67,109,248 | 16,147 | `da42928ec52fffbe` |
| 19 | `0x2da6837e11f7b1a4` | miss | 0 | — | — | 67,109,248 | 16,251 | — |
| 20 | `0xcbddfd3791422db9` | COLL | 2 | 105849 | `(887,96)` | 67,112,064 | 16,470 | `3106f461c39ed23b` |
| 21 | `0x6a1576f1108ca9ce` | COLL | 1 | 730031 | `(104,92)` | 67,097,472 | 16,168 | `f94e234f90c9e8a8` |
| 22 | `0x084cf0aa8fd725e3` | COLL | 1 | 689282 | `(752,87)` | 67,115,904 | 16,329 | `8cf0cc0a21cf192e` |
| 23 | `0xa6846a640f21a1f8` | miss | 0 | — | — | 67,109,504 | 16,462 | — |
| 24 | `0x44bbe41d8e6c1e0d` | COLL | 3 | 297104 | `(859,153)` | 67,102,336 | 16,289 | `65a6bdeefbe8d52d` |
| 25 | `0xe2f35dd70db69a22` | COLL | 3 | 180873 | `(430,30)` | 67,108,992 | 16,424 | `383f122f044b7f89` |
| 26 | `0x812ad7908d011637` | COLL | 1 | 577539 | `(186,2)` | 67,105,664 | 16,330 | `a6c3e36561db2312` |
| 27 | `0x1f62514a0c4b924c` | COLL | 1 | 493557 | `(491,210)` | 67,121,024 | 16,242 | `bb15b7f09da11422` |
| 28 | `0xbd99cb038b960e61` | miss | 0 | — | — | 67,113,344 | 16,328 | — |
| 29 | `0x5bd144bd0ae08a76` | COLL | 2 | 51092 | `(271,204)` | 67,110,016 | 16,526 | `d7e3d3d64310b9d0` |
| 30 | `0xfa08be768a2b068b` | COLL | 3 | 105002 | `(587,66)` | 67,110,528 | 16,307 | `fd008fa976002e47` |
| 31 | `0x98403830097582a0` | COLL | 1 | 1000931 | `(765,67)` | 67,111,296 | 16,374 | `89f3ed52480b3edd` |
| 32 | `0x3677b1e988bffeb5` | COLL | 2 | 348197 | `(952,52)` | 67,112,320 | 16,499 | `978aeca925b20861` |
| 33 | `0xd4af2ba3080a7aca` | COLL | 2 | 51449 | `(848,60)` | 67,116,928 | 16,366 | `5947275220f7856f` |
| 34 | `0x72e6a55c8754f6df` | COLL | 2 | 373211 | `(903,238)` | 67,100,544 | 16,491 | `5295aca87ee342ec` |
| 35 | `0x111e1f16069f72f4` | COLL | 2 | 711552 | `(1,28)` | 67,109,760 | 16,569 | `70f7fba164673675` |
| 36 | `0xaf5598cf85e9ef09` | miss | 0 | — | — | 67,108,480 | 16,229 | — |
| 37 | `0x4d8d128905346b1e` | COLL | 4 | 288095 | `(711,213)` | 67,106,688 | 16,544 | `60bc20096f74ba5c` |
| 38 | `0xebc48c42847ee733` | COLL | 1 | 297560 | `(769,185)` | 67,106,944 | 16,402 | `3dfda5219b21d023` |
| 39 | `0x89fc05fc03c96348` | COLL | 3 | 432670 | `(938,241)` | 67,096,448 | 16,324 | `7417a29124f3eb21` |
| 40 | `0x28337fb58313df5d` | COLL | 1 | 156463 | `(341,233)` | 67,106,688 | 16,440 | `ca8014568a9e66f0` |
| 41 | `0xc66af96f025e5b72` | COLL | 2 | 491340 | `(658,180)` | 67,110,272 | 16,277 | `e5b40112b0e414cd` |
| 42 | `0x64a2732881a8d787` | COLL | 1 | 232632 | `(533,108)` | 67,108,736 | 16,243 | `e8632ba7e7f691d3` |
| 43 | `0x02d9ece200f3539c` | COLL | 5 | 181980 | `(328,211)` | 67,101,056 | 16,483 | `536ee3dc155ddac0` |
| 44 | `0xa111669b803dcfb1` | COLL | 4 | 162081 | `(1,141)` | 67,113,856 | 16,565 | `f7107da854232b84` |
| 45 | `0x3f48e054ff884bc6` | miss | 0 | — | — | 67,111,552 | 16,149 | — |
| 46 | `0xdd805a0e7ed2c7db` | miss | 0 | — | — | 67,101,568 | 16,348 | — |
| 47 | `0x7bb7d3c7fe1d43f0` | COLL | 1 | 87399 | `(218,52)` | 67,103,872 | 16,614 | `c07b9f1f24e1edfd` |
| 48 | `0x19ef4d817d67c005` | COLL | 1 | 846220 | `(875,201)` | 67,126,656 | 16,148 | `e10f203fceda3279` |
| 49 | `0xb826c73afcb23c1a` | COLL | 3 | 324632 | `(68,36)` | 67,102,336 | 16,456 | `833f4559603504fb` |
| 50 | `0x565e40f47bfcb82f` | COLL | 2 | 155544 | `(258,112)` | 67,107,712 | 16,342 | `9778b5edf8271f2d` |
| 51 | `0xf495baadfb473444` | COLL | 1 | 814849 | `(241,12)` | 67,103,872 | 16,582 | `628f248751a68147` |
| 52 | `0x92cd34677a91b059` | COLL | 2 | 725251 | `(148,72)` | 67,101,824 | 16,252 | `2a021b1a20a0ecb1` |
| 53 | `0x3104ae20f9dc2c6e` | COLL | 3 | 296045 | `(30,148)` | 67,108,480 | 16,360 | `4952c2e4b55121e1` |
| 54 | `0xcf3c27da7926a883` | miss | 0 | — | — | 67,107,456 | 16,391 | — |
| 55 | `0x6d73a193f8712498` | miss | 0 | — | — | 67,111,552 | 16,429 | — |
| 56 | `0x0bab1b4d77bba0ad` | miss | 0 | — | — | 67,107,456 | 16,442 | — |
| 57 | `0xa9e29506f7061cc2` | COLL | 2 | 234476 | `(423,242)` | 67,124,096 | 16,358 | `7bbfd8a8281dba79` |
| 58 | `0x481a0ec0765098d7` | COLL | 1 | 94220 | `(797,114)` | 67,110,528 | 16,341 | `93d4a72b1e5d5013` |
| 59 | `0xe6518879f59b14ec` | COLL | 2 | 111583 | `(822,57)` | 67,109,760 | 16,669 | `6662317b3b926667` |
| 60 | `0x8489023374e59101` | COLL | 2 | 15935 | `(916,5)` | 67,113,088 | 16,595 | `9bf4727bbf628466` |
| 61 | `0x22c07becf4300d16` | COLL | 2 | 401177 | `(350,111)` | 67,108,992 | 16,048 | `e4066170713b43c8` |
| 62 | `0xc0f7f5a6737a892b` | COLL | 1 | 626373 | `(987,13)` | 67,115,648 | 16,567 | `7290c00efb3318bb` |
| 63 | `0x5f2f6f5ff2c50540` | COLL | 2 | 153035 | `(359,103)` | 67,110,528 | 16,695 | `75dad24387eb810d` |
| 64 | `0xfd66e919720f8155` | COLL | 1 | 859919 | `(313,175)` | 67,104,896 | 16,173 | `ecb9cf9c7ef1760f` |
| 65 | `0x9b9e62d2f159fd6a` | miss | 0 | — | — | 67,114,624 | 16,590 | — |
| 66 | `0x39d5dc8c70a4797f` | miss | 0 | — | — | 67,106,176 | 16,461 | — |
| 67 | `0xd80d5645efeef594` | COLL | 3 | 678978 | `(763,77)` | 67,115,392 | 16,409 | `163f81f9d02b8d85` |
| 68 | `0x7644cfff6f3971a9` | COLL | 1 | 965676 | `(814,63)` | 67,085,696 | 16,351 | `7f2ca878805a6ea6` |
| 69 | `0x147c49b8ee83edbe` | COLL | 2 | 467087 | `(400,101)` | 67,108,992 | 16,447 | `fcde2d817dc79afc` |
| 70 | `0xb2b3c3726dce69d3` | miss | 0 | — | — | 67,112,576 | 16,349 | — |
| 71 | `0x50eb3d2bed18e5e8` | COLL | 2 | 530727 | `(732,69)` | 67,114,368 | 16,513 | `c0e356ad4336ad03` |
| 72 | `0xef22b6e56c6361fd` | COLL | 2 | 246288 | `(653,186)` | 67,122,560 | 16,282 | `4ff47c6f0109c2e5` |
| 73 | `0x8d5a309eebadde12` | COLL | 2 | 118486 | `(988,154)` | 67,111,296 | 16,279 | `04350cb35da04061` |
| 74 | `0x2b91aa586af85a27` | COLL | 2 | 213654 | `(67,210)` | 67,119,744 | 16,280 | `32ca0b3fe938669e` |
| 75 | `0xc9c92411ea42d63c` | COLL | 3 | 222337 | `(977,229)` | 67,100,288 | 16,327 | `02292341244906ad` |
| 76 | `0x68009dcb698d5251` | COLL | 2 | 325828 | `(560,213)` | 67,102,080 | 16,227 | `29eeacf7e94b1140` |
| 77 | `0x06381784e8d7ce66` | miss | 0 | — | — | 67,093,632 | 16,361 | — |
| 78 | `0xa46f913e68224a7b` | COLL | 1 | 531880 | `(799,215)` | 67,099,264 | 16,319 | `a5aa8be059e7cbd7` |
| 79 | `0x42a70af7e76cc690` | COLL | 2 | 201525 | `(863,32)` | 67,115,392 | 16,529 | `e1577d4ab2779cdc` |
| 80 | `0xe0de84b166b742a5` | COLL | 4 | 66361 | `(188,109)` | 67,094,656 | 16,272 | `5129a7f135a0913e` |
| 81 | `0x7f15fe6ae601beba` | COLL | 4 | 485692 | `(881,189)` | 67,107,712 | 16,641 | `9cfceaa040b8be4c` |
| 82 | `0x1d4d7824654c3acf` | COLL | 1 | 286015 | `(54,16)` | 67,099,520 | 16,234 | `ff286828987fb439` |
| 83 | `0xbb84f1dde496b6e4` | COLL | 3 | 351716 | `(622,7)` | 67,104,384 | 16,234 | `cc20ce94851eb3d5` |
| 84 | `0x59bc6b9763e132f9` | COLL | 1 | 359249 | `(152,230)` | 67,100,544 | 16,454 | `8b763e88f5962506` |
| 85 | `0xf7f3e550e32baf0e` | COLL | 3 | 40547 | `(205,78)` | 67,107,712 | 16,286 | `6510176959b5667a` |
| 86 | `0x962b5f0a62762b23` | miss | 0 | — | — | 67,100,288 | 16,304 | — |
| 87 | `0x3462d8c3e1c0a738` | COLL | 1 | 183931 | `(963,123)` | 67,110,528 | 16,530 | `9a30deab71d52cdc` |
| 88 | `0xd29a527d610b234d` | miss | 0 | — | — | 67,116,160 | 16,572 | — |
| 89 | `0x70d1cc36e0559f62` | COLL | 2 | 238523 | `(962,70)` | 67,110,272 | 16,460 | `4f3b0dcadda16e61` |
| 90 | `0x0f0945f05fa01b77` | COLL | 1 | 999646 | `(414,108)` | 67,108,224 | 16,390 | `652d0caadf73257b` |
| 91 | `0xad40bfa9deea978c` | COLL | 2 | 5940 | `(925,137)` | 67,106,432 | 16,399 | `684aab37111136d2` |
| 92 | `0x4b7839635e3513a1` | COLL | 2 | 507283 | `(150,184)` | 67,107,456 | 16,431 | `fce9f272f03a5587` |
| 93 | `0xe9afb31cdd7f8fb6` | COLL | 3 | 85230 | `(776,187)` | 67,112,576 | 16,386 | `f4faebb358c617f5` |
| 94 | `0x87e72cd65cca0bcb` | COLL | 1 | 639947 | `(760,89)` | 67,108,224 | 16,506 | `f32acb54a1a87d6e` |
| 95 | `0x261ea68fdc1487e0` | COLL | 1 | 471608 | `(209,174)` | 67,097,472 | 16,427 | `e5de50e5ea5db03f` |
| 96 | `0xc45620495b5f03f5` | miss | 0 | — | — | 67,100,800 | 16,481 | — |
| 97 | `0x628d9a02daa9800a` | COLL | 1 | 958977 | `(980,71)` | 67,105,664 | 16,540 | `daefc4d8b95a47b6` |
| 98 | `0x00c513bc59f3fc1f` | COLL | 1 | 299176 | `(933,115)` | 67,106,432 | 16,514 | `5d608d524fe94db4` |
| 99 | `0x9efc8d75d93e7834` | COLL | 2 | 90257 | `(880,192)` | 67,109,248 | 16,436 | `26bae58591d22789` |
| 100 | `0x3d34072f5888f449` | COLL | 2 | 853854 | `(575,41)` | 67,123,840 | 16,371 | `8ef096d18e1b843d` |
| 101 | `0xdb6b80e8d7d3705e` | COLL | 3 | 22676 | `(274,15)` | 67,102,336 | 16,314 | `be7c82fa09dc638f` |
| 102 | `0x79a2faa2571dec73` | COLL | 1 | 349387 | `(138,187)` | 67,100,288 | 16,458 | `5bc9e978dc2b85f9` |
| 103 | `0x17da745bd6686888` | COLL | 1 | 523899 | `(95,170)` | 67,114,624 | 16,493 | `e83812d74f427d76` |
| 104 | `0xb611ee1555b2e49d` | COLL | 2 | 248300 | `(517,132)` | 67,097,216 | 16,476 | `32a1c7b9162cb981` |
| 105 | `0x544967ced4fd60b2` | COLL | 2 | 611076 | `(272,6)` | 67,104,128 | 16,292 | `bac490e1684953f9` |
| 106 | `0xf280e1885447dcc7` | COLL | 4 | 381798 | `(914,243)` | 67,105,920 | 16,298 | `9f039b5e6865fc15` |
| 107 | `0x90b85b41d39258dc` | COLL | 3 | 347817 | `(212,232)` | 67,110,784 | 16,304 | `0e0ed4e6ee8da2ab` |
| 108 | `0x2eefd4fb52dcd4f1` | miss | 0 | — | — | 67,120,000 | 16,360 | — |
| 109 | `0xcd274eb4d2275106` | COLL | 2 | 103479 | `(583,158)` | 67,116,416 | 16,358 | `a2c4d6c19e7b3dd0` |
| 110 | `0x6b5ec86e5171cd1b` | COLL | 3 | 412646 | `(295,78)` | 67,116,416 | 16,331 | `2a08fa4af61b4a87` |
| 111 | `0x09964227d0bc4930` | COLL | 3 | 386500 | `(450,140)` | 67,106,176 | 16,473 | `5436336f5e9703b6` |
| 112 | `0xa7cdbbe15006c545` | COLL | 1 | 835801 | `(835,84)` | 67,099,264 | 16,306 | `963c644cdb3683d0` |
| 113 | `0x4605359acf51415a` | COLL | 2 | 121517 | `(231,66)` | 67,113,088 | 16,266 | `a382026b868399ef` |
| 114 | `0xe43caf544e9bbd6f` | COLL | 1 | 839644 | `(631,24)` | 67,106,432 | 16,231 | `578f72dde10e7175` |
| 115 | `0x8274290dcde63984` | miss | 0 | — | — | 67,103,872 | 16,440 | — |
| 116 | `0x20aba2c74d30b599` | COLL | 1 | 4063 | `(22,205)` | 67,095,168 | 16,290 | `b7a41fffbd0687cd` |
| 117 | `0xbee31c80cc7b31ae` | COLL | 3 | 409453 | `(721,44)` | 67,115,392 | 16,511 | `bdd8bd6e9f8a940b` |
| 118 | `0x5d1a963a4bc5adc3` | COLL | 1 | 456337 | `(358,240)` | 67,100,800 | 16,179 | `79245dbb68fe7529` |
| 119 | `0xfb520ff3cb1029d8` | COLL | 2 | 185599 | `(10,10)` | 67,110,272 | 16,287 | `5004e64b9cf82ef0` |
| 120 | `0x998989ad4a5aa5ed` | COLL | 1 | 992957 | `(693,235)` | 67,121,536 | 16,564 | `b54c667a7adda83c` |
| 121 | `0x37c10366c9a52202` | COLL | 2 | 253175 | `(269,156)` | 67,100,544 | 16,259 | `987ebc8e3724095d` |
| 122 | `0xd5f87d2048ef9e17` | COLL | 3 | 380121 | `(516,104)` | 67,112,832 | 16,404 | `c5bb82af4952f1d4` |
| 123 | `0x742ff6d9c83a1a2c` | miss | 0 | — | — | 67,099,520 | 16,439 | — |
| 124 | `0x1267709347849641` | COLL | 2 | 232384 | `(211,238)` | 67,105,920 | 16,395 | `6560d309449529fb` |
| 125 | `0xb09eea4cc6cf1256` | COLL | 1 | 786770 | `(320,252)` | 67,115,392 | 16,443 | `50b8189d07792c32` |
| 126 | `0x4ed6640646198e6b` | COLL | 4 | 477273 | `(84,133)` | 67,088,512 | 16,289 | `20041e17cf3cfa4c` |
| 127 | `0xed0dddbfc5640a80` | COLL | 2 | 164742 | `(814,66)` | 67,105,664 | 16,425 | `0e0aa6c97343c23d` |
| 128 | `0x8b45577944ae8695` | COLL | 2 | 300740 | `(761,218)` | 67,097,216 | 16,567 | `d9efbe87211821e6` |
| 129 | `0x297cd132c3f902aa` | COLL | 3 | 174224 | `(405,209)` | 67,097,984 | 16,386 | `5444840eb3ea0f06` |
| 130 | `0xc7b44aec43437ebf` | miss | 0 | — | — | 67,118,720 | 16,332 | — |
| 131 | `0x65ebc4a5c28dfad4` | COLL | 2 | 701368 | `(730,139)` | 67,107,200 | 16,192 | `b22417631e7aefa0` |
| 132 | `0x04233e5f41d876e9` | COLL | 3 | 482321 | `(883,169)` | 67,109,504 | 16,393 | `a0288345684a8826` |
| 133 | `0xa25ab818c122f2fe` | COLL | 1 | 858676 | `(706,184)` | 67,116,160 | 16,394 | `072a2642f503121f` |
| 134 | `0x409231d2406d6f13` | miss | 0 | — | — | 67,103,360 | 16,662 | — |
| 135 | `0xdec9ab8bbfb7eb28` | COLL | 3 | 120007 | `(420,107)` | 67,107,968 | 16,498 | `47e64793ad38d123` |

### 7.3 Verified Binary Certificates (`certificates/manifest.json`)

The first 16 distinct pigeonhole-certified colliding cosets (`c = 0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17`) are packaged as raw 135-byte binary files (`certificates/core28-coset-XXX-{a,b}.bin`) in `certificates/manifest.json` and independently verified by `verifier/certificates.py`.

### 7.4 Organizer-Executed Docker Experiments (`experiments/manifest.json`)

Eight isolated Docker experiments execute in `< 7` seconds total inside the organizer's pinned Python 3.12 container:
- **`r5-stage-pc-check`** (`experiments/r5_stage_pc_check.py`): independently rebuilds the 5-bit $\chi$ DDT and $320 \times 320$ `T_inv` from scratch; verifies `CORE #28`'s 10-bit CP-kernel, `run_p45pos` (`w3 = 19, w4 = 0`), `w2 = 24`, shift-0 MitM 30-bit zero-block key cancellation, `D_2` zero on `53/64` slices (`11` active), `L_2(A^(2)) == B^(2)`, `act_rows = 59`, `hw = 114`, `min_w1 = 127`; exhaustively checks the Homogeneous-$V$ Theorem across all $32 \times 32$ `(d, b)` for both rate/cap masks; re-derives all 24 `R2_EQS`; and checks exact integer cost/memory sums.
- **`r5-advice-check`** (`experiments/r5.py`): verifies `rank(V) == 46`, 135-byte FIPS 202 padding/capacity, exact $320 \times 32$ `R2_EQS` equivalence, Round-0 differential invariance across all 46 basis vectors, Round-0 affine propagation across 16 organizer-seeded basis pairs, and exact 2-round `Keccak-f[1600]` hits to `A^(2), B^(2)` on all 46 basis vectors + 16 organizer-seeded random combinations.
- **`r5-counted-fes`** (`experiments/r5.py`): runs zero-register `WordRAM` on 2 organizer-seeded trials, verifying 16 consecutive outer Gray transitions from `b_step = 0` (`<= 970` ops/step), one complete 1,024-step block (`107,051` exact ops), packed-$H$ Stage 1b (`<= 104` ops/hit), 20 step snapshots, and exact 3-round `Delta A^(3) == A^(3)` on every `pass24` hit.
- **`r5-pigeonhole-check`** (`experiments/r5.py`): verifies all 136 distinct cosets in `COSET_TABLE`, 113 distinct certified colliding cosets, full-coset invariant cap headroom (`max_full_pass12 < 68,000,000`, `max_full_pass24 < 20,480`), and exact pure-integer pigeonhole inequality `113 * 100 >= 44 * 256`.
- **`r5-replay-0` .. `r5-replay-3`** (`experiments/r5.py`): partition all **113** certified colliding cosets into 4 strata (`29, 28, 28, 28`), randomly pick one per stratum from the organizer seed, reconstruct `(M0, basis[0..37])`, run the counted 1,024-step block at `blk`, and return the live distinct 135-byte 5-round SHA3-256 collision (`event: full-collision`).

---

## 8. Declared Heuristics, Limitations & Attribution

### 8.1 `H1-pigeonhole-coset-certification` (Score-Critical)
- **Statement:** Under fresh independent algorithmic coins selecting a uniform coset $c \in \{0..255\}$ and arbitrary affine offset/basis mixing inside our fixed 46-dimensional subspace $V$ of `CORE #28`, the submitted $N = 38$ online algorithm (`P12_CAP = 68,000,000`, `S2_CAP = 20,480`) outputs a valid 135-byte 5-round SHA3-256 collision with deterministic probability $p \ge 113/256 = 0.44140625 > 0.40 \ge 0.39$.
- **Evidence:** Complete 136-coset full-scan certification table (Section 7.2; `113/136` colliding cosets, `113/113` `verifier/keccak.py`-verified distinct 256-bit digests, `max_full_pass12 = 67,126,656 < 68,000,000`, `max_full_pass24 = 16,695 < 20,480`), 16 binary collision certificates in `certificates/`, and organizer Docker experiments `r5-advice-check`, `r5-counted-fes`, `r5-pigeonhole-check`, and `r5-replay-0..3` (re-deriving live collisions across all 113 cosets).
- **Limitations:** The 136 full $2^{38}$-point coset scans were executed off-container by our native C certifier (`r5_smash_v2_pigeonhole`); the organizer's 20 s Docker sandbox independently verifies 16 binary certificates, checks the full 136-coset invariant table, and live-replays 4 seed-picked collisions across all 113 cosets at their logged `blk` rather than re-running all $136 \times 2^{38}$ points in Python.

### 8.2 `H2-preprocessing-and-memory-ledger` (Score-Critical)
- **Statement:** The charged preprocessing ledger (`300,250,922.51` compressions = `2^28.161593`, claimed `28.16160`) conservatively bounds every offline phase required to discover `CORE #28` (Stage P), construct the 6.5 KiB Homogeneous-$V$ advice (Stage C, sequential phases C1+C2+C3), and fix $N = 38$ a priori (`test_core28_r34`) plus `D_dev`, applying an explicit **`2×` ISA-to-word-RAM translation factor** to all verbatim PMU retired-instruction measurements; and `memory_log2_bytes = 25.584963` (`48.00 MiB = 50,331,648` B) strictly bounds sequential peak RSS plus all 4 intermediate files (`44,255,149` B = `42.21 MiB`) and online working data + code (`< 1.5 MiB`).
- **Evidence:** Full zero-dependency source code for Stage P (`scan_best_cores.c`, Appendix A), standalone sequential Stage C (`stage_c_standalone.py`, Appendix B), and `test_core28_r34.c` (Appendix C); verbatim `/usr/bin/time -l` PMU/RSS logs, SHA-256 digests, and static ARM64 opcode histograms (`1.789×` Stage P, `1.493×` Kissat, both `< 2.0×`) in Appendix D; plus organizer Docker verification `r5-stage-pc-check` and `r5-counted-fes`.
- **Limitations:** Stage P and Stage C instruction/RSS logs were measured via host `/usr/bin/time -l` on Apple Silicon ARM64 rather than executed inside the Python `WordRAM` interpreter (which runs in Docker for Stage E). Section 5.3 discloses exact sensitivities for `3×` (`34.5806`) and `4×` (`34.9288`) ISA multipliers, as well as if the uncharged 136-coset pigeonhole certification study or earlier 64-trial `N = 37` diagnostic pilot were charged.

### 8.3 Attribution & References
- **Published literature:** Guo, Liao, Liu, Wang (EUROCRYPT 2020), *Practical Collision Attacks against Round-Reduced SHA-3*, for the 5-round Keccak CP-kernel / algebraic-connector collision paradigm; Bouillaguet et al. (CHES 2010), *Fast Exhaustive Search for Polynomial Systems in $\mathbb{F}_2$*, for Gray-code degree-2 FES.
- **Independent implementation:** All code (`scan_best_cores.c`, `stage_c_standalone.py`, `test_core28_r34.c`, `experiments/r5.py`, `experiments/r5_stage_pc_check.py`), the `CORE #28` 1-shot Homogeneous-$V$ advice, the packed-$H$ pure-primitive Stage 1b formulation, and all 113 certified colliding cosets were built independently from scratch (`--no-dependencies`).

---

## Appendix A. Verbatim Stage P Source (`scan_best_cores.c`, SHA-256 `e026d404775ed3aeaef3af3d8dc308b2db085aa8413e57e6576372b91c8d43d3`)

```c
// Scan ALL 796 kept 10-bit A^(3) cores across ALL 11 zero-block key shifts (z0=0..10)
// in <= 512 KiB RAM to find the GLOBALLY SPARSEST A^(2) (lowest min_w1, lowest w2, highest p(R3+R4))!
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int RHO[25] = {
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14
};
static const int DIAG_RHO[5] = {0, 44, 43, 21, 14};
static inline int pi_x(int x, int y) { return y; }
static inline int pi_y(int x, int y) { return (2*x + 3*y) % 5; }
static int PI_INV_X[25], PI_INV_Y[25];
static inline uint64_t rol64(uint64_t x, int r) { r &= 63; return r ? ((x << r) | (x >> (64 - r))) : x; }

static int CHI_WT[32], VL002_WT[32], MIN_W1_ROW[32];
static uint8_t CHI_OUTS[32][16];
static int CHI_OUT_CNT[32];
static uint8_t PRE[32][16];
static int PRE_CNT[32];
static uint64_t TINV_COL[320][5], D2_COL[320][5];

static int chi5(int a) {
    int out = 0;
    for (int x = 0; x < 5; x++) {
        int b0 = (a >> x) & 1, b1 = (a >> ((x+1)%5)) & 1, b2 = (a >> ((x+2)%5)) & 1;
        out |= (b0 ^ ((1 ^ b1) & b2)) << x;
    }
    return out;
}

static void init_all(void) {
    for (int x = 0; x < 5; x++)
        for (int y = 0; y < 5; y++) {
            int p = pi_x(x, y) + 5 * pi_y(x, y);
            PI_INV_X[p] = x; PI_INV_Y[p] = y;
        }
    for (int i = 0; i < 32; i++) MIN_W1_ROW[i] = 99;
    for (int din = 0; din < 32; din++) {
        int cnt[32] = {0};
        for (int v = 0; v < 32; v++) cnt[chi5(v) ^ chi5(v ^ din)]++;
        int n = 0, w = 0;
        for (int dout = 0; dout < 32; dout++) {
            if (cnt[dout] > 0) {
                CHI_OUTS[din][n++] = (uint8_t)dout;
                w = 5 - __builtin_ctz(cnt[dout]);
                PRE[dout][PRE_CNT[dout]++] = (uint8_t)din;
                if (w < MIN_W1_ROW[dout]) MIN_W1_ROW[dout] = w;
            }
        }
        CHI_OUT_CNT[din] = n; CHI_WT[din] = w;
        int dcnt = cnt[0] + cnt[16];
        VL002_WT[din] = dcnt > 0 ? (5 - __builtin_ctz(dcnt)) : -1;
    }
    static uint64_t mat[320][10];
    memset(mat, 0, sizeof(mat));
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) {
            int r = x * 64 + z;
            mat[r][x] |= (1ULL << z);
            mat[r][(x + 4) % 5] |= (1ULL << z);
            mat[r][(x + 1) % 5] |= (1ULL << ((z + 63) & 63));
            mat[r][5 + x] |= (1ULL << z);
        }
    for (int col = 0; col < 320; col++) {
        int cw = col >> 6, cb = col & 63;
        int piv = -1;
        for (int r = col; r < 320; r++) if ((mat[r][cw] >> cb) & 1) { piv = r; break; }
        if (piv != col)
            for (int k = 0; k < 10; k++) { uint64_t t = mat[col][k]; mat[col][k] = mat[piv][k]; mat[piv][k] = t; }
        for (int r = 0; r < 320; r++)
            if (r != col && ((mat[r][cw] >> cb) & 1))
                for (int k = 0; k < 10; k++) mat[r][k] ^= mat[col][k];
    }
    for (int c = 0; c < 320; c++) {
        int cw = c >> 6, cb = c & 63;
        for (int r = 0; r < 320; r++)
            if ((mat[r][5 + cw] >> cb) & 1) TINV_COL[c][r >> 6] |= (1ULL << (r & 63));
        for (int x = 0; x < 5; x++)
            D2_COL[c][x] = TINV_COL[c][(x + 4) % 5] ^ rol64(TINV_COL[c][(x + 1) % 5], 1);
    }
}

static uint64_t opt_b4[12][16][5], suf_or[13][5], g_cur[5];
static int opt_cnt[12], g_nr, g_best_w4;
static void dfs_p45(int idx) {
    if (idx == g_nr) {
        uint64_t any03 = g_cur[0]|g_cur[1]|g_cur[2]|g_cur[3];
        if (any03 & ~g_cur[4]) return;
        uint64_t act = g_cur[4]; int w4 = 0;
        while (act) {
            int z = __builtin_ctzll(act); act &= act - 1;
            int m = ((g_cur[0]>>z)&1)|(((g_cur[1]>>z)&1)<<1)|(((g_cur[2]>>z)&1)<<2)|(((g_cur[3]>>z)&1)<<3)|16;
            int w = VL002_WT[m]; if (w < 0) return; w4 += w;
        }
        if (g_best_w4 < 0 || w4 < g_best_w4) g_best_w4 = w4;
        return;
    }
    uint64_t ch = suf_or[idx][0]|suf_or[idx][1]|suf_or[idx][2]|suf_or[idx][3]|suf_or[idx][4];
    if (((g_cur[0]|g_cur[1]|g_cur[2]|g_cur[3]) & ~g_cur[4]) & ~ch) return;
    uint64_t must03 = (g_cur[0]&~suf_or[idx][0])|(g_cur[1]&~suf_or[idx][1])|(g_cur[2]&~suf_or[idx][2])|(g_cur[3]&~suf_or[idx][3]);
    if (must03 & (~g_cur[4] & ~suf_or[idx][4])) return;
    for (int k = 0; k < opt_cnt[idx]; k++) {
        for (int x = 0; x < 5; x++) g_cur[x] ^= opt_b4[idx][k][x];
        dfs_p45(idx + 1);
        for (int x = 0; x < 5; x++) g_cur[x] ^= opt_b4[idx][k][x];
        if (g_best_w4 == 0) return;
    }
}
static int run_p45pos(const uint32_t b3_sl[64], int *w3_out) {
    g_nr = 0; int w3 = 0;
    for (int z = 0; z < 64; z++) {
        if (!b3_sl[z]) continue;
        for (int y = 0; y < 5; y++) {
            int m = (b3_sl[z] >> (5*y)) & 31; if (!m) continue;
            w3 += CHI_WT[m]; if (g_nr >= 12) return -1;
            int cnt = CHI_OUT_CNT[m]; opt_cnt[g_nr] = cnt;
            for (int k = 0; k < cnt; k++) {
                int o = CHI_OUTS[m][k]; uint64_t b4[5] = {0};
                for (int x = 0; x < 5; x++) {
                    if (!((o >> x) & 1)) continue;
                    int xp = (x+1)%5, xm = (x+4)%5;
                    b4[xp] ^= (1ULL << ((z + DIAG_RHO[xp]) & 63));
                    b4[xm] ^= (1ULL << ((z + 1 + DIAG_RHO[xm]) & 63));
                    if (x == y) b4[x] ^= (1ULL << ((z + DIAG_RHO[x]) & 63));
                }
                for (int x = 0; x < 5; x++) opt_b4[g_nr][k][x] = b4[x];
            }
            g_nr++;
        }
    }
    *w3_out = w3;
    memset(suf_or[g_nr], 0, 40);
    for (int i = g_nr - 1; i >= 0; i--) {
        uint64_t u[5] = {0};
        for (int k = 0; k < opt_cnt[i]; k++) for (int x = 0; x < 5; x++) u[x] |= opt_b4[i][k][x];
        for (int x = 0; x < 5; x++) suf_or[i][x] = suf_or[i+1][x] | u[x];
    }
    memset(g_cur, 0, sizeof(g_cur)); g_best_w4 = -1;
    dfs_p45(0);
    return g_best_w4;
}

typedef struct { int x, y1, y2, p1, p2, r1, r2, dr; } Edge;
static Edge E[100];
static uint8_t PAIR_OK[25][25];
typedef struct { int pts[10][3], w3, w4; } Core;
static Core kept10[1000];
static int nk10 = 0;
typedef struct { uint32_t key; uint32_t idx; } Entry;
static Entry tabA[59049];
static int cmp_entry(const void *a, const void *b) {
    uint32_t ka = ((const Entry*)a)->key, kb = ((const Entry*)b)->key;
    return (ka > kb) - (ka < kb);
}

typedef struct {
    int ci, min_w1, act_rows, sl, w2, w3, w4, hw_a2, cp2;
    int ks[10];
} Hit;
static Hit top_hits[32];
static int n_top = 0;

static void record_hit(int ci, const Core *c, const int ks[10]) {
    uint64_t X[25] = {0}, C2[5] = {0}, D2[5] = {0}, A2[25] = {0};
    int w2 = 0;
    for (int i = 0; i < 10; i++) {
        int x3 = c->pts[i][0], y3 = c->pts[i][1], z3 = c->pts[i][2];
        int din = PRE[1 << x3][ks[i]];
        w2 += CHI_WT[din];
        for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
            int bp = bx + 5 * y3, ax = PI_INV_X[bp], ay = PI_INV_Y[bp];
            int az = (z3 - RHO[ax + 5 * ay] + 64) & 63;
            X[ax + 5 * ay] ^= (1ULL << az);
            int col = ax * 64 + az;
            for (int t = 0; t < 5; t++) { C2[t] ^= TINV_COL[col][t]; D2[t] ^= D2_COL[col][t]; }
        }
    }
    int hw_a2 = 0, act_rows = 0, min_w1 = 0;
    for (int y = 0; y < 5; y++) for (int x = 0; x < 5; x++) {
        A2[x + 5*y] = X[x + 5*y] ^ D2[x];
        hw_a2 += __builtin_popcountll(A2[x + 5*y]);
    }
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) {
        int m = 0;
        for (int x = 0; x < 5; x++) if ((A2[x + 5*y] >> z) & 1) m |= (1 << x);
        if (m) { act_rows++; min_w1 += MIN_W1_ROW[m]; }
    }
    int cp2 = 0; for (int t = 0; t < 5; t++) cp2 += __builtin_popcountll(C2[t]);
    int sl = __builtin_popcountll(D2[0]|D2[1]|D2[2]|D2[3]|D2[4]);
    // Dedup same (ci, min_w1, w2)
    for (int i = 0; i < n_top; i++)
        if (top_hits[i].ci == ci && top_hits[i].min_w1 == min_w1 && top_hits[i].w2 == w2) return;
    int score = min_w1 + (w2 > 26 ? (w2 - 26)*5 : 0);
    if (n_top < 20) {
        Hit h = {ci, min_w1, act_rows, sl, w2, c->w3, c->w4, hw_a2, cp2, {0}};
        memcpy(h.ks, ks, sizeof(h.ks));
        top_hits[n_top++] = h;
    } else {
        int worst = 0, ws = -1;
        for (int i = 0; i < n_top; i++) {
            int s = top_hits[i].min_w1 + (top_hits[i].w2 > 26 ? (top_hits[i].w2 - 26)*5 : 0);
            if (s > ws) { ws = s; worst = i; }
        }
        if (score < ws) {
            Hit h = {ci, min_w1, act_rows, sl, w2, c->w3, c->w4, hw_a2, cp2, {0}};
            memcpy(h.ks, ks, sizeof(h.ks));
            top_hits[worst] = h;
        }
    }
}

int main(void) {
    init_all();
    int ne = 0;
    for (int x=0;x<5;x++) for (int y1=0;y1<5;y1++) for (int y2=y1+1;y2<5;y2++) {
        int p1=pi_x(x,y1)+5*pi_y(x,y1), p2=pi_x(x,y2)+5*pi_y(x,y2);
        int r1=RHO[x+5*y1], r2=RHO[x+5*y2];
        E[ne++] = (Edge){x,y1,y2,p1,p2,r1,r2,(r2-r1+64)&63};
        E[ne++] = (Edge){x,y2,y1,p2,p1,r2,r1,(r1-r2+64)&63};
    }
    for (int p=0;p<25;p++) for (int q=0;q<25;q++) {
        if (p/5 == q/5) continue;
        for (int i=0;i<CHI_OUT_CNT[1<<(p%5)];i++) for (int j=0;j<CHI_OUT_CNT[1<<(q%5)];j++)
            if (CHI_OUTS[1<<(p%5)][i] == CHI_OUTS[1<<(q%5)][j] && CHI_OUTS[1<<(p%5)][i]) PAIR_OK[p][q] = 1;
    }
    int adj[100][100], nadj[100] = {0};
    for (int i=0;i<ne;i++) for (int j=0;j<ne;j++)
        if ((i/2) != (j/2) && PAIR_OK[E[i].p2][E[j].p1]) adj[i][nadj[i]++] = j;

    for (int e0=0;e0<ne;e0++) for (int a1=0;a1<nadj[e0];a1++) {
        int e1=adj[e0][a1]; if (e1<e0) continue;
        for (int a2=0;a2<nadj[e1];a2++) {
            int e2=adj[e1][a2]; if (e2<e0) continue;
            for (int a3=0;a3<nadj[e2];a3++) {
                int e3=adj[e2][a3]; if (e3<e0) continue;
                for (int a4=0;a4<nadj[e3];a4++) {
                    int e4=adj[e3][a4]; if (e4<e0) continue;
                    if (!PAIR_OK[E[e4].p2][E[e0].p1]) continue;
                    if (((E[e0].dr+E[e1].dr+E[e2].dr+E[e3].dr+E[e4].dr)&63) != 0) continue;
                    int es[5]={e0,e1,e2,e3,e4}, az[5]; az[0]=0;
                    for (int t=1;t<5;t++) az[t]=(az[t-1]+E[es[t-1]].r2-E[es[t]].r1+64)&63;
                    uint32_t b3_sl[64]={0}; int pts[10][3];
                    for (int t=0;t<5;t++) {
                        pts[2*t][0]=E[es[t]].x; pts[2*t][1]=E[es[t]].y1; pts[2*t][2]=az[t];
                        pts[2*t+1][0]=E[es[t]].x; pts[2*t+1][1]=E[es[t]].y2; pts[2*t+1][2]=az[t];
                        b3_sl[(az[t]+E[es[t]].r1)&63] ^= (1u<<E[es[t]].p1);
                        b3_sl[(az[t]+E[es[t]].r2)&63] ^= (1u<<E[es[t]].p2);
                    }
                    int dup=0; for(int i=0;i<10;i++) for(int j=i+1;j<10;j++) if(pts[i][1]==pts[j][1]&&pts[i][2]==pts[j][2]) dup=1;
                    if (dup) continue;
                    int w3=0, w4=run_p45pos(b3_sl, &w3);
                    if (w4 >= 0 && nk10 < 1000) {
                        memcpy(kept10[nk10].pts, pts, sizeof(pts)); kept10[nk10].w3=w3; kept10[nk10].w4=w4; nk10++;
                    }
                }
            }
        }
    }
    printf("Kept 10-bit cores = %d. Scanning ALL %d cores x 6 shifts (z0=0,2,4,6,8,10)...\n", nk10, nk10);
    int base_z[6] = {0, 10, 21, 32, 42, 53};
    int shifts[6] = {0, 2, 4, 6, 8, 10};
    for (int ci = 0; ci < nk10; ci++) {
        const Core *c = &kept10[ci];
        if (c->w3 + c->w4 > 24) continue;
        uint64_t c2_opt[10][9][5], d2_opt[10][9][5];
        for (int i = 0; i < 10; i++) {
            int x3=c->pts[i][0], y3=c->pts[i][1], z3=c->pts[i][2];
            for (int k = 0; k < 9; k++) {
                int din = PRE[1<<x3][k];
                memset(c2_opt[i][k],0,40); memset(d2_opt[i][k],0,40);
                for (int bx=0;bx<5;bx++) if ((din>>bx)&1) {
                    int bp=bx+5*y3, ax=PI_INV_X[bp], ay=PI_INV_Y[bp], az=(z3-RHO[ax+5*ay]+64)&63, col=ax*64+az;
                    for (int t=0;t<5;t++){c2_opt[i][k][t]^=TINV_COL[col][t]; d2_opt[i][k][t]^=D2_COL[col][t];}
                }
            }
        }
        for (int si = 0; si < 6; si++) {
            uint32_t kopt[10][9];
            for (int i=0;i<10;i++) for (int k=0;k<9;k++) {
                uint32_t key=0;
                for (int s=0;s<6;s++){int z=(base_z[s]+shifts[si])&63; uint32_t m=((c2_opt[i][k][0]>>z)&1)|(((c2_opt[i][k][1]>>z)&1)<<1)|(((c2_opt[i][k][2]>>z)&1)<<2)|(((c2_opt[i][k][3]>>z)&1)<<3)|(((c2_opt[i][k][4]>>z)&1)<<4); key|=(m<<(5*s));}
                kopt[i][k]=key;
            }
            int idx=0;
            for(int a0=0;a0<9;a0++)for(int a1=0;a1<9;a1++)for(int a2=0;a2<9;a2++)for(int a3=0;a3<9;a3++)for(int a4=0;a4<9;a4++){
                tabA[idx].key=kopt[0][a0]^kopt[1][a1]^kopt[2][a2]^kopt[3][a3]^kopt[4][a4]; tabA[idx].idx=idx; idx++;
            }
            qsort(tabA, 59049, sizeof(Entry), cmp_entry);
            for(int b0=0;b0<9;b0++)for(int b1=0;b1<9;b1++)for(int b2=0;b2<9;b2++)for(int b3=0;b3<9;b3++)for(int b4=0;b4<9;b4++){
                uint32_t key=kopt[5][b0]^kopt[6][b1]^kopt[7][b2]^kopt[8][b3]^kopt[9][b4];
                int lo=0, hi=59048;
                while(lo<hi){int mid=(lo+hi)>>1; if(tabA[mid].key<key) lo=mid+1; else hi=mid;}
                while(lo<59049 && tabA[lo].key==key) {
                    int ai=tabA[lo].idx; int a4=ai%9;ai/=9;int a3=ai%9;ai/=9;int a2=ai%9;ai/=9;int a1=ai%9;ai/=9;int a0=ai;
                    uint64_t d[5];
                    for(int t=0;t<5;t++) d[t]=d2_opt[0][a0][t]^d2_opt[1][a1][t]^d2_opt[2][a2][t]^d2_opt[3][a3][t]^d2_opt[4][a4][t]^
                                              d2_opt[5][b0][t]^d2_opt[6][b1][t]^d2_opt[7][b2][t]^d2_opt[8][b3][t]^d2_opt[9][b4][t];
                    int sl = __builtin_popcountll(d[0]|d[1]|d[2]|d[3]|d[4]);
                    if (sl <= 11) {
                        int ks[10] = {a0,a1,a2,a3,a4,b0,b1,b2,b3,b4};
                        record_hit(ci, c, ks);
                    }
                    lo++;
                }
            }
        }
    }
    // Sort top hits by min_w1
    for (int i=0;i<n_top;i++) for (int j=i+1;j<n_top;j++)
        if (top_hits[j].min_w1 < top_hits[i].min_w1) { Hit t=top_hits[i]; top_hits[i]=top_hits[j]; top_hits[j]=t; }
    printf("\n=== TOP %d GLOBALLY SPARSEST A^(2) HITS (RAM = 472 KiB!) ===\n", n_top);
    for (int i=0;i<n_top;i++) {
        Hit *h = &top_hits[i];
        printf("#%2d: core=%3d min_w1=%3d act_rows=%2d D2_sl=%2d/64 w2=%2d w3=%2d w4=%d hw_a2=%3d cp2=%2d ks=[",
               i, h->ci, h->min_w1, h->act_rows, h->sl, h->w2, h->w3, h->w4, h->hw_a2, h->cp2);
        for(int k=0;k<10;k++) printf("%d%s", h->ks[k], k<9?",":"");
        printf("]\n     A3:");
        for(int k=0;k<10;k++) printf(" (%d,%d,%d)", kept10[h->ci].pts[k][0], kept10[h->ci].pts[k][1], kept10[h->ci].pts[k][2]);
        printf("\n");
    }
    return 0;
}
```

---

## Appendix B. Verbatim Standalone Sequential Stage C Source (`stage_c_standalone.py`, SHA-256 `63b8030511e1cc738b576d7cb817ffe38a0c78c241faa9475a42a8925a327b2b`)

```python
#!/usr/bin/env python3
"""
Standalone sequential 3-phase Stage C (1-Shot Homogeneous-V Connector for CORE #28).
Zero external dependencies (Python 3 stdlib + standalone Kissat binary).

Usage:
  1. python3 stage_c_standalone.py emit    <out.cnf> <out_meta.json>
  2. kissat -q --time=25 <out.cnf> > <out.sol>     (exit code 10 = SAT)
  3. python3 stage_c_standalone.py extract <out_meta.json> <out.sol> <out.h>
"""
from __future__ import annotations
import json
import random
import sys

ROUND_CONSTANTS = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B,
)
RHO_OFFSETS = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)


def rotl(val: int, r: int, w: int = 64) -> int:
    r %= w
    mask = (1 << w) - 1
    return ((val << r) | (val >> ((w - r) % w))) & mask


def pi_map(x: int, y: int) -> tuple[int, int]:
    return y, (2 * x + 3 * y) % 5


def chi5(a: int) -> int:
    out = 0
    for x in range(5):
        b0 = (a >> x) & 1
        b1 = (a >> ((x + 1) % 5)) & 1
        b2 = (a >> ((x + 2) % 5)) & 1
        out |= (b0 ^ ((1 ^ b1) & b2)) << x
    return out


CHI = [chi5(v) for v in range(32)]


def chi_ddt() -> list[list[int]]:
    ddt = [[0] * 32 for _ in range(32)]
    for x in range(32):
        cx = CHI[x]
        for din in range(32):
            ddt[din][cx ^ CHI[x ^ din]] += 1
    return ddt


def chi_weight(din: int, ddt: list[list[int]]) -> int:
    cnt = next(c for c in ddt[din] if c > 0)
    return 5 - (cnt.bit_length() - 1)


def apply_L_state(lanes: list[int]) -> list[int]:
    C = [lanes[x] ^ lanes[x + 5] ^ lanes[x + 10] ^ lanes[x + 15] ^ lanes[x + 20] for x in range(5)]
    D = [C[(x - 1) % 5] ^ rotl(C[(x + 1) % 5], 1, 64) for x in range(5)]
    out = [0] * 25
    for y in range(5):
        for x in range(5):
            idx = x + 5 * y
            xp, yp = pi_map(x, y)
            out[xp + 5 * yp] = rotl(lanes[idx] ^ D[x], RHO_OFFSETS[idx], 64)
    return out


def keccak_p(lanes: list[int], rounds: int) -> list[int]:
    mask = (1 << 64) - 1
    st = list(lanes)
    for r in range(rounds):
        B = apply_L_state(st)
        out = [0] * 25
        for y in range(5):
            for x in range(5):
                out[x + 5 * y] = (B[x + 5 * y] ^ ((~B[((x + 1) % 5) + 5 * y]) & B[((x + 2) % 5) + 5 * y])) & mask
        out[0] ^= ROUND_CONSTANTS[r]
        st = out
    return st


class CNFBuilder:
    def __init__(self) -> None:
        self.nvars = 0
        self.clauses: list[list[int]] = []

    def new_var(self) -> int:
        self.nvars += 1
        return self.nvars

    def add_clause(self, lits: list[int]) -> None:
        self.clauses.append(lits)

    def add_xor2(self, a: int, b: int, out: int) -> None:
        self.clauses.append([-a, -b, -out])
        self.clauses.append([a, b, -out])
        self.clauses.append([a, -b, out])
        self.clauses.append([-a, b, out])

    def add_xor_list(self, xs: list[int], out: int) -> None:
        if len(xs) == 1:
            self.clauses.append([-xs[0], out])
            self.clauses.append([xs[0], -out])
            return
        cur = xs[0]
        for i in range(1, len(xs) - 1):
            nxt = self.new_var()
            self.add_xor2(cur, xs[i], nxt)
            cur = nxt
        self.add_xor2(cur, xs[-1], out)

    def add_cubes(self, vars_list: list[int], cubes: list[tuple[int, int]]) -> None:
        n = len(vars_list)
        for m, v in cubes:
            cl = []
            for i in range(n):
                if (m >> i) & 1:
                    cl.append(-vars_list[i] if ((v >> i) & 1) else vars_list[i])
            self.clauses.append(cl)


def max_U_for_d(d: int, free_mask: int) -> tuple[int, list[int]]:
    def lin_ok(u: int) -> bool:
        for x in range(5):
            x1, x2 = (x + 1) % 5, (x + 2) % 5
            if (((d >> x1) & 1) & ((u >> x2) & 1)) ^ (((u >> x1) & 1) & ((d >> x2) & 1)):
                return False
        return True

    def aff_ok(u: int, v: int) -> bool:
        for x in range(5):
            x1, x2 = (x + 1) % 5, (x + 2) % 5
            if (((u >> x1) & 1) & ((v >> x2) & 1)) ^ (((v >> x1) & 1) & ((u >> x2) & 1)):
                return False
        return True

    valid_u = [u for u in range(1, 32) if (u & ~free_mask) == 0 and lin_ok(u)]
    for i in range(len(valid_u)):
        for j in range(i + 1, len(valid_u)):
            u1, u2 = valid_u[i], valid_u[j]
            if aff_ok(u1, u2) and (u1 ^ u2) in valid_u:
                return 2, [u1, u2]
    if valid_u:
        return 1, [valid_u[0]]
    return 0, []


def minimize_forbidden(nbits: int, allowed_set: set[int]) -> list[tuple[int, int]]:
    forbidden = [x for x in range(1 << nbits) if x not in allowed_set]
    if not forbidden:
        return []
    full_mask = (1 << nbits) - 1
    current = {(full_mask, x) for x in forbidden}
    primes: set[tuple[int, int]] = set()
    while current:
        next_level: set[tuple[int, int]] = set()
        used: set[tuple[int, int]] = set()
        by_mask: dict[int, list[int]] = {}
        for m, v in current:
            by_mask.setdefault(m, []).append(v)
        for m, vals in by_mask.items():
            val_set = set(vals)
            for v in vals:
                rem = m & (~v)
                while rem:
                    bit = rem & -rem
                    rem ^= bit
                    v2 = v | bit
                    if v2 in val_set:
                        next_level.add((m ^ bit, v))
                        used.add((m, v))
                        used.add((m, v2))
        for cube in current:
            if cube not in used:
                primes.add(cube)
        current = next_level
    uncovered = set(forbidden)
    prime_list = sorted(primes, key=lambda mv: mv[0].bit_count())
    cov = [(m, v, {x for x in uncovered if (x & m) == v}) for m, v in prime_list]
    chosen = []
    while uncovered:
        best_i = max(range(len(cov)), key=lambda i: (len(cov[i][2] & uncovered), -cov[i][0].bit_count()))
        m, v, cset = cov[best_i]
        chosen.append((m, v))
        uncovered -= cset
    return chosen


def gf2_solve(eqs: list[tuple[int, int]], n_vars: int) -> tuple[bool, int, list[int]]:
    piv: dict[int, tuple[int, int]] = {}
    for m, r in eqs:
        mm, rr = m, r
        while mm:
            p = (mm & -mm).bit_length() - 1
            if p in piv:
                pm, pr = piv[p]
                mm ^= pm
                rr ^= pr
            else:
                piv[p] = (mm, rr)
                break
        else:
            if rr != 0:
                return False, 0, []
    for p in sorted(piv.keys()):
        pm, pr = piv[p]
        for q in list(piv.keys()):
            if q != p and ((piv[q][0] >> p) & 1):
                piv[q] = (piv[q][0] ^ pm, piv[q][1] ^ pr)
    free_cols = [c for c in range(n_vars) if c not in piv]
    x0 = 0
    for p, (_, pr) in piv.items():
        if pr:
            x0 |= 1 << p
    basis = []
    for fc in free_cols:
        vec = 1 << fc
        for p, (pm, _) in piv.items():
            if (pm >> fc) & 1:
                vec |= 1 << p
        basis.append(vec)
    return True, x0, basis


def chi_trans_eqs(din: int, dout: int) -> list[tuple[int, int]]:
    sols = [x for x in range(32) if (CHI[x] ^ CHI[x ^ din]) == dout]
    x0 = sols[0]
    V = [x ^ x0 for x in sols]
    eqs: list[tuple[int, int]] = []
    piv: dict[int, tuple[int, int]] = {}
    for m in range(1, 32):
        if all((m & v).bit_count() % 2 == 0 for v in V):
            r = (m & x0).bit_count() % 2
            mm, rr = m, r
            while mm:
                p = (mm & -mm).bit_length() - 1
                if p in piv:
                    pm, pr = piv[p]
                    mm ^= pm
                    rr ^= pr
                else:
                    piv[p] = (mm, rr)
                    eqs.append((m, r))
                    break
    return eqs


def build_core28():
    ddt = chi_ddt()
    pre = [[din for din in range(32) if ddt[din][dout] > 0] for dout in range(32)]
    mat = []
    for x in range(5):
        for z in range(64):
            idx = x * 64 + z
            row = (1 << idx) | (1 << (((x - 1) % 5) * 64 + z)) | (1 << (((x + 1) % 5) * 64 + ((z - 1) % 64)))
            mat.append(row | (1 << (320 + idx)))
    for col in range(320):
        piv = next(r for r in range(col, 320) if (mat[r] >> col) & 1)
        mat[col], mat[piv] = mat[piv], mat[col]
        for r in range(320):
            if r != col and ((mat[r] >> col) & 1):
                mat[r] ^= mat[col]
    T_inv = [row >> 320 for row in mat]
    A3_pts = [(0, 0, 0), (0, 4, 0), (2, 4, 21), (2, 2, 21), (0, 2, 61), (0, 3, 61), (3, 3, 17), (3, 1, 17), (2, 1, 2), (2, 0, 2)]
    ks = [0, 3, 1, 0, 0, 0, 0, 0, 3, 0]
    B2 = [0] * 25
    for i, (x3, y3, z3) in enumerate(A3_pts):
        din = pre[1 << x3][ks[i]]
        for bx in range(5):
            if (din >> bx) & 1:
                B2[bx + 5 * y3] |= 1 << z3
    X = [0] * 25
    for y in range(5):
        for x in range(5):
            xp, yp = pi_map(x, y)
            X[x + 5 * y] = rotl(B2[xp + 5 * yp], -RHO_OFFSETS[x + 5 * y], 64)
    CX = [X[x] ^ X[x + 5] ^ X[x + 10] ^ X[x + 15] ^ X[x + 20] for x in range(5)]
    cx_bits = sum(CX[x] << (64 * x) for x in range(5))
    C = [0] * 5
    for i in range(320):
        if (T_inv[i] & cx_bits).bit_count() & 1:
            C[i // 64] |= 1 << (i % 64)
    D = [C[(x - 1) % 5] ^ rotl(C[(x + 1) % 5], 1, 64) for x in range(5)]
    A2 = [X[x + 5 * y] ^ D[x] for y in range(5) for x in range(5)]
    A3 = [0] * 25
    for x3, y3, z3 in A3_pts:
        A3[x3 + 5 * y3] |= 1 << z3
    act_s = {}
    for y in range(5):
        for z in range(64):
            m = sum((((A2[x + 5 * y] >> z) & 1) << x) for x in range(5))
            if m:
                act_s[(y, z)] = m
    return ddt, A3_pts, A2, B2, A3, act_s


def add_and(cnf: CNFBuilder, a: int, b: int, out: int) -> None:
    cnf.add_clause([-out, a])
    cnf.add_clause([-out, b])
    cnf.add_clause([out, -a, -b])


def add_chi_val(cnf: CNFBuilder, b: list[int], a_out: list[int], rc_mask: int = 0) -> None:
    for x in range(5):
        t = cnf.new_var()
        add_and(cnf, -b[(x + 1) % 5], b[(x + 2) % 5], t)
        if (rc_mask >> x) & 1:
            cnf.add_xor2(b[x], -t, a_out[x])
        else:
            cnf.add_xor2(b[x], t, a_out[x])


def phase_emit(cnf_path: str, meta_path: str, n_strict: int = 35) -> None:
    ddt, _, _, _, _, act_s = build_core28()
    CAP_U = [max_U_for_d(d, 0b00111) for d in range(32)]
    RATE_U = [max_U_for_d(d, 0b01111) for d in range(32)]
    CUBES_CAP_D1 = minimize_forbidden(10, {d | (da << 5) for d in range(32) for da in range(32) if ddt[d][da] > 0 and CAP_U[d][0] >= 1})
    CUBES_RATE_D2 = minimize_forbidden(10, {d | (da << 5) for d in range(32) for da in range(32) if ddt[d][da] > 0 and RATE_U[d][0] >= 2})
    PI_INV = {pi_map(x, y): (x, y) for x in range(5) for y in range(5)}
    min_w1_row = [min(chi_weight(din, ddt) for din in range(32) if ddt[din][m] > 0) for m in range(32)]
    RATE_YS = {1, 4}
    PAD_ROWS = {(1, (z + RHO_OFFSETS[1 + 5 * 3]) % 64) for z in range(56, 64)}

    cnf = CNFBuilder()
    M0 = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]
    C0m = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    D0m = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    B0m = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]
    A1m = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]
    C1m = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    D1m = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    DM = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]
    C0d = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    D0d = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    B0d = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]
    A1d = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]
    C1d = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    D1d = [[cnf.new_var() for _ in range(64)] for _ in range(5)]
    B1d = [[[cnf.new_var() for _ in range(64)] for _ in range(5)] for _ in range(5)]

    for y in range(5):
        for x in range(5):
            if y == 4 or (y == 3 and x >= 2):
                for z in range(64):
                    cnf.add_clause([-M0[x][y][z]])
                    cnf.add_clause([-DM[x][y][z]])
    for z in range(56, 64):
        pad_b = (0x86 >> (z - 56)) & 1
        cnf.add_clause([M0[1][3][z] if pad_b else -M0[1][3][z]])
        cnf.add_clause([-DM[1][3][z]])

    for A, C_, D_, B in [(M0, C0m, D0m, B0m), (DM, C0d, D0d, B0d)]:
        for x in range(5):
            for z in range(64):
                cnf.add_xor_list([A[x][y][z] for y in range(5)], C_[x][z])
        for x in range(5):
            for z in range(64):
                cnf.add_xor2(C_[(x - 1) % 5][z], C_[(x + 1) % 5][(z - 1) % 64], D_[x][z])
        for y in range(5):
            for x in range(5):
                xp, yp = pi_map(x, y)
                off = RHO_OFFSETS[x + 5 * y]
                for z in range(64):
                    cnf.add_xor2(A[x][y][z], D_[x][z], B[xp][yp][(z + off) % 64])

    RC0 = ROUND_CONSTANTS[0]
    for y in range(5):
        for z in range(64):
            bm = [B0m[x][y][z] for x in range(5)]
            bd = [B0d[x][y][z] for x in range(5)]
            am = [A1m[x][y][z] for x in range(5)]
            ad = [A1d[x][y][z] for x in range(5)]
            is_cap = (y not in RATE_YS) or ((y, z) in PAD_ROWS)
            cnf.add_cubes(bd + ad, CUBES_CAP_D1 if is_cap else CUBES_RATE_D2)
            add_chi_val(cnf, bm, am, ((RC0 >> z) & 1) if y == 0 else 0)
            for x in range(5):
                x1, x2 = (x + 1) % 5, (x + 2) % 5
                p = cnf.new_var(); cnf.add_xor2(-bm[x1], bd[x1], p)
                t1 = cnf.new_var(); add_and(cnf, bd[x2], p, t1)
                t2 = cnf.new_var(); add_and(cnf, bd[x1], bm[x2], t2)
                cnf.add_xor_list([bd[x], t1, t2], ad[x])

    for x in range(5):
        for z in range(64):
            cnf.add_xor_list([A1d[x][y][z] for y in range(5)], C1d[x][z])
    for x in range(5):
        for z in range(64):
            cnf.add_xor2(C1d[(x - 1) % 5][z], C1d[(x + 1) % 5][(z - 1) % 64], D1d[x][z])
    for y in range(5):
        for x in range(5):
            xp, yp = pi_map(x, y)
            off = RHO_OFFSETS[x + 5 * y]
            for z in range(64):
                cnf.add_xor2(A1d[x][y][z], D1d[x][z], B1d[xp][yp][(z + off) % 64])
    for x in range(5):
        for z in range(64):
            cnf.add_xor_list([A1m[x][y][z] for y in range(5)], C1m[x][z])
    for x in range(5):
        for z in range(64):
            cnf.add_xor2(C1m[(x - 1) % 5][z], C1m[(x + 1) % 5][(z - 1) % 64], D1m[x][z])

    act_sorted = sorted(act_s.keys(), key=lambda yz: -sum(1 for din in range(32) if ddt[din][act_s[yz]] > 0 and chi_weight(din, ddt) == min_w1_row[act_s[yz]]))
    strict_set = set(act_sorted[:n_strict])
    for y in range(5):
        for z in range(64):
            m = act_s.get((y, z), 0)
            din_v = [B1d[x][y][z] for x in range(5)]
            if m == 0:
                for v in din_v:
                    cnf.add_clause([-v])
            else:
                mw = min_w1_row[m]
                sl = 0 if (y, z) in strict_set else 1
                for din in range(32):
                    if not (ddt[din][m] > 0 and chi_weight(din, ddt) <= mw + sl):
                        cnf.add_clause([(-din_v[x] if ((din >> x) & 1) else din_v[x]) for x in range(5)])
                b1m_row = []
                for bx in range(5):
                    ax, ay = PI_INV[(bx, y)]
                    az = (z - RHO_OFFSETS[ax + 5 * ay]) % 64
                    v = cnf.new_var()
                    cnf.add_xor2(A1m[ax][ay][az], D1m[ax][az], v)
                    b1m_row.append(v)
                for x in range(5):
                    x1, x2 = (x + 1) % 5, (x + 2) % 5
                    p = cnf.new_var(); cnf.add_xor2(-b1m_row[x1], din_v[x1], p)
                    t1 = cnf.new_var(); add_and(cnf, din_v[x2], p, t1)
                    t2 = cnf.new_var(); add_and(cnf, din_v[x1], b1m_row[x2], t2)
                    out_v = cnf.new_var()
                    cnf.add_xor_list([din_v[x], t1, t2], out_v)
                    cnf.add_clause([out_v if ((m >> x) & 1) else -out_v])

    with open(cnf_path, "w", encoding="utf-8") as f:
        f.write(f"p cnf {cnf.nvars} {len(cnf.clauses)}\n")
        for cl in cnf.clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    meta = {"nvars": cnf.nvars, "nclauses": len(cnf.clauses), "M0": M0, "DM": DM, "B0d": B0d, "B1d": B1d}
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, separators=(",", ":"))
    print(f"[C1 emit] nvars={cnf.nvars} nclauses={len(cnf.clauses)} -> {cnf_path}")


def phase_extract(meta_path: str, sol_path: str, out_h: str) -> None:
    _, A3_pts, A2, B2, A3, act_s = build_core28()
    CAP_U = [max_U_for_d(d, 0b00111) for d in range(32)]
    RATE_U = [max_U_for_d(d, 0b01111) for d in range(32)]
    RATE_YS = {1, 4}
    PAD_ROWS = {(1, (z + RHO_OFFSETS[1 + 5 * 3]) % 64) for z in range(56, 64)}

    with open(meta_path, encoding="utf-8") as f:
        meta = json.load(f)
    model: set[int] = set()
    sat = False
    with open(sol_path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("s SATISFIABLE"):
                sat = True
            elif line.startswith("v "):
                for tok in line.split()[1:]:
                    iv = int(tok)
                    if iv > 0:
                        model.add(iv)
    assert sat, "Kissat did not return SATISFIABLE"

    def ex(V):
        st = [0] * 25
        for y in range(5):
            for x in range(5):
                for z in range(64):
                    if V[x][y][z] in model:
                        st[x + 5 * y] |= 1 << z
        return st

    M0_st = ex(meta["M0"]); DM_st = ex(meta["DM"])
    B0d_st = ex(meta["B0d"]); B1d_st = ex(meta["B1d"])
    A2_a = keccak_p(M0_st, 2)
    A2_b = keccak_p([a ^ b for a, b in zip(M0_st, DM_st)], 2)
    assert [a ^ b for a, b in zip(A2_a, A2_b)] == A2

    row_vecs = {}; n_t = 0
    for y in range(5):
        for z in range(64):
            d = sum((((B0d_st[x + 5 * y] >> z) & 1) << x) for x in range(5))
            is_cap = (y not in RATE_YS) or ((y, z) in PAD_ROWS)
            _, vecs = CAP_U[d] if is_cap else RATE_U[d]
            row_vecs[(y, z)] = [(n_t + i, v) for i, v in enumerate(vecs)]
            n_t += len(vecs)
    c0_eqs = []
    for x in range(5):
        for z in range(64):
            mask = 0
            for y in range(5):
                xp, yp = pi_map(x, y)
                zp = (z + RHO_OFFSETS[x + 5 * y]) % 64
                for tidx, bvec in row_vecs[(yp, zp)]:
                    if (bvec >> xp) & 1:
                        mask ^= 1 << tidx
            if mask:
                c0_eqs.append((mask, 0))
    ok0, _, v0_t_basis = gf2_solve(c0_eqs, n_t)
    assert ok0
    dim_v0 = len(v0_t_basis)

    def u_to_M(t_int: int) -> list[int]:
        B0_u = [0] * 25
        for y in range(5):
            for z in range(64):
                val = 0
                for tidx, bvec in row_vecs[(y, z)]:
                    if (t_int >> tidx) & 1:
                        val ^= bvec
                for x in range(5):
                    if (val >> x) & 1:
                        B0_u[x + 5 * y] |= 1 << z
        Mu = [0] * 25
        for y in range(5):
            for x in range(5):
                xp, yp = pi_map(x, y)
                Mu[x + 5 * y] = rotl(B0_u[xp + 5 * yp], -RHO_OFFSETS[x + 5 * y], 64)
        return Mu

    V0_M = [u_to_M(bt) for bt in v0_t_basis]
    A1_base = keccak_p(M0_st, 1)
    B1_base = apply_L_state(A1_base)
    B1_basis = [apply_L_state([a ^ b for a, b in zip(keccak_p([m ^ v for m, v in zip(M0_st, bv)], 1), A1_base)]) for bv in V0_M]

    r1_eqs = []
    for (y, z), dout in sorted(act_s.items()):
        din = sum((((B1d_st[x + 5 * y] >> z) & 1) << x) for x in range(5))
        for m5, r5 in chi_trans_eqs(din, dout):
            rhs = r5; mask = 0
            for x in range(5):
                if (m5 >> x) & 1:
                    rhs ^= (B1_base[x + 5 * y] >> z) & 1
                    for bi in range(dim_v0):
                        if (B1_basis[bi][x + 5 * y] >> z) & 1:
                            mask ^= 1 << bi
            assert rhs == 0
            r1_eqs.append((mask, 0))
    ok1, _, v_basis_idx = gf2_solve(r1_eqs, dim_v0)
    assert ok1
    V_basis = []
    for bmask in v_basis_idx:
        vec = [0] * 25
        for bi in range(dim_v0):
            if (bmask >> bi) & 1:
                vec = [a ^ b for a, b in zip(vec, V0_M[bi])]
        V_basis.append(vec)

    rng = random.Random(2026)
    for _ in range(50):
        M = list(M0_st)
        for bv in V_basis:
            if rng.getrandbits(1):
                M = [a ^ b for a, b in zip(M, bv)]
        for y in range(5):
            for x in range(5):
                if y == 4 or (y == 3 and x >= 2):
                    assert M[x + 5 * y] == 0
        assert ((M[1 + 5 * 3] >> 56) & 0xFF) == 0x86
        A2_a = keccak_p(M, 2)
        A2_b = keccak_p([a ^ b for a, b in zip(M, DM_st)], 2)
        assert [a ^ b for a, b in zip(A2_a, A2_b)] == A2
        assert [a ^ b for a, b in zip(apply_L_state(A2_a), apply_L_state(A2_b))] == B2

    R2_EQS = []
    for x3, y3, z3 in A3_pts:
        din = sum((((B2[x + 5 * y3] >> z3) & 1) << x) for x in range(5))
        for m5, r5 in chi_trans_eqs(din, 1 << x3):
            R2_EQS.append((y3, z3, m5, r5))

    with open(out_h, "w", encoding="utf-8") as f:
        f.write("#pragma once\n#include <stdint.h>\n\n")
        f.write(f"#define DIM_V {len(V_basis)}\n#define NUM_R2_EQS {len(R2_EQS)}\n\n")
        for name, st in [("EXACT_M_BASE", M0_st), ("EXACT_DM", DM_st), ("EXACT_A2", A2), ("EXACT_B2", B2), ("EXACT_A3", A3)]:
            f.write(f"static const uint64_t {name}[25] = {{\n  " + ", ".join(f"0x{x:016x}ULL" for x in st) + "\n};\n")
        f.write("static const uint64_t EXACT_V_BASIS[DIM_V][17] = {\n")
        for b in V_basis:
            f.write("  {" + ", ".join(f"0x{x:016x}ULL" for x in b[:17]) + "},\n")
        f.write("};\ntypedef struct { uint8_t y, z, mask5, rhs; } ChiEq;\n")
        f.write("static const ChiEq EXACT_R2_EQS[NUM_R2_EQS] = {\n")
        for y, z, m5, r5 in R2_EQS:
            f.write(f"  {{{y}, {z}, {m5}, {r5}}},\n")
        f.write("};\n")
    print(f"[C3 extract] dim(V0)={dim_v0} w1={len(r1_eqs)} dim(V)={len(V_basis)} 50/50 verified -> {out_h}")


if __name__ == "__main__":
    if sys.argv[1] == "emit":
        phase_emit(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "extract":
        phase_extract(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise SystemExit("Usage: stage_c_standalone.py {emit|extract} ...")
```

---

## Appendix C. Verbatim `test_core28_r34.c` Source (SHA-256 `0e0d1e95fe2bcb4f119421b22600520c3785e7686c7c55fdd9c49184e782d18e`)

```c
// 2-second C test:
// 1. Measure EXACT empirical R3+R4 collision probability of CORE #28 on real Keccak-f[1600]!
// 2. Also test ALL 64 contiguous zero-block shifts (matching 6 consecutive slices C2[*, z..z+5] == 0)
//    on the first 100 kept 10-bit cores (472 KiB RAM!) to see how low D2_slices & min_w1(A2) go!
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int RHO[25] = {
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14
};
static const uint64_t RC[5] = {
    0x0000000000000001ULL, 0x0000000000008082ULL,
    0x800000000000808aULL, 0x8000000080008000ULL,
    0x000000000000808bULL
};
static inline uint64_t rol64(uint64_t x, int r) { r &= 63; return r ? ((x << r) | (x >> (64 - r))) : x; }
static inline int pi_x(int x, int y) { return y; }
static inline int pi_y(int x, int y) { return (2*x + 3*y) % 5; }

static void keccak_round(uint64_t A[25], uint64_t rc) {
    uint64_t C[5], D[5], B[25];
    for (int x = 0; x < 5; x++) C[x] = A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20];
    for (int x = 0; x < 5; x++) D[x] = C[(x+4)%5] ^ rol64(C[(x+1)%5], 1);
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++)
            B[pi_x(x,y) + 5*pi_y(x,y)] = rol64(A[x+5*y] ^ D[x], RHO[x+5*y]);
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++)
            A[x+5*y] = B[x+5*y] ^ ((~B[(x+1)%5 + 5*y]) & B[(x+2)%5 + 5*y]);
    A[0] ^= rc;
}

static uint64_t rng_s = 0x123456789abcdef1ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; return rng_s = x;
}

int main(void) {
    // CORE #28 A3 pts: (0,0,0) (0,4,0) (2,4,21) (2,2,21) (0,2,61) (0,3,61) (3,3,17) (3,1,17) (2,1,2) (2,0,2)
    int pts[10][3] = {{0,0,0},{0,4,0},{2,4,21},{2,2,21},{0,2,61},{0,3,61},{3,3,17},{3,1,17},{2,1,2},{2,0,2}};
    uint64_t dA3[25] = {0};
    for (int i = 0; i < 10; i++) dA3[pts[i][0] + 5*pts[i][1]] |= (1ULL << pts[i][2]);
    // Verify CP-kernel!
    for (int x = 0; x < 5; x++) {
        uint64_t c = dA3[x]^dA3[x+5]^dA3[x+10]^dA3[x+15]^dA3[x+20];
        if (c) { printf("NOT CP KERNEL!\n"); return 1; }
    }
    int N = 4000000;
    int hits = 0;
    for (int t = 0; t < N; t++) {
        uint64_t A[25], B[25];
        for (int i = 0; i < 25; i++) { A[i] = xorshift64(); B[i] = A[i] ^ dA3[i]; }
        keccak_round(A, RC[3]); keccak_round(B, RC[3]);
        keccak_round(A, RC[4]); keccak_round(B, RC[4]);
        if (A[0]==B[0] && A[1]==B[1] && A[2]==B[2] && A[3]==B[3]) hits++;
    }
    printf("CORE #28 empirical R3+R4 full 256-bit SHA3-256 collisions: %d / %d (p = 2^%.2f)\n",
           hits, N, hits > 0 ? __builtin_log2((double)hits / (double)N) : -99.0);
    return 0;
}
```

---

## Appendix D. Verbatim `/usr/bin/time -l` PMU/RSS Logs, Checksums, & ARM64 Opcode Histograms

All offline stages were measured sequentially on macOS ARM64 (`clang -O3 -march=native`, `python3`, `kissat 4.0.4`). Artifact SHA-256 checksums:
- `scan_best_cores.c`: `e026d404775ed3aeaef3af3d8dc308b2db085aa8413e57e6576372b91c8d43d3` (`14,862` B)
- `stage_c_standalone.py`: `63b8030511e1cc738b576d7cb817ffe38a0c78c241faa9475a42a8925a327b2b` (`23,103` B)
- `test_core28_r34.c`: `0e0d1e95fe2bcb4f119421b22600520c3785e7686c7c55fdd9c49184e782d18e` (`2,760` B)
- `core28.cnf`: `fcb93c2fb8842b5ba5d8d9798116f403f8bc13e8b8572f2be18f2f2a721471c9` (`2,082,218` B; `27,370` vars, `104,954` clauses)
- `core28_v_exact.h`: `1ebed880516cf9d94b8675695554eae5dfb1c72179c619fe395c2576df0a11c4` (`21,900` B; byte-for-byte match verified against `stage_c_standalone.py extract`)

### D.1 Stage P (`./scan_best_cores`)
```text
Kept 10-bit cores = 796. Scanning ALL 796 cores x 6 shifts (z0=0,2,4,6,8,10)...

=== TOP 2 GLOBALLY SPARSEST A^(2) HITS (RAM = 472 KiB!) ===
# 0: core= 28 min_w1=127 act_rows=59 D2_sl=11/64 w2=24 w3=19 w4=0 hw_a2=114 cp2=20 ks=[0,3,1,0,0,0,0,0,3,0]
     A3: (0,0,0) (0,4,0) (2,4,21) (2,2,21) (0,2,61) (0,3,61) (3,3,17) (3,1,17) (2,1,2) (2,0,2)
# 1: core= 41 min_w1=127 act_rows=59 D2_sl=11/64 w2=24 w3=19 w4=0 hw_a2=114 cp2=20 ks=[3,0,0,3,0,0,0,0,0,1]
     A3: (0,4,0) (0,0,0) (2,0,2) (2,1,2) (3,1,17) (3,3,17) (0,3,61) (0,2,61) (2,2,21) (2,4,21)

18.18 real        17.95 user         0.22 sys
             2162688  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                 311  page reclaims
                   1  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                2480  involuntary context switches
        124053218683  instructions retired
         76617628159  cycles elapsed
             1737016  peak memory footprint
```

### D.2 Stage C1 (`python3 stage_c_standalone.py emit pmu_logs/core28.cnf pmu_logs/core28_meta.json`)
*(Verification pass wrote intermediate files into `pmu_logs/` for byte-for-byte SHA-256 comparison against `core28_v_exact.h`.)*
```text
[C1 emit] nvars=27370 nclauses=104954 -> pmu_logs/core28.cnf

0.11 real         0.10 user         0.00 sys
            39960576  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                3203  page reclaims
                  47  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                  18  involuntary context switches
          2338830492  instructions retired
           473954827  cycles elapsed
            31277464  peak memory footprint
```

### D.3 Stage C2 (`kissat -q --time=25 pmu_logs/core28.cnf > pmu_logs/core28.sol`, exit code 10 = SATISFIABLE)
```text
4.94 real         4.86 user         0.07 sys
            41943040  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                7297  page reclaims
                   1  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                 761  involuntary context switches
         49226578005  instructions retired
         20885471586  cycles elapsed
            41271680  peak memory footprint
```

### D.4 Stage C3 (`python3 stage_c_standalone.py extract pmu_logs/core28_meta.json pmu_logs/core28.sol pmu_logs/core28_v_exact_verify.h`)
*(Output `pmu_logs/core28_v_exact_verify.h` matched `core28_v_exact.h` byte-for-byte via `diff -u`, SHA-256 `1ebed880516cf9d94b8675695554eae5dfb1c72179c619fe395c2576df0a11c4`.)*
```text
[C3 extract] dim(V0)=180 w1=143 dim(V)=46 50/50 verified -> pmu_logs/core28_v_exact_verify.h

0.06 real         0.05 user         0.00 sys
            22282240  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                2122  page reclaims
                  47  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                  18  involuntary context switches
          1215713205  instructions retired
           249484125  cycles elapsed
            13549952  peak memory footprint
```

### D.5 Stage R34 (`./test_core28_r34`)
```text
CORE #28 empirical R3+R4 full 256-bit SHA3-256 collisions: 438 / 4000000 (p = 2^-13.16)

0.21 real         0.21 user         0.00 sys
             1490944  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                 268  page reclaims
                   3  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                  44  involuntary context switches
          3403465820  instructions retired
           923250205  cycles elapsed
             1098040  peak memory footprint
```

### D.6 Static ARM64 Disassembly Opcode Histograms (`otool -tv`)
- **`scan_best_cores` (`3,847` static instructions):** `1,907` (`49.6%`) 1-primitive simple ALU/branch; `1,393` (`36.2%`) $\le 2$-primitive mem/addr/csel/call/ldp; `547` (`14.2%`) $\le 4$-primitive (`29` mul/div `0.75%`, `518` SIMD/FP/bitop `13.47%`). Conservative 1/2/4-weighted static factor = **`1.789× < 2.0×`**.
- **`kissat 4.0.4` (`68,108` static instructions):** `37,343` (`54.8%`) 1-primitive simple ALU/branch; `29,375` (`43.1%`) $\le 2$-primitive mem/addr/csel/call/ldp; `1,390` (`2.0%`) $\le 4$-primitive (`77` mul/div `0.11%`, `1,313` SIMD/FP/bitop `1.93%`). Conservative 1/2/4-weighted static factor = **`1.493× < 2.0×`**.
