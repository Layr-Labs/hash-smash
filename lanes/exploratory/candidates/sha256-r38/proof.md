# Zero-Proxy 38-Step SHA-256 Standard-IV Collision Attack (`time_log2 = 62.67929`, `memory_log2_bytes = 20.1293`, Scalar Projection `62.80859`)

**Target Profile:** `sha256-r38-prefix-v1` (`sha256-r38-exploratory`, `collision-frontier-v5`, `C(38) = 2,728` primitive `WordRAM256` ops/compression, `hashsmash-scalar-tm-v1`).
**Headline Claim (`submission_state: "ready"`, Zero Proxy):**
- **Raw Total Time (`collision-frontier-v5` primary score metric):** `time_log2 = 62.67929` target compressions (strict ceiling of `62.67928641`).
- **Peak Architectural RAM:** `memory_log2_bytes = 20.1293` (`1,146,880 B = 1,120 KiB = 1.094 MiB`, strict ceiling of `log2(1,146,880) = 20.129283`, paying `+0.1293` memory bits for `131,072 B = 128 KiB` of exact disjoint byte-mapped headroom including `64 KiB` compiled code and `14,080 B` unallocated safety slack across ALL phases 0–3).
- **Preprocessing & Advice:** `preprocessing_log2 = 58.17` target compressions (explicit three-term allowance `A_core + A_dev + A_table = 2^58 + 2^55 + 2^42 = 2^58.169945 <= 2^58.17`, declared in `H6`), `nonuniform_advice_log2_bytes = 10` (`560 B <= 1,024 B = 2^10 B`, itemized in Section 2).
- **Success Probability:** `success_probability = 0.39` (`mu_req = 0.65` -> `P_succ >= 1 - exp(-0.65 * 0.85) = 0.42449 >= 0.39` via exact cross-epoch independence over `2^57.55` i.i.d. 4-block epochs, exact size-biased single-epoch Bonferroni on observable `dA_17 == 0` matches `M_j` with deterministic `B_max`-cap worst-case `<= 0.2753 < 0.30` and survival up to `0.4791`, and dual Hoeffding work-cap bounds under declared heuristics `H1`–`H6`).
- **Original-Challenge Scalar Projection (`hashsmash-scalar-tm-v1`, `time_log2 + max(0, memory_log2_bytes - 20)`):** **`62.80859`** (shown alongside published prior-work reference points in Section 7; the organizer frontier itself is nominal-reference-only).

---

## 1. Attribution, Exact Target, and Architectural Summary

This construction directly integrates and measures all upgrades on Omer Goldzweig's exact published Table 5 core from `ePrint 2026/2913` (*A Collision for 38-Step SHA-256*, November 2026), with zero proxy-core substitution and conservative rate, operation, and RAM budgets:
1. **Omer Goldzweig (`ePrint 2026/2913`; Yukon filings `469d6026`/`96a11858`/`454722a0`):** Fixed 11-word middle core `A[3..13], A'[3..13], E[7..13], E'[7..13]` on `active_w = [7, 8, 10, 15, 23, 24]` with `(w, d, a) = (0x31de0240, 0x00028000, 0xf8010000)` and `32` top variants (`16` Tier-1 `tau = 0x6001fb3f` + `16` Tier-2 `tau = 0x6002033f`). We bundle the exact Table 5 core and replay Goldzweig's published 38-step Standard-IV collision (`5b61bad3...12d0d63f`) in `experiments/gz38_table5_4u.py`.
2. **Junhong Huang (`ePrint 2026/2991`):** On-the-fly `(A_0, E_4, E_5)` re-solving per Block-0 chaining value `CV_1 = F_38(FIPS_IV, M_0)`, replacing Goldzweig's `75.5 MB` lower table with a `64 KiB` hot `(variant, W_8)` filter + zero-leaf 256-wide bit-sliced T-function solver.
3. **Prior Published Yukon Methodology:** Builds on two-block Standard-IV `sha256-r38` work-cap framing (`2d1c4fc2`), counted 7-lane guarded `WordRAM256` SWAR (`6a3c483e`), explicit register/headroom accounting (`34a82c5b`), and bounded `load256_checked`/`store256_checked` verification discipline (`5af40bb1`, `4658e1a5`).
4. **Target (`sha256-r38-prefix-v1`):** Evaluates FIPS 180-4 SHA-256 truncated to steps `0..37` on every 512-bit block starting once from `FIPS_IV = (0x6a09e667, ..., 0x5be0cd19)` with feed-forward and standard 3rd-block FIPS 180-4 padding (`M_0 || M_1 || pad` vs `M_0 || M_1' || pad`, `bitlen = 1024`), emitting two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` (`M_1 != M_1'`) with identical 8-word digests.

---

## 2. Exact Table 5 Core, Byte-Level Advice Inventory (`560 B <= 2^10 B`), and Exploratory Preprocessing Allowance (`preprocessing_log2 = 58.17`)

### 2.1 Fixed Table 5 Constants and Exact 32-Variant Formula
All constants below are hardcoded as nonuniform advice and independently verified in `experiments/gz38_table5_4u.py`:
- `A[3..13]  = (3baa4a73, ef43ece6, ac72c958, b1b7ffd2, 3d429e3b, 93dbdd23, 88f2acf8, 959ea855, 9871db5e, 6a30e20f, dad82f20)`
- `A'[3..13] = (3baa4a73, ef43ece6, ac72c958, b1b7ffd2, 6f20a07b, e33142fb, 2aa7318e, d935a3b4, 9991eb9f, 63b1f047, d2793d21)`
- `E[7..13]  = (3e71c24f, 90bb4940, 20f2af44, 1e38fd64, e66f7c72, a994479e, c21a9d0d)`
- `E'[7..13] = (704fc48f, caaf89e0, c9cf7133, 85ade09b, 2017f638, aff6c796, 86580f08)`
- `W[11..13] = (747559fc, 990a7af6, 9dd8e59f)` (identical in `M_1` and `M_1'`).
- Message differences on `active_w = [7, 8, 10, 15, 23, 24]`: `(w, -4, d, +4, -a, -4) = (0x31de0240, -4, 0x00028000, +4, 0x07ff0000, -4)`.
- **32 Top Table 5 Variants (`v in 0..31`, indexed by `(tier, hi, j)` for `tier in {0,1}`, `hi in {0,1}`, `j in {0..7}`):**
  - `E_6(v)  = (0x19ccdf02 + j + (hi << 31) + (tier << 13)) mod 2^32`
  - `A_2(v)  = (0xc2745b13 + j + (hi << 31) + (tier << 13)) mod 2^32`
  - `W_10(v) = (0x8e7ed88f - j + (hi << 31) - (tier << 13)) mod 2^32`
  - `E_5` fixed bits on `F7_MASK = E_7 ^ E'_7 = 0x4e3e06c0` (13 fixed bits, 19 free bits): `(E_5 & F7_MASK) == 0x04260400` for all 32 variants.
  - `tier = 0` (16 Tier-1 variants): `tau = 0x6001fb3f` (`3,309,568` `W_23` solutions, `2^-10.34179`).
  - `tier = 1` (16 Tier-2 variants, including Goldzweig's collision variant `v = 31`: `E_6 = 0x99ccff09, A_2 = 0x42747b1a, W_10 = 0x0e7eb888`): `tau = 0x6002033f` (`3,276,800` `W_23` solutions, `2^-10.35614`).
- **Row 22 (`V_7` exact 14-dim affine subspace):** `s0(W_7 + w) - s0(W_7) == -4` has exactly `|V_7| = 16,384` solutions: `(W_7 & 0x3e661ec0) == 0x06440e40` plus 3 parities `b20^b5 = 1, b23^b8 = 0, b24^b13 = 0` (`512` bases x `32` low-5-bit values, verified `512/512` with `0` FP in `gz38_table5_4u.py`).
- **Row 23 (`cnt8 = 4`):** `s0(W_8 - 4) - s0(W_8) == -a - w` has exactly `4` solutions: `W_8 in {0x16185001, 0x161a5001, 0x161c5001, 0x161e5001}`.

### 2.2 Byte-Level Nonuniform Advice Inventory (`560 B <= 1,024 B = 2^10 B`)
| Advice Item | Representation | Exact Bytes |
|---|---|---:|
| `A[3..13]` and `A'[3..13]` | `22` x `u32` (4 words shared at `3..6`, counted unshared) | `88 B` |
| `E[7..13]` and `E'[7..13]` | `14` x `u32` | `56 B` |
| `W[11..13]` + diffs `(w, d, a)` | `6` x `u32` | `24 B` |
| `32` Table 5 variants `(E_6, A_2, W_10)` | `32 x 3` x `u32` (even uncompressed; formula is `12 B`) | `384 B` |
| Deterministic Stage-2 Pass-1 SplitMix64 Seed | Literal `P1_SEED_CONST = 0x13572468AAAA5555` (`1 x u64`) | `8 B` |
| **Total Nonuniform Advice** | **Strictly `<= 1,024 B = 2^10 B` (`nonuniform_advice_log2_bytes = 10`)** | **`560 B`** |

*(Note: `var_w8_mask[4096]` and `OneLoad16-u16p12` are NOT nonuniform advice; both are 100% deterministically computed with ZERO random coins from the `560 B` advice inside the budgeted preprocessing phase and counted in peak architectural RAM `1,146,880 B`.)*

### 2.3 Exploratory Preprocessing Allowance (`preprocessing_log2 = 58.17`, Declared in `H6`)
Total preprocessing is decomposed into three explicit allowances summing to `A_core + A_dev + A_table = 2^58 + 2^55 + 2^42 = 324,263,571,217,186,816 = 2^58.169945 <= 2^58.17`, and the ledger strictly charges `T_pre = 2^58.17 = 324,276,030,234,530,359` target compressions (`8.846e20` `WordRAM256` primitive ops):
- **1. Deterministic Stage 1 + Stage 2 Table Build (`A_table = 2^42.0` — Exact Abstract-Machine Bound, Zero vCPU-h Heuristic):**
  - Every operation of our deterministic Stage 1 (`var_w8_mask[4096]`) and Stage 2 (`build_oneload16_streaming`, zero random coins via fixed `SplitMix64` seed `0x13572468AAAA5555`) is counted directly in the `WordRAM256` model (`0 mul`, `0 ctz`) and cross-checked live in `gz38-table5-4u-verify` trial `6`:
    - Stage 1 (`var_w8_mask`): `128` `(variant, W_8)` pairs x `2^19` `E_5` values x `<= 64` ops + `2,048 * 4` store ops `<= 4.295e9` ops (`<= 2^20.58` target compressions).
    - Stage 2 enumeration (`dfs_a14`, `dfs_a15`, `scan_kpi_gf2`): `2.53e7` valid Table 5 pairs x (`<= 100` DFS bit-steps x `15` ops + `<= 4,096` GF(2)/kernel ops = `5,596` ops/pair) `<= 1.416e11` ops (`<= 2^25.63` compressions).
    - Stage 2 Pass-1 deterministic MC scoring: `2.345e6` live pairs x `258` live entries x `n_cond_p1 = 4,096 (= 2^12)` conditional `S_maj` SplitMix64 draws via the exact `pmaj = 1/8` `maj`-bijection (identical to `32,768 = 2^15` effective unconditional draws, matching Section 3.2 and `build_oneload16_streaming` exactly!) `= 2.478e12` draws. In `gz38-table5-4u-verify` trial `6`, the exact zero-`mul` `WordRAM256` Pass-1 draw kernel (implementing both 64-bit `SplitMix64` constant multiplies via shift-and-add + `maj` bijection + Step-17/18 `S1`/`ch` check) is executed across `64` draws with `0` mismatches at **`188` exact zero-`mul` `WordRAM256` ops/draw**, giving `2.478e12 * 188 = 4.659e14` ops = **`2^37.3138` target compressions** (even if charged at `1.0` full compression/draw, `2^41.18 < 2^42.0`).
    - Stage 2 min-heap (`4,095` pairs) + descending-band `OneLoad16` insertion (`319,410` entries): `<= 10^9` ops (`<= 2^18.5` compressions).
    - **Total Stage 1 + Stage 2 abstract-machine bound:** **`2^37.31` target compressions** (**`25.7x` headroom** below `A_table = 2^42.0`; independently corroborated by our `56.8` vCPU-h Rust scaling from `0.0449` vCPU-h per 20,000 pairs).
- **2. Bounded-Memory Table 5 Core Search (`A_core = 2^58.0`, Stage 0 Static Peak `<= 524,288 B = 512 KiB << 1,146,880 B`):**
  - *All-Phases `<= 1,146,880 B` Sequential Stage 0 Solver (Section 3.0 & Section 4.1, Zero Memory Exemptions):* Following the fixed-buffer bounded-memory preprocessing architecture of prior settled `<= 1 MiB` submissions (`34a82c5b`, `4658e1a5`), Stage 0 constructs the `560 B` Table 5 core and 32 variants sequentially inside `[0 .. 524,288)` (`512 KiB << 1,146,880 B`) BEFORE Stage 1–2 overwrite `[0 .. 1,015,808)`: (i) **Stage 0A** runs a fixed-buffer CDCL SAT solver with modular-addition carry propagation over steps `11..20` (`< 1,500` Boolean variables `<= MAX_VARS = 4,096`) in static buffers with zero dynamic allocation (`128 KiB` variable/watch/clause arena + `128 KiB` decision trail & carry state + `128 KiB` `4,096`-slot FIFO learned-clause nogood ring evicting oldest clauses cleanly = `384 KiB`), and (ii) **Stage 0B** runs the exact 8-level LSB-first bit-serial T-function DFS over `E_12, ..., E_5` (`256` stack frames x `16 B = 4 KiB` stack + `1 KiB` output buffer), enforcing hard operation cap `A_core = 2^58` target compressions. Total Stage 0 static peak RAM (including `64 KiB` working/code/register file) is **`<= 524,288 B = 512 KiB << 1,146,880 B`**.
  - *Published Time Provenance (`ePrint 2026/2913` Section 6.1, pp. 8–9; Yukon `469d6026`/`96a11858`/`454722a0`):* Goldzweig's historical 3-stage core search (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator -> 8-level scalar bit-serial T-function DFS over `E_12..E_5`, producing the `560 B` core + 32 variants) took `52,300` cloud Arm vCPU-hours (`1.8828e8 = 2^27.49` vCPU-seconds, ~US$290). *(Note: Goldzweig's `955 MiB` figure in Yukon `96a11858` and `7.4 GB` in `ePrint 2026/2913` measured his **online lookup tables**—`75.5 MB` lower table + `5.44 GB` upper hash table—which our Huang + `OneLoad16-u16p12` engine replaces with `1,146,880 B`, NOT the SAT/DFS core search.)*
  - *Documented Arm Server Microarchitectural Ceilings:* Published Arm Neoverse architectural dispatch/retirement limits for cloud Arm64 vCPUs are `<= 2.6 GHz` and `<= 8` instructions/cycle (`2 x 256-bit` SVE pipes) on Arm Neoverse V1 / AWS Graviton3, `<= 2.8 GHz` and `<= 8` instructions/cycle (`4 x 128-bit` pipes) on Arm Neoverse V2 / AWS Graviton4, and `<= 3.0 GHz`, `4`- to `5`-wide commit on Neoverse N1/N2 (Arm Neoverse V1/V2 Software Optimization Guides; AWS Graviton3/4 specs). Even if every clock cycle of all `1.8828e8` vCPU-seconds retired the architectural maximum `2.8 GHz x 8 = 2.24e10` instructions/vCPU-s AND every retired instruction were charged as a full `256-bit` `WordRAM256` primitive op (strictly dominating scalar `CaDiCaL` CDCL + bit-serial DFS), total work is `<= 4.217e18` ops `= 4.217e18 / 2,728 = 1.546e15 =` **`2^50.46` target compressions** (**`186.4x` / `+7.54` bits below `A_core = 2^58.0`**). Even under a `5 GHz x 16`-wide physical core ceiling (`8.0e10` ops/vCPU-s), work is `<= 2^52.29` compressions (`52.2x` headroom), and even under settled `HEAD` (`08e2e0d3`)'s ultra-conservative `2^30` compressions/vCPU-s benchmark ceiling (`> 16x` above Armv8-Crypto `SHA256H` hardware SHA-256), `2^27.49 * 2^30 = 2^57.49 < 2^58.0 = A_core` (`1.43x` headroom).
  - *Organizer-Executed Stage 0A Fixed-Buffer CDCL + FIFO-Ring Eviction & Stage 0B Core Witness (`gz38-table5-4u-verify` trial `6`):* Directly implements and executes **BOTH** halves of Stage 0 inside checked `WordRAM256`: (a) **Stage 0A executable fixed-buffer CDCL + FIFO nogood-ring solver (`s0a_cdcl`)** on a reduced-freedom 16-bit Table 5 `A_13 + A_12` modular-addition carry-propagator CNF (`32` vars, `149` clauses) backed by `WordRAM256.store256_checked` inside `[262,144 .. 393,216)`, verifying hard operation-cap halting (`op_cap = 50 -> stage0a_cap_ok = 1`) AND executing a real FIFO-eviction stress test (`ring_cap = 4` slots -> **`46` real CDCL conflicts, `42` real FIFO clause evictions, converging to exact Table 5 `A_13 & 0xFFFF = 0x2F20` -> `stage0a_cdcl_solved = 1`**); and (b) **Stage 0B** algebraically verifying all `32/32` variants' Step-9/10/Row-25 equations (`core_32var_eq_ok = 1`), running reduced-freedom Level-7 `E_6` bit-serial DFS reconstructing all `32/32` variants (`core_e6_all32_recovered = 1`), and checking all Stage 0 writes/variant emission strictly inside `[0 .. 524,288)` (`stage0_static_peak_bytes = 524,288 <= 1,146,880`, `stage0_checked_ram_ok = 1`).
  - *Explicit Exploratory Disclosure:* Because full blind Stage 0 convergence in `<= 512 KiB` static RAM (using the `4,096`-slot FIFO nogood ring instead of an unbounded solver heap) is not executed end-to-end at full `2^58` scale, `H6` explicitly declares the exploratory premise that our bounded-memory Stage 0 solver (`<= 512 KiB` RAM) succeeds within `A_core = 2^58` compressions and emits a Table 5-equivalent `560 B` core + 32 variants preserving our downstream yield, `q_18`, and tail regime.
- **3. Bounded-Memory Development & Calibration Allowance (`A_dev = 2^55.0`, Peak `<= 1,146,880 B`):** Covers all sequential diagnostic/SMC calibrations (`< 200` vCPU-h `<= 2^42.5` at Neoverse ceiling, `> 5,800x` headroom; per-pair `K(pi)` scratch `<= 32 KiB` and `3,544`-state SMC particle pool `= 113 KiB << 1,146,880 B`). Thus **`memory_log2_bytes = 20.1293` (`1,146,880 B`) strictly bounds peak architectural RAM across ALL phases (Stage 0, Stage 1, Stage 2, Stage 3, and calibration) with ZERO memory exemptions**.
- **Preprocessing Sensitivity (Table in Section 7):** Under the historical `2^56.95` envelope, raw `time_log2 = 62.64268` (scalar `62.77198`); even if total preprocessing were `3.55x` larger (`2^60.00`), raw `time_log2 = 62.83272` (scalar `62.96202`); and at `14.2x` larger (`2^62.00`), `time_log2 = 63.33973` (scalar `63.46903`).

---

## 3. Complete End-to-End Algorithm Specification (All Phases: Stages 0, 1, 2, and 3)

Every phase below operates sequentially and exclusively inside the architectural RAM layout of Section 4 (`<= 1,146,880 B`, zero dynamic allocation, zero memory exemptions) using aligned checked `load256_checked` / `store256_checked` operations (`0 mul`, `0 ctz`). A **bounded Python functional reference implementation** mirroring Stages 0–3 (`verify_preprocessing_witness` executing both Stage 0A fixed-buffer CDCL/FIFO-ring solver and Stage 0B Level-7 DFS inside checked `WordRAM256`, `store_var_w8_mask_for_h0`, `dynamic_dfs_a14`, `dynamic_dfs_a15`, `scan_kpi_gf2`, `build_oneload16_streaming`, `solve_huang_variant`, `reconstruct_m1_pair`, and `run_full_attack_bounded`) is shipped inside `experiments/gz38_table5_4u.py` and exercised in bounded mode inside the 20-second organizer sandbox; full-scale execution over `2^62.7` compressions and compiled `WordRAM256` code layout are architectural specifications rather than executed Python runs.

### 3.0 Stage 0: Fixed-Buffer Bounded-Memory Core Search (`<= 524,288 B = 512 KiB << 1,146,880 B`)
```text
STAGE_0_BOUNDED_MEMORY_CORE_SEARCH():
  # Static arena strictly inside [0 .. 524,288) (512 KiB << 1,146,880 B); zero dynamic allocation.
  #   [0 .. 131,072)       : Static variable/watch/clause arena (MAX_VARS = 4,096; steps 11..20 use < 1,500 vars)
  #   [131,072 .. 262,144) : Static CDCL decision trail + modular-addition carry propagator state (128 KiB)
  #   [262,144 .. 393,216) : Static 4,096-slot FIFO learned-clause nogood ring (evicts oldest on wrap; 128 KiB)
  #   [393,216 .. 397,312) : 8-level x 32-bit T-function DFS stack (256 frames x 16 B = 4 KiB)
  #   [397,312 .. 524,288) : Core/variant candidate buffer (1 KiB) + code/regs/working scratch (<= 64 KiB)
  W_pre_ops = 0;  A_core_ops = 2^58 * 2,728
  While W_pre_ops < A_core_ops:
    Stage 0A: Generate/complete signed differential skeleton for steps 11..20 (active_w = [7,8,10,15,23,24])
      using fixed-buffer CDCL + modular-addition carry propagator in [0 .. 393,216) (FIFO nogood eviction
      prevents heap growth; hard op cap enforces W_pre_ops <= A_core_ops).
    Stage 0B: For each completed late core (A[11..13], E[11..13], W[11..13]), run exact 8-level LSB-first
      bit-serial T-function DFS over E_12, E_11, ..., E_5 inside the 4 KiB DFS stack [393,216 .. 397,312):
        - Level 7 solves E_6 via Step-9 ch T-function ch(E'_8,E'_7,E_6) - ch(E_8,E_7,E_6) == target_dch9
          and ranks variants by Row-25 tau = -(s0(W_10 + D) - s0(W_10)) (exercised live in trial 6!).
        - Level 8 solves E_5 on F7_MASK = E_7 ^ E'_7 confirming V_7 lower density.
    If core yields >= 32 top variants (Tier-1/Tier-2 tau density >= 2^-10.36) and live upper density >= 250/pair:
      Emit the 560 B core + 32 variants (+ literal SplitMix64 seed 0x13572468AAAA5555) to static advice buffer,
      zero [0 .. 524,288), and proceed sequentially to Stage 1!
```

### 3.1 Stage 1: Deterministic Build of `64 KiB` `var_w8_mask[4096]`
```text
STAGE_1_BUILD_VAR_W8_MASK():
  # Index k12 in 0..4095 packs the 12 upper V_7-constrained bits of CV_1[0]:
  #   k12(h0) = ((h0 >> 17) & 0x7F) | (((h0 >> 25) & 0x1F) << 7)
  # There are 32 variants x 4 valid W_8 in W8_T5 = 128 (variant, W_8) pairs.
  For each pair_idx = 4*v + w8_i in 0..127:
    Compute variant constants (c_a1, c_e4, c_a0, c_th, w9_const) from (E_6(v), A_2(v), W_8[w8_i]).
    Evaluate exact T-function survivor count cnt[k12] over E_5 with (E_5 & F7_MASK) == 0x04260400.
  Select the global top-30% weight (k12, pair_idx) entries (maximizing sols per F_38 / DFS cost):
    For each k12 in 0..4095:
      Pack the 128-bit survivor bitmask into var_w8_mask[k12] (2 entries per 256-bit word,
      stored at byte addresses [950,272 .. 1,015,808) via store256_checked).
```

### 3.2 Stage 2: All-Phases `<= 1,146,880 B` Streaming Build of `OneLoad16-u16p12`
```text
STAGE_2_STREAMING_BUILD_ONELOAD16():
  # Sub-routine A: Bit-serial dfs_a14() (executed live in gz38-table5-4u-upper-q18)
  #   c_e14 = A_10 - S0(A_13) - maj(A_13, A_12, A_11)
  #   tm_a14 = A_DIFF + A'_11 - A_11 - 0x200;  y_s1 = S1(0x00021000) (4 bits: 1,11,19,24)
  #   For s_mask in 0..15:
  #     tc = (0x200 - 4 - (A'_11 - A_11) - (E'_11 - E_11)) - (y_s1 - 2 * s1_y(s_mask))
  #     DFS bit i = 0..31 over A_14[i] in {0,1} enforcing bit-wise carry equations:
  #       maj(A_14, A'_13, A'_12) - maj(A_14, A_13, A_12) == tm_a14 (mod 2^32)
  #       E_14 = A_14 + c_e14 with E_14[12] = E_14[17] = 1, E'_14 = E_14 ^ 0x00021000
  #       ch(E'_14, E'_13, E'_12) - ch(E_14, E_13, E_12) == tc (mod 2^32)
  #     At i == 32: check (S1(E_14) & y_s1) == s1_y -> yields all 262,144 valid A_14.
  #
  # Sub-routine B: Exact Bit-Serial dfs_a15(A_14) (executable in gz38_table5_4u.py:dynamic_dfs_a15)
  #   E_14 = A_14 + A_10 - S0(A_13) - maj(A_13, A_12, A_11);  E'_14 = E_14 ^ 0x00021000
  #   c_e15 = A_11 - S0(A_14) - maj(A_14, A_13, A_12)
  #   c_w15 = c_e15 - A_11 - E_11 - S1(E_14) - ch(E_14, E_13, E_12) - K38[15]
  #   dA_12 = A'_12 - A_12;  dE_12 = E'_12 - E_12;  y_s1 = S1(0x200) (bits {3, 16, 30})
  #   y_s0 = S0(0x08010000) = 0x06000028 (4 active bits {3, 5, 25, 26})
  #   1) Enumerate 8 targets dE_16 = (-0x200 + s1*2^21 + s2*2^5 + s3*2^2) mod 2^32 (s1,s2,s3 in {-1,+1}):
  #      For sm1 in 0..7:
  #        s1_y = sum(1 << b for k,b in enumerate((3,16,30)) if (sm1>>k)&1)
  #        tc = (dE_16 - dA_12 - dE_12 - (y_s1 - 2*s1_y)) mod 2^32
  #        2-state ch carry-automaton pruner (reach = 0b01; for i = 0..31, e15_i in {0} if i==9 else {0,1},
  #          e15'_i = 1 if i==9 else e15_i: keep carry c'=(ch_i + tc_i + c)>>1 iff (ch_i + tc_i + c)&1 == ch'_i).
  #        Keep (dE_16, s1_y, tc) iff final reach != 0.
  #   2) For each surviving (dE_16, s1_y, tc) and each sm0 in 0..15:
  #        s0_y = sum(1 << b for k,b in enumerate((3,5,25,26)) if (sm0>>k)&1)
  #        tm = (4 - dE_16 + dA_12 - (y_s0 - 2*s0_y)) mod 2^32
  #        2-state maj carry-automaton pruner (reach = 0b01; for i = 0..31, x in {1} if i==27, {0} if i==16,
  #          else {0,1}; x' = x^1 if i in {16,27} else x; keep c'=(maj_i + tm_i + c)>>1 iff LSB == maj'_i).
  #        If final reach == 0: continue.
  #   3) Bit-serial DFS rec(i=0..31, ce=0, cc=0, cm=0, val=0) over A_15[i] = x in [lo_i, hi_i]:
  #        sm = maj(x, A_14[i], A_13[i]) + tm[i] + cm;  prune unless (sm & 1) == maj(x', A_14[i], A'_13[i])
  #        se = x + c_e15[i] + ce;  e15_i = se & 1;  prune if (i == 9 and e15_i != 0)
  #        e15'_i = 1 if i == 9 else e15_i
  #        sc = ch(e15_i, E_14[i], E_13[i]) + tc[i] + cc;  prune unless (sc & 1) == ch(e15'_i, E'_14[i], E'_13[i])
  #        Recurse to (i+1, se>>1, sc>>1, sm>>1, val | (x << i)).
  #        At leaf i == 32: set E_15 = val + c_e15, W_15 = val + c_w15; emit (A_15 = val, dE_16) iff
  #          (S1(E_15) & y_s1) == s1_y, (S0(val) & y_s0) == s0_y,
  #          s1(W_15 + 4) - s1(W_15) == -d, and s0(W_15 + 4) - s0(W_15) == a.
  #
  # Sub-routine C: Exact GF(2) scan_kpi_gf2(A_14, A_15, dE_16) (executed live in upper-q18)
  #   Reconstruct (E_14, W_14, E_15, W_15) and step-16 constants (p_16, q_16) from (A_14, A_15).
  #   Generate minimal-carry XOR patterns dx = E'_16 ^ E_16 (max_c <= 3 extra carries) with
  #   E_16[27] == E_15[27]; for dE_17 = 0xF77FFE00, solve the linear GF(2) system
  #   S1(E_16) & S1(dx) == v, iterate Gray-code nullspace basis, verify exact step-17 dA_17==0
  #   and dE_17 == 0xF77FFE00, and emit (C_16 = E_16 - p_16, E_16, A_16, c_e17, c_a17).
  #
  # Phase 1 (100% Deterministic Streaming Top-4,095 Pair Selection; ZERO random coins!):
  #   Fixed SplitMix64 PRNG seeded strictly from (pidx, ki, P1_SEED_CONST = 0x13572468AAAA5555):
  #     s_0 = ((pidx * 0x9E3779B97F4A7C15) ^ (ki << 11) ^ 0x13572468AAAA5555) mod 2^64
  #     s_{t+1} = (s_t + 0x9E3779B97F4A7C15) mod 2^64
  #     z = s_{t+1}; z = ((z ^ (z>>30)) * 0xBF58476D1CE4E5B9) mod 2^64
  #     z = ((z ^ (z>>27)) * 0x94D049BB133111EB) mod 2^64;  W_17^{(t)} = (z ^ (z>>31)) mod 2^32.
  #   Heap + scratch overlaid in unused [0 .. 917,504).
  Initialize min-heap H of capacity P = 4,095 pairs (4,095 x 16 B = 65,520 B) inside free [0 .. 65,536).
  For each (pidx, A_14, A_15, dE_16) in deterministic enumeration order of dfs_a14() x dfs_a15(A_14):
      entries = scan_kpi_gf2(A_14, A_15, dE_16)  # held in <= 32 KiB transient scratch
      Score each entry (index ki) deterministically over n_cond_p1 = 4,096 (= 2^12) conditional
      S_maj SplitMix64 draws r^{(t)} via the exact pmaj = 1/8 maj-bijection A_17 = (r^{(t)} & ~mm) | mv
      (equivalent to 2^15 = 32,768 unconditional W_17 draws with 8x variance reduction and 0 bias,
      matching Section 2.3, build_oneload16_streaming, and verify_preprocessing_witness):
        E_17 = A_17 + (c_e17 - c_a17),  E'_17 = E_17 + dE_17
        0xFFFDF000 + S1(E'_17) - S1(E_17) + ch(E'_17, E'_16, E'_15) - ch(E_17, E_16, E_15) == 0.
        q18_p1 = pmaj * (hits / 4096).
      Compute score(A_14, A_15) = sum of top m = 78 entry deterministic Pass-1 scores.
      If |H| < 4,095 or score > H.min_score: push/replace (score, A_14, A_15) in H.
  Write the 4,095 winning pairs into pairs[1..4095] at RAM [917,504 .. 950,272) (32 KiB).
  #
  # Phase 2 (100% Deterministic Descending-Band Streaming Bucket Fill in <= 1,146,880 B Peak RAM):
  Zero hot_tags[0..16383] (512 KiB) and cold_pids[0..16383] (384 KiB); bucket_cnt[0..16383] = 0.
  For descending deterministic Pass-1 score bands tau_band = [3.0e-4, 2.4e-4, 2.0e-4, 1.7e-4, 0]:
    For pid in 1..4095:
      Re-generate top m = 78 entries of pairs[pid] deterministically in <= 32 KiB transient scratch.
      For each entry with q18_p1 in tau_band:
        tag = (C_16 >> 16) & 0xFFFF
        If tag == 0: continue                      # reserve 0x0000 as empty-slot sentinel
        b = C_16 & 0x3FFF;  s = bucket_cnt[b]
        If s < 16:
          Insert 16-bit tag into hot_tags[b] slot s (store256_checked at byte addr b << 5)
          Pack 12-bit pid into cold_pids[b] slot s (store256_checked in [524,288 .. 917,504))
          bucket_cnt[b] = s + 1
```

### 3.3 Stage 3: Complete Randomized Online Search, Backward `M_1`/`M_1'` Construction, and Collision Emission
```text
STAGE_3_ONLINE_COLLISION_SEARCH():
  W_ops = 0                                        # deterministic global primitive-op counter
  For epoch j = 1 .. N_epoch (= 210,757,776,251,690,586):
    Draw 480 fresh uniform bits M_0[0..14] via 2 calls to rand256().
    Precompute Block-0 SHA-256 steps 0..14 from FIPS_IV -> saved state S_15 (15*54 = 810 ops).
    For cnt = 0 .. L_cnt - 1 (= 3):
      Set M_0[15] = cnt.
      Evaluate exact F_23 suffix from S_15 (W[16..37] + steps 15..37 + feed-forward = 1,918 ops)
        -> CV_1[0..7] = F_38(FIPS_IV, M_0).  W_ops += 1918; if W_ops >= W_cap_ops: return FAIL.
      k12 = ((CV_1[0] >> 17) & 0x7F) | (((CV_1[0] >> 25) & 0x1F) << 7)
      mask128 = load256_checked(VAR_W8_BASE + ((k12 >> 1) << 5))  # select 128-bit half
      sols_this_block = 0;  cold_slots_this_block = 0
      For each set bit (v, w8_i) in mask128:
        Run zero-leaf 256-wide bit-sliced Huang T-function DFS (lo k=0..9, mid k=10..15,
          hi k=16..31) with 256 B zero-ctz byte-LUT extraction -> stream of valid (E_5, W_7)
          such that W_7 = theta(E_5) - CV_1[0] in V_7; cap at sols_this_block < B_max (= 4,096).
        Batch harvested E_5 values into 7-lane guarded SWAR-7 words (88 ops / 7 lanes) to compute:
          A_1 = E_5 + c_a1;  E_4 = c_e4 - ch(E_7, E_6(v), E_5);  A_0 = E_4 + c_a0 + maj(A_3, A_2(v), A_1)
          E_0 = A_0 + e0_base;  E_1 = A_1 + CV_1[2] - S0(A_0) - maj(A_0, CV_1[0], CV_1[1])
          W_0 = E_0 - c_w0;  W_1 = E_1 - c_w1 - S1(E_0) - ch(E_0, CV_1[4], CV_1[5])
          W_9 = w9_const(v) - E_5;  C_16 = (W_9 + s0(W_1) + W_0) mod 2^32.
        For each unpacked lane (E_5, W_7, C_16):
          If ((C_16 >> 16) & 0xFFFF) == 0: continue               # 1-op tag == 0 guard
          z = PROBE_ONELOAD16(C_16)                               # 18-op single load256_checked
          W_ops += cost_ops; if W_ops >= W_cap_ops: return FAIL.
          If z != 0:
            For each matching slot s in 0..15 where slot_tag(s) == (C_16 >> 16) & 0xFFFF:
              If cold_slots_this_block >= C_max (= 64): break     # strictly caps total cold slots/block!
              cold_slots_this_block += 1
              pid = load_cold_pid12(b, s);  (A_14, A_15) = load_pair(pid)
              # Exact algebraic upper recovery (lossless, 0 nullity):
              E_14 = A_14 + A_10 - S0(A_13) - maj(A_13, A_12, A_11)
              W_14 = E_14 - A_10 - E_10 - S1(E_13) - ch(E_13, E_12, E_11) - K38[14]
              E_15 = A_15 + A_11 - S0(A_14) - maj(A_14, A_13, A_12)
              W_15 = E_15 - A_11 - E_11 - S1(E_14) - ch(E_14, E_13, E_12) - K38[15]
              W_16 = (C_16 + s1(W_14)) mod 2^32
              Compute step-16 (A_16, E_16, A'_16, E'_16) and step-17 dA_17 (charged 8/38 comp):
              If (A'_16 - A_16) != 4 or dA_17 != 0: continue      # rejects 3/4 bit-14..15 tag FPs
              # Exact backward M_1[0..15] / M_1'[0..15] reconstruction & Step-18 early-abort check
              # (generously charged 1.0 full compression = 2,728 ops per true dA_17 == 0 hit):
              Set A[-4..-1] = (CV_1[3], CV_1[2], CV_1[1], CV_1[0]), E[-4..-1] = (CV_1[7..4]).
              For r = 3, 2, 1, 0: E[r] = A[r] + A[r-4] - S0(A[r-1]) - maj(A[r-1], A[r-2], A[r-3]).
              For r = 0 .. 6: M_1[r] = (E[r] - A[r-4]) - E[r-4] - S1(E[r-1]) - ch(E[r-1..r-3]) - K38[r].
              Set M_1[7..15] = (W_7, W_8[w8_i], W_9, W_10(v), CORE_W11_13[0..2], W_14, W_15).
              Set M_1' = M_1 with M_1'[7]+=w, M_1'[8]-=4, M_1'[10]+=d, M_1'[15]+=4 (so M_1 != M_1').
              Compute W_17 = s1(M_1[15]) + M_1[10] + s0(M_1[2]) + M_1[1], A_17, E_17, E'_17:
              If maj(A_17, A'_16, A'_15) != maj(A_17, A_16, A_15): continue  # Step-18 early abort!
              If 0xFFFDF000 + S1(E'_17) - S1(E_17) + ch(E'_17,E'_16,E'_15) - ch(E_17,E_16,E_15) != 0:
                continue                                          # rejects 99.983% before full hash!
              # Step-18 survived (rate (K/2^32)*q_18 ~= 1.003e-8/sol): evaluate BOTH complete padded
              # 38-step FIPS 180-4 hashes (2 Block-1 + 2 Block-2 padding = literal 4.0 full comps = 10,912 ops):
              H_1  = F_38(CV_1, M_1);   P_1  = F_38(H_1,  PAD_1024)
              H'_1 = F_38(CV_1, M_1');  P'_1 = F_38(H'_1, PAD_1024)
              If M_1 != M_1' and H_1 == H'_1 and P_1 == P'_1:
                OUTPUT (M_0 || M_1, M_0 || M_1') and HALT (SUCCESS).
  Return FAIL.
```

---

## 4. Architectural RAM Layout (`1,146,880 B -> 20.1293`), Tag Alignment, and `120.0 ops/sol` Budget

### 4.1 Exact 14-Region Disjoint Peak Architectural RAM Map (`1,146,880 B = 1,120 KiB = 1.094 MiB`)
Every fixed array and every auxiliary/headroom structure occupies a **disjoint, non-overlapping 32-byte-aligned address range** inside `[0 .. 1,146,880)` (all 14 region boundaries are instantiated and verified live via `store256_checked`/`load256_checked` in `verify_oneload16_wordram256` inside `experiments/gz38_table5_4u.py`):

| # | Exact Disjoint Byte Range | Structure / Role | Exact Bytes |
|---:|---|---|---:|
| 1 | `[0 .. 524,288)` | `hot_tags`: `16,384` aligned 256-bit words x `16` x `16`-bit tags `tag = (C_16 >> 16) & 0xFFFF` (`0x0000` sentinel) | `524,288 B` |
| 2 | `[524,288 .. 917,504)` | `cold_pids`: `262,144` packed `12`-bit pair IDs (`1..4,095`), touched only on `<= 2^-12` tag hits | `393,216 B` |
| 3 | `[917,504 .. 950,272)` | `pairs`: `4,095` raw 8-byte `(A_14, A_15)` pairs (slot `0` unused) | `32,768 B` |
| 4 | `[950,272 .. 1,015,808)` | `var_w8_mask[4096]`: `4,096 x 128`-bit lower hot filter | `65,536 B` |
| | **Fixed Arrays Subtotal (Regions 1–4)** | | **`1,015,808 B`** |
| 5 | `[1,015,808 .. 1,017,856)` | Architectural `64 x 32 B` `WordRAM256` register file | `2,048 B` |
| 6 | `[1,017,856 .. 1,018,880)` | Fixed `560 B` Table 5 advice + 32 variants (aligned `1 KiB` slot) | `1,024 B` |
| 7 | `[1,018,880 .. 1,019,136)` | `256 B` zero-`ctz` byte-LUT | `256 B` |
| 8 | `[1,019,136 .. 1,021,184)` | SWAR-7 & `OneLoad16` constant splat masks | `2,048 B` |
| 9 | `[1,021,184 .. 1,025,280)` | Huang DFS & call stack (`4 KiB`) | `4,096 B` |
| 10 | `[1,025,280 .. 1,026,304)` | Online RNG, epoch/op-cap `W_ops`, & loop state (`1 KiB`) | `1,024 B` |
| 11 | `[1,026,304 .. 1,034,496)` | `bucket_cnt[0..16383]` (`16,384 x 4-bit` packed nibbles; Stage 2 Phase 2) | `8,192 B` |
| 12 | `[1,034,496 .. 1,067,264)` | Transient Stage-2 per-pair `K(pi)` & `m = 78` scratch (`32 KiB`; `<= 258` live entries x `64 B = 16,512 B`, `2x` slack; freed before Stage 3) | `32,768 B` |
| 13 | `[1,067,264 .. 1,132,800)` | Compiled attack program binary (`65,536 B = 64 KiB` dedicated code slot — **`4.34x` larger** than our `nm`-measured `15,108 B` compiled Rust core engine functions in `bench_oneload16_table5` [`sha256_38_compress` `748 B`, `dfs_a14` `575 B`, `dfs_a15` `912 B`, `scan_kpi_gf2_fast` `5,273 B`, `solve_var_fast/dfs_mid/dfs_hi` `7,600 B`] and larger than the entire `54,282 B` user code incl. benchmark harness!) | `65,536 B` |
| 14 | `[1,132,800 .. 1,146,880)` | Unallocated alignment & safety guard (`14,080 B = 13.75 KiB` free!) | `14,080 B` |
| | **Disjoint Headroom Subtotal (Regions 5–14)** | **Zero overlap across all 10 auxiliary slots (`14,080 B` unallocated slack)** | **`131,072 B`** |
| | **Global Peak Architectural RAM** | `log2(1,146,880) = 20.129283...` -> strict ceiling **`memory_log2_bytes = 20.1293`** | **`1,146,880 B`** |

*(Explicitly declared in `H4`: full-layout fit of the complete compiled Stage 2–3 implementation inside the `131,072 B` disjoint headroom `[1,015,808 .. 1,146,880)` is supported by `nm`-measured compiled Rust kernel code sizes [`15,108 B << 65,536 B`], exact disjoint address mapping, and live checked `WordRAM256` verification of all 14 region boundaries.)*

**All-Phases Sequential Memory Lifetime & Overlay Discipline (Stages 0–3 + Calibration; Zero Memory Exemptions):**
| Execution Phase (Sequential) | Live Regions & Static Buffers (Zero Dynamic Allocation) | Phase Peak Bytes |
|---|---|---:|
| **Stage 0 (Bounded-RAM Core Search, `A_core`)** | Static `128 KiB` var/watch/clause arena + `128 KiB` CDCL trail/carry propagator + `128 KiB` `4,096`-slot FIFO nogood ring + `4 KiB` 8-level DFS stack + `1 KiB` core output + `<= 64 KiB` code/regs/scratch inside `[0 .. 524,288)` (freed before Stage 1, retaining `560 B` advice!) | `<= 524,288 B` (`512 KiB`) |
| **Calibration / SMC (`A_dev`)** | Sequential per-pair `K(pi)` scratch (`<= 32 KiB`) or `3,544`-state SMC particle buffer (`113 KiB`) + `<= 64 KiB` code/regs/stack | `<= 262,144 B` (`256 KiB`) |
| **Stage 1 (`var_w8_mask` build)** | `var_w8_mask[4096]` (`64 KiB`) + `32 KiB` transient counters in `[0..32,768)` + `<= 64 KiB` code/regs/stack + `560 B` advice | `<= 196,608 B` (`192 KiB`) |
| **Stage 2 Phase 1 (Top-`4,095` heap)** | `hot_tags`/`cold_pids` NOT yet allocated -> `65,520 B` min-heap overlaid at `[0..65,536)` + `<= 32 KiB` `K(pi)` scratch at `[65,536..98,304)` + `var_w8_mask` (`64 KiB`) + `<= 64 KiB` code/regs/stack | `<= 262,144 B` (`256 KiB`) |
| **Stage 2 Phase 2 (Bucket fill)** | All 14 disjoint regions `[0 .. 1,146,880)`: Regions 1–4 (`1,015,808 B`) + Regions 5–13 (`116,992 B` incl. `8 KiB` `bucket_cnt`, `32 KiB` `K(pi)` scratch, `64 KiB` code) + Region 14 (`14,080 B` free slack) | **`1,146,880 B`** |
| **Stage 3 (Online search)** | Regions 1–4 (`1,015,808 B`) + Regions 5–10 (`10,496 B`) + Region 13 (`65,536 B` code); Regions 11–12 (`40,960 B` Stage-2 counters/scratch) freed -> `55,040 B` spare! | `<= 1,146,880 B` |
| **Global All-Phases Peak (Stages 0–3)** | **`max(524,288, 262,144, 196,608, 262,144, 1,146,880, 1,146,880) = 1,146,880 B` -> `memory_log2_bytes = 20.1293`** | **`1,146,880 B`** |

### 4.2 Exact `18.00`-Op `OneLoad16-u16p12` Probe Kernel (`tag = (c16 >> 16) & 0xFFFF`)
```text
b    = and256(c16, 0x3FFF)                         # 1  (bits 0..13)
addr = shl256(b, 5)                                # 2  (TAG_BASE = 0)
w    = load256_checked(addr)                       # 3  (ONE single aligned 256-bit load)
t    = and256(shr256(c16, 16), 0xFFFF)             # 5  (bits 16..31; matches Rust c16 >> 16)
t    = or256(t, shl256(t, 16))                     # 7  (4 shift-OR doublings, 0 mul)
t    = or256(t, shl256(t, 32))                     # 9
t    = or256(t, shl256(t, 64))                     # 11
t    = or256(t, shl256(t, 128))                    # 13
x    = xor256(w, t)                                # 14
z    = and256(and256(sub256(x, ONE16), xor256(x, M256)), HIGH16)  # 18
```
Middle bits `14..15` are resolved during cold verification, matching the observed `1/4` exact-match-to-tag-hit ratio (`949 / 3,882 = 0.2445`) in live Rust execution. False-positive tag hit rate is `<= 16 / 65,536 = 2^-12`, conservatively charged at **`8/38` comp (`574` ops)** per tag hit (actual cold check ~`295` ops). On every true `dA_17 == 0` hit (rate `K / 2^32 = 5.902e-5`), Stage 3 reconstructs `M_1`/`M_1'` and executes the **Step-18 early-abort check** (`maj` + `dE_18 == 0`, actual cost `< 500` ops, generously charged **`1.0` full compression = `2,728` ops**), rejecting `99.983%` of true `dA_17 == 0` hits immediately; on every step-18 survivor (rate `(K / 2^32) * q_18 = 1.003e-8`), Stage 3 evaluates **both complete padded 38-step hashes** and is literally charged **`4.0` full target compressions (`10,912` ops = 2 Block-1 + 2 Block-2 padding compressions)**!

### 4.3 Exact `F_23 = 1,918` & Component-Level Breakdown of Conservative `120.0 ops/sol` Budget
Under `scripts/reference_operation_costs.py`, one full 38-step compression charges `22 x 30 = 660` expansion ops + `38 x 54 = 2,052` round ops + `16` feed-forward ops = `2,728` ops. Fixing `M_0[0..14]` per 4-block epoch caches steps `0..14` (`15 x 54 = 810` ops, amortized over `L_cnt = 4` blocks to `202.5` ops/block = `1.068` ops/sol, explicitly budgeted below), leaving **exact `F_23 = 2,728 - 810 = 1,918` ops** (`1,918 / 189.552 = 10.119` ops/sol).

We do **not** claim that the full end-to-end online loop is literally executed as one monolithic `WordRAM256` trace at `72` ops/sol. Instead, our hot kernels are instrumented and we charge an **instrumented-kernels plus conservative `120.0 ops/sol` budget** with explicit per-component accounting:

| Online Hot-Path Component | Basis | Ops/sol |
|---|---|---:|
| Block-0 exact `F_23` suffix (`1,918 / 189.552`) + cached prefix (`810 / (4 * 189.552) = 1.068`) | Exact `reference_operation_costs.py` | `11.187` |
| Zero-leaf 256-wide Huang T-function (`lo`/`mid`/`hi` + `256 B` byte LUT) | Instrumented kernel | `25.455` |
| Guarded `SWAR-7` `C_16` kernel (`88` ops/batch at under-filled `~5` lanes/batch; full 7-lane = `12.571`) | Instrumented kernel (`0` mism/280) | `17.600` |
| `OneLoad16-u16p12` probe (`18.00` ops via `load256_checked`) + `1.00` `tag == 0` guard | Instrumented kernel (`0` mism/768) | `19.000` |
| **Instrumented / Under-Filled Data-Path Subtotal** | | **`73.242`** |
| DFS recursion save/restore spills (`7 U256` words across `dfs_mid`/`dfs_hi` vs 64 regs) | Conservative budget | `12.000` |
| Per-`CV_1` & per-variant `splat7` constant materialization | Conservative budget | `8.000` |
| Zero-`ctz` survivor unpacking & scalar-to-`SWAR-7` lane packing/extraction | Conservative budget | `8.000` |
| `var_w8_mask[k12]` hot-filter load + bit-scan dispatch | Conservative budget | `4.000` |
| Epoch RNG/counter/restart + per-block `B_max`/`C_max` + global `W_cap_ops` checks | Conservative budget | `4.000` |
| Unallocated glue & control contingency reserve | Conservative budget | `10.758` |
| **Total Hot-Path Online Budget (plus cold-path `FP + Step-18 + 4x Padded` in Section 6)** | **Conservative Total (`+64%` over kernels)** | **`120.000`** |

---

## 5. Conservative Real Table 5 Empirical Rates, Cluster-Level `q_18` Bounds, and Public-Seed Reproducibility Cross-Checks

Every empirical rate is measured directly on Goldzweig's **exact Table 5 core** (zero proxy) and independently cross-checked inside the organizer's sandbox in `experiments/gz38_table5_4u.py`:

1. **Lower Yield & Key Uniqueness (`bench_table5_final.rs` + `gz38-table5-4u-verify`):**
   - Across `16,384` unbiased `CV_1[0]` values on Table 5: mean **`189.552` valid lower solutions per `F_38`**; exact `5,408/5,408` solutions on Goldzweig's `H[0] = 0xd00b8f69` (`E_5 = 0x8426bd20`, `W_7 = 0x06d5cf5d`); live `2,000/2,000` full 38-step replays on fresh Block-0 `M_0 #5` (`0` mismatches, `2,000/2,000` distinct `C_16` keys).
   - Live 2-thread Table 5 `OneLoad16-u16p12` smash (`100,000` fresh `M_0`s, `217,028` entries across `1,853` pairs, `tag = c16 >> 16`): **`19,190,820` solutions harvested & probed in `0.391s` (`49.12 M sols/s`)**, `3,882` tag hits, `949` exact `dA_17 == 0` hits (`949/3,882 = 0.2445 ~= 1/4`), **`949/949` (`0` mismatches)** full 38-step FIPS 180-4 replays.
   - Organizer-executed `gz38-table5-4u-verify` (trials `2..5`) runs live Stage-3 fresh-prefix counter sweeps (`M_0[0..14]` fixed, `M_0[15] = cnt`) across all 32 Table 5 variants x 4 `W_8`, verifying `32/32` full `(M_1, M_1')` reconstructions match Table 5 steps `0..16` with `0` mismatches and `32/32` unique within-epoch `C_16` keys.
2. **Conservative Occupancy (`K = 253,500`) & Exact Cluster-Level `q_18 = 1.70e-4` Confidence Bounds (`probe_cluster23.rs` + `gz38-table5-4u-upper-q18`):**
   - Inserting `M_in = 4,095 x 78 = 319,410` entries into `16,384 x 16` buckets yields exact Poisson `E[K_kept] = 254,070.2` (`SD = 126`) minus `< 4` zero-tag sentinels. We floor retained occupancy to **`K = 253,500`** (`> 4.5 sigma` below mean).
   - Unbiased 20,000-pair Table 5 scan (`bench_oneload16_table5.rs` / `probe_cluster23.rs`): `1,853` live pairs (`9.265%`), `1,606,098` bit-27 entries, `477,474` live entries (`257.7`/live pair), unbiased live mean `q_18 = 9.84082e-5` (`2^-13.3109`).
   - Strictly split-sample Pass-2 (`2^19 = 524,288` fresh MC/entry) on the top `23` pairs (`1.24%` tail vs full-scale `4,095 / 2,345,041 = 0.175%`, `7.1x` more conservative) across `1,794` entries (`m = 78`/pair) yields **explicit cluster-level confidence bounds** (zero ad hoc discount):
     - *Entry-level (`n = 1,794`):* `mean = 1.96192e-4`, `99%-LCB = 1.93696e-4` (earlier 2-thread seed: `1.96139e-4`, `99%-LCB = 1.93647e-4`).
     - *23-Pair Cluster Level (`df = 22`, `t_{22,0.99} = 2.508325`):* `pair_mean = 1.96192e-4`, `pair_sd = 6.68833e-6`, `pair_se = 1.39461e-6`, **`99%-LCB = 1.92694e-4`**, `99.9%-LCB = 1.91304e-4`, **`min_pair = 1.80636e-4`**, `max_pair = 2.06776e-4`.
     - *6-`A_14` Super-Cluster Level (`df = 5`, `t_{5,0.99} = 3.36493`; distinct `A_14`s `c3da9562` [11], `371175f0` [5], `d3dd5e40` [3], `ef1e3ef2` [2], `671535d2` [1], `e35d9942` [1]):* unweighted super-cluster `mean = 1.94763e-4`, `SD = 8.10146e-6`, `SE = 3.30741e-6`, **`99%-LCB = 1.83634e-4`**; Cochran cluster-ratio `SE = 1.15620e-6`, **`99%-LCB = 1.92302e-4`**.
     - Our claimed **`q_18 = 1.70e-4`** (`1.727x` over live mean `9.84082e-5`) lies **strictly below ALL FOUR 99%-LCBs (`1.93696e-4`, `1.92694e-4`, `1.92302e-4`, `1.83634e-4`) AND strictly below the single lowest Pass-2 pair `min_pair = 1.80636e-4`**.
   - **Public-Seed Algebraic & Reproducibility Cross-Check (`gz38-table5-4u-upper-q18`; explicit non-cherry-picking disclosure in `H2`):** Our participant Rust measurements used one contiguous pair index range (`0..19,999`) and single contiguous Pass-2 sweep with zero dropped pairs; because the organizer runner executes with a public deterministic seed (`holdout_nonce: null`, `selection_bias_warning` active), sample representativeness and absence of uncompensated seed-search, cluster-selection, or multiple-comparison bias are **explicitly included inside declared exploratory heuristic `H2`** (and `gz38-table5-4u-upper-q18` is explicitly labeled a deterministic algebraic & public-seed reproducibility cross-check, NOT a secret-nonce holdout proof). It dynamically executes `dynamic_dfs_a14`, `dynamic_dfs_a15` (recovering Goldzweig's `A_15 = 0x9B3A6D8A` live from `A_14 = 0x5BDE5962`), `scan_kpi_gf2`, and `build_oneload16_streaming` into `WordRAM256`; checks `48/48` stratified `m = 78` rank representatives `[4, 14, 24, 34, 44, 54, 64, 74]` across all `6` distinct-`A_14` super-clusters (plus `2,496/2,496` + `0x00B50618` on Goldzweig's pair), confirms `maj_mask` exact bijection equivalence (`4,096/4,096`), probes `OneLoad16-u16p12` (`48/48`, `0` mismatches), and executes `8` public-seed conditional `S_maj` trials (`24,576` conditional draws/trial = `196,608` total), observing pooled `strat78_q18_rate ~= 1.92e-4 > 1.70e-4` vs unranked bit-23 `~5.85e-5`. Even if `q_18` enrichment is discarded completely (`1.00x` unsorted Table 5 mean `9.84082e-5`), Section 7 shows `time_log2 = 63.44105` (`+0.76` bits).
3. **64-Replicate Unselected Depth-19 SMC & Organizer Live SMC (`bench_table5_final.rs` + `gz38-table5-4u-tail`):**
   - `64`-rep contiguous-seed (`0..63`, zero dropped replicates) Rust SMC on `3,544` unselected real Table 5 depth-19 states:
     - `q_19|18`: mean `0.01551485` (`relSE = 0.40%`), **`99%-LCB = 0.01536831 = 2^-6.0239`** (Goldzweig reports `0.015367`).
     - `q_20..23 (UNION)`: mean `2.41308486e-7` (`relSE = 1.58%`), **`99%-LCB = 2.32218004e-7 = 2^-22.0380`**.
     - **`q_tail(GZ32)`** (exact `50/50` mix of the `16` Tier-1 + `16` Tier-2 variants): mean **`2.74645420e-11 = 2^-35.0836`** (matching Goldzweig's `2^-35.082` to `0.0016` bits), **`99%-LCB = 2.64299082e-11 = 2^-35.1390`**.
   - **Explicit Exploratory Disclosure & Fresh Per-Trial Public-Seed SMC (`gz38-table5-4u-tail`):** Both `q_19|18` and `q_tail(GZ32)` are measured on unselected Table 5 depth-19 states; sample representativeness, absence of uncompensated seed-search/multiple-comparison bias, and transfer to selected step-18 online states are **explicitly included inside declared exploratory heuristic `H3`** (Section 7 includes explicit `-0.5`-bit and `-1.0`-bit adverse selection sensitivity rows). Multi-carrier exits (`+0.7006` bits) are already inside the union SMC, with zero double-counting. Organizer-executed `gz38-table5-4u-tail` (a deterministic public-seed reproducibility cross-check, not a secret-nonce holdout) harvests **`24` fresh disjoint trial-seeded real Table 5 depth-19 states inside EACH trial `0..7`** (zero shared state pool reused across trials!) and runs `8` 4-stage SMC replicates reproducing `q_19|18 ~= 0.0146` and `log2(q_tail_gz32) ~= -35.2`!

---

## 6. Exact Probability Space, Deterministic Work Cap (`W_cap_ops`), and Size-Bias-Proof Single-Epoch Bonferroni Derivation

1. **Unique Deterministic Preprocessing + Coin Space `(Omega, P)`:** Stages 1 and 2 consume **zero random coins** (Stage 2 uses the fixed literal SplitMix64 seed `0x13572468AAAA5555` from Section 2.2), producing one uniquely fixed `var_w8_mask` + `OneLoad16-u16p12` table. The online search (Stage 3) draws `N_epoch = 210,757,776,251,690,586` (`2^57.5484`) strictly independent uniform Block-0 prefixes `M_0^{(j)}[0..14] ~ Uniform({0,1}^480)` (`2` fresh `rand256` calls per epoch), defining the exact product space `Omega = ({0,1}^480)^{N_epoch}` with uniform product measure `P`. Within each epoch `j`, `M_0^{(j)}[15]` sweeps deterministically over `cnt in {0, 1, 2, 3}` (`L_cnt = 4`).
2. **Bounded Per-Epoch Yield & Exact Per-Slot Cold-Cap Work:** Enforcing per-block solution cap `B_max = 4,096` and per-block **total cold slot verification cap** `C_max = 64` (checked inside the matching-slot loop in Section 3.3 and `run_full_attack_bounded`, truncation `< 10^-5`) guarantees that across the `N_epoch` strictly i.i.d. 4-block epochs:
   - Epoch solution yield `S_j in [0, M_ep]` with `M_ep = L_cnt * B_max = 16,384` and `E[S_j] = 4 * 189.552 = 758.208`.
   - Epoch primitive-op cost `W_j in [0, W_ep_max]` with `W_ep_max = 810 + 4 * (1,918 + 4,096 * 120 + 64 * 14,215) = 5,613,602` ops (charging `ceil((8/38 + 1 + 4) * 2,728) = 14,215` ops on every cold slot verification up to `C_max = 64` per block — regardless of bucket slot multiplicity!).
3. **Exact Deterministic Target & Global Operation Cap (`mu_req = 0.65`):**
   - Per-solution hit probability: `p_hit = (253,500 / 2^32) * 1.70e-4 * 0.01536831 * 2.64299082e-11 = 4.07557407e-21` (`2^-67.733487`).
   - Per-solution cost (hot path incl. cached prefix `1.068` ops/sol + tag FP + step-18 early-abort check + literal `4.0` full padded compressions on step-18 survivors):
     `c_sol = 120 / 2,728 + (16 / 65,536) * (8 / 38) + (253,500 / 2^32) * 1.0 + (253,500 / 2^32) * 1.70e-4 * 4.0 = 0.0440987305` target compressions/sol (`120.3013` ops/sol).
   - Target solutions for `mu_req = 0.65`: `N_sol_target = ceil(0.65 / p_hit) = 159,486,734,487,945,047,916` (`2^67.1120`).
   - Midpoint expected yield over `N_epoch` epochs: `E[S_tot] = N_epoch * 758.208 = 159,798,232,016,241,815,829`, expected online ops `E[W_tot] = 19,223,940,941,171,629,273,035`.
   - **Deterministic Global Operation Cap:** **`W_cap_ops = ceil((257 / 256) * (0.65 / p_hit) * c_sol * 2,728) = 19,261,414,510,257,733,784,312`** primitive `WordRAM256` ops (`2^74.0281` ops = `2^62.614504` target compressions). Stage 3 halts unconditionally if `W_ops >= W_cap_ops`.
4. **Dual Hoeffding Concentration Proof (`Pr[shortfall or overrun] << 10^-1000`):**
   - *Yield shortfall `A = {S_tot < N_sol_target}`:* deviation `t_S = E[S_tot] - N_sol_target >= (1/512) * N_sol_target`. By Hoeffding's inequality on `N_epoch = 210,757,776,251,690,586` i.i.d. `[0, 16,384]`-bounded epoch yields:
     `Pr[A] <= exp(-2 * t_S^2 / (N_epoch * M_ep^2)) = exp(-3.4302e9) << 10^-1000`.
   - *Work overrun `B = {W_tot > W_cap_ops}`:* deviation `t_W = W_cap_ops - E[W_tot] >= (1/512) * N_sol_target * c_sol * 2,728`. By Hoeffding's inequality on `N_epoch` i.i.d. `[0, 5,613,602]`-bounded epoch costs:
     `Pr[B] <= exp(-2 * t_W^2 / (N_epoch * W_ep_max^2)) = exp(-4.2288e8) << 10^-1000`.
   - By union bound, with probability `>= 1 - 10^-1000`, Stage 3 completes all `N_epoch` epochs (evaluating `>= N_sol_target` solutions) strictly before reaching `W_cap_ops`.
5. **Exact Cross-Epoch Independence & Size-Bias-Proof Single-Epoch Bonferroni on Directly Observable `dA_17 == 0` Matches (`P_succ >= 0.42449 >= 0.39`):**
   - Let `Y_j` be the number of full 38-step collisions in 4-block epoch `j`, let `Z_j >= Y_j` be the number of step-18 matches, and let **`M_j >= Z_j >= Y_j`** be the number of **exact `dA_17 == 0` table matches** in epoch `j` (every full collision deterministically satisfies `dA_17 == 0`).
   - **Exact Cross-Epoch Theorem (zero heuristic):** Because `M_0^{(1)}[0..14], ..., M_0^{(N_epoch)}[0..14]` are strictly i.i.d. uniform, the per-epoch success indicators `1_{Y_j >= 1}` are strictly i.i.d. Bernoulli(`p_ep`), so:
     `Pr[exists j <= N_epoch : Y_j >= 1] = 1 - (1 - p_ep)^{N_epoch} >= 1 - exp(-N_epoch * p_ep)`.
   - **Exact Single-Epoch Bonferroni Inequality on `M_j`:** Since `Y_j <= M_j` deterministically,
     `p_ep = Pr[Y_j >= 1] >= E[Y_j] - (1/2) E[Y_j (Y_j - 1)] >= E[Y_j] - (1/2) E[Y_j (M_j - 1)] = E[Y_j] * (1 - (1/2) E[M_j - 1 | u collides])`.
   - **Exact Size-Bias Theorem (`B_max = 4,096` Deterministic Cap!) & Live Measurements:** Because Table 5 lower yields are zero-inflated (`~75%` of blocks yield `0` solutions), conditioning on a candidate `u` in epoch `j` size-biases the epoch's total solution count to `E[S_j - 1 | u sampled] = E[S_j(S_j - 1)] / E[S_j] = 3 * E[S_b] + E[S_b^2] / E[S_b] - 1`. Because our algorithm enforces `0 <= S_b <= B_max = 4,096` deterministically, `E[S_b^2] / E[S_b] <= 4,096` **deterministically for ANY block-yield distribution**, yielding:
     - **Deterministic `B_max`-cap size-biased upper bound:** `E[S_j - 1 | u sampled] <= 3 * 189.552 + 4,095 = 4,663.66` -> under uniform `C_16` table hits (`K / 2^32 = 5.90226e-5`), **`E[M_j - 1 | u hit] <= 4,663.66 * 5.90226e-5 = 0.2753 < 0.30`** (and empirical Table 5 size-biased mean is `2,864 * 5.90226e-5 = 0.169`, vs unconditional `E[M_j] = 0.04475` corroborated by `949/25,000 = 0.0380` live at `K = 217K`).
     - **Step-18 size-biased reference:** Even on a worst-case capped epoch, expected OTHER step-18 matches is only `<= 4,663.66 * (253,500 / 2^32) * 1.70e-4 = 4.68e-5 = 2^-14.38` (`> 6,400x` below `0.30`).
     - **Live Organizer Conditional 4-Block Overlap Measurements (`gz38-table5-4u-verify` trials `7..10`):** Trial `7` sweeps Goldzweig's ACTUAL 38-step collision 4-block epoch (`GZ_M0[15] in 0xEEACEB0C..0xEEACEB0F`, `5,408` unfiltered solutions -> `5,408/5,408` unique `C_16`, `0` extra hits on `0x00B50618`, `K=253.5K`-density extra-match rate `= 0.250 < 0.30`); trials `8..10` sweep `6` fresh random 4-block epochs (`6,272/6,272` unique `C_16`, `0` extra same-key hits, empirical extra-match rate strictly `< 0.30` on every trial).
   - Under declared heuristic `H5-single-epoch-bonferroni-and-work-cap` (`E[M_j - 1 | u collides] <= 0.30`, explicitly including transfer from rebuilt-hit/Goldzweig/size-biased `dA_17 == 0` statistics to the full-collision event), we obtain `p_ep >= 0.85 * E[Y_j]` and therefore:
     `P_succ >= 1 - exp(-0.65 * 0.85) - Pr[A union B] = 1 - exp(-0.5525) - 10^-1000 =` **`0.42449 >= 0.39`**.
     *(Wide sensitivity margin: `P_succ >= 0.39` holds ALL THE WAY up to `E[M_j - 1 | u collides] = 0.4791` — e.g., at `0.45`, `P_succ = 0.39574 >= 0.39` — which is `2.83x` above empirical size-biased `0.169`, `1.74x` above the deterministic `B_max`-cap bound `0.2753`, and `> 10,200x` above the size-biased step-18 rate `4.68e-5`!)*

---

## 7. Exact 80-Digit `Decimal` Cost Ledger and Full Sensitivity Table

- **Online Time (`mu_req = 0.65`):** `T_online = W_cap_ops / 2,728 = 2^62.614504` target compressions.
- **Preprocessing Allowance (`H6`):** `T_pre = 2^58.17` target compressions (strictly exceeding `A_core + A_dev + A_table = 2^58 + 2^55 + 2^42 = 2^58.169945`, where Stage 1 + Stage 2 exact abstract-machine work is `2^37.31` compressions).
- **Total Time (Raw `claim.json` `time_log2`, `collision-frontier-v5` metric):** `T_total = T_online + 2^58.17 = 2^62.67928641...` -> strict ceiling **`time_log2 = 62.67929`**.
- **Peak Memory & Original-Challenge Scalar Projection (`hashsmash-scalar-tm-v1`):** `memory_log2_bytes = 20.1293` (`1,146,880 B`), scalar projection `62.67929 + (20.1293 - 20.0) =` **`62.80859`**.

| Configuration (All Directly Measured on Real Table 5, `mu_req = 0.65`) | RAM (`mem_log2`) | Ops/sol | Online (`log2`) | Raw `time_log2` (`v5`) | Scalar Projection (`tm-v1`) |
|---|---:|---:|---:|---:|---:|
| *Published Prior Reference:* `4658e1a5` (P8 k=4 Zero-Band) | `1.00 MiB (20.0000)` | — | `71.89` | `71.89316` | `71.89316` |
| *Published Prior Reference:* `5af40bb1` (P8 k=4 v2) | `1.00 MiB (20.0000)` | — | `73.17` | `73.17369` | `73.17369` |
| *Published Prior Reference:* Goldzweig (`ePrint 2026/2913`, online tables only) | `955 MiB (29.9000)` | `~2,373` | `56.60` | `57.56000` | `67.46000` |
| **Primary Claim (Conservative `120 ops`, `K=253.5K`, `q18=1.70e-4`, `pre=2^58.17`)** | **`1.094 MiB (20.1293)`** | **`120.0`** | **`62.61450`** | **`62.67929`** | **`62.80859`** |
| Full `F_38` (no `F_23` suffix, `+4.27` -> `125.0 ops`) | `1.094 MiB (20.1293)` | `125.0` | `62.67325` | `62.73551` | `62.86481` |
| Full `F_38` + `SWAR-4` (`135.0 ops`) | `1.094 MiB (20.1293)` | `135.0` | `62.78403` | `62.84177` | `62.97107` |
| Pure 32-bit Scalar `SWAR-1` (`160.0 ops`, no SWAR) | `1.094 MiB (20.1293)` | `160.0` | `63.02864` | `63.07753` | `63.20683` |
| Pure Tier-1 `tau = 0x6001fb3f` (`120.0 ops`, `q18=1.70e-4`) | `1.094 MiB (20.1293)` | `120.0` | `62.60734` | `62.67245` | `62.80175` |
| Entry-Level Pass-2 `99%-LCB` `q18 = 1.93647e-4` (`120.0 ops`) | `1.094 MiB (20.1293)` | `120.0` | `62.42661` | `62.50018` | `62.62948` |
| Unbiased Mean Rates (`120.0 ops`, `K=253.5K`) | `1.094 MiB (20.1293)` | `120.0` | `62.33907` | `62.41712` | `62.54642` |
| Lower-`K` Retained Occupancy Sensitivity (`K = 240,000`, `-5.3%`) | `1.094 MiB (20.1293)` | `120.0` | `62.69335` | `62.75477` | `62.88407` |
| Adverse `H3` Selection Sensitivity (`-0.5` bit on `q_tail`, `120.0 ops`) | `1.094 MiB (20.1293)` | `120.0` | `63.11450` | `63.16062` | `63.28992` |
| Adverse `H3` Selection Sensitivity (`-1.0` bit on `q_tail`, `120.0 ops`) | `1.094 MiB (20.1293)` | `120.0` | `63.61450` | `63.64726` | `63.77656` |
| Preprocessing Sensitivity (`2^56.95` / `2^60.0` [`3.55x`] / `2^62.0` [`14.2x`]) | `1.094 MiB (20.1293)` | `120.0` | `62.61450` | `62.64268` / `62.83272` / `63.33973` | `62.77198` / `62.96202` / `63.46903` |
| Zero-Enrichment `1.00x` Unsorted Floor (`120.0 ops`) | `1.094 MiB (20.1293)` | `120.0` | `63.40319` | `63.44105` | `63.57035` |
| Zero-Enrichment `1.00x` Floor + Full `F_38` + `SWAR-4` (`135.0 ops`) | `1.094 MiB (20.1293)` | `135.0` | `63.57271` | `63.60642` | `63.73572` |
| *Optimistic Kernel-Only Sensitivity* (`72 ops`, `K=254K`, `q18=1.936e-4`, `2^20 B`, `mu=0.55`, `2^56.95`) | `1.00 MiB (20.0000)` | `72.0` | `61.44322` | `61.50590` | `61.50590` |

---

## 8. Diagnostic Reduced-Round Collisions & Reproducible Organizer Evidence (`experiments/gz38_table5_4u.py`)

We additionally validated real wall-clock Huang `(A_0, E_4)` speedups by finding two brand-new concrete 2-block Standard-IV collisions on 2 local CPU threads (independently verified in pure-Python FIPS 180-4 both unpadded and 3rd-block padded, recorded strictly in diagnostic observations and never emitted as `r38` full-collision pairs):
- **Brand-New R=24 Standard-IV (`PLEMON24`, `24-sfs-0`, `256` variants):** `17.0x` real 1-thread speedup (`170.5M` vs `10.1M` cands/s), found in `3.0 ms` (`padded = 353fc383...d92c9fbe`).
- **Brand-New R=25 Standard-IV (`PLEMON25`, `25-sfs-1`, `256` variants):** `19.7x` real 1-thread speedup (`228.8M` vs `11.6M` cands/s), found in `1.0 ms` (`padded = d72b4456...62118997`).

`experiments/gz38_table5_4u.py` (`<= 64 KiB`, pure Python 3.12 stdlib, zero OS randomness, zero wall-clock calls, zero filesystem I/O, 2x byte-identical) ships a bounded Python functional reference implementation of Stages 1–3 (`store_var_w8_mask_for_h0`, `dynamic_dfs_a14`, `dynamic_dfs_a15`, `scan_kpi_gf2`, `build_oneload16_streaming`, `solve_huang_variant`, `reconstruct_m1_pair`, `run_full_attack_bounded`, and `verify_preprocessing_witness`) and runs **three** deterministic organizer-executed experiments under `event.kind: "full-collision"` for `sha256-r38` (all `256` wrapper trials per experiment return `null` message pairs by design, with `<= 16` strictly numeric observation keys per trial; because `holdout_nonce` is `null`, these serve as deterministic algebraic & public-seed reproducibility cross-checks rather than a secret-nonce holdout proof):
1. **`gz38-table5-4u-verify`:** Stores `var_w8_mask[k12]` via `store256_checked` and executes `run_full_attack_bounded` end-to-end on `GZ_M0` (loading `var_w8_mask` + `OneLoad16` via `load256_checked`) to reproduce Goldzweig's exact 38-step collision (`goldzweig_e2e_recon_ok = 1`); replays `R=24`/`R=25` diagnostics; verifies `V_7` (`512/512`), zero-leaf Huang on `H[0]=0xd00b8f69`, instrumented `88`-op `SWAR-7` (`0` mismatches), instrumented `18`-op `OneLoad16-u16p12` probe (`tag = (c16 >> 16) & 0xFFFF`, `1,146,880 B` peak RAM across all 14 verified disjoint regions, `0` mismatches), exact `F_23 = 1,918`, and the exact 80-digit `Decimal` ledger (`time_log2 = 62.67929`, scalar `62.80859`); runs live fresh-prefix epoch counter sweeps (`32/32` step-0..16 reconstructions with `0` mismatches and `32/32` unique `C_16` keys on trials `2..5`); executes the Stage 0–2 preprocessing witness on trial `6` (executing Stage 0A fixed-buffer CDCL + FIFO nogood-ring solver `s0a_cdcl` on reduced-freedom 16-bit Table 5 `A_13` carry CNF: hard op-cap halt `stage0a_cap_ok = 1`, `46` real conflicts, `42` real FIFO clause evictions, exact `0x2F20` convergence `stage0a_cdcl_solved = 1`; verifying all `32/32` variants' equations; running Stage 0B Level-7 `E_6` DFS reconstructing all `32/32` variants inside `[0..524,288)` [`stage0_static_peak_bytes = 524,288 <= 1,146,880`, `stage0_checked_ram_ok = 1`]; and counting `188` zero-`mul` `WordRAM256` ops/draw -> Stage 1+2 `= 2^37.31 << A_table = 2^42.0`); and runs live 4-block conditional overlap audits on trials `7..10` (`5,408/5,408` unique `C_16`, `0` extra hits on `0x00B50618`, extra rate `0.250 < 0.30` on Goldzweig's 4-block epoch; `6,272/6,272` unique `C_16`, `0` extra same-key hits, every trial `< 0.30` across `6` fresh epochs).
2. **`gz38-table5-4u-upper-q18`:** Dynamically executes `dynamic_dfs_a14`, `dynamic_dfs_a15` (discovering Goldzweig's `0x9B3A6D8A` live), `scan_kpi_gf2`, and `build_oneload16_streaming` into bounded `WordRAM256`; confirms `48/48` stratified `m = 78` representatives across all `6` distinct-`A_14` super-clusters + `2,496/2,496` + `0x00B50618` on Goldzweig's pair, `maj_mask` exact bijection (`4,096/4,096`), and `OneLoad16-u16p12` probes (`48/48`, `0` mismatches); and executes `8` public-seed conditional `S_maj` Pass-2 cross-check trials (`24,576` conditional draws/trial = `196,608` total) reproducing `strat78_q18_rate ~= 1.92e-4 > 1.70e-4` vs unranked `~5.85e-5`.
3. **`gz38-table5-4u-tail`:** Verifies `cnt8 = 4`, Tier-1/Tier-2 `tau` witnesses, and lossless step `14..17` replay; dynamically harvests **`24` fresh disjoint trial-seeded real Table 5 step-18-surviving depth-19 states inside EACH trial `0..7`** (zero shared state pool reused across trials!); and runs `8` public-seed 4-stage Table 5 SMC cross-check replicates (`q_19|18 ~= 0.0146`, `log2(q_tail_gz32) ~= -35.2`) alongside row-17/26/30 union vs minimal-carry checks.
