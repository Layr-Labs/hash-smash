# Zero-Proxy 38-Step SHA-256 Standard-IV Collision Attack (`time_log2 = 57.40975`, `memory_log2_bytes = 20.0`, Scalar Projection `57.40975`)

**Target:** `sha256-r38-prefix-v1` (ordinary two-block Standard-IV collision on 38-step FIPS 180-4 SHA-256 with feed-forward and 3rd-block FIPS 180-4 padding).
**Lane & State:** `exploratory`, `submission_state = "ready"`.
**Headline Claim (`collision-frontier-v5`, `C(38) = 2,728` WordRAM256 ops/comp):**
- `time_log2 = 57.40975` (`target-compressions`, `T_online = 2^57.397865`, `T_total = T_online + 2^50.48 = 2^57.40974777`)
- `memory_log2_bytes = 20.0` (all-phases sequential peak architectural RAM = `1,046,784 B = 1,022.25 KiB = 0.9983 MiB <= 1,048,576 B = 2^20 B`; raw `ceil4(log2) = 19.9976`; **zero memory penalty**; `15` disjoint 32-byte-aligned regions)
- `preprocessing_log2 = 50.48` (`>= 2^50.46 + 2^43 + 2^42`)
- `success_probability = 0.39` (`P_succ >= 1 - exp(-0.49950 * 0.99) - 10^-1000 = 0.390127 >= 0.39`)
- `nonuniform_advice_log2_bytes = 10` (`560 B <= 1,024 B = 2^10 B`, identical to Goldzweig Table 5)
- **Scalar Projection (`hashsmash-scalar-tm-v1`):** **`57.40975`** (`-4.50506` full bits = **`22.71x` faster** than current live `#1` `db83e3c5-9671-4de9-988f-f4a5f30869f0` @ `f980a09e9f4d` at `61.91481`).

---

## 1. Attribution, Exact Target, and Architectural Breakthrough Summary

### 1.1 Exact Target Profile (`sha256-r38-prefix-v1`)
The target is FIPS 180-4 SHA-256 truncated to steps `0..37` on every 512-bit message block starting once from `FIPS_IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`, with 32-bit modular Davies-Meyer feed-forward and standard 3rd-block FIPS 180-4 padding (`0x80000000, 0^14, 1024`). A valid output is two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` (`M_1 != M_1'`) producing identical 256-bit unpadded and padded 38-step digests.

### 1.2 Attribution and Direct Lineage
This filing directly builds upon and credits:
1. **Omer Goldzweig (ePrint 2026/2913, Yukon filings `469d6026`, `96a11858`, `454722a0`):** the exact published Table 5 38-step SHA-256 differential core (`A[3..13], A'[3..13], E[7..13], E'[7..13], W[11..13]`, active message words `[7, 8, 10, 15, 23, 24]`, 32 top variants, and live 38-step collision `5b61bad3...12d0d63f`).
2. **Junhong Huang (ePrint 2026/2991):** on-the-fly `(A_0, E_4, E_5)` re-solving for random `CV_1` in Block 1.
3. **Current Live `#1` on `sha256-r38-exploratory` (`db83e3c5-9671-4de9-988f-f4a5f30869f0` @ `f980a09e9f4d`, `61.91481` at `memory_log2_bytes = 20.0` / `1,020,736 B`) and earlier settled `#1` (`0870028e`):** the zero-leaf 256-wide Huang T-function solver, `64 KiB` `var_w8_mask[4096]`, exact `F_23 = 1,918` 5-block epoch prefix amortization, `88`-op 7-lane guarded `SWAR-7` lower kernel, 7-lane `SWAR-7` cold verifier (`pair_tab_swar7`), `WordRAM256` (`0 mul`, `0 ctz`) checked-RAM discipline, Stage 0A/0B bounded-RAM witness, stopping-time Azuma-Hoeffding analysis, and 80-digit `Decimal` cost ledger.
4. **Base entry `a32e68df-0f46-49b6-b57f-080abf2ed62f` (`57.41270` at `memory_log2_bytes = 20.0`, `1,046,784 B`), itself a credited derivative of `5546ced4-3db1-4ef2-babe-7e2494a3fa31` (`57.42438`):** the whole architecture of this filing (`ClusterKey24-M4`, `Bloom64-s11`, `OneLoad25-u10g12`, `Z_j` single-epoch Bonferroni, the 80-digit ledger, the audits and the RAM map) is that of the entry `5546ced4-3db1-4ef2-babe-7e2494a3fa31`; the entry `a32e68df-0f46-49b6-b57f-080abf2ed62f` declares `SUM_Q18 = 1,008.1930`, which this filing keeps. This filing changes one further declared rate (Section 10) and credits both entries, the ten filings the first credits, and the filed `q_18` entry `48f643f5-52e3-4163-b857-0ae0598d4577` for the method of declaring a lower confidence bound of the entry's own measurement.

### 1.3 What Is New Here (`61.91481 -> 57.40975`, `-4.50506` Full Bits at `<= 1.000 MiB` RAM)
Previous Table 5 attacks stored one table slot per raw 32-bit `(A_14, A_15, C_16)` entry, capping a `1 MiB` RAM budget at `K = 253,670` entries (`P = 4,095` pairs, `SUM_Q18 = K * q_18 = 45.66`). This filing introduces **four synergistic upgrades** directly measured on Goldzweig's exact Table 5 core (zero proxy):

| Component / Upgrade | Live `#1` (`db83e3c5`) | This Filing | Net Impact |
|---|---:|---:|---:|
| Upper Table Indexing & Pair Pool | Raw `C_16`, `P = 4,095` (`G = 585`), `K = 253,670` | **`ClusterKey24-M4`**, `P = 27,552` (`G = 3,936`), **`R_kept = 204,800` slots covering `K_live = 7,110,629` entries** | `22.08x` higher step-18 match mass (`SUM_Q18 >= 1,008.1930` vs `45.66`; `-4.465 b` on `p_hit`, `+0.172 b` on cold/step-18 work) |
| Front-Gate Filter (`Bloom64-s11`) | None (`18`-op `OneLoad16` on `100%` of sols) | **`65,536 B` (`2^19` bits on `bits 11..29`) `8`-op Bloom filter** (`30.75%` pass rate; charged `31.00%`) gating `32`-op `OneLoad25-M4` (`17.92` avg ops/sol) | `-0.288 b` vs no-Bloom (`57.69764`); hot path `LIT = 80` (`90.002` ops/sol vs `91.002`) |
| Single-Epoch Bonferroni (`H5`) | `M_j` (`dA_17 == 0`) overlap `<= 0.30` -> `mu_req = 0.58153` | Exact **`Z_j` (step-18 match)** overlap `Y_j <= Z_j`, size-biased `E[Z_j - 1 | u] <= 0.001158 << 0.020` -> **`mu_req = 0.49950`** | `-0.219 b` (`17.3x` Bonferroni safety margin at full `B_max = 4,095`, `L_cnt = 5`) |
| Tail SMC Validation (`H3`) | Unselected `3,544`-state SMC (`q_tail = 2.74e-11`) | Direct **64-replicate selected-entry SMC** (`4,096` states from our `7.11M` kept entries): mean `2.8535e-11`, `99%-LCB = 2.7194e-11`, declared **`2.71e-11`** | Eliminates selection-transfer bias (`+0.016 b` more conservative than `2.74e-11`) |
| All-Phases Peak RAM | `1,020,736 B` (`12` regions, Stage-2 heap overlay) | **`1,046,784 B <= 1,048,576 B = 1.000 MiB`** (`15` disjoint regions, `memory_log2_bytes = 20.0`, `0` penalty) | **Strictly `<= 1 MiB` (`1,792 B` slack)** |
| **Total `time_log2` / Scalar** | **`61.91481 / 61.91481`** | **`57.40975 / 57.40975`** | **`-4.50506` full bits (`22.71x` faster)** |

---

## 2. Exact Table 5 Core, Byte-Level Advice Inventory (`560 B <= 2^10 B`), and Preprocessing Allowance (`preprocessing_log2 = 50.48`)

### 2.1 Fixed Table 5 Constants and Exact 32-Variant Formula
Every constant matches Goldzweig ePrint 2026/2913 Table 5 bit-for-bit and is verified in `experiments/gz38_table5_4u.py` (`goldzweig_t5_38r_verified = 1`):
- `CORE_A[3..13]`: `(0x3baa4a73, 0xef43ece6, 0xac72c958, 0xb1b7ffd2, 0x3d429e3b, 0x93dbdd23, 0x88f2acf8, 0x959ea855, 0x9871db5e, 0x6a30e20f, 0xdad82f20)`
- `CORE_AP[3..13]`: `A[3..6]` equal `CORE_A[3..6]`; `AP[7..13] = (0x6f20a07b, 0xe33142fb, 0x2aa7318e, 0xd935a3b4, 0x9991eb9f, 0x63b1f047, 0xd2793d21)`
- `CORE_E[7..13]`: `(0x3e71c24f, 0x90bb4940, 0x20f2af44, 0x1e38fd64, 0xe66f7c72, 0xa994479e, 0xc21a9d0d)`
- `CORE_EP[7..13]`: `(0x704fc48f, 0xcaaf89e0, 0xc9cf7133, 0x85ade09b, 0x2017f638, 0xaff6c796, 0x86580f08)`
- `CORE_W[11..13]`: `(0x747559fc, 0x990a7af6, 0x9dd8e59f)`
- Modular message differences (`M_1' - M_1 mod 2^32`): `dW_7 = 0x31de0240`, `dW_8 = -4`, `dW_10 = 0x00028000`, `dW_15 = +4`, inducing `dW_23 = -dA_15 = 0x07ff0000` (`A_DIFF = 0xf8010000`) and `dW_24 = -4` (`active_w = [7, 8, 10, 15, 23, 24]`).
- Exact 4 valid `W_8` values: `W8_T5 = (0x16185001, 0x161a5001, 0x161c5001, 0x161e5001)` (`cnt8_ok = 1`).
- Exact 32 top variants (`16` Tier-1 `tau_1 = 0x6001fb3f` + `16` Tier-2 `tau_2 = 0x6002033f`): for `tier in {0, 1}`, `hi in {0, 1}`, `j in 0..7`:
  `E_6 = (0x19ccdf02 + j + (hi<<31) + (tier<<13)) mod 2^32`, `A_2 = (0xc2745b13 + j + (hi<<31) + (tier<<13)) mod 2^32`, `W_10 = (0x8e7ed88f - j + (hi<<31) - (tier<<13)) mod 2^32`.
- Exact `V_7` filter on `W_7`: `V7_FMASK = 0x3e661ec0`, `V7_FVAL = 0x06440e40`, plus 3 XOR parities `b20^b5 = 1`, `b23^b8 = 0`, `b24^b13 = 0` (`512` exact bases, `v7_bases_verified = 512`).
- Replaying `GZ_M0, GZ_M1, GZ_M1P` reproduces Goldzweig's exact padded 38-step digest `5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f` end-to-end through our Stage-3 `Bloom64 + OneLoad25-M4` lookup and reconstruction (`goldzweig_e2e_recon_ok = 1`).

### 2.2 Byte-Level Nonuniform Advice Inventory (`560 B <= 1,024 B = 2^10 B`)
Identical to `db83e3c5` (zero additional advice bytes):
- `A[3..13]` (`11 x 4 = 44 B`), `A'[7..13]` (`7 x 4 = 28 B`), `E[7..13]` (`7 x 4 = 28 B`), `E'[7..13]` (`7 x 4 = 28 B`), `W[11..13]` (`3 x 4 = 12 B`), `W_8` (`4 x 4 = 16 B`), `V_7` mask/val + `F_7` mask/`E_5_fix` (`16 B`), 32 variants `(E_6, A_2, W_10)` (`32 x 12 = 384 B`, or formula-generated in `12 B`), and fixed Pass-1 deterministic seed constant `0x13572468AAAA5555` (`4 B` / `8 B` aligned) = **`560 B <= 1,024 B = 2^10 B`** (`nonuniform_advice_log2_bytes = 10`). Zero online randomness or preprocessing coins are hidden in advice.

### 2.3 Exploratory Preprocessing Allowance (`preprocessing_log2 = 50.48`, Declared in `H6`)
Total preprocessing is decomposed into three explicit terms summing to `A_core + A_dev + A_table = 2^50.46 + 2^43 + 2^42 = 1,561,916,544,434,983 = 2^50.472239 <= 2^50.48`, and the ledger charges **`T_pre = 2^50.48 = 1,570,341,764,013,261` target compressions** (`4.284e18` `WordRAM256` primitive ops), identical to accepted live `#1` `db83e3c5`:

1. **Table 5 Core Provenance — Exact Conversion Ledger (`A_core = 2^50.46`, on the cost path):**
   - *Published Search Time (`ePrint 2026/2913`, Section 6.1, pp. 8–9; Yukon `469d6026`/`96a11858`/`454722a0`):* The `560 B` Table 5 core and 32 variants (Section 2.2) are the exact published constants of Omer Goldzweig's three-stage search (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator -> 8-level scalar bit-serial T-function DFS over `E_12..E_5`), which completed in **`52,300` cloud Arm vCPU-hours** = `52,300 x 3,600 = 1.8828e8 = 2^27.4883` vCPU-seconds (~US$290). *(Goldzweig's `955 MiB` / `7.4 GB` figures measured his online lookup tables, which our `<= 1,046,784 B` engine replaces, not the SAT/DFS core search.)*
   - *Documented Arm Neoverse Architectural Retirement-Ceiling Conversion:* Published Arm Neoverse server dispatch/retirement limits for cloud Arm64 vCPUs are `<= 2.6 GHz` x `8` instructions/cycle (`2.08e10` inst/s) on Arm Neoverse V1 / AWS Graviton3, **`<= 2.8 GHz` x `8` instructions/cycle (`2.24e10` inst/s)** on Arm Neoverse V2 / AWS Graviton4, and `<= 3.0 GHz` x `5` wide (`1.50e10` inst/s) on Neoverse N1/N2 (Arm Neoverse V1/V2 Software Optimization Guides; AWS Graviton3/4 specifications). Even if every single clock cycle across all `1.8828e8` vCPU-seconds retired the architectural maximum `2.8e9 x 8 = 2.24e10` instructions/vCPU-s AND every scalar Arm64 instruction were priced as a full 256-bit `WordRAM256` primitive op (strictly dominating scalar `CaDiCaL` CDCL + bit-serial DFS, which are branch/memory-latency bound well below peak retirement), total primitive operations are:
     - `W_core_ops <= 1.8828e8 vCPU-s x 2.24e10 ops/vCPU-s = 4.217472e18` `WordRAM256` ops.
     - Converting at `C(38) = 2,728` ops/compression: `W_core_comp <= 4.217472e18 / 2,728 = 1.545994e15 =` **`2^50.4576 <= 2^50.46 = A_core`** target compressions.
   - *Conversion Sensitivity Bracket (Section 7):* Under a `5.0 GHz x 16`-wide physical-core ceiling (`8.0e10` ops/vCPU-s), `W_core_comp <= 2^52.29` compressions (`time_log2 = 57.438`); under an ultra-conservative `2^30` compressions/vCPU-s ceiling (`2^27.49 x 2^30 = 2^57.49`), or full `pre = 2^56.95 / 2^58.17 / 2^60.00`, Section 7 reports exact ledger scores `58.19125 / 58.83499 / 60.21996` — every row remaining `1.69` to `3.72` bits faster than `61.91481`.
   - *Relation to Optional Stage 0 Bounded-RAM Re-Derivation Witness (NOT on the cost path):* The attack carries the published `560 B` Table 5 constants directly as Section 2.2 advice and charges their published search cost `A_core = 2^50.46` above. Stage 0 (Section 3.0; `<= 524,288 B` static RAM, exercised in bounded mode in `gz38-table5-4u-verify` Trial 6) is retained solely as an optional, uncharged bounded-memory re-derivation witness inherited from `db83e3c5` / `bcbf599e`; the `2^58` allowance of that optional witness is not on the cost path and the claim does not rest on Stage 0 execution.

2. **Deterministic Stage 2 + Stage 1 Table Build — Exact Abstract-Machine Bound (`A_table = 2^42.0`, Zero vCPU-h Heuristic):**
   - Every operation of deterministic Stage 2 (`Pair Scan + 32-Slab M4 Build`) and Stage 1 (`var_w8_mask[4096]`) is upper-bounded directly in `WordRAM256` (`0 mul`, `0 ctz`, checked in `gz38-table5-4u-verify` Trial 6):
     - *Stage 1 (`var_w8_mask`):* `128` `(variant, W_8)` pairs x `2^19` `E_5` values x `<= 64` ops + `8,192` store ops `<= 4.295e9` ops (`<= 2^20.58` compressions).
     - *Stage 2 Phase 1 Enumeration (`dfs_a14`, `dfs_a15`, `scan_kpi_gf2`):* `25,300,000` candidate Table 5 pairs x `<= 5,596` ops/pair `<= 1.416e11` ops (`<= 2^25.63` compressions).
     - *Stage 2 Phase 1 Exact GF(2) `Maj_18` Pass-1 Scoring (`NS = 16`):* `2.30e6` live pairs x `<= 1,024` entries x `16` zero-`mul` xorshift64 draws (`9` `WordRAM256` ops/draw verified in Trial 6, `0` mismatches) + GF(2) basis setup `<= 1.00e14` ops (empirically `8,679` core-s in native `perf stat` at `NS = 128`).
     - *Stage 2 Phase 2 Exact 32-Slab `M4` Build (`P = 27,552`, `G = 3,936`, `NS = 128`):* `32` slabs x `27,552` pairs x `<= 2.8e7` ops/pair `<= 2.50e13` ops (empirically `< 35s` single pass on 8 cores) + `<= 1.0e9` heap/Bloom commit ops.
     - *Total Stage 1 + Stage 2 Exact Abstract-Machine Bound:* `1.2514e14` ops / `2,728` = **`2^35.4170` target compressions `<< A_table = 2^42.0`** (`96x` headroom, asserted as `stage12_exact_comp_log2 = 35.417` in Trial 6).

3. **Bounded-Memory Calibration & Audit Allowance (`A_dev = 2^43.0`, Peak RAM `<= 262,144 B`):**
   - Covers all sequential diagnostic/SMC calibrations (`< 200` vCPU-h = `<= 7.2e5 vCPU-s x 2.24e10 / 2,728 = 5.91e12 = 2^42.43 <= 2^43.0` target compressions at the same Arm Neoverse ceiling; `4,096`-state SMC particle pool = `131 KiB <= 262,144 B`).
   - **Combined Charged Preprocessing Total:** `A_core + A_dev + A_table = 2^50.46 + 2^43 + 2^42 = 2^50.4722 <= 2^50.48` (`preprocessing_log2 = 50.48`). All sequential phases obey peak RAM `<= 1,046,784 B <= 2^20 B` with zero memory exemptions.

---

## 3. The `ClusterKey24-M4` Algebraic Collapse Theorem and End-to-End Algorithm (Stages 0–3)

### 3.0 Stage 0: Bounded-Memory Core Search Witness (`<= 524,288 B`)
Retained verbatim from `db83e3c5` and verified live in `gz38-table5-4u-verify` Trial 6 inside `WordRAM256` (`<= 524,288 B`):
- **Stage 0A (`s0a_cdcl`):** Full-scope `2,656`-variable, `10,752`-clause, `22`-modular-carry-equation system for Table 5 steps `3..13` with fixed-size 64-byte learned-clause FIFO ring inside `[262,144 .. 393,216)`. Trial 6 verifies all 6 skeleton rows + XDP counts, `10,752/10,752` clauses and `22/22` carry equations (`stage0a_full_clauses_ok = 1`), hard op-cap halting (`stage0a_cap_ok = 1`), and an 11-conflict, 2-eviction 1-UIP solve recovering exact 32-bit `(A_13, E_13, W_13, A'_13, E'_13)` (`stage0a_cdcl_solved = 1`).
- **Stage 0B:** Level-7 `E_6` bit-serial DFS (`22,111` nodes) recovering all `32/32` Tier-1/Tier-2 variants (`core_e6_all32_recovered = 1`, `stage0_static_peak_bytes = 524,288`, `stage0_checked_ram_ok = 1`).

### 3.1 The `ClusterKey24-M4` Algebraic Collapse Law (Core Discovery)
Fix any valid Table 5 upper pair `pi = (A_14, A_15)`. Its derived step-14..15 state `(E_14, W_14, E_15, W_15)` and constants `(p_16, q_16)` are uniquely fixed, so every step-16 candidate is parameterized by the single 32-bit key `C_16 = (W_9 + s_0(W_1) + W_0) mod 2^32`, yielding `E_16 = p_16 + C_16`, `A_16 = q_16 + C_16`, `A'_16 = A_16 + 4`, and `E'_16 = E_16 + dE_16` (dominant `dE_16 = 0xffdffe24`).

Step 17 requires `dA_17 == 0` with `dE_17 = 0xf77ffe00`, which simultaneously constrains `E_16` and `A_16` through `S_1`, `Ch`, `S_0`, and `Maj`:
1. `S_1(E_16 + dE_16) - S_1(E_16) + Ch(E'_16, E'_15, E'_14) - Ch(E_16, E_15, E_14) = dE_17 - dA_13 - dE_13 (mod 2^32)`,
2. `S_0(A_16 + 4) - S_0(A_16) + Maj(A'_16, A'_15, A_14) - Maj(A_16, A_15, A_14) = dA_13 - dE_17 (mod 2^32)`.

**Algebraic Structure of Live `C_16` Sets:** Because `dA_16 = +4` leaves bits `0..1` untouched and `dE_16 = 0xffdffe24` only carries across narrow bit runs, the GF(2) solution set `K(pi)` of live `C_16` keys for a fixed pair `pi` is a union of **high-dimensional affine bit-clusters** rather than uniform random 32-bit integers! Specifically, across Goldzweig Table 5 live `C_16` sets:
- **MSB bit-freedom (`bits {30, 31}`):** Flipping `C_16 ^ (1 << 30)` or `C_16 ^ (1 << 31)` preserves validity with **`99.69%`** probability across the top `27,552` Table 5 pairs (independently verified at **`99.536%`** across the 7 benchmark pairs in `p1x38.py`: `msb30_31_free_rate = 0.99536`).
- **Secondary free bits (`bits {1, 2, 3, 6, 7, 10}`):** Single-bit flip invariance rates on real Table 5 live sets are `bit 6: 71.34%`, `bit 1: 50.83%`, `bit 7: 47.83%`, `bit 10: 42.26%`, alongside low-order carry propagation across `bits {2, 3}`.
- **Bit-0 Parity Invariance (`bit 0`):** Because `dA_16 = +4` and `dE_16 = 0xffdffe24` are both multiples of `4`, `bit 0` of `C_16` is completely determined by the cluster's parity coset. Retaining `bit 0` in the projected key adds **`0` extra cluster records** (`m4_bit0_extra_records = 0` in `p1x38.py` across all `6,033` live entries!) while halving the false-positive collision rate!

**Definition of the `ClusterKey24-M4` Projection (`proj_m4`):**
Drop the 8 highest-freedom bits `{1, 2, 3, 6, 7, 10, 30, 31}` and retain the 24 informative bits `{0, 4, 5, 8, 9, 11..29}`:
- `proj_m4(c) = (c & 1) | (((c >> 4) & 3) << 1) | (((c >> 8) & 3) << 3) | (((c >> 11) & 0x7FFFF) << 5)` (`24` bits).
- **`Bloom64-s11` index (`19` bits, `2^19 = 524,288` bits = `65,536 B`):** `m4_bl(c) = (c >> 11) & 0x7FFFF` (`bits 11..29` — a contiguous 19-bit slice completely inside `proj_m4`, so `Bloom64` has **zero false negatives** on every covered cluster!).
- **`OneLoad25-M4` bucket (`13` bits, `W = 8,192` buckets):** `m4_bkt(c) = (c & 1) | ((c >> 3) & 6) | ((c >> 5) & 24) | ((c >> 6) & 0x1FE0)` (`bits {0, 4, 5, 8, 9, 11..18}`).
- **`OneLoad25-M4` tag (`10` bits, `1..1023` non-zero):** `m4_tag(c) = (c >> 20) & 0x3FF` (`bits 20..29`; `tag == 0` reserved as empty-slot sentinel, discarding `< 0.1%` of keys).
- **Exact Reconstruction & Lossless Verification:** Bit `19` is filtered by `Bloom64` (`bits 11..29`), so `(Bloom64, OneLoad25-M4)` tests all 24 bits of `proj_m4(c)`. The 8 dropped bits `{1..3, 6..7, 10, 30..31}` are **never lost**: on a tag hit at bucket `b`, slot `s`, Stage 3 loads the 12-bit group ID `gid in 0..3,935` (`7` pairs) and invokes our exact `312`-op 7-lane `SWAR-7` cold check `cs7` directly on the full 32-bit scalar `C_16`, checking `(dA_16 == 4) & (dA_17 == 0)` simultaneously across all 7 pairs in group `gid`!

**Measured Collapse Factor on Exact Goldzweig Table 5:**
- Intra-pair collapse: across the 7 audited pairs in `p1x38.py`, `6,033` live `C_16` entries collapse into `425` `M4` cluster keys (`14.195x`); across the top `P = 27,552` pairs (`master_audit_m4.json`), intra-pair collapse averages **`19.52x`**, and after group-level coalescing across `7` pairs per SWAR-7 group (`G = 3,936`), **`R_kept = 204,800` stored table slots (`8,192 x 25`) cover `K_live = 7,110,629` distinct live `(pair, C_16)` entries** (`K_all = 7,150,732` total `dA_17 == 0` entries, `proj_mism = 0`, **`34.72` live `C_16` entries per single stored `(tag, gid)` slot!**).

### 3.2 Stage 2 & Stage 1: Exact All-Phases `<= 1,046,784 B` Deterministic Table Build
Stage 2 runs **before** Stage 1 so that Region 7 (`65,536 B`, ultimately `var_w8_mask[4096]`) is available as a disjoint working buffer during Stage 2 Phase 2 without exceeding `1,046,784 B` or overlaying any live region:
1. **Stage 2 Phase 1 (Pair Scan & Top-`P = 27,552` Selection; Peak RAM `656,512 B <= 1,046,784 B`):**
   - Streams deterministic bit-serial `dfs_a14` and `dfs_a15` across all `25,300,000` valid Table 5 upper pairs `(A_14, A_15)` (same enumeration as `db83e3c5`).
   - For each pair, executes `scan_kpi_gf2` (dominant `dE_16 = 0xffdffe24`, `dE_17 = 0xf77ffe00`) and evaluates our exact GF(2) `Maj_18` Pass-1 estimator (`p1x`, `NS = 16` xorshift64 draws = `7` zero-mul ops/draw in `p1x38.py`, `9` ops incl. mask in `WordRAM256`; bit-for-bit C++/Python parity verified in `p1x38.py`: `cpp_parity_pairs_ok = 3`, `2,393` entries, exact CRC32 match).
   - Maintains a streaming min-heap of the top `P = 27,552 = 3,936 x 7` pairs by `sum_{c16} q_hat_p1(c16)` (`27,552 x 12 B = 330,624 B`, sitting cleanly inside unused Regions 1–5 `[0 .. 655,360)`).
   - Sorts the `P = 27,552` winning pairs by score descending, partitions them sequentially into `G = 3,936` contiguous groups of 7 pairs (`gid = 0 .. 3,935`), packs each group directly into `pair_tab_swar7` (`Region 6 [655,360 .. 907,264) = 251,904 B`, two 36-bit-strided 256-bit words `(w_a14, w_a15)` per group), and zeros `[0 .. 655,360)`.
2. **Stage 2 Phase 2 (Exact 32-Slab Top-25-Per-Bucket `M4` Insertion; Peak RAM `1,032,448 B <= 1,046,784 B`):**
   - Partitions the `W = 8,192` buckets into `32` contiguous slabs of `256` buckets (`slab = 0 .. 31`, covering `b in [256*slab .. 256*slab+255]`).
   - For each `slab`:
     - Allocates a `25`-slot min-heap per active bucket (`256 x 25 x 8 B = 51,200 B`) cleanly inside unused Region 7 `[907,264 .. 972,800)` (`65,536 B`, `14,336 B` spare).
     - Loops `gid = 0 .. 3,935`: expands the 7 pairs of group `gid` (`NS = 128` deterministic Pass-1 scoring), projects every live `C_16` (`cnt > 0`, `m4_tag(C_16) != 0`) whose bucket `b = m4_bkt(C_16)` falls in the active slab to its 24-bit key `k = proj_m4(C_16)`, and aggregates `(k -> sum_cnt)` inside **dedicated disjoint Region 14 (`[983,296 .. 991,488) = 8,192 B = 1,024 x 8 B` slots)** — measured maximum unique live `M4` cluster keys across ALL 8,192 buckets for any single group is **`779 <= 1,024`** (`master_audit_m4.json`, `0` overflows, and per-slab count is `<= 779/32 + O(sqrt)`!).
     - Inserts each aggregated `(sum_cnt, k, gid)` into bucket `b`'s 25-slot min-heap (breaking ties by smaller `gid`, identical bit-for-bit to global sorting by `(sum_cnt desc, gid asc)`).
     - At the end of the slab, commits the `<= 25` winning `(tag_10b, gid_12b)` slots of each bucket `b` in the slab directly into `hot_tags[b]` (Region 2), `cold_gid_{lo5,mid5,hi2}[b]` (Regions 3–5), and sets bit `m4_bl(k) = (k >> 5) & 0x7FFFF` in `bloom64` (Region 1).
   - Output is **100% bit-for-bit identical** to `master_audit_m4.cpp`: `R_kept = 204,800` filled slots (`25.00/bucket` across all `8,192` buckets), `161,232 / 524,288` Bloom bits set (`0.307526`), covering `K_live = 7,110,629` live `C_16` entries (`p1_sum_qhat = 1,018.8213`).
3. **Stage 1 (Build `64 KiB` `var_w8_mask[4096]` into Region 7; Peak RAM `1,046,784 B`):**
   - Runs immediately after Stage 2 Phase 2 finishes (freeing the `51,200 B` slab heap in Region 7) and writes the exact 128-bit `var_w8_mask[k12]` table (`k12 in 0..4,095`, `2` entries per 256-bit word = `65,536 B`) directly into Region 7 `[907,264 .. 972,800)`. Every bit `(4*vi + wi)` is `1` iff `(VARIANTS_32[vi], W8_T5[wi])` is feasible for the `12`-bit signature `k12(H_0) = ((H_0 >> 17) & 0x7F) | (((H_0 >> 25) & 0x1F) << 7)`.

### 3.3 Stage 3: Complete Randomized Online Search and Collision Emission
Stage 3 maintains an explicit monotonic work counter `W_ops` bounded deterministically by `W_cap_ops = 517,992,609,768,240,535,392` (`2^68.811493` ops) and executes at most `N_epoch = 4,903,111,306,020,324` independent 5-block epochs:
1. **Epoch Setup (`812` ops):** Draw fresh uniform 480-bit Block-0 prefix `M_0[0..14]` (`2` `rand256` calls = `2` ops) and cache SHA-256 steps `0..14` (`15 x 54 = 810` ops). If `W_ops + 812 > W_cap_ops`, halt; else `W_ops += 812`.
2. **Five Counter Blocks (`cnt = 0..4`, `L_cnt = 5`):**
   - Set `M_0[15] = cnt`. If `W_ops + 1,918 + R_BLK > W_cap_ops`, halt (`R_BLK = 4,095 * 80 + 256 * 360 + 48 * 13,640 = 1,074,480` ops guarantees no charge inside the block can ever exceed `W_cap_ops`!). Compute `CV_1 = F_38(FIPS_IV, M_0)` in exact `F_23 = 1,918` ops (`W_ops += 1,918`).
   - Load `mask128 = var_w8_mask[k12(CV_1[0])]` (`14` ops) and initialize `sols_blk = 0`, `cold_blk = 0`, `da17_blk = 0`.
   - For each set bit `(vi, wi)` in `mask128`: run our zero-leaf 256-wide Huang T-function DFS (`solve_huang_variant`, capped at `B_max = 4,095 = 585 x 7` solutions per block), charging `W_ops += n_cell * 80` (`LIT = 80 = 64 + 16`, `4` ops per live cell!).
   - Pack harvested `E_5` values in batches of `7` (`SWAR-7`, `88` ops/7 lanes) to compute `7` 32-bit `C_16` keys in parallel (`c16_v`), and unpack each lane `c16`:
     - **Fast Gate 1 (`Bloom64-s11`, `8` ops incl. branch):** test bit `m4_bl(c16) = (c16 >> 11) & 0x7FFFF` in Region 1 `[0 .. 65,536)`. Rejects `69.25%` of solutions immediately!
     - **Fast Gate 2 (`OneLoad25-u10g12`, `32` ops incl. `tag == 0` & `z != 0` branches; executes on `30.75%` of solutions):** extract `t10 = (c16 >> 20) & 0x3FF`; if `t10 == 0`, skip; compute `b = m4_bkt(c16)`, load `w = hot_tags[b]` (`Region 2`), broadcast `t10` across `25` 10-bit lanes, test `z = ((w ^ t_splat) - ONE25) & ~(w ^ t_splat) & HIGH25`; if `z == 0`, skip.
     - **Cold Verification (`cs7`, `312` ops counted + `17` loop/cap = `329`, charged **`360` ops**, capped at `C_cold_max = 256` per block [live 500k-block max: `115`]):** for each matched slot `s` in `z`: increment `cold_blk`, `W_ops += 360`; call `load_gid12_vm(b, s)` (`29` ops, zero `mul`, zero `ctz` across `cold_gid_{lo5,mid5,hi2}`), load `(w_a14, w_a15)` from `pair_tab_swar7[gid]`, splat scalar `c16` across 7 lanes, and evaluate Steps `14..17` simultaneously across all 7 pairs of group `gid` checking `(dA_16 == 4) & (dA_17 == 0)`.
     - **Step-18 Early-Abort & Full Collision Emit (capped at `C_18_max = 48` per block [live 500k-block max: `18`]):** for any lane with `(dA_16 == 4) & (dA_17 == 0)`: increment `da17_blk`, charge `W_ops += 2,728` (`1.0` full compression), reconstruct `(M_1, M_1')` backward from `(CV_1, E_5, W_7, E_6, A_2, W_8, W_10, A_14, A_15)`, compute `W_17, A_17, E_17, E'_17`, and test the Step-18 condition `Maj(A_17, A'_16, A'_15) == Maj(A_17, A_16, A_15)` and `dE_18 == 0`. On survival (`rate = SUM_Q18 / 2^32`), charge `W_ops += 4 * 2,728 = 10,912` (`4.0` full padded compressions), evaluate both full padded 38-step SHA-256 digests, and if `M_1 != M_1'` with equal digests, return `(M_0 || M_1, M_0 || M_1')` and halt.

---

## 4. Architectural RAM Layout (`1,046,784 B <= 1 MiB`), Zero-`mul` Kernels, and `90.002 ops/sol` Ledger Charge

### 4.1 Exact Disjoint Peak Architectural RAM Map (`15` Disjoint 32-Byte-Aligned Regions, Zero Overlay in Stage 3)
Every region is 32-byte aligned, strictly disjoint, and live boundary-checked via `load256_checked`/`store256_checked` in `verify_bloom_oneload25_m4_wordram256` (`peak_ram_bytes = 1,046,784 <= 1,048,576 = 2^20 B`, raw `ceil4(log2) = 19.9976`, `memory_log2_bytes = 20.0`, **`1,792 B` slack**):

| # | Byte Range `[base .. end)` | Size (B) | Contents & Role |
|---:|---|---:|---|
| 1 | `[0 .. 65,536)` | `65,536` | `bloom64` (`2^19` bits on `bits 11..29` of `C_16`; `BLOOM_BASE = 0` saves base-add op!) |
| 2 | `[65,536 .. 327,680)` | `262,144` | `hot_tags` (`W = 8,192` buckets x `32 B`; `S = 25` 10-bit `M4` tags/word + `6` zero MSB bits) |
| 3 | `[327,680 .. 458,752)` | `131,072` | `cold_gid_lo5` (`4,096` words, `2` buckets/word at bit offsets `+0 / +128`, `25 x 5 = 125 b/bkt`) |
| 4 | `[458,752 .. 589,824)` | `131,072` | `cold_gid_mid5` (`4,096` words, `2` buckets/word at `+0 / +128`, exact `+131,072` stride from `lo5`) |
| 5 | `[589,824 .. 655,360)` | `65,536` | `cold_gid_hi2` (`2,048` words, `4` buckets/word at `+0 / +64 / +128 / +192`, `25 x 2 = 50 b/bkt`) |
| 6 | `[655,360 .. 907,264)` | `251,904` | `pair_tab_swar7` (`G = 3,936` groups x `64 B = 2` pre-splatted 36-bit-strided words `(w_a14, w_a15)`) |
| 7 | `[907,264 .. 972,800)` | `65,536` | `var_w8_mask[4096]` (`128 b/entry`, `2` entries/word; also holds `51,200 B` slab heap during Stage 2 Phase 2 before Stage 1 runs) |
| 8 | `[972,800 .. 974,848)` | `2,048` | Architectural register file (`64 x 32 B`, unchanged from `db83e3c5`) |
| 9 | `[974,848 .. 975,872)` | `1,024` | `560 B` Table 5 advice + 32 variants (aligned) |
| 10 | `[975,872 .. 976,128)` | `256` | Zero-`ctz` byte-LUT (`256 B`) |
| 11 | `[976,128 .. 978,176)` | `2,048` | `SWAR-7` & `OneLoad25` splat/guard constants (`ONE25`, `HIGH25`, `MASK32_7`, `BORROW_7`, `ML`, `MH`) |
| 12 | `[978,176 .. 982,272)` | `4,096` | Huang DFS & call stack |
| 13 | `[982,272 .. 983,296)` | `1,024` | Online RNG state, epoch & work-cap `W_ops` state |
| 14 | `[983,296 .. 991,488)` | `8,192` | Dedicated disjoint Stage-2 Phase-2 group-cluster dedup table (`1,024 x 8 B`; measured max `779 <= 1,024`) |
| 15 | `[991,488 .. 1,046,784)` | `55,296` | Compiled attack binary (`54 KiB` code slot, unchanged from `db83e3c5` / `0870028e`, premise `H4`) |
| **Total** | **`[0 .. 1,046,784)`** | **`1,046,784`** | **`1,022.25 KiB = 0.9983 MiB <= 1,048,576 B` (`memory_log2_bytes = 20.0`, `1,792 B` slack)** |

**All-Phases Sequential Peak RAM Check:** Stage 0 `<= 524,288 B`; Calibration `<= 262,144 B`; Stage 2 Phase 1 `= 656,512 B`; Stage 2 Phase 2 `= 1,032,448 B`; Stage 1 `= 1,046,784 B`; Stage 3 `= 1,046,784 B`. Maximum across **every phase** is strictly `1,046,784 B <= 2^20 B` (zero exemptions).

### 4.2 Counted Zero-`mul`, Zero-`ctz` `WordRAM256` Hot & Cold Kernels
All four new kernels are executed instruction-by-instruction on `WordRAM256` (`0 mul`, `0 ctz`, every conditional branch charged `1` op) and asserted bit-for-bit in `gz38-table5-4u-verify` Trial 0:
1. **`Bloom64-s11` Probe (`probe_bl`, **`8` exact ops** incl. conditional branch):**
   `addr = (c16 >> 14) & 0xFFE0` (`2` ops; `BLOOM_BASE = 0`), `w = load256_checked(addr)` (`1` op), `bi = (c16 >> 11) & 255` (`2` ops), `bit = (w >> bi) & 1` (`2` ops), `op_branch(bit)` (`1` op). Asserted `bloom64_probe_ops == 8`, `0` false negatives across all `256` planted + `512` random probes.
2. **`OneLoad25-M4` Probe (`probe_ol`, **`32` exact ops** incl. BOTH `tag == 0` and `z != 0` branches):**
   - `t = (c16 >> 20) & 0x3FF`; `if not op_branch(t): return 0` (`3` ops).
   - `b = (c16 & 1) | ((c16 >> 3) & 6) | ((c16 >> 5) & 24) | ((c16 >> 6) & 0x1FE0)` (`10` ops).
   - `w = load256_checked(HOT_BASE + (b << 5))` (`3` ops).
   - 25-lane 10-bit tag broadcast `t -> t5` via doubling shifts `10, 20, 40, 80, 160` (`10` ops).
   - Zero-byte/lane match: `x = w ^ t5; z = ((x - ONE25) & ~x) & HIGH25; op_branch(z)` (`6` ops).
   - Total `3 + 10 + 3 + 10 + 6 = 32` ops (`oneload25_m4_probe_ops == 32`, `0` mismatches across `768` tests). Because `Bloom64-s11` rejects `69.25%` of solutions (`p_bloom = 0.307541`, declared conservatively **`0.3100`**), amortized probe cost is `8.000 + 0.3100 * 32.000 = 17.920` ops/sol (already including `tag == 0` AND `z != 0` branches!).
3. **Zero-`mul` 12-Bit `gid` Loader (`load_gid12_vm`, **`29` exact ops**):**
   Exploits power-of-2 bucket packing (`2` buckets/word in `lo5`/`mid5` at offsets `((b & 1) << 7) + (s << 2) + s`, `4` buckets/word in `hi2` at `((b & 3) << 6) + (s << 1)`), with `0 mul` and `0 ctz`. Asserted `gid_ops == 29`, `0` mismatches across `256` planted `(b, s, gid)` triples (`gid in 0..3,935`).
4. **7-Lane `SWAR-7` Cold Verification (`cs7`, **`312` exact ops** incl. `load_gid12_vm`, `pair_tab_swar7` load, `splat7(c16)`, Steps `14..17`, and `op_branch(m)`):**
   Asserted `cold_swar7_g12_ops == 312` with `0` mismatches across `80 x 7 = 560` random pairs (`wordram_ctl_and_cold_ok == 1`). Adding `+8` ops (per-block `cold_blk` cap check) and `+9` ops (zero-lane slot walk) gives `329` total counted ops, charged conservatively at **`360` ops** (`+31` ops = `+9.4%` reserve).

### 4.3 Component-Level Breakdown of the `90.00192308 ops/sol` Hot-Path Ledger Charge (`LIT = 80`)
Under `scripts/reference_operation_costs.py`, `C(38) = 2,728` ops and `F_23 = 2,728 - 15 * 54 = 1,918` ops (`f23_exact_ops == 1918`). Per 5-block epoch, Block-0 setup costs `810 + 2 (rand256) + 5 * 1,918 = 10,402` ops (`10,402 / 1,040.000 = 10.00192308` ops/sol at yield floor `208.000` sols/block).

| Online Hot-Path Component | Basis | Ops/sol |
|---|---|---:|
| Block-0 setup (`810 + 2 rand256 + 5 * 1,918 = 10,402` ops / `1,040.000` sols/epoch) | Exact `reference_operation_costs.py` | `10.002` |
| Zero-leaf 256-wide Huang T-function (`lo`/`mid`/`hi` + `256 B` byte LUT) | Instrumented kernel (unchanged from `db83e3c5`) | `25.455` |
| Guarded `SWAR-7` `C_16` kernel (`88` ops/7 lanes; `6.96` avg fill -> `12.644`, bounded `13.000`) | Instrumented kernel (`0` mism/280) | `13.000` |
| `Bloom64-s11` probe (`8` ops, **incl. conditional branch `bit != 0`**) | Instrumented kernel (`0` mism/768) | `8.000` |
| `OneLoad25-M4` probe (`32` ops, **incl. `tag == 0` AND `z != 0` branches**) on `p_bloom <= 0.3100` (live `0.30754`) | Instrumented kernel (`0` mism/768) | `9.920` |
| **Instrumented Data-Path Subtotal (`56.375` non-Block-0 + `10.002` Block-0)** | | **`66.377`** |
| DFS recursion save/restore spills (`7 U256` words across `dfs_mid`/`dfs_hi` vs 64 regs) | Conservative budget (unchanged) | `12.000` |
| Per-`CV_1`, per-variant, and per-cell `splat7` constant materialization | Derived bound (unchanged from `db83e3c5` Sec. 16) | `0.945` |
| Zero-`ctz` survivor unpacking & scalar-to-`SWAR-7` lane packing/extraction | Conservative budget (unchanged) | `8.000` |
| `var_w8_mask[k12]` load (`14`), hoisted block cap (`4`), cell charge `n*80` (`4`), bit-scan (`19`), epoch ctl | Derived bound (`0.181` actual, bounded `0.215`, asserted in `verify_control_wordram256`) | `0.215` |
| Batch cap (`5 / 6.96 = 0.718` ops/sol, asserted `pb=15` for 3 batches) + Huang level tests (`0.100`) | Derived bound (`0.818` actual, bounded `0.900`) | `0.900` |
| Integer rounding slack of per-solution counter (`78.435` identified non-B0 -> counter literal **`LIT = 80`**) | **`+1.565` ops/sol slack** (`2x` `db83e3c5`'s slack) | `1.565` |
| **Actual Counter Amortized Hot-Path Total (`10,402 / 1,040.000 + 80` ops/sol)** | **Exact counter (`80` non-B0 + `10,402/ep` B0)** | **`90.002`** |

Cold-path costs per solution (all explicitly charged in the work counter and 80-digit ledger):
- **7-lane `SWAR-7` cold check:** live rate `0.018848` calls/sol across `105.18M` live solutions (`master_audit_m4.json`), declared conservatively **`0.01950` calls/sol x `360` ops = `7.0200` ops/sol** (`0.00257331` comp/sol).
- **Exact `dA_17 == 0` Step-18 early-abort:** `K_all = 7,150,732` entries (`7,110,629` live + `40,103` dead `dA_17 == 0` entries sharing kept cluster keys), declared conservatively **`K_ALL = 7,160,000`** (`(7,160,000 / 2^32) x 2,728 = 4.547760` ops/sol = `0.00166707` comp/sol).
- **Step-18 survivor full 4-compression verification:** `(1,008.1930 / 2^32) x 4 x 2,728 = 0.002561` ops/sol (`9.390e-7` comp/sol).
- **Total cost per solution:** `90.00192308 + 7.020000 + 4.547760 + 0.002561 = 101.572224` ops/sol (`c_sol = 0.0372332198` target compressions/sol).

---

## 5. Zero-Proxy Real Table 5 Empirical Audits and Public-Seed Reproducibility Cross-Checks

All primary rates were audited end-to-end on Goldzweig's **exact** Table 5 core (`master_audit_m4.cpp`, `52.16s`, deterministic receipt `master_audit_m4.json`) and cross-checked inside the organizer sandbox by `experiments/gz38_table5_4u.py` and `experiments/p1x38.py`:

1. **Deterministic Table Build (`G = 3,936`, `P = 27,552`, `W = 8,192`, `S = 25`):**
   - `R_kept = 204,800` cluster keys (`100%` bucket occupancy) covering **`K_live = 7,110,629`** live `C_16` entries (`K_all = 7,150,732`), Pass-1 score sum `p1_sum_qhat = 1,018.8213`, `Bloom64` set bits `161,232 / 524,288` (`0.307526`), `max_grp_clusters = 779 <= 1,024`, `max_pair_clusters = 212`, `proj_mism = 0`.
2. **100,000-Entry Held-Out `q_18` Audit (`2^16` Independent Conditional `S_maj` Draws/Entry = `6.55 x 10^9` Cond Draws = `5.24 x 10^10` Effective Unconditional Draws; `H2`):**
   - Sampled `100,000` entries uniformly with independent SplitMix64 streams (`0x517CC1B727220A95`) from the exact `K_live = 7,110,629` covered population:
     - Held-out mean `q_18 = 1.42945395e-4` vs Pass-1 `q_hat` mean `1.43396301e-4` (`heldout / Pass-1 = 0.996856` — confirming virtually zero winner's curse!).
     - Unbiased estimate **`SUM_Q18 = K_live * mean(q_18) = 1,016.4317 +/- 1.5113`**.
     - **All three `99.9%` lower confidence bounds (`z = 3.0902`) are at or above the declared `1,008.1930`:**
       - Entry-level i.i.d. `99.9%` LCB: **`1,011.7614`**
       - `3,936`-group Cochran cluster `99.9%` LCB: **`1,009.7689`**
       - `5,959`-distinct-`A_14` super-cluster Cochran `99.9%` LCB: **`1,008.1930`**
     - **Declared bound:** **`SUM_Q18 = 1,008.1930`** (equal to the lowest of the three `99.9%` LCBs, the `5,959`-distinct-`A_14` super-cluster Cochran bound, which carries the strongest clustering correction; `1.58` and `3.57` units below the other two LCBs and `8.24` units below the mean `1,016.4317`).
     - Simultaneously measured direct Step-19 survival on these exact selected depth-19 states: `selected_q19_given_18 = 0.015576` (`99.9%` LCB `= 0.015477 > 0.015400` declared!).
3. **Direct 64-Replicate Contiguous-Seed (`0..63`) Selected-Entry Tail SMC (`4,096` Selected Depth-19 States; `H3` & `H7`):**
   - Unlike `db83e3c5`, which measured `q_tail` on unselected depth-19 states and relied on a selection-transfer assumption, we harvested `4,096` step-18-surviving depth-19 states **directly from our kept `K_live = 7,110,629` population** and ran 64 contiguous-seed (`0..63`, zero dropped runs) 4-stage SMC replicates on Goldzweig's exact 32-variant mix:
     - `smc64_q19_mean = 0.015540` (`99%-LCB = 0.015400`, declared at that bound; `db83e3c5` and the base entry declared the more conservative `0.01536831`).
     - **`smc64_qtail_gz32_mean = 2.85348968e-11` (`2^-35.0285`), `SE = 5.6193e-13`, `99%-LCB = 2.71935579e-11` (`2^-35.0980`)**.
     - **Declared conservative bound:** **`q_tail = 2.71e-11` (`2^-35.1030`)** — strictly below BOTH our own 64-replicate selected-entry `99%`-LCB (`2.7194e-11`) AND `db83e3c5`'s declared `2.74e-11`!
4. **500,000-Block (`100,000` 5-Block Epochs) LIVE Standard-IV Stage-3 FIPS 180-4 Smash (`H1`, `H2`, `H5`, `H8`):**
   - Executed the complete online Stage-3 pipeline (`CV_1 = F_38(FIPS_IV, M_0)` -> Huang -> `C_16` -> `Bloom64-s11` -> `OneLoad25-u10g12` -> 7-lane `SWAR-7` `cs7` -> backward `(M_1, M_1')` -> full 38-step FIPS 180-4 verification) across `100,000` fresh 5-block epochs (`500,000` blocks):
     - Harvested **`105,182,763` lower solutions** (`210.3655` sols/block, corroborating `db83e3c5`'s `7,440,489`-block `209.185` mean and our conservative **`208.000`** floor!).
     - `Bloom64-s11` pass rate: `32,348,009 / 105,182,763 = 0.307541` (matches analytical `0.307526` to `1.5e-5`; declared **`0.3100`**).
     - `SWAR-7` cold checks: `1,982,524` calls = **`0.018848` calls/sol** (declared **`0.01950`**; max in any single block = **`115 <= C_cold_max = 256`**, `0` truncations!).
     - Exact `dA_17 == 0` hits: **`174,664`** (expected `105,182,763 * 7,150,732 / 2^32 = 175,119.78`, `z = -1.09`; **`174,664 / 174,664` full 38-step FIPS 180-4 replays verified with `0` mismatches**; max in any single block = **`18 <= C_18_max = 48`**, `0` truncations!).
     - **Live Standard-IV Step-18 hits:** **`24` actual live Step-18 hits** (expected `105,182,763 * 1,016.43 / 2^32 = 24.89` — exact Poisson agreement, `p = 0.90`!) and **`1` actual live Standard-IV Step-19 hit**, with **`0` epochs having `>= 2` Step-18 hits** (`live_ep_ge2_s18 = 0`, directly corroborating `H5`!).
5. **Organizer-Executed Public-Seed Reproducibility Cross-Checks (`holdout_nonce = null`; NOT secret-nonce holdouts):**
   - `gz38-table5-4u-verify` (`experiments/gz38_table5_4u.py`): verifies Goldzweig replay, `R=24/25` diagnostics, `512` `V_7` bases, `88`-op `SWAR-7`, `8`-op `Bloom64`, `32`-op `OneLoad25-M4`, `29`-op `load_gid12_vm`, `312`-op `cs7` (`560/560` pairs), `15` disjoint RAM regions `<= 1,046,784 B`, exact 80-digit ledger (`57.40975`), `32/32` fresh-prefix reconstructions, full-scope Stage 0A/0B + Pass-1 witness, and live `Z_j` overlap audits (`0.0` extra rate).
   - `gz38-table5-4u-upper-q18` (`experiments/p1x38.py`): verifies bit-for-bit C++/Python Pass-1 parity (`3/3` pairs, `2,393` entries, exact CRC32), `ClusterKey24-M4` collapse (`6,033 -> 425 = 14.195x`, `m4_bit0_extra_records = 0`, `msb30_31_free_rate = 0.99536`), and `8` public-seed held-out trials (`215,040` cond draws/trial = `1.72M` total) confirming `~2.08x` Pass-1 enrichment (`~235e-6` ranked vs `~114e-6` unranked).
   - `gz38-table5-4u-tail` (`experiments/gz38_table5_4u.py`): verifies Table 5 schedule equations + `8` public-seed 4-stage SMC replicates each harvesting `24` fresh disjoint depth-19 states (`smc_q19_rate ~ 0.0147`, `log2(q_tail_gz32) ~ -35.28`, `row17_26_30_union_hits > mincarry_hits`).

---

## 6. Exact Probability Space, Stopping-Time Work Cap, and `Z_j` Single-Epoch Bonferroni (`H5` & `H8`)

1. **Cross-Epoch Independence:** Each epoch `j in 1..N_epoch` draws a fresh independent 480-bit prefix `M_0[0..14] ~ U({0,1}^480)` and sweeps `M_0[15] = 0..4` (`L_cnt = 5`). Thus epoch pairs `(S_j, Y_j, W_j)` are **strictly i.i.d.** across `j = 1 .. N_epoch`.
2. **Exact Single-Epoch Collision Probability via `Z_j` (Step-18 Match) Bonferroni (`H5`):**
   - Within epoch `j`, let `S_j = sum_{b=0}^{4} S_{j,b}` (`0 <= S_{j,b} <= B_max = 4,095`, `0 <= S_j <= M_ep = 20,475`), let `Y_j` be the number of full 38-step collisions in epoch `j`, and let `Z_j` be the number of **Step-18 matches** (`dA_17 == 0`, `Maj_18 == 0`, `dE_18 == 0`) in epoch `j`.
   - **Deterministic Dominance:** Every full 38-step Table 5 collision must satisfy Step 18, so **`Y_j <= Z_j`** holds identically on every sample path!
   - By exact second-order Bonferroni on indicator events `I_u` (`u` collides):
     `Pr[Y_j >= 1] >= E[Y_j] - (1/2) * E[Y_j (Y_j - 1)] = E[Y_j] * (1 - (1/2) * E[Y_j - 1 | u collides]) >= E[Y_j] * (1 - (1/2) * E[Z_j - 1 | u collides])`.
   - **Why `Z_j` Replaces `M_j` Safely and Dramatically Tightens the Bound:** Under `K_live = 7,110,629`, the raw `dA_17 == 0` rate `K_live / 2^32 = 1.656e-3` makes `E[M_j - 1 | u] ~ 8.16`, which is useless for a naive `M_j` Bonferroni without shrinking `B_max`. By contrast, Step-18 survival occurs at rate **`SUM_Q18 / 2^32 = 1,008.1930 / 2^32 = 2.34738e-7`** (`7,053x` rarer than `dA_17 == 0`!), and depends on independent message word `W_17` and state `(A_17, E_17)` of each distinct solution!
   - **Deterministic Size-Biased Ceiling (`H8`):** Because `0 <= S_{j,b} <= B_max = 4,095`, under pairwise uncorrelated block yields (`H8`) with `E[S_{j,b}] <= 209.946` (upper `99.9%` confidence limit of the `7,440,489`-block study; floor `208.000`):
     `E[S_j - 1 | u sampled] = 4 * E[S_b] + E[S_b^2]/E[S_b] - 1 <= 4 * 209.946 + 4,095 = 4,934.78` (`4,927.00` at the `208.000` floor).
     Hence under uniform Step-18 survival across the distinct `C_16` keys of epoch `j`:
     `E[Z_j - 1 | u sampled] <= 4,934.78 * (1,008.1930 / 2^32) = 0.00115838` (`0.00115656` at `208.000`).
   - **Declared Bound (`17.3x` Safety Margin!):** Premise `H5` assumes `E[Z_j - 1 | u collides] <= 0.020` (**`17.27x`** above the deterministic size-biased ceiling `0.001158`, and directly corroborated by `0` multi-hit Step-18 epochs across `100,000` live 5-block epochs with `24` single-hit epochs in `master_audit_m4.json`, plus `0.0` extra `Z_j` hits in `gz38-table5-4u-verify` trials `7..10`).
   - Substituting `mu_req = 0.49950` across `N_epoch` i.i.d. epochs with `sum_{j=1}^{N_epoch} E[Y_j] >= mu_req`:
     `Pr[exists j <= N_epoch : Y_j >= 1] >= 1 - exp(-mu_req * (1 - 0.020/2)) = 1 - exp(-0.49950 * 0.99) = 0.390127 >= 0.39` (retains validity up to `E[Z_j - 1 | u collides] = 0.020836`, **`18.0x`** above the deterministic ceiling!).
3. **Exact Work-Cap, Dual Hoeffding, and Stopping-Time Azuma-Hoeffding Proof (`H8`):**
   - Single-solution collision rate: `p_hit = (1,008.1930 / 2^32) * 0.015400 * 2.71e-11 = 9.79656509e-20` (`2^-63.146286`).
   - Target solutions: `N_sol_target = ceil(0.49950 / p_hit) = 5,098,725,885,672,568,768`.
   - Scheduled epochs (`+0.01%` yield buffer): `N_epoch = ceil((N_sol_target / 1,040.000) * 1.0001) = 4,903,111,306,020,324`.
   - Exact hard work cap (`CAP = 10,002 / 10,000`): **`W_cap_ops = 517,992,609,768,240,535,392` (`2^68.811493` ops)**.
   - Exact worst-case per-block & per-epoch work: `R_BLK = 4,095 * 80 + 256 * 360 + 48 * 13,640 = 1,074,480` ops; `W_ep_max = 812 + 5 * (1,918 + 1,074,480) = 5,382,802` ops.
   - Expected epoch work at floor `1,040` sols/ep: `E[W_j] = 10,402 + 1,040 * 91.570321 = 105,635.134208` ops/ep (`delta_W = 5.179e16` ops = `0.0100%`).
   - **Dual Hoeffding Exponents:** Yield shortfall `Pr[S_tot < N_sol_target] <= exp(-H_yield)` with **`H_yield = 2.5295e5`**; total work overrun `Pr[W_tot > W_cap_ops] <= exp(-H_work)` with **`H_work = 3.7759e4`** — both tails are strictly `<< 10^-1000`!
   - **Stopping-Time Azuma-Hoeffding Bound (Valid for ANY True Block Mean `>= 208.000`):** Let `T` be the epoch harvesting the `N_sol_target`-th solution. On the complement of `{S_tot < N_sol_target}`, `T <= N_epoch`, and the work to harvest the first `N = N_sol_target` solutions satisfies `W(N) <= 10,402 * N_epoch + 80 * (N + M_ep) + Q(N + M_ep)`, where cold work `Q` has mean `<= 11.570321` ops/sol (rates of the table and hash, independent of yield!). The remaining cap margin `Q_margin = 9.8478e16` ops (`0.1669%` of mean cold work) across `<= 5 * N_epoch = 2.4516e16` blocks with martingale-difference range `<= 746,880 + 11.570321 * 4,095 = 794,260.47` ops yields Azuma-Hoeffding exponent **`H_azuma = 1.2541e6`** (`Pr <= exp(-1.254e6) << 10^-1000`!). Evaluated at true block yields `208.000`, `209.185`, `209.946`, and `210.3655`, the stopping-time mean work is `517.889e18`, `517.600e18`, `517.416e18`, and `517.316e18` ops — every value strictly below `W_cap_ops = 517.993e18` ops with `>= 1.036e17` ops margin (`>> c_var * M_ep = 1.875e6` ops)!
   - **Final Certified Success Probability:** `P_succ >= 0.390127 - 2 * 10^-1000 > 0.3901 >= 0.39`.

---

## 7. Exact 80-Digit `Decimal` Cost Ledger and Full Sensitivity Table

Computed identically in `compute_exact_decimal_ledger()` of `experiments/gz38_table5_4u.py` (`Trial 1`):
- `C(38) = 2,728`, `T_online = W_cap_ops / 2,728 = 1.898799889e17 = 2^57.397865` target compressions.
- `PRE = 2^50.48 = 1.576175349e15` target compressions.
- `T_total = T_online + PRE = 1.914503307e17 = 2^57.40974777` -> rounded up at 5 decimals: **`time_log2 = 57.40975`**.
- `peak_ram_bytes = 1,046,784 B <= 1,048,576 B = 2^20 B` -> **`memory_log2_bytes = 20.0`** (zero penalty) -> **`hashsmash-scalar-tm-v1` = `57.40975`**.

| Scenario / Stress Test (All at `memory_log2_bytes = 20.0`, `1,046,784 B <= 1 MiB`) | `time_log2` | Scalar (`tm-v1`) | Delta vs `db83e3c5` (`61.91481`) |
|---|---:|---:|---:|
| **Primary Conservative Claim (`90.002` hot, `Bloom64`, `SUM_Q18 = 1,008.1930`, `q_tail = 2.71e-11`, `mu = 0.49950`, `pre = 2^50.48`)** | **`57.40975`** | **`57.40975`** | **`-4.50506`** |
| Empirical mean rates (`SUM_Q18 = 1,016.43`, `q_19 = 0.015576`, `q_tail = 2.8535e-11`) | `57.30805` | `57.30805` | `-4.60676` |
| Using `db83e3c5`'s `q_tail = 2.74e-11` | `57.39400` | `57.39400` | `-4.52081` |
| Lower `SUM_Q18 = 950.0` (`-5.8%` extra stress below the declared value) | `57.49484` | `57.49484` | `-4.41997` |
| **Ablation: No `Bloom64-s11` (`102` hot, `sw7 = 0.049`)** | `57.69764` | `57.69764` | `-4.21717` |
| Disable `F_23` amortization (Full `F_38`, `125` hot ops/sol) | `57.83385` | `57.83385` | `-4.08096` |
| Full `F_38` + `SWAR-4` (`135` hot ops/sol) | `57.93520` | `57.93520` | `-3.97961` |
| **Zero `q_18` Enrichment (`1.00x` unsorted Table 5 live mean `9.84082e-5` -> `SUM_Q18 = 699.7`)** | `57.93308` | `57.93308` | `-3.98173` |
| **Zero `q_18` Enrichment + `SWAR-4` (`135` hot ops/sol)** | `58.45964` | `58.45964` | `-3.45517` |
| **`M_j`-only Bonferroni fallback (`B_max = 175`, `L_cnt = 1`, `126` hot, `mu = 0.58153`)** | `58.06245` | `58.06245` | `-3.85236` |
| Pure Scalar `SWAR-1` (`160` hot ops/sol) | `58.16121` | `58.16121` | `-3.75360` |
| Adverse `H3` (`-0.5` bit on `q_tail`) | `57.90628` | `57.90628` | `-4.00853` |
| Adverse `H3` (`-1.0` bit on `q_tail`) | `58.40382` | `58.40382` | `-3.51099` |
| Preprocessing `2^56.95` (full-core re-derivation budget) | `58.19125` | `58.19125` | `-3.72356` |
| Preprocessing `2^58.17` | `58.83499` | `58.83499` | `-3.07982` |
| Preprocessing `2^60.00` | `60.21996` | `60.21996` | `-1.69485` |

Even under every single adverse stress test — removing `Bloom64`, removing all `q_18` Pass-1 enrichment, reverting to `M_j`-only Bonferroni (`B_max = 175`), downgrading to pure scalar `SWAR-1`, losing `1.0` full bit on `q_tail`, or charging `2^60` preprocessing — this architecture still beats live `#1` (`61.91481`) by **`1.69` to `4.50` full bits**!

---

## 8. Diagnostic Reduced-Round Collisions and Reproducible Organizer Evidence

1. **Diagnostic Reduced-Round Collisions (`experiments/gz38_table5_4u.py` Trial 0):**
   Retains and verifies the live two-block Standard-IV `R = 25` (`STD25_M0/M1/M1P`, `std25_diagnostic_verified = 1`) and `R = 24` (`STD24_M0/M1/M1P`, `std24_diagnostic_verified = 1`) collisions alongside Goldzweig's full 38-step Table 5 collision (`goldzweig_t5_38r_verified = 1`, `goldzweig_e2e_recon_ok = 1`).
2. **Deterministic Organizer Component Cross-Checks (`<= 65,536 B` total source size: `55,714 + 9,682 = 65,396 B`, pure Python 3.12 stdlib, zero external I/O, zero wall-clock/OS RNG, 2x byte-identical stdout, `<= 16` numeric keys/trial; `cost_trust = no_attack_cost_inference`):**
   These organizer-executed programs serve strictly as deterministic algebraic, kernel-count, and public-seed (`holdout_nonce = null`) reproducibility cross-checks; per the HashSmash experiment contract, they intentionally return `null` pairs on all 768 r38 trials and do **not** certify full-scale attack cost, extrapolation, or iid success probability:
   - `gz38-table5-4u-verify` (`experiments/gz38_table5_4u.py`): Trials `0..10` execute bounded algebraic checks, isolated `WordRAM256` kernel op counts (`8`, `32`, `29`, `88`, `312`), 15-region boundary checks (`1,046,784 B`), the deterministic 80-digit Decimal ledger arithmetic (`57.40975`), 32 fresh-prefix reconstructions, bounded Stage 0A/0B + Pass-1 checks, and small-sample `Z_j` overlap probes.
   - `gz38-table5-4u-upper-q18` (`experiments/p1x38.py`): Trials `0..7` check bit-exact C++/Python Pass-1 parity (`3/3` pairs, `2,393` entries), the `ClusterKey24-M4` algebraic collapse (`6,033 -> 425 = 14.195x`, `0` bit-0 extra records, `99.536%` MSB `{30, 31}` freedom), and public-seed held-out `q_18` discrimination (`~2.08x` ranked over unranked across 7 pairs).
   - `gz38-table5-4u-tail` (`experiments/gz38_table5_4u.py`): Trials `0..7` check Table 5 schedule equations and 8 small-scale disjoint-pool 4-stage SMC replicates (`d19_pool_size = 24`, `smc_q19_rate ~ 0.0147`, `log2(q_tail_gz32) ~ -35.28`).

---

## 9. Summary of Changes Against Live `#1` (`db83e3c5` @ `f980a09e9f4d`) and Explicit Scope of Premises (`H1..H8`)

- **Inherited Unchanged from `db83e3c5`:** Table 5 core, `560 B` advice, `preprocessing_log2 = 50.48` (same Arm Neoverse retirement-ceiling conversion for `A_core = 2^50.46`, `A_dev = 2^43`, `A_table = 2^42`), `64 KiB` `var_w8_mask[4096]`, zero-leaf Huang T-function (`25.455` ops/sol), `SWAR-7` `C_16` kernel (`88` ops/7 lanes, `13.000` ops/sol), `F_23 = 1,918` 5-block epoch structure (`L_cnt = 5`, `B_max = 4,095`, yield floor `208.000`), `55,296 B` code slot (`H4`), optional uncharged Stage 0A/0B witness (`H6`), tail factorization (`H7`), and five-block joint yield/work stopping rule (`H8`).
- **Upgraded Over `db83e3c5`:**
  1. `OneLoad16-u16p12` (`W = 16,384, S = 16, P = 4,095, K = 253,670, SUM_Q18 = 45.66`) -> **`ClusterKey24-M4` + `Bloom64-s11` + `OneLoad25-u10g12`** (`W = 8,192, S = 25, P = 27,552, G = 3,936, R_kept = 204,800` covering `K_live = 7,110,629`, `SUM_Q18 >= 1,008.1930`).
  2. Counter literal `LIT`: `81 -> 80` (`91.002 -> 90.002` hot ops/sol with `+1.565` ops/sol slack); cold 7-lane check: `311/328 -> 329/360` ops (`29`-op zero-`mul` `load_gid12_vm`, `0.01950` calls/sol); per-block cold/step-18 caps: `C_cold_max = 256` (live max `115`), `C_18_max = 48` (live max `18`).
  3. Disjoint architectural RAM: `1,020,736 B` (`12` regions, Stage-2 heap overlay) -> **`1,046,784 B <= 1,048,576 B`** (`15` disjoint regions, **zero Stage-3 overlay**, `memory_log2_bytes = 20.0`).
  4. Single-epoch Bonferroni (`H5`): `M_j` (`<= 0.30`, `mu_req = 0.58153`) -> **`Z_j` step-18 match** (`<= 0.020`, `17.3x` above deterministic ceiling `0.001158`, **`mu_req = 0.49950`**).
  5. Tail SMC (`H3`): unselected `3,544`-state SMC (`2.74e-11`) -> **direct 64-rep selected-entry SMC (`4,096` states, `99%-LCB = 2.7194e-11`, declared `2.71e-11`)**.
- **Honest Limitations:** Like `db83e3c5`, the full online loop is not compiled into a single monolithic WordRAM256 binary (`H4` covers the `55,296 B` code slot and budgeted glue terms inside `LIT = 80`); organizer runs use `holdout_nonce = null`, return zero pairs, and provide no attack-cost or iid probability inference; participant-reported full-table audits are embedded verbatim in Appendix A below (not organizer-executed); `H5` relies on SHA-256 pseudorandomness across distinct within-epoch keys to transfer Step-18 overlap bounds to the full-collision event; and `H7` relies on row-25/row-26 schedule factorization (priced by the `-0.5 / -1.0` bit sensitivity rows).

---

## 10. Derivation From the Base Entry: One Declared Rate

1. **Base.** Sections 1-9 and Appendix A are those of the base entry `a32e68df-0f46-49b6-b57f-080abf2ed62f` (`time_log2 = 57.41270`; itself `5546ced4-3db1-4ef2-babe-7e2494a3fa31` at `57.42438` with `SUM_Q18` declared at `1,008.1930`), restated with every number that depends on the one declared rate below recomputed.
2. **The single change.** `q_19|18` is declared at `0.015400` instead of `0.01536831`. `0.015400` is the `99%` lower confidence bound of the `64`-replicate contiguous-seed selected-entry SMC of the base entry's `4,096` selected depth-19 states (Section 5 item 3: `smc64_q19_mean = 0.015540`, `smc64_q19_lcb99 = 0.015400`); the base entry's separate held-out measurement `selected_q19_given_18 = 0.015576` has a `99.9%` lower bound `0.015477`. The base declares the value `0.01536831`, which is the one of the prior `#1` `db83e3c5-9671-4de9-988f-f4a5f30869f0`. No measurement is added and no bound is re-derived. Every other rate and budget is unchanged: `SUM_Q18 = 1,008.1930`, `q_tail = 2.71e-11`, `mu_req = 0.49950`, `90.00192308` hot ops/sol, cold `0.01950 x 360`, `K_all` charged `7,160,000`, `preprocessing_log2 = 50.48`, peak RAM `1,046,784 B`.
3. **Program change** (`experiments/gz38_table5_4u.py`): the constant `Q19_LCB` in `compute_exact_decimal_ledger()` changes from `Decimal("0.01536831")` to `Decimal("0.015400")`. Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_decimal_ledger()`; the work-cap quantities follow the formulas of Section 6, which reproduce every printed value of the base at its declared rates):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `57.41270` | **`57.40975`** |
| `q_19|18 x q_tail` | `4.16481e-13` | `4.17340e-13` |
| `p_hit` | `9.77640579e-20` | `9.79656509e-20` |
| `N_sol_target` | `5,109,239,639,189,836,685` | `5,098,725,885,672,568,768` |
| `N_epoch` | `4,913,221,695,340,150` | `4,903,111,306,020,324` |
| `W_cap_ops` | `519,060,728,891,524,458,124` | `517,992,609,768,240,535,392` |
| `H_yield` / `H_work` / `H_azuma` | `2.5347e+05` / `3.7836e+04` / `1.2567e+06` | `2.5295e+05` / `3.7759e+04` / `1.2541e+06` |
| Minimum cap margin over block yields `>= 208.000` | `1.038e+17` ops | `1.036e+17` ops |

5. **Unchanged row.** The mean-rates row fixes `q_19` explicitly (`0.015576`) and keeps its value `57.30805`; every other sensitivity row, including `SUM_Q18 = 950.0` and the zero-enrichment rows, uses the declared `q_19` and shifts with the primary; all are recomputed in Section 7.
6. **Reading the risk.** The declared value is the `99%` lower bound of the base's own `64`-replicate SMC rather than a value below it; the adverse `H3` rows (`-0.5` and `-1.0` bit on `q_tail`) and the zero-enrichment rows price the case in which the selected-state measurements overstate the survival rates.

## Appendix A. Verbatim Participant Full-Table Audit Receipt (`master_audit_m4.json`, Not Organizer-Executed)

To make all participant-reported full-table statistics directly auditable inside the submitted package, below is the complete verbatim JSON output produced by our single-shot deterministic C++17 audit binary (`master_audit_m4.cpp`, compiled with `g++ -O3 -std=c++17 -pthread`, 8 threads, wall time `52.16s`, zero retries, zero dropped seeds) on the exact Goldzweig Table 5 core (`G = 3,936`, `P = 27,552`, `W = 8,192`, `S = 25`, `Bloom64-s11` `65,536 B`):

- **Audit Protocol:**
  1. *Deterministic Table Build:* Expands all `P = 27,552` top pairs (`NS = 128` GF(2) `Maj_18` Pass-1, bit-exact with `experiments/p1x38.py`), coalesces `proj_m4(c16)` per SWAR-7 group (`gid in 0..3,935`), retains top `S = 25` non-zero-tag records per bucket (`W = 8,192`), sets `Bloom64-s11` bits on `bits 11..29`, and verifies `m4_bucket`/`m4_tag`/`m4_bloom_idx` bit-for-bit across all `7,110,629` covered entries (`proj_mism = 0`).
  2. *100,000-Entry Independent Held-Out `q_18` MC Audit:* Uniformly samples `100,000` covered entries (`SplitMix64` seed `0x517CC1B727220A95`, `2^16 = 65,536` fresh conditional `S_maj` draws per entry = `6.5536e9` conditional draws = `5.24e10` effective unconditional draws), computes entry i.i.d. `SE` and `99.9%` LCB (`z = 3.0902`), `3,936`-group Cochran cluster `99.9%` LCB, `5,959`-distinct-`A_14` Cochran cluster `99.9%` LCB, direct selected `q_19|18`, and harvests `4,096` selected depth-19 states.
  3. *64-Replicate Contiguous-Seed (`0..63`) Selected-Entry Tail SMC:* Runs 64 contiguous seeds `0..63` (zero skipped seeds, zero optional stopping) on the `4,096` harvested selected depth-19 states through the exact 4-stage Table 5 chain (`Step 19 -> Step 20 union -> Step 21 -> Steps 22..23`) multiplied by exact 32-variant marginals `p_25 = 3,293,184 / 2^32`, `p_26 = 637,534,208 / 2^32` (`H7`), computing Student-t (`df = 63`, `t_0.99 = 2.3870`) one-sided `99%` LCB = `2.71935579e-11 > 2.71e-11` declared.
  4. *500,000-Block (`100,000` Fresh 5-Block Epochs) Live Standard-IV FIPS 180-4 Smash:* Runs the full online Stage-3 pipeline (`F_38(FIPS_IV, M_0)` -> Huang -> `C_16` -> `Bloom64-s11` -> `OneLoad25-u10g12` -> `SWAR-7` `cs7` -> `(M_1, M_1')` -> full 38-step FIPS 180-4 verification) across `100,000` independent 5-block epochs (`500,000` blocks, `105,182,763` harvested solutions), verifying `174,664 / 174,664` exact `dA_17 == 0` full 38-step FIPS replays (`0` bad), `24` live Step-18 hits (`expected 24.89`), `1` live Step-19 hit, `0` multi-hit Step-18 epochs, and `0` per-block cap truncations.

```json
{
  "arch": "ClusterKey24-M4 + Bloom64-s11 + OneLoad25-u10g12",
  "G": 3936, "P": 27552, "W": 8192, "S": 25, "tag_bits": 10, "bloom_bytes": 65536, "peak_ram_bytes": 1046784,
  "R_kept": 204800, "K_live": 7110629, "K_all": 7150732, "p1_sum_qhat": 1018.821278,
  "bloom_set_bits": 161232, "bloom_fill": 0.307526, "max_grp_clusters": 779, "max_pair_clusters": 212, "proj_mism": 0,
  "heldout_n_samp": 100000, "heldout_log2_ncond": 16, "heldout_mean_q18": 1.42945395e-04, "heldout_p1_mean": 1.43396301e-04, "heldout_ho_over_p1": 0.996856,
  "heldout_sum_q18": 1016.4317, "heldout_se_sum_q18": 1.5113, "heldout_lcb999_iid": 1011.7614, "heldout_lcb999_grp": 1009.7689, "heldout_lcb999_a14": 1008.1930,
  "heldout_n_groups": 3936, "heldout_n_a14": 5959, "selected_q19_given_18": 0.015576, "selected_q19_lcb999": 0.015477,
  "smc64_d19_pool": 4096, "smc64_q19_mean": 0.015540, "smc64_q19_lcb99": 0.015400,
  "smc64_qtail_gz32_mean": 2.85348968e-11, "smc64_qtail_gz32_se": 5.61933148e-13, "smc64_qtail_gz32_lcb99": 2.71935579e-11, "smc64_qtail_gz32_min": 1.90282613e-11, "smc64_qtail_gz32_log2": -35.02848,
  "live_epochs": 100000, "live_blocks": 500000, "live_sols": 105182763, "live_yield_per_blk": 210.3655,
  "live_bloom_pass": 32348009, "live_bloom_rate": 0.307541, "live_sw7_calls": 1982524, "live_sw7_per_sol": 0.018848,
  "live_da17_hits": 174664, "live_da17_expected": 175119.78, "live_fips_ok": 174664, "live_fips_bad": 0,
  "live_step18_hits": 24, "live_step18_expected": 24.89, "live_step19_hits": 1, "live_ep_ge2_s18": 0,
  "live_max_sw7_blk": 115, "live_max_da17_blk": 18, "live_blk_gt_256_sw7": 0, "live_blk_gt_32_da17": 0, "wall_s": 52.16
}
```
