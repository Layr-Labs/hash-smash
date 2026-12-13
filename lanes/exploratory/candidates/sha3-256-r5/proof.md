# Ordinary Collision Attack on 5-Round Prefix SHA3-256 in 17.28772 Bits (`< 1 MiB` Memory, Zero Advice, Zero Preprocessing)

## 1. Executive Summary and Resource Claim

We present a complete, self-contained, zero-advice, zero-preprocessing classical probabilistic ordinary collision attack on the organizer-selected target **`sha3-256-r5-prefix-v1`** (5-round prefix SHA3-256, `C(5) = 1,355` 256-bit Word-RAM primitive operations per compression under **`collision-frontier-v5`** and **`hashsmash-scalar-tm-v1`**).

| Resource / Metric | Claimed Value | Derivation / Evidence |
| --- | --- | --- |
| Target profile | `sha3-256-r5-prefix-v1` | FIPS 202 SHA3-256, prefix rounds `0..4`, `r = 1088`, `c = 512`, suffix `0x06`, 256-bit digest |
| Attack class | `ordinary-collision` | Distinct 271-byte two-block messages `msgA != msgB`, `H(msgA) == H(msgB)` on all 256 bits |
| Per-trial hard work cap | `160,000` compressions | `216,800,000` 256-bit Word-RAM primitives (`C(5) = 1,355`); `0 / 2,400` cap overruns across all frozen v2.2 runs (`max = 216,784,728`) |
| `time_log2` | **`17.28772`** | `log2(160,000) = 17.287712380`, rounded UP conservatively to `17.28772` (`2^17.28772 = 160,000.85 > 160,000`) |
| `memory_log2_bytes` | **`20`** | Unified worst-case memory `993,288 B` (`970.01 KiB`, page-aligned Mach-O + worst-case call-graph stack + heap + additive `WordRAM256` aux/padding tables; `<= 1,033,574 B` even with full 32-B word-widening deltas) `< 1,048,576 B = 2^20 B` |
| `preprocessing_log2` | **`0`** | Zero offline preprocessing; all differential trails, `theta^{-1}`, and tables are discovered online and charged |
| `nonuniform_advice_log2_bytes` | **`0`** | Zero hardcoded trails, cores, `M1` blocks, subspaces, or equation subsets; only FIPS 202 constants (`RHO`, `RC24`, `217 B`) and elementary arithmetic/`chi_5`/accounting tables (`__const = 878 B` total) |
| `success_probability` | **`0.40`** | Dual 600-trial logged campaigns (`300/600` OS `/dev/urandom` + `249/600` `SHA3-256` = **`549/1,200 = 45.75%`**, 99% CP CI `[0.420270, 0.495071]`, LB `> 0.40`), grand total across all `2,400` frozen-v2.2 trials **`1,081/2,400 = 45.04%`** (99% CP CI `[0.424169, 0.476863]`), PLUS **`24` unselected organizer-executed live end-to-end Docker trials** (`r5-e2e-live-batch-0..7`, zero stored subspaces) |
| Normalized scalar score | **`17.28772`** | `time_log2 + max(0, memory_log2_bytes - 20) = 17.28772 + 0 = 17.28772` (`110.71` bits below nominal `128.0`) |

### Frozen Source and Artifact Integrity (v2.2)

- **Verbatim C99 reference solver** (included in full in Appendix A): `sha3_r5_solver.c` (`215,797 B`), SHA-256 `b0bad18948d6bd9d78e95707a32cad250e7e812fd90ec660b051f091c8d4ee7f`. Verified bit-for-bit identical across all five compiler configurations (`-O0`, `-O2`, `-O3`, `-O2 -mgeneral-regs-only -fno-builtin`, and `-fsanitize=address,undefined` with 0 warnings and 0 sanitizer errors). All per-trial randomness uses **charged FIPS 202 `SHAKE256` (`Keccak-p[1600, 24]`)** (zero `xs64` anywhere in the solver), verified bit-for-bit identical to Python `hashlib.shake_256`. Stage E's R2 hit buffer uses literal packed 7-word **`u256 r2_buf_B1_w[4][7]`** transposed directly via literal `pack4_7w` inside `flush_r2_batch4` (closing the buffer-layout gap with the `Reg16RAM` audit).
- **Audited ARM64 build** (`clang -O2 -mgeneral-regs-only -fno-builtin -Wall -Wextra -Werror`, zero warnings, zero `_bzero/_memcpy/_memset/_memcmp` imports): binary `sha3_r5_solver` (`219,408 B`), SHA-256 `1f8ac74db1bf5e86a449fde095f3a19c37aa04d64f85cdc051b8dd10466307e3`.
- **Attached collision witnesses**: 16 distinct verified 271-byte colliding pairs (`certificates/manifest.json`) drawn from the logged fresh OS `/dev/urandom` v2.2 campaign (4 each across `m in {10, 11, 12, 13}`), independently verified by `verifier/keccak.py:sha3_256(rounds=5)`.
- **Executable empirical harness**: `experiments/verify_r5.py` (`64,914 B <= 65,536 B`) + `experiments/manifest.json` (`12,258 B`, 11 deterministic `python-message-pairs-v1` experiments) with **ZERO stored subspaces and ZERO stored messages**:
  1. `r5-e2e-live-batch-0..7` (8 batches × 3 trials = **24 strictly unselected, single-attempt organizer-seeded live trials**): executes the complete zero-advice Stage P + charged FIPS 202 `SHAKE256` `M1` sculpting + Stage C (`A1d` hillclimb, 2-watched CDCL, `extract_v`) + Stage E (nested Dickson + 256-lane FES + R2/R4 filter) strictly under `CAP = 160,000` inside the organizer's Docker sandbox on fresh organizer seeds (every executed trial `0, 1, 2` appears directly in `checked_trial_preview`).
  2. `r5-stage-p-zero-advice`: verifies exact `theta^{-1} = T^{191}` on an organizer-seeded 1600-bit state, zero-advice core `#593` discovery, `beam = 16` (`m9 = 0xea2049`, `codim = 51`, `6` nested extensions), and live end-to-end collision recovery.
  3. `r5-wordram256-kernel-audit`: literal 16-register-enforced (`r[0..15]`) flat-1D 7-primitive `WordRAM256` VM auditing ALL **12** vectorized/rolled kernels (including **4-way 24-round `SHAKE256` `Keccak-p[1600, 24]`** at `10,682 <= 12,600` ops and direct 7-word `r2_buf_B1_w[4][7] -> pack4_7w` at `1,638 <= 1,650` ops) with bit-for-bit equivalence assertions, plus live VM-filtered collision recovery.
  4. `r5-algebraic-lemmas-and-stats`: exhaustive verification of `CAN_COLLIDE_R4`, `VL002_WT`, `KB10`, `W2_KILL`, exact log-gamma Clopper-Pearson intervals (`549/1,200` and `1,081/2,400`), and live collision recovery.
- *Line-reference convention*: All C source line citations in Sections 3–4 refer to `sha3_r5_solver.c` (1-indexed within Appendix A's fenced C block; add the Appendix A code-start line offset noted in its header to obtain `proof.md` line numbers). `claim.json` uses direct `proof.md` line numbers.

---

## 2. Exact Target Specification and Two-Block Message Construction

### 2.1 Target Profile (`sha3-256-r5-prefix-v1`)

We attack the exact 5-round prefix SHA3-256 sponge defined by `target-profiles/sha3-256-r5-prefix-v1.json` and `verifier/keccak.py:sha3_256`:

- **State**: `1600`-bit state `A[x, y, z]` (`x, y in {0..4}`, `z in {0..63}`), indexed in lane-major order `lane = x + 5*y` (`25` 64-bit little-endian lanes), initialized to all zeros.
- **Rate and capacity**: `r = 1088` bits (`17` lanes, `136` bytes), `c = 512` bits (`8` lanes, `64` bytes).
- **Round function**: Prefix rounds `rd = 0, 1, 2, 3, 4` of `Keccak-p[1600, 5]`:
  1. `theta`: `C[x] = xor_{y=0}^4 A[x + 5y]`, `D[x] = C[(x-1) mod 5] ^ rol64(C[(x+1) mod 5], 1)`, `A[x+5y] ^= D[x]`.
  2. `rho`: `A[l] = rol64(A[l], RHO[l])` using FIPS 202 offsets `RHO = [0,1,62,28,27, 36,44,6,55,20, 3,10,43,25,39, 41,45,15,21,8, 18,2,61,56,14]`.
  3. `pi`: `B[y + 5*((2x+3y) mod 5)] = A[x + 5y]`. We denote the linear layer `L = pi o rho o theta`.
  4. `chi`: `A[x + 5y] = B[x + 5y] ^ ((~B[((x+1) mod 5) + 5y]) & B[((x+2) mod 5) + 5y])`.
  5. `iota`: `A[0] ^= RC[rd]` with FIPS 202 prefix constants `RC[0..4] = {0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000, 0x000000000000808B}`.
- **Padding and squeeze**: Append SHA3 domain suffix `01` followed by `pad10*1` to a multiple of `136` bytes. For a **271-byte** message `M = M^{(0)} || M^{(1)}` (`|M^{(0)}| = 136` bytes, `|M^{(1)}| = 135` bytes), the single remaining byte of Block 1 receives `0x06 | 0x80 = 0x86` at byte index `135` (bits `56..63` of lane `16`). After absorbing Block 0 (`ST1 = Keccak-p[1600,5](M^{(0)} || 0^512)`) and Block 1 (`ST2 = Keccak-p[1600,5]((M^{(1)} || 0x86) ^ ST1[0..16] || ST1[17..24])`), the digest is the first `32` bytes (`ST2[0..3]`, little-endian).

### 2.2 Relation to Literature and Exact Conversion

Prior 5-round Keccak/SHA3-256 collision literature (Dinur-Dunkelman-Shamir 2012, Qiao-Song-Liu-Guo 2017, Guo-Liao-Liu-Yang 2020) introduced connector/linearization frameworks for 5-round `Keccak-256` (`0x01` padding) or 1-block `SHA3-256` (`0x06` padding) with asymptotic/heuristic complexity estimates around `2^{26}`–`2^{33}` compressions and offline trail search. Here we target **exact FIPS 202 5-round prefix SHA3-256** (`0x06` suffix, zero IV, prefix `RC[0..4]`) using 271-byte two-block messages where:
1. Both messages share an identical first block `M^{(0)} = M1[0..16]`, so both states enter Block 1 with identical capacity `ST1[17..24]` and identical padding-byte XOR constraint `(M_w[16] ^ ST1[16]) >> 56 == 0x86`.
2. Block 1 introduces a non-zero rate-only difference `DM[0..16] != 0` (`DM[16] >> 56 == 0` so byte `135` of both padded Block 1 inputs equals `0x86`), yielding `M_a = M_w`, `M_b = M_w ^ DM`, and distinct 271-byte messages `msgA != msgB` whose capacity difference entering Block 1 is identically zero.
3. Every offline step of prior literature (computing `theta^{-1}`, searching 2-round differential cores and 3-round hulls, finding the passive-row hypergraph linearization order, and sculpting `M1`) is replaced by **explicit online algorithms** executed and fully charged inside the per-trial `160,000`-compression cap.

---

## 3. Complete Mathematical and Algorithmic Specification

Each single-trial invocation `solve_seed(seed32, static_p_wops, cap_wops, stop_stage, res)` takes a **256-bit cryptographic seed `seed32[32]`** (either fresh OS `/dev/urandom` entropy, `SHA3-256`-derived domain-separated seeds, or organizer-supplied `sha256` seeds in `verify_r5.py`) and runs three sequential stages (**Stage P**, **Stage C**, **Stage E**) under a strict cumulative budget `g_wops_p + g_wops_c + g_wops_es + g_wops_ev <= 216,800,000` (`160,000 * 1,355`), enforced unconditionally before every atomic work step across both passing and failing paths (including per-step `cap_allows(25000ULL)` guards inside `propagate`, `analyze`, `bt_to`, `sat_solve`, and warm-CDCL blocking so cap overruns are structurally impossible).

All algorithmic coins within a trial are generated by **charged FIPS 202 `SHAKE256` (`Keccak-p[1600, 24]`, C lines 412–451)** with explicit domain-separation tags (`tag in {0, 1, 2, 3}` squeezed 4-way in parallel via `keccak_p_4way(24)` for `M1` sculpting, and `tag = 4` byte-buffered via `shake256_u8` for Stage C hillclimb/SAT randomization; zero `xs64` anywhere in the solver). Under the `collision-frontier-v5` random-word primitive model, a native algorithm could draw fresh uniform 256-bit words directly in 1 primitive op each; using and **fully charging** FIPS 202 `SHAKE256` strictly over-charges randomness generation (`+579,600` wops in Stage P and `+6,600` wops per 136-byte squeeze in Stage C) while ensuring deterministic cryptographic replay.

### 3.1 Stage P: Zero-Advice Online Structure Discovery and `SHAKE256` `M1` Sculpting

Stage P (`stage_p_init_static`, C lines 507–1260, plus `M1` sculpting in `solve_seed`, C lines 3561–3609) derives every algebraic table and differential structure from scratch using only `RHO`, `RC24`, and `chi_5`:

1. **FES Tables (`MASK_X`, `LUT4`, `LUT_XX`) and Exact `theta^{-1}` via `order(theta_C) = 192`** (C lines 659–705):
   We construct `MASK_X[8]`, `LUT4_LO/HI[16]`, and the 7-group quadratic lookup table `LUT_XX[7][16]` (`3,584 B`) for equation-major 256-bit FES initialization (C lines 659–686). On the `320`-bit column-parity space `GF(2)[x, z] / (x^5 - 1, z^64 - 1)`, the column-parity map `theta_C` acts as multiplication by `P(x, z) = 1 + x + x^4 z`. In characteristic `2`, `x^64 = x^4`, `(x^4)^64 = x^256 = x`, and `z^64 = 1`, so `P(x, z)^64 = 1 + x^4 + x = 1 + u` where `u = x + x^4`. Since `u^2 = x^2 + x^3` and `u^3 = (x + x^4)(x^2 + x^3) = u + u^2`, we have `(1 + u)^3 = 1`, proving `P(x, z)^{192} = 1` identically and `theta_C^{-1} = theta_C^{191}`. Iterating `invc <- invc[x] ^ invc[x-1] ^ rol64(invc[x+1], 1)` `191` times computes the exact `(0,0)` impulse response of `theta^{-1}`, and `(x,z)`-circulant rotation fills `TINV_COL` and `D2_COL`.

2. **Distance-2 `bz`-Collision 5-Cycle Core Enumeration & Exact Two-Pass Hull DFS** (C lines 800–981):
   We construct the `100`-edge directed column-pair graph on `25` `(x, y)` lane pairs where edge `e = (x, y_1 -> y_2)` represents a column-parity-zero (`CP`-kernel) 2-bit input pair at `A_3` mapping through `rho o pi` to lanes `(p_1, p_2)` with relative `z`-shift `dr = (RHO[x, y_2] - RHO[x, y_1]) mod 64`. Two edges `(e_i, e_j)` are compatible (`pair_ok[p_2(e_i)][p_1(e_j)]`) iff their `chi_3` single-bit differences at `B_3` share a nonzero output mask in different rows. Enumerating 5-cycles `(e_0, e_1, e_2, e_3, e_4)` with a distance-2 `bz`-collision (`dr(e_1) + dr(e_2) == 0 mod 64`) and `sum dr == 0 mod 64` produces candidate 10-bit `A_3` CP-kernel cores with `w_3 <= 19`. Each deduplicated candidate undergoes an exact two-pass DFS over `chi_3` outputs to the `y = 0` row (`B_{4d}[0..4]` after `L_4`):
   - **Pass 1** (C lines 910–930): Pruned DFS checking exact `w_4 = 0` existence (`B_{4d}[0..4] == 0` identically, guaranteeing a zero-cost Round-4 collision trail).
   - **Pass 2** (C lines 931–967): Exact `w_4 <= 4` hull probability score `p_scaled = sum_{w4 <= 4} 2^{4 - w_4}` using the exact `chi_5` differential weight table `VL002_WT[d] = CHI_WT[d]` for the 10 valid `CAN_COLLIDE_R4` masks (`[0]=0, [16]=2, [20]=3, [21]=3, [24]=3, [26]=3, [28..31]=4`, all else `-1`), weighted by `2^{20 - w_3}`, retaining the top `n_bc = 13` surviving cores (`<= 16`) in `best_cands`.

3. **Hoisted Weight-Pruned Backward MitM (`w <= 13`) with Sorted-`PRE` Early Break** (C lines 983–1073):
   For each top core `best_cands[ci]`, each of the `10` active `A_3` bits has `9` valid 5-bit `chi_2` preimages (`PRE[1 << x_3][0..8]`, sorted by ascending `CHI_WT`). Splitting the `10` active points into halves `{0..4}` and `{5..9}`, we compute the exact 30-bit `theta^{-1}` column-parity syndrome across `6` spaced slices `base_z = {0, 10, 21, 32, 42, 53}` and prune partial half-weights `(5, 7, 9, 11, 13)` with total `w_2 <= 24` and `popcount(d_2) <= 13`. At 0-indexed **`ci = 2`** (reproduced live from scratch in `experiments/verify_r5.py:r5-stage-p-zero-advice` and all 8 `r5-e2e-live-batch-0..7` batches!), this discovers core **`#593`** (`es = (6, 57, 14, 71, 41)`, `w_3 = 19`, `w_4 = 0`, `w_2 = 24`, `min_w1 = 127`, `N_ACT_ROWS = 59`, `11` active slices), extracts `CORE_B3 = L(CORE_A3)`, `CORE_A2`, the `24` exact `R_2` affine conditions `R2_EQ_A2[0..23]` on `A_2 = chi(B_1) ^ RC[1]`, and sparse active-lane lists `R2_EQ_L[24][25]`.

4. **Touch-Reset Sparse Online `B_1`-Hypergraph Beam Search (`beam = 16`)** (C lines 1135–1260):
   To linearize a subset `E` of the `24` quadratic equations `R2_EQ_A2[0..23]` in `B_1`, each passive row `(y, z)` (`ACT_S[y][z] == 0`) touched by `E` constrains `B_1[0..4, y, z]` to a `chi_5`-isotropic subspace (`codim 1` via `SINGLE_H1`, `codim 2` via `SINGLE_H2`, or `codim 3`). Deterministic touch-reset bucket-sorted beam search (`beam = 16`) over `m = 1..12` discovers the **unique global optimum** at every tier `m = 8..12`:
   - **`E_frozen`** (`m = 9`, bitmask **`0xea2049`**, passive codimension **`51`** across `N_FROZ_ROWS = 49` passive rows), and
   - **`N_EXT_CANDS = 6`** global-optimum nested extension candidates (`2` each at `m = 10, 11, 12`, codims `59/59, 67/67, 75/75`) supersets of `E_frozen`, together with their passive-row cuts `FROZ_ROWS` and `EXT_ROWS`.

5. **Charged 4-Way `SHAKE256` + 4-Way 5-Round `M1` Sculpting** (C lines 3561–3609):
   To generate `1,536` independent 128-bit cryptographic `M1` candidate blocks (lanes `0..1`, `24,576` bytes total), we execute `46` parallel 4-way 24-round `SHAKE256` squeezes (`keccak_p_4way(24)` over tags `0..3`, `46 * 4 * 136 = 25,024 >= 24,576` bytes), audited in literal 16-reg `Reg16RAM` at **`10,682 <= 12,600`** ops/squeeze -> charged `46 * 12,600 = 579,600` wops. We then evaluate all `1,536` `M1` blocks in `384` batches of `4` via `keccak_p_4way(5r)` plus 4-way SWAR popcount scoring of decoupled capacity/padding pairs (`2,392` literal 16-reg `Reg16RAM` ops/batch including packing, 5-round Keccak, SWAR popcount, `200 - bad`, RAM `top_dec[7]` compare, and `b4` loop control -> charged **`3,200`/batch** = `1,228,800` wops, with the `310,272`-wop surplus far exceeding rare top-8 insertions), keeping the top-8 `M1` blocks.

Total Stage P cost per trial is **exact and deterministic**: `11,034,590` (static) `+ 579,600` (`SHAKE256` 4-way 24r) `+ 1,228,800` (`M1` 5r sculpting) `= 12,842,990` wops (`= 9,478.221` compressions, `5.92%` of cap).

### 3.2 Stage C: Dead-R1-Exact `A1d` Hillclimb, 2-Watched Bit-Sliced CDCL, and Block-Schur Coset-Exact `extract_v`

Stage C (`solve_seed` C lines 3611–3773, `sat_build_smart`/`sat_solve` C lines 1262–1833, `extract_v` C lines 1836–2411, `build_k0_frozen` C lines 2496–2548) draws Stage-C coins from a charged byte-buffered FIPS 202 `SHAKE256` sponge (`tag = 4`, charging `+6,600` wops per 136-byte `Keccak-p[1600, 24]` squeeze) and constructs a large `chi_0`-linear affine subspace `M_0 + V_1` of Block-1 inputs satisfying all `R_1` differential conditions and yielding a large frozen kernel `K_0` on `E_frozen`:

1. **Lazy 200-Pair Capacity Pre-Filter + Strong `dead_r1` Hillclimb** (C lines 2418–2465, 3611–3710):
   For up to `80` attempts cycling over the top-8 `M1` blocks, randomized greedy hillclimb (`16` restarts from precomputed fixed-row `base_A1d`, allowing `320 - nz <= 28` zero rows) selects a `chi_1` preimage `A1d = L^{-1}(B1d)` for the `59` active rows of `CORE_A2`. Candidate moves are scored by exact joint `(D0d, D0m)` capacity-pair feasibility (`eval_cap_pairs` across all `N_CAP_PAIRS = 200` pairs, `bad0 == 0` required, `+6 * bad1`) plus `+1024 * dead_r1` (`count_dead_r1`).

2. **`fastUNSAT` 2-Watched `D0`-First Bit-Sliced CDCL SAT Solver with Structural Cap Safety** (C lines 1262–1833):
   Given `(ST1, A1d)`, `sat_build_smart` constructs a fixed `S.nvars = 1,920`-variable instance (`320 D0d + 320 C0d + 1,080 B0d + 200 D0m`) with native 2-watched 3-XOR / 5-XOR propagators, 32-bit fast `mode == 2` bit-sliced `BRow` truth-table propagators, hole-sift activity heap, and `fastUNSAT` level-0 unit propagation executed *before* watch/heap initialization. Non-restarting 1-UIP CDCL (`max_c = 50` fresh, `40` on warm-CDCL blocking retries, tiered capacity slack `28 / 38 / 48`) checks `cap_allows(25000ULL)` before every atomic propagation, `analyze` step, `bt_to` pop, `hpop`, and warm-CDCL `bump` (plus `cap_allows(1000000ULL)` prior to warm-CDCL blocking), making cap overruns structurally impossible.

3. **Block-Schur `R_0` Elimination, `red[5]`-Hoisted Coset-Exact Linearization, and 4-Way `extract_v`** (C lines 1836–2411):
   From a SAT solution `(B0d, M0)`, we extract a maximal `chi_0`-linear subspace `V_0` of rate perturbations `dM`:
   - **Block-Schur `R_0` elimination**: Eliminating row-local `CHI_EQ` pivots and `320`-column `D_0` parities reduces the `1,080`-variable `R_0` system to a compact Schur complement (`~94` equations in `~221` variables, algebraically identical to full `1,080`-column Gauss).
   - **`red[5]`-hoisted `M_0`-coset-exact `W2_KILL` / `KB10` linearization**: Reducing the `5` bit functionals of each passive/weight-2 row once (`red[5]`) evaluates all `W2_KILL` hyperplanes and all `10` isotropic 2-dimensional subspaces `KB10` (exhaustively verified in `experiments/verify_r5.py:r5-algebraic-lemmas-and-stats`) on `M_0`'s exact coset via single-word XORs.
   - **Strict fail-path hard-cap enforcement**: `extract_v` charges `+180,000` at entry (C line 1842) and enforces `cap_allows(2,200,000ULL)` (C lines 1845, 2115), `cap_allows(1,200,000ULL)` (C line 2213), and `cap_allows(1,300,000ULL)` (C line 2251) prior to every stage and rescue iteration.
   - Exact `R_1` basis images `B1_bas[k]` are computed 4-way (`1,441` literal 16-reg `Reg16RAM` ops -> charged **`1,500`/batch**); targeted 1-round coset rescue charges `1,500 + 256 * nc_use` wops/batch (`cmask` audited at `644 <= 1,024` for `nc = 4`).
   - `build_k0_frozen(N)` (charged `780,000` wops) applies the `49` passive-row cuts `FROZ_ROWS` of `E_frozen` to `V_1`, accepting `K_0` once `min_d0 <= d_0 <= 62` where `min_d0 = (att < 12) ? 33 : (att < 24 ? 29 : 25)` (`1,037 / 1,200 = 86.42%` of logged seeds reach Stage E; `24 / 24` on public-seed live batches `r5-e2e-live-batch-0..7`).

### 3.3 Stage E: Invariant-`K_0` Nested Solver, EqMajor `LUT4+LUT_XX` Init, Tightened Rolled `B = 8` FES, Direct 7-Word `r2_buf_B1_w[4][7]`, and 4-Way R2/R4 Filter

Stage E (`stage_e_solve`, `flush_r2_batch4`, `verify_r4_survivor`, C lines 2550–3547) searches `M_0 + V_1` for an `R_2`-hitting state (`all 24 R2_EQ_A2 == 0`) colliding through rounds `3..4`:

1. **Once-Per-Seed Invariant `K_0` Precomputation** (C lines 2791–2960):
   Entry checks `cap_allows(8,000,000ULL)` prior to `piv_null`. On `K_0` (`dim = d_0 <= 62`), the `9` equations of `E_frozen` are strictly linear on every outer coset `M_out = M_0 + y_out` (`n_yout <= 8`, up to `256` outer steps). The `15` remaining quadratic forms `Q_K0[0..14]`, cross-bilinear terms `CROSS_OUT_K0`, outer forms `Q_OUT`, and greedily augmented nested extension bases `Um_cand[0..5]` are invariant across all `ostep` and precomputed ONCE per seed (charged `4,800,000` wops).

2. **Per-`ostep` Linearization `S_9`, Invariant `Q_pair[64][64]`, and Branch-and-Bound Dickson `+1` (`m = 10..13`)** (C lines 2977–3291):
   At each Gray-code outer step `ostep`, solving the `9` linear `E_frozen` equations yields `s9_shift + S_9` (`d_9 = d_0 - 9`; `!ok9` charges `12,000` wops and `d_9 < 12` charges `45,000` wops). Intersecting `Um_cand[ci]` (`k in {1, 2, 3}`, `m = 9 + k`) with `S_9` yields `Up_K0` (`dim = dup`). We also test upgrading `m -> m + 1` via **exact Dickson normal form** (`dickson_max_iso`, C lines 2569–2596) with exact lower-bound branch-and-bound over singletons and pairs of the remaining `15 - k` alternating forms restricted to `Up_K0` (reaching **`m = 10, 11, 12, 13`**). Once `win_ci` is locked on the first valid `ostep`, the invariant transposed 15-bit tensor `Q_pair[64][64]` and `Q_dick_comb` are constructed ONCE. Both successful and unsuccessful (`best_k == 0`) iterations charge the full `2,600,000` (`ostep == 0`) or `560,000` (`ostep >= 1`) wops.

3. **Fast `y_in` Rebuild, Pure-7-Prim SWAR 8x8 Transpose, Equation-Major `LUT4+LUT_XX` `init256`, and Direct `build_dB1_W`** (C lines 3297–3457):
   Splitting `S_9 = Up_K0 + Y_in`, we iterate over `y_in` in Gray-code order. Failed `k x dup` solves (`!r_ok`), small subspaces (`dw < 9`), and capped exits explicitly charge **`1,800`**, `2,600`, and `2,800` wops respectively. Valid subspaces (`dw_use = 8 + min(dw - 8, 14)`) **pre-check and charge `yin_total_wops(nr_p, dup, dw_use, e_fast, d_blk)` BEFORE running**:
   - `yin_scal_wops`: scalar Gray step, `k`-row pivot solve, `P_SUM`/`PP_SUM`/`l_w`/`q_w`, and pure-7-primitive SWAR `8x8` transpose (PMU-audited across all 10 `E_AUDIT` modes at `0.4702..0.5556`, `eff7 <= 0.843`);
   - `init256`: `60 * e_fast * (d_blk + 1)` wops (literal `Reg16RAM` `<= 0.8924` across all `d_blk in {1, 2, 10, 14}`);
   - `build_dB1_W`: `400 + 36 * (1 << nr_p) + 48 * dw_use` wops building 7-word packed 256-bit `P_dB1`, `B1_w0`, and `dB1_W` directly inside `G.es` (literal `Reg16RAM` `1,974 <= 2,032` at worst-case `nr_p = 4, dw_use = 22`).

4. **Tightened Rolled 16-Register `B = 8` Equation-Outer Blocked-Gray FES (`e_fast = e_rem`) and Direct 7-Word `r2_buf_B1_w[4][7]`** (C lines 3459–3547, buffer declaration C line 2972):
   We evaluate **all `e_fast = e_rem = 24 - m` remaining equations (`11, 12, 13, 14`) directly inside the 256-lane FES** (`0` residual scalar checks). Using a fully rolled 16-register (`r[0..15]`) equation-outer `B = 8` loop audited bit-for-bit on `blk = 0..3`, worst-case `blk = 96`, and `d_blk in {1, 2}` in `experiments/verify_r5.py:r5-wordram256-kernel-audit`, exact worst-case primitive counts are **`96.0 / 104.0 / 112.0 / 120.0`** ops/step (`768 / 832 / 896 / 960` wops per 8-step block, charged unconditionally as full `blk_wops`). Triggered blocks charge **`+48`** wops (audited `40 <= 48` for spilling + scanning all 8 `hit_acc` registers). Every extracted R2-hit survivor reconstructs 7 packed 256-bit words directly into **`u256 r2_buf_B1_w[4][7]`** (C line 2972, zero 25-lane unpacking!), charging **`220 + 22 * pop(w_bits)`** wops (strictly above the literal 16-reg `Reg16RAM` cost **`204 + 20 * pop(w_bits)`** including `g_out`, `ctz256 <= 36`, `surv` update, 7-word `recon_B1_w`, 7-word store to `r2_buf_B1_w`, 4-word `meta` update, and buffer pointer/counter logic).

5. **Direct 7-Word `pack4_7w` 4-Way R2-Hit Filter and Exact 3-Term 256-Bit `CAN_COLLIDE_R4` Theorem** (C lines 2617–2733, `flush_r2_batch4` C line 2674):
   Inside `flush_r2_batch4`, each batch of `4` R2 hits is read **directly from `u256 r2_buf_B1_w[4][7]`** via literal 7-word `pack4_7w` transposition (exact structural match between C reference and `Reg16RAM` VM!) into 25 4-way 256-bit lanes and propagated through `chi_1 + iota_1 -> L_2 -> chi_2 + iota_2 -> L_3` to `B_3`, then `A_{4d} = chi_3(B_3) ^ chi_3(B_3 ^ CORE_B3)` and the `5` diagonal lanes of `L_4(A_{4d})` yielding `B_{4d}[0..4]`.

   **Theorem 1 (Exact 3-Term 256-Bit `CAN_COLLIDE_R4` Filter).** *For any 5-bit row difference `d = (b_0, b_1, b_2, b_3, b_4) in {0,1}^5` entering `chi_4` on the `y = 0` digest row, there exists a 5-bit state `x in {0,1}^5` such that `(chi_5(x) ^ chi_5(x ^ d)) & 0x0F == 0` if and only if*
   ```text
   BAD(b0, b1, b2, b3, b4) := ((~b4) & (b0 | b1 | b2 | b3)) | (b0 & ~b2) | (b1 & ~b3) == 0.
   ```
   *Proof.* Let `y_i(x) = x_i ^ ((~x_{i+1}) & x_{i+2})` (indices mod `5`). For `i in {0, 1, 2, 3}`, `Delta y_i = b_i ^ (b_{i+1} & x_{i+2}) ^ (b_{i+2} & (~x_{i+1})) ^ (b_{i+1} & b_{i+2})`.
   - **Case `b_4 = 0`, `d != 0`**: If `b_3 = 0`, let `j = max {i in {0, 1, 2} : b_i = 1}`; then `b_{j+1} = b_{j+2} = 0`, forcing `Delta y_j = 1 != 0`. If `b_3 = 1`, `Delta y_3 = 1 ^ (b_0 & (~x_4)) == 0` forces `b_0 = 1, x_4 = 0`; `Delta y_2 = b_2 == 0` forces `b_2 = 0`; `Delta y_0 = 1 ^ (b_1 & x_2) == 0` forces `b_1 = 1, x_2 = 1`; then `Delta y_1 = 1 ^ (1 & (~x_2)) = 1 != 0`, contradiction.
   - **Case `b_0 = 1, b_2 = 0`**: `Delta y_0 == 0` forces `b_1 = 1, x_2 = 1`, then `Delta y_1 = 1 != 0`, contradiction.
   - **Case `b_1 = 1, b_3 = 0`**: `Delta y_1 == 0` forces `b_2 = 1, x_3 = 1`, then `Delta y_2 = 1 != 0`, contradiction.
   - **Converse**: All `10` remaining 5-bit masks `d in {0, 16, 20, 21, 24, 26, 28, 29, 30, 31}` admit explicit `x` solutions (exhaustively verified across all `32 x 32 = 1,024` pairs in `experiments/verify_r5.py:r5-algebraic-lemmas-and-stats`). QED.

   The complete 4-way R2-hit batch reading `r2_buf_B1_w[4][7]` directly via `pack4_7w` costs **`1,638`** literal 16-reg `Reg16RAM` ops -> charged **`1,650`/batch**. Rare `bad.w[k] == 0` survivors call `verify_r4_survivor` (`+1,800` wops for scalar Round-4 check; `+9,500` wops on a digest match covering two full 2-block `sha3_256_r5_271` hashes plus lazy `u`/`M_w` reconstruction and serialization, protected by `cap_allows(5000ULL) + R5_IO_RESERVE = 14,000ULL` so even a 4-survivor winning batch can never exceed `CAP_WOPS`).

---

## 4. Complete Cost Model, Compound-Op-Adjusted ARM64 PMU, Strict 16-Register `WordRAM256`, and Unified Memory Accounting

Under **`collision-frontier-v5`**, the reference machine is a classical probabilistic 256-bit Word-RAM with 7 primitive operations (`load/store`, `add/sub mod 2^256`, `AND/OR/XOR/NOT`, `shift/rotate`, `compare`, `conditional branch`, `uniform 256-bit random word`), with `C(5) = 1,355` primitives per 5-round SHA3-256 compression. Every operation in the solver is explicitly charged into `g_wops_p + g_wops_c + g_wops_es + g_wops_ev`, hard-capped at `216,800,000` (`160,000 * 1,355`) via `cap_allows(add)` with `R5_IO_RESERVE = 14,000` wops.

### 4.1 Dual-Anchor Calibration: Compound-Op-Adjusted Built-In ARM64 PMU + Literal 16-Register `WordRAM256` VM

Every cost charge is anchored by one of two strict, independently reproducible audits:
1. **All scalar code paths** are calibrated via **built-in CLI audit modes inside `sha3_r5_solver.c` itself** (`NOOP`, `P_STAT`, `P`, `PC`, `E_K0`, `E_OSTEP`, standalone `E_AUDIT [k] [dup] [dw]` with full sink folding), measured via Apple Silicon ARM64 retired hardware instructions (`/usr/bin/time -l`) on frozen v2.2 binary `1f8ac74d...` compiled with `clang -O2 -mgeneral-regs-only -fno-builtin -Wall -Wextra -Werror` and **zero** `_bzero/_memcpy/_memset/_memcmp` imports. All multi-seed PMU runs (`P`, `PC`, `E_K0`, `E_OSTEP`) use **disjoint calibration seeds `750000..750039`** at `CAP = 160,000`.
   - **Explicit ARM64 compound-instruction expansion audit**: Auditing all **`36,306`** ARM64 instructions across all **`24`** solver-core functions (`otool -tV sha3_r5_solver`, excluding `_main` and `_cli_*`) with conservative per-opcode weights (`1` for pure single-op ALU/branch/direct load, `2` for fused compare-branch/`csel`/`bic`/`ldp`/`stp`/base+offset load-store/shifted ALU, `3` for pre/post-indexed or scaled-index loads/stores, and `4` for all `315` compiler-generated constant-stride struct-offset `mul`/`madd`/`msub`/`umull`/`smull` instructions) yields `55,095` 7-primitive equivalents: an exact static weighted expansion factor of **`1.5175x`** (`{1: 19337, 2: 15464, 3: 1190, 4: 315}`).
   - Across **ALL 14 measured scalar rows** below, every single row sits cleanly in **`0.4702 .. 0.5842`**, yielding **`0.714 .. 0.887 << 1.00`** effective 7-primitive utilization!
   - *Explicit modeling disclosure (`H3-wordram256-cost-calibration`)*: `1.5175x` is a static instruction-mix expansion factor across the 24 solver-core functions (rather than dynamically weighted by retired opcode mix inside hot loops), and scalar Stage P/C/E_setup code uses byte/halfword/word-addressable loads/stores. Our `>= 11.3%` scalar PMU headroom (`eff7 <= 0.887`) and Table 5.1 sensitivity analysis (up to `1.50x` scalar-only / `2.00x` global additional scaling) quantify robustness to both modeling assumptions.
2. **All 12 vectorized 256-bit kernels and Stage-E hot loops** — including **4-way 24-round `SHAKE256` (`10,682 <= 12,600`)** and **direct 7-word `r2_buf_B1_w[4][7] -> pack4_7w` (`1,638 <= 1,650`)** — are audited directly in a **literal 16-register-enforced (`r[0..15]`) flat-1D 7-primitive `WordRAM256` VM** (`Reg16RAM` in `experiments/verify_r5.py:r5-wordram256-kernel-audit`) with bit-for-bit functional equivalence assertions on every kernel.

#### Table 4.1 — Built-In ARM64 Retired-Instruction PMU Audit (`1f8ac74d...`, Static Compound Factor `1.5175x`, Disjoint Seeds `750000..750039`, `CAP = 160,000`)

| Scalar Component | Built-In CLI Command (`sha3_r5_solver`) | Retired ARM64 Inst (Net) | Charged Wops | `Inst / Charged` | `1.5175 * Ratio` (7-Prim Eff.) |
| --- | --- | ---: | ---: | ---: | ---: |
| Startup baseline (`NOOP`) | `./sha3_r5_solver NOOP` (7-run med) | `12,106,410` | — | — | Subtracted |
| Stage P static discovery | `P_STAT` minus `NOOP` (7-run med) | `6,446,659` | `11,034,590` | **`0.5842`** | `0.887` PASS |
| Stage C complete (incl. `SHAKE256` & 4-way emul.) | `PC 750000 40 160000` minus `P` (3-run med) | `2,333,769,397` | `4,011,898,434` | **`0.5817`** | `0.883` PASS |
| Stage E `K_0` + `ostep = 0` setup | `E_K0 750000 40 160000` minus `PC` (3-run med) | `129,324,517` | `259,000,000` | **`0.4993`** | `0.758` PASS |
| Stage E `ostep >= 1` setup | `E_OSTEP 750000 40 160000` minus `E_K0` (3-run med) | `1,800,486,692` | `3,516,240,000` | **`0.5120`** | `0.777` PASS |
| Stage E `y_in` scalar + SWAR transpose (`k = 1..4` mix) | `E_AUDIT` minus `NOOP` (40K iters) | `430,026,955` | `792,320,000` | **`0.5427`** | `0.824` PASS |
| Stage E `y_in` scalar + SWAR (`k = 1`, typ `dup=23, dw=20`) | `E_AUDIT 1 23 20` minus `NOOP` (40K iters) | `311,506,010` | `560,640,000` | **`0.5556`** | `0.843` PASS |
| Stage E `y_in` scalar + SWAR (`k = 2`, typ `dup=24, dw=20`) | `E_AUDIT 2 24 20` minus `NOOP` (40K iters) | `355,454,091` | `660,480,000` | **`0.5382`** | `0.817` PASS |
| Stage E `y_in` scalar + SWAR (`k = 3`, typ `dup=25, dw=20`) | `E_AUDIT 3 25 20` minus `NOOP` (40K iters) | `438,936,171` | `832,000,000` | **`0.5276`** | `0.801` PASS |
| Stage E `y_in` scalar + SWAR (`k = 4`, typ `dup=26, dw=20`) | `E_AUDIT 4 26 20` minus `NOOP` (40K iters) | `613,665,407` | `1,116,160,000` | **`0.5498`** | `0.834` PASS |
| Stage E `y_in` scalar + SWAR (`k = 1`, WORST `dup=32, dw=22`) | `E_AUDIT 1 32 22` minus `NOOP` (40K iters) | `367,062,561` | `683,520,000` | **`0.5370`** | `0.815` PASS |
| Stage E `y_in` scalar + SWAR (`k = 2`, WORST `dup=32, dw=22`) | `E_AUDIT 2 32 22` minus `NOOP` (40K iters) | `419,117,318` | `806,400,000` | **`0.5197`** | `0.789` PASS |
| Stage E `y_in` scalar + SWAR (`k = 3`, WORST `dup=32, dw=22`) | `E_AUDIT 3 32 22` minus `NOOP` (40K iters) | `507,901,445` | `1,011,200,000` | **`0.5023`** | `0.762` PASS |
| Stage E `y_in` scalar + SWAR (`k = 4`, WORST `dup=32, dw=22`) | `E_AUDIT 4 32 22` minus `NOOP` (40K iters) | `690,942,994` | `1,338,880,000` | **`0.5161`** | `0.783` PASS |
| Stage E `y_in` inconsistent `!r_ok` exit (`dup=32, dw=22`) | `E_AUDIT -1 32 22` minus `NOOP` (40K iters) | `33,857,129` | `72,000,000` | **`0.4702`** | `0.714` PASS |

#### Table 4.2 — Literal 16-Register-Enforced (`r[0..15]`) Flat-1D 7-Primitive `WordRAM256` Kernel Audit (All 12 Kernels in `experiments/verify_r5.py`)

| Vectorized Kernel / Hot Path | Hard Reg Cap | Exact Literal 7-Primitive Ops | Charged Wops | Ratio (ceil 3dp) | Functional Equivalence |
| --- | :---: | ---: | ---: | ---: | --- |
| **`SHAKE256` 4-way 24-round `Keccak-p[1600, 24]`** (46 squeezes for `M1`) | `16` (`r[0..15]`) | `10,682` / 4-way squeeze | `12,600` / squeeze | **`0.848`** | Asserted exact vs scalar FIPS 202 `Keccak-p[1600, 24]` |
| `M1` 4-way (pack + `5r` + SWAR dec + `200-bad` + `top_dec[7]` + loop) | `16` (`r[0..15]`) | `2,392` / batch | `3,200` / batch | **`0.748`** | Asserted exact vs scalar `5r` + popcnt |
| `1r + L` 4-way (`pack4` + `1r` + `A1b` XOR + `L` + `unpack4`) | `16` (`r[0..15]`) | `1,441` / batch | `1,500` / batch | **`0.961`** | Asserted exact vs scalar `1r + L` |
| `cmask` rescue 4-way dot-product parity (`B1b` diff + 4-way SWAR parity, `nc = 4`) | `16` (`r[0..15]`) | `644` (`100 + 136*nc`) | `256 * nc = 1,024` | **`0.629`** | Asserted exact across all `4 x 4` bits |
| `R2-hit` 4-way (`pack4_7w` directly from `r2_buf_B1_w[4][7]` + `2r` + `A4d` + `B4d_y0` + 11-op `BAD`) | `16` (`r[0..15]`) | `1,638` / batch | `1,650` / batch | **`0.993`** | Asserted exact 256-bit `BAD` + live VM-filtered collision |
| EqMajor `LUT4+LUT_XX` `init256` + `q01/02/12` + `qm_expand` (`db = 1, 2`: `e=11/14`) | `16` (`r[0..15]`) | `1,157` (`e=11, db=1`), `1,892` (`e=14, db=2`) | `60e*(db+1) = 1,320 / 2,520` | **`<= 0.877`** | Asserted across small `db in {1, 2}` |
| EqMajor `LUT4+LUT_XX` `init256` + `q01/02/12` + `qm_expand` (`db = 10`: `e=11/14`) | `16` (`r[0..15]`) | `6,283` (`e=11`), `7,996` (`e=14`) | `60e*(db+1) = 7,260 / 9,240` | **`<= 0.866`** | Asserted exact on all `blk = 0..3` |
| EqMajor `LUT4+LUT_XX` `init256` + `q01/02/12` + `qm_expand` (WORST `db = 14`: `e=11/14`) | `16` (`r[0..15]`) | `8,835` (`e=11`), `11,244` (`e=14`) | `60e*(db+1) = 9,900 / 12,600` | **`<= 0.893`** | Covers all `db = 1..14` (`dw <= 22`) |
| **Tightened rolled** `B = 8` Blocked Gray FES (`e=11/12/13/14`, worst-case `blk = 96` & `db=1,2`) | `16` (`r[0..15]`) | `96.0 / 104.0 / 112.0 / 120.0` (`db=1,2`: `503..632/blk`) | `96 / 104 / 112 / 120` / step | **`1.000`** | Asserted exact on ALL `blk = 0..3` (`sh == 0` & `sh != 0`, `8,192` states) |
| Triggered 8-reg `hit_acc[0..7]` RAM spill + scan, plus worst-case 256-bit `ctz` | `16` (`r[0..15]`) | `40` / blk, `36` / hit | `48` / blk, `45` / hit | **`<= 0.834`** | Asserted `ctz256(1<<ln) == ln` across `0..255` |
| Direct 256-bit `build_dB1_W` (`P_dB1` + `B1_w0` + `dB1_W[0..21]`, worst `nr_p=4, dw=22`) | `16` (`r[0..15]`) | `1,974` / `y_in` | `400 + 36*16 + 48*22 = 2,032` | **`0.972`** | Asserted exact vs scalar `dB1_U` & `B1_y` |
| Complete per-R2-hit (`g_out` + `ctz256` + `surv` + 7-word `recon_B1_w` + 4-word meta + ptrs + cnt) | `16` (`r[0..15]`) | `204 + 20 * pop(w)` (global max at `lane=255, bit 21`) | `220 + 22 * pop(w)` | **`<= 0.928`** | Asserted exact across 4-slot sequence -> `pack4_7w` (0 overlap) |

### 4.2 Pure 7-Primitive Opcode, Dynamic-Import, and Sanitizer Audits

- **Disassembly audit (`otool -tV sha3_r5_solver`)**: Across all `36,306` instructions in all `24` solver-core functions (excluding `_main` and `_cli_*`), there are **`0`** `udiv`, `sdiv`, `cnt`, `clz`, `cls`, `rbit`, `rev`, floating-point, NEON/SIMD, or ARMv8.2-SHA3 instructions. All `315` compiler-generated constant-stride struct-offset `mul`/`madd`/`msub`/`umull`/`smull` instructions are conservatively weighted at `4` primitives each in the `1.5175x` static audit.
- **Dynamic imports (`nm -u sha3_r5_solver`)**: **ZERO** `_bzero`, `_memcpy`, `_memset`, `_memcmp`, `___memcpy_chk`, or `___memset_chk` imports! Every aggregate copy/zero executes our C99 strict-aliasing-safe pure-scalar `s5_memset` / `s5_memcpy` / `s5_memcmp` inside the audited solver core.
- **Memory safety & cross-build determinism**: Zero errors under `-fsanitize=address,undefined` (`-Wall -Wextra -Werror`, 0 warnings), and bit-for-bit identical output across all 5 builds (`-O0`, `-O2`, `-O3`, `-O2 -mgeneral-regs-only -fno-builtin`, ASan/UBSan).

### 4.3 Unified Worst-Case Total Memory Proof (`memory_log2_bytes = 20`)

Memory includes **code, constants, working state, tables, messages, stack, retained randomness, AND all auxiliary `WordRAM256` layout/scratch/padding tables simultaneously**. Persistent globals include the compact SAT workspace `static Sat S;` (`~135 KiB`) and persistent tables (`~135 KiB`, plus Stage C->E handoff `~45 KiB`), while mutually exclusive stage workspaces (`MitmWork` `~145 KiB`, `ExtWork` `~355 KiB`, `EWork` `~71 KiB`) share `static union { MitmWork mitm; ExtWork ext; EWork es; } G;` inside `.bss`, with zero dynamic allocation inside `solve_seed`:

| Memory Component | Measurement / Exact Derivation | Exact Size (Bytes) | Size (KiB) |
| --- | --- | ---: | ---: |
| Mach-O `__TEXT` (page-aligned; exact sections `178,892 B`, `__text = 176,672 B`, `__const = 878 B`) | `size -m sha3_r5_solver` | `196,608` | `192.00` |
| Mach-O `__DATA_CONST` (page-aligned; exact `__got = 152 B`) | `size -m sha3_r5_solver` | `16,384` | `16.00` |
| Mach-O `__DATA` (page-aligned; exact `.bss = 674,560 B`) | `size -m sha3_r5_solver` | `688,128` | `672.00` |
| **Total loaded static image (page-aligned; exact sections `853,604 B`)** | Sum of loaded segments | **`901,120`** | **`880.00`** |
| Worst-case call-graph stack (`main -> stage_e_solve -> flush_r2_batch4 -> sha3_256_r5_271 -> keccak_p -> apply_L`) | Compiler `-Wframe-larger-than=1`: `11,664 + 28,784 + 4,400 + 400 + 464 + 16` | **`45,728`** | **`44.66`** |
| Single-trial CLI wrapper heap (`calloc(1, 8)` in `main`) | C line 3997 | `8` | `0.01` |
| Additive `WordRAM256` aux, scratch & stride-padding tables (`rol64`/`RC24`/`core_b3`/SWAR/parity/`p28` `221` + stride-48 `qm_expand` `528` + `q01/02/12` `42` + stride-24 `f_v/d_v` pad `84` + 7-word `dB1_U`/`B1_y`/`P_dB1`/`B1_w0`/`dB1_W`/`r2_buf_B1_w`/`buf_meta`/`cur_meta`/`hit_acc_spill`/scalars `576`, zero overlap credit with `.bss`) | Exact 256-bit word counts from `Reg16RAM` (`1,451` words × `32 B`) | **`46,432`** | **`45.34`** |
| **Unified Grand Total (page-aligned + additive `WordRAM256` aux & padding)** | **Static + Stack + Heap + `WordRAM256` Aux/Pad** | **`993,288`** | **`970.01`** |
| *Worst-case 32-B word-widening delta (`CTZ8[256]` `+7,936`, `c_w/l_w[22]/q_w[24][24]/l_e[16]/q28[16]/q_w_e[14][16]` `+25,858`, `pmask[32]/fc[32]/r_piv[4]` `+2,012`, `dB1_Y[20][7]` `+4,480` -> 1 scalar per 256-bit word)* | `+40,286 B` exact conservative upper bound | **`1,033,574`** | **`1,009.35`** |
| **Claimed Limit (`memory_log2_bytes = 20`)** | `2^20` bytes = `1` memory unit (`log2(memoryUnits) = 0`) | **`1,048,576`** | **`1,024.00`** |
| **Strict Safety Margin** | **`55,288 B` (`53.99 KiB`)**, or **`15,002 B` (`14.65 KiB`)** even with full 32-B widening | **`15,002..55,288`** | **`14.65..53.99`** |

*Call-graph exclusivity*: `stage_p_init_static` (`16,128 B`), `sat_build_smart` (`19,872 B`), `sat_solve` (`4,688 B`), `extract_v` (`23,616 B`), and `stage_e_solve` (`28,784 B`) are marked `__attribute__((noinline))` and invoked sequentially from `solve_seed` (inlined into `main`'s `11,664 B` frame). `verify_r4_survivor` is inlined into `flush_r2_batch4`'s `4,400 B` frame.

---

## 5. Random Experiment, Live Organizer Trials, Dual-Seed Campaigns, Heuristics, and Sensitivity

### 5.1 Random Experiment and Charged Cryptographic Coin Generation

Each trial draws a fresh independent 256-bit seed `seed32[32]` (zero inter-trial state carryover), expands all per-trial algorithmic coins via **charged FIPS 202 `SHAKE256` (`Keccak-p[1600, 24]`)** (`tags 0..3` 4-way for `M1`, `tag 4` byte-buffered for Stage C), executes Stages P, C, and E from scratch, and succeeds (`win = 1`) iff it outputs distinct 271-byte messages `(msgA, msgB)` satisfying `sha3_256_r5(msgA) == sha3_256_r5(msgB)` while keeping total charged operations `<= 216,800,000` (`160,000` compressions).

### 5.2 Complete Experimental Chronology (Full Disclosure Against Selection Bias)

All historical pre-v2.2 iterations AND **every single trial ever executed on frozen v2.2** are disclosed verbatim with zero discarded v2.2 runs:

1. **Historical Pre-v2.2 Iterations (Superseded)**: Development & tuning (`1000..1399`, `N = 400`), early pilot (`500000..500499`, `N = 500`, discarded), `B = 64` block (`600000..600599`), Round-1..3 hardening blocks (`700000..900599`), disjoint PMU calibration block (`750000..750039`, `N = 40`), v1.0 (`1000000..1000599`, `328/600` at `310K`), v2.0 (`1100000..1100599`, `280/600` at `160K`), v2.1-rc1 (`1200000..1200599`, `273/600` at `160K`), and v2.1 (`1300000..1300599`, `277/600 = 46.17%` at `160K` using `xs64`).
2. **Frozen v2.2 Upgrade (`b0bad189...`)**: Replaced `xs64` with charged FIPS 202 `SHAKE256` (`Keccak-p[1600, 24]`), upgraded `r2_buf_B1_w[4][7]` directly into `pack4_7w`, and added zero-stored-subspace live organizer-seeded trials in `experiments/verify_r5.py`.
3. **Frozen v2.2 Logged Campaign A — Fresh OS `/dev/urandom` 256-Bit Seeds (`URANDOM_CSV`, `N = 600`, `CAP = 160,000`)**: **`300 / 600 = 50.00%`** verified collisions (`300/300` saved binary pairs independently verified by `verifier/keccak.py:sha3_256(rounds=5)`; 30-seed exact replay verified via `HEX_CSV`), `0 / 600` cap overruns (`max = 216,783,356`), Wald-Wolfowitz runs test `293` (`z = -0.654`), lag-1 autocorrelation `r_1 = +0.0250`.
4. **Frozen v2.2 Logged Campaign B — Independent `SHA3-256` Domain-Separated Seeds (`SHA3_CSV`, `SHA3-256("hashsmash-v22-sha3:" || i)`, `N = 600`, `CAP = 160,000`)**: **`249 / 600 = 41.50%`** verified collisions, `0 / 600` cap overruns (`max = 216,784,728`), runs test `298` (`z = +0.477`), lag-1 autocorrelation `r_1 = -0.0212`.
5. **Pooled Logged Frozen v2.2 Benchmark (`Campaign A + B`, `N = 1,200`)**: **`549 / 1,200 = 45.75%`** (99% Clopper-Pearson CI **`[0.420270, 0.495071]`**, LB `0.420270 > 0.40 >= 0.39`), `0 / 1,200` overruns, runs test `590` (`z = -0.388`), lag-1 `r_1 = +0.0103`.
6. **Two Additional Frozen v2.2 Consistency Checks (`N = 600` each, disclosed for zero selection bias)**: Extra `/dev/urandom` batch (`265 / 600 = 44.17%`, `0/600` overruns) + extra `SHA3-256("check2:" || i)` batch (`267 / 600 = 44.50%`, `0/600` overruns). **Grand Total across ALL `2,400` trials ever run on frozen v2.2 (`0` discarded runs)**: **`1,081 / 2,400 = 45.04%`**, `0 / 2,400` overruns, **99% Clopper-Pearson CI `[0.424169, 0.476863]`**!
7. **Organizer-Executed Live Unselected Trials (`experiments/verify_r5.py`: `r5-e2e-live-batch-0..7`, `N = 24`)**: Eight sequential batches of `3` strictly single-attempt trials (`24` unselected trials total) running the complete zero-advice Stage P + `SHAKE256` `M1` + Stage C + Stage E solver live inside the organizer's Docker sandbox under `CAP = 160,000` on fresh organizer seeds (re-executed independently by CI under any post-commitment `holdout_nonce`). On the public organizer seed (`hashsmash-public-seed-v1` + track `target_config_sha256`), this recovers **`10 / 24 = 41.67%`** distinct verified 271-byte collisions (`2/3, 2/3, 2/3, 1/3, 1/3, 1/3, 0/3, 1/3`, `24 / 24` Stage-C subspace extraction, `0 / 24` overruns, `0` repeated pairs, 2-run byte-identical stdout).

### 5.3 Detailed Results (Pooled Logged `N = 1,200` & Grand Total `N = 2,400`, `CAP = 160,000`)

- **Pooled Logged Verified Collisions (`N = 1,200`)**: **`549 / 1,200 = 45.75%`** (`0 / 1,200` overruns, `max wops_tot = 216,784,728 <= 216,800,000`, `15,272`-wop margin).
- **Exact Two-Sided Clopper-Pearson Binomial Intervals** (verified via exact log-gamma binomial tails in `experiments/verify_r5.py:r5-algebraic-lemmas-and-stats`):
  - **Pooled `549 / 1,200`, 99% CI**: **`[0.420270, 0.495071]`** (`LB = 0.420270 > 0.40 >= 0.39`).
  - **Pooled `549 / 1,200`, 95% CI**: **`[0.429030, 0.486179]`**.
  - **Grand-total `1,081 / 2,400`, 99% CI**: **`[0.424169, 0.476863]`** (`LB = 0.424169 > 0.40 >= 0.39`).
- **Stage Breakdown on Pooled `N = 1,200` (Integer-Truncated Compressions, `1 comp = 1,355 wops`)**:
  - **Winning trials (`549` seeds)**: Total `min = 24,582`, `p25 = 70,832`, `median = 95,351`, `mean = 97,860.5`, `p75 = 128,500`, `max = 159,805`. Means by stage: **`P = 9,478.0`** (`9,478.22` exact), **`C = 44,393.3`**, **`E_setup = 12,015.4`**, **`E_eval = 31,972.6`**; mean `n_in = 82.1`, `d_0 = 38.9`, `dw = 18.8`, `r2_hits = 8,686.5`.
  - **All `1,200` trials**: Mean total `131,442.3` (`P = 9,478.0`, `C = 72,123.2`, `E_setup = 14,744.7`, `E_eval = 35,095.3`). Total `R_2` hits across all `1,200` seeds = `10,011,882` -> empirical collision rate per `R_2` hit = `549 / 10,011,882 = 1 / 18,236.6 = 2^{-14.155}`.
- **Conditional Win Rate by Linearization Tier `m` (`N = 1,200`)**:
  - Stage C failed / capped before Stage E (`m = 0`): `163 / 1,200` (`13.58%`), `0` wins.
  - Reached Stage E (`m >= 10`): `1,037 / 1,200` (`86.42%`), `549 / 1,037 = 52.94%` wins:
    - `m = 10`: `207 / 550` (`37.64%`),
    - `m = 11`: **`259 / 386` (`67.10%`)**,
    - `m = 12`: **`72 / 89` (`80.90%`)**,
    - `m = 13`: **`11 / 12` (`91.67%`)**.

#### Table 5.1 — Hostile Cost-Scaling Sensitivity Analysis (`N = 1,200`, Pooled Logged Campaigns)

Applying an arbitrary additional multiplier `k in {1.10x, 1.25x, 1.50x, 1.75x, 2.00x}` ON TOP of our compound-op-adjusted scalar charges (`eff7 <= 0.887` across all 14 rows) and rolled 16-register `Reg16RAM` charges (ALL `time_log2` values rounded UP conservatively to 5 decimal places):

| Hostile Multiplier `k` | Scaled Cap (Comps) | Scaled `time_log2` (ceil) | Fixed-`160K` Wins (Global `k`) | Fixed-`160K` Wins (Scalar-Only `k`) | Scalar-Only `k` 525th-Win Cap (`99% CP LB >= 0.40`, ceil) |
| :---: | ---: | ---: | ---: | ---: | ---: |
| `1.00x` (audited) | `160,000` | **`17.28772`** (claimed) | `549 / 1,200` (`45.75%`) | `549 / 1,200` (`45.75%`) | `154,566` (`17.23787` bits) |
| `1.10x` | `176,000` | `17.42522` | `488 / 1,200` (`40.67%`) | `506 / 1,200` (`42.17%`) | `164,220` (`17.32528` bits) |
| `1.25x` | `200,000` | `17.60965` | `409 / 1,200` (`34.08%`) | `457 / 1,200` (`38.08%`) | `179,173` (`17.45100` bits) |
| `1.50x` | `240,000` | `17.87268` | `323 / 1,200` (`26.92%`) | `382 / 1,200` (`31.83%`) | `207,321` (`17.66151` bits) |
| `1.75x` | `280,000` | `18.09507` | `252 / 1,200` (`21.00%`) | `334 / 1,200` (`27.83%`) | `234,451` (`17.83893` bits) |
| `2.00x` | `320,000` | `18.28772` | `195 / 1,200` (`16.25%`) | `274 / 1,200` (`22.83%`) | `263,552` (`18.00773` bits) |

#### Table 5.2 — Summary of the 16 Attached Collision Certificates (`certificates/manifest.json`)

*(Drawn from fresh OS `/dev/urandom` v2.2 campaign, 4 each across `m = 10..13`. Stage columns are individually integer-truncated `wops / 1355`, so `P + C + Es + Ev` can differ from `Tot` by `0..3` comps.)*

| Certificate ID | Trial (Seed prefix) | `m` | `dw` | `R_2` Hits | Total Comps (`P / C / Es / Ev`) | Verified 5-Round SHA3-256 Digest (prefix) |
| --- | --- | ---: | ---: | ---: | --- | --- |
| `r5-u0001-m12-ad5dcea5` | `1` (`31e07303ba54...`) | `12` | `21` | `8,504` | `51,308` (`9478 / 19728 / 5872 / 16229`) | `ad5dcea5bc2a021e...` |
| `r5-u0003-m10-ab113a62` | `3` (`a98d6b48f2fe...`) | `10` | `14` | `2,846` | `145,043` (`9478 / 67646 / 49586 / 18332`) | `ab113a624c134a26...` |
| `r5-u0007-m10-93238264` | `7` (`f914e2fa9c4b...`) | `10` | `21` | `912` | `50,672` (`9478 / 29477 / 5624 / 6092`) | `93238264e17b2b42...` |
| `r5-u0008-m12-58d7ec47` | `8` (`1ffb6fd78427...`) | `12` | `18` | `16,992` | `87,581` (`9478 / 35438 / 10833 / 31830`) | `58d7ec47ff5cb8e4...` |
| `r5-u0010-m10-6d8879ec` | `10` (`f6e086c746e2...`) | `10` | `22` | `4,340` | `73,019` (`9478 / 30660 / 6244 / 26635`) | `6d8879ec46563988...` |
| `r5-u0011-m10-f289237b` | `11` (`d08f0b0a4044...`) | `10` | `18` | `1,862` | `96,818` (`9478 / 67160 / 8619 / 11560`) | `f289237b5a12c9d8...` |
| `r5-u0013-m11-933efb1a` | `13` (`1968a4ab501d...`) | `11` | `23` | `4,148` | `76,122` (`9478 / 47104 / 5670 / 13869`) | `933efb1aaaa4fb3b...` |
| `r5-u0014-m11-1511745c` | `14` (`237d65773192...`) | `11` | `18` | `6,912` | `90,896` (`9478 / 49502 / 9308 / 22607`) | `1511745c05aeb123...` |
| `r5-u0015-m11-3609b545` | `15` (`05104e719f8a...`) | `11` | `18` | `8,880` | `131,410` (`9478 / 82430 / 10394 / 29107`) | `3609b545b6effffe...` |
| `r5-u0016-m11-68f5eca6` | `16` (`59df2237ccb8...`) | `11` | `20` | `3,248` | `47,352` (`9478 / 21116 / 5990 / 10767`) | `68f5eca6b5ce9c35...` |
| `r5-u0017-m12-df0a09b3` | `17` (`7aeb99d13700...`) | `12` | `18` | `9,896` | `72,677` (`9478 / 36089 / 8580 / 18529`) | `df0a09b3030cdd3e...` |
| `r5-u0022-m12-043c24e2` | `22` (`e9b01e1333e9...`) | `12` | `18` | `15,764` | `86,941` (`9478 / 37467 / 10451 / 29544`) | `043c24e29bdaf38c...` |
| `r5-u0081-m13-bcfe6dda` | `81` (`910d0264345f...`) | `13` | `19` | `33,520` | `78,813` (`9478 / 19852 / 8868 / 40613`) | `bcfe6dda0c6dc00f...` |
| `r5-u0108-m13-0257e456` | `108` (`0e8886b8908c...`) | `13` | `19` | `2,020` | `52,382` (`9478 / 34735 / 5693 / 2475`) | `0257e456130212ca...` |
| `r5-u0126-m13-077819f5` | `126` (`ca342b5cf4ec...`) | `13` | `17` | `1,016` | `49,464` (`9478 / 32909 / 5850 / 1225`) | `077819f54d29f1a0...` |
| `r5-u0267-m13-91297753` | `267` (`81cada5904f7...`) | `13` | `19` | `28` | `96,263` (`9478 / 81259 / 5487 / 38`) | `91297753d024bbc8...` |

### 5.4 Declared Heuristics, Scope, and Honest Experimental Limitations

Three explicit score-critical heuristics are declared in `claim.json`:
- **`H1-fresh-coin-end-to-end-success` (score-critical)**: Executing the complete zero-advice Stage P + charged FIPS 202 `SHAKE256` `M1` + Stage C + Stage E solver under the hard `160,000`-compression (`216,800,000`-wop) cap produces an ordinary 5-round prefix SHA3-256 collision with probability `>= 0.40` on fresh independent 256-bit coins (`R_2`-to-`R_5` hull yield `~2^{-14.155}`). Supported directly by (i) **24 unselected organizer-executed live end-to-end Docker trials** (`r5-e2e-live-batch-0..7`, zero stored subspaces, zero retries; `10/24 = 41.67%` on public organizer seeds and independently re-executed on CI holdout nonces), (ii) the pooled `N = 1,200` dual-source logged C99 campaigns (`300/600` OS `/dev/urandom` + `249/600` `SHA3-256` = `549/1,200 = 45.75%`, 99% CP CI `[0.420270, 0.495071]`, runs `z = -0.388`, lag-1 `r_1 = +0.0103`), and (iii) the `2,400`-trial all-runs grand total (`1,081/2,400 = 45.04%`, 99% CP CI `[0.424169, 0.476863]`, `0` discarded v2.2 runs). Limitations: the `1,200`- and `2,400`-trial C99 campaigns are author-logged rather than organizer-executed (while the 24 live Docker trials are organizer-executed at small-sample size `N = 24`), and per-trial coin expansion via cryptographic FIPS 202 `SHAKE256` is empirically indistinguishable from ideal random words rather than unconditionally proven.
- **`H2-stage-c-subspace-yield` (score-critical)**: Stage C (`A1d` hillclimb + 2-watched `fastUNSAT` CDCL + Block-Schur `R_0` + coset-exact `W2_KILL`/`KB10` + targeted 1-round rescue) yields a Stage-E-ready subspace (`m >= 10`) on `1,037 / 1,200 = 86.42%` of logged seeds (and `24 / 24` on public-seed live batches `r5-e2e-live-batch-0..7`) at mean Stage-C cost `44,393` comps on wins (`72,123` overall), with all Stage-C misses included in the end-to-end win denominator.
- **`H3-wordram256-cost-calibration` (score-critical)**: Dual-anchor work accounting — all 14 built-in ARM64 scalar PMU rows (`0.4702..0.5842`, `eff7 = 0.714..0.887 << 1.00` under the exact `1.5175x` static `otool` compound-op factor across `24` core funcs / `36,306` insts / `0` forbidden / `0` `_bzero`/`_memcpy` imports) plus all 12 literal 16-register `Reg16RAM` vectorized/rolled kernels (`<= 1.00`, including 4-way 24-round `SHAKE256` `10,682 <= 12,600` and direct 7-word `r2_buf_B1_w[4][7] -> pack4_7w` `1,638 <= 1,650`, audited live in `r5-wordram256-kernel-audit`) — upper-bounds true `collision-frontier-v5` work. Modeling limitations (static-vs-dynamic compound-op factor and byte-addressable scalar RAM vs pure 256-bit word-only RAM) are explicitly disclosed in Section 4.1 and quantified in Table 5.1.

---

## Appendix A. Complete Verbatim C99 Reference Solver (`sha3_r5_solver.c`)

SHA-256: `b0bad18948d6bd9d78e95707a32cad250e7e812fd90ec660b051f091c8d4ee7f`
Compile: `clang -O2 -mgeneral-regs-only -fno-builtin -Wall -Wextra -Werror sha3_r5_solver.c -o sha3_r5_solver`
Run `/dev/urandom` campaign: `./sha3_r5_solver URANDOM_CSV 600 160000 ./cert_out`
Run `SHA3-256` campaign: `./sha3_r5_solver SHA3_CSV hashsmash-v22-sha3 600 160000`
Replay exact 256-bit hex seeds: `./sha3_r5_solver HEX_CSV seeds.txt 160000`
Run built-in PMU audits: `NOOP`, `P_STAT`, `P 750000 40 160000`, `PC 750000 40 160000`, `E_K0 750000 40 160000`, `E_OSTEP 750000 40 160000`, `E_AUDIT [k] [dup] [dw]`
*(C line `k` below corresponds to `proof.md` line `k + 312`.)*

```c
/*
 * sha3_r5_solver.c — Zero-Advice, Zero-Preprocessing, Sub-1-MiB C99 Solver
 * for 5-Round SHA3-256 Ordinary Collisions (HashSmash collision-frontier-v5 / hashsmash-scalar-tm-v1)
 *
 * Algorithmic architecture (100% original online discovery + solver):
 *   Stage P (Online Zero-Advice Discovery + 4-Way M1 Sculpting):
 *     - Exact theta^{-1} via T^191 + (x,z)-circulant symmetry (order(theta_C) = 192) & O(1) D2_COL L^{-1}.
 *     - Exact distance-2 bz-collision 5-cycle core enumeration + two-pass w4==0 / w4<=4 hull DFS
 *       + sorted-PRE early-break 9^5 backward MitM -> discovers optimal 10-bit core (min_w1=127, w3=19, w4=0).
 *     - Sparse touch-reset online B1-hypergraph beam search (beam=16) -> discovers global-optimum m=9 frozen
 *       subset E_frozen (0xea2049, passive codim 51) and 6 global-optimum nested k=1..3 extensions (m=10..12).
 *     - 4-way 256-bit Word-RAM 5-round Keccak M1 sculpting (1,536 FIPS 202 SHAKE256 blocks = 384 calls, top-8 kept).
 *   Stage C (Dead-R1-Exact A1d Hillclimb + 2-Watched XOR/BRow CDCL + Super-Schur Coset-Exact Linearization):
 *     - Lazy 200-pair exact capacity pre-filter + strong dead-R1 penalty + 16-start hillclimb (max 28 zero rows).
 *     - FastUNSAT level-0 propagation before heap init + 2-watched X3/X5 + 32-bit fast BRow + hole-sift heap.
 *     - Block-Schur R0 elimination (~94 eqs in ~221 vars) + red[5]-hoisted M0-coset-exact KB10/W2_KILL +
 *       4-way 256-bit 1-round Keccak B1 basis + cached R1 Gauss + K\V0 coset rescue + warm-CDCL blocking.
 *   Stage E (Invariant-K0 S_9 Nested Frozen-Fiber + Dickson +1 + EqMajor LUT_XX + B=8 FES + Direct dB1_W):
 *     - Sparse-lane Q_K0/CROSS_OUT_K0 + invariant Q_pair[64][64] tensor + exact B&B Dickson +1 -> m=10..13.
 *     - Pure 7-prim SWAR 8x8 transpose + Equation-major LUT4+LUT_XX[7][16] 256-bit FES init (60e*(db+1)).
 *     - Strict <=16-register tightened rolled B=8 Blocked Gray FES (96..120 ops/step, zero residual checks).
 *     - Direct 256-bit w_bits->B1_w recon + packed 7-word R2-hit buffer feeding pack4_7w directly (220+22*pop(w))
 *       + lazy M_w + 4-way R2/R4-CAN_COLLIDE filter (1,650 ops/batch).
 *   Randomness:
 *     - Zero non-cryptographic PRNG in the solver core: all internal coin streams derive from a fresh 256-bit
 *       trial seed via charged FIPS 202 SHAKE256 (Keccak-p[1600, 24], 4-way for M1 blocks and byte-buffered for Stage C).
 *
 * Machine model compliance:
 *   - Pure 7-primitive Word-RAM256 + scalar subset: ZERO udiv/sdiv/cnt/clz/cls/rbit/rev/FP/NEON
 *     in the entire audited solver core (verified via clang -O2 -mgeneral-regs-only -fno-builtin + otool -tV).
 *   - Custom scalar s5_memcpy/s5_memset/s5_memcmp prevent dynamic libSystem NEON calls in PMU audits.
 *   - Strict sub-1-MiB total memory (static .text+.data+.bss + worst-case stack + single-run heap < 2^20 B).
 *   - Strict pre-operation hard-cap enforcement with R5_IO_RESERVE = 14,000 wops (0 cap overruns).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define C5_COMPS_WOPS  1355ULL
#define R5_IO_RESERVE  14000ULL

/* Pure-scalar C99 strict-aliasing-safe memory helpers (no libSystem NEON memcpy/memset/memcmp!) */
#if defined(__GNUC__) || defined(__clang__)
typedef uint64_t __attribute__((may_alias)) s5_u64a;
#endif
static void *s5_memcpy(void *dst, const void *src, size_t n) {
    uint8_t *d = (uint8_t *)dst; const uint8_t *s = (const uint8_t *)src;
#if defined(__GNUC__) || defined(__clang__)
    if ((((uintptr_t)d | (uintptr_t)s) & 7u) == 0u) {
        s5_u64a *d64 = (s5_u64a *)dst; const s5_u64a *s64 = (const s5_u64a *)src;
        while (n >= 8u) { *d64++ = *s64++; n -= 8u; }
        d = (uint8_t *)d64; s = (const uint8_t *)s64;
    }
#endif
    while (n--) *d++ = *s++;
    return dst;
}
static void *s5_memset(void *dst, int c, size_t n) {
    uint8_t *d = (uint8_t *)dst, b = (uint8_t)c;
#if defined(__GNUC__) || defined(__clang__)
    if ((((uintptr_t)d) & 7u) == 0u) {
        uint64_t w = (uint64_t)b; w |= w << 8; w |= w << 16; w |= w << 32;
        s5_u64a *d64 = (s5_u64a *)dst;
        while (n >= 8u) { *d64++ = w; n -= 8u; }
        d = (uint8_t *)d64;
    }
#endif
    while (n--) *d++ = b;
    return dst;
}
static int s5_memcmp(const void *a, const void *b, size_t n) {
    const uint8_t *p = (const uint8_t *)a, *q = (const uint8_t *)b;
    while (n--) { if (*p != *q) return (int)*p - (int)*q; p++; q++; }
    return 0;
}
#undef memcpy
#undef memset
#undef memcmp
#define memcpy s5_memcpy
#define memset s5_memset
#define memcmp s5_memcmp

/* ======================= BEGIN AUDITED SOLVER CORE ======================= */

typedef struct { uint64_t w[4]; } u256;
typedef struct { uint64_t lo, hi; } u128;

/* Pure 7-primitive small LUTs (zero mul, zero div, zero ctz/clz/popcnt!) */
static uint8_t CTZ8[256];
static uint8_t PAR5[32];
static const uint8_t MOD5[32] = {
    0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1
};
static const uint8_t DIV5[32] = {
    0,0,0,0,0, 1,1,1,1,1, 2,2,2,2,2, 3,3,3,3,3, 4,4,4,4,4, 5,5,5,5,5, 6,6
};
static const uint8_t RHO[25] = {
    0, 1, 62, 28, 27,  36, 44, 6, 55, 20,  3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,  18, 2, 61, 56, 14
};
static const uint64_t RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
    0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008AULL, 0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
    0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL, 0x000000000000800AULL, 0x800000008000000AULL,
    0x8000000080008081ULL, 0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};
static const int8_t VL002_WT[32] = {
     0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,
     2, -1, -1, -1,  3,  3, -1, -1,  3, -1,  3, -1,  4,  4,  4,  4
};

/* Pure 7-primitive bit operations (NO ctz, NO clz, NO popcnt, NO mul, NO div) */
static inline uint64_t rol64(uint64_t x, int r) {
    r &= 63;
    return r ? ((x << r) | (x >> (64 - r))) : x;
}
static inline int ctz16(uint32_t x) {
    uint32_t lo = x & 0xFFu;
    return lo ? (int)CTZ8[lo] : (8 + (int)CTZ8[(x >> 8) & 0xFFu]);
}
static inline int ctz32(uint32_t x) {
    int n = 0;
    if ((x & 0xFFFFu) == 0u) { n += 16; x >>= 16; }
    if ((x & 0x00FFu) == 0u) { n += 8;  x >>= 8;  }
    return n + (int)CTZ8[x & 0xFFu];
}
static inline int ctz64(uint64_t x) {
    int n = 0;
    if ((x & 0xFFFFFFFFULL) == 0ULL) { n += 32; x >>= 32; }
    uint32_t lo = (uint32_t)x;
    if ((lo & 0xFFFFu) == 0u) { n += 16; lo >>= 16; }
    if ((lo & 0x00FFu) == 0u) { n += 8;  lo >>= 8;  }
    return n + (int)CTZ8[lo & 0xFFu];
}
static inline int pop32(uint32_t x) {
    x = x - ((x >> 1) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2) & 0x33333333u);
    x = (x + (x >> 4)) & 0x0F0F0F0Fu;
    x = x + (x >> 8);
    x = x + (x >> 16);
    return (int)(x & 0x3Fu);
}
static inline int pop64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    x = x + (x >> 8);
    x = x + (x >> 16);
    x = x + (x >> 32);
    return (int)(x & 0x7Fu);
}
static inline int par32(uint32_t x) {
    x ^= x >> 16; x ^= x >> 8; x ^= x >> 4;
    return (int)((0x6996u >> (x & 15u)) & 1u);
}
static inline int par64(uint64_t x) {
    x ^= x >> 32;
    return par32((uint32_t)x);
}
static inline int mul5(int v) { return (v << 2) + v; }

/* 256-bit Word-RAM primitives */
static inline u256 u256_xor(u256 a, u256 b) {
    u256 r; r.w[0]=a.w[0]^b.w[0]; r.w[1]=a.w[1]^b.w[1]; r.w[2]=a.w[2]^b.w[2]; r.w[3]=a.w[3]^b.w[3]; return r;
}
static inline u256 u256_or(u256 a, u256 b) {
    u256 r; r.w[0]=a.w[0]|b.w[0]; r.w[1]=a.w[1]|b.w[1]; r.w[2]=a.w[2]|b.w[2]; r.w[3]=a.w[3]|b.w[3]; return r;
}
static inline u256 u256_and(u256 a, u256 b) {
    u256 r; r.w[0]=a.w[0]&b.w[0]; r.w[1]=a.w[1]&b.w[1]; r.w[2]=a.w[2]&b.w[2]; r.w[3]=a.w[3]&b.w[3]; return r;
}
static inline u256 u256_not(u256 a) {
    u256 r; r.w[0]=~a.w[0]; r.w[1]=~a.w[1]; r.w[2]=~a.w[2]; r.w[3]=~a.w[3]; return r;
}
static inline u256 u256_rol64(u256 a, int r) {
    if (!r) return a;
    u256 out;
    out.w[0] = rol64(a.w[0], r); out.w[1] = rol64(a.w[1], r);
    out.w[2] = rol64(a.w[2], r); out.w[3] = rol64(a.w[3], r);
    return out;
}
static inline int u256_has_zero(u256 a) {
    return (~(a.w[0] & a.w[1] & a.w[2] & a.w[3])) != 0ULL;
}

/* Global wop accounting & hard cap */
static uint64_t g_wops_p = 0, g_wops_c = 0, g_wops_es = 0, g_wops_ev = 0;
static uint64_t g_wops_cap = 0;
static inline uint64_t total_wops(void) { return g_wops_p + g_wops_c + g_wops_es + g_wops_ev; }
static inline int cap_allows(uint64_t add) {
    return (!g_wops_cap) || (total_wops() + add + R5_IO_RESERVE <= g_wops_cap);
}

/* ======================= Persistent Small Tables (~135 KiB) ======================= */
static uint8_t  CHI5[32], CHI_WT[32], PRE[32][16], PRE_CNT[32], MIN_W1_ROW[32];
static uint8_t  W2_KILL[32][8], W2_KILL_CNT[32];
static uint8_t  CHI_EQ_CNT[32][32], CHI_EQ_M[32][32][4], CHI_EQ_R[32][32][4];
static uint8_t  PI_DST[25], PI_INV_X[25], PI_INV_Y[25], PI_INV_AX[5][5], PI_INV_OFF[5][5];
static uint8_t  CAN_COLLIDE_R4[32];

static uint64_t TINV_COL[320][5], D2_COL[320][5];
static uint64_t B0D_ALLOW[2][32][2];
static uint8_t  B0D_BIT_ALLOW[32][5];
static uint32_t A1_FREE_D[32][5];
static uint8_t  W2_FREE_AX_C[32][32][8][2];
static uint8_t  KB10_FREE_C[10][8];
static uint8_t  HAS_A1_FREE[32][5];
static uint8_t  PAIR_OK[2][32][2];

static uint8_t  D0D_PAIR_CNT[5][64], D0D_PAIR_Y[5][64][2], D0D_PAIR_Z[5][64][2], D0D_PAIR_X[5][64][2];
static uint8_t  ROW_CAP_CNT[320], ROW_CAP_D0X[320][2], ROW_CAP_D0Z[320][2], ROW_CAP_XP[320][2];
typedef struct { uint16_t r0, r1; uint8_t xp0, xp1, lane0, lane1, z, pad; } CapPair;
static CapPair  CAP_PAIRS[208];
static int      N_CAP_PAIRS = 0;

static uint32_t SINGLE_H1[32];
static uint64_t SINGLE_H2[32][3];
static uint8_t  H2_PAIR[160][2];
static int      N_H2_PAIRS = 0;

static u256     MASK_X[8], MASK_XX[8][8];
static u256     LUT4_LO[16], LUT4_HI[16], LUT_XX[7][16];

static uint64_t CORE_A2[25], CORE_B2[25], CORE_A3[25], CORE_B3[25];
static u256     CORE_B3_4W[25];
static uint8_t  ACT_S[5][64];
typedef struct { uint8_t y, z, m5, r; } R2Eq;
static R2Eq     R2_EQS[24];
static uint64_t R2_EQ_A2[24][25];
static uint8_t  R2_EQ_L[24][25], R2_EQ_NL[24];

static uint8_t  ACT_Y[64], ACT_Z[64], ACT_NC[64], ACT_OFF[64], ACT_CANDS[64][10];
static uint8_t  ACT_R1_CNT[64][10], ACT_R1_AY[64][10][4];
static uint16_t ACT_R1_COL[64][10][4];
static int      N_ACT_ROWS = 0;
static uint64_t LINV_POOL[128][25];

static uint32_t E_FROZEN_MASK = 0;
static int      E_FROZEN_LIST[9], E_REM_LIST[15];
static int      EXT_CAND_E[12][4], EXT_CAND_K[12], N_EXT_CANDS = 0;
typedef struct { uint8_t y, z, pad0, pad1; uint32_t h1_ok; uint64_t h2[3]; } PassiveCutRow;
static PassiveCutRow FROZ_ROWS[64];
static int      N_FROZ_ROWS = 0;
static PassiveCutRow EXT_ROWS[12][40];
static int      N_EXT_ROWS[12];

/* Stage C -> Stage E handoff (~45 KiB) */
static uint64_t g_V_M0[25], g_V_DM[25], g_V_bas[128][17], g_V_dB1[128][25];
static int      g_V_dim = 0;
static u128     g_K0_piv[128];
static uint8_t  g_K0_has[128];
static int      g_R1_blk_rows[16], g_R1_nblk = 0;
static uint8_t  CUR_NF[320];

/* ======================= Stage C Compact SAT State (~135 KiB) ======================= */
#define MAX_V   2200
#define MAX_LC  256
#define MAX_LP  12288
#define LIT_NONE  0xFFFCu
#define LIT_TRUE  0xFFFDu
#define LIT_FALSE 0xFFFEu

typedef struct { uint16_t v[3], pad; } X3;
typedef struct { uint16_t v[5], pad; } X5;
typedef struct { uint64_t a0, a1; uint16_t lits[8]; } BRow;     /* 32 B */
typedef struct { uint32_t off; uint16_t len, lbd; int32_t n0, n1; } LMeta; /* 16 B */

typedef struct {
    int nvars, nx3, nx5, nlcls, lpool_sz, trail_sz, qhead, dlevel, heap_sz, n_init;
    uint16_t init_u[1024], trail[MAX_V], trail_pos[MAX_V], trail_lim[MAX_V], level[MAX_V];
    uint16_t reason_id[MAX_V], heap[MAX_V], heap_pos[MAX_V], act[MAX_V], act_inc;
    uint8_t  vflags[MAX_V], reason_kind[MAX_V];
    int32_t  w_head[2 * MAX_V];
    int16_t  xw_head[MAX_V], xw_next[1280]; /* 2-watched vars for 320 X3 + 320 X5 (entry = (gid<<1)|slot) */
    uint16_t g_off[MAX_V + 1], g_occ[3072]; /* BRow occurrences only (max <= 2240) */
    X3 x3[320]; X5 x5[320]; BRow brows[320];
    uint16_t confl[32], learnt[MAX_V], lbd_mark[MAX_V], lbd_stamp;
    int confl_len;
    uint16_t B0d_v[5][5][64], D0d_v[5][64];
    LMeta lmeta[MAX_LC]; uint16_t lpool[MAX_LP];
} Sat;
static Sat S;

typedef struct { uint64_t st[25]; int bpos; } Shake256;
static Shake256 g_crng;

/* ======================= Shared Non-Overlapping Stage Work Union (~380 KiB) ======================= */
typedef struct { uint32_t key; uint8_t w; uint8_t a[5]; uint16_t pad; int32_t next; } MitmE; /* 16 B */
typedef struct {
    int32_t  head[1 << 12];        /* 16 KiB */
    MitmE    ents[2048];           /* 32 KiB */
    uint8_t  adj[100][100];        /* 10 KiB */
    uint8_t  pred[100][100];       /* 10 KiB */
    uint8_t  adj_dr[100][64][8];   /* 51.2 KiB */
    uint8_t  adj_dr_cnt[100][64];  /* 6.4 KiB */
    uint64_t seen_cyc[1024];       /* 8 KiB */
    uint64_t opt_b4[10][16][5];    /* 6.4 KiB */
    uint64_t c2_opt[10][9][5];     /* 3.6 KiB */
    uint64_t d2_opt[10][9][5];     /* 3.6 KiB */
} MitmWork; /* ~145 KiB total, non-overlapping with ExtWork & EWork */

typedef struct {
    uint16_t mbit;
    uint8_t  rhs, n_floc, n_c;
    uint16_t floc[4];
    uint16_t ccol[10];
} LocPiv; /* 34 B */

typedef struct {
    /* Super-Schur R0 workspace (~95 KiB vs old 147 KiB piv[1080][17]!) */
    uint64_t cpiv[320][6];    /* 15.4 KiB */
    uint64_t c_expr[320][4];  /* 10.2 KiB */
    uint64_t rpiv[512][9];    /* 36.9 KiB (up to 512 reduced vars = 8 words + rhs) */
    uint64_t Vred[512][5];    /* 20.5 KiB */
    uint64_t V_C[320][5];     /* 12.8 KiB */
    LocPiv   lpivs[1080];     /* 36.7 KiB */
    uint64_t V0T[1080][5];    /* 43.2 KiB */
    uint64_t V0M[320][17];    /* 43.5 KiB */
    uint64_t V0_fin[320][17]; /* 43.5 KiB */
    uint64_t B1_bas[320][25]; /* 64.0 KiB */
    uint64_t wpiv[320][5];    /* 12.8 KiB */
    uint64_t piv1[320][6];    /* 15.4 KiB */
    uint64_t pcomb[320][3];   /*  7.7 KiB */
    uint8_t  chas[320], rhas[512], whas[320], has1[320];
} ExtWork; /* ~355 KiB (364,016 B) */

typedef struct {
    uint64_t dM_K0[64][17];
    uint64_t dB1_K0[64][25];
    uint64_t dB1_U[32][25];
    uint64_t dB1_Y[20][25];
    u256     P_dB1[16][7];    /* 3,584 B: direct 256-bit pivot subsets for w_bits -> B1_w */
    u256     dB1_W[22][7];    /* 4,928 B: direct 256-bit free-var basis for w_bits -> B1_w */
    u256     B1_w0[7];        /*   224 B: B1_y ^ P_dB1[u0_pmask] */
    uint64_t Q_K0[15][64];
        uint64_t Q_K0_F[15][64];
    uint16_t Q_pair[64][64];  /* 8 KiB: transposed 15-bit quadratic tensor for fast ostep rebuild */
    uint64_t Um_cand[12][64];
    int      dum_cand[12];
} EWork; /* ~71 KiB */

static union {
    MitmWork mitm;
    ExtWork  ext;
    EWork    es;
} G;

/* ======================= Core Keccak Primitives (Scalar & 4-Way 256-Bit) ======================= */
static void apply_L(const uint64_t in[25], uint64_t out[25]) {
    uint64_t C[5], D[5];
    for (int x = 0; x < 5; x++) C[x] = in[x]^in[x+5]^in[x+10]^in[x+15]^in[x+20];
    for (int x = 0; x < 5; x++) D[x] = C[MOD5[x+4]] ^ rol64(C[MOD5[x+1]], 1);
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int x = 0; x < 5; x++) {
            int idx = x + by;
            out[PI_DST[idx]] = rol64(in[idx] ^ D[x], RHO[idx]);
        }
    }
}

static void keccak_p(const uint64_t in[25], uint64_t out[25], int rounds) {
    uint64_t A[25], B[25];
    memcpy(A, in, 200);
    for (int rd = 0; rd < rounds; rd++) {
        apply_L(A, B);
        for (int y = 0; y < 5; y++) {
            int b = mul5(y);
            uint64_t t0=B[b], t1=B[b+1], t2=B[b+2], t3=B[b+3], t4=B[b+4];
            A[b]  =t0^((~t1)&t2); A[b+1]=t1^((~t2)&t3); A[b+2]=t2^((~t3)&t4);
            A[b+3]=t3^((~t4)&t0); A[b+4]=t4^((~t0)&t1);
        }
        A[0] ^= RC[rd];
    }
    memcpy(out, A, 200);
}

/* Literal 4-way 256-bit Word-RAM Keccak linear & chi+iota kernels (audited in experiments/verify_r5.py) */
static void apply_L_4way(const u256 in[25], u256 out[25]) {
    u256 C[5], D[5];
    for (int x = 0; x < 5; x++)
        C[x] = u256_xor(u256_xor(u256_xor(in[x], in[x+5]), u256_xor(in[x+10], in[x+15])), in[x+20]);
    for (int x = 0; x < 5; x++)
        D[x] = u256_xor(C[MOD5[x+4]], u256_rol64(C[MOD5[x+1]], 1));
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int x = 0; x < 5; x++) {
            int idx = x + by;
            out[PI_DST[idx]] = u256_rol64(u256_xor(in[idx], D[x]), RHO[idx]);
        }
    }
}

static void chi_iota_4way(const u256 B[25], u256 A[25], int rd) {
    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        u256 t0=B[b], t1=B[b+1], t2=B[b+2], t3=B[b+3], t4=B[b+4];
        A[b]   = u256_xor(t0, u256_and(u256_not(t1), t2));
        A[b+1] = u256_xor(t1, u256_and(u256_not(t2), t3));
        A[b+2] = u256_xor(t2, u256_and(u256_not(t3), t4));
        A[b+3] = u256_xor(t3, u256_and(u256_not(t4), t0));
        A[b+4] = u256_xor(t4, u256_and(u256_not(t0), t1));
    }
    uint64_t rc = RC[rd];
    A[0].w[0]^=rc; A[0].w[1]^=rc; A[0].w[2]^=rc; A[0].w[3]^=rc;
}

static void keccak_p_4way(const u256 in[25], u256 out[25], int rounds) {
    u256 A[25], B[25];
    memcpy(A, in, sizeof(A));
    for (int rd = 0; rd < rounds; rd++) {
        apply_L_4way(A, B);
        chi_iota_4way(B, A, rd);
    }
    memcpy(out, A, sizeof(A));
}

/* Charged FIPS 202 SHAKE256 cryptographic coin stream (rate = 136 B, Keccak-p[1600, 24]) */
static void shake256_init_tag(Shake256 *sh, const uint8_t seed32[32], uint8_t tag, uint64_t *wops) {
    memset(sh->st, 0, sizeof(sh->st));
    for (int l = 0; l < 4; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)seed32[b0 + b]) << (b << 3);
        sh->st[l] = v;
    }
    sh->st[4] = (uint64_t)tag | (0x1FULL << 8);
    sh->st[16] |= (0x80ULL << 56);
    keccak_p(sh->st, sh->st, 24);
    sh->bpos = 0;
    *wops += 6600ULL;
}
static inline uint8_t shake256_u8(Shake256 *sh, uint64_t *wops) {
    if (sh->bpos >= 136) {
        keccak_p(sh->st, sh->st, 24);
        sh->bpos = 0;
        *wops += 6600ULL;
    }
    int p = sh->bpos++;
    return (uint8_t)(sh->st[p >> 3] >> ((p & 7) << 3));
}
static inline int rand_mod_small(Shake256 *sh, int n, uint64_t *wops) {
    uint32_t r = (uint32_t)(shake256_u8(sh, wops) & 15u);
    while ((int)r >= n) r -= (uint32_t)n;
    return (int)r;
}

/* Exact 5-round SHA3-256 on 271-byte 2-block messages (byte 135 of block 2 = 0x86) */
static void sha3_256_r5_271(const uint8_t msg[271], uint8_t out[32]) {
    uint64_t st[25]; memset(st, 0, sizeof(st));
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)msg[b0 + b]) << (b << 3);
        st[l] ^= v;
    }
    keccak_p(st, st, 5);
    uint8_t blk2[136]; memcpy(blk2, msg + 136, 135); blk2[135] = 0x86u;
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)blk2[b0 + b]) << (b << 3);
        st[l] ^= v;
    }
    keccak_p(st, st, 5);
    for (int l = 0; l < 4; l++) {
        int b0 = l << 3;
        for (int b = 0; b < 8; b++) out[b0 + b] = (uint8_t)(st[l] >> (b << 3));
    }
}

static int chi_trans_eqs(int din, int dout, uint8_t m5[4], uint8_t r5[4]) {
    uint8_t s0 = 0, db[5], dp[5]; memset(db, 0, sizeof(db)); memset(dp, 0, sizeof(dp)); int ns = 0, nd = 0;
    for (int v = 0; v < 32; v++) if ((CHI5[v] ^ CHI5[v ^ din]) == dout) {
        if (!ns) { s0 = (uint8_t)v; ns = 1; }
        else {
            int t = v ^ s0;
            while (t) {
                int p = (int)CTZ8[t];
                if (dp[p]) t ^= dp[p];
                else { dp[p] = (uint8_t)t; db[nd++] = (uint8_t)t; break; }
            }
        }
    }
    if (!ns) return -1;
    uint8_t piv[5]; memset(piv, 0, sizeof(piv)); int ne = 0;
    for (int m = 1; m < 32; m++) {
        int ok = 1;
        for (int i = 0; i < nd; i++) if (PAR5[m & db[i]]) { ok = 0; break; }
        if (!ok) continue;
        int t = m;
        while (t) {
            int p = (int)CTZ8[t];
            if (piv[p]) t ^= piv[p];
            else { piv[p] = (uint8_t)t; m5[ne] = (uint8_t)m; r5[ne] = PAR5[m & s0]; ne++; break; }
        }
        if (ne == 5 - nd) break;
    }
    return ne;
}

/* ======================= Stage P: Zero-Advice Online Discovery ======================= */
typedef struct { uint8_t x, y1, y2, p1, p2, r1, r2, dr; } DirEdge;
typedef struct { int es[5]; int w3; uint64_t hull_sc; } CoreCand;

static __attribute__((noinline)) void stage_p_init_static(void) {
    /* 0. Init CTZ8[256] & PAR5[32] (pure shifts/loops, zero ctz/popcnt) */
    CTZ8[0] = 8;
    for (int i = 1; i < 256; i++) {
        int c = 0, t = i;
        while ((t & 1) == 0) { c++; t >>= 1; }
        CTZ8[i] = (uint8_t)c;
    }
    for (int i = 0; i < 32; i++) PAR5[i] = (uint8_t)((0x6996u >> ((i ^ (i >> 4)) & 15)) & 1u);

    /* 1. Elementary chi_5, pi/rho, MASK_X/XX, LUT4_LO/HI, LUT_XX[7][16], SINGLE_H1 & SINGLE_H2 */
    for (int v = 0; v < 32; v++) {
        int o = 0;
        for (int x = 0; x < 5; x++)
            o |= (((v >> x) & 1) ^ ((~((v >> MOD5[x+1]) & 1) & 1) & ((v >> MOD5[x+2]) & 1))) << x;
        CHI5[v] = (uint8_t)o;
    }
    for (int m = 0; m < 32; m++) {
        int ok = 0;
        for (int v = 0; v < 32; v++) if (((CHI5[v] ^ CHI5[v ^ m]) & 0x0F) == 0) { ok = 1; break; }
        CAN_COLLIDE_R4[m] = (uint8_t)ok;
    }
    memset(PRE_CNT, 0, sizeof(PRE_CNT));
    memset(MIN_W1_ROW, 9, sizeof(MIN_W1_ROW));
    memset(W2_KILL_CNT, 0, sizeof(W2_KILL_CNT));
    uint8_t chi_outs[32][16], chi_out_cnt[32];
    memset(chi_out_cnt, 0, sizeof(chi_out_cnt));
    for (int din = 0; din < 32; din++) {
        uint32_t seen = 0; int cnt = 0;
        for (int v = 0; v < 32; v++) {
            int o = CHI5[v] ^ CHI5[v ^ din];
            if (!((seen >> o) & 1u)) { seen |= 1u << o; chi_outs[din][cnt++] = (uint8_t)o; }
        }
        chi_out_cnt[din] = (uint8_t)cnt;
        int w = 0; while ((1 << w) < cnt) w++;
        for (int i = 0; i < cnt; i++) {
            int dout = chi_outs[din][i];
            PRE[dout][PRE_CNT[dout]++] = (uint8_t)din;
            if (w < MIN_W1_ROW[dout]) MIN_W1_ROW[dout] = (uint8_t)w;
        }
        CHI_WT[din] = (uint8_t)w;
        if (w == 2) {
            int K[8], nk = 0;
            for (int u = 0; u < 32; u++) {
                int ok = 1;
                for (int x = 0; x < 5; x++) {
                    int x1 = MOD5[x+1], x2 = MOD5[x+2];
                    if ((((din>>x1)&1)&((u>>x2)&1)) ^ (((u>>x1)&1)&((din>>x2)&1))) { ok = 0; break; }
                }
                if (ok) K[nk++] = u;
            }
            for (int m = 1; m < 32; m++) {
                int sub[8], ns = 0;
                for (int i = 0; i < nk; i++) if (!PAR5[m & K[i]]) sub[ns++] = K[i];
                if (ns != 4) continue;
                int iso = 1;
                for (int i = 0; i < 4 && iso; i++) for (int j = i + 1; j < 4 && iso; j++)
                    for (int x = 0; x < 5; x++) {
                        int x1 = MOD5[x+1], x2 = MOD5[x+2];
                        if ((((sub[i]>>x1)&1)&((sub[j]>>x2)&1)) ^ (((sub[j]>>x1)&1)&((sub[i]>>x2)&1))) { iso = 0; break; }
                    }
                if (iso && W2_KILL_CNT[din] < 8) W2_KILL[din][W2_KILL_CNT[din]++] = (uint8_t)m;
            }
        }
    }
    /* Sort PRE[dout] by CHI_WT ascending for early-break MitM */
    for (int dout = 0; dout < 32; dout++) {
        int n = PRE_CNT[dout];
        for (int i = 1; i < n; i++) {
            uint8_t key = PRE[dout][i]; int j = i - 1;
            while (j >= 0 && CHI_WT[PRE[dout][j]] > CHI_WT[key]) { PRE[dout][j + 1] = PRE[dout][j]; j--; }
            PRE[dout][j + 1] = key;
        }
    }
    memset(CHI_EQ_CNT, 0, sizeof(CHI_EQ_CNT));
    for (int din = 0; din < 32; din++) for (int i = 0; i < chi_out_cnt[din]; i++) {
        int dout = chi_outs[din][i];
        CHI_EQ_CNT[din][dout] = (uint8_t)chi_trans_eqs(din, dout, CHI_EQ_M[din][dout], CHI_EQ_R[din][dout]);
    }
    for (int x = 0; x < 5; x++) for (int y = 0; y < 5; y++) {
        int p = y + mul5(MOD5[(x << 1) + y + (y << 1)]);
        PI_DST[x + mul5(y)] = (uint8_t)p; PI_INV_X[p] = (uint8_t)x; PI_INV_Y[p] = (uint8_t)y;
    }
    for (int bx = 0; bx < 5; bx++) for (int by = 0; by < 5; by++) {
        int p = bx + mul5(by), ax = PI_INV_X[p], ay = PI_INV_Y[p];
        PI_INV_AX[bx][by] = (uint8_t)ax; PI_INV_OFF[bx][by] = (uint8_t)((64 - RHO[ax + mul5(ay)]) & 63);
    }

    /* Fast SINGLE_H1 & SINGLE_H2 via 5-bit basis signatures + PAR5 */
    uint8_t h1_bas[32][4];
    for (int h = 1; h < 32; h++) {
        int nb = 0; uint8_t piv[5]; memset(piv, 0, sizeof(piv));
        for (int v = 1; v < 32 && nb < 4; v++) {
            if (PAR5[v & h]) continue;
            int t = v;
            while (t) {
                int p = (int)CTZ8[t];
                if (piv[p]) t ^= piv[p];
                else { piv[p] = (uint8_t)t; h1_bas[h][nb++] = (uint8_t)v; break; }
            }
        }
    }
    uint8_t h2_bas[160][3];
    N_H2_PAIRS = 0;
    for (int h1 = 1; h1 < 32; h1++) for (int h2 = h1 + 1; h2 < 32; h2++) {
        if ((h1 ^ h2) < h2) continue;
        H2_PAIR[N_H2_PAIRS][0] = (uint8_t)h1; H2_PAIR[N_H2_PAIRS][1] = (uint8_t)h2;
        int nb = 0; uint8_t piv[5]; memset(piv, 0, sizeof(piv));
        for (int v = 1; v < 32 && nb < 3; v++) {
            if (PAR5[v & h1] || PAR5[v & h2]) continue;
            int t = v;
            while (t) {
                int p = (int)CTZ8[t];
                if (piv[p]) t ^= piv[p];
                else { piv[p] = (uint8_t)t; h2_bas[N_H2_PAIRS][nb++] = (uint8_t)v; break; }
            }
        }
        N_H2_PAIRS++;
    }
    uint8_t bs[32][32];
    for (int u = 0; u < 32; u++) for (int v = 0; v < 32; v++) {
        int s = 0;
        for (int x = 0; x < 5; x++) {
            int x1 = MOD5[x+1], x2 = MOD5[x+2];
            if ((((u>>x1)&1)&((v>>x2)&1)) ^ (((v>>x1)&1)&((u>>x2)&1))) s |= 1 << x;
        }
        bs[u][v] = (uint8_t)s;
    }
    uint8_t h1_sig[32][6], h2_sig[160][3];
    for (int h = 1; h < 32; h++) {
        int k = 0;
        for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) h1_sig[h][k++] = bs[h1_bas[h][i]][h1_bas[h][j]];
    }
    for (int pi = 0; pi < N_H2_PAIRS; pi++) {
        h2_sig[pi][0] = bs[h2_bas[pi][0]][h2_bas[pi][1]];
        h2_sig[pi][1] = bs[h2_bas[pi][0]][h2_bas[pi][2]];
        h2_sig[pi][2] = bs[h2_bas[pi][1]][h2_bas[pi][2]];
    }
    for (int mm = 0; mm < 32; mm++) {
        SINGLE_H1[mm] = 0; SINGLE_H2[mm][0] = SINGLE_H2[mm][1] = SINGLE_H2[mm][2] = 0;
        if (!mm) { SINGLE_H1[0] = ~1u; SINGLE_H2[0][0] = ~0ULL; SINGLE_H2[0][1] = ~0ULL; SINGLE_H2[0][2] = (1ULL<<27)-1ULL; continue; }
        for (int h = 1; h < 32; h++) {
            if (!PAR5[h1_sig[h][0]&mm] && !PAR5[h1_sig[h][1]&mm] && !PAR5[h1_sig[h][2]&mm] &&
                !PAR5[h1_sig[h][3]&mm] && !PAR5[h1_sig[h][4]&mm] && !PAR5[h1_sig[h][5]&mm])
                SINGLE_H1[mm] |= 1u << h;
        }
        for (int pi = 0; pi < N_H2_PAIRS; pi++) {
            if (!PAR5[h2_sig[pi][0] & mm] && !PAR5[h2_sig[pi][1] & mm] && !PAR5[h2_sig[pi][2] & mm])
                SINGLE_H2[mm][pi >> 6] |= 1ULL << (pi & 63);
        }
    }

    /* 256-lane FES basis masks, LUT4_LO/HI, and 7-group quadratic LUT_XX[7][16] */
    {
        static const uint64_t MX6[6] = {
            0xAAAAAAAAAAAAAAAAULL, 0xCCCCCCCCCCCCCCCCULL, 0xF0F0F0F0F0F0F0F0ULL,
            0xFF00FF00FF00FF00ULL, 0xFFFF0000FFFF0000ULL, 0xFFFFFFFF00000000ULL
        };
        for (int a = 0; a < 6; a++) { uint64_t v = MX6[a]; MASK_X[a] = (u256){{v, v, v, v}}; }
        MASK_X[6] = (u256){{0ULL, ~0ULL, 0ULL, ~0ULL}};
        MASK_X[7] = (u256){{0ULL, 0ULL, ~0ULL, ~0ULL}};
    }
    for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++) MASK_XX[a][b] = u256_and(MASK_X[a], MASK_X[b]);
    for (int m = 0; m < 16; m++) {
        u256 lo = {{0,0,0,0}}, hi = {{0,0,0,0}};
        for (int a = 0; a < 4; a++) if ((m >> a) & 1) { lo = u256_xor(lo, MASK_X[a]); hi = u256_xor(hi, MASK_X[4 + a]); }
        LUT4_LO[m] = lo; LUT4_HI[m] = hi;
    }
    {
        u256 p28[28]; int pi = 0;
        for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) p28[pi++] = MASK_XX[a][b];
        for (int g = 0; g < 7; g++) {
            for (int m = 0; m < 16; m++) {
                u256 acc = {{0,0,0,0}};
                for (int bit = 0; bit < 4; bit++) if ((m >> bit) & 1) acc = u256_xor(acc, p28[(g << 2) + bit]);
                LUT_XX[g][m] = acc;
            }
        }
    }
    g_wops_p += 1500000ULL;

    /* 2. Exact theta^{-1} via T^191 + (x,z)-circulant symmetry (TINV_COL & D2_COL only) */
    {
        uint64_t invc[5] = {1ULL, 0ULL, 0ULL, 0ULL, 0ULL};
        for (int iter = 0; iter < 191; iter++) {
            uint64_t nc[5];
            for (int x = 0; x < 5; x++) nc[x] = invc[x] ^ invc[MOD5[x+4]] ^ rol64(invc[MOD5[x+1]], 1);
            for (int x = 0; x < 5; x++) invc[x] = nc[x];
        }
        for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
            int idx = (x << 6) + z;
            for (int t = 0; t < 5; t++) {
                uint64_t vc = rol64(invc[MOD5[t + 5 - x]], z);
                TINV_COL[idx][t] = vc;
                D2_COL[idx][t] = vc ^ ((t == x) ? (1ULL << z) : 0ULL);
            }
        }
    }
    g_wops_p += 100000ULL;

    /* 3. Stage C lookup tables (only loop over valid reachable (d, dout) pairs!) */
    memset(B0D_ALLOW, 0, sizeof(B0D_ALLOW)); memset(B0D_BIT_ALLOW, 0, sizeof(B0D_BIT_ALLOW));
    memset(A1_FREE_D, 0, sizeof(A1_FREE_D)); memset(W2_FREE_AX_C, 0, sizeof(W2_FREE_AX_C));
    for (int d = 1; d < 32; d++) {
        int is_w4 = (CHI_WT[d] == 4);
        for (int b = 0; b < 32; b++) {
            int dout = CHI5[b] ^ CHI5[b ^ d], v3 = (b >> 3) & 1, v4 = (b >> 4) & 1;
            B0D_ALLOW[0][dout][v4] |= 1ULL << (d + (v3 << 5));
            if (!is_w4) B0D_ALLOW[1][dout][v4] |= 1ULL << (d + (v3 << 5));
            for (int x = 0; x < 5; x++) B0D_BIT_ALLOW[dout][x] |= (uint8_t)(1u << ((d >> x) & 1));
        }
    }
    for (int x = 0; x < 5; x++) B0D_BIT_ALLOW[0][x] = 1u;
    for (int ban = 0; ban < 2; ban++) {
        PAIR_OK[ban][0][0] = 0x3u; PAIR_OK[ban][0][1] = 0x3u;
        for (int dout = 1; dout < 32; dout++) {
            uint8_t m3 = 0, m4 = 0;
            for (int v4 = 0; v4 < 2; v4++) {
                uint64_t a = B0D_ALLOW[ban][dout][v4];
                for (int v3 = 0; v3 < 2; v3++) {
                    uint32_t dm = (uint32_t)(v3 ? (a >> 32) : a);
                    if (!dm) continue;
                    if (dm & 0x00FF00FFu) m3 |= (uint8_t)(1u << (0 | v3));
                    if (dm & 0xFF00FF00u) m3 |= (uint8_t)(1u << (2 | v3));
                    if (dm & 0x0000FFFFu) m4 |= (uint8_t)(1u << (0 | v4));
                    if (dm & 0xFFFF0000u) m4 |= (uint8_t)(1u << (2 | v4));
                }
            }
            PAIR_OK[ban][dout][0] = m3; PAIR_OK[ban][dout][1] = m4;
        }
    }
    for (int d = 1; d < 32; d++) {
        uint8_t s0[32], s1[32]; memset(s0, 0, sizeof(s0)); memset(s1, 0, sizeof(s1));
        for (int b = 0; b < 32; b++) {
            int dout = CHI5[b] ^ CHI5[b ^ d]; uint8_t o = CHI5[b];
            s0[dout] |= (uint8_t)((~o) & 31); s1[dout] |= (uint8_t)(o & 31);
        }
        for (int oi = 0; oi < chi_out_cnt[d]; oi++) {
            int dout = chi_outs[d][oi];
            uint8_t both = s0[dout] & s1[dout];
            for (int ax = 0; ax < 5; ax++) if ((both >> ax) & 1) A1_FREE_D[dout][ax] |= 1u << d;
            if (CHI_WT[d] == 2) {
                for (int ki = 0; ki < W2_KILL_CNT[d]; ki++) {
                    int m5 = W2_KILL[d][ki]; uint8_t s0a=0,s1a=0,s0b=0,s1b=0; int ca=0,cb=0;
                    for (int b = 0; b < 32; b++) if ((CHI5[b] ^ CHI5[b ^ d]) == dout) {
                        uint8_t o = CHI5[b];
                        if (!PAR5[b & m5]) { s0a |= (uint8_t)((~o)&31); s1a |= (uint8_t)(o&31); ca++; }
                        else { s0b |= (uint8_t)((~o)&31); s1b |= (uint8_t)(o&31); cb++; }
                    }
                    W2_FREE_AX_C[d][dout][ki][0] = ca ? (uint8_t)(s0a & s1a) : 0;
                    W2_FREE_AX_C[d][dout][ki][1] = cb ? (uint8_t)(s0b & s1b) : 0;
                }
            }
        }
    }
    static const uint8_t KB10_INIT[10][3] = {
        {1<<1, 1<<3, 1<<4}, {1<<2, 1<<4, 1<<0}, {1<<3, 1<<0, 1<<1}, {1<<4, 1<<1, 1<<2}, {1<<0, 1<<2, 1<<3},
        {1<<1, 1<<4, (1<<2)|(1<<3)}, {1<<0, 1<<2, (1<<3)|(1<<4)}, {1<<2, 1<<4, (1<<0)|(1<<1)},
        {1<<1, 1<<3, (1<<4)|(1<<0)}, {1<<0, 1<<3, (1<<1)|(1<<2)}
    };
    for (int rot = 0; rot < 10; rot++) {
        uint8_t s0[8], s1[8]; memset(s0, 0, sizeof(s0)); memset(s1, 0, sizeof(s1));
        for (int b = 0; b < 32; b++) {
            int c = PAR5[b & KB10_INIT[rot][0]] | (PAR5[b & KB10_INIT[rot][1]] << 1) | (PAR5[b & KB10_INIT[rot][2]] << 2);
            uint8_t o = CHI5[b]; s0[c] |= (uint8_t)((~o) & 31); s1[c] |= (uint8_t)(o & 31);
        }
        for (int cs = 0; cs < 8; cs++) KB10_FREE_C[rot][cs] = s0[cs] & s1[cs];
    }
    for (int ax = 0; ax < 5; ax++) HAS_A1_FREE[0][ax] = 1;
    for (int dout = 1; dout < 32; dout++) {
        uint64_t m64 = B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1];
        uint32_t m32 = (uint32_t)(m64 | (m64 >> 32));
        for (int ax = 0; ax < 5; ax++) HAS_A1_FREE[dout][ax] = ((A1_FREE_D[dout][ax] & m32) != 0u) ? 1 : 0;
    }
    memset(D0D_PAIR_CNT, 0, sizeof(D0D_PAIR_CNT)); memset(ROW_CAP_CNT, 0, sizeof(ROW_CAP_CNT));
    for (int y = 3; y < 5; y++) for (int x = 0; x < 5; x++) {
        int lane = x + mul5(y), xp = y, yp = MOD5[(x << 1) + y + (y << 1)], off = RHO[lane];
        for (int z = 0; z < 64; z++) if (lane >= 17 || (x == 1 && y == 3 && z >= 56)) {
            int zp = (z + off) & 63, r = (yp << 6) + zp;
            int c = D0D_PAIR_CNT[x][z]++;
            D0D_PAIR_Y[x][z][c] = (uint8_t)yp; D0D_PAIR_Z[x][z][c] = (uint8_t)zp; D0D_PAIR_X[x][z][c] = (uint8_t)xp;
            int rc = ROW_CAP_CNT[r]++;
            ROW_CAP_D0X[r][rc] = (uint8_t)x; ROW_CAP_D0Z[r][rc] = (uint8_t)z; ROW_CAP_XP[r][rc] = (uint8_t)xp;
        }
    }
    N_CAP_PAIRS = 0;
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) if (D0D_PAIR_CNT[x][z] == 2) {
        int r0 = ((int)D0D_PAIR_Y[x][z][0] << 6) + D0D_PAIR_Z[x][z][0];
        int r1 = ((int)D0D_PAIR_Y[x][z][1] << 6) + D0D_PAIR_Z[x][z][1];
        CAP_PAIRS[N_CAP_PAIRS++] = (CapPair){(uint16_t)r0, (uint16_t)r1, D0D_PAIR_X[x][z][0], D0D_PAIR_X[x][z][1], (uint8_t)(x+15), (uint8_t)(x+20), (uint8_t)z, 0};
    }
    g_wops_p += 450000ULL;

    /* 4. Zero-Advice Distance-2 bz-Collision 5-Cycle Core Discovery + Two-Pass w4==0 / w4<=4 Hull DFS */
    int diag_rho[5]; for (int x = 0; x < 5; x++) diag_rho[x] = RHO[x + mul5(x)];
    uint8_t pair_ok[25][25]; memset(pair_ok, 0, sizeof(pair_ok));
    for (int p = 0; p < 25; p++) for (int q = 0; q < 25; q++) {
        if (DIV5[p] == DIV5[q]) continue;
        int mp = 1 << MOD5[p], mq = 1 << MOD5[q];
        for (int i = 0; i < chi_out_cnt[mp]; i++) for (int j = 0; j < chi_out_cnt[mq]; j++)
            if (chi_outs[mp][i] == chi_outs[mq][j] && chi_outs[mp][i]) pair_ok[p][q] = 1;
    }
    DirEdge de[100]; int nde = 0;
    for (int x = 0; x < 5; x++) for (int y1 = 0; y1 < 5; y1++) for (int y2 = y1 + 1; y2 < 5; y2++) {
        int p1 = y1 + mul5(MOD5[(x << 1) + y1 + (y1 << 1)]);
        int p2 = y2 + mul5(MOD5[(x << 1) + y2 + (y2 << 1)]);
        int r1 = RHO[x + mul5(y1)], r2 = RHO[x + mul5(y2)];
        de[nde++] = (DirEdge){(uint8_t)x,(uint8_t)y1,(uint8_t)y2,(uint8_t)p1,(uint8_t)p2,(uint8_t)r1,(uint8_t)r2,(uint8_t)((r2-r1+64)&63)};
        de[nde++] = (DirEdge){(uint8_t)x,(uint8_t)y2,(uint8_t)y1,(uint8_t)p2,(uint8_t)p1,(uint8_t)r2,(uint8_t)r1,(uint8_t)((r1-r2+64)&63)};
    }
    uint8_t nadj[100], npred[100]; memset(nadj, 0, sizeof(nadj)); memset(npred, 0, sizeof(npred));
    memset(G.mitm.adj_dr_cnt, 0, sizeof(G.mitm.adj_dr_cnt));
    for (int i = 0; i < nde; i++) for (int j = 0; j < nde; j++) {
        if ((i >> 1) != (j >> 1) && pair_ok[de[i].p2][de[j].p1]) {
            G.mitm.adj[i][nadj[i]++] = (uint8_t)j;
            G.mitm.pred[j][npred[j]++] = (uint8_t)i;
            int dr = de[j].dr;
            if (G.mitm.adj_dr_cnt[i][dr] < 8) G.mitm.adj_dr[i][dr][G.mitm.adj_dr_cnt[i][dr]++] = (uint8_t)j;
        }
    }
    CoreCand best_cands[16]; memset(best_cands, 0, sizeof(best_cands)); int n_bc = 0;
    memset(G.mitm.seen_cyc, 0, sizeof(G.mitm.seen_cyc));

    for (int e1 = 0; e1 < nde; e1++) {
      int need2 = (64 - de[e1].dr) & 63;
      int cnt2 = G.mitm.adj_dr_cnt[e1][need2];
      int bz0 = de[e1].r1, bz1 = de[e1].r2;
      int y_p1_e1 = DIV5[de[e1].p1];
      for (int a2 = 0; a2 < cnt2; a2++) {
        int e2 = G.mitm.adj_dr[e1][need2][a2];
        if (e1 >= (e2 ^ 1)) continue;
        int y_p2_e2 = DIV5[de[e2].p2];
        int same_12 = (y_p1_e1 == y_p2_e2);
        for (int a0 = 0; a0 < npred[e1]; a0++) {
          int e0 = G.mitm.pred[e1][a0]; if ((e0 >> 1) == (e2 >> 1)) continue;
          int y_p2_e0 = DIV5[de[e0].p2];
          int same_012 = same_12 || (y_p2_e0 == y_p2_e2);
          int bz4 = (bz0 - de[e0].dr + 64) & 63;
          for (int a3 = 0; a3 < nadj[e2]; a3++) {
            int e3 = G.mitm.adj[e2][a3];
            if ((e3 >> 1) == (e0 >> 1) || (e3 >> 1) == (e1 >> 1)) continue;
            int y_p1_e3 = DIV5[de[e3].p1];
            if (!same_012 && y_p1_e3 != y_p1_e1 && y_p1_e3 != y_p2_e0) { g_wops_p += 16ULL; continue; }
            int need4 = (64 - ((de[e0].dr + de[e3].dr) & 63)) & 63;
            int cnt4 = G.mitm.adj_dr_cnt[e3][need4];
            g_wops_p += 32ULL;
            for (int a4 = 0; a4 < cnt4; a4++) {
              int e4 = G.mitm.adj_dr[e3][need4][a4];
              if ((e4 >> 1) == (e0 >> 1) || (e4 >> 1) == (e1 >> 1) || (e4 >> 1) == (e2 >> 1)) continue;
              if (!pair_ok[de[e4].p2][de[e0].p1]) continue;
              int u[5] = {e0 >> 1, e1 >> 1, e2 >> 1, e3 >> 1, e4 >> 1};
              for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) if (u[j] < u[i]) { int t = u[i]; u[i] = u[j]; u[j] = t; }
              uint64_t chash = (uint64_t)u[0] | ((uint64_t)u[1]<<8) | ((uint64_t)u[2]<<16) | ((uint64_t)u[3]<<24) | ((uint64_t)u[4]<<32);
              uint32_t sh = (uint32_t)((chash ^ (chash >> 17) ^ (chash >> 31)) & 1023u);
              int dup = 0;
              while (G.mitm.seen_cyc[sh]) { if (G.mitm.seen_cyc[sh] == chash) { dup = 1; break; } sh = (sh + 1u) & 1023u; }
              if (dup) continue;
              g_wops_p += 260ULL;
              int es[5] = {e0, e1, e2, e3, e4};
              int bz3 = (bz0 + de[e3].dr) & 63;
              int bzs[5] = {bz0, bz1, bz0, bz3, bz4};
              uint8_t b3_y[10], b3_z[10], b3_m[10]; int nr_b3 = 0;
              for (int t = 0; t < 5; t++) {
                  int pA = de[es[t]].p2, pB = de[es[MOD5[t+1]]].p1, z = bzs[t];
                  int yA = DIV5[pA], xA = MOD5[pA], yB = DIV5[pB], xB = MOD5[pB];
                  int fA = -1, fB = -1;
                  for (int i = 0; i < nr_b3; i++) { if (b3_y[i]==yA && b3_z[i]==z) fA=i; if (b3_y[i]==yB && b3_z[i]==z) fB=i; }
                  if (fA >= 0) b3_m[fA] ^= (uint8_t)(1u << xA); else { b3_y[nr_b3]=(uint8_t)yA; b3_z[nr_b3]=(uint8_t)z; b3_m[nr_b3]=(uint8_t)(1u<<xA); nr_b3++; }
                  if (fB >= 0) b3_m[fB] ^= (uint8_t)(1u << xB); else { b3_y[nr_b3]=(uint8_t)yB; b3_z[nr_b3]=(uint8_t)z; b3_m[nr_b3]=(uint8_t)(1u<<xB); nr_b3++; }
              }
              int w3 = 0, pop_b3 = 0, nr_nz = 0;
              for (int i = 0; i < nr_b3; i++) if (b3_m[i]) {
                  b3_y[nr_nz]=b3_y[i]; b3_z[nr_nz]=b3_z[i]; b3_m[nr_nz]=b3_m[i];
                  w3 += CHI_WT[b3_m[i]]; pop_b3 += pop32(b3_m[i]); nr_nz++;
              }
              if (pop_b3 != 10 || w3 > 19) continue;
              G.mitm.seen_cyc[sh] = chash;
              nr_b3 = nr_nz;
              uint64_t suf_or[11][5], inv_suf[11][5], inv_ch[11]; uint8_t opt_cnt[10];
              for (int i = 0; i < nr_b3; i++) {
                  int mm = b3_m[i], y = b3_y[i], z = b3_z[i];
                  opt_cnt[i] = chi_out_cnt[mm];
                  for (int k = 0; k < opt_cnt[i]; k++) {
                      int o = chi_outs[mm][k]; uint64_t b4[5]; memset(b4, 0, sizeof(b4));
                      for (int x = 0; x < 5; x++) if ((o >> x) & 1) {
                          int xp = MOD5[x+1], xm = MOD5[x+4];
                          b4[xp] ^= 1ULL << ((z + diag_rho[xp]) & 63);
                          b4[xm] ^= 1ULL << ((z + 1 + diag_rho[xm]) & 63);
                          if (x == y) b4[x] ^= 1ULL << ((z + diag_rho[x]) & 63);
                      }
                      for (int x = 0; x < 5; x++) G.mitm.opt_b4[i][k][x] = b4[x];
                  }
              }
              memset(suf_or[nr_b3], 0, 40);
              for (int i = nr_b3 - 1; i >= 0; i--) {
                  uint64_t uo[5]; memset(uo, 0, sizeof(uo));
                  for (int k = 0; k < opt_cnt[i]; k++) for (int x = 0; x < 5; x++) uo[x] |= G.mitm.opt_b4[i][k][x];
                  for (int x = 0; x < 5; x++) suf_or[i][x] = suf_or[i+1][x] | uo[x];
              }
              for (int i = 0; i <= nr_b3; i++) {
                  for (int x = 0; x < 5; x++) inv_suf[i][x] = ~suf_or[i][x];
                  inv_ch[i] = ~(suf_or[i][0]|suf_or[i][1]|suf_or[i][2]|suf_or[i][3]|suf_or[i][4]);
              }
              /* Pass 1: w4 == 0 existence check */
              int has_w4_zero = 0;
              uint64_t st_cur[11][5]; int st_k[11]; int sp = 0;
              memset(st_cur[0], 0, 40); st_k[0] = 0;
              while (sp >= 0) {
                  g_wops_p += 44ULL;
                  if (sp == nr_b3) {
                      if ((st_cur[sp][0]|st_cur[sp][1]|st_cur[sp][2]|st_cur[sp][3]|st_cur[sp][4]) == 0ULL) { has_w4_zero = 1; break; }
                      sp--; continue;
                  }
                  if (st_k[sp] >= opt_cnt[sp]) { sp--; continue; }
                  int k = st_k[sp]++;
                  uint64_t s0 = st_cur[sp][0] ^ G.mitm.opt_b4[sp][k][0];
                  uint64_t s1 = st_cur[sp][1] ^ G.mitm.opt_b4[sp][k][1];
                  uint64_t s2 = st_cur[sp][2] ^ G.mitm.opt_b4[sp][k][2];
                  uint64_t s3 = st_cur[sp][3] ^ G.mitm.opt_b4[sp][k][3];
                  uint64_t s4 = st_cur[sp][4] ^ G.mitm.opt_b4[sp][k][4];
                  if ((s0 & inv_suf[sp+1][0]) | (s1 & inv_suf[sp+1][1]) | (s2 & inv_suf[sp+1][2]) | (s3 & inv_suf[sp+1][3]) | (s4 & inv_suf[sp+1][4])) continue;
                  sp++; st_cur[sp][0]=s0; st_cur[sp][1]=s1; st_cur[sp][2]=s2; st_cur[sp][3]=s3; st_cur[sp][4]=s4; st_k[sp] = 0;
              }
              if (!has_w4_zero) continue;
              /* Pass 2: exact w4 <= 4 hull score */
              uint64_t p_scaled = 0;
              memset(st_cur[0], 0, 40); st_k[0] = 0; sp = 0;
              while (sp >= 0) {
                  g_wops_p += 58ULL;
                  if (sp == nr_b3) {
                      uint64_t any03 = st_cur[sp][0]|st_cur[sp][1]|st_cur[sp][2]|st_cur[sp][3];
                      if (!(any03 & ~st_cur[sp][4])) {
                          uint64_t act = st_cur[sp][4]; int w4 = 0, ok = 1;
                          while (act) {
                              int z = ctz64(act); act &= act - 1ULL;
                              int m = (int)(((st_cur[sp][0]>>z)&1ULL)|(((st_cur[sp][1]>>z)&1ULL)<<1)|(((st_cur[sp][2]>>z)&1ULL)<<2)|(((st_cur[sp][3]>>z)&1ULL)<<3)|16ULL);
                              int w = VL002_WT[m]; if (w < 0) { ok = 0; break; } w4 += w; if (w4 > 4) { ok = 0; break; }
                          }
                          if (ok) p_scaled += (16ULL >> w4);
                      }
                      sp--; continue;
                  }
                  if (st_k[sp] >= opt_cnt[sp]) { sp--; continue; }
                  int k = st_k[sp]++;
                  uint64_t s0 = st_cur[sp][0] ^ G.mitm.opt_b4[sp][k][0];
                  uint64_t s1 = st_cur[sp][1] ^ G.mitm.opt_b4[sp][k][1];
                  uint64_t s2 = st_cur[sp][2] ^ G.mitm.opt_b4[sp][k][2];
                  uint64_t s3 = st_cur[sp][3] ^ G.mitm.opt_b4[sp][k][3];
                  uint64_t s4 = st_cur[sp][4] ^ G.mitm.opt_b4[sp][k][4];
                  uint64_t ic = inv_ch[sp+1];
                  if (((s0|s1|s2|s3) & ~s4) & ic) continue;
                  uint64_t fz = s4 & ic; int fw4 = 0, ok = 1;
                  while (fz) {
                      int z = ctz64(fz); fz &= fz - 1ULL;
                      int m = (int)(((s0>>z)&1ULL)|(((s1>>z)&1ULL)<<1)|(((s2>>z)&1ULL)<<2)|(((s3>>z)&1ULL)<<3)|16ULL);
                      int w = VL002_WT[m]; if (w < 0) { ok = 0; break; } fw4 += w; if (fw4 > 4) { ok = 0; break; }
                  }
                  if (ok) { sp++; st_cur[sp][0]=s0; st_cur[sp][1]=s1; st_cur[sp][2]=s2; st_cur[sp][3]=s3; st_cur[sp][4]=s4; st_k[sp] = 0; }
              }
              if (p_scaled == 0) continue;
              uint64_t hsc = p_scaled << (20 - w3);
              int rmin = 0; for (int i = 1; i < 5; i++) if (es[i] < es[rmin]) rmin = i;
              CoreCand cc; for (int i = 0; i < 5; i++) cc.es[i] = es[MOD5[rmin + i]];
              cc.w3 = w3; cc.hull_sc = hsc;
              if (n_bc == 16 && cc.hull_sc <= best_cands[15].hull_sc) continue;
              int pos = (n_bc < 16) ? n_bc++ : 15;
              best_cands[pos] = cc;
              while (pos > 0 && best_cands[pos].hull_sc > best_cands[pos-1].hull_sc) {
                  CoreCand tmp = best_cands[pos]; best_cands[pos] = best_cands[pos-1]; best_cands[pos-1] = tmp; pos--;
              }
            }
          }
        }
      }
    }

    /* 5. Hoisted Weight-Pruned 9^5 Backward MitM with sorted-PRE early break */
    static const uint8_t base_z[6] = {0, 10, 21, 32, 42, 53};
    int found_core = 0, win_pts[10][3], win_ks[10], win_w1 = 999; memset(win_ks, 0, sizeof(win_ks));
    memset(win_pts, 0, sizeof(win_pts));

    for (int ci = 0; ci < n_bc && !found_core; ci++) {
        int *es = best_cands[ci].es, az[5]; memset(az, 0, sizeof(az));
        for (int t = 1; t < 5; t++) az[t] = (az[t-1] + de[es[t-1]].r2 - de[es[t]].r1 + 64) & 63;
        int pts[10][3];
        for (int t = 0; t < 5; t++) {
            pts[t<<1][0]=de[es[t]].x;     pts[t<<1][1]=de[es[t]].y1;     pts[t<<1][2]=az[t];
            pts[(t<<1)+1][0]=de[es[t]].x; pts[(t<<1)+1][1]=de[es[t]].y2; pts[(t<<1)+1][2]=az[t];
        }
        uint8_t w_opt[10][9]; uint32_t kopt[10][9];
        for (int i = 0; i < 10; i++) for (int k = 0; k < 9; k++) {
            int din = PRE[1 << pts[i][0]][k]; w_opt[i][k] = CHI_WT[din];
            memset(G.mitm.c2_opt[i][k], 0, 40); memset(G.mitm.d2_opt[i][k], 0, 40);
            for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
                int bp = bx + mul5(pts[i][1]), ax = PI_INV_X[bp], ay = PI_INV_Y[bp];
                int az_i = (pts[i][2] - RHO[ax + mul5(ay)] + 64) & 63, col = (ax << 6) + az_i;
                for (int t = 0; t < 5; t++) { G.mitm.c2_opt[i][k][t] ^= TINV_COL[col][t]; G.mitm.d2_opt[i][k][t] ^= D2_COL[col][t]; }
            }
            uint32_t key = 0;
            for (int s = 0; s < 6; s++) {
                int z = base_z[s];
                uint32_t mv = (uint32_t)(((G.mitm.c2_opt[i][k][0]>>z)&1ULL)|(((G.mitm.c2_opt[i][k][1]>>z)&1ULL)<<1)|(((G.mitm.c2_opt[i][k][2]>>z)&1ULL)<<2)|(((G.mitm.c2_opt[i][k][3]>>z)&1ULL)<<3)|(((G.mitm.c2_opt[i][k][4]>>z)&1ULL)<<4));
                key |= mv << mul5(s);
            }
            kopt[i][k] = key;
        }
        memset(G.mitm.head, -1, sizeof(G.mitm.head)); int ne = 0;
        for (int a0=0;a0<9;a0++) { int w0=w_opt[0][a0]; if (w0>5) break; uint32_t k0=kopt[0][a0];
        for (int a1=0;a1<9;a1++) { int w01=w0+w_opt[1][a1]; if (w01>7) break; uint32_t k01=k0^kopt[1][a1];
        for (int a2=0;a2<9;a2++) { int w012=w01+w_opt[2][a2]; if (w012>9) break; uint32_t k012=k01^kopt[2][a2];
        for (int a3=0;a3<9;a3++) { int w0123=w012+w_opt[3][a3]; if (w0123>11) break; uint32_t k0123=k012^kopt[3][a3];
        for (int a4=0;a4<9;a4++) { int w=w0123+w_opt[4][a4]; if (w>13 || ne>=2048) break;
            uint32_t key = k0123 ^ kopt[4][a4];
            uint32_t bkt = (key^(key>>14)^(key>>22)) & ((1u<<12)-1u);
            G.mitm.ents[ne] = (MitmE){key, (uint8_t)w, {(uint8_t)a0,(uint8_t)a1,(uint8_t)a2,(uint8_t)a3,(uint8_t)a4}, 0, G.mitm.head[bkt]};
            G.mitm.head[bkt] = ne++;
        }}}}}
        for (int b0=0;b0<9;b0++) { int w0=w_opt[5][b0]; if (w0>5) break; uint32_t k0=kopt[5][b0];
        for (int b1=0;b1<9;b1++) { int w01=w0+w_opt[6][b1]; if (w01>7) break; uint32_t k01=k0^kopt[6][b1];
        for (int b2=0;b2<9;b2++) { int w012=w01+w_opt[7][b2]; if (w012>9) break; uint32_t k012=k01^kopt[7][b2];
        for (int b3=0;b3<9;b3++) { int w0123=w012+w_opt[8][b3]; if (w0123>11) break; uint32_t k0123=k012^kopt[8][b3];
        for (int b4=0;b4<9;b4++) { int w=w0123+w_opt[9][b4]; if (w>13) break;
            uint32_t key = k0123 ^ kopt[9][b4];
            uint32_t bkt = (key^(key>>14)^(key>>22)) & ((1u<<12)-1u);
            for (int cur = G.mitm.head[bkt]; cur != -1; cur = G.mitm.ents[cur].next) {
                if (G.mitm.ents[cur].key != key || G.mitm.ents[cur].w + w > 24) continue;
                uint64_t d[5];
                for (int t = 0; t < 5; t++)
                    d[t] = G.mitm.d2_opt[0][G.mitm.ents[cur].a[0]][t]^G.mitm.d2_opt[1][G.mitm.ents[cur].a[1]][t]^
                           G.mitm.d2_opt[2][G.mitm.ents[cur].a[2]][t]^G.mitm.d2_opt[3][G.mitm.ents[cur].a[3]][t]^
                           G.mitm.d2_opt[4][G.mitm.ents[cur].a[4]][t]^G.mitm.d2_opt[5][b0][t]^G.mitm.d2_opt[6][b1][t]^
                           G.mitm.d2_opt[7][b2][t]^G.mitm.d2_opt[8][b3][t]^G.mitm.d2_opt[9][b4][t];
                if (pop64(d[0]|d[1]|d[2]|d[3]|d[4]) > 13) continue;
                int ks[10] = {G.mitm.ents[cur].a[0],G.mitm.ents[cur].a[1],G.mitm.ents[cur].a[2],G.mitm.ents[cur].a[3],G.mitm.ents[cur].a[4],b0,b1,b2,b3,b4};
                uint64_t X[25]; memset(X, 0, sizeof(X));
                for (int i = 0; i < 10; i++) {
                    int din = PRE[1 << pts[i][0]][ks[i]];
                    for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
                        int bp = bx + mul5(pts[i][1]), ax = PI_INV_X[bp], ay = PI_INV_Y[bp];
                        int az_i = (pts[i][2] - RHO[ax + mul5(ay)] + 64) & 63; X[ax + mul5(ay)] ^= 1ULL << az_i;
                    }
                }
                int mw1 = 0;
                for (int y = 0; y < 5; y++) {
                    int by = mul5(y);
                    for (int z = 0; z < 64; z++) {
                        int m = 0; for (int x = 0; x < 5; x++) if (((X[x + by] ^ d[x]) >> z) & 1ULL) m |= 1 << x;
                        if (m) mw1 += MIN_W1_ROW[m];
                    }
                }
                if (mw1 < win_w1) {
                    win_w1 = mw1; memcpy(win_ks, ks, sizeof(ks)); memcpy(win_pts, pts, sizeof(pts));
                    memset(CORE_A3, 0, 200); memset(CORE_B2, 0, 200);
                    for (int i = 0; i < 10; i++) {
                        CORE_A3[pts[i][0] + mul5(pts[i][1])] |= 1ULL << pts[i][2];
                        int din = PRE[1 << pts[i][0]][ks[i]];
                        for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) CORE_B2[bx + mul5(pts[i][1])] |= 1ULL << pts[i][2];
                    }
                    apply_L(CORE_A3, CORE_B3);
                    for (int l = 0; l < 25; l++) { uint64_t v = CORE_B3[l]; CORE_B3_4W[l] = (u256){{v, v, v, v}}; }
                    for (int x = 0; x < 5; x++) for (int y = 0; y < 5; y++) CORE_A2[x + mul5(y)] = X[x + mul5(y)] ^ d[x];
                }
            }
        }}}}}
        g_wops_p += 1100000ULL;
        if (win_w1 <= 128) found_core = 1;
    }

    /* 6. Extract 24 R2_EQS, sparse R2_EQ_L, ACT_S, O(1) LINV_POOL via D2_COL */
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int m = 0; for (int x = 0; x < 5; x++) if ((CORE_A2[x + by] >> z) & 1ULL) m |= 1 << x;
            ACT_S[y][z] = (uint8_t)m;
        }
    }
    int neq = 0;
    for (int i = 0; i < 10; i++) {
        int x3 = win_pts[i][0], y3 = win_pts[i][1], z3 = win_pts[i][2];
        int din = PRE[1 << x3][win_ks[i]]; uint8_t m5[4], r5[4];
        int n = chi_trans_eqs(din, 1 << x3, m5, r5);
        for (int e = 0; e < n; e++) {
            R2_EQS[neq] = (R2Eq){(uint8_t)y3, (uint8_t)z3, m5[e], r5[e]};
            memset(R2_EQ_A2[neq], 0, 200);
            for (int bx = 0; bx < 5; bx++) if ((m5[e] >> bx) & 1) {
                int bp = bx + mul5(y3), ax = PI_INV_X[bp], ay = PI_INV_Y[bp], az_i = (z3 - RHO[ax + mul5(ay)] + 64) & 63;
                R2_EQ_A2[neq][ax + mul5(ay)] ^= 1ULL << az_i;
                int xm = MOD5[ax+4], xp = MOD5[ax+1], zm = (az_i + 63) & 63;
                for (int yy = 0; yy < 5; yy++) { int byy = mul5(yy); R2_EQ_A2[neq][xm + byy] ^= 1ULL << az_i; R2_EQ_A2[neq][xp + byy] ^= 1ULL << zm; }
            }
            int nl = 0;
            for (int l = 0; l < 25; l++) if (R2_EQ_A2[neq][l]) R2_EQ_L[neq][nl++] = (uint8_t)l;
            R2_EQ_NL[neq] = (uint8_t)nl;
            neq++;
        }
    }
    N_ACT_ROWS = 0; int linv_off = 0;
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) {
        int m = ACT_S[y][z]; if (!m) continue;
        int nc = 0;
        for (int k = 0; k < PRE_CNT[m]; k++) { int d = PRE[m][k]; if (CHI_WT[d] == MIN_W1_ROW[m]) ACT_CANDS[N_ACT_ROWS][nc++] = (uint8_t)d; }
        if (linv_off + nc > 128) break;
        ACT_Y[N_ACT_ROWS]=(uint8_t)y; ACT_Z[N_ACT_ROWS]=(uint8_t)z; ACT_NC[N_ACT_ROWS]=(uint8_t)nc; ACT_OFF[N_ACT_ROWS]=(uint8_t)linv_off;
        for (int k = 0; k < nc; k++) {
            uint64_t *dst = LINV_POOL[linv_off + k];
            memset(dst, 0, 200);
            int d = ACT_CANDS[N_ACT_ROWS][k];
            uint64_t d_out[5]; memset(d_out, 0, sizeof(d_out));
            for (int bx = 0; bx < 5; bx++) if ((d >> bx) & 1) {
                int ax = PI_INV_AX[bx][y], ay = bx, az_i = (z + PI_INV_OFF[bx][y]) & 63, col = (ax << 6) + az_i;
                dst[ax + mul5(ay)] ^= 1ULL << az_i;
                for (int t = 0; t < 5; t++) d_out[t] ^= D2_COL[col][t];
            }
            for (int yy = 0; yy < 5; yy++) { int byy = mul5(yy); for (int t = 0; t < 5; t++) dst[t + byy] ^= d_out[t]; }
            int nre = CHI_EQ_CNT[d][m], cnt = 0;
            for (int e = 0; e < nre; e++) {
                int m5 = CHI_EQ_M[d][m][e];
                if (pop32(m5) == 1 && cnt < 4) {
                    int x = (int)CTZ8[m5], ax = PI_INV_AX[x][y], ay = x, az_i = (z + PI_INV_OFF[x][y]) & 63;
                    ACT_R1_COL[N_ACT_ROWS][k][cnt] = (uint16_t)((ax << 6) + az_i); ACT_R1_AY[N_ACT_ROWS][k][cnt] = (uint8_t)ay; cnt++;
                }
            }
            ACT_R1_CNT[N_ACT_ROWS][k] = (uint8_t)cnt;
        }
        linv_off += nc; N_ACT_ROWS++;
    }
    g_wops_p += 200000ULL;

    /* 7. Incremental Sparse Online B1-Hypergraph Beam Search (beam=16 -> m=9 codim 51!) */
    uint8_t eq_rows[24][16], eq_rm[24][16], eq_nr[24]; memset(eq_nr, 0, sizeof(eq_nr));
    int npr = 0;
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) {
        if (ACT_S[y][z]) continue;
        int any = 0, by = mul5(y);
        for (int e = 0; e < 24; e++) {
            int mm = 0; for (int x = 0; x < 5; x++) if ((R2_EQ_A2[e][x + by] >> z) & 1ULL) mm |= 1 << x;
            if (mm) { eq_rows[e][eq_nr[e]] = (uint8_t)npr; eq_rm[e][eq_nr[e]] = (uint8_t)mm; eq_nr[e]++; any = 1; }
        }
        if (any) npr++;
    }
    typedef struct { uint32_t mask; uint8_t codim, pad0, pad1, pad2; } BState;
    BState cur_b[16], nxt_b[400]; int ncur = 1; cur_b[0] = (BState){0, 0, 0, 0, 0};
    uint32_t bh1[160]; uint64_t bh2[160][3]; uint8_t bc_r[160]; uint8_t touched[160];
    for (int r = 0; r < npr; r++) { bh1[r]=~0u; bh2[r][0]=~0ULL; bh2[r][1]=~0ULL; bh2[r][2]=(1ULL<<27)-1ULL; bc_r[r]=0; }
    uint32_t best_m9 = 0;
    BState top_m10[16], top_m11[16], top_m12[16]; int nt10 = 0, nt11 = 0, nt12 = 0;
    for (int m = 1; m <= 12; m++) {
        int nnxt = 0;
        for (int bi = 0; bi < ncur; bi++) {
            uint32_t bm = cur_b[bi].mask, tbm = bm;
            int nt = 0;
            while (tbm) {
                int e = ctz32(tbm); tbm &= tbm - 1u;
                for (int k = 0; k < eq_nr[e]; k++) {
                    int r = eq_rows[e][k], rm = eq_rm[e][k];
                    if (bc_r[r] == 0) touched[nt++] = (uint8_t)r;
                    uint32_t nh1 = bh1[r] & SINGLE_H1[rm]; bh1[r] = nh1;
                    uint64_t h20 = bh2[r][0] & SINGLE_H2[rm][0], h21 = bh2[r][1] & SINGLE_H2[rm][1], h22 = bh2[r][2] & SINGLE_H2[rm][2];
                    bh2[r][0] = h20; bh2[r][1] = h21; bh2[r][2] = h22;
                    bc_r[r] = nh1 ? 1 : ((h20|h21|h22) ? 2 : 3);
                }
            }
            uint32_t rem_e = (~bm) & 0xFFFFFFu;
            while (rem_e) {
                int e = ctz32(rem_e); rem_e &= rem_e - 1u;
                int tot = cur_b[bi].codim;
                for (int k = 0; k < eq_nr[e]; k++) {
                    int r = eq_rows[e][k], rm = eq_rm[e][k];
                    uint32_t nh1 = bh1[r] & SINGLE_H1[rm];
                    int nc_r = nh1 ? 1 : (((bh2[r][0]&SINGLE_H2[rm][0])|(bh2[r][1]&SINGLE_H2[rm][1])|(bh2[r][2]&SINGLE_H2[rm][2])) ? 2 : 3);
                    tot += nc_r - bc_r[r];
                }
                nxt_b[nnxt++] = (BState){bm | (1u << e), (uint8_t)tot, 0, 0, 0};
            }
            for (int ti = 0; ti < nt; ti++) {
                int r = touched[ti];
                bh1[r]=~0u; bh2[r][0]=~0ULL; bh2[r][1]=~0ULL; bh2[r][2]=(1ULL<<27)-1ULL; bc_r[r]=0;
            }
        }
        int16_t bhead[128], bnext[400];
        for (int c = 0; c < 128; c++) bhead[c] = -1;
        int cmin = 127, cmax = 0;
        for (int i = nnxt - 1; i >= 0; i--) {
            int c = nxt_b[i].codim; if (c > 127) c = 127;
            if (c < cmin) cmin = c;
            if (c > cmax) cmax = c;
            bnext[i] = bhead[c]; bhead[c] = (int16_t)i;
        }
        int bc = 0;
        for (int c = cmin; c <= cmax && bc < 16; c++) {
            for (int i = bhead[c]; i != -1 && bc < 16; i = bnext[i]) {
                int dup = 0; for (int j = 0; j < bc; j++) if (cur_b[j].mask == nxt_b[i].mask) { dup = 1; break; }
                if (!dup) cur_b[bc++] = nxt_b[i];
            }
        }
        ncur = bc;
        if (m == 9) best_m9 = cur_b[0].mask;
        if (m == 10) { nt10 = bc; for (int j = 0; j < nt10; j++) top_m10[j] = cur_b[j]; }
        if (m == 11) { nt11 = bc; for (int j = 0; j < nt11; j++) top_m11[j] = cur_b[j]; }
        if (m == 12) { nt12 = bc; for (int j = 0; j < nt12; j++) top_m12[j] = cur_b[j]; }
    }
    E_FROZEN_MASK = best_m9;
    int fi = 0, ri = 0;
    for (int e = 0; e < 24; e++) { if ((E_FROZEN_MASK >> e) & 1u) E_FROZEN_LIST[fi++] = e; else E_REM_LIST[ri++] = e; }
    N_EXT_CANDS = 0;
    int c10 = 0, c11 = 0, c12 = 0;
    for (int j = 0; j < nt10 && c10 < 2 && N_EXT_CANDS < 12; j++) if ((top_m10[j].mask & E_FROZEN_MASK) == E_FROZEN_MASK) {
        uint32_t d = top_m10[j].mask ^ E_FROZEN_MASK; int k = 0;
        for (int e = 0; e < 24; e++) if ((d >> e) & 1u) EXT_CAND_E[N_EXT_CANDS][k++] = e;
        EXT_CAND_K[N_EXT_CANDS++] = k; c10++;
    }
    for (int j = 0; j < nt11 && c11 < 2 && N_EXT_CANDS < 12; j++) if ((top_m11[j].mask & E_FROZEN_MASK) == E_FROZEN_MASK) {
        uint32_t d = top_m11[j].mask ^ E_FROZEN_MASK; int k = 0;
        for (int e = 0; e < 24; e++) if ((d >> e) & 1u) EXT_CAND_E[N_EXT_CANDS][k++] = e;
        EXT_CAND_K[N_EXT_CANDS++] = k; c11++;
    }
    for (int j = 0; j < nt12 && c12 < 2 && N_EXT_CANDS < 12; j++) if ((top_m12[j].mask & E_FROZEN_MASK) == E_FROZEN_MASK) {
        uint32_t d = top_m12[j].mask ^ E_FROZEN_MASK; int k = 0;
        for (int e = 0; e < 24; e++) if ((d >> e) & 1u) EXT_CAND_E[N_EXT_CANDS][k++] = e;
        EXT_CAND_K[N_EXT_CANDS++] = k; c12++;
    }
    N_FROZ_ROWS = 0;
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            if (ACT_S[y][z]) continue;
            uint32_t h1 = ~0u; uint64_t h2[3] = {~0ULL, ~0ULL, (1ULL<<27)-1ULL}; int any = 0;
            for (int i = 0; i < 9; i++) {
                int e = E_FROZEN_LIST[i], mm = 0;
                for (int x = 0; x < 5; x++) if ((R2_EQ_A2[e][x + by] >> z) & 1ULL) mm |= 1 << x;
                if (mm) { any = 1; h1 &= SINGLE_H1[mm]; h2[0] &= SINGLE_H2[mm][0]; h2[1] &= SINGLE_H2[mm][1]; h2[2] &= SINGLE_H2[mm][2]; }
            }
            if (any && N_FROZ_ROWS < 64) FROZ_ROWS[N_FROZ_ROWS++] = (PassiveCutRow){(uint8_t)y, (uint8_t)z, 0, 0, h1, {h2[0], h2[1], h2[2]}};
        }
    }
    for (int ci = 0; ci < N_EXT_CANDS; ci++) {
        int nr = 0;
        for (int y = 0; y < 5; y++) {
            int by = mul5(y);
            for (int z = 0; z < 64; z++) {
                if (ACT_S[y][z]) continue;
                uint32_t h1 = ~0u; uint64_t h2[3] = {~0ULL, ~0ULL, (1ULL<<27)-1ULL}; int any = 0;
                for (int j = 0; j < EXT_CAND_K[ci]; j++) {
                    int e = EXT_CAND_E[ci][j], mm = 0;
                    for (int x = 0; x < 5; x++) if ((R2_EQ_A2[e][x + by] >> z) & 1ULL) mm |= 1 << x;
                    if (mm) { any = 1; h1 &= SINGLE_H1[mm]; h2[0] &= SINGLE_H2[mm][0]; h2[1] &= SINGLE_H2[mm][1]; h2[2] &= SINGLE_H2[mm][2]; }
                }
                if (any && nr < 40) EXT_ROWS[ci][nr++] = (PassiveCutRow){(uint8_t)y, (uint8_t)z, 0, 0, h1, {h2[0], h2[1], h2[2]}};
            }
        }
        N_EXT_ROWS[ci] = nr;
    }
    g_wops_p += 2500000ULL;
}

/* ======================= Stage C: Bit-Sliced CDCL + Coset-Exact extract_v ======================= */
static const uint32_t B32M[5][4] = {
    {0xFFFFFFFFu,0x55555555u,0xAAAAAAAAu,0},{0xFFFFFFFFu,0x33333333u,0xCCCCCCCCu,0},
    {0xFFFFFFFFu,0x0F0F0F0Fu,0xF0F0F0F0u,0},{0xFFFFFFFFu,0x00FF00FFu,0xFF00FF00u,0},
    {0xFFFFFFFFu,0x0000FFFFu,0xFFFF0000u,0}
};
static const uint64_t B64M[5][4] = {
    {~0ULL,0x5555555555555555ULL,0xAAAAAAAAAAAAAAAAULL,0},{~0ULL,0x3333333333333333ULL,0xCCCCCCCCCCCCCCCCULL,0},
    {~0ULL,0x0F0F0F0F0F0F0F0FULL,0xF0F0F0F0F0F0F0F0ULL,0},{~0ULL,0x00FF00FF00FF00FFULL,0xFF00FF00FF00FF00ULL,0},
    {~0ULL,0x0000FFFF0000FFFFULL,0xFFFF0000FFFF0000ULL,0}
};
static const uint64_t B64[5][2] = {
    {0x5555555555555555ULL,0xAAAAAAAAAAAAAAAAULL},{0x3333333333333333ULL,0xCCCCCCCCCCCCCCCCULL},
    {0x0F0F0F0F0F0F0F0FULL,0xF0F0F0F0F0F0F0F0ULL},{0x00FF00FF00FF00FFULL,0xFF00FF00FF00FF00ULL},
    {0x0000FFFF0000FFFFULL,0xFFFF0000FFFF0000ULL}
};

static inline int lv(uint16_t lit) {
    if (lit == LIT_TRUE) return 1;
    if (lit == LIT_FALSE) return 0;
    int v = (int)(S.vflags[lit >> 1] & 3u) - 1;
    return v < 0 ? -1 : (v ^ (int)(lit & 1u));
}
static void hup(int i) {
    uint16_t v = S.heap[i], av = S.act[v];
    while (i > 0) {
        int p = (i - 1) >> 1;
        uint16_t pv = S.heap[p];
        if (av <= S.act[pv]) break;
        S.heap[i] = pv; S.heap_pos[pv] = (uint16_t)i;
        i = p; g_wops_c += 40ULL;
    }
    S.heap[i] = v; S.heap_pos[v] = (uint16_t)i;
}
static void hdown(int i) {
    uint16_t v = S.heap[i], av = S.act[v];
    int n = S.heap_sz;
    for (;;) {
        int l = (i << 1) + 1;
        if (l >= n) break;
        int r = l + 1;
        int b = (r < n && S.act[S.heap[r]] > S.act[S.heap[l]]) ? r : l;
        uint16_t bv = S.heap[b];
        if (av >= S.act[bv]) break;
        S.heap[i] = bv; S.heap_pos[bv] = (uint16_t)i;
        i = b; g_wops_c += 44ULL;
    }
    S.heap[i] = v; S.heap_pos[v] = (uint16_t)i;
}
static inline void hpush(uint16_t v) {
    if (S.heap_pos[v] != 0xFFFFu) return;
    int i = S.heap_sz++; S.heap[i] = v; S.heap_pos[v] = (uint16_t)i; hup(i);
}
static inline uint16_t hpop(void) {
    uint16_t t = S.heap[0]; S.heap_pos[t] = 0xFFFFu; S.heap_sz--;
    if (S.heap_sz > 0) { S.heap[0] = S.heap[S.heap_sz]; S.heap_pos[S.heap[0]] = 0; hdown(0); }
    return t;
}
static void bump(uint16_t v) {
    uint32_t na = (uint32_t)S.act[v] + S.act_inc;
    if (na > 60000u) {
        for (int i = 0; i < S.nvars; i++) S.act[i] >>= 3;
        S.act_inc >>= 3; if (S.act_inc < 16) S.act_inc = 16;
        na = (uint32_t)S.act[v] + S.act_inc; g_wops_c += 10000ULL;
    }
    S.act[v] = (uint16_t)na;
    if (S.heap_pos[v] != 0xFFFFu) hup(S.heap_pos[v]);
}
static inline int enq(uint16_t lit, uint8_t rk, uint16_t rid) {
    if (lit == LIT_TRUE) return 1;
    if (lit == LIT_FALSE) { S.confl_len = 0; return 0; }
    uint16_t v = lit >> 1;
    uint32_t vf = S.vflags[v] & 3u;
    int want = (int)(lit & 1u) ^ 1;
    if (vf) {
        if ((int)(vf - 1u) == want) return 1;
        S.confl[0] = lit; S.confl_len = 1; return 0;
    }
    S.vflags[v] = (uint8_t)((S.vflags[v] & ~7u) | (want + 1) | (want << 2));
    S.level[v] = (uint16_t)S.dlevel; S.reason_kind[v] = rk; S.reason_id[v] = rid;
    S.trail_pos[v] = (uint16_t)S.trail_sz; S.trail[S.trail_sz++] = lit;
    return 1;
}
static int bt_to(int tlv) {
    if (S.dlevel <= tlv) return 1;
    int lim = S.trail_lim[tlv];
    while (S.trail_sz > lim) {
        if (!cap_allows(25000ULL)) return 0;
        uint16_t v = S.trail[--S.trail_sz] >> 1;
        S.vflags[v] &= ~3u;
        if (S.heap_pos[v] == 0xFFFFu) hpush(v);
        g_wops_c += 44ULL;
    }
    S.qhead = S.trail_sz; S.dlevel = tlv;
    return 1;
}
static inline void wadd(uint16_t lit, int32_t cid, int sl) {
    int32_t p = S.w_head[lit]; S.w_head[lit] = cid;
    if (sl == 0) S.lmeta[cid].n0 = p; else S.lmeta[cid].n1 = p;
}
static inline void xwadd(uint16_t v, int16_t wid) {
    S.xw_next[wid] = S.xw_head[v]; S.xw_head[v] = wid;
}
static int32_t add_learnt(const uint16_t *ls, int len, int lbd) {
    if (S.nlcls >= MAX_LC - 2 || S.lpool_sz + len >= MAX_LP - 16) return -1;
    int32_t cid = S.nlcls++; int off = S.lpool_sz;
    memcpy(S.lpool + off, ls, (size_t)len << 1); S.lpool_sz += len;
    S.lmeta[cid] = (LMeta){(uint32_t)off, (uint16_t)len, (uint16_t)lbd, -1, -1};
    wadd(ls[0], cid, 0); wadd(ls[1], cid, 1);
    return cid;
}
static int brow_unsat(const BRow *br, int bm, int bv) {
    g_wops_c += 134ULL;
    uint64_t km5 = ~0ULL;
    for (int i = 0; i < 5; i++) if ((bm >> i) & 1) km5 &= B64[i][(bv >> i) & 1];
    uint16_t mode = br->lits[7];
    if (mode == 1) return ((uint32_t)br->a0 & (uint32_t)km5) == 0u;
    if ((bm >> 5) & 1) km5 &= ((bv >> 5) & 1) ? 0xFFFFFFFF00000000ULL : 0x00000000FFFFFFFFULL;
    if (mode == 2) return (br->a0 & km5) == 0ULL;
    uint64_t m0 = br->a0 & km5, m1 = br->a1 & km5;
    if ((bm >> 6) & 1) { if ((bv >> 6) & 1) m0 = 0; else m1 = 0; }
    return (m0 | m1) == 0ULL;
}
static int prop_brow(uint16_t rid) {
    const BRow *br = &S.brows[rid]; uint16_t mode = br->lits[7]; if (!mode) return 1;
    uint32_t v0=S.vflags[br->lits[0]>>1]&3u, v1=S.vflags[br->lits[1]>>1]&3u, v2=S.vflags[br->lits[2]>>1]&3u, v3=S.vflags[br->lits[3]>>1]&3u, v4=S.vflags[br->lits[4]>>1]&3u;
    if (mode == 1) {
        uint32_t m = (uint32_t)br->a0 & B32M[0][v0] & B32M[1][v1] & B32M[2][v2] & B32M[3][v3] & B32M[4][v4];
        if (!m) {
            int vals[5]={(int)v0-1,(int)v1-1,(int)v2-1,(int)v3-1,(int)v4-1}, bm=0, bv=0;
            for (int i=0;i<5;i++) if (vals[i]>=0) { bm|=1<<i; if (vals[i]) bv|=1<<i; }
            for (int i=0;i<5;i++) if ((bm>>i)&1) if (brow_unsat(br, bm^(1<<i), bv&~(1<<i))) { bm^=1<<i; bv&=~(1<<i); }
            int cl=0; for (int i=0;i<5;i++) if ((bm>>i)&1) S.confl[cl++] = br->lits[i]^(uint16_t)vals[i]; S.confl_len=cl; return 0;
        }
        if (v0 && v1 && v2 && v3 && v4) return 1;
        if (!v0) { if (!(m&0xAAAAAAAAu)) enq(br->lits[0]^1u, 3, rid); else if (!(m&0x55555555u)) enq(br->lits[0], 3, rid); }
        if (!v1) { if (!(m&0xCCCCCCCCu)) enq(br->lits[1]^1u, 3, rid); else if (!(m&0x33333333u)) enq(br->lits[1], 3, rid); }
        if (!v2) { if (!(m&0xF0F0F0F0u)) enq(br->lits[2]^1u, 3, rid); else if (!(m&0x0F0F0F0Fu)) enq(br->lits[2], 3, rid); }
        if (!v3) { if (!(m&0xFF00FF00u)) enq(br->lits[3]^1u, 3, rid); else if (!(m&0x00FF00FFu)) enq(br->lits[3], 3, rid); }
        if (!v4) { if (!(m&0xFFFF0000u)) enq(br->lits[4]^1u, 3, rid); else if (!(m&0x0000FFFFu)) enq(br->lits[4], 3, rid); }
        return 1;
    }
    uint16_t l5 = br->lits[5]; uint32_t f5 = S.vflags[l5 >> 1] & 3u;
    int v5 = f5 ? ((int)(f5 - 1u) ^ (int)(l5 & 1u)) : -1;
    if (mode == 2) {
        uint32_t km32 = B32M[0][v0] & B32M[1][v1] & B32M[2][v2] & B32M[3][v3] & B32M[4][v4];
        uint32_t lo32 = (uint32_t)br->a0 & km32, hi32 = (uint32_t)(br->a0 >> 32) & km32;
        if (v5 == 0) hi32 = 0u; else if (v5 == 1) lo32 = 0u;
        uint32_t m32 = lo32 | hi32;
        if (!m32) {
            int vals[6]={(int)v0-1,(int)v1-1,(int)v2-1,(int)v3-1,(int)v4-1,v5}, bm=0, bv=0;
            for (int i=0;i<6;i++) if (vals[i]>=0) { bm|=1<<i; if (vals[i]) bv|=1<<i; }
            for (int i=0;i<6;i++) if ((bm>>i)&1) if (brow_unsat(br, bm^(1<<i), bv&~(1<<i))) { bm^=1<<i; bv&=~(1<<i); }
            int cl=0; for (int i=0;i<6;i++) if ((bm>>i)&1) S.confl[cl++] = br->lits[i]^(uint16_t)vals[i]; S.confl_len=cl; return 0;
        }
        if (!(v0 && v1 && v2 && v3 && v4)) {
            if (!v0) { if (!(m32&0xAAAAAAAAu)) enq(br->lits[0]^1u, 3, rid); else if (!(m32&0x55555555u)) enq(br->lits[0], 3, rid); }
            if (!v1) { if (!(m32&0xCCCCCCCCu)) enq(br->lits[1]^1u, 3, rid); else if (!(m32&0x33333333u)) enq(br->lits[1], 3, rid); }
            if (!v2) { if (!(m32&0xF0F0F0F0u)) enq(br->lits[2]^1u, 3, rid); else if (!(m32&0x0F0F0F0Fu)) enq(br->lits[2], 3, rid); }
            if (!v3) { if (!(m32&0xFF00FF00u)) enq(br->lits[3]^1u, 3, rid); else if (!(m32&0x00FF00FFu)) enq(br->lits[3], 3, rid); }
            if (!v4) { if (!(m32&0xFFFF0000u)) enq(br->lits[4]^1u, 3, rid); else if (!(m32&0x0000FFFFu)) enq(br->lits[4], 3, rid); }
        }
        if (v5<0) { if (!hi32) enq(l5^1u, 3, rid); else if (!lo32) enq(l5, 3, rid); }
        return 1;
    }
    uint64_t km5 = B64M[0][v0] & B64M[1][v1] & B64M[2][v2] & B64M[3][v3] & B64M[4][v4];
    if (v5 >= 0) km5 &= v5 ? 0xFFFFFFFF00000000ULL : 0x00000000FFFFFFFFULL;
    uint64_t m0 = br->a0 & km5, m1 = br->a1 & km5;
    uint16_t l6 = br->lits[6]; uint32_t f6 = S.vflags[l6 >> 1] & 3u;
    int v6 = f6 ? ((int)(f6 - 1u) ^ (int)(l6 & 1u)) : -1;
    if (v6 >= 0) { if (v6) m0 = 0; else m1 = 0; }
    uint64_t any = m0 | m1;
    if (!any) {
        int vals[7]={(int)v0-1,(int)v1-1,(int)v2-1,(int)v3-1,(int)v4-1,v5,v6}, bm=0, bv=0;
        for (int i=0;i<7;i++) if (vals[i]>=0) { bm|=1<<i; if (vals[i]) bv|=1<<i; }
        for (int i=0;i<7;i++) if ((bm>>i)&1) if (brow_unsat(br, bm^(1<<i), bv&~(1<<i))) { bm^=1<<i; bv&=~(1<<i); }
        int cl=0; for (int i=0;i<7;i++) if ((bm>>i)&1) S.confl[cl++] = br->lits[i]^(uint16_t)vals[i]; S.confl_len=cl; return 0;
    }
    if (!(v0 && v1 && v2 && v3 && v4)) {
        uint32_t m32 = (uint32_t)(any | (any >> 32));
        if (!v0) { if (!(m32&0xAAAAAAAAu)) enq(br->lits[0]^1u, 3, rid); else if (!(m32&0x55555555u)) enq(br->lits[0], 3, rid); }
        if (!v1) { if (!(m32&0xCCCCCCCCu)) enq(br->lits[1]^1u, 3, rid); else if (!(m32&0x33333333u)) enq(br->lits[1], 3, rid); }
        if (!v2) { if (!(m32&0xF0F0F0F0u)) enq(br->lits[2]^1u, 3, rid); else if (!(m32&0x0F0F0F0Fu)) enq(br->lits[2], 3, rid); }
        if (!v3) { if (!(m32&0xFF00FF00u)) enq(br->lits[3]^1u, 3, rid); else if (!(m32&0x00FF00FFu)) enq(br->lits[3], 3, rid); }
        if (!v4) { if (!(m32&0xFFFF0000u)) enq(br->lits[4]^1u, 3, rid); else if (!(m32&0x0000FFFFu)) enq(br->lits[4], 3, rid); }
    }
    if (v5<0) { if (!(any>>32)) enq(l5^1u, 3, rid); else if (!(any&0xFFFFFFFFULL)) enq(l5, 3, rid); }
    if (v6<0) { if (!m1) enq(l6^1u, 3, rid); else if (!m0) enq(l6, 3, rid); }
    return 1;
}
static int propagate(void) {
    while (S.qhead < S.trail_sz) {
        if (!cap_allows(25000ULL)) return -1;
        g_wops_c += 118ULL;
        uint16_t lit = S.trail[S.qhead++], v = lit >> 1, fl = lit ^ 1u;
        /* 1. Learnt 2-watched clauses */
        if (S.nlcls > 0) {
        int32_t *pp = &S.w_head[fl], cid = *pp;
        while (cid != -1) {
            if (!cap_allows(25000ULL)) return -1;
            g_wops_c += 104ULL;
            LMeta *cm = &S.lmeta[cid]; uint16_t *ls = S.lpool + cm->off;
            int sl = (ls[1] == fl) ? 1 : 0; int32_t nxt = sl ? cm->n1 : cm->n0;
            uint16_t oth = ls[sl ^ 1];
            if (lv(oth) == 1) { pp = sl ? &cm->n1 : &cm->n0; cid = nxt; continue; }
            int fw = 0;
            for (int k = 2; k < cm->len; k++) if (lv(ls[k]) != 0) {
                uint16_t nl = ls[k]; ls[k] = fl; ls[sl] = nl; *pp = nxt; wadd(nl, cid, sl); fw = 1; break;
            }
            if (fw) { cid = nxt; continue; }
            int32_t cur_cid = cid;
            pp = sl ? &cm->n1 : &cm->n0; cid = nxt;
            if (!enq(oth, 4, (uint16_t)cur_cid)) {
                int cl = cm->len < 32 ? cm->len : 32;
                for (int k = 0; k < cl; k++) S.confl[k] = ls[k];
                S.confl_len = cl; return 0;
            }
        }
        }
        /* 2. 2-watched X3 and X5 gates (wid = (gid << 1) | slot; gid 0..319 = X3, 320..639 = X5) */
        int16_t *xp = &S.xw_head[v], wid = *xp;
        while (wid != -1) {
            int16_t nxt = S.xw_next[wid];
            int gid = wid >> 1, sl = wid & 1;
            if (gid < 320) {
                g_wops_c += 102ULL;
                X3 *g = &S.x3[gid];
                uint16_t v2 = g->v[2];
                uint32_t f2 = S.vflags[v2] & 3u;
                if (!f2) {
                    /* Move watch from g->v[sl] to unassigned v2! */
                    uint16_t old = g->v[sl]; g->v[sl] = v2; g->v[2] = old;
                    *xp = nxt; xwadd(v2, wid); wid = nxt; continue;
                }
                xp = &S.xw_next[wid]; wid = nxt;
                uint16_t vo = g->v[sl ^ 1];
                uint32_t fo = S.vflags[vo] & 3u;
                uint32_t fs = S.vflags[g->v[sl]] & 3u;
                if (!fo) {
                    int par = ((int)(fs - 1u) ^ (int)(f2 - 1u)) ^ 1;
                    enq((uint16_t)((vo << 1) | (uint16_t)par), 1, (uint16_t)gid);
                } else if (((fs ^ fo ^ f2 ^ 1u) & 1u)) {
                    S.confl[0] = (uint16_t)((g->v[0] << 1) | (uint16_t)((S.vflags[g->v[0]] & 3u) - 1u));
                    S.confl[1] = (uint16_t)((g->v[1] << 1) | (uint16_t)((S.vflags[g->v[1]] & 3u) - 1u));
                    S.confl[2] = (uint16_t)((g->v[2] << 1) | (uint16_t)(f2 - 1u));
                    S.confl_len = 3; return 0;
                }
            } else {
                g_wops_c += 134ULL;
                int xid = gid - 320;
                X5 *g = &S.x5[xid];
                int moved = 0;
                for (int k = 2; k < 5; k++) {
                    uint16_t vk = g->v[k];
                    if (!(S.vflags[vk] & 3u)) {
                        uint16_t old = g->v[sl]; g->v[sl] = vk; g->v[k] = old;
                        *xp = nxt; xwadd(vk, wid); wid = nxt; moved = 1; break;
                    }
                }
                if (moved) continue;
                xp = &S.xw_next[wid]; wid = nxt;
                uint16_t vo = g->v[sl ^ 1];
                uint32_t fo = S.vflags[vo] & 3u;
                uint32_t fs = S.vflags[g->v[sl]] & 3u;
                uint32_t f2 = S.vflags[g->v[2]] & 3u, f3 = S.vflags[g->v[3]] & 3u, f4 = S.vflags[g->v[4]] & 3u;
                if (!fo) {
                    int par = ((int)(fs - 1u) ^ (int)(f2 - 1u) ^ (int)(f3 - 1u) ^ (int)(f4 - 1u)) ^ 1;
                    enq((uint16_t)((vo << 1) | (uint16_t)par), 2, (uint16_t)xid);
                } else if (((fs ^ fo ^ f2 ^ f3 ^ f4 ^ 1u) & 1u)) {
                    for (int k = 0; k < 5; k++) S.confl[k] = (uint16_t)((g->v[k] << 1) | (uint16_t)((S.vflags[g->v[k]] & 3u) - 1u));
                    S.confl_len = 5; return 0;
                }
            }
        }
        /* 3. BRow occurrences */
        uint16_t s = S.g_off[v], e = S.g_off[v + 1];
        for (uint16_t oi = s; oi < e; oi++) {
            if (!cap_allows(25000ULL)) return -1;
            g_wops_c += 320ULL;
            if (!prop_brow(S.g_occ[oi])) return 0;
        }
    }
    return 1;
}
static int get_reason(uint16_t pl, uint16_t out[12]) {
    uint16_t v = pl >> 1, rid = S.reason_id[v]; uint8_t rk = S.reason_kind[v]; int n = 0;
    if (rk == 1) {
        const X3 *g = &S.x3[rid];
        for (int i = 0; i < 3; i++) if (g->v[i] != v) out[n++] = (uint16_t)((g->v[i] << 1) | (uint16_t)((S.vflags[g->v[i]] & 3u) - 1u));
    } else if (rk == 2) {
        const X5 *g = &S.x5[rid];
        for (int i = 0; i < 5; i++) if (g->v[i] != v) out[n++] = (uint16_t)((g->v[i] << 1) | (uint16_t)((S.vflags[g->v[i]] & 3u) - 1u));
    } else if (rk == 3) {
        const BRow *br = &S.brows[rid]; uint16_t mode = br->lits[7];
        int nl = (mode==1)?5:((mode==2)?6:7), ppos = S.trail_pos[v], vals[7], bm=0, bv=0, bi=-1;
        for (int i = 0; i < nl; i++) {
            uint16_t l = br->lits[i], lv_i = l >> 1;
            if (lv_i == v) { bi = i; vals[i] = lv(l) ^ 1; bm |= 1 << i; if (vals[i]) bv |= 1 << i; }
            else { int val = lv(l); if (val >= 0 && S.trail_pos[lv_i] < ppos) { vals[i] = val; bm |= 1 << i; if (val) bv |= 1 << i; } else vals[i] = -1; }
        }
        for (int i = 0; i < nl; i++) if (i != bi && ((bm >> i) & 1)) if (brow_unsat(br, bm ^ (1 << i), bv & ~(1 << i))) { bm ^= 1 << i; bv &= ~(1 << i); }
        for (int i = 0; i < nl; i++) if (i != bi && ((bm >> i) & 1)) out[n++] = br->lits[i] ^ (uint16_t)vals[i];
    }
    return n;
}
static int analyze(int *olen, int *obt, int *olbd) {
    int clv = S.dlevel, cnt = 0, ll = 1, ns = 0; uint16_t seen[MAX_V];
    for (int i = 0; i < S.confl_len; i++) {
        if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
        uint16_t l = S.confl[i], v = l >> 1;
        if (S.level[v] == 0 || (S.vflags[v] & 8)) continue;
        S.vflags[v] |= 8; seen[ns++] = v; g_wops_c += 160ULL; bump(v);
        if (S.level[v] == clv) cnt++; else S.learnt[ll++] = l;
    }
    int idx = S.trail_sz - 1; uint16_t pl = 0;
    while (cnt > 0) {
        if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
        while (idx >= 0 && !(S.vflags[S.trail[idx] >> 1] & 8)) { idx--; g_wops_c += 20ULL; if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; } }
        if (idx < 0) break;
        pl = S.trail[idx--]; uint16_t v = pl >> 1; S.vflags[v] &= ~8u; cnt--;
        if (cnt == 0) break;
        if (S.reason_kind[v] == 4) {
            LMeta *cm = &S.lmeta[S.reason_id[v]]; uint16_t *ls = S.lpool + cm->off;
            for (int k = 0; k < cm->len; k++) {
                if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
                uint16_t rl = ls[k], rv = rl >> 1;
                if (rv == v || S.level[rv] == 0 || (S.vflags[rv] & 8)) continue;
                S.vflags[rv] |= 8; seen[ns++] = rv; g_wops_c += 160ULL; bump(rv);
                if (S.level[rv] == clv) cnt++; else S.learnt[ll++] = rl;
            }
        } else {
            uint16_t rb[12]; int rn = get_reason(pl, rb);
            for (int k = 0; k < rn; k++) {
                if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
                uint16_t rl = rb[k], rv = rl >> 1;
                if (S.level[rv] == 0 || (S.vflags[rv] & 8)) continue;
                S.vflags[rv] |= 8; seen[ns++] = rv; g_wops_c += 160ULL; bump(rv);
                if (S.level[rv] == clv) cnt++; else S.learnt[ll++] = rl;
            }
        }
    }
    S.learnt[0] = pl ^ 1u;
    for (int i = 0; i < ns; i++) S.vflags[seen[i]] &= ~8u;
    int bt = 0;
    if (ll > 1) {
        int bi = 1, ml = S.level[S.learnt[1] >> 1];
        for (int i = 2; i < ll; i++) { int l = S.level[S.learnt[i] >> 1]; if (l > ml) { ml = l; bi = i; } }
        uint16_t t = S.learnt[1]; S.learnt[1] = S.learnt[bi]; S.learnt[bi] = t; bt = ml;
    }
    S.lbd_stamp++; int lbd = 0;
    for (int i = 0; i < ll; i++) { int l = S.level[S.learnt[i] >> 1]; if (S.lbd_mark[l] != S.lbd_stamp) { S.lbd_mark[l] = S.lbd_stamp; lbd++; } }
    *olen = ll; *obt = bt; *olbd = lbd;
    g_wops_c += 620ULL; /* +160 * ns already charged incrementally above */
    return 1;
}
static int sat_solve(int max_c, int warm, int *confl_out) {
    if (!warm) {
        /* init_u + prop_brow(0..319) already checked in fastUNSAT sat_build_smart! */
        if (S.qhead == 0 && S.trail_sz == 0) {
            for (int i = 0; i < S.n_init; i++) if (!enq(S.init_u[i], 0, 0)) { *confl_out = 0; return 0; }
            for (int r = 0; r < 320; r++) {
                if (!cap_allows(25000ULL)) { *confl_out = 0; return -2; }
                g_wops_c += 140ULL; if (!prop_brow((uint16_t)r)) { *confl_out = 0; return 0; }
            }
        }
    }
    {
        int pr0 = propagate();
        if (pr0 < 0) { *confl_out = 0; return -2; }
        if (!pr0) { *confl_out = 0; return 0; }
    }
    int confl = 0;
    while (confl < max_c) {
        if (!cap_allows(25000ULL)) { *confl_out = confl; return -2; }
        int pr = propagate();
        if (pr < 0) { *confl_out = confl; return -2; }
        if (!pr) {
            confl++; if (S.dlevel == 0) { *confl_out = confl; return 0; }
            int ll, bt, lbd;
            if (!analyze(&ll, &bt, &lbd)) { *confl_out = confl; return -2; }
            if (!bt_to(bt)) { *confl_out = confl; return -2; }
            if (ll == 1) enq(S.learnt[0], 0, 0);
            else {
                int32_t cid = add_learnt(S.learnt, ll, lbd);
                if (cid >= 0) enq(S.learnt[0], 4, (uint16_t)cid);
                else if (!bt_to(0)) { *confl_out = confl; return -2; }
            }
            S.act_inc = (uint16_t)(S.act_inc + (S.act_inc >> 4) + 1);
        } else {
            uint16_t dv = 0xFFFFu;
            while (S.heap_sz > 0) {
                if (!cap_allows(25000ULL)) { *confl_out = confl; return -2; }
                uint16_t v = hpop(); if ((S.vflags[v] & 3u) == 0) { dv = v; break; }
            }
            if (dv == 0xFFFFu) { *confl_out = confl; return 1; }
            S.trail_lim[S.dlevel++] = (uint16_t)S.trail_sz;
            int ph = (dv < 320 || (dv >= 640 && dv < 1720)) ? 0 : ((S.vflags[dv] >> 2) & 1);
            if ((shake256_u8(&g_crng, &g_wops_c) & 63u) == 0u) ph ^= 1;
            enq((uint16_t)((dv << 1) | (uint16_t)(ph ^ 1)), 0, 0);
        }
    }
    *confl_out = confl; return -1;
}

static __attribute__((noinline)) int sat_build_smart(const uint64_t A1d[25], const uint64_t C1[8], uint8_t pad, const uint8_t row_ban[320]) {
    S.nvars=0; S.nx3=0; S.nx5=0; S.nlcls=0; S.lpool_sz=0; S.trail_sz=0; S.qhead=0; S.dlevel=0; S.heap_sz=0; S.n_init=0;
    S.confl_len=0; S.lbd_stamp=0;
    uint16_t C0d[5][64], D0d[5][64], B0d[5][5][64], D0m[5][64];
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) D0d[x][z] = (uint16_t)((S.nvars++) << 1);
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) C0d[x][z] = (uint16_t)((S.nvars++) << 1);
    for (int y = 0; y < 5; y++) for (int x = 0; x < 5; x++) {
        int lane = x + mul5(y), xp = y, yp = MOD5[(x << 1) + y + (y << 1)], off = RHO[lane];
        for (int z = 0; z < 64; z++) {
            int zp = (z + off) & 63;
            if (lane >= 17 || (x == 1 && y == 3 && z >= 56)) B0d[xp][yp][zp] = D0d[x][z];
            else B0d[xp][yp][zp] = (uint16_t)((S.nvars++) << 1);
        }
    }
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) D0m[x][z] = (x >= 2 || (x == 1 && z >= 56)) ? (uint16_t)((S.nvars++) << 1) : LIT_NONE;
    memset(S.vflags, 0, (size_t)S.nvars);
    uint16_t cb3[5][64], cb4[5][64];
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) cb3[y][z] = cb4[y][z] = LIT_NONE;
    for (int y = 3; y < 5; y++) for (int x = 0; x < 5; x++) {
        int lane = x + mul5(y), xp = y, yp = MOD5[(x<<1)+y+(y<<1)], off = RHO[lane];
        for (int z = 0; z < 64; z++) {
            int zp = (z + off) & 63;
            if (lane >= 17 && D0m[x][z] != LIT_NONE) {
                uint16_t lit = D0m[x][z] ^ (uint16_t)((C1[lane - 17] >> z) & 1ULL);
                if (xp == 3) cb3[yp][zp] = lit; else cb4[yp][zp] = lit;
            } else if (x == 1 && y == 3 && z >= 56) {
                cb3[yp][zp] = D0m[x][z] ^ (uint16_t)((pad >> (z - 56)) & 1u);
            }
        }
    }
    uint64_t fz_d0[5], fo_d0[5]; memset(fz_d0, 0, sizeof(fz_d0)); memset(fo_d0, 0, sizeof(fo_d0));
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int r = (y << 6) + z, dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
            for (int c = 0; c < ROW_CAP_CNT[r]; c++) {
                uint8_t bm = B0D_BIT_ALLOW[dout][ROW_CAP_XP[r][c]];
                if (bm == 1) fz_d0[ROW_CAP_D0X[r][c]] |= 1ULL << ROW_CAP_D0Z[r][c];
                else if (bm == 2) fo_d0[ROW_CAP_D0X[r][c]] |= 1ULL << ROW_CAP_D0Z[r][c];
            }
        }
    }
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int r = (y << 6) + z, dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
            uint16_t l3 = cb3[y][z], l4 = cb4[y][z];
            BRow *br = &S.brows[r];
            for (int x = 0; x < 5; x++) br->lits[x] = B0d[x][y][z];
            br->lits[5] = l3; br->lits[6] = l4;
            if (dout == 0) {
                br->a0 = br->a1 = 0; br->lits[7] = 0;
                for (int x = 0; x < 5; x++) if (B0d[x][y][z] < LIT_NONE && S.n_init < 1024) S.init_u[S.n_init++] = B0d[x][y][z] ^ 1u;
            } else {
                int ban = row_ban[r];
                uint64_t fkm = ~0ULL;
                for (int c = 0; c < ROW_CAP_CNT[r]; c++) {
                    int dx = ROW_CAP_D0X[r][c], dz = ROW_CAP_D0Z[r][c], xp = ROW_CAP_XP[r][c];
                    if ((fz_d0[dx] >> dz) & 1ULL) fkm &= B64[xp][0];
                    if ((fo_d0[dx] >> dz) & 1ULL) fkm &= B64[xp][1];
                }
                if (ban && (((B0D_ALLOW[1][dout][0] | B0D_ALLOW[1][dout][1]) & fkm) == 0ULL)) ban = 0;
                uint64_t a0 = B0D_ALLOW[ban][dout][0], a1 = B0D_ALLOW[ban][dout][1];
                uint8_t nf = CUR_NF[r];
                if (nf) {
                    uint32_t fm = ~0u;
                    for (int ax = 0; ax < 5; ax++) if ((nf >> ax) & 1) fm &= A1_FREE_D[dout][ax];
                    uint64_t fm64 = ((uint64_t)fm) | (((uint64_t)fm) << 32);
                    if (((a0 | a1) & fm64 & fkm) != 0ULL) { a0 &= fm64; a1 &= fm64; }
                    else if (ban && (((B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1]) & fm64 & fkm) != 0ULL)) {
                        a0 = B0D_ALLOW[0][dout][0] & fm64; a1 = B0D_ALLOW[0][dout][1] & fm64;
                    }
                }
                if (l3 == LIT_NONE) { a0 = (a0 | (a0 >> 32)) & 0xFFFFFFFFULL; a1 = (a1 | (a1 >> 32)) & 0xFFFFFFFFULL; }
                if (l4 == LIT_NONE) { a0 |= a1; a1 = 0; }
                br->a0 = a0; br->a1 = a1; br->lits[7] = 3;
            }
        }
    }
    for (int pass = 0; pass < 2; pass++) {
        uint8_t deg[MAX_V]; memset(deg, 0, sizeof(deg));
        for (int r = 0; r < 320; r++) {
            BRow *br = &S.brows[r]; if (!br->lits[7]) continue;
            if (br->lits[6] != LIT_NONE && br->a0 == br->a1) { br->a1 = 0; br->lits[6] = LIT_NONE; }
            if (br->lits[5] != LIT_NONE && (br->a0 & 0xFFFFFFFFULL) == (br->a0 >> 32) && (br->a1 & 0xFFFFFFFFULL) == (br->a1 >> 32)) {
                br->a0 &= 0xFFFFFFFFULL; br->a1 &= 0xFFFFFFFFULL; br->lits[5] = LIT_NONE;
            }
            if (br->lits[5] != LIT_NONE) deg[br->lits[5] >> 1]++;
            if (br->lits[6] != LIT_NONE) deg[br->lits[6] >> 1]++;
        }
        for (int r = 0; r < 320; r++) {
            BRow *br = &S.brows[r]; if (!br->lits[7]) continue;
            if (br->lits[5] != LIT_NONE && deg[br->lits[5] >> 1] == 1) { br->a0 = (br->a0 | (br->a0 >> 32)) & 0xFFFFFFFFULL; br->a1 = (br->a1 | (br->a1 >> 32)) & 0xFFFFFFFFULL; br->lits[5] = LIT_NONE; }
            if (br->lits[6] != LIT_NONE && deg[br->lits[6] >> 1] == 1) { br->a0 |= br->a1; br->a1 = 0; br->lits[6] = LIT_NONE; }
        }
    }
    for (int r = 0; r < 320; r++) {
        BRow *br = &S.brows[r]; if (!br->lits[7]) continue;
        if (br->lits[5] == LIT_NONE && br->lits[6] == LIT_NONE) { br->a0 = (br->a0 | (br->a0 >> 32)) & 0xFFFFFFFFULL; br->a1 = 0; br->lits[7] = 1; }
        else if (br->lits[6] == LIT_NONE) { br->a1 = 0; br->lits[7] = 2; }
        else if (br->lits[5] == LIT_NONE) { br->a0 = (br->a0 & 0xFFFFFFFFULL) | ((br->a1 & 0xFFFFFFFFULL) << 32); br->a1 = 0; br->lits[5] = br->lits[6]; br->lits[6] = LIT_NONE; br->lits[7] = 2; }
    }
    /* fastUNSAT check BEFORE constructing X3/X5/g_occ/w_head/heap (charges paid upfront before propagate()!) */
    g_wops_c += 320000ULL;
    for (int i = 0; i < S.n_init; i++) if (!enq(S.init_u[i], 0, 0)) return 0;
    g_wops_c += 50000ULL;
    for (int r = 0; r < 320; r++) if (!prop_brow((uint16_t)r)) return 0;
    g_wops_c += 110000ULL;

    for (int i = 0; i < S.nvars; i++) S.xw_head[i] = -1;
    uint16_t deg[MAX_V], bdeg[MAX_V], off[MAX_V]; memset(deg, 0, sizeof(deg)); memset(bdeg, 0, sizeof(bdeg)); memset(off, 0, sizeof(off));
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        uint16_t v0 = C0d[MOD5[x+4]][z] >> 1, v1 = C0d[MOD5[x+1]][(z+63)&63] >> 1, v2 = D0d[x][z] >> 1;
        int gid = S.nx3++;
        S.x3[gid] = (X3){{v0, v1, v2}, 0};
        deg[v0]++; deg[v1]++; deg[v2]++;
        /* Pick 2 unassigned watches if possible (so watches are valid with trail already enqueued!) */
        if ((S.vflags[v0] & 3u) && !(S.vflags[v2] & 3u)) { S.x3[gid].v[0] = v2; S.x3[gid].v[2] = v0; }
        else if ((S.vflags[v1] & 3u) && !(S.vflags[v2] & 3u)) { S.x3[gid].v[1] = v2; S.x3[gid].v[2] = v1; }
        xwadd(S.x3[gid].v[0], (int16_t)(gid << 1));
        xwadd(S.x3[gid].v[1], (int16_t)((gid << 1) | 1));
    }
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        X5 g; g.pad = 0;
        g.v[0] = C0d[x][z] >> 1;
        for (int y = 0; y < 3; y++) g.v[1+y] = B0d[y][MOD5[(x<<1)+y+(y<<1)]][(z+RHO[x+mul5(y)])&63] >> 1;
        g.v[4] = ((x >= 2 || (x == 1 && z >= 56)) ? D0d[x][z] : B0d[3][MOD5[(x<<1)+9]][(z+RHO[x+15])&63]) >> 1;
        for (int k = 0; k < 5; k++) deg[g.v[k]]++;
        /* Ensure unassigned vars sit in watched slots 0, 1! */
        int wpos = 0;
        for (int k = 0; k < 5 && wpos < 2; k++) if (!(S.vflags[g.v[k]] & 3u)) { uint16_t t = g.v[wpos]; g.v[wpos] = g.v[k]; g.v[k] = t; wpos++; }
        int xid = S.nx5++, gid = 320 + xid;
        S.x5[xid] = g;
        xwadd(g.v[0], (int16_t)(gid << 1));
        xwadd(g.v[1], (int16_t)((gid << 1) | 1));
    }
    memcpy(S.B0d_v, B0d, sizeof(B0d)); memcpy(S.D0d_v, D0d, sizeof(D0d));
    for (int r = 0; r < 320; r++) if (S.brows[r].lits[7]) {
        int nl = (S.brows[r].lits[7] == 1) ? 5 : ((S.brows[r].lits[7] == 2) ? 6 : 7);
        for (int k = 0; k < nl; k++) { uint16_t v = S.brows[r].lits[k] >> 1; deg[v]++; bdeg[v]++; }
    }
    uint32_t sum = 0; for (int v = 0; v < S.nvars; v++) { S.g_off[v] = (uint16_t)sum; off[v] = (uint16_t)sum; sum += bdeg[v]; } S.g_off[S.nvars] = (uint16_t)sum;
    for (int r = 0; r < 320; r++) if (S.brows[r].lits[7]) {
        int nl = (S.brows[r].lits[7] == 1) ? 5 : ((S.brows[r].lits[7] == 2) ? 6 : 7);
        for (int k = 0; k < nl; k++) S.g_occ[off[S.brows[r].lits[k] >> 1]++] = (uint16_t)r;
    }
    /* Level-0 propagate BEFORE building w_head/lbd_mark/heap (skips ~100 unsat0 builds!) */
    if (propagate() <= 0) return 0;
    if (!cap_allows(160000ULL)) return 0;
    g_wops_c += 140000ULL;
    memset(S.lbd_mark, 0, (size_t)S.nvars << 1);
    for (int i = 0; i < (S.nvars << 1); i++) S.w_head[i] = -1;
    S.act_inc = 256;
    int act_nib = 0; uint8_t act_byte = 0;
    for (int v = 0; v < S.nvars; v++) {
        if (deg[v] && !(S.vflags[v] & 3u)) {
            int jit;
            if (!act_nib) { act_byte = shake256_u8(&g_crng, &g_wops_c); jit = (int)(act_byte & 15u); act_nib = 1; }
            else { jit = (int)(act_byte >> 4); act_nib = 0; }
            S.act[v] = (uint16_t)((deg[v] << 2) + (v < 320 ? 256 : 0) + jit);
            S.heap[S.heap_sz] = (uint16_t)v; S.heap_pos[v] = (uint16_t)S.heap_sz; S.heap_sz++;
        } else S.heap_pos[v] = 0xFFFFu;
    }
    for (int i = (S.heap_sz >> 1) - 1; i >= 0; i--) hdown(i);
    return 1;
}

/* Extract V using Super-Schur R0 + red[5]-hoisted KB10/W2_KILL + 4-way 1-round Keccak + cached R1! */
static __attribute__((noinline)) int extract_v(const uint64_t DM[25], const uint64_t A1d[25], const uint64_t B1d[25], const uint64_t C1[8], uint8_t pad) {
    g_R1_nblk = 0;
    uint64_t M0[25], B0d[25], B0m[25]; memset(M0, 0, sizeof(M0));
    M0[16] = ((uint64_t)pad) << 56;
    for (int i = 0; i < 8; i++) M0[17 + i] = C1[i];
    apply_L(DM, B0d); apply_L(M0, B0m);
    g_wops_c += 180000ULL;

    /* Phase 1: Super-Schur R0 elimination (~3x fewer ARM64 insts, exact same affine subspace K!) */
    if (!cap_allows(2200000ULL)) return 0;
    int16_t m_floc[1080], m_lpiv[1080];
    uint8_t floc_used[600];
    int n_lpiv = 0, n_floc = 0;
    memset(G.ext.chas, 0, sizeof(G.ext.chas));

    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int d = 0, dout = 0;
            for (int x = 0; x < 5; x++) {
                if ((B0d[x + by] >> z) & 1ULL) d |= 1 << x;
                if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
            }
            int is_free[5], mb[5], ax_a[5], az_a[5];
            for (int bx = 0; bx < 5; bx++) {
                int ay = bx, ax = PI_INV_AX[bx][y], az = (z + PI_INV_OFF[bx][y]) & 63, ln = ax + mul5(ay);
                ax_a[bx] = ax; az_a[bx] = az;
                if (ln < 16 || (ln == 16 && az < 56)) { is_free[bx] = 1; mb[bx] = (ln << 6) + az; }
                else { is_free[bx] = 0; mb[bx] = -1; }
            }
            if (!d) {
                for (int bx = 0; bx < 5; bx++) if (is_free[bx]) {
                    floc_used[n_floc] = 0;
                    m_floc[mb[bx]] = (int16_t)(n_floc++); m_lpiv[mb[bx]] = -1;
                }
                continue;
            }
            int ne = CHI_EQ_CNT[d][dout];
            uint8_t piv_fm[5], piv_b0m[5], piv_rhs[5], piv_has[5]; memset(piv_fm, 0, sizeof(piv_fm)); memset(piv_b0m, 0, sizeof(piv_b0m)); memset(piv_rhs, 0, sizeof(piv_rhs)); memset(piv_has, 0, sizeof(piv_has));
            for (int e = 0; e < ne; e++) {
                uint8_t m5 = CHI_EQ_M[d][dout][e], rr = CHI_EQ_R[d][dout][e], f = 0;
                for (int bx = 0; bx < 5; bx++) if ((m5 >> bx) & 1) {
                    rr ^= (uint8_t)((B0m[bx + by] >> z) & 1ULL);
                    if (is_free[bx]) f |= (uint8_t)(1u << bx);
                }
                rr &= 1u; uint8_t b0m = m5;
                while (f) {
                    int p = (int)CTZ8[f];
                    if (piv_has[p]) { f ^= piv_fm[p]; b0m ^= piv_b0m[p]; rr ^= piv_rhs[p]; }
                    else { piv_has[p] = 1; piv_fm[p] = f; piv_b0m[p] = b0m; piv_rhs[p] = rr; break; }
                }
                if (!f) {
                    uint64_t row[6]; memset(row, 0, sizeof(row));
                    for (int bx = 0; bx < 5; bx++) if ((b0m >> bx) & 1) {
                        int xm = MOD5[ax_a[bx] + 4], xp = MOD5[ax_a[bx] + 1], zm = (az_a[bx] + 63) & 63;
                        row[xm] ^= 1ULL << az_a[bx]; row[xp] ^= 1ULL << zm;
                    }
                    row[5] = rr;
                    for (int w0 = 0;;) {
                        int p = -1;
                        for (; w0 < 5; w0++) if (row[w0]) { p = (w0 << 6) + ctz64(row[w0]); break; }
                        if (p < 0) { if (row[5] & 1ULL) { g_wops_c += 560000ULL; return 0; } break; }
                        if (G.ext.chas[p]) { for (int w = w0; w < 5; w++) row[w] ^= G.ext.cpiv[p][w]; row[5] ^= G.ext.cpiv[p][5]; }
                        else { G.ext.chas[p] = 1; memcpy(G.ext.cpiv[p], row, 48); break; }
                    }
                }
            }
            for (int p = 4; p >= 0; p--) if (piv_has[p]) {
                for (int q = 0; q < p; q++) if (piv_has[q] && ((piv_fm[q] >> p) & 1)) {
                    piv_fm[q] ^= piv_fm[p]; piv_b0m[q] ^= piv_b0m[p]; piv_rhs[q] ^= piv_rhs[p];
                }
            }
            int bx_floc[5];
            for (int bx = 0; bx < 5; bx++) {
                if (is_free[bx] && !piv_has[bx]) {
                    int fi = n_floc++; floc_used[fi] = 0;
                    m_floc[mb[bx]] = (int16_t)fi; m_lpiv[mb[bx]] = -1;
                    bx_floc[bx] = fi;
                } else bx_floc[bx] = -1;
            }
            for (int p = 0; p < 5; p++) if (piv_has[p]) {
                LocPiv *lp = &G.ext.lpivs[n_lpiv];
                lp->mbit = (uint16_t)mb[p]; lp->rhs = piv_rhs[p]; lp->n_floc = 0; lp->n_c = 0;
                uint8_t remf = piv_fm[p] ^ (uint8_t)(1u << p);
                for (int bx = 0; bx < 5; bx++) if ((remf >> bx) & 1) {
                    int fi = bx_floc[bx]; lp->floc[lp->n_floc++] = (uint16_t)fi; floc_used[fi] = 1;
                }
                /* Direct ccol collection (at most 10 cols, canceling duplicates in-place) */
                for (int bx = 0; bx < 5; bx++) if ((piv_b0m[p] >> bx) & 1) {
                    uint16_t c0 = (uint16_t)((MOD5[ax_a[bx] + 4] << 6) + az_a[bx]);
                    uint16_t c1 = (uint16_t)((MOD5[ax_a[bx] + 1] << 6) + ((az_a[bx] + 63) & 63));
                    int k, f0 = 0, f1 = 0;
                    for (k = 0; k < lp->n_c; k++) if (lp->ccol[k] == c0) { lp->ccol[k] = lp->ccol[--lp->n_c]; f0 = 1; break; }
                    if (!f0) lp->ccol[lp->n_c++] = c0;
                    for (k = 0; k < lp->n_c; k++) if (lp->ccol[k] == c1) { lp->ccol[k] = lp->ccol[--lp->n_c]; f1 = 1; break; }
                    if (!f1) lp->ccol[lp->n_c++] = c1;
                }
                m_floc[mb[p]] = -1; m_lpiv[mb[p]] = (int16_t)n_lpiv;
                n_lpiv++;
            }
        }
    }
    g_wops_c += 680000ULL;

    int16_t col_elim_mb[320];
    uint8_t floc_is_elim[600]; memset(floc_is_elim, 0, (size_t)n_floc);
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        int col = (x << 6) + z; col_elim_mb[col] = -1;
        for (int y = 0; y < 4; y++) {
            int ln = x + mul5(y);
            if (ln > 16 || (ln == 16 && z >= 56)) continue;
            int mb = (ln << 6) + z, fi = m_floc[mb];
            if (fi >= 0 && !floc_used[fi]) { col_elim_mb[col] = (int16_t)mb; floc_is_elim[fi] = 1; break; }
        }
    }
    for (int p = 319; p >= 0; p--) if (G.ext.chas[p]) {
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < p; q++) if (G.ext.chas[q] && ((G.ext.cpiv[q][pw] >> pb) & 1ULL))
            for (int w = pw; w < 6; w++) G.ext.cpiv[q][w] ^= G.ext.cpiv[p][w];
    }
    int c_free_idx[320], d_c = 0;
    for (int c = 0; c < 320; c++) c_free_idx[c] = (!G.ext.chas[c]) ? (d_c++) : -1;
    if (d_c > 256) { g_wops_c += 250000ULL; return 0; }
    int nw_c = (d_c + 63) >> 6;
    uint8_t c_rhs[320]; memset(c_rhs, 0, sizeof(c_rhs));
    memset(G.ext.c_expr, 0, sizeof(G.ext.c_expr));
    for (int c = 0; c < 320; c++) {
        if (!G.ext.chas[c]) { int fc = c_free_idx[c]; G.ext.c_expr[c][fc >> 6] = 1ULL << (fc & 63); }
        else {
            c_rhs[c] = (uint8_t)(G.ext.cpiv[c][5] & 1ULL);
            for (int w = c >> 6; w < 5; w++) {
                uint64_t mw = G.ext.cpiv[c][w];
                if (w == (c >> 6)) mw &= ~(1ULL << (c & 63));
                while (mw) { int cc = (w << 6) + ctz64(mw); mw &= mw - 1ULL; int fc = c_free_idx[cc]; G.ext.c_expr[c][fc >> 6] |= 1ULL << (fc & 63); }
            }
        }
    }
    int16_t floc_to_red[600]; uint16_t uncon_floc_mb[600];
    int n_u_floc = 0, n_uncon_floc = 0;
    for (int mb = 0; mb < 1080; mb++) {
        int fi = m_floc[mb];
        if (fi >= 0) {
            if (floc_used[fi]) floc_to_red[fi] = (int16_t)(d_c + n_u_floc++);
            else { floc_to_red[fi] = -1; if (!floc_is_elim[fi]) uncon_floc_mb[n_uncon_floc++] = (uint16_t)mb; }
        }
    }
    int n_red = d_c + n_u_floc;
    if (n_red > 512) { g_wops_c += 350000ULL; return 0; }
    int nw = (n_red + 63) >> 6;
    memset(G.ext.rhas, 0, (size_t)n_red);

    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        int col = (x << 6) + z;
        if (col_elim_mb[col] >= 0) continue;
        uint64_t row[9]; memset(row, 0, sizeof(row));
        uint8_t rhs = c_rhs[col];
        for (int w = 0; w < nw_c; w++) row[w] ^= G.ext.c_expr[col][w];
        for (int y = 0; y < 4; y++) {
            int ln = x + mul5(y);
            if (ln > 16 || (ln == 16 && z >= 56)) continue;
            int mb = (ln << 6) + z, fi = m_floc[mb];
            if (fi >= 0) {
                int rcol = floc_to_red[fi]; row[rcol >> 6] ^= 1ULL << (rcol & 63);
            } else {
                const LocPiv *lp = &G.ext.lpivs[m_lpiv[mb]];
                rhs ^= lp->rhs;
                for (int k = 0; k < lp->n_floc; k++) { int rcol = floc_to_red[lp->floc[k]]; row[rcol >> 6] ^= 1ULL << (rcol & 63); }
                for (int k = 0; k < lp->n_c; k++) {
                    int cc = lp->ccol[k]; rhs ^= c_rhs[cc];
                    for (int w = 0; w < nw_c; w++) row[w] ^= G.ext.c_expr[cc][w];
                }
            }
        }
        row[8] = rhs & 1u;
        for (int w0 = 0;;) {
            int p = -1;
            for (; w0 < nw; w0++) if (row[w0]) { p = (w0 << 6) + ctz64(row[w0]); break; }
            if (p < 0) { if (row[8] & 1ULL) { g_wops_c += 680000ULL; return 0; } break; }
            if (G.ext.rhas[p]) { for (int w = w0; w < nw; w++) row[w] ^= G.ext.rpiv[p][w]; row[8] ^= G.ext.rpiv[p][8]; }
            else { G.ext.rhas[p] = 1; for (int w = w0; w < nw; w++) G.ext.rpiv[p][w] = row[w]; G.ext.rpiv[p][8] = row[8]; break; }
        }
    }
    int fcols[320], dk_red = 0;
    for (int c = 0; c < n_red; c++) if (!G.ext.rhas[c]) { if (dk_red < 320) fcols[dk_red] = c; dk_red++; }
    int dk = dk_red + n_uncon_floc;
    if (dk < 170) { g_wops_c += 680000ULL; return 0; }
    if (dk > 319) dk = 319;
    g_wops_c += 1180000ULL;

    uint64_t sol_red[8]; memset(sol_red, 0, sizeof(sol_red));
    memset(G.ext.Vred, 0, (size_t)n_red * 40);
    int lim_red = dk_red < dk ? dk_red : dk;
    for (int bi = 0; bi < lim_red; bi++) G.ext.Vred[fcols[bi]][bi >> 6] |= 1ULL << (bi & 63);
    for (int p = n_red - 1; p >= 0; p--) {
        if (!G.ext.rhas[p]) continue;
        int pw = p >> 6, pb = p & 63;
        int par = (int)(G.ext.rpiv[p][8] & 1ULL);
        uint64_t acc = 0;
        for (int w = pw; w < nw; w++) acc ^= G.ext.rpiv[p][w] & sol_red[w];
        if (par ^ par64(acc)) sol_red[pw] ^= 1ULL << pb;
        uint64_t v[5]; memset(v, 0, sizeof(v));
        for (int w = pw; w < nw; w++) {
            uint64_t mw = G.ext.rpiv[p][w];
            if (w == pw) mw &= ~(1ULL << pb);
            while (mw) { int c = (w << 6) + ctz64(mw); mw &= mw - 1ULL; for (int k = 0; k < 5; k++) v[k] ^= G.ext.Vred[c][k]; }
        }
        memcpy(G.ext.Vred[p], v, 40);
    }
    uint8_t C_sol[320];
    for (int c = 0; c < 320; c++) {
        uint8_t b = c_rhs[c]; uint64_t v[5]; memset(v, 0, sizeof(v));
        for (int w = 0; w < nw_c; w++) {
            uint64_t mw = G.ext.c_expr[c][w];
            if (par64(mw & sol_red[w])) b ^= 1u;
            while (mw) { int fc = (w << 6) + ctz64(mw); mw &= mw - 1ULL; for (int k = 0; k < 5; k++) v[k] ^= G.ext.Vred[fc][k]; }
        }
        C_sol[c] = b; memcpy(G.ext.V_C[c], v, 40);
    }
    memset(G.ext.V0T, 0, sizeof(G.ext.V0T));
    for (int u = 0; u < n_uncon_floc; u++) {
        int bi = dk_red + u; if (bi >= dk) break;
        G.ext.V0T[uncon_floc_mb[u]][bi >> 6] |= 1ULL << (bi & 63);
    }
    for (int mb = 0; mb < 1080; mb++) {
        int fi = m_floc[mb];
        if (fi >= 0) {
            if (floc_used[fi]) {
                int rc = floc_to_red[fi];
                if ((sol_red[rc >> 6] >> (rc & 63)) & 1ULL) M0[mb >> 6] ^= 1ULL << (mb & 63);
                memcpy(G.ext.V0T[mb], G.ext.Vred[rc], 40);
            }
        } else {
            const LocPiv *lp = &G.ext.lpivs[m_lpiv[mb]];
            uint8_t b = lp->rhs; uint64_t v[5]; memset(v, 0, sizeof(v));
            for (int k = 0; k < lp->n_floc; k++) {
                int rc = floc_to_red[lp->floc[k]];
                b ^= (uint8_t)((sol_red[rc >> 6] >> (rc & 63)) & 1ULL);
                for (int t = 0; t < 5; t++) v[t] ^= G.ext.Vred[rc][t];
            }
            for (int k = 0; k < lp->n_c; k++) {
                int cc = lp->ccol[k]; b ^= C_sol[cc];
                for (int t = 0; t < 5; t++) v[t] ^= G.ext.V_C[cc][t];
            }
            if (b & 1u) M0[mb >> 6] ^= 1ULL << (mb & 63);
            memcpy(G.ext.V0T[mb], v, 40);
        }
    }
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        int col = (x << 6) + z, emb = col_elim_mb[col];
        if (emb < 0) continue;
        uint8_t b = C_sol[col]; uint64_t v[5]; memcpy(v, G.ext.V_C[col], 40);
        for (int y = 0; y < 4; y++) {
            int ln = x + mul5(y);
            if (ln > 16 || (ln == 16 && z >= 56)) continue;
            int mb = (ln << 6) + z; if (mb == emb) continue;
            b ^= (uint8_t)((M0[ln] >> z) & 1ULL);
            for (int t = 0; t < 5; t++) v[t] ^= G.ext.V0T[mb][t];
        }
        if (b & 1u) M0[emb >> 6] ^= 1ULL << (emb & 63);
        memcpy(G.ext.V0T[emb], v, 40);
    }

    /* Phase 2: M0-coset-exact KB10 & W2_KILL with red[5] hoisting! */
    uint64_t B0m_cur[25]; apply_L(M0, B0m_cur);
    memset(G.ext.whas, 0, sizeof(G.ext.whas));
    #define B0_XOR_V0T(bx,by,bz,kr) do { \
        int _ay=(bx), _ax=PI_INV_AX[(bx)][(by)], _az=((bz)+PI_INV_OFF[(bx)][(by)])&63, _ln=_ax+mul5(_ay); \
        if (_ln<16 || (_ln==16 && _az<56)) { int _b=(_ln<<6)+_az; for(int _k=0;_k<5;_k++) (kr)[_k]^=G.ext.V0T[_b][_k]; } \
        int _xm=MOD5[_ax+4], _xp=MOD5[_ax+1], _zm=(_az+63)&63, _bm=(_xm<<6)+_az, _bp=(_xp<<6)+_zm; \
        for(int _k=0;_k<5;_k++){ (kr)[_k]^=G.ext.V0T[_bm][_k]^G.ext.V0T[_bm+320][_k]^G.ext.V0T[_bm+640][_k]^G.ext.V0T[_bp][_k]^G.ext.V0T[_bp+320][_k]^G.ext.V0T[_bp+640][_k]; } \
        if(_xm==0||(_xm==1&&_az<56)) for(int _k=0;_k<5;_k++) (kr)[_k]^=G.ext.V0T[_bm+960][_k]; \
        if(_xp==0||(_xp==1&&_zm<56)) for(int _k=0;_k<5;_k++) (kr)[_k]^=G.ext.V0T[_bp+960][_k]; \
    } while(0)

    static const uint8_t KB10[10][3] = {
        {1<<1, 1<<3, 1<<4}, {1<<2, 1<<4, 1<<0}, {1<<3, 1<<0, 1<<1}, {1<<4, 1<<1, 1<<2}, {1<<0, 1<<2, 1<<3},
        {1<<1, 1<<4, (1<<2)|(1<<3)}, {1<<0, 1<<2, (1<<3)|(1<<4)}, {1<<2, 1<<4, (1<<0)|(1<<1)},
        {1<<1, 1<<3, (1<<4)|(1<<0)}, {1<<0, 1<<3, (1<<1)|(1<<2)}
    };
    if (!cap_allows(2200000ULL)) return 0;
    for (int pass = 0; pass < 2; pass++) {
        for (int y = 0; y < 5; y++) {
            int by = mul5(y);
            for (int z = 0; z < 64; z++) {
                int d = 0; for (int x = 0; x < 5; x++) if ((B0d[x + by] >> z) & 1ULL) d |= 1 << x;
                if (CHI_WT[d] == 2 && pass == 1) {
                    uint8_t nfax = CUR_NF[(y << 6) + z];
                    int dout = 0, bcur = 0;
                    if (nfax) for (int x = 0; x < 5; x++) {
                        if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
                        if ((B0m_cur[x + by] >> z) & 1ULL) bcur |= 1 << x;
                    }
                    uint64_t red[5][5]; memset(red, 0, sizeof(red));
                    for (int x = 0; x < 5; x++) {
                        B0_XOR_V0T(x, y, z, red[x]);
                        for (;;) {
                            int p = -1; for (int w = 0; w < 5; w++) if (red[x][w]) { p = (w << 6) + ctz64(red[x][w]); break; }
                            if (p < 0 || !G.ext.whas[p]) break;
                            for (int w = 0; w < 5; w++) red[x][w] ^= G.ext.wpiv[p][w];
                        }
                    }
                    int found_free = 0, has_b = 0, b_safe = 0; uint64_t bkr[5]; memset(bkr, 0, sizeof(bkr));
                    for (int ki = 0; ki < W2_KILL_CNT[d]; ki++) {
                        int rhs_k = PAR5[bcur & W2_KILL[d][ki]];
                        int safe = (!nfax) || ((W2_FREE_AX_C[d][dout][ki][rhs_k] & nfax) == nfax);
                        uint64_t kr[5]; memset(kr, 0, sizeof(kr)); int m5 = W2_KILL[d][ki];
                        for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) for (int w = 0; w < 5; w++) kr[w] ^= red[x][w];
                        uint64_t tmp[5]; memcpy(tmp, kr, 40); int in_sp = 1;
                        for (;;) {
                            int p = -1; for (int w = 0; w < 5; w++) if (tmp[w]) { p = (w << 6) + ctz64(tmp[w]); break; }
                            if (p < 0) break;
                            if (G.ext.whas[p]) { for (int w = 0; w < 5; w++) tmp[w] ^= G.ext.wpiv[p][w]; } else { in_sp = 0; break; }
                        }
                        if (safe && in_sp) { found_free = 1; break; }
                        if (!has_b || (safe && !b_safe)) { memcpy(bkr, kr, 40); has_b = 1; b_safe = safe; }
                    }
                    if (!found_free && has_b) {
                        for (;;) {
                            int p = -1; for (int w = 0; w < 5; w++) if (bkr[w]) { p = (w << 6) + ctz64(bkr[w]); break; }
                            if (p < 0) break;
                            if (G.ext.whas[p]) { for (int w = 0; w < 5; w++) bkr[w] ^= G.ext.wpiv[p][w]; }
                            else { G.ext.whas[p] = 1; memcpy(G.ext.wpiv[p], bkr, 40); break; }
                        }
                    }
                } else if (d == 0 && pass == 0) {
                    uint8_t nfax = CUR_NF[(y << 6) + z];
                    int bcur = 0;
                    if (nfax) for (int x = 0; x < 5; x++) if ((B0m_cur[x + by] >> z) & 1ULL) bcur |= 1 << x;
                    uint64_t red[5][5]; memset(red, 0, sizeof(red));
                    for (int x = 0; x < 5; x++) {
                        B0_XOR_V0T(x, y, z, red[x]);
                        for (;;) {
                            int p = -1; for (int w = 0; w < 5; w++) if (red[x][w]) { p = (w << 6) + ctz64(red[x][w]); break; }
                            if (p < 0 || !G.ext.whas[p]) break;
                            for (int w = 0; w < 5; w++) red[x][w] ^= G.ext.wpiv[p][w];
                        }
                    }
                    int best_rot = 0, best_add = 99;
                    for (int rot = 0; rot < 10; rot++) {
                        if (nfax) {
                            int cs_r = PAR5[bcur & KB10[rot][0]] | (PAR5[bcur & KB10[rot][1]] << 1) | (PAR5[bcur & KB10[rot][2]] << 2);
                            if ((KB10_FREE_C[rot][cs_r] & nfax) != nfax) continue;
                        }
                        uint64_t tp[3][5]; int tp_p[3], np = 0, add = 0;
                        for (int i = 0; i < 3; i++) {
                            uint64_t kr[5]; memset(kr, 0, sizeof(kr)); int m5 = KB10[rot][i];
                            for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) for (int w = 0; w < 5; w++) kr[w] ^= red[x][w];
                            for (;;) {
                                int p = -1; for (int w = 0; w < 5; w++) if (kr[w]) { p = (w << 6) + ctz64(kr[w]); break; }
                                if (p < 0) break;
                                if (G.ext.whas[p]) { for (int w = 0; w < 5; w++) kr[w] ^= G.ext.wpiv[p][w]; }
                                else {
                                    int dup = 0;
                                    for (int j = 0; j < np; j++) if (tp_p[j] == p) { for (int w = 0; w < 5; w++) kr[w] ^= tp[j][w]; dup = 1; break; }
                                    if (!dup) { tp_p[np] = p; memcpy(tp[np++], kr, 40); add++; break; }
                                }
                            }
                        }
                        if (add < best_add) { best_add = add; best_rot = rot; if (add == 0) break; }
                    }
                    for (int i = 0; i < 3; i++) {
                        uint64_t kr[5]; memset(kr, 0, sizeof(kr)); int m5 = KB10[best_rot][i];
                        for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) for (int w = 0; w < 5; w++) kr[w] ^= red[x][w];
                        for (;;) {
                            int p = -1; for (int w = 0; w < 5; w++) if (kr[w]) { p = (w << 6) + ctz64(kr[w]); break; }
                            if (p < 0) break;
                            if (G.ext.whas[p]) { for (int w = 0; w < 5; w++) kr[w] ^= G.ext.wpiv[p][w]; }
                            else { G.ext.whas[p] = 1; memcpy(G.ext.wpiv[p], kr, 40); break; }
                        }
                    }
                }
            }
        }
    }
    g_wops_c += 1240000ULL;
    int dv0 = 0; for (int c = 0; c < dk; c++) if (!G.ext.whas[c]) dv0++;
    if (dv0 < 170) return 0;
    if (!cap_allows(1200000ULL)) return 0;
    for (int p = dk - 1; p >= 0; p--) if (G.ext.whas[p]) {
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < p; q++) if (G.ext.whas[q] && ((G.ext.wpiv[q][pw] >> pb) & 1ULL))
            for (int w = 0; w < 5; w++) G.ext.wpiv[q][w] ^= G.ext.wpiv[p][w];
    }
    memset(G.ext.V0M, 0, sizeof(G.ext.V0M));
    for (int b = 0; b < 1080; b++) {
        int bw = b >> 6; uint64_t bm = 1ULL << (b & 63);
        for (int w = 0; w < 5; w++) { uint64_t m = G.ext.V0T[b][w]; while (m) { int bi = (w << 6) + ctz64(m); m &= m - 1ULL; G.ext.V0M[bi][bw] |= bm; } }
    }
    int vo = 0;
    for (int c = 0; c < dk; c++) {
        if (G.ext.whas[c]) continue;
        int cw = c >> 6, cb = c & 63; memcpy(G.ext.V0_fin[vo], G.ext.V0M[c], 17 * 8);
        for (int p = 0; p < c; p++) if (G.ext.whas[p] && ((G.ext.wpiv[p][cw] >> cb) & 1ULL))
            for (int l = 0; l < 17; l++) G.ext.V0_fin[vo][l] ^= G.ext.V0M[p][l];
        vo++;
    }
    g_wops_c += 1050000ULL;

    int c_idx[128], n_comp = 0;
    for (int p = 0; p < dk && n_comp < 128; p++) if (G.ext.whas[p]) c_idx[n_comp++] = p;
    typedef struct { uint8_t y, z, m5, r; } R1Eq;
    R1Eq r1eqs[160]; int nr1 = 0;
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int dout = ACT_S[y][z]; if (!dout) continue;
            int din = 0; for (int x = 0; x < 5; x++) if ((B1d[x + by] >> z) & 1ULL) din |= 1 << x;
            for (int e = 0; e < CHI_EQ_CNT[din][dout]; e++) r1eqs[nr1++] = (R1Eq){(uint8_t)y, (uint8_t)z, CHI_EQ_M[din][dout][e], CHI_EQ_R[din][dout][e]};
        }
    }
    uint64_t curM0[25]; memcpy(curM0, M0, 200);
    int r1_ok = 0;
    uint64_t last_con_comb[16][3]; int last_n_con = 0;

    for (int rescue = 0; rescue < 2; rescue++) {
        if (!cap_allows(1300000ULL)) return 0;
        uint64_t A1b[25], B1b[25]; keccak_p(curM0, A1b, 1); apply_L(A1b, B1b);
        for (int bi = 0; bi < dv0; bi += 4) {
            u256 min4[25], a1_4[25], b1_4[25];
            int lim = (bi + 4 <= dv0) ? 4 : (dv0 - bi);
            for (int l = 0; l < 17; l++) {
                uint64_t base = curM0[l];
                for (int k = 0; k < 4; k++) min4[l].w[k] = (k < lim) ? (base ^ G.ext.V0_fin[bi + k][l]) : base;
            }
            for (int l = 17; l < 25; l++) { uint64_t base = curM0[l]; min4[l] = (u256){{base, base, base, base}}; }
            keccak_p_4way(min4, a1_4, 1);
            for (int l = 0; l < 25; l++) {
                uint64_t ab = A1b[l];
                a1_4[l].w[0]^=ab; a1_4[l].w[1]^=ab; a1_4[l].w[2]^=ab; a1_4[l].w[3]^=ab;
            }
            apply_L_4way(a1_4, b1_4);
            for (int k = 0; k < lim; k++) for (int l = 0; l < 25; l++) G.ext.B1_bas[bi + k][l] = b1_4[l].w[k];
            g_wops_c += 1500ULL;
        }
        memset(G.ext.has1, 0, sizeof(G.ext.has1));
        int n_con = 0; uint64_t con_comb[16][3];
        /* Cache 5x5 B1_bas bits per active (y,z) row so shared-row eqs don't re-read B1_bas! */
        int last_y = -1, last_z = -1;
        uint64_t cached_b1[5][5];
        for (int ei = 0; ei < nr1; ei++) {
            int y = r1eqs[ei].y, z = r1eqs[ei].z, m5 = r1eqs[ei].m5, rr = r1eqs[ei].r, by = mul5(y);
            if (y != last_y || z != last_z) {
                last_y = y; last_z = z;
                memset(cached_b1, 0, sizeof(cached_b1));
                for (int bi = 0; bi < dv0; bi++) {
                    int w = bi >> 6; uint64_t bit = 1ULL << (bi & 63);
                    const uint64_t *bb = G.ext.B1_bas[bi] + by;
                    if ((bb[0] >> z) & 1ULL) cached_b1[0][w] |= bit;
                    if ((bb[1] >> z) & 1ULL) cached_b1[1][w] |= bit;
                    if ((bb[2] >> z) & 1ULL) cached_b1[2][w] |= bit;
                    if ((bb[3] >> z) & 1ULL) cached_b1[3][w] |= bit;
                    if ((bb[4] >> z) & 1ULL) cached_b1[4][w] |= bit;
                }
            }
            uint64_t row[6], comb[3]; memset(row, 0, sizeof(row)); memset(comb, 0, sizeof(comb)); comb[ei >> 6] = 1ULL << (ei & 63);
            for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) {
                rr ^= (int)((B1b[x + by] >> z) & 1ULL);
                for (int w = 0; w < 5; w++) row[w] ^= cached_b1[x][w];
            }
            row[5] = (uint64_t)(rr & 1);
            for (;;) {
                int p = -1; for (int w = 0; w < 5; w++) if (row[w]) { p = (w << 6) + ctz64(row[w]); break; }
                if (p < 0) { if (row[5] & 1ULL) { if (n_con < 16) memcpy(con_comb[n_con], comb, 24); n_con++; } break; }
                if (G.ext.has1[p]) { for (int w = 0; w < 6; w++) row[w] ^= G.ext.piv1[p][w]; for (int w = 0; w < 3; w++) comb[w] ^= G.ext.pcomb[p][w]; }
                else { G.ext.has1[p] = 1; memcpy(G.ext.piv1[p], row, 48); memcpy(G.ext.pcomb[p], comb, 24); break; }
            }
        }
        g_wops_c += 470000ULL;
        last_n_con = n_con < 16 ? n_con : 16;
        if (last_n_con > 0) memcpy(last_con_comb, con_comb, (size_t)((last_n_con << 4) + (last_n_con << 3)));
        if (n_con == 0) { r1_ok = 1; break; }
        if (rescue == 1 || n_comp == 0) break;

        uint64_t cmask[16][25]; memset(cmask, 0, sizeof(cmask));
        int nc_use = n_con < 16 ? n_con : 16;
        for (int ci = 0; ci < nc_use; ci++) for (int ei = 0; ei < nr1; ei++) if ((con_comb[ci][ei >> 6] >> (ei & 63)) & 1ULL) {
            int y = r1eqs[ei].y, z = r1eqs[ei].z, m5 = r1eqs[ei].m5, by = mul5(y);
            for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) cmask[ci][x + by] ^= 1ULL << z;
        }
        uint32_t flip_sig[128]; memset(flip_sig, 0, sizeof(flip_sig));
        for (int k = 0; k < n_comp; k += 4) {
            u256 min4[25], a1_4[25], b1_4[25];
            int lim = (k + 4 <= n_comp) ? 4 : (n_comp - k);
            for (int l = 0; l < 17; l++) {
                uint64_t base = curM0[l];
                for (int j = 0; j < 4; j++) min4[l].w[j] = (j < lim) ? (base ^ G.ext.V0M[c_idx[k + j]][l]) : base;
            }
            for (int l = 17; l < 25; l++) { uint64_t base = curM0[l]; min4[l] = (u256){{base, base, base, base}}; }
            keccak_p_4way(min4, a1_4, 1);
            apply_L_4way(a1_4, b1_4);
            for (int j = 0; j < lim; j++) {
                uint32_t sig = 0;
                for (int ci = 0; ci < nc_use; ci++) {
                    uint64_t acc = 0; for (int l = 0; l < 25; l++) acc ^= (b1_4[l].w[j] ^ B1b[l]) & cmask[ci][l];
                    if (par64(acc)) sig |= 1u << ci;
                }
                flip_sig[k + j] = sig;
            }
            g_wops_c += 1500ULL + ((uint64_t)nc_use << 8);
        }
        uint32_t target = (1u << nc_use) - 1u, spiv[16]; memset(spiv, 0, sizeof(spiv));
        uint64_t srec_lo[16], srec_hi[16]; memset(srec_lo, 0, sizeof(srec_lo)); memset(srec_hi, 0, sizeof(srec_hi)); uint8_t shas[16]; memset(shas, 0, sizeof(shas));
        for (int k = 0; k < n_comp; k++) {
            uint32_t v = flip_sig[k]; uint64_t rlo = (k < 64) ? (1ULL << k) : 0ULL, rhi = (k >= 64) ? (1ULL << (k - 64)) : 0ULL;
            while (v) { int p = ctz16(v); if (shas[p]) { v ^= spiv[p]; rlo ^= srec_lo[p]; rhi ^= srec_hi[p]; } else { shas[p] = 1; spiv[p] = v; srec_lo[p] = rlo; srec_hi[p] = rhi; break; } }
        }
        uint32_t rem = target; uint64_t cho_lo = 0, cho_hi = 0;
        while (rem) { int p = ctz16(rem); if (shas[p]) { rem ^= spiv[p]; cho_lo ^= srec_lo[p]; cho_hi ^= srec_hi[p]; } else break; }
        if (rem == 0u && (cho_lo | cho_hi)) {
            for (int k = 0; k < n_comp; k++) {
                int bit = (k < 64) ? (int)((cho_lo >> k) & 1ULL) : (int)((cho_hi >> (k - 64)) & 1ULL);
                if (bit) for (int l = 0; l < 17; l++) curM0[l] ^= G.ext.V0M[c_idx[k]][l];
            }
        } else break;
    }
    if (!r1_ok) {
        int best_nr = 999;
        for (int ci = 0; ci < last_n_con; ci++) {
            uint64_t cm[25], a1m[25]; memset(cm, 0, sizeof(cm)); memset(a1m, 0, sizeof(a1m));
            for (int ei = 0; ei < nr1; ei++) if ((last_con_comb[ci][ei >> 6] >> (ei & 63)) & 1ULL) {
                int y = r1eqs[ei].y, z = r1eqs[ei].z, m5 = r1eqs[ei].m5, by = mul5(y);
                for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) cm[x + by] ^= 1ULL << z;
            }
            for (int by = 0; by < 5; by++) {
                int b5 = mul5(by);
                for (int bx = 0; bx < 5; bx++) {
                    uint64_t m = cm[bx + b5];
                    while (m) {
                        int bz = ctz64(m); m &= m - 1ULL;
                        int bp = bx + b5, ax = PI_INV_X[bp], ay = PI_INV_Y[bp], az = (bz - RHO[ax + mul5(ay)] + 64) & 63;
                        a1m[ax + mul5(ay)] ^= 1ULL << az;
                        int xm = MOD5[ax+4], xp = MOD5[ax+1], zm = (az + 63) & 63;
                        for (int yy = 0; yy < 5; yy++) { int byy = mul5(yy); a1m[xm + byy] ^= 1ULL << az; a1m[xp + byy] ^= 1ULL << zm; }
                    }
                }
            }
            int rows[16], nr = 0;
            for (int y = 0; y < 5; y++) {
                int by = mul5(y);
                for (int z = 0; z < 64; z++) {
                    int am = 0; for (int x = 0; x < 5; x++) if ((a1m[x + by] >> z) & 1ULL) am |= 1 << x;
                    if (am) { if (nr < 16) rows[nr] = (y << 6) + z; nr++; }
                }
            }
            if (nr > 0 && nr < best_nr) { best_nr = nr; g_R1_nblk = nr < 16 ? nr : 16; memcpy(g_R1_blk_rows, rows, (size_t)g_R1_nblk << 2); }
        }
        g_wops_c += 55000ULL;
        return -1;
    }
    int nin_est = 0; for (int fc = 0; fc < dv0; fc++) if (!G.ext.has1[fc]) nin_est++;
    if (nin_est < 68) { g_wops_c += 10000ULL; return nin_est; }
    memcpy(M0, curM0, 200);
    for (int p = dv0 - 1; p >= 0; p--) if (G.ext.has1[p]) {
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < p; q++) if (G.ext.has1[q] && ((G.ext.piv1[q][pw] >> pb) & 1ULL))
            for (int w = 0; w < 6; w++) G.ext.piv1[q][w] ^= G.ext.piv1[p][w];
    }
    memcpy(g_V_M0, M0, 200); memcpy(g_V_DM, DM, 200);
    for (int p = 0; p < dv0; p++) if (G.ext.has1[p] && (G.ext.piv1[p][5] & 1ULL))
        for (int l = 0; l < 17; l++) g_V_M0[l] ^= G.ext.V0_fin[p][l];
    int nin = 0;
    for (int fc = 0; fc < dv0 && nin < 128; fc++) {
        if (G.ext.has1[fc]) continue;
        int fw = fc >> 6, fb = fc & 63;
        memcpy(g_V_bas[nin], G.ext.V0_fin[fc], 17 * 8);
        memcpy(g_V_dB1[nin], G.ext.B1_bas[fc], 25 * 8);
        for (int p = 0; p < fc; p++) if (G.ext.has1[p] && ((G.ext.piv1[p][fw] >> fb) & 1ULL)) {
            for (int l = 0; l < 17; l++) g_V_bas[nin][l] ^= G.ext.V0_fin[p][l];
            for (int l = 0; l < 25; l++) g_V_dB1[nin][l] ^= G.ext.B1_bas[p][l];
        }
        nin++;
    }
    g_V_dim = nin;
    g_wops_c += 350000ULL;
    return nin;
}

/* Capacity pair pre-filter + dead-R1 column counter */
static inline int get_a1d_row(const uint64_t A1d[25], int r) {
    int b = mul5(r >> 6), z = r & 63;
    return (int)(((A1d[b]>>z)&1ULL) | (((A1d[b+1]>>z)&1ULL)<<1) | (((A1d[b+2]>>z)&1ULL)<<2) | (((A1d[b+3]>>z)&1ULL)<<3) | (((A1d[b+4]>>z)&1ULL)<<4));
}
static int eval_cap_pairs(const uint64_t A1d[25], const uint8_t cdiff[200], int *out_bad1, uint8_t row_ban[320]) {
    int bad0 = 0, bad1 = 0;
    for (int i = 0; i < N_CAP_PAIRS; i++) {
        const CapPair *cp = &CAP_PAIRS[i];
        int r0 = cp->r0, r1 = cp->r1;
        int d0 = get_a1d_row(A1d, r0), d1 = get_a1d_row(A1d, r1);
        int x0 = cp->xp0 - 3, x1 = cp->xp1 - 3, cd = cdiff[i];
        uint8_t m0_0 = PAIR_OK[0][d0][x0], m1_0 = PAIR_OK[0][d1][x1];
        if (cd) m1_0 = (uint8_t)(((m1_0 & 5u) << 1) | ((m1_0 & 10u) >> 1));
        if (!(m0_0 & m1_0)) { bad0++; if (!row_ban) return bad0; continue; }
        uint8_t m0_1 = PAIR_OK[1][d0][x0], m1_1 = PAIR_OK[1][d1][x1];
        if (cd) m1_1 = (uint8_t)(((m1_1 & 5u) << 1) | ((m1_1 & 10u) >> 1));
        if (m0_1 & m1_1) continue;
        bad1++;
        if (row_ban) {
            if (m0_0 & m1_1) row_ban[r0] = 0;
            else if (m0_1 & m1_0) row_ban[r1] = 0;
            else { row_ban[r0] = 0; row_ban[r1] = 0; }
        }
    }
    *out_bad1 = bad1;
    return bad0;
}

static int count_dead_r1(const uint64_t A1d[25], const uint8_t ch[64]) {
    uint8_t ccnt[320], cays[320][5]; memset(ccnt, 0, sizeof(ccnt));
    uint16_t cols[64]; int ncols = 0;
    for (int i = 0; i < N_ACT_ROWS; i++) {
        int k = ch[i], nc = ACT_R1_CNT[i][k];
        for (int c = 0; c < nc; c++) {
            int col = ACT_R1_COL[i][k][c];
            if (ccnt[col] == 1 && ncols < 64) cols[ncols++] = (uint16_t)col;
            if (ccnt[col] < 5) cays[col][ccnt[col]] = ACT_R1_AY[i][k][c];
            ccnt[col]++;
        }
    }
    int dead = 0;
    for (int ci = 0; ci < ncols; ci++) {
        int col = cols[ci], ax = col >> 6, az = col & 63, cnt = ccnt[col] > 5 ? 5 : ccnt[col], nz = 0;
        for (int j = 0; j < cnt; j++) {
            int ay = cays[col][j], by = mul5(ay), dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + by] >> az) & 1ULL) dout |= 1 << x;
            if (!HAS_A1_FREE[dout][ax]) nz++;
        }
        if (nz >= 2) dead += (nz - 1);
    }
    return dead;
}

/* ======================= Stage E: Invariant-K0 S_9 + Dickson + Blocked-Gray FES + 4-Way R2 ======================= */
static inline u128 u128_xor(u128 a, u128 b) { return (u128){a.lo ^ b.lo, a.hi ^ b.hi}; }
static inline int  u128_nz(u128 a) { return (a.lo | a.hi) != 0ULL; }
static inline int  u128_ctz(u128 a) { return a.lo ? ctz64(a.lo) : (64 + ctz64(a.hi)); }
static inline u128 u128_bit(int p) { return (p < 64) ? (u128){1ULL << p, 0ULL} : (u128){0ULL, 1ULL << (p - 64)}; }
static inline int  u128_get(u128 a, int p) { return (p < 64) ? (int)((a.lo >> p) & 1ULL) : (int)((a.hi >> (p - 64)) & 1ULL); }

static int piv_add(u128 piv[128], uint8_t has[128], u128 v) {
    while (u128_nz(v)) {
        int p = u128_ctz(v);
        if (has[p]) v = u128_xor(v, piv[p]);
        else { has[p] = 1; piv[p] = v; return 1; }
    }
    return 0;
}
static int piv_null(const u128 piv_in[128], const uint8_t has[128], int N, u128 out[128]) {
    u128 rp[128]; memcpy(rp, piv_in, (size_t)N << 4);
    for (int p = N - 1; p >= 0; p--) if (has[p])
        for (int q = 0; q < p; q++) if (has[q] && u128_get(rp[q], p)) rp[q] = u128_xor(rp[q], rp[p]);
    int d = 0;
    for (int c = 0; c < N; c++) {
        if (has[c]) continue;
        u128 v = u128_bit(c);
        for (int p = 0; p < c; p++) if (has[p] && u128_get(rp[p], c)) v = u128_xor(v, u128_bit(p));
        out[d++] = v;
    }
    return d;
}

static int build_k0_frozen(int N) {
    memset(g_K0_has, 0, sizeof(g_K0_has));
    int rk = 0;
    for (int r = 0; r < N_FROZ_ROWS; r++) {
        int y = FROZ_ROWS[r].y, z = FROZ_ROWS[r].z, by = mul5(y);
        u128 b1f[5] = {{0,0},{0,0},{0,0},{0,0},{0,0}};
        for (int x = 0; x < 5; x++) {
            int ln = x + by;
            for (int k = 0; k < N; k++) if ((g_V_dB1[k][ln] >> z) & 1ULL) {
                if (k < 64) b1f[x].lo |= 1ULL << k; else b1f[x].hi |= 1ULL << (k - 64);
            }
        }
        uint32_t h1_ok = FROZ_ROWS[r].h1_ok;
        if (h1_ok) {
            int bh1 = -1, fz = 0; uint32_t hm = h1_ok;
            while (hm) {
                int h = ctz32(hm); hm &= hm - 1u;
                u128 fv = {0, 0}; for (int x = 0; x < 5; x++) if ((h >> x) & 1) fv = u128_xor(fv, b1f[x]);
                u128 tv = fv; while (u128_nz(tv)) { int p = u128_ctz(tv); if (g_K0_has[p]) tv = u128_xor(tv, g_K0_piv[p]); else break; }
                if (!u128_nz(tv)) { fz = 1; bh1 = h; break; }
                if (bh1 < 0) bh1 = h;
            }
            if (!fz && bh1 >= 0) {
                u128 fv = {0, 0}; for (int x = 0; x < 5; x++) if ((bh1 >> x) & 1) fv = u128_xor(fv, b1f[x]);
                rk += piv_add(g_K0_piv, g_K0_has, fv);
            }
            continue;
        }
        int ba = 99, h1b = -1, h2b = -1;
        for (int w = 0; w < 3 && ba > 0; w++) {
            uint64_t hm = FROZ_ROWS[r].h2[w];
            while (hm && ba > 0) {
                int pi = (w << 6) + ctz64(hm); hm &= hm - 1ULL;
                int h1 = H2_PAIR[pi][0], h2v = H2_PAIR[pi][1];
                u128 f1 = {0,0}, f2 = {0,0};
                for (int x = 0; x < 5; x++) { if ((h1>>x)&1) f1 = u128_xor(f1, b1f[x]); if ((h2v>>x)&1) f2 = u128_xor(f2, b1f[x]); }
                int add = 0, p1 = -1; u128 t1 = f1;
                while (u128_nz(t1)) { int p = u128_ctz(t1); if (g_K0_has[p]) t1 = u128_xor(t1, g_K0_piv[p]); else { p1 = p; add++; break; } }
                u128 t2 = f2;
                while (u128_nz(t2)) { int p = u128_ctz(t2); if (g_K0_has[p]) t2 = u128_xor(t2, g_K0_piv[p]); else if (p == p1) t2 = u128_xor(t2, t1); else { add++; break; } }
                if (add < ba) { ba = add; h1b = h1; h2b = h2v; }
            }
        }
        if (h1b >= 0) {
            u128 f1 = {0,0}, f2 = {0,0};
            for (int x = 0; x < 5; x++) { if ((h1b>>x)&1) f1 = u128_xor(f1, b1f[x]); if ((h2b>>x)&1) f2 = u128_xor(f2, b1f[x]); }
            rk += piv_add(g_K0_piv, g_K0_has, f1);
            rk += piv_add(g_K0_piv, g_K0_has, f2);
        }
    }
    g_wops_c += 780000ULL;
    return N - rk;
}

static uint32_t eval_r2_from_b1(const uint64_t B1[25]) {
    uint64_t A2[25], B2[25];
    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        uint64_t t0=B1[b], t1=B1[b+1], t2=B1[b+2], t3=B1[b+3], t4=B1[b+4];
        A2[b]  =t0^((~t1)&t2); A2[b+1]=t1^((~t2)&t3); A2[b+2]=t2^((~t3)&t4);
        A2[b+3]=t3^((~t4)&t0); A2[b+4]=t4^((~t0)&t1);
    }
    A2[0] ^= RC[1];
    apply_L(A2, B2);
    uint32_t res = 0;
    for (int e = 0; e < 24; e++) {
        int y = R2_EQS[e].y, z = R2_EQS[e].z, m5 = R2_EQS[e].m5, bit = R2_EQS[e].r, by = mul5(y);
        for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) bit ^= (int)((B2[x + by] >> z) & 1ULL);
        if (bit & 1) res |= 1u << e;
    }
    return res;
}

static int dickson_max_iso(int d, const uint32_t A[32], uint32_t out_iso[32]) {
    uint32_t basis[32]; for (int i = 0; i < d; i++) basis[i] = 1u << i;
    int nb = d, n_iso = 0;
    while (nb > 0) {
        int pi = -1, pj = -1;
        for (int i = 0; i < nb && pi < 0; i++) {
            uint32_t ri = 0, bm = basis[i];
            while (bm) { int b = ctz32(bm); bm &= bm - 1u; ri ^= A[b]; }
            for (int j = i + 1; j < nb; j++) if (par32(ri & basis[j])) { pi = i; pj = j; break; }
        }
        if (pi < 0) { for (int i = 0; i < nb; i++) out_iso[n_iso++] = basis[i]; break; }
        uint32_t u = basis[pi], v = basis[pj];
        out_iso[n_iso++] = u;
        uint32_t ru = 0, rv = 0, m = u;
        while (m) { int b = ctz32(m); m &= m - 1u; ru ^= A[b]; }
        m = v; while (m) { int b = ctz32(m); m &= m - 1u; rv ^= A[b]; }
        int nnb = 0;
        for (int i = 0; i < nb; i++) {
            if (i == pi || i == pj) continue;
            uint32_t w = basis[i];
            if (par32(ru & w)) w ^= v;
            if (par32(rv & w)) w ^= u;
            basis[nnb++] = w;
        }
        nb = nnb;
    }
    return n_iso;
}

/* Pure 7-primitive 64-bit SWAR 8x8 bit-matrix transpose (zero mul/ctz/popcnt) */
static inline uint64_t transpose8x8(uint64_t x) {
    uint64_t t;
    t = (x ^ (x >> 7)) & 0x00AA00AA00AA00AAULL;  x = x ^ t ^ (t << 7);
    t = (x ^ (x >> 14)) & 0x0000CCCC0000CCCCULL; x = x ^ t ^ (t << 14);
    t = (x ^ (x >> 28)) & 0x00000000F0F0F0F0ULL; x = x ^ t ^ (t << 28);
    return x;
}

/* Pack 25 uint64 lanes into 7 u256 words (helper for direct dB1_W kernel) */
static inline void pack25_to_u256(const uint64_t src[25], u256 dst[7]) {
    for (int g = 0; g < 6; g++) {
        int b = g << 2;
        dst[g].w[0] = src[b]; dst[g].w[1] = src[b+1]; dst[g].w[2] = src[b+2]; dst[g].w[3] = src[b+3];
    }
    dst[6].w[0] = src[24]; dst[6].w[1] = 0ULL; dst[6].w[2] = 0ULL; dst[6].w[3] = 0ULL;
}

/* Final scalar digest check ONLY for rare 4-way R4-CAN_COLLIDE survivors (~1 in 2^14 R2 hits!) */
static int verify_r4_survivor(
    const uint64_t M_out[25], uint64_t s9_shift,
    const uint64_t Yin_K0[20], const uint64_t Up_K0[32],
    uint32_t y_mask, uint32_t u0, uint32_t w_bits, const uint32_t W_vec[22],
    const uint64_t B3[25], const uint64_t M1[25], const uint64_t ST1[25],
    uint8_t msgA[271], uint8_t msgB[271], uint8_t dig[32])
{
    g_wops_ev += 1800ULL;
    uint64_t A4a[25], A4d[25], B4a[25], B4d[25];
    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        uint64_t a0=B3[b], a1=B3[b+1], a2=B3[b+2], a3=B3[b+3], a4=B3[b+4];
        uint64_t b0=a0^CORE_B3[b], b1=a1^CORE_B3[b+1], b2=a2^CORE_B3[b+2], b3=a3^CORE_B3[b+3], b4=a4^CORE_B3[b+4];
        A4a[b]=a0^((~a1)&a2); A4a[b+1]=a1^((~a2)&a3); A4a[b+2]=a2^((~a3)&a4); A4a[b+3]=a3^((~a4)&a0); A4a[b+4]=a4^((~a0)&a1);
        A4d[b]  =A4a[b]  ^(b0^((~b1)&b2)); A4d[b+1]=A4a[b+1]^(b1^((~b2)&b3)); A4d[b+2]=A4a[b+2]^(b2^((~b3)&b4));
        A4d[b+3]=A4a[b+3]^(b3^((~b4)&b0)); A4d[b+4]=A4a[b+4]^(b4^((~b0)&b1));
    }
    A4a[0] ^= RC[3];
    apply_L(A4a, B4a); apply_L(A4d, B4d);
    uint64_t a0=B4a[0], a1=B4a[1], a2=B4a[2], a3=B4a[3], a4=B4a[4];
    uint64_t b0=a0^B4d[0], b1=a1^B4d[1], b2=a2^B4d[2], b3=a3^B4d[3], b4=a4^B4d[4];
    uint64_t d0 = (a0^((~a1)&a2)) ^ (b0^((~b1)&b2));
    uint64_t d1 = (a1^((~a2)&a3)) ^ (b1^((~b2)&b3));
    uint64_t d2 = (a2^((~a3)&a4)) ^ (b2^((~b3)&b4));
    uint64_t d3 = (a3^((~a4)&a0)) ^ (b3^((~b4)&b0));
    if ((d0 | d1 | d2 | d3) != 0ULL) return 0;

    /* Lazy w->u->k0_mask->M_w reconstruction & 2x full 5-round SHA3-256 verification */
    g_wops_ev += 9500ULL;
    uint32_t u = u0, wm = w_bits;
    while (wm) { int a = ctz32(wm); wm &= wm - 1u; u ^= W_vec[a]; }
    uint64_t k0m = s9_shift;
    uint32_t ym = y_mask; while (ym) { int j = ctz32(ym); ym &= ym - 1u; k0m ^= Yin_K0[j]; }
    uint32_t um = u; while (um) { int a = ctz32(um); um &= um - 1u; k0m ^= Up_K0[a]; }
    uint64_t M_w[17];
    for (int l = 0; l < 17; l++) M_w[l] = M_out[l];
    while (k0m) { int b = ctz64(k0m); k0m &= k0m - 1ULL; for (int l = 0; l < 17; l++) M_w[l] ^= G.es.dM_K0[b][l]; }
    for (int l = 0; l < 17; l++) {
        uint64_t v = M1[l]; int b0i = l << 3;
        for (int b = 0; b < 8; b++) { msgA[b0i + b] = (uint8_t)(v >> (b << 3)); msgB[b0i + b] = (uint8_t)(v >> (b << 3)); }
    }
    uint8_t b2a[136], b2b[136];
    for (int l = 0; l < 17; l++) {
        uint64_t va = M_w[l] ^ ST1[l], vb = (M_w[l] ^ g_V_DM[l]) ^ ST1[l]; int b0i = l << 3;
        for (int b = 0; b < 8; b++) { b2a[b0i + b] = (uint8_t)(va >> (b << 3)); b2b[b0i + b] = (uint8_t)(vb >> (b << 3)); }
    }
    if (b2a[135] != 0x86u || b2b[135] != 0x86u) return 0;
    memcpy(msgA + 136, b2a, 135); memcpy(msgB + 136, b2b, 135);
    if (memcmp(msgA, msgB, 271) == 0) return 0;
    uint8_t da[32], db[32];
    sha3_256_r5_271(msgA, da); sha3_256_r5_271(msgB, db);
    if (memcmp(da, db, 32) != 0) return 0;
    memcpy(dig, da, 32);
    return 1;
}

/* Literal 16-register 4-way 256-bit R2-hit batch filter reading packed 7-word slots via pack4_7w (1,638 ops -> charge 1,650!) */
static int flush_r2_batch4(
    const uint64_t M_out[25], uint64_t s9_shift,
    const uint64_t Yin_K0[20], const uint64_t Up_K0[32],
    const uint32_t buf_ym[4], const uint32_t buf_u0[4], const uint32_t buf_w[4],
    const uint32_t buf_W[4][22], const u256 buf_B1_w[4][7], int cnt,
    const uint64_t M1[25], const uint64_t ST1[25],
    uint8_t msgA[271], uint8_t msgB[271], uint8_t dig[32],
    uint64_t *r2_hits_cnt)
{
    if (cnt <= 0) return 0;
    *r2_hits_cnt += (uint64_t)cnt;
    g_wops_ev += 1650ULL; /* audited 1,638 literal strict 16-reg flat-1D WordRAM256 ops (direct pack4_7w + 2r + CAN_COLLIDE_R4!) */

    /* Literal pack4_7w: transpose 4 slots x 7 packed 256-bit words directly into 25 4-way lanes (zero 25-lane unpack!) */
    u256 st[25], tmp[25], A4d[25];
    for (int g = 0; g < 6; g++) {
        int b = g << 2;
        for (int c = 0; c < 4; c++) {
            for (int k = 0; k < 4; k++) st[b + c].w[k] = buf_B1_w[(k < cnt) ? k : 0][g].w[c];
        }
    }
    for (int k = 0; k < 4; k++) st[24].w[k] = buf_B1_w[(k < cnt) ? k : 0][6].w[0];
    chi_iota_4way(st, tmp, 1);
    apply_L_4way(tmp, st);
    chi_iota_4way(st, tmp, 2);
    apply_L_4way(tmp, st);

    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        u256 a[5], c[5];
        for (int x = 0; x < 5; x++) { a[x] = st[b + x]; c[x] = u256_xor(a[x], CORE_B3_4W[b + x]); }
        for (int x = 0; x < 5; x++) {
            int x1 = MOD5[x+1], x2 = MOD5[x+2];
            u256 v1 = u256_xor(a[x], u256_and(u256_not(a[x1]), a[x2]));
            u256 v2 = u256_xor(c[x], u256_and(u256_not(c[x1]), c[x2]));
            A4d[b + x] = u256_xor(v1, v2);
        }
    }
    u256 C4[5], D4[5], B4d_y0[5];
    for (int x = 0; x < 5; x++)
        C4[x] = u256_xor(u256_xor(u256_xor(A4d[x], A4d[x+5]), u256_xor(A4d[x+10], A4d[x+15])), A4d[x+20]);
    for (int x = 0; x < 5; x++)
        D4[x] = u256_xor(C4[MOD5[x+4]], u256_rol64(C4[MOD5[x+1]], 1));
    for (int x = 0; x < 5; x++) {
        int idx = x + mul5(x);
        B4d_y0[x] = u256_rol64(u256_xor(A4d[idx], D4[x]), RHO[idx]);
    }
    u256 t_any = u256_or(u256_or(B4d_y0[0], B4d_y0[1]), u256_or(B4d_y0[2], B4d_y0[3]));
    u256 bad = u256_or(
        u256_or(u256_and(u256_not(B4d_y0[4]), t_any), u256_and(B4d_y0[0], u256_not(B4d_y0[2]))),
        u256_and(B4d_y0[1], u256_not(B4d_y0[3]))
    );
    for (int k = 0; k < cnt; k++) {
        if (bad.w[k] == 0ULL) {
            uint64_t B3k[25]; for (int l = 0; l < 25; l++) B3k[l] = st[l].w[k];
            if (verify_r4_survivor(M_out, s9_shift, Yin_K0, Up_K0, buf_ym[k], buf_u0[k], buf_w[k], buf_W[k], B3k, M1, ST1, msgA, msgB, dig)) return 1;
        }
    }
    return 0;
}

/* Precomputed scalar y_in rebuild + SWAR transpose wops tables (zero runtime mul, covers dup<=32, dw_use<=22!) */
static const uint16_t YIN_QUAD_WOPS[24] = {
    0, 16, 64, 144, 256, 400, 576, 784, 1024, 1296, 1600, 1936,
    2304, 2704, 3136, 3600, 4096, 4624, 5184, 5776, 6400, 7056, 7744, 8464
};
static inline uint64_t yin_scal_wops(int nr_p, int dup, int dw_use) {
    /* Scalar Gray y_in + pivot solve + P_SUM/PP_SUM + l_w/q_w + SWAR 8x8 transpose (audited via E_AUDIT) */
    uint64_t base = 3200ULL + YIN_QUAD_WOPS[dw_use < 24 ? dw_use : 23];
    uint64_t d = (uint64_t)(dup < 33 ? dup : 32);
    if (nr_p <= 1) base += (d << 7) + (d << 6);                   /* 192 * dup */
    else if (nr_p == 2) base += (d << 8) + (d << 5);              /* 288 * dup */
    else if (nr_p == 3) base += (d << 8) + (d << 7) + (d << 6);   /* 448 * dup */
    else base += (d << 9) + (d << 7) + (d << 6);                  /* 704 * dup */
    return base;
}
static inline uint64_t yin_total_wops(int nr_p, int dup, int dw_use, int e_fast, int d_blk) {
    /* Scalar rebuild+SWAR + Equation-major LUT4+LUT_XX init256 (60*ef*(db+1), audited all db=1..14, max 11,244<=12,600!) +
     * Direct 256-bit build_dB1_W (400 + 36*(1<<nr_p) + 48*dw_use, audited max 1,974<=2,032!) */
    uint64_t scal = yin_scal_wops(nr_p, dup, dw_use);
    uint64_t ef = (uint64_t)e_fast;
    uint64_t e60 = (ef << 6) - (ef << 2);                /* 60 * ef */
    uint64_t init256 = e60;                              /* 60 * ef * (d_blk + 1) */
    for (int b = 0; b < d_blk; b++) init256 += e60;
    uint64_t b1_build = 400ULL + (36ULL << (nr_p < 5 ? nr_p : 4)) + ((uint64_t)dw_use << 5) + ((uint64_t)dw_use << 4);
    return scal + init256 + b1_build;
}
static inline uint64_t bg8_step_wops(int e_fast) {
    /* Strict 16-reg rolled B=8 equation-outer Blocked Gray FES incl. base_s=768 ctz16 + tree AND:
     * audited max 96.0 / 104.0 / 112.0 / 120.0 -> charge 96 / 104 / 112 / 120 ops/step! */
    if (e_fast <= 11) return 96ULL;
    if (e_fast == 12) return 104ULL;
    if (e_fast == 13) return 112ULL;
    return 120ULL;
}

static uint64_t est_e_cost_int(int m, int k, int dw, int dy_c) {
    int db = dw - 8; if (db > 14) db = 14;
    int duse = 8 + db, ef = 24 - m;
    uint64_t ws = bg8_step_wops(ef);
    uint64_t wy = yin_total_wops(k, dw + k, duse, ef, db);
    uint64_t wy_per = wy >> db;
    int shift_s9 = db + (dy_c < 18 ? dy_c : 18);
    uint64_t s9_amort = (shift_s9 < 24) ? (560000ULL >> shift_s9) : 0ULL;
    uint64_t per_step = ws + wy_per + s9_amort;
    return ((per_step << (16 - m)) + 850ULL) << 4;
}

/* Stage E: Invariant-K0 Nested S_9 + Dickson +1 + EqMajor LUT_XX + B=8 FES + Direct dB1_W */
static __attribute__((noinline)) int stage_e_solve(
    const uint64_t M1[25], const uint64_t ST1[25],
    uint8_t msgA[271], uint8_t msgB[271], uint8_t dig[32],
    int *out_m, int *out_dw, int *out_d0, uint64_t *out_r2hits, uint64_t *out_steps, int e_audit_mode)
{
    int N = g_V_dim;
    *out_m = 0; *out_dw = 0; *out_d0 = 0; *out_r2hits = 0; *out_steps = 0;

    if (!cap_allows(8000000ULL)) return 0;
    u128 K0[128];
    int d0 = piv_null(g_K0_piv, g_K0_has, N, K0);
    *out_d0 = d0;
    if (d0 <= 12 || d0 > 62) { g_wops_es += 120000ULL; return 0; }

    int y_out_idx[12], n_yout = 0;
    for (int p = 0; p < N && n_yout < 8; p++) if (g_K0_has[p]) y_out_idx[n_yout++] = p;

    for (int i = 0; i < d0; i++) {
        memset(G.es.dM_K0[i], 0, 17 * 8); memset(G.es.dB1_K0[i], 0, 200);
        uint64_t lo = K0[i].lo, hi = K0[i].hi;
        while (lo) { int k = ctz64(lo); lo &= lo - 1ULL; for (int l = 0; l < 17; l++) G.es.dM_K0[i][l] ^= g_V_bas[k][l]; for (int l = 0; l < 25; l++) G.es.dB1_K0[i][l] ^= g_V_dB1[k][l]; }
        while (hi) { int k = 64 + ctz64(hi); hi &= hi - 1ULL; for (int l = 0; l < 17; l++) G.es.dM_K0[i][l] ^= g_V_bas[k][l]; for (int l = 0; l < 25; l++) G.es.dB1_K0[i][l] ^= g_V_dB1[k][l]; }
    }
    uint64_t A1_V0[25], B1_V0[25]; keccak_p(g_V_M0, A1_V0, 1); apply_L(A1_V0, B1_V0);

    /* Once-per-seed invariant K_0 precomputation with sparse R2_EQ_L lane lists */
    memset(G.es.Q_K0, 0, sizeof(G.es.Q_K0));
    for (int i = 0; i < d0; i++) for (int j = i + 1; j < d0; j++) {
        uint64_t dA2[25];
        for (int y = 0; y < 5; y++) {
            int b = mul5(y);
            dA2[b]   = (G.es.dB1_K0[i][b+1]&G.es.dB1_K0[j][b+2]) ^ (G.es.dB1_K0[j][b+1]&G.es.dB1_K0[i][b+2]);
            dA2[b+1] = (G.es.dB1_K0[i][b+2]&G.es.dB1_K0[j][b+3]) ^ (G.es.dB1_K0[j][b+2]&G.es.dB1_K0[i][b+3]);
            dA2[b+2] = (G.es.dB1_K0[i][b+3]&G.es.dB1_K0[j][b+4]) ^ (G.es.dB1_K0[j][b+3]&G.es.dB1_K0[i][b+4]);
            dA2[b+3] = (G.es.dB1_K0[i][b+4]&G.es.dB1_K0[j][b])   ^ (G.es.dB1_K0[j][b+4]&G.es.dB1_K0[i][b]);
            dA2[b+4] = (G.es.dB1_K0[i][b]  &G.es.dB1_K0[j][b+1]) ^ (G.es.dB1_K0[j][b]  &G.es.dB1_K0[i][b+1]);
        }
        for (int ri = 0; ri < 15; ri++) {
            int e = E_REM_LIST[ri], nl = R2_EQ_NL[e]; uint64_t acc = 0;
            for (int k = 0; k < nl; k++) { int l = R2_EQ_L[e][k]; acc ^= dA2[l] & R2_EQ_A2[e][l]; }
            if (par64(acc)) { G.es.Q_K0[ri][i] |= 1ULL << j; G.es.Q_K0[ri][j] |= 1ULL << i; }
        }
    }
    uint32_t r2_out = eval_r2_from_b1(B1_V0);
    uint32_t lin_K0[64], lin_OUT[12], CROSS_OUT_K0[12][64], Q_OUT[12][12];
    for (int i = 0; i < d0; i++) {
        uint64_t B1t[25]; for (int l = 0; l < 25; l++) B1t[l] = B1_V0[l] ^ G.es.dB1_K0[i][l];
        lin_K0[i] = eval_r2_from_b1(B1t) ^ r2_out;
    }
    for (int ob = 0; ob < n_yout; ob++) {
        int vk = y_out_idx[ob];
        uint64_t B1t[25]; for (int l = 0; l < 25; l++) B1t[l] = B1_V0[l] ^ g_V_dB1[vk][l];
        lin_OUT[ob] = eval_r2_from_b1(B1t) ^ r2_out;
        for (int i = 0; i < d0; i++) {
            uint64_t dA2[25];
            for (int y = 0; y < 5; y++) {
                int b = mul5(y);
                dA2[b]   = (g_V_dB1[vk][b+1]&G.es.dB1_K0[i][b+2]) ^ (G.es.dB1_K0[i][b+1]&g_V_dB1[vk][b+2]);
                dA2[b+1] = (g_V_dB1[vk][b+2]&G.es.dB1_K0[i][b+3]) ^ (G.es.dB1_K0[i][b+2]&g_V_dB1[vk][b+3]);
                dA2[b+2] = (g_V_dB1[vk][b+3]&G.es.dB1_K0[i][b+4]) ^ (G.es.dB1_K0[i][b+3]&g_V_dB1[vk][b+4]);
                dA2[b+3] = (g_V_dB1[vk][b+4]&G.es.dB1_K0[i][b])   ^ (G.es.dB1_K0[i][b+4]&g_V_dB1[vk][b]);
                dA2[b+4] = (g_V_dB1[vk][b]  &G.es.dB1_K0[i][b+1]) ^ (G.es.dB1_K0[i][b]  &g_V_dB1[vk][b+1]);
            }
            uint32_t m24 = 0;
            for (int e = 0; e < 24; e++) {
                int nl = R2_EQ_NL[e]; uint64_t acc = 0;
                for (int k = 0; k < nl; k++) { int l = R2_EQ_L[e][k]; acc ^= dA2[l] & R2_EQ_A2[e][l]; }
                if (par64(acc)) m24 |= 1u << e;
            }
            CROSS_OUT_K0[ob][i] = m24;
        }
        Q_OUT[ob][ob] = 0;
        for (int ob2 = ob + 1; ob2 < n_yout; ob2++) {
            int vk2 = y_out_idx[ob2]; uint64_t dA2[25];
            for (int y = 0; y < 5; y++) {
                int b = mul5(y);
                dA2[b]   = (g_V_dB1[vk][b+1]&g_V_dB1[vk2][b+2]) ^ (g_V_dB1[vk2][b+1]&g_V_dB1[vk][b+2]);
                dA2[b+1] = (g_V_dB1[vk][b+2]&g_V_dB1[vk2][b+3]) ^ (g_V_dB1[vk2][b+2]&g_V_dB1[vk][b+3]);
                dA2[b+2] = (g_V_dB1[vk][b+3]&g_V_dB1[vk2][b+4]) ^ (g_V_dB1[vk2][b+3]&g_V_dB1[vk][b+4]);
                dA2[b+3] = (g_V_dB1[vk][b+4]&g_V_dB1[vk2][b])   ^ (g_V_dB1[vk2][b+4]&g_V_dB1[vk][b]);
                dA2[b+4] = (g_V_dB1[vk][b]  &g_V_dB1[vk2][b+1]) ^ (g_V_dB1[vk2][b]  &g_V_dB1[vk][b+1]);
            }
            uint32_t m24 = 0;
            for (int e = 0; e < 24; e++) {
                int nl = R2_EQ_NL[e]; uint64_t acc = 0;
                for (int k = 0; k < nl; k++) { int l = R2_EQ_L[e][k]; acc ^= dA2[l] & R2_EQ_A2[e][l]; }
                if (par64(acc)) m24 |= 1u << e;
            }
            Q_OUT[ob][ob2] = Q_OUT[ob2][ob] = m24;
        }
    }
    int eq_to_ri[24]; for (int e = 0; e < 24; e++) eq_to_ri[e] = -1;
    for (int ri = 0; ri < 15; ri++) eq_to_ri[E_REM_LIST[ri]] = ri;

    for (int ci = 0; ci < N_EXT_CANDS; ci++) {
        int k = EXT_CAND_K[ci]; if (k < 1 || k > 3) { G.es.dum_cand[ci] = 0; continue; }
        uint64_t hp[64]; memset(hp, 0, sizeof(hp)); uint8_t hh[64]; memset(hh, 0, sizeof(hh));
        for (int r = 0; r < N_EXT_ROWS[ci]; r++) {
            int y = EXT_ROWS[ci][r].y, z = EXT_ROWS[ci][r].z, by = mul5(y);
            uint64_t b1f[5]; memset(b1f, 0, sizeof(b1f));
            for (int x = 0; x < 5; x++) { int ln = x + by; for (int i = 0; i < d0; i++) if ((G.es.dB1_K0[i][ln] >> z) & 1ULL) b1f[x] |= 1ULL << i; }
            uint32_t h1_ok = EXT_ROWS[ci][r].h1_ok;
            if (h1_ok) {
                int bh1 = -1, fz = 0; uint32_t hm = h1_ok;
                while (hm) {
                    int h = ctz32(hm); hm &= hm - 1u;
                    uint64_t fv = 0; for (int x = 0; x < 5; x++) if ((h >> x) & 1) fv ^= b1f[x];
                    uint64_t tv = fv; while (tv) { int p = ctz64(tv); if (hh[p]) tv ^= hp[p]; else break; }
                    if (!tv) { fz = 1; bh1 = h; break; }
                    if (bh1 < 0) bh1 = h;
                }
                if (!fz && bh1 >= 0) { uint64_t fv = 0; for (int x = 0; x < 5; x++) if ((bh1 >> x) & 1) fv ^= b1f[x]; while (fv) { int p = ctz64(fv); if (hh[p]) fv ^= hp[p]; else { hh[p] = 1; hp[p] = fv; break; } } }
                continue;
            }
            int ba = 99, h1b = -1, h2b = -1;
            for (int w = 0; w < 3 && ba > 0; w++) {
                uint64_t hm = EXT_ROWS[ci][r].h2[w];
                while (hm && ba > 0) {
                    int pi = (w << 6) + ctz64(hm); hm &= hm - 1ULL;
                    int h1 = H2_PAIR[pi][0], h2v = H2_PAIR[pi][1];
                    uint64_t f1 = 0, f2 = 0; for (int x = 0; x < 5; x++) { if ((h1>>x)&1) f1^=b1f[x]; if ((h2v>>x)&1) f2^=b1f[x]; }
                    int add = 0, p1 = -1; uint64_t t1 = f1; while (t1) { int p = ctz64(t1); if (hh[p]) t1 ^= hp[p]; else { p1 = p; add++; break; } }
                    uint64_t t2 = f2; while (t2) { int p = ctz64(t2); if (hh[p]) t2 ^= hp[p]; else if (p == p1) t2 ^= t1; else { add++; break; } }
                    if (add < ba) { ba = add; h1b = h1; h2b = h2v; }
                }
            }
            if (h1b >= 0) {
                uint64_t f1 = 0, f2 = 0; for (int x = 0; x < 5; x++) { if ((h1b>>x)&1) f1^=b1f[x]; if ((h2b>>x)&1) f2^=b1f[x]; }
                while (f1) { int p = ctz64(f1); if (hh[p]) f1 ^= hp[p]; else { hh[p] = 1; hp[p] = f1; break; } }
                while (f2) { int p = ctz64(f2); if (hh[p]) f2 ^= hp[p]; else { hh[p] = 1; hp[p] = f2; break; } }
            }
        }
        for (int p = d0 - 1; p >= 0; p--) if (hh[p]) for (int q = 0; q < p; q++) if (hh[q] && ((hp[q] >> p) & 1ULL)) hp[q] ^= hp[p];
        int dum = 0;
        for (int c = 0; c < d0; c++) {
            if (hh[c]) continue;
            uint64_t v = 1ULL << c; for (int p = 0; p < c; p++) if (hh[p] && ((hp[p] >> c) & 1ULL)) v |= 1ULL << p;
            G.es.Um_cand[ci][dum++] = v;
        }
        uint64_t upiv[64], epiv[64]; memset(upiv, 0, sizeof(upiv)); memset(epiv, 0, sizeof(epiv)); uint8_t hup[64], hep[64]; memset(hup, 0, sizeof(hup)); memset(hep, 0, sizeof(hep));
        for (int i = 0; i < dum; i++) {
            uint64_t tv = G.es.Um_cand[ci][i]; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; break; } }
            for (int j = 0; j < k; j++) {
                int ri = eq_to_ri[EXT_CAND_E[ci][j]]; uint64_t rm = 0, mm = G.es.Um_cand[ci][i];
                while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                while (rm) { int p = ctz64(rm); if (hep[p]) rm ^= epiv[p]; else { hep[p] = 1; epiv[p] = rm; break; } }
            }
        }
        for (;;) {
            uint64_t ep2[64]; memcpy(ep2, epiv, (size_t)d0 << 3);
            for (int p = d0 - 1; p >= 0; p--) if (hep[p]) for (int q = 0; q < p; q++) if (hep[q] && ((ep2[q] >> p) & 1ULL)) ep2[q] ^= ep2[p];
            uint64_t bv = 0; int ba = 999;
            for (int c = 0; c < d0; c++) {
                if (hep[c]) continue;
                uint64_t cv = 1ULL << c; for (int p = 0; p < c; p++) if (hep[p] && ((ep2[p] >> c) & 1ULL)) cv |= 1ULL << p;
                uint64_t tv = cv; int ind = 0; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { ind = 1; break; } }
                if (!ind) continue;
                uint8_t undo[8]; int nu = 0, add = 0;
                for (int j = 0; j < k && add < ba; j++) {
                    int ri = eq_to_ri[EXT_CAND_E[ci][j]]; uint64_t rm = 0, mm = cv;
                    while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                    while (rm) { int p = ctz64(rm); if (hep[p]) rm ^= epiv[p]; else { hep[p] = 1; epiv[p] = rm; undo[nu++] = (uint8_t)p; add++; break; } }
                }
                for (int t = 0; t < nu; t++) hep[undo[t]] = 0;
                if (add < ba) { ba = add; bv = cv; if (add == 0) break; }
            }
            if (!bv) break;
            uint64_t tv = bv; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; break; } }
            G.es.Um_cand[ci][dum++] = bv;
            for (int j = 0; j < k; j++) {
                int ri = eq_to_ri[EXT_CAND_E[ci][j]]; uint64_t rm = 0, mm = bv;
                while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                while (rm) { int p = ctz64(rm); if (hep[p]) rm ^= epiv[p]; else { hep[p] = 1; epiv[p] = rm; break; } }
            }
        }
        G.es.dum_cand[ci] = dum;
    }
    g_wops_es += 4800000ULL;

    int win_ci = -1, win_use_dickson = 0, win_q_ready = 0;
    uint16_t win_dick_mask = 0;
    uint16_t F_mask[15]; memset(F_mask, 0, sizeof(F_mask));
    uint64_t Q_dick_comb[64]; memset(Q_dick_comb, 0, sizeof(Q_dick_comb));
    uint64_t M_out[25], B1_out[25];
    memcpy(M_out, g_V_M0, 200); memcpy(B1_out, B1_V0, 200);
    int max_outer = 1 << n_yout;
    uint32_t prev_og = 0;

    /* Direct packed 7-word 4-way R2-hit buffer + current ostep state for lazy M_w recon on rare R4 survivor */
    u256 r2_buf_B1_w[4][7];
    uint32_t r2_buf_ym[4], r2_buf_u0[4], r2_buf_w[4], r2_buf_W[4][22]; memset(r2_buf_ym, 0, sizeof(r2_buf_ym)); memset(r2_buf_u0, 0, sizeof(r2_buf_u0)); memset(r2_buf_w, 0, sizeof(r2_buf_w));
    int r2_buf_cnt = 0;
    uint64_t cur_s9_shift = 0, cur_Yin_K0[20], cur_Up_K0[32]; memset(cur_Yin_K0, 0, sizeof(cur_Yin_K0)); memset(cur_Up_K0, 0, sizeof(cur_Up_K0));

    for (int ostep = 0; ostep < max_outer; ostep++) {
        if (!cap_allows(win_ci < 0 ? 2800000ULL : 650000ULL)) break;
        if (ostep > 0) {
            uint32_t og = (uint32_t)(ostep ^ (ostep >> 1));
            int ob = ctz32(og ^ prev_og);
            r2_out ^= lin_OUT[ob];
            uint32_t pm = prev_og;
            while (pm) { int j2 = ctz32(pm); pm &= pm - 1u; r2_out ^= Q_OUT[ob][j2]; }
            prev_og = og;
            for (int i = 0; i < d0; i++) lin_K0[i] ^= CROSS_OUT_K0[ob][i];
            int vk = y_out_idx[ob];
            for (int l = 0; l < 17; l++) M_out[l] ^= g_V_bas[vk][l];
            for (int l = 0; l < 25; l++) B1_out[l] ^= g_V_dB1[vk][l];
        }

        uint64_t lpiv[64]; memset(lpiv, 0, sizeof(lpiv)); uint8_t lhas[64], lrhs[64]; memset(lhas, 0, sizeof(lhas)); memset(lrhs, 0, sizeof(lrhs));
        int ok9 = 1;
        for (int fi = 0; fi < 9; fi++) {
            int e = E_FROZEN_LIST[fi]; uint64_t row = 0; int rhs = (int)((r2_out >> e) & 1u);
            for (int i = 0; i < d0; i++) if ((lin_K0[i] >> e) & 1u) row |= 1ULL << i;
            while (row) { int p = ctz64(row); if (lhas[p]) { row ^= lpiv[p]; rhs ^= lrhs[p]; } else { lhas[p] = 1; lpiv[p] = row; lrhs[p] = (uint8_t)rhs; break; } }
            if (!row && rhs) { ok9 = 0; break; }
        }
        if (!ok9) { g_wops_es += 12000ULL; continue; }
        for (int p = d0 - 1; p >= 0; p--) if (lhas[p])
            for (int q = 0; q < p; q++) if (lhas[q] && ((lpiv[q] >> p) & 1ULL)) { lpiv[q] ^= lpiv[p]; lrhs[q] ^= lrhs[p]; }

        uint64_t s9_shift = 0;
        for (int p = 0; p < d0; p++) if (lhas[p] && lrhs[p]) s9_shift |= 1ULL << p;
        uint64_t S9_vec[64]; int d9 = 0;
        for (int fc = 0; fc < d0; fc++) {
            if (lhas[fc]) continue;
            uint64_t v = 1ULL << fc;
            for (int p = 0; p < fc; p++) if (lhas[p] && ((lpiv[p] >> fc) & 1ULL)) v |= 1ULL << p;
            S9_vec[d9++] = v;
        }
        if (d9 < 12) { g_wops_es += 45000ULL; continue; }

        uint64_t froz_row[9];
        for (int fi = 0; fi < 9; fi++) {
            int e = E_FROZEN_LIST[fi]; uint64_t rw = 0;
            for (int i = 0; i < d0; i++) if ((lin_K0[i] >> e) & 1u) rw |= 1ULL << i;
            froz_row[fi] = rw;
        }

        uint64_t best_cost = ~0ULL;
        int best_k = 0, best_dup = 0, best_ci_now = -1, best_dick_now = 0;
        uint16_t best_dick_mask_now = 0;
        uint64_t best_Up_K0[32]; uint16_t best_lin_mask[4]; memset(best_lin_mask, 0, sizeof(best_lin_mask));

        int ci_lo = (win_ci >= 0) ? win_ci : 0;
        int ci_hi = (win_ci >= 0) ? (win_ci + 1) : N_EXT_CANDS;

        for (int ci = ci_lo; ci < ci_hi; ci++) {
            int k = EXT_CAND_K[ci], dum = G.es.dum_cand[ci];
            if (k < 1 || k > 3 || dum <= 9) continue;
            uint64_t fp[64]; memset(fp, 0, sizeof(fp)); uint8_t fh[64]; memset(fh, 0, sizeof(fh));
            for (int fi = 0; fi < 9; fi++) {
                uint64_t row = 0, fr = froz_row[fi];
                for (int i = 0; i < dum; i++) if (par64(G.es.Um_cand[ci][i] & fr)) row |= 1ULL << i;
                while (row) { int p = ctz64(row); if (fh[p]) row ^= fp[p]; else { fh[p] = 1; fp[p] = row; break; } }
            }
            for (int p = dum - 1; p >= 0; p--) if (fh[p]) for (int q = 0; q < p; q++) if (fh[q] && ((fp[q] >> p) & 1ULL)) fp[q] ^= fp[p];
            uint64_t Up_K0[48]; int dup = 0;
            for (int c = 0; c < dum && dup < 32; c++) {
                if (fh[c]) continue;
                uint64_t vk0 = G.es.Um_cand[ci][c];
                for (int p = 0; p < c; p++) if (fh[p] && ((fp[p] >> c) & 1ULL)) vk0 ^= G.es.Um_cand[ci][p];
                Up_K0[dup++] = vk0;
            }
            int dw = dup - k, m = 9 + k;
            if (dw >= 9 && (win_ci < 0 || !win_use_dickson)) {
                uint64_t cost = est_e_cost_int(m, k, dw, d9 - dup);
                if (cost < best_cost) {
                    best_cost = cost; best_k = k; best_dup = dup; best_ci_now = ci; best_dick_now = 0;
                    memcpy(best_Up_K0, Up_K0, (size_t)dup << 3);
                    for (int j = 0; j < k; j++) best_lin_mask[j] = (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                }
            }
            if ((k == 1 || k == 2 || k == 3) && dup >= 14 && (win_ci < 0 || win_use_dickson)) {
                if (win_ci >= 0 && win_use_dickson) {
                    uint32_t Ad[32];
                    for (int a = 0; a < dup; a++) {
                        uint64_t rm = 0, mm = Up_K0[a]; while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= Q_dick_comb[b]; }
                        uint32_t rw = 0; for (int b = 0; b < dup; b++) if (par64(rm & Up_K0[b])) rw |= 1u << b;
                        Ad[a] = rw;
                    }
                    uint32_t iso[32]; int niso = dickson_max_iso(dup, Ad, iso);
                    if (niso - (k + 1) >= 9) {
                        best_k = k + 1; best_dup = niso; best_ci_now = ci; best_dick_now = 1; best_dick_mask_now = win_dick_mask;
                        for (int i = 0; i < niso; i++) {
                            uint64_t v = 0; uint32_t mi = iso[i];
                            while (mi) { int b = ctz32(mi); mi &= mi - 1u; v ^= Up_K0[b]; }
                            best_Up_K0[i] = v;
                        }
                        for (int j = 0; j < k; j++) best_lin_mask[j] = (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                        best_lin_mask[k] = win_dick_mask;
                    }
                } else {
                    if (est_e_cost_int(9 + k + 1, k + 1, dup - (k + 1), d9 - dup) >= best_cost) continue;
                    uint16_t used_ri = 0;
                    for (int j = 0; j < k; j++) used_ri |= (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                    uint32_t R[14][32]; int r_ri[14], nr_rem = 0;
                    for (int ri = 0; ri < 15; ri++) {
                        if ((used_ri >> ri) & 1u) continue;
                        r_ri[nr_rem] = ri;
                        for (int a = 0; a < dup; a++) {
                            uint64_t rm = 0, mm = Up_K0[a]; while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                            uint32_t rw = 0; for (int b = 0; b < dup; b++) if (par64(rm & Up_K0[b])) rw |= 1u << b;
                            R[nr_rem][a] = rw;
                        }
                        nr_rem++;
                    }
                    int min_rk = 99, best_a = -1, best_b = -1;
                    for (int a = 0; a < nr_rem; a++) {
                        uint32_t piv[32], ph_m = 0; int rk = 0;
                        for (int r = 0; r < dup; r++) {
                            uint32_t v = R[a][r];
                            while (v) { int p = ctz32(v); if ((ph_m >> p) & 1u) v ^= piv[p]; else { ph_m |= 1u << p; piv[p] = v; rk++; break; } }
                            if (rk >= min_rk - 1) { rk = min_rk; break; }
                        }
                        if (rk < min_rk) { min_rk = rk; best_a = a; best_b = -1; }
                        for (int b = a + 1; b < nr_rem; b++) {
                            uint32_t piv2[32], ph2_m = 0; int rk2 = 0;
                            for (int r = 0; r < dup; r++) {
                                uint32_t v = R[a][r] ^ R[b][r];
                                while (v) { int p = ctz32(v); if ((ph2_m >> p) & 1u) v ^= piv2[p]; else { ph2_m |= 1u << p; piv2[p] = v; rk2++; break; } }
                                if (rk2 >= min_rk - 1) { rk2 = min_rk; break; }
                            }
                            if (rk2 < min_rk) { min_rk = rk2; best_a = a; best_b = b; }
                        }
                    }
                    int kn = k + 1, mn = 9 + kn, dupn = dup - (min_rk >> 1), dwn = dupn - kn;
                    if (dwn >= 9 && best_a >= 0) {
                        uint64_t cost = est_e_cost_int(mn, kn, dwn, d9 - dupn);
                        if (cost < best_cost) {
                            uint32_t Ad[32];
                            for (int r = 0; r < dup; r++) Ad[r] = (best_b < 0) ? R[best_a][r] : (R[best_a][r] ^ R[best_b][r]);
                            uint32_t iso[32]; int niso = dickson_max_iso(dup, Ad, iso);
                            if (niso == dupn) {
                                best_cost = cost; best_k = kn; best_dup = niso; best_ci_now = ci; best_dick_now = 1;
                                best_dick_mask_now = (uint16_t)((1u << r_ri[best_a]) | (best_b >= 0 ? (1u << r_ri[best_b]) : 0u));
                                for (int i = 0; i < niso; i++) {
                                    uint64_t v = 0; uint32_t m_iso = iso[i];
                                    while (m_iso) { int b = ctz32(m_iso); m_iso &= m_iso - 1u; v ^= Up_K0[b]; }
                                    best_Up_K0[i] = v;
                                }
                                for (int j = 0; j < k; j++) best_lin_mask[j] = (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                                best_lin_mask[k] = best_dick_mask_now;
                            }
                        }
                    }
                }
            }
        }
        if (best_k == 0) {
            g_wops_es += (win_ci < 0) ? 2600000ULL : 560000ULL;
            if (e_audit_mode == 1) return 0;
            continue;
        }
        if (win_ci < 0) {
            win_ci = best_ci_now; win_use_dickson = best_dick_now; win_dick_mask = best_dick_mask_now;
            g_wops_es += 2600000ULL;
        } else {
            g_wops_es += 560000ULL;
        }

        int k = best_k, m = 9 + k, dup = best_dup, e_rem = 24 - m;
        if (*out_m == 0) { *out_m = m; *out_dw = dup - k; }

        /* Build invariant F_mask, Q_K0_F, and Q_dick_comb ONCE when win_ci is locked in! */
        if (!win_q_ready) {
            win_q_ready = 1;
            uint16_t bpiv[15]; memset(bpiv, 0, sizeof(bpiv)); uint8_t bhas[15]; memset(bhas, 0, sizeof(bhas));
            for (int j = 0; j < k; j++) { F_mask[j] = best_lin_mask[j]; uint16_t v = F_mask[j]; while (v) { int p = ctz16(v); if (bhas[p]) v ^= bpiv[p]; else { bhas[p] = 1; bpiv[p] = v; break; } } }
            int fcnt = k;
            for (int ri = 0; ri < 15; ri++) { uint16_t v = (uint16_t)(1u << ri), tv = v; while (tv) { int p = ctz16(tv); if (bhas[p]) tv ^= bpiv[p]; else { bhas[p] = 1; bpiv[p] = tv; F_mask[fcnt++] = v; break; } } }
            for (int fi = 0; fi < 15; fi++) {
                memset(G.es.Q_K0_F[fi], 0, (size_t)d0 << 3);
                uint16_t fm = F_mask[fi];
                while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); for (int b = 0; b < d0; b++) G.es.Q_K0_F[fi][b] ^= G.es.Q_K0[ri][b]; }
            }
            for (int a = 0; a < d0; a++) {
                memset(G.es.Q_pair[a], 0, (size_t)d0 << 1);
                for (int fi = 0; fi < 15; fi++) {
                    uint64_t m = G.es.Q_K0_F[fi][a]; uint16_t bit = (uint16_t)(1u << fi);
                    while (m) { int c = ctz64(m); m &= m - 1ULL; G.es.Q_pair[a][c] |= bit; }
                }
            }
            if (win_use_dickson) {
                memset(Q_dick_comb, 0, (size_t)d0 << 3);
                uint16_t dm = win_dick_mask;
                while (dm) { int ri = ctz16(dm); dm &= (uint16_t)(dm - 1u); for (int i = 0; i < d0; i++) Q_dick_comb[i] ^= G.es.Q_K0[ri][i]; }
            }
        }

        uint64_t upiv[64]; memset(upiv, 0, sizeof(upiv)); uint8_t hup[64]; memset(hup, 0, sizeof(hup));
        for (int i = 0; i < dup; i++) { uint64_t tv = best_Up_K0[i]; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; break; } } }
        int dy = 0; uint64_t Yin_K0[20];
        for (int s = 0; s < d9 && dy < 20; s++) {
            uint64_t tv = S9_vec[s]; int ind = 0;
            while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; ind = 1; break; } }
            if (ind) Yin_K0[dy++] = S9_vec[s];
        }
        cur_s9_shift = s9_shift;
        memcpy(cur_Up_K0, best_Up_K0, (size_t)dup << 3);
        memcpy(cur_Yin_K0, Yin_K0, (size_t)dy << 3);

        /* Fast Q_pair[64][64] ostep rebuild (replaces ~18,000 par64 calls with direct 16-bit XORs!) */
        uint16_t lin_K0_F[64];
        uint16_t c_S9_15 = 0;
        {
            uint16_t r2_f = 0;
            for (int fi = 0; fi < 15; fi++) {
                int bit = 0; uint16_t fm = F_mask[fi];
                while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); bit ^= (int)((r2_out >> E_REM_LIST[ri]) & 1u); }
                if (bit) r2_f |= (uint16_t)(1u << fi);
            }
            for (int i = 0; i < d0; i++) {
                uint16_t lv15 = 0; uint32_t lk = lin_K0[i];
                for (int fi = 0; fi < 15; fi++) {
                    int bit = 0; uint16_t fm = F_mask[fi];
                    while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); bit ^= (int)((lk >> E_REM_LIST[ri]) & 1u); }
                    if (bit) lv15 |= (uint16_t)(1u << fi);
                }
                lin_K0_F[i] = lv15;
            }
            c_S9_15 = r2_f;
            uint64_t sm = s9_shift;
            while (sm) {
                int a = ctz64(sm); sm &= sm - 1ULL; c_S9_15 ^= lin_K0_F[a];
                uint64_t sm2 = sm;
                while (sm2) { int b = ctz64(sm2); sm2 &= sm2 - 1ULL; c_S9_15 ^= G.es.Q_pair[a][b]; }
            }
            sm = s9_shift;
            while (sm) {
                int b = ctz64(sm); sm &= sm - 1ULL;
                const uint16_t *qb = G.es.Q_pair[b];
                for (int i = 0; i < d0; i++) lin_K0_F[i] ^= qb[i];
            }
        }
        uint16_t l_U_15[32], l_Y_15[20]; memset(l_U_15, 0, sizeof(l_U_15)); memset(l_Y_15, 0, sizeof(l_Y_15));
        uint64_t B1_S9[25]; memcpy(B1_S9, B1_out, 200);
        { uint64_t sm = s9_shift; while (sm) { int b = ctz64(sm); sm &= sm - 1ULL; for (int l = 0; l < 25; l++) B1_S9[l] ^= G.es.dB1_K0[b][l]; } }
        for (int i = 0; i < dup; i++) {
            memset(G.es.dB1_U[i], 0, 200);
            uint16_t lv15 = 0; uint64_t mm = best_Up_K0[i];
            while (mm) {
                int b = ctz64(mm); mm &= mm - 1ULL; lv15 ^= lin_K0_F[b];
                for (int l = 0; l < 25; l++) G.es.dB1_U[i][l] ^= G.es.dB1_K0[b][l];
                const uint16_t *qb = G.es.Q_pair[b];
                uint64_t m2 = mm; while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; lv15 ^= qb[c]; }
            }
            l_U_15[i] = lv15;
        }
        for (int j = 0; j < dy; j++) {
            memset(G.es.dB1_Y[j], 0, 200);
            uint16_t lv15 = 0; uint64_t mm = Yin_K0[j];
            while (mm) {
                int b = ctz64(mm); mm &= mm - 1ULL; lv15 ^= lin_K0_F[b];
                for (int l = 0; l < 25; l++) G.es.dB1_Y[j][l] ^= G.es.dB1_K0[b][l];
                const uint16_t *qb = G.es.Q_pair[b];
                uint64_t m2 = mm; while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; lv15 ^= qb[c]; }
            }
            l_Y_15[j] = lv15;
        }

        uint16_t Q_Us[32][32]; memset(Q_Us, 0, sizeof(Q_Us));
        uint16_t C_UY[20][32]; memset(C_UY, 0, sizeof(C_UY));
        uint16_t Q_YY[20][20]; memset(Q_YY, 0, sizeof(Q_YY));
        uint32_t C_lin[20][4]; memset(C_lin, 0, sizeof(C_lin));

        for (int a = 0; a < dup; a++) {
            uint16_t rU[64]; memset(rU, 0, (size_t)d0 << 1);
            uint64_t mm = best_Up_K0[a];
            while (mm) {
                int b = ctz64(mm); mm &= mm - 1ULL;
                const uint16_t *qb = G.es.Q_pair[b];
                for (int c = 0; c < d0; c++) rU[c] ^= qb[c];
            }
            for (int b = a + 1; b < dup; b++) {
                uint16_t mask = 0; uint64_t m2 = best_Up_K0[b];
                while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rU[c]; }
                Q_Us[a][b] = Q_Us[b][a] = (uint16_t)(mask >> k);
            }
            for (int j = 0; j < dy; j++) {
                uint16_t mask = 0; uint64_t m2 = Yin_K0[j];
                while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rU[c]; }
                C_UY[j][a] = mask;
                for (int t = 0; t < k; t++) if ((mask >> t) & 1u) C_lin[j][t] |= 1u << a;
            }
        }
        for (int j1 = 0; j1 < dy; j1++) {
            uint16_t rY[64]; memset(rY, 0, (size_t)d0 << 1);
            uint64_t mm = Yin_K0[j1];
            while (mm) {
                int b = ctz64(mm); mm &= mm - 1ULL;
                const uint16_t *qb = G.es.Q_pair[b];
                for (int c = 0; c < d0; c++) rY[c] ^= qb[c];
            }
            for (int j2 = j1 + 1; j2 < dy; j2++) {
                uint16_t mask = 0; uint64_t m2 = Yin_K0[j2];
                while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rY[c]; }
                Q_YY[j1][j2] = Q_YY[j2][j1] = mask;
            }
        }

        uint32_t L_k[4]; memset(L_k, 0, sizeof(L_k));
        for (int t = 0; t < k; t++) for (int a = 0; a < dup; a++) if ((l_U_15[a] >> t) & 1u) L_k[t] |= 1u << a;
        uint16_t cur_c15 = c_S9_15;
        uint16_t cur_lU[32]; memcpy(cur_lU, l_U_15, sizeof(cur_lU));
        uint64_t B1_y[25]; memcpy(B1_y, B1_S9, 200);

        if (e_audit_mode == 1) return 0;
        if (e_audit_mode == 2) continue;

        uint32_t y_mask = 0;
        uint32_t ny_lim = 1u << (dy < 20 ? dy : 20);
        int e_fast = e_rem;

        for (uint32_t ystep = 0; ystep < ny_lim; ystep++) {
            if (!cap_allows(4000ULL)) goto done_cap;
            if (ystep > 0) {
                uint32_t yg = ystep ^ (ystep >> 1);
                int jb = ctz32(yg ^ y_mask);
                cur_c15 ^= l_Y_15[jb];
                uint32_t ym = y_mask;
                while (ym) { int j2 = ctz32(ym); ym &= ym - 1u; cur_c15 ^= Q_YY[jb][j2]; }
                y_mask = yg;
                for (int t = 0; t < k; t++) L_k[t] ^= C_lin[jb][t];
                for (int a = 0; a < dup; a++) cur_lU[a] ^= C_UY[jb][a];
                for (int l = 0; l < 25; l++) B1_y[l] ^= G.es.dB1_Y[jb][l];
            }
            uint32_t rrow[4]; uint8_t rrhs[4], r_piv[4]; int r_ok = 1, nr_p = 0;
            for (int t = 0; t < k; t++) { rrow[t] = L_k[t]; rrhs[t] = (uint8_t)((cur_c15 >> t) & 1u); }
            for (int t = 0; t < k; t++) {
                uint32_t v = rrow[t]; int rh = rrhs[t];
                for (int p = 0; p < nr_p; p++) if ((v >> r_piv[p]) & 1u) { v ^= rrow[p]; rh ^= rrhs[p]; }
                if (!v) { if (rh) { r_ok = 0; break; } continue; }
                int pc = ctz32(v);
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> pc) & 1u) { rrow[p] ^= v; rrhs[p] ^= (uint8_t)rh; }
                rrow[nr_p] = v; rrhs[nr_p] = (uint8_t)rh; r_piv[nr_p] = (uint8_t)pc; nr_p++;
            }
            if (!r_ok) { g_wops_es += 1800ULL; continue; }
            uint32_t piv_mask = 0, u0 = 0; uint8_t rhs_pmask = 0;
            for (int p = 0; p < nr_p; p++) { piv_mask |= 1u << r_piv[p]; if (rrhs[p]) { u0 |= 1u << r_piv[p]; rhs_pmask |= (uint8_t)(1u << p); } }
            int fc[32], dw = 0; uint32_t W_vec[32]; uint8_t pmask[32];
            for (int c = 0; c < dup; c++) if (!((piv_mask >> c) & 1u)) {
                fc[dw] = c; uint32_t wv = 1u << c; uint8_t pm = 0;
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> c) & 1u) { wv |= 1u << r_piv[p]; pm |= (uint8_t)(1u << p); }
                W_vec[dw] = wv; pmask[dw] = pm; dw++;
            }
            if (dw < 9) { g_wops_es += 2600ULL; continue; }
            int d_blk = dw - 8; if (d_blk > 14) d_blk = 14;
            int dw_use = 8 + d_blk;

            /* Pre-check & charge FULL y_in rebuild + SWAR + EqMajor LUT_XX init256 + build_dB1_W BEFORE running! */
            uint64_t yin_cost = yin_total_wops(nr_p, dup, dw_use, e_fast, d_blk);
            if (!cap_allows(yin_cost + 4000ULL)) { g_wops_es += 2800ULL; goto done_cap; }
            g_wops_es += yin_cost;

            uint16_t c_w = (uint16_t)(cur_c15 >> k);
            uint32_t u0t = u0;
            while (u0t) {
                int a = ctz32(u0t); u0t &= u0t - 1u;
                c_w ^= (uint16_t)(cur_lU[a] >> k);
                uint32_t u0t2 = u0t;
                while (u0t2) { int b = ctz32(u0t2); u0t2 &= u0t2 - 1u; c_w ^= Q_Us[a][b]; }
            }
            int np_masks = 1 << nr_p;
            uint16_t P_SUM[16][32], PP_SUM[16][16], P_SELF[16];
            memset(P_SUM[0], 0, (size_t)dup << 1); P_SELF[0] = 0;
            for (int p = 0; p < nr_p; p++) {
                int bit = 1 << p, rp = r_piv[p];
                for (int mk = 0; mk < bit; mk++) {
                    for (int c = 0; c < dup; c++) P_SUM[mk | bit][c] = P_SUM[mk][c] ^ Q_Us[rp][c];
                    P_SELF[mk | bit] = P_SELF[mk] ^ P_SUM[mk][rp];
                }
            }
            for (int m1 = 0; m1 < np_masks; m1++) {
                PP_SUM[m1][0] = 0;
                for (int p = 0; p < nr_p; p++) {
                    int bit = 1 << p, rp = r_piv[p];
                    for (int m2 = 0; m2 < bit; m2++) PP_SUM[m1][m2 | bit] = PP_SUM[m1][m2] ^ P_SUM[m1][rp];
                }
            }
            uint16_t l_eff[32];
            for (int c = 0; c < dup; c++) {
                uint16_t v = (uint16_t)(cur_lU[c] >> k);
                uint32_t um = u0; while (um) { int a = ctz32(um); um &= um - 1u; v ^= Q_Us[a][c]; }
                l_eff[c] = v;
            }
            uint16_t L_SUM[16]; L_SUM[0] = 0;
            for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int mk = 0; mk < bit; mk++) L_SUM[mk | bit] = L_SUM[mk] ^ l_eff[rp]; }

            uint16_t l_w[22], q_w[22][22];
            for (int a = 0; a < dw_use; a++) {
                int ca = fc[a]; uint8_t pa = pmask[a];
                l_w[a] = l_eff[ca] ^ L_SUM[pa] ^ P_SUM[pa][ca] ^ P_SELF[pa];
                q_w[a][a] = 0;
            }
            for (int a = 0; a < dw_use; a++) {
                int ca = fc[a]; uint8_t pa = pmask[a];
                for (int b = a + 1; b < dw_use; b++) {
                    int cb = fc[b]; uint8_t pb = pmask[b];
                    q_w[a][b] = q_w[b][a] = Q_Us[ca][cb] ^ P_SUM[pa][cb] ^ P_SUM[pb][ca] ^ PP_SUM[pa][pb];
                }
            }

            /* Pure 7-primitive SWAR 8x8 transpose -> equation-major l_e[16], q28[16], q_w_e[14][16] */
            uint8_t l_e[16], q_w_e[14][16]; uint32_t q28[16];
            {
                uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(l_w[a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(l_w[a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { l_e[e] = (uint8_t)(lo >> (e << 3)); l_e[e + 8] = (uint8_t)(hi >> (e << 3)); }
            }
            {
                uint16_t qp[32]; int pi = 0;
                for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) qp[pi++] = q_w[a][b];
                qp[28] = qp[29] = qp[30] = qp[31] = 0;
                memset(q28, 0, sizeof(q28));
                for (int blk = 0; blk < 4; blk++) {
                    uint64_t lo = 0, hi = 0; int b0 = blk << 3;
                    for (int i = 0; i < 8; i++) { lo |= ((uint64_t)(qp[b0 + i] & 0xFFu)) << (i << 3); hi |= ((uint64_t)(qp[b0 + i] >> 8)) << (i << 3); }
                    lo = transpose8x8(lo); hi = transpose8x8(hi);
                    for (int e = 0; e < 8; e++) {
                        q28[e]     |= ((uint32_t)((lo >> (e << 3)) & 0xFFULL)) << b0;
                        q28[e + 8] |= ((uint32_t)((hi >> (e << 3)) & 0xFFULL)) << b0;
                    }
                }
            }
            for (int bi = 0; bi < d_blk; bi++) {
                int wi = 8 + bi; uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(q_w[wi][a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(q_w[wi][a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { q_w_e[bi][e] = (uint8_t)(lo >> (e << 3)); q_w_e[bi][e + 8] = (uint8_t)(hi >> (e << 3)); }
            }

            /* Literal 16-Register Equation-Major LUT4 + LUT_XX[7][16] 256-bit FES Initialization! */
            u256 f_v[15]; u256 d_v[15][14];
            for (int e = 0; e < e_fast; e++) {
                uint64_t fill = ((c_w >> e) & 1u) ? ~0ULL : 0ULL;
                uint8_t lm = l_e[e]; uint32_t qm28 = q28[e];
                u256 fv = u256_xor((u256){{fill, fill, fill, fill}}, u256_xor(LUT4_LO[lm & 15], LUT4_HI[lm >> 4]));
                fv = u256_xor(fv, LUT_XX[0][qm28 & 15u]);
                fv = u256_xor(fv, LUT_XX[1][(qm28 >> 4) & 15u]);
                fv = u256_xor(fv, LUT_XX[2][(qm28 >> 8) & 15u]);
                fv = u256_xor(fv, LUT_XX[3][(qm28 >> 12) & 15u]);
                fv = u256_xor(fv, LUT_XX[4][(qm28 >> 16) & 15u]);
                fv = u256_xor(fv, LUT_XX[5][(qm28 >> 20) & 15u]);
                fv = u256_xor(fv, LUT_XX[6][(qm28 >> 24) & 15u]);
                f_v[e] = fv;
            }
            for (int bi = 0; bi < d_blk; bi++) {
                int wi = 8 + bi;
                uint16_t df0 = l_w[wi] ^ (bi >= 1 ? q_w[wi][wi - 1] : 0u);
                for (int e = 0; e < e_fast; e++) {
                    uint64_t fill = ((df0 >> e) & 1u) ? ~0ULL : 0ULL;
                    uint8_t lm = q_w_e[bi][e];
                    d_v[e][bi] = u256_xor((u256){{fill, fill, fill, fill}}, u256_xor(LUT4_LO[lm & 15], LUT4_HI[lm >> 4]));
                }
            }

            /* Literal 16-Register 256-Bit Direct B1 Basis Build (P_dB1, B1_w0, dB1_W[0..dw_use-1]) */
            memset(G.es.P_dB1[0], 0, sizeof(G.es.P_dB1[0]));
            for (int p = 0; p < nr_p; p++) {
                int bit = 1 << p; u256 rp_b1[7];
                pack25_to_u256(G.es.dB1_U[r_piv[p]], rp_b1);
                for (int mk = 0; mk < bit; mk++)
                    for (int g = 0; g < 7; g++) G.es.P_dB1[mk | bit][g] = u256_xor(G.es.P_dB1[mk][g], rp_b1[g]);
            }
            {
                u256 by_p[7]; pack25_to_u256(B1_y, by_p);
                for (int g = 0; g < 7; g++) G.es.B1_w0[g] = u256_xor(by_p[g], G.es.P_dB1[rhs_pmask][g]);
            }
            for (int a = 0; a < dw_use; a++) {
                u256 ua[7]; pack25_to_u256(G.es.dB1_U[fc[a]], ua);
                uint8_t pa = pmask[a];
                for (int g = 0; g < 7; g++) G.es.dB1_W[a][g] = u256_xor(ua[g], G.es.P_dB1[pa][g]);
            }

            /* Literal Strict 16-Register Tightened B=8 Blocked Gray-Code 256-Lane FES (96..120 ops/step!) */
            uint32_t blk_sz = 8u;
            uint64_t wops_per_step = bg8_step_wops(e_fast);
            uint64_t blk_wops = wops_per_step << 3;
            uint32_t n_steps = 1u << d_blk;

            for (uint32_t base_s = 0; base_s < n_steps; base_s += blk_sz) {
                uint32_t end_s = base_s + blk_sz; if (end_s > n_steps) end_s = n_steps;
                if (!cap_allows(blk_wops + 4000ULL)) goto done_cap;
                u256 hit_acc[8];
                u256 blk_and = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
                uint32_t n_in_blk = end_s - base_s;

                for (uint32_t bi = 0; bi < n_in_blk; bi++) {
                    uint32_t step = base_s + bi;
                    if (step > 0u) {
                        int b0 = ctz32(step); uint32_t sh = step & (step - 1u);
                        if (sh) {
                            int b1 = ctz32(sh);
                            uint16_t qm = q_w[8 + b0][8 + b1];
                            for (int e = 0; e < e_fast; e++) {
                                if ((qm >> e) & 1u) {
                                    d_v[e][b0].w[0] ^= ~0ULL; d_v[e][b0].w[1] ^= ~0ULL;
                                    d_v[e][b0].w[2] ^= ~0ULL; d_v[e][b0].w[3] ^= ~0ULL;
                                }
                                f_v[e] = u256_xor(f_v[e], d_v[e][b0]);
                            }
                        } else {
                            for (int e = 0; e < e_fast; e++) f_v[e] = u256_xor(f_v[e], d_v[e][b0]);
                        }
                    }
                    u256 acc = f_v[0];
                    for (int e = 1; e < e_fast; e++) acc = u256_or(acc, f_v[e]);
                    hit_acc[bi] = acc;
                    blk_and = u256_and(blk_and, acc);
                }
                g_wops_ev += blk_wops; /* unconditionally charge full B=8 block even for d_blk in {1,2} (run_blk(0) <= blk_wops) */
                *out_steps += n_in_blk;

                if (u256_has_zero(blk_and)) {
                    g_wops_ev += 48ULL; /* audited 40 literal 16-reg ops: 8-reg spill + 8-word scan */
                    for (uint32_t bi = 0; bi < n_in_blk; bi++) {
                        if (!u256_has_zero(hit_acc[bi])) continue;
                        uint32_t step = base_s + bi;
                        uint32_t g_out = step ^ (step >> 1);
                        for (int w = 0; w < 4; w++) {
                            uint64_t surv = ~hit_acc[bi].w[w];
                            while (surv) {
                                if (!cap_allows(4000ULL)) goto done_cap;
                                int lane = (w << 6) + ctz64(surv); surv &= surv - 1ULL;
                                uint32_t w_bits = (uint32_t)lane | (g_out << 8);
                                /* Audited 205 + 20*pop(w) literal 16-reg ops (g_out+ctz256+surv+recon_B1_w+w_bits meta+ptr/cnt) -> charge 220 + 22*pop(w)! */
                                g_wops_ev += 220ULL;
                                u256 b1w[7];
                                for (int g = 0; g < 7; g++) b1w[g] = G.es.B1_w0[g];
                                uint32_t wm = w_bits;
                                while (wm) {
                                    int a = ctz32(wm); wm &= wm - 1u;
                                    for (int g = 0; g < 7; g++) b1w[g] = u256_xor(b1w[g], G.es.dB1_W[a][g]);
                                    g_wops_ev += 22ULL;
                                }
                                for (int g = 0; g < 7; g++) r2_buf_B1_w[r2_buf_cnt][g] = b1w[g];
                                r2_buf_ym[r2_buf_cnt] = y_mask;
                                r2_buf_u0[r2_buf_cnt] = u0;
                                r2_buf_w[r2_buf_cnt]  = w_bits;
                                memcpy(r2_buf_W[r2_buf_cnt], W_vec, (size_t)dw_use << 2);
                                r2_buf_cnt++;
                                if (r2_buf_cnt == 4) {
                                    if (!cap_allows(5000ULL)) goto done_cap;
                                    if (flush_r2_batch4(M_out, cur_s9_shift, cur_Yin_K0, cur_Up_K0, r2_buf_ym, r2_buf_u0, r2_buf_w, r2_buf_W, r2_buf_B1_w, 4, M1, ST1, msgA, msgB, dig, out_r2hits)) return 1;
                                    r2_buf_cnt = 0;
                                }
                            }
                        }
                    }
                }
            }
        }
        if (r2_buf_cnt > 0 && cap_allows(5000ULL)) {
            if (flush_r2_batch4(M_out, cur_s9_shift, cur_Yin_K0, cur_Up_K0, r2_buf_ym, r2_buf_u0, r2_buf_w, r2_buf_W, r2_buf_B1_w, r2_buf_cnt, M1, ST1, msgA, msgB, dig, out_r2hits)) return 1;
            r2_buf_cnt = 0;
        }
    }
done_cap:
    if (r2_buf_cnt > 0 && cap_allows(5000ULL)) {
        if (flush_r2_batch4(M_out, cur_s9_shift, cur_Yin_K0, cur_Up_K0, r2_buf_ym, r2_buf_u0, r2_buf_w, r2_buf_W, r2_buf_B1_w, r2_buf_cnt, M1, ST1, msgA, msgB, dig, out_r2hits)) return 1;
    }
    return 0;
}

/* Full per-seed solver entry point (zero advice, zero preprocessing, hard-capped) */
typedef struct {
    int win, nin, d0, m, dw, tot_cf;
    uint64_t comps_tot, comps_p, comps_c, comps_es, comps_ev, wops_tot, r2hits, steps;
    uint8_t msgA[271], msgB[271], dig[32];
} SeedResult;

static void solve_seed(const uint8_t seed32[32], uint64_t static_p_wops, uint64_t cap_wops, int stop_stage, SeedResult *res) {
    memset(res, 0, sizeof(*res));
    g_wops_p = static_p_wops; g_wops_c = 0; g_wops_es = 0; g_wops_ev = 0;
    g_wops_cap = cap_wops;

    /* Stage P4: 4-way 256-bit M1 sculpting (1,536 FIPS 202 SHAKE256 first blocks = 384 calls, top-8 kept) */
    uint64_t top_M1[8][25], top_ST1[8][25]; int top_dec[8];
    for (int i = 0; i < 8; i++) top_dec[i] = -1;
    {
        u256 m1_sh[25]; memset(m1_sh, 0, sizeof(m1_sh));
        for (int l = 0; l < 4; l++) {
            uint64_t v = 0; int b0 = l << 3;
            for (int b = 0; b < 8; b++) v |= ((uint64_t)seed32[b0 + b]) << (b << 3);
            m1_sh[l] = (u256){{v, v, v, v}};
        }
        for (int k = 0; k < 4; k++) {
            m1_sh[4].w[k] = (uint64_t)k | (0x1FULL << 8);
            m1_sh[16].w[k] = (0x80ULL << 56);
        }
        int sh_lane = 17;
        for (int b4 = 0; b4 < 384; b4++) {
            if (!cap_allows(16000ULL)) break;
            u256 cin[25], cout[25]; memset(cin, 0, sizeof(cin));
            for (int l = 0; l < 2; l++) {
                if (sh_lane >= 17) {
                    keccak_p_4way(m1_sh, m1_sh, 24);
                    g_wops_p += 12600ULL; /* audited 4-way 24-round Keccak-p[1600,24] SHAKE256 squeeze */
                    sh_lane = 0;
                }
                cin[l] = m1_sh[sh_lane++];
            }
            keccak_p_4way(cin, cout, 5);
            for (int k = 0; k < 4; k++) {
                uint64_t b2 = ~(cout[17].w[k] ^ cout[22].w[k]);
                uint64_t b3 = ~(cout[18].w[k] ^ cout[23].w[k]);
                uint64_t b4v = ~(cout[19].w[k] ^ cout[24].w[k]);
                uint8_t p8 = (uint8_t)(0x86u ^ (uint8_t)(cout[16].w[k] >> 56));
                uint8_t c41 = (uint8_t)(cout[21].w[k] >> 56);
                int dec = 200 - (pop64(b2 | rol64(b4v, 14)) + pop64(b3) + pop32((uint8_t)(~(p8 ^ c41))));
                if (dec > top_dec[7]) {
                    int pos = 7;
                    while (pos > 0 && dec > top_dec[pos - 1]) {
                        top_dec[pos] = top_dec[pos - 1];
                        memcpy(top_M1[pos], top_M1[pos - 1], 200); memcpy(top_ST1[pos], top_ST1[pos - 1], 200);
                        pos--;
                    }
                    top_dec[pos] = dec;
                    for (int l = 0; l < 25; l++) { top_M1[pos][l] = cin[l].w[k]; top_ST1[pos][l] = cout[l].w[k]; }
                }
            }
            g_wops_p += 3200ULL; /* audited <=3,052 literal 16-reg WordRAM256 ops (load+5r+SWAR dec+200-bad+top_dec[7]+loop) */
        }
    }
    if (stop_stage == 1) goto finish;

    /* Stage C: Dead-R1-Filtered A1d Hillclimb + D0-First CDCL + Coset-Exact extract_v */
    if (!cap_allows(25000ULL)) goto finish;
    shake256_init_tag(&g_crng, seed32, 4u, &g_wops_c);
    uint64_t base_A1d[25]; memset(base_A1d, 0, sizeof(base_A1d)); uint8_t var_rows[64]; int n_var_rows = 0;
    for (int i = 0; i < N_ACT_ROWS; i++) {
        if (ACT_NC[i] <= 1) { const uint64_t *lvp = LINV_POOL[ACT_OFF[i]]; for (int l = 0; l < 25; l++) base_A1d[l] ^= lvp[l]; }
        else var_rows[n_var_rows++] = (uint8_t)i;
    }
    int got_v = 0, used_m1 = 0, tot_cf = 0;
    for (int att = 0; att < 80 && !got_v && cap_allows(2600000ULL); att++) {
        int mi = (att >> 1) & 7;
        const uint64_t *ST1 = top_ST1[mi];
        uint64_t C1[8]; for (int i = 0; i < 8; i++) C1[i] = ST1[17 + i];
        uint8_t pad = (uint8_t)(0x86u ^ (uint8_t)(ST1[16] >> 56));
        uint8_t cdiff[200];
        for (int i = 0; i < N_CAP_PAIRS; i++) {
            const CapPair *cp = &CAP_PAIRS[i];
            int b0 = (cp->lane0 == 16) ? (int)((pad >> (cp->z - 56)) & 1u) : (int)((C1[cp->lane0 - 17] >> cp->z) & 1ULL);
            int b1 = (int)((C1[cp->lane1 - 17] >> cp->z) & 1ULL);
            cdiff[i] = (uint8_t)(b0 ^ b1);
        }

        uint64_t A1d[25], B1d[25]; memset(A1d, 0, sizeof(A1d)); memset(B1d, 0, sizeof(B1d)); uint8_t ch[64]; memset(ch, 0, sizeof(ch));
        int bgsc = 1 << 29;
        for (int kd = 0; kd < 16; kd++) {
            uint8_t tc[64]; memset(tc, 0, sizeof(tc)); uint64_t cA[25]; memcpy(cA, base_A1d, 200);
            for (int vi = 0; vi < n_var_rows; vi++) {
                int i = var_rows[vi];
                int k = rand_mod_small(&g_crng, ACT_NC[i], &g_wops_c); tc[i] = (uint8_t)k;
                const uint64_t *lvp = LINV_POOL[ACT_OFF[i] + k];
                for (int l = 0; l < 25; l++) cA[l] ^= lvp[l];
            }
            int nz = 0, w3 = 0;
            for (int y = 0; y < 5; y++) {
                int b = mul5(y); uint64_t a0 = cA[b], a1 = cA[b+1], a2 = cA[b+2], a3 = cA[b+3], a4 = cA[b+4];
                nz += pop64(a0 | a1 | a2 | a3 | a4);
                w3 += pop64((a0 | a1) & (a1 | a2) & (a2 | a3) & (a3 | a4) & (a4 | a0));
            }
            if (320 - nz > 28) continue;
            int bad1 = 0, bad0 = eval_cap_pairs(cA, cdiff, &bad1, NULL);
            if (bad0 > 0) continue;
            int dr1 = count_dead_r1(cA, tc);
            int sc = (nz << 1) + w3 + (bad1 << 2) + (bad1 << 1) + (dr1 << 10); /* +6*bad1 + 1024*dr1 */
            if (sc < bgsc) { bgsc = sc; memcpy(A1d, cA, 200); memcpy(ch, tc, 64); }
        }
        g_wops_c += 220000ULL;
        if (bgsc == (1 << 29)) continue;
        for (int i = 0; i < N_ACT_ROWS; i++) {
            if (ACT_NC[i] <= 1) continue;
            int ok = ch[i], bk = ok; const uint64_t *ov = LINV_POOL[ACT_OFF[i] + ok];
            for (int k = 0; k < ACT_NC[i]; k++) if (k != ok) {
                const uint64_t *nv = LINV_POOL[ACT_OFF[i] + k]; uint64_t tA[25];
                for (int l = 0; l < 25; l++) tA[l] = A1d[l] ^ ov[l] ^ nv[l];
                int nz = 0, w3 = 0;
                for (int y = 0; y < 5; y++) {
                    int b = mul5(y); uint64_t a0 = tA[b], a1 = tA[b+1], a2 = tA[b+2], a3 = tA[b+3], a4 = tA[b+4];
                    nz += pop64(a0 | a1 | a2 | a3 | a4);
                    w3 += pop64((a0 | a1) & (a1 | a2) & (a2 | a3) & (a3 | a4) & (a4 | a0));
                }
                if (320 - nz > 28) continue;
                int bad1 = 0, bad0 = eval_cap_pairs(tA, cdiff, &bad1, NULL);
                if (bad0 > 0) continue;
                ch[i] = (uint8_t)k; int dr1 = count_dead_r1(tA, ch); ch[i] = (uint8_t)ok;
                int sc = (nz << 1) + w3 + (bad1 << 2) + (bad1 << 1) + (dr1 << 10);
                if (sc < bgsc) { bgsc = sc; bk = k; }
            }
            if (bk != ok) { const uint64_t *nv = LINV_POOL[ACT_OFF[i] + bk]; for (int l = 0; l < 25; l++) A1d[l] ^= ov[l] ^ nv[l]; ch[i] = (uint8_t)bk; }
        }
        g_wops_c += 320000ULL;
        memset(B1d, 0, 200);
        for (int i = 0; i < N_ACT_ROWS; i++) {
            int d = ACT_CANDS[i][ch[i]], by = mul5(ACT_Y[i]);
            for (int x = 0; x < 5; x++) if ((d >> x) & 1) B1d[x + by] |= 1ULL << ACT_Z[i];
        }
        memset(CUR_NF, 0, sizeof(CUR_NF));
        uint8_t ccnt[320], cays[320][5]; memset(ccnt, 0, sizeof(ccnt));
        for (int i = 0; i < N_ACT_ROWS; i++) {
            int k = ch[i];
            for (int c = 0; c < ACT_R1_CNT[i][k]; c++) {
                int col = ACT_R1_COL[i][k][c];
                if (ccnt[col] < 5) cays[col][ccnt[col]] = ACT_R1_AY[i][k][c];
                ccnt[col]++;
            }
        }
        int dead_r1 = 0;
        for (int col = 0; col < 320; col++) if (ccnt[col] >= 2) {
            int ax = col >> 6, az = col & 63, cnt = ccnt[col] > 5 ? 5 : ccnt[col], sj = 0, mf = 999, nzero = 0;
            for (int j = 0; j < cnt; j++) {
                int ay = cays[col][j], by = mul5(ay), dout = 0;
                for (int x = 0; x < 5; x++) if ((A1d[x + by] >> az) & 1ULL) dout |= 1 << x;
                uint64_t m64 = dout ? (B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1]) : 1ULL;
                uint32_t okd = dout ? (A1_FREE_D[dout][ax] & (uint32_t)(m64 | (m64 >> 32))) : 1u;
                int nf = pop32(okd);
                if (nf == 0) nzero++;
                if (nf < mf) { mf = nf; sj = j; }
            }
            if (nzero >= 2) { dead_r1 = 1; break; }
            for (int j = 0; j < cnt; j++) if (j != sj) CUR_NF[(cays[col][j] << 6) + az] |= (uint8_t)(1u << ax);
        }
        if (dead_r1) continue;

        uint8_t row_ban[320]; memset(row_ban, 1, sizeof(row_ban));
        int dummy_b1 = 0; eval_cap_pairs(A1d, cdiff, &dummy_b1, row_ban);
        int slack = (att < 16) ? 28 : (att < 32 ? 38 : 48);
        for (int r = 0; r < 320; r++) if (ROW_CAP_CNT[r] && ((int)(shake256_u8(&g_crng, &g_wops_c) & 127u) < slack)) row_ban[r] = 0;

        int cf = 0;
        if (!cap_allows(2200000ULL)) break;
        if (!sat_build_smart(A1d, C1, pad, row_ban)) continue;
        int sat = sat_solve(50, 0, &cf);
        tot_cf += cf;
        if (sat != 1) continue;

        for (int wr = 0; wr <= 3 && !got_v && cap_allows(6800000ULL); wr++) {
            uint64_t DM[25]; memset(DM, 0, sizeof(DM));
            for (int y = 0; y < 5; y++) {
                int by = mul5(y);
                for (int x = 0; x < 5; x++) {
                    int lane = x + by; if (lane >= 17) continue;
                    int xp = y, yp = MOD5[(x << 1) + y + (y << 1)], off = RHO[lane], zlim = (lane == 16) ? 56 : 64;
                    for (int z = 0; z < zlim; z++) if (lv(S.B0d_v[xp][yp][(z + off) & 63]) ^ lv(S.D0d_v[x][z])) DM[lane] |= 1ULL << z;
                }
            }
            int nin = extract_v(DM, A1d, B1d, C1, pad);
            if (nin >= 68) {
                if (!cap_allows(850000ULL)) break;
                int d0 = build_k0_frozen(nin);
                int min_d0 = (att < 12) ? 33 : (att < 24 ? 29 : 25);
                if (d0 >= min_d0 && d0 <= 62) { got_v = 1; used_m1 = mi; res->d0 = d0; break; }
                else break;
            }
            if (g_R1_nblk <= 0 || wr == 3) break;
            uint16_t blk[80]; int nb = 0;
            for (int ri = 0; ri < g_R1_nblk; ri++) {
                int row = g_R1_blk_rows[ri], y = row >> 6, z = row & 63;
                for (int x = 0; x < 5; x++) {
                    uint16_t L = S.B0d_v[x][y][z]; if (L >= LIT_NONE) continue;
                    uint16_t v = L >> 1; if (S.level[v] == 0) continue;
                    uint16_t flit = L ^ (uint16_t)lv(L);
                    int dup = 0; for (int j = 0; j < nb; j++) if ((blk[j] >> 1) == v) { dup = 1; break; }
                    if (!dup && nb < 80) blk[nb++] = flit;
                }
            }
            if (nb == 0) break;
            if (!cap_allows(1000000ULL)) break;
            if (nb == 1) { if (!bt_to(0)) break; if (!enq(blk[0], 0, 0)) break; }
            else {
                for (int k = 0; k < 2; k++) { int bi = k; for (int j = k + 1; j < nb; j++) if (S.level[blk[j] >> 1] > S.level[blk[bi] >> 1]) bi = j; uint16_t t = blk[k]; blk[k] = blk[bi]; blk[bi] = t; }
                int l0 = S.level[blk[0] >> 1], l1 = S.level[blk[1] >> 1];
                int32_t cid = add_learnt(blk, nb, nb < 16 ? nb : 16); if (cid < 0) break;
                int cap_ok = 1;
                for (int j = 0; j < nb; j++) { if (!cap_allows(25000ULL)) { cap_ok = 0; break; } bump(blk[j] >> 1); }
                if (!cap_ok) break;
                if (l0 > l1) { if (!bt_to(l1)) break; if (!enq(blk[0], 4, (uint16_t)cid)) break; } else { if (!bt_to(l0 > 0 ? l0 - 1 : 0)) break; }
            }
            if (!cap_allows(25000ULL)) break;
            int wcf = 0; int wsat = sat_solve(40, 1, &wcf); tot_cf += wcf;
            if (wsat != 1) break;
        }
    }
    res->tot_cf = tot_cf;
    res->nin = got_v ? g_V_dim : 0;
    if (stop_stage == 2) goto finish;

    /* Stage E */
    if (got_v && cap_allows(8000000ULL)) {
        int em = (stop_stage == 3) ? 1 : ((stop_stage == 4) ? 2 : 0);
        res->win = stage_e_solve(top_M1[used_m1], top_ST1[used_m1], res->msgA, res->msgB, res->dig,
                                 &res->m, &res->dw, &res->d0, &res->r2hits, &res->steps, em);
    }

finish:
    res->wops_tot = total_wops();
}

/* ======================== END AUDITED SOLVER CORE ======================== */

/* Unaudited CLI / I/O Harness (NOT part of solver core; excluded from opcode audit) */
static uint64_t cli_xs64(uint64_t *s) {
    uint64_t x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; return x;
}
static int cli_parse_hex32(const char *s, uint8_t out[32]) {
    for (int i = 0; i < 32; i++) {
        int hi = s[i << 1], lo = s[(i << 1) + 1];
        if (!hi || !lo) return 0;
        int vh = (hi >= '0' && hi <= '9') ? (hi - '0') : ((hi >= 'a' && hi <= 'f') ? (hi - 'a' + 10) : ((hi >= 'A' && hi <= 'F') ? (hi - 'A' + 10) : -1));
        int vl = (lo >= '0' && lo <= '9') ? (lo - '0') : ((lo >= 'a' && lo <= 'f') ? (lo - 'a' + 10) : ((lo >= 'A' && lo <= 'F') ? (lo - 'A' + 10) : -1));
        if (vh < 0 || vl < 0) return 0;
        out[i] = (uint8_t)((vh << 4) | vl);
    }
    return 1;
}
static void cli_sha3_256_label(const char *tag, uint64_t idx, uint8_t out[32]) {
    char buf[128];
    int n = snprintf(buf, sizeof(buf), "%s:%llu", tag, (unsigned long long)idx);
    if (n < 0) n = 0;
    if (n > 134) n = 134;
    uint8_t blk[136]; memset(blk, 0, sizeof(blk));
    memcpy(blk, buf, (size_t)n);
    blk[n] = 0x06u; blk[135] |= 0x80u;
    uint64_t st[25]; memset(st, 0, sizeof(st));
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)blk[b0 + b]) << (b << 3);
        st[l] = v;
    }
    keccak_p(st, st, 24);
    for (int l = 0; l < 4; l++) for (int b = 0; b < 8; b++) out[(l << 3) + b] = (uint8_t)(st[l] >> (b << 3));
}
static void cli_hex32(const uint8_t in[32], char out[65]) {
    for (int b = 0; b < 32; b++) snprintf(out + (b << 1), 3, "%02x", in[b]);
    out[64] = '\0';
}

int main(int argc, char **argv) {
    const char *mode = (argc > 1) ? argv[1] : "RUN";
    if (!strcmp(mode, "NOOP")) return 0;

    if (!strcmp(mode, "E_AUDIT")) {
        /* Standalone E_AUDIT (before stage_p_init_static! Zero P_STAT contamination, zero dead-store elim!) */
        CTZ8[0] = 8;
        for (int i = 1; i < 256; i++) { int c = 0, t = i; while ((t & 1) == 0) { c++; t >>= 1; } CTZ8[i] = (uint8_t)c; }
        int k_sel = (argc > 2) ? atoi(argv[2]) : 0;
        int dup_arg = (argc > 3) ? atoi(argv[3]) : 0;
        int dw_arg  = (argc > 4) ? atoi(argv[4]) : 0;
        uint16_t Q_Us[32][32], cur_lU[32], l_w[22], q_w[22][22], C_UY[20][32], Q_YY[20][20], l_Y_15[20];
        uint32_t L_k[4] = {0x15555u, 0x2AAAAu, 0x33333u, 0x0F0F0u}, C_lin[20][4];
        uint64_t B1_y[25]; memset(B1_y, 0, sizeof(B1_y));
        uint64_t rng = 123456789ULL, sink = 0, charged = 0;
        for (int a = 0; a < 32; a++) { cur_lU[a] = (uint16_t)cli_xs64(&rng); for (int b = 0; b < 32; b++) Q_Us[a][b] = (uint16_t)cli_xs64(&rng); }
        for (int j = 0; j < 20; j++) {
            l_Y_15[j] = (uint16_t)cli_xs64(&rng);
            for (int t = 0; t < 4; t++) C_lin[j][t] = (uint32_t)(cli_xs64(&rng) & 0xFFFFFu);
            for (int a = 0; a < 32; a++) C_UY[j][a] = (uint16_t)cli_xs64(&rng);
            for (int j2 = 0; j2 < 20; j2++) Q_YY[j][j2] = (uint16_t)cli_xs64(&rng);
            for (int l = 0; l < 25; l++) G.es.dB1_Y[j][l] = cli_xs64(&rng);
        }
        uint32_t y_mask = 0; uint16_t cur_c15 = 0;
        for (int it = 1; it <= 40000; it++) {
            int k = (k_sel >= 1 && k_sel <= 4) ? k_sel : ((k_sel == -1) ? 4 : ((it & 3) + 1));
            int dup = (dup_arg > 0 && dup_arg <= 32) ? dup_arg : (22 + k);
            int dw_use = (dw_arg > 0 && dw_arg <= 22) ? dw_arg : 20;
            if (dw_use > dup - k) dw_use = dup - k;
            int d_blk = dw_use - 8; if (d_blk < 1) d_blk = 1; if (d_blk > 14) d_blk = 14;
            uint32_t yg = (uint32_t)(it ^ (it >> 1));
            int jb = ctz32(yg ^ y_mask); if (jb >= 20) jb -= 20;
            cur_c15 ^= l_Y_15[jb];
            uint32_t ym = y_mask & 0xFFFFFu;
            while (ym) { int j2 = ctz32(ym); ym &= ym - 1u; cur_c15 ^= Q_YY[jb][j2]; }
            y_mask = yg;
            for (int t = 0; t < k; t++) L_k[t] ^= C_lin[jb][t];
            for (int a = 0; a < dup; a++) cur_lU[a] ^= C_UY[jb][a];
            for (int l = 0; l < 25; l++) B1_y[l] ^= G.es.dB1_Y[jb][l];
            uint32_t rrow[4]; uint8_t rrhs[4], r_piv[4]; int r_ok = 1, nr_p = 0;
            if (k_sel == -1) {
                for (int t = 0; t < k; t++) { rrow[t] = (t == k - 1) ? 0u : (L_k[t] | (1u << t)); rrhs[t] = (t == k - 1) ? 1u : (uint8_t)((cur_c15 >> t) & 1u); }
            } else {
                for (int t = 0; t < k; t++) { rrow[t] = L_k[t] | (1u << t); rrhs[t] = (uint8_t)((cur_c15 >> t) & 1u); }
            }
            for (int t = 0; t < k; t++) {
                uint32_t v = rrow[t]; int rh = rrhs[t];
                for (int p = 0; p < nr_p; p++) if ((v >> r_piv[p]) & 1u) { v ^= rrow[p]; rh ^= rrhs[p]; }
                if (!v) { if (rh) { r_ok = 0; break; } continue; }
                int pc = ctz32(v);
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> pc) & 1u) { rrow[p] ^= v; rrhs[p] ^= (uint8_t)rh; }
                rrow[nr_p] = v; rrhs[nr_p] = (uint8_t)rh; r_piv[nr_p] = (uint8_t)pc; nr_p++;
            }
            if (!r_ok) { sink ^= cur_c15 ^ B1_y[it & 15] ^ B1_y[16 + (it & 7)] ^ B1_y[24]; charged += 1800ULL; continue; }
            uint32_t piv_mask = 0, u0 = 0;
            for (int p = 0; p < nr_p; p++) { piv_mask |= 1u << r_piv[p]; if (rrhs[p]) u0 |= 1u << r_piv[p]; }
            int fc[32], dw = 0; uint32_t W_vec[32]; uint8_t pmask[32];
            for (int c = 0; c < dup; c++) if (!((piv_mask >> c) & 1u)) {
                fc[dw] = c; uint32_t wv = 1u << c; uint8_t pm = 0;
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> c) & 1u) { wv |= 1u << r_piv[p]; pm |= (uint8_t)(1u << p); }
                W_vec[dw] = wv; pmask[dw] = pm; dw++;
            }
            uint16_t c_w = (uint16_t)(cur_c15 >> k); uint32_t u0t = u0;
            while (u0t) { int a = ctz32(u0t); u0t &= u0t - 1u; c_w ^= (uint16_t)(cur_lU[a] >> k); uint32_t u2 = u0t; while (u2) { int b = ctz32(u2); u2 &= u2 - 1u; c_w ^= Q_Us[a][b]; } }
            int np_masks = 1 << nr_p;
            uint16_t P_SUM[16][32], PP_SUM[16][16], P_SELF[16];
            memset(P_SUM[0], 0, (size_t)dup << 1); P_SELF[0] = 0;
            for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int mk = 0; mk < bit; mk++) { for (int c = 0; c < dup; c++) P_SUM[mk|bit][c] = P_SUM[mk][c] ^ Q_Us[rp][c]; P_SELF[mk|bit] = P_SELF[mk] ^ P_SUM[mk][rp]; } }
            for (int m1 = 0; m1 < np_masks; m1++) { PP_SUM[m1][0] = 0; for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int m2 = 0; m2 < bit; m2++) PP_SUM[m1][m2|bit] = PP_SUM[m1][m2] ^ P_SUM[m1][rp]; } }
            uint16_t l_eff[32];
            for (int c = 0; c < dup; c++) { uint16_t v = (uint16_t)(cur_lU[c] >> k); uint32_t um = u0; while (um) { int a = ctz32(um); um &= um - 1u; v ^= Q_Us[a][c]; } l_eff[c] = v; }
            uint16_t L_SUM[16]; L_SUM[0] = 0;
            for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int mk = 0; mk < bit; mk++) L_SUM[mk|bit] = L_SUM[mk] ^ l_eff[rp]; }
            for (int a = 0; a < dw_use; a++) { int ca = fc[a]; uint8_t pa = pmask[a]; l_w[a] = l_eff[ca] ^ L_SUM[pa] ^ P_SUM[pa][ca] ^ P_SELF[pa]; q_w[a][a] = 0; }
            for (int a = 0; a < dw_use; a++) { int ca = fc[a]; uint8_t pa = pmask[a]; for (int b = a + 1; b < dw_use; b++) { int cb = fc[b]; uint8_t pb = pmask[b]; q_w[a][b] = q_w[b][a] = Q_Us[ca][cb] ^ P_SUM[pa][cb] ^ P_SUM[pb][ca] ^ PP_SUM[pa][pb]; } }
            /* Include SWAR 8x8 transpose into l_e, q28, q_w_e */
            uint8_t l_e[16], q_w_e[14][16]; uint32_t q28[16];
            {
                uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(l_w[a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(l_w[a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { l_e[e] = (uint8_t)(lo >> (e << 3)); l_e[e + 8] = (uint8_t)(hi >> (e << 3)); }
            }
            {
                uint16_t qp[32]; int pi = 0;
                for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) qp[pi++] = q_w[a][b];
                qp[28] = qp[29] = qp[30] = qp[31] = 0;
                memset(q28, 0, sizeof(q28));
                for (int blk = 0; blk < 4; blk++) {
                    uint64_t lo = 0, hi = 0; int b0 = blk << 3;
                    for (int i = 0; i < 8; i++) { lo |= ((uint64_t)(qp[b0 + i] & 0xFFu)) << (i << 3); hi |= ((uint64_t)(qp[b0 + i] >> 8)) << (i << 3); }
                    lo = transpose8x8(lo); hi = transpose8x8(hi);
                    for (int e = 0; e < 8; e++) { q28[e] |= ((uint32_t)((lo >> (e << 3)) & 0xFFULL)) << b0; q28[e + 8] |= ((uint32_t)((hi >> (e << 3)) & 0xFFULL)) << b0; }
                }
            }
            for (int bi = 0; bi < d_blk; bi++) {
                int wi = 8 + bi; uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(q_w[wi][a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(q_w[wi][a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { q_w_e[bi][e] = (uint8_t)(lo >> (e << 3)); q_w_e[bi][e + 8] = (uint8_t)(hi >> (e << 3)); }
            }
            int bi_s = (it & 15) < d_blk ? (it & 15) : (it & 7);
            int bi2 = ((it >> 4) & 15) < d_blk ? ((it >> 4) & 15) : 0;
            int wi_s = (it & 31) < dw_use ? (it & 31) : (it & 7);
            sink ^= l_e[it & 15] ^ q28[it & 15] ^ q_w_e[bi_s][it & 15] ^ q_w[8 + bi_s][8 + bi2] ^ c_w ^ W_vec[wi_s] ^ B1_y[it & 15] ^ B1_y[16 + (it & 7)] ^ B1_y[24];
            charged += yin_scal_wops(nr_p, dup, dw_use);
        }
        for (int l = 0; l < 25; l++) sink ^= B1_y[l];
        printf("E_AUDIT k=%d dup=%d dw=%d charged_scal=%llu sink=%llu\n", k_sel, dup_arg, dw_arg, (unsigned long long)charged, (unsigned long long)sink);
        return 0;
    }

    stage_p_init_static();
    uint64_t static_p_wops = g_wops_p;
    if (!strcmp(mode, "P_STAT")) {
        printf("P_STAT wops=%llu comps=%llu\n",
               (unsigned long long)static_p_wops, (unsigned long long)(static_p_wops / C5_COMPS_WOPS));
        return 0;
    }
    if (!strcmp(mode, "SHAKE_TEST")) {
        uint8_t s32[32];
        if (argc < 3 || !cli_parse_hex32(argv[2], s32)) { fprintf(stderr, "need 64-hex seed\n"); return 1; }
        Shake256 sh; uint64_t dw = 0;
        shake256_init_tag(&sh, s32, 0u, &dw);
        uint8_t o0[32], o4[32];
        for (int i = 0; i < 32; i++) o0[i] = shake256_u8(&sh, &dw);
        shake256_init_tag(&sh, s32, 4u, &dw);
        for (int i = 0; i < 32; i++) o4[i] = shake256_u8(&sh, &dw);
        char h0[65], h4[65]; cli_hex32(o0, h0); cli_hex32(o4, h4);
        printf("TAG0=%s\nTAG4=%s\n", h0, h4);
        return 0;
    }

    int is_urandom = !strcmp(mode, "URANDOM_CSV");
    int is_hexfile = !strcmp(mode, "HEX_CSV");
    int is_sha3csv = !strcmp(mode, "SHA3_CSV");
    int is_csv     = is_urandom || is_hexfile || is_sha3csv || !strcmp(mode, "CSV");

    const char *tag_or_file = (argc > 2) ? argv[2] : "hashsmash-v22";
    uint64_t seed_start = (!is_urandom && !is_hexfile && !is_sha3csv && argc > 2) ? strtoull(argv[2], NULL, 10) : 0ULL;
    int count = is_urandom ? ((argc > 2) ? atoi(argv[2]) : 100)
              : is_hexfile ? 0
              : ((argc > 3) ? atoi(argv[3]) : 100);
    uint64_t cap_comps = is_urandom ? ((argc > 3) ? strtoull(argv[3], NULL, 10) : 160000ULL)
                       : is_hexfile ? ((argc > 3) ? strtoull(argv[3], NULL, 10) : 160000ULL)
                       : ((argc > 4) ? strtoull(argv[4], NULL, 10) : 160000ULL);
    const char *cert_dir = is_urandom ? ((argc > 4) ? argv[4] : NULL)
                         : is_hexfile ? ((argc > 4) ? argv[4] : NULL)
                         : ((argc > 5) ? argv[5] : NULL);
    uint64_t cap_wops   = cap_comps * C5_COMPS_WOPS;

    FILE *sfp = NULL;
    if (is_urandom) {
        sfp = fopen("/dev/urandom", "rb");
        if (!sfp) { fprintf(stderr, "cannot open /dev/urandom\n"); return 1; }
    } else if (is_hexfile) {
        sfp = fopen(tag_or_file, "r");
        if (!sfp) { fprintf(stderr, "cannot open %s\n", tag_or_file); return 1; }
        char line[256];
        while (fgets(line, sizeof(line), sfp)) if (strlen(line) >= 64) count++;
        rewind(sfp);
    }

    int stop_stage = 0;
    if (!strcmp(mode, "P")) stop_stage = 1;
    else if (!strcmp(mode, "PC")) stop_stage = 2;
    else if (!strcmp(mode, "E_K0")) stop_stage = 3;
    else if (!strcmp(mode, "E_OSTEP")) stop_stage = 4;

    int n_wins = 0, n_overruns = 0, m_hist[16]; memset(m_hist, 0, sizeof(m_hist));
    uint64_t sum_p = 0, sum_c = 0, sum_es = 0, sum_ev = 0;
    uint64_t w_sum_p = 0, w_sum_c = 0, w_sum_es = 0, w_sum_ev = 0;
    uint64_t *win_comps = (uint64_t *)calloc((size_t)(count > 0 ? count : 1), sizeof(uint64_t));

    for (int i = 0; i < count; i++) {
        uint8_t seed32[32]; char seed_hex[65];
        if (is_urandom) {
            if (fread(seed32, 1, 32, sfp) != 32) { fprintf(stderr, "short urandom read\n"); return 1; }
        } else if (is_hexfile) {
            char line[256];
            int got = 0;
            while (fgets(line, sizeof(line), sfp)) { if (cli_parse_hex32(line, seed32)) { got = 1; break; } }
            if (!got) break;
        } else if (is_sha3csv) {
            cli_sha3_256_label(tag_or_file, (uint64_t)i, seed32);
        } else {
            cli_sha3_256_label("hashsmash-v22", seed_start + (uint64_t)i, seed32);
        }
        cli_hex32(seed32, seed_hex);
        SeedResult r;
        solve_seed(seed32, static_p_wops, cap_wops, stop_stage, &r);
        r.comps_tot = r.wops_tot / C5_COMPS_WOPS;
        r.comps_p   = g_wops_p / C5_COMPS_WOPS;
        r.comps_c   = g_wops_c / C5_COMPS_WOPS;
        r.comps_es  = g_wops_es / C5_COMPS_WOPS;
        r.comps_ev  = g_wops_ev / C5_COMPS_WOPS;

        if (cap_wops > 0 && r.wops_tot > cap_wops) n_overruns++;
        sum_p += g_wops_p; sum_c += g_wops_c; sum_es += g_wops_es; sum_ev += g_wops_ev;
        if (r.m > 0 && r.m < 16) m_hist[r.m]++;
        if (r.win) {
            win_comps[n_wins++] = r.comps_tot;
            w_sum_p += g_wops_p; w_sum_c += g_wops_c; w_sum_es += g_wops_es; w_sum_ev += g_wops_ev;
            if (cert_dir) {
                char path[512];
                snprintf(path, sizeof(path), "%s/pair_t%04d_m%d_%.12s.bin", cert_dir, i, r.m, seed_hex);
                FILE *fp = fopen(path, "wb");
                if (fp) { fwrite(r.msgA, 1, 271, fp); fwrite(r.msgB, 1, 271, fp); fclose(fp); }
            }
        }
        if (is_csv) {
            char hex[65]; hex[0] = '\0';
            if (r.win) cli_hex32(r.dig, hex);
            printf("SEED,%d,%s,%d,%llu,%llu,%llu,%llu,%llu,%llu,%d,%d,%d,%d,%llu,%s\n",
                   i, seed_hex, r.win, (unsigned long long)r.wops_tot,
                   (unsigned long long)r.comps_tot, (unsigned long long)r.comps_p,
                   (unsigned long long)r.comps_c, (unsigned long long)r.comps_es,
                   (unsigned long long)r.comps_ev, r.nin, r.d0, r.m, r.dw,
                   (unsigned long long)r.r2hits, hex);
        } else if (!strcmp(mode, "RUN") && i < 20) {
            printf("trial %3d (%.12s): %s | nin=%2d d0=%2d cf=%4d m=%2d dw=%2d r2=%5llu | Tot=%7llu (P=%4llu C=%6llu Es=%5llu Ev=%6llu)\n",
                   i, seed_hex, r.win ? "WIN " : "MISS", r.nin, r.d0, r.tot_cf, r.m, r.dw,
                   (unsigned long long)r.r2hits, (unsigned long long)r.comps_tot,
                   (unsigned long long)r.comps_p, (unsigned long long)r.comps_c,
                   (unsigned long long)r.comps_es, (unsigned long long)r.comps_ev);
        }
    }
    if (sfp) fclose(sfp);

    if (stop_stage > 0) {
        printf("PMU_WOPS %s n=%d P=%llu C=%llu Es=%llu Ev=%llu overruns=%d\n",
               mode, count, (unsigned long long)sum_p, (unsigned long long)sum_c,
               (unsigned long long)sum_es, (unsigned long long)sum_ev, n_overruns);
        free(win_comps);
        return 0;
    }

    printf("\n=== SHA3_R5_SOLVER RESULTS (%d/%d VERIFIED 5-ROUND SHA3-256 COLLISIONS, overruns=%d) ===\n",
           n_wins, count, n_overruns);
    printf("PMU_WOPS ALL n=%d P=%llu C=%llu Es=%llu Ev=%llu\n",
           count, (unsigned long long)sum_p, (unsigned long long)sum_c,
           (unsigned long long)sum_es, (unsigned long long)sum_ev);
    if (n_wins > 0) {
        uint64_t wp = w_sum_p / (uint64_t)n_wins / C5_COMPS_WOPS;
        uint64_t wc = w_sum_c / (uint64_t)n_wins / C5_COMPS_WOPS;
        uint64_t wes = w_sum_es / (uint64_t)n_wins / C5_COMPS_WOPS;
        uint64_t wev = w_sum_ev / (uint64_t)n_wins / C5_COMPS_WOPS;
        printf("Win stage means (comps): P=%llu  C=%llu  Es=%llu  Ev=%llu  Tot=%llu\n",
               (unsigned long long)wp, (unsigned long long)wc, (unsigned long long)wes,
               (unsigned long long)wev, (unsigned long long)(wp + wc + wes + wev));
    }
    printf("m histogram: m10=%d  m11=%d  m12=%d  m13=%d\n", m_hist[10], m_hist[11], m_hist[12], m_hist[13]);
    static const uint64_t caps[10] = {120000, 140000, 150000, 155000, 160000, 165000, 170000, 180000, 200000, 240000};
    for (int ci = 0; ci < 10; ci++) {
        if (caps[ci] > cap_comps) continue;
        int w = 0; for (int i = 0; i < n_wins; i++) if (win_comps[i] <= caps[ci]) w++;
        int pm = (count > 0) ? (1000 * w / count) : 0;
        printf("  CAP = %6llu comps: %3d/%d = %3d.%d%% wins\n",
               (unsigned long long)caps[ci], w, count, pm / 10, pm % 10);
    }
    free(win_comps);
    return 0;
}
```
