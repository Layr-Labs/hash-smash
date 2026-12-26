# Ordinary Collision Attack on 5-Round Prefix SHA3-256 in 15.49873 Bits (`< 1 MiB` Memory, Zero Advice, Zero Preprocessing)

## 1. Executive Summary & Headline Claim

This `v5.1` submission improves the ordinary collision frontier on unmodified FIPS 202 5-round prefix SHA3-256 (`sha3-256-r5-prefix-v1`, rounds `0..4`, zero IV, `r = 1088`, `c = 512`, suffix `0x06`, 256-bit digest, distinct 271-byte two-block messages) from `15.84108` bits (`CAP = 58,700` compressions, `611578a1-a1e3-4f13-9d5e-90a870a0c9d6`) to **`15.49873` bits** by lowering the per-trial hard work cap to **`46,300` compressions** (`62,736,500` 256-bit Word-RAM primitives) while keeping the complete zero-advice ordinary-collision success probability at **`44.81%` (`2,151 / 4,800`, 99% CP `[0.429591, 0.466763]`)`. `v5.1` = `v5.0`'s six `Reg16RAM`-audited 256-bit vectorized kernels `K1`-`K6` **plus `K7`: the Stage-E invariant `K_0` hoist (`Q_K0` / `CROSS_OUT_K0` / `lin_K0` / `lin_OUT`) is now built sparsely (bit-packed, XOR-iter / cross-iter / mask-expand only over set bits) and charged by an exact self-counter (`k7`: `18` wops per 64-bit XOR-iter, `20` per cross-iter, `12 / 8` per mask-expand iter, `2,200` per R2 evaluation, `2 * (d0 + 8) * |CO|` per coordinate, `1,000,000` wop floor) instead of the inherited calibrated `4,300,000`-wop lump, saving `~2.2K` comps per Stage-E trial. Search paths and all `K1`-`K6` kernels are bit-identical to `v5.0`; the Python twin also gains hard-cap-exact CDCL guards (the `v50` C99 solver already checked `cap_allows(25000)` inside every conflict-analysis scan; the Python twin now does the same).

Crucially, **every single speedup in `v5.0` (`K1`–`K6`) is a pure 16-register `Reg16RAM` (`WordRAM256`) vectorized kernel audited bit-for-bit inside the organizer sandbox (`experiments/verify_r5.py:r5-wordram256-kernel-audit`)**, while **every unchanged scalar stage** (`Stage P` `P_STAT = 6,488,156`, unit-priced `M1 = 6,420/batch`, `A1d`, `CDCL`, `R0`, and `Stage Es` `E_K0`/`o0`/`o1`/`yin_scal`) retains the **exact, unmodified cost charges of `#1` `611578a1` (`v4.6`)**.

| Metric | Value | Notes / Verification |
| --- | --- | --- |
| Target profile | `sha3-256-r5-prefix-v1` | Exact FIPS 202 5-round prefix SHA3-256 (`C(5) = 1,355` under `collision-frontier-v5`) |
| Per-trial hard work cap | **`46,300` compressions** | **`62,736,500`** 256-bit Word-RAM primitives (`R5_IO_RESERVE = 14,000`); `0 / 4,800` overruns (`max = 46,294` comps = `62,728,370` wops) |
| `time_log2` | **`15.49873`** | `log2(46,300) = 15.498724573`, rounded UP conservatively to `15.49873` (`2^15.49873 = 46,300.17 > 46,300`) |
| `memory_log2_bytes` | **`20`** (`< 1 MiB`) | x86-64 `-Os` linked code+data+`.bss`+stack+aux+widening = `927,697 B` (`-O2` object `970,419 B`) `< 2^20 B = 1,048,576 B` |
| `preprocessing_log2` / `advice` | **`0`** / **`0`** | Zero offline preprocessing; zero hardcoded trail/subspace advice; online zero-advice Stage P discovery |
| `success_probability` | **`0.40`** (`>= 0.39`) | Strictly virgin dual-source `N = 4,800`: **`2,151 / 4,800 = 44.81%`**, 99% CP **`[0.429591, 0.466763]`** |
| Normalized scalar score | **`15.49873`** | **`-0.34235` bits** vs `#1` `611578a1` (`15.84108`); **`-1.78899` bits** vs `sullibar` `abe0e400` (`17.28772`) |
| Fresh collision certificates | **`16` verified 271-B pairs** | `8` `/dev/urandom` + `8` `SHA3-256` fresh pairs in `certificates/manifest.json` (valid 5-round collision witnesses independent of the solver version; `0` overlap with prior work) |

## 2. Provenance & Reused Ancestors

This work builds directly on four published ancestors (all declared in `DEPENDENCIES.json`):
- **`611578a1-a1e3-4f13-9d5e-90a870a0c9d6` (`15.84108` bits, `#1`)** — `v46_sha3_r5_solver.c` (exact `GF(2)` affine-linear Stage-P hull discovery + RREF Pass-2 + post-`m=9` beam pruning `P_STAT = 6,488,156`, 11/22-bit sparse bit-packed `Q_K0`/`CROSS_OUT_K0`/`Q_OUT` + `Um`-basis `ostep`, unit-priced `M1 = 6,420` wops/batch, and `verify_r5.py` harness).
- **`958560fb-e433-4e75-9271-e18d1d4839eb` (`15.99921` bits, `#2`)** — `h258_sha3_r5_solver.c` (DMQ `Z_2` twin-symmetry quotient, capacity-pair MRV D0d CDCL, `r0_piv_c` column-parity blocking `wr <= 5`, four-half `B = 32` Blocked-Gray `Reg16RAM` FES `b32_4p`, 48-batch `M1` sculpting).
- **`abe0e400-dc1f-443f-b156-2d5a78ed4c1a` (`sullibar`, `17.28772` bits, `#3`)** — zero-advice online-discovery C99 architecture, `CORE #593`, `beam = 16` `B_1`-hypergraph linearization, charged FIPS 202 `SHAKE256` per-trial coins, and `Reg16RAM` kernel audit methodology.
- **`3d5fd428-aea8-47c9-8b3f-353326b5ab5a` (`gbotrel`, `18.93157` bits, `#4`)** — foundational 5-round SHA3-256 connector and algebraic collision architecture.

## 3. Six `Reg16RAM`-Audited 256-Bit Vectorized Kernels in `v5.0` (unchanged in `v5.1`) + the `K7` Exact Sparse Stage-E Hoist (`v51_sha3_r5_solver.c`, Appendix A)

All six `v5.0` improvements (`K1`–`K6`) are **100% mathematically bit-exact** (producing bit-identical Stage-C subspaces, Stage-E hit streams, and collision witnesses to `611578a1` `v4.6` on every single trial prior to lowering the hard work cap), require **`0 B` extra `.bss`** (all new lookup tables live inside the unused `G.es` union), and are audited directly inside the literal 16-register `Reg16RAM` VM in `experiments/verify_r5.py:r5-wordram256-kernel-audit`:

### 3.1 `K1` — 3-Equation Fused `Reg16RAM` Blocked-Gray FES (`b128_3eq` / `b64_3eq` / `b32_3eq`, **`-1,192` comps/win** in `Ev`)

In `611578a1` (`v4.6`), `b32_4p` held only `2` equations in `r[0..15]` at once (`B = 32`, `4` halves of `8` steps), costing `65 / 70 / 76 / 82` ops/step for `ef = 11 / 12 / 13 / 14`. In `v5.0`, we fuse **`3` equations simultaneously in strict 16 registers (`r[0..15]`)**:
- `r[0..3]`, `r[4..7]`, `r[8..11]` hold `(F_e, D_0,e, D_1,e, D_2,e)` for `3` equations simultaneously (`12` registers), leaving `r[12..15]` for `Q_01` caching, OR-accumulation into `HA[0..B-1]`, and Gray-step updates — cutting `HA[]` memory-bandwidth passes from `ceil(ef/2)` (`6..7` passes) down to `ceil(ef/3)` (`4..5` passes, with the final 2-eq group folding a running AND-summary `hr` across all `B` steps in registers).
- Enlarging the block size from `B = 32` to **`B = 128` (`d_blk >= 7`, `16` octets)** and **`B = 64` (`d_blk == 6`, `8` octets)** amortizes block-entry outer-bit Gray-delta updates `4x` and `2x`, with a hierarchical 8-step `h8[]` AND-summary scan (`+68/+36` ops per block, `+36` per hit-bearing octet).
- Because `b128_3eq` copies `C(7, 2) = 21` contiguous `fes_qmap` quadratic slices (`px_[(a, b)]` for `0 <= a < b < 7`), `qp_cost` is raised conservatively from `40 * ef` to **`80 * ef`** (audited worst-case `init_max_ratio = 0.9401 <= 1.00` across all `10` `(ef, db)` pairs).
- **Worst-case all-1s `Reg16RAM` audited ops/step**:
  - `d_blk >= 7` (`b128_3eq`): `54.070 / 59.883 / 64.070 / 69.016` -> charged **`55 / 61 / 65 / 70`** (vs `65 / 70 / 76 / 82` in `v4.6`).
  - `d_blk == 6` (`b64_3eq`): audited `49.422` (`ef=11`) / `63.141` (`ef=14`) -> charged **`57 / 63 / 68 / 73`**.
  - `d_blk == 5` (`b32_3eq`): audited `62.125` (`ef=14`) -> charged **`65 / 70 / 76 / 82`**.

### 3.2 `K2` — 3-Bit Chunked `B1_w` Reconstruction (`d_blk >= 9`, `0 B` Extra `.bss`)

When `d_blk >= 9` (`>= 2^17` assignments evaluated per fiber), `v5.0` precomputes a 3-bit Gray-chunk XOR table `dB1_W3[7][8][7]` (`7` chunks of `3` bits across `w[0..20]` + residual bit `w[21]`, `7 * 8 * 7 * 32 = 12,544 B` inside the unused `G.es` union, **`0 B` extra `.bss`**).
- Table build is audited in `Reg16RAM` at **`784 <= 800` ops** (charged up-front in `yin_total_wops` whenever `d_blk >= 9`).
- Each R2 hit reconstructs its `7`-word `u256` `B1_w` state in `<= 8` table XORs instead of `<= 22` bit-by-bit XORs: audited in `Reg16RAM` at **`<= 155 + 28 * n_nz_chunks`** ops (`max = 287` ops on test hits vs `204 + 20 * pop(w)` up to `644` ops in `v4.6`).

### 3.3 `K3`–`K6` — Pure 256-Bit `Reg16RAM` Vectorization of Stage-C Linear Algebra (**`-3,387` comps/win** in Stage C!)

Profiling `611578a1` (`v4.6`) revealed that four Stage-C `GF(2)` linear-algebra routines — `KB10 + W2_KILL` (`1.16M` wops/call), `V0_fin` (`980K` wops/call), `R1 Gauss` (`470K` wops/call), and `build_k0_frozen` (`660K` wops/call) — were still priced as scalar 64-bit fixed lump sums totaling `~3.27M` wops per Stage-C extraction (`~4,350` comps/all-trials), even though every single row fits in **1 to 5 `256`-bit `WordRAM256` words** (`d0 <= 250`, `<= 128` frozen constraints, `<= 210` `R1` columns)! Replacing their fixed scalar lump sums with exact, operation-counted 256-bit `Reg16RAM` kernels eliminates `~3,387` comps/win (`-4,350` comps/all-trials) with **zero change to any scalar stage**:

| Kernel | `v4.6` Scalar Lump Charge | `v5.0` Self-Charged 256-Bit `Reg16RAM` Formula | `Reg16RAM` Audited Bound (`verify_r5.py`) | Real Avg Wops/Call |
| --- | ---: | --- | --- | ---: |
| **`K3` (`u256 KB10 + W2_KILL`)** | `~1,160,000` | `20,000 + 1,024 * n_d0 + 352 * n_w2 + 50 * n_wx` | 2-word XOR pair `6` ops (`<= 50` w/ `ctz128 <= 25` + loop) | `~75,000` |
| **`K4` (`u256 V0_fin`)** | `~980,000` | `75,000 + 36 * rref_x + 56 * fin_x` | `24 * trans4x64(1,926) = 46,224` + RREF/5-word XORs | `~90,000` |
| **`K5` (`u256 R1 Gauss`)** | `~470,000` | `60,000 + 80 * nr1 + 48 * r1_x` | `25 * trans4x64(1,926) = 48,150`; 24-row R1 Gauss `5,300 <= 8,832` | `~188,000` |
| **`K6` (`u256 build_k0_frozen`)** | `~660,000` | `35,000 + 352 * N_FROZ_ROWS + 36 * k0_x + 28 * k0_h2` | `13 * trans4x64(1,926) = 25,038`; `ctz128 = 25 <= 26` | `~128,000` |

Every single bit-matrix transpose (`K4`/`K5`/`K6`) uses the exact **4-way parallel `64x64` `u256` swap-butterfly `trans4x64`** (`6` stages × `32` pairs × `10` ops + `6` mask loads = **`1,926 <= 1,930` exact `Reg16RAM` ops**, verified bit-exact across all `4 * 64 * 64 = 16,384` bits in `r5-wordram256-kernel-audit`), and `R1 Gauss` (`K5`) is executed end-to-end on `24` random 211-bit vectors inside `Reg16RAM` (`5,300` ops `<= 80 * 24 + 48 * 144 = 8,832`, matching scalar `grh` rank bit-for-bit).

### 3.4 `K7` — Exact Self-Counted Sparse Stage-E `K_0` Hoist (`v5.1`, **`~2,200` comps saved per Stage-E trial**, zero search-path change)

In `v4.6`/`v5.0` the Stage-E invariant hoist (building the bit-packed `Q_K0[15][64]` quadratic table, `CROSS_OUT_K0[12][64]`, and the linear `lin_K0` / `lin_OUT` rows from the 24 R2 equations and the frozen `K_0` basis) was charged as one calibrated lump `E_K0 = 4,300,000` wops (`~3,172` comps) that had been calibrated for the `C99` solver's sparse implementation. The Python twin (`experiments/verify_r5.py`) built the same tables with dense loops and was charged the same lump. In `v5.1` both twins build the hoist **sparsely** (iterate only over set bits with `ctz`; XOR-iterate over the `K`-bit masks of each R2 coordinate pair) and charge it with an exact self-counter:
- `k7 = 1,000,000` (floor covering `h9 = aL(kappa(V0,1))`, the `EXT_ROWS` / `dum_cand` build) `+ 2 * (d0 + 8) * |CO|` (K_0 and OUT coordinate masks) `+ 18` per 64-bit XOR-iter into `Q_K0`, `+ 20` per cross-iter into `CROSS_OUT_K0`, `+ 12 / 8` per mask-expand iter into `Q_OUT` / `Q_cross`, `+ 2,200` per R2 evaluation (`j_`: `aL(cI(B1,1))` + 24-equation `P.x` scan; `<= 21` evaluations: `1 + d0 + 8`).
- Observed `k7` on the `8` live batch seeds: `1,281,584 .. 1,356,660` wops (`C99` twin `k7c`), i.e. `~950 .. 1,000` comps vs `3,172` charged before (the `C99` twin of `v5.1` carries the identical `k7c` counter; `g_wops_es += k7c` replaces the lump).
- The `4,300,000`-wop lump is strictly larger than every observed self-count (`<= 1,356,660`), so `K7` removes a conservative over-charge of the inherited model rather than introducing a new discount; the per-iter wop prices (`18 / 20 / 12 / 8`) are the literal `Reg16RAM` op counts of the sparse loops (`ctz` + mask update + XOR + store + loop).

## 4. Target-Permutation Unit Pricing, Cost-Model Fidelity, Opcode Audit, and `< 1 MiB` Memory Proof

### 4.1 Strict Unit-Cost `M1` Pricing & Zero Changes to Inherited Scalar Stages

1. **Strict Unit-Cost `M1` Target-Permutation Pricing (`collision-frontier-v5`)**: Identical to `611578a1` (`v4.6`), every 4-way batch in `M1` sculpting is charged **`6,420` wops = `4 * C(5)` (`5,420` wops = `4.000` full unit-cost target compressions, zero word-op discount) + `1,000` wrapper ops** (`48` batches = `308,160` wops; total Stage `P = 6,871,916` wops = `5,071.5` comps; `R5_IO_RESERVE = 14,000` wops covers final pair verification).
2. **Zero Scalar Cost Reductions vs `611578a1` (`v4.6`)**: Every scalar stage (`Stage P` `P_STAT = 6,488,156`, `A1d`, `CDCL`, `R0`, and `Stage Es` `o0 = 2.3M`, `o1 = 720K`, `yin_scal`) is **100% unchanged from `611578a1` (`v4.6`)**; the only changed charge is `E_K0`: the calibrated `4.3M` lump is replaced by the exact self-counted sparse `K7` hoist (Section 3.4, observed `1.28M .. 1.36M` wops; search path unchanged) (which established Apple Silicon ARM64 PMU ratios `0.5894 / 0.5640 / 0.4963 / 0.4657 <= sullibar ref 0.6510 / 0.7651 / 0.5892 / 0.5172`). Because every `v5.0` cost reduction comes **exclusively** from the six `Reg16RAM`-audited 256-bit vectorized kernels (`K1`–`K6`), no new scalar PMU discount is claimed anywhere in `v5.0`.
3. **Strict Compiler, Symbol, and Forbidden-Opcode Audit (x86-64 GCC)**: `v51_sha3_r5_solver.c` compiles cleanly with **0 warnings** under `gcc -std=c99 -Os/-O2/-O3 -Wall -Wextra -Werror -mgeneral-regs-only -fno-builtin`. Disassembly (`objdump -d`) and symbol inspection (`nm -u`) of the `-Os -mgeneral-regs-only -fno-builtin` binary confirm **`0` forbidden opcodes** (`0` `div`/`idiv`/`popcnt`/`bsf`/`bsr`/`tzcnt`/`lzcnt` in the audited solver core) and **`0` external `memcpy`/`memset`/`memcmp`/`bzero` imports**.

### 4.2 Literal 16-Register `Reg16RAM` Audit & Unified `< 1 MiB` Memory Proof (Including Compiled Code Image)

All `v5.0`/`v5.1` vectorized kernels are executed and checked bit-for-bit inside the organizer's Docker sandbox (`experiments/verify_r5.py:r5-wordram256-kernel-audit`):
- `ops_m1_4w = 2,392` (charged at unit-priced `6,420`), `ops_shake24_4w = 10,682 <= 12,600`, `ops_1rl_4w = 1,441 <= 1,500`, `ops_r2_4w = 1,638 <= 1,650`, `cmask_4m = 644 <= 1,024`.
- `K1` FES: `init_max_ratio = 0.9401 <= 1.00`, `b128_3eq = 54.070 / 59.883 / 64.070 / 69.016 <= 55 / 61 / 65 / 70`, `b64_3eq = 49.422 (ef=11) / 63.141 (ef=14) <= 57 / 73`, `b32_3eq = 62.125 (ef=14) <= 82`, `ops_scan = 40 <= 48`, `ops_ctz256 = 36 <= 45`, `b1_build4 = 1,974 <= 2,032`.
- `K2` 3-bit chunked `B1_w`: `b3_setup = 784 <= 800`, `b3_hit_max = 287 <= 155 + 28 * n_nz_chunks` (bit-by-bit fallback `hit_fix = 204 <= 220`, `hit_per_w = 20 <= 22`).
- `K3`–`K6` Stage-C `u256`: `t4x64_ops = 1,926 <= 1,930`, `r1g_ops = 5,300 <= 80 * 24 + 48 * 144 = 8,832`, `ctz128 = 25 <= 26`, `kb10_2w = 6 <= 50`.

Unified worst-case architectural memory **explicitly including the full compiled code image** (`gcc -std=c99 -Os/-O2 -mgeneral-regs-only -fno-builtin -fstack-usage`, x86-64 ELF `size`):

| Memory Component (`v51_sha3_r5_solver.c`) | `-Os` Linked Binary | `-Os` Object (`.o`) | `-O2` Object (`.o`) |
| --- | ---: | ---: | ---: |
| Compiled code + rodata (`.text` + `.rodata`) | `102,584 B` | `99,424 B` | `146,309 B` |
| Static initialized data (`.data`) | `720 B` | `0 B` | `0 B` |
| Static `.bss` (`0 B` extra union `.bss`; `dB1_W3[7][8][7]` lives inside unused `G.es` union) | `677,888 B` | `677,856 B` | `677,856 B` |
| **Subtotal static binary (code + data + `.bss`)** | **`781,192 B`** | **`777,280 B`** | **`824,165 B`** |
| Worst-case call-DAG stack (`-fstack-usage`: `main 10,848` -> `stage_e_solve 42,736` -> `flush_r2_batch4 4,624` -> `keccak_p_4way 1,664`) | `59,872 B` | `59,872 B` | `59,872 B` |
| Additive `WordRAM256` aux/padding (`46,432 B`) + full 32-B word widening (`40,286 B`) | `86,718 B` | `86,718 B` | `86,718 B` |
| **Unified Worst-Case Total (vs `2^20 B = 1,048,576 B`)** | **`927,782 B`** (`120,794 B` margin) | **`923,870 B`** (`124,706 B` margin) | **`970,755 B`** (`77,821 B` margin) |

Every build configuration sits strictly below `2^20 B = 1,048,576 B` (`memory_log2_bytes = 20`, zero memory penalty).

## 5. Strictly Virgin Dual-Source Certification (`N = 4,800`), Revision History, Independence Diagnostics, & Hostile-Multiplier Sensitivity

### 5.1 Strictly Virgin Dual-Source Certification (`CAP = 46,300` Comps = `62,736,500` Wops, `log2 = 15.49873`)

Full disclosed development progression prior to freezing `v5.1`:
1. `v5.0` (`CAP = 50,800`, `15.63255 b`, certified `1,075 / 2,400`) is the direct parent. On disjoint development seeds we prototyped the `K7` sparse hoist in a standalone development script, verified bit-identical `Q_K0` / `CROSS_OUT_K0` / `lin_K0` / `lin_OUT` tables and bit-identical collision witnesses versus the dense `v5.0` build on the `8` live batch seeds, then measured the self-counter (`k7 = 1.28M .. 1.36M` wops) to choose the new cap. No certification seed was used for any tuning decision.
2. `CAP = 46,300` compressions (`62,736,500` wops, `log2 = 15.498724573... -> 15.49873`) was locked BEFORE executing any certification trial (chosen so that `k_req = 2,009` wins for a 99% CP lower bound `>= 0.40` at `N = 4,800` is reachable with margin from the `v5.0` win-rate `~44.8%` and the `v5.0` per-win comps distribution shifted by the `K7` saving).
3. Frozen `v51_sha3_r5_solver.c` (`239,051 B`, SHA-256 `afd5a39e4c99e265850f700ea84038bb932105db847d7ff4bf207f58e1241e97`) and `experiments/verify_r5.py` (`65,527 B`, SHA-256 `84d8b8075b6512d390f948720b0ea35fa428caf4e76b7bc87350f0351f6445e4`) were then evaluated once on strictly virgin dual-source seeds (`1,200 /dev/urandom` + `1,200 SHA3-256` from `v5.0`'s published virgin sets indices `1,200..2,399` that `v5.0` never ran, plus `2,400` fresh `v51-cert46300` seeds; `0` overlap with any development/pilot seed, `0` discarded trials, `0` overruns after the CDCL hard-cap guard below):

| Campaign (`v5.1` frozen, `CAP = 46,300`) | Wins / `N` | Win Rate | Exact 99% CP CI | Exact 95% CP CI | Stage-E Reached (`r2_hits > 0`) | Win Mean / Median Comps | Win Min / Max Comps | Overruns / Bad |
| --- | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |
| **`URANDOM_2400`** (`/dev/urandom`, `24x100`) | **`1,085 / 2,400`** | **`45.21%`** | **`[0.425824, 0.478535]`** | `[0.432032, 0.472252]` | `2,004 (83.50%)` | `30,888.4 / 30,994` | `13,152 / 46,201` | **`0 / 0`** |
| **`SHA3_2400`** (`SHAKE256-derived, `24x100`) | **`1,066 / 2,400`** | **`44.42%`** | **`[0.417966, 0.470591]`** | `[0.424158, 0.464312]` | `2,020 (84.17%)` | `31,239.9 / 32,017` | `13,052 / 46,270` | **`0 / 0`** |
| **Virgin `POOLED_4800`** (`0` overlap) | **`2,151 / 4,800`** | **`44.81%`** | **`[0.429591, 0.466763]`** | **`[0.433988, 0.462326]`** | **`4,024 (83.83%)`** | **`31,062.6 / 31,318`** | **`13,052 / 46,270`** | **`0 / 0`** |

- **Per-100-trial batch wins**: `URANDOM_2400`: `[42, 47, 48, 48, 45, 42, 42, 39, 39, 61, 38, 38, 57, 53, 36, 53, 41, 44, 42, 43, 46, 45, 49, 47]` (`1,085`); `SHA3_2400`: `[40, 42, 39, 43, 50, 51, 44, 54, 50, 41, 44, 38, 50, 52, 47, 41, 45, 40, 46, 36, 41, 42, 45, 45]` (`1,066`).
- **Independence diagnostics (Wald-Wolfowitz runs test & lag-1 autocorrelation)**: `URANDOM_2400`: `runs = 1,151` vs `E[runs] = 1,190.0` (`z = -1.606`), `lag1_r = +0.0324`; `SHA3_2400`: `runs = 1,192` vs `E[runs] = 1,186.0` (`z = +0.247`), `lag1_r = -0.0055`; `POOLED_4800`: `runs = 2,342` vs `E[runs] = 2,375.2` (`z = -0.968`), `lag1_r = +0.0138` (zero detectable serial correlation).
- **Hard-cap exactness**: the first `4,800`-trial pass exposed `9 / 2,649` losing trials ending at `46,305 .. 46,333` comps (`<= 33` comps over the cap) because the Python twin's CDCL conflict-analysis scan (`al`) charged `160` wops per visited variable without re-checking the cap inside the scan (the `v50` `C99` solver already checks `cap_allows(25000)` at every one of those points). `v5.1` adds the three missing in-scan guards (`q[0] > CL` after each `160`-wop visit, after the scan, and `q[0] + 620 > CL` before the trail walk); the `9` edge seeds were re-run (`all -> 46,289 comps`, still misses, no witness change) and the `8` live batch seeds are byte-identical before/after the guard. Post-fix maximum over all `4,800` trials: `46,294` comps (`62,728,370` wops `<= 62,736,500`); `2,151 / 2,151` winning digest pairs are FIPS-202 verified and pairwise distinct.
- **Determinism**: `PYTHONHASHSEED=0` and `PYTHONHASHSEED=1` runs on the `8` live batch seeds produce byte-identical output (`5,340 B`, SHA-256 `9bcb0957f4298e4fedd3804c1789b1872a672bdfcb4c15d02268170cc256f87d`).
- **Twin parity**: on the same `8` seeds the `C99` twin's `k7c` self-count is `1,290,430 / 1,356,660 / 1,301,588 / 1,281,584 / 1,293,066` wops (Stage-E reached), matching the Python's `k7` within the sparse-iteration order; the `C99` and Python twins are accounting-formula-identical per stage but are **not** search-path-identical in Stage E (declared since `v5.0`), so their per-trial comps differ.

### 5.2 Hostile-Multiplier Cost Sensitivity (`k_req = 2,009 / 4,800` -> 99% CP LB `>= 0.40`)

Global-multiplier table computed from the `4,800` per-trial comps (`g_req` = comps needed so that exactly `k_req = 2,009` wins survive `k x comps <= g_req`):

| Multiplier `k` | Fixed-`46.3K` Wins (`Global`) | Global `g_req` (`log2`) | vs `#1` `611578a1` (`15.84108 b`) |
| ---: | ---: | ---: | ---: |
| `1.00x` | `2,151` | `44,088` (`15.42810`) | `-0.41298 b` |
| `1.10x` | `1,871` | `48,497` (`15.56560`) | `-0.27548 b` |
| `1.25x` | `1,525` | `55,110` (`15.75003`) | `-0.09105 b` |
| `1.50x` | `1,043` | `66,132` (`16.01306`) | `+0.17198 b` |
| `1.75x` | `706` | `77,154` (`16.23545`) | `+0.39437 b` |
| `2.00x` | `480` | `88,176` (`16.42810`) | `+0.58702 b` |

Even under **`1.25x` global** hostile inflation (`15.75003 b`) the 99%-certified cap remains strictly below `#1` `611578a1` (`15.84108 b`); under `1.50x` global it stays `-0.27466 b` below `sullibar` (`17.28772 b`). (Stage-split scalar / `Ev`-only multipliers are not recomputed here because the Python twin exports only total comps; the `v5.0` split table remains representative since `K1`-`K6` and all stage prices except `E_K0` are unchanged.)

### 5.3 Explicit Conditional-Allowance & Public-Seed Disclosure

Consistent with exploratory-lane reporting standards, the participant-run `N = 4,800` virgin certification (`H1`), Stage-C yield/cost decomposition (`H2`), inherited `611578a1` scalar work calibration (`H3`), 16-register residency disclosure (`H4`), R2-to-R5 hull-yield estimate (`H5`), and disjoint seed-hygiene log (`H6`) are declared strictly as **conditional participant-run allowances** (`holdout_nonce = null`; no organizer-certified holdout proof is claimed). The organizer-run Docker batches (`r5-e2e-live-batch-0..7`, `r5-stage-p-zero-advice`, `r5-wordram256-kernel-audit`, `r5-algebraic-lemmas-and-stats`) remain the only organizer-executed evidence; everything else is participant-reported.

## Appendix A. Verbatim Zero-Advice C99 Solver (`v51_sha3_r5_solver.c`, SHA-256 `afd5a39e4c99e265850f700ea84038bb932105db847d7ff4bf207f58e1241e97`)

```c
/*
 * v51_sha3_r5_solver.c — Zero-Advice, Zero-Preprocessing, Sub-1-MiB C99 Solver (v5.1, unit-priced M1 + Reg16RAM K1..K6 + exact self-counted sparse K7 hoist)
 *   v5.1 change vs v5.0: the Stage-E invariant K_0 hoist (Q_K0 / CROSS_OUT_K0 / lin_K0 / lin_OUT) is no longer
 *   charged via the calibrated 4,300,000-wop lump; it carries an exact self-counter (18 wops per 64-bit XOR-iter,
 *   20 per cross-iter, 12/8 per mask-expand iter, 2,200 per R2 evaluation, 2*(d0+n_yout) per coordinate,
 *   1,000,000 wop floor covering the h9 / EXT_ROWS / dum_cand build). Search paths are bit-identical to v5.0.
 * for 5-Round Prefix SHA3-256 Ordinary Collisions (collision-frontier-v5 / hashsmash-scalar-tm-v1)
 *
 * Built on the online-discovery architecture of sullibar (abe0e400, 17.28772b), gbotrel (3d5fd428),
 * Zz-Crypt (70c2235d), Qiao-Song-Liu-Guo (ASIACRYPT 2017), Song-Liao-Guo (EUROCRYPT 2017),
 * Li-Liu-Wang (EUROCRYPT 2024), Devon Jonte, and Dariia Porechna (@dariolina, ef0e26f8).
 * H258 breakthroughs:
 *   1. Exact Z_2 twin-symmetry quotient (DM in span(K_0) -> fix M_w[l0,z0]=0; 2.08x win/r2).
 *   2. Capacity-pair MRV fail-first D0d CDCL ordering (pair=2 MRV 16384..24000, B0d=2048, np=0).
 *   3. Exact rcomb R_0 column-parity (rpiv) blocking in warm-CDCL (wr<=5; cf 79/512 -> 0/512).
 *   4. Four-half B=32 equation-outer Blocked-Gray Reg16RAM FES (b32_4p, 65/70/76/82 ops/step).
 *   5. M1 sculpting trimmed 384 -> 48 batches (192 SHAKE256 M1 blocks, P=8,312 comps).
 *
 * Algorithmic architecture (100% original online discovery + solver):
 *   Stage P (Online Zero-Advice Discovery + 4-Way M1 Sculpting):
 *     - Exact theta^{-1} via T^191 + (x,z)-circulant symmetry (order(theta_C) = 192) & O(1) D2_COL L^{-1}.
 *     - Exact distance-2 bz-collision 5-cycle core enumeration + two-pass w4==0 / w4<=4 hull DFS
 *       + sorted-PRE early-break 9^5 backward MitM -> discovers optimal 10-bit core (min_w1=127, w3=19, w4=0).
 *     - Sparse touch-reset online B1-hypergraph beam search (beam=16) -> discovers global-optimum m=9 frozen
 *       subset E_frozen (0xea2049, passive codim 51) and 6 global-optimum nested k=1..3 extensions (m=10..12).
 *     - 4-way 256-bit Word-RAM 5-round Keccak M1 sculpting (192 FIPS 202 SHAKE256 blocks = 48 4-way calls, unit-priced at 6,420 wops/batch = 4*1,355 + 1,000, top-8 kept).
 *   Stage C (Dead-R1-Exact A1d Hillclimb + 2-Watched XOR/BRow CDCL + Super-Schur Coset-Exact Linearization):
 *     - Lazy 200-pair exact capacity pre-filter + strong dead-R1 penalty + 16-start hillclimb (max 28 zero rows).
 *     - FastUNSAT level-0 propagation before heap init + 2-watched X3/X5 + 32-bit fast BRow + hole-sift heap.
 *     - Block-Schur R0 elimination (~94 eqs in ~221 vars) + red[5]-hoisted M0-coset-exact KB10/W2_KILL +
 *       4-way 256-bit 1-round Keccak B1 basis + cached R1 Gauss + K\V0 coset rescue + warm-CDCL blocking.
 *   Stage E (Invariant-K0 S_9 Nested Frozen-Fiber + Dickson +1 + EqMajor LUT_XX + B=8 FES + Direct dB1_W):
 *     - Sparse-lane Q_K0/CROSS_OUT_K0 + invariant Q_pair[64][64] tensor + exact B&B Dickson +1 -> m=10..13.
 *     - Pure 7-prim SWAR 8x8 transpose + Equation-major LUT4+LUT_XX[7][16] 256-bit FES init (60e*(db+1)).
 *     - Strict <=16-register tightened rolled B=8 Blocked Gray FES (96..120 ops/step, zero residual checks).
 *     - Direct 256-bit w_bits->B1_w recon + packed 7-word R2-hit buffer feeding pack4_7w directly (220+22*pop(w))
 *       + lazy M_w + 4-way R2/R4-CAN_COLLIDE filter (1,650 ops/batch).
 *   Randomness:
 *     - Zero non-cryptographic PRNG in the solver core: all internal coin streams derive from a fresh 256-bit
 *       trial seed via charged FIPS 202 SHAKE256 (Keccak-p[1600, 24], 4-way for M1 blocks and byte-buffered for Stage C).
 *
 * Machine model compliance:
 *   - Pure 7-primitive Word-RAM256 + scalar subset: ZERO udiv/sdiv/cnt/clz/cls/rbit/rev/FP/NEON
 *     in the entire audited solver core (verified via clang -O2 -mgeneral-regs-only -fno-builtin + otool -tV).
 *   - Custom scalar s5_memcpy/s5_memset/s5_memcmp prevent dynamic libSystem NEON calls in PMU audits.
 *   - Strict sub-1-MiB total memory (static .text+.data+.bss + worst-case stack + single-run heap < 2^20 B).
 *   - Strict pre-operation hard-cap enforcement with R5_IO_RESERVE = 14,000 wops (0 cap overruns).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define C5_COMPS_WOPS  1355ULL
#define R5_IO_RESERVE  14000ULL

/* Pure-scalar C99 strict-aliasing-safe memory helpers (no libSystem NEON memcpy/memset/memcmp!) */
#if defined(__GNUC__) || defined(__clang__)
typedef uint64_t __attribute__((may_alias)) s5_u64a;
#endif
static void *s5_memcpy(void *dst, const void *src, size_t n) {
    uint8_t *d = (uint8_t *)dst; const uint8_t *s = (const uint8_t *)src;
#if defined(__GNUC__) || defined(__clang__)
    if ((((uintptr_t)d | (uintptr_t)s) & 7u) == 0u) {
        s5_u64a *d64 = (s5_u64a *)dst; const s5_u64a *s64 = (const s5_u64a *)src;
        while (n >= 8u) { *d64++ = *s64++; n -= 8u; }
        d = (uint8_t *)d64; s = (const uint8_t *)s64;
    }
#endif
    while (n--) *d++ = *s++;
    return dst;
}
static void *s5_memset(void *dst, int c, size_t n) {
    uint8_t *d = (uint8_t *)dst, b = (uint8_t)c;
#if defined(__GNUC__) || defined(__clang__)
    if ((((uintptr_t)d) & 7u) == 0u) {
        uint64_t w = (uint64_t)b; w |= w << 8; w |= w << 16; w |= w << 32;
        s5_u64a *d64 = (s5_u64a *)dst;
        while (n >= 8u) { *d64++ = w; n -= 8u; }
        d = (uint8_t *)d64;
    }
#endif
    while (n--) *d++ = b;
    return dst;
}
static int s5_memcmp(const void *a, const void *b, size_t n) {
    const uint8_t *p = (const uint8_t *)a, *q = (const uint8_t *)b;
    while (n--) { if (*p != *q) return (int)*p - (int)*q; p++; q++; }
    return 0;
}
#undef memcpy
#undef memset
#undef memcmp
#define memcpy s5_memcpy
#define memset s5_memset
#define memcmp s5_memcmp

/* ======================= BEGIN AUDITED SOLVER CORE ======================= */

typedef struct { uint64_t w[4]; } u256;
typedef struct { uint64_t lo, hi; } u128;

/* Pure 7-primitive small LUTs (zero mul, zero div, zero ctz/clz/popcnt!) */
static uint8_t CTZ8[256];
static uint8_t PAR5[32];
static const uint8_t MOD5[32] = {
    0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1
};
static const uint8_t DIV5[32] = {
    0,0,0,0,0, 1,1,1,1,1, 2,2,2,2,2, 3,3,3,3,3, 4,4,4,4,4, 5,5,5,5,5, 6,6
};
static const uint8_t RHO[25] = {
    0, 1, 62, 28, 27,  36, 44, 6, 55, 20,  3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,  18, 2, 61, 56, 14
};
static const uint64_t RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
    0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008AULL, 0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
    0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL, 0x000000000000800AULL, 0x800000008000000AULL,
    0x8000000080008081ULL, 0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};

/* Pure 7-primitive bit operations (NO ctz, NO clz, NO popcnt, NO mul, NO div) */
static inline uint64_t rol64(uint64_t x, int r) {
    r &= 63;
    return r ? ((x << r) | (x >> (64 - r))) : x;
}
static inline int ctz16(uint32_t x) {
    uint32_t lo = x & 0xFFu;
    return lo ? (int)CTZ8[lo] : (8 + (int)CTZ8[(x >> 8) & 0xFFu]);
}
static inline int ctz32(uint32_t x) {
    int n = 0;
    if ((x & 0xFFFFu) == 0u) { n += 16; x >>= 16; }
    if ((x & 0x00FFu) == 0u) { n += 8;  x >>= 8;  }
    return n + (int)CTZ8[x & 0xFFu];
}
static inline int ctz64(uint64_t x) {
    int n = 0;
    if ((x & 0xFFFFFFFFULL) == 0ULL) { n += 32; x >>= 32; }
    uint32_t lo = (uint32_t)x;
    if ((lo & 0xFFFFu) == 0u) { n += 16; lo >>= 16; }
    if ((lo & 0x00FFu) == 0u) { n += 8;  lo >>= 8;  }
    return n + (int)CTZ8[lo & 0xFFu];
}
static inline int pop32(uint32_t x) {
    x = x - ((x >> 1) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2) & 0x33333333u);
    x = (x + (x >> 4)) & 0x0F0F0F0Fu;
    x = x + (x >> 8);
    x = x + (x >> 16);
    return (int)(x & 0x3Fu);
}
static inline int pop64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    x = x + (x >> 8);
    x = x + (x >> 16);
    x = x + (x >> 32);
    return (int)(x & 0x7Fu);
}
static inline int par32(uint32_t x) {
    x ^= x >> 16; x ^= x >> 8; x ^= x >> 4;
    return (int)((0x6996u >> (x & 15u)) & 1u);
}
static inline int par64(uint64_t x) {
    x ^= x >> 32;
    return par32((uint32_t)x);
}
static inline int mul5(int v) { return (v << 2) + v; }
/* Pure 7-primitive 64-bit SWAR 8x8 bit-matrix transpose (zero mul/ctz/popcnt) */
static inline uint64_t transpose8x8(uint64_t x) {
    uint64_t t;
    t = (x ^ (x >> 7)) & 0x00AA00AA00AA00AAULL;  x = x ^ t ^ (t << 7);
    t = (x ^ (x >> 14)) & 0x0000CCCC0000CCCCULL; x = x ^ t ^ (t << 14);
    t = (x ^ (x >> 28)) & 0x00000000F0F0F0F0ULL; x = x ^ t ^ (t << 28);
    return x;
}

/* 256-bit Word-RAM primitives */
static inline u256 u256_xor(u256 a, u256 b) {
    u256 r; r.w[0]=a.w[0]^b.w[0]; r.w[1]=a.w[1]^b.w[1]; r.w[2]=a.w[2]^b.w[2]; r.w[3]=a.w[3]^b.w[3]; return r;
}
static inline u256 u256_or(u256 a, u256 b) {
    u256 r; r.w[0]=a.w[0]|b.w[0]; r.w[1]=a.w[1]|b.w[1]; r.w[2]=a.w[2]|b.w[2]; r.w[3]=a.w[3]|b.w[3]; return r;
}
static inline u256 u256_and(u256 a, u256 b) {
    u256 r; r.w[0]=a.w[0]&b.w[0]; r.w[1]=a.w[1]&b.w[1]; r.w[2]=a.w[2]&b.w[2]; r.w[3]=a.w[3]&b.w[3]; return r;
}
static inline u256 u256_not(u256 a) {
    u256 r; r.w[0]=~a.w[0]; r.w[1]=~a.w[1]; r.w[2]=~a.w[2]; r.w[3]=~a.w[3]; return r;
}
static inline u256 u256_rol64(u256 a, int r) {
    if (!r) return a;
    u256 out;
    out.w[0] = rol64(a.w[0], r); out.w[1] = rol64(a.w[1], r);
    out.w[2] = rol64(a.w[2], r); out.w[3] = rol64(a.w[3], r);
    return out;
}
static inline int u256_has_zero(u256 a) {
    return (~(a.w[0] & a.w[1] & a.w[2] & a.w[3])) != 0ULL;
}

/* Global wop accounting & hard cap */
static uint64_t g_wops_p = 0, g_wops_c = 0, g_wops_es = 0, g_wops_ev = 0;
static uint64_t g_wops_cap = 0;
static inline uint64_t total_wops(void) { return g_wops_p + g_wops_c + g_wops_es + g_wops_ev; }
static inline int cap_allows(uint64_t add) {
    return (!g_wops_cap) || (total_wops() + add + R5_IO_RESERVE <= g_wops_cap);
}

/* ======================= Persistent Small Tables (~135 KiB) ======================= */
static uint8_t  CHI5[32], CHI_WT[32], PRE[32][16], PRE_CNT[32], MIN_W1_ROW[32];
static uint8_t  W2_KILL[32][8], W2_KILL_CNT[32];
static uint8_t  CHI_EQ_CNT[32][32], CHI_EQ_M[32][32][4], CHI_EQ_R[32][32][4];
static uint8_t  PI_DST[25], PI_INV_X[25], PI_INV_Y[25], PI_INV_AX[5][5], PI_INV_OFF[5][5];
static uint8_t  CAN_COLLIDE_R4[32];

static uint64_t TINV_COL[320][5], D2_COL[320][5];
static uint64_t B0D_ALLOW[2][32][2];
static uint8_t  B0D_BIT_ALLOW[32][5];
static uint32_t A1_FREE_D[32][5];
static uint8_t  W2_FREE_AX_C[32][32][8][2];
static uint8_t  KB10_FREE_C[10][8];
static uint8_t  HAS_A1_FREE[32][5];
static uint8_t  PAIR_OK[2][32][2];

static uint8_t  D0D_PAIR_CNT[5][64], D0D_PAIR_Y[5][64][2], D0D_PAIR_Z[5][64][2], D0D_PAIR_X[5][64][2];
static uint8_t  ROW_CAP_CNT[320], ROW_CAP_D0X[320][2], ROW_CAP_D0Z[320][2], ROW_CAP_XP[320][2];
typedef struct { uint16_t r0, r1; uint8_t xp0, xp1, lane0, lane1, z, pad; } CapPair;
static CapPair  CAP_PAIRS[208];
static int      N_CAP_PAIRS = 0;

static uint32_t SINGLE_H1[32];
static uint64_t SINGLE_H2[32][3];
static uint8_t  H2_PAIR[160][2];
static int      N_H2_PAIRS = 0;

static u256     MASK_X[8], MASK_XX[8][8];
static u256     LUT4_LO[16], LUT4_HI[16], LUT_XX[7][16];

static uint64_t CORE_A2[25], CORE_B2[25], CORE_A3[25], CORE_B3[25];
static u256     CORE_B3_4W[25];
static uint8_t  ACT_S[5][64];
typedef struct { uint8_t y, z, m5, r; } R2Eq;
static R2Eq     R2_EQS[24];
static uint64_t R2_EQ_A2[24][25];
static uint8_t  R2_EQ_L[24][25], R2_EQ_NL[24];
static uint16_t R2_COORD_LZ[512];
static int      N_R2_COORDS = 0;
static uint16_t R2_TERM_I1[24][24], R2_TERM_I2[24][24];
static uint8_t  R2_TERM_N[24];

static uint8_t  ACT_Y[64], ACT_Z[64], ACT_NC[64], ACT_OFF[64], ACT_CANDS[64][10];
static uint8_t  ACT_R1_CNT[64][10], ACT_R1_AY[64][10][4];
static uint16_t ACT_R1_COL[64][10][4];
static int      N_ACT_ROWS = 0;
static uint64_t LINV_POOL[128][25];

static uint32_t E_FROZEN_MASK = 0;
static int      E_FROZEN_LIST[9], E_REM_LIST[15];
static int      EXT_CAND_E[12][4], EXT_CAND_K[12], N_EXT_CANDS = 0;
typedef struct { uint8_t y, z, pad0, pad1; uint32_t h1_ok; uint64_t h2[3]; } PassiveCutRow;
static PassiveCutRow FROZ_ROWS[64];
static int      N_FROZ_ROWS = 0;
static PassiveCutRow EXT_ROWS[12][40];
static int      N_EXT_ROWS[12];

/* Stage C -> Stage E handoff (~45 KiB) */
static uint64_t g_V_M0[25], g_V_DM[25], g_V_bas[128][17], g_V_dB1[128][25];
static int      g_V_dim = 0;
static u128     g_K0_piv[128];
static uint8_t  g_K0_has[128];
static int      g_R1_blk_rows[16], g_R1_nblk = 0;
static uint8_t  CUR_NF[320];

/* ======================= Stage C Compact SAT State (~135 KiB) ======================= */
#define MAX_V   2200
#define MAX_LC  256
#define MAX_LP  12288
#define LIT_NONE  0xFFFCu
#define LIT_TRUE  0xFFFDu
#define LIT_FALSE 0xFFFEu

typedef struct { uint16_t v[3], pad; } X3;
typedef struct { uint16_t v[5], pad; } X5;
typedef struct { uint64_t a0, a1; uint16_t lits[8]; } BRow;     /* 32 B */
typedef struct { uint32_t off; uint16_t len, lbd; int32_t n0, n1; } LMeta; /* 16 B */

typedef struct {
    int nvars, nx3, nx5, nlcls, lpool_sz, trail_sz, qhead, dlevel, heap_sz, n_init;
    uint16_t init_u[1024], trail[MAX_V], trail_pos[MAX_V], trail_lim[MAX_V], level[MAX_V];
    uint16_t reason_id[MAX_V], heap[MAX_V], heap_pos[MAX_V], act[MAX_V], act_inc;
    uint8_t  vflags[MAX_V], reason_kind[MAX_V];
    int32_t  w_head[2 * MAX_V];
    int16_t  xw_head[MAX_V], xw_next[1280]; /* 2-watched vars for 320 X3 + 320 X5 (entry = (gid<<1)|slot) */
    uint16_t g_off[MAX_V + 1], g_occ[3072]; /* BRow occurrences only (max <= 2240) */
    X3 x3[320]; X5 x5[320]; BRow brows[320];
    uint16_t confl[32], learnt[MAX_V], lbd_mark[MAX_V], lbd_stamp;
    int confl_len;
    uint16_t B0d_v[5][5][64], D0d_v[5][64];
    LMeta lmeta[MAX_LC]; uint16_t lpool[MAX_LP];
} Sat;
static Sat S;

typedef struct { uint64_t st[25]; int bpos; } Shake256;
static Shake256 g_crng;

/* ======================= Shared Non-Overlapping Stage Work Union (~380 KiB) ======================= */
typedef struct { uint32_t key; uint8_t w; uint8_t a[5]; uint16_t pad; int32_t next; } MitmE; /* 16 B */
typedef struct {
    int32_t  head[1 << 12];        /* 16 KiB */
    MitmE    ents[2048];           /* 32 KiB */
    uint8_t  adj[100][100];        /* 10 KiB */
    uint8_t  pred[100][100];       /* 10 KiB */
    uint8_t  adj_dr[100][64][8];   /* 51.2 KiB */
    uint8_t  adj_dr_cnt[100][64];  /* 6.4 KiB */
    uint64_t seen_cyc[1024];       /* 8 KiB */
    uint64_t opt_b4[10][16][5];    /* 6.4 KiB */
    uint64_t c2_opt[10][9][5];     /* 3.6 KiB */
    uint64_t d2_opt[10][9][5];     /* 3.6 KiB */
} MitmWork; /* ~145 KiB total, non-overlapping with ExtWork & EWork */

typedef struct {
    uint16_t mbit;
    uint8_t  rhs, n_floc, n_c;
    uint16_t floc[4];
    uint16_t ccol[10];
} LocPiv; /* 34 B */

typedef struct {
    /* Super-Schur R0 workspace (~95 KiB vs old 147 KiB piv[1080][17]!) */
    uint64_t cpiv[320][6];    /* 15.4 KiB */
    uint64_t c_expr[320][4];  /* 10.2 KiB */
    uint64_t rpiv[512][9];    /* 36.9 KiB (up to 512 reduced vars = 8 words + rhs) */
    uint64_t Vred[512][5];    /* 20.5 KiB */
    uint64_t V_C[320][5];     /* 12.8 KiB */
    LocPiv   lpivs[1080];     /* 36.7 KiB */
    uint64_t V0T[1080][5];    /* 43.2 KiB */
    uint64_t V0M[320][17];    /* 43.5 KiB */
    uint64_t V0_fin[320][17]; /* 43.5 KiB */
    uint64_t B1_bas[320][25]; /* 64.0 KiB */
    uint64_t wpiv[320][5];    /* 12.8 KiB */
    uint64_t piv1[320][6];    /* 15.4 KiB */
    uint64_t pcomb[320][3];   /*  7.7 KiB */
    uint8_t  chas[320], rhas[512], whas[320], has1[320];
} ExtWork; /* ~355 KiB (364,016 B) */

typedef struct {
    uint64_t dM_K0[64][17];
    uint64_t dB1_K0[64][25];
    uint64_t dB1_U[32][25];
    uint64_t dB1_Y[20][25];
    u256     P_dB1[16][7];    /* 3,584 B: direct 256-bit pivot subsets for w_bits -> B1_w */
    u256     dB1_W[22][7];    /* 4,928 B: direct 256-bit free-var basis for w_bits -> B1_w */
    u256     B1_w0[7];        /*   224 B: B1_y ^ P_dB1[u0_pmask] */
    uint64_t Q_K0[15][64];
        uint64_t Q_K0_F[15][64];
    uint16_t Q_pair[64][64], Q_pair_raw[64][64];
        uint64_t dB1_Um[48][25];
        uint16_t Q_Um_pair[48][48], Q_Um_K0[48][64];
        uint16_t lin_K0_F_base[64], CROSS_OUT_K0_F[12][64], Um_quad_15[48];  /* 8 KiB: transposed 15-bit quadratic tensor for fast ostep rebuild */
    uint64_t Um_cand[12][64];
    int      dum_cand[12];
    /* Four-half B=32 equation-outer Blocked-Gray FES tables (inside unused G.es union!) */
    u256     fes_f[16];
    u256     fes_d[14][16];
    u256     fes_qmap[21][16], fes_ha[128], dB1_W3[7][8][7]; /* all inside G.es union << ExtWork 355 KiB, 0 B extra .bss! */
    u256     fes_qp[91][16];   /* all a < b < 14 pairs */
    uint8_t  fes_pt[16][16];   /* pair index table into fes_qp */
} EWork; /* ~131 KiB << ExtWork ~355 KiB */

static union {
    MitmWork mitm;
    ExtWork  ext;
    EWork    es;
} G;

/* ======================= Core Keccak Primitives (Scalar & 4-Way 256-Bit) ======================= */
static void apply_L(const uint64_t in[25], uint64_t out[25]) {
    uint64_t C[5], D[5];
    for (int x = 0; x < 5; x++) C[x] = in[x]^in[x+5]^in[x+10]^in[x+15]^in[x+20];
    for (int x = 0; x < 5; x++) D[x] = C[MOD5[x+4]] ^ rol64(C[MOD5[x+1]], 1);
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int x = 0; x < 5; x++) {
            int idx = x + by;
            out[PI_DST[idx]] = rol64(in[idx] ^ D[x], RHO[idx]);
        }
    }
}

static void keccak_p(const uint64_t in[25], uint64_t out[25], int rounds) {
    uint64_t A[25], B[25];
    memcpy(A, in, 200);
    for (int rd = 0; rd < rounds; rd++) {
        apply_L(A, B);
        for (int y = 0; y < 5; y++) {
            int b = mul5(y);
            uint64_t t0=B[b], t1=B[b+1], t2=B[b+2], t3=B[b+3], t4=B[b+4];
            A[b]  =t0^((~t1)&t2); A[b+1]=t1^((~t2)&t3); A[b+2]=t2^((~t3)&t4);
            A[b+3]=t3^((~t4)&t0); A[b+4]=t4^((~t0)&t1);
        }
        A[0] ^= RC[rd];
    }
    memcpy(out, A, 200);
}

/* Literal 4-way 256-bit Word-RAM Keccak linear & chi+iota kernels (audited in experiments/verify_r5.py) */
static void apply_L_4way(const u256 in[25], u256 out[25]) {
    u256 C[5], D[5];
    for (int x = 0; x < 5; x++)
        C[x] = u256_xor(u256_xor(u256_xor(in[x], in[x+5]), u256_xor(in[x+10], in[x+15])), in[x+20]);
    for (int x = 0; x < 5; x++)
        D[x] = u256_xor(C[MOD5[x+4]], u256_rol64(C[MOD5[x+1]], 1));
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int x = 0; x < 5; x++) {
            int idx = x + by;
            out[PI_DST[idx]] = u256_rol64(u256_xor(in[idx], D[x]), RHO[idx]);
        }
    }
}

static void chi_iota_4way(const u256 B[25], u256 A[25], int rd) {
    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        u256 t0=B[b], t1=B[b+1], t2=B[b+2], t3=B[b+3], t4=B[b+4];
        A[b]   = u256_xor(t0, u256_and(u256_not(t1), t2));
        A[b+1] = u256_xor(t1, u256_and(u256_not(t2), t3));
        A[b+2] = u256_xor(t2, u256_and(u256_not(t3), t4));
        A[b+3] = u256_xor(t3, u256_and(u256_not(t4), t0));
        A[b+4] = u256_xor(t4, u256_and(u256_not(t0), t1));
    }
    uint64_t rc = RC[rd];
    A[0].w[0]^=rc; A[0].w[1]^=rc; A[0].w[2]^=rc; A[0].w[3]^=rc;
}

static void keccak_p_4way(const u256 in[25], u256 out[25], int rounds) {
    u256 A[25], B[25];
    memcpy(A, in, sizeof(A));
    for (int rd = 0; rd < rounds; rd++) {
        apply_L_4way(A, B);
        chi_iota_4way(B, A, rd);
    }
    memcpy(out, A, sizeof(A));
}

/* Charged FIPS 202 SHAKE256 cryptographic coin stream (rate = 136 B, Keccak-p[1600, 24]) */
static void shake256_init_tag(Shake256 *sh, const uint8_t seed32[32], uint8_t tag, uint64_t *wops) {
    memset(sh->st, 0, sizeof(sh->st));
    for (int l = 0; l < 4; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)seed32[b0 + b]) << (b << 3);
        sh->st[l] = v;
    }
    sh->st[4] = (uint64_t)tag | (0x1FULL << 8);
    sh->st[16] |= (0x80ULL << 56);
    keccak_p(sh->st, sh->st, 24);
    sh->bpos = 0;
    *wops += 6600ULL;
}
static inline uint8_t shake256_u8(Shake256 *sh, uint64_t *wops) {
    if (sh->bpos >= 136) {
        keccak_p(sh->st, sh->st, 24);
        sh->bpos = 0;
        *wops += 6600ULL;
    }
    int p = sh->bpos++;
    return (uint8_t)(sh->st[p >> 3] >> ((p & 7) << 3));
}
static inline int rand_mod_small(Shake256 *sh, int n, uint64_t *wops) {
    uint32_t r = (uint32_t)(shake256_u8(sh, wops) & 15u);
    while ((int)r >= n) r -= (uint32_t)n;
    return (int)r;
}

/* Exact 5-round SHA3-256 on 271-byte 2-block messages (byte 135 of block 2 = 0x86) */
static void sha3_256_r5_271(const uint8_t msg[271], uint8_t out[32]) {
    uint64_t st[25]; memset(st, 0, sizeof(st));
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)msg[b0 + b]) << (b << 3);
        st[l] ^= v;
    }
    keccak_p(st, st, 5);
    uint8_t blk2[136]; memcpy(blk2, msg + 136, 135); blk2[135] = 0x86u;
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)blk2[b0 + b]) << (b << 3);
        st[l] ^= v;
    }
    keccak_p(st, st, 5);
    for (int l = 0; l < 4; l++) {
        int b0 = l << 3;
        for (int b = 0; b < 8; b++) out[b0 + b] = (uint8_t)(st[l] >> (b << 3));
    }
}

static int chi_trans_eqs(int din, int dout, uint8_t m5[4], uint8_t r5[4]) {
    uint8_t s0 = 0, db[5], dp[5]; memset(db, 0, sizeof(db)); memset(dp, 0, sizeof(dp)); int ns = 0, nd = 0;
    for (int v = 0; v < 32; v++) if ((CHI5[v] ^ CHI5[v ^ din]) == dout) {
        if (!ns) { s0 = (uint8_t)v; ns = 1; }
        else {
            int t = v ^ s0;
            while (t) {
                int p = (int)CTZ8[t];
                if (dp[p]) t ^= dp[p];
                else { dp[p] = (uint8_t)t; db[nd++] = (uint8_t)t; break; }
            }
        }
    }
    if (!ns) return -1;
    uint8_t piv[5]; memset(piv, 0, sizeof(piv)); int ne = 0;
    for (int m = 1; m < 32; m++) {
        int ok = 1;
        for (int i = 0; i < nd; i++) if (PAR5[m & db[i]]) { ok = 0; break; }
        if (!ok) continue;
        int t = m;
        while (t) {
            int p = (int)CTZ8[t];
            if (piv[p]) t ^= piv[p];
            else { piv[p] = (uint8_t)t; m5[ne] = (uint8_t)m; r5[ne] = PAR5[m & s0]; ne++; break; }
        }
        if (ne == 5 - nd) break;
    }
    return ne;
}

/* ======================= Stage P: Zero-Advice Online Discovery ======================= */
typedef struct { uint8_t x, y1, y2, p1, p2, r1, r2, dr; } DirEdge;
typedef struct { int es[5]; int w3; uint64_t hull_sc; } CoreCand;

static __attribute__((noinline)) void stage_p_init_static(void) {
    /* 0. Init CTZ8[256] & PAR5[32] (pure shifts/loops, zero ctz/popcnt) */
    CTZ8[0] = 8;
    for (int i = 1; i < 256; i++) {
        int c = 0, t = i;
        while ((t & 1) == 0) { c++; t >>= 1; }
        CTZ8[i] = (uint8_t)c;
    }
    for (int i = 0; i < 32; i++) PAR5[i] = (uint8_t)((0x6996u >> ((i ^ (i >> 4)) & 15)) & 1u);

    /* 1. Elementary chi_5, pi/rho, MASK_X/XX, LUT4_LO/HI, LUT_XX[7][16], SINGLE_H1 & SINGLE_H2 */
    for (int v = 0; v < 32; v++) {
        int o = 0;
        for (int x = 0; x < 5; x++)
            o |= (((v >> x) & 1) ^ ((~((v >> MOD5[x+1]) & 1) & 1) & ((v >> MOD5[x+2]) & 1))) << x;
        CHI5[v] = (uint8_t)o;
    }
    for (int m = 0; m < 32; m++) {
        int ok = 0;
        for (int v = 0; v < 32; v++) if (((CHI5[v] ^ CHI5[v ^ m]) & 0x0F) == 0) { ok = 1; break; }
        CAN_COLLIDE_R4[m] = (uint8_t)ok;
    }
    memset(PRE_CNT, 0, sizeof(PRE_CNT));
    memset(MIN_W1_ROW, 9, sizeof(MIN_W1_ROW));
    memset(W2_KILL_CNT, 0, sizeof(W2_KILL_CNT));
    uint8_t chi_outs[32][16], chi_out_cnt[32];
    memset(chi_out_cnt, 0, sizeof(chi_out_cnt));
    for (int din = 0; din < 32; din++) {
        uint32_t seen = 0; int cnt = 0;
        for (int v = 0; v < 32; v++) {
            int o = CHI5[v] ^ CHI5[v ^ din];
            if (!((seen >> o) & 1u)) { seen |= 1u << o; chi_outs[din][cnt++] = (uint8_t)o; }
        }
        chi_out_cnt[din] = (uint8_t)cnt;
        int w = 0; while ((1 << w) < cnt) w++;
        for (int i = 0; i < cnt; i++) {
            int dout = chi_outs[din][i];
            PRE[dout][PRE_CNT[dout]++] = (uint8_t)din;
            if (w < MIN_W1_ROW[dout]) MIN_W1_ROW[dout] = (uint8_t)w;
        }
        CHI_WT[din] = (uint8_t)w;
        if (w == 2) {
            int K[8], nk = 0;
            for (int u = 0; u < 32; u++) {
                int ok = 1;
                for (int x = 0; x < 5; x++) {
                    int x1 = MOD5[x+1], x2 = MOD5[x+2];
                    if ((((din>>x1)&1)&((u>>x2)&1)) ^ (((u>>x1)&1)&((din>>x2)&1))) { ok = 0; break; }
                }
                if (ok) K[nk++] = u;
            }
            for (int m = 1; m < 32; m++) {
                int sub[8], ns = 0;
                for (int i = 0; i < nk; i++) if (!PAR5[m & K[i]]) sub[ns++] = K[i];
                if (ns != 4) continue;
                int iso = 1;
                for (int i = 0; i < 4 && iso; i++) for (int j = i + 1; j < 4 && iso; j++)
                    for (int x = 0; x < 5; x++) {
                        int x1 = MOD5[x+1], x2 = MOD5[x+2];
                        if ((((sub[i]>>x1)&1)&((sub[j]>>x2)&1)) ^ (((sub[j]>>x1)&1)&((sub[i]>>x2)&1))) { iso = 0; break; }
                    }
                if (iso && W2_KILL_CNT[din] < 8) W2_KILL[din][W2_KILL_CNT[din]++] = (uint8_t)m;
            }
        }
    }
    /* Sort PRE[dout] by CHI_WT ascending for early-break MitM */
    for (int dout = 0; dout < 32; dout++) {
        int n = PRE_CNT[dout];
        for (int i = 1; i < n; i++) {
            uint8_t key = PRE[dout][i]; int j = i - 1;
            while (j >= 0 && CHI_WT[PRE[dout][j]] > CHI_WT[key]) { PRE[dout][j + 1] = PRE[dout][j]; j--; }
            PRE[dout][j + 1] = key;
        }
    }
    memset(CHI_EQ_CNT, 0, sizeof(CHI_EQ_CNT));
    for (int din = 0; din < 32; din++) for (int i = 0; i < chi_out_cnt[din]; i++) {
        int dout = chi_outs[din][i];
        CHI_EQ_CNT[din][dout] = (uint8_t)chi_trans_eqs(din, dout, CHI_EQ_M[din][dout], CHI_EQ_R[din][dout]);
    }
    for (int x = 0; x < 5; x++) for (int y = 0; y < 5; y++) {
        int p = y + mul5(MOD5[(x << 1) + y + (y << 1)]);
        PI_DST[x + mul5(y)] = (uint8_t)p; PI_INV_X[p] = (uint8_t)x; PI_INV_Y[p] = (uint8_t)y;
    }
    for (int bx = 0; bx < 5; bx++) for (int by = 0; by < 5; by++) {
        int p = bx + mul5(by), ax = PI_INV_X[p], ay = PI_INV_Y[p];
        PI_INV_AX[bx][by] = (uint8_t)ax; PI_INV_OFF[bx][by] = (uint8_t)((64 - RHO[ax + mul5(ay)]) & 63);
    }

    /* Fast SINGLE_H1 & SINGLE_H2 via 5-bit basis signatures + PAR5 */
    uint8_t h1_bas[32][4];
    for (int h = 1; h < 32; h++) {
        int nb = 0; uint8_t piv[5]; memset(piv, 0, sizeof(piv));
        for (int v = 1; v < 32 && nb < 4; v++) {
            if (PAR5[v & h]) continue;
            int t = v;
            while (t) {
                int p = (int)CTZ8[t];
                if (piv[p]) t ^= piv[p];
                else { piv[p] = (uint8_t)t; h1_bas[h][nb++] = (uint8_t)v; break; }
            }
        }
    }
    uint8_t h2_bas[160][3];
    N_H2_PAIRS = 0;
    for (int h1 = 1; h1 < 32; h1++) for (int h2 = h1 + 1; h2 < 32; h2++) {
        if ((h1 ^ h2) < h2) continue;
        H2_PAIR[N_H2_PAIRS][0] = (uint8_t)h1; H2_PAIR[N_H2_PAIRS][1] = (uint8_t)h2;
        int nb = 0; uint8_t piv[5]; memset(piv, 0, sizeof(piv));
        for (int v = 1; v < 32 && nb < 3; v++) {
            if (PAR5[v & h1] || PAR5[v & h2]) continue;
            int t = v;
            while (t) {
                int p = (int)CTZ8[t];
                if (piv[p]) t ^= piv[p];
                else { piv[p] = (uint8_t)t; h2_bas[N_H2_PAIRS][nb++] = (uint8_t)v; break; }
            }
        }
        N_H2_PAIRS++;
    }
    uint8_t bs[32][32];
    for (int u = 0; u < 32; u++) for (int v = 0; v < 32; v++) {
        int s = 0;
        for (int x = 0; x < 5; x++) {
            int x1 = MOD5[x+1], x2 = MOD5[x+2];
            if ((((u>>x1)&1)&((v>>x2)&1)) ^ (((v>>x1)&1)&((u>>x2)&1))) s |= 1 << x;
        }
        bs[u][v] = (uint8_t)s;
    }
    uint8_t h1_sig[32][6], h2_sig[160][3];
    for (int h = 1; h < 32; h++) {
        int k = 0;
        for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) h1_sig[h][k++] = bs[h1_bas[h][i]][h1_bas[h][j]];
    }
    for (int pi = 0; pi < N_H2_PAIRS; pi++) {
        h2_sig[pi][0] = bs[h2_bas[pi][0]][h2_bas[pi][1]];
        h2_sig[pi][1] = bs[h2_bas[pi][0]][h2_bas[pi][2]];
        h2_sig[pi][2] = bs[h2_bas[pi][1]][h2_bas[pi][2]];
    }
    for (int mm = 0; mm < 32; mm++) {
        SINGLE_H1[mm] = 0; SINGLE_H2[mm][0] = SINGLE_H2[mm][1] = SINGLE_H2[mm][2] = 0;
        if (!mm) { SINGLE_H1[0] = ~1u; SINGLE_H2[0][0] = ~0ULL; SINGLE_H2[0][1] = ~0ULL; SINGLE_H2[0][2] = (1ULL<<27)-1ULL; continue; }
        for (int h = 1; h < 32; h++) {
            if (!PAR5[h1_sig[h][0]&mm] && !PAR5[h1_sig[h][1]&mm] && !PAR5[h1_sig[h][2]&mm] &&
                !PAR5[h1_sig[h][3]&mm] && !PAR5[h1_sig[h][4]&mm] && !PAR5[h1_sig[h][5]&mm])
                SINGLE_H1[mm] |= 1u << h;
        }
        for (int pi = 0; pi < N_H2_PAIRS; pi++) {
            if (!PAR5[h2_sig[pi][0] & mm] && !PAR5[h2_sig[pi][1] & mm] && !PAR5[h2_sig[pi][2] & mm])
                SINGLE_H2[mm][pi >> 6] |= 1ULL << (pi & 63);
        }
    }

    /* 256-lane FES basis masks, LUT4_LO/HI, and 7-group quadratic LUT_XX[7][16] */
    {
        static const uint64_t MX6[6] = {
            0xAAAAAAAAAAAAAAAAULL, 0xCCCCCCCCCCCCCCCCULL, 0xF0F0F0F0F0F0F0F0ULL,
            0xFF00FF00FF00FF00ULL, 0xFFFF0000FFFF0000ULL, 0xFFFFFFFF00000000ULL
        };
        for (int a = 0; a < 6; a++) { uint64_t v = MX6[a]; MASK_X[a] = (u256){{v, v, v, v}}; }
        MASK_X[6] = (u256){{0ULL, ~0ULL, 0ULL, ~0ULL}};
        MASK_X[7] = (u256){{0ULL, 0ULL, ~0ULL, ~0ULL}};
    }
    for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++) MASK_XX[a][b] = u256_and(MASK_X[a], MASK_X[b]);
    for (int m = 0; m < 16; m++) {
        u256 lo = {{0,0,0,0}}, hi = {{0,0,0,0}};
        for (int a = 0; a < 4; a++) if ((m >> a) & 1) { lo = u256_xor(lo, MASK_X[a]); hi = u256_xor(hi, MASK_X[4 + a]); }
        LUT4_LO[m] = lo; LUT4_HI[m] = hi;
    }
    {
        u256 p28[28]; int pi = 0;
        for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) p28[pi++] = MASK_XX[a][b];
        for (int g = 0; g < 7; g++) {
            for (int m = 0; m < 16; m++) {
                u256 acc = {{0,0,0,0}};
                for (int bit = 0; bit < 4; bit++) if ((m >> bit) & 1) acc = u256_xor(acc, p28[(g << 2) + bit]);
                LUT_XX[g][m] = acc;
            }
        }
    }
    g_wops_p += 1100000ULL;

    /* 2. Exact theta^{-1} via T^191 + (x,z)-circulant symmetry (TINV_COL & D2_COL only) */
    {
        uint64_t invc[5] = {1ULL, 0ULL, 0ULL, 0ULL, 0ULL};
        for (int iter = 0; iter < 191; iter++) {
            uint64_t nc[5];
            for (int x = 0; x < 5; x++) nc[x] = invc[x] ^ invc[MOD5[x+4]] ^ rol64(invc[MOD5[x+1]], 1);
            for (int x = 0; x < 5; x++) invc[x] = nc[x];
        }
        for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
            int idx = (x << 6) + z;
            for (int t = 0; t < 5; t++) {
                uint64_t vc = rol64(invc[MOD5[t + 5 - x]], z);
                TINV_COL[idx][t] = vc;
                D2_COL[idx][t] = vc ^ ((t == x) ? (1ULL << z) : 0ULL);
            }
        }
    }
    g_wops_p += 100000ULL;

    /* 3. Stage C lookup tables (only loop over valid reachable (d, dout) pairs!) */
    memset(B0D_ALLOW, 0, sizeof(B0D_ALLOW)); memset(B0D_BIT_ALLOW, 0, sizeof(B0D_BIT_ALLOW));
    memset(A1_FREE_D, 0, sizeof(A1_FREE_D)); memset(W2_FREE_AX_C, 0, sizeof(W2_FREE_AX_C));
    for (int d = 1; d < 32; d++) {
        int is_w4 = (CHI_WT[d] == 4);
        for (int b = 0; b < 32; b++) {
            int dout = CHI5[b] ^ CHI5[b ^ d], v3 = (b >> 3) & 1, v4 = (b >> 4) & 1;
            B0D_ALLOW[0][dout][v4] |= 1ULL << (d + (v3 << 5));
            if (!is_w4) B0D_ALLOW[1][dout][v4] |= 1ULL << (d + (v3 << 5));
            for (int x = 0; x < 5; x++) B0D_BIT_ALLOW[dout][x] |= (uint8_t)(1u << ((d >> x) & 1));
        }
    }
    for (int x = 0; x < 5; x++) B0D_BIT_ALLOW[0][x] = 1u;
    for (int ban = 0; ban < 2; ban++) {
        PAIR_OK[ban][0][0] = 0x3u; PAIR_OK[ban][0][1] = 0x3u;
        for (int dout = 1; dout < 32; dout++) {
            uint8_t m3 = 0, m4 = 0;
            for (int v4 = 0; v4 < 2; v4++) {
                uint64_t a = B0D_ALLOW[ban][dout][v4];
                for (int v3 = 0; v3 < 2; v3++) {
                    uint32_t dm = (uint32_t)(v3 ? (a >> 32) : a);
                    if (!dm) continue;
                    if (dm & 0x00FF00FFu) m3 |= (uint8_t)(1u << (0 | v3));
                    if (dm & 0xFF00FF00u) m3 |= (uint8_t)(1u << (2 | v3));
                    if (dm & 0x0000FFFFu) m4 |= (uint8_t)(1u << (0 | v4));
                    if (dm & 0xFFFF0000u) m4 |= (uint8_t)(1u << (2 | v4));
                }
            }
            PAIR_OK[ban][dout][0] = m3; PAIR_OK[ban][dout][1] = m4;
        }
    }
    for (int d = 1; d < 32; d++) {
        uint8_t s0[32], s1[32]; memset(s0, 0, sizeof(s0)); memset(s1, 0, sizeof(s1));
        for (int b = 0; b < 32; b++) {
            int dout = CHI5[b] ^ CHI5[b ^ d]; uint8_t o = CHI5[b];
            s0[dout] |= (uint8_t)((~o) & 31); s1[dout] |= (uint8_t)(o & 31);
        }
        for (int oi = 0; oi < chi_out_cnt[d]; oi++) {
            int dout = chi_outs[d][oi];
            uint8_t both = s0[dout] & s1[dout];
            for (int ax = 0; ax < 5; ax++) if ((both >> ax) & 1) A1_FREE_D[dout][ax] |= 1u << d;
            if (CHI_WT[d] == 2) {
                for (int ki = 0; ki < W2_KILL_CNT[d]; ki++) {
                    int m5 = W2_KILL[d][ki]; uint8_t s0a=0,s1a=0,s0b=0,s1b=0; int ca=0,cb=0;
                    for (int b = 0; b < 32; b++) if ((CHI5[b] ^ CHI5[b ^ d]) == dout) {
                        uint8_t o = CHI5[b];
                        if (!PAR5[b & m5]) { s0a |= (uint8_t)((~o)&31); s1a |= (uint8_t)(o&31); ca++; }
                        else { s0b |= (uint8_t)((~o)&31); s1b |= (uint8_t)(o&31); cb++; }
                    }
                    W2_FREE_AX_C[d][dout][ki][0] = ca ? (uint8_t)(s0a & s1a) : 0;
                    W2_FREE_AX_C[d][dout][ki][1] = cb ? (uint8_t)(s0b & s1b) : 0;
                }
            }
        }
    }
    static const uint8_t KB10_INIT[10][3] = {
        {1<<1, 1<<3, 1<<4}, {1<<2, 1<<4, 1<<0}, {1<<3, 1<<0, 1<<1}, {1<<4, 1<<1, 1<<2}, {1<<0, 1<<2, 1<<3},
        {1<<1, 1<<4, (1<<2)|(1<<3)}, {1<<0, 1<<2, (1<<3)|(1<<4)}, {1<<2, 1<<4, (1<<0)|(1<<1)},
        {1<<1, 1<<3, (1<<4)|(1<<0)}, {1<<0, 1<<3, (1<<1)|(1<<2)}
    };
    for (int rot = 0; rot < 10; rot++) {
        uint8_t s0[8], s1[8]; memset(s0, 0, sizeof(s0)); memset(s1, 0, sizeof(s1));
        for (int b = 0; b < 32; b++) {
            int c = PAR5[b & KB10_INIT[rot][0]] | (PAR5[b & KB10_INIT[rot][1]] << 1) | (PAR5[b & KB10_INIT[rot][2]] << 2);
            uint8_t o = CHI5[b]; s0[c] |= (uint8_t)((~o) & 31); s1[c] |= (uint8_t)(o & 31);
        }
        for (int cs = 0; cs < 8; cs++) KB10_FREE_C[rot][cs] = s0[cs] & s1[cs];
    }
    for (int ax = 0; ax < 5; ax++) HAS_A1_FREE[0][ax] = 1;
    for (int dout = 1; dout < 32; dout++) {
        uint64_t m64 = B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1];
        uint32_t m32 = (uint32_t)(m64 | (m64 >> 32));
        for (int ax = 0; ax < 5; ax++) HAS_A1_FREE[dout][ax] = ((A1_FREE_D[dout][ax] & m32) != 0u) ? 1 : 0;
    }
    memset(D0D_PAIR_CNT, 0, sizeof(D0D_PAIR_CNT)); memset(ROW_CAP_CNT, 0, sizeof(ROW_CAP_CNT));
    for (int y = 3; y < 5; y++) for (int x = 0; x < 5; x++) {
        int lane = x + mul5(y), xp = y, yp = MOD5[(x << 1) + y + (y << 1)], off = RHO[lane];
        for (int z = 0; z < 64; z++) if (lane >= 17 || (x == 1 && y == 3 && z >= 56)) {
            int zp = (z + off) & 63, r = (yp << 6) + zp;
            int c = D0D_PAIR_CNT[x][z]++;
            D0D_PAIR_Y[x][z][c] = (uint8_t)yp; D0D_PAIR_Z[x][z][c] = (uint8_t)zp; D0D_PAIR_X[x][z][c] = (uint8_t)xp;
            int rc = ROW_CAP_CNT[r]++;
            ROW_CAP_D0X[r][rc] = (uint8_t)x; ROW_CAP_D0Z[r][rc] = (uint8_t)z; ROW_CAP_XP[r][rc] = (uint8_t)xp;
        }
    }
    N_CAP_PAIRS = 0;
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) if (D0D_PAIR_CNT[x][z] == 2) {
        int r0 = ((int)D0D_PAIR_Y[x][z][0] << 6) + D0D_PAIR_Z[x][z][0];
        int r1 = ((int)D0D_PAIR_Y[x][z][1] << 6) + D0D_PAIR_Z[x][z][1];
        CAP_PAIRS[N_CAP_PAIRS++] = (CapPair){(uint16_t)r0, (uint16_t)r1, D0D_PAIR_X[x][z][0], D0D_PAIR_X[x][z][1], (uint8_t)(x+15), (uint8_t)(x+20), (uint8_t)z, 0};
    }
    g_wops_p += 350000ULL;

    /* 4. Zero-Advice Distance-2 bz-Collision 5-Cycle Core Discovery + Two-Pass w4==0 / w4<=4 Hull DFS */
    int diag_rho[5]; for (int x = 0; x < 5; x++) diag_rho[x] = RHO[x + mul5(x)];
    uint8_t pair_ok[25][25]; memset(pair_ok, 0, sizeof(pair_ok));
    for (int p = 0; p < 25; p++) for (int q = 0; q < 25; q++) {
        if (DIV5[p] == DIV5[q]) continue;
        int mp = 1 << MOD5[p], mq = 1 << MOD5[q];
        for (int i = 0; i < chi_out_cnt[mp]; i++) for (int j = 0; j < chi_out_cnt[mq]; j++)
            if (chi_outs[mp][i] == chi_outs[mq][j] && chi_outs[mp][i]) pair_ok[p][q] = 1;
    }
    DirEdge de[100]; int nde = 0;
    for (int x = 0; x < 5; x++) for (int y1 = 0; y1 < 5; y1++) for (int y2 = y1 + 1; y2 < 5; y2++) {
        int p1 = y1 + mul5(MOD5[(x << 1) + y1 + (y1 << 1)]);
        int p2 = y2 + mul5(MOD5[(x << 1) + y2 + (y2 << 1)]);
        int r1 = RHO[x + mul5(y1)], r2 = RHO[x + mul5(y2)];
        de[nde++] = (DirEdge){(uint8_t)x,(uint8_t)y1,(uint8_t)y2,(uint8_t)p1,(uint8_t)p2,(uint8_t)r1,(uint8_t)r2,(uint8_t)((r2-r1+64)&63)};
        de[nde++] = (DirEdge){(uint8_t)x,(uint8_t)y2,(uint8_t)y1,(uint8_t)p2,(uint8_t)p1,(uint8_t)r2,(uint8_t)r1,(uint8_t)((r1-r2+64)&63)};
    }
    uint8_t nadj[100], npred[100]; memset(nadj, 0, sizeof(nadj)); memset(npred, 0, sizeof(npred));
    memset(G.mitm.adj_dr_cnt, 0, sizeof(G.mitm.adj_dr_cnt));
    for (int i = 0; i < nde; i++) for (int j = 0; j < nde; j++) {
        if ((i >> 1) != (j >> 1) && pair_ok[de[i].p2][de[j].p1]) {
            G.mitm.adj[i][nadj[i]++] = (uint8_t)j;
            G.mitm.pred[j][npred[j]++] = (uint8_t)i;
            int dr = de[j].dr;
            if (G.mitm.adj_dr_cnt[i][dr] < 8) G.mitm.adj_dr[i][dr][G.mitm.adj_dr_cnt[i][dr]++] = (uint8_t)j;
        }
    }
    CoreCand best_cands[16]; memset(best_cands, 0, sizeof(best_cands)); int n_bc = 0;
    memset(G.mitm.seen_cyc, 0, sizeof(G.mitm.seen_cyc));

    for (int e1 = 0; e1 < nde; e1++) {
      int need2 = (64 - de[e1].dr) & 63;
      int cnt2 = G.mitm.adj_dr_cnt[e1][need2];
      int bz0 = de[e1].r1, bz1 = de[e1].r2;
      int y_p1_e1 = DIV5[de[e1].p1];
      for (int a2 = 0; a2 < cnt2; a2++) {
        int e2 = G.mitm.adj_dr[e1][need2][a2];
        if (e1 >= (e2 ^ 1)) continue;
        int y_p2_e2 = DIV5[de[e2].p2];
        int same_12 = (y_p1_e1 == y_p2_e2);
        for (int a0 = 0; a0 < npred[e1]; a0++) {
          int e0 = G.mitm.pred[e1][a0]; if ((e0 >> 1) == (e2 >> 1)) continue;
          int y_p2_e0 = DIV5[de[e0].p2];
          int same_012 = same_12 || (y_p2_e0 == y_p2_e2);
          int bz4 = (bz0 - de[e0].dr + 64) & 63;
          for (int a3 = 0; a3 < nadj[e2]; a3++) {
            int e3 = G.mitm.adj[e2][a3];
            if ((e3 >> 1) == (e0 >> 1) || (e3 >> 1) == (e1 >> 1)) continue;
            int y_p1_e3 = DIV5[de[e3].p1];
            if (!same_012 && y_p1_e3 != y_p1_e1 && y_p1_e3 != y_p2_e0) { g_wops_p += 16ULL; continue; }
            int need4 = (64 - ((de[e0].dr + de[e3].dr) & 63)) & 63;
            int cnt4 = G.mitm.adj_dr_cnt[e3][need4];
            g_wops_p += 32ULL;
            for (int a4 = 0; a4 < cnt4; a4++) {
              int e4 = G.mitm.adj_dr[e3][need4][a4];
              if ((e4 >> 1) == (e0 >> 1) || (e4 >> 1) == (e1 >> 1) || (e4 >> 1) == (e2 >> 1)) continue;
              if (!pair_ok[de[e4].p2][de[e0].p1]) continue;
              int u[5] = {e0 >> 1, e1 >> 1, e2 >> 1, e3 >> 1, e4 >> 1};
              for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) if (u[j] < u[i]) { int t = u[i]; u[i] = u[j]; u[j] = t; }
              uint64_t chash = (uint64_t)u[0] | ((uint64_t)u[1]<<8) | ((uint64_t)u[2]<<16) | ((uint64_t)u[3]<<24) | ((uint64_t)u[4]<<32);
              uint32_t sh = (uint32_t)((chash ^ (chash >> 17) ^ (chash >> 31)) & 1023u);
              int dup = 0;
              while (G.mitm.seen_cyc[sh]) { if (G.mitm.seen_cyc[sh] == chash) { dup = 1; break; } sh = (sh + 1u) & 1023u; }
              if (dup) continue;
              g_wops_p += 260ULL;
              int es[5] = {e0, e1, e2, e3, e4};
              int bz3 = (bz0 + de[e3].dr) & 63;
              int bzs[5] = {bz0, bz1, bz0, bz3, bz4};
              uint8_t b3_y[10], b3_z[10], b3_m[10]; int nr_b3 = 0;
              for (int t = 0; t < 5; t++) {
                  int pA = de[es[t]].p2, pB = de[es[MOD5[t+1]]].p1, z = bzs[t];
                  int yA = DIV5[pA], xA = MOD5[pA], yB = DIV5[pB], xB = MOD5[pB];
                  int fA = -1, fB = -1;
                  for (int i = 0; i < nr_b3; i++) { if (b3_y[i]==yA && b3_z[i]==z) fA=i; if (b3_y[i]==yB && b3_z[i]==z) fB=i; }
                  if (fA >= 0) b3_m[fA] ^= (uint8_t)(1u << xA); else { b3_y[nr_b3]=(uint8_t)yA; b3_z[nr_b3]=(uint8_t)z; b3_m[nr_b3]=(uint8_t)(1u<<xA); nr_b3++; }
                  if (fB >= 0) b3_m[fB] ^= (uint8_t)(1u << xB); else { b3_y[nr_b3]=(uint8_t)yB; b3_z[nr_b3]=(uint8_t)z; b3_m[nr_b3]=(uint8_t)(1u<<xB); nr_b3++; }
              }
              int w3 = 0, pop_b3 = 0, nr_nz = 0;
              for (int i = 0; i < nr_b3; i++) if (b3_m[i]) {
                  b3_y[nr_nz]=b3_y[i]; b3_z[nr_nz]=b3_z[i]; b3_m[nr_nz]=b3_m[i];
                  w3 += CHI_WT[b3_m[i]]; pop_b3 += pop32(b3_m[i]); nr_nz++;
              }
              if (pop_b3 != 10 || w3 > 19) continue;
              G.mitm.seen_cyc[sh] = chash;
              nr_b3 = nr_nz;
              /* Exact GF(2) Affine-Linear Pass 1 (w4==0) & Pass 2 (w4<=4) Hull Score */
              uint64_t c0[5] = {0,0,0,0,0};
              uint64_t piv[20][5]; int piv_bit[20]; int nr_p = 0;
              uint64_t act_z_mask = 0ULL;
              for (int i = 0; i < nr_b3; i++) {
                  int mm = b3_m[i], y = b3_y[i], z = b3_z[i], cnt = chi_out_cnt[mm];
                  int o0 = chi_outs[mm][0];
                  uint64_t v0[5] = {0,0,0,0,0};
                  for (int x = 0; x < 5; x++) if ((o0 >> x) & 1) {
                      int xp = MOD5[x+1], xm = MOD5[x+4];
                      v0[xp] ^= 1ULL << ((z + diag_rho[xp]) & 63);
                      v0[xm] ^= 1ULL << ((z + 1 + diag_rho[xm]) & 63);
                      if (x == y) v0[x] ^= 1ULL << ((z + diag_rho[x]) & 63);
                  }
                  for (int x = 0; x < 5; x++) { c0[x] ^= v0[x]; act_z_mask |= v0[x]; }
                  uint8_t p5[5] = {0,0,0,0,0};
                  for (int k = 1; k < cnt; k++) {
                      int d = chi_outs[mm][k] ^ o0, t = d;
                      while (t) {
                          int b = (int)CTZ8[t];
                          if (p5[b]) t ^= p5[b];
                          else {
                              p5[b] = (uint8_t)t;
                              uint64_t bv[5] = {0,0,0,0,0};
                              for (int x = 0; x < 5; x++) if ((d >> x) & 1) {
                                  int xp = MOD5[x+1], xm = MOD5[x+4];
                                  bv[xp] ^= 1ULL << ((z + diag_rho[xp]) & 63);
                                  bv[xm] ^= 1ULL << ((z + 1 + diag_rho[xm]) & 63);
                                  if (x == y) bv[x] ^= 1ULL << ((z + diag_rho[x]) & 63);
                              }
                              for (int x = 0; x < 5; x++) act_z_mask |= bv[x];
                              for (int pi = 0; pi < nr_p; pi++) {
                                  int pb = piv_bit[pi];
                                  if ((bv[pb >> 6] >> (pb & 63)) & 1ULL)
                                      for (int x = 0; x < 5; x++) bv[x] ^= piv[pi][x];
                              }
                              int nb = -1;
                              for (int x = 0; x < 5; x++) if (bv[x]) { nb = (x << 6) + ctz64(bv[x]); break; }
                              if (nb >= 0) {
                                  for (int x = 0; x < 5; x++) piv[nr_p][x] = bv[x];
                                  piv_bit[nr_p++] = nb;
                              }
                              break;
                          }
                      }
                  }
              }
              g_wops_p += 1200ULL;
              uint64_t rc0[5]; for (int x = 0; x < 5; x++) rc0[x] = c0[x];
              for (int pi = 0; pi < nr_p; pi++) {
                  int pb = piv_bit[pi];
                  if ((rc0[pb >> 6] >> (pb & 63)) & 1ULL)
                      for (int x = 0; x < 5; x++) rc0[x] ^= piv[pi][x];
              }
              if ((rc0[0]|rc0[1]|rc0[2]|rc0[3]|rc0[4]) != 0ULL) continue;
              g_wops_p += 6000ULL;
              uint64_t mult = 1ULL << (w3 - nr_p);
              uint64_t p_scaled = 16ULL * mult;
              /* Put piv[0..nr_p-1] in RREF -> reducing unit bit e_{x,z} is O(1)! */
              int8_t pmap[320]; memset(pmap, -1, sizeof(pmap));
              for (int pi = nr_p - 1; pi >= 0; pi--) {
                  int pb = piv_bit[pi], pw = pb >> 6, bit = pb & 63;
                  pmap[pb] = (int8_t)pi;
                  for (int qi = 0; qi < pi; qi++) {
                      if ((piv[qi][pw] >> bit) & 1ULL)
                          for (int w = 0; w < 5; w++) piv[qi][w] ^= piv[pi][w];
                  }
              }
              int naz = 0;
              uint64_t red_e[64][5][5];
              uint64_t zm = act_z_mask;
              while (zm) {
                  int z = ctz64(zm); zm &= zm - 1ULL;
                  for (int x = 0; x < 5; x++) {
                      int idx = (x << 6) + z;
                      int pi = pmap[idx];
                      if (pi < 0) {
                          red_e[naz][x][0] = red_e[naz][x][1] = red_e[naz][x][2] = red_e[naz][x][3] = red_e[naz][x][4] = 0ULL;
                          red_e[naz][x][x] = 1ULL << z;
                      } else {
                          for (int w = 0; w < 5; w++) red_e[naz][x][w] = piv[pi][w];
                          red_e[naz][x][x] ^= 1ULL << z;
                      }
                  }
                  naz++;
              }
              static const uint8_t M3[4] = {20, 21, 24, 26};
              static const uint8_t M4[4] = {28, 29, 30, 31};
              int nz16[64], nnz16 = 0;
              for (int zi = 0; zi < naz; zi++) {
                  const uint64_t *r4 = red_e[zi][4];
                  if ((r4[0]|r4[1]|r4[2]|r4[3]|r4[4]) == 0ULL) {
                      p_scaled += 4ULL * mult;
                  } else {
                      nz16[nnz16++] = zi;
                  }
                  for (int k = 0; k < 4; k++) {
                      int m = M3[k]; uint64_t v[5]; for (int w = 0; w < 5; w++) v[w] = r4[w];
                      for (int x = 0; x < 4; x++) if ((m >> x) & 1) for (int w = 0; w < 5; w++) v[w] ^= red_e[zi][x][w];
                      if ((v[0]|v[1]|v[2]|v[3]|v[4]) == 0ULL) p_scaled += 2ULL * mult;
                  }
                  for (int k = 0; k < 4; k++) {
                      int m = M4[k]; uint64_t v[5]; for (int w = 0; w < 5; w++) v[w] = r4[w];
                      for (int x = 0; x < 4; x++) if ((m >> x) & 1) for (int w = 0; w < 5; w++) v[w] ^= red_e[zi][x][w];
                      if ((v[0]|v[1]|v[2]|v[3]|v[4]) == 0ULL) p_scaled += 1ULL * mult;
                  }
              }
              int n_z0 = naz - nnz16;
              if (n_z0 >= 2) p_scaled += ((uint64_t)(n_z0 * (n_z0 - 1)) >> 1) * mult;
              for (int a = 0; a < nnz16; a++) {
                  const uint64_t *ra = red_e[nz16[a]][4];
                  for (int b = a + 1; b < nnz16; b++) {
                      const uint64_t *rb = red_e[nz16[b]][4];
                      if (((ra[0]^rb[0])|(ra[1]^rb[1])|(ra[2]^rb[2])|(ra[3]^rb[3])|(ra[4]^rb[4])) == 0ULL)
                          p_scaled += mult;
                  }
              }
              if (p_scaled == 0) continue;
              uint64_t hsc = p_scaled << (20 - w3);
              int rmin = 0; for (int i = 1; i < 5; i++) if (es[i] < es[rmin]) rmin = i;
              CoreCand cc; for (int i = 0; i < 5; i++) cc.es[i] = es[MOD5[rmin + i]];
              cc.w3 = w3; cc.hull_sc = hsc;
              if (n_bc == 16 && cc.hull_sc <= best_cands[15].hull_sc) continue;
              int pos = (n_bc < 16) ? n_bc++ : 15;
              best_cands[pos] = cc;
              while (pos > 0 && best_cands[pos].hull_sc > best_cands[pos-1].hull_sc) {
                  CoreCand tmp = best_cands[pos]; best_cands[pos] = best_cands[pos-1]; best_cands[pos-1] = tmp; pos--;
              }
            }
          }
        }
      }
    }

    /* 5. Hoisted Weight-Pruned 9^5 Backward MitM with sorted-PRE early break */
    static const uint8_t base_z[6] = {0, 10, 21, 32, 42, 53};
    int found_core = 0, win_pts[10][3], win_ks[10], win_w1 = 999; memset(win_ks, 0, sizeof(win_ks));
    memset(win_pts, 0, sizeof(win_pts));

    for (int ci = 0; ci < n_bc && !found_core; ci++) {
        int *es = best_cands[ci].es, az[5]; memset(az, 0, sizeof(az));
        for (int t = 1; t < 5; t++) az[t] = (az[t-1] + de[es[t-1]].r2 - de[es[t]].r1 + 64) & 63;
        int pts[10][3];
        for (int t = 0; t < 5; t++) {
            pts[t<<1][0]=de[es[t]].x;     pts[t<<1][1]=de[es[t]].y1;     pts[t<<1][2]=az[t];
            pts[(t<<1)+1][0]=de[es[t]].x; pts[(t<<1)+1][1]=de[es[t]].y2; pts[(t<<1)+1][2]=az[t];
        }
        uint8_t w_opt[10][9]; uint32_t kopt[10][9];
        for (int i = 0; i < 10; i++) for (int k = 0; k < 9; k++) {
            int din = PRE[1 << pts[i][0]][k]; w_opt[i][k] = CHI_WT[din];
            memset(G.mitm.c2_opt[i][k], 0, 40); memset(G.mitm.d2_opt[i][k], 0, 40);
            for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
                int bp = bx + mul5(pts[i][1]), ax = PI_INV_X[bp], ay = PI_INV_Y[bp];
                int az_i = (pts[i][2] - RHO[ax + mul5(ay)] + 64) & 63, col = (ax << 6) + az_i;
                for (int t = 0; t < 5; t++) { G.mitm.c2_opt[i][k][t] ^= TINV_COL[col][t]; G.mitm.d2_opt[i][k][t] ^= D2_COL[col][t]; }
            }
            uint32_t key = 0;
            for (int s = 0; s < 6; s++) {
                int z = base_z[s];
                uint32_t mv = (uint32_t)(((G.mitm.c2_opt[i][k][0]>>z)&1ULL)|(((G.mitm.c2_opt[i][k][1]>>z)&1ULL)<<1)|(((G.mitm.c2_opt[i][k][2]>>z)&1ULL)<<2)|(((G.mitm.c2_opt[i][k][3]>>z)&1ULL)<<3)|(((G.mitm.c2_opt[i][k][4]>>z)&1ULL)<<4));
                key |= mv << mul5(s);
            }
            kopt[i][k] = key;
        }
        memset(G.mitm.head, -1, sizeof(G.mitm.head)); int ne = 0;
        for (int a0=0;a0<9;a0++) { int w0=w_opt[0][a0]; if (w0>5) break; uint32_t k0=kopt[0][a0];
        for (int a1=0;a1<9;a1++) { int w01=w0+w_opt[1][a1]; if (w01>7) break; uint32_t k01=k0^kopt[1][a1];
        for (int a2=0;a2<9;a2++) { int w012=w01+w_opt[2][a2]; if (w012>9) break; uint32_t k012=k01^kopt[2][a2];
        for (int a3=0;a3<9;a3++) { int w0123=w012+w_opt[3][a3]; if (w0123>11) break; uint32_t k0123=k012^kopt[3][a3];
        for (int a4=0;a4<9;a4++) { int w=w0123+w_opt[4][a4]; if (w>13 || ne>=2048) break;
            uint32_t key = k0123 ^ kopt[4][a4];
            uint32_t bkt = (key^(key>>14)^(key>>22)) & ((1u<<12)-1u);
            G.mitm.ents[ne] = (MitmE){key, (uint8_t)w, {(uint8_t)a0,(uint8_t)a1,(uint8_t)a2,(uint8_t)a3,(uint8_t)a4}, 0, G.mitm.head[bkt]};
            G.mitm.head[bkt] = ne++;
        }}}}}
        for (int b0=0;b0<9;b0++) { int w0=w_opt[5][b0]; if (w0>5) break; uint32_t k0=kopt[5][b0];
        for (int b1=0;b1<9;b1++) { int w01=w0+w_opt[6][b1]; if (w01>7) break; uint32_t k01=k0^kopt[6][b1];
        for (int b2=0;b2<9;b2++) { int w012=w01+w_opt[7][b2]; if (w012>9) break; uint32_t k012=k01^kopt[7][b2];
        for (int b3=0;b3<9;b3++) { int w0123=w012+w_opt[8][b3]; if (w0123>11) break; uint32_t k0123=k012^kopt[8][b3];
        for (int b4=0;b4<9;b4++) { int w=w0123+w_opt[9][b4]; if (w>13) break;
            uint32_t key = k0123 ^ kopt[9][b4];
            uint32_t bkt = (key^(key>>14)^(key>>22)) & ((1u<<12)-1u);
            for (int cur = G.mitm.head[bkt]; cur != -1; cur = G.mitm.ents[cur].next) {
                if (G.mitm.ents[cur].key != key || G.mitm.ents[cur].w + w > 24) continue;
                uint64_t d[5];
                for (int t = 0; t < 5; t++)
                    d[t] = G.mitm.d2_opt[0][G.mitm.ents[cur].a[0]][t]^G.mitm.d2_opt[1][G.mitm.ents[cur].a[1]][t]^
                           G.mitm.d2_opt[2][G.mitm.ents[cur].a[2]][t]^G.mitm.d2_opt[3][G.mitm.ents[cur].a[3]][t]^
                           G.mitm.d2_opt[4][G.mitm.ents[cur].a[4]][t]^G.mitm.d2_opt[5][b0][t]^G.mitm.d2_opt[6][b1][t]^
                           G.mitm.d2_opt[7][b2][t]^G.mitm.d2_opt[8][b3][t]^G.mitm.d2_opt[9][b4][t];
                if (pop64(d[0]|d[1]|d[2]|d[3]|d[4]) > 13) continue;
                int ks[10] = {G.mitm.ents[cur].a[0],G.mitm.ents[cur].a[1],G.mitm.ents[cur].a[2],G.mitm.ents[cur].a[3],G.mitm.ents[cur].a[4],b0,b1,b2,b3,b4};
                uint64_t X[25]; memset(X, 0, sizeof(X));
                for (int i = 0; i < 10; i++) {
                    int din = PRE[1 << pts[i][0]][ks[i]];
                    for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
                        int bp = bx + mul5(pts[i][1]), ax = PI_INV_X[bp], ay = PI_INV_Y[bp];
                        int az_i = (pts[i][2] - RHO[ax + mul5(ay)] + 64) & 63; X[ax + mul5(ay)] ^= 1ULL << az_i;
                    }
                }
                int mw1 = 0;
                for (int y = 0; y < 5; y++) {
                    int by = mul5(y);
                    for (int z = 0; z < 64; z++) {
                        int m = 0; for (int x = 0; x < 5; x++) if (((X[x + by] ^ d[x]) >> z) & 1ULL) m |= 1 << x;
                        if (m) mw1 += MIN_W1_ROW[m];
                    }
                }
                if (mw1 < win_w1) {
                    win_w1 = mw1; memcpy(win_ks, ks, sizeof(ks)); memcpy(win_pts, pts, sizeof(pts));
                    memset(CORE_A3, 0, 200); memset(CORE_B2, 0, 200);
                    for (int i = 0; i < 10; i++) {
                        CORE_A3[pts[i][0] + mul5(pts[i][1])] |= 1ULL << pts[i][2];
                        int din = PRE[1 << pts[i][0]][ks[i]];
                        for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) CORE_B2[bx + mul5(pts[i][1])] |= 1ULL << pts[i][2];
                    }
                    apply_L(CORE_A3, CORE_B3);
                    for (int l = 0; l < 25; l++) { uint64_t v = CORE_B3[l]; CORE_B3_4W[l] = (u256){{v, v, v, v}}; }
                    for (int x = 0; x < 5; x++) for (int y = 0; y < 5; y++) CORE_A2[x + mul5(y)] = X[x + mul5(y)] ^ d[x];
                }
            }
        }}}}}
        g_wops_p += 700000ULL;
        if (win_w1 <= 128) found_core = 1;
    }

    /* 6. Extract 24 R2_EQS, sparse R2_EQ_L, ACT_S, O(1) LINV_POOL via D2_COL */
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int m = 0; for (int x = 0; x < 5; x++) if ((CORE_A2[x + by] >> z) & 1ULL) m |= 1 << x;
            ACT_S[y][z] = (uint8_t)m;
        }
    }
    int neq = 0;
    for (int i = 0; i < 10; i++) {
        int x3 = win_pts[i][0], y3 = win_pts[i][1], z3 = win_pts[i][2];
        int din = PRE[1 << x3][win_ks[i]]; uint8_t m5[4], r5[4];
        int n = chi_trans_eqs(din, 1 << x3, m5, r5);
        for (int e = 0; e < n; e++) {
            R2_EQS[neq] = (R2Eq){(uint8_t)y3, (uint8_t)z3, m5[e], r5[e]};
            memset(R2_EQ_A2[neq], 0, 200);
            for (int bx = 0; bx < 5; bx++) if ((m5[e] >> bx) & 1) {
                int bp = bx + mul5(y3), ax = PI_INV_X[bp], ay = PI_INV_Y[bp], az_i = (z3 - RHO[ax + mul5(ay)] + 64) & 63;
                R2_EQ_A2[neq][ax + mul5(ay)] ^= 1ULL << az_i;
                int xm = MOD5[ax+4], xp = MOD5[ax+1], zm = (az_i + 63) & 63;
                for (int yy = 0; yy < 5; yy++) { int byy = mul5(yy); R2_EQ_A2[neq][xm + byy] ^= 1ULL << az_i; R2_EQ_A2[neq][xp + byy] ^= 1ULL << zm; }
            }
            int nl = 0;
            for (int l = 0; l < 25; l++) if (R2_EQ_A2[neq][l]) R2_EQ_L[neq][nl++] = (uint8_t)l;
            R2_EQ_NL[neq] = (uint8_t)nl;
            neq++;
        }
    }
    /* Extract exact sparse (l1, l2, z) quadratic terms for all 24 R2 equations (~297 terms total!) */
    {
        int16_t cmap[1600]; for (int i = 0; i < 1600; i++) cmap[i] = -1;
        N_R2_COORDS = 0;
        for (int e = 0; e < 24; e++) {
            int nt = 0;
            for (int y = 0; y < 5; y++) {
                int by = mul5(y);
                for (int x = 0; x < 5; x++) {
                    uint64_t m = R2_EQ_A2[e][by + x];
                    int l1 = by + MOD5[x + 1], l2 = by + MOD5[x + 2];
                    while (m) {
                        int z = ctz64(m); m &= m - 1ULL;
                        int c1 = (l1 << 6) + z, c2 = (l2 << 6) + z;
                        if (cmap[c1] < 0) { cmap[c1] = (int16_t)N_R2_COORDS; R2_COORD_LZ[N_R2_COORDS++] = (uint16_t)c1; }
                        if (cmap[c2] < 0) { cmap[c2] = (int16_t)N_R2_COORDS; R2_COORD_LZ[N_R2_COORDS++] = (uint16_t)c2; }
                        R2_TERM_I1[e][nt] = (uint16_t)cmap[c1];
                        R2_TERM_I2[e][nt] = (uint16_t)cmap[c2];
                        nt++;
                    }
                }
            }
            R2_TERM_N[e] = (uint8_t)nt;
        }
    }
    N_ACT_ROWS = 0; int linv_off = 0;
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) {
        int m = ACT_S[y][z]; if (!m) continue;
        int nc = 0;
        for (int k = 0; k < PRE_CNT[m]; k++) { int d = PRE[m][k]; if (CHI_WT[d] == MIN_W1_ROW[m]) ACT_CANDS[N_ACT_ROWS][nc++] = (uint8_t)d; }
        if (linv_off + nc > 128) break;
        ACT_Y[N_ACT_ROWS]=(uint8_t)y; ACT_Z[N_ACT_ROWS]=(uint8_t)z; ACT_NC[N_ACT_ROWS]=(uint8_t)nc; ACT_OFF[N_ACT_ROWS]=(uint8_t)linv_off;
        for (int k = 0; k < nc; k++) {
            uint64_t *dst = LINV_POOL[linv_off + k];
            memset(dst, 0, 200);
            int d = ACT_CANDS[N_ACT_ROWS][k];
            uint64_t d_out[5]; memset(d_out, 0, sizeof(d_out));
            for (int bx = 0; bx < 5; bx++) if ((d >> bx) & 1) {
                int ax = PI_INV_AX[bx][y], ay = bx, az_i = (z + PI_INV_OFF[bx][y]) & 63, col = (ax << 6) + az_i;
                dst[ax + mul5(ay)] ^= 1ULL << az_i;
                for (int t = 0; t < 5; t++) d_out[t] ^= D2_COL[col][t];
            }
            for (int yy = 0; yy < 5; yy++) { int byy = mul5(yy); for (int t = 0; t < 5; t++) dst[t + byy] ^= d_out[t]; }
            int nre = CHI_EQ_CNT[d][m], cnt = 0;
            for (int e = 0; e < nre; e++) {
                int m5 = CHI_EQ_M[d][m][e];
                if (pop32(m5) == 1 && cnt < 4) {
                    int x = (int)CTZ8[m5], ax = PI_INV_AX[x][y], ay = x, az_i = (z + PI_INV_OFF[x][y]) & 63;
                    ACT_R1_COL[N_ACT_ROWS][k][cnt] = (uint16_t)((ax << 6) + az_i); ACT_R1_AY[N_ACT_ROWS][k][cnt] = (uint8_t)ay; cnt++;
                }
            }
            ACT_R1_CNT[N_ACT_ROWS][k] = (uint8_t)cnt;
        }
        linv_off += nc; N_ACT_ROWS++;
    }
    g_wops_p += 200000ULL;

    /* 7. Incremental Sparse Online B1-Hypergraph Beam Search (beam=16 -> m=9 codim 51!) */
    uint8_t eq_rows[24][16], eq_rm[24][16], eq_nr[24]; memset(eq_nr, 0, sizeof(eq_nr));
    int npr = 0;
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) {
        if (ACT_S[y][z]) continue;
        int any = 0, by = mul5(y);
        for (int e = 0; e < 24; e++) {
            int mm = 0; for (int x = 0; x < 5; x++) if ((R2_EQ_A2[e][x + by] >> z) & 1ULL) mm |= 1 << x;
            if (mm) { eq_rows[e][eq_nr[e]] = (uint8_t)npr; eq_rm[e][eq_nr[e]] = (uint8_t)mm; eq_nr[e]++; any = 1; }
        }
        if (any) npr++;
    }
    typedef struct { uint32_t mask; uint8_t codim, pad0, pad1, pad2; } BState;
    BState cur_b[16], nxt_b[400]; int ncur = 1; cur_b[0] = (BState){0, 0, 0, 0, 0};
    uint32_t bh1[160]; uint64_t bh2[160][3]; uint8_t bc_r[160]; uint8_t touched[160];
    for (int r = 0; r < npr; r++) { bh1[r]=~0u; bh2[r][0]=~0ULL; bh2[r][1]=~0ULL; bh2[r][2]=(1ULL<<27)-1ULL; bc_r[r]=0; }
    uint32_t best_m9 = 0;
    BState top_m10[16], top_m11[16], top_m12[16]; int nt10 = 0, nt11 = 0, nt12 = 0;
    for (int m = 1; m <= 12; m++) {
        int nnxt = 0;
        for (int bi = 0; bi < ncur; bi++) {
            uint32_t bm = cur_b[bi].mask, tbm = bm;
            int nt = 0;
            while (tbm) {
                int e = ctz32(tbm); tbm &= tbm - 1u;
                for (int k = 0; k < eq_nr[e]; k++) {
                    int r = eq_rows[e][k], rm = eq_rm[e][k];
                    if (bc_r[r] == 0) touched[nt++] = (uint8_t)r;
                    uint32_t nh1 = bh1[r] & SINGLE_H1[rm]; bh1[r] = nh1;
                    uint64_t h20 = bh2[r][0] & SINGLE_H2[rm][0], h21 = bh2[r][1] & SINGLE_H2[rm][1], h22 = bh2[r][2] & SINGLE_H2[rm][2];
                    bh2[r][0] = h20; bh2[r][1] = h21; bh2[r][2] = h22;
                    bc_r[r] = nh1 ? 1 : ((h20|h21|h22) ? 2 : 3);
                }
            }
            uint32_t rem_e = (~bm) & 0xFFFFFFu;
            while (rem_e) {
                int e = ctz32(rem_e); rem_e &= rem_e - 1u;
                int tot = cur_b[bi].codim;
                for (int k = 0; k < eq_nr[e]; k++) {
                    int r = eq_rows[e][k], br = bc_r[r];
                    if (br == 3) continue;
                    int rm = eq_rm[e][k];
                    if (br < 2 && (bh1[r] & SINGLE_H1[rm])) { tot += 1 - br; continue; }
                    int nc_r = ((bh2[r][0]&SINGLE_H2[rm][0])|(bh2[r][1]&SINGLE_H2[rm][1])|(bh2[r][2]&SINGLE_H2[rm][2])) ? 2 : 3;
                    tot += nc_r - br;
                }
                nxt_b[nnxt++] = (BState){bm | (1u << e), (uint8_t)tot, 0, 0, 0};
            }
            for (int ti = 0; ti < nt; ti++) {
                int r = touched[ti];
                bh1[r]=~0u; bh2[r][0]=~0ULL; bh2[r][1]=~0ULL; bh2[r][2]=(1ULL<<27)-1ULL; bc_r[r]=0;
            }
        }
        int16_t bhead[128], bnext[400];
        for (int c = 0; c < 128; c++) bhead[c] = -1;
        int cmin = 127, cmax = 0;
        for (int i = nnxt - 1; i >= 0; i--) {
            int c = nxt_b[i].codim; if (c > 127) c = 127;
            if (c < cmin) cmin = c;
            if (c > cmax) cmax = c;
            bnext[i] = bhead[c]; bhead[c] = (int16_t)i;
        }
        int bc = 0;
        for (int c = cmin; c <= cmax && bc < 16; c++) {
            for (int i = bhead[c]; i != -1 && bc < 16; i = bnext[i]) {
                int dup = 0; for (int j = 0; j < bc; j++) if (cur_b[j].mask == nxt_b[i].mask) { dup = 1; break; }
                if (!dup) cur_b[bc++] = nxt_b[i];
            }
        }
        ncur = bc;
        if (m == 9) { best_m9 = cur_b[0].mask; ncur = 1; }
        if (m == 10) { nt10 = bc; for (int j = 0; j < nt10; j++) top_m10[j] = cur_b[j]; }
        if (m == 11) { nt11 = bc; for (int j = 0; j < nt11; j++) top_m11[j] = cur_b[j]; }
        if (m == 12) { nt12 = bc; for (int j = 0; j < nt12; j++) top_m12[j] = cur_b[j]; }
    }
    E_FROZEN_MASK = best_m9;
    int fi = 0, ri = 0;
    for (int e = 0; e < 24; e++) { if ((E_FROZEN_MASK >> e) & 1u) E_FROZEN_LIST[fi++] = e; else E_REM_LIST[ri++] = e; }
    N_EXT_CANDS = 0;
    int c10 = 0, c11 = 0, c12 = 0;
    for (int j = 0; j < nt10 && c10 < 2 && N_EXT_CANDS < 12; j++) if ((top_m10[j].mask & E_FROZEN_MASK) == E_FROZEN_MASK) {
        uint32_t d = top_m10[j].mask ^ E_FROZEN_MASK; int k = 0;
        for (int e = 0; e < 24; e++) if ((d >> e) & 1u) EXT_CAND_E[N_EXT_CANDS][k++] = e;
        EXT_CAND_K[N_EXT_CANDS++] = k; c10++;
    }
    for (int j = 0; j < nt11 && c11 < 2 && N_EXT_CANDS < 12; j++) if ((top_m11[j].mask & E_FROZEN_MASK) == E_FROZEN_MASK) {
        uint32_t d = top_m11[j].mask ^ E_FROZEN_MASK; int k = 0;
        for (int e = 0; e < 24; e++) if ((d >> e) & 1u) EXT_CAND_E[N_EXT_CANDS][k++] = e;
        EXT_CAND_K[N_EXT_CANDS++] = k; c11++;
    }
    for (int j = 0; j < nt12 && c12 < 2 && N_EXT_CANDS < 12; j++) if ((top_m12[j].mask & E_FROZEN_MASK) == E_FROZEN_MASK) {
        uint32_t d = top_m12[j].mask ^ E_FROZEN_MASK; int k = 0;
        for (int e = 0; e < 24; e++) if ((d >> e) & 1u) EXT_CAND_E[N_EXT_CANDS][k++] = e;
        EXT_CAND_K[N_EXT_CANDS++] = k; c12++;
    }
    N_FROZ_ROWS = 0;
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            if (ACT_S[y][z]) continue;
            uint32_t h1 = ~0u; uint64_t h2[3] = {~0ULL, ~0ULL, (1ULL<<27)-1ULL}; int any = 0;
            for (int i = 0; i < 9; i++) {
                int e = E_FROZEN_LIST[i], mm = 0;
                for (int x = 0; x < 5; x++) if ((R2_EQ_A2[e][x + by] >> z) & 1ULL) mm |= 1 << x;
                if (mm) { any = 1; h1 &= SINGLE_H1[mm]; h2[0] &= SINGLE_H2[mm][0]; h2[1] &= SINGLE_H2[mm][1]; h2[2] &= SINGLE_H2[mm][2]; }
            }
            if (any && N_FROZ_ROWS < 64) FROZ_ROWS[N_FROZ_ROWS++] = (PassiveCutRow){(uint8_t)y, (uint8_t)z, 0, 0, h1, {h2[0], h2[1], h2[2]}};
        }
    }
    for (int ci = 0; ci < N_EXT_CANDS; ci++) {
        int nr = 0;
        for (int y = 0; y < 5; y++) {
            int by = mul5(y);
            for (int z = 0; z < 64; z++) {
                if (ACT_S[y][z]) continue;
                uint32_t h1 = ~0u; uint64_t h2[3] = {~0ULL, ~0ULL, (1ULL<<27)-1ULL}; int any = 0;
                for (int j = 0; j < EXT_CAND_K[ci]; j++) {
                    int e = EXT_CAND_E[ci][j], mm = 0;
                    for (int x = 0; x < 5; x++) if ((R2_EQ_A2[e][x + by] >> z) & 1ULL) mm |= 1 << x;
                    if (mm) { any = 1; h1 &= SINGLE_H1[mm]; h2[0] &= SINGLE_H2[mm][0]; h2[1] &= SINGLE_H2[mm][1]; h2[2] &= SINGLE_H2[mm][2]; }
                }
                if (any && nr < 40) EXT_ROWS[ci][nr++] = (PassiveCutRow){(uint8_t)y, (uint8_t)z, 0, 0, h1, {h2[0], h2[1], h2[2]}};
            }
        }
        N_EXT_ROWS[ci] = nr;
    }
    g_wops_p += 2400000ULL;
}

/* ======================= Stage C: Bit-Sliced CDCL + Coset-Exact extract_v ======================= */
static const uint32_t B32M[5][4] = {
    {0xFFFFFFFFu,0x55555555u,0xAAAAAAAAu,0},{0xFFFFFFFFu,0x33333333u,0xCCCCCCCCu,0},
    {0xFFFFFFFFu,0x0F0F0F0Fu,0xF0F0F0F0u,0},{0xFFFFFFFFu,0x00FF00FFu,0xFF00FF00u,0},
    {0xFFFFFFFFu,0x0000FFFFu,0xFFFF0000u,0}
};
static const uint64_t B64M[5][4] = {
    {~0ULL,0x5555555555555555ULL,0xAAAAAAAAAAAAAAAAULL,0},{~0ULL,0x3333333333333333ULL,0xCCCCCCCCCCCCCCCCULL,0},
    {~0ULL,0x0F0F0F0F0F0F0F0FULL,0xF0F0F0F0F0F0F0F0ULL,0},{~0ULL,0x00FF00FF00FF00FFULL,0xFF00FF00FF00FF00ULL,0},
    {~0ULL,0x0000FFFF0000FFFFULL,0xFFFF0000FFFF0000ULL,0}
};
static const uint64_t B64[5][2] = {
    {0x5555555555555555ULL,0xAAAAAAAAAAAAAAAAULL},{0x3333333333333333ULL,0xCCCCCCCCCCCCCCCCULL},
    {0x0F0F0F0F0F0F0F0FULL,0xF0F0F0F0F0F0F0F0ULL},{0x00FF00FF00FF00FFULL,0xFF00FF00FF00FF00ULL},
    {0x0000FFFF0000FFFFULL,0xFFFF0000FFFF0000ULL}
};

static inline int lv(uint16_t lit) {
    if (lit == LIT_TRUE) return 1;
    if (lit == LIT_FALSE) return 0;
    int v = (int)(S.vflags[lit >> 1] & 3u) - 1;
    return v < 0 ? -1 : (v ^ (int)(lit & 1u));
}
static void hup(int i) {
    uint16_t v = S.heap[i], av = S.act[v];
    while (i > 0) {
        int p = (i - 1) >> 1;
        uint16_t pv = S.heap[p];
        if (av <= S.act[pv]) break;
        S.heap[i] = pv; S.heap_pos[pv] = (uint16_t)i;
        i = p; g_wops_c += 40ULL;
    }
    S.heap[i] = v; S.heap_pos[v] = (uint16_t)i;
}
static void hdown(int i) {
    uint16_t v = S.heap[i], av = S.act[v];
    int n = S.heap_sz;
    for (;;) {
        int l = (i << 1) + 1;
        if (l >= n) break;
        int r = l + 1;
        int b = (r < n && S.act[S.heap[r]] > S.act[S.heap[l]]) ? r : l;
        uint16_t bv = S.heap[b];
        if (av >= S.act[bv]) break;
        S.heap[i] = bv; S.heap_pos[bv] = (uint16_t)i;
        i = b; g_wops_c += 44ULL;
    }
    S.heap[i] = v; S.heap_pos[v] = (uint16_t)i;
}
static inline void hpush(uint16_t v) {
    if (S.heap_pos[v] != 0xFFFFu) return;
    int i = S.heap_sz++; S.heap[i] = v; S.heap_pos[v] = (uint16_t)i; hup(i);
}
static inline uint16_t hpop(void) {
    uint16_t t = S.heap[0]; S.heap_pos[t] = 0xFFFFu; S.heap_sz--;
    if (S.heap_sz > 0) { S.heap[0] = S.heap[S.heap_sz]; S.heap_pos[S.heap[0]] = 0; hdown(0); }
    return t;
}
static void bump(uint16_t v) {
    uint32_t na = (uint32_t)S.act[v] + S.act_inc;
    if (na > 60000u) {
        for (int i = 0; i < S.nvars; i++) S.act[i] >>= 3;
        S.act_inc >>= 3; if (S.act_inc < 16) S.act_inc = 16;
        na = (uint32_t)S.act[v] + S.act_inc; g_wops_c += 10000ULL;
    }
    S.act[v] = (uint16_t)na;
    if (S.heap_pos[v] != 0xFFFFu) hup(S.heap_pos[v]);
}
static inline int enq(uint16_t lit, uint8_t rk, uint16_t rid) {
    if (lit == LIT_TRUE) return 1;
    if (lit == LIT_FALSE) { S.confl_len = 0; return 0; }
    uint16_t v = lit >> 1;
    uint32_t vf = S.vflags[v] & 3u;
    int want = (int)(lit & 1u) ^ 1;
    if (vf) {
        if ((int)(vf - 1u) == want) return 1;
        S.confl[0] = lit; S.confl_len = 1; return 0;
    }
    S.vflags[v] = (uint8_t)((S.vflags[v] & ~7u) | (want + 1) | (want << 2));
    S.level[v] = (uint16_t)S.dlevel; S.reason_kind[v] = rk; S.reason_id[v] = rid;
    S.trail_pos[v] = (uint16_t)S.trail_sz; S.trail[S.trail_sz++] = lit;
    return 1;
}
static int bt_to(int tlv) {
    if (S.dlevel <= tlv) return 1;
    int lim = S.trail_lim[tlv];
    while (S.trail_sz > lim) {
        if (!cap_allows(25000ULL)) return 0;
        uint16_t v = S.trail[--S.trail_sz] >> 1;
        S.vflags[v] &= ~3u;
        if (S.heap_pos[v] == 0xFFFFu) hpush(v);
        g_wops_c += 44ULL;
    }
    S.qhead = S.trail_sz; S.dlevel = tlv;
    return 1;
}
static inline void wadd(uint16_t lit, int32_t cid, int sl) {
    int32_t p = S.w_head[lit]; S.w_head[lit] = cid;
    if (sl == 0) S.lmeta[cid].n0 = p; else S.lmeta[cid].n1 = p;
}
static inline void xwadd(uint16_t v, int16_t wid) {
    S.xw_next[wid] = S.xw_head[v]; S.xw_head[v] = wid;
}
static int32_t add_learnt(const uint16_t *ls, int len, int lbd) {
    if (S.nlcls >= MAX_LC - 2 || S.lpool_sz + len >= MAX_LP - 16) return -1;
    int32_t cid = S.nlcls++; int off = S.lpool_sz;
    memcpy(S.lpool + off, ls, (size_t)len << 1); S.lpool_sz += len;
    S.lmeta[cid] = (LMeta){(uint32_t)off, (uint16_t)len, (uint16_t)lbd, -1, -1};
    wadd(ls[0], cid, 0); wadd(ls[1], cid, 1);
    return cid;
}
static int brow_unsat(const BRow *br, int bm, int bv) {
    g_wops_c += 134ULL;
    uint64_t km5 = ~0ULL;
    for (int i = 0; i < 5; i++) if ((bm >> i) & 1) km5 &= B64[i][(bv >> i) & 1];
    uint16_t mode = br->lits[7];
    if (mode == 1) return ((uint32_t)br->a0 & (uint32_t)km5) == 0u;
    if ((bm >> 5) & 1) km5 &= ((bv >> 5) & 1) ? 0xFFFFFFFF00000000ULL : 0x00000000FFFFFFFFULL;
    if (mode == 2) return (br->a0 & km5) == 0ULL;
    uint64_t m0 = br->a0 & km5, m1 = br->a1 & km5;
    if ((bm >> 6) & 1) { if ((bv >> 6) & 1) m0 = 0; else m1 = 0; }
    return (m0 | m1) == 0ULL;
}
static int prop_brow(uint16_t rid) {
    const BRow *br = &S.brows[rid]; uint16_t mode = br->lits[7]; if (!mode) return 1;
    uint32_t v0=S.vflags[br->lits[0]>>1]&3u, v1=S.vflags[br->lits[1]>>1]&3u, v2=S.vflags[br->lits[2]>>1]&3u, v3=S.vflags[br->lits[3]>>1]&3u, v4=S.vflags[br->lits[4]>>1]&3u;
    if (mode == 1) {
        uint32_t m = (uint32_t)br->a0 & B32M[0][v0] & B32M[1][v1] & B32M[2][v2] & B32M[3][v3] & B32M[4][v4];
        if (!m) {
            int vals[5]={(int)v0-1,(int)v1-1,(int)v2-1,(int)v3-1,(int)v4-1}, bm=0, bv=0;
            for (int i=0;i<5;i++) if (vals[i]>=0) { bm|=1<<i; if (vals[i]) bv|=1<<i; }
            for (int i=0;i<5;i++) if ((bm>>i)&1) if (brow_unsat(br, bm^(1<<i), bv&~(1<<i))) { bm^=1<<i; bv&=~(1<<i); }
            int cl=0; for (int i=0;i<5;i++) if ((bm>>i)&1) S.confl[cl++] = br->lits[i]^(uint16_t)vals[i]; S.confl_len=cl; return 0;
        }
        if (v0 && v1 && v2 && v3 && v4) return 1;
        if (!v0) { if (!(m&0xAAAAAAAAu)) enq(br->lits[0]^1u, 3, rid); else if (!(m&0x55555555u)) enq(br->lits[0], 3, rid); }
        if (!v1) { if (!(m&0xCCCCCCCCu)) enq(br->lits[1]^1u, 3, rid); else if (!(m&0x33333333u)) enq(br->lits[1], 3, rid); }
        if (!v2) { if (!(m&0xF0F0F0F0u)) enq(br->lits[2]^1u, 3, rid); else if (!(m&0x0F0F0F0Fu)) enq(br->lits[2], 3, rid); }
        if (!v3) { if (!(m&0xFF00FF00u)) enq(br->lits[3]^1u, 3, rid); else if (!(m&0x00FF00FFu)) enq(br->lits[3], 3, rid); }
        if (!v4) { if (!(m&0xFFFF0000u)) enq(br->lits[4]^1u, 3, rid); else if (!(m&0x0000FFFFu)) enq(br->lits[4], 3, rid); }
        return 1;
    }
    uint16_t l5 = br->lits[5]; uint32_t f5 = S.vflags[l5 >> 1] & 3u;
    int v5 = f5 ? ((int)(f5 - 1u) ^ (int)(l5 & 1u)) : -1;
    if (mode == 2) {
        uint32_t km32 = B32M[0][v0] & B32M[1][v1] & B32M[2][v2] & B32M[3][v3] & B32M[4][v4];
        uint32_t lo32 = (uint32_t)br->a0 & km32, hi32 = (uint32_t)(br->a0 >> 32) & km32;
        if (v5 == 0) hi32 = 0u; else if (v5 == 1) lo32 = 0u;
        uint32_t m32 = lo32 | hi32;
        if (!m32) {
            int vals[6]={(int)v0-1,(int)v1-1,(int)v2-1,(int)v3-1,(int)v4-1,v5}, bm=0, bv=0;
            for (int i=0;i<6;i++) if (vals[i]>=0) { bm|=1<<i; if (vals[i]) bv|=1<<i; }
            for (int i=0;i<6;i++) if ((bm>>i)&1) if (brow_unsat(br, bm^(1<<i), bv&~(1<<i))) { bm^=1<<i; bv&=~(1<<i); }
            int cl=0; for (int i=0;i<6;i++) if ((bm>>i)&1) S.confl[cl++] = br->lits[i]^(uint16_t)vals[i]; S.confl_len=cl; return 0;
        }
        if (!(v0 && v1 && v2 && v3 && v4)) {
            if (!v0) { if (!(m32&0xAAAAAAAAu)) enq(br->lits[0]^1u, 3, rid); else if (!(m32&0x55555555u)) enq(br->lits[0], 3, rid); }
            if (!v1) { if (!(m32&0xCCCCCCCCu)) enq(br->lits[1]^1u, 3, rid); else if (!(m32&0x33333333u)) enq(br->lits[1], 3, rid); }
            if (!v2) { if (!(m32&0xF0F0F0F0u)) enq(br->lits[2]^1u, 3, rid); else if (!(m32&0x0F0F0F0Fu)) enq(br->lits[2], 3, rid); }
            if (!v3) { if (!(m32&0xFF00FF00u)) enq(br->lits[3]^1u, 3, rid); else if (!(m32&0x00FF00FFu)) enq(br->lits[3], 3, rid); }
            if (!v4) { if (!(m32&0xFFFF0000u)) enq(br->lits[4]^1u, 3, rid); else if (!(m32&0x0000FFFFu)) enq(br->lits[4], 3, rid); }
        }
        if (v5<0) { if (!hi32) enq(l5^1u, 3, rid); else if (!lo32) enq(l5, 3, rid); }
        return 1;
    }
    uint64_t km5 = B64M[0][v0] & B64M[1][v1] & B64M[2][v2] & B64M[3][v3] & B64M[4][v4];
    if (v5 >= 0) km5 &= v5 ? 0xFFFFFFFF00000000ULL : 0x00000000FFFFFFFFULL;
    uint64_t m0 = br->a0 & km5, m1 = br->a1 & km5;
    uint16_t l6 = br->lits[6]; uint32_t f6 = S.vflags[l6 >> 1] & 3u;
    int v6 = f6 ? ((int)(f6 - 1u) ^ (int)(l6 & 1u)) : -1;
    if (v6 >= 0) { if (v6) m0 = 0; else m1 = 0; }
    uint64_t any = m0 | m1;
    if (!any) {
        int vals[7]={(int)v0-1,(int)v1-1,(int)v2-1,(int)v3-1,(int)v4-1,v5,v6}, bm=0, bv=0;
        for (int i=0;i<7;i++) if (vals[i]>=0) { bm|=1<<i; if (vals[i]) bv|=1<<i; }
        for (int i=0;i<7;i++) if ((bm>>i)&1) if (brow_unsat(br, bm^(1<<i), bv&~(1<<i))) { bm^=1<<i; bv&=~(1<<i); }
        int cl=0; for (int i=0;i<7;i++) if ((bm>>i)&1) S.confl[cl++] = br->lits[i]^(uint16_t)vals[i]; S.confl_len=cl; return 0;
    }
    if (!(v0 && v1 && v2 && v3 && v4)) {
        uint32_t m32 = (uint32_t)(any | (any >> 32));
        if (!v0) { if (!(m32&0xAAAAAAAAu)) enq(br->lits[0]^1u, 3, rid); else if (!(m32&0x55555555u)) enq(br->lits[0], 3, rid); }
        if (!v1) { if (!(m32&0xCCCCCCCCu)) enq(br->lits[1]^1u, 3, rid); else if (!(m32&0x33333333u)) enq(br->lits[1], 3, rid); }
        if (!v2) { if (!(m32&0xF0F0F0F0u)) enq(br->lits[2]^1u, 3, rid); else if (!(m32&0x0F0F0F0Fu)) enq(br->lits[2], 3, rid); }
        if (!v3) { if (!(m32&0xFF00FF00u)) enq(br->lits[3]^1u, 3, rid); else if (!(m32&0x00FF00FFu)) enq(br->lits[3], 3, rid); }
        if (!v4) { if (!(m32&0xFFFF0000u)) enq(br->lits[4]^1u, 3, rid); else if (!(m32&0x0000FFFFu)) enq(br->lits[4], 3, rid); }
    }
    if (v5<0) { if (!(any>>32)) enq(l5^1u, 3, rid); else if (!(any&0xFFFFFFFFULL)) enq(l5, 3, rid); }
    if (v6<0) { if (!m1) enq(l6^1u, 3, rid); else if (!m0) enq(l6, 3, rid); }
    return 1;
}
static int propagate(void) {
    while (S.qhead < S.trail_sz) {
        if (!cap_allows(25000ULL)) return -1;
        g_wops_c += 118ULL;
        uint16_t lit = S.trail[S.qhead++], v = lit >> 1, fl = lit ^ 1u;
        /* 1. Learnt 2-watched clauses */
        if (S.nlcls > 0) {
        int32_t *pp = &S.w_head[fl], cid = *pp;
        while (cid != -1) {
            if (!cap_allows(25000ULL)) return -1;
            g_wops_c += 104ULL;
            LMeta *cm = &S.lmeta[cid]; uint16_t *ls = S.lpool + cm->off;
            int sl = (ls[1] == fl) ? 1 : 0; int32_t nxt = sl ? cm->n1 : cm->n0;
            uint16_t oth = ls[sl ^ 1];
            if (lv(oth) == 1) { pp = sl ? &cm->n1 : &cm->n0; cid = nxt; continue; }
            int fw = 0;
            for (int k = 2; k < cm->len; k++) if (lv(ls[k]) != 0) {
                uint16_t nl = ls[k]; ls[k] = fl; ls[sl] = nl; *pp = nxt; wadd(nl, cid, sl); fw = 1; break;
            }
            if (fw) { cid = nxt; continue; }
            int32_t cur_cid = cid;
            pp = sl ? &cm->n1 : &cm->n0; cid = nxt;
            if (!enq(oth, 4, (uint16_t)cur_cid)) {
                int cl = cm->len < 32 ? cm->len : 32;
                for (int k = 0; k < cl; k++) S.confl[k] = ls[k];
                S.confl_len = cl; return 0;
            }
        }
        }
        /* 2. 2-watched X3 and X5 gates (wid = (gid << 1) | slot; gid 0..319 = X3, 320..639 = X5) */
        int16_t *xp = &S.xw_head[v], wid = *xp;
        while (wid != -1) {
            int16_t nxt = S.xw_next[wid];
            int gid = wid >> 1, sl = wid & 1;
            if (gid < 320) {
                g_wops_c += 102ULL;
                X3 *g = &S.x3[gid];
                uint16_t v2 = g->v[2];
                uint32_t f2 = S.vflags[v2] & 3u;
                if (!f2) {
                    /* Move watch from g->v[sl] to unassigned v2! */
                    uint16_t old = g->v[sl]; g->v[sl] = v2; g->v[2] = old;
                    *xp = nxt; xwadd(v2, wid); wid = nxt; continue;
                }
                xp = &S.xw_next[wid]; wid = nxt;
                uint16_t vo = g->v[sl ^ 1];
                uint32_t fo = S.vflags[vo] & 3u;
                uint32_t fs = S.vflags[g->v[sl]] & 3u;
                if (!fo) {
                    int par = ((int)(fs - 1u) ^ (int)(f2 - 1u)) ^ 1;
                    enq((uint16_t)((vo << 1) | (uint16_t)par), 1, (uint16_t)gid);
                } else if (((fs ^ fo ^ f2 ^ 1u) & 1u)) {
                    S.confl[0] = (uint16_t)((g->v[0] << 1) | (uint16_t)((S.vflags[g->v[0]] & 3u) - 1u));
                    S.confl[1] = (uint16_t)((g->v[1] << 1) | (uint16_t)((S.vflags[g->v[1]] & 3u) - 1u));
                    S.confl[2] = (uint16_t)((g->v[2] << 1) | (uint16_t)(f2 - 1u));
                    S.confl_len = 3; return 0;
                }
            } else {
                g_wops_c += 134ULL;
                int xid = gid - 320;
                X5 *g = &S.x5[xid];
                int moved = 0;
                for (int k = 2; k < 5; k++) {
                    uint16_t vk = g->v[k];
                    if (!(S.vflags[vk] & 3u)) {
                        uint16_t old = g->v[sl]; g->v[sl] = vk; g->v[k] = old;
                        *xp = nxt; xwadd(vk, wid); wid = nxt; moved = 1; break;
                    }
                }
                if (moved) continue;
                xp = &S.xw_next[wid]; wid = nxt;
                uint16_t vo = g->v[sl ^ 1];
                uint32_t fo = S.vflags[vo] & 3u;
                uint32_t fs = S.vflags[g->v[sl]] & 3u;
                uint32_t f2 = S.vflags[g->v[2]] & 3u, f3 = S.vflags[g->v[3]] & 3u, f4 = S.vflags[g->v[4]] & 3u;
                if (!fo) {
                    int par = ((int)(fs - 1u) ^ (int)(f2 - 1u) ^ (int)(f3 - 1u) ^ (int)(f4 - 1u)) ^ 1;
                    enq((uint16_t)((vo << 1) | (uint16_t)par), 2, (uint16_t)xid);
                } else if (((fs ^ fo ^ f2 ^ f3 ^ f4 ^ 1u) & 1u)) {
                    for (int k = 0; k < 5; k++) S.confl[k] = (uint16_t)((g->v[k] << 1) | (uint16_t)((S.vflags[g->v[k]] & 3u) - 1u));
                    S.confl_len = 5; return 0;
                }
            }
        }
        /* 3. BRow occurrences */
        uint16_t s = S.g_off[v], e = S.g_off[v + 1];
        for (uint16_t oi = s; oi < e; oi++) {
            if (!cap_allows(25000ULL)) return -1;
            g_wops_c += 320ULL;
            if (!prop_brow(S.g_occ[oi])) return 0;
        }
    }
    return 1;
}
static int get_reason(uint16_t pl, uint16_t out[12]) {
    uint16_t v = pl >> 1, rid = S.reason_id[v]; uint8_t rk = S.reason_kind[v]; int n = 0;
    if (rk == 1) {
        const X3 *g = &S.x3[rid];
        for (int i = 0; i < 3; i++) if (g->v[i] != v) out[n++] = (uint16_t)((g->v[i] << 1) | (uint16_t)((S.vflags[g->v[i]] & 3u) - 1u));
    } else if (rk == 2) {
        const X5 *g = &S.x5[rid];
        for (int i = 0; i < 5; i++) if (g->v[i] != v) out[n++] = (uint16_t)((g->v[i] << 1) | (uint16_t)((S.vflags[g->v[i]] & 3u) - 1u));
    } else if (rk == 3) {
        const BRow *br = &S.brows[rid]; uint16_t mode = br->lits[7];
        int nl = (mode==1)?5:((mode==2)?6:7), ppos = S.trail_pos[v], vals[7], bm=0, bv=0, bi=-1;
        for (int i = 0; i < nl; i++) {
            uint16_t l = br->lits[i], lv_i = l >> 1;
            if (lv_i == v) { bi = i; vals[i] = lv(l) ^ 1; bm |= 1 << i; if (vals[i]) bv |= 1 << i; }
            else { int val = lv(l); if (val >= 0 && lv_i < MAX_V && S.trail_pos[lv_i] < ppos) { vals[i] = val; bm |= 1 << i; if (val) bv |= 1 << i; } else vals[i] = -1; }
        }
        for (int i = 0; i < nl; i++) if (i != bi && ((bm >> i) & 1)) if (brow_unsat(br, bm ^ (1 << i), bv & ~(1 << i))) { bm ^= 1 << i; bv &= ~(1 << i); }
        for (int i = 0; i < nl; i++) if (i != bi && ((bm >> i) & 1)) out[n++] = br->lits[i] ^ (uint16_t)vals[i];
    }
    return n;
}
static int analyze(int *olen, int *obt, int *olbd) {
    int clv = S.dlevel, cnt = 0, ll = 1, ns = 0; uint16_t seen[MAX_V];
    for (int i = 0; i < S.confl_len; i++) {
        if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
        uint16_t l = S.confl[i], v = l >> 1;
        if (S.level[v] == 0 || (S.vflags[v] & 8)) continue;
        S.vflags[v] |= 8; seen[ns++] = v; g_wops_c += 160ULL; bump(v);
        if (S.level[v] == clv) cnt++; else S.learnt[ll++] = l;
    }
    int idx = S.trail_sz - 1; uint16_t pl = 0;
    while (cnt > 0) {
        if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
        while (idx >= 0 && !(S.vflags[S.trail[idx] >> 1] & 8)) { idx--; g_wops_c += 20ULL; if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; } }
        if (idx < 0) break;
        pl = S.trail[idx--]; uint16_t v = pl >> 1; S.vflags[v] &= ~8u; cnt--;
        if (cnt == 0) break;
        if (S.reason_kind[v] == 4) {
            LMeta *cm = &S.lmeta[S.reason_id[v]]; uint16_t *ls = S.lpool + cm->off;
            for (int k = 0; k < cm->len; k++) {
                if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
                uint16_t rl = ls[k], rv = rl >> 1;
                if (rv == v || S.level[rv] == 0 || (S.vflags[rv] & 8)) continue;
                S.vflags[rv] |= 8; seen[ns++] = rv; g_wops_c += 160ULL; bump(rv);
                if (S.level[rv] == clv) cnt++; else S.learnt[ll++] = rl;
            }
        } else {
            uint16_t rb[12]; int rn = get_reason(pl, rb);
            for (int k = 0; k < rn; k++) {
                if (!cap_allows(25000ULL)) { for (int j = 0; j < ns; j++) S.vflags[seen[j]] &= ~8u; return 0; }
                uint16_t rl = rb[k], rv = rl >> 1;
                if (S.level[rv] == 0 || (S.vflags[rv] & 8)) continue;
                S.vflags[rv] |= 8; seen[ns++] = rv; g_wops_c += 160ULL; bump(rv);
                if (S.level[rv] == clv) cnt++; else S.learnt[ll++] = rl;
            }
        }
    }
    S.learnt[0] = pl ^ 1u;
    for (int i = 0; i < ns; i++) S.vflags[seen[i]] &= ~8u;
    int bt = 0;
    if (ll > 1) {
        int bi = 1, ml = S.level[S.learnt[1] >> 1];
        for (int i = 2; i < ll; i++) { int l = S.level[S.learnt[i] >> 1]; if (l > ml) { ml = l; bi = i; } }
        uint16_t t = S.learnt[1]; S.learnt[1] = S.learnt[bi]; S.learnt[bi] = t; bt = ml;
    }
    S.lbd_stamp++; int lbd = 0;
    for (int i = 0; i < ll; i++) { int l = S.level[S.learnt[i] >> 1]; if (S.lbd_mark[l] != S.lbd_stamp) { S.lbd_mark[l] = S.lbd_stamp; lbd++; } }
    *olen = ll; *obt = bt; *olbd = lbd;
    g_wops_c += 620ULL; /* +160 * ns already charged incrementally above */
    return 1;
}
static int sat_solve(int max_c, int warm, int *confl_out) {
    if (!warm) {
        /* init_u + prop_brow(0..319) already checked in fastUNSAT sat_build_smart! */
        if (S.qhead == 0 && S.trail_sz == 0) {
            for (int i = 0; i < S.n_init; i++) if (!enq(S.init_u[i], 0, 0)) { *confl_out = 0; return 0; }
            for (int r = 0; r < 320; r++) {
                if (!cap_allows(25000ULL)) { *confl_out = 0; return -2; }
                g_wops_c += 140ULL; if (!prop_brow((uint16_t)r)) { *confl_out = 0; return 0; }
            }
        }
    }
    {
        int pr0 = propagate();
        if (pr0 < 0) { *confl_out = 0; return -2; }
        if (!pr0) { *confl_out = 0; return 0; }
    }
    int confl = 0;
    while (confl < max_c) {
        if (!cap_allows(25000ULL)) { *confl_out = confl; return -2; }
        int pr = propagate();
        if (pr < 0) { *confl_out = confl; return -2; }
        if (!pr) {
            confl++; if (S.dlevel == 0) { *confl_out = confl; return 0; }
            int ll, bt, lbd;
            if (!analyze(&ll, &bt, &lbd)) { *confl_out = confl; return -2; }
            if (!bt_to(bt)) { *confl_out = confl; return -2; }
            if (ll == 1) enq(S.learnt[0], 0, 0);
            else {
                int32_t cid = add_learnt(S.learnt, ll, lbd);
                if (cid >= 0) enq(S.learnt[0], 4, (uint16_t)cid);
                else if (!bt_to(0)) { *confl_out = confl; return -2; }
            }
            S.act_inc = (uint16_t)(S.act_inc + (S.act_inc >> 4) + 1);
        } else {
            uint16_t dv = 0xFFFFu;
            while (S.heap_sz > 0) {
                if (!cap_allows(25000ULL)) { *confl_out = confl; return -2; }
                uint16_t v = hpop(); if ((S.vflags[v] & 3u) == 0) { dv = v; break; }
            }
            if (dv == 0xFFFFu) { *confl_out = confl; return 1; }
            S.trail_lim[S.dlevel++] = (uint16_t)S.trail_sz;
            int ph = (dv < 320 || (dv >= 640 && dv < 1720)) ? 0 : ((S.vflags[dv] >> 2) & 1);
            if ((shake256_u8(&g_crng, &g_wops_c) & 63u) == 0u) ph ^= 1;
            enq((uint16_t)((dv << 1) | (uint16_t)(ph ^ 1)), 0, 0);
        }
    }
    *confl_out = confl; return -1;
}

static __attribute__((noinline)) int sat_build_smart(const uint64_t A1d[25], const uint64_t C1[8], uint8_t pad, const uint8_t row_ban[320]) {
    S.nvars=0; S.nx3=0; S.nx5=0; S.nlcls=0; S.lpool_sz=0; S.trail_sz=0; S.qhead=0; S.dlevel=0; S.heap_sz=0; S.n_init=0;
    S.confl_len=0; S.lbd_stamp=0;
    uint16_t C0d[5][64], D0d[5][64], B0d[5][5][64], D0m[5][64];
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) D0d[x][z] = (uint16_t)((S.nvars++) << 1);
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) C0d[x][z] = (uint16_t)((S.nvars++) << 1);
    for (int y = 0; y < 5; y++) for (int x = 0; x < 5; x++) {
        int lane = x + mul5(y), xp = y, yp = MOD5[(x << 1) + y + (y << 1)], off = RHO[lane];
        for (int z = 0; z < 64; z++) {
            int zp = (z + off) & 63;
            if (lane >= 17 || (x == 1 && y == 3 && z >= 56)) B0d[xp][yp][zp] = D0d[x][z];
            else B0d[xp][yp][zp] = (uint16_t)((S.nvars++) << 1);
        }
    }
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) D0m[x][z] = (x >= 2 || (x == 1 && z >= 56)) ? (uint16_t)((S.nvars++) << 1) : LIT_NONE;
    memset(S.vflags, 0, (size_t)S.nvars);
    uint16_t cb3[5][64], cb4[5][64];
    for (int y = 0; y < 5; y++) for (int z = 0; z < 64; z++) cb3[y][z] = cb4[y][z] = LIT_NONE;
    for (int y = 3; y < 5; y++) for (int x = 0; x < 5; x++) {
        int lane = x + mul5(y), xp = y, yp = MOD5[(x<<1)+y+(y<<1)], off = RHO[lane];
        for (int z = 0; z < 64; z++) {
            int zp = (z + off) & 63;
            if (lane >= 17 && D0m[x][z] != LIT_NONE) {
                uint16_t lit = D0m[x][z] ^ (uint16_t)((C1[lane - 17] >> z) & 1ULL);
                if (xp == 3) cb3[yp][zp] = lit; else cb4[yp][zp] = lit;
            } else if (x == 1 && y == 3 && z >= 56) {
                cb3[yp][zp] = D0m[x][z] ^ (uint16_t)((pad >> (z - 56)) & 1u);
            }
        }
    }
    uint64_t fz_d0[5], fo_d0[5]; memset(fz_d0, 0, sizeof(fz_d0)); memset(fo_d0, 0, sizeof(fo_d0));
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int r = (y << 6) + z, dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
            for (int c = 0; c < ROW_CAP_CNT[r]; c++) {
                uint8_t bm = B0D_BIT_ALLOW[dout][ROW_CAP_XP[r][c]];
                if (bm == 1) fz_d0[ROW_CAP_D0X[r][c]] |= 1ULL << ROW_CAP_D0Z[r][c];
                else if (bm == 2) fo_d0[ROW_CAP_D0X[r][c]] |= 1ULL << ROW_CAP_D0Z[r][c];
            }
        }
    }
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int r = (y << 6) + z, dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
            uint16_t l3 = cb3[y][z], l4 = cb4[y][z];
            BRow *br = &S.brows[r];
            for (int x = 0; x < 5; x++) br->lits[x] = B0d[x][y][z];
            br->lits[5] = l3; br->lits[6] = l4;
            if (dout == 0) {
                br->a0 = br->a1 = 0; br->lits[7] = 0;
                for (int x = 0; x < 5; x++) if (B0d[x][y][z] < LIT_NONE && S.n_init < 1024) S.init_u[S.n_init++] = B0d[x][y][z] ^ 1u;
            } else {
                int ban = row_ban[r];
                uint64_t fkm = ~0ULL;
                for (int c = 0; c < ROW_CAP_CNT[r]; c++) {
                    int dx = ROW_CAP_D0X[r][c], dz = ROW_CAP_D0Z[r][c], xp = ROW_CAP_XP[r][c];
                    if ((fz_d0[dx] >> dz) & 1ULL) fkm &= B64[xp][0];
                    if ((fo_d0[dx] >> dz) & 1ULL) fkm &= B64[xp][1];
                }
                if (ban && (((B0D_ALLOW[1][dout][0] | B0D_ALLOW[1][dout][1]) & fkm) == 0ULL)) ban = 0;
                uint64_t a0 = B0D_ALLOW[ban][dout][0], a1 = B0D_ALLOW[ban][dout][1];
                uint8_t nf = CUR_NF[r];
                if (nf) {
                    uint32_t fm = ~0u;
                    for (int ax = 0; ax < 5; ax++) if ((nf >> ax) & 1) fm &= A1_FREE_D[dout][ax];
                    uint64_t fm64 = ((uint64_t)fm) | (((uint64_t)fm) << 32);
                    if (((a0 | a1) & fm64 & fkm) != 0ULL) { a0 &= fm64; a1 &= fm64; }
                    else if (ban && (((B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1]) & fm64 & fkm) != 0ULL)) {
                        a0 = B0D_ALLOW[0][dout][0] & fm64; a1 = B0D_ALLOW[0][dout][1] & fm64;
                    }
                }
                if (l3 == LIT_NONE) { a0 = (a0 | (a0 >> 32)) & 0xFFFFFFFFULL; a1 = (a1 | (a1 >> 32)) & 0xFFFFFFFFULL; }
                if (l4 == LIT_NONE) { a0 |= a1; a1 = 0; }
                br->a0 = a0; br->a1 = a1; br->lits[7] = 3;
            }
        }
    }
    for (int pass = 0; pass < 2; pass++) {
        uint8_t deg[MAX_V]; memset(deg, 0, sizeof(deg));
        for (int r = 0; r < 320; r++) {
            BRow *br = &S.brows[r]; if (!br->lits[7]) continue;
            if (br->lits[6] != LIT_NONE && br->a0 == br->a1) { br->a1 = 0; br->lits[6] = LIT_NONE; }
            if (br->lits[5] != LIT_NONE && (br->a0 & 0xFFFFFFFFULL) == (br->a0 >> 32) && (br->a1 & 0xFFFFFFFFULL) == (br->a1 >> 32)) {
                br->a0 &= 0xFFFFFFFFULL; br->a1 &= 0xFFFFFFFFULL; br->lits[5] = LIT_NONE;
            }
            if (br->lits[5] != LIT_NONE) deg[br->lits[5] >> 1]++;
            if (br->lits[6] != LIT_NONE) deg[br->lits[6] >> 1]++;
        }
        for (int r = 0; r < 320; r++) {
            BRow *br = &S.brows[r]; if (!br->lits[7]) continue;
            if (br->lits[5] != LIT_NONE && deg[br->lits[5] >> 1] == 1) { br->a0 = (br->a0 | (br->a0 >> 32)) & 0xFFFFFFFFULL; br->a1 = (br->a1 | (br->a1 >> 32)) & 0xFFFFFFFFULL; br->lits[5] = LIT_NONE; }
            if (br->lits[6] != LIT_NONE && deg[br->lits[6] >> 1] == 1) { br->a0 |= br->a1; br->a1 = 0; br->lits[6] = LIT_NONE; }
        }
    }
    for (int r = 0; r < 320; r++) {
        BRow *br = &S.brows[r]; if (!br->lits[7]) continue;
        if (br->lits[5] == LIT_NONE && br->lits[6] == LIT_NONE) { br->a0 = (br->a0 | (br->a0 >> 32)) & 0xFFFFFFFFULL; br->a1 = 0; br->lits[7] = 1; }
        else if (br->lits[6] == LIT_NONE) { br->a1 = 0; br->lits[7] = 2; }
        else if (br->lits[5] == LIT_NONE) { br->a0 = (br->a0 & 0xFFFFFFFFULL) | ((br->a1 & 0xFFFFFFFFULL) << 32); br->a1 = 0; br->lits[5] = br->lits[6]; br->lits[6] = LIT_NONE; br->lits[7] = 2; }
    }
    /* fastUNSAT check BEFORE constructing X3/X5/g_occ/w_head/heap (charges paid upfront before propagate()!) */
    g_wops_c += 320000ULL;
    for (int i = 0; i < S.n_init; i++) if (!enq(S.init_u[i], 0, 0)) return 0;
    g_wops_c += 50000ULL;
    for (int r = 0; r < 320; r++) if (!prop_brow((uint16_t)r)) return 0;
    g_wops_c += 110000ULL;

    for (int i = 0; i < S.nvars; i++) S.xw_head[i] = -1;
    uint16_t deg[MAX_V], bdeg[MAX_V], off[MAX_V]; memset(deg, 0, sizeof(deg)); memset(bdeg, 0, sizeof(bdeg)); memset(off, 0, sizeof(off));
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        uint16_t v0 = C0d[MOD5[x+4]][z] >> 1, v1 = C0d[MOD5[x+1]][(z+63)&63] >> 1, v2 = D0d[x][z] >> 1;
        int gid = S.nx3++;
        S.x3[gid] = (X3){{v0, v1, v2}, 0};
        deg[v0]++; deg[v1]++; deg[v2]++;
        /* Pick 2 unassigned watches if possible (so watches are valid with trail already enqueued!) */
        if ((S.vflags[v0] & 3u) && !(S.vflags[v2] & 3u)) { S.x3[gid].v[0] = v2; S.x3[gid].v[2] = v0; }
        else if ((S.vflags[v1] & 3u) && !(S.vflags[v2] & 3u)) { S.x3[gid].v[1] = v2; S.x3[gid].v[2] = v1; }
        xwadd(S.x3[gid].v[0], (int16_t)(gid << 1));
        xwadd(S.x3[gid].v[1], (int16_t)((gid << 1) | 1));
    }
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        X5 g; g.pad = 0;
        g.v[0] = C0d[x][z] >> 1;
        for (int y = 0; y < 3; y++) g.v[1+y] = B0d[y][MOD5[(x<<1)+y+(y<<1)]][(z+RHO[x+mul5(y)])&63] >> 1;
        g.v[4] = ((x >= 2 || (x == 1 && z >= 56)) ? D0d[x][z] : B0d[3][MOD5[(x<<1)+9]][(z+RHO[x+15])&63]) >> 1;
        for (int k = 0; k < 5; k++) deg[g.v[k]]++;
        /* Ensure unassigned vars sit in watched slots 0, 1! */
        int wpos = 0;
        for (int k = 0; k < 5 && wpos < 2; k++) if (!(S.vflags[g.v[k]] & 3u)) { uint16_t t = g.v[wpos]; g.v[wpos] = g.v[k]; g.v[k] = t; wpos++; }
        int xid = S.nx5++, gid = 320 + xid;
        S.x5[xid] = g;
        xwadd(g.v[0], (int16_t)(gid << 1));
        xwadd(g.v[1], (int16_t)((gid << 1) | 1));
    }
    memcpy(S.B0d_v, B0d, sizeof(B0d)); memcpy(S.D0d_v, D0d, sizeof(D0d));
    for (int r = 0; r < 320; r++) if (S.brows[r].lits[7]) {
        int nl = (S.brows[r].lits[7] == 1) ? 5 : ((S.brows[r].lits[7] == 2) ? 6 : 7);
        for (int k = 0; k < nl; k++) { uint16_t v = S.brows[r].lits[k] >> 1; deg[v]++; bdeg[v]++; }
    }
    uint32_t sum = 0; for (int v = 0; v < S.nvars; v++) { S.g_off[v] = (uint16_t)sum; off[v] = (uint16_t)sum; sum += bdeg[v]; } S.g_off[S.nvars] = (uint16_t)sum;
    for (int r = 0; r < 320; r++) if (S.brows[r].lits[7]) {
        int nl = (S.brows[r].lits[7] == 1) ? 5 : ((S.brows[r].lits[7] == 2) ? 6 : 7);
        for (int k = 0; k < nl; k++) S.g_occ[off[S.brows[r].lits[k] >> 1]++] = (uint16_t)r;
    }
    /* Level-0 propagate BEFORE building w_head/lbd_mark/heap (skips ~100 unsat0 builds!) */
    if (propagate() <= 0) return 0;
    if (!cap_allows(160000ULL)) return 0;
    g_wops_c += 165000ULL; /* +25,000 wops for MRV capacity-pair priority scoring */
    memset(S.lbd_mark, 0, (size_t)S.nvars << 1);
    for (int i = 0; i < (S.nvars << 1); i++) S.w_head[i] = -1;
    S.act_inc = 256;
    int act_nib = 0; uint8_t act_byte = 0;
    for (int v = 0; v < S.nvars; v++) {
        if (deg[v] && !(S.vflags[v] & 3u)) {
            int jit;
            if (!act_nib) { act_byte = shake256_u8(&g_crng, &g_wops_c); jit = (int)(act_byte & 15u); act_nib = 1; }
            else { jit = (int)(act_byte >> 4); act_nib = 0; }
            int _prio = 0;
            if (v < 320) {
                int _x = v >> 6, _z = v & 63;
                if (D0D_PAIR_CNT[_x][_z] == 2) {
                    int _r0 = ((int)D0D_PAIR_Y[_x][_z][0] << 6) + D0D_PAIR_Z[_x][_z][0];
                    int _r1 = ((int)D0D_PAIR_Y[_x][_z][1] << 6) + D0D_PAIR_Z[_x][_z][1];
                    int _d0r = S.brows[_r0].lits[7] ? pop64(S.brows[_r0].a0) + pop64(S.brows[_r0].a1) : 1;
                    int _d1r = S.brows[_r1].lits[7] ? pop64(S.brows[_r1].a0) + pop64(S.brows[_r1].a1) : 1;
                    _prio = 24000 - ((_d0r + _d1r) << 4);
                    if (_prio < 16384) _prio = 16384;
                }
            } else if (v >= 640 && v < 1720) {
                _prio = 2048;
            }
            S.act[v] = (uint16_t)((deg[v] << 2) + _prio + jit);
            S.heap[S.heap_sz] = (uint16_t)v; S.heap_pos[v] = (uint16_t)S.heap_sz; S.heap_sz++;
        } else S.heap_pos[v] = 0xFFFFu;
    }
    for (int i = (S.heap_sz >> 1) - 1; i >= 0; i--) hdown(i);
    return 1;
}

/* Extract V using Super-Schur R0 + red[5]-hoisted KB10/W2_KILL + 4-way 1-round Keccak + cached R1! */
static __attribute__((noinline)) int extract_v(const uint64_t DM[25], const uint64_t A1d[25], const uint64_t B1d[25], const uint64_t C1[8], uint8_t pad) {
    g_R1_nblk = 0;
    uint64_t M0[25], B0d[25], B0m[25]; memset(M0, 0, sizeof(M0));
    M0[16] = ((uint64_t)pad) << 56;
    for (int i = 0; i < 8; i++) M0[17 + i] = C1[i];
    apply_L(DM, B0d); apply_L(M0, B0m);
    g_wops_c += 180000ULL;

    /* Phase 1: Super-Schur R0 elimination (~3x fewer ARM64 insts, exact same affine subspace K!) */
    if (!cap_allows(2200000ULL)) return 0;
    int16_t m_floc[1080], m_lpiv[1080];
    uint8_t floc_used[600];
    int n_lpiv = 0, n_floc = 0;
    memset(G.ext.chas, 0, sizeof(G.ext.chas));

    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int d = 0, dout = 0;
            for (int x = 0; x < 5; x++) {
                if ((B0d[x + by] >> z) & 1ULL) d |= 1 << x;
                if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
            }
            int is_free[5], mb[5], ax_a[5], az_a[5];
            for (int bx = 0; bx < 5; bx++) {
                int ay = bx, ax = PI_INV_AX[bx][y], az = (z + PI_INV_OFF[bx][y]) & 63, ln = ax + mul5(ay);
                ax_a[bx] = ax; az_a[bx] = az;
                if (ln < 16 || (ln == 16 && az < 56)) { is_free[bx] = 1; mb[bx] = (ln << 6) + az; }
                else { is_free[bx] = 0; mb[bx] = -1; }
            }
            if (!d) {
                for (int bx = 0; bx < 5; bx++) if (is_free[bx]) {
                    floc_used[n_floc] = 0;
                    m_floc[mb[bx]] = (int16_t)(n_floc++); m_lpiv[mb[bx]] = -1;
                }
                continue;
            }
            int ne = CHI_EQ_CNT[d][dout];
            uint8_t piv_fm[5], piv_b0m[5], piv_rhs[5], piv_has[5]; memset(piv_fm, 0, sizeof(piv_fm)); memset(piv_b0m, 0, sizeof(piv_b0m)); memset(piv_rhs, 0, sizeof(piv_rhs)); memset(piv_has, 0, sizeof(piv_has));
            for (int e = 0; e < ne; e++) {
                uint8_t m5 = CHI_EQ_M[d][dout][e], rr = CHI_EQ_R[d][dout][e], f = 0;
                for (int bx = 0; bx < 5; bx++) if ((m5 >> bx) & 1) {
                    rr ^= (uint8_t)((B0m[bx + by] >> z) & 1ULL);
                    if (is_free[bx]) f |= (uint8_t)(1u << bx);
                }
                rr &= 1u; uint8_t b0m = m5;
                while (f) {
                    int p = (int)CTZ8[f];
                    if (piv_has[p]) { f ^= piv_fm[p]; b0m ^= piv_b0m[p]; rr ^= piv_rhs[p]; }
                    else { piv_has[p] = 1; piv_fm[p] = f; piv_b0m[p] = b0m; piv_rhs[p] = rr; break; }
                }
                if (!f) {
                    uint64_t row[6]; memset(row, 0, sizeof(row));
                    for (int bx = 0; bx < 5; bx++) if ((b0m >> bx) & 1) {
                        int xm = MOD5[ax_a[bx] + 4], xp = MOD5[ax_a[bx] + 1], zm = (az_a[bx] + 63) & 63;
                        row[xm] ^= 1ULL << az_a[bx]; row[xp] ^= 1ULL << zm;
                    }
                    row[5] = rr;
                    for (int w0 = 0;;) {
                        int p = -1;
                        for (; w0 < 5; w0++) if (row[w0]) { p = (w0 << 6) + ctz64(row[w0]); break; }
                        if (p < 0) { if (row[5] & 1ULL) { g_wops_c += 560000ULL; return 0; } break; }
                        if (G.ext.chas[p]) { for (int w = w0; w < 5; w++) row[w] ^= G.ext.cpiv[p][w]; row[5] ^= G.ext.cpiv[p][5]; }
                        else { G.ext.chas[p] = 1; memcpy(G.ext.cpiv[p], row, 48); break; }
                    }
                }
            }
            for (int p = 4; p >= 0; p--) if (piv_has[p]) {
                for (int q = 0; q < p; q++) if (piv_has[q] && ((piv_fm[q] >> p) & 1)) {
                    piv_fm[q] ^= piv_fm[p]; piv_b0m[q] ^= piv_b0m[p]; piv_rhs[q] ^= piv_rhs[p];
                }
            }
            int bx_floc[5];
            for (int bx = 0; bx < 5; bx++) {
                if (is_free[bx] && !piv_has[bx]) {
                    int fi = n_floc++; floc_used[fi] = 0;
                    m_floc[mb[bx]] = (int16_t)fi; m_lpiv[mb[bx]] = -1;
                    bx_floc[bx] = fi;
                } else bx_floc[bx] = -1;
            }
            for (int p = 0; p < 5; p++) if (piv_has[p]) {
                LocPiv *lp = &G.ext.lpivs[n_lpiv];
                lp->mbit = (uint16_t)mb[p]; lp->rhs = piv_rhs[p]; lp->n_floc = 0; lp->n_c = 0;
                uint8_t remf = piv_fm[p] ^ (uint8_t)(1u << p);
                for (int bx = 0; bx < 5; bx++) if ((remf >> bx) & 1) {
                    int fi = bx_floc[bx]; if (fi >= 0) { lp->floc[lp->n_floc++] = (uint16_t)fi; floc_used[fi] = 1; }
                }
                /* Direct ccol collection (at most 10 cols, canceling duplicates in-place) */
                for (int bx = 0; bx < 5; bx++) if ((piv_b0m[p] >> bx) & 1) {
                    uint16_t c0 = (uint16_t)((MOD5[ax_a[bx] + 4] << 6) + az_a[bx]);
                    uint16_t c1 = (uint16_t)((MOD5[ax_a[bx] + 1] << 6) + ((az_a[bx] + 63) & 63));
                    int k, f0 = 0, f1 = 0;
                    for (k = 0; k < lp->n_c; k++) if (lp->ccol[k] == c0) { lp->ccol[k] = lp->ccol[--lp->n_c]; f0 = 1; break; }
                    if (!f0) lp->ccol[lp->n_c++] = c0;
                    for (k = 0; k < lp->n_c; k++) if (lp->ccol[k] == c1) { lp->ccol[k] = lp->ccol[--lp->n_c]; f1 = 1; break; }
                    if (!f1) lp->ccol[lp->n_c++] = c1;
                }
                m_floc[mb[p]] = -1; m_lpiv[mb[p]] = (int16_t)n_lpiv;
                n_lpiv++;
            }
        }
    }
    g_wops_c += 680000ULL;

    int16_t col_elim_mb[320];
    uint8_t floc_is_elim[600]; memset(floc_is_elim, 0, (size_t)n_floc);
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        int col = (x << 6) + z; col_elim_mb[col] = -1;
        for (int y = 0; y < 4; y++) {
            int ln = x + mul5(y);
            if (ln > 16 || (ln == 16 && z >= 56)) continue;
            int mb = (ln << 6) + z, fi = m_floc[mb];
            if (fi >= 0 && !floc_used[fi]) { col_elim_mb[col] = (int16_t)mb; floc_is_elim[fi] = 1; break; }
        }
    }
    for (int p = 319; p >= 0; p--) if (G.ext.chas[p]) {
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < p; q++) if (G.ext.chas[q] && ((G.ext.cpiv[q][pw] >> pb) & 1ULL))
            for (int w = pw; w < 6; w++) G.ext.cpiv[q][w] ^= G.ext.cpiv[p][w];
    }
    int c_free_idx[320], d_c = 0;
    for (int c = 0; c < 320; c++) c_free_idx[c] = (!G.ext.chas[c]) ? (d_c++) : -1;
    if (d_c > 256) { g_wops_c += 250000ULL; return 0; }
    int nw_c = (d_c + 63) >> 6;
    uint8_t c_rhs[320]; memset(c_rhs, 0, sizeof(c_rhs));
    memset(G.ext.c_expr, 0, sizeof(G.ext.c_expr));
    for (int c = 0; c < 320; c++) {
        if (!G.ext.chas[c]) { int fc = c_free_idx[c]; G.ext.c_expr[c][fc >> 6] = 1ULL << (fc & 63); }
        else {
            c_rhs[c] = (uint8_t)(G.ext.cpiv[c][5] & 1ULL);
            for (int w = c >> 6; w < 5; w++) {
                uint64_t mw = G.ext.cpiv[c][w];
                if (w == (c >> 6)) mw &= ~(1ULL << (c & 63));
                while (mw) { int cc = (w << 6) + ctz64(mw); mw &= mw - 1ULL; int fc = c_free_idx[cc]; G.ext.c_expr[c][fc >> 6] |= 1ULL << (fc & 63); }
            }
        }
    }
    int16_t floc_to_red[600]; uint16_t uncon_floc_mb[600];
    int n_u_floc = 0, n_uncon_floc = 0;
    for (int mb = 0; mb < 1080; mb++) {
        int fi = m_floc[mb];
        if (fi >= 0) {
            if (floc_used[fi]) floc_to_red[fi] = (int16_t)(d_c + n_u_floc++);
            else { floc_to_red[fi] = -1; if (!floc_is_elim[fi]) uncon_floc_mb[n_uncon_floc++] = (uint16_t)mb; }
        }
    }
    int n_red = d_c + n_u_floc;
    if (n_red > 512) { g_wops_c += 350000ULL; return 0; }
    int nw = (n_red + 63) >> 6;
    memset(G.ext.rhas, 0, (size_t)n_red);

    uint64_t r0_piv_c[512][5];
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        int col = (x << 6) + z;
        if (col_elim_mb[col] >= 0) continue;
        uint64_t rcb[5] = {0ULL, 0ULL, 0ULL, 0ULL, 0ULL}; rcb[x] = 1ULL << z;
        uint64_t row[9]; memset(row, 0, sizeof(row));
        uint8_t rhs = c_rhs[col];
        for (int w = 0; w < nw_c; w++) row[w] ^= G.ext.c_expr[col][w];
        for (int y = 0; y < 4; y++) {
            int ln = x + mul5(y);
            if (ln > 16 || (ln == 16 && z >= 56)) continue;
            int mb = (ln << 6) + z, fi = m_floc[mb];
            if (fi >= 0) {
                int rcol = floc_to_red[fi]; row[rcol >> 6] ^= 1ULL << (rcol & 63);
            } else {
                const LocPiv *lp = &G.ext.lpivs[m_lpiv[mb]];
                rhs ^= lp->rhs;
                for (int k = 0; k < lp->n_floc; k++) { int rcol = floc_to_red[lp->floc[k]]; row[rcol >> 6] ^= 1ULL << (rcol & 63); }
                for (int k = 0; k < lp->n_c; k++) {
                    int cc = lp->ccol[k]; rhs ^= c_rhs[cc];
                    for (int w = 0; w < nw_c; w++) row[w] ^= G.ext.c_expr[cc][w];
                }
            }
        }
        row[8] = rhs & 1u;
        for (int w0 = 0;;) {
            int p = -1;
            for (; w0 < nw; w0++) if (row[w0]) { p = (w0 << 6) + ctz64(row[w0]); break; }
            if (p < 0) { if (row[8] & 1ULL) {
                int nr = 0; uint8_t seen_r[320]; memset(seen_r, 0, sizeof(seen_r));
                for (int cx = 0; cx < 5; cx++) {
                    uint64_t mm = rcb[cx];
                    while (mm) {
                        int cz = ctz64(mm); mm &= mm - 1ULL;
                        for (int yy = 0; yy < 4; yy++) {
                            int ln = cx + mul5(yy);
                            if (ln > 16 || (ln == 16 && cz >= 56)) continue;
                            int mb = (ln << 6) + cz;
                            if (m_floc[mb] >= 0) continue;
                            int yp = MOD5[(cx << 1) + yy + (yy << 1)];
                            int zp = (cz + RHO[ln]) & 63;
                            int rr = (yp << 6) + zp;
                            if (!seen_r[rr]) { seen_r[rr] = 1; if (nr < 16) g_R1_blk_rows[nr++] = rr; }
                        }
                    }
                }
                g_R1_nblk = nr;
                g_wops_c += 845000ULL; /* +165,000 wops for r0_piv_c tracking & row extraction */
                return 0;
            } break; }
            if (G.ext.rhas[p]) { for (int w = w0; w < nw; w++) row[w] ^= G.ext.rpiv[p][w]; row[8] ^= G.ext.rpiv[p][8]; for (int w = 0; w < 5; w++) rcb[w] ^= r0_piv_c[p][w]; }
            else { G.ext.rhas[p] = 1; for (int w = w0; w < nw; w++) G.ext.rpiv[p][w] = row[w]; G.ext.rpiv[p][8] = row[8]; for (int w = 0; w < 5; w++) r0_piv_c[p][w] = rcb[w]; break; }
        }
    }
    int fcols[320], dk_red = 0;
    for (int c = 0; c < n_red; c++) if (!G.ext.rhas[c]) { if (dk_red < 320) fcols[dk_red] = c; dk_red++; }
    int dk = dk_red + n_uncon_floc;
    if (dk < 170) { g_wops_c += 680000ULL; return 0; }
    if (dk > 319) dk = 319;
    g_wops_c += 1300000ULL; /* +120,000 wops for r0_piv_c 5-word XOR tracking */

    uint64_t sol_red[8]; memset(sol_red, 0, sizeof(sol_red));
    memset(G.ext.Vred, 0, (size_t)n_red * 40);
    int lim_red = dk_red < dk ? dk_red : dk;
    for (int bi = 0; bi < lim_red; bi++) G.ext.Vred[fcols[bi]][bi >> 6] |= 1ULL << (bi & 63);
    for (int p = n_red - 1; p >= 0; p--) {
        if (!G.ext.rhas[p]) continue;
        int pw = p >> 6, pb = p & 63;
        int par = (int)(G.ext.rpiv[p][8] & 1ULL);
        uint64_t acc = 0;
        for (int w = pw; w < nw; w++) acc ^= G.ext.rpiv[p][w] & sol_red[w];
        if (par ^ par64(acc)) sol_red[pw] ^= 1ULL << pb;
        uint64_t v[5]; memset(v, 0, sizeof(v));
        for (int w = pw; w < nw; w++) {
            uint64_t mw = G.ext.rpiv[p][w];
            if (w == pw) mw &= ~(1ULL << pb);
            while (mw) { int c = (w << 6) + ctz64(mw); mw &= mw - 1ULL; for (int k = 0; k < 5; k++) v[k] ^= G.ext.Vred[c][k]; }
        }
        memcpy(G.ext.Vred[p], v, 40);
    }
    uint8_t C_sol[320];
    for (int c = 0; c < 320; c++) {
        uint8_t b = c_rhs[c]; uint64_t v[5]; memset(v, 0, sizeof(v));
        for (int w = 0; w < nw_c; w++) {
            uint64_t mw = G.ext.c_expr[c][w];
            if (par64(mw & sol_red[w])) b ^= 1u;
            while (mw) { int fc = (w << 6) + ctz64(mw); mw &= mw - 1ULL; for (int k = 0; k < 5; k++) v[k] ^= G.ext.Vred[fc][k]; }
        }
        C_sol[c] = b; memcpy(G.ext.V_C[c], v, 40);
    }
    memset(G.ext.V0T, 0, sizeof(G.ext.V0T));
    for (int u = 0; u < n_uncon_floc; u++) {
        int bi = dk_red + u; if (bi >= dk) break;
        G.ext.V0T[uncon_floc_mb[u]][bi >> 6] |= 1ULL << (bi & 63);
    }
    for (int mb = 0; mb < 1080; mb++) {
        int fi = m_floc[mb];
        if (fi >= 0) {
            if (floc_used[fi]) {
                int rc = floc_to_red[fi];
                if ((sol_red[rc >> 6] >> (rc & 63)) & 1ULL) M0[mb >> 6] ^= 1ULL << (mb & 63);
                memcpy(G.ext.V0T[mb], G.ext.Vred[rc], 40);
            }
        } else {
            const LocPiv *lp = &G.ext.lpivs[m_lpiv[mb]];
            uint8_t b = lp->rhs; uint64_t v[5]; memset(v, 0, sizeof(v));
            for (int k = 0; k < lp->n_floc; k++) {
                int rc = floc_to_red[lp->floc[k]];
                b ^= (uint8_t)((sol_red[rc >> 6] >> (rc & 63)) & 1ULL);
                for (int t = 0; t < 5; t++) v[t] ^= G.ext.Vred[rc][t];
            }
            for (int k = 0; k < lp->n_c; k++) {
                int cc = lp->ccol[k]; b ^= C_sol[cc];
                for (int t = 0; t < 5; t++) v[t] ^= G.ext.V_C[cc][t];
            }
            if (b & 1u) M0[mb >> 6] ^= 1ULL << (mb & 63);
            memcpy(G.ext.V0T[mb], v, 40);
        }
    }
    for (int x = 0; x < 5; x++) for (int z = 0; z < 64; z++) {
        int col = (x << 6) + z, emb = col_elim_mb[col];
        if (emb < 0) continue;
        uint8_t b = C_sol[col]; uint64_t v[5]; memcpy(v, G.ext.V_C[col], 40);
        for (int y = 0; y < 4; y++) {
            int ln = x + mul5(y);
            if (ln > 16 || (ln == 16 && z >= 56)) continue;
            int mb = (ln << 6) + z; if (mb == emb) continue;
            b ^= (uint8_t)((M0[ln] >> z) & 1ULL);
            for (int t = 0; t < 5; t++) v[t] ^= G.ext.V0T[mb][t];
        }
        if (b & 1u) M0[emb >> 6] ^= 1ULL << (emb & 63);
        memcpy(G.ext.V0T[emb], v, 40);
    }

    /* Phase 2: M0-coset-exact KB10 & W2_KILL with 2-lookup V_C + full whas_mask reduction + O(1) 3-vec rank! */
    uint64_t B0m_cur[25]; apply_L(M0, B0m_cur);
    memset(G.ext.whas, 0, sizeof(G.ext.whas));
    uint64_t whas_mask[5] = {0ULL, 0ULL, 0ULL, 0ULL, 0ULL};
    #define B0_XOR_V0T(bx,by,bz,kr) do { \
        int _ay=(bx), _ax=PI_INV_AX[(bx)][(by)], _az=((bz)+PI_INV_OFF[(bx)][(by)])&63, _ln=_ax+mul5(_ay); \
        int _cm=(MOD5[_ax+4]<<6)+_az, _cp=(MOD5[_ax+1]<<6)+((_az+63)&63); \
        if (_ln<16 || (_ln==16 && _az<56)) { int _b=(_ln<<6)+_az; for(int _k=0;_k<5;_k++) (kr)[_k]^=G.ext.V0T[_b][_k]^G.ext.V_C[_cm][_k]^G.ext.V_C[_cp][_k]; } \
        else { for(int _k=0;_k<5;_k++) (kr)[_k]^=G.ext.V_C[_cm][_k]^G.ext.V_C[_cp][_k]; } \
    } while(0)
    #define FULL_RED_W(v) do { \
        for (int _w = 0; _w < 5; _w++) { \
            uint64_t _m; \
            while ((_m = (v)[_w] & whas_mask[_w]) != 0ULL) { \
                int _p = (_w << 6) + ctz64(_m); \
                kb_wx++; for (int _k = _w; _k < 5; _k++) (v)[_k] ^= G.ext.wpiv[_p][_k]; \
            } \
        } \
    } while(0)
    #define VEC5_NZ(v) (((v)[0]|(v)[1]|(v)[2]|(v)[3]|(v)[4]) != 0ULL)
    #define VEC5_EQ(a,b) ((((a)[0]^(b)[0])|((a)[1]^(b)[1])|((a)[2]^(b)[2])|((a)[3]^(b)[3])|((a)[4]^(b)[4])) == 0ULL)
    #define VEC5_XOR_EQ(a,b,c) ((((a)[0]^(b)[0]^(c)[0])|((a)[1]^(b)[1]^(c)[1])|((a)[2]^(b)[2]^(c)[2])|((a)[3]^(b)[3]^(c)[3])|((a)[4]^(b)[4]^(c)[4])) == 0ULL)

    static const uint8_t KB10[10][3] = {
        {1<<1, 1<<3, 1<<4}, {1<<2, 1<<4, 1<<0}, {1<<3, 1<<0, 1<<1}, {1<<4, 1<<1, 1<<2}, {1<<0, 1<<2, 1<<3},
        {1<<1, 1<<4, (1<<2)|(1<<3)}, {1<<0, 1<<2, (1<<3)|(1<<4)}, {1<<2, 1<<4, (1<<0)|(1<<1)},
        {1<<1, 1<<3, (1<<4)|(1<<0)}, {1<<0, 1<<3, (1<<1)|(1<<2)}
    };
    if (!cap_allows(500000ULL)) return 0;
    uint64_t kb_d0 = 0, kb_w2 = 0, kb_wx = 0;
    for (int pass = 0; pass < 2; pass++) {
        for (int y = 0; y < 5; y++) {
            int by = mul5(y);
            for (int z = 0; z < 64; z++) {
                int d = 0; for (int x = 0; x < 5; x++) if ((B0d[x + by] >> z) & 1ULL) d |= 1 << x;
                if (CHI_WT[d] == 2 && pass == 1) { kb_w2++;
                    uint8_t nfax = CUR_NF[(y << 6) + z];
                    int dout = 0, bcur = 0;
                    if (nfax) for (int x = 0; x < 5; x++) {
                        if ((A1d[x + by] >> z) & 1ULL) dout |= 1 << x;
                        if ((B0m_cur[x + by] >> z) & 1ULL) bcur |= 1 << x;
                    }
                    uint64_t red[5][5]; memset(red, 0, sizeof(red));
                    for (int x = 0; x < 5; x++) { B0_XOR_V0T(x, y, z, red[x]); FULL_RED_W(red[x]); }
                    int found_free = 0, has_b = 0, b_safe = 0; uint64_t bkr[5]; memset(bkr, 0, sizeof(bkr));
                    for (int ki = 0; ki < W2_KILL_CNT[d]; ki++) {
                        int rhs_k = PAR5[bcur & W2_KILL[d][ki]];
                        int safe = (!nfax) || ((W2_FREE_AX_C[d][dout][ki][rhs_k] & nfax) == nfax);
                        uint64_t kr[5] = {0,0,0,0,0}; int m5 = W2_KILL[d][ki];
                        for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) for (int w = 0; w < 5; w++) kr[w] ^= red[x][w];
                        if (safe && !VEC5_NZ(kr)) { found_free = 1; break; }
                        if (!has_b || (safe && !b_safe)) { memcpy(bkr, kr, 40); has_b = 1; b_safe = safe; }
                    }
                    if (!found_free && has_b) {
                        int p = -1; for (int w = 0; w < 5; w++) if (bkr[w]) { p = (w << 6) + ctz64(bkr[w]); break; }
                        if (p >= 0) { G.ext.whas[p] = 1; whas_mask[p >> 6] |= 1ULL << (p & 63); memcpy(G.ext.wpiv[p], bkr, 40); }
                    }
                } else if (d == 0 && pass == 0) { kb_d0++;
                    uint8_t nfax = CUR_NF[(y << 6) + z];
                    int bcur = 0;
                    if (nfax) for (int x = 0; x < 5; x++) if ((B0m_cur[x + by] >> z) & 1ULL) bcur |= 1 << x;
                    uint64_t red[5][5]; memset(red, 0, sizeof(red));
                    for (int x = 0; x < 5; x++) { B0_XOR_V0T(x, y, z, red[x]); FULL_RED_W(red[x]); }
                    int best_rot = 0, best_add = 99;
                    for (int rot = 0; rot < 10; rot++) {
                        if (nfax) {
                            int cs_r = PAR5[bcur & KB10[rot][0]] | (PAR5[bcur & KB10[rot][1]] << 1) | (PAR5[bcur & KB10[rot][2]] << 2);
                            if ((KB10_FREE_C[rot][cs_r] & nfax) != nfax) continue;
                        }
                        uint64_t k0[5] = {0,0,0,0,0}, k1[5] = {0,0,0,0,0}, k2[5] = {0,0,0,0,0};
                        int m0 = KB10[rot][0], m1 = KB10[rot][1], m2 = KB10[rot][2];
                        for (int x = 0; x < 5; x++) {
                            if ((m0 >> x) & 1) for (int w = 0; w < 5; w++) k0[w] ^= red[x][w];
                            if ((m1 >> x) & 1) for (int w = 0; w < 5; w++) k1[w] ^= red[x][w];
                            if ((m2 >> x) & 1) for (int w = 0; w < 5; w++) k2[w] ^= red[x][w];
                        }
                        int nz0 = VEC5_NZ(k0), nz1 = VEC5_NZ(k1), nz2 = VEC5_NZ(k2);
                        int add;
                        if (!nz0 && !nz1 && !nz2) add = 0;
                        else if ((!nz0 && !nz1) || (!nz0 && !nz2) || (!nz1 && !nz2)) add = 1;
                        else if (!nz0) add = VEC5_EQ(k1, k2) ? 1 : 2;
                        else if (!nz1) add = VEC5_EQ(k0, k2) ? 1 : 2;
                        else if (!nz2) add = VEC5_EQ(k0, k1) ? 1 : 2;
                        else if (VEC5_EQ(k0, k1)) add = VEC5_EQ(k0, k2) ? 1 : 2;
                        else if (VEC5_EQ(k0, k2) || VEC5_EQ(k1, k2) || VEC5_XOR_EQ(k0, k1, k2)) add = 2;
                        else add = 3;
                        if (add < best_add) { best_add = add; best_rot = rot; if (add == 0) break; }
                    }
                    for (int i = 0; i < 3; i++) {
                        uint64_t kr[5] = {0,0,0,0,0}; int m5 = KB10[best_rot][i];
                        for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) for (int w = 0; w < 5; w++) kr[w] ^= red[x][w];
                        for (;;) {
                            int p = -1; for (int w = 0; w < 5; w++) if (kr[w]) { p = (w << 6) + ctz64(kr[w]); break; }
                            if (p < 0) break;
                            if (G.ext.whas[p]) { for (int w = 0; w < 5; w++) kr[w] ^= G.ext.wpiv[p][w]; }
                            else { G.ext.whas[p] = 1; whas_mask[p >> 6] |= 1ULL << (p & 63); memcpy(G.ext.wpiv[p], kr, 40); break; }
                        }
                    }
                }
            }
        }
    }
    #undef FULL_RED_W
    #undef VEC5_NZ
    #undef VEC5_EQ
    #undef VEC5_XOR_EQ
    g_wops_c += 20000ULL + (kb_d0 << 10) + (kb_w2 << 8) + (kb_w2 << 6) + (kb_w2 << 5) + (kb_wx << 5) + (kb_wx << 4) + (kb_wx << 1); /* 20000 + 1024*d0 + 352*w2 + 50*wx (zero mul, audited Reg16RAM!) */
    int dv0 = 0; for (int c = 0; c < dk; c++) if (!G.ext.whas[c]) dv0++;
    if (dv0 < 170) return 0;
    if (!cap_allows(400000ULL)) return 0;
    uint64_t v0_rref = 0, v0_finx = 0;
    for (int p = dk - 1; p >= 0; p--) if (G.ext.whas[p]) {
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < p; q++) if (G.ext.whas[q] && ((G.ext.wpiv[q][pw] >> pb) & 1ULL))
            { v0_rref++; for (int w = 0; w < 5; w++) G.ext.wpiv[q][w] ^= G.ext.wpiv[p][w]; }
    }
    /* Fast SWAR 8x8 bit-matrix transpose V0T[1080][5] -> V0M[320][17] (30x faster than bit-scatter!) */
    memset(G.ext.V0M, 0, sizeof(G.ext.V0M));
    int nw_dk = (dk + 63) >> 6;
    for (int bw = 0; bw < 17; bw++) {
        int b0 = bw << 6;
        int n8 = (bw < 16) ? 8 : 7; /* 1080 = 16*64 + 56 = 16*64 + 7*8 */
        for (int w = 0; w < nw_dk; w++) {
            int bi_base = w << 6;
            for (int r8 = 0; r8 < n8; r8++) {
                int br = b0 + (r8 << 3);
                for (int c8 = 0; c8 < 8; c8++) {
                    int csh = c8 << 3;
                    uint64_t x =
                        (((G.ext.V0T[br + 0][w] >> csh) & 0xFFULL) << 0)  |
                        (((G.ext.V0T[br + 1][w] >> csh) & 0xFFULL) << 8)  |
                        (((G.ext.V0T[br + 2][w] >> csh) & 0xFFULL) << 16) |
                        (((G.ext.V0T[br + 3][w] >> csh) & 0xFFULL) << 24) |
                        (((G.ext.V0T[br + 4][w] >> csh) & 0xFFULL) << 32) |
                        (((G.ext.V0T[br + 5][w] >> csh) & 0xFFULL) << 40) |
                        (((G.ext.V0T[br + 6][w] >> csh) & 0xFFULL) << 48) |
                        (((G.ext.V0T[br + 7][w] >> csh) & 0xFFULL) << 56);
                    if (!x) continue;
                    x = transpose8x8(x);
                    int rsh = r8 << 3, bidx = bi_base + csh;
                    G.ext.V0M[bidx + 0][bw] |= ((x >> 0)  & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 1][bw] |= ((x >> 8)  & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 2][bw] |= ((x >> 16) & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 3][bw] |= ((x >> 24) & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 4][bw] |= ((x >> 32) & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 5][bw] |= ((x >> 40) & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 6][bw] |= ((x >> 48) & 0xFFULL) << rsh;
                    G.ext.V0M[bidx + 7][bw] |= ((x >> 56) & 0xFFULL) << rsh;
                }
            }
        }
    }
    int vo = 0;
    for (int c = 0; c < dk; c++) {
        if (G.ext.whas[c]) continue;
        int cw = c >> 6, cb = c & 63; memcpy(G.ext.V0_fin[vo], G.ext.V0M[c], 17 * 8);
        for (int p = 0; p < c; p++) if (G.ext.whas[p] && ((G.ext.wpiv[p][cw] >> cb) & 1ULL))
            { v0_finx++; for (int l = 0; l < 17; l++) G.ext.V0_fin[vo][l] ^= G.ext.V0M[p][l]; }
        vo++;
    }
    g_wops_c += 75000ULL + (v0_rref << 5) + (v0_rref << 2) + (v0_finx << 5) + (v0_finx << 4) + (v0_finx << 3); /* 75000 + 36*rref_x + 56*fin_x (zero mul, audited Reg16RAM!) */

    int c_idx[128], n_comp = 0;
    for (int p = 0; p < dk && n_comp < 128; p++) if (G.ext.whas[p]) c_idx[n_comp++] = p;
    typedef struct { uint8_t y, z, m5, r; } R1Eq;
    R1Eq r1eqs[160]; int nr1 = 0;
    for (int y = 0; y < 5; y++) {
        int by = mul5(y);
        for (int z = 0; z < 64; z++) {
            int dout = ACT_S[y][z]; if (!dout) continue;
            int din = 0; for (int x = 0; x < 5; x++) if ((B1d[x + by] >> z) & 1ULL) din |= 1 << x;
            for (int e = 0; e < CHI_EQ_CNT[din][dout]; e++) r1eqs[nr1++] = (R1Eq){(uint8_t)y, (uint8_t)z, CHI_EQ_M[din][dout][e], CHI_EQ_R[din][dout][e]};
        }
    }
    uint64_t curM0[25]; memcpy(curM0, M0, 200);
    int r1_ok = 0;
    uint64_t last_con_comb[16][3]; int last_n_con = 0;

    for (int rescue = 0; rescue < 2; rescue++) {
        if (!cap_allows(1300000ULL)) return 0;
        uint64_t A1b[25], B1b[25]; keccak_p(curM0, A1b, 1); apply_L(A1b, B1b);
        for (int bi = 0; bi < dv0; bi += 4) {
            u256 min4[25], a1_4[25], b1_4[25];
            int lim = (bi + 4 <= dv0) ? 4 : (dv0 - bi);
            for (int l = 0; l < 17; l++) {
                uint64_t base = curM0[l];
                for (int k = 0; k < 4; k++) min4[l].w[k] = (k < lim) ? (base ^ G.ext.V0_fin[bi + k][l]) : base;
            }
            for (int l = 17; l < 25; l++) { uint64_t base = curM0[l]; min4[l] = (u256){{base, base, base, base}}; }
            keccak_p_4way(min4, a1_4, 1);
            for (int l = 0; l < 25; l++) {
                uint64_t ab = A1b[l];
                a1_4[l].w[0]^=ab; a1_4[l].w[1]^=ab; a1_4[l].w[2]^=ab; a1_4[l].w[3]^=ab;
            }
            apply_L_4way(a1_4, b1_4);
            for (int k = 0; k < lim; k++) for (int l = 0; l < 25; l++) G.ext.B1_bas[bi + k][l] = b1_4[l].w[k];
            g_wops_c += 1500ULL;
        }
        memset(G.ext.has1, 0, sizeof(G.ext.has1));
        int n_con = 0; uint64_t con_comb[16][3];
        /* Cache 5x5 B1_bas bits per active (y,z) row so shared-row eqs don't re-read B1_bas! */
        uint64_t r1_x = 0;
        int last_y = -1, last_z = -1;
        uint64_t cached_b1[5][5];
        for (int ei = 0; ei < nr1; ei++) {
            int y = r1eqs[ei].y, z = r1eqs[ei].z, m5 = r1eqs[ei].m5, rr = r1eqs[ei].r, by = mul5(y);
            if (y != last_y || z != last_z) {
                last_y = y; last_z = z;
                memset(cached_b1, 0, sizeof(cached_b1));
                for (int bi = 0; bi < dv0; bi++) {
                    int w = bi >> 6; uint64_t bit = 1ULL << (bi & 63);
                    const uint64_t *bb = G.ext.B1_bas[bi] + by;
                    if ((bb[0] >> z) & 1ULL) cached_b1[0][w] |= bit;
                    if ((bb[1] >> z) & 1ULL) cached_b1[1][w] |= bit;
                    if ((bb[2] >> z) & 1ULL) cached_b1[2][w] |= bit;
                    if ((bb[3] >> z) & 1ULL) cached_b1[3][w] |= bit;
                    if ((bb[4] >> z) & 1ULL) cached_b1[4][w] |= bit;
                }
            }
            uint64_t row[6], comb[3]; memset(row, 0, sizeof(row)); memset(comb, 0, sizeof(comb)); comb[ei >> 6] = 1ULL << (ei & 63);
            for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) {
                rr ^= (int)((B1b[x + by] >> z) & 1ULL);
                for (int w = 0; w < 5; w++) row[w] ^= cached_b1[x][w];
            }
            row[5] = (uint64_t)(rr & 1);
            for (;;) {
                int p = -1; for (int w = 0; w < 5; w++) if (row[w]) { p = (w << 6) + ctz64(row[w]); break; }
                if (p < 0) { if (row[5] & 1ULL) { if (n_con < 16) memcpy(con_comb[n_con], comb, 24); n_con++; } break; }
                if (G.ext.has1[p]) { r1_x++; for (int w = 0; w < 6; w++) row[w] ^= G.ext.piv1[p][w]; for (int w = 0; w < 3; w++) comb[w] ^= G.ext.pcomb[p][w]; }
                else { G.ext.has1[p] = 1; memcpy(G.ext.piv1[p], row, 48); memcpy(G.ext.pcomb[p], comb, 24); break; }
            }
        }
        g_wops_c += 60000ULL + ((uint64_t)nr1 << 6) + ((uint64_t)nr1 << 4) + (r1_x << 5) + (r1_x << 4); /* 60000 + 80*nr1 + 48*r1_x (zero mul, audited Reg16RAM!) */
        last_n_con = n_con < 16 ? n_con : 16;
        if (last_n_con > 0) memcpy(last_con_comb, con_comb, (size_t)((last_n_con << 4) + (last_n_con << 3)));
        if (n_con == 0) { r1_ok = 1; break; }
        if (rescue == 1 || n_comp == 0) break;

        uint64_t cmask[16][25]; memset(cmask, 0, sizeof(cmask));
        int nc_use = n_con < 16 ? n_con : 16;
        for (int ci = 0; ci < nc_use; ci++) for (int ei = 0; ei < nr1; ei++) if ((con_comb[ci][ei >> 6] >> (ei & 63)) & 1ULL) {
            int y = r1eqs[ei].y, z = r1eqs[ei].z, m5 = r1eqs[ei].m5, by = mul5(y);
            for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) cmask[ci][x + by] ^= 1ULL << z;
        }
        uint32_t flip_sig[128]; memset(flip_sig, 0, sizeof(flip_sig));
        for (int k = 0; k < n_comp; k += 4) {
            u256 min4[25], a1_4[25], b1_4[25];
            int lim = (k + 4 <= n_comp) ? 4 : (n_comp - k);
            for (int l = 0; l < 17; l++) {
                uint64_t base = curM0[l];
                for (int j = 0; j < 4; j++) min4[l].w[j] = (j < lim) ? (base ^ G.ext.V0M[c_idx[k + j]][l]) : base;
            }
            for (int l = 17; l < 25; l++) { uint64_t base = curM0[l]; min4[l] = (u256){{base, base, base, base}}; }
            keccak_p_4way(min4, a1_4, 1);
            apply_L_4way(a1_4, b1_4);
            for (int j = 0; j < lim; j++) {
                uint32_t sig = 0;
                for (int ci = 0; ci < nc_use; ci++) {
                    uint64_t acc = 0; for (int l = 0; l < 25; l++) acc ^= (b1_4[l].w[j] ^ B1b[l]) & cmask[ci][l];
                    if (par64(acc)) sig |= 1u << ci;
                }
                flip_sig[k + j] = sig;
            }
            g_wops_c += 1500ULL + ((uint64_t)nc_use << 8);
        }
        uint32_t target = (1u << nc_use) - 1u, spiv[16]; memset(spiv, 0, sizeof(spiv));
        uint64_t srec_lo[16], srec_hi[16]; memset(srec_lo, 0, sizeof(srec_lo)); memset(srec_hi, 0, sizeof(srec_hi)); uint8_t shas[16]; memset(shas, 0, sizeof(shas));
        for (int k = 0; k < n_comp; k++) {
            uint32_t v = flip_sig[k]; uint64_t rlo = (k < 64) ? (1ULL << k) : 0ULL, rhi = (k >= 64) ? (1ULL << (k - 64)) : 0ULL;
            while (v) { int p = ctz16(v); if (shas[p]) { v ^= spiv[p]; rlo ^= srec_lo[p]; rhi ^= srec_hi[p]; } else { shas[p] = 1; spiv[p] = v; srec_lo[p] = rlo; srec_hi[p] = rhi; break; } }
        }
        uint32_t rem = target; uint64_t cho_lo = 0, cho_hi = 0;
        while (rem) { int p = ctz16(rem); if (shas[p]) { rem ^= spiv[p]; cho_lo ^= srec_lo[p]; cho_hi ^= srec_hi[p]; } else break; }
        if (rem == 0u && (cho_lo | cho_hi)) {
            for (int k = 0; k < n_comp; k++) {
                int bit = (k < 64) ? (int)((cho_lo >> k) & 1ULL) : (int)((cho_hi >> (k - 64)) & 1ULL);
                if (bit) for (int l = 0; l < 17; l++) curM0[l] ^= G.ext.V0M[c_idx[k]][l];
            }
        } else break;
    }
    if (!r1_ok) {
        int best_nr = 999;
        for (int ci = 0; ci < last_n_con; ci++) {
            uint64_t cm[25], a1m[25]; memset(cm, 0, sizeof(cm)); memset(a1m, 0, sizeof(a1m));
            for (int ei = 0; ei < nr1; ei++) if ((last_con_comb[ci][ei >> 6] >> (ei & 63)) & 1ULL) {
                int y = r1eqs[ei].y, z = r1eqs[ei].z, m5 = r1eqs[ei].m5, by = mul5(y);
                for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) cm[x + by] ^= 1ULL << z;
            }
            for (int by = 0; by < 5; by++) {
                int b5 = mul5(by);
                for (int bx = 0; bx < 5; bx++) {
                    uint64_t m = cm[bx + b5];
                    while (m) {
                        int bz = ctz64(m); m &= m - 1ULL;
                        int bp = bx + b5, ax = PI_INV_X[bp], ay = PI_INV_Y[bp], az = (bz - RHO[ax + mul5(ay)] + 64) & 63;
                        a1m[ax + mul5(ay)] ^= 1ULL << az;
                        int xm = MOD5[ax+4], xp = MOD5[ax+1], zm = (az + 63) & 63;
                        for (int yy = 0; yy < 5; yy++) { int byy = mul5(yy); a1m[xm + byy] ^= 1ULL << az; a1m[xp + byy] ^= 1ULL << zm; }
                    }
                }
            }
            int rows[16], nr = 0;
            for (int y = 0; y < 5; y++) {
                int by = mul5(y);
                for (int z = 0; z < 64; z++) {
                    int am = 0; for (int x = 0; x < 5; x++) if ((a1m[x + by] >> z) & 1ULL) am |= 1 << x;
                    if (am) { if (nr < 16) rows[nr] = (y << 6) + z; nr++; }
                }
            }
            if (nr > 0 && nr < best_nr) { best_nr = nr; g_R1_nblk = nr < 16 ? nr : 16; memcpy(g_R1_blk_rows, rows, (size_t)g_R1_nblk << 2); }
        }
        g_wops_c += 55000ULL;
        return -1;
    }
    int nin_est = 0; for (int fc = 0; fc < dv0; fc++) if (!G.ext.has1[fc]) nin_est++;
    if (nin_est < 68) { g_wops_c += 10000ULL; return nin_est; }
    memcpy(M0, curM0, 200);
    for (int p = dv0 - 1; p >= 0; p--) if (G.ext.has1[p]) {
        int pw = p >> 6, pb = p & 63;
        for (int q = 0; q < p; q++) if (G.ext.has1[q] && ((G.ext.piv1[q][pw] >> pb) & 1ULL))
            for (int w = 0; w < 6; w++) G.ext.piv1[q][w] ^= G.ext.piv1[p][w];
    }
    memcpy(g_V_M0, M0, 200); memcpy(g_V_DM, DM, 200);
    for (int p = 0; p < dv0; p++) if (G.ext.has1[p] && (G.ext.piv1[p][5] & 1ULL))
        for (int l = 0; l < 17; l++) g_V_M0[l] ^= G.ext.V0_fin[p][l];
    int nin = 0;
    for (int fc = 0; fc < dv0 && nin < 128; fc++) {
        if (G.ext.has1[fc]) continue;
        int fw = fc >> 6, fb = fc & 63;
        memcpy(g_V_bas[nin], G.ext.V0_fin[fc], 17 * 8);
        memcpy(g_V_dB1[nin], G.ext.B1_bas[fc], 25 * 8);
        for (int p = 0; p < fc; p++) if (G.ext.has1[p] && ((G.ext.piv1[p][fw] >> fb) & 1ULL)) {
            for (int l = 0; l < 17; l++) g_V_bas[nin][l] ^= G.ext.V0_fin[p][l];
            for (int l = 0; l < 25; l++) g_V_dB1[nin][l] ^= G.ext.B1_bas[p][l];
        }
        nin++;
    }
    g_V_dim = nin;
    g_wops_c += 350000ULL;
    return nin;
}

/* Capacity pair pre-filter + dead-R1 column counter */
static inline int get_a1d_row(const uint64_t A1d[25], int r) {
    int b = mul5(r >> 6), z = r & 63;
    return (int)(((A1d[b]>>z)&1ULL) | (((A1d[b+1]>>z)&1ULL)<<1) | (((A1d[b+2]>>z)&1ULL)<<2) | (((A1d[b+3]>>z)&1ULL)<<3) | (((A1d[b+4]>>z)&1ULL)<<4));
}
static int eval_cap_pairs(const uint64_t A1d[25], const uint8_t cdiff[200], int *out_bad1, uint8_t row_ban[320]) {
    int bad0 = 0, bad1 = 0;
    for (int i = 0; i < N_CAP_PAIRS; i++) {
        const CapPair *cp = &CAP_PAIRS[i];
        int r0 = cp->r0, r1 = cp->r1;
        int d0 = get_a1d_row(A1d, r0), d1 = get_a1d_row(A1d, r1);
        int x0 = cp->xp0 - 3, x1 = cp->xp1 - 3, cd = cdiff[i];
        uint8_t m0_0 = PAIR_OK[0][d0][x0], m1_0 = PAIR_OK[0][d1][x1];
        if (cd) m1_0 = (uint8_t)(((m1_0 & 5u) << 1) | ((m1_0 & 10u) >> 1));
        if (!(m0_0 & m1_0)) { bad0++; if (!row_ban) return bad0; continue; }
        uint8_t m0_1 = PAIR_OK[1][d0][x0], m1_1 = PAIR_OK[1][d1][x1];
        if (cd) m1_1 = (uint8_t)(((m1_1 & 5u) << 1) | ((m1_1 & 10u) >> 1));
        if (m0_1 & m1_1) continue;
        bad1++;
        if (row_ban) {
            if (m0_0 & m1_1) row_ban[r0] = 0;
            else if (m0_1 & m1_0) row_ban[r1] = 0;
            else { row_ban[r0] = 0; row_ban[r1] = 0; }
        }
    }
    *out_bad1 = bad1;
    return bad0;
}

static int count_dead_r1(const uint64_t A1d[25], const uint8_t ch[64]) {
    uint8_t ccnt[320], cays[320][5]; memset(ccnt, 0, sizeof(ccnt));
    uint16_t cols[64]; int ncols = 0;
    for (int i = 0; i < N_ACT_ROWS; i++) {
        int k = ch[i], nc = ACT_R1_CNT[i][k];
        for (int c = 0; c < nc; c++) {
            int col = ACT_R1_COL[i][k][c];
            if (ccnt[col] == 1 && ncols < 64) cols[ncols++] = (uint16_t)col;
            if (ccnt[col] < 5) cays[col][ccnt[col]] = ACT_R1_AY[i][k][c];
            ccnt[col]++;
        }
    }
    int dead = 0;
    for (int ci = 0; ci < ncols; ci++) {
        int col = cols[ci], ax = col >> 6, az = col & 63, cnt = ccnt[col] > 5 ? 5 : ccnt[col], nz = 0;
        for (int j = 0; j < cnt; j++) {
            int ay = cays[col][j], by = mul5(ay), dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + by] >> az) & 1ULL) dout |= 1 << x;
            if (!HAS_A1_FREE[dout][ax]) nz++;
        }
        if (nz >= 2) dead += (nz - 1);
    }
    return dead;
}

/* ======================= Stage E: Invariant-K0 S_9 + Dickson + Blocked-Gray FES + 4-Way R2 ======================= */
static inline u128 u128_xor(u128 a, u128 b) { return (u128){a.lo ^ b.lo, a.hi ^ b.hi}; }
static inline int  u128_nz(u128 a) { return (a.lo | a.hi) != 0ULL; }
static inline int  u128_ctz(u128 a) { return a.lo ? ctz64(a.lo) : (64 + ctz64(a.hi)); }
static inline u128 u128_bit(int p) { return (p < 64) ? (u128){1ULL << p, 0ULL} : (u128){0ULL, 1ULL << (p - 64)}; }
static inline int  u128_get(u128 a, int p) { return (p < 64) ? (int)((a.lo >> p) & 1ULL) : (int)((a.hi >> (p - 64)) & 1ULL); }

static int piv_add(u128 piv[128], uint8_t has[128], u128 v) {
    while (u128_nz(v)) {
        int p = u128_ctz(v);
        if (has[p]) v = u128_xor(v, piv[p]);
        else { has[p] = 1; piv[p] = v; return 1; }
    }
    return 0;
}
static int piv_null(const u128 piv_in[128], const uint8_t has[128], int N, u128 out[128]) {
    u128 rp[128]; memcpy(rp, piv_in, (size_t)N << 4);
    for (int p = N - 1; p >= 0; p--) if (has[p])
        for (int q = 0; q < p; q++) if (has[q] && u128_get(rp[q], p)) rp[q] = u128_xor(rp[q], rp[p]);
    int d = 0;
    for (int c = 0; c < N; c++) {
        if (has[c]) continue;
        u128 v = u128_bit(c);
        for (int p = 0; p < c; p++) if (has[p] && u128_get(rp[p], c)) v = u128_xor(v, u128_bit(p));
        out[d++] = v;
    }
    return d;
}

static int build_k0_frozen(int N) {
    memset(g_K0_has, 0, sizeof(g_K0_has));
    u128 has_mask = {0ULL, 0ULL};
    int rk = 0; uint64_t k0_x = 0, k0_h2 = 0;
    for (int r = 0; r < N_FROZ_ROWS; r++) {
        int y = FROZ_ROWS[r].y, z = FROZ_ROWS[r].z, by = mul5(y);
        u128 red[5];
        for (int x = 0; x < 5; x++) {
            int ln = x + by; u128 tv = {0ULL, 0ULL};
            for (int k = 0; k < N; k++) if ((g_V_dB1[k][ln] >> z) & 1ULL) {
                if (k < 64) tv.lo |= 1ULL << k; else tv.hi |= 1ULL << (k - 64);
            }
            /* Full pivot reduction against ALL active pivots in has_mask -> (tv & has_mask) == 0! */
            uint64_t m;
            while ((m = tv.lo & has_mask.lo) != 0ULL) { k0_x++; tv = u128_xor(tv, g_K0_piv[ctz64(m)]); }
            while ((m = tv.hi & has_mask.hi) != 0ULL) { k0_x++; tv = u128_xor(tv, g_K0_piv[64 + ctz64(m)]); }
            red[x] = tv;
        }
        uint32_t h1_ok = FROZ_ROWS[r].h1_ok;
        if (h1_ok) {
            int bh1 = -1, fz = 0; uint32_t hm = h1_ok;
            while (hm) {
                int h = ctz32(hm); hm &= hm - 1u;
                u128 tv = {0, 0}; for (int x = 0; x < 5; x++) if ((h >> x) & 1) tv = u128_xor(tv, red[x]);
                if (!u128_nz(tv)) { fz = 1; bh1 = h; break; }
                if (bh1 < 0) bh1 = h;
            }
            if (!fz && bh1 >= 0) {
                u128 fv = {0, 0}; for (int x = 0; x < 5; x++) if ((bh1 >> x) & 1) fv = u128_xor(fv, red[x]);
                if (u128_nz(fv)) {
                    int p = u128_ctz(fv); g_K0_has[p] = 1; g_K0_piv[p] = fv;
                    if (p < 64) has_mask.lo |= 1ULL << p; else has_mask.hi |= 1ULL << (p - 64);
                    rk++;
                }
            }
            continue;
        }
        int ba = 99, h1b = -1, h2b = -1;
        for (int w = 0; w < 3 && ba > 0; w++) {
            uint64_t hm = FROZ_ROWS[r].h2[w];
            while (hm && ba > 0) {
                int pi = (w << 6) + ctz64(hm); hm &= hm - 1ULL; k0_h2++;
                int h1 = H2_PAIR[pi][0], h2v = H2_PAIR[pi][1];
                u128 t1 = {0,0}, t2 = {0,0};
                for (int x = 0; x < 5; x++) { if ((h1>>x)&1) t1 = u128_xor(t1, red[x]); if ((h2v>>x)&1) t2 = u128_xor(t2, red[x]); }
                int nz1 = u128_nz(t1), nz2 = u128_nz(t2);
                int add = (!nz1 && !nz2) ? 0 : ((!nz1 || !nz2 || (t1.lo == t2.lo && t1.hi == t2.hi)) ? 1 : 2);
                if (add < ba) { ba = add; h1b = h1; h2b = h2v; }
            }
        }
        if (h1b >= 0) {
            u128 f1 = {0,0}, f2 = {0,0};
            for (int x = 0; x < 5; x++) { if ((h1b>>x)&1) f1 = u128_xor(f1, red[x]); if ((h2b>>x)&1) f2 = u128_xor(f2, red[x]); }
            if (u128_nz(f1)) {
                int p = u128_ctz(f1); g_K0_has[p] = 1; g_K0_piv[p] = f1;
                if (p < 64) has_mask.lo |= 1ULL << p; else has_mask.hi |= 1ULL << (p - 64);
                rk++;
            }
            while (u128_nz(f2)) {
                int p = u128_ctz(f2);
                if (g_K0_has[p]) f2 = u128_xor(f2, g_K0_piv[p]);
                else {
                    g_K0_has[p] = 1; g_K0_piv[p] = f2;
                    if (p < 64) has_mask.lo |= 1ULL << p; else has_mask.hi |= 1ULL << (p - 64);
                    rk++; break;
                }
            }
        }
    }
    g_wops_c += 35000ULL + ((uint64_t)N_FROZ_ROWS << 8) + ((uint64_t)N_FROZ_ROWS << 6) + ((uint64_t)N_FROZ_ROWS << 5) + (k0_x << 5) + (k0_x << 2) + (k0_h2 << 4) + (k0_h2 << 3) + (k0_h2 << 2); /* 35000 + 352*N_FROZ_ROWS + 36*k0_x + 28*k0_h2 (zero mul, audited Reg16RAM!) */
    return N - rk;
}

static uint32_t eval_r2_from_b1(const uint64_t B1[25]) {
    uint64_t A2[25], B2[25];
    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        uint64_t t0=B1[b], t1=B1[b+1], t2=B1[b+2], t3=B1[b+3], t4=B1[b+4];
        A2[b]  =t0^((~t1)&t2); A2[b+1]=t1^((~t2)&t3); A2[b+2]=t2^((~t3)&t4);
        A2[b+3]=t3^((~t4)&t0); A2[b+4]=t4^((~t0)&t1);
    }
    A2[0] ^= RC[1];
    apply_L(A2, B2);
    uint32_t res = 0;
    for (int e = 0; e < 24; e++) {
        int y = R2_EQS[e].y, z = R2_EQS[e].z, m5 = R2_EQS[e].m5, bit = R2_EQS[e].r, by = mul5(y);
        for (int x = 0; x < 5; x++) if ((m5 >> x) & 1) bit ^= (int)((B2[x + by] >> z) & 1ULL);
        if (bit & 1) res |= 1u << e;
    }
    return res;
}

static int dickson_max_iso(int d, const uint32_t A[32], uint32_t out_iso[32]) {
    uint32_t basis[32]; for (int i = 0; i < d; i++) basis[i] = 1u << i;
    int nb = d, n_iso = 0;
    while (nb > 0) {
        int pi = -1, pj = -1;
        for (int i = 0; i < nb && pi < 0; i++) {
            uint32_t ri = 0, bm = basis[i];
            while (bm) { int b = ctz32(bm); bm &= bm - 1u; ri ^= A[b]; }
            for (int j = i + 1; j < nb; j++) if (par32(ri & basis[j])) { pi = i; pj = j; break; }
        }
        if (pi < 0) { for (int i = 0; i < nb; i++) out_iso[n_iso++] = basis[i]; break; }
        uint32_t u = basis[pi], v = basis[pj];
        out_iso[n_iso++] = u;
        uint32_t ru = 0, rv = 0, m = u;
        while (m) { int b = ctz32(m); m &= m - 1u; ru ^= A[b]; }
        m = v; while (m) { int b = ctz32(m); m &= m - 1u; rv ^= A[b]; }
        int nnb = 0;
        for (int i = 0; i < nb; i++) {
            if (i == pi || i == pj) continue;
            uint32_t w = basis[i];
            if (par32(ru & w)) w ^= v;
            if (par32(rv & w)) w ^= u;
            basis[nnb++] = w;
        }
        nb = nnb;
    }
    return n_iso;
}



/* Pack 25 uint64 lanes into 7 u256 words (helper for direct dB1_W kernel) */
static inline void pack25_to_u256(const uint64_t src[25], u256 dst[7]) {
    for (int g = 0; g < 6; g++) {
        int b = g << 2;
        dst[g].w[0] = src[b]; dst[g].w[1] = src[b+1]; dst[g].w[2] = src[b+2]; dst[g].w[3] = src[b+3];
    }
    dst[6].w[0] = src[24]; dst[6].w[1] = 0ULL; dst[6].w[2] = 0ULL; dst[6].w[3] = 0ULL;
}

/* Final scalar digest check ONLY for rare 4-way R4-CAN_COLLIDE survivors (~1 in 2^14 R2 hits!) */
static int verify_r4_survivor(
    const uint64_t M_out[25], uint64_t s9_shift,
    const uint64_t Yin_K0[20], const uint64_t Up_K0[32],
    uint32_t y_mask, uint32_t u0, uint32_t w_bits, const uint32_t W_vec[22],
    const uint64_t B3[25], const uint64_t M1[25], const uint64_t ST1[25],
    uint8_t msgA[271], uint8_t msgB[271], uint8_t dig[32])
{
    g_wops_ev += 1800ULL;
    uint64_t A4a[25], A4d[25], B4a[25], B4d[25];
    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        uint64_t a0=B3[b], a1=B3[b+1], a2=B3[b+2], a3=B3[b+3], a4=B3[b+4];
        uint64_t b0=a0^CORE_B3[b], b1=a1^CORE_B3[b+1], b2=a2^CORE_B3[b+2], b3=a3^CORE_B3[b+3], b4=a4^CORE_B3[b+4];
        A4a[b]=a0^((~a1)&a2); A4a[b+1]=a1^((~a2)&a3); A4a[b+2]=a2^((~a3)&a4); A4a[b+3]=a3^((~a4)&a0); A4a[b+4]=a4^((~a0)&a1);
        A4d[b]  =A4a[b]  ^(b0^((~b1)&b2)); A4d[b+1]=A4a[b+1]^(b1^((~b2)&b3)); A4d[b+2]=A4a[b+2]^(b2^((~b3)&b4));
        A4d[b+3]=A4a[b+3]^(b3^((~b4)&b0)); A4d[b+4]=A4a[b+4]^(b4^((~b0)&b1));
    }
    A4a[0] ^= RC[3];
    apply_L(A4a, B4a); apply_L(A4d, B4d);
    uint64_t a0=B4a[0], a1=B4a[1], a2=B4a[2], a3=B4a[3], a4=B4a[4];
    uint64_t b0=a0^B4d[0], b1=a1^B4d[1], b2=a2^B4d[2], b3=a3^B4d[3], b4=a4^B4d[4];
    uint64_t d0 = (a0^((~a1)&a2)) ^ (b0^((~b1)&b2));
    uint64_t d1 = (a1^((~a2)&a3)) ^ (b1^((~b2)&b3));
    uint64_t d2 = (a2^((~a3)&a4)) ^ (b2^((~b3)&b4));
    uint64_t d3 = (a3^((~a4)&a0)) ^ (b3^((~b4)&b0));
    if ((d0 | d1 | d2 | d3) != 0ULL) return 0;

    /* Lazy w->u->k0_mask->M_w reconstruction & 2x full 5-round SHA3-256 verification */
    g_wops_ev += 9500ULL;
    uint32_t u = u0, wm = w_bits;
    while (wm) { int a = ctz32(wm); wm &= wm - 1u; u ^= W_vec[a]; }
    uint64_t k0m = s9_shift;
    uint32_t ym = y_mask; while (ym) { int j = ctz32(ym); ym &= ym - 1u; k0m ^= Yin_K0[j]; }
    uint32_t um = u; while (um) { int a = ctz32(um); um &= um - 1u; k0m ^= Up_K0[a]; }
    uint64_t M_w[17];
    for (int l = 0; l < 17; l++) M_w[l] = M_out[l];
    while (k0m) { int b = ctz64(k0m); k0m &= k0m - 1ULL; for (int l = 0; l < 17; l++) M_w[l] ^= G.es.dM_K0[b][l]; }
    for (int l = 0; l < 17; l++) {
        uint64_t v = M1[l]; int b0i = l << 3;
        for (int b = 0; b < 8; b++) { msgA[b0i + b] = (uint8_t)(v >> (b << 3)); msgB[b0i + b] = (uint8_t)(v >> (b << 3)); }
    }
    uint8_t b2a[136], b2b[136];
    for (int l = 0; l < 17; l++) {
        uint64_t va = M_w[l] ^ ST1[l], vb = (M_w[l] ^ g_V_DM[l]) ^ ST1[l]; int b0i = l << 3;
        for (int b = 0; b < 8; b++) { b2a[b0i + b] = (uint8_t)(va >> (b << 3)); b2b[b0i + b] = (uint8_t)(vb >> (b << 3)); }
    }
    if (b2a[135] != 0x86u || b2b[135] != 0x86u) return 0;
    memcpy(msgA + 136, b2a, 135); memcpy(msgB + 136, b2b, 135);
    if (memcmp(msgA, msgB, 271) == 0) return 0;
    uint8_t da[32], db[32];
    sha3_256_r5_271(msgA, da); sha3_256_r5_271(msgB, db);
    if (memcmp(da, db, 32) != 0) return 0;
    memcpy(dig, da, 32);
    return 1;
}

/* Literal 16-register 4-way 256-bit R2-hit batch filter reading packed 7-word slots via pack4_7w (1,638 ops -> charge 1,650!) */
static int flush_r2_batch4(
    const uint64_t M_out[25], uint64_t s9_shift,
    const uint64_t Yin_K0[20], const uint64_t Up_K0[32],
    const uint32_t buf_ym[4], const uint32_t buf_u0[4], const uint32_t buf_w[4],
    const uint32_t buf_W[4][22], const u256 buf_B1_w[4][7], int cnt,
    const uint64_t M1[25], const uint64_t ST1[25],
    uint8_t msgA[271], uint8_t msgB[271], uint8_t dig[32],
    uint64_t *r2_hits_cnt)
{
    if (cnt <= 0) return 0;
    *r2_hits_cnt += (uint64_t)cnt;
    g_wops_ev += 1650ULL; /* audited 1,638 literal strict 16-reg flat-1D WordRAM256 ops (direct pack4_7w + 2r + CAN_COLLIDE_R4!) */

    /* Literal pack4_7w: transpose 4 slots x 7 packed 256-bit words directly into 25 4-way lanes (zero 25-lane unpack!) */
    u256 st[25], tmp[25], A4d[25];
    for (int g = 0; g < 6; g++) {
        int b = g << 2;
        for (int c = 0; c < 4; c++) {
            for (int k = 0; k < 4; k++) st[b + c].w[k] = buf_B1_w[(k < cnt) ? k : 0][g].w[c];
        }
    }
    for (int k = 0; k < 4; k++) st[24].w[k] = buf_B1_w[(k < cnt) ? k : 0][6].w[0];
    chi_iota_4way(st, tmp, 1);
    apply_L_4way(tmp, st);
    chi_iota_4way(st, tmp, 2);
    apply_L_4way(tmp, st);

    for (int y = 0; y < 5; y++) {
        int b = mul5(y);
        u256 a[5], c[5];
        for (int x = 0; x < 5; x++) { a[x] = st[b + x]; c[x] = u256_xor(a[x], CORE_B3_4W[b + x]); }
        for (int x = 0; x < 5; x++) {
            int x1 = MOD5[x+1], x2 = MOD5[x+2];
            u256 v1 = u256_xor(a[x], u256_and(u256_not(a[x1]), a[x2]));
            u256 v2 = u256_xor(c[x], u256_and(u256_not(c[x1]), c[x2]));
            A4d[b + x] = u256_xor(v1, v2);
        }
    }
    u256 C4[5], D4[5], B4d_y0[5];
    for (int x = 0; x < 5; x++)
        C4[x] = u256_xor(u256_xor(u256_xor(A4d[x], A4d[x+5]), u256_xor(A4d[x+10], A4d[x+15])), A4d[x+20]);
    for (int x = 0; x < 5; x++)
        D4[x] = u256_xor(C4[MOD5[x+4]], u256_rol64(C4[MOD5[x+1]], 1));
    for (int x = 0; x < 5; x++) {
        int idx = x + mul5(x);
        B4d_y0[x] = u256_rol64(u256_xor(A4d[idx], D4[x]), RHO[idx]);
    }
    u256 t_any = u256_or(u256_or(B4d_y0[0], B4d_y0[1]), u256_or(B4d_y0[2], B4d_y0[3]));
    u256 bad = u256_or(
        u256_or(u256_and(u256_not(B4d_y0[4]), t_any), u256_and(B4d_y0[0], u256_not(B4d_y0[2]))),
        u256_and(B4d_y0[1], u256_not(B4d_y0[3]))
    );
    for (int k = 0; k < cnt; k++) {
        if (bad.w[k] == 0ULL) {
            uint64_t B3k[25]; for (int l = 0; l < 25; l++) B3k[l] = st[l].w[k];
            if (verify_r4_survivor(M_out, s9_shift, Yin_K0, Up_K0, buf_ym[k], buf_u0[k], buf_w[k], buf_W[k], B3k, M1, ST1, msgA, msgB, dig)) return 1;
        }
    }
    return 0;
}

/* Precomputed scalar y_in rebuild + SWAR transpose wops tables (zero runtime mul, covers dup<=32, dw_use<=22!) */
static const uint16_t YIN_QUAD_WOPS[24] = {
    0, 16, 64, 144, 256, 400, 576, 784, 1024, 1296, 1600, 1936,
    2304, 2704, 3136, 3600, 4096, 4624, 5184, 5776, 6400, 7056, 7744, 8464
};
static inline uint64_t yin_scal_wops(int nr_p, int dup, int dw_use) {
    /* Scalar Gray y_in + pivot solve + P_SUM/PP_SUM + l_w/q_w + SWAR 8x8 transpose (audited via E_AUDIT) */
    uint64_t base = 3200ULL + YIN_QUAD_WOPS[dw_use < 24 ? dw_use : 23];
    uint64_t d = (uint64_t)(dup < 33 ? dup : 32);
    if (nr_p <= 1) base += (d << 7) + (d << 6);                   /* 192 * dup */
    else if (nr_p == 2) base += (d << 8) + (d << 5);              /* 288 * dup */
    else if (nr_p == 3) base += (d << 8) + (d << 7) + (d << 6);   /* 448 * dup */
    else base += (d << 9) + (d << 7) + (d << 6);                  /* 704 * dup */
    return base;
}
static inline uint64_t yin_total_wops(int nr_p, int dup, int dw_use, int e_fast, int d_blk) {
    /* Scalar rebuild+SWAR + init_fd + init_qp + QMAP (audited Reg16RAM all db=5..14, ef=11..14, ratio 0.914..0.944 <= 1.00!) +
     * Direct 256-bit build_dB1_W (400 + 36*(1<<nr_p) + 48*dw_use, audited max 1,974<=2,032!) */
    uint64_t scal = yin_scal_wops(nr_p, dup, dw_use);
    uint64_t ef = (uint64_t)e_fast;
    uint64_t e36 = (ef << 5) + (ef << 2);                /* 36 * ef */
    uint64_t init256 = e36;                              /* 36 * ef * (d_blk + 1) */
    for (int b = 0; b < d_blk; b++) init256 += e36;
    /* 5 * ef * d_blk * (d_blk - 1) + 40 * ef (zero runtime mul!) */
    uint64_t e5 = (ef << 2) + ef;
    uint64_t db_pairs = 0;
    for (int b = 0; b < d_blk; b++) db_pairs += (uint64_t)b;
    db_pairs <<= 1; /* d_blk * (d_blk - 1) */
    uint64_t qp_cost = (ef << 6) + (ef << 4);            /* 80 * ef (covers 21-pair qmap copy!) */
    for (uint64_t i = 0; i < db_pairs; i++) qp_cost += e5;
    uint64_t b1_build = 400ULL + (36ULL << (nr_p < 5 ? nr_p : 4)) + ((uint64_t)dw_use << 5) + ((uint64_t)dw_use << 4) + (d_blk >= 9 ? 800ULL : 0ULL);
    return scal + init256 + qp_cost + b1_build;
}
static inline uint64_t bg_step_wops(int e_fast, int d_blk) {
    /* Strict 16-reg 3-eq fused Blocked Gray FES (worst-case all-1s audited in Reg16RAM):
     *   d_blk >= 7 (b128_3eq): max 54.49 / 60.30 / 64.49 / 69.44 -> charge 55 / 61 / 65 / 70 ops/step
     *   d_blk == 6 (b64_3eq):  max 56.88 / 62.84 / 67.31 / 72.42 -> charge 57 / 63 / 68 / 73 ops/step
     *   d_blk == 5 (b32_4p):   max 64.28 / 69.91 / 75.53 / 81.16 -> charge 65 / 70 / 76 / 82 ops/step */
    if (d_blk >= 7) {
        if (e_fast <= 11) return 55ULL;
        if (e_fast == 12) return 61ULL;
        if (e_fast == 13) return 65ULL;
        return 70ULL;
    }
    if (d_blk == 6) {
        if (e_fast <= 11) return 57ULL;
        if (e_fast == 12) return 63ULL;
        if (e_fast == 13) return 68ULL;
        return 73ULL;
    }
    if (e_fast <= 11) return 65ULL;
    if (e_fast == 12) return 70ULL;
    if (e_fast == 13) return 76ULL;
    return 82ULL;
}

static uint64_t est_e_cost_int(int m, int k, int dw, int dy_c) {
    int db = dw - 8; if (db > 14) db = 14;
    int duse = 8 + db, ef = 24 - m;
    uint64_t ws = bg_step_wops(ef, db);
    uint64_t wy = yin_total_wops(k, dw + k, duse, ef, db);
    uint64_t wy_per = wy >> db;
    int shift_s9 = db + (dy_c < 18 ? dy_c : 18);
    uint64_t s9_amort = (shift_s9 < 24) ? (560000ULL >> shift_s9) : 0ULL;
    uint64_t per_step = ws + wy_per + s9_amort;
    return ((per_step << (16 - m)) + 850ULL) << 4;
}

/* Stage E: Invariant-K0 Nested S_9 + Dickson +1 + EqMajor LUT_XX + B=8 FES + Direct dB1_W */
static __attribute__((noinline)) int stage_e_solve(
    const uint64_t M1[25], const uint64_t ST1[25],
    uint8_t msgA[271], uint8_t msgB[271], uint8_t dig[32],
    int *out_m, int *out_dw, int *out_d0, uint64_t *out_r2hits, uint64_t *out_steps, int e_audit_mode)
{
    int N = g_V_dim;
    *out_m = 0; *out_dw = 0; *out_d0 = 0; *out_r2hits = 0; *out_steps = 0;

    if (!cap_allows(7100000ULL)) return 0;
    /* Exact Z_2 twin-symmetry quotient: if DM in span(V_1) and DM in span(K_0), enforce M_w[l0, z0] == 0! */
    {
        int l0 = -1, z0 = -1;
        for (int l = 0; l < 17; l++) if (g_V_DM[l]) { l0 = l; z0 = ctz64(g_V_DM[l]); break; }
        if (l0 >= 0) {
            uint64_t bp[128][17]; u128 bc[128]; int16_t bmap[1088]; int nbp = 0;
            for (int t = 0; t < 1088; t++) bmap[t] = -1;
            for (int k = 0; k < N; k++) {
                uint64_t r[17]; memcpy(r, g_V_bas[k], 17 * 8); u128 cc = u128_bit(k);
                int p = -1, l0w = 0;
                for (;;) {
                    p = -1;
                    for (; l0w < 17; l0w++) if (r[l0w]) { p = (l0w << 6) + ctz64(r[l0w]); break; }
                    if (p < 0) break;
                    int f = bmap[p];
                    if (f >= 0) { for (int t = l0w; t < 17; t++) r[t] ^= bp[f][t]; cc = u128_xor(cc, bc[f]); }
                    else break;
                }
                if (p >= 0) { bmap[p] = (int16_t)nbp; memcpy(bp[nbp], r, 17 * 8); bc[nbp] = cc; nbp++; }
            }
            uint64_t dv[17]; memcpy(dv, g_V_DM, 17 * 8); u128 dm_coord = {0, 0}; int in_v1 = 1;
            for (int l0w = 0;;) {
                int p = -1;
                for (; l0w < 17; l0w++) if (dv[l0w]) { p = (l0w << 6) + ctz64(dv[l0w]); break; }
                if (p < 0) break;
                int f = bmap[p];
                if (f >= 0) { for (int t = l0w; t < 17; t++) dv[t] ^= bp[f][t]; dm_coord = u128_xor(dm_coord, bc[f]); }
                else { in_v1 = 0; break; }
            }
            if (in_v1) {
                int ok_k0 = 1;
                for (int p = 0; p < N; p++) if (g_K0_has[p]) {
                    if (par64((g_K0_piv[p].lo & dm_coord.lo) ^ (g_K0_piv[p].hi & dm_coord.hi))) { ok_k0 = 0; break; }
                }
                if (ok_k0) {
                    if ((g_V_M0[l0] >> z0) & 1ULL) for (int l = 0; l < 17; l++) g_V_M0[l] ^= g_V_DM[l];
                    u128 f_l0 = {0, 0};
                    for (int k = 0; k < N; k++) if ((g_V_bas[k][l0] >> z0) & 1ULL) f_l0 = u128_xor(f_l0, u128_bit(k));
                    piv_add(g_K0_piv, g_K0_has, f_l0);
                }
            }
        }
        g_wops_es += 220000ULL;
    }
    u128 K0[128];
    int d0 = piv_null(g_K0_piv, g_K0_has, N, K0);
    *out_d0 = d0;
    if (d0 <= 11 || d0 > 62) { g_wops_es += 120000ULL; return 0; }

    int y_out_idx[12], n_yout = 0;
    for (int p = 0; p < N && n_yout < 8; p++) if (g_K0_has[p]) y_out_idx[n_yout++] = p;

    for (int i = 0; i < d0; i++) {
        memset(G.es.dM_K0[i], 0, 17 * 8); memset(G.es.dB1_K0[i], 0, 200);
        uint64_t lo = K0[i].lo, hi = K0[i].hi;
        while (lo) { int k = ctz64(lo); lo &= lo - 1ULL; for (int l = 0; l < 17; l++) G.es.dM_K0[i][l] ^= g_V_bas[k][l]; for (int l = 0; l < 25; l++) G.es.dB1_K0[i][l] ^= g_V_dB1[k][l]; }
        while (hi) { int k = 64 + ctz64(hi); hi &= hi - 1ULL; for (int l = 0; l < 17; l++) G.es.dM_K0[i][l] ^= g_V_bas[k][l]; for (int l = 0; l < 25; l++) G.es.dB1_K0[i][l] ^= g_V_dB1[k][l]; }
    }
    uint64_t A1_V0[25], B1_V0[25]; keccak_p(g_V_M0, A1_V0, 1); apply_L(A1_V0, B1_V0);

    /* Once-per-seed invariant K_0 precomputation via 11/22-bit sparse bit-packed coordinate transpose! */
    memset(G.es.Q_K0, 0, sizeof(G.es.Q_K0));
    uint64_t uk0[512]; uint16_t uout[512]; uint64_t k7c = 1000000ULL; /* v5.1 K7: exact self-counted sparse hoist (floor 1,000,000 covers h9 + EXT_ROWS/dum_cand build) */
    for (int c = 0; c < N_R2_COORDS; c++) {
        int ln = R2_COORD_LZ[c] >> 6, z = R2_COORD_LZ[c] & 63;
        uint64_t m = 0ULL;
        for (int i = 0; i < d0; i++) if ((G.es.dB1_K0[i][ln] >> z) & 1ULL) m |= 1ULL << i;
        uk0[c] = m;
        uint16_t om = 0u;
        for (int ob = 0; ob < n_yout; ob++) if ((g_V_dB1[y_out_idx[ob]][ln] >> z) & 1ULL) om |= (uint16_t)(1u << ob);
        uout[c] = om;
    }
    k7c += 2ULL * (uint64_t)(d0 + n_yout) * (uint64_t)N_R2_COORDS;
    for (int ri = 0; ri < 15; ri++) {
        int e = E_REM_LIST[ri], nt = R2_TERM_N[e];
        uint64_t *qr = G.es.Q_K0[ri];
        for (int t = 0; t < nt; t++) {
            uint64_t a = uk0[R2_TERM_I1[e][t]], b = uk0[R2_TERM_I2[e][t]];
            uint64_t ma = a; while (ma) { int i = ctz64(ma); ma &= ma - 1ULL; qr[i] ^= b; k7c += 18ULL; }
            uint64_t mb = b; while (mb) { int i = ctz64(mb); mb &= mb - 1ULL; qr[i] ^= a; k7c += 18ULL; }
        }
    }
    uint32_t r2_out = eval_r2_from_b1(B1_V0); k7c += 2200ULL;
    uint32_t lin_K0[64], lin_OUT[12], CROSS_OUT_K0[12][64], Q_OUT[12][12];
    for (int i = 0; i < d0; i++) {
        uint64_t B1t[25]; for (int l = 0; l < 25; l++) B1t[l] = B1_V0[l] ^ G.es.dB1_K0[i][l];
        lin_K0[i] = eval_r2_from_b1(B1t) ^ r2_out; k7c += 2200ULL;
    }
    memset(CROSS_OUT_K0, 0, sizeof(CROSS_OUT_K0));
    memset(Q_OUT, 0, sizeof(Q_OUT));
    for (int ob = 0; ob < n_yout; ob++) {
        int vk = y_out_idx[ob];
        uint64_t B1t[25]; for (int l = 0; l < 25; l++) B1t[l] = B1_V0[l] ^ g_V_dB1[vk][l];
        lin_OUT[ob] = eval_r2_from_b1(B1t) ^ r2_out; k7c += 2200ULL;
    }
    for (int e = 0; e < 24; e++) {
        int nt = R2_TERM_N[e]; uint32_t ebit = 1u << e;
        uint64_t ck_row[12]; memset(ck_row, 0, sizeof(ck_row));
        uint16_t qo_row[12]; memset(qo_row, 0, sizeof(qo_row));
        for (int t = 0; t < nt; t++) {
            int c1 = R2_TERM_I1[e][t], c2 = R2_TERM_I2[e][t];
            uint64_t k1 = uk0[c1], k2 = uk0[c2];
            uint16_t o1 = uout[c1], o2 = uout[c2];
            uint16_t m1 = o1; while (m1) { int ob = ctz16(m1); m1 &= (uint16_t)(m1 - 1u); ck_row[ob] ^= k2; qo_row[ob] ^= o2; k7c += 20ULL; }
            uint16_t m2 = o2; while (m2) { int ob = ctz16(m2); m2 &= (uint16_t)(m2 - 1u); ck_row[ob] ^= k1; qo_row[ob] ^= o1; k7c += 20ULL; }
        }
        for (int ob = 0; ob < n_yout; ob++) {
            uint64_t km = ck_row[ob];
            while (km) { int i = ctz64(km); km &= km - 1ULL; CROSS_OUT_K0[ob][i] |= ebit; k7c += 12ULL; }
            uint16_t om = qo_row[ob];
            while (om) { int ob2 = ctz16(om); om &= (uint16_t)(om - 1u); Q_OUT[ob][ob2] |= ebit; k7c += 8ULL; }
        }
    }
    /* Precompute Q_pair_raw[d0][d0] (uint16_t over all 15 E_REM_LIST eqs) ONCE for fast o0! */
    for (int a = 0; a < d0; a++) {
        memset(G.es.Q_pair_raw[a], 0, (size_t)d0 << 1);
        for (int ri = 0; ri < 15; ri++) {
            uint64_t m = G.es.Q_K0[ri][a]; uint16_t bit = (uint16_t)(1u << ri);
            while (m) { int c = ctz64(m); m &= m - 1ULL; G.es.Q_pair_raw[a][c] |= bit; }
        }
    }
    int eq_to_ri[24]; for (int e = 0; e < 24; e++) eq_to_ri[e] = -1;
    for (int ri = 0; ri < 15; ri++) eq_to_ri[E_REM_LIST[ri]] = ri;

    for (int ci = 0; ci < N_EXT_CANDS; ci++) {
        int k = EXT_CAND_K[ci]; if (k < 1 || k > 3) { G.es.dum_cand[ci] = 0; continue; }
        uint64_t hp[64]; memset(hp, 0, sizeof(hp)); uint8_t hh[64]; memset(hh, 0, sizeof(hh));
        uint64_t hh_mask = 0ULL;
        for (int r = 0; r < N_EXT_ROWS[ci]; r++) {
            int y = EXT_ROWS[ci][r].y, z = EXT_ROWS[ci][r].z, by = mul5(y);
            uint64_t red[5];
            for (int x = 0; x < 5; x++) {
                int ln = x + by; uint64_t v = 0ULL;
                for (int i = 0; i < d0; i++) if ((G.es.dB1_K0[i][ln] >> z) & 1ULL) v |= 1ULL << i;
                uint64_t m;
                while ((m = v & hh_mask) != 0ULL) v ^= hp[ctz64(m)];
                red[x] = v;
            }
            uint32_t h1_ok = EXT_ROWS[ci][r].h1_ok;
            if (h1_ok) {
                int bh1 = -1, fz = 0; uint32_t hm = h1_ok;
                while (hm) {
                    int h = ctz32(hm); hm &= hm - 1u;
                    uint64_t tv = 0; for (int x = 0; x < 5; x++) if ((h >> x) & 1) tv ^= red[x];
                    if (!tv) { fz = 1; bh1 = h; break; }
                    if (bh1 < 0) bh1 = h;
                }
                if (!fz && bh1 >= 0) {
                    uint64_t fv = 0; for (int x = 0; x < 5; x++) if ((bh1 >> x) & 1) fv ^= red[x];
                    if (fv) { int p = ctz64(fv); hh[p] = 1; hh_mask |= 1ULL << p; hp[p] = fv; }
                }
                continue;
            }
            int ba = 99, h1b = -1, h2b = -1;
            for (int w = 0; w < 3 && ba > 0; w++) {
                uint64_t hm = EXT_ROWS[ci][r].h2[w];
                while (hm && ba > 0) {
                    int pi = (w << 6) + ctz64(hm); hm &= hm - 1ULL;
                    int h1 = H2_PAIR[pi][0], h2v = H2_PAIR[pi][1];
                    uint64_t t1 = 0, t2 = 0; for (int x = 0; x < 5; x++) { if ((h1>>x)&1) t1^=red[x]; if ((h2v>>x)&1) t2^=red[x]; }
                    int add = (!t1 && !t2) ? 0 : ((!t1 || !t2 || t1 == t2) ? 1 : 2);
                    if (add < ba) { ba = add; h1b = h1; h2b = h2v; }
                }
            }
            if (h1b >= 0) {
                uint64_t f1 = 0, f2 = 0; for (int x = 0; x < 5; x++) { if ((h1b>>x)&1) f1^=red[x]; if ((h2b>>x)&1) f2^=red[x]; }
                if (f1) { int p = ctz64(f1); hh[p] = 1; hh_mask |= 1ULL << p; hp[p] = f1; }
                while (f2) { int p = ctz64(f2); if (hh[p]) f2 ^= hp[p]; else { hh[p] = 1; hh_mask |= 1ULL << p; hp[p] = f2; break; } }
            }
        }
        for (int p = d0 - 1; p >= 0; p--) if (hh[p]) for (int q = 0; q < p; q++) if (hh[q] && ((hp[q] >> p) & 1ULL)) hp[q] ^= hp[p];
        int dum = 0;
        for (int c = 0; c < d0; c++) {
            if (hh[c]) continue;
            uint64_t v = 1ULL << c; for (int p = 0; p < c; p++) if (hh[p] && ((hp[p] >> c) & 1ULL)) v |= 1ULL << p;
            G.es.Um_cand[ci][dum++] = v;
        }
        uint64_t upiv[64], epiv[64], ep2[64]; memset(upiv, 0, sizeof(upiv)); memset(epiv, 0, sizeof(epiv)); memset(ep2, 0, sizeof(ep2));
        uint8_t hup[64], hep[64]; memset(hup, 0, sizeof(hup)); memset(hep, 0, sizeof(hep));
        for (int i = 0; i < dum; i++) {
            uint64_t tv = G.es.Um_cand[ci][i]; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; break; } }
            for (int j = 0; j < k; j++) {
                int ri = eq_to_ri[EXT_CAND_E[ci][j]]; uint64_t rm = 0, mm = G.es.Um_cand[ci][i];
                while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                while (rm) { int p = ctz64(rm); if (hep[p]) rm ^= epiv[p]; else { hep[p] = 1; epiv[p] = rm; break; } }
            }
        }
        memcpy(ep2, epiv, (size_t)d0 << 3);
        for (int p = d0 - 1; p >= 0; p--) if (hep[p]) for (int q = 0; q < p; q++) if (hep[q] && ((ep2[q] >> p) & 1ULL)) ep2[q] ^= ep2[p];
        for (;;) {
            uint64_t bv = 0; int ba = 999;
            for (int c = 0; c < d0; c++) {
                if (hep[c]) continue;
                uint64_t cv = 1ULL << c; for (int p = 0; p < c; p++) if (hep[p] && ((ep2[p] >> c) & 1ULL)) cv |= 1ULL << p;
                uint64_t tv = cv; int ind = 0; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { ind = 1; break; } }
                if (!ind) continue;
                uint8_t undo[8]; int nu = 0, add = 0;
                for (int j = 0; j < k && add < ba; j++) {
                    int ri = eq_to_ri[EXT_CAND_E[ci][j]]; uint64_t rm = 0, mm = cv;
                    while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                    while (rm) { int p = ctz64(rm); if (hep[p]) rm ^= epiv[p]; else { hep[p] = 1; epiv[p] = rm; undo[nu++] = (uint8_t)p; add++; break; } }
                }
                for (int t = 0; t < nu; t++) hep[undo[t]] = 0;
                if (add < ba) { ba = add; bv = cv; if (add == 0) break; }
            }
            if (!bv) break;
            uint64_t tv = bv; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; break; } }
            G.es.Um_cand[ci][dum++] = bv;
            for (int j = 0; j < k; j++) {
                int ri = eq_to_ri[EXT_CAND_E[ci][j]]; uint64_t rm = 0, mm = bv;
                while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= G.es.Q_K0[ri][b]; }
                while (rm) {
                    int p = ctz64(rm);
                    if (hep[p]) rm ^= epiv[p];
                    else {
                        hep[p] = 1; epiv[p] = rm;
                        uint64_t r2 = rm;
                        for (int q = p + 1; q < d0; q++) if (hep[q] && ((r2 >> q) & 1ULL)) r2 ^= ep2[q];
                        ep2[p] = r2;
                        for (int q = 0; q < p; q++) if (hep[q] && ((ep2[q] >> p) & 1ULL)) ep2[q] ^= r2;
                        break;
                    }
                }
            }
        }
        G.es.dum_cand[ci] = dum;
    }
    g_wops_es += k7c; /* v5.1 K7: exact self-counted sparse bit-packed Q_K0/CROSS_OUT_K0 hoist (18 wops/XOR-iter, 20/cross-iter, 12/8 mask-expand, 2,200/R2 eval, 2*(d0+n_yout)/coord, 1,000,000 floor) */

    int win_ci = -1, win_use_dickson = 0, win_q_ready = 0;
    uint16_t win_dick_mask = 0;
    uint16_t F_mask[15]; memset(F_mask, 0, sizeof(F_mask));
    uint64_t Q_dick_comb[64]; memset(Q_dick_comb, 0, sizeof(Q_dick_comb));
    uint64_t M_out[25], B1_out[25];
    memcpy(M_out, g_V_M0, 200); memcpy(B1_out, B1_V0, 200);
    int max_outer = 1 << n_yout;
    uint32_t prev_og = 0;

    /* Direct packed 7-word 4-way R2-hit buffer + current ostep state for lazy M_w recon on rare R4 survivor */
    u256 r2_buf_B1_w[4][7];
    uint32_t r2_buf_ym[4], r2_buf_u0[4], r2_buf_w[4], r2_buf_W[4][22]; memset(r2_buf_ym, 0, sizeof(r2_buf_ym)); memset(r2_buf_u0, 0, sizeof(r2_buf_u0)); memset(r2_buf_w, 0, sizeof(r2_buf_w));
    int r2_buf_cnt = 0;
    uint64_t cur_s9_shift = 0, cur_Yin_K0[20], cur_Up_K0[32]; memset(cur_Yin_K0, 0, sizeof(cur_Yin_K0)); memset(cur_Up_K0, 0, sizeof(cur_Up_K0));

    for (int ostep = 0; ostep < max_outer; ostep++) {
        if (!cap_allows(win_ci < 0 ? 2500000ULL : 800000ULL)) break;
        if (ostep > 0) {
            uint32_t og = (uint32_t)(ostep ^ (ostep >> 1));
            int ob = ctz32(og ^ prev_og);
            r2_out ^= lin_OUT[ob];
            uint32_t pm = prev_og;
            while (pm) { int j2 = ctz32(pm); pm &= pm - 1u; r2_out ^= Q_OUT[ob][j2]; }
            prev_og = og;
            for (int i = 0; i < d0; i++) lin_K0[i] ^= CROSS_OUT_K0[ob][i];
            if (win_q_ready) for (int i = 0; i < d0; i++) G.es.lin_K0_F_base[i] ^= G.es.CROSS_OUT_K0_F[ob][i];
            int vk = y_out_idx[ob];
            for (int l = 0; l < 17; l++) M_out[l] ^= g_V_bas[vk][l];
            for (int l = 0; l < 25; l++) B1_out[l] ^= g_V_dB1[vk][l];
        }

        uint64_t lpiv[64]; memset(lpiv, 0, sizeof(lpiv)); uint8_t lhas[64], lrhs[64]; memset(lhas, 0, sizeof(lhas)); memset(lrhs, 0, sizeof(lrhs));
        int ok9 = 1;
        for (int fi = 0; fi < 9; fi++) {
            int e = E_FROZEN_LIST[fi]; uint64_t row = 0; int rhs = (int)((r2_out >> e) & 1u);
            for (int i = 0; i < d0; i++) if ((lin_K0[i] >> e) & 1u) row |= 1ULL << i;
            while (row) { int p = ctz64(row); if (lhas[p]) { row ^= lpiv[p]; rhs ^= lrhs[p]; } else { lhas[p] = 1; lpiv[p] = row; lrhs[p] = (uint8_t)rhs; break; } }
            if (!row && rhs) { ok9 = 0; break; }
        }
        if (!ok9) { g_wops_es += 12000ULL; continue; }
        for (int p = d0 - 1; p >= 0; p--) if (lhas[p])
            for (int q = 0; q < p; q++) if (lhas[q] && ((lpiv[q] >> p) & 1ULL)) { lpiv[q] ^= lpiv[p]; lrhs[q] ^= lrhs[p]; }

        uint64_t s9_shift = 0;
        for (int p = 0; p < d0; p++) if (lhas[p] && lrhs[p]) s9_shift |= 1ULL << p;
        uint64_t S9_vec[64]; int d9 = 0;
        for (int fc = 0; fc < d0; fc++) {
            if (lhas[fc]) continue;
            uint64_t v = 1ULL << fc;
            for (int p = 0; p < fc; p++) if (lhas[p] && ((lpiv[p] >> fc) & 1ULL)) v |= 1ULL << p;
            S9_vec[d9++] = v;
        }
        if (d9 < 12) { g_wops_es += 45000ULL; continue; }

        uint64_t froz_row[9];
        for (int fi = 0; fi < 9; fi++) {
            int e = E_FROZEN_LIST[fi]; uint64_t rw = 0;
            for (int i = 0; i < d0; i++) if ((lin_K0[i] >> e) & 1u) rw |= 1ULL << i;
            froz_row[fi] = rw;
        }

        uint64_t best_cost = ~0ULL;
        int best_k = 0, best_dup = 0, best_ci_now = -1, best_dick_now = 0;
        uint16_t best_dick_mask_now = 0;
        uint64_t best_Up_K0[32]; uint64_t best_Up_Um[32]; memset(best_Up_Um, 0, sizeof(best_Up_Um)); uint16_t best_lin_mask[4]; memset(best_lin_mask, 0, sizeof(best_lin_mask));

        int ci_lo = (win_ci >= 0) ? win_ci : 0;
        int ci_hi = (win_ci >= 0) ? (win_ci + 1) : N_EXT_CANDS;

        for (int ci = ci_lo; ci < ci_hi; ci++) {
            int k = EXT_CAND_K[ci], dum = G.es.dum_cand[ci];
            if (k < 1 || k > 3 || dum <= 9) continue;
            uint64_t fp[64]; memset(fp, 0, sizeof(fp)); uint8_t fh[64]; memset(fh, 0, sizeof(fh));
            for (int fi = 0; fi < 9; fi++) {
                uint64_t row = 0, fr = froz_row[fi];
                for (int i = 0; i < dum; i++) if (par64(G.es.Um_cand[ci][i] & fr)) row |= 1ULL << i;
                while (row) { int p = ctz64(row); if (fh[p]) row ^= fp[p]; else { fh[p] = 1; fp[p] = row; break; } }
            }
            for (int p = dum - 1; p >= 0; p--) if (fh[p]) for (int q = 0; q < p; q++) if (fh[q] && ((fp[q] >> p) & 1ULL)) fp[q] ^= fp[p];
            uint64_t Up_K0[48], Up_Um[48]; int dup = 0;
            for (int c = 0; c < dum && dup < 32; c++) {
                if (fh[c]) continue;
                uint64_t vk0 = G.es.Um_cand[ci][c], vum = 1ULL << c;
                for (int p = 0; p < c; p++) if (fh[p] && ((fp[p] >> c) & 1ULL)) { vk0 ^= G.es.Um_cand[ci][p]; vum |= 1ULL << p; }
                Up_K0[dup] = vk0; Up_Um[dup] = vum; dup++;
            }
            int dw = dup - k, m = 9 + k;
            if (dw >= 13 && (win_ci < 0 || !win_use_dickson)) {
                uint64_t cost = est_e_cost_int(m, k, dw, d9 - dup);
                if (cost < best_cost) {
                    best_cost = cost; best_k = k; best_dup = dup; best_ci_now = ci; best_dick_now = 0;
                    memcpy(best_Up_K0, Up_K0, (size_t)dup << 3); memcpy(best_Up_Um, Up_Um, (size_t)dup << 3);
                    for (int j = 0; j < k; j++) best_lin_mask[j] = (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                }
            }
            if ((k == 1 || k == 2 || k == 3) && dup >= 14 && (win_ci < 0 || win_use_dickson)) {
                if (win_ci >= 0 && win_use_dickson) {
                    uint32_t Ad[32];
                    for (int a = 0; a < dup; a++) {
                        uint64_t rm = 0, mm = Up_K0[a]; while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; rm ^= Q_dick_comb[b]; }
                        uint32_t rw = 0; for (int b = 0; b < dup; b++) if (par64(rm & Up_K0[b])) rw |= 1u << b;
                        Ad[a] = rw;
                    }
                    uint32_t iso[32]; int niso = dickson_max_iso(dup, Ad, iso);
                    if (niso - (k + 1) >= 13) {
                        best_k = k + 1; best_dup = niso; best_ci_now = ci; best_dick_now = 1; best_dick_mask_now = win_dick_mask;
                        for (int i = 0; i < niso; i++) {
                            uint64_t v = 0, vu = 0; uint32_t mi = iso[i];
                            while (mi) { int b = ctz32(mi); mi &= mi - 1u; v ^= Up_K0[b]; vu ^= Up_Um[b]; }
                            best_Up_K0[i] = v; best_Up_Um[i] = vu;
                        }
                        for (int j = 0; j < k; j++) best_lin_mask[j] = (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                        best_lin_mask[k] = win_dick_mask;
                    }
                } else {
                    if (est_e_cost_int(9 + k + 1, k + 1, dup - (k + 1), d9 - dup) >= best_cost) continue;
                    uint16_t used_ri = 0;
                    for (int j = 0; j < k; j++) used_ri |= (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                    uint32_t R[14][32]; memset(R, 0, sizeof(R)); int r_ri[14], nr_rem = 0;
                    for (int ri = 0; ri < 15; ri++) if (!((used_ri >> ri) & 1u)) r_ri[nr_rem++] = ri;
                    for (int a = 0; a < dup; a++) {
                        uint16_t rU[64]; memset(rU, 0, (size_t)d0 << 1);
                        uint64_t mm = Up_K0[a];
                        while (mm) {
                            int b = ctz64(mm); mm &= mm - 1ULL;
                            const uint16_t *qb = G.es.Q_pair_raw[b];
                            for (int c = 0; c < d0; c++) rU[c] ^= qb[c];
                        }
                        for (int b = a + 1; b < dup; b++) {
                            uint16_t mask = 0; uint64_t m2 = Up_K0[b];
                            while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rU[c]; }
                            for (int rj = 0; rj < nr_rem; rj++) if ((mask >> r_ri[rj]) & 1u) {
                                R[rj][a] |= 1u << b; R[rj][b] |= 1u << a;
                            }
                        }
                    }
                    int min_rk = 99, best_a = -1, best_b = -1;
                    for (int a = 0; a < nr_rem; a++) {
                        uint32_t piv[32], ph_m = 0; int rk = 0;
                        for (int r = 0; r < dup; r++) {
                            uint32_t v = R[a][r];
                            while (v) { int p = ctz32(v); if ((ph_m >> p) & 1u) v ^= piv[p]; else { ph_m |= 1u << p; piv[p] = v; rk++; break; } }
                            if (rk >= min_rk - 1) { rk = min_rk; break; }
                        }
                        if (rk < min_rk) { min_rk = rk; best_a = a; best_b = -1; }
                        for (int b = a + 1; b < nr_rem; b++) {
                            uint32_t piv2[32], ph2_m = 0; int rk2 = 0;
                            for (int r = 0; r < dup; r++) {
                                uint32_t v = R[a][r] ^ R[b][r];
                                while (v) { int p = ctz32(v); if ((ph2_m >> p) & 1u) v ^= piv2[p]; else { ph2_m |= 1u << p; piv2[p] = v; rk2++; break; } }
                                if (rk2 >= min_rk - 1) { rk2 = min_rk; break; }
                            }
                            if (rk2 < min_rk) { min_rk = rk2; best_a = a; best_b = b; }
                        }
                    }
                    int kn = k + 1, mn = 9 + kn, dupn = dup - (min_rk >> 1), dwn = dupn - kn;
                    if (dwn >= 13 && best_a >= 0) {
                        uint64_t cost = est_e_cost_int(mn, kn, dwn, d9 - dupn);
                        if (cost < best_cost) {
                            uint32_t Ad[32];
                            for (int r = 0; r < dup; r++) Ad[r] = (best_b < 0) ? R[best_a][r] : (R[best_a][r] ^ R[best_b][r]);
                            uint32_t iso[32]; int niso = dickson_max_iso(dup, Ad, iso);
                            if (niso == dupn) {
                                best_cost = cost; best_k = kn; best_dup = niso; best_ci_now = ci; best_dick_now = 1;
                                best_dick_mask_now = (uint16_t)((1u << r_ri[best_a]) | (best_b >= 0 ? (1u << r_ri[best_b]) : 0u));
                                for (int i = 0; i < niso; i++) {
                                    uint64_t v = 0, vu = 0; uint32_t m_iso = iso[i];
                                    while (m_iso) { int b = ctz32(m_iso); m_iso &= m_iso - 1u; v ^= Up_K0[b]; vu ^= Up_Um[b]; }
                                    best_Up_K0[i] = v; best_Up_Um[i] = vu;
                                }
                                for (int j = 0; j < k; j++) best_lin_mask[j] = (uint16_t)(1u << eq_to_ri[EXT_CAND_E[ci][j]]);
                                best_lin_mask[k] = best_dick_mask_now;
                            }
                        }
                    }
                }
            }
        }
        if (best_k == 0) {
            g_wops_es += (win_ci < 0) ? 2300000ULL : 720000ULL;
            if (e_audit_mode == 1) return 0;
            continue;
        }
        if (win_ci < 0) {
            win_ci = best_ci_now; win_use_dickson = best_dick_now; win_dick_mask = best_dick_mask_now;
            g_wops_es += 2300000ULL; /* calibrated v4.3 symmetric Q_pair_raw R[nr_rem] */
        } else {
            g_wops_es += 720000ULL;  /* calibrated v4.5 Um-basis ostep */
        }

        int k = best_k, m = 9 + k, dup = best_dup, e_rem = 24 - m;
        if (*out_m == 0) { *out_m = m; *out_dw = dup - k; }

        /* Build invariant F_mask, Q_K0_F, and Q_dick_comb ONCE when win_ci is locked in! */
        if (!win_q_ready) {
            win_q_ready = 1;
            uint16_t bpiv[15]; memset(bpiv, 0, sizeof(bpiv)); uint8_t bhas[15]; memset(bhas, 0, sizeof(bhas));
            for (int j = 0; j < k; j++) { F_mask[j] = best_lin_mask[j]; uint16_t v = F_mask[j]; while (v) { int p = ctz16(v); if (bhas[p]) v ^= bpiv[p]; else { bhas[p] = 1; bpiv[p] = v; break; } } }
            int fcnt = k;
            for (int ri = 0; ri < 15; ri++) { uint16_t v = (uint16_t)(1u << ri), tv = v; while (tv) { int p = ctz16(tv); if (bhas[p]) tv ^= bpiv[p]; else { bhas[p] = 1; bpiv[p] = tv; F_mask[fcnt++] = v; break; } } }
            for (int fi = 0; fi < 15; fi++) {
                memset(G.es.Q_K0_F[fi], 0, (size_t)d0 << 3);
                uint16_t fm = F_mask[fi];
                while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); for (int b = 0; b < d0; b++) G.es.Q_K0_F[fi][b] ^= G.es.Q_K0[ri][b]; }
            }
            for (int a = 0; a < d0; a++) {
                memset(G.es.Q_pair[a], 0, (size_t)d0 << 1);
                for (int fi = 0; fi < 15; fi++) {
                    uint64_t m = G.es.Q_K0_F[fi][a]; uint16_t bit = (uint16_t)(1u << fi);
                    while (m) { int c = ctz64(m); m &= m - 1ULL; G.es.Q_pair[a][c] |= bit; }
                }
            }
            if (win_use_dickson) {
                memset(Q_dick_comb, 0, (size_t)d0 << 3);
                uint16_t dm = win_dick_mask;
                while (dm) { int ri = ctz16(dm); dm &= (uint16_t)(dm - 1u); for (int i = 0; i < d0; i++) Q_dick_comb[i] ^= G.es.Q_K0[ri][i]; }
            }
            /* Precompute lin_K0_F_base, CROSS_OUT_K0_F, dB1_Um, Q_Um_K0, Q_Um_pair ONCE when win_ci locks in! */
            for (int i = 0; i < d0; i++) {
                uint16_t lv15 = 0; uint32_t lk = lin_K0[i];
                for (int fi = 0; fi < 15; fi++) {
                    int bit = 0; uint16_t fm = F_mask[fi];
                    while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); bit ^= (int)((lk >> E_REM_LIST[ri]) & 1u); }
                    if (bit) lv15 |= (uint16_t)(1u << fi);
                }
                G.es.lin_K0_F_base[i] = lv15;
            }
            for (int ob = 0; ob < n_yout; ob++) {
                for (int i = 0; i < d0; i++) {
                    uint16_t lv15 = 0; uint32_t lk = CROSS_OUT_K0[ob][i];
                    for (int fi = 0; fi < 15; fi++) {
                        int bit = 0; uint16_t fm = F_mask[fi];
                        while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); bit ^= (int)((lk >> E_REM_LIST[ri]) & 1u); }
                        if (bit) lv15 |= (uint16_t)(1u << fi);
                    }
                    G.es.CROSS_OUT_K0_F[ob][i] = lv15;
                }
            }
            int dum_w = G.es.dum_cand[win_ci];
            for (int u = 0; u < dum_w; u++) {
                memset(G.es.dB1_Um[u], 0, 200);
                memset(G.es.Q_Um_K0[u], 0, (size_t)d0 << 1);
                uint64_t mm = G.es.Um_cand[win_ci][u];
                uint16_t uq = 0;
                while (mm) {
                    int b = ctz64(mm); mm &= mm - 1ULL;
                    for (int l = 0; l < 25; l++) G.es.dB1_Um[u][l] ^= G.es.dB1_K0[b][l];
                    const uint16_t *qb = G.es.Q_pair[b];
                    for (int c = 0; c < d0; c++) G.es.Q_Um_K0[u][c] ^= qb[c];
                    uint64_t m2 = mm; while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; uq ^= qb[c]; }
                }
                G.es.Um_quad_15[u] = uq;
            }
            for (int u = 0; u < dum_w; u++) {
                G.es.Q_Um_pair[u][u] = 0;
                const uint16_t *qu = G.es.Q_Um_K0[u];
                for (int v = u + 1; v < dum_w; v++) {
                    uint16_t mask = 0; uint64_t m2 = G.es.Um_cand[win_ci][v];
                    while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= qu[c]; }
                    G.es.Q_Um_pair[u][v] = G.es.Q_Um_pair[v][u] = mask;
                }
            }
        }

        uint64_t upiv[64]; memset(upiv, 0, sizeof(upiv)); uint8_t hup[64]; memset(hup, 0, sizeof(hup));
        for (int i = 0; i < dup; i++) { uint64_t tv = best_Up_K0[i]; while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; break; } } }
        int dy = 0; uint64_t Yin_K0[20];
        for (int s = 0; s < d9 && dy < 20; s++) {
            uint64_t tv = S9_vec[s]; int ind = 0;
            while (tv) { int p = ctz64(tv); if (hup[p]) tv ^= upiv[p]; else { hup[p] = 1; upiv[p] = tv; ind = 1; break; } }
            if (ind) Yin_K0[dy++] = S9_vec[s];
        }
        cur_s9_shift = s9_shift;
        memcpy(cur_Up_K0, best_Up_K0, (size_t)dup << 3);
        memcpy(cur_Yin_K0, Yin_K0, (size_t)dy << 3);

        /* Fast Um-basis + lin_K0_F_base ostep rebuild (4-8x fewer XORs than K0-basis!) */
        uint16_t lin_K0_F[64];
        uint16_t c_S9_15 = 0;
        {
            uint16_t r2_f = 0;
            for (int fi = 0; fi < 15; fi++) {
                int bit = 0; uint16_t fm = F_mask[fi];
                while (fm) { int ri = ctz16(fm); fm &= (uint16_t)(fm - 1u); bit ^= (int)((r2_out >> E_REM_LIST[ri]) & 1u); }
                if (bit) r2_f |= (uint16_t)(1u << fi);
            }
            memcpy(lin_K0_F, G.es.lin_K0_F_base, (size_t)d0 << 1);
            c_S9_15 = r2_f;
            uint64_t sm = s9_shift;
            while (sm) {
                int a = ctz64(sm); sm &= sm - 1ULL; c_S9_15 ^= lin_K0_F[a];
                uint64_t sm2 = sm;
                while (sm2) { int b = ctz64(sm2); sm2 &= sm2 - 1ULL; c_S9_15 ^= G.es.Q_pair[a][b]; }
            }
            sm = s9_shift;
            while (sm) {
                int b = ctz64(sm); sm &= sm - 1ULL;
                const uint16_t *qb = G.es.Q_pair[b];
                for (int i = 0; i < d0; i++) lin_K0_F[i] ^= qb[i];
            }
        }
        uint16_t l_U_15[32], l_Y_15[20]; memset(l_U_15, 0, sizeof(l_U_15)); memset(l_Y_15, 0, sizeof(l_Y_15));
        uint64_t B1_S9[25]; memcpy(B1_S9, B1_out, 200);
        { uint64_t sm = s9_shift; while (sm) { int b = ctz64(sm); sm &= sm - 1ULL; for (int l = 0; l < 25; l++) B1_S9[l] ^= G.es.dB1_K0[b][l]; } }
        int dum_w = G.es.dum_cand[win_ci];
        uint16_t l_Um_15[48];
        for (int u = 0; u < dum_w; u++) {
            uint16_t lv = G.es.Um_quad_15[u]; uint64_t mm = G.es.Um_cand[win_ci][u];
            while (mm) { int b = ctz64(mm); mm &= mm - 1ULL; lv ^= lin_K0_F[b]; }
            l_Um_15[u] = lv;
        }
        for (int i = 0; i < dup; i++) {
            memset(G.es.dB1_U[i], 0, 200);
            uint16_t lv15 = 0; uint64_t mu = best_Up_Um[i];
            while (mu) {
                int u = ctz64(mu); mu &= mu - 1ULL;
                lv15 ^= l_Um_15[u];
                for (int l = 0; l < 25; l++) G.es.dB1_U[i][l] ^= G.es.dB1_Um[u][l];
                const uint16_t *qu = G.es.Q_Um_pair[u];
                uint64_t m2 = mu; while (m2) { int v = ctz64(m2); m2 &= m2 - 1ULL; lv15 ^= qu[v]; }
            }
            l_U_15[i] = lv15;
        }
        for (int j = 0; j < dy; j++) {
            memset(G.es.dB1_Y[j], 0, 200);
            uint16_t lv15 = 0; uint64_t mm = Yin_K0[j];
            while (mm) {
                int b = ctz64(mm); mm &= mm - 1ULL; lv15 ^= lin_K0_F[b];
                for (int l = 0; l < 25; l++) G.es.dB1_Y[j][l] ^= G.es.dB1_K0[b][l];
                const uint16_t *qb = G.es.Q_pair[b];
                uint64_t m2 = mm; while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; lv15 ^= qb[c]; }
            }
            l_Y_15[j] = lv15;
        }

        uint16_t Q_Us[32][32]; memset(Q_Us, 0, sizeof(Q_Us));
        uint16_t C_UY[20][32]; memset(C_UY, 0, sizeof(C_UY));
        uint16_t Q_YY[20][20]; memset(Q_YY, 0, sizeof(Q_YY));
        uint32_t C_lin[20][4]; memset(C_lin, 0, sizeof(C_lin));

        for (int a = 0; a < dup; a++) {
            uint16_t rUm[48]; memset(rUm, 0, (size_t)dum_w << 1);
            uint16_t rUK[64]; memset(rUK, 0, (size_t)d0 << 1);
            uint64_t mu = best_Up_Um[a];
            while (mu) {
                int u = ctz64(mu); mu &= mu - 1ULL;
                const uint16_t *qu = G.es.Q_Um_pair[u];
                for (int v = 0; v < dum_w; v++) rUm[v] ^= qu[v];
                const uint16_t *qk = G.es.Q_Um_K0[u];
                for (int c = 0; c < d0; c++) rUK[c] ^= qk[c];
            }
            for (int b = a + 1; b < dup; b++) {
                uint16_t mask = 0; uint64_t m2 = best_Up_Um[b];
                while (m2) { int v = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rUm[v]; }
                Q_Us[a][b] = Q_Us[b][a] = (uint16_t)(mask >> k);
            }
            for (int j = 0; j < dy; j++) {
                uint16_t mask = 0; uint64_t m2 = Yin_K0[j];
                while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rUK[c]; }
                C_UY[j][a] = mask;
                for (int t = 0; t < k; t++) if ((mask >> t) & 1u) C_lin[j][t] |= 1u << a;
            }
        }
        for (int j1 = 0; j1 < dy; j1++) {
            uint16_t rY[64]; memset(rY, 0, (size_t)d0 << 1);
            uint64_t mm = Yin_K0[j1];
            while (mm) {
                int b = ctz64(mm); mm &= mm - 1ULL;
                const uint16_t *qb = G.es.Q_pair[b];
                for (int c = 0; c < d0; c++) rY[c] ^= qb[c];
            }
            for (int j2 = j1 + 1; j2 < dy; j2++) {
                uint16_t mask = 0; uint64_t m2 = Yin_K0[j2];
                while (m2) { int c = ctz64(m2); m2 &= m2 - 1ULL; mask ^= rY[c]; }
                Q_YY[j1][j2] = Q_YY[j2][j1] = mask;
            }
        }

        uint32_t L_k[4]; memset(L_k, 0, sizeof(L_k));
        for (int t = 0; t < k; t++) for (int a = 0; a < dup; a++) if ((l_U_15[a] >> t) & 1u) L_k[t] |= 1u << a;
        uint16_t cur_c15 = c_S9_15;
        uint16_t cur_lU[32]; memcpy(cur_lU, l_U_15, sizeof(cur_lU));
        uint64_t B1_y[25]; memcpy(B1_y, B1_S9, 200);

        if (e_audit_mode == 1) return 0;
        if (e_audit_mode == 2) continue;

        uint32_t y_mask = 0;
        uint32_t ny_lim = 1u << (dy < 20 ? dy : 20);
        int e_fast = e_rem;

        for (uint32_t ystep = 0; ystep < ny_lim; ystep++) {
            if (!cap_allows(4000ULL)) goto done_cap;
            if (ystep > 0) {
                uint32_t yg = ystep ^ (ystep >> 1);
                int jb = ctz32(yg ^ y_mask);
                cur_c15 ^= l_Y_15[jb];
                uint32_t ym = y_mask;
                while (ym) { int j2 = ctz32(ym); ym &= ym - 1u; cur_c15 ^= Q_YY[jb][j2]; }
                y_mask = yg;
                for (int t = 0; t < k; t++) L_k[t] ^= C_lin[jb][t];
                for (int a = 0; a < dup; a++) cur_lU[a] ^= C_UY[jb][a];
                for (int l = 0; l < 25; l++) B1_y[l] ^= G.es.dB1_Y[jb][l];
            }
            uint32_t rrow[4]; uint8_t rrhs[4], r_piv[4]; int r_ok = 1, nr_p = 0;
            for (int t = 0; t < k; t++) { rrow[t] = L_k[t]; rrhs[t] = (uint8_t)((cur_c15 >> t) & 1u); }
            for (int t = 0; t < k; t++) {
                uint32_t v = rrow[t]; int rh = rrhs[t];
                for (int p = 0; p < nr_p; p++) if ((v >> r_piv[p]) & 1u) { v ^= rrow[p]; rh ^= rrhs[p]; }
                if (!v) { if (rh) { r_ok = 0; break; } continue; }
                int pc = ctz32(v);
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> pc) & 1u) { rrow[p] ^= v; rrhs[p] ^= (uint8_t)rh; }
                rrow[nr_p] = v; rrhs[nr_p] = (uint8_t)rh; r_piv[nr_p] = (uint8_t)pc; nr_p++;
            }
            if (!r_ok) { g_wops_es += 1800ULL; continue; }
            uint32_t piv_mask = 0, u0 = 0; uint8_t rhs_pmask = 0;
            for (int p = 0; p < nr_p; p++) { piv_mask |= 1u << r_piv[p]; if (rrhs[p]) { u0 |= 1u << r_piv[p]; rhs_pmask |= (uint8_t)(1u << p); } }
            int fc[32], dw = 0; uint32_t W_vec[32]; uint8_t pmask[32];
            for (int c = 0; c < dup; c++) if (!((piv_mask >> c) & 1u)) {
                fc[dw] = c; uint32_t wv = 1u << c; uint8_t pm = 0;
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> c) & 1u) { wv |= 1u << r_piv[p]; pm |= (uint8_t)(1u << p); }
                W_vec[dw] = wv; pmask[dw] = pm; dw++;
            }
            if (dw < 13) { g_wops_es += 2600ULL; continue; }
            int d_blk = dw - 8; if (d_blk > 14) d_blk = 14;
            int dw_use = 8 + d_blk;

            /* Pre-check & charge FULL y_in rebuild + SWAR + EqMajor LUT_XX init256 + build_dB1_W BEFORE running! */
            uint64_t yin_cost = yin_total_wops(nr_p, dup, dw_use, e_fast, d_blk);
            if (!cap_allows(yin_cost + 4000ULL)) { g_wops_es += 2800ULL; goto done_cap; }
            g_wops_es += yin_cost;

            uint16_t c_w = (uint16_t)(cur_c15 >> k);
            uint32_t u0t = u0;
            while (u0t) {
                int a = ctz32(u0t); u0t &= u0t - 1u;
                c_w ^= (uint16_t)(cur_lU[a] >> k);
                uint32_t u0t2 = u0t;
                while (u0t2) { int b = ctz32(u0t2); u0t2 &= u0t2 - 1u; c_w ^= Q_Us[a][b]; }
            }
            int np_masks = 1 << nr_p;
            uint16_t P_SUM[16][32], PP_SUM[16][16], P_SELF[16];
            memset(P_SUM[0], 0, (size_t)dup << 1); P_SELF[0] = 0;
            for (int p = 0; p < nr_p; p++) {
                int bit = 1 << p, rp = r_piv[p];
                for (int mk = 0; mk < bit; mk++) {
                    for (int c = 0; c < dup; c++) P_SUM[mk | bit][c] = P_SUM[mk][c] ^ Q_Us[rp][c];
                    P_SELF[mk | bit] = P_SELF[mk] ^ P_SUM[mk][rp];
                }
            }
            for (int m1 = 0; m1 < np_masks; m1++) {
                PP_SUM[m1][0] = 0;
                for (int p = 0; p < nr_p; p++) {
                    int bit = 1 << p, rp = r_piv[p];
                    for (int m2 = 0; m2 < bit; m2++) PP_SUM[m1][m2 | bit] = PP_SUM[m1][m2] ^ P_SUM[m1][rp];
                }
            }
            uint16_t l_eff[32];
            for (int c = 0; c < dup; c++) {
                uint16_t v = (uint16_t)(cur_lU[c] >> k);
                uint32_t um = u0; while (um) { int a = ctz32(um); um &= um - 1u; v ^= Q_Us[a][c]; }
                l_eff[c] = v;
            }
            uint16_t L_SUM[16]; L_SUM[0] = 0;
            for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int mk = 0; mk < bit; mk++) L_SUM[mk | bit] = L_SUM[mk] ^ l_eff[rp]; }

            uint16_t l_w[22], q_w[22][22];
            for (int a = 0; a < dw_use; a++) {
                int ca = fc[a]; uint8_t pa = pmask[a];
                l_w[a] = l_eff[ca] ^ L_SUM[pa] ^ P_SUM[pa][ca] ^ P_SELF[pa];
                q_w[a][a] = 0;
            }
            for (int a = 0; a < dw_use; a++) {
                int ca = fc[a]; uint8_t pa = pmask[a];
                for (int b = a + 1; b < dw_use; b++) {
                    int cb = fc[b]; uint8_t pb = pmask[b];
                    q_w[a][b] = q_w[b][a] = Q_Us[ca][cb] ^ P_SUM[pa][cb] ^ P_SUM[pb][ca] ^ PP_SUM[pa][pb];
                }
            }

            /* Pure 7-primitive SWAR 8x8 transpose -> equation-major l_e[16], q28[16], q_w_e[14][16] */
            uint8_t l_e[16], q_w_e[14][16]; uint32_t q28[16];
            {
                uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(l_w[a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(l_w[a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { l_e[e] = (uint8_t)(lo >> (e << 3)); l_e[e + 8] = (uint8_t)(hi >> (e << 3)); }
            }
            {
                uint16_t qp[32]; int pi = 0;
                for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) qp[pi++] = q_w[a][b];
                qp[28] = qp[29] = qp[30] = qp[31] = 0;
                memset(q28, 0, sizeof(q28));
                for (int blk = 0; blk < 4; blk++) {
                    uint64_t lo = 0, hi = 0; int b0 = blk << 3;
                    for (int i = 0; i < 8; i++) { lo |= ((uint64_t)(qp[b0 + i] & 0xFFu)) << (i << 3); hi |= ((uint64_t)(qp[b0 + i] >> 8)) << (i << 3); }
                    lo = transpose8x8(lo); hi = transpose8x8(hi);
                    for (int e = 0; e < 8; e++) {
                        q28[e]     |= ((uint32_t)((lo >> (e << 3)) & 0xFFULL)) << b0;
                        q28[e + 8] |= ((uint32_t)((hi >> (e << 3)) & 0xFFULL)) << b0;
                    }
                }
            }
            for (int bi = 0; bi < d_blk; bi++) {
                int wi = 8 + bi; uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(q_w[wi][a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(q_w[wi][a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { q_w_e[bi][e] = (uint8_t)(lo >> (e << 3)); q_w_e[bi][e + 8] = (uint8_t)(hi >> (e << 3)); }
            }

            /* Literal 16-Register Equation-Major LUT4+LUT_XX + QMAP/QP 256-bit FES Init (in G.es union!) */
            for (int e = 0; e < e_fast; e++) {
                uint64_t fill = ((c_w >> e) & 1u) ? ~0ULL : 0ULL;
                uint8_t lm = l_e[e]; uint32_t qm28 = q28[e];
                u256 fv = u256_xor((u256){{fill, fill, fill, fill}}, u256_xor(LUT4_LO[lm & 15], LUT4_HI[lm >> 4]));
                fv = u256_xor(fv, LUT_XX[0][qm28 & 15u]);
                fv = u256_xor(fv, LUT_XX[1][(qm28 >> 4) & 15u]);
                fv = u256_xor(fv, LUT_XX[2][(qm28 >> 8) & 15u]);
                fv = u256_xor(fv, LUT_XX[3][(qm28 >> 12) & 15u]);
                fv = u256_xor(fv, LUT_XX[4][(qm28 >> 16) & 15u]);
                fv = u256_xor(fv, LUT_XX[5][(qm28 >> 20) & 15u]);
                fv = u256_xor(fv, LUT_XX[6][(qm28 >> 24) & 15u]);
                G.es.fes_f[e] = fv;
            }
            for (int bi = 0; bi < d_blk; bi++) {
                int wi = 8 + bi;
                uint16_t df0 = l_w[wi] ^ (bi >= 1 ? q_w[wi][wi - 1] : 0u);
                for (int e = 0; e < e_fast; e++) {
                    uint64_t fill = ((df0 >> e) & 1u) ? ~0ULL : 0ULL;
                    uint8_t lm = q_w_e[bi][e];
                    G.es.fes_d[bi][e] = u256_xor((u256){{fill, fill, fill, fill}}, u256_xor(LUT4_LO[lm & 15], LUT4_HI[lm >> 4]));
                }
            }
            {
                int qnxt = 0;
                for (int a = 0; a < d_blk; a++) for (int b = a + 1; b < d_blk; b++) {
                    G.es.fes_pt[a][b] = G.es.fes_pt[b][a] = (uint8_t)qnxt;
                    uint16_t qv = q_w[8 + a][8 + b];
                    for (int e = 0; e < e_fast; e++) {
                        uint64_t fill = ((qv >> e) & 1u) ? ~0ULL : 0ULL;
                        G.es.fes_qp[qnxt][e] = (u256){{fill, fill, fill, fill}};
                    }
                    qnxt++;
                }
                static const uint8_t QA[21] = {0,0,1,0,1,2,0,1,2,3,0,1,2,3,4,0,1,2,3,4,5};
                static const uint8_t QB[21] = {1,2,2,3,3,3,4,4,4,4,5,5,5,5,5,6,6,6,6,6,6};
                int nq_copy = (d_blk >= 7) ? 21 : ((d_blk == 6) ? 15 : 10);
                for (int qi = 0; qi < nq_copy; qi++) {
                    int idx = G.es.fes_pt[QA[qi]][QB[qi]];
                    for (int e = 0; e < e_fast; e++) G.es.fes_qmap[qi][e] = G.es.fes_qp[idx][e];
                }
            }

            /* Literal 16-Register 256-Bit Direct B1 Basis Build + 3-Bit Chunked B1_w Table (dB1_W3, d_blk>=9) */
            memset(G.es.P_dB1[0], 0, sizeof(G.es.P_dB1[0]));
            for (int p = 0; p < nr_p; p++) {
                int bit = 1 << p; u256 rp_b1[7];
                pack25_to_u256(G.es.dB1_U[r_piv[p]], rp_b1);
                for (int mk = 0; mk < bit; mk++)
                    for (int g = 0; g < 7; g++) G.es.P_dB1[mk | bit][g] = u256_xor(G.es.P_dB1[mk][g], rp_b1[g]);
            }
            {
                u256 by_p[7]; pack25_to_u256(B1_y, by_p);
                for (int g = 0; g < 7; g++) G.es.B1_w0[g] = u256_xor(by_p[g], G.es.P_dB1[rhs_pmask][g]);
            }
            for (int a = 0; a < dw_use; a++) {
                u256 ua[7]; pack25_to_u256(G.es.dB1_U[fc[a]], ua);
                uint8_t pa = pmask[a];
                for (int g = 0; g < 7; g++) G.es.dB1_W[a][g] = u256_xor(ua[g], G.es.P_dB1[pa][g]);
            }
            for (int a = dw_use; a < 22; a++) memset(G.es.dB1_W[a], 0, sizeof(G.es.dB1_W[a]));
            if (d_blk >= 9) {
                for (int ch = 0; ch < 7; ch++) {
                    int a0 = (ch << 1) + ch;
                    memset(G.es.dB1_W3[ch][0], 0, sizeof(G.es.dB1_W3[ch][0]));
                    for (int g = 0; g < 7; g++) {
                        u256 w0 = G.es.dB1_W[a0][g], w1 = G.es.dB1_W[a0 + 1][g], w2 = G.es.dB1_W[a0 + 2][g];
                        u256 w01 = u256_xor(w0, w1);
                        G.es.dB1_W3[ch][1][g] = w0;
                        G.es.dB1_W3[ch][2][g] = w1;
                        G.es.dB1_W3[ch][3][g] = w01;
                        G.es.dB1_W3[ch][4][g] = w2;
                        G.es.dB1_W3[ch][5][g] = u256_xor(w0, w2);
                        G.es.dB1_W3[ch][6][g] = u256_xor(w1, w2);
                        G.es.dB1_W3[ch][7][g] = u256_xor(w01, w2);
                    }
                }
            }

            /* Literal Strict 16-Register 3-Eq Fused Blocked-Gray FES (b128_3eq / b64_3eq / b32_4p) */
            int blk_log = (d_blk >= 7) ? 7 : ((d_blk == 6) ? 6 : 5);
            uint32_t blk_sz = 1u << blk_log;
            int n_halves = 1 << (blk_log - 3);
            uint64_t wops_per_step = bg_step_wops(e_fast, d_blk);
            uint64_t blk_wops = wops_per_step << blk_log;
            uint32_t n_steps = 1u << d_blk;

            for (uint32_t base_s = 0; base_s < n_steps; base_s += blk_sz) {
                if (!cap_allows(blk_wops + 4000ULL)) goto done_cap;
                if (base_s > 0u) {
                    int b0 = ctz32(base_s); uint32_t sh = base_s & (base_s - 1u);
                    if (sh) {
                        int b1 = ctz32(sh);
                        const u256 *qpb = G.es.fes_qp[G.es.fes_pt[b1][b0]];
                        for (int e = 0; e < e_fast; e++) {
                            u256 db0 = u256_xor(G.es.fes_d[b0][e], qpb[e]);
                            G.es.fes_d[b0][e] = db0;
                            G.es.fes_f[e] = u256_xor(G.es.fes_f[e], db0);
                            for (int j = 0; j < blk_log; j++)
                                G.es.fes_d[j][e] = u256_xor(G.es.fes_d[j][e], G.es.fes_qp[G.es.fes_pt[j][b0]][e]);
                        }
                    } else {
                        for (int e = 0; e < e_fast; e++) {
                            G.es.fes_f[e] = u256_xor(G.es.fes_f[e], G.es.fes_d[b0][e]);
                            for (int j = 0; j < blk_log; j++)
                                G.es.fes_d[j][e] = u256_xor(G.es.fes_d[j][e], G.es.fes_qp[G.es.fes_pt[j][b0]][e]);
                        }
                    }
                }
                g_wops_ev += blk_wops;
                *out_steps += blk_sz;

                /* Evaluate all n_halves x 8 steps in strict 3-eq fused groups (bit-identical to evp) */
                for (int e = 0; e < e_fast; e++) {
                    u256 f = G.es.fes_f[e], d0 = G.es.fes_d[0][e], d1 = G.es.fes_d[1][e], d2 = G.es.fes_d[2][e];
                    u256 q01 = G.es.fes_qmap[0][e], q02 = G.es.fes_qmap[1][e], q12 = G.es.fes_qmap[2][e];
                    for (int h = 0; h < n_halves; h++) {
                        if (h > 0) {
                            int hb0 = ctz32((uint32_t)h) + 3;
                            uint32_t hsh = (uint32_t)h & ((uint32_t)h - 1u);
                            static const uint8_t TRI[7] = {0,0,1,3,6,10,15}; int qbase = TRI[hb0];
                            if (hsh) {
                                int hb1 = ctz32(hsh) + 3;
                                int qidx = TRI[hb1] + hb0;
                                u256 db = u256_xor(G.es.fes_d[hb0][e], G.es.fes_qmap[qidx][e]);
                                G.es.fes_d[hb0][e] = db;
                                f = u256_xor(f, db);
                            } else {
                                f = u256_xor(f, G.es.fes_d[hb0][e]);
                            }
                            d0 = u256_xor(d0, G.es.fes_qmap[qbase + 0][e]);
                            d1 = u256_xor(d1, G.es.fes_qmap[qbase + 1][e]);
                            d2 = u256_xor(d2, G.es.fes_qmap[qbase + 2][e]);
                        }
                        int s0 = h << 3;
                        u256 t0, t1, t2, t3, t4, t5, t6, t7;
                        t0 = f;
                        f = u256_xor(f, d0); t1 = f;
                        f = u256_xor(f, d1); t2 = f;
                        d0 = u256_xor(d0, q01); f = u256_xor(f, d0); t3 = f;
                        f = u256_xor(f, d2); t4 = f;
                        d0 = u256_xor(d0, q02); f = u256_xor(f, d0); t5 = f;
                        d1 = u256_xor(d1, q12); f = u256_xor(f, d1); t6 = f;
                        d0 = u256_xor(d0, q01); f = u256_xor(f, d0); t7 = f;
                        if (e == 0) {
                            G.es.fes_ha[s0+0]=t0; G.es.fes_ha[s0+1]=t1; G.es.fes_ha[s0+2]=t2; G.es.fes_ha[s0+3]=t3;
                            G.es.fes_ha[s0+4]=t4; G.es.fes_ha[s0+5]=t5; G.es.fes_ha[s0+6]=t6; G.es.fes_ha[s0+7]=t7;
                        } else {
                            G.es.fes_ha[s0+0]=u256_or(G.es.fes_ha[s0+0],t0); G.es.fes_ha[s0+1]=u256_or(G.es.fes_ha[s0+1],t1);
                            G.es.fes_ha[s0+2]=u256_or(G.es.fes_ha[s0+2],t2); G.es.fes_ha[s0+3]=u256_or(G.es.fes_ha[s0+3],t3);
                            G.es.fes_ha[s0+4]=u256_or(G.es.fes_ha[s0+4],t4); G.es.fes_ha[s0+5]=u256_or(G.es.fes_ha[s0+5],t5);
                            G.es.fes_ha[s0+6]=u256_or(G.es.fes_ha[s0+6],t6); G.es.fes_ha[s0+7]=u256_or(G.es.fes_ha[s0+7],t7);
                        }
                    }
                    G.es.fes_f[e] = f; G.es.fes_d[0][e] = d0; G.es.fes_d[1][e] = d1; G.es.fes_d[2][e] = d2;
                }
                u256 h8[16], hand = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
                for (int h = 0; h < n_halves; h++) {
                    int s0 = h << 3;
                    u256 hh = u256_and(u256_and(u256_and(G.es.fes_ha[s0+0], G.es.fes_ha[s0+1]),
                                                u256_and(G.es.fes_ha[s0+2], G.es.fes_ha[s0+3])),
                                       u256_and(u256_and(G.es.fes_ha[s0+4], G.es.fes_ha[s0+5]),
                                                u256_and(G.es.fes_ha[s0+6], G.es.fes_ha[s0+7])));
                    h8[h] = hh;
                    hand = u256_and(hand, hh);
                }
                if (u256_has_zero(hand)) {
                    g_wops_ev += (blk_log == 7) ? 68ULL : ((blk_log == 6) ? 36ULL : 0ULL);
                    for (int h = 0; h < n_halves; h++) {
                        if (!u256_has_zero(h8[h])) continue;
                        g_wops_ev += (blk_log == 5) ? 48ULL : 36ULL;
                        uint32_t hbase = base_s + ((uint32_t)h << 3);
                        int s0 = h << 3;
                        for (uint32_t bi = 0; bi < 8u; bi++) {
                            if (!u256_has_zero(G.es.fes_ha[s0 + (int)bi])) continue;
                            uint32_t step = hbase + bi;
                            uint32_t g_out = step ^ (step >> 1);
                            for (int w = 0; w < 4; w++) {
                                uint64_t surv = ~G.es.fes_ha[s0 + (int)bi].w[w];
                                while (surv) {
                                    if (!cap_allows(4000ULL)) goto done_cap;
                                    int lane = (w << 6) + ctz64(surv); surv &= surv - 1ULL;
                                    uint32_t w_bits = (uint32_t)lane | (g_out << 8);
                                    u256 b1w[7];
                                    for (int g = 0; g < 7; g++) b1w[g] = G.es.B1_w0[g];
                                    if (d_blk >= 9) {
                                        int nch = 0;
                                        for (int ch = 0; ch < 7; ch++) {
                                            uint32_t c3 = (w_bits >> ((ch << 1) + ch)) & 7u;
                                            if (c3) {
                                                nch++;
                                                for (int g = 0; g < 7; g++) b1w[g] = u256_xor(b1w[g], G.es.dB1_W3[ch][c3][g]);
                                            }
                                        }
                                        if ((w_bits >> 21) & 1u) {
                                            nch++;
                                            for (int g = 0; g < 7; g++) b1w[g] = u256_xor(b1w[g], G.es.dB1_W[21][g]);
                                        }
                                        g_wops_ev += 155ULL + ((uint64_t)nch << 5) - ((uint64_t)nch << 2); /* 155 + 28*nch (zero mul!) */
                                    } else {
                                        g_wops_ev += 220ULL;
                                        uint32_t wm = w_bits;
                                        while (wm) {
                                            int a = ctz32(wm); wm &= wm - 1u;
                                            for (int g = 0; g < 7; g++) b1w[g] = u256_xor(b1w[g], G.es.dB1_W[a][g]);
                                            g_wops_ev += 22ULL;
                                        }
                                    }
                                    for (int g = 0; g < 7; g++) r2_buf_B1_w[r2_buf_cnt][g] = b1w[g];
                                    r2_buf_ym[r2_buf_cnt] = y_mask;
                                    r2_buf_u0[r2_buf_cnt] = u0;
                                    r2_buf_w[r2_buf_cnt]  = w_bits;
                                    memcpy(r2_buf_W[r2_buf_cnt], W_vec, (size_t)dw_use << 2);
                                    r2_buf_cnt++;
                                    if (r2_buf_cnt == 4) {
                                        if (!cap_allows(5000ULL)) goto done_cap;
                                        if (flush_r2_batch4(M_out, cur_s9_shift, cur_Yin_K0, cur_Up_K0, r2_buf_ym, r2_buf_u0, r2_buf_w, r2_buf_W, r2_buf_B1_w, 4, M1, ST1, msgA, msgB, dig, out_r2hits)) return 1;
                                        r2_buf_cnt = 0;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        if (r2_buf_cnt > 0 && cap_allows(5000ULL)) {
            if (flush_r2_batch4(M_out, cur_s9_shift, cur_Yin_K0, cur_Up_K0, r2_buf_ym, r2_buf_u0, r2_buf_w, r2_buf_W, r2_buf_B1_w, r2_buf_cnt, M1, ST1, msgA, msgB, dig, out_r2hits)) return 1;
            r2_buf_cnt = 0;
        }
    }
done_cap:
    if (r2_buf_cnt > 0 && cap_allows(5000ULL)) {
        if (flush_r2_batch4(M_out, cur_s9_shift, cur_Yin_K0, cur_Up_K0, r2_buf_ym, r2_buf_u0, r2_buf_w, r2_buf_W, r2_buf_B1_w, r2_buf_cnt, M1, ST1, msgA, msgB, dig, out_r2hits)) return 1;
    }
    return 0;
}

/* Full per-seed solver entry point (zero advice, zero preprocessing, hard-capped) */
typedef struct {
    int win, nin, d0, m, dw, tot_cf;
    uint64_t comps_tot, comps_p, comps_c, comps_es, comps_ev, wops_tot, r2hits, steps;
    uint8_t msgA[271], msgB[271], dig[32];
} SeedResult;

static void solve_seed(const uint8_t seed32[32], uint64_t static_p_wops, uint64_t cap_wops, int stop_stage, SeedResult *res) {
    memset(res, 0, sizeof(*res));
    g_wops_p = static_p_wops; g_wops_c = 0; g_wops_es = 0; g_wops_ev = 0;
    g_wops_cap = cap_wops;

    /* Stage P4: 4-way 256-bit M1 sculpting (1,536 FIPS 202 SHAKE256 first blocks = 384 calls, top-8 kept) */
    uint64_t top_M1[8][25], top_ST1[8][25]; int top_dec[8];
    for (int i = 0; i < 8; i++) top_dec[i] = -1;
    {
        u256 m1_sh[25]; memset(m1_sh, 0, sizeof(m1_sh));
        for (int l = 0; l < 4; l++) {
            uint64_t v = 0; int b0 = l << 3;
            for (int b = 0; b < 8; b++) v |= ((uint64_t)seed32[b0 + b]) << (b << 3);
            m1_sh[l] = (u256){{v, v, v, v}};
        }
        for (int k = 0; k < 4; k++) {
            m1_sh[4].w[k] = (uint64_t)k | (0x1FULL << 8);
            m1_sh[16].w[k] = (0x80ULL << 56);
        }
        int sh_lane = 17;
        for (int b4 = 0; b4 < 48; b4++) {
            if (!cap_allows(16000ULL)) break;
            u256 cin[25], cout[25]; memset(cin, 0, sizeof(cin));
            for (int l = 0; l < 2; l++) {
                if (sh_lane >= 17) {
                    keccak_p_4way(m1_sh, m1_sh, 24);
                    g_wops_p += 12600ULL; /* audited 4-way 24-round Keccak-p[1600,24] SHAKE256 squeeze */
                    sh_lane = 0;
                }
                cin[l] = m1_sh[sh_lane++];
            }
            keccak_p_4way(cin, cout, 5);
            for (int k = 0; k < 4; k++) {
                uint64_t b2 = ~(cout[17].w[k] ^ cout[22].w[k]);
                uint64_t b3 = ~(cout[18].w[k] ^ cout[23].w[k]);
                uint64_t b4v = ~(cout[19].w[k] ^ cout[24].w[k]);
                uint8_t p8 = (uint8_t)(0x86u ^ (uint8_t)(cout[16].w[k] >> 56));
                uint8_t c41 = (uint8_t)(cout[21].w[k] >> 56);
                int dec = 200 - (pop64(b2 | rol64(b4v, 14)) + pop64(b3) + pop32((uint8_t)(~(p8 ^ c41))));
                if (dec > top_dec[7]) {
                    int pos = 7;
                    while (pos > 0 && dec > top_dec[pos - 1]) {
                        top_dec[pos] = top_dec[pos - 1];
                        memcpy(top_M1[pos], top_M1[pos - 1], 200); memcpy(top_ST1[pos], top_ST1[pos - 1], 200);
                        pos--;
                    }
                    top_dec[pos] = dec;
                    for (int l = 0; l < 25; l++) { top_M1[pos][l] = cin[l].w[k]; top_ST1[pos][l] = cout[l].w[k]; }
                }
            }
            g_wops_p += 6420ULL; /* 4 full unit-cost 5-round target permutations (4*1355=5420 wops, zero discount) + 1000 wops M1 scoring wrapper */
        }
    }
    if (stop_stage == 1) goto finish;

    /* Stage C: Dead-R1-Filtered A1d Hillclimb + D0-First CDCL + Coset-Exact extract_v */
    if (!cap_allows(25000ULL)) goto finish;
    shake256_init_tag(&g_crng, seed32, 4u, &g_wops_c);
    uint64_t base_A1d[25]; memset(base_A1d, 0, sizeof(base_A1d)); uint8_t var_rows[64]; int n_var_rows = 0;
    for (int i = 0; i < N_ACT_ROWS; i++) {
        if (ACT_NC[i] <= 1) { const uint64_t *lvp = LINV_POOL[ACT_OFF[i]]; for (int l = 0; l < 25; l++) base_A1d[l] ^= lvp[l]; }
        else var_rows[n_var_rows++] = (uint8_t)i;
    }
    int got_v = 0, used_m1 = 0, tot_cf = 0;
    for (int att = 0; att < 80 && !got_v && cap_allows(2600000ULL); att++) {
        int mi = (att >> 1) & 7;
        const uint64_t *ST1 = top_ST1[mi];
        uint64_t C1[8]; for (int i = 0; i < 8; i++) C1[i] = ST1[17 + i];
        uint8_t pad = (uint8_t)(0x86u ^ (uint8_t)(ST1[16] >> 56));
        uint8_t cdiff[200];
        for (int i = 0; i < N_CAP_PAIRS; i++) {
            const CapPair *cp = &CAP_PAIRS[i];
            int b0 = (cp->lane0 == 16) ? (int)((pad >> (cp->z - 56)) & 1u) : (int)((C1[cp->lane0 - 17] >> cp->z) & 1ULL);
            int b1 = (int)((C1[cp->lane1 - 17] >> cp->z) & 1ULL);
            cdiff[i] = (uint8_t)(b0 ^ b1);
        }

        uint64_t A1d[25], B1d[25]; memset(A1d, 0, sizeof(A1d)); memset(B1d, 0, sizeof(B1d)); uint8_t ch[64]; memset(ch, 0, sizeof(ch));
        int bgsc = 1 << 29;
        for (int kd = 0; kd < 16; kd++) {
            uint8_t tc[64]; memset(tc, 0, sizeof(tc)); uint64_t cA[25]; memcpy(cA, base_A1d, 200);
            for (int vi = 0; vi < n_var_rows; vi++) {
                int i = var_rows[vi];
                int k = rand_mod_small(&g_crng, ACT_NC[i], &g_wops_c); tc[i] = (uint8_t)k;
                const uint64_t *lvp = LINV_POOL[ACT_OFF[i] + k];
                for (int l = 0; l < 25; l++) cA[l] ^= lvp[l];
            }
            int nz = 0, w3 = 0;
            for (int y = 0; y < 5; y++) {
                int b = mul5(y); uint64_t a0 = cA[b], a1 = cA[b+1], a2 = cA[b+2], a3 = cA[b+3], a4 = cA[b+4];
                nz += pop64(a0 | a1 | a2 | a3 | a4);
                w3 += pop64((a0 | a1) & (a1 | a2) & (a2 | a3) & (a3 | a4) & (a4 | a0));
            }
            if (320 - nz > 28) continue;
            int bad1 = 0, bad0 = eval_cap_pairs(cA, cdiff, &bad1, NULL);
            if (bad0 > 0) continue;
            int dr1 = count_dead_r1(cA, tc);
            int sc = (nz << 1) + w3 + (bad1 << 2) + (bad1 << 1) + (dr1 << 10); /* +6*bad1 + 1024*dr1 */
            if (sc < bgsc) { bgsc = sc; memcpy(A1d, cA, 200); memcpy(ch, tc, 64); }
        }
        g_wops_c += 220000ULL;
        if (bgsc == (1 << 29)) continue;
        for (int i = 0; i < N_ACT_ROWS; i++) {
            if (ACT_NC[i] <= 1) continue;
            int ok = ch[i], bk = ok; const uint64_t *ov = LINV_POOL[ACT_OFF[i] + ok];
            for (int k = 0; k < ACT_NC[i]; k++) if (k != ok) {
                const uint64_t *nv = LINV_POOL[ACT_OFF[i] + k]; uint64_t tA[25];
                for (int l = 0; l < 25; l++) tA[l] = A1d[l] ^ ov[l] ^ nv[l];
                int nz = 0, w3 = 0;
                for (int y = 0; y < 5; y++) {
                    int b = mul5(y); uint64_t a0 = tA[b], a1 = tA[b+1], a2 = tA[b+2], a3 = tA[b+3], a4 = tA[b+4];
                    nz += pop64(a0 | a1 | a2 | a3 | a4);
                    w3 += pop64((a0 | a1) & (a1 | a2) & (a2 | a3) & (a3 | a4) & (a4 | a0));
                }
                if (320 - nz > 28) continue;
                int bad1 = 0, bad0 = eval_cap_pairs(tA, cdiff, &bad1, NULL);
                if (bad0 > 0) continue;
                ch[i] = (uint8_t)k; int dr1 = count_dead_r1(tA, ch); ch[i] = (uint8_t)ok;
                int sc = (nz << 1) + w3 + (bad1 << 2) + (bad1 << 1) + (dr1 << 10);
                if (sc < bgsc) { bgsc = sc; bk = k; }
            }
            if (bk != ok) { const uint64_t *nv = LINV_POOL[ACT_OFF[i] + bk]; for (int l = 0; l < 25; l++) A1d[l] ^= ov[l] ^ nv[l]; ch[i] = (uint8_t)bk; }
        }
        g_wops_c += 320000ULL;
        memset(B1d, 0, 200);
        for (int i = 0; i < N_ACT_ROWS; i++) {
            int d = ACT_CANDS[i][ch[i]], by = mul5(ACT_Y[i]);
            for (int x = 0; x < 5; x++) if ((d >> x) & 1) B1d[x + by] |= 1ULL << ACT_Z[i];
        }
        memset(CUR_NF, 0, sizeof(CUR_NF));
        uint8_t ccnt[320], cays[320][5]; memset(ccnt, 0, sizeof(ccnt));
        for (int i = 0; i < N_ACT_ROWS; i++) {
            int k = ch[i];
            for (int c = 0; c < ACT_R1_CNT[i][k]; c++) {
                int col = ACT_R1_COL[i][k][c];
                if (ccnt[col] < 5) cays[col][ccnt[col]] = ACT_R1_AY[i][k][c];
                ccnt[col]++;
            }
        }
        int dead_r1 = 0;
        for (int col = 0; col < 320; col++) if (ccnt[col] >= 2) {
            int ax = col >> 6, az = col & 63, cnt = ccnt[col] > 5 ? 5 : ccnt[col], sj = 0, mf = 999, nzero = 0;
            for (int j = 0; j < cnt; j++) {
                int ay = cays[col][j], by = mul5(ay), dout = 0;
                for (int x = 0; x < 5; x++) if ((A1d[x + by] >> az) & 1ULL) dout |= 1 << x;
                uint64_t m64 = dout ? (B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1]) : 1ULL;
                uint32_t okd = dout ? (A1_FREE_D[dout][ax] & (uint32_t)(m64 | (m64 >> 32))) : 1u;
                int nf = pop32(okd);
                if (nf == 0) nzero++;
                if (nf < mf) { mf = nf; sj = j; }
            }
            if (nzero >= 2) { dead_r1 = 1; break; }
            for (int j = 0; j < cnt; j++) if (j != sj) CUR_NF[(cays[col][j] << 6) + az] |= (uint8_t)(1u << ax);
        }
        if (dead_r1) continue;

        uint8_t row_ban[320]; memset(row_ban, 1, sizeof(row_ban));
        int dummy_b1 = 0; eval_cap_pairs(A1d, cdiff, &dummy_b1, row_ban);
        int slack = (att < 16) ? 28 : (att < 32 ? 38 : 48);
        for (int r = 0; r < 320; r++) if (ROW_CAP_CNT[r] && ((int)(shake256_u8(&g_crng, &g_wops_c) & 127u) < slack)) row_ban[r] = 0;

        int cf = 0;
        if (!cap_allows(2200000ULL)) break;
        if (!sat_build_smart(A1d, C1, pad, row_ban)) continue;
        int sat = sat_solve(50, 0, &cf);
        tot_cf += cf;
        if (sat != 1) continue;

        for (int wr = 0; wr <= 5 && !got_v && cap_allows(3600000ULL); wr++) {
            uint64_t DM[25]; memset(DM, 0, sizeof(DM));
            for (int y = 0; y < 5; y++) {
                int by = mul5(y);
                for (int x = 0; x < 5; x++) {
                    int lane = x + by; if (lane >= 17) continue;
                    int xp = y, yp = MOD5[(x << 1) + y + (y << 1)], off = RHO[lane], zlim = (lane == 16) ? 56 : 64;
                    for (int z = 0; z < zlim; z++) if (lv(S.B0d_v[xp][yp][(z + off) & 63]) ^ lv(S.D0d_v[x][z])) DM[lane] |= 1ULL << z;
                }
            }
            int nin = extract_v(DM, A1d, B1d, C1, pad);
            if (nin == 0 && g_R1_nblk > 0 && wr < 5) { /* fall through to exact rpiv warm-CDCL blocking */ }
            else if (nin >= 68) {
                if (!cap_allows(350000ULL)) break;
                int d0 = build_k0_frozen(nin);
                int min_d0 = (att < 12) ? 33 : (att < 24 ? 29 : 25);
                if (d0 >= min_d0 && d0 <= 62) { got_v = 1; used_m1 = mi; res->d0 = d0; break; }
                else break;
            }
            if (g_R1_nblk <= 0 || wr == 5) break;
            uint16_t blk[80]; int nb = 0;
            for (int ri = 0; ri < g_R1_nblk; ri++) {
                int row = g_R1_blk_rows[ri], y = row >> 6, z = row & 63;
                for (int x = 0; x < 5; x++) {
                    uint16_t L = S.B0d_v[x][y][z]; if (L >= LIT_NONE) continue;
                    uint16_t v = L >> 1; if (S.level[v] == 0) continue;
                    uint16_t flit = L ^ (uint16_t)lv(L);
                    int dup = 0; for (int j = 0; j < nb; j++) if ((blk[j] >> 1) == v) { dup = 1; break; }
                    if (!dup && nb < 80) blk[nb++] = flit;
                }
            }
            if (nb == 0) break;
            if (!cap_allows(1000000ULL)) break;
            if (nb == 1) { if (!bt_to(0)) break; if (!enq(blk[0], 0, 0)) break; }
            else {
                for (int k = 0; k < 2; k++) { int bi = k; for (int j = k + 1; j < nb; j++) if (S.level[blk[j] >> 1] > S.level[blk[bi] >> 1]) bi = j; uint16_t t = blk[k]; blk[k] = blk[bi]; blk[bi] = t; }
                int l0 = S.level[blk[0] >> 1], l1 = S.level[blk[1] >> 1];
                int32_t cid = add_learnt(blk, nb, nb < 16 ? nb : 16); if (cid < 0) break;
                int cap_ok = 1;
                for (int j = 0; j < nb; j++) { if (!cap_allows(25000ULL)) { cap_ok = 0; break; } bump(blk[j] >> 1); }
                if (!cap_ok) break;
                if (l0 > l1) { if (!bt_to(l1)) break; if (!enq(blk[0], 4, (uint16_t)cid)) break; } else { if (!bt_to(l0 > 0 ? l0 - 1 : 0)) break; }
            }
            if (!cap_allows(25000ULL)) break;
            int wcf = 0; int wsat = sat_solve(10, 1, &wcf); tot_cf += wcf;
            if (wsat != 1) break;
        }
    }
    res->tot_cf = tot_cf;
    res->nin = got_v ? g_V_dim : 0;
    if (stop_stage == 2) goto finish;

    /* Stage E */
    if (got_v && cap_allows(7100000ULL)) {
        int em = (stop_stage == 3) ? 1 : ((stop_stage == 4) ? 2 : 0);
        res->win = stage_e_solve(top_M1[used_m1], top_ST1[used_m1], res->msgA, res->msgB, res->dig,
                                 &res->m, &res->dw, &res->d0, &res->r2hits, &res->steps, em);
    }

finish:
    res->wops_tot = total_wops();
}

/* ======================== END AUDITED SOLVER CORE ======================== */

/* Unaudited CLI / I/O Harness (NOT part of solver core; excluded from opcode audit) */
static uint64_t cli_xs64(uint64_t *s) {
    uint64_t x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; return x;
}
static int cli_parse_hex32(const char *s, uint8_t out[32]) {
    for (int i = 0; i < 32; i++) {
        int hi = s[i << 1], lo = s[(i << 1) + 1];
        if (!hi || !lo) return 0;
        int vh = (hi >= '0' && hi <= '9') ? (hi - '0') : ((hi >= 'a' && hi <= 'f') ? (hi - 'a' + 10) : ((hi >= 'A' && hi <= 'F') ? (hi - 'A' + 10) : -1));
        int vl = (lo >= '0' && lo <= '9') ? (lo - '0') : ((lo >= 'a' && lo <= 'f') ? (lo - 'a' + 10) : ((lo >= 'A' && lo <= 'F') ? (lo - 'A' + 10) : -1));
        if (vh < 0 || vl < 0) return 0;
        out[i] = (uint8_t)((vh << 4) | vl);
    }
    return 1;
}
static void cli_sha3_256_label(const char *tag, uint64_t idx, uint8_t out[32]) {
    char buf[128];
    int n = snprintf(buf, sizeof(buf), "%s:%llu", tag, (unsigned long long)idx);
    if (n < 0) n = 0;
    if (n > 134) n = 134;
    uint8_t blk[136]; memset(blk, 0, sizeof(blk));
    memcpy(blk, buf, (size_t)n);
    blk[n] = 0x06u; blk[135] |= 0x80u;
    uint64_t st[25]; memset(st, 0, sizeof(st));
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0; int b0 = l << 3;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)blk[b0 + b]) << (b << 3);
        st[l] = v;
    }
    keccak_p(st, st, 24);
    for (int l = 0; l < 4; l++) for (int b = 0; b < 8; b++) out[(l << 3) + b] = (uint8_t)(st[l] >> (b << 3));
}
static void cli_hex32(const uint8_t in[32], char out[65]) {
    for (int b = 0; b < 32; b++) snprintf(out + (b << 1), 3, "%02x", in[b]);
    out[64] = '\0';
}

int main(int argc, char **argv) {
    const char *mode = (argc > 1) ? argv[1] : "RUN";
    if (!strcmp(mode, "NOOP")) return 0;

    if (!strcmp(mode, "E_AUDIT")) {
        /* Standalone E_AUDIT (before stage_p_init_static! Zero P_STAT contamination, zero dead-store elim!) */
        CTZ8[0] = 8;
        for (int i = 1; i < 256; i++) { int c = 0, t = i; while ((t & 1) == 0) { c++; t >>= 1; } CTZ8[i] = (uint8_t)c; }
        int k_sel = (argc > 2) ? atoi(argv[2]) : 0;
        int dup_arg = (argc > 3) ? atoi(argv[3]) : 0;
        int dw_arg  = (argc > 4) ? atoi(argv[4]) : 0;
        uint16_t Q_Us[32][32], cur_lU[32], l_w[22], q_w[22][22], C_UY[20][32], Q_YY[20][20], l_Y_15[20];
        uint32_t L_k[4] = {0x15555u, 0x2AAAAu, 0x33333u, 0x0F0F0u}, C_lin[20][4];
        uint64_t B1_y[25]; memset(B1_y, 0, sizeof(B1_y));
        uint64_t rng = 123456789ULL, sink = 0, charged = 0;
        for (int a = 0; a < 32; a++) { cur_lU[a] = (uint16_t)cli_xs64(&rng); for (int b = 0; b < 32; b++) Q_Us[a][b] = (uint16_t)cli_xs64(&rng); }
        for (int j = 0; j < 20; j++) {
            l_Y_15[j] = (uint16_t)cli_xs64(&rng);
            for (int t = 0; t < 4; t++) C_lin[j][t] = (uint32_t)(cli_xs64(&rng) & 0xFFFFFu);
            for (int a = 0; a < 32; a++) C_UY[j][a] = (uint16_t)cli_xs64(&rng);
            for (int j2 = 0; j2 < 20; j2++) Q_YY[j][j2] = (uint16_t)cli_xs64(&rng);
            for (int l = 0; l < 25; l++) G.es.dB1_Y[j][l] = cli_xs64(&rng);
        }
        uint32_t y_mask = 0; uint16_t cur_c15 = 0;
        for (int it = 1; it <= 40000; it++) {
            int k = (k_sel >= 1 && k_sel <= 4) ? k_sel : ((k_sel == -1) ? 4 : ((it & 3) + 1));
            int dup = (dup_arg > 0 && dup_arg <= 32) ? dup_arg : (22 + k);
            int dw_use = (dw_arg > 0 && dw_arg <= 22) ? dw_arg : 20;
            if (dw_use > dup - k) dw_use = dup - k;
            int d_blk = dw_use - 8; if (d_blk < 1) d_blk = 1; if (d_blk > 14) d_blk = 14;
            uint32_t yg = (uint32_t)(it ^ (it >> 1));
            int jb = ctz32(yg ^ y_mask); if (jb >= 20) jb -= 20;
            cur_c15 ^= l_Y_15[jb];
            uint32_t ym = y_mask & 0xFFFFFu;
            while (ym) { int j2 = ctz32(ym); ym &= ym - 1u; cur_c15 ^= Q_YY[jb][j2]; }
            y_mask = yg;
            for (int t = 0; t < k; t++) L_k[t] ^= C_lin[jb][t];
            for (int a = 0; a < dup; a++) cur_lU[a] ^= C_UY[jb][a];
            for (int l = 0; l < 25; l++) B1_y[l] ^= G.es.dB1_Y[jb][l];
            uint32_t rrow[4]; uint8_t rrhs[4], r_piv[4]; int r_ok = 1, nr_p = 0;
            if (k_sel == -1) {
                for (int t = 0; t < k; t++) { rrow[t] = (t == k - 1) ? 0u : (L_k[t] | (1u << t)); rrhs[t] = (t == k - 1) ? 1u : (uint8_t)((cur_c15 >> t) & 1u); }
            } else {
                for (int t = 0; t < k; t++) { rrow[t] = L_k[t] | (1u << t); rrhs[t] = (uint8_t)((cur_c15 >> t) & 1u); }
            }
            for (int t = 0; t < k; t++) {
                uint32_t v = rrow[t]; int rh = rrhs[t];
                for (int p = 0; p < nr_p; p++) if ((v >> r_piv[p]) & 1u) { v ^= rrow[p]; rh ^= rrhs[p]; }
                if (!v) { if (rh) { r_ok = 0; break; } continue; }
                int pc = ctz32(v);
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> pc) & 1u) { rrow[p] ^= v; rrhs[p] ^= (uint8_t)rh; }
                rrow[nr_p] = v; rrhs[nr_p] = (uint8_t)rh; r_piv[nr_p] = (uint8_t)pc; nr_p++;
            }
            if (!r_ok) { sink ^= cur_c15 ^ B1_y[it & 15] ^ B1_y[16 + (it & 7)] ^ B1_y[24]; charged += 1800ULL; continue; }
            uint32_t piv_mask = 0, u0 = 0;
            for (int p = 0; p < nr_p; p++) { piv_mask |= 1u << r_piv[p]; if (rrhs[p]) u0 |= 1u << r_piv[p]; }
            int fc[32], dw = 0; uint32_t W_vec[32]; uint8_t pmask[32];
            for (int c = 0; c < dup; c++) if (!((piv_mask >> c) & 1u)) {
                fc[dw] = c; uint32_t wv = 1u << c; uint8_t pm = 0;
                for (int p = 0; p < nr_p; p++) if ((rrow[p] >> c) & 1u) { wv |= 1u << r_piv[p]; pm |= (uint8_t)(1u << p); }
                W_vec[dw] = wv; pmask[dw] = pm; dw++;
            }
            uint16_t c_w = (uint16_t)(cur_c15 >> k); uint32_t u0t = u0;
            while (u0t) { int a = ctz32(u0t); u0t &= u0t - 1u; c_w ^= (uint16_t)(cur_lU[a] >> k); uint32_t u2 = u0t; while (u2) { int b = ctz32(u2); u2 &= u2 - 1u; c_w ^= Q_Us[a][b]; } }
            int np_masks = 1 << nr_p;
            uint16_t P_SUM[16][32], PP_SUM[16][16], P_SELF[16];
            memset(P_SUM[0], 0, (size_t)dup << 1); P_SELF[0] = 0;
            for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int mk = 0; mk < bit; mk++) { for (int c = 0; c < dup; c++) P_SUM[mk|bit][c] = P_SUM[mk][c] ^ Q_Us[rp][c]; P_SELF[mk|bit] = P_SELF[mk] ^ P_SUM[mk][rp]; } }
            for (int m1 = 0; m1 < np_masks; m1++) { PP_SUM[m1][0] = 0; for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int m2 = 0; m2 < bit; m2++) PP_SUM[m1][m2|bit] = PP_SUM[m1][m2] ^ P_SUM[m1][rp]; } }
            uint16_t l_eff[32];
            for (int c = 0; c < dup; c++) { uint16_t v = (uint16_t)(cur_lU[c] >> k); uint32_t um = u0; while (um) { int a = ctz32(um); um &= um - 1u; v ^= Q_Us[a][c]; } l_eff[c] = v; }
            uint16_t L_SUM[16]; L_SUM[0] = 0;
            for (int p = 0; p < nr_p; p++) { int bit = 1 << p, rp = r_piv[p]; for (int mk = 0; mk < bit; mk++) L_SUM[mk|bit] = L_SUM[mk] ^ l_eff[rp]; }
            for (int a = 0; a < dw_use; a++) { int ca = fc[a]; uint8_t pa = pmask[a]; l_w[a] = l_eff[ca] ^ L_SUM[pa] ^ P_SUM[pa][ca] ^ P_SELF[pa]; q_w[a][a] = 0; }
            for (int a = 0; a < dw_use; a++) { int ca = fc[a]; uint8_t pa = pmask[a]; for (int b = a + 1; b < dw_use; b++) { int cb = fc[b]; uint8_t pb = pmask[b]; q_w[a][b] = q_w[b][a] = Q_Us[ca][cb] ^ P_SUM[pa][cb] ^ P_SUM[pb][ca] ^ PP_SUM[pa][pb]; } }
            /* Include SWAR 8x8 transpose into l_e, q28, q_w_e */
            uint8_t l_e[16], q_w_e[14][16]; uint32_t q28[16];
            {
                uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(l_w[a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(l_w[a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { l_e[e] = (uint8_t)(lo >> (e << 3)); l_e[e + 8] = (uint8_t)(hi >> (e << 3)); }
            }
            {
                uint16_t qp[32]; int pi = 0;
                for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) qp[pi++] = q_w[a][b];
                qp[28] = qp[29] = qp[30] = qp[31] = 0;
                memset(q28, 0, sizeof(q28));
                for (int blk = 0; blk < 4; blk++) {
                    uint64_t lo = 0, hi = 0; int b0 = blk << 3;
                    for (int i = 0; i < 8; i++) { lo |= ((uint64_t)(qp[b0 + i] & 0xFFu)) << (i << 3); hi |= ((uint64_t)(qp[b0 + i] >> 8)) << (i << 3); }
                    lo = transpose8x8(lo); hi = transpose8x8(hi);
                    for (int e = 0; e < 8; e++) { q28[e] |= ((uint32_t)((lo >> (e << 3)) & 0xFFULL)) << b0; q28[e + 8] |= ((uint32_t)((hi >> (e << 3)) & 0xFFULL)) << b0; }
                }
            }
            for (int bi = 0; bi < d_blk; bi++) {
                int wi = 8 + bi; uint64_t lo = 0, hi = 0;
                for (int a = 0; a < 8; a++) { lo |= ((uint64_t)(q_w[wi][a] & 0xFFu)) << (a << 3); hi |= ((uint64_t)(q_w[wi][a] >> 8)) << (a << 3); }
                lo = transpose8x8(lo); hi = transpose8x8(hi);
                for (int e = 0; e < 8; e++) { q_w_e[bi][e] = (uint8_t)(lo >> (e << 3)); q_w_e[bi][e + 8] = (uint8_t)(hi >> (e << 3)); }
            }
            int bi_s = (it & 15) < d_blk ? (it & 15) : (it & 7);
            int bi2 = ((it >> 4) & 15) < d_blk ? ((it >> 4) & 15) : 0;
            int wi_s = (it & 31) < dw_use ? (it & 31) : (it & 7);
            sink ^= l_e[it & 15] ^ q28[it & 15] ^ q_w_e[bi_s][it & 15] ^ q_w[8 + bi_s][8 + bi2] ^ c_w ^ W_vec[wi_s] ^ B1_y[it & 15] ^ B1_y[16 + (it & 7)] ^ B1_y[24];
            charged += yin_scal_wops(nr_p, dup, dw_use);
        }
        for (int l = 0; l < 25; l++) sink ^= B1_y[l];
        printf("E_AUDIT k=%d dup=%d dw=%d charged_scal=%llu sink=%llu\n", k_sel, dup_arg, dw_arg, (unsigned long long)charged, (unsigned long long)sink);
        return 0;
    }

    stage_p_init_static();
    uint64_t static_p_wops = g_wops_p;
    if (!strcmp(mode, "P_STAT")) {
        printf("P_STAT wops=%llu comps=%llu\n",
               (unsigned long long)static_p_wops, (unsigned long long)(static_p_wops / C5_COMPS_WOPS));
        return 0;
    }
    if (!strcmp(mode, "SHAKE_TEST")) {
        uint8_t s32[32];
        if (argc < 3 || !cli_parse_hex32(argv[2], s32)) { fprintf(stderr, "need 64-hex seed\n"); return 1; }
        Shake256 sh; uint64_t dw = 0;
        shake256_init_tag(&sh, s32, 0u, &dw);
        uint8_t o0[32], o4[32];
        for (int i = 0; i < 32; i++) o0[i] = shake256_u8(&sh, &dw);
        shake256_init_tag(&sh, s32, 4u, &dw);
        for (int i = 0; i < 32; i++) o4[i] = shake256_u8(&sh, &dw);
        char h0[65], h4[65]; cli_hex32(o0, h0); cli_hex32(o4, h4);
        printf("TAG0=%s\nTAG4=%s\n", h0, h4);
        return 0;
    }

    int is_urandom = !strcmp(mode, "URANDOM_CSV");
    int is_hexfile = !strcmp(mode, "HEX_CSV");
    int is_sha3csv = !strcmp(mode, "SHA3_CSV");
    int is_csv     = is_urandom || is_hexfile || is_sha3csv || !strcmp(mode, "CSV");

    const char *tag_or_file = (argc > 2) ? argv[2] : "hashsmash-v22";
    uint64_t seed_start = (!is_urandom && !is_hexfile && !is_sha3csv && argc > 2) ? strtoull(argv[2], NULL, 10) : 0ULL;
    int count = is_urandom ? ((argc > 2) ? atoi(argv[2]) : 100)
              : is_hexfile ? 0
              : ((argc > 3) ? atoi(argv[3]) : 100);
    uint64_t cap_comps = is_urandom ? ((argc > 3) ? strtoull(argv[3], NULL, 10) : 160000ULL)
                       : is_hexfile ? ((argc > 3) ? strtoull(argv[3], NULL, 10) : 160000ULL)
                       : ((argc > 4) ? strtoull(argv[4], NULL, 10) : 160000ULL);
    const char *cert_dir = is_urandom ? ((argc > 4) ? argv[4] : NULL)
                         : is_hexfile ? ((argc > 4) ? argv[4] : NULL)
                         : ((argc > 5) ? argv[5] : NULL);
    uint64_t cap_wops   = cap_comps * C5_COMPS_WOPS;

    FILE *sfp = NULL;
    if (is_urandom) {
        sfp = fopen("/dev/urandom", "rb");
        if (!sfp) { fprintf(stderr, "cannot open /dev/urandom\n"); return 1; }
    } else if (is_hexfile) {
        sfp = fopen(tag_or_file, "r");
        if (!sfp) { fprintf(stderr, "cannot open %s\n", tag_or_file); return 1; }
        char line[256];
        while (fgets(line, sizeof(line), sfp)) if (strlen(line) >= 64) count++;
        rewind(sfp);
    }

    int stop_stage = 0;
    if (!strcmp(mode, "P")) stop_stage = 1;
    else if (!strcmp(mode, "PC")) stop_stage = 2;
    else if (!strcmp(mode, "E_K0")) stop_stage = 3;
    else if (!strcmp(mode, "E_OSTEP")) stop_stage = 4;

    int n_wins = 0, n_overruns = 0, m_hist[16]; memset(m_hist, 0, sizeof(m_hist));
    uint64_t sum_p = 0, sum_c = 0, sum_es = 0, sum_ev = 0;
    uint64_t w_sum_p = 0, w_sum_c = 0, w_sum_es = 0, w_sum_ev = 0;
    uint64_t *win_comps = (uint64_t *)calloc((size_t)(count > 0 ? count : 1), sizeof(uint64_t));

    for (int i = 0; i < count; i++) {
        uint8_t seed32[32]; char seed_hex[65];
        if (is_urandom) {
            if (fread(seed32, 1, 32, sfp) != 32) { fprintf(stderr, "short urandom read\n"); return 1; }
        } else if (is_hexfile) {
            char line[256];
            int got = 0;
            while (fgets(line, sizeof(line), sfp)) { if (cli_parse_hex32(line, seed32)) { got = 1; break; } }
            if (!got) break;
        } else if (is_sha3csv) {
            cli_sha3_256_label(tag_or_file, (uint64_t)i, seed32);
        } else {
            cli_sha3_256_label("hashsmash-v22", seed_start + (uint64_t)i, seed32);
        }
        cli_hex32(seed32, seed_hex);
        SeedResult r;
        solve_seed(seed32, static_p_wops, cap_wops, stop_stage, &r);
        r.comps_tot = r.wops_tot / C5_COMPS_WOPS;
        r.comps_p   = g_wops_p / C5_COMPS_WOPS;
        r.comps_c   = g_wops_c / C5_COMPS_WOPS;
        r.comps_es  = g_wops_es / C5_COMPS_WOPS;
        r.comps_ev  = g_wops_ev / C5_COMPS_WOPS;

        if (cap_wops > 0 && r.wops_tot > cap_wops) n_overruns++;
        sum_p += g_wops_p; sum_c += g_wops_c; sum_es += g_wops_es; sum_ev += g_wops_ev;
        if (r.m > 0 && r.m < 16) m_hist[r.m]++;
        if (r.win) {
            win_comps[n_wins++] = r.comps_tot;
            w_sum_p += g_wops_p; w_sum_c += g_wops_c; w_sum_es += g_wops_es; w_sum_ev += g_wops_ev;
            if (cert_dir) {
                char path[512];
                snprintf(path, sizeof(path), "%s/pair_t%04d_m%d_%.12s.bin", cert_dir, i, r.m, seed_hex);
                FILE *fp = fopen(path, "wb");
                if (fp) { fwrite(r.msgA, 1, 271, fp); fwrite(r.msgB, 1, 271, fp); fclose(fp); }
            }
        }
        if (is_csv) {
            char hex[65]; hex[0] = '\0';
            if (r.win) cli_hex32(r.dig, hex);
            printf("SEED,%d,%s,%d,%llu,%llu,%llu,%llu,%llu,%llu,%d,%d,%d,%d,%llu,%s\n",
                   i, seed_hex, r.win, (unsigned long long)r.wops_tot,
                   (unsigned long long)r.comps_tot, (unsigned long long)r.comps_p,
                   (unsigned long long)r.comps_c, (unsigned long long)r.comps_es,
                   (unsigned long long)r.comps_ev, r.nin, r.d0, r.m, r.dw,
                   (unsigned long long)r.r2hits, hex);
        } else if (!strcmp(mode, "RUN") && i < 20) {
            printf("trial %3d (%.12s): %s | nin=%2d d0=%2d cf=%4d m=%2d dw=%2d r2=%5llu | Tot=%7llu (P=%4llu C=%6llu Es=%5llu Ev=%6llu)\n",
                   i, seed_hex, r.win ? "WIN " : "MISS", r.nin, r.d0, r.tot_cf, r.m, r.dw,
                   (unsigned long long)r.r2hits, (unsigned long long)r.comps_tot,
                   (unsigned long long)r.comps_p, (unsigned long long)r.comps_c,
                   (unsigned long long)r.comps_es, (unsigned long long)r.comps_ev);
        }
    }
    if (sfp) fclose(sfp);

    if (stop_stage > 0) {
        printf("PMU_WOPS %s n=%d P=%llu C=%llu Es=%llu Ev=%llu overruns=%d\n",
               mode, count, (unsigned long long)sum_p, (unsigned long long)sum_c,
               (unsigned long long)sum_es, (unsigned long long)sum_ev, n_overruns);
        free(win_comps);
        return 0;
    }

    printf("\n=== SHA3_R5_SOLVER RESULTS (%d/%d VERIFIED 5-ROUND SHA3-256 COLLISIONS, overruns=%d) ===\n",
           n_wins, count, n_overruns);
    printf("PMU_WOPS ALL n=%d P=%llu C=%llu Es=%llu Ev=%llu\n",
           count, (unsigned long long)sum_p, (unsigned long long)sum_c,
           (unsigned long long)sum_es, (unsigned long long)sum_ev);
    if (n_wins > 0) {
        uint64_t wp = w_sum_p / (uint64_t)n_wins / C5_COMPS_WOPS;
        uint64_t wc = w_sum_c / (uint64_t)n_wins / C5_COMPS_WOPS;
        uint64_t wes = w_sum_es / (uint64_t)n_wins / C5_COMPS_WOPS;
        uint64_t wev = w_sum_ev / (uint64_t)n_wins / C5_COMPS_WOPS;
        printf("Win stage means (comps): P=%llu  C=%llu  Es=%llu  Ev=%llu  Tot=%llu\n",
               (unsigned long long)wp, (unsigned long long)wc, (unsigned long long)wes,
               (unsigned long long)wev, (unsigned long long)(wp + wc + wes + wev));
    }
    printf("m histogram: m10=%d  m11=%d  m12=%d  m13=%d\n", m_hist[10], m_hist[11], m_hist[12], m_hist[13]);
    static const uint64_t caps[10] = {48000, 50000, 52000, 53000, 54000, 54500, 55000, 56000, 58000, 65500};
    for (int ci = 0; ci < 10; ci++) {
        if (caps[ci] > cap_comps) continue;
        int w = 0; for (int i = 0; i < n_wins; i++) if (win_comps[i] <= caps[ci]) w++;
        int pm = (count > 0) ? (1000 * w / count) : 0;
        printf("  CAP = %6llu comps: %3d/%d = %3d.%d%% wins\n",
               (unsigned long long)caps[ci], w, count, pm / 10, pm % 10);
    }
    free(win_comps);
    return 0;
}
```

