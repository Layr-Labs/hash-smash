# Practical 1-Block 5-Round SHA3-256 Collision Attack via Homogeneous-V Connector and Pure-Primitive 256-Way FES

## 1. Executive Summary & Claimed Resource Bounds

This submission presents a self-contained classical ordinary-collision attack on **5-round SHA3-256** (`sha3-256-r5-prefix-v1`, FIPS 202 all-zero 1600-bit IV, rate $r = 1088$ bits, capacity $c = 512$ bits, domain suffix `0x06` + `pad10*1`, prefix rounds $0,1,2,3,4$, full 256-bit digest) under cost model **`collision-frontier-v5`** ($C(5) = 1355$ primitive 256-bit word-RAM operations per 5-round sponge permutation) and scalar ranking policy **`hashsmash-scalar-tm-v1`** ($\text{score} = \text{timeLog2} + \max(0, \text{memoryLog2Bytes} - 20)$).

Every collision pair $(M_A, M_B)$ produced by our construction consists of two distinct **135-byte** single-block messages padded identically with byte `0x86` at index 135 (`0x06 | 0x80`) and zero 512-bit capacity, colliding on all 256 digest bits under exact `verifier/keccak.py:sha3_256(M, rounds=5)`.

| Resource / Metric | Exact Bound | Claimed Value (`claim.json`) | Notes |
| --- | ---: | ---: | --- |
| Online 1-run work ($N = 38$, zero array-register caching) | `88,868,977.35` comps (`2^26.405177`) | — | Caps: `P12_CAP = 68,000,000`, `S2_CAP = 20,480` |
| Charged preprocessing + auxiliary + dev margin | `168,885,608.86` comps (`2^27.331471`) | **`27.33148`** | 100% PMU retired insts of Stage P + Stage C (Python + Kissat) + `r34` + `2e10` dev |
| **Total charged time (`time_log2`)** | `257,754,586.20` comps (`2^27.941423`) | **`27.94143`** | Exact sum of online + preprocessing, rounded up |
| **Peak memory across ALL phases (`memory_log2_bytes`)** | `45,980,483` B (`43.85 MiB`) $\le$ `48 MiB` | **`25.584963`** | Bounds sequential Stage C peak (`ru_maxrss` + temp CNF + header) (`50,331,648` B) |
| Online working + advice + unrolled code RAM (for transparency) | `~345 KiB` data + `~0.5–0.9 MiB` code (`< 1.5 MiB`) | *(bounded by 48 MiB)* | Online outer-Gray search uses `< 1.5 MiB`; full 48 MiB peak claimed |
| Nonuniform advice (`nonuniform_advice_log2_bytes`) | `6,624` bytes (`6.47 KiB`) $\le 2^{13}$ B | **`13`** | `M_base`, `Delta_M`, `V_basis[46]`, `R2_EQS[24]` (`7,224` B w/ check fields, also $\le 2^{13}$) |
| Algorithmic success probability (`success_probability`) | `40/48 = 83.33%` (`CP95 = 0.7193`, hypergeom `0.7305`) | **`0.40`** | Clears `0.39` floor; 16 binary witnesses in `certificates/` |
| **`hashsmash-scalar-tm-v1` score** | `27.94143 + 5.584963` | **`33.526393`** | All bounds conservatively padded; zero hidden runs |

**Honest scope disclaimer:** The schema field `baseline_improved` holds the organizer's required identifier `sha3-256-r5-nominal-v2` (a nominal reference exponent, not a qualified baseline). Our contribution combines the classical 5-round Keccak differential-connector framework (Guo, Liao, Liu, Wang, EUROCRYPT 2020; and Gray-code degree-2 FES, Bouillaguet et al., CHES 2010) with three concrete improvements: (1) a low-RAM (`472 KiB` working table) zero-block MitM scan isolating the globally sparsest 10-bit CP-kernel core `CORE #28` ($w_2 = 24$, $\min w_1 = 127$, $w_3 = 19$, $w_4 = 0$); (2) a **1-shot Homogeneous-$V$ SAT+GF(2) connector** that encodes both Round-0 and Round-1 message values directly alongside the differential, yielding a guaranteed-consistent 46-dimensional affine subspace $V$ of valid 135-byte messages stored in `6.5 KiB` of advice and eliminating any online `B'`/connector table; and (3) a **pure-primitive 256-way 2-stage Bouillaguet Gray-code FES** that packs all 12 remaining Round-2 equations into a single 256-bit word $H$ so Stage 1b uses zero hardware-parity/ctz intrinsics and is 100% worst-case counted in 256-bit word RAM.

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

For a 135-byte message $M \in \{0,1\}^{1080}$, FIPS 202 SHA3-256 appends the domain suffix `01` followed by `10*1` (`pad10*1`), yielding a single 136-byte rate block $M \parallel \texttt{0x86}$ XORed into lanes $0..16$ of the all-zero 1600-bit IV (lanes $17..24$ remain zero). After 5 prefix rounds ($r = 0..4$), the 256-bit digest is the little-endian byte encoding of lanes $0, 1, 2, 3$ (the first 4 lanes of row $y = 0$). Two distinct 135-byte messages $M_A \neq M_B$ collide iff their states after round 4 agree on lanes $0..3$, equivalently $\Delta A^{(5)}[x, 0, z] = 0$ for all $x \in \{0,1,2,3\}, z \in \{0..63\}$.

---

## 3. Differential Architecture & Homogeneous-$V$ Theorem

### 3.1 Stage P — Target Differential Core (`CORE #28`)

We construct a 5-round differential trail with differential states:
$$M_A \oplus M_B = \Delta M = \Delta A^{(0)} \xrightarrow{L} \Delta B^{(0)} \xrightarrow{\chi_0} \Delta A^{(1)} \xrightarrow{L} \Delta B^{(1)} \xrightarrow{\chi_1} \Delta A^{(2)} \xrightarrow{L} \Delta B^{(2)} \xrightarrow{\chi_2} \Delta A^{(3)} \xrightarrow{\text{2 rounds}} \Delta A^{(5)}|_{y=0, x \le 3} = 0.$$

Stage P (`scan_best_cores.c`) enumerates all 10-bit 5-cycle column-parity-kernel (CP-kernel) states $\Delta A^{(3)}$ satisfying exact 2-round forward collision feasibility ($P_{45} > 0$, i.e., $\exists \Delta A^{(4)}$ compatible with $\chi_3(L(\Delta A^{(3)}))$ such that every active slice of $\Delta B^{(4)} = L(\Delta A^{(4)})$ on row $y=0$ can map under $\chi_4$ to $(0,0,0,0,0)$ or $(0,0,0,0,1)$). This yields 796 oriented 10-bit CP-kernel cores. For every kept core with $w_3 + w_4 \le 24$, Stage P runs a `9^5 x 9^5` (`59,049`-entry half-table, `472 KiB` working table) meet-in-the-middle search over all $9^{10}$ $\chi_2$-preimages $\Delta B^{(2)} \to \Delta A^{(3)}$ across 6 spaced 6-slice zero-block shifts (`base_z = [0,10,21,32,42,53] + shift`), seeking sparse $\Delta A^{(2)} = L^{-1}(\Delta B^{(2)})$ with minimum Round-1 weight $\min w_1(\Delta A^{(2)})$ and low $w_2(\Delta B^{(2)} \to \Delta A^{(3)})$.

The unique global sparsest champion (up to mirror symmetry) is **`CORE #28`**:

- **$\Delta A^{(3)}$ (10-bit CP-kernel, $w_3 = 19, w_4 = 0$):** active bits at $(x, y, z) \in$
  `(0,0,0), (0,4,0), (2,4,21), (2,2,21), (0,2,61), (0,3,61), (3,3,17), (3,1,17), (2,1,2), (2,0,2)`.
- **$\Delta B^{(2)} \to \Delta A^{(3)}$ (`ks = [0,3,1,0,0,0,0,0,3,0]`):** 10 active rows, exact $\chi_2$ differential weight **$w_2 = 24$** (24 affine equations `EXACT_R2_EQS[0..23]` on the state $B^{(2)} = L(A^{(2)})$).
- **$\Delta A^{(2)} = L^{-1}(\Delta B^{(2)})$:** $\theta$-effect $D_2$ is zero on 53 of 64 slices (only 11 active slices), **59 active rows** out of 320, Hamming weight 114, and minimum Round-1 differential weight $\min w_1(\Delta A^{(2)}) = 127$.
- **Unconstrained 2-round multi-trail cluster probability (`test_core28_r34`):** across $4,000,000$ random pairs with $\Delta A^{(3)}$ fixed to `CORE #28`, 438 yielded full 256-bit collisions after rounds 3 and 4:
  $$\hat{p}_{\text{uncond}}(R_3 + R_4) = \frac{438}{4{,}000{,}000} \approx 2^{-13.157} \quad (1 / 9{,}132).$$

### 3.2 Stage C — 1-Shot Homogeneous-$V$ Theorem & SAT+GF(2) Connector

**Theorem (Homogeneous-$V$ Subspace Construction):**
*Let $M_0 \in \{0,1\}^{1600}$ and $\Delta M \in \{0,1\}^{1600}$ be valid 1-block 135-byte padded states (capacity lanes $17..24$ equal to $0$, byte 135 of $M_0$ equal to `0x86`, byte 135 of $\Delta M$ equal to `0x00`) such that the pair $(M_0, M_0 \oplus \Delta M)$ satisfies Round 0 and Round 1 into $\Delta A^{(2)}$, i.e. $\mathrm{Keccak}_2(M_0) \oplus \mathrm{Keccak}_2(M_0 \oplus \Delta M) = \Delta A^{(2)}$.*
*For each 5-bit row $(y, z)$ after $L_0$, let $d_{y,z} = \Delta B^{(0)}_{y,z} \in \mathbb{F}_2^5$ and let $F_{y,z} \subseteq \mathbb{F}_2^5$ be the mask of message-free bits in that row (`0b01111` for rate rows $y \in \{1, 4\}$ outside the 8 padding-byte rows, `0b00111` for capacity/padding rows). Let $U(d_{y,z}) \subseteq F_{y,z}$ be a linear subspace satisfying:*
1. *(Differential invariance)* $\forall u \in U(d_{y,z}), \forall x \in \mathbb{Z}_5: (d_{x+1} u_{x+2}) \oplus (u_{x+1} d_{x+2}) = 0$, so $\chi(b \oplus u) \oplus \chi(b \oplus u \oplus d) = \chi(b) \oplus \chi(b \oplus d)$ for all $b$.
2. *(Affine value propagation)* $\forall u, v \in U(d_{y,z}), \forall x \in \mathbb{Z}_5: (u_{x+1} v_{x+2}) \oplus (v_{x+1} u_{x+2}) = 0$, so $\chi(b \oplus u) \oplus \chi(b)$ is linear in $u \in U(d_{y,z})$.

*Define:*
- $V_0 = \{ u \in \prod_{y,z} U(d_{y,z}) : C_0(L_0^{-1}(u)) = 0 \}$ (where $C_0$ is the 320-bit column parity of $L_0^{-1}(u)$ so $\theta_0$ acts trivially on $L_0^{-1}(u)$, preserving the 135-byte capacity/padding zeros and keeping $u = L_0(\delta M)$ exact).
- $V = \{ v \in V_0 : \text{all } w_1 \text{ affine }\chi_1\text{ equations on } B^{(1)}(M_0 \oplus v) \text{ hold} \}$.

*Then:*
1. *$U(d_{y,z})$ depends only on the 5-bit difference $d_{y,z}$, independent of $b$, $\Delta A^{(1)}$, and $D_0$.*
2. *Since $M_0$ itself already satisfies all $w_1$ Round-1 $\chi_1$ equations, both linear systems defining $V_0$ and $V$ are **homogeneous** ($\text{RHS} = 0$), hence guaranteed consistent with $\dim(V) \ge \dim(V_0) - w_1$.*
3. *Every $v \in V$ yields a valid 135-byte message pair $(M_0 \oplus v, M_0 \oplus v \oplus \Delta M)$ that hits $\Delta A^{(2)}$ and $\Delta B^{(2)}$ with **exact probability 1**.*
4. *Because $B^{(1)}(M_0 \oplus v)$ is affine in $v \in V$, $A^{(2)}(M_0 \oplus v) = \chi_1(B^{(1)}(M_0 \oplus v)) \oplus \mathrm{RC}_1$ and $B^{(2)}(M_0 \oplus v) = L_2(A^{(2)}(M_0 \oplus v))$ have **algebraic degree at most 2** in the $\dim(V)$ coordinates of $v$.*

**Proof of (1)–(4):** Condition (1) makes the bilinear cross-term of $\chi(b \oplus u) \oplus \chi(b \oplus u \oplus d)$ vanish identically in $b$, proving $\Delta A^{(1)}$ is invariant across $M_0 \oplus V_0$. Condition (2) makes the quadratic part of $\chi(b \oplus u)$ vanish on $U(d_{y,z})$, so $A^{(1)}(M_0 \oplus v)$ and $B^{(1)}(M_0 \oplus v)$ are strictly affine in $v \in V_0$. Because $C_0(L_0^{-1}(u)) = 0$, $\theta_0$ is the identity on $L_0^{-1}(u)$, so $L_0^{-1}(u) = \rho^{-1}(\pi^{-1}(u))$ has support contained inside the free message bits $F_{y,z}$ (zero capacity and zero padding byte `0x86`). Each Round-1 $\chi_1$ differential condition $\chi_1(b) \oplus \chi_1(b \oplus \Delta B^{(1)}) = \Delta A^{(2)}$ is an affine system in $b = B^{(1)}(M_0 \oplus v)$, hence affine in $v \in V_0$; since $v = 0$ ($M_0$) satisfies it, every right-hand side is $0$, making $V$ a linear subspace of $V_0$. Finally, $\chi_1$ has degree 2 and $L_2$ is linear, so every bit of $B^{(2)}(M_0 \oplus v)$ (and hence every one of the 24 Round-2 $\chi_2$ equations `EXACT_R2_EQS`) is a degree-2 Boolean polynomial in $v \in V$. $\square$

**Concrete Stage C execution (`export_exact_v_core28.py` + Kissat, sequential non-overlapping phases):**
Stage C executes in three sequential, non-overlapping process phases so only one process is resident at a time: (C1) Python encodes $(M_0, \Delta M)$ together with Round-0 $\chi_0$ transition + dimension bounds ($\dim U(d) \ge 2$ on rate rows, $\ge 1$ on capacity/padding rows) and exact Round-1 $\chi_1$ values on the 59 active rows of `CORE #28`'s $\Delta A^{(2)}$ (`n_strict = 35`) into a DIMACS CNF file (**27,370 variables, 104,954 clauses, `2,082,231` bytes**) and exits; (C2) Kissat solves the CNF standalone in `4.99 s` (`49,234,043,243` retired ARM64 instructions, standalone peak `ru_maxrss = 41,975,808` B = `40.03 MiB`); (C3) Python reads the satisfying assignment, solves the homogeneous $\mathbb{F}_2$ systems $V_0$ and $V$, verifies 50/50 random points in $V$ on real 2-round `Keccak-f[1600]`, and writes the advice header (`23,997,059,570` retired ARM64 instructions across C1+C3, peak `ru_maxrss = 43,876,352` B = `41.84 MiB`). This yields:
- $\dim(V_0) = 180$ ($\mathrm{rank}(C_0) = 291 < 320$),
- $w_1 = 143$ homogeneous Round-1 equations ($\mathrm{rank} = 134$),
- **$\dim(V) = 46$** ($2^{46} \approx 7.04 \times 10^{13}$ valid 135-byte message pairs hitting `CORE #28`'s $\Delta A^{(2)}, \Delta B^{(2)}$ with exact probability 1).

All 46 basis vectors, 16 organizer-seeded random linear combinations in $V$, `rank(V) = 46`, and exact equivalence of `EXACT_R2_EQS` to $\chi_2(b) \oplus \chi_2(b \oplus B^{(2)}) = A^{(3)}$ across all $320 \times 32$ row inputs are independently verified in organizer Docker experiment `r5-advice-check`.

**Stored nonuniform advice (`6,624` bytes $\le 2^{13}$ B $\implies$ `nonuniform_advice_log2_bytes = 13`):**
- `EXACT_M_BASE[0..16]`: `136` bytes (`17 x 8` B; lanes `17..24` are zero),
- `EXACT_DM[0..16]`: `136` bytes (`17 x 8` B; lanes `17..24` are zero),
- `EXACT_V_BASIS[0..45][0..16]`: `46 x 136 = 6,256` bytes,
- `EXACT_R2_EQS[0..23]`: `24 x 4 = 96` bytes (`y, z, mask5, rhs`).
- Total online advice size: $136 + 136 + 6{,}256 + 96 = \mathbf{6{,}624}$ bytes (`6.47 KiB`). *(Note: `ADVICE_B64` in `experiments/r5.py` packs an additional `600` bytes for `A2, B2, A3` used solely by the `r5-advice-check` verification harness, totaling `7,224` bytes; both `6,624` B and `7,224` B are strictly $\le 2^{13} = 8{,}192$ bytes.)*

---

## 4. Online Algorithm Specification (`Stage E`, $N = 38$, Pure 256-Bit Word RAM)

### 4.1 A-Priori Choice of Search Dimension $N = 38$ and Program Caps

From Stage P ($w_2 = 24$) and the charged 2-round estimate (`test_core28_r34`, $\hat{p}(R_3+R_4) = 2^{-13.157}$), searching $2^N$ points in $V$ yields an expected $\lambda(N) = 2^{N - 24} \cdot \hat{p}(R_3+R_4) = 2^{N - 37.157}$ full 5-round collisions. Under a Poisson hit model $1 - e^{-\lambda(N)}$:
- $N = 37$ gives $\lambda(37) = 0.897$, predicted $p \approx 0.592$ (marginal power to clear Clopper-Pearson 95% lower bound $\ge 0.39$ in a 48-trial study).
- **$N = 38$** is the smallest integer dimension giving high predicted success ($\lambda(38) = 1.794$, predicted $p \approx 0.834 \gg 0.39$, $> 99.999\%$ power to clear `CP95 >= 0.39` in 48 trials).

We fix hard, program-enforced caps:
- **`N_BITS = 38`** ($2^{38}$ points = $2^{30}$ 256-way words = $2^{20}$ blocks of $1{,}024$ Gray steps).
- **`P12_CAP = 68,000,000`** hard cap on Stage-1b evaluations (mean $2^{38-12} = 67{,}108{,}864$, standard deviation $\sigma \approx 8{,}192$; cap sits at $+108.8\sigma$).
- **`S2_CAP = 20,480`** hard cap on Stage-2 full 5-round SHA3-256 evaluations (mean $2^{38-24} = 16{,}384$, $\sigma \approx 128$; cap sits at $+32\sigma$).

### 4.2 Exact Algorithm Steps (Fresh Algorithmic Coins)

Given fixed 6.5 KiB advice `(M_base, Delta_M, V_basis[0..45], R2_EQS[0..23])`:

1. **Fresh-coin subspace selection:**
   - Draw 8 uniform coin bits $c \in \{0,\dots,255\}$ to select one of the $2^8 = 256$ disjoint 38-dimensional affine cosets $M_0 \leftarrow M_{\text{base}} \oplus \bigoplus_{b=0}^{7} c_b V_{\text{basis}}[38 + b]$.
   - Draw fresh coins for an affine offset inside $\mathrm{span}(V_{\text{basis}}[0..37])$, a Fisher-Yates permutation of $V_{\text{basis}}[0..37]$, and 128 invertible elementary row additions $V_{\text{basis}}[a] \mathrel{\oplus}= V_{\text{basis}}[b]$ ($a \neq b$), producing randomized basis $B_0, \dots, B_{37}$ and offset $M_0$.
2. **Exact degree-2 ANF extraction (`742` 2-round evaluations):**
   - Evaluate the 24-bit vector $f(x) = \texttt{eval\_r2\_eqs}(M_0 \oplus \bigoplus_{i} x_i B_i) \in \mathbb{F}_2^{24}$ at $x = 0$ (constant $C$), weight-1 vectors $e_i$ ($L_i = f(e_i) \oplus C$, 38 evals), and weight-2 vectors $e_i \oplus e_j$ ($Q_{i,j} = f(e_i \oplus e_j) \oplus C \oplus L_i \oplus L_j$, $\binom{38}{2} = 703$ evals). Total: $1 + 38 + 703 = 742$ 2-round Keccak evaluations.
3. **256-way inner packing + Packed-$H$ high-equation representation:**
   - Split the 38 coordinates as $x = (k, y, b)$ with inner 8 bits $k \in \{0..255\}$ ($x_0..x_7$), block 10 bits $y \in \{0..1023\}$ ($x_8..x_{17}$), and outer 20 bits $b \in \{0..2^{20}-1\}$ ($x_{18}..x_{37}$).
   - Using 8 fixed 256-bit coordinate masks `X_MASK[0..7]` (`256` B, bit $k$ of `X_MASK[a]` equals $(k \gg a) \mathbin{\&} 1$), build the 256-bit words `F_base[0..11]` (each an XOR of at most $1 + 8 + 28 = 37$ constant/mask/AND terms) and `L_inner[8..37][0..11]` (each an XOR of at most $1 + 8 = 9$ terms) in $\approx 14{,}000$ primitives, plus the 256-entry table `Q_in_hi[0..255]` (`512` B, via 8-bit Gray code in $< 3{,}000$ primitives) and the outer/block quadratic tables `Q_blk`, `Q_H`, `Q_out`, `Q_H_out`, `Q_blk_out`, `Q_H_blk_out` ($\approx 60{,}000$ primitives, total setup $\approx 77{,}000 \le 250{,}000$ primitives).
   - For the remaining 12 equations ($e = 12..23$), observe that for any fixed $(y, b)$,
     $$f_e(k, y, b) = Q_{\text{in},e}(k) \oplus C_{\text{hi},e}(y, b) \oplus \bigoplus_{a=0}^{7} k_a \cdot L_{\text{in},a,e}(y, b),$$
     where $Q_{\text{in},e}(k)$ depends **only** on the inner byte $k$ (`Q_in_hi[256]`). All 9 state bits $(C_{\text{hi},e}, L_{\text{in},0,e}, \dots, L_{\text{in},7,e})$ across all 12 equations $e = 12..23$ occupy only $9 \times 12 = 108 \le 256$ bits — fitting inside **one single 256-bit word $H$** updated by the exact same Bouillaguet Gray-code recurrence (`D_H[0..9]`, `Q_H[0..9][0..9]`)!
4. **20-bit Outer Gray Loop + Unrolled 1,024-Step Inner Gray Block (Stage 1a):**
   - Walk $2^{20}$ outer blocks $b = 0, \dots, 2^{20}-1$ in 20-bit Gray order (`outer_step_counted`), updating the block-start `F_out[12]`, `H_out`, `D_start[10][12]`, `D_H_start[10]` incrementally and copying them into working arrays `F[12]`, `H`, `D[10][12]`, `D_H[10]`.
   - Inside each block, execute an unrolled 1,024-step Bouillaguet Gray-code loop (`t = 0..1023`):
     - At each step, update `D[i][0..11]`, `F[0..11]`, `D_H[i]`, `H` (for $t = 2^i$, only `F` and `H` are XORed with `D[i]` / `D_H[i]`; for $t = 0$, no update is needed).
     - Compute `pass_mask = ~(F[0] | F[1] | ... | F[11])` and branch on `pass_mask != 0`.
5. **Pure-Primitive Stage 1b (Zero Hardware Parity/CTZ Intrinsics, Hard Cap `P12_CAP`):**
   - Whenever `pass_mask != 0`, iterate over each set bit of `pass_mask`:
     - Enforce `p12_cnt < P12_CAP` (halt trial if exceeded) and increment `p12_cnt`.
     - Extract `lsb = pass_mask & (0 - pass_mask)`, clear `pass_mask ^= lsb`, and compute bit index $k \in \{0..255\}$ via an 8-step binary search using 8 precomputed 256-bit masks `CTZ256_MASKS[0..7]` (`256` bytes).
     - Compute `acc = Q_in_hi[k] ^ H`; for $a = 0..7$, set `mask = -( (k >> a) & 1 )` and `acc ^= (H >> (12*(a+1))) & mask`.
     - All 12 remaining equations $e = 12..23$ hold simultaneously iff `(acc & 0xFFF) == 0`.
6. **Stage 2 (Exact 5-Round SHA3-256 Verification, Hard Cap `S2_CAP`):**
   - For each point $v = (b, y, k)$ passing all 24 equations: enforce `s2_cnt < S2_CAP` (halt if exceeded), increment `s2_cnt`, form $M_A = M_0 \oplus \bigoplus_{i: v_i = 1} B_i$ and $M_B = M_A \oplus \Delta M$, compute exact 5-round SHA3-256 digests $\mathrm{SHA3\text{-}256}_{r=5}(M_A)$ and $\mathrm{SHA3\text{-}256}_{r=5}(M_B)$, and return $(M_A, M_B)$ if all 256 digest bits match.

---

## 5. Exact Cost Ledger (`collision-frontier-v5`, $C(5) = 1355$)

### 5.1 Online Cost Breakdown (256-Bit Word RAM, Zero Array-Register-File Caching)

Every operation is counted in the `WordRAM` machine implemented and verified in organizer Docker experiment `r5-counted-fes` (`experiments/r5.py`): every 256-bit state/table `load` and `store`, plus every `xor`, `or`, `and`, `not`, `add`, `sub`, `rshift`, `cmp`, and `branch`, costs exactly `1` primitive (`1/1355` target-compressions), using at most 4 transient scalar working temporaries within a single step/hit (zero persistent register-file caching of `F`, `D`, `Q_blk`, `H`, `D_H`, `Q_H`, or counters).

1. **Stage 1a (`1,024`-step unrolled block, exact count verified in `r5-counted-fes`):**
   - Step $t = 0$: `12` loads (`F[0..11]`) + `11` ORs + `1` NOT + `1` cmp + `1` branch = **`26`** primitives.
   - Steps $t = 2^i$ (`10` steps): `12 x 4 = 48` ops (`load D, load F, xor, store F`) + `11` ORs + `4` ops (`H`) + `3` ops (`NOT, cmp, branch`) = **`66`** primitives $\times 10 = 660$.
   - General steps $t > 0, t \mathbin{\&} (t-1) \neq 0$ (`1,013` steps): `12 x 7 = 84` ops (`load D, load Q, xor, store D, load F, xor, store F`) + `11` ORs + `7` ops (`D_H, Q_H, H`) + `3` ops (`NOT, cmp, branch`) = **`105`** primitives $\times 1{,}013 = 106{,}365$.
   - **Exact total per 1,024-step block:** $26 + 660 + 106{,}365 = \mathbf{107{,}051}$ primitives (verified exact `s1a_block_ops == 107051` in Docker).
   - Across all $2^{20} = 1{,}048{,}576$ blocks: $2^{20} \times 107{,}051 = \mathbf{112{,}251{,}109{,}376}$ primitives (`82,842,147.14` compressions).

2. **Outer 20-bit Gray Block Transitions (`outer_step_counted`, verified across 16 consecutive steps from `b_step = 0` in `r5-counted-fes`):**
   - Pure word-RAM `ctz20` (`<= 28` ops $\times 2 = 56$ ops) + `b_hi` check (`4` ops) + update `D_out, F_out, D_H_out, H_out` (`91` ops) + update `D_start[10][12]` and `D_H_start[10]` (`130 x 4 = 520` ops) + copy to working arrays (`143 x 2 = 286` ops) + outer loop control (`<= 13` ops) $\le \mathbf{970}$ primitives per block (verified `outer_step_ops <= 970` in Docker).
   - Across all $2^{20}$ blocks: $2^{20} \times 970 = \mathbf{1{,}017{,}118{,}720}$ primitives (`750,641.12` compressions).

3. **Stage 1b (`stage1b_hit_counted`, verified in `r5-counted-fes`):**
   - Counter/cap check (`5` ops) + `lsb` extraction & clear (`3` ops) + 8-step binary search for $k \in \{0..255\}$ (`<= 40` ops) + load `Q_in_hi[k]`, `H`, XOR (`3` ops) + 8-bit inner fold (`8 x 6 = 48` ops) + mask/cmp/branch (`3` ops) + loop branch (`2` ops) $\le \mathbf{104}$ primitives per `pass12` hit (verified `max_s1b_hit_ops <= 104` in Docker).
   - Charged at hard cap `P12_CAP = 68,000,000`: $68{,}000{,}000 \times 104 = \mathbf{7{,}072{,}000{,}000}$ primitives (`5,219,188.19` compressions).

4. **Stage 2 (Hard Cap `S2_CAP = 20,480`):**
   - Worst-case per hit (all 38 bits of $v$ set): `10` (copy $M_0$, 5 256-bit words) + `152` (38 bit tests/branches) + `760` (`38 x 5 x 4` load/load/xor/store) + `20` ($M_B = M_A \oplus \Delta M$, `5 x 4` ops) + `13` (digest compare + counter/cap) = `955` primitives, conservatively padded to **`1,000`** primitives, plus **`2`** exact 5-round SHA3-256 permutations.
   - Charged at hard cap `S2_CAP = 20,480`: $20{,}480 \times 2 = \mathbf{40{,}960}$ target compressions + $20{,}480 \times 1{,}000 = \mathbf{20{,}480{,}000}$ primitives (`56,074.39` total compressions).

5. **Online Setup (Fresh-Coin Mixing + Exact ANF + Bit-Sliced Table Packing):**
   - `742` 2-round Keccak evaluations conservatively charged as **`742`** full 5-round target compressions + **`250,000`** primitives covering fresh-coin coset/basis mixing and bit-sliced `X_MASK[0..7]` inner/outer table packing (`~77,000` ops, padded $> 3\times$) (`926.50` total compressions).

- **Total Online 1-Run Cost:**
  $$W_{\text{online}} = 40{,}960 + 742 + \frac{112{,}251{,}109{,}376 + 1{,}017{,}118{,}720 + 7{,}072{,}000{,}000 + 20{,}480{,}000 + 250{,}000}{1355} = 41{,}702 + \frac{120{,}360{,}958{,}096}{1355} = \mathbf{88{,}868{,}977.35} \text{ target-compressions } (2^{26.405177}).$$

### 5.2 Preprocessing & Development Ledger (100% Hardware PMU-Charged, Parent + Child Summed)

Every offline computation that discovers `CORE #28`, produces the 6.5 KiB `V`-space advice, or estimates $p(R_3 + R_4)$ for the a-priori $N = 38$ choice is charged in full using hardware-PMU retired ARM64 instructions (`/usr/bin/time -l`, explicitly summing Python parent AND standalone Kissat child processes) priced 1-to-1 as 256-bit word-RAM primitives (conservative because each ARM64 instruction operates on $\le 128$ bits, strictly narrower than 256-bit word RAM):

| Item | Description | Measured / Charged Work | Target-Compressions ($C=1355$) |
| --- | --- | ---: | ---: |
| **Stage P** (`scan_best_cores`) | Full 796-core 10-bit CP-kernel enumeration + $P_{45}$ DFS + `9^5 x 9^5` MitM across 6 shifts | `123,938,712,069` retired insts (padded to `124,000,000,000`) | `91,512,915.13` (`2^26.4475`) |
| **Stage C** (Python + Kissat summed) | Python CNF build + GF(2) + 50/50 check (`23,997,059,570`) + standalone Kissat (`49,234,043,243`) = `73,231,102,813` insts | Padded to `74,000,000,000` primitives | `54,612,546.13` (`2^25.7027`) |
| **Aux `test_core28_r34`** | $4,000,000$ unconstrained 2-round `R3+R4` pairs establishing $\hat{p} = 2^{-13.16}$ (fixes $N=38$) | `4,000,000 x 2` full 5-round comps (conservative vs 2-round) | `8,000,000.00` (`2^22.9316`) |
| **Extra Dev Margin** (`D_dev`) | Conservative margin covering earlier `n_strict` / prototype scripts during development | `20,000,000,000` primitives | `14,760,147.60` (`2^23.8152`) |
| **Preprocessing Total** | `Stage P + Stage C + r34 + D_dev` | — | **`168,885,608.86`** (`2^27.331471` $\to$ **`27.33148`**) |

### 5.3 Total Time & Complete Sensitivity Table

$$\text{Total Charged Time} = W_{\text{online}} + W_{\text{preproc}} = 88{,}868{,}977.35 + 168{,}885{,}608.86 = \mathbf{257{,}754{,}586.20} \text{ comps } = 2^{27.941423} \implies \text{claimed } \mathbf{27.94143}.$$

**Transparent sensitivities (disclosed, not claimed):**
- **2x PMU safety factor on Stage P + Stage C:** adding another `(124e9 + 74e9) / 1355 = 146,125,461` comps gives `time_log2 = 28.58935`, scalar score `34.17431`.
- **Uncharged evaluation/diagnostic studies (disclosed under `H2-preprocessing-and-memory-ledger`):**
  - *48-trial disjoint evaluation study (`N = 38`, `24,715,298` blocks, `2,092,798,609` comps = `2^30.9628`):* measures algorithmic success probability (`40/48`) and fixes no parameter of the algorithm. If charged as preprocessing, `time_log2 = 31.13035` (scalar `36.71532`).
  - *Earlier 64-trial `N = 37` diagnostic pilot (`31/64 = 48.44%`, `CP95 = 0.3761`, `25,385,619` blocks, `2,149,579,372` comps = `2^31.0014`):* did not fix $N = 38$, which follows a priori from `w_2 = 24` and the charged `test_core28_r34` estimate ($\lambda(38) = 1.794 \implies p \approx 0.834$). If a reader rejects that a-priori justification and charges the `N = 37` pilot, `time_log2 = 31.16479` (scalar `36.74975`).

---

## 6. Complete Memory Accounting (All Phases, Code, & Artifacts)

Under `collision-frontier-v5`, `memory_log2_bytes` must bound every phase (including code, nonuniform advice, precomputed data, working tables, advice-generating preprocessing, and stored intermediate artifacts):

| Phase / Artifact | Working Tables / Code / Structure | Measured Peak OS RSS / Exact Size |
| --- | --- | ---: |
| **Stage P** (`scan_best_cores`) | `tabA[59049]` (`472 KiB`) + `kept10` (`128 KiB`) + `TINV/D2` (`26 KiB`) + binary (`51 KiB`) | `ru_maxrss = 2,162,688` B (`2.06 MiB`) |
| **Stage C1/C3** (Python CNF + GF(2)) | Non-overlapping phase C1 writes CNF and exits; phase C3 reads model and writes advice | `ru_maxrss = 43,876,352` B (`41.84 MiB`) |
| **Stage C2** (Kissat standalone) | Standalone Kissat run on `2,082,231`-byte DIMACS CNF (`27,370` vars, `104,954` clauses) | `ru_maxrss = 41,975,808` B (`40.03 MiB`) |
| **Stage C intermediate artifacts** | Temporary DIMACS CNF (`2,082,231` B) + advice header (`21,900` B) | `2,104,131` B (`2.01 MiB`) |
| **Stage E** (online outer-Gray FES + advice + code) | Advice (`6.5 KiB`) + `Q_out` (`150 KiB`) + `Q_blk_out` (`75 KiB`) + `Q_blk` (`37.5 KiB`) + `Q_H_out`/`Q_H_blk_out`/`Q_H` (`22 KiB`) + `L_inner`/`D_out`/`D_start`/`D_work`/`Q_in_hi` (`54 KiB`) $\approx$ `345 KiB` data + `~0.5–0.9 MiB` unrolled 1,024-step code | `< 1.5 MiB` total (`<< 48 MiB`) |
| **Worst-case Peak (Sequential Stage C + artifacts)** | `max(43,876,352, 41,975,808) + 2,082,231 + 21,900` | **`45,980,483` B (`43.85 MiB`)** |
| **Claimed Memory Bound (`48.00 MiB`)** | `50,331,648` B (`> 4.1 MiB` headroom above worst-case peak!) | **`memory_log2_bytes = 25.584963`** |

Thus no sequential process peak (online or offline), no unrolled program binary, no stored advice file, and no temporary artifact ever exceeds `50,331,648` bytes (`48 MiB`, `memory_log2_bytes = 25.584963`). *(Sensitivity: if a caller executes Python and Kissat simultaneously without exiting C1 first, combined RSS + CNF is `41.84 + 40.03 + 2.01 = 83.88 MiB < 96 MiB`, adding `+1.0` bit to memory.)* Applying `hashsmash-scalar-tm-v1`:
$$\text{normalizedTimeMemoryLog2} = 27.94143 + (25.584963 - 20) = \mathbf{33.526393}.$$

---

## 7. Empirical Evidence, 48-Trial Disjoint Study, & Verified Certificates

### 7.1 48-Trial Disjoint-Coset Evaluation Study (`N = 38`)

We executed 48 complete trials of our native C solver (`r5_smash_v2`) on mathematically **disjoint** 38-dimensional cosets $c = 0, 1, \dots, 47$ of our 46-dimensional subspace $V$ (each internally randomized with a fresh deterministic SplitMix64 seed `seed_tr = base_seed + 0x9e3779b97f4a7c15 * (tr + 1)` with `base_seed = 0xd151010020260000`). Because cosets $c = 0..47$ are distinct translates by $V_{\text{basis}}[38..45]$, no message pair is ever shared between any two trials.

**Implementation equivalence note:** `r5_smash_v2` evaluates the exact same $2^{38}$-point affine coset and the exact same 24 $\chi_2$ equations as Section 4.2: the 20-bit outer Gray code is a bijection over $\{0..2^{20}-1\}$ (so full-scan success/failure and total `pass12`/`pass24` counts are identical to sequential block order; only which collision is found first can differ when a coset has $\ge 2$ collisions), packed-$H$ Stage 1b computes the identical 12 high equations as direct evaluation (verified bit-for-bit in `r5-counted-fes` and `r5-replay-0..3`), and although `r5_smash_v2` ran uncapped, every trial including all 8 full-scan misses stayed $> 108\sigma$ below `P12_CAP` and $> 32\sigma$ below `S2_CAP`, so the hard caps never would have triggered on any of the 48 trials.

- **Successes:** **`40 / 48` (`83.33%`)** produced valid full 256-bit 5-round SHA3-256 collisions (**40 / 40 distinct 256-bit digests**, **40 / 40 byte-verified** by `verifier/keccak.py:sha3_256(..., rounds=5)`).
- **Failures (full $2^{38}$-point scan completed without collision):** 8 trials (trials `4, 14, 19, 23, 28, 36, 45, 46`).
- **Hard-cap headroom across ALL 48 trials:**
  - `max(pass12) = 67,113,344 < P12_CAP = 68,000,000` (never triggered; $+108.8\sigma$ headroom).
  - `max(pass24) = 16,462 < S2_CAP = 20,480` (never triggered; $+32\sigma$ headroom).
- **Conditioned empirical `R3+R4` rate inside $V$:** `40` collisions across `385,106` total Stage-2 evaluations = $2^{-13.233}$ (`1 / 9,628`), agreeing closely with the unconstrained estimate $2^{-13.157}$ (`1 / 9,132`) from `test_core28_r34`.
- **Statistical lower bounds (supporting `success_probability = 0.40 >= 0.39`):**
  - Under i.i.d. Bernoulli($p$) trials (`40/48`), the exact one-sided 95% Clopper-Pearson lower bound is **`0.7193`** (verified by exact integer arithmetic $> 0.719$ in Docker experiment `r5-stats-check`, and $\Pr[\mathrm{Bin}(48, 0.39) \ge 40] < 10^{-9}$).
  - Under sampling 48 distinct cosets without replacement from the 256 cosets of $V$, the exact one-sided 95% hypergeometric lower bound on the fraction of positive cosets is **$K \ge 187 / 256 = \mathbf{0.7305}$** (tail probability at $K = 186$ is $0.04456 < 0.05$).

### 7.2 Complete 48-Trial Disjoint Study Table (Exact Match to `TRIAL_TABLE` & `certificates/`)

| Trial | Seed (`uint64`) | Outcome | Colliding Block `blk` | `(y_gray, k)` | `pass12` | `pass24` | Digest Prefix (16 hex) |
| ---: | --- | --- | ---: | --- | ---: | ---: | --- |
| 0 | `0x6f887ab99f708e1a` | COLLISION | 38189 | `(366, 31)` | 2,842,722 | 716 | `6947bcde9a576841` |
| 1 | `0x0dbff4731ebb0a2f` | COLLISION | 71432 | `(264, 123)` | 4,427,650 | 1,072 | `4f0800614563280c` |
| 2 | `0xabf76e2c9e058644` | COLLISION | 621114 | `(911, 115)` | 38,742,546 | 9,616 | `6ae676a150782be1` |
| 3 | `0x4a2ee7e61d500259` | COLLISION | 102929 | `(283, 141)` | 6,617,415 | 1,563 | `8ae85ca662058a05` |
| 4 | `0xe866619f9c9a7e6e` | miss | — | — | 67,110,528 | 16,273 | — |
| 5 | `0x869ddb591be4fa83` | COLLISION | 910536 | `(1009, 220)` | 57,369,711 | 13,970 | `f3fca24bde28ba30` |
| 6 | `0x24d555129b2f7698` | COLLISION | 403279 | `(415, 188)` | 25,979,349 | 6,258 | `a8cacfad21ba6c60` |
| 7 | `0xc30ccecc1a79f2ad` | COLLISION | 910511 | `(6, 22)` | 59,746,748 | 14,541 | `5af3f6567f6937a3` |
| 8 | `0x6144488599c46ec2` | COLLISION | 376801 | `(42, 133)` | 22,950,380 | 5,619 | `66889666af44e1b3` |
| 9 | `0xff7bc23f190eead7` | COLLISION | 485374 | `(456, 20)` | 31,079,383 | 7,655 | `1fa5933ea74cc382` |
| 10 | `0x9db33bf8985966ec` | COLLISION | 707151 | `(987, 71)` | 45,565,785 | 11,096 | `ab6530dc36836e69` |
| 11 | `0x3beab5b217a3e301` | COLLISION | 65944 | `(75, 13)` | 4,191,621 | 1,030 | `3f6cafe42f58dbb7` |
| 12 | `0xda222f6b96ee5f16` | COLLISION | 59919 | `(615, 242)` | 3,947,404 | 968 | `d8b517f040d4e3e8` |
| 13 | `0x7859a9251638db2b` | COLLISION | 143879 | `(802, 193)` | 9,549,786 | 2,327 | `c7482f347af85d57` |
| 14 | `0x169122de95835740` | miss | — | — | 67,104,128 | 16,336 | — |
| 15 | `0xb4c89c9814cdd355` | COLLISION | 651840 | `(136, 74)` | 40,554,200 | 10,062 | `46f10542b608947d` |
| 16 | `0x5300165194184f6a` | COLLISION | 940143 | `(630, 200)` | 60,410,376 | 14,629 | `166504ed1b904703` |
| 17 | `0xf137900b1362cb7f` | COLLISION | 187762 | `(851, 19)` | 11,610,213 | 2,829 | `0d3b81c29b0c3cc5` |
| 18 | `0x8f6f09c492ad4794` | COLLISION | 918969 | `(153, 18)` | 57,848,039 | 13,870 | `da42928ec52fffbe` |
| 19 | `0x2da6837e11f7c3a9` | miss | — | — | 67,109,248 | 16,251 | — |
| 20 | `0xcbddfd3791423fbe` | COLLISION | 81782 | `(520, 107)` | 5,250,655 | 1,280 | `3106f461c39ed23b` |
| 21 | `0x6a1576f1108cbbd3` | COLLISION | 735043 | `(69, 69)` | 47,602,018 | 11,552 | `f94e234f90c9e8a8` |
| 22 | `0x084cf0aa8fd737e8` | COLLISION | 689666 | `(738, 54)` | 43,660,915 | 10,599 | `8cf0cc0a21cf192e` |
| 23 | `0xa6846a640f21b3fd` | miss | — | — | 67,109,504 | 16,462 | — |
| 24 | `0x44bbe41d8e6c3012` | COLLISION | 302068 | `(781, 13)` | 19,191,423 | 4,662 | `65a6bdeefbe8d52d` |
| 25 | `0xe2f35dd70db6ac27` | COLLISION | 521704 | `(159, 208)` | 32,648,026 | 8,016 | `dc82086d640c9645` |
| 26 | `0x812ad7908d01283c` | COLLISION | 541562 | `(224, 13)` | 34,585,710 | 8,475 | `a6c3e36561db2312` |
| 27 | `0x1f62514a0c4ba451` | COLLISION | 817323 | `(925, 50)` | 52,423,321 | 12,705 | `bb15b7f09da11422` |
| 28 | `0xbd99cb038b962066` | miss | — | — | 67,113,344 | 16,328 | — |
| 29 | `0x5bd144bd0ae09c7b` | COLLISION | 402216 | `(773, 78)` | 24,520,269 | 6,074 | `30b789223f45072f` |
| 30 | `0xfa08be768a2b1890` | COLLISION | 414424 | `(359, 155)` | 26,520,179 | 6,337 | `fd008fa976002e47` |
| 31 | `0x98403830097594a5` | COLLISION | 652027 | `(772, 75)` | 42,194,295 | 10,300 | `89f3ed52480b3edd` |
| 32 | `0x3677b1e988c010ba` | COLLISION | 212159 | `(426, 52)` | 14,129,975 | 3,387 | `978aeca925b20861` |
| 33 | `0xd4af2ba3080a8ccf` | COLLISION | 375299 | `(457, 205)` | 24,195,819 | 5,918 | `5947275220f7856f` |
| 34 | `0x72e6a55c875508e4` | COLLISION | 620191 | `(298, 64)` | 40,164,454 | 9,952 | `e6c357ebd0299268` |
| 35 | `0x111e1f16069f84f9` | COLLISION | 8430 | `(285, 202)` | 516,774 | 139 | `70f7fba164673675` |
| 36 | `0xaf5598cf85ea010e` | miss | — | — | 67,108,480 | 16,229 | — |
| 37 | `0x4d8d128905347d23` | COLLISION | 57672 | `(745, 128)` | 3,696,033 | 940 | `73277725503b5136` |
| 38 | `0xebc48c42847ef938` | COLLISION | 856691 | `(539, 141)` | 55,502,188 | 13,561 | `3dfda5219b21d023` |
| 39 | `0x89fc05fc03c9754d` | COLLISION | 268660 | `(954, 249)` | 17,428,069 | 4,161 | `28fbb40ed5de76f3` |
| 40 | `0x28337fb58313f162` | COLLISION | 246041 | `(820, 49)` | 15,442,900 | 3,802 | `ca8014568a9e66f0` |
| 41 | `0xc66af96f025e6d77` | COLLISION | 62934 | `(32, 127)` | 4,055,819 | 977 | `e5b40112b0e414cd` |
| 42 | `0x64a2732881a8e98c` | COLLISION | 388907 | `(827, 187)` | 25,323,360 | 6,140 | `e8632ba7e7f691d3` |
| 43 | `0x02d9ece200f365a1` | COLLISION | 45044 | `(852, 126)` | 2,898,698 | 688 | `4443310ecc44ac69` |
| 44 | `0xa111669b803de1b6` | COLLISION | 437976 | `(217, 140)` | 27,237,270 | 6,712 | `4148afd35d684420` |
| 45 | `0x3f48e054ff885dcb` | miss | — | — | 67,111,552 | 16,149 | — |
| 46 | `0xdd805a0e7ed2d9e0` | miss | — | — | 67,101,568 | 16,348 | — |
| 47 | `0x7bb7d3c7fe1d55f5` | COLLISION | 34863 | `(441, 213)` | 2,252,096 | 532 | `c07b9f1f24e1edfd` |

### 7.3 Verified Binary Certificates (`certificates/manifest.json`)

The first 16 distinct colliding message pairs from the 48-trial disjoint study (trials `0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17`) are included as raw 135-byte binary files (`certificates/core28-disjoint-tXX-{a,b}.bin`) in `certificates/manifest.json` and independently verified by `verifier/certificates.py`.

### 7.4 Organizer-Executed Docker Experiments (`experiments/r5.py`)

Seven isolated Docker experiments (`experiments/manifest.json`) execute in $< 6$ seconds total inside the organizer's pinned Python 3.12 container:
- **`r5-advice-check`**: independently verifies `CORE #28`'s 10-bit CP-kernel `A^(3)`, `L(A^(2)) == B^(2)`, exact 24-equation equivalence between `R2_EQS` and $\chi_2(b) \oplus \chi_2(b \oplus B^{(2)}) = A^{(3)}$ across all $320 \times 32$ row inputs, exact 135-byte FIPS 202 padding/capacity, `rank(V) == 46`, and 100% 2-round `Keccak-f[1600]` parity on all 46 basis vectors + 16 organizer-seeded random combinations in $V$.
- **`r5-counted-fes`**: runs the `WordRAM` counter (zero array-register caching) on 2 organizer-seeded trials, initializing the 20-bit Bouillaguet outer Gray state from scratch at `b_step = 0` and stepping `outer_step_counted` across 16 consecutive transitions (`b_step = 1..16`, verifying bit-for-bit equality against `block_state_for_outer` and `outer_step_ops <= 970`), then executes a full 1,024-step block on a seed-picked outer block, verifying 10 step snapshots $\times$ 2 seeded inner slots and every `pass24` point against both 2-round `eval_r2_eqs` and 3-round `Keccak-f[1600]` ($\Delta A^{(3)} = A^{(3)}$), confirming `s1a_block_ops == 107,051` and `max_s1b_hit_ops <= 104`.
- **`r5-stats-check`**: verifies all 48 trial records, cap headroom (`max_pass12 < 68,000,000`, `max_pass24 < 20,480`), and by exact pure-integer binomial tail arithmetic that the one-sided 95% Clopper-Pearson lower bound exceeds `0.719` (`>> 0.39`).
- **`r5-replay-0` .. `r5-replay-3`**: partition the 40 successful trials into 4 strata of 10; on each organizer seed, select one trial per stratum, reconstruct `(M0, basis[0..37])` from `(trial_id, seed)`, extract the 38-variable degree-2 ANF, execute the counted 1,024-step block at `blk`, and output the distinct 135-byte 5-round SHA3-256 collision `(M_A, M_B)` directly to the organizer host (`event: full-collision`).

---

## 8. Declared Heuristics, Limitations & Attribution

### 8.1 `H1-end-to-end-success` (Score-Critical)
- **Statement:** Under fresh uniform algorithmic coins selecting a coset $c \in \{0..255\}$ and random affine offset/basis mixing inside our fixed 46-dimensional subspace $V$ of `CORE #28`, the online algorithm (`N = 38`, `P12_CAP = 68,000,000`, `S2_CAP = 20,480`) outputs a valid 135-byte 5-round SHA3-256 collision with probability $p \ge 0.40$ ($\ge 0.39$).
- **Evidence:** The 48-trial disjoint study (`40/48 = 83.33%`), exact binomial/hypergeometric 95% lower bounds (`0.7193` / `0.7305`), 16 binary collision witnesses in `certificates/`, and live organizer-seeded Docker re-derivation of full collisions across all 4 strata (`r5-replay-0..3`), plus `r5-advice-check`, `r5-counted-fes`, and `r5-stats-check`.
- **Limitations:** The 48-trial study uses deterministic SplitMix64-derived coins on cosets $0..47$ rather than true random words over all 256 cosets, and tests 48 distinct cosets without replacement. The organizer's Docker harness re-derives 4 seed-picked collisions per review at their logged outer block index `blk` rather than re-running all 48 full $2^{38}$-point scans.

### 8.2 `H2-preprocessing-and-memory-ledger` (Score-Critical)
- **Statement:** The charged preprocessing ledger (`168,885,608.86` compressions = `2^27.331471`, claimed `27.33148`) bounds every offline run required to discover `CORE #28` (`Stage P`), construct the 6.5 KiB Homogeneous-$V$ advice (`Stage C`, explicitly summing Python parent and standalone Kissat child retired instructions), and select $N = 38$ a priori (`test_core28_r34`) plus a `20,000,000,000`-primitive development margin; and the claimed memory bound `50,331,648` B (`48 MiB`, `memory_log2_bytes = 25.584963`) bounds the sequential peak RSS plus stored artifacts and code of every phase.
- **Limitations:** Stage P and Stage C costs are bounded via host hardware-PMU retired ARM64 instructions (`123.94B`, `24.00B` Python, `49.23B` Kissat) priced 1-to-1 as 256-bit word-RAM primitives rather than executed inside the Python `WordRAM` interpreter. The 48-trial evaluation study (`2^30.9628` comps) and an earlier 64-trial `N = 37` diagnostic pilot (`2^31.0014` comps) are measurement/diagnostic runs not charged in the headline total; Section 5.3 discloses exact sensitivities if charged.

### 8.3 Attribution & References
- **Published literature:** Guo, Liao, Liu, Wang (EUROCRYPT 2020), *Practical Collision Attacks against Round-Reduced SHA-3*, for the 5-round Keccak CP-kernel / algebraic-connector collision paradigm; Bouillaguet et al. (CHES 2010), *Fast Exhaustive Search for Polynomial Systems in $\mathbb{F}_2$*, for Gray-code degree-2 FES.
- **Independent implementation:** All code (`scan_best_cores.c`, `export_exact_v_core28.py`, `r5_smash_v2.c`, `experiments/r5.py`), the `CORE #28` 1-shot Homogeneous-$V$ advice, the packed-$H$ pure-primitive Stage 1b formulation, and all 40 verified collisions were built from scratch without reusing any prior Yukon submission package (`--no-dependencies`).
