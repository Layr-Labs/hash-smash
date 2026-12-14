# Self-Contained Ordinary Two-Block Collision Attack on 38-Round SHA-256 (`sha256-r38-prefix-v1`) at `time_log2 = 55.56069` and `memory_log2_bytes = 20.6102` (`1,600,512 B`) via `RF1-256K` + `GF2Key23` + `A15Cube14` + Static-Code Bit-Sliced `WordRAM256` (Unfactored Real-Schedule Tail SMC)

## 1. Executive Summary, Exact Target, and Attribution

- **Target Profile:** `sha256-r38-prefix-v1` (ordinary two-block collision on FIPS 180-4 SHA-256 reduced to compression steps `0..37` on every 512-bit block, standard fixed `FIPS_IV` once, 32-bit modular Davies-Meyer feed-forward, standard 3rd-block FIPS 180-4 padding, all 8 digest words). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` (`M_1 != M_1'`) with identical padded `38`-round digests.
- **Lane & State:** `exploratory`, `submission_state = "ready"`.
- **Headline Resource Vector (`collision-frontier-v5`, `C(38) = 2728` primitive 256-bit word RAM ops/compression, `0 mul`, `0 popcnt/ctz` instruction):**
  - **`time_log2` = `55.56069`** target compressions (`T_online = 2^55.51742`, `T_pre = 2^50.48`, `T_total = T_online + T_pre = 2^55.56068997`).
  - **`memory_log2_bytes` = `20.6102`** (all-phases sequential peak architectural RAM = **`1,600,512 B`** (`1.5263 MiB`), raw `log2 = 20.610102`, `0 B` slack against the declared peak, `19` exact disjoint 32-byte-aligned checked regions with zero overlay across Stages 0, 1, 2, and 3; Stage 0 core SAT/DFS executes inside `<= 524,288 B` static RAM).
  - **`preprocessing_log2` = `50.48`** (`A_core = 2^50.45746` + `A_dev = 2^43.0` + `A_table = 2^42.0` `<= 2^50.48`).
  - **`success_probability` = `0.39`** (`P_succ >= 1 - exp(-0.49564 * 0.9976 * 0.9997) - 10^-1,000,000 = 0.390004 >= 0.39`).
  - **`nonuniform_advice_log2_bytes` = `9.13`** (`560 B <= 2^9.13 B`; every secondary constant is verified in Trial 6 as deterministically derived from these `560 B`, `core_derivation_ok = 1`).
  - **Scalar Projection (`hashsmash-scalar-tm-v1`):** **`56.17089`** (`55.56069` plus the `0.6102` memory term at `memory_log2_bytes = 20.6102`).
- **Attribution & Lineage:** Builds on Omer Goldzweig's published Table 5 differential core (`ePrint 2026/2913`, `96a11858`), Junhong Huang's Block-1 re-solving (`ePrint 2026/2991`), and our prior exploratory `WordRAM256` / `ClusterKey24` lineage (`db83e3c5`, `5546ced4`). This filing is a credited derivative of `90212011-91cd-4b00-a518-5008da6976e7` (`time_log2 = 55.56172`, direct base; built on `ba410461-faee-41ed-86ab-305d642d9fb9` at `55.57898`, built on `f83df1fa-1a36-400c-92a2-5662bb3157f4` at `55.59041`, built on `04425b24-79ba-4906-a30d-6c5b92e506d1` at `55.59204`, built on `979a08f1-dd09-4f24-ad1b-4b1c147e2592` at `55.62968`, built on `9d8279a9-5ba5-493e-954b-dfac8e76a4d1` at `55.67698`, built on `4212eef4-ffd9-4fb1-abd5-ed012b67165f` at `55.67865`, built on `2f06eba5-9852-4b58-a564-14d034b3b4b9` at `55.68126`, built on `1d872830-62de-457a-8972-f01784f7b2f8` at `55.68508`, built on `f4aaa9a3-8ac2-405d-92d8-b78db3353c30` at `55.70624`, built on `50a02cce-1c2f-477f-af33-bd0b13274387` at `55.71734`, constants-only on `215d3ee1-2a3d-47a3-8b4a-cdf49c90309c` at `55.71871`; building on online call-rate bound alignment `de93cc55-c305-4220-864a-21bb97a4edb2` at `55.75608` and prior `0bb1a1ac-c0ef-4bd2-a805-019216862448` / `ae6660ba-1c20-4652-bdd4-e56d234de007` at `55.79520`; derived via `fcc55daa-7fe7-4a32-a6a3-9ca6480d04ed` at `55.81697`, `353884e8-979d-45ad-904b-7e67ef04fbc9` at `55.81926`, `841bab77-0c85-4a62-85a8-b67e45cee28b` at `55.82210`, `5f1b4219-1a03-41ec-aac9-f76b2afb1fe2` at `55.83253`, `9d3b9982-0859-41aa-bd89-7c4cc2799518` at `55.83374`, `ca2f9ff2-45d3-4ef5-b99c-05463b233866` at `55.83519`, `75b32fea-1c3c-4892-bb19-7e2e1b5de2b5` at `55.85496`, `7aae0205-aec0-42f8-8872-1d402c21af05` at `55.88176` and `519f2705-1151-400d-93fc-ed25e34c444a` at `55.92232`), with `RF1-256K` aligned 26-bit key layout and strict pointwise batch cuts applied (Section 23). The track's `baseline_improved` field names `sha256-r38-nominal-v2` (a nominal-reference-only placeholder at `2^128`, not a qualified baseline or proved implementation score); all resource claims below are evaluated directly on their own merits.

Four synergistic, literally verified components drive this attack inside `<= 1.5029 MiB` RAM with **zero row-25/row-26 factorization assumption**:
1. **`A15Cube14` 4-Bit `{10,11,20,31}` Hypercube Packing + `GF2Key23` (`bit 0 ^ bit 19` XOR Fold):** Groups up to `14` valid corners of each 4-bit `{10,11,20,31}` `A_15`-hypercube under one `10 B` descriptor and projects `c_16` via a 1-XOR-gate 23-bit `GF(2)` linear map (`GF2Key23`), achieving **`91.46x` live-entry collapse** (`K_live = 21,916,421` live entries and `K_all = 27,368,244` exact `dA_17 == 0` entries covered by `N_cl = 239,616` pure `uint16_t` records across `G = 14,336` cubes / `151,204` valid pairs, conservative `SUM_Q18 = 2,427.4970` = the lowest of the three `99.9%` Cochran LCBs).
2. **`RF1-256K` 6-Op-Miss Aligned 26-Bit Rank-Indexed Table (Exact 256-Slab Bounded-RAM Build):** Bijectively packs `k23` into aligned 26-bit `[rem(2)@0..1 | 0(3)@2..4 | widx(13)@5..17 | bidx(8)@18..25]` over `256 KiB` bitset (fill `11.426%`), `32 KiB` `u32` `rf_rank_u32`, and `468 KiB` `239,616 x uint16_t` (`6` ops miss, `46` hit-fail, `48` hit-ok -> `10.804044` ops/sol at `p_bit = 0.114382`), constructed strictly inside the declared `1,600,512 B` layout via a deterministic 256-slab streaming builder (Section 3.3 & Section 23).
3. **100%-Static-Code Zero-JIT Bit-Sliced `WordRAM256` Engine + `cs_cube_exact` + Self-Contained Step-18 Early-Abort:** 256-wide bit-sliced `38`-round Block-0 (`L_cnt = 1`, `256` independent uniform 256-bit first blocks via `256` `rand256` calls, `1.4542` ops/sol) + merged-`eff_c` 4x-`W8`-shared Huang + strict-64-reg `C_16` (`+392` explicit ld/st/batch (upper bound), `34.037` ops/sol in Trial 0, `52.762` over 200 blocks and `52.353` over 3,744,000 blocks (Appendix C) minus `>= 2.1317` (Sec. 19), `>= 5.2488` over `k = 0..6` (Secs. 21..29), and `>= 29/224 = 0.1295` batch cut -> charged `45.250` + `0.375` `p18_buf[64]` ring St/Ld/ptr = **`45.625`** ops/sol) + unrolled `cs_cube_exact` (`238`/`373` ops -> `10.680855` ops/sol) + self-contained Step-18 early-abort & `m7` hit extraction (`162 + 26 = 188` worst-case -> `1.203012` ops/sol) + full verify (`0.015` ops/sol) + variant-row fetch and nibble scan (`0.496824` ops/sol, Section 32) + executed audit rows (`+1.599234`) - table-driven enumeration credits (`-2.365768`, Section 33) + executed `p18` deposit (`+0.224066`) - per-hit mask levers (`-1.057707`, Section 34) - `W3` kernel cleanup (`-0.049257`, Section 35) = **`67.175303` ops/sol**.
4. **Exact `(Q[1..7]) <-> (W[6..0])` Measure-Preserving Bijection & Unfactored Real-Schedule 4-Stage SMC (Zero `H7` Row-25/26 Factorization Assumed):** Proves that conditioned on any Step-18-surviving tuple, `(Q[4], Q[3], Q[2], Q[1])` maps 1-to-1 bijectively onto `(W[3], W[4], W[5], W[6])`, enabling direct unfactored 4-stage real-schedule SMC through actual `W[18..26]` and Steps `18..37` from an **exact unbiased `q_18(e)`-weighted Step-18 survivor pool** (1-draw rejection sampling, zero cap bias). Across `64,823,499` depth-22 survivors (`64` contiguous seeds `0..63`, Appendix B), we directly observe **`7,414` bit-for-bit verified full `38`-round collisions (`full_bad = 0`)**, giving direct unfactored `q_tail_real = 2.79787e-11` with **`99%` Student-t LCB = `2.68622e-11`, declared at that bound** (eliminating any untested row-25/26 independence assumption or pool-weighting approximation).

---

## 2. Exact `560 B` Table 5 Core Advice, Deterministic Derivation of All Constants, and Preprocessing Ledger (`H6`)

### 2.1 Complete Byte-Level Nonuniform Advice Inventory (`560 B <= 2^9.13 B`)
Every constant below is carried explicitly inside `experiments/v3_rf1_r38.py` and verified in Trial 0 and Trial 6 (`core_derivation_ok = 1`). No other target-specific data is supplied as nonuniform advice:
- `CORE_A[3..13]` (`11 x 4 = 44 B`): `(0x3baa4a73, 0xef43ece6, 0xac72c958, 0xb1b7ffd2, 0x3d429e3b, 0x93dbdd23, 0x88f2acf8, 0x959ea855, 0x9871db5e, 0x6a30e20f, 0xdad82f20)`
- `CORE_AP[7..13]` (`7 x 4 = 28 B`; `A'[3..6] = A[3..6]`): `(0x6f20a07b, 0xe33142fb, 0x2aa7318e, 0xd935a3b4, 0x9991eb9f, 0x63b1f047, 0xd2793d21)`
- `CORE_E[7..13]` (`7 x 4 = 28 B`): `(0x3e71c24f, 0x90bb4940, 0x20f2af44, 0x1e38fd64, 0xe66f7c72, 0xa994479e, 0xc21a9d0d)`
- `CORE_EP[7..13]` (`7 x 4 = 28 B`): `(0x704fc48f, 0xcaaf89e0, 0xc9cf7133, 0x85ade09b, 0x2017f638, 0xaff6c796, 0x86580f08)`
- Modular message differences (`4 x 4 = 16 B`): `dW_7 = 0x31de0240`, `dW_8 = -4`, `dW_10 = 0x00028000`, `dW_15 = +4` (inducing `dW_23 = +0x07ff0000 = -A_DIFF`, `dW_24 = -4`, `dW[25..37] = 0`, `dState[24..37] = 0`).
- Dominant Step-14/16/17 differentials + cube coordinate spec (`5 x 4 = 20 B`): `DE14 = 0xfffdf000`, `DE16_DOM = 0xffdffe24`, `DE17_DOM = 0xf77ffe00`, `A_DIFF = 0xf8010000`, `CBITS = (10, 11, 20, 31)` + `GF2Key23` bit-mask spec (`4 B`).
- `32`-variant `(E_6, A_2, W_10)` base (`3 x 4 = 12 B`, or expanded `32 x 12 = 384 B` matching Goldzweig's `560 B` accounting): `(0x19ccdf02, 0xc2745b13, 0x8e7ed88f)` + `W_8` (`16 B`), `W[11..13]` (`12 B`), `V_7/F_7` (`16 B`), and deterministic Pass-1 `xorshift64` seed `0x517CC1B727220A95` (`8 B`). **Total explicit inventory: `<= 560 B` (`2^9.1293 B <= 2^9.13 B`).**

### 2.2 Proof That Every Secondary Constant Is Deterministically Derived From the Core (`core_derivation_ok = 1`)
Verified live in `experiments/v3_rf1_r38.py` Trial 6 (`_derive_core_constants_ok()`):
1. **`W[11..13]`:** Uniquely inverted from `CORE_A, CORE_E` via `W[r] = E[r] - A[r-4] - E[r-4] - Sigma_1(E[r-1]) - Ch(E[r-1], E[r-2], E[r-3]) - K[r]` -> `(0x747559fc, 0x990a7af6, 0x9dd8e59f)`.
2. **`W8_T5` (`4` values):** Exact solutions of `sigma_0(W_8 - 4) - sigma_0(W_8) == -A_DIFF - dW_7 = 0xd620fdc0` (`0x16185001, 0x161a5001, 0x161c5001, 0x161e5001`).
3. **`F7_MASK` & `E5_FIX`:** Exact 32-bit carry DP over Step-8 `Ch(E'_7, E_6, E_5) - Ch(E_7, E_6, E_5) == dE_8 - dA_4 - dSigma_1(E_7) + 4` derives `F7_MASK = 0x4e3e06c0 (= E_7 ^ E'_7)` and `E5_FIX = 0x04260400` uniquely!
4. **`V7_MASK`, `V7_VAL` & 3 parities:** Exact carry-cancellation conditions for `sigma_0(W_7 + dW_7) - sigma_0(W_7) == -4` (`V7_MASK = 0x3e661ec0`, `V7_VAL = 0x06440e40`, `b20^b5 = 1`, `b23^b8 = 0`, `b24^b13 = 0`), checked directly in Trial 6.
5. **All 32 Variants:** Generated by formula for `tier in {0,1}, hi in {0,1}, j in 0..7`: `E_6 = 0x19ccdf02 + j + (hi<<31) + (tier<<13)`, `A_2 = 0xc2745b13 + j + (hi<<31) + (tier<<13)`, `W_10 = 0x8e7ed88f - j + (hi<<31) - (tier<<13)`, satisfying `E_6 - A_2 = const` and `sigma_0(W_10) - sigma_0(W_10 + dW_10) in {TAU_T1, TAU_T2}`.
6. **All Tables (`cube_a14_a15`, `cube_vmask`, `rf_bitset`, `rf_rank_u32`, `rf_cold_u16`, `var_w8_mask`):** 100% deterministically built during charged Stages 1–2 solely from the `560 B` core above (Section 3).

### 2.3 Three-Term Preprocessing Ledger (`preprocessing_log2 = 50.48`, `H6`) and All-Phases `<= 1,600,512 B` Memory Accounting
Total charged preprocessing is decomposed into three explicit terms summing strictly below `2^50.48` target compressions, with **every sequential phase (Stages 0, 2, 1, 3) obeying peak architectural RAM `<= 1,600,512 B` (`memory_log2_bytes = 20.6102`, zero memory exemptions)**:
1. **Stage 0 Core Discovery (`A_core = 2^50.45746` target compressions; Peak RAM `<= 524,288 B`):**
   - *Published Search Time (`ePrint 2026/2913`, Sec. 6.1):* Goldzweig's three-stage search for the `560 B` Table 5 core (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator on `2,656` variables and `10,752` clauses -> 8-level scalar bit-serial `E_12..E_5` T-function DFS) completed in `52,300` cloud Arm Neoverse vCPU-hours (`1.8828e8` vCPU-s). *(Goldzweig's `955 MiB` / `7.4 GB` figures measured his online lookup tables, which our `<= 1,600,512 B` engine replaces, not the `2,656`-variable core SAT/DFS search.)*
   - *Documented Arm Neoverse Retirement-Ceiling Conversion:* Under the Arm Neoverse V2 / Graviton4 retirement limit (`<= 2.8 GHz x 8` retired ops/cycle = `2.24e10` ops/vCPU-s, pricing every scalar Arm64 instruction as a full 256-bit `WordRAM256` op), total primitive work is `<= 4.217472e18` ops, which at `C(38) = 2728` ops/comp equals **`2^50.45746` target compressions**.
   - *All-Phases Bounded-RAM Stage-0 Realization (`<= 524,288 B <= 1,600,512 B`):* Identical to `db83e3c5` / `5546ced4`, the Stage-0 SAT/CDCL solver (`2,656` variables, `10,752` clauses, `22` modular carry equations with a fixed-capacity 64-byte learned-clause FIFO ring in `[262,144 .. 393,216)`) and Level-7 `E_6` bit-serial DFS (`22,111` nodes) execute sequentially inside **`<= 524,288 B`** (`0.50 MiB`) static RAM (`stage0_static_peak_bytes = 524,288`, verified in Trial 6), strictly below the `1,600,512 B` declared peak. Blind Stage-0 compute sensitivity (`pre = 2^58.17`) yields `58.38292`.
2. **Stages 1 & 2 Deterministic Table Build (`A_table = 2^42.0` target compressions, Zero vCPU-h Heuristic; Peak RAM `<= 1,600,512 B`):**
   - Stage 2 Phase 1 (`dfs_a14`, `dfs_a15`, `A15Cube14` grouping, `scan_kpi_gf2` + Pass-1 `NS=16` scoring across all `16,780,994` valid Table 5 pairs): design figure, **MODEL** (builder not implemented in the program, Section 34 item 7): `<= 2^44` ops (`<= 1.76e13` ops, `<= 2^32.5864` compressions at `C(38) = 2728`; the program field `stage12_comp_log2_ub` is this Phase-1 figure only); witness-cube model `~2.7e13` ops `= 2^33.2` compressions.
   - Stage 2 Phase 2 (exact 256-slab streaming `RF1-256K` builder on `G = 14,336` cubes at `NS = 128`, Section 3.3): **MODEL** (Section 34 item 7): at least `512` slab sweeps (the radix threshold finder and Pass 2B each sweep the `256` slabs; `768` with the stated `2`-pass radix); the earlier `256` slabs x `~1.0e11` ops/pass = `~2.56e13` ops (`2^33.2` compressions) is not a bound; MODEL range `2^37.5 .. 2^39.2` compressions, `7x .. 23x` below `A_table = 2^42.0`.
   - Stage 1 (`var_w8_mask[2048]`): `128 x 2^19 x 64 <= 4.3e9` ops (`<= 2^20.6` compressions), **MODEL**: the `64` ops per element is not derived; at `160` ops per element `1.07e10` ops `= 2^21.9` compressions.
3. **Bounded-Memory Calibration & Audit Allowance (`A_dev = 2^43.0` target compressions):** Covers all diagnostic and SMC calibrations (`< 200` vCPU-h `<= 2^42.5` compressions).
- **Combined Charged Preprocessing:** `A_core + A_dev + A_table <= 2^50.45746 + 2^43 + 2^42 = 2^50.46972 < 2^50.48` (margin `0.01028` bit; `preprocessing_log2 = 50.48`), added linearly to online work; the Stage 1/2 builders are a MODEL inside the `A_table` allowance, not a measured cost (Section 34 item 7).

---

## 3. Complete Self-Contained Deterministic Algorithm Specification (Stages 1–3)

This section and `experiments/v3_rf1_r38.py` completely specify and implement the full attack from the `560 B` Table 5 core without omitting any table-generation rule or online step.

### 3.1 Algebraic Geometry: `A15Cube14` Hypercubes and `GF2Key23` (`bit 0 ^ bit 19`)
- For any valid Table 5 `A_14`, the Step-16 conditions `p_16' - p_16 == DE16_DOM (0xffdffe24)` and `q_16' - q_16 == 4` depend only on `(A_14, A_15)` and hold for every `c_16 = (W_9 + sigma_0(W_1) + W_0) mod 2^32`.
- **`A15Cube14`:** Masking bits `CBITS = {10, 11, 20, 31}` of `A_15` (`base = A_15 & ~((1<<10)|(1<<11)|(1<<20)|(1<<31))`) partitions all valid `(A_14, A_15)` pairs into 4-bit hypercubes of up to `16` corners. Dropping at most 2 lowest-scoring corners whenever a cube has `15` or `16` valid corners enforces `popcount(vmask14) <= 14`, so every cold cube check finishes in `<= 2` SWAR-7 batches (`7 + 7 = 14` lanes) while storing the cube in `10 B` (`a14: u32, base: u32, vmask14: u16`). Across our locked `G = 14,336` cubes (`151,204` valid pairs), `vmask_bad = 0`.
- **`GF2Key23`:** Drop low-information coordinate bits `{1, 6, 7, 8, 10, 24, 30, 31}` and XOR-fold `bit 0` into `bit 19`:
  ```
  c'  = c ^ ((c & 1) << 19)
  k23 = ((c' >> 2) & 0xF) | (((c' >> 9) & 1) << 4) | (((c' >> 11) & 0x1FFF) << 5) | (((c' >> 25) & 0x1F) << 18)
  h   = (k23 ^ (k23 >> 21)) & 0x1FFFFF    # 21-bit bijective RF1-256K bitset index
  rem = (k23 >> 21) & 3                   # 2-bit remainder tag
  ```
  Verified in `gz38-v3-rf1-upper-q18` on Cube #1 (`0xe7469ee2, 0x5dea02a0, vmask=0xff3f`, `14` corners, `56,320` KPI entries): `GF2Key23` produces `1,347` clusters (`41.81x` collapse), saving `245` clusters vs dropping bit 0 without the XOR fold (`1,592`).

### 3.2 Stage 2 Phase 1: Full-Universe Deterministic Cube Enumeration & Top-`G = 14,336` Selection (Peak RAM `<= 1,600,512 B`)
Executed sequentially **before** Stage 2 Phase 2 and Stage 1 (so unused online Regions 1–3 `[0 .. 774,144)` provide `742 KiB` of disjoint scratch):
```
Procedure Stage2_Phase1_SelectCubes():
  1. Initialize min-heap H of capacity G = 14,336 entries (14,336 x 16 B = 229,376 B in [0 .. 262,144)):
     each entry stores (score_u64, a14_u32, base_u32, vmask14_u16), ordered by (score desc, a14 asc, base asc).
  2. Enumerate all 262,144 valid A_14 via exact 32-bit carry-propagating DFS (dfs_a14 on Step-15 Maj & Ch & Sigma_1).
  3. For each valid A_14:
     a. Enumerate all valid A_15 via exact 32-bit carry DFS (dfs_a15_dom on DE16_DOM, dA_16=+4, sig0/sig1(W_15+4)).
     b. Group valid A_15 by base = A_15 & ~CBITS_MASK into 4-bit cubes (at most 16 corners per cube).
     c. For each cube (a14, base, mask16):
        - If popcount(mask16) > 14: score corners via exact_step18_gf2 (NS=16, xorshift64 seed 0x517CC1B727220A95)
          and keep top 14 corners -> vmask14.
        - Aggregate cluster score across vmask14 corners in stage2_cube_scratch (16 KiB, 2,048 x 8 B slots) using
          GF2Key23, summing exact_step18_gf2(NS=16) counts over each cube's top-32 clusters -> cube_score.
        - Push (cube_score, a14, base, vmask14) into min-heap H (retaining global top G = 14,336 cubes).
  4. Sort H by (score desc, a14 asc, base asc), write cube_a14_a15[0..14335] (Region 4) and cube_vmask[0..14335]
     (Region 5), and zero [0 .. 774,144).
```

### 3.3 Stage 2 Phase 2 & Stage 1: Exact `256`-Slab Streaming `RF1-256K` Build (`<= 1,600,512 B`, Bit-for-Bit Identical to Global Sort)
**Equivalence Lemma:** Because greedy `RF1-256K` insertion visits clusters in descending `(sum_cnt, -gid, -k23)` order and inserts at most one cluster per bitset slot `h in [0 .. 2^21)`, a slot `h` can ONLY ever receive its single argmax cluster `(max sum_cnt, min gid, min k23)`. Retaining the single argmax cluster per `h` and then selecting the global top `N_cl = 239,616` slots `h` produces the **exact bit-for-bit identical** lookup `(rf_bitset, rf_rank_u32, rf_cold_u16)` as global sorting, with zero global sort array:
```
Procedure Stage2_Phase2_And_Stage1():
  1. Pass 2A (Exact Global Score Cutoff T_cut in 256 Slabs of 8,192 h-slots):
     - Allocate slab_best[8,192] x 8 B = 65,536 B (packed 48b sum_cnt | 16b ent) as two half-arrays of 4,096 slots in the unused [917,504 .. 950,272) (var_w8_mask) and [958,464 .. 992,256) (e5_lut_sw7 + huang_dfs_stack + rng_epoch_state + blk0_bs_scratch), Section 34 item 7e
       (disjoint from the cube descriptors, cube_vmask & stage2_cube_scratch).
     - Maintain a 2-pass exact radix threshold finder in unused [0 .. 262,144) (rf_bitset area before Pass 2B).
     - For slab = 0 .. 255 (covering h in [8192*slab .. 8192*(slab+1)-1]):
       * Zero slab_best[0..8191].
       * For gid = 0 .. 14,335:
         - Expand cube gid's valid corners (vmask14), run scan_kpi_gf2 + exact_step18_gf2 (NS=128, zero-mul xorshift64),
           and aggregate (k23 -> sum_cnt) in dedicated Region 15 stage2_cube_scratch (2,048 x 8 B; max live = 1,381,
           max load factor 67.4%, zero overflow).
         - For each live (k23, sum_cnt) with h = rf_h(k23) in slab: update slab_best[h - 8192*slab] if strictly better
           under (sum_cnt desc, gid asc, k23 asc).
       * Feed all nonzero slab_best entries into the radix histogram -> yields exact 239,616-th score T_cut & tie limit.
  2. Pass 2B (Ascending-h In-Place Emission into rf_bitset & rf_cold_u16):
     - Zero rf_bitset (Region 1) and set cum = 0.
     - Re-run slab = 0 .. 255 in strictly ascending h order: for each h in slab with slab_best[h] > T_cut (or == T_cut
       taken in ascending h until the table holds 239,616 entries: the tie rule of build_rf1_table, Section 34 item 6), set bit h in rf_bitset and append rf_cold_u16[cum++] = ent (Region 3).
     - Assert cum == 239,616. Compute rf_rank_u32[0..8191] (Region 2, 1,024 x 32 B 8-lane u32 prefixes) in one linear
       8,192-word scan of rf_bitset.
  3. Stage 1 (Build var_w8_mask[0..2047] into Region 6, 32 KiB):
     - Free slab_best; for p = 0..127 (32 variants x 4 W_8), iterate all 2^19 valid E_5 (F7_MASK/E5_FIX), compute
       (th >> 17) & 0x1FFF, and mark all feasible 11-bit signatures ht = (Q[0] >> 19) & 0x7FF for valid top-13 V_7 bits.
     Then re-encode each of the 2,048 rows (32-nibble form) as the ascending list of its nonzero (v, variant set) 9-bit fields (v in bits 0..4, set in bits 5..8; zero word = end): 248,448 WordRAM256 ops in all (Section 32).
     Then build the enumeration tables enum_tab (3 x 256 words of 32 B, derived from the byte value only): 28,416 WordRAM256 ops (Section 33).
```
Implemented directly in executable form (`build_rf1_table`) inside `experiments/v3_rf1_r38.py` and verified end-to-end in Trial 6.

### 3.4 Stage 3: Complete Bounded-Work Online Collision Search Loop (`run_online_collision_attack`)
Implemented verbatim in `experiments/v3_rf1_r38.py` (`run_online_collision_attack`) and exercised end-to-end in Trial 6 (`e2e_online_loop_ok = 1`, which recovers the exact full 38-round Standard-IV padded collision `(GZ_M0 || GZ_M1, GZ_M0 || GZ_M1')` end-to-end through `build_rf1_table -> run_online_collision_attack` (`e2e_online_loop_ok = 1`).):
```
Procedure Stage3_Online_Search(W_cap_ops, M_blk_max):
  Initialize W_ops = 0, block_idx = 0. Hard per-block caps: B_max = 4,095, C_cold_max = 256, C_da17_max = 128
  (worst-case per-block charge W_blk_max <= 500,000 ops).
  While block_idx < M_blk_max and W_ops + 256 * 500,000 <= W_cap_ops:
    1. Generate 256 genuinely independent uniform 256-bit first blocks M_0^{(0..255)} (drawing 256 independent rand256() words directly into bit-planes M_0[0..7], M_0[8..15] = 0; zero shared message words across lanes)
       and compute 256 chaining values Q^{(0..255)} = F_38(FIPS_IV, M_0) via static bit-sliced Block-0 (verify_bs_block0).
    2. For each lane L in 0..255 (independent L_cnt = 1 single-block epoch):
       a. Fetch row = var_w8_mask[(Q[0] >> 19) & 0x7FF] (Region 6; 8 ops: aligned load + half select, Section 32); visit its fields in ascending v (3 ops per field, 1 exit test, 8 ops of variant tests per v entering the variant loop).
       b. Execute 100%-static-code zero-JIT 4x-W8-shared bit-sliced Huang DFS (k=0..30, merged eff_c = cth - Q[0],
          stopping at free k=31) + strict-64-reg bit-sliced C_16 + GF2Key23 pre-XOR (+ SWAR-7 for residual batches
          nh < 40), capped at B_max = 4,095 solutions/block.
       c. For each solution (variant pc, e5, w7, c16, k23_prexor):
          - RF1-256K Probe: check bit h = k23_prexor & 0x1FFFFF in rf_bitset (6 ops on miss, 88.57% reject at the live p_bit = 0.114285, 88.5618% at the charged p_bit = 0.114382).
            On bit hit, compute 256-bit SWAR popcount + 1 single u32 load from rf_rank_u32, load ent = rf_cold_u16[idx],
            check (ent & 3) == (k23_prexor >> 21) (46 ops fail / 48 ops hit-ok).
          - Cold Cube Scan (capped at C_cold_max = 256/blk): gid = ent >> 2; load (a14, base, vmask14) from Regions 4-5;
            run cs_cube_exact (238 ops for <=7 corners, 373 ops for 8..14 corners (unrolled 100% vm.ops incl. Region 4/5 + CL0[256]; +<=26 m7 hit-unpack charged on 0.006399 Step-18 hits)) testing dA_17 == 0 across all valid corners.
          - Step-18 Early-Abort (capped at C_da17_max = 128/blk): for each dA_17 == 0 corner, run 100% constants-folded
            Unmasked mod-2^32 + x64 Step-18 Early-Abort (t17..w17 via mod-2^256 arithmetic & x64 rotations: 119 ops
            Maj_18 reject, 162 ops worst-case, charged 162.0 ops) testing Maj_18 and dE_18 == 0.
          - Full 38-Round Verify & Return: on Step-18 survival, run recon_m1_pair(Q, e5, w7, pc, a14, a15) -> (M_1, M_1'),
            evaluate full padded 38-round FIPS 180-4 digests of (M_0||M_1, M_0||M_1'); if M_1 != M_1' and digests match,
            RETURN (M_0 || M_1, M_0 || M_1') and HALT.
    3. Update W_ops += exact_batch_ops; block_idx += 256.
  Return None if W_cap_ops or M_blk_max reached.
```

---

## 4. WordRAM256 Operational Budget (`67.175303` ops/sol) and 19-Region Zero-Overlay RAM Map (`1,600,512 B`)

### 4.1 Literal Static-Code Zero-JIT Operational Breakdown (`C(38) = 2728` ops/comp)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r38.py` using ONLY primitive `WordRAM256` operations (`add, sub, band, bor, bxor, bnot, shl, shr, branch, rand256, load256_checked, store256_checked`; zero `mul`, zero `popcnt`/`ctz` instruction, zero per-block/per-variant JIT — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel (`experiments/v3_rf1_r38.py` Trial 0) | Measured Rate / Cost | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (`38`r Bit-Sliced, `L_cnt=1`)** | 256 genuinely independent uniform 256-bit blocks (`256` `rand256` bit-plane draws into `M_0[0..7]`, zero shared lane words + `Q` transpose, explicit `ST`/`W` ld/st in `24 KiB`; `0/2048` mism) | `1.4542` ops/sol (`0/2048` mism) | Included in `hot_np = 45.25 + 0.375 ring` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` ld/st/batch, upper bound), `SWAR-7` (`nh < 40`), `0` mism vs 128 variants | `34.037` ops/sol (Trial 0 48 blk); `52.762` (200 blk); `52.353` (3,744,000 blk base, App. C) `- >=2.1317` (Sec. 19) `- >=0.3565` (Sec. 21) `- >=0.2773` (Sec. 22) & Sec. 23 `- >=0.1585` (Sec. 24) `- >=0.0396` `- >=0.1295` (Sec. 25-26) `- >=2.4362` (Sec. 27) `- >=1.7232` (Sec. 28) `- >=0.0792` (Sec. 29) `+ 0.375` ring | **`45.250 + 0.375 ring`** | **`45.625`** |
| **`RF1-256K` Probe** | `6` miss / `46` hit-fail / `48` hit-ok (`0` mism) | Live `p_bit = 0.114285` (`10.800` ops/sol) | `p_bit = 0.114382` -> `6 + 0.114382*42` | **`10.804044`** |
| **Cold `cs_cube_exact`** | Unmasked 36-bit guard-band + x64 `dA_17 == 0`: `238` (`<=7c`), `373` (`8..14c`), `0` mism | Live `0.028584` rate; `238`/`373` (unrolled 0 loop/scan) ops | `0.028635` calls/sol x **`373.0` ops** (2-batch worst) | **`10.680855`** |
| **Step-18 Early-Abort** | Unmasked mod-`2^32` + x64 self-contained (`t17..w17` from scratch): `119` reject, **`162` worst-case** (`+26` m7 unpack) (`0/128` mism) | Live `0.00637` `dA_17`/sol | `0.006399` hits/sol x **`188.0` ops** (`162` + `26` m7 unpack) | **`1.203012`** |
| **Full `38`r Survivor Verify** | Full `38`-round padded SHA-256 check on Step-18 survivors | `<= 5.82e-7` x `2*C(38)` (`~0.003` ops/sol) | `0.015` ops/sol (`~4.8x` margin) | **`0.015`** |
| **Variant-Row Fetch + Nibble Scan (Section 32)** | Row fetch `8` ops, scan `3` ops per nonzero `v` + `1`, variant tests `2` per variant, executed with `WordRAM256` ops (count of every block checked) | `n_nz <= 9` (exact maximum over the `2,048` rows), `r <= n_nz` | cap `104` ops/block `/ 209.33` over the old charge | **`0.496824`** |
| **Audited Hot-Kernel Rows, Executed (Section 33)** | Slot counter + wrap test, `sl > 0` test, partial-flush loop control, `nh < 40` dispatch, flag test, append count, `vh` shift hoist, `if pb:` test, group loop of `_sw7_resid`, each a lump at its site | per solution, `46` seeds, `99.9%` UCB rounded up | per-row `ceil6` | **`+1.599234`** |
| **Table-Driven `Z1` / `Z2` Hit Enumeration (Section 33); `p18` Deposit Executed And Per-Hit Mask Levers (Section 34)** | `3 x 8 KiB` tables (Region 19), executed as `WordRAM256` ops; per-call lower bounds of the true saving at `LCB99.9`; the `p18` circuit (`+12` ops per `p18`, `UCB99.9`) charged; the `Z1` hit-body bit test and `vh`-pair deposit by one mask per hit credited at `LCB99.9` | `Z2 1.443272`, `Z1 0.922496`; `p18 +0.224066`; masks `1.057707`; `W3` cleanup `0.049257` (Section 35) | credited / charged | **`-3.248666`** (`-2.365768 + 0.224066 - 1.057707 - 0.049257`) |
| **TOTAL ONLINE WORK** | Sum of all conservative terms (Sections 32-35 add the row-fetch and scan term, the executed audit rows, the enumeration credits, the `p18` deposit, the per-hit mask credits and the `W3` cleanup credit) | — | **`67.175303` ops/sol** (`+0.04%` cap slack) | **`67.175303`** |

### 4.2 Exact 19-Region 100%-Disjoint Zero-Overlay RAM Map (`1,600,512 B`)
Verified via `load256_checked`/`store256_checked` in Trial 6 (`regions_disjoint_ram_ok = 1`, `ram_slack_bytes = 0`):

| # | Region | Byte Range | Size (`B`) | Purpose / Sizing Invariant |
|---:|---|---|---:|---|
| 1 | `rf_bitset` | `[0, 262144)` | `262,144` | `256 KiB`: `2^21` bits = `8,192 x 32 B` (`RF1-256K` bitset) |
| 2 | `rf_rank_u32` | `[262144, 294912)` | `32,768` | `32 KiB`: `1,024 x 32 B` (`8,192 x 4 B` single-load `u32` word-rank table) |
| 3 | `rf_cold_u16` | `[294912, 774144)` | `479,232` | `468 KiB`: `239,616 x 2 B` pure `uint16_t` (`2b rem | 14b gid`) |
| 4 | `cube_a14_a15` | `[774144, 888832)` | `114,688` | `112 KiB`: `14,336 x 8 B` `(a14, a15_base)` descriptors |
| 5 | `cube_vmask` | `[888832, 917504)` | `28,672` | `28 KiB`: `14,336 x 2 B` `vmask14` (`<= 14` valid corners/cube) |
| 6 | `var_w8_mask` | `[917504, 950272)` | `32,768` | `32 KiB`: `2,048 x 16 B` rows, each the ascending list of the nonzero `(v, variant set)` pairs of the exact 11-bit `(Q[0] >> 19)` variant mask as `9`-bit fields (Section 32) |
| 7 | `reg_file` | `[950272, 952320)` | `2,048` | `2 KiB`: explicit `64 x 32 B` architectural register file |
| 8 | `table5_advice` | `[952320, 956416)` | `4,096` | `4 KiB`: `560 B` Table 5 core + `1,568 B` factored `(32+4+128)` consts (`2,128 B <= 4,096 B`) |
| 9 | `swar_ctz_consts` | `[956416, 958464)` | `2,048` | `2 KiB`: `CM[8]`, `REP16[16]`, `BMASK[5]`, `SWAR7`, `CTZ6_REG`, `COFFS[16]` (`1,408 B <= 2,048 B`) |
| 10 | `e5_lut_sw7` | `[958464, 962560)` | `4,096` | `4 KiB`: `2 x 512 x 4 B` 9-bit `p18 -> e5` LUT for `SWAR-7` residuals |
| 11 | `huang_dfs_stack` | `[962560, 966656)` | `4,096` | `4 KiB`: `k=22..30` DFS stack (`<= 1,760 B`) + `p18_buf[64]` (`<= 383` streaming-bounded `u32` entries in `[964608, 966656)` = `1,532 B <= 2,048 B`, Sec. 26) |
| 12 | `rng_epoch_state` | `[966656, 967680)` | `1,024` | `1 KiB`: 256-bit `epoch_seed`, batch counter, work/yield/block caps |
| 13 | `blk0_bs_scratch` | `[967680, 992256)` | `24,576` | `24 KiB`: `8 KiB` bit-sliced `ST` + `16 KiB` circular `W[0..15]` ring |
| 14 | `c16_bs_scratch` | `[992256, 998400)` | `6,144` | `6 KiB`: `6 x 32 x 32 B` strict-64-reg `C_16` bit-plane spill buffer |
| 15 | `stage2_cube_scratch` | `[998400, 1014784)` | `16,384` | `16 KiB`: `2,048 x 8 B` open-addressed `(24b k23 | 40b sum_cnt)`, max load `1,381/2,048 = 67.43%` |
| 16 | `code_binary` | `[1014784, 1046528)` | `31,744` | `31 KiB`: static `WordRAM256` `[1,014,784, 1,032,384)` (`<= 17,600 B` core) + `CL0[256]` `[1,032,384, 1,040,576)` (`8,192 B`) + host/ring glue `[1,040,576, 1,046,528)` (`5,952 B >= 4,768 B` UB) |
| 17 | `row_pat` | `[1046528, 1570816)` | `524,288` | `512 KiB`: `32 x 128 x 4 x 32 B` state table, pattern-varying words `al, w0, w1, w5` of the state after step `6` indexed by `(v, efc[0..6])` (Section 28) |
| 18 | `pcs_rec` | `[1570816, 1575936)` | `5,120` | `5 KiB`: `32 x 160 B` aligned `PCS` records, one per `v`, `5` 256-bit words at one base address: the `12 x 32` bit of `PCS[v*4]` and the `3 x 32` bit derived words `Cv0`, `K1`, `Ca2` in words `0..1` (`4 B` pad), then `c4`, `c00`, `c01` (Sections 28, 29 and 31) |
| 19 | `enum_tab` | `[1575936, 1600512)` | `24,576` | `24 KiB`: `3 x 256` words of `32 B`, the enumeration tables `T0`, `T1`, `T2` (field lists of the set-bit positions of every byte value, Section 33) |
| **TOTAL** | **All 19 Regions** | **`[0, 1600512)`** | **`1,600,512`** | **`log2 = 20.610102`, declared `memory_log2_bytes = 20.6102`, `0 B` slack against the declared peak** |
*(Consolidation: `+14,336 B` for single-load `rf_rank_u32` replacing `rf_rank_super` + `rf_rank_sub` equals `-14,336 B` reclaimed from `stage2_cube_scratch`, keeping the first `16` regions at `1,046,528 B` exact.)*

---

## 5. Exact `(Q[1..7]) <-> (W[6..0])` Bijection Theorem and Unfactored Real-Schedule Tail Analysis (`H3`)

### 5.1 Measure-Preserving Bijection Theorem (Eliminating Any Untested Row-25/26 Factorization)
**Theorem:** Fix any valid Table 5 lower+upper tuple `(e_5, w_7, e_6, a_2, w_8, w_10, a_14, a_15)` together with `(c_16, W_17, W_1)`. Let `Q[0] = th - w_7` and `eb_7 = A_3 + Q[0] - Sigma_0(a_2) - Maj(a_2, a_1, a_0)`. Then the map from the four remaining free chaining-value words `(Q[1], Q[2], Q[3], Q[4])` to the four message words `(W[6], W[5], W[4], W[3])` is a **1-to-1 uniform measure-preserving bijection on `(Z / 2^32 Z)^4`** (and `(Q[5], Q[6], Q[7])` uniquely solves `(W[2], W[1], W[0])` given `(W_17, W_1, c_16)` via `GF(2)`-invertible `sigma_0`):
- `eb_6 = e_6 - a_2 - Sigma_1(e_5) - Ch(e_5, e_4, eb_7) - K[6] - W[6]`, `Q[1] = eb_6 - a_2 + Sigma_0(a_1) + Maj(a_1, a_0, Q[0])`
- `eb_5 = e_5 - a_1 - Sigma_1(e_4) - Ch(e_4, eb_7, eb_6) - K[5] - W[5]`, `Q[2] = eb_5 - a_1 + Sigma_0(a_0) + Maj(a_0, Q[0], Q[1])`
- `eb_4 = e_4 - a_0 - Sigma_1(eb_7) - Ch(eb_7, eb_6, eb_5) - K[4] - W[4]`, `Q[3] = eb_4 - a_0 + Sigma_0(Q[0]) + Maj(Q[0], Q[1], Q[2])`
- `Q[4] = eb_7 - Q[0] - Sigma_1(eb_6) - Ch(eb_6, eb_5, eb_4) - K[3] - W[3]`
- `W[2] = sigma_0^-1(W_17 - sigma_1(W_15) - W_10 - W[1])`, `W[0] = c_16 - W[9] - sigma_0(W[1])`, and `(Q[5], Q[6], Q[7])` follow linearly from steps `2, 1, 0`.

**Consequence:** Under `H1` (uniform `Q`), conditioned on Step-18 survival, `(W[3], W[4], W[5], W[6])` are **exact independent uniform 32-bit words**. They enter the real SHA-256 message schedule triangularly:
- Stage 1 (`W[3] -> W[18] -> Step 18`): exact `q_19`.
- Stage 2 (`W[4] -> W[19] -> Step 19`): exact `q_20`.
- Stage 3 (`W[5] -> W[20] -> Step 20`): exact `q_21`.
- Stage 4 (`W[6] -> REAL W[21], W[22], W[23], W[24], W[25], W[26]`): directly tests Steps `21, 22` **AND** exact `dW[25] == 0` **AND** exact `dW[26] == 0` **JOINTLY** with **ZERO independence/factorization assumption** — and every surviving Stage-4 particle inverts via `invert_Q_from_W3456` to a **bit-for-bit verified full `38`-round collision `(Q, M_1, M_1')`**!

### 5.2 Summary of Full-Table Native Audits (Appendices A & B)
1. **Stage-2 Build & Held-Out `q_18` Audit (Appendix A, `G = 14,336`, `N_cl = 239,616`):**
   - Exact build: `K_live = 21,916,421`, `K_all = 27,368,244`, `p1_sum_qhat = 2,450.026`, `bs_fill = 0.114258`, `avg_cold_ops_tab = 447.85`, `max_cube_clusters = 1,381`, `vmask_bad = 0`, `lookup_mism = 0`.
   - 100,000-entry independent held-out MC (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws): `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763`; note that this is a participant-run public-seed audit with `holdout_nonce = null`, so formal absence of selection bias is not established — explicit zero-enrichment sensitivity `SUM_Q18 = 1,488 -> 56.25019` is reported in Section 7). All three `99.9%` Cochran LCBs (`iid = 2,430.9936`, `14,136`-cube `= 2,427.5795`, `5,559`-`A_14` `= 2,427.4970`) are at or above the declared **`SUM_Q18_cons = 2,427.4970`** (the lowest of them).
2. **Direct Unfactored Real-Schedule 4-Stage SMC (Appendix B, 64 Contiguous Seeds `0..63`, Zero `H7` Assumed, Exact `q_18(e)`-Weighted Pool):**
   - *Exact Unbiased `q_18(e)`-Weighted Pool-Harvesting Rule (Exact 1-Draw Rejection Sampling, Zero Cap Bias):* Using deterministic `SplitMix64` seed `0x55AA1234DEADBEEF`, repeat until `8,192` full-context depth-18 states are collected: draw an entry `ce` uniformly with replacement from all `K_live = 21,916,421` kept table entries (`index = sm64() % K_live`), draw **exactly one** uniform `w_17 in [0, 2^32)`, and **accept iff `(ce, w_17)` survives Step 17 -> Step 18** (`Maj_18` and `dE_18 == 0`). Because each draw retains entry `ce` with exact probability `(1 / K_live) * q_18(ce)`, the accepted pool follows the **exact live conditional distribution `Pr[ce | Step-18 hit] = q_18(ce) / sum_{e in K_live} q_18(e)`** identically with zero attempt-cap distortion! For each accepted `(ce, w_17)`, draw a uniform variant `vars[sm64() & 127]`, uniform valid `(e_5, w_7)`, and uniform `w_1`, and solve `w_2 = sigma_0^-1(w_17 - sigma_1(w_15) - w_10 - w_1)` (`bijection_self_test = 100/100`).
   - Across `64` contiguous replicate seeds (`rep = 0..63`, `rng = 0x9988776655443322 ^ ((rep+1)*0x9e3779b97f4a7c15)`, zero dropped runs), with `N19 = 262,144`, `N20 = 524,288`, `N21 = 524,288`, `N22 = 16,777,216` (`1.074e9` Stage-4 trials, `64,823,499` depth-22 survivors):
   - **Direct unfactored `q_19` (real `W[3]`):** mean `0.015662 +/- 0.000028`, `99%` Student-t LCB = **`0.015594`**, declared at that bound.
   - **Direct unfactored `q_tail_real` (real `W[4..6] -> W[19..26] ->` full `38`-round collision):** **`7,414` direct verified full `38`-round collisions (`full_bad = 0`)**, mean **`2.79787e-11` (`2^-35.0569`)**, `SE = 4.678e-13`, **`99%` Student-t LCB = `2.68622e-11`**, declared at that bound!
   - **Empirical `2x2` row-25/26 joint check on `64,823,499` depth-22 survivors:** `dW[25]==0` hits = `49,971` (`ratio = 1.00538, z = +1.20`), `dW[26]==0` hits = `9,625,536` (`ratio = 1.00034, z = +1.15`), joint hits = `7,414` (`ratio = 1.00489, z = +0.42`) — confirming zero material dependence between Steps `18..22` and rows `25..26`.
3. **Live Standard-IV `38`-Round FIPS 180-4 Smash (Appendix A, `500,000` Live Blocks, `104,667,306` Solutions, `L_cnt = 1`):**
   - `yield = 209.3346` sols/blk; `bs_rate = 0.114285` (theory `0.114258`); `cold/sol = 0.028584` (theory `0.028565`); `avg_cold_ops = 447.8636`.
   - `da17_hits = 667,209` vs expected `666,957.43` (`ratio = 1.00038`); **`fips_ok = 667,209`, `fips_bad = 0`**.
   - `maj18_pass = 83,123`; `step18_hits = 57` vs expected `59.63` (`z = -0.34`); `step19_hits = 3`; `ep_ge2_s18 = 0`; `max_cold_blk = 162` (`0 > 256`); `max_da17_blk = 50` (`0 > 128`).

---

## 6. Single-Block Epoch (`L_cnt = 1`) `Z_j` Bonferroni and Dual Hoeffding Proof (`H5`, `H7`)

1. **Conservative Single-Solution Collision Probability:**
   `p_sol = (SUM_Q18_cons / 2^32) * q19_cons * qt_cons = (2,427.4970 / 2^32) * 0.015594 * 2.68622e-11 = 2.367543e-19` (`2^-61.873243`).
2. **Independent Single-Block Epochs (`L_cnt = 1`, `B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128`):**
   By de Caen / second-moment Bonferroni on block `j`'s Step-18 match count `Z_j >= Y_j`:
   `Pr[Y_j >= 1] >= E[Y_j] * (1 - E[Z_j - 1 | u collides] / 2)`.
   With `<= 4,094` distinct sibling solutions and upper Step-18 rate `<= 2,500 / 2^32`: `E[Z_j - 1 | u] <= 4,094 * 2,500 / 2^32 = 0.002383 < 0.0024` declared (`1.007x` margin; the audited-rate bound of Section 13 is `0.002351`; `0` multi-hit Step-18 blocks across `700,000` live blocks in Appendix A). Setting `mu_req = 0.49564` yields `N_sol_req = mu_req / p_sol = 2.093478e18` solutions (`M_blk = 1.000e16` independent blocks) and `1 - exp(-0.49564 * 0.9976 * 0.9997) = 0.390004 >= 0.39` (`0.9976 = 1 - E`; `0.9997` is the finite-horizon yield event of the Hoeffding row below).
3. **Dual Hoeffding Concentration (`W_blk_max <= 500,000` ops, `work_slack = 1.0004`):**
   - `Pr[W_total > 1.0004 * E[W_total]] <= exp(-2 * M_blk * (0.0004 * 209.33 * 67.175303 / 500,000)^2) = exp(-2.53e6) << 10^-1,000,000`.
   - `Pr[S_total < 0.9997 * E[S_total]] <= exp(-2 * M_blk * (0.0003 * 209.33 / 4,095)^2) = exp(-4.70e6) << 10^-1,000,000`.
   Both exponents are verified in Trial 1 (`h_work_exp_log10 = 6.403`, `h_yield_exp_log10 = 6.672`).

---

## 7. Exact 80-Digit Decimal Cost Ledger and Sensitivity Table (`Trial 1`)

- `T_online = (2.093478e18 * 67.175303 * 1.0004) / 2728 = 2^55.51742` target compressions.
- `T_pre = 2^50.48` target compressions (`H6`).
- **`T_total = T_online + T_pre = 2^55.56068997` -> `time_log2 = 55.56069`** (rounded up at 5 digits; `memory_log2_bytes = 20.6102`, scalar **`56.17089`**).

| Scenario (Verified in `experiments/v3_rf1_r38.py` Trial 1) | `time_log2` | Delta vs Primary |
|---|---:|---:|
| **Primary Conservative Claim (Unfactored `qt = 2.68622e-11`, `SUM_Q18 = 2,427.4970`, `hot_np = 45.25 + 0.375 ring`, `pre = 50.48`)** | **`55.56069`** | **`0.00000` bits** |
| Unrounded Point Estimate (`SUM_Q18 = 2,446.85`, `q19 = 0.015662`, `qt = 2.7979e-11`, `80.42` ops/sol) | `55.73494` | `+0.174` bits |
| Adverse `H3`: `-0.5` bit on `q_tail` | `56.04815` | `+0.487` bits |
| Adverse `H3`: `-1.0` bit on `q_tail` | `56.53921` | `+0.979` bits |
| Adverse `H2`: Zero Pass-1 enrichment (`SUM_Q18 = 1,488`) | `56.25019` | `+0.690` bits |
| Adverse `H4`: `2x` `hot_np` (`90.50` hot ops/sol) | `56.28639` | `+0.726` bits |
| Adverse `H4`: Zero bit-slicing scalar fallback (`161.25` hot ops/sol) | `56.98066` | `+1.420` bits |
| Adverse `H6`: Blind Stage-0 preprocessing (`2^58.17` comps) | `58.38292` | `+2.822` bits |

---

## 8. Organizer-Executed Experiment Suite (`experiments/v3_rf1_r38.py`, Pure Stdlib, `<= 65,536 B`, `2x` Byte-Identical)

All three organizer-executed experiments run from a single pure-Python-3.12-stdlib file `experiments/v3_rf1_r38.py` (`~65 KiB <= 65,536 B`, `< 8s` each, `2x` byte-identical stdout, zero OS randomness/wall clock/file I/O). All 256 trials return null pairs by design (`cost_trust = no_attack_cost_inference`; `holdout_nonce = null`):
1. **`gz38-v3-rf1-verify`:**
   - Trial 0: Replays `GZ_M0 || GZ_M1` vs `GZ_M0 || GZ_M1'` from `FIPS_IV` to exact 38-round padded digest `5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f`, plus our newly discovered `RF1-256K` 38-round SFS collision witness `WIT_Q/WIT_M1/WIT_M1P` (`e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c`). Also checks `STD25`/`STD24` Standard-IV diagnostics, 256-wide bit-sliced `38`-round Block-0 (`256` genuinely independent uniform 256-bit first blocks via `256` `rand256` draws, `0/2048` mism, `77,927` ops, `1.4542` ops/sol), 100%-static-code zero-JIT Huang + strict-64-reg `C_16` + `GF2Key23` + `SWAR-7` (`0` mism vs all 128 variants, `34.037` ops/sol `< 45.25`), `RF1-256K` (`6/46/48` ops, `0` mism), `cs_cube_exact` (`238/373` ops, `0` mism), and 100%-self-contained Step-18 early-abort (`119/162 <= 162` ops, `0/128` mism).
   - Trial 1: Exact 80-digit `Decimal` ledger (`55.56069`), dual Hoeffding exponents, Bonferroni LB (`0.390004`), and 7 sensitivities.
   - Trials 2..5: Live fresh-prefix `38`-round Standard-IV E2E reconstructions (`e2e_mismatches = 0`).
   - Trial 6: Core constant derivation verification (`core_derivation_ok = 1`), live end-to-end `build_rf1_table + run_online_collision_attack` collision recovery (`e2e_online_loop_ok = 1`), 19 disjoint 32B-aligned checked RAM regions (`1,600,512 B`), Stage-2 scratch load (`1,381/2,048 = 0.6743`), zero-mul `xorshift64` (`8` ops), and `H6` conversion (`50.45746 <= 50.48`).
   - Trials 7..10: Live `L_cnt = 1` single-block `Z_j` uniqueness audits.
2. **`gz38-v3-rf1-upper-q18`:** Public-seed (`holdout_nonce = null`) verification of GF(2) `Maj_18` C++/Python parity (`3/3` pairs, `2,393` entries, exact CRC32), real 14-corner Cube #1 + `GF2Key23` collapse (`56,320 -> 1,347`, `41.81x`, `245` clusters saved by `bit 0 ^ bit 19`), and public-seed held-out `q_18` discrimination across 8 trials (`107,520` draws/trial).
3. **`gz38-v3-rf1-tail`:** Verifies `W_8` & Tier-1/2 schedule identities (`cnt8_ok = 1`, `tau_t1_t2_ok = 1`), our newly discovered `RF1-256K` `38`-round SFS collision witness (`wit_rf1_collision_ok = 1`), exact `(Q[1..7]) <-> (W[6..0])` bijection (`bijection_ok = 1`), AND executes 8 fresh-seed **real-schedule 4-stage SMC** replicates directly over `(W[3], W[4], W[5], W[6]) -> W[18..26]` counting live `real_dw25_hits`, `real_dw26_hits`, `real_joint_hits`, and verifying full `38`-round SFS collisions live (`live_sfs_verified`).

---

## 9. Derivation From the Base Entry: Single-Load `u32` `RF1-256K` Rank Table

1. **Base.** Sections 1-8 and Appendices A and B are those of the direct base entry `75b32fea-1c3c-4892-bb19-7e2e1b5de2b5` (`time_log2 = 55.85496`, derived via `7aae0205-aec0-42f8-8872-1d402c21af05` at `55.88176` from `519f2705-1151-400d-93fc-ed25e34c444a` at `55.92232`), restated with every number that depends on the single `WordRAM256` kernel/RAM-map change recomputed.
2. **The single change.** Replace the 18-op two-load rank lookup (`rf_rank_super` `2,048 B` + `rf_rank_sub` `16,384 B`) in `probe(k23)` inside `verify_rf1_256k` with one 8-op single-load `u32` cumulative word-rank lookup (`rf_rank_u32`, `32,768 B` = `8,192 x 4 B`), reclaiming the `+14,336 B` from the under-loaded Stage-2 scratch buffer `stage2_cube_scratch` (`30,720 B` -> `16,384 B` = `2,048 x 8 B` open-addressed slots, `1,381 / 2,048 = 67.43%` max load, zero overflow). Region count drops `17 -> 16`, total peak RAM remains **`1,047,552 B <= 1 MiB`** (`1,024 B` slack, `memory_log2_bytes = 20.0`), and every rate (`SUM_Q18 = 2,425.0`, `q_19 = 0.015594`, `q_tail = 2.68622E-11`, `mu_req = 0.4970`, `work_slack = 1.001`, `preprocessing_log2 = 50.48`) is unchanged.
3. **Program changes** (`experiments/v3_rf1_r38.py`): update `RAM_REGIONS` and `verify_bs_block0` (`STB=967680`), emit `rf_rank_u32` and use the 8-op single-load rank sequence in `verify_rf1_256k`, update `rff<=51 and rfo<=52` in Trial 0, `Decimal(55)` -> `Decimal(45)` in `compute_exact_ledger()`, and `30720/3840` -> `16384/2048` in `verify_stage0_stage2()`.
4. **What moves** (primary, sensitivities, and `RF1-256K` op counts come from `--self-test`; remaining quantities follow Sections 6-7):

| Quantity | Base (`75b32fea`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.85496` | **`55.83519`** |
| `RF1-256K` probe ops (miss / fail / ok) | `7 / 61 / 62` (`13.325`) | `7 / 51 / 52` (`12.175`) |
| `ops_per_sol` | `82.476` | `81.326` |
| `T_online` | `2^55.81976` | `2^55.79950` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.379` / `9.118` | `7.367` / `9.118` |
| Regions / `stage2_cube_scratch` load | `17` / `0.3596` (`3,840` slots) | `16` / `0.6743` (`2,048` slots) |

5. **Unchanged explicit point-estimate row.** The unrounded point-estimate row fixes `80.42` ops/sol explicitly and keeps `55.73435`; all other sensitivity rows use the ledger `ops_per_sol` (`81.326`) and shift with the primary (Section 7).
6. **Verification parity.** Every non-ledger, non-`RF1`-count, non-RAM-region observation across `--self-test` (`upper_q18`, `tail`, and `verify` Trials `0, 2..10`) is unchanged from the base.

## 10. Second Derivation Step: One Declared Rate

1. **Base.** Sections 1-9 and Appendices A and B are those of the base entry `ca2f9ff2-45d3-4ef5-b99c-05463b233866` (`time_log2 = 55.83519`: the single-load `u32` rank-table change of Section 9 over `75b32fea-1c3c-4892-bb19-7e2e1b5de2b5` at `55.85496`, derived through `7aae0205-aec0-42f8-8872-1d402c21af05` at `55.88176` from `519f2705-1151-400d-93fc-ed25e34c444a` at `55.92232`, with `q_tail_real` declared at `2.68622e-11` and `q_19` at `0.015594`), restated with every number that depends on the one declared rate below recomputed. Section 9 is unchanged.
2. **The single change.** `SUM_Q18` is declared at `2,427.4970` instead of `2,425.0`. `2,427.4970` is the lowest of the three `99.9%` lower confidence bounds that the base entry reports for its own `100,000`-entry held-out audit (Section 5.2: entry-level i.i.d. `2,430.9936`; `14,136`-cube Cochran `2,427.5795`; `5,559`-distinct-`A_14` Cochran `2,427.4970`; unbiased mean `2,446.8465`). The base declares a round value below all three; this filing declares the lowest of them. No measurement is added. Every other rate and budget is unchanged: `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.4970`, `82.476` ops/sol, `work_slack = 1.001`, `preprocessing_log2 = 50.48`, peak RAM `1,047,552 B`.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declared `SQ = Decimal("2425.0")` becomes `Decimal("2427.4970")`. Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow the formulas of Sections 6-7, which reproduce every printed value of the base at its declared rates):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.85496` | **`55.83374`** |
| `p_sol` | `2.365108e-19` | `2.367543e-19` |
| `N_sol_req` | `2.101384e+18` | `2.099222e+18` |
| `T_online` | `2^55.79950` | `2^55.79802` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.367` / `9.118` | `7.366` / `9.117` |

5. **Unchanged rows.** The unrounded point-estimate row and the zero-enrichment row (`SUM_Q18 = 1,488`) fix their `SUM_Q18` explicitly and keep their values; every other sensitivity row uses the declared `SUM_Q18` and shifts with the primary; all are in Section 7.
6. **Reading the risk.** The declared value equals the lowest published lower bound rather than lying below all of them; the zero-enrichment row prices the case in which the held-out audit overstates the selected mass.

## 11. Third Derivation Step: One Charged Operation Count

1. **Base.** Sections 1-10 and Appendices A and B are those of the base entry `9d3b9982-0859-41aa-bd89-7c4cc2799518` (`time_log2 = 55.83374`), restated with every number that depends on the one charged count below recomputed; Sections 9 and 10 are the earlier derivation steps and are unchanged.
2. **The single change.** The Step-18 early-abort kernel is charged `329.0` ops per hit instead of `340.0`. `329` is the exact worst-case count of the kernel as exhibited and executed in `verify_step18_abort` (Trial 0 of `gz38-v3-rf1-verify`): the kernel has one data-dependent branch (the `Maj_18` early reject) and the program records the operation count of each path (`245` reject, `329` pass, `0/128` mismatches); the program's own assertion becomes `s18w<=329`. The base charged `340.0`, an `11`-op reserve above the counted worst case. No measurement is added; every rate and the other charges are unchanged: `0.00640` hits/sol, `54.000`, `12.175`, `12.960`, `0.015`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.4970`, `work_slack = 1.001`, peak RAM `1,047,552 B`.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("0.00640")*Decimal("340.0")` becomes `Decimal("0.00640")*Decimal("329.0")`, and the Trial 0 assertion `s18w<=340` becomes `s18w<=329`. Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.83374` | **`55.83253`** |
| `ops_per_sol` | `81.326` | `81.2556` |
| Step-18 term (`0.00640 x charge`) | `2.176` | `2.1056` |
| `T_online` | `2^55.79802` | `2^55.79677` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.366` / `9.117` | `7.366` / `9.117` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` and shifts with the primary (Section 7).
6. **Reading the risk.** The charge now equals the counted worst case of the exhibited kernel instead of exceeding it by `11` ops; `p_sol`, `N_sol_req` and the work-cap structure are unchanged, and the `2x hot_np` and scalar-fallback rows price the case in which the executed kernels cost more than counted.

## 12. Fourth Derivation Step: One Charged Hot-Path Cost

1. **Base.** Sections 1-11 and Appendices A and B are those of the base entry `5f1b4219-1a03-41ec-aac9-f76b2afb1fe2` (`time_log2 = 55.83253`), restated with every number that depends on the one charged cost below recomputed; Sections 9-11 are the earlier derivation steps and are unchanged.
2. **The single change.** `hot_np`, the hot-path charge of the bit-sliced Block-0 plus Huang plus `C_16` plus `SWAR-7` pipeline, is charged `53.400` ops/sol instead of `54.000`. The base measured `48.464` (Trial 0, `48` blocks) and `52.762` (`200` blocks); the spread between such samples is large (a `200`-block sample has a standard deviation of `9.2` ops/sol), so Appendix C (extended in Section 18) first measured the mean on `288,000` blocks with the program's own kernel: `52.477 +/- 0.20` ops/sol, `99.9%` upper confidence bound `53.095`. The charge is that bound times the smallest relative margin the base uses elsewhere (`0.5%`, the `dA_17` rate `0.00637 -> 0.00640`), rounded up to `0.1`: `53.095 x 1.005 = 53.36 -> 53.4`. Every other rate and charge is unchanged.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("54.000")` becomes `Decimal("53.400")`, the `2x hot_np` sensitivity adds `Decimal("53.4")` instead of `Decimal("54.0")`, and Trial 0's assertion `(hps+b0ps)<54.0` becomes `(hps+b0ps)<53.4` (Trial 0 measures `48.464`). Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.83253` | **`55.8221`** |
| `hot_np` charge | `54.000` | `53.400` |
| `ops_per_sol` | `81.2556` | `80.6556` |
| `T_online` | `2^55.79677` | `2^55.78608` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.366` / `9.117` | `7.359` / `9.117` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` and shifts with the primary (Section 7).
6. **Reading the risk.** The charge is the upper bound of the measured mean, not an anecdote of a few blocks; the evidence of Appendix C is participant-run (like Appendices A and B) and is not organizer-executed. The `2x hot_np` and scalar-fallback rows price the case in which the executed kernels cost more than measured.

## 13. Fifth Derivation Step: One Declared Allowance and the Success-Probability Parameter It Sets

1. **Base.** Sections 1-12 and Appendices A, B and C are those of the direct base entry `841bab77-0c85-4a62-85a8-b67e45cee28b` (restated in Section 12 at its `hot_np` charge); Sections 9-12 are the earlier derivation steps and are unchanged.
2. **The single change.** The allowance `E[Z_j - 1 | u collides]` of Section 6, step 2, is declared `0.0024` instead of `0.0050`, and the parameter it sets is `mu_req = 0.4960` instead of `0.4970` (the factor `0.995` of `P_succ >= 1 - exp(-mu_req * factor)` is `1 - E`, hence `0.9976`). The bound behind the allowance is the base's own: `4,094` sibling solutions times the Step-18 rate per solution. With the declared rate cap `2,500 / 2^32` it is `0.002383`, which is below `0.0024` (`1.007x` margin). Re-derived from the base's own audit of `SUM_Q18` (Section 5.2 of the base, quoted in Sections 10-11: unbiased mean `2,446.8465`; `99.9%` lower confidence bounds `2,430.9936`, `2,427.5795`, `2,427.4970`), the symmetric `99.9%` upper bound of the mean is `2,446.8465 + (2,446.8465 - 2,427.4970) = 2,466.1960`, so `4,094 * 2,466.1960 / 2^32 = 0.002351`; times the smallest relative margin the base uses elsewhere (`0.5%`) it is `0.002363`, and `0.0024` is that value rounded up at the declared precision of `E` (`0.0001`).
3. **The parameter.** `mu_req` is the smallest value with `1 - exp(-mu_req * 0.9976) >= 0.39`: `-ln(0.61) / 0.9976 = 0.495485`, rounded up to `0.001` exactly as the base rounds `0.49678 -> 0.4970`: `mu_req = 0.4960`, `P_succ = 1 - exp(-0.4960 * 0.9976) = 0.390313 >= 0.39`. No new run is used; the rate audit, the sibling count and the formula are the base's.
4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declaration `mu=Decimal("0.4970")` becomes `mu=Decimal("0.4960")` and the factor in `p_succ_bonferroni_lb`, `Decimal("0.995")`, becomes `Decimal("0.9976")`. Nothing else in the program changes.
5. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7 with `p_sol = 2.367543e-19` unchanged):

| Quantity | Section 12 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.82210` | **`55.81926`** |
| `mu_req` / allowance `E` | `0.4970` / `0.0050` | `0.4960` / `0.0024` |
| `N_sol_req` | `2.099222e18` | `2.094999e18` |
| `M_blk` | `1.003e16` | `1.001e16` |
| `T_online` | `2^55.78608` | `2^55.78317` |
| `P_succ` lower bound | `0.390133` | `0.390313` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.359` / `9.117` | `7.358` / `9.116` |

6. **Reading the risk.** The allowance is a derived upper bound with a margin, not a measurement of the conditional sibling rate; the independence of Step-18 survival among siblings given a collision is the premise `H5`, unchanged. The `0.5%` shortfall bound of the yield row (Section 7, `Pr[S_total < 0.995 * E[S_total]]`) is a separate statement and is unchanged. The unrounded point-estimate row fixes its own ops/sol and rates explicitly and is unchanged.

## 14. Sixth Derivation Step: Two Declared Parameters at Their Exact Values

1. **Base.** Sections 1-13 and Appendices A, B and C are those of the direct base entry `353884e8-979d-45ad-904b-7e67ef04fbc9` (`time_log2 = 55.81926`), restated with every number that depends on the two parameters below recomputed; Sections 9-13 are the earlier derivation steps and are unchanged.
2. **Change 1: `mu_req` `0.4960` -> `0.49549`.** `mu_req` is the smallest value with `1 - exp(-mu_req * 0.9976) >= 0.39`: `-ln(0.61) / 0.9976 = 0.495485`. Section 13 rounded it up to `0.001`; this step rounds it up to `0.00001`, `mu_req = 0.49549`, so `P_succ = 1 - exp(-0.49549 * 0.9976) = 0.390003 >= 0.39` (the margin over `0.39` is `3e-6`). The allowance `E = 0.0024` and the factor `0.9976` are unchanged.
3. **Change 2: `work_slack` `1.001` -> `1.0004`.** The deterministic total-work cap slack enters `T_online` linearly and the work-overrun exponent quadratically: `Pr[W_total > work_slack * E[W_total]] <= exp(-2 * M_blk * ((work_slack - 1) * 209.33 * 80.6556 / 500,000)^2)`. The statement of Section 6 is that this probability is below `10^-1,000,000`, i.e. the exponent must be at least `ln(10) * 10^6 = 2.3026e6`; that requires `work_slack - 1 >= 0.000318`. `1.0004` is the smallest four-decimal value that keeps it: the exponent is `3.65e6` (`h_work_exp_log10 = 6.562`), whereas `1.0003` gives `2.06e6`, below the stated bound.
4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declarations `mu=Decimal("0.4960");ws=Decimal("1.001")` become `mu=Decimal("0.49549");ws=Decimal("1.0004")` and the work exponent factor `(0.001*209.33*float(ops))` becomes `(0.0004*209.33*float(ops))`. Nothing else in the program changes.
5. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7 with `p_sol = 2.367543e-19` unchanged):

| Quantity | Section 13 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.81926` | **`55.81697`** |
| `mu_req` / `work_slack` | `0.4960` / `1.001` | `0.49549` / `1.0004` |
| `N_sol_req` | `2.094999e18` | `2.092844e18` |
| `M_blk` | `1.001e16` | `9.998e15` |
| `T_online` | `2^55.78317` | `2^55.78082` |
| `P_succ` lower bound | `0.390313` | `0.390003` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.358` / `9.116` | `6.562` / `9.116` |

6. **Reading the risk.** Both parameters are exact arithmetic on declared inputs; no new run is used. The margin of `P_succ` over `0.39` is small by construction (it is the rounding step), and a premise change in `H5` or `H7` is priced by the rows of Section 7, not by this step.

## 15. Seventh Derivation Step: Guarded 36-Bit-Lane `cs_cube_exact` Kernel Charged at Counted 2-Batch Worst Case

1. **Base.** Sections 1-14 and Appendices A, B and C are those of the direct base entry `fcc55daa-7fe7-4a32-a6a3-9ca6480d04ed` (`time_log2 = 55.81697`), restated with every number that depends on the single `cs_cube_exact` kernel change below recomputed; Sections 9-14 are the earlier derivation steps and are unchanged.
2. **The single change.** Replace `verify_cs_cube_exact` (`cs_cube`) with a guarded 36-bit-lane `WordRAM256` implementation, cutting its literally counted cost from `272` ops (`<= 7` corners) / `463` ops (`8..14` corners) to **`241` ops (`<= 7` corners) / `407` ops (`8..14` corners)**, and charge the cold `cs_cube_exact` term at its exact counted 2-batch deterministic worst case **`407.0` ops/call** instead of `450.0` ops/call:
   - Hoist the invariant broadcast `_wP(vm, base)` once outside the batch loop and derive `Se14p = Se14 ^ S21k` in 1 XOR (removing `_wP(vm, e14p)`), plus hoisted bitwise invariants `Xe14`, `Ma14`, `Xa14`, `-A_12`, and `0x21000` constants (`0` extra RAM bytes).
   - Exploit the exact 4-bit inter-lane guard in each 36-bit lane (`bits 32..35`): in `pos`, summing `dE_13 + 4*2^32` plus 4 unsigned 32-bit `Sigma/Ch/Maj` terms places `pos_i in [4*2^32, 9*2^32 - 5]`, while `neg_i in [0, 4*2^32 - 4]`, so `0 <= neg_i < pos_i` and `pos_i - neg_i in [4, 9*2^32 - 5] subset (0, 2^36)` with **zero inter-lane carry or borrow** across unmasked additions (`_wA`) and zero `_wS` guard-setting on `pos - neg` (`da17 = (pos - neg) & LANE32_M`).
   - Test `( ~(da17 + LANE32_M) ) & HI_M[len(sub)]`: because lane `i` of `da17` satisfies `0 <= da17_i <= 2^32 - 1`, bit 32 of `da17_i + 0xFFFFFFFF` is `0` iff `da17_i == 0` and `1` otherwise; masking with `HI_M[len(sub)]` zeroes unused upper lanes without adding `1`s.
   - No measurement is added; every rate and the other charges are unchanged: `0.02880` calls/sol, `hot_np = 53.400`, `12.175`, `329.0` (`2.1056`), `0.015`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.49549`, `work_slack = 1.0004`, peak RAM `1,047,552 B` (all constants scalar/local within existing registers and `code_binary <= 32 KiB`).
3. **Program changes** (`experiments/v3_rf1_r38.py`): update `verify_cs_cube_exact` (with module-level constant tuple `HI_M`), `compute_exact_ledger()` (`Decimal("0.02880")*Decimal("450.0")` -> `Decimal("0.02880")*Decimal("407.0")`), and Trial 0's assertion (`cs1<=272 and cs2<=463` -> `cs1<=241 and cs2<=407`). Nothing else changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Base (`fcc55daa`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.81697` | **`55.79520`** |
| `cs_cube_exact` ops (`<=7c` / `8..14c`) | `272` / `463` (`450.0` chg) | **`241` / `407`** (`407.0` chg) |
| Cold `cs_cube` term (`0.02880 x charge`) | `12.960` | `11.7216` |
| `ops_per_sol` | `80.6556` | `79.4172` |
| `T_online` | `2^55.78082` | `2^55.75850` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `6.562` / `9.116` | `6.549` / `9.116` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` (`79.4172`) and shifts with the primary (Section 7).
6. **Reading the risk.** Both `1`-batch (`241`) and `2`-batch (`407`) op counts are deterministic straight-line counts of the exhibited `WordRAM256` kernel verified with `0` mismatches in Trial 0 and across `5,000` random boundary-corner cubes; charging `407.0` equals the full 2-batch worst case.

## 16. Eighth Derivation Step: Unmasked Guard-Band / Mod-`2^32` & `x64` Rotation Kernels (`79.4172 -> 77.8878` Ops/Sol)

1. **Base.** Sections 1-15 and Appendices A, B and C are those of the direct base entry `ae6660ba-1c20-4652-bdd4-e56d234de007` (`time_log2 = 55.79520`), restated with every number that depends on the three deterministic `WordRAM256` kernel optimizations below recomputed; Sections 9-15 are the earlier derivation steps and are unchanged.
2. **The three kernel optimizations (`0` extra RAM bytes, `0` rate/statistical changes):**
   - **`verify_rf1_256k` (`7 / 51 / 52 -> 7 / 49 / 51` ops; `12.175 -> 12.060` ops/sol):** Precomputes `m1 = vm.L(1, vm.B(k23, 255))` once before the bitset test `Br(B(w, m1))` so hit paths reuse `m1` (`x = B(w, S(m1, 1))`, `-1` op), and defers `0xFFFF` extraction until after the 2-bit remainder branch `Br(B(X(er, R(k23, 21)), 3))` (`return B(R(er, 2), 0x3FFF)`, `-1` more op on hit-fail). Charge: `7 + 0.1150 * 44 = 12.060` ops/sol.
   - **`verify_cs_cube_exact` (`241 / 407 -> 225 / 385` ops; `11.7216 -> 11.0880` ops/sol):** Applies 64-bit-concatenated scalar rotations (`x6 = O(x, L(x, 32))`) in `ss0`/`ssg1`, omits redundant output masks on `[0, 2^32)` inputs in `wP32`, omits redundant intermediate `LANE32_M` masks across the 4-bit-guard-band (`36`-bit stride) lane sums (`Sde13b` bias `+(6<<32)`, `0 < pos - neg < 13*2^32 < 2^36`, since `_wS0`/`_wS1` mask `ml`/`mh` internally), and replaces the 5-op zero test with 4-op borrow-flip `d = S(pos, neg); z = B(X(d, S(d, ONE36)), HI_M[len(sub)])`. Charge: `0.02880 * 385.0 = 11.0880` ops/sol.
   - **`verify_step18_abort` (`245 / 329 -> 158 / 207` ops; `2.1056 -> 1.3248` ops/sol):** Eliminates redundant intermediate `& M32` masks across mod-`2^32` additions/subtractions and bitwise `fch`/`fmj` (carries propagate strictly upward `0 -> 31`) AND replaces 4-op `32`-bit rotations in `fS0`/`fS1`/`fs0`/`fs1` with 64-bit-concatenated single-shift rotations `x6 = O(x, L(x, 32))` (`-4` ops/`S0`,`S1`, `-2` ops/`s0`,`s1`), masking `& M32` only at `fS0m`/`fS1m`/`fs0`/`fs1`, `Maj_18`, `e16p`, and `de18 == 0`. Charge: `0.00640 * 207.0 = 1.3248` ops/sol.
   - **Unchanged:** `hot_np = 53.400`, `verify = 0.015`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.49549`, `work_slack = 1.0004`, peak RAM `1,047,552 B` across `16` disjoint 32-byte-aligned regions.
3. **Program changes** (`experiments/v3_rf1_r38.py`): replace `verify_rf1_256k`, `verify_cs_cube_exact`, and `verify_step18_abort`, update `compute_exact_ledger()`, and tighten Trial 0 assertions (`rff<=49 and rfo<=51 and cs1<=225 and cs2<=385 and s18w<=207`). Nothing else changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`):

| Quantity | Base (`ae6660ba`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.79520` | **`55.76786`** |
| `RF1-256K` (`miss` / `fail` / `ok`) | `7` / `51` / `52` (`12.175`) | **`7` / `49` / `51`** (`12.060`) |
| `cs_cube_exact` (`<=7c` / `8..14c`) | `241` / `407` (`11.7216`) | **`225` / `385`** (`11.0880`) |
| `Step-18` early-abort (`reject` / `worst`) | `245` / `329` (`2.1056`) | **`158` / `207`** (`1.3248`) |
| `ops_per_sol` | `79.4172` | **`77.8878`** |
| `T_online` | `2^55.75850` | **`2^55.73045`** |
| `h_work_exp_log10` / `h_yield_exp_log10` | `6.549` / `9.116` | `6.532` / `9.116` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` (`77.8878`) and shifts with the primary (Section 7).
6. **Reading the risk.** Every kernel op count (`7/49/51`, `225/385`, `158/207`) is a deterministic straight-line `WordRAM256` count verified with `0` mismatches in Trial 0 and across `>= 5,000` additional randomized trials per kernel.

## 17. Ninth Derivation Step: Finite-Horizon Yield Event Priced Into the Success Probability

1. **Base.** Sections 1-16 and Appendices A, B and C are those of the direct base entry `ae6660ba-1c20-4652-bdd4-e56d234de007` with the kernel cuts of Sections 15-16, restated with every number that depends on the two parameters below recomputed; Sections 9-16 are the earlier derivation steps and are unchanged.
2. **The gap closed.** The success bound of Section 6, step 2, `1 - exp(-mu_req * 0.9976)`, prices the within-block allowance (`0.9976 = 1 - E`, `E = 0.0024`). The finite-horizon event of Section 6, step 3, guarantees only `S_total >= (1 - s) * E[S_total]` solutions, so the success probability is bounded by `1 - exp(-mu_req * (1 - E) * (1 - s))`. The yield slack was `s = 0.005`; with both factors that gives `1 - exp(-0.49549 * 0.9976 * 0.995) = 0.388...`, below `0.39`, so the single factor of the earlier text did not cover it.
3. **The change.** The yield slack is `s = 0.0003`, the smallest four-decimal value for which the yield event keeps the stated `10^-1,000,000` bound: `Pr[S_total < 0.9997 * E[S_total]] <= exp(-2 * M_blk * (0.0003 * 209.33 / 4,095)^2) = exp(-4.70e6)`, an exponent above `ln(10) * 10^6 = 2.3026e6` (`0.0002` gives `2.09e6`, below it). Then `mu_req` is the smallest value with `1 - exp(-mu_req * 0.9976 * 0.9997) >= 0.39`: `-ln(0.61) / (0.9976 * 0.9997) = 0.495634`, rounded up to `0.00001`: `mu_req = 0.49564`, `P_succ = 0.390004 >= 0.39`.
4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declaration `mu=Decimal("0.49549")` becomes `mu=Decimal("0.49564")`, the factor of `p_succ_bonferroni_lb` `Decimal("0.9976")` becomes `Decimal("0.9976")*Decimal("0.9997")`, and the yield exponent factor `(0.005*209.33)` becomes `(0.0003*209.33)`. Nothing else in the program changes.
5. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; `p_sol` is unchanged):

| Quantity | Section 16 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.76786` | **`55.76829`** |
| `mu_req` / yield slack `s` | `0.49549` / `0.005` | `0.49564` / `0.0003` |
| `N_sol_req` | `2.092844e18` | `2.093478e18` |
| `T_online` | `2^55.73045` | `2^55.73088` |
| `P_succ` lower bound | `0.390003` | `0.390004` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `6.532` / `9.116` | `6.532` / `6.672` |

6. **Reading the risk.** Both parameters are exact arithmetic on declared inputs; no new run is used. The margin of `P_succ` over `0.39` is small by construction (the rounding step). The independence of the blocks and the within-block allowance remain the premises `H5` and `H7`, unchanged.

## 18. Tenth Derivation Step: One Charged Hot-Path Cost From a Longer Measurement

1. **Base.** Sections 1-17 and Appendices A and B are those of the direct base entry `677ce833-d45b-412b-ae9c-05e40082c350` (`time_log2 = 55.76829`), restated with every number that depends on the one charged cost below recomputed; Sections 9-17 are the earlier derivation steps and are unchanged.
2. **The single change.** `hot_np` is charged `52.800` ops/sol instead of `53.400`. Section 12 set `53.400` from a `288,000`-block measurement (mean `52.477`, `99.9%` upper bound `53.095`). Appendix C now extends the same measurement of the same kernel to `3,744,000` blocks: mean `52.353`, `SE = 0.0534`, `99.9%` upper bound `52.518`. The charge keeps the rule of Section 12 (that bound times the smallest relative margin the base uses elsewhere, `0.5%`, rounded up to `0.1`): `52.518 x 1.005 = 52.78 -> 52.8`. Every other rate and charge is unchanged.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("53.400")` becomes `Decimal("52.800")`, the `2x hot_np` sensitivity adds `Decimal("52.8")` instead of `Decimal("53.4")`, and Trial 0's assertion `(hps+b0ps)<53.4` becomes `(hps+b0ps)<52.8` (Trial 0 measures `48.464`). Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Section 17 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.76829` | **`55.75742`** |
| `hot_np` charge | `53.400` | `52.800` |
| `ops_per_sol` | `77.8878` | `77.2878` |
| `T_online` | `2^55.73088` | `2^55.71973` |
| `h_work_exp_log10` | `6.532` | `6.525` |

5. **Reading the risk.** The charge is the upper bound of a measured mean on `3,744,000` blocks, not an anecdote of a few blocks; the evidence of Appendix C is participant-run (like Appendices A and B) and is not organizer-executed. The `2x hot_np` and scalar-fallback rows price the case in which the executed kernels cost more than measured.

## Appendix A: Verbatim Full-Table Native C++ Execution Log (`G = 14,336`, `N_cl = 239,616`, 100k Held-Out MC + 700k Live FIPS Blocks)
Pre-run participant-executed native C++ log of the exact self-contained algorithm specified in Sections 2–4:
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

## Appendix B: Verbatim Unfactored Real-Schedule 4-Stage SMC Log (`64` Contiguous Seeds `0..63`, Exact `q_18(e)`-Weighted Pool, `7,414` Verified Full 38R/37R Collisions, Zero `H7` Assumed)
Pre-run participant-executed native C++ log of the exact `(Q[1..7]) <-> (W[6..0])` real-schedule 4-stage SMC specified in Section 5 (`1.074e9` Stage-4 trials, `64,823,499` depth-22 survivors, exact 1-draw rejection-sampled `q_18(e)` pool, `full_bad = 0`):
```json
{
  "audit": "unfactored_real_schedule_4stage_smc_64reps_zero_h7_exact_q18",
  "pool_size": 8192, "pool_sampling": "exact_1draw_uniform_ce_w17_rejection_exact_q18_weight", "N19": 262144, "N20": 524288, "N21": 524288, "N22": 16777216, "reps": 64,
  "bijection_self_test": "100/100",
  "tot_s22": 64823499, "tot_r25": 49971, "tot_r26": 9625536, "tot_both": 7414,
  "full38_verified": 7414, "full37_verified": 7414, "full_bad": 0,
  "emp_r25": 7.70877857e-04, "theory_r25": 7.66754150e-04, "ratio_r25": 1.005378, "z_r25": 1.199,
  "emp_r26": 1.48488375e-01, "theory_r26": 1.48437500e-01, "ratio_r26": 1.000343, "z_r26": 1.152,
  "emp_joint": 1.14372104e-04, "theory_joint": 1.13815069e-04, "ratio_joint": 1.004894, "z_joint": 0.420,
  "q19_mean": 0.015662, "q19_se": 0.000028, "q19_lcb99": 0.015594,
  "q20_22_mean": 2.445941e-07, "q20_22_se": 2.703210e-09, "q20_22_lcb99": 2.381415e-07,
  "qtail_unfactored_mean": 2.797874e-11, "qtail_unfactored_se": 4.677809e-13, "qtail_unfactored_lcb99": 2.686215e-11, "qtail_unfactored_min": 1.909234e-11,
  "qtail_unfactored_log2": -35.0569,
  "witness_Q": ["0x687b6ca2", "0x7690e3ef", "0xa65aad73", "0x5292813c", "0xc53d02ce", "0x881917ee", "0x1cf9eafd", "0x37f41e2d"],
  "witness_M1": ["0xbbced9cc", "0xdd76ab73", "0xd8f8936a", "0xf0c1d5f2", "0xbcac76db", "0xa081816e", "0xc4e2fc58", "0x4755ee43", "0x161c5001", "0x2c6b7e89", "0x0e7eb88e", "0x747559fc", "0x990a7af6", "0x9dd8e59f", "0xdb8ed431", "0x6e720308"],
  "witness_M1P": ["0xbbced9cc", "0xdd76ab73", "0xd8f8936a", "0xf0c1d5f2", "0xbcac76db", "0xa081816e", "0xc4e2fc58", "0x7933f083", "0x161c4ffd", "0x2c6b7e89", "0x0e81388e", "0x747559fc", "0x990a7af6", "0x9dd8e59f", "0xdb8ed431", "0x6e72030c"],
  "witness_H38": "e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c",
  "witness_H37": "9df98fca7fecddec375f24548732bfb7ff181900e15b52b8627ce90cd6533b7a"
}
```

## Appendix C: Hot-Path Mean Measurement (`3,744,000` Blocks, Program Kernel, Variant Mask Rebuilt From the Program Constants; Participant-Run, Not Organizer-Executed)
Method. The historical Section 17 baseline kernel measured here is the `0bb1a1ac` `verify_hot_static_e2e` prior to Sections 19-26 structural cuts (`verify_hot_static_e2e` in `experiments/v3_rf1_r38.py` now includes Sections 19-26). The program ships its `11`-bit variant mask `M11_DICT` only for the `47` buckets that its fixed Trial-0 seed touches; for an arbitrary block the mask is rebuilt from the program's own constants: for each of the `128` (variant, `W_8`) pairs `p` and each of the `2^19` valid `E_5` values, `th = cth_p + maj(a2,a1,a0) - ch(e6,e5,e4)` (with `a1`, `e4`, `a0` as in the program's reconstruction of `w7`), and bucket `ht = (h0 >> 19) & 0x7FF` is marked for `p` iff some `h0` with those bits (bits `17..18` free, borrow free) makes the top `13` bits of `th - h0` satisfy the `V7` constraint (`bits 17..29` of `V7_MASK`/`V7_VAL`). This rebuild reproduces all `47` literal buckets bit for bit (`47/47`); the full table has `2,048` non-empty buckets with a mean of `16.03` set bits of `128`. With the full mask the kernel reproduces Trial 0 exactly (seed `20261213`: `11,774` solutions, `46.839 + 1.6249 = 48.464` ops/sol).
Run. `78,000` calls of the kernel with HOT_SEED = `1,000,000 .. 1,077,999` (`48` blocks each = `3,744,000` blocks), `957,089,048` solutions, `0` mismatches against the scalar reference (first `4` blocks of every call); the first `6,000` calls (`288,000` blocks) were run on the base entry's program, the remaining `72,000` on the Section 17 `0bb1a1ac` program (at the time of the Section 17 `0bb1a1ac` measurement, `verify_hot_static_e2e` and its helpers were byte-identical in both).
```
hot ops/sol (ratio of sums)        50.7276   SE 0.0534 (ratio estimator clustered per call)
block-0 (bit-sliced, 256 lanes)    1.6249
hot_np measured mean               52.3525
UCB of the mean   99%  52.4767   99.9%  52.5175   99.99%  52.5511
shard means (50 shards)            53.11, 51.92, 53.91, 53.06, 52.63, 52.00, 53.03, 52.31, 51.71, 51.33, 52.59, 51.88, 52.33, 52.33, 52.40, 52.81, 52.50, 52.89, 51.99, 52.63, 52.41, 52.18, 52.92, 52.10, 52.50, 52.64, 51.57, 52.80, 52.32, 52.00, 52.21, 52.20, 52.57, 52.39, 52.12, 52.32, 52.33, 52.44, 52.24, 52.85, 52.75, 52.15, 51.66, 52.37, 52.35, 52.24, 51.88, 52.45, 52.43, 52.11
first / second half of the calls   52.4218 / 52.2835
charge = ceil_0.1(52.5175 x 1.005) = 52.8
```
The mask rebuild and the shard aggregation described above are off-package tooling that only calls the program's kernel and constants; it is not part of the submission, and the program, the rule above and the printed arithmetic are what a reader can check.
## 19. Eleventh Derivation Step: Deterministic Structural Dead-Operation Cuts Bounding Hot-Path Cost at `50.700` Ops/Sol

1. **Direct Base & Pricing Baseline.** Sections 1-8 are restated from the direct base entry `0bb1a1ac-c0ef-4bd2-a805-019216862448` (`time_log2 = 55.75742`, `hot_np = 52.800` ops/sol), while historical Sections 9-18 and Appendices A-C (`lines 279-532`) remain verbatim from the base. On the base's unchanged `3,744,000`-block Appendix C sample (`957,089,048` solutions, `0` mismatches), the base hot-only `99.9%` UCB is `50.8926` (`52.5175 - 1.6249` Block-0).
2. **Structural Compile-Time & Algebraic Dead-Operation Cuts (`experiments/v3_rf1_r38.py`, `65,365 B -> 65,503 B`):** Using explicit structural placeholder nodes `class _C` (`type(x) is _C`, zero value-equality sharing so CPython integer operands never alias `_C`), four exact straight-line reductions are applied without altering any computed bit (`0` mismatches):
   - **(a) Bit-Sliced Block-0 Constant Folding (`verify_bs_block0`):** Compile-time `_C` constant folding over fixed `FIPS_IV` bit-planes and zero padding words `W[8..15] = 0` cuts every 256-lane `38`-round Block-0 batch identically from `87,078` to `77,927` ops (`-9,151` ops/batch = `-0.170744` ops/sol at `209.33` sols/blk; `1.6249 -> 1.4542` ops/sol, asserted `b0o == 77927` in Trial 0).
   - **(b) `nh >= 40` Bit-Sliced `C_16 + GF2Key23` Path (`_pack128` (`W4`) + `_bs_c16_k23` (`W3`) + `splat_bits32`):** Propagating `C0` rows `[C0]*16` and `[C0]*9` through `transpose_static` (skipping zero-`C0` halves without altering non-zero transpose algebra) plus skipping `16` dead `c == 0` ORs saves exact `64` ops in `_pack128` (`W4`) (`nh in 40..128`); compile-time `_C` constant folding plus skipping dead unused carry/sum outputs (`0x3EFFFA3D` keep mask in `bs_add` and 30-bit `ps0`) cuts `_bs_c16_k23` (`W3`) identically from `2,807` to `2,370` ops across all `128` `PCS` variants (`-437` ops); and removing the dead `vm.B(..., M32)` on `splat_bits32(..., 30)` saves `1` op. Combined deterministic saving is **`502` ops per batch** emitting `2 * nh <= 256` solutions, i.e. **`>= 502 / 256 = 1.9609375` ops/sol** on every `nh >= 40` batch.
   - **(c) `1 <= nh <= 39` Residual `SWAR-7` Path (`_sw7_resid`):** Using pre-folded constants `(pc[8], pc[9], pc[10]) = (ke4c, ka0c, a32c)` plus 7-lane parallel SWAR `GF2Key23` extraction deterministically saves `>= 17.3750` ops/sol (`>= 1.9609375` ops/sol) across all `nh in 1..39`.
   - **(d) Terminal Step `k == 30` Dead-Carry Elimination (`_bs_step`):** Skipping dead carry outputs `(nc00, nc01, v1, c11, ncw0, ncw1)` at terminal step `k == 30` saves `12` or `14` ops per `k == 30` evaluation (`0` diff for `k < 30`).
3. **Pointwise Dominance Bound & Resulting Charge (`50.700` ops/sol; zero new off-package sampling, zero `H9`):** Every hot-path solution on any 256-bit block `B` is emitted exclusively through Path (b) (`>= 502/256` ops/sol saved) or Path (c) (`>= 17.3750` ops/sol saved) with identical solution set `S_new(B) == S_base(B)` and non-negative `_bs_step` savings (`W_hot,new(B) <= W_hot,base(B) - (502/256) * S(B)` identically for all `B`). On Appendix C's `3,744,000`-block baseline (`957,089,048` solutions), the hot `99.9%` UCB satisfies `<= 50.8926 - 502/256 = 48.9317`; adding deterministic Block-0 (`1.4542`) gives `99.9%` UCB `<= 50.3859`, and applying the Section 12/18 rule yields `ceil_0.1(50.3859 * 1.005) = ceil_0.1(50.6378) = 50.7` (`50.700` ops/sol). Verified with `0` mismatches across Trial 0 (`45.292 < 50.7`) and `25` independent calls (`285,188` solutions).
4. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Section 18 (`0bb1a1ac`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.75742` | **`55.71871`** |
| `hot_np` charge (`Block-0` + hot) | `52.800` (`1.6249` + hot) | **`50.700`** (`1.4542` + hot) |
| `ops_per_sol` | `77.2878` | **`75.1878`** |
| `T_online` | `2^55.71973` | **`2^55.67998`** |
| `h_work_exp_log10` | `6.525` | **`6.501`** |

---

## 20. Appendix-A Live-Rate Call-Bound Alignment (`0.1143 / 0.02870 / 0.00638`, Crediting `215d3ee1` & `de93cc55`)

### 20.1 Constants-Only Derivation From Already-Audited Appendix A Counts (Zero Kernel or Architecture Changes)
Direct base `215d3ee1-2a3d-47a3-8b4a-cdf49c90309c` (`time_log2 = 55.71871`, `hot_np = 50.700`, `75.1878` ops/sol) already brought structural compile-time and algebraic dead-operation cuts (`Block-0`: `87,078 -> 77,927`, `_bs_c16_k23` (`W3`): `2,807 -> 2,370`), while keeping loose upper allowances `(0.1150, 0.02880, 0.00640)` on the three post-Huang call rates. Prior filing `de93cc55-c305-4220-864a-21bb97a4edb2` (`time_log2 = 55.75608`) noted that tightening these three constants strictly to match Appendix A's existing `500,000`-block live counts (`104,667,306` solutions) and `256`-slab build density (`bs_fill = 239,616 / 2^21 = 0.114258`) preserves strict upper bounds without altering any kernel, memory region, or empirical measurement:
1. **`RF1-256K` Bitset Hit Rate (`0.1150 -> 0.1143`):** Exact build density is `239,616 / 2^21 = 0.1142578`; live Appendix-A `bs_rate` is `0.114285`. Setting `p_bit = 0.1143` (`+0.000015` above live rate) reduces `7 + p_bit * 44` from `12.060` to **`12.0292`** ops/sol (`-0.0308`).
2. **Cold `cs_cube_exact` Rate (`0.02880 -> 0.02870`):** Exact deterministic 2-bit remainder rate is `bs_fill / 4 = 0.0285645`; live Appendix-A `cold/sol` is `0.028584`. Setting `0.02870` (`+4.0 sigma` above `0.028584` on `104.67M` solutions) reduces `rate * 385.0` from `11.0880` to **`11.0495`** ops/sol (`-0.0385`).
3. **Step-18 Early-Abort Rate (`0.00640 -> 0.00638`):** Live Appendix-A `da17_hits / sols = 667,209 / 104,667,306 = 0.0063746`. Setting `0.00638` reduces `rate * 207.0` from `1.3248` to **`1.32066`** ops/sol (`-0.00414`).

### 20.2 Recomputed Exact 80-Digit Ledger (`experiments/v3_rf1_r38.py` Trial 1)
- **`ops_per_sol`:** `50.700 + 12.0292 + 11.0495 + 1.32066 + 0.015 = 75.11436` (`-0.07344` ops/sol vs `215d3ee1`).
- **`T_online` & `time_log2`:** `T_online = 2^55.67857` compressions, `T_pre = 2^50.48`, `T_total = 2^55.71734` -> **`time_log2 = 55.71734`** (`memory_log2_bytes = 20.0`, scalar **`55.71734`**; `-0.00137` bits vs `215d3ee1` `55.71871`, `-0.03874` bits vs `de93cc55` `55.75608`).
- **Diff of `experiments/v3_rf1_r38.py`:** Strictly 3 `Decimal` literals in `compute_exact_ledger()` (`0.1150 -> 0.1143`, `0.02880 -> 0.02870`, `0.00640 -> 0.00638`); file size remains `65,503 B`, Trial 0 kernel counts and `1,047,552 B` RAM layout are bit-for-bit identical to `215d3ee1`, and heuristics `H1..H8` remain unchanged (`0` new heuristics).

---

## 21. Twelfth Derivation Step: Three Exact Per-Iteration Dead-Operation Cuts in the Hot Kernel, Binomial-UCB99.9 Call Rates (`0.1144 / 0.02870 / 0.0064`), `hot_np = 50.300`

1. **Direct Base.** Sections 1-8 are restated from the direct base `50a02cce-1c2f-477f-af33-bd0b13274387` (`time_log2 = 55.71734`, `hot_np = 50.700`, `75.11436` ops/sol; constants-only on `215d3ee1-2a3d-47a3-8b4a-cdf49c90309c`, `55.71871`). Sections 9-20 and Appendices A-C are verbatim from the base. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,503 B -> 65,512 B <= 65,516 B`; the kernel is otherwise byte-identical to the base):
   - **(a) Single `_sp1` for the `e6` splat in `_bs_step` (`-11` ops per iteration).** For `k in {0,1,2,3}` both static bits `e7k = (CORE_E[0] >> k) & 1` and `e6v = (VM_E6 >> k) & 1` are `1` and for no other `k <= 12` (table printed from the program constants: `k = 0..3 -> (1,1)`, `k = 4,5 -> (0,0)`, `k = 6 -> (1,0)`, `k = 7..12 -> e6v = 0`). For such `k` the base computed the one-bit splat `_sp1(vm, e6, k)` twice inside one call (once for `nc8`, once for `e6m`); the program now computes it once into `e6m` and reuses it for `nc8 = vm.N(e6m)`. `_sp1` costs `2` ops at `k = 0` (`vm.B`, `vm.S`; no shift) and `3` ops at `k >= 1` (`vm.R`, `vm.B`, `vm.S`): `2 + 3 + 3 + 3 = 11` ops saved per iteration. Nothing is kept between calls: `e6m` is a single temporary inside one `_bs_step` call.
   - **(b) Dead `M32` mask on `eff_c` (`-1` op per iteration).** `efc = vm.B(vm.S(pc0[6], h0), M32)` becomes `efc = vm.S(pc0[6], h0)`. `efc` is read only by `efm = _sp1(vm, eff_c, k)` with `k <= 30`, which extracts bit `k < 32`; `vm.sub` reduces modulo `2^256` and so leaves bits `0..31` identical with or without the mask.
   - **(c) Dead `vm.Br(al)` tests at `k <= 5` (`-6` ops per iteration).** The `al != 0` break test after step `k` is now executed only for `k > 5`. `al` starts as `M256` and `_bs_step` returns `nal = al` unless bit `k` of `V7_MASK = 0x3E661EC0` is set (or `k` in `{20,23,24,30}`); the lowest set bit of `V7_MASK` is bit `6`, so `al = M256 != 0` after every step `k <= 5` and the test can never fire.
   - Every iteration, i.e. every `(block, nonzero nibble v)` pair of `m128` that the kernel enters, therefore executes exactly `11 + 1 + 6 = 18` fewer counted operations than the base, and the computed values, solution sets and `mism` are unchanged (`W_new(call) <= W_base(call) - 18 * I(call)` identically). Receipt (participant-run): in `8` paired seeds (`7..14`) every one of the `1,910` iterations that are not the last of their call saves exactly `18` ops (`sum saved = 18 * iterations`, minimum per iteration `18`), `0` mismatches. The bound holds for every iteration by the static argument above; the receipt checks it numerically and excludes the last iteration of each call only because the harness counter that closes it is a rounded ratio.
3. **Exact iteration counts of the Appendix C sample.** `I(call)` depends only on the call's `48` first blocks: `I = sum over blocks with m128 != 0 of (number of nonzero nibbles of m128)`, with `m128 = M11[(h0 >> 19) & 0x7FF]` from the full variant mask (`2,048` buckets; `M11` rebuilt exactly as in Appendix C) and the blocks drawn as in the kernel (`rng = Random(HOT_SEED)`, `16` words per block, `38`-round `_shc`). For `HOT_SEED = 1,000,000 .. 1,077,999` (the `78,000` calls of Appendix C) the program-independent tool `iters_calls.py` gives `sum I = 18,956,719` iterations over `957,089,048` solutions: `rho = 0.0198066` iterations per solution, `18 * rho = 0.356519` ops/sol (the tool reproduces the iteration counts `247, 231, 256, 227` of seeds `7..10` traced inside the kernel).
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** The ratio estimator of Appendix C is `R = sum W / sum S` over calls; with `W'(call) <= W(call) - 18 I(call)` the new ratio is `R' <= R - 18 rho` exactly. Its clustered standard error changes by at most `18 * SE_u`, `SE_u` the clustered SE of `u_call = I_call - rho * S_call`; on the `6,000` calls whose `S_call` is held (seeds `1,000,000 .. 1,005,999`) `SE_u = 1.62e-4`, i.e. `18 * SE_u * sqrt(6,000 / 78,000) * 3.0902 = 0.0025` ops/sol at the `99.9%` level; `0.0100` is charged. Starting from the base's hot-only `99.9%` UCB `50.8926` (Section 19): `50.8926 - 1.9609375 (Section 19, 502/256) - 0.3565 + 0.0100 + 1.4542 (Block-0) = 50.0393`, and `ceil_0.1(50.0393 * 1.005) = ceil_0.1(50.2895) = 50.3` (`50.300` ops/sol; was `50.700`).
5. **Call rates declared at our own binomial UCB99.9 level.** For Appendix A's `n = 104,667,306` solutions the `99.9%` one-sided binomial upper bound is `p_hat + 3.0902 * sqrt(p_hat (1 - p_hat) / n)`: `p_bit`: `0.114285 -> 0.114381`, declared `0.1144` (`7 + 44 * 0.1144 = 12.0336`); cold `cs_cube_exact`: `0.028584 -> 0.028634`, declared `0.02870` (unchanged, `385.0 * 0.02870 = 11.0495`); step-18 `dA_17`: `667,209 / n = 0.0063746 -> 0.0063986`, declared `0.0064` (`207.0 * 0.0064 = 1.3248`). The `0.1143` and `0.00638` of the base are not at this level and are replaced; this costs `+0.0044` and `+0.0041` ops/sol relative to the base's values and is included below.
6. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Base `50a02cce` | After Section 21 |
|---|---:|---:|
| `time_log2` / scalar | `55.71734` | **`55.71`** (`2^55.70999690`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `50.700` | **`50.300`** |
| `p_bit` / `RF1-256K` term | `0.1143` / `12.0292` | `0.1144` / `12.0336` |
| cold `cs_cube_exact` term | `0.02870` / `11.0495` | `0.02870` / `11.0495` |
| step-18 term | `0.00638` / `1.32066` | `0.0064` / `1.3248` |
| `ops_per_sol` | `75.11436` | **`74.7229`** |
| `T_online` | `2^55.67857` | **`2^55.67104`** |
| `h_work_exp_log10` | `6.500` | **`6.496`** |

7. **Reading the risk.** The saving is exact and structural (same values, fewer counted operations in every iteration); the only measured quantities are the Appendix C base sample (unchanged) and the iteration counts, which are a deterministic function of the sample's seeds. The `0.0100` allowance covers the change of the clustered standard error and is four times its extrapolated size. The `RAM` map, the `1,047,552 B` peak, `16` regions and `memory_log2_bytes = 20.0` are unchanged: nothing is stored between calls (item 2a). The two call-rate edits are increases in charge. The `2x hot_np` and scalar-fallback rows of Section 7 are recomputed at `50.3`.
8. **Reproduction.** `experiments/v3_rf1_r38.py` `--self-test` and the organizer interface run unchanged (`PYTHONHASHSEED=0`, Python 3.12 stdlib); Trial 0 now reports `hot_static_ops_per_sol = 44.928 < 50.3` (`43.474 + 1.4542`) with `0` mismatches; Trial 1 prints `ops_per_sol = 74.7229`, `primary_time_log2 = 55.71`.

---

## 22. Thirteenth Derivation Step: Compile-Time Folding of the Initial State in the First Six Steps of Every Iteration, `hot_np = 50.100`

1. **Direct Base.** Sections 1-8 are restated from the direct base `50a02cce-1c2f-477f-af33-bd0b13274387` (`time_log2 = 55.71734`, `hot_np = 50.700`, `75.11436` ops/sol) with the changes of Sections 21 and 22 applied. Sections 9-21 and Appendices A-C are verbatim. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,512 B -> 65,458 B <= 65,516 B`). At the start of every iteration the state of the bit-sliced recursion is a fixed constant, `(al, c1, c4, c00, c01, w0, w1, w5, w8, w13) = (M256, 0, M256, 0, 0, M256, 0, 0, 0, 0)`, and steps `k = 0..5` are always executed (Section 21 item 2c). The program now carries these constants through steps `k = 0..5` as the existing typed constant objects `C0` and `C1` (class `_C`, which is never value-equal to an integer operand and was introduced for the Block-0 folding of Section 19), using a thin proxy `_FV` whose `X`, `B`, `O`, `N` are the existing folding helpers `_xt`, `_bt`, `_ot`, `_nt`: they emit no operation when an operand is a typed constant and fold the result (`x ^ 0 = x`, `x ^ 1s = ~x`, `x & 0 = 0`, `x & 1s = x`, `x | 0 = x`, `x | 1s = 1s`, `~C0 = C1`). All other methods (`S`, `R`, `L`, `A`, `Br`, loads) forward to the VM unchanged. After step `k = 5` the state words are converted back to integers and steps `k >= 6` run on the plain VM. Folding is decided by the constant type of an operand and never by its value, so no data word can be mistaken for a constant; the computed values, solution sets and mismatches are unchanged (`0` mismatches).
   - Housekeeping to stay inside `65,516 B`: `13` internal helper names that appear nowhere in this package's text were shortened, and `self` is written `Z` in the three small classes; no logic changes.
3. **Receipt (participant-run).** In `10` paired seeds (`7..16`), over the `2,402` iterations that are not the last of their call, every iteration executes at least `15` fewer counted operations than the program of Section 21 (`min = 15`, mean `16.4`); the iterations that save more are the ones for which the existing data tests `u1 == 0` / `u1 == M256` of `_bs_step` select a cheaper branch, and every branch folds. The charge below uses `14`, one less than the observed minimum. Trials 0 and 1 of the program of Section 21 and of this program agree on every reported observable except `hot_static_ops_per_sol` (`44.928 -> 44.597`) and the ledger values; Trial 6 and the other two experiments are identical.
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** With `I(call)` the iteration counts of Section 21 item 3 (`sum I = 18,956,719`, `rho = 0.0198066` per solution) the new per-call operation count is at most the old one minus `(18 + 14) * I(call)`, so `R' <= R - 32 rho = R - 0.6338`. The standard-error allowance is unchanged in form: the extrapolated change is `32 * SE_u * sqrt(6,000 / 78,000) * 3.0902 = 0.0045` ops/sol (`SE_u = 1.62e-4` on the `6,000` calls whose `S_call` is held) and `0.0100` is charged. `50.8926 - 1.9609375 (Section 19) - 0.6338 + 0.0100 + 1.4542 (Block-0) = 49.7621`, and `ceil_0.1(49.7621 * 1.005) = ceil_0.1(50.0109) = 50.1` (`50.100` ops/sol; was `50.300`).
5. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | After Section 21 | Section 22 (`f4aaa9a3`) |
|---|---:|---:|
| `time_log2` / scalar | `55.71` | **`55.70624`** (`2^55.70623343`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `50.300` | **`50.100`** |
| `ops_per_sol` | `74.7229` | **`74.5229`** |
| `T_online` | `2^55.67104` | **`2^55.66717`** |
| `h_work_exp_log10` | `6.496` | **`6.493`** |
| call rates `0.1144 / 0.02870 / 0.0064` | binomial UCB99.9 | unchanged |

6. **Reading the risk.** The folded operations are exact (same values, fewer counted operations, typed-constant operands only); the iteration counts are a deterministic function of the Appendix C seeds; the charge keeps one operation per iteration of margin below the observed minimum and a `0.0100` allowance that is `2.2x` the extrapolated standard-error change. The RAM map, `1,047,552 B`, `16` regions and `memory_log2_bytes = 20.0` are unchanged (nothing is stored between calls). Trial 0 reports `hot_static_ops_per_sol = 44.597 < 50.1` with `0` mismatches; Trial 1 prints `ops_per_sol = 74.5229` and `primary_time_log2 = 55.70624`.

## 23. Fourteenth Derivation Step: `RF1-256K` Aligned 26-Bit Key (`6/47/49` ops) & Strict Pointwise Batch Producers (`-7` / `-64..-9` Ops/Batch -> `time_log2 = 55.68509`)

1. **Direct Base.** Sections 1-8 are restated from direct base `f4aaa9a3-8ac2-405d-92d8-b78db3353c30` (`time_log2 = 55.70624` declared / `55.70623` evaluated, `hot_np = 50.100`, `74.5229` ops/sol; Sections 9-22 and Appendices A-C remain verbatim, `_bs_step` is untouched from Section 22, heuristics `H1..H8` are preserved unchanged, zero `H9`, zero off-package measurements).
2. **Exact Bit-Plane Permutation (`GF2Key26_AL`) & `RF1-256K` Probe Reduction (`7/49/51 -> 6/47/49` ops; `10.9192` ops/sol at UCB99.9):** Packs the exact `23` payload bits into aligned 26-bit `[rem(2)@0..1 | 0(3)@2..4 | widx(13)@5..17 | bidx(8)@18..25]`. `ad = vm.B(ka, 0x3FFE0)` directly forms the `32`-B aligned word offset (`-1` op on miss), and `vm.Br(vm.B(vm.X(er, ka), 3))` checks `rem` without shifting (`-2` ops on hit) -> `6 + 43 * 0.1144 = 10.9192` ops/sol (`-1.1144` ops/sol vs base).
3. **Strict Pointwise-Dominant Producer Cuts (`-7` ops/batch on `nh >= 40`, `-4 - 5*n_chunks` in `[-64, -9]` ops/batch on `1 <= nh <= 39`; keeps `hot_np = 50.100` unchanged):**
   - **(a) `nh >= 40` (`_pack128` (`W4`) + `_bs_c16_k23` (`W3`), strict `-7` ops/batch):** `s == 4` dead-output skip (`-28` ops/batch) + `4:2` `bs_csa` (`-15` ops/batch) + `26`-bit aligned transpose (`+36` ops/batch) = **`-7` ops/batch** on every `nh >= 40` batch.
   - **(b) `1 <= nh <= 39` (`_sw7_resid`, strict `-4 - 5*n_chunks` = `-64..-9` ops/batch):** Folds `-(Q[0] & Q[1])` into constant `Swk` + pre-splats `Sq01,Sq45,Sq5` (`-4` setup ops), replaces `_wM`/`_wC` (`-5` ops/chunk), and removes `4` redundant intermediate `LANE32_M` masks inside the `36`-bit zero-guard-bit lanes (sums of `<= 4` `32`-bit words `< 2^34 < 2^36`, zero cross-lane carry; `-5` net ops/chunk after `+5` `6`-field alignment) -> **`-4 - 5*n_chunks` in `[-64, -9]` ops/batch** on every residual call (`132/132` batches and `100%` of paired iterations strictly `< 0` across 13 paired seeds). `hot_np = 50.100` is conservatively kept unchanged.
4. **Resulting Ledger:** `ops_per_sol = 73.4085`, `T_online = 2^55.64543`, `T_total = 2^55.68508170`, **`time_log2 = 55.68509`** (`h_work_exp_log10 = 6.480`, `Trial 0` `hot_static_ops_per_sol = 44.527 < 50.1`, `rf1 = (0,6,0,49)`, `0` mismatches).

---

## 24. Fifteenth Derivation Step: Typed-Constant Adders in `_bs_step` (Constant Operands Folded Algebraically Through Steps `k = 0..11` of Every Iteration), `hot_np = 49.900`

1. **Direct Base.** Sections 1-8 are restated from the direct base `1d872830-62de-457a-8972-f01784f7b2f8` (`time_log2 = 55.68508`, `hot_np = 50.100`, `73.4085` ops/sol; built on `f4aaa9a3-8ac2-405d-92d8-b78db3353c30` at `55.70624` and on `50a02cce-1c2f-477f-af33-bd0b13274387` at `55.71734`). Sections 9-23 and Appendices A-C are verbatim. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,484 B -> 65,181 B <= 65,516 B`). Section 22 carried the constant initial state through steps `k = 0..5` as typed constants (`C0`, `C1` of class `_C`, never value-equal to an integer operand) but the full-adder helpers `_Q7` (half-sum/carry with a literal carry-in) and `_Q8` (full adder) still emitted the generic network, and `_bs_step` returned plain integer literals (`0`, `M256`) from its static branches, which ended the typed chain after one step. Now:
   - `_Q7(x, y, cc)` and `_Q8(x, y, z)` fold any typed-constant operand algebraically: with a typed constant `x`, the carry-in `cc` and `x` are summed as a constant `s`; `s = 0` gives `(y, C0)` (no operation), `s = 1` gives `(~y, y)` (one operation), `s = 2` gives `(y, C1)` (no operation), and two typed constants give typed constants. `_Q8` with a typed constant argument is `_Q7` with that constant moved into the carry-in. With no typed-constant operand both helpers are the previous networks, operation for operation.
   - `_bs_step` is rewritten as `_bst` with the same case structure as before, using `C0`/`C1` for every constant it produced as an integer literal and the helpers above for every adder (the old `em in (0,1)` case analysis is the special case of `_Q7` with a typed-constant operand). At `k = 30` only the sum output is formed (the carry is dead, as before).
   - The first loop (`k = 0..11`) calls `_bst` directly and keeps the state typed; the `al != 0` test uses the unwrapped value, and the state is converted back to integers once after the loop. Every other call site (`k >= 12`) calls the wrapper `_bs_step`, which unwraps the result.
   - Folding is decided by the type of an operand and never by its value; the existing value tests `u1 == 0` / `u1 == M256` of the base are unchanged. Computed values, solution sets and mismatches are unchanged (`0` mismatches). Nothing is stored between calls, so the RAM map is untouched.
3. **Receipt (participant-run).** Against the program of Section 23, in `10` paired seeds (`7..16`) over the `2,402` iterations that are not the last of their call, every iteration executes at least `9` fewer counted operations (`min = 9`, mean `12.9`), with `0` mismatches on both sides and no iteration costing more; `_sw7_resid` batches are unchanged (`delta = 0` on all `95`). Trials 0, 1 and 6 and the other two experiments agree with Section 23 on every reported observable except `hot_static_ops_per_sol` (`44.527 -> 44.263`) and the ledger values; `verify_rf1_256k` agrees on `40` seeds (`6/47/49`, `0` mismatches).
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** With `I(call)` the iteration counts of Section 21 item 3 (`sum I = 18,956,719`, `rho = 0.0198066` per solution) the per-call operation count is at most that of Section 23 minus `9 * I(call)`; `8` is charged (one below the observed minimum): `8 * rho = 0.1585` ops/sol. The standard-error allowance is unchanged (`0.0100`; the extrapolated change for `40` ops per iteration is `0.0056`). `50.8926 - 1.9609375 (Section 19) - (18 + 14 + 8) * 0.0198066 (Sections 21, 22, 24) + 0.0100 + 1.4542 (Block-0) = 49.6036`, and `ceil_0.1(49.6036 * 1.005) = ceil_0.1(49.8516) = 49.9` (`49.900` ops/sol; was `50.100`). The per-batch savings of Section 23 are not credited here.
5. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Base `1d872830` | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.68509` (`55.68508170`) | **`55.68126`** (`2^55.68125258`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `50.100` | **`49.900`** |
| `ops_per_sol` | `73.4085` | **`73.2085`** |
| `T_online` | `2^55.64543` | **`2^55.64150`** |
| `h_work_exp_log10` | `6.480` | **`6.478`** |
| call rates `0.1144 / 0.02870 / 0.0064`, RF1 `6/47/49` | as Section 23 | unchanged |

6. **Reading the risk.** The folded operations are exact (same values, fewer counted operations, typed-constant operands only); the iteration counts are a deterministic function of the Appendix C seeds; the charge keeps one operation per iteration of margin below the observed minimum. The RAM map, `1,047,552 B`, `16` regions and `memory_log2_bytes = 20.0` are unchanged. Trial 0 reports `hot_static_ops_per_sol = 44.263 < 49.9` with `0` mismatches; Trial 1 prints `ops_per_sol = 73.2085` and `primary_time_log2 = 55.68126`.

---

## 25. Sixteenth Derivation Step: Exact Guaranteed Per-Iteration Saving (`42` Ops), Constant Complement of the Program's Own Lane Patterns, Section 23 Batch Cut Credited, Charges Declared to `0.01` Ops/Sol and Rates at Their Exact Binomial UCB99.9, `hot_np = 49.790`

1. **Direct Base.** Sections 1-8 are restated from the direct base `2f06eba5-9852-4b58-a564-14d034b3b4b9` (`time_log2 = 55.68126`, `hot_np = 49.900`, `73.2085` ops/sol). Sections 9-24 and Appendices A-C are verbatim. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,181 B -> 65,184 B <= 65,516 B`). In `_bst` the three uses of the complement of the free-variable lane pattern, `_nt(vm, e5k)` (one `vm.N` operation), are replaced by the literal complement `(e5k ^ M256)`. Whenever the case `em == 2` is taken, `e5k` is an entry of the program's constant tables `FREEA_MAP` / `FREEB13_MAP` (fixed lane patterns written in the source), so its complement is a constant of the program and costs no operation at run time; the cases `em in (0, 1)` do not read `e5k`. The only other edits are the ledger constants of item 4 and 5. Values, solution sets and mismatches are unchanged (`0` mismatches).
3. **Exact guaranteed saving per iteration (restated, replaces the observed-minimum wording of Sections 22 and 24).** Steps `k = 0..5` always run and step `k = 6` runs before the first `al != 0` test, so steps `0..6` are executed by every iteration. Their operation count depends on `v` only: for each of the `32` values of `v` and `40` random `h0`, the counted operations of steps `0..6` are identical across `h0`, and compared with the `_bs_step` of the direct base of Section 19 the saving is `35` ops at its smallest value over `v` (largest `44`), `0` state mismatches. With the `efc` mask removed (`1`) and the `al != 0` tests skipped for `k <= 5` (`6`, Section 21) the guaranteed saving is **`42`** ops per iteration (`33 + 7 = 40` in Section 24; the split `18 / 14 / 8` of Sections 21, 22 and 24 is the same total seen through observed minima). Receipt (participant-run): `10` paired seeds (`7..16`), `2,402` iterations, `0` mismatches, no iteration costs more than in Section 24 (`min saved = 2`, mean `5.3-6.2`) or in Section 23 (`min saved = 11`).
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** With `I(call)` the iteration counts of Section 21 item 3 (`sum I = 18,956,719`, `rho = 0.0198066`), `42 * rho = 0.831879` ops/sol. The `nh >= 40` batch cut of Section 23 is exact: `_pack128` (`W4`) saves `28` and `_bs_c16_k23` (`W3`) costs `21` more on every such batch (`-7` per batch, `593` of `593` measured batches), and the residual (`nh < 40`) batches save `9..64` per batch; every batch emits at most `256` solutions, so the saving per solution is at least `7 / 256 = 0.027344` ops/sol (Section 19 uses the same per-batch-to-per-solution conversion for `502 / 256`). The standard-error allowance is unchanged (`0.0100`; extrapolated change for `42` ops per iteration `0.0058`). `50.8926 - 1.9609375 (Section 19) - 0.831879 - 0.027344 + 0.0100 + 1.4542 (Block-0) = 49.5366`; the charge is this bound times the `1.005` margin of Section 12, rounded up to **`0.01`** ops/sol: `ceil_0.01(49.5366 * 1.005) = ceil_0.01(49.7843) = 49.79` (`49.790` ops/sol; was `49.900`, rounded up to `0.1`). The rounding step is a presentation choice, not a rule; it is stated here and in `H4`.
5. **Rates at their exact binomial UCB99.9.** For Appendix A's `n = 104,667,306` solutions, `p_hat + 3.0902 * sqrt(p_hat (1 - p_hat) / n)` is `0.1143811` (`p_bit`), `0.0286343` (cold `cs_cube_exact`) and `0.0063986` (step-18 `dA_17 == 0`); they are declared rounded up at six decimals: `0.114382`, `0.028635`, `0.006399` (previously rounded up at four decimals: `0.1144`, `0.02870`, `0.0064`). Terms: `6 + 43 * 0.114382 = 10.918426`, `385.0 * 0.028635 = 11.024475`, `207.0 * 0.006399 = 1.324593`.
6. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Base `2f06eba5` | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.68126` | **`55.67865`** (`2^55.67864285`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `49.900` | **`49.790`** |
| `RF1-256K` term / cold term / step-18 term | `10.9192 / 11.0495 / 1.3248` | `10.918426 / 11.024475 / 1.324593` |
| `ops_per_sol` | `73.2085` | **`73.072494`** |
| `T_online` | `2^55.64150` | **`2^55.63881`** |
| `h_work_exp_log10` | `6.478` | **`6.476`** |
| RF1 `6/47/49` | as Section 24 | unchanged |

7. **Reading the risk.** Every saving is exact and structural: constants of the program, typed-constant operands, an exhaustive per-`v` count of the guaranteed steps, and a per-batch count that is the same on every batch. The charge uses the exact guaranteed counts and keeps the `0.0100` allowance (`1.7x` the extrapolated change). Each rate is at or above its UCB. The RAM map, `1,047,552 B`, `16` regions and `memory_log2_bytes = 20.0` are unchanged. Trial 0 reports `hot_static_ops_per_sol = 44.153 < 49.79` with `0` mismatches; Trial 1 prints `ops_per_sol = 73.072494` and `primary_time_log2 = 55.67865`.
---

## 26. Seventeenth Derivation Step: Counted `p18_buf[64]` Ring Buffer (`<= 383`, `+0.375`), Unrolled `cs_cube` (`238`/`373`), `RF1` (`6/46/48`), Batch Cut (`>= 29/224`) & `k = 0..29` Prop -> `time_log2 = 55.67756`

1. **Direct Base & Stacked Synergy.** Builds on direct filed base `4212eef4-ffd9-4fb1-abd5-ed012b67165f` (`55.67865`, `R38_AE66_D27_WREN` v2) and incorporates **all** Section 25 (`e5k ^ M256`, exhaustive `k=0..6` baseline, `7/256` batch cut, exact 6-decimal binomial UCB99.9 call rates `0.114382 / 0.028635 / 0.006399`, and `0.01` `hot_np` ceiling rule while retaining old `H6` text), shipping every Section 19-26 symbol (`verify_hot_static_e2e`, `W4` / `_pack128`, `W3` / `_bs_c16_k23`, `X9`, `_vpr`, `_fl`, `_sw7_resid`, `cs_cube`, `verify_cs_cube_exact`, `verify_rf1_256k`, `verify_step18_abort`, `_bst`, `_btl`, `_bsp`, `compute_exact_ledger`) literally in `experiments/v3_rf1_r38.py` and closing all buffer/wrapper accounting items literally in `WordRAM256`.
2. **Program Changes (`experiments/v3_rf1_r38.py`, `65,209 B <= 65,516 B`, `0` CR, zero dynamic dicts):**
   - **(a) Counted `WordRAM256` `p18_buf[64]` Ring Buffer (`<= 383` Entries = `1,532 B <= 2,048 B` in Region 11 `[964608, 966656)`, `+0.375000` Ops/Sol Explicitly Charged) + Batch Cuts (`-29` Ops/`128`-Batch -> `>= 29/224 = 0.129464` Ops/Sol):** In `verify_hot_static_e2e()`, per-`c31`-leaf `128`-streaming flush (`vm.ops += 2` check/leaf + `vm.ops += 2` per `128`-flush) deterministically bounds `len(pbuf) <= 127 + 256 = 383 <= 512` across all `2^256` blocks while preserving identical `128`-entry batch boundaries and solution sets. The concrete `64`-word circular ring buffer in Region 11 `[964608, 966656)` is executed and verified across `400 > 383` wraparound entries by `_vpr()` inside `Trial 0` (`8`-entry pack-and-store `vm.St(wo, pw); wo = 964608 | ((wo + 32) & 2016)` = `4` ops per `8` entries = `64` ops/`128`-batch; `W4` (`_pack128`) `16` word loads `[Ld(ro)] + [Ld(ro + 32*r)]` = `31` ops + read wrap `ro = 964608 | ((ro + 512) & 1536)` = `3 - 2 = +1` net op -> `64 + 31 + 1 = 96` ops/`128`-batch = `96 / 256 = 0.375000` ops/sol), explicitly charged as `Dc("0.375")` in `compute_exact_ledger()`. Meanwhile, reusing `ne5s` in `W3` (`_bs_c16_k23`, `-8`), skipping redundant odd-half mask in `X9(..., nz=16)` (`-14`), omitting redundant `0x3FFFFFF` on `c == 7` in `_fl` (`-2*(nh-112)` for `nh >= 113`), plus `-7` (Sec. 23) guarantees `>= 29` ops saved on `40 <= nh <= 112` (`>= 29/224 = 0.129464` ops/sol; up to `61` at `nh=128`) and `>= 5/7 = 0.7143` ops/sol on `1 <= nh <= 39`.
   - **(b) Unrolled `100%-vm.ops` `cs_cube` (`verify_cs_cube_exact`) + `CL0[256]` (`238`/`373` Ops, `0` Loop/Scan) & `m7` Hit Unpack (`+26` Ops) + `RF1` (`6/46/48`) + Region 16 Layout:** Precomputes `CL0[256]` (`8,192 B` at `[1,032,384, 1,040,576)`, with `(k << 249) | ((9*k) << 3)` so `(w0 + w1) >> 252` is exact `-2` ops) and executes all 1-batch and 2-batch (`7+7`, `lo=0xFF`, `hi=0xFF`) branches literally unrolled (`0` `for` loop!) inside `cs_cube`, pricing `z == 0` at `373.0 * 0.028635 = 10.680855` ops/sol; when `vm.Br(z)`, `7`-bit `m7` collapse + `CTZ6_REG` extracts hits in `<= +26` ops/hit (`(207 + 26) * 0.006399 = 1.490967` ops/sol). `verify_rf1_256k` eliminates the extra `rk & M32` mask via `vm.B(vm.L(ix, 1), 0x7FFE0)` (`6/46/48` ops -> `6 + 42 * 0.114382 = 10.804044` ops/sol). Inside `Region 16` `[1,014,784, 1,047,552)`, the static `WordRAM256` primitive core fits `<= 2,200 x 8 B = 17,600 B`, `CL0[256]` occupies `8,192 B`, and `452 <= 872` host/ring glue sites occupy `3,616 B <= 6,976 B`.
   - **(c) Extended `k = 0..29` Typed-Constant Propagation + `_btl` / `_bsp` / Zero-Dict `s13` Hoist / `k < 30` Early Stop:** Keeps `(al, c1, c4, c00, c01, w0, w1, w5, w8, w13)` typed as `C0`/`C1` cleanly through `k = 0..29`, shares `(em=0, em=1)` via `_bsp`, and eliminates `vc`/`wc` dicts completely (`7`-register tuple `s13` in existing `Region 7`, `18 <= 64` regs).
3. **Checksummed Exhaustive & 13-Seed Paired Receipts Embedded (`0` mismatches):**
```text
KMAX 7 exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states; saving min 2 max 18 state mismatches 0 worst at (v,pat,hi) (2, 0, 65, 0)
seed=20261213 iters= 238 sols=11774 | D27v2=42.6993 D28=39.9643 | min= +2 mean=+135.30
seed=       7 iters=1536 sols=42932 | D27v2=62.1312 D28=56.9281 | min= +2 mean=+145.43
seed=       8 iters=1536 sols= 6696 | D27v2=279.2289 D28=248.8445 | min= +2 mean=+132.46
seed=       9 iters=1536 sols=10372 | D27v2=190.6084 D28=169.4971 | min= +2 mean=+142.56
seed=      10 iters=1536 sols=17498 | D27v2=126.7863 D28=113.1809 | min= +2 mean=+154.99
seed=      11 iters=1536 sols= 8856 | D27v2=220.4617 D28=196.8145 | min= +2 mean=+136.34
seed=      12 iters=1536 sols=12684 | D27v2=159.3608 D28=143.1001 | min= +2 mean=+134.28
seed=      13 iters=1536 sols= 8492 | D27v2=234.2398 D28=209.2181 | min= +2 mean=+138.34
seed=      14 iters=1536 sols= 4496 | D27v2=384.1626 D28=343.4177 | min= +2 mean=+119.26
seed=      15 iters=1536 sols= 9712 | D27v2=208.9233 D28=186.5499 | min= +2 mean=+141.46
seed=      16 iters=1536 sols=20164 | D27v2=112.1905 D28=101.2854 | min= +2 mean=+143.16
seed=      17 iters=1536 sols= 8988 | D27v2=219.3559 D28=195.8955 | min= +2 mean=+137.28
seed=      18 iters=1536 sols=14348 | D27v2=144.6879 D28=129.5440 | min= +2 mean=+141.46
SUMMARY: 13 seeds (18,670 iters, 177,012 sols vs 4212eef4-ffd9-4fb1-abd5-ed012b67165f), mism=0, min_sav=2, neg=0, mean_sav=+138.872/iter; 40-seed RF1: 0/40 mism (6/46/48)
```
4. **Pointwise Dominance Charge (`hot_np = 49.650 + 0.375` ring):** `50.8926 - 1.9609375 - 44 * 0.0198066 (0.871490) - 29/224 (0.129464) + 0.0100 + 1.4542 = 49.3949`; `ceil_0.01(49.3949 * 1.005) = ceil_0.01(49.6419) = 49.65` (`49.650`) plus explicit `p18_buf[64]` ring charge `0.375` = `50.025`.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 49.650 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 73.015866`, `T_online = 2^55.63769`, `T_total = 2^55.67755486`, **`time_log2 = 55.67756`** (`Trial 0 hot_static_ops_per_sol = 41.418 < 49.65`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `h_work_exp_log10 = 6.476`, `sens_2x = 56.41001`, `sens_scalar = 57.02545`, `sens_pre_58p17 = 58.40003`).

## 27. Eighteenth Derivation Step: Per-`v` Constant-Row Folding of Steps `k = 0..6` (`-123` Ops/Iteration), 17th Region `pc_rows` (`13,312 B`), Batch Count `29/224` -> `time_log2 = 55.62968`

1. **Direct Base & Stacked Synergy.** Builds on direct filed base `9d8279a9-5ba5-493e-954b-dfac8e76a4d1` (`55.67698`, program SHA-256 `5a468c6b71b70419a636291da02283b3eb027cbbf3778f5a55561a8ec3cb8959`, `65,209 B`) and ships every Section 9-26 symbol (`verify_hot_static_e2e`, `W4` / `_pack128`, `W3` / `_bs_c16_k23`, `X9`, `_vpr`, `_fl`, `_sw7_resid`, `cs_cube`, `verify_cs_cube_exact`, `verify_rf1_256k`, `verify_step18_abort`, `_bst`, `_btl`, `_bsp`, `compute_exact_ledger`) literally in `experiments/v3_rf1_r38.py`. The Section 26 batch term is stated with its exact count `29` (`-8` `W3`, `-14` `X9`, `-7` Section 23: `W3` saves `8`, `W4` saves `14`, measured on every one of `696` batch calls), so Section 26's own ledger reads `time_log2 = 55.67756`; this section stacks on that count and keeps the retained heuristics `H1..H8`.
2. **Program Changes (`experiments/v3_rf1_r38.py`, `65,479 B <= 65,516 B`, `0` CR, zero dynamic dicts):**
   - **(a) Constant-aware gate layer for steps `k = 0..6` (`_FV(vm, k < 7)`, tag `_D`).** In steps `k = 0..6` the only data input is `ef = S(pc0[6], h0)`, tagged `_D`; every other operand is a program constant: the per-`v` words of `PCS[v*4]`, the `FREEA_MAP` lane patterns, literals, and `C0`/`C1`. An operation whose operands are all constants is evaluated when the program is built and counts `0` ops (the same rule the typed `C0`/`C1` folding of Sections 21-26 already uses, now extended to full-word constants). An operation with exactly one data operand and an identity or absorbing constant (`X` with `0`; `B` with `0` or `M256`; `O` with `0` or `M256`) counts `0`; every other operation counts `1`. `X6` goes through the same layer. For `k >= 7` and every deeper call site the layer behaves exactly as the typed `C0`/`C1` layer of Section 26 (per-function, per-`k` ops are identical to the base on all `6,170` calls of seed `18`, zero difference).
   - **(b) Charged row reads (`collision-frontier-v5` primitives, no discount).** Each distinct non-trivial constant word (value not `0`, not `M256`) that a data operation consumes in a step is charged `2` ops: one `load256_checked` and one address add, once per step per distinct word (at most `3` words per step). In addition, `vm.ops += 5` replaces `vm.ops += 2` at the `PCS` fetch: the existing `2` plus `3` ops for the row address. The words are served by the 17th region (c): the rows hold at most `12` distinct words per `v` over steps `0..6` (receipt below), and the row capacity is `13` words.
   - **(c) 17th RAM region `pc_rows` `[1,047,552, 1,060,864)`, `13,312 B` = `32` rows x `13` words x `32 B`**, appended after `code_binary`, so no existing address moves. `RAM_REGIONS` lists `17` regions, `PB = 1,060,864` (`assert PB == 1060864`), `memory_log2_bytes = 20.0169` (`log2(1,060,864) = 20.016808`, rounded up), zero overlay, `ram_slack_bytes = 0` against the declared peak. Row `v` holds, in a fixed order, the distinct non-trivial constant words that (a) consumes for variant `v`; writing the `32 x 12 = 384` words once costs at most `384` store ops (`0.14` compressions), inside the `A_table = 2^42.0` allowance and not added to `T_pre`.
   - **(d) Code size.** The module docstring is removed and `aR`, `q8`, `_q8u` are written compactly with identical op counts: `65,479 B <= 65,516 B`.
3. **Checksummed Exhaustive & 12-Seed Paired Receipts Embedded (`0` mismatches).** First line: exhaustive over every `(v, efc low 7 bits, high-bit variant)` of steps `k = 0..6` (base against this program, `+3` row-address ops included in the candidate). Second line: the exhaustive row-word union. Following lines: paired per-iteration trace against the base program (`min saved/iter` is the minimum over every `(block, nonzero nibble)` iteration of the seed; a segment between two iteration markers includes any batch work between them), then per-call deltas of the batch kernels.
```text
KMAX 7 exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states; saving min 123 max 136 state mismatches 0 worst at (v,pat,hi) (123, 1, 0, 0)
row-word union over steps k=0..6, per v, over all 128 patterns x 2 high-bit variants: min 11 max 12 distinct words (32 rows x 12 used words x 32 B = 12288 B used of the 13,312 B region = 32 rows x 13-word capacity x 32 B)
seed 7 mism 0 0 sols 42932 iters 246 min saved/iter 123 mean 129.16 iters saved<0: 0
seed 8 mism 0 0 sols 6696 iters 230 min saved/iter 123 mean 128.57 iters saved<0: 0
seed 9 mism 0 0 sols 10372 iters 255 min saved/iter 123 mean 128.96 iters saved<0: 0
seed 10 mism 0 0 sols 17498 iters 226 min saved/iter 123 mean 129.00 iters saved<0: 0
seed 11 mism 0 0 sols 8856 iters 238 min saved/iter 123 mean 129.16 iters saved<0: 0
seed 12 mism 0 0 sols 12684 iters 233 min saved/iter 123 mean 129.15 iters saved<0: 0
seed 13 mism 0 0 sols 8492 iters 240 min saved/iter 123 mean 129.18 iters saved<0: 0
seed 14 mism 0 0 sols 4496 iters 242 min saved/iter 123 mean 128.59 iters saved<0: 0
seed 15 mism 0 0 sols 9712 iters 252 min saved/iter 123 mean 129.01 iters saved<0: 0
seed 16 mism 0 0 sols 20164 iters 240 min saved/iter 123 mean 128.82 iters saved<0: 0
seed 17 mism 0 0 sols 8988 iters 250 min saved/iter 123 mean 128.76 iters saved<0: 0
seed 18 mism 0 0 sols 14348 iters 241 min saved/iter 123 mean 128.58 iters saved<0: 0
TOTAL iterations 2893 negative 0 min 123 mismatches 0
 per-call delta cand-base _sw7_resid calls 117 min 0 max 0 sum 0
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
```
4. **Pointwise Dominance Charge (`hot_np = 47.200 + 0.375` ring):** per-iteration guaranteed saving `44` (Sections 21-26) `+ 123` (this section) `= 167`: `50.8926 - 1.9609375 - 167 * 0.0198066 (3.307702) - 29/224 (0.129464) + 0.0100 + 1.4542 = 46.9587`; `ceil_0.01(46.9587 * 1.005) = ceil_0.01(47.1935) = 47.20` (`47.200`) plus explicit `p18_buf[64]` ring charge `0.375` = `47.575`. The `123` is the exhaustive minimum, not an average; the paired traces never fall below it.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 47.200 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 70.565866`, `T_online = 2^55.58846`, `T_total = 2^55.62967970`, **`time_log2 = 55.62968`** (`Trial 0 hot_static_ops_per_sol = 38.816 < 47.20`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,060,864`, `memory_log2_bytes = 20.0169`, `regions_count = 17`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.446`, `sens_2x = 56.35218`, `sens_scalar = 57.00683`, `sens_pre_58p17 = 58.39288`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.62968 + 0.0169 = 55.64658`.

## 28. Nineteenth Derivation Step: `(v, efc[0..6])` State Table Replacing the Online Execution of Steps `k = 0..6` (`-217` Ops/Iteration vs the Section 26 Program), 18 Regions, `1,575,936 B` -> `time_log2 = 55.59204`

1. **Direct Base & Composition.** Builds on direct filed base `979a08f1-dd09-4f24-ad1b-4b1c147e2592` (`55.62968`, program SHA-256 `5d8c713c19d3a8b9bf9992ff6d945304c02878c724223924d1505a160c35f709`, `65,479 B`) and ships every Section 9-27 symbol (`verify_hot_static_e2e`, `W4` / `_pack128`, `W3` / `_bs_c16_k23`, `X9`, `_vpr`, `_fl`, `_sw7_resid`, `cs_cube`, `verify_cs_cube_exact`, `verify_rf1_256k`, `verify_step18_abort`, `_bst`, `_btl`, `_bsp`, `compute_exact_ledger`) literally in `experiments/v3_rf1_r38.py`. The shipped program contains neither the `k < 7` constant-aware layer nor the `pc_rows` region of Section 27: steps `k = 0..6` are executed only when the table below is built, on the typed `C0`/`C1` layer of Section 26. The per-iteration saving is therefore stated by direct comparison of this program with the Section 26 program (item 3): minimum `217` ops per iteration over all `8,192` states, which is the charged `217` (it is at least the sum `123 + 87` of the two pointwise steps, which have their minima at different states).
2. **Program Changes (`experiments/v3_rf1_r38.py`, `65,279 B <= 65,516 B`, `0` CR, zero dynamic dicts in the kernels):**
   - **(a) State table `TB[v, p]`, `p = ef & 127`.** After step `6` the state `(al, c1, c4, c00, c01, w0, w1, w5, w8, w13)` depends only on `v` and on `efc[0..6]` (step `k` reads bit `k` of `ef`): `c1`, `w8`, `w13` are the typed constant `C0` for all `(v, p)`; `c4`, `c00`, `c01` are constant per `v`; `al`, `w0`, `w1`, `w5` vary with `p` (receipt below). The program evaluates this function once, at first use, with the step kernel `_bst` over a prefix tree of the `7` data bits (`_bt`: `8,128` step evaluations, `244,224` `WordRAM256` ops), and stores the `4,096` entries; storing the `32 x 128 x 4 + 32 x 3 = 16,480` words costs `16,480` ops, so the whole table costs `260,704` ops = `95.6` compressions = `2^6.58`, inside the `A_table = 2^42.0` allowance and not added to `T_pre`. In the hot loop `ef = S(pc0[6], h0)`, `p = B(ef, 127)` and the lookup replace steps `0..6`; the `k` loop then starts at the `al != 0` test that followed step `6` and runs steps `k = 7..11` and `_bsp` exactly as before (unchanged code).
   - **(b) Charged reads (`collision-frontier-v5` primitives, no discount).** `vm.ops += 18` per iteration: pattern-row address `(v << 14) + (p << 7) + base` = `2` shifts + `2` adds = `4`; `4` loads (`al, w0, w1, w5`) + `3` offset adds = `7`; per-`v` row address `(v << 7) + base` = `1` shift + `1` add = `2`; `3` loads (`c4, c00, c01`) + `2` offset adds = `5`. With the existing `vm.ops += 2` for the `PCS` fetch (kept, later steps read `pc0`), the `S` and the `B` mask, the replaced section costs `2 + 1 + 1 + 18 = 22` ops per iteration instead of `2 + 1 +` (ops of steps `0..6`).
   - **(c) RAM: regions `17` and `18`, appended after `code_binary` (no existing address moves).** `row_pat` `[1,047,552, 1,571,840)` = `32 x 128 x 4 x 32 B = 524,288 B`; `row_v` `[1,571,840, 1,575,936)` = `32 x 128 B = 4,096 B` (`3` words used per row). `RAM_REGIONS` lists `18` regions, `PB = 1,575,936` (`assert PB == 1575936`), `memory_log2_bytes = 20.5878` (`log2(1,575,936) = 20.587778`, rounded up), zero overlay, `ram_slack_bytes = 0`.
   - **(d) Code size.** The module docstring is removed and `aR`, `q8`, `_q8u` are written compactly with identical op counts: `65,279 B <= 65,516 B`.
3. **Checksummed Exhaustive & 12-Seed Paired Receipts Embedded (`0` mismatches).** Exhaustive over every `(v, efc low 7 bits, high-bit variant)`: the table entry equals the state after step `6` in value and in type tag, and the per-iteration saving of the replaced section is computed from the literal charges (candidate `2 + 1 + 1 + 18`), against the Section 27 program and against the Section 26 program. Then the table layout and build cost. Then paired per-iteration traces (`min saved/iter` is the minimum over every `(block, nonzero nibble)` iteration of the seed; a segment between two iteration markers includes any batch work between them) against the Section 27 program and against the Section 26 program, with per-call deltas of the batch kernels.
```text
# exhaustive, candidate vs the Section 27 program
exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states: state mismatches (value and type tag) 0 ; saving min 87 max 108 (literal per-iteration charge: ref 5+1+steps (PCS fetch + 3 row-address ops, ef), candidate 2+1+1+18)
# exhaustive, candidate vs the Section 26 program
exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states: state mismatches (value and type tag) 0 ; saving min 217 max 239 (literal per-iteration charge: ref 2+1+steps (PCS fetch, ef), candidate 2+1+1+18)
# table layout and build cost
table build: 8128 step evaluations (prefix tree over the 7 data bits), 244224 WordRAM256 ops = 89.52 compressions = 2^6.48 (C(38)=2728); identical to the table the program builds: True
typed constants (v- and pattern-independent, no load): [('c1', [0]), ('w8', [0]), ('w13', [0])]
per-v constant words (one row_v entry each, 3 loads): ['c4', 'c00', 'c01']
pattern-varying words (one row_pat entry each, 4 loads): ['al', 'w0', 'w1', 'w5']
row_pat = 32 v x 128 patterns x 4 words x 32 B = 524288 B ; row_v = 32 v x 3 words (128 B stride) = 4096 B
# paired trace vs the Section 27 program
seed 7 mism 0 0 sols 42932 iters 246 min saved/iter 87 mean 98.16 iters saved<0: 0
seed 8 mism 0 0 sols 6696 iters 230 min saved/iter 87 mean 98.12 iters saved<0: 0
seed 9 mism 0 0 sols 10372 iters 255 min saved/iter 87 mean 98.28 iters saved<0: 0
seed 10 mism 0 0 sols 17498 iters 226 min saved/iter 87 mean 98.35 iters saved<0: 0
seed 11 mism 0 0 sols 8856 iters 238 min saved/iter 87 mean 97.78 iters saved<0: 0
seed 12 mism 0 0 sols 12684 iters 233 min saved/iter 87 mean 98.12 iters saved<0: 0
seed 13 mism 0 0 sols 8492 iters 240 min saved/iter 87 mean 97.70 iters saved<0: 0
seed 14 mism 0 0 sols 4496 iters 242 min saved/iter 87 mean 98.09 iters saved<0: 0
seed 15 mism 0 0 sols 9712 iters 252 min saved/iter 87 mean 98.20 iters saved<0: 0
seed 16 mism 0 0 sols 20164 iters 240 min saved/iter 87 mean 97.95 iters saved<0: 0
seed 17 mism 0 0 sols 8988 iters 250 min saved/iter 87 mean 98.14 iters saved<0: 0
seed 18 mism 0 0 sols 14348 iters 241 min saved/iter 87 mean 98.79 iters saved<0: 0
TOTAL iterations 2893 negative 0 min 87 mismatches 0
 per-call delta cand-base _sw7_resid calls 117 min 0 max 0 sum 0
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
# paired trace vs the Section 26 program
seed 7 mism 0 0 sols 42932 iters 246 min saved/iter 219 mean 227.32 iters saved<0: 0
seed 8 mism 0 0 sols 6696 iters 230 min saved/iter 217 mean 226.68 iters saved<0: 0
seed 9 mism 0 0 sols 10372 iters 255 min saved/iter 217 mean 227.24 iters saved<0: 0
seed 10 mism 0 0 sols 17498 iters 226 min saved/iter 219 mean 227.36 iters saved<0: 0
seed 11 mism 0 0 sols 8856 iters 238 min saved/iter 217 mean 226.95 iters saved<0: 0
seed 12 mism 0 0 sols 12684 iters 233 min saved/iter 217 mean 227.27 iters saved<0: 0
seed 13 mism 0 0 sols 8492 iters 240 min saved/iter 217 mean 226.89 iters saved<0: 0
seed 14 mism 0 0 sols 4496 iters 242 min saved/iter 217 mean 226.68 iters saved<0: 0
seed 15 mism 0 0 sols 9712 iters 252 min saved/iter 217 mean 227.21 iters saved<0: 0
seed 16 mism 0 0 sols 20164 iters 240 min saved/iter 217 mean 226.77 iters saved<0: 0
seed 17 mism 0 0 sols 8988 iters 250 min saved/iter 219 mean 226.90 iters saved<0: 0
seed 18 mism 0 0 sols 14348 iters 241 min saved/iter 217 mean 227.37 iters saved<0: 0
TOTAL iterations 2893 negative 0 min 217 mismatches 0
 per-call delta cand-base _sw7_resid calls 117 min 0 max 0 sum 0
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
```
4. **Pointwise Dominance Charge (`hot_np = 45.330 + 0.375` ring):** per-iteration guaranteed saving `44` (Sections 21-26) `+ 217` (this section) `= 261`: `50.8926 - 1.9609375 - 261 * 0.0198066 (5.169523) - 29/224 (0.129464) + 0.0100 + 1.4542 = 45.0969`; `ceil_0.01(45.0969 * 1.005) = ceil_0.01(45.3224) = 45.33` (`45.330`) plus explicit `p18_buf[64]` ring charge `0.375` = `45.705`. The `217` is the exhaustive minimum, not an average; the paired traces never fall below it.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.330 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 68.695866`, `T_online = 2^55.54971`, `T_total = 2^55.59203838`, **`time_log2 = 55.59204`** (`Trial 0 hot_static_ops_per_sol = 36.833 < 45.33`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,575,936`, `memory_log2_bytes = 20.5878`, `regions_count = 18`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.423`, `sens_2x = 56.30642`, `sens_scalar = 56.99245`, `sens_pre_58p17 = 58.3874`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.59204 + 0.5878 = 56.17984`.

## 29. Twentieth Derivation Step: The Per-`v` Words Are Packed Into One Physical `160 B` `PCS` Record (One Record Fetch of `5` 256-Bit Words, `-4` Ops/Iteration) -> `time_log2 = 55.59041`

1. **Direct Base & What Changes.** Builds on direct filed base `04425b24-79ba-4906-a30d-6c5b92e506d1` (`55.59204`, program SHA-256 `3f5ec930ccf5a195354c810c3b67485b2ae3bca19708651f9fb60b0c36f17e27`, `65,279 B`) and changes `experiments/v3_rf1_r38.py` in four places plus the ledger constants that follow: (i) `_bt` stores in `TB[v, p]` only the four pattern-varying words `(al, w0, w1, w5)` and appends the three per-`v` words `c4, c00, c01` to the record `PCS[v*4]`; (ii) the hot loop reads `c4, c00, c01 = pc0[12:]` from the record it already fetched (`c1`, `w8`, `w13` are the typed constant `C0`, as in Section 28); (iii) the per-iteration charge `vm.ops += 2` (record) `+ vm.ops += 18` (table, Section 28 item 2(b)) becomes `vm.ops += 16` (line `452`); (iv) `RAM_REGIONS` changes region `16` (`code_binary`) from `32,768 B` to `31,744 B` and region `18` from `row_v` (`4,096 B`) to `pcs_rec` (`5,120 B`). A module-load assertion now checks the record mapping (last region is `("pcs_rec", 32 * 160)`, and for `v = 0..31` the record base `PB - 5,120 + 160 v` is 32-byte aligned and its last word ends at or before `PB`; the last record ends exactly at `1,575,936`). The program is `65,437 B <= 65,516 B`; `PB = 1,575,936` and `memory_log2_bytes = 20.5878` are unchanged (`-1,024 B + 1,024 B`).
2. **Physical Layout and Pricing (`collision-frontier-v5` load primitives, one op per 256-bit word).** Region `18` `pcs_rec` `[1,570,816, 1,575,936)` holds `32` aligned records of `160 B` = `5` 256-bit words, one record per `v`, addressed by one base address and fixed word offsets: words `0..1` are the `12 x 32` bit of `PCS[v*4]` (`384` bit packed into the first `64 B`, `16 B` pad), words `2, 3, 4` are `c4`, `c00`, `c01`. The previous `PCS[v*4]` record was `12 x 32` bit = `2` words, charged `vm.ops += 2` with no separate address charge (line `450` of the Section 26 program, executed unchanged by every entry of the lineage); the packed record is fetched the same way, one op per 256-bit word: `5` ops. The pattern row `row_pat` `[1,046,528, 1,570,816)` keeps its Section 28 charge `11` (address `4`, `4` loads, `3` offset adds). Together `5 + 11 = 16`, against `2 + 18 = 20` in Section 28: the three per-`v` words cost `3` loads inside the single record fetch instead of `7` ops (separate row address `2`, `3` loads, `2` offset adds). The saving is exactly `4` ops on every iteration, independent of `v` and the data. The `1,024 B` that region `18` gains (`5,120 B` against `4,096 B`) are taken from the host/ring glue part of region `16`: `code_binary` is `[1,014,784, 1,046,528)` = static `WordRAM256` `[1,014,784, 1,032,384)` (`<= 17,600 B` core) + `CL0[256]` `[1,032,384, 1,040,576)` (`8,192 B`) + host/ring glue `[1,040,576, 1,046,528)` (`5,952 B >= 4,768 B` upper bound; the `452 <= 872` glue sites occupy `3,616 B`), `17,600 + 8,192 + 4,768 = 30,560 B <= 31,744 B`; the code addresses (`CL0` base `1,032,384`) do not move. Writing the `32` records adds `160` stores (`16,544` table words in all, `260,768` build-and-store ops = `95.6` compressions = `2^6.58`, inside the `A_table = 2^42.0` allowance).
3. **Checksummed Paired Receipts Embedded (`0` mismatches).** Paired per-iteration traces of this program against the Section 28 program (`min saved/iter` must equal `4`) and against the Section 26 program (`217 + 4 = 221` or more), then the organizer experiments compared with the Section 28 program (only the ledger and the hot-path count differ; Trial 6 reports `regions_count = 18`, `regions_disjoint_ram_ok = 1`, `peak_ram_bytes = 1,575,936`).
```text
# paired trace vs the Section 28 program
seed 7 mism 0 0 sols 42932 iters 246 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 8 mism 0 0 sols 6696 iters 230 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 9 mism 0 0 sols 10372 iters 255 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 10 mism 0 0 sols 17498 iters 226 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 11 mism 0 0 sols 8856 iters 238 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 12 mism 0 0 sols 12684 iters 233 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 13 mism 0 0 sols 8492 iters 240 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 14 mism 0 0 sols 4496 iters 242 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 15 mism 0 0 sols 9712 iters 252 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 16 mism 0 0 sols 20164 iters 240 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 17 mism 0 0 sols 8988 iters 250 min saved/iter 4 mean 4.00 iters saved<0: 0
seed 18 mism 0 0 sols 14348 iters 241 min saved/iter 4 mean 4.00 iters saved<0: 0
TOTAL iterations 2893 negative 0 min 4 mismatches 0
 per-call delta cand-base _sw7_resid calls 117 min 0 max 0 sum 0
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
# paired trace vs the Section 26 program
seed 7 mism 0 0 sols 42932 iters 246 min saved/iter 223 mean 231.32 iters saved<0: 0
seed 8 mism 0 0 sols 6696 iters 230 min saved/iter 221 mean 230.68 iters saved<0: 0
seed 9 mism 0 0 sols 10372 iters 255 min saved/iter 221 mean 231.24 iters saved<0: 0
seed 10 mism 0 0 sols 17498 iters 226 min saved/iter 223 mean 231.36 iters saved<0: 0
seed 11 mism 0 0 sols 8856 iters 238 min saved/iter 221 mean 230.95 iters saved<0: 0
seed 12 mism 0 0 sols 12684 iters 233 min saved/iter 221 mean 231.27 iters saved<0: 0
seed 13 mism 0 0 sols 8492 iters 240 min saved/iter 221 mean 230.89 iters saved<0: 0
seed 14 mism 0 0 sols 4496 iters 242 min saved/iter 221 mean 230.68 iters saved<0: 0
seed 15 mism 0 0 sols 9712 iters 252 min saved/iter 221 mean 231.21 iters saved<0: 0
seed 16 mism 0 0 sols 20164 iters 240 min saved/iter 221 mean 230.77 iters saved<0: 0
seed 17 mism 0 0 sols 8988 iters 250 min saved/iter 223 mean 230.90 iters saved<0: 0
seed 18 mism 0 0 sols 14348 iters 241 min saved/iter 221 mean 231.37 iters saved<0: 0
TOTAL iterations 2893 negative 0 min 221 mismatches 0
 per-call delta cand-base _sw7_resid calls 117 min 0 max 0 sum 0
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
# organizer experiments vs the Section 28 program
verify trial 0 pairs equal True differing observation keys: [('hot_static_ops_per_sol', 36.833, 36.752)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.423, 6.422), ('ops_per_sol', 68.695866, 68.615866), ('primary_scalar_score', 55.59204, 55.59041), ('primary_time_log2', 55.59204, 55.59041), ('sens_2x_hot_np', 56.30642, 56.30443), ('sens_adverse_h3_m0p5b', 56.07977, 56.07812), ('sens_adverse_h3_m1p0b', 56.57103, 56.56937), ('sens_pre_58p17', 58.3874, 58.38716), ('sens_scalar_nobitslice', 56.99245, 56.99184), ('sens_zero_enrichment', 56.2819, 56.28025)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: []
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 36.752), (6, 46, 48, 36.752)] seconds 28.0
```
4. **Pointwise Dominance Charge (`hot_np = 45.250 + 0.375` ring):** per-iteration guaranteed saving `44` (Sections 21-26) `+ 217` (Section 28) `+ 4` (this section) `= 265`: `50.8926 - 1.9609375 - 265 * 0.0198066 (5.248749) - 29/224 (0.129464) + 0.0100 + 1.4542 = 45.0176`; `ceil_0.01(45.0176 * 1.005) = ceil_0.01(45.2427) = 45.25` (`45.250`) plus explicit `p18_buf[64]` ring charge `0.375` = `45.625`.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 68.615866`, `T_online = 2^55.54803`, `T_total = 2^55.59040594`, **`time_log2 = 55.59041`** (`Trial 0 hot_static_ops_per_sol = 36.752 < 45.25`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,575,936`, `memory_log2_bytes = 20.5878`, `regions_count = 18`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.422`, `sens_2x = 56.30443`, `sens_scalar = 56.99184`, `sens_pre_58p17 = 58.38716`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.59041 + 0.5878 = 56.17821`.

## 30. Twenty-First Derivation Step: The Step-18 Kernel Evaluates Its Profile Constants At Kernel Setup And Shares Partial Sums (`158 / 207 -> 125 / 168` Ops, Charge `233 -> 194`) -> `time_log2 = 55.58531`

1. **Direct Base & What Changes.** Builds on direct filed base `f83df1fa-1a36-400c-92a2-5662bb3157f4` (`55.59041`, program SHA-256 `46839bb0a071162c020056f7158b25c03d1b889e229737b2ddd33eb7f1be0ba3`, `65,437 B`) and changes `experiments/v3_rf1_r38.py` in exactly five hunks of `verify_step18_abort`/`compute_exact_ledger`: (i) line `679`: the kernel's `vm.A/S/B/X/Br` are bound to the local names `A, S, B, X, Br` (bytes only, no op); (ii) lines `690..701`: the kernel body `ker` below its first two lines (`14` lines, `690..703` of the base) is rewritten as `12` lines by the identities of item 2; (iii) lines `705..708`: `4` lines holding the profile constants it uses are evaluated once at kernel setup, before the `128`-draw loop of `verify_step18_abort`; (iv) line `726`: the Step-18 charge `233.0` becomes `194.0` (`168` worst-case kernel ops `+ 26` m7 unpack); (v) line `985`: the Trial 0 bound `s18w <= 207` becomes `s18w <= 168`. The hot loop, the state table, the `PCS` record, the RAM map (`18` regions, `PB = 1,575,936`, `memory_log2_bytes = 20.5878`), the call rates and every other ledger term are unchanged. The program is `65,446 B <= 65,516 B`.
2. **The Identities (all exact in `Z / 2^256`, so the corresponding `z7` and `de18` words and the `Maj_18` branch condition are `256`-bit identical to the base kernel's, not only in their low `32` bits; `x7q`, which is `x7` minus a constant, and the removed `e2` and `w1` have no counterpart in the base kernel).** (a) *Profile constants.* `aB`, `v5`, `z4`, `z5`, `CORE_A`, `CORE_E`, `CORE_AP`, `CORE_EP`, `K8`, `A_DIFF`, `DE16_DOM` are fixed numbers of the profile; the base kernel executed `x5 = v5 - K - (S1k(aB) + cK(aB, E6, E5))` and `fs1(x5)` on them at every call (`13 + 8` ops that touch no input), and `cK(v6, v5, aB)`, `mj(a6, z5, z4)`, `cK(e16p, u5, e14p)`, `S(e14p, aB)`, `A(z5, A_DIFF)` each with one or two constant operands. They are now evaluated once at kernel setup (before the `128`-draw loop, lines `705..708`) by the same expressions (the way the kernel's own line `(CORE_E[6] + K8[17]) & M32` and the typed constants of Sections 24 and 27 are), and `cK(x, y, z) = z ^ (x & (y ^ z))` with constant `y, z` costs `B, X` (`2`), `mj(a6, z5, z4) = (a6 & (z5 ^ z4)) + (z5 & z4)` costs `B` plus a constant (the two terms have disjoint bits). (b) *Shared majority XORs.* `maj(x, y, z) = y ^ ((x ^ y) & (y ^ z))`; the three consecutive majorities `mj(Q0, Q1, Q2)`, `mj(a0, Q0, Q1)`, `mj(a1, a0, Q0)` share `Q0 ^ Q1` and `a0 ^ Q0`: `10` ops instead of `12`. (c) *Ring identities.* With `T1 = S0a(a0) + mj(a0, Q0, Q1)`, `D1 = a1 - T1` and `e1 = D1 + Q2` (same `3` ops as before), `w1 = e1 - Q2 - Q6 - K8[1] - U1 = D1 - Q6 - K8[1] - U1` and `w2 = (a2 + Q1 - S0a(a1) - mj(a1, a0, Q0)) - (Q1 + Q5 + K8[2]) - U2` where `Q1` is added and subtracted: it is removed (`e2` is no longer formed). (d) *Constants merged.* `x7 = fs1(x5) + aq + fs0(w2) + w1`, `z7 = t17 + x7 + t27`, `v7 = CORE_A[10] + t17 + x7`, `u7 = CORE_AP[10] + tp7 + x7` are sums: the shared partial sum `txq = (S1k(v6) + cK(v6, v5, aB)) + x7q` serves `z7` and `v7`, and the kernel-setup constants are folded into `CZ`, `CV`, `CU` (one add each). (e) The five-op rejection test, `e16p`, the two `S1a`, the two `cK` of the last line and the final mask are unchanged. The inputs that depend on the target `v` (`e6, a2, q1c, e4c, c0c, aq`, the words of the `PCS[v*4]` record) are used exactly as before, as free inputs of the kernel; no per-`v` word is added or derived.
3. **Enumerated Op Counts (Receipt: per-line trace of the program itself).** The kernel is straight-line apart from the one `Maj_18` branch, so the count of each line is the same on every call that reaches it.

| Base kernel line(s) | Ops | New kernel line(s) | Ops |
|---|---:|---|---:|
| `t17`, `t27` | `24` | (inside `txq`, `z7`) | |
| `a1`, `e4`, `a0` | `11` | `a1`, `a0` | `11` |
| `e0` | `14` | `p01`, `e0` | `14` |
| `e1`, `e2` | `30` | `pa0`, `D1`, `e1` | `14` |
| `w1` | `16` | (in `x7q`) | |
| `w2` | `16` | `w2` | `28` |
| `x5` | `13` | (kernel-setup constant) | `0` |
| `x7`, `z7` | `21` | `x7q` | `24` |
| | | `txq` | `11` |
| | | `z7` | `11` |
| `Maj_18` branch line | `13` | `Maj_18` branch line | `12` |
| **reject path (through the branch)** | **`158`** | | **`125`** |
| `e14p`, `u5`, `e16p` | `4` | `e16p` | `2` |
| `tp7` | `12` | (inside `u7`) | |
| `v7`, `u7` | `4` | `u7`, `v7` | `13` |
| `de18` | `28` | `de18` | `27` |
| final `Br` | `1` | final `Br` | `1` |
| **worst case (pass path)** | **`207`** | | **`168`** |

   The reject path saves `33` and the pass path `39` ops on every call (not on average). The kernel's own check of the final answer against the independently computed `Maj_18` and `dE_18` conditions (`rm`, `rd`) reports `0` mismatches.
4. **Checksummed Paired Receipts Embedded (`0` differences).** The base kernel and the new kernel are run on the same draws (same seeds, same reconstructed pairs) and the full `256`-bit values of `z7` (every draw) and `de18` (every pass-path draw) are compared; then the per-line counts of both kernels; then the organizer experiments of both programs.
```text
# 60 seeds (7,680 draws): base kernel vs new kernel, 256-bit z7 and de18
seeds 60 dbg_events 8321 pass_events(de18) 641 seed_mismatches 0 verify_mism_sum 0
old rej/pass max [158] [207] -> new [125] [168]
# 200 seeds (25,600 draws): base kernel vs new kernel, 256-bit z7 and de18
seeds 200 dbg_events 27716 pass_events(de18) 2116 seed_mismatches 0 verify_mism_sum 0
old rej/pass max [158] [207] -> new [125] [168]
# per-line operation counts of the base kernel and the new kernel (pass path)
== base program calls 128 pass-path 13 reject 115
   0  e6,a2,_,q1c,e4c,c0c=pc[:6];aq=pc[11]
  24  t17=vm.A(vm.A((CORE_E[6]+K8[17])&M32,S1k(v6)),cK(v6,v5,aB));t27=vm.A(S0k(a6),mj(a6,z5,z4))
  11  a1=vm.A(e5,q1c);e4=vm.S(e4c,cK(CORE_E[0],e6,e5));a0=vm.A(vm.A(e4,c0c),mj(CORE_A[0],a2,a1))
  14  e0=vm.A(a0,vm.S(vm.S(Q[3],S0k(Q[0])),mj(Q[0],Q[1],Q[2])))
  30  e1=vm.S(vm.A(a1,Q[2]),vm.A(S0a(a0),mj(a0,Q[0],Q[1])));e2=vm.S(vm.A(a2,Q[1]),vm.A(S0a(a1),mj(a1,a0,Q[0])))
  16  w1=vm.S(vm.S(e1,vm.A(vm.A(Q[2],Q[6]),K8[1])),vm.A(S1a(e0),cK(e0,Q[4],Q[5])))
  16  w2=vm.S(vm.S(e2,vm.A(vm.A(Q[1],Q[5]),K8[2])),vm.A(S1a(e1),cK(e1,e0,Q[4])))
  13  x5=vm.S(vm.S(v5,(CORE_A[8]+CORE_E[4]+K8[15])&M32),vm.A(S1k(aB),cK(aB,CORE_E[6],CORE_E[5])))
  21  x7=vm.A(vm.A(fs1(x5),aq),vm.A(fs0(w2),w1));z7=vm.A(vm.A(t17,x7),t27)
  13  if vm.Br(vm.B(vm.X(mj(z7,a6,z5),mj(z7,vm.A(a6,4),vm.A(z5,A_DIFF))),M32)):return False
   4  e14p=vm.X(aB,0x21000);u5=vm.X(v5,0x200);e16p=vm.B(vm.A(v6,DE16_DOM),M32)
  12  tp7=vm.A(vm.A((CORE_EP[6]+K8[17])&M32,S1k(e16p)),cK(e16p,u5,e14p))
   4  v7=vm.A(vm.A(CORE_A[10],t17),x7);u7=vm.A(vm.A(CORE_AP[10],tp7),x7)
  28  de18=vm.B(vm.S(vm.A(vm.A(vm.S(e14p,aB),S1a(u7)),cK(u7,e16p,u5)),vm.A(S1a(v7),cK(v7,v6,v5))),M32)
   1  RETURN-LINE (Br)
pass total 207 (return-line Br counted)
reject-call snapshots (last): 10
== new program calls 128 pass-path 13 reject 115
   0  e6,a2,_,q1c,e4c,c0c=pc[:6];aq=pc[11]
  11  a1=A(e5,q1c);a0=A(A(S(e4c,cK(CORE_E[0],e6,e5)),c0c),mj(CORE_A[0],a2,a1))
  14  p01=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p01,X(Q[1],Q[2])))))
  14  pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p01))));e1=A(D1,Q[2])
  28  w2=S(S(S(S(S(S(a2,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),K8[2]),S1a(e1)),cK(e1,e0,Q[4]))
  24  x7q=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq)
  11  txq=A(A(S1k(v6),X(aB,B(v6,DV))),x7q)
  11  z7=A(A(txq,A(S0k(a6),B(a6,K1B))),CZ)
  12  if Br(B(X(mj(z7,a6,z5),mj(z7,A(a6,4),Z5P)),M32)):return False
   2  e16p=B(A(v6,DE16_DOM),M32)
  13  u7=A(A(A(S1k(e16p),X(E14P,B(e16p,DKE))),x7q),CU);v7=A(txq,CV)
  27  de18=B(S(A(A(CD,S1a(u7)),cK(u7,e16p,U5)),A(S1a(v7),cK(v7,v6,v5))),M32)
   1  RETURN-LINE (Br)
pass total 168 (return-line Br counted)
reject-call snapshots (last): 9
# organizer experiments vs the base program
verify trial 0 pairs equal True differing observation keys: [('step18_worst_ops', 207, 168)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.422, 6.419), ('ops_per_sol', 68.615866, 68.366305), ('primary_scalar_score', 55.59041, 55.58531), ('primary_time_log2', 55.59041, 55.58531), ('sens_2x_hot_np', 56.30443, 56.30133), ('sens_adverse_h3_m0p5b', 56.07812, 56.07297), ('sens_adverse_h3_m1p0b', 56.56937, 56.56419), ('sens_pre_58p17', 58.38716, 58.38643), ('sens_scalar_nobitslice', 56.99184, 56.98991), ('sens_zero_enrichment', 56.28025, 56.27508)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: []
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 36.752), (6, 46, 48, 36.752)] seconds 30.4
```
5. **Pointwise Dominance Charge (only the Step-18 term moves).** `hot_np = 45.250 + 0.375` ring is unchanged (the hot loop is untouched). The Step-18 term is the declared rate times the charged worst case: `0.006399 x (168 + 26) = 0.006399 x 194.0 = 1.241406` ops/sol (base: `0.006399 x 233.0 = 1.490967`). Every call that reaches the kernel executes at most `168` kernel ops (`125` on a reject) against the charged `168`, so the charge dominates every call.
6. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.241406 + 0.015 = 68.366305`, `T_online = 2^55.54277`, `T_total = 2^55.58530162`, **`time_log2 = 55.58531`** (`Trial 0 hot_static_ops_per_sol = 36.752 < 45.25`, `step18_worst_ops = 168`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,575,936`, `memory_log2_bytes = 20.5878`, `regions_count = 18`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.419`, `sens_2x = 56.30133`, `sens_scalar = 56.98991`, `sens_pre_58p17 = 58.38643`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.58531 + 0.5878 = 56.17311`.

## 31. Twenty-Second Derivation Step: Three Per-`v` Derived Words In The `PCS` Record Shorten The Step-18 Kernel (`125 / 168 -> 119 / 162` Ops, Charge `194 -> 188`) -> `time_log2 = 55.58452`

1. **Direct Base & What Changes.** Builds on the program of Section 30 (`time_log2 = 55.58531` in that section's own ledger, `65,446 B`) and changes `experiments/v3_rf1_r38.py` in seven hunks: (i) line `132`: one line builds `PCD`, the three derived words of every `PCS` entry (below), and asserts that the `12` words of the entry and the `3` derived words fit the `16` `32`-bit slots of the `64 B` first part of the record; (ii) line `231` (deleted): the helper `_wC`, defined but called nowhere (the Section 23 step that replaced it left the definition behind), is removed to pay the bytes of (i); (iii) lines `689..690`: `ker` reads `q1c, e4c` and `aq` from the entry, and the `a1`/`a0` line; (iv) line `693`: the `w2` line; (v) line `706`: the kernel setup reads the three words of `PCD[0]` next to the other profile constants; (vi) line `726`: the Step-18 charge `194.0` becomes `188.0` (`162` worst-case kernel ops `+ 26` m7 unpack); (vii) line `985`: the Trial 0 bound `s18w <= 168` becomes `s18w <= 162`. The hot loop, the state table, the call rates, the RAM map (`18` regions, `PB = 1,575,936`, `memory_log2_bytes = 20.5878`) and every other ledger term are unchanged. The program is `65,508 B <= 65,516 B`.
2. **The Three Words And Where They Live.** For every `v` (the entries `PCS[4 v + j]` share them) the program derives, from the words `e6, a2, c0c` of its own entry and the profile constants `CORE_E[0]`, `CORE_A[0]`, `K8[2]` (all `32`-bit): `Cv0 = c0c - (CORE_E[0] & e6) + (CORE_A[0] & a2)`, `K1 = CORE_A[0] ^ a2`, `Ca2 = a2 - K8[2]`, each reduced mod `2^256` like every kernel sum. They are built once at module load, as `PCS` itself is (no operation is charged for building a table of constants), and stored in the record that already exists: the `PCS[v*4]` record is `5` 256-bit words, the `12 x 32` bit of the entry occupy `384` bit of the first `64 B` and `16 B` were pad; the three words take `12 B` of that pad (`15 x 32 = 480` bit `<= 512`), the record stays `160 B`, the fetch of `5` words is charged exactly as in Section 29 (`vm.ops += 16` per hot iteration, unchanged), no region grows and `code_binary`, `row_pat` and `pcs_rec` keep their Section 29 sizes. The kernel's other per-`v` inputs (`q1c`, `e4c`, `aq`) are read from the entry exactly as before; `e6`, `a2` and `c0c` are no longer read by the kernel.
3. **The Identities (exact in `Z / 2^256`).** With `NX = 2^256 - 1 - CORE_E[0]` (bits outside `CORE_E[0]`): `cK(CORE_E[0], e6, e5) = (e5 & NX) + (CORE_E[0] & e6)` (bitwise `ch` with constant `x, y`: `z` where `x = 0`, `y` where `x = 1`; the two terms have disjoint bits) and `mj(CORE_A[0], a2, a1) = (a1 & K1) + (CORE_A[0] & a2)` (bitwise majority with constant `x, y`; disjoint bits). Hence `a0 = e4c - cK + c0c + mj = (e4c + Cv0) - (e5 & NX) + (a1 & K1)` : `5` ops (`A, B, S, B, A`) instead of `10`, and `w2 = (a2 - K8[2]) - S0a(a1) - mj - Q5 - S1a(e1) - cK` starts from `Ca2`: one subtraction less. The remaining lines, including the Section 30 sums, are untouched.
4. **Enumerated Op Counts (Receipt: per-line trace of the program itself).**

| Section 30 kernel line(s) | Ops | Kernel line(s) now | Ops |
|---|---:|---|---:|
| `a1`, `a0` | `11` | `a1`, `a0` | `6` |
| `w2` | `28` | `w2` | `27` |
| other lines up to the branch (`e0`, `e1`, `x7q`, `txq`, `z7`, the `Maj_18` branch line) | `86` | unchanged | `86` |
| **reject path (through the branch)** | **`125`** | | **`119`** |
| lines after the branch (`e16p`, `u7`/`v7`, `de18`, final `Br`) | `43` | unchanged | `43` |
| **worst case (pass path)** | **`168`** | | **`162`** |

   The reject path saves `6` and the pass path `6` ops on every call (not on average).
5. **Checksummed Paired Receipts Embedded (`0` differences).** The Section 30 kernel and the new kernel are run on the same draws and the full `256`-bit `z7` (every draw) and `de18` (every pass-path draw) are compared; then the per-line counts of both kernels; then the organizer experiments of both programs.
```text
# 200 seeds (25,600 draws): base kernel vs new kernel, 256-bit z7 and de18
seeds 200 dbg_events 27716 pass_events(de18) 2116 seed_mismatches 0 verify_mism_sum 0
old rej/pass max [125] [168] -> new [119] [162]
# per-line operation counts of the base kernel and the new kernel (pass path)
== base program calls 128 pass-path 13 reject 115
   0  e6,a2,_,q1c,e4c,c0c=pc[:6];aq=pc[11]
  11  a1=A(e5,q1c);a0=A(A(S(e4c,cK(CORE_E[0],e6,e5)),c0c),mj(CORE_A[0],a2,a1))
  14  p01=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p01,X(Q[1],Q[2])))))
  14  pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p01))));e1=A(D1,Q[2])
  28  w2=S(S(S(S(S(S(a2,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),K8[2]),S1a(e1)),cK(e1,e0,Q[4]))
  24  x7q=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq)
  11  txq=A(A(S1k(v6),X(aB,B(v6,DV))),x7q)
  11  z7=A(A(txq,A(S0k(a6),B(a6,K1B))),CZ)
  12  if Br(B(X(mj(z7,a6,z5),mj(z7,A(a6,4),Z5P)),M32)):return False
   2  e16p=B(A(v6,DE16_DOM),M32)
  13  u7=A(A(A(S1k(e16p),X(E14P,B(e16p,DKE))),x7q),CU);v7=A(txq,CV)
  27  de18=B(S(A(A(CD,S1a(u7)),cK(u7,e16p,U5)),A(S1a(v7),cK(v7,v6,v5))),M32)
   1  RETURN-LINE (Br)
pass total 168 (return-line Br counted)
reject-call snapshots (last): 9
== new program calls 128 pass-path 13 reject 115
   0  q1c,e4c=pc[3:5];aq=pc[11]
   6  a1=A(e5,q1c);a0=A(S(A(e4c,Cv0),B(e5,M256^CORE_E[0])),B(a1,K1))
  14  p01=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p01,X(Q[1],Q[2])))))
  14  pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p01))));e1=A(D1,Q[2])
  27  w2=S(S(S(S(S(Ca2,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),S1a(e1)),cK(e1,e0,Q[4]))
  24  x7q=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq)
  11  txq=A(A(S1k(v6),X(aB,B(v6,DV))),x7q)
  11  z7=A(A(txq,A(S0k(a6),B(a6,K1B))),CZ)
  12  if Br(B(X(mj(z7,a6,z5),mj(z7,A(a6,4),Z5P)),M32)):return False
   2  e16p=B(A(v6,DE16_DOM),M32)
  13  u7=A(A(A(S1k(e16p),X(E14P,B(e16p,DKE))),x7q),CU);v7=A(txq,CV)
  27  de18=B(S(A(A(CD,S1a(u7)),cK(u7,e16p,U5)),A(S1a(v7),cK(v7,v6,v5))),M32)
   1  RETURN-LINE (Br)
pass total 162 (return-line Br counted)
reject-call snapshots (last): 9
# organizer experiments vs the base program
verify trial 0 pairs equal True differing observation keys: [('step18_worst_ops', 168, 162)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.419, 6.418), ('ops_per_sol', 68.366305, 68.327911), ('primary_scalar_score', 55.58531, 55.58452), ('primary_time_log2', 55.58531, 55.58452), ('sens_2x_hot_np', 56.30133, 56.30085), ('sens_adverse_h3_m0p5b', 56.07297, 56.07218), ('sens_adverse_h3_m1p0b', 56.56419, 56.56339), ('sens_pre_58p17', 58.38643, 58.38632), ('sens_scalar_nobitslice', 56.98991, 56.98961), ('sens_zero_enrichment', 56.27508, 56.27429)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: []
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 36.752), (6, 46, 48, 36.752)] seconds 30.1
```
6. **Pointwise Dominance Charge (only the Step-18 term moves).** `hot_np = 45.250 + 0.375` ring is unchanged. The Step-18 term is the declared rate times the charged worst case: `0.006399 x (162 + 26) = 0.006399 x 188.0 = 1.203012` ops/sol (base: `0.006399 x 194.0 = 1.241406`); every call executes at most `162` kernel ops against the charged `162` (`119` on a reject).
7. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.203012 + 0.015 = 68.327911`, `T_online = 2^55.54196`, `T_total = 2^55.58451474`, **`time_log2 = 55.58452`** (`Trial 0 hot_static_ops_per_sol = 36.752 < 45.25`, `step18_worst_ops = 162`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,575,936`, `memory_log2_bytes = 20.5878`, `regions_count = 18`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.418`, `sens_2x = 56.30085`, `sens_scalar = 56.98961`, `sens_pre_58p17 = 58.38632`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.58452 + 0.5878 = 56.17232`. The `+392` ld/st/batch of the strict-64-register `C_16` accounting remains an upper bound and is not touched by this step.

## 32. Twenty-Third Derivation Step: The Variant-Row Fetch And The `(block, nonzero nibble v)` Scan Are Executed And Charged As `WordRAM256` Operations; The `var_w8_mask` Row Is Stored As An Ascending List Of `(v, variant set)` Fields -> `time_log2 = 55.59467`

1. **Why.** In the base program the per-block prologue of `verify_hot_static_e2e` fetched the row with `ht = (h0 >> 19) & 0x7FF; vm.ops += 2` and then, outside `WordRAM256`, combined the two halves (`mlo | (mhi << 64)`), extracted all `32` nibbles (`(m128 >> (4 v)) & 0xF`, a zero test for each) to find the nonzero `v` and later tested `(nib >> wi) & 1` for the `4` variants of every `v` that reached the variant loop. A real machine executes these shifts, masks and branches. This section prices them exactly, in the program, and restructures them to the cheapest exact form; the saving from the Sections 30-31 kernel steps is kept and the net result is what is claimed.
2. **The Row Encoding (same information, same region, same size).** Region `6` `var_w8_mask` keeps its `2,048 x 16 B` rows. Each row used to be the `32`-nibble variant mask `m128` (nibble `v` = one-hot set of the `4` variants `wi` of `PCS[4 v + wi]` that are feasible). It now holds the ascending list of the nonzero nibbles as `9`-bit fields: `field_k = v_k | (nib_k << 5)` at bit `9 k` (`v` in bits `0..4`, the variant set in bits `5..8`), the end is the zero word. All `2,048` rows are nonzero; the number of nonzero nibbles per row is `1..9` (`13 / 54 / 202 / 444 / 562 / 433 / 269 / 65 / 6` rows for `1..9`; total `10,368` over `2,048` rows, mean exactly `81/16 = 5.0625`), so a row needs at most `81` bits `<= 128`. The `47` rows that the program ships (`M11_DICT`, used by Trial 0) are stored in this form (the literal shrinks by about `760 B`).
3. **Stage 1 Builds The Encoded Row (counted).** After the Stage-1 pass of Section 3 has produced the `2,048` nibble rows, one more pass converts each row: for `v = 0..31`, `nib = B(R(m, 4 v), 15)` (`B` for `v = 0`), `Br(nib)`, and for each nonzero `nib` `f = O(L(nib, 5), v)`, `acc = O(acc, L(f, sh))`, `sh = A(sh, 9)`, then `1` store. Executed with `WordRAM256` operations on the full table (receipt below): `2,048` rows, `0` mismatching encodings, `248,448` ops in all (`121.31` per row, at most `141`), i.e. `91.1` compressions `= 2^6.51`, inside the `A_table` / Stage-1 allowance (`<= 2^20.6` compressions, Section 3); `preprocessing_log2 = 50.48`, the memory map and `PB = 1,575,936` are unchanged.
4. **The Charged Per-Block Work (executed by the program).** (a) Row fetch, executed over the rows of Region `6`: `w = Ld(A(917504, B(R(h0, 15), 0x7FE0)))` (`R, B, A, Ld` = `4`), `s = B(R(h0, 12), 128)` (`2`), `row = B(R(w, s), 2^128 - 1)` (`2`) = `8` ops; the `47` rows the program ships are placed in machine memory at their addresses `917504 + 16 ht` and every row is read by this load (the Trial 0 seeds touch only these buckets); the base charged `R, B` plus `vm.ops += 2` = `4`, so the fetch costs `+4` over the base. (b) The existing `Br(m128)` is kept. (c) The scan is a loop in `WordRAM256` operations over the row `x`: `Br(x)`, `v = B(x, 31)`, `x = R(x, 9)` (`3` ops per nonzero `v`) and a final `Br` that exits (`1`). (d) For each `v` that reaches the variant loop, each of the `4` variants is tested as `Br(B(x_v, 1 << (5 + wi)))` (`2` ops each, `8` per such `v`; the field bits are read straight from the row, no `nib` extraction). Everything else in the loop body is unchanged. Per block: `4 + 3 n_nz + 1 + 8 r`, where `n_nz` is the number of nonzero nibbles of the block's row (exact mean over the table: `5.0625`) and `r` the number of `v` entering the variant loop.
5. **The Variant-Loop Count `r` Is Capped, Not Declared.** `r`, the number of `v` that enter the variant loop in a block, satisfies `r <= n_nz <= 9` deterministically: every nonzero nibble is visited once and `n_nz <= 9` is the exact maximum over the `2,048` rows. It is not a constant: over `46` seeds (`2,208` blocks) the mean is `r = 0.9203` but single blocks reach `r = 2, 3` and more (a block with `n_nz = 6`, `r = 3` executes `47` extra operations), so neither the mean nor a declared `1.0` bounds a block. The ledger uses the cap. The e2e check reports `mism = 0` on every seed `7..52` (the solution sets are those of the base order: the fields are visited in ascending `v`).
6. **Pointwise Dominance Charge.** Extra per block over the base charge: `4 + 3 n_nz + 1 + 8 r` with `r <= n_nz <= 9`, hence at most `4 + 27 + 1 + 72 = 104` ops in every block of every run (the fetch is exactly `+4` over the old charge, the exit test `1`), charged `ceil6(104 / 209.33) = 0.496824` ops/sol (`209.33` = solutions per block, `N_sol_req / M_blk`) and added as an explicit term of `compute_exact_ledger()` (`+ 0.496824`); the hot-loop term `hot_np = 45.250 + 0.375` ring is unchanged, as is every other term. The table mean (`4 + 3 x 5.0625 + 1 + 8 x 0.92 = 28.2`) is not used.
7. **Checksummed Receipts Embedded (`0` differences).**
```text
# Stage-1 re-encoding pass of the 2,048 rows, executed with WordRAM256 ops
rows 2048 mismatching encodings 0 ops total 248448 per row mean 121.31 max 141 compressions 91.1
# per seed: extra ops of the program over the base program == 4 + 3 nz + 1 + 8 reach summed over its blocks (exact), seeds 7..29
seed 7 blocks 48 sols 42932/42932 mism 0/0 nonzero_v/block 5.1458 reach/block 1.0000 extra ops 1365 == formula 1365 : OK
seed 8 blocks 48 sols 6696/6696 mism 0/0 nonzero_v/block 4.8125 reach/block 0.8958 extra ops 1277 == formula 1277 : OK
seed 9 blocks 48 sols 10372/10372 mism 0/0 nonzero_v/block 5.3333 reach/block 0.9375 extra ops 1368 == formula 1368 : OK
seed 10 blocks 48 sols 17498/17498 mism 0/0 nonzero_v/block 4.7292 reach/block 0.8542 extra ops 1249 == formula 1249 : OK
seed 11 blocks 48 sols 8856/8856 mism 0/0 nonzero_v/block 4.9792 reach/block 0.7083 extra ops 1229 == formula 1229 : OK
seed 12 blocks 48 sols 12684/12684 mism 0/0 nonzero_v/block 4.8750 reach/block 0.8542 extra ops 1270 == formula 1270 : OK
seed 13 blocks 48 sols 8492/8492 mism 0/0 nonzero_v/block 5.0208 reach/block 0.7083 extra ops 1235 == formula 1235 : OK
seed 14 blocks 48 sols 4496/4496 mism 0/0 nonzero_v/block 5.0625 reach/block 0.8333 extra ops 1289 == formula 1289 : OK
seed 15 blocks 48 sols 9712/9712 mism 0/0 nonzero_v/block 5.2708 reach/block 0.9375 extra ops 1359 == formula 1359 : OK
seed 16 blocks 48 sols 20164/20164 mism 0/0 nonzero_v/block 5.0208 reach/block 0.8125 extra ops 1275 == formula 1275 : OK
seed 17 blocks 48 sols 8988/8988 mism 0/0 nonzero_v/block 5.2292 reach/block 0.8958 extra ops 1337 == formula 1337 : OK
seed 18 blocks 48 sols 14348/14348 mism 0/0 nonzero_v/block 5.0417 reach/block 0.8333 extra ops 1286 == formula 1286 : OK
seed 19 blocks 48 sols 16764/16764 mism 0/0 nonzero_v/block 5.4375 reach/block 0.9375 extra ops 1383 == formula 1383 : OK
seed 20 blocks 48 sols 19652/19652 mism 0/0 nonzero_v/block 5.3125 reach/block 0.9375 extra ops 1365 == formula 1365 : OK
seed 21 blocks 48 sols 8796/8796 mism 0/0 nonzero_v/block 5.0208 reach/block 0.8542 extra ops 1291 == formula 1291 : OK
seed 22 blocks 48 sols 2544/2544 mism 0/0 nonzero_v/block 5.0208 reach/block 1.0417 extra ops 1363 == formula 1363 : OK
seed 23 blocks 48 sols 22014/22014 mism 0/0 nonzero_v/block 5.0833 reach/block 1.0625 extra ops 1380 == formula 1380 : OK
seed 24 blocks 48 sols 26710/26710 mism 0/0 nonzero_v/block 5.0208 reach/block 0.8958 extra ops 1307 == formula 1307 : OK
seed 25 blocks 48 sols 26600/26600 mism 0/0 nonzero_v/block 5.2500 reach/block 0.9375 extra ops 1356 == formula 1356 : OK
seed 26 blocks 48 sols 5594/5594 mism 0/0 nonzero_v/block 5.0625 reach/block 0.8333 extra ops 1289 == formula 1289 : OK
seed 27 blocks 48 sols 16222/16222 mism 0/0 nonzero_v/block 5.4792 reach/block 1.0833 extra ops 1445 == formula 1445 : OK
seed 28 blocks 48 sols 16492/16492 mism 0/0 nonzero_v/block 5.2917 reach/block 1.0417 extra ops 1402 == formula 1402 : OK
seed 29 blocks 48 sols 6514/6514 mism 0/0 nonzero_v/block 4.7083 reach/block 0.8333 extra ops 1238 == formula 1238 : OK
TOTAL blocks 1104 nonzero_v/block 5.0960 reach/block 0.9013 extra ops/block 27.498; bad seeds 0; reach histogram [(0, 434), (1, 408), (2, 209), (3, 44), (4, 8), (5, 1)]
# seeds 30..52
seed 30 blocks 48 sols 11914/11914 mism 0/0 nonzero_v/block 5.1250 reach/block 0.9375 extra ops 1338 == formula 1338 : OK
seed 31 blocks 48 sols 18986/18986 mism 0/0 nonzero_v/block 4.8333 reach/block 0.8958 extra ops 1280 == formula 1280 : OK
seed 32 blocks 48 sols 15450/15450 mism 0/0 nonzero_v/block 5.1458 reach/block 0.8750 extra ops 1317 == formula 1317 : OK
seed 33 blocks 48 sols 21910/21910 mism 0/0 nonzero_v/block 5.3333 reach/block 0.9375 extra ops 1368 == formula 1368 : OK
seed 34 blocks 48 sols 8810/8810 mism 0/0 nonzero_v/block 5.1875 reach/block 1.0208 extra ops 1379 == formula 1379 : OK
seed 35 blocks 48 sols 4990/4990 mism 0/0 nonzero_v/block 4.7917 reach/block 0.9375 extra ops 1290 == formula 1290 : OK
seed 36 blocks 48 sols 11236/11236 mism 0/0 nonzero_v/block 5.1667 reach/block 0.8542 extra ops 1312 == formula 1312 : OK
seed 37 blocks 48 sols 10920/10920 mism 0/0 nonzero_v/block 5.4375 reach/block 1.1250 extra ops 1455 == formula 1455 : OK
seed 38 blocks 48 sols 4838/4838 mism 0/0 nonzero_v/block 5.0625 reach/block 1.0000 extra ops 1353 == formula 1353 : OK
seed 39 blocks 48 sols 17758/17758 mism 0/0 nonzero_v/block 5.4792 reach/block 1.0208 extra ops 1421 == formula 1421 : OK
seed 40 blocks 48 sols 13282/13282 mism 0/0 nonzero_v/block 4.8542 reach/block 0.9792 extra ops 1315 == formula 1315 : OK
seed 41 blocks 48 sols 7644/7644 mism 0/0 nonzero_v/block 4.8333 reach/block 0.7708 extra ops 1232 == formula 1232 : OK
seed 42 blocks 48 sols 11110/11110 mism 0/0 nonzero_v/block 4.9583 reach/block 1.0208 extra ops 1346 == formula 1346 : OK
seed 43 blocks 48 sols 11374/11374 mism 0/0 nonzero_v/block 4.9375 reach/block 0.8958 extra ops 1295 == formula 1295 : OK
seed 44 blocks 48 sols 18246/18246 mism 0/0 nonzero_v/block 4.9583 reach/block 1.0625 extra ops 1362 == formula 1362 : OK
seed 45 blocks 48 sols 9452/9452 mism 0/0 nonzero_v/block 5.2292 reach/block 1.0625 extra ops 1401 == formula 1401 : OK
seed 46 blocks 48 sols 22792/22792 mism 0/0 nonzero_v/block 4.9583 reach/block 1.0833 extra ops 1370 == formula 1370 : OK
seed 47 blocks 48 sols 5840/5840 mism 0/0 nonzero_v/block 5.2708 reach/block 0.8958 extra ops 1343 == formula 1343 : OK
seed 48 blocks 48 sols 19152/19152 mism 0/0 nonzero_v/block 4.9583 reach/block 0.9375 extra ops 1314 == formula 1314 : OK
seed 49 blocks 48 sols 13068/13068 mism 0/0 nonzero_v/block 4.9583 reach/block 1.0833 extra ops 1370 == formula 1370 : OK
seed 50 blocks 48 sols 7698/7698 mism 0/0 nonzero_v/block 5.0417 reach/block 0.6042 extra ops 1198 == formula 1198 : OK
seed 51 blocks 48 sols 8938/8938 mism 0/0 nonzero_v/block 4.8333 reach/block 0.8333 extra ops 1256 == formula 1256 : OK
seed 52 blocks 48 sols 15140/15140 mism 0/0 nonzero_v/block 4.6250 reach/block 0.7708 extra ops 1202 == formula 1202 : OK
TOTAL blocks 1104 nonzero_v/block 5.0426 reach/block 0.9393 extra ops/block 27.642; bad seeds 0; reach histogram [(0, 417), (1, 419), (2, 198), (3, 59), (4, 10), (5, 1)]
# organizer experiments vs the Section 31 program
verify trial 0 pairs equal True differing observation keys: [('hot_static_ops_per_sol', 36.752, 36.86)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.418, 6.424), ('ops_per_sol', 68.327911, 68.824735), ('primary_scalar_score', 55.58452, 55.59467), ('primary_time_log2', 55.58452, 55.59467), ('sens_2x_hot_np', 56.30085, 56.30703), ('sens_adverse_h3_m0p5b', 56.07218, 56.08242), ('sens_adverse_h3_m1p0b', 56.56339, 56.57369), ('sens_pre_58p17', 58.38632, 58.38778), ('sens_scalar_nobitslice', 56.98961, 56.99345), ('sens_zero_enrichment', 56.27429, 56.28455)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: []
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 36.86), (6, 46, 48, 36.86)] seconds 28.6
```
8. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.203012 + 0.015 + 0.496824 = 68.824735`, `T_online = 2^55.55241`, `T_total = 2^55.59466413`, **`time_log2 = 55.59467`** (`Trial 0 hot_static_ops_per_sol = 36.860 < 45.25`, `step18_worst_ops = 162`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,575,936`, `memory_log2_bytes = 20.5878`, `regions_count = 18`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.424`, `sens_2x = 56.30703`, `sens_scalar = 56.99345`, `sens_pre_58p17 = 58.38778`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.59467 + 0.5878 = 56.18247`. The `+392` ld/st/batch of the strict-64-register `C_16` accounting remains an upper bound and is not touched by this step.

## 33. Twenty-Fourth Derivation Step: The Audited Hot-Kernel Rows Are Executed And Charged; The Hit Enumerations `Z1` / `Z2` Are Table-Driven (`3 x 8 KiB`, Region `19`, Peak `1,600,512 B`) -> `time_log2 = 55.57898`

1. **Why.** The hot kernel of `verify_hot_static_e2e` performed, in plain Python outside `WordRAM256`, the data-dependent counters and loop controls that a real machine must execute: the slot counter and wrap test of the `16`-hit groups, the `sl > 0` test, the loop control of partial flushes, the `nh < 40` dispatch, the cache-flag test, the batch/append count, the hoisted shift of the `vh` words, the `if pb:` test and the group loop of `_sw7_resid`. They were found by an independent audit of the function and its helpers, checked by an independent verifier per finding (`5` further findings were refuted), and are charged here as executed `WordRAM256` work, one lump at its site with its ISA derivation (item 3). The same audit measured that the two hit enumerations are the largest single block of the hot kernel (`Z2` `3.84` and `Z1` `2.29` ops/sol, `7.7` and `19.5` ops per hit): item 2 replaces them by table lookups, exactly (same hit lists in the same ascending order), and charges the tables.
2. **The Table-Driven Enumerations (executed, exact, pointwise credits).** Region `19` `enum_tab` (`24,576 B` = `3 x 256` words of `32 B`, `[1,575,936, 1,600,512)`) holds, for every byte value `b` (all derived from `b` alone, no data), a word of up to `8` fields of `32` bit in ascending bit order, zero word = end: `T0[b]` field `k` = `((i_k << 9) | 2^31)`, `T1[b]` = `(((i_k + 8) << 9) | 2^31)`, `T2[b]` = `(i_k | 2^31)` where `i_k` is the position of the `k`-th set bit of `b`. They are built with `WordRAM256` operations (`_tb()`, `28,416` ops `= 10.4` compressions `= 2^3.4`, inside the `A_table` allowance; `preprocessing_log2 = 50.48` unchanged). (a) **`Z2`** (one `16`-bit word `ao` of one slot, with the `p18` build): `lo = B(ao, 255)`, `hi = R(ao, 8)`; per nonzero byte `Br`, `L(.,5)`, `A(base,.)`, `Ld`, and per hit `Br(e)`, `g = B(e, 15 << 9)`, `p18 = O(sb, g)`, `e = R(e, 32)`; when the leaf carries a `vh` pair one more `R(g, 9)` gives `b4` for `R(pl_b, b4)`. The base program charged `Z2` plus `L, O` per hit. Exhaustive over all `65,535` words: identical hit lists, `new <= old` for every word, and the exact minimum saving per `(hits h, nonzero bytes nb)` is `(1,1):0, (2,1):4, (2,2):5, (3,1):8, (3,2):9, (4,1):12, (4,2):13, (5,1):16, (5,2):17, (6,1):20, (6,2):21, (7,1):29, (7,2):25, ...` ops (`>= 4 (h - 1)` always). (b) **`Z1`** (`256`-bit mask, ascending absolute positions): per quarter `B`/`R`+`B` and `Br`; per nonzero quarter the `8` bytes (`2 + 7 x 3` ops), per nonzero byte `L, A, Ld` and a final `Br`, per hit `Br(e)`, `g = B(e, 255)`, `A(g, 64 qi + 8 bi)`, `e = R(e, 32)`: executed cost `= 11 + 23 nq + 4 nb + 4 h` exactly (`nq` nonzero quarters, `nb` nonzero bytes, `h` hits), against `>= 11 + nq + 14 h` for the base loop; hence a per-call saving `>= 10 h - 22 nq - 4 nb`. Derivation of the two bounds, which carry the `Z1` credit: *new cost.* For `qi = 0` the quarter is `B(mask, M4)` (`1`), for `qi = 1..3` `R` then `B` (`2` each), each followed by `Br(q)`: `7 + 4 = 11` ops for the four quarters, whatever the mask. A nonzero quarter runs the `8` bytes: byte `0` `B` + `Br` (`2`), bytes `1..7` `R`, `B`, `Br` (`3` each): `2 + 21 = 23`. A nonzero byte runs `L`, `A`, `Ld` (`3`) and, after its last hit, the failing `Br(e)` (`1`): `4`. Each hit runs `Br(e)`, `B(e, 255)`, `A(g, base)`, `R(e, 32)`: `4`. Total `11 + 23 nq + 4 nb + 4 h`. *Base cost.* Each of the four quarters costs the same `11` ops as above; each nonzero quarter ends with its failing `while Br(q)` (`+1`); each hit costs `f(p)`. *Proof by exhaustion over the branch outcomes:* every test of the loop looks at the low `32`, `16` and `6` bits of the remaining quarter value `q`, so the cost of a hit is a function of `p`, the position (`0..63`) of the lowest set bit of `q`, alone; the branch outcomes of the loop body are therefore exactly the `64` values of `p` (equivalently the `2 x 2 x 3 = 12` outcome combinations of the tests). Per hit: `Br(q)` (`1`); `B(t, M32)` `Br` (`2`, plus `R, A` = `2` if `p >= 32`); `B(t, 0xFFFF)` `Br` (`2`, plus `2` if `p mod 32 >= 16`); `B(t, 63)` `Br` (`2`; if `p mod 16 >= 6` plus `R, A` (`2`) and a second `B, Br` (`2`), and plus `2` more if `p mod 16 >= 12`); the final `A(n, B(R(CTZ6_REG, L(B(t, 63), 2)), 7))` (`B, L, R, B, A` = `5`); `q = B(q, S(q, 1))` (`S, B` = `2`). Hence `f(p) = 14 + 2 [p >= 32] + 2 [p mod 32 >= 16] + g(p mod 16)` with `g = 0, 4, 6` for `p mod 16 < 6`, `6..11`, `12..15`, and `min f = 14` (attained for `p = 0..5`). Executing the base loop on all `64` single-bit quarters returns `f(p)` in `{14, 16, 18, 20, 22, 24}` with minimum `14` and `f(0..5) = 14`, and the identity `cost = 11 + nq + sum f(p_i)` holds on `8,257` masks with `0` violations; so `>= 11 + nq + 14 h`. The new cost formula is exact and the base lower bound is attained (`min` of true saving minus bound `= 0`) on `33,230` masks with `0` violations. Both formulas are checked on `33,230` masks (singles, pairs, clusters, densities `0.01..0.97`) with `0` violations and identical output lists.
3. **The Charged Rows (each executed as a lump at its site; rates per solution, ratio estimator over `46` seeds, `623,688` solutions, `99.9%` UCB, rounded up at `6` places).** `B1` `0.362247`: per hit of `Z1`, `L(rm, 16)` slot-mask advance + `Br(rm)` wrap test (`2`). `B2` `0.005390`: the `sl > 0` test (`1`, the existing `2`-op mask lump stays). `B4` `0.072841`: runtime-length partial flushes (`nh < 128`) chunked by `16`: `2` loops x `(S, Br)` per chunk plus the extraction and pack ops of the padded slots (exact function `_pcost`). `B5` `0.006459`: `nh < 40` dispatch on partial flushes (`A, B, Br` = `3`). `B6` `0.004276`: cache-flag `Br` per `W4`-path flush. `C1` `0.061738`: hoisted `R(pl, bl)` per slot with a `vh` pair and `bl != 0`. `C2` `1.062084`: the append count of the `p18` batch, design: shift register `r = 224 - 32 c` (entries top-aligned, the pack `L, O` are the `W4` pack ops already charged), per append `S(r, 32)` and `Br(r)` (word full) `= 2`, `+1` to re-arm per completed word of `8` (the word `St` and pointer wrap stay in the Section 26 ring charge). `C4` `0.012845`: `Br` of `if pb:` per `(v, wi)` group. `D4` `0.011354`: `A, Br` per group of `7` in `_sw7_resid`. Sum `1.599234` ops/sol. For every seed the extra ops of the program over the program without the lumps equal the sum of the lumps exactly.
4. **The Credits Are Per-Call Lower Bounds On The True Saving, Not Mean Savings.** `Z2`: per call the exact minimum saving of item 2(a) for its `(h, nb)`, summed over the measured call mix (`0.0888` calls and exactly `0.5000` hits per solution) at the `99.9%` LCB `= 1.764005`, minus the one extra operation per hit on calls that carry a `vh` pair (`UCB 0.320732`): **`1.443272`**. `Z1`: `10 h - 22 nq - 4 nb` per call, LCB `= 0.922496` (`0.0055` calls, `0.148` hits per solution). The measured net saving of both enumerations (mean `3.62`, LCB `3.22` ops/sol) is not credited.
5. **Memory.** One region is appended: `19` `enum_tab` `[1,575,936, 1,600,512)` `24,576 B` (`24 KiB`); the first `18` regions are unchanged. `PB = 1,600,512 B` (`1.5263 MiB`), `log2 = 20.610102`, declared `memory_log2_bytes = 20.6102`, `ram_slack_bytes = 0`, `regions_count = 19`; the module-load assertion checks `PB`, the last two regions and the `PCS` record mapping. The `r38` board scores time only; the scalar projection carries the term: `55.57898 + 0.6102 = 56.18918`.
6. **Receipts Embedded (`0` differences).**
```text
# enumeration tables: build count and check against their definition
tables: 3 x 256 words, 768 words checked against the definition: identical
table build: 28416 WordRAM256 ops = 10.42 compressions = 2^3.38; peak PB 1600512, tables at TB0 1575936 TB1 1584128 TB2 1592320
# rows, credits and exactness over 46 seeds (aggregate)
﻿seeds 46 blocks 2208 solutions 623688; exact-check failures 0
  row B1  mean 0.296392 UCB99.9 0.362246538 -> ceil6 0.362247  (ops/block 83.721)
  row B2  mean 0.004323 UCB99.9 0.005389577 -> ceil6 0.005390  (ops/block 1.221)
  row B4  mean 0.057715 UCB99.9 0.072840081 -> ceil6 0.072841  (ops/block 16.303)
  row B5  mean 0.005272 UCB99.9 0.006458031 -> ceil6 0.006459  (ops/block 1.489)
  row B6  mean 0.004193 UCB99.9 0.004275719 -> ceil6 0.004276  (ops/block 1.184)
  row C1  mean 0.053322 UCB99.9 0.061737506 -> ceil6 0.061738  (ops/block 15.062)
  row C2  mean 1.061938 UCB99.9 1.062083774 -> ceil6 1.062084  (ops/block 299.963)
  row C4  mean 0.010351 UCB99.9 0.012844296 -> ceil6 0.012845  (ops/block 2.924)
  row D4  mean 0.008793 UCB99.9 0.011353614 -> ceil6 0.011354  (ops/block 2.484)
  SUM of ceil6 row UCBs (incl. C2) = 1.599234
  Z2: calls/sol 0.08884 hits/sol 0.50000 ; sum minsave/sol mean 1.816904 LCB 1.764005 ; vh-hits/sol mean 0.282325 UCB 0.320732 -> pointwise credit 1.443273 (floor6 1.443272)
  Z1: calls/sol 0.00548 hits/sol 0.14820 ; sum(10h-22nq-4nb)/sol mean 1.185493 LCB 0.922497 (floor6 0.922496)
  (reference) measured net saving of both enumerations: mean 3.623543 LCB 3.216236 ops/sol
  NET honest delta over D33B = rows 1.599234 - Z2 credit 1.443272 - Z1 credit 0.922496 = -0.766534 ops/sol
# per seed (seeds 7..52): rows as charged, counters, extra ops == sum of lumps, net saving of the enumerations (reference only)
{"seed": 7, "blocks": 48, "sols": 42932, "extra_ops": 53213, "sum_rows": 53213, "ok": true, "rows": {"B1": 4756, "B2": 61, "B4": 676, "B5": 69, "B6": 172, "C1": 1642, "C2": 45606, "C4": 157, "D4": 74}, "ctr": {"n_hits": 21466, "n_vhhits": 12354, "n_z1calls": 83, "n_z1h": 2378, "n_z1nb": 384, "n_z1nq": 131, "n_z2:10:2": 158, "n_z2:11:2": 146, "n_z2:12:2": 208, "n_z2:13:2": 146, "n_z2:14:2": 288, "n_z2:1:1": 145, "n_z2:2:1": 202, "n_z2:3:1": 112, "n_z2:4:1": 42, "n_z2:4:2": 158, "n_z2:5:2": 321, "n_z2:6:2": 402, "n_z2:7:2": 120, "n_z2:9:2": 368}, "lever_saving": 107419}
{"seed": 8, "blocks": 48, "sols": 6696, "extra_ops": 12937, "sum_rows": 12937, "ok": true, "rows": {"B1": 4068, "B2": 59, "B4": 954, "B5": 66, "B6": 31, "C1": 415, "C2": 7108, "C4": 132, "D4": 104}, "ctr": {"n_hits": 3348, "n_vhhits": 1848, "n_z1calls": 69, "n_z1h": 2034, "n_z1nb": 369, "n_z1nq": 111, "n_z2:11:2": 10, "n_z2:12:2": 48, "n_z2:13:2": 22, "n_z2:14:2": 76, "n_z2:1:1": 152, "n_z2:2:1": 162, "n_z2:3:1": 20, "n_z2:4:2": 7, "n_z2:6:2": 43, "n_z2:7:2": 70}, "lever_saving": 38030}
{"seed": 9, "blocks": 48, "sols": 10372, "extra_ops": 16259, "sum_rows": 16259, "ok": true, "rows": {"B1": 3026, "B2": 58, "B4": 1034, "B5": 75, "B6": 46, "C1": 797, "C2": 11010, "C4": 151, "D4": 62}, "ctr": {"n_hits": 5186, "n_vhhits": 3013, "n_z1calls": 74, "n_z1h": 1513, "n_z1nb": 277, "n_z1nq": 128, "n_z2:10:2": 36, "n_z2:12:2": 32, "n_z2:13:2": 50, "n_z2:1:1": 211, "n_z2:2:1": 260, "n_z2:3:1": 149, "n_z2:4:1": 91, "n_z2:4:2": 46, "n_z2:5:2": 36, "n_z2:6:2": 120, "n_z2:7:2": 74, "n_z2:9:2": 72}, "lever_saving": 33671}
{"seed": 10, "blocks": 48, "sols": 17498, "extra_ops": 24919, "sum_rows": 24919, "ok": true, "rows": {"B1": 4172, "B2": 64, "B4": 1054, "B5": 78, "B6": 75, "C1": 661, "C2": 18584, "C4": 133, "D4": 98}, "ctr": {"n_hits": 8749, "n_vhhits": 3718, "n_z1calls": 67, "n_z1h": 2086, "n_z1nb": 356, "n_z1nq": 106, "n_z2:10:2": 72, "n_z2:11:2": 54, "n_z2:12:2": 129, "n_z2:13:2": 100, "n_z2:14:2": 136, "n_z2:1:1": 130, "n_z2:2:1": 232, "n_z2:3:1": 183, "n_z2:4:1": 46, "n_z2:6:2": 72, "n_z2:7:2": 132}, "lever_saving": 59590}
{"seed": 11, "blocks": 48, "sols": 8856, "extra_ops": 13128, "sum_rows": 13128, "ok": true, "rows": {"B1": 2620, "B2": 52, "B4": 428, "B5": 42, "B6": 35, "C1": 349, "C2": 9405, "C4": 103, "D4": 94}, "ctr": {"n_hits": 4428, "n_vhhits": 2398, "n_z1calls": 57, "n_z1h": 1310, "n_z1nb": 234, "n_z1nq": 102, "n_z2:11:2": 24, "n_z2:12:2": 50, "n_z2:13:2": 34, "n_z2:14:2": 137, "n_z2:1:1": 63, "n_z2:2:1": 99, "n_z2:2:2": 4, "n_z2:3:1": 66, "n_z2:3:2": 4, "n_z2:5:2": 62, "n_z2:6:2": 12, "n_z2:7:2": 49}, "lever_saving": 32177}
{"seed": 12, "blocks": 48, "sols": 12684, "extra_ops": 20254, "sum_rows": 20254, "ok": true, "rows": {"B1": 4656, "B2": 52, "B4": 868, "B5": 90, "B6": 54, "C1": 728, "C2": 13469, "C4": 133, "D4": 204}, "ctr": {"n_hits": 6342, "n_vhhits": 3320, "n_z1calls": 73, "n_z1h": 2328, "n_z1nb": 383, "n_z1nq": 124, "n_z2:10:2": 26, "n_z2:11:2": 26, "n_z2:12:2": 4, "n_z2:13:2": 44, "n_z2:14:2": 112, "n_z2:1:1": 338, "n_z2:2:1": 228, "n_z2:2:2": 121, "n_z2:3:1": 12, "n_z2:3:2": 54, "n_z2:4:2": 91, "n_z2:5:2": 46, "n_z2:6:2": 130, "n_z2:7:2": 56, "n_z2:8:2": 76}, "lever_saving": 52910}
{"seed": 13, "blocks": 48, "sols": 8492, "extra_ops": 14177, "sum_rows": 14177, "ok": true, "rows": {"B1": 3808, "B2": 47, "B4": 576, "B5": 48, "B6": 36, "C1": 490, "C2": 9017, "C4": 105, "D4": 50}, "ctr": {"n_hits": 4246, "n_vhhits": 2099, "n_z1calls": 60, "n_z1h": 1904, "n_z1nb": 310, "n_z1nq": 96, "n_z2:10:2": 10, "n_z2:12:2": 8, "n_z2:13:2": 120, "n_z2:1:1": 208, "n_z2:2:1": 78, "n_z2:2:2": 22, "n_z2:3:1": 86, "n_z2:4:1": 10, "n_z2:4:2": 20, "n_z2:5:2": 100, "n_z2:6:2": 96, "n_z2:7:2": 28, "n_z2:9:2": 48}, "lever_saving": 40071}
{"seed": 14, "blocks": 48, "sols": 4496, "extra_ops": 7978, "sum_rows": 7978, "ok": true, "rows": {"B1": 2336, "B2": 53, "B4": 188, "B5": 54, "B6": 18, "C1": 282, "C2": 4773, "C4": 140, "D4": 134}, "ctr": {"n_hits": 2248, "n_vhhits": 1678, "n_z1calls": 72, "n_z1h": 1168, "n_z1nb": 223, "n_z1nq": 114, "n_z2:13:2": 10, "n_z2:14:2": 64, "n_z2:1:1": 58, "n_z2:2:1": 86, "n_z2:3:1": 144, "n_z2:5:2": 28, "n_z2:6:2": 56, "n_z2:7:2": 12}, "lever_saving": 21090}
{"seed": 15, "blocks": 48, "sols": 9712, "extra_ops": 14882, "sum_rows": 14882, "ok": true, "rows": {"B1": 3402, "B2": 53, "B4": 284, "B5": 48, "B6": 39, "C1": 459, "C2": 10313, "C4": 138, "D4": 146}, "ctr": {"n_hits": 4856, "n_vhhits": 3337, "n_z1calls": 71, "n_z1h": 1701, "n_z1nb": 303, "n_z1nq": 101, "n_z2:11:2": 56, "n_z2:12:2": 42, "n_z2:13:2": 67, "n_z2:14:2": 62, "n_z2:1:1": 181, "n_z2:2:1": 169, "n_z2:3:1": 12, "n_z2:4:2": 6, "n_z2:5:2": 28, "n_z2:6:2": 94, "n_z2:7:2": 66, "n_z2:9:2": 28}, "lever_saving": 38394}
{"seed": 16, "blocks": 48, "sols": 20164, "extra_ops": 28200, "sum_rows": 28200, "ok": true, "rows": {"B1": 4190, "B2": 56, "B4": 1110, "B5": 99, "B6": 87, "C1": 1005, "C2": 21416, "C4": 123, "D4": 114}, "ctr": {"n_hits": 10082, "n_vhhits": 4295, "n_z1calls": 65, "n_z1h": 2095, "n_z1nb": 366, "n_z1nq": 110, "n_z2:10:2": 32, "n_z2:11:2": 50, "n_z2:13:2": 56, "n_z2:14:2": 272, "n_z2:1:1": 239, "n_z2:2:1": 287, "n_z2:2:2": 34, "n_z2:3:1": 25, "n_z2:3:2": 28, "n_z2:4:1": 31, "n_z2:4:2": 64, "n_z2:5:2": 64, "n_z2:6:2": 256, "n_z2:7:2": 200}, "lever_saving": 64113}
{"seed": 17, "blocks": 48, "sols": 8988, "extra_ops": 14496, "sum_rows": 14496, "ok": true, "rows": {"B1": 2908, "B2": 56, "B4": 1072, "B5": 90, "B6": 42, "C1": 522, "C2": 9540, "C4": 136, "D4": 130}, "ctr": {"n_hits": 4494, "n_vhhits": 2808, "n_z1calls": 76, "n_z1h": 1454, "n_z1nb": 266, "n_z1nq": 118, "n_z2:10:2": 5, "n_z2:12:2": 40, "n_z2:13:2": 29, "n_z2:14:2": 134, "n_z2:1:1": 188, "n_z2:2:1": 210, "n_z2:2:2": 34, "n_z2:3:1": 28, "n_z2:3:2": 34, "n_z2:4:2": 5, "n_z2:6:2": 74, "n_z2:7:2": 55}, "lever_saving": 32006}
{"seed": 18, "blocks": 48, "sols": 14348, "extra_ops": 21641, "sum_rows": 21641, "ok": true, "rows": {"B1": 4102, "B2": 55, "B4": 796, "B5": 87, "B6": 61, "C1": 1064, "C2": 15236, "C4": 138, "D4": 102}, "ctr": {"n_hits": 7174, "n_vhhits": 5862, "n_z1calls": 70, "n_z1h": 2051, "n_z1nb": 350, "n_z1nq": 109, "n_z2:10:2": 26, "n_z2:11:2": 50, "n_z2:12:2": 20, "n_z2:13:2": 114, "n_z2:14:2": 32, "n_z2:1:1": 186, "n_z2:2:1": 278, "n_z2:2:2": 116, "n_z2:3:1": 124, "n_z2:3:2": 68, "n_z2:4:1": 52, "n_z2:5:2": 86, "n_z2:6:2": 162, "n_z2:7:2": 122, "n_z2:9:2": 20}, "lever_saving": 47622}
{"seed": 19, "blocks": 48, "sols": 16764, "extra_ops": 24931, "sum_rows": 24931, "ok": true, "rows": {"B1": 4692, "B2": 63, "B4": 956, "B5": 87, "B6": 69, "C1": 954, "C2": 17803, "C4": 139, "D4": 168}, "ctr": {"n_hits": 8382, "n_vhhits": 6014, "n_z1calls": 81, "n_z1h": 2346, "n_z1nb": 402, "n_z1nq": 141, "n_z2:10:2": 16, "n_z2:11:2": 52, "n_z2:12:2": 72, "n_z2:13:2": 226, "n_z2:1:1": 78, "n_z2:2:1": 162, "n_z2:2:2": 184, "n_z2:3:1": 166, "n_z2:3:2": 44, "n_z2:4:1": 64, "n_z2:4:2": 32, "n_z2:5:2": 80, "n_z2:6:2": 116, "n_z2:7:2": 120, "n_z2:8:2": 16}, "lever_saving": 57964}
{"seed": 20, "blocks": 48, "sols": 19652, "extra_ops": 26489, "sum_rows": 26489, "ok": true, "rows": {"B1": 3480, "B2": 62, "B4": 356, "B5": 72, "B6": 78, "C1": 1234, "C2": 20875, "C4": 150, "D4": 182}, "ctr": {"n_hits": 9826, "n_vhhits": 7268, "n_z1calls": 78, "n_z1h": 1740, "n_z1nb": 288, "n_z1nq": 129, "n_z2:12:2": 164, "n_z2:13:2": 256, "n_z2:1:1": 266, "n_z2:2:1": 310, "n_z2:2:2": 24, "n_z2:3:1": 152, "n_z2:3:2": 14, "n_z2:4:1": 100, "n_z2:4:2": 2, "n_z2:5:2": 10, "n_z2:6:2": 202, "n_z2:7:2": 204}, "lever_saving": 53138}
{"seed": 21, "blocks": 48, "sols": 8796, "extra_ops": 16196, "sum_rows": 16196, "ok": true, "rows": {"B1": 4824, "B2": 53, "B4": 700, "B5": 78, "B6": 38, "C1": 902, "C2": 9338, "C4": 137, "D4": 126}, "ctr": {"n_hits": 4398, "n_vhhits": 1920, "n_z1calls": 71, "n_z1h": 2412, "n_z1nb": 418, "n_z1nq": 128, "n_z2:11:2": 56, "n_z2:13:2": 12, "n_z2:14:2": 68, "n_z2:1:1": 376, "n_z2:2:1": 402, "n_z2:2:2": 4, "n_z2:3:1": 256, "n_z2:4:1": 150, "n_z2:6:2": 15, "n_z2:7:2": 4}, "lever_saving": 46852}
{"seed": 22, "blocks": 48, "sols": 2544, "extra_ops": 7476, "sum_rows": 7476, "ok": true, "rows": {"B1": 3568, "B2": 64, "B4": 766, "B5": 51, "B6": 15, "C1": 96, "C2": 2698, "C4": 158, "D4": 60}, "ctr": {"n_hits": 1272, "n_vhhits": 659, "n_z1calls": 84, "n_z1h": 1784, "n_z1nb": 317, "n_z1nq": 132, "n_z2:10:2": 5, "n_z2:13:2": 39, "n_z2:1:1": 17, "n_z2:2:1": 9, "n_z2:3:1": 88, "n_z2:6:2": 32, "n_z2:7:2": 32}, "lever_saving": 26653}
{"seed": 23, "blocks": 48, "sols": 22014, "extra_ops": 31321, "sum_rows": 31321, "ok": true, "rows": {"B1": 5162, "B2": 66, "B4": 996, "B5": 93, "B6": 90, "C1": 1168, "C2": 23382, "C4": 164, "D4": 200}, "ctr": {"n_hits": 11007, "n_vhhits": 6301, "n_z1calls": 82, "n_z1h": 2581, "n_z1nb": 427, "n_z1nq": 136, "n_z2:10:2": 176, "n_z2:11:2": 18, "n_z2:13:2": 42, "n_z2:14:2": 280, "n_z2:1:1": 207, "n_z2:2:1": 291, "n_z2:2:2": 35, "n_z2:3:1": 149, "n_z2:3:2": 7, "n_z2:4:1": 36, "n_z2:4:2": 204, "n_z2:5:2": 210, "n_z2:6:2": 16, "n_z2:7:2": 146, "n_z2:8:2": 16}, "lever_saving": 72021}
{"seed": 24, "blocks": 48, "sols": 26710, "extra_ops": 33580, "sum_rows": 33580, "ok": true, "rows": {"B1": 3782, "B2": 53, "B4": 460, "B5": 51, "B6": 107, "C1": 548, "C2": 28375, "C4": 144, "D4": 60}, "ctr": {"n_hits": 13355, "n_vhhits": 3335, "n_z1calls": 74, "n_z1h": 1891, "n_z1nb": 327, "n_z1nq": 119, "n_z2:10:2": 8, "n_z2:13:2": 96, "n_z2:14:2": 656, "n_z2:1:1": 39, "n_z2:2:1": 614, "n_z2:2:2": 50, "n_z2:3:1": 82, "n_z2:3:2": 10, "n_z2:4:1": 9, "n_z2:4:2": 92, "n_z2:5:2": 8, "n_z2:6:2": 70, "n_z2:7:2": 48}, "lever_saving": 76567}
{"seed": 25, "blocks": 48, "sols": 26600, "extra_ops": 36439, "sum_rows": 36439, "ok": true, "rows": {"B1": 4814, "B2": 56, "B4": 1030, "B5": 105, "B6": 110, "C1": 1726, "C2": 28253, "C4": 141, "D4": 204}, "ctr": {"n_hits": 13300, "n_vhhits": 8408, "n_z1calls": 76, "n_z1h": 2407, "n_z1nb": 389, "n_z1nq": 127, "n_z2:11:2": 32, "n_z2:12:2": 110, "n_z2:13:2": 126, "n_z2:14:2": 256, "n_z2:1:1": 491, "n_z2:2:1": 503, "n_z2:3:1": 40, "n_z2:4:1": 77, "n_z2:4:2": 4, "n_z2:5:2": 224, "n_z2:6:2": 305, "n_z2:7:2": 201, "n_z2:9:2": 12}, "lever_saving": 77042}
{"seed": 26, "blocks": 48, "sols": 5594, "extra_ops": 10998, "sum_rows": 10998, "ok": true, "rows": {"B1": 3166, "B2": 57, "B4": 1050, "B5": 81, "B6": 26, "C1": 408, "C2": 5936, "C4": 118, "D4": 156}, "ctr": {"n_hits": 2797, "n_vhhits": 1963, "n_z1calls": 69, "n_z1h": 1583, "n_z1nb": 280, "n_z1nq": 114, "n_z2:11:2": 27, "n_z2:12:2": 14, "n_z2:13:2": 66, "n_z2:14:2": 10, "n_z2:1:1": 349, "n_z2:2:1": 120, "n_z2:3:1": 5, "n_z2:4:2": 4, "n_z2:5:2": 10, "n_z2:6:2": 36, "n_z2:7:2": 64}, "lever_saving": 29453}
{"seed": 27, "blocks": 48, "sols": 16222, "extra_ops": 24498, "sum_rows": 24498, "ok": true, "rows": {"B1": 4738, "B2": 68, "B4": 1110, "B5": 81, "B6": 72, "C1": 962, "C2": 17226, "C4": 163, "D4": 78}, "ctr": {"n_hits": 8111, "n_vhhits": 5549, "n_z1calls": 92, "n_z1h": 2369, "n_z1nb": 402, "n_z1nq": 140, "n_z2:12:2": 63, "n_z2:13:2": 176, "n_z2:14:2": 84, "n_z2:1:1": 206, "n_z2:2:1": 272, "n_z2:2:2": 51, "n_z2:3:1": 88, "n_z2:3:2": 36, "n_z2:4:1": 22, "n_z2:4:2": 22, "n_z2:5:2": 28, "n_z2:6:2": 197, "n_z2:7:2": 167}, "lever_saving": 58028}
{"seed": 28, "blocks": 48, "sols": 16492, "extra_ops": 24334, "sum_rows": 24334, "ok": true, "rows": {"B1": 4572, "B2": 67, "B4": 856, "B5": 96, "B6": 67, "C1": 808, "C2": 17510, "C4": 158, "D4": 200}, "ctr": {"n_hits": 8246, "n_vhhits": 5231, "n_z1calls": 81, "n_z1h": 2286, "n_z1nb": 387, "n_z1nq": 132, "n_z2:12:2": 60, "n_z2:13:2": 231, "n_z2:14:2": 120, "n_z2:1:1": 224, "n_z2:2:1": 101, "n_z2:2:2": 8, "n_z2:3:1": 98, "n_z2:3:2": 11, "n_z2:4:1": 20, "n_z2:4:2": 34, "n_z2:5:2": 47, "n_z2:6:2": 141, "n_z2:7:2": 111}, "lever_saving": 58222}
{"seed": 29, "blocks": 48, "sols": 6514, "extra_ops": 11997, "sum_rows": 11997, "ok": true, "rows": {"B1": 3232, "B2": 49, "B4": 916, "B5": 75, "B6": 30, "C1": 541, "C2": 6911, "C4": 131, "D4": 112}, "ctr": {"n_hits": 3257, "n_vhhits": 2560, "n_z1calls": 64, "n_z1h": 1616, "n_z1nb": 265, "n_z1nq": 94, "n_z2:13:2": 58, "n_z2:14:2": 12, "n_z2:1:1": 202, "n_z2:2:1": 180, "n_z2:2:2": 30, "n_z2:3:1": 37, "n_z2:3:2": 36, "n_z2:4:1": 18, "n_z2:5:2": 108, "n_z2:6:2": 64, "n_z2:7:2": 48, "n_z2:9:2": 18}, "lever_saving": 30448}
{"seed": 30, "blocks": 48, "sols": 11914, "extra_ops": 17251, "sum_rows": 17251, "ok": true, "rows": {"B1": 3200, "B2": 55, "B4": 696, "B5": 54, "B6": 50, "C1": 285, "C2": 12651, "C4": 146, "D4": 114}, "ctr": {"n_hits": 5957, "n_vhhits": 1047, "n_z1calls": 72, "n_z1h": 1600, "n_z1nb": 286, "n_z1nq": 102, "n_z2:12:2": 10, "n_z2:13:2": 22, "n_z2:14:2": 308, "n_z2:1:1": 90, "n_z2:2:1": 264, "n_z2:3:1": 54, "n_z2:4:2": 5, "n_z2:5:2": 10, "n_z2:6:2": 38, "n_z2:7:2": 23}, "lever_saving": 43231}
{"seed": 31, "blocks": 48, "sols": 18986, "extra_ops": 26196, "sum_rows": 26196, "ok": true, "rows": {"B1": 3788, "B2": 53, "B4": 704, "B5": 84, "B6": 78, "C1": 1054, "C2": 20163, "C4": 142, "D4": 130}, "ctr": {"n_hits": 9493, "n_vhhits": 4983, "n_z1calls": 72, "n_z1h": 1894, "n_z1nb": 315, "n_z1nq": 114, "n_z2:10:2": 48, "n_z2:11:2": 50, "n_z2:12:2": 50, "n_z2:13:2": 50, "n_z2:14:2": 168, "n_z2:1:1": 138, "n_z2:2:1": 510, "n_z2:2:2": 56, "n_z2:3:1": 211, "n_z2:3:2": 100, "n_z2:4:1": 72, "n_z2:4:2": 52, "n_z2:5:2": 132, "n_z2:6:2": 58, "n_z2:7:2": 110, "n_z2:8:2": 48}, "lever_saving": 55911}
{"seed": 32, "blocks": 48, "sols": 15450, "extra_ops": 22813, "sum_rows": 22813, "ok": true, "rows": {"B1": 3630, "B2": 59, "B4": 1212, "B5": 93, "B6": 67, "C1": 1128, "C2": 16402, "C4": 128, "D4": 94}, "ctr": {"n_hits": 7725, "n_vhhits": 6473, "n_z1calls": 73, "n_z1h": 1815, "n_z1nb": 317, "n_z1nq": 133, "n_z2:10:2": 16, "n_z2:11:2": 150, "n_z2:12:2": 106, "n_z2:13:2": 40, "n_z2:1:1": 132, "n_z2:2:1": 223, "n_z2:2:2": 77, "n_z2:3:1": 206, "n_z2:3:2": 17, "n_z2:4:1": 100, "n_z2:4:2": 26, "n_z2:5:2": 112, "n_z2:6:2": 158, "n_z2:7:2": 74, "n_z2:8:2": 24}, "lever_saving": 46767}
{"seed": 33, "blocks": 48, "sols": 21910, "extra_ops": 31475, "sum_rows": 31475, "ok": true, "rows": {"B1": 5204, "B2": 54, "B4": 1136, "B5": 87, "B6": 90, "C1": 1394, "C2": 23267, "C4": 135, "D4": 108}, "ctr": {"n_hits": 10955, "n_vhhits": 8029, "n_z1calls": 75, "n_z1h": 2602, "n_z1nb": 438, "n_z1nq": 135, "n_z2:10:2": 134, "n_z2:12:2": 56, "n_z2:13:2": 130, "n_z2:14:2": 40, "n_z2:1:1": 191, "n_z2:2:1": 195, "n_z2:2:2": 18, "n_z2:3:1": 376, "n_z2:4:1": 54, "n_z2:4:2": 130, "n_z2:5:2": 220, "n_z2:6:2": 128, "n_z2:7:2": 196, "n_z2:9:2": 108}, "lever_saving": 71111}
{"seed": 34, "blocks": 48, "sols": 8810, "extra_ops": 14530, "sum_rows": 14530, "ok": true, "rows": {"B1": 3868, "B2": 70, "B4": 610, "B5": 54, "B6": 37, "C1": 262, "C2": 9354, "C4": 145, "D4": 130}, "ctr": {"n_hits": 4405, "n_vhhits": 1825, "n_z1calls": 82, "n_z1h": 1934, "n_z1nb": 337, "n_z1nq": 124, "n_z2:13:2": 170, "n_z2:14:2": 98, "n_z2:1:1": 100, "n_z2:2:1": 23, "n_z2:3:1": 61, "n_z2:5:2": 12, "n_z2:7:2": 62}, "lever_saving": 40712}
{"seed": 35, "blocks": 48, "sols": 4990, "extra_ops": 11287, "sum_rows": 11287, "ok": true, "rows": {"B1": 4568, "B2": 54, "B4": 726, "B5": 60, "B6": 22, "C1": 322, "C2": 5293, "C4": 140, "D4": 102}, "ctr": {"n_hits": 2495, "n_vhhits": 1546, "n_z1calls": 74, "n_z1h": 2284, "n_z1nb": 383, "n_z1nq": 119, "n_z2:11:2": 53, "n_z2:12:2": 12, "n_z2:13:2": 30, "n_z2:1:1": 104, "n_z2:2:1": 52, "n_z2:3:1": 68, "n_z2:4:1": 6, "n_z2:5:2": 28, "n_z2:6:2": 52, "n_z2:7:2": 34, "n_z2:9:2": 28}, "lever_saving": 38984}
{"seed": 36, "blocks": 48, "sols": 11236, "extra_ops": 17619, "sum_rows": 17619, "ok": true, "rows": {"B1": 3976, "B2": 52, "B4": 560, "B5": 81, "B6": 45, "C1": 634, "C2": 11928, "C4": 129, "D4": 214}, "ctr": {"n_hits": 5618, "n_vhhits": 2659, "n_z1calls": 66, "n_z1h": 1988, "n_z1nb": 341, "n_z1nq": 111, "n_z2:12:2": 12, "n_z2:13:2": 36, "n_z2:14:2": 58, "n_z2:1:1": 1127, "n_z2:2:1": 320, "n_z2:2:2": 12, "n_z2:3:1": 203, "n_z2:4:1": 10, "n_z2:5:2": 52, "n_z2:6:2": 38, "n_z2:7:2": 126, "n_z2:8:2": 48}, "lever_saving": 42463}
{"seed": 37, "blocks": 48, "sols": 10920, "extra_ops": 18697, "sum_rows": 18697, "ok": true, "rows": {"B1": 4926, "B2": 70, "B4": 1078, "B5": 54, "B6": 48, "C1": 707, "C2": 11596, "C4": 170, "D4": 48}, "ctr": {"n_hits": 5460, "n_vhhits": 3524, "n_z1calls": 90, "n_z1h": 2463, "n_z1nb": 409, "n_z1nq": 138, "n_z2:14:2": 128, "n_z2:1:1": 118, "n_z2:2:1": 181, "n_z2:4:2": 68, "n_z2:5:2": 12, "n_z2:6:2": 280, "n_z2:7:2": 168}, "lever_saving": 50934}
{"seed": 38, "blocks": 48, "sols": 4838, "extra_ops": 10067, "sum_rows": 10067, "ok": true, "rows": {"B1": 3450, "B2": 63, "B4": 660, "B5": 75, "B6": 20, "C1": 385, "C2": 5132, "C4": 152, "D4": 130}, "ctr": {"n_hits": 2419, "n_vhhits": 1312, "n_z1calls": 74, "n_z1h": 1725, "n_z1nb": 319, "n_z1nq": 107, "n_z2:1:1": 119, "n_z2:2:1": 182, "n_z2:2:2": 98, "n_z2:3:1": 51, "n_z2:3:2": 20, "n_z2:4:1": 26, "n_z2:4:2": 36, "n_z2:5:2": 140, "n_z2:6:2": 79, "n_z2:7:2": 15}, "lever_saving": 28178}
{"seed": 39, "blocks": 48, "sols": 17758, "extra_ops": 25164, "sum_rows": 25164, "ok": true, "rows": {"B1": 3756, "B2": 62, "B4": 930, "B5": 96, "B6": 75, "C1": 1065, "C2": 18858, "C4": 152, "D4": 170}, "ctr": {"n_hits": 8879, "n_vhhits": 6110, "n_z1calls": 80, "n_z1h": 1878, "n_z1nb": 326, "n_z1nq": 113, "n_z2:12:2": 92, "n_z2:13:2": 210, "n_z2:14:2": 48, "n_z2:1:1": 196, "n_z2:2:1": 234, "n_z2:2:2": 111, "n_z2:3:1": 105, "n_z2:3:2": 36, "n_z2:4:1": 40, "n_z2:5:2": 72, "n_z2:6:2": 172, "n_z2:7:2": 216}, "lever_saving": 53618}
{"seed": 40, "blocks": 48, "sols": 13282, "extra_ops": 19557, "sum_rows": 19557, "ok": true, "rows": {"B1": 3776, "B2": 59, "B4": 676, "B5": 69, "B6": 55, "C1": 516, "C2": 14109, "C4": 159, "D4": 138}, "ctr": {"n_hits": 6641, "n_vhhits": 3971, "n_z1calls": 81, "n_z1h": 1888, "n_z1nb": 325, "n_z1nq": 129, "n_z2:12:2": 88, "n_z2:14:2": 200, "n_z2:1:1": 71, "n_z2:2:1": 74, "n_z2:3:1": 2, "n_z2:4:2": 40, "n_z2:5:2": 56, "n_z2:6:2": 132, "n_z2:7:2": 128, "n_z2:9:2": 48}, "lever_saving": 46553}
{"seed": 41, "blocks": 48, "sols": 7644, "extra_ops": 13061, "sum_rows": 13061, "ok": true, "rows": {"B1": 3690, "B2": 61, "B4": 684, "B5": 60, "B6": 32, "C1": 148, "C2": 8116, "C4": 122, "D4": 148}, "ctr": {"n_hits": 3822, "n_vhhits": 824, "n_z1calls": 61, "n_z1h": 1845, "n_z1nb": 311, "n_z1nq": 100, "n_z2:10:2": 70, "n_z2:13:2": 124, "n_z2:14:2": 24, "n_z2:1:1": 12, "n_z2:2:1": 40, "n_z2:2:2": 36, "n_z2:3:1": 74, "n_z2:4:2": 24, "n_z2:5:2": 24, "n_z2:6:2": 44, "n_z2:7:2": 44}, "lever_saving": 38872}
{"seed": 42, "blocks": 48, "sols": 11110, "extra_ops": 17478, "sum_rows": 17478, "ok": true, "rows": {"B1": 3928, "B2": 62, "B4": 716, "B5": 60, "B6": 47, "C1": 611, "C2": 11798, "C4": 156, "D4": 100}, "ctr": {"n_hits": 5555, "n_vhhits": 3294, "n_z1calls": 82, "n_z1h": 1964, "n_z1nb": 344, "n_z1nq": 124, "n_z2:10:2": 182, "n_z2:11:2": 41, "n_z2:13:2": 6, "n_z2:1:1": 102, "n_z2:2:1": 160, "n_z2:3:1": 147, "n_z2:4:2": 78, "n_z2:5:2": 115, "n_z2:6:2": 16, "n_z2:7:2": 12, "n_z2:8:2": 2, "n_z2:9:2": 140}, "lever_saving": 42611}
{"seed": 43, "blocks": 48, "sols": 11374, "extra_ops": 17769, "sum_rows": 17769, "ok": true, "rows": {"B1": 4246, "B2": 61, "B4": 344, "B5": 63, "B6": 45, "C1": 639, "C2": 12076, "C4": 137, "D4": 158}, "ctr": {"n_hits": 5687, "n_vhhits": 3274, "n_z1calls": 71, "n_z1h": 2123, "n_z1nb": 350, "n_z1nq": 110, "n_z2:13:2": 102, "n_z2:14:2": 152, "n_z2:1:1": 227, "n_z2:2:1": 316, "n_z2:3:1": 83, "n_z2:6:2": 37, "n_z2:7:2": 129}, "lever_saving": 46880}
{"seed": 44, "blocks": 48, "sols": 18246, "extra_ops": 25988, "sum_rows": 25988, "ok": true, "rows": {"B1": 3950, "B2": 65, "B4": 1466, "B5": 81, "B6": 80, "C1": 761, "C2": 19381, "C4": 150, "D4": 54}, "ctr": {"n_hits": 9123, "n_vhhits": 4786, "n_z1calls": 83, "n_z1h": 1975, "n_z1nb": 353, "n_z1nq": 128, "n_z2:10:2": 8, "n_z2:12:2": 50, "n_z2:13:2": 150, "n_z2:14:2": 72, "n_z2:1:1": 95, "n_z2:2:1": 328, "n_z2:2:2": 8, "n_z2:3:1": 102, "n_z2:3:2": 8, "n_z2:4:2": 86, "n_z2:6:2": 498, "n_z2:7:2": 138, "n_z2:9:2": 10}, "lever_saving": 56764}
{"seed": 45, "blocks": 48, "sols": 9452, "extra_ops": 15926, "sum_rows": 15926, "ok": true, "rows": {"B1": 4262, "B2": 63, "B4": 666, "B5": 51, "B6": 41, "C1": 584, "C2": 10039, "C4": 158, "D4": 62}, "ctr": {"n_hits": 4726, "n_vhhits": 2148, "n_z1calls": 85, "n_z1h": 2131, "n_z1nb": 377, "n_z1nq": 133, "n_z2:10:2": 48, "n_z2:11:2": 34, "n_z2:14:2": 88, "n_z2:1:1": 108, "n_z2:2:1": 238, "n_z2:3:1": 24, "n_z2:4:2": 200, "n_z2:5:2": 208, "n_z2:6:2": 24}, "lever_saving": 42873}
{"seed": 46, "blocks": 48, "sols": 22792, "extra_ops": 32346, "sum_rows": 32346, "ok": true, "rows": {"B1": 5206, "B2": 67, "B4": 1132, "B5": 96, "B6": 94, "C1": 1255, "C2": 24207, "C4": 165, "D4": 124}, "ctr": {"n_hits": 11396, "n_vhhits": 7202, "n_z1calls": 91, "n_z1h": 2603, "n_z1nb": 438, "n_z1nq": 154, "n_z2:10:2": 112, "n_z2:11:2": 24, "n_z2:12:2": 216, "n_z2:13:2": 24, "n_z2:14:2": 172, "n_z2:1:1": 346, "n_z2:2:1": 408, "n_z2:2:2": 26, "n_z2:3:1": 32, "n_z2:3:2": 26, "n_z2:4:2": 14, "n_z2:5:2": 180, "n_z2:6:2": 170, "n_z2:7:2": 52, "n_z2:9:2": 108}, "lever_saving": 72464}
{"seed": 47, "blocks": 48, "sols": 5840, "extra_ops": 10836, "sum_rows": 10836, "ok": true, "rows": {"B1": 3496, "B2": 59, "B4": 472, "B5": 30, "B6": 25, "C1": 361, "C2": 6201, "C4": 142, "D4": 50}, "ctr": {"n_hits": 2920, "n_vhhits": 2228, "n_z1calls": 69, "n_z1h": 1748, "n_z1nb": 299, "n_z1nq": 111, "n_z2:10:2": 56, "n_z2:11:2": 27, "n_z2:12:2": 10, "n_z2:13:2": 20, "n_z2:14:2": 36, "n_z2:1:1": 90, "n_z2:2:1": 101, "n_z2:3:1": 55, "n_z2:3:2": 24, "n_z2:4:1": 10, "n_z2:4:2": 24, "n_z2:5:2": 20, "n_z2:6:2": 27, "n_z2:7:2": 36}, "lever_saving": 30883}
{"seed": 48, "blocks": 48, "sols": 19152, "extra_ops": 28064, "sum_rows": 28064, "ok": true, "rows": {"B1": 5192, "B2": 62, "B4": 1072, "B5": 90, "B6": 81, "C1": 948, "C2": 20345, "C4": 140, "D4": 134}, "ctr": {"n_hits": 9576, "n_vhhits": 4548, "n_z1calls": 78, "n_z1h": 2596, "n_z1nb": 429, "n_z1nq": 138, "n_z2:13:2": 152, "n_z2:14:2": 144, "n_z2:1:1": 212, "n_z2:2:1": 182, "n_z2:2:2": 55, "n_z2:3:1": 60, "n_z2:3:2": 50, "n_z2:4:1": 51, "n_z2:4:2": 48, "n_z2:6:2": 144, "n_z2:7:2": 236, "n_z2:8:2": 207}, "lever_saving": 68162}
{"seed": 49, "blocks": 48, "sols": 13068, "extra_ops": 19935, "sum_rows": 19935, "ok": true, "rows": {"B1": 4518, "B2": 64, "B4": 420, "B5": 51, "B6": 54, "C1": 693, "C2": 13878, "C4": 155, "D4": 102}, "ctr": {"n_hits": 6534, "n_vhhits": 3252, "n_z1calls": 83, "n_z1h": 2259, "n_z1nb": 381, "n_z1nq": 125, "n_z2:14:2": 288, "n_z2:1:1": 236, "n_z2:2:1": 428, "n_z2:3:1": 32, "n_z2:4:1": 75, "n_z2:6:2": 22, "n_z2:7:2": 126}, "lever_saving": 51986}
{"seed": 50, "blocks": 48, "sols": 7698, "extra_ops": 14291, "sum_rows": 14291, "ok": true, "rows": {"B1": 4206, "B2": 46, "B4": 652, "B5": 63, "B6": 32, "C1": 887, "C2": 8170, "C4": 97, "D4": 138}, "ctr": {"n_hits": 3849, "n_vhhits": 3045, "n_z1calls": 50, "n_z1h": 2103, "n_z1nb": 350, "n_z1nq": 89, "n_z2:11:2": 40, "n_z2:1:1": 275, "n_z2:2:1": 331, "n_z2:2:2": 190, "n_z2:3:1": 18, "n_z2:3:2": 54, "n_z2:4:1": 55, "n_z2:4:2": 40, "n_z2:5:2": 196, "n_z2:6:2": 26, "n_z2:9:2": 40}, "lever_saving": 39809}
{"seed": 51, "blocks": 48, "sols": 8938, "extra_ops": 14984, "sum_rows": 14984, "ok": true, "rows": {"B1": 3948, "B2": 59, "B4": 636, "B5": 66, "B6": 37, "C1": 533, "C2": 9489, "C4": 124, "D4": 92}, "ctr": {"n_hits": 4469, "n_vhhits": 2099, "n_z1calls": 66, "n_z1h": 1974, "n_z1nb": 326, "n_z1nq": 117, "n_z2:10:2": 72, "n_z2:13:2": 20, "n_z2:14:2": 96, "n_z2:1:1": 393, "n_z2:2:1": 32, "n_z2:2:2": 20, "n_z2:4:2": 18, "n_z2:5:2": 42, "n_z2:6:2": 50, "n_z2:7:2": 70, "n_z2:8:2": 72}, "lever_saving": 41482}
{"seed": 52, "blocks": 48, "sols": 15140, "extra_ops": 21288, "sum_rows": 21288, "ok": true, "rows": {"B1": 3998, "B2": 52, "B4": 512, "B5": 54, "B6": 62, "C1": 323, "C2": 16081, "C4": 120, "D4": 86}, "ctr": {"n_hits": 7570, "n_vhhits": 1966, "n_z1calls": 71, "n_z1h": 1999, "n_z1nb": 350, "n_z1nq": 131, "n_z2:10:2": 89, "n_z2:12:2": 6, "n_z2:13:2": 24, "n_z2:14:2": 288, "n_z2:1:1": 27, "n_z2:2:1": 342, "n_z2:2:2": 8, "n_z2:5:2": 25, "n_z2:6:2": 116, "n_z2:7:2": 20, "n_z2:8:2": 72}, "lever_saving": 55231}
# Z1: exact new-cost formula and old-cost lower bound, 33,230 masks
masks 33230 output mismatches 0 | new-cost formula violations 0 | old-cost lower-bound violations 0 | min (true saving - bound) = 0
# Z1 base loop: per-hit cost over all 64 lowest-bit positions (exhaustive) and additivity
per-hit cost f(p) of the base loop, p = position of the lowest set bit of q, p = 0..63:
  cost 14 : 6 positions p = 0,1,2,3,4,5
  cost 16 : 12 positions p = 16,17,18,19,20,21,32,33,34,35,36,37
  cost 18 : 12 positions p = 6,7,8,9,10,11,48,49,50,51,52,53
  cost 20 : 16 positions p = 12,13,14,15,22,23,24,25,26,27,38,39,40,41,42,43
  cost 22 : 14 positions p = 28,29,30,31,44,45,46,47,54,55,56,57,58,59
  cost 24 : 4 positions p = 60,61,62,63
minimum over all 64 outcomes = 14
additivity cost == 11 + nq + sum f(p_i): 8257 masks, 0 violations
# Z2: exhaustive over all 16-bit ao words (outputs identical; saving range by hit count)
outputs identical for all ao; min saving 0 at ao=0x1
{1: (0, 5), 2: (4, 10), 3: (8, 15), 4: (12, 20), 5: (16, 25), 6: (20, 30), 7: (25, 35), 8: (30, 40), 9: (35, 41), 10: (40, 46), 11: (45, 50), 12: (50, 54), 13: (55, 58), 14: (60, 62), 15: (65, 66), 16: (70, 70)}
# organizer experiments vs the Section 32 program
verify trial 0 pairs equal True differing observation keys: [('hot_static_ops_per_sol', 36.86, 34.757)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.424, 6.415), ('memory_log2_bytes', 20.5878, 20.6102), ('ops_per_sol', 68.824735, 68.058201), ('peak_ram_bytes', 1575936, 1600512), ('primary_scalar_score', 55.59467, 55.57898), ('primary_time_log2', 55.59467, 55.57898), ('sens_2x_hot_np', 56.30703, 56.29748), ('sens_adverse_h3_m0p5b', 56.08242, 56.06659), ('sens_adverse_h3_m1p0b', 56.57369, 56.55777), ('sens_pre_58p17', 58.38778, 58.38552), ('sens_scalar_nobitslice', 56.99345, 56.98752), ('sens_zero_enrichment', 56.28455, 56.26869)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: [('peak_ram_bytes', 1575936, 1600512), ('regions_count', 18, 19)]
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 34.757), (6, 46, 48, 34.757)] seconds 28.9
# end-to-end check (seeds 7, 8) and experiment timing, two runs each
d33e_prog.py seed 7 mism 0 sols 42932 ops/sol 25.9010
d33e_prog.py seed 8 mism 0 sols 6696 ops/sol 49.7920
verify run seconds 1.44 1.42 sha256 e4c343ee02e3a299 e4c343ee02e3a299 BYTE-IDENTICAL bytes 2841
upper run seconds 3.66 3.61 sha256 d0b3dfe0bfcda2c9 d0b3dfe0bfcda2c9 BYTE-IDENTICAL bytes 3862
tail run seconds 1.95 1.91 sha256 9181cbc73eebb9a5 9181cbc73eebb9a5 BYTE-IDENTICAL bytes 3204
```
7. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.203012 + 0.015 + 0.496824 + 1.599234 - 1.443272 - 0.922496 = 68.058201`, `T_online = 2^55.53625`, `T_total = 2^55.57897491`, **`time_log2 = 55.57898`** (`Trial 0` all checks ok, `step18_worst_ops = 162`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,600,512`, `memory_log2_bytes = 20.6102`, `regions_count = 19`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.415`, `sens_2x = 56.29748`, `sens_scalar = 56.98752`, `sens_pre_58p17 = 58.38552`). The formula anchor of `hot_np` is the charged simulator; the measured base of `hot_np` (Appendix C) was taken before these rows were charged, and the rows above are added to it explicitly.

## 34. Twenty-Fifth Derivation Step: The Online `p18` Deposit Is Executed As The Exhibited `15`-Operation Circuit; The `Z1` Hit-Body Bit Test And The `vh`-Pair Deposit Use One Mask Per Hit; The Table Tie Order Is Pinned; The Stage 1/2 Preprocessing Figures Are Labelled MODEL -> `time_log2 = 55.56172`

1. **Why.** Section 33 charged the online `p18 -> e5` deposit of `_sw7_resid` as a flat `5` operations while the program performed the bit scatter and the bit-`31` companion in plain Python (audit row D3 of the preprocessing audit priced the correct charge; an independent reviewer exhibited the exact circuit below, and it is checked here on all `p18 < 2^20`). It is executed and charged here. The line profile of this program (measured here) shows two further places that spend executed operations on a bit test that a per-hit mask answers in fewer: the bit test of the `Z1` hit body (`2.37` ops/sol) and the `vh`-pair deposit of the `Z2` hit body (`1.15` ops/sol, plus a plain-Python addition `ln = bl + b4` that no operation paid for). Both are replaced by executed, exactly counted sequences. Nothing else of Sections 30-33 changes, except the pinned tie order of item 6, the table fields of item 4, the preprocessing text and the sensitivity row of item 7, and pure source edits that keep the program below its size cap: local renaming of the `vm` methods (`A`, `B`, `O`, `R`, ...) in `_sw7_resid` and `verify_hot_static_e2e`, and the removal of dead `pass` statements and unused counters.
2. **The `p18` Deposit (executed, charged).** `F7_MASK = 0x4e3e06c0`; the `18` free positions below bit `31` are `[0,1,2,3,4,5,8,11,12,13,14,15,16,22,23,24,28,29]`, so the source scatter is exactly the OR of five disjoint groups with offsets `0, 2, 4, 9, 12` and input masks `0x3f, 0x40, 0x1f80, 0xe000, 0x30000` (they partition bits `0..17`):
   `a = B(p, 0x3f)` (`1`); `a = O(a, L(B(p, 0x40), 2))` (`3`); `a = O(a, L(B(p, 0x1f80), 4))` (`3`); `a = O(a, L(B(p, 0xe000), 9))` (`3`); `a = O(a, L(B(p, 0x30000), 12))` (`3`); `e5 = O(E5_FIX, a)` (`1`); `e5h = O(e5, 0x80000000)` (`1`) `= 15` operations, no addressed memory, `E5_FIX = 0x04260400` has only fixed bits so OR is exact. The loop over the `p18` values of a call costs a counter `A` and the exit `Br` per value (`2`). The base charged `5`; the net charge is therefore **`+12` operations per `p18`**, executed (`_sw7_resid`). The alternative of two packed `4 KiB` tables costs `20` operations per value (checked exactly) and is not used; Region `10` (`e5_lut_sw7`) stays declared and unused by this path. For every seed of the `46` the extra operations of the program equal `12 x` the number of `p18` values exactly, with identical solution sets (`mism = 0`). Rate (ratio estimator over the `46` seeds, `623,688` solutions, `8,830` `p18` values; every seed has `p18` values): mean `0.014158`, standard error `0.001348`; the `99.9%` upper bound is the largest of three estimates (the per-seed rate is heavy-tailed, `46` seeds): normal approximation (`z = 3.0902`) `0.018324`, Student-t (`45` degrees of freedom, `3.2815`) `0.018582`, bootstrap over seeds `q99.9 = 0.018672`, so **`0.018672` `p18` per solution** (unrounded `0.018672102`). Row **`E1 = 12 x 0.018672102 = 0.22406522 -> 0.224066` ops/sol** (rounded up at `6` places; `12 x` the displayed `0.018672` is `0.224064`, the charge uses the unrounded rate and is the conservative one). The Section 33 ledger omitted it, so the Section 33 figure was low by `0.0046` bit; it is included here.
3. **The `Z1` Hit-Body Bit Test (executed, exact).** For each hit position `L` of the `256`-bit word `au` and each nonzero row `ri` of the `8` rows `s8` (`p` rows, `p = len(nz)`), the base executed `B(R(s8[ri], L), 1)` and `Br` (`3` per row). The new body computes `mk = L(1, L)` once per hit (`1`) and tests `Br(B(s8[ri], mk))` (`2` per row): bit `L` of `s8[ri]` is set exactly when `B(s8[ri], 1 << L)` is nonzero; the taken branch `c8[ri] = O(c8[ri], rm)` is unchanged. The saving is **exactly `p - 1` operations per hit**, for every call. Over the `46` seeds: `92,428` hits, `607,938` (hit, row) pairs, total saving `515,510` ops, equal to `pairs - hits` on every seed, solution sets unchanged.
4. **The `vh`-Pair Deposit (executed, exact).** Tables `T0`, `T1` (Region `19`) gain one bit per field: field `k` of `T0[b]` is `((b4 << 9) | 2^31 | 2^(13 + b4))` with `b4 = i_k`, of `T1[b]` the same with `b4 = i_k + 8`; `T2` is unchanged. The build executes the same `28,416` `WordRAM256` operations (the fields are immediates; checked against the definition on all `768` words) and the region does not change size (`PB = 1,600,512 B`). Per slot with `vh` pairs the shifted word `plb = L(pl, 13 - bl)` for `bl < 13` (that is `bl = 0`) or `R(pl, bl - 13)` for `bl >= 16` is executed, `1` operation per pair (Section 33 charged `R(pl, bl)` only for `bl > 0`, row `C1 = 0.061738`, which stays; the case `bl = 0` is new work of `c` operations per such slot). Per hit with `vh` pairs (`c = len(vh)`): `mk = B(e, 0xFFFF << 13)` replaces `b4 = R(g, 9)` (`1` for `1`), and per pair `Br(B(plb, mk))` (`2`) and, when the branch is taken, `p18 = O(p18, 1 << pp)` (`1`); the base executed `R(pl_b, b4)`, `B(., 1)`, `L(., pp)`, `O` (`4`) per pair, with `ln = bl + b4` added in plain Python. Bit `bl + b4` of `pl` lands at bit `13 + b4` of `plb`, which `mk` selects, so the bit test is exact. The saving per hit is **exactly `2c - t`** (`t` = taken pairs), minus `c` per slot with `bl = 0`. Over the `46` seeds: `176,083` hits with `vh` (`c = 1` on all), `81,276` taken, `2,575` extra hoist operations, total saving `268,315` ops, equal to `2 sum c - sum t - hoist0` on every seed, solution sets unchanged.
5. **The Credit Is An Exact Per-Call Count, Aggregated At The Lower Confidence Bound.** The two levers are measured as one chain over the Section 32 + item 2 program: per seed the saving is the exact per-call sum of items 3 and 4, and the credit is a `99.9%` lower confidence bound of the summed per-seed savings (ratio estimator, `46` seeds, `623,688` solutions; the per-seed saving ranges from `0.61` to `4.25` ops/sol, so the estimate is heavy-tailed): mean `1.256758`, standard error `0.060659`; the bound is the smallest of three estimates, normal approximation `1.069310`, Student-t (`45` degrees of freedom) `1.057707`, bootstrap `q0.1%` `1.091209`, rounded down at `6` places: **`1.057707` ops/sol** (the two levers alone, normal approximation: item 3 mean `0.826551`, `LCB 0.642903`; item 4 mean `0.430207`, `LCB 0.366676`). The measured mean is not credited. The credit is a difference of executed operation counts of two programs; as for Section 33 it assumes that the `hot_np` anchor already contains the base operations of the replaced sequences.
6. **The Table Builder Tie Order Is Pinned.** `build_rf1_table` sorts the records by `(-score, h, gid, k)` with `h = (k ^ (k >> 21)) & 0x1FFFFF`, and keeps the first record of each `h`; the table is the first `239,616` distinct-`h` entries in that order. Pass 2B of Section 3.3 emits the slots of score equal to `T_cut` in ascending `h`; the two now coincide (the Section 32 program sorted ties by `(gid, k)`, which differs from Pass 2B only when the cutoff `T_cut` falls inside a group of tied scores). Receipts: the mini table and the Stage 0/2 result of the program are identical to Section 33's; on `300` random tie-rich record sets the two sort keys give identical tables when the cutoff is not reached, and a cutoff inside a tie group differs by construction (`236 / 300` sets). The cardinality of the actual tie group at `T_cut` of the full build is not measured; the statement is the rule, not a claim about the group size.
7. **Preprocessing Statements Corrected (text only, `0` bits).** (a) The Stage 2 Phase 1 `<= 2^44` ops, the Phase 2 `256 x ~1.0e11` ops per pass and the Stage 1 `64` ops per element are **design figures of builders that exist in this package only as the mini-scale `Q0` / `Q2` / `build_rf1_table` analogues and prose** (`dfs_a14`, `dfs_a15`, `scan_kpi_gf2`, the slab builder, the radix finder and the `var_w8_mask` marker are not implemented and not metered); they are **MODEL**, not bounds over all inputs. The audit's witness-cube models give: Phase 1 about `2.7e13` ops (`2^33.2` compressions, `1.53x` above the `2^44`-op figure) and, in the verifier's re-model, `1.4e14 .. 7e14` ops (`2^35.6 .. 2^37.9` compressions); Phase 2 at least `512` slab sweeps (a `2`-pass radix threshold finder and Pass 2B each sweep the `256` slabs; `768` with the stated `2`-pass radix, `1,024` if the tie step needs its own), priced by the audit's lower-bound model at `2^37.5 .. 2^39.2` compressions (`7x .. 23x` below `A_table = 2^42`; **a lower-bound model, not a bound**) and by the verifier's re-model at a central `2^39.1` with range `2^36.8 .. 2^41.45` (`1.46x` below `A_table` at the top of the range), not `>400x`; the adversarial review of the audit puts the break-even at `3.5351 x A_table` (`5.4786e8` ops per corner and sweep) and calls zero change plausible but conditional; Stage 1 about `160` ops per element (`1.07e10` ops, `2^21.9` compressions). The allowance `A_table = 2^42` is charged in full in `preprocessing_log2 = 50.48`; the claim is that the MODEL totals stay inside it, not that they were measured, and the full build is not executed in this package. (b) The program field `stage12_comp_log2_ub = 32.5864` is `log2(2^44 / 2728)`, **Phase 1 only**; the proof's own Stage 1 + 2 sum is `2^33.88` (`4.32e13` ops) and the model ranges above reach `2^39.2` (lower-bound model) to `2^41.45` (verifier worst case). (c) The margin of `2^50.45746 + 2^43 + 2^42 = 2^50.46972` below `2^50.48` is `0.01028` bit (`1.115e13` compressions), not `0.013`. (d) The sensitivity row `sens_point_est` replaced `2^50.48` by `A_core` only; it now uses `2^50.48` like every other row (`55.73494`, was `55.73435`, `+0.00059` bit; the primary claim is unaffected). (e) The `slab_best` array (`65,536 B`) cannot fit in `[917,504 .. 992,256)` as the three regions then named (`63,488 B`); the free build-time span is the `var_w8_mask` region (`32,768 B`, built after Pass 2B) plus `e5_lut_sw7`, `huang_dfs_stack`, `rng_epoch_state` and `blk0_bs_scratch` (`33,792 B` contiguous at `[958,464 .. 992,256)`), so `slab_best` is two half-arrays of `4,096` slots, one in each. (f) Build-time work executed or counted in the program and charged inside `A_table`: `PCS` / `PCD` words `17,248` ops, `CL0` fill `5,884`, the enumeration tables `28,416`, the Stage-1 re-encoding `248,448` (`299,996` ops `= 110` compressions; Region `10` `e5_lut_sw7` is no longer read, so its former build is not needed). The independent audit (`PREPROCESSING_AUDIT_1214`) found `29` items, `23` REAL and `6` refuted; no REAL item moves the `2^50.48` ledger, none is a certificate for the full build.
8. **`W3` Lump.** The `+392` ld/st per `W3` call stays charged (an upper bound, as declared since Section 26); an exact Belady count of the executed `W3` kernel under the `64`-register file and the `192`-word scratch gives `1.6027` ops/sol against `1.6347` charged (`-0.032`). That count is a lower bound on the true spill traffic; it is not credited.
9. **Memory.** No region changes: `PB = 1,600,512 B`, `memory_log2_bytes = 20.6102`, `regions_count = 19`, `ram_slack_bytes = 0`. The scalar projection is `55.56172 + 0.6102 = 56.17192`.
10. **Receipts Embedded (`0` differences).**
```text
# enumeration tables with the one-hot fields: build count and check against their definition
tables: 3 x 256 words, 768 words checked against the definition: identical
table build: 28416 WordRAM256 ops = 10.42 compressions = 2^3.38; peak PB 1600512, tables at TB0 1575936 TB1 1584128 TB2 1592320
# p18 deposit: rate and row (aggregate), then per seed 7..52 (extra ops == 12 x p18, solution sets unchanged)
seeds 46 solutions 623688 p18 total 8830 all ok True seeds with 0 p18 0
p18/sol mean 0.014158 se 0.001348 UCB99.9 0.018324
row E1, normal-approximation UCB only (the row used is in strict_stats.out) = 12 ops/p18 x UCB = 0.21988686227846532 -> ceil6 0.219887
max per-seed rate 0.04671
{"seed": 7, "blocks": 48, "sols": 42932, "ops_e": 1112000, "ops_f": 1113368, "delta": 1368, "n_p18": 114, "calls": 10, "ok": true}
{"seed": 8, "blocks": 48, "sols": 6696, "ops_e": 333405, "ops_f": 335409, "delta": 2004, "n_p18": 167, "calls": 7, "ok": true}
{"seed": 9, "blocks": 48, "sols": 10372, "ops_e": 397859, "ops_f": 398951, "delta": 1092, "n_p18": 91, "calls": 9, "ok": true}
{"seed": 10, "blocks": 48, "sols": 17498, "ops_e": 567878, "ops_f": 569822, "delta": 1944, "n_p18": 162, "calls": 7, "ok": true}
{"seed": 11, "blocks": 48, "sols": 8856, "ops_e": 309714, "ops_f": 311490, "delta": 1776, "n_p18": 148, "calls": 10, "ok": true}
{"seed": 12, "blocks": 48, "sols": 12684, "ops_e": 501026, "ops_f": 504962, "delta": 3936, "n_p18": 328, "calls": 15, "ok": true}
{"seed": 13, "blocks": 48, "sols": 8492, "ops_e": 358172, "ops_f": 359108, "delta": 936, "n_p18": 78, "calls": 5, "ok": true}
{"seed": 14, "blocks": 48, "sols": 4496, "ops_e": 224728, "ops_f": 227248, "delta": 2520, "n_p18": 210, "calls": 12, "ok": true}
{"seed": 15, "blocks": 48, "sols": 9712, "ops_e": 371608, "ops_f": 374512, "delta": 2904, "n_p18": 242, "calls": 9, "ok": true}
{"seed": 16, "blocks": 48, "sols": 20164, "ops_e": 638293, "ops_f": 640489, "delta": 2196, "n_p18": 183, "calls": 11, "ok": true}
{"seed": 17, "blocks": 48, "sols": 8988, "ops_e": 366770, "ops_f": 369314, "delta": 2544, "n_p18": 212, "calls": 11, "ok": true}
{"seed": 18, "blocks": 48, "sols": 14348, "ops_e": 522050, "ops_f": 523946, "delta": 1896, "n_p18": 158, "calls": 11, "ok": true}
{"seed": 19, "blocks": 48, "sols": 16764, "ops_e": 591203, "ops_f": 594419, "delta": 3216, "n_p18": 268, "calls": 15, "ok": true}
{"seed": 20, "blocks": 48, "sols": 19652, "ops_e": 592263, "ops_f": 595767, "delta": 3504, "n_p18": 292, "calls": 16, "ok": true}
{"seed": 21, "blocks": 48, "sols": 8796, "ops_e": 417263, "ops_f": 419663, "delta": 2400, "n_p18": 200, "calls": 13, "ok": true}
{"seed": 22, "blocks": 48, "sols": 2544, "ops_e": 225487, "ops_f": 226675, "delta": 1188, "n_p18": 99, "calls": 5, "ok": true}
{"seed": 23, "blocks": 48, "sols": 22014, "ops_e": 699043, "ops_f": 702871, "delta": 3828, "n_p18": 319, "calls": 15, "ok": true}
{"seed": 24, "blocks": 48, "sols": 26710, "ops_e": 712286, "ops_f": 713354, "delta": 1068, "n_p18": 89, "calls": 8, "ok": true}
{"seed": 25, "blocks": 48, "sols": 26600, "ops_e": 811746, "ops_f": 815742, "delta": 3996, "n_p18": 333, "calls": 14, "ok": true}
{"seed": 26, "blocks": 48, "sols": 5594, "ops_e": 292605, "ops_f": 295653, "delta": 3048, "n_p18": 254, "calls": 12, "ok": true}
{"seed": 27, "blocks": 48, "sols": 16222, "ops_e": 586848, "ops_f": 588360, "delta": 1512, "n_p18": 126, "calls": 6, "ok": true}
{"seed": 28, "blocks": 48, "sols": 16492, "ops_e": 559689, "ops_f": 563565, "delta": 3876, "n_p18": 323, "calls": 17, "ok": true}
{"seed": 29, "blocks": 48, "sols": 6514, "ops_e": 314049, "ops_f": 316317, "delta": 2268, "n_p18": 189, "calls": 9, "ok": true}
{"seed": 30, "blocks": 48, "sols": 11914, "ops_e": 404954, "ops_f": 407234, "delta": 2280, "n_p18": 190, "calls": 8, "ok": true}
{"seed": 31, "blocks": 48, "sols": 18986, "ops_e": 591715, "ops_f": 594199, "delta": 2484, "n_p18": 207, "calls": 15, "ok": true}
{"seed": 32, "blocks": 48, "sols": 15450, "ops_e": 526168, "ops_f": 527932, "delta": 1764, "n_p18": 147, "calls": 11, "ok": true}
{"seed": 33, "blocks": 48, "sols": 21910, "ops_e": 714980, "ops_f": 717056, "delta": 2076, "n_p18": 173, "calls": 9, "ok": true}
{"seed": 34, "blocks": 48, "sols": 8810, "ops_e": 355083, "ops_f": 357555, "delta": 2472, "n_p18": 206, "calls": 9, "ok": true}
{"seed": 35, "blocks": 48, "sols": 4990, "ops_e": 304029, "ops_f": 305997, "delta": 1968, "n_p18": 164, "calls": 10, "ok": true}
{"seed": 36, "blocks": 48, "sols": 11236, "ops_e": 447578, "ops_f": 451706, "delta": 4128, "n_p18": 344, "calls": 16, "ok": true}
{"seed": 37, "blocks": 48, "sols": 10920, "ops_e": 465707, "ops_f": 466607, "delta": 900, "n_p18": 75, "calls": 4, "ok": true}
{"seed": 38, "blocks": 48, "sols": 4838, "ops_e": 279040, "ops_f": 281572, "delta": 2532, "n_p18": 211, "calls": 13, "ok": true}
{"seed": 39, "blocks": 48, "sols": 17758, "ops_e": 578345, "ops_f": 581633, "delta": 3288, "n_p18": 274, "calls": 14, "ok": true}
{"seed": 40, "blocks": 48, "sols": 13282, "ops_e": 455478, "ops_f": 458058, "delta": 2580, "n_p18": 215, "calls": 10, "ok": true}
{"seed": 41, "blocks": 48, "sols": 7644, "ops_e": 323611, "ops_f": 326539, "delta": 2928, "n_p18": 244, "calls": 8, "ok": true}
{"seed": 42, "blocks": 48, "sols": 11110, "ops_e": 424973, "ops_f": 426977, "delta": 2004, "n_p18": 167, "calls": 7, "ok": true}
{"seed": 43, "blocks": 48, "sols": 11374, "ops_e": 421349, "ops_f": 424457, "delta": 3108, "n_p18": 259, "calls": 13, "ok": true}
{"seed": 44, "blocks": 48, "sols": 18246, "ops_e": 585101, "ops_f": 586157, "delta": 1056, "n_p18": 88, "calls": 5, "ok": true}
{"seed": 45, "blocks": 48, "sols": 9452, "ops_e": 389854, "ops_f": 391018, "delta": 1164, "n_p18": 97, "calls": 6, "ok": true}
{"seed": 46, "blocks": 48, "sols": 22792, "ops_e": 719842, "ops_f": 722290, "delta": 2448, "n_p18": 204, "calls": 12, "ok": true}
{"seed": 47, "blocks": 48, "sols": 5840, "ops_e": 284417, "ops_f": 285401, "delta": 984, "n_p18": 82, "calls": 3, "ok": true}
{"seed": 48, "blocks": 48, "sols": 19152, "ops_e": 646163, "ops_f": 648827, "delta": 2664, "n_p18": 222, "calls": 10, "ok": true}
{"seed": 49, "blocks": 48, "sols": 13068, "ops_e": 458111, "ops_f": 460103, "delta": 1992, "n_p18": 166, "calls": 9, "ok": true}
{"seed": 50, "blocks": 48, "sols": 7698, "ops_e": 363198, "ops_f": 365898, "delta": 2700, "n_p18": 225, "calls": 11, "ok": true}
{"seed": 51, "blocks": 48, "sols": 8938, "ops_e": 369894, "ops_f": 371658, "delta": 1764, "n_p18": 147, "calls": 11, "ok": true}
{"seed": 52, "blocks": 48, "sols": 15140, "ops_e": 485960, "ops_f": 487616, "delta": 1656, "n_p18": 138, "calls": 9, "ok": true}
# Z1 hit body: saving, aggregate, then per seed (saving == pairs - hits)
seeds 46 solutions 623688 all ok True mode z1
saving ops/sol mean 0.826551 se 0.059429 LCB99.9 0.642903  (measured total saving ops 515510)
credit floor6 0.642903
{"seed": 7, "blocks": 48, "sols": 42932, "ops_base": 1113368, "ops_d37": 1100089, "saving": 13279, "hits": 2378, "pairs": 15657, "ok": true}
{"seed": 8, "blocks": 48, "sols": 6696, "ops_base": 335409, "ops_d37": 324096, "saving": 11313, "hits": 2034, "pairs": 13347, "ok": true}
{"seed": 9, "blocks": 48, "sols": 10372, "ops_base": 398951, "ops_d37": 390513, "saving": 8438, "hits": 1513, "pairs": 9951, "ok": true}
{"seed": 10, "blocks": 48, "sols": 17498, "ops_base": 569822, "ops_d37": 558219, "saving": 11603, "hits": 2086, "pairs": 13689, "ok": true}
{"seed": 11, "blocks": 48, "sols": 8856, "ops_base": 311490, "ops_d37": 304055, "saving": 7435, "hits": 1310, "pairs": 8745, "ok": true}
{"seed": 12, "blocks": 48, "sols": 12684, "ops_base": 504962, "ops_d37": 491828, "saving": 13134, "hits": 2328, "pairs": 15462, "ok": true}
{"seed": 13, "blocks": 48, "sols": 8492, "ops_base": 359108, "ops_d37": 348424, "saving": 10684, "hits": 1904, "pairs": 12588, "ok": true}
{"seed": 14, "blocks": 48, "sols": 4496, "ops_base": 227248, "ops_d37": 220775, "saving": 6473, "hits": 1168, "pairs": 7641, "ok": true}
{"seed": 15, "blocks": 48, "sols": 9712, "ops_base": 374512, "ops_d37": 365031, "saving": 9481, "hits": 1701, "pairs": 11182, "ok": true}
{"seed": 16, "blocks": 48, "sols": 20164, "ops_base": 640489, "ops_d37": 628942, "saving": 11547, "hits": 2095, "pairs": 13642, "ok": true}
{"seed": 17, "blocks": 48, "sols": 8988, "ops_base": 369314, "ops_d37": 361271, "saving": 8043, "hits": 1454, "pairs": 9497, "ok": true}
{"seed": 18, "blocks": 48, "sols": 14348, "ops_base": 523946, "ops_d37": 512659, "saving": 11287, "hits": 2051, "pairs": 13338, "ok": true}
{"seed": 19, "blocks": 48, "sols": 16764, "ops_base": 594419, "ops_d37": 581341, "saving": 13078, "hits": 2346, "pairs": 15424, "ok": true}
{"seed": 20, "blocks": 48, "sols": 19652, "ops_base": 595767, "ops_d37": 586074, "saving": 9693, "hits": 1740, "pairs": 11433, "ok": true}
{"seed": 21, "blocks": 48, "sols": 8796, "ops_base": 419663, "ops_d37": 405990, "saving": 13673, "hits": 2412, "pairs": 16085, "ok": true}
{"seed": 22, "blocks": 48, "sols": 2544, "ops_base": 226675, "ops_d37": 216730, "saving": 9945, "hits": 1784, "pairs": 11729, "ok": true}
{"seed": 23, "blocks": 48, "sols": 22014, "ops_base": 702871, "ops_d37": 688386, "saving": 14485, "hits": 2581, "pairs": 17066, "ok": true}
{"seed": 24, "blocks": 48, "sols": 26710, "ops_base": 713354, "ops_d37": 702754, "saving": 10600, "hits": 1891, "pairs": 12491, "ok": true}
{"seed": 25, "blocks": 48, "sols": 26600, "ops_base": 815742, "ops_d37": 802294, "saving": 13448, "hits": 2407, "pairs": 15855, "ok": true}
{"seed": 26, "blocks": 48, "sols": 5594, "ops_base": 295653, "ops_d37": 286850, "saving": 8803, "hits": 1583, "pairs": 10386, "ok": true}
{"seed": 27, "blocks": 48, "sols": 16222, "ops_base": 588360, "ops_d37": 575215, "saving": 13145, "hits": 2369, "pairs": 15514, "ok": true}
{"seed": 28, "blocks": 48, "sols": 16492, "ops_base": 563565, "ops_d37": 550950, "saving": 12615, "hits": 2286, "pairs": 14901, "ok": true}
{"seed": 29, "blocks": 48, "sols": 6514, "ops_base": 316317, "ops_d37": 307443, "saving": 8874, "hits": 1616, "pairs": 10490, "ok": true}
{"seed": 30, "blocks": 48, "sols": 11914, "ops_base": 407234, "ops_d37": 398426, "saving": 8808, "hits": 1600, "pairs": 10408, "ok": true}
{"seed": 31, "blocks": 48, "sols": 18986, "ops_base": 594199, "ops_d37": 583536, "saving": 10663, "hits": 1894, "pairs": 12557, "ok": true}
{"seed": 32, "blocks": 48, "sols": 15450, "ops_base": 527932, "ops_d37": 517664, "saving": 10268, "hits": 1815, "pairs": 12083, "ok": true}
{"seed": 33, "blocks": 48, "sols": 21910, "ops_base": 717056, "ops_d37": 702550, "saving": 14506, "hits": 2602, "pairs": 17108, "ok": true}
{"seed": 34, "blocks": 48, "sols": 8810, "ops_base": 357555, "ops_d37": 346986, "saving": 10569, "hits": 1934, "pairs": 12503, "ok": true}
{"seed": 35, "blocks": 48, "sols": 4990, "ops_base": 305997, "ops_d37": 293105, "saving": 12892, "hits": 2284, "pairs": 15176, "ok": true}
{"seed": 36, "blocks": 48, "sols": 11236, "ops_base": 451706, "ops_d37": 440660, "saving": 11046, "hits": 1988, "pairs": 13034, "ok": true}
{"seed": 37, "blocks": 48, "sols": 10920, "ops_base": 466607, "ops_d37": 452857, "saving": 13750, "hits": 2463, "pairs": 16213, "ok": true}
{"seed": 38, "blocks": 48, "sols": 4838, "ops_base": 281572, "ops_d37": 272231, "saving": 9341, "hits": 1725, "pairs": 11066, "ok": true}
{"seed": 39, "blocks": 48, "sols": 17758, "ops_base": 581633, "ops_d37": 571189, "saving": 10444, "hits": 1878, "pairs": 12322, "ok": true}
{"seed": 40, "blocks": 48, "sols": 13282, "ops_base": 458058, "ops_d37": 447578, "saving": 10480, "hits": 1888, "pairs": 12368, "ok": true}
{"seed": 41, "blocks": 48, "sols": 7644, "ops_base": 326539, "ops_d37": 316302, "saving": 10237, "hits": 1845, "pairs": 12082, "ok": true}
{"seed": 42, "blocks": 48, "sols": 11110, "ops_base": 426977, "ops_d37": 416067, "saving": 10910, "hits": 1964, "pairs": 12874, "ok": true}
{"seed": 43, "blocks": 48, "sols": 11374, "ops_base": 424457, "ops_d37": 412619, "saving": 11838, "hits": 2123, "pairs": 13961, "ok": true}
{"seed": 44, "blocks": 48, "sols": 18246, "ops_base": 586157, "ops_d37": 575175, "saving": 10982, "hits": 1975, "pairs": 12957, "ok": true}
{"seed": 45, "blocks": 48, "sols": 9452, "ops_base": 391018, "ops_d37": 379233, "saving": 11785, "hits": 2131, "pairs": 13916, "ok": true}
{"seed": 46, "blocks": 48, "sols": 22792, "ops_base": 722290, "ops_d37": 707796, "saving": 14494, "hits": 2603, "pairs": 17097, "ok": true}
{"seed": 47, "blocks": 48, "sols": 5840, "ops_base": 285401, "ops_d37": 275649, "saving": 9752, "hits": 1748, "pairs": 11500, "ok": true}
{"seed": 48, "blocks": 48, "sols": 19152, "ops_base": 648827, "ops_d37": 634242, "saving": 14585, "hits": 2596, "pairs": 17181, "ok": true}
{"seed": 49, "blocks": 48, "sols": 13068, "ops_base": 460103, "ops_d37": 447478, "saving": 12625, "hits": 2259, "pairs": 14884, "ok": true}
{"seed": 50, "blocks": 48, "sols": 7698, "ops_base": 365898, "ops_d37": 354032, "saving": 11866, "hits": 2103, "pairs": 13969, "ok": true}
{"seed": 51, "blocks": 48, "sols": 8938, "ops_base": 371658, "ops_d37": 360395, "saving": 11263, "hits": 1974, "pairs": 13237, "ok": true}
{"seed": 52, "blocks": 48, "sols": 15140, "ops_base": 487616, "ops_d37": 476286, "saving": 11330, "hits": 1999, "pairs": 13329, "ok": true}
# vh-pair deposit: saving, aggregate, then per seed (saving == 2 sumc - sumt - hoist0)
seeds 46 solutions 623688 all ok True mode d38
saving ops/sol mean 0.430207 se 0.020559 LCB99.9 0.366676  (measured total saving ops 268315)
credit floor6 0.366675
{"seed": 7, "blocks": 48, "sols": 42932, "ops_base": 1100089, "ops_d37": 1079481, "saving": 20608, "hits": 12354, "sumc": 12354, "sumt": 3986, "hoist0": 114, "ok": true}
{"seed": 8, "blocks": 48, "sols": 6696, "ops_base": 324096, "ops_d37": 321335, "saving": 2761, "hits": 1848, "sumc": 1848, "sumt": 900, "hoist0": 35, "ok": true}
{"seed": 9, "blocks": 48, "sols": 10372, "ops_base": 390513, "ops_d37": 386349, "saving": 4164, "hits": 3013, "sumc": 3013, "sumt": 1802, "hoist0": 60, "ok": true}
{"seed": 10, "blocks": 48, "sols": 17498, "ops_base": 558219, "ops_d37": 552919, "saving": 5300, "hits": 3718, "sumc": 3718, "sumt": 2091, "hoist0": 45, "ok": true}
{"seed": 11, "blocks": 48, "sols": 8856, "ops_base": 304055, "ops_d37": 300300, "saving": 3755, "hits": 2398, "sumc": 2398, "sumt": 1018, "hoist0": 23, "ok": true}
{"seed": 12, "blocks": 48, "sols": 12684, "ops_base": 491828, "ops_d37": 486863, "saving": 4965, "hits": 3320, "sumc": 3320, "sumt": 1618, "hoist0": 57, "ok": true}
{"seed": 13, "blocks": 48, "sols": 8492, "ops_base": 348424, "ops_d37": 345828, "saving": 2596, "hits": 2099, "sumc": 2099, "sumt": 1571, "hoist0": 31, "ok": true}
{"seed": 14, "blocks": 48, "sols": 4496, "ops_base": 220775, "ops_d37": 218387, "saving": 2388, "hits": 1678, "sumc": 1678, "sumt": 950, "hoist0": 18, "ok": true}
{"seed": 15, "blocks": 48, "sols": 9712, "ops_base": 365031, "ops_d37": 359557, "saving": 5474, "hits": 3337, "sumc": 3337, "sumt": 1167, "hoist0": 33, "ok": true}
{"seed": 16, "blocks": 48, "sols": 20164, "ops_base": 628942, "ops_d37": 622362, "saving": 6580, "hits": 4295, "sumc": 4295, "sumt": 1942, "hoist0": 68, "ok": true}
{"seed": 17, "blocks": 48, "sols": 8988, "ops_base": 361271, "ops_d37": 356911, "saving": 4360, "hits": 2808, "sumc": 2808, "sumt": 1204, "hoist0": 52, "ok": true}
{"seed": 18, "blocks": 48, "sols": 14348, "ops_base": 512659, "ops_d37": 503933, "saving": 8726, "hits": 5862, "sumc": 5862, "sumt": 2920, "hoist0": 78, "ok": true}
{"seed": 19, "blocks": 48, "sols": 16764, "ops_base": 581341, "ops_d37": 571600, "saving": 9741, "hits": 6014, "sumc": 6014, "sumt": 2207, "hoist0": 80, "ok": true}
{"seed": 20, "blocks": 48, "sols": 19652, "ops_base": 586074, "ops_d37": 575057, "saving": 11017, "hits": 7268, "sumc": 7268, "sumt": 3425, "hoist0": 94, "ok": true}
{"seed": 21, "blocks": 48, "sols": 8796, "ops_base": 405990, "ops_d37": 402948, "saving": 3042, "hits": 1920, "sumc": 1920, "sumt": 732, "hoist0": 66, "ok": true}
{"seed": 22, "blocks": 48, "sols": 2544, "ops_base": 216730, "ops_d37": 215873, "saving": 857, "hits": 659, "sumc": 659, "sumt": 451, "hoist0": 10, "ok": true}
{"seed": 23, "blocks": 48, "sols": 22014, "ops_base": 688386, "ops_d37": 678874, "saving": 9512, "hits": 6301, "sumc": 6301, "sumt": 2995, "hoist0": 95, "ok": true}
{"seed": 24, "blocks": 48, "sols": 26710, "ops_base": 702754, "ops_d37": 697099, "saving": 5655, "hits": 3335, "sumc": 3335, "sumt": 967, "hoist0": 48, "ok": true}
{"seed": 25, "blocks": 48, "sols": 26600, "ops_base": 802294, "ops_d37": 788648, "saving": 13646, "hits": 8408, "sumc": 8408, "sumt": 3040, "hoist0": 130, "ok": true}
{"seed": 26, "blocks": 48, "sols": 5594, "ops_base": 286850, "ops_d37": 283831, "saving": 3019, "hits": 1963, "sumc": 1963, "sumt": 872, "hoist0": 35, "ok": true}
{"seed": 27, "blocks": 48, "sols": 16222, "ops_base": 575215, "ops_d37": 566729, "saving": 8486, "hits": 5549, "sumc": 5549, "sumt": 2537, "hoist0": 75, "ok": true}
{"seed": 28, "blocks": 48, "sols": 16492, "ops_base": 550950, "ops_d37": 542943, "saving": 8007, "hits": 5231, "sumc": 5231, "sumt": 2399, "hoist0": 56, "ok": true}
{"seed": 29, "blocks": 48, "sols": 6514, "ops_base": 307443, "ops_d37": 303721, "saving": 3722, "hits": 2560, "sumc": 2560, "sumt": 1357, "hoist0": 41, "ok": true}
{"seed": 30, "blocks": 48, "sols": 11914, "ops_base": 398426, "ops_d37": 396966, "saving": 1460, "hits": 1047, "sumc": 1047, "sumt": 615, "hoist0": 19, "ok": true}
{"seed": 31, "blocks": 48, "sols": 18986, "ops_base": 583536, "ops_d37": 575544, "saving": 7992, "hits": 4983, "sumc": 4983, "sumt": 1889, "hoist0": 85, "ok": true}
{"seed": 32, "blocks": 48, "sols": 15450, "ops_base": 517664, "ops_d37": 507899, "saving": 9765, "hits": 6473, "sumc": 6473, "sumt": 3099, "hoist0": 82, "ok": true}
{"seed": 33, "blocks": 48, "sols": 21910, "ops_base": 702550, "ops_d37": 689131, "saving": 13419, "hits": 8029, "sumc": 8029, "sumt": 2521, "hoist0": 118, "ok": true}
{"seed": 34, "blocks": 48, "sols": 8810, "ops_base": 346986, "ops_d37": 344229, "saving": 2757, "hits": 1825, "sumc": 1825, "sumt": 865, "hoist0": 28, "ok": true}
{"seed": 35, "blocks": 48, "sols": 4990, "ops_base": 293105, "ops_d37": 290931, "saving": 2174, "hits": 1546, "sumc": 1546, "sumt": 890, "hoist0": 28, "ok": true}
{"seed": 36, "blocks": 48, "sols": 11236, "ops_base": 440660, "ops_d37": 437039, "saving": 3621, "hits": 2659, "sumc": 2659, "sumt": 1642, "hoist0": 55, "ok": true}
{"seed": 37, "blocks": 48, "sols": 10920, "ops_base": 452857, "ops_d37": 449252, "saving": 3605, "hits": 3524, "sumc": 3524, "sumt": 3395, "hoist0": 48, "ok": true}
{"seed": 38, "blocks": 48, "sols": 4838, "ops_base": 272231, "ops_d37": 270091, "saving": 2140, "hits": 1312, "sumc": 1312, "sumt": 456, "hoist0": 28, "ok": true}
{"seed": 39, "blocks": 48, "sols": 17758, "ops_base": 571189, "ops_d37": 561237, "saving": 9952, "hits": 6110, "sumc": 6110, "sumt": 2180, "hoist0": 88, "ok": true}
{"seed": 40, "blocks": 48, "sols": 13282, "ops_base": 447578, "ops_d37": 441830, "saving": 5748, "hits": 3971, "sumc": 3971, "sumt": 2159, "hoist0": 35, "ok": true}
{"seed": 41, "blocks": 48, "sols": 7644, "ops_base": 316302, "ops_d37": 315490, "saving": 812, "hits": 824, "sumc": 824, "sumt": 824, "hoist0": 12, "ok": true}
{"seed": 42, "blocks": 48, "sols": 11110, "ops_base": 416067, "ops_d37": 410940, "saving": 5127, "hits": 3294, "sumc": 3294, "sumt": 1398, "hoist0": 63, "ok": true}
{"seed": 43, "blocks": 48, "sols": 11374, "ops_base": 412619, "ops_d37": 407714, "saving": 4905, "hits": 3274, "sumc": 3274, "sumt": 1585, "hoist0": 58, "ok": true}
{"seed": 44, "blocks": 48, "sols": 18246, "ops_base": 575175, "ops_d37": 567530, "saving": 7645, "hits": 4786, "sumc": 4786, "sumt": 1864, "hoist0": 63, "ok": true}
{"seed": 45, "blocks": 48, "sols": 9452, "ops_base": 379233, "ops_d37": 377117, "saving": 2116, "hits": 2148, "sumc": 2148, "sumt": 2148, "hoist0": 32, "ok": true}
{"seed": 46, "blocks": 48, "sols": 22792, "ops_base": 707796, "ops_d37": 696591, "saving": 11205, "hits": 7202, "sumc": 7202, "sumt": 3102, "hoist0": 97, "ok": true}
{"seed": 47, "blocks": 48, "sols": 5840, "ops_base": 275649, "ops_d37": 272012, "saving": 3637, "hits": 2228, "sumc": 2228, "sumt": 800, "hoist0": 19, "ok": true}
{"seed": 48, "blocks": 48, "sols": 19152, "ops_base": 634242, "ops_d37": 628116, "saving": 6126, "hits": 4548, "sumc": 4548, "sumt": 2896, "hoist0": 74, "ok": true}
{"seed": 49, "blocks": 48, "sols": 13068, "ops_base": 447478, "ops_d37": 442448, "saving": 5030, "hits": 3252, "sumc": 3252, "sumt": 1418, "hoist0": 56, "ok": true}
{"seed": 50, "blocks": 48, "sols": 7698, "ops_base": 354032, "ops_d37": 349374, "saving": 4658, "hits": 3045, "sumc": 3045, "sumt": 1353, "hoist0": 79, "ok": true}
{"seed": 51, "blocks": 48, "sols": 8938, "ops_base": 360395, "ops_d37": 357591, "saving": 2804, "hits": 2099, "sumc": 2099, "sumt": 1350, "hoist0": 44, "ok": true}
{"seed": 52, "blocks": 48, "sols": 15140, "ops_base": 476286, "ops_d37": 473050, "saving": 3236, "hits": 1966, "sumc": 1966, "sumt": 676, "hoist0": 20, "ok": true}
# credit: summed per-seed saving at the 99.9% lower bound (normal approximation), ledger
seeds 46 sols 623688 combined saving ops/sol mean 1.256758 se 0.060659 LCB99.9 1.069310
credit floor6 1.069309
per-seed combined saving/sol min 0.6086 max 4.2461
# stricter bounds actually used: Student-t and bootstrap next to the normal approximation; credit = min, p18 upper bound = max
t(45,0.999)=3.2815 z=3.0902
saving: mean 1.256758 se 0.060659 normal 1.069310 t 1.057707 boot 1.091209
credit floor6 1.057707
p18: mean 0.014158 se 0.001348 normal 0.018324 t 0.018582 boot 0.018672
p18 UCB used 0.018672 (unrounded 0.018672102) row 0.224066
ops 67.224560 time 55.56171621
# table builder tie order
stage0/2 result equal: True 1 1 48 48
untruncated tables differing: 0 /300 ; truncated (cut inside ties) differing: 236 /300
# organizer experiments vs the Section 33 program
verify trial 0 pairs equal True differing observation keys: [('hot_static_ops_per_sol', 34.757, 34.086)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.415, 6.404), ('ops_per_sol', 68.058201, 67.22456), ('primary_scalar_score', 55.57898, 55.56172), ('primary_time_log2', 55.57898, 55.56172), ('sens_2x_hot_np', 56.29748, 56.28701), ('sens_adverse_h3_m0p5b', 56.06659, 56.04918), ('sens_adverse_h3_m1p0b', 56.55777, 56.54026), ('sens_point_est', 55.73435, 55.73494), ('sens_pre_58p17', 58.38552, 58.38307), ('sens_scalar_nobitslice', 56.98752, 56.98104), ('sens_zero_enrichment', 56.26869, 56.25123)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: []
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 34.086), (6, 46, 48, 34.086)] seconds 29.9
# end-to-end check (seeds 7, 8) and experiment timing, two runs each
d38_final.py seed 7 mism 0 sols 42932 ops/sol 25.1440
d38_final.py seed 8 mism 0 sols 6696 ops/sol 47.9890
verify run seconds 1.44 1.44 sha256 143031abfb91041e 143031abfb91041e BYTE-IDENTICAL bytes 2840
upper run seconds 3.60 3.64 sha256 d0b3dfe0bfcda2c9 d0b3dfe0bfcda2c9 BYTE-IDENTICAL bytes 3862
tail run seconds 1.85 1.96 sha256 9181cbc73eebb9a5 9181cbc73eebb9a5 BYTE-IDENTICAL bytes 3204
```
11. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.203012 + 0.015 + 0.496824 + 1.599234 - 1.443272 - 0.922496 + 0.224066 - 1.057707 = 67.224560`, `T_online = 2^55.51847`, `T_total = 2^55.56171621`, **`time_log2 = 55.56172`** (the exact total exponent `55.56171621` rounded up at `5` places; `55.56172` is the conservative bound and is the figure of `claim.json`) (`Trial 0` all checks ok, `hot_static_ops_per_sol = 34.086`, `step18_worst_ops = 162`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,600,512`, `memory_log2_bytes = 20.6102`, `regions_count = 19`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.404`, `sens_2x = 56.28701`, `sens_scalar = 56.98104`, `sens_pre_58p17 = 58.38307`, `sens_point_est = 55.73494`). This entry is `0.0173` bit below its direct base `ba410461-faee-41ed-86ab-305d642d9fb9` (`55.57898`) with the `p18` row of item 2 (`+0.0046` bit) included; the base program with the `p18` deposit charged would have been `55.58356`.

## 35. Twenty-Sixth Derivation Step: The `W3` Kernel Keeps Its Constants As `C0` / `C1` Objects, So No Operation Is Executed On A Constant -> `time_log2 = 55.56069`

1. **Why.** A gate-count review of the `W3` kernel (the strict-64-register bit-sliced `C_16` evaluation, `2,383` executed `WordRAM256` operations per call in Section 34) traced the executed operation sequence of every distinct `W3` variant (`50` `(v, wi)` variants over seeds `7, 8, 9, 20261213`) as a dependency graph with the `pc`, `Qpl` and `Pe5` words as runtime inputs and only the immediates and the `C0` / `C1` objects as constants. No operation is dead (`0`). A symbolic fixed point (common subexpressions, `x ^ x`, `x | x`, `x & x`, `X` / `O` / `B` with an all-zero or all-ones constant, `N(N(x))`, constant folding) finds `30` removable operations per call on the traced call of each of the `50` variants (an independent re-run found `31` on some of the `2,615` calls of the `46` seeds; the extra one is structural, not a coincidence of values): `10` repeated `N(x)`, `6` `N(N(x))`, `7` `X(0, x)` or `X(x, 0)` with a raw-integer zero, `1` `B(0, x)`, `1` `B(x, all-ones)`, `2` `N(0)`, `1` `X(n, n)`, `1` `O(n, n)`, `1` repeated `X`. No solver was used. This section removes the operations on constants and the one operation that becomes redundant with them, `12` per call (item 2); the rest are not removed and not credited (item 3).
2. **The Change (static, `W3`).** The `W1` calls of `W3` return the `C0` / `C1` objects (parameter `raw = 0`) instead of the raw integers `0` / `2^256 - 1` they used to hand back, and the glue lines of `W3` (`na0`, `ns0`, `ne0`, `ns1`, `PM`, `PC`, `ps0`, `K3`) use the folding helpers `nt`, `xt`, `aS` instead of `N`, `X`, `B` on those values; the outputs of `W3` are converted back to words (`_uw`). An operation with a constant operand that is known when the code is written is not executed (`X(0, x) = x`, `B(0, x) = 0`, `B(x, 1) = x`, `N(0) = 1`). The constants are the static masks and the `C0` / `C1` objects of the program, never data: the same generation-time folding every other `C0` / `C1` in the program already uses (`f1`, `aR`, `q8`, `nt`, `xt`, `aS`, `ot`). There is no table, no dictionary, no identity test and no value test, so the saving is the same on every call: exactly `12` operations per `W3` call.
3. **What Is Not Claimed.** The traced program after this change still has `19` symbolic redundancies (the same trace and fixed point re-run on it: `2,371 -> 2,352` operations per call). They are repeated negations inside `f1` (inside `W1` / `W2`) against later uses of the same word, `N(N(x))` chains between `Pa0` and `na0`, and one identical-operand adder. Removing them statically needs the negations to be passed into `f1` / `W1` / `W2` explicitly (or a lazy-negation representation): a larger restructure that is not part of this section. A per-call memo keyed by word identity (the generator remembering which words were already negated) is **not** used: it is bookkeeping with no counterpart in the straight-line code.
4. **The Credit.** For each of the `46` seeds `7..52` the executed operations of the Section 34 program and of this program are compared on the same blocks: identical solution sets and `mism = 0` on every seed, and the saving equals `12 x` the number of `W3` calls on every seed (`2,615` calls, `31,380` operations in total). The credit is therefore `12 x` the `99.9%` lower bound of the `W3` calls per solution (ratio estimator over the `46` seeds, `623,688` solutions): saving mean `0.050314` ops/sol, standard error `0.000322`; normal approximation `0.049319`, Student-t (`45` degrees of freedom, `3.2815`) `0.049257`, bootstrap (`200,000` resamples, fixed seed) `0.049441`; the smallest, rounded down at `6` places: **`0.049257` ops/sol**. The measured mean is not credited. As in Sections 33-34 the credit is a difference of executed operation counts of two programs and assumes that the `hot_np` anchor already contains the base operations of the replaced sequences.
5. **Source Size.** The program is `65,450 B <= 65,516 B` (the Section 34 program is `65,389 B`); no renaming is needed.
6. **Memory.** No region changes: `PB = 1,600,512 B`, `memory_log2_bytes = 20.6102`, `regions_count = 19`, `ram_slack_bytes = 0`. The scalar projection is `55.56069 + 0.6102 = 56.17089`.
7. **Receipts Embedded (`0` differences).**
```text
# W3 gate-count review of the Section 34 program: executed trace of 50 variants, symbolic fixed point (2383 -> 2353 ops; the 30 rewrite events of the first variant)
first variant: 30 rewrite events
   (41, 'N', ('i', 198), None) cse 40 | operand ops: i None
   (42, 'N', ('i', 198), None) cse 40 | operand ops: i None
   (68, 'N', ('n', 66), None) cse 67 | operand ops: B None
   (101, 'N', ('i', 198), None) cse 40 | operand ops: i None
   (147, 'X', ('n', 40), ('n', 40)) -> ('k', 0) | operand ops: N N
   (148, 'N', ('k', 0), None) -> ('k', 115792089237316195423570985008687907853269984665640564039457584007913129639935) | operand ops: k None
   (149, 'O', ('n', 40), ('n', 40)) -> ('n', 40) | operand ops: N N
   (164, 'N', ('n', 66), None) cse 67 | operand ops: B None
   (198, 'N', ('n', 39), None) cse 146 | operand ops: O None
   (199, 'N', ('n', 40), None) -> ('i', 198) | operand ops: N None
   (213, 'N', ('n', 165), None) -> ('n', 71) | operand ops: N None
   (283, 'N', ('n', 62), None) -> ('i', 212) | operand ops: N None
   (293, 'N', ('n', 67), None) -> ('n', 66) | operand ops: N None
   (407, 'X', ('k', 0), ('i', 21)) -> ('i', 21) | operand ops: k i
   (409, 'X', ('k', 0), ('n', 406)) -> ('n', 406) | operand ops: k X
   (411, 'X', ('k', 0), ('n', 410)) -> ('n', 410) | operand ops: k B
   (474, 'N', ('n', 268), None) -> ('n', 267) | operand ops: N None
   (475, 'N', ('n', 270), None) -> ('n', 269) | operand ops: N None
   (480, 'N', ('k', 0), None) -> ('k', 115792089237316195423570985008687907853269984665640564039457584007913129639935) | operand ops: k None
   (481, 'N', ('i', 212), None) cse 62 | operand ops: i None
   (486, 'N', ('n', 66), None) cse 67 | operand ops: B None
   (507, 'X', ('n', 254), ('k', 0)) -> ('n', 254) | operand ops: X k
   (529, 'X', ('k', 0), ('n', 176)) -> ('n', 176) | operand ops: k X
   (672, 'B', ('i', 85), ('k', 115792089237316195423570985008687907853269984665640564039457584007913129639935)) -> ('i', 85) | operand ops: i k
   (1565, 'N', ('i', 212), None) cse 62 | operand ops: i None
   (1566, 'N', ('i', 218), None) cse 69 | operand ops: i None
   (1654, 'X', ('k', 0), ('n', 1542)) -> ('n', 1542) | operand ops: k X
   (1655, 'B', ('k', 0), ('n', 1542)) -> ('k', 0) | operand ops: k X
   (1793, 'X', ('n', 1657), ('k', 0)) -> ('n', 1657) | operand ops: X k
   (1795, 'X', ('i', 182), ('n', 1657)) cse 1794 | operand ops: i X
variants 50 ops {2383} after symbolic fixed-point {2353}
# the same review re-run on this program (2371 ops per call, 19 symbolic redundancies left, not removed)
first variant: 19 rewrite events
   (41, 'N', ('i', 198), None) cse 40 | operand ops: i None
   (42, 'N', ('i', 198), None) cse 40 | operand ops: i None
   (68, 'N', ('n', 66), None) cse 67 | operand ops: B None
   (101, 'N', ('i', 198), None) cse 40 | operand ops: i None
   (147, 'X', ('n', 40), ('n', 40)) -> ('k', 0) | operand ops: N N
   (148, 'N', ('k', 0), None) -> ('k', 115792089237316195423570985008687907853269984665640564039457584007913129639935) | operand ops: k None
   (149, 'O', ('n', 40), ('n', 40)) -> ('n', 40) | operand ops: N N
   (164, 'N', ('n', 66), None) cse 67 | operand ops: B None
   (198, 'N', ('n', 39), None) cse 146 | operand ops: O None
   (199, 'N', ('n', 40), None) -> ('i', 198) | operand ops: N None
   (213, 'N', ('n', 165), None) -> ('n', 71) | operand ops: N None
   (283, 'N', ('n', 62), None) -> ('i', 212) | operand ops: N None
   (293, 'N', ('n', 67), None) -> ('n', 66) | operand ops: N None
   (471, 'N', ('n', 268), None) -> ('n', 267) | operand ops: N None
   (472, 'N', ('n', 270), None) -> ('n', 269) | operand ops: N None
   (477, 'N', ('i', 212), None) cse 62 | operand ops: i None
   (482, 'N', ('n', 66), None) cse 67 | operand ops: B None
   (1558, 'N', ('i', 212), None) cse 62 | operand ops: i None
   (1559, 'N', ('i', 218), None) cse 69 | operand ops: i None
variants 50 ops {2371} after symbolic fixed-point {2352}
# enumeration tables (unchanged): build count and check against their definition
tables: 3 x 256 words, 768 words checked against the definition: identical
table build: 28416 WordRAM256 ops = 10.42 compressions = 2^3.38; peak PB 1600512, tables at TB0 1575936 TB1 1584128 TB2 1592320
# executed operations of the Section 34 program vs this program, per seed 7..52 (saving = difference = 12 x W3 calls; solution sets unchanged)
{"seed": 7, "blocks": 48, "sols": 42932, "ops_base": 1079481, "ops_new": 1077417, "saving": 2064, "w3calls": 172, "ok": true}
{"seed": 8, "blocks": 48, "sols": 6696, "ops_base": 321335, "ops_new": 320963, "saving": 372, "w3calls": 31, "ok": true}
{"seed": 9, "blocks": 48, "sols": 10372, "ops_base": 386349, "ops_new": 385797, "saving": 552, "w3calls": 46, "ok": true}
{"seed": 10, "blocks": 48, "sols": 17498, "ops_base": 552919, "ops_new": 552019, "saving": 900, "w3calls": 75, "ok": true}
{"seed": 11, "blocks": 48, "sols": 8856, "ops_base": 300300, "ops_new": 299880, "saving": 420, "w3calls": 35, "ok": true}
{"seed": 12, "blocks": 48, "sols": 12684, "ops_base": 486863, "ops_new": 486215, "saving": 648, "w3calls": 54, "ok": true}
{"seed": 13, "blocks": 48, "sols": 8492, "ops_base": 345828, "ops_new": 345396, "saving": 432, "w3calls": 36, "ok": true}
{"seed": 14, "blocks": 48, "sols": 4496, "ops_base": 218387, "ops_new": 218171, "saving": 216, "w3calls": 18, "ok": true}
{"seed": 15, "blocks": 48, "sols": 9712, "ops_base": 359557, "ops_new": 359089, "saving": 468, "w3calls": 39, "ok": true}
{"seed": 16, "blocks": 48, "sols": 20164, "ops_base": 622362, "ops_new": 621318, "saving": 1044, "w3calls": 87, "ok": true}
{"seed": 17, "blocks": 48, "sols": 8988, "ops_base": 356911, "ops_new": 356407, "saving": 504, "w3calls": 42, "ok": true}
{"seed": 18, "blocks": 48, "sols": 14348, "ops_base": 503933, "ops_new": 503201, "saving": 732, "w3calls": 61, "ok": true}
{"seed": 19, "blocks": 48, "sols": 16764, "ops_base": 571600, "ops_new": 570772, "saving": 828, "w3calls": 69, "ok": true}
{"seed": 20, "blocks": 48, "sols": 19652, "ops_base": 575057, "ops_new": 574121, "saving": 936, "w3calls": 78, "ok": true}
{"seed": 21, "blocks": 48, "sols": 8796, "ops_base": 402948, "ops_new": 402492, "saving": 456, "w3calls": 38, "ok": true}
{"seed": 22, "blocks": 48, "sols": 2544, "ops_base": 215873, "ops_new": 215693, "saving": 180, "w3calls": 15, "ok": true}
{"seed": 23, "blocks": 48, "sols": 22014, "ops_base": 678874, "ops_new": 677794, "saving": 1080, "w3calls": 90, "ok": true}
{"seed": 24, "blocks": 48, "sols": 26710, "ops_base": 697099, "ops_new": 695815, "saving": 1284, "w3calls": 107, "ok": true}
{"seed": 25, "blocks": 48, "sols": 26600, "ops_base": 788648, "ops_new": 787328, "saving": 1320, "w3calls": 110, "ok": true}
{"seed": 26, "blocks": 48, "sols": 5594, "ops_base": 283831, "ops_new": 283519, "saving": 312, "w3calls": 26, "ok": true}
{"seed": 27, "blocks": 48, "sols": 16222, "ops_base": 566729, "ops_new": 565865, "saving": 864, "w3calls": 72, "ok": true}
{"seed": 28, "blocks": 48, "sols": 16492, "ops_base": 542943, "ops_new": 542139, "saving": 804, "w3calls": 67, "ok": true}
{"seed": 29, "blocks": 48, "sols": 6514, "ops_base": 303721, "ops_new": 303361, "saving": 360, "w3calls": 30, "ok": true}
{"seed": 30, "blocks": 48, "sols": 11914, "ops_base": 396966, "ops_new": 396366, "saving": 600, "w3calls": 50, "ok": true}
{"seed": 31, "blocks": 48, "sols": 18986, "ops_base": 575544, "ops_new": 574608, "saving": 936, "w3calls": 78, "ok": true}
{"seed": 32, "blocks": 48, "sols": 15450, "ops_base": 507899, "ops_new": 507095, "saving": 804, "w3calls": 67, "ok": true}
{"seed": 33, "blocks": 48, "sols": 21910, "ops_base": 689131, "ops_new": 688051, "saving": 1080, "w3calls": 90, "ok": true}
{"seed": 34, "blocks": 48, "sols": 8810, "ops_base": 344229, "ops_new": 343785, "saving": 444, "w3calls": 37, "ok": true}
{"seed": 35, "blocks": 48, "sols": 4990, "ops_base": 290931, "ops_new": 290667, "saving": 264, "w3calls": 22, "ok": true}
{"seed": 36, "blocks": 48, "sols": 11236, "ops_base": 437039, "ops_new": 436499, "saving": 540, "w3calls": 45, "ok": true}
{"seed": 37, "blocks": 48, "sols": 10920, "ops_base": 449252, "ops_new": 448676, "saving": 576, "w3calls": 48, "ok": true}
{"seed": 38, "blocks": 48, "sols": 4838, "ops_base": 270091, "ops_new": 269851, "saving": 240, "w3calls": 20, "ok": true}
{"seed": 39, "blocks": 48, "sols": 17758, "ops_base": 561237, "ops_new": 560337, "saving": 900, "w3calls": 75, "ok": true}
{"seed": 40, "blocks": 48, "sols": 13282, "ops_base": 441830, "ops_new": 441170, "saving": 660, "w3calls": 55, "ok": true}
{"seed": 41, "blocks": 48, "sols": 7644, "ops_base": 315490, "ops_new": 315106, "saving": 384, "w3calls": 32, "ok": true}
{"seed": 42, "blocks": 48, "sols": 11110, "ops_base": 410940, "ops_new": 410376, "saving": 564, "w3calls": 47, "ok": true}
{"seed": 43, "blocks": 48, "sols": 11374, "ops_base": 407714, "ops_new": 407174, "saving": 540, "w3calls": 45, "ok": true}
{"seed": 44, "blocks": 48, "sols": 18246, "ops_base": 567530, "ops_new": 566570, "saving": 960, "w3calls": 80, "ok": true}
{"seed": 45, "blocks": 48, "sols": 9452, "ops_base": 377117, "ops_new": 376625, "saving": 492, "w3calls": 41, "ok": true}
{"seed": 46, "blocks": 48, "sols": 22792, "ops_base": 696591, "ops_new": 695463, "saving": 1128, "w3calls": 94, "ok": true}
{"seed": 47, "blocks": 48, "sols": 5840, "ops_base": 272012, "ops_new": 271712, "saving": 300, "w3calls": 25, "ok": true}
{"seed": 48, "blocks": 48, "sols": 19152, "ops_base": 628116, "ops_new": 627144, "saving": 972, "w3calls": 81, "ok": true}
{"seed": 49, "blocks": 48, "sols": 13068, "ops_base": 442448, "ops_new": 441800, "saving": 648, "w3calls": 54, "ok": true}
{"seed": 50, "blocks": 48, "sols": 7698, "ops_base": 349374, "ops_new": 348990, "saving": 384, "w3calls": 32, "ok": true}
{"seed": 51, "blocks": 48, "sols": 8938, "ops_base": 357591, "ops_new": 357147, "saving": 444, "w3calls": 37, "ok": true}
{"seed": 52, "blocks": 48, "sols": 15140, "ops_base": 473050, "ops_new": 472306, "saving": 744, "w3calls": 62, "ok": true}
# credit: mean, standard error, normal / Student-t / bootstrap lower bounds, smallest rounded down
seeds 46 solutions 623688 all ok True W3 calls 2615 total saving ops 31380
t(45,0.999)=3.2815
saving: mean 0.050314 se 0.000322 normal 0.049319 t 0.049257 boot 0.049441
credit floor6 0.049257
per-seed saving/sol min 0.0474 max 0.0708 ; per W3 call min 12.0 max 12.0
# organizer experiments vs the Section 34 program
verify trial 0 pairs equal True differing observation keys: [('hot_static_ops_per_sol', 34.086, 34.037)]
verify trial 1 pairs equal True differing observation keys: [('h_work_exp_log10', 6.404, 6.403), ('ops_per_sol', 67.22456, 67.175303), ('primary_scalar_score', 55.56172, 55.56069), ('primary_time_log2', 55.56172, 55.56069), ('sens_2x_hot_np', 56.28701, 56.28639), ('sens_adverse_h3_m0p5b', 56.04918, 56.04815), ('sens_adverse_h3_m1p0b', 56.54026, 56.53921), ('sens_pre_58p17', 58.38307, 58.38292), ('sens_scalar_nobitslice', 56.98104, 56.98066), ('sens_zero_enrichment', 56.25123, 56.25019)]
verify trial 2 pairs equal True differing observation keys: []
verify trial 3 pairs equal True differing observation keys: []
verify trial 4 pairs equal True differing observation keys: []
verify trial 5 pairs equal True differing observation keys: []
verify trial 6 pairs equal True differing observation keys: []
verify trial 7 pairs equal True differing observation keys: []
verify trial 8 pairs equal True differing observation keys: []
verify trial 9 pairs equal True differing observation keys: []
verify trial 10 pairs equal True differing observation keys: []
upper identical
tail identical
cand trial 0 over seeds 0..39: bad 0 shapes [(6, 0, 48, 34.037), (6, 46, 48, 34.037)] seconds 29.9
# end-to-end check (seeds 7, 8) and experiment timing, two runs each
d39_final.py seed 7 mism 0 sols 42932 ops/sol 25.0960
d39_final.py seed 8 mism 0 sols 6696 ops/sol 47.9340
verify run seconds 1.48 1.48 sha256 287f88cf1602bb4d 287f88cf1602bb4d BYTE-IDENTICAL bytes 2841
upper run seconds 3.81 3.69 sha256 d0b3dfe0bfcda2c9 d0b3dfe0bfcda2c9 BYTE-IDENTICAL bytes 3862
tail run seconds 1.89 1.99 sha256 9181cbc73eebb9a5 9181cbc73eebb9a5 BYTE-IDENTICAL bytes 3204
```
8. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.250 + 0.375 + 10.804044 + 10.680855 + 1.203012 + 0.015 + 0.496824 + 1.599234 - 1.443272 - 0.922496 + 0.224066 - 1.057707 - 0.049257 = 67.175303`, `T_online = 2^55.51742`, `T_total = 2^55.56068997`, **`time_log2 = 55.56069`** (rounded up at `5` places; `Trial 0` all checks ok, `hot_static_ops_per_sol = 34.037`, `step18_worst_ops = 162`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,600,512`, `memory_log2_bytes = 20.6102`, `regions_count = 19`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.403`, `sens_2x = 56.28639`, `sens_scalar = 56.98066`, `sens_pre_58p17 = 58.38292`, `sens_point_est = 55.73494`). This entry is `0.0010` bit below its direct base `90212011-91cd-4b00-a518-5008da6976e7` (`55.56172`).
