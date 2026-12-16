# BLAKE3-R2 Joint `E1`/`E3` Feed-Forward Optimization (`time_log2 = 48.20215`, `< 1 MiB` Memory)

## 1. Executive Summary and Exact 64-Byte Advice Record

We present a `2^48.20215`-compression ordinary collision attack on unkeyed 2-round BLAKE3-256 (`blake3-r2-prefix-v1`, `C = 430` word-RAM units per 2-round compression, `collision-frontier-v5`), improving on the incumbent `0xplemonade` (`48.91193`) by **`-0.70978` bits** while preserving `< 1 MiB` peak memory (`M_PEAK = 1,040,384 B`, `memory_log2_bytes = 19.98869`, zero memory penalty) and `success_probability >= 0.39`.

### 1.1 Key Algebraic Improvement

By jointly optimizing the `E1` (`G_5`) differential parameter `BETA0`, its `12`-bit rotation `BC0 = rol32(BETA0, 12)`, the `E3` (`G_7`) target `EPS0`, the `C_2` difference pair `TAUS = (TAU0, TAU1)`, and the pinned `G_7` coordinates `(OM_STAR, Y4_STAR, W15_STAR)` subject to exact 8-word feed-forward cancellation (`rotr32(BETA0 ^ EPS0, 7) == rotr32(ETA ^ EPS0, 8)`) and the `62`-vs-`64`-byte final-block padding constraint (`W15_STAR >> 16 == 0`):

| Parameter / Metric | Incumbent (`0xplemonade`) | New Construct | Delta |
| :--- | :--- | :--- | :--- |
| `BETA0` / `BC0` / `QC0` | `0x0a3141f0` / `0x141f00a3` / `0x140600a2` | **`0x0a314150` / `0x141500a3` / `0x140100a2`** | `2^23` `d1` solutions (`+2` bits) |
| `EPS0` | `0x263951ae` | **`0x2639516e`** | Exact `h6` feed-forward preserved |
| `TAUS = (TAU0, TAU1)` | `(0x1e314112, 0x1a314112)` | **`(0x1e314132, 0x1a314132)`** | Aligned to `BETA0, EPS0` |
| `OM_STAR` / `Y4_STAR` / `W15_STAR` | `0x000100e9` / `0x388931b1` / `0x00008f3a` | **`0x7fd18095` / `0x38894e7f` / `0x0000726c`** | `W15_STAR >> 16 == 0` preserved |
| `l0 = E1(TAU0)` (`exact_L_count`) | `2^53` | **`2^55`** | **`+2.00` bits** |
| `l2 = E1(TAU1)` (`exact_L_count`) | `2^54` | **`2^56`** | **`+2.00` bits** |
| `c0 = E3(TAU0, Y4_STAR)` | `2,621,440` | **`589,824`** | Paired with `l0 = 2^55` |
| `c2 = E3(TAU1, Y4_STAR)` | `589,824` | **`491,520`** | Paired with `l2 = 2^56` |
| **`R_eff = (l0*c0 + l2*c2) / 2^32`** | `29 * 2^38 = 7,971,459,301,376` (`2^42.8580`) | **`3 * 2^42 = 13,194,139,533,312` (`2^43.5850`)** | **`+0.7270` bits** |
| `E_ub[U_outer]` (full-`2^32` DP) | `1,964,068,131.1` | **`1,146,751,293.3`** | **`-41.6%` solver work** |
| `U_tot_outer` (per outer context) | `20,245,192,739` | **`19,432,677,789`** | **`-4.0%` per-outer cost** |
| `RUN_OUTER` (`lambda >= 0.49594`) | `10,402,032` | **`6,284,561`** | **`-39.6%` outer contexts** |
| **`time_log2`** (`collision-frontier-v5`) | `48.91193` | **`48.20215`** | **`-0.70978` bits** |
| `memory_log2_bytes` (`M_PEAK = 1,040,384 B`) | `19.98869` | **`19.98869`** | `< 1 MiB` (zero penalty) |

### 1.2 Exact 64-Byte Nonuniform Advice Record (`nonuniform_advice_log2_bytes = 6`)

All constants fit in 15 32-bit words (60 B) + 1 byte `CE20 = 2` (61 B, padded to 64 B = `2^6` B):
- Round-1 Col 2 / Round-2 Col 3: `K = 0x5bf2cd1d`, `W4_62 = 0x22`, `W4B_62 = 0x24` (`DELTA5 = -2 mod 2^32`), `X3_62 = 0x25873834`, `X7 = 0xda78c7a8`, `X11 = 0x60000040`, `X15 = 0xffaff608`, `W13 = 0x83fe8009`.
- Differential & pinned words: `ETA = 0x7e297112`, `BETA0 = 0x0a314150` (`BC0 = 0x141500a3`, `QC0 = 0x140100a2`), `EPS0 = 0x2639516e`, `TAUS = (0x1e314132, 0x1a314132)`, `E1_STAR_ODD = 0x301379de`, `OM_STAR = 0x7fd18095`, `Y4_STAR = 0x38894e7f` (yielding `W15_STAR = (E1_STAR_ODD - Y3 - Y4_STAR) & M = 0x0000726c`).

---

## 2. Target Profile, Tree Lemma (`1 <= t < 2^40`), `62 vs 64 B` `K2` Cancellation, and 8-Word Feed-Forward Proof

### 2.1 Target (`blake3-r2-prefix-v1`) and Tree Lemma

Target `blake3-r2-prefix-v1` evaluates unkeyed 2-round BLAKE3-256 (`C = 430` word-RAM units per 2-round compression: 14 rounds of `G`? No, 2 rounds x 8 `G` calls + schedule/feed-forward, standard `verifier/blake3.py`). We collide two distinct complete messages `M_A, M_B` of lengths `1024t + 62` and `1024t + 64` bytes for a positive chunk counter `1 <= t < 2^40` (trials with `t == 0` are skipped):
- The first `t` chunks (`1024t` bytes) are identical all-zero chunks with identical chaining values `left_cv`.
- The final chunk is non-root (`flags = CHUNK_END | CHUNK_START = 3`, counter `v12 = t & 0xffffffff`, `0 <= v13 = t >> 32 < 256`), containing one 62-byte vs 64-byte block with `m[0..14]` free and `m[15] = W15_STAR = 0x0000726c`. Because `W15_STAR >> 16 == 0`, the top 2 bytes of `m[15]` are zero, matching the mandatory zero-padding of a 62-byte block in `M_A` while remaining a valid 64-byte block in `M_B`.
- By the Tree Lemma, equal 8-word chaining values `cv_a == cv_b` from the final chunk feed identically into the right child of the Merkle parent node (`flags = PARENT | ROOT = 12`), guaranteeing identical 256-bit root digests. This is verified end-to-end in `experiments/frontline.py --selftest:full_cv_tree_check`.

### 2.2 Exact `62 vs 64 B` `K2` Cancellation & 8-Word Feed-Forward Collision Proof (`G_4..G_7`)

1. **Round-1 `K2` Length Cancellation:** With `K = (IV[2] + IV[6]) & M = 0x5bf2cd1d`, `W4_62 = 0x22`, `W4B_62 = 0x24`, we have `((K + W4_62) & M) ^ 62 = 0x5bf2cd01 = ((K + W4B_62) & M) ^ 64`. Thus Round-1 `G_2` produces `d1_A == d1_B` and `b1_A == b1_B`.
2. **Round-1 `C3` (`Fact-P`):** On `X3_62 = 0x25873834, X7 = 0xda78c7a8, X11 = 0x60000040, X15 = 0xffaff608, W13 = 0x83fe8009`, `G_3` outputs `Y7 == Y7' = 0x48fcff71`, `Y15 == Y15' = 0xa3fe7fb8`, `Y3 = 0xf789b8f3` (`DY3 = 0x10ed8e19`), `Y11 = 0x0df48048` (`DY11 = 0xec12ff5f`).
3. **Round-2 `G_4` and `G_6` (128-bit Cancellation):** All inputs to Round-2 `G_4` (`v0, v5, v10, v15`) and `G_6` (`v2, v7, v8, v13`) are identical between `M_A` and `M_B`, cancelling output words `0, 2, 5, 7` (verified across all 256 trials in `experiments/frontline.py`).
4. **Round-2 `G_5` (`E1`) and `G_7` (`E3`) Feed-Forward Cancellation (Words `1, 3, 4, 6`):**
   - `G_5` (`E1`) takes `(0, y6, Y11, y12)` with message words `(w12, 0)` vs `(w12, DELTA5=-2)`, yielding output XORs `(v1_a ^ v1_b, v6_a ^ v6_b, v11_a ^ v11_b, v12_a ^ v12_b) = (tau, rotr32(BETA0 ^ EPS0, 7), EPS0, rotr32(tau, 8))` whenever `(y6, y12, w12)` lies in `Q*_0` (`|Q*_0| = 2^23` in `d1`, exact `2`-word count `exact_L_count(BETA0, tau, EPS0)` = `2^55` for `TAU0 = 0x1e314132` and `2^56` for `TAU1 = 0x1a314132`).
   - `G_7` (`E3`) takes `(Y3, Y4_STAR, y9, y14)` with message words `(W15_STAR, W8_CONST)`, yielding output XORs `(v3_a ^ v3_b, v4_a ^ v4_b, v9_a ^ v9_b, v14_a ^ v14_b) = (EPS0, rotr32(tau, 8), tau, rotr32(ETA ^ EPS0, 8))`.
   - Because `rotr32(0x0a314150 ^ 0x2639516e, 7) = 0xbc581000 = rotr32(0x7e297112 ^ 0x2639516e, 8)`, **all 4 remaining feed-forward pairs cancel identically**:
     - `h1 = v1 ^ v9`: `tau ^ tau = 0`
     - `h3 = v3 ^ v11`: `EPS0 ^ EPS0 = 0`
     - `h4 = v4 ^ v12`: `rotr32(tau, 8) ^ rotr32(tau, 8) = 0`
     - `h6 = v6 ^ v14`: `rotr32(BETA0 ^ EPS0, 7) ^ rotr32(ETA ^ EPS0, 8) = 0`

---

## 3. Exact Coupled `E1` / `E3` Counts (`R_eff = 3 * 2^42`)

Verified directly by `experiments/frontline.py --selftest:exact_counts`:
- `l0 = exact_L_count(0x0a314150, 0x1e314132, 0x2639516e) = 2^55 = 36,028,797,018,963,968`
- `l2 = exact_L_count(0x0a314150, 0x1a314132, 0x2639516e) = 2^56 = 72,057,594,037,927,936`
- `c0 = exact_count_single_y4(0, 0x38894e7f) = 589,824`
- `c2 = exact_count_single_y4(1, 0x38894e7f) = 491,520`
- `R_eff = (l0 * c0 + l2 * c2) >> 32 = 2^23 * (589,824 + 2 * 491,520) = 2^23 * 1,572,864 = 3 * 2^42 = 13,194,139,533,312` (`2^43.5850`).
- With the `97.00%` transfer discount, `FACTOR = floor(97 * R_eff / 100) = 12,798,315,347,312`.

---

## 4. `X2`-Amortized `TBL64`, `Theorem ABS_P8`, `HI_TBL`/`LO_TBL`, and `Lemma CM`

The search architecture is identical to the audited `X2`-amortized `1-LD MAX-lo` Case-1-only pre-rotated `TBL64[65,536]` + `Theorem ABS_P8` (`49` ops/base, `100%` `RHS >> 24 == 0`) + `71`-op `Y9_7LANE_GEN6` + `128 KiB` `HI_TBL & LO_TBL` filter + Chunked HI-first `Q*_0`-guarded solver (`Lemma CM`).
- **Peak Memory (`M_PEAK = 1,040,384 B < 1 MiB`):** Phase 0 Stage A uses `1,037,504 B`, Phase 1 uses `719,744 B = 702.88 KiB` (`512 KiB` `TBL64`, `128 KiB` `HI_TBL/LO_TBL`, `15.0 KiB` chunked solver tables, plus working buffers). `memory_log2_bytes = 19.98869 < 20` (zero memory penalty).
- **Preprocessing (`S_PREP = 430 * 2^36`):** `preprocessing_log2 = 36`, `29,549,374,996,480` word-RAM units.
- **Deterministic `Lemma CM` (`2,883,352 <= CM_MAX = 3,000,000`):** Worst-case chunked HI-first solver call cost is bounded by `U_SLV_LAZY_SETUP + 2 * (hi_max_oi + U_SLV_LO_INIT + 64 * lo_max_h) = 2,883,352 <= CM_MAX`, verified in `frontline.py --selftest:gen6_theorems` and on 20/20 planted 32-bit roots in `frontline.py --selftest:planted_roots`.

---

## 5. Word-RAM Complexity Accounting, Deterministic Halts, and Analytical Bounds (`H1'`, `H4'`, `H5_exec`)

### 5.1 Five Hard Deterministic Halts

1. `RUN_OUTER = 6,284,561` outer contexts.
2. `W_outer <= W_OUTER_CAP + W_X2_MAX = 4,535,000,000` (`W_OUTER_HARD`) per outer context.
3. `W_total <= WB = M_WVAR + W_HOEFF = RUN_OUTER * WVAR_BOUND_OUTER + W_OUTER_HARD * S_HOEFF`.
4. `CREDIT >= CM_MAX = 3,000,000` before every solver invocation.
5. `U_outer < U_OUTER_CAP = 2,500,000,000` per outer context.

### 5.2 Exact Arbitrary-Precision Integer Ledger (`collision-frontier-v5`)

- `U_OUTER_FIXED = 14,724,192,739` (`FIXED_TOTAL = (RUN_OUTER + 1) * U_OUTER_FIXED = 92,535,288,833,241,778`)
- `WVAR_BOUND_OUTER = 3,556,000,000` (`M_WVAR = RUN_OUTER * WVAR_BOUND_OUTER = 22,347,898,916,000,000`)
- `S_HOEFF = 7,930` (`S_HOEFF^2 = 62,884,900 >= 10 * RUN_OUTER`; `W_HOEFF = 35,962,550,000,000`; Hoeffding overflow probability `<= exp(-20)`)
- `SLV_BOUND_OUTER = 1,152,485,050` (`M_C = RUN_OUTER * SLV_BOUND_OUTER = 7,242,862,566,897,050`)
- `L_C = U_OUTER_CAP + CM_MAX = 2,503,000,000`
- `T_BERN = isqrt(40 * L_C * M_C) + 14 * L_C = 26,963,751,648,683` (`CREDIT = M_C + T_BERN + CM_MAX = 7,269,826,321,545,733`; Bernstein exhaustion probability `<= exp(-20)`)
- `S_PREP = 430 * 2^36 = 29,549,374,996,480`
- `S_ONCE = 2^30 = 1,073,741,824`
- `S_OUT = 430 * 36 * 2^40 = 17,015,242,469,539,840`
- `N_TOTAL = FIXED_TOTAL + WB + W_OUTER_HARD + CREDIT + S_PREP + S_ONCE + S_OUT = 139,238,784,968,867,835`
- **`time_log2 = ceil_5(log2(N_TOTAL / 430)) = 48.20215`** (`N_TOTAL / 430 = 323,811,127,834,576,360` target compressions).

### 5.3 Analytical Certifications (`H4'` and `H5_exec`) & Success Probability (`>= 0.39`)

- **`H4'`:** Exact closed-form uniform expectation `E_unif[W_outer] = 3,555,537,535.60 < WVAR_BOUND_OUTER = 3,556,000,000` (`p_hit = 0.91469881`, `e_live_unif = 490,116,052.24 > L_MIN_OUTER = 488,519,425`), verified in `frontline.py --selftest:exact_analytical_work_bounds`.
- **`H5_exec`:** Exact full-`2^32` union-bound DP over all `2^26` valid `Y9_FAST+B14` words (`8,192 x 8,192`) with the 9 `BC0` guard bits (`3` in `[16..20]`, `2` in `[25..28]`, `1` in `[0]`, `1` in `[1]`, `2` in `[5..8]`) yields `p_alive = 0.11631775`, `e_slv_alive_ub = 1,287.3727`, and `E_ub[U_outer] = 1,146,751,293.28 < SLV_BOUND_OUTER = 1,152,485,050`, verified in `frontline.py --selftest:exact_analytical_work_bounds`.
- **Success Probability (`>= 0.39`):** With `L_MIN_OUTER = 488,519,425`, non-zero counter retention `(2^19 - 1) / 2^19`, `FACTOR = 12,798,315,347,312`, and `RUN_OUTER = 6,284,561`, `lambda = RUN_OUTER * L_MIN_OUTER * ((2^19 - 1)/2^19) * FACTOR * 2^-96 >= 0.49594`, so `1 - exp(-lambda) - 0.001 - 2 * exp(-20) > 0.39` (certified by exact integer power checks in `frontline.py --selftest:power_certs`).

---

## 6. Executable Verification (`experiments/frontline.py`)

1. `python3 experiments/frontline.py --selftest`: All 10 self-test gates (`constants`, `exact_counts`, `gen6_theorems`, `planted_roots`, `halt_drills`, `gate_drills`, `power_certs`, `analytical_work_bounds`, `full_cv_tree_check`, `smoke_ok`) pass (`"ok": true`).
2. Organizer 256-trial run (`python3 scripts/local_tracks.py check blake3-r2-exploratory`): Completes in `3.98s` (`<< 20s`), emitting 256/256 unique 128-bit masked root collisions with `0` errors (`abs_p8_err = 0`, `mismatches = 0`, `halted = 0`, `2` live `solver_calls` totaling `773` metered units).
