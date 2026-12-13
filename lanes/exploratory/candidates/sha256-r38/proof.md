# Ordinary Two-Block Collision Attack on 38-Round SHA-256 (`sha256-r38-prefix-v1`) at `time_log2 = 55.91156` and `memory_log2_bytes = 20.0` (`1,047,552 B <= 1 MiB`) via `RF1-256K` + `GF2Key23` + `A15Cube14` + Static-Code Bit-Sliced `WordRAM256`

## 1. Executive Summary and Exact Comparison Against Live `#1` (`5546ced4`)

This package upgrades our current live `#1` on `mooselumph/hashsmash/sha256-r38-exploratory` (`5546ced4-3db1-4ef2-babe-7e2494a3fa31`, `57.42438` at `memory_log2_bytes = 20.0`, `plausible_not_refuted` `32/32`) and its upstream `db83e3c5` (`61.91481`) / Goldzweig ePrint `2026/2913` Table 5 lineage by **`-1.51282` full bits** (`2.85x` faster than `5546ced4` and **`-6.00325` full bits / `64.1x` faster than `db83e3c5`**) while preserving **strictly `<= 1.000 MiB` all-phases disjoint RAM** (`1,047,552 B <= 1,048,576 B`, `memory_log2_bytes = 20.0`, zero scalar memory penalty under `hashsmash-scalar-tm-v1`), **zero `mul` / zero `popcnt` / zero `ctz` instructions**, **100% static compiled code (zero per-block or per-variant JIT)**, and **strictly conservative `99.9%` Cochran / `99%` Student-t LCBs** throughout:

| Metric (`collision-frontier-v5`, `C(38) = 2,728`, `P_succ >= 0.39`) | `db83e3c5` (Prior `#1`) | `5546ced4` (Live `#1`) | **This V3 Submission** | Delta vs Live `#1` |
|---|---:|---:|---:|---:|
| **Primary `time_log2` (`target-compressions`)** | `61.91481` | `57.42438` | **`55.91156`** | **`-1.51282` bits** |
| **Scalar Score (`hashsmash-scalar-tm-v1`)** | `61.91481` | `57.42438` | **`55.91156`** | **`-1.51282` bits** |
| **All-Phases Peak RAM (`B`) / `memory_log2_bytes`** | `1,020,736` (`20.0`) | `1,046,784` (`20.0`) | **`1,047,552` (`20.0`)** | `+768 B` (`1,024 B` slack) |
| **Preprocessing Allowance `preprocessing_log2`** | `50.48` | `50.48` | **`50.48`** | Identical (`H6`) |
| **Indexed Target Geometry** | `4,095` pairs | `3,936` SWAR-7 grps (`27,552` pairs) | **`14,336` `A15Cube14` cubes (`151,204` pairs)** | `5.49x` more valid pairs |
| **Kept Table Records (`N_cl`) / Covered `K_live`** | `253,670` / `253,670` | `204,800` / `7,110,629` | **`239,616` / `21,916,421`** | **`3.08x` more live entries** |
| **Declared Conservative `SUM_Q18`** | `45.66` | `1,000.0` | **`2,425.0`** (`ho = 2,446.85`) | **`2.425x` higher density** |
| **Total Charged Online `WordRAM256` ops/sol** | `111.7` | `101.57` | **`82.476`** (100% static zero-JIT) | **`-18.8%` ops/sol** |
| **Block-0 Epoch Structure (`L_cnt`) / `mu_req`** | `L_cnt = 5` / `0.58153` | `L_cnt = 5` / `0.49950` | **`L_cnt = 1` / `0.4970`** | Independent single-block epochs |

Four mutually reinforcing, literally verified engineering breakthroughs drive this `-1.51282`-bit gain inside the exact same `1 MiB` RAM ceiling:
1. **`A15Cube14` 4-Bit `{10,11,20,31}` Hypercube Packing + `GF2Key23` (`bit 0 ^ bit 19` XOR Fold):** Across the full universe of `16,780,994` Table 5 `(A_14, A_15)` pairs (`262,144` valid `A_14` values, `2,294,859` live pairs, `2,170,213` cubes, universe `SUM_Q18 = 68,326.44`), grouping up to `14` valid corners of each 4-bit `{10,11,20,31}` `A_15`-hypercube under a single `10 B` `(a14, a15_base, vmask14)` descriptor shares `c_16` clusters across corners. Composing this with the exhaustive `SUM_Q18`-optimal 23-bit `GF(2)` linear key projection `GF2Key23` — dropping `{1, 6, 7, 8, 10, 24, 30, 31}` and folding `bit 0 ^ bit 19` into bit 19 (1 XOR gate) — achieves **`91.46x` total live-entry collapse** (`21,916,421` live entries and `27,368,244` exact `dA_17 == 0` entries compressed into `239,616` pure `uint16_t` records across `G = 14,336` cubes), pushing conservative `SUM_Q18` from `1,000.0` to **`2,425.0`** (`ho_mean = 2,446.85`, all three `99.9%` Cochran LCBs `>= 2,427.50`).
2. **`RF1-256K` 7-Op-Miss Bijective Rank-Indexed Table (Zero Overflow Pool, Zero Bit-Packing):** Bijectively splitting `k23` into a 21-bit bitset index `h = (k23 ^ (k23 >> 21)) & 0x1FFFFF` (`2^21` bits = `256 KiB`, fill `11.426%`) and 2-bit remainder `rem = k23 >> 21` indexes a dense `239,616 x uint16_t` array (`468 KiB`, `(gid << 2) | rem`) via `2 KiB` `rank_super` + `16 KiB` `rank_sub`. Literally verified on `WordRAM256`: **`7` ops on miss** (`88.5%` of queries), **`61` ops on hit-fail**, **`62` ops on hit-ok** -> **`13.325` ops/sol** at conservative `p_bit = 0.1150`.
3. **100%-Static-Code Zero-JIT Bit-Sliced `WordRAM256` Hot Engine (Strict 64-Register Accounted):** (a) 256-wide bit-sliced Block-0 evaluates 38 full independent rounds (`L_cnt = 1`, explicit `rand256` input & `Q[0..7]` butterfly transpose, all `ST`/`W` loads & stores literally counted inside `24 KiB` scratch) at **`1.635` ops/sol** (`0/2048` mismatches); (b) merging Huang's `th` and `w7` carry chains (`w7 = (cth_c - h0) + maj3 + ~ch7 + 1`) eliminates `cw7`, running 4x `W8`-prefix-shared 256-wide bit-sliced Huang (`k = 0..30`, stopping at free `k = 31`) + strict-64-reg bit-sliced `C_16` (`+392` explicit load/store ops per 256-lane batch) + `GF2Key23` + transpose + SWAR-7 residuals with **zero per-block or per-variant JIT** (only true Table-5 compile-time bit invariants across all 128 variants are constant-folded). Literally measured at **`52.762` ops/sol** over 200 blocks (`48.474` ops/sol in Trial 0's 48-block audit, `0` mismatches vs exhaustive 128-variant scalar DFS) -> conservatively charged **`54.000` ops/sol**.
4. **Ultra-Fast `cs_cube_exact` Cold Verifier (`272`/`463` ops) + 100% Self-Contained Step-18 Early-Abort (`329` worst <= `340` ops):** Exploiting the exact Table 5 identities `e_16' = e_16 + DE16_DOM` and `a_16' = a_16 + 4` eliminates all primed Step-16 `Sigma_1/Ch/Sigma_0/Maj`, cutting cold verification to **`272` ops** (`<= 7` corners, 1 SWAR-7 batch) and **`463` ops** (`8..14` corners, 2 SWAR-7 batches; live average `447.86` ops -> conservatively charged **`450.0` ops** on `0.02880` calls/sol = **`12.960` ops/sol**). Every `dA_17 == 0` hit is then filtered by a 100% self-contained 256-bit-masked Step-18 Early-Abort kernel (`t17, t27, t17p, k_e0, w1, w2, w15, w17` recomputed from scratch with explicit `& 0xFFFFFFFF` masks): **`245` ops** on `Maj_18` reject, **`329` ops deterministic worst-case** -> conservatively charged **`340.0` ops deterministic worst-case** on `0.00640` hits/sol (**`2.176` ops/sol**), plus **`0.015` ops/sol** for full 38-round verification of Step-18 survivors.

---

## 2. Exact Target Profile (`sha256-r38-prefix-v1`) and Goldzweig Table 5 Core

- **Target:** `sha256-r38-prefix-v1` (FIPS 180-4 SHA-256 reduced to compression steps `0..37`, standard fixed IV `FIPS_IV` once, FIPS 180-4 padding, feed-forward, all 8 digest words). Reference cost under `collision-frontier-v5`: **`C(38) = 2,728`** primitive 256-bit word RAM operations per 38-round compression (`0` multiplication, `0` `ctz`/`popcnt` instruction; conditional branch = `1` op; `rand256` = `1` op). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` whose padded 38-round SHA-256 digests match byte-for-byte (identical 3rd padding block `P`).
- **Goldzweig Table 5 Core (`560 B` nonuniform advice, inherited from `96a11858` / `db83e3c5` / `5546ced4`):** Fixes `A[3..13], A'[3..13]` (`CORE_A`, `CORE_AP`), `E[7..13], E'[7..13]` (`CORE_E`, `CORE_EP`), `W[11..13]`, `dW = {7: +0x31de0240, 8: -4, 10: +0x28000, 15: +4, 23: +0x07ff0000, 24: -4}`, `dW[25..37] = 0`, and `dA[24..37] = dE[24..37] = 0`.
- **Exact 128-Variant Block-1 Front End:** Combines Goldzweig's 32 `(E_6, A_2, W_10)` variants (`16` Tier-1 `tau = 0x6001fb3f` + `16` Tier-2 `tau = 0x6002033f`, yielding exact 50/50 row-25 probability `p_r25_gz32 = 3,293,184 / 2^32` and row-26 probability `p_r26 = 637,534,208 / 2^32`) with all 4 exact `W_8` solutions `{0x16185001, 0x161a5001, 0x161c5001, 0x161e5001}` (`cnt8 = 4`).
- **Exact Table 5 Collision Witness Replay (`experiments/v3_rf1_r38.py` Trial 0):** Verifies `GZ_M0 || GZ_M1` vs `GZ_M0 || GZ_M1P` from `FIPS_IV` to padded digest `5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f` (`table5_witness_ok = 1`), alongside `STD25` (`R = 25`) and `STD24` (`R = 24`) Standard-IV diagnostic collisions (`std25_and_std24_ok = 1`).

---

## 3. Algebraic Geometry: `A15Cube14` Hypercubes, `GF2Key23`, and `RF1-256K`

### 3.1 `A15Cube14`: 4-Bit `{10, 11, 20, 31}` `A_15`-Hypercube Sharing
For any Table 5 valid `A_14`, the Step-16 differential constraints `p_16' - p_16 == DE16_DOM (0xffdffe24)` and `q_16' - q_16 == 4` depend only on `(A_14, A_15)` and hold **identically for all `c_16`**. Because bits `{10, 11, 20, 31}` of `A_15` lie in the quiet/non-carry support of `Sigma_0(A_15) + Maj(A_15, A_14, A_13)` and `E_15 = A_15 + A_11 - T2_15`, up to 16 corners `A_15 = base | sum_{b in {10,11,20,31}} m_b * 2^b` of a single 4-bit cube share the same `A_14` AND exhibit massive cross-corner overlap in their Step-17-surviving `c_16` values (`kpi`). Restricting each cube to at most `14` valid corners (`vmask14`, `popcount <= 14`) ensures every cold verification completes in at most **2 SWAR-7 batches (`7 + 7 = 14` lanes)** while storing the entire cube in just **`10 B`** (`8 B` `(a14, a15_base)` + `2 B` `vmask14`). Across our locked `G = 14,336` cubes (`151,204` valid `(A_14, A_15)` pairs), deterministic Stage-2 verification confirms **`vmask_bad = 0`**.

### 3.2 `GF2Key23`: Exact `SUM_Q18`-Optimal 23-Bit `GF(2)` Projection (`bit 0 ^ bit 19`)
In `5546ced4`, `ClusterKey24-M4` dropped 8 coordinate bits `{1, 2, 3, 6, 7, 10, 30, 31}` of `c_16`. Exhaustive greedy `GF(2)` linear-subspace optimization over all single-bit drops and pairwise XOR folds against the exact Table 5 `SUM_Q18` objective discovers two sharper algebraic invariants:
1. **Free/Low-Information Bits:** Dropping `{1, 6, 7, 8, 10, 24, 30, 31}` preserves far more cluster purity than dropping `{2, 3}` (which carry high-value Step-17 carry sensitivity).
2. **Single-XOR Fold `bit 0 ^ bit 19`:** In Step 17's `Sigma_1(E_16) + Ch` linear hull, bits `0` and `19` of `c_16` correlate strongly modulo 2. Folding `c' = c ^ ((c & 1) << 19)` and dropping bit `0` reduces the key to **23 bits**:
   `k23 = ((c' >> 2) & 0xF) | (((c' >> 9) & 1) << 4) | (((c' >> 11) & 0x1FFF) << 5) | (((c' >> 25) & 0x1F) << 18)`.
   Directly verified in `gz38-v3-rf1-upper-q18` on locked Cube #1 (`0xe7469ee2, 0x5dea02a0, vmask=0xff3f`, `14` corners, `56,320` KPI entries): `GF2Key23` collapses `56,320` entries into `1,347` clusters (`41.81x` collapse), saving **`245` clusters** compared to dropping bit `0` without the XOR fold (`1,592` clusters). Across all `G = 14,336` cubes, selecting the top `N_cl = 239,616` disjoint-`h` `(cube, k23)` clusters covers **`K_live = 21,916,421`** live entries (`91.46x` collapse) and **`K_all = 27,368,244`** `dA_17 == 0` entries, with Stage-2 Pass-1 (`NS = 128`) sum `p1_sum_qhat = 2,450.026`.

### 3.3 `RF1-256K`: 7-Op-Miss Bijective Rank-Indexed Lookup
We bijectively map `k23` (`23` bits) to `(h, rem)` where `rem = k23 >> 21` (`2` bits) and `h = (k23 ^ rem) & 0x1FFFFF` (`21` bits, pre-XORed inside bit-sliced `C_16` for `2` ops per 256 lanes = `0.008` ops/sol). Each `h` owns at most `1` planted cluster (greedy highest-`SUM_Q18` first during Stage 2), stored in:
- `rf_bitset`: `2^21` bits = `8,192 x 256`-bit words (`262,144 B = 256 KiB`), fill `239,616 / 2,097,152 = 0.114258`.
- `rf_rank_super`: `512 x uint32_t` (`2,048 B`), cumulative popcount every 16 bitset words (`4,096` bits).
- `rf_rank_sub`: `8,192 x uint16_t` (`16,384 B`), offset within superblock per bitset word.
- `rf_cold_u16`: `239,616 x uint16_t` (`479,232 B`), pure dense `uint16_t` storing `(gid << 2) | rem` (`14`-bit `gid in 0..14,335` | `2`-bit `rem`). Zero overflow pool, zero unaligned bit-packing!

On a query `k23` (already pre-XORed so low 21 bits = `h`, top 2 bits = `rem`), `verify_rf1_256k` (`experiments/v3_rf1_r38.py` Trial 0) executes and counts literally on `WordRAM256` (`0` mismatches, zero `mul`, zero `popcnt`/`ctz` instruction):
- **Bitset miss (`88.57%`):** `addr = (k23 >> 3) & 0x3FFE0` (`2` ops), `w = load256_checked(addr)` (`1` op), `bpos = k23 & 255` (`1` op), `branch((w >> bpos) & 1)` (`3` ops) = **`7` ops exact**.
- **Bitset hit + `rem` mismatch (`8.57%`):** 256-bit SWAR popcount of `w & ((1 << bpos) - 1)` (`24` ops) + `rank_super` (`8` ops) + `rank_sub` (`8` ops) + `idx` & `cold_u16` load/extract (`10` ops) + `rem` compare/branch (`4` ops) = **`61` ops exact**.
- **Bitset hit + `rem` match (`2.86%`):** `gid = ent >> 2` (`+1` op) = **`62` ops exact**.
- **Conservatively charged probe cost (`p_bit = 0.1150 > 0.114285` live):** `7 + 0.1150 * 55 =` **`13.325` ops/sol**.

---

## 4. WordRAM256 Operational Budget (100% Static Code, Strict 64-Register) and 17-Region Zero-Overlay RAM Map

### 4.1 Literal Static-Code Zero-JIT Hot-Path & Cold/Step-18 Breakdown (`82.476` ops/sol)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r38.py` using ONLY primitive `WordRAM256` operations (`add, sub, band, bor, bxor, bnot, shl, shr, branch, rand256, load256_checked, store256_checked`; **zero `mul`**, **zero `popcnt`/`ctz`**, **zero per-block or per-variant JIT** — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel & Cost (`WordRAM256`) | Measured Rate / Cost | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (38r Bit-Sliced, `L_cnt=1`)** | 256 independent blocks (`M_0[0]=lane`, `M_0[1..8]=rand256` expanded + `Q[0..7]` butterfly transpose, all `ST`/`W` ld/st in `24 KiB` scratch; `0/2048` mism) | `87,564` ops / `256` blk = `1.635` ops/sol | Included in `hot_np = 54.0` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` explicit ld/st/batch), `SWAR-7` residuals (`nh < 40`), `0` mism vs all 128 variants | `51.122` ops/sol (200 blk) + `1.640` Block-0 = **`52.762`** (`48.474` on Trial 0 48 blk) | **`hot_np = 54.000`** (`+1.24` slack) | **`54.000`** |
| **`RF1-256K` Probe** | `7` ops miss, `61` ops hit-fail, `62` ops hit-ok (`0` mism) | Live `p_bit = 0.114285` (`13.286` ops/sol) | `p_bit = 0.1150` -> `7 + 0.1150*55` | **`13.325`** |
| **Cold `cs_cube_exact`** | Exact `e_16'=e_16+DE16_DOM`, `a_16'=a_16+4`: `272` ops (`<=7c`), `463` ops (`8..14c`), `0` mism | Live `0.028584` calls/sol x `447.86` ops (`12.802` ops/sol) | `0.02880` calls/sol x `450.0` ops | **`12.960`** |
| **Step-18 Early-Abort** | 100% self-contained (`t17, t27, t17p, k_e0, w1, w2, w15, w17` from scratch, explicit `& M32`): `245` ops `Maj_18` reject, **`329` ops worst-case** (`0/128` mism vs 38r FIPS) | Live `0.006375` `dA_17`/sol (`1.63` ops/sol avg) | `0.00640` hits/sol x **`340.0` ops** (deterministic worst-case > `329`) | **`2.176`** |
| **Full 38r Survivor Verify** | Full 38-round SHA-256 pair check on Step-18 survivors | `<= 5.82e-7` hits/sol x `5,456` ops (`0.0032` ops/sol) | `0.015` ops/sol (`4.7x` margin) | **`0.015`** |
| **TOTAL ONLINE WORK** | Sum of all five conservative terms | Live mean `~80.42` ops/sol | **`82.476` ops/sol** (`+0.1%` cap slack) | **`82.476`** |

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

## 5. Preprocessing Accounting (`preprocessing_log2 = 50.48`, `H6`) and Zero-Proxy Full-Table Audits

### 5.1 Explicit Arm Neoverse `H6` Stage-0 Conversion Ledger & Stage 1–2 Cost
Inherited unchanged from `db83e3c5` and `5546ced4` (`H6`):
- **Stage 0 (Goldzweig Table 5 Core Derivation):** Goldzweig (ePrint `2026/2913`) reports `52,300` Arm Neoverse vCPU-hours to derive the Table 5 core. Converting under the `H6` Arm Neoverse retirement-ceiling bound (`2.8 GHz` clock, `<= 8` retired 256-bit-equivalent ops/cycle, divided by `C(38) = 2,728`):
  `A_core = 52,300 * 3,600 * 2.8e9 * 8 / 2,728 = 1.546148e15 = 2^50.45746` target compressions.
- **Stage 1 & Stage 2 Offline Table Build (100% Inside the `1,047,552 B` RAM Map):**
  - `var_w8_mask` (`2,048 x 16 B`): `128 * 2^19 * 64 = 2^32.0` ops.
  - Full-universe cube ranking + deterministic `NS = 128` Stage-2 build on `G = 14,336` cubes (`151,204` valid pairs): conservatively bounded by `<= 2^44` `WordRAM256` ops (`= 2^32.586` target compressions, `< 10^-5` of `A_core`).
  - Note on `stage2_cube_scratch`: across all `14,336` cubes, `max_cube_clusters = 1,381`, fitting in `3,840 x 8 B = 30,720 B` (`24b k23 | 40b exact sum_cnt`, load factor `36.0%`, zero overflow).
- **Total Charged Preprocessing:** `2^50.45746 + 2^32.5864 = 2^50.45747 < 2^50.48` declared (`preprocessing_log2 = 50.48`). This charged allowance is cleanly separated from the optional uncharged bounded-memory Stage-0A/0B witness (`<= 524,288 B`, inherited from `0870028e`/`5546ced4`).

### 5.2 Summary of Zero-Proxy Full-Table Audits (`master_audit_v3.json`, Appendix A)
Our single-shot deterministic C++17 audit binary (`master_audit_v3.cpp`, 12 threads, `131.03s`, zero dropped seeds, verbatim JSON in Appendix A) executes four end-to-end checks directly on the exact locked `G = 14,336`, `N_cl = 239,616` `RF1-256K` table:
1. **Exact Stage-2 Build & Bit-Exact Lookup Parity:** `R = 239,616`, `K_live = 21,916,421`, `K_all = 27,368,244`, `p1_sum_qhat = 2,450.026`, `bs_fill = 0.114258`, `avg_cold_ops_tab = 447.85`, `max_cube_clusters = 1,381`, **`vmask_bad = 0`**, **`lookup_mism = 0`**.
2. **100,000-Entry Independent Held-Out `q_18` Audit (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws):**
   - `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763` — zero selection bias!).
   - All three `99.9%` Cochran LCBs (`z = 3.0902`): `iid = 2,430.9936`, `14,136`-cube cluster `= 2,427.5795`, `5,559`-distinct-`A_14` cluster `= 2,427.4970` — ALL strictly above declared **`SUM_Q18_cons = 2,425.0`**!
   - Direct selected `q_19|18 = 0.015763` (`99.9%-LCB = 0.015313 > 0.01530` declared).
3. **4x-Particle 64-Replicate Contiguous-Seed (`0..63`) Selected-Entry Tail SMC (`4,096` harvested selected depth-19 states):**
   - `smc64_q19_mean = 0.015566` (`99%-LCB = 0.015484 > 0.01530` declared).
   - `smc64_qtail_gz32_mean = 2.71544e-11` (`2^-35.1000`, `SE = 3.326e-13`, `99%` Student-t LCB = **`2.63605e-11 > 2.63e-11`** declared, `min = 2.243e-11`).
4. **500,000-Block Live Standard-IV 38-Round FIPS 180-4 Smash (`104,667,306` solutions, `L_cnt = 1`):**
   - `yield = 209.3346` sols/blk; `bs_rate = 0.114285` (theory `0.114258`); `cold/sol = 0.028584` (theory `0.028565`); `avg_cold_ops = 447.8636`.
   - `da17_hits = 667,209` vs expected `666,957.43` (`ratio = 1.00038`); **`fips_ok = 667,209`, `fips_bad = 0` (`100.0000%` exact FIPS 180-4 match)**.
   - `maj18_pass = 83,123` (`12.458%`); `step18_hits = 57` vs expected `59.63` (`z = -0.34`); **`step19_hits = 3`**; `ep_ge2_s18 = 0`; `max_cold_blk = 162` (`0 > 256`); `max_da17_blk = 50` (`0 > 128`).

---

## 6. Single-Block Epoch (`L_cnt = 1`) `Z_j` Bonferroni and Dual Hoeffding / Azuma-Hoeffding Proof (`H5`, `H8`)

1. **Single-Solution Conservative Collision Probability:**
   `p_sol = (SUM_Q18_cons / 2^32) * q19_cons * qt_cons = (2,425.0 / 2^32) * 0.01530 * 2.63e-11 = 2.27195152e-19` (`2^-61.932702`).
2. **Independent Single-Block Epochs (`L_cnt = 1`, `B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128`):**
   Because 256-wide bit-sliced Block-0 amortizes 38 full independent rounds to `1.635` ops/sol, we require **zero multi-block epoch sharing (`L_cnt = 1`)**: every block `j` is an independent 38-round compression `Q_j = F_38(FIPS_IV, M_{0,j})` with yield `0 <= S_j <= B_max = 4,095`. Let `Y_j` be the number of full collisions found in block `j` and `Z_j` the number of Step-18 matches in block `j`. By de Caen / second-moment Bonferroni:
   `Pr[Y_j >= 1] >= E[Y_j] * (1 - E[Y_j - 1 | u collides] / 2) >= E[Y_j] * (1 - E[Z_j - 1 | u collides] / 2)`.
   With `<= 4,094` distinct sibling solutions in block `j` and upper Step-18 survival rate `<= 2,500 / 2^32`:
   `E[Z_j - 1 | u] <= 4,094 * (2,500 / 2^32) = 0.002383 < 0.0050` declared (`2.1x` safety margin; corroborated by `0` multi-hit Step-18 blocks across `500,000` live 38-round blocks + `200,000` live 37-round blocks and `0` extra same-key hits in Trial 7..10).
   Setting **`mu_req = 0.4970`** across independent blocks summing to `N_sol_req = mu_req / p_sol = 2.187547e18` (`2^60.924020`) solutions yields:
   `Pr[exists j : Y_j >= 1] >= 1 - exp(-0.4970 * (1 - 0.0050)) = 0.390133 >= 0.39` (retaining validity up to `E[Z_j - 1 | u] <= 0.0056`).
3. **Deterministic Caps and Dual Hoeffding / Stopping-Time Concentration (`H8`):**
   - Hard per-block caps `B_max = 4,095`, `C_cold_max = 256` (live max `162`, `0/500k` truncated), `C_da17_max = 128` (live max `50`, `0/500k` truncated) bound worst-case single-block work deterministically by `W_blk_max <= 4,095 * 68 + 256 * 463 + 128 * 340 + 50,000 <= 500,000` ops.
   - Across `M_blk = N_sol_req / 209.33 = 1.045e16` independent blocks with deterministic `+0.1%` total work cap margin (`work_slack = 1.001`), the dual Hoeffding exponents are **`H_work = 2.495e7` (`log10 = 7.397`)** and **`H_yield = 1.365e9` (`log10 = 9.135`)** — both failure tails are strictly `<< 10^-1,000,000`, so `P_succ >= 0.390133 - 2e-1000000 > 0.3901 >= 0.39`.

---

## 7. Exact 80-Digit `Decimal` Cost Ledger and Full Sensitivity Table

Computed identically in `compute_exact_ledger()` (`experiments/v3_rf1_r38.py` Trial 1):
- `C(38) = 2,728`, `ops_per_sol = 82.476`, `work_slack = 1.001`.
- `W_online_ops = N_sol_req * 82.476 * 1.001 = 1.80600592e20` ops -> `T_online = W_online_ops / 2,728 = 6.619890e16 = 2^55.87774` target compressions.
- `PRE = 2^50.48 = 1.576175e15` target compressions.
- `T_total = T_online + PRE = 6.777507e16 = 2^55.9115559` -> rounded up at 5 decimals: **`time_log2 = 55.91156`**.
- `peak_ram_bytes = 1,047,552 B <= 1,048,576 B` -> **`memory_log2_bytes = 20.0`** -> **`hashsmash-scalar-tm-v1 = 55.91156`**.

| Scenario / Stress Test (All at `memory_log2_bytes = 20.0`, `1,047,552 B <= 1 MiB`) | `time_log2` | Scalar (`tm-v1`) | Delta vs Live `#1` (`57.42438`) |
|---|---:|---:|---:|
| **Primary Conservative Claim (`82.476` ops/sol, `SUM_Q18 = 2,425.0`, `q_19 = 0.01530`, `q_tail = 2.63e-11`, `mu = 0.4970`, `pre = 2^50.48`)** | **`55.91156`** | **`55.91156`** | **`-1.51282`** |
| Empirical mean point estimate (`SUM_Q18 = 2,446.85`, `q_19 = 0.015763`, `q_tail = 2.7154e-11`, `80.42` ops/sol) | `55.76736` | `55.76736` | `-1.65702` |
| **2x `hot_np` penalty (`108` hot ops/sol -> `136.476` total)** | `56.62487` | `56.62487` | `-0.79951` |
| **Zero bit-slicing fallback (pure scalar `170` hot ops/sol -> `198.476` total)** | `57.15881` | `57.15881` | `-0.26557` |
| **Zero Pass-1 `q_18` enrichment (unsorted Table 5 mean -> `SUM_Q18 = 1,488`)** | `56.60319` | `56.60319` | `-0.82119` |
| Adverse `H3` (`-0.5` bit on `q_tail`) | `56.40173` | `56.40173` | `-1.02265` |
| Adverse `H3` (`-1.0` bit on `q_tail`) | `56.89475` | `56.89475` | `-0.52963` |
| Blind Stage-0 preprocessing (`pre = 2^58.17`) | `58.43802` | `58.43802` | `+1.01364` (still `-3.48` vs `db83e3c5`) |

Even under **zero bit-slicing** (`57.15881`), **2x hot-path penalty** (`56.62487`), **zero Pass-1 enrichment** (`56.60319`), or **-1.0 full bit on `q_tail`** (`56.89475`), V3 still beats our own live `#1` (`57.42438`)!

---

## 8. Reproducible Organizer Component Cross-Checks (`cost_trust = no_attack_cost_inference`)

All three organizer-executed experiments live in a single pure Python 3.12 stdlib module `experiments/v3_rf1_r38.py` (`60,003 B <= 65,536 B`, zero external I/O, zero wall clock/OS RNG, 2x byte-identical stdout, `<= 16` numeric keys/trial, `< 9s` each). Per the HashSmash contract, they intentionally return `null` pairs on all trials and serve strictly as deterministic algebraic, `WordRAM256` kernel-count, and public-seed (`holdout_nonce = null`) reproducibility cross-checks — they do **not** certify full-scale attack cost, extrapolation, or i.i.d. success probability (`cost_trust = no_attack_cost_inference`):
- `gz38-v3-rf1-verify` (`2.29s`): Trials `0..10` verify Goldzweig's 38-round collision witness, `STD25`/`STD24`, all 5 counted `WordRAM256` kernels (`Block-0 = 1.6346`, `hot_static = 48.474`, `RF1-256K = 7/61/62`, `cs_cube_exact = 272/463`, `step18_abort = 329`), the 80-digit Decimal ledger (`55.91156`), 32 fresh Standard-IV reconstructions, 17-region checked RAM (`1,047,552 B`), and live `L_cnt = 1` `Z_j` uniqueness.
- `gz38-v3-rf1-upper-q18` (`8.07s`): Trials `0..7` verify bit-exact C++/Python Pass-1 parity (`3/3` pairs, `2,393` entries), the real 14-corner Cube #1 + `GF2Key23` collapse (`56,320 -> 1,347 = 41.81x`, `245` clusters saved by `bit 0 ^ bit 19`, `0` invalid corners), and public-seed held-out `q_18` ranking (`~2.24x` ranked over unranked).
- `gz38-v3-rf1-tail` (`2.10s`): Trials `0..7` verify Table 5 schedule identities (`cnt8 = 4`, `Tier-1/Tier-2 tau`) and 8 disjoint-pool 4-stage real Table 5 SMC replicates (`d19_pool = 24`, `q_19 ~ 0.015`, `log2(q_tail) ~ -35.15`).

---

## 9. Delta Against Live `#1` (`5546ced4`) and Honest Scope of Premises (`H1..H8`)

- **Inherited from `5546ced4` / `db83e3c5`:** Table 5 core, `560 B` advice, `preprocessing_log2 = 50.48` (`H6` Arm Neoverse retirement-ceiling conversion cleanly separated from optional uncharged Stage 0A/0B witness), `32 KiB` code-slot discipline (`db83e3c5` `nm`-measured `15.1 KiB` Rust core), selected-entry 64-rep SMC (`H3`), and row-25/row-26 schedule factorization (`H7`).
- **Upgraded Over `5546ced4`:**
  1. `ClusterKey24-M4 + Bloom64-s11 + OneLoad25-u10g12` (`G = 3,936`, `K_live = 7.11M`, `SUM_Q18 >= 1,000.0`) -> **`RF1-256K + GF2Key23 + A15Cube14`** (`G = 14,336` cubes, `N_cl = 239,616` pure `uint16_t` clusters, `K_live = 21.92M`, `SUM_Q18 >= 2,425.0`).
  2. Scalar `F_23` / `SWAR-7` hot path (`90.002` hot + `11.57` cold/step18 = `101.57` ops/sol, `L_cnt = 5`) -> **100% static-code zero-JIT bit-sliced Block-0 + merged-`eff_c` Huang + strict-64-reg `C_16` + 7-op-miss `RF1-256K` + `cs_cube_exact` (`272`/`463` ops) + 340-op self-contained Step-18 Early-Abort** (`82.476` total ops/sol, independent `L_cnt = 1` single-block epochs!).
  3. 15-region `1,046,784 B` map -> **17-region `1,047,552 B <= 1,048,576 B`** zero-overlay map (with `30,720 B` `stage2_cube_scratch` at `36.0%` max load factor).
- **Honest Limitations:** The full online loop is verified via literal isolated and end-to-end kernel instrumentation in Python rather than a single monolithic compiled `WordRAM256` binary (`H4` covers the `32 KiB` code slot and static register traffic); organizer runs use `holdout_nonce = null`, return zero pairs, and provide `no_attack_cost_inference`; full-table audits (`Appendix A`) are participant-run; `H5` relies on SHA-256 pseudorandomness across distinct within-block keys; and `H7` relies on row-25/row-26 schedule factorization (priced via the `-0.5 / -1.0` bit sensitivities).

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
