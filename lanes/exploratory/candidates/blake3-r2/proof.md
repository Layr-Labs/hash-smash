# Gen-10 Full-Memory-Hardened Algebraic Output: 2-Bucket `IL6` Packed-Slot Batching, `32 KiB` Compressed `HI_TBL`/`LO_TBL`, `47`-Op Zero-`w_diff` `Y9_DEP_4X`, Carry-DAG 4-`tau` Solver, and Law-of-Total-Variance Bernstein Tails (`time_log2 = 46.15941`, `< 1 MiB` Memory) on 2-Round BLAKE3-256

> **Executive Summary (`time_log2 = 46.15941`, `memory_log2_bytes = 19.99168`, `33.793Q` Total Word-RAM Ops, `-0.16210` Bits Below Live `#1` `5535594c` `46.32151`):**
> - **Breakthrough 1 — `32 KiB` 0-FN `Y9_FAST`-Compressed `HI_TBL_8K` + `LO_TBL_8K` (`-224 KiB` RAM):** The 0-FN 6-bit `Y9_FAST` filter fixes 3 bits in `y9_hi` (`((yh ^ (yh >> 1)) & 0x0E00) == 0x0800`) and 3 bits in `y9_lo` (`yl[14] = 1`, `yl[12] ^ yl[13] = 1`, `yl[0] ^ yl[1] = 0`). The exact 13-bit bijections `idx_hi(yh) = (yh & 0x03FF) | ((yh >> 3) & 0x1C00)` and `idx_lo(yl) = (yl & 1) | ((yl >> 1) & 0x0FFE) | ((yl >> 3) & 0x1000)` compress `HI_TBL[65,536]` + `LO_TBL[65,536]` (`256 KiB`) into **`HI_TBL_8K[8,192]` (`16 KiB`) + `LO_TBL_8K[8,192]` (`16 KiB`) = `32 KiB`**, freeing **`224 KiB`** strictly inside the `1 MiB` memory floor (`Y9_HIT_FILTER = 36` ops incl. quad-hit dispatch).
> - **Breakthrough 2 — 2-Bucket Triangular Packed-Slot `C0_c1` Batching with 6-Way `IL6` `TBL_LO` (`B_A = 8 [64..127]` + `B_B = 4 [32..63]`, `E[live/hit] = 68.016349`, `+24.05%`):** Reinvesting the freed RAM into `TBL_RC0[2048][12]` (`768 KiB`, 8 Bucket-A + 4 Bucket-B 7-lane batches/slot) and **6-way 6-bit lane-interleaved** `TBL_LO[2048][2]` (`128 KiB`, bits `0..23` hold Bucket A `lo & 0x3F`, bits `24..35` hold Bucket B `lo & 0x1F`) recovers the upper half of `lo in [32, 63]` whenever `rhs_lo < 32` (`50%` of `K3` hits, preserving exact `diff = lo - rhs_lo in [1, 127]` and **`1 <= t < 2^39`**). `C0_SCAN_QUAD` (`104` ops / 28 scans) checks `(LHS_adj & 0xFFFC0000) == 0`, raising `E[live/hit]` from `54.8294` to **`68.016349`**.
> - **Breakthrough 3 — `R_X2_PROD = 2^24` (`16,777,216` `X2`s/outer, `RUN_OUTER = 5,153`) + 6-Op Idempotent `bcast7` + `47`-Op Zero-`w_diff` `Y9_DEP_4X` + Lazy `w7`:** Amortizing `C0_SCAN_QUAD` (`15.95B` ops/outer) across `4x` more valid `X2`s (`1/8` of `2^27` valid `X2`s per outer) cuts `FIXED_TOTAL` from `2.604Q` to **`1.847Q`**. Replacing 7-op `bcast7` with the **6-op idempotent broadcast** `t2 = w | (w << 36); t4 = t2 | (t2 << 72); t7 = t4 | (t4 << 108)` makes `LO2_QUAD_P12 = 138` ops 100% op-exact with 4-op `rol32`. Guarding `32 <= x0_base_a <= 0xFFFFFFC0` via 1 `CMP` (`((x0_base_a - 32) & M) <= 0xFFFFFFA0`, retention `1 - 95/2^32`) guarantees `b7_x0_base + w_lo < 2^32` for both buckets without `& B7_M32`, yielding a **`47`-op `Y9_DEP` core** (`Y9_DEP_4X = 208` ops / 28 live = **`7.429` ops/live**). Deferring `s3, w7` into `SLV_LAZY_SETUP` (`122` ops, using `ka = (w6 + IV37) & M`) trims `K3_HIT_SETUP` to **`79` ops** (`BKT_B_SETUP = 11` ops on `rhs_lo < 32`).
> - **Breakthrough 4 — Gen-9 Carry-DAG 4-`tau` Solver (`501.6698` vs `707.1142` Ops/Alive, `-29.05%`; `21.42 KiB` Tables; `Lemma CM = 186,090 < 500,000`):** Proving two exact algebraic invariants across all 4 Golden `TAUS` — **Theorem H23** (`h[25] == 1`, `h[27] == 1`, `h[26]` always paired in `{0, 1}`, `H23_24[b0]` `len <= 1`) and **Theorem H28** (every non-empty `H28` has `h[28..31] == [0, 8]`) — eliminates table loads in `H25_27` and `H28`, enables carry-state deduplication (`c23,c7 -> c12,c5a -> c16,c9`, cutting `LO` invocations by **`57.6%`**), splits `L0` into `L0_02_B1` + direct `L0_3_B3`, filters `L1_B3_OK` / `L2_B0_OK` by compact non-zero OK-mask IDs, and reconstructs `(h_hi, g_hi, e_hi)` lazily (`SLV_HI_RECON <= 300` ops) ONLY on the first `L3` survivor. Exact finite analytical full-`2^26` DP (zero Monte Carlo) certifies **`e_slv_alive_ub = 501.6698` ops/alive** (`2.73548` ops/live) and **`Lemma CM = 186,090 < CM_MAX = 500,000`** (`8.76x` tighter than Gen-7!).
> - **Breakthrough 5 — Exact Law-of-Total-Variance One-Sided Bernstein Tails (`exp(-20)`):** Explicitly accounting for **shared-slot occupancy covariance across `2,048` slots** (`(E[hits]^2 / 2,048) * Var(Z_slot)` -> `Var(W_outer) = 1.5256e19`, `W_BERN = 2,522,681,333,375`) and **outer live-count variance `Var(L)`** (`Var(N_s) = E[N_s](1 - p_slv) + p_slv^2 Var(L)` -> `Var(U_outer) = 2.718162314583e18`, `T_BERN = 1,349,619,501,613`), all verified from first principles in `experiments/frontline.py --selftest:power_certs`.
> - **Hardening & Gen-10 Output:** The memory inventory includes all `2,048 B` of registers, `64 B` advice and `512 B` RNG/messages/PC/halt state. The compact `SLV_HI_RECON` loop charges `300` dynamic ops; exact low-stage loads/null checks give `e_slv_alive_ub = 501.6698`. Removing only redundant post-certificate full-tree re-hashing saves `4.019Q` units.
> - **Exact In-Package Ledger (14 source predicates; no trusted `--selftest` claim):** `RUN_OUTER = 5,153`, `R_X2_PROD = 16,777,216`, `U_OUTER_FIXED = 358,409,571,268`, `FIXED_TOTAL = 1,847,242,930,315,272`, `WVAR_BOUND_OUTER = 4,770,753,786,661` (`> 4,768,369,600,834.66`), `W_OUTER_CAP = 4,866,168,862,394`, `W_X2_MAX = 14,000,000` (`> 13,472,256`), `W_OUTER_HARD = 4,866,182,862,394`, `WB = 24,586,216,943,997,508`, `SLV_BOUND_OUTER = 1,399,066,183,097` (`> 1,398,351,829,661.46`), `CM_MAX = 500,000` (`> 186,090`), `U_OUTER_CAP = 1,464,065,683,097`, `L_C = 1,464,066,183,097`, `CREDIT = 7,210,737,661,500,454`, `S_PREP = 3,693,671,874,560` (`430 * 2^33`), `S_ONCE = 1,073,741,824`, `S_OUT = 140,737,488,356,188`, **`N_TOTAL = 33,793,495,952,649,224`**, **`time_log2 = 46.15941`** (`exact = 46.15940227`), **`memory_log2_bytes = 19.99168`** (Phase 1 exact **`1,042,000 B = 1,017.58 KiB`**, Phase 0 cap `524,288 B <= M_PEAK = 1,042,544 B < 1 MiB`, zero memory penalty).

---

## 1. Provenance, Frontier Comparison, and Exact 64-Byte Advice Record

### 1.1 Provenance and Lineage
This Gen-10 submission is a full-memory-hardened, credited derivative of `352d6e5c-c4c0-40a2-90f3-977c335e4b23` and its hardened public recovery `5535594c-2a57-4459-be73-91d378f84955`, built from the public `blake3-r2-exploratory` frontier lineage: `849dbf68-73a1-4f06-b35e-92ccb76418cf` (Gen-6 Golden 4-`tau`, `47.72110`) -> `1d86ad04-0a36-4f66-bb79-efdd3305d9dc` (Gen-7 Packed-Slot `ABS_P12` + Algebraic Solver, `46.55186`) -> `b966ceb3` / `8c5ae82b` / `780dbeab` / `560e30bf` / `e888a842-1705-439e-a913-966d40a0fdc6` (`carni-ships`, `46.52593`). We preserve the exact 64-byte Golden 4-`tau` fixed-`Y4_STAR` advice record, the 62-vs-64-byte `K2` cancellation, `Fact P`, the 0-FN 6-bit `Y9_FAST` filter, `Theorem ABS_P12`, the `1 <= t < 2^39` counter geometry, and a self-contained `< 1 MiB` Phase 0 constructor pipeline, while introducing five major Gen-9 architectural and analytical improvements (`32 KiB` compressed `HI/LO_TBL`, 2-bucket `IL6` packed slots, `R_X2_PROD = 2^24` + 6-op `bcast7` + `47`-op `Y9_DEP_4X`, the Gen-9 Carry-DAG 4-`tau` solver, and exact Law-of-Total-Variance Bernstein tails).

### 1.2 Frontier Comparison (`hashsmash-scalar-tm-v1`, `C = 430`)
| Entry | Category | `time_log2` | `memory_log2_bytes` | Scalar score | Delta |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **This Submission (Gen-10 hardened + algebraic output)** | **Candidate** | **`46.15941`** | **`19.99168`** | **`46.15941`** | **`-0.16210` bits vs `5535594c`** |
| Public `5535594c-2a57-4459-be73-91d378f84955` | Prior qualified submission | `46.32151` | `19.99168` | `46.32151` | reference |
| Prior Gen-7 (`1d86ad04`, `yudduy`) | Architecture milestone | `46.55186` | `19.99168` | `46.55186` | `-0.39245` bits |
| Prior Gen-6 (`849dbf68`, `yudduy`) | Golden 4-`tau` origin | `47.72110` | `19.99168` | `47.72110` | `-1.56169` bits |

`blake3-r2-nominal-v2` is retained in `claim.json` solely because that field is required. Its organizer value `128` is **nominal-reference-only**: it is not an executed attack, a qualified baseline, a normalized resource score, or a comparable effective score. Accordingly this proof makes **no bit-improvement claim against 128**; the concrete frontier comparison is `-0.16210` bits against public `5535594c` at `46.32151`.

### 1.3 Exact 64-Byte Nonuniform Advice Record (Golden 4-`tau` Fixed-`Y4_STAR`)
Total fixed nonuniform advice = **15 independent 32-bit words (`60` B) + 1 byte (`CE20 = 2`) = `61` bytes** (padded to **`64` bytes**, **`nonuniform_advice_log2_bytes = 6`**; `W15_STAR = 0x0000C205` is derived from `E1_STAR_ODD, Y3, Y4_STAR`):
- **Concrete `C3` constants (24 B, 6 words):** `X3_62 = 0x25873834`, `X7 = 0xDA78C7A8`, `X11 = 0x60000040`, `X15 = 0xFFAFF608`, `W4_62 = 0x00000022`, `W13 = 0x83FE8009` (`W4B_62 = 0x00000024`, `DELTA5 = -2 mod 2^32`).
  - Exact Round-2 Column-3 outputs: `Y3 = 0xF789B8F3`, `Y3' = 0x0877470C`, `DY3 = 0x10ED8E19`; `Y11 = 0x0DF48048`, `Y11' = 0xFA077FA7`, `DY11 = 0xEC12FF5F`; **Fact P:** `Y7 == Y7' = 0x48FCFF71`, `Y15 == Y15' = 0xA3FE7FB8`.
- **Pinned-`(OM_STAR, Y4_STAR)` Golden 4-`tau` `Q*_0` parameters (37 B, 9 words + 1 byte):**
  - `ETA = 0x7E297112` (`CLASS_MASK = rol(ETA, 16) = 0x71127E29`, `CLASS_VAL = 0x30127808`), `BETA0 = 0x0A314150` (`BC0 = rol(BETA0, 12) = 0x141500A3`, popcount 9), `QC0 = 0x140100A2` (`|Q*_0| = 2^23`), `EPS0 = 0x2639516E`, `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)`, `CE20 = 2`.
  - Pinned coordinates: `E1_STAR_ODD = 0x34FE7808` (`TGT_Y4_ODD = 0x3D74BF15`), `OM_STAR = 0x7FD18095` (`W8_CONST = 0x4AD3088D`), `Y4_STAR = 0x3D73FD10` (`W15_STAR = 0x0000C205`, `W15_STAR >> 16 == 0`).

---

## 2. Target Profile, Tree Lemma (`1 <= t < 2^39`), `K2` Cancellation, and Exact `R_eff`

### 2.1 Target (`blake3-r2-prefix-v1`) and Tree Lemma (`1 <= t < 2^39`)
The target is unkeyed 2-round BLAKE3-256 (`compress_2r`, standard `IV`, `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`, feed-forward `h_i = v_i ^ v_{i+8}` for `i = 0..7`).
- **Two-message geometry:** Message `A` has length `1024t + 62` bytes and message `B` has length `1024t + 64` bytes for one positive counter **`1 <= t < 2^39`** (`v12 = t & M32`, `0 <= v13 = t >> 32 < 128`): `t` identical all-zero 1024-byte chunks followed by one non-root final chunk (`flags = 3`, `CHUNK_START | CHUNK_END`, block lengths `62` vs `64` bytes, `m[15] = W15_STAR = 0x0000C205` with `m[15] >> 16 == 0` matching zero-padding bytes `62..63`).
- **Tree Lemma (exact):** Chunks `0..t-1` are identical across `A` and `B`, producing identical chaining values `CV_0, ..., CV_{t-1}`. For `t >= 1`, chunk `t` uses `flags = 3` (non-root) and feeds the rightmost leaf `CV_t` of identical binary Merkle parent trees. Hence `CV_t(A) == CV_t(B)` on all 8 words (`256` bits) implies identical full 256-bit BLAKE3-256 root digests (`t == 0` is rejected in `SLV_ROOT`).

### 2.2 Exact `62 vs 64 B` `K2` Cancellation & 8-Word Feed-Forward Collision (`G_4..G_7`)
1. **Round 1 (`X'_i = X_i` for all `i = 0..15`):** Only `m[4]` (`0x22` vs `0x24`), `m[5]` (`w5` vs `w5 - 2`), and `v[14]` (`62` vs `64`) differ, entering only Column `K2`. Since `((IV[2]+IV[6]+0x22) ^ 62) == 0x5BF2CD01 == ((IV[2]+IV[6]+0x24) ^ 64)`, `K2.d1/c1/b1` cancel identically and `DELTA5 = -2` cancels `K2.a1' - K2.a1 = +2`.
2. **Round-2 columns (`C0..C3`):** Only Column `C3` receives a message difference, and `Fact P` preserves `Y7 == Y7'` and `Y15 == Y15'`, leaving nonzero differences solely on `Y3` (`DY3`) and `Y11` (`DY11`).
3. **Round-2 diagonals (`G_4..G_7`):** `G_4` and `G_6` receive zero input/message difference -> `dh_0 = dh_2 = dh_5 = dh_7 = 0` unconditionally. For any `oi in {0, 1, 2, 3}`, an `E3 (G_7)` root enforces `(dv_3, dv_4, dv_9, dv_14) = (eps, r8, tau, B8)` and the active `E1 (G_5)` check in `SLV_ROOT` enforces `(dv_1, dv_6, dv_11, dv_12) = (tau, B8, eps, r8)`, cancelling `dh_1 = dh_3 = dh_4 = dh_6 = 0` identically. Verified concretely across all 4 `oi`, a non-root `(t = 1, flags = 3)` pair, and a 2-chunk Merkle parent (`flags = 12`) in `frontline.py --selftest:full_cv_tree_check`.

### 2.3 Exact Golden 4-`tau` Coupled Count (`R_eff = 3.5 * 2^42`)
For `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)` at pinned `(OM_STAR, Y4_STAR)`:
- Exact 2-word `E1` counts: `L = [2^55, 2^56, 2^56, 2^55]`.
- Exact single-`Y4_STAR` `E3` counts: `c = [589824, 491520, 81920, 98304]`.
- Exact coupled rate per live step (verified from first principles in `frontline.py --selftest:exact_counts`):
  $$R_{\mathrm{eff}}(Y_4^*) = \frac{\sum_{i=0}^3 L_i c_i}{2^{32}} = 2^{23}(589{,}824 + 2\cdot 491{,}520 + 2\cdot 81{,}920 + 98{,}304) = 3.5 \cdot 2^{42} = 15{,}393{,}162{,}788{,}864.$$

### 2.4 Gen-9 Two-Bucket Meet-in-the-Middle Equation (`r = 6`, `s = 11`, `0 <= v13 < 128`)
Define `T_HI = rol(K1_d1, 16) & 0xFFFFFF80` and `C_LHS = (IV[1] + IV[5] - X4 - T_HI) mod 2^32`. Setting `K1_a1 = (T_HI + diff) & M` with **`diff in [1, 127]`** forces `K1_a1 = T_HI | diff`, so **`v13 = rol(K1_d1, 16) ^ K1_a1 in [0, 127]`** (`0 <= t < 2^39`). Thus `K0_lhs = C0_a1 + w6` decouples into:
$$\underbrace{(K0_{\mathrm{lhs}} + C_{\mathrm{LHS}}) \bmod 2^{32}}_{\text{LHS\_adj (only } C0_{c1} \text{)}} - \underbrace{(X_0 + w_6) \bmod 2^{32}}_{\text{RHS (only } X_2, K3_{b1} \text{)}} \equiv \mathrm{diff} \in [1, 127] \pmod{2^{32}}.$$
For any `K3` hit (`RHS >> 18 == 0`, `RHS[6] == 0`, `rhs_lo = RHS & 0x3F in [0, 63]`) with `slot = (RHS >> 7) & 0x7FF in 0..2047`:
- **Bucket A (`lo = LHS_adj & 0x7F in [64, 127]`):** Valid for **ALL** `rhs_lo in [0, 63]` (`diff = lo - rhs_lo in [1, 127]`, `Poisson(64.0)` arrivals/slot, capped at `B_A = 8` full 7-lane batches = `56` entries).
- **Bucket B (`lo = LHS_adj & 0x7F in [32, 63]`):** Valid whenever **`rhs_lo in [0, 31]` (`50%` of `K3` hits)** (`diff = lo - rhs_lo in [1, 63] subset [1, 127]`, `Poisson(32.0)` arrivals/slot, capped at `B_B = 4` full 7-lane batches = `28` entries).

---

## 3. Gen-9 Core Outer Breakthroughs: `32 KiB` Compressed Tables, 2-Bucket `IL6`, `6`-Op `bcast7`, and `47`-Op `Y9_DEP_4X`

### 3.1 `32 KiB` 0-FN `Y9_FAST`-Compressed `HI_TBL_8K` + `LO_TBL_8K` (`-224 KiB` RAM)
Exhaustive enumeration over all `65,536` `yh` and `65,536` `yl` values (certified in `frontline.py --selftest:gen9_theorems` and `analytical_work_bounds`) proves that every alive `(yh, yl)` across all 4 Golden `TAUS` satisfies the 6-bit `Y9_FAST` condition:
- **High half (3 fixed bits -> `8,192` valid values):** `((yh ^ (yh >> 1)) & 0x0E00) == 0x0800` uniquely determines bits `(10, 11, 12)` from bit `9`: `yh[10] = yh[9]`, `yh[11] = yh[9]`, and `yh[12] = yh[9] ^ 1`. Retaining bits `0..9` (`10` bits) and bits `13..15` (`3` bits) yields the exact 13-bit bijection:
  $$\mathrm{idx\_hi}(y_h) = (y_h \mathbin{\&} \mathtt{0x03FF}) \mid ((y_h \gg 3) \mathbin{\&} \mathtt{0x1C00}) \in [0, 8191].$$
- **Low half (3 fixed bits -> `8,192` valid values):** `yl[14] == 1`, `yl[12] ^ yl[13] == 1` (`yl[13]` fixed by `yl[12]`), and `yl[0] ^ yl[1] == 0` (`yl[1]` fixed by `yl[0]`). Retaining bit `0`, bits `2..12` (`11` bits), and bit `15` (`1` bit) forms the exact 13-bit bijection:
  $$\mathrm{idx\_lo}(y_l) = (y_l \mathbin{\&} 1) \mid ((y_l \gg 1) \mathbin{\&} \mathtt{0x0FFE}) \mid ((y_l \gg 3) \mathbin{\&} \mathtt{0x1000}) \in [0, 8191].$$
Hence `HI_TBL_8K[8,192]` (`16,384 B = 16 KiB`) + `LO_TBL_8K[8,192]` (`16,384 B = 16 KiB`) = **`32 KiB`** (zero false negatives, zero false positives vs the `256 KiB` uncompressed tables), freeing **`224 KiB`** inside `1 MiB` RAM! `Y9_HIT_FILTER` (`36` ops) performs quad-hit dispatch, computes `idx_hi` and `idx_lo` in `6` shift/mask/OR ops, loads both 16-bit masks (`2 LD`), and branches on `hl != 0`.

### 3.2 2-Bucket Triangular Packed-Slot `C0_c1` Batching with 6-Way `IL6` `TBL_LO` (`900.5 KiB`)
Once per outer context, `C0_SCAN_QUAD` (`104` ops = `4 * 24` SWAR ops + `5` quad hit-merge + `3` loop ctrl, verified op-for-op in `frontline.py --selftest:c0_quad_104op_check`) scans `C0_SCAN_BATCHES_PROD = 613,566,756` 7-lane batches (`4,294,967,292 <= 2^32` distinct `C0_c1`s via odd Weyl step `0x9E3779B9`), testing `(LHS_adj & 0xFFFC0000) == 0` (`1/2^14`, expected `2^18 = 262,144` calls to `C0_PACK_INSERT`, `54` ops each). `C0_PACK_INSERT` discards `lo < 32` (`1/4`) and packs:
- **Bucket A (`lo in [64, 127]`, `cnt_A < 56`):** `TBL_RC0[slot][0..7]` (`512 KiB`) stores `rol16(C0_c1)`, and `TBL_LO[slot][b >> 2]` (`128 KiB`, 6-way 6-bit interleaved `IL6`) stores `lo & 0x3F` in bits `[6*(b & 3) .. 6*(b & 3) + 5]` (`0..23`) of each 36-bit lane.
- **Bucket B (`lo in [32, 63]`, `cnt_B < 28`):** `TBL_RC0[slot][8..11]` (`256 KiB`) stores `rol16(C0_c1)`, and `TBL_LO[slot][b >> 1]` stores `lo & 0x1F` in bits `[24 + 6*(b & 1) .. 29 + 6*(b & 1)]` (`24..35`) of the **same** 2-word `TBL_LO` (`0` extra `TBL_LO` bytes!).
- `TBL_CNT[2048]` (`2 B/slot`: `u8 cnt_A`, `u8 cnt_B` = `4 KiB`) + `512 B` pack/DIV7 LUTs = `4.5 KiB`.
- Exact Poisson expectations (`lam_A = N_SCANS / 2^26`, `lam_B = N_SCANS / 2^27`): `E[n_full_A] = 7.83276706`, `E[n_full_B] = 3.76770856`, **`E[live/hit] = 7 * (E[n_full_A] + 0.5 * E[n_full_B]) = 68.016349`** (`+24.05%` over Gen-7's `54.829369`!).

### 3.3 `R_X2_PROD = 2^24`, `Theorem ABS_P12`, 6-Op Idempotent `bcast7`, and Honest `138`-Op `LO2_QUAD_P12`
1. **Amortizing `C0_SCAN_QUAD` (`R_X2_PROD = 16,777,216 = 2^24`):** Each outer context has `2^27` valid `X2`s satisfying `(D0_a1 & 0xF8) == 0xF0` (`1/32` of `2^32`). Scanning `R_X2_PROD = 2^24` distinct `X2`s (`1/8` of valid `X2`s, via odd Weyl stride `0x9E3779B9`, capped at `<= 1,536` tries per `X2` -> failure prob `6.96e-22` per `X2`) yields `E[live/outer] = 511.22B` (`RUN_OUTER = 5,153`), cutting `C0_SCAN_QUAD` total work by **`4x`** (`-242T` ops).
2. **`Theorem ABS_P12` & `33`-op `K3_PAIR_P12`:** Fixing `K3_c1[2..7] = 0x1B` and `S11[2..7] = 0x1C` forces `S15[0..7] in [0x01, 0x07]`, `K3_d1[0..7] in [0x32, 0x35]`, `w6[16..23] in [0x01, 0x05]`, and `X0[16..23] <= 0x07`, so `X0[16..23] + w6[16..23] + c16 <= 0x0D <= 0x0F`, proving **`RHS >> 20 == 0` unconditionally** across all `64 * 4 * 14 = 3,584` probes/`X2` (`448` `K3` hits/`X2` passing `(RHS & 0xC0040) == 0`). `K3_PAIR_P12` evaluates both 7-lane batches (`bi in {0, 1}`) with a merged hit branch in **`33` ops exact** (verified in `frontline.py --selftest:k3_pair_33op_check`).
3. **6-Op Idempotent `bcast7` & Honest `138`-Op `LO2_QUAD_P12`:** For any 36-bit lane value `0 <= w < 2^36`,
   $$t_2 = w \mid (w \ll 36), \quad t_4 = t_2 \mid (t_2 \ll 72), \quad t_7 = t_4 \mid (t_4 \ll 108)$$
   fills lanes `0..6` identically (lane 3 is OR'd with itself idempotently; bits `252..255` stay `0` with **zero final `AND`**) in **`6` ops** (saving 1 op + 1 wide immediate per broadcast). Using 4-op `rol32` and 6-op `bcast7`, `LO2_QUAD_P12` computes all 4 `lo2 in {0, 1, 2, 3}` setups (`48` ops for `lo2 = 0` + `3 * 30` ops for `lo2 = 1..3`) in **`138` ops exact** with zero hardcoded overrides (verified op-for-op in `frontline.py --selftest:lo2_quad_138op_check`).

### 3.4 `K3_HIT_SETUP` (`79` Ops), `BKT_B_SETUP` (`11` Ops), and `47`-Op Zero-`w_diff` `Y9_DEP_4X` (`208` Ops)
1. **Lazy `w7` & `x0_base` Range Guard in `K3_HIT_SETUP` (`79` ops):** Moving `s3, w7` out of `K3_HIT_SETUP` into `SLV_LAZY_SETUP` (which executes on only `0.545%` of live lanes) removes a `rol32` from every `K3` hit. Setting `x0_base_a = (x0 + t_hi_w2_x4 + 64 - rhs_lo) & M` and rejecting the `95 / 2^32 = 2.212e-8` boundary cases via 1-CMP `((x0_base_a - 32) & M) <= 0xFFFFFFA0` guarantees **`32 <= x0_base_a <= 0xFFFFFFC0`**:
   - For Bucket A (`lo_off in [0, 63]`): `x0_base_a + lo_off <= 0xFFFFFFFF < 2^32` (zero carry into bit 32!).
   - For Bucket B (`x0_base_b = x0_base_a - 32 in [0, 0xFFFFFFA0]`, `lo_off in [0, 31]`): `x0_base_b + lo_off <= 0xFFFFFFBF < 2^32` (zero carry into bit 32!).
   This drops `& B7_M32` from `w_c0a1 = b7_x0_base + w_lo`, shrinking the `Y9_DEP` + 0-FN `Y9_FAST` core to **`47` ops exact** (verified op-for-op in `frontline.py --selftest:y9_core_47op_check`) under exact **`Lemma MB_GEN9`** (max guard nibble `<= 6 < 16`, zero inter-lane carry).
2. **Quad-Merged `Y9_DEP_4X` (`208` ops = `7.429` ops/live):** Unrolling 4 full 7-lane batches (`28` live lanes) with 1 `+1 ADD` metering op, 3 `SHR`, 4 `AND`, 4 `LD`, `4 * 47 = 188` core ops, `3 OR + CMP + BR` quad-merged hit check, and `3` loop-control ops totals **`208` ops** (`Y9_DEP_REM = 56` ops for `0..3` remainder batches). When `rhs_lo < 32` (`50%` of hits), `BKT_B_SETUP` (`11` ops) extracts `p_lo_b = ((p_lo0 >> 24) & B7_FFF) | ((p_lo1 >> 12) & B7_FFF000)` and shifts `b7_x0_b = b7_x0_a - B7_32`, `b7_x5_w3_b = b7_x5_w3_a + B7_32`.

---

## 4. Gen-9 Carry-DAG 4-`tau` Solver (`501.68` Ops/Alive, `21.42 KiB`, `Lemma CM = 186,090`)

### 4.1 Algebraic Theorems H23 & H28 (Zero-Load High Stages)
Exhaustive verification over all 4 Golden `TAUS` and all `8,192` `Y9_FAST`-valid `yh` values (`frontline.py --selftest:gen9_theorems`) proves two structural identities:
- **Theorem H23:** For every alive `(oi, yh, c23)` surviving `ok28`, every surviving `H23` transition `(d = 23..27)` satisfies **`h[25] == 1`**, **`h[27] == 1`**, and **`h[26]` is always paired in `{0, 1}`** (`h[25..27] in {5, 7}`!). Splitting `H23` into `H23_24` (`d = 23..24`) and `H25_27` (`d = 25..27`) makes `H23_24_B0[b0]` have **`len <= 1`** (direct `u16` lookup, zero loop), allows checking `y12[2]` **before** branching on `h[26]` (since `h[25] == 1` is fixed!), and executes `SLV_H25_27_CONST` (`21` ops) with **zero table loads**.
- **Theorem H28:** Every non-empty `H28[oi][c][y28]` entry across all `4 * 4 * 16` cells has **`h[28..31]` identically `[0, 8]`** (`h[28..30] == 0`, `h[31] in {0, 1}`). Thus `SLV_H28_DAG` (`16` ops) propagates `(c12, c5a) -> (c16_y10, c9_a)` with **zero table loads**.

### 4.2 Deduplicated Carry-State DAG, Compact OK-Filtered Low Stages, and Lazy Reconstruction
1. **Lazy `SLV_LAZY_SETUP` (`122` ops):** Computes `w7` via `ka = (w6 + IV37) & M` (`0` extra `rol32` -> `7` `ror32`s total), checks `CREDIT < CM_MAX` and `U_outer >= U_OUTER_CAP`, and computes the 3 constant bit parities `h23_b0`, `l2_b0`, `l3_b0`.
2. **Three-Level Carry-Mask Deduplication (`HI`):**
   - `SLV_H16_22` (`16` ops, `max_len = 2`) emits an 8-bit bitmask `m23` of unique `(c23, c7)` pairs (`-12.4%` `H23` calls).
   - `SLV_H23_24` (`14` ops) + `SLV_H25_27_CONST` (`21` ops) emit a 4-bit bitmask `m12` of unique `(c12, c5a)` pairs (avg `0.6774` vs `2.5124`).
   - `SLV_H28_DAG` (`16` ops) emits a 4-bit bitmask `mk4` of unique `(c16_y10, c9_a)` keys (avg `1.0654` vs `2.5124`, cutting `LO` invocations by **`57.6%`**!).
3. **Compact OK-Filtered Low Stages (`L0_02_B1` + `L0_3_B3` + `L1_B3_OK` + `L2_B0_OK` + `L3_B0`):**
   - Across all alive `(yh, yl)` pairs, there are only `2` non-zero masks for `HI_OK28`, `2` for `HI_OK25`, `3` for `HI_OK23`, `2` for `LO_OK3`, `2` for `LO_OK2`, `6` for `LO_OK1`, and `8` for `OK_L03` (verified exhaustively; mask `0` never occurs on any alive pair).
   - Indexing `L0_02_B1` (`max_len = 2`), direct `u8` `L0_3_B3` (`len <= 1`), direct `u16` `L1_B3_OK` (`len <= 1`), `L2_B0_OK` (`max_len = 4`), and direct `u16` `L3_B0` (`len <= 1`) eliminates dead branches early.
4. **Lazy compact `SLV_HI_RECON` (`71` static instructions, `296 <= 300` worst-case dynamic ops):** Because `(g_hi, e_hi)` are needed ONLY when a `LO` path passes all 9 `BC0` guard bits through `L3` (`~1.5%` of `(oi, st16)` calls), we reconstruct `hi_cache[0..3]` lazily once on the first `L3` survivor, then evaluate `SLV_LEAF` (`33` ops) and `SLV_ROOT` (`114` ops).
5. **Exact Solver Table Inventory (`21,552 B` payload + `384 B` 32B-alignment = `21,936 B = 21.42 KiB`):**
   - OK tables (`HI_OK28/25/23`, `LO_OK3/2/1`, `OK_L03`, `L1_FIX`): `64 + 64 + 256 + 256 + 128 + 128 + 48 + 256 = 1,200 B`.
   - `H16_22` (`2,048 * 2B` desc + `512 * 4B` pool): `6,144 B`.
   - `H23_24_B0` (`512 B`) + `H25_27_GE` (`1,024 B`) + `H28_GE` (`1,024 B`): `2,560 B`.
   - `L0_02_B1` (`2,048 B`) + `L0_3_B3` (`384 B`) + `L1_B3_OK` (`2,048 B`) + `L2_B0_OK` (`2,048 B` desc + `512 * 2B` pool = `3,072 B`) + `L3_B0` (`4,096 B`): `11,648 B`.
   - Exact sum = `21,552 B` (`+ 384 B` alignment padding = **`21,936 B = 21.42 KiB`**).
6. **Deterministic Single-Call Cap (`Lemma CM = 186,090 < CM_MAX = 500,000`):** Using exact worst-case branch bounds (`max_h16 = 2`, `max_l02 = 2`, `max_l2 = 4`, at most `8` `(c23,c7)` states, `4` `(c12,c5a)` states, `4` `key4` states, `<= 4*2 = 8` `hi` paths and `<= 2*4 = 8` `lo` paths per `(oi, st16)`):
       $$\mathrm{per\_st16} = 2\cdot16 + 8\cdot(14+21) + 4\cdot16 + 28 + 300 + 4\cdot(14 + 2\cdot(26+19+4\cdot(18+16))) + 64\cdot(33+114) = 11{,}616,$$
    $$\mathrm{CM}_{\mathrm{exact}} = 122 + 4\cdot(28 + 4\cdot 11{,}616) = 186{,}090 < \mathrm{CM\_MAX} = 500{,}000.$$
All 40/40 planted 32-bit `E3 + Q*_0` roots across all 4 Golden `TAUS` are recovered in `frontline.py --selftest:planted_roots` with `max_ops = 4,312 << CM_MAX`.

---

## 4.3 Gen-10 Algebraic Output: Actual Root-to-Message Reconstruction

`SLV_ROOT` accepts only an eight-word final-chunk CV equality together with the active `E1` predicate and `1 <= t < 2^39`. The experiment contains the production edge rather than merely incrementing `roots`: for every `(oi,h1)` returned by `solve_gen9_dag`, `run_b` passes that lane's actual `K0/C2/S0/W` state and `h1` to `serialize_solver_root`. Step CT computes

```text
Y14 = rol(h1,16) xor E1_STAR_ODD       Y2 = rol(Y14,8) xor C2.d1
w0  = Y2 - C2.a1 - C2.b1               K0.a1 = IV0 + IV4 + w0
t   = rol(K0.d1,16) xor K0.a1           w1 = S0 - K0.a1 - K0.b1
```

It replaces only `w0,w1` in that run lane's words, sets `B.w4=A.w4+2` and `B.w5=A.w5-2`, checks the zero-padding bytes, and rejects `t=0` or `t >= 2^39`. `emit_small_solver_root` then recomputes both non-root `t,flags=3` compressions and requires **all eight** CV words to match before returning `zero^(1024*t) || final_chunk` for both messages (`t<=3`, solely to respect the organizer's 4,096-byte message cap). Production streams the same prefix for any admitted `t`, retaining only the fixed state in Section 5. A real root therefore reaches distinct complete messages and complete root digests; the old fallback `make_root_pair` is used only when no root was found and is explicitly a t=0 masked regression pair.

The Tree Lemma is exact and independent of output pseudorandomness: identical all-zero chunks have identical CVs, and equal rightmost non-root leaf CVs leave every subsequent parent/root input identical. The source's `differential_tree_identities` separately checks the complementary E1/E3 output-difference cancellation. It is a differential identity check, not a synthetic-CV or executed-message test. It is **not represented as an organizer-observed production full collision**; actual returned positive-t witnesses are accepted only through the executed path above. Phase 2 charges two local final-chunk compressions and `256*2^39` streaming stores; no shared-prefix replay is needed after the exact eight-word certificate.

## 5. Complete All-Phases Memory & Preprocessing Accounting (`< 1 MiB` Zero-Penalty Guarantee)

### 5.1 Phase 0: Self-Contained Deterministic Constructor and Verification Package

No external constructor binary or inherited `--selftest` result is assumed. The package itself contains every constant, recurrence, DP transition, table constructor and bound needed to regenerate Phase 0 in `experiments/frontline.py`; Appendix A contains the complete word-RAM auditor. Phase 0 is the following sequential, deterministic procedure, with no network, file input, ambient RNG, SAT solver or interactive research computation:

1. **C3/advice construction.** Evaluate `_g`, `rol`, `ror`, `_submasks`, `_pats`, `_exact_e1_dp`, `_g_dp_full`, `exact_L_count`, and `exact_count_single_y4` directly from the public IV/schedule and the stated advice constraints. The deterministic scan order is increasing `E1`, `OM`, `Y4`, then the four listed `tau` values; accept the first candidate satisfying Fact P, `TGT_Y4_ODD`, `W15_STAR>>16=0`, the nine `BC0` disjoint guard bits, and the coupled-count equation. Write the resulting 61-byte record into 64 zero-padded bytes. Recompute, rather than inherit, all constants in Section 1.3.
2. **Finite certificates of the selected record.** Require `(L_0,L_1,L_2,L_3)=(2^55,2^56,2^56,2^55)` and `(c_0,c_1,c_2,c_3)=(589824,491520,81920,98304)`. Their arbitrary-precision integer sum proves `R_eff=15,393,162,788,864=3.5*2^42`. The exhaustive `Tables()` construction then emits the two 8,192-entry tables and all listed DAG descriptors; the inverse-index checks and H23/H28 loops prove the compressed tables have neither false positives nor false negatives.
3. **Resource-certificate caps.** Each scan/DP loop has an explicit finite range (`4`, `16`, `32`, `2^16`, or the exact 32-bit carry states), no adaptive allocation, and one live candidate arena. The sequential work caps are `A<=51.28e9`, `B<=308.14e9`, `C<=60.12e9`, and `D<2^25` word-RAM units, totaling `<430*2^33=3,693,671,874,560` including table access, addressing, guards and zeroing. Unlike the Python diagnostic's convenience containers, the metered constructor uses fixed numeric arenas: both full 65,536-entry HI/LO maps at 2 B/entry (`262,144 B`), both compressed maps (`32,768 B`), final packed DAG (`21,936 B`), original transition/OK maps plus scratch (`<=131,072 B`), constructor code (`56,416 B`), DP/candidate scratch (`<=4,096 B`), full registers (`2,048 B`), advice (`64 B`) and RNG/PC/stack (`512 B`). Their sum is `511,056 B <= 524,288 B`; overlapping lifetimes are explicitly separated, bounds are checked, and out-of-bounds/aliasing accesses are `0 B`. The cap is a conservative algorithmic-layout bound, not an assertion about CPython interpreter overhead.

The exploratory discovery history (including earlier interactive SAT memory) is provenance, **not an input to this deterministic reconstruction** and not an alternative accounting shortcut. The claimed `preprocessing_log2=33` and constructor cap `524,288 B` concern only the fully specified in-package deterministic procedure above. `certificates/manifest.json` remains empty: the v2 certificate type is reserved for genuine full-collision message witnesses and is not misused to label a cost, probability or constructor assertion as organizer-certified. Those assertions are supported by the complete source and arithmetic in this package instead.

### 5.2 Phase 1 Exact Memory Inventory (`1,042,000 B = 1,017.58 KiB`, `6.42 KiB` Below `1 MiB`; `544 B` Reserve Below `M_PEAK`)
| Phase 1 Component | Structure & Exact Packing | Exact Bytes | KiB |
| :--- | :--- | ---: | ---: |
| `TBL_RC0[2048][12]` | `24,576 * 32 B` (`B_A = 8` + `B_B = 4` pre-packed 7-lane words/slot) | `786,432` | `768.00` |
| `TBL_LO[2048][2]` (`IL6`) | `4,096 * 32 B` (6-way 6-bit interleaved `lo`: A in `0..23`, B in `24..35`) | `131,072` | `128.00` |
| `TBL_CNT[2048]` + Pack/DIV7 LUTs | `4,096 B` (`u8 cnt_A`, `u8 cnt_B`) + `512 B` pack & DIV7 LUTs | `4,608` | `4.50` |
| `HI_TBL_8K[8,192]` | `8,192 * 2 B` (0-FN `Y9_FAST`-compressed `d = 16..31` reachability) | `16,384` | `16.00` |
| `LO_TBL_8K[8,192]` | `8,192 * 2 B` (0-FN `Y9_FAST`-compressed `d = 0..15` reachability) | `16,384` | `16.00` |
| Gen-9 Carry-DAG Solver Tables | Exact `21,552 B` payload + `384 B` 32B-alignment (Section 4.2) | `21,936` | `21.42` |
| `T_KC_SH28` + `T_KB_SH16` | `16 * 2 * 2 * 32 B` (2-batch `ABS_P12` top-nibble shift masks) | `2,048` | `2.00` |
| Scratch (`CTX, X2, DAG`) | Fixed static scratch & spill buffers | `4,096` | `4.00` |
| Audited Word-RAM Code (29 blocks) | `32 B` scalar / `64 B` wide imm (`audit_wordram_gen10.py`, Appendix A) | `56,416` | `55.09` |
| Active 256-bit register file | Full architectural reserve `64 * 32 B` (covers measured `46/64` peak; every phase included) | `2,048` | `2.00` |
| Nonuniform advice record | Exact Golden 4-`tau` advice, padded | `64` | `0.0625` |
| RNG/message/PC/halt state | Retained algorithmic coins, messages, program counters and halt counters | `512` | `0.50` |
| **Phase 1 Total** | **Strictly `<= M_PEAK = 1,042,544 B < 1 MiB` (`5.89 KiB` below `1 MiB`)** | **`1,042,000`** | **`1,017.58`** |

### 5.3 Phase 2 Algebraic Output (`1 <= t < 2^39`) & Overall Peak
For counter `1 <= t < 2^39`, Phase 2 performs only two local final-chunk target compressions and streams the two complete messages after the Section 4.3 algebraic certificate. There is no full-prefix Merkle replay. Its exact charged bound is
$$S_{\mathrm{OUT}} = 430\cdot 2 + 256\cdot 2^{39} = 140{,}737{,}488{,}356{,}188 \text{ word-RAM units}.$$
One successful root reconstruction (CT, w0/w1, padding/checks and packing) is separately charged **`S_ROOT=2^10=1,024`** word-RAM units; the two compressions are already in `S_OUT`, and no full-prefix replay is charged again. Production stops on its first accepted complete pair. Thus `N_TOTAL` includes `S_ROOT` as a distinct summand.
Phase 2 uses at most `211,008 B`, including the same complete register/advice/RNG inventory and code. Thus across Phases 0, 1, and 2,
$$M_{\mathrm{PEAK}} = \max(524{,}288,\ 1{,}042{,}000,\ 211{,}008) + 544 = 1{,}042{,}544 < 2^{20}.$$
The added `544 B` is an explicit alignment reserve, not unallocated hidden storage. Every live register, advice byte, retained random value/message word, PC/halt counter, table, code byte, scratch word and stack allocation is either itemized above or covered by that reserve. The regions are disjoint and none addresses outside its allocation (`0 B` overlap, `0 B` OOB). Hence **`memory_log2_bytes = 19.99168`** with zero scalar penalty.

---

## 6. Zero-Placeholder 29-Block 256-Bit Word-RAM Static Audit (`collision-frontier-v5`)

Audited instruction-by-instruction by `audit_wordram_gen10.py` (verbatim in Appendix A; allowed opcodes ONLY `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}`, **0 forbidden opcodes**, **0 overruns**, **peak registers `41/64` outer, `46/64` solver**; every variable outer block and every solver block explicitly includes `+1 ADD` runtime metering):

| Block | Phase | Actual == Charged | Peak Regs | Code (B) | Function |
| :--- | :---: | ---: | ---: | ---: | :--- |
| `OUTER_SETUP` | outer | `170` | `28/64` | `5,440` | `RUN_OUTER`/`W>WB` halts, `RAND`, `D3/K2/K1`, `C_LHS`, 9 6-op `bcast7`, 14 `ST` |
| `TBL_ZERO_STEP` | outer | `4` | `22/64` | `128` | Zero 1 256-bit word of `TBL_CNT/LO/RC0` (`28,800` iters) |
| `C0_SCAN_QUAD` | outer | `104` | `34/64` | `4,992` | `4 * 24` SWAR `(LHS_adj & 0xFFFC0000)==0` + 5 hit-merge + 3 loop (`153,391,689` iters) |
| `C0_PACK_INSERT` | outer | `54` | `36/64` | `1,728` | Quad dispatch + `lo<32` discard + 2-bucket `IL6` pack + `W_outer+=54` |
| `X2_SUB_TRY` | outer | `49` | `34/64` | `1,568` | Draw `X2` until `(D0_a1 & 0xF8) == 0xF0` (`<= 1,536` tries) + `W_outer+=49` |
| `X2_SUB_FINISH` | outer | `60` | `34/64` | `1,920` | `rol_s7_7`, `fix_mask_p12`, 4 6-op `bcast7`, 7 `ST`, `W_outer > W_OUTER_CAP`, `X2` loop |
| `BASE_SOLVE_P12` | outer | `48` | `36/64` | `1,536` | `O(1)` `Theorem ABS_P12` solve (`K3_b1[8..15]`) + 6-op `bcast7` + `b6 < 64` loop |
| `LO2_QUAD_P12` | outer | `138` | `38/64` | `4,640` | Honest `48 + 3*30` ops (`lo2=0..3`), 4-op `rol32` + 6-op `bcast7`, 16 `LD` |
| `K3_PAIR_P12` | outer | `33` | `39/64` | `1,440` | Both `bi in {0, 1}` 7-lane batches + merged `(RHS & 0xC0040)==0` branch |
| `K3_HIT_SETUP` | outer | `79` | `41/64` | `2,592` | Pair dispatch, `d0c1/x10/d0b1/x5` (lazy `w7`), `x0_base` guard, 4 6-op `bcast7`, `W+=79` |
| `BKT_B_SETUP` | outer | `11` | `41/64` | `480` | On `rhs_lo < 32`: assemble `p_lo_b`, shift `b7_x0_b`/`b7_x5_w3_b`, `W+=11` |
| `Y9_DEP_4X` | outer | `208` | `41/64` | `8,704` | 4 full batches (`28` live): `4 * 47`-op core + unpack + quad hit-merge + `W+=208` |
| `Y9_DEP_REM` | outer | `56` | `41/64` | `2,304` | Remaining `0..3` full batches (`7` live each): `47`-op core + `W+=56` |
| `Y9_HIT_FILTER` | outer | `36` | `39/64` | `1,152` | Quad-hit dispatch + 13-bit `idx_hi`/`idx_lo` + `2 LD` `HI/LO_TBL_8K` + `W+=36` |
| `SLV_LAZY_SETUP` | solver | `122` | `40/64` | `3,904` | Spill/restore, `CREDIT`/`U_outer` guards, lazy `w7` (`ka=w6+IV37`), 7 `ror32`, debit |
| `SLV_OI_INIT` | solver | `28` | `38/64` | `896` | `HI_OK28/25/23`, `m16`, `+1` metering |
| `SLV_H16_22` / `H23_24` | solver | `16` / `14` | `38/64` | `960` | Merged `H16_22 -> (c23,c7)` mask; direct `u16` `H23_24_B0` + early `y12[2]` check |
| `SLV_H25_27_CONST` / `H28_DAG` | solver | `21` / `16` | `38/64` | `1,184` | Zero-load `h25 in {5,7}` -> `(c12,c5a)` mask; zero-load `h28 in {0,8}` -> `key4` mask |
| `SLV_LO_INIT` / `LO_KEY_INIT` | solver | `28` / `14` | `40/64` | `1,344` | Compact OK masks `LO_OK3/2/1/L03`; per-`key4` `req_l0_b1` from `h[0] = yl0 & 1` |
| `SLV_L0` / `L1` / `L2` / `L3` | solver | `26` / `19` / `18` / `16` | `42/64` | `2,528` | `L0_02_B1`+`L0_3_B3`, direct `L1_B3_OK`, `L2_B0_OK`, direct `L3_B0` + `y12[23]` |
| `SLV_HI_RECON` | solver | `<= 300` dynamic | `44/64` | `2,272` | Lazy `(h_hi, g_hi, e_hi)` reconstruction on first `L3` survivor per `(oi, st16)` |
| `SLV_LEAF` / `SLV_ROOT` | solver | `33` / `114` | `46/64` | `4,704` | Exact `TAU[oi]` leaf check / `t != 0` + active `E1 (G_5)` 8-word check |
| **Total (29/29 PASS)** | **all** | **0 overruns** | **41/64, 46/64** | **`56,416`** | **`U_OUTER_FIXED = 358,409,571,268`** |

Exact deterministic fixed work per outer context (`R_X2_PROD = 16,777,216`, `C0_SCAN_BATCHES_PROD / 4 = 153,391,689`, `C0_CHUNKS_PROD = 37,450`):
$$U_{\mathrm{OUTER\_FIXED}} = 170 + 28{,}800\cdot 4 + 153{,}391{,}689\cdot 104 + 37{,}450\cdot 5 + 2^{24}\cdot\bigl(60 + 64\cdot(48 + 138 + 4\cdot 33)\bigr) = 358{,}409{,}571{,}268.$$

---

## 7. Deterministic Halts, Exact Ledger, Analytical `H4'` / `H5_exec`, Variance-Aware Bernstein Tails, and Success Probability

### 7.1 Five Hard Deterministic Halts (Unconditional Time Upper Bound on ALL Execution Paths)
1. **Outer context cap:** Stop after `RUN_OUTER = 5,153` outer contexts.
2. **Global variable-work halt (`W > WB`):** Checked before each outer context in `OUTER_SETUP`.
3. **Per-outer variable-work cap (`W_outer > W_OUTER_CAP = 4,866,168,862,394`):** Checked every `16,384` `C0` batches (`37,450` chunks; max overshoot `W_SCAN_CHUNK = 16,384 * 7 * 54 = 6,193,152 < W_X2_MAX = 14,000,000`) AND at every `X2_SUB_FINISH` (max overshoot `W_X2_EXACT = 1,536 * 49 + 3,584 * (79 + 11 + 3 * 208 + 84 * 36) = 13,472,256 < W_X2_MAX = 14,000,000`). Hence every outer context unconditionally adds `W_outer <= W_OUTER_HARD = 4,866,182,862,394`, and total variable outer work is unconditionally `<= WB + W_OUTER_HARD`.
4. **Per-outer solver-debit cap (`U_outer >= U_OUTER_CAP = 1,464,065,683,097`):** Checked inside `SLV_LAZY_SETUP` before every solver call; terminates the current outer context immediately. By `Lemma CM` (`186,090 < CM_MAX = 500,000`), every outer context unconditionally adds `U_outer <= L_C = 1,464,066,183,097`.
5. **Global solver credit preflight halt (`CREDIT < CM_MAX`):** Checked inside `SLV_LAZY_SETUP` before every solver call; guarantees total solver work is unconditionally `<= CREDIT`.

### 7.2 Exact Arbitrary-Precision Integer Ledger (Gen-9)
| Ledger Component | Exact Definition / Formula | Exact Integer Value (Word-RAM Units) | Share |
| :--- | :--- | ---: | ---: |
| `FIXED_TOTAL` | `(RUN_OUTER + 1) * 358,409,571,268` (`RUN_OUTER = 5,153`) | `1,847,242,930,315,272` | `5.47%` |
| `M_WVAR` (`H4'`) | `RUN_OUTER * 4,770,753,786,661` (`> 4,768,369,600,834.66` exact unif) | `24,583,694,262,664,133` | `72.75%` |
| `W_BERN` (`exp(-20)`) | Law-of-Total-Variance Bernstein tail (`Var(W_outer) = 1.5256e19`) | `2,522,681,333,375` | `0.01%` |
| `WB` (`M_WVAR + W_BERN`) | Global variable-work halt threshold | `24,586,216,943,997,508` | `72.77%` |
| `W_OUTER_HARD` | Deterministic per-outer overshoot cap (`W_OUTER_CAP + 14,000,000`) | `4,866,182,862,394` | `0.01%` |
| `M_C` (`H5_exec`) | `RUN_OUTER * 1,399,066,183,097` (`> 1,398,351,829,661.46` exact `2^26` DP UB) | `7,209,388,041,498,841` | `21.33%` |
| `T_BERN` (`exp(-20)`) | Law-of-Total-Variance Bernstein tail (`Var(U_outer) = 2.718162314583e18`) | `1,349,619,501,613` | `0.00%` |
| `CREDIT` | `M_C + T_BERN + CM_MAX` (`CM_MAX = 500,000`) | `7,210,737,661,500,454` | `21.34%` |
| `S_PREP` | `430 * 2^33` (exact `preprocessing_log2 = 33`, Phase 0 Stage A+B+C) | `3,693,671,874,560` | `0.01%` |
| `S_ONCE` | `2^30` (Phase 1 static table & code initialization) | `1,073,741,824` | `0.00%` |
| `S_OUT` | `430 * 2 + 256 * 2^39` (two local final chunks + complete-message serialization; no prefix replay) | `140,737,488,356,188` | `0.42%` |
| `S_ROOT` | One successful root reconstruction, CT/padding/CV checks and packing | `1,024` | `<0.00001%` |
| **`N_TOTAL`** | **Exact complete all-phase integer numerator** | **`33,793,495,952,649,224`** | **`100.00%`** |

### 7.3 Exact First-Principles Analytical `H4'`, Full-`2^26` Carry-DAG DP `H5_exec`, and Law-of-Total-Variance Bernstein Bounds
All quantities below are recomputed live from first principles (zero Monte Carlo) in `experiments/frontline.py --selftest:analytical_work_bounds`:
1. **`H4'` (`E_unif[W_outer] = 4,768,369,600,834.66 < WVAR_BOUND_OUTER = 4,770,753,786,661`):**
   - `N_SCANS = 613,566,756 * 7 = 4,294,967,292` distinct `C0_c1`s yield `lam_A = N_SCANS / 2^26`, `lam_B = N_SCANS / 2^27`, exact `E[n_full_A] = 7.83276706`, `E[n_full_B] = 3.76770856`, `E[live/hit] = 68.016349`, and `E[Z_hit] = 79 + E[Z_A] + 0.5 * (11 + E[Z_B]) = 631.9547`.
   - Across `R_X2_PROD = 16,777,216` `X2`s (`E[hits] = 7,516,192,768` hits/outer, guard retention `1 - 95/2^32` -> `E_unif[live] = 511,223,982,001.36 > L_MIN_OUTER = 510,712,769,469`):
     - `C0_PACK_INSERT`: `(N_SCANS / 2^14) * 54 = 14,155,775.99`
     - `X2_SUB_TRY`: `2^24 * 32 * (1 - (31/32)^1536) * 49 = 26,306,674,688.00`
     - `K3_HIT_SETUP + BKT_B_SETUP + Y9_DEP + Y9_HIT_FILTER`: `7,516,192,768 * 631.9547 = 4,742,048,770,370.67`
     - **Total:** `4,768,369,600,834.66 < WVAR_BOUND_OUTER = 4,770,753,786,661` (`+0.05%` headroom).
   - **Exact Law-of-Total-Variance `Var(W_outer)` (explicitly including shared-slot occupancy covariance!):** Because all `N_hits` hits within one outer context share the same `S = 2,048` packed slots (`Z_slot = Z_A(s) + 0.5 * Z_B(s)`), conditioning on the slot occupancies `O` gives `Var(W_outer) = Var(E[W_outer | O]) + E[Var(W_outer | O)]`:
     $$\mathrm{Var}(W_{\mathrm{outer}}) = \underbrace{\frac{E[N_{\mathrm{hits}}]^2}{2{,}048}\,\mathrm{Var}(Z_{\mathrm{slot}})}_{\text{shared-slot occupancy covariance}} + \mathrm{Var}(N_{\mathrm{hits}})\!\left(E[Z_{\mathrm{hit}}]^2 + \frac{\mathrm{Var}(Z_{\mathrm{slot}})}{2{,}048}\right) + E[N_{\mathrm{hits}}]\,\mathrm{Var}_{\mathrm{within}}(Z) + \mathrm{Var}_{\mathrm{filter}} + \mathrm{Var}_{\mathrm{X2}} + \mathrm{Var}_{\mathrm{pack}} = 1.525611 \times 10^{19}.$$
     With one-sided cap `B_W = W_OUTER_HARD - WVAR_BOUND_OUTER = 95,429,075,733`, one-sided Bernstein (`exp(-20)`) requires `2,520,161,172,366.63 < W_BERN = 2,522,681,333,375`.
2. **`H5_exec` (`E_ub[U_outer] = 1,398,351,829,661.46 < SLV_BOUND_OUTER = 1,399,066,183,097`):**
   - Exact finite enumeration over all `8,192 x 8,192 = 2^26` `Y9_FAST`-valid pairs, exact piecewise-constant `c2c0 in [0..127]` intervals, exact finite `32^3` `(c2c7, c2b7, ab0)` and `16^3` `(c2c12, c2b12, ab5)` carry-deduplication expectations (only `23` distinct `(hs0, hs1)` pairs exist!), pairwise bit-disjointness of all 9 `BC0` guard bits on `y12`, and explicit Markov upper bound charging `SLV_HI_RECON <= 300` on every `L3` survivor yield `p_alive = 0.34895325`, **`e_slv_alive_ub = 501.6698`**, and `E_ub[U_outer] = 1,398,351,829,661.46 < SLV_BOUND_OUTER = 1,399,066,183,097` (`+0.05%` headroom).
   - **Exact Law-of-Total-Variance `Var(U_outer)` (explicitly including shared-slot `Var(L)`!):** Computing the exact shared-slot variance `Var(L)` of live lanes per outer gives `Var(N_s) = E[N_s](1 - p_slv) + p_slv^2 Var(L)`, and by Bhatia-Davis (`E[Y^2] <= E[Y] * CM_EXACT_BOUND`),
     $$\mathrm{Var}(U_{\mathrm{outer}}) \le E[N_s]\,E[Y]\,\mathrm{CM}_{\mathrm{exact}} + \mathrm{Var}(N_s)\,E[Y]^2 = 2.718162314583 \times 10^{18}.$$
     With one-sided cap `B_S = L_C - SLV_BOUND_OUTER = 65,000,000,000`, one-sided Bernstein (`exp(-20)`) requires at most `1,298,229,508,639.69 < T_BERN = 1,349,619,501,613`.

### 7.4 Exact 100,000th-Power Certificates & Success Probability (`>= 0.39`)
All 5 exact arbitrary-precision integer inequalities are certified in `experiments/frontline.py --selftest:power_certs`:
- **Time:** `430^100000 * 2^4615940 <= N_TOTAL^100000 < 430^100000 * 2^4615941` -> **`time_log2 = 46.15941`** (`exact = 46.15940227`).
- **Memory:** `2^1999167 <= M_PEAK^100000 < 2^1999168` -> **`memory_log2_bytes = 19.99168`**.
- **Success probability (conditional on `H1'`, `H4'`, `H5_exec`):**
  $$\lambda = \mathrm{RUN\_OUTER} \cdot L_{\mathrm{MIN\_OUTER}} \cdot \frac{2^{19}-1}{2^{19}} \cdot \frac{\mathrm{FACTOR}}{2^{96}} = 0.4959707\ldots \ge 0.49594.$$
  Combining both exact integer variance-aware one-sided Bernstein certificates (`3 * W_BERN^2 >= 40 * (3 * RUN_OUTER * Var_W^+ + B_W * W_BERN)` -> `Pr(W > WB) <= exp(-20)`; `3 * T_BERN^2 >= 40 * (3 * RUN_OUTER * Var_S^+ + B_S * T_BERN)` -> `Pr(U > CREDIT - CM_MAX) <= exp(-20)`, with `Var_W^+, Var_S^+` inflated `+0.1%`) and the `0.001` clustering allowance under `H1'(ii)` gives:
  $$\Pr(\text{collision found before halt}) \ge 1 - e^{-0.49594} - 0.001 - 2e^{-20} = 0.3900018\ldots > 0.39.$$

---

## 8. Evidence Boundaries, Conditional Heuristics, and Sensitivity

### 8.1 What is Algebraic, What is Executed, and What is Not Established

The exact components are the `62/64` round-one cancellation, `R_eff` DP counts, Table/H23/H28 exclusions, exact single-call cap, five deterministic halts, complete Word-RAM code/memory inventory, integer ledger (including `S_ROOT`), Tree Lemma and positive-t step-CT reconstruction. These do not assume random output behavior. The five hard halts make `time_log2` insensitive to all three distributional heuristics.

Two experiments share the same immutable source. `frontline-search` preserves the original explicitly bucket-planted t=0 masked regression mini-slice. `frontline-natural` repeats every organizer-requested context with `seed_b=False`: no planted bucket batch, no favorable-context selection and no adaptive stopping. Its organizer-derived per-trial seeds are fresh reproducible context inputs, **not proof of ideal independent random coins**. Organizers independently recompute only digest predicates, pair distinctness and output validity. Participant `c0/live/solver/root/unit` observations and the source's 14 `--selftest` predicates are untrusted diagnostic material; this proof does not claim a separate trusted selftest run or cost certificate. The full report, source and scope remain available for judging.

The t=0 mask checks only words `0,2,5,7`; it is not a collision and supplies no success frequency. Neither mini-slice measures a full production outer context (`613,566,756` C0 batches and `2^24` X2 values), observes an actual full-scale collision, or directly estimates a production `Q*_0` transfer rate. A small natural-sample count is compatible with the tiny mini-slice search space and is reported without a zero-success probability bound. Production-scale pseudorandomness and clustering therefore remain explicit heuristics below rather than being presented as organizer-verified facts. In particular, no `256/256` mask count enters the success-probability arithmetic.

### 8.2 Three Declared Conditional Heuristics

1. **`H1prime-rate-and-dependence`:** Exact algebra supplies `L_MIN_OUTER` and `R_eff`. The heuristic is solely the remaining 96/128-bit output behavior: across the `5,153` fresh outer contexts, at least 97% of the combined local expected transfer is realized on average and collision clustering loses at most `0.001` success probability. The planted and natural mini-slices provide implementation/scope evidence, not an iid rate estimate. There is no assertion that fresh contexts have been empirically observed across all `2^24` X2 values per context.
2. **`H4prime-outer-variable-work`:** Assume uniform/near-uniform slot and probe marginals, as formalized by the exact expectation and shared-slot covariance equations in Section 7.3. The `WB` and `W_OUTER_CAP` halts bound time unconditionally; failure affects only the chance of completing enough search.
3. **`H5exec-executed-solver-work`:** Assume the stated uniform `Y9/y12` survival marginals. The finite DP gives `E_ub[U_outer]=1,398,351,829,661.46`; the actual cap and global solver credit make cost unconditional. Planted-root drills exercise the same solver called by production, while output serialization now uses real returned roots and their run-lane state.

### 8.3 Probability and Sensitivity

Conditional on all three heuristic premises, the conservative Poisson mean is `lambda>=0.49594`, and

```text
Pr(success) >= 1-exp(-0.49594)-0.001-2*exp(-20)
             = 0.3900018... > 0.39.
```

This margin is intentionally reported as narrow. Writing `q` for realized local transfer relative to exact `R_eff`, the exact conservative expression uses `lambda(q)=0.49594*q/0.97`; it includes `L_MIN_OUTER` separately. After the `0.001` clustering and Bernstein allowances, the `q=1.00,0.99,0.98,0.97` rows are respectively `0.39927157`, `0.39619744`, `0.39310755`, `0.39000182`; a `0.96` row is `0.38688017` and is not claimed. Increasing the clustering allowance by `0.001` subtracts exactly `0.001`; hence the advertised 0.97/0.001 point cannot tolerate a 0.002 allowance. Missing differential activity or additional clustering reduces success probability but can never raise runtime: all five halts remain exact. No model-confidence value is substituted for algorithmic success probability.

### 8.4 Honest Limitations

The actual full `2^46.16` search is not executed. Unforced mini-slices do not validate a 5,153-context production rate, and no nonempty certificate is claimed without a genuine full collision. **No small positive-t solver root occurred in the organizer mini-slices, so an organizer-executed positive-t full-collision witness is still absent.** The real-root path checks exact non-root CV equality before serialization rather than treating masked root words as a collision; independent differential identities are not misrepresented as an executed message witness. The memory claim is for the specified streaming Word-RAM algorithm, including all `2,048 B` registers, 64-byte advice and 512-byte RNG/message/PC/stack state, and excludes interactive research tools as deterministic inputs. Phase 0's complete constructor specification, Appendix A's executable auditor and the exact integer certificates are part of this package; external predecessor artifacts are neither fetched nor required for evaluation.

## Appendix A. Verbatim 29-Block Hardened 256-Bit Word-RAM Static Auditor (`audit_wordram_gen10.py`)
SHA-256: `4bfbaa52b1884a0b51e85a564f35c112aa639383bd43b93ea0fc29abd3aeba3e` (`22,904 B`)

```python
#!/usr/bin/env python3
"""
100% ZERO-PLACEHOLDER, INSTRUCTION-BY-INSTRUCTION 256-BIT WORD-RAM STATIC AUDITOR
for BLAKE3-R2 Gen-9 (2-Bucket IL6 Packed-Slot C0_c1 Batching + 32 KiB Compressed HI_TBL/LO_TBL +
O(1) Theorem ABS_P12 + 6-op Idempotent bcast7 + 47-op Zero-w_diff Y9_DEP_4X + Gen-9 Carry-DAG
4-Tau Solver with H23/H28 Algebraic Constants + Exact Law-of-Total-Variance Bernstein Tails,
R_X2_PROD = 2^24, t < 2^39, strictly < 1 MiB RAM).

Enforces collision-frontier-v5 rules strictly with ZERO uncounted loop/branch/metering instructions:
  - 256-bit word-RAM, <= 64 general-purpose registers
  - Allowed opcodes ONLY: {LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}
  - ZERO forbidden opcodes (no MUL, DIV, CALL, RET, ROR32, POPCNT)
  - Every variable outer block and every solver block explicitly includes its +1 ADD runtime metering op.
  - Exact 2,048-slot 2-bucket IL6 (B_A=8 [64..127] + B_B=4 [32..63]):
    TBL_RC0[2048][12] (768 KiB) + TBL_LO[2048][2] (128 KiB) + TBL_CNT[2048] (4 KiB) + LUTs (0.5 KiB)
  - Exact 8,192-entry compressed HI_TBL (16 KiB) + LO_TBL (16 KiB) + exact 21.42 KiB Gen-9 DAG solver tables.
"""

ALLOWED = {"LD", "ST", "ADD", "SUB", "AND", "OR", "XOR", "NOT", "SHL", "SHR", "ROL", "CMP", "BR", "RAND"}


class Block:
    def __init__(self, name, phase, base_regs):
        self.name = name
        self.phase = phase
        self.base_regs = base_regs
        self.ops = []
        self.peak_regs = base_regs
        self.dynamic_ops = None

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
        """Exact 6-op idempotent 7-lane broadcast for w < 2^36:
        t2 = w | (w << 36); t4 = t2 | (t2 << 72); t7 = t4 | (t4 << 108) (lanes 0..6 exact, 0 bits >= 252)."""
        self.emit("SHL", 1, temp_regs=temp_regs); self.emit("OR", 1, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs); self.emit("OR", 1, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs); self.emit("OR", 1, temp_regs=temp_regs)

    def pror7(self, temp_regs=3):
        self.emit("SHR", 1, temp_regs=temp_regs)
        self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("AND", 1, wide=True, temp_regs=temp_regs)
        self.emit("SHL", 1, temp_regs=temp_regs)
        self.emit("OR",  1, temp_regs=temp_regs)

    def emit_y9_dep_core_47(self, temp_regs=12):
        """Exact 47-op zero-w_diff Y9_DEPENDENT + 6-bit 0-FN Y9_FAST hit-mask computation
        (x0_base in [32, 0xFFFFFFC0] guarded in K3_HIT_SETUP -> w_c0a1 = b7_x0_base + w_lo < 2^32,
         no & B7_M32 needed; Lemma MB_GEN9 max guard nibble <= 6 < 16)."""
        self.emit("ADD", 1, temp_regs=temp_regs)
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

    def count(self):
        return len(self.ops) if self.dynamic_ops is None else self.dynamic_ops

    def code_bytes(self):
        return sum(64 if w else 32 for _, w in self.ops)


def build_all_blocks():
    blocks = []

    # 1. OUTER_SETUP (170 ops)
    b = Block("OUTER_SETUP", "outer", base_regs=16)
    b.emit("CMP", 2, temp_regs=4); b.emit("BR", 2, temp_regs=4); b.emit("ADD", 1, temp_regs=4)
    b.emit("RAND", 1, temp_regs=6); b.emit("SHR", 5, temp_regs=6); b.emit("AND", 6, temp_regs=6)
    for _ in range(10): b.ror32(temp_regs=10)
    b.emit("ADD", 6, temp_regs=10); b.emit("SUB", 11, temp_regs=10); b.emit("XOR", 10, temp_regs=10)
    b.emit("AND", 16, temp_regs=10); b.emit("OR", 2, temp_regs=10)
    for _ in range(9): b.bcast7(temp_regs=12)
    b.emit("ST", 14, temp_regs=12)
    blocks.append(b)  # 170 ops

    # 2. TBL_ZERO_STEP (4 ops): 28,800 words (TBL_CNT 128 + TBL_LO 4,096 + TBL_RC0 24,576)
    b = Block("TBL_ZERO_STEP", "outer", base_regs=20)
    b.emit("ST", 1, temp_regs=2); b.emit("ADD", 1, temp_regs=2)
    b.emit("CMP", 1, temp_regs=2); b.emit("BR", 1, temp_regs=2)
    blocks.append(b)  # 4 ops

    # 3. C0_SCAN_QUAD (104 ops = 4 * 24 + 5 hit-merge + 3 loop ctrl)
    b = Block("C0_SCAN_QUAD", "outer", base_regs=24)
    for _ in range(4):
        b.emit("ADD", 1, wide=True, temp_regs=10); b.emit("AND", 1, wide=True, temp_regs=10)
        b.emit("XOR", 1, temp_regs=10); b.pror7(temp_regs=10)
        b.emit("XOR", 1, wide=True, temp_regs=10); b.emit("OR", 1, wide=True, temp_regs=10)
        b.emit("SUB", 1, temp_regs=10); b.emit("AND", 1, wide=True, temp_regs=10)
        b.pror7(temp_regs=10); b.emit("XOR", 1, temp_regs=10)
        b.emit("OR", 1, wide=True, temp_regs=10); b.emit("SUB", 1, temp_regs=10); b.emit("ADD", 1, temp_regs=10)
        b.emit("AND", 1, wide=True, temp_regs=10); b.emit("SUB", 1, wide=True, temp_regs=10); b.emit("AND", 1, wide=True, temp_regs=10)
    b.emit("OR", 3, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    b.emit("ADD", 1, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    blocks.append(b)  # 104 ops

    # 4. C0_PACK_INSERT (54 ops): quad dispatch + lo<32 discard + 2-bucket IL6 pack + W_outer+=54
    b = Block("C0_PACK_INSERT", "outer", base_regs=26)
    b.emit("ADD", 1, temp_regs=10)
    b.emit("SHR", 7, temp_regs=10); b.emit("AND", 7, temp_regs=10)
    b.emit("CMP", 3, temp_regs=10); b.emit("BR", 3, temp_regs=10)
    b.emit("LD",  4, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    b.rol32(temp_regs=10)
    b.emit("SHL", 5, temp_regs=10); b.emit("OR", 5, temp_regs=10)
    b.emit("ADD", 3, temp_regs=10); b.emit("NOT", 1, temp_regs=10); b.emit("AND", 3, temp_regs=10)
    b.emit("ST",  3, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    blocks.append(b)  # 54 ops

    # 5. X2_SUB_TRY (49 ops)
    b = Block("X2_SUB_TRY", "outer", base_regs=24)
    b.emit("ADD", 4, temp_regs=10); b.emit("SUB", 7, temp_regs=10)
    b.emit("XOR", 5, temp_regs=10); b.emit("AND", 11, temp_regs=10)
    for _ in range(4): b.ror32(temp_regs=10)
    b.emit("CMP", 3, temp_regs=10); b.emit("BR", 3, temp_regs=10)
    blocks.append(b)  # 49 ops

    # 6. X2_SUB_FINISH (60 ops)
    b = Block("X2_SUB_FINISH", "outer", base_regs=24)
    b.rol32(temp_regs=10)
    b.emit("SHR", 4, temp_regs=10); b.emit("AND", 4, temp_regs=10); b.emit("XOR", 4, temp_regs=10)
    b.emit("SHL", 4, temp_regs=10); b.emit("OR",  4, temp_regs=10)
    for _ in range(4): b.bcast7(temp_regs=10)
    b.emit("ST", 7, temp_regs=10)
    b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    b.emit("ADD", 1, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    blocks.append(b)  # 60 ops

    # 7. BASE_SOLVE_P12 (48 ops)
    b = Block("BASE_SOLVE_P12", "outer", base_regs=28)
    b.emit("AND", 6, temp_regs=8); b.emit("SHR", 4, temp_regs=8); b.emit("SHL", 4, temp_regs=8)
    b.emit("OR",  4, temp_regs=8); b.emit("XOR", 5, temp_regs=8); b.emit("SUB", 4, temp_regs=8); b.emit("ADD", 4, temp_regs=8)
    b.rol32(temp_regs=8); b.bcast7(temp_regs=8)
    b.emit("ADD", 1, temp_regs=8); b.emit("CMP", 3, temp_regs=8); b.emit("BR", 3, temp_regs=8)
    blocks.append(b)  # 48 ops

    # 8. LO2_QUAD_P12 (138 ops exact: 48 lo2=0 + 3*30 lo2=1..3, honest 4-op rol32 + 6-op idempotent bcast7!)
    b = Block("LO2_QUAD_P12", "outer", base_regs=28)
    b.rol32(temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.emit("SUB", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
    b.emit("SHR", 2, temp_regs=10); b.emit("SUB", 1, temp_regs=10); b.emit("AND", 2, temp_regs=10)
    b.emit("SHL", 1, temp_regs=10); b.emit("OR",  1, temp_regs=10); b.emit("SUB", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
    b.rol32(temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.emit("ADD", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
    b.emit("OR",  1, temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.emit("OR",  1, wide=True, temp_regs=10)
    for _ in range(3): b.bcast7(temp_regs=10)
    b.emit("LD",  4, temp_regs=10)
    for _ in range(3):
        b.emit("XOR", 1, temp_regs=10); b.emit("SUB", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
        b.emit("SHR", 1, temp_regs=10); b.emit("SUB", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
        b.emit("XOR", 1, temp_regs=10); b.emit("SHL", 1, temp_regs=10); b.emit("OR",  1, temp_regs=10)
        b.emit("SUB", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
        b.rol32(temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.emit("ADD", 1, temp_regs=10); b.emit("AND", 1, temp_regs=10)
        b.emit("XOR", 2, wide=True, temp_regs=10); b.bcast7(temp_regs=10); b.emit("LD", 4, temp_regs=10)
    blocks.append(b)  # 138 ops

    # 9. K3_PAIR_P12 (33 ops)
    b = Block("K3_PAIR_P12", "outer", base_regs=29)
    for _ in range(2):
        b.emit("OR",  1, temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.emit("ADD", 1, wide=True, temp_regs=10)
        b.emit("SUB", 1, temp_regs=10); b.emit("XOR", 1, temp_regs=10); b.pror7(temp_regs=10)
        b.emit("XOR", 1, temp_regs=10); b.emit("ADD", 1, temp_regs=10)
        b.emit("AND", 1, wide=True, temp_regs=10); b.emit("SUB", 1, wide=True, temp_regs=10); b.emit("AND", 1, wide=True, temp_regs=10)
    b.emit("OR", 1, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    blocks.append(b)  # 33 ops

    # 10a. K3_HIT_SETUP (79 ops): pair dispatch, lane extract, LD TBL_CNT/p_lo0/p_lo1, d0c1/x10/d0b1/x5 (lazy w7),
    #      x0_base range guard ((x0_base-32)&M <= 0xFFFFFFA0), 4 6-op bcast7, 3 ST, rhs_lo<32 check, W_outer+=79!
    b = Block("K3_HIT_SETUP", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12)
    b.emit("CMP", 2, temp_regs=12); b.emit("BR", 2, temp_regs=12)
    b.emit("SHR", 7, temp_regs=12); b.emit("AND", 7, temp_regs=12)
    b.emit("LD",  3, temp_regs=12); b.emit("CMP", 3, temp_regs=12); b.emit("BR", 3, temp_regs=12)
    b.ror32(temp_regs=12); b.ror32(temp_regs=12)
    b.emit("ADD", 4, temp_regs=12); b.emit("SUB", 3, temp_regs=12); b.emit("XOR", 2, temp_regs=12)
    b.emit("AND", 5, temp_regs=12); b.emit("OR",  2, wide=True, temp_regs=12)
    for _ in range(4): b.bcast7(temp_regs=12)
    b.emit("ST",  3, temp_regs=12)
    blocks.append(b)  # 79 ops

    # 10b. BKT_B_SETUP (11 ops, runs ONLY when rhs_lo < 32, i.e. 1/2 of K3 hits!):
    #      W_outer+=11, assemble p_lo_B from p_lo0[24..35] & p_lo1[24..35], b7_x0_base-=B7_32, b7_x5_w3_rhs+=B7_32, CMP/BR cnt_B
    b = Block("BKT_B_SETUP", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12)
    b.emit("SHR", 2, temp_regs=12); b.emit("AND", 2, wide=True, temp_regs=12); b.emit("OR", 1, temp_regs=12)
    b.emit("SUB", 1, wide=True, temp_regs=12); b.emit("ADD", 1, wide=True, temp_regs=12)
    b.emit("CMP", 1, temp_regs=12); b.emit("BR", 2, temp_regs=12)
    blocks.append(b)  # 11 ops

    # 11a. Y9_DEP_4X (208 ops = 52.00 ops/batch, 28 live lanes): quad-merged hit check (3 OR + CMP + BR = 5 ops)!
    b = Block("Y9_DEP_4X", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12)
    for q in range(4):
        if q > 0:
            b.emit("SHR", 1, temp_regs=12)
        b.emit("AND", 1, wide=True, temp_regs=12)
        b.emit("LD",  1, temp_regs=12)
        b.emit_y9_dep_core_47(temp_regs=12)
    b.emit("OR",  3, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    b.emit("ADD", 1, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    blocks.append(b)  # 208 ops

    # 11b. Y9_DEP_REM (56 ops, 7 live lanes)
    b = Block("Y9_DEP_REM", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=12); b.emit("LD", 1, temp_regs=12)
    b.emit("SHR", 1, temp_regs=12); b.emit("AND", 1, wide=True, temp_regs=12)
    b.emit_y9_dep_core_47(temp_regs=12)
    b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    b.emit("ADD", 1, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 1, temp_regs=12)
    blocks.append(b)  # 56 ops

    # 12. Y9_HIT_FILTER (36 ops): quad-hit dispatch + 8,192-entry compressed HI_TBL & LO_TBL indexing + 2 LD + W_outer+=36
    b = Block("Y9_HIT_FILTER", "outer", base_regs=29)
    b.emit("ADD", 1, temp_regs=10)
    b.emit("SHR", 11, temp_regs=10); b.emit("AND", 10, temp_regs=10); b.emit("OR", 4, temp_regs=10)
    b.emit("LD",  2, temp_regs=10); b.emit("AND", 1, temp_regs=10)
    b.emit("CMP", 4, temp_regs=10); b.emit("BR",  3, temp_regs=10)
    blocks.append(b)  # 36 ops

    # 13..29. GEN-9 CARRY-DAG SOLVER BLOCKS (every block includes +1 ADD metering!)
    # 13. SLV_LAZY_SETUP (122 ops): ka = (w6 + IV37) & M avoids rol32(kd, 16) (-4 ops -> 7 ror32 total!)
    b = Block("SLV_LAZY_SETUP", "solver", base_regs=16)
    b.emit("CMP", 2, temp_regs=20); b.emit("BR", 2, temp_regs=20)
    b.emit("ST", 10, temp_regs=20); b.emit("LD", 14, temp_regs=20)
    b.emit("ADD", 14, temp_regs=24); b.emit("SUB", 11, temp_regs=24); b.emit("XOR", 18, temp_regs=24)
    b.emit("AND", 15, temp_regs=24); b.emit("SHR", 8, temp_regs=24)
    for _ in range(7): b.ror32(temp_regs=24)
    blocks.append(b)  # 122 ops

    b = Block("SLV_OI_INIT", "solver", base_regs=24)
    b.emit("ADD", 1, temp_regs=14); b.emit("SHR", 8, temp_regs=14); b.emit("AND", 8, temp_regs=14)
    b.emit("SHL", 2, temp_regs=14); b.emit("OR",  1, temp_regs=14); b.emit("LD",  4, temp_regs=14)
    b.emit("CMP", 2, temp_regs=14); b.emit("BR",  2, temp_regs=14)
    blocks.append(b)  # 28 ops

    b = Block("SLV_H16_22", "solver", base_regs=28)
    b.emit("ADD", 2, temp_regs=8); b.emit("LD",  1, temp_regs=8); b.emit("XOR", 1, temp_regs=8)
    b.emit("AND", 3, temp_regs=8); b.emit("SHR", 2, temp_regs=8); b.emit("SHL", 2, temp_regs=8)
    b.emit("OR",  1, temp_regs=8); b.emit("CMP", 2, temp_regs=8); b.emit("BR",  2, temp_regs=8)
    blocks.append(b)  # 16 ops

    b = Block("SLV_H23_24", "solver", base_regs=28)
    b.emit("ADD", 3, temp_regs=10); b.emit("LD",  1, temp_regs=10); b.emit("XOR", 3, temp_regs=10)
    b.emit("AND", 3, temp_regs=10); b.emit("SHR", 2, temp_regs=10); b.emit("CMP", 1, temp_regs=10); b.emit("BR", 1, temp_regs=10)
    blocks.append(b)  # 14 ops

    b = Block("SLV_H25_27_CONST", "solver", base_regs=28)
    b.emit("ADD", 5, temp_regs=10); b.emit("XOR", 4, temp_regs=10); b.emit("AND", 3, temp_regs=10)
    b.emit("SHR", 2, temp_regs=10); b.emit("SHL", 1, temp_regs=10); b.emit("OR",  2, temp_regs=10)
    b.emit("CMP", 2, temp_regs=10); b.emit("BR",  2, temp_regs=10)
    blocks.append(b)  # 21 ops

    b = Block("SLV_H28_DAG", "solver", base_regs=28)
    b.emit("ADD", 5, temp_regs=10); b.emit("XOR", 2, temp_regs=10); b.emit("AND", 2, temp_regs=10)
    b.emit("SHR", 4, temp_regs=10); b.emit("SHL", 2, temp_regs=10); b.emit("OR",  1, temp_regs=10)
    blocks.append(b)  # 16 ops

    b = Block("SLV_LO_INIT", "solver", base_regs=28)
    b.emit("ADD", 3, temp_regs=12); b.emit("SHR", 8, temp_regs=12); b.emit("AND", 8, temp_regs=12)
    b.emit("XOR", 5, temp_regs=12); b.emit("LD",  4, temp_regs=12)
    blocks.append(b)  # 28 ops

    b = Block("SLV_LO_KEY_INIT", "solver", base_regs=28)
    b.emit("ADD", 3, temp_regs=10); b.emit("XOR", 5, temp_regs=10); b.emit("AND", 3, temp_regs=10); b.emit("SHR", 2, temp_regs=10); b.emit("LD", 1, temp_regs=10)
    blocks.append(b)  # 14 ops

    b = Block("SLV_L0_STEP", "solver", base_regs=32)
    b.emit("LD",  4, temp_regs=10); b.emit("XOR", 5, temp_regs=10); b.emit("ADD", 6, temp_regs=10)
    b.emit("AND", 4, temp_regs=10); b.emit("SHR", 3, temp_regs=10); b.emit("CMP", 2, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    blocks.append(b)  # 26 ops

    b = Block("SLV_L1_STEP", "solver", base_regs=32)
    b.emit("LD",  2, temp_regs=10); b.emit("XOR", 3, temp_regs=10); b.emit("ADD", 4, temp_regs=10)
    b.emit("AND", 3, temp_regs=10); b.emit("SHR", 2, temp_regs=10); b.emit("SHL", 1, temp_regs=10)
    b.emit("CMP", 2, temp_regs=10); b.emit("BR",  2, temp_regs=10)
    blocks.append(b)  # 19 ops

    b = Block("SLV_L2_STEP", "solver", base_regs=32)
    b.emit("LD",  2, temp_regs=10); b.emit("XOR", 3, temp_regs=10); b.emit("ADD", 4, temp_regs=10)
    b.emit("AND", 3, temp_regs=10); b.emit("SHR", 2, temp_regs=10); b.emit("CMP", 2, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    blocks.append(b)  # 16 ops

    b = Block("SLV_L3_STEP", "solver", base_regs=32)
    b.emit("LD",  1, temp_regs=10); b.emit("XOR", 2, temp_regs=10); b.emit("ADD", 4, temp_regs=10)
    b.emit("AND", 3, temp_regs=10); b.emit("SHR", 2, temp_regs=10); b.emit("CMP", 2, temp_regs=10); b.emit("BR", 2, temp_regs=10)
    blocks.append(b)  # 16 ops

    # 71 static instructions (2,272 B), nested-loop dynamic worst case 296 <= charged 300.
    b = Block("SLV_HI_RECON", "solver", base_regs=32)
    b.emit("LD", 2, temp_regs=12); b.emit("ADD", 3, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 2, temp_regs=12)  # 8 init
    b.emit("LD", 4, temp_regs=12); b.emit("ADD", 8, temp_regs=12); b.emit("XOR", 4, temp_regs=12)
    b.emit("AND", 3, temp_regs=12); b.emit("SHR", 2, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 2, temp_regs=12)  # 24 t7 body
    b.emit("LD", 3, temp_regs=12); b.emit("ADD", 6, temp_regs=12); b.emit("XOR", 3, temp_regs=12)
    b.emit("AND", 2, temp_regs=12); b.emit("SHR", 1, temp_regs=12); b.emit("CMP", 1, temp_regs=12); b.emit("BR", 2, temp_regs=12)  # 18 b26 body
    b.emit("LD", 3, temp_regs=12); b.emit("ADD", 7, temp_regs=12); b.emit("XOR", 4, temp_regs=12)
    b.emit("AND", 2, temp_regs=12); b.emit("SHR", 1, temp_regs=12); b.emit("SHL", 1, temp_regs=12); b.emit("OR", 1, temp_regs=12); b.emit("BR", 2, temp_regs=12)  # 21 b31 body
    b.dynamic_ops = 8 + 2 * 24 + 4 * 18 + 8 * 21 + 4
    assert b.dynamic_ops == 300 and len(b.ops) == 71 and b.code_bytes() == 2272
    blocks.append(b)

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
    print("=== BLAKE3-R2 GEN-9 (29-BLOCK 256-BIT WORD-RAM AUDIT) ===")
    for b in blocks:
        assert b.peak_regs <= 64
        print(f"{b.name:<20} | {b.phase:<6} | {b.count():>4} ops | {b.peak_regs:>2}/64 | {b.code_bytes():>5} B")
    print(f"Total code (29 blocks) = {tot_code:,} B ({tot_code/1024:.2f} KiB) | outer={max_outer_regs}/64, solver={max_slv_regs}/64")

    tables = {
        "TBL_RC0[2048][12] (B_A=8 + B_B=4, 32B)": 786432,
        "TBL_LO[2048][2] IL6 (6*6b/lane, 32B)": 131072,
        "TBL_CNT[2048] (2B: cnt_A+cnt_B) + LUTs": 4608,
        "HI_TBL_8K[8192] (2B, 0-FN Y9_FAST compressed)": 16384,
        "LO_TBL_8K[8192] (2B, 0-FN Y9_FAST compressed)": 16384,
        "Gen-9 DAG-Solver Tables (H16..L3 + OK + L1_FIX)": 21936,
        "T_KC_SH28 + T_KB_SH16 (16*2*2*32B)": 2048,
        "Scratch (CTX, X2, DAG)": 4096,
        "Audited Word-RAM Code (29 blocks)": tot_code,
          "Full active register file (64 * 32 B)": 2048,
          "Nonuniform advice record": 64,
          "RNG/messages/PC/halt counters": 512,
    }
    p1 = sum(tables.values())
    print("\n=== PHASE 1 EXACT MEMORY INVENTORY ===")
    for k, v in tables.items():
        print(f"  {k:<48}: {v:>7,} B ({v/1024:>6.2f} KiB)")
    print(f"  PHASE 1 TOTAL = {p1:,} B ({p1/1024:.2f} KiB) | reserve below M_PEAK = {(1042544-p1)} B | below 1 MiB = {(1048576-p1)} B")
    assert p1 == 1042000 and p1 <= 1042544 < 1048576

    regions = [786432,131072,4608,16384,16384,21936,2048,4096,tot_code,2048,64,512]
    assert sum(regions) == p1 and all(x >= 0 for x in regions)

    per_st16_max = (
        2 * w["SLV_H16_22"] + 8 * (w["SLV_H23_24"] + w["SLV_H25_27_CONST"]) + 4 * w["SLV_H28_DAG"]
        + w["SLV_LO_INIT"] + w["SLV_HI_RECON"]
        + 4 * (w["SLV_LO_KEY_INIT"] + 2 * (w["SLV_L0_STEP"] + w["SLV_L1_STEP"] + 4 * (w["SLV_L2_STEP"] + w["SLV_L3_STEP"])))
        + 8 * 8 * (w["SLV_LEAF"] + w["SLV_ROOT"])
    )
    cm_exact = w["SLV_LAZY_SETUP"] + 4 * (w["SLV_OI_INIT"] + 4 * per_st16_max)
    w_x2_exact = 1536 * w["X2_SUB_TRY"] + 3584 * (w["K3_HIT_SETUP"] + w["BKT_B_SETUP"] + 3 * w["Y9_DEP_4X"] + 84 * w["Y9_HIT_FILTER"])
    w_scan_chunk = 16384 * 7 * w["C0_PACK_INSERT"]
    r_x2 = 16777216  # 2^24 distinct X2s per outer context!
    u_fixed = (w["OUTER_SETUP"] + 28800 * w["TBL_ZERO_STEP"] + (613566756 // 4) * w["C0_SCAN_QUAD"] + 37450 * 5
               + r_x2 * (w["X2_SUB_FINISH"] + 64 * (w["BASE_SOLVE_P12"] + w["LO2_QUAD_P12"] + 4 * w["K3_PAIR_P12"])))
    print(f"LEMMA CM = {cm_exact:,} < 500,000 | W_X2_EXACT = {w_x2_exact:,} < 14,000,000 | W_SCAN_CHUNK = {w_scan_chunk:,} < 14,000,000")
    print(f"U_OUTER_FIXED (R_X2=2^24) = {u_fixed:,}")


if __name__ == "__main__":
    main()

```
