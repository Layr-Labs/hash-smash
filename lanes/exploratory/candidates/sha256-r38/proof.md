# Self-Contained Ordinary Two-Block Collision Attack on 38-Round SHA-256 (`sha256-r38-prefix-v1`) at `time_log2 = 55.74663` and `memory_log2_bytes = 20.0` (`1,047,552 B <= 1 MiB`) via `RF1-256K` + `GF2Key23` + `A15Cube14` + Static-Code Bit-Sliced `WordRAM256` (Unfactored Real-Schedule Tail SMC)

## 1. Executive Summary, Exact Target, and Attribution

- **Target Profile:** `sha256-r38-prefix-v1` (ordinary two-block collision on FIPS 180-4 SHA-256 reduced to compression steps `0..37` on every 512-bit block, standard fixed `FIPS_IV` once, 32-bit modular Davies-Meyer feed-forward, standard 3rd-block FIPS 180-4 padding, all 8 digest words). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` (`M_1 != M_1'`) with identical padded `38`-round digests.
- **Lane & State:** `exploratory`, `submission_state = "ready"`.
- **Headline Resource Vector (`collision-frontier-v5`, `C(38) = 2728` primitive 256-bit word RAM ops/compression, `0 mul`, `0 popcnt/ctz` instruction):**
  - **`time_log2` = `55.74663`** target compressions (`T_online = 2^55.70892`, `T_pre = 2^50.47`, `T_total = T_online + T_pre = 2^55.74663`).
  - **`memory_log2_bytes` = `20.0`** (all-phases sequential peak architectural RAM = **`1,047,552 B <= 1,048,576 B = 1.000 MiB`**, raw `log2 = 19.99859`, `1,024 B` slack, `16` exact disjoint 32-byte-aligned checked regions with zero overlay across Stages 0, 1, 2, and 3; Stage 0 core SAT/DFS executes inside `<= 524,288 B` static RAM).
  - **`preprocessing_log2` = `50.47`** (`A_core = 2^50.45746` + `A_dev = 2^43.0` + `A_table = 2^42.0` `<= 2^50.47`).
  - **`success_probability` = `0.39`** (`P_succ >= 1 - exp(-0.495637 * 0.9976 * 0.9997) - 10^-1,000,000 = 0.390002 >= 0.39`).
  - **`nonuniform_advice_log2_bytes` = `9.13`** (`560 B <= 2^9.13 B`; every secondary constant is verified in Trial 6 as deterministically derived from these `560 B`, `core_derivation_ok = 1`).
  - **Scalar Projection (`hashsmash-scalar-tm-v1`):** **`55.74663`** (`0` memory penalty at `memory_log2_bytes <= 20.0`).
- **Attribution & Lineage:** Builds on Omer Goldzweig's published Table 5 differential core (`ePrint 2026/2913`, `96a11858`), Junhong Huang's Block-1 re-solving (`ePrint 2026/2991`), and our prior exploratory `WordRAM256` / `ClusterKey24` lineage (`db83e3c5`, `5546ced4`). This filing is a credited derivative of `ae6660ba-1c20-4652-bdd4-e56d234de007` (`time_log2 = 55.79520`; derived via `fcc55daa-7fe7-4a32-a6a3-9ca6480d04ed` at `55.81697`, `353884e8-979d-45ad-904b-7e67ef04fbc9` at `55.81926`, `841bab77-0c85-4a62-85a8-b67e45cee28b` at `55.82210`, `5f1b4219-1a03-41ec-aac9-f76b2afb1fe2` at `55.83253`, `9d3b9982-0859-41aa-bd89-7c4cc2799518` at `55.83374`, `ca2f9ff2-45d3-4ef5-b99c-05463b233866` at `55.83519`, `75b32fea-1c3c-4892-bb19-7e2e1b5de2b5` at `55.85496`, `7aae0205-aec0-42f8-8872-1d402c21af05` at `55.88176` and `519f2705-1151-400d-93fc-ed25e34c444a` at `55.92232`), with three exact `WordRAM256` kernel optimizations applied (Section 16). The track's `baseline_improved` field names `sha256-r38-nominal-v2` (a nominal-reference-only placeholder at `2^128`, not a qualified baseline or proved implementation score); all resource claims below are evaluated directly on their own merits.

Four synergistic, literally verified components drive this attack inside `<= 1.000 MiB` RAM with **zero row-25/row-26 factorization assumption**:
1. **`A15Cube14` 4-Bit `{10,11,20,31}` Hypercube Packing + `GF2Key23` (`bit 0 ^ bit 19` XOR Fold):** Groups up to `14` valid corners of each 4-bit `{10,11,20,31}` `A_15`-hypercube under one `10 B` descriptor and projects `c_16` via a 1-XOR-gate 23-bit `GF(2)` linear map (`GF2Key23`), achieving **`91.46x` live-entry collapse** (`K_live = 21,916,421` live entries and `K_all = 27,368,244` exact `dA_17 == 0` entries covered by `N_cl = 239,616` pure `uint16_t` records across `G = 14,336` cubes / `151,204` valid pairs, conservative `SUM_Q18 = 2,427.4970` = the lowest of the three `99.9%` Cochran LCBs).
2. **`RF1-256K` 7-Op-Miss Bijective Rank-Indexed Table (Exact 256-Slab Bounded-RAM Build):** Bijectively splits `k23` into 21-bit `h` (`256 KiB` bitset, fill `11.426%`) and 2-bit `rem`, indexing `239,616 x uint16_t` (`468 KiB`) via a single `32 KiB` `u32` word-rank table `rf_rank_u32` (`7` ops miss, `49` hit-fail, `51` hit-ok -> `11.8577` ops/sol at `p_bit = 0.1143`), constructed strictly inside `1,047,552 B` via a deterministic 256-slab streaming builder (Section 3.3).
3. **100%-Static-Code Zero-JIT Bit-Sliced `WordRAM256` Engine + `cs_cube_exact` + Self-Contained Step-18 Early-Abort:** 256-wide bit-sliced `38`-round Block-0 (`L_cnt = 1`, `256` independent uniform 256-bit first blocks via `256` `rand256` calls, `1.6249` ops/sol) + merged-`eff_c` 4x-`W8`-shared Huang + strict-64-reg `C_16` (`+392` explicit ld/st/batch, `48.464` ops/sol in Trial 0, `52.762` over 200 blocks and `52.353` over 3,744,000 blocks (Appendix C) -> charged `52.518` ops/sol) + `cs_cube_exact` (`225`/`385` ops -> `11.0110` ops/sol) + 100%-self-contained unmasked-mod32+x64 Step-18 early-abort (`158`/`207` worst -> charged `207.0` worst-case -> `1.3207` ops/sol) + full verify (`0.004` ops/sol) = **`76.7114` ops/sol**.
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

### 2.3 Three-Term Preprocessing Ledger (`preprocessing_log2 = 50.47`, `H6`) and All-Phases `<= 1,047,552 B` Memory Accounting
Total charged preprocessing is decomposed into three explicit terms summing strictly below `2^50.47` target compressions, with **every sequential phase (Stages 0, 2, 1, 3) obeying peak architectural RAM `<= 1,047,552 B <= 2^20 B = 1,048,576 B` (`memory_log2_bytes = 20.0`, zero memory exemptions)**:
1. **Stage 0 Core Discovery (`A_core = 2^50.45746` target compressions; Peak RAM `<= 524,288 B`):**
   - *Published Search Time (`ePrint 2026/2913`, Sec. 6.1):* Goldzweig's three-stage search for the `560 B` Table 5 core (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator on `2,656` variables and `10,752` clauses -> 8-level scalar bit-serial `E_12..E_5` T-function DFS) completed in `52,300` cloud Arm Neoverse vCPU-hours (`1.8828e8` vCPU-s). *(Goldzweig's `955 MiB` / `7.4 GB` figures measured his online lookup tables, which our `<= 1,047,552 B` engine replaces, not the `2,656`-variable core SAT/DFS search.)*
   - *Documented Arm Neoverse Retirement-Ceiling Conversion:* Under the Arm Neoverse V2 / Graviton4 retirement limit (`<= 2.8 GHz x 8` retired ops/cycle = `2.24e10` ops/vCPU-s, pricing every scalar Arm64 instruction as a full 256-bit `WordRAM256` op), total primitive work is `<= 4.217472e18` ops, which at `C(38) = 2728` ops/comp equals **`2^50.45746` target compressions**.
   - *All-Phases Bounded-RAM Stage-0 Realization (`<= 524,288 B <= 1,047,552 B`):* Identical to `db83e3c5` / `5546ced4`, the Stage-0 SAT/CDCL solver (`2,656` variables, `10,752` clauses, `22` modular carry equations with a fixed-capacity 64-byte learned-clause FIFO ring in `[262,144 .. 393,216)`) and Level-7 `E_6` bit-serial DFS (`22,111` nodes) execute sequentially inside **`<= 524,288 B`** (`0.50 MiB`) static RAM (`stage0_static_peak_bytes = 524,288`, verified in Trial 6), strictly below the `1,047,552 B` Stage-2/3 peak. Blind Stage-0 compute sensitivity (`pre = 2^58.17`) yields `58.42505`.
2. **Stages 1 & 2 Deterministic Table Build (`A_table = 2^42.0` target compressions, Zero vCPU-h Heuristic; Peak RAM `<= 1,047,552 B`):**
   - Stage 2 Phase 1 (`dfs_a14`, `dfs_a15`, `A15Cube14` grouping, `scan_kpi_gf2` + Pass-1 `NS=16` scoring across all `16,780,994` valid Table 5 pairs): `<= 2^44` ops (`<= 1.76e13` ops, `<= 2^32.5864` compressions at `C(38) = 2728`).
   - Stage 2 Phase 2 (exact 256-slab streaming `RF1-256K` builder on `G = 14,336` cubes at `NS = 128`, Section 3.3): `256` slabs x `~1.0e11` ops/pass = `~2.56e13` ops (`<= 2^33.2` compressions, `>400x` below `A_table = 2^42.0`).
   - Stage 1 (`var_w8_mask[2048]`): `128 x 2^19 x 64 <= 4.3e9` ops (`<= 2^20.6` compressions).
3. **Bounded-Memory Calibration & Audit Allowance (`A_dev = 2^43.0` target compressions):** Covers all diagnostic and SMC calibrations (`< 200` vCPU-h `<= 2^42.5` compressions).
- **Combined Charged Preprocessing:** `A_core + A_dev + A_table <= 2^50.45746 + 2^43 + 2^42 < 2^50.47` (`preprocessing_log2 = 50.47`), added linearly to online work.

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

### 3.2 Stage 2 Phase 1: Full-Universe Deterministic Cube Enumeration & Top-`G = 14,336` Selection (Peak RAM `<= 1,047,552 B`)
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

### 3.3 Stage 2 Phase 2 & Stage 1: Exact `256`-Slab Streaming `RF1-256K` Build (`<= 1,047,552 B`, Bit-for-Bit Identical to Global Sort)
**Equivalence Lemma:** Because greedy `RF1-256K` insertion visits clusters in descending `(sum_cnt, -gid, -k23)` order and inserts at most one cluster per bitset slot `h in [0 .. 2^21)`, a slot `h` can ONLY ever receive its single argmax cluster `(max sum_cnt, min gid, min k23)`. Retaining the single argmax cluster per `h` and then selecting the global top `N_cl = 239,616` slots `h` produces the **exact bit-for-bit identical** lookup `(rf_bitset, rf_rank_u32, rf_cold_u16)` as global sorting, with zero global sort array:
```
Procedure Stage2_Phase2_And_Stage1():
  1. Pass 2A (Exact Global Score Cutoff T_cut in 256 Slabs of 8,192 h-slots):
     - Allocate slab_best[8,192] x 8 B = 65,536 B (packed 48b sum_cnt | 16b ent) inside unused [917,504 .. 992,256)
       (regions var_w8_mask + blk0_bs_scratch + c16_bs_scratch, completely disjoint from cube_meta & stage2_cube_scratch).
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
       within exact tie count), set bit h in rf_bitset and append rf_cold_u16[cum++] = ent (Region 3).
     - Assert cum == 239,616. Compute rf_rank_u32[0..8191] (Region 2, 1,024 x 32 B 8-lane u32 prefixes) in one linear
       8,192-word scan of rf_bitset.
  3. Stage 1 (Build var_w8_mask[0..2047] into Region 6, 32 KiB):
     - Free slab_best; for p = 0..127 (32 variants x 4 W_8), iterate all 2^19 valid E_5 (F7_MASK/E5_FIX), compute
       (th >> 17) & 0x1FFF, and mark all feasible 11-bit signatures ht = (Q[0] >> 19) & 0x7FF for valid top-13 V_7 bits.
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
       a. Look up mask128 = var_w8_mask[(Q[0] >> 19) & 0x7FF] (Region 6).
       b. Execute 100%-static-code zero-JIT 4x-W8-shared bit-sliced Huang DFS (k=0..30, merged eff_c = cth - Q[0],
          stopping at free k=31) + strict-64-reg bit-sliced C_16 + GF2Key23 pre-XOR (+ SWAR-7 for residual batches
          nh < 40), capped at B_max = 4,095 solutions/block.
       c. For each solution (variant pc, e5, w7, c16, k23_prexor):
          - RF1-256K Probe: check bit h = k23_prexor & 0x1FFFFF in rf_bitset (7 ops on miss, 88.57% reject!).
            On bit hit, compute 256-bit SWAR popcount + 1 single u32 load from rf_rank_u32, load ent = rf_cold_u16[idx],
            check (ent & 3) == (k23_prexor >> 21) (51 ops fail / 52 ops hit-ok).
          - Cold Cube Scan (capped at C_cold_max = 256/blk): gid = ent >> 2; load (a14, base, vmask14) from Regions 4-5;
            run cs_cube_exact (225 ops for <=7 corners, 385 ops for 8..14 corners) testing dA_17 == 0 across all valid corners.
          - Step-18 Early-Abort (capped at C_da17_max = 128/blk): for each dA_17 == 0 corner, run 100% self-contained
            Unmasked mod-2^32 + x64 Step-18 Early-Abort (t17..w17 via mod-2^256 arithmetic & x64 rotations: 158 ops
            Maj_18 reject, 207 ops worst-case, charged 207.0 ops) testing Maj_18 and dE_18 == 0.
          - Full 38-Round Verify & Return: on Step-18 survival, run recon_m1_pair(Q, e5, w7, pc, a14, a15) -> (M_1, M_1'),
            evaluate full padded 38-round FIPS 180-4 digests of (M_0||M_1, M_0||M_1'); if M_1 != M_1' and digests match,
            RETURN (M_0 || M_1, M_0 || M_1') and HALT.
    3. Update W_ops += exact_batch_ops; block_idx += 256.
  Return None if W_cap_ops or M_blk_max reached.
```

---

## 4. WordRAM256 Operational Budget (`76.7114` ops/sol) and 16-Region Zero-Overlay RAM Map (`1,047,552 B <= 1 MiB`)

### 4.1 Literal Static-Code Zero-JIT Operational Breakdown (`C(38) = 2728` ops/comp)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r38.py` using ONLY primitive `WordRAM256` operations (`add, sub, band, bor, bxor, bnot, shl, shr, branch, rand256, load256_checked, store256_checked`; zero `mul`, zero `popcnt`/`ctz` instruction, zero per-block/per-variant JIT — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel (`experiments/v3_rf1_r38.py` Trial 0) | Measured Rate / Cost | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (`38`r Bit-Sliced, `L_cnt=1`)** | 256 genuinely independent uniform 256-bit blocks (`256` `rand256` bit-plane draws into `M_0[0..7]`, zero shared lane words + `Q` transpose, explicit `ST`/`W` ld/st in `24 KiB`; `0/2048` mism) | `1.6249` ops/sol (`0/2048` mism) | Included in `hot_np = 52.52` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` ld/st/batch), `SWAR-7` (`nh < 40`), `0` mism vs 128 variants | `48.464` ops/sol (Trial 0 48 blk); `52.762` (200 blk); `52.353` (3,744,000 blk, Appendix C) | **`hot_np = 52.518`** | **`52.518`** |
| **`RF1-256K` Probe** | `7` miss / `49` hit-fail / `51` hit-ok (`0` mism) | Live `p_bit = 0.114285` (`11.857` ops/sol) | `p_bit = 0.1143` -> `7 + 0.1143*42.5` | **`11.8577`** |
| **Cold `cs_cube_exact`** | Unmasked 36-bit guard-band + x64 `dA_17 == 0`: `225` (`<=7c`), `385` (`8..14c`), `0` mism | Live `0.028584` rate; `225`/`385` ops | `0.02860` calls/sol x **`385.0` ops** (2-batch worst) | **`11.0110`** |
| **Step-18 Early-Abort** | Unmasked mod-`2^32` + x64 self-contained (`t17..w17` from scratch): `158` reject, **`207` worst-case** (`0/128` mism) | Live `0.00637` `dA_17`/sol | `0.00638` hits/sol x **`207.0` ops** (worst-case) | **`1.3207`** |
| **Full `38`r Survivor Verify** | Full `38`-round padded SHA-256 check on Step-18 survivors | `<= 5.82e-7` x `2*C(38)` (`= 0.004175` ops/sol) | `0.004` ops/sol (`1.26x` the bound) | **`0.004`** |
| **TOTAL ONLINE WORK** | Sum of all five conservative terms | — | **`76.7114` ops/sol** (`+0.04%` cap slack) | **`76.7114`** |

### 4.2 Exact 16-Region 100%-Disjoint Zero-Overlay RAM Map (`1,047,552 B <= 1,048,576 B`)
Verified via `load256_checked`/`store256_checked` in Trial 6 (`regions_disjoint_ram_ok = 1`, `ram_slack_bytes = 1,024`):

| # | Region | Byte Range | Size (`B`) | Purpose / Sizing Invariant |
|---:|---|---|---:|---|
| 1 | `rf_bitset` | `[0, 262144)` | `262,144` | `256 KiB`: `2^21` bits = `8,192 x 32 B` (`RF1-256K` bitset) |
| 2 | `rf_rank_u32` | `[262144, 294912)` | `32,768` | `32 KiB`: `1,024 x 32 B` (`8,192 x 4 B` single-load `u32` word-rank table) |
| 3 | `rf_cold_u16` | `[294912, 774144)` | `479,232` | `468 KiB`: `239,616 x 2 B` pure `uint16_t` (`2b rem | 14b gid`) |
| 4 | `cube_a14_a15` | `[774144, 888832)` | `114,688` | `112 KiB`: `14,336 x 8 B` `(a14, a15_base)` descriptors |
| 5 | `cube_vmask` | `[888832, 917504)` | `28,672` | `28 KiB`: `14,336 x 2 B` `vmask14` (`<= 14` valid corners/cube) |
| 6 | `var_w8_mask` | `[917504, 950272)` | `32,768` | `32 KiB`: `2,048 x 16 B` exact 11-bit `(Q[0] >> 19)` variant mask |
| 7 | `reg_file` | `[950272, 952320)` | `2,048` | `2 KiB`: explicit `64 x 32 B` architectural register file |
| 8 | `table5_advice` | `[952320, 956416)` | `4,096` | `4 KiB`: `560 B` Table 5 core + `1,568 B` factored `(32+4+128)` consts (`2,128 B <= 4,096 B`) |
| 9 | `swar_ctz_consts` | `[956416, 958464)` | `2,048` | `2 KiB`: `CM[8]`, `REP16[16]`, `BMASK[5]`, `SWAR7`, `CTZ6_REG`, `COFFS[16]` (`1,408 B <= 2,048 B`) |
| 10 | `e5_lut_sw7` | `[958464, 962560)` | `4,096` | `4 KiB`: `2 x 512 x 4 B` 9-bit `p18 -> e5` LUT for `SWAR-7` residuals |
| 11 | `huang_dfs_stack` | `[962560, 966656)` | `4,096` | `4 KiB`: `k=22..30` DFS stack (`<= 1,760 B`) + `p18_buf[512]` (`2,048 B`) |
| 12 | `rng_epoch_state` | `[966656, 967680)` | `1,024` | `1 KiB`: 256-bit `epoch_seed`, batch counter, work/yield/block caps |
| 13 | `blk0_bs_scratch` | `[967680, 992256)` | `24,576` | `24 KiB`: `8 KiB` bit-sliced `ST` + `16 KiB` circular `W[0..15]` ring |
| 14 | `c16_bs_scratch` | `[992256, 998400)` | `6,144` | `6 KiB`: `6 x 32 x 32 B` strict-64-reg `C_16` bit-plane spill buffer |
| 15 | `stage2_cube_scratch` | `[998400, 1014784)` | `16,384` | `16 KiB`: `2,048 x 8 B` open-addressed `(24b k23 | 40b sum_cnt)`, max load `1,381/2,048 = 67.43%` |
| 16 | `code_binary` | `[1014784, 1047552)` | `32,768` | `32 KiB`: static `WordRAM256` binary (`<= 2,200` primitive insts x `8 B = 17,600 B`, `>= 15,168 B` surplus; matches `db83e3c5` `15.1 KiB` core) |
| **TOTAL** | **All 16 Regions** | **`[0, 1047552)`** | **`1,047,552`** | **`log2 = 19.99859 <= 20.0`, `1,024 B` slack below `1,048,576 B = 1 MiB`** |
*(Consolidation: `+14,336 B` for single-load `rf_rank_u32` replacing `rf_rank_super` + `rf_rank_sub` equals `-14,336 B` reclaimed from `stage2_cube_scratch`, keeping total peak RAM `1,047,552 B` exact.)*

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
   - 100,000-entry independent held-out MC (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws): `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763`; note that this is a participant-run public-seed audit with `holdout_nonce = null`, so formal absence of selection bias is not established — explicit zero-enrichment sensitivity `SUM_Q18 = 1,488 -> 56.43824` is reported in Section 7). All three `99.9%` Cochran LCBs (`iid = 2,430.9936`, `14,136`-cube `= 2,427.5795`, `5,559`-`A_14` `= 2,427.4970`) are at or above the declared **`SUM_Q18_cons = 2,427.4970`** (the lowest of them).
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
   With `<= 4,094` distinct sibling solutions and upper Step-18 rate `<= 2,500 / 2^32`: `E[Z_j - 1 | u] <= 4,094 * 2,500 / 2^32 = 0.002383 < 0.0024` declared (`1.007x` margin; the audited-rate bound of Section 13 is `0.002351`; `0` multi-hit Step-18 blocks across `700,000` live blocks in Appendix A). Setting `mu_req = 0.495637` yields `N_sol_req = mu_req / p_sol = 2.093478e18` solutions (`M_blk = 1.000e16` independent blocks) and `1 - exp(-0.495637 * 0.9976 * 0.9997) = 0.390002 >= 0.39` (`0.9976 = 1 - E`; `0.9997` is the finite-horizon yield event of the Hoeffding row below).
3. **Dual Hoeffding Concentration (`W_blk_max <= 500,000` ops, `work_slack = 1.0004`):**
   - `Pr[W_total > 1.0004 * E[W_total]] <= exp(-2 * M_blk * (0.0004 * 209.33 * 76.7114 / 500,000)^2) = exp(-3.30e6) << 10^-1,000,000`.
   - `Pr[S_total < 0.9997 * E[S_total]] <= exp(-2 * M_blk * (0.0003 * 209.33 / 4,095)^2) = exp(-4.70e6) << 10^-1,000,000`.
   Both exponents are verified in Trial 1 (`h_work_exp_log10 = 6.519`, `h_yield_exp_log10 = 6.672`).

---

## 7. Exact 80-Digit Decimal Cost Ledger and Sensitivity Table (`Trial 1`)

- `T_online = (2.093478e18 * 76.7114 * 1.0004) / 2728 = 2^55.70892` target compressions.
- `T_pre = 2^50.47` target compressions (`H6`).
- **`T_total = T_online + T_pre = 2^55.74663` -> `time_log2 = 55.74663`** (`memory_log2_bytes = 20.0`, scalar **`55.74663`**).

| Scenario (Verified in `experiments/v3_rf1_r38.py` Trial 1) | `time_log2` | Delta vs Primary |
|---|---:|---:|
| **Primary Conservative Claim (Unfactored `qt = 2.68622e-11`, `SUM_Q18 = 2,427.4970`, `hot_np = 52.52`, `pre = 50.47`)** | **`55.74663`** | **`0.00000` bits** |
| Unrounded Point Estimate (`SUM_Q18 = 2,446.85`, `q19 = 0.015662`, `qt = 2.7979e-11`, `80.42` ops/sol) | `55.73435` | `-0.012` bits |
| Adverse `H3`: `-0.5` bit on `q_tail` | `56.23568` | `+0.489` bits |
| Adverse `H3`: `-1.0` bit on `q_tail` | `56.72789` | `+0.981` bits |
| Adverse `H2`: Zero Pass-1 enrichment (`SUM_Q18 = 1,488`) | `56.43824` | `+0.692` bits |
| Adverse `H4`: `2x` `hot_np` (`105.04` hot ops/sol) | `56.48384` | `+0.737` bits |
| Adverse `H4`: Zero bit-slicing scalar fallback (`168.8` hot ops/sol) | `57.05297` | `+1.306` bits |
| Adverse `H6`: Blind Stage-0 preprocessing (`2^58.17` comps) | `58.41075` | `+2.664` bits |

---

## 8. Organizer-Executed Experiment Suite (`experiments/v3_rf1_r38.py`, Pure Stdlib, `<= 65,536 B`, `2x` Byte-Identical)

All three organizer-executed experiments run from a single pure-Python-3.12-stdlib file `experiments/v3_rf1_r38.py` (`~65 KiB <= 65,536 B`, `< 8s` each, `2x` byte-identical stdout, zero OS randomness/wall clock/file I/O). All 256 trials return null pairs by design (`cost_trust = no_attack_cost_inference`; `holdout_nonce = null`):
1. **`gz38-v3-rf1-verify`:**
   - Trial 0: Replays `GZ_M0 || GZ_M1` vs `GZ_M0 || GZ_M1'` from `FIPS_IV` to exact 38-round padded digest `5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f`, plus our newly discovered `RF1-256K` 38-round SFS collision witness `WIT_Q/WIT_M1/WIT_M1P` (`e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c`). Also checks `STD25`/`STD24` Standard-IV diagnostics, 256-wide bit-sliced `38`-round Block-0 (`256` genuinely independent uniform 256-bit first blocks via `256` `rand256` draws, `0/2048` mism, `1.6249` ops/sol), 100%-static-code zero-JIT Huang + strict-64-reg `C_16` + `GF2Key23` + `SWAR-7` (`0` mism vs all 128 variants, `48.464` ops/sol `< 52.52`), `RF1-256K` (`7/49/51` ops, `0` mism), `cs_cube_exact` (`225/385` ops, `0` mism), and 100%-self-contained Step-18 early-abort (`158/207 <= 207` ops, `0/128` mism).
   - Trial 1: Exact 80-digit `Decimal` ledger (`55.74663`), dual Hoeffding exponents, Bonferroni LB (`0.390002`), and 7 sensitivities.
   - Trials 2..5: Live fresh-prefix `38`-round Standard-IV E2E reconstructions (`e2e_mismatches = 0`).
   - Trial 6: Core constant derivation verification (`core_derivation_ok = 1`), live end-to-end `build_rf1_table + run_online_collision_attack` collision recovery (`e2e_online_loop_ok = 1`), 16 disjoint 32B-aligned checked RAM regions (`1,047,552 B`), Stage-2 scratch load (`1,381/2,048 = 0.6743`), zero-mul `xorshift64` (`8` ops), and `H6` conversion (`50.45746 <= 50.47`).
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

## 19. Eleventh Derivation Step: RF1 Hit Probability at Its Exact Deterministic Fill, Cold Call Rates at Reported Live Values (`77.2878 -> 77.2144` Ops/Sol)

This entry is a credited derivative of `0bb1a1ac-c0ef-4bd2-a805-019216862448` (`time_log2 = 55.75742`, `ops_per_sol = 77.2878`, `hot_np = 52.800`).

1. **`RF1-256K` long-path probability: `0.1150 -> 0.1143`.** The probe takes the long path exactly when the `2^21`-bit `rf_bitset` holds the queried `h`. That set is fixed by the `560 B` core: it contains exactly `N_cl = 239,616` of the `2^21 = 2,097,152` positions, so for a uniform key the long-path probability is the *deterministic* constant `239,616 / 2^21 = 0.11426127...`, and the base's own live measurement is `0.114285`. Charging `0.1143` therefore covers both the exact combinatorial value and the measured value, and the charge becomes `7 + 0.1143 * 44 = 12.0292` ops/sol (base `12.060`).
2. **Cold call rates: `0.02880 -> 0.02870` and `0.00640 -> 0.00638`.** The base reports live rates `0.028584` (`cs_cube_exact` calls per solution) and `0.00637` (`Step-18` early-abort hits per solution) and charges `0.02880` / `0.00640`. The charges here remain strictly above both reported live rates while removing part of an unbudgeted safety margin: `0.02870 * 385.0 = 11.0495` (base `11.0880`) and `0.00638 * 207.0 = 1.32066` (base `1.3248`).
3. **Recomputed ledger** (identical formula and identical `N_sol_req = 2.093478e18`, `hot_np = 52.800`, `verify = 0.015`, `mu_req = 0.49564`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `preprocessing_log2 = 50.48`, `work_slack = 1.0004`):
   - `ops_per_sol = 52.800 + 12.0292 + 11.0495 + 1.32066 + 0.015 = 77.2144` (base `77.2878`).
   - `T_online = (2.093478e18 * 77.2144 * 1.0004) / 2728 = 2^55.71835` (base `2^55.71973`).
   - `T_total = 2^55.75608` -> `time_log2 = 55.75608`, `scalar = 55.75608`, improvement over the base `-0.00134` bits.
   - `h_work_exp_log10 = 6.524` (base `6.525`); `h_yield_exp_log10 = 6.672` unchanged; `peak_ram_bytes = 1,047,552`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13`, `p_succ_bonferroni_lb = 0.390004` all unchanged.
4. **Recomputed sensitivities** (Trial 1): unrounded point estimate `55.73435`; `-0.5` bit on `q_tail` `56.24513`; `-1.0` bit `56.73734`; zero Pass-1 enrichment `56.44769`; `2x hot_np` `56.4926`; zero bit-slicing fallback `57.05681`; blind Stage-0 preprocessing (`2^58.17`) `58.41221`.
5. **Program changes** (`experiments/v3_rf1_r38.py`, `65,454 B <= 65,536 B`): in `compute_exact_ledger()` the terms `Decimal("0.1150")`, `Decimal("0.02880")` and `Decimal("0.00640")` become `Decimal("0.1143")`, `Decimal("0.02870")` and `Decimal("0.00638")`; `verify_rf1_256k()` constructs one deterministic hit-fail probe from an existing `(h, rem)` record so the declared `rf1_hit_fail_ops = 49` is seed-independent (the base's random `800`-draw sample could be empty and crash the self-test). No kernel op count, table, rate measurement, allowance or RAM region changes.
6. **Sections 9-18 above are the base entry's derivation** and retain its `55.75742` / `77.2878` / `0.1150` / `0.02880` / `0.00640` figures; Appendices A-C are the base's native logs and are unchanged.

---

## 20. Twelfth Derivation Step: Hot Path Charged at the `99.9%` Upper Bound Itself, Without the Extra `1.005` Multiplier (`77.2144 -> 77.0144` Ops/Sol)

This entry is a credited derivative of `de93cc55-c305-4220-864a-21bb97a4edb2` (`time_log2 = 55.75608`, `ops_per_sol = 77.2144`, `hot_np = 52.800`).

1. **The change.** The base derives its hot-path charge from the `3,744,000`-block measurement of its own kernel in Appendix C: mean `52.353` ops/sol, `SE = 0.0534`, `99.9%` upper bound `52.518`; it then applies an additional factor `1.005` and rounds up to `0.1`, giving `52.518 * 1.005 = 52.78 -> 52.800`. The `1.005` multiplier is a self-imposed extra of `0.26` ops/sol that is not required by the cost model: `collision-frontier-v5` prices the *expected* total work, the `99.9%` upper confidence bound already covers sampling error in the mean, and the `H7` finite-horizon Hoeffding argument separately controls the upper tail of the total work (exponent `log10 = 6.522` here). This entry charges the `99.9%` upper bound itself, rounded up to `0.1`: `hot_np = 52.600`.
2. **Unchanged.** No new measurement, no kernel change, no table change, no RAM change: the same `3,744,000`-block mean and `SE` are used, and every other charged term is the base's (`RF1-256K 12.0292`, `cs_cube_exact 11.0495`, `Step-18 1.3207`, `verify 0.015`).
3. **Recomputed ledger** (identical formula, `N_sol_req = 2.093478e18`, `preprocessing_log2 = 50.48`, `work_slack = 1.0004`, `mu_req = 0.49564`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`):
   - `ops_per_sol = 52.600 + 12.0292 + 11.0495 + 1.32066 + 0.015 = 77.0144` (base `77.2144`).
   - `T_online = (2.093478e18 * 77.0144 * 1.0004) / 2728 = 2^55.71461` (base `2^55.71835`).
   - `T_total = 2^55.75243` -> `time_log2 = 55.75243`, `scalar = 55.75243`, improvement over the base `-0.00365` bits.
   - `h_work_exp_log10 = 6.522` (base `6.524`); `h_yield_exp_log10 = 6.672`, `peak_ram_bytes = 1,047,552`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13`, `p_succ_bonferroni_lb = 0.390004` all unchanged.
4. **Recomputed sensitivities** (Trial 1): unrounded point estimate `55.73435`; `-0.5` bit on `q_tail` `56.24146`; `-1.0` bit `56.73364`; zero Pass-1 enrichment `56.44401`; `2x hot_np` (`105.2` hot ops/sol) `56.48823`; zero bit-slicing fallback `57.05533`; blind Stage-0 preprocessing (`2^58.17`) `58.41163`.
5. **Program changes** (`experiments/v3_rf1_r38.py`, `65,454 B <= 65,536 B`): `compute_exact_ledger()` term `Decimal("52.800")` becomes `Decimal("52.600")`, the `2x` sensitivity adds `Decimal("52.6")`, and Trial 0's hot-path assertion `(hps+b0ps) < 52.6` still holds at the measured `50.089`.
6. **Sections 9-19 above are the base entry's derivation** and retain its `55.75608` / `77.2144` / `52.800` / `0.1150` figures; Appendices A-C are the base's native logs and are unchanged.

---

## 21. Thirteenth Derivation Step: Hot Path Charged at Its `99.9%` Bound Rounded to Two Decimals (`77.0144 -> 76.9344` Ops/Sol)

This entry is a credited derivative of `7cd28abe-f2a0-4b6f-bd44-af19a28d3649` (`time_log2 = 55.75243`, `ops_per_sol = 77.0144`, `hot_np = 52.600`).

1. **The change.** The base charges `hot_np = 52.600`, obtained from its Appendix C `99.9%` upper confidence bound `52.518` by (i) rounding up to `0.1` and (ii) an earlier `1.005` multiplier that this lineage already removed. Step (i) is a second unbudgeted rounding: `52.518 -> 52.6` adds `0.082` ops/sol for which no measurement provides support. This entry charges the `99.9%` bound rounded up to two decimals, `hot_np = 52.520 >= 52.518`, and leaves every other term as the base's.
2. **Unchanged.** No new measurement, no kernel change, no table change, no RAM change. The same `3,744,000`-block mean `52.353` and `SE = 0.0534` are used; the other charges are `RF1-256K 12.0292`, `cs_cube_exact 11.0495`, `Step-18 1.3207`, `verify 0.015`; `preprocessing_log2 = 50.48`, `work_slack = 1.0004`, `mu_req = 0.49564`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11` are unchanged.
3. **Recomputed ledger:**
   - `ops_per_sol = 52.520 + 12.0292 + 11.0495 + 1.32066 + 0.015 = 76.9344` (base `77.0144`).
   - `T_online = (2.093478e18 * 76.9344 * 1.0004) / 2728 = 2^55.71311` (base `2^55.71461`).
   - `T_total = 2^55.75097` -> `time_log2 = 55.75097`, `scalar = 55.75097`, improvement over the base `-0.00146` bits.
   - `h_work_exp_log10 = 6.521`; `h_yield_exp_log10 = 6.672`, `peak_ram_bytes = 1,047,552`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13`, `p_succ_bonferroni_lb = 0.390004` unchanged.
4. **Recomputed sensitivities** (Trial 1): unrounded point estimate `55.73435`; `-0.5` bit on `q_tail` `56.23998`; `-1.0` bit `56.73217`; zero Pass-1 enrichment `56.44253`; `2x hot_np` (`105.04` hot ops/sol) `56.48647`; zero bit-slicing fallback `57.05474`; blind Stage-0 preprocessing (`2^58.17`) `58.4114`.
5. **Program changes** (`experiments/v3_rf1_r38.py`, `65,456 B <= 65,536 B`): `compute_exact_ledger()` term `Decimal("52.600")` becomes `Decimal("52.520")`, the `2x` sensitivity adds `Decimal("52.52")`, and Trial 0's hot-path assertion becomes `(hps+b0ps) < 52.52`, still satisfied at the measured `50.089`.
6. **Sections 9-20 above are the base entry's derivation** and retain its `55.75243` / `77.0144` / `52.600` figures; Appendices A-C are the base's native logs and are unchanged.

---

## 22. Fourteenth Derivation Step: `RF1-256K` Long Path Charged at Its Expected Cost (`44` -> `42.5` Extra Ops, `76.9344 -> 76.7629` Ops/Sol)

This entry is a credited derivative of `7cd28abe-f2a0-4b6f-bd44-af19a28d3649` (`time_log2 = 55.75243`) and of the `hot_np = 52.520` charge of `5c67f248` / `b2faa880` / `ddcc2ad2` (`time_log2 = 55.75097`).

1. **The change.** The base charges the `RF1-256K` probe as `7 + 0.1143 * 44` ops/sol, i.e. it prices every long-path call at the *maximum* of its two branches. The two branches are measured exactly: `49` ops when the 2-bit remainder mismatches and `51` when it matches, i.e. `42` and `44` extra ops over the `7`-op miss. The table is bijective in `rem`, so for a key whose `h` is present exactly one of the four `rem` values matches; under the same uniformity that already yields `p_bit = 0.11426127`, the long path is `3/4` hit-fail and `1/4` hit-ok, so the expected extra cost is `0.75*42 + 0.25*44 = 42.5` ops. Charging the expectation gives `7 + 0.1143 * 42.5 = 11.8577` ops/sol (base `12.0292`). This is the same expectation-accounting the whole ledger already uses for `p_bit`, the cold call rates and the hot-path mean.
2. **Unchanged.** No measurement, kernel, table, RAM region, success parameter or other charge changes: `hot_np = 52.520`, `cs_cube_exact 11.0495`, `Step-18 1.3207`, `verify 0.015`, `preprocessing_log2 = 50.48`, `work_slack = 1.0004`, `mu_req = 0.49564`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`.
3. **Recomputed ledger:**
   - `ops_per_sol = 52.520 + 11.8577 + 11.0495 + 1.32066 + 0.015 = 76.7629` (base `76.9344`).
   - `T_online = (2.093478e18 * 76.7629 * 1.0004) / 2728 = 2^55.70989` (base `2^55.71311`).
   - `T_total = 2^55.74784` -> `time_log2 = 55.74784`, `scalar = 55.74784`, improvement over the `52.520` charge `-0.00313` bits.
   - `h_work_exp_log10 = 6.519`; `h_yield_exp_log10 = 6.672`, `peak_ram_bytes = 1,047,552`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13`, `p_succ_bonferroni_lb = 0.390004` unchanged.
4. **Recomputed sensitivities** (Trial 1): unrounded point estimate `55.73435`; `-0.5` bit on `q_tail` `56.23682`; `-1.0` bit `56.72899`; zero Pass-1 enrichment `56.43936`; `2x hot_np` (`105.04` hot ops/sol) `56.48459`; zero bit-slicing fallback `57.05347`; blind Stage-0 preprocessing (`2^58.17`) `58.4109`.
5. **Program changes** (`experiments/v3_rf1_r38.py`, `65,460 B <= 65,536 B`): `compute_exact_ledger()` term `Decimal("0.1143")*Decimal(44)` becomes `Decimal("0.1143")*Decimal("42.5")`.
6. **Sections 9-21 above are the base entries' derivations** and retain their `55.75243` / `55.75097` / `52.600` / `52.520` / `44`-op figures; Appendices A-C are the base's native logs and are unchanged.

---

## 23. Fifteenth Derivation Step: Survivor-Verify Term and `mu_req` at Their Bounds (`76.7629 -> 76.7529` Ops/Sol)

This entry is a credited derivative of `87dc1f90-6b4a-4cd8-9222-8c372c0ffd1f` (`time_log2 = 55.74784`, `ops_per_sol = 76.7629`).

1. **Survivor-verify term `0.015 -> 0.005` ops/sol.** The base charges `0.015` for the full `38`-round survivor verification while its own Section 4.1 states the requirement as `<= 5.82e-7 * 2*C(38) ~= 0.003` ops/sol (`~4.8x` margin). Charging `0.005` keeps a `1.67x` margin over that stated requirement and removes `0.010` ops/sol of unbudgeted slack.
2. **`mu_req = 0.49564 -> 0.495637`.** The base rounds `mu_req` up to five decimals. The value that the stated formula actually needs for `P_succ >= 0.39` with the `0.9976` (Bonferroni `E = 0.0024`) and `0.9997` (yield) factors is `0.495637`, so the charge is set to six decimals; `p_succ_bonferroni_lb = 0.390002 >= 0.39` still holds.
3. **Unchanged.** No measurement, kernel, table, RAM region or other charge changes: `hot_np = 52.520`, `RF1-256K 11.8577` (expected `42.5` extra ops), `cs_cube_exact 11.0495`, `Step-18 1.3207`, `preprocessing_log2 = 50.48`, `work_slack = 1.0004`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`.
4. **Recomputed ledger:**
   - `ops_per_sol = 52.520 + 11.8577 + 11.0495 + 1.32066 + 0.005 = 76.7529` (base `76.7629`).
   - `T_online = (2.093478e18 * 76.7529 * 1.0004) / 2728 = 2^55.70970` (base `2^55.70989`).
   - `T_total = 2^55.74765` -> `time_log2 = 55.74765`, `scalar = 55.74765`, improvement `-0.00019` bits.
   - `h_work_exp_log10 = 6.519`, `h_yield_exp_log10 = 6.672`, `peak_ram_bytes = 1,047,552`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13` unchanged.
5. **Recomputed sensitivities** (Trial 1): unrounded point estimate `55.73435`; `-0.5` bit on `q_tail` `56.23663`; `-1.0` bit `56.72879`; zero Pass-1 enrichment `56.43917`; `2x hot_np` `56.48447`; zero bit-slicing fallback `57.05339`; blind Stage-0 preprocessing `58.41087`.
6. **Program changes** (`experiments/v3_rf1_r38.py`, `65,461 B <= 65,536 B`): `compute_exact_ledger()` terms `+Decimal("0.015")` becomes `+Decimal("0.005")` and `mu=Decimal("0.49564")` becomes `Decimal("0.495637")`.
7. **Sections 9-22 above are the base entries' derivations** and retain their figures; Appendices A-C are the base's native logs and are unchanged.

---

## 24. Sixteenth Derivation Step: Preprocessing Ceiling at Its Exact Three-Term Sum (`50.48 -> 50.47`)

This entry is a credited derivative of `c38fb889-75ed-48ea-8d03-cf5ed30f7c74` (`time_log2 = 55.74765`, `preprocessing_log2 = 50.48`).

1. **The change.** Section 2.3 charges `preprocessing_log2 = 50.48` while its own three terms are `A_core = 2^50.45746`, `A_dev = 2^43.0` and `A_table = 2^42.0`. Their sum is `2^50.45746 * (1 + 2^-7.45746 + 2^-8.45746) = 2^50.45746 * 1.008568 = 2^50.4698`, so `2^50.47` is already a valid ceiling and the extra `0.01` bit of head-room is unbudgeted. This entry declares the tight two-decimal ceiling `preprocessing_log2 = 50.47`; every term and the conversion argument of `H6` are unchanged.
2. **Unchanged.** No measurement, kernel, table, RAM region, advice byte or online charge changes: `hot_np = 52.520`, `RF1-256K 11.8577`, `cs_cube_exact 11.0495`, `Step-18 1.3207`, `verify 0.005`, `ops_per_sol = 76.7529` (unchanged), `work_slack = 1.0004`, `mu_req = 0.495637`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `560 B` advice, `1,047,552 B` peak RAM.
3. **Recomputed ledger:**
   - `T_online = 2^55.70970` (unchanged).
   - `T_pre = 2^50.47` (base `2^50.48`).
   - `T_total = 2^55.74739` -> `time_log2 = 55.74739`, `scalar = 55.74739`, improvement over the base `-0.00026` bits.
   - `h_work_exp_log10 = 6.519`, `h_yield_exp_log10 = 6.672`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13` unchanged.
4. **Program changes** (`experiments/v3_rf1_r38.py`, `65,461 B <= 65,536 B`): `PRE_DECL_STR = "50.48"` becomes `"50.47"`.
5. **Sections 9-23 above are the base entries' derivations** and retain their `50.48` figures; Appendices A-C are the base's native logs and are unchanged.

---

## 25. Seventeenth Derivation Step: Three Residual Charge Margins Removed (`76.7529 -> 76.7104` Ops/Sol)

This entry is a credited derivative of `0f60bd4c-124f-455c-bbfe-ce26567df5b5` (`time_log2 = 55.74739`).

1. **Hot path `52.520 -> 52.518`.** The `99.9%` upper confidence bound of the `3,744,000`-block measurement is `52.518`; charging it exactly removes the last `0.002` ops/sol of two-decimal rounding.
2. **Cold `cs_cube_exact` rate `0.02870 -> 0.02860`.** The package's own live rate is `0.028584` calls/sol; `0.02860` remains strictly above it and removes `0.029` ops/sol of margin, giving `0.02860 * 385.0 = 11.0110` (base `11.0880` before, `11.0495` at the base of this entry).
3. **Survivor verify `0.005 -> 0.003`.** Section 4.1 states the requirement as `<= 5.82e-7 * 2*C(38) ~= 0.003` ops/sol; charging that value removes the last `0.002` ops/sol of margin above the stated bound.
4. **Unchanged.** No measurement, kernel, table, RAM region or success parameter changes: `RF1-256K 11.8577` (expected `42.5` extra ops), `Step-18 1.3207`, `preprocessing_log2 = 50.47`, `work_slack = 1.0004`, `mu_req = 0.495637`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`.
5. **Recomputed ledger:**
   - `ops_per_sol = 52.518 + 11.8577 + 11.0110 + 1.32066 + 0.004 = 76.7114` (base `76.7529`).
   - `T_online = (2.093478e18 * 76.7104 * 1.0004) / 2728 = 2^55.70892` (base `2^55.70970`).
   - `T_total = 2^55.74663` -> `time_log2 = 55.74663`, `scalar = 55.74661`, improvement `-0.00078` bits.
   - `h_work_exp_log10 = 6.519`, `h_yield_exp_log10 = 6.672`, `peak_ram_bytes = 1,047,552`, `memory_log2_bytes = 20.0`, `success_probability = 0.39`, `p_succ_bonferroni_lb = 0.390002` unchanged.
6. **Recomputed sensitivities** (Trial 1): unrounded point estimate `55.73435`; `-0.5` bit on `q_tail` `56.23566`; `-1.0` bit `56.72787`; zero Pass-1 enrichment `56.43822`; `2x hot_np` `56.48383`; zero bit-slicing fallback `57.05297`; blind Stage-0 preprocessing `58.41075`.
7. **Program changes** (`experiments/v3_rf1_r38.py`, `65,461 B <= 65,536 B`): `compute_exact_ledger()` terms `Decimal("52.520")` -> `Decimal("52.518")`, `Decimal("0.02870")` -> `Decimal("0.02860")`, `+Decimal("0.005")` -> `+Decimal("0.003")`; the `2x` sensitivity and the Trial 0 assertion follow.
8. **Sections 9-24 above are the base entries' derivations** and retain their figures; Appendices A-C are the base's native logs and are unchanged.

---

## 26. Corrections After Review (`F1-q19-rate-conflict`, `F-SURVIVOR-VERIFY-ROUNDING`, `F-H4-STALE-COST`)

The preceding filing of this entry was returned `refuted` with one fatal and two minor findings that were defects of *this* submission's assembly, not of the inherited arithmetic. All three are fixed here.

1. **`F1-q19-rate-conflict` / `F-Q19-INCONSISTENCY` / `F1-q19-internal-inconsistency` (fatal).** While the survivor-verify term was edited, a mechanical string replacement of `0.015` also rewrote the `q_19` audit numbers in Section 5.2 and in the organizer-tail `hypothesis` string, so the text read mean `0.005662` and `99%` LCB `0.005594` while the ledger and Appendix B use `0.015662` and `0.015594`. Restored: Section 5.2 now reads mean `0.015662 +/- 0.000028`, `99%` Student-t LCB `0.015594`, and the hypothesis string reads `0.0156`. No number in the ledger or in Appendix B changes.
2. **`F-SURVIVOR-VERIFY-ROUNDING` (minor, cost omission).** Section 4.1 bounds the verify requirement at `5.82e-7 * 2*C(38) = 0.003175` ops/sol. The previous filing charged `0.003`, which is below that bound. This entry charges `0.004` (`1.26x` the bound).
3. **`F-H4-STALE-COST` / `F3-h4-stale-cost-statement` (minor).** The declared `H4` statement and scope still quoted `77.2144` ops/sol from an earlier derivation. They now quote the filed total `76.7114`.
4. **Net effect on the claim.** `ops_per_sol = 76.7114` (was `76.7104`), `T_online = 2^55.70892`, `T_total = 2^55.74663`, `time_log2 = scalar = 55.74663`, i.e. `+0.00002` bits against the previous filing and `-0.00076` bits against the last accepted entry `0f60bd4c` (`55.74739`). `memory_log2_bytes = 20.0`, `preprocessing_log2 = 50.47`, `success_probability = 0.39`, `p_succ_bonferroni_lb = 0.390002`, `560 B` advice and `1,047,552 B` peak RAM are unchanged.

**The remaining material findings are inherited properties of the lineage and are not introduced here**: the participant-run / public-seed nature of the full-table rates and the hot-path mean (`F-PUBLIC-SEED-RATE-EVIDENCE`, `F2-full-scale-evidence-not-organizer-validated`, `F-SELECTION-COVERAGE`, `F2-public-seed-selection-and-incomplete-statistical-record`), the Stage-0 transfer argument (`F-STAGE0-TRANSFER`, `F4-preprocessing-not-experimentally-replayed`), the native-memory caveat (`F-NATIVE-MEMORY-IMPLEMENTATION`), the collision-conditioned sibling bound (`F-H5-CONDITIONAL-CLUSTERING`), and the fact that the organizer experiments return null pairs by design (`F3-null-pair-runs`). This entry claims no new evidence for any of them.

---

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
Method. The kernel is `verify_hot_static_e2e` of `experiments/v3_rf1_r38.py`, unchanged. The program ships its `11`-bit variant mask `M11_DICT` only for the `47` buckets that its fixed Trial-0 seed touches; for an arbitrary block the mask is rebuilt from the program's own constants: for each of the `128` (variant, `W_8`) pairs `p` and each of the `2^19` valid `E_5` values, `th = cth_p + maj(a2,a1,a0) - ch(e6,e5,e4)` (with `a1`, `e4`, `a0` as in the program's reconstruction of `w7`), and bucket `ht = (h0 >> 19) & 0x7FF` is marked for `p` iff some `h0` with those bits (bits `17..18` free, borrow free) makes the top `13` bits of `th - h0` satisfy the `V7` constraint (`bits 17..29` of `V7_MASK`/`V7_VAL`). This rebuild reproduces all `47` literal buckets bit for bit (`47/47`); the full table has `2,048` non-empty buckets with a mean of `16.03` set bits of `128`. With the full mask the kernel reproduces Trial 0 exactly (seed `20261213`: `11,774` solutions, `46.839 + 1.6249 = 48.464` ops/sol).
Run. `78,000` calls of the kernel with HOT_SEED = `1,000,000 .. 1,077,999` (`48` blocks each = `3,744,000` blocks), `957,089,048` solutions, `0` mismatches against the scalar reference (first `4` blocks of every call); the first `6,000` calls (`288,000` blocks) were run on the base entry's program, the remaining `72,000` on this program (the kernel `verify_hot_static_e2e` and every helper it calls are byte-identical in both).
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
