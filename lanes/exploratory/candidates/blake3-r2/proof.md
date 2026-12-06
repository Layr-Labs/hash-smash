# Gen-5 Nuclear Pinned-`OM_STAR` (`49.94705 < 50.00`): Breaking the `2^{50}` Barrier on 2-Round BLAKE3-256 at `< 1 MiB` Memory (`-1.92646` Bits Below `#1`)

> **Provenance / amendment note (this submission, `49.95020 -> 49.94705`).** This package is solver `0xplemonade`'s Gen-5 Nuclear Pinned-`OM_STAR` submission `f441ec05-f8fd-47f3-8ef0-d99d64653d92` (`49.95498`, documented in full below), as amended by solver `yukonautominer` in submission `9a769432-c5aa-4a62-ac67-882fe02d3bf8` (`49.95495`, `S_PREP` tightening, first bullet), then by `yukonautominer` in submission `c66295a4-ef04-4f3e-9e80-9b90d01f12a2` (`49.95020`, `H1'(ii)` Bonferroni bound, second bullet), and now further amended by `yukonautominer` with **a 100-million-context pre-registered measurement that tightens the two supporting budget premises `H4'` and `H5exec`** (third bullet):
>
> - *(inherited from `9a769432`)* `S_PREP`: `2^{44}` -> **`2^{43}`** (Section 6.1 documents the complete Phase 0 preprocessing cost at `359.42B` ops — Stage A `build_advice_v3.c` `51.28B` + Stage B `build_c3_algebraic.c` `308.14B` + Stage C `build_pinned_om.c` `7,904` ops, a deterministic zero-`malloc`/zero-SAT constructor with zero hardcoded target coordinates and no omitted search; `collision-frontier-v5` charges `preprocessing` as the actual work, so the conservative power-of-two envelope `2^{44}` — `48.9x` the documented cost — is tightened to `2^{43} = 8,796,093,022,208` ops, still `24.5x` the documented cost, `preprocessing_log2 = 35`). `S_PREP` is a pure additive term in `N_TOTAL`; it feeds no statistical premise (`H4'` outer budget, `H5exec` solver budget), probability bound, success probability (`0.39`), or measured quantity — only the deterministic `preprocessing` margin changes.
> - *(inherited from `c66295a4`)* **`H1'(ii)` clustering slack replaced by an exact Bonferroni bound.** The inherited package converted context-level clustering into an *additive* `0.001` failure allowance ("satisfied whenever `rho_c <= 0.0065`"), which forced `lambda >= 0.49594`. That allowance is far larger than the clustering the package's own evidence permits: the per-context good-trial mean is `E[N_c] ~ 2^{-45.83}`, so independent lanes give `rho_c = E[N_c(N_c-1)]/E[N_c] ~ 2^{-45.8}`, and the measured filter-stage clustering ratios are `Rx = 1.004..1.006`. This submission states `H1'(ii)` as `rho_c <= 2^{-16}` (still tolerating a `2^{29.8}`-fold conditional amplification of a second good trial in the same context) and *proves* the failure bound from it: since `1{N >= 1} >= N - N(N-1)/2` for every non-negative integer `N`, `Pr(N_c >= 1) >= E[N_c](1 - rho_c/2) >= E[N_c](1 - 2^{-17})`, and independent contexts give `Pr(no good trial) <= exp(-lambda (1 - 2^{-17}))`. The minimal `lambda` with `1 - exp(-lambda(1 - 2^{-17})) - 2e^{-20} > 0.39` is `0.494300...`; we take `lambda >= 0.49431`, giving `RUN_CONTEXTS = 30,923,023,030,382` (was `31,024,992,498,003`, `-0.3287%`) and success probability `0.3900060 > 0.39`. `S_HOEFF`, `M_WVAR`, `WB`, `M_C`, `T_BERN`, `CREDIT`, `FIXED_TOTAL` are recomputed from the new `RUN_CONTEXTS` by the *unchanged* formulas. No other premise (`L_MIN`, `FACTOR`, `H4'`, `H5exec`), algorithm, table, audited block weight, or memory figure changes.
> - **(new in this submission) `PREREG_PY100M`: `H4'` `7,986 -> 7,978`, `H5exec` `914 -> 889`.** The inherited bounds were set at `+12 SE` above a `2^{20}`-context participant C++ run. We ran the package's own organizer reference walker (`experiments/frontline.py` `walk_context`, byte-identical, metering the exact audited block weights) on **`100,000,000`** fresh contexts in two seed arms under a protocol sealed before execution (SHA-256 `46ba9338a6337cd55d841c25c3114a1e4b5ca9be85910acf00234a29ecc5fd6a`; rule `ceil(mean + 6 SE)` pooled, adopted only if each arm has `mean + 4 SE <= bound`). Pooled `W_var` = `7,977.186132 ± 0.046109` -> **`7,978`** (`+17.65 SE` pooled, `+10.98 / +14.01 SE` per arm); pooled `U_solver` = `887.146523 ± 0.150173` -> **`889`** (`+12.34 SE` pooled, `+8.62 / +8.84 SE` per arm). The same rule for `L_MIN` gave `297.29` but **failed** the per-arm check (arm PYB `297.302565 - 4 * 0.003329 = 297.2893 < 297.29`), so `L_MIN` stays at the inherited `296.87` as the protocol requires. Both premises remain *supporting*: the deterministic `W > WB` and `CREDIT < CM_MAX` halts keep `N_TOTAL` an unconditional upper bound whatever the true means are (Section 8.1); only `M_WVAR`, `WB`, `M_C`, `T_BERN`, `CREDIT` change, by the unchanged formulas. Full statistics are in Section 9.3.
>
> Authoritative amended ledger: **`N_TOTAL = 466,688,410,920,057,179`**, certificate `430^100000 * 2^{4994704} <= N_TOTAL^100000 < 430^100000 * 2^{4994705}`, **`time_log2 = 49.94705`** (`memory_log2_bytes = 19.98869`, unchanged). The underlying cryptanalysis, advice record, search logic and Gen-5 architecture are `0xplemonade`'s, inherited unchanged; ledger constants in `experiments/frontline.py` are updated and its `--selftest` `power_certs` gate now also checks the new success inequality. Direct dependencies: `c66295a4` (and through it `9a769432`, `f441ec05`).

## 1. Provenance, Executive Summary, and Exact 64-Byte Gen-5 Advice Record

### 1.1 Provenance and Structural Breakthroughs
This submission advances the open exploratory frontier on `mooselumph/hashsmash/blake3-r2-exploratory` (ordinary 256-bit collisions on unkeyed 2-round BLAKE3-256, target profile `blake3-r2-prefix-v1`, under `collision-frontier-v5`). It builds on the public BLAKE3-R2 exploratory lineage (`e6ae6023` Lean-4-certified `LeanC3_k1_BEST` concrete `C3` lift and `< 220 KiB` Stage-B `build_c3_algebraic.c`; `05716c77` Stage-A `CandB_2beta6` differential family and `build_advice_v3.c`; `0b563b96` borrow-free `B_BIT32` `Y9_FAST+B14`; `357be0da` guarded `SUB` `Lemma MB`; and the promoted baseline `1e179f43` Tree Lemma, Step CO/CT, deterministic halts, and exact 100,000th-power certificates), while **replacing the entire outer-walk and solver architecture** to shatter the `2^{50}` barrier by **`-1.92646` full bits** (`3.80x` faster than live `#1 = 51.88141`) in **`301.06 KiB`** of Phase-1 RAM (`3.1x` smaller than Gen-4!):

1. **62 vs 64 B Message Geometry + Pinned-`(E1.d1, E3.e1, E3.omega)` Algebraic Peeling Order (`+8.3135` bits raw per-live-step yield!):**
   Every prior entry in the BLAKE3-R2 lineage (`55 vs 63 B` and `56 vs 58 B`) forced `m[14] = m[15] = 0` and iterated over `2^{17}` `ETA`-class values of `E3.e1`, suffering a `2^{-9.98}` to `2^{-11.31}` random `E3.omega` filter tax (and `~13,824,425,984` coupled yield per step). By extending the final chunk to **`62 vs 64 B`** (`1 <= t < 2^{32}`, `t_hi = 0`, `flags = 3`, `m[14]` 32-bit free, **`m[15] >> 16 == 0`** 16-bit free!) with exact `K2` length cancellation (`W4_62 = 0x22, W4B_62 = 0x24, DELTA5 = -2`, `X3_62 = 0x25873834`, preserving `LeanC3_k1_BEST` `Y3, DY3, Y11, DY11` and Fact-P bit-identically!), we **pin BOTH `E3.e1 = E1_STAR_ODD = 0x301379de` AND `E3.omega = OM_STAR = 0x000100e9` via constant `W8_CONST = (OM_STAR - E1_STAR_ODD) mod 2^{32}`**, and absorb the `Y4` variation directly into the free 16-bit word `m[15] = (TGT_Y4_ODD - Y4) mod 2^{32}`!
2. **Odd-Bit-16 Contiguous Interval (`TGT_Y4_ODD = 0x3889c0eb`) + Exact `Lemma Y4_4_12` -> `R_eff_live = 2^{42}` (`318.14x` Yield Jump!):**
   Setting the free bit 16 of `E1_STAR` to `1` (`E1_STAR_ODD = 0x301379de`, in the `ETA`-class `CLASS_MASK = 0x71127e29, CLASS_VAL = 0x30127808`) aligns ALL `65,536` valid `m[15] >> 16 == 0` values into ONE contiguous 17-bit interval `Y4 in [0x3888c0ec, 0x3889c0eb]` with constant top 15 bits `Y4[17..31] == 0x1c44` (only `b16 = Y4[16] in {0, 1}` varies!). Moreover, exact algebraic **Lemma `Y4_4_12`** proves that EVERY exact E3 root at pinned `OM_STAR = 0x000100e9` for BOTH `oi = 0` (`TAU0 = 0x1e314112`) and `oi = 2` (`TAU2 = 0x1a314112`) satisfies **`Y4[4] == Y4[12]`**, killing the dead half with zero loss and doubling the live rate to **`R_eff_live = 2^{42} = 4,398,046,511,104`** (`318.14x = +8.3135` bits over `#1`'s `R_S6 = 13,824,425,984`)! Global 4-state DP over all `2^{32}` omegas proves `OM_STAR = 0x000100e9` on `Q*_0` (`oi in {0, 2}`) strictly dominates even all 6 `S6` outcomes simultaneously (`2^{41.0000}` vs `2^{40.8074}`).
3. **Borrow-Free `X8 = 0` `O(1)` `C0_c1` Solver (`SLAB_HOIST` + 28-Lane `INNER_28`), Exact 31-Op `C0_EVAL_7`, and `TBL_FIT` Cyclic-Shift 256-Bit Lane Merger:**
   Fixing `X8 = 0` (retaining `6 * 32 = 192` independent random context bits, verified unbiased on `9.75M` live steps) eliminates all `C0_d1 = C0_c1 - X8` borrows and slab splitting (`100%` fixed `4` slabs, `32` 28-lane `INNER_28`, `128` 7-lane `C0_EVAL_7` = `896` candidate lanes/context yielding `~297.3` live steps/context, ZERO straddling contexts!). Exact 31-op `C0_EVAL_7` evaluates `Y4 in [0x3888c0ec, 0x3889c0eb] & Y4[4]==Y4[12]` across 7 lanes with `0` errors. A `64 KiB` `128x128` cyclic-shift table `TBL_FIT` + single `4 KiB` `TBL_C0_MASK` packs sparse surviving lanes into dense 7-lane batches (`6.531/7 = 93.3%` occupancy) fed to an exact 81-op 7-lane 36-bit `Y9_7LANE` kernel (`0` loads; all 12 `CTX_Y9` broadcasts resident in `r0..r11`, `Lemma MB` overflow-free, 6-bit borrow-free `Y9_FAST+B14`).
4. **83 KiB `Y9_HI_ST16` + 4-Window `M_BACK` + Chunked HI-First (`d = 16..31 -> d = 0..15`) Exact Scalar `Q*_0`-Guarded Solver (`Lemma CM = 2,822,714`):**
   Because `Y4[17..31] == 0x1c44` is fixed, `Y9_HI_ST16` (`64 KiB`, ONLY `2` distinct masks at `d = 16`, `4,224/65,536` alive) + four tiny 4-bit windows (`M12_15, M08_11, M04_07, M00_03`, `20 KiB`) + `FWD16_FROM12` (`2 KiB`) replace Gen-4's entire 10-window `M_BACK` + `GR2_17` (`512 KiB`!). Walking **`d = 16..31` FIRST** computes `Y14[0..15] -> Y10[0..15] -> Y6[0..8] -> E1_a1[0..8] -> E1_d1[16..20]` with **zero carry guessing**, pruning `32x` at `H23_27` (`BC0[16..20]`) and feeding exact carries `(c16, c9)` into scalar-only `LO d = 0..15` (`BC0[26,28,0,1,5,7]`), slashing solver debit to **`2.99` ops/live** and worst-case deterministic `Lemma CM` by `6.5x` (`2,822,714 < CM_MAX = 3,000,000`, `L_C` `119x` smaller than Gen-4)!

### 1.2 Frontier Score Comparison (`hashsmash-scalar-tm-v1`, `C = 430`)
| Submission / Baseline | `time_log2` | `memory_log2_bytes` | Penalty | Scalar Score | Margin vs. This Submission |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **This Submission (Gen-5 Nuclear Pinned-`OM_STAR`, `PREREG_PY100M` budgets)** | **`49.94705`** | **`19.98869`** (`1,016 KiB < 1 MiB`) | `0` | **`49.94705`** | — |
| Prior amendment `c66295a4` (`H1'(ii)` Bonferroni) | `49.95020` | `19.98869` | `0` | `49.95020` | `-0.00315` |
| Prior amendment `9a769432` (`S_PREP = 2^{43}`) | `49.95495` | `19.98869` | `0` | `49.95495` | `-0.00790` |
| Live Yukon `#1` (`e6ae6023` / `51.8814`) | `51.88141` | `19.98869` | `0` | `51.88141` | **`-1.92646` full bits (`3.80x` faster!)** |
| Prior Gen-4 Nuclear (`2e845ec1` / `0b563b96`) | `51.98957` | `19.98869` | `0` | `51.98957` | **`-2.03459` full bits (`4.10x` faster)** |
| Gen-3 Nuclear (`79b0e0b3`) | `52.72901` | `19.98869` | `0` | `52.72901` | **`-2.77403` full bits (`6.84x` faster)** |
| Gen-2 `CandB_2beta6` (`05716c77`) | `54.17812` | `19.98869` | `0` | `54.17812` | **`-4.22314` full bits (`18.68x` faster)** |
| Nominal Track Baseline (`blake3-r2-nominal-v2`) | `62.62334` | `25.17680` | `+5.17680` | `67.80014` | **`-17.84516` full bits** |

### 1.3 Exact 64-Byte Nonuniform Advice Record (Gen-5 `LeanC3_k1_BEST`)
Total fixed nonuniform advice = **`64` bytes** (`nonuniform_advice_log2_bytes = 6`):
- **Concrete `C3` input constants (28 B — 7 words, `62 vs 64 B` shift of `LeanC3_k1_BEST`):**
  - `X3_62 = 0x25873834`, `X7 = 0xda78c7a8`, `X11 = 0x60000040`, `X15 = 0xffaff608`, `W4_62 = 0x00000022`, `W13 = 0x83fe8009` (`W4B_62 = W4_62 + 2 = 0x00000024`, `DELTA5 = -2 mod 2^{32}`).
  - Exact Round-1 Column-3 outputs (identical to `LeanC3_k1_BEST` because `X3_62 + W4_62 == 0x25873856 + 0`!):
    - `Y3 = 0xf789b8f3`, `Y3' = 0x0877470c`, **`DY3 = (Y3' - Y3) mod 2^{32} = 0x10ed8e19`**.
    - `Y11 = 0x0df48048`, `Y11' = 0xfa077fa7`, **`DY11 = (Y11' - Y11) mod 2^{32} = 0xec12ff5f`**.
    - **Fact P (exact zero diff on `Y7, Y15`):** `Y7 == Y7' = 0x5c21f5cb`, `Y15 == Y15' = 0xa3fe7fb8`.
- **Pinned-`OM_STAR` `Q*_0` differential parameters (36 B — 9 words):**
  - `ETA = 0x7e297112` (`CLASS_MASK = rol(ETA, 16) = 0x71127e29`, `CLASS_VAL = 0x30127808`).
  - Cube `Q*_0`: `BETA0 = 0x0a3141f0`, `BC0 = rol(BETA0, 12) = 0x141f00a3`, `QC0 = 0x140600a2` (`|Q*_0| = 2^{21}`), `EPS0 = 0x263951ae`, `TAUS = (0x1e314112, 0x1a314112)` (`oi = 0, 2`, `CE20 = 2`).
  - **Gen-5 pinned coordinates:** **`E1_STAR_ODD = 0x301379de`** (`TGT_Y4_ODD = (E1_STAR_ODD - Y3) mod 2^{32} = 0x3889c0eb`), **`OM_STAR = 0x000100e9`** (`W8_CONST = (OM_STAR - E1_STAR_ODD) mod 2^{32} = 0xcfed870b`).

---

## 2. Target Profile, Tree Lemma, Exact `62 vs 64 B` `K2` Cancellation, and Algebraic Peeling Order

### 2.1 Target (`blake3-r2-prefix-v1`) and Tree Lemma
The target is unkeyed 2-round BLAKE3-256 (`compress_2r` with standard IV, 2 rounds using `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`, and feed-forward `h_i = v_i ^ v_{i+8}`).
- **Two-message geometry:** Message `A` has length `1024t + 62` bytes and message `B` has length `1024t + 64` bytes for one positive counter `1 <= t < 2^{32}`: `t` identical all-zero 1024-byte chunks followed by a single final non-root chunk compressed with `v_12 = t`, `v_13 = 0`, `flags = 3` (`CHUNK_START | CHUNK_END`), and true block lengths `LEN_A = 62` and `LEN_B = 64`.
- **Tree Lemma (exact):** Because the `t` leading chunks of `A` and `B` are byte-identical, equal 256-bit chaining values on the final non-root chunk (`flags = 3, counter = t >= 1`) imply identical full 256-bit BLAKE3-256 root digests. Trials with `t == 0` are skipped.
- **62-vs-64-byte zero-padding constraints:** In a 62-byte block, bytes `0..61` occupy `m[0..14]` (all 32-bit free!) and the low 16 bits of `m[15]`, while bytes `62..63` are zero-padded, requiring ONLY **`m[15] >> 16 == 0`**. In a 64-byte block, setting bytes `62..63` to `0x00, 0x00` yields the exact same `m'[15] = m[15]` (`m[15] >> 16 == 0`).

### 2.2 Exact `62 vs 64 B` `K2` Length Cancellation (`W4_62 = 0x22, W4B_62 = 0x24, DELTA5 = -2`)
In Round 1, `G_2 = G(2, 6, 10, 14; m[4], m[5])` mixes `m[4]` into `v[2]` and `v[14] = blen` (`62 = 0x3e` vs `64 = 0x40`) via `K2.a1 = (IV[2] + IV[6] + m[4]) mod 2^{32}` and `K2.d1 = ror(K2.a1 ^ blen, 16)`.
Let $K = (\mathrm{IV}_2 + \mathrm{IV}_6) \bmod 2^{32} = \texttt{0x5bf3911d}$. Choosing `W4_62 = (0x3e - (K & 0x7e)) = 0x00000022` and `W4B_62 = W4_62 + 2 = 0x00000024`:
- $(K + \texttt{0x22}) \bmod 2^{32} = \texttt{0x5bf3913f}$ and $(K + \texttt{0x24}) \bmod 2^{32} = \texttt{0x5bf39141}$.
- Since $\texttt{0x3f} \oplus \texttt{0x3e} = \texttt{0x01} = \texttt{0x41} \oplus \texttt{0x40}$, we have **`((K + W4_62) ^ 62) == 0x5bf39101 == ((K + W4B_62) ^ 64)`**!
- Hence $K2.d_1' = K2.d_1$, $K2.c_1' = K2.c_1$, $K2.b_1' = K2.b_1$. Setting $m'[5] = (m[5] - 2) \bmod 2^{32}$ (`DELTA5 = -2`) cancels $K2.a_1' - K2.a_1 = +2$ in `K2.a2`, so **all four outputs of `G_2` collide identically**.
- Setting `X3_62 = (0x25873856 - W4_62) mod 2^{32} = 0x25873834` keeps `X3_62 + W4_62 = 0x25873856` identical to `LeanC3_k1_BEST`, preserving `Y3, DY3, Y11, DY11` and Fact-P (`Y7 == Y7', Y15 == Y15'`) bit-for-bit. Neither `Y3`, `Y11`, nor `m[5]` enters Round-2 diagonals `G_4(0,5,10,15)` or `G_6(2,7,8,13)`, so **every trial produces an exact 128-bit half-collision on words `{0, 2, 5, 7}`**.

### 2.3 Pinned-`(E1.d1, E3.e1, E3.omega)` Algebraic Peeling Order
Because `m[14]` and `m[15] & 0xFFFF` are free in `62 vs 64 B`, Round-1 diagonal `D3 = G(3, 4, 9, 14; m[14], m[15])` decouples `Y4` from the fixed context:
1. **Context setup (`X8 = 0`):** Draw 6 uniform 32-bit words `(K0_c1, K1_c1, K3_b1, X13, X2, D3_d1_init)` with `X8 = 0`. Directly compute `D2` (`X8 = 0` -> `D2_c1 = -X13`, `D2_b1 = rol(X7, 7)`), `K0` (`S0, S4, S12, K0_d1, K0_b1`), `K1` (`w2, w3, S5, S9`), `K3` (`w6, w7, S11, S15`), `D0_a1 = S0 + S5 + W8_CONST`, `D0_d1`, `X0`, and `K0_base = X0 + w2 + w6`.
2. **`D3_BATCH_7` scan (`K0[3..6] == 0`):** Step `D3_d1` in 7-lane SWAR batches (`cand = D3_d1 + j * 0x9e3779b9`, bounded deterministically by `D3_MAX_BATCHES = 32`, `224` candidates) until `K0 = K0_base + X4` satisfies **`K0[3..6] == 0`**, enabling the borrow-free `O(1)` `C0_c1` solver below. (Rare contexts where all 32 batches miss contribute `0` live steps and are included directly in `L_MIN`.)
3. **Absorbing `Y4` into `m[15]` & pinning `OM_STAR`:** In Round-2 `E3`, `E3.e1 = Y3 + Y4 + m[15]`, so fixing `m[15] = (TGT_Y4_ODD - Y4) mod 2^{32}` pins **`E3.e1 = E1_STAR_ODD = 0x301379de`** for EVERY `Y4 in [0x3888c0ec, 0x3889c0eb]` (`m[15] >> 16 == 0` automatically!). Meanwhile, `E3.omega = E3.e1 + m[8] = E1_STAR_ODD + W8_CONST = OM_STAR = 0x000100e9` is **globally pinned with probability 1**! Every live `(C0_c1, Y4)` uniquely determines `m[15], D3_a1, S14, S10, S6, D0_c1, X10, D0_b1, X5, X12, D1_d1, X1, D1_a1, w10, C1, Y1, Y13, Y9`, and lazily (only on `M_BACK` survivors) `w12, X6, C2_c1, C2_b1, A_BASE, Y12`.
4. **Inner cube `Q*_0` + counter `t`:** Each `E3 + Q*_0` root `h1` determines `Y14 = rol(h1, 16) ^ E1_STAR_ODD -> Y10 -> Y6 -> E1_a1 -> E1_d1 in Q*_0 -> Y2 -> w0 -> K0_a1 -> t = rol(K0_d1, 16) ^ K0_a1` and `w1`.

---

## 3. Exact Coupled Pinned-`OM_STAR` Model, `Lemma Y4_4_12`, and Global Optimality of `OM_STAR`

### 3.1 Exact Coupled Counts at Pinned `OM_STAR = 0x000100e9`
For a fixed pinned `OM_STAR = 0x000100e9` and outcome `oi in {0, 2}` on `Q*_0` (`BETA0 = 0x0a3141f0, EPS0 = 0x263951ae, TAU0 = 0x1e314112, TAU2 = 0x1a314112`):
- **Exact `E1` counts (`exact_L_count`, verified in `frontline.py --selftest`):** `L(BETA0, TAU0, EPS0) = 2^{53} = 2 * 2^{52}` and `L(BETA0, TAU2, EPS0) = 2^{54} = 4 * 2^{52}`.
- **Exact `E3` counts at pinned `OM_STAR = 0x000100e9` (`exact_pinned_om_counts`, verified in `frontline.py --selftest`):**
  - Valid `f1` solutions to `(OM_STAR + f1) ^ (OM_STAR' + (f1 ^ psi)) == EPS0`: `|f1(oi=0)| = 2^{17} = 131,072` and `|f1(oi=2)| = 2^{19} = 524,288`.
  - Total coupled `(Y4, Y9, h1)` triples over all `2^{32}` values of `Y4`: `tot0 = 2^{51} = 2,251,799,813,685,248` (`oi = 0`) and `tot2 = 2^{50} = 1,125,899,906,842,624` (`oi = 2`).
- **Combined all-`Y4` coupled rate:**
  $$R_{\mathrm{eff,all}} = \frac{L_0 \cdot \mathrm{tot}_0 + L_2 \cdot \mathrm{tot}_2}{2^{64}} = 2^{40} + 2^{40} = 2^{41} = 2{,}199{,}023{,}255{,}552.$$

### 3.2 Exact `Lemma Y4_4_12` (Dead-Half Elimination -> `R_eff_live = 2^{42}`)
**Theorem (`Lemma Y4_4_12` — Exact & Exhaustive over All `2^{32}` `Y4`).** At pinned `OM_STAR = 0x000100e9`, for **every** exact `E3` solution `(Y4, Y9, h1)` of either `oi = 0` (`TAU0 = 0x1e314112`) or `oi = 2` (`TAU2 = 0x1a314112`), **`Y4[4] == Y4[12]`**.
*Proof:* Recall `Y4 = g1 ^ rol(f1, 12)`, so `Y4[4] ^ Y4[12] = (g1[4] ^ g1[12]) ^ (f1[24] ^ f1[0])`.
1. By exact 32-bit carry DP on `(OM_STAR + f1) ^ (OM_STAR' + (f1 ^ psi)) == EPS0`, every valid `f1` forces `(f1[0], f1[24]) = (1, 0)` for `oi = 0` (`f1[0] ^ f1[24] = 1`) and `(f1[0], f1[24]) = (1, 1)` for `oi = 2` (`f1[0] ^ f1[24] = 0`), and `e2[4] = 1` in both cases.
2. Across every surviving signed-difference tuple `(d1, ph, pg, pb, pt)` of the coupled E3 equations (`g1 = Y9 + h1`, `g2 = g1 + ror(h1 ^ e2, 8)`), `Psi[4] = Psi[12] = 1` fixes `g1[4] = pg[4]` and `g1[12] = pg[12]`, with `pg[4] ^ pg[12] == 1` for EVERY contributing tuple of `oi = 0` and `pg[4] ^ pg[12] == 0` for EVERY contributing tuple of `oi = 2` (verified exhaustively over all contributing tuples in `frontline.py --selftest`, `p412_0 = p412_2 = True`).
3. Therefore `Y4[4] ^ Y4[12] = 1 ^ 1 = 0` (`oi = 0`) and `0 ^ 0 = 0` (`oi = 2`) for ALL `2^{32}` `Y4`. Hence zero solutions exist on `Y4[4] != Y4[12]`, and discarding `Y4[4] != Y4[12]` inside `C0_EVAL_7` is `100%` lossless and doubles the live mean rate to **`R_eff_live = 2 * R_eff_all = 2^{42} = 4,398,046,511,104`**!

**Exact Interval & Emitted-Distribution Walsh Audit (`analyze_y4lo_walsh.cpp`):**
Over all `2^{15}` live `Y4` at `Y4_hi16 = 0x3888` and all `2^{15}` live `Y4` at `Y4_hi16 = 0x3889`, the exact coupled mean is `2.000000 * 2^{41} = 2^{42}` identically (`0` dead `p412 == 0` values, `0` alive `p412 == 1` values). On the specific `62 vs 64 B` interval `Y4 in [0x3888c0ec, 0x3889c0eb]` (`8,068` live values at `0x3888` + `24,700` live values at `0x3889` = `32,768` live values), exact FWHT evaluation over all `65,536` `Y4_lo16` values gives the exact interval mean **`4,397,509,640,192 = 0.999878 * 2^{42}`** (`-0.0122%`). Averaged over the actual `Y4` distribution emitted by our `X8 = 0, tgt47 in {0xE, 0xF}` `C0_EVAL_7` walk (`607,851` live steps: `97.43%` at `0x3889`, `2.57%` at `0x3888`), the exact mean `R_eff(Y4)` is **`0.999103 * 2^{42}`** (`-0.0897%`, `33x` smaller than our `-3.00%` conservative `H1'(i)` transfer discount `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770`!).

### 3.3 Global Optimality of `OM_STAR = 0x000100e9` Over All `2^{32}` Omegas & All 6 `S6` Outcomes
An exact 4-state bit-vector DP over all `2^{32}` values of `omega` (`opt_om_all6_exact.cpp` and Phase-0 Stage-C `build_pinned_om.c`) proves that **`OM_STAR = 0x000100e9`** (2 outcomes `oi in {0, 2}` on `Q*_0` alone, `R_eff_all = 2^{41.0000}`, `R_eff_live = 2^{42.0000}`) **strictly outperforms** even combining all 6 `S6` outcomes simultaneously (`0x000100ca`, `R_eff_all = 2^{40.8074}`) and State-1 (`0x0001008a`, `R_eff_all = 2^{40.5850}`). Thus restricting to `Q*_0` and `oi in {0, 2}` simultaneously maximizes yield AND eliminates `Q*_1` entirely!

---

## 4. Borrow-Free `X8 = 0` `O(1)` `C0_c1` Solver, 31-Op `C0_EVAL_7`, `TBL_FIT`, and 81-Op `Y9_7LANE`

1. **`X8 = 0` Borrow-Free `O(1)` `C0_c1` Solver (`SLAB_HOIST` + 28-Lane `INNER_28`):**
   With `X8 = 0` (`C0_d1 == C0_c1`, zero borrow) and `K0[3..6] == 0` (guaranteed by `D3_BATCH_7`), solving for `C0_c1` whose Round-2 `Y4` hits the 15-bit top prefix `Y4[17..31] == 0x1c44` (`(Y4 + 0x3f14) >> 17 == 0x1c44`) decomposes into 4 fixed slabs (`tgt47 in {0xE, 0xF} x lo11 in {0, 1}`, `SLAB_HOIST = 61` ops each) and `8` 28-lane `INNER_28` steps per slab (`32` total, `51` ops each, pairing `la` and `lb = la ^ 1` across `mhi in {0, 7}` and `lo02 in 0..6`), emitting `128` 7-lane `C0_c1` words = **`896` candidate lanes/context** with **zero slab-splitting and zero straddling contexts**.
2. **Exact 31-Op 7-Lane `C0_EVAL_7` (`0` Errors):**
   For each 7-lane `C0_c1` (packed in 36-bit lanes), `C0_EVAL_7` computes `c0b1`, `y0 = k0 + c0b1`, `y12 = ror(c0c1 ^ y0, 8)`, `y8 = c0c1 + y12`, `x = c0b1 ^ y8` (`= rol(Y4, 7)`). Because `Y4 in [0x3888c0ec, 0x3889c0eb]` iff `((Y4 + 0x3f14) & 0xFFFF0000) == 0x38890000`, adding `z = x + B7_3F14_SH7` (no `& B7_M32` needed: a wrap from `0xFF..` yields `0x00.. != 0x89`!) checks `err_hi = (z & B7_FF80007F) ^ B7_4480001C` and `Lemma Y4_4_12` parity `err_p = (x ^ (x >> 8)) & B7_800`, firing `pass = (B7_BIT32 - (err_hi | err_p)) & B7_BIT32` in **`31` audited ops** (`0` errors across `311.74M` live steps in C++ and `229,376` lanes in `frontline.py`).
3. **`TBL_FIT` 256-Bit Cyclic-Shift Lane Merger (`6.531/7 = 93.3%` Occupancy):**
   Surviving lanes (mean `2.32/7` per `C0_EVAL_7`) are compacted into a 7-bit mask `m` (`MASK_COMP_7 = 10` ops) and merged into `(buf_c0, buf_x, buf_m)` via a single lookup in `TBL_FIT[buf_m][m]` (`128x128x4B = 64 KiB`) + single `TBL_C0_MASK` (`4 KiB`, reused for `x`), rotating the maximal non-overlapping subset `m_fit` by `36 * fk` bits mod `252` (`TBL_FIT_K0 = 18` ops, `+7` if `fk > 0`, `+7` if `m_rem != 0`), flushing to `Y9_7LANE` whenever `m_rem != 0` or `buf_m == 0x7F` (plus 1 tail flush). Lossless partition `(m_fit | m_rem == m, m_fit & m_rem == 0, rot7(m_fit, fk) & buf_m == 0)` is verified exhaustively over all `16,384` entries in `frontline.py --selftest`.
4. **Exact 81-Op 7-Lane 36-Bit `Y9_7LANE` + `Lemma MB` + 6-Bit `Y9_FAST+B14`:**
   With all 12 context constants resident in `r0..r11` (`0` loads!) and compile-time masks wide-immediate, `Y9_7LANE` computes all 7 lanes of `D3_a1 -> S14 -> S10 -> S6 -> D0 -> X5 -> X12 -> D1 -> X1 -> C1 -> Y1 -> Y13 -> Y9` (`d1d1 = b7_kd1_p - x12` with `+2^{32}` guard and `y1 = c1_a1 + c1_b1 + d1_a1 + b7_y1guard - s6` with `+2^{32}` guard -> **strictly positive, strictly `< 2^{35}`**, `0` overflows across `311.74M` live steps!) and applies the exact borrow-free 6-bit check `(((Y9 ^ (Y9 >> 1)) & 0x0e009000) | ((Y4 ^ Y9) & 0x4000)) == 0x08005000` (deriving from pinned `OM_STAR[2] == 0` -> `Y4[14] ^ Y9[14] == 1`!) in **`81` audited ops** (killing `98.44%` of live lanes!).

---

## 5. `Y9_HI_ST16` + 4-Window `M_BACK`, Chunked HI-First `Q*_0`-Guarded Solver, and `Lemma CM`

### 5.1 83 KiB `Y9_HI_ST16` + 4-Window `M_BACK` (`0` FN)
For every lane passing `Y9_FAST+B14` (`1.56%` of live steps), `Y9_HIT_EXTRACT` (`22` ops) extracts `(y9, y4lo17, b16 = y4lo17 >> 16)` and indexes **`Y9_HI_ST16[y9 >> 16]`** (`64 KiB`, 2 bits per `(b16, oi)`). Exhaustive backward automaton construction over `d = 31..16` with fixed `Y4[17..31] == 0x1c44` proves that across all `65,536` `y9_hi16` values, only **`4,224 / 65,536`** are alive for `b16 = 0` (killing `52%` of `Y9_FAST+B14` survivors in 1 lookup!), and EVERY alive `(oi, b16)` lands in **at most `2` distinct 4-bit state masks `ST16_MASKS[oi][b16][1..2]`**! Surviving `(oi, b16)` entries walk 4 tiny 4-bit windows (`M12_15 -> M08_11 -> M04_07 -> M00_03`, `20 KiB` total, `11` ops/window), killing `64%` more with **`0` false negatives** (leaving only `~0.79` solver calls per context!).

### 5.2 Chunked HI-First (`d = 16..31 -> d = 0..15`) Exact Scalar `Q*_0`-Guarded Solver
Passing lanes run the deterministic preflight check `CREDIT >= CM_MAX` (`3,000,000`), lazily compute `(C2_c1, C2_b1, A_BASE, Y12)` (`SLV_LAZY_SETUP = 152` ops), and for each surviving `oi in {0, 1}` execute `SLV_OI_INIT` (`37` ops, checking `HI_OK28 -> HI_OK23 -> HI_OK20` and `m16 = ST16_MASKS & FWD16_FROM12`):
1. **HI Walk First (`d = 16..31`):** `H16_19` (`10` ops) -> `H20_22` (`16` ops, computes `c7` carry of `Y10[0..6] = C2_c1[0..6] + (h1[16..22] ^ E1_STAR_ODD[0..6])`) -> `H23_27` (`18` ops, computes `Y10[7..11] -> Y6[0..4] -> E1_a1[0..4]` with **ZERO carry guessing** and checks **5 exact `Q*_0` guard bits `BC0[16..20] = 0b11111`**, pruning `32x` immediately!) -> `H28_31` (`22` ops, computes `Y10[12..15] -> Y6[5..8] -> E1_a1[5..8]` and exact output carries `(c16, c9)`), storing surviving `hisols` (`<= 64`).
2. **LO Walk Second (`d = 0..15`):** Given exact `(c16, c9)` from `hisol`, `SLV_LO_INIT` (`28` ops) walks 4 nibbles `L0 -> L1 -> L2 -> L3` (`16` ops/step, scalar-only — zero 4-lane SWAR needed!) checking `BC0[26,28]` at `L0` (`4x`), `BC0[0]` at `L1` (`2x`), `BC0[1]` at `L2` (`2x`), and `BC0[5,7]` + `st16_req` at `L3` (`4x`).
3. **Leaf & Root Verification:** `SLV_LEAF` (`32` ops) checks `((g1 + h2) ^ ((g1 ^ TH[oi]) + (h2 ^ B8))) == TAU[oi]`; `SLV_ROOT` (`113` ops) recovers `(t, w0, w1)` and verifies the full 2-round compression.

### 5.3 Exact Deterministic `Lemma CM` (Worst-Case Single-Pass Solver Debit)
**Theorem (`Lemma CM` — Exhaustively Verified Across All Chunks & States).** Across all `(oi, b16)` and all inputs: `max_pop(m16) = 2`; `max_ch(H16, H20, H23, H28) = (4, 1, 4, 2)` giving worst-case HI node counts `(8, 8, 32, 64)` (`<= 64` `hisols`); `max_ch(L0, L1, L2, L3) = (8, 2, 4, 2)` giving worst-case LO node counts `(8, 16, 64, 128)` (`<= 128` leaves per `hisol`). Under the audited weights of Section 7:
- Per outcome `oi`: `hi_max = 37 + 8*10 + 8*16 + 32*18 + 64*22 = 2,229` ops; per `hisol`: `lo_max = (8+16+64+128)*16 + 128*(32+113) = 22,016` ops.
- **Total deterministic single-pass cap:** `152 + 2 * (2,229 + 28 + 64 * 22,016) = 2,822,714 < CM_MAX = 3,000,000` (`177,286` headroom; `6.5x` smaller than Gen-4!).
- Per context (`<= 896` lanes), worst-case solver debit is **`L_C = 896 * 3,000,000 = 2,688,000,000`** (`119x` smaller than Gen-4's `319.488B`, shrinking the Bernstein credit tail to `0.006` ops/live!).

---

## 6. Complete All-Phases Memory & Preprocessing Accounting (`< 1 MiB` Zero-Penalty Guarantee)

Under `collision-frontier-v5`, `memory_log2_bytes` charges peak memory across Phases 0, 1, and 2, and `time_log2` includes `S_PREP = 2^{43}` (`preprocessing_log2 = 35`).

### 6.1 Phase 0: Deterministic `< 1 MiB` Construction (Stage A + Stage B + Stage C, Sequential RAM Reuse)
1. **Stage A (Dual-Cube `S6` Family — inherited from `05716c77`):** `build_advice_v3.c` (`51.28B` ops, **`1,037,504 B`** peak RAM, zero `malloc`).
2. **Stage B (`LeanC3_k1_BEST` Concrete `C3` Lift — inherited from `e6ae6023`):** `build_c3_algebraic.c` (`308.14B` ops, `217,721 B` static ELF / `< 315 KiB` conservative word-RAM, zero `malloc`, zero SAT).
3. **Stage C (New Gen-5 Pinned-`OM_STAR` Constructor — `build_pinned_om.c`):** Running sequentially after Stage B (reusing RAM), our standalone zero-`malloc` C constructor `build_pinned_om.c` (`gcc -O3 -Wall -Wextra -Werror`, `0` warnings, total static ELF footprint **`77,138 B = 75.33 KiB << 1 MiB`**) takes ONLY Stage A+B outputs as input (zero hardcoded target coordinates), derives `W4_62 = 0x22, W4B_62 = 0x24, X3_62 = 0x25873834`, maximizes `(e1 - Y3) & 0xFFFF` on the odd-bit-16 `ETA`-class (`E1_STAR_ODD = 0x301379de`), and runs the exact 4-state-vector DP over all `2^{32}` omegas to find the global optimum `OM_STAR = 0x000100e9` in **`7,904` ops** (`< 10^4 << S_PREP`).
4. **Combined Phase 0 Peak & Ops:** `max(1,037,504, 315,000, 77,138) = 1,037,504 B <= M_PEAK = 1,040,384 B < 1 MiB`; combined ops `359.42B << S_PREP = 2^{43} = 8,796B` (`24.5x` headroom!).
5. **Honest Interactive Research Provenance Disclosure:** Exploratory discovery of `LeanC3_k1_BEST` (inherited from `e6ae6023`) initially used Lean 4 + CaDiCaL (`~16 MiB` peak solver RAM), while Gen-5's `E1_STAR_ODD`, `OM_STAR`, `X8 = 0` solver, `TBL_FIT`, and HI-first solver were discovered via standalone C++/Python analysis. Phase 0 prices the standalone deterministic `< 1 MiB` constructors Stage A + B + C; if an evaluator instead priced the inherited interactive SAT peak (`16 MiB`), `memory_log2_bytes` would be `24.00000` (`+4.00` penalty -> `53.94705`, still `-13.85` bits better than nominal `67.80014`).

### 6.2 Phase 1 Exact Memory Inventory (`308,288 B = 301.06 KiB`, `722.94 KiB` Spare Below `1 MiB`!)
| Phase 1 Component | Structure & Packing | Exact Bytes | KiB |
| :--- | :--- | ---: | ---: |
| `TBL_C0_MASK` | `128 * 32 B` (256-bit masks, reused for `x`) | `4,096` | `4.00` |
| `TBL_FIT` | `128 * 128 * 4 B` (packed `(fk, m_fit, new_bm, m_rem)`) | `65,536` | `64.00` |
| `TBL_B7/B28/TGT4_PAIR/MID4` | Static broadcast & slab helper tables | `5,504` | `5.38` |
| `Y9_HI_ST16` | `65,536 * 1 B` (2 bits per `(b16, oi)`) | `65,536` | `64.00` |
| `M_BACK` + `FWD16_FROM12` | `M12_15 + M08_11 + M04_07 + M00_03 + FWD16` | `22,528` | `22.00` |
| `HI_OK28/23/20` | Exact HI backward reachability masks | `2,624` | `2.56` |
| HI Chunks (`H16/H20/H23/H28`) | Exact packed transitions for `d = 16..31` | `17,408` | `17.00` |
| LO Chunks (`L0..L3`) | Exact packed transitions for `d = 0..15` | `81,920` | `80.00` |
| Scratch (`CTX_SCALAR, SPILL, HISOL`) | Fixed static scratch buffers | `3,584` | `3.50` |
| Static audited word-RAM code (24 blocks) | `32 B` scalar / `64 B` wide imm | `39,552` | `38.62` |
| **Phase 1 Total** | **Strictly `< 1 MiB` (`722.94 KiB` spare!)** | **`308,288`** | **`301.06`** |

### 6.3 Phase 2 Output & Overall Peak
Phase 2 streams verified candidate collisions (`208,384 B`, unchanged from `0b563b96`/`e6ae6023`, charged `S_OUT = 430 * 2^{38}`). Overall peak across Phases 0, 1, 2 is `max(1,037,504, 308,288, 208,384) = 1,037,504 B <= M_PEAK = 1,040,384 B < 2^{20}`, certifying **`memory_log2_bytes = 19.98869`** (zero memory penalty).

---

## 7. Zero-Placeholder 24-Block 256-Bit Word-RAM Static Instruction Audit (`collision-frontier-v5`)

Every single outer and solver block is audited instruction-by-instruction by `audit_wordram_gen5.py` under `collision-frontier-v5` (`256`-bit words, `64` registers, allowed opcodes ONLY `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}`, **`0` forbidden opcodes** `MUL/DIV/CALL/RET/ROR32/POPCNT`; 32-bit rotation = 4 ops, 7-lane `PROR7` = 5 ops, `bcast7` = 7 ops, compile-time masks wide-immediate). Every block satisfies **`actual == charged`**:

| Block | Phase | Actual | Charged | Peak Regs | Code (B) | Exact Function |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| `CTX_SETUP_PRE` | outer | `174` | `174` | `32/64` | `5,728` | `RAND`, `W>WB` halt, `X8=0` `D2/K0/K1/K3/D0/X0/K0_base` |
| `D3_BATCH_7` | outer | `30` | `30` | `28/64` | `1,280` | 7-lane `D3_d1` scan for `K0[3..6] == 0` (`<= 32` batches) |
| `CTX_SETUP_POST` | outer | `201` | `201` | `38/64` | `6,944` | `C0_a1`, `p28`, `b28`, 12 resident `CTX_Y9` broadcasts (`r0..r11`) |
| `SLAB_HOIST` | outer | `61` | `61` | `52/64` | `2,240` | `4x/ctx`: `y12_02 -> c0_1214 -> d1_1114 -> b7_base_g[0..3]` |
| `INNER_28` | outer | `51` | `51` | `54/64` | `1,824` | `32x/ctx`: 28-lane `c0_1518, c0_2326, c0_2731` for `(la, la^1)` |
| `C0_EVAL_7` | outer | `31` | `31` | `56/64` | `1,344` | `128x/ctx`: 7-lane `c0c1 -> y4`, `z=x+B7_3F14_SH7`, `err_hi|err_p` |
| `MASK_COMP_7` | outer | `10` | `10` | `52/64` | `320` | Fold 7-lane `pass_v` bits into 7-bit mask `m` |
| `BUF_INIT_EMPTY` | outer | `5` | `5` | `54/64` | `160` | Initialize empty merge buffer (`3` ops if `m == 0x7F` direct `Y9`) |
| `TBL_FIT_K0` | outer | `18` | `18` | `56/64` | `576` | `TBL_FIT[buf_m][m]` + single `TBL_C0_MASK` load & `fk == 0` merge |
| `TBL_FIT_KPOS_EXTRA` | outer | `7` | `7` | `56/64` | `224` | Cyclic 36-bit lane shift (`SHL/SHR/OR`) when `fk > 0` |
| `TBL_FIT_REM` | outer | `7` | `7` | `54/64` | `224` | Seed residual `m_rem` lanes into empty buffer after flush |
| `Y9_7LANE` | outer | `81` | `81` | `57/64` | `3,424` | `0` LDs; 7-lane 36-bit `Y9` (`Lemma MB`) + 6-bit `Y9_FAST+B14` |
| `Y9_HIT_EXTRACT` | outer | `22` | `22` | `56/64` | `704` | Extract hitting `(y9, y4lo17, b16)`, load `Y9_HI_ST16` (`64 KiB`) |
| `M_BACK_WIN` | outer | `11` | `11` | `54/64` | `352` | Per 4-bit window (`M12_15, M08_11, M04_07, M00_03`) LD + test |
| `SLV_LAZY_SETUP` | solver | `152` | `152` | `40/64` | `4,864` | Spill/restore + `CREDIT` check + lazy `C2_c1, C2_b1, A_BASE, Y12` |
| `SLV_OI_INIT` | solver | `37` | `37` | `38/64` | `1,184` | `HI_OK28 -> HI_OK23 -> HI_OK20`, `m16 = ST16_MASKS & FWD16` |
| `SLV_H16` / `SLV_H20` | solver | `10` / `16` | `10` / `16` | `38/64` | `832` | `H16_19` + `H20_22` (with exact `c7` carry for `Y10[0..6]`) |
| `SLV_H23` / `SLV_H28` | solver | `18` / `22` | `18` / `22` | `42/64` | `1,280` | `H23_27` (`BC0[16..20]` `32x` kill!) + `H28_31` (`c16, c9` -> `hisol`) |
| `SLV_LO_INIT` / `STEP` | solver | `28` / `16` | `28` / `16` | `42/64` | `1,408` | Scalar-only `L0..L3` checking `BC0[26,28,0,1,5,7]` + `st16_req` |
| `SLV_LEAF` / `SLV_ROOT` | solver | `32` / `113` | `32` / `113` | `46/64` | `4,640` | Exact `TAU[oi]` leaf predicate / `t, w0, w1` + 2-round compress |
| **Total (24/24 PASS)** | **all** | **0 overruns** | **0 slack** | **57/64, 46/64** | **`39,552`** | **`U_CTX_FIXED = 174 + 201 + 4*61 + 32*51 + 128*31 = 6,219`** |

Deterministic single-context worst-case variable outer work:
$$W_{\mathrm{CTX\_EXACT}} = 32\cdot 30 + 128\cdot(10+18+7+7) + 129\cdot 81 + 896\cdot(22 + 8\cdot 11) = 115{,}345 < W_{\mathrm{CTX\_CAP}} = 130{,}000.$$

---

## 8. Deterministic Halts, Exact Arbitrary-Precision Integer Ledger, Power Certificates, and Success Probability

### 8.1 Deterministic Halts (Unconditional Time Upper Bound)
Three hard deterministic halts guarantee total work **never exceeds `N_TOTAL` on any execution path**, whether or not any heuristic holds:
1. **Context cap:** Stop after `RUN_CONTEXTS = 30,923,023,030,382` contexts (expected live steps `>= 9,180,117,847,029,504`).
2. **Outer work halt (`W > WB`):** Before starting a new context, halt if `W > WB`. Because one context adds at most `W_CTX_CAP = 130,000` variable outer units, total variable outer work is unconditionally `<= WB + W_CTX_CAP`.
3. **Solver credit preflight halt (`CREDIT < CM_MAX`):** Before entering the solver on an `M_BACK`-alive lane, halt if remaining `CREDIT < CM_MAX = 3,000,000`. By `Lemma CM`, each solver call debits `<= 2,822,714 < CM_MAX`, so total solver work is unconditionally `<= CREDIT`.

### 8.2 Exact Arbitrary-Precision Integer Ledger
| Ledger Component | Exact Definition / Bound | Exact Integer Value (Word-RAM Units) | Ops / Live Step |
| :--- | :--- | ---: | ---: |
| `FIXED_TOTAL` | `(RUN_CONTEXTS + 1) * 6,219` | `192,310,280,225,951,877` | `20.948563` |
| `M_WVAR` (`H4'`) | `RUN_CONTEXTS * 7,978` (`PREREG_PY100M`, `+17.65 SE` pooled) | `246,703,877,736,387,596` | `26.873716` |
| `W_HOEFF` (`exp(-20)`) | `W_CTX_CAP * S_HOEFF` (`S_HOEFF = 17,584,944`) | `2,286,042,720,000` | `0.000249` |
| `WB` (`M_WVAR + W_HOEFF`) | Outer variable halt threshold | `246,706,163,779,107,596` | `26.873965` |
| `W_CTX_CAP` | Deterministic overshoot cap (`115,345 < 130,000`) | `130,000` | `0.000000` |
| `M_C` (`H5_exec`) | `RUN_CONTEXTS * 889` (`PREREG_PY100M`, `+12.34 SE` pooled) | `27,490,567,474,009,598` | `2.994577` |
| `T_BERN` (`exp(-20)`) | `ceil(sqrt(40 * L_C * M_C)) + 14 * L_C` (`L_C = 2.688B`) | `54,404,771,108,156` | `0.005926` |
| `CREDIT` | `M_C + T_BERN + CM_MAX` | `27,544,972,248,117,754` | `3.000503` |
| `S_PREP` | `2^{43}` (`preprocessing_log2 = 35`, Stage A + B + C) | `8,796,093,022,208` | `0.000958` |
| `S_ONCE` | `2^{30}` (Phase 1 static table & code initialization) | `1,073,741,824` | `0.000000` |
| `S_OUT` | `430 * 2^{38}` (Phase 2 streamed output phase) | `118,197,499,985,920` | `0.012875` |
| **`N_TOTAL`** | **Exact complete numerator** | **`466,688,410,920,057,179`** | **`50.836865`** |

### 8.3 Exact 100,000th-Power Certificates (Verified in `experiments/frontline.py --selftest`)
- **Time:** With `C = 430`, $\log_2(N_{\mathrm{TOTAL}} / 430) = 49.9470444054\ldots$, certified in exact integer arithmetic by:
  $$430^{100000} \cdot 2^{4994704} \le N_{\mathrm{TOTAL}}^{100000} < 430^{100000} \cdot 2^{4994705} \implies \mathbf{time\_log2 = 49.94705}.$$
- **Memory:** With `M_PEAK = 1,040,384 B < 2^{20}`, certified in exact integer arithmetic by:
  $$2^{1998868} \le M_{\mathrm{PEAK}}^{100000} < 2^{1998869} \implies \mathbf{memory\_log2\_bytes = 19.98869} \text{ (zero penalty)}.$$

### 8.4 Success Probability Proof (`>= 0.39`) Under `H1'`, `H4'`, `H5_exec`
Under `H1'(i)` (`E[L(C)] >= L_MIN = 296.87` live steps/context including `skipped_d3`, and `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770`) and conservative non-zero counter retention `(2^{19} - 1) / 2^{19}` (strictly tighter than `Q*_0`'s exact `(2^{21} - 1) / 2^{21}`):
$$\lambda = \mathrm{RUN\_CONTEXTS} \cdot \frac{29687}{100} \cdot \frac{2^{19}-1}{2^{19}} \cdot \frac{\mathrm{FACTOR}}{2^{96}} = 0.4943100000\ldots \ge 0.49431.$$
By `H1'(ii)` (`rho_c = E[N_c(N_c-1)]/E[N_c] <= 2^{-16}`) and the pointwise inequality `1{N >= 1} >= N - N(N-1)/2` for non-negative integers `N`, each context succeeds with probability `Pr(N_c >= 1) >= E[N_c](1 - rho_c/2) >= E[N_c](1 - 2^{-17})`; contexts draw fresh independent coins, so `Pr(no good valid trial in RUN_CONTEXTS contexts) = prod_C (1 - Pr(N_c >= 1)) <= exp(-lambda(1 - 2^{-17}))`. Together with Hoeffding's inequality on independent per-context variable outer work in `[0, W_CTX_CAP]` (`Pr(sum W_var > WB) <= exp(-2 * S_HOEFF^2 / RUN_CONTEXTS) <= exp(-20)`), and Bernstein's inequality on independent per-context solver debits in `[0, L_C]` with mean sum `<= M_C` (`Pr(sum U_c > CREDIT - CM_MAX) <= exp(-20)`):
$$\Pr(\text{collision found before halt}) \ge 1 - e^{-0.49431(1 - 2^{-17})} - 2 e^{-20} = 0.3900060390\ldots > 0.39.$$
(The minimal admissible `lambda` is `-ln(0.61 - 2e^{-20}) / (1 - 2^{-17}) = 0.4943000998...`; the inherited additive-`0.001` form required `0.49594`.)

---

## 9. Sealed Pre-Registered Two-PRNG Audit (`PREREG_GEN5_NUCLEAR`) and Organizer Executable Verification

### 9.1 `PREREG_GEN5_NUCLEAR` (`1,048,576` Contexts, `311,743,765` Real 32-Bit Live Steps)
Executed outside the organizer sandbox under a protocol file sealed **before compilation and execution** (`prereg_gen5_nuclear_protocol.txt`, **SHA-256 `6dd28bf67a989cd65a2b7665ee735a6e20aa0ca15e4711cdf77932fb1297ba3c`**), across two independent PRNG arms (`N_CTX = 524,288` contexts per arm):
- **All 6 mandatory zero-error gates PASSED (`0` across BOTH arms):** `err_c0 = 0`, `err_mrg = 0`, `err_y9 = 0`, `err_mb_ovf = 0`, `err_mback_fn = 0`, `err_b3 = 0` (every real 32-bit `E3 + Q*_0` root verified directly through full 2-round `compress_2r` on `62 vs 64 B, flags = 3`, `tlo_zero = 0`!).
- **Planted 32-bit `E3 + Q*_0` roots:** **`400 / 400`** (`oi0 = 200/200, oi2 = 200/200, fail_y9 = 0, fail_mb = 0`).

| Metric (`PREREG_GEN5_NUCLEAR`) | Arm A (`SplitMix64`, `524,288` ctx) | Arm B (`ChaCha20-20rd`, `524,288` ctx) | Arm Diff | Claimed Bound | Margin |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `live_steps / ctx` (`H1'(i)`) | `297.338526 ± 0.032481` | `297.265518 ± 0.032549` | `1.59 SE` | **`>= 296.87`** | **`+14.42 / +12.15 SE`** |
| `W_var / ctx` (`H4'`) | `7,977.647161 ± 0.636926` | `7,976.255571 ± 0.638062` | `1.54 SE` | **`<= 7,978`** (`PREREG_PY100M`) | `+0.55 / +2.73 SE` here; `+17.65 SE` pooled 100M |
| `U_solver / ctx` (`H5_exec`) | `888.504955 ± 2.088822` | `887.960142 ± 2.075157` | `0.18 SE` | **`<= 889`** (`PREREG_PY100M`) | `+0.24 / +0.50 SE` here; `+12.34 SE` pooled 100M |
| Total ops/live (`occ = 6.531/7`) | `50.733931` (`49.94887` raw) | `50.739877` (`49.94904` raw) | — | **`50.836865`** (w/ tails+prep) | — |
| `max_ctx_wvar` vs `W_CTX_CAP` | `10,274` | `10,289` | — | `<= 130,000` | **`12.6x` headroom** |
| `max_pass_slv` vs `CM_MAX` | `17,114` | `17,914` | — | `<= 3,000,000` | **`167.5x` headroom** |
| `max_ctx_slv` vs `L_C` | `27,920` | `28,111` | — | `<= 2,688,000,000` | **`95,621x` headroom** |
| `skipped_d3` (included in `live/ctx`) | `4 / 524,288` | `4 / 524,288` | — | included in `L_MIN` | — |
| Clustering `Rx` (`y9_hit / mback`) | `1.00395 / 1.00597` | `1.00373 / 1.00585` | — | `rho_c <= 2^{-16}` allows `2^{29.8}`x amplification | **`~29.8` bits of headroom** |
| Unfiltered `E3` (`32,768` ctx, `9.75M` live) | `1,738 vs 1,785.7` (`0.9733`) | `1,756 vs 1,785.1` (`0.9837`) | — | combined `3,494 vs 3,570.8` | **`0.9785`** (`-1.28 SE`) |
| Real 32-bit `E3 + Q*_0` roots found | `27` (`9 + 18`, exp `27.88`) | `16` (`10 + 6`, exp `27.87`) | — | **`43`** (exp `55.75`, `0` b3 err) | `0` `tlo_zero` |

*(Unfiltered `E1` differential verification on `Y11 = 0x0df48048, DY11 = 0xec12ff5f, DELTA5 = -2` is additionally anchored on `e6ae6023`'s sealed `2^{39}`-trial `PREREG_E1_LEANC3` + `6 x 2^{43}`-equivalent conditioned verification `ratio = 1.0149`.)*

### 9.2 Organizer-Run Executable Verification (`experiments/frontline.py`)
`experiments/frontline.py` (`58,041 B <= 65,536 B`, SHA-256 `088604fea559f7f9e9c918964fe81685b7cc28c4f5b8f467ff74367d5041e28e`, stdlib-only, no BLAKE3 library, deterministic `PYTHONHASHSEED=0`) executes one complete Gen-5 Nuclear context (`896` `C0_EVAL_7` lanes) per organizer trial with full bit-by-bit live scalar verification on every walked lane, `Lemma MB`, `M_BACK`, and solver debit, emitting unique 62-vs-64-byte root-instance (`t = 0, flags = 11`) 128-bit half-collisions (`words {0, 2, 5, 7}` verified by `verifier/blake3.py`):
- `--selftest`: `ok: true` (`constants`, `exact_counts` including `exact_L_count`, `exact_pinned_om_counts`, and exhaustive `Lemma Y4_4_12`, `gen5_theorems`, `planted_roots` 20/20, `halt_drills`, `gate_drills`, `power_certs` for `49.94705` / `19.98869` plus the `H1'(ii)` success inequality, `smoke_ok`).
- Organizer 256-trial simulation: **`256 / 256` unique verified 62-vs-64-byte 128-bit half-collisions** on `verifier/blake3.py`, 2-run byte-identical stdout in **`1.56s << 20s`** budget, `229,376` `c0_lanes`, `75,708` live steps (`295.73/trial`), `11,591` `Y9_7LANE` calls (`6.532/7` occupancy), `202` metered solver calls, `34` leaves, `305,084` live scalar checks, **`0` `skipped_pass`, `0` `mismatches`, `0` `halted`**.


### 9.3 `PREREG_PY100M`: 100-Million-Context Organizer-Walker Measurement (this submission)
Protocol sealed before execution (SHA-256 `46ba9338a6337cd55d841c25c3114a1e4b5ca9be85910acf00234a29ecc5fd6a`, also covering the SHA-256 of the walker copy and driver). Each context `i` of arm `A in {PYA, PYB}` calls `walk_context(seed = "<A>:<i>", wr = 0, cr = CREDIT, verify_all = False)` of `experiments/frontline.py` (byte-identical to the shipped walker except ledger constants, which the walk does not read), whose six context words come from `SHAKE256(seed)`. All contexts are counted (D3 misses contribute `0` live steps). Decision rule fixed in advance: `bound = ceil(mean + 6 SE)` on the pooled `10^8` contexts, adopted only if each arm satisfies `mean + 4 SE <= bound` (`L_MIN`: `floor_0.01(mean - 6 SE)`, each arm `mean - 4 SE >= L_MIN`).

| Metric | Arm PYA (`5*10^7` ctx) | Arm PYB (`5*10^7` ctx) | Pooled (`10^8` ctx) | Rule result | Adopted |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `W_var / ctx` | `7,977.283601 ± 0.065209` | `7,977.088663 ± 0.065208` | `7,977.186132 ± 0.046109` | `7,978` | yes (`7,986 -> 7,978`) |
| `U_solver / ctx` | `887.169918 ± 0.212354` | `887.123128 ± 0.212399` | `887.146523 ± 0.150173` | `889` | yes (`914 -> 889`) |
| `live / ctx` | `297.312565 ± 0.003330` | `297.302565 ± 0.003329` | `297.307565 ± 0.002354` | `297.29` | **no** (PYB `297.2893 < 297.29`); `L_MIN = 296.87` kept |
| `max_ctx_wvar` / `max_ctx_slv` | `10,886` / `33,856` | `11,078` / `34,493` | — | `<= W_CTX_CAP`, `<< L_C` | — |
| D3 misses | `110` | `131` | `241` (`2.41e-6`) | included | — |
| `mismatches`, `halted`, `skipped_pass` | `0, 0, 0` | `0, 0, 0` | `0, 0, 0` | gates pass | — |
| Real 32-bit `E3 + Q*_0` roots | `2,666` (exp `2,658.5`) | `2,630` (exp `2,658.4`) | **`5,296` vs exp `5,316.8` (`0.9961`)** | — | — |
| Contexts with `> 1` root | `811` | `814` | `1,625` | — | — |

The root count is a new large-sample check of the exact coupled model at the 32-bit `E3 + Q*_0` level: `5,296` observed against `5,316.8` expected from the inherited rate `55.75 / 311,743,765` per live step (ratio `0.9961`), resolving the inherited small-sample shortfall (`43` vs `55.75`). Roots are clustered within contexts (`1,625` contexts carry more than one root; several roots usually come from one solver call), but each root still needs the remaining `~2^{-31.5}` conditions with root-specific `Y14 -> Y10 -> Y6 -> E1` inputs, so the full-event `rho_c` stays near `2^{-31}` even with full root clustering, well inside `H1'(ii)`'s `2^{-16}`.

---

## 10. Heuristic Disclosures, Sensitivity Analysis, and Honest Limitations

### 10.1 Three Declared Heuristics (`claim.json`)
1. **`H1prime-rate-and-dependence` (score-critical):** (i) Per-context expected good valid trials `E[N_c] >= L_MIN * ((2^{19} - 1)/2^{19}) * FACTOR / 2^{96}` with `L_MIN = 296.87` (`+14.42 / +12.15 SE` below `PREREG_GEN5_NUCLEAR`, including `skipped_d3`) and `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770` (`97.00%` of `R_eff_live = 2^{42}`, `97.09%` of the exact `0.999103 * 2^{42}` emitted-`Y4` mean); (ii) context-level clustering `rho_c = E[N_c(N_c-1)]/E[N_c] <= 2^{-16}` (independent-lane value `~2^{-45.8}`; observed filter-stage `Rx = 1.004..1.006`; tolerates a `2^{29.8}`-fold conditional amplification), converted into the failure bound `exp(-lambda(1 - 2^{-17}))` by the exact Bonferroni inequality of Section 8.4. No `H1'(iii)` straddling heuristic is needed (zero straddling contexts!).
2. **`H4prime-outer-work` (supporting):** Expected per-context variable outer work `E[W_var(C)] <= 7,978` (`PREREG_PY100M` pooled `7,977.186 ± 0.046`, `+17.65 SE`; consistent with `PREREG_GEN5_NUCLEAR`). Failure can only trigger the deterministic `W > WB` halt (lowering success probability, never violating `time_log2`).
3. **`H5exec-executed-solver-work` (supporting):** Expected per-context metered solver debit `E[U_solver(C)] <= 889` (`PREREG_PY100M` pooled `887.147 ± 0.150`, `+12.34 SE`; consistent with `PREREG_GEN5_NUCLEAR`). Failure can only trigger the deterministic `CREDIT < CM_MAX` halt (lowering success probability, never violating `time_log2`).

### 10.2 Sensitivity Table
| Perturbation / Alternative Accounting | Resulting `time_log2` | `memory_log2_bytes` | Scalar Score | Delta vs. Claim |
| :--- | ---: | ---: | ---: | ---: |
| **Claimed (Gen-5 Nuclear Pinned-`OM_STAR`, `PREREG_PY100M` budgets)** | **`49.94705`** | **`19.98869`** | **`49.94705`** | `0.00000` |
| `H4'`/`H5exec` reverted to inherited `7,986` / `914` | `49.95020` | `19.98869` | `49.95020` | `+0.00315` |
| `H1'(ii)` additionally reverted to inherited additive `0.001` allowance | `49.95495` | `19.98869` | `49.95495` | `+0.00790` |
| `H1'(i)` factor tightened `97% -> 95%` | `49.97709` | `19.98869` | **`49.97709`** (`< 50.00`!) | `+0.03005` |
| `H4'` & `H5_exec` both `+5%` higher | `49.98879` | `19.98869` | **`49.98879`** (`< 50.00`!) | `+0.04174` |
| `L_MIN` tightened `-5%` (`296.87 -> 282.02`) | `50.02105` | `19.98869` | `50.02105` | `+0.07401` |
| `H4'` & `H5_exec` both `+10%` higher | `50.02945` | `19.98869` | `50.02945` | `+0.08240` |
| `H1'(i)` factor tightened `97% -> 90%` | `50.05507` | `19.98869` | `50.05507` | `+0.10802` |
| If inherited interactive SAT peak (`16 MiB`) were priced for Phase 0 | `49.94705` | `24.00000` | `53.94705` | `+4.00000` |

### 10.3 Honest Limitations
- No full 256-bit 2-round BLAKE3 collision is exhibited; the full joint event (`~2^{-54}` per live step, `~2^{-45.8}` per context) is unreachable by direct simulation (though `43` real 32-bit `E3 + Q*_0` roots and `3,494` real 32-bit unfiltered `E3` roots on `62 vs 64 B, flags = 3` are directly produced and verified).
- `H1'`, `H4'`, and `H5_exec` are explicit unproved heuristic premises anchored on exact finite coupled counts (`exact_L_count`, `exact_pinned_om_counts`, `Lemma Y4_4_12`, `analyze_y4lo_walsh`) and the sealed two-PRNG participant C++ run (`PREREG_GEN5_NUCLEAR`) outside the organizer sandbox.
- Organizer digest verification checks only the exact 128-bit root-instance (`t = 0, flags = 11`) half-collision on words `{0, 2, 5, 7}` of 62-vs-64-byte pairs; it does not verify non-root counter-instance half-collisions or attack cost.
