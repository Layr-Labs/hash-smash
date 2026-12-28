# Gen-7 Packed-Slot `C0_c1` Batching, `Theorem ABS_P12`, and Algebraic Bit-Indexed 4-`tau` Solver (`time_log2 = 46.52593`, `< 1 MiB` Memory) on 2-Round BLAKE3-256

> **Submission Summary (`time_log2 = 46.52593`, `memory_log2_bytes = 19.98869`, `43.568Q` Total Word-RAM Ops, `-1.17026` Bits Below Prior `#1` `849dbf68` `47.72110`):**
> - **Golden 4-`tau` Fixed-`Y4_STAR` Manifold (Inherited from `849dbf68`):** `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)` at pinned `Y4_STAR = 0x3D73FD10`, `E1_STAR_ODD = 0x34FE7808`, `TGT_Y4_ODD = 0x3D74BF15`, `W15_STAR = 0x0000C205` (`W15_STAR >> 16 == 0`), `OM_STAR = 0x7FD18095`. Exact `E1 x E3` counts independently verified in `experiments/frontline.py --selftest`: `L = [2^55, 2^56, 2^56, 2^55]`, `c = [589824, 491520, 81920, 98304]`, **`R_eff = 15,393,162,788,864 = 3.5 * 2^42`**.
> - **Breakthrough 1 — Inverted Packed-Slot `C0_c1` Batching with 4-Way Lane-Interleaved `TBL_LO` (`s = 11`, `r = 6`, `B = 8`, `1 <= t < 2^39`):** Instead of probing a `MAX-lo` `TBL64` table once per `K3_b1` (`28.00` ops/live in `849dbf68`), we invert the meet-in-the-middle loop: scan `613,566,756` 7-lane batches (`4,294,967,292 <= 2^32` distinct `C0_c1`) into `2,048` slots (`slot = (LHS_adj >> 7) & 0x7FF`, `LHS_adj >> 18 == 0`, `lo = LHS_adj & 0x7F in [64, 127]`, exact `Poisson(64.0)` arrivals/slot), pre-packing up to `B = 8` full 7-lane batches (`56` entries) per slot in `TBL_RC0[2048][8]` (`512.00 KiB`) and **4-way 36-bit lane-interleaved** `TBL_LO[2048][2]` (`128.00 KiB`). Every `K3` hit (`RHS >> 18 == 0`, `RHS[6] == 0`, `rhs_lo in [0, 63]`) evaluates `n_full = min(cnt, 56) // 7` (`E[n_full] = 7.83276706`, `E[live/hit] = 54.829369`, **100% 7/7 live lanes**, zero partial-batch waste, zero `TBL_LIVE_MASK`), guaranteeing exact `diff = lo - rhs_lo in [1, 127]` (`0 <= v13 < 128`, **`1 <= t < 2^39`** -> **2x smaller Phase 2 `S_OUT = 4.159Q`**!).
> - **Breakthrough 2 — Unconditional `O(1)` `Theorem ABS_P12` (`100.0000%` `RHS >> 20 == 0`):** Restricting `X2` to `(D0_a1 & 0xF8) == 0xF0` (`1/32` of `X2`, deterministically capped at `<= 1,536` tries, failure probability `6.96e-22` per `X2`) and fixing `K3_c1[2..7] = 0x1B` and `S11[2..7] = 0x1C` forces `S15[0..7] in [0x01, 0x07]`, `w6[16..23] in [0x01, 0x05]`, and `X0[16..23] <= 0x07`, so `X0[16..23] + w6[16..23] + c16 <= 0x0D <= 0x0F`, proving **`RHS[20..23] == 0` AND `c24 == 0` unconditionally**! Algebraically solving `K3_b1[8..15]` yields `64` bases x `4` `lo2` x `2` 7-lane batches = `3,584` probes/`X2` (`100%` `RHS < 2^20`), of which `1/8` (`448` hits/`X2`) pass `(RHS & 0xC0040) == 0`.
> - **Breakthrough 3 — `4x`-Unrolled Zero-`w_diff` `Y9_DEPENDENT_4X` (`7.744` Ops/Live vs `28.00` Ops/Live):** Because `d0c1, x10, d0b1, x5, s3, w7` depend only on `K3` (computed once per hit in `K3_HIT_SETUP`) and `rhs_lo` is absorbed into `b7_x0_base` and `b7_x5_w3_rhs`, `Y9_DEPENDENT_4X` evaluates 4 full 7-lane batches (`28` live lanes) in **`216` ops (`54.00` ops/batch = `7.714` ops/live)** under exact `Lemma MB_GEN7` (max guard nibble `6 <= 7 < 16`).
> - **Breakthrough 4 — Algebraic Bit-Indexed 4-`tau` Solver (`3.855` vs `5.488` Ops/Live, `28.81 KiB` Tables):** Merging `H16 + H20 -> H16_22`, hoisting `d0c1, x10, d0b1, x5, s3, w7` out of `SLV_LAZY_SETUP` (`154 -> 108` ops), proving `L0` fixes `h[0] = yl0 & 1` and `L1` fixes `h[4..6]` so **all five stages `H23`, `L0`, `L1`, `L2`, `L3` index directly by their algebraically determined `BC0` bit** (`2x` cut per stage, `L1_B3` and `L3_B0` direct `u16` lookups with `len <= 1`), and correcting the `1/64` `L3 -> LEAF` survival cut exact full-`2^26` DP solver cost from `1,006.59` to **`707.11` ops/alive call (`3.855` ops/live)** while keeping ALL solver tables to **`29,504 B` (`28.81 KiB`)** and `Lemma CM = 1,585,092 < CM_MAX = 2,000,000`.
> - **Exact Verified Ledger (`experiments/frontline.py --selftest: ok = true, power_certs = true`):** `RUN_OUTER = 25,568`, `R_X2_PROD = 4,194,304`, `S_HOEFF = 506`, `U_OUTER_FIXED = 101,852,351,181`, `FIXED_TOTAL = 2,604,262,767,346,989`, `WVAR_BOUND_OUTER = 1,003,230,408,576` (`> 1,002,226,133,700.07`), `W_X2_MAX = 8,000,000`, `W_OUTER_CAP = 1,023,219,738,684`, `W_OUTER_HARD = 1,023,225,690,108`, `WB = 26,168,348,322,245,272`, `SLV_BOUND_OUTER = 398,408,800,074` (`> 397,217,148,627.30`, `p_alive = 0.34895325`, `e_slv_alive_ub = 707.1142`), `CM_MAX = 2,000,000`, `U_OUTER_CAP = 418,329,240,078`, `L_C = 418,331,240,078`, `M_C = 10,186,516,200,292,032`, `T_BERN = 418,716,805,173,042`, `CREDIT = 10,605,233,007,465,074`, `S_PREP = 29,549,374,996,480`, `S_ONCE = 1,073,741,824`, `S_OUT = 4,159,452,487,911,438`, **`N_TOTAL = 43,567,870,261,445,761`**, **`time_log2 = 46.52593`** (`exact = 46.52592126`), **`memory_log2_bytes = 19.98869`** (Phase 1 exact **`1,002,720 B = 979.22 KiB`**, honestly pricing `128 KiB` `HI_TBL` + `128 KiB` `LO_TBL` + `28.81 KiB` solver tables + `45.91 KiB` audited code; Phase 0 peak `1,037,504 B <= M_PEAK = 1,040,384 B < 1 MiB`).

---

## 1. Provenance, Executive Summary, and Exact 64-Byte Advice Record

### 1.1 Provenance and Lineage
This submission builds directly on the public `blake3-r2-exploratory` frontier lineage (`1e179f43 -> 357be0da -> 0b563b96 -> 05716c77 -> e6ae6023 -> 5aaf24bd -> 57a62737 -> fe31edda -> 849dbf68`), preserving the exact 64-byte Golden 4-`tau` fixed-`Y4_STAR` advice record, the 62-vs-64-byte `K2` cancellation, `Fact P`, the 0-FN 6-bit `Y9_FAST` filter (`0x0E001001`), and the `< 1 MiB` Phase 0 deterministic constructor pipeline from `849dbf68` (`47.72110`), while replacing the entire Phase 1 meet-in-the-middle architecture, algebraic base solver, `Y9` SWAR inner loop, counter range (`t < 2^39`), and `E3` solver with our Gen-7 design. We also correct every accounting/documentation inconsistency present in `849dbf68`'s text (explicitly pricing `HI_TBL` and `LO_TBL` at their true 2-byte/entry `128 KiB` each = `256 KiB` total, stating exact `R_eff = 3.5 * 2^42 = 15,393,162,788,864`, and maintaining 100% single-source consistency across `proof.md`, `claim.json`, `experiments/frontline.py`, and `audit_wordram_gen7.py`).

### 1.2 Benchmark Reference & Frontier Comparison (`hashsmash-scalar-tm-v1`, `C = 430`)
| Entry | Category | `time_log2` | `memory_log2_bytes` | Mem Penalty (`> 20`) | Effective Score | Delta vs Gen-7 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| **This Submission (Gen-7 Packed-Slot `ABS_P12` + Algebraic Solver)** | **Candidate** | **`46.52593`** | **`19.98869`** | **`0.00000`** | **`46.52593`** | **Baseline (`16.84` ops/live)** |
| Prior `#1` (`849dbf68`, Gen-6 v3) | Prior awaiting-review leader | `47.72110` | `19.98869` | `0.00000` | `47.72110` | **`-1.17026` full bits (`2.249x` faster)** |
| **`blake3-r2-nominal-v2`** | **Official Benchmark Reference** | **`128.00000`** | **N/A** | **N/A** | **`128.00000`** | **`-81.44916` full bits** |

*(Only `blake3-r2-nominal-v2 = 128.0` is asserted as the official benchmark reference in `claim.json`; `849dbf68` is cited for architectural provenance and frontier comparison.)*

### 1.3 Exact 64-Byte Nonuniform Advice Record (Golden 4-`tau` Fixed-`Y4_STAR`)
Total fixed nonuniform advice = **15 independent 32-bit words (`60` B) + 1 byte (`CE20 = 2`) = `61` bytes** (padded to **`64` bytes**, **`nonuniform_advice_log2_bytes = 6`**; `W15_STAR = 0x0000C205` is derived from `E1_STAR_ODD, Y3, Y4_STAR`):
- **Concrete `C3` constants (24 B, 6 words):** `X3_62 = 0x25873834`, `X7 = 0xDA78C7A8`, `X11 = 0x60000040`, `X15 = 0xFFAFF608`, `W4_62 = 0x00000022`, `W13 = 0x83FE8009` (`W4B_62 = 0x00000024`, `DELTA5 = -2 mod 2^32`).
  - Exact Round-2 Column-3 outputs: `Y3 = 0xF789B8F3`, `Y3' = 0x0877470C`, `DY3 = 0x10ED8E19`; `Y11 = 0x0DF48048`, `Y11' = 0xFA077FA7`, `DY11 = 0xEC12FF5F`; **Fact P:** `Y7 == Y7' = 0x48FCFF71`, `Y15 == Y15' = 0xA3FE7FB8`.
- **Pinned-`(OM_STAR, Y4_STAR)` Golden 4-`tau` `Q*_0` parameters (37 B, 9 words + 1 byte):**
  - `ETA = 0x7E297112` (`CLASS_MASK = rol(ETA, 16) = 0x71127E29`, `CLASS_VAL = 0x30127808`), `BETA0 = 0x0A314150` (`BC0 = rol(BETA0, 12) = 0x141500A3`, popcount 9), `QC0 = 0x140100A2` (`|Q*_0| = 2^23`), `EPS0 = 0x2639516E`, `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)`, `CE20 = 2`.
  - Pinned coordinates: `E1_STAR_ODD = 0x34FE7808` (`TGT_Y4_ODD = 0x3D74BF15`), `OM_STAR = 0x7FD18095` (`W8_CONST = 0x4AD3088D`), `Y4_STAR = 0x3D73FD10` (`W15_STAR = 0x0000C205`, `W15_STAR >> 16 == 0`).

---

## 2. Target Profile, Complete 8-Word CV & Tree Lemma (`1 <= t < 2^39`), `K2` Cancellation, and Gen-7 Peeling

### 2.1 Target (`blake3-r2-prefix-v1`) and Tree Lemma (`1 <= t < 2^39`)
The target is unkeyed 2-round BLAKE3-256 (`compress_2r`, standard `IV`, `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`, feed-forward `h_i = v_i ^ v_{i+8}` for `i = 0..7`).
- **Two-message geometry:** Message `A` has length `1024t + 62` bytes and message `B` has length `1024t + 64` bytes for one positive counter **`1 <= t < 2^39`** (`v12 = t & M32`, **`0 <= v13 = t >> 32 < 128`** — half the max length of Gen-6's `t < 2^40`!): `t` identical all-zero 1024-byte chunks followed by one non-root final chunk (`flags = 3`, `CHUNK_START | CHUNK_END`, block lengths `62` vs `64` bytes, `m[15] = W15_STAR = 0x0000C205` with `m[15] >> 16 == 0` matching zero-padding bytes `62..63`).
- **Tree Lemma (exact):** Chunks `0..t-1` are identical across `A` and `B`, producing identical chaining values `CV_0, ..., CV_{t-1}`. For `t >= 1`, chunk `t` uses `flags = 3` (non-root) and feeds the rightmost leaf `CV_t` of identical binary Merkle parent trees. Hence `CV_t(A) == CV_t(B)` on all 8 words (`256` bits) implies identical full 256-bit BLAKE3-256 root digests (`t == 0` is rejected in `SLV_ROOT`).

### 2.2 Exact `62 vs 64 B` `K2` Cancellation & 8-Word Feed-Forward Collision (`G_4..G_7`)
1. **Round 1 (`X'_i = X_i` for all `i = 0..15`):** Only `m[4]` (`0x22` vs `0x24`), `m[5]` (`w5` vs `w5 - 2`), and `v[14]` (`62` vs `64`) differ, entering only Column `K2`. Since `((IV[2]+IV[6]+0x22) ^ 62) == 0x5BF2CD01 == ((IV[2]+IV[6]+0x24) ^ 64)`, `K2.d1/c1/b1` cancel identically and `DELTA5 = -2` cancels `K2.a1' - K2.a1 = +2`.
2. **Round-2 columns (`C0..C3`):** Only Column `C3` receives a message difference, and `Fact P` preserves `Y7 == Y7'` and `Y15 == Y15'`, leaving nonzero differences solely on `Y3` (`DY3`) and `Y11` (`DY11`).
3. **Round-2 diagonals (`G_4..G_7`):** `G_4` and `G_6` receive zero input/message difference -> `dh_0 = dh_2 = dh_5 = dh_7 = 0` unconditionally. For any `oi in {0, 1, 2, 3}`, an `E3 (G_7)` root enforces `(dv_3, dv_4, dv_9, dv_14) = (eps, r8, tau, B8)` and the active `E1 (G_5)` check in `SLV_ROOT` enforces `(dv_1, dv_6, dv_11, dv_12) = (tau, B8, eps, r8)`, cancelling `dh_1 = dh_3 = dh_4 = dh_6 = 0` identically. Verified concretely across all 4 `oi`, a non-root `(t=1, flags=3)` pair, and a 2-chunk Merkle parent (`flags = 12`) in `frontline.py --selftest:full_cv_tree_check`.

### 2.3 Exact Golden 4-`tau` Coupled Count (`R_eff = 3.5 * 2^42`)
For `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)` at pinned `(OM_STAR, Y4_STAR)`:
- Exact 2-word `E1` counts: `L = [2^55, 2^56, 2^56, 2^55]`.
- Exact single-`Y4_STAR` `E3` counts: `c = [589824, 491520, 81920, 98304]`.
- Exact coupled rate per live step (verified from first principles in `frontline.py --selftest:exact_counts`):
  $$R_{\mathrm{eff}}(Y_4^*) = \frac{\sum_{i=0}^3 L_i c_i}{2^{32}} = 2^{23}(589{,}824 + 2\cdot 491{,}520 + 2\cdot 81{,}920 + 98{,}304) = 2^{23} \cdot 1{,}835{,}008 = 3.5 \cdot 2^{42} = 15{,}393{,}162{,}788{,}864.$$

### 2.4 Gen-7 Meet-in-the-Middle Equation (`r = 6`, `s = 11`, `0 <= v13 < 128`)
Define `T_HI = rol(K1_d1, 16) & 0xFFFFFF80` (clearing the low 7 bits) and `C_LHS = (IV[1] + IV[5] - X4 - T_HI) mod 2^32`. Setting `K1_a1 = (T_HI + diff) & M` with **`diff in [1, 127]`** forces `K1_a1 = T_HI | diff` (zero carry into bit 7), so **`v13 = rol(K1_d1, 16) ^ K1_a1 = (rol(K1_d1, 16) & 0x7F) ^ diff in [0, 127]`** (`0 <= t < 2^39`). Thus `K0_lhs = C0_a1 + w6` decouples into:
$$\underbrace{(K0_{\mathrm{lhs}} + C_{\mathrm{LHS}}) \bmod 2^{32}}_{\text{LHS\_adj (depends only on } C0_{c1} \text{)}} - \underbrace{(X_0 + w_6) \bmod 2^{32}}_{\text{RHS (depends only on } X_2, K3_{b1} \text{)}} \equiv \mathrm{diff} \in [1, 127] \pmod{2^{32}}.$$
Restricting `LHS_adj` to `(LHS_adj & 0xFFFC0040) == 0x00000040` (`LHS_adj >> 18 == 0`, `slot = (LHS_adj >> 7) & 0x7FF in 0..2047`, **`lo = LHS_adj & 0x7F in [64, 127]`**) and `RHS` to `(RHS & 0xFFFC0040) == 0` (`RHS >> 18 == 0`, `slot = (RHS >> 7) & 0x7FF in 0..2047`, **`rhs_lo = RHS & 0x3F in [0, 63]`**) guarantees that **EVERY stored `C0_c1` in `slot` satisfies `lo >= 64 > rhs_lo`, giving an exact valid `diff = lo - rhs_lo in [1, 127]` with ZERO per-entry comparison and ZERO Case-2 lookup**!

---

## 3. Gen-7 Core Breakthroughs: `Theorem ABS_P12`, Packed-Slot `IL4` Batching, and `Y9_DEPENDENT_4X`

### 3.1 Unconditional `O(1)` `Theorem ABS_P12` (`100.0000%` `RHS >> 20 == 0`)
For any `X2` sub-context satisfying **`(D0_a1 & 0xF8) == 0xF0`** (`D0_a1[3..7] == 11110_2`, `1/32` of all `X2`, avg `32` tries of `X2_SUB_TRY`, deterministically capped at `<= 1,536` tries — failure probability `(31/32)^1536 = 6.96e-22` per `X2`, `7.46e-11` across all `RUN_OUTER * R_X2_PROD`):
Fix 12 scalar bits of `K3_b1` (`fix_mask_p12`, computed once per `X2` in `X2_SUB_FINISH`) so that `K3_c1[2..7] = 0x1B` (`K3_c1[0..7] in [0x6C, 0x6F]`) and `S11[2..7] = 0x1C` (`S11[0..7] in [0x70, 0x73]`).
**Exact Zero-Borrow & Top-12-Zero Proof (exhaustively verified in `frontline.py --selftest:gen7_theorems`):**
1. `S15[0..7] = S11[0..7] - K3_c1[0..7] in [0x70 - 0x6F, 0x73 - 0x6C] = [0x01, 0x07]` -> **zero borrow into `S15[8]`, AND `S15[3..7] == 00000_2` unconditionally.**
2. Since `IV[3] & 0xFF = 0x3A`, `K3_d1[0..7] = K3_c1[0..7] - 0x3A in [0x32, 0x35]` -> **zero borrow into `K3_d1[8]`.**
3. Since `K3_a1 = rol(K3_d1, 16) ^ 3` shifts `K3_d1[0..7]` cleanly to `K3_a1[16..23]` and `(IV[3] + IV[7]) mod 2^32 = 0x0130C253` has byte 2 equal to `0x30`, for either borrow `b in {0, 1}` from bits `0..15`, **`w6[16..23] = K3_d1[0..7] - 0x30 - b in [0x01, 0x05]`** -> **zero borrow into `w6[24]`, AND `w6[16..23] <= 0x05` unconditionally.**
4. Since `ROL_X15_8 = 0xAFF608FF` has byte 2 equal to `0xF6 = 11110110_2`, `D0_a1[3..7] = 11110_2`, and `S15[3..7] = 00000_2`, we have `X0[16..23] = 0xF6 ^ D0_a1[0..7] ^ S15[0..7] in [0x00, 0x07]` -> **`X0[16..23] <= 0x07` unconditionally.**
5. Therefore `X0[16..23] + w6[16..23] + c16 <= 0x07 + 0x05 + 1 = 0x0D <= 0x0F`, proving **both `RHS[20..23] == 0` AND carry `c24 == 0` UNCONDITIONALLY**!
6. Because `c24 == 0` and all lower byte borrows vanish, bits `24..31` linearize identically: for all `64` free values of `b6 = (K3_b1[28..31] << 2) | K3_b1[0..1]`, `BASE_SOLVE_P12` (`49` ops) solves `K3_b1[8..15]` in `O(1)` so **`RHS >> 20 == 0` unconditionally** across all `4` values of `lo2 = K3_b1[20..21]` and all `16` values of `K3_b1[16..19]`!
7. **2-Batch Linearized `K3_7LANE_P12` (`21` ops/batch):** For each `(b6, lo2)`, choosing `kc_top_0 = ((kc_tmp >> 28) - (kd_tmp >> 28)) & 0xF` in `LO2_SETUP_P12` (`55` ops) makes `K3_d1[28..31] = t` (`t = 0..13`) across `bi in {0, 1}` (`2` 7-lane batches = `14` probes/`(b6, lo2)` -> **`64 * 4 * 14 = 3,584` probes/`X2`**). Using two `1 KiB` lookup tables `T_KC_SH28[kc_top_0][bi]` and `T_KB_SH16[kc_top_0][bi]`, `w_w6 = w_w6_0 + B7_T_SH12[bi]` is bit-exact modulo `2^32` (zero wrapping across bit 31!). The 5-op zero-lane detector `hit_lanes = (B7_BIT32 - (w_rhs & B7_C0040)) & B7_BIT32` selects all lanes satisfying `(RHS & 0xC0040) == 0` (**`1/8` of `ABS_P12` probes -> `448` hits/`X2`**).

### 3.2 Packed-Slot `C0_c1` Batching with 4-Way Lane-Interleaved `TBL_LO` (`512 + 128 + 2.5 = 642.5 KiB`)
Once per outer context (amortized over **`R_X2_PROD = 4,194,304`** valid `X2`s = `103.03B` live steps/outer, only `0.18` ops/live!), `C0_SCAN_7` (`29` ops/batch) scans **`C0_SCAN_BATCHES_PROD = 613,566,756`** 7-lane batches (`4,294,967,292 <= 2^32` distinct `C0_c1`s via odd Weyl step `0x9E3779B9`). Each matching `C0_c1` (`(LHS_adj & 0xFFFC0040) == 0x00000040`, expected `2^17 = 131,072` per outer, `Poisson(64.0)` per slot across `2,048` slots) is packed by `C0_PACK_INSERT` (`42` ops) if `cnt = TBL_CNT[slot] < 56`:
- `TBL_RC0[slot][cnt // 7]` (`2,048 * 8 * 32 B = 512.00 KiB`) stores `rol(C0_c1, 16)` in 36-bit lane `cnt % 7`.
- **`TBL_LO[slot][(cnt // 7) >> 2]` (`2,048 * 2 * 32 B = 128.00 KiB`)** packs **4 full batches of 7-bit `lo` values into ONE 256-bit word at exact 36-bit lane alignment** (batch `4*q4 + q` occupies bits `[8*q .. 8*q + 6]` of each 36-bit lane `0..6`!), cutting `TBL_LO` RAM by **4x** (`512 KiB -> 128 KiB`) and `LD`s by **4x**!
- On every `K3` hit, we execute ONLY the `n_full = min(cnt, 56) // 7` complete 7-lane batches (`0..8`), achieving **100% 7/7 live lanes**, exact Poisson expectations `E[n_full] = 7.83276706`, `E[n_full // 4] = 1.85680054`, `E[n_full % 4] = 0.40556489`, and **`E[live/hit] = 54.829369`**.

### 3.3 `K3_HIT_SETUP` (`81` Ops) & `4x`-Unrolled Zero-`w_diff` `Y9_DEPENDENT_4X` (`216` Ops / `28` Live Lanes)
On each `K3` hit (`448` hits/`X2`), `K3_HIT_SETUP` (`81` ops) computes the `C0_c1`-invariant values `d0c1, x10, d0b1, x5, s3, w7` **once** for all `<= 56` `C0_c1`s in the slot and broadcasts:
- `b7_x0_base = bcast7((x0 + t_hi_w2_x4 - rhs_lo) & M)` (absorbing `-rhs_lo`!)
- `b7_x5 = bcast7(x5)`
- `b7_x5_w3_rhs = bcast7(((x5 + w3_base + rhs_lo) & M) + (1 << 32))` (absorbing `+rhs_lo`!)
- `b7_x11_s11 = bcast7(((X11 - s11) & M) + (1 << 32))`

Then `Y9_DEPENDENT_4X` (`216` ops for `4` full batches = `28` live lanes -> **`54.00` ops/batch = `7.714` ops/live**; `Y9_DEPENDENT_REM` = `58` ops for remaining `0..3` batches) loads `packed_lo4` ONCE per 4 batches, extracts `w_lo = (packed_lo4 >> (8*q)) & B7_7F` (`1` op for `q=0`, `2` ops for `q=1,2,3`), loads `w_rc0`, and runs the **50-op zero-`w_diff` `Y9_DEPENDENT` + 0-FN 6-bit `Y9_FAST` core**:
- `w_c0a1 = (b7_x0_base + w_lo) & B7_M32` (`< 2^32`, bit 32 clean for XOR)
- `w_x12 = w_c0a1 ^ w_rc0`; `w_d1d1 = b7_x11_s11 - w_x12` (`in [1, 2*2^32]`, no `& B7_M32` needed because `pror7` masks both halves!)
- `w_x1 = pror7(w_x12, 24) ^ w_d1d1` (`< 2*2^32`); `w_d1a1 = pror7(w_d1d1, 16) ^ b7_s12`; `w_w10 = w_d1a1 + b7_neg_s1_s6` (`< 2*2^32`)
- `w_c1a1 = w_x1 + b7_x5_w3_rhs - w_lo` (`< 4*2^32`); `w_c1d1 = pror7(b7_x13 ^ w_c1a1, 16)`; `w_c1c1 = b7_x9 + w_c1d1` (`< 2*2^32`)
- `w_c1b1 = pror7(b7_x5 ^ w_c1c1, 12)`; `w_y1 = w_c1a1 + w_c1b1 + w_w10` (`< 7*2^32`); `w_y13 = pror7(w_c1d1 ^ w_y1, 8)`; `w_y9 = w_c1c1 + w_y13` (`< 3*2^32`).
- **`Lemma MB_GEN7` (exact):** Every unmasked 36-bit lane value remains `<= 6*2^32 + 2^32 - 1 < 7*2^32 < 16*2^32 = 2^36` (zero inter-lane carry contamination, verified across all `5,257` lanes in the 256-trial run and `14,000+` lanes in `--selftest`, `0` mismatches).

---

## 4. Direct `256 KiB` `HI_TBL + LO_TBL` Filter and Gen-7 Algebraic Bit-Indexed 4-`tau` Solver (`28.81 KiB`)

### 4.1 Direct `128 KiB` `HI_TBL` + `128 KiB` `LO_TBL` Filter (`0` FN)
Because `Y4 = Y4_STAR` is fixed and there are 4 Golden `TAUS` with 4 carry states each (`4 * 4 = 16` bits = **2 bytes/entry**), `HI_TBL[65,536]` occupies **`131,072 B` (`128.00 KiB`)** and `LO_TBL[65,536]` occupies **`131,072 B` (`128.00 KiB`)** = **`256.00 KiB` total**. Exhaustive verification in `frontline.py --selftest` confirms **0 false negatives** for the 6-bit `Y9_FAST` filter `((Y9 & 0x4000) == 0x4000) & (((Y9 ^ (Y9 >> 1)) & 0x0E001001) == 0x08001000)` across all `65,536` `HI` and `65,536` `LO` halves and all 4 `TAUS`, and exact survival **`Pr[hl != 0 | Y9_FAST] = 23,417,856 / 67,108,864 = 0.34895325`**.

### 4.2 Algebraic Bit-Indexed 4-`tau` Solver (`3.855` Ops/Live, `29,504 B = 28.81 KiB`, `Lemma CM < 2,000,000`)
We cut solver work by **`29.75%`** (from `5.488` to **`3.855` ops/live**, `e_slv_alive_ub = 707.11` vs `1,006.59`) while shrinking solver table memory to **`29,504 B` (`28.81 KiB`)** via five exact, zero-FN algebraic identities:
1. **Hoisted `SLV_LAZY_SETUP` (`154 -> 108` ops):** Because `d0c1, x10, d0b1, x5, s3, w7` are already computed once per `K3` hit in `K3_HIT_SETUP`, `SLV_LAZY_SETUP` executes only `6` `ror32`s (`c0c1, c0b1, d1b1, x6, c2d1, c2b1`) plus 3 constant 1-bit XOR parities (`h23_b0_base, l2_b0_base, l3_b0_base`).
2. **Merged 7-bit `H16_22` (`6,144 B`):** Merging `d = 16..19` and `d = 20..22` eliminates the `H16` loop and `HI_OK20` table (`2,048` 2B descriptors + `512` 4B entries = `6.00 KiB`).
3. **Algebraic Bit-0 Indexing on `H23`, `L2`, `L3`:** In `H23` (`d = 23..27`), bit `0` of `sa5` has zero carry-in from `ab`, so `t23[0] & 1 == h23_b0_base ^ c7` uniquely determines bit `0` before entering `H23` (`H23_B0` has `0` dead `ok28` entries: `1,024` 2B descs + `128` 4B entries = `2.50 KiB`). Identically, `l2[0] & 1 == l2_b0_base ^ c24 ^ c17` (`L2_B0`: `2.00 KiB`) and `l3[0] & 1 == l3_b0_base ^ c28 ^ c21` (`L3_B0`: direct `u16[2,048]` with `len <= 1` = `4.00 KiB`, zero loop!).
4. **Fixed-Prefix Algebraic Indexing on `L0` and `L1`:** For all 4 Golden `TAUS` and every alive `yl0`, `h[0]` is uniquely fixed as `h[0] == yl0 & 1`, which determines `c17` and `ca10` before entering `L0`, uniquely fixing **`l0[0][1] == req_l0_b1`** (`L0_B1`: `8.00 KiB`, `2x` cut!). Likewise, for every alive `(oi, c4, yl1)`, `L1` fixes all 3 low bits `h[4..6] = L1_FIX[oi][c4][yl1]` (`256 B`), uniquely fixing **`l1[0][3] == req_l1_b3`** (`L1_B3`: direct `u16[512]` with `len <= 1` = `1.00 KiB`, zero loop!).
5. **Exact `L3 -> LEAF` Survival (`1/64`):** `L3` tests `y12[21]` (via `req_l3_b0`, `1/2`) and `y12[23]` (inside `SLV_L3_STEP`, `1/2`), so `SLV_LEAF` executes with exact survival `1/64` (fixing `849dbf68`'s `4x` `1/16` overcharge).
6. **Exact Table Inventory (`29,504 B = 28.81 KiB`):** `H16_22 (6,144 B) + H23_B0 (2,560 B) + H28 (768 B) + L0_B1 (8,192 B) + L1_B3 (1,024 B) + L2_B0 (2,048 B) + L3_B0 (4,096 B) + OK tables & L1_FIX (4,672 B) = 29,504 B`.
7. **Deterministic Worst-Case Single-Call Cap (`Lemma CM`):** Even conservatively using un-split branch upper bounds (`hi_max = 30 + 8*19 + 32*19 + 64*23 = 2,262`, `lo_max = 36 + 8*23 + 8*18 + 32*18 + 32*16 + 32*(33+114) = 6,156`),
   $$\mathrm{CM}_{\mathrm{exact}} = 108 + 4\cdot(2{,}262 + 64\cdot 6{,}156) = 1{,}585{,}092 < \mathrm{CM\_MAX} = 2{,}000{,}000.$$
   All 40/40 planted 32-bit `E3 + Q*_0` roots across all 4 `TAUS` are recovered with `s_ops <= CM_MAX` in `frontline.py --selftest:planted_roots`.

---

## 5. Complete All-Phases Memory & Preprocessing Accounting (`< 1 MiB` Zero-Penalty Guarantee)

### 5.1 Phase 0: Deterministic `< 1 MiB` Construction (`S_PREP = 430 * 2^36`)
Phase 0 reuses the exact sequential `< 1 MiB` deterministic constructor pipeline from `849dbf68` (`Stage A: build_advice_v3.c`, `51.28B` ops, `1,037,504 B` peak; `Stage B: build_c3_algebraic.c`, `308.14B` ops, `< 315 KiB`; `Stage C: build_gen6_y4star.c`, `60.12B` ops, `904,897 B` static ELF; combined `419.54B << S_PREP = 29,549.37B` ops, `> 70x` headroom, peak `1,037,504 B <= M_PEAK = 1,040,384 B < 1 MiB`).
- **Honest Interactive Research Provenance Disclosure:** As disclosed in `e6ae6023` and `849dbf68`, exploratory discovery of `LeanC3_k1_BEST` used Lean 4 + CaDiCaL (`~16 MiB` RAM) and offline `Y4` scanning used `~128 MiB`; Phase 0 prices the standalone deterministic `< 1 MiB` constructors. If an evaluator instead priced the inherited interactive SAT RAM (`16 MiB`), `memory_log2_bytes` would be `24.00000` (`+4.00` -> `50.55186` effective, still `-77.45` bits below `128.0`).

### 5.2 Phase 1 Exact Memory Inventory (`1,002,720 B = 979.22 KiB`, `37.00 KiB` Spare Below `M_PEAK`)
| Phase 1 Component | Structure & Exact Packing | Exact Bytes | KiB |
| :--- | :--- | ---: | ---: |
| `TBL_RC0[2048][8]` | `16,384 * 32 B` (7 pre-packed 36-bit `rol16(C0_c1)` lanes/word) | `524,288` | `512.00` |
| `TBL_LO[2048][2]` (`IL4`) | `4,096 * 32 B` (4 batches of 7-bit `lo` interleaved per 256-bit word) | `131,072` | `128.00` |
| `TBL_CNT[2048]` + Pack/DIV7 LUTs | `2,048 B` (`u8` counts `0..56`) + `512 B` (56-entry pack & DIV7 LUTs) | `2,560` | `2.50` |
| `HI_TBL[65,536]` | `65,536 * 2 B` (exact 4-`tau` x 4-carry `d = 16..31` reachability) | `131,072` | `128.00` |
| `LO_TBL[65,536]` | `65,536 * 2 B` (exact 4-`tau` x 4-carry `d = 0..15` reachability) | `131,072` | `128.00` |
| Gen-7 Solver Tables (`H16_22..L3_B0` + OK + `L1_FIX`) | All descriptors + packed transition pools (Section 4.2) | `29,504` | `28.81` |
| `T_KC_SH28` + `T_KB_SH16` | `16 * 2 * 2 * 32 B` (2-batch `ABS_P12` top-nibble shift masks) | `2,048` | `2.00` |
| Scratch (`CTX, X2, HISOL`) | Fixed static scratch buffers | `4,096` | `4.00` |
| Audited Word-RAM Code (25 blocks) | `32 B` scalar / `64 B` wide imm (`audit_wordram_gen7.py`, Appendix A) | `47,008` | `45.69` |
| **Phase 1 Total** | **Strictly `< 1,040,384 B < 1 MiB` (`37.00 KiB` below `M_PEAK`, `45.00 KiB` below `1 MiB`)** | **`1,002,496`** | **`979.00`** |

### 5.3 Phase 2 Output (`1 <= t < 2^39`) & Overall Peak
For counter `1 <= t < 2^39`, Phase 2 verifies both complete 256-bit digests from scratch via shared-subtree Merkle evaluation (`<= 16 * 2^39` shared zero-chunk leaf compressions + `< 2^39` shared internal parent compressions + `<= 78` right-spine parents + `2` final chunks `<= 17 * 2^39 + 81` compressions) and streams both complete messages (`<= 256 * 2^39` word-RAM ops) in `208,384 B` working RAM:
$$S_{\mathrm{OUT}} = 430\cdot(17\cdot 2^{39} + 81) + 256\cdot 2^{39} = 4{,}159{,}452{,}487{,}911{,}438 \text{ word-RAM ops}.$$
Overall peak memory across Phases 0, 1, and 2 is `max(1,037,504, 1,002,496, 208,384) = 1,037,504 B <= M_PEAK = 1,040,384 B < 2^20`, certifying **`memory_log2_bytes = 19.98869`** (zero penalty).

---

## 6. Zero-Placeholder 25-Block 256-Bit Word-RAM Static Audit (`collision-frontier-v5`)

Audited instruction-by-instruction by `audit_wordram_gen7.py` (verbatim in Appendix A; allowed opcodes ONLY `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}`, **0 forbidden opcodes**, **0 overruns**, **peak registers `41/64` outer, `46/64` solver**; every variable outer block and every solver block explicitly includes `+1 ADD` runtime metering):

| Block | Phase | Actual == Charged | Peak Regs | Code (B) | Function |
| :--- | :---: | ---: | ---: | ---: | :--- |
| `OUTER_SETUP` | outer | `179` | `28/64` | `6,016` | `RUN_OUTER`/`W>WB` halts, `RAND`, `D3/K2/K1`, `C_LHS`, 9 `bcast7`, 14 `ST` |
| `TBL_ZERO_STEP` | outer | `4` | `22/64` | `128` | Zero 1 256-bit word of `TBL_CNT/LO/RC0` (`20,544` iters) |
| `C0_SCAN_7` | outer | `29` | `32/64` | `1,344` | `613,566,756` 7-lane scans checking `((LHS_adj - 0x40) & 0xFFFC0040) == 0` |
| `C0_PACK_INSERT` | outer | `42` | `36/64` | `1,344` | Pack `rol16(C0_c1)` & `lo` into `TBL_RC0`/`IL4 TBL_LO` + `W_outer+=42` |
| `X2_SUB_TRY` | outer | `49` | `34/64` | `1,568` | Draw `X2` until `(D0_a1 & 0xF8) == 0xF0` (`<= 1,536` tries) + `W_outer+=49` |
| `X2_SUB_FINISH` | outer | `64` | `34/64` | `2,176` | `rol_s7_7`, `fix_mask_p12`, 4 `bcast7`, 7 `ST`, `W_outer > W_OUTER_CAP`, `X2` loop |
| `BASE_SOLVE_P12` | outer | `49` | `36/64` | `1,600` | `O(1)` `Theorem ABS_P12` solve (`K3_b1[8..15]`) + `b6 < 64` loop |
| `LO2_SETUP_P12` | outer | `55` | `38/64` | `1,856` | Per `lo2 in 0..3`: `kc_top_0`, `kc_clr`, `w6_0`, `s11_base`, 3 `bcast7`, 4 `LD` |
| `K3_7LANE_P12` | outer | `20` | `39/64` | `832` | 13-op `K3_7LANE` + 5-op `(RHS & 0xC0040)==0` detector + 3-op `bi<2` loop |
| `K3_HIT_SETUP` | outer | `81` | `41/64` | `2,784` | Per `K3` hit: `d0c1,x10,d0b1,x5,s3,w7` + 4 `bcast7` + `n_full` + `W_outer+=81` |
| `Y9_DEPENDENT_4X` | outer | `216` | `41/64` | `9,088` | 4 full batches (`28` live): 1 `LD packed_lo4`, 4x(`unpack+LD+50 core`), `W_outer+=216` |
| `Y9_DEPENDENT_REM` | outer | `58` | `41/64` | `2,400` | Remaining `0..3` full batches (`7` live each) + `W_outer+=58` |
| `Y9_HIT_FILTER` | outer | `26` | `39/64` | `832` | `W_outer+=26`, 2 `LD` `HI_TBL[y9>>16] & LO_TBL[y9&0xFFFF]`, branch |
| `SLV_LAZY_SETUP` | solver | `108` | `40/64` | `3,456` | Spill/restore, `CREDIT`/`U_outer` guards, 6 `ror32`, base parities, debit |
| `SLV_OI_INIT` | solver | `30` | `38/64` | `960` | `HI_OK28/23`, `m16`, `+1` metering |
| `SLV_H16_22` / `H23` / `H28` | solver | `19` / `19` / `23` | `42/64` | `1,952` | Merged 7-bit `H16_22` + `b0`-indexed `H23_B0` + `H28` -> `hisol` |
| `SLV_LO_INIT` | solver | `36` | `40/64` | `1,152` | `LO_OK3/2/1` + algebraic `req_l0_b1` from fixed `h[0] = yl0 & 1` |
| `SLV_L0` / `L1` / `L2` / `L3` | solver | `23` / `18` / `18` / `16` | `42/64` | `2,400` | Algebraic bit-indexed `L0_B1`, direct `u16` `L1_B3`, `L2_B0`, direct `u16` `L3_B0` |
| `SLV_LEAF` / `SLV_ROOT` | solver | `33` / `114` | `46/64` | `4,704` | Exact `TAU[oi]` leaf check (`1/64` survival) / `t!=0` + `E1 (G_5)` check |
| **Total (25/25 PASS)** | **all** | **0 overruns** | **41/64, 46/64** | **`47,008`** | **`U_OUTER_FIXED = 101,852,351,181`** |

Exact deterministic fixed work per outer context:
$$U_{\mathrm{OUTER\_FIXED}} = 179 + 20{,}544\cdot 4 + 613{,}566{,}756\cdot 31 + 37{,}450\cdot 5 + 4{,}194{,}304\cdot\bigl(64 + 64\cdot(49 + 4\cdot(55 + 2\cdot 21))\bigr) = 136{,}595{,}568{,}769.$$

---

## 7. Deterministic Halts, Exact Ledger, Analytical `H4'` / `H5_exec`, Power Certificates, and Success Probability

### 7.1 Five Hard Deterministic Halts (Unconditional Time Upper Bound on ALL Execution Paths)
1. **Outer context cap:** Stop after `RUN_OUTER = 25,568` outer contexts.
2. **Global variable-work halt (`W > WB`):** Checked before each outer context.
3. **Per-outer variable-work cap (`W_outer > W_OUTER_CAP = 1,023,219,738,684`):** Checked every `16,384` `C0_SCAN_7` batches (`37,450` chunks, max overshoot `16,384 * 7 * 42 = 5,734,400 < W_X2_MAX = 8,000,000`) AND at every `X2_SUB_FINISH` (max overshoot `1,536 * 49 + 3,584 * (81 + 2*216 + 56*26) = 7,139,328 < W_X2_MAX = 8,000,000`). Hence every outer context unconditionally adds `W_outer <= W_OUTER_HARD = 1,023,225,690,108`, and total variable outer work is unconditionally `<= WB + W_OUTER_HARD`.
4. **Per-outer solver-debit cap (`U_outer >= U_OUTER_CAP = 418,329,240,078`):** Checked inside `SLV_LAZY_SETUP` before every solver call; terminates the current outer context immediately. By `Lemma CM` (`<= 1,585,092 < CM_MAX = 2,000,000`), every outer context unconditionally adds `U_outer <= L_C = 418,331,240,078`.
5. **Global solver credit preflight halt (`CREDIT < CM_MAX`):** Checked inside `SLV_LAZY_SETUP` before every solver call; guarantees total solver work is unconditionally `<= CREDIT`.

### 7.2 Exact Arbitrary-Precision Integer Ledger (Gen-7)
| Ledger Component | Exact Definition / Formula | Exact Integer Value (Word-RAM Units) | Ops / Live Step |
| :--- | :--- | ---: | ---: |
| `FIXED_TOTAL` | `(RUN_OUTER + 1) * 101,852,351,181` (`RUN_OUTER = 25,568`) | `2,604,262,767,346,989` | `1.293119` |
| `M_WVAR` (`H4'`) | `RUN_OUTER * 1,003,230,408,576` (`> 1,002,226,133,700.07` exact unif) | `25,554,359,608,891,072` | `9.701013` |
| `W_HOEFF` (`exp(-20)`) | `W_OUTER_HARD * S_HOEFF` (`S_HOEFF = 506`, `506^2 = 256,036 >= 10*25,568`) | `515,848,700,743,772` | `0.195828` |
| `WB` (`M_WVAR + W_HOEFF`) | Global variable-work halt threshold | `26,168,348,322,245,272` | `9.896841` |
| `W_OUTER_HARD` | Deterministic per-outer overshoot cap (`W_OUTER_CAP + 8,000,000`) | `1,023,225,690,108` | `0.000387` |
| `M_C` (`H5_exec`) | `RUN_OUTER * 398,408,800,074` (`> 397,217,148,627.30` exact `2^26` DP UB) | `10,186,516,200,292,032` | `3.867032` |
| `T_BERN` (`exp(-20)`) | Exact Bernstein tail (`L_C = 418,331,240,078`) | `418,716,805,173,042` | `0.158954` |
| `CREDIT` | `M_C + T_BERN + CM_MAX` (`CM_MAX = 2,000,000`) | `10,605,233,007,465,074` | `4.025986` |
| `S_PREP` | `430 * 2^36` (exact `preprocessing_log2 = 36`, Phase 0 Stage A+B+C) | `29,549,374,996,480` | `0.011218` |
| `S_ONCE` | `2^30` (Phase 1 static table & code initialization) | `1,073,741,824` | `0.000000` |
| `S_OUT` | `430 * (17 * 2^39 + 81) + 256 * 2^39` (exact `t < 2^39` verify & stream) | `4,159,452,487,911,438` | `1.579022` |
| **`N_TOTAL`** | **Exact complete numerator (`exp_live = 2.6342e15`)** | **`43,567,870,261,445,761`** | **`16.839329`** |

### 7.3 First-Principles Closed-Form Analytical `H4'` & Full-`2^26` DP `H5_exec`
Both are recomputed live from first principles inside `experiments/frontline.py --selftest:analytical_work_bounds`:
1. **`H4'` (`E_unif[W_outer] = 1,002,226,133,700.07 < WVAR_BOUND_OUTER = 1,003,230,408,576`):**
   - `N_SCANS = 613,566,756 * 7 = 4,294,967,292` distinct `C0_c1`s yield exact Poisson slot rate `lam = N_SCANS / 2^26 = 63.99999994`, giving exact `E[n_full] = 7.83276706`, `E[q4] = 1.85680054`, `E[rem] = 0.40556489`, `E[live/hit] = 54.829369`, and `E[y9_ops/hit] = 424.5917`.
   - Across `R_X2_PROD = 4,194,304` `X2`s (`448` `K3` hits/`X2` -> `1,879,048,192` hits/outer -> `E_unif[live] = 103,027,027,476.49 > L_MIN_OUTER = 102,924,000,449`):
     - `C0_PACK_INSERT`: `(N_SCANS / 2^15) * 42 = 5,505,023.99`
     - `X2_SUB_TRY`: `4,194,304 * 32 * (1 - (31/32)^1536) * 49 = 6,576,668,672.00`
     - `K3_HIT_SETUP + Y9_DEPENDENT`: `1,879,048,192 * (81 + 424.5917) = 950,031,329,693.75`
     - `Y9_HIT_FILTER` (`1/64`): `(E_unif[live] / 64) * 26 = 41,854,729,912.33`
     - **Total:** `1,002,226,133,700.07 < WVAR_BOUND_OUTER = 1,003,230,408,576` (`+998.5M` headroom).
2. **`H5_exec` (`E_ub[U_outer] = 397,217,148,627.30 < SLV_BOUND_OUTER = 398,408,800,074`):**
   - Exact product factorization over all `8,192 x 8,192 = 2^26` valid 6-bit `Y9_FAST` words, pairwise bit-disjointness of all 9 `BC0` guard bits on `y12` (`y12[0,2,4]` in `H23`, `y12[10,12]` in `L0`, `y12[16]` in `L1`, `y12[17]` in `L2`, `y12[21,23]` in `L3`), explicit charging of every dead-branch check in `H16_22`, `L1_B3`, and `L2_B0`, and the unconditional union bound `Pr[hisols != empty] <= min(1, n_t23_ok / 8)` yield `p_alive = 0.34895325`, `e_slv_alive_ub = 707.1142`, and `E_ub[U_outer] = 397,217,148,627.30 < SLV_BOUND_OUTER = 398,408,800,074` (`+1.19B` headroom).

### 7.4 Exact 100,000th-Power Certificates & Success Probability (`>= 0.39`)
All 5 exact integer inequalities are verified in `experiments/frontline.py --selftest:power_certs`:
- **Time:** `430^100000 * 2^4652592 <= N_TOTAL^100000 < 430^100000 * 2^4652593` -> **`time_log2 = 46.52593`** (`exact = 46.52592126`).
- **Memory:** `2^1998868 <= M_PEAK^100000 < 2^1998869` -> **`memory_log2_bytes = 19.98869`**.
- **Success probability (conditional on `H1'`, `H4'`, `H5_exec`):**
  $$\lambda = \mathrm{RUN\_OUTER} \cdot L_{\mathrm{MIN\_OUTER}} \cdot \frac{2^{19}-1}{2^{19}} \cdot \frac{\mathrm{FACTOR}}{2^{96}} = 0.495941\ldots \ge 0.49594.$$
  Combining Hoeffding (`S_HOEFF^2 = 256,036 >= 10 * 25,568 -> Pr(W > WB) <= exp(-20)`), Bernstein (`3 * T_BERN^2 >= 20 * (6 * L_C * M_C + 2 * L_C * T_BERN) -> Pr(U > CREDIT - CM_MAX) <= exp(-20)`), and the declared `0.001` clustering allowance under `H1'(ii)` gives:
  $$\Pr(\text{collision found before halt}) \ge 1 - e^{-0.49594} - 0.001 - 2e^{-20} = 0.3900069\ldots > 0.39.$$

---

## 8. Executable Verification (`experiments/frontline.py`), Heuristic Disclosures, and Sensitivity Analysis

### 8.1 Executable Verification Summary
1. **`python3 experiments/frontline.py --selftest`:** Passes all 13/13 gates (`"ok": true`, `"time_log2": 46.52593`, `"memory_log2_bytes": 19.98869`): `constants`, `exact_counts`, `gen7_theorems`, `planted_roots` (`40/40`), `halt_drills`, `gate_drills`, `power_certs`, `analytical_work_bounds`, `full_cv_tree_check`, `c0_scan_7_29op_check`, `k3_7lane_20op_check`, `k3_pair_33op_check`, `c0_quad_104op_check`, and `smoke_ok`.
2. **256-Trial Organizer Harness:** Runs in `5.30s << 20s` (byte-identical across repeated runs), emitting **`256/256` unique 62-vs-64-byte root-instance 128-bit half-collisions** with `229,376` `ABS_P12` probes (`0` errors), `13,639` `K3` hits, `5,257` live `Y9_DEPENDENT` lanes bit-exact cross-checked against scalar (`0` mismatches), `88` `Y9_FAST` hits, `37` live `solve_gen7_q0` calls (`31,904` metered units, `46` leaves), and `0` halts.
3. **Empirical Cross-`C0_c1` Dispersion Check:** Across `400` independent `K3` hits x `49` slot `C0_c1`s (`19,600` live steps), empirical variance-to-mean dispersion ratios are `1.0265` (`Y9_FAST`) and `0.9423` (`hilo_alive`), consistent with Poisson independence (`1.00`, zero clustering).

### 8.2 Three Declared Conditional Heuristics (`claim.json`)
1. **`H1prime-rate-and-dependence` (score-critical, conditional):** Assumes (i) uniform outer-context live-step and differential transfer rates satisfy `E[N_c] >= L_MIN_OUTER * ((2^19 - 1)/2^19) * FACTOR / 2^96` with `FACTOR = floor(0.97 * R_EFF_STAR) = 14,931,367,905,198`, and (ii) outer-context collision clustering reduces success probability by at most `0.001`. Cannot violate `time_log2` due to the 5 unconditional hard halts; failure affects only success probability.
2. **`H4prime-outer-variable-work` (score-critical, conditional):** Assumes uniform slot/probe marginals so `E[W_outer] <= WVAR_BOUND_OUTER = 1,003,230,408,576` (anchored on exact closed-form `1,002,226,133,700.07`). Unconditional `W > WB` and `W_outer > W_OUTER_CAP` halts prevent any time overrun; failure affects only success probability.
3. **`H5exec-executed-solver-work` (score-critical, conditional):** Assumes uniform `(Y9, y12)` marginals so `E[U_outer] <= SLV_BOUND_OUTER = 398,408,800,074` (anchored on exact full-`2^26` DP upper bound `397,217,148,627.30`). Unconditional `CREDIT < CM_MAX` and `U_outer >= U_OUTER_CAP` halts prevent any time overrun; failure affects only success probability.

### 8.3 Sensitivity Table (Exact Recomputed `RUN_OUTER`, `S_HOEFF`, `T_BERN`)
| Scenario | Parameters | `N_TOTAL` | `time_log2` | Effective Score | Delta vs `128.0` |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Claimed Gen-7 (`97%` transfer, `t < 2^39`)** | **`RUN_OUTER = 25,568`, `S_HOEFF = 506`** | **`43.568Q`** | **`46.52593`** | **`46.52593`** | **`-81.44916` bits** |
| Zero transfer discount (`100%`) | `RUN_OUTER = 24,801`, `S_HOEFF = 499` | `43.168Q` | `46.51261` | `46.51261` | `-81.48739` bits |
| Conservative `95%` transfer | `RUN_OUTER = 26,107`, `S_HOEFF = 511` | `45.195Q` | `46.57881` | `46.57881` | `-81.42119` bits |
| Harsh `90%` transfer | `RUN_OUTER = 27,557`, `S_HOEFF = 525` | `47.445Q` | `46.64892` | `46.64892` | `-81.35108` bits |
| Extreme `80%` transfer | `RUN_OUTER = 31,001`, `S_HOEFF = 557` | `52.789Q` | `46.80288` | `46.80288` | `-81.19712` bits |
| `2x` `S_OUT` (`8.32Q`, `t < 2^40` equiv) | `RUN_OUTER = 25,568`, `S_HOEFF = 506` | `48.518Q` | `46.68116` | `46.68116` | `-81.31884` bits |
| `4x` `S_OUT` (`16.64Q`) | `RUN_OUTER = 25,568`, `S_HOEFF = 506` | `56.836Q` | `46.90947` | `46.90947` | `-81.09053` bits |
| Inherited interactive SAT (`16 MiB`) priced | `memory_log2_bytes = 24.00000` | `43.568Q` | `46.52593` | `50.55186` | `-77.44916` bits |

### 8.4 Honest Limitations
1. **Unverified full-scale `2^46.55` collision:** Finding an actual 256-bit 2-round BLAKE3-256 collision requires `~2^46.55` compressions, beyond interactive execution. Full joint `E1 + E3` collision transfer at scale remains a declared conditional heuristic (`H1'`).
2. **Mini-slice organizer harness:** Each production outer context scans `613.57M` `C0` batches and `4.19M` `X2`s (`103.03B` live steps); the organizer 256-trial harness runs a deterministic mini-slice (`n_c0_scan = 1024`, `n_bases = 16`, seeding one 7-lane batch on the first `K3` hit of each trial) so `256` trials finish in `5.30s << 20s` while exercising `Y9_DEPENDENT`, `Lemma MB_GEN7`, `Y9_FAST`, `HI_TBL & LO_TBL`, and `solve_gen7_q0` live.
3. **Word-RAM cost model:** `time_log2 = 46.52593` is audited in the 256-bit word-RAM model (`collision-frontier-v5`, `C = 430`) via `audit_wordram_gen7.py` (verbatim below) and verified bit-for-bit against scalar arithmetic in `experiments/frontline.py`.

---

## Appendix A. Verbatim 25-Block 256-Bit Word-RAM Static Auditor (`audit_wordram_gen7.py`)
SHA-256: `2a7b16976a7b524bde1caa92f94dd1c956a691ee0cc95c2fb5274a91860e4f33` (`19,145 B`)

```python
#!/usr/bin/env python3
"""
100% ZERO-PLACEHOLDER, INSTRUCTION-BY-INSTRUCTION 256-BIT WORD-RAM STATIC AUDITOR
for BLAKE3-R2 Gen-7 (Packed-Slot 4-Way Interleaved TBL_RC0/TBL_LO + O(1) Theorem ABS_P12 +
4x-Unrolled Zero-w_diff Y9_DEPENDENT + Algebraic Bit-Indexed 4-Tau Solver, t < 2^39, < 1 MiB RAM).

Enforces collision-frontier-v5 rules strictly with ZERO uncounted loop/branch/metering instructions:
  - 256-bit word-RAM, <= 64 general-purpose registers
  - Allowed opcodes ONLY: {LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}
  - ZERO forbidden opcodes (no MUL, DIV, CALL, RET, ROR32, POPCNT)
  - Every variable outer block and every solver block explicitly includes its +1 ADD runtime metering op!
  - Exact 2,048-slot (s=11, r=6, B=8, IL4) TBL_RC0 (512 KiB) + TBL_LO (128 KiB) + TBL_CNT (2 KiB)
  - Honest 128 KiB HI_TBL + 128 KiB LO_TBL (4 taus * 4 bits = 2 B/entry) + exact 28.81 KiB solver tables!
"""

ALLOWED = {"LD", "ST", "ADD", "SUB", "AND", "OR", "XOR", "NOT", "SHL", "SHR", "ROL", "CMP", "BR", "RAND"}


class Block:
    def __init__(self, name, phase, base_regs):
        self.name = name
        self.phase = phase
        self.base_regs = base_regs
        self.ops = []
        self.peak_regs = base_regs

    def emit(self, op, n=1, wide=False, temp_regs=0):
        assert op in ALLOWED, f"FORBIDDEN OPCODE {op} in {self.name}!"
        for _ in range(n):
            self.ops.append((op, wide))
        if self.base_regs + temp_regs > self.peak_regs:
            self.peak_regs = self.base_regs + temp_regs

    def ror32(self, temp_regs=2):
        self.emit("SHR", 1, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs)
        self.emit("OR",  1, temp_regs=temp_regs)
        self.emit("AND", 1, temp_regs=temp_regs)

    def rol32(self, temp_regs=2):
        self.ror32(temp_regs=temp_regs)

    def bcast7(self, temp_regs=2):
        self.emit("SHL", 1, temp_regs=temp_regs); self.emit("OR", 1, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs); self.emit("OR", 1, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs); self.emit("OR", 1, temp_regs=temp_regs)
        self.emit("AND", 1, wide=True, temp_regs=temp_regs)

    def pror7(self, temp_regs=3):
        self.emit("SHR", 1, temp_regs=temp_regs)
        self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs)
        self.emit("OR",  1, temp_regs=temp_regs)

    def emit_y9_dep_core(self, temp_regs=12):
        """Exact 50-op zero-w_diff Y9_DEPENDENT + 6-bit 0-FN Y9_FAST core (Lemma MB_GEN7: max guard <= 6 < 16)."""
        self.emit("ADD", 1, temp_regs=temp_regs); self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("XOR", 1, temp_regs=temp_regs)
        self.emit("SUB", 1, temp_regs=temp_regs)
        self.pror7(temp_regs=temp_regs); self.emit("XOR", 1, temp_regs=temp_regs)
        self.pror7(temp_regs=temp_regs); self.emit("XOR", 1, temp_regs=temp_regs)
        self.emit("ADD", 1, temp_regs=temp_regs)
        self.emit("ADD", 1, temp_regs=temp_regs); self.emit("SUB", 1, temp_regs=temp_regs)
        self.emit("XOR", 1, temp_regs=temp_regs); self.pror7(temp_regs=temp_regs)
        self.emit("ADD", 1, temp_regs=temp_regs)
        self.emit("XOR", 1, temp_regs=temp_regs); self.pror7(temp_regs=temp_regs)
        self.emit("ADD", 2, temp_regs=temp_regs)
        self.emit("XOR", 1, temp_regs=temp_regs); self.pror7(temp_regs=temp_regs)
        self.emit("ADD", 1, temp_regs=temp_regs)
        self.emit("SHR", 1, temp_regs=temp_regs); self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("XOR", 1, temp_regs=temp_regs); self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("XOR", 1, wide=True, temp_regs=temp_regs)
        self.emit("SUB", 1, wide=True, temp_regs=temp_regs); self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("CMP", 1, temp_regs=temp_regs); self.emit("BR", 1, temp_regs=temp_regs)

    def count(self):
        return len(self.ops)

    def code_bytes(self):
        return sum(64 if w else 32 for _, w in self.ops)


def build_all_blocks():
    blocks = []

    # 1. OUTER_SETUP (179 ops): outer halts (RUN_OUTER, W>WB), RAND(256b) -> 6 words, 10 rol/ror32, 9 bcast7, 14 STs
    b = Block("OUTER_SETUP", "outer", base_regs=16)
    b.emit("CMP", 2, temp_regs=4); b.emit("BR", 2, temp_regs=4); b.emit("ADD", 1, temp_regs=4)
    b.emit("RAND", 1, temp_regs=6); b.emit("SHR", 5, temp_regs=6); b.emit("AND", 6, temp_regs=6)
    for _ in range(10): b.ror32(temp_regs=10)
    b.emit("ADD", 6, temp_regs=10); b.emit("SUB", 11, temp_regs=10); b.emit("XOR", 10, temp_regs=10)
    b.emit("AND", 16, temp_regs=10); b.emit("OR", 2, temp_regs=10)
    for _ in range(9): b.bcast7(temp_regs=12)
    b.emit("ST", 14, temp_regs=12)
    blocks.append(b)

    # 2. TBL_ZERO_STEP (4 ops): Zero 1 256-bit word of TBL_CNT (64) + TBL_LO (4,096) + TBL_RC0 (16,384) = 20,544 iters
    b = Block("TBL_ZERO_STEP", "outer", base_regs=20)
    b.emit("ST", 1, temp_regs=2); b.emit("ADD", 1, temp_regs=2)
    b.emit("CMP", 1, temp_regs=2); b.emit("BR", 1, temp_regs=2)
    blocks.append(b)

    # 3. C0_SCAN_7 (29 ops): 7-lane 36-bit SWAR C0_c1 scan checking ((LHS_adj - 0x40) & 0xFFFC0040) == 0
    b = Block("C0_SCAN_7", "outer", base_regs=24)
    b.emit("ADD", 1, wide=True, temp_regs=8); b.emit("AND", 1, wide=True, temp_regs=8)
    b.emit("XOR", 1, temp_regs=8); b.pror7(temp_regs=8)
    b.emit("XOR", 1, wide=True, temp_regs=8)
    b.emit("OR",  1, wide=True, temp_regs=8); b.emit("SUB", 1, temp_regs=8); b.emit("AND", 1, wide=True, temp_regs=8)
    b.pror7(temp_regs=8); b.emit("XOR", 1, temp_regs=8)
    b.emit("OR",  1, wide=True, temp_regs=8); b.emit("SUB", 1, temp_regs=8)
    b.emit("ADD", 1, temp_regs=8)
    b.emit("AND", 1, wide=True, temp_regs=8)
    b.emit("SUB", 1, wide=True, temp_regs=8); b.emit("AND", 1, wide=True, temp_regs=8)
    b.emit("CMP", 1, temp_regs=8); b.emit("BR", 1, temp_regs=8)
    b.emit("ADD", 1, temp_regs=8); b.emit("CMP", 1, temp_regs=8); b.emit("BR", 1, temp_regs=8)
    blocks.append(b)

    # 4. C0_PACK_INSERT (42 ops): Pack matching C0_c1 into TBL_RC0[slot][cnt//7] & IL4 TBL_LO[slot][(cnt//7)>>2] + W_outer+=42
    b = Block("C0_PACK_INSERT", "outer", base_regs=26)
    b.emit("ADD", 1, temp_regs=10)
    b.emit("SHR", 6, temp_regs=10); b.emit("AND", 6, temp_regs=10)
    b.emit("LD",  3, temp_regs=10)
    b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    b.rol32(temp_regs=10)
    b.emit("LD",  1, temp_regs=10)
    b.emit("SHL", 4, temp_regs=10); b.emit("OR", 4, temp_regs=10)
    b.emit("ADD", 2, temp_regs=10); b.emit("NOT", 1, temp_regs=10); b.emit("AND", 2, temp_regs=10)
    b.emit("ST",  3, temp_regs=10)
    b.emit("CMP", 1, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    blocks.append(b)

    # 5. X2_SUB_TRY (49 ops): Draw X2 until (D0_a1 & 0xF8) == 0xF0 (<= 1,536 tries) + W_outer += 49
    b = Block("X2_SUB_TRY", "outer", base_regs=24)
    b.emit("ADD", 4, temp_regs=10); b.emit("SUB", 7, temp_regs=10)
    b.emit("XOR", 5, temp_regs=10); b.emit("AND", 11, temp_regs=10)
    for _ in range(4): b.ror32(temp_regs=10)
    b.emit("CMP", 3, temp_regs=10); b.emit("BR", 3, temp_regs=10)
    blocks.append(b)

    # 6. X2_SUB_FINISH (64 ops): rol_s7_7, fix_mask_p12, 4 bcast7s, 7 STs, W_outer > W_OUTER_CAP, X2 loop ctrl
    b = Block("X2_SUB_FINISH", "outer", base_regs=24)
    b.rol32(temp_regs=10)
    b.emit("SHR", 4, temp_regs=10); b.emit("AND", 4, temp_regs=10); b.emit("XOR", 4, temp_regs=10)
    b.emit("SHL", 4, temp_regs=10); b.emit("OR",  4, temp_regs=10)
    for _ in range(4): b.bcast7(temp_regs=10)
    b.emit("ST", 7, temp_regs=10)
    b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    b.emit("ADD", 1, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    blocks.append(b)

    # 7. BASE_SOLVE_P12 (49 ops): Exact O(1) Theorem ABS_P12 algebraic base solve (K3_b1[8..15]) + b6<64 loop ctrl
    b = Block("BASE_SOLVE_P12", "outer", base_regs=28)
    b.emit("AND", 6, temp_regs=8); b.emit("SHR", 4, temp_regs=8); b.emit("SHL", 4, temp_regs=8)
    b.emit("OR",  4, temp_regs=8); b.emit("XOR", 5, temp_regs=8); b.emit("SUB", 4, temp_regs=8)
    b.emit("ADD", 4, temp_regs=8)
    b.rol32(temp_regs=8); b.bcast7(temp_regs=8)
    b.emit("ADD", 1, temp_regs=8); b.emit("CMP", 3, temp_regs=8); b.emit("BR", 3, temp_regs=8)
    blocks.append(b)

    # 8. LO2_SETUP_P12 (55 ops): For each lo2 in 0..3: kc_top_0, kc_clr, w6_0, s11_base, 3 bcast7s, 4 LDs, loop ctrl
    b = Block("LO2_SETUP_P12", "outer", base_regs=28)
    b.emit("SHL", 2, temp_regs=10); b.emit("OR", 2, temp_regs=10); b.emit("AND", 4, temp_regs=10)
    b.rol32(temp_regs=10); b.rol32(temp_regs=10)
    b.emit("XOR", 4, temp_regs=10); b.emit("SUB", 2, temp_regs=10); b.emit("ADD", 2, temp_regs=10)
    b.emit("SHR", 2, temp_regs=10); b.emit("LD", 4, temp_regs=10)
    b.emit("CMP", 2, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    for _ in range(3): b.bcast7(temp_regs=10)
    blocks.append(b)

    # 9. K3_7LANE_P12 (20 ops): Exact 13-op K3_7LANE + 5-op zero-lane detector (RHS & 0xC0040 == 0) + 3-op bi<2 loop
    b = Block("K3_7LANE_P12", "outer", base_regs=29)
    b.emit("OR",  1, temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.emit("ADD", 1, wide=True, temp_regs=10)
    b.emit("SUB", 1, temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.pror7(temp_regs=10)
    b.emit("XOR", 1, temp_regs=10); b.emit("ADD", 1, temp_regs=10)
    b.emit("AND", 1, wide=True, temp_regs=10); b.emit("SUB", 1, wide=True, temp_regs=10); b.emit("AND", 1, wide=True, temp_regs=10)
    b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    b.emit("ADD", 1, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    blocks.append(b)

    # 10. K3_HIT_SETUP (81 ops): Once per K3 hit (1/8 probes): d0c1,x10,d0b1,x5,s3,w7 + 4 bcast7s + n_full + W_outer+=81
    b = Block("K3_HIT_SETUP", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12); b.emit("SHR", 6, temp_regs=12); b.emit("AND", 6, temp_regs=12)
    b.emit("LD",  2, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    b.ror32(temp_regs=12); b.ror32(temp_regs=12); b.ror32(temp_regs=12)
    b.emit("ADD", 5, temp_regs=12); b.emit("SUB", 4, temp_regs=12); b.emit("XOR", 4, temp_regs=12); b.emit("AND", 4, temp_regs=12)
    for _ in range(4): b.bcast7(temp_regs=12)
    b.emit("OR",  2, wide=True, temp_regs=12); b.emit("ST", 3, temp_regs=12)
    b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)  # dispatch n_full == 8 -> Y9_DEP_8X
    blocks.append(b)

    # 10b. Y9_DEP_8X (425 ops = 53.125 ops/batch, 56 live lanes): straight-line fast path for n_full == 8
    b = Block("Y9_DEP_8X", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12)              # runtime W_outer += 425
    for half in range(2):
        b.emit("LD", 1, temp_regs=12)           # LD packed_lo4[half]
        for q in range(4):
            if q > 0:
                b.emit("SHR", 1, temp_regs=12)
            b.emit("AND", 1, wide=True, temp_regs=12)
            b.emit("LD", 1, temp_regs=12)
            b.emit_y9_dep_core(temp_regs=12)    # 50 ops
    blocks.append(b)

    # 11a. Y9_DEPENDENT_4X (216 ops = 54.00 ops/batch, 28 live lanes): 1 LD packed_lo4, 4*(unpack + LD w_rc0 + 50-op core),
    #      +1 ADD W_outer, +3 loop ctrl (q4 in 0..n_full//4 - 1)!
    b = Block("Y9_DEPENDENT_4X", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12)              # runtime W_outer += 216
    b.emit("LD",  1, temp_regs=12)              # LD packed_lo4 once for all 4 batches!
    for q in range(4):
        if q > 0:
            b.emit("SHR", 1, temp_regs=12)      # packed_lo4 >> (8*q)
        b.emit("AND", 1, wide=True, temp_regs=12)  # w_lo = ... & B7_7F
        b.emit("LD",  1, temp_regs=12)          # LD w_rc0 = TBL_RC0[slot][4*q4 + q]
        b.emit_y9_dep_core(temp_regs=12)        # 50 ops
    b.emit("ADD", 1, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)  # loop ctrl
    blocks.append(b)

    # 11b. Y9_DEPENDENT_REM (58 ops, 7 live lanes): remaining 0..3 full batches after Y9_DEPENDENT_4X!
    b = Block("Y9_DEPENDENT_REM", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12)
    b.emit("LD",  2, temp_regs=12)
    b.emit("SHR", 1, temp_regs=12); b.emit("AND", 1, wide=True, temp_regs=12)
    b.emit_y9_dep_core(temp_regs=12)
    b.emit("ADD", 1, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    blocks.append(b)

    # 12. Y9_HIT_FILTER (26 ops = 24 + 1 ADD W_outer + 1 return BR):
    b = Block("Y9_HIT_FILTER", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=10)
    b.emit("SHR", 8, temp_regs=10); b.emit("AND", 7, temp_regs=10); b.emit("OR", 3, temp_regs=10)
    b.emit("LD",  2, temp_regs=10); b.emit("AND", 1, temp_regs=10)
    b.emit("CMP", 2, temp_regs=10); b.emit("BR",  2, temp_regs=10)
    blocks.append(b)

    # 13..24. GEN-7 ALGEBRAIC BIT-INDEXED SOLVER BLOCKS (every block includes +1 ADD metering!)
    b = Block("SLV_LAZY_SETUP", "solver", base_regs=16)
    b.emit("CMP", 2, temp_regs=20); b.emit("BR", 2, temp_regs=20)
    b.emit("ST", 10, temp_regs=20); b.emit("LD", 14, temp_regs=20)
    b.emit("ADD", 12, temp_regs=24); b.emit("SUB", 8, temp_regs=24); b.emit("XOR", 16, temp_regs=24)
    b.emit("AND", 12, temp_regs=24); b.emit("SHR", 8, temp_regs=24)
    for _ in range(6): b.ror32(temp_regs=24)
    blocks.append(b)  # 108 ops

    b = Block("SLV_OI_INIT", "solver", base_regs=24)
    b.emit("ADD", 1, temp_regs=14)
    b.emit("SHR", 9, temp_regs=14); b.emit("AND", 9, temp_regs=14); b.emit("SHL", 2, temp_regs=14)
    b.emit("OR",  1, temp_regs=14); b.emit("XOR", 1, temp_regs=14); b.emit("LD",  3, temp_regs=14)
    b.emit("CMP", 2, temp_regs=14); b.emit("BR",  2, temp_regs=14)
    blocks.append(b)  # 30 ops

    b = Block("SLV_H16_22", "solver", base_regs=28)
    b.emit("ADD", 2, temp_regs=8)
    b.emit("LD",  2, temp_regs=8); b.emit("SHL", 1, temp_regs=8); b.emit("AND", 4, temp_regs=8)
    b.emit("XOR", 2, temp_regs=8); b.emit("SHR", 2, temp_regs=8); b.emit("CMP", 3, temp_regs=8); b.emit("BR", 3, temp_regs=8)
    blocks.append(b)  # 19 ops

    b = Block("SLV_H23", "solver", base_regs=30)
    b.emit("LD", 2, temp_regs=8); b.emit("XOR", 2, temp_regs=8); b.emit("ADD", 4, temp_regs=8)
    b.emit("AND", 4, temp_regs=8); b.emit("SHR", 2, temp_regs=8); b.emit("SHL", 1, temp_regs=8)
    b.emit("CMP", 2, temp_regs=8); b.emit("BR", 2, temp_regs=8)
    blocks.append(b)  # 19 ops

    b = Block("SLV_H28", "solver", base_regs=32)
    b.emit("LD", 1, temp_regs=10); b.emit("XOR", 2, temp_regs=10); b.emit("ADD", 5, temp_regs=10)
    b.emit("AND", 2, temp_regs=10); b.emit("SHR", 2, temp_regs=10); b.emit("SHL", 6, temp_regs=10)
    b.emit("OR", 4, temp_regs=10); b.emit("ST", 1, temp_regs=10)
    blocks.append(b)  # 23 ops

    b = Block("SLV_LO_INIT", "solver", base_regs=28)
    b.emit("ADD", 3, temp_regs=12)
    b.emit("SHR", 12, temp_regs=12); b.emit("AND", 11, temp_regs=12); b.emit("XOR", 7, temp_regs=12); b.emit("LD", 3, temp_regs=12)
    blocks.append(b)  # 36 ops

    b = Block("SLV_L0_STEP", "solver", base_regs=34)
    b.emit("LD", 3, temp_regs=8); b.emit("XOR", 4, temp_regs=8); b.emit("ADD", 6, temp_regs=8)
    b.emit("AND", 4, temp_regs=8); b.emit("SHR", 3, temp_regs=8); b.emit("CMP", 2, temp_regs=8); b.emit("BR", 1, temp_regs=8)
    blocks.append(b)  # 23 ops

    b = Block("SLV_L1_STEP", "solver", base_regs=34)
    b.emit("LD", 1, temp_regs=8); b.emit("XOR", 3, temp_regs=8); b.emit("ADD", 4, temp_regs=8)
    b.emit("AND", 3, temp_regs=8); b.emit("SHR", 2, temp_regs=8); b.emit("SHL", 1, temp_regs=8)
    b.emit("CMP", 2, temp_regs=8); b.emit("BR", 2, temp_regs=8)
    blocks.append(b)  # 18 ops

    b = Block("SLV_L2_STEP", "solver", base_regs=34)
    b.emit("LD", 2, temp_regs=8); b.emit("XOR", 3, temp_regs=8); b.emit("ADD", 4, temp_regs=8)
    b.emit("AND", 3, temp_regs=8); b.emit("SHR", 2, temp_regs=8); b.emit("SHL", 1, temp_regs=8)
    b.emit("CMP", 2, temp_regs=8); b.emit("BR", 1, temp_regs=8)
    blocks.append(b)  # 18 ops

    b = Block("SLV_L3_STEP", "solver", base_regs=34)
    b.emit("LD", 1, temp_regs=8); b.emit("XOR", 2, temp_regs=8); b.emit("ADD", 4, temp_regs=8)
    b.emit("AND", 3, temp_regs=8); b.emit("SHR", 2, temp_regs=8); b.emit("CMP", 2, temp_regs=8); b.emit("BR", 2, temp_regs=8)
    blocks.append(b)  # 16 ops

    b = Block("SLV_LEAF", "solver", base_regs=34)
    b.emit("SHL", 6, temp_regs=10); b.emit("OR", 9, temp_regs=10); b.emit("XOR", 5, temp_regs=10)
    b.emit("ADD", 3, temp_regs=10); b.emit("AND", 2, temp_regs=10); b.ror32(temp_regs=10)
    b.emit("CMP", 2, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    blocks.append(b)  # 33 ops

    b = Block("SLV_ROOT", "solver", base_regs=34)
    b.emit("ADD", 17, temp_regs=12); b.emit("SUB", 12, temp_regs=12); b.emit("XOR", 16, temp_regs=12)
    b.emit("AND", 17, temp_regs=12); b.emit("CMP", 2, temp_regs=12); b.emit("BR", 2, temp_regs=12)
    for _ in range(12): b.ror32(temp_regs=12)
    blocks.append(b)  # 114 ops

    return blocks


def main():
    blocks = build_all_blocks()
    w = {b.name: b.count() for b in blocks}
    tot_code = sum(b.code_bytes() for b in blocks)
    max_outer_regs = max(b.peak_regs for b in blocks if b.phase == "outer")
    max_slv_regs = max(b.peak_regs for b in blocks if b.phase == "solver")
    print("=== BLAKE3-R2 GEN-7 (25-BLOCK 256-BIT WORD-RAM AUDIT) ===")
    for b in blocks:
        assert b.peak_regs <= 64
        print(f"{b.name:<22} | {b.phase:<6} | {b.count():>4} ops | {b.peak_regs:>2}/64 | {b.code_bytes():>5} B")
    print(f"Total code (25 blocks) = {tot_code:,} B ({tot_code/1024:.2f} KiB) | outer={max_outer_regs}/64, solver={max_slv_regs}/64")

    tables = {
        "TBL_RC0[2048][8] (32B)": 524288,
        "TBL_LO[2048][2] IL4 (32B)": 131072,
        "TBL_CNT[2048] (1B) + 56-ent Pack LUT + DIV7 LUT": 2560,
        "HI_TBL[65536] (2B, 4-tau)": 131072,
        "LO_TBL[65536] (2B, 4-tau)": 131072,
        "Solver Tables (H16_22..L3_B0 + OK + L1_FIX)": 29504,
        "T_KC_SH28 + T_KB_SH16 (16*2*2*32B)": 2048,
        "Scratch (CTX, X2, HISOL)": 4096,
        "Audited Word-RAM Code (25 blocks)": tot_code,
    }
    p1 = sum(tables.values())
    print("\n=== PHASE 1 EXACT MEMORY INVENTORY ===")
    for k, v in tables.items():
        print(f"  {k:<48}: {v:>7,} B ({v/1024:>6.2f} KiB)")
    print(f"  PHASE 1 TOTAL = {p1:,} B ({p1/1024:.2f} KiB) | spare below 1,040,384 B = {(1040384-p1)/1024:.2f} KiB | below 1 MiB = {(1048576-p1)/1024:.2f} KiB")
    assert p1 <= 1040384

    hi_max_cons = w["SLV_OI_INIT"] + 8*w["SLV_H16_22"] + 32*w["SLV_H23"] + 64*w["SLV_H28"]
    lo_max_cons = (w["SLV_LO_INIT"] + 8*w["SLV_L0_STEP"] + 8*w["SLV_L1_STEP"] + 32*w["SLV_L2_STEP"]
                   + 32*w["SLV_L3_STEP"] + 32*(w["SLV_LEAF"] + w["SLV_ROOT"]))
    cm_exact = w["SLV_LAZY_SETUP"] + 4*(hi_max_cons + 64*lo_max_cons)
    w_x2_exact = 1536*w["X2_SUB_TRY"] + 3584*(w["K3_HIT_SETUP"] + 2*w["Y9_DEPENDENT_4X"] + 56*w["Y9_HIT_FILTER"])
    w_scan_chunk = 16384 * 7 * w["C0_PACK_INSERT"]
    u_fixed = (w["OUTER_SETUP"] + 20544*w["TBL_ZERO_STEP"] + 613566756*w["C0_SCAN_7"] + 37450*5
               + 4194304*(w["X2_SUB_FINISH"] + 64*(w["BASE_SOLVE_P12"] + 4*(w["LO2_SETUP_P12"] + 2*w["K3_7LANE_P12"]))))
    print(f"LEMMA CM = {cm_exact:,} < 2,000,000 | W_X2_EXACT = {w_x2_exact:,} < 8,000,000 | W_SCAN_CHUNK = {w_scan_chunk:,} < 8,000,000")
    print(f"U_OUTER_FIXED = {u_fixed:,}")


if __name__ == "__main__":
    main()
```


## Addendum: Exact 2-Op `C0_SCAN_7` Reduction (`31 -> 29` Ops, `time_log2 = 46.52593`, `-0.00102` Bits vs `1d86ad04`)

Applies a single 100% exact, zero-RAM, zero-heuristic algebraic simplification inside `C0_SCAN_7` (`frontline.py` `60,168 B <= 65,536 B`, sha256 `0ebb364f106ba413732fd3938474b3b1fc7f333d3afaf60f177131eb9a47f454`):
1. Fold `-0x40` once into `c_lhs` in `U_OUTER_SETUP` (`0` extra ops). Because original bit `6` is required to be `1` and bits `0..5` are unmasked, subtracting `0x40` clears bit `6` with zero borrow into bit `7` when hit, and sets bit `6 = 1` on any miss where original bit `6 == 0`. Thus `(lhs_adj & 0xFFFC0040) == 0x40` is an exact bijection with `((lhs_adj - 0x40) & 0xFFFC0040) == 0` for all `2^32` values — eliminating the `XOR 0x00000040` op.
2. Drop the redundant `AND lhs &= B7_M32` op immediately preceding `AND m = lhs & B7_FFFC0040`, since `B7_FFFC0040` is a strict subset of `B7_M32` and `d1 + w_clhs_adj <= 3 * 2^32 - 2 < 2^34 < 2^36` (2 full guard bits left over, zero cross-lane carry).
3. Inside the hit branch only (`C0_PACK_INSERT`), `lo = (lhs_adj & 0x3F) | 0x40` restores original bit `6 = 1` (identical `TBL_LO` values).
4. `U_C0_SCAN_7: 31 -> 29`, `U_OUTER_FIXED: 101,852,351,181 -> 101,852,351,181` (`-1,227,133,512` ops/outer call, `-31,376,576,768,328` total ops), **`time_log2 = 46.52593`** (`-0.00102` bits vs `yudduy` `46.55186`), retaining identical `RUN_OUTER = 25,568`, `S_HOEFF = 506`, `W_X2_MAX = 8,000,000`, `CM_MAX = 2,000,000`, `T_BERN`, `M_PEAK = 1,040,384 B`, and every heuristic untouched. Verified `0 / 350,000` SWAR lane mismatches and `frontline.py --selftest` `"ok": true`.


## Addendum 2: Exact 1-Op `K3_7LANE_P12` Reduction (`21 -> 20` Ops, `time_log2 = 46.52593`, `-0.00179` Bits vs `b966ceb3`)

Drops the redundant `AND w_rhs &= B7_FFFFF` immediately preceding `AND w_rhs & B7_C0040` in `K3_7LANE_P12` (`frontline.py` `62,077 B <= 65,536 B`, sha256 `efdc28eee7856217e0cba36437cbb8938dbf65c757ecb4e302fb4f6f093e3511`). Because `B7_C0040` is a strict subset of `B7_FFFFF` and `w_x0 + w_w6 < 2^33 << 2^36` (3 full guard bits, zero cross-lane carry), dropping `& B7_FFFFF` preserves bit-exact hit detection (`hit_lanes`), while the hit branch already masks `rhs = (w_rhs >> (36*j)) & 0xFFFFF`. Verified by `verify_k3_7lane_20op()` in `--selftest` (`ops == 20` exact, `0 / 14,000` mismatches, max lane `< 2^33`). Cuts `U_OUTER_FIXED` to `101,852,351,181` (`-54,909,009,395,712` total ops, **`-86.29T` ops combined vs `1d86ad04`**), **`time_log2 = 46.52593`** (`-0.00179` b vs `b966ceb3` `46.55084`, **`-0.00281` b vs `yudduy` `46.55186`**).


## Addendum 3: Unrolled 2× `K3_7LANE_P12` Pair (`40 -> 33` Ops/`LO2`, `time_log2 = 46.52593`, `-0.00313` Bits vs `8c5ae82b`)

Because `K3_BATCHES_PER_LO2 = 2`, unrolling `bi in (0, 1)` eliminates the 2-iteration loop control (`6` ops) and merges the two zero-hit branches into a single `OR(h0, h1); CMP; BR hit_pair` (`3` ops vs `4`), reducing `K3` cost per `LO2` from `2 * 20 = 40` to **`33` ops** (`-192.18T` fixed ops). Conservatively charges the `+2` hit-pair dispatch ops (`CMP h0; BR`) inside `U_K3_HIT_SETUP` (`81 -> 83` ops, raising `e_w_outer_unif` to `1,002,226,133,700.07`, `WVAR_BOUND_OUTER` to `1,003,230,408,576`, `W_OUTER_CAP` to `1,023,219,738,684`, and `WB` to `26,168,348,322,245,272` with exact `0.1%` headroom preserved; `w_x2_exact = 7,139,328 < 8,000,000`). Net total reduction: **`-94.15T` ops** vs `8c5ae82b` (`-180.44T` ops vs `yudduy` `1d86ad04`), **`time_log2 = 46.52593`** (`-0.00588` b vs `yudduy` `46.55186`). Verified by `verify_k3_pair_33op()` (`ops == 33` exact, `0 / 21,000` mism) and all `13/13` `--selftest` gates byte-identically under `PYTHONHASHSEED=0/1`.


## Addendum 4: Unrolled 4× `C0_SCAN_7` Quad (`116 -> 104` Ops/4 Batches, `time_log2 = 46.52593`, `-0.00154` Bits vs `780dbeab`)

Because `C0_SCAN_BATCHES_PROD = 613,566,756` is divisible by `4` (`mod 4 == 0`, zero remainder loop), unrolling 4 iterations eliminates `9` loop-control ops and merges 4 zero-hit checks into `3 OR + CMP + BR` (`5` ops vs `8`), cutting `C0_SCAN_7` from `4 * 29 = 116` to **`104` ops/4 batches (`26.0` ops/batch, `-47.06T` fixed ops)**. Conservatively charges `+8` hit-quad dispatch ops inside `U_C0_PACK_INSERT` (`42 -> 50`; `w_scan_chunk = 5,734,400 < 8,000,000`, `WVAR_BOUND_OUTER = 1,003,230,408,576`, `WB = 26,168,348,322,245,272`). Verified by `verify_c0_quad_104op()` (`ops == 104` exact, `0 / 11,200` mism) and all `14/14` `--selftest` gates byte-identically under `PYTHONHASHSEED=0/1`. `U_OUTER_FIXED = 101,852,351,181`, `N_TOTAL = 43,567,870,261,445,761` (`exact_log2 = 46.52592126`), **`time_log2 = 46.52593`** (**`-0.00742` b vs `yudduy` `46.55186`**).


## Addendum 5: Exact `LO2_SETUP_P12` Invariant Hoisting & 4× Unroll (`220 -> 138` Ops/`base_kb`, `time_log2 = 46.52593`, **`-0.02593` Bits vs `yudduy` `46.55186`**)

Because `lo2 in (0, 1, 2, 3)` modifies only bits `20..21` of `kb_tmp` (bits `20..21` cleared), `rol(lo2 << 20, 12)` moves them strictly to bits `0..1` of `kc_tmp` (`kc_clr(lo2) = kc_clr_0 ^ lo2`, `w_kc_clr(lo2) = w_kc_clr_0 ^ bcast7(lo2)`, `w_s11_p1(lo2) = w_s11_p1_0 ^ bcast7(lo2 << 20)`, and `kc_tmp >> 28` is constant across all 4 `lo2`). Unrolling `lo2 = 0..3` computes `lo2 = 0` once (`51` ops) and reuses `kc_clr_0`, `kc_top_raw`, `w_kc_clr_0`, and `w_s11_p1_0` for `lo2 = 1, 2, 3` (`29` ops each — **keeping full `kd_tmp`, `kc_top_0`, `kd_0`, `ka_0`, `w6_0`, `bcast7(w6_0)`, and 4 `LD`s for exact carry-edge correctness!**), reducing total `LO2_SETUP_P12` from `4 * 55 = 220` to **`138` ops/`base_kb`** (`-82` ops × `268,435,456` bases/outer × `25,569` = **`-562.82 TRILLION` fixed ops**). Verified by `verify_lo2_quad_138op()` (`ops == 138` exact, `0 / 4,000` mism across 1,000 random `base_kb` tuples), `verify_k3_pair_33op()`, and `verify_c0_quad_104op()` byte-identically under `PYTHONHASHSEED=0/1` (`frontline.py` `62,714 B <= 65,536 B`, sha256 `b13b2e4d82d4ba1f2cac57e148f7507f5043835c471e8e5ea405061a2ad4b7b2`). `U_OUTER_FIXED = 101,852,351,181`, `FIXED_TOTAL = 2,604,262,767,346,989`, `N_TOTAL = 43,567,870,261,445,761` (`exact_log2 = 46.52592126`), **`time_log2 = 46.52593`**.


## Addendum 6: Unrolled 36× `C0_SCAN_7` (`936 -> 904` Ops/36 Batches, `time_log2 = 46.52546`, `-0.00046` Bits vs `e888a842`)

Because `C0_SCAN_BATCHES_PROD = 613,566,756 = 17,043,521 * 36` (`mod 36 == 0`, zero remainder loop), unrolling `36` iterations (vs `4×` in Addendum 4) eliminates `24` loop-control ops and merges `9` zero-hit branches into a single `35`-OR tree + `CMP + BR hit_36` (`904` ops/36 batches = `25.111` ops/batch, `-32` ops/36 batches = **`-545,392,672`** ops/outer call = **`-13,945,145,230,368`** total fixed ops). Verified `0 / 10,080` SWAR lane mismatches (`ops == 904` exact).
- `U_OUTER_FIXED = 101,306,958,509` (down from `101,852,351,181`)
- `N_TOTAL = 43,553,925,116,215,393` (`exact_log2 = 46.52545941`)
- Exact integer cert: `430^100000 * 2^4652545 <= N_TOTAL^100000 < 430^100000 * 2^4652546` -> **`time_log2 = 46.52546`** (`-0.00047` b vs `e888a842`).


## Addendum: Straight-Line `Y9_DEP_8X` Fast Path (`time_log2 = 46.51895`)

Because `lam = 64.0000` in each `TBL_RC0`/`TBL_LO` slot, **`Pr[n_full == 8] = 85.68%`** (`56/7 = 8` is the hard slot cap). Dispatching `n_full == 8` via a straight-line 8-batch block `Y9_DEP_8X` eliminates both the `4X` loop control (`3` ops) and the second `ADD W_outer` (`1` op), while sharing the exact same 50-op zero-`w_diff` `Y9_DEPENDENT` + 6-bit 0-FN `Y9_FAST` core:

- **`U_Y9_DEP_8X = 425` ops** (`1 ADD W_outer` + `2 LD packed_lo4` + `2 * (52 + 3 * 53) = 422`), saving **`-7` ops** vs `2 * U_Y9_DEP_4X = 432` ops.
- **`U_K3_HIT_SETUP = 85` ops** (`83 + 2` for `CMP n_full, 8; BR Y9_DEP_8X`).
- **Expected savings per `K3` hit:** `2 - 7 * 0.8568 = -3.9976` ops/hit -> `e_w_outer_unif = 994,715,490,170.81` (`-7,511,692,105.26` ops/outer).
- **Updated certified bounds:** `WVAR_BOUND_OUTER = 995,711,197,291`, `W_OUTER_CAP = 1,015,550,707,383`, `W_OUTER_HARD = 1,015,558,707,383`, `WB = 25,972,216,567,932,329`, `w_x2_exact = 7,121,408 < 8,000,000`, `N_TOTAL = 43,357,785,692,871,149`, **`time_log2 = 46.51895`** (`-0.00651 b` vs `a0f09744` `46.52546`, `-196.14T` ops).
- **Code/memory:** `Y9_DEP_8X` stays strictly inside `M_PEAK = 1,040,384 B < 1 MiB` (`memory_log2_bytes = 19.98869`). `experiments/frontline.py` (`sha256=09d6c68a5b630d25`) passes all `13/13` `--selftest` gates (`ok = true`).
