# Ordinary Two-Block Collision Attack on 37-Round SHA-256 (`sha256-r37-prefix-v1`) at `time_log2 = 55.95657` and `memory_log2_bytes = 20.0` (`1,047,552 B <= 1 MiB`) via `RF1-256K` + `GF2Key23` + `A15Cube14` + Static-Code Bit-Sliced `WordRAM256`

## 1. Executive Summary and Transfer of Table 5 V3 to `sha256-r37-prefix-v1`

This package brings our `RF1-256K + GF2Key23 + A15Cube14 + BitSliced-WordRAM256` architecture (developed on `sha256-r38-exploratory` from our live `#1` `5546ced4` and Goldzweig ePrint `2026/2913` Table 5) directly to `mooselumph/hashsmash/sha256-r37-exploratory` (`sha256-r37-prefix-v1`, `C(37) = 2,644`), achieving **`time_log2 = 55.95657`** and **`hashsmash-scalar-tm-v1 = 55.95657`** — improving upon the current live `#1` on `sha256-r37-exploratory` (`56.29091`) by **`-0.33434` full bits** (`1.26x` faster) while maintaining **strictly `<= 1.000 MiB` all-phases disjoint RAM** (`1,047,552 B <= 1,048,576 B`, `memory_log2_bytes = 20.0`, zero scalar memory penalty), **zero `mul` / zero `popcnt` / zero `ctz` instructions**, **100% static compiled code (zero per-block or per-variant JIT)**, and **strictly conservative `99.9%` Cochran / `99%` Student-t LCBs** throughout.

**Exact Algebraic Transfer to 37 Rounds:** Goldzweig's Table 5 characteristic has nonzero message-word differences ONLY at rounds `dW = {7, 8, 10, 15, 23, 24}` and nonzero state differences ONLY at rounds `7..23`. From round `24` onward (`dW[25..36] = 0`, `dA[24..36] = dE[24..36] = 0`), the two message branches are byte-for-byte identical through round `36` (the final round of 37-round SHA-256!). Consequently, every Table 5 Block-1 collision pair `(M_1, M_1')` from any 37-round chaining value `Q = F_37(FIPS_IV, M_0)` automatically satisfies `F_37(Q, M_1) == F_37(Q, M_1')` and produces an identical complete 37-round padded FIPS 180-4 digest on `M_0 || M_1` and `M_0 || M_1'`. This exact 37-round collision property is verified directly in `experiments/v3_rf1_r37.py` Trial 0 (`sha256_37(GZ_H, GZ_M1) == sha256_37(GZ_H, GZ_M1P)` with full 37-round padded digest match, `dW[25..36] == 0`, and `dState[24..36] == 0`, `table5_witness_ok = 1`) and empirically audited across **`200,000` live 37-round Standard-IV FIPS 180-4 blocks** (`41,995,480` solutions, `266,285 / 266,285` exact `fips_ok`, `0` bad, `23` Step-18 hits vs `23.92` expected in Appendix A).

| Metric (`collision-frontier-v5`, `C(37) = 2,644`, `P_succ >= 0.39`) | Live R37 `#1` | **This V3 Submission (`sha256-r37`)** | Delta vs Live `#1` |
|---|---:|---:|---:|
| **Primary `time_log2` (`target-compressions`)** | `56.29091` | **`55.95657`** | **`-0.33434` bits** |
| **Scalar Score (`hashsmash-scalar-tm-v1`)** | `56.29091` | **`55.95657`** | **`-0.33434` bits** |
| **All-Phases Peak RAM (`B`) / `memory_log2_bytes`** | `<= 1 MiB` (`20.0`) | **`1,047,552` (`20.0`)** | `1,024 B` slack |
| **Preprocessing Allowance `preprocessing_log2`** | — | **`50.52`** (`H6`: `50.50258` @ `C=2,644`) | Fully charged |
| **Indexed Target Geometry** | — | **`14,336` `A15Cube14` cubes (`151,204` pairs)** | `vmask_bad = 0` |
| **Kept Table Records (`N_cl`) / Covered `K_live`** | — | **`239,616` / `21,916,421`** (`91.46x` collapse) | `lookup_mism = 0` |
| **Declared Conservative `SUM_Q18`** | — | **`2,425.0`** (`ho = 2,446.85`, all 3 LCB999 `>= 2,427.50`) | Zero selection bias |
| **Total Charged Online `WordRAM256` ops/sol** | — | **`82.476`** (100% static zero-JIT, `L_cnt = 1`) | `mu_req = 0.4970` |

---

## 2. Exact Target Profile (`sha256-r37-prefix-v1`) and Goldzweig Table 5 Core

- **Target:** `sha256-r37-prefix-v1` (FIPS 180-4 SHA-256 reduced to compression steps `0..36`, standard fixed IV `FIPS_IV` once, FIPS 180-4 padding, feed-forward, all 8 digest words). Reference cost under `collision-frontier-v5`: **`C(37) = 2,644`** primitive 256-bit word RAM operations per 37-round compression (`0` multiplication, `0` `ctz`/`popcnt` instruction; conditional branch = `1` op; `rand256` = `1` op). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` whose complete padded 37-round SHA-256 digests match byte-for-byte.
- **Goldzweig Table 5 Core (`560 B` nonuniform advice):** Fixes `A[3..13], A'[3..13]`, `E[7..13], E'[7..13]`, `W[11..13]`, `dW = {7: +0x31de0240, 8: -4, 10: +0x28000, 15: +4, 23: +0x07ff0000, 24: -4}`, `dW[25..36] = 0`, and `dA[24..36] = dE[24..36] = 0`.
- **Exact 128-Variant Block-1 Front End:** Combines Goldzweig's 32 `(E_6, A_2, W_10)` variants (`16` Tier-1 `tau = 0x6001fb3f` + `16` Tier-2 `tau = 0x6002033f`, giving `p_r25_gz32 = 3,293,184 / 2^32` and `p_r26 = 637,534,208 / 2^32`) with all 4 exact `W_8` solutions `{0x16185001, 0x161a5001, 0x161c5001, 0x161e5001}` (`cnt8 = 4`).
- **Exact 37-Round Witness Replay (`experiments/v3_rf1_r37.py` Trial 0):** Verifies `sha256_37(GZ_H, GZ_M1) == sha256_37(GZ_H, GZ_M1P)` with identical 37-round padded digests, `dW[25..36] == 0`, and `dState[24..36] == 0` (`table5_witness_ok = 1`), alongside `STD25` (`R = 25`) and `STD24` (`R = 24`) Standard-IV diagnostic collisions (`std25_and_std24_ok = 1`).

---

## 3. Algebraic Geometry: `A15Cube14` Hypercubes, `GF2Key23`, and `RF1-256K`

### 3.1 `A15Cube14`: 4-Bit `{10, 11, 20, 31}` `A_15`-Hypercube Sharing
For any Table 5 valid `A_14`, the Step-16 constraints `p_16' - p_16 == DE16_DOM (0xffdffe24)` and `q_16' - q_16 == 4` depend only on `(A_14, A_15)` and hold **identically for all `c_16`**. Grouping up to `14` valid corners of each 4-bit `{10, 11, 20, 31}` `A_15`-hypercube under one `10 B` `(a14, a15_base, vmask14)` descriptor shares `c_16` clusters across corners while bounding cold verification to at most **2 SWAR-7 batches (`7 + 7 = 14` lanes)**. Across all `G = 14,336` cubes (`151,204` valid `(A_14, A_15)` pairs), Stage-2 deterministic validation confirms **`vmask_bad = 0`**.

### 3.2 `GF2Key23`: Exact `SUM_Q18`-Optimal 23-Bit `GF(2)` Projection (`bit 0 ^ bit 19`)
Exhaustive greedy `GF(2)` linear-subspace optimization against the exact Table 5 `SUM_Q18` objective discovers `GF2Key23`: drop `{1, 6, 7, 8, 10, 24, 30, 31}` and fold `bit 0 ^ bit 19` into bit 19 (`c' = c ^ ((c & 1) << 19)`, 1 XOR gate):
`k23 = ((c' >> 2) & 0xF) | (((c' >> 9) & 1) << 4) | (((c' >> 11) & 0x1FFF) << 5) | (((c' >> 25) & 0x1F) << 18)`.
Directly verified in `gz37-v3-rf1-upper-q18` on locked Cube #1 (`0xe7469ee2, 0x5dea02a0, vmask=0xff3f`, `14` corners, `56,320` KPI entries): `GF2Key23` collapses `56,320` entries into `1,347` clusters (`41.81x` collapse), saving **`245` clusters** over dropping bit `0` without the XOR fold (`1,592` clusters). Across all `G = 14,336` cubes, selecting the top `N_cl = 239,616` disjoint-`h` clusters covers **`K_live = 21,916,421`** live entries (`91.46x` collapse) and **`K_all = 27,368,244`** exact `dA_17 == 0` entries (`p1_sum_qhat = 2,450.026`).

### 3.3 `RF1-256K`: 7-Op-Miss Bijective Rank-Indexed Lookup
Bijectively splitting `k23` into `rem = k23 >> 21` (`2` bits) and `h = (k23 ^ rem) & 0x1FFFFF` (`21` bits, pre-XORed inside bit-sliced `C_16`) indexes a `2^21`-bit `256 KiB` bitset (`fill = 0.114258`), `2 KiB` `rank_super`, `16 KiB` `rank_sub`, and dense `239,616 x uint16_t` (`468 KiB`, `(gid << 2) | rem`, zero overflow pool, zero bit-packing). Literally verified in `verify_rf1_256k` (`0` mismatches, zero `mul`, zero `popcnt`/`ctz` inst): **`7` ops miss**, **`61` ops hit-fail**, **`62` ops hit-ok** -> **`13.325` ops/sol** at conservative `p_bit = 0.1150` (`> 0.114173` live 37-round rate).

---

## 4. WordRAM256 Operational Budget (100% Static Code, Strict 64-Register) and 17-Region Zero-Overlay RAM Map

### 4.1 Literal Static-Code Zero-JIT Hot-Path & Cold/Step-18 Breakdown (`82.476` ops/sol)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r37.py` using ONLY primitive `WordRAM256` operations (zero `mul`, zero `popcnt`/`ctz` inst, zero per-block or per-variant JIT — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel & Cost (`WordRAM256`) | Measured Rate / Cost (R37) | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (37r Bit-Sliced, `L_cnt=1`)** | 256 independent 37-round blocks (`M_0[0]=lane`, `M_0[1..8]=rand256` expanded + `Q[0..7]` transpose, all `ST`/`W` ld/st in `24 KiB` scratch; `0/2048` mism) | `85,178` ops / `256` blk = `1.5894` ops/sol | Included in `hot_np = 54.0` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` explicit ld/st/batch), `SWAR-7` residuals (`nh < 40`), `0` mism vs all 128 variants | `51.122` ops/sol (200 blk) + `1.589` Block-0 = **`52.711`** (`44.512` on Trial 0 48 blk) | **`hot_np = 54.000`** (`+1.29` slack) | **`54.000`** |
| **`RF1-256K` Probe** | `7` ops miss, `61` ops hit-fail, `62` ops hit-ok (`0` mism) | Live R37 `p_bit = 0.114173` (`13.280` ops/sol) | `p_bit = 0.1150` -> `7 + 0.1150*55` | **`13.325`** |
| **Cold `cs_cube_exact`** | Exact `e_16'=e_16+DE16_DOM`, `a_16'=a_16+4`: `272` ops (`<=7c`), `463` ops (`8..14c`), `0` mism | Live R37 `0.028509` calls/sol x `447.85` ops (`12.768` ops/sol) | `0.02880` calls/sol x `450.0` ops | **`12.960`** |
| **Step-18 Early-Abort** | 100% self-contained (`t17, t27, t17p, k_e0, w1, w2, w15, w17` from scratch, explicit `& M32`): `245` ops `Maj_18` reject, **`329` ops worst-case** (`0/128` mism vs 37r FIPS) | Live R37 `0.006341` `dA_17`/sol (`1.62` ops/sol avg) | `0.00640` hits/sol x **`340.0` ops** (deterministic worst-case > `329`) | **`2.176`** |
| **Full 37r Survivor Verify** | Full 37-round SHA-256 pair check on Step-18 survivors | `<= 5.82e-7` hits/sol x `5,288` ops (`0.0031` ops/sol) | `0.015` ops/sol (`4.8x` margin) | **`0.015`** |
| **TOTAL ONLINE WORK** | Sum of all five conservative terms | Live R37 mean `~80.38` ops/sol | **`82.476` ops/sol** (`+0.1%` cap slack) | **`82.476`** |

### 4.2 Exact 17-Region 100%-Disjoint Zero-Overlay RAM Map (`1,047,552 B <= 1,048,576 B`)
Every region is 32-byte aligned, pairwise disjoint across Stages 1, 2, and 3 (**zero overlay**), and boundary-verified via `load256_checked`/`store256_checked` in Trial 6 (`regions_disjoint_ram_ok = 1`):

| # | Region | Byte Range | Size (`B`) | Purpose / Sizing Invariant |
|---:|---|---|---:|---|
| 1 | `rf_bitset` | `[0, 262144)` | `262,144` | `256 KiB`: `2^21` bits = `8,192 x 32 B` (`RF1-256K` bitset) |
| 2 | `rf_rank_super` | `[262144, 264192)` | `2,048` | `2 KiB`: `512 x 4 B` superblock rank table |
| 3 | `rf_rank_sub` | `[264192, 280576)` | `16,384` | `16 KiB`: `8,192 x 2 B` word rank table |
| 4 | `rf_cold_u16` | `[280576, 759808)` | `479,232` | `468 KiB`: `239,616 x 2 B` pure `uint16_t` (`2b rem | 14b gid`) |
| 5 | `cube_a14_a15` | `[759808, 874496)` | `114,688` | `112 KiB`: `14,336 x 8 B` `(a14, a15_base)` descriptors |
| 6 | `cube_vmask` | `[874496, 903168)` | `28,672` | `28 KiB`: `14,336 x 2 B` `vmask14` (`<= 14` valid corners/cube) |
| 7 | `var_w8_mask` | `[903168, 935936)` | `32,768` | `32 KiB`: `2,048 x 16 B` exact 11-bit `(Q[0] >> 19)` variant mask |
| 8 | `reg_file` | `[935936, 937984)` | `2,048` | `2 KiB`: explicit `64 x 32 B` architectural register file |
| 9 | `table5_advice` | `[937984, 942080)` | `4,096` | `4 KiB`: `560 B` Table 5 core + `1,568 B` factored `(32+4+128)` variant consts (`2,128 B <= 4,096 B`) |
| 10 | `swar_ctz_consts` | `[942080, 944128)` | `2,048` | `2 KiB`: `CM[8]`, `REP16[16]`, `BMASK[5]`, `SWAR7`, `CTZ6_REG`, `COFFS[16]` (`1,408 B <= 2,048 B`) |
| 11 | `e5_lut_sw7` | `[944128, 948224)` | `4,096` | `4 KiB`: `2 x 512 x 4 B` 9-bit `p18 -> e5` LUT for `SWAR-7` residuals |
| 12 | `huang_dfs_stack` | `[948224, 952320)` | `4,096` | `4 KiB`: `k=22..30` DFS stack (`<= 1,760 B`) + `p18_buf[512]` (`2,048 B`) |
| 13 | `rng_epoch_state` | `[952320, 953344)` | `1,024` | `1 KiB`: 256-bit `epoch_seed`, batch counter, work/yield/block caps |
| 14 | `blk0_bs_scratch` | `[953344, 977920)` | `24,576` | `24 KiB`: `8 KiB` bit-sliced `ST` + `16 KiB` circular `W[0..15]` ring |
| 15 | `c16_bs_scratch` | `[977920, 984064)` | `6,144` | `6 KiB`: `6 x 32 x 32 B` strict-64-reg `C_16` bit-plane spill buffer |
| 16 | `stage2_cube_scratch` | `[984064, 1014784)` | `30,720` | `30 KiB`: `3,840 x 8 B` open-addressed `(24b k23 | 40b sum_cnt)`, max load `1,381/3,840 = 36.0%` |
| 17 | `code_binary` | `[1014784, 1047552)` | `32,768` | `32 KiB`: static `WordRAM256` binary slot (matches `db83e3c5` `nm`-measured `15.1 KiB` core with `>2x` headroom) |
| **TOTAL** | **All 17 Regions** | **`[0, 1047552)`** | **`1,047,552`** | **`log2 = 19.99859 <= 20.0`, `1,024 B` slack below `1,048,576 B = 1 MiB`** |

---

## 5. Preprocessing Accounting (`preprocessing_log2 = 50.52`, `H6`) and Zero-Proxy Full-Table Audits

### 5.1 Explicit Arm Neoverse `H6` Stage-0 Conversion Ledger & Stage 1–2 Cost (`C(37) = 2,644`)
- **Stage 0 (Goldzweig Table 5 Core Derivation):** Converting Goldzweig's `52,300` Arm Neoverse vCPU-hours under the `H6` retirement-ceiling bound (`2.8 GHz`, `<= 8` retired 256-bit-equivalent ops/cycle) divided by **`C(37) = 2,644`**:
  `A_core(37) = 52,300 * 3,600 * 2.8e9 * 8 / 2,644 = 1.595269e15 = 2^50.50258` target compressions.
- **Stage 1 & Stage 2 Offline Table Build:** `var_w8_mask` + full-universe cube ranking + deterministic `NS = 128` Stage-2 build on `G = 14,336` cubes (`<= 2^44` ops = `2^32.6315` target compressions, `< 10^-5` of `A_core(37)`), running inside the `1,047,552 B` RAM map (`stage2_cube_scratch` max load factor `1,381 / 3,840 = 36.0%`).
- **Total Charged Preprocessing:** `2^50.50258 + 2^32.6315 = 2^50.50259 < 2^50.52` declared (`preprocessing_log2 = 50.52`), cleanly separated from the optional uncharged bounded-memory Stage-0A/0B witness (`<= 524,288 B`).

### 5.2 Summary of Zero-Proxy Full-Table Audits (`master_audit_v3.json`, Appendix A)
Our single-shot deterministic C++17 audit binary (`master_audit_v3.cpp`, 12 threads, `131.03s`, zero dropped seeds, verbatim JSON in Appendix A) audits the exact locked `G = 14,336`, `N_cl = 239,616` `RF1-256K` table:
1. **Exact Stage-2 Build & Lookup Parity:** `R = 239,616`, `K_live = 21,916,421`, `K_all = 27,368,244`, `p1_sum_qhat = 2,450.026`, `bs_fill = 0.114258`, `avg_cold_ops_tab = 447.85`, `max_cube_clusters = 1,381`, **`vmask_bad = 0`**, **`lookup_mism = 0`**.
2. **100,000-Entry Independent Held-Out `q_18` Audit (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws):** `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763`), Cochran 99.9% LCBs: `iid = 2,430.9936`, `cube = 2,427.5795`, `a14 = 2,427.4970` — ALL strictly above declared **`SUM_Q18_cons = 2,425.0`**; selected `q_19|18 = 0.015763` (`99.9%-LCB = 0.015313 > 0.01530`).
3. **4x-Particle 64-Replicate Contiguous-Seed (`0..63`) Selected-Entry Tail SMC (`4,096` harvested depth-19 states):** `smc64_q19_mean = 0.015566` (`99%-LCB = 0.015484 > 0.01530`), `smc64_qtail_gz32_mean = 2.71544e-11` (`SE = 3.326e-13`, **`99%-LCB = 2.63605e-11 > 2.63e-11`** declared).
4. **200,000-Block Live Standard-IV 37-Round FIPS 180-4 Smash (`41,995,480` solutions, `L_cnt = 1`):**
   - `yield = 209.9774` sols/blk; `bs_rate = 0.114173` (theory `0.114258`); `cold/sol = 0.028509` (theory `0.028565`); `avg_cold_ops = 447.8467`.
   - `da17_hits = 266,285` vs expected `267,602.16` (`ratio = 0.9951`); **`fips_ok = 266,285`, `fips_bad = 0` (`100.0000%` exact 37-round FIPS 180-4 match)**.
   - `maj18_pass = 33,404` (`12.544%`); `step18_hits = 23` vs expected `23.92` (`z = -0.19`); `ep_ge2_s18 = 0`; `max_cold_blk = 153` (`0 > 256`); `max_da17_blk = 52` (`0 > 128`). (Plus `500,000` live 38-round blocks in the same receipt showing identical rates and `0` bad replays.)

---

## 6. Single-Block Epoch (`L_cnt = 1`) `Z_j` Bonferroni and Dual Hoeffding / Azuma-Hoeffding Proof (`H5`, `H8`)

1. **Single-Solution Conservative Collision Probability:**
   `p_sol = (2,425.0 / 2^32) * 0.01530 * 2.63e-11 = 2.27195152e-19` (`2^-61.932702`).
2. **Independent Single-Block Epochs (`L_cnt = 1`, `B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128`):**
   Every block `j` is an independent 37-round compression `Q_j = F_37(FIPS_IV, M_{0,j})` with yield `0 <= S_j <= B_max = 4,095`. By second-moment Bonferroni, with `<= 4,094` distinct sibling solutions per block and Step-18 survival rate `<= 2,500 / 2^32`:
   `E[Z_j - 1 | u] <= 4,094 * (2,500 / 2^32) = 0.002383 < 0.0050` declared (`2.1x` margin; corroborated by `0` multi-hit Step-18 blocks across `200,000` live 37-round blocks + `500,000` live 38-round blocks). Setting **`mu_req = 0.4970`** across `N_sol_req = mu_req / p_sol = 2.187547e18` (`2^60.924020`) solutions guarantees:
   `Pr[exists j : Y_j >= 1] >= 1 - exp(-0.4970 * 0.995) = 0.390133 >= 0.39`.
3. **Deterministic Caps and Dual Hoeffding Concentration (`H8`):**
   Hard per-block caps (`B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128` -> `W_blk_max <= 500,000` ops; `0 / 200,000` live R37 blocks truncated) across `M_blk = 1.045e16` independent blocks with `+0.1%` total work cap (`work_slack = 1.001`) yield **`H_work = 2.495e7` (`log10 = 7.397`)** and **`H_yield = 1.365e9` (`log10 = 9.135`)** (`<< 10^-1,000,000` failure tail), certifying `P_succ >= 0.3901 >= 0.39`.

---

## 7. Exact 80-Digit `Decimal` Cost Ledger and Full Sensitivity Table (`C(37) = 2,644`)

Computed identically in `compute_exact_ledger()` (`experiments/v3_rf1_r37.py` Trial 1):
- `C(37) = 2,644`, `ops_per_sol = 82.476`, `work_slack = 1.001`.
- `W_online_ops = N_sol_req * 82.476 * 1.001 = 1.80600592e20` ops -> `T_online = W_online_ops / 2,644 = 6.830582e16 = 2^55.92286` target compressions.
- `PRE = 2^50.52 = 1.620488e15` target compressions.
- `T_total = T_online + PRE = 6.992631e16 = 2^55.956569` -> rounded up at 5 decimals: **`time_log2 = 55.95657`**.
- `peak_ram_bytes = 1,047,552 B <= 1,048,576 B` -> **`memory_log2_bytes = 20.0`** -> **`hashsmash-scalar-tm-v1 = 55.95657`**.

| Scenario / Stress Test (All at `memory_log2_bytes = 20.0`, `1,047,552 B <= 1 MiB`) | `time_log2` | Scalar (`tm-v1`) | Delta vs Live R37 `#1` (`56.29091`) |
|---|---:|---:|---:|
| **Primary Conservative Claim (`82.476` ops/sol, `SUM_Q18 = 2,425.0`, `q_19 = 0.01530`, `q_tail = 2.63e-11`, `mu = 0.4970`, `pre = 2^50.52`)** | **`55.95657`** | **`55.95657`** | **`-0.33434`** |
| Empirical mean point estimate (`SUM_Q18 = 2,446.85`, `q_19 = 0.015763`, `q_tail = 2.7154e-11`, `80.42` ops/sol) | `55.81248` | `55.81248` | `-0.47843` |
| `2x` `hot_np` penalty (`108` hot ops/sol -> `136.476` total) | `56.66992` | `56.66992` | `+0.37901` |
| Zero bit-slicing fallback (pure scalar `170` hot ops/sol -> `198.476` total) | `57.20388` | `57.20388` | `+0.91297` |
| Zero Pass-1 `q_18` enrichment (unsorted Table 5 mean -> `SUM_Q18 = 1,488`) | `56.64824` | `56.64824` | `+0.35733` |
| Adverse `H3` (`-0.5` bit on `q_tail`) | `56.44677` | `56.44677` | `+0.15586` |
| Adverse `H3` (`-1.0` bit on `q_tail`) | `56.93981` | `56.93981` | `+0.64890` |
| Blind Stage-0 preprocessing (`pre = 2^58.17`) | `58.44577` | `58.44577` | `+2.15486` |

---

## 8. Reproducible Organizer Component Cross-Checks (`cost_trust = no_attack_cost_inference`)

All three organizer-executed experiments live in a single pure Python 3.12 stdlib module `experiments/v3_rf1_r37.py` (`60,015 B <= 65,536 B`, zero external I/O, zero wall clock/OS RNG, 2x byte-identical stdout, `<= 16` numeric keys/trial, `< 9s` each). Per the HashSmash contract, they intentionally return `null` pairs on all trials and serve strictly as deterministic algebraic, `WordRAM256` kernel-count, and public-seed (`holdout_nonce = null`) reproducibility cross-checks — they do **not** certify full-scale attack cost, extrapolation, or i.i.d. success probability (`cost_trust = no_attack_cost_inference`):
- `gz37-v3-rf1-verify` (`2.41s`): Trials `0..10` verify the exact 37-round Table 5 collision replay (`dW[25..36] == 0`, `dState[24..36] == 0`), `STD25`/`STD24`, all 5 counted `WordRAM256` kernels (`Block-0 = 1.5894`, `hot_static = 44.512`, `RF1-256K = 7/61/62`, `cs_cube_exact = 272/463`, `step18_abort = 329`), the 80-digit Decimal ledger (`55.95657`), 32 fresh 37-round Standard-IV reconstructions, 17-region checked RAM (`1,047,552 B`), and live `L_cnt = 1` `Z_j` uniqueness.
- `gz37-v3-rf1-upper-q18` (`7.57s`): Trials `0..7` verify bit-exact C++/Python Pass-1 parity (`3/3` pairs, `2,393` entries), the real 14-corner Cube #1 + `GF2Key23` collapse (`56,320 -> 1,347 = 41.81x`, `245` clusters saved by `bit 0 ^ bit 19`, `0` invalid corners), and public-seed held-out `q_18` ranking (`~2.26x` ranked over unranked).
- `gz37-v3-rf1-tail` (`2.12s`): Trials `0..7` verify Table 5 schedule identities (`cnt8 = 4`, `Tier-1/Tier-2 tau`) and 8 disjoint-pool 4-stage real Table 5 SMC replicates.

---

## 9. Lineage and Honest Scope of Premises (`H1..H8`)

- **Provenance:** Direct transfer of our `RF1-256K + GF2Key23 + A15Cube14 + BitSliced-WordRAM256` architecture developed on `sha256-r38-exploratory` (upgrading our live R38 `#1` `5546ced4` and upstream `db83e3c5` / Goldzweig ePrint `2026/2913` Table 5), exploiting the exact mathematical identity that Table 5's differential terminates cleanly by round `24` (`dW[25..36] = 0`, `dState[24..36] = 0`) and is therefore natively valid for 37-round SHA-256 with zero extra Stage-0 search.
- **Honest Limitations:** The full online loop is verified via literal isolated and end-to-end kernel instrumentation in Python rather than a single monolithic compiled `WordRAM256` binary (`H4` covers the `32 KiB` code slot and static register traffic); organizer runs use `holdout_nonce = null`, return zero pairs, and provide `no_attack_cost_inference`; full-table audits (`Appendix A`) are participant-run; `H5` relies on SHA-256 pseudorandomness across distinct within-block keys; and `H7` relies on row-25/row-26 schedule factorization.

---

## Appendix A. Verbatim Participant Full-Table Audit Receipt (`master_audit_v3.json`, Not Organizer-Executed)

Single-shot deterministic C++17 audit binary (`master_audit_v3.cpp`, `g++ -O3 -std=c++17 -pthread`, 12 threads, wall time `131.03s`, zero retries, zero dropped seeds) auditing the locked `RF1-256K + GF2Key23 + A15Cube14` (`G = 14,336`, `N_cl = 239,616`) table across Stage-2 exact build, 100,000-entry held-out MC (`2^16` draws/entry), 4x-particle 64-rep contiguous-seed (`0..63`) selected-entry SMC, 500,000 live Standard-IV 38-round FIPS 180-4 blocks, and 200,000 live Standard-IV 37-round FIPS 180-4 blocks:

```json
{
  "arch": "RF1-256K + GF2Key23 + A15Cube14 + BitSliced-WordRAM256",
  "G_cubes": 14336, "total_valid_pairs": 151204, "N_cl": 239616, "bs_bits": 21, "rem_bits": 2, "gid_bits": 14, "var_mask_bits": 11, "peak_ram_bytes": 1047552,
  "K_live": 21916421, "K_all": 27368244, "p1_sum_qhat": 2450.026165, "bs_fill": 0.114258, "avg_cold_ops_tab": 447.8525, "max_cube_clusters": 1381, "vmask_bad": 0, "lookup_mism": 0,
  "heldout_n_samp": 100000, "heldout_log2_ncond": 16, "heldout_mean_q18": 1.11644440e-04, "heldout_p1_mean": 1.11559372e-04, "heldout_ho_over_p1": 1.000763,
  "heldout_sum_q18": 2446.8465, "heldout_se_sum_q18": 5.1300, "heldout_lcb999_iid": 2430.9936, "heldout_lcb999_cube": 2427.5795, "heldout_lcb999_a14": 2427.4970,
  "heldout_n_cubes": 14136, "heldout_n_a14": 5559, "selected_q19_given_18": 0.015763, "selected_q19_lcb999": 0.015313,
  "smc64_d19_pool": 4096, "smc64_q19_mean": 0.015566, "smc64_q19_lcb99": 0.015484,
  "smc64_qtail_gz32_mean": 2.71543965e-11, "smc64_qtail_gz32_se": 3.32598441e-13, "smc64_qtail_gz32_lcb99": 2.63604813e-11, "smc64_qtail_gz32_min": 2.24338084e-11, "smc64_qtail_gz32_log2": -35.10002,
  "r38_live_blocks": 500000, "r38_live_sols": 104667306, "r38_live_yield": 209.3346, "r38_live_bs_rate": 0.114285, "r38_live_cold_per_sol": 0.028584, "r38_live_avg_cold_ops": 447.8636,
  "r38_live_da17_hits": 667209, "r38_live_da17_expected": 666957.43, "r38_live_maj18_pass": 83123, "r38_live_step18_hits": 57, "r38_live_step18_expected": 59.63, "r38_live_step19_hits": 3,
  "r38_live_fips_ok": 667209, "r38_live_fips_bad": 0, "r38_live_ep_ge2_s18": 0, "r38_live_max_cold_blk": 162, "r38_live_max_da17_blk": 50, "r38_live_blk_gt_256_cold": 0, "r38_live_blk_gt_32_da17": 832,
  "r37_live_blocks": 200000, "r37_live_sols": 41995480, "r37_live_yield": 209.9774, "r37_live_bs_rate": 0.114173, "r37_live_cold_per_sol": 0.028509, "r37_live_avg_cold_ops": 447.8467,
  "r37_live_da17_hits": 266285, "r37_live_da17_expected": 267602.16, "r37_live_maj18_pass": 33404, "r37_live_step18_hits": 23, "r37_live_step18_expected": 23.92, "r37_live_step19_hits": 0,
  "r37_live_fips_ok": 266285, "r37_live_fips_bad": 0, "r37_live_ep_ge2_s18": 0, "r37_live_max_cold_blk": 153, "r37_live_max_da17_blk": 52, "r37_live_blk_gt_256_cold": 0, "r37_live_blk_gt_32_da17": 307, "wall_s": 131.03
}
```
