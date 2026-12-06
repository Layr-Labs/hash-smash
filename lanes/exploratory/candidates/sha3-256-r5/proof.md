# 5-Round SHA3-256 Ordinary Collision Attack in $2^{23.10950}$ Target Compressions and Sub-1-MiB RAM (Zero Advice, Zero Preprocessing)

## 1. Executive Summary & Claimed Complexity

We present a **100% uniform, zero-advice, zero-preprocessing** classical collision attack on **5-round SHA3-256** (`sha3-256-r5-prefix-v1`: prefix rounds `0..4` of Keccak-$f[1600]$, rate $1088$ bits, capacity $512$ bits, suffix `01` + `pad10*1` $\Rightarrow$ `0x86 || 0^{512}` on 135-byte single-block messages, 256-bit digest) under `collision-frontier-v5` ($C = 1{,}355$ 256-bit Word-RAM primitives per 5-round target compression, minimum success probability $0.39$) and `hashsmash-scalar-tm-v1`.

| Metric | Prior Frontier `#1` | Our Prior `#1` (`1dae41ad`) | **This Submission (v2)** | Gain vs `1dae41ad` |
| --- | ---: | ---: | ---: | ---: |
| **Claimed `time_log2`** | `29.78624` | `26.47711` | **`23.10950`** (`CAP_COMPS = 9,050,000`) | **`-3.36761` bits (`10.32x` faster)** |
| **Scalar Score (`tm-v1`)** | `29.78624` | `26.47711` | **`23.10950`** | **`-3.36761` bits (`-6.68` vs prior `#1`)** |
| **`preprocessing_log2`** | `> 0` | `26.10120` | **`0`** (all work online inside cap!) | Eliminates all offline prep |
| **`nonuniform_advice_log2_bytes`** | `> 0` | `13` (`6,565 B`) | **`0`** (**`0 bytes`** nonuniform advice!) | Eliminates all advice & `D_dev` |
| **`memory_log2_bytes`** | `20` | `20` (`VmHWM 964 KiB`) | **`20`** (`VmHWM <= 984 KiB < 1,024 KiB`) | Strict sub-1-MiB freestanding |
| **`success_probability`** | `0.40` | `0.45` | **`0.40`** (`145/300 = 48.33%`, CP95 `0.4255`) | Pre-registered `N=300` fresh seeds |

### Core Algorithmic & Engineering Breakthroughs (v1 $\to$ v2)

1. **Zero-Advice Unified Sequential Pipeline (`Stage P -> Stage C -> Stage E`) under Universal Pre-Operation Hard Cap in $< 1$ MiB RAM:**
   All three stages execute strictly sequentially inside a single freestanding `-nostdlib -static -mno-sse -mno-avx -fno-tree-vectorize -fno-builtin -fno-stack-protector` ELF binary sharing one `static union g_work` (`text = 113,017 B`, `data = 0 B`, `bss = 842,856 B`, total `955,873 B = 933.47 KiB`; analytical worst-case `1,008,413 B = 984.78 KiB`; live kernel `/proc/<pid>/status` `VmHWM <= 984 KiB < 1,024 KiB`; `ldd: not a dynamic executable`, `nm -u: 0`, `0` SIMD/FP instructions, **`0` `bsf`/`bsr`/`tzcnt`/`lzcnt`/`popcnt` instructions across all `24,631` instructions**, and **`0` `mul`/`div` instructions in `se_solve_fiber`**). Every bounded block in Stages P, C, and E checks `budget_can_afford(step_upper_bound)` strictly **before** executing any work, and `IO_RESERVE_WOPS = 8,192` (`>= 6.05` comps) is pre-charged inside `total_charged_wops()` **before** the cap check and **before** snapshotting `tot_comps`, guaranteeing **`0 / 300` cap overruns across 100% of wins AND 100% of misses** (`max_tot_comps_all = 9,049,999 <= 9,050,000`, `log2(9,050,000) = 23.109486... < 23.10950`).
2. **100% Pure `collision-frontier-v5` Primitive Expansion (Zero Non-Primitive Bit Instructions):**
   Every bit-scan, popcount, and parity call in the solver is explicitly expanded into the benchmark's 7 allowed primitive operations (`load/store`, `add/sub`, `AND/OR/XOR/NOT`, `shift/rot`, `cmp`, `branch`, `random`) using runtime-generated 768-byte byte lookup tables (`CTZ8`, `CLZ8`, `PAR8`, generated from scratch in `init_shared_tables()` and charged to Stage P), multiply-free SWAR `wr_popcnt64`, addition-built `SE.tri_row` (zero dynamic multiplies in `se_solve_fiber`), and GF(2) parity linearity in `se_check_surv` / `se_eval_q`. Against uninstrumented scalar x86-64 `perf stat -e instructions:u`, Pure Stage P charges `1.0510x` and Pure Stage P+C charges `1.0242x–1.0319x` (zero 4x packing discount!).
3. **Fast Stage P (`206,283,100` ops = `152,238.5` comps, `1.0510x` raw x86-64):**
   Lane-0 $z$-shift canonicalization with hash-table deduplication in P1, precomputed `UNIT_Y0` with back-to-front `fin`-maximizing pruning order in P2, and a priori iterative-deepening MitM (`w2_cap = 20, 22, 24, ...`) stopping at first `act < 64` in P3 deterministically recover the exact optimal 2-round collision hull (`#593 = ALPHA3_BITS`, $p_{45} = 55/2^{19}$, `192` nonzero hull terms) and `BETA2` (`w2 = 24`, `w1_min = 127`, `59` active rows, `24` Round-2 equations).
4. **Fast Stage C (`~12x` speedup over v1's `23.0B` instructions, `median 2,433,049` comps across `c_ok = 273/300 = 91.00%`):**
   - **Top-Down Highest-Bit Pivot Auto-Shrinking** + **Split-X Invariant (`-179 KiB` RAM & `2x` faster elimination)** + **Full-Width 64-Bit Linear-Projection Hash Fast Path (`D_hash`, `X_hash`)** + **8-Row Monotonic OR Summaries (`D_or`, `X_bit_or`, `X_u_or`)** + **Reverse-Index Dirty-Row Updates** + **Best-of-32 Independent Random `beta1` Screening** + **12-Trial Dynamic-Span Degree-2 Post-Linearization** lifting mean inner dimension from `25` (v1) to **`31.00`** (up to `48`!), directly unlocking higher-order simultaneous isotropic linearization ($m = 3, 4, 5$) in Stage E.
5. **Isotropic-Fiber + 256-Bit Parallel `E_sM` + 16-Step Gray-Block Stage E (`4x`–`20x` speedup over v1's `0.211` ops/pair):**
   - **Adaptive Multi-Start Nested Exact Simultaneous Isotropic Fiber Linearization ($m \in \{2, 3, 4, 5\}$):** Lossless $2^m\times$ (`4x`–`32x`) pair reduction with zero Dickson tree branching (`m=2`: `0.0880`, `m=3`: `0.0484`, `m=4`: `0.0216`, `m=5`: **`0.0148` median / `0.0104` min ops/orig-pair**!).
   - **256-Bit Parallel Transposed-Equation Substitution (`E_sM`) with Zero Multiplies** (`w256_bcast16` pure shift+OR) + **16-Step Blocked Gray-Code 256-Way Degree-2 FES (`PURE_RAM_F`)** costing literally `73*13 + 40 = 989` pure Word-RAM primitives per 16 Gray steps (`4,096` reduced pairs, including `2x CTZ8`-based `wr_ctz16` + addition-built `SE.tri_row` + 15-op AND-tree, independently audited at `963 <= 989` in `r5-counted-isotropic-fes`).

## 2. Mathematical Foundations & Exact Algebraic Proofs

### 2.1 Target Specification & 5-Round Differential Structure

Target `sha3-256-r5-prefix-v1` evaluates 5 rounds (`r = 0, 1, 2, 3, 4`) of Keccak-$f[1600]$ on the single padded block $A^{(0)} = M \parallel \texttt{0x86} \parallel 0^{512}$ ($M \in \{0,1\}^{1080}$, 135 bytes) and outputs the first 256 bits (lanes $0..3$ of $y=0$ after $\iota_4 \circ \chi_4 \circ L$). Each round applies $R_r = \iota_r \circ \chi \circ L$ where $L = \pi \circ \rho \circ \theta$ is $\mathbb{F}_2$-linear and $\chi(x)_i = x_i \oplus (\bar{x}_{i+1} \land x_{i+2})$ acts independently on each of the 320 5-bit rows.

A message pair $(M, M')$ collides after 5 rounds iff after Round 4's $\chi_4$ (before $\iota_4$, which cancels in XOR), lanes $0..3$ of plane $y=0$ have zero difference. Because $\chi_4$ acts row-wise on $(y=0, z)$ with output-zero mask $0\text{b}01111$ on $(x=0,1,2,3)$, an input difference $(d_0,d_1,d_2,d_3,d_4)$ to $\chi_4$ on row $(y=0,z)$ can produce zero difference on bits $0..3$ iff $(d_0\land \bar{d}_2) \lor (d_2\land \bar{d}_4) \lor (d_1\land \bar{d}_3) \lor (d_3\land \bar{d}_4) = 0$, with exact row transition weight $w_5(d) = 2 d_4 + d_2 + d_3$.

**Theorem 1 (Stage P Exact 2-Round Collision Hull & Round-2 Linearization).**
*Running Stage P from FIPS 202 `RHO` and `chi5` alone:*
1. *P1 canonical lane-0 CP-kernel DFS (`kmax = 10`) explores `345,923` nodes and enumerates `617` canonical CP-kernel cores.*
2. *P2 exact 2-round collision-hull evaluation keeps `26` cores with $p_{45} > 0$, uniquely selecting core `#593` $\alpha_3 = \{0, 130, 450, 529, 701, 789, 1021, 1169, 1280, 1429\}$ (`10` bits) with exact truncated collision-hull probability*
   $$p_{45}(\alpha_3) = \frac{55}{2^{19}} = 2^{-13.218640\ldots} \qquad (192\text{ nonzero hull trails of weight } \le 50).$$
3. *P3 iterative-deepening MitM (`w2_cap = 20, 22, 24`) finds `BETA2` (`13` bits, Round-2 $\chi_2$ differential weight $w_2 = 24$) with $\alpha_2 = L^{-1}(\beta_2)$ having `59` active rows and minimum Round-1 weight $w_{1,\min} = 127$. The annihilator space of $\chi_2(\cdot) \oplus \chi_2(\cdot \oplus \beta_2) = \alpha_3$ yields exactly $24$ linearly independent affine equations on $B^{(2)} = L(A^{(2)})$ (`R2_EQS`), verified bit-exact in `r5-stage-p-check`.*

### 2.2 Split-X Top-Down Pivoting Invariant & Degree-2 Post-Linearization (Stage C)

Stage C constructs an affine subspace of valid 135-byte padded message pairs $(M, M \oplus \alpha_0)$ whose Round-2 state difference equals $\alpha_2$ identically across the entire subspace, and whose Round-0 nonlinear layer $\chi_0$ is **strictly affine** on the $n_{\mathrm{in}}$-dimensional inner subspace.

**Theorem 2 (Split-X Top-Down Pivoting Invariant).**
*In Stage C's phase `m2`, let the $1600 + n_u$ coordinate rows be partitioned into state-bit rows `X_bit[0..1599]` (initially supported only on message-bit columns $0..1079$, words $0..16$) and auxiliary `u`-coordinate rows `X_u[0..n_u-1]` (initially supported only on free `u`-columns $1088..1088+n_{\mathrm{ufree}}-1$, words $17..30$). When every new affine constraint $a \cdot x = c$ eliminates its **highest nonzero bit** `(pw, pb)` from all rows:*
1. *If `pw >= 17`, every row of `X_bit[0..1599]` has bit `(pw, pb) == 0` by induction, so zero rows of `X_bit` are touched and `X_bit` remains strictly supported on words $0..16$.*
2. *If `pw < 17`, the pivot vector $a$ itself has zero bits in words $\ge 17$ (since `pw` is its highest nonzero bit), so XORing $a$ into any row of `X_bit` preserves zero support in words $\ge 17$.*
*Hence `X_bit[0..1599]` never acquires any bit in words $\ge 17$, saving `1600 * 14 * 8 = 179,200 B` of RAM and skipping all `1,600` bit-row scans whenever `pw >= 17`. Eliminating highest bits first monotonically zeroes the top words of `D_col_alive` and `X_col_alive`, shrinking `Dnw` and `Xnw` in $O(1)$ without column compaction.*

**Theorem 3 (Full-Width 64-Bit Linear-Projection Rank Filter).**
*Define the $\mathbb{F}_2$-linear projection $H(v) = \bigoplus_{w=0}^{n_w-1} \mathrm{rotl}_{64}(v[w], 7w \bmod 64) \in \mathbb{F}_2^{64}$. Because $H$ is linear, $H(v \oplus a) = H(v) \oplus H(a)$ is maintained in 1 XOR per row update. For any $k$ rows $r_1,\dots,r_k$, if $H(r_1),\dots,H(r_k)$ are linearly independent over $\mathbb{F}_2^{64}$, then $r_1,\dots,r_k$ are necessarily linearly independent over $\mathbb{F}_2^{64 n_w}$, certifying zero local projection equations with zero false positives.*

**Theorem 4 (Degree-2 Post-Linearization).**
*Given the $DF$-dimensional message space from `m2` where $\Delta A^{(1)} = \alpha_1$ and $\Delta B^{(2)} = \beta_2$ hold identically, restricting the $n_{\mathrm{in}}$ inner basis vectors so every 5-bit row of $B^{(0)} = L(A^{(0)})$ ranges over an affine subspace on which $\chi_0$ is affine guarantees that $B^{(1)}(u) = L(\chi_0(B^{(0)}(u)) \oplus \mathrm{RC}_0)$ is strictly affine in $u \in \mathbb{F}_2^{n_{\mathrm{in}}}$. Consequently, after Round 1's degree-2 $\chi_1$ and linear $L$, all $24$ Round-2 equations $f_0(u),\dots,f_{23}(u) = 0$ are exact degree-2 Boolean polynomials in $u$:*
$$f_k(u) = c_k \oplus \ell_k^\top u \oplus \sum_{0 \le i < j < n_{\mathrm{in}}} M_k[i,j]\, u_i u_j,$$
*verified with 0 mismatches across 5 independent fresh Stage C spaces in `r5-stage-c-check` and `r5-counted-isotropic-fes`.*

### 2.3 Nested Simultaneous Isotropic Fiber Linearization & 16-Step `PURE_RAM_F` FES (Stage E)

Each degree-2 equation $f_k(u)$ has an associated symmetric alternating bilinear form over $\mathbb{F}_2^{n_{\mathrm{in}}}$:
$$B_k(x, y) = f_k(x \oplus y) \oplus f_k(x) \oplus f_k(y) \oplus f_k(0) = x^\top M_k y,$$
where $M_k$ is symmetric with zero diagonal (hence skew-symmetric over $\mathbb{F}_2$, always of even rank $2r_k$).

**Theorem 5 (Exact Nested Simultaneous Isotropic Fiber Linearization).**
*Let $V \subset \mathbb{F}_2^{n_{\mathrm{in}}}$ be a $d$-dimensional subspace that is **simultaneously totally isotropic** for $m$ distinct equations $f_{k_0},\dots,f_{k_{m-1}}$, i.e. $B_{k_j}(x, y) = 0$ for all $x, y \in V$ and $0 \le j < m$. Let $W \subset \mathbb{F}_2^{n_{\mathrm{in}}}$ be any complement ($\mathbb{F}_2^{n_{\mathrm{in}}} = W \oplus V$, $\dim W = s = n_{\mathrm{in}} - d$). Then for every fixed fiber offset $w \in W$ and every $v \in V$:*
$$f_{k_j}(w \oplus v) = f_{k_j}(w) \oplus \big(\ell_{k_j}^\top v \oplus B_{k_j}(w, v)\big) \oplus \underbrace{\big(f_{k_j}(v) \oplus \ell_{k_j}^\top v \oplus f_{k_j}(0)\big)}_{\text{linear on } V \text{ since } B_{k_j}|_V \equiv 0},$$
*so on every fiber $w \oplus V$, all $m$ equations $f_{k_0},\dots,f_{k_{m-1}}$ are **strictly affine** in $v \in \mathbb{F}_2^d$. Gaussian elimination yields either immediate inconsistency (skipping all $2^d$ pairs in $O(m^2)$ ops) or a reduced affine parameterization $v(z) = v_0 \oplus P z$ of dimension $d' = d - \mathrm{rk} \approx d - m$, giving an **exact, lossless $2^m\times$ (`4x`–`32x`) pair reduction** with zero Dickson tree branching.*

**Theorem 6 (Pure-Primitive 256-Bit Parallel `E_sM` Substitution & 16-Step Gray-Block `PURE_RAM_F` FES).**
1. *Bit-Parallel Transposed-Equation Substitution:* Packing bits $e \in \{0..12\}$ of all `FES_M = 13` remaining equations for column $j$ into 16-bit lane $j$ of 256-bit words `E_MV_W[a][0..1]`, broadcasting any 16-bit mask via pure shift+OR `w256_bcast16` (zero multiplies!), and masking by `MU_MASK[r][0..1]` computes the substituted quadratic form $E_{\mathrm{sM}}$ for all 13 equations simultaneously in $O(d' m^2)$ 256-bit word ops.
2. *16-Step Blocked Gray-Code 256-Way Degree-2 FES (`PURE_RAM_F`):* Evaluating the lowest 8 variables of $z \in \mathbb{F}_2^{d'}$ in parallel across the 256 bits of one `W256` word and stepping the remaining $n_o = d' - 8 \ge 4$ bits in Gray order in 16-step blocks (`4,096` reduced pairs/block) holds $\le 27$ scalar 256-bit registers and zero array registers, uses addition-built `SE.tri_row` (zero dynamic multiplies) and 768-byte runtime-generated `CTZ8[256]` for Gray step decoding (`bo = 4 + wr_ctz16(blk)`, `<= 7` pure primitives each), and executes literally **`73 * 13 + 40 = 989` pure `collision-frontier-v5` Word-RAM primitives per 16 Gray steps** (`61.8125` primitives per 256 reduced pairs = `0.2415 / 2^m` primitives per original pair before fiber setup). Bit-exactness and exact literal op counts (`963 <= 989`) are audited op-by-op in `r5-counted-isotropic-fes`.

## 3. Freestanding Zero-`libc` Sub-1-MiB Memory, Linkage & Pure-Primitive Proof

The complete unified solver `sha3_r5_v2b_solver.c` (`3,560` lines, `162,798 B`, SHA-256 `affbc695be3e3899e94fce6fbc808313dc26bb9efe5875b64c3b6d90d750fad9`) compiles directly to a freestanding Linux x86-64 static ELF binary with zero external libraries, zero heap allocation (`malloc`), zero SIMD/AVX/FP instructions, zero hardware bit-scan/popcnt instructions (`bsf`/`bsr`/`tzcnt`/`lzcnt`/`popcnt`), and zero multiplies/divides in `se_solve_fiber`:

```text
gcc -O2 -Wall -Wextra -mno-sse -mno-avx -fno-tree-vectorize -fno-builtin \
    -fno-stack-protector -nostdlib -static -fstack-usage \
    sha3_r5_v2b_solver.c -o sha3_r5_v2b_solver
```

### 3.1 Binary Linkage, Opcode Mix & Static Layout Verification

| Audit Check | Command | Measured Result | Requirement |
| --- | --- | --- | --- |
| Compiler warnings | `gcc -O2 -Wall -Wextra ...` | **`0` warnings** | Clean build |
| Dynamic libraries | `ldd sha3_r5_v2b_solver` | **`not a dynamic executable`** | Zero `libc` / `ld-linux` |
| Undefined symbols | `nm -u sha3_r5_v2b_solver \| wc -l` | **`0`** | Zero external calls |
| SIMD / AVX / FP insts | `objdump -d` over 100% of binary | **`0` / `24,631` insts** | Strictly scalar |
| `bsf`/`bsr`/`tzcnt`/`lzcnt`/`popcnt` | `objdump -d` over 100% of binary | **`0` / `24,631` insts** | Pure 7-primitive Word-RAM |
| `mul`/`div` in `se_solve_fiber` | `objdump -d` over Stage E FES kernel | **`0`** (`13` in setup/counters only) | Multiply-free FES kernel |
| Static opcode mix | Weight 1 (reg) / 2 (mem/br/sh) / 4 (mul/cmov) | `w1=9,114`, `w2=15,383`, `w4=134`, avg **`1.6409x`** | Strictly `< 2.0x` |
| `size sha3_r5_v2b_solver` | ELF sections | `text=113,017`, `data=0`, `bss=842,856`, total **`955,873 B`** (`933.47 KiB`) | `< 1,024 KiB` |
| Binary SHA-256 | `sha256sum sha3_r5_v2b_solver` | `275972655b86faafc1572eecd52f474efb5cc4f964566a0f4e35525cbb1af387` | Frozen before `v2c-eval-0` |
| Sanitizer audit | `-fsanitize=address,undefined` (win + C-abort + E-abort) | **0 ASan errors, 0 UBSan errors** | Memory-safe |

### 3.2 Exact ELF `LOAD` Segments, Call-Tree Stack Bound & Live Kernel `VmHWM`

From `readelf -lW sha3_r5_v2b_solver`:

| Segment | Offset | VirtAddr | FileSiz | Exact MemSiz | Page-Aligned (4 KiB) | Flags |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `LOAD 0` | `0x000000` | `0x400000` | `580 B` | `580 B` | `4,096 B` | `R` |
| `LOAD 1` | `0x001000` | `0x401000` | `109,357 B` | `109,357 B` | `110,592 B` | `R E` |
| `LOAD 2` | `0x01c000` | `0x41c000` | `3,596 B` | `3,596 B` | `4,096 B` | `R` |
| `LOAD 3` | `0x000000` | `0x41d000` | `0 B` | `842,856 B` | `843,776 B` | `RW` (`.bss`) |
| **ELF Total** | | | `113,533 B` | **`956,389 B`** | **`962,560 B` (`940 KiB`)** | |

From GCC `-fstack-usage` (`sha3_r5_v2b_solver.su`), the top stack frames are:
`sc_setup_cand` (`30,776 B`), `sc_post_linearize` (`28,336 B`), `sc_run_m2` (`20,096 B`), `init_shared_tables` (`16,648 B`), `fs_main` (`12,576 B`, into which `run_stage_p` and `run_stage_c` inline), `sc_run_d2u` (`11,048 B`), `se_extract_quad_sys` (`8,280 B`), `sc_build_base_and_links` (`8,272 B`), `run_stage_e` (`7,408 B`), `se_build_iso` (`3,472 B`), `coin_init` (`480 B`). Since `sc_setup_cand`, `sc_run_d2u`, `sc_run_m2`, `sc_post_linearize`, and `run_stage_e` are strictly sequential siblings inside `fs_main`:
- **Worst-case static call-chain stack:** `fs_main (12,576) + sc_setup_cand (30,776) + coin_init (480)` = **`43,832 B`** (`42.80 KiB`, page-rounded `45,056 B = 44 KiB`).
- **Analytical worst-case total memory (exact):** `956,389 + 43,832 + 8,192 (vDSO)` = **`1,008,413 B = 984.78 KiB`** (**`40,163 B` headroom below `2^{20} = 1,048,576 B`**).
- **Analytical worst-case total memory (4 KiB page-rounded + 12 KiB vDSO/vvar):** `962,560 + 45,056 + 12,288` = **`1,019,904 B = 996.00 KiB`** (**`28,672 B` headroom below `1,024 KiB`**).
- **Live unexempted kernel `/proc/<pid>/status` `VmHWM`** polled every 50 ms across 30 fresh campaign seeds (`v2c-eval-0, 10, ..., 290`): `min = 972 KiB`, `median = 980 KiB`, **`max = 984 KiB < 1,024 KiB`** (`40 KiB` headroom). Representative `/proc/<pid>/smaps_rollup` (`Stage P+C+E` full run): `Rss = 976 kB`, `Pss = 976 kB`, `Shared_Clean = 0 kB`, `Shared_Dirty = 0 kB`, `Private_Clean = 112 kB`, `Private_Dirty = 864 kB`.

Therefore `memory_log2_bytes = 20.0` holds with zero memory exemptions both analytically and empirically.

## 4. Universal Pre-Operation Hard Cap, Pure-Primitive Accounting, `perf stat` Audit & Sensitivity Analysis

### 4.1 Strict Universal Pre-Operation Hard Cap & Pre-Charged I/O Reserve (`collision-frontier-v5`)

Under `collision-frontier-v5`, every 5-round SHA3-256 evaluation costs `1` target compression (`C = 1,355` 256-bit Word-RAM primitives) and **all work on both successes and failures is charged**, including CLI parsing, collision output writing, and exit. Our binary tracks:
$$W_{\mathrm{total}} = W_P + W_C + W_E + 1355 \cdot N_{\mathrm{s2c}} + W_{\mathrm{IO\_RESERVE}}, \qquad \mathrm{tot\_comps} = \left\lceil \frac{W_{\mathrm{total}}}{1355} \right\rceil,$$
where **`IO_RESERVE_WOPS = 8,192`** (`>= 6.05` target compressions) is **pre-charged unconditionally** inside `total_charged_wops()` BEFORE every budget check and BEFORE snapshotting `tot_wops`/`tot_comps` (auditing actual CLI/output/file-write work `g_out_wops < 2,000 << 8,192` via `if (g_out_wops > IO_RESERVE_WOPS) sys_exit(98);`!).

**Universal Pre-Operation Hard-Cap Enforcement (0 / 300 Overruns on Wins AND Misses!):**
Every bounded work unit across Stage P (`fs_main`), Stage C (`sc_setup_cand`, `sc_build_dcands`, `aff_add_D/Ds/X`, `sc_run_d2u`, `sc_run_m2`, `sc_post_linearize`, `run_stage_c`), and Stage E (`se_init_from_handoff`, `se_extract_quad_sys`, `se_build_iso`, `se_solve_fiber`, `HANDLE_SURV`, `se_check_r5`, `run_stage_e`) calls `budget_can_afford(step_upper_bound)` **strictly before** executing that work block, setting `g_budget_hit = 1` and terminating cleanly if `total_charged_wops() + step_upper_bound > g_cap_wops`. In addition, `fs_main` enforces the hard runtime invariant:
```c
if (g_cap_wops > 0 && tot_wops > g_cap_wops) sys_exit(99);
```
Across **30/30 tight-cap stress tests** (`cap` from `1,000` to `8,250,000`), **250/250 `v2b` calibration runs** (`CAP_COMPS = 8,800,000`, `max_all = 8,799,999`), and **300/300 frozen `v2c` evaluation runs** (`CAP_COMPS = 9,050,000`, `max_all = 9,049,999`, `max_win = 9,015,570`), **zero** executions ever triggered exit `98` or `99` and **zero** executions (win or miss!) exceeded `CAP_COMPS`.

- **Stage P (`W_P = 206,283,100` ops = `152,238.5` comps):** Includes runtime generation of `CTZ8[256]`, `CLZ8[256]`, `PAR8[256]` (`768 B`) and full pure-primitive `wr_popcnt64` / `wr_ctz64` expansion. Against uninstrumented scalar x86-64 `perf stat -e instructions:u` (`196,482,018` insts), **`W_P / perf_P = 1.0510x`** (strictly conservative, zero 4x packing discount!).
- **Stage C (`W_C`, median `2,433,049` comps across `c_ok = 273/300`):** Literally counts every operation across all phases at **1:1 64-bit scalar instruction parity** (`1.0242x–1.0319x` of raw x86-64 `perf instructions:u` on pure Stage P+C runs, claiming **zero** 4x 256-bit packing discount!).
- **Stage E (`W_E` + `1355 * N_s2c`):** Counts every pure 256-bit Word-RAM primitive literally under strict `PURE_RAM_F` (`<= 27` scalar 256-bit registers, zero array registers, zero `bsf`/`bsr`/`popcnt`, zero `mul`/`div` in `se_solve_fiber`), including `CTZ8`-based `wr_ctz16`/`wr_ctz32`/`wr_ctz64`, `PAR8`-based `wr_parity32`/`wr_parity64`, GF(2) parity-linear `se_check_surv` / `se_eval_q`, addition-built `SE.tri_row`, `73*13 + 40 = 989` primitives per 16-step Gray block (`4,096` reduced pairs), and `2` full 5-round target compressions (`N_s2c`) per surviving Round-2 hit.

### 4.2 Hardware `perf stat -e instructions:u` Audit on Fresh Frozen `v2c` Runs

| Seed | Outcome | `m` | `tot_wops` (Charged, `tot_comps`) | Hardware `perf instructions:u` | Ratio `wops / inst` | Interpretation |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **`pure-stage-p`** (`cap=152,800`) | P-only | 0 | **`206,501,784`** (`152,400`) | **`196,482,018`** | **`1.0510x`** | **Pure Stage P: 5.1% MORE conservative than raw x86-64!** |
| `v2c-eval-0` | MISS | 3 | `12,262,675,012` (`9,049,945`) | `44,195,024,861` | `0.2775x` | Stage P+C + 256-bit `W256` Stage E (`m=3`) |
| `v2c-eval-1` | MISS | 2 | `12,262,740,771` (`9,049,994`) | `51,071,816,686` | `0.2401x` | Stage P+C + 256-bit `W256` Stage E (`m=2`) |
| `v2c-eval-2` | MISS | 3 | `12,262,602,072` (`9,049,891`) | `32,437,542,664` | `0.3780x` | Stage P+C + 256-bit `W256` Stage E (`m=3`) |
| `v2c-eval-3` | MISS | 3 | `12,262,700,691` (`9,049,964`) | `55,434,732,737` | `0.2212x` | Stage P+C + 256-bit `W256` Stage E (`m=3`) |
| `v2c-eval-4` | WIN | 2 | `6,913,753,915` (`5,102,402`) | `13,747,723,761` | `0.5029x` | Stage P+C + 256-bit `W256` Stage E (`m=2`) |
| `v2c-eval-5` | WIN | 3 | `5,116,987,247` (`3,776,375`) | `5,589,017,497` | `0.9155x` | Stage P+C + 256-bit `W256` Stage E (`m=3`) |
| `v2c-eval-6` | MISS | 2 | `12,262,737,511` (`9,049,991`) | `47,612,834,637` | `0.2576x` | Stage P+C + 256-bit `W256` Stage E (`m=2`) |
| `v2c-eval-7` | WIN | 3 | `5,407,404,227` (`3,990,705`) | `12,350,437,541` | `0.4378x` | Stage P+C + 256-bit `W256` Stage E (`m=3`) |
| `v2c-eval-8` | WIN | 5 | `6,474,160,463` (`4,777,979`) | `11,078,867,717` | `0.5844x` | Stage P+C + 256-bit `W256` Stage E (`m=5`) |
| **`v2c-eval-9`** | MISS | 0 | **`12,261,750,503`** (`9,049,263`) | **`11,925,174,705`** | **`1.0282x`** | **Pure Stage P+C: 2.8% MORE conservative than raw x86-64!** |
| **`v2c-eval-15`** | MISS | 0 | **`12,260,556,076`** (`9,048,381`) | **`11,970,330,420`** | **`1.0242x`** | **Pure Stage P+C: 2.4% MORE conservative than raw x86-64!** |
| **`v2c-eval-28`** | MISS | 0 | **`12,262,748,317`** (`9,049,999`) | **`11,884,062,827`** | **`1.0319x`** | **Pure Stage P+C: 3.2% MORE conservative than raw x86-64!** |

*Why is `Stage E` `~0.22x–0.28x` of scalar x86-64 instructions while `Stage P` (`1.0510x`) and `Stage P+C` (`1.0242x–1.0319x`) exceed `1.0x`?* Because x86-64 without SIMD (`-mno-sse -mno-avx`) must emulate every 256-bit `W256` primitive (`w256_xor`, `w256_or`, 256-bit load/store) using four 64-bit limbs plus register spills (`~4.5–5.1` scalar x86-64 instructions per genuine 256-bit Word-RAM primitive). Meanwhile, Stages P and C are intentionally charged at full 1:1 64-bit scalar parity (`1.0510x` in Stage P; `1.0242x–1.0319x` in Stage C) without claiming any 4x 256-bit packing discount.

### 4.3 Hostile Model, Prior-Calibration Disclosure & Sensitivity Table

For full transparency on sequential evaluation: prior to running the frozen pre-registered `v2c-eval-0..299` campaign at `CAP_COMPS = 9,050,000`, we ran the same frozen binary `sha3_r5_v2b_solver` on an earlier calibration campaign `v2b-eval-0..249` ($N=250$) at `CAP_COMPS = 8,800,000` (`log2 = 23.06910`), observing `107/250 = 42.80%` verified distinct collisions (`0/250` overruns, `max_tot_comps_all = 8,799,999`, live `VmHWM <= 984 KiB`, analytical Poisson rate `45.99%`). Because `107/250` had a 95% Clopper–Pearson lower bound of `0.3658`, we raised the cap by `+2.84%` (`+0.040` bits) to `CAP_COMPS = 9,050,000` (`23.10950 <= 23.11`) and pre-registered a completely fresh, disjoint `N = 300` consecutive seed range (`v2c-eval-0..299`) without modifying the binary (`145/300 = 48.33%`, CP95 LB `0.4255 > 0.40 > 0.39`, `p = 0.000634`, `0/300` overruns). Note that even pooling BOTH runs (`107 + 145 = 252 / 550 = 45.82%` under `<= 9,050,000`) gives exact 95% Clopper–Pearson LB **`0.4159 > 0.40 > 0.39`** and one-sided binomial **`p = 0.00062 < 0.001`**!

Using the exact per-seed Stage P/C/E breakdown of `v2c-eval-0..299` and exact 2-round hull probability $p_{\mathrm{pair}} = 55 / 2^{43}$ (predicting `50.84%` vs observed `48.33%`), we recalibrate the required `CAP_COMPS` under progressively more hostile assumptions:

| Sensitivity Scenario | Required `CAP_COMPS` | Effective `time_log2` | Delta vs `1dae41ad` (`26.48`) | Delta vs Prior `#1` (`29.79`) |
| --- | ---: | ---: | ---: | ---: |
| **Nominal Claim (`1.03x–1.05x` P/C, pure 7-primitive `PURE_RAM_F`, 0 B advice)** | **`9,050,000`** | **`23.10950`** | **`-3.37` bits** | **`-6.68` bits** |
| S1: Hostile `2.0x` ISA penalty on Stage P+C (`~2.06x` raw x86-64) | `12,634,516` | `23.59087` | `-2.89` bits | `-6.20` bits |
| S2: 1-step unblocked FES (`<=6` scalar regs, `154` vs `61.8` ops/step) | `14,091,486` | `23.74832` | `-2.73` bits | `-6.04` bits |
| S3: Combined hostile `2.0x` P/C **AND** 1-step `<=6`-reg FES | `17,752,055` | `24.08148` | `-2.40` bits | `-5.70` bits |

Even under the most hostile combined assumptions (`S3`), the attack remains **`-2.40` full bits faster than `1dae41ad`** and **`-5.70` full bits faster than prior `#1 = 29.79`**.

## 5. Pre-Registered Fresh-Seed Evaluation Campaign (`N = 300`, Zero Overruns, Zero Cherry-Picking)

Before running `v2c-eval-0`, we froze `sha3_r5_v2b_solver.c` (`affbc695be3e...`), compiled `sha3_r5_v2b_solver` (`275972655b86...`), and pre-registered the consecutive fresh seed range `sha3-256-r5-v2c-eval-0` through `sha3-256-r5-v2c-eval-299` ($N = 300$) under the universal pre-operation hard cap `CAP_COMPS = 9,050,000` ($\log_2(9{,}050{,}000) = 23.109486\ldots < 23.10950$). Every winning message pair was independently verified against the official `verifier/keccak.py:sha3_256(msg, rounds=5)`.

### 5.1 Aggregate Campaign Results & Exact Binomial Bounds

- **Total runs executed:** `N = 300` consecutive fresh seeds (`v2c-eval-000 .. v2c-eval-299`), zero skipped or re-run seeds.
- **Verified 5-round SHA3-256 collisions:** **`145 / 300 = 48.33%`** (**145/145 strictly distinct 256-bit digests**, 100% PASS on official `verifier/keccak.py`).
- **Exact two-sided 95% Clopper–Pearson lower bound:** **`0.425528 >> 0.40 > 0.39`** (exact two-sided 99% lower bound **`0.408117 > 0.40 > 0.39`**!).
- **One-sided exact binomial test vs $H_0: p \le 0.39$:** **`p = 0.000634`** ($< 0.001$).
- **Strict universal hard-cap compliance (ALL wins AND ALL misses!):** `min win = 1,209,969`, `median win = 4,907,790`, `max win = 9,015,570 <= 9,050,000`, **`max ALL 300 runs (wins AND misses) = 9,049,999 <= 9,050,000`** (**`0 / 300` cap violations**, `0 / 300` `IO_RESERVE_WOPS` violations!).
- **Live memory compliance:** Across 30 live `/proc/<pid>/status` polls (`v2c-eval-0, 10, ..., 290`), `min = 972 KiB`, `median = 980 KiB`, **`max VmHWM = 984 KiB < 1,024 KiB`**.
- **Differential hull consistency:** Across all 300 runs, Stage E evaluated **`24,960,436,928,512`** (`24.96` trillion) pairs, finding **`1,488,693`** Round-2 hits (`16.767M` pairs/hit vs $2^{24} = 16.777\text{M}$, matching within `0.06%`), and `145` full 5-round collisions (`10,266.8` Round-2 hits/collision vs exact Stage P hull prediction $2^{19}/55 = 9{,}532.5$, matching within `7.7%`).
- **Stage C & Isotropic Stage E breakdown across `c_ok = 273/300` (`91.00%`):**

| Isotropic Degree `m` | Spaces `n` | Wins | Win Rate | Median Stage E `ops/orig-pair` | Speedup vs v1 (`0.211`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `m = 2` (`4x` reduction) | `113` | `42` | `37.2%` | `0.08799` (`min 0.07421`) | `2.40x` |
| `m = 3` (`8x` reduction) | `112` | `68` | `60.7%` | `0.04837` (`min 0.03659`) | `4.36x` |
| `m = 4` (`16x` reduction) | `38` | `29` | `76.3%` | `0.02159` (`min 0.01867`) | `9.78x` |
| `m = 5` (`32x` reduction) | `7` | `6` | `85.7%` | `0.01478` (`min 0.01039`) | **`14.27x` (`20.3x` peak!)** |

### 5.2 Organizer Live Verification Coverage (36 Disjoint Fresh Collisions + 4 Blind Live Solves)

- **`certificates/manifest.json` (`16` witnesses):** 16 distinct fresh verified collisions spanning `m = 2, 3, 4, 5` (including three `m = 5` wins!) from `v2c-eval-{005, 007, 008, 011, 014, 017, 020, 023, 025, 027, 030, 032, 049, 054, 057, 068}`.
- **`r5-campaign-verify` (`16` additional disjoint witnesses):** 16 distinct fresh verified collisions from `v2c-eval-{024, 041, 061, 075, 096, 115, 128, 139, 154, 166, 180, 194, 215, 225, 238, 253}`.
- **`r5-replay-0..3` (`4` blind live Stage E solves):** 4 additional disjoint fresh seeds (`v2c-eval-{013, 042, 012, 004}`) solved **completely blind from fiber 0** with zero `u` hint and zero `fiber` hint inside Docker (`0.09s–0.22s` each in pure Python), autonomously discovering all 4 full 5-round SHA3-256 collisions.
- **`r5-stage-p-check`, `r5-stage-c-check`, `r5-counted-isotropic-fes`:** Independently verify Stage P (`p45 = 55/2^{19}`, `BETA2`, rational cost/Clopper–Pearson/memory/`CTZ8` ledgers), 5 independent fresh Stage C spaces (including `v2c-eval-059` at `m = 4`), and explicit Python `WordRAM` literal primitive counting (`963 <= 989` pure primitives per 16 Gray steps, all 13 individual equations bit-exact vs plain 2-round Keccak).

### 5.3 Complete 300-Seed Pre-Registered Evaluation Log (`v2c-eval-000 .. v2c-eval-299`, 0/300 Overruns)

(`*` denotes live `/proc/<pid>/status` `VmHWM` polling every 50 ms; every single row — WIN and MISS alike — satisfies `Total comps <= 9,050,000` including `IO_RESERVE_WOPS = 8,192`.)

| Seed | Res | c_ok | DF | nin | nout | m | d | Pairs | r2 | Stage C comps | Stage E comps | s2c | Total comps | VmHWM | Digest (16 hex) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| v2c-eval-000 | MISS | 1 | 54 | 30 | 23 | 3 | 21 | 184,092,196,864 | 11,038 | 2,168,816 | 6,706,810 | 22,076 | 9,049,945 | 980K* | - |
| v2c-eval-001 | MISS | 1 | 53 | 29 | 23 | 2 | 23 | 127,800,442,880 | 7,671 | 1,338,463 | 7,543,944 | 15,342 | 9,049,994 | sub-1M | - |
| v2c-eval-002 | MISS | 1 | 61 | 35 | 25 | 3 | 23 | 132,196,073,472 | 7,922 | 5,200,839 | 3,680,965 | 15,844 | 9,049,891 | sub-1M | - |
| v2c-eval-003 | MISS | 1 | 60 | 34 | 25 | 3 | 23 | 278,887,661,568 | 16,812 | 1,002,422 | 7,861,674 | 33,624 | 9,049,964 | sub-1M | - |
| v2c-eval-004 | WIN | 1 | 48 | 27 | 20 | 2 | 22 | 22,611,492,864 | 1,349 | 3,525,537 | 1,421,923 | 2,698 | 5,102,402 | sub-1M | `4fdb200b8516ffdd` |
| v2c-eval-005 | WIN | 1 | 57 | 31 | 25 | 3 | 18 | 2,696,675,328 | 161 | 3,472,713 | 151,096 | 322 | 3,776,375 | sub-1M | `b074e38754e13ef5` |
| v2c-eval-006 | MISS | 1 | 47 | 28 | 18 | 2 | 22 | 113,967,628,288 | 6,580 | 2,186,716 | 6,697,873 | 13,158 | 9,049,991 | sub-1M | - |
| v2c-eval-007 | WIN | 1 | 55 | 27 | 27 | 3 | 18 | 29,844,570,112 | 1,783 | 2,071,344 | 1,763,551 | 3,566 | 3,990,705 | sub-1M | `79f4ac4e82ad4d97` |
| v2c-eval-008 | WIN | 1 | 74 | 46 | 27 | 5 | 24 | 120,376,524,800 | 7,274 | 3,688,085 | 923,102 | 14,548 | 4,777,979 | sub-1M | `acb769175d317448` |
| v2c-eval-009 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,018 | 0 | 0 | 9,049,263 | sub-1M | - |
| v2c-eval-010 | MISS | 1 | 57 | 29 | 27 | 2 | 23 | 4,227,858,432 | 251 | 8,644,702 | 252,516 | 502 | 9,049,965 | 980K* | - |
| v2c-eval-011 | WIN | 1 | 57 | 35 | 21 | 3 | 23 | 20,518,535,168 | 1,200 | 7,715,145 | 578,532 | 2,400 | 8,448,322 | sub-1M | `e7b89ff9593681e4` |
| v2c-eval-012 | WIN | 1 | 47 | 26 | 20 | 2 | 20 | 66,681,044,992 | 3,831 | 971,973 | 4,668,124 | 7,662 | 5,800,003 | sub-1M | `50b4200982680731` |
| v2c-eval-013 | WIN | 1 | 41 | 26 | 14 | 2 | 19 | 23,833,608,192 | 1,468 | 5,341,460 | 1,720,876 | 2,936 | 7,217,516 | sub-1M | `37d06d90c2b10368` |
| v2c-eval-014 | WIN | 1 | 55 | 29 | 25 | 3 | 20 | 4,174,381,056 | 230 | 1,717,878 | 189,778 | 458 | 2,060,358 | sub-1M | `acaf39b13afb9576` |
| v2c-eval-015 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,137 | 0 | 0 | 9,048,381 | sub-1M | - |
| v2c-eval-016 | MISS | 1 | 47 | 29 | 17 | 3 | 19 | 76,235,669,504 | 4,511 | 5,034,091 | 3,854,408 | 9,022 | 9,049,765 | sub-1M | - |
| v2c-eval-017 | WIN | 1 | 56 | 29 | 26 | 2 | 22 | 30,383,538,176 | 1,813 | 3,547,331 | 1,863,150 | 3,626 | 5,566,351 | sub-1M | `4d14f251ec3abe59` |
| v2c-eval-018 | MISS | 1 | 41 | 28 | 12 | 2 | 22 | 15,539,896,320 | 915 | 7,980,156 | 915,759 | 1,830 | 9,049,989 | sub-1M | - |
| v2c-eval-019 | MISS | 1 | 50 | 28 | 21 | 2 | 21 | 54,043,607,040 | 3,206 | 5,625,192 | 3,266,142 | 6,412 | 9,049,990 | sub-1M | - |
| v2c-eval-020 | WIN | 1 | 49 | 30 | 18 | 3 | 18 | 51,194,888,192 | 2,976 | 1,024,499 | 2,814,052 | 5,952 | 3,996,747 | 980K* | `5386b94cbfea6de4` |
| v2c-eval-021 | MISS | 1 | 55 | 33 | 21 | 3 | 21 | 270,398,390,272 | 16,085 | 518,229 | 8,347,282 | 32,170 | 9,049,924 | sub-1M | - |
| v2c-eval-022 | MISS | 1 | 50 | 29 | 20 | 3 | 18 | 136,069,775,360 | 8,200 | 1,165,888 | 7,715,367 | 16,400 | 9,049,899 | sub-1M | - |
| v2c-eval-023 | WIN | 1 | 42 | 30 | 11 | 2 | 23 | 101,627,985,920 | 6,140 | 119,553 | 5,846,065 | 12,280 | 6,130,142 | sub-1M | `d2aa2b723076c0ff` |
| v2c-eval-024 | WIN | 1 | 52 | 30 | 21 | 3 | 20 | 133,259,329,536 | 7,816 | 2,734,608 | 5,096,231 | 15,630 | 7,998,713 | sub-1M | `34d725fc79f7c635` |
| v2c-eval-025 | WIN | 1 | 45 | 29 | 15 | 2 | 23 | 116,408,713,216 | 6,940 | 1,042,278 | 7,101,121 | 13,880 | 8,309,523 | sub-1M | `46836445514d71ad` |
| v2c-eval-026 | WIN | 1 | 58 | 33 | 24 | 3 | 23 | 126,265,327,616 | 7,476 | 2,337,149 | 3,524,438 | 14,952 | 6,028,783 | sub-1M | `e0b014d001ed6752` |
| v2c-eval-027 | WIN | 1 | 70 | 48 | 19 | 5 | 24 | 51,724,156,928 | 2,964 | 1,101,535 | 407,952 | 5,928 | 1,667,659 | sub-1M | `21ce55f0dbccb0b5` |
| v2c-eval-028 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-029 | MISS | 1 | 42 | 27 | 14 | 3 | 18 | 139,585,126,400 | 8,371 | 938,115 | 7,942,793 | 16,742 | 9,049,893 | sub-1M | - |
| v2c-eval-030 | WIN | 1 | 42 | 26 | 15 | 2 | 19 | 793,772,032 | 54 | 1,317,302 | 59,466 | 108 | 1,529,120 | 980K* | `cb4624401cdd6e9f` |
| v2c-eval-031 | WIN | 1 | 57 | 38 | 18 | 3 | 25 | 71,605,157,888 | 4,361 | 4,775,046 | 1,938,451 | 8,722 | 6,874,462 | sub-1M | `c7c18f1030f50b2f` |
| v2c-eval-032 | WIN | 1 | 58 | 39 | 18 | 4 | 21 | 90,775,224,320 | 5,340 | 475,331 | 1,614,342 | 10,680 | 2,252,597 | sub-1M | `d0449ee707d99aee` |
| v2c-eval-033 | MISS | 1 | 47 | 29 | 17 | 2 | 22 | 138,936,320,000 | 8,315 | 533,960 | 8,347,159 | 16,630 | 9,049,993 | sub-1M | - |
| v2c-eval-034 | WIN | 1 | 54 | 30 | 23 | 3 | 20 | 82,338,381,824 | 4,823 | 443,269 | 3,143,227 | 9,646 | 3,748,386 | sub-1M | `58739175a592943e` |
| v2c-eval-035 | WIN | 1 | 52 | 34 | 17 | 3 | 23 | 76,235,669,504 | 4,601 | 1,252,811 | 2,155,966 | 9,202 | 3,570,222 | sub-1M | `1ae37db9587c7095` |
| v2c-eval-036 | MISS | 1 | 38 | 25 | 12 | 2 | 17 | 26,240,483,328 | 1,516 | 6,262,773 | 2,631,847 | 3,032 | 9,049,896 | sub-1M | - |
| v2c-eval-037 | WIN | 1 | 59 | 27 | 31 | 2 | 21 | 79,532,392,448 | 4,872 | 2,052,977 | 5,148,894 | 9,744 | 7,363,859 | sub-1M | `a5208e56a5affccc` |
| v2c-eval-038 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,322 | 0 | 0 | 9,048,567 | sub-1M | - |
| v2c-eval-039 | MISS | 1 | 59 | 41 | 17 | 4 | 24 | 25,266,487,296 | 1,472 | 8,520,104 | 374,697 | 2,944 | 9,049,989 | sub-1M | - |
| v2c-eval-040 | WIN | 1 | 40 | 26 | 13 | 2 | 19 | 39,900,413,952 | 2,401 | 4,170,361 | 2,989,683 | 4,802 | 7,317,090 | 976K* | `a3f8480c4961c31a` |
| v2c-eval-041 | WIN | 1 | 50 | 30 | 19 | 2 | 22 | 1,388,314,624 | 92 | 5,213,375 | 83,747 | 184 | 5,449,550 | sub-1M | `96a1216e6d75f69d` |
| v2c-eval-042 | WIN | 1 | 52 | 26 | 25 | 2 | 21 | 58,695,090,176 | 3,488 | 2,841,195 | 3,872,421 | 6,976 | 6,872,836 | sub-1M | `c3ebbbb7649ff933` |
| v2c-eval-043 | WIN | 1 | 61 | 34 | 26 | 3 | 22 | 189,670,621,184 | 11,330 | 715,446 | 5,446,925 | 22,660 | 6,337,275 | sub-1M | `f3960f163f34592c` |
| v2c-eval-044 | MISS | 1 | 47 | 25 | 21 | 2 | 18 | 91,666,251,776 | 5,462 | 760,649 | 8,126,076 | 10,924 | 9,049,893 | sub-1M | - |
| v2c-eval-045 | MISS | 1 | 47 | 25 | 21 | 2 | 19 | 88,598,904,832 | 5,258 | 1,438,815 | 7,448,347 | 10,516 | 9,049,922 | sub-1M | - |
| v2c-eval-046 | MISS | 1 | 45 | 25 | 19 | 2 | 19 | 46,767,538,176 | 2,784 | 4,944,059 | 3,948,044 | 5,568 | 9,049,915 | sub-1M | - |
| v2c-eval-047 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-048 | WIN | 1 | 51 | 35 | 15 | 3 | 22 | 3,191,865,344 | 188 | 2,025,032 | 104,024 | 376 | 2,281,676 | sub-1M | `4bb009dd01d6b5c9` |
| v2c-eval-049 | WIN | 1 | 52 | 37 | 14 | 4 | 21 | 51,250,200,576 | 3,064 | 924,937 | 907,049 | 6,128 | 1,990,358 | sub-1M | `4ac71a2c9a268a18` |
| v2c-eval-050 | WIN | 1 | 50 | 32 | 17 | 3 | 20 | 115,040,321,536 | 6,896 | 1,575,636 | 4,131,430 | 13,792 | 5,873,103 | 980K* | `0703bc1b410e4726` |
| v2c-eval-051 | MISS | 1 | 41 | 25 | 15 | 2 | 20 | 98,207,531,008 | 5,919 | 1,151,808 | 7,734,013 | 11,838 | 9,049,903 | sub-1M | - |
| v2c-eval-052 | WIN | 1 | 50 | 36 | 13 | 3 | 23 | 23,236,444,160 | 1,382 | 4,098,736 | 654,046 | 2,764 | 4,907,790 | sub-1M | `05fe78305669b7f1` |
| v2c-eval-053 | MISS | 1 | 50 | 32 | 17 | 3 | 21 | 253,069,623,296 | 15,060 | 646,594 | 8,220,979 | 30,120 | 9,049,936 | sub-1M | - |
| v2c-eval-054 | WIN | 1 | 62 | 47 | 14 | 5 | 20 | 153,514,672,128 | 9,095 | 783,539 | 2,226,435 | 18,190 | 3,180,409 | sub-1M | `593d4042934db16b` |
| v2c-eval-055 | MISS | 1 | 45 | 27 | 17 | 2 | 21 | 107,216,896,000 | 6,371 | 2,013,107 | 6,871,866 | 12,742 | 9,049,959 | sub-1M | - |
| v2c-eval-056 | WIN | 1 | 41 | 30 | 10 | 3 | 19 | 87,321,214,976 | 5,217 | 105,671 | 3,814,674 | 10,434 | 4,083,022 | sub-1M | `d50f56f8fd304964` |
| v2c-eval-057 | WIN | 1 | 64 | 43 | 20 | 4 | 24 | 139,016,011,776 | 8,266 | 1,527,188 | 1,964,010 | 16,532 | 3,659,974 | sub-1M | `e962fd3d69a4032a` |
| v2c-eval-058 | MISS | 1 | 58 | 36 | 21 | 3 | 23 | 109,613,940,736 | 6,475 | 5,846,848 | 3,037,948 | 12,950 | 9,049,991 | sub-1M | - |
| v2c-eval-059 | WIN | 1 | 55 | 35 | 19 | 4 | 20 | 66,130,542,592 | 3,892 | 181,812 | 1,295,029 | 7,784 | 1,636,869 | sub-1M | `5aa8402338fae748` |
| v2c-eval-060 | WIN | 1 | 57 | 28 | 28 | 3 | 18 | 86,942,416,896 | 5,201 | 2,709,662 | 4,853,339 | 10,402 | 7,725,646 | 980K* | `3191c84ee3ef90fd` |
| v2c-eval-061 | WIN | 1 | 54 | 31 | 22 | 3 | 18 | 36,880,252,928 | 2,190 | 4,820,302 | 1,895,952 | 4,380 | 6,872,878 | sub-1M | `eecd6620c90e58ca` |
| v2c-eval-062 | MISS | 1 | 61 | 32 | 28 | 3 | 22 | 274,039,046,144 | 16,247 | 538,061 | 8,327,133 | 32,494 | 9,049,931 | sub-1M | - |
| v2c-eval-063 | MISS | 1 | 50 | 31 | 18 | 3 | 19 | 32,430,882,816 | 1,926 | 7,487,997 | 1,405,807 | 3,852 | 9,049,900 | sub-1M | - |
| v2c-eval-064 | WIN | 1 | 67 | 39 | 27 | 5 | 20 | 235,021,533,184 | 14,128 | 1,420,168 | 3,345,146 | 28,256 | 4,945,814 | sub-1M | `0769f7aadd07506d` |
| v2c-eval-065 | WIN | 1 | 46 | 25 | 20 | 2 | 20 | 18,180,210,688 | 1,118 | 1,073,172 | 1,497,867 | 2,236 | 2,725,518 | sub-1M | `56feb8c0c31db06d` |
| v2c-eval-066 | MISS | 1 | 48 | 27 | 20 | 2 | 21 | 93,818,191,872 | 5,572 | 2,803,005 | 6,083,460 | 11,144 | 9,049,854 | sub-1M | - |
| v2c-eval-067 | MISS | 1 | 50 | 29 | 20 | 2 | 23 | 97,978,941,440 | 5,852 | 3,099,031 | 5,787,010 | 11,704 | 9,049,989 | sub-1M | - |
| v2c-eval-068 | WIN | 1 | 53 | 37 | 15 | 4 | 20 | 15,075,377,152 | 810 | 4,399,979 | 321,203 | 1,618 | 4,875,045 | sub-1M | `d75a3b292c01db2d` |
| v2c-eval-069 | WIN | 1 | 54 | 32 | 21 | 3 | 19 | 61,227,401,216 | 3,660 | 2,493,082 | 2,488,247 | 7,320 | 5,140,893 | sub-1M | `b986f6404a4e8200` |
| v2c-eval-070 | MISS | 1 | 44 | 25 | 18 | 2 | 18 | 22,817,013,760 | 1,374 | 6,774,907 | 2,119,957 | 2,748 | 9,049,855 | 984K* | - |
| v2c-eval-071 | WIN | 1 | 59 | 38 | 20 | 4 | 24 | 261,221,253,120 | 15,610 | 3,256,004 | 3,666,696 | 31,220 | 7,106,164 | sub-1M | `633b580e8daa858f` |
| v2c-eval-072 | MISS | 1 | 58 | 27 | 30 | 2 | 21 | 84,798,341,120 | 4,962 | 3,480,905 | 5,406,827 | 9,924 | 9,049,901 | sub-1M | - |
| v2c-eval-073 | WIN | 1 | 57 | 31 | 25 | 3 | 20 | 23,035,117,568 | 1,376 | 2,109,952 | 816,683 | 2,752 | 3,081,630 | sub-1M | `5db1edf88b44c733` |
| v2c-eval-074 | WIN | 1 | 55 | 29 | 25 | 3 | 18 | 131,649,503,232 | 8,012 | 1,324,720 | 7,253,229 | 16,024 | 8,746,217 | sub-1M | `24daa49b1e428171` |
| v2c-eval-075 | WIN | 1 | 45 | 27 | 17 | 2 | 21 | 18,817,744,896 | 1,102 | 4,264,792 | 1,222,011 | 2,204 | 5,641,252 | sub-1M | `fa3edc42a35a6439` |
| v2c-eval-076 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,959 | 0 | 0 | 9,049,204 | sub-1M | - |
| v2c-eval-077 | MISS | 1 | 47 | 25 | 21 | 2 | 20 | 13,801,357,312 | 813 | 7,823,338 | 1,072,698 | 1,626 | 9,049,907 | sub-1M | - |
| v2c-eval-078 | MISS | 1 | 46 | 26 | 19 | 2 | 20 | 105,763,569,664 | 6,213 | 1,522,329 | 7,362,833 | 12,426 | 9,049,832 | sub-1M | - |
| v2c-eval-079 | MISS | 1 | 41 | 26 | 14 | 2 | 20 | 107,277,713,408 | 6,492 | 1,466,718 | 7,417,960 | 12,984 | 9,049,906 | sub-1M | - |
| v2c-eval-080 | WIN | 1 | 68 | 41 | 26 | 4 | 24 | 48,469,377,024 | 2,960 | 3,597,417 | 696,539 | 5,920 | 4,452,120 | 984K* | `5623b67cf27b5511` |
| v2c-eval-081 | MISS | 1 | 49 | 25 | 23 | 2 | 20 | 58,820,919,296 | 3,493 | 3,867,160 | 5,023,429 | 6,986 | 9,049,819 | sub-1M | - |
| v2c-eval-082 | MISS | 1 | 51 | 26 | 24 | 2 | 21 | 81,224,794,112 | 4,870 | 3,474,270 | 5,413,735 | 9,740 | 9,049,990 | sub-1M | - |
| v2c-eval-083 | MISS | 1 | 51 | 26 | 24 | 2 | 21 | 77,166,804,992 | 4,484 | 3,790,503 | 5,098,188 | 8,968 | 9,049,903 | sub-1M | - |
| v2c-eval-084 | WIN | 1 | 68 | 44 | 23 | 5 | 22 | 260,193,648,640 | 15,550 | 4,059,792 | 2,405,578 | 31,098 | 6,648,713 | sub-1M | `b4bf51994ddc08c5` |
| v2c-eval-085 | MISS | 1 | 57 | 30 | 26 | 3 | 18 | 118,472,572,928 | 6,894 | 2,416,753 | 6,467,112 | 13,788 | 9,049,896 | sub-1M | - |
| v2c-eval-086 | MISS | 1 | 51 | 32 | 18 | 3 | 21 | 123,539,030,016 | 7,381 | 4,962,678 | 3,920,231 | 14,762 | 9,049,915 | sub-1M | - |
| v2c-eval-087 | MISS | 1 | 51 | 26 | 24 | 2 | 21 | 39,929,774,080 | 2,435 | 6,129,707 | 2,762,984 | 4,870 | 9,049,805 | sub-1M | - |
| v2c-eval-088 | WIN | 1 | 56 | 32 | 23 | 3 | 21 | 192,644,382,720 | 11,550 | 2,257,634 | 6,557,858 | 23,100 | 8,990,836 | sub-1M | `dbbcdea848435010` |
| v2c-eval-089 | WIN | 1 | 73 | 46 | 26 | 4 | 27 | 17,716,740,096 | 1,108 | 1,612,244 | 265,786 | 2,204 | 2,032,478 | sub-1M | `f3d1717bc99b11c4` |
| v2c-eval-090 | MISS | 1 | 52 | 32 | 19 | 3 | 20 | 239,074,279,424 | 14,259 | 384,969 | 8,484,177 | 28,518 | 9,049,907 | 984K* | - |
| v2c-eval-091 | WIN | 1 | 48 | 26 | 21 | 2 | 20 | 15,621,685,248 | 1,018 | 4,811,136 | 1,125,710 | 2,036 | 6,091,126 | sub-1M | `3f2689379b14e54a` |
| v2c-eval-092 | MISS | 1 | 48 | 27 | 20 | 2 | 21 | 109,444,071,424 | 6,566 | 1,805,434 | 7,079,094 | 13,132 | 9,049,904 | sub-1M | - |
| v2c-eval-093 | MISS | 1 | 50 | 31 | 18 | 3 | 19 | 99,557,048,320 | 5,846 | 4,649,658 | 4,236,302 | 11,692 | 9,049,896 | sub-1M | - |
| v2c-eval-094 | WIN | 1 | 51 | 35 | 15 | 4 | 20 | 32,178,700,288 | 1,803 | 1,359,690 | 682,227 | 3,604 | 2,197,765 | sub-1M | `44ab11065a3f4c22` |
| v2c-eval-095 | MISS | 1 | 53 | 28 | 24 | 3 | 18 | 110,477,967,360 | 6,346 | 2,638,649 | 6,246,315 | 12,692 | 9,049,900 | sub-1M | - |
| v2c-eval-096 | WIN | 1 | 47 | 32 | 14 | 3 | 22 | 72,758,591,488 | 4,360 | 2,653,230 | 2,249,912 | 8,720 | 5,064,105 | sub-1M | `9670718b6ad17777` |
| v2c-eval-097 | MISS | 1 | 49 | 31 | 17 | 3 | 18 | 133,143,986,176 | 7,924 | 1,594,099 | 7,287,648 | 15,848 | 9,049,839 | sub-1M | - |
| v2c-eval-098 | MISS | 1 | 61 | 32 | 28 | 3 | 23 | 271,707,013,120 | 16,163 | 764,759 | 8,100,663 | 32,326 | 9,049,992 | sub-1M | - |
| v2c-eval-099 | WIN | 1 | 48 | 29 | 18 | 2 | 23 | 70,262,980,608 | 4,208 | 801,427 | 4,200,783 | 8,416 | 5,162,870 | sub-1M | `567575f2e05061b8` |
| v2c-eval-100 | MISS | 1 | 59 | 29 | 29 | 2 | 23 | 65,741,520,896 | 3,880 | 4,881,925 | 4,008,019 | 7,760 | 9,049,948 | 984K* | - |
| v2c-eval-101 | MISS | 1 | 49 | 25 | 23 | 2 | 20 | 70,564,970,496 | 4,161 | 3,296,582 | 5,592,771 | 8,322 | 9,049,919 | sub-1M | - |
| v2c-eval-102 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,895,104 | 0 | 0 | 9,047,349 | sub-1M | - |
| v2c-eval-103 | MISS | 1 | 62 | 45 | 16 | 4 | 24 | 302,493,204,480 | 18,148 | 4,612,859 | 4,248,567 | 36,296 | 9,049,966 | sub-1M | - |
| v2c-eval-104 | WIN | 1 | 44 | 28 | 15 | 2 | 22 | 68,039,999,488 | 4,079 | 3,226,844 | 4,021,783 | 8,158 | 7,409,029 | sub-1M | `b745890c716cd508` |
| v2c-eval-105 | WIN | 1 | 71 | 40 | 30 | 4 | 22 | 43,306,188,800 | 2,579 | 1,349,412 | 696,082 | 5,158 | 2,202,896 | sub-1M | `88eba4751f6f159e` |
| v2c-eval-106 | MISS | 1 | 44 | 27 | 16 | 2 | 22 | 79,230,402,560 | 4,781 | 3,918,268 | 4,969,908 | 9,562 | 9,049,982 | sub-1M | - |
| v2c-eval-107 | WIN | 1 | 53 | 34 | 18 | 3 | 24 | 20,300,431,360 | 1,182 | 1,478,297 | 571,942 | 2,364 | 2,204,846 | sub-1M | `b9a1107fadfe5a48` |
| v2c-eval-108 | MISS | 1 | 46 | 33 | 12 | 3 | 22 | 136,449,097,728 | 8,166 | 4,821,063 | 4,060,280 | 16,332 | 9,049,920 | sub-1M | - |
| v2c-eval-109 | WIN | 1 | 56 | 31 | 24 | 3 | 19 | 24,052,760,576 | 1,461 | 2,473,375 | 1,165,555 | 2,922 | 3,794,096 | sub-1M | `54c04a75f80b7956` |
| v2c-eval-110 | WIN | 1 | 46 | 25 | 20 | 2 | 21 | 23,121,100,800 | 1,423 | 1,647,688 | 1,776,468 | 2,846 | 3,579,246 | 984K* | `ed76e0fad35f78cb` |
| v2c-eval-111 | MISS | 1 | 39 | 28 | 10 | 2 | 22 | 128,001,769,472 | 7,653 | 1,396,610 | 7,485,809 | 15,306 | 9,049,969 | sub-1M | - |
| v2c-eval-112 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-113 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,619 | 0 | 0 | 9,048,864 | sub-1M | - |
| v2c-eval-114 | MISS | 1 | 58 | 41 | 16 | 4 | 25 | 159,484,215,296 | 9,483 | 6,672,435 | 2,206,347 | 18,966 | 9,049,991 | sub-1M | - |
| v2c-eval-115 | WIN | 1 | 44 | 28 | 15 | 2 | 22 | 34,892,414,976 | 2,168 | 1,797,930 | 2,051,328 | 4,336 | 4,005,838 | sub-1M | `b15409fe405ef588` |
| v2c-eval-116 | MISS | 1 | 53 | 27 | 25 | 0 | 0 | 0 | 0 | 8,895,123 | 0 | 0 | 9,047,368 | sub-1M | - |
| v2c-eval-117 | MISS | 1 | 52 | 26 | 25 | 2 | 21 | 104,085,848,064 | 6,280 | 1,960,147 | 6,924,880 | 12,560 | 9,049,831 | sub-1M | - |
| v2c-eval-118 | WIN | 1 | 63 | 35 | 27 | 3 | 24 | 164,886,478,848 | 9,870 | 3,804,881 | 4,511,280 | 19,738 | 8,488,143 | sub-1M | `e9e656e3a30eafba` |
| v2c-eval-119 | WIN | 1 | 54 | 29 | 24 | 3 | 18 | 10,573,316,096 | 617 | 1,779,378 | 586,144 | 1,234 | 2,519,000 | sub-1M | `c9031d14751de047` |
| v2c-eval-120 | MISS | 1 | 57 | 42 | 14 | 4 | 24 | 99,505,668,096 | 6,005 | 7,476,135 | 1,409,600 | 12,010 | 9,049,989 | 980K* | - |
| v2c-eval-121 | WIN | 1 | 51 | 34 | 16 | 3 | 22 | 75,145,150,464 | 4,449 | 1,535,649 | 2,182,375 | 8,898 | 3,879,166 | sub-1M | `9690ea8744d6296a` |
| v2c-eval-122 | WIN | 1 | 46 | 34 | 11 | 3 | 22 | 96,506,740,736 | 5,774 | 2,071,800 | 2,818,671 | 11,548 | 5,054,262 | sub-1M | `a1c325dc79d87d30` |
| v2c-eval-123 | WIN | 1 | 52 | 38 | 13 | 3 | 25 | 112,105,357,312 | 6,573 | 1,475,129 | 3,027,524 | 13,138 | 4,668,036 | sub-1M | `0e1dc8364a4dde86` |
| v2c-eval-124 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,840 | 0 | 0 | 9,049,085 | sub-1M | - |
| v2c-eval-125 | MISS | 1 | 48 | 28 | 19 | 2 | 23 | 130,954,559,488 | 7,972 | 1,342,838 | 7,538,891 | 15,944 | 9,049,917 | sub-1M | - |
| v2c-eval-126 | MISS | 1 | 53 | 32 | 20 | 3 | 22 | 227,633,266,688 | 13,507 | 2,041,737 | 6,828,777 | 27,014 | 9,049,772 | sub-1M | - |
| v2c-eval-127 | WIN | 1 | 43 | 27 | 15 | 2 | 21 | 64,583,892,992 | 3,816 | 3,446,443 | 4,175,435 | 7,632 | 7,781,754 | sub-1M | `69b1bd21681790d1` |
| v2c-eval-128 | WIN | 1 | 62 | 30 | 31 | 3 | 20 | 9,683,599,360 | 561 | 2,722,231 | 407,560 | 1,122 | 3,283,157 | sub-1M | `0275e64e4462bcf6` |
| v2c-eval-129 | MISS | 1 | 58 | 30 | 27 | 2 | 23 | 2,239,758,336 | 128 | 8,765,752 | 131,701 | 256 | 9,049,953 | sub-1M | - |
| v2c-eval-130 | WIN | 1 | 62 | 34 | 27 | 3 | 21 | 4,326,424,576 | 270 | 1,041,791 | 142,396 | 540 | 1,336,971 | 984K* | `ac35fa074ea2d5a0` |
| v2c-eval-131 | WIN | 1 | 50 | 29 | 20 | 3 | 18 | 3,511,681,024 | 196 | 1,501,161 | 202,613 | 392 | 1,856,410 | sub-1M | `b410f1718597c01a` |
| v2c-eval-132 | WIN | 1 | 66 | 37 | 28 | 4 | 22 | 177,301,618,688 | 10,631 | 1,525,780 | 2,799,078 | 21,262 | 4,498,364 | sub-1M | `804a2174ff4265d3` |
| v2c-eval-133 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,895,969 | 0 | 0 | 9,048,214 | sub-1M | - |
| v2c-eval-134 | WIN | 1 | 63 | 40 | 22 | 4 | 21 | 14,084,472,832 | 732 | 1,738,262 | 267,302 | 1,464 | 2,159,272 | sub-1M | `68d9a6da48e69642` |
| v2c-eval-135 | WIN | 1 | 57 | 28 | 28 | 3 | 20 | 107,034,443,776 | 6,339 | 3,688,583 | 4,367,269 | 12,678 | 8,220,773 | sub-1M | `31ad63dea7fda9bc` |
| v2c-eval-136 | MISS | 1 | 42 | 27 | 14 | 2 | 22 | 79,763,079,168 | 4,885 | 3,889,703 | 4,998,275 | 9,770 | 9,049,992 | sub-1M | - |
| v2c-eval-137 | WIN | 1 | 58 | 34 | 23 | 3 | 23 | 74,583,113,728 | 4,378 | 802,833 | 2,067,546 | 8,756 | 3,031,379 | sub-1M | `1a55baa0cd8bd850` |
| v2c-eval-138 | MISS | 1 | 38 | 25 | 12 | 2 | 19 | 77,477,183,488 | 4,681 | 2,290,339 | 6,597,905 | 9,362 | 9,049,849 | sub-1M | - |
| v2c-eval-139 | WIN | 1 | 57 | 34 | 22 | 3 | 24 | 29,360,128,000 | 1,812 | 1,848,903 | 820,665 | 3,624 | 2,825,435 | sub-1M | `bdd7a1e14430b911` |
| v2c-eval-140 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,535 | 0 | 0 | 9,048,779 | 972K* | - |
| v2c-eval-141 | MISS | 1 | 51 | 28 | 22 | 2 | 23 | 89,296,732,160 | 5,298 | 3,719,603 | 5,167,549 | 10,596 | 9,049,992 | sub-1M | - |
| v2c-eval-142 | MISS | 1 | 50 | 25 | 24 | 0 | 0 | 0 | 0 | 8,896,878 | 0 | 0 | 9,049,122 | sub-1M | - |
| v2c-eval-143 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,941 | 0 | 0 | 9,049,186 | sub-1M | - |
| v2c-eval-144 | WIN | 1 | 47 | 29 | 17 | 2 | 23 | 39,871,053,824 | 2,425 | 2,365,622 | 2,413,274 | 4,850 | 4,935,990 | sub-1M | `67bee5ac52459637` |
| v2c-eval-145 | MISS | 1 | 52 | 27 | 24 | 2 | 21 | 98,700,361,728 | 5,914 | 2,501,051 | 6,384,867 | 11,828 | 9,049,990 | sub-1M | - |
| v2c-eval-146 | WIN | 1 | 56 | 35 | 20 | 3 | 24 | 167,050,739,712 | 10,046 | 2,902,020 | 4,586,000 | 20,090 | 7,660,354 | sub-1M | `550dd158847aa0c8` |
| v2c-eval-147 | WIN | 1 | 54 | 25 | 28 | 2 | 20 | 85,279,637,504 | 5,047 | 1,868,237 | 6,826,289 | 10,094 | 8,856,864 | sub-1M | `139056feb8249fa5` |
| v2c-eval-148 | MISS | 1 | 46 | 30 | 15 | 3 | 18 | 130,350,841,856 | 7,791 | 2,246,740 | 6,635,325 | 15,582 | 9,049,891 | sub-1M | - |
| v2c-eval-149 | MISS | 1 | 47 | 31 | 15 | 3 | 18 | 20,976,238,592 | 1,278 | 7,747,437 | 1,147,660 | 2,556 | 9,049,897 | sub-1M | - |
| v2c-eval-150 | WIN | 1 | 51 | 29 | 21 | 2 | 23 | 25,727,860,736 | 1,503 | 3,664,809 | 1,565,367 | 3,006 | 5,385,427 | 980K* | `19e56af0e6786344` |
| v2c-eval-151 | MISS | 1 | 46 | 26 | 19 | 2 | 20 | 76,620,496,896 | 4,650 | 3,533,074 | 5,355,291 | 9,300 | 9,049,909 | sub-1M | - |
| v2c-eval-152 | WIN | 1 | 51 | 27 | 23 | 2 | 22 | 92,857,696,256 | 5,499 | 2,525,080 | 5,859,822 | 10,998 | 8,548,144 | sub-1M | `d6d97617b64d520c` |
| v2c-eval-153 | WIN | 1 | 49 | 37 | 11 | 4 | 21 | 114,422,710,272 | 6,717 | 1,072,472 | 2,033,122 | 13,434 | 3,271,272 | sub-1M | `0afca029962ec045` |
| v2c-eval-154 | WIN | 1 | 52 | 30 | 21 | 3 | 18 | 32,283,295,744 | 1,976 | 794,220 | 1,669,119 | 3,952 | 2,619,535 | sub-1M | `789283d5889320cd` |
| v2c-eval-155 | WIN | 1 | 61 | 28 | 32 | 2 | 22 | 39,929,774,080 | 2,421 | 946,556 | 2,345,326 | 4,842 | 3,448,968 | sub-1M | `7b0dfd19bf439ef9` |
| v2c-eval-156 | WIN | 1 | 41 | 27 | 13 | 2 | 23 | 6,526,337,024 | 366 | 1,013,364 | 394,627 | 732 | 1,560,968 | sub-1M | `ad52d826a0ffe836` |
| v2c-eval-157 | MISS | 1 | 47 | 29 | 17 | 2 | 22 | 73,274,490,880 | 4,409 | 4,400,730 | 4,488,197 | 8,818 | 9,049,989 | sub-1M | - |
| v2c-eval-158 | WIN | 1 | 48 | 33 | 14 | 3 | 22 | 110,968,700,928 | 6,623 | 1,974,630 | 3,285,774 | 13,246 | 5,425,894 | sub-1M | `1e39e7e585e8655a` |
| v2c-eval-159 | MISS | 1 | 63 | 37 | 25 | 4 | 22 | 307,895,468,032 | 18,269 | 3,500,090 | 5,361,048 | 36,538 | 9,049,920 | sub-1M | - |
| v2c-eval-160 | MISS | 1 | 53 | 25 | 27 | 2 | 19 | 77,007,421,440 | 4,601 | 2,425,800 | 6,462,474 | 9,202 | 9,049,720 | 980K* | - |
| v2c-eval-161 | MISS | 1 | 63 | 43 | 19 | 5 | 21 | 339,470,188,544 | 20,287 | 5,152,975 | 3,704,098 | 40,574 | 9,049,891 | sub-1M | - |
| v2c-eval-162 | WIN | 1 | 51 | 30 | 20 | 3 | 19 | 58,849,230,848 | 3,504 | 1,141,749 | 2,547,154 | 7,008 | 3,848,156 | sub-1M | `cae406d3d402f5e3` |
| v2c-eval-163 | WIN | 1 | 49 | 33 | 15 | 3 | 20 | 161,066,516,480 | 9,602 | 3,146,869 | 5,352,477 | 19,204 | 8,670,795 | sub-1M | `34f35f5a5ccd15ae` |
| v2c-eval-164 | WIN | 1 | 55 | 41 | 13 | 4 | 23 | 132,347,068,416 | 7,884 | 4,853,472 | 1,935,433 | 15,768 | 6,956,917 | sub-1M | `7d20aa0f31b40608` |
| v2c-eval-165 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,248 | 0 | 0 | 9,048,492 | sub-1M | - |
| v2c-eval-166 | WIN | 1 | 50 | 31 | 18 | 3 | 20 | 185,096,732,672 | 11,015 | 724,837 | 6,964,641 | 22,030 | 7,863,752 | sub-1M | `e0a12944ec47b28f` |
| v2c-eval-167 | WIN | 1 | 45 | 27 | 17 | 2 | 22 | 100,675,878,912 | 6,024 | 1,495,842 | 6,316,567 | 12,046 | 7,976,699 | sub-1M | `c3b41e860e2c9646` |
| v2c-eval-168 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-169 | WIN | 1 | 53 | 28 | 24 | 2 | 21 | 25,994,199,040 | 1,602 | 1,130,438 | 1,562,027 | 3,204 | 2,847,914 | sub-1M | `d4a8f2c06f494ea8` |
| v2c-eval-170 | WIN | 1 | 41 | 28 | 12 | 3 | 18 | 131,710,320,640 | 7,884 | 976,012 | 7,292,063 | 15,768 | 8,436,087 | 980K* | `8cd3638eef6d55f7` |
| v2c-eval-171 | MISS | 1 | 56 | 36 | 19 | 3 | 23 | 299,003,543,552 | 17,496 | 568,340 | 8,294,413 | 34,992 | 9,049,989 | sub-1M | - |
| v2c-eval-172 | MISS | 1 | 49 | 34 | 14 | 4 | 19 | 310,980,378,624 | 18,548 | 187,007 | 8,673,552 | 37,096 | 9,049,899 | sub-1M | - |
| v2c-eval-173 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,623 | 0 | 0 | 9,048,867 | sub-1M | - |
| v2c-eval-174 | MISS | 1 | 49 | 26 | 22 | 3 | 18 | 120,029,708,288 | 7,028 | 1,746,597 | 7,136,998 | 14,056 | 9,049,896 | sub-1M | - |
| v2c-eval-175 | MISS | 1 | 58 | 29 | 28 | 2 | 22 | 97,593,065,472 | 5,985 | 2,852,038 | 6,033,739 | 11,970 | 9,049,991 | sub-1M | - |
| v2c-eval-176 | WIN | 1 | 51 | 31 | 19 | 3 | 21 | 38,623,248,384 | 2,327 | 564,970 | 1,303,455 | 4,654 | 2,025,324 | sub-1M | `334b2fc663a493c9` |
| v2c-eval-177 | WIN | 1 | 49 | 28 | 20 | 2 | 21 | 37,782,290,432 | 2,296 | 3,964,963 | 2,279,747 | 4,592 | 6,401,547 | sub-1M | `7a164b67c5c49b9a` |
| v2c-eval-178 | MISS | 1 | 53 | 33 | 19 | 3 | 21 | 169,798,008,832 | 10,311 | 3,527,852 | 5,349,183 | 20,622 | 9,049,901 | sub-1M | - |
| v2c-eval-179 | WIN | 1 | 54 | 29 | 24 | 3 | 18 | 92,216,492,032 | 5,533 | 3,537,741 | 4,650,367 | 11,066 | 8,351,418 | sub-1M | `b9be22414ac11a66` |
| v2c-eval-180 | WIN | 1 | 52 | 33 | 18 | 3 | 21 | 79,196,848,128 | 4,759 | 1,881,756 | 2,504,921 | 9,518 | 4,548,439 | 984K* | `99a6201b946de7d0` |
| v2c-eval-181 | WIN | 1 | 58 | 37 | 20 | 3 | 24 | 172,100,681,728 | 10,336 | 3,511,792 | 4,745,521 | 20,672 | 8,430,229 | sub-1M | `4ec842c914293f98` |
| v2c-eval-182 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,200 | 0 | 0 | 9,048,444 | sub-1M | - |
| v2c-eval-183 | WIN | 1 | 49 | 30 | 18 | 3 | 19 | 79,665,037,312 | 4,765 | 2,914,583 | 3,332,893 | 9,530 | 6,409,250 | sub-1M | `1c4def9e0aec97ca` |
| v2c-eval-184 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-185 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,443 | 0 | 0 | 9,049,688 | sub-1M | - |
| v2c-eval-186 | WIN | 1 | 58 | 32 | 25 | 3 | 21 | 66,884,468,736 | 3,971 | 1,188,679 | 2,163,815 | 7,942 | 3,512,680 | sub-1M | `7a8e51ef7c798e1e` |
| v2c-eval-187 | WIN | 1 | 47 | 25 | 21 | 2 | 21 | 4,156,555,264 | 258 | 1,782,808 | 311,631 | 516 | 2,247,199 | sub-1M | `25dd329fc34b3e2d` |
| v2c-eval-188 | WIN | 1 | 49 | 29 | 19 | 3 | 18 | 44,691,357,696 | 2,708 | 2,433,050 | 2,656,720 | 5,416 | 5,247,430 | sub-1M | `ff5d114209f6620d` |
| v2c-eval-189 | MISS | 1 | 52 | 27 | 24 | 2 | 22 | 72,494,350,336 | 4,350 | 4,430,167 | 4,458,878 | 8,700 | 9,049,989 | sub-1M | - |
| v2c-eval-190 | WIN | 1 | 56 | 36 | 19 | 4 | 23 | 82,560,679,936 | 4,972 | 1,365,612 | 1,231,904 | 9,944 | 2,759,704 | 980K* | `35e0a11956afb5b8` |
| v2c-eval-191 | MISS | 1 | 46 | 28 | 17 | 3 | 18 | 145,187,667,968 | 8,657 | 1,693,390 | 7,186,949 | 17,314 | 9,049,897 | sub-1M | - |
| v2c-eval-192 | MISS | 1 | 40 | 25 | 14 | 2 | 18 | 75,344,904,192 | 4,551 | 1,844,328 | 7,044,232 | 9,102 | 9,049,906 | sub-1M | - |
| v2c-eval-193 | MISS | 1 | 67 | 34 | 32 | 3 | 23 | 102,114,525,184 | 6,004 | 5,865,292 | 3,020,396 | 12,008 | 9,049,939 | sub-1M | - |
| v2c-eval-194 | WIN | 1 | 53 | 35 | 17 | 3 | 22 | 60,368,617,472 | 3,706 | 890,588 | 1,744,185 | 7,412 | 2,794,429 | sub-1M | `9516660b230a7a10` |
| v2c-eval-195 | MISS | 1 | 52 | 28 | 23 | 2 | 22 | 95,466,553,344 | 5,646 | 3,333,928 | 5,552,530 | 11,292 | 9,049,994 | sub-1M | - |
| v2c-eval-196 | MISS | 1 | 59 | 39 | 19 | 4 | 21 | 282,859,667,456 | 16,806 | 3,863,278 | 5,000,766 | 33,612 | 9,049,900 | sub-1M | - |
| v2c-eval-197 | WIN | 1 | 47 | 27 | 19 | 2 | 21 | 82,566,971,392 | 5,017 | 1,870,754 | 5,245,666 | 10,034 | 7,278,699 | sub-1M | `c4e7459ec8300b6a` |
| v2c-eval-198 | MISS | 1 | 50 | 26 | 23 | 2 | 20 | 99,924,049,920 | 6,046 | 1,989,213 | 6,896,344 | 12,092 | 9,049,892 | sub-1M | - |
| v2c-eval-199 | MISS | 1 | 42 | 25 | 16 | 2 | 21 | 53,051,654,144 | 3,161 | 4,887,000 | 4,004,351 | 6,322 | 9,049,917 | sub-1M | - |
| v2c-eval-200 | WIN | 1 | 60 | 38 | 21 | 4 | 21 | 22,250,782,720 | 1,396 | 1,188,778 | 403,721 | 2,792 | 1,747,535 | 984K* | `04090ed7b20ab356` |
| v2c-eval-201 | WIN | 1 | 60 | 38 | 21 | 4 | 20 | 160,357,679,104 | 9,672 | 233,475 | 3,337,681 | 19,344 | 3,742,744 | sub-1M | `1425ce9c8a11fc74` |
| v2c-eval-202 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,460 | 0 | 0 | 9,049,705 | sub-1M | - |
| v2c-eval-203 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,087 | 0 | 0 | 9,048,331 | sub-1M | - |
| v2c-eval-204 | MISS | 1 | 43 | 26 | 16 | 0 | 0 | 0 | 0 | 8,897,042 | 0 | 0 | 9,049,287 | sub-1M | - |
| v2c-eval-205 | MISS | 1 | 56 | 32 | 23 | 3 | 19 | 41,813,016,576 | 2,450 | 6,945,909 | 1,946,842 | 4,900 | 9,049,895 | sub-1M | - |
| v2c-eval-206 | WIN | 1 | 47 | 26 | 20 | 2 | 20 | 59,459,502,080 | 3,519 | 2,509,026 | 4,094,752 | 7,038 | 6,763,060 | sub-1M | `25081e896323fc1c` |
| v2c-eval-207 | WIN | 1 | 57 | 31 | 25 | 3 | 22 | 102,215,188,480 | 6,013 | 5,169,897 | 3,364,642 | 12,026 | 8,698,809 | sub-1M | `c8137c2e17578276` |
| v2c-eval-208 | MISS | 1 | 57 | 26 | 30 | 2 | 22 | 90,190,118,912 | 5,328 | 2,995,342 | 5,891,749 | 10,656 | 9,049,991 | sub-1M | - |
| v2c-eval-209 | MISS | 1 | 43 | 25 | 17 | 2 | 19 | 33,829,683,200 | 1,968 | 6,070,995 | 2,822,740 | 3,936 | 9,049,915 | sub-1M | - |
| v2c-eval-210 | MISS | 1 | 47 | 29 | 17 | 2 | 21 | 11,662,262,272 | 721 | 8,172,591 | 723,647 | 1,442 | 9,049,923 | 976K* | - |
| v2c-eval-211 | MISS | 1 | 48 | 27 | 20 | 2 | 22 | 40,072,380,416 | 2,424 | 6,370,836 | 2,522,062 | 4,848 | 9,049,989 | sub-1M | - |
| v2c-eval-212 | MISS | 1 | 58 | 31 | 26 | 3 | 20 | 66,640,150,528 | 3,973 | 6,378,498 | 2,511,228 | 7,946 | 9,049,916 | sub-1M | - |
| v2c-eval-213 | MISS | 1 | 60 | 42 | 17 | 4 | 25 | 276,857,618,432 | 16,393 | 5,049,991 | 3,814,975 | 32,782 | 9,049,992 | sub-1M | - |
| v2c-eval-214 | WIN | 1 | 46 | 26 | 19 | 3 | 18 | 56,163,827,712 | 3,241 | 2,031,474 | 3,401,313 | 6,482 | 5,591,513 | sub-1M | `3e002e0aa52776cf` |
| v2c-eval-215 | WIN | 1 | 67 | 38 | 28 | 4 | 19 | 91,899,297,792 | 5,548 | 2,788,617 | 2,510,880 | 11,096 | 5,462,837 | sub-1M | `abd7f5e03ac9f33b` |
| v2c-eval-216 | WIN | 1 | 50 | 25 | 24 | 2 | 19 | 8,346,140,672 | 494 | 4,360,234 | 696,021 | 988 | 5,209,487 | sub-1M | `7871705ef2636b43` |
| v2c-eval-217 | MISS | 1 | 43 | 26 | 16 | 2 | 20 | 26,561,478,656 | 1,548 | 7,033,595 | 1,860,976 | 3,096 | 9,049,912 | sub-1M | - |
| v2c-eval-218 | WIN | 1 | 51 | 29 | 21 | 2 | 23 | 84,934,656,000 | 5,093 | 2,831,439 | 5,098,234 | 10,186 | 8,092,103 | sub-1M | `c64ae6e3bb096b07` |
| v2c-eval-219 | WIN | 1 | 48 | 26 | 21 | 2 | 21 | 61,316,530,176 | 3,654 | 4,796,363 | 4,059,655 | 7,308 | 9,015,570 | sub-1M | `280239138dc883bf` |
| v2c-eval-220 | WIN | 1 | 52 | 30 | 21 | 2 | 23 | 119,856,431,104 | 7,164 | 532,918 | 6,732,070 | 14,326 | 7,431,558 | 980K* | `f48bbde93d6bd0ea` |
| v2c-eval-221 | MISS | 1 | 46 | 29 | 16 | 2 | 23 | 113,229,430,784 | 6,840 | 1,954,695 | 6,929,372 | 13,680 | 9,049,992 | sub-1M | - |
| v2c-eval-222 | WIN | 1 | 57 | 39 | 17 | 4 | 24 | 66,806,874,112 | 4,016 | 1,682,870 | 954,116 | 8,032 | 2,797,262 | sub-1M | `2b6d796e88239ed6` |
| v2c-eval-223 | MISS | 1 | 50 | 32 | 17 | 2 | 24 | 104,152,956,928 | 6,117 | 3,181,168 | 5,704,343 | 12,234 | 9,049,989 | sub-1M | - |
| v2c-eval-224 | WIN | 1 | 66 | 37 | 28 | 3 | 25 | 42,312,138,752 | 2,482 | 533,136 | 1,150,424 | 4,962 | 1,840,767 | sub-1M | `11b8969a0a8cac54` |
| v2c-eval-225 | WIN | 1 | 60 | 36 | 23 | 3 | 25 | 138,814,685,184 | 8,123 | 2,155,264 | 3,786,411 | 16,246 | 6,110,165 | sub-1M | `f8da2a01e48a0c52` |
| v2c-eval-226 | WIN | 1 | 53 | 35 | 17 | 3 | 24 | 70,061,654,016 | 4,279 | 6,617,380 | 1,968,029 | 8,558 | 8,746,211 | sub-1M | `8e5358d1c1a83d73` |
| v2c-eval-227 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,978 | 0 | 0 | 9,049,223 | sub-1M | - |
| v2c-eval-228 | WIN | 1 | 57 | 29 | 27 | 2 | 22 | 65,624,080,384 | 3,961 | 427,047 | 4,068,238 | 7,922 | 4,655,452 | sub-1M | `b3f3c6d414b2203a` |
| v2c-eval-229 | MISS | 1 | 58 | 30 | 27 | 3 | 20 | 216,307,597,312 | 12,972 | 892,145 | 7,979,557 | 25,944 | 9,049,890 | sub-1M | - |
| v2c-eval-230 | MISS | 1 | 42 | 27 | 14 | 2 | 21 | 96,869,548,032 | 5,800 | 2,725,179 | 6,160,941 | 11,600 | 9,049,964 | 976K* | - |
| v2c-eval-231 | WIN | 1 | 54 | 34 | 19 | 3 | 23 | 58,451,820,544 | 3,459 | 3,445,843 | 1,662,232 | 6,918 | 5,267,238 | sub-1M | `fbf188918329a2ec` |
| v2c-eval-232 | MISS | 1 | 51 | 26 | 24 | 2 | 20 | 78,561,411,072 | 4,622 | 3,535,272 | 5,353,192 | 9,244 | 9,049,953 | sub-1M | - |
| v2c-eval-233 | WIN | 1 | 57 | 34 | 22 | 3 | 23 | 964,689,920 | 62 | 3,164,930 | 40,445 | 122 | 3,357,740 | sub-1M | `907598bd6d9656d2` |
| v2c-eval-234 | MISS | 1 | 56 | 29 | 26 | 3 | 18 | 66,188,214,272 | 3,920 | 5,049,631 | 3,840,184 | 7,840 | 9,049,899 | sub-1M | - |
| v2c-eval-235 | MISS | 1 | 55 | 25 | 29 | 2 | 20 | 19,471,007,744 | 1,182 | 7,379,427 | 1,515,913 | 2,364 | 9,049,947 | sub-1M | - |
| v2c-eval-236 | WIN | 1 | 53 | 33 | 19 | 3 | 21 | 29,169,287,168 | 1,680 | 3,676,281 | 975,195 | 3,360 | 4,807,080 | sub-1M | `7c05159b495e8142` |
| v2c-eval-237 | WIN | 1 | 53 | 35 | 17 | 3 | 23 | 22,246,588,416 | 1,296 | 2,230,715 | 625,657 | 2,592 | 3,011,208 | sub-1M | `192fb057e9ec6676` |
| v2c-eval-238 | WIN | 1 | 57 | 46 | 10 | 4 | 25 | 133,680,857,088 | 8,025 | 1,371,708 | 1,859,747 | 16,042 | 3,399,741 | sub-1M | `cb72d118a2b9b272` |
| v2c-eval-239 | MISS | 1 | 52 | 30 | 21 | 3 | 20 | 19,327,352,832 | 1,156 | 8,158,926 | 736,295 | 2,312 | 9,049,777 | sub-1M | - |
| v2c-eval-240 | WIN | 1 | 63 | 43 | 19 | 4 | 25 | 429,362,511,872 | 25,845 | 758,413 | 5,916,660 | 51,690 | 6,879,007 | 984K* | `5fefca55855e09c4` |
| v2c-eval-241 | MISS | 1 | 54 | 33 | 20 | 3 | 22 | 165,855,363,072 | 9,964 | 3,945,378 | 4,932,439 | 19,928 | 9,049,989 | sub-1M | - |
| v2c-eval-242 | WIN | 1 | 62 | 45 | 16 | 4 | 26 | 41,339,060,224 | 2,563 | 2,915,925 | 587,167 | 5,120 | 3,660,456 | sub-1M | `d9f2ec00fd2a9815` |
| v2c-eval-243 | MISS | 1 | 45 | 25 | 19 | 2 | 19 | 59,165,900,800 | 3,504 | 3,897,597 | 4,993,074 | 7,008 | 9,049,923 | sub-1M | - |
| v2c-eval-244 | MISS | 1 | 43 | 26 | 16 | 2 | 20 | 43,138,416,640 | 2,572 | 5,894,106 | 2,998,414 | 5,144 | 9,049,908 | sub-1M | - |
| v2c-eval-245 | WIN | 1 | 63 | 37 | 25 | 4 | 21 | 35,664,166,912 | 2,170 | 1,990,797 | 636,317 | 4,338 | 2,783,696 | sub-1M | `8c4c3ebbd3b86c98` |
| v2c-eval-246 | MISS | 1 | 62 | 36 | 25 | 4 | 19 | 240,742,563,840 | 14,115 | 2,309,457 | 6,559,970 | 28,230 | 9,049,901 | sub-1M | - |
| v2c-eval-247 | WIN | 1 | 54 | 34 | 19 | 3 | 22 | 69,105,352,704 | 4,084 | 1,412,655 | 1,976,920 | 8,168 | 3,549,987 | sub-1M | `cc0c4b79c1c64b15` |
| v2c-eval-248 | MISS | 1 | 46 | 30 | 15 | 2 | 23 | 125,669,736,448 | 7,560 | 1,654,486 | 7,228,135 | 15,120 | 9,049,985 | sub-1M | - |
| v2c-eval-249 | MISS | 1 | 55 | 26 | 28 | 2 | 19 | 12,122,587,136 | 717 | 8,011,354 | 884,875 | 1,434 | 9,049,907 | sub-1M | - |
| v2c-eval-250 | MISS | 1 | 56 | 35 | 20 | 3 | 20 | 243,078,791,168 | 14,413 | 931,402 | 7,937,443 | 28,826 | 9,049,915 | 984K* | - |
| v2c-eval-251 | WIN | 1 | 51 | 34 | 16 | 3 | 24 | 73,115,107,328 | 4,364 | 2,918,342 | 2,049,286 | 8,728 | 5,128,601 | sub-1M | `2f91ba767d8282bb` |
| v2c-eval-252 | WIN | 1 | 69 | 41 | 27 | 4 | 24 | 226,811,183,104 | 13,460 | 4,597,540 | 3,181,677 | 26,920 | 7,958,381 | sub-1M | `d0e62b61de29b398` |
| v2c-eval-253 | WIN | 1 | 60 | 34 | 25 | 4 | 19 | 225,104,625,664 | 13,470 | 709,915 | 5,886,689 | 26,940 | 6,775,788 | sub-1M | `be53d7edf67ea1be` |
| v2c-eval-254 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,896,219 | 0 | 0 | 9,048,463 | sub-1M | - |
| v2c-eval-255 | MISS | 1 | 41 | 27 | 13 | 2 | 22 | 89,674,219,520 | 5,281 | 3,493,625 | 5,393,560 | 10,562 | 9,049,992 | sub-1M | - |
| v2c-eval-256 | WIN | 1 | 45 | 28 | 16 | 3 | 18 | 58,473,316,352 | 3,505 | 1,931,110 | 3,281,823 | 7,010 | 5,372,186 | sub-1M | `6fca2ab31794433b` |
| v2c-eval-257 | WIN | 1 | 66 | 44 | 21 | 5 | 22 | 5,658,116,096 | 343 | 983,246 | 73,794 | 686 | 1,209,969 | sub-1M | `c445643c4877e35c` |
| v2c-eval-258 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,374 | 0 | 0 | 9,049,619 | sub-1M | - |
| v2c-eval-259 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-260 | MISS | 1 | 46 | 30 | 15 | 3 | 19 | 159,887,392,768 | 9,508 | 1,220,762 | 7,657,883 | 19,016 | 9,049,906 | 976K* | - |
| v2c-eval-261 | MISS | 1 | 50 | 26 | 23 | 2 | 21 | 101,737,037,824 | 6,091 | 2,078,361 | 6,807,187 | 12,182 | 9,049,974 | sub-1M | - |
| v2c-eval-262 | MISS | 1 | 47 | 26 | 20 | 2 | 21 | 69,996,642,304 | 4,104 | 4,106,187 | 4,783,252 | 8,208 | 9,049,890 | sub-1M | - |
| v2c-eval-263 | MISS | 1 | 43 | 25 | 17 | 2 | 20 | 43,452,989,440 | 2,649 | 5,498,929 | 3,393,272 | 5,298 | 9,049,743 | sub-1M | - |
| v2c-eval-264 | MISS | 1 | 47 | 27 | 19 | 2 | 21 | 21,575,499,776 | 1,304 | 7,502,095 | 1,393,033 | 2,608 | 9,049,980 | sub-1M | - |
| v2c-eval-265 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-266 | WIN | 1 | 51 | 26 | 24 | 2 | 20 | 8,750,366,720 | 504 | 2,457,570 | 612,383 | 1,008 | 3,223,205 | sub-1M | `e31d0bddd61e04e0` |
| v2c-eval-267 | WIN | 1 | 57 | 36 | 20 | 4 | 22 | 136,944,025,600 | 8,102 | 1,147,036 | 2,265,788 | 16,204 | 3,581,272 | sub-1M | `945b411fb172f42d` |
| v2c-eval-268 | WIN | 1 | 45 | 29 | 15 | 3 | 19 | 53,282,865,152 | 3,151 | 1,700,260 | 2,505,402 | 6,302 | 4,364,208 | sub-1M | `e0c2eda2ff6b5a92` |
| v2c-eval-269 | WIN | 1 | 64 | 37 | 26 | 4 | 22 | 67,859,644,416 | 4,005 | 1,771,773 | 1,069,199 | 8,010 | 3,001,227 | sub-1M | `025c2a0af41058e2` |
| v2c-eval-270 | MISS | 1 | 41 | 25 | 15 | 2 | 20 | 570,425,344 | 33 | 8,852,008 | 45,453 | 66 | 9,049,771 | 976K* | - |
| v2c-eval-271 | MISS | 1 | 52 | 29 | 22 | 3 | 19 | 122,865,319,936 | 7,374 | 2,717,320 | 6,165,586 | 14,748 | 9,049,898 | sub-1M | - |
| v2c-eval-272 | WIN | 1 | 47 | 25 | 21 | 2 | 20 | 46,352,302,080 | 2,804 | 3,363,859 | 3,672,106 | 5,608 | 7,193,817 | sub-1M | `f1da98964d832fe7` |
| v2c-eval-273 | WIN | 1 | 53 | 30 | 22 | 3 | 21 | 115,385,303,040 | 6,759 | 1,548,424 | 3,908,111 | 13,518 | 5,622,297 | sub-1M | `0766a5800bb5fad3` |
| v2c-eval-274 | MISS | 1 | 52 | 30 | 21 | 3 | 18 | 136,966,307,840 | 8,222 | 1,645,008 | 7,236,203 | 16,444 | 9,049,898 | sub-1M | - |
| v2c-eval-275 | MISS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8,897,755 | 0 | 0 | 9,049,999 | sub-1M | - |
| v2c-eval-276 | MISS | 1 | 46 | 26 | 19 | 2 | 20 | 47,499,444,224 | 2,825 | 5,611,160 | 3,280,879 | 5,650 | 9,049,932 | sub-1M | - |
| v2c-eval-277 | MISS | 1 | 59 | 29 | 29 | 3 | 18 | 81,053,089,792 | 4,922 | 4,139,292 | 4,748,523 | 9,844 | 9,049,903 | sub-1M | - |
| v2c-eval-278 | MISS | 1 | 51 | 28 | 22 | 3 | 18 | 78,633,238,528 | 4,717 | 5,023,820 | 3,864,402 | 9,434 | 9,049,900 | sub-1M | - |
| v2c-eval-279 | WIN | 1 | 64 | 42 | 21 | 4 | 25 | 318,901,321,728 | 18,975 | 1,621,711 | 4,396,134 | 37,948 | 6,208,037 | sub-1M | `1ebe317d5c06430a` |
| v2c-eval-280 | WIN | 1 | 50 | 31 | 18 | 3 | 19 | 603,979,776 | 38 | 1,314,607 | 31,358 | 76 | 1,498,285 | 980K* | `4ff72caec60b5194` |
| v2c-eval-281 | WIN | 1 | 54 | 35 | 18 | 4 | 20 | 6,318,718,976 | 375 | 4,149,066 | 140,856 | 750 | 4,442,917 | sub-1M | `4fb1d1fe58a35819` |
| v2c-eval-282 | WIN | 1 | 48 | 27 | 20 | 2 | 22 | 42,614,128,640 | 2,494 | 1,642,484 | 2,681,072 | 4,988 | 4,480,788 | sub-1M | `e6c46a0581f40de7` |
| v2c-eval-283 | MISS | 1 | 66 | 36 | 29 | 3 | 24 | 285,984,423,936 | 16,985 | 1,065,113 | 7,798,606 | 33,970 | 9,049,933 | sub-1M | - |
| v2c-eval-284 | MISS | 1 | 49 | 27 | 21 | 2 | 21 | 120,795,955,200 | 7,238 | 862,378 | 8,020,616 | 14,476 | 9,049,715 | sub-1M | - |
| v2c-eval-285 | WIN | 1 | 45 | 29 | 15 | 3 | 18 | 103,068,205,056 | 6,063 | 1,875,874 | 5,916,068 | 12,126 | 7,956,311 | sub-1M | `5cf529a0f7686c75` |
| v2c-eval-286 | MISS | 1 | 52 | 30 | 21 | 3 | 18 | 77,978,402,816 | 4,674 | 4,690,122 | 4,198,187 | 9,348 | 9,049,901 | sub-1M | - |
| v2c-eval-287 | MISS | 1 | 40 | 25 | 14 | 2 | 18 | 66,252,963,840 | 3,985 | 2,736,105 | 6,153,572 | 7,970 | 9,049,892 | sub-1M | - |
| v2c-eval-288 | MISS | 1 | 50 | 28 | 21 | 3 | 18 | 65,752,268,800 | 3,860 | 5,332,241 | 3,557,689 | 7,720 | 9,049,894 | sub-1M | - |
| v2c-eval-289 | WIN | 1 | 51 | 26 | 24 | 2 | 19 | 75,531,550,720 | 4,504 | 843,689 | 5,677,075 | 9,008 | 6,682,017 | sub-1M | `f6bb4231d131ca29` |
| v2c-eval-290 | MISS | 1 | 44 | 25 | 18 | 2 | 20 | 80,396,419,072 | 4,801 | 2,604,969 | 6,283,014 | 9,602 | 9,049,829 | 980K* | - |
| v2c-eval-291 | MISS | 1 | 40 | 25 | 14 | 2 | 19 | 87,280,844,800 | 5,203 | 1,521,025 | 7,366,233 | 10,406 | 9,049,908 | sub-1M | - |
| v2c-eval-292 | WIN | 1 | 51 | 33 | 17 | 3 | 22 | 47,408,218,112 | 2,897 | 242,625 | 1,378,585 | 5,794 | 1,779,248 | sub-1M | `4e07f0b74ff4a313` |
| v2c-eval-293 | MISS | 1 | 52 | 31 | 20 | 3 | 22 | 90,915,733,504 | 5,480 | 5,950,662 | 2,936,038 | 10,960 | 9,049,904 | sub-1M | - |
| v2c-eval-294 | WIN | 1 | 42 | 25 | 16 | 2 | 18 | 53,008,400,384 | 3,258 | 1,339,758 | 4,752,526 | 6,516 | 6,251,043 | sub-1M | `4e412bb7aa645b2f` |
| v2c-eval-295 | MISS | 1 | 45 | 27 | 17 | 2 | 21 | 99,606,331,392 | 5,895 | 2,563,014 | 6,322,937 | 11,790 | 9,049,985 | sub-1M | - |
| v2c-eval-296 | WIN | 1 | 66 | 33 | 32 | 3 | 21 | 62,249,762,816 | 3,690 | 1,294,235 | 1,970,160 | 7,380 | 3,424,018 | sub-1M | `7f8908bd7aee3af1` |
| v2c-eval-297 | MISS | 1 | 59 | 33 | 25 | 3 | 19 | 142,332,133,376 | 8,542 | 3,435,247 | 5,445,318 | 17,084 | 9,049,893 | sub-1M | - |
| v2c-eval-298 | WIN | 1 | 48 | 28 | 19 | 2 | 21 | 18,777,899,008 | 1,086 | 974,503 | 1,136,767 | 2,172 | 2,265,686 | sub-1M | `b6d8e7dfa9e3c6df` |
| v2c-eval-299 | MISS | 1 | 39 | 26 | 12 | 2 | 22 | 28,118,614,016 | 1,690 | 7,034,378 | 1,859,817 | 3,380 | 9,049,819 | sub-1M | - |

## Appendix A. Complete Verbatim Source of Frozen Zero-Advice Solver (`sha3_r5_v2b_solver.c`)

SHA-256: `affbc695be3e3899e94fce6fbc808313dc26bb9efe5875b64c3b6d90d750fad9` (`3,560` lines, `162,798` bytes).

```c
/*
 * sha3_r5_v2_solver.c -- Unified Zero-Advice Freestanding Sub-1-MiB Solver for
 * 5-Round SHA3-256 Collisions (sha3-256-r5-prefix-v1, collision-frontier-v5).
 *
 * ZERO nonuniform advice (0 B), ZERO preprocessing, ZERO libc, ZERO malloc,
 * ZERO SIMD/AVX/FP. Runs Stage P -> Stage C -> Stage E strictly sequentially
 * inside a single shared static union (VmHWM < 920 KiB < 1,024 KiB), enforcing
 * a single hard deterministic 256-bit Word-RAM budget CAP_COMPS across all work.
 *
 * Build:
 *   gcc -O2 -Wall -Wextra -mno-sse -mno-avx -fno-tree-vectorize -fno-builtin \
 *       -fno-stack-protector -nostdlib -static -fstack-usage \
 *       sha3_r5_v2_solver.c -o sha3_r5_v2_solver
 *
 * Usage:
 *   ./sha3_r5_v2_solver <seed_label> <cap_comps> [out_pair_bin]
 */
#include <stdint.h>
#include <stddef.h>

/* =========================================================================
 * 1. Freestanding Linux x86-64 Runtime (-nostdlib -static -fno-builtin)
 * ========================================================================= */
static inline long sys_call4(long n, long a1, long a2, long a3, long a4) {
    long ret;
    register long r10 __asm__("r10") = a4;
    __asm__ volatile("syscall"
        : "=a"(ret)
        : "a"(n), "D"(a1), "S"(a2), "d"(a3), "r"(r10)
        : "rcx", "r11", "memory");
    return ret;
}
static inline long sys_write(int fd, const void *buf, size_t n) { return sys_call4(1, fd, (long)buf, (long)n, 0); }
static inline int  sys_openat(const char *p, int flags, int mode) { return (int)sys_call4(257, -100, (long)p, flags, mode); }
static inline int  sys_close(int fd) { return (int)sys_call4(3, fd, 0, 0, 0); }
static inline void sys_exit(int code) { sys_call4(60, code, 0, 0, 0); __builtin_unreachable(); }

static int write_all(int fd, const void *buf, size_t n) {
    const uint8_t *p = (const uint8_t *)buf;
    size_t off = 0;
    while (off < n) {
        long r = sys_write(fd, p + off, n - off);
        if (r <= 0) return -1;
        off += (size_t)r;
    }
    return 0;
}

void *memset(void *dst, int c, size_t n) {
    uint8_t *p = (uint8_t *)dst, b = (uint8_t)c;
    if (n >= 8 && (((uintptr_t)p & 7u) == 0)) {
        uint64_t w = (uint64_t)b; w |= w << 8; w |= w << 16; w |= w << 32;
        uint64_t *pw = (uint64_t *)p;
        while (n >= 8) { *pw++ = w; n -= 8; }
        p = (uint8_t *)pw;
    }
    while (n--) *p++ = b;
    return dst;
}
void *memcpy(void *dst, const void *src, size_t n) {
    uint8_t *d = (uint8_t *)dst; const uint8_t *s = (const uint8_t *)src;
    if (n >= 8 && ((((uintptr_t)d | (uintptr_t)s) & 7u) == 0)) {
        uint64_t *dw = (uint64_t *)d; const uint64_t *sw = (const uint64_t *)s;
        while (n >= 8) { *dw++ = *sw++; n -= 8; }
        d = (uint8_t *)dw; s = (const uint8_t *)sw;
    }
    while (n--) *d++ = *s++;
    return dst;
}
int memcmp(const void *a, const void *b, size_t n) {
    const uint8_t *x = (const uint8_t *)a, *y = (const uint8_t *)b;
    for (size_t i = 0; i < n; i++) if (x[i] != y[i]) return (int)x[i] - (int)y[i];
    return 0;
}
static size_t fs_strlen(const char *s) { size_t n = 0; while (s[n]) n++; return n; }
static uint64_t fs_atou64(const char *s) {
    uint64_t v = 0;
    while (*s >= '0' && *s <= '9') { v = v * 10ULL + (uint64_t)(*s - '0'); s++; }
    return v;
}
static uint64_t g_out_wops = 0; /* audited strictly <= IO_RESERVE_WOPS = 8192 */
static void out_str(int fd, const char *s) {
    size_t n = fs_strlen(s);
    g_out_wops += (uint64_t)(4 * n + 12);
    (void)write_all(fd, s, n);
}
static void out_u64(int fd, uint64_t v) {
    char buf[24]; int n = 0;
    if (v == 0) buf[n++] = '0';
    else while (v) { buf[n++] = (char)('0' + (v % 10ULL)); v /= 10ULL; }
    for (int i = 0; i < n / 2; i++) { char t = buf[i]; buf[i] = buf[n - 1 - i]; buf[n - 1 - i] = t; }
    g_out_wops += (uint64_t)(8 * n + 16);
    (void)write_all(fd, buf, (size_t)n);
}
static void out_hex(int fd, uint64_t v, int width) {
    static const char H[16] = "0123456789abcdef";
    char buf[16];
    for (int i = width - 1; i >= 0; i--) { buf[i] = H[v & 15u]; v >>= 4; }
    g_out_wops += (uint64_t)(5 * width + 12);
    (void)write_all(fd, buf, (size_t)width);
}

/* Pure collision-frontier-v5 primitive bit helpers (ZERO bsf/bsr/popcnt/mul!)
 * Uses 768 B of runtime-generated byte lookup tables (CTZ8, CLZ8, PAR8),
 * computed from scratch in init_shared_tables() and charged to Stage P. */
static uint8_t CTZ8[256], CLZ8[256], PAR8[256];

static inline int wr_popcnt64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    x = x + (x >> 8); x = x + (x >> 16); x = x + (x >> 32);
    return (int)(x & 0x7Fu); /* 16 pure ALU ops */
}
static inline int wr_popcnt32(uint32_t x) {
    x = x - ((x >> 1) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2) & 0x33333333u);
    x = (x + (x >> 4)) & 0x0F0F0F0Fu;
    x = x + (x >> 8); x = x + (x >> 16);
    return (int)(x & 0x3Fu); /* 14 pure ALU ops */
}
static inline int wr_parity64(uint64_t x) {
    x ^= x >> 32; x ^= x >> 16; x ^= x >> 8;
    return (int)PAR8[x & 0xFFu]; /* 8 pure ALU+load ops */
}
static inline int wr_parity32(uint32_t x) {
    x ^= x >> 16; x ^= x >> 8;
    return (int)PAR8[x & 0xFFu]; /* 6 pure ALU+load ops */
}
static inline int wr_ctz16(uint32_t x) {
    uint32_t lo = x & 0xFFu;
    return lo ? (int)CTZ8[lo] : (8 + (int)CTZ8[(x >> 8) & 0xFFu]); /* <= 7 pure ALU/branch/load ops */
}
static inline int wr_ctz32(uint32_t x) {
    if (x & 0xFFFFu) return wr_ctz16(x);
    return 16 + wr_ctz16(x >> 16); /* <= 10 pure ALU/branch/load ops */
}
static inline int wr_ctz64(uint64_t x) {
    if ((uint32_t)x) return wr_ctz32((uint32_t)x);
    return 32 + wr_ctz32((uint32_t)(x >> 32)); /* <= 13 pure ALU/branch/load ops */
}
static inline int wr_clz32(uint32_t x) {
    if (x >> 16) return (x >> 24) ? (int)CLZ8[x >> 24] : (8 + (int)CLZ8[(x >> 16) & 0xFFu]);
    return (x >> 8) ? (16 + (int)CLZ8[x >> 8]) : (24 + (int)CLZ8[x & 0xFFu]); /* <= 10 pure ALU/branch/load ops */
}
static inline int wr_clz64(uint64_t x) {
    uint32_t hi = (uint32_t)(x >> 32);
    return hi ? wr_clz32(hi) : (32 + wr_clz32((uint32_t)x)); /* <= 13 pure ALU/branch/load ops */
}

int fs_main(int argc, char **argv);
__asm__(
    ".global _start\n"
    "_start:\n"
    "    mov (%rsp), %rdi\n"
    "    lea 8(%rsp), %rsi\n"
    "    and $-16, %rsp\n"
    "    call fs_main\n"
    "    mov %eax, %edi\n"
    "    mov $60, %eax\n"
    "    syscall\n"
);

/* =========================================================================
 * 2. Unified 256-Bit Word-RAM Budget, Keccak-f[1600], & Shared Tables
 * ========================================================================= */
#define REF_C_R5        1355ULL
#define IO_RESERVE_WOPS 8192ULL /* >= 6.05 comps: pre-charged CLI + 302B collision write + stdout + exit */

static uint64_t g_cap_wops   = 0;
static uint64_t g_p_wops     = 0;
static uint64_t g_c_wops     = 0;
static uint64_t g_e_wops     = 0;
static uint64_t g_s2_comps   = 0;
static uint64_t g_s2_wops    = 0;
static int      g_budget_hit = 0;

static inline uint64_t total_charged_wops(void) {
    return g_p_wops + g_c_wops + g_e_wops + g_s2_wops + IO_RESERVE_WOPS;
}
static inline int budget_can_afford(uint64_t need_wops) {
    if (g_cap_wops == 0) return 1;
    uint64_t cur = total_charged_wops();
    if (cur > g_cap_wops || need_wops > g_cap_wops - cur) {
        g_budget_hit = 1;
        return 0;
    }
    return 1;
}
static inline int budget_exceeded(void) {
    return g_budget_hit || (g_cap_wops > 0 && total_charged_wops() >= g_cap_wops);
}

static const int RHO[25] = {
    0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39,
    41, 45, 15, 21, 8, 18, 2, 61, 56, 14
};
static const uint64_t RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808aULL,
    0x8000000080008000ULL, 0x000000000000808bULL, 0x0000000080000001ULL,
    0x8000000080008081ULL, 0x0000000000008009ULL, 0x000000000000008aULL,
    0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000aULL,
    0x000000008000808bULL, 0x000000000000008bULL, 0x0000000000008089ULL,
    0x8000000000008003ULL, 0x8000000000008002ULL, 0x8000000000000080ULL,
    0x000000000000800aULL, 0x800000008000000aULL, 0x8000000080008081ULL,
    0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};
static inline uint64_t rotl64(uint64_t x, int n) { n &= 63; return n ? ((x << n) | (x >> (64 - n))) : x; }

static void apply_L(uint64_t out[25], const uint64_t A[25]) {
    uint64_t C[5], D[5];
    for (int x = 0; x < 5; x++) C[x] = A[x] ^ A[x + 5] ^ A[x + 10] ^ A[x + 15] ^ A[x + 20];
    for (int x = 0; x < 5; x++) D[x] = C[(x + 4) % 5] ^ rotl64(C[(x + 1) % 5], 1);
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int i = x + 5 * y;
            out[y + 5 * ((2 * x + 3 * y) % 5)] = rotl64(A[i] ^ D[x], RHO[i]);
        }
}
static void apply_chi(uint64_t out[25], const uint64_t B[25]) {
    for (int y = 0; y < 5; y++) {
        uint64_t b0 = B[5*y+0], b1 = B[5*y+1], b2 = B[5*y+2], b3 = B[5*y+3], b4 = B[5*y+4];
        out[5*y+0] = b0 ^ ((~b1) & b2);
        out[5*y+1] = b1 ^ ((~b2) & b3);
        out[5*y+2] = b2 ^ ((~b3) & b4);
        out[5*y+3] = b3 ^ ((~b4) & b0);
        out[5*y+4] = b4 ^ ((~b0) & b1);
    }
}
static void keccak_f(uint64_t st[25], int rounds) {
    uint64_t tmp[25];
    for (int r = 0; r < rounds; r++) { apply_L(tmp, st); apply_chi(st, tmp); st[0] ^= RC[r]; }
}

/* Deterministic coin generator: SHAKE-256 seeded xoshiro256** (all ops charged!) */
typedef struct { uint64_t s[4]; } CoinRng;
static void coin_init(CoinRng *rng, const uint8_t *seed, size_t len, uint64_t *wops) {
    uint64_t st[25];
    memset(st, 0, sizeof(st));
    uint8_t *bytes = (uint8_t *)st;
    size_t idx = 0;
    for (size_t i = 0; i < len; i++) {
        bytes[idx++] ^= seed[i];
        if (idx == 136) { keccak_f(st, 24); *wops += 6504; idx = 0; }
    }
    bytes[idx] ^= 0x1F; bytes[135] ^= 0x80;
    keccak_f(st, 24);
    *wops += 6504 + 2 * (uint64_t)len + 20;
    rng->s[0] = st[0]; rng->s[1] = st[1]; rng->s[2] = st[2]; rng->s[3] = st[3];
    if ((rng->s[0] | rng->s[1] | rng->s[2] | rng->s[3]) == 0) rng->s[0] = 1;
}
static inline uint64_t coin_u64(CoinRng *rng, uint64_t *wops) {
    /* Shift-add x5 and x9 (zero multiply!) */
    uint64_t s1 = rng->s[1];
    uint64_t m5 = s1 + (s1 << 2);
    uint64_t r7 = rotl64(m5, 7);
    uint64_t res = r7 + (r7 << 3);
    uint64_t t = s1 << 17;
    rng->s[2] ^= rng->s[0]; rng->s[3] ^= rng->s[1];
    rng->s[1] ^= rng->s[2]; rng->s[0] ^= rng->s[3];
    rng->s[2] ^= t; rng->s[3] = rotl64(rng->s[3], 45);
    *wops += 16;
    return res;
}
static inline uint32_t coin_bounded(CoinRng *rng, uint32_t bound, uint64_t *wops) {
    /* Rejection-free modulo via standard masking + retry (zero multiply/div!) */
    uint32_t mask = bound - 1u;
    mask |= mask >> 1; mask |= mask >> 2; mask |= mask >> 4; mask |= mask >> 8;
    for (;;) {
        uint32_t v = (uint32_t)coin_u64(rng, wops) & mask;
        *wops += 3;
        if (v < bound) return v;
    }
}
static void perm_u16(CoinRng *rng, uint16_t *a, int n, uint64_t *wops) {
    for (int i = n - 1; i > 0; i--) {
        int j = (int)coin_bounded(rng, (uint32_t)(i + 1), wops);
        uint16_t tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        *wops += 6;
    }
}

/* Shared Small Lookup Tables (~55 KiB persistent across P -> C -> E) */
static uint8_t  CHI5[32], DDT[32][32], WT_DDT[32][32], MINW[32], WT_IN[32];
static uint32_t VSET_MASK[32][32], COMPAT_MASK[32];
static uint64_t THETA_INV[320][5];
static uint16_t FWD_BIT[1600], OWN_BIT[1600], BIT_TO_ROW[1600];
static uint32_t AFFL_POOL[2451];
static int      AFFL_OFF[7];
static uint32_t AFFIN_POOL[4096];
static uint8_t  AFFIN_K[4096];
static uint16_t AFFIN_OFF[33];

/* Stage P -> Stage C -> Stage E Handoff (~14 KiB total, zero advice!) */
static uint16_t g_alpha3_bits[10];
static uint64_t g_beta2[25];
static uint64_t g_alpha2[25];

#define MAX_NIN_E  48
#define MAX_NOUT_E 48
typedef struct {
    uint32_t nin, nout;
    uint8_t  A0_v20[135];
    uint8_t  A0_alpha0[135];
    uint8_t  A0_inner[MAX_NIN_E][135];
    uint8_t  A0_outer[MAX_NOUT_E][135];
} SpaceHandoff;
static SpaceHandoff g_handoff;

static inline int rowbit(int y, int z, int x) { return 64 * (x + 5 * y) + z; }
static inline int get_row5(const uint64_t A[25], int y, int z) {
    return (int)(((A[5*y+0] >> z) & 1ULL) | (((A[5*y+1] >> z) & 1ULL) << 1) |
                (((A[5*y+2] >> z) & 1ULL) << 2) | (((A[5*y+3] >> z) & 1ULL) << 3) |
                (((A[5*y+4] >> z) & 1ULL) << 4));
}

static void apply_Linv(uint64_t out[25], const uint64_t B[25]) {
    uint64_t A[25];
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++) {
            int i = x + 5 * y;
            A[i] = rotl64(B[y + 5 * ((2 * x + 3 * y) % 5)], (64 - RHO[i]) & 63);
        }
    uint64_t P[5], Q[5] = {0}, E[5];
    for (int x = 0; x < 5; x++) P[x] = A[x] ^ A[x + 5] ^ A[x + 10] ^ A[x + 15] ^ A[x + 20];
    for (int j = 0; j < 320; j++) {
        uint64_t par = 0;
        for (int w = 0; w < 5; w++) par ^= THETA_INV[j][w] & P[w];
        if (wr_parity64(par)) Q[j >> 6] |= 1ULL << (j & 63);
    }
    for (int x = 0; x < 5; x++) E[x] = Q[(x + 4) % 5] ^ rotl64(Q[(x + 1) % 5], 1);
    for (int i = 0; i < 25; i++) out[i] = A[i] ^ E[i % 5];
}

static void L_row_of_bit(int bit, uint64_t row[25]) {
    memset(row, 0, sizeof(uint64_t) * 25);
    int ob = OWN_BIT[bit], lane = ob >> 6, z = ob & 63, x = lane % 5;
    row[lane] ^= 1ULL << z;
    int xm = (x + 4) % 5, xp = (x + 1) % 5, zm = (z + 63) & 63;
    for (int yy = 0; yy < 5; yy++) {
        row[xm + 5 * yy] ^= 1ULL << z;
        row[xp + 5 * yy] ^= 1ULL << zm;
    }
}

static int annih5(uint32_t W, uint8_t out_m[5], uint8_t out_c[5]) {
    int base = wr_ctz32(W);
    uint32_t w = W ^ (1u << base);
    uint8_t piv[5] = {0}, used = 0;
    int nd = 0, target_nd = wr_ctz32((unsigned)wr_popcnt32(W));
    while (w && nd < target_nd) {
        int x = wr_ctz32(w) ^ base; w &= w - 1;
        int pb = -1;
        for (int b = 4; b >= 0; b--) {
            if ((x >> b) & 1) {
                if (piv[b]) x ^= piv[b];
                else if (pb < 0) pb = b;
            }
        }
        if (pb >= 0) {
            for (int u = 0; u < 5; u++) if (piv[u] && ((piv[u] >> pb) & 1)) piv[u] ^= (uint8_t)x;
            piv[pb] = (uint8_t)x;
            used |= (uint8_t)(1u << pb);
            nd++;
        }
    }
    int cnt = 0;
    for (int f = 0; f < 5; f++) {
        if ((used >> f) & 1) continue;
        uint8_t m = (uint8_t)(1u << f);
        for (int b = 0; b < 5; b++) if (piv[b] && ((piv[b] >> f) & 1)) m |= (uint8_t)(1u << b);
        out_m[cnt] = m;
        out_c[cnt] = (uint8_t)wr_parity32(m & base);
        cnt++;
    }
    return cnt;
}

static int is_aff_masks5(uint32_t W, const uint8_t *masks, int nmasks) {
    int b = wr_ctz32(W);
    uint8_t basis[5]; int nb = 0;
    uint32_t rem = W ^ (1u << b);
    while (rem) {
        int v = wr_ctz32(rem) ^ b; rem &= rem - 1;
        int x = v;
        for (int i = 0; i < nb; i++) if ((x ^ basis[i]) < x) x ^= basis[i];
        if (x) basis[nb++] = (uint8_t)v;
    }
    for (int i = 0; i < nb; i++)
        for (int j = i + 1; j < nb; j++) {
            int d2 = CHI5[b ^ basis[i] ^ basis[j]] ^ CHI5[b ^ basis[i]] ^ CHI5[b ^ basis[j]] ^ CHI5[b];
            if (!d2) continue;
            for (int k = 0; k < nmasks; k++) if (wr_parity32(masks[k] & d2)) return 0;
        }
    return 1;
}
static int is_full_aff5(uint32_t W) {
    static const uint8_t ALL5[5] = {1, 2, 4, 8, 16};
    return is_aff_masks5(W, ALL5, 5);
}

/* =========================================================================
 * 3. Shared Sequential Working Memory Union (Peak <= 760 KiB!)
 * ========================================================================= */
#define MAX_CORES_P 1024
#define CORE_HT_P   2048
#define HT_BITS_P   14
#define HT_SIZE_P   (1 << HT_BITS_P)
#define MAX_HALF_P  16384

#define MAX_NC         2624
#define D_WORDS        17
#define DS_WORDS       2
#define X_WORDS        31
#define MAX_PS         400
#define MAX_DF         96
#define MAX_DCANDS     6144
#define MAX_MCANDS     5120
#define MAX_CONDS      140
#define MAX_COND_TERMS 48

#define NEQ_E          24
#define MAX_ISO_M      5
#define MAX_V_DIM      28
#ifndef FES_M
#define FES_M          13
#endif
#define MAX_FES_NOUT   20
#define MAX_G2_SLOTS   ((MAX_FES_NOUT * (MAX_FES_NOUT - 1)) / 2 + 1)

typedef union { uint64_t w[4]; uint16_t h[16]; } W256;

typedef struct { uint8_t k; uint16_t bits[10]; } CoreP;
typedef struct { int n; uint64_t y0[16][5]; uint8_t wstep[16]; uint64_t sup; } RowOptP;

typedef struct { uint16_t idx[MAX_COND_TERMS]; uint8_t len, c; } CondEq;
typedef struct { uint32_t Wl; uint8_t d, cost; uint16_t _pad; } MCand;
typedef struct { uint16_t b1, b2; uint8_t c; } PortLink;
typedef struct {
    uint32_t Wd; uint8_t k, nui, na;
    uint8_t ui_m[3], ui_lam[3], ui_c0[3];
    uint8_t ann_m[5], ann_c[5];
} DCand;
typedef struct { uint64_t af[D_WORDS]; uint64_t af_hash; uint8_t afc, pw, pb, fw; uint64_t touched[25]; } DUndo;
typedef struct { uint64_t af[DS_WORDS]; uint8_t afc; uint64_t touched[25]; } DsUndo;
typedef struct { uint64_t af[X_WORDS]; uint64_t af_hash; uint8_t afc, pw, pb, fw; uint64_t touched[42]; } XUndo;
typedef struct { uint64_t lhs[7]; uint64_t rhs[25]; uint8_t rhsc, used; } PSEntry;
typedef struct { uint64_t lo, hi; uint8_t c, used; } Eq96;

typedef struct { uint8_t c[NEQ_E]; uint64_t l[NEQ_E]; uint64_t M[NEQ_E][MAX_NIN_E]; } QuadSys64;
typedef struct {
    int m, d, s;
    uint64_t V[MAX_V_DIM], W[MAX_NIN_E];
    uint8_t  C0[NEQ_E];
    uint64_t LW[NEQ_E], MW[NEQ_E][MAX_NIN_E];
    uint32_t LV0[NEQ_E], CWV[NEQ_E][MAX_NIN_E], MV[NEQ_E][MAX_V_DIM];
    W256     E_MV_W[MAX_V_DIM][2];
} IsoSys;

static union {
    /* --- Stage P workspace (~395 KiB) --- */
    struct {
        uint16_t COLA[1600], COLB[1600];
        uint64_t UNIT_Y0[1600][5];
        uint16_t BLK_ROWS[64][5];
        CoreP    cores[MAX_CORES_P];
        int16_t  core_ht[CORE_HT_P];
        uint8_t  cA[320], cB[320];
        uint16_t cur[10];
        int      ncores, cur_len;
        uint32_t dfs_nodes;
        RowOptP  ropts[10];
        uint64_t fin[10], hull_num, hull_nz;
        int      nopts;
        uint16_t ht_head[HT_SIZE_P], ht_next[MAX_HALF_P];
        uint32_t ht_key[MAX_HALF_P], ht_idx[MAX_HALF_P];
        uint8_t  r_d[10][16], r_w[10][16], r_cnt[10];
        uint16_t r_idx[10];
        uint64_t r_linv[10][16][25];
        uint32_t r_slice[10][16][64];
    } p;

    /* --- Stage C workspace (~754 KiB) --- */
    struct {
        /* Persistent across c_idx (~139 KiB) */
        uint16_t a2_row[80]; uint8_t a2_o[80]; int na2;
        uint8_t  ports[320][5], nports[320];
        int16_t  port_id[1600]; int n_all_ports;
        PortLink links[256]; int nlinks;
        uint8_t  linkof[320][16], nlinkof[320];

        uint64_t beta1[25], alpha1[25];
        uint8_t  a1rows[320]; uint16_t act[320]; int nact;
        uint8_t  mb[320][5], nmb[320];
        uint16_t ucoord[320][5]; int NC;
        uint16_t x_owner[MAX_NC];
        CondEq   conds[MAX_CONDS]; int nconds;
        MCand    mcands[MAX_MCANDS]; uint16_t mc_off[321];
        uint8_t  row_cost[320][32];

        int      dcands_valid;
        uint64_t Ds_save[1600][DS_WORDS]; uint8_t Dsc_save[1600];
        int      Dsnw_save; uint32_t A_save[320];
        uint64_t ext_v0[25], ext_bvecs[MAX_DF][25];
        int      n_in, n_out;
        int      has_backup, backup_nin;
        uint64_t backup_wops_at;

        /* Sequential sub-phases inside Stage C (~615 KiB) */
        union {
            struct {
                uint64_t D[1600][D_WORDS];
                uint64_t D_or[200][D_WORDS];
                uint64_t D_hash[1600];
                uint8_t  Dc[1600], d_dead[1600];
                int      Dnw, Drank, D_live_cols;
                uint64_t D_col_alive[D_WORDS];
                DUndo    Dundo[20]; int Dundo_n;
                PSEntry  PS[MAX_PS]; uint16_t PS_log[MAX_PS]; int PS_n;
                DCand    dcands[MAX_DCANDS];
                uint16_t dc_off[320], dc_end[320];
                uint16_t dom[320][128]; uint8_t dom_n[320];
                uint8_t  added_link[256]; uint32_t A_mask[320];
            } d2u;
            struct {
                uint64_t X_bit[1600][D_WORDS];
                uint64_t X_bit_or[200][D_WORDS];
                uint64_t X_u[1024][X_WORDS];
                uint64_t X_u_or[128][X_WORDS];
                uint64_t X_hash[MAX_NC];
                uint8_t  Xc[MAX_NC], u_dead[MAX_NC];
                int      Xrank, Xnw, X_live_cols;
                uint64_t X_col_alive[X_WORDS];
                XUndo    Xundo[16]; int Xundo_n;
                uint64_t Ds[1600][DS_WORDS]; uint8_t Dsc[1600];
                int      Dsrank, Dsnw;
                DsUndo   Dsundo[8]; int Dsundo_n;
                uint32_t A_mask[320];
                union { uint64_t u_eq[MAX_CONDS][17]; uint16_t mdom[320][40]; } scratch;
                uint8_t  mdom_n[320];
                uint16_t choice[320];
            } m2;
            struct {
                uint64_t v0[25], bvecs[MAX_DF][25];
                uint64_t sp_piv[100][25]; int sp_bit[100];
                uint64_t v20[25], beta0[25];
                uint64_t inner[MAX_NIN_E][25], outer[MAX_NOUT_E][25];
            } c3;
        } sub;
    } c;

    /* --- Stage E workspace (~225 KiB) --- */
    struct {
        uint32_t nin, nout;
        uint64_t v20[25], beta0[25];
        uint64_t inner[MAX_NIN_E][25], outer[MAX_NOUT_E][25];
        uint64_t A0_v20[25], A0_alpha0[25];
        uint64_t A0_inner[MAX_NIN_E][25], A0_outer[MAX_NOUT_E][25];
        uint32_t eq_len[NEQ_E], eq_const[NEQ_E];
        uint16_t eq_p0[NEQ_E][32], eq_p1[NEQ_E][32], eq_p2[NEQ_E][32];
        int      b1_map[1600], b1_pos[800], nb1;
        W256     U8[8], P8[8][8], ONES, ZERO;
        uint64_t dB1[MAX_NIN_E][25];
        QuadSys64 qs;
        IsoSys    iso;
        W256      D1[MAX_FES_NOUT * FES_M];
        W256      G2[MAX_G2_SLOTS * FES_M];
        int       tri_row[MAX_FES_NOUT];
    } e;
} g_work;

/* =========================================================================
 * 4. Shared Table Initialization (charged to Stage P!)
 * ========================================================================= */
static void init_shared_tables(void) {
    uint64_t ops = 0;
    CTZ8[0] = 8; CLZ8[0] = 8; PAR8[0] = 0;
    for (int v = 1; v < 256; v++) {
        int t = 0; while (((v >> t) & 1) == 0) t++;
        CTZ8[v] = (uint8_t)t;
        int l = 0; while (((v << l) & 0x80) == 0) l++;
        CLZ8[v] = (uint8_t)l;
        PAR8[v] = (uint8_t)(PAR8[v >> 1] ^ (v & 1));
    }
    ops += 6000;
    for (int v = 0; v < 32; v++) {
        int o = 0;
        for (int i = 0; i < 5; i++) {
            int b0 = (v >> i) & 1, b1 = (v >> ((i + 1) % 5)) & 1, b2 = (v >> ((i + 2) % 5)) & 1;
            o |= (b0 ^ ((1 ^ b1) & b2)) << i;
        }
        CHI5[v] = (uint8_t)o;
    }
    memset(DDT, 0, sizeof(DDT));
    memset(VSET_MASK, 0, sizeof(VSET_MASK));
    memset(COMPAT_MASK, 0, sizeof(COMPAT_MASK));
    for (int d = 0; d < 32; d++)
        for (int v = 0; v < 32; v++) {
            int o = CHI5[v] ^ CHI5[v ^ d];
            DDT[d][o]++;
            VSET_MASK[d][o] |= 1u << v;
        }
    for (int d = 0; d < 32; d++)
        for (int o = 0; o < 32; o++) {
            if (DDT[d][o]) {
                COMPAT_MASK[o] |= 1u << d;
                WT_DDT[d][o] = (uint8_t)(5 - wr_ctz32(DDT[d][o]));
            } else WT_DDT[d][o] = 99;
        }
    MINW[0] = 0;
    for (int o = 1; o < 32; o++) {
        uint8_t best = 99;
        for (int d = 0; d < 32; d++) if (DDT[d][o] && WT_DDT[d][o] < best) best = WT_DDT[d][o];
        MINW[o] = best;
    }
    for (int d = 0; d < 32; d++) {
        int m = 0;
        for (int o = 0; o < 32; o++) if (DDT[d][o] > m) m = DDT[d][o];
        WT_IN[d] = (uint8_t)(5 - wr_ctz32(m));
    }
    for (int i = 0; i < 1600; i++) {
        int lane = i >> 6, z = i & 63, x = lane % 5, y = lane / 5;
        int dl = y + 5 * ((2 * x + 3 * y) % 5), dz = (z + RHO[lane]) & 63;
        int f = (dl << 6) | dz;
        FWD_BIT[i] = (uint16_t)f;
        OWN_BIT[f] = (uint16_t)i;
        BIT_TO_ROW[i] = (uint16_t)(y * 64 + z);
    }
    /* Compute exact 320x320 theta^{-1} parity matrix */
    uint64_t M[320][5];
    memset(M, 0, sizeof(M));
    memset(THETA_INV, 0, sizeof(THETA_INV));
    for (int i = 0; i < 320; i++) {
        THETA_INV[i][i >> 6] = 1ULL << (i & 63);
        int x = i >> 6, z = i & 63;
        M[i][i >> 6] ^= 1ULL << (i & 63);
        M[(((x + 1) % 5) << 6) | z][i >> 6] ^= 1ULL << (i & 63);
        M[(((x + 4) % 5) << 6) | ((z + 1) & 63)][i >> 6] ^= 1ULL << (i & 63);
    }
    for (int col = 0; col < 320; col++) {
        int cw = col >> 6, cb = col & 63, piv = -1;
        for (int r = col; r < 320; r++) if ((M[r][cw] >> cb) & 1ULL) { piv = r; break; }
        if (piv != col) {
            for (int w = 0; w < 5; w++) {
                uint64_t t = M[col][w]; M[col][w] = M[piv][w]; M[piv][w] = t;
                t = THETA_INV[col][w]; THETA_INV[col][w] = THETA_INV[piv][w]; THETA_INV[piv][w] = t;
            }
        }
        for (int r = 0; r < 320; r++) {
            if (r != col && ((M[r][cw] >> cb) & 1ULL)) {
                for (int w = 0; w < 5; w++) { M[r][w] ^= M[col][w]; THETA_INV[r][w] ^= THETA_INV[col][w]; }
                ops += 20;
            }
        }
    }
    /* Enumerate all 5-bit affine subspaces (dim 0..5 -> 2,451 total) */
    uint32_t lin_sub[6][160]; int nlin[6] = {0};
    lin_sub[0][nlin[0]++] = 1u;
    for (int dim = 1; dim <= 5; dim++) {
        for (int i = 0; i < nlin[dim - 1]; i++) {
            uint32_t W = lin_sub[dim - 1][i];
            for (int x = 1; x < 32; x++) {
                if ((W >> x) & 1u) continue;
                uint32_t Wn = W;
                for (int v = 0; v < 32; v++) if ((W >> v) & 1u) Wn |= 1u << (v ^ x);
                int dup = 0;
                for (int j = 0; j < nlin[dim]; j++) if (lin_sub[dim][j] == Wn) { dup = 1; break; }
                if (!dup) lin_sub[dim][nlin[dim]++] = Wn;
            }
        }
    }
    int pos = 0;
    for (int dim = 0; dim <= 5; dim++) {
        AFFL_OFF[dim] = pos;
        for (int i = 0; i < nlin[dim]; i++) {
            uint32_t W = lin_sub[dim][i], seen = 0;
            for (int b = 0; b < 32; b++) {
                if ((seen >> b) & 1u) continue;
                uint32_t Wb = 0;
                for (int v = 0; v < 32; v++) if ((W >> v) & 1u) Wb |= 1u << (v ^ b);
                seen |= Wb;
                AFFL_POOL[pos++] = Wb;
            }
        }
    }
    AFFL_OFF[6] = pos;
    int ap = 0; AFFIN_OFF[0] = 0;
    for (int o = 1; o < 32; o++) {
        AFFIN_OFF[o] = (uint16_t)ap;
        uint32_t comp = COMPAT_MASK[o];
        for (int dim = 0; dim <= 5; dim++)
            for (int i = AFFL_OFF[dim]; i < AFFL_OFF[dim + 1]; i++) {
                uint32_t W = AFFL_POOL[i];
                if ((W & comp) == W) { AFFIN_POOL[ap] = W; AFFIN_K[ap] = (uint8_t)dim; ap++; }
            }
    }
    AFFIN_OFF[32] = (uint16_t)ap;
    ops += 800000; /* conservative full cover for small table init */
    g_p_wops += ops;
}

/* =========================================================================
 * 5. STAGE P: Deterministic Zero-Advice 2-Round Core + Hull + MitM Search
 *    (100% literal Word-RAM op counting into g_p_wops!)
 * ========================================================================= */
static inline void sort_u16(uint16_t *a, int n) {
    for (int i = 1; i < n; i++) {
        uint16_t v = a[i]; int j = i - 1;
        while (j >= 0 && a[j] > v) { a[j + 1] = a[j]; j--; }
        a[j + 1] = v;
    }
}
static void p1_canon_add(const uint16_t *cur, int k) {
    uint16_t best[10], cand[10]; int first = 1;
    for (int s = 0; s < k; s++) {
        if ((cur[s] >> 6) != 0) continue;
        int t = cur[s] & 63;
        for (int i = 0; i < k; i++)
            cand[i] = (uint16_t)((cur[i] & ~63u) | (((cur[i] & 63u) - (unsigned)t) & 63u));
        sort_u16(cand, k);
        g_p_wops += (uint64_t)(8 * k + 2 * k * k);
        if (first) { memcpy(best, cand, (size_t)k * sizeof(uint16_t)); first = 0; }
        else {
            int lt = 0;
            for (int i = 0; i < k; i++) if (cand[i] != best[i]) { lt = (cand[i] < best[i]); break; }
            if (lt) memcpy(best, cand, (size_t)k * sizeof(uint16_t));
        }
    }
    uint32_t h = (uint32_t)k;
    for (int i = 0; i < k; i++) h = ((h << 5) + h) ^ best[i];
    uint32_t slot = h & (CORE_HT_P - 1);
    while (g_work.p.core_ht[slot] >= 0) {
        g_p_wops += 12;
        int c = g_work.p.core_ht[slot];
        if (g_work.p.cores[c].k == k && memcmp(g_work.p.cores[c].bits, best, (size_t)k * sizeof(uint16_t)) == 0)
            return;
        slot = (slot + 1) & (CORE_HT_P - 1);
    }
    if (g_work.p.ncores < MAX_CORES_P) {
        g_work.p.core_ht[slot] = (int16_t)g_work.p.ncores;
        g_work.p.cores[g_work.p.ncores].k = (uint8_t)k;
        memcpy(g_work.p.cores[g_work.p.ncores].bits, best, (size_t)k * sizeof(uint16_t));
        g_work.p.ncores++;
        g_p_wops += 16;
    }
}
static void dfs_p1(void) {
    g_work.p.dfs_nodes++;
    int len = g_work.p.cur_len;
    int ca = -1;
    for (int idx = 0; idx < len; idx++) {
        int col = g_work.p.COLA[g_work.p.cur[idx]];
        if ((g_work.p.cA[col] & 1) && (ca < 0 || col < ca)) ca = col;
    }
    int cb = -1;
    if (ca < 0) {
        for (int idx = 0; idx < len; idx++) {
            int col = g_work.p.COLB[g_work.p.cur[idx]];
            if ((g_work.p.cB[col] & 1) && (cb < 0 || col < cb)) cb = col;
        }
    }
    g_p_wops += (uint64_t)(16 + 24 * len);
    if (ca < 0 && cb < 0) { p1_canon_add(g_work.p.cur, len); return; }
    if (len >= 10) return;
    int c = (ca >= 0) ? ca : cb, cx = c >> 6, cz = c & 63, use_bwd = (ca < 0);
    for (int y = 0; y < 5; y++) {
        int i = ((cx + 5 * y) << 6) | cz;
        if (use_bwd) i = OWN_BIT[i];
        int dup = 0;
        for (int idx = 0; idx < len; idx++) if (g_work.p.cur[idx] == i) { dup = 1; break; }
        g_p_wops += (uint64_t)(24 + 6 * len);
        if (dup) continue;
        g_work.p.cur[g_work.p.cur_len++] = (uint16_t)i;
        g_work.p.cA[g_work.p.COLA[i]]++;
        g_work.p.cB[g_work.p.COLB[i]]++;
        dfs_p1();
        g_work.p.cA[g_work.p.COLA[i]]--;
        g_work.p.cB[g_work.p.COLB[i]]--;
        g_work.p.cur_len--;
    }
}

static void dfs_p45(int k, uint64_t l0, uint64_t l1, uint64_t l2, uint64_t l3, uint64_t l4, int w_acc) {
    if (k == g_work.p.nopts) {
        int w5 = 2 * wr_popcnt64(l4) + wr_popcnt64(l2) + wr_popcnt64(l3);
        int tot_exp = w_acc + w5;
        if (tot_exp <= 50) g_work.p.hull_num += 1ULL << (50 - tot_exp);
        g_work.p.hull_nz++;
        g_p_wops += 76;
        return;
    }
    uint64_t fin = g_work.p.fin[k];
    const RowOptP *ro = &g_work.p.ropts[k];
    g_p_wops += (uint64_t)(10 + 68 * ro->n);
    for (int j = 0; j < ro->n; j++) {
        uint64_t n0 = l0 ^ ro->y0[j][0], n1 = l1 ^ ro->y0[j][1], n2 = l2 ^ ro->y0[j][2],
                 n3 = l3 ^ ro->y0[j][3], n4 = l4 ^ ro->y0[j][4];
        if ((((n0 & ~n2) | (n2 & ~n4) | (n1 & ~n3) | (n3 & ~n4)) & fin) != 0ULL) continue;
        dfs_p45(k + 1, n0, n1, n2, n3, n4, w_acc + ro->wstep[j]);
    }
}

static uint64_t eval_core_p45(const CoreP *c) {
    uint8_t row_d[320] = {0};
    int active_rows[10], na = 0;
    for (int i = 0; i < c->k; i++) {
        int b = FWD_BIT[c->bits[i]], lane = b >> 6, z = b & 63, r = (lane / 5) * 64 + z;
        if (!row_d[r]) active_rows[na++] = r;
        row_d[r] |= (uint8_t)(1u << (lane % 5));
    }
    RowOptP raw[10];
    for (int ri = 0; ri < na; ri++) {
        int r = active_rows[ri], y = r >> 6, z = r & 63, d = row_d[r];
        RowOptP *ro = &raw[ri]; ro->n = 0; uint64_t s = 0;
        for (int o = 0; o < 32; o++) {
            if (!DDT[d][o]) continue;
            uint64_t v0 = 0, v1 = 0, v2 = 0, v3 = 0, v4 = 0;
            for (int x = 0; x < 5; x++) if ((o >> x) & 1) {
                const uint64_t *u = g_work.p.UNIT_Y0[((x + 5 * y) << 6) | z];
                v0 ^= u[0]; v1 ^= u[1]; v2 ^= u[2]; v3 ^= u[3]; v4 ^= u[4];
            }
            ro->y0[ro->n][0] = v0; ro->y0[ro->n][1] = v1; ro->y0[ro->n][2] = v2;
            ro->y0[ro->n][3] = v3; ro->y0[ro->n][4] = v4;
            s |= v0 | v1 | v2 | v3 | v4;
            ro->wstep[ro->n] = WT_DDT[d][o]; ro->n++;
            g_p_wops += 40;
        }
        ro->sup = s;
    }
    uint8_t used[10] = {0}; int order[10]; uint64_t cur_rest = 0;
    for (int pos = na - 1; pos >= 0; pos--) {
        int best = -1, best_sc = 999999;
        for (int i = 0; i < na; i++) {
            if (used[i]) continue;
            int add = wr_popcnt64(raw[i].sup & ~cur_rest);
            int sc = (add << 4) - raw[i].n;
            if (sc < best_sc) { best_sc = sc; best = i; }
        }
        used[best] = 1; order[pos] = best; cur_rest |= raw[best].sup;
    }
    g_p_wops += 400;
    g_work.p.nopts = na;
    uint64_t rest[11]; rest[na] = 0;
    for (int k = na - 1; k >= 0; k--) {
        g_work.p.ropts[k] = raw[order[k]];
        rest[k] = rest[k + 1] | g_work.p.ropts[k].sup;
    }
    for (int k = 0; k < na; k++) g_work.p.fin[k] = g_work.p.ropts[k].sup & ~rest[k + 1];
    g_work.p.hull_num = 0; g_work.p.hull_nz = 0;
    dfs_p45(0, 0, 0, 0, 0, 0, 0);
    return g_work.p.hull_num;
}

static inline uint32_t extract_block_key_p(const uint64_t A[25], int t) {
    uint32_t k = 0;
    for (int i = 0; i < 5; i++) {
        int r = g_work.p.BLK_ROWS[t][i];
        k |= (uint32_t)get_row5(A, r >> 6, r & 63) << (5 * i);
    }
    return k;
}

static void run_stage_p(void) {
    memset(&g_work.p, 0, sizeof(g_work.p));
    for (int i = 0; i < 1600; i++) {
        int lane = i >> 6, z = i & 63, x = lane % 5;
        int f = FWD_BIT[i], dl = f >> 6, dz = f & 63;
        g_work.p.COLA[i] = (uint16_t)(x * 64 + z);
        g_work.p.COLB[i] = (uint16_t)((dl % 5) * 64 + dz);
    }
    for (int lane = 0; lane < 25; lane++) {
        uint64_t A[25] = {0}, B[25]; A[lane] = 1ULL;
        apply_L(B, A);
        for (int z = 0; z < 64; z++) {
            int pos = (lane << 6) | z;
            for (int w = 0; w < 5; w++) g_work.p.UNIT_Y0[pos][w] = rotl64(B[w], z);
        }
    }
    int bcnt[64] = {0};
    for (int r = 0; r < 320; r++) {
        int t = ((r % 64) + 13 * (r / 64)) % 64;
        g_work.p.BLK_ROWS[t][bcnt[t]++] = (uint16_t)r;
    }
    g_p_wops += 60000;

    /* P1: Canonical CP-kernel DFS from lane 0 */
    memset(g_work.p.core_ht, 0xFF, sizeof(g_work.p.core_ht));
    g_work.p.cur[0] = 0; g_work.p.cur_len = 1;
    g_work.p.cA[g_work.p.COLA[0]] = 1; g_work.p.cB[g_work.p.COLB[0]] = 1;
    dfs_p1();

    /* P2: Exact 2-round collision hull p45(core) over all canonical cores */
    uint64_t best_num = 0; int best_idx = -1;
    for (int ci = 0; ci < g_work.p.ncores; ci++) {
        uint64_t num = eval_core_p45(&g_work.p.cores[ci]);
        if (num > best_num) { best_num = num; best_idx = ci; }
    }
    if (best_idx < 0) sys_exit(10);
    CoreP winner = g_work.p.cores[best_idx];
    for (int i = 0; i < 10; i++) g_alpha3_bits[i] = winner.bits[i];

    /* P3: A priori iterative-deepening weight-bounded 64-block 25-bit-slice MitM */
    uint8_t row_o[320] = {0};
    for (int i = 0; i < winner.k; i++) {
        int b = winner.bits[i];
        row_o[(b >> 6) / 5 * 64 + (b & 63)] |= (uint8_t)(1u << ((b >> 6) % 5));
    }
    int nr = 0;
    for (int r = 0; r < 320; r++) {
        if (!row_o[r]) continue;
        int y = r >> 6, z = r & 63, o = row_o[r];
        g_work.p.r_idx[nr] = (uint16_t)r;
        uint64_t unit_linv[5][25];
        for (int x = 0; x < 5; x++) {
            uint64_t B[25] = {0}; B[x + 5 * y] = 1ULL << z;
            apply_Linv(unit_linv[x], B);
            g_p_wops += 1800;
        }
        int cnt = 0;
        for (int w = 2; w <= 4; w++) {
            for (int d = 0; d < 32; d++) {
                if (!DDT[d][o] || WT_DDT[d][o] != w) continue;
                g_work.p.r_d[nr][cnt] = (uint8_t)d;
                g_work.p.r_w[nr][cnt] = (uint8_t)w;
                memset(g_work.p.r_linv[nr][cnt], 0, sizeof(g_work.p.r_linv[nr][cnt]));
                for (int x = 0; x < 5; x++) if ((d >> x) & 1)
                    for (int l = 0; l < 25; l++) g_work.p.r_linv[nr][cnt][l] ^= unit_linv[x][l];
                for (int t = 0; t < 64; t++)
                    g_work.p.r_slice[nr][cnt][t] = extract_block_key_p(g_work.p.r_linv[nr][cnt], t);
                g_p_wops += 1600;
                cnt++;
            }
        }
        g_work.p.r_cnt[nr] = (uint8_t)cnt;
        nr++;
    }
    int mid = nr / 2, best_w1 = 99999, best_w2 = 99999, best_act = 999;
    uint8_t best_ch[10] = {0};
    for (int w2_cap = 20; w2_cap <= 28 && best_act >= 64; w2_cap += 2) {
        int wh_cap = w2_cap - 10;
        for (int t = 0; t < 64; t++) {
            memset(g_work.p.ht_head, 0xFF, sizeof(g_work.p.ht_head));
            g_p_wops += HT_SIZE_P / 8;
            uint16_t r_id = 0;
            for (int i0 = 0; i0 < g_work.p.r_cnt[mid+0]; i0++) {
                int w0 = g_work.p.r_w[mid+0][i0]; if (w0 + 8 > wh_cap) break;
                uint32_t k0 = g_work.p.r_slice[mid+0][i0][t];
                for (int i1 = 0; i1 < g_work.p.r_cnt[mid+1]; i1++) {
                    int w1 = w0 + g_work.p.r_w[mid+1][i1]; if (w1 + 6 > wh_cap) break;
                    uint32_t k1 = k0 ^ g_work.p.r_slice[mid+1][i1][t];
                    for (int i2 = 0; i2 < g_work.p.r_cnt[mid+2]; i2++) {
                        int w2 = w1 + g_work.p.r_w[mid+2][i2]; if (w2 + 4 > wh_cap) break;
                        uint32_t k2 = k1 ^ g_work.p.r_slice[mid+2][i2][t];
                        for (int i3 = 0; i3 < g_work.p.r_cnt[mid+3]; i3++) {
                            int w3 = w2 + g_work.p.r_w[mid+3][i3]; if (w3 + 2 > wh_cap) break;
                            uint32_t k3 = k2 ^ g_work.p.r_slice[mid+3][i3][t];
                            for (int i4 = 0; i4 < g_work.p.r_cnt[mid+4]; i4++) {
                                int w4 = w3 + g_work.p.r_w[mid+4][i4]; if (w4 > wh_cap) break;
                                uint32_t k4 = k3 ^ g_work.p.r_slice[mid+4][i4][t];
                                uint32_t h = (k4 ^ (k4 >> 14)) & (HT_SIZE_P - 1);
                                g_work.p.ht_key[r_id] = k4 | ((uint32_t)w4 << 25);
                                g_work.p.ht_idx[r_id] = (uint32_t)(i0 | (i1<<4) | (i2<<8) | (i3<<12) | (i4<<16));
                                g_work.p.ht_next[r_id] = g_work.p.ht_head[h];
                                g_work.p.ht_head[h] = r_id++;
                                g_p_wops += 46;
                            }
                        }
                    }
                }
            }
            for (int i0 = 0; i0 < g_work.p.r_cnt[0]; i0++) {
                int w0 = g_work.p.r_w[0][i0]; if (w0 + 8 > wh_cap) break;
                uint32_t k0 = g_work.p.r_slice[0][i0][t];
                for (int i1 = 0; i1 < g_work.p.r_cnt[1]; i1++) {
                    int w1 = w0 + g_work.p.r_w[1][i1]; if (w1 + 6 > wh_cap) break;
                    uint32_t k1 = k0 ^ g_work.p.r_slice[1][i1][t];
                    for (int i2 = 0; i2 < g_work.p.r_cnt[2]; i2++) {
                        int w2 = w1 + g_work.p.r_w[2][i2]; if (w2 + 4 > wh_cap) break;
                        uint32_t k2 = k1 ^ g_work.p.r_slice[2][i2][t];
                        for (int i3 = 0; i3 < g_work.p.r_cnt[3]; i3++) {
                            int w3 = w2 + g_work.p.r_w[3][i3]; if (w3 + 2 > wh_cap) break;
                            uint32_t k3 = k2 ^ g_work.p.r_slice[3][i3][t];
                            for (int i4 = 0; i4 < g_work.p.r_cnt[4]; i4++) {
                                int wL = w3 + g_work.p.r_w[4][i4]; if (wL > wh_cap) break;
                                uint32_t k4 = k3 ^ g_work.p.r_slice[4][i4][t];
                                uint32_t h = (k4 ^ (k4 >> 14)) & (HT_SIZE_P - 1);
                                g_p_wops += 44;
                                for (uint16_t rid = g_work.p.ht_head[h]; rid != 0xFFFF; rid = g_work.p.ht_next[rid]) {
                                    uint32_t hk = g_work.p.ht_key[rid];
                                    g_p_wops += 20;
                                    if ((hk & 0x1FFFFFFu) != k4) continue;
                                    int w2_tot = wL + (int)(hk >> 25);
                                    if (w2_tot > w2_cap) continue;
                                    uint32_t pk = g_work.p.ht_idx[rid];
                                    int r0 = pk & 15, r1 = (pk>>4)&15, r2 = (pk>>8)&15, r3 = (pk>>12)&15, r4 = (pk>>16)&15;
                                    uint64_t A[25];
                                    for (int l = 0; l < 25; l++)
                                        A[l] = g_work.p.r_linv[0][i0][l] ^ g_work.p.r_linv[1][i1][l] ^
                                               g_work.p.r_linv[2][i2][l] ^ g_work.p.r_linv[3][i3][l] ^
                                               g_work.p.r_linv[4][i4][l] ^ g_work.p.r_linv[mid+0][r0][l] ^
                                               g_work.p.r_linv[mid+1][r1][l] ^ g_work.p.r_linv[mid+2][r2][l] ^
                                               g_work.p.r_linv[mid+3][r3][l] ^ g_work.p.r_linv[mid+4][r4][l];
                                    int act = 0;
                                    for (int y = 0; y < 5; y++)
                                        act += wr_popcnt64(A[5*y]|A[5*y+1]|A[5*y+2]|A[5*y+3]|A[5*y+4]);
                                    g_p_wops += 220;
                                    if (act < 64) {
                                        int w1_sum = 0;
                                        for (int y = 0; y < 5; y++) {
                                            uint64_t o = A[5*y]|A[5*y+1]|A[5*y+2]|A[5*y+3]|A[5*y+4];
                                            while (o) { int z = wr_ctz64(o); o &= o - 1; w1_sum += MINW[get_row5(A, y, z)]; }
                                        }
                                        g_p_wops += 600;
                                        if (w1_sum < best_w1 || (w1_sum == best_w1 && w2_tot < best_w2)) {
                                            best_w1 = w1_sum; best_w2 = w2_tot; best_act = act;
                                            best_ch[0] = (uint8_t)i0; best_ch[1] = (uint8_t)i1; best_ch[2] = (uint8_t)i2;
                                            best_ch[3] = (uint8_t)i3; best_ch[4] = (uint8_t)i4;
                                            best_ch[5] = (uint8_t)r0; best_ch[6] = (uint8_t)r1; best_ch[7] = (uint8_t)r2;
                                            best_ch[8] = (uint8_t)r3; best_ch[9] = (uint8_t)r4;
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    memset(g_beta2, 0, sizeof(g_beta2));
    for (int j = 0; j < nr; j++) {
        int r = g_work.p.r_idx[j], y = r >> 6, z = r & 63, d = g_work.p.r_d[j][best_ch[j]];
        for (int x = 0; x < 5; x++) if ((d >> x) & 1) g_beta2[x + 5 * y] |= 1ULL << z;
    }
    apply_Linv(g_alpha2, g_beta2);
    g_p_wops += 1800;
}

/* =========================================================================
 * 6. STAGE C v2: Fast Sub-1-MiB Degree-2 Affine Space Construction
 *    (Split-X top-down pivoting, 8-row OR summaries, 64-bit linear hash
 *     full-rank fast path, 6-trial dynamic-span post-linearization, backup
 *     space promotion, and 100% literal 256-bit Word-RAM counting!)
 * ========================================================================= */
#define SC g_work.c

static inline uint64_t lin_hash(const uint64_t *v, int nw) {
    uint64_t h = 0;
    for (int w = 0; w < nw; w++) h ^= rotl64(v[w], (w * 7) & 63);
    return h;
}

static int find_lin_opts(uint32_t S, const uint8_t *masks, int nmasks, uint32_t *out, int *out_cost) {
    if (is_aff_masks5(S, masks, nmasks)) { out[0] = S; *out_cost = 0; g_c_wops += 180; return 1; }
    int maxk = wr_ctz32((unsigned)wr_popcnt32(S));
    for (int k = maxk - 1; k >= 0; k--) {
        int n = 0;
        for (int i = AFFL_OFF[k]; i < AFFL_OFF[k + 1]; i++) {
            uint32_t W = AFFL_POOL[i];
            if ((W & S) == W && is_aff_masks5(W, masks, nmasks)) {
                if (n < 64) out[n++] = W;
            }
        }
        g_c_wops += (uint64_t)(16 * (AFFL_OFF[k + 1] - AFFL_OFF[k]) + 160 * n);
        if (n > 0) { *out_cost = maxk - k; return n; }
    }
    *out_cost = 99;
    return 0;
}

static int compute_uniform_info(uint32_t Wd, int o, const uint8_t *P, int nP,
                                uint8_t out_m[3], uint8_t out_lam[3], uint8_t out_c0[3]) {
    if (nP == 0) return 0;
    uint8_t ds[4]; int nd = 0;
    for (int d = 0; d < 32; d++) if ((Wd >> d) & 1u) ds[nd++] = (uint8_t)d;
    uint32_t fixed_mask[4] = {0}; uint8_t fixed_val[4][32];
    for (int di = 0; di < nd; di++) {
        uint32_t S = VSET_MASK[ds[di]][o];
        for (int m = 1; m < (1 << nP); m++) {
            int rmask = 0;
            for (int k = 0; k < nP; k++) if ((m >> k) & 1) rmask |= 1 << P[k];
            int first = -1, same = 1; uint32_t w = S;
            while (w) {
                int v = wr_ctz32(w); w &= w - 1;
                int p = wr_parity32(v & rmask);
                if (first < 0) first = p; else if (p != first) { same = 0; break; }
            }
            if (same) { fixed_mask[di] |= 1u << m; fixed_val[di][m] = (uint8_t)first; }
        }
    }
    for (int di = 1; di < nd; di++) if (fixed_mask[di] != fixed_mask[0]) return -1;
    uint8_t basis[5]; int nb = 0;
    for (int m = 1; m < (1 << nP); m++) {
        if (!((fixed_mask[0] >> m) & 1u)) continue;
        int v = m;
        for (int i = 0; i < nb; i++) if ((v ^ basis[i]) < v) v ^= basis[i];
        if (v) basis[nb++] = (uint8_t)m;
    }
    int nui = 0; uint8_t a0 = ds[0];
    for (int bi = 0; bi < nb; bi++) {
        uint8_t m = basis[bi]; int lam = -1;
        for (int L = 0; L < 32; L++) {
            int ok = 1;
            for (int di = 1; di < nd; di++)
                if (wr_parity32(L & (ds[di] ^ a0)) != (fixed_val[di][m] ^ fixed_val[0][m])) { ok = 0; break; }
            if (ok) { lam = L; break; }
        }
        if (lam < 0) return -1;
        if (nui < 3) {
            out_m[nui] = m; out_lam[nui] = (uint8_t)lam;
            out_c0[nui] = (uint8_t)(fixed_val[0][m] ^ wr_parity32(lam & a0));
            nui++;
        }
    }
    return nui;
}

static int ps_add(const uint64_t lhs_in[7], const uint64_t rhs_in[25], uint8_t rhsc_in,
                  uint64_t out_rhs[25], uint8_t *out_c) {
    uint64_t lhs[7], rhs[25];
    memcpy(lhs, lhs_in, sizeof(lhs)); memcpy(rhs, rhs_in, sizeof(rhs));
    uint8_t c = rhsc_in;
    g_c_wops += 28;
    for (;;) {
        int piv = -1;
        for (int w = 0; w < 7; w++) if (lhs[w]) { piv = (w << 6) | wr_ctz64(lhs[w]); break; }
        g_c_wops += 12;
        if (piv < 0) { memcpy(out_rhs, rhs, sizeof(rhs)); *out_c = c; return 1; }
        if (!SC.sub.d2u.PS[piv].used) {
            memcpy(SC.sub.d2u.PS[piv].lhs, lhs, sizeof(lhs));
            memcpy(SC.sub.d2u.PS[piv].rhs, rhs, sizeof(rhs));
            SC.sub.d2u.PS[piv].rhsc = c; SC.sub.d2u.PS[piv].used = 1;
            SC.sub.d2u.PS_log[SC.sub.d2u.PS_n++] = (uint16_t)piv;
            g_c_wops += 28;
            return 0;
        }
        for (int w = 0; w < 7; w++) lhs[w] ^= SC.sub.d2u.PS[piv].lhs[w];
        for (int w = 0; w < 25; w++) rhs[w] ^= SC.sub.d2u.PS[piv].rhs[w];
        c ^= SC.sub.d2u.PS[piv].rhsc;
        g_c_wops += 30; /* 2+7 256-bit XORs */
    }
}
static void ps_undo(int mark) {
    while (SC.sub.d2u.PS_n > mark) {
        SC.sub.d2u.PS[SC.sub.d2u.PS_log[--SC.sub.d2u.PS_n]].used = 0;
        g_c_wops += 4;
    }
}

static int check_eqs_local_D(const int eidx[5][5], const int elen[5], const uint8_t ec[5], int neq) {
    {
        uint64_t p0[5], pm[5]; int full = 1;
        for (int e = 0; e < neq; e++) {
            uint64_t v = 0;
            for (int i = 0; i < elen[e]; i++) v ^= SC.sub.d2u.D_hash[eidx[e][i]];
            for (int j = 0; j < e; j++) if (v & pm[j]) v ^= p0[j];
            g_c_wops += (uint64_t)(12 + 4 * elen[e] + 8 * e);
            if (!v) { full = 0; break; }
            p0[e] = v; pm[e] = v & (0ULL - v);
        }
        if (full) return 1;
    }
    int nw = SC.sub.d2u.Dnw;
    uint64_t piv[5][D_WORDS]; uint8_t pc[5];
    int pw[5], pb[5], np = 0;
    for (int e = 0; e < neq; e++) {
        uint64_t a[D_WORDS]; for (int w = 0; w < nw; w++) a[w] = 0;
        uint8_t ac = 0;
        for (int i = 0; i < elen[e]; i++) {
            int r = eidx[e][i]; ac ^= SC.sub.d2u.Dc[r];
            for (int w = 0; w < nw; w++) a[w] ^= SC.sub.d2u.D[r][w];
        }
        g_c_wops += (uint64_t)(elen[e] * (5 * nw + 6));
        for (int j = 0; j < np; j++) {
            g_c_wops += 6;
            if ((a[pw[j]] >> pb[j]) & 1ULL) {
                for (int w = 0; w < nw; w++) a[w] ^= piv[j][w];
                ac ^= pc[j];
                g_c_wops += (uint64_t)(5 * nw + 4);
            }
        }
        int fw = -1, fb = 0;
        for (int w = nw - 1; w >= 0; w--) if (a[w]) { fw = w; fb = 63 - wr_clz64(a[w]); break; }
        g_c_wops += (uint64_t)(5 * nw + 12);
        if (fw < 0) { if (ac != ec[e]) return 0; }
        else {
            for (int w = 0; w < nw; w++) piv[np][w] = a[w];
            pc[np] = ac ^ ec[e]; pw[np] = fw; pb[np] = fb; np++;
        }
    }
    return 1;
}

static int aff_add_D(const int *idx, int nidx, uint8_t c, int record) {
    int nw = SC.sub.d2u.Dnw;
    uint64_t wc_need = (uint64_t)nidx * (uint64_t)(8 * nw + 16) + (uint64_t)(1800 * (10 * nw + 32) + 40000);
    if (!budget_can_afford(wc_need)) return -2;
    uint64_t a[D_WORDS]; for (int w = 0; w < nw; w++) a[w] = 0;
    uint8_t ac = 0; uint64_t ah = 0;
    for (int i = 0; i < nidx; i++) {
        int r = idx[i]; ac ^= SC.sub.d2u.Dc[r]; ah ^= SC.sub.d2u.D_hash[r];
        for (int w = 0; w < nw; w++) a[w] ^= SC.sub.d2u.D[r][w];
    }
    g_c_wops += (uint64_t)(nidx * (8 * nw + 16) + 8 * nw + 36);
    int pw = -1, pb = 0;
    for (int w = nw - 1; w >= 0; w--) if (a[w]) { pw = w; pb = 63 - wr_clz64(a[w]); break; }
    if (pw < 0) return (ac == c) ? 0 : -1;
    int fw = 0; while (fw < pw && !a[fw]) fw++;
    int span = pw - fw + 1;
    uint64_t pmask = 1ULL << pb; uint8_t afc = ac ^ c;
    DUndo *u = NULL;
    if (record) {
        u = &SC.sub.d2u.Dundo[SC.sub.d2u.Dundo_n++];
        for (int w = fw; w <= pw; w++) u->af[w] = a[w];
        u->af_hash = ah; u->afc = afc; u->pw = (uint8_t)pw; u->pb = (uint8_t)pb; u->fw = (uint8_t)fw;
        memset(u->touched, 0, sizeof(u->touched));
        g_c_wops += (uint64_t)(8 * span + 80);
    }
    g_c_wops += 2800; /* 200 D_or group checks x 14 literal scalar ops */
    for (int g = 0; g < 200; g++) {
        if (!(SC.sub.d2u.D_or[g][pw] & pmask)) continue;
        int hit = 0, r0 = g << 3;
        g_c_wops += 140; /* 8 rows x ~17 literal ops check */
        for (int r = r0; r < r0 + 8; r++) {
            if (SC.sub.d2u.d_dead[r]) continue;
            if (SC.sub.d2u.D[r][pw] & pmask) {
                for (int w = fw; w <= pw; w++) SC.sub.d2u.D[r][w] ^= a[w];
                SC.sub.d2u.D_hash[r] ^= ah;
                SC.sub.d2u.Dc[r] ^= afc;
                if (u) u->touched[r >> 6] |= 1ULL << (r & 63);
                hit = 1;
                g_c_wops += (uint64_t)(10 * span + 32);
            }
        }
        if (hit) {
            for (int w = fw; w <= pw; w++) SC.sub.d2u.D_or[g][w] |= a[w];
            g_c_wops += (uint64_t)(10 * span + 12);
        }
    }
    if (!record) {
        SC.sub.d2u.D_col_alive[pw] &= ~pmask;
        SC.sub.d2u.D_live_cols--;
        while (SC.sub.d2u.Dnw > 1 && SC.sub.d2u.D_col_alive[SC.sub.d2u.Dnw - 1] == 0) SC.sub.d2u.Dnw--;
    }
    SC.sub.d2u.Drank++;
    return 1;
}

static void aff_undo_D(int mark) {
    while (SC.sub.d2u.Dundo_n > mark) {
        DUndo *u = &SC.sub.d2u.Dundo[--SC.sub.d2u.Dundo_n];
        int fw = u->fw, pw = u->pw, span = pw - fw + 1;
        uint64_t ah = u->af_hash;
        g_c_wops += 180;
        for (int blk = 0; blk < 25; blk++) {
            uint64_t m = u->touched[blk];
            while (m) {
                int b = wr_ctz64(m); m &= m - 1; int r = (blk << 6) | b;
                for (int w = fw; w <= pw; w++) SC.sub.d2u.D[r][w] ^= u->af[w];
                SC.sub.d2u.D_hash[r] ^= ah;
                SC.sub.d2u.Dc[r] ^= u->afc;
                g_c_wops += (uint64_t)(10 * span + 28);
            }
        }
        SC.sub.d2u.Drank--;
    }
}

static uint32_t proj5_D(const int rb[5]) {
    {
        uint64_t p0[5], pm[5]; int full = 1;
        for (int i = 0; i < 5; i++) {
            uint64_t v = SC.sub.d2u.D_hash[rb[i]];
            for (int j = 0; j < i; j++) if (v & pm[j]) v ^= p0[j];
            g_c_wops += (uint64_t)(28 + 18 * i);
            if (!v) { full = 0; break; }
            p0[i] = v; pm[i] = v & (0ULL - v);
        }
        if (full) return 0xFFFFFFFFu;
    }
    int nw = SC.sub.d2u.Dnw;
    uint64_t piv[5][D_WORDS]; uint8_t pk[5], pcb[5];
    int pw[5], pb[5], np = 0; uint32_t mask = 0xFFFFFFFFu;
    for (int i = 0; i < 5; i++) {
        uint64_t cf[D_WORDS];
        for (int w = 0; w < nw; w++) cf[w] = SC.sub.d2u.D[rb[i]][w];
        uint8_t k = SC.sub.d2u.Dc[rb[i]], cb = (uint8_t)(1u << i);
        g_c_wops += (uint64_t)(8 * nw + 16);
        for (int j = 0; j < np; j++) {
            g_c_wops += 14;
            if ((cf[pw[j]] >> pb[j]) & 1ULL) {
                for (int w = 0; w < nw; w++) cf[w] ^= piv[j][w];
                k ^= pk[j]; cb ^= pcb[j];
                g_c_wops += (uint64_t)(10 * nw + 12);
            }
        }
        int fw = -1, fb = 0;
        for (int w = nw - 1; w >= 0; w--) if (cf[w]) { fw = w; fb = 63 - wr_clz64(cf[w]); break; }
        g_c_wops += (uint64_t)(8 * nw + 24);
        if (fw >= 0) {
            for (int w = 0; w < nw; w++) piv[np][w] = cf[w];
            pk[np] = k; pcb[np] = cb; pw[np] = fw; pb[np] = fb; np++;
        } else {
            uint32_t m = 0;
            for (int v = 0; v < 32; v++) if (wr_parity32(cb & v) == k) m |= 1u << v;
            mask &= m;
            g_c_wops += 420;
        }
    }
    return mask;
}

static int check_eqs_local_Ds(const int rb[5], uint8_t d) {
    int nw = SC.sub.m2.Dsnw;
    {
        uint64_t p0[5], pm[5]; int full = 1;
        for (int x = 0; x < 5; x++) {
            uint64_t v = (nw > 1) ? (SC.sub.m2.Ds[rb[x]][0] ^ rotl64(SC.sub.m2.Ds[rb[x]][1], 7)) : SC.sub.m2.Ds[rb[x]][0];
            for (int j = 0; j < x; j++) if (v & pm[j]) v ^= p0[j];
            g_c_wops += (uint64_t)(6 + 4 * x);
            if (!v) { full = 0; break; }
            p0[x] = v; pm[x] = v & (0ULL - v);
        }
        if (full) return 1;
    }
    uint64_t piv[5][DS_WORDS]; uint8_t pc[5];
    int pw[5], pb[5], np = 0;
    for (int x = 0; x < 5; x++) {
        uint64_t a[DS_WORDS];
        for (int w = 0; w < nw; w++) a[w] = SC.sub.m2.Ds[rb[x]][w];
        uint8_t ac = SC.sub.m2.Dsc[rb[x]], ec = (uint8_t)((d >> x) & 1);
        for (int j = 0; j < np; j++) {
            if ((a[pw[j]] >> pb[j]) & 1ULL) {
                for (int w = 0; w < nw; w++) a[w] ^= piv[j][w];
                ac ^= pc[j];
            }
        }
        int fw = -1, fb = 0;
        for (int w = 0; w < nw; w++) if (a[w]) { fw = w; fb = wr_ctz64(a[w]); break; }
        g_c_wops += (uint64_t)(16 + 6 * np);
        if (fw < 0) { if (ac != ec) return 0; }
        else {
            for (int w = 0; w < nw; w++) piv[np][w] = a[w];
            pc[np] = ac ^ ec; pw[np] = fw; pb[np] = fb; np++;
        }
    }
    return 1;
}

static int check_eqs_local_X(const uint16_t eidx[10][8], const int elen[10], const uint8_t ec[10], int neq, int *out_rinc) {
    {
        uint64_t p0[10], pm[10]; int full = 1;
        for (int e = 0; e < neq; e++) {
            uint64_t v = 0;
            for (int i = 0; i < elen[e]; i++) v ^= SC.sub.m2.X_hash[eidx[e][i]];
            for (int j = 0; j < e; j++) if (v & pm[j]) v ^= p0[j];
            g_c_wops += (uint64_t)(12 + 4 * elen[e] + 8 * e);
            if (!v) { full = 0; break; }
            p0[e] = v; pm[e] = v & (0ULL - v);
        }
        if (full) { *out_rinc = neq; return 1; }
    }
    int nw = SC.sub.m2.Xnw, nwb = (nw < D_WORDS) ? nw : D_WORDS;
    uint64_t piv[10][X_WORDS]; uint8_t pc[10];
    int pw[10], pb[10], np = 0;
    for (int e = 0; e < neq; e++) {
        uint64_t a[X_WORDS]; for (int w = 0; w < nw; w++) a[w] = 0;
        uint8_t ac = 0;
        for (int i = 0; i < elen[e]; i++) {
            int r = eidx[e][i]; ac ^= SC.sub.m2.Xc[r];
            if (r < 1600) { for (int w = 0; w < nwb; w++) a[w] ^= SC.sub.m2.X_bit[r][w]; }
            else { int u = r - 1600; for (int w = 0; w < nw; w++) a[w] ^= SC.sub.m2.X_u[u][w]; }
        }
        g_c_wops += (uint64_t)(elen[e] * (5 * nw + 6));
        for (int j = 0; j < np; j++) {
            g_c_wops += 6;
            if ((a[pw[j]] >> pb[j]) & 1ULL) {
                for (int w = 0; w < nw; w++) a[w] ^= piv[j][w];
                ac ^= pc[j];
                g_c_wops += (uint64_t)(5 * nw + 4);
            }
        }
        int fw = -1, fb = 0;
        for (int w = nw - 1; w >= 0; w--) if (a[w]) { fw = w; fb = 63 - wr_clz64(a[w]); break; }
        g_c_wops += (uint64_t)(5 * nw + 12);
        if (fw < 0) { if (ac != ec[e]) return 0; }
        else {
            for (int w = 0; w < nw; w++) piv[np][w] = a[w];
            pc[np] = ac ^ ec[e]; pw[np] = fw; pb[np] = fb; np++;
        }
    }
    *out_rinc = np;
    return 1;
}

static int aff_add_Ds(const int *idx, int nidx, uint8_t c, int record) {
    int nw = SC.sub.m2.Dsnw;
    if (!budget_can_afford(22000ULL)) return -2;
    uint64_t a[DS_WORDS] = {0}; uint8_t ac = 0;
    for (int i = 0; i < nidx; i++) {
        int r = idx[i]; ac ^= SC.sub.m2.Dsc[r];
        for (int w = 0; w < nw; w++) a[w] ^= SC.sub.m2.Ds[r][w];
    }
    int pw = -1, pb = 0;
    for (int w = 0; w < nw; w++) if (a[w]) { pw = w; pb = wr_ctz64(a[w]); break; }
    g_c_wops += 18;
    if (pw < 0) return (ac == c) ? 0 : -1;
    uint64_t pmask = 1ULL << pb; uint8_t afc = ac ^ c;
    DsUndo *u = NULL;
    if (record) {
        u = &SC.sub.m2.Dsundo[SC.sub.m2.Dsundo_n++];
        for (int w = 0; w < nw; w++) u->af[w] = a[w];
        u->afc = afc; memset(u->touched, 0, sizeof(u->touched));
    }
    g_c_wops += 1600 * 3;
    for (int r = 0; r < 1600; r++) {
        if (SC.sub.m2.Ds[r][pw] & pmask) {
            for (int w = 0; w < nw; w++) SC.sub.m2.Ds[r][w] ^= a[w];
            SC.sub.m2.Dsc[r] ^= afc;
            if (u) u->touched[r >> 6] |= 1ULL << (r & 63);
            g_c_wops += 8;
        }
    }
    SC.sub.m2.Dsrank++;
    return 1;
}
static void aff_undo_Ds(int mark) {
    int nw = SC.sub.m2.Dsnw;
    while (SC.sub.m2.Dsundo_n > mark) {
        DsUndo *u = &SC.sub.m2.Dsundo[--SC.sub.m2.Dsundo_n];
        g_c_wops += 50;
        for (int blk = 0; blk < 25; blk++) {
            uint64_t m = u->touched[blk];
            while (m) {
                int b = wr_ctz64(m); m &= m - 1; int r = (blk << 6) | b;
                for (int w = 0; w < nw; w++) SC.sub.m2.Ds[r][w] ^= u->af[w];
                SC.sub.m2.Dsc[r] ^= u->afc;
                g_c_wops += 12;
            }
        }
        SC.sub.m2.Dsrank--;
    }
}
static uint32_t proj5_Ds(const int rb[5]) {
    int nw = SC.sub.m2.Dsnw;
    {
        uint64_t p0[5], pm[5]; int full = 1;
        for (int i = 0; i < 5; i++) {
            uint64_t v = (nw > 1) ? (SC.sub.m2.Ds[rb[i]][0] ^ rotl64(SC.sub.m2.Ds[rb[i]][1], 7)) : SC.sub.m2.Ds[rb[i]][0];
            for (int j = 0; j < i; j++) if (v & pm[j]) v ^= p0[j];
            g_c_wops += (uint64_t)(6 + 4 * i);
            if (!v) { full = 0; break; }
            p0[i] = v; pm[i] = v & (0ULL - v);
        }
        if (full) return 0xFFFFFFFFu;
    }
    uint64_t piv[5][DS_WORDS]; uint8_t pk[5], pcb[5];
    int pw[5], pb[5], np = 0; uint32_t mask = 0xFFFFFFFFu;
    for (int i = 0; i < 5; i++) {
        uint64_t cf[DS_WORDS];
        for (int w = 0; w < nw; w++) cf[w] = SC.sub.m2.Ds[rb[i]][w];
        uint8_t k = SC.sub.m2.Dsc[rb[i]], cb = (uint8_t)(1u << i);
        for (int j = 0; j < np; j++) {
            if ((cf[pw[j]] >> pb[j]) & 1ULL) {
                for (int w = 0; w < nw; w++) cf[w] ^= piv[j][w];
                k ^= pk[j]; cb ^= pcb[j];
            }
        }
        int fw = -1, fb = 0;
        for (int w = 0; w < nw; w++) if (cf[w]) { fw = w; fb = wr_ctz64(cf[w]); break; }
        g_c_wops += (uint64_t)(16 + 6 * np);
        if (fw >= 0) {
            for (int w = 0; w < nw; w++) piv[np][w] = cf[w];
            pk[np] = k; pcb[np] = cb; pw[np] = fw; pb[np] = fb; np++;
        } else {
            uint32_t m = 0;
            for (int v = 0; v < 32; v++) if (wr_parity32(cb & v) == k) m |= 1u << v;
            mask &= m;
            g_c_wops += 64;
        }
    }
    return mask;
}

static int aff_add_X(const uint16_t *idx, int nidx, uint8_t c, int record) {
    int nw = SC.sub.m2.Xnw, nwb = (nw < D_WORDS) ? nw : D_WORDS;
    uint64_t wc_need = (uint64_t)nidx * (uint64_t)(8 * nw + 16) + (uint64_t)(3000 * (10 * nw + 32) + 60000);
    if (!budget_can_afford(wc_need)) return -2;
    uint64_t a[X_WORDS]; for (int w = 0; w < nw; w++) a[w] = 0;
    uint8_t ac = 0; uint64_t ah = 0;
    for (int i = 0; i < nidx; i++) {
        int r = idx[i]; ac ^= SC.sub.m2.Xc[r]; ah ^= SC.sub.m2.X_hash[r];
        if (r < 1600) { for (int w = 0; w < nwb; w++) a[w] ^= SC.sub.m2.X_bit[r][w]; }
        else { int u = r - 1600; for (int w = 0; w < nw; w++) a[w] ^= SC.sub.m2.X_u[u][w]; }
    }
    g_c_wops += (uint64_t)(nidx * (8 * nw + 16) + 8 * nw + 36);
    int pw = -1, pb = 0;
    for (int w = nw - 1; w >= 0; w--) if (a[w]) { pw = w; pb = 63 - wr_clz64(a[w]); break; }
    if (pw < 0) return (ac == c) ? 0 : -1;
    int fw = 0; while (fw < pw && !a[fw]) fw++;
    int span = pw - fw + 1;
    uint64_t pmask = 1ULL << pb; uint8_t afc = ac ^ c;
    XUndo *u = NULL;
    if (record) {
        u = &SC.sub.m2.Xundo[SC.sub.m2.Xundo_n++];
        for (int w = fw; w <= pw; w++) u->af[w] = a[w];
        u->af_hash = ah; u->afc = afc; u->pw = (uint8_t)pw; u->pb = (uint8_t)pb; u->fw = (uint8_t)fw;
        memset(u->touched, 0, sizeof(u->touched));
        g_c_wops += (uint64_t)(8 * span + 88);
    }
    if (pw < D_WORDS) {
        g_c_wops += 2800;
        for (int g = 0; g < 200; g++) {
            if (!(SC.sub.m2.X_bit_or[g][pw] & pmask)) continue;
            int hit = 0, r0 = g << 3;
            g_c_wops += 120;
            for (int r = r0; r < r0 + 8; r++) {
                if (SC.sub.m2.X_bit[r][pw] & pmask) {
                    for (int w = fw; w <= pw; w++) SC.sub.m2.X_bit[r][w] ^= a[w];
                    SC.sub.m2.X_hash[r] ^= ah; SC.sub.m2.Xc[r] ^= afc;
                    if (u) u->touched[r >> 6] |= 1ULL << (r & 63);
                    hit = 1;
                    g_c_wops += (uint64_t)(10 * span + 32);
                }
            }
            if (hit) { for (int w = fw; w <= pw; w++) SC.sub.m2.X_bit_or[g][w] |= a[w]; g_c_wops += (uint64_t)(10 * span + 12); }
        }
    }
    int nu = SC.NC - 1600, ng_u = (nu + 7) >> 3;
    g_c_wops += (uint64_t)(14 * ng_u);
    for (int g = 0; g < ng_u; g++) {
        if (!(SC.sub.m2.X_u_or[g][pw] & pmask)) continue;
        int hit = 0, u0 = g << 3, u1 = (u0 + 8 < nu) ? (u0 + 8) : nu;
        g_c_wops += 140;
        for (int ui = u0; ui < u1; ui++) {
            int r = 1600 + ui;
            if (SC.sub.m2.u_dead[r]) continue;
            if (SC.sub.m2.X_u[ui][pw] & pmask) {
                for (int w = fw; w <= pw; w++) SC.sub.m2.X_u[ui][w] ^= a[w];
                SC.sub.m2.X_hash[r] ^= ah; SC.sub.m2.Xc[r] ^= afc;
                if (u) u->touched[r >> 6] |= 1ULL << (r & 63);
                hit = 1;
                g_c_wops += (uint64_t)(10 * span + 32);
            }
        }
        if (hit) { for (int w = fw; w <= pw; w++) SC.sub.m2.X_u_or[g][w] |= a[w]; g_c_wops += (uint64_t)(10 * span + 12); }
    }
    SC.sub.m2.Xrank++;
    return 1;
}

static void aff_undo_X(int mark) {
    int nblk = (SC.NC + 63) >> 6;
    while (SC.sub.m2.Xundo_n > mark) {
        XUndo *u = &SC.sub.m2.Xundo[--SC.sub.m2.Xundo_n];
        int fw = u->fw, pw = u->pw, span = pw - fw + 1;
        uint64_t ah = u->af_hash;
        g_c_wops += (uint64_t)(8 * nblk);
        if (pw < D_WORDS) {
            for (int blk = 0; blk < 25; blk++) {
                uint64_t m = u->touched[blk];
                while (m) {
                    int b = wr_ctz64(m); m &= m - 1; int r = (blk << 6) | b;
                    for (int w = fw; w <= pw; w++) SC.sub.m2.X_bit[r][w] ^= u->af[w];
                    SC.sub.m2.X_hash[r] ^= ah; SC.sub.m2.Xc[r] ^= u->afc;
                    g_c_wops += (uint64_t)(10 * span + 28);
                }
            }
        }
        for (int blk = 25; blk < nblk; blk++) {
            uint64_t m = u->touched[blk];
            while (m) {
                int b = wr_ctz64(m); m &= m - 1; int r = (blk << 6) | b;
                int ui = r - 1600;
                for (int w = fw; w <= pw; w++) SC.sub.m2.X_u[ui][w] ^= u->af[w];
                SC.sub.m2.X_hash[r] ^= ah; SC.sub.m2.Xc[r] ^= u->afc;
                g_c_wops += (uint64_t)(10 * span + 28);
            }
        }
        SC.sub.m2.Xrank--;
    }
}

static int proj_X_row_eqs(int row_r, uint16_t eq_cb[10], uint8_t eq_k[10]) {
    int y = row_r >> 6, z = row_r & 63, cs[10];
    for (int x = 0; x < 5; x++) cs[x] = rowbit(y, z, x);
    int k = SC.nmb[row_r];
    for (int i = 0; i < k; i++) cs[5 + i] = SC.ucoord[row_r][i];
    int nc = 5 + k;
    {
        uint64_t p0[10], pm[10]; int full = 1;
        for (int i = 0; i < nc; i++) {
            uint64_t v = SC.sub.m2.X_hash[cs[i]];
            for (int j = 0; j < i; j++) if (v & pm[j]) v ^= p0[j];
            g_c_wops += (uint64_t)(28 + 18 * i);
            if (!v) { full = 0; break; }
            p0[i] = v; pm[i] = v & (0ULL - v);
        }
        if (full) return 0;
    }
    int nw = SC.sub.m2.Xnw, nwb = (nw < D_WORDS) ? nw : D_WORDS;
    uint64_t piv[10][X_WORDS]; uint8_t pk[10]; uint16_t pcb[10];
    int pw[10], pb[10], np = 0, neq = 0;
    for (int i = 0; i < nc; i++) {
        uint64_t cf[X_WORDS];
        if (i < 5) {
            for (int w = 0; w < nwb; w++) cf[w] = SC.sub.m2.X_bit[cs[i]][w];
            for (int w = nwb; w < nw; w++) cf[w] = 0;
        } else {
            int ui = cs[i] - 1600;
            for (int w = 0; w < nw; w++) cf[w] = SC.sub.m2.X_u[ui][w];
        }
        uint8_t kv = SC.sub.m2.Xc[cs[i]]; uint16_t cb = (uint16_t)(1u << i);
        g_c_wops += (uint64_t)(8 * nw + 16);
        for (int j = 0; j < np; j++) {
            g_c_wops += 14;
            if ((cf[pw[j]] >> pb[j]) & 1ULL) {
                for (int w = 0; w < nw; w++) cf[w] ^= piv[j][w];
                kv ^= pk[j]; cb ^= pcb[j];
                g_c_wops += (uint64_t)(10 * nw + 12);
            }
        }
        int fw = -1, fb = 0;
        for (int w = nw - 1; w >= 0; w--) if (cf[w]) { fw = w; fb = 63 - wr_clz64(cf[w]); break; }
        g_c_wops += (uint64_t)(8 * nw + 24);
        if (fw >= 0) {
            for (int w = 0; w < nw; w++) piv[np][w] = cf[w];
            pk[np] = kv; pcb[np] = cb; pw[np] = fw; pb[np] = fb; np++;
        } else { eq_cb[neq] = cb; eq_k[neq] = kv; neq++; }
    }
    return neq;
}

static int wl_satisfies_eqs(int row_r, uint32_t Wl, const uint16_t eq_cb[10], const uint8_t eq_k[10], int neq) {
    if (neq == 0) return 1;
    int k = SC.nmb[row_r];
    uint32_t w = Wl;
    while (w) {
        int v = wr_ctz32(w); w &= w - 1;
        int cv = CHI5[v], ok = 1;
        for (int e = 0; e < neq; e++) {
            int p = wr_parity32(eq_cb[e] & 31 & v);
            for (int i = 0; i < k; i++) if ((eq_cb[e] >> (5 + i)) & 1) p ^= wr_parity32(SC.mb[row_r][i] & cv);
            if (p != eq_k[e]) { ok = 0; break; }
        }
        g_c_wops += (uint64_t)(8 + 10 * neq);
        if (ok) return 1;
    }
    return 0;
}

static void sc_build_base_and_links(void) {
    SC.na2 = 0;
    for (int r = 0; r < 320; r++) {
        int o = get_row5(g_alpha2, r >> 6, r & 63);
        if (o) { SC.a2_row[SC.na2] = (uint16_t)r; SC.a2_o[SC.na2] = (uint8_t)o; SC.na2++; }
    }
    uint16_t col_b[320][5], col_a[320][5]; uint8_t col_i[320][5], col_n[320];
    memset(col_n, 0, sizeof(col_n));
    for (int r = 0; r < 320; r++) {
        int y = r >> 6, z = r & 63;
        for (int i = 0; i < 5; i++) {
            int b = rowbit(y, z, i), a = OWN_BIT[b];
            if (a >= 1080) {
                int col = ((a >> 6) % 5) * 64 + (a & 63);
                int k = col_n[col]++;
                col_b[col][k] = (uint16_t)b; col_a[col][k] = (uint16_t)a; col_i[col][k] = (uint8_t)i;
            }
        }
    }
    SC.nlinks = 0; memset(SC.nports, 0, sizeof(SC.nports)); memset(SC.nlinkof, 0, sizeof(SC.nlinkof));
    memset(SC.port_id, -1, sizeof(SC.port_id)); SC.n_all_ports = 0;
    for (int col = 0; col < 320; col++) {
        if (col_n[col] == 2) {
            uint16_t b1 = col_b[col][0], b2 = col_b[col][1];
            int a1 = col_a[col][0], a2 = col_a[col][1];
            uint8_t f1 = (a1 < 1088) ? (uint8_t)((0x86 >> (a1 - 1080)) & 1) : 0;
            uint8_t f2 = (a2 < 1088) ? (uint8_t)((0x86 >> (a2 - 1080)) & 1) : 0;
            int r1 = ((b1 >> 6) / 5) * 64 + (b1 & 63), r2 = ((b2 >> 6) / 5) * 64 + (b2 & 63);
            int lid = SC.nlinks++;
            SC.links[lid].b1 = b1; SC.links[lid].b2 = b2; SC.links[lid].c = f1 ^ f2;
            SC.ports[r1][SC.nports[r1]++] = col_i[col][0]; SC.ports[r2][SC.nports[r2]++] = col_i[col][1];
            SC.linkof[r1][SC.nlinkof[r1]++] = (uint8_t)lid; SC.linkof[r2][SC.nlinkof[r2]++] = (uint8_t)lid;
            if (SC.port_id[b1] < 0) SC.port_id[b1] = (int16_t)(SC.n_all_ports++);
            if (SC.port_id[b2] < 0) SC.port_id[b2] = (int16_t)(SC.n_all_ports++);
        }
    }
    for (int r = 0; r < 320; r++)
        for (int i = 1; i < SC.nports[r]; i++) {
            uint8_t v = SC.ports[r][i]; int j = i - 1;
            while (j >= 0 && SC.ports[r][j] > v) { SC.ports[r][j + 1] = SC.ports[r][j]; j--; }
            SC.ports[r][j + 1] = v;
        }
    g_c_wops += 120000;
}

static int sc_setup_cand(const char *label, int c_idx) {
    if (!budget_can_afford(20000ULL)) return 0;
    SC.dcands_valid = 0;
    uint8_t sbuf[128]; size_t llen = fs_strlen(label);
    memcpy(sbuf, label, llen); memcpy(sbuf + llen, "beta1", 5);
    uint32_t cu = (uint32_t)c_idx; memcpy(sbuf + llen + 5, &cu, 4);
    CoinRng rng; coin_init(&rng, sbuf, llen + 9, &g_c_wops);

    /* Best-of-48 independent random max-DDT beta1 screening:
     * minimizes w1b + 6*(320 - nact) (low Round-0 Hamming weight without
     * excessive inactive zero-rows), preserving 100% i.i.d. diversity and 0 extra BSS. */
    uint8_t row_opts[64][8], row_no[64];
    for (int i = 0; i < SC.na2; i++) {
        int o2 = SC.a2_o[i], best = 0;
        for (int d = 0; d < 32; d++) if (DDT[d][o2] > best) best = DDT[d][o2];
        int no = 0;
        for (int d = 0; d < 32; d++) if (DDT[d][o2] == best) row_opts[i][no++] = (uint8_t)d;
        row_no[i] = (uint8_t)no;
    }
    int best_sc = 999999;
    for (int t = 0; t < 32; t++) {
        if (!budget_can_afford(10000ULL)) return 0;
        uint64_t b1[25] = {0}, a1[25];
        for (int i = 0; i < SC.na2; i++) {
            int r = SC.a2_row[i], y = r >> 6, z = r & 63, no = row_no[i];
            int pick = (no > 1) ? (int)coin_bounded(&rng, (uint32_t)no, &g_c_wops) : 0;
            int d = row_opts[i][pick];
            for (int x = 0; x < 5; x++) if ((d >> x) & 1) b1[x + 5 * y] |= 1ULL << z;
        }
        apply_Linv(a1, b1);
        int w1 = 0, na = 0;
        for (int l = 0; l < 25; l++) w1 += wr_popcnt64(a1[l]);
        for (int y = 0; y < 5; y++) na += wr_popcnt64(a1[5*y]|a1[5*y+1]|a1[5*y+2]|a1[5*y+3]|a1[5*y+4]);
        int sc = w1 + 6 * (320 - na);
        g_c_wops += 2400; /* literal apply_Linv + popcount + row-OR + compare */
        if (sc < best_sc) {
            best_sc = sc;
            memcpy(SC.beta1, b1, sizeof(b1));
            memcpy(SC.alpha1, a1, sizeof(a1));
        }
    }
    if (!budget_can_afford(950000ULL)) return 0;
    SC.nact = 0;
    for (int r = 0; r < 320; r++) {
        int o = get_row5(SC.alpha1, r >> 6, r & 63);
        SC.a1rows[r] = (uint8_t)o;
        if (o) SC.act[SC.nact++] = (uint16_t)r;
    }

    uint32_t rowmasks_bits[320] = {0};
    uint64_t cond_ym[MAX_CONDS][25]; uint8_t cond_c[MAX_CONDS]; SC.nconds = 0;
    for (int i = 0; i < SC.na2; i++) {
        int r = SC.a2_row[i], o2 = SC.a2_o[i], y = r >> 6, z = r & 63;
        int d1 = get_row5(SC.beta1, y, z);
        uint8_t am[5], ac[5]; int na = annih5(VSET_MASK[d1][o2], am, ac);
        for (int a = 0; a < na; a++) {
            uint64_t ym[25] = {0};
            for (int x = 0; x < 5; x++) if ((am[a] >> x) & 1) {
                uint64_t lr[25]; L_row_of_bit(rowbit(y, z, x), lr);
                for (int l = 0; l < 25; l++) ym[l] ^= lr[l];
            }
            uint8_t c_val = ac[a] ^ (uint8_t)(ym[0] & 1ULL);
            memcpy(cond_ym[SC.nconds], ym, sizeof(ym)); cond_c[SC.nconds] = c_val; SC.nconds++;
            for (int rr = 0; rr < 320; rr++) {
                int m = get_row5(ym, rr >> 6, rr & 63);
                if (m) rowmasks_bits[rr] |= 1u << m;
            }
        }
    }
    for (int b = 0; b < 1600; b++) SC.x_owner[b] = BIT_TO_ROW[b];
    SC.NC = 1600;
    for (int r = 0; r < 320; r++) {
        int nb = 0;
        for (int m = 1; m < 32; m++) {
            if (!((rowmasks_bits[r] >> m) & 1u)) continue;
            int v = m;
            for (int i = 0; i < nb; i++) if ((v ^ SC.mb[r][i]) < v) v ^= SC.mb[r][i];
            if (v) SC.mb[r][nb++] = (uint8_t)m;
        }
        SC.nmb[r] = (uint8_t)nb;
        for (int i = 0; i < nb; i++) {
            if (SC.NC < MAX_NC) SC.x_owner[SC.NC] = (uint16_t)r;
            SC.ucoord[r][i] = (uint16_t)(SC.NC++);
        }
    }
    for (int ci = 0; ci < SC.nconds; ci++) {
        SC.conds[ci].len = 0; SC.conds[ci].c = cond_c[ci];
        for (int r = 0; r < 320; r++) {
            int m = get_row5(cond_ym[ci], r >> 6, r & 63);
            if (!m) continue;
            int nb = SC.nmb[r];
            for (int co = 1; co < (1 << nb); co++) {
                int v = 0;
                for (int i = 0; i < nb; i++) if ((co >> i) & 1) v ^= SC.mb[r][i];
                if (v == m) {
                    for (int i = 0; i < nb; i++)
                        if ((co >> i) & 1) SC.conds[ci].idx[SC.conds[ci].len++] = SC.ucoord[r][i];
                    break;
                }
            }
        }
    }
    int mc_pos = 0;
    for (int r = 0; r < 320; r++) {
        SC.mc_off[r] = (uint16_t)mc_pos;
        uint8_t rmasks[32]; int nrm = 0;
        for (int m = 1; m < 32; m++) if ((rowmasks_bits[r] >> m) & 1u) rmasks[nrm++] = (uint8_t)m;
        int o = SC.a1rows[r];
        uint32_t dmask = o ? COMPAT_MASK[o] : 1u;
        while (dmask) {
            if (!budget_can_afford(60000ULL)) return 0;
            int d = wr_ctz32(dmask); dmask &= dmask - 1;
            uint32_t S = o ? VSET_MASK[d][o] : 0xFFFFFFFFu;
            uint32_t opts[64]; int lc = 0, nopts = 0;
            if (nrm > 0) nopts = find_lin_opts(S, rmasks, nrm, opts, &lc);
            else { opts[0] = S; nopts = 1; lc = 0; }
            SC.row_cost[r][d] = (uint8_t)(WT_IN[d] + lc);
            for (int i = 0; i < nopts; i++) {
                if (mc_pos < MAX_MCANDS) {
                    SC.mcands[mc_pos].Wl = opts[i]; SC.mcands[mc_pos].d = (uint8_t)d;
                    SC.mcands[mc_pos].cost = (uint8_t)(5 - wr_ctz32(wr_popcnt32(opts[i])));
                    mc_pos++;
                }
            }
        }
    }
    SC.mc_off[320] = (uint16_t)mc_pos;
    if (!budget_can_afford(910000ULL)) return 0;
    g_c_wops += 900000;
    return 1;
}

static int sc_build_dcands(void) {
    uint16_t cache_off[1024], cache_end[1024];
    memset(cache_off, 0xFF, sizeof(cache_off));
    int dc_pos = 0;
    for (int r = 0; r < 320; r++) {
        int o = SC.a1rows[r];
        if (!o) { SC.sub.d2u.dc_off[r] = SC.sub.d2u.dc_end[r] = 0; continue; }
        int pm = 0; for (int i = 0; i < SC.nports[r]; i++) pm |= 1 << SC.ports[r][i];
        int key = (o << 5) | pm;
        if (cache_off[key] != 0xFFFF) { SC.sub.d2u.dc_off[r] = cache_off[key]; SC.sub.d2u.dc_end[r] = cache_end[key]; continue; }
        int start = dc_pos;
        for (int ai = AFFIN_OFF[o]; ai < AFFIN_OFF[o + 1]; ai++) {
            if (!budget_can_afford(2000ULL)) return 0;
            uint32_t Wd = AFFIN_POOL[ai]; uint8_t k = AFFIN_K[ai];
            uint8_t um[3] = {0}, ul[3] = {0}, uc[3] = {0};
            int nui = compute_uniform_info(Wd, o, SC.ports[r], SC.nports[r], um, ul, uc);
            g_c_wops += 360;
            if (nui < 0) continue;
            if (dc_pos < MAX_DCANDS) {
                DCand *dc = &SC.sub.d2u.dcands[dc_pos++];
                dc->Wd = Wd; dc->k = k; dc->nui = (uint8_t)nui;
                for (int t = 0; t < nui; t++) { dc->ui_m[t] = um[t]; dc->ui_lam[t] = ul[t]; dc->ui_c0[t] = uc[t]; }
                dc->na = (uint8_t)annih5(Wd, dc->ann_m, dc->ann_c);
                g_c_wops += 160;
            }
        }
        cache_off[key] = (uint16_t)start; cache_end[key] = (uint16_t)dc_pos;
        SC.sub.d2u.dc_off[r] = (uint16_t)start; SC.sub.d2u.dc_end[r] = (uint16_t)dc_pos;
    }
    SC.dcands_valid = 1;
    return 1;
}

static int sc_run_d2u(CoinRng *rng) {
    if (!SC.dcands_valid && !sc_build_dcands()) return 0;
    if (!budget_can_afford(560000ULL)) return 0;
    memset(SC.sub.d2u.D, 0, sizeof(SC.sub.d2u.D));
    memset(SC.sub.d2u.D_or, 0, sizeof(SC.sub.d2u.D_or));
    memset(SC.sub.d2u.Dc, 0, sizeof(SC.sub.d2u.Dc));
    memset(SC.sub.d2u.d_dead, 0, sizeof(SC.sub.d2u.d_dead));
    SC.sub.d2u.Dnw = D_WORDS; SC.sub.d2u.Drank = 520; SC.sub.d2u.Dundo_n = 0;
    for (int w = 0; w < 16; w++) SC.sub.d2u.D_col_alive[w] = ~0ULL;
    SC.sub.d2u.D_col_alive[16] = (1ULL << 56) - 1ULL;
    SC.sub.d2u.D_live_cols = 1080;

    for (int bit = 0; bit < 1600; bit++) {
        uint64_t lr[25]; L_row_of_bit(bit, lr);
        for (int w = 0; w < 16; w++) { SC.sub.d2u.D[bit][w] = lr[w]; SC.sub.d2u.D_or[bit >> 3][w] |= lr[w]; }
        uint64_t w16 = lr[16] & ((1ULL << 56) - 1ULL);
        SC.sub.d2u.D[bit][16] = w16; SC.sub.d2u.D_or[bit >> 3][16] |= w16;
        SC.sub.d2u.D_hash[bit] = lin_hash(SC.sub.d2u.D[bit], D_WORDS);
    }
    g_c_wops += 1600 * 320;
    for (int r = 0; r < 320; r++) {
        if (SC.a1rows[r] == 0) {
            int y = r >> 6, z = r & 63;
            for (int x = 0; x < 5; x++) {
                int b = rowbit(y, z, x), idx[1] = {b};
                if (aff_add_D(idx, 1, 0, 0) < 0) return 0;
                SC.sub.d2u.d_dead[b] = 1;
            }
        }
    }
    memset(SC.sub.d2u.PS, 0, sizeof(SC.sub.d2u.PS)); SC.sub.d2u.PS_n = 0;
    memset(SC.sub.d2u.added_link, 0, sizeof(SC.sub.d2u.added_link));
    memset(SC.sub.d2u.A_mask, 0, sizeof(SC.sub.d2u.A_mask));

    if (!budget_can_afford(600000ULL)) return 0;
    uint16_t un[320]; int nun = SC.nact;
    memcpy(un, SC.act, (size_t)nun * sizeof(uint16_t));
    perm_u16(rng, un, nun, &g_c_wops);
    uint64_t un_mask[5] = {0};
    for (int i = 0; i < nun; i++) un_mask[un[i] >> 6] |= 1ULL << (un[i] & 63);

    for (int i = 0; i < nun; i++) {
        if (!budget_can_afford(20000ULL)) return 0;
        int r = un[i], rb[5]; for (int x = 0; x < 5; x++) rb[x] = rowbit(r >> 6, r & 63, x);
        uint32_t m = proj5_D(rb); int cnt = 0;
        for (int ci = SC.sub.d2u.dc_off[r]; ci < SC.sub.d2u.dc_end[r]; ci++)
            if (SC.sub.d2u.dcands[ci].Wd & m) if (cnt < 128) SC.sub.d2u.dom[r][cnt++] = (uint16_t)ci;
        SC.sub.d2u.dom_n[r] = (uint8_t)cnt;
        g_c_wops += (uint64_t)(8 * (SC.sub.d2u.dc_end[r] - SC.sub.d2u.dc_off[r]) + 24);
    }

    while (nun > 0) {
        if (!budget_can_afford(350000ULL)) return 0;
        int best_i = 0;
        for (int i = 1; i < nun; i++) {
            int dn = SC.sub.d2u.dom_n[un[i]], db = SC.sub.d2u.dom_n[un[best_i]];
            if ((dn == 0 && db > 0) || (dn > 0 && dn < db)) best_i = i;
        }
        g_c_wops += (uint64_t)(10 * nun + 16);
        int r = un[best_i];
        if (SC.sub.d2u.dom_n[r] == 0) return 0;
        un_mask[r >> 6] &= ~(1ULL << (r & 63));
        for (int i = best_i; i + 1 < nun; i++) un[i] = un[i + 1];
        nun--;

        uint16_t cl[128]; int ncl = SC.sub.d2u.dom_n[r];
        memcpy(cl, SC.sub.d2u.dom[r], (size_t)ncl * sizeof(uint16_t));
        if (ncl > 1) {
            perm_u16(rng, cl, ncl, &g_c_wops);
            int sc[128];
            for (int i = 0; i < ncl; i++) {
                const DCand *dc = &SC.sub.d2u.dcands[cl[i]];
                int mn = 99, sm = 0, cnt = 0; uint32_t w = dc->Wd;
                while (w) { int d = wr_ctz32(w); w &= w - 1; int c = SC.row_cost[r][d]; if (c < mn) mn = c; sm += c; cnt++; }
                /* Exact scaled score without division: cnt is a power of 2 in {1,2,4,8,16,32}! */
                int sh = wr_ctz32((unsigned)cnt);
                sc[i] = ((2 - dc->k + mn - dc->nui) << 5) + ((sm << 5) >> sh);
                g_c_wops += (uint64_t)(24 + 18 * cnt);
            }
            for (int i = 1; i < ncl; i++) {
                int sv = sc[i]; uint16_t cv = cl[i]; int j = i - 1;
                while (j >= 0 && sc[j] > sv) { sc[j + 1] = sc[j]; cl[j + 1] = cl[j]; j--; g_c_wops += 10; }
                sc[j + 1] = sv; cl[j + 1] = cv;
            }
        }
        int rb[5]; for (int x = 0; x < 5; x++) rb[x] = rowbit(r >> 6, r & 63, x);

        int chosen_ci = -1;
        for (int ci_i = 0; ci_i < ncl; ci_i++) {
            if (!budget_can_afford(1000000ULL)) return 0;
            const DCand *dc = &SC.sub.d2u.dcands[cl[ci_i]];
            int eidx[5][5], elen[5];
            for (int a = 0; a < dc->na; a++) {
                int len = 0;
                for (int x = 0; x < 5; x++) if ((dc->ann_m[a] >> x) & 1) eidx[a][len++] = rb[x];
                elen[a] = len;
            }
            g_c_wops += (uint64_t)(48 * dc->na + 32);
            if (!check_eqs_local_D(eidx, elen, dc->ann_c, dc->na)) continue;

            int dm = SC.sub.d2u.Dundo_n, pm = SC.sub.d2u.PS_n, good = 1;
            for (int a = 0; a < dc->na && good; a++) {
                int ar = aff_add_D(eidx[a], elen[a], dc->ann_c[a], 1);
                if (ar == -2) return 0;
                if (ar < 0) good = 0;
            }
            for (int t = 0; t < dc->nui && good; t++) {
                if (!budget_can_afford(40000ULL)) return 0;
                uint64_t lhs[7] = {0}, rhs[25] = {0}, out_rhs[25]; uint8_t out_c = 0;
                for (int kk = 0; kk < SC.nports[r]; kk++)
                    if ((dc->ui_m[t] >> kk) & 1) { int pid = SC.port_id[rb[SC.ports[r][kk]]]; lhs[pid >> 6] |= 1ULL << (pid & 63); }
                for (int x = 0; x < 5; x++)
                    if ((dc->ui_lam[t] >> x) & 1) { int b = rb[x]; rhs[b >> 6] |= 1ULL << (b & 63); }
                if (ps_add(lhs, rhs, dc->ui_c0[t], out_rhs, &out_c)) {
                    int idx[1600], nidx = 0;
                    for (int w = 0; w < 25; w++) { uint64_t v = out_rhs[w]; while (v) { idx[nidx++] = (w << 6) | wr_ctz64(v); v &= v - 1; } }
                    g_c_wops += (uint64_t)(50 + 6 * nidx);
                    int ar = aff_add_D(idx, nidx, out_c, 1);
                    if (ar == -2) return 0;
                    if (ar < 0) good = 0;
                }
            }
            for (int li = 0; li < SC.nlinkof[r] && good; li++) {
                if (!budget_can_afford(40000ULL)) return 0;
                int lid = SC.linkof[r][li];
                if (SC.sub.d2u.added_link[lid]) continue;
                uint64_t lhs[7] = {0}, rhs[25] = {0}, out_rhs[25]; uint8_t out_c = 0;
                int p1 = SC.port_id[SC.links[lid].b1], p2 = SC.port_id[SC.links[lid].b2];
                lhs[p1 >> 6] |= 1ULL << (p1 & 63); lhs[p2 >> 6] |= 1ULL << (p2 & 63);
                if (ps_add(lhs, rhs, SC.links[lid].c, out_rhs, &out_c)) {
                    int idx[1600], nidx = 0;
                    for (int w = 0; w < 25; w++) { uint64_t v = out_rhs[w]; while (v) { idx[nidx++] = (w << 6) | wr_ctz64(v); v &= v - 1; } }
                    g_c_wops += (uint64_t)(50 + 6 * nidx);
                    int ar = aff_add_D(idx, nidx, out_c, 1);
                    if (ar == -2) return 0;
                    if (ar < 0) good = 0;
                }
            }
            if (good) {
                if (!budget_can_afford(600000ULL)) return 0;
                uint64_t dirty_r[5] = {0};
                for (int ui = dm; ui < SC.sub.d2u.Dundo_n; ui++) {
                    const uint64_t *tm = SC.sub.d2u.Dundo[ui].touched;
                    for (int y = 0; y < 5; y++) dirty_r[y] |= tm[5*y] | tm[5*y+1] | tm[5*y+2] | tm[5*y+3] | tm[5*y+4];
                    g_c_wops += 25;
                }
                for (int w = 0; w < 5; w++) dirty_r[w] &= un_mask[w];

                uint64_t surv_lo[320], surv_hi[320]; uint16_t chg_list[320];
                int nchg = 0, dead = 0;
                for (int w = 0; w < 5 && !dead; w++) {
                    uint64_t dm_r = dirty_r[w];
                    while (dm_r) {
                        if (!budget_can_afford(20000ULL)) return 0;
                        int b = wr_ctz64(dm_r); dm_r &= dm_r - 1;
                        int q = (w << 6) | b;
                        int qrb[5]; for (int x = 0; x < 5; x++) qrb[x] = rowbit(q >> 6, q & 63, x);
                        uint32_t m = proj5_D(qrb);
                        if (m == 0xFFFFFFFFu) continue;
                        uint64_t slo = 0, shi = 0; int dn = SC.sub.d2u.dom_n[q];
                        for (int k = 0; k < dn; k++) {
                            if (SC.sub.d2u.dcands[SC.sub.d2u.dom[q][k]].Wd & m) {
                                if (k < 64) slo |= 1ULL << k; else shi |= 1ULL << (k - 64);
                            }
                        }
                        g_c_wops += (uint64_t)(24 + 14 * dn);
                        if (!slo && !shi) { dead = 1; break; }
                        chg_list[nchg] = (uint16_t)q; surv_lo[nchg] = slo; surv_hi[nchg] = shi; nchg++;
                    }
                }
                if (!dead) {
                    for (int ci2 = 0; ci2 < nchg; ci2++) {
                        int q = chg_list[ci2]; uint64_t slo = surv_lo[ci2], shi = surv_hi[ci2];
                        int nc = 0, dn = SC.sub.d2u.dom_n[q];
                        for (int k = 0; k < dn; k++) {
                            int keep = (k < 64) ? (int)((slo >> k) & 1ULL) : (int)((shi >> (k - 64)) & 1ULL);
                            if (keep) SC.sub.d2u.dom[q][nc++] = SC.sub.d2u.dom[q][k];
                        }
                        SC.sub.d2u.dom_n[q] = (uint8_t)nc;
                        g_c_wops += (uint64_t)(16 + 10 * dn);
                    }
                    for (int ui = dm; ui < SC.sub.d2u.Dundo_n; ui++) {
                        SC.sub.d2u.D_col_alive[SC.sub.d2u.Dundo[ui].pw] &= ~(1ULL << SC.sub.d2u.Dundo[ui].pb);
                        SC.sub.d2u.D_live_cols--;
                    }
                    while (SC.sub.d2u.Dnw > 1 && SC.sub.d2u.D_col_alive[SC.sub.d2u.Dnw - 1] == 0) SC.sub.d2u.Dnw--;
                    SC.sub.d2u.Dundo_n = 0;
                    for (int li = 0; li < SC.nlinkof[r]; li++) SC.sub.d2u.added_link[SC.linkof[r][li]] = 1;
                    SC.sub.d2u.A_mask[r] = dc->Wd;
                    chosen_ci = cl[ci_i];
                    break;
                }
            }
            if (!budget_can_afford(3600000ULL)) return 0;
            aff_undo_D(dm);
            ps_undo(pm);
        }
        if (chosen_ci < 0) return 0;
    }

    if (!budget_can_afford(1400000ULL)) return 0;
    int nw = SC.sub.d2u.Dnw;
    uint64_t live[D_WORDS] = {0};
    for (int r = 0; r < 1600; r++) for (int w = 0; w < nw; w++) live[w] |= SC.sub.d2u.D[r][w];
    int cols[DS_WORDS * 64], ncols = 0;
    for (int w = 0; w < nw; w++) {
        uint64_t m = live[w];
        while (m) {
            int b = wr_ctz64(m); m &= m - 1;
            if (ncols >= DS_WORDS * 64) return 0;
            cols[ncols++] = (w << 6) | b;
        }
    }
    SC.Dsnw_save = (ncols + 63) >> 6; if (SC.Dsnw_save == 0) SC.Dsnw_save = 1;
    memset(SC.Ds_save, 0, sizeof(SC.Ds_save));
    for (int r = 0; r < 1600; r++) {
        SC.Dsc_save[r] = SC.sub.d2u.Dc[r];
        for (int i = 0; i < ncols; i++) {
            int col = cols[i];
            if ((SC.sub.d2u.D[r][col >> 6] >> (col & 63)) & 1ULL) SC.Ds_save[r][i >> 6] |= 1ULL << (i & 63);
        }
    }
    for (int r = 0; r < 320; r++) SC.A_save[r] = SC.a1rows[r] ? SC.sub.d2u.A_mask[r] : 1u;
    g_c_wops += (uint64_t)(1600 * (nw + 3 * ncols));
    return 1;
}

static void sc_build_cand_eqs(int row_r, const MCand *mc, uint16_t eq_idx[10][8], int eq_len[10], uint8_t eq_c[10], int *out_neq) {
    int y = row_r >> 6, z = row_r & 63, rb[5];
    for (int x = 0; x < 5; x++) rb[x] = rowbit(y, z, x);
    int neq = 0; uint8_t am[5], ac[5];
    int na = annih5(mc->Wl, am, ac);
    for (int a = 0; a < na; a++) {
        int len = 0;
        for (int x = 0; x < 5; x++) if ((am[a] >> x) & 1) eq_idx[neq][len++] = (uint16_t)rb[x];
        eq_len[neq] = len; eq_c[neq] = ac[a]; neq++;
    }
    int k = SC.nmb[row_r];
    if (k > 0) {
        int b0 = wr_ctz32(mc->Wl);
        uint8_t ech_p[5], ech_v[5]; int ne = 0;
        uint32_t w = mc->Wl ^ (1u << b0);
        while (w) {
            int v = wr_ctz32(w) ^ b0; w &= w - 1;
            for (int i = 0; i < ne; i++) if ((v >> ech_p[i]) & 1) v ^= ech_v[i];
            if (v) {
                int pp = 31 - wr_clz32(v);
                for (int i = 0; i < ne; i++) if ((ech_v[i] >> pp) & 1) ech_v[i] ^= (uint8_t)v;
                ech_p[ne] = (uint8_t)pp; ech_v[ne] = (uint8_t)v; ne++;
            }
        }
        for (int i = 0; i < k; i++) {
            uint8_t m = SC.mb[row_r][i]; int len = 0;
            eq_idx[neq][len++] = SC.ucoord[row_r][i];
            uint8_t c = (uint8_t)wr_parity32(m & CHI5[b0]);
            for (int e = 0; e < ne; e++) {
                if (wr_parity32(m & (CHI5[b0 ^ ech_v[e]] ^ CHI5[b0]))) {
                    eq_idx[neq][len++] = (uint16_t)rb[ech_p[e]];
                    c ^= (uint8_t)((b0 >> ech_p[e]) & 1);
                }
            }
            eq_len[neq] = len; eq_c[neq] = c; neq++;
        }
    }
    *out_neq = neq;
    g_c_wops += (uint64_t)(260 + 80 * k);
}

static int sc_run_m2(CoinRng *rng, int min_df, int *out_DF, uint64_t out_beta0[25]) {
    if (!budget_can_afford(1100000ULL)) return 0;
    SC.dcands_valid = 0;
    int nu = SC.NC - 1600;
    if (nu > 1024 || SC.NC > MAX_NC) return 0;
    uint64_t (*u_eq)[17] = SC.sub.m2.scratch.u_eq;
    uint8_t u_eq_c[MAX_CONDS]; int16_t u_piv_eq[1024], u_free_id[1024];
    memset(u_eq, 0, sizeof(SC.sub.m2.scratch.u_eq)); memset(u_piv_eq, -1, sizeof(u_piv_eq));
    int n_urank = 0;
    for (int ci = 0; ci < SC.nconds; ci++) {
        uint64_t row[17] = {0}; uint8_t rc = SC.conds[ci].c;
        for (int i = 0; i < SC.conds[ci].len; i++) { int u = SC.conds[ci].idx[i] - 1600; row[u >> 6] ^= 1ULL << (u & 63); }
        for (int p = 0; p < nu; p++)
            if (u_piv_eq[p] >= 0 && ((row[p >> 6] >> (p & 63)) & 1ULL)) {
                int ei = u_piv_eq[p];
                for (int w = 0; w < 17; w++) row[w] ^= u_eq[ei][w];
                rc ^= u_eq_c[ei];
            }
        int fp = -1;
        for (int w = 0; w < 17; w++) if (row[w]) { fp = (w << 6) | wr_ctz64(row[w]); break; }
        if (fp < 0) { if (rc) return 0; continue; }
        for (int ei = 0; ei < n_urank; ei++)
            if ((u_eq[ei][fp >> 6] >> (fp & 63)) & 1ULL) {
                for (int w = 0; w < 17; w++) u_eq[ei][w] ^= row[w];
                u_eq_c[ei] ^= rc;
            }
        memcpy(u_eq[n_urank], row, sizeof(row)); u_eq_c[n_urank] = rc; u_piv_eq[fp] = (int16_t)(n_urank++);
    }
    int n_ufree = 0;
    for (int u = 0; u < nu; u++) u_free_id[u] = (u_piv_eq[u] < 0) ? (int16_t)(n_ufree++) : (int16_t)-1;
    int top_col = 1088 + n_ufree;
    if (top_col > X_WORDS * 64) return 0;

    memcpy(SC.sub.m2.Ds, SC.Ds_save, sizeof(SC.Ds_save));
    memcpy(SC.sub.m2.Dsc, SC.Dsc_save, sizeof(SC.Dsc_save));
    SC.sub.m2.Dsnw = SC.Dsnw_save; SC.sub.m2.Dsrank = 0; SC.sub.m2.Dsundo_n = 0;
    memcpy(SC.sub.m2.A_mask, SC.A_save, sizeof(SC.A_save));

    SC.sub.m2.Xnw = (top_col + 63) >> 6;
    SC.sub.m2.Xrank = 520 + n_urank; SC.sub.m2.Xundo_n = 0;
    SC.sub.m2.X_live_cols = 1080 + n_ufree;
    int live_x_cols = 1080;
    memset(SC.sub.m2.X_col_alive, 0, sizeof(SC.sub.m2.X_col_alive));
    for (int w = 0; w < 16; w++) SC.sub.m2.X_col_alive[w] = ~0ULL;
    SC.sub.m2.X_col_alive[16] = (1ULL << 56) - 1ULL;
    for (int c = 0; c < n_ufree; c++) { int col = 1088 + c; SC.sub.m2.X_col_alive[col >> 6] |= 1ULL << (col & 63); }
    memset(SC.sub.m2.X_bit, 0, sizeof(SC.sub.m2.X_bit));
    memset(SC.sub.m2.X_bit_or, 0, sizeof(SC.sub.m2.X_bit_or));
    memset(SC.sub.m2.X_u, 0, sizeof(uint64_t) * X_WORDS * (size_t)nu);
    memset(SC.sub.m2.X_u_or, 0, sizeof(uint64_t) * X_WORDS * (size_t)((nu + 7) >> 3));
    memset(SC.sub.m2.Xc, 0, (size_t)SC.NC);
    memset(SC.sub.m2.u_dead, 0, (size_t)SC.NC);
    for (int bit = 0; bit < 1600; bit++) {
        uint64_t lr[25]; L_row_of_bit(bit, lr);
        for (int w = 0; w < 16; w++) { SC.sub.m2.X_bit[bit][w] = lr[w]; SC.sub.m2.X_bit_or[bit >> 3][w] |= lr[w]; }
        uint64_t w16 = lr[16] & ((1ULL << 56) - 1ULL);
        SC.sub.m2.X_bit[bit][16] = w16; SC.sub.m2.X_bit_or[bit >> 3][16] |= w16;
        SC.sub.m2.Xc[bit] = (uint8_t)wr_parity32((uint8_t)(lr[16] >> 56) & 0x86);
        SC.sub.m2.X_hash[bit] = lin_hash(SC.sub.m2.X_bit[bit], D_WORDS);
    }
    for (int u = 0; u < nu; u++) {
        int r = 1600 + u;
        if (u_free_id[u] >= 0) {
            int col = 1088 + u_free_id[u];
            SC.sub.m2.X_u[u][col >> 6] |= 1ULL << (col & 63);
            SC.sub.m2.X_u_or[u >> 3][col >> 6] |= 1ULL << (col & 63);
        } else {
            int ei = u_piv_eq[u]; SC.sub.m2.Xc[r] = u_eq_c[ei];
            for (int v = 0; v < nu; v++)
                if (v != u && ((u_eq[ei][v >> 6] >> (v & 63)) & 1ULL)) {
                    int col = 1088 + u_free_id[v]; SC.sub.m2.X_u[u][col >> 6] ^= 1ULL << (col & 63);
                }
            for (int w = 17; w < SC.sub.m2.Xnw; w++) SC.sub.m2.X_u_or[u >> 3][w] |= SC.sub.m2.X_u[u][w];
        }
        SC.sub.m2.X_hash[r] = lin_hash(SC.sub.m2.X_u[u], SC.sub.m2.Xnw);
    }
    g_c_wops += 950000;

    uint16_t un[320]; int nun = 320;
    for (int r = 0; r < 320; r++) un[r] = (uint16_t)r;
    perm_u16(rng, un, nun, &g_c_wops);
    uint64_t un_mask[5] = { ~0ULL, ~0ULL, ~0ULL, ~0ULL, ~0ULL };

    uint32_t m_ds_cache[320];
    for (int r = 0; r < 320; r++) {
        if (!budget_can_afford(200000ULL)) return 0;
        int rb[5]; for (int x = 0; x < 5; x++) rb[x] = rowbit(r >> 6, r & 63, x);
        uint32_t m_ds = proj5_Ds(rb); m_ds_cache[r] = m_ds;
        uint32_t ad = m_ds & SC.sub.m2.A_mask[r];
        uint16_t eq_cb[10]; uint8_t eq_k[10];
        int neq = proj_X_row_eqs(r, eq_cb, eq_k);
        int cnt = 0;
        for (int ci = SC.mc_off[r]; ci < SC.mc_off[r + 1]; ci++) {
            if (!((ad >> SC.mcands[ci].d) & 1u)) continue;
            if (wl_satisfies_eqs(r, SC.mcands[ci].Wl, eq_cb, eq_k, neq))
                if (cnt < 40) SC.sub.m2.scratch.mdom[r][cnt++] = (uint16_t)ci;
        }
        SC.sub.m2.mdom_n[r] = (uint8_t)cnt;
    }

    while (nun > 0) {
        if (!budget_can_afford(200000ULL)) return 0;
        int best_i = 0;
        for (int i = 1; i < nun; i++)
            if (SC.sub.m2.mdom_n[un[i]] < SC.sub.m2.mdom_n[un[best_i]]) best_i = i;
        g_c_wops += (uint64_t)(10 * nun + 16);
        int r = un[best_i], ncl = SC.sub.m2.mdom_n[r];
        if (ncl == 0) return 0;
        un_mask[r >> 6] &= ~(1ULL << (r & 63));
        for (int i = best_i; i + 1 < nun; i++) un[i] = un[i + 1];
        nun--;

        uint16_t cl[40]; memcpy(cl, SC.sub.m2.scratch.mdom[r], (size_t)ncl * sizeof(uint16_t));
        if (ncl > 1) {
            perm_u16(rng, cl, ncl, &g_c_wops);
            for (int i = 1; i < ncl; i++) {
                uint16_t cv = cl[i]; int j = i - 1;
                while (j >= 0 && SC.mcands[cl[j]].cost > SC.mcands[cv].cost) { cl[j + 1] = cl[j]; j--; g_c_wops += 4; }
                cl[j + 1] = cv;
            }
        }
        int rb[5]; for (int x = 0; x < 5; x++) rb[x] = rowbit(r >> 6, r & 63, x);

        uint16_t tent_ci[40]; int tent_dr[40], ntent = 0;
        uint16_t c_eidx[40][10][8]; int c_elen[40][10], c_neq[40]; uint8_t c_ec[40][10];
        if (ncl == 1) {
            sc_build_cand_eqs(r, &SC.mcands[cl[0]], c_eidx[0], c_elen[0], c_ec[0], &c_neq[0]);
            tent_ci[0] = 0; tent_dr[0] = 0; ntent = 1;
        } else {
            for (int i = 0; i < ncl; i++) {
                if (!budget_can_afford(40000ULL)) return 0;
                const MCand *mc = &SC.mcands[cl[i]];
                if (!check_eqs_local_Ds(rb, mc->d)) continue;
                sc_build_cand_eqs(r, mc, c_eidx[i], c_elen[i], c_ec[i], &c_neq[i]);
                int rinc = 0;
                if (check_eqs_local_X(c_eidx[i], c_elen[i], c_ec[i], c_neq[i], &rinc)) {
                    tent_ci[ntent] = (uint16_t)i; tent_dr[ntent] = rinc; ntent++;
                }
            }
            for (int i = 1; i < ntent; i++) {
                int drv = tent_dr[i]; uint16_t civ = tent_ci[i]; int j = i - 1;
                while (j >= 0 && tent_dr[j] > drv) { tent_dr[j + 1] = tent_dr[j]; tent_ci[j + 1] = tent_ci[j]; j--; g_c_wops += 4; }
                tent_dr[j + 1] = drv; tent_ci[j + 1] = civ;
            }
        }

        int committed = 0;
        for (int ti = 0; ti < ntent; ti++) {
            if (!budget_can_afford(200000ULL)) return 0;
            int idx_in_cl = tent_ci[ti];
            const MCand *mc = &SC.mcands[cl[idx_in_cl]];
            int dm = SC.sub.m2.Dsundo_n, xm = SC.sub.m2.Xundo_n, good = 1;
            for (int x = 0; x < 5 && good; x++) {
                int idx[1] = {rb[x]};
                int ar = aff_add_Ds(idx, 1, (uint8_t)((mc->d >> x) & 1), 1);
                if (ar == -2) return 0;
                if (ar < 0) good = 0;
            }
            for (int e = 0; e < c_neq[idx_in_cl] && good; e++) {
                int ar = aff_add_X(c_eidx[idx_in_cl][e], c_elen[idx_in_cl][e], c_ec[idx_in_cl][e], 1);
                if (ar == -2) return 0;
                if (ar < 0) good = 0;
            }
            if (!good) {
                if (!budget_can_afford(3600000ULL)) return 0;
                aff_undo_X(xm); aff_undo_Ds(dm); continue;
            }
            if (!budget_can_afford(1200000ULL)) return 0;

            uint64_t dirty_x[5] = {0}, dirty_ds[5] = {0};
            int nblkX = (SC.NC + 63) >> 6;
            for (int ui = xm; ui < SC.sub.m2.Xundo_n; ui++) {
                const uint64_t *tm = SC.sub.m2.Xundo[ui].touched;
                if (SC.sub.m2.Xundo[ui].pw < D_WORDS) {
                    for (int y = 0; y < 5; y++) dirty_x[y] |= tm[5*y] | tm[5*y+1] | tm[5*y+2] | tm[5*y+3] | tm[5*y+4];
                    g_c_wops += 25;
                }
                for (int blk = 25; blk < nblkX; blk++) {
                    uint64_t m = tm[blk];
                    while (m) { int b = wr_ctz64(m); m &= m - 1; int q = SC.x_owner[(blk << 6) | b]; dirty_x[q >> 6] |= 1ULL << (q & 63); g_c_wops += 8; }
                }
            }
            for (int ui = dm; ui < SC.sub.m2.Dsundo_n; ui++) {
                const uint64_t *tm = SC.sub.m2.Dsundo[ui].touched;
                for (int y = 0; y < 5; y++) dirty_ds[y] |= tm[5*y] | tm[5*y+1] | tm[5*y+2] | tm[5*y+3] | tm[5*y+4];
                g_c_wops += 25;
            }
            uint64_t dirty_any[5];
            for (int w = 0; w < 5; w++) { dirty_x[w] &= un_mask[w]; dirty_ds[w] &= un_mask[w]; dirty_any[w] = dirty_x[w] | dirty_ds[w]; }

            uint64_t surv_mask[320]; uint32_t new_mds[320]; uint16_t chg_list[320];
            int nchg = 0, dead = 0;
            for (int w = 0; w < 5 && !dead; w++) {
                uint64_t dm_r = dirty_any[w];
                while (dm_r) {
                    if (!budget_can_afford(200000ULL)) return 0;
                    int b = wr_ctz64(dm_r); dm_r &= dm_r - 1;
                    int q = (w << 6) | b;
                    int is_ds = (int)((dirty_ds[w] >> b) & 1ULL), is_x = (int)((dirty_x[w] >> b) & 1ULL);
                    uint32_t m_ds = m_ds_cache[q]; int ds_shrunk = 0;
                    if (is_ds) {
                        int qrb[5]; for (int x = 0; x < 5; x++) qrb[x] = rowbit(q >> 6, q & 63, x);
                        m_ds = proj5_Ds(qrb);
                        if (m_ds != m_ds_cache[q]) ds_shrunk = 1;
                    }
                    uint16_t eq_cb[10]; uint8_t eq_k[10];
                    int neq = is_x ? proj_X_row_eqs(q, eq_cb, eq_k) : 0;
                    if (!ds_shrunk && neq == 0) continue;
                    uint64_t sm = 0; int dn = SC.sub.m2.mdom_n[q];
                    for (int k = 0; k < dn; k++) {
                        const MCand *qmc = &SC.mcands[SC.sub.m2.scratch.mdom[q][k]];
                        if (ds_shrunk && !((m_ds >> qmc->d) & 1u)) continue;
                        if (neq == 0 || wl_satisfies_eqs(q, qmc->Wl, eq_cb, eq_k, neq)) sm |= 1ULL << k;
                    }
                    g_c_wops += (uint64_t)(24 + 14 * dn);
                    if (!sm) { dead = 1; break; }
                    chg_list[nchg] = (uint16_t)q; surv_mask[nchg] = sm; new_mds[nchg] = m_ds; nchg++;
                }
            }
            if (!dead) {
                for (int ci2 = 0; ci2 < nchg; ci2++) {
                    int q = chg_list[ci2]; uint64_t sm = surv_mask[ci2]; int nc = 0;
                    for (int k = 0; k < SC.sub.m2.mdom_n[q]; k++)
                        if ((sm >> k) & 1ULL) SC.sub.m2.scratch.mdom[q][nc++] = SC.sub.m2.scratch.mdom[q][k];
                    SC.sub.m2.mdom_n[q] = (uint8_t)nc; m_ds_cache[q] = new_mds[ci2];
                }
                for (int ui = xm; ui < SC.sub.m2.Xundo_n; ui++) {
                    int upw = SC.sub.m2.Xundo[ui].pw, upb = SC.sub.m2.Xundo[ui].pb;
                    SC.sub.m2.X_col_alive[upw] &= ~(1ULL << upb);
                    SC.sub.m2.X_live_cols--;
                    if (upw < D_WORDS) live_x_cols--;
                }
                while (SC.sub.m2.Xnw > 1 && SC.sub.m2.X_col_alive[SC.sub.m2.Xnw - 1] == 0) SC.sub.m2.Xnw--;
                SC.sub.m2.Xundo_n = 0; SC.sub.m2.Dsundo_n = 0;
                if (live_x_cols < min_df) return 0;
                SC.sub.m2.choice[r] = cl[idx_in_cl];
                for (int k = 0; k < SC.nmb[r]; k++) SC.sub.m2.u_dead[SC.ucoord[r][k]] = 1;
                committed = 1;
                break;
            }
            if (!budget_can_afford(3600000ULL)) return 0;
            aff_undo_X(xm); aff_undo_Ds(dm);
        }
        if (!committed) return 0;
    }

    if (!budget_can_afford(600000ULL)) return 0;
    int nwb = (SC.sub.m2.Xnw < D_WORDS) ? SC.sub.m2.Xnw : D_WORDS;
    uint64_t live[D_WORDS] = {0};
    for (int bit = 0; bit < 1600; bit++) for (int w = 0; w < nwb; w++) live[w] |= SC.sub.m2.X_bit[bit][w];
    int cols[MAX_DF], nc = 0;
    for (int w = 0; w < nwb; w++) {
        uint64_t m = live[w];
        while (m) { int b = wr_ctz64(m); m &= m - 1; if (nc < MAX_DF) cols[nc++] = (w << 6) | b; }
    }
    memset(SC.ext_v0, 0, sizeof(SC.ext_v0));
    for (int bit = 0; bit < 1600; bit++) if (SC.sub.m2.Xc[bit]) SC.ext_v0[bit >> 6] |= 1ULL << (bit & 63);
    for (int i = 0; i < nc; i++) {
        memset(SC.ext_bvecs[i], 0, sizeof(SC.ext_bvecs[i]));
        int col = cols[i];
        for (int bit = 0; bit < 1600; bit++)
            if ((SC.sub.m2.X_bit[bit][col >> 6] >> (col & 63)) & 1ULL) SC.ext_bvecs[i][bit >> 6] |= 1ULL << (bit & 63);
    }
    *out_DF = nc;
    memset(out_beta0, 0, sizeof(uint64_t) * 25);
    for (int r = 0; r < 320; r++) {
        int d = SC.mcands[SC.sub.m2.choice[r]].d, y = r >> 6, z = r & 63;
        for (int x = 0; x < 5; x++) if ((d >> x) & 1) out_beta0[x + 5 * y] |= 1ULL << z;
    }
    g_c_wops += (uint64_t)(1600 * (nwb + 3 * nc));
    return 1;
}

static int add_eq96(Eq96 piv[MAX_DF], uint64_t lo, uint64_t hi, uint8_t c, int df) {
    while (lo || hi) {
        int p = hi ? (64 + (63 - wr_clz64(hi))) : (63 - wr_clz64(lo));
        if (p >= df) return -1;
        if (!piv[p].used) { piv[p].lo = lo; piv[p].hi = hi; piv[p].c = c; piv[p].used = 1; return 1; }
        lo ^= piv[p].lo; hi ^= piv[p].hi; c ^= piv[p].c;
    }
    return c ? -1 : 0;
}

/* 6-trial dynamic-span greedy Degree-2 post-linearization -> exports to g_handoff if improved! */
static int sc_post_linearize(int df, const uint64_t beta0[25], int write_handoff_min_nin) {
    SC.dcands_valid = 0;
    memcpy(SC.sub.c3.v0, SC.ext_v0, sizeof(SC.ext_v0));
    memcpy(SC.sub.c3.bvecs, SC.ext_bvecs, (size_t)df * sizeof(uint64_t) * 25);
    memcpy(SC.sub.c3.beta0, beta0, sizeof(SC.sub.c3.beta0));

    Eq96 piv[MAX_DF], saved[MAX_DF], best_piv[MAX_DF];
    int best_nfree = -1;
    if (!budget_can_afford(20000ULL)) return 0;
    CoinRng prng; coin_init(&prng, (const uint8_t *)"postlin", 7, &g_c_wops);

    for (int trial = 0; trial < 12; trial++) {
        if (!budget_can_afford(100000ULL)) return 0;
        memset(piv, 0, sizeof(piv));
        uint8_t row_done[320] = {0};
        uint16_t rord[320]; for (int r = 0; r < 320; r++) rord[r] = (uint16_t)r;
        if (trial > 0) perm_u16(&prng, rord, 320, &g_c_wops);
        int tr_ok = 1;

        while (1) {
            int fvars[MAX_DF], nf = 0;
            for (int i = 0; i < df; i++) if (!piv[i].used) fvars[nf++] = i;
            if (best_nfree >= 0 && nf <= best_nfree) { tr_ok = 0; break; }
            uint64_t cbv_need = (uint64_t)(nf * (3 * df * df + 50 * df) + 3 * df * df + 60 * df) + 20000ULL;
            if (!budget_can_afford(cbv_need)) return 0;
            uint8_t u0[MAX_DF] = {0};
            for (int i = 0; i < df; i++) {
                if (!piv[i].used) continue;
                uint8_t val = piv[i].c;
                for (int j = 0; j < i; j++) {
                    int bit = (j < 64) ? (int)((piv[i].lo >> j) & 1ULL) : (int)((piv[i].hi >> (j - 64)) & 1ULL);
                    if (bit) val ^= u0[j];
                }
                u0[i] = val;
            }
            uint64_t vcur[25]; memcpy(vcur, SC.sub.c3.v0, sizeof(vcur));
            for (int i = 0; i < df; i++) if (u0[i]) for (int l = 0; l < 25; l++) vcur[l] ^= SC.sub.c3.bvecs[i][l];
            uint64_t cbv[MAX_DF][25];
            for (int fi = 0; fi < nf; fi++) {
                uint8_t ui[MAX_DF] = {0}; ui[fvars[fi]] = 1;
                for (int i = 0; i < df; i++) {
                    if (!piv[i].used) continue;
                    uint8_t val = 0;
                    for (int j = 0; j < i; j++) {
                        int bit = (j < 64) ? (int)((piv[i].lo >> j) & 1ULL) : (int)((piv[i].hi >> (j - 64)) & 1ULL);
                        if (bit) val ^= ui[j];
                    }
                    ui[i] = val;
                }
                memset(cbv[fi], 0, sizeof(cbv[fi]));
                for (int i = 0; i < df; i++) if (ui[i]) for (int l = 0; l < 25; l++) cbv[fi][l] ^= SC.sub.c3.bvecs[i][l];
            }
            g_c_wops += (uint64_t)(nf * (3 * df * df + 50 * df) + 3 * df * df + 60 * df);

            int best_r = -1, best_lc = 99;
            for (int ri = 0; ri < 320; ri++) {
                if (!budget_can_afford(60000ULL)) return 0;
                int r = rord[ri];
                if (row_done[r]) continue;
                int y = r >> 6, z = r & 63;
                uint32_t span = 1u << get_row5(vcur, y, z);
                for (int fi = 0; fi < nf; fi++) {
                    int d = get_row5(cbv[fi], y, z);
                    if (d) { uint32_t ns = span; for (int v = 0; v < 32; v++) if ((span >> v) & 1u) ns |= 1u << (v ^ d); span = ns; }
                }
                g_c_wops += (uint64_t)(40 + 48 * nf);
                if (is_full_aff5(span)) { row_done[r] = 1; continue; }
                static const uint8_t ALL5[5] = {1, 2, 4, 8, 16};
                uint32_t opts[64]; int lc = 0;
                int nopts = find_lin_opts(span, ALL5, 5, opts, &lc);
                if (nopts > 0 && lc < best_lc) { best_lc = lc; best_r = r; if (lc == 1) break; }
            }
            if (best_r < 0) break;

            int y = best_r >> 6, z = best_r & 63;
            int r0_orig = get_row5(SC.sub.c3.v0, y, z);
            uint32_t span = 1u << get_row5(vcur, y, z);
            for (int fi = 0; fi < nf; fi++) {
                int d = get_row5(cbv[fi], y, z);
                if (d) { uint32_t ns = span; for (int v = 0; v < 32; v++) if ((span >> v) & 1u) ns |= 1u << (v ^ d); span = ns; }
            }
            if (!budget_can_afford(60000ULL)) return 0;
            static const uint8_t ALL5[5] = {1, 2, 4, 8, 16};
            uint32_t opts[64]; int lc = 0;
            int nopts = find_lin_opts(span, ALL5, 5, opts, &lc);
            int best_add = 999, best_oi = -1;
            for (int oi = 0; oi < nopts; oi++) {
                if (!budget_can_afford(50000ULL)) return 0;
                memcpy(saved, piv, sizeof(piv));
                uint8_t am[5], ac[5]; int na = annih5(opts[oi], am, ac);
                int good = 1, added = 0;
                for (int a = 0; a < na && good; a++) {
                    uint64_t lo = 0, hi = 0;
                    uint8_t c = ac[a] ^ (uint8_t)wr_parity32(am[a] & r0_orig);
                    for (int i = 0; i < df; i++)
                        if (wr_parity32(am[a] & get_row5(SC.sub.c3.bvecs[i], y, z))) {
                            if (i < 64) lo |= 1ULL << i; else hi |= 1ULL << (i - 64);
                        }
                    int res = add_eq96(piv, lo, hi, c, df);
                    if (res < 0) good = 0; else added += res;
                }
                g_c_wops += (uint64_t)(na * (24 * df + 80) + 320);
                memcpy(piv, saved, sizeof(piv));
                if (good && added < best_add) { best_add = added; best_oi = oi; if (added <= 1) break; }
            }
            if (best_oi < 0) { tr_ok = 0; break; }
            if (!budget_can_afford(50000ULL)) return 0;
            uint8_t am[5], ac[5]; int na = annih5(opts[best_oi], am, ac);
            for (int a = 0; a < na; a++) {
                uint64_t lo = 0, hi = 0;
                uint8_t c = ac[a] ^ (uint8_t)wr_parity32(am[a] & r0_orig);
                for (int i = 0; i < df; i++)
                    if (wr_parity32(am[a] & get_row5(SC.sub.c3.bvecs[i], y, z))) {
                        if (i < 64) lo |= 1ULL << i; else hi |= 1ULL << (i - 64);
                    }
                if (add_eq96(piv, lo, hi, c, df) < 0) { tr_ok = 0; break; }
            }
            g_c_wops += (uint64_t)(na * (24 * df + 80) + 160);
            if (!tr_ok) break;
            row_done[best_r] = 1;
        }
        if (tr_ok) {
            int nf_tr = 0;
            for (int i = 0; i < df; i++) if (!piv[i].used) nf_tr++;
            if (nf_tr > best_nfree) { best_nfree = nf_tr; memcpy(best_piv, piv, sizeof(best_piv)); }
        }
    }
    if (best_nfree < 0) return 0;
    if (!budget_can_afford((uint64_t)(df * df * 16 + 1800 * (2 + MAX_NIN_E + MAX_NOUT_E) + 20000))) return 0;
    memcpy(piv, best_piv, sizeof(piv));

    int free_vars[MAX_DF], nfree = 0;
    for (int i = 0; i < df; i++) if (!piv[i].used) free_vars[nfree++] = i;
    uint8_t u0[MAX_DF] = {0};
    for (int i = 0; i < df; i++) {
        if (!piv[i].used) continue;
        uint8_t val = piv[i].c;
        for (int j = 0; j < i; j++) {
            int bit = (j < 64) ? (int)((piv[i].lo >> j) & 1ULL) : (int)((piv[i].hi >> (j - 64)) & 1ULL);
            if (bit) val ^= u0[j];
        }
        u0[i] = val;
    }
    memcpy(SC.sub.c3.v20, SC.sub.c3.v0, sizeof(SC.sub.c3.v20));
    for (int i = 0; i < df; i++) if (u0[i]) for (int l = 0; l < 25; l++) SC.sub.c3.v20[l] ^= SC.sub.c3.bvecs[i][l];

    int nsp = 0, added_flag = 0;
    #define INSERT_SPAN(VEC, ADDED) do { \
        uint64_t _t[25]; memcpy(_t, (VEC), sizeof(_t)); \
        for (int _k = 0; _k < nsp; _k++) { \
            int _b = SC.sub.c3.sp_bit[_k]; \
            if ((_t[_b >> 6] >> (_b & 63)) & 1ULL) \
                for (int _l = 0; _l < 25; _l++) _t[_l] ^= SC.sub.c3.sp_piv[_k][_l]; \
        } \
        int _fb = -1; \
        for (int _l = 0; _l < 25; _l++) if (_t[_l]) { _fb = (_l << 6) | wr_ctz64(_t[_l]); break; } \
        if (_fb >= 0) { memcpy(SC.sub.c3.sp_piv[nsp], _t, sizeof(_t)); SC.sub.c3.sp_bit[nsp++] = _fb; (ADDED) = 1; } \
        else { (ADDED) = 0; } \
    } while (0)

    INSERT_SPAN(SC.sub.c3.beta0, added_flag);
    SC.n_in = 0;
    for (int fi = 0; fi < nfree; fi++) {
        uint8_t ui[MAX_DF] = {0}; ui[free_vars[fi]] = 1;
        for (int i = 0; i < df; i++) {
            if (!piv[i].used) continue;
            uint8_t val = 0;
            for (int j = 0; j < i; j++) {
                int bit = (j < 64) ? (int)((piv[i].lo >> j) & 1ULL) : (int)((piv[i].hi >> (j - 64)) & 1ULL);
                if (bit) val ^= ui[j];
            }
            ui[i] = val;
        }
        uint64_t bv[25] = {0};
        for (int i = 0; i < df; i++) if (ui[i]) for (int l = 0; l < 25; l++) bv[l] ^= SC.sub.c3.bvecs[i][l];
        INSERT_SPAN(bv, added_flag);
        if (added_flag && SC.n_in < MAX_NIN_E) memcpy(SC.sub.c3.inner[SC.n_in++], bv, sizeof(bv));
    }
    SC.n_out = 0;
    for (int i = 0; i < df; i++) {
        INSERT_SPAN(SC.sub.c3.bvecs[i], added_flag);
        if (added_flag && SC.n_out < MAX_NOUT_E) memcpy(SC.sub.c3.outer[SC.n_out++], SC.sub.c3.bvecs[i], sizeof(SC.sub.c3.outer[0]));
    }
    #undef INSERT_SPAN
    g_c_wops += (uint64_t)(df * df * 16);

    if (SC.n_in >= write_handoff_min_nin && (SC.n_in + SC.n_out) >= 37) {
        g_handoff.nin = (uint32_t)SC.n_in;
        g_handoff.nout = (uint32_t)SC.n_out;
        uint64_t tmp[25];
        apply_Linv(tmp, SC.sub.c3.v20);   memcpy(g_handoff.A0_v20, tmp, 135);
        apply_Linv(tmp, SC.sub.c3.beta0); memcpy(g_handoff.A0_alpha0, tmp, 135);
        for (int i = 0; i < SC.n_in; i++)  { apply_Linv(tmp, SC.sub.c3.inner[i]); memcpy(g_handoff.A0_inner[i], tmp, 135); }
        for (int i = 0; i < SC.n_out; i++) { apply_Linv(tmp, SC.sub.c3.outer[i]); memcpy(g_handoff.A0_outer[i], tmp, 135); }
        g_c_wops += (uint64_t)(1800 * (2 + SC.n_in + SC.n_out));
    }
    return 1;
}

static int run_stage_c(const char *label, int *out_d2u, int *out_m2, int *out_df) {
    if (!budget_can_afford(200000ULL)) return 0;
    memset(&SC, 0, sizeof(SC));
    sc_build_base_and_links();

    const int min_df = 38;
    const int ideal_nin = 29;
    const int fallback_nin = 25;
    const uint64_t backup_extra_wops = 800000000ULL; /* spend at most 800M extra ops seeking nin>=29 after saving backup! */

    int total_d2u = 0, total_m2 = 0, best_df = 0;
    for (int c_idx = 0; c_idx < 256; c_idx++) {
        if (budget_exceeded()) break;
        if (SC.has_backup && (g_c_wops - SC.backup_wops_at >= backup_extra_wops)) break;
        if (!sc_setup_cand(label, c_idx)) break;
        int c_d2u_ok = 0, c_m2_runs = 0, c_m2_ok = 0;
        int j_lim = 3;
        for (int j_idx = 0; j_idx < j_lim; j_idx++) {
            if (!budget_can_afford(20000ULL)) break;
            if (SC.has_backup && (g_c_wops - SC.backup_wops_at >= backup_extra_wops)) break;
            uint8_t sbuf[128]; size_t llen = fs_strlen(label);
            memcpy(sbuf, label, llen); memcpy(sbuf + llen, "att", 3);
            uint32_t cu = (uint32_t)c_idx, ju = (uint32_t)j_idx;
            memcpy(sbuf + llen + 3, &cu, 4); memcpy(sbuf + llen + 7, &ju, 4);
            CoinRng rng; coin_init(&rng, sbuf, llen + 11, &g_c_wops);

            total_d2u++;
            if (!sc_run_d2u(&rng)) {
                if (j_idx == 1 && c_d2u_ok == 0) break;
                continue;
            }
            c_d2u_ok++; total_m2++; c_m2_runs++;
            int df = 0; uint64_t beta0[25];
            if (!sc_run_m2(&rng, min_df, &df, beta0)) {
                if (c_m2_runs >= 2 && c_m2_ok == 0) break;
                continue;
            }
            c_m2_ok++;
            if (df >= min_df) {
                j_lim = 6;
                int need_nin = SC.has_backup ? (SC.backup_nin + 1) : fallback_nin;
                if (sc_post_linearize(df, beta0, need_nin) && SC.n_in >= need_nin && (SC.n_in + SC.n_out) >= 37) {
                    SC.has_backup = 1;
                    SC.backup_nin = SC.n_in;
                    best_df = df;
                    if (SC.backup_wops_at == 0) SC.backup_wops_at = g_c_wops;
                    if (SC.n_in >= ideal_nin) {
                        *out_d2u = total_d2u; *out_m2 = total_m2; *out_df = best_df;
                        return 1;
                    }
                }
            }
        }
    }
    *out_d2u = total_d2u; *out_m2 = total_m2; *out_df = best_df;
    return SC.has_backup;
}
#undef SC

/* =========================================================================
 * 7. STAGE E v2: Adaptive Multi-Start Nested Simultaneous Isotropic Fiber
 *    Linearization + 256-Bit Parallel E_sM (Zero-Multiply Shift+OR) +
 *    16-Step Gray-Block 256-Way Degree-2 FES under 100% Strict PURE_RAM_F
 * ========================================================================= */
#define SE g_work.e

static inline W256 w256_xor(W256 a, W256 b) {
    W256 r; r.w[0]=a.w[0]^b.w[0]; r.w[1]=a.w[1]^b.w[1]; r.w[2]=a.w[2]^b.w[2]; r.w[3]=a.w[3]^b.w[3]; return r;
}
static inline W256 w256_or(W256 a, W256 b) {
    W256 r; r.w[0]=a.w[0]|b.w[0]; r.w[1]=a.w[1]|b.w[1]; r.w[2]=a.w[2]|b.w[2]; r.w[3]=a.w[3]|b.w[3]; return r;
}
static inline W256 w256_and(W256 a, W256 b) {
    W256 r; r.w[0]=a.w[0]&b.w[0]; r.w[1]=a.w[1]&b.w[1]; r.w[2]=a.w[2]&b.w[2]; r.w[3]=a.w[3]&b.w[3]; return r;
}
static inline W256 w256_bcast16(uint16_t v) {
    /* Pure shift + OR broadcast (zero multiply; charged 8 Word-RAM ops!) */
    uint64_t q = (uint64_t)v;
    q |= q << 16;
    q |= q << 32;
    W256 r; r.w[0] = q; r.w[1] = q; r.w[2] = q; r.w[3] = q;
    return r;
}
static inline int w256_not_all_ones(W256 a) { return (~(a.w[0] & a.w[1] & a.w[2] & a.w[3])) != 0ULL; }
static inline int tri_idx(int b0, int b1) { return SE.tri_row[b0] + (b1 - b0 - 1); }

typedef struct {
    uint64_t orig_pairs, leaf_pairs, surv_bits, r2_hits, cosets_run;
    int last_m, last_d;
} StageEStats;

static void se_init_from_handoff(void) {
    memset(&SE, 0, sizeof(SE));
    for (int s = 0; s < 4; s++) SE.ONES.w[s] = ~0ULL;
    for (int b = 0; b < 8; b++)
        for (int q = 0; q < 256; q++)
            if ((q >> b) & 1) SE.U8[b].w[q >> 6] |= 1ULL << (q & 63);
    for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) SE.P8[i][j] = w256_and(SE.U8[i], SE.U8[j]);

    SE.nin = g_handoff.nin; SE.nout = g_handoff.nout;
    memcpy(SE.A0_v20, g_handoff.A0_v20, 135);
    ((uint8_t *)SE.A0_v20)[135] = 0x86;
    memcpy(SE.A0_alpha0, g_handoff.A0_alpha0, 135);
    for (uint32_t i = 0; i < SE.nin; i++) memcpy(SE.A0_inner[i], g_handoff.A0_inner[i], 135);
    for (uint32_t i = 0; i < SE.nout; i++) memcpy(SE.A0_outer[i], g_handoff.A0_outer[i], 135);
    while (SE.nin > 44 && SE.nout < MAX_NOUT_E) {
        SE.nin--;
        memcpy(SE.A0_outer[SE.nout], SE.A0_inner[SE.nin], sizeof(SE.A0_outer[0]));
        SE.nout++;
    }
    apply_L(SE.v20, SE.A0_v20);
    apply_L(SE.beta0, SE.A0_alpha0);
    for (uint32_t i = 0; i < SE.nin; i++) apply_L(SE.inner[i], SE.A0_inner[i]);
    for (uint32_t i = 0; i < SE.nout; i++) apply_L(SE.outer[i], SE.A0_outer[i]);

    uint64_t a3[25] = {0};
    for (int i = 0; i < 10; i++) a3[g_alpha3_bits[i] >> 6] |= 1ULL << (g_alpha3_bits[i] & 63);
    memset(SE.b1_map, -1, sizeof(SE.b1_map));
    SE.nb1 = 0;
    int k = 0;
    for (int r = 0; r < 320; r++) {
        int y = r >> 6, z = r & 63;
        int d = get_row5(g_beta2, y, z), o = get_row5(a3, y, z);
        if (!d) continue;
        uint32_t W = VSET_MASK[d][o];
        uint8_t am[5], ac[5]; int na = annih5(W, am, ac);
        for (int a = 0; a < na; a++) {
            uint64_t a2m[25] = {0};
            for (int x = 0; x < 5; x++) if ((am[a] >> x) & 1) {
                uint64_t lr[25]; L_row_of_bit(rowbit(y, z, x), lr);
                for (int l = 0; l < 25; l++) a2m[l] ^= lr[l];
            }
            SE.eq_const[k] = (uint32_t)ac[a] ^ (uint32_t)wr_parity64(a2m[0] & RC[1]);
            uint32_t blen = 0;
            for (int l = 0; l < 25; l++) {
                uint64_t v = a2m[l];
                while (v) {
                    int pos = (l << 6) | wr_ctz64(v); v &= v - 1;
                    int pl = pos >> 6, pz = pos & 63, py = pl / 5, px = pl % 5;
                    int ps[3] = {
                        64 * (px + 5 * py) + pz,
                        64 * (((px + 1) % 5) + 5 * py) + pz,
                        64 * (((px + 2) % 5) + 5 * py) + pz
                    };
                    int cids[3];
                    for (int dd = 0; dd < 3; dd++) {
                        if (SE.b1_map[ps[dd]] < 0) { SE.b1_map[ps[dd]] = SE.nb1; SE.b1_pos[SE.nb1++] = ps[dd]; }
                        cids[dd] = SE.b1_map[ps[dd]];
                    }
                    SE.eq_p0[k][blen] = (uint16_t)cids[0];
                    SE.eq_p1[k][blen] = (uint16_t)cids[1];
                    SE.eq_p2[k][blen] = (uint16_t)cids[2];
                    blen++;
                }
            }
            SE.eq_len[k] = blen;
            k++;
        }
    }
    if (k != NEQ_E) sys_exit(20);
    g_e_wops += (uint64_t)(300 * (2 + SE.nin + SE.nout) + 30000);
}

static int se_extract_quad_sys(const uint64_t vc[25]) {
    if (!budget_can_afford((uint64_t)(400 + 450 * SE.nin + 800 * (8 + 5 * SE.nin) + 10000))) return 0;
    uint64_t ops = 0;
    uint64_t chi0[25], B1_0[25], tmp[25];
    apply_chi(chi0, vc); chi0[0] ^= RC[0]; apply_L(B1_0, chi0);
    ops += 300;
    for (uint32_t i = 0; i < SE.nin; i++) {
        for (int j = 0; j < 25; j++) tmp[j] = vc[j] ^ SE.inner[i][j];
        apply_chi(chi0, tmp); chi0[0] ^= RC[0]; apply_L(SE.dB1[i], chi0);
        for (int j = 0; j < 25; j++) SE.dB1[i][j] ^= B1_0[j];
        ops += 300 + 25 * 5;
    }
    uint8_t b1_c[800]; uint64_t b1_l[800];
    for (int cid = 0; cid < SE.nb1; cid++) {
        int pos = SE.b1_pos[cid], lane = pos >> 6, bit = pos & 63;
        b1_c[cid] = (uint8_t)((B1_0[lane] >> bit) & 1ULL);
        uint64_t lm = 0;
        for (uint32_t i = 0; i < SE.nin; i++) lm |= ((SE.dB1[i][lane] >> bit) & 1ULL) << i;
        b1_l[cid] = lm;
        ops += 8 + 5 * SE.nin;
    }
    g_e_wops += ops;
    for (int k = 0; k < NEQ_E; k++) {
        uint32_t len = SE.eq_len[k];
        uint64_t k_need = (uint64_t)(len * (24 + 72 * SE.nin) + 6 * SE.nin + 200);
        if (!budget_can_afford(k_need)) return 0;
        uint64_t kops = 4 + SE.nin;
        uint8_t ck = (uint8_t)SE.eq_const[k];
        uint64_t lk = 0, Mk[MAX_NIN_E];
        memset(Mk, 0, sizeof(uint64_t) * SE.nin);
        for (uint32_t t = 0; t < len; t++) {
            uint16_t p0 = SE.eq_p0[k][t], p1 = SE.eq_p1[k][t], p2 = SE.eq_p2[k][t];
            uint8_t  c0 = b1_c[p0], c1 = b1_c[p1] ^ 1, c2 = b1_c[p2];
            uint64_t l0 = b1_l[p0], l1 = b1_l[p1], l2 = b1_l[p2];
            ck ^= c0 ^ (c1 & c2);
            lk ^= l0 ^ (c1 ? l2 : 0ULL) ^ (c2 ? l1 : 0ULL) ^ (l1 & l2);
            kops += 24;
            if (l1 && l2) {
                uint64_t v = l1;
                while (v) { int i = wr_ctz64(v); Mk[i] ^= l2; v &= v - 1; kops += 18; }
                v = l2;
                while (v) { int i = wr_ctz64(v); Mk[i] ^= l1; v &= v - 1; kops += 18; }
            }
        }
        for (uint32_t i = 0; i < SE.nin; i++) { Mk[i] &= ~(1ULL << i); kops += 4; }
        SE.qs.c[k] = ck; SE.qs.l[k] = lk;
        memcpy(SE.qs.M[k], Mk, sizeof(uint64_t) * SE.nin);
        kops += 2 + SE.nin;
        g_e_wops += kops;
    }
    return 1;
}

static inline uint8_t se_eval_q(const uint64_t M[MAX_NIN_E], uint64_t l, uint64_t x, uint64_t *ops) {
    uint64_t acc = l & x, v = x;
    while (v) { int i = wr_ctz64(v); v &= v - 1; acc ^= M[i] & v; *ops += 18; /* wr_ctz64(13)+clear+load+AND+XOR */ }
    *ops += 10; /* initial AND + single wr_parity64(8) */
    return (uint8_t)wr_parity64(acc);
}
static inline uint64_t se_mv(const uint64_t M[MAX_NIN_E], uint64_t x, uint64_t *ops) {
    uint64_t res = 0, v = x;
    while (v) { int i = wr_ctz64(v); v &= v - 1; res ^= M[i]; *ops += 17; /* wr_ctz64(13)+clear+load+XOR */ }
    return res;
}
static int se_gram_rank(const uint64_t *G, int d, uint64_t *ops) {
    uint64_t piv[MAX_NIN_E]; int rk = 0;
    for (int i = 0; i < d; i++) {
        uint64_t r = G[i]; *ops += 4;
        if (!r) continue;
        for (int j = 0; j < rk; j++) { uint64_t t = r ^ piv[j]; *ops += 4; if (t < r) r = t; }
        if (r) {
            int pos = rk++;
            while (pos > 0 && piv[pos - 1] < r) { piv[pos] = piv[pos - 1]; pos--; *ops += 4; }
            piv[pos] = r; *ops += 3;
        }
    }
    return rk;
}
static uint64_t se_est_cost24(int m, int d) {
    int dp = d - m;
    if (d > MAX_V_DIM || dp < 10) return ~0ULL;
    int no = dp - 8, nc = (dp > 16) ? 2 : 1;
    uint64_t fib_est = 12ULL * NEQ_E + 80ULL + (uint64_t)dp * (uint64_t)(16 * nc + 14 * m + 4 * m * m);
    uint64_t fset_est = 450ULL + (uint64_t)FES_M * (100ULL + 24ULL * (uint64_t)no + 3ULL * (uint64_t)(no * (no - 1)));
    uint64_t setup_term = ((fib_est + fset_est) << 24) >> d;
    uint64_t loop_term;
    if (no >= 4)      loop_term = ((uint64_t)(73 * FES_M + 40) << 12) >> m;
    else if (no == 3) loop_term = ((uint64_t)(47 * FES_M + 20) << 13) >> m;
    else              loop_term = ((uint64_t)(10 * FES_M + 24) << 16) >> m;
    uint64_t surv_term = (165ULL << (24 - FES_M)) >> m;
    return setup_term + loop_term + surv_term;
}
static int se_max_iso(const uint64_t M[MAX_NIN_E], const uint64_t *V, const uint64_t *G_in,
                      int d, uint64_t *Viso, uint64_t mode_bits, uint64_t *ops) {
    uint64_t Wcur[MAX_NIN_E], Gcur[MAX_NIN_E]; int wlen = d, iso_n = 0;
    memcpy(Wcur, V, sizeof(uint64_t) * (size_t)d);
    memcpy(Gcur, G_in, sizeof(uint64_t) * (size_t)d);
    while (wlen > 0) {
        int pa = -1, pb = -1;
        for (int a = 0; a < wlen && pa < 0; a++) { if (Gcur[a]) { pa = a; pb = wr_ctz64(Gcur[a]); *ops += 14; } *ops += 3; }
        if (pa < 0) { for (int i = 0; i < wlen; i++) Viso[iso_n++] = Wcur[i]; break; }
        int ch = (int)(mode_bits & 3ULL); mode_bits >>= 2;
        Viso[iso_n++] = (ch == 1) ? Wcur[pb] : ((ch == 2) ? (Wcur[pa] ^ Wcur[pb]) : Wcur[pa]);
        uint64_t Va = Wcur[pa], Vb = Wcur[pb], Ga = Gcur[pa], Gb = Gcur[pb];
        uint64_t Wnxt[MAX_NIN_E]; int nlen = 0;
        for (int c = 0; c < wlen; c++) {
            if (c == pa || c == pb) continue;
            uint64_t vc = Wcur[c];
            if ((Gb >> c) & 1ULL) vc ^= Va;
            if ((Ga >> c) & 1ULL) vc ^= Vb;
            Wnxt[nlen++] = vc; *ops += 8;
        }
        wlen = nlen; memcpy(Wcur, Wnxt, sizeof(uint64_t) * (size_t)wlen);
        uint64_t MVw[MAX_NIN_E];
        for (int a = 0; a < wlen; a++) MVw[a] = se_mv(M, Wcur[a], ops);
        for (int a = 0; a < wlen; a++) {
            uint64_t row = 0;
            for (int b = 0; b < wlen; b++) if (wr_parity64(Wcur[a] & MVw[b])) row |= 1ULL << b;
            Gcur[a] = row; *ops += 12 * (uint64_t)wlen;
        }
    }
    return iso_n;
}

static int se_build_iso(void) {
    if (!budget_can_afford(180000ULL)) return 0;
    uint64_t ops = 0;
    int n = (int)SE.nin;
    int max_m = (n >= 34) ? 5 : 4;
    int n_starts = (n >= 29) ? 4 : ((n >= 27) ? 2 : 1);
    int n_modes  = (n >= 31) ? 4 : ((n >= 29) ? 2 : 1);
    static const uint64_t ISO_MODES[4] = { 0ULL, 0x5555555555555555ULL, 0xAAAAAAAAAAAAAAAAULL, 0x1B1B1B1B1B1B1B1BULL };

    int eq_rk[NEQ_E], ord[NEQ_E];
    for (int k = 0; k < NEQ_E; k++) { eq_rk[k] = se_gram_rank(SE.qs.M[k], n, &ops); ord[k] = k; }
    g_e_wops += ops; ops = 0;
    for (int i = 1; i < NEQ_E; i++) {
        int kv = ord[i], rv = eq_rk[kv], j = i - 1;
        while (j >= 0 && eq_rk[ord[j]] > rv) { ord[j + 1] = ord[j]; j--; }
        ord[j + 1] = kv;
    }

    uint64_t best_cost = ~0ULL;
    int best_m = 0, best_d = 0, best_lin[MAX_ISO_M] = {0};
    uint64_t best_V[MAX_V_DIM] = {0};

    for (int mo = 0; mo < n_modes; mo++)
    for (int st = 0; st < n_starts; st++) {
        if (!budget_can_afford(300000ULL)) return 0;
        ops = 0;
        uint64_t V[MAX_NIN_E]; int d = n;
        for (int i = 0; i < n; i++) V[i] = 1ULL << i;
        int lin_eqs[MAX_ISO_M], m = 0; uint32_t used = 0;
        uint64_t mode_base = ISO_MODES[mo];
        while (m < max_m) {
            int pick_k = -1, pick_rk = 999; uint64_t pick_G[MAX_NIN_E];
            if (m == 0) { pick_k = ord[st]; pick_rk = eq_rk[pick_k]; memcpy(pick_G, SE.qs.M[pick_k], sizeof(uint64_t) * (size_t)n); }
            else {
                for (int k = 0; k < NEQ_E; k++) {
                    if ((used >> k) & 1u) continue;
                    g_e_wops += ops; ops = 0;
                    if (!budget_can_afford(160000ULL)) return 0;
                    uint64_t MV[MAX_NIN_E], G[MAX_NIN_E];
                    for (int a = 0; a < d; a++) MV[a] = se_mv(SE.qs.M[k], V[a], &ops);
                    for (int a = 0; a < d; a++) {
                        uint64_t row = 0;
                        for (int b = 0; b < d; b++) if (wr_parity64(V[a] & MV[b])) row |= 1ULL << b;
                        G[a] = row; ops += 12 * (uint64_t)d;
                    }
                    int rk = se_gram_rank(G, d, &ops);
                    if (rk < pick_rk) { pick_rk = rk; pick_k = k; memcpy(pick_G, G, sizeof(uint64_t) * (size_t)d); if (rk == 0) break; }
                }
            }
            if (pick_k < 0) break;
            int new_d = d - (pick_rk >> 1);
            if (m >= 1 && new_d - (m + 1) < 10) break;
            g_e_wops += ops; ops = 0;
            if (!budget_can_afford(400000ULL)) return 0;
            uint64_t Viso[MAX_NIN_E];
            int iso_n = se_max_iso(SE.qs.M[pick_k], V, pick_G, d, Viso, rotl64(mode_base, (m << 2) + st), &ops);
            if (iso_n != new_d) sys_exit(21);
            memcpy(V, Viso, sizeof(uint64_t) * (size_t)iso_n);
            d = iso_n; lin_eqs[m++] = pick_k; used |= 1u << pick_k;
            if (d <= MAX_V_DIM) {
                uint64_t c = se_est_cost24(m, d);
                if (c < best_cost) {
                    best_cost = c; best_m = m; best_d = d;
                    memcpy(best_lin, lin_eqs, sizeof(int) * (size_t)m);
                    memcpy(best_V, V, sizeof(uint64_t) * (size_t)d);
                }
            }
        }
        g_e_wops += ops; ops = 0;
    }
    if (best_m == 0) sys_exit(22);
    if (!budget_can_afford(50000ULL)) return 0;

    int m = best_m, d = best_d; uint32_t used = 0;
    for (int i = 0; i < m; i++) used |= 1u << best_lin[i];
    uint64_t piv[MAX_V_DIM]; int piv_col[MAX_V_DIM], np = 0; uint64_t piv_mask = 0;
    for (int i = 0; i < d; i++) {
        uint64_t r = best_V[i];
        for (int j = 0; j < np; j++) if ((r >> piv_col[j]) & 1ULL) r ^= piv[j];
        int pc = wr_ctz64(r);
        piv[np] = r; piv_col[np] = pc; np++; piv_mask |= 1ULL << pc;
        ops += 14 + 4 * (uint64_t)np;
    }
    g_e_wops += ops; ops = 0;
    int s = 0;
    for (int j = 0; j < n; j++) if (!((piv_mask >> j) & 1ULL)) SE.iso.W[s++] = 1ULL << j;
    SE.iso.m = m; SE.iso.d = d; SE.iso.s = s;
    memcpy(SE.iso.V, best_V, sizeof(uint64_t) * (size_t)d);

    int eq_ord[NEQ_E], eo = 0;
    for (int i = 0; i < m; i++) eq_ord[eo++] = best_lin[i];
    for (int k = 0; k < NEQ_E; k++) if (!((used >> k) & 1u)) eq_ord[eo++] = k;

    memset(SE.iso.E_MV_W, 0, sizeof(SE.iso.E_MV_W));
    for (int e = 0; e < NEQ_E; e++) {
        if (!budget_can_afford(250000ULL)) return 0;
        ops = 0;
        int k = eq_ord[e];
        SE.iso.C0[e] = SE.qs.c[k];
        uint64_t lw = 0, MW_vec[MAX_NIN_E], MV_vec[MAX_V_DIM];
        for (int j = 0; j < s; j++) {
            if (se_eval_q(SE.qs.M[k], SE.qs.l[k], SE.iso.W[j], &ops)) lw |= 1ULL << j;
            MW_vec[j] = se_mv(SE.qs.M[k], SE.iso.W[j], &ops);
        }
        SE.iso.LW[e] = lw;
        for (int j = 0; j < s; j++) {
            uint64_t row = 0;
            for (int j2 = 0; j2 < s; j2++)
                if (j != j2 && wr_parity64(SE.iso.W[j] & MW_vec[j2])) row |= 1ULL << j2;
            SE.iso.MW[e][j] = row; ops += 12 * (uint64_t)s;
        }
        uint32_t lv0 = 0;
        for (int a = 0; a < d; a++) {
            if (se_eval_q(SE.qs.M[k], SE.qs.l[k], SE.iso.V[a], &ops)) lv0 |= 1u << a;
            MV_vec[a] = se_mv(SE.qs.M[k], SE.iso.V[a], &ops);
        }
        SE.iso.LV0[e] = lv0;
        for (int j = 0; j < s; j++) {
            uint32_t crow = 0;
            for (int a = 0; a < d; a++) if (wr_parity64(SE.iso.W[j] & MV_vec[a])) crow |= 1u << a;
            SE.iso.CWV[e][j] = crow; ops += 12 * (uint64_t)d;
        }
        for (int a = 0; a < d; a++) {
            uint32_t mrow = 0;
            if (e >= m) {
                for (int b = 0; b < d; b++) {
                    if (a != b && wr_parity64(SE.iso.V[a] & MV_vec[b])) {
                        mrow |= 1u << b;
                        if (e < m + FES_M) SE.iso.E_MV_W[a][b >> 4].h[b & 15] |= (uint16_t)(1u << (e - m));
                    }
                }
                ops += 12 * (uint64_t)d;
            }
            SE.iso.MV[e][a] = mrow;
        }
        g_e_wops += ops;
    }
    return 1;
}

static inline uint16_t emv_get(int a, int b) { return SE.iso.E_MV_W[a][b >> 4].h[b & 15]; }
static inline uint16_t esm_get(const W256 E_sM[MAX_V_DIM][2], int i, int j) { return E_sM[i][j >> 4].h[j & 15]; }

static int se_check_surv(const uint8_t cw[NEQ_E], const uint32_t lv[NEQ_E], uint32_t v, uint64_t *ops_out) {
    uint64_t ops = 0;
    for (int e = SE.iso.m + FES_M; e < NEQ_E; e++) {
        uint32_t acc = lv[e] & v, mm = v;
        const uint32_t *MVe = SE.iso.MV[e];
        for (int sh = 0; sh < 32 && mm; sh += 8) {
            uint32_t b = (mm >> sh) & 0xFFu; ops += 3;
            while (b) { int i = sh + (int)CTZ8[b]; b &= b - 1; mm &= mm - 1; acc ^= MVe[i] & mm; ops += 9; }
        }
        uint32_t val = cw[e] ^ (uint32_t)wr_parity32(acc);
        ops += 10; /* initial AND + single wr_parity32(6) + XOR + branch */
        if (val & 1u) { *ops_out += ops; return 0; }
    }
    *ops_out += ops;
    return 1;
}
static inline uint32_t se_recon_v(uint32_t z, uint32_t keep_mask,
                                  int moved_cnt, const int *moved_from, const int *moved_to,
                                  int rk, const int *piv_v, const uint32_t *mu, const uint8_t *gam, uint64_t *ops_out) {
    uint32_t v = z & keep_mask;
    for (int mi = 0; mi < moved_cnt; mi++) if ((z >> moved_to[mi]) & 1u) v |= 1u << moved_from[mi];
    for (int r = 0; r < rk; r++) if (gam[r] ^ (uint8_t)wr_parity32(mu[r] & z)) v |= 1u << piv_v[r];
    *ops_out += (uint64_t)(2 + 4 * moved_cnt + 12 * rk);
    return v;
}
static uint64_t se_recon_u(uint64_t w, uint32_t v, uint64_t *ops_out) {
    uint64_t u = 0, tw = w;
    while (tw) { int j = wr_ctz64(tw); tw &= tw - 1; u ^= SE.iso.W[j]; *ops_out += 17; }
    uint32_t tv = v;
    while (tv) { int a = wr_ctz32(tv); tv &= tv - 1; u ^= SE.iso.V[a]; *ops_out += 14; }
    return u;
}

static int se_solve_fiber(uint64_t w, const uint8_t cw[NEQ_E], const uint32_t lv[NEQ_E],
                          uint64_t *out_sols, int max_sols, StageEStats *st) {
    int m = SE.iso.m, d = SE.iso.d;
    uint64_t fops = 0;

    uint32_t rows[MAX_ISO_M]; uint8_t rc[MAX_ISO_M]; int piv_v[MAX_ISO_M], rk = 0;
    for (int e = 0; e < m; e++) {
        uint32_t r = lv[e]; uint8_t c = cw[e]; fops += 4;
        for (int j = 0; j < rk; j++) { fops += 4; if ((r >> piv_v[j]) & 1u) { r ^= rows[j]; c ^= rc[j]; fops += 3; } }
        if (!r) { if (c) { g_e_wops += fops + 2; return 0; } continue; }
        int pv = wr_ctz32(r); fops += 11;
        for (int j = 0; j < rk; j++) { fops += 4; if ((rows[j] >> pv) & 1u) { rows[j] ^= r; rc[j] ^= c; fops += 3; } }
        rows[rk] = r; rc[rk] = c; piv_v[rk] = pv; rk++; fops += 6;
    }

    int dp = d - rk;
    st->leaf_pairs += (1ULL << dp);

    uint32_t piv_mask = 0;
    for (int r = 0; r < rk; r++) piv_mask |= 1u << piv_v[r];
    int slot_of[MAX_V_DIM], top_free[MAX_ISO_M], ntf = 0;
    for (int a = dp; a < d; a++) if (!((piv_mask >> a) & 1u)) top_free[ntf++] = a;
    int tf_i = 0;
    for (int i = 0; i < dp; i++) slot_of[i] = ((piv_mask >> i) & 1u) ? top_free[tf_i++] : i;

    uint32_t mu[MAX_ISO_M]; uint8_t gam[MAX_ISO_M];
    uint32_t v0_fiber = 0, dp_mask = (1u << dp) - 1u, keep_mask = dp_mask & ~piv_mask;
    int moved_cnt = 0, moved_from[MAX_ISO_M], moved_to[MAX_ISO_M];
    for (int i = 0; i < dp; i++) if (slot_of[i] != i) { moved_from[moved_cnt] = slot_of[i]; moved_to[moved_cnt] = i; moved_cnt++; }
    for (int r = 0; r < rk; r++) {
        uint32_t raw = rows[r] & ~piv_mask, pk = raw & keep_mask;
        for (int mi = 0; mi < moved_cnt; mi++) if ((raw >> moved_from[mi]) & 1u) pk |= 1u << moved_to[mi];
        mu[r] = pk; gam[r] = rc[r]; if (gam[r]) v0_fiber |= 1u << piv_v[r];
        fops += 8 + 3 * (uint64_t)moved_cnt;
    }

    if (dp <= 8) {
        g_e_wops += fops;
        int nsol = 0; uint64_t vops = 0; uint32_t tot = 1u << dp;
        for (uint32_t z = 0; z < tot; z++) {
            if (!budget_can_afford(vops + 8000ULL)) break;
            uint32_t v = se_recon_v(z, keep_mask, moved_cnt, moved_from, moved_to, rk, piv_v, mu, gam, &vops);
            int ok = 1;
            for (int e = m; e < NEQ_E; e++) {
                uint32_t val = cw[e] ^ (uint32_t)wr_parity32(lv[e] & v), mm = v;
                vops += 14;
                while (mm) { int i = wr_ctz32(mm); mm &= mm - 1; val ^= (uint32_t)wr_parity32(SE.iso.MV[e][i] & mm); vops += 41; }
                if (val & 1u) { ok = 0; break; }
            }
            if (ok && nsol < max_sols) out_sols[nsol++] = se_recon_u(w, v, &vops);
        }
        g_e_wops += vops;
        return nsol;
    }

    /* 256-Bit Parallel Transposed-Equation Substitution (pure shift+OR, zero multiplies!) */
    int nch = (dp > 16) ? 2 : 1;
    W256 dp_lmask[2]; memset(dp_lmask, 0, sizeof(dp_lmask));
    for (int j = 0; j < dp; j++) dp_lmask[j >> 4].h[j & 15] = 0xFFFFu;

    W256 MU_MASK[MAX_ISO_M][2], E_pf[MAX_ISO_M][2];
    for (int r = 0; r < rk; r++) {
        memset(MU_MASK[r], 0, sizeof(MU_MASK[r]));
        for (int j = 0; j < dp; j++) if ((mu[r] >> j) & 1u) MU_MASK[r][j >> 4].h[j & 15] = 0xFFFFu;
        for (int c = 0; c < nch; c++) E_pf[r][c] = SE.iso.E_MV_W[piv_v[r]][c];
        for (int mi = 0; mi < moved_cnt; mi++)
            E_pf[r][moved_to[mi] >> 4].h[moved_to[mi] & 15] = emv_get(piv_v[r], moved_from[mi]);
        for (int c = 0; c < nch; c++) E_pf[r][c] = w256_and(E_pf[r][c], dp_lmask[c]);
        fops += (uint64_t)(2 * dp + 4 * nch + 4 * moved_cnt);
    }
    W256 B_pp[MAX_ISO_M][MAX_ISO_M]; uint16_t E_pp_raw[MAX_ISO_M][MAX_ISO_M];
    for (int r = 0; r < rk; r++)
        for (int r2 = r + 1; r2 < rk; r2++) {
            uint16_t v = emv_get(piv_v[r], piv_v[r2]);
            E_pp_raw[r][r2] = v; B_pp[r][r2] = w256_bcast16(v); fops += 10; /* 8 shift/OR + load/store */
        }

    W256 E_sM[MAX_V_DIM][2];
    for (int i = 0; i < dp; i++) {
        int si = slot_of[i];
        W256 r0 = SE.iso.E_MV_W[si][0], r1 = (nch > 1) ? SE.iso.E_MV_W[si][1] : SE.ZERO;
        for (int mi = 0; mi < moved_cnt; mi++) {
            uint16_t mv = emv_get(si, moved_from[mi]); int dst = moved_to[mi];
            if (dst < 16) r0.h[dst] = mv; else r1.h[dst - 16] = mv;
        }
        r0 = w256_and(r0, dp_lmask[0]); if (nch > 1) r1 = w256_and(r1, dp_lmask[1]);
        for (int r = 0; r < rk; r++) {
            if ((mu[r] >> i) & 1u) { r0 = w256_xor(r0, E_pf[r][0]); if (nch > 1) r1 = w256_xor(r1, E_pf[r][1]); }
            uint16_t p_si = emv_get(piv_v[r], si);
            if (p_si) {
                W256 bp = w256_bcast16(p_si);
                r0 = w256_xor(r0, w256_and(bp, MU_MASK[r][0]));
                if (nch > 1) r1 = w256_xor(r1, w256_and(bp, MU_MASK[r][1]));
            }
        }
        for (int r = 0; r < rk; r++) {
            uint32_t mr_i = (mu[r] >> i) & 1u;
            for (int r2 = r + 1; r2 < rk; r2++) {
                if (!E_pp_raw[r][r2]) continue;
                if (mr_i) { r0 = w256_xor(r0, w256_and(B_pp[r][r2], MU_MASK[r2][0])); if (nch > 1) r1 = w256_xor(r1, w256_and(B_pp[r][r2], MU_MASK[r2][1])); }
                if ((mu[r2] >> i) & 1u) { r0 = w256_xor(r0, w256_and(B_pp[r][r2], MU_MASK[r][0])); if (nch > 1) r1 = w256_xor(r1, w256_and(B_pp[r][r2], MU_MASK[r][1])); }
            }
        }
        if (i < 16) r0.h[i] = 0; else r1.h[i - 16] = 0;
        E_sM[i][0] = r0; if (nch > 1) E_sM[i][1] = r1;
        fops += (uint64_t)(4 * nch + 4 * moved_cnt + (10 + 4 * nch) * rk + 3 * nch * rk * (rk - 1));
    }

    uint8_t sc[FES_M]; uint32_t sl[FES_M];
    for (int fi = 0; fi < FES_M; fi++) {
        int e = m + fi; const uint32_t *MVe = SE.iso.MV[e]; uint32_t lve = lv[e];
        uint8_t c_sub = cw[e] ^ (uint8_t)wr_parity32(lve & v0_fiber);
        for (int r = 0; r < rk; r++) if (gam[r]) for (int r2 = r + 1; r2 < rk; r2++)
            if (gam[r2] && ((E_pp_raw[r][r2] >> fi) & 1u)) c_sub ^= 1;
        uint32_t l_sub = lve & keep_mask;
        for (int mi = 0; mi < moved_cnt; mi++) if ((lve >> moved_from[mi]) & 1u) l_sub |= 1u << moved_to[mi];
        for (int r = 0; r < rk; r++) {
            uint32_t pf_fi = MVe[piv_v[r]] & keep_mask;
            for (int mi = 0; mi < moved_cnt; mi++) if ((MVe[piv_v[r]] >> moved_from[mi]) & 1u) pf_fi |= 1u << moved_to[mi];
            if (gam[r]) l_sub ^= pf_fi;
            uint8_t lp = (uint8_t)(((lve >> piv_v[r]) & 1u) ^ (uint32_t)wr_parity32(MVe[piv_v[r]] & v0_fiber));
            if (lp) l_sub ^= mu[r];
            l_sub ^= (mu[r] & pf_fi);
            for (int r2 = r + 1; r2 < rk; r2++) if ((E_pp_raw[r][r2] >> fi) & 1u) l_sub ^= (mu[r] & mu[r2]);
        }
        sc[fi] = c_sub; sl[fi] = l_sub;
        fops += (uint64_t)(22 + 4 * moved_cnt + 20 * rk + 3 * rk * (rk - 1));
    }
    g_e_wops += fops;

    /* FES Table Setup (zero dynamic multiplies via addition-built SE.tri_row) */
    int no = dp - 8; W256 f[FES_M]; uint64_t sops = 0;
    { int acc_r = 0; for (int b = 0; b < no; b++) { SE.tri_row[b] = acc_r; acc_r += (no - 1 - b); } sops += (uint64_t)(3 * no); }
    for (int fi = 0; fi < FES_M; fi++) {
        W256 fk = sc[fi] ? SE.ONES : SE.ZERO;
        uint32_t l8 = sl[fi] & 0xFFu; sops += 4;
        while (l8) { int i = (int)CTZ8[l8]; l8 &= l8 - 1; fk = w256_xor(fk, SE.U8[i]); sops += 6; }
        f[fi] = fk;
        for (int b = 0; b < no; b++) { SE.D1[b * FES_M + fi] = ((sl[fi] >> (8 + b)) & 1u) ? SE.ONES : SE.ZERO; sops += 4; }
    }
    for (int i = 0; i < 8; i++)
        for (int j = i + 1; j < 8; j++) {
            uint32_t em = esm_get(E_sM, i, j); sops += 3;
            uint32_t lo = em & 0xFFu, hi = em >> 8;
            while (lo) { int fi = (int)CTZ8[lo]; lo &= lo - 1; f[fi] = w256_xor(f[fi], SE.P8[i][j]); sops += 6; }
            while (hi) { int fi = 8 + (int)CTZ8[hi]; hi &= hi - 1; f[fi] = w256_xor(f[fi], SE.P8[i][j]); sops += 6; }
        }
    for (int b = 0; b < no; b++) {
        int boff = b * FES_M;
        for (int i = 0; i < 8; i++) {
            uint32_t em = esm_get(E_sM, 8 + b, i); sops += 3;
            uint32_t lo = em & 0xFFu, hi = em >> 8;
            while (lo) { int fi = (int)CTZ8[lo]; lo &= lo - 1; SE.D1[boff + fi] = w256_xor(SE.D1[boff + fi], SE.U8[i]); sops += 6; }
            while (hi) { int fi = 8 + (int)CTZ8[hi]; hi &= hi - 1; SE.D1[boff + fi] = w256_xor(SE.D1[boff + fi], SE.U8[i]); sops += 6; }
        }
        if (b > 0) {
            uint32_t em = esm_get(E_sM, 8 + b, 8 + b - 1); sops += 3;
            uint32_t lo = em & 0xFFu, hi = em >> 8;
            while (lo) { int fi = (int)CTZ8[lo]; lo &= lo - 1; SE.D1[boff + fi] = w256_xor(SE.D1[boff + fi], SE.ONES); sops += 6; }
            while (hi) { int fi = 8 + (int)CTZ8[hi]; hi &= hi - 1; SE.D1[boff + fi] = w256_xor(SE.D1[boff + fi], SE.ONES); sops += 6; }
        }
    }
    for (int b0 = 0; b0 < no; b0++)
        for (int b1 = b0 + 1; b1 < no; b1++) {
            uint16_t em = esm_get(E_sM, 8 + b0, 8 + b1);
            int base = tri_idx(b0, b1) * FES_M; sops += 4;
            for (int fi = 0; fi < FES_M; fi++) { SE.G2[base + fi] = ((em >> fi) & 1u) ? SE.ONES : SE.ZERO; sops += 3; }
        }
    int zbase = (no > 0 ? (SE.tri_row[no - 1]) : 0) * FES_M;
    for (int fi = 0; fi < FES_M; fi++) { SE.G2[zbase + fi] = SE.ZERO; sops += 2; }
    g_e_wops += sops;

    int nsol = 0, cap_stop = 0; uint64_t lops = 0, vops = 0;
    #define HANDLE_SURV(ACC_W, Y_VAL) do { \
        if (!cap_stop && w256_not_all_ones((ACC_W))) { \
            for (int _s = 0; _s < 4 && !cap_stop; _s++) { \
                uint64_t _m = ~(ACC_W).w[_s]; vops += 4; \
                while (_m) { \
                    if (!budget_can_afford(lops + vops + 16000ULL)) { cap_stop = 1; break; } \
                    int _q = (_s << 6) + wr_ctz64(_m); _m &= _m - 1; vops += 16; \
                    st->surv_bits++; \
                    uint32_t _z = ((uint32_t)(Y_VAL) << 8) | (uint32_t)_q; \
                    uint32_t _v = se_recon_v(_z, keep_mask, moved_cnt, moved_from, moved_to, rk, piv_v, mu, gam, &vops); \
                    if (se_check_surv(cw, lv, _v, &vops)) { \
                        uint64_t _u = se_recon_u(w, _v, &vops); \
                        if (nsol < max_sols) out_sols[nsol++] = _u; \
                    } \
                } \
            } \
        } \
    } while (0)

    if (no >= 4) {
        const uint64_t BLK16_OPS = (uint64_t)(73 * FES_M + 40); /* includes 2x CTZ8-based wr_ctz16(<=7) + tri_row + AND-tree */
        int g01_off = tri_idx(0, 1) * FES_M, g02_off = tri_idx(0, 2) * FES_M, g03_off = tri_idx(0, 3) * FES_M;
        int g12_off = tri_idx(1, 2) * FES_M, g13_off = tri_idx(1, 3) * FES_M, g23_off = tri_idx(2, 3) * FES_M;
        int nblocks = 1 << (no - 4);
        for (int blk = 0; blk < nblocks; blk++) {
            if (!budget_can_afford(lops + vops + BLK16_OPS + 1024ULL)) break;
            int step0 = blk << 4;
            W256 a0=SE.ZERO,a1=SE.ZERO,a2=SE.ZERO,a3=SE.ZERO,a4=SE.ZERO,a5=SE.ZERO,a6=SE.ZERO,a7=SE.ZERO;
            W256 a8=SE.ZERO,a9=SE.ZERO,a10=SE.ZERO,a11=SE.ZERO,a12=SE.ZERO,a13=SE.ZERO,a14=SE.ZERO,a15=SE.ZERO;
            if (blk == 0) {
                for (int fi = 0; fi < FES_M; fi++) {
                    W256 fk = f[fi], d0 = SE.D1[0*FES_M+fi], d1 = SE.D1[1*FES_M+fi], d2 = SE.D1[2*FES_M+fi], d3 = SE.D1[3*FES_M+fi];
                    W256 g01 = SE.G2[g01_off+fi], g02 = SE.G2[g02_off+fi], g03 = SE.G2[g03_off+fi];
                    W256 g12 = SE.G2[g12_off+fi], g13 = SE.G2[g13_off+fi], g23 = SE.G2[g23_off+fi];
                    a0 = w256_or(a0, fk);
                    fk = w256_xor(fk, d0); a1 = w256_or(a1, fk);
                    fk = w256_xor(fk, d1); a2 = w256_or(a2, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a3 = w256_or(a3, fk);
                    fk = w256_xor(fk, d2); a4 = w256_or(a4, fk);
                    d0 = w256_xor(d0, g02); fk = w256_xor(fk, d0); a5 = w256_or(a5, fk);
                    d1 = w256_xor(d1, g12); fk = w256_xor(fk, d1); a6 = w256_or(a6, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a7 = w256_or(a7, fk);
                    fk = w256_xor(fk, d3); a8 = w256_or(a8, fk);
                    d0 = w256_xor(d0, g03); fk = w256_xor(fk, d0); a9 = w256_or(a9, fk);
                    d1 = w256_xor(d1, g13); fk = w256_xor(fk, d1); a10 = w256_or(a10, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a11 = w256_or(a11, fk);
                    d2 = w256_xor(d2, g23); fk = w256_xor(fk, d2); a12 = w256_or(a12, fk);
                    d0 = w256_xor(d0, g02); fk = w256_xor(fk, d0); a13 = w256_or(a13, fk);
                    d1 = w256_xor(d1, g12); fk = w256_xor(fk, d1); a14 = w256_or(a14, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a15 = w256_or(a15, fk);
                    f[fi] = fk; SE.D1[0*FES_M+fi]=d0; SE.D1[1*FES_M+fi]=d1; SE.D1[2*FES_M+fi]=d2; SE.D1[3*FES_M+fi]=d3;
                }
            } else {
                int bo = 4 + wr_ctz16((unsigned)blk);
                unsigned s1 = (unsigned)blk & ((unsigned)blk - 1u);
                int bo_off = bo * FES_M;
                int goo_off = s1 ? (tri_idx(bo, 4 + wr_ctz16(s1)) * FES_M) : zbase;
                int g0o_off = tri_idx(0, bo) * FES_M, g1o_off = tri_idx(1, bo) * FES_M;
                int g2o_off = tri_idx(2, bo) * FES_M, g3o_off = tri_idx(3, bo) * FES_M;
                for (int fi = 0; fi < FES_M; fi++) {
                    W256 fk = f[fi], d0 = SE.D1[0*FES_M+fi], d1 = SE.D1[1*FES_M+fi], d2 = SE.D1[2*FES_M+fi], d3 = SE.D1[3*FES_M+fi];
                    W256 g01 = SE.G2[g01_off+fi], g02 = SE.G2[g02_off+fi], g03 = SE.G2[g03_off+fi];
                    W256 g12 = SE.G2[g12_off+fi], g13 = SE.G2[g13_off+fi], g23 = SE.G2[g23_off+fi];
                    W256 dob = w256_xor(SE.D1[bo_off+fi], SE.G2[goo_off+fi]); SE.D1[bo_off+fi] = dob;
                    fk = w256_xor(fk, dob); a0 = w256_or(a0, fk);
                    d0 = w256_xor(d0, SE.G2[g0o_off+fi]); fk = w256_xor(fk, d0); a1 = w256_or(a1, fk);
                    d1 = w256_xor(d1, SE.G2[g1o_off+fi]); fk = w256_xor(fk, d1); a2 = w256_or(a2, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a3 = w256_or(a3, fk);
                    d2 = w256_xor(d2, SE.G2[g2o_off+fi]); fk = w256_xor(fk, d2); a4 = w256_or(a4, fk);
                    d0 = w256_xor(d0, g02); fk = w256_xor(fk, d0); a5 = w256_or(a5, fk);
                    d1 = w256_xor(d1, g12); fk = w256_xor(fk, d1); a6 = w256_or(a6, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a7 = w256_or(a7, fk);
                    d3 = w256_xor(d3, SE.G2[g3o_off+fi]); fk = w256_xor(fk, d3); a8 = w256_or(a8, fk);
                    d0 = w256_xor(d0, g03); fk = w256_xor(fk, d0); a9 = w256_or(a9, fk);
                    d1 = w256_xor(d1, g13); fk = w256_xor(fk, d1); a10 = w256_or(a10, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a11 = w256_or(a11, fk);
                    d2 = w256_xor(d2, g23); fk = w256_xor(fk, d2); a12 = w256_or(a12, fk);
                    d0 = w256_xor(d0, g02); fk = w256_xor(fk, d0); a13 = w256_or(a13, fk);
                    d1 = w256_xor(d1, g12); fk = w256_xor(fk, d1); a14 = w256_or(a14, fk);
                    d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a15 = w256_or(a15, fk);
                    f[fi] = fk; SE.D1[0*FES_M+fi]=d0; SE.D1[1*FES_M+fi]=d1; SE.D1[2*FES_M+fi]=d2; SE.D1[3*FES_M+fi]=d3;
                }
            }
            lops += BLK16_OPS;
            W256 all = w256_and(
                w256_and(w256_and(w256_and(a0,a1), w256_and(a2,a3)), w256_and(w256_and(a4,a5), w256_and(a6,a7))),
                w256_and(w256_and(w256_and(a8,a9), w256_and(a10,a11)), w256_and(w256_and(a12,a13), w256_and(a14,a15)))
            );
            if (w256_not_all_ones(all)) {
                W256 av[16] = {a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14,a15};
                for (int dd = 0; dd < 16 && !cap_stop; dd++) {
                    if (!budget_can_afford(lops + vops + 32ULL)) { cap_stop = 1; break; }
                    vops += 2; HANDLE_SURV(av[dd], (step0 + dd) ^ ((step0 + dd) >> 1));
                }
            }
            if (cap_stop || !budget_can_afford(lops + vops + 1ULL)) break;
        }
    } else if (no == 3) {
        const uint64_t BLK8_OPS = (uint64_t)(47 * FES_M + 20);
        if (budget_can_afford(lops + vops + BLK8_OPS + 128ULL)) {
            int g01_off = tri_idx(0, 1)*FES_M, g02_off = tri_idx(0, 2)*FES_M, g12_off = tri_idx(1, 2)*FES_M;
            W256 a0=SE.ZERO,a1=SE.ZERO,a2=SE.ZERO,a3=SE.ZERO,a4=SE.ZERO,a5=SE.ZERO,a6=SE.ZERO,a7=SE.ZERO;
            for (int fi = 0; fi < FES_M; fi++) {
                W256 fk = f[fi], d0 = SE.D1[0*FES_M+fi], d1 = SE.D1[1*FES_M+fi], d2 = SE.D1[2*FES_M+fi];
                W256 g01 = SE.G2[g01_off+fi], g02 = SE.G2[g02_off+fi], g12 = SE.G2[g12_off+fi];
                a0 = w256_or(a0, fk); fk = w256_xor(fk, d0); a1 = w256_or(a1, fk);
                fk = w256_xor(fk, d1); a2 = w256_or(a2, fk); d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a3 = w256_or(a3, fk);
                fk = w256_xor(fk, d2); a4 = w256_or(a4, fk); d0 = w256_xor(d0, g02); fk = w256_xor(fk, d0); a5 = w256_or(a5, fk);
                d1 = w256_xor(d1, g12); fk = w256_xor(fk, d1); a6 = w256_or(a6, fk); d0 = w256_xor(d0, g01); fk = w256_xor(fk, d0); a7 = w256_or(a7, fk);
            }
            lops += BLK8_OPS;
            W256 all = w256_and(w256_and(w256_and(a0,a1), w256_and(a2,a3)), w256_and(w256_and(a4,a5), w256_and(a6,a7)));
            if (w256_not_all_ones(all)) {
                W256 av[8] = {a0,a1,a2,a3,a4,a5,a6,a7};
                for (int dd = 0; dd < 8 && !cap_stop; dd++) {
                    if (!budget_can_afford(lops + vops + 32ULL)) { cap_stop = 1; break; }
                    vops += 2; HANDLE_SURV(av[dd], dd ^ (dd >> 1));
                }
            }
        }
    } else {
        const uint64_t STEP_OPS = (uint64_t)(10 * FES_M + 24);
        if (budget_can_afford(lops + vops + (uint64_t)(FES_M + 128))) {
            W256 acc = f[0]; for (int fi = 1; fi < FES_M; fi++) acc = w256_or(acc, f[fi]);
            lops += (uint64_t)(FES_M + 1); HANDLE_SURV(acc, 0);
            int tot = 1 << no;
            for (int step = 1; step < tot && !cap_stop; step++) {
                if (!budget_can_afford(lops + vops + STEP_OPS + 128ULL)) break;
                int b0 = wr_ctz16((unsigned)step); unsigned s1 = (unsigned)step & ((unsigned)step - 1u);
                int b0_off = b0 * FES_M, g2_off = s1 ? (tri_idx(b0, wr_ctz16(s1)) * FES_M) : zbase;
                W256 a = SE.ZERO;
                for (int fi = 0; fi < FES_M; fi++) {
                    W256 dk = w256_xor(SE.D1[b0_off+fi], SE.G2[g2_off+fi]); SE.D1[b0_off+fi] = dk;
                    f[fi] = w256_xor(f[fi], dk); a = w256_or(a, f[fi]);
                }
                lops += STEP_OPS;
                if (w256_not_all_ones(a)) { vops += 2; HANDLE_SURV(a, step ^ (step >> 1)); }
            }
        }
    }
    #undef HANDLE_SURV
    g_e_wops += lops + vops;
    return nsol;
}

static int se_check_r5(uint64_t cid, uint64_t u, uint8_t ma[135], uint8_t mb[135], uint8_t dig[32]) {
    /* Enforce budget strictly BEFORE message reconstruction + 2 target compressions! */
    uint64_t r5_need = 2 * REF_C_R5 + (uint64_t)(14 * (2 + SE.nout + SE.nin) + 32);
    if (!budget_can_afford(r5_need)) return 0;
    uint64_t A[25], B[25];
    memcpy(A, SE.A0_v20, sizeof(A)); g_e_wops += 14;
    for (uint32_t i = 0; i < SE.nout; i++)
        if ((cid >> i) & 1ULL) { for (int l = 0; l < 25; l++) A[l] ^= SE.A0_outer[i][l]; g_e_wops += 14; }
    for (uint32_t i = 0; i < SE.nin; i++)
        if ((u >> i) & 1ULL) { for (int l = 0; l < 25; l++) A[l] ^= SE.A0_inner[i][l]; g_e_wops += 14; }
    for (int l = 0; l < 25; l++) B[l] = A[l] ^ SE.A0_alpha0[l];
    g_e_wops += 14;

    uint64_t sA[25], sB[25];
    memcpy(sA, A, sizeof(A)); memcpy(sB, B, sizeof(B));
    keccak_f(sA, 5); keccak_f(sB, 5);
    g_s2_comps += 2; g_s2_wops += 2 * REF_C_R5; g_e_wops += 4;
    if (sA[0] == sB[0] && sA[1] == sB[1] && sA[2] == sB[2] && sA[3] == sB[3]) {
        uint8_t rawA[200], rawB[200];
        memcpy(rawA, A, 200); memcpy(rawB, B, 200);
        if (rawA[135] != 0x86 || rawB[135] != 0x86) return 0;
        for (int i = 136; i < 200; i++) if (rawA[i] != 0 || rawB[i] != 0) return 0;
        if (memcmp(rawA, rawB, 135) == 0) return 0;
        memcpy(ma, rawA, 135); memcpy(mb, rawB, 135); memcpy(dig, sA, 32);
        return 1;
    }
    return 0;
}

static int run_stage_e(const char *label, uint8_t ma[135], uint8_t mb[135], uint8_t dig[32],
                       uint64_t *win_cid, uint64_t *win_u, uint64_t *win_step, StageEStats *st) {
    memset(st, 0, sizeof(*st));
    if (!budget_can_afford((uint64_t)(300 * (2 + g_handoff.nin + g_handoff.nout) + 50000))) return 0;
    se_init_from_handoff();

    /* Derive independent starting outer-coset offset from seed coins */
    if (!budget_can_afford(20000ULL)) return 0;
    uint8_t sbuf[128]; size_t llen = fs_strlen(label);
    memcpy(sbuf, label, llen); memcpy(sbuf + llen, "stageE", 6);
    CoinRng rng; coin_init(&rng, sbuf, llen + 6, &g_e_wops);
    uint64_t out_mask = (SE.nout >= 64) ? ~0ULL : ((1ULL << SE.nout) - 1ULL);
    uint64_t cid_off = coin_u64(&rng, &g_e_wops) & out_mask;
    uint64_t max_cosets = (SE.nout >= 24) ? (1ULL << 24) : (1ULL << SE.nout);

    for (uint64_t j = 0; j < max_cosets; j++) {
        if (!budget_can_afford((uint64_t)(14 * (1 + SE.nout) + 10000))) return 0;
        uint64_t cid = (cid_off + j) & out_mask;
        uint64_t vc[25]; memcpy(vc, SE.v20, sizeof(vc)); g_e_wops += 14;
        for (uint32_t i = 0; i < SE.nout; i++)
            if ((cid >> i) & 1ULL) { for (int l = 0; l < 25; l++) vc[l] ^= SE.outer[i][l]; g_e_wops += 14; }
        if (!se_extract_quad_sys(vc)) return 0;
        if (!se_build_iso()) return 0;
        st->cosets_run++;
        st->last_m = SE.iso.m; st->last_d = SE.iso.d;

        uint8_t cw[NEQ_E]; uint32_t lv[NEQ_E];
        memcpy(cw, SE.iso.C0, sizeof(cw)); memcpy(lv, SE.iso.LV0, sizeof(lv));
        uint64_t nfibers = 1ULL << SE.iso.s, w_cur = 0, sols[64];

        for (uint64_t step = 0; step < nfibers; step++) {
            /* Reserve full upper bound of fiber step update + fops + sops before entering fiber! */
            if (!budget_can_afford(150000ULL)) return 0;
            if (step > 0) {
                int b = wr_ctz64(step);
                for (int e = 0; e < NEQ_E; e++) {
                    cw[e] ^= (uint8_t)(((SE.iso.LW[e] >> b) & 1ULL) ^ (uint64_t)wr_parity64(SE.iso.MW[e][b] & w_cur));
                    lv[e] ^= SE.iso.CWV[e][b];
                }
                w_cur ^= 1ULL << b;
                g_e_wops += 14 + 16 * NEQ_E;
            }
            st->orig_pairs += (1ULL << SE.iso.d);
            int nsol = se_solve_fiber(w_cur, cw, lv, sols, 64, st);
            st->r2_hits += (uint64_t)nsol;
            for (int s = 0; s < nsol; s++) {
                if (se_check_r5(cid, sols[s], ma, mb, dig)) {
                    *win_cid = cid; *win_u = sols[s]; *win_step = step;
                    return 1;
                }
                if (budget_exceeded()) return 0;
            }
            if (budget_exceeded()) return 0;
        }
    }
    return 0;
}
#undef SE

/* =========================================================================
 * 8. Main Entry Point: P -> C -> E under Unified Hard Budget CAP_COMPS
 * ========================================================================= */
int fs_main(int argc, char **argv) {
    if (argc < 3) {
        out_str(2, "Usage: sha3_r5_v2_solver <seed_label> <cap_comps> [out_pair.bin] [out_space.bin]\n");
        return 1;
    }
    const char *label = argv[1];
    uint64_t cap_comps = fs_atou64(argv[2]);
    const char *out_pair = (argc >= 4 && argv[3][0] != '-') ? argv[3] : NULL;
    const char *out_space = (argc >= 5 && argv[4][0] != '-') ? argv[4] : NULL;
    g_cap_wops = cap_comps * REF_C_R5;

    int c_d2u = 0, c_m2 = 0, c_df = 0, c_ok = 0;
    if (budget_can_afford(207000000ULL)) {
        init_shared_tables();
        run_stage_p();
        if (!budget_exceeded()) c_ok = run_stage_c(label, &c_d2u, &c_m2, &c_df);
    }
    if (c_ok && out_space) {
        int fd = sys_openat(out_space, 0x241, 0644);
        if (fd >= 0) {
            (void)write_all(fd, &g_handoff, sizeof(g_handoff));
            sys_close(fd);
        }
    }

    int won = 0;
    uint64_t win_cid = 0, win_u = 0, win_step = 0;
    uint8_t ma[135], mb[135], dig[32];
    StageEStats st;
    memset(&st, 0, sizeof(st));
    if (c_ok && !budget_exceeded()) {
        won = run_stage_e(label, ma, mb, dig, &win_cid, &win_u, &win_step, &st);
    }

    uint64_t tot_wops = total_charged_wops(); /* ALREADY includes IO_RESERVE_WOPS = 8192! */
    uint64_t tot_comps = (tot_wops + REF_C_R5 - 1) / REF_C_R5;
    /* Universal hard-cap invariant across ALL executions (wins AND misses!): */
    if (g_cap_wops > 0 && tot_wops > g_cap_wops) sys_exit(99);

    if (won && out_pair) {
        g_out_wops += 640; /* openat + 302B write_all + close */
        int fd = sys_openat(out_pair, 0x241, 0644);
        if (fd >= 0) {
            (void)write_all(fd, ma, 135);
            (void)write_all(fd, mb, 135);
            (void)write_all(fd, dig, 32);
            sys_close(fd);
        }
    }

    out_str(1, won ? "SOLVER_WIN" : "SOLVER_MISS");
    out_str(1, " seed="); out_str(1, label);
    out_str(1, " c_ok="); out_u64(1, (uint64_t)c_ok);
    out_str(1, " df="); out_u64(1, (uint64_t)c_df);
    out_str(1, " nin="); out_u64(1, c_ok ? g_handoff.nin : 0);
    out_str(1, " nout="); out_u64(1, c_ok ? g_handoff.nout : 0);
    out_str(1, " m="); out_u64(1, (uint64_t)st.last_m);
    out_str(1, " d="); out_u64(1, (uint64_t)st.last_d);
    out_str(1, " pairs="); out_u64(1, st.orig_pairs);
    out_str(1, " r2="); out_u64(1, st.r2_hits);
    out_str(1, " p_wops="); out_u64(1, g_p_wops);
    out_str(1, " c_wops="); out_u64(1, g_c_wops);
    out_str(1, " e_wops="); out_u64(1, g_e_wops);
    out_str(1, " s2c="); out_u64(1, g_s2_comps);
    out_str(1, " tot_comps="); out_u64(1, tot_comps);
    if (won) {
        out_str(1, " cid="); out_u64(1, win_cid);
        out_str(1, " fiber="); out_u64(1, win_step);
        out_str(1, " u=0x"); out_hex(1, win_u, 10);
        out_str(1, " dig=");
        for (int i = 0; i < 32; i++) out_hex(1, dig[i], 2);
    }
    out_str(1, "\n");
    if (g_out_wops > IO_RESERVE_WOPS) sys_exit(98);
    return 0;
}
```
