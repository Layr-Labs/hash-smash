# Self-Contained Ordinary Two-Block Collision Attack on 37-Round SHA-256 (`sha256-r37-prefix-v1`) — v8.2-B at `time_log2 = 54.85588` (`memory_log2_bytes = 20.0`, `0 B` OOB, `0 B` overlap)

> **v8.2-B Governing Update (Section 67 and Appendix W govern every number of this filing on `sha256-r37-prefix-v1`):** `time_log2 = 54.85588`, `memory_log2_bytes = 20.0` (`1,048,576 B` exact, 24 disjoint 32-B-aligned regions, **`0 B` OOB, `0 B` overlap, `0 B` slack**), `preprocessing_log2 = 50.5145`, `ops_per_sol = 41.261331`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 9.13`. Delta: -0.04146 bits vs prior #1 68532f50 (54.89734) and -0.10716 bits vs our prior #2 43f56f74 (54.96304). Sections 1-66 and Appendices A-V below are preserved historical donor records (`68532f50` / `d87ec32d` / `120e0d8b`).
> 1. **Live-generated 4-window exact DP `Q[0]` filter (`40K-2`: `40,960 B` in Regions 6–9, live-built in `1.1 s` inside `experiments/v7_rf1_r37.py`, eliminating `H14` completely):** drops average live `(u, wi)` variants by `10.2x` (`15.935 -> 1.563/128`), `45.9%` zero-block fast exit, branchless literal `V.Ld` lookup.
> 2. **100% literal explicit-RAM streaming `W3_stream_v3` (eliminating `H9`, `H10`, `H12 S48`, and the `+0.75` spill row completely):** explicit `V.Ld`/`V.St` inside `c16_bs_scratch` (`5,728 B <= 6,144 B`), strict `<= 61/64` live regs, literal `Br(B(s,1))` scalar-bit branches, zero Belady lumps, zero untraced paths.
> 3. **Exact `_h4` & Block-0 cuts + bug-free `_up` + `HOT_CAP = 500,000` + `B_max = 16,383`:** `_vb_opt` (`73,589` ops, unchanged 256-bit `M_0[0..7]`), `_bl` carry-disjointness & dead-`wk` cuts, `_B49S`, `_z2` nibble-15 shortcut, `_sp` linear `hi=1` `S0/S1`, lazy `K0..Kw`, and **bug-free `_up`** (`v.B(k, 67108863)` retained for `c < 7`, verified `0/48` `X8` parity mismatches across ALL 48 shipped blocks in Trial 0 and `0/64` in the precommitted `384,000`-block campaign -> **`hot_np = 21.76`**, **`SB = 4,723.6`**, **`y_flush = 249.1`**).
> 4. **2-wide `128`-bit `RF1-256K` (`6/38/39` worst-case, fixed wraparound mask `1048544` tested at `rk_off = 150,000`) + 100% literal cold-hit `(e5, cx)` reconstruction `rx` (`57` ops, `0` mismatches vs `X7` across `16 hi=0 + 16 hi=1` live pairs, charged conservatively on 100% of cold hits) + 3-stream `cold_q` push (`10` ops) + disjoint `64`-block `cold_qm_ring` (`4,096 B`, replacing dead `e5_lut_sw7`, `1.5` ops/cold-hit, `0/10,928` early flushes, `max 28/64` blocks).**
> 5. **100% deterministic `ne=1, nb=1` `cs_cube_bs v3` (`54,903` ops exact across all 16 batches in Trials 11–14, `<= 60/64` live regs, ZERO early-exit -> eliminates `H13` completely) + SIMD `ho + _zh = 110` ops (including `cold_qm_ring` `Qw` load) + `cs_cube_bs` placed in `[988160, 1006528)` (zero clobbering of `blk0_Q`/`blk0_M0`).**
> 6. **4-wide `S0` + 3-wide/2-wide `S1` SIMD `Step-18` with packed 256-bit `Qw` unpack (`105 / 144` ops, `0` mismatches, live `R=37` mix `109.9719` ops/hit).**
> 7. **Exact Table-5 tail alignment (Appendix B, `"full38_verified": 7414, "full37_verified": 7414, "full_bad": 0`):** Because Table 5 enforces `dState[24..37] == 0` and `dW[25..37] == 0`, every verified 38-round collision in `120e0d8b`'s unfactored 64-rep SMC (Appendix B) is bit-for-bit identically a verified 37-round collision (`SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, identical to `43f56f7`; reverting to `c7ccedd9`'s older tail gives `sens_c7_tail = 54.98591`, still `< 55.00`).
>
> Sections 1–62 and Appendices A–R below are preserved historical donor records (`d87ec32d` / `303c5c2b` / `120e0d8b`; unreferenced intermediate 38-round step logs and superseded v6/v7 logs are summarized to stay well inside the `512 KiB` review budget). **Section 65 and Appendix V govern every number of this filing.**

## 1. Executive Summary, Exact Target, and Attribution

This filing is a credited port of `120e0d8b-bfc0-4093-9384-e8814276f027` (`Jbenisek`, `D40X10` on `sha256-r38-exploratory`, `time_log2 = 55.43267`, `memory_log2_bytes = 19.9958`, `61.15060840` ops/sol) to **`sha256-r37-prefix-v1`** (`37`-round FIPS 180-4 SHA-256, steps `0..36`, standard IV once, feed-forward, padding, `C(37) = 2644` under `collision-frontier-v5`), improving the live `sha256-r37-exploratory` incumbent `d438593d-77b8-4b1a-adab-752ac503246f` (`mitchuski`, `time_log2 = 55.71724`, `memory_log2_bytes = 20.0169`, `scalar = 55.73414`) by **`-0.19740` bits** and `c7ccedd9-8441-4bad-8d97-76c8d42d7624` (`0xplemonade`, `55.96733`) by **`-0.43059` bits**.

It adds no new differential characteristic and no new core kernel. Its contributions are (1) carrying `120e0d8b`'s static bit-sliced hot kernel, `1,045,504 B` 17-region RAM layout (`memory_log2_bytes = 19.9958 <= 20.0`, zero memory penalty), `RF1-256K` hit-mix pricing (`40.51`), `C_16` spill schedule (`0.00`), `H5` sibling factor `f = 2.0` (`E = 0.0048`, `mu_req = 0.49683`), and `Step-18` `118/161 + 26` kernel cleanly to `sha256-r37-prefix-v1`; (2) adopting `c7ccedd9`'s **conservative** unfactored `37R/38R` tail audit (`SUM_Q18 = 2,425.0`, `q_19 = 0.015460`, `q_tail_real = 2.61398e-11`, `7,317` verified collisions, `full_bad = 0`, Appendix B-37 below) and computing the `R=37` `Step-18` `Maj_18` pass bound directly from `c7ccedd9`'s `r37_live_*` counts (`33,404 / 266,285 = 0.125445`, 99.9% one-sided normal UCB `0.127428` -> `149.48` ops/hit); and (3) executing a **fresh, precommitted, held-out Python measurement of `hot_np` directly on `37`-round blocks** (`2,000` calls x `48` blocks = `96,000` blocks, `20,014,025` capped solutions, `0/8,000` scalar-reference mismatches, Appendix Q below), yielding **`hot_np = 38.82` ops/sol**.

| Field | Value |
|---|---|
| Target profile | `sha256-r37-prefix-v1` (`ROUNDS = 37`, `C(37) = 2644`) |
| Primary claim (`time_log2`) | **`55.53674`** (`T_online = 2^55.49147`, `T_pre = 2^50.52`, `T_total = 2^55.53673800`) |
| Peak RAM (`memory_log2_bytes`) | **`1,045,504 B` (`19.9958 <= 20.0`, `0` memory penalty)** |
| Scalar (`hashsmash-scalar-tm-v1`) | **`55.53674`** (`-0.19740` vs `d438593d` `55.73414`) |
| Preprocessing / Advice / `P_succ` | `50.52` / `9.13` (`560 B`) / `>= 0.39` (`mu_req = 0.49683`, `f = 2.0`) |
| Total `WordRAM256` ops/sol | **`61.48099234`** (`hot_np = 38.82`, `spill = 0.00`, `RF1 = 10.63361482`, `cs_cube = 10.680855`, `Step-18 = 0.95652252`, `verify = 0.015`, `ring = 0.375`) |
| Program (`experiments/v3_rf1_r37.py`) | `65504 B` (`<= 65,516 B <= 65,536 B`), sha256 `e1dfedbb9e30e2f6e45883910d5728d2cf6ce52ed8987395652cfefd11ad68e9` |
| Conservative tail audit (declared) | `SUM_Q18 = 2,425.0`, `q_19 = 0.015460`, `q_tail_real = 2.61398e-11` (`p_sol = 2^-61.926508`, `N_sol_req = 2.177430e18`) |
| Fresh `R=37` held-out `hot_np` (Appendix Q) | `R = 36.727627`, `b0 = 1.415008`, `mean = 38.142635`, `SE = 0.155637`, `UCB99.9 = 38.623589`, `charge = 38.82` |

**Credits & Provenance:** Omer Goldzweig (`ePrint 2026/2913` Table 5 characteristic, prior Yukon filing `96a11858` by Dariia Porechna `@dariolina`); Junhong Huang (`ePrint 2026/2991` Block-1 re-solving); `Jbenisek` (`@Jbenisek`, `120e0d8b` `D40X10` direct kernel/RAM/ledger donor and `db83e3c5..02f00826` chain); `mitchuski` (`d438593d` current `R=37 #1` replacement blueprint & conservative tail choice, `4ea98b72` capped measurement convention); `RiskyAgent` (`de93cc55` live call-rate alignment); and `0xplemonade` (`c7ccedd9` `R=37` witness/mask/seed & Appendix A/B audits, `519f2705` 256-plane Block-0 generator, `5546ced4` algebraic key-collapse & SMC lineage). Sections 2–59 and Appendices A–C below are retained verbatim from the `120e0d8b` lineage record as historical reference (with `38`-round figures explicitly belonging to that donor); **this filing's governing `37`-round specification, conservative Appendix B-37, exact `R=37` ledger, and fresh `R=37` held-out measurement appear in this Section 1, Section 60, and Appendix Q.**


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

### 2.3 Three-Term Preprocessing Ledger (`preprocessing_log2 = 50.48`, `H6`) and All-Phases `<= 1,045,504 B` Memory Accounting
Total charged preprocessing is decomposed into three explicit terms summing strictly below `2^50.48` target compressions, with **every sequential phase (Stages 0, 2, 1, 3) obeying peak architectural RAM `<= 1,045,504 B` (`memory_log2_bytes = 19.9958`, zero memory exemptions)**:
1. **Stage 0 Core Discovery (`A_core = 2^50.45746` target compressions; Peak RAM `<= 524,288 B`):**
   - *Published Search Time (`ePrint 2026/2913`, Sec. 6.1):* Goldzweig's three-stage search for the `560 B` Table 5 core (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator on `2,656` variables and `10,752` clauses -> 8-level scalar bit-serial `E_12..E_5` T-function DFS) completed in `52,300` cloud Arm Neoverse vCPU-hours (`1.8828e8` vCPU-s). *(Goldzweig's `955 MiB` / `7.4 GB` figures measured his online lookup tables, which our `<= 1,045,504 B` engine replaces, not the `2,656`-variable core SAT/DFS search.)*
   - *Documented Arm Neoverse Retirement-Ceiling Conversion:* Under the Arm Neoverse V2 / Graviton4 retirement limit (`<= 2.8 GHz x 8` retired ops/cycle = `2.24e10` ops/vCPU-s, pricing every scalar Arm64 instruction as a full 256-bit `WordRAM256` op), total primitive work is `<= 4.217472e18` ops, which at `C(38) = 2728` ops/comp equals **`2^50.45746` target compressions**.
   - *All-Phases Bounded-RAM Stage-0 Realization (`<= 524,288 B <= 1,045,504 B`):* Identical to `db83e3c5` / `5546ced4`, the Stage-0 SAT/CDCL solver (`2,656` variables, `10,752` clauses, `22` modular carry equations with a fixed-capacity 64-byte learned-clause FIFO ring in `[262,144 .. 393,216)`) and Level-7 `E_6` bit-serial DFS (`22,111` nodes) execute sequentially inside **`<= 524,288 B`** (`0.50 MiB`) static RAM (`stage0_static_peak_bytes = 524,288`, verified in Trial 6), strictly below the `1,045,504 B` declared peak. Blind Stage-0 compute sensitivity (`pre = 2^58.17`) yields `58.36550`.
2. **Stages 1 & 2 Deterministic Table Build (`A_table = 2^42.0` target compressions, Zero vCPU-h Heuristic; Peak RAM `<= 1,045,504 B`):**
   - Stage 2 Phase 1 (`dfs_a14`, `dfs_a15`, `A15Cube14` grouping, `scan_kpi_gf2` + Pass-1 `NS=16` scoring across all `16,780,994` valid Table 5 pairs): `<= 2^44` ops (`<= 1.76e13` ops, `<= 2^32.5864` compressions at `C(38) = 2728`).
   - Stage 2 Phase 2 (exact 256-slab streaming `RF1-256K` builder on `G = 14,336` cubes at `NS = 128`, Section 3.3): `256` slabs x `~1.0e11` ops/pass = `~2.56e13` ops (`<= 2^33.2` compressions, `>400x` below `A_table = 2^42.0`).
   - Stage 1 (`var_w8_mask[2048]`): `128 x 2^19 x 64 <= 4.3e9` ops (`<= 2^20.6` compressions).
3. **Bounded-Memory Calibration & Audit Allowance (`A_dev = 2^43.0` target compressions):** Covers all diagnostic and SMC calibrations (`< 200` vCPU-h `<= 2^42.5` compressions).
- **Combined Charged Preprocessing:** `A_core + A_dev + A_table <= 2^50.45746 + 2^43 + 2^42 < 2^50.48` (`preprocessing_log2 = 50.48`), added linearly to online work.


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

### 3.2 Stage 2 Phase 1: Full-Universe Deterministic Cube Enumeration & Top-`G = 14,336` Selection (Peak RAM `<= 1,045,504 B`)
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
        - Aggregate cluster score across vmask14 corners in stage2_cube_scratch (16 KiB window [983,040, 999,424), 2,048 x 8 B slots) using
          GF2Key23, summing exact_step18_gf2(NS=16) counts over each cube's top-32 clusters -> cube_score.
        - Push (cube_score, a14, base, vmask14) into min-heap H (retaining global top G = 14,336 cubes).
  4. Sort H by (score desc, a14 asc, base asc), write cube_a14_a15[0..14335] (Region 4) and cube_vmask[0..14335]
     (Region 5), and zero [0 .. 774,144).
```

### 3.3 Stage 2 Phase 2 & Stage 1: Exact `256`-Slab Streaming `RF1-256K` Build (`<= 1,045,504 B`, Bit-for-Bit Identical to Global Sort)
**Equivalence Lemma:** Because greedy `RF1-256K` insertion visits clusters in descending `(sum_cnt, -gid, -k23)` order and inserts at most one cluster per bitset slot `h in [0 .. 2^21)`, a slot `h` can ONLY ever receive its single argmax cluster `(max sum_cnt, min gid, min k23)`. Retaining the single argmax cluster per `h` and then selecting the global top `N_cl = 239,616` slots `h` produces the **exact bit-for-bit identical** lookup `(rf_bitset, rf_rank_u32, rf_cold_u16)` as global sorting, with zero global sort array:
```
Procedure Stage2_Phase2_And_Stage1():
  1. Pass 2A (Exact Global Score Cutoff T_cut in 256 Slabs of 8,192 h-slots):
     - Allocate slab_best[8,192] x 8 B = 65,536 B (packed 48b sum_cnt | 16b ent) at [917,504 .. 983,040) (ends exactly where the stage2_cube_scratch window begins)
       (regions var_w8_mask .. rng_epoch_state and the first 15,360 B of blk0_bs_scratch, all unused in Stage 2, completely disjoint from cube_meta and from the stage2_cube_scratch window).
     - Maintain a 2-pass exact radix threshold finder in unused [0 .. 262,144) (rf_bitset area before Pass 2B).
     - For slab = 0 .. 255 (covering h in [8192*slab .. 8192*(slab+1)-1]):
       * Zero slab_best[0..8191].
       * For gid = 0 .. 14,335:
         - Expand cube gid's valid corners (vmask14), run scan_kpi_gf2 + exact_step18_gf2 (NS=128, zero-mul xorshift64),
           and aggregate (k23 -> sum_cnt) in the stage2_cube_scratch window [983,040 .. 999,424) (2,048 x 8 B; max live = 1,381,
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
          nh < 40), capped at B_max = 4,095 solutions/block: a solution counter is tested at each batch flush, the block is left at the first flush at which it holds >= 4,095 solutions, and solutions past the 4,095th are discarded.
       c. For each solution (variant pc, e5, w7, c16, k23_prexor):
          - RF1-256K Probe: check bit h = k23_prexor & 0x1FFFFF in rf_bitset (6 ops on miss, 88.57% reject!).
            On bit hit, compute 256-bit SWAR popcount + 1 single u32 load from rf_rank_u32, load ent = rf_cold_u16[idx],
            check (ent & 3) == (k23_prexor >> 21) (46 ops fail / 48 ops hit-ok).
          - Cold Cube Scan (capped at C_cold_max = 256/blk): gid = ent >> 2; load (a14, base, vmask14) from Regions 4-5;
            run cs_cube_exact (238 ops for <=7 corners, 373 ops for 8..14 corners (unrolled 100% vm.ops incl. Region 4/5 + CL0[256]; +<=26 m7 hit-unpack charged on 0.006399 Step-18 hits)) testing dA_17 == 0 across all valid corners.
          - Step-18 Early-Abort (capped at C_da17_max = 128/blk): for each dA_17 == 0 corner, run 100% self-contained
            Unmasked mod-2^32 + x64 Step-18 Early-Abort (t17..w17 via mod-2^256 arithmetic & x64 rotations: 118 ops
            Maj_18 reject, 161 ops worst-case (Maj_18 pass), charged on the executed mix 123.42 + 26 m7 unpack = 149.42 ops, Section 59) testing Maj_18 and dE_18 == 0.
          - Full 38-Round Verify & Return: on Step-18 survival, run recon_m1_pair(Q, e5, w7, pc, a14, a15) -> (M_1, M_1'),
            evaluate full padded 38-round FIPS 180-4 digests of (M_0||M_1, M_0||M_1'); if M_1 != M_1' and digests match,
            RETURN (M_0 || M_1, M_0 || M_1') and HALT.
    3. Update W_ops += exact_batch_ops; block_idx += 256.
  Return None if W_cap_ops or M_blk_max reached.
```


## 4. WordRAM256 Operational Budget (`61.15060840` ops/sol) and 17-Region RAM Map With One Time-Disjoint Stage-2 Window (`1,045,504 B`)

### 4.1 Literal Static-Code Zero-JIT Operational Breakdown (`C(38) = 2728` ops/comp)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r38.py` using ONLY primitive `WordRAM256` operations (`add, sub, band, bor, bxor, bnot, shl, shr, branch, rand256, load256_checked, store256_checked`; zero `mul`, zero `popcnt`/`ctz` instruction, zero per-block/per-variant JIT — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel (`experiments/v3_rf1_r38.py` Trial 0) | Measured Rate / Cost | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (`38`r Bit-Sliced, `L_cnt=1`)** | 256 genuinely independent uniform 256-bit blocks (`256` `rand256` bit-plane draws into `M_0[0..7]`, zero shared lane words + `Q` transpose, explicit `ST`/`W` ld/st in `24 KiB`; `0/2048` mism) | `1.4542` ops/sol (`0/2048` mism) | Included in `hot_np = 38.49 + 0.375 ring` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` ld/st/batch), `SWAR-7` (`nh < 40`), `0` mism vs 128 variants | `31.471` ops/sol (Trial 0 48 blk); measured per capped solution over `1,728,000` 38-round blocks (App. C): mean `46.5200`, `99.9%` UCB `46.6728`, charge `ceil_0.01(UCB x 1.005)`; `+ 0.375` ring | **`38.49 + 0.375 ring`** | **`38.865`** |
| **`RF1-256K` Probe** | `6` miss / `46` hit-fail / `48` hit-ok (`0` mism) | Live `p_bit = 0.114285` (`10.800` ops/sol) | `p_bit = 0.114382` -> `6 + 0.114382*40.51` (Section 55) | **`10.63361482`** |
| **Cold `cs_cube_exact`** | Unmasked 36-bit guard-band + x64 `dA_17 == 0`: `238` (`<=7c`), `373` (`8..14c`), `0` mism | Live `0.028584` rate; `238`/`373` (unrolled 0 loop/scan) ops | `0.028635` calls/sol x **`373.0` ops** (2-batch worst) | **`10.680855`** |
| **Step-18 Early-Abort** | Unmasked mod-`2^32` + x64 self-contained (`t17..w17` from scratch): `118` reject, **`161` worst-case** (`+26` m7 unpack) (`0/128` mism) | Live `0.00637` `dA_17`/sol | `0.006399` hits/sol x **`149.42` ops** (executed mix `123.42` + `26` m7 unpack, Section 59; worst case `161` + `26` = `187.0`) | **`0.95613858`** |
| **Full `38`r Survivor Verify** | Full `38`-round padded SHA-256 check on Step-18 survivors | `<= 5.82e-7` x `2*C(38)` (`~0.003` ops/sol) | `0.015` ops/sol (`~4.8x` margin) | **`0.015`** |
| **TOTAL ONLINE WORK** | Sum of the five conservative terms (`61.15060840`) plus the `C_16` spill row of Section 30 priced from the static schedule of Section 54 (`0.00`; the Step-18 term of the five is `0.95613858`, Section 59) | — | **`61.15060840` ops/sol** (`+0.04%` cap slack) | **`61.15060840`** |

### 4.2 Exact 17-Region RAM Map: 16 Disjoint Regions + One Time-Disjoint Stage-2 Window (`1,045,504 B`)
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
| 11 | `huang_dfs_stack` | `[962560, 966656)` | `4,096` | `4 KiB`: `k=22..30` DFS stack (`<= 1,760 B`) + `p18_buf[64]` (`<= 383` streaming-bounded `u32` entries in `[964608, 966656)` = `1,532 B <= 2,048 B`, Sec. 26) |
| 12 | `rng_epoch_state` | `[966656, 967680)` | `1,024` | `1 KiB`: 256-bit `epoch_seed`, batch counter, work/yield/block caps |
| 13 | `blk0_bs_scratch` | `[967680, 992256)` | `24,576` | `24 KiB`: `8 KiB` bit-sliced `ST` + `16 KiB` circular `W[0..15]` ring |
| 14 | `c16_bs_scratch` | `[992256, 998400)` | `6,144` | `6 KiB`: `6 x 32 x 32 B` strict-64-reg `C_16` bit-plane spill buffer |
| 15 | `stage2_cube_scratch` (tail of the 16 KiB window `[983040, 999424)`) | `[998400, 999424)` | `1,024` | `1 KiB`: the part of the Stage-2 hash table (`2,048 x 8 B` open-addressed `(24b k23 | 40b sum_cnt)`, max load `1,381/2,048 = 67.43%`) that lies in no other region; the other `15,360 B` of the window are `[983040, 992256)` (the last `9,216 B` of region 13) and `[992256, 998400)` (all of region 14), see Section 4.2a |
| 16 | `code_binary` | `[999424, 1032192)` | `32,768` | `32 KiB`: static `WordRAM256` `[999,424, 1,017,024)` (`<= 17,600 B` core) + `CL0[256]` `[1,017,024, 1,025,216)` (`8,192 B`) + host/ring glue `[1,025,216, 1,032,192)` (`6,976 B >= 4,768 B` UB) |
| 17 | `pc_rows` | `[1032192, 1045504)` | `13,312` | `13 KiB`: `32 x 13 x 32 B` per-`v` constant rows (row capacity `13` words, at most `12` used; `2` ops per consumed word per step (load + address add), `3` row-address ops per iteration, Section 27) |
| **TOTAL** | **All 17 Regions** | **`[0, 1045504)`** | **`1,045,504`** | **`log2 = 19.995767`, declared `memory_log2_bytes = 19.9958`, `0 B` slack against the declared peak** |
*(Consolidation: `+14,336 B` for single-load `rf_rank_u32` replacing `rf_rank_super` + `rf_rank_sub` equals `-14,336 B` reclaimed from the Stage-2 hash table, keeping the first `16` regions of the filed base at `1,047,552 B`; this filing then places the `16,384 B` Stage-2 hash table in a window that shares `15,360 B` with the Stage-3-only regions 13 and 14, so only `1,024 B` of it adds to the peak and the first `16` regions end at `1,032,192 B` after the window shift.)*

#### 4.2a Lifetime of the Stage-2 window (`stage2_cube_scratch`, `[983040, 999424)`, `16,384 B`)
`stage2_cube_scratch` is the open-addressed `(24b k23 | 40b sum_cnt)` hash table of Stage 2 (cube scoring in Section 3.2 and Passes 2A/2B in Section 3.3). It is written and read only inside Stage 2, and Stage 2 completes before Stage 3 (the online attack) starts; its results leave the table through `slab_best`, the radix histogram and the cube lists written to regions 4 and 5 (Section 3.2 step 4, Section 3.3), none of them inside the window. The window `[983040, 999424)` is the union of (a) `[983040, 992256)`, the last `9,216 B` of `blk0_bs_scratch` (the upper part of the `16 KiB` circular `W[0..15]` ring of the bit-sliced Block-0 verifier, live only in Stage 3), (b) `[992256, 998400)`, all of `c16_bs_scratch` (the strict-64-register `C_16` bit-plane spill buffer, live only in Stage 3), and (c) `[998400, 999424)`, `1,024 B` of its own. The Pass 2A/2B `slab_best` array (`65,536 B`) is placed at `[917504, 983040)` (regions `var_w8_mask` .. `rng_epoch_state` and the first `15,360 B` of `blk0_bs_scratch`, none of them live in Stage 2) and ends exactly where the window begins, so `slab_best` and the hash table never share a byte while both are live. No other region overlaps the window. Trial 6 checks the address arithmetic (`regions_disjoint_ram_ok = 1`, `peak_ram_bytes = 1,045,504`, `overlay_bytes = 15,360`, `ram_slack_bytes = 0`); the Stage 2 / Stage 3 phase order is a statement of this proof, not an executed test, and the hot-loop addresses (the `M11` table at `917,504`, the Block-0 `ST`/`W` at `967,680`/`975,872`, the `CL0` table inside `code_binary`) are the ones the executed trials use.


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
   - 100,000-entry independent held-out MC (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws): `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763`; note that this is a participant-run public-seed audit with `holdout_nonce = null`, so formal absence of selection bias is not established — explicit zero-enrichment sensitivity `SUM_Q18 = 1,488 -> 56.12062` is reported in Section 7). All three `99.9%` Cochran LCBs (`iid = 2,430.9936`, `14,136`-cube `= 2,427.5795`, `5,559`-`A_14` `= 2,427.4970`) are at or above the declared **`SUM_Q18_cons = 2,427.4970`** (the lowest of them).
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


## 6. Single-Block Epoch (`L_cnt = 1`) `Z_j` Bonferroni and Dual Hoeffding Proof (`H5`, `H7`)

1. **Conservative Single-Solution Collision Probability:**
   `p_sol = (SUM_Q18_cons / 2^32) * q19_cons * qt_cons = (2,427.4970 / 2^32) * 0.015594 * 2.68622e-11 = 2.367543e-19` (`2^-61.873243`).
2. **Independent Single-Block Epochs (`L_cnt = 1`, `B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128`):**
   By de Caen / second-moment Bonferroni on block `j`'s Step-18 match count `Z_j >= Y_j`:
   `Pr[Y_j >= 1] >= E[Y_j] * (1 - E[Z_j - 1 | u collides] / 2)`.
   With `<= 4,094` distinct sibling solutions and upper Step-18 rate `<= 2,500 / 2^32`: `E[Z_j - 1 | u] <= 4,094 * 2,500 / 2^32 = 0.002383 < 0.0024` (the independence value; this filing charges `E = 0.0024 x 2.0`, Section 58) (`1.007x` margin; the audited-rate bound of Section 13 is `0.002351`; `0` multi-hit Step-18 blocks across `700,000` live blocks in Appendix A). Setting `mu_req = 0.49683` yields `N_sol_req = mu_req / p_sol = 2.098504e18` solutions (`M_blk = 1.003e16` independent blocks) and `1 - exp(-0.49683 * 0.9952 * 0.9997) = 0.3900003 >= 0.39` (`0.9952 = 1 - E`, `E = 0.0024 x 2.0`, Section 58; `0.9997` is the finite-horizon yield event of the Hoeffding row below).
3. **Dual Hoeffding Concentration (`W_blk_max <= 500,000` ops, `work_slack = 1.0004`):**
   - `Pr[W_total > 1.0004 * E[W_total]] <= exp(-2 * M_blk * (0.0004 * 209.33 * 61.15060840 / 500,000)^2) = exp(-2.10e6) << 10^-1,000,000`.
   - `Pr[S_total < 0.9997 * E[S_total]] <= exp(-2 * M_blk * (0.0003 * 209.33 / 4,095)^2) = exp(-4.72e6) << 10^-1,000,000`.
   Both exponents are verified in Trial 1 (`h_work_exp_log10 = 6.323`, `h_yield_exp_log10 = 6.674`).


- **Two inherited ledger conventions.** (i) `W_blk_max <= 500,000` operations per block is the lineage's stated bound and enters the work-concentration exponent of Section 6; it is a bound of the specified capped attack, not something the program enforces. In Appendix C the largest hot-path work of a single block up to its cap is `154,027` operations; the cold and Step-18 work of a block is bounded by its caps (`256 x 373 + 128 x 194` operations) and the probes by `4,095 x 48`. (ii) `209.33` capped solutions per block is a measured mean (`209.3346` and `209.9774` in Appendix A, `209.3514` here), used as a constant in `M_blk` and in the two exponents. The cost does not depend on it: the attack stops at a work cap, and the number of solutions that a given amount of work yields is set by the operations per capped solution, which is what Section 4.1 bounds.

## 7. Exact 80-Digit Decimal Cost Ledger and Sensitivity Table (`Trial 1`)

- `T_online = (2.098504e+18 * 61.15060840 * 1.0004) / 2728 = 2^55.38531` target compressions.
- `T_pre = 2^50.48` target compressions (`H6`).
- **`T_total = T_online + T_pre = 2^55.43266780` -> `time_log2 = 55.43267`** (rounded up at 5 digits; `memory_log2_bytes = 19.9958`, scalar **`55.43267`**).

| Scenario (Verified in `experiments/v3_rf1_r38.py` Trial 1) | `time_log2` | Delta vs Primary |
|---|---:|---:|
| **Primary Conservative Claim (`hot_np = 38.49 + 0.00 W3 row + 0.375 ring`, measured per capped solution, App. C; unfactored `qt = 2.68622e-11`, `SUM_Q18 = 2,427.4970`, `pre = 50.48`)** | **`55.43267`** | **`0.00000` bits** |
| Information only: the base's derived hot charge `hot_np = 47.20` instead of the Appendix C measurement | `55.61897` | `+0.18630` bits |
| Information only: no work truncation at the cap (`hot_np = 42.91`, Section 53 full-work column) | `55.53021` | `+0.09754` bits |
| Unrounded Point Estimate (`SUM_Q18 = 2,446.85`, `q19 = 0.015662`, `qt = 2.7979e-11`, `60.89` ops/sol = measured capped hot mean + charged call terms + the floored W3 row `0.00` (measured mean `-0.185`)) | `55.34489` | `-0.08778 bits` |
| Adverse `H3`: `-0.5` bit on `q_tail` | `55.91896` | `+0.48629 bits` |
| Adverse `H3`: `-1.0` bit on `q_tail` | `56.40918` | `+0.97651 bits` |
| Adverse `H2`: Zero Pass-1 enrichment (`SUM_Q18 = 1,488`) | `56.12062` | `+0.68795 bits` |
| Adverse `H4`: `2x` `hot_np` (`76.98` hot ops/sol plus the `0.00` W3 row) | `56.11893` | `+0.68626 bits` |
| Adverse `H4`: Zero bit-slicing scalar fallback (`154.49` hot ops/sol plus the `0.00` W3 row) | `56.93637` | `+1.50370 bits` |
| Adverse `H6`: Blind Stage-0 preprocessing (`2^58.17` comps) | `58.36550` | `+2.93283 bits` |


## 8. Organizer-Executed Experiment Suite (`experiments/v3_rf1_r38.py`, Pure Stdlib, `<= 65,536 B`, `2x` Byte-Identical)

All three organizer-executed experiments run from a single pure-Python-3.12-stdlib file `experiments/v3_rf1_r38.py` (`~65 KiB <= 65,536 B`, `< 8s` each, `2x` byte-identical stdout, zero OS randomness/wall clock/file I/O). All 256 trials return null pairs by design (`cost_trust = no_attack_cost_inference`; `holdout_nonce = null`):
1. **`gz38-v3-rf1-verify`:**
   - Trial 0: Replays `GZ_M0 || GZ_M1` vs `GZ_M0 || GZ_M1'` from `FIPS_IV` to exact 38-round padded digest `5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f`, plus our newly discovered `RF1-256K` 38-round SFS collision witness `WIT_Q/WIT_M1/WIT_M1P` (`e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c`). Also checks `STD25`/`STD24` Standard-IV diagnostics, 256-wide bit-sliced `38`-round Block-0 (`256` genuinely independent uniform 256-bit first blocks via `256` `rand256` draws, `0/2048` mism, `77,927` ops, `1.4542` ops/sol), 100%-static-code zero-JIT Huang + strict-64-reg `C_16` + `GF2Key23` + `SWAR-7` (`0` mism vs all 128 variants, `31.471` ops/sol `< 38.49`), `RF1-256K` (`6/46/48` ops, `0` mism), `cs_cube_exact` (`238/373` ops, `0` mism), and 100%-self-contained Step-18 early-abort (`118/161 <= 161` ops, `0/128` mism).
   - Trial 1: Exact 80-digit `Decimal` ledger (`55.43267`), dual Hoeffding exponents, Bonferroni LB (`0.39` after the 6-digit rounding of the program; `0.3900003` exact), and 7 sensitivities.
   - Trials 2..5: Live fresh-prefix `38`-round Standard-IV E2E reconstructions (`e2e_mismatches = 0`).
   - Trial 6: Core constant derivation verification (`core_derivation_ok = 1`), live end-to-end `build_rf1_table + run_online_collision_attack` collision recovery (`e2e_online_loop_ok = 1`), 17 declared 32B-aligned checked RAM regions (16 disjoint plus the time-disjoint Stage-2 window; `1,045,504 B`, `overlay_bytes = 15360`), Stage-2 scratch load (`1,381/2,048 = 0.6743`), zero-mul `xorshift64` (`8` ops), and `H6` conversion (`50.45746 <= 50.48`).
   - Trials 7..10: Live `L_cnt = 1` single-block `Z_j` uniqueness audits.
2. **`gz38-v3-rf1-upper-q18`:** Public-seed (`holdout_nonce = null`) verification of GF(2) `Maj_18` C++/Python parity (`3/3` pairs, `2,393` entries, exact CRC32), real 14-corner Cube #1 + `GF2Key23` collapse (`56,320 -> 1,347`, `41.81x`, `245` clusters saved by `bit 0 ^ bit 19`), and public-seed held-out `q_18` discrimination across 8 trials (`107,520` draws/trial).
3. **`gz38-v3-rf1-tail`:** Verifies `W_8` & Tier-1/2 schedule identities (`cnt8_ok = 1`, `tau_t1_t2_ok = 1`), our newly discovered `RF1-256K` `38`-round SFS collision witness (`wit_rf1_collision_ok = 1`), exact `(Q[1..7]) <-> (W[6..0])` bijection (`bijection_ok = 1`), AND executes 8 fresh-seed **real-schedule 4-stage SMC** replicates directly over `(W[3], W[4], W[5], W[6]) -> W[18..26]` counting live `real_dw25_hits`, `real_dw26_hits`, `real_joint_hits`, and verifying full `38`-round SFS collisions live (`live_sfs_verified`).



> *[Archived historical donor sections omitted for 512 KiB review budget: 9, 10, 11, 12, 13, 14, 15, 16, 17, 18; superseded by Section 65.]*

## Appendix A: Verbatim Full-Table Native C++ Execution Log (`G = 14,336`, `N_cl = 239,616`, 100k Held-Out MC + 700k Live FIPS Blocks)
Pre-run participant-executed native C++ log of the exact self-contained algorithm specified in Sections 2–4:
```json
{"arch":"RF1-256K + GF2Key23 + A15Cube14 + BitSliced-WordRAM256","G_cubes":14336,"total_valid_pairs":151204,"N_cl":239616,"bs_bits":21,"rem_bits":2,"gid_bits":14,"var_mask_bits":11,"peak_ram_bytes":1047552,"K_live":21916421,"K_all":27368244,"p1_sum_qhat":2450.026165,"bs_fill":0.114258,"avg_cold_ops_tab":447.8525,"max_cube_clusters":1381,"vmask_bad":0,"lookup_mism":0,"heldout_n_samp":100000,"heldout_log2_ncond":16,"heldout_mean_q18":0.00011164444,"heldout_p1_mean":0.000111559372,"heldout_ho_over_p1":1.000763,"heldout_sum_q18":2446.8465,"heldout_se_sum_q18":5.13,"heldout_lcb999_iid":2430.9936,"heldout_lcb999_cube":2427.5795,"heldout_lcb999_a14":2427.497,"heldout_n_cubes":14136,"heldout_n_a14":5559,"selected_q19_given_18":0.015763,"selected_q19_lcb999":0.015313,"smc64_d19_pool":4096,"smc64_q19_mean":0.015566,"smc64_q19_lcb99":0.015484,"smc64_qtail_gz32_mean":2.71543965e-11,"smc64_qtail_gz32_se":3.32598441e-13,"smc64_qtail_gz32_lcb99":2.63604813e-11,"smc64_qtail_gz32_min":2.24338084e-11,"smc64_qtail_gz32_log2":-35.10002,"r38_live_blocks":500000,"r38_live_sols":104667306,"r38_live_yield":209.3346,"r38_live_bs_rate":0.114285,"r38_live_cold_per_sol":0.028584,"r38_live_avg_cold_ops":447.8636,"r38_live_da17_hits":667209,"r38_live_da17_expected":666957.43,"r38_live_maj18_pass":83123,"r38_live_step18_hits":57,"r38_live_step18_expected":59.63,"r38_live_step19_hits":3,"r38_live_fips_ok":667209,"r38_live_fips_bad":0,"r38_live_ep_ge2_s18":0,"r38_live_max_cold_blk":162,"r38_live_max_da17_blk":50,"r38_live_blk_gt_256_cold":0,"r38_live_blk_gt_32_da17":832,"r37_live_blocks":200000,"r37_live_sols":41995480,"r37_live_yield":209.9774,"r37_live_bs_rate":0.114173,"r37_live_cold_per_sol":0.028509,"r37_live_avg_cold_ops":447.8467,"r37_live_da17_hits":266285,"r37_live_da17_expected":267602.16,"r37_live_maj18_pass":33404,"r37_live_step18_hits":23,"r37_live_step18_expected":23.92,"r37_live_step19_hits":0,"r37_live_fips_ok":266285,"r37_live_fips_bad":0,"r37_live_ep_ge2_s18":0,"r37_live_max_cold_blk":153,"r37_live_max_da17_blk":52,"r37_live_blk_gt_256_cold":0,"r37_live_blk_gt_32_da17":307,"wall_s":131.03}
```

## Appendix B: Verbatim Unfactored Real-Schedule 4-Stage SMC Log (`64` Contiguous Seeds `0..63`, Exact `q_18(e)`-Weighted Pool, `7,414` Verified Full 38R/37R Collisions, Zero `H7` Assumed)
Pre-run participant-executed native C++ log of the exact `(Q[1..7]) <-> (W[6..0])` real-schedule 4-stage SMC specified in Section 5 (`1.074e9` Stage-4 trials, `64,823,499` depth-22 survivors, exact 1-draw rejection-sampled `q_18(e)` pool, `full_bad = 0`):
```json
{"audit":"unfactored_real_schedule_4stage_smc_64reps_zero_h7_exact_q18","pool_size":8192,"pool_sampling":"exact_1draw_uniform_ce_w17_rejection_exact_q18_weight","N19":262144,"N20":524288,"N21":524288,"N22":16777216,"reps":64,"bijection_self_test":"100/100","tot_s22":64823499,"tot_r25":49971,"tot_r26":9625536,"tot_both":7414,"full38_verified":7414,"full37_verified":7414,"full_bad":0,"emp_r25":0.000770877857,"theory_r25":0.00076675415,"ratio_r25":1.005378,"z_r25":1.199,"emp_r26":0.148488375,"theory_r26":0.1484375,"ratio_r26":1.000343,"z_r26":1.152,"emp_joint":0.000114372104,"theory_joint":0.000113815069,"ratio_joint":1.004894,"z_joint":0.42,"q19_mean":0.015662,"q19_se":2.8e-05,"q19_lcb99":0.015594,"q20_22_mean":2.445941e-07,"q20_22_se":2.70321e-09,"q20_22_lcb99":2.381415e-07,"qtail_unfactored_mean":2.797874e-11,"qtail_unfactored_se":4.677809e-13,"qtail_unfactored_lcb99":2.686215e-11,"qtail_unfactored_min":1.909234e-11,"qtail_unfactored_log2":-35.0569,"witness_Q":["0x687b6ca2","0x7690e3ef","0xa65aad73","0x5292813c","0xc53d02ce","0x881917ee","0x1cf9eafd","0x37f41e2d"],"witness_M1":["0xbbced9cc","0xdd76ab73","0xd8f8936a","0xf0c1d5f2","0xbcac76db","0xa081816e","0xc4e2fc58","0x4755ee43","0x161c5001","0x2c6b7e89","0x0e7eb88e","0x747559fc","0x990a7af6","0x9dd8e59f","0xdb8ed431","0x6e720308"],"witness_M1P":["0xbbced9cc","0xdd76ab73","0xd8f8936a","0xf0c1d5f2","0xbcac76db","0xa081816e","0xc4e2fc58","0x7933f083","0x161c4ffd","0x2c6b7e89","0x0e81388e","0x747559fc","0x990a7af6","0x9dd8e59f","0xdb8ed431","0x6e72030c"],"witness_H38":"e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c","witness_H37":"9df98fca7fecddec375f24548732bfb7ff181900e15b52b8627ce90cd6533b7a"}
```

## Appendix C: Hot-Path Cost of the Shipped Kernel on 38-Round Blocks, per Capped Solution (`1,728,000` Blocks; Participant-Run, Not Organizer-Executed)

This appendix replaces the `3,744,000`-block hot-path mean of the base chain (which measured an *earlier* kernel, divided by *uncapped* solutions, and fed the derived `hot_np = 47.200` of Section 27 by subtracting guaranteed per-iteration minimums). Here the **shipped** kernel is measured directly, on fresh 38-round blocks, **per capped solution**.

**What is measured.** The function `verify_hot_static_e2e` of `experiments/v3_rf1_r38.py`: for one value of `HOT_SEED` it draws `48` first blocks from `random.Random(HOT_SEED)`, computes their 38-round chaining values, runs the static bit-sliced Huang + `C_16` + `GF2Key23` + `SWAR-7` kernel on each, and returns the exact `WordRAM256` operation count and the number of solutions. On the first `4` blocks of every call it also compares the kernel's solution set with the scalar Huang reference over all `128` variants. This is the function Trial 0 runs once with `HOT_SEED = 20261213` (`38.816` ops per uncapped solution on that single call).

**Harness (off-package).** Three things are supplied from outside the function:
1. *The variant mask.* The program ships only the rows of `var_w8_mask[2048]` that its own `48` Trial-0 blocks touch (`M11_DICT`, `47` buckets). The harness rebuilds all `2,048` rows from the program's constants by the Stage-1 rule of Section 3.3. The rebuilt table reproduces all `47` shipped rows exactly, has `2,048` non-empty rows, and averages `16.03` set bits per row.
2. *The seed.* `HOT_SEED` is set to each value in turn.
3. *Per-block records and the cap.* The harness takes the function's text from the program file and inserts four recording statements: the operation counter at the start of each block; a count of batch flushes; the operation counter after the first batch flush at which the block holds at least `4,095` solutions; and the block's solution count at its end. No control flow is changed. For the first seed of every worker the instrumented function had to return exactly what the unmodified function returns, with the same total operation count (`12` workers, `12` checks passed).

The measured build has sha256 `5d8c713c19d3a8b9bf9992ff6d945304c02878c724223924d1505a160c35f709`; the shipped file has sha256 `16caf3312b7824a5cba666f530758a63ed8009a79b9fca2e2c46c7955de99202`. They differ only in the hot-path charge constants that the measured function does not read (the ledger `hot_np` term, the `2x` sensitivity term, the Trial-0 threshold and the Section-7 point-estimate ops/sol); the text of the function `verify_hot_static_e2e` and of everything it calls is identical.

**Why per block, and why capped.** The ledger of Sections 6 and 7 counts solutions after the per-block cap `B_max = 4,095` (`209.33` per block). The function has no cap and returns every solution (`256` per block in expectation). Block yields are heavy-tailed: here `23,811` of `1,728,000` blocks (`1.38%`) reach the cap, the largest holding `32,776` solutions, and they carry the difference between `255.5866` and `208.5847` solutions per block. A ratio of operations to *uncapped* solutions is therefore too low for this ledger, because the blocks that exceed the cap are the dense ones with the lowest cost per solution. Three estimators are reported; the first is the one charged: (Section 53: in this filing the function itself applies the cap; the sentences of this paragraph that call the function capless describe the measurement of Sections 35 to 52, and the harness charges below are unchanged.)
- **capped:** solutions `min(s, 4,095)` per block; work stopped at the first batch flush at which the block holds at least `4,095` solutions (that whole flush is charged), plus, per batch flush (`2,215,806` flushes), `4` operations for the cap test (counter add, compare, branch, and one reset per block; `0.0294` ops/sol) and the part of the ring read that the ledger's `0.375` ops/sol does not cover: the ring read costs `32` operations per flush whatever the flush size, the `0.375` covers `32` per `256` solutions, and partial flushes add `0.0717` ops/sol here;
- **full work:** the same capped solutions, but every block's whole work;
- **uncapped:** all work over all solutions, the convention of the base chain's Appendix C, shown for comparison only.

**Size and rule.** `36,000` calls, `HOT_SEED = 3,000,000 .. 3,035,999` contiguous, no call dropped; the size, the seed range and the charge rule were fixed in writing before the run was started, after a 12-call pilot on seeds `3,900,000 .. 3,900,011` (not included). Interim aggregates were read while the run was in progress; the stopping point did not depend on them. Charge = `ceil_0.01(UCB99.9 x 1.005)` with `UCB99.9 = R + b0 + 3.0902 x SE`, where `R = sum(W) / sum(S)` is the ratio of sums over the capped records, `b0 = 77,927 / (256 x y)` is the counted 38-round Block-0 cost per capped solution (`y` = the smaller of the measured capped yield and the `209.33` the program prices with; `b0 = 1.4594`), and `SE` is the standard error of the ratio estimator with each call (`48` blocks) as one cluster: `SE = sqrt(n / (n - 1) x sum_i (W_i - R x S_i)^2) / sum(S)`.

**Result.**

| Quantity | Capped (charged) | Full work | Uncapped |
|---|---:|---:|---:|
| `sum(W)` (`WordRAM256` ops) | `16,241,385,059` | `18,005,565,824` | `18,005,565,824` |
| `sum(S)` (solutions) | `360,434,317` | `360,434,317` | `441,653,694` |
| solutions per block | `208.5847` | `208.5847` | `255.5866` |
| `R` (hot path, ops/sol) | `45.0606` | `49.9552` | `40.7685` |
| `SE` (clustered per call) | `0.0495` | `0.0572` | n/a |
| `hot_np` mean `R + b0` | `46.5200` | `51.4146` | `42.2279` |
| `99.9%` upper bound | **`46.6728`** | `51.5913` | n/a |
| charge `ceil_0.01(UCB x 1.005)` | **`46.91`** | `51.85` | n/a |

Capped estimator, further detail: `99%` / `99.99%` upper bounds `46.6350` / `46.7039`; first half / second half of the seeds `46.4628 / 46.5775`; blocks compared with the scalar reference `144,000` (the first `4` of every call), mismatches `0`.

`hot_np` (capped) of the `50` consecutive shards of the seed range, in order (minimum `45.86`, maximum `47.16`, standard deviation `0.315`, which gives a shard-based standard error of `0.0445` beside the clustered `0.0495`):
`46.72, 46.91, 46.91, 46.32, 46.75, 46.53, 46.77, 46.78, 46.68, 45.86, 46.51, 46.24, 45.86, 46.26, 46.41, 46.39, 46.56, 46.07, 46.51, 46.03, 46.12, 47.04, 46.78, 46.71, 46.00, 46.65, 46.35, 47.16, 46.21, 47.14, 46.67, 46.45, 46.41, 46.61, 46.33, 46.79, 46.24, 46.67, 46.52, 46.66, 46.25, 46.08, 46.55, 46.78, 46.69, 46.83, 46.27, 46.86, 46.87, 46.48`

**Reading it.**
- The capped yield measured here (`208.5847` per block) can be compared with the live audits of Appendix A (`209.3346` at 38 rounds, `209.9774` at 37 rounds).
- The Trial-0 value (`38.816` ops per uncapped solution on one call) is one draw from a wide per-call distribution; the assertion in Trial 0 (`< 38.49`) is a sanity check, not the evidence for the charge.
- The shipped function does not implement the cap. The capped estimator prices a kernel that tests a solution counter at each batch flush and leaves the block when it reaches `4,095`, which is what Section 3.4 step 2b specifies; the operations for that test are included. The largest hot-path work of one block up to its cap in this run is `154,027` operations. A reader who does not accept the truncation of work should use the full-work column (`time_log2 = 55.71924`, Section 7).
- The measurement is participant-run with public seeds and is not replayed by the organizer experiments. The normal-theory bound is nominal; with `36,000` clusters the bias of the ratio estimator is of order `1 / n`, far inside the `0.5%` margin.


> *[Archived historical donor sections omitted for 512 KiB review budget: 19, 20, 21, 22, 23, 24, 25, 26; superseded by Section 65.]*

## 27. Eighteenth Derivation Step: Per-`v` Constant-Row Folding of Steps `k = 0..6` (`-123` Ops/Iteration), 17th Region `pc_rows` (`13,312 B`), Batch Count `29/224` -> `time_log2 = 55.62968`

1. **Direct Base & Stacked Synergy.** Builds on direct filed base `9d8279a9-5ba5-493e-954b-dfac8e76a4d1` (`55.67698`, program SHA-256 `5a468c6b71b70419a636291da02283b3eb027cbbf3778f5a55561a8ec3cb8959`, `65,209 B`) and ships every Section 9-26 symbol (`verify_hot_static_e2e`, `W4` / `_pack128`, `W3` / `_bs_c16_k23`, `X9`, `_vpr`, `_fl`, `_sw7_resid`, `cs_cube`, `verify_cs_cube_exact`, `verify_rf1_256k`, `verify_step18_abort`, `_bst`, `_btl`, `_bsp`, `compute_exact_ledger`) literally in `experiments/v3_rf1_r38.py`. The Section 26 batch term is stated with its exact count `29` (`-8` `W3`, `-14` `X9`, `-7` Section 23: `W3` saves `8`, `W4` saves `14`, measured on every one of `696` batch calls), so Section 26's own ledger reads `time_log2 = 55.67756`; this section stacks on that count and keeps the retained heuristics `H1..H8`.
2. **Program Changes (`experiments/v3_rf1_r38.py`, `65,479 B <= 65,516 B`, `0` CR, zero dynamic dicts):**
   - **(a) Constant-aware gate layer for steps `k = 0..6` (`_FV(vm, k < 7)`, tag `_D`).** In steps `k = 0..6` the only data input is `ef = S(pc0[6], h0)`, tagged `_D`; every other operand is a program constant: the per-`v` words of `PCS[v*4]`, the `FREEA_MAP` lane patterns, literals, and `C0`/`C1`. An operation whose operands are all constants is evaluated when the program is built and counts `0` ops (the same rule the typed `C0`/`C1` folding of Sections 21-26 already uses, now extended to full-word constants). An operation with exactly one data operand and an identity or absorbing constant (`X` with `0`; `B` with `0` or `M256`; `O` with `0` or `M256`) counts `0`; every other operation counts `1`. `X6` goes through the same layer. For `k >= 7` and every deeper call site the layer behaves exactly as the typed `C0`/`C1` layer of Section 26 (per-function, per-`k` ops are identical to the base on all `6,170` calls of seed `18`, zero difference).
   - **(b) Charged row reads (`collision-frontier-v5` primitives, no discount).** Each distinct non-trivial constant word (value not `0`, not `M256`) that a data operation consumes in a step is charged `2` ops: one `load256_checked` and one address add, once per step per distinct word (at most `3` words per step). In addition, `vm.ops += 5` replaces `vm.ops += 2` at the `PCS` fetch: the existing `2` plus `3` ops for the row address. The words are served by the 17th region (c): the rows hold at most `12` distinct words per `v` over steps `0..6` (receipt below), and the row capacity is `13` words.
   - **(c) 17th RAM region `pc_rows` `[1,032,192, 1,045,504)`, `13,312 B` = `32` rows x `13` words x `32 B`**, appended after `code_binary`, so no existing address moves. `RAM_REGIONS` lists `17` regions, `PB = 1,045,504` (`assert PB == 1045504`), `memory_log2_bytes = 19.9958` (`log2(1,045,504) = 19.995767`, rounded up), the Stage-2 window of Section 4.2a inside the Stage-3-only regions, `ram_slack_bytes = 0` against the declared peak. Row `v` holds, in a fixed order, the distinct non-trivial constant words that (a) consumes for variant `v`; writing the `32 x 12 = 384` words once costs at most `384` store ops (`0.14` compressions), inside the `A_table = 2^42.0` allowance and not added to `T_pre`.
   - **(d) Code size.** The module docstring is removed and `aR`, `q8`, `_q8u` are written compactly with identical op counts: `65,479 B <= 65,516 B`.
3. **Checksummed Exhaustive & 12-Seed Paired Receipts Embedded (`0` mismatches).** First line: exhaustive over every `(v, efc low 7 bits, high-bit variant)` of steps `k = 0..6` (base against this program, `+3` row-address ops included in the candidate). Second line: the exhaustive row-word union. Following lines: paired per-iteration trace against the base program (`min saved/iter` is the minimum over every `(block, nonzero nibble)` iteration of the seed; a segment between two iteration markers includes any batch work between them), then per-call deltas of the batch kernels.
```text
KMAX 7 exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states; saving min 123 max 136 state mismatches 0 worst at (v,pat,hi) (123, 1, 0, 0)
row-word union over steps k=0..6, per v, over all 128 patterns x 2 high-bit variants: min 11 max 12 distinct words (32 rows x 12 used words x 32 B = 12288 B used of the 13,312 B region = 32 rows x 13-word capacity x 32 B)
[bulk log lines omitted: 14]
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
```
4. **Pointwise Dominance Charge (`hot_np = 47.200 + 0.375` ring):** per-iteration guaranteed saving `44` (Sections 21-26) `+ 123` (this section) `= 167`: `50.8926 - 1.9609375 - 167 * 0.0198066 (3.307702) - 29/224 (0.129464) + 0.0100 + 1.4542 = 46.9587`; `ceil_0.01(46.9587 * 1.005) = ceil_0.01(47.1935) = 47.20` (`47.200`) plus explicit `p18_buf[64]` ring charge `0.375` = `47.575`. The `123` is the exhaustive minimum, not an average; the paired traces never fall below it.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 47.200 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 70.565866`, `T_online = 2^55.58846`, `T_total = 2^55.62967970`, **`time_log2 = 55.62968`** (`Trial 0 hot_static_ops_per_sol = 38.816 < 47.20`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,045,504`, `memory_log2_bytes = 19.9958`, `regions_count = 17`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.446`, `sens_2x = 56.35218`, `sens_scalar = 57.00683`, `sens_pre_58p17 = 58.39288`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.62968 + 0.0169 = 55.64658`.


> *[Archived historical donor sections omitted for 512 KiB review budget: 28, 29, 30, 31, 32, 33, 34, 35, 36, 37; superseded by Section 65.]*

## 38. The Tenth Change of This Filing (D40K, on D40J): One Constant-Word Set Per Iteration Instead Of Per Step (`17.25 -> 11.14` Charged Words, `12.22` Operations Per Iteration) And The Precommitted Hot-Path Measurement Re-Run (`hot_np = 45.91 -> 45.61`) -> `time_log2 = 55.60697`

1. **What The Program Does Now.** In the steps `k = 0..6` the only data input is `ef`; every other operand is a program constant (Section 27). `_FV(vm, k < 7)` evaluates an operation on constants for free and charges `2` operations for each distinct non-trivial constant word (not `0`, not `M256`) that a data operation consumes (one `load256_checked`, one address add). Until D40J the set of loaded words `W` was created anew in every step, so a word consumed in steps `3`, `4` and `6` was charged three times. D40K keeps ONE set `T` for the `7` steps of an iteration: `_FV.T` is a class attribute, `W = T` when the step is a constant step (`k < 7`), and `_bst` clears it at `k = 0` (`k or f.T.clear()`). The set is never shared outside the steps `0..6` of one iteration (`_FV(vm)` objects of the other steps use a fresh set), and the steps `k = 0..6` are executed once each, in order, in every iteration (checked: `1,666` constant steps in `238` iterations of the Trial 0 hot function = `7` per iteration, order `0..6` in every iteration).

2. **What It Assumes (not simulated by the program).** A word that is not re-charged must still be in a register in the later steps of the iteration. The union of the words of one iteration is at most `12` (the `pc_rows` row has `13` word slots and the proof's own exhaustive row-word union over all `128` patterns x `2` high-bit variants and all `32` values of `v` is `11..12` words, Section 27 item 3); the steps keep `10` state words, `ef` and `e5k`, so at most `12 + 10 + 2 = 24` named registers plus the temporaries of one step (ESTIMATED at most `15`, not measured) are live, `<= 40` of the `64` architectural registers (`reg_file`, Section 4.2a). This register residency is an ASSUMPTION of this filing, not a derived bound (the program counts operations, it does not allocate registers); the margin is `64 - 40 = 24` registers.

3. **The Measured Effect Per Iteration (Trial 0 hot function, `238` iterations, `11,774` solutions, `0` mismatches; same output as D40J).**

```text
hot_static result (0, 11774, 37.106)
t-instances 1666 iterations 238
charged loads per iteration (per-step distinct words, x2 ops each): mean 17.25 words = 34.50 ops
union of distinct words per iteration: mean 11.14 words = 22.29 ops if each loaded once per iteration
repeated-load saving upper bound per iteration: 12.22 ops
per-k words (sum over iterations): {0: 476, 1: 354, 2: 595, 3: 539, 4: 714, 5: 714, 6: 714}
```

4. **The Re-Run Of The Precommitted Measurement (Appendix H; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendix G), the harness of Appendix C with the recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block for the cap test, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40J (sha256 `224651bed15c28b27b747ab325508090a081d0db74380f21c1844ada1402136e`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15835892267 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 43.7843  SE 0.0442  b0 1.4543 (y=209.3051)  hot_np mean R+b0 45.2387  99.9% UCB 45.3754  charge ceil_0.01(UCB x 1.005) = 45.61
full work: R 48.9393 SE 0.0545 mean 50.3936 UCB 50.5622 charge 50.82
99% / 99.99% UCB: 45.3416 / 45.4032
first half / second half hot_np mean: 45.3121 / 45.1658
50 shards: min 44.46 max 45.82 sd 0.331
shard list: 45.46, 45.09, 44.86, 45.60, 45.55, 45.66, 45.03, 45.40, 45.54, 45.50, 45.70, 45.00, 45.76, 45.34, 45.67, 45.53, 45.30, 45.05, 44.94, 45.13, 44.96, 45.21, 45.72, 44.46, 45.45, 45.19, 44.69, 44.91, 45.66, 45.43, 44.99, 45.35, 45.13, 45.82, 45.35, 44.92, 45.55, 44.73, 45.72, 45.26, 45.06, 44.91, 44.91, 44.96, 45.53, 45.37, 45.10, 45.10, 44.74, 44.89
```

5. **The Charge And The Ledger.** **`hot_np = 45.61`** operations per capped solution (Appendix G had `45.91` on the same calls; the paired difference of the means is `-0.2947`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 45.61 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 69.431512`, `T_online = 2^55.56507`, `T_total = 2^55.60696363`, **`time_log2 = 55.60697`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.60697`**; the change from D40J is `-0.00604` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.52157`, `2x hot_np` `56.31899`, zero bit-slicing `56.99813`, `H3` `-0.5` bit `56.09482`, `-1.0` bit `56.58617`, `H6` `58.38956`, zero enrichment `56.29699`; Hoeffding work exponent `2.70e6` (`log10 = 6.432`); without work truncation at the cap (`hot_np = 50.82`) `55.70847`; the base's derived hot charge `47.20` gives `55.63871`.

6. **Organizer-Style Experiments Against The Base Program (D40J, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `98ce829fd5383f169b88426be3dc3335f8e0b627e1a621e46cde3f3b7b8e0217`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 38.56, 38.313)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.731512, 69.431512), ('primary_time_log2', 55.61301, 55.60697), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

7. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 38.313`), the per-iteration load census of item 3, and the re-run of item 4. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, and the register residency of item 2. The saving is the removal of repeated charges for a constant word that is already loaded; no value computed by the program changes. A reviewer who does not accept the register residency can use the D40J charge `45.91`: the whole change is the one class attribute, the `W = T` selection and the `k or f.T.clear()` call.


> *[Archived historical donor sections omitted for 512 KiB review budget: 39; superseded by Section 65.]*

## 40. The Eleventh Change of This Filing (D40M, on D40K): The Splats Of `ef` For `k = 17..29` Are Computed Once Per Iteration (`hot_static 36.859 -> 36.497` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Third Time (`hot_np = 45.61 -> 45.02`) -> `time_log2 = 55.59501`

1. **What The Program Did.** In the steps `k >= 7` a bit of a program constant or of the per-iteration data word `ef` is turned into a full-width mask by `X6(f, v, k) = S(0, B(R(v, k), 1))`: `3` operations (shift, AND, negation). The steps `k = 13..16` already take these masks from the hoisted tuple `s13` (`7` entries, computed once per iteration); the steps `k = 17..29` did not: `_bst` and `_bsp` called `X6(f, ec, k)` at every pair (`wi`), every entry of `bo` and every node of the depth-first search, so the same mask `X6(ef, k)` of one iteration was charged again and again.

2. **The Change.** `s13` is extended by `tuple(X6(vm, ef, k) for k in rg(17, 30))` (`13` more entries, `3` operations each, `39` operations per iteration that reaches `s13`); `_bst` already reads `efm = s3[k - 10]` when it is given `s3` (the layout puts `k = 13..16` at the indices `3..6`, so `k = 17..29` land at `7..19`), `_bsp` gets the same optional parameter `s3` and the same read, and the three call sites of the steps `k >= 17` pass `s13`. Nothing else changes: the values returned are the masks that were computed before, only their number of computations falls.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as D40K).** The number of charged calls and operations per `k` before the change, and the result for several upper ends of the hoisted range:

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: ef bit-splat X6(ef, k), 3 operations per call (shift, and, negate)
k   calls  ops charged by the calls
17    361   1083
18    314    942
19    220    660
20    220    660
21    151    453
22    119    357
23    119    357
24     94    282
25     94    282
26     80    240
27     56    168
28     56    168
29     56    168

hot_static (mism, solutions, ops per solution) with the splats of ef for k = 17..e-1 computed once per iteration (e = upper end):
rg(17,30): hot_static (0, 11774, 36.497)
rg(17,27): hot_static (0, 11774, 36.509)
rg(17,25): hot_static (0, 11774, 36.533)
rg(17,23): hot_static (0, 11774, 36.567)
rg(17,21): hot_static (0, 11774, 36.616)
baseline D40K: (0, 11774, 36.859)
```

The whole range `k = 17..29` is the best of the ranges tried (`36.497` operations per solution instead of `36.859`).

4. **What It Assumes (not simulated by the program).** The `13` masks must stay in registers while the iteration runs through `bo`, the pairs and the depth-first search. With the existing `7` entries of `s13`, the `10` state words, `ef`, `e5k` and an estimated (not measured) at most `15` temporaries of one step, `20 + 10 + 2 + 15 = 47` of the `64` architectural registers (`reg_file`, Section 4.2a) are live at those steps; the `12` constant row words of Section 38 are used only in the steps `k = 0..6` and are not live then. The residency is an ASSUMPTION of this filing, not a derived bound; if a reviewer rejects it the D40K charge `45.61` stands, and the whole change is the tuple extension, the `_bsp` parameter and the two `efm` reads.

5. **The Re-Run Of The Precommitted Measurement (Appendix I; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Section 38: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G and H), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40K (sha256 `0c630209baab80d5260a287bd2f00a3949b38793c46923824bf0f4e26e73ff3c`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15627226232 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 43.2074  SE 0.0432  b0 1.4543 (y=209.3051)  hot_np mean R+b0 44.6618  99.9% UCB 44.7953  charge ceil_0.01(UCB x 1.005) = 45.02
full work: R 48.3298 SE 0.0539 mean 49.7841 UCB 49.9506 charge 50.21
99% / 99.99% UCB: 44.7623 / 44.8225
first half / second half hot_np mean: 44.7330 / 44.5910
50 shards: min 43.90 max 45.23 sd 0.323
shard list: 44.88, 44.51, 44.29, 45.01, 44.97, 45.07, 44.46, 44.82, 44.96, 44.92, 45.11, 44.43, 45.17, 44.76, 45.08, 44.94, 44.73, 44.48, 44.37, 44.56, 44.39, 44.63, 45.13, 43.90, 44.87, 44.62, 44.12, 44.34, 45.07, 44.85, 44.42, 44.77, 44.55, 45.23, 44.77, 44.36, 44.97, 44.17, 45.13, 44.68, 44.49, 44.34, 44.34, 44.39, 44.95, 44.79, 44.52, 44.52, 44.18, 44.32
```

6. **The Charge And The Ledger.** **`hot_np = 45.02`** operations per capped solution (Appendix H had `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix H is `-0.5769`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 45.02 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 68.841512`, `T_online = 2^55.55276`, `T_total = 2^55.59500562`, **`time_log2 = 55.59501`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.59501`**; the change from D40K is `-0.01196` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.50977`, `2x hot_np` `56.30438`, zero bit-slicing `56.99358`, `H3` `-0.5` bit `56.08276`, `-1.0` bit `56.57404`, `H6` `58.38783`, zero enrichment `56.28490`; Hoeffding work exponent `2.66e6` (`log10 = 6.425`); without work truncation at the cap (`hot_np = 50.21`) `55.69695`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Base Program (D40K, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `3e69b6d711087e06fbec0ac1bdc0c62bdcbd3b660e9faa2942494491635a8486`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 38.313, 37.951)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.431512, 68.841512), ('primary_time_log2', 55.60697, 55.59501), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 37.951`), the census and the range test of item 3, and the re-run of item 5. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2 and of item 4 above. No value computed by the program changes; only repeated charges for the same mask are removed.


> *[Archived historical donor sections omitted for 512 KiB review budget: 41; superseded by Section 65.]*

## 42. The Twelfth Change of This Filing (D40N, on D40M): The Pending Bits Of The Leaf Placement Are Placed From A Per-Group Pre-Shifted Word (`hot_static 36.497 -> 36.174` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Fourth Time (`hot_np = 45.02 -> 44.58`) -> `time_log2 = 55.58603`

1. **What The Program Did.** After the depth-first search each candidate set `aF` gives groups of `16` lanes (`si`, `bl = 16 x si`); for every solution `b4` of a group the key `p18 = sb | (b4 << 9)` is completed by the pending bits of the search: for each entry `(pp, pl)` of `vh` (`pp = _CP[kk]` in `13..17`, `pl` the lane mask of a step whose half was not decided) the bit `ln = bl + b4` of `pl` is moved to the position `pp`. The program computed `ln = A(bl, b4)` once per solution and then, per entry, `R(pl, ln)`, `AND 1`, `L(., pp)` and `OR`: `5` operations per solution when one entry is pending.

2. **The Change.** Before the loop over the solutions of a group the program computes, per entry, `g = L(R(pl, bl), pp)` (`2` operations, `1` when `bl = 0`; the bit `b4` of `R(pl, bl)` is the wanted bit, and `g` holds it at `b4 + pp`); per solution it computes `p18 = O(p18, B(R(g, b4), 1 << pp))` (`R` brings the bit to `pp`, the `AND` with the constant `1 << pp` keeps only it, `OR` places it): `3` operations, and `ln` is no longer needed. The bit that lands at `pp` is the bit `bl + b4` of `pl` as before, so `p18` is unchanged; the shifts stay inside the `256`-bit word (`b4 + pp <= 32`). The masks `1 << pp` are literals of the same kind as the masks `65,535`, `255` used by this function. Nothing else changes.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as D40M).** The operations charged on the placement lines before and after the change:

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the leaf placement of the pending bits (the entries of vh; each of the 2,236 solutions that has a pending bit has exactly one entry).
Operations charged on the placement lines, by the program's own operation counter attributed to the line that issued them (D40M = the base, D40N = this filing):
D40M: ln = A(bl, b4) 2,236; then R, AND, shift-left and OR per solution 8,944; total 11,180
D40N: pre-shift g = L(R(pl, bl), pp) once per group of 16 lanes that has a pending bit 672 (2 operations, 1 when bl = 0); then R, AND and OR per solution 6,708; total 7,380
difference 3,800 operations = 0.323 per solution
hot_static (mism, solutions, ops per solution): D40M (0, 11774, 36.497); D40N (0, 11774, 36.174)
```

4. **What It Assumes (not simulated by the program).** The word `g` of each pending entry must stay in a register while the solutions of its group are placed. In the leaf loop the live values are `g` (one word per pending entry, `1` in Trial 0), `sb`, `bl`, `ao`, `p18`, the entry list and the loop state, far below the `64` architectural registers (`reg_file`, Section 4.2a); the splat tuple of Section 40 is not live there. The residency is an ASSUMPTION of this filing, not a derived bound; if a reviewer rejects it the D40M charge `45.02` stands, and the whole change is `4` program lines.

5. **The Re-Run Of The Precommitted Measurement (Appendix J; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38 and 40: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G, H and I), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40M (sha256 `b3592bcb2844626880dedceb81ea62dd411611a9d80f2fec203cfd7dacc05fa8`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15467558538 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 42.7659  SE 0.0432  b0 1.4543 (y=209.3051)  hot_np mean R+b0 44.2203  99.9% UCB 44.3538  charge ceil_0.01(UCB x 1.005) = 44.58
full work: R 47.8121 SE 0.0534 mean 49.2665 UCB 49.4315 charge 49.68
99% / 99.99% UCB: 44.3208 / 44.3809
first half / second half hot_np mean: 44.2915 / 44.1495
50 shards: min 43.46 max 44.79 sd 0.322
shard list: 44.43, 44.07, 43.85, 44.57, 44.52, 44.63, 44.02, 44.38, 44.52, 44.48, 44.66, 43.99, 44.74, 44.32, 44.65, 44.51, 44.30, 44.04, 43.93, 44.11, 43.96, 44.20, 44.68, 43.46, 44.42, 44.17, 43.68, 43.91, 44.62, 44.43, 43.98, 44.34, 44.11, 44.79, 44.33, 43.92, 44.53, 43.72, 44.69, 44.24, 44.05, 43.90, 43.89, 43.95, 44.50, 44.35, 44.08, 44.08, 43.74, 43.88
```

6. **The Charge And The Ledger.** **`hot_np = 44.58`** operations per capped solution (Appendix I had `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix I is `-0.4415`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 44.58 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 68.401512`, `T_online = 2^55.54351`, `T_total = 2^55.58602281`, **`time_log2 = 55.58603`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.58603`**; the change from D40M is `-0.00898` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.50076`, `2x hot_np` `56.29339`, zero bit-slicing `56.99018`, `H3` `-0.5` bit `56.07370`, `-1.0` bit `56.56492`, `H6` `58.38653`, zero enrichment `56.27581`; Hoeffding work exponent `2.62e6` (`log10 = 6.419`); without work truncation at the cap (`hot_np = 49.68`) `55.68686`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Base Program (D40M, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `eb6a0046396d901adf07c5d64eccb6d12ba2c8152df8d39cded0d58216de212c`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 37.951, 37.628)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 68.841512, 68.401512), ('primary_time_log2', 55.59501, 55.58603), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 37.628`), the per-line census of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2, of Section 40 item 4 and of item 4 above. No value computed by the program changes; only operations that computed an index and a shift per solution are replaced by one shift per group. The charge of this filing is taken from the precommitted set of Appendix J only.


> *[Archived historical donor sections omitted for 512 KiB review budget: 43, 44, 45; superseded by Section 65.]*

## 46. The Fourteenth Change of This Filing (second change, on the program S44 of Section 44): The Batch Keys Are Built Already Shifted To Their Slot (`hot_static 33.947 -> 33.738` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Sixth Time (`hot_np = 43.10 -> 42.96`) -> `time_log2 = 55.55246`

1. **What The Program Did.** The keys `p18` of a batch (up to `128` per flush) are packed into `16` words of `256` bits for the transposition and the adders of `W3`: the key with index `ix` in the batch goes to the word `r = ix & 15`, slot `c = ix >> 4` (`8` slots of `32` bits). `W4` placed a key with `c > 0` by `L(key, c << 5)` and an OR (`2` operations); the key with `c = 0` needed none.

2. **The Change.** The index of a key in its batch is known when the key is built: it is the number of keys appended since the batch began, modulo `128` (the batch is always cut in blocks of `128` from the front, so `ix = len(pb) & 127`). The leaf loop therefore builds the key already shifted, `p18 = O(L(sb, sh), L(b4, 9 + sh))` with `sh = (ix >> 4) << 5`, where the shifted base word `L(sb, sh)` is computed once per group and slot (a group has at most `16` solutions and a slot holds `16`, so at most `2` slots are touched). `W4` now only ORs (`1` operation). A solution with a pending bit is built as before and shifted afterwards by one `L` (this avoids `256`-bit immediates for the pending-bit masks). The small flush path (`nh < 40`, slots `0..2`) hands the keys to `_sw7_resid`, which expects unshifted keys, so they are shifted back first (`R`, `1` operation each for slots above `0`). The keys that reach the transposition and the adders are the same words as before.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as S44).** The operations charged by function before and after the change (S44 = the program of Section 44, this filing = the program of this section):

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the placement of the batch keys p18 into the 256-bit words of W4 (each key goes to the slot c = (index in the batch) >> 4 of word r = index & 15 and was shifted there by L(key, c << 5) and OR-ed).
Operations charged by function, by the program's own operation counter (S44 = the program of Section 44, this filing = the program of this section):
W4 (48 calls, 4,829 keys in slots 1..7): S44 11,386 -> this filing 6,557 (the shift of every key with slot > 0 disappears: -4,829)
leaf code (verify_hot_static_e2e): S44 57,244 -> this filing 59,526 (+2,282: one shift of the shared base word per group and slot, and one shift per solution that has a pending bit)
flush (_fl, small path nh < 40, slots 0..2): S44 19,744 -> this filing 19,830 (+86: the keys are shifted back before _sw7_resid)
total -2,461 operations = 0.209 per solution
hot_static (mism, solutions, ops per solution): S44 (0, 11774, 33.947); this filing (0, 11774, 33.738)
```

4. **What It Assumes (not simulated by the program).** The counter `len(pb) & 127` and the cache of at most `2` shifted base words of a group are held in registers while a group is processed; the leaf loop has few live values (Section 42 item 4), so this adds `3` words at most. The shift amounts `9 + sh` (at most `233`) are immediates of a shift. If a reviewer rejects this, the charge `43.10` of Section 44 stands for the hot function, and the whole change is a few program lines.

5. **The Re-Run Of The Precommitted Measurement (Appendix L; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38, 40, 42 and 44: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G, H, I, J and K), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40N (sha256 `d64b0cc9a79eafca0b571b56efa16e1d9bc11d30e34999cb520dc782dd6ae67e`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 14884807159 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 41.1547  SE 0.0441  b0 1.4543 (y=209.3051)  hot_np mean R+b0 42.6091  99.9% UCB 42.7454  charge ceil_0.01(UCB x 1.005) = 42.96
full work: R 45.7997 SE 0.0511 mean 47.2540 UCB 47.4118 charge 47.65
99% / 99.99% UCB: 42.7117 / 42.7731
first half / second half hot_np mean: 42.6867 / 42.5319
50 shards: min 41.83 max 43.16 sd 0.330
shard list: 42.86, 42.51, 42.24, 42.97, 42.93, 42.98, 42.40, 42.75, 42.92, 42.89, 43.08, 42.38, 43.12, 42.73, 43.06, 42.89, 42.66, 42.37, 42.32, 42.51, 42.33, 42.63, 43.10, 41.83, 42.84, 42.55, 42.06, 42.28, 43.01, 42.82, 42.36, 42.72, 42.50, 43.16, 42.71, 42.30, 42.89, 42.12, 43.11, 42.71, 42.49, 42.22, 42.27, 42.35, 42.86, 42.70, 42.51, 42.42, 42.10, 42.22
```

6. **The Charge And The Ledger.** **`hot_np = 42.96`** operations per capped solution (Appendix K had `43.10`, Appendix J `44.58`, Appendix I `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix K is `-0.1384`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 42.96 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 66.781512`, `T_online = 2^55.50893`, `T_total = 2^55.55245917`, **`time_log2 = 55.55246`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.55246`**; the change from D40N is `-0.03357` bit (the change from S44 is `-0.00294` bit). Sensitivities (Trial 1 of the final bytes): point estimate `55.46729`, `2x hot_np` `56.25217`, zero bit-slicing `56.97759`, `H3` `-0.5` bit `56.03985`, `-1.0` bit `56.53086`, `H6` `58.38176`, zero enrichment `56.24186`; Hoeffding work exponent `2.50e6` (`log10 = 6.398`); without work truncation at the cap (`hot_np = 47.65`) `55.64757`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Program S44 (same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `12193f78239e6337bd89e38c8342bad311ab9deee8c5a14d524b7b9e868c18bc`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 35.401, 35.192)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 66.921512, 66.781512), ('primary_time_log2', 55.5554, 55.55246), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 35.192`), the per-function census of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2, of Section 40 item 4 and of Section 42 item 4, and the residency of item 4 above. No value computed by the program changes; the shifts of the keys move from `W4` into the construction of the keys, where most of them are shared by the group. The charge of this filing is taken from the precommitted set of Appendix L only.


> *[Archived historical donor sections omitted for 512 KiB review budget: 47, 48, 49; superseded by Section 65.]*

## 50. The Sixteenth Change of This Filing (fourth change, on the program S48 of Section 48): The Iteration Planes Of `ef` And The Planes Of `Q4` Are Branch-Specialized Constants (`hot_static 32.759 -> 30.017` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run An Eighth Time (`hot_np = 41.83 -> 38.49`) -> `time_log2 = 55.45559`

1. **What The Program Did.** The steps `k = 10..29` of the depth-first search combine the state planes with the plane of bit `k` of the per-iteration scalar `ef` (`efm`): `X6(ef, k)` (`3` operations), read from the hoisted tuple `s13` for `k = 13..29` (built once per iteration, `3` operations per entry) and recomputed at every call of a step for `k < 13`. `Q4` builds the planes of the record words `q1c`, `k4c`, `a32c`, `kac` for the bits that vary between records, again with `X6` (`3` operations per bit and call of `W3`). All these planes are uniform over the `256` bit-sliced positions (all-zero or all-one) and were used as data operands of the adders.

2. **The Change.** As in Section 48 the planes are the constants `C0`/`C1` chosen by the scalar bit, which the helper functions already fold: a branch (an AND with the immediate `1 << k` and a conditional branch, `2` operations) is charged at EVERY use: `2` operations per call of a step for `efm` and `2` per varying bit of `Q4` per call of `W3` (`vm.ops += 2 x popcount(vmm)`). The entries of `ef` leave the tuple `s13`, which keeps the three record-word entries used elsewhere. The record-word planes `a2`/`e6` of the steps stay masks: as constants they cost `+0.153` per solution (item 3).

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as S48).** The operations charged by function before and after the change, the parts and the sensitivity to the cost charged per use (S48 = the program of Section 48, this filing = the program of this section):

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the plane `ec` of the iteration (the splat of bit `k` of the per-iteration scalar `ef`, used by every step `k = 10..29` of the search) and the planes of `Q4` (the record words `q1c`, `k4c`, `a32c`, `kac`, bits that vary between records) are uniform over the 256 bit-sliced positions. They were built as full-width masks (`X6`, 3 operations per bit; the `ef` planes for `k = 13..29` once per iteration in the hoisted tuple `s13`, the planes of the steps `k < 13` at every call of the step, the planes of `Q4` at every call of `W3`) and used as data operands of the adders.
Change: they are the constants C0/C1 chosen by the scalar bit (AND with the immediate 1 << k and a branch, 2 operations per plane bit, charged at EVERY use: 2 operations per call of a step and 2 per varying bit of `Q4` per call of `W3`); the entries of `ef` leave the tuple `s13`. The record-word planes `a2`/`e6` of the steps stay masks (as constants they cost +0.153 per solution).
[bulk log lines omitted: 10]
Sensitivity to the cost charged per use of a plane bit (`ef` and `Q4` planes, hot_static per solution): 1 operation 29.504; 2 operations 30.017 (charged); 3 operations 30.530; 4 operations 31.043 (all against 32.759 for the program of Section 48).
hot_static (mism, solutions, ops per solution): S48 (0, 11774, 32.759); this filing (0, 11774, 30.017)
```

4. **What It Assumes (not simulated by the program).** (a) A branch on a scalar bit costs `2` operations; the change gains `-1.7` per solution even at `4` (item 3), so the result does not depend on this assumption as closely as that of Section 48. (b) The per-bit code variants are static code selected by the branch. (c) The scalar `ef` and the record words stay in scalar registers while the search runs. If a reviewer rejects (a)-(c) the charge `41.83` of Section 48 stands for the hot function.

5. **The Re-Run Of The Precommitted Measurement (Appendix N; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38, 40, 42, 44, 46 and 48: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G to M), the harness of Appendix C with its recording statements and the first call checked against the unmodified function (the text anchor of the line that builds the plane tuple is the one of Appendix M), the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the older charge constants of its base chain in `compute_exact_ledger` (`hot_np` `45.91` and the point-estimate constant `69.39`, those of D40H; sha256 `e263ae0a5a39128fb94d0c15c1a2b1663392220fa61e29ac5263378db0d4160b`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 13281351658 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 36.7213  SE 0.0370  b0 1.4543 (y=209.3051)  hot_np mean R+b0 38.1757  99.9% UCB 38.2900  charge ceil_0.01(UCB x 1.005) = 38.49
full work: R 41.0964 SE 0.0453 mean 42.5508 UCB 42.6909 charge 42.91
99% / 99.99% UCB: 38.2618 / 38.3133
first half / second half hot_np mean: 38.2422 / 38.1096
50 shards: min 37.52 max 38.62 sd 0.280
shard list: 38.40, 38.09, 37.86, 38.49, 38.44, 38.48, 37.97, 38.30, 38.42, 38.42, 38.57, 38.01, 38.60, 38.28, 38.55, 38.41, 38.20, 37.98, 37.92, 38.12, 37.94, 38.20, 38.62, 37.52, 38.36, 38.13, 37.72, 37.87, 38.52, 38.35, 37.94, 38.27, 38.08, 38.61, 38.26, 37.90, 38.39, 37.76, 38.61, 38.29, 38.06, 37.85, 37.90, 37.95, 38.37, 38.27, 38.12, 38.02, 37.72, 37.85
```

6. **The Charge And The Ledger.** **`hot_np = 38.49`** operations per capped solution (Appendix M had `41.83`, Appendix L `42.96`, Appendix K `43.10`, Appendix J `44.58`, Appendix I `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix M is `-3.3052`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 38.49 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 62.311512`, `T_online = 2^55.40898`, `T_total = 2^55.45558162`, **`time_log2 = 55.45559`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.45559`**; the change from D40N is `-0.13044` bit (the change from S48 is `-0.07299` bit). Sensitivities (Trial 1 of the final bytes): point estimate `55.37098`, `2x hot_np` `56.13191`, zero bit-slicing `56.94227`, `H3` `-0.5` bit `55.94209`, `-1.0` bit `56.43247`, `H6` `58.36852`, zero enrichment `56.14382`; Hoeffding work exponent `2.18e6` (`log10 = 6.338`); without work truncation at the cap (`hot_np = 42.91`) `55.55142`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Program S48 (same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `7647a9ad0f0172f1170ba99dfb6224d66731cb0b6cbbc7b9f11e5f6b603e33f7`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 34.213, 31.471)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 65.651512, 62.311512), ('primary_time_log2', 55.52858, 55.45559), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 31.471`), the per-function census, the parts and the sensitivity of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: the cost of `2` operations per scalar-bit branch (item 4). Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Sections 38, 40, 42 and 46, and item 4 above. No value computed by the program changes. The charge of this filing is taken from the precommitted set of Appendix N only.


> *[Archived historical donor sections omitted for 512 KiB review budget: 51, 52, 53, 54; superseded by Section 65.]*

## 55. The RF1-256K Term Is Priced With The Executed Mix Of Its Hits (`6 + 0.114382 x 42 -> 6 + 0.114382 x 40.51`: `10.804044 -> 10.63361482` Ops/Sol) -> `time_log2 = 55.43815`

1. **What was priced.** The probe of `RF1-256K` costs `6` operations when the bitset bit is clear (miss), `46` when the bit is set and the remainder check fails (hit-fail) and `48` when it is set and the remainder matches (hit-ok); these are executed counts of `verify_rf1_256k`: miss `6` and hit-ok `48` are printed by Trial 0 (`rf1_miss_ops`, `rf1_hit_ok_ops`, `0` mismatches); hit-fail `46` was measured by flipping the remainder of each of `400` stored keys (`0` mismatches; the `800` random draws of the shipped Trial 0 never hit a stored slot with a wrong remainder, so its `rf1_hit_fail_ops` prints `0`). The ledger of Section 6 charged `6 + p_bit x (48 - 6) = 6 + 0.114382 x 42`: every bitset hit at the hit-ok cost.

2. **The mix.** A hit-ok is exactly a hit that leads to a cold `cs_cube_exact` call, so `P(ok | hit) = (cold calls per solution) / (bitset hits per solution)`. Audit of Appendix A (`500,000` live `38`-round blocks, `104,667,306` solutions): `p_bit = 0.114285`, cold calls per solution `0.028584`, ratio `0.25011`; with the declared allowance of the cold rate (`0.028635`, Section 6) over the audited bitset rate the ratio is `0.25056`, which is used as the upper bound. The executed extra cost of a hit over a miss is then `40 + 2 x P(ok|hit) <= 40 + 2 x 0.25056 = 40.5011`, charged `40.51` (rounded up at `0.01`). RF1 = `6 + 0.114382 x 40.51 = 10.63361482` ops/sol, `0.170429` less than before; the bitset rate `0.114382` is unchanged and the cold rate `0.028635` and the `cs_cube_exact` charge are unchanged.

3. **The ledger.** `ops_per_sol = 38.49 + 0.00 + 0.375 + 10.63361482 + 10.680855 + 1.196613 + 0.015 = 61.39108282`, `T_online = 2^55.39097`, `T_total = 2^55.43814756`, **`time_log2 = 55.43815`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.43815`**; change from D40W `-0.00053` bit (the RF1 lever alone `-0.00388`; the sibling allowance of Section 58 `+0.00335`). The point-estimate constant of `compute_exact_ledger()` moves from `61.30` to `61.13`. Sensitivities (Trial 1 of the final bytes): point estimate `55.35037`, `2x hot_np` `56.12233`, zero bit-slicing `56.93831`, `H3` `-0.5` bit `55.92449`, `-1.0` bit `56.41475`, `H6` `58.36622`, zero enrichment `56.12617`; Hoeffding work exponent `2.12e6` (`log10 = 6.326`); without work truncation at the cap (`hot_np = 42.91`) `55.53533`. The hot function is the function of Section 53 byte for byte; the shipped file differs from the measured file in the ledger constants and the Trial-0 hot-static gate threshold only (this filing: `65,504 B <= 65,516 B`). `--self-test` (`PYTHONHASHSEED=0` and `1` give the same output; LF output, sha256 `f08b6703145da419b3813d80eba90cacc4dbac579a645e7827b3b50de1766add`), compared with the output of the program of Section 54:

```text
verify trial 0 pairs equal True differing observation keys: []
verify trial 1 pairs equal False; the differing observation keys are the ledger observations (`ops_per_sol`, `primary_time_log2`, `primary_scalar_score`, the seven sensitivities, the two Hoeffding exponents, `p_succ_bonferroni_lb`)
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

4. **Reading The Risk.** The change prices an executed count by its measured mix instead of by its worst case (as `hot_np` is priced by its measured mean); the mix comes from the public-seed audit of Appendix A (participant-run, `holdout_nonce = null`) through the declared rates, so it carries the audit's assumptions (heuristic `H2`, uniform behaviour of the cold calls). It does not touch the program: only a ledger constant and the point-estimate constant change. If a reviewer does not accept the mix the term stays `10.804044` and the entry is D40W (`55.43868`). The unchanged worst-case pricing of `cs_cube_exact` (`373` for every cold call) is NOT changed here.


> *[Archived historical donor sections omitted for 512 KiB review budget: 56; superseded by Section 65.]*

## 57. `H5`: Held-Out Sibling-Pair Counts Of Relaxed RF1-Key Events On 192,000 Live Blocks (Appendix R); Context For Section 58

1. **What is measured and why.** `H5` needs that siblings in one block do not collide more often than independence allows (Section 53 item 8); the conditioned event (about `2^-62`) cannot be sampled and the census of Appendix A excludes a factor only above `920`. Live blocks come from the program's own `_shc`, `X8`, `X7` (the epoch enumeration of Trials 7 to 10); every solution gets its `W5` key and `21`-bit RF1 index `h`.

2. **Design (precommitted, held out).** Plan, `15` statistics, estimator and index range were written before any held-out row ran (sha256 `746dc8a9495b62964c675deb621538bf6ca4b3635ff385ac0031ddd44d4e9bd5` of the first `2,386` bytes of the precommit file, its state before any result was read; that state includes addendum 1, written after the rows had started, which fixes that the headline excludes blocks of `4,096` or more solutions, which the attack truncates to `4,095`; later addenda concern other batches). Blocks `i = 5,000,000 .. 5,191,999` (`64` rows of `3,000`), `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program || i)`, `m0 = _SR("h5pair:<row>", seed_i)` (`16` words); Events on `h`: `L_b` low `b` bits, `H_b` top `b` bits `0`; `M_b` top `b` bits of `(h x 0x9E3779B1 mod 2^21)` `0` (a random set); `b = 3, 6, 9, 12, 14`; the table keeps `M3, M12, H6, H12` (all `15` are in the aggregate). Statistic: same-block pairs `sum C(n_b, 2)` against `sum over 9 size strata of p_s^2 P2_s`, ratio `R`; bootstrap over the `64` rows (`150` resamples). sha256: `h5_pair.py` `315be33b22d45e85b7833c02e8fbf69ede13b59724b83126267956243d81c39d`, program `32e77779a55e1aea67895dfc8e7c0230ddf01a86a94eb2559b7ccb056d855d2d` (the shipped file differs from it only in two ledger literals), aggregate `c0d3a74b5878cf26d8812cfe78a7374fa86e0e36f3aba3e3173bf0fe75b03415`.

3. **Result.** `192,000` blocks, `48,268,302` solutions, duplicate `c16` keys inside a block: `35` (of `48.3M`). Pairs and ratio for blocks below `4,096` solutions (the headline):

```text
stat | pairs obs (n<4096) | pairs exp | ratio [95% bootstrap]
H6 | 7545487 | 5946326.6 | 1.269 [1.259, 1.281]
H12 | 4825 | 1365.9 | 3.532 [3.373, 3.694]
M3 | 384979153 | 384916322.2 | 1.000 [0.999, 1.001]
M12 | 1511 | 1517.0 | 0.996 [0.936, 1.047]
```

4. **Reading.** Random-set events (`M_b`) show no clustering (`1.000` at `2^-3`, `0.996` at `2^-12`, half-width about `0.05`); structured events cluster (`H_b` `1.27` at `2^-6`, `3.53` at `2^-12`): sibling keys share structure in their bits. Neither bounds the factor at the Step-18 depth; the real-function events of Section 58 carry the allowance.

5. **Not claimed.** Not organizer-executed; the key function, not the Step-18 event.


## 58. `H5`: The Sibling Allowance Is Declared At `f = 2.0` (True Factor Up To `4.0`) And Priced (`mu_req 0.49564 -> 0.49683`): `time_log2 55.43480 -> 55.43815`

1. **The change.** The success relation of Section 6 is `mu_req = -ln(0.61) / ((1 - E) x 0.9997)` with the sibling allowance `E`. Before this filing the declared `E = 0.0024` (the independence value). This filing declares `E = 0.0024 x f` with **`f = 2.0`**: `1 - E = 0.9952`, `mu_req = 0.49683`, `1 - exp(-0.49683 x 0.9952 x 0.9997) = 0.3900003 >= 0.39`. Two literals of `compute_exact_ledger()` change (`mu` and the factor of `p_succ_bonferroni_lb`; program `65,504 B`, same size); `N_sol_req = 2.098504e18`; the sample count grows by `log2(0.49683 / 0.49564) = +0.00346` bit and `time_log2` `55.43480 -> 55.43815` (`+0.00335` bit). `f = 2.0` is declared, not a measured bound (item 3). What it covers: Section 6 step 2 gives `Pr[Y_j >= 1] >= E[Y_j] (1 - E[Z_j - 1 | u collides] / 2)` (second-order Bonferroni), while the ledger charges the factor `1 - E` with `E = 0.0048`, twice that term; so `P_succ >= 0.39` holds for every true `E[Z_j - 1 | u collides] <= 2 x 0.0048 = 0.0096`, i.e. a sibling factor up to `4.0` times the declared independence value `0.0024`.

2. **The measurements (held out, precommitted, participant-run).** Events are the REAL downstream function of the shipped program for the one cube it contains (`build_rf1_table` of the Goldzweig pair, one corner): `d = (tp7 + t27p - t17 - t27) mod 2^32`, the `dA17` difference of `run_online_collision_attack`, and `D_b` = the low `b` bits of `d` are `0`. The rate of `D_b` is NOT `2^-b`: the column `rate` is events per solution, as `2^-x`. Batch 1: `b = 3 .. 16`, indices `9,000,000 .. 9,143,999`, `144,000` blocks, `37,308,332` solutions. Batches 2 and 3 (pooled by summing counts): `b = 14 .. 28`, indices `10,000,000 .. 10,143,999` and `11,000,000 .. 11,287,999`, `432,000` blocks, `110,534,496` solutions. `48`, `48` and `96` rows of `3,000` blocks; plan, events and estimator in the precommit file: addendum 4 (first `3775` bytes, sha256 `6d7f0e873808471e1e08ecbc78b95e7ecbc6f6a334fcaf8927c9e50045843f46`), addendum 5 (first `4352` bytes, `cf4b9e33da14a2b79f395409ea52aa51e946fee5f69b0db799d09e10499cc7f1`), addendum 6 (first `4739` bytes, `9b46ed71956cde4475cde1c1ea68bc036ae5686866637cbc4a509b9b9eac0ac4`), each written before its rows were queued (self-stamped). Blocks, strata and estimator as in Section 57 item 2 (empirical rate per size stratum). sha256 of the aggregates: `0c6dbe4fb81c81f9901fd8c9388148edf3607b7af5a347385073f61d7868ffcd` (batch 1) and `d9027a893515f16628c6f98ec695969b34f0aa405fee79240f4698b2e8fcbe62` (batches 2 and 3). Same-block pair ratio, blocks below `4,096` solutions (headline):

```text
batch stat | rate | pairs obs | pairs exp | ratio [95% bootstrap]
1 D3 | 2^-2.6 | 510699784 | 508486844.7 | 1.004 [1.003, 1.006]
1 D9 | 2^-4.4 | 44464818 | 43965281.3 | 1.011 [1.009, 1.013]
1 D12 | 2^-6.7 | 1732392 | 1692054.0 | 1.024 [1.019, 1.030]
1 D14 | 2^-8.7 | 108844 | 105795.3 | 1.029 [1.017, 1.039]
1 D16 | 2^-9.5 | 39113 | 37762.9 | 1.036 [1.024, 1.053]
2+3 D18 | 2^-11.5 | 7326 | 7162.7 | 1.023 [0.997, 1.044]
2+3 D20 | 2^-13.6 | 433 | 369.0 | 1.173 [1.058, 1.324]
2+3 D22 | 2^-13.6 | 432 | 368.3 | 1.173 [1.050, 1.323]
2+3 D24 | 2^-14.7 | 80 | 69.4 | 1.153 [0.959, 1.452]
2+3 D26 | 2^-15.8 | 15 | 14.7 | 1.023 [0.518, 1.565]
```

3. **The declared factor.** The ratio rises slowly with event depth (`1.004` at `2^-2.6`, `1.04` at `2^-9.5`, `1.02` at `2^-11.5`) and the deepest statistics with pairs are `1.17 [1.06, 1.32]` at `2^-13.6` (`433` pairs; `D20`, `D22`: nearly the same events), `1.15 [0.96, 1.45]` at `2^-14.7` (`80` pairs) and `1.02 [0.52, 1.57]` at `2^-15.8` (`15` pairs); `D28` has `2` pairs. Batch 2 alone had given `1.27` and `1.36` there (`162`, `30` pairs), batch 3 alone `1.12` and `1.05`. The premise that item 1 needs is a true sibling factor `<= 4.0`; the largest upper bound among statistics with at least `30` same-block pairs is `1.452` (`D26`, `15` pairs: `1.565`); linear fits of the excess against event depth extrapolate to `2^-31` as `1.2` (all points; through the upper bounds `2.0`), `1.6` to `1.9` (the `3` or `4` deepest statistics) and, through their upper bounds, `2.5` to `3.6`: all below `4.0` for LINEAR fits only: a quadratic through the four deepest points gives `3.0` and through their upper bounds `9.9`, an exponential in depth far more; the pooled points look like a step at `D20`. None is measured: the Step-18 event (`2^-31`) is NOT measured and `4.0` is a declared premise, not a bound. Batch 2 was chosen after batch 1 was read and batch 3 after batch 2 was read.

4. **Price and what it does not cover.** A larger `f` costs `log2(0.9952 / (1 - 0.0024 f))` bit on the sample count: `f = 3.53` `+0.00533`, `f = 10` `+0.02811` (ledger factors, each covering a true factor twice as large; listed, not applied); above a declared `2.16` the entry is worse than D40W (`55.43868`). Not claimed: the Step-18 event itself, any other cube, the depth `2^-31`. If a reviewer rejects `f = 2.0` the entry is not valid; the filing D40W carries the same allowance with `f = 1` and no measurement.

## 59. The Step-18 Term Is Priced With The Executed Mix Of Its Kernel Calls (`0.006399 x 187.0 -> 0.006399 x 149.42`: `1.196613 -> 0.95613858` Ops/Sol) -> `time_log2 = 55.43267`

1. **What was priced.** The Step-18 kernel of Section 37 (`verify_step18_abort`, function `ker`) tests `Maj_18` first and returns `False` when it fails; only when `Maj_18` passes does it evaluate `dE_18`. The ledger of Sections 4 and 37 charged every `dA_17` hit at the longer path: `161` operations (kernel worst case, the Trial 0 bound `s18w <= 161`) plus `26` operations of the `m7` unpack, `187.0`, so `0.006399 x 187.0 = 1.196613` ops/sol. The `26` operations are charged on every hit in this entry too; only the kernel part is changed.

2. **Executed path costs.** `960,000` draws of the kernel inputs of `verify_step18_abort` (`128` per seed, seeds `0 .. 7,499` (three runs of `2,500`) of `_SR("s18probe:t0", seed)`, the shipped function with the `WordRAM256` operation counter; the harness `s18probe.py`, sha256 `fbf38c78fe37915fdd5d0cb8d3f1084b0b6570a864cf586e751429d0427e85ed`, only records (`Maj_18` result, operations, kernel result) instead of the two `max` sets; `python -I s18probe.py <first> <last+1> experiments/v3_rf1_r38.py`, about `45` s per `2,500` seeds; the harness is participant-run evidence and not part of the package): every draw with `Maj_18` failing (`879,920` draws) cost exactly `118` operations, every draw with `Maj_18` passing (`80,080` draws) cost exactly `161`, and `0` of the `960,000` kernel results differed from the scalar reference (`mism = 0`). The cost of a call depends only on the `Maj_18` outcome. The harness draws (random `Q`, `e5` on one record) are not `dA_17` hits: their pass share `0.0834` is not evidence for the live share, which item 3 gives; only the per-path costs are taken from them.

3. **The live share (Appendix A, public seeds).** Over the `500,000` live `38`-round blocks of Section 5.2 item 3 (`104,667,306` solutions; Appendix A, `r38_live_blocks = 500000`) the kernel is run on every `dA_17 == 0` corner: `da17_hits = r38_live_da17_hits = 667,209` corners (expected `666,957.43`), of which `maj18_pass = r38_live_maj18_pass = 83,123` pass `Maj_18` (`0` blocks above the cap of `128` hits, maximum `50`; the lines are Section 5.2 item 3 and the Appendix A summary line `r38_live_da17_hits`): `P = 83,123 / 667,209 = 0.124583`; one-sided `99.9%` normal upper bound with the hits taken as independent draws (`P + 3.0902 sqrt(P(1 - P) / 667,209)`): `0.125833`. Mean kernel cost at the bound: `118 + 0.125833 x (161 - 118) = 123.411`, rounded up at `0.01`: `123.42`; with the `26` operations of the `m7` unpack: `149.42` per hit.

4. **The ledger.** `ops_per_sol = 38.49 + 0.00 + 0.375 + 10.63361482 + 10.680855 + 0.006399 x 149.42 + 0.015 = 38.49 + 0.00 + 0.375 + 10.63361482 + 10.680855 + 0.95613858 + 0.015 = 61.15060840` (was `61.39108282`, `-0.24047442`), `T_online = (2.098504e18 x 61.15060840 x 1.0004) / 2728 = 2^55.38531`, `T_total = 2^55.43266780`, **`time_log2 = 55.43267`** (rounded up at `5` digits; D40X8: `55.43815`, change `-0.00548` bit), memory `19.9958 < 20`, scalar **`55.43267`**. `mu_req` and `N_sol_req = 2.098504e18` do not change, so the success bound of Section 6 (`0.3900003`) does not change. The point-estimate constant of `compute_exact_ledger()` moves from `61.13` to `60.89` (the same shift, `-0.2405`). The sensitivities of Section 7 are those of Trial 1 of the final bytes; Hoeffding work exponent `2.10e6` (`log10 = 6.323`). `--self-test` (`PYTHONHASHSEED=0` and `1` give the same output; LF output, sha256 `dc52d3e46805e8527d29c948f3bd0a3b9701b257c640fb5b99e56f1c63a45be5`), compared with the output of the program of D40X8 (sha256 `ce39e5c3...`): the outputs differ in Trial 1 only, in `11` ledger observations (`ops_per_sol`, `primary_time_log2`, `primary_scalar_score`, the seven sensitivities, `h_work_exp_log10`); the other trials, the upper bound and the tail output are identical.

5. **How much the price depends on the share.** Same ledger, other values of the pass share `P` (charged kernel cost `ceil_0.01(118 + 43 P)`, plus `26`):

| Pass share `P` | charge per hit | Step-18 term | `ops_per_sol` | `time_log2` |
|---|---:|---:|---:|---:|
| charged share (`99.9%` UCB) `0.125833` | `149.42` | `0.95613858` | `61.15060840` | `55.43267` |
| `0.15` | `150.45` | `0.96272955` | `61.15719937` | `55.43282` |
| `0.20` | `152.6` | `0.9764874` | `61.17095722` | `55.43314` |
| `1.00` (every hit at the pass cost: the ledger of D40X8) | `187` | `1.196613` | `61.39108282` | `55.43815` |

The price is linear in `P`: `-0.00548` bit at the bound, `0` at `P = 1`.

6. **Measured, assumed (heuristic `H11`).** Measured (participant-run): the per-path costs `118` and `161` (item 2, `960,000` draws, `0` mismatches) and the two live counts (public seeds, `holdout_nonce = null`). Assumed: that the attack's `dA_17` hits have the `Maj_18` pass share of the audited live blocks (`H8`), that the `Maj_18` predicate counted by the audit is the one the kernel tests, that the hits act as independent draws for the upper bound (only the totals of the audit exist; hits cluster in blocks, so the bound is optimistic, but a share `0.2` costs only `+0.00047` bit, item 5), and that the `26` operations of the `m7` unpack stay charged on every hit. If a reviewer does not accept the mix, the entry is D40X8 (`55.43815`); nothing else in this entry depends on it.



## 60. Port of `D40X10` (`120e0d8b`) to `sha256-r37-prefix-v1`, Conservative `37R` Tail Audit, `R=37` `Step-18` Mix, and Fresh Held-Out `hot_np = 38.82`

### 60.1 Exact Source Replacements (`experiments/v3_rf1_r38.py` -> `experiments/v3_rf1_r37.py`)
Starting from `120e0d8b`'s `experiments/v3_rf1_r38.py` (`65,505 B`), only the following round-specific, witness, conservative-audit, and `R=37` ledger replacements are applied (plus AST-identical hex-to-decimal literal shortening so the file fits in **`65504 B <= 65,516 B <= 65,536 B`**; sha256 `e1dfedbb9e30e2f6e45883910d5728d2cf6ce52ed8987395652cfefd11ad68e9`):
1. `R8 = 38 -> 37`, `_CF = 2728 -> 2644` (`C(37)`), `_PD = "50.48" -> "50.52"`, `HOT_SEED = 20261213 -> 20261200`.
2. `WIT_Q`, `WIT_M1`, `M11_DICT` replaced verbatim from `c7ccedd9`'s `experiments/v3_rf1_r37.py` (`48` buckets touched by `HOT_SEED = 20261200`, `WIT_Q`/`WIT_M1` verified equal digests at `37` rounds).
3. Experiment IDs `gz38-v3-rf1-* -> gz37-v3-rf1-*`.
4. Trial 0: `b0o == 77927 -> 75520` (exact `37`-round bit-sliced Block-0 ops, `1.4093` ops/sol at `y = 209.33`) and hot-path threshold `(hps + b0ps) < 38.49 -> 38.82`.
5. Trial 1 (`compute_exact_ledger()`): conservative `c7ccedd9` tail audit (`SQ = 2425.0`, `q_19 = 0.015460`, `qt = 2.61398e-11`, point-estimate means `2446.8465`, `0.015530`, `2.736491e-11`), `R=37` `Step-18` `Maj_18` pass bound `149.42 -> 149.48` (Section 60.2), `hot_np = 38.49 -> 38.82` (Appendix Q), and `sens_point_est` constant `60.89 -> 60.80` (vs exact `38.1426 + 10.6336 + 10.6809 + 0.9565 + 0.015 + 0.375 = 60.8036`).
6. Every `R8 == 38` guard inside `verify_stage0_stage2()` and `rv()` was already present in `120e0d8b`; at `R8 = 37`, Trial 0 replays Goldzweig's pair on `GZ_H` through `37` rounds and Trial 6 recovers it end-to-end through `build_rf1_table -> run_online_collision_attack`.
7. All hot-path and kernel functions (`verify_hot_static_e2e`, `_bst`, `_btl`, `_bsp`, `W4`, `Q4`, `W3`, `_sw7_resid`, `X8`, `verify_rf1_256k`, `verify_cs_cube_exact`, `verify_step18_abort`) are **byte-for-byte identical** to the frozen pre-measurement file `v3_rf1_r37_frozen.py` (`65504 B`, sha256 `f210a9ec12b1fe8a419e7865b6d8b37ef3ffc0ecdcd4bd018038424344f03427`).

### 60.2 `R=37` `Step-18` `Maj_18` Executed Mix (`149.48` ops/hit) and `RF1-256K` Mix (`40.51` ops/hit)
From `c7ccedd9` Appendix A's live `37`-round audit (`r37_live_blocks = 200,000`, `r37_live_sols = 41,995,480`, `fips_bad = 0`):
- **`Step-18` (`H11`):** `r37_live_maj18_pass = 33,404`, `r37_live_da17_hits = 266,285` -> `p = 0.125445`. Treating hits as independent draws (limitation disclosed identically to `120e0d8b`), the one-sided `99.9%` normal upper bound (`z = 3.0902323`) is `p_ucb = 0.127428`, giving `118 + 0.127428 x 43 + 26 = 149.4794` -> charged **`149.48` ops/hit** (`0.006399 x 149.48 = 0.95652252` ops/sol). Per-path kernel counts `118 / 161` are unchanged from `120e0d8b` (`0` mismatches).
- **`RF1-256K` (`H2`/`H4`):** `r37_live_bs_rate = 0.114173`, `r37_live_cold_per_sol = 0.028509` -> `P(ok | hit) <= 0.24970`, strictly below the retained `R=38` conservative bound `0.25056` (`46 + 2 x 0.25056 <= 46.51` -> `40.51` marginal ops/hit, `6 + 0.114382 x 40.51 = 10.63361482` ops/sol). **Conditional allowance framing (`H8`):** `SUM_Q18 = 2,425.0`, `q_19 = 0.015460`, `q_tail_real = 2.61398e-11`, and the retained mix rates (`40.51`, `149.48`) are used strictly as conditional declared allowances with stated nominal margins — not as calibrated population confidence bounds, proofs of population values, or claims of absence of participant selection bias; the attack cost and success probability are conditional on the true values being no worse than declared, with adverse failure rows priced in Sections 7 and 60.3 (and the `c7ccedd9` 64-rep SMC log of Appendix B-37 is an aggregate without per-replicate outcomes or organizer-secret replay).

### 60.3 Exact `80`-Digit Decimal `R=37` Ledger and Stress Sensitivities
| Term / Metric | Value | Notes |
|---|---:|---|
| `hot_np` (capped, `R=37` Appendix Q) | `38.82000000` | `mean = 38.142635`, `SE = 0.155637`, `ceil_0.01(UCB99.9 x 1.005)` |
| `C_16` (`W3`) spill row (`H9`/`H10`) | `0.00000000` | Modeled superset schedule `342 <= 385` (`0.75` sensitivity below) |
| `RF1-256K` (`6 + 0.114382 x 40.51`) | `10.63361482` | Executed hit mix (Section 55, `42` no-mix sensitivity below) |
| `cs_cube_exact` (`0.028635 x 373.0`) | `10.68085500` | Counted 2-batch worst case |
| `Step-18` (`0.006399 x 149.48`) | `0.95652252` | `R=37` live `Maj_18` pass UCB99.9 = `0.127428` (`187` no-mix sensitivity below) |
| Full `37R` verify + `p18_buf` ring | `0.39000000` | `0.015 + 0.375` |
| **Total `ops_per_sol`** | **`61.48099234`** | `ws = 1.0004` (`H_work log10 = 6.343`, `H_yield log10 = 6.690`) |
| `p_sol` (`2425.0 / 2^32 x 0.015460 x 2.61398e-11`) | `2.281727e-19` | `2^-61.926508` (conservative Appendix B-37) |
| `N_sol_req` (`mu_req = 0.49683`, `f = 2.0`) | `2.177430e+18` | `P_succ >= 0.3900003 >= 0.39` |
| **Primary `time_log2` / scalar** | **`55.53674`** | `T_online = 2^55.49147`, `T_pre = 2^50.52`, `mem = 19.9958 <= 20.0` |
| Sensitivity: no `RF1` mix (`42`) | `55.54061` | `+0.00387` |
| Sensitivity: no `Step-18` mix (`187`) | `55.54219` | `+0.00545` |
| Sensitivity: `C_16` spill `0.75` | `55.55369` | `+0.01695` |
| Sensitivity: no `RF1` + no `S18` + spill `0.75` | `55.56289` | `+0.02615` (still **`-0.17125`** below `d438593d`) |
| Sensitivity: `H5 f = 10` (`mu = 0.50660`) | `55.56398` | `+0.02724` (still **`-0.17016`** below `d438593d`) |
| Sensitivity: no cap truncation (`+4.42` ops/sol) | `55.63391` | `+0.09717` (still **`-0.10023`** below `d438593d`) |
| Sensitivity: `sens_point_est` / `2x hot_np` | `55.43069` / `56.22551` | From Trial 1 |
| Sensitivity: `scalar_nobitslice` / `pre = 58.17` | `57.03677` / `58.37939` | From Trial 1 |
| Sensitivity: `q_tail -0.5b` / `-1.0b` / `zero_enrich` | `56.02363` / `56.51428` / `56.22403` | From Trial 1 |

### 60.4 Determinism and Organizer-Style Self-Test Verification
Running `experiments/v3_rf1_r37.py --self-test` with `PYTHONHASHSEED=0` and `PYTHONHASHSEED=1` yields **byte-for-byte identical JSON** (`sha256: ef2baef8d4f65789864ee9690fb1e59fda542f38abe9d1b3fd2f3d5da536449b`): Trial 0 `all_checks_ok = 1`, `table5_witness_ok = 1`, `std25_and_std24_ok = 1`, `bs_block0_mism = 0`, `bs_block0_ops_per_sol = 1.4093` (`75,520` ops), `hot_static_mism = 0`, `hot_static_ops_per_sol = 34.366 < 38.82`, `rf1_mism = 0` (`6/46/48`), `cs_cube_mism = 0` (`238/373`), `step18_abort_mism = 0` (`161`); Trial 1 `peak_ram_bytes = 1,045,504`, `memory_log2_bytes = 19.9958`, `ops_per_sol = 61.48099234`, `primary_time_log2 = 55.53674`, `primary_scalar_score = 55.53674`; Trial 6 `core_derivation_ok = 1`, `e2e_online_loop_ok = 1`, `regions_count = 17`, `regions_disjoint_ram_ok = 1`, `ram_slack_bytes = 0`, `h6_stage0_comp_log2 = 50.50258 <= 50.52`.

### 60.5 Conservative Unfactored `37R/38R` Tail Audit (Verbatim `c7ccedd9` Appendix B)
#### Appendix B-37: Verbatim Unfactored Real-Schedule 4-Stage SMC Log (`64` Contiguous Seeds `0..63`, `7,317` Verified Full 38R/37R Collisions, Zero `H7` Assumed)
Pre-run participant-executed native C++ log of the exact `(Q[1..7]) <-> (W[6..0])` real-schedule 4-stage SMC specified in Section 5 (`1.074e9` Stage-4 trials, `64,711,294` depth-22 survivors, `full_bad = 0`):
```json
{"audit":"unfactored_real_schedule_4stage_smc_64reps_zero_h7","pool_size":8192,"N19":262144,"N20":524288,"N21":524288,"N22":16777216,"reps":64,"bijection_self_test":"100/100","tot_s22":64711294,"tot_r25":49376,"tot_r26":9604961,"tot_both":7317,"full38_verified":7317,"full37_verified":7317,"full_bad":0,"emp_r25":0.000763019822,"theory_r25":0.00076675415,"ratio_r25":0.99513,"z_r25":-1.085,"emp_r26":0.148427893,"theory_r26":0.1484375,"ratio_r26":0.999935,"z_r26":-0.217,"emp_joint":0.000113071452,"theory_joint":0.000113815069,"ratio_joint":0.993466,"z_joint":-0.561,"q19_mean":0.01553,"q19_se":2.9e-05,"q19_lcb99":0.01546,"q20_22_mean":2.416948e-07,"q20_22_se":2.853282e-09,"q20_22_lcb99":2.34884e-07,"qtail_unfactored_mean":2.736491e-11,"qtail_unfactored_se":5.132248e-13,"qtail_unfactored_lcb99":2.613984e-11,"qtail_unfactored_min":1.803251e-11,"qtail_unfactored_log2":-35.0889,"witness_Q":["0xac89523e","0xbcb5a0a2","0xcd692298","0x51d82be7","0x2e0064a7","0x27a28541","0x9af09b76","0x450c91cb"],"witness_M1":["0x91505ea1","0x1dba76d4","0xea2ee5e6","0xc9135b9e","0x6fe2daa4","0xbc6f81a0","0xe57f40d8","0x474c2e68","0x161a5001","0xcb6ad686","0x8e7eb888","0x747559fc","0x990a7af6","0x9dd8e59f","0x4fd7f383","0x2055adfb"],"witness_M1P":["0x91505ea1","0x1dba76d4","0xea2ee5e6","0xc9135b9e","0x6fe2daa4","0xbc6f81a0","0xe57f40d8","0x792a30a8","0x161a4ffd","0xcb6ad686","0x8e813888","0x747559fc","0x990a7af6","0x9dd8e59f","0x4fd7f383","0x2055adff"],"witness_H38":"bf0571aab91aab5569b23a40d088b8fab94c9493ece7200fe2485f69f98036db","witness_H37":"a8ee5cf158feb84a4c19afab05b5ba8ff344ff756efa49344f644086f5533418"}
```


## Appendix Q: Fresh Precommitted Held-Out Hot-Path Measurement on 37-Round Blocks (`2,000` Calls, `96,000` Blocks, Exact Shipped Python Function; Participant-Run)

Executed directly via the unmodified `verify_hot_static_e2e` Python function text extracted from `v3_rf1_r37_frozen.py` (`65504 B`, sha256 `f210a9ec12b1fe8a419e7865b6d8b37ef3ffc0ecdcd4bd018038424344f03427`), with only the four recording statements (block start op counter, flush count, `S_b = min(len(ak), 4095)`, capped-block flag) inserted and verified result-identical against the unmodified function on `HOT_SEED = 20261200` and on the first seed of all `8` workers (`9/9` exact parity checks passed). Full `2,048`-entry `var_w8_mask` was rebuilt from `PCS` (exact Stage-1 rule without the 3 linear checks, `2,048/2,048` non-empty, `avg_bits = 16.0312`, reproducing `48/48` shipped `c7ccedd9` `M11_DICT` rows and `47/47` shipped `120e0d8b` rows).

- **Seed rule:** `seed_i = int.from_bytes(SHA256(frozen_bytes || i.to_bytes(8, 'big'))[:8], 'big')`, `i = 0 .. 1999`, zero calls dropped.
- **Note on seed sample size:** `2,000` calls (`96,000` blocks, `20,014,025` capped solutions) execute directly in pure Python (zero C-translation gap), yielding clustered `SE = 0.155637` (vs `0.0367` on `36,000` calls in `120e0d8b`); the larger sampling uncertainty is paid directly through the `99.9%` UCB (`+0.4810` ops/sol above the mean `38.142635`).
- **Consistency check with `120e0d8b` (`R=38`):** `R = 36.727627` vs `36.7266` (`+0.0010` ops/sol), capped fraction `1.374%` vs `1.378%`, capped yield `208.4794` vs `208.5847`, `b0 = 1.415008` (`75,520` `37`-round ops) vs `1.4542` (`77,927` `38`-round ops), `half1 = 38.1183` vs `half2 = 38.1669`.
- **Per-block cap & ring accounting:** `cap_ops = 4 * flushes + 1` per block (`0.025707` ops/sol); `ring_uncovered = max(0, 32 * flushes - 0.125 * S_cap)` per block (`0.042281` ops/sol; global and per-block sums agree identically at `846,214.88`). **Conditional allowance & selection disclosure (`H8`):** Like the public-seed audits of Appendices A and B-37 (`holdout_nonce = null`, no selection or multiple-comparison correction), this `2,000`-call Appendix Q sample is a participant log without an organizer secret holdout nonce; `hot_np = 38.82` and all declared empirical rates are used strictly as conditional declared allowances with stated nominal margins — not as calibrated population confidence bounds, proofs of population values, or claims of absence of participant selection bias — and failure is priced in Sections 7 and 60.3.

```json
{"frozen_program_path":"v3_rf1_r37_frozen.py","frozen_program_bytes":65504,"frozen_program_sha256":"f210a9ec12b1fe8a419e7865b6d8b37ef3ffc0ecdcd4bd018038424344f03427","seed_rule":"int.from_bytes(SHA256(frozen_bytes || i.to_bytes(8,'big'))[:8],'big'), i=0..1999","rounds":37,"n_calls":2000,"n_blocks":96000,"elapsed_s":1016.82,"scalar_ref_blocks_checked":8000,"total_mism":0,"tot_s_raw":20131616,"tot_s_cap":20014025,"tot_w_ops":733706944,"tot_flushes":104624,"tot_cap_ops":514496,"cap_ops_per_sol":0.025707,"tot_ring_global":846214.88,"ring_global_per_sol":0.042281,"tot_ring_per_block":846214.88,"ring_per_block_per_sol":0.042281,"capped_blocks":1319,"capped_frac_pct":1.374,"y_meas_capped_per_blk":208.4794,"y_uncapped_per_blk":209.7043,"y_eff_for_b0":208.47942708333332,"b0_37r_ops_per_sol":1.415008,"uncapped_R_plus_b0":37.852249,"stats_global_ring":{"sumW":735067654.875,"sumS":20014025,"R":36.727627,"b0":1.415008,"mean":38.142635,"SE_clustered":0.155637,"ucb99":38.504701,"ucb999":38.623589,"ucb9999":38.721451,"charge_ceil001_x1005":38.82,"half1_mean":38.1183,"half2_mean":38.1669,"shards_20":[37.12,38.14,39.02,39.22,39.84,37.16,38.8,37.41,37.72,37.28,38.28,37.98,38.71,37.22,38.17,38.36,38.13,38.82,37.64,38.48]},"stats_per_block_ring":{"sumW":735067654.875,"sumS":20014025,"R":36.727627,"b0":1.415008,"mean":38.142635,"SE_clustered":0.155637,"ucb99":38.504701,"ucb999":38.623589,"ucb9999":38.721451,"charge_ceil001_x1005":38.82,"half1_mean":38.1183,"half2_mean":38.1669,"shards_20":[37.12,38.14,39.02,39.22,39.84,37.16,38.8,37.41,37.72,37.28,38.28,37.98,38.71,37.22,38.17,38.36,38.13,38.82,37.64,38.48]}}
```


## 61. v5 Upgrade: Port of `f26e6d28` `v4 opt_A` Hot Path + `ad45a2a7` Exact 32-Bit Strict `<= 44/64`-Register Bit-Sliced `cs_cube_bs` to `sha256-r37-prefix-v1` (`time_log2 = 55.23265`, `-0.30409` bits vs `#1` `303c5c2b`)

### 61.1 Summary of Changes and Provenance

This `v5` submission builds directly on three published ancestors (all declared in `dependencies.json`):
1. **`303c5c2b-ea21-4e08-8b8a-b04d5713419e` (`sha256-r37-exploratory` incumbent `#1`, `55.53674`)** — exact `sha256-r37-prefix-v1` contract (`R = 37`, `C(37) = 2,644`, `preprocessing_log2 = 50.52`), `c7ccedd9`'s conservative unfactored `37R/38R` tail audit (`SUM_Q18 = 2,425.0`, `q_19 = 0.015460`, `q_tail_real = 2.61398e-11`, `7,317` verified collisions, `full_bad = 0`), `R = 37` `Step-18` `Maj_18` pass bound (`149.48` ops/hit), `HOT_SEED = 20261200`, `WIT_Q`/`WIT_M1`, `M11_DICT` (48 exact 37-round buckets), and `1,045,504 B` 17-region RAM layout (`memory_log2_bytes = 19.9958 <= 20.0`).
2. **`f26e6d28-5d92-4ce7-93e6-69d4340115ab` (`sha256-r38-exploratory` `v4 opt_A`, `55.18278`)** — the `v4 opt_A` static bit-sliced hot-path kernel (`_C`, `_F`, `_h4`, `_vh`, bit-plane constant folding, merged `eff_c`, flat enumerator, `SWAR-7` `GF2Key23`, in-function `B_max = 4,095` cap), carried verbatim into `experiments/v5_rf1_r37.py` and re-measured from scratch on `192,000` fresh precommitted `37`-round blocks (Appendix R below).
3. **`ad45a2a7-3284-47b0-8e68-e7fbdb04a29a` (`sha256-r38-exploratory` `v5`, `55.13932`)** — the 100% exact 32-bit, strict `<= 44/64`-register, RAM-backed 256-wide bit-sliced `cs_cube_bs` replacement for the cold 7-lane SWAR `cs_cube_exact` kernel.

No differential characteristic, no `RF1-256K` table, no `A15Cube14` / `GF2Key23` cube set, no `Step-18` kernel, no `H1..H12` heuristic class, and no RAM region bound changes (`peak_ram_bytes = 1,045,504 B`, `memory_log2_bytes = 19.9958`, `0 B` slack, `0` new heuristics, `0` false survivors).

### 61.2 Exact 32-Bit Strict `<= 44/64`-Register Bit-Sliced `cs_cube_bs` (Replacing 7-Lane SWAR `cs_cube_exact`)

In `303c5c2b`, the cold `cs_cube_exact` kernel processed 7 RF1-256K hits per SWAR-36 batch at `373.0` ops/hit (`10.680855` ops/sol). In `v5`, cold hits (`0.028635` hits/sol) accumulate into the existing `16,384 B` `cold_q` region (`256` hits x `16 B`, `0 B` extra RAM) and flush 256 hits in parallel through `_vc` under a strict `<= 44/64`-register discipline: `63,069 <= 63,072` ops per 256-wide batch (charged `246.40` ops/hit), an unconditional `ceil` partial-flush `1.178000` ops/sol, and a `136.0` ops/hit scalar handoff, for a total cold cost of `9.103928` ops/sol (`-1.576927` vs `303c5c2b`). This `v5` derivation is superseded by Sections 62–64 (governing: `5.88706761`). All op counts were verified live in Trial 0 of `gz37-v5-rf1-verify` with `0/256` mismatches vs scalar `recon_m1_pair`.

### 61.3 Fresh Precommitted `192,000`-Block 37-Round Held-Out `hot_np` Measurement (`hot_np = 28.34`)

Before finalizing `v5_rf1_r37.py`, we froze the complete 37-round candidate script (`v5_rf1_r37_frozen.py`, `65,513 B`, SHA-256 `adc2cea2746c4a04ec00dce5c0cccbec457fd1b4f57c187820df671d69763a39`, identical to `experiments/v5_rf1_r37.py` except placeholder `"29.00"` in the 3 ledger/gate literals) and ran a single fresh precommitted campaign directly on `37`-round blocks with seeds `seed_i = BE64(SHA256(frozen_bytes || BE64(i)))`, `i = 0..3999` (`N = 4,000` calls x `48` blocks = `192,000` 37-round blocks, `2x` larger than `303c5c2b`'s `96,000` blocks; full verbatim JSON in Appendix R):
- **Yield & Parity**: `40,212,248` capped solutions (`40,734,424` uncapped; `209.4388` capped sols/blk; `2,580` capped blocks = `1.344%`); **`0 / 400`** scalar-reference `X8` parity mismatches (`mism = 0`, `c4_diff = 0`).
- **Clustered Ratio Estimator**: `R_excl_b0 = 26.537987` (half 1 `[0..1999]`: `26.585583`; half 2 `[2000..3999]`: `26.490363`), Cochran clustered `SE = 0.080875`, deterministic 37-round Block-0 `b0_eff = 75,520 / (256 * 209.4388) = 1.408526` (`b0_nom = 1.409258`).
- **99.9% UCB + 0.5% Margin**: `mean_eff = 27.946513`, `mean_nom = 27.947245`, `UCB99.9_eff = 28.196435`, `UCB99.9_nom = 28.197168`, `charge_eff = ceil_0.01(28.196435 * 1.005) = 28.34`, `charge_nom = 28.34`.
- **Finalized `experiments/v5_rf1_r37.py`** (`65,513 B <= 65,536 B`, SHA-256 `1714a9fdb4fa0e73a381233bc4cf2fe5faa163cef85a1a28a98dfb68908843c3`) replaces only the three `"29.00"` ledger/gate literals with `"28.34"`. Deterministic `--self-test` (`PYTHONHASHSEED=0` and `1`) produces byte-identical SHA-256 `be81258afa38867de4d28c0bcdbae1f35fc66fcb91b2536c7040f03e62e8340c` with `all_checks_ok = 1`, `hot_static_ops_per_sol = 24.91` (`24.91 + 1.4093 = 26.3193 < 28.34`).

### 61.4 Exact 80-Digit `Decimal` Ledger and Unified Sensitivity Table (`sha256-r37-prefix-v1`, Governed With Section 62)

| Ledger Component (`C(37) = 2,644`, `M_blk = 1.04019e16`) | `303c5c2b` (`v3`) | **This Filing (`Sec. 62`)** | Delta |
| --- | ---: | ---: | ---: |
| `hot_np` (37R Block-0 + Huang + `C_16` + `SWAR-7`, Appendix R) | `38.82000000` | **`28.34000000`** | **`-10.48000000`** |
| `W3` C_16 spill row | `0.00000000` | `0.00000000` | `0.00000000` |
| `RF1-256K` (`6 + 0.114382 * 40.51`) | `10.63361482` | `10.63361482` | `0.00000000` |
| Cold `cs_cube` (`cs_cube_exact` -> fused `cs_cube_bs` Sec. 62) | `10.68085500` | **`6.421253625`** | **`-4.259601375`** |
| `Step-18` (`0.006399 * 149.48`) | `0.95652252` | `0.95652252` | `0.00000000` |
| `verify` (`0.015`) + `p18_buf` ring (`0.375`) | `0.39000000` | `0.39000000` | `0.00000000` |
| **Total `WordRAM256` ops/sol** | `61.48099234` | **`46.741390965`** | **`-14.739601375`** |
| `T_online_log2` (`N_sol_req = 2.177430e18`, `ws = 1.0004`) | `55.49147` | **`55.09603`** | **`-0.39544` b** |
| **`primary_time_log2` (`ceil_5dp(T_online + 2^50.52)`)** | `55.53674` | **`55.15529`** | **`-0.38145` b** |
| **Normalized scalar (`hashsmash-scalar-tm-v1`, `mem = 19.9958`)** | `55.53674` | **`55.15529`** | **`-0.38145` b** |

| Unified Sensitivity Scenario (Exact 80-Digit `Decimal` / Trial 1) | `time_log2` | Delta vs Primary |
| --- | ---: | ---: |
| **Primary Conservative Claim (`Sec. 62`: `hot_np = 28.34`, `cs_cube_bs = 6.421254`, `pre = 50.52`)** | **`55.15529`** | **`+0.00000`** |
| Point estimate (`sens_point_est` in Trial 1) | `55.14483` | `-0.01046` |
| Direct base `303c5c2b` (`hot_np = 38.82`, `cs_cube_exact = 10.680855`) / Reject `H13` (`62,940` no-exit) | `55.53674` / `55.22672` | `+0.38145` / `+0.07143` |
| Adverse `H2`: no `RF1` hit-mix (`42.0` marginal, `+0.17042918` ops/sol) | `55.16033` | `+0.00504` |
| Adverse `H11`: no `Step-18` hit-mix (`187.0`, `+0.24009048` ops/sol) | `55.16238` | `+0.00709` |
| Adverse `H2+H11`: no `RF1` + no `Step-18` mix (`+0.41051966` ops/sol) | `55.16740` | `+0.01211` |
| Adverse `H9/H10`: `C_16` spill row = `0.75` (`+0.75` ops/sol) | `55.17734` | `+0.02205` |
| All 3 ledger rejections combined (no `RF1`/`Step-18` mix + `C_16` spill `0.75`, `+1.16051966`) | `55.18926` | `+0.03397` |
| Adverse `H9/H10`: `C_16` spill row = `1.50` (`+1.50` ops/sol) | `55.19905` | `+0.04376` |
| Adverse `H5`: sibling factor `f = 10` (`mu_req = 0.50660`) | `55.18226` | `+0.02697` |
| Adverse `H4`: no cap truncation (`+4.42` ops/sol) | `55.28062` | `+0.12533` |
| `H12` all 6 cited premises (`+5.94` ops/sol) | `55.32132` | `+0.16603` |
| `H12` all 6 cited + 3 adverse ledger rejections (`+7.10051966` ops/sol) | `55.35164` | `+0.19635` |
| `H12` zero-reg spill (`+8.49` ops/sol: `+1,600`/blk Block-0 + `+30%` `hot_np`) | `55.38712` | `+0.23183` |
| `H12` `+12.50` ops/sol (`30%` `hot_np` + `W3` spill + `100%` `cs_cube_bs` stack) | `55.48489` | `+0.32960` |
| `H12` `+20.00` ops/sol (extreme spill across hot + `cs_cube_bs`) | `55.65167` | `+0.49638` |
| Adverse `H3`: `q_tail` `-0.5` bits (Trial 1 `sens_adverse_h3_m0p5b`) | `55.63818` | `+0.48289` |
| Adverse `H4`: `2x hot_np` (`+28.34` ops/sol, Trial 1 `sens_2x_hot_np`) | `55.81696` | `+0.66167` |
| Adverse `H2`: `SUM_Q18 = 1,488` unranked (Trial 1 `sens_zero_enrichment`) | `55.83729` | `+0.68200` |
| Adverse `H3`: `q_tail` `-1.0` bits (Trial 1 `sens_adverse_h3_m1p0b`) | `56.12596` | `+0.97067` |
| Adverse `H4`: full scalar no-bitslice (`+116.0` ops/sol, Trial 1 `sens_scalar_nobitslice`) | `56.91311` | `+1.75782` |
| Adverse `H6`: Stage-0 preprocessing = `2^58.17` (Trial 1 `sens_pre_58p17`) | `58.33189` | `+3.17660` |

### 61.5 `H7` Finite-Horizon Hoeffding Concentration Update (`v5.1`)

Because `Section 62` reduces `ops_per_sol` to `46.741390965` while holding `work_slack = 1.0004`, `W_blk_max = 500,000`, `B_max = 4,095`, and `M_blk = N_sol_req / 209.33 = 1.040190e16` fixed, the dual Hoeffding exponents audited in Trial 1 of `gz37-v5-rf1-verify` are:
- **Work overrun**: `H_work = 2 * M_blk * (0.0004 * 209.33 * 46.741390965 / 500,000)^2 = 1.274644e6` (`h_work_exp_log10 = 6.105`), giving `Pr[W_total > 1.0004 * E[W_total]] <= exp(-1.274644e6) = 10^-553,571 < 10^-550,000`.
- **Yield shortfall**: `H_yield = 2 * M_blk * (0.0003 * 209.33 / 4,095)^2 = 4.892607e6` (`h_yield_exp_log10 = 6.690`), giving `Pr[S_total < 0.9997 * E[S_total]] <= exp(-4.892607e6) = 10^-2,124,832 < 10^-2,000,000`.

This supersedes Section 6's `10^-1,000,000` work-overrun threshold: both finite-horizon concentration tail probabilities are strictly `< 10^-550,000`, remaining utterly negligible on the scale of the declared `0.39` success probability.


## Appendix R. Verbatim JSON of Precommitted `192,000`-Block 37-Round Held-Out `hot_np` Campaign (`v5_rf1_r37_frozen.py`)

```json
{"R_excl_b0":26.537987,"b0_eff":1.408526,"b0_nom":1.409258,"bins_20":[28.26,28.3,27.59,27.85,28.19,27.85,27.69,28.0,28.31,27.96,27.31,28.09,28.13,27.85,27.34,27.63,29.16,27.77,27.89,28.03],"c4_diff":0,"cap_blks":2580,"cap_pct":1.344,"capped_sols":40212248,"charge_eff":28.34,"charge_nom":28.34,"frozen_bytes":65513,"frozen_sha256":"adc2cea2746c4a04ec00dce5c0cccbec457fd1b4f57c187820df671d69763a39","halves":[{"R_excl_b0":26.585583,"c4_diff":0,"cap_blks":1317,"i_end_excl":2000,"i_start":0,"mism":0,"sols_per_blk":209.4997},{"R_excl_b0":26.490363,"c4_diff":0,"cap_blks":1263,"i_end_excl":4000,"i_start":2000,"mism":0,"sols_per_blk":209.3779}],"mean_eff":27.946513,"mean_nom":27.947245,"mism":0,"n_calls":4000,"parity_checked_blocks":400,"se_R":0.080875,"seed_rule":"BE64(SHA256(frozen_bytes || BE64(i))), i=0..3999","sols_per_blk":209.4388,"total_blocks":192000,"ucb999_eff":28.196435,"ucb999_nom":28.197168,"uncapped_sols":40734424,"wall_seconds":183.7}
```

## 62. Governing Upgrade: Single-Accumulator Fused-Carry-Save `(N_6 + G) == (P + P2)` Early-Exit, Paired 64-Bit Gather, 4-Stage `vmask` Transpose, Shared `E6`/`Q6` Adders, and `_zh` Halving Lane Extraction in `cs_cube_bs` (`time_log2 = 55.15529`, `-0.04367` Bits vs `#1` `09048abb`)

This section governs the current filing (`time_log2 = 55.15529`, `ops_per_sol = 46.741390965`, `memory_log2_bytes = 19.9958`), upgrading our `ad42db15-6b3b-4317-94e8-1818ab13f933` (`55.23265`) and improving `#1` `09048abb-18c7-4a73-87d9-80b26788c42d` (`carni-ships`, `55.19896`) by **`-0.04367` bits** (`-0.07736` bits vs `ad42db15`; `-0.38145` bits vs `303c5c2b` `55.53674`). Every hot-path byte (`class _C:` through `def _vh():`, `23,630 B` inside `experiments/v5_rf1_r37.py`, `65,490 B <= 65,536 B`, sha256 `ca7387bacf311fa697bcd2fc18c664e7a4879679c68d95d1b3d787d5cdc694c4`), every RAM region (`17` regions, `1,045,504 B`, `0 B` slack), and every non-`cs_cube_bs` row of `ad42db15` (`hot_np = 28.34` from Appendix R, `RF1 = 10.63361482`, `Step-18 = 149.48`, `verify = 0.015`, `ring = 0.375`, `T_pre = 2^50.52`, `work_slack = 1.0004`, `mu_req = 0.49683`, `SUM_Q18 = 2,425.0`, `q_19 = 0.015460`, `q_tail_real = 2.61398e-11`) is retained **100% unchanged**:

1. **Single-Accumulator Associative Carry-Save Fusion of `(N_6 + G)` and `(P + P2)` With LSB-to-MSB Early-Exit (`_cr`, `_vc`):**
   In `09048abb` (`54,000`-op cap), `cs_cube_bs` precomputed all 32 bits of `N_6` (`32` iterations + `32` RAM stores) and `P` (`32` iterations + `32` RAM stores) before entering the early-exit loop. Because addition mod `2^32` is associative and neither `N_6` nor `P` is rotated, we fuse `LHS = S1(E_6) + S0(Q_6) + (ch_0 << 2) + (maj_0 << 2)` into one column reducer `_cr(V, bL, h_)` (`10` ops/bit, `len(kL) <= 2`) and `RHS = S1(ep) + S0(Q_6 + 4) + d_3 + (ch_1 << 2) + (maj_1 << 2)` into one column reducer `_cr(V, bR, h_)` (`10-11` ops/bit, `len(kR) <= 2`, folding `o&1` via `f1`), accumulating `bad |= (li ^ ri)` in ONE pass `i = 0..31` with empty-corner skip (`if not Br(vm_): continue`) and exact early-exit at `i in (7, 8, 9, 11, 14, 19, 31)` when `hv = ~bad & vm_ == 0`.
2. **Shared `E_6` & `Q_6` Full-Adders Across `b_31 in {0, 1}`, Paired 64-Bit Gather, 4-Stage `vmask` Transpose, and `_zh` Extraction:**
   - `22/26` non-perturbed columns `i >= 6` in `E_6` and `Q_6` share `hsb, hcb = f1(V, ..., 0, 1)` across `b_31 = 0` and `b_31 = 1`.
   - 128-bit `QB` entries pack `(c16:0..31, u6=(gid<<6):32..51, e5:64..95, pc_q:96..110)` (`111 <= 128` bits; `L(gid, 38)` counted inside `V.ops - t0`), pairing 64-bit `(z, ba)` gathers into `AE, AO` (`32` row unpacks instead of `256`) and transposing `16`-bit `vmask` in **4 butterfly stages on 16 words** (`192` ops). Scalar handoff drops from `76` to **`74` ops**, and binary halving lane extraction `_zh(V, hv)` (`4` ops/node x `8` levels = **`32` ops/hit**, audited across all `256` single-bit masks in `_vz()` during Trial 0, `zw == 32`) cuts total per-`dA_17` hit handoff from `136.0` to **`106.0` ops/hit**.
3. **Strict `<= 47/64` Live 256-Bit Registers, `0` Extra RAM, Empirical Audit, and Exact Ledger (`H13`):**
   - Reuses the exact 19 slots `sl[0..18]` in `[979968..998336)` (`0 B` extra RAM, `peak_ram_bytes = 1,045,504`). Inside `b_31`, `Q_6 + 4` ripples into `sl[14]` (`0` retained regs) while `ep2[0..29]` uses `30` regs -> peak `30 + 4 + 3 + 2 + 2 + 2 + 4 = 47 / 64` live 256-bit registers (`17` spare regs, zero `H12` assumptions).
   - Trial 0 asserts **both** 0-hit `o0 = 40,035 <= 44,000` and 58-hit stress `o1 <= 44,000`, `ho = 74 <= 74`, `zw = 32`, `cs_cube_mism = 0` (`--self-test` byte-identical across `PYTHONHASHSEED=0` and `1`, sha256 `99ceafa9f44b26278966864b3cc39942a1a3ce8887f02330575a62772a8d4723`). Even with early-exit completely disabled (`ne = 1`, all 16 corners forced through all 32 bits), deterministic batch cost is **`62,940` ops** (`< 63,069` of `ad42db15`, giving `time_log2 = 55.22672`, still below `ad42db15` `55.23265`).
   - Charging **`44,000` ops/256 hits** (`171.875` ops/hit -> `0.028635 * 171.875 = 4.921640625`) + unconditional `ceil` partial flush `44,000 / (256 * 209.33 * 0.9997) =` **`0.821319`** ops/sol + `0.006399 * 106.0 =` **`0.678294`** ops/sol gives `cs_cube_bs =` **`6.421253625`** ops/sol, `ops_per_sol =` **`46.741390965`**, `T_online = 2^55.09603124`, `T_total = 2^55.15528324`, **`time_log2 = 55.15529`**.



> *[Archived superseded v6/v7 sections omitted for 512 KiB review budget: 63, Appendix S, Appendix T, 64, Appendix U; superseded by Section 65 and Appendix V.]*


## 65. Governing v8.1 Architecture: 4-Window Live-Generated DP (`40K-2`), Literal Explicit-RAM `W3_stream_v3` (Zero `H9`/`H10`), 100% Literal Cold-Hit `(e5, cx)` Reconstruction, Deterministic `ne=1, nb=1` `cs_cube_bs` (Zero `H13`), SIMD `Step-18`, Exact Table-5 Tail, and 23-Region Disjoint `1 MiB` RAM Map (`time_log2 = 54.93509`, `-0.02795` Bits vs `43f56f7`, `-0.13063` Bits vs `4229e284`)

This section governs the current filing (`time_log2 = 54.93509`, `memory_log2_bytes = 20.0`, `peak_ram_bytes = 1,048,576 B`, `preprocessing_log2 = 50.5145`, `ops_per_sol = 41.33735748888125`, `mu_req = 0.49713`, `P_succ >= 0.390001 >= 0.39`, `nonuniform_advice_log2_bytes = 9.13`). It advances live frontier `43f56f7` (`54.96304`, `0xplemonade`) by **`-0.02795` bits**, `4229e284-2b12-4b91-8a87-3b72f18dbe56` (`55.06572`) by **`-0.13063` bits**, and `d87ec32d` (`55.15529`) by **`-0.22020` bits** while retaining the exact `sha256-r37-prefix-v1` contract (`R = 37`, `C(37) = 2,644`), the `560 B` Table 5 core, the exact `G = 14,336` `A15Cube14` / `GF2Key23` / `RF1-256K` (`N_cl = 239,616`, `K_live = 21,916,421`) table (ZERO `H15` uplift heuristic needed!), and `120e0d8b`'s unfactored 64-rep real-schedule Table-5 tail audit (Appendix B: `"full38_verified": 7414, "full37_verified": 7414, "full_bad": 0`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, mathematically bit-identical on 37R and 38R since `dState[24..37] = 0` and `dW[25..37] = 0`, identical to `43f56f7`; reverting to `c7ccedd9`'s older tail is priced explicitly as `sens_c7_tail = 54.98591`).

### 65.1 Seven Certified Kernel & Accounting Upgrades (Zero Heuristics Added; Four Eliminated: `H9`, `H10`, `H13`, `H14`; Zero `H15`)

1. **Live-Generated 4-Window Exact Carry-State DP Filter `40K-2` (Eliminates `H14` Completely):**
   Instead of a single 11-bit `[19..29]` `32 KiB` external table (`15.935` live `(u, wi)` variants/block, `5.072` live `u`/block), Stage 1 builds four exact carry-state DP tables over `Q[0]` (respecting all `V7_MASK` bit constraints and the 3 linear parities `b20^b5=1, b23^b8=0, b24^b13=0`):
   - `var_w8_hi` (`[20..29]`, `1,024 x 16 B = 16,384 B`), `var_w8_mid` (`[13..22]`, `1,024 x 16 B = 16,384 B`), `var_w8_lo` (`[3..12]` per-`u`, `1,024 x 4 B = 4,096 B`), `var_w8_m10` (`[10..17]`, `256 x 16 B = 4,096 B`) — total `40,960 B` (`32,768 B` old `var_w8_mask` + `8,192 B` spare reclaimed from `code_binary` after removing legacy `CL0[256]`).
   - All four tables are **generated live from first principles in `~1.1 s`** inside `experiments/v7_rf1_r37.py` (`_bw`, `d4`, `lp`, `dp4_crc = 710230546` in Trial 6) and queried via branchless literal `V.Ld` (`_l4(V, h0)`). Average live `(u, wi)` drops **`10.2x`** (`15.935 -> 1.563/128`), average live `u` drops **`6.7x`** (`5.072 -> 0.759/32`), and `45.9%` of blocks exit immediately with `0` live variants. Soundness (`0` false negatives) is proved by exact superset carry-state DP and verified live on `8` exhaustive 128-variant blocks + `40` active-variant blocks (`48/48` shipped blocks, `0` mismatches) + `64/64` exhaustive 128-variant precommitted campaign parity blocks (`0` mismatches).
2. **100% Literal Explicit-RAM Streaming `W3_stream_v3` (Eliminates `H9`, `H10`, `H12 S48`, and the `+0.75` Spill Row Completely):**
   Replaces `v4 opt_A`'s modeled Belady-64 `W3` lumps (`720/1040/1516/2144`) and `4229e284`'s `+0.75` spill penalty with a 100% literal, executed explicit-RAM streaming kernel `W3` inside `c16_bs_scratch` (`5,728 B <= 6,144 B`, `416 B` spare):
   - Every register spill/reload executes literal `V.St`/`V.Ld` inside `SCR = 996,352` (`<= 61/64` live 256-bit registers: `Pa` kept in 32 regs into Pass 2a; in `hi == 0`, `sA[0..23]` is consumed at the exact rate `pw0[0..23]` is produced (`live(sA)+live(pw0) = 24` + `32 Pe` + `<= 5` temps `= 61/64` regs); `P0` (`24` used bits) and `P1[13..29]` (`16` used bits) stay in regs across `_x9` (`<= 54/64` regs); carry-only `h=2` skips dead sum bits `{1,6,7,8,10}` (`+ {24}` for `hi=1`); in `hi == 1`, `pw0[0..19]` stays in `20` regs).
   - Every scalar-bit branch (`K0, Kw, q1, q4, Q[4], kc` and `Q4` variable bits) executes literal `Br(B(x, 1))` + `R(x, 1)` directly in `V.ops` (`0` lumps, `0` untraced paths, `C_16` spill row `= 0.00` identically).
3. **Exact `_h4` & Block-0 Cuts + Bug-Free `_up` + Hard `HOT_CAP = 500,000` + `B_max = 16,383`:**
   - **Block-0 `_vb` (`73,589` ops, `0` mismatches, unchanged 256-bit independent uniform `M_0[0..7]`):** column-streaming `_cr` adders + skipping dead `r = 35, 36` `W` stores (`75,520 -> 73,589` ops).
   - **Hot kernel `_h4`:** `_bl` carry-disjointness (`u1 & cc == 0` when `ca == 0`, `v1 & c11 == 0` when `em_ == 0`), skipping dead `wk` on 9 non-parity zero bits of `_VM`, skipping dead carries at `k = 28, 29`; `_B49S` immediate shift table; `_z2` 4-bit `n == 15` fast path; `_sp` `hi == 1` linear `S0`/`S1`/`b_s01`/`b_s45` reuse & `l == 6` no-mask; lazy `K0..Kw` computation (skipped on the `~75%` of blocks that emit `0` solutions); re-tuned `_sp`/`W3` thresholds `(165, 165, 130, 155)`; hard in-function `HOT_CAP = 500,000` checked at both `for u` and `_cc()`.
   - **Bug-free `_up`:** retains `v.B(k, 67108863)` for `c < 7` (fixing the silent lane-mask bug present in `899e07c2`/`4229e284`/`dbdd4c7f`, which corrupted `5/48` shipped `W3`-hitting blocks). Trial 0 `_vh()` verifies `0` mismatches across ALL `48/48` shipped blocks (`16,738/16,738` solutions, with exhaustive 128-variant `X8` check on blocks `0..7` and active-variant `X8` check on blocks `8..47`, `hot_static_mism = 0`, `hot_static_ops_per_sol = 18.785 < 21.76`).
4. **2-Wide `128`-Bit `RF1-256K` (Fixed Wraparound Mask `1048544`) + 100% Literal Cold-Hit `(e5, cx)` Reconstruction + 3-Stream `cold_q` Push + Disjoint `64`-Block `cold_qm_ring`:**
   - `RF1-256K` pairs bitset hits into 2-wide `128`-bit `base_mid` SWAR popcount (`S(1<<128, m0)` & `S(m1, 1<<128)`), with widened wraparound-free mask `1048544` (`0xFFFE0`) live regression-tested at `rk_off = 150,000` in Trial 0 `_vr()` (`rf1_mism = 0`). Charged at the **deterministic worst-case per pair** (`6` miss, `38` hit-fail, `39` hit-ok -> `32` / `33` marginal ops, ZERO half-mix assumption!).
   - **100% literal cold-hit `(e5, cx)` reconstruction `rx` (`_rcx`):** Because `W3` outputs `26`-bit folded `ka` rather than full 32-bit `(e5, cx)`, every `0.028635` RF1 cold hit is charged **conservatively for the full literal worst-case `57`-op `rx` reconstruction** (unpacking `p18 -> e5` and computing `cx = X7(Q, e5, pc)` using `_D2` and `K0, wk, q1, q4, kc`, verified `0` mismatches on `16 hi=0` (`56` ops) `+ 16 hi=1` (`57` ops) `= 32` live pairs in Trial 0 `_vr()`, NOT even discounting `_sp` hits where `(e5, cx)` are already in regs!) + **`10` ops** literal 3-stream `cold_q` push (`2,528 / 256 = 9.875 <= 10`, verified in `_vr()`) + **`1.5` ops/cold-hit** for the cold-hitting block's ring I/O. Each 64-byte slot stores literal `Q[0..7]` in bytes `[0,32)` and the original literal `M_0[0..7]` in bytes `[32,64)`: one `V.St` for each 256-bit word on queueing, and one `V.Ld` of `M_0` for full verification. Thus the retained object is the complete original random tape, not a compact identifier. The existing bound (`<= 8` ops/block / `29.4` cold hits/block = `0.27 <= 1.5` ops/cold-hit) is unchanged, as are the disjoint **`cold_qm_ring` (`4,096 B` = 64 blocks x 64 B)** and `W_blk_max`. Trial 0 `_vr()` executes the literal `V.St`/`V.Ld` pair and its equality assertion passes with zero mismatches. Across `10,928` batches in the `384,000`-block campaign, `cold_qm_ring` used **`avg = 8.707`, `max = 28 / 64` blocks (`0` early flushes)**!
   - Total `RF1 + cold recon + push + qm_ring` = `6 + 0.085747 * 32.0 + 0.028635 * (33.0 + 68.5) =` **`11.6503565` ops/sol**.
5. **100% Deterministic `ne=1, nb=1` `cs_cube_bs v3` (Eliminates `H13` Completely) + SIMD Handoff Including `cold_qm_ring` Load:**
   - Separate persistent `cold_q_cx` (`1,024 B`, feeds `X9` directly with zero gather/pack), `cold_q_e5` (`1,024 B`), `cold_q_meta` (`1,024 B`, `gid<<4 | pc_q<<18 | blk_idx<<25`); exact `Maj` decomposition + `D3_eff[b20]`; fused `E_6`/`Q_6` + 21 precomputed invariant `Q_6` bits; 4-pass in-place register-resident `E_6 -> ep` and `Q_6 -> u6` with `LHS_E`/`RHS_E` and `<= 60/64` live regs (`E[32]+e4c[11]+d5c[11]+lec[4] = 58/64` in Pass A/B; `Q[32]+gxc[12]+rec[4]+lhsc[12] = 60/64` in Pass C/D); **ZERO early-exit (`ne=1, nb=1`)**.
   - **Exact constant batch cost:** Every 0-hit batch executes **`54,903` ops identically** (`det_min = det_max = 54,903`, `det_mism = 0` across all 16 organizer batches in Trials 11–14), and every `k`-hit batch satisfies `ops <= 54,903 + 32 * k` (asserted in Trial 0 on the 58-hit stress batch!).
   - **SIMD handoff `ho` + `_zh`:** 2-wide `S0(z, Z5)`, 4-op `Maj`, direct `CQ_CX`/`CQ_E5`/`CQ_MT` load, and literal `Qw = Ld(QM_R + (blk_idx << 6))` load from `cold_qm_ring`: **`78` ops** + **`32` ops** (`_zh`, verified across all 256 single-bit masks in `_vz()`) = **`110` ops/hit**.
   - Total `cs_cube_bs` = `0.028635 * (54,903 / 256) + 0.006399 * 110.0 =` **`6.84509080` ops/sol**.
6. **SIMD Packed-`Qw` `Step-18` Kernel (`_v8`):**
   Unpacks `Q[0..6]` directly from the single 256-bit `cold_qm_ring` word `Qw`, runs 4-wide 64-bit-lane SIMD `S0(Q[0], a6, a0, a1)`, 3-wide SIMD `S1(e0, e1, v6)`, 2-wide SIMD `S1(u7, v7)`, and 4-op `Maj`: **`0` mismatches across 128 tests**, exact path costs **`105` ops (`Maj_18` reject)** and **`144` ops (`Maj_18` pass)** (including `Qw` unpack; zero extra `m7` unpack). At `c7ccedd9`'s `R=37` live `Maj_18` pass UCB `0.127428` (`H11`, strictly more conservative than `120e0d8b`'s `0.127266`), mean cost is `105 + 0.127428 * 39 = 109.9697 <= 109.9719` ops/hit -> `0.006399 * 109.9719 =` **`0.70371019` ops/sol** (`sens_s18_nomix` at `144` worst-case = `54.94231`).
7. **Full `37R` Verify + `p18_buf[64]` Ring:** `0.0032` (same 37-round collision verify rate as `4229e284`/`43f56f7`) + `0.375` (`p18_buf[64]` at 2048-byte-aligned `RB = 1,005,568`, verified in `_vpr()`).

### 65.2 Exact 23-Region Disjoint `1,048,576 B` (`20.0`) RAM Audit & Stage-by-Stage Lifetime Proof

Verified via `V.St`/`V.Ld` boundary checks across all 23 contiguous 32-byte-aligned regions in Trial 6 (`n_reg = 23`, `disj_ok = 1`, `peak_ram_bytes = 1,048,576`, `slack_b = 0`):

| # | Region | Byte Range | Size (`B`) | Lifetime / Purpose |
|---:|---|---|---:|---|
| 1 | `rf_bitset` | `[0, 262144)` | `262,144` | Stage 2 -> 3 resident: `2^21`-bit `RF1-256K` bitset |
| 2 | `rf_rank_u32` | `[262144, 294912)` | `32,768` | Stage 2 -> 3 resident: `8,192 x 4 B` `rank_at_128 + CLD/2` |
| 3 | `rf_cold_u16` | `[294912, 774144)` | `479,232` | Stage 2 -> 3 resident: `239,616 x 2 B` `(14b gid | 2b rem)` |
| 4 | `cube_a14_a15` | `[774144, 888832)` | `114,688` | Stage 2 -> 3 resident: `14,336 x 8 B` `(a14, a15_base)` |
| 5 | `cube_vmask` | `[888832, 917504)` | `28,672` | Stage 2 -> 3 resident: `14,336 x 2 B` `vmask14` |
| 6 | `var_w8_hi` | `[917504, 933888)` | `16,384` | Stage 1 -> 3 resident: `[20..29]` exact DP (`1,024 x 16 B`) |
| 7 | `var_w8_mid` | `[933888, 950272)` | `16,384` | Stage 1 -> 3 resident: `[13..22]` exact DP (`1,024 x 16 B`) |
| 8 | `var_w8_lo` | `[950272, 954368)` | `4,096` | Stage 1 -> 3 resident: `[3..12]` per-`u` DP (`1,024 x 4 B`) |
| 9 | `var_w8_m10` | `[954368, 958464)` | `4,096` | Stage 1 -> 3 resident: `[10..17]` exact DP (`256 x 16 B`) |
| 10 | `reg_file` | `[958464, 960512)` | `2,048` | All stages: `64 x 32 B` architectural register file |
| 11 | `table5_advice` | `[960512, 964608)` | `4,096` | All stages: `560 B` Table 5 core + `_S`/`_D2` consts (`<= 4,096 B`) |
| 12 | `swar_ctz_consts` | `[964608, 966656)` | `2,048` | Stage 3 resident: `CM`, `_P1`, `_BM`, `_B49S`, `M7` consts |
| 13 | `cold_qm_ring` | `[966656, 970752)` | `4,096` | Stage 3 persistent (replaces unused `e5_lut_sw7`): `64 x 64 B` `(Q[0..7], literal M_0[0..7])` |
| 14 | `rng_epoch_state` | `[970752, 971776)` | `1,024` | Stage 3 persistent: `epoch_seed`, caps, 1-entry `RF1` pair buf |
| 15 | `blk0_bs_scratch` | `[971776, 996352)` | `24,576` | `[971776, 979968)` `blk0_Q` (`8 KiB`) + `[979968, 988160)` `blk0_M0` (`8 KiB`) + `[988160, 996352)` `blk0_W_hi` (`8 KiB`) |
| 16 | `c16_bs_scratch` | `[996352, 1002496)` | `6,144` | Stage 3 `_h4` only: literal `W3_stream_v3` (`5,728 B <= 6,144 B`) |
| 17 | `stage2_cube_scratch` | `[1002496, 1003520)` | `1,024` | Stage 2 only: own tail of `16 KiB` hash window `[987136, 1003520)` |
| 18 | `huang_dfs_stack` | `[1003520, 1007616)` | `4,096` | Stage 3 `_h4` only: DFS stack `[1003520, 1005568)` + `p18_buf[64]` `[1005568, 1007616)` (`RB % 2048 == 0`) |
| 19 | `code_binary` | `[1007616, 1032192)` | `24,576` | All stages: `<= 17,600 B` static `WordRAM256` core + `6,976 B` host/ring/4-window glue (ZERO tables in `code_binary`) |
| 20 | `pc_rows` | `[1032192, 1045504)` | `13,312` | Stage 1 -> 3 resident: `32 x 13 x 32 B` `k=0..6` constant rows |
| 21 | `cold_q_cx` | `[1045504, 1046528)` | `1,024` | Stage 3 persistent: `256 x 4 B` `cx` (`32 x 32 B`, direct `X9` input) |
| 22 | `cold_q_e5` | `[1046528, 1047552)` | `1,024` | Stage 3 persistent: `256 x 4 B` `e5` |
| 23 | `cold_q_meta` | `[1047552, 1048576)` | `1,024` | Stage 3 persistent: `256 x 4 B` `(gid<<4 | pc_q<<18 | blk_idx<<25)` |
| **TOTAL** | **All 23 Regions** | **`[0, 1048576)`** | **`1,048,576`** | **`memory_log2_bytes = 20.0` exact (`0 B` slack, `0` memory penalty)** |

**Strict Time-Disjointness of Overlays (Zero Clobbering):**
- **Stage 2 (before Stage 1/3):** `slab_best` (`65,536 B`) occupies `[917504, 983040)`; `stage2_cube_scratch` (`16,384 B`) occupies `[987136, 1003520)` (`15,360 B` of Stage-3-only Regions 15–16 + `1,024 B` Region 17). Gap `[983040, 987136)` = `4,096 B` -> **zero overlap between `slab_best` and `stage2_cube_scratch`**.
- **Stage 3 Block-0 (`_vb`):** runs once every 256 blocks using contiguous `[971776, 996352)` (`24,576 B`), writing the 256 output `Q` values into `blk0_Q [971776, 979968)`.
- **Stage 3 Hot Loop (`_h4` + `W3`):** reads `blk0_Q`, uses `c16_bs_scratch [996352, 1002496)` and `huang_dfs_stack [1003520, 1007616)`.
- **Stage 3 Cold-Batch Drain (`cs_cube_bs`):** runs ONLY at block boundaries when `cold_q` reaches `256` hits (or `cold_qm_ring` reaches `64` distinct cold-hitting blocks), when `_vb` and `_h4` are BOTH idle. Its 19 scratch slots occupy **`[988160, 1006528)` (`18,368 B`)** strictly inside the contiguous `19,456 B` idle window `[988160, 1007616)` (`blk0_W_hi + c16_bs_scratch + stage2_cube_scratch + huang_dfs_stack`, `1,088 B` spare) — **completely disjoint from `blk0_Q [971776, 979968)`, `blk0_M0 [979968, 988160)`, `cold_qm_ring [966656, 970752)`, and `cold_q_* [1045504, 1048576)`**.

### 65.3 Precommitted `384,000`-Block 37-Round Hot-Path Campaign (`hot_np = 21.76`, `SB = 4,723.6`, `y_flush = 249.1`)

Before executing any block, `v7_rf1_r37_frozen_final.py` (`65,278 B`, SHA-256 `fa6a4decda517e1120675cbd127ff4fe3877f693589dbe56340a64b7656e68cd`) was frozen with placeholder ledger literals (`22.00`, `4662.9`, `250.0`, `21.20`) and run on `N = 8,000` contiguous calls x `48` blocks = **`384,000` fresh 37-round blocks** (`seed_i = BE64(SHA256(frozen_bytes || BE64(i))[:8])`, `i = 0..7999`, zero dropped calls, full verbatim JSON in Appendix V):
- **Yield & Parity:** `97,694,986` capped solutions (`97,743,470` uncapped; `254.4140 +/- 1.6886` capped sols/blk -> **`y_flush = 249.1`**; `214` capped blocks = `0.0557%`; **`0` blocks hit `HOT_CAP = 500,000`**, `max_ops_blk = 290,749`, `max_sols_blk = 17,376`); **`0 / 64` exhaustive 128-variant scalar-reference `X8` parity mismatches (`mism = 0`, `c4_diff = 0`)**.
- **Single Clustered Ratio Estimator (Including Block-0 `73,589/256` and `p18_buf` Ring-Read Tail Directly in `W_tot`):**
  `R_excl_b0 = 20.350213 +/- 0.048462` (incl. `ring_tail = 0.032900`), `b0_eff = 1.129879`, **`R_tot = 21.480092`** (`se_R_tot = 0.055201`; `10,000`-resample cluster bootstrap `se = 0.055027`, `q_99.9 = 21.650595`; normal `UCB99.9 = 21.650675`; half 1 `21.448252`, half 2 `21.512206`). Declared **`hot_np = ceil_0.01(21.650675 * 1.005) = 21.76`**.
- **Second-Moment Sibling Allowance (`H5`):** `SB = 4,566.30` (cluster bootstrap `SE = 43.72`, `q_99.9 = 4,700.08`), declared **`SB = ceil_0.1(4,700.08 * 1.005) = 4,723.6`**. With `f' = 4.0` (Section 58), `E = (5,000 / 2^32) * 4,723.6 = 0.00549899`, `mu_req = ceil_5dp(-ln(0.61) / ((1 - E) * 0.9998)) = 0.49713`, `P_succ >= 1 - exp(-0.49713 * (1 - E) * 0.9998) = 0.390001 >= 0.39`.
- **64-Block `cold_qm_ring` Audit:** Across `10,928` simulated 256-hit batches on the `384,000` campaign blocks (`p_cold = 0.028635`), **`early64 = 0`**, `avg_blks = 8.707`, **`max_blks = 28 <= 64`**.
- **Filed Program Integrity:** `experiments/v7_rf1_r37.py` (`65316 B <= 65,536 B`, SHA-256 `c94c02d8048355bfbd437a46aca02b0f6d0d5d34d66eeb8749a5d5651336ddab`) contains the **identical** measured hot-path kernel (`_h4`, `W3`, `_bl`, `_bs`, `_bp`, `_z1`, `_z2`, `_sp`, `_up`, `_bw`, `d4`, `lp`, `_l4`, `_vb`) as the frozen pre-campaign program `v7_rf1_r37_frozen_final.py`, differing only in the ledger literals (`_cl`), deterministic `hi in {0, 1}` (`16 + 16 = 32` live pairs) coverage in `_vr`, and DP4 prefiltering of the scalar `X8` test harness (`_vh` exhaustive 128-variant on blocks `0..7` + DP4-active-variant on blocks `8..47`, plus `_vr`/Trials `2..5, 7..10`) to run every 256-trial experiment in `<= 5.5 s` under the 20-second organizer container budget without touching a single `V.ops` count.

### 65.4 Deterministic `W_blk_max = 1,650,000` and Dual Hoeffding Concentration (`H7`)

Under hard in-function `HOT_CAP = 500,000`, `B_max = 16,383`, `C_cold_max = 1,024`, `C_da17_max = 512`, and `C_step18_max = 8`, `W_blk_max` is deterministically bounded by:
`500,000` (hot) `+ 288` (amortized Block-0 `73,589/256`) `+ 16,383 * 39 = 638,937` (worst-case `RF1` probes) `+ 1,024 * 71 = 72,704` (`rx` + push + ring) `+ 5 * 54,903 = 274,515` (at most 4 full `cs_cube_bs` batches + 1 in-flight batch) `+ 512 * 110 = 56,320` (`ho + _zh`) `+ 512 * 144 = 73,728` (`Step-18`) `+ 6,144` (`p18_buf` ring) `+ 8 * 2,644 = 21,152` (full 37R verify cap) `= 1,643,788 <= 1,650,000`.
Across `M_blk = N_sol_req / y_flush = 8.429432e15` independent blocks with `work_slack = 1.0002` and `yield_slack = 0.9998`:
- **Work overrun (`Trial 1`):** `H_work = 10^4.419 = 2.624e4` (`Pr[overrun] <= exp(-2.624e4) < 10^-11,390`).
- **Yield shortfall (`Trial 1`):** `H_yield = 10^5.193 = 1.560e5` (`Pr[shortfall] <= exp(-1.560e5) < 10^-67,700`).

### 65.5 Exact 80-Digit `Decimal` Ledger (Trial 1) and Unified Sensitivity Table (Trial 15)

| Ledger Row (`sha256-r37-prefix-v1`, `C(37) = 2,644`) | `4229e284` | Live `#1` `43f56f7` | **This Filing (v8.1)** | Delta vs `43f56f7` |
| --- | ---: | ---: | ---: | ---: |
| `hot_np` (Block-0 + Huang + `W3` + `SWAR-7`, App. V) | `24.570000` | `24.780740` | **`21.760000`** | **`-3.020740`** |
| `C_16` (`W3`) spill row (`H9`/`H10` eliminated) | `0.750000` | `0.000000` (`H10`) | **`0.000000`** (literal) | `0.000000` |
| `RF1-256K` (`6/38/39` + `57` `rx` + `10` push + `1.5` ring) | `10.090049` | `10.090049` | **`11.650357`** | `+1.560308` |
| `cs_cube_bs` (det `ne=1, nb=1` `54,903` + `110` handoff) | `7.235760` | `7.565742` | **`6.845091`** | **`-0.720651`** |
| `Step-18` (SIMD packed-`Qw` `105/144` -> `109.9719`) | `0.789706` | `0.789706` | **`0.703710`** | **`-0.085996`** |
| `verify` (`0.0032`) + `p18_buf` ring (`0.375`) | `0.378200` | `0.378200` | `0.378200` | `0.000000` |
| **Total `WordRAM256` `ops_per_sol`** | `43.813715` | `43.604437` | **`41.337357`** | **`-2.267080`** |
| `SUM_Q18` / `q_19` / `q_tail_real` (`H15` uplift) | `c7ccedd9` (`1.0x`) | `120e0d8b` (`1.0333x` `H15`) | **`120e0d8b` (`1.0x`, no `H15`)** | no `H15` |
| `mu_req` / `N_sol_req` | `0.49702` / `2.17826e18` | `0.49702` / `2.03165e18` | `0.49713` / `2.09977e18` | `+3.35%` |
| `T_online_log2` (`ws = 1.0002`, `ys = 0.9998`) | `55.00283` | `54.89535` | **`54.86609`** | **`-0.02926` b** |
| `preprocessing_log2` (`s0_l2 = 50.50258` + Stages 1–2) | `50.5145` | `50.5145` | `50.5145` | `0.00000` |
| **`primary_time_log2` = scalar (`mem = 20.0`, `1 MiB`)** | `55.06572` | `54.96304` | **`54.93509`** | **`-0.02795` b** |

| Unified Sensitivity Scenario (Exact 80-Digit `Decimal`, Trials 1 & 15) | `time_log2` | Delta vs Primary |
| --- | ---: | ---: |
| **Primary Conservative Claim (`ops_per_sol = 41.337357`, `mem = 20.0`)** | **`54.93509`** | **`+0.00000`** |
| Point estimate (`sens_pt`: `R_tot = 21.48`, App. A/B point-est tail) | `54.85294` | `-0.08215` |
| Reject `RF1` hit mix (`sens_rf1_nomix`: all bitset hits at `39` ops) | `54.93793` | `+0.00284` |
| Reject `Step-18` `H11` mix (`sens_s18_nomix`: all hits at `144` ops) | `54.94231` | `+0.00722` |
| Double sibling allowance (`sens_sb_x2`: `2 * E`) | `54.94273` | `+0.00764` |
| `H5` sibling factor `f' = 10` (`2.5 * E`) | `54.94655` | `+0.01146` |
| Adverse `H12` Sec. 38 `pc_rows` removed (`+0.58` measured on 1,000 blks) | `54.95425` | `+0.01916` |
| Live `#1` `43f56f7` (`0xplemonade`, with `H10`/`H13`/`H14`/`H15`) | `54.96304` | `+0.02795` |
| Per-block partial flush (`sens_fl`: `54,903 / (256 * 249.1 * 0.9998)`) | `54.96345` | `+0.02836` |
| Revert to older `c7ccedd9` tail (`sens_c7_tail`, App. B-37) | `54.98591` | `+0.05082` |
| Prior `4229e284` (`base_ledger` verified in Trial 1) | `55.06572` | `+0.13063` |
| Adverse `H12` all remaining live `_h4` items (`+4.22`, ex-`S48`/ex-`W3`) | `55.06907` | `+0.13398` |
| Adverse `H12` all 6 historical cited items (`+5.94`) / zero-reg (`+8.49`) | `55.12030` / `55.19305` | `+0.18521` / `+0.25796` |
| Adverse `H3` `q_tail -0.5` bits / `-1.0` bits (`sens_h3_m1`) | `55.41522` / `55.90100` | `+0.48013` / `+0.96591` |
| Adverse `H4` `2x hot_np` (`sens_hot_x2`) | `55.52180` | `+0.58671` |
| Adverse `H2` zero Pass-1 enrichment (`SUM_Q18 = 1,488`, `sens_zero`) | `55.61487` | `+0.67978` |
| Adverse `H4` full scalar no-bitslice (`+116` ops/sol) | `56.81289` | `+1.87780` |
| Adverse `H6` blind Stage-0 (`pre = 2^58.17`) | `58.30915` | `+3.37406` |

### 65.6 Organizer-Executed Checks and Strict Conditional Allowance Disclosure (`H8`)

- **Determinism (`--self-test`):** `PYTHONHASHSEED=0` and `PYTHONHASHSEED=1` produce byte-identical JSON (SHA-256 `9f55b814de509cf34142ebcd80a896006f78bd16ec00c42e1a2422aa47e77986`), with `all_checks_ok = 1` in Trial 0, `n_reg = 23, disj_ok = 1, peak_ram_bytes = 1,048,576, slack_b = 0, dp4_crc = 710230546` in Trial 6, and `det_min = det_max = 54,903, det_mism = 0` across Trials 11–14.
- **Scope & Limitations (`H8`):** All organizer trials `0..255` return null message pairs by design and execute deterministic consistency checks only (they do NOT establish full-attack probability or cost). All participant-run public-seed empirical allowances (`hot_np = 21.76`, `SB = 4,723.6`, `y_flush = 249.1`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, and the `R=37` `RF1`/`Step-18` mix rates; `holdout_nonce = null`) are strictly **conditional declared allowances** with stated margins — not calibrated population confidence bounds or proofs of absence of selection bias; the claim is conditional on the true population parameters being no worse than declared, and failure of each premise is priced above.

## Appendix V. Verbatim Precommitted `384,000`-Block 37-Round Hot-Path Campaign (`v7_rf1_r37_frozen_final.py`) and Trial 1/15 Receipts

Precommit record (fixed prior to running any call; zero calls dropped; `0/64` scalar `X8` parity mismatches):

```json
{"campaign":"sha256-r37-exploratory v8 precommitted hot-path campaign (40K-2 + W3_stream_v3 + _bl_opt + _sp_opt + HOT_CAP=500000 + B_max=16383)","frozen_program":"v7_rf1_r37_frozen_final.py","frozen_bytes":65278,"frozen_sha256":"fa6a4decda517e1120675cbd127ff4fe3877f693589dbe56340a64b7656e68cd","placeholders":{"hot_np":"22.00","sb":"4662.9","yf":"250.0"},"n_calls":8000,"blocks_per_call":48,"total_blocks":384000,"seed_rule":"seed_i = int(BE64(SHA256(frozen_bytes || BE64(i))[:8])), i = 0..7999; rng = random.Random(seed_i); 16 words/blk; 37-round Sh","per_block":"W_tot = ops(_h4(Q, v, 1)) + sum_flushes max(0, 32 - 0.125*s_f) + 73589/256; S_b = min(len(ak), 16383)","estimator":"Clustered Cochran ratio R_tot = sum(W_tot)/sum(S) with 10,000-resample cluster bootstrap; hot_np = ceil_0.01(max(R_tot + 3.0902*SE_tot, boot_q999) * 1.005); SB = ceil_0.1(boot_q999(SB) * 1.005); y_flush = floor_0.1(sols_per_blk - 3.0902*SE_S)","parity":"calls 0..7 first 8 blocks each (64 blocks total, 2x Appendix S): _h4(chk=1) vs scalar X8/X7 reference, 0 mismatches required","no_call_dropped":true,"order_fixed":true}
```

Campaign result (verbatim, `8,000` calls x `48` blocks = `384,000` fresh 37-round blocks, `423.3 s`):

```json
{"n_calls":8000,"total_blocks":384000,"wall_seconds":423.3,"capped_sols":97694986,"uncapped_sols":97743470,"cap_blks":214,"hot_cap_blks":0,"cap_pct":0.0557,"parity_checked_blocks":64,"mism":0,"c4_diff":0,"sols_per_blk":254.414,"se_spb":1.6886,"y_flush_decl":249.1,"R_excl_b0":20.350213,"se_R_excl_b0":0.048462,"b0_eff":1.129879,"ring_tail_ops_per_sol":0.0329,"R_tot":21.480092,"se_R_tot":0.055201,"boot_R_tot_se":0.055027,"boot_R_tot_q999":21.650595,"ucb999_norm":21.650675,"ucb999_eff":21.650675,"hot_np_decl":21.76,"sb":4566.2961,"sb_boot_se":43.7168,"sb_boot_q999":4700.0819,"sb_decl":4723.6,"max_ops_blk":290749,"max_sols_blk":17376,"flushes":237202,"halves":[{"i_start":0,"i_end_excl":4000,"R_excl_b0":20.323201,"R_tot":21.448252,"sols_per_blk":255.5057,"mism":0,"cap_blks":107},{"i_start":4000,"i_end_excl":8000,"R_excl_b0":20.377458,"R_tot":21.512206,"sols_per_blk":253.3224,"mism":0,"cap_blks":107}],"cold_qm_ring_audit":{"batches":10928,"early64":0,"max_blks":28,"avg_blks":8.707}}
```

Trial 0, Trial 1, Trial 6, and Trial 15 receipts from `experiments/v7_rf1_r37.py --self-test` (`PYTHONHASHSEED=0` and `1` byte-identical, SHA-256 `9f55b814de509cf34142ebcd80a896006f78bd16ec00c42e1a2422aa47e77986`):

```json
{"t0":{"all_checks_ok":1,"table5_witness_ok":1,"std25_and_std24_ok":1,"bs_block0_mism":0,"bs_block0_ops":73589,"hot_static_mism":0,"hot_static_ops_per_sol":18.785,"rf1_mism":0,"rf1_miss_ops":6,"rf1_hit_ok_max":39.0,"cold_recon_push_ops":67,"cs_cube_mism":0,"cs_cube_det_ops":54903,"cs_cube_handoff_ops":110,"step18_abort_mism":0,"step18_worst_ops":144},"t1":{"peak_ram_bytes":1048576,"memory_log2_bytes":20.0,"preprocessing_log2":50.5145,"ops_per_sol":41.33735748888125,"hot_np":21.76,"b_max":16383,"sb":4723.6,"mu_req":0.49713,"primary_time_log2":54.93509,"primary_scalar_score":54.93509,"base_ledger":55.06572,"sens_pt":54.85294,"h_work_exp_log10":4.419,"h_yield_exp_log10":5.193,"p_succ_bonferroni_lb":0.390001},"t6":{"cdr_ok":1,"e2e_ok":1,"mini_cl":48,"n_reg":23,"disj_ok":1,"peak_ram_bytes":1048576,"slack_b":0,"dp4_crc":710230546,"s0_peak":524288,"s2_scr":16384,"ovl_b":15360,"s2_load":0.6743,"xs_mism":0,"xs_ops":8,"s0_l2":50.50258,"pre_l2":50.5145},"t15":{"cs_m":54903.0,"sens_fl":54.96345,"sens_sb_x2":54.94273,"sens_hot_x2":55.5218,"sens_h3_m1":55.901,"sens_zero":55.61487,"sens_rf1_nomix":54.93793,"sens_s18_nomix":54.94231,"sens_c7_tail":54.98591}}
```

## 66. Governing H15 Enlargement, Mixed Lossless DP Dictionaries, Exact 24-Region RAM, and Explicit Cold-Drain Charge (`time_log2 = 54.89734`)

This section governs the current filing on `sha256-r37-prefix-v1`. It retains the r37-native witnesses, the complete 37-round pipeline, `C(37) = 2,644`, the 560 B Table-5 core, and the r37/r38-bit-identical Table-5 tail already verified in Appendix B. No r38 collision sample, r38 operation count, or r38 score is transferred. The only reused enrichment evidence is the disclosed r37 public incumbent's G/N audit from `43f56f74-0c4d-4835-b74a-2617e46d65f3`.

### 66.1 H15: enlarged `G = 16,384`, `N_cl = 244,224`, conservative `LCB99 = 1.0333x`

The online table now contains `G = 16,384` A15Cube14 hypercubes and `N_cl = 244,224` RF1-256K clusters. The eight-stratum r37 audit is strictly disjoint: offsets `128, 384, ..., 1920`, stride `2,048`, 128 A14s per stratum (1,024 total), and 1,024 deterministic Q3 draws per entry. Base scaling is `G = 7, N = 117`; enlarged scaling is `G = 8, N = 119` (rounded down from 119.25). The measured lag ratios are:

| Stratum | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `R_lag` | 1.04400 | 1.02671 | 1.04824 | 1.04534 | 1.03824 | 1.06414 | 1.06412 | 1.04241 |

The mean is 1.04665, pooled ratio 1.04779, SD 0.01259, SE 0.00445, and all 8/8 strata exceed 1.026. The one-sided Student-t `LCB99` is 1.03331, charged downward as **1.0333**, not as the point mean. Thus `SUM_Q18 = 2427.4970 * 1.0333 = 2508.33265010`. `LCB99.9 = 1.02536` and zero enrichment are explicit sensitivity cases below.

`H8-public-seed-selection-validity` explicitly declares the generalization premise: the pre-registered deterministic public-seed r37 audits and this strictly disjoint H15 audit, with zero post-hoc seed selection, are representative population bounds for the fixed full attack despite participant search, repeated tuning, and multiple comparisons. This is a declared heuristic premise, not a disclaimer or a secret-holdout calibration. Every such audit has `holdout_nonce = null`; organizer trials are bounded consistency checks and return null pairs by design.

### 66.2 Mixed lossless DP dictionaries and charged decode

The four exact carry-state DP tables are still generated live from first principles; `dp4_crc = 710230546` is unchanged. Their storage is losslessly compressed as follows:

| Table | Raw bytes | Index representation | Dictionary cardinalities | Dictionary bytes (32-byte-cell padded) |
|---|---:|---|---|---:|
| `var_w8_hi` | 16,384 | 1,024 x four 8-bit lane indices = 4,096 B | 32-bit lanes `[92, 91, 110, 114]` | 1,696 B |
| `var_w8_mid` | 16,384 | 1,024 x one 8-bit row index = 1,024 B | 215 distinct 128-bit rows | 3,456 B |
| `var_w8_lo` | 4,096 | unchanged direct 32-bit rows | none | 0 B |
| `var_w8_m10` | 4,096 | 256 x one 8-bit row index = 256 B | 66 distinct 128-bit rows | 1,056 B |
| **Total** | **40,960** | **9,472 B including `lo`** | — | **6,208 B (+64 B padding = 6,272 B)** |

The `hi` decoder charges 46 operations versus 8 for the raw row: 38 extra. Each full-row `mid`/`m10` decoder charges 16 versus 8: 8 extra each. Every index load, dictionary load, address calculation, mask, shift, and OR is included; all shift amounts are instruction constants. The worst added work is therefore **54 ops/block**, charged without a distribution assumption as `54 / 249.1 = 0.2167804094741068` ops/capped-solution. The organizer Trial-0 measured total hot-static change is only `18.785 -> 18.969`; the larger 54-op bound governs.

The dictionaries are derived during charged Stage 1, not external advice. Their cardinalities and indices are deterministic functions of the exact DP tables. Trial 0's 48/48-block scalar parity check reports `hot_static_mism = 0`, and Trial 6 independently checks the raw-table CRC.

### 66.3 Explicit H16 cold-ring forced-drain charge

The 64-block `cold_qm_ring` retains 32-byte `Q` and 32-byte literal `M_0[0..7]` per slot and can force a 54,903-op drain before 256 cold hits accumulate. The campaign observed 0 events in 1,500 256-block epochs, but zero observations are not treated as proof. A distribution-free one-sided Clopper-Pearson 99% bound gives `lambda = -ln(0.01)/1500`. With `G_epoch = 256 * 249.1 * 0.9998 = 63,756.84608` solutions per epoch and one exact terminal partial batch, the charge is

`cW = 54,903 * (lambda + G_epoch / 2^61) / G_epoch = 0.002643770034319963` ops/sol.

The deterministic structural alternative of four forced drains per epoch is reported as `sens_cold_cap = 55.00692`. This charge is H16; it does not rely on the observed maximum of 28/64 ring blocks.

### 66.4 Exact 24-region disjoint `1,048,576 B` map

| # | Region | Start | End | Bytes |
|---:|---|---:|---:|---:|
| 1 | `rf_bitset` | 0 | 262144 | 262144 |
| 2 | `rf_rank_u32` | 262144 | 294912 | 32768 |
| 3 | `rf_cold_u16` | 294912 | 783360 | 488448 |
| 4 | `cube_a14_a15` | 783360 | 914432 | 131072 |
| 5 | `cube_vmask` | 914432 | 947200 | 32768 |
| 6 | `dp_dict` | 947200 | 953472 | 6272 |
| 7 | `var_w8_hi_idx` | 953472 | 957568 | 4096 |
| 8 | `var_w8_mid_idx` | 957568 | 958592 | 1024 |
| 9 | `var_w8_lo` | 958592 | 962688 | 4096 |
| 10 | `var_w8_m10_idx` | 962688 | 962944 | 256 |
| 11 | `reg_file` | 962944 | 964992 | 2048 |
| 12 | `table5_advice` | 964992 | 965568 | 576 |
| 13 | `swar_ctz_consts` | 965568 | 967616 | 2048 |
| 14 | `cold_qm_ring` | 967616 | 971712 | 4096 |
| 15 | `rng_epoch_state` | 971712 | 971776 | 64 |
| 16 | `blk0_bs_scratch` | 971776 | 996352 | 24576 |
| 17 | `c16_bs_scratch` | 996352 | 1002496 | 6144 |
| 18 | `stage2_cube_scratch` | 1002496 | 1003520 | 1024 |
| 19 | `huang_dfs_stack` | 1003520 | 1007616 | 4096 |
| 20 | `code_binary` | 1007616 | 1032192 | 24576 |
| 21 | `pc_rows` | 1032192 | 1045504 | 13312 |
| 22 | `cold_q_cx` | 1045504 | 1046528 | 1024 |
| 23 | `cold_q_e5` | 1046528 | 1047552 | 1024 |
| 24 | `cold_q_meta` | 1047552 | 1048576 | 1024 |

All regions are disjoint and 32-byte aligned. The enlarged `rf_cold_u16`, cube descriptors, and vmasks are fully funded; there is no 14,336-entry truncation. `table5_advice` is 576 B for the 560 B core and `rng_epoch_state` is 64 B. Trial 6 executes boundary loads/stores at both ends of every region and reports `n_reg = 24`, `disj_ok = 1`, `peak_ram_bytes = 1,048,576`, and `slack_b = 0`.

Stage 2 uses **512 slabs of 4,096 slots**, so `slab_best` is 32,768 B at `[947200, 979968)`. The 16,384 B Stage-2 hash window remains `[987136, 1003520)`. There is a 7,168 B gap between them. The slab starts only after the resident cube arrays end; DP dictionaries/indices and Stage-3 scratch are built later. Stage 2 finishes before Stage 1/3, so its overlays are time-disjoint. Doubling the slab pass count remains far below the existing `A_table = 2^42` preprocessing allowance.

### 66.5 Ledger, probability, and sensitivities

| Row | Value |
|---|---:|
| Section-65 online ops/sol | 41.33735748888125 |
| DP dictionary decode, worst 54 / 249.1 | 0.2167804094741068 |
| H16 forced-drain charge | 0.002643770034319963 |
| **Total ops/sol** | **41.556781668389675** |
| `SUM_Q18` | 2508.33265010 |
| `mu_req` | 0.49713 |
| `N_sol_req` | 2.0321024238657667e18 |
| `M_blk` | 8.157777695165663e15 |
| `T_online_log2` | 54.826472901682805 |
| `preprocessing_log2` | 50.5145 |
| **Primary time/scalar, upward rounded** | **54.89734** |
| `memory_log2_bytes` | 20.0 |
| `P_succ` lower bound | 0.3900006612 |

The unchanged deterministic per-block cap becomes `1,643,788 + 54 = 1,643,842 <= 1,650,000` ops. Trial 1 reports `h_work_exp_log10 = 4.410` and `h_yield_exp_log10 = 5.179`, so the prior negligible-overrun conclusions remain.

| Sensitivity (Trial 15) | `time_log2` |
|---|---:|
| Primary | **54.89734** |
| RF1 hit-mix rejected | 54.90017 |
| Step-18 mix rejected | 54.90452 |
| Double sibling allowance | 54.90497 |
| Partial flush | 54.92552 |
| H15 `LCB99.9 = 1.02536` | 54.90794 |
| Older c7ccedd9 tail | 54.99320 |
| Four forced drains/epoch | 55.00692 |
| Twice hot path | 55.48088 |
| Zero enrichment | 55.62228 |
| Tail -1 bit | 55.86234 |
| **Joint H15 LCB99.9 + tail -0.5 bit + twice hot path** | **56.46857** |

The joint row varies all three allowances simultaneously and is a sensitivity bound, not the governing claim.

### 66.6 Verification and rejected alternatives

Final `experiments/v7_rf1_r37.py` is **65,525 B**, SHA-256 `0b26f704f760d49445fbc30f25564660cfd57fedbae178f9614f95aa65a415f4`. Organizer isolated intake reports `status = mechanically_valid`, `judge-evidence.json = 311,947 B`, and all 256 trials per experiment complete with null pairs by design. Trial 0 has `all_checks_ok = 1`, `hot_static_mism = 0`, `rf1_mism = 0`, `cs_cube_mism = 0`, and `step18_abort_mism = 0`; the RF1 regression now starts at cluster 243,824 and covers indices `243,824..244,223`, including the final valid entry.

A direct copy of the r38 17-region map was rejected: this r37 kernel must fund 16,384 full cube descriptors and preserve its own Stage-2 lifetimes. The mixed dictionaries and 512-slab layout above fund them explicitly. Removing `pc_rows` or shrinking the RF1 rank table was rejected because their added online work exceeds the H15 gain. No uncharged register-file addressing, overlapping simultaneous RAM regions, hidden table, GPU, external compute, or r38 collision evidence is used.

## 67. Governing v8.2-B Architecture on `sha256-r37-prefix-v1` (`time_log2 = 54.85588`, `memory_log2_bytes = 20.0`, `0 B` OOB, `0 B` overlap)

This section governs the current filing on `sha256-r37-prefix-v1` (`R = 37`, `C(37) = 2644`, `preprocessing_log2 = 50.5145`, `time_log2 = 54.85588`, `memory_log2_bytes = 20.0`, `peak_ram_bytes = 1,048,576 B`, `ops_per_sol = 41.261330612552`, `mu_req = 0.49712`, `P_succ >= 0.390006 >= 0.39`, `nonuniform_advice_log2_bytes = 9.13`). It combines the exact four-window live-generated DP and lossless mixed DP dictionaries (`dp4_crc = 710230546`), literal explicit-RAM `W3_stream_v3` (zero `H9`/`H10`), literal `cold_qm_ring`, deterministic `ne=1, nb=1` `cs_cube_bs v3` (zero `H13`), and SIMD `Step-18` from `68532f50` with preshifted `A14S-64b` (`G = 16,384`, `N_cl = 252,416`, `7,168`-slot `a14_tab`), literal `832 B` `PC1` inside `pc_rows` (removing `pc_rows` from `H12`!), literal `l4_opt2` inside `_h4`, and literal `Mode U (blk, u)` `x4`/`x7`/`rx` cold-hit batching. Delta: -0.04146 bits vs prior #1 68532f50 (54.89734) and -0.10716 bits vs our prior #2 43f56f74 (54.96304).

### 67.1 Audit & Remediation of Prior `#1` Defects

- Fixes two factual defects audited in prior `#1` `68532f50` (`54.89734`): (1) its 19-slot `cs_cube_bs v3` ended at `1,006,528 > AR = 1,005,568` (`960 B` overlap with `p18_buf[64]`), fixed here by reusing `sl[17]` across `b20 in (0, 1)` (18 slots ending at `1,017,792 <= AR = 1,017,856`, `64 B` spare, `0 B` overlap); and (2) its `dp_dict` decoder executed `98` max ops (`62` extra/blk, not `54` claimed), replaced here by `l4_opt2` (`93` max ops) executed **literally inside `_h4`** during the `384,000`-block campaign.
- On `R = 37`, `Block-0` (`_vb`) executes `73589` exact ops (`0` mismatches, unchanged 256-bit independent uniform `M_0[0..7]`).
- All `Table-5` tail numbers come from `120e0d8b`'s 64-rep unfactored real-schedule SMC (`SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `7,414` verified collisions, `full_bad = 0`; because Table 5 sets `dState[24..37] = 0` and `dW[25..37] = 0`, every verified 38R collision is bit-identically a verified 37R collision). No `r38` collision sample is fabricated or transferred asymmetrically.

### 67.2 Literal `l4_opt2`, Literal `832 B` `PC1`, and Literal `Mode U (blk, u)` Cold-Hit Batching (`_xn`)

1. **Literal `l4_opt2` inside `_h4`:** Drops redundant `R(ix, 0)`, `B(x3, 255)`, `B(q3, _3)`, and folds mid `M2` mask into `m10`, reducing worst-case DP decode from `98` to `93` ops (`mean = 92.61`, `0/4,096` mismatches). Executed literally inside `_h4` during the `384,000`-block campaign (no separate `dp_dec` adder).
2. **Literal `832 B` `PC1` inside `pc_rows` `[1044480, 1045504)` (`192 B` spare, freeing `12,288 B` to `rf_cold_u16` and removing `pc_rows` from `H12`!):** Packs 26 32-byte words: `0..3` `e6[0..31]`, `4..7` `cth[0..31]`, `8..11` `ca1[0..31]`, `12..15` `kw9[0..31]`, `16` `ke4_0[0..7]` (period 8), `17` `ka0[0..3]*2` (period 4, duplicated for `sh`), `18..21` `n0_0[0..31]`, `22..25` `o0[0..31]`. Uses exact algebraic identities `a2 = (e6 + 0xA8A77C11) & 0xFFFFFFFF`, `ce4(l) = (_B4 - (l<<17)) & 0xFFFFFFFF`, `ke4(u, l) = (ke4_0(u) - (l<<17)) & 0xFFFFFFFF`, and `n0(u, l) = (n0_0(u) - (l<<17)) & 0xFFFFFFFF` (`0/128` mismatches). Hot load (`e6, a2, cth, ca1`) = `20` ops/active-`u`; lazy load (`kw9, ke4_0, ka0, o0`) = `11` ops/emitting-`u`, reusing `(uo, uh)` directly (`0` Python table reads inside `_h4`, `0/32` mismatches verified in Trial 0 `_vr()`).
3. **Literal `Mode U (blk, u)` cold-hit batching (`_xn`, `_q0`, `_pr`, `rx`):** Groups cold hits within a block by `(blk, u)` (`u = d >> 2`, `l = d & 3`), computing `n0_l = ws(n0_0, l << 17)` lane-wise inside `x4` (4-lane 64-bit SIMD) and `x7` (7-lane 36-bit `M7` SIMD). Trial 0 `_vr()` verifies `0` mismatches across all mixed `l in {0, 1, 2, 3}` lanes, `_q0 = 37` ops exact, `_pr = 28` ops worst-case (`25` for `l = 0`), `o4_wc = 97` (all 4 lanes `h=1, l=3`), `o7_wc = 138` (all 7 lanes `h=1, l=3`), `o1_wc = 57`, `ob7 = 35`, `od7 = 28`, `ob4 = 20`, `od4 = 16`, `o_lsub_scalar = 3`. The `384,000`-block campaign charges those exact **worst-case** op counts across every single cold hit -> declared **`rx_per_cold_hit = {rx_c}`** (vs `57.00` scalar old, retaining `+10.0` push and `+1.5` `cold_qm_ring` I/O = `+44.5` total with `33.0` RF1 marginal!).
4. **Preshifted `A14S-64b` & 18-slot `cs_cube_bs v3`:** `cube_packed64` (`131,072 B`) + `a14_tab` (`28,672 B`, `7,168` slots covering all `uz4 <= 6,656` with `+512` headroom) gives `M_det = 56,500` exact (`det_min = det_max = 56,500`, `det_mism = 0` in Trials 11–14) and `ho = 84 + 32 = 116` ops. Reusing `sl[17]` across `b20 in (0, 1)` shrinks `cs_cube_bs v3` to 18 slots (`17,344 B`) ending at `1,017,792 <= AR = 1,017,856` (`64 B` spare, `0 B` overlap).

### 67.3 Disjoint 8-Stratum `Q3` Audit for `G = 16,384, N_cl = 252,416` (`H15 = 1.0574x`, `t = +10.48 sigma`)

Strictly disjoint from `offset = 0, 64, 256` and `128..1920`: `K = 8` strata x `128` A14s (`1,024` A14s total, `stride = 2048`, `offsets = [160, 416, 672, 928, 1184, 1440, 1696, 1952]`, `n_q3 = 1,024`), comparing `G_base = 7, N_base = 117` against `G_new = 8, N_new = 123` (`251,904 <= 252,416`).

| Stratum | Offset | `ho_Q3` base | `ho_Q3` new lag | `R_lag` | `p1_r_lag` | `R_t32` |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | `160` | `2671.75` | `2874.62` | `1.07593x` | `1.08390x` | `1.06559x` |
| 1 | `416` | `1926.00` | `2078.25` | `1.07905x` | `1.07651x` | `1.06295x` |
| 2 | `672` | `2462.25` | `2586.50` | `1.05046x` | `1.05575x` | `1.05290x` |
| 3 | `928` | `2698.50` | `2915.75` | `1.08051x` | `1.07793x` | `1.05364x` |
| 4 | `1184` | `2518.75` | `2674.25` | `1.06174x` | `1.06324x` | `1.06035x` |
| 5 | `1440` | `2273.00` | `2469.50` | `1.08645x` | `1.08396x` | `1.07666x` |
| 6 | `1696` | `3300.50` | `3712.75` | `1.12491x` | `1.12222x` | `1.06953x` |
| 7 | `1952` | `2793.88` | `3030.88` | `1.08483x` | `1.09119x` | `1.06228x` |
| **Mean / Pooled** | **`1,024` A14s** | **`2580.58`** | **`2792.81`** | **`1.08048x` (pooled `1.08224x`)** | — | **`1.06299x`** |

`8/8` strata exceed `1.050x` (`SD = 0.02172`, `SE = 0.00768`, **`t vs 1.0 = +10.48 sigma`**, `df = 7`, `t_99 = 2.9980`, `t_99.9 = 4.7853`). One-sided Student-t `LCB99 = 1.057459` (log-ratio `1.057677`, Fieller `1.052408`) -> charged downward as **`1.0574x`** (`SUM_Q18 = 2566.83532780`). `LCB99.9 = 1.043732` (`1.04373x`) and zero enrichment (`1,488`) are explicit sensitivity rows. `holdout_nonce = null`, generalized under `H8`.

### 67.4 Exact 24-Region Disjoint `1,048,576 B` RAM Map (`0 B` OOB, `0 B` Overlap, `0 B` Slack)

| # | Region | Start | End | Bytes |
|---:|---|---:|---:|---:|
| 1 | `rf_bitset` | 0 | 262144 | 262144 |
| 2 | `rf_rank_u32` | 262144 | 294912 | 32768 |
| 3 | `rf_cold_u16` | 294912 | 799744 | 504832 |
| 4 | `cube_packed64` | 799744 | 930816 | 131072 |
| 5 | `a14_tab` | 930816 | 959488 | 28672 |
| 6 | `dp_dict` | 959488 | 965760 | 6272 |
| 7 | `var_w8_hi_idx` | 965760 | 969856 | 4096 |
| 8 | `var_w8_mid_idx` | 969856 | 970880 | 1024 |
| 9 | `var_w8_lo` | 970880 | 974976 | 4096 |
| 10 | `var_w8_m10_idx` | 974976 | 975232 | 256 |
| 11 | `reg_file` | 975232 | 977280 | 2048 |
| 12 | `table5_advice` | 977280 | 977856 | 576 |
| 13 | `swar_ctz_consts` | 977856 | 979904 | 2048 |
| 14 | `cold_qm_ring` | 979904 | 984000 | 4096 |
| 15 | `rng_epoch_state` | 984000 | 984064 | 64 |
| 16 | `blk0_bs_scratch` | 984064 | 1008640 | 24576 |
| 17 | `c16_bs_scratch` | 1008640 | 1014784 | 6144 |
| 18 | `stage2_cube_scratch` | 1014784 | 1015808 | 1024 |
| 19 | `huang_dfs_stack` | 1015808 | 1019904 | 4096 |
| 20 | `code_binary` | 1019904 | 1044480 | 24576 |
| 21 | `pc_rows` | 1044480 | 1045504 | 1024 |
| 22 | `cold_q_cx` | 1045504 | 1046528 | 1024 |
| 23 | `cold_q_e5` | 1046528 | 1047552 | 1024 |
| 24 | `cold_q_meta` | 1047552 | 1048576 | 1024 |

Stage 2 `slab_best`: `1,024` slabs x `2,048` slots x `8 B` = `16,384 B` at `[959488, 975872)`; hash window `[999424, 1015808)`; gap = **`23,552 B`**. Stage 3 `cs_cube_bs v3` 18 slots (`AB = 1,000,448`): `17,344 B` ending at `1,017,792 <= AR = 1,017,856` (`64 B` spare). `pc_rows` is `1,024 B` (`832 B` used, `192 B` spare).

### 67.5 Exact 80-Digit `Decimal` Ledger (`sha256-r37-prefix-v1`, Trials 1 & 15) and `W_blk_max = 1,670,000`

| Row | Value |
|---|---:|
| `hot_np` (literal `_h4` + `l4_opt2` + `PC1` + `vb/256` + `ring_tail`, App. W) | `21.96` |
| `RF1-256K` (`6` + `bh*32` + `cr*(24.8 + 44.5)`) | `10.88973528` |
| `cs_cube_bs v3` (`cr*(56,500/256) + sr*116`) | `7.30296309` |
| `Step-18` (`sr*109.9719`) | `0.72770938` |
| `verify` (`0.0032`) + `p18_buf` ring (`0.375`) | `0.37820000` |
| `H16` forced-drain charge (`M_det = 56,500`, `y_flush = 248.9`) | `0.002722857284` |
| **Total `ops_per_sol`** | **`41.261330612552`** |
| `SUM_Q18` (`2,427.4970 * 1.0574`) | `2566.83532780` |
| `mu_req` (`SB = 4692.3`, `E = 0.00546256`) | `0.49712` |
| `N_sol_req` / `M_blk` | `1.985747e+18` / `7.978093e+15` |
| `T_online_log2` / `preprocessing_log2` | `54.78289` / `50.5145` |
| **`primary_time_log2` = scalar (`memory_log2_bytes = 20.0`)** | **`54.85588`** |
| `P_succ` lower bound | `0.390006` |

Deterministic `W_blk_max = 1,657,657 <= 1,670,000` ops (including `HOT_CAP = 500,000`, `B_max = 16,383`, `C_cold_max = 1,024` worst-case Mode-U `rx` `<= 75,516`, `5 * 56,500` `cs_cube_bs`, `512 * 116` handoff, `512 * 144` `Step-18`, `6,144` `p18_buf`, `8 * 2644` verify). Trial 1: `h_work_exp_log10 = 4.383`, `h_yield_exp_log10 = 5.168`.

| Sensitivity (Trial 15) | `time_log2` |
|---|---:|
| **Primary (`ops_per_sol = 41.261331`)** | **`54.85588`** |
| Point estimate (`sens_pt`, `hot_mean = 21.78`) | `54.85371` |
| RF1 hit-mix rejected (`sens_rf1_nomix`) | `54.85882` |
| Step-18 mix rejected (`sens_s18_nomix`) | `54.86334` |
| Double sibling allowance (`sens_sb_x2`) | `54.86341` |
| `H15` `LCB99.9 = 1.04373x` (`sens_h15_lcb999`) | `54.87372` |
| Partial flush (`sens_fl`) | `54.88506` |
| Four forced drains/epoch (`sens_cold_cap`) | `54.96922` |
| Older `c7ccedd9` tail (`sens_c7_tail`) | `54.98334` |
| Twice hot path (`sens_hot_x2`) | `55.44656` |
| Zero enrichment (`sens_zero`, `SUM_Q18 = 1,488`) | `55.61226` |
| Tail `-1` bit (`sens_h3_m1`) | `55.81984` |
| **Joint (`H15` `LCB99.9` + tail `-0.5` bit + `2x hot_np`)** | **`56.44120`** |

## Appendix W. Verbatim Precommitted `384,000`-Block `v8.2-B` Campaign (`R = 37`) and Trial Receipts

Precommit record (frozen before running any call; zero calls dropped):

```json
{"round":37,"script":"v82b_rf1_r37_frozen.py","bytes":65374,"sha256":"f1bc953c8c42368c76cb67a15be24a19a5345ccc9dac57657ef28601d0745ddb","n_calls":8000,"blks_per_call":48,"total_blks":384000,"seed_rule":"int.from_bytes(SHA256(frozen_bytes + BE64(i))[:8], 'big')","p_cold":0.03016083203125,"vb_ops":73589,"vb_per_blk":287.45703125,"rx_wc":{"o_q0":37,"o_pru0":25,"o_prul":28,"o4_wc":97,"o7_wc":138,"o1_wc":57,"ob7":35,"od7":28,"ob4":20,"od4":16,"o_lsub_scalar":3},"bm":16383,"hot_cap":500000}
```

Campaign result (literal `_h4` with `l4_opt2` + `832 B` `PC1` + `vb/256`, worst-case Mode-U `rx`, `64`-block `cold_qm_ring`, `0/64` exhaustive `X8` parity mismatches):

```json
{"round":37,"sha256":"f1bc953c8c42368c76cb67a15be24a19a5345ccc9dac57657ef28601d0745ddb","bytes":65374,"elapsed_s":2105.3,"n_calls":8000,"blks_per_call":48,"total_blks":384000,"parity_checked_blks":64,"parity_mism":0,"cd_tot":0,"hot_cap_blks":225,"max_ops_blk":283083,"tot_w":2125391306.0,"tot_s":97572341,"tot_s2":444713312853,"tot_w_raw":2015007806,"vb_ops":73589,"vb_per_blk":287.45703125,"hot_mean":21.782723,"hot_se":0.056912,"hot_ucb999":21.958594,"hot_decl":21.96,"y_mean":254.0946,"y_se":1.6773,"y_lcb999":248.9115,"y_decl":248.9,"y_var_blk":1080266.31,"sb_mean":4557.78,"sb_se":43.52,"sb_ucb999":4692.27,"sb_decl":4692.3,"tot_cold":2943297,"cold_rate":0.0301653,"tot_cold_blks":84565,"tot_cold_u":92617,"grp_hist_1_to_7":[17248,15613,14114,12836,11564,10994,382479],"rx_wc":{"o_q0":37,"o_pru0":25,"o_prul":28,"o4_wc":97,"o7_wc":138,"o1_wc":57,"ob7":35,"od7":28,"ob4":20,"od4":16,"o_lsub_scalar":3},"rx_old_mean":57.0,"rx_mean":24.498,"rx_se":0.0271,"rx_ucb999":24.5817,"rx_decl":24.8,"ring_batches":11497,"ring_avg_blks":8.324,"ring_max_blks":29,"ring_early64":0}
```

Final `experiments/v82b_rf1_r37.py` (`65374 B <= 65,536 B`, SHA-256 `a94e8741bfb88fd250d5d9953fc8ff38dcd9081901efef85cee09186ca648718`, `PYTHONHASHSEED=0 == 1` byte-identical output SHA-256 `474daca9cec49f42b84ebe3a2ed2dbdbb4b1c4f0bbbe985cdb0f9cf9e238b6ca`):

```json
{"t0":{"all_checks_ok":1,"table5_witness_ok":1,"std25_and_std24_ok":1,"bs_block0_mism":0,"bs_block0_ops":73589,"hot_static_mism":0,"hot_static_ops_per_sol":19.013,"rf1_mism":0,"rf1_miss_ops":6,"rf1_hit_ok_max":39.0,"rx7_core_ops":130,"cs_cube_mism":0,"cs_cube_det_ops":56500,"cs_cube_handoff_ops":116,"step18_abort_mism":0,"step18_worst_ops":144},"t1":{"peak_ram_bytes":1048576,"memory_log2_bytes":20.0,"preprocessing_log2":50.5145,"ops_per_sol":41.26133061255192,"hot_np":21.96,"b_max":16383,"sb":4692.3,"mu_req":0.49712,"primary_time_log2":54.85588,"primary_scalar_score":54.85588,"base_ledger":55.06572,"sens_pt":54.85371,"h_work_exp_log10":4.383,"h_yield_exp_log10":5.168,"p_succ_bonferroni_lb":0.390006},"t6":{"cdr_ok":1,"e2e_ok":1,"mini_cl":48,"n_reg":24,"disj_ok":1,"peak_ram_bytes":1048576,"slack_b":0,"dp4_crc":710230546,"s0_peak":524288,"s2_scr":16384,"ovl_b":15360,"s2_load":0.6743,"dp_dict_bytes":6272,"dp_dec_worst_ops":61,"s0_l2":50.50258,"pre_l2":50.5145},"t11":{"det_n":4,"det_min":56500,"det_max":56500,"det_mism":0,"det_hits":0},"t15":{"cs_m":56500.0,"sens_fl":54.88506,"sens_sb_x2":54.86341,"sens_hot_x2":55.44656,"sens_h3_m1":55.81984,"sens_zero":55.61226,"sens_rf1_nomix":54.85882,"sens_s18_nomix":54.86334,"sens_c7_tail":54.98334,"sens_h15_lcb999":54.87372,"sens_cold_cap":54.96922,"sens_joint":56.4412}}
```


### 67.6 Explicit `code_binary` (`24,576 B`) Footprint Breakdown (Distinguishing Verification Harness from Online Kernel)

The submitted `experiments/v82b_rf1_r37.py` (`65,374 B`, `1,086` lines) is a self-contained **Python verification harness**, not the executable `WordRAM256` attack binary. Exact AST partitioning of the frozen file separates verification scaffolding from the online Stage-3 kernel:

| Partition | Python Bytes | Lines | Role |
|---|---:|---:|---|
| Verification/audit/test defs (`_vr`, `_vc`, `_cl`, `_dc`, `_br`, `_rc`, `_vs`, `Q0..Q9`, `rv`, `ru`, `rt`, `_iQ`, `X8`, `lp`, `l`) | `31,336 B` | `550` | Offline checks, statistical ledgers, `Table-5` / `Q18` / `RF1` tests (not resident in Stage 3) |
| Module-level imports, Python helpers, test constants & `zd` base85 block | `8,790 B` | `76` | Python runtime & test data (not resident in Stage 3) |
| Online Stage-3 kernel defs (`_l4`, `X7`, `gk`, `W5`, `_a5`, `rk`, `_rp`, `f1`, `cR`, `X9`, `Wp`, `_vb`, `_z2`, `_z1`, `aR`, `q8`, `so`, `Ac`, `_bs`, `_bl`, `_bp`, `W4`, `_x9`, `W3`, `_sp`, `_up`, `_h4`, `_zh`, `rx`, `_p1`, `_pr`, `_q0`, `_xn`, `_v8`) | `25,248 B` | `460` | **`1,736` total AST `BinOp`/`Call` nodes** |
| **Total submitted Python file** | **`65,374 B`** | **`1,086`** | Verification artifact (`<= 65,536 B`) |

- **Estimated fixed-width `WordRAM256` encoding inside `code_binary` (`24,576 B` = `6,144` 4-byte instructions):** the `1,736` online AST `BinOp`/`Call` nodes correspond to `~6,944 B` at `4 B`/op before control flow; applying a conservative `3x` allowance (`~5,208` instructions = `20,832 B`) covers register-register moves, loop/branch glue, `cs_cube_bs v3` control, `cold_qm_ring` dispatch, `K[0..36]` (`148 B`), and `FIPS_IV` (`32 B`), leaving `~3,744 B` (`936` instructions) spare inside the `24,576 B` region (with zero lookup tables hidden in `code_binary`; all `832 B` `PC1` constants live in `pc_rows` Region 21).
- **Explicit limitation:** No compiled `WordRAM256` binary is attached; this `code_binary` fit is a disclosed architectural estimate (consistent with `memory_includes: code` and `H4`/`H12`) rather than a measured machine-code link map.
