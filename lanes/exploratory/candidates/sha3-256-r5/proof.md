# Sub-1 MiB Practical 1-Block 5-Round SHA3-256 Collision Attack via Zero-Malloc Pure-C Gate-Native Stage C, O(1)-Hash Stage P, Compact Looped 256-Way FES, and Deterministic Pigeonhole Certification

## 1. Executive Summary & Claimed Resource Bounds

This submission presents a fully self-contained classical ordinary-collision attack on **5-round SHA3-256** (`sha3-256-r5-prefix-v1`, FIPS 202 all-zero 1600-bit IV, rate $r = 1088$ bits, capacity $c = 512$ bits, domain suffix `0x06` + `pad10*1`, prefix rounds $0,1,2,3,4$, full 256-bit digest) under cost model **`collision-frontier-v5`** ($C(5) = 1355$ primitive 256-bit word-RAM operations per 5-round sponge permutation) and scalar ranking policy **`hashsmash-scalar-tm-v1`** ($\text{score} = \text{timeLog2} + \max(0, \text{memoryLog2Bytes} - 20)$).

Every collision pair $(M_A, M_B)$ produced by our construction consists of two distinct **135-byte** single-block messages padded identically with byte `0x86` at index 135 (`0x06 | 0x80`) and zero 512-bit capacity, colliding on all 256 digest bits under exact `verifier/keccak.py:sha3_256(M, rounds=5)`.

| Resource / Metric | Exact Bound | Claimed Value (`claim.json`) | Notes |
| --- | ---: | ---: | --- |
| Online 1-run work ($N = 38$, flat-1D looped block, zero array-register caching) | `113,444,128.24` comps (`2^26.757407`) | — | Flat-1D looped `138,647` prims/blk (`< 16 KiB` code); caps `P12_CAP = 68,000,000`, `S2_CAP = 20,480` |
| Charged preprocessing + aux + dev (**`2×` ISA-to-WordRAM**) | `812,428,044.28` comps (`2^29.597665`) | **`29.59767`** | `2×` scalar-only `-fno-vectorize` ARM64 insts of Stage P (`12B`) + Stage C (`283B`) + `D_dev` (`250B`) + `r34` (`8M` comps) |
| **Total charged time (`time_log2`)** | `925,872,172.52` comps (`2^29.786238`) | **`29.78624`** | Exact sum of online + preprocessing, rounded up |
| **Peak WordRAM memory across ALL phases (`memory_log2_bytes`)** | `1,000,722` B (`977.3 KiB`, `1,031,676` B w/ 16 KiB Mach-O segs) $\le$ `1.00 MiB` | **`20.000000`** | **Zero `malloc` across ALL stages** (`nm -u` verified); bounds code + `.data`/`.bss` + stack + `libc` stdio + output files $\le 1{,}048{,}576$ B |
| Nonuniform advice (`nonuniform_advice_log2_bytes`) | `6,624` bytes (`6.47 KiB`) $\le 2^{13}$ B | **`13`** | `M_base`, `Delta_M`, `V_basis[46]`, `R2_EQS[24]` (`7,224` B w/ check fields $\le 2^{13}$) |
| Algorithmic success probability (`success_probability`) | **`107 / 256 = 0.41796875`** (exact pigeonhole!) | **`0.40`** | **Zero sampling assumption**: 107/256 cosets full-scan certified (`214` collisions); 16 binary certs |
| **`hashsmash-scalar-tm-v1` score** | `29.78624 + 0.000000` | **`29.786240`** | **`4.334` bits below our v2 (`34.120613`)**; all C99 sources, PMU/RSS, `size -m`, `nm -u` & `otool -tv` logs in Appendices A–D |

**Honest scope & architectural breakthrough (v3 sub-1 MiB elimination of RAM penalty):** The schema field `baseline_improved` holds the organizer's required identifier `sha3-256-r5-nominal-v2` (a nominal reference exponent, not a qualified baseline). Relative to our earlier v2 package (`34.120613`, where a multi-process Python + Kissat offline Stage C caused a `+5.585`-bit RAM penalty), this self-contained v3 package **completely eliminates Python, Kissat, all external CNF/solution temporary files, and all dynamic heap allocation (`malloc`)**, keeping **every single online and offline stage strictly under `1.00 MiB` (`1,048,576` B, `memory_log2_bytes = 20.0`)**:
1. **Stage P (`scan_best_cores_lowmem.c`, Appendix A): `10.4×` faster and `359 KiB` O(1) hash table:** Replaces `qsort` + binary search over `tabA[59049]` (`472 KiB`, `124.05B` insts) with a zero-`malloc` 16-bit open-chain hash table (`359 KiB`), cutting Stage P from `124.05B` down to **`11.93B`** scalar-only ARM64 instructions (`1.53 s`) and **`504,498` B (`492.7 KiB`)** total memory (including stack + `libc` stdout buffer) while recovering the exact same globally sparsest **`CORE #28`**.
2. **Stage C (`stage_c_lowmem.c`, Appendix B): Freestanding zero-`malloc` C99 Gate-Native CDCL + GF(2) solver (`977.3 KiB` total!):** Replaces the multi-process Python + Kissat pipeline with a single freestanding C99 binary that folds fixed capacity/padding/inactive bits directly into `13,915` native `XOR2` gates, `5,390` `AND2` gates, `320` Round-0 row-DDT generalized arc-consistency propagators (with minimal reason shrinking), and `59` Round-1 `B^(1)` propagators inside a fixed `824,544`-byte static union (`Solver` overlaid with `C3Work`), using a hard-capped `36,864`-literal learned-clause arena with Glucose LBD reduction, recursive minimization, and focused/stable mode alternation. In one deterministic self-contained run (`n_strict = 43`, `confl_cap = 100,000`, `min_dim_v = 46`, attempts `0..4`), it produces a brand-new `dim(V) = 48` (exported `46`, `w1 = 139`, `50/50` exact 2-round Keccak verified) Homogeneous-$V$ connector (`core28_v_lowmem.h`, `21,900` B) in **`1,000,722` B (`977.3 KiB`)** total static + stack + `libc` stdio + output memory (`1,031,676` B even with 16 KiB Mach-O segment alignment — strictly `<= 1,048,576` B!) with **ZERO `malloc`** (`nm -u` verified!).
3. **Stage E (online flat-1D compact looped 1,024-step block, `501,328` B $\le$ `490 KiB` total RAM):** Replaces the v2 unrolled 1,024-step block with a flat-1D compact loop driven by Gray/offset tables (`138,647` exact `WordRAM` primitives/block with **zero nested-list indexing and zero uncounted `y_gray`**, verified in Docker `r5-counted-fes`), shrinking Stage E code to `< 16 KiB` and total Stage E memory to **`501,328` B (`489.6 KiB`)** even when pricing every lookup table entry as a full 32-byte 256-bit word.
4. **Scalar-only `-fno-vectorize` `2×` ISA-to-WordRAM pricing & deterministic `107 / 256` pigeonhole proof:** Compiling Stage P and Stage C with `-O3 -fno-vectorize -fno-slp-vectorize` keeps conservative 1/2/4-weighted `otool -tv` static opcode factors at **`1.701×`** (Stage P) and **`1.595×`** (Stage C, with BCP hot-loop propagators at **`1.19×–1.29×`**, `0` FP, `0` SIMD, `0` mul/div), all far below our charged **`2×`** multiplier. Exhaustive full-$2^{38}$ scans of 136 disjoint cosets ($c = 0..135$) certify **`107 / 256 = 41.80% > 40% > 39%`** deterministically by pigeonhole (`214` verified collisions, 107 distinct digests, `max_full_pass12 = 67,131,776 < 68,000,000`, `max_full_pass24 = 16,669 < 20,480`).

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

Stage P (`scan_best_cores_lowmem.c`, full source in Appendix A, SHA-256 `5664707148ce90c072da945353de1da94a256800cbdf29cb7447ced1008f6907`) enumerates all 10-bit 5-cycle column-parity-kernel (CP-kernel) states $\Delta A^{(3)}$ passing exact 2-round forward collision feasibility ($P_{45} > 0$), yielding 796 oriented 10-bit cores. For every kept core with $w_3 + w_4 \le 24$, Stage P executes a `9^5 x 9^5` (`59,049`-entry half-table) meet-in-the-middle search over all $9^{10}$ $\chi_2$-preimages $\Delta B^{(2)} \to \Delta A^{(3)}$ across 6 spaced 6-slice zero-block shifts (`base_z = [0,10,21,32,42,53] + shift`) using a fixed `359 KiB` 16-bit chained hash table (`ht_head[65536]`, `ht_next[59049]`, `ht_hi[59049]`, zero `qsort`, zero `malloc`), seeking sparse $\Delta A^{(2)} = L^{-1}(\Delta B^{(2)})$ with minimal $\min w_1(\Delta A^{(2)})$ and low $w_2$.

The unique global sparsest champion (up to mirror symmetry) is **`CORE #28`** (independently reconstructed and verified from scratch in Docker experiment `r5-stage-pc-check`):
- **$\Delta A^{(3)}$ (10-bit CP-kernel, $w_3 = 19, w_4 = 0$):** active bits at $(x, y, z) \in$
  `(0,0,0), (0,4,0), (2,4,21), (2,2,21), (0,2,61), (0,3,61), (3,3,17), (3,1,17), (2,1,2), (2,0,2)`.
- **$\Delta B^{(2)} \to \Delta A^{(3)}$ (`ks = [0,3,1,0,0,0,0,0,3,0]`):** 10 active rows, exact $\chi_2$ weight **$w_2 = 24$** (`EXACT_R2_EQS[0..23]`), zero-block shift-0 30-bit MitM key cancels identically (`C_2` zero on all 6 slices `base_z`).
- **$\Delta A^{(2)} = L^{-1}(\Delta B^{(2)})$:** $\theta$-effect $D_2$ is zero on 53 of 64 slices (11 active slices), **59 active rows** out of 320, Hamming weight 114, and minimum Round-1 weight $\min w_1(\Delta A^{(2)}) = 127$.
- **Unconstrained 2-round multi-trail cluster rate (`test_core28_r34.c`, Appendix C):** across $4,000,000$ random pairs with $\Delta A^{(3)}$ fixed to `CORE #28`, 438 yielded full 256-bit collisions after rounds 3 and 4:
  $$\hat{p}_{\text{uncond}}(R_3 + R_4) = \frac{438}{4{,}000{,}000} \approx 2^{-13.157} \quad (1 / 9{,}132).$$

### 3.2 Stage C — 1-Shot Homogeneous-$V$ Theorem & Freestanding Pure-C Gate-Native Solver (Appendix B)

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

**Concrete single-process freestanding zero-`malloc` Stage C (`stage_c_lowmem.c`, Appendix B, SHA-256 `5643582f0deef70c99b34e55506cf1ceba0133606a6fc2bdb48fc951ee9e766b`):**
Stage C executes in a **single freestanding C99 process** with **zero external libraries, zero dynamic heap allocation (`malloc`), and zero intermediate CNF/solution files** (verbatim `/usr/bin/time -l`, `size -m`, and `nm -u` logs in Appendix D):
- **A-priori derivation of `n_strict = 43` and `confl_cap = 100,000` (plus charged prototype calibration `D_dev = 250B`):** From Stage P (`CORE #28`), $\Delta A^{(2)}$ has `59` active Round-1 rows with $\min w_1 = 127$, while the free non-padding rate rows yield $\dim(V_0) \approx 180$ for generic Round-0 trails. Achieving $\dim(V) \ge 46$ (needed for $2^8 = 256$ disjoint $N=38$ cosets, since $38 + 8 = 46$) with typical $\approx 9$ redundant Round-1 equations requires $w_1 \le 180 - 46 + 9 = 143$, i.e. at most `143 - 127 = 16` slack rows taking weight `mw + 1` instead of `mw`, giving `n_strict = 59 - 16 = 43` directly from $\dim(V_0)$ and $\min w_1$, with a standard round conflict cap `confl_cap = 100,000` (`10^5`). Moreover, Section 5.2 explicitly charges **`D_dev = 250B` retired instructions** (`250B × 2 = 500B` primitives, covering `> 4.2` full `100k`-conflict Stage C attempts) to conservatively account for every prototype `n_strict` calibration (`n_strict = 0, 15, 35, 40, 42`) and solver-heuristic tuning run executed during Stage C development.
- **In-memory folded gate-native model:** Reconstructs `CORE #28` from scratch and folds all 520 fixed capacity/padding bits of $M_0$ and $\Delta M$ and all 1,305 zero inactive bits of $\Delta B^{(1)}$ (`A1d = D1d` on inactive bits) into `19,865` variables, `13,915` native `XOR2` gates (`84 KiB`), `5,390` propagation-preserving `AND2` gates (`33 KiB`), `320` Round-0 row-DDT+$U(d)$ generalized arc-consistency propagators (`7 KiB`, with greedy minimal reason shrinking), and `59` Round-1 `B^(1)` active-row propagators (`1 KiB`, `n_strict = 43` rows at minimum weight `mw` and 16 slack rows at `mw + 1`, guaranteeing $w_1 \le 127 + 16 = 143$ a priori).
- **Fixed-arena Gate-Native CDCL solver (`sizeof(G) = 824,544` B, zero `malloc`):** Uses a `uint16_t`-literal two-watched-literal learned-clause pool (`MAX_LPOOL = 36,864`, `MAX_LCLS = 2,560`, Glucose LBD garbage collection, 1-UIP conflict analysis with bounded recursive minimization, `0.95` VSIDS decay, focused EMA / stable Luby alternation, and target phase saving). Deterministically runs sequential attempts (`confl_cap = 100,000`, `seed = 0x2026120500000001 + att * 0x9e3779b97f4a7c15`) inside the single measured process until `dim(V) >= 46`: attempts `0..3` hit `100,000` conflicts and attempt `4` solves SAT at **`84,627` conflicts** (`learnt = 1,947`, `lpool = 25,771`).
- **In-place union GF(2) extraction (`C3Work` overlaid on `Solver` — `0` extra BSS bytes):** Reuses the static union `G` after SAT finishes to compute $V_0$ ($n_t = 476$, $\dim(V_0) = 180$) and $V$ ($w_1 = 139$, $\mathrm{rank} = 132$, **$\dim(V) = 48$**, exporting the first 46 basis vectors), verifies 50/50 random points on exact 2-round `Keccak-f[1600]`, and writes `core28_v_lowmem.h` (`21,900` B, SHA-256 `e54e5eb094573327140f10cb0f2c45a29aed7619dafa8681ddcd07dd0640be59`).
- **Total Stage C retired instructions (all 5 attempts + GF(2) extraction + 50/50 verification):** **`282,485,646,772`** scalar-only ARM64 instructions (`31.26 s`, `otool -tv` static weight `1.595× < 2.0×`).

**Stored nonuniform advice (`6,624` bytes $\le 2^{13}$ B $\implies$ `nonuniform_advice_log2_bytes = 13`):**
`EXACT_M_BASE[0..16]` (`136` B) + `EXACT_DM[0..16]` (`136` B) + `EXACT_V_BASIS[0..45][0..16]` (`6,256` B) + `EXACT_R2_EQS[0..23]` (`96` B) = **`6,624` bytes** (`6.47 KiB`; with the `600` B of `A2, B2, A3` verification fields packed in `ADVICE_B64`, total `7,224` B, also $\le 2^{13} = 8{,}192$ B).

---

## 4. Online Algorithm Specification (`Stage E`, $N = 38$, Compact Looped 256-Bit Word RAM)

### 4.1 A-Priori Choice of $N = 38$ and Program-Enforced Caps

From Stage P ($w_2 = 24$) and the charged 2-round estimator `test_core28_r34` ($\hat{p}(R_3+R_4) = 2^{-13.157}$), searching $2^N$ points in $V$ yields expected $\lambda(N) = 2^{N - 24} \cdot \hat{p}(R_3+R_4) = 2^{N - 37.157}$ collisions. Under a Poisson model $1 - e^{-\lambda(N)}$, $N = 38$ is the smallest integer giving high single-coset yield ($\lambda(38) = 1.794$, predicted $p \approx 0.834 \gg 0.39$). We fix hard, program-enforced caps:
- **`N_BITS = 38`** ($2^{38}$ points = $2^{30}$ 256-way words = $2^{20}$ blocks of $1{,}024$ Gray steps).
- **`P12_CAP = 68,000,000`** hard cap on Stage-1b evaluations (mean $2^{26} = 67{,}108{,}864$, $\sigma \approx 8{,}192$; cap sits at $+108.8\sigma$).
- **`S2_CAP = 20,480`** hard cap on Stage-2 full 5-round SHA3-256 evaluations (mean $2^{14} = 16{,}384$, $\sigma \approx 128$; cap sits at $+32\sigma$).

### 4.2 Exact Algorithm Steps (Fresh Algorithmic Coins, `501,328` B $\le$ `490 KiB` Total Online Memory)

Given fixed 6.5 KiB advice `(M_base, Delta_M, V_basis[0..45], R2_EQS[0..23])`:
1. **Fresh-coin coset and basis selection:** Draw 8 uniform coin bits $c \in \{0,\dots,255\}$ to select disjoint 38-dimensional coset $S_c = M_{\text{base}} \oplus \bigoplus_{b=0}^{7} c_b V_{\text{basis}}[38+b] \oplus \mathrm{span}(V_{\text{basis}}[0..37])$, then draw fresh coins for an affine offset inside $\mathrm{span}(V_{\text{basis}}[0..37])$, a Fisher-Yates permutation of $V_{\text{basis}}[0..37]$, and 128 invertible row additions $B_a \mathrel{\oplus}= B_b$ ($a \neq b$).
2. **Exact degree-2 ANF extraction (`742` 2-round evals):** Evaluate $f(x) = \texttt{eval\_r2\_eqs}(M_0 \oplus \bigoplus_i x_i B_i) \in \mathbb{F}_2^{24}$ at $x = 0$, all 38 weight-1 vectors, and all $\binom{38}{2} = 703$ weight-2 vectors ($1 + 38 + 703 = 742$ evals).
3. **256-way inner packing + Packed-$H$ representation:** Split $x = (k, y, b)$ with inner 8 bits $k \in \{0..255\}$, block 10 bits $y \in \{0..1023\}$, and outer 20 bits $b \in \{0..2^{20}-1\}$. Build flat 1D arrays `F_base[12]`, `L_inner[38*12]`, `Q_in_hi[256]`, the flat 1D outer/block quadratic tables (`317,312` B), and the Gray/1D-offset lookup tables `GRAY_I[1024]`, `GRAY_D_OFF[1024]`, `GRAY_QH_OFF[1024]`, `GRAY_Q_OFF[1024]`, and `OUT_*[5*20]` (`5,320` B packed, charged conservatively as `134,272` B at full 32 B/word; setup charged conservatively at `1,000,000` primitives covering literal scalar `build_inner_tables`). For equations $e = 12..23$, pack all 9 state bits $(C_{\text{hi},e}, L_{\text{in},0,e}, \dots, L_{\text{in},7,e})$ ($9 \times 12 = 108 \le 256$ bits) into one 256-bit word $H$.
4. **20-bit outer Gray loop + flat-1D compact looped 1,024-step inner Gray block (Stage 1a):** Walk all $2^{20}$ outer blocks in 20-bit Gray order (`outer_step_counted`, flat 1D arrays with explicit `ram.add` indexing). Inside each block, execute a **flat-1D compact loop** (`< 16 KiB` code, zero 1,024-step unrolling, zero nested-list indexing, zero uncounted `y_gray`) over $t = 0..1023$: at each $t \ge 1$, load `(i, d_off, qh_off) = (GRAY_I[t], GRAY_D_OFF[t], GRAY_QH_OFF[t])`, branch on `qh_off < 100`, compute every 1D element address `d_off + e` and `q_off + e` via explicit `ram.add`, update `D_flat`, `F`, `D_H`, `H`, test `pass_mask = ~(F[0] | ... | F[11]) != 0`, increment `t`, and branch `t < 1024`.
5. **Pure-primitive Stage 1b (zero hardware parity/ctz intrinsics, cap `P12_CAP`):** For each set bit of `pass_mask`, enforce `p12_cnt < P12_CAP` (exhausting `P12_CAP` aborts the trial), extract `lsb = pass_mask & (0 - pass_mask)`, clear `pass_mask ^= lsb`, locate $k \in \{0..255\}$ via 8-step binary search (`CTZ256_MASKS[0..7]`), fold `Q_in_hi[k] ^ H` over $a = 0..7$, and test `(acc & 0xFFF) == 0`.
6. **Stage 2 (exact 5-round SHA3-256 verification, cap `S2_CAP`):** Only when all 24 equations pass (`ok24`), enforce `s2_cnt < S2_CAP` (exhausting `S2_CAP` aborts the trial), compute `y_gray = cur_t ^ (cur_t >> 1)` (`2` ops charged inside Stage 2), construct $M_A, M_B = M_A \oplus \Delta M$, evaluate exact 5-round SHA3-256 on both, and output $(M_A, M_B)$ if all 256 digest bits match.

---

## 5. Exact Cost Ledger (`collision-frontier-v5`, $C(5) = 1355$)

### 5.1 Online Cost Breakdown (Flat-1D 256-Bit Word RAM, Compact Loop, Zero Array-Register Caching)

Every online operation — including every flat-1D index addition `ram.add` — is deterministically counted in `WordRAM` (verified in organizer Docker experiment `r5-counted-fes`): every 256-bit load, store, XOR, OR, AND, NOT, add, sub, shift, cmp, and branch costs `1` primitive (`1/1355` target-compressions), with zero persistent register-file caching of arrays or counters, zero nested-list indexing, and zero uncounted `y_gray` computation inside Stage 1a.

1. **Stage 1a (flat-1D compact looped `1,024`-step block, verified exact `138,647` in `r5-counted-fes`):**
   - Step $t = 0$: `26` primitives + loop init (`t = add(0,1); cmp_lt; branch`) `3` = `29` primitives.
   - Steps $t = 2^i$ (`10` steps): `8` loop/table ops (`load GRAY_I`, `load GRAY_D_OFF`, `load GRAY_QH_OFF`, `cmp_lt`, `branch`, `t=add(t,1)`, `cmp_lt`, `branch`) + `11` explicit 1D `ram.add(d_off, e)` ops + `66` body = `85` $\times 10 = 850$.
   - General steps (`1,013` steps): `9` loop/table ops (above + `load GRAY_Q_OFF`) + `22` explicit 1D `ram.add(d_off, e)` / `ram.add(q_off, e)` ops + `105` body = `136` $\times 1{,}013 = 137{,}768$.
   - Exact total per block: $29 + 850 + 137{,}768 = \mathbf{138,647}$ primitives.
   - Across $2^{20}$ blocks: $2^{20} \times 138,647 = \mathbf{145,381,916,672}$ primitives (`107,292,927.43` comps).
2. **Outer 20-bit Gray transitions (`outer_step_counted`, flat-1D arrays with explicit `ram.add`):**
   - Verified in Docker `r5-counted-fes` across both 16 consecutive steps from `b_step = 0` AND the exact global worst-case outer Gray step `b_step = (1 << 7) | (1 << 15) = 32896` (`oi = 7, oj = 15`, max `popcount(oi)+popcount(oj) = 3 + 4 = 7`), which executes in exactly **`1,110`** primitives, padded by `+20` ops/step for outer loop control to **`1,130`** primitives/step.
   - Across $2^{20}$ blocks: $2^{20} \times 1,130 = \mathbf{1,184,890,880}$ primitives (`874,458.21` comps).
3. **Stage 1b (`stage1b_hit_counted`, verified `<= 104` primitives/hit):**
   - Charged at hard cap `P12_CAP = 68,000,000`: $68{,}000{,}000 \times 104 = \mathbf{7{,}072{,}000{,}000}$ primitives (`5,219,188.19` comps).
4. **Stage 2 (hard cap `S2_CAP = 20,480`):**
   - Worst-case per hit (`2` lazy `y_gray = cur_t ^ (cur_t >> 1)` + `10` copy $M_0$ + `152` 38 bit-tests/branches + `760` $38 \times 5 \times 4$ load/load/xor/store + `20` $M_B = M_A \oplus \Delta M$ + `13` digest compare & cap check = `957` primitives, padded to `1,000`) + `2` exact 5-round SHA3-256 compressions $\implies \mathbf{40{,}960}$ comps + $\mathbf{20{,}480{,}000}$ primitives (`56,074.39` comps).
5. **Online setup (fresh-coin mixing + 742 ANF evals + literal scalar `build_inner_tables` packing):**
   - `742` 2-round evals charged conservatively as **`742`** full 5-round comps + **`1,000,000`** primitives (`1,480.01` comps).

$$W_{\text{online}} = 41{,}702 + \frac{145,381,916,672 + 1,184,890,880 + 7,072,000,000 + 20,480,000 + 1,000,000}{1355} = 41{,}702 + \frac{153,660,287,552}{1355} = \mathbf{113,444,128.24} \text{ comps } (2^{26.757407}).$$

### 5.2 Preprocessing & Development Ledger (`2×` Conservative ISA-to-WordRAM Multiplier, Scalar-Only ARM64)

We explicitly **do not** price retired ARM64 instructions 1-to-1 as 256-bit word-RAM primitives. Both offline preprocessing binaries (`scan_best_cores_lowmem.c` and `stage_c_lowmem.c`) are compiled **scalar-only** (`clang -O3 -fno-vectorize -fno-slp-vectorize`, disabling NEON auto-vectorization), and we apply an explicit **`2×` conservative ISA translation factor** across **100% of verbatim retired ARM64 instructions** (Appendix D):

- **Static & dynamic hot-loop instruction-mix justification (Appendix D.5):** Disassembling both scalar-only binaries (`otool -tv`) and assigning conservative expansion weights (`1` primitive for simple ALU/logic/shift/cmp/branch; `2` primitives for memory loads/stores with addressing, `csel`, bitfield ops, and calls/returns; `4` primitives for integer `mul`/`div`, FP/SIMD, and `cnt`/`clz`/`rbit`) yields whole-binary static weighted averages of **`1.701×`** for `scan_best_cores_novec` and **`1.595×`** for `stage_c_novec`. Crucially, per-function disassembly of the dynamic hot loops confirms even lower expansion: in `stage_c_novec`, the CDCL BCP hot path (`_propagate` **`1.258×`**, `_prop_ddt_row` **`1.224×`**, `_prop_b1d_row` **`1.293×`**, `_get_reason_lits` **`1.251×`**, `_ddt_is_unsat` **`1.190×`**) contains **`0` `mul`/`div`, `0` FP, and `0` SIMD instructions**, and `_main` (inlined conflict analysis/decision/GC) averages **`1.389×`** (`0` FP, `0.45%` mul/div, `0.15%` SIMD); in `scan_best_cores_novec`, the inner 16-bit hash probe loop executes only `eor`/`and`/`lsr`/`ldr`/`cmp`/`b` (with `% 9` / `/= 9` triggered only on `~1/2^{14}` 30-bit matches). All dynamic hot loops lie well below `1.5×`, making **`2.0×`** strictly conservative.
- **Complete attempt & prototype-tuning accounting (`D_dev = 250B`):** `stage_c_novec` deterministically runs all 5 attempts (`att = 0..4`, `confl_cap = 100,000`, `n_strict = 43`, `min_dim_v = 46`) inside ONE single measured process; **100% of all 4 failed attempts plus the succeeding attempt 4 plus GF(2) extraction + 50/50 Keccak verification** are captured in the verbatim `282,485,646,772` retired-instruction count. On top of that, **`D_dev = 250,000,000,000`** retired instructions (`250B × 2 = 500B` primitives = `369,003,690.04` comps, equivalent to `> 4.2` full `100k`-conflict Stage C attempts) conservatively charges all prototype `n_strict` calibration (`n_strict = 0, 15, 35, 40, 42`) and solver-heuristic tuning runs executed while developing `stage_c_lowmem.c`.

| Item | Verbatim Measured Retired ARM64 Insts (Appendix D) | Padded + **`2×` ISA Translation** (Primitives) | Target-Compressions ($C=1355$) |
| --- | ---: | ---: | ---: |
| **Stage P** (`scan_best_cores_novec`, Appendix A) | `11,930,184,781` | `12B × 2` = **`24,000,000,000`** | `17,712,177.12` (`2^24.0782`) |
| **Stage C** (`stage_c_novec`, all 5 att + C3, Appendix B) | `282,485,646,772` | `283B × 2` = **`566,000,000,000`** | `417,712,177.12` (`2^28.6379`) |
| **Aux `test_core28_r34`** (Appendix C) | `3,403,132,387` (`4M` 2-round pairs; `3.185×` PMU!) | Charged directly as `4,000,000 × 2` full 5-round comps | `8,000,000.00` (`2^22.9316`) |
| **Dev / Prototype Tuning** (`D_dev`) | Prototype `n_strict` & heuristic calibration (`250B` insts) | `250B × 2` = **`500,000,000,000`** | `369,003,690.04` (`2^28.4591`) |
| **Preprocessing Total** | `Stage P + Stage C + r34 + D_dev` | `1,090,000,000,000` prims + `8,000,000` comps | **`812,428,044.28`** (`2^29.597665` $\to$ **`29.59767`**) |

### 5.3 Total Time & Complete Sensitivity Table

$$\text{Total Charged Time} = W_{\text{online}} + W_{\text{preproc}} = 113,444,128.24 + 812,428,044.28 = \mathbf{925,872,172.52} \text{ comps } = 2^{29.786238} \implies \text{claimed } \mathbf{29.78624}.$$

**Transparent sensitivities (disclosed, not claimed):**
- **`3×` ISA-to-WordRAM multiplier on Stage P + Stage C + `D_dev`:** `time_log2 = 30.30670`, scalar score `30.30670` (`+0.520` bits vs claimed `29.786240`).
- **`4×` ISA-to-WordRAM multiplier on Stage P + Stage C + `D_dev`:** `time_log2 = 30.68838`, scalar score `30.68838` (`+0.902` bits vs claimed `29.786240`).
- **Charging macOS `dyld`/`libSystem` shared loader pages verbatim (`2,621,440` B = `2,560 KiB` = `2^21.321928` B instead of `1.00 MiB` WordRAM memory):** scalar score `31.10817` (`+1.322` bits, still `3.01` bits below v2 `34.120613` and `4.81` bits below `#2` `35.918760`).
- **Uncharged evaluation/diagnostic runs (disclosed under `H2-preprocessing-and-memory-ledger`):**
  - *136-coset full-coset pigeonhole certification study (`136 × 2^38` points, `15,428,401,440` comps = `2^33.8449`):* certifies algorithmic success probability (`107/256`) and fixes zero algorithm parameters. If charged as preprocessing, `time_log2 = 33.92895`.
  - *Earlier 64-trial `N = 37` diagnostic pilot (`31/64`, `2,149,579,372` comps = `2^31.0014`):* did not fix $N = 38$ (which follows a priori from $w_2 = 24$ and charged `test_core28_r34`). If charged, `time_log2 = 31.51815`.

---

## 6. Complete Memory Accounting (`<= 1.00 MiB` Across ALL Phases, Code, Stack, `libc` Stdio, & Artifacts)

Under `collision-frontier-v5`, `memory_log2_bytes` bounds `code + nonuniform advice + precomputed data + messages + working state + tables + randomness retained in memory` (plus call stack, `libc` stdio stream buffers, and output/intermediate artifacts) across **every** online and offline phase. All three offline C binaries execute sequentially in non-overlapping processes with **ZERO direct dynamic heap allocation (`malloc`/`calloc`/`realloc`)** (verified via `nm -u` in Appendix D), exact binary section totals from `size -m`, exact worst-case call-stack frames from `clang -Wframe-larger-than=256` + `otool -tv` leaf inspection, and explicit conservative `libc` stdio buffer charges (`4,096` B per active `stdout` / `fopen` stream):

| Phase / Binary | Code + Static `.data`/`.bss` (`size -m`) | Peak Stack (`-Wframe` + leaf/rec) | `libc` Stdio + Output Files | **Exact WordRAM Total** | Verbatim macOS `ru_maxrss` (Delta vs `noop` `1,458,176` B) |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Stage P** (`scan_best_cores_novec`, zero `malloc`) | `479,282` B (`15,353` text + `56` const + `463,873` bss) | `20,096` B (`main 18,944` + `9×128` `_dfs_p45`) | `5,120` B (`4,096` stdio + `1,024` out) | **`504,498` B (`492.7 KiB`)** | `1,966,080` B (`+507,904` B = `+496 KiB`) |
| **Stage C** (`stage_c_novec`, zero `malloc`, `0` temp files) | `902,934` B (`75,190` text + `240` const + `827,504` bss) | `67,696` B (`main 32,544` + `build 33,104` + `2,048` leaf) | `30,092` B (`8,192` stdio + `21,900` `.h`) | **`1,000,722` B (`977.3 KiB`)** | `2,424,832` B (`+966,656` B = `+944 KiB`) |
| **Stage R34** (`test_core28_r34`, zero `malloc`) | `1,825` B (`1,785` text + `32` const + `8` data) | `640` B (`main 496` + `keccak 144`) | `4,096` B (`4,096` stdio) | **`6,561` B (`6.4 KiB`)** | `1,474,560` B (`+16,384` B = `+16 KiB`) |
| **Stage E** (online flat-1D looped FES, itemized below) | `16,384` B code + `6,624` B advice + `470,128` B tables/work | `8,192` B | `0` B | **`501,328` B (`489.6 KiB`)** | *(WordRAM online model)* |
| **Worst-case Peak (Stage C w/ 16 KiB Mach-O seg alignment)** | `933,888` B (`__TEXT 81,920` + `__DATA_CONST 16,384` + `__DATA 835,584`) | `67,696` B | `30,092` B | **`1,031,676` B (`1007.5 KiB`)** | `delta_rss = 966,656` B (`944 KiB < 1.00 MiB`) |
| **Claimed Memory Bound (`1.00 MiB`)** | `1,048,576` B (`47,854` B exact / `16,900` B seg headroom!) | — | — | **`memory_log2_bytes = 20.000000`** | **OS `dyld` baseline (`1424 KiB`) excluded per WordRAM** |

**Exact per-array itemization of online Stage E (`501,328` B = `489.6 KiB`):**
- Flat 1D 256-bit FES tables (`9,916` 32-byte words = **`317,312` B**): `f_out[12]` (`384` B), `f_work[12]` (`384` B), `h_out_box/h_work_box/p12_cnt_box` (`96` B), `d_out[240]` (`7,680` B), `d_h_out[20]` (`640` B), `d_start[120]` (`3,840` B), `d_h_start[10]` (`320` B), `d_work[120]` (`3,840` B), `d_h_work[10]` (`320` B), `q_out[4800]` (`153,600` B), `q_h_out[400]` (`12,800` B), `q_blk_out[2400]` (`76,800` B), `q_h_blk_out[200]` (`6,400` B), `q_blk[1200]` (`38,400` B), `q_h[100]` (`3,200` B), `q_in_hi[256]` (`8,192` B), `CTZ256_MASKS[8]` (`256` B), `CTZ20_MASKS[5]` (`160` B).
- Setup / Stage-2 working scratch (**`18,544` B**): `m0[25]` + `basis[38][17]` (`5,368` B), `c0`/`l_vec[38]`/`q_mat[38][38]` (`5,932` B), Stage-2 `ma`/`mb`/Keccak state & coin buffer (`<= 7,244` B).
- Flat-1D Gray & outer offset lookup tables (`GRAY_I[1024]`, `GRAY_D_OFF[1024]`, `GRAY_QH_OFF[1024]`, `GRAY_Q_OFF[1024]`, `OUT_*[5*20]`): `5,320` B byte-packed, priced conservatively as **`134,272` B** (`4,196` full 32-byte words!).
- Plus nonuniform advice (`6,624` B), compact looped Stage E code (`16,384` B), and stack (`8,192` B) = **`501,328` B** (`489.6 KiB`, `< 48%` of `1.00 MiB`).

**macOS `dyld` baseline reconciliation (Appendix D.4):** On macOS ARM64 (16 KiB hardware page size), even a trivial empty C binary `int main(void){return 0;}` (`noop`, 8 bytes of `__text`, 0 bytes of data/bss) incurs verbatim `ru_maxrss = 1,458,176` B (`1424 KiB`) and `peak memory footprint = 1,065,272` B (`1040 KiB`) purely from macOS `dyld` + `libSystem` dynamic loader pages. Because all three offline C binaries have zero direct heap allocation (`nm -u` confirms zero `malloc`/`calloc`/`realloc`/`mmap`) and every stage's exact `size -m` sections + stack + `libc` stdio buffers + output files (`<= 1,000,722` B exact, `<= 1,031,676` B with 16 KiB Mach-O segment alignment) — as well as its verbatim OS `ru_maxrss - ru_maxrss(noop)` delta (`<= 966,656` B = `944 KiB`) and verbatim OS `footprint - footprint(noop)` delta (`<= 884,736` B = `864 KiB`) — lie strictly below `1,048,576` B (`1.00 MiB = 2^{20}` B), **`memory_log2_bytes = 20.000000`** strictly bounds every online and offline phase under `collision-frontier-v5`. Applying `hashsmash-scalar-tm-v1`:
$$\text{normalizedTimeMemoryLog2} = 29.78624 + \max(0, 20.000000 - 20) = \mathbf{29.786240}.$$

---

## 7. Deterministic Pigeonhole Success Proof (`107 / 256 = 41.80%`), Certificates, & Docker Checks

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
We exhaustively scanned all $2^{38}$ points of each of the 136 disjoint cosets $c = 0, \dots, 135$ of our new pure-C `core28_v_lowmem.h` advice (recording exact full-coset $P_{12}(c)$, $P_{24}(c)$, total collisions $K_{\text{coll}}(c)$, and the deterministic minimum-`blk` colliding witness):
- **Certified good cosets:** **`107 / 136`** (`78.68%` of tested cosets) contain $\ge 1$ verified full 256-bit 5-round SHA3-256 collision (**`214` total collisions**, **107 / 107 distinct 256-bit digests**, **107 / 107 byte-verified** by `verifier/keccak.py:sha3_256(..., rounds=5)`).
- **Basis-invariant cap clearance across ALL 136 full cosets:**
  - $\max_{0 \le c < 136} P_{12}(c) = \mathbf{67,131,776} < \texttt{P12\_CAP} = 68{,}000{,}000$ (`+106.0σ` headroom),
  - $\max_{0 \le c < 136} P_{24}(c) = \mathbf{16,669} < \texttt{S2\_CAP} = 20{,}480$ (`+29.8σ` headroom).
- **Conditioned empirical `R3+R4` rate inside $V$:** `214` collisions across `2,227,370` Stage-2 points = $2^{-13.3454}$ (`1 / 10,408`), closely matching `test_core28_r34` ($2^{-13.157}$).
- **Unconditional deterministic pigeonhole lower bound:** Even under the adversarial worst case where **all 120 untested cosets ($c = 136..255$) yield 0 collisions**,
  $$\Pr[\text{success}] \ge \frac{107}{256} = \mathbf{0.41796875} > 0.41 > \mathbf{0.40} > 0.39.$$
  Zero sampling assumptions, zero asymptotic approximations, and zero untested-coset extrapolation are required.

### 7.2 Complete 136-Coset Full-Scan Certification Table (Exact Match to `COSET_TABLE` & `certificates/`)

| Coset | Seed (`uint64`) | Status | `k` | `blk` | `(y, k_in)` | Full `P12(c)` | Full `P24(c)` | Digest Prefix (16 hex) |
| ---: | --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| 0 | `0xbe5d7ecb92823cf3` | COLL | 1 | 349120 | `(744,235)` | 67,116,416 | 16,372 | `4f04cd1a02aa5ce2` |
| 1 | `0x5c94f88511ccb908` | miss | 0 | — | — | 67,114,112 | 16,230 | — |
| 2 | `0xfacc723e9117351d` | COLL | 2 | 839051 | `(899,135)` | 67,097,728 | 16,264 | `a0f0c314341b1f9d` |
| 3 | `0x9903ebf81061b132` | COLL | 3 | 82470 | `(824,101)` | 67,111,296 | 16,204 | `b4b4fcc86fffdd90` |
| 4 | `0x373b65b18fac2d47` | COLL | 1 | 769808 | `(1020,137)` | 67,121,024 | 16,575 | `8f7395c48d30e435` |
| 5 | `0xd572df6b0ef6a95c` | COLL | 1 | 800574 | `(447,217)` | 67,105,664 | 16,516 | `a3834b058f030e69` |
| 6 | `0x73aa59248e412571` | miss | 0 | — | — | 67,112,064 | 16,128 | — |
| 7 | `0x11e1d2de0d8ba186` | COLL | 1 | 136166 | `(514,67)` | 67,111,552 | 16,449 | `ff3e87bdb2d8805b` |
| 8 | `0xb0194c978cd61d9b` | COLL | 3 | 556085 | `(960,4)` | 67,114,112 | 16,390 | `3ed528705c2cc11c` |
| 9 | `0x4e50c6510c2099b0` | COLL | 2 | 359908 | `(18,133)` | 67,122,560 | 16,425 | `b818d0f29f9b7854` |
| 10 | `0xec88400a8b6b15c5` | miss | 0 | — | — | 67,119,744 | 16,454 | — |
| 11 | `0x8abfb9c40ab591da` | miss | 0 | — | — | 67,122,560 | 16,534 | — |
| 12 | `0x28f7337d8a000def` | COLL | 2 | 724747 | `(505,41)` | 67,108,480 | 16,219 | `8e225159cac0195f` |
| 13 | `0xc72ead37094a8a04` | COLL | 1 | 467205 | `(41,154)` | 67,106,432 | 16,321 | `32f74f2ede450ca1` |
| 14 | `0x656626f088950619` | miss | 0 | — | — | 67,105,920 | 16,408 | — |
| 15 | `0x039da0aa07df822e` | COLL | 5 | 247080 | `(132,63)` | 67,106,944 | 16,669 | `2f43ddf217a63982` |
| 16 | `0xa1d51a638729fe43` | COLL | 3 | 498449 | `(971,194)` | 67,118,976 | 16,378 | `d50a8b6839d87498` |
| 17 | `0x400c941d06747a58` | COLL | 2 | 192302 | `(304,28)` | 67,104,640 | 16,415 | `eb5ba167ad0e5322` |
| 18 | `0xde440dd685bef66d` | COLL | 1 | 556835 | `(123,154)` | 67,118,464 | 16,287 | `45c5f7f8b5092a76` |
| 19 | `0x7c7b879005097282` | miss | 0 | — | — | 67,110,784 | 16,505 | — |
| 20 | `0x1ab301498453ee97` | COLL | 4 | 99344 | `(921,222)` | 67,119,232 | 16,447 | `ddb3acd22860489c` |
| 21 | `0xb8ea7b03039e6aac` | COLL | 3 | 103792 | `(505,145)` | 67,112,832 | 16,566 | `30ca4c3205bf9de9` |
| 22 | `0x5721f4bc82e8e6c1` | COLL | 2 | 74635 | `(581,198)` | 67,094,656 | 16,327 | `6ba98b7f51426f62` |
| 23 | `0xf5596e76023362d6` | COLL | 2 | 513127 | `(130,110)` | 67,108,224 | 16,411 | `f623bc644b59bf17` |
| 24 | `0x9390e82f817ddeeb` | miss | 0 | — | — | 67,109,248 | 16,559 | — |
| 25 | `0x31c861e900c85b00` | COLL | 2 | 189212 | `(317,89)` | 67,105,152 | 16,474 | `978473671f6b836d` |
| 26 | `0xcfffdba28012d715` | miss | 0 | — | — | 67,116,160 | 16,564 | — |
| 27 | `0x6e37555bff5d532a` | COLL | 2 | 229350 | `(415,206)` | 67,109,504 | 16,467 | `e2729d8d49bed466` |
| 28 | `0x0c6ecf157ea7cf3f` | miss | 0 | — | — | 67,116,160 | 16,643 | — |
| 29 | `0xaaa648cefdf24b54` | COLL | 3 | 64892 | `(9,67)` | 67,094,400 | 16,231 | `2145820952fce8d1` |
| 30 | `0x48ddc2887d3cc769` | miss | 0 | — | — | 67,103,616 | 16,616 | — |
| 31 | `0xe7153c41fc87437e` | COLL | 1 | 697292 | `(771,92)` | 67,094,144 | 16,298 | `daec89c594b869ef` |
| 32 | `0x854cb5fb7bd1bf93` | COLL | 2 | 350832 | `(1013,179)` | 67,106,688 | 16,493 | `8f2b50d71c01d1f2` |
| 33 | `0x23842fb4fb1c3ba8` | COLL | 2 | 117192 | `(434,109)` | 67,111,040 | 16,354 | `bbef95ce810acbf2` |
| 34 | `0xc1bba96e7a66b7bd` | COLL | 2 | 166365 | `(535,148)` | 67,099,264 | 16,466 | `4cc4bde4f5cec049` |
| 35 | `0x5ff32327f9b133d2` | COLL | 2 | 210540 | `(388,205)` | 67,089,280 | 16,427 | `228b83bb34ff5623` |
| 36 | `0xfe2a9ce178fbafe7` | miss | 0 | — | — | 67,107,200 | 16,369 | — |
| 37 | `0x9c62169af8462bfc` | COLL | 1 | 257695 | `(109,59)` | 67,125,632 | 16,405 | `e7f9bef6246d533d` |
| 38 | `0x3a9990547790a811` | miss | 0 | — | — | 67,113,088 | 16,447 | — |
| 39 | `0xd8d10a0df6db2426` | COLL | 2 | 146813 | `(853,246)` | 67,100,288 | 16,292 | `974c1d8feec5c4a4` |
| 40 | `0x770883c77625a03b` | COLL | 2 | 33783 | `(965,83)` | 67,095,680 | 16,565 | `37018e6787733680` |
| 41 | `0x153ffd80f5701c50` | COLL | 2 | 250143 | `(811,181)` | 67,097,472 | 16,447 | `fcfb1b51da61c036` |
| 42 | `0xb377773a74ba9865` | COLL | 2 | 602148 | `(450,96)` | 67,106,944 | 16,357 | `340d5e8b62a256ad` |
| 43 | `0x51aef0f3f405147a` | COLL | 5 | 302485 | `(336,191)` | 67,101,568 | 16,278 | `ed6eab3748a4bf5d` |
| 44 | `0xefe66aad734f908f` | COLL | 2 | 651621 | `(377,135)` | 67,111,552 | 16,359 | `0c85f1163b65d744` |
| 45 | `0x8e1de466f29a0ca4` | COLL | 2 | 152496 | `(498,160)` | 67,112,576 | 16,430 | `f4bac3cb1919630f` |
| 46 | `0x2c555e2071e488b9` | COLL | 4 | 136543 | `(491,98)` | 67,103,872 | 16,462 | `f5ab08e5c3c0ddee` |
| 47 | `0xca8cd7d9f12f04ce` | COLL | 2 | 202830 | `(836,168)` | 67,116,160 | 16,293 | `9572b618f03391e1` |
| 48 | `0x68c45193707980e3` | COLL | 1 | 226456 | `(635,201)` | 67,114,112 | 16,485 | `9aeb11de7a630ba3` |
| 49 | `0x06fbcb4cefc3fcf8` | COLL | 1 | 310741 | `(990,149)` | 67,099,264 | 16,391 | `af0f3913d0de1ebd` |
| 50 | `0xa53345066f0e790d` | COLL | 3 | 410081 | `(923,80)` | 67,120,768 | 16,248 | `4a8f7761bbfbb4dd` |
| 51 | `0x436abebfee58f522` | COLL | 1 | 252516 | `(445,28)` | 67,105,408 | 16,440 | `57471952e85360f3` |
| 52 | `0xe1a238796da37137` | COLL | 1 | 623902 | `(394,21)` | 67,115,904 | 16,206 | `fcac99140a46a04e` |
| 53 | `0x7fd9b232eceded4c` | COLL | 2 | 119772 | `(487,202)` | 67,123,840 | 16,464 | `211673a7e06d924c` |
| 54 | `0x1e112bec6c386961` | COLL | 1 | 555409 | `(659,227)` | 67,107,200 | 16,264 | `fcb659a6940c32e0` |
| 55 | `0xbc48a5a5eb82e576` | COLL | 3 | 173661 | `(468,119)` | 67,110,016 | 16,464 | `ecf6aaeeb20da1af` |
| 56 | `0x5a801f5f6acd618b` | COLL | 2 | 496651 | `(35,76)` | 67,108,992 | 16,171 | `bade3d25607cf8db` |
| 57 | `0xf8b79918ea17dda0` | COLL | 3 | 235159 | `(790,46)` | 67,100,800 | 16,516 | `4e926d626f2dca12` |
| 58 | `0x96ef12d2696259b5` | COLL | 1 | 1034682 | `(590,231)` | 67,107,712 | 16,164 | `fadcfb0fb761a864` |
| 59 | `0x35268c8be8acd5ca` | COLL | 1 | 335368 | `(367,42)` | 67,123,584 | 16,450 | `2c412973b743772a` |
| 60 | `0xd35e064567f751df` | COLL | 2 | 295270 | `(657,47)` | 67,092,352 | 16,662 | `f3bdb2c441e73067` |
| 61 | `0x71957ffee741cdf4` | COLL | 1 | 568432 | `(710,188)` | 67,113,088 | 16,195 | `45cdf2c59e320626` |
| 62 | `0x0fccf9b8668c4a09` | COLL | 3 | 270543 | `(47,80)` | 67,108,992 | 16,256 | `db481bc08479703f` |
| 63 | `0xae047371e5d6c61e` | miss | 0 | — | — | 67,110,784 | 16,576 | — |
| 64 | `0x4c3bed2b65214233` | COLL | 3 | 407624 | `(224,12)` | 67,110,784 | 16,346 | `44db63ece8546c25` |
| 65 | `0xea7366e4e46bbe48` | COLL | 1 | 233937 | `(174,186)` | 67,103,104 | 16,355 | `ac5eec815c671372` |
| 66 | `0x88aae09e63b63a5d` | miss | 0 | — | — | 67,117,696 | 16,437 | — |
| 67 | `0x26e25a57e300b672` | COLL | 2 | 341952 | `(998,22)` | 67,089,536 | 16,298 | `a1b40f876055e878` |
| 68 | `0xc519d411624b3287` | COLL | 3 | 332954 | `(853,216)` | 67,101,568 | 16,621 | `80f15466a1ea454d` |
| 69 | `0x63514dcae195ae9c` | COLL | 1 | 588487 | `(928,253)` | 67,107,456 | 16,193 | `be9017285385cb1b` |
| 70 | `0x0188c78460e02ab1` | miss | 0 | — | — | 67,091,584 | 16,316 | — |
| 71 | `0x9fc0413de02aa6c6` | COLL | 1 | 490943 | `(766,63)` | 67,121,536 | 16,474 | `420c7bf8afad472d` |
| 72 | `0x3df7baf75f7522db` | COLL | 4 | 10141 | `(754,20)` | 67,111,808 | 16,472 | `661254a94dc4642a` |
| 73 | `0xdc2f34b0debf9ef0` | COLL | 2 | 119160 | `(261,22)` | 67,111,296 | 16,265 | `eccb5c7c6cf5cfc1` |
| 74 | `0x7a66ae6a5e0a1b05` | COLL | 2 | 128299 | `(174,42)` | 67,113,856 | 16,346 | `0143e219f990b587` |
| 75 | `0x189e2823dd54971a` | miss | 0 | — | — | 67,108,224 | 16,457 | — |
| 76 | `0xb6d5a1dd5c9f132f` | COLL | 2 | 250351 | `(761,102)` | 67,124,608 | 16,185 | `29b3d16723a25ece` |
| 77 | `0x550d1b96dbe98f44` | COLL | 3 | 327430 | `(995,229)` | 67,114,112 | 16,326 | `2a42ac7dd005a42b` |
| 78 | `0xf34495505b340b59` | COLL | 2 | 87835 | `(437,135)` | 67,111,808 | 16,216 | `20f861c5228b06d2` |
| 79 | `0x917c0f09da7e876e` | COLL | 1 | 159039 | `(795,72)` | 67,105,408 | 16,265 | `e98a8c127f52a873` |
| 80 | `0x2fb388c359c90383` | COLL | 1 | 1032775 | `(81,182)` | 67,112,064 | 16,514 | `95496449a7d50b6b` |
| 81 | `0xcdeb027cd9137f98` | COLL | 1 | 427000 | `(315,160)` | 67,124,608 | 16,452 | `4409cec45aad5ef8` |
| 82 | `0x6c227c36585dfbad` | COLL | 3 | 157267 | `(198,20)` | 67,102,848 | 16,364 | `c3bf6b4a21ff0e0f` |
| 83 | `0x0a59f5efd7a877c2` | COLL | 2 | 482169 | `(4,175)` | 67,118,464 | 16,407 | `25d23f915a819bea` |
| 84 | `0xa8916fa956f2f3d7` | COLL | 1 | 975300 | `(99,81)` | 67,114,880 | 16,437 | `9783b863f7059944` |
| 85 | `0x46c8e962d63d6fec` | COLL | 1 | 523613 | `(353,229)` | 67,123,584 | 16,349 | `ec097836464c562c` |
| 86 | `0xe500631c5587ec01` | COLL | 1 | 607176 | `(880,38)` | 67,112,320 | 16,303 | `7fec4fdf3eb60a00` |
| 87 | `0x8337dcd5d4d26816` | COLL | 1 | 94151 | `(552,2)` | 67,120,512 | 16,342 | `c5e029e4c6410f46` |
| 88 | `0x216f568f541ce42b` | miss | 0 | — | — | 67,125,120 | 16,351 | — |
| 89 | `0xbfa6d048d3676040` | COLL | 4 | 134599 | `(868,248)` | 67,117,184 | 16,399 | `d76544703dfdf27b` |
| 90 | `0x5dde4a0252b1dc55` | COLL | 2 | 311956 | `(874,37)` | 67,106,432 | 16,431 | `a46558286c37a998` |
| 91 | `0xfc15c3bbd1fc586a` | COLL | 2 | 815840 | `(4,158)` | 67,107,712 | 16,449 | `7761019c229df95c` |
| 92 | `0x9a4d3d755146d47f` | COLL | 1 | 707774 | `(18,244)` | 67,105,920 | 16,311 | `d54a45d4ac253f51` |
| 93 | `0x3884b72ed0915094` | COLL | 1 | 312734 | `(866,23)` | 67,108,992 | 16,113 | `0ebcd5d387f439db` |
| 94 | `0xd6bc30e84fdbcca9` | COLL | 3 | 123264 | `(467,115)` | 67,088,768 | 16,267 | `5c4589ccfae46edd` |
| 95 | `0x74f3aaa1cf2648be` | miss | 0 | — | — | 67,104,128 | 16,226 | — |
| 96 | `0x132b245b4e70c4d3` | COLL | 4 | 68500 | `(222,89)` | 67,110,272 | 16,563 | `6c1b7b6746e11d5a` |
| 97 | `0xb1629e14cdbb40e8` | miss | 0 | — | — | 67,106,688 | 16,314 | — |
| 98 | `0x4f9a17ce4d05bcfd` | COLL | 2 | 179821 | `(849,19)` | 67,103,872 | 16,411 | `43b68771138b7d3a` |
| 99 | `0xedd19187cc503912` | COLL | 1 | 418274 | `(1001,70)` | 67,108,992 | 16,160 | `d4e04d218876b6cc` |
| 100 | `0x8c090b414b9ab527` | COLL | 3 | 307707 | `(35,189)` | 67,121,024 | 16,249 | `69a02154046abbb1` |
| 101 | `0x2a4084facae5313c` | miss | 0 | — | — | 67,106,944 | 16,384 | — |
| 102 | `0xc877feb44a2fad51` | miss | 0 | — | — | 67,111,552 | 16,136 | — |
| 103 | `0x66af786dc97a2966` | COLL | 1 | 274510 | `(669,114)` | 67,131,776 | 16,254 | `2d31d5c756f591e5` |
| 104 | `0x04e6f22748c4a57b` | miss | 0 | — | — | 67,111,296 | 16,516 | — |
| 105 | `0xa31e6be0c80f2190` | COLL | 2 | 749879 | `(803,132)` | 67,111,296 | 16,524 | `93d8e75a14d781ed` |
| 106 | `0x4155e59a47599da5` | COLL | 2 | 423128 | `(28,214)` | 67,108,736 | 16,527 | `58ba0de1927810a4` |
| 107 | `0xdf8d5f53c6a419ba` | COLL | 3 | 278796 | `(699,35)` | 67,120,512 | 16,181 | `95f798400c1f60c4` |
| 108 | `0x7dc4d90d45ee95cf` | COLL | 2 | 507786 | `(224,165)` | 67,124,096 | 16,225 | `ec67ee25d7c0a37b` |
| 109 | `0x1bfc52c6c53911e4` | COLL | 1 | 985581 | `(703,31)` | 67,101,312 | 15,992 | `c571b693226007a9` |
| 110 | `0xba33cc8044838df9` | miss | 0 | — | — | 67,097,984 | 16,338 | — |
| 111 | `0x586b4639c3ce0a0e` | COLL | 2 | 244789 | `(603,93)` | 67,098,752 | 16,368 | `44f501f2f8e87621` |
| 112 | `0xf6a2bff343188623` | COLL | 3 | 73620 | `(906,185)` | 67,104,640 | 16,384 | `abcf669ccd7c28a6` |
| 113 | `0x94da39acc2630238` | COLL | 1 | 1033636 | `(73,136)` | 67,100,288 | 16,337 | `192e8d06ba6abe2f` |
| 114 | `0x3311b36641ad7e4d` | COLL | 5 | 360726 | `(543,134)` | 67,093,376 | 16,351 | `ed5ec3f781f62b79` |
| 115 | `0xd1492d1fc0f7fa62` | miss | 0 | — | — | 67,102,336 | 16,394 | — |
| 116 | `0x6f80a6d940427677` | COLL | 3 | 165304 | `(28,159)` | 67,129,984 | 16,631 | `16cc8d493b99901c` |
| 117 | `0x0db82092bf8cf28c` | COLL | 1 | 725216 | `(39,113)` | 67,097,728 | 16,259 | `b388b738d0f0955c` |
| 118 | `0xabef9a4c3ed76ea1` | miss | 0 | — | — | 67,111,552 | 16,461 | — |
| 119 | `0x4a271405be21eab6` | COLL | 3 | 452449 | `(935,1)` | 67,093,632 | 16,382 | `dc02f12c45d942df` |
| 120 | `0xe85e8dbf3d6c66cb` | COLL | 1 | 572660 | `(903,213)` | 67,090,048 | 16,586 | `1aaf292ace7b45f4` |
| 121 | `0x86960778bcb6e2e0` | COLL | 5 | 17658 | `(14,182)` | 67,100,032 | 16,177 | `3282a1020e258268` |
| 122 | `0x24cd81323c015ef5` | COLL | 1 | 662206 | `(837,238)` | 67,097,984 | 16,245 | `a0932f05e70dfe1e` |
| 123 | `0xc304faebbb4bdb0a` | miss | 0 | — | — | 67,098,752 | 16,350 | — |
| 124 | `0x613c74a53a96571f` | COLL | 3 | 18954 | `(981,11)` | 67,099,520 | 16,302 | `134ae2708210da19` |
| 125 | `0xff73ee5eb9e0d334` | COLL | 1 | 3454 | `(778,4)` | 67,090,304 | 16,428 | `73a99fd82b44f947` |
| 126 | `0x9dab6818392b4f49` | COLL | 1 | 239167 | `(380,101)` | 67,104,384 | 16,463 | `ef9f5fb3ec304688` |
| 127 | `0x3be2e1d1b875cb5e` | COLL | 1 | 452715 | `(595,20)` | 67,115,136 | 16,354 | `8cdbab6816aa592c` |
| 128 | `0xda1a5b8b37c04773` | COLL | 1 | 694980 | `(395,223)` | 67,112,064 | 16,347 | `4a7ceba961d9a79c` |
| 129 | `0x7851d544b70ac388` | miss | 0 | — | — | 67,103,616 | 16,449 | — |
| 130 | `0x16894efe36553f9d` | COLL | 1 | 112317 | `(518,20)` | 67,110,784 | 16,306 | `782adebd1b0f1c98` |
| 131 | `0xb4c0c8b7b59fbbb2` | COLL | 1 | 257289 | `(150,195)` | 67,113,088 | 16,506 | `d920db2dae928a33` |
| 132 | `0x52f8427134ea37c7` | COLL | 2 | 109958 | `(94,101)` | 67,114,368 | 16,445 | `133011de3de1703b` |
| 133 | `0xf12fbc2ab434b3dc` | miss | 0 | — | — | 67,095,936 | 16,312 | — |
| 134 | `0x8f6735e4337f2ff1` | COLL | 1 | 564850 | `(769,34)` | 67,123,840 | 16,369 | `2318bdc2a1eb2f48` |
| 135 | `0x2d9eaf9db2c9ac06` | miss | 0 | — | — | 67,099,776 | 16,361 | — |

### 7.3 Verified Binary Certificates (`certificates/manifest.json`)

The first 16 distinct pigeonhole-certified colliding cosets (`c = 0, 2, 3, 4, 5, 7, 8, 9, 12, 13, 15, 16, 17, 18, 20, 21`) are packaged as raw 135-byte binary files (`certificates/core28-coset-XXX-{a,b}.bin`) in `certificates/manifest.json` and independently verified by `verifier/certificates.py`.

### 7.4 Organizer-Executed Docker Experiments (`experiments/manifest.json`)

Eight isolated Docker experiments execute in `< 7` seconds total inside the organizer's pinned Python 3.12 container:
- **`r5-stage-pc-check`** (`experiments/r5_stage_pc_check.py`): independently rebuilds the 5-bit $\chi$ DDT and $320 \times 320$ `T_inv` from scratch; verifies `CORE #28`'s 10-bit CP-kernel, `run_p45pos` (`w3 = 19, w4 = 0`), `w2 = 24`, shift-0 MitM 30-bit zero-block key cancellation, `D_2` zero on `53/64` slices (`11` active), `L_2(A^(2)) == B^(2)`, `act_rows = 59`, `hw = 114`, `min_w1 = 127`; exhaustively checks the Homogeneous-$V$ Theorem across all $32 \times 32$ `(d, b)` for both rate/cap masks; re-derives all 24 `R2_EQS`; and checks exact integer cost and $\le 1$ MiB memory sums.
- **`r5-advice-check`** (`experiments/r5.py`): verifies `rank(V) == 46`, 135-byte FIPS 202 padding/capacity, exact $320 \times 32$ `R2_EQS` equivalence, Round-0 differential invariance across all 46 basis vectors, Round-0 affine propagation across 16 organizer-seeded basis pairs, and exact 2-round `Keccak-f[1600]` hits to `A^(2), B^(2)` on all 46 basis vectors + 16 organizer-seeded random combinations.
- **`r5-counted-fes`** (`experiments/r5.py`): runs flat-1D zero-register `WordRAM` on 2 organizer-seeded trials, verifying 16 consecutive outer Gray transitions from `b_step = 0` plus the global worst-case outer Gray step `b_step = (1 << 7) | (1 << 15) = 32896` (`1110 <= 1130` ops/step), one complete flat-1D compact looped 1,024-step block (`138,647` exact ops, zero nested-list indexing, zero uncounted `y_gray`), packed-$H$ Stage 1b (`<= 104` ops/hit), 20 step snapshots, and exact 3-round `Delta A^(3) == A^(3)` on every `pass24` hit.
- **`r5-pigeonhole-check`** (`experiments/r5.py`): verifies all 136 distinct cosets in `COSET_TABLE`, 107 distinct certified colliding cosets, full-coset invariant cap headroom (`max_full_pass12 < 68,000,000`, `max_full_pass24 < 20,480`), and exact pure-integer pigeonhole inequality `107 * 100 >= 41 * 256` (`>= 40 * 256`).
- **`r5-replay-0` .. `r5-replay-3`** (`experiments/r5.py`): partition all **107** certified colliding cosets into 4 strata (`27, 27, 27, 26`), randomly pick one per stratum from the organizer seed, reconstruct `(M0, basis[0..37])`, run the compact looped 1,024-step block at `blk`, and return the live distinct 135-byte 5-round SHA3-256 collision (`event: full-collision`).

---

## 8. Declared Heuristics, Limitations & Attribution

### 8.1 `H1-pigeonhole-coset-certification` (Score-Critical)
- **Statement:** Under fresh independent algorithmic coins selecting a uniform coset $c \in \{0..255\}$ and arbitrary affine offset/basis mixing inside our fixed 46-dimensional subspace $V$ of `CORE #28` (emitted by freestanding pure-C `stage_c_lowmem.c`), the submitted $N = 38$ compact looped online algorithm (`P12_CAP = 68,000,000`, `S2_CAP = 20,480`) outputs a valid 135-byte 5-round SHA3-256 collision with deterministic probability $p \ge 107/256 = 0.41796875 > 0.40 \ge 0.39$.
- **Evidence:** Complete 136-coset full-scan certification table (Section 7.2; `107/136` colliding cosets, `107/107` `verifier/keccak.py`-verified distinct 256-bit digests, `max_full_pass12 = 67,131,776 < 68,000,000`, `max_full_pass24 = 16,669 < 20,480`), 16 binary collision certificates in `certificates/`, and organizer Docker experiments `r5-advice-check`, `r5-counted-fes`, `r5-pigeonhole-check`, and `r5-replay-0..3` (re-deriving live collisions across all 107 cosets).
- **Limitations:** The 136 full $2^{38}$-point coset scans were executed off-container by our native C certifier (`r5_smash_v3_pigeonhole`); the organizer's 20 s Docker sandbox independently verifies 16 binary certificates, checks the full 136-coset invariant table, and live-replays 4 seed-picked collisions across all 107 cosets at their logged `blk` rather than re-running all $136 \times 2^{38}$ points in Python.

### 8.2 `H2-preprocessing-and-memory-ledger` (Score-Critical)
- **Statement:** The charged preprocessing ledger (`812,428,044.28` compressions = `2^29.597665`, claimed `29.59767`) conservatively bounds every offline phase required to discover `CORE #28` (Stage P `scan_best_cores_lowmem.c`), construct the 6.5 KiB Homogeneous-$V$ advice (freestanding zero-`malloc` Stage C `stage_c_lowmem.c`, all 5 attempts + GF(2) extraction + 50/50 check), and fix $N = 38$ a priori (`test_core28_r34.c`) plus **`D_dev = 250B` retired instructions** (`500B` primitives) covering prototype `n_strict` calibration and solver-heuristic tuning, applying an explicit **`2×` ISA-to-word-RAM translation factor** to all verbatim scalar-only `-fno-vectorize` PMU retired-instruction measurements; and `memory_log2_bytes = 20.000000` (`1.00 MiB = 1,048,576` B) strictly bounds exact WordRAM memory (code + `.data`/`.bss` + stack + `libc` stdio buffers + output files, zero direct `malloc`) across every online and offline phase (`<= 1,000,722` B exact, `<= 1,031,676` B even with 16 KiB Mach-O segment alignment; online Stage E `<= 501,328` B).
- **Evidence:** Full zero-dependency C99 source programs (Stage P `scan_best_cores_lowmem.c`, Appendix A; freestanding Gate-Native CDCL + GF(2) Stage C `stage_c_lowmem.c`, Appendix B; `test_core28_r34.c`, Appendix C); verbatim `/usr/bin/time -l` PMU/RSS logs (including macOS `noop` baseline), `size -m`, `-Wframe-larger-than=256`, zero-`malloc` `nm -u`, SHA-256 digests, and scalar-only static + per-function hot-loop `otool -tv` ARM64 opcode histograms (`1.701×` Stage P, `1.595×` Stage C, BCP hot loops `1.19×–1.29×`, all `< 2.0×`) in Appendix D; plus organizer Docker checks `r5-stage-pc-check` and `r5-counted-fes`.
- **Limitations:** Stage P and Stage C instruction/RSS logs were measured via host `/usr/bin/time -l` on Apple Silicon ARM64 rather than executed inside the Python `WordRAM` interpreter (which runs in Docker for Stage E). Section 5.3 discloses exact sensitivities for `3×` (`30.30670`) and `4×` (`30.68838`) ISA multipliers, for charging macOS `dyld` loader pages verbatim (`2,621,440` B = `2,560 KiB` -> scalar `31.10817`), and for charging the uncharged 136-coset certification or earlier `N = 37` pilot.

### 8.3 Attribution & References
- **Published literature:** Guo, Liao, Liu, Wang (EUROCRYPT 2020), *Practical Collision Attacks against Round-Reduced SHA-3*, for the 5-round Keccak CP-kernel / algebraic-connector collision paradigm; Bouillaguet et al. (CHES 2010), *Fast Exhaustive Search for Polynomial Systems in $\mathbb{F}_2$*, for Gray-code degree-2 FES; Audemard & Simon (IJCAI 2009) / Biere (Kissat/Glucose) for LBD clause reduction and focused/stable CDCL restarts.
- **Independent implementation:** All code (`scan_best_cores_lowmem.c`, `stage_c_lowmem.c`, `test_core28_r34.c`, `experiments/r5.py`, `experiments/r5_stage_pc_check.py`), the `CORE #28` pure-C 1-shot Homogeneous-$V$ advice, the compact looped packed-$H$ Stage E formulation, and all 107 certified colliding cosets were built independently from scratch (`--no-dependencies`).

---

## Appendix A. Verbatim Stage P Source (`scan_best_cores_lowmem.c`, SHA-256 `5664707148ce90c072da945353de1da94a256800cbdf29cb7447ced1008f6907`)

```c
// scan_best_cores_lowmem.c — Zero-malloc, < 450 KiB RAM, O(1)-hash Stage P core scanner
// Scans ALL 796 kept 10-bit A^(3) CP-kernel cores across all 6 spaced zero-block shifts
// (z0 = 0,2,4,6,8,10) using a fixed 359 KiB 16-bit chained hash table (zero qsort, zero malloc)
// to find the globally sparsest A^(2) (CORE #28: min_w1=127, act_rows=59, D2_sl=11/64, w2=24).
#include <stdint.h>
#include <stdio.h>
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
static uint8_t PI_INV_X[25], PI_INV_Y[25];
static inline uint64_t rol64(uint64_t x, int r) { r &= 63; return r ? ((x << r) | (x >> (64 - r))) : x; }

static int8_t CHI_WT[32], VL002_WT[32], MIN_W1_ROW[32];
static uint8_t CHI_OUTS[32][16], CHI_OUT_CNT[32];
static uint8_t PRE[32][16], PRE_CNT[32];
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
            PI_INV_X[p] = (uint8_t)x;
            PI_INV_Y[p] = (uint8_t)y;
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
                if (w < MIN_W1_ROW[dout]) MIN_W1_ROW[dout] = (int8_t)w;
            }
        }
        CHI_OUT_CNT[din] = (uint8_t)n;
        CHI_WT[din] = (int8_t)w;
        int dcnt = cnt[0] + cnt[16];
        VL002_WT[din] = dcnt > 0 ? (int8_t)(5 - __builtin_ctz(dcnt)) : -1;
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

typedef struct { uint8_t x, y1, y2, p1, p2, r1, r2, dr; } Edge;
static Edge E[100];
static uint8_t PAIR_OK[25][25];
typedef struct { uint8_t pts[10][3]; uint8_t w3, w4; } Core;
static Core kept10[1000];
static int nk10 = 0;

// 16-bit chained hash table for 9^5 = 59,049 MitM entries: 367,268 bytes (~359 KiB) total!
#define HALF_N 59049
static uint16_t ht_head[65536];
static uint16_t ht_next[HALF_N];
static uint16_t ht_hi[HALF_N];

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
        E[ne++] = (Edge){(uint8_t)x,(uint8_t)y1,(uint8_t)y2,(uint8_t)p1,(uint8_t)p2,(uint8_t)r1,(uint8_t)r2,(uint8_t)((r2-r1+64)&63)};
        E[ne++] = (Edge){(uint8_t)x,(uint8_t)y2,(uint8_t)y1,(uint8_t)p2,(uint8_t)p1,(uint8_t)r2,(uint8_t)r1,(uint8_t)((r1-r2+64)&63)};
    }
    for (int p=0;p<25;p++) for (int q=0;q<25;q++) {
        if (p/5 == q/5) continue;
        for (int i=0;i<CHI_OUT_CNT[1<<(p%5)];i++) for (int j=0;j<CHI_OUT_CNT[1<<(q%5)];j++)
            if (CHI_OUTS[1<<(p%5)][i] == CHI_OUTS[1<<(q%5)][j] && CHI_OUTS[1<<(p%5)][i]) PAIR_OK[p][q] = 1;
    }
    uint8_t adj[100][100], nadj[100] = {0};
    for (int i=0;i<ne;i++) for (int j=0;j<ne;j++)
        if ((i/2) != (j/2) && PAIR_OK[E[i].p2][E[j].p1]) adj[i][nadj[i]++] = (uint8_t)j;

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
                    uint32_t b3_sl[64]={0}; uint8_t pts[10][3];
                    for (int t=0;t<5;t++) {
                        pts[2*t][0]=E[es[t]].x; pts[2*t][1]=E[es[t]].y1; pts[2*t][2]=(uint8_t)az[t];
                        pts[2*t+1][0]=E[es[t]].x; pts[2*t+1][1]=E[es[t]].y2; pts[2*t+1][2]=(uint8_t)az[t];
                        b3_sl[(az[t]+E[es[t]].r1)&63] ^= (1u<<E[es[t]].p1);
                        b3_sl[(az[t]+E[es[t]].r2)&63] ^= (1u<<E[es[t]].p2);
                    }
                    int dup=0; for(int i=0;i<10;i++) for(int j=i+1;j<10;j++) if(pts[i][1]==pts[j][1]&&pts[i][2]==pts[j][2]) dup=1;
                    if (dup) continue;
                    int w3=0, w4=run_p45pos(b3_sl, &w3);
                    if (w4 >= 0 && nk10 < 1000) {
                        memcpy(kept10[nk10].pts, pts, sizeof(pts));
                        kept10[nk10].w3=(uint8_t)w3; kept10[nk10].w4=(uint8_t)w4; nk10++;
                    }
                }
            }
        }
    }
    printf("Kept 10-bit cores = %d. Scanning ALL %d cores x 6 shifts (O(1) 359 KiB hash)...\n", nk10, nk10);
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
                for (int s=0;s<6;s++){
                    int z=(base_z[s]+shifts[si])&63;
                    uint32_t m=((c2_opt[i][k][0]>>z)&1)|(((c2_opt[i][k][1]>>z)&1)<<1)|(((c2_opt[i][k][2]>>z)&1)<<2)|(((c2_opt[i][k][3]>>z)&1)<<3)|(((c2_opt[i][k][4]>>z)&1)<<4);
                    key|=(m<<(5*s));
                }
                kopt[i][k]=key;
            }
            memset(ht_head, 0xFF, sizeof(ht_head));
            uint16_t idx = 0;
            for(int a0=0;a0<9;a0++) {
                uint32_t k0 = kopt[0][a0];
                for(int a1=0;a1<9;a1++) {
                    uint32_t k1 = k0 ^ kopt[1][a1];
                    for(int a2=0;a2<9;a2++) {
                        uint32_t k2 = k1 ^ kopt[2][a2];
                        for(int a3=0;a3<9;a3++) {
                            uint32_t k3 = k2 ^ kopt[3][a3];
                            for(int a4=0;a4<9;a4++) {
                                uint32_t key = k3 ^ kopt[4][a4];
                                uint32_t bucket = key & 0xFFFFu;
                                ht_hi[idx] = (uint16_t)(key >> 16);
                                ht_next[idx] = ht_head[bucket];
                                ht_head[bucket] = idx++;
                            }
                        }
                    }
                }
            }
            for(int b0=0;b0<9;b0++) {
                uint32_t k0 = kopt[5][b0];
                for(int b1=0;b1<9;b1++) {
                    uint32_t k1 = k0 ^ kopt[6][b1];
                    for(int b2=0;b2<9;b2++) {
                        uint32_t k2 = k1 ^ kopt[7][b2];
                        for(int b3=0;b3<9;b3++) {
                            uint32_t k3 = k2 ^ kopt[8][b3];
                            for(int b4=0;b4<9;b4++) {
                                uint32_t key = k3 ^ kopt[9][b4];
                                uint16_t hi = (uint16_t)(key >> 16);
                                uint16_t cur = ht_head[key & 0xFFFFu];
                                while (cur != 0xFFFFu) {
                                    if (ht_hi[cur] == hi) {
                                        int ai = cur;
                                        int a4=ai%9;ai/=9;int a3=ai%9;ai/=9;int a2=ai%9;ai/=9;int a1=ai%9;ai/=9;int a0=ai;
                                        uint64_t d[5];
                                        for(int t=0;t<5;t++) d[t]=d2_opt[0][a0][t]^d2_opt[1][a1][t]^d2_opt[2][a2][t]^d2_opt[3][a3][t]^d2_opt[4][a4][t]^
                                                                  d2_opt[5][b0][t]^d2_opt[6][b1][t]^d2_opt[7][b2][t]^d2_opt[8][b3][t]^d2_opt[9][b4][t];
                                        int sl = __builtin_popcountll(d[0]|d[1]|d[2]|d[3]|d[4]);
                                        if (sl <= 11) {
                                            int ks[10] = {a0,a1,a2,a3,a4,b0,b1,b2,b3,b4};
                                            record_hit(ci, c, ks);
                                        }
                                    }
                                    cur = ht_next[cur];
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    for (int i=0;i<n_top;i++) for (int j=i+1;j<n_top;j++)
        if (top_hits[j].min_w1 < top_hits[i].min_w1) { Hit t=top_hits[i]; top_hits[i]=top_hits[j]; top_hits[j]=t; }
    printf("\n=== TOP %d GLOBALLY SPARSEST A^(2) HITS ===\n", n_top);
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

## Appendix B. Verbatim Freestanding Zero-Malloc Stage C Source (`stage_c_lowmem.c`, SHA-256 `5643582f0deef70c99b34e55506cf1ceba0133606a6fc2bdb48fc951ee9e766b`)

```c
// stage_c_lowmem.c — Freestanding, zero-malloc, < 850 KiB RAM pure-C Stage C Solver
// Replaces external Python + Kissat SAT pipelines and temporary files with a single
// self-contained C99 Gate-Native CDCL solver (Glucose EMA restarts, 0.95 VSIDS,
// propagation-preserving chi-diff gates, minimal row-DDT reasons, LBD clause GC)
// + pure-C GF(2) Homogeneous-V extractor!
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// ===================== Keccak-f[1600] Constants & Helpers =====================
static const uint64_t RC[5] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808aULL,
    0x8000000080008000ULL, 0x000000000000808bULL
};
static const int RHO[25] = {
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14
};
static inline int pi_x(int x, int y) { (void)x; return y; }
static inline int pi_y(int x, int y) { return (2*x + 3*y) % 5; }
static uint8_t PI_INV_X[25], PI_INV_Y[25];
static inline uint64_t rol64(uint64_t x, int r) { r &= 63; return r ? ((x << r) | (x >> (64 - r))) : x; }

static uint8_t CHI5[32];
static uint32_t DDT_MASK[32];
static uint8_t CHI_WT[32];
static uint8_t MIN_W1_ROW[32];
static uint8_t PRE[32][16], PRE_CNT[32];
static uint8_t CAP_U_DIM[32], CAP_U_VECS[32][2];
static uint8_t RATE_U_DIM[32], RATE_U_VECS[32][2];

static int chi5_fn(int a) {
    int out = 0;
    for (int x = 0; x < 5; x++) {
        int b0 = (a >> x) & 1, b1 = (a >> ((x+1)%5)) & 1, b2 = (a >> ((x+2)%5)) & 1;
        out |= (b0 ^ ((1 ^ b1) & b2)) << x;
    }
    return out;
}

static void apply_L_state(const uint64_t in[25], uint64_t out[25]) {
    uint64_t C[5], D[5];
    for (int x = 0; x < 5; x++) C[x] = in[x] ^ in[x+5] ^ in[x+10] ^ in[x+15] ^ in[x+20];
    for (int x = 0; x < 5; x++) D[x] = C[(x+4)%5] ^ rol64(C[(x+1)%5], 1);
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int xp = pi_x(x, y), yp = pi_y(x, y);
            out[xp + 5*yp] = rol64(in[x + 5*y] ^ D[x], RHO[x + 5*y]);
        }
}

static void keccak_p(const uint64_t in[25], uint64_t out[25], int rounds) {
    uint64_t st[25], B[25];
    memcpy(st, in, 25 * sizeof(uint64_t));
    for (int r = 0; r < rounds; r++) {
        apply_L_state(st, B);
        for (int y = 0; y < 5; y++)
            for (int x = 0; x < 5; x++)
                st[x + 5*y] = B[x + 5*y] ^ ((~B[((x+1)%5) + 5*y]) & B[((x+2)%5) + 5*y]);
        st[0] ^= RC[r];
    }
    memcpy(out, st, 25 * sizeof(uint64_t));
}

static void compute_max_U(int d, int free_mask, uint8_t *dim_out, uint8_t vecs_out[2]) {
    int valid[32], nv = 0;
    for (int u = 1; u < 32; u++) {
        if (u & ~free_mask) continue;
        int ok = 1;
        for (int x = 0; x < 5; x++) {
            int x1 = (x+1)%5, x2 = (x+2)%5;
            if ((((d>>x1)&1)&((u>>x2)&1)) ^ (((u>>x1)&1)&((d>>x2)&1))) { ok = 0; break; }
        }
        if (ok) valid[nv++] = u;
    }
    for (int i = 0; i < nv; i++) {
        for (int j = i + 1; j < nv; j++) {
            int u1 = valid[i], u2 = valid[j], ok = 1;
            for (int x = 0; x < 5; x++) {
                int x1 = (x+1)%5, x2 = (x+2)%5;
                if ((((u1>>x1)&1)&((u2>>x2)&1)) ^ (((u2>>x1)&1)&((u1>>x2)&1))) { ok = 0; break; }
            }
            if (ok) {
                int u3 = u1 ^ u2, has3 = 0;
                for (int k = 0; k < nv; k++) if (valid[k] == u3) { has3 = 1; break; }
                if (has3) { *dim_out = 2; vecs_out[0] = (uint8_t)u1; vecs_out[1] = (uint8_t)u2; return; }
            }
        }
    }
    if (nv > 0) { *dim_out = 1; vecs_out[0] = (uint8_t)valid[0]; vecs_out[1] = 0; return; }
    *dim_out = 0; vecs_out[0] = vecs_out[1] = 0;
}

static int chi_trans_eqs(int din, int dout, uint8_t m5_out[5], uint8_t r5_out[5]) {
    int sols[32], ns = 0;
    for (int x = 0; x < 32; x++) if ((CHI5[x] ^ CHI5[x ^ din]) == dout) sols[ns++] = x;
    int x0 = sols[0];
    int piv_m[5] = {0}, piv_r[5] = {0}, has_piv[5] = {0};
    int neq = 0;
    for (int m = 1; m < 32; m++) {
        int ok = 1;
        for (int i = 0; i < ns; i++) if (__builtin_popcount(m & (sols[i] ^ x0)) & 1) { ok = 0; break; }
        if (!ok) continue;
        int r = __builtin_popcount(m & x0) & 1;
        int mm = m, rr = r;
        while (mm) {
            int p = __builtin_ctz(mm);
            if (has_piv[p]) { mm ^= piv_m[p]; rr ^= piv_r[p]; }
            else { has_piv[p] = 1; piv_m[p] = mm; piv_r[p] = rr; m5_out[neq] = (uint8_t)m; r5_out[neq] = (uint8_t)r; neq++; break; }
        }
    }
    return neq;
}

static uint64_t CORE_A2[25], CORE_B2[25], CORE_A3[25];
static const int A3_PTS[10][3] = {
    {0,0,0},{0,4,0},{2,4,21},{2,2,21},{0,2,61},
    {0,3,61},{3,3,17},{3,1,17},{2,1,2},{2,0,2}
};
static const int A3_KS[10] = {0,3,1,0,0,0,0,0,3,0};
static uint8_t ACT_S[5][64];

static void init_tables_and_core28(void) {
    for (int x = 0; x < 5; x++)
        for (int y = 0; y < 5; y++) {
            int p = pi_x(x, y) + 5 * pi_y(x, y);
            PI_INV_X[p] = (uint8_t)x; PI_INV_Y[p] = (uint8_t)y;
        }
    for (int v = 0; v < 32; v++) CHI5[v] = (uint8_t)chi5_fn(v);
    for (int i = 0; i < 32; i++) MIN_W1_ROW[i] = 99;
    for (int din = 0; din < 32; din++) {
        int cnt[32] = {0};
        for (int v = 0; v < 32; v++) cnt[CHI5[v] ^ CHI5[v ^ din]]++;
        uint32_t mask = 0; int w = 0;
        for (int dout = 0; dout < 32; dout++) {
            if (cnt[dout] > 0) {
                mask |= (1u << dout);
                w = 5 - __builtin_ctz(cnt[dout]);
                PRE[dout][PRE_CNT[dout]++] = (uint8_t)din;
                if (w < MIN_W1_ROW[dout]) MIN_W1_ROW[dout] = (uint8_t)w;
            }
        }
        DDT_MASK[din] = mask;
        CHI_WT[din] = (uint8_t)w;
        compute_max_U(din, 0x07, &CAP_U_DIM[din], CAP_U_VECS[din]);
        compute_max_U(din, 0x0F, &RATE_U_DIM[din], RATE_U_VECS[din]);
    }
    uint64_t mat[320][10];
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
        int cw = col >> 6, cb = col & 63, piv = -1;
        for (int r = col; r < 320; r++) if ((mat[r][cw] >> cb) & 1) { piv = r; break; }
        if (piv != col)
            for (int k = 0; k < 10; k++) { uint64_t t = mat[col][k]; mat[col][k] = mat[piv][k]; mat[piv][k] = t; }
        for (int r = 0; r < 320; r++)
            if (r != col && ((mat[r][cw] >> cb) & 1))
                for (int k = 0; k < 10; k++) mat[r][k] ^= mat[col][k];
    }
    memset(CORE_A3, 0, sizeof(CORE_A3));
    memset(CORE_B2, 0, sizeof(CORE_B2));
    for (int i = 0; i < 10; i++) {
        int x3 = A3_PTS[i][0], y3 = A3_PTS[i][1], z3 = A3_PTS[i][2];
        CORE_A3[x3 + 5*y3] |= (1ULL << z3);
        int din = PRE[1 << x3][A3_KS[i]];
        for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) CORE_B2[bx + 5*y3] |= (1ULL << z3);
    }
    uint64_t X[25] = {0}, CX[5] = {0}, C[5] = {0}, D[5] = {0};
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int xp = pi_x(x, y), yp = pi_y(x, y);
            X[x + 5*y] = rol64(CORE_B2[xp + 5*yp], 64 - RHO[x + 5*y]);
        }
    for (int x = 0; x < 5; x++) CX[x] = X[x] ^ X[x+5] ^ X[x+10] ^ X[x+15] ^ X[x+20];
    for (int r = 0; r < 320; r++) {
        int par = 0;
        for (int k = 0; k < 5; k++) par ^= __builtin_popcountll(mat[r][5 + k] & CX[k]);
        if (par & 1) C[r >> 6] |= (1ULL << (r & 63));
    }
    for (int x = 0; x < 5; x++) D[x] = C[(x+4)%5] ^ rol64(C[(x+1)%5], 1);
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) CORE_A2[x + 5*y] = X[x + 5*y] ^ D[x];
    memset(ACT_S, 0, sizeof(ACT_S));
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int m = 0;
            for (int x = 0; x < 5; x++) if ((CORE_A2[x + 5*y] >> z) & 1) m |= (1 << x);
            ACT_S[y][z] = (uint8_t)m;
        }
}

// ===================== Compact Gate-Native CDCL Solver (< 830 KiB Static RAM!) =====================
#define MAX_VARS   19968
#define MAX_XORS   14080
#define MAX_ANDS    5504
#define MAX_GOCC   61440
#define MAX_LPOOL  36864
#define MAX_LCLS    2560
#define MAX_DEPTH   4096
#define LIT_NONE   0xFFFDu
#define LIT_FALSE  0xFFFEu
#define LIT_TRUE   0xFFFFu
#define CLS_NONE   0xFFFFu

#define RK_NONE    0
#define RK_XOR     1
#define RK_AND_A   2
#define RK_AND_B   3
#define RK_AND_C   4
#define RK_DDT     5
#define RK_B1D     6
#define RK_LEARN   7

typedef struct { uint16_t a, b, c; } Gate3;
typedef struct { uint16_t lits[10]; uint8_t is_cap; } DdtRow;
typedef struct { uint16_t lits[5]; uint32_t allowed_mask; } B1dRow;
typedef struct { uint16_t off, len, lbd, next0, next1; } LearnMeta;

typedef struct {
    int nvars, nxors, nands, nb1d;
    Gate3 xors[MAX_XORS];               //  84 KiB
    Gate3 ands[MAX_ANDS];               //  33 KiB
    DdtRow ddt_rows[320];               //   7 KiB
    B1dRow b1d_rows[64];                //   1 KiB

    uint16_t g_occ[MAX_GOCC];           // 120 KiB
    uint16_t g_off[MAX_VARS + 1];       //  40 KiB

    // vflags: 0..1=val, 2=saved_phase, 3=seen, 4=target_phase
    uint8_t  vflags[MAX_VARS];          //  20 KiB
    uint16_t level[MAX_VARS];           //  40 KiB
    uint16_t trail[MAX_VARS];           //  40 KiB
    uint16_t trail_pos[MAX_VARS];       //  40 KiB
    uint16_t reason_id[MAX_VARS];       //  40 KiB
    uint8_t  reason_kind[MAX_VARS];     //  20 KiB
    uint16_t act[MAX_VARS];             //  40 KiB
    uint16_t heap[MAX_VARS];            //  40 KiB
    uint16_t heap_pos[MAX_VARS];        //  40 KiB
    int heap_sz;

    uint16_t trail_lim[MAX_DEPTH];      //   8 KiB
    int trail_sz, qhead, dlevel;

    uint16_t lpool[MAX_LPOOL];          //  88 KiB
    LearnMeta lmeta[MAX_LCLS];          //  30 KiB
    uint16_t w_head[2 * MAX_VARS];      //  80 KiB
    int lpool_sz, nlcls;

    uint16_t confl_lits[16];
    int confl_len;
    uint16_t learnt_buf[4096];          //   8 KiB (overflow guarded -> restart)
    uint16_t lbd_mark[MAX_DEPTH];       //   8 KiB
    uint16_t lbd_stamp;
    uint32_t act_inc;

    uint16_t M0_v[5][5][64];
    uint16_t DM_v[5][5][64];
    uint16_t B0d_v[5][5][64];
    uint16_t B1d_v[5][5][64];
    uint64_t rng;
} Solver;

typedef struct {
    uint64_t M0[25], DM[25], B0d[25], B1d[25];
    uint64_t V0_M[512][25];
    uint64_t V_basis[128][25];
    uint64_t B1_basis[512][25];
    uint64_t piv_m[512][8];
    uint64_t eqs[320][8];
    uint64_t basis_tmp[512][8];
    uint8_t  has_piv[512];
} C3Work;

static union {
    Solver S;
    C3Work C3;
} G;

static inline uint32_t xorshift32(uint64_t *s) {
    uint64_t x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; return (uint32_t)x;
}
static inline int var_val(int v) { return (G.S.vflags[v] & 3) - 1; }
static inline int lit_val(uint16_t lit) {
    int vv = (G.S.vflags[lit >> 1] & 3) - 1;
    return vv < 0 ? -1 : (vv ^ (lit & 1));
}
static inline uint16_t new_var(void) {
    int v = G.S.nvars++;
    if (v >= MAX_VARS) { fprintf(stderr, "MAX_VARS exceeded!\n"); exit(2); }
    return (uint16_t)(v << 1);
}

static uint16_t init_units[512];
static int n_init_units = 0;
static void assert_lit_true(uint16_t a) {
    if (a == LIT_TRUE) return;
    if (a == LIT_FALSE) { fprintf(stderr, "Build-time contradiction!\n"); exit(2); }
    init_units[n_init_units++] = a;
}
static uint16_t add_xor2(uint16_t a, uint16_t b) {
    if (a == LIT_FALSE) return b;
    if (b == LIT_FALSE) return a;
    if (a == LIT_TRUE)  return b ^ 1;
    if (b == LIT_TRUE)  return a ^ 1;
    if (a == b) return LIT_FALSE;
    if (a == (b ^ 1)) return LIT_TRUE;
    uint16_t c = new_var();
    if (G.S.nxors >= MAX_XORS) { fprintf(stderr, "MAX_XORS exceeded!\n"); exit(2); }
    G.S.xors[G.S.nxors++] = (Gate3){a, b, c};
    return c;
}
static void assert_xor_eq(uint16_t a, uint16_t b, uint16_t c) {
    if (a == LIT_FALSE) { a = b; b = c; c = LIT_FALSE; }
    if (b == LIT_FALSE) { b = c; c = LIT_FALSE; }
    if (a == LIT_TRUE)  { a = b ^ 1; b = c; c = LIT_FALSE; }
    if (b == LIT_TRUE)  { b = c ^ 1; c = LIT_FALSE; }
    if (c == LIT_TRUE)  { a ^= 1; c = LIT_FALSE; }
    if (c == LIT_FALSE) {
        if (a == LIT_FALSE) { assert_lit_true(b ^ 1); return; }
        if (a == LIT_TRUE)  { assert_lit_true(b); return; }
        if (b == LIT_FALSE) { assert_lit_true(a ^ 1); return; }
        if (b == LIT_TRUE)  { assert_lit_true(a); return; }
        if (a == b) return;
        if (a == (b ^ 1)) { fprintf(stderr, "XOR contradiction!\n"); exit(2); }
        if (G.S.nands >= MAX_ANDS) { fprintf(stderr, "MAX_ANDS exceeded!\n"); exit(2); }
        G.S.ands[G.S.nands++] = (Gate3){a, a, b};
        return;
    }
    if (a == b) { assert_lit_true(c ^ 1); return; }
    if (a == (b ^ 1)) { assert_lit_true(c); return; }
    if (G.S.nxors >= MAX_XORS) { fprintf(stderr, "MAX_XORS exceeded!\n"); exit(2); }
    G.S.xors[G.S.nxors++] = (Gate3){a, b, c};
}
static uint16_t add_and2(uint16_t a, uint16_t b) {
    if (a == LIT_FALSE || b == LIT_FALSE) return LIT_FALSE;
    if (a == LIT_TRUE) return b;
    if (b == LIT_TRUE) return a;
    if (a == b) return a;
    if (a == (b ^ 1)) return LIT_FALSE;
    uint16_t c = new_var();
    if (G.S.nands >= MAX_ANDS) { fprintf(stderr, "MAX_ANDS exceeded!\n"); exit(2); }
    G.S.ands[G.S.nands++] = (Gate3){a, b, c};
    return c;
}
static uint16_t add_xor_arr(const uint16_t *xs, int n) {
    uint16_t cur = LIT_FALSE;
    for (int i = 0; i < n; i++) cur = add_xor2(cur, xs[i]);
    return cur;
}

// ===================== VSIDS Binary Max-Heap (0.95 per-conflict decay!) =====================
static inline void heap_swap(int i, int j) {
    uint16_t vi = G.S.heap[i], vj = G.S.heap[j];
    G.S.heap[i] = vj; G.S.heap[j] = vi;
    G.S.heap_pos[vj] = (uint16_t)i; G.S.heap_pos[vi] = (uint16_t)j;
}
static inline void heap_up(int i) {
    uint16_t v = G.S.heap[i], av = G.S.act[v];
    while (i > 0) {
        int p = (i - 1) >> 1;
        if (G.S.act[G.S.heap[p]] >= av) break;
        heap_swap(i, p);
        i = p;
    }
}
static inline void heap_down(int i) {
    int sz = G.S.heap_sz;
    for (;;) {
        int l = (i << 1) + 1;
        if (l >= sz) break;
        int r = l + 1;
        int best = (r < sz && G.S.act[G.S.heap[r]] > G.S.act[G.S.heap[l]]) ? r : l;
        if (G.S.act[G.S.heap[i]] >= G.S.act[G.S.heap[best]]) break;
        heap_swap(i, best);
        i = best;
    }
}
static inline void heap_insert(uint16_t v) {
    if (G.S.heap_pos[v] != 0xFFFFu) return;
    int i = G.S.heap_sz++;
    G.S.heap[i] = v; G.S.heap_pos[v] = (uint16_t)i;
    heap_up(i);
}
static inline uint16_t heap_pop(void) {
    uint16_t v = G.S.heap[0];
    G.S.heap_pos[v] = 0xFFFFu;
    int last = --G.S.heap_sz;
    if (last > 0) {
        G.S.heap[0] = G.S.heap[last];
        G.S.heap_pos[G.S.heap[0]] = 0;
        heap_down(0);
    }
    return v;
}
static inline void rescale_act(void) {
    for (int i = 0; i < G.S.nvars; i++) G.S.act[i] >>= 4;
    G.S.act_inc >>= 4;
    if (G.S.act_inc < 16) G.S.act_inc = 16;
}
static inline void bump_var(uint16_t v) {
    uint32_t na = (uint32_t)G.S.act[v] + G.S.act_inc;
    if (na > 60000u) {
        rescale_act();
        na = (uint32_t)G.S.act[v] + G.S.act_inc;
    }
    G.S.act[v] = (uint16_t)na;
    if (G.S.heap_pos[v] != 0xFFFFu) heap_up(G.S.heap_pos[v]);
}

// ===================== Trail, Backtracking & LBD Clause GC =====================
static inline int enqueue_lit(uint16_t lit, uint8_t rk, uint16_t rid) {
    int v = lit >> 1;
    int cur = (G.S.vflags[v] & 3) - 1;
    int want = (lit & 1) ^ 1;
    if (cur >= 0) return cur == want;
    G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~7u) | (want + 1) | (want << 2));
    G.S.level[v] = (uint16_t)G.S.dlevel;
    G.S.reason_kind[v] = rk;
    G.S.reason_id[v] = rid;
    G.S.trail_pos[v] = (uint16_t)G.S.trail_sz;
    G.S.trail[G.S.trail_sz++] = lit;
    return 1;
}

static void backtrack(int target_level) {
    if (G.S.dlevel <= target_level) return;
    int lim = G.S.trail_lim[target_level];
    for (int i = G.S.trail_sz - 1; i >= lim; i--) {
        uint16_t v = G.S.trail[i] >> 1;
        G.S.vflags[v] &= ~3u;
        G.S.reason_kind[v] = RK_NONE;
        heap_insert(v);
    }
    G.S.trail_sz = lim;
    G.S.qhead = lim;
    G.S.dlevel = target_level;
}

static inline void watch_add(uint16_t lit, uint16_t cid, int slot) {
    uint16_t old = G.S.w_head[lit];
    if (slot == 0) G.S.lmeta[cid].next0 = old;
    else           G.S.lmeta[cid].next1 = old;
    G.S.w_head[lit] = (uint16_t)((cid << 1) | slot);
}

static uint16_t add_learned_clause(const uint16_t *lits, int len, int lbd) {
    uint16_t cid = (uint16_t)G.S.nlcls++;
    uint16_t off = (uint16_t)G.S.lpool_sz;
    memcpy(&G.S.lpool[off], lits, (size_t)len * sizeof(uint16_t));
    G.S.lpool_sz += len;
    G.S.lmeta[cid].off = off;
    G.S.lmeta[cid].len = (uint16_t)len;
    G.S.lmeta[cid].lbd = (uint16_t)lbd;
    G.S.lmeta[cid].next0 = CLS_NONE;
    G.S.lmeta[cid].next1 = CLS_NONE;
    watch_add(lits[0], cid, 0);
    watch_add(lits[1], cid, 1);
    return cid;
}

static void reduce_learnt_db(int need_lits) {
    uint8_t keep[MAX_LCLS];
    uint16_t remap[MAX_LCLS];
    memset(keep, 0, (size_t)G.S.nlcls);
    int kept = 0, kept_lits = 0;
    for (int i = 0; i < G.S.trail_sz; i++) {
        int v = G.S.trail[i] >> 1;
        if (G.S.reason_kind[v] == RK_LEARN) {
            int c = G.S.reason_id[v];
            if (!keep[c]) { keep[c] = 1; kept++; kept_lits += G.S.lmeta[c].len; }
        }
    }
    int max_keep = MAX_LCLS / 2;
    int max_lits = (MAX_LPOOL / 2) - need_lits;
    if (max_lits < 4096) max_lits = 4096;
    for (int c = G.S.nlcls - 1; c >= 0 && kept < max_keep; c--) {
        if (!keep[c] && G.S.lmeta[c].len == 2 && kept_lits + 2 <= max_lits) {
            keep[c] = 1; kept++; kept_lits += 2;
        }
    }
    for (int thr = 2; thr <= 12 && kept < max_keep; thr++) {
        for (int c = G.S.nlcls - 1; c >= 0 && kept < max_keep; c--) {
            if (!keep[c] && G.S.lmeta[c].lbd <= thr && kept_lits + G.S.lmeta[c].len <= max_lits) {
                keep[c] = 1; kept++; kept_lits += G.S.lmeta[c].len;
            }
        }
    }
    int new_nl = 0, new_pool = 0;
    for (int c = 0; c < G.S.nlcls; c++) {
        if (!keep[c]) { remap[c] = CLS_NONE; continue; }
        int len = G.S.lmeta[c].len;
        int old_off = G.S.lmeta[c].off;
        if (new_pool != old_off) memmove(&G.S.lpool[new_pool], &G.S.lpool[old_off], (size_t)len * sizeof(uint16_t));
        G.S.lmeta[new_nl].off = (uint16_t)new_pool;
        G.S.lmeta[new_nl].len = (uint16_t)len;
        G.S.lmeta[new_nl].lbd = G.S.lmeta[c].lbd;
        G.S.lmeta[new_nl].next0 = CLS_NONE;
        G.S.lmeta[new_nl].next1 = CLS_NONE;
        remap[c] = (uint16_t)new_nl;
        new_pool += len;
        new_nl++;
    }
    G.S.nlcls = new_nl;
    G.S.lpool_sz = new_pool;
    for (int i = 0; i < G.S.trail_sz; i++) {
        int v = G.S.trail[i] >> 1;
        if (G.S.reason_kind[v] == RK_LEARN) G.S.reason_id[v] = remap[G.S.reason_id[v]];
    }
    memset(G.S.w_head, 0xFF, (size_t)(2 * G.S.nvars) * sizeof(uint16_t));
    for (int c = 0; c < G.S.nlcls; c++) {
        uint16_t *ls = &G.S.lpool[G.S.lmeta[c].off];
        watch_add(ls[0], (uint16_t)c, 0);
        watch_add(ls[1], (uint16_t)c, 1);
    }
}

// ===================== Propagators + Minimal DDT/B1D Reason Shrinking =====================
static int ddt_is_unsat(int is_cap, int bd_mask, int bd_val, int ad_mask, int ad_val) {
    uint32_t ad_compat = 0;
    for (int da = 0; da < 32; da++) if ((da & ad_mask) == ad_val) ad_compat |= (1u << da);
    const uint8_t *udim = is_cap ? CAP_U_DIM : RATE_U_DIM;
    int min_u = is_cap ? 1 : 2;
    for (int d = 0; d < 32; d++) {
        if ((d & bd_mask) != bd_val || udim[d] < min_u) continue;
        if (DDT_MASK[d] & ad_compat) return 0;
    }
    return 1;
}

static int prop_xor(uint16_t gid) {
    Gate3 g = G.S.xors[gid];
    int va = lit_val(g.a), vb = lit_val(g.b), vc = lit_val(g.c);
    int u = (va < 0) + (vb < 0) + (vc < 0);
    if (u > 1) return 1;
    if (u == 0) {
        if ((va ^ vb ^ vc) != 0) {
            G.S.confl_lits[0] = (uint16_t)(g.a ^ va);
            G.S.confl_lits[1] = (uint16_t)(g.b ^ vb);
            G.S.confl_lits[2] = (uint16_t)(g.c ^ vc);
            G.S.confl_len = 3;
            return 0;
        }
        return 1;
    }
    if (va < 0) return enqueue_lit((uint16_t)(g.a ^ (vb ^ vc ^ 1)), RK_XOR, gid);
    if (vb < 0) return enqueue_lit((uint16_t)(g.b ^ (va ^ vc ^ 1)), RK_XOR, gid);
    return enqueue_lit((uint16_t)(g.c ^ (va ^ vb ^ 1)), RK_XOR, gid);
}

static int prop_and(uint16_t gid) {
    Gate3 g = G.S.ands[gid];
    int va = lit_val(g.a), vb = lit_val(g.b), vc = lit_val(g.c);
    if (vc == 1) {
        if (va == 0) { G.S.confl_lits[0] = g.c ^ 1; G.S.confl_lits[1] = g.a; G.S.confl_len = 2; return 0; }
        if (va < 0)  { enqueue_lit(g.a, RK_AND_A, gid); va = 1; }
    } else if (va == 0) {
        if (vc < 0)  { enqueue_lit(g.c ^ 1, RK_AND_A, gid); vc = 0; }
    }
    if (vc == 1) {
        if (vb == 0) { G.S.confl_lits[0] = g.c ^ 1; G.S.confl_lits[1] = g.b; G.S.confl_len = 2; return 0; }
        if (vb < 0)  { enqueue_lit(g.b, RK_AND_B, gid); vb = 1; }
    } else if (vb == 0) {
        if (vc < 0)  { enqueue_lit(g.c ^ 1, RK_AND_B, gid); vc = 0; }
    }
    if (va == 1 && vb == 1) {
        if (vc == 0) { G.S.confl_lits[0] = g.c; G.S.confl_lits[1] = g.a ^ 1; G.S.confl_lits[2] = g.b ^ 1; G.S.confl_len = 3; return 0; }
        if (vc < 0)  { enqueue_lit(g.c, RK_AND_C, gid); }
    } else if (vc == 0) {
        if (va == 1 && vb < 0) enqueue_lit(g.b ^ 1, RK_AND_C, gid);
        else if (vb == 1 && va < 0) enqueue_lit(g.a ^ 1, RK_AND_C, gid);
    }
    return 1;
}

static int prop_ddt_row(uint16_t rid) {
    const DdtRow *row = &G.S.ddt_rows[rid];
    int bd_mask = 0, bd_val = 0, ad_mask = 0, ad_val = 0;
    int vals[10];
    for (int i = 0; i < 5; i++) {
        uint16_t l = row->lits[i];
        int v = (l == LIT_FALSE) ? 0 : (l == LIT_TRUE ? 1 : lit_val(l));
        vals[i] = v;
        if (v >= 0) { bd_mask |= (1 << i); if (v) bd_val |= (1 << i); }
    }
    for (int i = 0; i < 5; i++) {
        uint16_t l = row->lits[5 + i];
        int v = (l == LIT_FALSE) ? 0 : (l == LIT_TRUE ? 1 : lit_val(l));
        vals[5 + i] = v;
        if (v >= 0) { ad_mask |= (1 << i); if (v) ad_val |= (1 << i); }
    }
    if ((bd_mask | ad_mask) == 0) return 1;
    uint32_t ad_compat = 0;
    for (int da = 0; da < 32; da++) if ((da & ad_mask) == ad_val) ad_compat |= (1u << da);
    int d_or = 0, d_and = 31, da_or = 0, da_and = 31, any = 0;
    const uint8_t *udim = row->is_cap ? CAP_U_DIM : RATE_U_DIM;
    int min_u = row->is_cap ? 1 : 2;
    for (int d = 0; d < 32; d++) {
        if ((d & bd_mask) != bd_val || udim[d] < min_u) continue;
        uint32_t m = DDT_MASK[d] & ad_compat;
        if (!m) continue;
        any = 1;
        d_or |= d; d_and &= d;
        while (m) {
            int da = __builtin_ctz(m); m &= m - 1;
            da_or |= da; da_and &= da;
        }
    }
    if (!any) {
        // Minimize conflict clause by greedily dropping unnecessary assigned bits!
        int bm = bd_mask, bv = bd_val, am = ad_mask, av = ad_val;
        for (int i = 0; i < 5; i++) {
            if (row->lits[i] < LIT_NONE && ((bm >> i) & 1)) {
                if (ddt_is_unsat(row->is_cap, bm ^ (1 << i), bv & ~(1 << i), am, av)) {
                    bm ^= (1 << i); bv &= ~(1 << i);
                }
            }
        }
        for (int i = 0; i < 5; i++) {
            if (row->lits[5 + i] < LIT_NONE && ((am >> i) & 1)) {
                if (ddt_is_unsat(row->is_cap, bm, bv, am ^ (1 << i), av & ~(1 << i))) {
                    am ^= (1 << i); av &= ~(1 << i);
                }
            }
        }
        int cl = 0;
        for (int i = 0; i < 5; i++)
            if (row->lits[i] < LIT_NONE && ((bm >> i) & 1)) G.S.confl_lits[cl++] = (uint16_t)(row->lits[i] ^ vals[i]);
        for (int i = 0; i < 5; i++)
            if (row->lits[5 + i] < LIT_NONE && ((am >> i) & 1)) G.S.confl_lits[cl++] = (uint16_t)(row->lits[5 + i] ^ vals[5 + i]);
        G.S.confl_len = cl;
        return 0;
    }
    int d_forced = (~d_or) | d_and;
    for (int i = 0; i < 5; i++)
        if (vals[i] < 0 && ((d_forced >> i) & 1))
            enqueue_lit((uint16_t)(row->lits[i] ^ (((d_and >> i) & 1) ^ 1)), RK_DDT, rid);
    int da_forced = (~da_or) | da_and;
    for (int i = 0; i < 5; i++)
        if (vals[5 + i] < 0 && ((da_forced >> i) & 1))
            enqueue_lit((uint16_t)(row->lits[5 + i] ^ (((da_and >> i) & 1) ^ 1)), RK_DDT, rid);
    return 1;
}

static int b1d_is_unsat(uint32_t allowed, int mask, int val) {
    uint32_t m = allowed;
    while (m) {
        int d = __builtin_ctz(m); m &= m - 1;
        if ((d & mask) == val) return 0;
    }
    return 1;
}

static int prop_b1d_row(uint16_t rid) {
    const B1dRow *row = &G.S.b1d_rows[rid];
    int mask = 0, val = 0, vals[5];
    for (int i = 0; i < 5; i++) {
        int v = lit_val(row->lits[i]);
        vals[i] = v;
        if (v >= 0) { mask |= (1 << i); if (v) val |= (1 << i); }
    }
    uint32_t m = row->allowed_mask;
    int b_or = 0, b_and = 31, any = 0;
    while (m) {
        int d = __builtin_ctz(m); m &= m - 1;
        if ((d & mask) == val) { any = 1; b_or |= d; b_and &= d; }
    }
    if (!any) {
        int km = mask, kv = val;
        for (int i = 0; i < 5; i++) {
            if ((km >> i) & 1) {
                if (b1d_is_unsat(row->allowed_mask, km ^ (1 << i), kv & ~(1 << i))) {
                    km ^= (1 << i); kv &= ~(1 << i);
                }
            }
        }
        int cl = 0;
        for (int i = 0; i < 5; i++)
            if ((km >> i) & 1) G.S.confl_lits[cl++] = (uint16_t)(row->lits[i] ^ vals[i]);
        G.S.confl_len = cl;
        return 0;
    }
    int forced = (~b_or) | b_and;
    for (int i = 0; i < 5; i++)
        if (vals[i] < 0 && ((forced >> i) & 1))
            enqueue_lit((uint16_t)(row->lits[i] ^ (((b_and >> i) & 1) ^ 1)), RK_B1D, rid);
    return 1;
}

static int propagate(void) {
    while (G.S.qhead < G.S.trail_sz) {
        uint16_t lit = G.S.trail[G.S.qhead++];
        uint16_t v = lit >> 1;
        uint16_t flit = lit ^ 1;

        uint16_t *pp = &G.S.w_head[flit];
        while (*pp != CLS_NONE) {
            uint16_t entry = *pp;
            uint16_t cid = entry >> 1;
            int slot = entry & 1;
            LearnMeta *cm = &G.S.lmeta[cid];
            uint16_t nxt = slot ? cm->next1 : cm->next0;
            uint16_t *ls = &G.S.lpool[cm->off];
            uint16_t other = ls[slot ^ 1];
            if (lit_val(other) == 1) {
                pp = slot ? &cm->next1 : &cm->next0;
                continue;
            }
            int found = -1;
            for (int k = 2; k < cm->len; k++)
                if (lit_val(ls[k]) != 0) { found = k; break; }
            if (found >= 0) {
                uint16_t nl = ls[found];
                ls[found] = flit; ls[slot] = nl;
                *pp = nxt;
                watch_add(nl, cid, slot);
                continue;
            }
            pp = slot ? &cm->next1 : &cm->next0;
            if (lit_val(other) == 0) { G.S.confl_len = -1 - (int)cid; return 0; }
            enqueue_lit(other, RK_LEARN, cid);
        }

        uint16_t s = G.S.g_off[v], e = G.S.g_off[v + 1];
        for (uint16_t i = s; i < e; i++) {
            uint16_t enc = G.S.g_occ[i];
            if (enc < MAX_XORS) {
                if (!prop_xor(enc)) return 0;
            } else if (enc < MAX_XORS + MAX_ANDS) {
                if (!prop_and((uint16_t)(enc - MAX_XORS))) return 0;
            } else if (enc < MAX_XORS + MAX_ANDS + 320) {
                if (!prop_ddt_row((uint16_t)(enc - (MAX_XORS + MAX_ANDS)))) return 0;
            } else {
                if (!prop_b1d_row((uint16_t)(enc - (MAX_XORS + MAX_ANDS + 320)))) return 0;
            }
        }
    }
    return 1;
}

// ===================== 1-UIP Conflict Analysis with Minimal Row Reasons =====================
static int get_reason_lits(uint16_t p_lit, uint16_t out[16]) {
    uint16_t v = p_lit >> 1;
    uint8_t rk = G.S.reason_kind[v];
    uint16_t rid = G.S.reason_id[v];
    int n = 0;
    if (rk == RK_XOR) {
        Gate3 g = G.S.xors[rid];
        uint16_t arr[3] = {g.a, g.b, g.c};
        for (int i = 0; i < 3; i++)
            if ((arr[i] >> 1) != v) out[n++] = (uint16_t)(arr[i] ^ lit_val(arr[i]));
        return n;
    }
    if (rk == RK_AND_A) { Gate3 g = G.S.ands[rid]; out[0] = ((g.a >> 1) == v) ? (g.c ^ 1) : g.a; return 1; }
    if (rk == RK_AND_B) { Gate3 g = G.S.ands[rid]; out[0] = ((g.b >> 1) == v) ? (g.c ^ 1) : g.b; return 1; }
    if (rk == RK_AND_C) {
        Gate3 g = G.S.ands[rid];
        uint16_t arr[3] = {g.c, (uint16_t)(g.a ^ 1), (uint16_t)(g.b ^ 1)};
        for (int i = 0; i < 3; i++) if ((arr[i] >> 1) != v) out[n++] = arr[i];
        return n;
    }
    if (rk == RK_DDT) {
        const DdtRow *row = &G.S.ddt_rows[rid];
        uint16_t tp = G.S.trail_pos[v];
        int bm = 0, bv = 0, am = 0, av = 0, vals[10], is_target[10] = {0};
        for (int i = 0; i < 10; i++) {
            uint16_t l = row->lits[i];
            if (l == LIT_FALSE) { vals[i] = 0; if (i < 5) bm |= (1 << i); else am |= (1 << (i-5)); }
            else if (l == LIT_TRUE) { vals[i] = 1; if (i < 5) { bm |= (1 << i); bv |= (1 << i); } else { am |= (1 << (i-5)); av |= (1 << (i-5)); } }
            else {
                uint16_t lv = l >> 1;
                if (lv == v) {
                    // Negate the propagated bit to test unsat!
                    int neg_v = lit_val(l) ^ 1;
                    vals[i] = neg_v; is_target[i] = 1;
                    if (i < 5) { bm |= (1 << i); if (neg_v) bv |= (1 << i); }
                    else       { am |= (1 << (i-5)); if (neg_v) av |= (1 << (i-5)); }
                } else {
                    int vv = lit_val(l);
                    if (vv >= 0 && G.S.trail_pos[lv] < tp) {
                        vals[i] = vv;
                        if (i < 5) { bm |= (1 << i); if (vv) bv |= (1 << i); }
                        else       { am |= (1 << (i-5)); if (vv) av |= (1 << (i-5)); }
                    } else vals[i] = -1;
                }
            }
        }
        // Greedily drop any non-target assigned bit that isn't needed to force target!
        for (int i = 0; i < 5; i++) {
            if (!is_target[i] && row->lits[i] < LIT_NONE && ((bm >> i) & 1)) {
                if (ddt_is_unsat(row->is_cap, bm ^ (1 << i), bv & ~(1 << i), am, av)) {
                    bm ^= (1 << i); bv &= ~(1 << i);
                }
            }
        }
        for (int i = 0; i < 5; i++) {
            if (!is_target[5 + i] && row->lits[5 + i] < LIT_NONE && ((am >> i) & 1)) {
                if (ddt_is_unsat(row->is_cap, bm, bv, am ^ (1 << i), av & ~(1 << i))) {
                    am ^= (1 << i); av &= ~(1 << i);
                }
            }
        }
        for (int i = 0; i < 5; i++)
            if (!is_target[i] && row->lits[i] < LIT_NONE && ((bm >> i) & 1)) out[n++] = (uint16_t)(row->lits[i] ^ vals[i]);
        for (int i = 0; i < 5; i++)
            if (!is_target[5 + i] && row->lits[5 + i] < LIT_NONE && ((am >> i) & 1)) out[n++] = (uint16_t)(row->lits[5 + i] ^ vals[5 + i]);
        return n;
    }
    if (rk == RK_B1D) {
        const B1dRow *row = &G.S.b1d_rows[rid];
        uint16_t tp = G.S.trail_pos[v];
        int km = 0, kv = 0, vals[5], is_target[5] = {0};
        for (int i = 0; i < 5; i++) {
            uint16_t l = row->lits[i], lv = l >> 1;
            if (lv == v) {
                int neg_v = lit_val(l) ^ 1;
                vals[i] = neg_v; is_target[i] = 1;
                km |= (1 << i); if (neg_v) kv |= (1 << i);
            } else {
                int vv = lit_val(l);
                if (vv >= 0 && G.S.trail_pos[lv] < tp) { vals[i] = vv; km |= (1 << i); if (vv) kv |= (1 << i); }
                else vals[i] = -1;
            }
        }
        for (int i = 0; i < 5; i++) {
            if (!is_target[i] && ((km >> i) & 1)) {
                if (b1d_is_unsat(row->allowed_mask, km ^ (1 << i), kv & ~(1 << i))) {
                    km ^= (1 << i); kv &= ~(1 << i);
                }
            }
        }
        for (int i = 0; i < 5; i++)
            if (!is_target[i] && ((km >> i) & 1)) out[n++] = (uint16_t)(row->lits[i] ^ vals[i]);
        return n;
    }
    return 0;
}

static void analyze_conflict(int *out_len, int *out_bt, int *out_lbd) {
    int path_c = 0, learnt_len = 1;
    
    if (G.S.confl_len < 0) {
        uint16_t cid = (uint16_t)(-1 - G.S.confl_len);
        LearnMeta *cm = &G.S.lmeta[cid];
        uint16_t *ls = &G.S.lpool[cm->off];
        for (int i = 0; i < cm->len; i++) {
            uint16_t l = ls[i], v = l >> 1;
            if (G.S.level[v] == 0) continue;
            if (!(G.S.vflags[v] & 8)) {
                G.S.vflags[v] |= 8;
                bump_var(v);
                if (G.S.level[v] == G.S.dlevel) path_c++;
                else if (learnt_len < 4096) G.S.learnt_buf[learnt_len++] = l; else { learnt_len = 4096; }
            }
        }
    } else {
        for (int i = 0; i < G.S.confl_len; i++) {
            uint16_t l = G.S.confl_lits[i], v = l >> 1;
            if (G.S.level[v] == 0) continue;
            if (!(G.S.vflags[v] & 8)) {
                G.S.vflags[v] |= 8;
                bump_var(v);
                if (G.S.level[v] == G.S.dlevel) path_c++;
                else if (learnt_len < 4096) G.S.learnt_buf[learnt_len++] = l; else { learnt_len = 4096; }
            }
        }
    }

    int idx = G.S.trail_sz - 1;
    uint16_t p = LIT_NONE;
    while (path_c > 0) {
        while (!(G.S.vflags[G.S.trail[idx] >> 1] & 8)) idx--;
        p = G.S.trail[idx--];
        uint16_t pv = p >> 1;
        G.S.vflags[pv] &= ~8u;
        path_c--;
        if (path_c == 0) break;
        if (G.S.reason_kind[pv] == RK_LEARN) {
            uint16_t cid = G.S.reason_id[pv];
            LearnMeta *cm = &G.S.lmeta[cid];
            uint16_t *ls = &G.S.lpool[cm->off];
            if (cm->lbd > 2) {
                G.S.lbd_stamp++;
                if (G.S.lbd_stamp == 0) { memset(G.S.lbd_mark, 0, sizeof(G.S.lbd_mark)); G.S.lbd_stamp = 1; }
                int nlbd = 0;
                for (int k = 0; k < cm->len; k++) {
                    int lv = G.S.level[ls[k] >> 1];
                    if (lv < MAX_DEPTH && G.S.lbd_mark[lv] != G.S.lbd_stamp) { G.S.lbd_mark[lv] = G.S.lbd_stamp; nlbd++; }
                }
                if (nlbd < cm->lbd) cm->lbd = (uint16_t)nlbd;
            }
            for (int i = 0; i < cm->len; i++) {
                uint16_t l = ls[i], v = l >> 1;
                if (v == pv || G.S.level[v] == 0) continue;
                if (!(G.S.vflags[v] & 8)) {
                    G.S.vflags[v] |= 8;
                    bump_var(v);
                    if (G.S.level[v] == G.S.dlevel) path_c++;
                    else if (learnt_len < 4096) G.S.learnt_buf[learnt_len++] = l; else { learnt_len = 4096; }
                }
            }
        } else {
            uint16_t rbuf[16];
            int rn = get_reason_lits(p, rbuf);
            for (int i = 0; i < rn; i++) {
                uint16_t l = rbuf[i], v = l >> 1;
                if (G.S.level[v] == 0) continue;
                if (!(G.S.vflags[v] & 8)) {
                    G.S.vflags[v] |= 8;
                    bump_var(v);
                    if (G.S.level[v] == G.S.dlevel) path_c++;
                    else if (learnt_len < 4096) G.S.learnt_buf[learnt_len++] = l; else { learnt_len = 4096; }
                }
            }
        }
    }
    G.S.learnt_buf[0] = p ^ 1;
    if (learnt_len >= 4096) {
        for (int i = 0; i < G.S.nvars; i++) G.S.vflags[i] &= ~8u;
        *out_len = 4096; *out_bt = 0; *out_lbd = 64;
        return;
    }

    // Recursive MiniSat-style clause minimization using stack (max 256 nodes, 0 BSS!)
    int out_j = 1;
    for (int i = 1; i < learnt_len; i++) {
        uint16_t l0 = G.S.learnt_buf[i], v0 = l0 >> 1;
        if (G.S.reason_kind[v0] == RK_NONE) { G.S.learnt_buf[out_j++] = l0; continue; }
        uint16_t stk[256]; int top = 0;
        stk[top++] = l0;
        int ok = 1, budget = 48;
        while (top > 0 && ok) {
            if (--budget < 0) { ok = 0; break; }
            uint16_t cl = stk[--top], cv = cl >> 1;
            uint8_t rk = G.S.reason_kind[cv];
            if (rk == RK_NONE) { ok = 0; break; }
            if (rk == RK_LEARN) {
                LearnMeta *cm = &G.S.lmeta[G.S.reason_id[cv]];
                uint16_t *ls = &G.S.lpool[cm->off];
                for (int k = 0; k < cm->len; k++) {
                    uint16_t rl = ls[k], rv = rl >> 1;
                    if (rv == cv || G.S.level[rv] == 0 || (G.S.vflags[rv] & 8)) continue;
                    if (G.S.reason_kind[rv] == RK_NONE || top >= 255) { ok = 0; break; }
                    stk[top++] = rl;
                }
            } else {
                uint16_t rbuf[16];
                int rn = get_reason_lits(cl ^ 1, rbuf);
                if (rn == 0) { ok = 0; break; }
                for (int k = 0; k < rn; k++) {
                    uint16_t rl = rbuf[k], rv = rl >> 1;
                    if (G.S.level[rv] == 0 || (G.S.vflags[rv] & 8)) continue;
                    if (G.S.reason_kind[rv] == RK_NONE || top >= 255) { ok = 0; break; }
                    stk[top++] = rl;
                }
            }
        }
        if (!ok) G.S.learnt_buf[out_j++] = l0;
    }
    learnt_len = out_j;
    for (int i = 0; i < G.S.nvars; i++) G.S.vflags[i] &= ~8u;

    int bt = 0;
    if (learnt_len > 1) {
        int best_i = 1, max_lv = G.S.level[G.S.learnt_buf[1] >> 1];
        for (int i = 2; i < learnt_len; i++) {
            int lv = G.S.level[G.S.learnt_buf[i] >> 1];
            if (lv > max_lv) { max_lv = lv; best_i = i; }
        }
        uint16_t tmp = G.S.learnt_buf[1];
        G.S.learnt_buf[1] = G.S.learnt_buf[best_i];
        G.S.learnt_buf[best_i] = tmp;
        bt = max_lv;
    }
    G.S.lbd_stamp++;
    if (G.S.lbd_stamp == 0) { memset(G.S.lbd_mark, 0, sizeof(G.S.lbd_mark)); G.S.lbd_stamp = 1; }
    int lbd = 0;
    for (int i = 0; i < learnt_len; i++) {
        int lv = G.S.level[G.S.learnt_buf[i] >> 1];
        if (lv < MAX_DEPTH && G.S.lbd_mark[lv] != G.S.lbd_stamp) {
            G.S.lbd_mark[lv] = G.S.lbd_stamp; lbd++;
        }
    }
    *out_len = learnt_len; *out_bt = bt; *out_lbd = lbd;
}

// ===================== Build CORE #28 Stage C Gate Instance (Propagation-Preserving chi-diff!) =====================
static void build_stage_c_instance(int n_strict, uint64_t seed) {
    memset(&G.S, 0, sizeof(G.S));
    n_init_units = 0;
    G.S.rng = seed;

    uint16_t M0[5][5][64], DM[5][5][64], C0m[5][64], D0m[5][64], B0m[5][5][64];
    uint16_t C0d[5][64], D0d[5][64], B0d[5][5][64], B0b[5][5][64], D0b[5][64];
    uint16_t A1m[5][5][64], A1d[5][5][64], C1m[5][64], D1m[5][64], C1d[5][64], D1d[5][64], B1d[5][5][64];

    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int is_cap = (y == 4) || (y == 3 && x >= 2);
            for (int z = 0; z < 64; z++) {
                if (is_cap) { M0[x][y][z] = LIT_FALSE; DM[x][y][z] = LIT_FALSE; }
                else if (x == 1 && y == 3 && z >= 56) {
                    M0[x][y][z] = ((0x86 >> (z - 56)) & 1) ? LIT_TRUE : LIT_FALSE;
                    DM[x][y][z] = LIT_FALSE;
                } else {
                    M0[x][y][z] = new_var();
                    DM[x][y][z] = new_var();
                }
            }
        }

    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) {
            uint16_t col_m[5], col_d[5];
            for (int y = 0; y < 5; y++) { col_m[y] = M0[x][y][z]; col_d[y] = DM[x][y][z]; }
            C0m[x][z] = add_xor_arr(col_m, 5);
            C0d[x][z] = add_xor_arr(col_d, 5);
        }
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) {
            D0m[x][z] = add_xor2(C0m[(x+4)%5][z], C0m[(x+1)%5][(z+63)&63]);
            D0d[x][z] = add_xor2(C0d[(x+4)%5][z], C0d[(x+1)%5][(z+63)&63]);
            D0b[x][z] = add_xor2(D0m[x][z], D0d[x][z]);
        }
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int xp = pi_x(x, y), yp = pi_y(x, y), off = RHO[x + 5*y];
            for (int z = 0; z < 64; z++) {
                int zp = (z + off) & 63;
                B0m[xp][yp][zp] = add_xor2(M0[x][y][z], D0m[x][z]);
                B0d[xp][yp][zp] = add_xor2(DM[x][y][z], D0d[x][z]);
                if (M0[x][y][z] == LIT_FALSE && DM[x][y][z] == LIT_FALSE) B0b[xp][yp][zp] = D0b[x][z];
                else if (M0[x][y][z] == LIT_TRUE && DM[x][y][z] == LIT_FALSE) B0b[xp][yp][zp] = D0b[x][z] ^ 1;
                else B0b[xp][yp][zp] = add_xor2(B0m[xp][yp][zp], B0d[xp][yp][zp]);
            }
        }

    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) D1d[x][z] = new_var();
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int xp = pi_x(x, y), yp = pi_y(x, y), off = RHO[x + 5*y];
            for (int z = 0; z < 64; z++) {
                int zp = (z + off) & 63;
                if (ACT_S[yp][zp]) {
                    B1d[xp][yp][zp] = new_var();
                    A1d[x][y][z] = add_xor2(B1d[xp][yp][zp], D1d[x][z]);
                } else {
                    B1d[xp][yp][zp] = LIT_FALSE;
                    A1d[x][y][z] = D1d[x][z];
                }
            }
        }
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) {
            uint16_t items[6]; int ni = 0;
            items[ni++] = D1d[x][z];
            for (int y = 0; y < 5; y++) {
                int xp = pi_x(x, y), yp = pi_y(x, y), zp = (z + RHO[x + 5*y]) & 63;
                if (B1d[xp][yp][zp] != LIT_FALSE) items[ni++] = B1d[xp][yp][zp];
            }
            C1d[x][z] = add_xor_arr(items, ni);
        }
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++)
            assert_xor_eq(C1d[(x+4)%5][z], C1d[(x+1)%5][(z+63)&63], D1d[x][z]);

    // Round-0 chi: PROPAGATION-PRESERVING chi-diff!
    // t1 = B0d[x2] & (~B0b[x1]), t2 = B0d[x1] & B0m[x2], A1d[x] = B0d[x] ^ t1 ^ t2!
    uint8_t is_pad_row[5][64] = {{0}};
    for (int z = 56; z < 64; z++) is_pad_row[1][(z + RHO[1 + 5*3]) & 63] = 1;
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int rc_bit = (y == 0) ? (int)((RC[0] >> z) & 1) : 0;
            DdtRow *dr = &G.S.ddt_rows[y * 64 + z];
            dr->is_cap = (uint8_t)((y != 1 && y != 4) || is_pad_row[y][z]);
            for (int x = 0; x < 5; x++) {
                int x1 = (x+1)%5, x2 = (x+2)%5;
                uint16_t ta = add_and2(B0m[x1][y][z] ^ 1, B0m[x2][y][z]);
                uint16_t a1 = add_xor2(B0m[x][y][z], ta);
                if (x == 0 && rc_bit) a1 ^= 1;
                A1m[x][y][z] = a1;

                uint16_t t1 = add_and2(B0d[x2][y][z], B0b[x1][y][z] ^ 1);
                uint16_t t2 = add_and2(B0d[x1][y][z], B0m[x2][y][z]);
                uint16_t tx = add_xor2(t1, t2);
                assert_xor_eq(B0d[x][y][z], tx, A1d[x][y][z]);

                dr->lits[x]     = B0d[x][y][z];
                dr->lits[5 + x] = A1d[x][y][z];
            }
        }

    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) {
            uint16_t col[5];
            for (int y = 0; y < 5; y++) col[y] = A1m[x][y][z];
            C1m[x][z] = add_xor_arr(col, 5);
        }
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++)
            D1m[x][z] = add_xor2(C1m[(x+4)%5][z], C1m[(x+1)%5][(z+63)&63]);

    typedef struct { int y, z, cnt; } ActRow;
    ActRow arows[64]; int na = 0;
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int m = ACT_S[y][z]; if (!m) continue;
            int cnt = 0, mw = MIN_W1_ROW[m];
            for (int din = 0; din < 32; din++)
                if (((DDT_MASK[din] >> m) & 1) && CHI_WT[din] == mw) cnt++;
            arows[na++] = (ActRow){y, z, cnt};
        }
    for (int i = 0; i < na; i++)
        for (int j = i + 1; j < na; j++)
            if (arows[j].cnt > arows[i].cnt || (arows[j].cnt == arows[i].cnt && (arows[j].y*64+arows[j].z) < (arows[i].y*64+arows[i].z))) {
                ActRow t = arows[i]; arows[i] = arows[j]; arows[j] = t;
            }
    uint8_t is_strict[5][64] = {{0}};
    for (int i = 0; i < n_strict && i < na; i++) is_strict[arows[i].y][arows[i].z] = 1;

    G.S.nb1d = 0;
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int m = ACT_S[y][z]; if (!m) continue;
            int mw = MIN_W1_ROW[m], sl = is_strict[y][z] ? 0 : 1;
            uint32_t allow = 0;
            for (int din = 0; din < 32; din++)
                if (((DDT_MASK[din] >> m) & 1) && CHI_WT[din] <= mw + sl) allow |= (1u << din);
            B1dRow *br = &G.S.b1d_rows[G.S.nb1d++];
            br->allowed_mask = allow;
            uint16_t b1m[5], b1b[5];
            for (int bx = 0; bx < 5; bx++) {
                int p = bx + 5*y, ax = PI_INV_X[p], ay = PI_INV_Y[p];
                int az = (z - RHO[ax + 5*ay] + 64) & 63;
                b1m[bx] = add_xor2(A1m[ax][ay][az], D1m[ax][az]);
                b1b[bx] = add_xor2(b1m[bx], B1d[bx][y][z]);
                br->lits[bx] = B1d[bx][y][z];
            }
            for (int x = 0; x < 5; x++) {
                int x1 = (x+1)%5, x2 = (x+2)%5;
                uint16_t t1 = add_and2(B1d[x2][y][z], b1b[x1] ^ 1);
                uint16_t t2 = add_and2(B1d[x1][y][z], b1m[x2]);
                uint16_t rhs = B1d[x][y][z] ^ ((m >> x) & 1);
                assert_xor_eq(t1, t2, rhs);
            }
        }

    memcpy(G.S.M0_v, M0, sizeof(M0));
    memcpy(G.S.DM_v, DM, sizeof(DM));
    memcpy(G.S.B0d_v, B0d, sizeof(B0d));
    memcpy(G.S.B1d_v, B1d, sizeof(B1d));

    uint16_t *deg = G.S.trail, *cur_off = G.S.trail_pos;
    memset(deg, 0, (size_t)G.S.nvars * sizeof(uint16_t));
    for (int i = 0; i < G.S.nxors; i++) {
        deg[G.S.xors[i].a >> 1]++; deg[G.S.xors[i].b >> 1]++; deg[G.S.xors[i].c >> 1]++;
    }
    for (int i = 0; i < G.S.nands; i++) {
        uint16_t va = G.S.ands[i].a >> 1, vb = G.S.ands[i].b >> 1, vc = G.S.ands[i].c >> 1;
        deg[va]++; if (vb != va) deg[vb]++; if (vc != va && vc != vb) deg[vc]++;
    }
    for (int r = 0; r < 320; r++) {
        uint16_t seen_v[10]; int ns = 0;
        for (int k = 0; k < 10; k++) {
            uint16_t l = G.S.ddt_rows[r].lits[k];
            if (l >= LIT_NONE) continue;
            uint16_t v = l >> 1; int dup = 0;
            for (int j = 0; j < ns; j++) if (seen_v[j] == v) dup = 1;
            if (!dup) { seen_v[ns++] = v; deg[v]++; }
        }
    }
    for (int r = 0; r < G.S.nb1d; r++)
        for (int k = 0; k < 5; k++) deg[G.S.b1d_rows[r].lits[k] >> 1]++;

    uint32_t sum = 0;
    for (int v = 0; v < G.S.nvars; v++) { G.S.g_off[v] = (uint16_t)sum; sum += deg[v]; }
    G.S.g_off[G.S.nvars] = (uint16_t)sum;
    if (sum > MAX_GOCC) { fprintf(stderr, "MAX_GOCC exceeded (%u)!\n", sum); exit(2); }

    memcpy(cur_off, G.S.g_off, (size_t)G.S.nvars * sizeof(uint16_t));
    for (int i = 0; i < G.S.nxors; i++) {
        uint16_t enc = (uint16_t)i;
        G.S.g_occ[cur_off[G.S.xors[i].a >> 1]++] = enc;
        G.S.g_occ[cur_off[G.S.xors[i].b >> 1]++] = enc;
        G.S.g_occ[cur_off[G.S.xors[i].c >> 1]++] = enc;
    }
    for (int i = 0; i < G.S.nands; i++) {
        uint16_t enc = (uint16_t)(MAX_XORS + i);
        uint16_t va = G.S.ands[i].a >> 1, vb = G.S.ands[i].b >> 1, vc = G.S.ands[i].c >> 1;
        G.S.g_occ[cur_off[va]++] = enc;
        if (vb != va) G.S.g_occ[cur_off[vb]++] = enc;
        if (vc != va && vc != vb) G.S.g_occ[cur_off[vc]++] = enc;
    }
    for (int r = 0; r < 320; r++) {
        uint16_t enc = (uint16_t)(MAX_XORS + MAX_ANDS + r);
        uint16_t seen_v[10]; int ns = 0;
        for (int k = 0; k < 10; k++) {
            uint16_t l = G.S.ddt_rows[r].lits[k];
            if (l >= LIT_NONE) continue;
            uint16_t v = l >> 1; int dup = 0;
            for (int j = 0; j < ns; j++) if (seen_v[j] == v) dup = 1;
            if (!dup) { seen_v[ns++] = v; G.S.g_occ[cur_off[v]++] = enc; }
        }
    }
    for (int r = 0; r < G.S.nb1d; r++) {
        uint16_t enc = (uint16_t)(MAX_XORS + MAX_ANDS + 320 + r);
        for (int k = 0; k < 5; k++) G.S.g_occ[cur_off[G.S.b1d_rows[r].lits[k] >> 1]++] = enc;
    }

    memset(G.S.w_head, 0xFF, (size_t)(2 * G.S.nvars) * sizeof(uint16_t));
    memset(G.S.heap_pos, 0xFF, (size_t)G.S.nvars * sizeof(uint16_t));
    G.S.act_inc = 256;
    G.S.heap_sz = 0;
    for (int v = 0; v < G.S.nvars; v++) {
        G.S.act[v] = (uint16_t)(deg[v] * 4 + (xorshift32(&G.S.rng) & 15));
        heap_insert((uint16_t)v);
    }
    memset(G.S.trail, 0, (size_t)G.S.nvars * sizeof(uint16_t));
    memset(G.S.trail_pos, 0, (size_t)G.S.nvars * sizeof(uint16_t));

    printf("[Stage C build] nvars=%d nxors=%d nands=%d g_occ=%u (sizeof(G)=%zu B)\n",
           G.S.nvars, G.S.nxors, G.S.nands, sum, sizeof(G));
}

static int solve_cdcl(uint64_t max_conflicts) {
    for (int i = 0; i < n_init_units; i++)
        if (!enqueue_lit(init_units[i], RK_NONE, 0)) return 0;
    for (int r = 0; r < 320; r++) if (!prop_ddt_row((uint16_t)r)) return 0;
    for (int r = 0; r < G.S.nb1d; r++) if (!prop_b1d_row((uint16_t)r)) return 0;
    if (!propagate()) return 0;

    uint64_t conflicts = 0, since_restart = 0, next_rephase = 1000, next_mode = 2000;
    uint32_t fast_ema = 0, slow_ema = 0, luby_i = 1, rephase_k = 0, mode_len = 2000;
    uint64_t next_luby = 512;
    int stable = 0, best_trail = 0;

    while (conflicts < max_conflicts) {
        if (!propagate()) {
            conflicts++; since_restart++;
            if (G.S.dlevel == 0) return 0;
            int llen, bt, lbd;
            analyze_conflict(&llen, &bt, &lbd);
            if (G.S.trail_sz > best_trail) {
                best_trail = G.S.trail_sz;
                for (int i = 0; i < G.S.trail_sz; i++) {
                    uint16_t v = G.S.trail[i] >> 1;
                    int ph = (G.S.vflags[v] >> 2) & 1;
                    G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~16u) | (ph << 4));
                }
            }
            backtrack(bt);
            if (llen >= 4096) { backtrack(0); } else if (llen == 1) {
                enqueue_lit(G.S.learnt_buf[0], RK_NONE, 0);
            } else {
                if (G.S.nlcls >= MAX_LCLS - 2 || G.S.lpool_sz + llen >= MAX_LPOOL - 16)
                    reduce_learnt_db(llen);
                if (G.S.nlcls < MAX_LCLS && G.S.lpool_sz + llen <= MAX_LPOOL) {
                    uint16_t cid = add_learned_clause(G.S.learnt_buf, llen, lbd);
                    enqueue_lit(G.S.learnt_buf[0], RK_LEARN, cid);
                } else {
                    backtrack(0);
                }
            }
            G.S.act_inc = G.S.act_inc + (G.S.act_inc / 19) + 1;
            if (G.S.act_inc > 8192) rescale_act();

            uint32_t lbd_q = (uint32_t)(lbd > 64 ? 64 : lbd) << 16;
            if (conflicts == 1) { fast_ema = slow_ema = lbd_q; }
            else {
                fast_ema += (int32_t)(lbd_q - fast_ema) >> 5;
                slow_ema += (int32_t)(lbd_q - slow_ema) >> 13;
            }
            if (conflicts >= next_mode) {
                stable ^= 1;
                mode_len = (uint32_t)(mode_len * 3 / 2);
                if (mode_len > 30000) mode_len = 30000;
                next_mode = conflicts + mode_len;
                backtrack(0);
                since_restart = 0;
                if (stable) {
                    // Copy target phases to saved phases when entering stable mode!
                    for (int v = 0; v < G.S.nvars; v++) {
                        int ph = (G.S.vflags[v] >> 4) & 1;
                        G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~4u) | (ph << 2));
                    }
                    luby_i = 1; next_luby = conflicts + 512;
                }
            }
            if (!stable) {
                if (since_restart >= 12 && fast_ema > (slow_ema + (slow_ema >> 2))) {
                    backtrack(0); since_restart = 0;
                }
            } else {
                if (conflicts >= next_luby) {
                    backtrack(0); since_restart = 0;
                    luby_i++;
                    uint32_t k = 1, li = luby_i;
                    while ((1u << k) - 1 < li) k++;
                    uint32_t lval = (li == (1u << k) - 1) ? (1u << (k - 1)) : 1u;
                    next_luby = conflicts + 512ULL * lval;
                }
            }
            if (conflicts >= next_rephase) {
                rephase_k++;
                int mode = rephase_k % 5;
                for (int v = 0; v < G.S.nvars; v++) {
                    int ph = (mode == 0 || mode == 3) ? ((G.S.vflags[v] >> 4) & 1) :
                             (mode == 1) ? 0 :
                             (mode == 2) ? 1 : (int)(xorshift32(&G.S.rng) & 1);
                    G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~4u) | (ph << 2));
                }
                next_rephase = conflicts + 1000 + 200ULL * rephase_k;
                if (mode == 4) best_trail = 0;
            }
            if (0 && (conflicts % 50000ULL) == 0) {
                printf("  [cdcl] conflicts=%llu st=%d trail0=%d best=%d nlcls=%d lpool=%d\n",
                       (unsigned long long)conflicts, stable, G.S.dlevel ? G.S.trail_lim[0] : G.S.trail_sz,
                       best_trail, G.S.nlcls, G.S.lpool_sz);
                fflush(stdout);
            }
        } else {
            uint16_t dec_v = 0xFFFFu;
            while (G.S.heap_sz > 0) {
                uint16_t v = heap_pop();
                if (var_val(v) < 0) { dec_v = v; break; }
            }
            if (dec_v == 0xFFFFu) {
                printf("[Stage C SAT!] conflicts=%llu learnt=%d lpool=%d\n",
                       (unsigned long long)conflicts, G.S.nlcls, G.S.lpool_sz);
                return 1;
            }
            if (G.S.dlevel >= MAX_DEPTH - 1) { backtrack(0); continue; }
            G.S.trail_lim[G.S.dlevel++] = (uint16_t)G.S.trail_sz;
            int phase = stable ? ((G.S.vflags[dec_v] >> 4) & 1) : ((G.S.vflags[dec_v] >> 2) & 1);
            if (!stable && (xorshift32(&G.S.rng) & 63) == 0) phase ^= 1;
            enqueue_lit((uint16_t)((dec_v << 1) | (phase ^ 1)), RK_NONE, 0);
        }
    }
    printf("[Stage C TIMEOUT] conflicts=%llu\n", (unsigned long long)conflicts);
    return -1;
}

// ===================== Pure-C GF(2) Homogeneous-V Extractor =====================
static void extract_state(const uint16_t V[5][5][64], uint64_t st[25]) {
    memset(st, 0, 25 * sizeof(uint64_t));
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++)
            for (int z = 0; z < 64; z++) {
                uint16_t l = V[x][y][z];
                int bit = (l == LIT_FALSE) ? 0 : (l == LIT_TRUE ? 1 : lit_val(l));
                if (bit == 1) st[x + 5*y] |= (1ULL << z);
            }
}

static int gf2_nullspace(uint64_t (*eqs)[8], int neqs, int nvars, uint64_t (*basis_out)[8]) {
    memset(G.C3.has_piv, 0, (size_t)nvars);
    for (int i = 0; i < neqs; i++) {
        uint64_t m[8]; memcpy(m, eqs[i], 64);
        for (;;) {
            int p = -1;
            for (int w = 0; w < 8; w++) if (m[w]) { p = (w << 6) + __builtin_ctzll(m[w]); break; }
            if (p < 0) break;
            if (G.C3.has_piv[p]) {
                for (int w = 0; w < 8; w++) m[w] ^= G.C3.piv_m[p][w];
            } else {
                G.C3.has_piv[p] = 1;
                memcpy(G.C3.piv_m[p], m, 64);
                break;
            }
        }
    }
    for (int p = 0; p < nvars; p++) {
        if (!G.C3.has_piv[p]) continue;
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < nvars; q++)
            if (q != p && G.C3.has_piv[q] && ((G.C3.piv_m[q][pw] >> pb) & 1))
                for (int w = 0; w < 8; w++) G.C3.piv_m[q][w] ^= G.C3.piv_m[p][w];
    }
    int nb = 0;
    for (int fc = 0; fc < nvars; fc++) {
        if (G.C3.has_piv[fc]) continue;
        memset(basis_out[nb], 0, 64);
        basis_out[nb][fc >> 6] |= (1ULL << (fc & 63));
        int fw = fc >> 6, fb = fc & 63;
        for (int p = 0; p < nvars; p++)
            if (G.C3.has_piv[p] && ((G.C3.piv_m[p][fw] >> fb) & 1))
                basis_out[nb][p >> 6] |= (1ULL << (p & 63));
        nb++;
    }
    return nb;
}

static int run_c3_extract_and_write(const uint64_t M0_in[25], const uint64_t DM_in[25],
                                    const uint64_t B0d_in[25], const uint64_t B1d_in[25],
                                    const char *out_h, int min_dim_v) {
    memset(&G.C3, 0, sizeof(G.C3));
    memcpy(G.C3.M0, M0_in, 25 * sizeof(uint64_t));
    memcpy(G.C3.DM, DM_in, 25 * sizeof(uint64_t));
    memcpy(G.C3.B0d, B0d_in, 25 * sizeof(uint64_t));
    memcpy(G.C3.B1d, B1d_in, 25 * sizeof(uint64_t));

    uint64_t M0_b[25], A2a[25], A2b[25];
    for (int i = 0; i < 25; i++) M0_b[i] = G.C3.M0[i] ^ G.C3.DM[i];
    keccak_p(G.C3.M0, A2a, 2);
    keccak_p(M0_b, A2b, 2);
    for (int i = 0; i < 25; i++) if ((A2a[i] ^ A2b[i]) != CORE_A2[i]) {
        fprintf(stderr, "FATAL: (M0, DM) failed 2-round Keccak check!\n"); exit(3);
    }

    uint8_t is_pad_row[5][64] = {{0}};
    for (int z = 56; z < 64; z++) is_pad_row[1][(z + RHO[1 + 5*3]) & 63] = 1;
    uint16_t row_tidx[5][64][2]; uint8_t row_bvec[5][64][2], row_n[5][64];
    int n_t = 0;
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int d = 0;
            for (int x = 0; x < 5; x++) if ((G.C3.B0d[x + 5*y] >> z) & 1) d |= (1 << x);
            int is_cap = (y != 1 && y != 4) || is_pad_row[y][z];
            int dim = is_cap ? CAP_U_DIM[d] : RATE_U_DIM[d];
            const uint8_t *vecs = is_cap ? CAP_U_VECS[d] : RATE_U_VECS[d];
            row_n[y][z] = (uint8_t)dim;
            for (int i = 0; i < dim; i++) {
                row_tidx[y][z][i] = (uint16_t)n_t++;
                row_bvec[y][z][i] = vecs[i];
            }
        }
    int neq0 = 0;
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) {
            uint64_t row[8] = {0}; int nz = 0;
            for (int y = 0; y < 5; y++) {
                int xp = pi_x(x, y), yp = pi_y(x, y), zp = (z + RHO[x + 5*y]) & 63;
                for (int i = 0; i < row_n[yp][zp]; i++)
                    if ((row_bvec[yp][zp][i] >> xp) & 1) {
                        int t = row_tidx[yp][zp][i];
                        row[t >> 6] ^= (1ULL << (t & 63));
                        nz = 1;
                    }
            }
            if (nz) memcpy(G.C3.eqs[neq0++], row, 64);
        }
    int dim_v0 = gf2_nullspace(G.C3.eqs, neq0, n_t, G.C3.basis_tmp);

    uint64_t A1_base[25], B1_base[25];
    keccak_p(G.C3.M0, A1_base, 1);
    apply_L_state(A1_base, B1_base);
    for (int bi = 0; bi < dim_v0; bi++) {
        uint64_t B0u[25] = {0};
        for (int y = 0; y < 5; y++)
            for (int z = 0; z < 64; z++) {
                int val = 0;
                for (int i = 0; i < row_n[y][z]; i++) {
                    int t = row_tidx[y][z][i];
                    if ((G.C3.basis_tmp[bi][t >> 6] >> (t & 63)) & 1) val ^= row_bvec[y][z][i];
                }
                for (int x = 0; x < 5; x++) if ((val >> x) & 1) B0u[x + 5*y] |= (1ULL << z);
            }
        uint64_t Mu[25];
        for (int y = 0; y < 5; y++)
            for (int x = 0; x < 5; x++) {
                int xp = pi_x(x, y), yp = pi_y(x, y);
                Mu[x + 5*y] = rol64(B0u[xp + 5*yp], 64 - RHO[x + 5*y]);
            }
        memcpy(G.C3.V0_M[bi], Mu, 25 * sizeof(uint64_t));
        uint64_t Mv[25], A1v[25], dA1[25];
        for (int l = 0; l < 25; l++) Mv[l] = G.C3.M0[l] ^ Mu[l];
        keccak_p(Mv, A1v, 1);
        for (int l = 0; l < 25; l++) dA1[l] = A1v[l] ^ A1_base[l];
        apply_L_state(dA1, G.C3.B1_basis[bi]);
    }

    int neq1 = 0;
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int dout = ACT_S[y][z]; if (!dout) continue;
            int din = 0;
            for (int x = 0; x < 5; x++) if ((G.C3.B1d[x + 5*y] >> z) & 1) din |= (1 << x);
            uint8_t m5[5], r5[5];
            int ne = chi_trans_eqs(din, dout, m5, r5);
            for (int e = 0; e < ne; e++) {
                int rhs = r5[e];
                uint64_t row[8] = {0};
                for (int x = 0; x < 5; x++) if ((m5[e] >> x) & 1) {
                    rhs ^= (int)((B1_base[x + 5*y] >> z) & 1);
                    for (int bi = 0; bi < dim_v0; bi++)
                        if ((G.C3.B1_basis[bi][x + 5*y] >> z) & 1) row[bi >> 6] ^= (1ULL << (bi & 63));
                }
                if (rhs != 0) { fprintf(stderr, "FATAL: non-zero homogeneous RHS!\n"); exit(3); }
                memcpy(G.C3.eqs[neq1++], row, 64);
            }
        }
    int dim_v = gf2_nullspace(G.C3.eqs, neq1, dim_v0, G.C3.basis_tmp);
    if (dim_v > 128) dim_v = 128;
    for (int k = 0; k < dim_v; k++) {
        memset(G.C3.V_basis[k], 0, 25 * sizeof(uint64_t));
        for (int bi = 0; bi < dim_v0; bi++)
            if ((G.C3.basis_tmp[k][bi >> 6] >> (bi & 63)) & 1)
                for (int l = 0; l < 25; l++) G.C3.V_basis[k][l] ^= G.C3.V0_M[bi][l];
    }

    uint64_t rng = 0x20261205deadbeefULL;
    for (int t = 0; t < 50; t++) {
        uint64_t M[25], Mb[25], A2_1[25], A2_2[25], B2_1[25], B2_2[25];
        memcpy(M, G.C3.M0, 25 * sizeof(uint64_t));
        for (int k = 0; k < dim_v; k++)
            if (xorshift32(&rng) & 1) for (int l = 0; l < 25; l++) M[l] ^= G.C3.V_basis[k][l];
        for (int l = 17; l < 25; l++) if (M[l] != 0) { fprintf(stderr, "FATAL: cap != 0\n"); exit(3); }
        if (((M[16] >> 56) & 0xFF) != 0x86) { fprintf(stderr, "FATAL: pad != 0x86\n"); exit(3); }
        for (int l = 0; l < 25; l++) Mb[l] = M[l] ^ G.C3.DM[l];
        keccak_p(M, A2_1, 2); keccak_p(Mb, A2_2, 2);
        apply_L_state(A2_1, B2_1); apply_L_state(A2_2, B2_2);
        for (int l = 0; l < 25; l++)
            if ((A2_1[l] ^ A2_2[l]) != CORE_A2[l] || (B2_1[l] ^ B2_2[l]) != CORE_B2[l]) {
                fprintf(stderr, "FATAL: V verification failed at trial %d!\n", t); exit(3);
            }
    }

    uint8_t eq_y[32], eq_z[32], eq_m[32], eq_r[32]; int n_r2 = 0;
    for (int i = 0; i < 10; i++) {
        int x3 = A3_PTS[i][0], y3 = A3_PTS[i][1], z3 = A3_PTS[i][2], din = 0;
        for (int x = 0; x < 5; x++) if ((CORE_B2[x + 5*y3] >> z3) & 1) din |= (1 << x);
        uint8_t m5[5], r5[5];
        int ne = chi_trans_eqs(din, 1 << x3, m5, r5);
        for (int e = 0; e < ne; e++) {
            eq_y[n_r2] = (uint8_t)y3; eq_z[n_r2] = (uint8_t)z3; eq_m[n_r2] = m5[e]; eq_r[n_r2] = r5[e]; n_r2++;
        }
    }

    if (dim_v < min_dim_v) {
        printf("[Stage C3] dim(V0)=%d w1=%d dim(V)=%d < target %d, retrying...\n", dim_v0, neq1, dim_v, min_dim_v);
        return dim_v;
    }
    int out_dim = dim_v >= 46 ? 46 : dim_v;
    FILE *f = fopen(out_h, "w");
    if (!f) { perror("fopen"); exit(4); }
    fprintf(f, "#pragma once\n#include <stdint.h>\n\n#define DIM_V %d\n#define NUM_R2_EQS %d\n\n", out_dim, n_r2);
    const char *names[5] = {"EXACT_M_BASE", "EXACT_DM", "EXACT_A2", "EXACT_B2", "EXACT_A3"};
    const uint64_t *sts[5] = {G.C3.M0, G.C3.DM, CORE_A2, CORE_B2, CORE_A3};
    for (int s = 0; s < 5; s++) {
        fprintf(f, "static const uint64_t %s[25] = {\n  ", names[s]);
        for (int l = 0; l < 25; l++) fprintf(f, "0x%016llxULL%s", (unsigned long long)sts[s][l], l < 24 ? ", " : "");
        fprintf(f, "\n};\n");
    }
    fprintf(f, "static const uint64_t EXACT_V_BASIS[DIM_V][17] = {\n");
    for (int k = 0; k < out_dim; k++) {
        fprintf(f, "  {");
        for (int l = 0; l < 17; l++) fprintf(f, "0x%016llxULL%s", (unsigned long long)G.C3.V_basis[k][l], l < 16 ? ", " : "");
        fprintf(f, "},\n");
    }
    fprintf(f, "};\ntypedef struct { uint8_t y, z, mask5, rhs; } ChiEq;\nstatic const ChiEq EXACT_R2_EQS[NUM_R2_EQS] = {\n");
    for (int e = 0; e < n_r2; e++) fprintf(f, "  {%u, %u, %u, %u},\n", eq_y[e], eq_z[e], eq_m[e], eq_r[e]);
    fprintf(f, "};\n");
    fclose(f);
    printf("[Stage C3 extract] n_t=%d dim(V0)=%d w1=%d dim(V)=%d (exported %d) 50/50 verified -> %s\n",
           n_t, dim_v0, neq1, dim_v, out_dim, out_h);
    return dim_v;
}

int main(int argc, char **argv) {
    const char *out_h = (argc > 1) ? argv[1] : "core28_v_lowmem.h";
    int n_strict = (argc > 2) ? atoi(argv[2]) : 43;
    int min_dim_v = (argc > 3) ? atoi(argv[3]) : 46;
    uint64_t confl_cap = (argc > 4) ? strtoull(argv[4], NULL, 0) : 100000ULL;
    init_tables_and_core28();
    for (int att = 0; att < 16; att++) {
        uint64_t seed = 0x2026120500000001ULL + (uint64_t)att * 0x9e3779b97f4a7c15ULL;
        build_stage_c_instance(n_strict, seed);
        int res = solve_cdcl(confl_cap);
        if (res != 1) continue;
        uint64_t M0[25], DM[25], B0d[25], B1d[25];
        extract_state(G.S.M0_v, M0);
        extract_state(G.S.DM_v, DM);
        extract_state(G.S.B0d_v, B0d);
        extract_state(G.S.B1d_v, B1d);
        int dv = run_c3_extract_and_write(M0, DM, B0d, B1d, out_h, min_dim_v);
        if (dv >= min_dim_v) return 0;
    }
    printf("[Stage C] Exhausted attempts without dim(V) >= %d\n", min_dim_v);
    return 1;
}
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

## Appendix D. Verbatim `/usr/bin/time -l` PMU/RSS Logs, `size -m`, `nm -u`, & Scalar ARM64 Opcode Histograms

All offline stages were compiled scalar-only on macOS ARM64 (`clang -O3 -fno-vectorize -fno-slp-vectorize`, zero external libraries, zero `malloc`). Artifact SHA-256 checksums:
- `scan_best_cores_lowmem.c`: `5664707148ce90c072da945353de1da94a256800cbdf29cb7447ced1008f6907` (`16,651` B)
- `stage_c_lowmem.c`: `5643582f0deef70c99b34e55506cf1ceba0133606a6fc2bdb48fc951ee9e766b` (`65,610` B)
- `test_core28_r34.c`: `0e0d1e95fe2bcb4f119421b22600520c3785e7686c7c55fdd9c49184e782d18e` (`2,760` B)
- `core28_v_lowmem.h`: `e54e5eb094573327140f10cb0f2c45a29aed7619dafa8681ddcd07dd0640be59` (`21,900` B; byte-for-byte parity verified between `-O3` and `-O3 -fno-vectorize -fno-slp-vectorize`)

### D.1 Stage P (`./scan_best_cores_novec`)
`size -m`: `__TEXT 15,353` B (seg `32,768`), `__DATA_CONST 56` B (seg `16,384`), `__DATA/__bss 463,873` B (seg `475,136`) -> `479,282` B exact; `-Wframe-larger-than=256`: `main = 18,944` B; `nm -u`: `___chkstk_darwin ___stack_chk_fail ___stack_chk_guard _bzero _memset _printf _putchar` (ZERO heap allocation!).
```text
Kept 10-bit cores = 796. Scanning ALL 796 cores x 6 shifts (O(1) 359 KiB hash)...

=== TOP 2 GLOBALLY SPARSEST A^(2) HITS ===
# 0: core= 28 min_w1=127 act_rows=59 D2_sl=11/64 w2=24 w3=19 w4=0 hw_a2=114 cp2=20 ks=[0,3,1,0,0,0,0,0,3,0]
     A3: (0,0,0) (0,4,0) (2,4,21) (2,2,21) (0,2,61) (0,3,61) (3,3,17) (3,1,17) (2,1,2) (2,0,2)
# 1: core= 41 min_w1=127 act_rows=59 D2_sl=11/64 w2=24 w3=19 w4=0 hw_a2=114 cp2=20 ks=[3,0,0,3,0,0,0,0,0,1]
     A3: (0,4,0) (0,0,0) (2,0,2) (2,1,2) (3,1,17) (3,3,17) (0,3,61) (0,2,61) (2,2,21) (2,4,21)

1.70 real         1.53 user         0.00 sys
             1966080  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                 299  page reclaims
                   1  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                 371  involuntary context switches
         11930184781  instructions retired
          5440381269  cycles elapsed
             1540408  peak memory footprint
```

### D.2 Stage C (`./stage_c_novec core28_v_lowmem_novec.h`, default `n_strict=43, min_dim_v=46, confl_cap=100000`)
`size -m`: `__TEXT 75,190` B (seg `81,920`), `__DATA_CONST 240` B (seg `16,384`), `__DATA/__bss 827,504` B (seg `835,584`) -> `902,934` B exact (`933,888` B segment-aligned); `-Wframe-larger-than=256`: `main = 32,544` B, `build_stage_c_instance = 33,104` B (`+2,048` B leaf margin -> `67,696` B); `nm -u`: `___chkstk_darwin ___memcpy_chk ___memset_chk ___stack_chk_fail ___stack_chk_guard ___stderrp _atoi _bzero _exit _fclose _fopen _fprintf _fwrite _memcpy _memmove _memset _memset_pattern16 _perror _printf _strtoull` (ZERO heap allocation!; output `core28_v_lowmem_novec.h` is byte-identical to `core28_v_lowmem.h`, SHA-256 `e54e5eb094573327140f10cb0f2c45a29aed7619dafa8681ddcd07dd0640be59`).
```text
[Stage C build] nvars=19865 nxors=13915 nands=5390 g_occ=61410 (sizeof(G)=824544 B)
[Stage C TIMEOUT] conflicts=100000
[Stage C build] nvars=19865 nxors=13915 nands=5390 g_occ=61410 (sizeof(G)=824544 B)
[Stage C TIMEOUT] conflicts=100000
[Stage C build] nvars=19865 nxors=13915 nands=5390 g_occ=61410 (sizeof(G)=824544 B)
[Stage C TIMEOUT] conflicts=100000
[Stage C build] nvars=19865 nxors=13915 nands=5390 g_occ=61410 (sizeof(G)=824544 B)
[Stage C TIMEOUT] conflicts=100000
[Stage C build] nvars=19865 nxors=13915 nands=5390 g_occ=61410 (sizeof(G)=824544 B)
[Stage C SAT!] conflicts=84627 learnt=1947 lpool=25771
[Stage C3 extract] n_t=476 dim(V0)=180 w1=139 dim(V)=48 (exported 46) 50/50 verified -> core28_v_lowmem_novec.h

31.66 real        31.26 user         0.13 sys
             2424832  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                 327  page reclaims
                   1  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                5682  involuntary context switches
        282485646772  instructions retired
        106516202566  cycles elapsed
             1950008  peak memory footprint
```

### D.3 Stage R34 (`./test_core28_r34`)
`size -m`: `__TEXT 1,785` B, `__DATA_CONST 32` B, `__DATA 8` B -> `1,825` B exact; `-Wframe-larger-than=256` + `otool -tv`: `main = 496` B, `_keccak_round = 144` B (`640` B total stack); `nm -u`: `___stack_chk_fail ___stack_chk_guard _log2 _printf` (ZERO heap allocation!).
```text
CORE #28 empirical R3+R4 full 256-bit SHA3-256 collisions: 438 / 4000000 (p = 2^-13.16)

0.36 real         0.21 user         0.00 sys
             1474560  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                 269  page reclaims
                   1  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                  41  involuntary context switches
          3403132387  instructions retired
           927329782  cycles elapsed
             1081656  peak memory footprint
```

### D.4 macOS ARM64 `noop` Baseline (`int main(void){return 0;}`, `clang -Os`)
Demonstrates the fixed `1,458,176` B (`1424 KiB`) macOS `dyld`/`libSystem` OS shared-page RSS baseline (`1,065,272` B = `1040 KiB` footprint) on empty 8-byte `__text` binaries:
```text
0.14 real         0.00 user         0.00 sys
             1458176  maximum resident set size
                   0  average shared memory size
                   0  average unshared data size
                   0  average unshared stack size
                 263  page reclaims
                   0  page faults
                   0  swaps
                   0  block input operations
                   0  block output operations
                   0  messages sent
                   0  messages received
                   0  signals received
                   0  voluntary context switches
                   5  involuntary context switches
            11225457  instructions retired
             6020930  cycles elapsed
             1065272  peak memory footprint
```

### D.5 Scalar-Only Static & Hot-Loop ARM64 Disassembly Opcode Histograms (`otool -tv`)
- **`scan_best_cores_novec` (`3,637` static instructions):** `1,659` (`45.6%`) 1-primitive simple ALU/branch; `1,693` (`46.5%`) $\le 2$-primitive mem/addr/csel/call/ldp; `285` (`7.8%`) $\le 4$-primitive (`57` mul/div `1.57%`, `228` bitop/simd `6.27%`). Conservative 1/2/4-weighted static factor = **`1.701× < 2.0×`** (`11.93B × 1.701 ≈ 20.29B < 24.00B` charged). The hot inner 16-bit hash-probe loop executes exclusively `eor`/`and`/`lsr`/`ldr`/`cmp`/`b` (integer `% 9`/`/= 9` executes only on `~1/2^{14}` 30-bit matches); `_dfs_p45` (`140` insns) has `0` mul/div, `0` FP, `0` SIMD.
- **`stage_c_novec` (`17,734` static instructions):** `10,343` (`58.3%`) 1-primitive simple ALU/branch; `5,811` (`32.8%`) $\le 2$-primitive mem/addr/csel/call/ldp; `1,580` (`8.9%`) $\le 4$-primitive (`142` mul/div `0.80%`, `1,438` bitop/simd `8.11%`). Conservative 1/2/4-weighted static factor = **`1.595× < 2.0×`** (`282.49B × 1.595 ≈ 450.56B < 566.00B` charged). Per-function disassembly of the dynamic CDCL hot path confirms even lower expansion (`0` FP across the entire binary; `0` mul/div and `0` SIMD across all BCP propagators):
  - `_propagate` (`585` insns): **`1.258×`** (`434` 1-prim, `151` 2-prim, `0` 4-prim)
  - `_prop_ddt_row` (`1,310` insns): **`1.224×`** (`1,021` 1-prim, `287` 2-prim, `2` 4-prim, `0` mul/div/FP/SIMD)
  - `_prop_b1d_row` (`474` insns): **`1.293×`** (`359` 1-prim, `103` 2-prim, `12` 4-prim, `0` mul/div/FP/SIMD)
  - `_get_reason_lits` (`1,329` insns): **`1.251×`** (`1,016` 1-prim, `303` 2-prim, `10` 4-prim, `0` mul/div/FP/SIMD)
  - `_ddt_is_unsat` (`200` insns): **`1.190×`** (`162` 1-prim, `38` 2-prim, `0` 4-prim)
  - `_main` (inlined analyze/decide/GC, `8,737` insns): **`1.389×`** (`5,459` 1-prim, `3,216` 2-prim, `62` 4-prim: `39` mul/div `0.45%`, `0` FP, `13` SIMD `0.15%`).
