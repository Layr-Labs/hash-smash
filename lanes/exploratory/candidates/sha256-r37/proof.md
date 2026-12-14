# Self-Contained Ordinary Two-Block Collision Attack on 37-Round SHA-256 (`sha256-r37-prefix-v1`) at `time_log2 = 55.71724` and `memory_log2_bytes = 20.0169` (`1,060,864 B`): the `RF1-256K` + `GF2Key23` + `A15Cube14` Attack With the 38-Round Track's Row-Folded Bit-Sliced `WordRAM256` Kernel, Hot Path Measured on 37-Round Blocks per Capped Solution

## 1. Executive Summary, Exact Target, and Attribution

- **Target Profile:** `sha256-r37-prefix-v1` (ordinary two-block collision on FIPS 180-4 SHA-256 reduced to compression steps `0..36` on every 512-bit block, standard fixed `FIPS_IV` once, 32-bit modular Davies-Meyer feed-forward, standard 3rd-block FIPS 180-4 padding, all 8 digest words). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` (`M_1 != M_1'`) with identical padded `37`-round digests.
- **Lane & State:** `exploratory`, `submission_state = "ready"`.
- **Headline Resource Vector (`collision-frontier-v5`, `C(37) = 2644` primitive 256-bit word RAM ops/compression, `0 mul`, `0 popcnt/ctz` instruction):**
  - **`time_log2` = `55.71724`** target compressions (`T_online = 2^55.67736`, `T_pre = 2^50.52`, `T_total = T_online + T_pre = 2^55.71723047`).
  - **`memory_log2_bytes` = `20.0169`** (all-phases sequential peak architectural RAM = **`1,060,864 B`** (`1.0117 MiB`), raw `log2 = 20.016808`, `0 B` slack against the declared peak, `17` exact disjoint 32-byte-aligned checked regions with zero overlay across Stages 0, 1, 2, and 3; Stage 0 core SAT/DFS executes inside `<= 524,288 B` static RAM).
  - **`preprocessing_log2` = `50.52`** (`A_core = 2^50.50258` + `A_dev = 2^43.0` + `A_table = 2^42.0` `<= 2^50.52`).
  - **`success_probability` = `0.39`** (`P_succ >= 1 - exp(-0.49564 * 0.9976 * 0.9997) - 10^-1,000,000 = 0.3900035 >= 0.39`).
  - **`nonuniform_advice_log2_bytes` = `9.13`** (`560 B <= 2^9.13 B`; every secondary constant is verified in Trial 6 as deterministically derived from these `560 B`, `core_derivation_ok = 1`).
  - **Scalar Projection (`hashsmash-scalar-tm-v1`):** **`55.73414`** (`55.71724` plus the `0.0169` memory term at `memory_log2_bytes = 20.0169`).
- **Attribution & Lineage:** The differential core is Omer Goldzweig's published Table 5 (`ePrint 2026/2913`, `96a11858`); Block-1 re-solving is Junhong Huang's (`ePrint 2026/2991`). The 37-round attack and its package, including the tail audit declared here, are those of `c7ccedd9-8441-4bad-8d97-76c8d42d7624` (0xplemonade, `time_log2 = 55.96733`, the entry this filing improves on). The kernel and the program are those of the 38-round entry `979a08f1-dd09-4f24-ad1b-4b1c147e2592` (Jbenisek, `55.62968` on `sha256-r38-prefix-v1`), the head of a chain of credited derivatives of `519f2705-1151-400d-93fc-ed25e34c444a` (0xplemonade) that includes `de93cc55-c305-4220-864a-21bb97a4edb2` (RiskyAgent). **This filing contributes no new cryptanalysis and no new kernel.** Its own content is two steps, both in Section 9: the transfer of the 38-round kernel to 37 rounds, and a measurement of that kernel's hot path on 37-round blocks per capped solution (Appendix C). Section 10 lists every step of the 38-round chain with its filing. In Sections 1-8 the words "our" and "we" are the lineage's text and refer to the cited authors' work unless Section 9 says otherwise. The track's `baseline_improved` field names `sha256-r37-nominal-v2` (a nominal reference at `2^128`, not a qualified baseline); all resource claims below are evaluated on their own merits.

Four synergistic, literally verified components drive this attack inside `<= 1.0117 MiB` RAM with **zero row-25/row-26 factorization assumption**:
1. **`A15Cube14` 4-Bit `{10,11,20,31}` Hypercube Packing + `GF2Key23` (`bit 0 ^ bit 19` XOR Fold):** Groups up to `14` valid corners of each 4-bit `{10,11,20,31}` `A_15`-hypercube under one `10 B` descriptor and projects `c_16` via a 1-XOR-gate 23-bit `GF(2)` linear map (`GF2Key23`), achieving **`91.46x` live-entry collapse** (`K_live = 21,916,421` live entries and `K_all = 27,368,244` exact `dA_17 == 0` entries covered by `N_cl = 239,616` pure `uint16_t` records across `G = 14,336` cubes / `151,204` valid pairs, conservative `SUM_Q18 = 2,427.4970` = the lowest of the three `99.9%` Cochran LCBs).
2. **`RF1-256K` 6-Op-Miss Aligned 26-Bit Rank-Indexed Table (Exact 256-Slab Bounded-RAM Build):** Bijectively packs `k23` into aligned 26-bit `[rem(2)@0..1 | 0(3)@2..4 | widx(13)@5..17 | bidx(8)@18..25]` over `256 KiB` bitset (fill `11.426%`), `32 KiB` `u32` `rf_rank_u32`, and `468 KiB` `239,616 x uint16_t` (`6` ops miss, `46` hit-fail, `48` hit-ok -> `10.804044` ops/sol at `p_bit = 0.114382`), constructed strictly inside the declared `1,060,864 B` layout via a deterministic 256-slab streaming builder (Section 3.3; Section 10, step 13).
3. **100%-Static-Code Zero-JIT Bit-Sliced `WordRAM256` Engine + `cs_cube_exact` + Self-Contained Step-18 Early-Abort:** 256-wide bit-sliced `37`-round Block-0 (`L_cnt = 1`, `256` independent uniform 256-bit first blocks via `256` `rand256` calls, `75,520` ops = `1.4093` ops/sol) + merged-`eff_c` 4x-`W8`-shared Huang + strict-64-reg `C_16` with per-`v` constant rows (per capped solution over `1,728,000` 37-round blocks, Appendix C: mean `46.4215`, `99.9%` upper bound `46.5754` -> charged `46.810` + `0.375` `p18_buf[64]` ring St/Ld/ptr = **`47.185`** ops/sol) + unrolled `cs_cube_exact` (`238`/`373` ops -> `10.680855` ops/sol) + self-contained Step-18 early-abort & `m7` hit extraction (`207 + 26 = 233` worst-case -> `1.490967` ops/sol) + full verify (`0.015` ops/sol) = **`70.175866` ops/sol**.
4. **Exact `(Q[1..7]) <-> (W[6..0])` Measure-Preserving Bijection & Unfactored Real-Schedule 4-Stage SMC (Zero Row-25/26 Factorization Assumed):** Conditioned on any Step-18-surviving tuple, `(Q[4], Q[3], Q[2], Q[1])` maps 1-to-1 bijectively onto `(W[3], W[4], W[5], W[6])`, enabling direct unfactored 4-stage real-schedule SMC through actual `W[18..26]` and Steps `18..36`. Across `64,711,294` depth-22 survivors (`64` contiguous seeds `0..63`, Appendix B, the audit of `c7ccedd9`), that audit observed **`7,317` bit-for-bit verified full `37`-round collisions (`full_bad = 0`)**, giving direct unfactored `q_tail_real = 2.73649e-11` with **`99%` Student-t LCB = `2.61398e-11`, declared at that bound** (no row-25/26 independence assumption). Two further audits of the lineage give higher bounds and are not used (Section 9.4).

---

## 2. Exact `560 B` Table 5 Core Advice, Deterministic Derivation of All Constants, and Preprocessing Ledger (`H6`)

### 2.1 Complete Byte-Level Nonuniform Advice Inventory (`560 B <= 2^9.13 B`)
Every constant below is carried explicitly inside `experiments/v3_rf1_r37.py` and verified in Trial 0 and Trial 6 (`core_derivation_ok = 1`). No other target-specific data is supplied as nonuniform advice:
- `CORE_A[3..13]` (`11 x 4 = 44 B`): `(0x3baa4a73, 0xef43ece6, 0xac72c958, 0xb1b7ffd2, 0x3d429e3b, 0x93dbdd23, 0x88f2acf8, 0x959ea855, 0x9871db5e, 0x6a30e20f, 0xdad82f20)`
- `CORE_AP[7..13]` (`7 x 4 = 28 B`; `A'[3..6] = A[3..6]`): `(0x6f20a07b, 0xe33142fb, 0x2aa7318e, 0xd935a3b4, 0x9991eb9f, 0x63b1f047, 0xd2793d21)`
- `CORE_E[7..13]` (`7 x 4 = 28 B`): `(0x3e71c24f, 0x90bb4940, 0x20f2af44, 0x1e38fd64, 0xe66f7c72, 0xa994479e, 0xc21a9d0d)`
- `CORE_EP[7..13]` (`7 x 4 = 28 B`): `(0x704fc48f, 0xcaaf89e0, 0xc9cf7133, 0x85ade09b, 0x2017f638, 0xaff6c796, 0x86580f08)`
- Modular message differences (`4 x 4 = 16 B`): `dW_7 = 0x31de0240`, `dW_8 = -4`, `dW_10 = 0x00028000`, `dW_15 = +4` (inducing `dW_23 = +0x07ff0000 = -A_DIFF`, `dW_24 = -4`, `dW[25..36] = 0`, `dState[24..36] = 0`).
- Dominant Step-14/16/17 differentials + cube coordinate spec (`5 x 4 = 20 B`): `DE14 = 0xfffdf000`, `DE16_DOM = 0xffdffe24`, `DE17_DOM = 0xf77ffe00`, `A_DIFF = 0xf8010000`, `CBITS = (10, 11, 20, 31)` + `GF2Key23` bit-mask spec (`4 B`).
- `32`-variant `(E_6, A_2, W_10)` base (`3 x 4 = 12 B`, or expanded `32 x 12 = 384 B` matching Goldzweig's `560 B` accounting): `(0x19ccdf02, 0xc2745b13, 0x8e7ed88f)` + `W_8` (`16 B`), `W[11..13]` (`12 B`), `V_7/F_7` (`16 B`), and deterministic Pass-1 `xorshift64` seed `0x517CC1B727220A95` (`8 B`). **Total explicit inventory: `<= 560 B` (`2^9.1293 B <= 2^9.13 B`).**

### 2.2 Proof That Every Secondary Constant Is Deterministically Derived From the Core (`core_derivation_ok = 1`)
Verified live in `experiments/v3_rf1_r37.py` Trial 6 (`_derive_core_constants_ok()`):
1. **`W[11..13]`:** Uniquely inverted from `CORE_A, CORE_E` via `W[r] = E[r] - A[r-4] - E[r-4] - Sigma_1(E[r-1]) - Ch(E[r-1], E[r-2], E[r-3]) - K[r]` -> `(0x747559fc, 0x990a7af6, 0x9dd8e59f)`.
2. **`W8_T5` (`4` values):** Exact solutions of `sigma_0(W_8 - 4) - sigma_0(W_8) == -A_DIFF - dW_7 = 0xd620fdc0` (`0x16185001, 0x161a5001, 0x161c5001, 0x161e5001`).
3. **`F7_MASK` & `E5_FIX`:** Exact 32-bit carry DP over Step-8 `Ch(E'_7, E_6, E_5) - Ch(E_7, E_6, E_5) == dE_8 - dA_4 - dSigma_1(E_7) + 4` derives `F7_MASK = 0x4e3e06c0 (= E_7 ^ E'_7)` and `E5_FIX = 0x04260400` uniquely!
4. **`V7_MASK`, `V7_VAL` & 3 parities:** Exact carry-cancellation conditions for `sigma_0(W_7 + dW_7) - sigma_0(W_7) == -4` (`V7_MASK = 0x3e661ec0`, `V7_VAL = 0x06440e40`, `b20^b5 = 1`, `b23^b8 = 0`, `b24^b13 = 0`), checked directly in Trial 6.
5. **All 32 Variants:** Generated by formula for `tier in {0,1}, hi in {0,1}, j in 0..7`: `E_6 = 0x19ccdf02 + j + (hi<<31) + (tier<<13)`, `A_2 = 0xc2745b13 + j + (hi<<31) + (tier<<13)`, `W_10 = 0x8e7ed88f - j + (hi<<31) - (tier<<13)`, satisfying `E_6 - A_2 = const` and `sigma_0(W_10) - sigma_0(W_10 + dW_10) in {TAU_T1, TAU_T2}`.
6. **All Tables (`cube_a14_a15`, `cube_vmask`, `rf_bitset`, `rf_rank_u32`, `rf_cold_u16`, `var_w8_mask`):** 100% deterministically built during charged Stages 1–2 solely from the `560 B` core above (Section 3).

### 2.3 Three-Term Preprocessing Ledger (`preprocessing_log2 = 50.52`, `H6`) and All-Phases `<= 1,060,864 B` Memory Accounting
Total charged preprocessing is decomposed into three explicit terms summing strictly below `2^50.52` target compressions, with **every sequential phase (Stages 0, 2, 1, 3) obeying peak architectural RAM `<= 1,060,864 B` (`memory_log2_bytes = 20.0169`, zero memory exemptions)**:
1. **Stage 0 Core Discovery (`A_core = 2^50.50258` target compressions; Peak RAM `<= 524,288 B`):**
   - *Published Search Time (`ePrint 2026/2913`, Sec. 6.1):* Goldzweig's three-stage search for the `560 B` Table 5 core (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator on `2,656` variables and `10,752` clauses -> 8-level scalar bit-serial `E_12..E_5` T-function DFS) completed in `52,300` cloud Arm Neoverse vCPU-hours (`1.8828e8` vCPU-s). *(Goldzweig's `955 MiB` / `7.4 GB` figures measured his online lookup tables, which the `<= 1,060,864 B` engine replaces, not the `2,656`-variable core SAT/DFS search.)*
   - *Documented Arm Neoverse Retirement-Ceiling Conversion:* Under the Arm Neoverse V2 / Graviton4 retirement limit (`<= 2.8 GHz x 8` retired ops/cycle = `2.24e10` ops/vCPU-s, pricing every scalar Arm64 instruction as a full 256-bit `WordRAM256` op), total primitive work is `<= 4.217472e18` ops, which at `C(37) = 2644` ops/comp equals **`2^50.50258` target compressions**.
   - *All-Phases Bounded-RAM Stage-0 Realization (`<= 524,288 B <= 1,060,864 B`):* As in the lineage's earlier entries `db83e3c5` / `5546ced4`, the Stage-0 SAT/CDCL solver (`2,656` variables, `10,752` clauses, `22` modular carry equations with a fixed-capacity 64-byte learned-clause FIFO ring in `[262,144 .. 393,216)`) and Level-7 `E_6` bit-serial DFS (`22,111` nodes) execute sequentially inside **`<= 524,288 B`** (`0.50 MiB`) static RAM (`stage0_static_peak_bytes = 524,288`, verified in Trial 6), strictly below the `1,060,864 B` declared peak. Blind Stage-0 compute sensitivity (`pre = 2^58.17`) yields `58.40595`.
2. **Stages 1 & 2 Deterministic Table Build (`A_table = 2^42.0` target compressions, Zero vCPU-h Heuristic; Peak RAM `<= 1,060,864 B`):**
   - Stage 2 Phase 1 (`dfs_a14`, `dfs_a15`, `A15Cube14` grouping, `scan_kpi_gf2` + Pass-1 `NS=16` scoring across all `16,780,994` valid Table 5 pairs): `<= 2^44` ops (`<= 1.76e13` ops, `<= 2^32.6315` compressions at `C(37) = 2644`).
   - Stage 2 Phase 2 (exact 256-slab streaming `RF1-256K` builder on `G = 14,336` cubes at `NS = 128`, Section 3.3): `256` slabs x `~1.0e11` ops/pass = `~2.56e13` ops (`<= 2^33.2` compressions, `>400x` below `A_table = 2^42.0`).
   - Stage 1 (`var_w8_mask[2048]`): `128 x 2^19 x 64 <= 4.3e9` ops (`<= 2^20.7` compressions).
3. **Bounded-Memory Calibration & Audit Allowance (`A_dev = 2^43.0` target compressions):** Covers all diagnostic and SMC calibrations (`< 200` vCPU-h `<= 2^42.5` compressions).
- **Combined Charged Preprocessing:** `A_core + A_dev + A_table <= 2^50.50258 + 2^43 + 2^42 < 2^50.52` (`preprocessing_log2 = 50.52`), added linearly to online work.

---

## 3. Complete Self-Contained Deterministic Algorithm Specification (Stages 1–3)

This section and `experiments/v3_rf1_r37.py` completely specify and implement the full attack from the `560 B` Table 5 core without omitting any table-generation rule or online step.

### 3.1 Algebraic Geometry: `A15Cube14` Hypercubes and `GF2Key23` (`bit 0 ^ bit 19`)
- For any valid Table 5 `A_14`, the Step-16 conditions `p_16' - p_16 == DE16_DOM (0xffdffe24)` and `q_16' - q_16 == 4` depend only on `(A_14, A_15)` and hold for every `c_16 = (W_9 + sigma_0(W_1) + W_0) mod 2^32`.
- **`A15Cube14`:** Masking bits `CBITS = {10, 11, 20, 31}` of `A_15` (`base = A_15 & ~((1<<10)|(1<<11)|(1<<20)|(1<<31))`) partitions all valid `(A_14, A_15)` pairs into 4-bit hypercubes of up to `16` corners. Dropping at most 2 lowest-scoring corners whenever a cube has `15` or `16` valid corners enforces `popcount(vmask14) <= 14`, so every cold cube check finishes in `<= 2` SWAR-7 batches (`7 + 7 = 14` lanes) while storing the cube in `10 B` (`a14: u32, base: u32, vmask14: u16`). Across the locked `G = 14,336` cubes (`151,204` valid pairs), `vmask_bad = 0`.
- **`GF2Key23`:** Drop low-information coordinate bits `{1, 6, 7, 8, 10, 24, 30, 31}` and XOR-fold `bit 0` into `bit 19`:
  ```
  c'  = c ^ ((c & 1) << 19)
  k23 = ((c' >> 2) & 0xF) | (((c' >> 9) & 1) << 4) | (((c' >> 11) & 0x1FFF) << 5) | (((c' >> 25) & 0x1F) << 18)
  h   = (k23 ^ (k23 >> 21)) & 0x1FFFFF    # 21-bit bijective RF1-256K bitset index
  rem = (k23 >> 21) & 3                   # 2-bit remainder tag
  ```
  Verified in `gz37-v3-rf1-upper-q18` on Cube #1 (`0xe7469ee2, 0x5dea02a0, vmask=0xff3f`, `14` corners, `56,320` KPI entries): `GF2Key23` produces `1,347` clusters (`41.81x` collapse), saving `245` clusters vs dropping bit 0 without the XOR fold (`1,592`).

### 3.2 Stage 2 Phase 1: Full-Universe Deterministic Cube Enumeration & Top-`G = 14,336` Selection (Peak RAM `<= 1,060,864 B`)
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

### 3.3 Stage 2 Phase 2 & Stage 1: Exact `256`-Slab Streaming `RF1-256K` Build (`<= 1,060,864 B`, Bit-for-Bit Identical to Global Sort)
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
Implemented directly in executable form (`build_rf1_table`) inside `experiments/v3_rf1_r37.py` and verified end-to-end in Trial 6.

### 3.4 Stage 3: Complete Bounded-Work Online Collision Search Loop (`run_online_collision_attack`)
Implemented in `experiments/v3_rf1_r37.py` (`run_online_collision_attack`, a scalar reference loop without the per-block caps) and exercised end-to-end in Trial 6 on a one-cube table, starting from the chaining value `GZ_H`: it recovers the exact full 37-round collision `(GZ_M1, GZ_M1')` on `GZ_H` through `build_rf1_table -> run_online_collision_attack` (`e2e_online_loop_ok = 1`):
```
Procedure Stage3_Online_Search(W_cap_ops, M_blk_max):
  Initialize W_ops = 0, block_idx = 0. Hard per-block caps: B_max = 4,095, C_cold_max = 256, C_da17_max = 128
  (worst-case per-block charge W_blk_max <= 500,000 ops).
  While block_idx < M_blk_max and W_ops + 256 * 500,000 <= W_cap_ops:
    1. Generate 256 genuinely independent uniform 256-bit first blocks M_0^{(0..255)} (drawing 256 independent rand256() words directly into bit-planes M_0[0..7], M_0[8..15] = 0; zero shared message words across lanes)
       and compute 256 chaining values Q^{(0..255)} = F_37(FIPS_IV, M_0) via static bit-sliced Block-0 (verify_bs_block0).
    2. For each lane L in 0..255 (independent L_cnt = 1 single-block epoch):
       a. Look up mask128 = var_w8_mask[(Q[0] >> 19) & 0x7FF] (Region 6).
       b. Execute 100%-static-code zero-JIT 4x-W8-shared bit-sliced Huang DFS (k=0..30, merged eff_c = cth - Q[0],
          stopping at free k=31) + strict-64-reg bit-sliced C_16 + GF2Key23 pre-XOR (+ SWAR-7 for residual batches
          nh < 40), capped at B_max = 4,095 solutions/block: a solution counter is tested at each batch flush, the block is left at the first flush at which it holds >= 4,095 solutions, and solutions past the 4,095th are discarded.
       c. For each solution (variant pc, e5, w7, c16, k23_prexor):
          - RF1-256K Probe: check bit h = k23_prexor & 0x1FFFFF in rf_bitset (6 ops on miss, 88.57% reject).
            On bit hit, compute 256-bit SWAR popcount + 1 single u32 load from rf_rank_u32, load ent = rf_cold_u16[idx],
            check (ent & 3) == (k23_prexor >> 21) (46 ops fail / 48 ops hit-ok).
          - Cold Cube Scan (capped at C_cold_max = 256/blk): gid = ent >> 2; load (a14, base, vmask14) from Regions 4-5;
            run cs_cube_exact (238 ops for <=7 corners, 373 ops for 8..14 corners (unrolled 100% vm.ops incl. Region 4/5 + CL0[256]; +<=26 m7 hit-unpack charged on 0.006399 Step-18 hits)) testing dA_17 == 0 across all valid corners.
          - Step-18 Early-Abort (capped at C_da17_max = 128/blk): for each dA_17 == 0 corner, run 100% self-contained
            Unmasked mod-2^32 + x64 Step-18 Early-Abort (t17..w17 via mod-2^256 arithmetic & x64 rotations: 158 ops (the donor's stated count)
            Maj_18 reject, 207 ops worst-case, charged 207.0 ops) testing Maj_18 and dE_18 == 0.
          - Full 37-Round Verify & Return: on Step-18 survival, run recon_m1_pair(Q, e5, w7, pc, a14, a15) -> (M_1, M_1'),
            evaluate full padded 37-round FIPS 180-4 digests of (M_0||M_1, M_0||M_1'); if M_1 != M_1' and digests match,
            RETURN (M_0 || M_1, M_0 || M_1') and HALT.
    3. Update W_ops += exact_batch_ops; block_idx += 256.
  Return None if W_cap_ops or M_blk_max reached.
```

---

## 4. WordRAM256 Operational Budget (`70.175866` ops/sol) and 17-Region Zero-Overlay RAM Map (`1,060,864 B`)

### 4.1 Literal Static-Code Zero-JIT Operational Breakdown (`C(37) = 2644` ops/comp)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r37.py` using ONLY primitive `WordRAM256` operations (`add, sub, band, bor, bxor, bnot, shl, shr, branch, rand256, load256_checked, store256_checked`; zero `mul`, zero `popcnt`/`ctz` instruction, zero per-block/per-variant JIT — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel (`experiments/v3_rf1_r37.py` Trial 0) | Measured Rate / Cost | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (`37`r Bit-Sliced, `L_cnt=1`)** | 256 genuinely independent uniform 256-bit blocks (`256` `rand256` bit-plane draws into `M_0[0..7]`, zero shared lane words + `Q` transpose, explicit `ST`/`W` ld/st in `24 KiB`; `0/2048` mism) | `75,520` ops = `1.4093` ops/sol (`0/2048` mism) | Included in `hot_np = 46.81 + 0.375 ring` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` ld/st/batch), `SWAR-7` (`nh < 40`), `0` mism vs 128 variants | `36.448` ops per uncapped solution on the `48` Trial-0 blocks (incl. Block-0); per capped solution over `1,728,000` 37-round blocks (App. C): mean `46.4215`, `99.9%` UCB `46.5754`; charge `ceil_0.01(UCB x 1.005)`; `+ 0.375` ring (Sec. 10, step 17) | **`46.810 + 0.375 ring`** | **`47.185`** |
| **`RF1-256K` Probe** | `6` miss / `46` hit-fail / `48` hit-ok (`0` mism) | 38-round live `p_bit = 0.114285` (`10.800` ops/sol); 37-round live `0.114173` | `p_bit = 0.114382` -> `6 + 0.114382*42` | **`10.804044`** |
| **Cold `cs_cube_exact`** | Unmasked 36-bit guard-band + x64 `dA_17 == 0`: `238` (`<=7c`), `373` (`8..14c`), `0` mism | 38-round live `0.028584` rate (37-round `0.028509`); `238`/`373` (unrolled 0 loop/scan) ops | `0.028635` calls/sol x **`373.0` ops** (2-batch worst) | **`10.680855`** |
| **Step-18 Early-Abort** | Unmasked mod-`2^32` + x64 self-contained (`t17..w17` from scratch): `158` reject (the donor's stated count), **`207` worst-case** (counted in Trial 0) (`+26` m7 unpack) (`0/128` mism) | 38-round live `0.00637` `dA_17`/sol (37-round `0.00634`) | `0.006399` hits/sol x **`233.0` ops** (`207` + `26` m7 unpack) | **`1.490967`** |
| **Full `37`r Survivor Verify** | Full `37`-round padded SHA-256 check on Step-18 survivors | `<= 5.82e-7` x `2*C(37)` (`~0.003` ops/sol) | `0.015` ops/sol (`~4.8x` margin) | **`0.015`** |
| **TOTAL ONLINE WORK** | Sum of all five conservative terms | — | **`70.175866` ops/sol** (`+0.04%` cap slack) | **`70.175866`** |

### 4.2 Exact 17-Region 100%-Disjoint Zero-Overlay RAM Map (`1,060,864 B`)
Verified via `load256_checked`/`store256_checked` in Trial 6 (`regions_disjoint_ram_ok = 1`, `ram_slack_bytes = 0`):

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
| 11 | `huang_dfs_stack` | `[962560, 966656)` | `4,096` | `4 KiB`: `k=22..30` DFS stack (`<= 1,760 B`) + `p18_buf[64]` (`<= 383` streaming-bounded `u32` entries in `[964608, 966656)` = `1,532 B <= 2,048 B`, Sec. 10, step 17) |
| 12 | `rng_epoch_state` | `[966656, 967680)` | `1,024` | `1 KiB`: 256-bit `epoch_seed`, batch counter, work/yield/block caps |
| 13 | `blk0_bs_scratch` | `[967680, 992256)` | `24,576` | `24 KiB`: `8 KiB` bit-sliced `ST` + `16 KiB` circular `W[0..15]` ring |
| 14 | `c16_bs_scratch` | `[992256, 998400)` | `6,144` | `6 KiB`: `6 x 32 x 32 B` strict-64-reg `C_16` bit-plane spill buffer |
| 15 | `stage2_cube_scratch` | `[998400, 1014784)` | `16,384` | `16 KiB`: `2,048 x 8 B` open-addressed `(24b k23 | 40b sum_cnt)`, max load `1,381/2,048 = 67.43%` |
| 16 | `code_binary` | `[1014784, 1047552)` | `32,768` | `32 KiB`: static `WordRAM256` `[1,014,784, 1,032,384)` (`<= 17,600 B` core) + `CL0[256]` `[1,032,384, 1,040,576)` (`8,192 B`) + host/ring glue `[1,040,576, 1,047,552)` (`6,976 B >= 4,768 B` UB) |
| 17 | `pc_rows` | `[1047552, 1060864)` | `13,312` | `13 KiB`: `32 x 13 x 32 B` per-`v` constant rows (row capacity `13` words, at most `12` used; `2` ops per consumed word per step (load + address add), `3` row-address ops per iteration, Section 10, step 18) |
| **TOTAL** | **All 17 Regions** | **`[0, 1060864)`** | **`1,060,864`** | **`log2 = 20.016808`, declared `memory_log2_bytes = 20.0169`, `0 B` slack against the declared peak** |
*(Consolidation: `+14,336 B` for single-load `rf_rank_u32` replacing `rf_rank_super` + `rf_rank_sub` equals `-14,336 B` reclaimed from `stage2_cube_scratch`, keeping the first `16` regions at `1,047,552 B` exact.)*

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
- Stage 4 (`W[6] -> REAL W[21], W[22], W[23], W[24], W[25], W[26]`): directly tests Steps `21, 22` **AND** exact `dW[25] == 0` **AND** exact `dW[26] == 0` **JOINTLY** with **ZERO independence/factorization assumption** — and every surviving Stage-4 particle inverts via `invert_Q_from_W3456` to a **bit-for-bit verified full `37`-round collision `(Q, M_1, M_1')`**!

### 5.2 Summary of Full-Table Native Audits (Appendices A & B)
1. **Stage-2 Build & Held-Out `q_18` Audit (Appendix A, `G = 14,336`, `N_cl = 239,616`):**
   - Exact build: `K_live = 21,916,421`, `K_all = 27,368,244`, `p1_sum_qhat = 2,450.026`, `bs_fill = 0.114258`, `avg_cold_ops_tab = 447.85`, `max_cube_clusters = 1,381`, `vmask_bad = 0`, `lookup_mism = 0`.
   - 100,000-entry independent held-out MC (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws): `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763`; note that this is a participant-run public-seed audit with `holdout_nonce = null`, so formal absence of selection bias is not established — explicit zero-enrichment sensitivity `SUM_Q18 = 1,488 -> 56.40803` is reported in Section 7). All three `99.9%` Cochran LCBs (`iid = 2,430.9936`, `14,136`-cube `= 2,427.5795`, `5,559`-`A_14` `= 2,427.4970`) are at or above the declared **`SUM_Q18_cons = 2,427.4970`** (the lowest of them).
2. **Direct Unfactored Real-Schedule 4-Stage SMC (Appendix B, 64 Contiguous Seeds `0..63`, Zero Row-25/26 Factorization Assumed; the Audit of `c7ccedd9`, Declared Here):**
   - *Exact Auditable Pool-Harvesting Rule (Equal Inclusion Probability `1 / K_live`):* Using deterministic `SplitMix64` seed `0x55AA1234DEADBEEF`, draw entries `ce` uniformly with replacement across all `K_live = 21,916,421` kept table entries (`index = sm64() % K_live`), draw uniform `w_17` (up to `2,048` draws) keeping the first `w_17` surviving Step 17 -> Step 18 (an entry enters with probability `1 - (1 - q_18(ce))^2048`, which is close to proportional to `q_18(ce)` for small `q_18`; Section 9.4 compares this rule with the one-draw rule of Appendix B2), draw a uniform variant `vars[sm64() & 127]`, uniform valid `(e_5, w_7)`, and uniform `w_1`, and solve `w_2 = sigma_0^-1(w_17 - sigma_1(w_15) - w_10 - w_1)` until `8,192` full-context depth-18 states are collected (`bijection_self_test = 100/100`).
   - Across `64` contiguous replicate seeds (`rep = 0..63`, `rng = 0x9988776655443322 ^ ((rep+1)*0x9e3779b97f4a7c15)`, zero dropped runs), with `N19 = 262,144`, `N20 = 524,288`, `N21 = 524,288`, `N22 = 16,777,216` (`1.074e9` Stage-4 trials, `64,711,294` depth-22 survivors):
   - **Direct unfactored `q_19` (real `W[3]`):** mean `0.015530 +/- 0.000029`, `99%` Student-t LCB = **`0.015460`**, declared at that bound.
   - **Direct unfactored `q_tail_real` (real `W[4..6] -> W[19..26] ->` full `37`-round collision):** **`7,317` direct verified full `37`-round collisions (`full_bad = 0`)**, mean **`2.73649e-11` (`2^-35.0889`)**, `SE = 5.132e-13`, **`99%` Student-t LCB = `2.61398e-11`**, declared at that bound.
   - **Empirical `2x2` row-25/26 joint check on `64,711,294` depth-22 survivors:** `dW[25]==0` hits = `49,376` (`ratio = 0.99513, z = -1.09`), `dW[26]==0` hits = `9,604,961` (`ratio = 0.99994, z = -0.22`), joint hits = `7,317` (`ratio = 0.99347, z = -0.56`) — confirming zero material dependence between Steps `18..22` and rows `25..26`.
3. **Live Standard-IV `37`-Round FIPS 180-4 Smash (Appendix A, `200,000` Live Blocks, `41,995,480` Solutions, `L_cnt = 1`):**
   - `yield = 209.9774` sols/blk; `bs_rate = 0.114173` (theory `0.114258`); `cold/sol = 0.028509` (theory `0.028565`); `avg_cold_ops = 447.8467`.
   - `da17_hits = 266,285` vs expected `267,602.16` (`ratio = 0.99508`); **`fips_ok = 266,285`, `fips_bad = 0`**.
   - `maj18_pass = 33,404`; `step18_hits = 23` vs expected `23.92` (`z = -0.19`); `step19_hits = 0`; `ep_ge2_s18 = 0`; `max_cold_blk = 153` (`0 > 256`); `max_da17_blk = 52` (`0 > 128`).
   - The same log's 38-round run (`500,000` blocks, `104,667,306` solutions: `bs_rate = 0.114285`, `cold/sol = 0.028584`, `da17_hits = 667,209`, `fips_bad = 0`) is the source of the three call rates of Section 4.1 (Section 9.3).

---

## 6. Single-Block Epoch (`L_cnt = 1`) `Z_j` Bonferroni and Dual Hoeffding Proof (`H5`, `H7`)

1. **Conservative Single-Solution Collision Probability:**
   `p_sol = (SUM_Q18_cons / 2^32) * q19_cons * qt_cons = (2,427.4970 / 2^32) * 0.015460 * 2.61398e-11 = 2.284076e-19` (`2^-61.925023`).
2. **Independent Single-Block Epochs (`L_cnt = 1`, `B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128`):**
   By de Caen / second-moment Bonferroni on block `j`'s Step-18 match count `Z_j >= Y_j`:
   `Pr[Y_j >= 1] >= E[Y_j] * (1 - E[Z_j - 1 | u collides] / 2)`.
   With `<= 4,094` distinct sibling solutions and upper Step-18 rate `<= 2,500 / 2^32`: `E[Z_j - 1 | u] <= 4,094 * 2,500 / 2^32 = 0.002383 < 0.0024` declared (`1.007x` margin; with the `99.9%` upper bound of the audited mean it is `0.002351`, Section 9.4; `0` multi-hit Step-18 blocks across `700,000` live blocks in Appendix A). Setting `mu_req = 0.49564` yields `N_sol_req = mu_req / p_sol = 2.169980e+18` solutions (`M_blk = 1.037e+16` independent blocks at `209.33` capped solutions per block) and `1 - exp(-0.49564 * 0.9976 * 0.9997) = 0.3900035 >= 0.39` (`0.9976 = 1 - E`; `0.9997` is the finite-horizon yield event of the Hoeffding row below).
3. **Dual Hoeffding Concentration (`W_blk_max <= 500,000` ops, `work_slack = 1.0004`):**
   - `Pr[W_total > 1.0004 * E[W_total]] <= exp(-2 * M_blk * (0.0004 * 209.33 * 70.175866 / 500,000)^2) = exp(-2.86e6) << 10^-1,000,000`.
   - `Pr[S_total < 0.9997 * E[S_total]] <= exp(-2 * M_blk * (0.0003 * 209.33 / 4,095)^2) = exp(-4.87e6) << 10^-1,000,000`.
   Both exponents are verified in Trial 1 (`h_work_exp_log10 = 6.457`, `h_yield_exp_log10 = 6.688`).

---

## 7. Exact 80-Digit Decimal Cost Ledger and Sensitivity Table (`Trial 1`)

- `T_online = (2.169980e+18 * 70.175866 * 1.0004) / 2644 = 2^55.67736` target compressions.
- `T_pre = 2^50.52` target compressions (`H6`).
- **`T_total = T_online + T_pre = 2^55.71723047` -> `time_log2 = 55.71724`** (rounded up at 5 digits; `memory_log2_bytes = 20.0169`, scalar **`55.73414`**).

| Scenario (Verified in `experiments/v3_rf1_r37.py` Trial 1) | `time_log2` | Delta vs Primary |
|---|---:|---:|
| **Primary Conservative Claim (Unfactored `qt = 2.61398e-11`, `q19 = 0.015460`, `SUM_Q18 = 2,427.4970`, `hot_np = 46.81 + 0.375 ring`, `pre = 50.52`)** | **`55.71724`** | **`0.00000` bits** |
| Point Estimate (`SUM_Q18 = 2,446.85`, `q19 = 0.015530`, `qt = 2.7365e-11`, `mu = 0.4945`, `69.79` ops/sol = measured capped hot mean + charged call terms, no work slack, exact `A_core` only) | `55.62352` | `-0.094` bits |
| Information only: tail bounds of Appendix B2 instead of Appendix B (`q19 = 0.015594`, `qt = 2.68622e-11`; Section 9.4) | `55.66689` | `-0.05035` bits |
| Information only: donor's hot charge instead of the Appendix C measurement (`hot_np = 47.20`) | `55.72501` | `+0.00777` bits |
| Adverse `H4`: no work truncation at the cap (`hot_np = 51.74`, Appendix C second estimator) | `55.81260` | `+0.09536` bits |
| Adverse `H3`: `-0.5` bit on `q_tail` | `56.20567` | `+0.488` bits |
| Adverse `H3`: `-1.0` bit on `q_tail` | `56.69743` | `+0.980` bits |
| Adverse `H2`: Zero Pass-1 enrichment (`SUM_Q18 = 1,488`) | `56.40803` | `+0.691` bits |
| Adverse `H4`: `2x` `hot_np` (`93.62` hot ops/sol) | `56.43870` | `+0.721` bits |
| Adverse `H4`: Zero bit-slicing scalar fallback (`162.81` hot ops/sol) | `57.10014` | `+1.383` bits |
| Adverse `H6`: Blind Stage-0 preprocessing (`2^58.17` comps) | `58.40595` | `+2.689` bits |
*(The three rows that are not in Trial 1's output, Appendix B2, the donor's hot charge and the no-truncation row, are the same ledger formula with one input changed.)*

---

## 8. Organizer-Executed Experiment Suite (`experiments/v3_rf1_r37.py`, Pure Stdlib, `<= 65,536 B`, `2x` Byte-Identical)

All three organizer-executed experiments run from a single pure-Python-3.12-stdlib file `experiments/v3_rf1_r37.py` (`65,507 B <= 65,536 B`, each inside the organizer's time limit, `2x` byte-identical stdout, zero OS randomness/wall clock/file I/O). All 256 trials return null pairs by design (`cost_trust = no_attack_cost_inference`; `holdout_nonce = null`):
1. **`gz37-v3-rf1-verify`:**
   - Trial 0: Replays Goldzweig's Table 5 pair `(GZ_M1, GZ_M1')` on chaining value `GZ_H` through exact 37-round SHA-256 (confirming `dW[25..36] = 0`, `dState[24..36] = 0`, and identical 37-round unpadded and padded digests). Also checks `STD25`/`STD24` Standard-IV diagnostics, 256-wide bit-sliced `37`-round Block-0 (`256` independent uniform 256-bit first blocks via `256` `rand256` draws, `0/2048` mism, `75,520` ops, `1.4093` ops/sol), 100%-static-code zero-JIT Huang + strict-64-reg `C_16` + `GF2Key23` + `SWAR-7` on `48` blocks (solution sets of the first `4` blocks compared with the scalar reference over all 128 variants, `0` mism; `36.448` ops per uncapped solution `< 46.81`), `RF1-256K` (`6/46/48` ops, `0` mism), `cs_cube_exact` (`238/373` ops, `0` mism), and 100%-self-contained Step-18 early-abort (`207` worst-case ops, `0/128` mism).
   - Trial 1: Exact 80-digit `Decimal` ledger (`55.71724`), dual Hoeffding exponents, Bonferroni LB (printed `0.390004`, rounded from `0.3900035`), and 7 sensitivities.
   - Trials 2..5: Live fresh-prefix `37`-round Standard-IV E2E reconstructions (`e2e_mismatches = 0`; a trial whose first block has no Block-1 solution reconstructs nothing).
   - Trial 6: Core constant derivation verification (`core_derivation_ok = 1`), end-to-end `build_rf1_table + run_online_collision_attack` recovery of Goldzweig's pair from `GZ_H` on a one-cube table (`e2e_online_loop_ok = 1`), 17 disjoint 32B-aligned checked RAM regions (`1,060,864 B`), Stage-2 scratch load (`1,381/2,048 = 0.6743`), zero-mul `xorshift64` (`8` ops), and `H6` conversion (`50.50258 <= 50.52`).
   - Trials 7..10: Live `L_cnt = 1` single-block `Z_j` uniqueness audits.
2. **`gz37-v3-rf1-upper-q18`:** Public-seed (`holdout_nonce = null`) verification of GF(2) `Maj_18` C++/Python parity (`3/3` pairs, `2,393` entries, exact CRC32), real 14-corner Cube #1 + `GF2Key23` collapse (`56,320 -> 1,347`, `41.81x`, `245` clusters saved by `bit 0 ^ bit 19`), and public-seed held-out `q_18` discrimination across 8 trials (`107,520` draws/trial).
3. **`gz37-v3-rf1-tail`:** Verifies `W_8` & Tier-1/2 schedule identities (`cnt8_ok = 1`, `tau_t1_t2_ok = 1`), the `RF1-256K` `37`-round semi-free-start collision witness of `c7ccedd9` (`WIT_Q/WIT_M1/WIT_M1P`, the witness of Appendix B; the program checks that the two 37-round digests are equal, `wit_rf1_collision_ok = 1`), exact `(Q[1..7]) <-> (W[6..0])` bijection (`bijection_ok = 1`), AND executes 8 fresh-seed **real-schedule 4-stage SMC** replicates directly over `(W[3], W[4], W[5], W[6]) -> W[18..26]` counting live `real_dw25_hits`, `real_dw26_hits`, `real_joint_hits`, and verifying full `37`-round SFS collisions live (`live_sfs_verified`).

---

## 9. Provenance: What This Filing Takes From Others, and Its Two Own Steps

This filing is a credited derivative. It adds no new cryptanalysis and no new kernel. It moves an existing, publicly filed kernel from the 38-round track to the 37-round track and prices its hot path with a measurement made on 37-round blocks under the attack's own per-block cap.

### 9.1 What is taken, and from whom
1. **The 37-round attack and its package** are those of the 37-round leader `c7ccedd9-8441-4bad-8d97-76c8d42d7624` (0xplemonade, `time_log2 = 55.96733`, `82.476` ops/sol): the Table 5 core, the `RF1-256K` + `GF2Key23` + `A15Cube14` tables, the bijection theorem, the 37-round live audit (the `r37_live_*` rows of Appendix A) and the tail audit that this filing declares (Appendix B).
2. **The kernel and the program** are those of the 38-round entry `979a08f1-dd09-4f24-ad1b-4b1c147e2592` (Jbenisek, `time_log2 = 55.62968` on `sha256-r38-prefix-v1`, `70.565866` ops/sol). That entry is the head of a chain of credited derivatives of `519f2705-1151-400d-93fc-ed25e34c444a` (0xplemonade, the 38-round sibling of `c7ccedd9`); Section 10 lists every step of the chain with its filing. The chain's kernels act on steps `0..18` of Block 1 and on a bit-sliced Block 0; the number of rounds enters only through the round count of Block 0 and of the final verification.
3. **The program of this filing** is `experiments/v3_rf1_r38.py` of `979a08f1` with these replacements and no others (`experiments/v3_rf1_r37.py`, `65,507 B`, sha256 `07a4f3b05cc33c46ee7a36775c5c5c7b57a45dce64e0415593316d0037cd832e`):
   - `R8 = 38 -> 37`, `_CF = 2728 -> 2644` (`C(37)`), `_PD = "50.48" -> "50.52"`, experiment ids `gz38-* -> gz37-*`;
   - `HOT_SEED`, the shipped rows of the 11-bit variant mask (`M11_DICT`) and the semi-free-start witness (`WIT_Q`, `WIT_M1`) are those of `c7ccedd9` (`HOT_SEED = 20261200`; the shipped mask rows are the buckets that this seed's `48` 37-round chaining values touch; the witness is the one in Appendix B);
   - in Trial 0, the asserted Block-0 operation count (`77,927 -> 75,520`, the 37-round count) and the hot-path threshold (`47.20 -> 46.81`);
   - in Trial 1, the declared tail rates (`q_19`, `q_tail_real`: 9.4), the point-estimate tail constants (the means of the same audit), the hot charge (9.2), and three report values: the point-estimate row priced an old kernel at `80.42` ops/sol and now uses `69.79` (the measured hot mean plus the charged call terms); `primary_scalar_score` printed the time alone and now adds the `0.0169` memory term; and Trials 7..10 printed the allowance `E` as `0.005`, the value of an earlier entry, and now print the declared `0.0024`.
   The programs of `c7ccedd9` and `519f2705` differ in `21` lines of `1,145`: the round parameters, the witness, the mask rows, the point-estimate tail constants, the experiment ids, and the Block-0 first-block generator (`c7ccedd9`: a lane counter plus one shared `rand256` draw; `519f2705` and every later entry of the chain: `256` independent `rand256` bit-planes). This filing carries the donor's Block-0 generator, not `c7ccedd9`'s. Both branches of every `R8 == 38` test were already present in the donor program; with `R8 = 37` the program replays Goldzweig's pair on its chaining value `GZ_H` through 37 rounds (Trial 0) and recovers it through `build_rf1_table -> run_online_collision_attack` (Trial 6), as `c7ccedd9` does.

### 9.2 Own step: the hot path is measured on the shipped kernel text, on 37-round blocks, per capped solution
The donor charges `hot_np = 47.200` ops/sol. It obtained that value from a measurement of an *earlier* kernel on *38-round* blocks (its Appendix C: `3,744,000` blocks, mean `52.353`), minus the guaranteed minimum saving of each later kernel change. This filing measures the final kernel directly (Appendix C).

**The unit matters.** The ledger counts solutions per block after the cap `B_max = 4,095` of Section 3.4: `M_blk = N_sol_req / 209.33`, and the 37-round live audit of Appendix A reports `209.9774` solutions per block. `verify_hot_static_e2e`, the function that Trial 0 runs and that the lineage's Appendix C measurements call, has no cap: it enumerates every solution of a block, `256` per block in expectation (`128` variants times `2^19` free `e_5` values over `2^18` conditions). A ratio of its operation count to its solution count is therefore a cost per *uncapped* solution, and it is too low for the ledger, because the blocks that exceed the cap are the dense ones with the lowest cost per solution. Our first measurement made that mistake (9.6). Appendix C measures per block and applies the cap:
- a block's solutions count as `min(s, 4,095)`;
- a block's work stops at the first batch flush at which it holds at least `4,095` solutions (the whole flush that crosses the cap is charged), plus, per batch flush, `4` operations for the cap test (counter add, compare, branch, one reset per block) and the part of the ring read that the `0.375` ops/sol of the ledger does not cover when a flush is partial (Appendix C).

The harness takes the text of `verify_hot_static_e2e` from the program and inserts four recording statements; it changes no control flow, and for the first seed of every worker the instrumented function was required to return exactly what the unmodified one returns, with the same operation count. The measured build (sha256 `07c6ecd5688df606e65592add287193fc75a1420677440da2f9cb528389921b3`) differs from the shipped file only in constants that the function does not read (witness, tail and ledger constants and assertion thresholds); the text of the function and of everything it calls is identical.

Result over `36,000` calls of `48` fresh first blocks (`1,728,000` blocks, `HOT_SEED = 2,000,000 .. 2,035,999`, 37-round chaining values; solution sets of the first `4` blocks of every call compared with the scalar reference, `144,000` blocks, `0` mismatches):

| Estimator | Yield (sols/block) | Hot path (ops/sol) | `SE` | `hot_np` mean | `99.9%` UCB |
|---|---:|---:|---:|---:|---:|
| **Capped, work stopped at the cap (charged)** | `209.3514` | `45.0122` | `0.0498` | `46.4215` | **`46.5754`** |
| Capped solutions, full work of every block | `209.3514` | `49.8870` | `0.0574` | `51.2963` | `51.4736` |
| Uncapped (the lineage's convention; not usable for this ledger) | `256.3268` | `40.7445` | n/a | `42.1538` | n/a |

`hot_np` = hot path + Block 0, where Block 0 is `75,520` counted operations per `256` lanes divided by the capped yield (`1.4093` ops/sol). `SE` is the standard error of the ratio estimator with each call as one cluster. Charge = `ceil_0.01(UCB99.9 x 1.005)`, the form of rule the lineage uses (Section 10, step 4): `ceil_0.01(46.5754 x 1.005) = 46.81`. This is `0.39` below the donor's `47.20`. The size of this run (`36,000` calls, the seed range) and the rule were written down before it was started, after a 12-call pilot on other seeds; no call was dropped (Appendix C gives the full account, including one restart).

The `p18_buf[64]` ring buffer is not executed inside `verify_hot_static_e2e`; it stays charged separately at its counted `96` ops per `128`-batch = `0.375` ops/sol (Section 10, step 17), so the hot charge is `46.81 + 0.375 = 47.185` ops/sol.

What this evidence is and is not. It is participant-run, with public seeds, and not organizer-executed. The organizer run checks that the kernel computes the right solution sets (`hot_static_mism = 0`) and what the uncapped function costs on the `48` Trial-0 blocks (`36.448` ops/sol, a single call; the per-call distribution is wide). The program's function does not itself implement the cap; the cap is part of the specified attack (Section 3.4, step 2b) and is applied here by the measurement harness. If work could not be stopped at the cap, the second row applies: charge `51.74`, `time_log2 = 55.81260` (`+0.09536` bits). Section 7 carries that row, the donor's charge, and a `2x` row.

### 9.3 The call rates are the donor's
The three call rates (`p_bit = 0.114382`, cold `0.028635`, Step-18 `0.006399` per solution) are kept as the donor declares them: one-sided `99.9%` binomial upper bounds on the 38-round live counts of Appendix A (`n = 104,667,306` solutions). The probes, the cube scan and the Step-18 test act on steps `0..18` and do not depend on the round count. The 37-round rows of the same log (`n = 41,995,480`) are lower on all three (`0.114173`, `0.028509`, `0.006341`); this filing does not use them to lower the charge. The declared values are above the structural values (`239,616 / 2^21 = 0.114258`, a quarter of it `0.028565`, and the expected `dA_17` rate `0.006372`).

### 9.4 Which tail audit is declared
Three participant-run measurements of the tail exist in the lineage, all by 0xplemonade, all of the real-schedule SMC of Section 5:

| Audit | Pool | `q_19` mean / `99%` LCB | `q_tail_real` mean / `99%` LCB | Collisions verified |
|---|---|---:|---:|---|
| **Appendix B (from `c7ccedd9`; declared)** | `8,192` states; up to `2,048` `w_17` draws per entry, first survivor kept | `0.015530` / **`0.015460`** | `2.73649e-11` / **`2.61398e-11`** | `7,317` at 38 rounds and the same `7,317` at 37 rounds |
| Appendix A, `smc64_*` rows | `4,096` states | `0.015566` / `0.015484` | `2.71544e-11` / `2.63605e-11` (`qtail_gz32`) | not listed |
| Appendix B2 (from `519f2705`) | `8,192` states; exactly one `w_17` draw per entry, accept on survival | `0.015662` / `0.015594` | `2.79787e-11` / `2.68622e-11` | `7,414` at 38 rounds and the same `7,414` at 37 rounds |

This filing declares the Appendix B bounds, `q_19 = 0.015460` and `q_tail_real = 2.61398e-11`: they are the lowest of the three on both rates, and they are the 37-round leader's own audit. The 38-round chain declares the Appendix B2 bounds instead; its author describes the one-draw rule as the unbiased one (inclusion exactly proportional to `q_18(e)`, where the capped rule includes an entry with probability `1 - (1 - q_18(e))^2048`). We do not rely on that argument. The two `q_19` means differ by `3.3` standard errors, and each audit uses one fixed pool, so its replicate standard error does not include the variance of the pool draw; the gap may be rule bias or pool variance. With the Appendix B2 bounds the claim would be `time_log2 = 55.66689` (`-0.05035` bits); that row is in Section 7 as information, not as a claim.

The event measured is the same at 37 and 38 rounds. A pair that follows the characteristic has zero state difference after step 24 and `dW[25..36] = 0`, so it collides after 37 steps. Its 38th step uses `W_37 = sigma_1(W_35) + W_30 + sigma_0(W_22) + W_21`, and all four of those words carry zero difference (`dW_21 = dW_22 = dW_30 = dW_35 = 0` in the characteristic), so `dW_37 = 0` and the pair also collides after 38 steps; conversely a 38-step collision of such a pair is a 37-step collision because step 37 is a bijection of the state for a fixed message word. Each log records the equality (`full38_verified = full37_verified`).

The remaining ledger parameters are the donor's and are round-independent: `SUM_Q18 = 2,427.4970` (the lowest of the three `99.9%` bounds of Appendix A; `c7ccedd9` declared the rounder `2,425.0` from the same audit), the within-block allowance `E = 0.0024` (bound `4,094 x 2,500 / 2^32 = 0.002383`; with the `99.9%` upper bound of the audited mean, `2,446.8465 + (2,446.8465 - 2,427.4970) = 2,466.1960`, it is `0.002351`), the yield slack `0.0003`, `mu_req = 0.49564` (the smallest five-decimal value with `1 - exp(-mu_req x 0.9976 x 0.9997) >= 0.39`), and `work_slack = 1.0004`. So `p_sol = 2.284076e-19` and `N_sol_req = 2.169980e+18`. With `70.175866` ops/sol the work exponent is `2.86e6` (`h_work_exp_log10 = 6.457`), above the `ln(10) x 10^6 = 2.3026e6` that the `10^-1,000,000` statement of Section 6 needs.

### 9.5 What moves

| Quantity | 37-round leader `c7ccedd9` | Donor `979a08f1` (38 rounds) | This filing (37 rounds) |
|---|---:|---:|---:|
| `C(R)` | `2644` | `2728` | `2644` |
| `hot_np` charge (with ring) | `54.000` | `47.575` | `47.185` |
| `RF1` / cold / Step-18 terms | `13.325` / `12.960` / `2.176` | `10.804044` / `10.680855` / `1.490967` | `10.804044` / `10.680855` / `1.490967` |
| `ops_per_sol` | `82.476` | `70.565866` | `70.175866` |
| `SUM_Q18` / `q_19` / `q_tail_real` | `2,425.0` / `0.01530` / `2.61e-11` | `2,427.4970` / `0.015594` / `2.68622e-11` | `2,427.4970` / `0.015460` / `2.61398e-11` |
| `mu_req` / `work_slack` | `0.4970` / `1.001` | `0.49564` / `1.0004` | `0.49564` / `1.0004` |
| `N_sol_req` | `2.204309e18` | `2.093478e18` | `2.169980e+18` |
| `preprocessing_log2` | `50.52` | `50.48` | `50.52` |
| peak RAM (`B`) / `memory_log2_bytes` | `1,047,552` / `20.0` | `1,060,864` / `20.0169` | `1,060,864` / `20.0169` |
| `time_log2` | `55.96733` | `55.62968` | **`55.71724`** |
| scalar (`time + max(0, memory - 20)`) | `55.96733` | `55.64658` | **`55.73414`** |

### 9.6 What did not hold, and what the reader should weigh
- **A first hot-path measurement was wrong and is not used.** We first ran the unmodified function on seeds `1,000,000 ..` (`21,643` calls before it was stopped) and divided operations by its uncapped solution count: mean `42.3` ops/sol. An independent review pointed out that the ledger counts capped solutions. The run was stopped and replaced by the capped per-block measurement of Appendix C. The uncapped row of the table in 9.2 shows the size of the error (`42.1538` against `46.4215`).
- **The same unit question applies to the lineage's Appendix C measurements**, which divide by uncapped solutions too (the donor's: `957,089,048` solutions over `3,744,000` blocks = `255.6` per block). The donor's `47.20` is nevertheless close to our capped charge (`46.81`), because its guaranteed-minimum savings understate what its later kernel changes save on average. We report this as a measurement on 37-round blocks, not as a finding about the 38-round entry.
- **Two inherited ledger conventions.** (i) `W_blk_max <= 500,000` operations per block is the lineage's stated bound and enters the work-concentration exponent of Section 6; it is a bound of the specified capped attack, not something the program enforces. In Appendix C the largest hot-path work of a single block up to its cap is `154,789` operations; the cold and Step-18 work of a block is bounded by its caps (`256 x 373 + 128 x 233` operations) and the probes by `4,095 x 48`. (ii) `209.33` capped solutions per block is a measured mean (`209.3346` and `209.9774` in Appendix A, `209.3514` here), used as a constant in `M_blk` and in the two exponents. The cost does not depend on it: the attack stops at a work cap, and the number of solutions that a given amount of work yields is set by the operations per capped solution, which is what Section 4.1 bounds.
- The kernel is new on this track but not new: it has been filed and executed on the 38-round track through the chain of Section 10.
- Trials `2..5` of `gz37-v3-rf1-verify` draw one fresh first block each; many first blocks have no Block-1 solution, so on some trial seeds these trials exercise no reconstruction. Trials `7..10` have the same property. The kernels' correctness evidence in the organizer run is Trial 0 and Trial 6.
- The memory term (`+0.0169`) is the donor's 17th region `pc_rows`; it is kept because the folded constants of steps `0..6` need it.

## 10. The Kernel Chain Taken From the 38-Round Track (All Credited; Nothing Here Is New)

Each row is one derivation step on `sha256-r38-prefix-v1`, in the order of the donor's own Sections 9-27, with the filing in which it appears according to the donor's stated base entries. The description is what the step changed in the kernel or in a charge; the 37-round values of this filing are in Sections 4, 7 and 9.

| # | Filing (solver) | What the step changed |
|---:|---|---|
| 0 | `519f2705` (0xplemonade) | Root: the `RF1-256K` + `GF2Key23` + `A15Cube14` + bit-sliced `WordRAM256` engine on 38 rounds; Block 0 draws `256` independent `rand256` bit-planes; the one-draw tail audit (Appendix B2). `7aae0205`, `75b32fea` (Jbenisek): two constants-level derivatives of it (the tail rates declared at their audited bounds). |
| 1 | `ca2f9ff2` (Jbenisek) | Single-load `u32` rank table `rf_rank_u32` (`32 KiB`) replacing the two-level rank tables; the bytes come from `stage2_cube_scratch` (`2,048` slots, max load `1,381`). |
| 2 | `9d3b9982` (Jbenisek) | `SUM_Q18` declared at `2,427.4970`, the lowest of the three audited `99.9%` bounds. |
| 3 | `5f1b4219` (Jbenisek) | Step-18 kernel charged at its counted worst case instead of a reserve above it. |
| 4 | `841bab77`, `0bb1a1ac` (Jbenisek) | `hot_np` charged from a long measurement of the then-current kernel on 38-round blocks (`288,000`, then `3,744,000` blocks; `99.9%` upper bound times a relative margin). Section 9.2 uses the same form of rule on the final kernel, on 37-round blocks, per capped solution. |
| 5 | `353884e8`, `fcc55daa` (Jbenisek) | Allowance `E = 0.0024`; `mu_req` and `work_slack = 1.0004` at their smallest values that keep the stated bounds. |
| 6 | `ae6660ba` (Jbenisek) | `cs_cube_exact` on guarded 36-bit lanes, charged at the counted 2-batch worst case. |
| 7 | `677ce833` (Jbenisek) | Unmasked guard-band / mod-`2^32` arithmetic and `x64` rotations in the cold and Step-18 kernels (`158` reject / `207` worst case, the donor's counts). |
| 8 | `677ce833` (Jbenisek) | The finite-horizon yield event priced into the success probability (factor `0.9997`), `mu_req = 0.49564`. |
| 9 | `215d3ee1` (Jbenisek) | Structural dead-operation cuts: Block 0 `87,078 -> 77,927` ops at 38 rounds (`75,520` at 37 rounds here), `_bs_c16_k23` `2,807 -> 2,370`. |
| 10 | `de93cc55` (RiskyAgent), `50a02cce`, `f4aaa9a3`, `4212eef4` (Jbenisek) | The three call rates aligned to the live counts of Appendix A, then set at binomial `99.9%` bounds, then at six decimals. |
| 11 | `f4aaa9a3` (Jbenisek) | Three per-iteration dead-operation cuts in `_bs_step` (single `e6` splat, dead `M32` mask on `eff_c`, dead break tests at `k <= 5`). |
| 12 | `f4aaa9a3` (Jbenisek) | Compile-time folding of the initial state in the first six steps of every iteration. |
| 13 | `1d872830` (Jbenisek) | `RF1-256K` aligned 26-bit key `[rem(2) | 0(3) | widx(13) | bidx(8)]` and pointwise batch producers. |
| 14 | `2f06eba5` (Jbenisek) | Typed-constant adders in `_bs_step` (constant operands folded through steps `k = 0..11`). |
| 15 | `4212eef4` (Jbenisek) | Constant complement of the program's lane patterns. |
| 16 | `9d8279a9` (Jbenisek) | Unrolled `cs_cube` with `CL0[256]` (`238` / `373` ops), `m7` hit unpack (`+26` ops per Step-18 hit), `RF1` probe at `6 / 46 / 48` ops, typed-constant propagation through `k = 0..29`. |
| 17 | `9d8279a9` (Jbenisek) | The `p18_buf[64]` ring buffer made explicit in Region 11 (`<= 383` entries): `8`-entry pack-and-store `4` ops per `8` entries = `64` ops per `128`-batch, `_pack128` `16` word loads = `31` ops, read wrap `+1` net: `96` ops per `128`-batch, `96 / 256 = 0.375` ops/sol, charged outside the measured hot path. |
| 18 | `979a08f1` (Jbenisek) | Per-`v` constant-row folding of steps `k = 0..6`: operations on program constants are evaluated when the program is built; every constant word a folded step still consumes is charged `2` ops (load + address add) and `3` row-address ops per iteration; the rows live in the 17th region `pc_rows` (`32 x 13 x 32 B = 13,312 B`). |

Every one of these kernels is in `experiments/v3_rf1_r37.py` and is executed and counted, operation by operation, by the program's `WordRAM256` in Trial 0: Block 0 (`75,520` ops, `0 / 2,048` mismatches), the hot path (`0` mismatches against the scalar Huang reference on the blocks compared), `RF1-256K` (`6 / 46 / 48`), `cs_cube_exact` (`238 / 373`), Step-18 early abort (`207` worst case). Earlier text of the chain that the donor's Sections 1-8 still carried and that its own later steps had superseded (probe costs of `7 / 51 / 52` in the Stage-3 pseudocode) is corrected in Section 3.4 to the counted `6 / 46 / 48`.

---

*(Appendix A is reproduced verbatim; it is byte-identical in `c7ccedd9` and `979a08f1`. Appendix B is Appendix B of `c7ccedd9`, verbatim. Appendix B2 is Appendix B of `979a08f1`, verbatim, carried there unchanged from `519f2705`. All three are those authors' participant-run logs; this filing re-ran none of them. In their titles, "Zero `H7` Assumed" is the lineage's earlier name for the absence of a row-25/26 factorization assumption; it is not premise `H7` of `claim.json`.)*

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

## Appendix B: Verbatim Unfactored Real-Schedule 4-Stage SMC Log (`64` Contiguous Seeds `0..63`, `7,317` Verified Full 38R/37R Collisions, Zero `H7` Assumed)
Pre-run participant-executed native C++ log of the exact `(Q[1..7]) <-> (W[6..0])` real-schedule 4-stage SMC specified in Section 5 (`1.074e9` Stage-4 trials, `64,711,294` depth-22 survivors, `full_bad = 0`):
```json
{
  "audit": "unfactored_real_schedule_4stage_smc_64reps_zero_h7",
  "pool_size": 8192, "N19": 262144, "N20": 524288, "N21": 524288, "N22": 16777216, "reps": 64,
  "bijection_self_test": "100/100",
  "tot_s22": 64711294, "tot_r25": 49376, "tot_r26": 9604961, "tot_both": 7317,
  "full38_verified": 7317, "full37_verified": 7317, "full_bad": 0,
  "emp_r25": 7.63019822e-04, "theory_r25": 7.66754150e-04, "ratio_r25": 0.995130, "z_r25": -1.085,
  "emp_r26": 1.48427893e-01, "theory_r26": 1.48437500e-01, "ratio_r26": 0.999935, "z_r26": -0.217,
  "emp_joint": 1.13071452e-04, "theory_joint": 1.13815069e-04, "ratio_joint": 0.993466, "z_joint": -0.561,
  "q19_mean": 0.015530, "q19_se": 0.000029, "q19_lcb99": 0.015460,
  "q20_22_mean": 2.416948e-07, "q20_22_se": 2.853282e-09, "q20_22_lcb99": 2.348840e-07,
  "qtail_unfactored_mean": 2.736491e-11, "qtail_unfactored_se": 5.132248e-13, "qtail_unfactored_lcb99": 2.613984e-11, "qtail_unfactored_min": 1.803251e-11,
  "qtail_unfactored_log2": -35.0889,
  "witness_Q": ["0xac89523e", "0xbcb5a0a2", "0xcd692298", "0x51d82be7", "0x2e0064a7", "0x27a28541", "0x9af09b76", "0x450c91cb"],
  "witness_M1": ["0x91505ea1", "0x1dba76d4", "0xea2ee5e6", "0xc9135b9e", "0x6fe2daa4", "0xbc6f81a0", "0xe57f40d8", "0x474c2e68", "0x161a5001", "0xcb6ad686", "0x8e7eb888", "0x747559fc", "0x990a7af6", "0x9dd8e59f", "0x4fd7f383", "0x2055adfb"],
  "witness_M1P": ["0x91505ea1", "0x1dba76d4", "0xea2ee5e6", "0xc9135b9e", "0x6fe2daa4", "0xbc6f81a0", "0xe57f40d8", "0x792a30a8", "0x161a4ffd", "0xcb6ad686", "0x8e813888", "0x747559fc", "0x990a7af6", "0x9dd8e59f", "0x4fd7f383", "0x2055adff"],
  "witness_H38": "bf0571aab91aab5569b23a40d088b8fab94c9493ece7200fe2485f69f98036db",
  "witness_H37": "a8ee5cf158feb84a4c19afab05b5ba8ff344ff756efa49344f644086f5533418"
}
```

## Appendix B2: Verbatim Unfactored Real-Schedule 4-Stage SMC Log (`64` Contiguous Seeds `0..63`, Exact `q_18(e)`-Weighted Pool, `7,414` Verified Full 38R/37R Collisions, Zero `H7` Assumed)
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

## Appendix C: Hot-Path Cost of the Shipped Kernel on 37-Round Blocks, per Capped Solution (`1,728,000` Blocks; Participant-Run, Not Organizer-Executed)

**What is measured.** The function `verify_hot_static_e2e` of `experiments/v3_rf1_r37.py`: for one value of `HOT_SEED` it draws `48` first blocks from `random.Random(HOT_SEED)`, computes their 37-round chaining values, runs the static bit-sliced Huang + `C_16` + `GF2Key23` + `SWAR-7` kernel on each, and returns the exact `WordRAM256` operation count and the number of solutions. On the first `4` blocks of every call it also compares the kernel's solution set with the scalar Huang reference over all `128` variants. This is the function Trial 0 runs once with `HOT_SEED = 20261200`.

**Harness (off-package).** Three things are supplied from outside the function:
1. *The variant mask.* The program ships only the rows of `var_w8_mask[2048]` that its own `48` Trial-0 blocks touch (`M11_DICT`). The harness rebuilds all `2,048` rows from the program's constants by the Stage-1 rule of Section 3.3 (for each of the `128` variants and each of the `2^19` valid `E_5`, mark every feasible 11-bit signature). The rebuilt table reproduces all `48` shipped rows exactly, has `2,048` non-empty rows, and averages `16.03` set bits per row.
2. *The seed.* `HOT_SEED` is set to each value in turn.
3. *Per-block records and the cap.* The harness takes the function's text from the program file and inserts four recording statements: the operation counter at the start of each block; a count of batch flushes; the operation counter after the first batch flush at which the block holds at least `4,095` solutions; and the block's solution count at its end. No control flow is changed. For the first seed of every worker the instrumented function had to return exactly what the unmodified function returns, with the same total operation count (`12` workers, `12` checks passed).

The measured build has sha256 `07c6ecd5688df606e65592add287193fc75a1420677440da2f9cb528389921b3`; the shipped file has sha256 `07a4f3b05cc33c46ee7a36775c5c5c7b57a45dce64e0415593316d0037cd832e`. They differ only in constants that the function does not read (the witness, ledger constants of Trial 1 and the hot-path threshold of Trial 0); the text of the function and of everything it calls is identical.

**Why per block, and why capped.** The ledger of Sections 6 and 7 counts solutions after the per-block cap `B_max = 4,095` (`209.33` per block). The function has no cap and returns every solution (`256` per block in expectation). Block yields are heavy-tailed: here `23,743` of `1,728,000` blocks (`1.37%`) reach the cap, the largest holding `32,608` solutions, and they carry the difference between `256.3268` and `209.3514` solutions per block. Three estimators are reported; the first is the one charged:
- **capped:** solutions `min(s, 4,095)` per block; work stopped at the first batch flush at which the block holds at least `4,095` solutions (that whole flush is charged), plus, per batch flush (`2,221,671` flushes), `4` operations for the cap test (counter add, compare, branch, and one reset per block) and the part of the ring read that the ledger's `0.375` ops/sol does not cover: the ring read costs `32` operations per flush whatever the flush size, the `0.375` covers `32` per `256` solutions, and partial flushes add `0.0715` ops/sol here;
- **full work:** the same capped solutions, but every block's whole work;
- **uncapped:** all work over all solutions, the convention of the lineage's earlier Appendix C measurements, shown for comparison only.

**Size and rule.** `36,000` calls, `HOT_SEED = 2,000,000 .. 2,035,999` contiguous, no call dropped; fixed in writing before the run was started, after a 12-call pilot on seeds `900,000 .. 900,011` (not included). A first launch on the same seed range was stopped after `339` calls to add the flush counter to the records and restarted from the beginning; those calls recur identically in the final logs. Interim aggregates were read while the run was in progress; the stopping point did not depend on them. The cap-test charge was raised from `2` to `4` operations per flush and the ring-read charge was added to the estimator after an independent review, while the run was in progress; both raise the charge. Charge = `ceil_0.01(UCB99.9 x 1.005)` with `UCB99.9 = R + b0 + 3.0902 x SE`, where `R = sum(W) / sum(S)` is the ratio of sums, `b0 = 75,520 / (256 x y)` is the counted 37-round Block-0 cost per capped solution (`y` = the smaller of the measured capped yield and the `209.33` the program prices with; `b0 = 1.4093`), and `SE` is the standard error of the ratio estimator with each call (`48` blocks) as one cluster: `SE = sqrt(n / (n - 1) x sum_i (W_i - R x S_i)^2) / sum(S)`.

**Result.**

| Quantity | Capped (charged) | Full work | Uncapped |
|---|---:|---:|---:|
| `sum(W)` (`WordRAM256` ops) | `16,283,598,696` | `18,047,087,716` | `18,047,087,716` |
| `sum(S)` (solutions) | `361,759,305` | `361,759,305` | `442,932,666` |
| solutions per block | `209.3514` | `209.3514` | `256.3268` |
| `R` (hot path, ops/sol) | `45.0122` | `49.8870` | `40.7445` |
| `SE` (clustered per call) | `0.0498` | `0.0574` | n/a |
| `hot_np` mean `R + b0` | `46.4215` | `51.2963` | `42.1538` |
| `99.9%` upper bound | **`46.5754`** | `51.4736` | n/a |
| charge `ceil_0.01(UCB x 1.005)` | **`46.81`** | `51.74` | n/a |

Capped estimator, further detail: `99%` / `99.99%` upper bounds `46.5374` / `46.6068`; first half / second half of the seeds `46.4037 / 46.4394`; blocks compared with the scalar reference `144,000` (the first `4` of every call), mismatches `0`.

`hot_np` (capped) of the `50` consecutive shards of the seed range, in order (minimum `45.57`, maximum `47.30`, standard deviation `0.346`, which gives a shard-based standard error of `0.0490` beside the clustered `0.0498`):
`46.18, 46.55, 46.20, 45.77, 46.34, 46.47, 46.66, 46.69, 46.08, 45.57, 45.91, 46.43, 46.81, 46.88, 46.35, 46.97, 46.40, 46.09, 46.28, 46.37, 46.43, 46.03, 46.62, 47.30, 46.89, 46.39, 46.51, 46.62, 46.50, 46.51, 46.69, 46.42, 46.68, 46.77, 46.08, 45.83, 46.23, 46.58, 46.85, 46.16, 46.65, 46.07, 46.63, 46.00, 46.57, 46.28, 46.70, 46.24, 47.01, 46.10`

**Reading it.**
- The capped yield measured here (`209.3514` per block) can be compared with the live audits of Appendix A (`209.9774` at 37 rounds, `209.3346` at 38 rounds).
- The Trial-0 value (`36.448` ops per uncapped solution on one call) is one draw from a wide per-call distribution; the assertion in Trial 0 (`< 46.81`) is a sanity check, not the evidence for the charge.
- The shipped function does not implement the cap. The capped estimator prices a kernel that tests a solution counter at each batch flush and leaves the block when it reaches `4,095`, which is what Section 3.4 step 2b specifies; the operations for that test are included. The largest hot-path work of one block up to its cap in this run is `154,789` operations. A reader who does not accept the truncation of work should use the full-work column (`time_log2 = 55.81260`, Section 7).
- The measurement is participant-run with public seeds and is not replayed by the organizer experiments. The normal-theory bound is nominal; with `36,000` clusters the bias of the ratio estimator is of order `1 / n`, far inside the `0.5%` margin.
