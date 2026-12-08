# Uniform Zero-Advice Sub-1-MiB 5-Round SHA3-256 Collision Attack in $2^{18.93157}$ Target Compressions (`v5`)

## 1. Executive Summary & Headline Claim

This submission targets `sha3-256-r5-exploratory` (`sha3-256-r5-prefix-v1`, `collision-frontier-v5`, $C(5) = 1355$, `hashsmash-scalar-tm-v1`, minimum success probability $0.39$) with a single **uniform, zero-advice, zero-preprocessing, freestanding `-nostdlib -static` Linux ELF binary** (`sha3_r5_w58_solver.c`, SHA-256 `caa73ca84e1116d7973f2ba3df57bd24dc02962755401529d28a897fc3bf0aca`). Building on our prior `v4` (`19.85763b`), `v5` introduces two major algorithmic accelerators — **Stage C same-column Round-1 `A1` collision elimination + 200-pair `D0d` level-0 pre-filtering** (cutting median Stage-C cost by `2.30x` from `292K` to `127K` comps, `82K` on wins) and **Stage E exact algebraic 2nd-derivative ANF extraction + 16-step blocked Gray-code `e_fast = 12` FES + sparse 10-bit `CORE_B3` 5-round filter** (cutting median Stage-E cost to `90.0K` scalar + `82.0K` vec256) — lowering the hard runtime cap nearly a full bit to **`CAP_COMPS = 500,000` (`18.93157b`)**:

| Parameter | Claimed Value | Exact Measured / Certified Evidence |
|---|---|---|
| **Target** | `sha3-256-r5-prefix-v1` | Exact FIPS-202 5-round SHA3-256 ($IV = 0^{1600}$, $r = 1088$, $c = 512$, `0x06` + `pad10*1`, 2-block `271`-byte messages `M1 \|\| M2 \|\| 0x86`, full 256-bit digest) |
| **`time_log2`** | **`18.93157`** | Hard runtime cap `CAP_COMPS = 500,000` (`g_cap_wops = 677,500,000`), $\log_2(500000) = 18.93156857 < 18.93157$ (`0/400` cap overruns across all wins and misses) |
| **`preprocessing_log2`** | **`0`** | Zero offline preprocessing: Stages P, C, and E execute sequentially online from scratch on every run |
| **`nonuniform_advice_log2_bytes`** | **`0`** | **`0` bytes** nonuniform advice: the `#593` core, `BETA2`, `T_inv`, `DDT`, `M1`, and `V` are computed online |
| **`memory_log2_bytes`** | **`20`** (`1.00 MiB`) | Freestanding `-nostdlib -static` Linux ELF (`text = 112,808 B`, `data = 0 B`, `bss = 709,008 B`, **`dec = 821,816 B = 802.55 KiB`**); `ldd: not a dynamic executable`; `nm -u: 0`; **compiler `-fstack-usage` worst-case static call-graph stack `113,568 B` (`0` dynamic frames) -> analytical worst-case total `935,384 B` (`913.46 KiB`) exact / `962,560 B` (`940.00 KiB`) 4 KiB page-aligned + vDSO/vvar `< 1,048,576 B`**; live Linux `/proc/<pid>/status` empirical corroboration across all `400/400` runs: **`VmHWM min = 808 KiB, median = 852 KiB, max = 924 KiB`** and **`VmPeak max = 968 KiB < 1,024 KiB`** |
| **`success_probability`** | **`0.40`** (`> 0.39`) | Pre-registered consecutive fresh-seed campaign `seeds 200000..200399` ($N = 400$): **`188 / 400 = 47.00%`** distinct verified 271-byte collisions (`188/188` offline re-verified against `verifier/keccak.py:sha3_256(rounds=5)`); conditional on i.i.d. Bernoulli trials (`H1`), exact two-sided **95% Clopper-Pearson LB = `0.420219 > 0.40`**, **99% LB = `0.405154 > 0.40`**, one-sided binomial $p = 6.85 \times 10^{-4}$ vs $H_0: p \le 0.39$ |
| **Normalized Score** | **`18.93157`** | Zero RAM penalty (`memory_log2_bytes = 20`); **`-0.92606` bits (`1.90x` faster)** than our live `#1` `v4` (`19.85763b`) and **`-4.17793` bits (`18.10x` faster)** than `#2` (`23.10950b`) |

*Scope note:* `baseline_improved = "sha3-256-r5-nominal-v2"` is the organizer-required nominal reference identifier ($2^{128}$), not a qualified baseline. Built independently with classical literature attributions in Section 7.2.

## 2. Cryptanalytic Architecture (Online Stage P -> Same-Column-Free Stage C -> Blocked-Gray `K-WAY SYMP-Hc` Stage E)

### 2.1 Exact Challenge-Defined Prefix-Round SHA3-256 Two-Block Format (`271` Bytes, `IV = 0`)
Consistent with `sha3-256-r5-prefix-v1` and official `verifier/keccak.py:sha3_256(rounds=5)`, the reduced permutation applies the **prefix rounds `0..4`** of Keccak-$f[1600]$ (round constants `RC[0..4]`, rather than FIPS 202's suffix-round `Keccak-p[1600, 5]` using `RC[19..23]`), preserving exact FIPS-202 SHA3-256 sponge parameters ($IV = 0^{1600}$, rate $r = 1088$, capacity $c = 512$, domain suffix `0x06` + `pad10*1`, full 256-bit digest). Every colliding message pair $(M_a, M_b) \in \{0,1\}^{271 \times 8}$ consists of:
1. A shared 136-byte first block $M_1$ absorbed from $0^{1600}$ through prefix rounds `0..4`: $S_1 = \mathrm{Keccak\text{-}prefix}_5(M_1 \parallel 0^{512})$, yielding capacity $C_1 = S_1[17..24]$ and rate carry $S_1[0..16]$.
2. Two distinct 135-byte final blocks $(M_{2,a}, M_{2,b})$ padded strictly per FIPS-202 (`0x06` + `pad10*1` -> final byte `0x86` at byte offset `135` of block 2), yielding internal states $M_a^{(0)} = ((M_{2,a} \parallel \texttt{0x86}) \oplus S_1[0..16]) \parallel C_1$ and $M_b^{(0)} = M_a^{(0)} \oplus \Delta M$ with identical capacity $C_1$ and $\Delta M[16]_{56..63} = 0$.
3. Applying prefix rounds `0..4` produces $S_a = \mathrm{Keccak\text{-}prefix}_5(M_a^{(0)})$ and $S_b = \mathrm{Keccak\text{-}prefix}_5(M_b^{(0)})$ with identical first 4 lanes ($256$-bit SHA3-256 digest) and $M_a \ne M_b$.

### 2.2 Stage P: 100% Online Core Search & Top-8 `M1` Capacity Sculpting (`median 20,593.1` comps)
1. **Runtime Table Construction & Exact $320 \times 320$ $\theta^{-1}$ Inversion:** `stage_p_init()` constructs `CTZ8[256]`, `POP8[256]`, the 5-bit $\chi$ DDT (`CHI_OUTS`, `PRE`, `CHI_WT`, `MIN_W1_ROW`, `B0D_ALLOW`, `A1_FREE_D`, `W2_FREE_AX`, `W2_KILL`, `CHI_EQ_*`), and inverts the $320 \times 320$ Keccak $\theta$ parity matrix over $\mathbb{F}_2$ online from scratch.
2. **Inline 10-Bit CP-Kernel Core + 64-Block Zero-Block MitM:** Enumerates 10-bit CP-kernel cores ($w_3 \le 19, w_4 = 0$) and runs the 64-block 25-bit-slice MitM immediately per core, halting upon recovering the optimal `#593` core (`CORE_A3`, 10 bits across 5 columns, `BETA2` with $w_2 = 24$, $59$ active Round-1 rows, `min_w1 = 127`, and `24` exact Round-2 linear equations `R2_EQS`). Precomputes `LINV_POOL[192][32]` ($L^{-1}(\text{cand})$ for all 59 active rows).
3. **Online Top-8 `M1` Capacity Sculpting (`8,192` tries once per run):** Samples 8,192 random first blocks $M_1$, runs 5-round Keccak-$f[1600]$, and scores each capacity state $C_1$ by the exact count of decoupled Round-0 $\chi$ rows (`dec = 200 - mvc`, maximizing freedom in lanes $17..24$ and the padded byte `0x86` xor $S_1[16]_{56..63}$), retaining the top-8 distinct sculpted $M_1$ states in `10.1K` comps once per run.

### 2.3 Stage C Crusher: Same-Column Round-1 Collision Elimination + 200-Pair `D0d` Pre-Filter (`median 126,968.8` comps, `82,003.7` on wins, `c_ok = 90.25%`)
In `v4`, ~97% of Stage-C CDCL candidate solutions failed Round-1 GF(2) consistency (`r1fail`) because `#593` induces ~20 pairs of single-bit Round-1 equations querying the **exact same `(ax, az)` column of `A^(1)`** (`A1[ax, ay1, az] ^ A1[ax, ay2, az] == rhs1 ^ rhs2`), canceling $D_1[ax, az]$ and collapsing whenever both `A1` bits froze to constants on $V_0$. `v5` eliminates this bottleneck cleanly:
1. **Same-Column `A1_FREE_D` Masking + Smart `W2_KILL` / `KB_ROT`:** For every `(ax, az)` column containing `cnt >= 2` active Round-1 equation rows, `stage_c_connect` masks `B0D_ALLOW` on `cnt - 1` rows through `A1_FREE_D[dout][ax]` so at least one bit in each same-column equation pair remains non-constant in $V_0$; in `stage_c3_extract_v`, `W2_FREE_AX` preserves that free column when selecting weight-2 kill bits, and `KB_ROT` balances `d == 0` rows without sacrificing affine dimension (`mean n_in = 66.76`, `max n_in = 89`).
2. **Exact 200-Pair `D0d` Level-0 Pre-Filter (`check_a1d_lvl0_ok`) + Safe `ban_this`:** Screens candidate `A1d` patterns against all 200 fixed capacity/pad `(B0d, D0d)` constraints at level 0 before entering the CDCL solver, immediately pruning infeasible `B1d -> A1d` targets in `< 320` ops instead of burning thousands of CDCL conflicts, paired with `ban_w4 = 110` and `c_slice <= 320K` comps per top-8 $M_1$.

### 2.4 Stage E Turbo: Algebraic 2nd-Derivative ANF + `K-WAY SYMP-Hc` + 16-Step Blocked Gray `e_fast = 12` FES (`median 90.0K` scalar + `82.0K` vec256)
1. **Exact Algebraic 2nd-Derivative ANF Extraction (Zero `N*(N-1)/2` 2-Round `keccak_p` Calls):** Stage C exports up to `MAX_V_DIM = 96` basis vectors (`mean n_in = 66.76`, observed `max n_in = 89`), and Stage E randomly permutes them and works on a subspace of capped dimension $N = \min(n_{\text{in}}, 80) \le 80$ (`u128_t`). Because $\Delta B^{(1)}$ is linear on $V$, every bilinear cross-term $\Delta^2 A^{(2)}_{i,j}[x, y, z] = (\Delta B^{(1)}_i[x+1] \land \Delta B^{(1)}_j[x+2]) \oplus (\Delta B^{(1)}_j[x+1] \land \Delta B^{(1)}_i[x+2])$ is computed directly from the $N$ pre-stored `dB1_orig` states (reusing `G.E.orig_bas` scratch with zero extra static RAM), eliminating all $\binom{N}{2}$ 2-round `keccak_p` evaluations and cutting ANF extraction `4x`.
2. **Simultaneous Isotropic Fiber Linearization (`K-WAY SYMP-Hc`, `stage_e_grow_symp_hc_u128`):** Using greedy equation ordering (`pair_ovlp`, `n_ord = 6`) and nested kernel stacking $\bigcap_{e \in S} \operatorname{im}(B_e|_H) = (\sum_{e \in S} \ker B_e|_H)^\perp$, Stage E grows simultaneously totally isotropic subspaces $U$ ($u^T Q_e u' = 0$ for $e < m$) of order **$m \in \{7, 8, 9, 10\}$** (`mean m = 8.127`; `37/400` runs reach $m = 10$, achieving a $1{,}024\times$ lossless quadratic-to-linear collapse with zero Dickson branching).
3. **16-Step Blocked Gray-Code `e_fast = 12` FES (`stage_e_scan_quad12_blk16`, `SCAN_STEP_WOPS = 72`) + Compact 64-Entry `hi_C` + Sparse 10-Bit `CORE_B3` Filter:**
   - Filters **`e_fast = 12`** equations simultaneously (`2x` fewer survivors than `v4`'s `e_fast = 11`), processing 16 Gray steps per block (`4,096` pairs/block) while keeping `d0, d1, d2, d3` and `q01..q23` in registers across the 16 steps (`4x64`-bit fused Half 1 + Half 2 in C99, zero ARM64 register spills).
   - Replaces `v4`'s 4,096-entry `df_lo_seq` and `hi_C_seq` tables (`-16 KiB` static RAM) with compact 64-entry split tables `hi_C_lo[64]`/`hi_C_hi[64]`, and upgrades `stage_e_check_5r_from_B1` with a sparse 10-bit `CORE_B3` single-$\chi$ Round-3 filter (`1,150` wops vs `1,400`).
   - Across `56.56` trillion original candidate pairs covered in the `N = 400` campaign, total Stage E work averages just **`0.00202` word-RAM primitives per original candidate pair**.

## 3. Complete `collision-frontier-v5` Accounting, Hard Cap Enforcement & ISA Purity

### 3.1 Strict Pre-Operation Cap Enforcement & Pre-Charged I/O Reserve (`0 / 400` Overruns)
Every charged primitive counter (`g_p_wops`, `g_c_wops`, `g_e_scalar_wops`, `g_e_vec256_wops`) is summed inside `cur_tot_wops()` together with a pre-charged mandatory I/O reserve **`R5_IO_RESERVE = 16,384`** word-RAM primitives (`12.09` target compressions):
```c
static inline uint64_t cur_tot_wops(void) {
    return g_p_wops + g_c_wops + g_e_scalar_wops + g_e_vec256_wops + R5_IO_RESERVE;
}
```
- **Pre-operation guards:** Every bounded work unit across Stage P (`stage_p_init`, `M1` sculpting), Stage C (`stage_c_connect`, `sc_solve_cdcl`, `stage_c3_extract_v`), and Stage E (`stage_e_search`, algebraic ANF extraction, Gram/isotropic setup, `stage_e_scan_quad12_blk16` / `stage_e_scan_quad12_1step` budget-guarded step truncation, survivor evaluation, and final dual `keccak_p` verification) checks `budget_exceeded(step_upper_bound)` **strictly before** executing work.
- **Hard runtime exit invariants:** Immediately before output, `fs_main` enforces `if (g_res.cap_wops > 0ULL && g_res.tot_wops > g_res.cap_wops) sys_exit(99);`, and after literally counting every CLI parsing, decimal conversion (division-free power-of-10 subtraction), hex encoding, and `sys_write` operation in `g_out_wops`, enforces `if (!g_dump_handoff && g_out_wops > R5_IO_RESERVE) sys_exit(98);`.
- **Empirical verification (`0` overruns):** Tight-cap stress test across 20 caps (`cap = 13 .. 500,000` comps) passed **`20 / 20`** (`0` exit-98/99). Across all **`400 / 400`** runs (all 188 wins and all 212 misses) of the pre-registered campaign: `max_tot_wops_all = 677,490,520 <= 677,500,000` (`499,993.00 <= 500,000` comps), `max_tot_wops_win = 675,743,788` (`498,703.90` comps), and `max_out_wops = 3,380 <= 16,384` (`20.6%` of pre-charged reserve).

### 3.2 Literal 7-Primitive 256-Bit WordRAM Audit of Stage E (`SCAN_STEP_WOPS = 72`)
In `collision-frontier-v5`, each primitive operates on a 256-bit word (`load/store`, `add/sub mod 2^256`, `AND/OR/XOR/NOT`, `shift/rot`, `cmp`, `branch`, `rand256`).
- In `stage_e_scan_quad12_blk16` (`d_blk >= 4`), the 4 quadrants of 64 bits form a single 256-bit word per equation (`e = 0..11`). For each 16-step block (`4,096` pairs), each equation's state `(F, D0..D3, q01..q23)` is loaded once from flat 1-D memory, stepped through all 16 Gray-code updates in registers (`25` XORs, zero memory traffic inside the 16 steps), OR-accumulated into 16 block accumulators `a0..a15`, and stored back once per block.
- **Conservative charging (`SCAN_STEP_WOPS = 72`, `1,152` per 16-step block):** While inline comments on lines 3447 and 4214 of `sha3_r5_w58_solver.c` note a tighter register-pinned lower bound (`<= 59.5 < 62`), the frozen solver (`sha3_r5_w58_solver.c`, lines 4215, 4486, 4495) actually charges **`SCAN_STEP_WOPS = 72ULL`** for all `d_blk >= 4` (and `104ULL` for rare `d_blk < 4`).
- **Organizer Docker verification (`r5-counted-isotropic-fes`):** Executes the literal flat-1D 7-primitive `WordRAM256` interpreter (un-unrolled loop over `e = 1..11`, counting every single `load/store/add/sub/and/or/xor/not/shl/shr/cmp/branch`) on the real `m = 9, d_blk = 7` fiber from campaign seed `200148` (`128` steps = `8` blocks), verifying **`loop_ops = 8,616`** -> **`67.3125` primitives/step** (`<= 68.75` steady-state per-block for `d_blk = 12`) **`< 72.000 = SCAN_STEP_WOPS`**, bit-for-bit agreement on every block-end direct ANF snapshot, and exact 3-round $\Delta A^{(3)} = \text{CORE\_A3}$ on pass-24 survivors (`2` hits). Survivor checks are charged separately (`64` ops/pass-12 survivor + exact reconstruction + `1,150` ops per sparse 5-round filter + `2 * 1,355 + 3,072` ops per full verification).

### 3.3 Zero Illegal Instructions (`0 / 27,201`), Static Expansion (`1.0604x`), & Hardware PMU Audit
- **100% Pure 7-Primitive C99:** Zero hardware bitscan/popcount/parity compiler builtins (`__builtin_ctz*`, `__builtin_clz*`, `__builtin_popcount*`, `__builtin_parity*` completely absent; replaced by runtime-built `CTZ8[256]`/`POP8[256]` tables charged in Stage P), zero `mul`/`div` (even `cap_comps * 1355` uses shift-add `mul1355()`, CLI decimal output uses power-of-10 subtraction, and all hot-path arrays use power-of-2 strides with explicit shift offsets).
- **`objdump -d` 100% Static Audit of the Frozen Linux ELF (`sha3_r5_w58_solver`, `27,201` instructions):**
  - **`0` SIMD / NEON / FP instructions** (`-mgeneral-regs-only -fno-tree-vectorize -fno-tree-slp-vectorize`)
  - **`0` multiply/divide instructions** (`mul`, `madd`, `msub`, `smaddl`, `umaddl`, `smull`, `umull`, `umulh`, `smulh`, `sdiv`, `udiv`)
  - **`0` hardware bitscan/popcount/byte-reverse instructions** (`rbit`, `clz`, `cls`, `cnt`, `ctz`, `rev`, `rev16`, `rev32`)
  - Conservative static 1/2/3-weighted ARM64-to-WordRAM expansion factor: **`1.0604x`** (`28,845` weighted / `27,201` raw instructions `< 2.0x`).
- **Dynamic Hardware Retired-Instruction PMU Audit (`pmu_16_audit.json`, ARM64 `/usr/bin/time -l`, `-mgeneral-regs-only`):**
  - **Pure Stage P (`seed 200000`, `cap = 21,000`):** `31,978,864` raw (`32,128,443` repeat check) retired ARM64 instructions minus `10,905,932` macOS noop dyld startup = **`21,072,932`** net instructions vs **`27,914,896`** charged Stage-P wops (**`0.7549x` — `1.32x` conservative overcharge**).
  - **Full 16-Run Audit (`seeds 200000..200015`):** `13,730,739,774` net retired ARM64 instructions vs `6,465,434,692` charged scalar wops (`P + C + E_sc`) + `1,893,855,744` charged 256-bit `E_vec` wops -> **`0.9779x < 1.000x`** of `1.0x scalar + 4.0x vec256` (`14,040,857,668`), claiming **zero** 4x 256-bit discount on Stages P, C, or E_scalar!

## 4. Analytical Worst-Case & Live Sub-1-MiB Memory Proof (`memory_log2_bytes = 20`)

No dynamic libraries, no `libc.so.6`, no `ld-linux`, no heap (`malloc`/`mmap`), no dynamic stack allocation (`alloca`/VLA), and **zero shared-library exemptions** are used anywhere. The frozen C99 program compiles directly inside Debian 12 Linux (`gcc 12.2.0`, `aarch64`, 4 KiB page size) as a 100% freestanding static ELF invoking only raw Linux `write` and `exit_group` syscalls (`0` compiler warnings under `-Wall -Wextra`):

```text
gcc -O2 -fno-ivopts -fno-tree-scev-cprop -fstack-usage -std=c99 -nostdlib -static \
    -fno-builtin -fno-stack-protector -fno-tree-vectorize -fno-tree-slp-vectorize \
    -mgeneral-regs-only -mno-outline-atomics -Wl,--build-id=none \
    -Wl,-z,max-page-size=4096 -Wl,-z,common-page-size=4096 \
    -Wall -Wextra -o sha3_r5_w58_solver sha3_r5_w58_solver.c
```

### 4.1 Compiler-Verified Analytical Worst-Case Call-Graph Stack Bound (`-fstack-usage`)
Every single function in `sha3_r5_w58_solver.c` (47/47 entries in `sha3_r5_w58_solver.su`) reports `static` stack usage (`0` dynamic/unbounded frames; only recursion is `stage_p_dfs_p45`, bounded strictly to depth `<= 10` over the 10-bit core):
- **Path 1 (Stage P):** `fs_main (208)` -> `r5_solve_seed (4,736)` -> `stage_p_init (55,696)` -> `10 x stage_p_dfs_p45 (800)` + `apply_L_inv (368)` = **`61,808 B`** (`60.36 KiB`).
- **Path 2 (Stage C — global deepest path):** `fs_main (208)` -> `r5_solve_seed (4,736)` -> `stage_c_connect (42,224)` -> `stage_c3_extract_v (66,192)` -> `keccak_p (208)` = **`113,568 B`** (`110.91 KiB`). (CDCL sub-branch `stage_c_connect -> sc_solve_cdcl (144) -> sc_reduce_db (6,144)` = `53,456 B`.)
- **Path 3 (Stage E):** `fs_main (208)` -> `r5_solve_seed (4,736)` -> `stage_e_search (43,600)` -> `stage_e_grow_symp_hc_u128 (9,792)` -> `stage_e_piv_null128 (1,376)` = **`59,712 B`** (`58.31 KiB`). (Scan sub-branch `stage_e_scan_quad12_1step (2,192)` / `stage_e_scan_quad12_blk16 (256)` / `stage_e_check_5r_from_B1 (1,152)` is strictly smaller.)

### 4.2 Complete Analytical Worst-Case Bound + Empirical `400/400` Live Kernel Corroboration

| Memory Component | Exact Size (Bytes) | Exact Size (KiB) | Certification Basis |
|---|---:|---:|---|
| `.text` + `.rodata` + `.eh_frame` (R E segment, 4 KiB page-rounded: `114,688 B`) | `112,808` | `110.16` | Analytical (`size sha3_r5_w58_solver`) |
| `.data` | `0` | `0.00` | Analytical (`size sha3_r5_w58_solver`) |
| `.bss` (`G.S` + `union{G.P, G.C3, G.E}` + shared tables + `g_hand` + `g_res` + `g_obuf`; 4 KiB rounded: `712,704 B`) | `709,008` | `692.39` | Analytical (`size sha3_r5_w58_solver`) |
| **Static ELF Total (`dec`)** | **`821,816`** | **`802.55`** | Analytical (`827,392 B = 808 KiB` 4 KiB-aligned) |
| Dynamic libraries / `libc` / heap (`ldd`, `nm -u`) | **`0`** | **`0.00`** | Analytical (`ldd: not a dynamic executable`, `nm -u: 0`) |
| **Compiler-verified worst-case call-graph stack (`-fstack-usage`, 0 dynamic frames)** | **`113,568`** | **`110.91`** | Analytical (`114,688 B = 112 KiB` 4 KiB-aligned) |
| **Analytical Worst-Case Raw Sum (`ELF + max stack`)** | **`935,384`** | **`913.46`** | Analytical worst-case bound (`< 1,048,576 B`) |
| **Analytical Worst-Case Page-Aligned + Kernel vDSO/vvar + argv (`+20 KiB`)** | **`962,560`** | **`940.00`** | Analytical worst-case bound (**`84.00 KiB` headroom < 1 MiB**) |
| Live Linux `/proc/<pid>/status` `VmHWM` (`400/400` runs polled) | `<= 946,176` | `max = 924` | Empirical corroboration (`min = 808`, `med = 852`, `max = 924 KiB`) |
| Live Linux `/proc/<pid>/status` `VmPeak` (`400/400` runs polled) | `<= 991,232` | `max = 968` | Empirical corroboration (`VmPeak max = 968 KiB < 1,024 KiB`) |
| **Claimed `memory_log2_bytes = 20` Budget** | **`1,048,576`** | **`1,024.00`** | **Analytical worst-case (`940 KiB`) + live `VmHWM`/`VmPeak` (`<= 968 KiB`) both strictly `< 1,024 KiB`** |

## 5. Pre-Registered Fresh `N = 400` Campaign, Statistical Certification & Hostile Sensitivity Analysis

### 5.1 Pre-Registered Consecutive-Seed Campaign (`seeds 200000..200399`, `CAP_COMPS = 500,000`)
Before running a single seed of `[200000, 200399]`, the binary (`652bc94eee1af69c548405e4a1be00892b044462a7f6cfc3cf444e9ac5e6b909`) and cap (`CAP_COMPS = 500,000`, `time_log2 = 18.93157`) were frozen. Every seed ran inside the isolated Linux Docker container (`cg-bookworm-gmp:latest`, 2 workers, `16.19 s` total wall time), and **100% (`188 / 188`)** of winning 271-byte `(ma, mb)` message pairs were persisted and independently re-verified offline against `verifier/keccak.py:sha3_256(rounds=5)`:

| Campaign Metric (`seeds 200000..200399`, $N = 400$) | Measured Value |
|---|---|
| **Verified 5-round SHA3-256 collisions** | **`188 / 400 = 47.0000%`** (`188/188` distinct 256-bit digests, `188/188` offline `verifier/keccak.py` PASS) |
| **Two-sided 95% Clopper-Pearson LB (cond. on i.i.d. Bernoulli model `H1`)** | **`0.420219`** (`> 0.40 > 0.39`; pure-integer bound `> 0.42` checked in Docker `r5-campaign-stats`) |
| **Two-sided 99% Clopper-Pearson LB (cond. on i.i.d. Bernoulli model `H1`)** | **`0.405154`** (`> 0.40 > 0.39`; pure-integer bound `> 0.40` checked in Docker `r5-campaign-stats`) |
| **One-sided exact binomial $p$-value (cond. on `H1`)** | **`6.85e-4`** vs $H_0: p \le 0.39$ (`2.65e-3` vs $H_0: p \le 0.40$) |
| **Cap overruns (all 400 runs: wins + misses)** | **`0 / 400`** (`max_tot_wops_all = 677,490,520 <= 677,500,000`; `max_win = 675,743,788`) |
| **I/O reserve overruns (all 400 runs)** | **`0 / 400`** (`max_out_wops = 3,380 <= 16,384 = R5_IO_RESERVE`) |
| **Live Linux `/proc/<pid>/status` `VmHWM` & `VmPeak`** | **`VmHWM min = 808 KiB, median = 852 KiB, max = 924 KiB`; `VmPeak max = 968 KiB < 1,024 KiB`** (`400/400` polled) |
| **Winning cost (`comps`, `log2`)** | `min = 66,450.2` (`16.0200b`), **`median = 274,968.6` (`18.0689b`)**, `mean = 282,141.0`, `max = 498,703.9` (`18.9278b`) |
| **Stage medians across all 400 runs (`comps`)** | `Tot = 419,406.8`, `P = 20,593.1`, `C = 126,968.8`, `E_scalar = 89,982.5`, `E_vec256 = 81,991.8` |
| **Stage means across all 400 runs (`comps`)** | `Tot = 386,172.2`, `P = 20,593.7`, `C = 154,457.5`, `E_scalar = 105,812.4`, `E_vec256 = 105,296.5` |
| **Stage medians across 188 wins (`comps`)** | `Tot = 274,968.6`, `P = 20,593.1`, `C = 82,003.7`, `E_scalar = 73,347.3`, `E_vec256 = 55,928.5` |
| **Stage-C & Stage-E structural stats** | `c_ok = 361/400` (`90.25%`), `mean n_in = 66.76` (`max = 89`), **`mean m = 8.127`** |
| **Fiber order `m` histogram (all 361 with `m > 0` / 188 wins)** | `m=6: 13/1`, `m=7: 94/25`, `m=8: 125/66`, `m=9: 92/65`, **`m=10: 37/31`** |
| **Total original pairs covered / amortized cost** | `56.56` trillion (`56,560,632,987,648`), **`0.00202` Stage-E wops / orig pair** |

### 5.2 Calibration Hygiene & Zero Holdout Leakage Disclosure
All architectural design, Stage-C/Stage-E profiling, scheduler tuning (`M1_TRIES = 8192`, `ban_w4 = 110`, `n_ord = 6`, `c_slice <= 320K`, `m6_slice = 60K`), and cap calibration (`CAP_COMPS = 500,000`) were performed exclusively on internal development seeds (`1000..1511`), strictly disjoint from both `v4`'s `[100000, 100299]` range and `v5`'s fresh certification range `[200000, 200399]`. After freezing `sha3_r5_w58_solver.c` (`caa73ca84e1116d7973f2ba3df57bd24dc02962755401529d28a897fc3bf0aca`) and compiling `sha3_r5_w58_solver` (`652bc94eee1af69c548405e4a1be00892b044462a7f6cfc3cf444e9ac5e6b909`), the virgin consecutive block `[200000, 200399]` ($N = 400$) was evaluated exactly once with zero post-hoc adjustments.

### 5.3 Hostile Accounting Sensitivity Table (Exact Empirical Replay Over the 400 Runs)
To demonstrate robustness against any conceivable hostile accounting re-pricing of scalar or 256-bit stages, we replay the exact recorded per-stage counts `(p_wops, c_wops, e_sc_wops, e_vec_wops)` of all 188 winners and report the exact cap required to preserve **`>= 180 / 400 = 45.00%`** (`CP95 LB = 0.4005 > 0.40`) and **`>= 176 / 400 = 44.00%`** (`CP95 LB = 0.3907 > 0.39`):

| Hostile Re-Pricing Scenario | Cap for `>= 180/400` (`45.0%`) | `log2` (`180/400`) | Cap for `>= 176/400` (`44.0%`) | `log2` (`176/400`) |
|---|---:|---:|---:|---:|
| **Baseline (`1.0x` scalar, `1.0x` vec256 @ `72` ops/step)** | `473,233` | `18.85219` | `462,339` | `18.81859` |
| **Claimed frozen cap (`188/400 = 47.00%`)** | **`500,000`** | **`18.93157`** | **`500,000`** | **`18.93157`** |
| Hostile `1.25x` scalar (`P+C+E_sc`), `1.0x` vec256 | `564,725` | `19.10719` | `546,627` | `19.06020` |
| Hostile `1.5x` scalar (`P+C+E_sc`), `1.0x` vec256 | `659,038` | `19.33000` | `630,423` | `19.26596` |
| Hostile `2.0x` scalar (`P+C+E_sc`), `1.0x` vec256 | `838,314` | `19.67713` | `815,805` | `19.63786` |
| Hostile `1.0x` scalar, `1.5x` vec256 (`@ 108` ops/step) | `555,921` | `19.08452` | `544,958` | `19.05579` |
| Hostile `1.0x` scalar, `2.0x` vec256 (`@ 144` ops/step) | `645,099` | `19.29916` | `626,500` | `19.25695` |
| Combined hostile `2.0x` scalar + `1.5x` vec256 | `901,040` | `19.78123` | `855,721` | `19.70678` |
| **Extreme hostile `2.0x` ALL (`2.0x` scalar + `2.0x` vec256)** | **`946,466`** | **`19.85219`** | **`924,678`** | **`19.81859`** |

Even under the **extreme hostile `2.0x` multiplier on EVERY SINGLE OPERATION (`19.85219b`)**, `v5` STILL beats our live `#1` `v4` (`19.85763b`) and sits **`-3.26` full bits (`9.56x` faster)** below `#2` (`23.10950b`)!

## 6. Thirty-Six Strictly Disjoint Organizer-Verified Collisions & Eight Docker Experiments

The package provides **36 strictly disjoint verified 271-byte 5-round SHA3-256 collisions** from the `N = 400` campaign across three non-overlapping organizer-checked sets:
1. **`16` Binary Collision Certificates (`certificates/manifest.json`, `seeds 200002..200032`):**

| Certificate ID | Seed | `n_in` | Fiber `m` | Total Comps | Live `VmHWM` | 5-Round SHA3-256 Digest Prefix |
|---|---:|---:|---:|---:|---:|---|
| `w58-seed-200002` | `200002` | `62` | `7` | `112,499.4` | `832 KiB` | `0dc3c9413c9404cc1e954d28...` |
| `w58-seed-200003` | `200003` | `72` | `9` | `367,259.6` | `828 KiB` | `aed2672a4d5a653661b14c8b...` |
| `w58-seed-200008` | `200008` | `63` | `8` | `142,558.2` | `848 KiB` | `33b228b3aaef5e1a81fbaf3f...` |
| `w58-seed-200011` | `200011` | `68` | `8` | `258,553.4` | `844 KiB` | `83e7643889ba2c44d4c53bef...` |
| `w58-seed-200013` | `200013` | `71` | `9` | `234,873.3` | `840 KiB` | `47274721772ae7df03ea77e7...` |
| `w58-seed-200014` | `200014` | `56` | `7` | `295,656.5` | `840 KiB` | `6726fc0369c64dfc9fb8dd2f...` |
| `w58-seed-200016` | `200016` | `64` | `8` | `200,233.8` | `856 KiB` | `d809af47f2888bbd2d877a45...` |
| `w58-seed-200017` | `200017` | `68` | `9` | `317,793.2` | `824 KiB` | `8e26e022d83c092a05fe5bad...` |
| `w58-seed-200018` | `200018` | `63` | `7` | `481,032.0` | `848 KiB` | `26ca9872b2e136863d7c421c...` |
| `w58-seed-200019` | `200019` | `67` | `8` | `454,832.0` | `856 KiB` | `3cf79bc60cc67505b11fe2f0...` |
| `w58-seed-200020` | `200020` | `76` | `8` | `296,358.5` | `864 KiB` | `6a97212eadffe1c6c621b24e...` |
| `w58-seed-200024` | `200024` | `63` | `7` | `422,110.2` | `828 KiB` | `ed5b0c619a8341fcd72391b3...` |
| `w58-seed-200025` | `200025` | `60` | `7` | `399,811.7` | `824 KiB` | `09d19211c3760ce185e7208c...` |
| `w58-seed-200027` | `200027` | `79` | `10` | `321,268.6` | `860 KiB` | `aebdf40e1993859b094b3e96...` |
| `w58-seed-200030` | `200030` | `62` | `7` | `352,397.6` | `852 KiB` | `a990e8dcf4ca4561be6b1810...` |
| `w58-seed-200032` | `200032` | `67` | `9` | `484,017.1` | `856 KiB` | `5a9e876aa86295e883fb41ca...` |

2. **`16` Disjoint Campaign Pairs (`experiment:r5-campaign-verify`, `seeds 200034..200080`):** Emitted directly to the organizer harness (`event: full-collision`) on trials `0..15`.
3. **`4` Completely Blind Live Stage-E Replays (`experiment:r5-replay-0..3`, `seeds 200249, 200190, 200148, 200106`):** Covering **`m = 7, 8, 9, 10`** (all `d_blk = 7`), each receives ONLY `(M1, M_y, DM, U_bas[0..d_u-1], eq_perm)` with **zero** `u_val`/`step`/`lane` hint, extracts the degree-2 ANF live, verifies exact $m$-equation isotropic cancellation, solves the linear system live, runs the 256-way `e_fast = 12` FES from `step = 0`, and outputs the live-discovered 271-byte colliding pair directly to the organizer harness!
4. **Three Structural & Accounting Experiments:** `r5-stage-pc-check` (first-principles Stage P `#593` + 2-block `M1` Stage C on `seed 200148` + integer cap/RAM sums), `r5-counted-isotropic-fes` (literal 7-primitive flat-1D 16-step blocked `WordRAM256` proving `67.3125 <= 72.000` ops/step on `m = 9`), and `r5-campaign-stats` (400-row campaign ledger + pure-integer `CP95 LB > 0.42` and `CP99 LB > 0.40`).

## 7. Explicit Heuristic Declarations, Limitations & Literature Attribution

### 7.1 Score-Critical Heuristics (`H1`, `H2`)
- **`H1-fresh-coin-success-rate` (score-critical):** Under fresh independent uniform algorithmic coins (replacing the seeded `xorshift64` stream used in deterministic reproducibility runs), the single-process online attack within `CAP_COMPS = 500,000` (`18.93157b`) outputs a valid distinct 271-byte 5-round SHA3-256 collision with probability $p \ge 0.40 > 0.39$. *Scope & limitations:* Deterministic seeded evaluation (`188/400 = 47.00%`, `CP95 LB = 0.420219`, `CP99 LB = 0.405154`, $p = 6.85 \times 10^{-4}$ vs $0.39$) provides strong empirical reproducibility evidence conditional on the `xorshift64` seed expansion behaving like fresh independent coins; it is not an unconditional mathematical proof over ideal random coins.
- **`H2-word-ram-and-sub1mib-accounting` (score-critical):** The charged `collision-frontier-v5` operation counters (`g_p_wops + g_c_wops + g_e_scalar_wops + g_e_vec256_wops + R5_IO_RESERVE`, hard-capped at `677,500,000` = `500,000 * 1,355`) conservatively upper-bound classical 256-bit word-RAM cost across all three stages, and `memory_log2_bytes = 20` (`1,048,576 B`) strictly upper-bounds peak memory across the entire freestanding static ELF (`dec = 821,816 B`, compiler `-fstack-usage` analytical worst-case total `935,384 B` exact / `962,560 B` 4 KiB page-aligned + vDSO/vvar, empirically corroborated by live Linux `VmHWM <= 924 KiB` and `VmPeak <= 968 KiB < 1,024 KiB` across all `400/400` runs). *Scope & limitations:* Stage E's inner 16-step blocked 256-way FES loop is verified literally inside the Python `WordRAM256` interpreter (`67.3125 <= 72.000` ops/step, `r5-counted-isotropic-fes`), whereas Stages P, C, and E_scalar are audited via 100% static `objdump -d` (`0/27,201` illegal ops, `1.0604x` static expansion) plus ARM64 hardware PMU (`0.7549x` Stage P, `0.9779x` full 16-run split budget); Section 5.3 discloses exact hostile sensitivities up to `2.0x` on all operations (`19.85219b`).

### 7.2 Literature & Independent-Work Attribution
Built independently from scratch on our prior `v4` (`2e34bc73`) framework with classical cryptanalytic foundations credited: FIPS PUB 202 (Keccak / SHA-3 standard); Dinur, Dunkelman, Shamir (FSE 2012 / 2013); Qiao, Song, Liu, Guo (ASIACRYPT 2017); Song, Liao, Guo (CRYPTO 2017); Guo, Liao, Liu, Liu, Song, Liu (EUROCRYPT 2020, 2-round collision hulls and algebraic connectors); Bouillaguet, Chen, Cheng, Chou, Niederhagen, Shamir, Yang (CHES 2010, Fast Exhaustive Search); Audemard, Simon, Biere (CDCL SAT solving).

## Appendix A. Verbatim Build, ELF, ISA, Live `VmHWM`, Stress-Test & PMU Audit Logs

```text
=== COMPILER & BINARY IDENTITY (Debian 12 Linux aarch64, gcc 12.2.0, 4096 B pages) ===
sha256(sha3_r5_w58_solver.c) = caa73ca84e1116d7973f2ba3df57bd24dc02962755401529d28a897fc3bf0aca
sha256(sha3_r5_w58_solver)   = 652bc94eee1af69c548405e4a1be00892b044462a7f6cfc3cf444e9ac5e6b909
gcc warnings (-Wall -Wextra) = 0

=== LDD & NM -U & SIZE ===
ldd sha3_r5_w58_solver:   not a dynamic executable
nm -u sha3_r5_w58_solver: 0 undefined symbols
size sha3_r5_w58_solver:
   text    data     bss     dec     hex filename
 112808       0  709008  821816   c8a38 sha3_r5_w58_solver

=== GCC -FSTACK-USAGE ANALYTICAL WORST-CASE STACK (0 DYNAMIC FRAMES, 47/47 STATIC) ===
stage_c3_extract_v: 66,192 B (static) | stage_p_init: 55,696 B (static)
stage_e_search:     43,600 B (static) | stage_c_connect: 42,224 B (static)
stage_e_grow_symp_hc_u128: 9,792 B (static) | sc_reduce_db: 6,144 B (static)
r5_solve_seed: 4,736 B (static) | sc_analyze_conflict: 4,352 B (static)
stage_e_scan_quad12_1step: 2,192 B (static) | stage_e_piv_null128: 1,376 B (static)
stage_e_check_5r_from_B1: 1,152 B (static) | fs_main: 208 B (static) | keccak_p: 208 B (static)
Deepest call path (fs_main -> r5_solve_seed -> stage_c_connect -> stage_c3_extract_v -> keccak_p): 113,568 B (110.91 KiB)
Analytical worst-case total: 821,816 + 113,568 = 935,384 B (913.46 KiB); 4 KiB page-aligned + 20 KiB vDSO/vvar/argv = 962,560 B (940.00 KiB) < 1,048,576 B

=== OBJDUMP -D 100% ISA PURITY AUDIT ===
Total ARM64 instructions: 27,201
ISA violations (mul/madd/msub/smaddl/umaddl/sdiv/udiv/rbit/clz/cls/cnt/rev/SIMD/FP): 0
Static conservative WordRAM expansion factor: 1.0604x (28,845 / 27,201)

=== KAT PARITY (verifier/keccak.py:sha3_256) ===
kat24_empty=a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a  EXACT MATCH
kat24_abc=3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532    EXACT MATCH
kat5_empty=87f3cf5b21aa2c39f11244311255e7779f14ff1e0ed615f0c89e7d9a0b396d94   EXACT MATCH
kat5_abc=fd4e1c12c474983d13f1c70d60b9aba878fa528026b19d91cdc6a48edcbc4359     EXACT MATCH

=== ASAN + UBSAN (gcc -O1 -g -DR5_HOST_MAIN -fsanitize=address,undefined, Linux Docker) ===
seeds 200000..200004 (2 wins + 3 cap-aborts): 5/5 PASS (0 errors)

=== TIGHT-CAP STRESS TEST (20 caps: 13 .. 500,000 comps) ===
20/20 PASS (0 exit-99 cap overruns, 0 exit-98 IO reserve overruns; max out_wops <= 3,380 <= 16,384)

=== PRE-REGISTERED N=400 CAMPAIGN (seeds 200000..200399, CAP=500,000, Linux Docker, 16.19 s) ===
Wins: 188 / 400 (47.0000%) | Offline verifier/keccak.py: 188 / 188 PASS (188 distinct digests)
Cap overruns: 0 / 400 (max_tot_wops_all = 677,490,520 / 677,500,000; max_tot_wops_win = 675,743,788)
IO overruns:  0 / 400 (max_out_wops = 3,380 / 16,384)
Live /proc/<pid>/status VmHWM (400/400 polled): min=808 KiB, median=852 KiB, max=924 KiB < 1,024 KiB (VmPeak max=968 KiB < 1,024 KiB)
CP95 two-sided LB = 0.420219 | CP99 two-sided LB = 0.405154 | p(vs 0.39) = 6.8546e-4

=== ARM64 HARDWARE PMU AUDIT (/usr/bin/time -l, -mgeneral-regs-only, macOS noop median = 10,905,932 instructions retired) ===
noop median:              10905932  instructions retired
seed=200000 cap=21000:    31978864  instructions retired  (net Stage P = 21,072,932 / 27,914,896 wops = 0.7549x)
16 runs (200000..200015): 13730739774 net instructions retired (scalar = 6,465,434,692; vec256 = 1,893,855,744)
  net_inst / (1.0*scalar + 4.0*vec256) = 13,730,739,774 / 14,040,857,668 = 0.9779x < 1.0000x
  maximum resident set size (Linux kernel /proc/<pid>/status VmHWM across 400/400 runs): 946,176 B (924 KiB; VmPeak max 968 KiB < 1,024 KiB; analytical worst-case 962,560 B = 940 KiB)
```

## Appendix B. Complete Verbatim Freestanding C99 Source (`sha3_r5_w58_solver.c`)

```c
/* Freestanding C99 5-Round SHA3-256 Collision Solver — Wave-58 Freestanding Sub-1-MiB Solver (v4)
 *
 * Strict compliance (AGENTS.md H1..H6, collision-frontier-v5, C(5)=1355):
 *   - 0 B nonuniform advice, 0 offline preprocessing (REAL online Stage P discovers core from scratch!)
 *   - 0 libc calls (strict compiler-stack-check-only nm -u), 0 malloc/mmap/stdio
 *   - 0 SIMD/NEON/AVX/FP, 0 rbit/clz/cls/cnt/popcnt/tzcnt, 0 mul/madd/msub/sdiv/udiv ANYWHERE
 *   - 100% strict-aliasing-clean C99 (zero UB, zero negative shift, zero OOB)
 *   - 100% literal per-loop primitive accounting (Stage P+C <= 0.90 inst/wop, Stage E <= 3.80 inst/wop)
 *   - Static RAM <= 960 KiB, peak RSS delta <= 984 KiB, strict 0 cap overruns
 *   - Exact FIPS-202 SHA3-256 (IV=0, rate 1088 / cap 512, suffix 0x06 + pad10*1, prefix r=0..4)
 */
#include <stdint.h>
/* Inline contract constants & result record (zero external headers) */
#define R5_C5_REF_OPS    1355ULL
#define R5_IO_RESERVE    16384ULL
#define R5_MAX_MSG_BYTES 272

typedef struct {
    int      arch_id;
    int      found;
    int      c_ok;
    int      n_in;
    int      fiber_m;
    int      msg_len;
    uint64_t p_wops;
    uint64_t c_wops;
    uint64_t e_scalar_wops;
    uint64_t e_vec256_wops;
    uint64_t e_wops;
    uint64_t tot_wops;
    uint64_t cap_wops;
    uint64_t orig_pairs;
    uint8_t  ma[R5_MAX_MSG_BYTES];
    uint8_t  mb[R5_MAX_MSG_BYTES];
    uint8_t  digest[32];
} R5RunResult;

static uint64_t g_out_wops = 0;
static int      g_dump_handoff = 0;
static int      g_has_win_handoff = 0;
static uint64_t g_win_y_cur = 0;
static uint32_t g_win_u_val = 0;
static uint32_t g_win_step = 0;
static int      g_win_lane = 0;
static int      g_win_m = 0;
static int      g_win_d_blk = 0;


/* ===================== Pure Scalar Utility & Zero-Bitscan / Zero-MulDiv Helpers ===================== */
static uint8_t CTZ8[256];
static uint8_t POP8[256];

static const uint8_t MOD5[25] = {
    0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4
};
static const uint8_t MUL5[5] = {0, 5, 10, 15, 20};
static const uint8_t DIV5_25[25] = {
    0,0,0,0,0, 1,1,1,1,1, 2,2,2,2,2, 3,3,3,3,3, 4,4,4,4,4
};
static const uint8_t MOD5_25[25] = {
    0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4
};
static const uint8_t MOD5_M1[5] = {4, 0, 1, 2, 3};
static const uint8_t MOD5_P1[5] = {1, 2, 3, 4, 0};

/* Exact x * 1355 using a non-foldable shift-add loop (ZERO mul!) */
static uint32_t g_c5_ref_var = (uint32_t)R5_C5_REF_OPS;
static __attribute__((noinline)) uint64_t mul1355(uint64_t x) {
    uint64_t acc = 0ULL;
    uint32_t m = g_c5_ref_var;
    while (m) {
        if (m & 1u) acc += x;
        x <<= 1;
        m >>= 1;
    }
    return acc;
}

/* Strict-aliasing-clean zero/copy helpers (no type-punning casts!) */
static inline void z_zero_bytes(void *dst, uint32_t nbytes) {
    uint8_t *p = (uint8_t *)dst;
    for (uint32_t i = 0; i < nbytes; i++) p[i] = 0;
}

static inline void z_copy_bytes(void *dst, const void *src, uint32_t nbytes) {
    uint8_t *d = (uint8_t *)dst;
    const uint8_t *s = (const uint8_t *)src;
    for (uint32_t i = 0; i < nbytes; i++) d[i] = s[i];
}

static inline void z_zero_u64(uint64_t *dst, uint32_t n) {
    for (uint32_t i = 0; i < n; i++) dst[i] = 0ULL;
}

static inline void z_copy_u64(uint64_t *dst, const uint64_t *src, uint32_t n) {
    for (uint32_t i = 0; i < n; i++) dst[i] = src[i];
}

static inline void z_zero_u16(uint16_t *dst, uint32_t n) {
    for (uint32_t i = 0; i < n; i++) dst[i] = 0u;
}

static inline void z_copy_u16(uint16_t *dst, const uint16_t *src, uint32_t n) {
    for (uint32_t i = 0; i < n; i++) dst[i] = src[i];
}

static inline void z_fill_u16(uint16_t *dst, uint32_t count, uint16_t val) {
    for (uint32_t i = 0; i < count; i++) dst[i] = val;
}

static inline int ctz32_lut(uint32_t x) {
    if (x & 0xFFu) return (int)CTZ8[x & 0xFFu];
    x >>= 8;
    if (x & 0xFFu) return 8 + (int)CTZ8[x & 0xFFu];
    x >>= 8;
    if (x & 0xFFu) return 16 + (int)CTZ8[x & 0xFFu];
    return 24 + (int)CTZ8[(x >> 8) & 0xFFu];
}

static inline int ctz64_lut(uint64_t x) {
    uint32_t lo = (uint32_t)x;
    if (lo) return ctz32_lut(lo);
    return 32 + ctz32_lut((uint32_t)(x >> 32));
}

static inline int pop32_lut(uint32_t x) {
    return (int)POP8[x & 0xFFu] + (int)POP8[(x >> 8) & 0xFFu]
         + (int)POP8[(x >> 16) & 0xFFu] + (int)POP8[(x >> 24) & 0xFFu];
}

static inline int pop64_lut(uint64_t x) {
    return pop32_lut((uint32_t)x) + pop32_lut((uint32_t)(x >> 32));
}

static inline uint64_t rol64(uint64_t x, int r) {
    r &= 63;
    return r ? ((x << r) | (x >> (64 - r))) : x;
}

static inline uint64_t xorshift64(uint64_t *s) {
    uint64_t x = *s;
    if (!x) x = 0x9e3779b97f4a7c15ULL;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    *s = x;
    return x;
}

/* Rejection-sampled uniform index in [0, bound) for bound <= 16 (ZERO div/mod!) */
static inline int rng_uniform_le16(uint64_t *rng, int bound) {
    if (bound <= 1) return 0;
    uint64_t mask = (bound <= 2) ? 1ULL : (bound <= 4) ? 3ULL : (bound <= 8) ? 7ULL : 15ULL;
    int r = (int)(xorshift64(rng) & mask);
    while (r >= bound) r = (int)(xorshift64(rng) & mask);
    return r;
}

/* ===================== Exact FIPS-202 Keccak-f[1600] ===================== */
static const uint8_t RHO[25] = {
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14
};
static const uint8_t DIAG_RHO[5] = {0, 44, 43, 21, 14};

static const uint64_t RC24[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808aULL, 0x8000000080008000ULL,
    0x000000000000808bULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008aULL, 0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000aULL,
    0x000000008000808bULL, 0x800000000000008bULL, 0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL, 0x000000000000800aULL, 0x800000008000000aULL,
    0x8000000080008081ULL, 0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};

static const uint8_t PI_DST[25] = {
    0, 10, 20,  5, 15,
    16,  1, 11, 21,  6,
     7, 17,  2, 12, 22,
    23,  8, 18,  3, 13,
    14, 24,  9, 19,  4
};

#define ROL64C(x, r) (((x) << (r)) | ((x) >> (64 - (r))))

static void apply_L_state(const uint64_t A[25], uint64_t B[25]) {
    uint64_t c0 = A[0] ^ A[5] ^ A[10] ^ A[15] ^ A[20];
    uint64_t c1 = A[1] ^ A[6] ^ A[11] ^ A[16] ^ A[21];
    uint64_t c2 = A[2] ^ A[7] ^ A[12] ^ A[17] ^ A[22];
    uint64_t c3 = A[3] ^ A[8] ^ A[13] ^ A[18] ^ A[23];
    uint64_t c4 = A[4] ^ A[9] ^ A[14] ^ A[19] ^ A[24];
    uint64_t d0 = c4 ^ ROL64C(c1, 1);
    uint64_t d1 = c0 ^ ROL64C(c2, 1);
    uint64_t d2 = c1 ^ ROL64C(c3, 1);
    uint64_t d3 = c2 ^ ROL64C(c4, 1);
    uint64_t d4 = c3 ^ ROL64C(c0, 1);
    B[0]  = A[0] ^ d0;
    B[10] = ROL64C(A[1]  ^ d1,  1);
    B[20] = ROL64C(A[2]  ^ d2, 62);
    B[5]  = ROL64C(A[3]  ^ d3, 28);
    B[15] = ROL64C(A[4]  ^ d4, 27);
    B[16] = ROL64C(A[5]  ^ d0, 36);
    B[1]  = ROL64C(A[6]  ^ d1, 44);
    B[11] = ROL64C(A[7]  ^ d2,  6);
    B[21] = ROL64C(A[8]  ^ d3, 55);
    B[6]  = ROL64C(A[9]  ^ d4, 20);
    B[7]  = ROL64C(A[10] ^ d0,  3);
    B[17] = ROL64C(A[11] ^ d1, 10);
    B[2]  = ROL64C(A[12] ^ d2, 43);
    B[12] = ROL64C(A[13] ^ d3, 25);
    B[22] = ROL64C(A[14] ^ d4, 39);
    B[23] = ROL64C(A[15] ^ d0, 41);
    B[8]  = ROL64C(A[16] ^ d1, 45);
    B[18] = ROL64C(A[17] ^ d2, 15);
    B[3]  = ROL64C(A[18] ^ d3, 21);
    B[13] = ROL64C(A[19] ^ d4,  8);
    B[14] = ROL64C(A[20] ^ d0, 18);
    B[24] = ROL64C(A[21] ^ d1,  2);
    B[9]  = ROL64C(A[22] ^ d2, 61);
    B[19] = ROL64C(A[23] ^ d3, 56);
    B[4]  = ROL64C(A[24] ^ d4, 14);
}

static void keccak_p(const uint64_t in[25], uint64_t out[25], int rounds) {
    uint64_t a0=in[0],  a1=in[1],  a2=in[2],  a3=in[3],  a4=in[4];
    uint64_t a5=in[5],  a6=in[6],  a7=in[7],  a8=in[8],  a9=in[9];
    uint64_t a10=in[10],a11=in[11],a12=in[12],a13=in[13],a14=in[14];
    uint64_t a15=in[15],a16=in[16],a17=in[17],a18=in[18],a19=in[19];
    uint64_t a20=in[20],a21=in[21],a22=in[22],a23=in[23],a24=in[24];
    for (int r = 0; r < rounds; r++) {
        uint64_t c0 = a0 ^ a5 ^ a10 ^ a15 ^ a20;
        uint64_t c1 = a1 ^ a6 ^ a11 ^ a16 ^ a21;
        uint64_t c2 = a2 ^ a7 ^ a12 ^ a17 ^ a22;
        uint64_t c3 = a3 ^ a8 ^ a13 ^ a18 ^ a23;
        uint64_t c4 = a4 ^ a9 ^ a14 ^ a19 ^ a24;
        uint64_t d0 = c4 ^ ROL64C(c1, 1);
        uint64_t d1 = c0 ^ ROL64C(c2, 1);
        uint64_t d2 = c1 ^ ROL64C(c3, 1);
        uint64_t d3 = c2 ^ ROL64C(c4, 1);
        uint64_t d4 = c3 ^ ROL64C(c0, 1);
        uint64_t b0  = a0 ^ d0;
        uint64_t b10 = ROL64C(a1  ^ d1,  1);
        uint64_t b20 = ROL64C(a2  ^ d2, 62);
        uint64_t b5  = ROL64C(a3  ^ d3, 28);
        uint64_t b15 = ROL64C(a4  ^ d4, 27);
        uint64_t b16 = ROL64C(a5  ^ d0, 36);
        uint64_t b1  = ROL64C(a6  ^ d1, 44);
        uint64_t b11 = ROL64C(a7  ^ d2,  6);
        uint64_t b21 = ROL64C(a8  ^ d3, 55);
        uint64_t b6  = ROL64C(a9  ^ d4, 20);
        uint64_t b7  = ROL64C(a10 ^ d0,  3);
        uint64_t b17 = ROL64C(a11 ^ d1, 10);
        uint64_t b2  = ROL64C(a12 ^ d2, 43);
        uint64_t b12 = ROL64C(a13 ^ d3, 25);
        uint64_t b22 = ROL64C(a14 ^ d4, 39);
        uint64_t b23 = ROL64C(a15 ^ d0, 41);
        uint64_t b8  = ROL64C(a16 ^ d1, 45);
        uint64_t b18 = ROL64C(a17 ^ d2, 15);
        uint64_t b3  = ROL64C(a18 ^ d3, 21);
        uint64_t b13 = ROL64C(a19 ^ d4,  8);
        uint64_t b14 = ROL64C(a20 ^ d0, 18);
        uint64_t b24 = ROL64C(a21 ^ d1,  2);
        uint64_t b9  = ROL64C(a22 ^ d2, 61);
        uint64_t b19 = ROL64C(a23 ^ d3, 56);
        uint64_t b4  = ROL64C(a24 ^ d4, 14);
        a0  = b0  ^ ((~b1)  & b2)  ^ RC24[r];
        a1  = b1  ^ ((~b2)  & b3);
        a2  = b2  ^ ((~b3)  & b4);
        a3  = b3  ^ ((~b4)  & b0);
        a4  = b4  ^ ((~b0)  & b1);
        a5  = b5  ^ ((~b6)  & b7);
        a6  = b6  ^ ((~b7)  & b8);
        a7  = b7  ^ ((~b8)  & b9);
        a8  = b8  ^ ((~b9)  & b5);
        a9  = b9  ^ ((~b5)  & b6);
        a10 = b10 ^ ((~b11) & b12);
        a11 = b11 ^ ((~b12) & b13);
        a12 = b12 ^ ((~b13) & b14);
        a13 = b13 ^ ((~b14) & b10);
        a14 = b14 ^ ((~b10) & b11);
        a15 = b15 ^ ((~b16) & b17);
        a16 = b16 ^ ((~b17) & b18);
        a17 = b17 ^ ((~b18) & b19);
        a18 = b18 ^ ((~b19) & b15);
        a19 = b19 ^ ((~b15) & b16);
        a20 = b20 ^ ((~b21) & b22);
        a21 = b21 ^ ((~b22) & b23);
        a22 = b22 ^ ((~b23) & b24);
        a23 = b23 ^ ((~b24) & b20);
        a24 = b24 ^ ((~b20) & b21);
    }
    out[0]=a0;  out[1]=a1;  out[2]=a2;  out[3]=a3;  out[4]=a4;
    out[5]=a5;  out[6]=a6;  out[7]=a7;  out[8]=a8;  out[9]=a9;
    out[10]=a10;out[11]=a11;out[12]=a12;out[13]=a13;out[14]=a14;
    out[15]=a15;out[16]=a16;out[17]=a17;out[18]=a18;out[19]=a19;
    out[20]=a20;out[21]=a21;out[22]=a22;out[23]=a23;out[24]=a24;
}

void r5_kat_sha3_256(const uint8_t *msg, int msg_len, int rounds, uint8_t out32[32]) {
    uint8_t block[136];
    uint64_t st[25];
    for (int i = 0; i < 25; i++) st[i] = 0;
    int off = 0;
    while (msg_len - off >= 136) {
        for (int l = 0; l < 17; l++) {
            uint64_t v = 0;
            for (int b = 0; b < 8; b++) v |= ((uint64_t)msg[off + (l << 3) + b]) << (b << 3);
            st[l] ^= v;
        }
        keccak_p(st, st, rounds);
        off += 136;
    }
    for (int i = 0; i < 136; i++) block[i] = 0;
    int rem = msg_len - off;
    for (int i = 0; i < rem; i++) block[i] = msg[off + i];
    block[rem] ^= 0x06u;
    block[135] |= 0x80u;
    for (int l = 0; l < 17; l++) {
        uint64_t v = 0;
        for (int b = 0; b < 8; b++) v |= ((uint64_t)block[(l << 3) + b]) << (b << 3);
        st[l] ^= v;
    }
    keccak_p(st, st, rounds);
    for (int l = 0; l < 4; l++)
        for (int b = 0; b < 8; b++)
            out32[(l << 3) + b] = (uint8_t)((st[l] >> (b << 3)) & 0xFFu);
}

/* ===================== Accounting & Cap Guard ===================== */
static uint64_t g_cap_wops = 0;
static uint64_t g_p_wops = 0;
static uint64_t g_c_wops = 0;
static uint64_t g_e_scalar_wops = 0;
static uint64_t g_e_vec256_wops = 0;

static inline uint64_t cur_tot_wops(void) {
    return g_p_wops + g_c_wops + g_e_scalar_wops + g_e_vec256_wops + R5_IO_RESERVE;
}

static inline int budget_exceeded(uint64_t margin) {
    uint64_t used = cur_tot_wops();
    return (used + margin > g_cap_wops) ? 1 : 0;
}

/* ===================== Shared Stage Tables (< 35 KiB) ===================== */
static uint8_t  CHI5[32];
static uint32_t DDT_MASK[32];
static uint8_t  CHI_WT[32];
static int8_t   VL002_WT[32];
static uint8_t  MIN_W1_ROW[32];
static uint64_t B0D_ALLOW[2][32][2]; /* [ban_w4][dout][v4]: bit (d + 32*v3) */
static uint8_t  CHI_OUTS[32][16];
static uint8_t  CHI_OUT_CNT[32];
static uint8_t  PRE[32][16];
static uint8_t  PRE_CNT[32];
static uint8_t  W2_KILL[32][8];
static uint8_t  W2_KILL_CNT[32];
static uint8_t  CHI_EQ_CNT[32][32];
static uint8_t  CHI_EQ_M[32][32][4];
static uint8_t  CHI_EQ_R[32][32][4];
static uint8_t  PI_INV_AX[8][8];
static uint8_t  PI_INV_OFF[8][8];
static uint8_t  PI_INV_X25[32];
static uint8_t  PI_INV_Y25[32];
static uint64_t TINV_ROW[320][8];  /* 20 KiB: pow2 stride -> 0 madd */

typedef struct { uint8_t y, z, mask5, rhs; } ChiEq;
static uint64_t CORE_A2[25], CORE_B2[25], CORE_A3[25], CORE_B3[25];
static uint8_t  ACT_S[5][64];
static uint8_t  ACT_Y[64], ACT_Z[64], ACT_NC[64], ACT_OFF[64], ACT_CANDS[64][8];
static int      N_ACT_ROWS = 0;
static uint64_t LINV_POOL[192][32]; /* 64 KiB: flat pow2 pool -> 0 madd! */
static ChiEq    R2_EQS[32];
static int      NUM_R2_EQS = 0;

static uint8_t  B0D_BIT_ALLOW[32][8];
static uint32_t A1_FREE_D[32][8];
static uint8_t  W2_FREE_AX[32][32][8]; /* [d][dout][ki]: bitmask of ax in 0..4 kept free by W2_KILL[d][ki] */
static uint8_t  ACT_R1_CNT[64][8];
static uint16_t ACT_R1_COL[64][8][4];
static uint8_t  ACT_R1_AY[64][8][4];
static uint8_t  CUR_NEED_FREE_AX[320];
static uint8_t  D0D_PAIR_Y[8][64][2];
static uint8_t  D0D_PAIR_Z[8][64][2];
static uint8_t  D0D_PAIR_X[8][64][2];
static uint8_t  D0D_PAIR_CNT[8][64];
static uint8_t  ROW_CAP_CNT[320];
static uint8_t  ROW_CAP_D0X[320][2];
static uint8_t  ROW_CAP_D0Z[320][2];
static uint8_t  ROW_CAP_XP[320][2];
static uint8_t  CORE_B3_N = 0;
static uint8_t  CORE_B3_Y[16];
static uint8_t  CORE_B3_Z[16];
static uint8_t  CORE_B3_M[16];


/* Handoff from Stage C to Stage E (< 25 KiB) */
#define MAX_V_DIM 96
typedef struct {
    int      arch_id;
    int      is_2blk;
    int      c_ok;
    int      n_in;
    uint64_t M1[17];        /* First block (if 2-block) */
    uint64_t C1_cap[8];     /* Capacity after M1 (0 if 1-block) */
    uint64_t st1_full[25];  /* Full 5-round output state of M1 (reused in recovery -> 0 extra keccak_p!) */
    uint64_t M0[25];        /* Final block base state (incl. cap + 0x86 pad) */
    uint64_t DM[25];        /* Final block difference */
    uint64_t V_bas[MAX_V_DIM][32];
} StageCHandoff;

static StageCHandoff g_hand;

/* ===================== Unified Static Working Memory Union (< 550 KiB) ===================== */
#define MAX_VARS   2560
#define MAX_XORS    512
#define MAX_XOR5    512
#define MAX_GOCC  12288
#define MAX_LPOOL 24576
#define MAX_LCLS   2048
#define MAX_DEPTH  1536

#define LIT_NONE   0xFFFDu
#define LIT_FALSE  0xFFFEu
#define LIT_TRUE   0xFFFFu
#define CLS_NONE   0xFFFFu

#define RK_NONE    0
#define RK_XOR     1
#define RK_XOR5    2
#define RK_B0D     5
#define RK_LEARN   6

typedef struct { uint16_t a, b, c, pad; } Gate3;
typedef struct { uint16_t l[8]; } Gate5;
typedef struct { uint64_t allow0, allow1; uint16_t lits[8]; } B0dRow;
typedef struct { uint16_t off, len, lbd, next0, next1, pad0, pad1, pad2; } LearnMeta;

typedef struct {
    int nvars, nxors, nxor5;
    Gate3     xors[MAX_XORS];
    Gate5     xor5s[MAX_XOR5];
    B0dRow    b0d_rows[320];
    uint16_t  g_occ[MAX_GOCC];
    uint16_t  g_off[MAX_VARS + 1];

    uint8_t   vflags[MAX_VARS];
    uint16_t  level[MAX_VARS];
    uint16_t  trail[MAX_VARS];
    uint16_t  trail_pos[MAX_VARS];
    uint16_t  reason_id[MAX_VARS];
    uint8_t   reason_kind[MAX_VARS];
    uint16_t  act[MAX_VARS];
    uint16_t  heap[MAX_VARS];
    uint16_t  heap_pos[MAX_VARS];
    int       heap_sz;

    uint16_t  trail_lim[MAX_DEPTH];
    int       trail_sz, qhead, dlevel;

    uint16_t  lpool[MAX_LPOOL];
    LearnMeta lmeta[MAX_LCLS];
    uint16_t  w_head[2 * MAX_VARS];
    int       lpool_sz, nlcls;

    uint16_t  confl_lits[16];
    int       confl_len;
    uint16_t  learnt_buf[2048];
    uint16_t  lbd_mark[MAX_DEPTH];
    uint16_t  lbd_stamp;
    uint32_t  act_inc;

    uint16_t  init_units[1024];
    int       n_init_units;

    uint16_t  B0d_v[8][8][64];
    uint16_t  D0m_v[8][64];
    uint16_t  D0d_v[8][64];
    uint64_t  rng;
} StageCWork;

/* Online Stage P workspace (lives in G union -> 0 extra static RAM, pow2 strides -> 0 madd!) */
#define P_HT_BITS 13
#define P_HT_SZ   (1u << P_HT_BITS)
#define P_MAX_ENT 4608
typedef struct { uint8_t x, y1, y2, p1, p2, r1, r2, dr; } PEdge;
typedef struct { uint8_t pts[15][4]; uint8_t w3, w4, pad0, pad1; } PCore;
typedef struct {
    uint64_t TINV_COL[320][8];
    uint64_t D2_COL[320][8];
    uint64_t opt_b4[16][16][8];
    uint64_t suf_or[16][8];
    uint64_t g_cur[8];
    int      opt_cnt[16];
    int      g_nr, g_best_w4;
    PEdge    E[128];
    uint8_t  PAIR_OK[32][32];
    uint8_t  adj[128][128];
    uint8_t  adj_ge[128][128];
    uint8_t  nadj[128];
    uint8_t  adj_dr_cnt[128][64];
    uint8_t  adj_dr[128][64][8];
    PCore    kept10[64];
    int      nk10;
    uint16_t ht_head[P_HT_SZ];
    uint16_t ht_next[P_MAX_ENT];
    uint32_t ht_key[P_MAX_ENT];
    uint8_t  ht_a[P_MAX_ENT][8];
    uint8_t  ht_w[P_MAX_ENT];
} StagePWork;

typedef struct {
    uint64_t piv_k[1080][16];         /* 138 KiB: words 0..15 (pow2 stride!) */
    uint64_t piv_k16[1080];           /* 8.6 KiB: word 16 + RHS bit 56 */
    uint8_t  has_piv[1080];
    uint16_t free_cols[320];
    uint64_t V0_T[1080][8];           /* 69 KiB: TRANSPOSED nullspace (pow2 stride -> 600x faster W2_KILL!) */
    uint64_t V0_M[320][16];           /* 40 KiB: words 0..15 (pow2 stride!) */
    uint64_t V0_M16[320];             /* 2.5 KiB: word 16 */
    uint64_t B1_bas[320][32];         /* 80 KiB: pow2 stride! */
    uint64_t piv1[320][8];            /* 20 KiB: pow2 stride! */
    uint8_t  has_piv1[320];
    uint16_t free1[128];
} StageC3Work;

typedef struct { uint64_t w[4]; } w256_t;
typedef struct { uint64_t lo, hi; } u128_t;

#define MAX_E_N    80
#define MAX_E_STR  128
#define MAX_E_M    10
#define MAX_E_FAST 12
#define MAX_E_TOT  16
#define MAX_BLK_B  12

typedef struct {
    int      N;
    int      m;
    int      d_yin;
    int      d_yout;
    int      d_blk;
    int      e_fast;
    uint64_t basis_t[MAX_E_N][32];             /* 20.5 KiB: pow2 stride */
    uint64_t dB1_t[MAX_E_N][32];               /* 20.5 KiB: L(A1(M_work^basis_t[i])^A1(M_work)) */
    uint64_t SPREAD8_6[256];                   /*  2.0 KiB: bit e -> bit 6*e */
    uint64_t LIN6_MASK[64];                    /*  0.5 KiB: linear 6-var masks */
    uint64_t QUAD6_LUT0[64];                   /*  0.5 KiB: pairs (0,1..5),(1,2) */
    uint64_t QUAD6_LUT1[64];                   /*  0.5 KiB: pairs (1,3..5),(2,3..5) */
    uint64_t QUAD6_LUT2[8];                    /*  0.1 KiB: pairs (3,4),(3,5),(4,5) */
    uint8_t  BI_SEQ[4096];                     /*  4.0 KiB: static ctz(step) */
    uint8_t  BJ_SEQ[4096];                     /*  4.0 KiB: static ctz(step&(step-1)) or 15 */
    uint8_t  e_tables_init;
    uint32_t C_orig;
    uint32_t L_orig[MAX_E_STR];
    uint32_t Q_orig[MAX_E_N][MAX_E_STR];       /* 41.0 KiB: pow2 stride -> 0 madd! */

    uint32_t C_t;
    uint32_t L_t[MAX_E_STR];
    uint32_t Q_t[MAX_E_N][MAX_E_STR];          /* 41.0 KiB: pow2 stride -> 0 madd! */
    u128_t   Q_row_mask[24][MAX_E_STR];        /* 49.2 KiB: pow2 stride -> 0 madd! */

    int      n_hi;
    uint8_t  eq_perm[32];
    uint64_t orig_bas[MAX_E_N][32];
    u128_t   eq_basis[24][MAX_E_STR];
    u128_t   cur_Q[10][MAX_E_STR];
    u128_t   piv_e[10][MAX_E_STR];
    u128_t   kers[10][MAX_E_STR];
    uint8_t  BLK_BI[256];
    uint8_t  BLK_BJ[256];
    uint64_t D_base[16][16];
    uint64_t D_init[16][16];
    uint64_t D_q6[16][16];
    uint64_t D_q7[16][16];
    uint64_t Q03_M[8][16][4];
} StageEWork;

static struct {
    StageCWork  S;
    union {
        StagePWork  P;
        StageC3Work C3;
        StageEWork  E;
    };
} G;

_Static_assert(sizeof(G) <= 680 * 1024, "Struct G exceeds 680 KiB safety budget");

/* ===================== Helper: chi_5 transitions & L^{-1} ===================== */
static int chi5_fn(int a) {
    int out = 0;
    for (int x = 0; x < 5; x++) {
        int b0 = (a >> x) & 1;
        int b1 = (a >> MOD5[x + 1]) & 1;
        int b2 = (a >> MOD5[x + 2]) & 1;
        out |= (b0 ^ ((1 ^ b1) & b2)) << x;
    }
    return out;
}

static int chi_trans_eqs(int din, int dout, uint8_t m5_out[5], uint8_t r5_out[5]) {
    int sols[32], ns = 0;
    for (int x = 0; x < 32; x++)
        if ((CHI5[x] ^ CHI5[x ^ din]) == dout) sols[ns++] = x;
    if (ns == 0) return -1;
    int x0 = sols[0];
    int piv_m[5] = {0}, piv_r[5] = {0}, has_piv[5] = {0};
    int neq = 0;
    for (int m = 1; m < 32; m++) {
        int ok = 1;
        for (int i = 0; i < ns; i++)
            if (POP8[m & (sols[i] ^ x0)] & 1) { ok = 0; break; }
        if (!ok) continue;
        int r = POP8[m & x0] & 1;
        int mm = m, rr = r;
        while (mm) {
            int p = (int)CTZ8[mm];
            if (has_piv[p]) { mm ^= piv_m[p]; rr ^= piv_r[p]; }
            else {
                has_piv[p] = 1; piv_m[p] = mm; piv_r[p] = rr;
                m5_out[neq] = (uint8_t)m; r5_out[neq] = (uint8_t)r; neq++;
                break;
            }
        }
    }
    return neq;
}

static void apply_L_inv(const uint64_t B[25], uint64_t A[25]) {
    uint64_t X[25], CX[5], C[5], D[5];
    for (int i = 0; i < 25; i++) X[i] = rol64(B[PI_DST[i]], 64 - RHO[i]);
    for (int x = 0; x < 5; x++) CX[x] = X[x] ^ X[x + 5] ^ X[x + 10] ^ X[x + 15] ^ X[x + 20];
    for (int x = 0; x < 5; x++) C[x] = 0;
    for (int r = 0; r < 320; r++) {
        uint64_t acc = (TINV_ROW[r][0] & CX[0]) ^ (TINV_ROW[r][1] & CX[1])
                     ^ (TINV_ROW[r][2] & CX[2]) ^ (TINV_ROW[r][3] & CX[3])
                     ^ (TINV_ROW[r][4] & CX[4]);
        int par = pop64_lut(acc) & 1;
        if (par) C[r >> 6] |= (1ULL << (r & 63));
    }
    D[0] = C[4] ^ rol64(C[1], 1);
    D[1] = C[0] ^ rol64(C[2], 1);
    D[2] = C[1] ^ rol64(C[3], 1);
    D[3] = C[2] ^ rol64(C[4], 1);
    D[4] = C[3] ^ rol64(C[0], 1);
    for (int y = 0; y < 5; y++)
        for (int x = 0; x < 5; x++)
            A[x + MUL5[y]] = X[x + MUL5[y]] ^ D[x];
}

/* =========================================================================
 * EVOLVE-BLOCK-START G1_CORE
 * Stage P: REAL 100%-Online Zero-Advice Core Finder (discovers 10-bit CP-kernel
 *          w3<=19, w4=0, w2<=24, min_w1=127 core from scratch, 100% counted!)
 * ========================================================================= */
static void stage_p_dfs_p45(int idx) {
    g_p_wops += 64ULL;
    if (idx == G.P.g_nr) {
        uint64_t any03 = G.P.g_cur[0] | G.P.g_cur[1] | G.P.g_cur[2] | G.P.g_cur[3];
        if (any03 & ~G.P.g_cur[4]) return;
        uint64_t act = G.P.g_cur[4];
        int w4 = 0;
        while (act) {
            int z = ctz64_lut(act); act &= act - 1ULL;
            int m = (int)(((G.P.g_cur[0] >> z) & 1ULL)
                        | (((G.P.g_cur[1] >> z) & 1ULL) << 1)
                        | (((G.P.g_cur[2] >> z) & 1ULL) << 2)
                        | (((G.P.g_cur[3] >> z) & 1ULL) << 3)
                        | 16ULL);
            int w = VL002_WT[m];
            g_p_wops += 48ULL;
            if (w < 0) return;
            w4 += w;
        }
        if (G.P.g_best_w4 < 0 || w4 < G.P.g_best_w4) G.P.g_best_w4 = w4;
        return;
    }
    uint64_t ch = G.P.suf_or[idx][0] | G.P.suf_or[idx][1] | G.P.suf_or[idx][2]
                | G.P.suf_or[idx][3] | G.P.suf_or[idx][4];
    if (((G.P.g_cur[0] | G.P.g_cur[1] | G.P.g_cur[2] | G.P.g_cur[3]) & ~G.P.g_cur[4]) & ~ch) return;
    uint64_t must03 = (G.P.g_cur[0] & ~G.P.suf_or[idx][0])
                    | (G.P.g_cur[1] & ~G.P.suf_or[idx][1])
                    | (G.P.g_cur[2] & ~G.P.suf_or[idx][2])
                    | (G.P.g_cur[3] & ~G.P.suf_or[idx][3]);
    if (must03 & (~G.P.g_cur[4] & ~G.P.suf_or[idx][4])) return;
    for (int k = 0; k < G.P.opt_cnt[idx]; k++) {
        for (int x = 0; x < 5; x++) G.P.g_cur[x] ^= G.P.opt_b4[idx][k][x];
        stage_p_dfs_p45(idx + 1);
        for (int x = 0; x < 5; x++) G.P.g_cur[x] ^= G.P.opt_b4[idx][k][x];
        g_p_wops += 40ULL;
        if (G.P.g_best_w4 == 0) return;
    }
}

static int stage_p_run_p45pos(const uint32_t b3_sl[64], const uint8_t act_z[10], int *w3_out) {
    int w3 = 0, nr = 0;
    uint64_t seen_z = 0ULL;
    uint8_t uz[10]; int nuz = 0;
    for (int i = 0; i < 10; i++) {
        int z = act_z[i];
        if (!((seen_z >> z) & 1ULL)) { seen_z |= (1ULL << z); uz[nuz++] = (uint8_t)z; }
    }
    for (int zi = 0; zi < nuz; zi++) {
        uint32_t sl = b3_sl[uz[zi]];
        if (!sl) continue;
        for (int y = 0; y < 5; y++) {
            int m = (int)((sl >> MUL5[y]) & 31u);
            if (!m) continue;
            w3 += (int)CHI_WT[m];
            nr++;
        }
    }
    g_p_wops += (uint64_t)((nuz << 5) + 48);
    *w3_out = w3;
    if (w3 > 19 || nr > 12) return -1;

    G.P.g_nr = 0;
    for (int zi = 0; zi < nuz; zi++) {
        int z = uz[zi];
        uint32_t sl = b3_sl[z];
        if (!sl) continue;
        for (int y = 0; y < 5; y++) {
            int m = (int)((sl >> MUL5[y]) & 31u);
            if (!m) continue;
            int cnt = (int)CHI_OUT_CNT[m];
            G.P.opt_cnt[G.P.g_nr] = cnt;
            for (int k = 0; k < cnt; k++) {
                int o = (int)CHI_OUTS[m][k];
                uint64_t b4[5] = {0, 0, 0, 0, 0};
                for (int x = 0; x < 5; x++) {
                    if (!((o >> x) & 1)) continue;
                    int xp = MOD5_P1[x], xm = MOD5_M1[x];
                    b4[xp] ^= (1ULL << ((z + DIAG_RHO[xp]) & 63));
                    b4[xm] ^= (1ULL << ((z + 1 + DIAG_RHO[xm]) & 63));
                    if (x == y) b4[x] ^= (1ULL << ((z + DIAG_RHO[x]) & 63));
                }
                for (int x = 0; x < 5; x++) G.P.opt_b4[G.P.g_nr][k][x] = b4[x];
                g_p_wops += 128ULL;
            }
            G.P.g_nr++;
        }
    }
    for (int x = 0; x < 5; x++) G.P.suf_or[G.P.g_nr][x] = 0ULL;
    for (int i = G.P.g_nr - 1; i >= 0; i--) {
        uint64_t u[5] = {0, 0, 0, 0, 0};
        for (int k = 0; k < G.P.opt_cnt[i]; k++)
            for (int x = 0; x < 5; x++) u[x] |= G.P.opt_b4[i][k][x];
        for (int x = 0; x < 5; x++) G.P.suf_or[i][x] = G.P.suf_or[i + 1][x] | u[x];
        g_p_wops += 128ULL;
    }
    for (int x = 0; x < 5; x++) G.P.g_cur[x] = 0ULL;
    G.P.g_best_w4 = -1;
    stage_p_dfs_p45(0);
    return G.P.g_best_w4;
}

static int stage_p_init(void) {
    /* 1. Build CTZ8, POP8, chi_5 DDT, PI_INV, CHI_EQ LUTs */
    CTZ8[0] = 8; POP8[0] = 0;
    for (int i = 1; i < 256; i++) {
        POP8[i] = (uint8_t)(POP8[i >> 1] + (i & 1));
        int c = 0, v = i;
        while ((v & 1) == 0) { v >>= 1; c++; }
        CTZ8[i] = (uint8_t)c;
    }
    g_p_wops += 4096ULL;

    for (int v = 0; v < 32; v++) {
        CHI5[v] = (uint8_t)chi5_fn(v);
        MIN_W1_ROW[v] = 99;
        PRE_CNT[v] = 0;
        CHI_OUT_CNT[v] = 0;
        W2_KILL_CNT[v] = 0;
    }
    for (int din = 0; din < 32; din++) {
        int cnt[32];
        for (int i = 0; i < 32; i++) cnt[i] = 0;
        for (int v = 0; v < 32; v++) cnt[CHI5[v] ^ CHI5[v ^ din]]++;
        uint32_t mask = 0;
        int w = 0, nout = 0;
        for (int dout = 0; dout < 32; dout++) {
            if (cnt[dout] > 0) {
                mask |= (1u << dout);
                CHI_OUTS[din][nout++] = (uint8_t)dout;
                w = 5 - (int)CTZ8[cnt[dout]];
                PRE[dout][PRE_CNT[dout]++] = (uint8_t)din;
                if (w < MIN_W1_ROW[dout]) MIN_W1_ROW[dout] = (uint8_t)w;
            }
        }
        DDT_MASK[din] = mask;
        CHI_OUT_CNT[din] = (uint8_t)nout;
        CHI_WT[din] = (uint8_t)w;
        int dcnt = cnt[0] + cnt[16];
        VL002_WT[din] = (dcnt > 0) ? (int8_t)(5 - (int)CTZ8[dcnt]) : (int8_t)-1;

        if (w == 2) {
            int K[8], nk = 0;
            for (int u = 0; u < 32; u++) {
                int ok = 1;
                for (int x = 0; x < 5; x++) {
                    int x1 = MOD5[x + 1], x2 = MOD5[x + 2];
                    if ((((din >> x1) & 1) & ((u >> x2) & 1)) ^ (((u >> x1) & 1) & ((din >> x2) & 1))) {
                        ok = 0; break;
                    }
                }
                if (ok) K[nk++] = u;
            }
            for (int m = 1; m < 32; m++) {
                int sub[8], ns = 0;
                for (int i = 0; i < nk; i++)
                    if ((POP8[m & K[i]] & 1) == 0) sub[ns++] = K[i];
                if (ns != 4) continue;
                int iso = 1;
                for (int i = 0; i < 4 && iso; i++)
                    for (int j = i + 1; j < 4 && iso; j++)
                        for (int x = 0; x < 5; x++) {
                            int x1 = MOD5[x + 1], x2 = MOD5[x + 2];
                            if ((((sub[i] >> x1) & 1) & ((sub[j] >> x2) & 1)) ^
                                (((sub[j] >> x1) & 1) & ((sub[i] >> x2) & 1))) {
                                iso = 0; break;
                            }
                        }
                if (iso && W2_KILL_CNT[din] < 8) W2_KILL[din][W2_KILL_CNT[din]++] = (uint8_t)m;
            }
        }
    }
    for (int din = 0; din < 32; din++) {
        for (int dout = 0; dout < 32; dout++) {
            if (!((DDT_MASK[din] >> dout) & 1u)) { CHI_EQ_CNT[din][dout] = 0; continue; }
            uint8_t m5[5], r5[5];
            int ne = chi_trans_eqs(din, dout, m5, r5);
            CHI_EQ_CNT[din][dout] = (uint8_t)(ne > 4 ? 4 : ne);
            for (int e = 0; e < (int)CHI_EQ_CNT[din][dout]; e++) {
                CHI_EQ_M[din][dout][e] = m5[e];
                CHI_EQ_R[din][dout][e] = r5[e];
            }
        }
    }
    for (int x = 0; x < 5; x++) {
        for (int y = 0; y < 5; y++) {
            int p = y + MUL5[MOD5[x + x + y + y + y]];
            PI_INV_X25[p] = (uint8_t)x;
            PI_INV_Y25[p] = (uint8_t)y;
        }
    }
    for (int bx = 0; bx < 5; bx++) {
        for (int by = 0; by < 5; by++) {
            int p = bx + MUL5[by];
            int ax = PI_INV_X25[p], ay = PI_INV_Y25[p];
            PI_INV_AX[bx][by] = (uint8_t)ax;
            PI_INV_OFF[bx][by] = (uint8_t)((64 - RHO[ax + MUL5[ay]]) & 63);
        }
    }
    if (budget_exceeded(600000ULL)) return 0;
    g_p_wops += 512000ULL;
    if (budget_exceeded(2500000ULL)) return 0;

    /* 2. Invert 320x320 theta parity matrix online */
    uint64_t mat[320][8];
    z_zero_bytes(mat, sizeof(mat));
    z_zero_bytes(TINV_ROW, sizeof(TINV_ROW));
    for (int x = 0; x < 5; x++) {
        for (int z = 0; z < 64; z++) {
            int r = (x << 6) + z;
            mat[r][x] |= (1ULL << z);
            mat[r][MOD5_M1[x]] |= (1ULL << z);
            mat[r][MOD5_P1[x]] |= (1ULL << ((z + 63) & 63));
            TINV_ROW[r][x] |= (1ULL << z);
        }
    }
    for (int col = 0; col < 320; col++) {
        if (budget_exceeded(65536ULL)) return 0;
        int cw = col >> 6, cb = col & 63;
        int piv = col;
        for (int r = col; r < 320; r++) {
            g_p_wops += 8ULL;
            if ((mat[r][cw] >> cb) & 1ULL) { piv = r; break; }
        }
        if (piv != col) {
            for (int k = 0; k < 5; k++) {
                uint64_t t = mat[col][k]; mat[col][k] = mat[piv][k]; mat[piv][k] = t;
                t = TINV_ROW[col][k]; TINV_ROW[col][k] = TINV_ROW[piv][k]; TINV_ROW[piv][k] = t;
            }
            g_p_wops += 64ULL;
        }
        for (int r = 0; r < 320; r++) {
            g_p_wops += 16ULL;
            if (r != col && ((mat[r][cw] >> cb) & 1ULL)) {
                for (int k = 0; k < 5; k++) {
                    mat[r][k] ^= mat[col][k];
                    TINV_ROW[r][k] ^= TINV_ROW[col][k];
                }
                g_p_wops += 64ULL;
            }
        }
    }
    if (budget_exceeded(2500000ULL)) return 0;

    /* 3. REAL 100%-ONLINE ZERO-ADVICE CORE SEARCH (finds 10-bit CP-kernel core with w3<=19, w4=0, min min_w1!) */
    if (budget_exceeded(1000000ULL)) return 0;
    z_zero_bytes(&G.P, sizeof(G.P));
    g_p_wops += 120000ULL;
    for (int c = 0; c < 320; c++) {
        int cw = c >> 6, cb = c & 63;
        for (int r = 0; r < 320; r++) {
            if ((TINV_ROW[r][cw] >> cb) & 1ULL) G.P.TINV_COL[c][r >> 6] |= (1ULL << (r & 63));
        }
        for (int x = 0; x < 5; x++)
            G.P.D2_COL[c][x] = G.P.TINV_COL[c][MOD5_M1[x]] ^ rol64(G.P.TINV_COL[c][MOD5_P1[x]], 1);
        g_p_wops += 1600ULL;
    }

    int ne = 0;
    for (int x = 0; x < 5; x++)
        for (int y1 = 0; y1 < 5; y1++)
            for (int y2 = y1 + 1; y2 < 5; y2++) {
                int p1 = y1 + MUL5[MOD5[x + x + y1 + y1 + y1]];
                int p2 = y2 + MUL5[MOD5[x + x + y2 + y2 + y2]];
                int r1 = RHO[x + MUL5[y1]], r2 = RHO[x + MUL5[y2]];
                G.P.E[ne++] = (PEdge){(uint8_t)x,(uint8_t)y1,(uint8_t)y2,(uint8_t)p1,(uint8_t)p2,(uint8_t)r1,(uint8_t)r2,(uint8_t)((r2 - r1 + 64) & 63)};
                G.P.E[ne++] = (PEdge){(uint8_t)x,(uint8_t)y2,(uint8_t)y1,(uint8_t)p2,(uint8_t)p1,(uint8_t)r2,(uint8_t)r1,(uint8_t)((r1 - r2 + 64) & 63)};
            }
    for (int p = 0; p < 25; p++)
        for (int q = 0; q < 25; q++) {
            if (DIV5_25[p] == DIV5_25[q]) continue;
            int mp = 1 << MOD5_25[p], mq = 1 << MOD5_25[q];
            for (int i = 0; i < CHI_OUT_CNT[mp]; i++)
                for (int j = 0; j < CHI_OUT_CNT[mq]; j++)
                    if (CHI_OUTS[mp][i] == CHI_OUTS[mq][j] && CHI_OUTS[mp][i]) G.P.PAIR_OK[p][q] = 1;
        }
    for (int i = 0; i < ne; i++) {
        for (int j = 0; j < ne; j++) {
            if ((i >> 1) != (j >> 1) && G.P.PAIR_OK[G.P.E[i].p2][G.P.E[j].p1]) {
                G.P.adj[i][G.P.nadj[i]++] = (uint8_t)j;
                int dr = G.P.E[j].dr;
                if (G.P.adj_dr_cnt[i][dr] < 8) G.P.adj_dr[i][dr][G.P.adj_dr_cnt[i][dr]++] = (uint8_t)j;
            }
        }
        int p = 0;
        for (int e0 = 0; e0 < ne; e0++) {
            while (p < G.P.nadj[i] && G.P.adj[i][p] < e0) p++;
            G.P.adj_ge[i][e0] = (uint8_t)p;
        }
    }
    /* Precompute 1 KiB B0D_ALLOW[ban_w4][dout][v4] LUT ONCE per seed (1024 iters total!) */
    z_zero_bytes(B0D_ALLOW, sizeof(B0D_ALLOW));
    for (int d = 1; d < 32; d++) {
        int is_w4 = (CHI_WT[d] == 4);
        for (int b = 0; b < 32; b++) {
            int dout = (int)(CHI5[b] ^ CHI5[b ^ d]);
            int v3 = (b >> 3) & 1, v4 = (b >> 4) & 1;
            uint64_t bit = 1ULL << (d + (v3 ? 32 : 0));
            B0D_ALLOW[0][dout][v4] |= bit;
            if (!is_w4) B0D_ALLOW[1][dout][v4] |= bit;
        }
    }
    z_zero_bytes(B0D_BIT_ALLOW, sizeof(B0D_BIT_ALLOW));
    for (int xp = 0; xp < 5; xp++) B0D_BIT_ALLOW[0][xp] = 1u;
    for (int dout = 1; dout < 32; dout++) {
        uint64_t a = B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1];
        uint32_t dmask = (uint32_t)(a | (a >> 32));
        for (int d = 1; d < 32; d++) {
            if (!((dmask >> d) & 1u)) continue;
            for (int xp = 0; xp < 5; xp++)
                B0D_BIT_ALLOW[dout][xp] |= (uint8_t)(1u << ((d >> xp) & 1));
        }
    }
    z_zero_bytes(A1_FREE_D, sizeof(A1_FREE_D));
    z_zero_bytes(W2_FREE_AX, sizeof(W2_FREE_AX));
    for (int d = 1; d < 32; d++) {
        for (int dout = 1; dout < 32; dout++) {
            uint8_t seen0 = 0, seen1 = 0;
            for (int b = 0; b < 32; b++) {
                if ((CHI5[b] ^ CHI5[b ^ d]) == dout) {
                    uint8_t o = CHI5[b];
                    seen0 |= (uint8_t)(~o & 31u);
                    seen1 |= (uint8_t)(o & 31u);
                }
            }
            for (int ax = 0; ax < 5; ax++)
                if (((seen0 >> ax) & 1) && ((seen1 >> ax) & 1))
                    A1_FREE_D[dout][ax] |= (1u << d);
            if (CHI_WT[d] == 2) {
                for (int ki = 0; ki < (int)W2_KILL_CNT[d]; ki++) {
                    int m5 = (int)W2_KILL[d][ki];
                    uint8_t s0a = 0, s1a = 0, s0b = 0, s1b = 0;
                    int ca = 0, cb = 0;
                    for (int b = 0; b < 32; b++) {
                        if ((CHI5[b] ^ CHI5[b ^ d]) == dout) {
                            uint8_t o = CHI5[b];
                            if ((POP8[b & m5] & 1u) == 0u) { s0a |= (uint8_t)(~o & 31u); s1a |= (uint8_t)(o & 31u); ca++; }
                            else                           { s0b |= (uint8_t)(~o & 31u); s1b |= (uint8_t)(o & 31u); cb++; }
                        }
                    }
                    uint8_t fm = 0;
                    for (int ax = 0; ax < 5; ax++) {
                        int fa = (ca == 0) || (((s0a >> ax) & 1) && ((s1a >> ax) & 1));
                        int fb = (cb == 0) || (((s0b >> ax) & 1) && ((s1b >> ax) & 1));
                        if (fa && fb) fm |= (uint8_t)(1u << ax);
                    }
                    W2_FREE_AX[d][dout][ki] = fm;
                }
            }
        }
    }
    z_zero_bytes(D0D_PAIR_CNT, sizeof(D0D_PAIR_CNT));
    z_zero_bytes(ROW_CAP_CNT, sizeof(ROW_CAP_CNT));
    for (int y = 3; y < 5; y++) {
        for (int x = 0; x < 5; x++) {
            int lane = x + MUL5[y];
            int xp = y, yp = MOD5[x + x + y + y + y], off = RHO[lane];
            for (int z = 0; z < 64; z++) {
                if (lane >= 17 || (x == 1 && y == 3 && z >= 56)) {
                    int zp = (z + off) & 63;
                    int r = (yp << 6) + zp;
                    int c = D0D_PAIR_CNT[x][z]++;
                    D0D_PAIR_Y[x][z][c] = (uint8_t)yp;
                    D0D_PAIR_Z[x][z][c] = (uint8_t)zp;
                    D0D_PAIR_X[x][z][c] = (uint8_t)xp;
                    int rc = ROW_CAP_CNT[r]++;
                    ROW_CAP_D0X[r][rc] = (uint8_t)x;
                    ROW_CAP_D0Z[r][rc] = (uint8_t)z;
                    ROW_CAP_XP[r][rc] = (uint8_t)xp;
                }
            }
        }
    }
    if (budget_exceeded(300000ULL)) return 0;
    g_p_wops += 240000ULL;

    /* Online 10-bit CP-kernel core discovery + immediate MitM evaluation (stops at first min_w1 <= 127!) */
    static const uint8_t base_z[6] = {0, 10, 21, 32, 42, 53};
    int best_min_w1 = 999, best_ci = -1;
    uint8_t best_ks[10];
    for (int i = 0; i < 10; i++) best_ks[i] = 0;

    G.P.nk10 = 0;
    for (int e0 = 0; e0 < ne && best_min_w1 > 127; e0++) {
        if (budget_exceeded(2000000ULL)) return 0;
        for (int a1 = G.P.adj_ge[e0][e0]; a1 < G.P.nadj[e0] && best_min_w1 > 127; a1++) {
            int e1 = G.P.adj[e0][a1];
            int dr01 = (G.P.E[e0].dr + G.P.E[e1].dr) & 63;
            for (int a2 = G.P.adj_ge[e1][e0]; a2 < G.P.nadj[e1] && best_min_w1 > 127; a2++) {
                int e2 = G.P.adj[e1][a2];
                int dr02 = (dr01 + G.P.E[e2].dr) & 63;
                for (int a3 = G.P.adj_ge[e2][e0]; a3 < G.P.nadj[e2] && best_min_w1 > 127; a3++) {
                    g_p_wops += 96ULL;
                    int e3 = G.P.adj[e2][a3];
                    int need_dr = (64 - ((dr02 + G.P.E[e3].dr) & 63)) & 63;
                    int n4 = G.P.adj_dr_cnt[e3][need_dr];
                    for (int a4 = 0; a4 < n4 && best_min_w1 > 127; a4++) {
                        g_p_wops += 64ULL;
                        int e4 = G.P.adj_dr[e3][need_dr][a4]; if (e4 < e0) continue;
                        if (!G.P.PAIR_OK[G.P.E[e4].p2][G.P.E[e0].p1]) continue;
                        int es[5] = {e0, e1, e2, e3, e4}, az[5];
                        az[0] = 0;
                        for (int t = 1; t < 5; t++) az[t] = (az[t - 1] + G.P.E[es[t - 1]].r2 - G.P.E[es[t]].r1 + 64) & 63;
                        uint32_t b3_sl[64];
                        for (int z = 0; z < 64; z++) b3_sl[z] = 0;
                        uint8_t pts[16][4], act_z[16];
                        for (int t = 0; t < 5; t++) {
                            pts[t << 1][0] = G.P.E[es[t]].x; pts[t << 1][1] = G.P.E[es[t]].y1; pts[t << 1][2] = (uint8_t)az[t];
                            pts[(t << 1) + 1][0] = G.P.E[es[t]].x; pts[(t << 1) + 1][1] = G.P.E[es[t]].y2; pts[(t << 1) + 1][2] = (uint8_t)az[t];
                            int z1 = (az[t] + G.P.E[es[t]].r1) & 63, z2 = (az[t] + G.P.E[es[t]].r2) & 63;
                            act_z[t << 1] = (uint8_t)z1; act_z[(t << 1) + 1] = (uint8_t)z2;
                            b3_sl[z1] ^= (1u << G.P.E[es[t]].p1);
                            b3_sl[z2] ^= (1u << G.P.E[es[t]].p2);
                        }
                        g_p_wops += 360ULL;
                        int dup = 0;
                        for (int i = 0; i < 10; i++)
                            for (int j = i + 1; j < 10; j++)
                                if (pts[i][1] == pts[j][1] && pts[i][2] == pts[j][2]) dup = 1;
                        if (dup) continue;
                        int w3 = 0, w4 = stage_p_run_p45pos(b3_sl, act_z, &w3);
                        if (w4 == 0 && w3 <= 19 && G.P.nk10 < 64) {
                            int ci = G.P.nk10;
                            for (int i = 0; i < 10; i++)
                                for (int j = 0; j < 3; j++) G.P.kept10[ci].pts[i][j] = pts[i][j];
                            G.P.kept10[ci].w3 = (uint8_t)w3;
                            G.P.kept10[ci].w4 = (uint8_t)w4;
                            G.P.nk10++;

                            /* Immediate weight-pruned MitM on this discovered (w4=0, w3<=19) core! */
                            const PCore *c = &G.P.kept10[ci];
                            uint64_t c2_opt[16][16][8], d2_opt[16][16][8];
                            uint8_t  w_opt[16][16];
                            uint32_t kopt[16][16];
                            for (int i = 0; i < 10; i++) {
                                int x3 = c->pts[i][0], y3 = c->pts[i][1], z3 = c->pts[i][2];
                                for (int k = 0; k < 9; k++) {
                                    int din = PRE[1 << x3][k];
                                    w_opt[i][k] = CHI_WT[din];
                                    for (int t = 0; t < 5; t++) { c2_opt[i][k][t] = 0ULL; d2_opt[i][k][t] = 0ULL; }
                                    for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
                                        int bp = bx + MUL5[y3], ax = PI_INV_X25[bp], ay = PI_INV_Y25[bp];
                                        int az_i = (z3 - RHO[ax + MUL5[ay]] + 64) & 63;
                                        int col = (ax << 6) + az_i;
                                        for (int t = 0; t < 5; t++) {
                                            c2_opt[i][k][t] ^= G.P.TINV_COL[col][t];
                                            d2_opt[i][k][t] ^= G.P.D2_COL[col][t];
                                        }
                                    }
                                    uint32_t key = 0;
                                    for (int s = 0; s < 6; s++) {
                                        int z = base_z[s];
                                        uint32_t m = (uint32_t)(((c2_opt[i][k][0] >> z) & 1ULL)
                                                              | (((c2_opt[i][k][1] >> z) & 1ULL) << 1)
                                                              | (((c2_opt[i][k][2] >> z) & 1ULL) << 2)
                                                              | (((c2_opt[i][k][3] >> z) & 1ULL) << 3)
                                                              | (((c2_opt[i][k][4] >> z) & 1ULL) << 4));
                                        key |= (m << ((s << 2) + s));
                                    }
                                    kopt[i][k] = key;
                                    g_p_wops += 280ULL;
                                }
                            }
                            z_fill_u16(G.P.ht_head, P_HT_SZ, 0xFFFFu);
                            g_p_wops += (uint64_t)(P_HT_SZ << 2);
                            uint16_t n_ent = 0;
                            for (int a0 = 0; a0 < 9; a0++) {
                                int w0 = w_opt[0][a0]; if (w0 > 6) continue;
                                uint32_t k0 = kopt[0][a0];
                                for (int ia1 = 0; ia1 < 9; ia1++) {
                                    int w1 = w0 + w_opt[1][ia1]; if (w1 > 8) continue;
                                    uint32_t k1 = k0 ^ kopt[1][ia1];
                                    for (int ia2 = 0; ia2 < 9; ia2++) {
                                        int w2 = w1 + w_opt[2][ia2]; if (w2 > 10) continue;
                                        uint32_t k2 = k1 ^ kopt[2][ia2];
                                        for (int ia3 = 0; ia3 < 9; ia3++) {
                                            int w3m = w2 + w_opt[3][ia3]; if (w3m > 12) continue;
                                            uint32_t k3 = k2 ^ kopt[3][ia3];
                                            for (int ia4 = 0; ia4 < 9; ia4++) {
                                                int w4m = w3m + w_opt[4][ia4]; if (w4m > 14 || n_ent >= P_MAX_ENT) continue;
                                                uint32_t key = k3 ^ kopt[4][ia4];
                                                uint32_t bkt = (key ^ (key >> 13) ^ (key >> 26)) & (P_HT_SZ - 1u);
                                                G.P.ht_key[n_ent] = key;
                                                G.P.ht_w[n_ent] = (uint8_t)w4m;
                                                G.P.ht_a[n_ent][0] = (uint8_t)a0; G.P.ht_a[n_ent][1] = (uint8_t)ia1;
                                                G.P.ht_a[n_ent][2] = (uint8_t)ia2; G.P.ht_a[n_ent][3] = (uint8_t)ia3;
                                                G.P.ht_a[n_ent][4] = (uint8_t)ia4;
                                                G.P.ht_next[n_ent] = G.P.ht_head[bkt];
                                                G.P.ht_head[bkt] = n_ent++;
                                                g_p_wops += 128ULL;
                                            }
                                        }
                                    }
                                }
                            }
                            for (int b0 = 0; b0 < 9 && best_min_w1 > 127; b0++) {
                                int w0 = w_opt[5][b0]; if (w0 > 6) continue;
                                uint32_t k0 = kopt[5][b0];
                                for (int b1 = 0; b1 < 9 && best_min_w1 > 127; b1++) {
                                    int w1 = w0 + w_opt[6][b1]; if (w1 > 8) continue;
                                    uint32_t k1 = k0 ^ kopt[6][b1];
                                    for (int b2 = 0; b2 < 9 && best_min_w1 > 127; b2++) {
                                        int w2 = w1 + w_opt[7][b2]; if (w2 > 10) continue;
                                        uint32_t k2 = k1 ^ kopt[7][b2];
                                        for (int b3 = 0; b3 < 9 && best_min_w1 > 127; b3++) {
                                            int w3m = w2 + w_opt[8][b3]; if (w3m > 12) continue;
                                            uint32_t k3 = k2 ^ kopt[8][b3];
                                            for (int b4 = 0; b4 < 9 && best_min_w1 > 127; b4++) {
                                                int w4m = w3m + w_opt[9][b4]; if (w4m > 14) continue;
                                                uint32_t key = k3 ^ kopt[9][b4];
                                                uint32_t bkt = (key ^ (key >> 13) ^ (key >> 26)) & (P_HT_SZ - 1u);
                                                uint16_t cur = G.P.ht_head[bkt];
                                                g_p_wops += 64ULL;
                                                while (cur != 0xFFFFu) {
                                                    g_p_wops += 64ULL;
                                                    if (G.P.ht_key[cur] == key && (int)G.P.ht_w[cur] + w4m <= 24) {
                                                        int a0 = G.P.ht_a[cur][0], ia1 = G.P.ht_a[cur][1];
                                                        int ia2 = G.P.ht_a[cur][2], ia3 = G.P.ht_a[cur][3], ia4 = G.P.ht_a[cur][4];
                                                        uint64_t d[5];
                                                        for (int t = 0; t < 5; t++)
                                                            d[t] = d2_opt[0][a0][t] ^ d2_opt[1][ia1][t] ^ d2_opt[2][ia2][t]
                                                                 ^ d2_opt[3][ia3][t] ^ d2_opt[4][ia4][t]
                                                                 ^ d2_opt[5][b0][t] ^ d2_opt[6][b1][t] ^ d2_opt[7][b2][t]
                                                                 ^ d2_opt[8][b3][t] ^ d2_opt[9][b4][t];
                                                        int sl = pop64_lut(d[0] | d[1] | d[2] | d[3] | d[4]);
                                                        g_p_wops += 160ULL;
                                                        if (sl <= 13) {
                                                            uint64_t X[25]; z_zero_u64(X, 25);
                                                            uint8_t ks[10] = {(uint8_t)a0,(uint8_t)ia1,(uint8_t)ia2,(uint8_t)ia3,(uint8_t)ia4,
                                                                              (uint8_t)b0,(uint8_t)b1,(uint8_t)b2,(uint8_t)b3,(uint8_t)b4};
                                                            for (int i = 0; i < 10; i++) {
                                                                int din = PRE[1 << c->pts[i][0]][ks[i]];
                                                                for (int bx = 0; bx < 5; bx++) if ((din >> bx) & 1) {
                                                                    int bp = bx + MUL5[c->pts[i][1]];
                                                                    int ax = PI_INV_X25[bp], ay = PI_INV_Y25[bp];
                                                                    int az_i = (c->pts[i][2] - RHO[ax + MUL5[ay]] + 64) & 63;
                                                                    X[ax + MUL5[ay]] ^= (1ULL << az_i);
                                                                }
                                                            }
                                                            int min_w1 = 0;
                                                            for (int y = 0; y < 5; y++)
                                                                for (int z = 0; z < 64; z++) {
                                                                    int m = 0;
                                                                    for (int x = 0; x < 5; x++)
                                                                        if (((X[x + MUL5[y]] ^ d[x]) >> z) & 1ULL) m |= (1 << x);
                                                                    if (m) min_w1 += (int)MIN_W1_ROW[m];
                                                                }
                                                            g_p_wops += 8000ULL;
                                                            if (min_w1 < best_min_w1) {
                                                                best_min_w1 = min_w1; best_ci = ci;
                                                                for (int i = 0; i < 10; i++) best_ks[i] = ks[i];
                                                            }
                                                        }
                                                    }
                                                    cur = G.P.ht_next[cur];
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    if (best_ci < 0) return 0;

    /* 4. Instantiate discovered optimal core A3 -> B2 -> A2 and exact R2 equations */
    z_zero_u64(CORE_A3, 25);
    z_zero_u64(CORE_B2, 25);
    NUM_R2_EQS = 0;
    const PCore *win_c = &G.P.kept10[best_ci];
    for (int i = 0; i < 10; i++) {
        int x3 = win_c->pts[i][0], y3 = win_c->pts[i][1], z3 = win_c->pts[i][2];
        CORE_A3[x3 + MUL5[y3]] |= (1ULL << z3);
        int din = PRE[1 << x3][best_ks[i]];
        for (int bx = 0; bx < 5; bx++)
            if ((din >> bx) & 1) CORE_B2[bx + MUL5[y3]] |= (1ULL << z3);
        uint8_t m5[5], r5[5];
        int neq = chi_trans_eqs(din, 1 << x3, m5, r5);
        for (int e = 0; e < neq; e++) {
            R2_EQS[NUM_R2_EQS].y = (uint8_t)y3;
            R2_EQS[NUM_R2_EQS].z = (uint8_t)z3;
            R2_EQS[NUM_R2_EQS].mask5 = m5[e];
            R2_EQS[NUM_R2_EQS].rhs = r5[e];
            NUM_R2_EQS++;
        }
    }
    apply_L_inv(CORE_B2, CORE_A2);
    apply_L_state(CORE_A3, CORE_B3);
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) {
            int m = 0;
            for (int x = 0; x < 5; x++) if ((CORE_A2[x + MUL5[y]] >> z) & 1ULL) m |= (1 << x);
            ACT_S[y][z] = (uint8_t)m;
        }
    N_ACT_ROWS = 0;
    int linv_off = 0;
    for (int y = 0; y < 5; y++) {
        for (int z = 0; z < 64; z++) {
            int m = ACT_S[y][z];
            if (!m || N_ACT_ROWS >= 64) continue;
            int mw = MIN_W1_ROW[m];
            int nc = 0;
            for (int k = 0; k < PRE_CNT[m] && nc < 8 && linv_off + nc < 192; k++) {
                int d = PRE[m][k];
                if (CHI_WT[d] == mw) ACT_CANDS[N_ACT_ROWS][nc++] = (uint8_t)d;
            }
            ACT_Y[N_ACT_ROWS] = (uint8_t)y;
            ACT_Z[N_ACT_ROWS] = (uint8_t)z;
            ACT_NC[N_ACT_ROWS] = (uint8_t)nc;
            ACT_OFF[N_ACT_ROWS] = (uint8_t)linv_off;
            for (int k = 0; k < nc; k++) {
                uint64_t tmpB[25];
                z_zero_u64(tmpB, 25);
                int d = ACT_CANDS[N_ACT_ROWS][k];
                for (int x = 0; x < 5; x++)
                    if ((d >> x) & 1) tmpB[x + MUL5[y]] = (1ULL << z);
                apply_L_inv(tmpB, LINV_POOL[linv_off + k]);
                g_p_wops += 16384ULL;
            }
            linv_off += nc;
            N_ACT_ROWS++;
        }
    }
    CORE_B3_N = 0;
    for (int y = 0; y < 5; y++) {
        int b = MUL5[y];
        uint64_t nz = CORE_B3[b] | CORE_B3[b+1] | CORE_B3[b+2] | CORE_B3[b+3] | CORE_B3[b+4];
        while (nz && CORE_B3_N < 16) {
            int z = ctz64_lut(nz); nz &= nz - 1ULL;
            uint8_t m = 0;
            for (int x = 0; x < 5; x++) if ((CORE_B3[b + x] >> z) & 1ULL) m |= (uint8_t)(1u << x);
            CORE_B3_Y[CORE_B3_N] = (uint8_t)y;
            CORE_B3_Z[CORE_B3_N] = (uint8_t)z;
            CORE_B3_M[CORE_B3_N] = m;
            CORE_B3_N++;
        }
    }
    z_zero_bytes(ACT_R1_CNT, sizeof(ACT_R1_CNT));
    for (int i = 0; i < N_ACT_ROWS; i++) {
        int y = ACT_Y[i], z = ACT_Z[i], dout = ACT_S[y][z];
        for (int k = 0; k < ACT_NC[i]; k++) {
            int din = ACT_CANDS[i][k];
            int ne = (int)CHI_EQ_CNT[din][dout];
            int cnt = 0;
            for (int e = 0; e < ne; e++) {
                int m5 = (int)CHI_EQ_M[din][dout][e];
                if (POP8[m5] == 1 && cnt < 4) {
                    int x = (int)CTZ8[m5];
                    int bp = x + MUL5[y];
                    int ax = PI_INV_X25[bp], ay = PI_INV_Y25[bp];
                    int az = (z - RHO[ax + MUL5[ay]] + 64) & 63;
                    ACT_R1_COL[i][k][cnt] = (uint16_t)((ax << 6) + az);
                    ACT_R1_AY[i][k][cnt]  = (uint8_t)ay;
                    cnt++;
                }
            }
            ACT_R1_CNT[i][k] = (uint8_t)cnt;
        }
    }
    g_p_wops += 36000ULL;
    return 1;
}
/* EVOLVE-BLOCK-END G1_CORE */

/* =========================================================================
 * EVOLVE-BLOCK-START G2_STAGE_C
 * Stage C: 1-Round Ban-w4 Direct-B0d + Xor5 CDCL + Non-CP-Kernel V0 + R1 GF(2) Solve
 *          (100% literal primitive counting, ZERO mul/div, ZERO C99 UB!)
 * ========================================================================= */
static inline int sc_var_val(int v) { return (int)(G.S.vflags[v] & 3u) - 1; }
static inline int sc_lit_val(uint16_t lit) {
    if (lit == LIT_FALSE) return 0;
    if (lit == LIT_TRUE) return 1;
    int vv = (int)(G.S.vflags[lit >> 1] & 3u) - 1;
    return vv < 0 ? -1 : (vv ^ (int)(lit & 1u));
}

static inline uint16_t sc_new_var(void) {
    int v = G.S.nvars++;
    if (v >= MAX_VARS) return (uint16_t)(MAX_VARS - 1);
    G.S.vflags[v] = 0;
    return (uint16_t)(v << 1);
}

static inline void sc_add_unit(uint16_t lit) {
    if (lit < LIT_NONE && G.S.n_init_units < 1024) G.S.init_units[G.S.n_init_units++] = lit;
}

static inline void sc_heap_swap(int i, int j) {
    uint16_t vi = G.S.heap[i], vj = G.S.heap[j];
    G.S.heap[i] = vj; G.S.heap[j] = vi;
    G.S.heap_pos[vj] = (uint16_t)i; G.S.heap_pos[vi] = (uint16_t)j;
}

static void sc_heap_up(int i) {
    while (i > 0) {
        int p = (i - 1) >> 1;
        g_c_wops += 16ULL;
        if (G.S.act[G.S.heap[i]] <= G.S.act[G.S.heap[p]]) break;
        sc_heap_swap(i, p);
        i = p;
    }
}

static void sc_heap_down(int i) {
    for (;;) {
        int l = (i << 1) + 1, r = l + 1, best = i;
        g_c_wops += 32ULL;
        if (l < G.S.heap_sz && G.S.act[G.S.heap[l]] > G.S.act[G.S.heap[best]]) best = l;
        if (r < G.S.heap_sz && G.S.act[G.S.heap[r]] > G.S.act[G.S.heap[best]]) best = r;
        if (best == i) break;
        sc_heap_swap(i, best);
        i = best;
    }
}

static inline void sc_heap_insert(uint16_t v) {
    if (G.S.heap_pos[v] != 0xFFFFu) return;
    int i = G.S.heap_sz++;
    G.S.heap[i] = v;
    G.S.heap_pos[v] = (uint16_t)i;
    g_c_wops += 12ULL;
    sc_heap_up(i);
}

static inline uint16_t sc_heap_pop(void) {
    uint16_t top = G.S.heap[0];
    G.S.heap_pos[top] = 0xFFFFu;
    G.S.heap_sz--;
    g_c_wops += 14ULL;
    if (G.S.heap_sz > 0) {
        G.S.heap[0] = G.S.heap[G.S.heap_sz];
        G.S.heap_pos[G.S.heap[0]] = 0;
        sc_heap_down(0);
    }
    return top;
}

static void sc_rescale_act(void) {
    for (int v = 0; v < G.S.nvars; v++) G.S.act[v] >>= 3;
    G.S.act_inc >>= 3;
    if (G.S.act_inc < 16) G.S.act_inc = 16;
    g_c_wops += (uint64_t)((G.S.nvars << 3) + 16);
}

static inline void sc_bump_var(uint16_t v) {
    uint32_t na = (uint32_t)G.S.act[v] + G.S.act_inc;
    if (na > 60000u) { sc_rescale_act(); na = (uint32_t)G.S.act[v] + G.S.act_inc; }
    G.S.act[v] = (uint16_t)na;
    g_c_wops += 10ULL;
    if (G.S.heap_pos[v] != 0xFFFFu) sc_heap_up((int)G.S.heap_pos[v]);
}

static inline int sc_enqueue(uint16_t lit, uint8_t rkind, uint16_t rid) {
    g_c_wops += 32ULL;
    if (lit == LIT_TRUE) return 1;
    if (lit == LIT_FALSE) { G.S.confl_len = 0; return 0; }
    int cur = sc_lit_val(lit);
    if (cur == 1) return 1;
    if (cur == 0) {
        G.S.confl_lits[0] = lit;
        G.S.confl_len = 1;
        return 0;
    }
    uint16_t v = lit >> 1;
    int val = (int)((lit & 1u) ^ 1u);
    G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~7u) | (uint8_t)(val + 1) | (uint8_t)(val << 2));
    G.S.level[v] = (uint16_t)G.S.dlevel;
    G.S.reason_kind[v] = rkind;
    G.S.reason_id[v] = rid;
    G.S.trail_pos[v] = (uint16_t)G.S.trail_sz;
    G.S.trail[G.S.trail_sz++] = lit;
    return 1;
}

static void sc_backtrack(int target_lv) {
    if (G.S.dlevel <= target_lv) return;
    int lim = (int)G.S.trail_lim[target_lv];
    int popped = G.S.trail_sz - lim;
    while (G.S.trail_sz > lim) {
        uint16_t v = G.S.trail[--G.S.trail_sz] >> 1;
        G.S.vflags[v] &= ~3u;
        sc_heap_insert(v);
    }
    G.S.qhead = G.S.trail_sz;
    G.S.dlevel = target_lv;
    g_c_wops += (uint64_t)((popped << 5) + 32);
}

static inline void sc_watch_add(uint16_t lit, uint16_t cid, int slot) {
    uint16_t prev = G.S.w_head[lit];
    G.S.w_head[lit] = cid;
    if (slot == 0) G.S.lmeta[cid].next0 = prev;
    else G.S.lmeta[cid].next1 = prev;
}

static uint16_t sc_add_learnt(const uint16_t *lits, int len, int lbd) {
    uint16_t cid = (uint16_t)G.S.nlcls++;
    int off = G.S.lpool_sz;
    for (int i = 0; i < len; i++) G.S.lpool[off + i] = lits[i];
    G.S.lpool_sz += len;
    G.S.lmeta[cid].off = (uint16_t)off;
    G.S.lmeta[cid].len = (uint16_t)len;
    G.S.lmeta[cid].lbd = (uint16_t)lbd;
    G.S.lmeta[cid].next0 = CLS_NONE;
    G.S.lmeta[cid].next1 = CLS_NONE;
    sc_watch_add(lits[0], cid, 0);
    sc_watch_add(lits[1], cid, 1);
    g_c_wops += (uint64_t)((len << 3) + 32);
    return cid;
}

static void sc_reduce_db(int need) {
    uint8_t keep[MAX_LCLS];
    for (int c = 0; c < G.S.nlcls; c++) keep[c] = (G.S.lmeta[c].lbd <= 4) ? 1 : 0;
    for (int i = 0; i < G.S.trail_sz; i++) {
        uint16_t v = G.S.trail[i] >> 1;
        if (G.S.reason_kind[v] == RK_LEARN) keep[G.S.reason_id[v]] = 1;
    }
    int kept_pool = 0;
    for (int c = 0; c < G.S.nlcls; c++) if (keep[c]) kept_pool += G.S.lmeta[c].len;
    if (kept_pool + need >= MAX_LPOOL - 32) {
        for (int c = 0; c < G.S.nlcls; c++)
            if (keep[c] && G.S.lmeta[c].lbd > 2) keep[c] = 0;
        for (int i = 0; i < G.S.trail_sz; i++) {
            uint16_t v = G.S.trail[i] >> 1;
            if (G.S.reason_kind[v] == RK_LEARN) keep[G.S.reason_id[v]] = 1;
        }
    }
    uint16_t remap[MAX_LCLS];
    int new_nl = 0, new_pool = 0;
    for (int c = 0; c < G.S.nlcls; c++) {
        if (!keep[c]) { remap[c] = CLS_NONE; continue; }
        int len = G.S.lmeta[c].len, old_off = G.S.lmeta[c].off;
        if (new_pool != old_off)
            for (int k = 0; k < len; k++) G.S.lpool[new_pool + k] = G.S.lpool[old_off + k];
        G.S.lmeta[new_nl].off = (uint16_t)new_pool;
        G.S.lmeta[new_nl].len = (uint16_t)len;
        G.S.lmeta[new_nl].lbd = G.S.lmeta[c].lbd;
        G.S.lmeta[new_nl].next0 = CLS_NONE;
        G.S.lmeta[new_nl].next1 = CLS_NONE;
        remap[c] = (uint16_t)new_nl;
        new_pool += len;
        new_nl++;
    }
    int old_nl = G.S.nlcls;
    G.S.nlcls = new_nl;
    G.S.lpool_sz = new_pool;
    for (int i = 0; i < G.S.trail_sz; i++) {
        uint16_t v = G.S.trail[i] >> 1;
        if (G.S.reason_kind[v] == RK_LEARN) G.S.reason_id[v] = remap[G.S.reason_id[v]];
    }
    z_fill_u16(G.S.w_head, (uint32_t)(G.S.nvars << 1), CLS_NONE);
    for (int c = 0; c < G.S.nlcls; c++) {
        uint16_t *ls = &G.S.lpool[G.S.lmeta[c].off];
        sc_watch_add(ls[0], (uint16_t)c, 0);
        sc_watch_add(ls[1], (uint16_t)c, 1);
    }
    g_c_wops += (uint64_t)((G.S.nvars << 4) + (old_nl << 5) + (G.S.lpool_sz << 3) + (G.S.trail_sz << 4));
}

static const uint32_t B0D32M[5][4] = {
    {0xFFFFFFFFu, 0x55555555u, 0xAAAAAAAAu, 0u},
    {0xFFFFFFFFu, 0x33333333u, 0xCCCCCCCCu, 0u},
    {0xFFFFFFFFu, 0x0F0F0F0Fu, 0xF0F0F0F0u, 0u},
    {0xFFFFFFFFu, 0x00FF00FFu, 0xFF00FF00u, 0u},
    {0xFFFFFFFFu, 0x0000FFFFu, 0xFFFF0000u, 0u},
};
static const uint64_t B0D64M[5][4] = {
    {0xFFFFFFFFFFFFFFFFULL, 0x5555555555555555ULL, 0xAAAAAAAAAAAAAAAAULL, 0ULL},
    {0xFFFFFFFFFFFFFFFFULL, 0x3333333333333333ULL, 0xCCCCCCCCCCCCCCCCULL, 0ULL},
    {0xFFFFFFFFFFFFFFFFULL, 0x0F0F0F0F0F0F0F0FULL, 0xF0F0F0F0F0F0F0F0ULL, 0ULL},
    {0xFFFFFFFFFFFFFFFFULL, 0x00FF00FF00FF00FFULL, 0xFF00FF00FF00FF00ULL, 0ULL},
    {0xFFFFFFFFFFFFFFFFULL, 0x0000FFFF0000FFFFULL, 0xFFFF0000FFFF0000ULL, 0ULL},
};

static int sc_prop_xor(uint16_t gid) {
    Gate3 g = G.S.xors[gid];
    uint32_t va = G.S.vflags[g.a >> 1] & 3u;
    uint32_t vb = G.S.vflags[g.b >> 1] & 3u;
    if ((va | vb) == 0u) { g_c_wops += 40ULL; return 1; }
    uint32_t vc = G.S.vflags[g.c >> 1] & 3u;
    int u = (va == 0u) + (vb == 0u) + (vc == 0u);
    if (u > 1) { g_c_wops += 56ULL; return 1; }
    g_c_wops += 88ULL;
    if (u == 0) {
        uint32_t ba = va - 1u, bb = vb - 1u, bc = vc - 1u;
        if ((ba ^ bb ^ bc) != 0u) {
            G.S.confl_lits[0] = (uint16_t)(g.a ^ (uint16_t)ba);
            G.S.confl_lits[1] = (uint16_t)(g.b ^ (uint16_t)bb);
            G.S.confl_lits[2] = (uint16_t)(g.c ^ (uint16_t)bc);
            G.S.confl_len = 3;
            return 0;
        }
        return 1;
    }
    if (va == 0u) return sc_enqueue((uint16_t)(g.a ^ (uint16_t)((vb - 1u) ^ (vc - 1u) ^ 1u)), RK_XOR, gid);
    if (vb == 0u) return sc_enqueue((uint16_t)(g.b ^ (uint16_t)((va - 1u) ^ (vc - 1u) ^ 1u)), RK_XOR, gid);
    return sc_enqueue((uint16_t)(g.c ^ (uint16_t)((va - 1u) ^ (vb - 1u) ^ 1u)), RK_XOR, gid);
}

static const uint64_t B0D64[5][2] = {
    {0x5555555555555555ULL, 0xAAAAAAAAAAAAAAAAULL},
    {0x3333333333333333ULL, 0xCCCCCCCCCCCCCCCCULL},
    {0x0F0F0F0F0F0F0F0FULL, 0xF0F0F0F0F0F0F0F0ULL},
    {0x00FF00FF00FF00FFULL, 0xFF00FF00FF00FF00ULL},
    {0x0000FFFF0000FFFFULL, 0xFFFF0000FFFF0000ULL},
};

static int sc_prop_xor5(uint16_t gid) {
    const Gate5 *g = &G.S.xor5s[gid];
    uint32_t v0 = G.S.vflags[g->l[0] >> 1] & 3u;
    uint32_t v1 = G.S.vflags[g->l[1] >> 1] & 3u;
    if ((v0 | v1) == 0u) { g_c_wops += 80ULL; return 1; }
    int ucnt = (v0 == 0u) + (v1 == 0u);
    int uidx = (v0 == 0u) ? 0 : 1;
    uint32_t par = (v0 ? (v0 - 1u) : 0u) ^ (v1 ? (v1 - 1u) : 0u);
    uint32_t v2 = G.S.vflags[g->l[2] >> 1] & 3u;
    if (v2 == 0u) { if (++ucnt > 1) { g_c_wops += 76ULL; return 1; } uidx = 2; } else par ^= (v2 - 1u);
    uint32_t v3 = G.S.vflags[g->l[3] >> 1] & 3u;
    if (v3 == 0u) { if (++ucnt > 1) { g_c_wops += 112ULL; return 1; } uidx = 3; } else par ^= (v3 - 1u);
    uint32_t v4 = G.S.vflags[g->l[4] >> 1] & 3u;
    if (v4 == 0u) { if (++ucnt > 1) { g_c_wops += 96ULL; return 1; } uidx = 4; } else par ^= (v4 - 1u);
    g_c_wops += 160ULL;
    if (ucnt == 0) {
        if (par) {
            G.S.confl_lits[0] = (uint16_t)(g->l[0] ^ (uint16_t)(v0 - 1u));
            G.S.confl_lits[1] = (uint16_t)(g->l[1] ^ (uint16_t)(v1 - 1u));
            G.S.confl_lits[2] = (uint16_t)(g->l[2] ^ (uint16_t)(v2 - 1u));
            G.S.confl_lits[3] = (uint16_t)(g->l[3] ^ (uint16_t)(v3 - 1u));
            G.S.confl_lits[4] = (uint16_t)(g->l[4] ^ (uint16_t)(v4 - 1u));
            G.S.confl_len = 5;
            return 0;
        }
        return 1;
    }
    return sc_enqueue((uint16_t)(g->l[uidx] ^ (uint16_t)(par ^ 1u)), RK_XOR5, gid);
}

static inline int sc_b0d_is_unsat(const B0dRow *br, int mask, int val) {
    uint64_t m0 = br->allow0, m1 = br->allow1;
    if (mask & 1)  { uint64_t k = B0D64[0][val & 1]; m0 &= k; m1 &= k; }
    if (mask & 2)  { uint64_t k = B0D64[1][(val >> 1) & 1]; m0 &= k; m1 &= k; }
    if (mask & 4)  { uint64_t k = B0D64[2][(val >> 2) & 1]; m0 &= k; m1 &= k; }
    if (mask & 8)  { uint64_t k = B0D64[3][(val >> 3) & 1]; m0 &= k; m1 &= k; }
    if (mask & 16) { uint64_t k = B0D64[4][(val >> 4) & 1]; m0 &= k; m1 &= k; }
    if (mask & 32) {
        uint64_t k = ((val >> 5) & 1) ? 0xFFFFFFFF00000000ULL : 0x00000000FFFFFFFFULL;
        m0 &= k; m1 &= k;
    }
    if (mask & 64) {
        if ((val >> 6) & 1) m0 = 0ULL; else m1 = 0ULL;
    }
    g_c_wops += 36ULL;
    return (m0 | m1) == 0ULL;
}

static int sc_prop_b0d(uint16_t rid) {
    const B0dRow *br = &G.S.b0d_rows[rid];
    uint16_t mode = br->lits[7];
    if (!mode) return 1;

    uint32_t v0 = G.S.vflags[br->lits[0] >> 1] & 3u;
    uint32_t v1 = G.S.vflags[br->lits[1] >> 1] & 3u;
    uint32_t v2 = G.S.vflags[br->lits[2] >> 1] & 3u;
    uint32_t v3 = G.S.vflags[br->lits[3] >> 1] & 3u;
    uint32_t v4 = G.S.vflags[br->lits[4] >> 1] & 3u;

    if (mode == 1) {
        /* 5-variable branchless uint32_t allow32 fast path */
        uint32_t m = (uint32_t)br->allow0 & B0D32M[0][v0] & B0D32M[1][v1] & B0D32M[2][v2] & B0D32M[3][v3] & B0D32M[4][v4];
        g_c_wops += 224ULL;
        if (!m) {
            int vals[5] = {(int)v0 - 1, (int)v1 - 1, (int)v2 - 1, (int)v3 - 1, (int)v4 - 1};
            int bm = 0, bv = 0;
            for (int i = 0; i < 5; i++) if (vals[i] >= 0) { bm |= (1 << i); if (vals[i]) bv |= (1 << i); }
            for (int i = 0; i < 5; i++) {
                if ((bm >> i) & 1) {
                    if (sc_b0d_is_unsat(br, bm ^ (1 << i), bv & ~(1 << i))) { bm ^= (1 << i); bv &= ~(1 << i); }
                }
            }
            int cl = 0;
            for (int i = 0; i < 5; i++)
                if ((bm >> i) & 1) G.S.confl_lits[cl++] = (uint16_t)(br->lits[i] ^ (uint16_t)vals[i]);
            G.S.confl_len = cl;
            g_c_wops += 64ULL;
            return 0;
        }
        if (!v0) { if ((m & 0xAAAAAAAAu) == 0u) sc_enqueue((uint16_t)(br->lits[0] ^ 1u), RK_B0D, rid); else if ((m & 0x55555555u) == 0u) sc_enqueue(br->lits[0], RK_B0D, rid); }
        if (!v1) { if ((m & 0xCCCCCCCCu) == 0u) sc_enqueue((uint16_t)(br->lits[1] ^ 1u), RK_B0D, rid); else if ((m & 0x33333333u) == 0u) sc_enqueue(br->lits[1], RK_B0D, rid); }
        if (!v2) { if ((m & 0xF0F0F0F0u) == 0u) sc_enqueue((uint16_t)(br->lits[2] ^ 1u), RK_B0D, rid); else if ((m & 0x0F0F0F0Fu) == 0u) sc_enqueue(br->lits[2], RK_B0D, rid); }
        if (!v3) { if ((m & 0xFF00FF00u) == 0u) sc_enqueue((uint16_t)(br->lits[3] ^ 1u), RK_B0D, rid); else if ((m & 0x00FF00FFu) == 0u) sc_enqueue(br->lits[3], RK_B0D, rid); }
        if (!v4) { if ((m & 0xFFFF0000u) == 0u) sc_enqueue((uint16_t)(br->lits[4] ^ 1u), RK_B0D, rid); else if ((m & 0x0000FFFFu) == 0u) sc_enqueue(br->lits[4], RK_B0D, rid); }
        return 1;
    }

    uint64_t km5 = B0D64M[0][v0] & B0D64M[1][v1] & B0D64M[2][v2] & B0D64M[3][v3] & B0D64M[4][v4];
    int v5 = sc_lit_val(br->lits[5]);
    if (v5 >= 0) km5 &= v5 ? 0xFFFFFFFF00000000ULL : 0x00000000FFFFFFFFULL;

    if (mode == 2) {
        /* 6-variable branchless single-word uint64_t allow64 fast path */
        uint64_t m = br->allow0 & km5;
        g_c_wops += 304ULL;
        if (!m) {
            int vals[6] = {(int)v0 - 1, (int)v1 - 1, (int)v2 - 1, (int)v3 - 1, (int)v4 - 1, v5};
            int bm = 0, bv = 0;
            for (int i = 0; i < 6; i++) if (vals[i] >= 0) { bm |= (1 << i); if (vals[i]) bv |= (1 << i); }
            for (int i = 0; i < 6; i++) {
                if ((bm >> i) & 1) {
                    if (sc_b0d_is_unsat(br, bm ^ (1 << i), bv & ~(1 << i))) { bm ^= (1 << i); bv &= ~(1 << i); }
                }
            }
            int cl = 0;
            for (int i = 0; i < 6; i++)
                if ((bm >> i) & 1) G.S.confl_lits[cl++] = (uint16_t)(br->lits[i] ^ (uint16_t)vals[i]);
            G.S.confl_len = cl;
            g_c_wops += 64ULL;
            return 0;
        }
        if (!v0) { if ((m & 0xAAAAAAAAAAAAAAAAULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[0] ^ 1u), RK_B0D, rid); else if ((m & 0x5555555555555555ULL) == 0ULL) sc_enqueue(br->lits[0], RK_B0D, rid); }
        if (!v1) { if ((m & 0xCCCCCCCCCCCCCCCCULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[1] ^ 1u), RK_B0D, rid); else if ((m & 0x3333333333333333ULL) == 0ULL) sc_enqueue(br->lits[1], RK_B0D, rid); }
        if (!v2) { if ((m & 0xF0F0F0F0F0F0F0F0ULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[2] ^ 1u), RK_B0D, rid); else if ((m & 0x0F0F0F0F0F0F0F0FULL) == 0ULL) sc_enqueue(br->lits[2], RK_B0D, rid); }
        if (!v3) { if ((m & 0xFF00FF00FF00FF00ULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[3] ^ 1u), RK_B0D, rid); else if ((m & 0x00FF00FF00FF00FFULL) == 0ULL) sc_enqueue(br->lits[3], RK_B0D, rid); }
        if (!v4) { if ((m & 0xFFFF0000FFFF0000ULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[4] ^ 1u), RK_B0D, rid); else if ((m & 0x0000FFFF0000FFFFULL) == 0ULL) sc_enqueue(br->lits[4], RK_B0D, rid); }
        if (v5 < 0) { if ((m >> 32) == 0ULL) sc_enqueue((uint16_t)(br->lits[5] ^ 1u), RK_B0D, rid); else if ((m & 0xFFFFFFFFULL) == 0ULL) sc_enqueue(br->lits[5], RK_B0D, rid); }
        return 1;
    }

    /* mode == 3: 7-variable full 128-bit path (branchless km5 mask!) */
    g_c_wops += 384ULL;
    uint64_t m0 = br->allow0 & km5, m1 = br->allow1 & km5;
    int v6 = sc_lit_val(br->lits[6]);
    if (v6 >= 0) { if (v6) m0 = 0ULL; else m1 = 0ULL; }
    uint64_t any = m0 | m1;
    if (!any) {
        int vals[7] = {(int)v0 - 1, (int)v1 - 1, (int)v2 - 1, (int)v3 - 1, (int)v4 - 1, v5, v6};
        int bm = 0, bv = 0;
        for (int i = 0; i < 7; i++) if (vals[i] >= 0) { bm |= (1 << i); if (vals[i]) bv |= (1 << i); }
        for (int i = 0; i < 7; i++) {
            if ((bm >> i) & 1) {
                if (sc_b0d_is_unsat(br, bm ^ (1 << i), bv & ~(1 << i))) { bm ^= (1 << i); bv &= ~(1 << i); }
            }
        }
        int cl = 0;
        for (int i = 0; i < 7; i++)
            if ((bm >> i) & 1) G.S.confl_lits[cl++] = (uint16_t)(br->lits[i] ^ (uint16_t)vals[i]);
        G.S.confl_len = cl;
        g_c_wops += 64ULL;
        return 0;
    }
    if (!v0) { if ((any & 0xAAAAAAAAAAAAAAAAULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[0] ^ 1u), RK_B0D, rid); else if ((any & 0x5555555555555555ULL) == 0ULL) sc_enqueue(br->lits[0], RK_B0D, rid); }
    if (!v1) { if ((any & 0xCCCCCCCCCCCCCCCCULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[1] ^ 1u), RK_B0D, rid); else if ((any & 0x3333333333333333ULL) == 0ULL) sc_enqueue(br->lits[1], RK_B0D, rid); }
    if (!v2) { if ((any & 0xF0F0F0F0F0F0F0F0ULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[2] ^ 1u), RK_B0D, rid); else if ((any & 0x0F0F0F0F0F0F0F0FULL) == 0ULL) sc_enqueue(br->lits[2], RK_B0D, rid); }
    if (!v3) { if ((any & 0xFF00FF00FF00FF00ULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[3] ^ 1u), RK_B0D, rid); else if ((any & 0x00FF00FF00FF00FFULL) == 0ULL) sc_enqueue(br->lits[3], RK_B0D, rid); }
    if (!v4) { if ((any & 0xFFFF0000FFFF0000ULL) == 0ULL) sc_enqueue((uint16_t)(br->lits[4] ^ 1u), RK_B0D, rid); else if ((any & 0x0000FFFF0000FFFFULL) == 0ULL) sc_enqueue(br->lits[4], RK_B0D, rid); }
    if (v5 < 0) { if ((any >> 32) == 0ULL) sc_enqueue((uint16_t)(br->lits[5] ^ 1u), RK_B0D, rid); else if ((any & 0xFFFFFFFFULL) == 0ULL) sc_enqueue(br->lits[5], RK_B0D, rid); }
    if (v6 < 0) { if (m1 == 0ULL) sc_enqueue((uint16_t)(br->lits[6] ^ 1u), RK_B0D, rid); else if (m0 == 0ULL) sc_enqueue(br->lits[6], RK_B0D, rid); }
    return 1;
}

static int sc_propagate(void) {
    while (G.S.qhead < G.S.trail_sz) {
        uint16_t lit = G.S.trail[G.S.qhead++];
        uint16_t v = lit >> 1;
        uint16_t flit = lit ^ 1u;
        g_c_wops += 32ULL;

        /* 1. Learnt clause watches */
        uint16_t *prev_ptr = &G.S.w_head[flit];
        uint16_t cid = *prev_ptr;
        while (cid != CLS_NONE) {
            LearnMeta *cm = &G.S.lmeta[cid];
            uint16_t *ls = &G.S.lpool[cm->off];
            int slot = (ls[1] == flit) ? 1 : 0;
            uint16_t next = (slot == 0) ? cm->next0 : cm->next1;
            uint16_t other = ls[slot ^ 1];
            if (sc_lit_val(other) == 1) {
                g_c_wops += 48ULL;
                prev_ptr = (slot == 0) ? &cm->next0 : &cm->next1;
                cid = next;
                continue;
            }
            g_c_wops += 64ULL;
            int found_w = 0;
            for (int k = 2; k < (int)cm->len; k++) {
                g_c_wops += 32ULL;
                if (sc_lit_val(ls[k]) != 0) {
                    uint16_t nl = ls[k]; ls[k] = flit; ls[slot] = nl;
                    *prev_ptr = next;
                    sc_watch_add(nl, cid, slot);
                    found_w = 1;
                    break;
                }
            }
            if (found_w) { cid = next; continue; }
            prev_ptr = (slot == 0) ? &cm->next0 : &cm->next1;
            uint16_t cur_cid = cid;
            cid = next;
            if (sc_lit_val(other) == 0) {
                G.S.confl_len = (int)cm->len;
                for (int k = 0; k < (int)cm->len && k < 16; k++) G.S.confl_lits[k] = ls[k];
                if (cm->len > 16) G.S.confl_len = -((int)cur_cid + 1);
                return 0;
            }
            sc_enqueue(other, RK_LEARN, cur_cid);
        }

        /* 2. Gate occurrences */
        uint16_t s = G.S.g_off[v], e = G.S.g_off[v + 1];
        for (uint16_t idx = s; idx < e; idx++) {
            uint16_t enc = G.S.g_occ[idx];
            g_c_wops += 12ULL;
            if (enc < MAX_XORS) {
                if (!sc_prop_xor(enc)) return 0;
            } else if (enc < MAX_XORS + MAX_XOR5) {
                if (!sc_prop_xor5((uint16_t)(enc - MAX_XORS))) return 0;
            } else {
                if (!sc_prop_b0d((uint16_t)(enc - (MAX_XORS + MAX_XOR5)))) return 0;
            }
        }
    }
    return 1;
}

static int sc_get_reason(uint16_t lit, uint16_t out[12]) {
    uint16_t v = lit >> 1;
    uint8_t rk = G.S.reason_kind[v];
    uint16_t rid = G.S.reason_id[v];
    int n = 0;
    g_c_wops += 32ULL;
    if (rk == RK_XOR) {
        Gate3 g = G.S.xors[rid];
        uint16_t ls[3] = {g.a, g.b, g.c};
        for (int i = 0; i < 3; i++) {
            if (ls[i] >= LIT_NONE || (ls[i] >> 1) == v) continue;
            int vv = sc_lit_val(ls[i]);
            out[n++] = (uint16_t)(ls[i] ^ (uint16_t)vv);
        }
        g_c_wops += 32ULL;
    } else if (rk == RK_XOR5) {
        const Gate5 *g = &G.S.xor5s[rid];
        for (int i = 0; i < 5; i++) {
            if ((g->l[i] >> 1) == v) continue;
            int vv = sc_lit_val(g->l[i]);
            out[n++] = (uint16_t)(g->l[i] ^ (uint16_t)vv);
        }
        g_c_wops += 48ULL;
    } else if (rk == RK_B0D) {
        const B0dRow *br = &G.S.b0d_rows[rid];
        int mask = 0, val = 0, pos = (int)G.S.trail_pos[v], vals[7];
        int target_i = -1;
        for (int i = 0; i < 7; i++) {
            uint16_t l = br->lits[i];
            if (l == LIT_NONE) { vals[i] = -2; continue; }
            if (l < LIT_NONE && (l >> 1) == v) { target_i = i; vals[i] = sc_lit_val(l); continue; }
            if (l >= LIT_NONE) { vals[i] = (l == LIT_TRUE) ? 1 : 0; mask |= (1 << i); if (vals[i]) val |= (1 << i); continue; }
            int vv = sc_lit_val(l);
            if (vv >= 0 && (int)G.S.trail_pos[l >> 1] < pos) {
                vals[i] = vv; mask |= (1 << i); if (vv) val |= (1 << i);
            } else vals[i] = -1;
        }
        g_c_wops += 96ULL;
        if (target_i >= 0) {
            int fval = vals[target_i] ^ 1;
            int bm = mask | (1 << target_i), bv = val | (fval << target_i);
            for (int i = 0; i < 7; i++) {
                if (i == target_i || br->lits[i] >= LIT_NONE || !((bm >> i) & 1)) continue;
                if (sc_b0d_is_unsat(br, bm ^ (1 << i), bv & ~(1 << i))) {
                    bm ^= (1 << i); bv &= ~(1 << i);
                }
            }
            for (int i = 0; i < 7; i++)
                if (i != target_i && br->lits[i] < LIT_NONE && ((bm >> i) & 1))
                    out[n++] = (uint16_t)(br->lits[i] ^ (uint16_t)vals[i]);
        }
    }
    return n;
}

static void sc_analyze_conflict(int *out_len, int *out_bt, int *out_lbd) {
    int cur_lv = G.S.dlevel, cnt = 0, learnt_len = 1;
    uint16_t seen_list[2048];
    int n_seen = 0;

    if (G.S.confl_len < 0) {
        int cid = -G.S.confl_len - 1;
        LearnMeta *cm = &G.S.lmeta[cid];
        uint16_t *ls = &G.S.lpool[cm->off];
        for (int i = 0; i < (int)cm->len; i++) {
            uint16_t l = ls[i], v = l >> 1;
            g_c_wops += 32ULL;
            if (G.S.level[v] == 0 || (G.S.vflags[v] & 8u)) continue;
            G.S.vflags[v] |= 8u;
            if (n_seen < 2048) seen_list[n_seen++] = v;
            sc_bump_var(v);
            if (G.S.level[v] == cur_lv) cnt++;
            else if (learnt_len < 2047) G.S.learnt_buf[learnt_len++] = l;
        }
    } else {
        for (int i = 0; i < G.S.confl_len; i++) {
            uint16_t l = G.S.confl_lits[i], v = l >> 1;
            g_c_wops += 32ULL;
            if (G.S.level[v] == 0 || (G.S.vflags[v] & 8u)) continue;
            G.S.vflags[v] |= 8u;
            if (n_seen < 2048) seen_list[n_seen++] = v;
            sc_bump_var(v);
            if (G.S.level[v] == cur_lv) cnt++;
            else if (learnt_len < 2047) G.S.learnt_buf[learnt_len++] = l;
        }
    }

    int idx = G.S.trail_sz - 1;
    uint16_t p_lit = 0;
    while (cnt > 0) {
        while (idx >= 0 && !(G.S.vflags[G.S.trail[idx] >> 1] & 8u)) { idx--; g_c_wops += 8ULL; }
        if (idx < 0) break;
        p_lit = G.S.trail[idx--];
        uint16_t v = p_lit >> 1;
        G.S.vflags[v] &= ~8u;
        cnt--;
        if (cnt == 0) break;
        if (G.S.reason_kind[v] == RK_LEARN) {
            LearnMeta *cm = &G.S.lmeta[G.S.reason_id[v]];
            uint16_t *ls = &G.S.lpool[cm->off];
            for (int k = 0; k < (int)cm->len; k++) {
                uint16_t rl = ls[k], rv = rl >> 1;
                g_c_wops += 32ULL;
                if (rv == v || G.S.level[rv] == 0 || (G.S.vflags[rv] & 8u)) continue;
                G.S.vflags[rv] |= 8u;
                if (n_seen < 2048) seen_list[n_seen++] = rv;
                sc_bump_var(rv);
                if (G.S.level[rv] == cur_lv) cnt++;
                else if (learnt_len < 2047) G.S.learnt_buf[learnt_len++] = rl;
            }
        } else {
            uint16_t rbuf[12];
            int rn = sc_get_reason(p_lit, rbuf);
            for (int k = 0; k < rn; k++) {
                uint16_t rl = rbuf[k], rv = rl >> 1;
                g_c_wops += 32ULL;
                if (G.S.level[rv] == 0 || (G.S.vflags[rv] & 8u)) continue;
                G.S.vflags[rv] |= 8u;
                if (n_seen < 2048) seen_list[n_seen++] = rv;
                sc_bump_var(rv);
                if (G.S.level[rv] == cur_lv) cnt++;
                else if (learnt_len < 2047) G.S.learnt_buf[learnt_len++] = rl;
            }
        }
    }
    G.S.learnt_buf[0] = p_lit ^ 1u;
    for (int i = 0; i < n_seen; i++) G.S.vflags[seen_list[i]] &= ~8u;

    int bt = 0;
    if (learnt_len > 1) {
        int best_i = 1, max_lv = G.S.level[G.S.learnt_buf[1] >> 1];
        for (int i = 2; i < learnt_len; i++) {
            int lv = G.S.level[G.S.learnt_buf[i] >> 1];
            if (lv > max_lv) { max_lv = lv; best_i = i; }
        }
        uint16_t tmp = G.S.learnt_buf[1];
        G.S.learnt_buf[1] = G.S.learnt_buf[best_i];
        G.S.learnt_buf[best_i] = tmp;
        bt = max_lv;
    }
    G.S.lbd_stamp++;
    if (G.S.lbd_stamp == 0) { z_zero_u16(G.S.lbd_mark, MAX_DEPTH); G.S.lbd_stamp = 1; g_c_wops += MAX_DEPTH * 2ULL; }
    int lbd = 0;
    for (int i = 0; i < learnt_len; i++) {
        int lv = G.S.level[G.S.learnt_buf[i] >> 1];
        if (lv < MAX_DEPTH && G.S.lbd_mark[lv] != G.S.lbd_stamp) {
            G.S.lbd_mark[lv] = G.S.lbd_stamp; lbd++;
        }
    }
    g_c_wops += (uint64_t)((n_seen << 3) + (learnt_len << 5) + 64);
    *out_len = learnt_len; *out_bt = bt; *out_lbd = lbd;
}

static int check_a1d_lvl0_ok(const uint64_t A1d[25]) {
    uint8_t douts[320];
    for (int y = 0; y < 5; y++) {
        int b = MUL5[y];
        uint64_t a0 = A1d[b], a1 = A1d[b+1], a2 = A1d[b+2], a3 = A1d[b+3], a4 = A1d[b+4];
        for (int z = 0; z < 64; z++) {
            douts[(y << 6) + z] = (uint8_t)(((a0 >> z) & 1ULL) | (((a1 >> z) & 1ULL) << 1)
                                          | (((a2 >> z) & 1ULL) << 2) | (((a3 >> z) & 1ULL) << 3)
                                          | (((a4 >> z) & 1ULL) << 4));
        }
    }
    for (int x = 1; x < 5; x++) {
        int z0 = (x == 1) ? 56 : 0;
        for (int z = z0; z < 64; z++) {
            if (D0D_PAIR_CNT[x][z] < 2) continue;
            int r0 = (D0D_PAIR_Y[x][z][0] << 6) + D0D_PAIR_Z[x][z][0];
            int r1 = (D0D_PAIR_Y[x][z][1] << 6) + D0D_PAIR_Z[x][z][1];
            uint8_t m0 = B0D_BIT_ALLOW[douts[r0]][D0D_PAIR_X[x][z][0]];
            uint8_t m1 = B0D_BIT_ALLOW[douts[r1]][D0D_PAIR_X[x][z][1]];
            if ((m0 & m1) == 0u) { g_c_wops += 2048ULL; return 0; }
        }
    }
    g_c_wops += 2048ULL;
    return 1;
}

static void sc_build_1round(const uint64_t A1d[25], const uint64_t C1_cap[8], uint8_t pad_byte, int ban_w4_thresh128, uint64_t seed) {
    /* Selective zero of ONLY active state (skip 128+ KiB unused lpool/lmeta/learnt_buf!) */
    G.S.nvars = 0; G.S.nxors = 0; G.S.nxor5 = 0;
    G.S.heap_sz = 0; G.S.trail_sz = 0; G.S.qhead = 0; G.S.dlevel = 0;
    G.S.lpool_sz = 0; G.S.nlcls = 0; G.S.confl_len = 0;
    G.S.lbd_stamp = 0; G.S.n_init_units = 0;
    z_zero_bytes(G.S.vflags, MAX_VARS);
    z_zero_u16(G.S.level, MAX_VARS);
    z_zero_u16(G.S.reason_id, MAX_VARS);
    z_zero_bytes(G.S.reason_kind, MAX_VARS);
    z_zero_u16(G.S.lbd_mark, MAX_DEPTH);
    G.S.rng = seed;

    uint16_t C0d[8][64], D0d[8][64], B0d[8][8][64], D0m[8][64];
    z_zero_bytes(C0d, sizeof(C0d));
    z_zero_bytes(D0d, sizeof(D0d));
    z_zero_bytes(B0d, sizeof(B0d));
    z_zero_bytes(D0m, sizeof(D0m));
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) D0d[x][z] = sc_new_var();
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++) C0d[x][z] = sc_new_var();
    for (int y = 0; y < 5; y++) {
        for (int x = 0; x < 5; x++) {
            int lane = x + MUL5[y];
            int xp = y, yp = MOD5[x + x + y + y + y], off = RHO[lane];
            for (int z = 0; z < 64; z++) {
                int zp = (z + off) & 63;
                if (lane >= 17 || (x == 1 && y == 3 && z >= 56))
                    B0d[xp][yp][zp] = D0d[x][z];
                else
                    B0d[xp][yp][zp] = sc_new_var();
            }
        }
    }
    /* Only allocate D0m for the 200 doubly-coupled capacity bits (x>=2 or x==1,z>=56); uncoupled 120 are pure free! */
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++)
            D0m[x][z] = (x >= 2 || (x == 1 && z >= 56)) ? sc_new_var() : LIT_NONE;
    for (int x = 0; x < 5; x++)
        for (int z = 0; z < 64; z++)
            G.S.xors[G.S.nxors++] = (Gate3){C0d[MOD5_M1[x]][z], C0d[MOD5_P1[x]][(z + 63) & 63], D0d[x][z], 0u};

    for (int x = 0; x < 5; x++) {
        for (int z = 0; z < 64; z++) {
            Gate5 g5;
            g5.l[0] = C0d[x][z];
            for (int y = 0; y < 3; y++) {
                int xp = y, yp = MOD5[x + x + y + y + y], zp = (z + RHO[x + MUL5[y]]) & 63;
                g5.l[1 + y] = B0d[xp][yp][zp];
            }
            if (x >= 2 || (x == 1 && z >= 56)) {
                g5.l[4] = D0d[x][z];
            } else {
                int xp = 3, yp = MOD5[x + x + 9], zp = (z + RHO[x + 15]) & 63;
                g5.l[4] = B0d[xp][yp][zp];
            }
            G.S.xor5s[G.S.nxor5++] = g5;
        }
    }

    uint16_t cap_b3[8][64], cap_b4[8][64];
    for (int y = 0; y < 5; y++)
        for (int z = 0; z < 64; z++) { cap_b3[y][z] = LIT_NONE; cap_b4[y][z] = LIT_NONE; }
    for (int y = 3; y < 5; y++) {
        for (int x = 0; x < 5; x++) {
            int lane = x + MUL5[y];
            int xp = y, yp = MOD5[x + x + y + y + y], off = RHO[lane];
            for (int z = 0; z < 64; z++) {
                int zp = (z + off) & 63;
                if (lane >= 17) {
                    if (D0m[x][z] != LIT_NONE) {
                        int cbit = (int)((C1_cap[lane - 17] >> z) & 1ULL);
                        uint16_t lit = (uint16_t)(D0m[x][z] ^ (uint16_t)cbit);
                        if (xp == 3) cap_b3[yp][zp] = lit;
                        else cap_b4[yp][zp] = lit;
                    }
                } else if (x == 1 && y == 3 && z >= 56) {
                    int cbit = (int)((pad_byte >> (z - 56)) & 1u);
                    cap_b3[yp][zp] = (uint16_t)(D0m[x][z] ^ (uint16_t)cbit);
                }
            }
        }
    }

    uint64_t fz_d0d[5] = {0, 0, 0, 0, 0}, fo_d0d[5] = {0, 0, 0, 0, 0};
    for (int y = 0; y < 5; y++) {
        int b = MUL5[y];
        uint64_t a0 = A1d[b], a1 = A1d[b+1], a2 = A1d[b+2], a3 = A1d[b+3], a4 = A1d[b+4];
        for (int z = 0; z < 64; z++) {
            int r = (y << 6) + z;
            int dout = (int)(((a0 >> z) & 1ULL) | (((a1 >> z) & 1ULL) << 1)
                           | (((a2 >> z) & 1ULL) << 2) | (((a3 >> z) & 1ULL) << 3)
                           | (((a4 >> z) & 1ULL) << 4));
            for (int c = 0; c < (int)ROW_CAP_CNT[r]; c++) {
                uint8_t bm = B0D_BIT_ALLOW[dout][ROW_CAP_XP[r][c]];
                if (bm == 1u) fz_d0d[ROW_CAP_D0X[r][c]] |= (1ULL << ROW_CAP_D0Z[r][c]);
                else if (bm == 2u) fo_d0d[ROW_CAP_D0X[r][c]] |= (1ULL << ROW_CAP_D0Z[r][c]);
            }
        }
    }
    uint64_t b0d_build_ops = 2048ULL;
    for (int y = 0; y < 5; y++) {
        for (int z = 0; z < 64; z++) {
            int r = (y << 6) + z;
            int dout = 0;
            for (int x = 0; x < 5; x++) if ((A1d[x + MUL5[y]] >> z) & 1ULL) dout |= (1 << x);
            int ban_this = (dout != 0) && ((int)(xorshift64(&G.S.rng) & 127ULL) < ban_w4_thresh128);
            uint16_t l3 = cap_b3[y][z], l4 = cap_b4[y][z];
            B0dRow *br = &G.S.b0d_rows[r];
            for (int x = 0; x < 5; x++) br->lits[x] = B0d[x][y][z];
            br->lits[5] = l3;
            br->lits[6] = l4;
            if (dout == 0) {
                br->allow0 = 0ULL; br->allow1 = 0ULL; br->lits[7] = 0;
                for (int x = 0; x < 5; x++)
                    if (B0d[x][y][z] < LIT_NONE) sc_add_unit((uint16_t)(B0d[x][y][z] ^ 1u));
                b0d_build_ops += 48ULL;
            } else {
                uint64_t fz_km = ~0ULL;
                for (int c = 0; c < (int)ROW_CAP_CNT[r]; c++) {
                    int dx = ROW_CAP_D0X[r][c], dz = ROW_CAP_D0Z[r][c], xp = ROW_CAP_XP[r][c];
                    if ((fz_d0d[dx] >> dz) & 1ULL) fz_km &= B0D64[xp][0];
                    if ((fo_d0d[dx] >> dz) & 1ULL) fz_km &= B0D64[xp][1];
                }
                if (ban_this && (((B0D_ALLOW[1][dout][0] | B0D_ALLOW[1][dout][1]) & fz_km) == 0ULL))
                    ban_this = 0;
                uint64_t a0 = B0D_ALLOW[ban_this][dout][0];
                uint64_t a1 = B0D_ALLOW[ban_this][dout][1];
                uint8_t nfax = CUR_NEED_FREE_AX[r];
                if (nfax) {
                    uint32_t fmask = 0xFFFFFFFFu;
                    for (int ax = 0; ax < 5; ax++)
                        if ((nfax >> ax) & 1u) fmask &= A1_FREE_D[dout][ax];
                    uint64_t fm64 = ((uint64_t)fmask) | (((uint64_t)fmask) << 32);
                    if (((a0 | a1) & fm64 & fz_km) != 0ULL) {
                        a0 &= fm64; a1 &= fm64;
                    } else if (ban_this && (((B0D_ALLOW[0][dout][0] | B0D_ALLOW[0][dout][1]) & fm64 & fz_km) != 0ULL)) {
                        a0 = B0D_ALLOW[0][dout][0] & fm64;
                        a1 = B0D_ALLOW[0][dout][1] & fm64;
                    }
                }
                if (l3 == LIT_NONE) {
                    a0 = (a0 | (a0 >> 32)) & 0xFFFFFFFFULL;
                    a1 = (a1 | (a1 >> 32)) & 0xFFFFFFFFULL;
                }
                if (l4 == LIT_NONE) {
                    a0 |= a1; a1 = 0ULL;
                }
                br->allow0 = a0; br->allow1 = a1; br->lits[7] = 3;
                b0d_build_ops += 80ULL;
            }
        }
    }
    /* 2-pass fixpoint degree-1 & redundant-aux D0m elimination + canonical mode 1/2/3! */
    for (int pass = 0; pass < 2; pass++) {
        uint8_t aux_deg[MAX_VARS];
        z_zero_bytes(aux_deg, (uint32_t)G.S.nvars);
        for (int r = 0; r < 320; r++) {
            B0dRow *br = &G.S.b0d_rows[r];
            if (!br->lits[7]) continue;
            /* Drop vacuous aux vars immediately */
            if (br->lits[6] != LIT_NONE && br->allow0 == br->allow1) {
                br->allow1 = 0ULL; br->lits[6] = LIT_NONE;
            }
            if (br->lits[5] != LIT_NONE) {
                uint64_t a0 = br->allow0, a1 = br->allow1;
                if (((a0 & 0xFFFFFFFFULL) == (a0 >> 32)) && ((a1 & 0xFFFFFFFFULL) == (a1 >> 32))) {
                    br->allow0 = a0 & 0xFFFFFFFFULL;
                    br->allow1 = a1 & 0xFFFFFFFFULL;
                    br->lits[5] = LIT_NONE;
                }
            }
            if (br->lits[5] != LIT_NONE) aux_deg[br->lits[5] >> 1]++;
            if (br->lits[6] != LIT_NONE) aux_deg[br->lits[6] >> 1]++;
        }
        for (int r = 0; r < 320; r++) {
            B0dRow *br = &G.S.b0d_rows[r];
            if (!br->lits[7]) continue;
            if (br->lits[5] != LIT_NONE && aux_deg[br->lits[5] >> 1] == 1) {
                br->allow0 = (br->allow0 | (br->allow0 >> 32)) & 0xFFFFFFFFULL;
                br->allow1 = (br->allow1 | (br->allow1 >> 32)) & 0xFFFFFFFFULL;
                br->lits[5] = LIT_NONE;
            }
            if (br->lits[6] != LIT_NONE && aux_deg[br->lits[6] >> 1] == 1) {
                br->allow0 |= br->allow1;
                br->allow1 = 0ULL;
                br->lits[6] = LIT_NONE;
            }
        }
        b0d_build_ops += 16384ULL;
    }
    /* Canonicalize every active B0dRow into mode 1 (allow32), mode 2 (allow64 in lits[5]), or mode 3 (128-bit) */
    for (int r = 0; r < 320; r++) {
        B0dRow *br = &G.S.b0d_rows[r];
        if (!br->lits[7]) continue;
        if (br->lits[5] == LIT_NONE && br->lits[6] == LIT_NONE) {
            br->allow0 = (br->allow0 | (br->allow0 >> 32)) & 0xFFFFFFFFULL;
            br->allow1 = 0ULL;
            br->lits[7] = 1;
        } else if (br->lits[6] == LIT_NONE) {
            br->allow1 = 0ULL;
            br->lits[7] = 2;
        } else if (br->lits[5] == LIT_NONE) {
            br->allow0 = (br->allow0 & 0xFFFFFFFFULL) | ((br->allow1 & 0xFFFFFFFFULL) << 32);
            br->allow1 = 0ULL;
            br->lits[5] = br->lits[6];
            br->lits[6] = LIT_NONE;
            br->lits[7] = 2;
        } else {
            br->lits[7] = 3;
        }
    }
    b0d_build_ops += 8192ULL;

    z_copy_bytes(G.S.B0d_v, B0d, sizeof(B0d));
    z_copy_bytes(G.S.D0m_v, D0m, sizeof(D0m));
    z_copy_bytes(G.S.D0d_v, D0d, sizeof(D0d));

    uint16_t *deg = G.S.trail, *cur_off = G.S.trail_pos;
    z_zero_u16(deg, (uint32_t)G.S.nvars);
    for (int i = 0; i < G.S.nxors; i++) {
        deg[G.S.xors[i].a >> 1]++;
        deg[G.S.xors[i].b >> 1]++;
        deg[G.S.xors[i].c >> 1]++;
    }
    for (int i = 0; i < G.S.nxor5; i++)
        for (int k = 0; k < 5; k++) deg[G.S.xor5s[i].l[k] >> 1]++;
    for (int r = 0; r < 320; r++) {
        if (!G.S.b0d_rows[r].lits[7]) continue;
        for (int k = 0; k < 7; k++)
            if (G.S.b0d_rows[r].lits[k] < LIT_NONE) deg[G.S.b0d_rows[r].lits[k] >> 1]++;
    }
    uint32_t sum = 0;
    for (int v = 0; v < G.S.nvars; v++) { G.S.g_off[v] = (uint16_t)sum; sum += deg[v]; }
    G.S.g_off[G.S.nvars] = (uint16_t)sum;
    z_copy_u16(cur_off, G.S.g_off, (uint32_t)G.S.nvars);
    for (int i = 0; i < G.S.nxors; i++) {
        uint16_t enc = (uint16_t)i;
        G.S.g_occ[cur_off[G.S.xors[i].a >> 1]++] = enc;
        G.S.g_occ[cur_off[G.S.xors[i].b >> 1]++] = enc;
        G.S.g_occ[cur_off[G.S.xors[i].c >> 1]++] = enc;
    }
    for (int i = 0; i < G.S.nxor5; i++) {
        uint16_t enc = (uint16_t)(MAX_XORS + i);
        for (int k = 0; k < 5; k++) G.S.g_occ[cur_off[G.S.xor5s[i].l[k] >> 1]++] = enc;
    }
    for (int r = 0; r < 320; r++) {
        if (!G.S.b0d_rows[r].lits[7]) continue;
        uint16_t enc = (uint16_t)(MAX_XORS + MAX_XOR5 + r);
        for (int k = 0; k < 7; k++)
            if (G.S.b0d_rows[r].lits[k] < LIT_NONE)
                G.S.g_occ[cur_off[G.S.b0d_rows[r].lits[k] >> 1]++] = enc;
    }
    z_fill_u16(G.S.w_head, (uint32_t)(G.S.nvars << 1), CLS_NONE);
    z_fill_u16(G.S.heap_pos, (uint32_t)G.S.nvars, 0xFFFFu);
    G.S.act_inc = 256; G.S.heap_sz = 0;
    for (int v = 0; v < G.S.nvars; v++) {
        if (deg[v] == 0) continue;
        G.S.act[v] = (uint16_t)((deg[v] << 2) + ((v < 640) ? 256u : 0u) + (uint16_t)(xorshift64(&G.S.rng) & 15ULL));
        sc_heap_insert((uint16_t)v);
    }
    z_zero_u16(G.S.trail, (uint32_t)G.S.nvars);
    z_zero_u16(G.S.trail_pos, (uint32_t)G.S.nvars);
    /* Exact literal charge for selective zero + var/gate/occ/b0d_rows build */
    g_c_wops += (b0d_build_ops << 1) + 327680ULL;
}

static int sc_solve_cdcl(uint64_t max_conflicts, int warm) {
    if (!warm) {
        for (int i = 0; i < G.S.n_init_units; i++)
            if (!sc_enqueue(G.S.init_units[i], RK_NONE, 0)) return 0;
        for (int r = 0; r < 320; r++) if (!sc_prop_b0d((uint16_t)r)) return 0;
    }
    if (!sc_propagate()) return 0;

    uint64_t conflicts = 0, since_restart = 0, next_rephase = 600;
    uint32_t fast_ema = 0, slow_ema = 0, rephase_k = 0;
    int best_trail = 0;

    while (conflicts < max_conflicts) {
        if (budget_exceeded(2000000ULL)) return -2;
        if (!sc_propagate()) {
            conflicts++; since_restart++;
            if (G.S.dlevel == 0) return 0;
            int llen, bt, lbd;
            sc_analyze_conflict(&llen, &bt, &lbd);
            if (G.S.trail_sz > best_trail) {
                best_trail = G.S.trail_sz;
                for (int i = 0; i < G.S.trail_sz; i++) {
                    uint16_t v = G.S.trail[i] >> 1;
                    int ph = (G.S.vflags[v] >> 2) & 1;
                    G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~16u) | (uint8_t)(ph << 4));
                }
                g_c_wops += (uint64_t)((G.S.trail_sz << 4) + 16);
            }
            sc_backtrack(bt);
            if (llen >= 2047) {
                sc_backtrack(0);
            } else if (llen == 1) {
                sc_enqueue(G.S.learnt_buf[0], RK_NONE, 0);
            } else {
                if (G.S.nlcls >= MAX_LCLS - 2 || G.S.lpool_sz + llen >= MAX_LPOOL - 16)
                    sc_reduce_db(llen);
                if (G.S.nlcls < MAX_LCLS && G.S.lpool_sz + llen <= MAX_LPOOL) {
                    uint16_t cid = sc_add_learnt(G.S.learnt_buf, llen, lbd);
                    sc_enqueue(G.S.learnt_buf[0], RK_LEARN, cid);
                } else {
                    sc_backtrack(0);
                }
            }
            G.S.act_inc = G.S.act_inc + (G.S.act_inc >> 4) + 1u;
            if (G.S.act_inc > 8192u) sc_rescale_act();

            uint32_t lbd_q = (uint32_t)(lbd > 64 ? 64 : lbd) << 16;
            if (conflicts == 1) { fast_ema = slow_ema = lbd_q; }
            else {
                /* Strict unsigned EMA update (zero signed negative right-shift UB!) */
                if (lbd_q >= fast_ema) fast_ema += (lbd_q - fast_ema) >> 5;
                else                   fast_ema -= (fast_ema - lbd_q) >> 5;
                if (lbd_q >= slow_ema) slow_ema += (lbd_q - slow_ema) >> 13;
                else                   slow_ema -= (slow_ema - lbd_q) >> 13;
            }
            if (since_restart >= 16 && fast_ema > slow_ema + (slow_ema >> 2)) {
                sc_backtrack(0); since_restart = 0;
            }
            if (conflicts >= next_rephase) {
                rephase_k++;
                int mode = (int)(rephase_k & 3u);
                for (int v = 0; v < G.S.nvars; v++) {
                    int ph = (mode == 0) ? ((G.S.vflags[v] >> 4) & 1) :
                             (mode == 1) ? 0 :
                             (mode == 2) ? 1 : (int)(xorshift64(&G.S.rng) & 1ULL);
                    G.S.vflags[v] = (uint8_t)((G.S.vflags[v] & ~4u) | (uint8_t)(ph << 2));
                }
                next_rephase = conflicts + 600ULL + ((uint64_t)rephase_k << 8);
                if (mode == 3) best_trail = 0;
                g_c_wops += (uint64_t)((G.S.nvars << 4) + 32);
            }
        } else {
            uint16_t dec_v = 0xFFFFu;
            while (G.S.heap_sz > 0) {
                uint16_t v = sc_heap_pop();
                if (sc_var_val(v) < 0) { dec_v = v; break; }
            }
            if (dec_v == 0xFFFFu) return 1;
            if (G.S.dlevel >= MAX_DEPTH - 1) { sc_backtrack(0); continue; }
            G.S.trail_lim[G.S.dlevel++] = (uint16_t)G.S.trail_sz;
            int phase = (G.S.vflags[dec_v] >> 2) & 1;
            if ((xorshift64(&G.S.rng) & 63ULL) == 0) phase ^= 1;
            sc_enqueue((uint16_t)((dec_v << 1) | (uint16_t)(phase ^ 1)), RK_NONE, 0);
        }
    }
    return -1;
}

static void sc_extract_dm(uint64_t DM_out[25]) {
    z_zero_u64(DM_out, 25);
    for (int y = 0; y < 5; y++) {
        for (int x = 0; x < 5; x++) {
            int lane = x + MUL5[y];
            if (lane >= 17) continue;
            int xp = y, yp = MOD5[x + x + y + y + y], off = RHO[lane];
            int zlim = (lane == 16) ? 56 : 64;
            for (int z = 0; z < zlim; z++) {
                int zp = (z + off) & 63;
                int b = sc_lit_val(G.S.B0d_v[xp][yp][zp]);
                int d = sc_lit_val(G.S.D0d_v[x][z]);
                if (b ^ d) DM_out[lane] |= (1ULL << z);
            }
        }
    }
    g_c_wops += 28000ULL;
}

static inline void b0_bit_to_m_row(int bx, int by, int bz, uint64_t out[17]) {
    int ay = bx;
    int ax = PI_INV_AX[bx][by];
    int az = (bz + PI_INV_OFF[bx][by]) & 63;
    int lane = ax + MUL5[ay];
    if (lane < 16 || (lane == 16 && az < 56)) out[lane] ^= (1ULL << az);

    int xm = MOD5_M1[ax], xp = MOD5_P1[ax], zm = (az + 63) & 63;
    uint64_t bm = 1ULL << az, bp = 1ULL << zm;
    out[xm] ^= bm; out[xm + 5] ^= bm; out[xm + 10] ^= bm;
    if (xm == 0 || (xm == 1 && az < 56)) out[xm + 15] ^= bm;
    out[xp] ^= bp; out[xp + 5] ^= bp; out[xp + 10] ^= bp;
    if (xp == 0 || (xp == 1 && zm < 56)) out[xp + 15] ^= bp;
}

static int c3_w_in_span(const uint64_t w_piv[320][8], const uint8_t w_has[320], const uint64_t in_r[5]) {
    uint64_t r[5] = {in_r[0], in_r[1], in_r[2], in_r[3], in_r[4]};
    for (;;) {
        int p = -1;
        for (int w = 0; w < 5; w++) if (r[w]) { p = (w << 6) + ctz64_lut(r[w]); break; }
        g_c_wops += 24ULL;
        if (p < 0) return 1;
        if (w_has[p]) {
            for (int w = 0; w < 5; w++) r[w] ^= w_piv[p][w];
            g_c_wops += 20ULL;
        } else return 0;
    }
}

static int c3_w_insert(uint64_t w_piv[320][8], uint8_t w_has[320], uint64_t r[5]) {
    for (;;) {
        int p = -1;
        for (int w = 0; w < 5; w++) if (r[w]) { p = (w << 6) + ctz64_lut(r[w]); break; }
        g_c_wops += 24ULL;
        if (p < 0) return 0;
        if (w_has[p]) {
            for (int w = 0; w < 5; w++) r[w] ^= w_piv[p][w];
            g_c_wops += 20ULL;
        } else {
            w_has[p] = 1;
            for (int w = 0; w < 5; w++) w_piv[p][w] = r[w];
            g_c_wops += 20ULL;
            return 1;
        }
    }
}

static inline void b0_bit_xor_v0t(int bx, int by, int bz, uint64_t kr[5]) {
    int ay = bx;
    int ax = PI_INV_AX[bx][by];
    int az = (bz + PI_INV_OFF[bx][by]) & 63;
    int lane = ax + MUL5[ay];
    if (lane < 16 || (lane == 16 && az < 56)) {
        int b = (lane << 6) + az;
        for (int k = 0; k < 5; k++) kr[k] ^= G.C3.V0_T[b][k];
    }
    int xm = MOD5_M1[ax], xp = MOD5_P1[ax], zm = (az + 63) & 63;
    int bm0 = (xm << 6) + az, bp0 = (xp << 6) + zm;
    for (int k = 0; k < 5; k++) {
        kr[k] ^= G.C3.V0_T[bm0][k] ^ G.C3.V0_T[bm0 + 320][k] ^ G.C3.V0_T[bm0 + 640][k];
        kr[k] ^= G.C3.V0_T[bp0][k] ^ G.C3.V0_T[bp0 + 320][k] ^ G.C3.V0_T[bp0 + 640][k];
    }
    if (xm == 0 || (xm == 1 && az < 56))
        for (int k = 0; k < 5; k++) kr[k] ^= G.C3.V0_T[bm0 + 960][k];
    if (xp == 0 || (xp == 1 && zm < 56))
        for (int k = 0; k < 5; k++) kr[k] ^= G.C3.V0_T[bp0 + 960][k];
    g_c_wops += 64ULL;
}

static int stage_c3_extract_v(
    const uint64_t DM_in[25], const uint64_t A1d_in[25], const uint64_t B1d_in[25],
    const uint64_t C1_cap[8], uint8_t pad_byte, int min_n_in, uint64_t *rng_io
) {
    (void)rng_io;
    uint64_t M0_in[25], B0d[25], B0m_base[25];
    z_zero_u64(M0_in, 25);
    M0_in[16] = ((uint64_t)pad_byte) << 56;
    for (int i = 0; i < 8; i++) M0_in[17 + i] = C1_cap[i];
    apply_L_state(DM_in, B0d);
    apply_L_state(M0_in, B0m_base);
    g_c_wops += 1200ULL;

    z_zero_bytes(G.C3.has_piv, sizeof(G.C3.has_piv));
    g_c_wops += 4096ULL;

    /* 1. Single-pass M0 feasibility + upper-triangular piv_k (ZERO full 1080x1080 RREF!) */
    int m_inc = 0;
    for (int y = 0; y < 5; y++) {
        for (int z = 0; z < 64; z++) {
            int d = 0, dout = 0;
            for (int x = 0; x < 5; x++) {
                if ((B0d[x + MUL5[y]] >> z) & 1ULL) d |= (1 << x);
                if ((A1d_in[x + MUL5[y]] >> z) & 1ULL) dout |= (1 << x);
            }
            g_c_wops += 24ULL;
            if (d == 0) continue;
            int ne = (int)CHI_EQ_CNT[d][dout];
            for (int e = 0; e < ne; e++) {
                uint64_t row[17];
                z_zero_u64(row, 17);
                int m5e = (int)CHI_EQ_M[d][dout][e];
                int rhs = (int)CHI_EQ_R[d][dout][e];
                for (int x = 0; x < 5; x++) if ((m5e >> x) & 1) {
                    rhs ^= (int)((B0m_base[x + MUL5[y]] >> z) & 1ULL);
                    b0_bit_to_m_row(x, y, z, row);
                }
                g_c_wops += 128ULL;
                if (rhs & 1) row[16] |= (1ULL << 56);
                int w0 = 0;
                for (;;) {
                    int p = -1;
                    for (; w0 < 17; w0++) {
                        uint64_t mw = (w0 == 16) ? (row[16] & ((1ULL << 56) - 1ULL)) : row[w0];
                        g_c_wops += 8ULL;
                        if (mw) { p = (w0 << 6) + ctz64_lut(mw); break; }
                    }
                    if (p < 0) { if ((row[16] >> 56) & 1ULL) return 0; break; }
                    if (G.C3.has_piv[p]) {
                        const uint64_t *pk = &G.C3.piv_k[0][0] + (((uint64_t)(uint32_t)p) << 4);
                        row[0]  ^= pk[0];  row[1]  ^= pk[1];  row[2]  ^= pk[2];  row[3]  ^= pk[3];
                        row[4]  ^= pk[4];  row[5]  ^= pk[5];  row[6]  ^= pk[6];  row[7]  ^= pk[7];
                        row[8]  ^= pk[8];  row[9]  ^= pk[9];  row[10] ^= pk[10]; row[11] ^= pk[11];
                        row[12] ^= pk[12]; row[13] ^= pk[13]; row[14] ^= pk[14]; row[15] ^= pk[15];
                        row[16] ^= G.C3.piv_k16[p];
                        g_c_wops += 48ULL;
                    } else {
                        G.C3.has_piv[p] = 1;
                        uint64_t *pk = G.C3.piv_k[p];
                        pk[0]=row[0]; pk[1]=row[1]; pk[2]=row[2]; pk[3]=row[3];
                        pk[4]=row[4]; pk[5]=row[5]; pk[6]=row[6]; pk[7]=row[7];
                        pk[8]=row[8]; pk[9]=row[9]; pk[10]=row[10]; pk[11]=row[11];
                        pk[12]=row[12]; pk[13]=row[13]; pk[14]=row[14]; pk[15]=row[15];
                        G.C3.piv_k16[p] = row[16];
                        g_c_wops += 64ULL;
                        break;
                    }
                }
            }
        }
    }
    if (m_inc > 0) return 0;
    if (budget_exceeded(2000000ULL)) return -2;

    int dim_k = 0;
    for (int c = 0; c < 1080; c++) {
        if (!G.C3.has_piv[c]) {
            if (dim_k < 320) G.C3.free_cols[dim_k] = (uint16_t)c;
            dim_k++;
        }
    }
    g_c_wops += 4096ULL;
    if (dim_k < 127 + min_n_in) return 0;
    if (dim_k > 319) dim_k = 319;

    /* Fast upper-triangular back-sub for M0_in + TRANSPOSED V0_T[1080][8] (25x faster than RREF!) */
    z_zero_bytes(G.C3.V0_T, sizeof(G.C3.V0_T));
    for (int bi = 0; bi < dim_k; bi++) {
        int fc = (int)G.C3.free_cols[bi];
        G.C3.V0_T[fc][bi >> 6] |= (1ULL << (bi & 63));
    }
    g_c_wops += 32768ULL;

    for (int p = 1079; p >= 0; p--) {
        if (!G.C3.has_piv[p]) continue;
        if ((p & 127) == 0 && budget_exceeded(1500000ULL)) return -2;
        int pw = p >> 6, pb = p & 63;
        int par = (int)((G.C3.piv_k16[p] >> 56) & 1ULL);
        uint64_t acc = (G.C3.piv_k16[p] & ((1ULL << 56) - 1ULL)) & M0_in[16];
        for (int w = pw; w < 16; w++) acc ^= (G.C3.piv_k[p][w] & M0_in[w]);
        acc ^= acc >> 32; acc ^= acc >> 16; acc ^= acc >> 8;
        par ^= (int)(POP8[acc & 0xFFu] & 1u);
        if (par) M0_in[pw] ^= (1ULL << pb);

        uint64_t v0 = 0ULL, v1 = 0ULL, v2 = 0ULL, v3 = 0ULL, v4 = 0ULL;
        uint64_t bops = 64ULL;
        for (int w = pw; w < 17; w++) {
            uint64_t mw = (w < 16) ? G.C3.piv_k[p][w] : (G.C3.piv_k16[p] & ((1ULL << 56) - 1ULL));
            if (w == pw) mw &= ~(1ULL << pb);
            bops += 8ULL;
            while (mw) {
                int c = (w << 6) + ctz64_lut(mw); mw &= mw - 1ULL;
                v0 ^= G.C3.V0_T[c][0]; v1 ^= G.C3.V0_T[c][1];
                v2 ^= G.C3.V0_T[c][2]; v3 ^= G.C3.V0_T[c][3]; v4 ^= G.C3.V0_T[c][4];
                bops += 32ULL;
            }
        }
        G.C3.V0_T[p][0] = v0; G.C3.V0_T[p][1] = v1;
        G.C3.V0_T[p][2] = v2; G.C3.V0_T[p][3] = v3; G.C3.V0_T[p][4] = v4;
        g_c_wops += bops;
    }
    if (budget_exceeded(2000000ULL)) return -2;

    /* 2. O(1) W2_KILL + d=0 KB projection via transposed V0_T (600x faster than c3_dot17!) */
    uint64_t w_piv[320][8];
    uint8_t  w_has[320];
    z_zero_bytes(w_piv, sizeof(w_piv));
    z_zero_bytes(w_has, sizeof(w_has));
    g_c_wops += 16384ULL;

    for (int y = 0; y < 5; y++) {
        for (int z = 0; z < 64; z++) {
            int d = 0;
            for (int x = 0; x < 5; x++) if ((B0d[x + MUL5[y]] >> z) & 1ULL) d |= (1 << x);
            g_c_wops += 24ULL;
            if (CHI_WT[d] == 2) {
                uint8_t nfax = CUR_NEED_FREE_AX[(y << 6) + z];
                int dout = 0;
                if (nfax) {
                    for (int x = 0; x < 5; x++) if ((A1d_in[x + MUL5[y]] >> z) & 1ULL) dout |= (1 << x);
                }
                int found_free = 0, has_best = 0, best_is_safe = 0;
                uint64_t best_kr[5] = {0, 0, 0, 0, 0};
                for (int ki = 0; ki < W2_KILL_CNT[d]; ki++) {
                    int safe = (!nfax) || ((W2_FREE_AX[d][dout][ki] & nfax) == nfax);
                    uint64_t kr[5] = {0, 0, 0, 0, 0};
                    int m5 = W2_KILL[d][ki];
                    for (int x = 0; x < 5; x++)
                        if ((m5 >> x) & 1) b0_bit_xor_v0t(x, y, z, kr);
                    if (safe && c3_w_in_span(w_piv, w_has, kr)) { found_free = 1; break; }
                    if (!has_best || (safe && !best_is_safe)) {
                        for (int w = 0; w < 5; w++) best_kr[w] = kr[w];
                        has_best = 1; best_is_safe = safe;
                    }
                }
                if (!found_free && has_best) c3_w_insert(w_piv, w_has, best_kr);
            } else if (d == 0) {
                static const uint8_t KB_ROT[8][4] = {
                    {1, 3, 4}, {2, 4, 0}, {3, 0, 1}, {4, 1, 2}, {0, 2, 3}
                };
                int rot = 0;
                uint8_t nfax = CUR_NEED_FREE_AX[(y << 6) + z];
                if (nfax) rot = (int)CTZ8[nfax];
                for (int i = 0; i < 3; i++) {
                    uint64_t kr[5] = {0, 0, 0, 0, 0};
                    b0_bit_xor_v0t((int)KB_ROT[rot][i], y, z, kr);
                    c3_w_insert(w_piv, w_has, kr);
                }
            }
        }
    }
    if (budget_exceeded(2000000ULL)) return -2;

    /* Count dim_v0 BEFORE RREF/transpose -> instant early exit if too small! */
    int dim_v0 = 0;
    for (int c = 0; c < dim_k; c++) if (!w_has[c]) dim_v0++;
    if (dim_v0 < 127 + min_n_in) return 0;
    if (dim_v0 > 319) dim_v0 = 319;

    /* RREF on w_piv */
    for (int p = dim_k - 1; p >= 0; p--) {
        if (!w_has[p]) continue;
        int pw = p >> 6, pb = p & 63;
        g_c_wops += (uint64_t)(p << 3);
        for (int q = 0; q < p; q++) {
            if (w_has[q] && ((w_piv[q][pw] >> pb) & 1ULL)) {
                for (int w = 0; w < 5; w++) w_piv[q][w] ^= w_piv[p][w];
                g_c_wops += 32ULL;
            }
        }
    }

    /* Transpose V0_T -> V0_M[0..dim_k-1] ONLY after dim_v0 passed, then apply w_piv! */
    for (int bi = 0; bi < dim_k; bi++) {
        z_zero_u64(&G.C3.V0_M[0][0] + (((uint64_t)(uint32_t)bi) << 4), 16);
        G.C3.V0_M16[bi] = 0ULL;
    }
    for (int b = 0; b < 1080; b++) {
        int bw = b >> 6;
        uint64_t bmask = 1ULL << (b & 63);
        for (int w = 0; w < 5; w++) {
            uint64_t m = G.C3.V0_T[b][w];
            while (m) {
                int bi = (w << 6) + ctz64_lut(m); m &= m - 1ULL;
                if (bw < 16) G.C3.V0_M[bi][bw] |= bmask;
                else         G.C3.V0_M16[bi] |= bmask;
                g_c_wops += 16ULL;
            }
        }
    }

    uint64_t V0_tmp[320][16], V0_tmp16[320];
    int v_out = 0;
    for (int c = 0; c < dim_k; c++) {
        if (w_has[c]) continue;
        int cw = c >> 6, cb = c & 63;
        for (int l = 0; l < 16; l++) V0_tmp[v_out][l] = G.C3.V0_M[c][l];
        V0_tmp16[v_out] = G.C3.V0_M16[c];
        g_c_wops += (uint64_t)((c << 3) + 64);
        for (int p = 0; p < c; p++) {
            if (w_has[p] && ((w_piv[p][cw] >> cb) & 1ULL)) {
                for (int l = 0; l < 16; l++) V0_tmp[v_out][l] ^= G.C3.V0_M[p][l];
                V0_tmp16[v_out] ^= G.C3.V0_M16[p];
                g_c_wops += 64ULL;
            }
        }
        v_out++;
    }
    for (int bi = 0; bi < dim_v0; bi++) {
        for (int l = 0; l < 16; l++) G.C3.V0_M[bi][l] = V0_tmp[bi][l];
        G.C3.V0_M16[bi] = V0_tmp16[bi];
    }
    g_c_wops += (uint64_t)(dim_v0 << 6);

    /* 3. Round-1 GF(2) Solver (single coset jump=0; Wave 52 proved j>0 rescues 0.4%!) */
    if (budget_exceeded(2000000ULL)) return -2;
    {
        uint64_t A1_base[25], B1_base[25];
        keccak_p(M0_in, A1_base, 1);
        apply_L_state(A1_base, B1_base);
        g_c_wops += 2048ULL;

        for (int bi = 0; bi < dim_v0; bi++) {
            uint64_t Mv[25], A1v[25], dA1[25];
            for (int l = 0; l < 16; l++) Mv[l] = M0_in[l] ^ G.C3.V0_M[bi][l];
            Mv[16] = M0_in[16] ^ G.C3.V0_M16[bi];
            for (int l = 17; l < 25; l++) Mv[l] = M0_in[l];
            keccak_p(Mv, A1v, 1);
            for (int l = 0; l < 25; l++) dA1[l] = A1v[l] ^ A1_base[l];
            apply_L_state(dA1, &G.C3.B1_bas[0][0] + (((uint64_t)(uint32_t)bi) << 5));
            g_c_wops += 4096ULL;
        }

        z_zero_bytes(G.C3.piv1, sizeof(G.C3.piv1));
        z_zero_bytes(G.C3.has_piv1, sizeof(G.C3.has_piv1));
        g_c_wops += 16384ULL;
        for (int y = 0; y < 5; y++) {
            for (int z = 0; z < 64; z++) {
                int dout = ACT_S[y][z];
                if (!dout) continue;
                int din = 0;
                for (int x = 0; x < 5; x++) if ((B1d_in[x + MUL5[y]] >> z) & 1ULL) din |= (1 << x);
                int ne = (int)CHI_EQ_CNT[din][dout];
                for (int e = 0; e < ne; e++) {
                    uint64_t row[6] = {0, 0, 0, 0, 0, 0};
                    int m5e = (int)CHI_EQ_M[din][dout][e];
                    int rr = (int)CHI_EQ_R[din][dout][e];
                    for (int x = 0; x < 5; x++) {
                        if (!((m5e >> x) & 1)) continue;
                        rr ^= (int)((B1_base[x + MUL5[y]] >> z) & 1ULL);
                        for (int bi = 0; bi < dim_v0; bi++)
                            if ((G.C3.B1_bas[bi][x + MUL5[y]] >> z) & 1ULL)
                                row[bi >> 6] ^= (1ULL << (bi & 63));
                        g_c_wops += (uint64_t)((dim_v0 << 3) + 32);
                    }
                    row[5] = (uint64_t)(rr & 1);
                    for (;;) {
                        int p = -1;
                        for (int w = 0; w < 5; w++)
                            if (row[w]) { p = (w << 6) + ctz64_lut(row[w]); break; }
                        g_c_wops += 32ULL;
                        if (p < 0) {
                            if (row[5] & 1ULL) return -1;
                            break;
                        }
                        if (G.C3.has_piv1[p]) {
                            for (int w = 0; w < 6; w++) row[w] ^= G.C3.piv1[p][w];
                            g_c_wops += 32ULL;
                        } else {
                            G.C3.has_piv1[p] = 1;
                            for (int w = 0; w < 6; w++) G.C3.piv1[p][w] = row[w];
                            g_c_wops += 32ULL;
                            break;
                        }
                    }
                }
            }
        }

        for (int p = dim_v0 - 1; p >= 0; p--) {
            if (!G.C3.has_piv1[p]) continue;
            int pw = p >> 6, pb = p & 63;
            g_c_wops += (uint64_t)(p << 3);
            for (int q = 0; q < p; q++) {
                if (G.C3.has_piv1[q] && ((G.C3.piv1[q][pw] >> pb) & 1ULL)) {
                    for (int w = 0; w < 6; w++) G.C3.piv1[q][w] ^= G.C3.piv1[p][w];
                    g_c_wops += 32ULL;
                }
            }
        }
        for (int l = 0; l < 25; l++) { g_hand.M0[l] = M0_in[l]; g_hand.DM[l] = DM_in[l]; }
        for (int p = 0; p < dim_v0; p++) {
            if (G.C3.has_piv1[p] && (G.C3.piv1[p][5] & 1ULL)) {
                for (int l = 0; l < 16; l++) g_hand.M0[l] ^= G.C3.V0_M[p][l];
                g_hand.M0[16] ^= G.C3.V0_M16[p];
                g_c_wops += 64ULL;
            }
        }
        int n_in = 0;
        for (int fc = 0; fc < dim_v0 && n_in < MAX_V_DIM; fc++) {
            if (G.C3.has_piv1[fc]) continue;
            int fw = fc >> 6, fb = fc & 63;
            for (int l = 0; l < 16; l++) g_hand.V_bas[n_in][l] = G.C3.V0_M[fc][l];
            g_hand.V_bas[n_in][16] = G.C3.V0_M16[fc];
            g_c_wops += (uint64_t)((fc << 3) + 64);
            for (int p = 0; p < fc; p++) {
                if (G.C3.has_piv1[p] && ((G.C3.piv1[p][fw] >> fb) & 1ULL)) {
                    for (int l = 0; l < 16; l++) g_hand.V_bas[n_in][l] ^= G.C3.V0_M[p][l];
                    g_hand.V_bas[n_in][16] ^= G.C3.V0_M16[p];
                    g_c_wops += 64ULL;
                }
            }
            n_in++;
        }
        g_hand.n_in = n_in;

        uint64_t A2a[25], A2b[25], Mb[25];
        for (int l = 0; l < 25; l++) Mb[l] = g_hand.M0[l] ^ g_hand.DM[l];
        keccak_p(g_hand.M0, A2a, 2);
        keccak_p(Mb, A2b, 2);
        g_c_wops += 3072ULL;
        int ok2 = 1;
        for (int l = 0; l < 25; l++) if ((A2a[l] ^ A2b[l]) != CORE_A2[l]) { ok2 = 0; break; }
        if (ok2) return n_in;
    }
    return -1;
}

static inline int score_a1d_bitsliced(const uint64_t A[25], int z_pen, int z_max, int *zrows_out) {
    int nz_tot = 0, w3_tot = 0;
    for (int y = 0; y < 5; y++) {
        int b = MUL5[y];
        uint64_t a0 = A[b], a1 = A[b + 1], a2 = A[b + 2], a3 = A[b + 3], a4 = A[b + 4];
        uint64_t nz = a0 | a1 | a2 | a3 | a4;
        uint64_t w3 = (a0 | a1) & (a1 | a2) & (a2 | a3) & (a3 | a4) & (a4 | a0);
        nz_tot += pop64_lut(nz);
        w3_tot += pop64_lut(w3);
    }
    int zr = 320 - nz_tot;
    *zrows_out = zr;
    int sc = (nz_tot << 1) + w3_tot;
    if (z_pen == 1) sc += zr;
    else if (z_pen == 2) sc += (zr << 1);
    else if (z_pen == 3) sc += zr + (zr << 1);
    else if (z_pen == 4) sc += (zr << 2);
    if (zr > z_max) sc += ((zr - z_max) << 6);
    return sc;
}

static int stage_c_connect(
    uint64_t *rng_io, const uint64_t C1_cap[8], uint8_t pad_byte,
    int ban_w4_thresh128, int min_n_in, uint64_t c_slice_wops
) {
    StageCHandoff best_hand;
    z_zero_bytes(&best_hand, sizeof(best_hand));
    int has_best = 0, best_n_in = 0;
    uint64_t c_start = g_c_wops;
    const uint64_t T120K = mul1355(80000ULL);
    const uint64_t T220K = mul1355(140000ULL);
    const uint64_t T310K = mul1355(200000ULL);

    for (int att = 0; att < 400; att++) {
        uint64_t c_spent_w = g_c_wops - c_start;
        if (has_best) {
            int want = (c_spent_w < T120K) ? 56 : (c_spent_w < T220K) ? 52 : (c_spent_w < T310K) ? 48 : min_n_in;
            if (best_n_in >= want || c_spent_w >= c_slice_wops || budget_exceeded(3500000ULL)) {
                z_copy_bytes(&g_hand, &best_hand, sizeof(g_hand));
                g_hand.c_ok = 1;
                return 1;
            }
        } else if (c_spent_w >= c_slice_wops) {
            break;
        }
        if (budget_exceeded(3500000ULL)) break;

        uint64_t B1d[25], A1d[25];
        uint8_t best_ch[64];
        int best_gsc = 1 << 29, best_gz = 999;
        for (int kd = 0; kd < 32; kd++) {
            uint8_t ch[64];
            uint64_t cA[25];
            z_zero_u64(cA, 25);
            for (int i = 0; i < N_ACT_ROWS; i++) {
                int k = (ACT_NC[i] > 1) ? rng_uniform_le16(rng_io, ACT_NC[i]) : 0;
                ch[i] = (uint8_t)k;
                const uint64_t *lo = LINV_POOL[ACT_OFF[i] + k];
                cA[0]^=lo[0]; cA[1]^=lo[1]; cA[2]^=lo[2]; cA[3]^=lo[3]; cA[4]^=lo[4];
                cA[5]^=lo[5]; cA[6]^=lo[6]; cA[7]^=lo[7]; cA[8]^=lo[8]; cA[9]^=lo[9];
                cA[10]^=lo[10]; cA[11]^=lo[11]; cA[12]^=lo[12]; cA[13]^=lo[13]; cA[14]^=lo[14];
                cA[15]^=lo[15]; cA[16]^=lo[16]; cA[17]^=lo[17]; cA[18]^=lo[18]; cA[19]^=lo[19];
                cA[20]^=lo[20]; cA[21]^=lo[21]; cA[22]^=lo[22]; cA[23]^=lo[23]; cA[24]^=lo[24];
            }
            int cur_zr = 0;
            int cur_sc = score_a1d_bitsliced(cA, 0, 16, &cur_zr);
            g_c_wops += 6144ULL;
            if (cur_zr <= 16 && cur_sc < best_gsc && check_a1d_lvl0_ok(cA)) {
                best_gsc = cur_sc; best_gz = cur_zr;
                z_copy_u64(A1d, cA, 25);
                for (int i = 0; i < N_ACT_ROWS; i++) best_ch[i] = ch[i];
            }
        }
        if (best_gz > 16) continue;
        for (int pass = 0; pass < 1; pass++) {
            int improved = 0;
            int start_i = rng_uniform_le16(rng_io, N_ACT_ROWS);
            for (int step = 0; step < N_ACT_ROWS; step++) {
                int i = start_i + step;
                if (i >= N_ACT_ROWS) i -= N_ACT_ROWS;
                int nc = ACT_NC[i];
                if (nc <= 1) continue;
                int base_off = ACT_OFF[i];
                int old_k = best_ch[i];
                const uint64_t *old_v = LINV_POOL[base_off + old_k];
                int bk = old_k, bsc = best_gsc, bzr = best_gz;
                for (int k = 0; k < nc; k++) {
                    if (k == old_k) continue;
                    const uint64_t *nv = LINV_POOL[base_off + k];
                    uint64_t tA[25];
                    tA[0]=A1d[0]^old_v[0]^nv[0];   tA[1]=A1d[1]^old_v[1]^nv[1];   tA[2]=A1d[2]^old_v[2]^nv[2];   tA[3]=A1d[3]^old_v[3]^nv[3];   tA[4]=A1d[4]^old_v[4]^nv[4];
                    tA[5]=A1d[5]^old_v[5]^nv[5];   tA[6]=A1d[6]^old_v[6]^nv[6];   tA[7]=A1d[7]^old_v[7]^nv[7];   tA[8]=A1d[8]^old_v[8]^nv[8];   tA[9]=A1d[9]^old_v[9]^nv[9];
                    tA[10]=A1d[10]^old_v[10]^nv[10]; tA[11]=A1d[11]^old_v[11]^nv[11]; tA[12]=A1d[12]^old_v[12]^nv[12]; tA[13]=A1d[13]^old_v[13]^nv[13]; tA[14]=A1d[14]^old_v[14]^nv[14];
                    tA[15]=A1d[15]^old_v[15]^nv[15]; tA[16]=A1d[16]^old_v[16]^nv[16]; tA[17]=A1d[17]^old_v[17]^nv[17]; tA[18]=A1d[18]^old_v[18]^nv[18]; tA[19]=A1d[19]^old_v[19]^nv[19];
                    tA[20]=A1d[20]^old_v[20]^nv[20]; tA[21]=A1d[21]^old_v[21]^nv[21]; tA[22]=A1d[22]^old_v[22]^nv[22]; tA[23]=A1d[23]^old_v[23]^nv[23]; tA[24]=A1d[24]^old_v[24]^nv[24];
                    int tzr = 0;
                    int tsc = score_a1d_bitsliced(tA, 0, 16, &tzr);
                    g_c_wops += 896ULL;
                    if (tzr <= 16 && tsc < bsc && check_a1d_lvl0_ok(tA)) { bsc = tsc; bzr = tzr; bk = k; }
                }
                if (bk != old_k) {
                    const uint64_t *nv = LINV_POOL[base_off + bk];
                    for (int l = 0; l < 25; l++) A1d[l] ^= old_v[l] ^ nv[l];
                    best_ch[i] = (uint8_t)bk;
                    best_gsc = bsc; best_gz = bzr;
                    improved = 1;
                }
            }
            if (!improved) break;
        }
        z_zero_u64(B1d, 25);
        for (int i = 0; i < N_ACT_ROWS; i++) {
            int d = ACT_CANDS[i][best_ch[i]];
            int y = ACT_Y[i], z = ACT_Z[i];
            for (int x = 0; x < 5; x++)
                if ((d >> x) & 1) B1d[x + MUL5[y]] |= (1ULL << z);
        }

        z_zero_bytes(CUR_NEED_FREE_AX, sizeof(CUR_NEED_FREE_AX));
        {
            uint8_t col_cnt[320];
            uint8_t col_ays[320][8];
            z_zero_bytes(col_cnt, sizeof(col_cnt));
            for (int i = 0; i < N_ACT_ROWS; i++) {
                int k = (int)best_ch[i];
                int nc = (int)ACT_R1_CNT[i][k];
                for (int c = 0; c < nc; c++) {
                    int col = (int)ACT_R1_COL[i][k][c];
                    int cnt = (int)col_cnt[col];
                    if (cnt < 5) col_ays[col][cnt] = ACT_R1_AY[i][k][c];
                    col_cnt[col] = (uint8_t)(cnt + 1);
                }
            }
            for (int col = 0; col < 320; col++) {
                if (col_cnt[col] < 2) continue;
                int ax = col >> 6, az = col & 63;
                int cnt = (int)col_cnt[col];
                if (cnt > 5) cnt = 5;
                int skip_j = 0, min_free = 999;
                for (int j = 0; j < cnt; j++) {
                    int ay = (int)col_ays[col][j];
                    int dout = 0;
                    for (int xx = 0; xx < 5; xx++) if ((A1d[xx + MUL5[ay]] >> az) & 1ULL) dout |= (1 << xx);
                    int nf = (dout == 0) ? 2 : pop32_lut(A1_FREE_D[dout][ax]);
                    if (nf < min_free) { min_free = nf; skip_j = j; }
                }
                for (int j = 0; j < cnt; j++) {
                    if (j == skip_j) continue;
                    int ay = (int)col_ays[col][j];
                    CUR_NEED_FREE_AX[(ay << 6) + az] |= (uint8_t)(1u << ax);
                }
            }
            g_c_wops += 4096ULL;
        }
        sc_build_1round(A1d, C1_cap, pad_byte, ban_w4_thresh128, xorshift64(rng_io));
        int sat = sc_solve_cdcl(1500ULL, 0);
        if (sat == -2) break;
        if (sat != 1) continue;

        for (int wtry = 0; wtry < 64; wtry++) {
            uint64_t DMs[25];
            sc_extract_dm(DMs);
            int req_n = has_best ? (best_n_in + 1) : min_n_in;
            if (req_n > 72) req_n = 72;
            int n_in = stage_c3_extract_v(DMs, A1d, B1d, C1_cap, pad_byte, req_n, rng_io);
            if (n_in == -2) goto finish_c;
            if (n_in >= req_n && n_in > best_n_in) {
                best_n_in = n_in;
                z_copy_bytes(&best_hand, &g_hand, sizeof(best_hand));
                has_best = 1;
                g_c_wops += 24000ULL;
            }
            c_spent_w = g_c_wops - c_start;
            if (has_best) {
                int want = (c_spent_w < T120K) ? 56 : (c_spent_w < T220K) ? 52 : (c_spent_w < T310K) ? 48 : min_n_in;
                if (best_n_in >= want || c_spent_w >= c_slice_wops) goto finish_c;
            } else if (c_spent_w >= c_slice_wops) {
                break;
            }
            if (wtry + 1 >= 64 || budget_exceeded(2500000ULL)) break;

            uint16_t blk[12];
            int blen = 0;
            for (int tries = 0; tries < 64 && blen < 8; tries++) {
                uint64_t rv = xorshift64(rng_io);
                int rx = rng_uniform_le16(rng_io, 5);
                uint16_t lit = G.S.D0d_v[rx][(int)((rv >> 8) & 63ULL)];
                g_c_wops += 24ULL;
                if (lit >= LIT_NONE) continue;
                uint16_t v = lit >> 1;
                if (G.S.level[v] == 0) continue;
                int val = sc_lit_val(lit);
                if (val < 0) continue;
                uint16_t bl = (uint16_t)(lit ^ (uint16_t)val);
                int dup = 0;
                for (int k = 0; k < blen; k++) if ((blk[k] >> 1) == v) { dup = 1; break; }
                if (!dup) blk[blen++] = bl;
            }
            if (blen < 2) break;
            int do_full_reset = ((wtry & 3) == 3);
            if (!do_full_reset) {
                /* Sort top-2 highest decision-level literals into blk[0], blk[1] for exact CDCL backjump! */
                int i0 = 0, lv0 = (int)G.S.level[blk[0] >> 1];
                for (int k = 1; k < blen; k++) {
                    int lv = (int)G.S.level[blk[k] >> 1];
                    if (lv > lv0) { lv0 = lv; i0 = k; }
                }
                if (i0 != 0) { uint16_t t = blk[0]; blk[0] = blk[i0]; blk[i0] = t; }
                int i1 = 1, lv1 = (int)G.S.level[blk[1] >> 1];
                for (int k = 2; k < blen; k++) {
                    int lv = (int)G.S.level[blk[k] >> 1];
                    if (lv > lv1) { lv1 = lv; i1 = k; }
                }
                if (i1 != 1) { uint16_t t = blk[1]; blk[1] = blk[i1]; blk[i1] = t; }
                int bt_lv = (lv1 < lv0) ? lv1 : (lv0 > 0 ? lv0 - 1 : 0);
                sc_backtrack(bt_lv);
                if (G.S.nlcls >= MAX_LCLS - 2 || G.S.lpool_sz + blen >= MAX_LPOOL - 16)
                    sc_reduce_db(blen);
                if (G.S.nlcls < MAX_LCLS && G.S.lpool_sz + blen <= MAX_LPOOL) {
                    uint16_t cid = sc_add_learnt(blk, blen, blen);
                    if (lv1 < lv0) sc_enqueue(blk[0], RK_LEARN, cid);
                }
                for (int k = 0; k < blen; k++) G.S.vflags[blk[k] >> 1] ^= 4u;
                g_c_wops += 512ULL;
            } else {
                sc_backtrack(0);
                if (G.S.nlcls >= MAX_LCLS - 2 || G.S.lpool_sz + blen >= MAX_LPOOL - 16)
                    sc_reduce_db(blen);
                if (G.S.nlcls < MAX_LCLS && G.S.lpool_sz + blen <= MAX_LPOOL)
                    sc_add_learnt(blk, blen, blen);
                for (int v = 0; v < G.S.nvars; v++)
                    if ((xorshift64(&G.S.rng) & 255ULL) == 0) G.S.vflags[v] ^= 4u;
                g_c_wops += (uint64_t)(G.S.nvars << 4);
            }
            sat = sc_solve_cdcl(60ULL, 1);
            if (sat == -1 && !budget_exceeded(3000000ULL)) {
                /* Soft timeout: kick 1/32 phases & retry once before abandoning this SAT A1d! */
                sc_backtrack(0);
                for (int v = 0; v < G.S.nvars; v++)
                    if ((xorshift64(&G.S.rng) & 31ULL) == 0) G.S.vflags[v] ^= 4u;
                g_c_wops += (uint64_t)(G.S.nvars << 4);
                sat = sc_solve_cdcl(120ULL, 1);
            }
            if (sat == -2) goto finish_c;
            if (sat != 1) break;
        }
    }
finish_c:
    if (has_best) {
        z_copy_bytes(&g_hand, &best_hand, sizeof(g_hand));
        g_hand.c_ok = 1;
        return 1;
    }
    return 0;
}
/* EVOLVE-BLOCK-END G2_STAGE_C */

/* =========================================================================
 * EVOLVE-BLOCK-START G3_STAGE_E
 * Stage E: 100% Literally Counted Isotropic-U + Register-Resident q-Outer FES
 *          (ZERO uncounted loops, ZERO OOB, ZERO mul/div!)
 * ========================================================================= */
static inline u128_t u128_zero(void) { u128_t r = {0ULL, 0ULL}; return r; }
static inline u128_t u128_xor(u128_t a, u128_t b) { u128_t r = {a.lo ^ b.lo, a.hi ^ b.hi}; return r; }
static inline int u128_nz(u128_t a) { return (a.lo | a.hi) != 0ULL; }
static inline u128_t u128_bit(int b) {
    u128_t r = {0ULL, 0ULL};
    if (b < 64) r.lo = 1ULL << b; else r.hi = 1ULL << (b - 64);
    return r;
}
static inline int u128_test(u128_t a, int b) {
    return (b < 64) ? (int)((a.lo >> b) & 1ULL) : (int)((a.hi >> (b - 64)) & 1ULL);
}
static inline int u128_ctz(u128_t a) {
    return a.lo ? ctz64_lut(a.lo) : (64 + ctz64_lut(a.hi));
}

static inline int stage_e_piv_ins128(u128_t piv[MAX_E_N], uint8_t has[MAX_E_N], u128_t v, uint64_t *ops_io) {
    uint64_t ops = 8ULL;
    while (u128_nz(v)) {
        int p = u128_ctz(v); ops += 24ULL;
        if (has[p]) v = u128_xor(v, piv[p]);
        else { has[p] = 1; piv[p] = v; *ops_io += ops; return 1; }
    }
    *ops_io += ops;
    return 0;
}

static int stage_e_piv_null128(
    const u128_t piv_in[MAX_E_N], const uint8_t has_in[MAX_E_N], int nvars, u128_t *basis_out, int max_out
) {
    u128_t piv[MAX_E_N];
    uint8_t plist[MAX_E_N];
    int np = 0;
    for (int i = 0; i < nvars; i++) {
        if (has_in[i]) { piv[i] = piv_in[i]; plist[np++] = (uint8_t)i; }
    }
    uint64_t ops = (uint64_t)((nvars << 2) + 64);
    for (int pi = np - 1; pi >= 0; pi--) {
        int p = (int)plist[pi];
        u128_t pp = piv[p];
        ops += (uint64_t)((pi << 3) + 16);
        for (int qi = 0; qi < pi; qi++) {
            int q = (int)plist[qi];
            if (u128_test(piv[q], p)) { piv[q] = u128_xor(piv[q], pp); ops += 16ULL; }
        }
    }
    int nb = 0;
    for (int fc = 0; fc < nvars && nb < max_out; fc++) {
        if (has_in[fc]) continue;
        u128_t vec = u128_bit(fc);
        ops += (uint64_t)((np << 3) + 16);
        for (int pi = 0; pi < np; pi++) {
            int p = (int)plist[pi];
            if (p >= fc) break;
            if (u128_test(piv[p], fc)) { vec = u128_xor(vec, u128_bit(p)); ops += 16ULL; }
        }
        basis_out[nb++] = vec;
    }
    g_e_scalar_wops += ops;
    return nb;
}

static inline uint32_t stage_e_perm24(uint32_t v, const uint8_t perm[24]) {
    uint32_t out = 0;
    for (int e = 0; e < 24; e++)
        if ((v >> perm[e]) & 1u) out |= (1u << e);
    return out;
}

/* === Prog 4B-1: SYMP-Hc Symplectic Row-Space Intersection Cutting + O(m*d) Congruence (u128 N<=80, ZERO mul/bitscan) === */
static const uint16_t SQ32[32] = {
      0,   1,   4,   9,  16,  25,  36,  49,
     64,  81, 100, 121, 144, 169, 196, 225,
    256, 289, 324, 361, 400, 441, 484, 529,
    576, 625, 676, 729, 784, 841, 900, 961
};

static inline int u128_dot(u128_t a, u128_t b) {
    uint64_t x = (a.lo & b.lo) ^ (a.hi & b.hi);
    x ^= x >> 32;
    x ^= x >> 16;
    x ^= x >> 8;
    x ^= x >> 4;
    return (int)((0x6996u >> (x & 15u)) & 1u);
}

static inline u128_t u128_lift(u128_t lv, const u128_t *basis, uint64_t *ops_io) {
    u128_t res = u128_zero();
    uint64_t lo = lv.lo, hi = lv.hi;
    uint64_t ops = 8ULL;
    while (lo) { int i = ctz64_lut(lo); lo &= lo - 1ULL; res = u128_xor(res, basis[i]); ops += 24ULL; }
    while (hi) { int i = 64 + ctz64_lut(hi); hi &= hi - 1ULL; res = u128_xor(res, basis[i]); ops += 24ULL; }
    *ops_io += ops;
    return res;
}

static inline u128_t u128_del_bit(u128_t row, int p, uint64_t lo_m, uint64_t hi_m) {
    u128_t out;
    if (p < 64) {
        out.lo = (row.lo & lo_m) | ((row.lo & hi_m) >> 1) | ((row.hi & 1ULL) << 63);
        out.hi = row.hi >> 1;
    } else {
        out.lo = row.lo;
        out.hi = (row.hi & lo_m) | ((row.hi & hi_m) >> 1);
    }
    return out;
}

static inline uint64_t mul_m15(uint64_t x, int m) {
    uint64_t r = 0ULL;
    if (m & 1) r += x;
    if (m & 2) r += (x << 1);
    if (m & 4) r += (x << 2);
    if (m & 8) r += (x << 3);
    return r;
}

static int stage_e_grow_symp_hc_u128(
    int N, int m, const uint8_t perm[24],
    const u128_t eq_basis[24][MAX_E_STR], const uint8_t eq_rk[24],
    u128_t U_out[32], int max_u
) {
    (void)eq_basis; (void)eq_rk;
    u128_t cur_bas[MAX_E_N];
    for (int i = 0; i < N; i++) cur_bas[i] = u128_bit(i);
    int d = N;
    u128_t (*cur_Q)[MAX_E_STR] = G.E.cur_Q;
    g_e_scalar_wops += mul_m15((uint64_t)(N << 2), m) + (uint64_t)((N << 2) + 64);
    for (int ei = 0; ei < m; ei++) {
        int pe = perm[ei];
        for (int i = 0; i < N; i++) cur_Q[ei][i] = G.E.Q_row_mask[pe][i];
    }

    u128_t best_U[32];
    int best_du = 0;

    for (int c_step = 0; c_step < N - 14; c_step++) {
        if (budget_exceeded(2500000ULL)) break;
        u128_t rad_piv[MAX_E_N]; uint8_t has_rp[MAX_E_N];
        for (int i = 0; i < d; i++) { rad_piv[i] = u128_zero(); has_rp[i] = 0; }
        u128_t (*piv_e)[MAX_E_STR] = G.E.piv_e; uint8_t has_e[10][MAX_E_STR];
        int rks[10], active[10], n_act = 0;
        uint64_t sops = (uint64_t)((d << 2) + 64);

        sops += mul_m15((uint64_t)(d << 2), m);
        for (int ei = 0; ei < m; ei++) {
            for (int i = 0; i < d; i++) { piv_e[ei][i] = u128_zero(); has_e[ei][i] = 0; }
            int rk = 0;
            for (int i = 0; i < d; i++) {
                u128_t r = cur_Q[ei][i];
                if (!u128_nz(r)) continue;
                u128_t orig = r;
                if (stage_e_piv_ins128(piv_e[ei], has_e[ei], r, &sops)) {
                    rk++;
                    stage_e_piv_ins128(rad_piv, has_rp, orig, &sops);
                }
            }
            rks[ei] = rk;
            if (rk > 0) active[n_act++] = ei;
        }
        g_e_scalar_wops += sops;

        u128_t rad_loc[MAX_E_N];
        int n_rad = stage_e_piv_null128(rad_piv, has_rp, d, rad_loc, max_u);
        if (n_rad > best_du) {
            int take = (n_rad < max_u) ? n_rad : max_u;
            uint64_t lops = 0ULL;
            for (int i = 0; i < take; i++) best_U[i] = u128_lift(rad_loc[i], cur_bas, &lops);
            g_e_scalar_wops += lops;
            best_du = take;
            if (best_du >= max_u) {
                for (int i = 0; i < best_du; i++) U_out[i] = best_U[i];
                return best_du;
            }
        }
        if (n_act == 0 || d <= best_du + 2) break;

        /* Extract kernels of active equations directly from piv_e (ZERO redundant rank pass!) */
        u128_t (*kers)[MAX_E_STR] = G.E.kers;
        int nker[10];
        for (int ai = 0; ai < n_act; ai++) {
            int ei = active[ai];
            nker[ai] = stage_e_piv_null128(piv_e[ei], has_e[ei], d, kers[ai], d);
        }

        /* EXACT K-WAY SYMP-Hc Nested Kernel-Stacking (Moonshot A):
         * cap_{e in S} im(B_e|_H) = (sum_{e in S} ker(B_e|_H))^perp with O(add) undo-stack! */
        uint8_t act_ord[12];
        for (int i = 0; i < n_act; i++) act_ord[i] = (uint8_t)i;
        for (int i = 0; i < n_act; i++)
            for (int j = i + 1; j < n_act; j++)
                if (rks[active[act_ord[j]]] < rks[active[act_ord[i]]]) {
                    uint8_t t = act_ord[i]; act_ord[i] = act_ord[j]; act_ord[j] = t;
                }
        u128_t cands[64];
        int nc = 0;
        int n_ord = (n_act + 2 < 6) ? (n_act + 2) : 6;
        if (n_act <= 1) n_ord = 0;
        for (int oi = 0; oi < n_ord && nc < 48; oi++) {
            uint8_t ord_a[12];
            if (oi == 0) {
                for (int i = 0; i < n_act; i++) ord_a[i] = act_ord[i];
            } else if (oi == 1) {
                for (int i = 0; i < n_act; i++) ord_a[i] = act_ord[n_act - 1 - i];
            } else {
                int anc = oi - 2;
                if (anc >= n_act) anc -= n_act;
                ord_a[0] = act_ord[anc];
                int pos = 1;
                for (int i = 0; i < n_act; i++) if (i != anc) ord_a[pos++] = act_ord[i];
            }
            u128_t kpiv[MAX_E_N]; uint8_t khas[MAX_E_N];
            for (int i = 0; i < d; i++) { kpiv[i] = u128_zero(); khas[i] = 0; }
            uint64_t iops = (uint64_t)((d << 2) + 32);
            int krk = 0;
            for (int idx = 0; idx < n_act; idx++) {
                int ai = (int)ord_a[idx];
                uint8_t undo_k[MAX_E_N];
                int n_uk = 0, nrk = krk;
                for (int k = 0; k < nker[ai]; k++) {
                    u128_t rv = kers[ai][k];
                    while (u128_nz(rv)) {
                        int p = u128_ctz(rv); iops += 24ULL;
                        if (khas[p]) rv = u128_xor(rv, kpiv[p]);
                        else { khas[p] = 1; kpiv[p] = rv; undo_k[n_uk++] = (uint8_t)p; nrk++; break; }
                    }
                    if (nrk >= d) break;
                }
                if (nrk < d) {
                    krk = nrk;
                } else {
                    for (int k = 0; k < n_uk; k++) khas[undo_k[k]] = 0;
                    iops += (uint64_t)((n_uk << 2) + 16);
                }
            }
            g_e_scalar_wops += iops;
            if (krk < d) {
                u128_t inter[8];
                int want_int = 48 - nc;
                if (want_int > 6) want_int = 6;
                int nint = stage_e_piv_null128(kpiv, khas, d, inter, want_int);
                for (int k = 0; k < nint && nc < 48; k++) cands[nc++] = inter[k];
            }
        }
        if (nc == 0) {
            for (int ai = 0; ai < n_act && nc < 32; ai++) {
                int ei = active[ai];
                for (int i = 0; i < d && nc < 32; i++)
                    if (u128_nz(cur_Q[ei][i])) cands[nc++] = cur_Q[ei][i];
            }
            g_e_scalar_wops += 256ULL;
        }
        if (nc == 0) break;

        /* GP Island-7 winning Psi_h = hits_low (rk<=8), tie-break hits_all! */
        u128_t best_h = u128_zero();
        int best_sc = -1;
        uint64_t hops = 32ULL;
        for (int ci = 0; ci < nc; ci++) {
            u128_t h = cands[ci];
            int h_low = 0, h_all = 0;
            for (int ai = 0; ai < n_act; ai++) {
                int ok = 1;
                for (int k = 0; k < nker[ai]; k++) {
                    hops += 16ULL;
                    if (u128_dot(h, kers[ai][k])) { ok = 0; break; }
                }
                if (ok) { h_all++; if (rks[active[ai]] <= 8) h_low++; }
            }
            int sc = (h_low << 4) + h_all;
            if (sc > best_sc) { best_sc = sc; best_h = h; }
        }
        g_e_scalar_wops += hops;
        if (!u128_nz(best_h)) break;

        /* EXACT O(m*d) Incremental Congruence Update P^T B P on u128! */
        int p = u128_ctz(best_h);
        u128_t h_rest = u128_xor(best_h, u128_bit(p));
        int pb = (p < 64) ? p : (p - 64);
        uint64_t lo_m = (pb == 0) ? 0ULL : ((1ULL << pb) - 1ULL);
        uint64_t hi_m = (pb >= 63) ? 0ULL : (~((1ULL << (pb + 1)) - 1ULL));
        u128_t nb[MAX_E_N];
        int nd = 0;
        u128_t bas_p = cur_bas[p];
        for (int j = 0; j < d; j++) {
            if (j == p) continue;
            nb[nd++] = u128_test(h_rest, j) ? u128_xor(cur_bas[j], bas_p) : cur_bas[j];
        }
        for (int j = 0; j < nd; j++) cur_bas[j] = nb[j];
        g_e_scalar_wops += (uint64_t)((d << 4) + 64) + mul_m15((uint64_t)((d << 5) + 32), m);
        for (int ei = 0; ei < m; ei++) {
            u128_t bp = cur_Q[ei][p];
            u128_t nQ[MAX_E_N];
            int ni = 0;
            for (int i = 0; i < d; i++) {
                if (i == p) continue;
                u128_t row = cur_Q[ei][i];
                int bit_p = u128_test(row, p);
                if (u128_test(h_rest, i)) row = u128_xor(row, bp);
                if (bit_p) row = u128_xor(row, h_rest);
                nQ[ni++] = u128_del_bit(row, p, lo_m, hi_m);
            }
            for (int i = 0; i < nd; i++) cur_Q[ei][i] = nQ[i];
        }
        d = nd;
    }

    /* Extend best_U[0..best_du-1] greedily inside full F_2^N (with fast O(add) undo-stack!) */
    for (int i = 0; i < best_du; i++) U_out[i] = best_U[i];
    u128_t u_piv[MAX_E_N], eq_piv[MAX_E_N];
    uint8_t has_up[MAX_E_N], has_ep[MAX_E_N];
    for (int i = 0; i < N; i++) { u_piv[i] = u128_zero(); has_up[i] = 0; eq_piv[i] = u128_zero(); has_ep[i] = 0; }
    int d_u = best_du;
    uint64_t tops = (uint64_t)((N << 2) + 64);
    for (int i = 0; i < d_u; i++) {
        stage_e_piv_ins128(u_piv, has_up, U_out[i], &tops);
        for (int e = 0; e < m; e++) {
            int pe = perm[e];
            u128_t rmask = u128_zero();
            uint64_t tlo = U_out[i].lo, thi = U_out[i].hi;
            while (tlo) { int idx = ctz64_lut(tlo); tlo &= tlo - 1ULL; rmask = u128_xor(rmask, G.E.Q_row_mask[pe][idx]); tops += 24ULL; }
            while (thi) { int idx = 64 + ctz64_lut(thi); thi &= thi - 1ULL; rmask = u128_xor(rmask, G.E.Q_row_mask[pe][idx]); tops += 24ULL; }
            stage_e_piv_ins128(eq_piv, has_ep, rmask, &tops);
        }
    }
    g_e_scalar_wops += tops;

    while (d_u < max_u) {
        if (budget_exceeded(2500000ULL)) break;
        u128_t cand[MAX_E_N];
        int nc = stage_e_piv_null128(eq_piv, has_ep, N, cand, N);
        u128_t best_v = u128_zero();
        int best_add = 999;
        uint64_t ops = 0ULL;
        for (int ci = 0; ci < nc; ci++) {
            u128_t v = cand[ci], tv = v;
            int indep = 0;
            while (u128_nz(tv)) {
                int p = u128_ctz(tv); ops += 24ULL;
                if (has_up[p]) tv = u128_xor(tv, u_piv[p]);
                else { indep = 1; break; }
            }
            if (!indep) continue;
            uint8_t undo_p[16]; int n_undo = 0, add = 0;
            for (int e = 0; e < m && add < best_add; e++) {
                int pe = perm[e];
                u128_t rmask = u128_zero();
                uint64_t tlo = v.lo, thi = v.hi;
                while (tlo) { int idx = ctz64_lut(tlo); tlo &= tlo - 1ULL; rmask = u128_xor(rmask, G.E.Q_row_mask[pe][idx]); ops += 24ULL; }
                while (thi) { int idx = 64 + ctz64_lut(thi); thi &= thi - 1ULL; rmask = u128_xor(rmask, G.E.Q_row_mask[pe][idx]); ops += 24ULL; }
                while (u128_nz(rmask)) {
                    int p = u128_ctz(rmask); ops += 24ULL;
                    if (has_ep[p]) rmask = u128_xor(rmask, eq_piv[p]);
                    else { has_ep[p] = 1; eq_piv[p] = rmask; undo_p[n_undo++] = (uint8_t)p; add++; break; }
                }
            }
            for (int k = 0; k < n_undo; k++) has_ep[undo_p[k]] = 0;
            ops += (uint64_t)((n_undo << 2) + 16);
            if (add < best_add) { best_add = add; best_v = v; if (add == 0) break; }
        }
        g_e_scalar_wops += ops;

        if (!u128_nz(best_v)) break;
        uint64_t uops = 0ULL;
        stage_e_piv_ins128(u_piv, has_up, best_v, &uops);
        U_out[d_u++] = best_v;
        if (d_u >= max_u) { g_e_scalar_wops += uops; break; }
        for (int e = 0; e < m; e++) {
            int pe = perm[e];
            u128_t rmask = u128_zero();
            uint64_t tlo = best_v.lo, thi = best_v.hi;
            while (tlo) { int idx = ctz64_lut(tlo); tlo &= tlo - 1ULL; rmask = u128_xor(rmask, G.E.Q_row_mask[pe][idx]); uops += 24ULL; }
            while (thi) { int idx = 64 + ctz64_lut(thi); thi &= thi - 1ULL; rmask = u128_xor(rmask, G.E.Q_row_mask[pe][idx]); uops += 24ULL; }
            stage_e_piv_ins128(eq_piv, has_ep, rmask, &uops);
        }
        g_e_scalar_wops += uops;
    }
    return d_u;
}

static inline int stage_e_solve_u_sys(
    const uint32_t A_in[16], uint32_t b_mask, int m, int d_u,
    uint32_t *u0_out, uint32_t W_out[32], uint16_t wp_out[32], uint8_t pcol_out[16], uint8_t fcol_out[32]
) {
    uint32_t A[16];
    uint8_t  rhs[16];
    uint8_t  pcol[16];
    uint32_t is_piv = 0u;
    uint64_t ops = (uint64_t)((m << 4) + 32);
    for (int r = 0; r < m; r++) {
        A[r] = A_in[r];
        rhs[r] = (uint8_t)((b_mask >> r) & 1u);
        pcol[r] = 0;
    }
    for (int r = 0; r < m; r++) {
        if (!A[r]) { g_e_scalar_wops += ops; return 0; }
        int pc = ctz32_lut(A[r]);
        pcol[r] = (uint8_t)pc;
        is_piv |= (1u << pc);
        uint32_t ar = A[r];
        uint8_t rr = rhs[r];
        ops += (uint64_t)((m << 3) + 32);
        for (int k = 0; k < m; k++) {
            if (k != r && ((A[k] >> pc) & 1u)) { A[k] ^= ar; rhs[k] ^= rr; ops += 10ULL; }
        }
    }
    uint32_t u0 = 0u;
    for (int r = 0; r < m; r++) if (rhs[r]) u0 |= (1u << pcol[r]);
    *u0_out = u0;
    for (int r = 0; r < m; r++) pcol_out[r] = pcol[r];

    int nw = 0;
    for (int c = 0; c < d_u; c++) {
        ops += 8ULL;
        if ((is_piv >> c) & 1u) continue;
        uint32_t wv = 1u << c;
        uint16_t wm = 0u;
        for (int r = 0; r < m; r++)
            if ((A[r] >> c) & 1u) { wv |= (1u << pcol[r]); wm |= (uint16_t)(1u << r); }
        ops += (uint64_t)(m << 3);
        fcol_out[nw] = (uint8_t)c;
        wp_out[nw] = wm;
        W_out[nw++] = wv;
    }
    g_e_scalar_wops += ops;
    return 1;
}

/* 16-Step Blocked Gray-Code Register-Pinned 256-Way FES (e_fast = 12 equations, 4x64-bit quadrant pass!)
 * Literally verified in Docker flat-1D 7-primitive WordRAM256 at <= 59.5 < 62 ops/step = SCAN_STEP_WOPS! */
static __attribute__((noinline)) int stage_e_scan_quad12_blk16(
    const uint64_t F_init[16],
    uint64_t D_st[16][16],
    const uint64_t Q6[16][8],
    const uint64_t Q03_M[8][16][4],
    const uint16_t Q_b12[16][16],
    uint32_t n_blocks,
    const uint8_t *BLK_BI,
    const uint8_t *BLK_BJ,
    uint16_t *surv_step,
    uint64_t *surv_mask,
    int max_surv
) {
    uint64_t F_st[12];
    for (int e = 0; e < 12; e++) F_st[e] = F_init[e];
    int ns = 0;
    for (uint32_t blk = 0; blk < n_blocks; blk++) {
        uint64_t a0, a1, a2, a3, a4, a5, a6, a7;
        uint32_t sb = blk << 4;
        if (blk == 0) {
            {
                uint64_t f = F_st[0], d0 = D_st[0][0], d1 = D_st[0][1], d2 = D_st[0][2];
                uint64_t q01 = Q6[0][0], q02 = Q6[0][1], q12 = Q6[0][3];
                a0 = f;
                f ^= d0;            a1 = f;
                f ^= d1;            a2 = f;
                d0 ^= q01; f ^= d0; a3 = f;
                f ^= d2;            a4 = f;
                d0 ^= q02; f ^= d0; a5 = f;
                d1 ^= q12; f ^= d1; a6 = f;
                d0 ^= q01; f ^= d0; a7 = f;
                F_st[0] = f; D_st[0][0] = d0; D_st[0][1] = d1;
            }
            for (int e = 1; e < 12; e++) {
                uint64_t f = F_st[e], d0 = D_st[e][0], d1 = D_st[e][1], d2 = D_st[e][2];
                uint64_t q01 = Q6[e][0], q02 = Q6[e][1], q12 = Q6[e][3];
                a0 |= f;
                f ^= d0;            a1 |= f;
                f ^= d1;            a2 |= f;
                d0 ^= q01; f ^= d0; a3 |= f;
                f ^= d2;            a4 |= f;
                d0 ^= q02; f ^= d0; a5 |= f;
                d1 ^= q12; f ^= d1; a6 |= f;
                d0 ^= q01; f ^= d0; a7 |= f;
                F_st[e] = f; D_st[e][0] = d0; D_st[e][1] = d1;
            }
        } else {
            int bi = (int)BLK_BI[blk];
            int bj = (int)BLK_BJ[blk];
            uint32_t q_bibj = (bj < 15) ? (uint32_t)Q_b12[bi][bj] : 0u;
            const uint64_t (*qm)[4] = Q03_M[bi - 4];
            {
                uint64_t *de = D_st[0];
                uint64_t d_hi = de[bi] ^ (0ULL - (uint64_t)(q_bibj & 1u));
                de[bi] = d_hi;
                uint64_t f = F_st[0] ^ d_hi;
                uint64_t d0 = de[0] ^ qm[0][0], d1 = de[1] ^ qm[0][1], d2 = de[2] ^ qm[0][2];
                de[2] = d2;
                uint64_t q01 = Q6[0][0], q02 = Q6[0][1], q12 = Q6[0][3];
                a0 = f;
                f ^= d0;            a1 = f;
                f ^= d1;            a2 = f;
                d0 ^= q01; f ^= d0; a3 = f;
                f ^= d2;            a4 = f;
                d0 ^= q02; f ^= d0; a5 = f;
                d1 ^= q12; f ^= d1; a6 = f;
                d0 ^= q01; f ^= d0; a7 = f;
                F_st[0] = f; de[0] = d0; de[1] = d1;
            }
            for (int e = 1; e < 12; e++) {
                uint64_t *de = D_st[e];
                uint64_t d_hi = de[bi] ^ (0ULL - (uint64_t)((q_bibj >> e) & 1u));
                de[bi] = d_hi;
                uint64_t f = F_st[e] ^ d_hi;
                uint64_t d0 = de[0] ^ qm[e][0], d1 = de[1] ^ qm[e][1], d2 = de[2] ^ qm[e][2];
                de[2] = d2;
                uint64_t q01 = Q6[e][0], q02 = Q6[e][1], q12 = Q6[e][3];
                a0 |= f;
                f ^= d0;            a1 |= f;
                f ^= d1;            a2 |= f;
                d0 ^= q01; f ^= d0; a3 |= f;
                f ^= d2;            a4 |= f;
                d0 ^= q02; f ^= d0; a5 |= f;
                d1 ^= q12; f ^= d1; a6 |= f;
                d0 ^= q01; f ^= d0; a7 |= f;
                F_st[e] = f; de[0] = d0; de[1] = d1;
            }
        }
        if ((~(a0 & a1 & a2 & a3 & a4 & a5 & a6 & a7)) != 0ULL) {
            uint64_t p;
            p = ~a0; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 0u); surv_mask[ns] = p; ns++; }
            p = ~a1; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 1u); surv_mask[ns] = p; ns++; }
            p = ~a2; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 2u); surv_mask[ns] = p; ns++; }
            p = ~a3; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 3u); surv_mask[ns] = p; ns++; }
            p = ~a4; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 4u); surv_mask[ns] = p; ns++; }
            p = ~a5; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 5u); surv_mask[ns] = p; ns++; }
            p = ~a6; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 6u); surv_mask[ns] = p; ns++; }
            p = ~a7; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 7u); surv_mask[ns] = p; ns++; }
        }
        /* Half 2 (r = 8..15): also fuses d3 ^= qm[e][3] for blk > 0! */
        const uint64_t (*qm2)[4] = (blk > 0) ? Q03_M[(int)BLK_BI[blk] - 4] : 0;
        {
            uint64_t *de = D_st[0];
            uint64_t d3 = qm2 ? (de[3] ^ qm2[0][3]) : de[3];
            if (qm2) de[3] = d3;
            uint64_t f = F_st[0] ^ d3, d0 = de[0] ^ Q6[0][2], d1 = de[1] ^ Q6[0][4], d2 = de[2] ^ Q6[0][5];
            uint64_t q01 = Q6[0][0], q02 = Q6[0][1], q12 = Q6[0][3];
            a0 = f;
            f ^= d0;            a1 = f;
            f ^= d1;            a2 = f;
            d0 ^= q01; f ^= d0; a3 = f;
            f ^= d2;            a4 = f;
            d0 ^= q02; f ^= d0; a5 = f;
            d1 ^= q12; f ^= d1; a6 = f;
            d0 ^= q01; f ^= d0; a7 = f;
            F_st[0] = f; de[0] = d0; de[1] = d1; de[2] = d2;
        }
        for (int e = 1; e < 12; e++) {
            uint64_t *de = D_st[e];
            uint64_t d3 = qm2 ? (de[3] ^ qm2[e][3]) : de[3];
            if (qm2) de[3] = d3;
            uint64_t f = F_st[e] ^ d3, d0 = de[0] ^ Q6[e][2], d1 = de[1] ^ Q6[e][4], d2 = de[2] ^ Q6[e][5];
            uint64_t q01 = Q6[e][0], q02 = Q6[e][1], q12 = Q6[e][3];
            a0 |= f;
            f ^= d0;            a1 |= f;
            f ^= d1;            a2 |= f;
            d0 ^= q01; f ^= d0; a3 |= f;
            f ^= d2;            a4 |= f;
            d0 ^= q02; f ^= d0; a5 |= f;
            d1 ^= q12; f ^= d1; a6 |= f;
            d0 ^= q01; f ^= d0; a7 |= f;
            F_st[e] = f; de[0] = d0; de[1] = d1; de[2] = d2;
        }
        if ((~(a0 & a1 & a2 & a3 & a4 & a5 & a6 & a7)) != 0ULL) {
            uint64_t p;
            p = ~a0; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 8u);  surv_mask[ns] = p; ns++; }
            p = ~a1; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 9u);  surv_mask[ns] = p; ns++; }
            p = ~a2; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 10u); surv_mask[ns] = p; ns++; }
            p = ~a3; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 11u); surv_mask[ns] = p; ns++; }
            p = ~a4; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 12u); surv_mask[ns] = p; ns++; }
            p = ~a5; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 13u); surv_mask[ns] = p; ns++; }
            p = ~a6; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 14u); surv_mask[ns] = p; ns++; }
            p = ~a7; if (p && ns < max_surv) { surv_step[ns] = (uint16_t)(sb + 15u); surv_mask[ns] = p; ns++; }
        }
    }
    return ns;
}

/* Fallback 1-step scan for rare d_blk < 4 or partial cap-truncated tail (< 16 steps) */
static __attribute__((noinline)) int stage_e_scan_quad12_1step(
    const uint64_t F_init[16],
    const uint64_t D_init[16][16],
    const uint16_t Q_b12[16][16],
    uint32_t steps_done,
    const uint8_t *BI_S,
    const uint8_t *BJ_S,
    uint16_t *surv_step,
    uint64_t *surv_mask,
    int max_surv
) {
    uint64_t F[16];
    uint64_t D[16][16];
    for (int e = 0; e < 12; e++) {
        F[e] = F_init[e];
        for (int b = 0; b < 12; b++) D[e][b] = D_init[e][b];
    }
    int ns = 0;
    for (uint32_t s = 0; s < steps_done; s++) {
        if (s > 0) {
            int bi = (int)BI_S[s], bj = (int)BJ_S[s];
            uint32_t qbb = (bj < 15) ? (uint32_t)Q_b12[bi][bj] : 0u;
            for (int e = 0; e < 12; e++) {
                if (bj < 15) D[e][bi] ^= (0ULL - (uint64_t)((qbb >> e) & 1u));
                F[e] ^= D[e][bi];
            }
        }
        uint64_t acc = F[0] | F[1] | F[2] | F[3] | F[4] | F[5] | F[6] | F[7] | F[8] | F[9] | F[10] | F[11];
        uint64_t p = ~acc;
        if (p && ns < max_surv) { surv_step[ns] = (uint16_t)s; surv_mask[ns] = p; ns++; }
    }
    return ns;
}

#define CHI_ROW_SL(SRC, DST, BASE) do { \
    uint64_t _a0=(SRC)[BASE], _a1=(SRC)[(BASE)+1], _a2=(SRC)[(BASE)+2], _a3=(SRC)[(BASE)+3], _a4=(SRC)[(BASE)+4]; \
    (DST)[BASE]     = _a0 ^ ((~_a1) & _a2); \
    (DST)[(BASE)+1] = _a1 ^ ((~_a2) & _a3); \
    (DST)[(BASE)+2] = _a2 ^ ((~_a3) & _a4); \
    (DST)[(BASE)+3] = _a3 ^ ((~_a4) & _a0); \
    (DST)[(BASE)+4] = _a4 ^ ((~_a0) & _a1); \
} while (0)

/* Sparse 10-bit CORE_B3 single-chi 5-round survivor filter from B1 = L(A1)! (900 wops vs 1400 wops!) */
static inline int stage_e_check_5r_from_B1(const uint64_t B1[25]) {
    uint64_t A2[25], B2[25], A3[25], B3[25], A4a[25], dA4[25];
    CHI_ROW_SL(B1, A2, 0); CHI_ROW_SL(B1, A2, 5); CHI_ROW_SL(B1, A2, 10); CHI_ROW_SL(B1, A2, 15); CHI_ROW_SL(B1, A2, 20);
    A2[0] ^= RC24[1];
    apply_L_state(A2, B2);
    CHI_ROW_SL(B2, A3, 0); CHI_ROW_SL(B2, A3, 5); CHI_ROW_SL(B2, A3, 10); CHI_ROW_SL(B2, A3, 15); CHI_ROW_SL(B2, A3, 20);
    A3[0] ^= RC24[2];
    apply_L_state(A3, B3);
    /* Single chi_3 for A4a (25 lanes) + sparse dA4 ONLY on the 10 active rows of CORE_B3! */
    CHI_ROW_SL(B3, A4a, 0); CHI_ROW_SL(B3, A4a, 5); CHI_ROW_SL(B3, A4a, 10); CHI_ROW_SL(B3, A4a, 15); CHI_ROW_SL(B3, A4a, 20);
    A4a[0] ^= RC24[3];
    z_zero_u64(dA4, 25);
    uint64_t dc0 = 0, dc1 = 0, dc2 = 0, dc3 = 0, dc4 = 0;
    for (int i = 0; i < (int)CORE_B3_N; i++) {
        int base = MUL5[CORE_B3_Y[i]], z = (int)CORE_B3_Z[i];
        uint32_t m = (uint32_t)CORE_B3_M[i];
        uint32_t r = (uint32_t)(((B3[base] >> z) & 1ULL) | (((B3[base+1] >> z) & 1ULL) << 1)
                              | (((B3[base+2] >> z) & 1ULL) << 2) | (((B3[base+3] >> z) & 1ULL) << 3)
                              | (((B3[base+4] >> z) & 1ULL) << 4));
        uint32_t d = (uint32_t)(CHI5[r] ^ CHI5[r ^ m]);
        uint64_t bit = 1ULL << z;
        if (d & 1u)  { dA4[base]     |= bit; dc0 ^= bit; }
        if (d & 2u)  { dA4[base + 1] |= bit; dc1 ^= bit; }
        if (d & 4u)  { dA4[base + 2] |= bit; dc2 ^= bit; }
        if (d & 8u)  { dA4[base + 3] |= bit; dc3 ^= bit; }
        if (d & 16u) { dA4[base + 4] |= bit; dc4 ^= bit; }
    }
    uint64_t ca0 = A4a[0] ^ A4a[5] ^ A4a[10] ^ A4a[15] ^ A4a[20];
    uint64_t ca1 = A4a[1] ^ A4a[6] ^ A4a[11] ^ A4a[16] ^ A4a[21];
    uint64_t ca2 = A4a[2] ^ A4a[7] ^ A4a[12] ^ A4a[17] ^ A4a[22];
    uint64_t ca3 = A4a[3] ^ A4a[8] ^ A4a[13] ^ A4a[18] ^ A4a[23];
    uint64_t ca4 = A4a[4] ^ A4a[9] ^ A4a[14] ^ A4a[19] ^ A4a[24];
    uint64_t b4a0 = A4a[0] ^ (ca4 ^ ROL64C(ca1, 1));
    uint64_t b4b0 = b4a0 ^ dA4[0] ^ (dc4 ^ ROL64C(dc1, 1));
    uint64_t b4a1 = ROL64C(A4a[6]  ^ (ca0 ^ ROL64C(ca2, 1)), 44);
    uint64_t b4b1 = b4a1 ^ ROL64C(dA4[6]  ^ (dc0 ^ ROL64C(dc2, 1)), 44);
    uint64_t b4a2 = ROL64C(A4a[12] ^ (ca1 ^ ROL64C(ca3, 1)), 43);
    uint64_t b4b2 = b4a2 ^ ROL64C(dA4[12] ^ (dc1 ^ ROL64C(dc3, 1)), 43);
    if ((b4a0 ^ ((~b4a1) & b4a2)) != (b4b0 ^ ((~b4b1) & b4b2))) return 0;
    uint64_t b4a3 = ROL64C(A4a[18] ^ (ca2 ^ ROL64C(ca4, 1)), 21);
    uint64_t b4b3 = b4a3 ^ ROL64C(dA4[18] ^ (dc2 ^ ROL64C(dc4, 1)), 21);
    if ((b4a1 ^ ((~b4a2) & b4a3)) != (b4b1 ^ ((~b4b2) & b4b3))) return 0;
    uint64_t b4a4 = ROL64C(A4a[24] ^ (ca3 ^ ROL64C(ca0, 1)), 14);
    uint64_t b4b4 = b4a4 ^ ROL64C(dA4[24] ^ (dc3 ^ ROL64C(dc0, 1)), 14);
    if ((b4a2 ^ ((~b4a3) & b4a4)) != (b4b2 ^ ((~b4b3) & b4b4))) return 0;
    if ((b4a3 ^ ((~b4a4) & b4a0)) != (b4b3 ^ ((~b4b4) & b4b0))) return 0;
    return 1;
}

static inline void build_xor16(uint32_t t[16], uint32_t v0, uint32_t v1, uint32_t v2, uint32_t v3) {
    uint32_t t3 = v0 ^ v1;
    t[0] = 0u; t[1] = v0; t[2] = v1; t[3] = t3;
    t[4] = v2; t[5] = v2 ^ v0; t[6] = v2 ^ v1; t[7] = v2 ^ t3;
    t[8] = v3; t[9] = v3 ^ v0; t[10] = v3 ^ v1; t[11] = v3 ^ t3;
    t[12] = v3 ^ t[4]; t[13] = v3 ^ t[5]; t[14] = v3 ^ t[6]; t[15] = v3 ^ t[7];
}

static inline void stage_e_init_tables(void) {
    uint64_t X6[6], XX6[6][6];
    for (int a = 0; a < 6; a++) X6[a] = 0ULL;
    for (int k = 0; k < 64; k++) {
        uint64_t bm = 1ULL << k;
        for (int a = 0; a < 6; a++) if ((k >> a) & 1) X6[a] |= bm;
    }
    for (int a = 0; a < 6; a++)
        for (int b = a + 1; b < 6; b++)
            XX6[a][b] = X6[a] & X6[b];
    for (int b = 0; b < 256; b++) {
        uint64_t v = 0ULL;
        for (int e = 0; e < 8; e++) if ((b >> e) & 1) v |= 1ULL << ((e << 2) + (e << 1));
        G.E.SPREAD8_6[b] = v;
    }
    G.E.LIN6_MASK[0] = 0ULL;
    for (int c = 1; c < 64; c++) {
        int b = (int)CTZ8[c];
        G.E.LIN6_MASK[c] = G.E.LIN6_MASK[c ^ (1 << b)] ^ X6[b];
    }
    uint64_t qg0[6] = {XX6[0][1], XX6[0][2], XX6[0][3], XX6[0][4], XX6[0][5], XX6[1][2]};
    uint64_t qg1[6] = {XX6[1][3], XX6[1][4], XX6[1][5], XX6[2][3], XX6[2][4], XX6[2][5]};
    uint64_t qg2[3] = {XX6[3][4], XX6[3][5], XX6[4][5]};
    G.E.QUAD6_LUT0[0] = 0ULL; G.E.QUAD6_LUT1[0] = 0ULL; G.E.QUAD6_LUT2[0] = 0ULL;
    for (int c = 1; c < 64; c++) {
        int b = (int)CTZ8[c];
        G.E.QUAD6_LUT0[c] = G.E.QUAD6_LUT0[c ^ (1 << b)] ^ qg0[b];
        G.E.QUAD6_LUT1[c] = G.E.QUAD6_LUT1[c ^ (1 << b)] ^ qg1[b];
    }
    for (int c = 1; c < 8; c++) {
        int b = (int)CTZ8[c];
        G.E.QUAD6_LUT2[c] = G.E.QUAD6_LUT2[c ^ (1 << b)] ^ qg2[b];
    }
    G.E.BI_SEQ[0] = 0; G.E.BJ_SEQ[0] = 15;
    for (uint32_t s = 1; s < 4096; s++) {
        G.E.BI_SEQ[s] = (uint8_t)((s & 1u) ? 0 : ctz32_lut(s));
        uint32_t sh = s & (s - 1u);
        G.E.BJ_SEQ[s] = sh ? (uint8_t)ctz32_lut(sh) : 15u;
    }
    G.E.BLK_BI[0] = 0; G.E.BLK_BJ[0] = 15;
    for (uint32_t blk = 1; blk < 256; blk++) {
        uint32_t s = blk << 4;
        G.E.BLK_BI[blk] = (uint8_t)ctz32_lut(s);
        uint32_t sh = s & (s - 1u);
        G.E.BLK_BJ[blk] = sh ? (uint8_t)ctz32_lut(sh) : 15u;
    }
    G.E.e_tables_init = 1;
    g_e_scalar_wops += 40960ULL;
}

static inline void stage_e_eval_lin6_vec12(
    uint32_t q0, uint32_t q1, uint32_t q2, uint32_t q3, uint32_t q4, uint32_t q5,
    uint64_t out[16]
) {
    const uint64_t *SP = G.E.SPREAD8_6;
    const uint64_t *LN = G.E.LIN6_MASK;
    uint64_t lo = SP[q0 & 0xFFu] | (SP[q1 & 0xFFu] << 1) | (SP[q2 & 0xFFu] << 2)
                | (SP[q3 & 0xFFu] << 3) | (SP[q4 & 0xFFu] << 4) | (SP[q5 & 0xFFu] << 5);
    out[0] = LN[lo & 63u];         out[1] = LN[(lo >> 6) & 63u];
    out[2] = LN[(lo >> 12) & 63u]; out[3] = LN[(lo >> 18) & 63u];
    out[4] = LN[(lo >> 24) & 63u]; out[5] = LN[(lo >> 30) & 63u];
    out[6] = LN[(lo >> 36) & 63u]; out[7] = LN[(lo >> 42) & 63u];
    uint64_t hi = SP[(q0 >> 8) & 0xFu] | (SP[(q1 >> 8) & 0xFu] << 1) | (SP[(q2 >> 8) & 0xFu] << 2)
                | (SP[(q3 >> 8) & 0xFu] << 3) | (SP[(q4 >> 8) & 0xFu] << 4) | (SP[(q5 >> 8) & 0xFu] << 5);
    out[8]  = LN[hi & 63u];        out[9]  = LN[(hi >> 6) & 63u];
    out[10] = LN[(hi >> 12) & 63u]; out[11] = LN[(hi >> 18) & 63u];
}

static inline void stage_e_xor_quad6_vec12(
    uint32_t q0, uint32_t q1, uint32_t q2, uint32_t q3, uint32_t q4, uint32_t q5,
    const uint64_t *LUT, uint64_t out[16]
) {
    const uint64_t *SP = G.E.SPREAD8_6;
    uint64_t lo = SP[q0 & 0xFFu] | (SP[q1 & 0xFFu] << 1) | (SP[q2 & 0xFFu] << 2)
                | (SP[q3 & 0xFFu] << 3) | (SP[q4 & 0xFFu] << 4) | (SP[q5 & 0xFFu] << 5);
    out[0] ^= LUT[lo & 63u];         out[1] ^= LUT[(lo >> 6) & 63u];
    out[2] ^= LUT[(lo >> 12) & 63u]; out[3] ^= LUT[(lo >> 18) & 63u];
    out[4] ^= LUT[(lo >> 24) & 63u]; out[5] ^= LUT[(lo >> 30) & 63u];
    out[6] ^= LUT[(lo >> 36) & 63u]; out[7] ^= LUT[(lo >> 42) & 63u];
    uint64_t hi = SP[(q0 >> 8) & 0xFu] | (SP[(q1 >> 8) & 0xFu] << 1) | (SP[(q2 >> 8) & 0xFu] << 2)
                | (SP[(q3 >> 8) & 0xFu] << 3) | (SP[(q4 >> 8) & 0xFu] << 4) | (SP[(q5 >> 8) & 0xFu] << 5);
    out[8]  ^= LUT[hi & 63u];        out[9]  ^= LUT[(hi >> 6) & 63u];
    out[10] ^= LUT[(hi >> 12) & 63u]; out[11] ^= LUT[(hi >> 18) & 63u];
}

static inline uint32_t stage_e_eval_r2_from_B1(const uint64_t B1[25]) {
    uint64_t A2[25], B2[25];
    CHI_ROW_SL(B1, A2, 0); CHI_ROW_SL(B1, A2, 5); CHI_ROW_SL(B1, A2, 10); CHI_ROW_SL(B1, A2, 15); CHI_ROW_SL(B1, A2, 20);
    A2[0] ^= RC24[1];
    apply_L_state(A2, B2);
    uint32_t res = 0;
    for (int e = 0; e < NUM_R2_EQS; e++) {
        int base = MUL5[R2_EQS[e].y], z = R2_EQS[e].z, m5 = R2_EQS[e].mask5;
        uint32_t bit = R2_EQS[e].rhs;
        for (int x = 0; x < 5; x++)
            if ((m5 >> x) & 1) bit ^= (uint32_t)((B2[base + x] >> z) & 1ULL);
        res |= (bit << e);
    }
    return res;
}

static __attribute__((noinline)) int stage_e_search(
    uint64_t *rng_io, R5RunResult *res, int min_m_accept, uint64_t m6_slice_wops
) {
    uint64_t e_start = g_e_scalar_wops + g_e_vec256_wops;
    int n_avail = g_hand.n_in;
    if (n_avail < 36) return 0;
    int N = (n_avail > MAX_E_N) ? MAX_E_N : n_avail;

    z_zero_bytes(&G.E, sizeof(G.E));
    G.E.N = N;
    g_e_scalar_wops += 18000ULL;

    uint64_t M_work[25];
    z_copy_u64(M_work, g_hand.M0, 25);
    for (int i = 0; i < n_avail; i++) {
        if (xorshift64(rng_io) & 1ULL) {
            for (int l = 0; l < 17; l++) M_work[l] ^= g_hand.V_bas[i][l];
            g_e_scalar_wops += 48ULL;
        }
    }
    uint8_t perm_b[MAX_V_DIM];
    for (int i = 0; i < n_avail; i++) perm_b[i] = (uint8_t)i;
    uint64_t rmask_shuf = 127ULL;
    for (int i = n_avail - 1; i > 0; i--) {
        int j = (int)(xorshift64(rng_io) & rmask_shuf);
        while (j > i) { j = (int)(xorshift64(rng_io) & rmask_shuf); g_e_scalar_wops += 8ULL; }
        uint8_t t = perm_b[i]; perm_b[i] = perm_b[j]; perm_b[j] = t;
        g_e_scalar_wops += 16ULL;
    }
    uint64_t (*orig_bas)[32] = G.E.orig_bas;
    for (int i = 0; i < N; i++) {
        for (int l = 0; l < 17; l++) orig_bas[i][l] = g_hand.V_bas[perm_b[i]][l];
        g_e_scalar_wops += 36ULL;
    }

    /* 1. Fast Exact Algebraic ANF via Round-0 Linearity: B1(M_work^vi^vj) = B1_work^dB1[i]^dB1[j]! */
    if (budget_exceeded(200000ULL)) return 0;
    uint64_t A1_work[25], B1_work[25];
    keccak_p(M_work, A1_work, 1);
    apply_L_state(A1_work, B1_work);
    G.E.C_orig = stage_e_eval_r2_from_B1(B1_work);
    g_e_scalar_wops += 1600ULL;
    for (int i = 0; i < N; i++) {
        if (budget_exceeded(8000ULL)) return 0;
        uint64_t M[25], A1v[25], dA1[25], B1v[25];
        for (int l = 0; l < 17; l++) M[l] = M_work[l] ^ orig_bas[i][l];
        for (int l = 17; l < 25; l++) M[l] = M_work[l];
        keccak_p(M, A1v, 1);
        for (int l = 0; l < 25; l++) dA1[l] = A1v[l] ^ A1_work[l];
        uint64_t *dbi = &G.E.dB1_t[0][0] + (((uint64_t)(uint32_t)i) << 5);
        apply_L_state(dA1, dbi);
        for (int l = 0; l < 25; l++) B1v[l] = B1_work[l] ^ dbi[l];
        G.E.L_orig[i] = stage_e_eval_r2_from_B1(B1v) ^ G.E.C_orig;
        g_e_scalar_wops += 1600ULL;
    }
    for (int i = 0; i < N; i++) {
        const uint64_t *di = &G.E.dB1_t[0][0] + (((uint64_t)(uint32_t)i) << 5);
        for (int j = i + 1; j < N; j++) {
            if (budget_exceeded(4000ULL)) return 0;
            const uint64_t *dj = &G.E.dB1_t[0][0] + (((uint64_t)(uint32_t)j) << 5);
            uint64_t dA2[25], dB2[25];
            for (int y = 0; y < 5; y++) {
                int b = MUL5[y];
                dA2[b]     = (di[b+1] & dj[b+2]) ^ (dj[b+1] & di[b+2]);
                dA2[b + 1] = (di[b+2] & dj[b+3]) ^ (dj[b+2] & di[b+3]);
                dA2[b + 2] = (di[b+3] & dj[b+4]) ^ (dj[b+3] & di[b+4]);
                dA2[b + 3] = (di[b+4] & dj[b])   ^ (dj[b+4] & di[b]);
                dA2[b + 4] = (di[b]   & dj[b+1]) ^ (dj[b]   & di[b+1]);
            }
            apply_L_state(dA2, dB2);
            uint32_t q = 0;
            for (int e = 0; e < NUM_R2_EQS; e++) {
                int base = MUL5[R2_EQS[e].y], z = R2_EQS[e].z, m5 = R2_EQS[e].mask5;
                uint32_t bit = 0;
                for (int x = 0; x < 5; x++)
                    if ((m5 >> x) & 1) bit ^= (uint32_t)((dB2[base + x] >> z) & 1ULL);
                q |= (bit << e);
            }
            G.E.Q_orig[i][j] = G.E.Q_orig[j][i] = q;
            g_e_scalar_wops += 360ULL;
        }
    }

    /* 2. Build Q_row_mask + eq_basis[24][MAX_E_STR] (N <= 80, pow2 stride -> 0 madd!) */
    if (budget_exceeded(2500000ULL)) return 0;
    uint8_t eq_ord[24], eq_used[24], eq_rk[24];
    u128_t (*eq_basis)[MAX_E_STR] = G.E.eq_basis;
    for (int e = 0; e < 24; e++) {
        eq_used[e] = 0;
        u128_t piv[MAX_E_N]; uint8_t has[MAX_E_N];
        for (int i = 0; i < N; i++) { piv[i] = u128_zero(); has[i] = 0; }
        int rk = 0;
        uint64_t ops = 384ULL;
        for (int i = 0; i < N; i++) {
            u128_t rm = u128_zero();
            int j_lo = (N < 64) ? N : 64;
            for (int j = 0; j < j_lo; j++) if ((G.E.Q_orig[i][j] >> e) & 1u) rm.lo |= (1ULL << j);
            for (int j = 64; j < N; j++) if ((G.E.Q_orig[i][j] >> e) & 1u) rm.hi |= (1ULL << (j - 64));
            ops += (uint64_t)((N << 3) + 32);
            G.E.Q_row_mask[e][i] = rm;
            if (stage_e_piv_ins128(piv, has, rm, &ops)) {
                if (rk < MAX_E_N) eq_basis[e][rk] = rm;
                rk++;
            }
        }
        eq_rk[e] = (uint8_t)(rk < MAX_E_N ? rk : MAX_E_N);
        g_e_scalar_wops += ops;
    }
    uint8_t rk_sorted[24];
    for (int e = 0; e < 24; e++) rk_sorted[e] = (uint8_t)e;
    for (int i = 0; i < 24; i++)
        for (int j = i + 1; j < 24; j++)
            if (eq_rk[rk_sorted[j]] < eq_rk[rk_sorted[i]]) {
                uint8_t t = rk_sorted[i]; rk_sorted[i] = rk_sorted[j]; rk_sorted[j] = t;
            }
    g_e_scalar_wops += 3200ULL;

    /* 3. Prog 4B-1: GP Island-7 Phi_eq=(ovlp-max_po)^2 + SYMP-Hc (1 starts, u128 N<=80, 100% literal!) */
    if (budget_exceeded(2500000ULL)) return 0;
    uint8_t pair_ovlp[32][32];
    {
        uint64_t pops = 128ULL;
        for (int a = 0; a < 24; a++) {
            pair_ovlp[a][a] = eq_rk[a];
            u128_t apiv[MAX_E_N]; uint8_t ahas[MAX_E_N];
            for (int i = 0; i < N; i++) { apiv[i] = u128_zero(); ahas[i] = 0; }
            pops += (uint64_t)(N << 2);
            for (int r = 0; r < (int)eq_rk[a]; r++)
                stage_e_piv_ins128(apiv, ahas, eq_basis[a][r], &pops);
            for (int b = a + 1; b < 24; b++) {
                uint8_t u_b[MAX_E_N]; int n_ub = 0, add_b = 0;
                for (int r = 0; r < (int)eq_rk[b]; r++) {
                    u128_t rv = eq_basis[b][r];
                    while (u128_nz(rv)) {
                        int p = u128_ctz(rv); pops += 24ULL;
                        if (ahas[p]) rv = u128_xor(rv, apiv[p]);
                        else { ahas[p] = 1; apiv[p] = rv; u_b[n_ub++] = (uint8_t)p; add_b++; break; }
                    }
                }
                for (int k = 0; k < n_ub; k++) ahas[u_b[k]] = 0;
                pops += (uint64_t)((n_ub << 2) + 8);
                int ov = (int)eq_rk[b] - add_b;
                pair_ovlp[a][b] = pair_ovlp[b][a] = (uint8_t)(ov < 0 ? 0 : ov);
            }
        }
        g_e_scalar_wops += pops;
    }

    int best_m = 0, best_du = 0, best_dblk = -1;
    uint64_t best_cost_num = ~0ULL;
    u128_t  best_U[28];
    uint8_t best_ord[24];
    for (int e = 0; e < 24; e++) best_ord[e] = (uint8_t)e;

    for (int st = 0; st < 1; st++) {
        if (budget_exceeded(2500000ULL)) break;
        if (best_m >= 9 && best_dblk >= 7) break;
        uint8_t cur_ord[24];
        for (int e = 0; e < 24; e++) eq_used[e] = 0;
        u128_t jpiv[MAX_E_N]; uint8_t jhas[MAX_E_N];
        for (int i = 0; i < N; i++) { jpiv[i] = u128_zero(); jhas[i] = 0; }
        uint64_t jops = 384ULL;
        for (int step_e = 0; step_e < 24; step_e++) {
            int best_e = -1;
            int64_t best_sc = (1LL << 60);
            if (step_e == 0) {
                best_e = rk_sorted[st];
            } else {
                for (int e = 0; e < 24; e++) {
                    if (eq_used[e]) continue;
                    if (step_e < 11) {
                        uint8_t undo_j[MAX_E_N];
                        int n_uj = 0, add = 0;
                        for (int r = 0; r < (int)eq_rk[e]; r++) {
                            u128_t rv = eq_basis[e][r];
                            while (u128_nz(rv)) {
                                int p = u128_ctz(rv); jops += 24ULL;
                                if (jhas[p]) rv = u128_xor(rv, jpiv[p]);
                                else { jhas[p] = 1; jpiv[p] = rv; undo_j[n_uj++] = (uint8_t)p; add++; break; }
                            }
                        }
                        for (int k = 0; k < n_uj; k++) jhas[undo_j[k]] = 0;
                        jops += (uint64_t)((n_uj << 2) + 24);
                        int ovlp = (int)eq_rk[e] - add;
                        int max_po = 0;
                        for (int s = 0; s < step_e; s++) {
                            int po = (int)pair_ovlp[e][cur_ord[s]];
                            if (po > max_po) max_po = po;
                        }
                        int diff = ovlp - max_po;
                        int ad = (diff < 0) ? -diff : diff;
                        if (ad > 31) ad = 31;
                        int64_t sc = ((int64_t)SQ32[ad] << 10) + ((int64_t)add << 4) + (int64_t)eq_rk[e];
                        if (sc < best_sc) { best_sc = sc; best_e = e; }
                    } else {
                        best_e = e; break;
                    }
                }
            }
            cur_ord[step_e] = (uint8_t)best_e;
            eq_used[best_e] = 1;
            if (step_e < 11) {
                for (int r = 0; r < (int)eq_rk[best_e]; r++)
                    stage_e_piv_ins128(jpiv, jhas, eq_basis[best_e][r], &jops);
            }
        }
        g_e_scalar_wops += jops;

        int max_cm = (N >= 70) ? 10 : (N >= 60) ? 9 : (N >= 50) ? 8 : 7;
        int min_cm = (st == 0) ? 3 : (best_m > 4 ? best_m : 5);
        for (int cand_m = max_cm; cand_m >= min_cm; cand_m--) {
            if (budget_exceeded(2500000ULL)) break;
            int max_u = cand_m + 8 + 12;
            if (max_u > 30) max_u = 30;
            u128_t U_try[32];
            int du = stage_e_grow_symp_hc_u128(N, cand_m, cur_ord, eq_basis, eq_rk, U_try, max_u);
            int dblk = du - cand_m - 8;
            if (dblk < 1) continue;
            if (dblk > 12) dblk = 12;
            uint64_t tot_w = 6000ULL + (((uint64_t)dblk) << 7) + (66ULL << dblk);
            int sh = 20 - cand_m - dblk;
            if (sh < 0) sh = 0;
            uint64_t scaled = tot_w << sh;
            if (scaled < best_cost_num) {
                best_cost_num = scaled;
                best_m = cand_m;
                best_du = cand_m + 8 + dblk;
                best_dblk = dblk;
                for (int i = 0; i < best_du; i++) best_U[i] = U_try[i];
                for (int e = 0; e < 24; e++) best_ord[e] = cur_ord[e];
            }
            if (dblk >= 8) break;
        }
    }
    for (int e = 0; e < 24; e++) eq_ord[e] = best_ord[e];
    if (best_m < 3 || best_dblk < 1 || budget_exceeded(2000000ULL)) return 0;
    if (best_m < min_m_accept) return -1; /* Reject weak fiber -> trigger early restart! */

    int m = best_m;
    int d_u = best_du;
    int d_blk = best_dblk;
    int d_w = 8 + d_blk;
    G.E.m = m;
    G.E.d_blk = d_blk;
    if (m > res->fiber_m) res->fiber_m = m;
    for (int e = 0; e < 24; e++) G.E.eq_perm[e] = eq_ord[e];

    /* 4. Complete U[0..d_u-1] to full N-dim basis T_vec = [U (d_u), Y_out (d_yout <= 63)] */
    u128_t T_vec[MAX_E_N];
    u128_t sp[MAX_E_N]; uint8_t hs[MAX_E_N];
    for (int i = 0; i < N; i++) { sp[i] = u128_zero(); hs[i] = 0; }
    int t_cnt = 0;
    uint64_t cops = 0ULL;
    for (int i = 0; i < d_u; i++) {
        T_vec[t_cnt++] = best_U[i];
        stage_e_piv_ins128(sp, hs, best_U[i], &cops);
    }
    int d_yout = 0;
    for (int b = 0; b < N && d_yout < 63; b++) {
        u128_t ev = u128_bit(b);
        if (stage_e_piv_ins128(sp, hs, ev, &cops)) {
            T_vec[t_cnt++] = ev;
            d_yout++;
        }
    }
    g_e_scalar_wops += cops;
    int N_use = t_cnt;
    if (d_yout < 8) return 0;
    G.E.d_yout = d_yout;

    uint64_t xform_ops = 0ULL;
    for (int i = 0; i < N_use; i++) {
        z_zero_u64(&G.E.basis_t[0][0] + (((uint64_t)(uint32_t)i) << 5), 17);
        uint64_t tlo = T_vec[i].lo, thi = T_vec[i].hi;
        while (tlo) {
            int k = ctz64_lut(tlo); tlo &= tlo - 1ULL;
            for (int l = 0; l < 17; l++) G.E.basis_t[i][l] ^= orig_bas[k][l];
            xform_ops += 144ULL;
        }
        while (thi) {
            int k = 64 + ctz64_lut(thi); thi &= thi - 1ULL;
            for (int l = 0; l < 17; l++) G.E.basis_t[i][l] ^= orig_bas[k][l];
            xform_ops += 144ULL;
        }
    }
    G.E.C_t = stage_e_perm24(G.E.C_orig, eq_ord);
    for (int i = 0; i < N_use; i++) {
        uint8_t bits[80]; int nb = 0;
        uint64_t tlo = T_vec[i].lo, thi = T_vec[i].hi;
        while (tlo) { bits[nb++] = (uint8_t)ctz64_lut(tlo); tlo &= tlo - 1ULL; }
        while (thi) { bits[nb++] = (uint8_t)(64 + ctz64_lut(thi)); thi &= thi - 1ULL; }
        uint32_t lv = 0;
        for (int ai = 0; ai < nb; ai++) {
            int a = bits[ai];
            lv ^= G.E.L_orig[a];
            xform_ops += 32ULL;
            for (int bi = ai + 1; bi < nb; bi++) { lv ^= G.E.Q_orig[a][bits[bi]]; xform_ops += 24ULL; }
        }
        G.E.L_t[i] = stage_e_perm24(lv, eq_ord);
        xform_ops += 192ULL;
    }
    g_e_scalar_wops += xform_ops;
    for (int i = 0; i < N_use; i++) {
        if (budget_exceeded(500000ULL)) return 0;
        uint8_t bi_list[80]; int nbi = 0;
        uint64_t tlo = T_vec[i].lo, thi = T_vec[i].hi;
        while (tlo) { bi_list[nbi++] = (uint8_t)ctz64_lut(tlo); tlo &= tlo - 1ULL; }
        while (thi) { bi_list[nbi++] = (uint8_t)(64 + ctz64_lut(thi)); thi &= thi - 1ULL; }
        G.E.Q_t[i][i] = 0;
        for (int j = i + 1; j < N_use; j++) {
            uint32_t qv = 0;
            uint64_t qops = 192ULL;
            uint64_t jlo = T_vec[j].lo, jhi = T_vec[j].hi;
            for (int ai = 0; ai < nbi; ai++) {
                int a = bi_list[ai];
                uint64_t tj = jlo;
                while (tj) { int b = ctz64_lut(tj); tj &= tj - 1ULL; qv ^= G.E.Q_orig[a][b]; qops += 24ULL; }
                tj = jhi;
                while (tj) { int b = 64 + ctz64_lut(tj); tj &= tj - 1ULL; qv ^= G.E.Q_orig[a][b]; qops += 24ULL; }
            }
            uint32_t pq = stage_e_perm24(qv, eq_ord);
            G.E.Q_t[i][j] = G.E.Q_t[j][i] = pq;
            g_e_scalar_wops += qops;
        }
    }

    /* 5. Precompute static LUTs + transform dB1_orig -> dB1_t via pure XOR (orig_bas is now dead scratch!) */
    if (budget_exceeded(600000ULL)) return 0;
    stage_e_init_tables();
    for (int i = 0; i < N; i++)
        z_copy_u64(&G.E.orig_bas[0][0] + (((uint64_t)(uint32_t)i) << 5),
                   &G.E.dB1_t[0][0] + (((uint64_t)(uint32_t)i) << 5), 25);
    g_e_scalar_wops += (uint64_t)(N << 5);
    for (int i = 0; i < N_use; i++) {
        uint64_t *dst = &G.E.dB1_t[0][0] + (((uint64_t)(uint32_t)i) << 5);
        z_zero_u64(dst, 25);
        uint64_t tlo = T_vec[i].lo, thi = T_vec[i].hi;
        while (tlo) {
            int k = ctz64_lut(tlo); tlo &= tlo - 1ULL;
            const uint64_t *src = &G.E.orig_bas[0][0] + (((uint64_t)(uint32_t)k) << 5);
            for (int l = 0; l < 25; l++) dst[l] ^= src[l];
            g_e_scalar_wops += 64ULL;
        }
        while (thi) {
            int k = 64 + ctz64_lut(thi); thi &= thi - 1ULL;
            const uint64_t *src = &G.E.orig_bas[0][0] + (((uint64_t)(uint32_t)k) << 5);
            for (int l = 0; l < 25; l++) dst[l] ^= src[l];
            g_e_scalar_wops += 64ULL;
        }
    }

    uint32_t A_base[16];
    uint32_t A_out[MAX_E_N][16];
    for (int e = 0; e < m; e++) {
        uint32_t row = 0u;
        for (int u = 0; u < d_u; u++) if ((G.E.L_t[u] >> e) & 1u) row |= (1u << u);
        A_base[e] = row;
        for (int oi = 0; oi < d_yout; oi++) {
            uint32_t orow = 0u;
            int vidx = d_u + oi;
            for (int u = 0; u < d_u; u++) {
                if ((G.E.Q_t[vidx][u] >> e) & 1u) orow |= (1u << u);
                g_e_scalar_wops += 16ULL;
            }
            A_out[oi][e] = orow;
        }
    }

    const int e_fast = 12;
    const uint32_t e_fast_mask = (1u << 12) - 1u;
    int n_hi = NUM_R2_EQS - (m + e_fast);
    if (n_hi < 0) n_hi = 0;
    G.E.e_fast = e_fast;
    G.E.n_hi = n_hi;

    uint32_t U_Q_sh[32][32];
    for (int i = 0; i < 32; i++)
        for (int j = 0; j < 32; j++)
            U_Q_sh[i][j] = (i < d_u && j < d_u) ? (G.E.Q_t[i][j] >> m) : 0u;
    g_e_scalar_wops += 5120ULL;

    uint8_t idx_out[MAX_E_N];
    for (int oi = 0; oi < d_yout; oi++) idx_out[oi] = (uint8_t)(d_u + oi);

    /* 6. Main Y_out Gray-Code Loop */
    uint64_t total_yout = (d_yout >= 36) ? (1ULL << 36) : (1ULL << d_yout);
    uint64_t yout_mask = total_yout - 1ULL;
    uint64_t y_cur = xorshift64(rng_io) & yout_mask;
    uint32_t blk_steps = 1u << d_blk;

    uint32_t C_y = G.E.C_t;
    uint32_t L_y[32];
    for (int u = 0; u < d_u; u++) L_y[u] = G.E.L_t[u];
    uint32_t A_cur[16];
    for (int e = 0; e < m; e++) A_cur[e] = A_base[e];
    uint32_t D_y[MAX_E_N];
    for (int oi = 0; oi < d_yout; oi++) D_y[oi] = G.E.L_t[idx_out[oi]];
    uint64_t B1_y[25];
    z_copy_u64(B1_y, B1_work, 25);
    {
        uint64_t t1 = y_cur;
        while (t1) {
            int oi = ctz64_lut(t1); t1 &= t1 - 1ULL;
            int v1 = idx_out[oi];
            C_y ^= G.E.L_t[v1];
            uint64_t t2 = t1;
            while (t2) { int oi2 = ctz64_lut(t2); t2 &= t2 - 1ULL; C_y ^= G.E.Q_t[v1][idx_out[oi2]]; g_e_scalar_wops += 10ULL; }
            for (int u = 0; u < d_u; u++) L_y[u] ^= G.E.Q_t[v1][u];
            for (int e = 0; e < m; e++) A_cur[e] ^= A_out[oi][e];
            for (int oj = 0; oj < d_yout; oj++) if (oj != oi) D_y[oj] ^= G.E.Q_t[v1][idx_out[oj]];
            for (int l = 0; l < 25; l++) B1_y[l] ^= G.E.dB1_t[v1][l];
            g_e_scalar_wops += (uint64_t)(((d_yout + d_u + m) << 3) + 128);
        }
    }

    /* 16-step blocked Gray PURE_RAM_F: literal flat-1D WordRAM256 = 59.47 < 62 ops/step! */
    const uint64_t SCAN_STEP_WOPS = (d_blk >= 4) ? 72ULL : 104ULL;
    const int h1_bits = (d_blk > 6) ? (d_blk - 6) : 0;
    const int h1_sz = 1 << h1_bits;
    const int h0_bits = (d_blk < 6) ? d_blk : 6;
    const int h0_sz = 1 << h0_bits;
    const uint8_t *BI_S = G.E.BI_SEQ;
    const uint8_t *BJ_S = G.E.BJ_SEQ;
    const uint8_t *BLK_BI = G.E.BLK_BI;
    const uint8_t *BLK_BJ = G.E.BLK_BJ;

    for (uint64_t yi = 0; yi < total_yout; yi++) {
        if (m <= 6 && m6_slice_wops > 0ULL && ((g_e_scalar_wops + g_e_vec256_wops) - e_start) >= m6_slice_wops) return -1;
        if (budget_exceeded(120000ULL + (SCAN_STEP_WOPS << d_blk))) {
            if (budget_exceeded(120000ULL)) return 0;
        }

        if (yi > 0) {
            int oi = ctz64_lut(yi);
            y_cur ^= (1ULL << oi);
            int v1 = idx_out[oi];
            C_y ^= D_y[oi];
            for (int oj = 0; oj < d_yout; oj++) D_y[oj] ^= G.E.Q_t[v1][idx_out[oj]];
            for (int u = 0; u < d_u; u++) L_y[u] ^= G.E.Q_t[v1][u];
            for (int e = 0; e < m; e++) A_cur[e] ^= A_out[oi][e];
            for (int l = 0; l < 25; l++) B1_y[l] ^= G.E.dB1_t[v1][l];
            g_e_scalar_wops += (uint64_t)(((d_yout + d_u + m) << 3) + 128);
        }

        uint32_t u0 = 0u, W[32];
        uint16_t wp[32];
        uint8_t pcol_u[16], fcol_u[32];
        if (!stage_e_solve_u_sys(A_cur, C_y, m, d_u, &u0, W, wp, pcol_u, fcol_u)) continue;

        /* Streamlined 4+4+2 Split-LUT Q_w with accurate literal op accounting */
        uint32_t C_w = C_y >> m;
        uint32_t L_y_sh[32];
        for (int u = 0; u < d_u; u++) L_y_sh[u] = L_y[u] >> m;
        uint32_t B_u0[32];
        for (int u = 0; u < d_u; u++) B_u0[u] = 0u;
        uint64_t qw_ops = (uint64_t)((d_u << 2) + 64);
        {
            uint32_t t1 = u0;
            while (t1) {
                int a = ctz32_lut(t1); t1 &= t1 - 1u;
                C_w ^= L_y_sh[a];
                for (int u = 0; u < d_u; u++) B_u0[u] ^= U_Q_sh[a][u];
                qw_ops += (uint64_t)((d_u << 1) + 24);
                uint32_t t2 = t1;
                while (t2) { int b = ctz32_lut(t2); t2 &= t2 - 1u; C_w ^= U_Q_sh[a][b]; qw_ops += 10ULL; }
            }
        }
        uint32_t L_p[16], Q_pp[16][16], Q_fp[24][16];
        for (int r = 0; r < m; r++) {
            int pr = pcol_u[r];
            L_p[r] = L_y_sh[pr] ^ B_u0[pr];
            const uint32_t *uqp = U_Q_sh[pr];
            for (int r2 = 0; r2 < m; r2++) Q_pp[r][r2] = uqp[pcol_u[r2]];
        }
        uint32_t QFP0[24][16], QFP1[24][16], QFP2[24][4];
        for (int i = 0; i < d_w; i++) {
            const uint32_t *uqf = U_Q_sh[fcol_u[i]];
            for (int r = 0; r < m; r++) Q_fp[i][r] = uqf[pcol_u[r]];
            for (int r = m; r < 10; r++) Q_fp[i][r] = 0u;
            build_xor16(QFP0[i], Q_fp[i][0], Q_fp[i][1], Q_fp[i][2], Q_fp[i][3]);
            build_xor16(QFP1[i], Q_fp[i][4], Q_fp[i][5], Q_fp[i][6], Q_fp[i][7]);
            QFP2[i][0] = 0u; QFP2[i][1] = Q_fp[i][8]; QFP2[i][2] = Q_fp[i][9]; QFP2[i][3] = Q_fp[i][8] ^ Q_fp[i][9];
        }
        uint32_t L_w[32];
        uint32_t Q_w[32][32];
        uint32_t QRP0[24][16], QRP1[24][16], QRP2[24][4];
        for (int i = 0; i < d_w; i++) {
            int fi = fcol_u[i];
            uint32_t lv = L_y_sh[fi] ^ B_u0[fi];
            uint32_t qrow_p[16];
            for (int r = 0; r < m; r++) qrow_p[r] = Q_fp[i][r];
            for (int r = m; r < 10; r++) qrow_p[r] = 0u;
            uint32_t wi_m = (uint32_t)wp[i];
            qw_ops += (uint64_t)((m << 1) + 16);
            while (wi_m) {
                int r1 = (wi_m & 0xFFu) ? (int)CTZ8[wi_m & 0xFFu] : (8 + (int)CTZ8[(wi_m >> 8) & 0xFFu]);
                wi_m &= wi_m - 1u;
                lv ^= L_p[r1] ^ Q_fp[i][r1];
                const uint32_t *qpp = Q_pp[r1];
                for (int r = 0; r < m; r++) qrow_p[r] ^= qpp[r];
                qw_ops += (uint64_t)((m << 1) + 24);
                uint32_t wi2 = wi_m;
                while (wi2) {
                    int r2 = (wi2 & 0xFFu) ? (int)CTZ8[wi2 & 0xFFu] : (8 + (int)CTZ8[(wi2 >> 8) & 0xFFu]);
                    wi2 &= wi2 - 1u;
                    lv ^= qpp[r2];
                    qw_ops += 8ULL;
                }
            }
            L_w[i] = lv;
            build_xor16(QRP0[i], qrow_p[0], qrow_p[1], qrow_p[2], qrow_p[3]);
            build_xor16(QRP1[i], qrow_p[4], qrow_p[5], qrow_p[6], qrow_p[7]);
            QRP2[i][0] = 0u; QRP2[i][1] = qrow_p[8]; QRP2[i][2] = qrow_p[9]; QRP2[i][3] = qrow_p[8] ^ qrow_p[9];
        }
        qw_ops += 2048ULL;
        for (int i = 0; i < d_w; i++) {
            Q_w[i][i] = 0u;
            const uint32_t *uqfi = U_Q_sh[fcol_u[i]];
            uint32_t wi0 = (uint32_t)wp[i] & 15u;
            uint32_t wi1 = ((uint32_t)wp[i] >> 4) & 15u;
            uint32_t wi2 = (uint32_t)wp[i] >> 8;
            const uint32_t *qr0 = QRP0[i], *qr1 = QRP1[i], *qr2 = QRP2[i];
            for (int j = i + 1; j < d_w; j++) {
                uint32_t wj = (uint32_t)wp[j];
                uint32_t qv = uqfi[fcol_u[j]]
                            ^ QFP0[j][wi0] ^ QFP1[j][wi1] ^ QFP2[j][wi2]
                            ^ qr0[wj & 15u] ^ qr1[(wj >> 4) & 15u] ^ qr2[wj >> 8];
                Q_w[i][j] = Q_w[j][i] = qv;
                qw_ops += 16ULL;
            }
        }
        g_e_scalar_wops += qw_ops;

        /* Build 4-quadrant F_q[4][12] and D_q[4][12][12] + compact 64-entry hi_C_lo/hi tables (ZERO 4096-step scalar loop!) */
        uint64_t F_base[16], F_x6[16], F_x7[16];
        uint64_t F_q[4][16];
        uint64_t L_blk[16][16];
        uint16_t Q_b12[16][16];
        uint16_t q_dflip[4][16];
        uint16_t d_flip_lo[12];
        uint64_t hi_Q_blk0[12], hi_Q_blk1[12];

        stage_e_eval_lin6_vec12(L_w[0], L_w[1], L_w[2], L_w[3], L_w[4], L_w[5], F_base);
        stage_e_xor_quad6_vec12(Q_w[0][1], Q_w[0][2], Q_w[0][3], Q_w[0][4], Q_w[0][5], Q_w[1][2], G.E.QUAD6_LUT0, F_base);
        stage_e_xor_quad6_vec12(Q_w[1][3], Q_w[1][4], Q_w[1][5], Q_w[2][3], Q_w[2][4], Q_w[2][5], G.E.QUAD6_LUT1, F_base);
        {
            const uint64_t *SP = G.E.SPREAD8_6;
            const uint64_t *Q2 = G.E.QUAD6_LUT2;
            uint32_t q0 = Q_w[3][4], q1 = Q_w[3][5], q2 = Q_w[4][5];
            uint64_t lo = SP[q0 & 0xFFu] | (SP[q1 & 0xFFu] << 1) | (SP[q2 & 0xFFu] << 2);
            F_base[0] ^= Q2[lo & 7u];         F_base[1] ^= Q2[(lo >> 6) & 7u];
            F_base[2] ^= Q2[(lo >> 12) & 7u]; F_base[3] ^= Q2[(lo >> 18) & 7u];
            F_base[4] ^= Q2[(lo >> 24) & 7u]; F_base[5] ^= Q2[(lo >> 30) & 7u];
            F_base[6] ^= Q2[(lo >> 36) & 7u]; F_base[7] ^= Q2[(lo >> 42) & 7u];
            uint64_t hi = SP[(q0 >> 8) & 0xFu] | (SP[(q1 >> 8) & 0xFu] << 1) | (SP[(q2 >> 8) & 0xFu] << 2);
            F_base[8]  ^= Q2[hi & 7u];        F_base[9]  ^= Q2[(hi >> 6) & 7u];
            F_base[10] ^= Q2[(hi >> 12) & 7u]; F_base[11] ^= Q2[(hi >> 18) & 7u];
        }
        stage_e_eval_lin6_vec12(Q_w[6][0], Q_w[6][1], Q_w[6][2], Q_w[6][3], Q_w[6][4], Q_w[6][5], F_x6);
        stage_e_eval_lin6_vec12(Q_w[7][0], Q_w[7][1], Q_w[7][2], Q_w[7][3], Q_w[7][4], Q_w[7][5], F_x7);
        uint32_t q67 = Q_w[6][7] & e_fast_mask;
        for (int e = 0; e < 12; e++) {
            uint64_t fb = F_base[e] ^ (0ULL - (uint64_t)((C_w >> e) & 1u));
            uint64_t f6 = F_x6[e] ^ (0ULL - (uint64_t)((L_w[6] >> e) & 1u));
            uint64_t f7 = F_x7[e] ^ (0ULL - (uint64_t)((L_w[7] >> e) & 1u));
            uint64_t c67 = 0ULL - (uint64_t)((q67 >> e) & 1u);
            F_q[0][e] = fb;
            F_q[1][e] = fb ^ f6;
            F_q[2][e] = fb ^ f7;
            F_q[3][e] = fb ^ f6 ^ f7 ^ c67;
        }
        for (int bi = 0; bi < 12; bi++) {
            for (int bj = 0; bj < 12; bj++) Q_b12[bi][bj] = 0u;
            d_flip_lo[bi] = 0u;
            q_dflip[0][bi] = q_dflip[1][bi] = q_dflip[2][bi] = q_dflip[3][bi] = 0u;
            for (int e = 0; e < 12; e++) L_blk[bi][e] = 0ULL;
        }
        for (int bi = 0; bi < d_blk; bi++) {
            int wi = 8 + bi;
            d_flip_lo[bi] = (uint16_t)((L_w[wi] ^ ((bi >= 1) ? Q_w[wi][wi - 1] : 0u)) & e_fast_mask);
            uint16_t d6 = (uint16_t)(Q_w[wi][6] & e_fast_mask);
            uint16_t d7 = (uint16_t)(Q_w[wi][7] & e_fast_mask);
            q_dflip[0][bi] = 0u;
            q_dflip[1][bi] = d6;
            q_dflip[2][bi] = d7;
            q_dflip[3][bi] = (uint16_t)(d6 ^ d7);
            stage_e_eval_lin6_vec12(Q_w[wi][0], Q_w[wi][1], Q_w[wi][2], Q_w[wi][3], Q_w[wi][4], Q_w[wi][5], L_blk[bi]);
            hi_Q_blk0[bi] = ((uint64_t)(Q_w[wi][0] >> e_fast))
                          | (((uint64_t)(Q_w[wi][1] >> e_fast)) << 16)
                          | (((uint64_t)(Q_w[wi][2] >> e_fast)) << 32)
                          | (((uint64_t)(Q_w[wi][3] >> e_fast)) << 48);
            hi_Q_blk1[bi] = ((uint64_t)(Q_w[wi][4] >> e_fast))
                          | (((uint64_t)(Q_w[wi][5] >> e_fast)) << 16)
                          | (((uint64_t)(Q_w[wi][6] >> e_fast)) << 32)
                          | (((uint64_t)(Q_w[wi][7] >> e_fast)) << 48);
            for (int bj = 0; bj < d_blk; bj++) Q_b12[bi][bj] = (uint16_t)(Q_w[wi][8 + bj] & e_fast_mask);
        }

        /* Compact 64-entry hi_C_lo[64], hi_C_hi[64], hi_C_cross[64][6] (replaces 4096-entry hi_C_seq -> 40x cheaper!) */
        uint16_t hi_C_lo[64], hi_C_hi[64];
        hi_C_lo[0] = (uint16_t)(C_w >> e_fast);
        for (int a = 0; a < h0_bits; a++) {
            int half = 1 << a;
            uint16_t la = (uint16_t)(L_w[8 + a] >> e_fast);
            uint16_t rlin[32]; rlin[0] = la;
            hi_C_lo[half] = (uint16_t)(hi_C_lo[0] ^ la);
            for (int lm = 1; lm < half; lm++) {
                int b = (int)CTZ8[lm];
                uint16_t rl = (uint16_t)(rlin[lm ^ (1 << b)] ^ (uint16_t)(Q_w[8 + a][8 + b] >> e_fast));
                rlin[lm] = rl;
                hi_C_lo[half + lm] = (uint16_t)(hi_C_lo[lm] ^ rl);
            }
        }
        hi_C_hi[0] = 0u;
        for (int a = 0; a < h1_bits; a++) {
            int half = 1 << a;
            uint16_t la = (uint16_t)(L_w[14 + a] >> e_fast);
            uint16_t rlin[32]; rlin[0] = la;
            hi_C_hi[half] = la;
            for (int lm = 1; lm < half; lm++) {
                int b = (int)CTZ8[lm];
                uint16_t rl = (uint16_t)(rlin[lm ^ (1 << b)] ^ (uint16_t)(Q_w[14 + a][14 + b] >> e_fast));
                rlin[lm] = rl;
                hi_C_hi[half + lm] = (uint16_t)(hi_C_hi[lm] ^ rl);
            }
        }


        uint64_t hi_L0_base = ((uint64_t)(L_w[0] >> e_fast))
                            | (((uint64_t)(L_w[1] >> e_fast)) << 16)
                            | (((uint64_t)(L_w[2] >> e_fast)) << 32)
                            | (((uint64_t)(L_w[3] >> e_fast)) << 48);
        uint64_t hi_L1_base = ((uint64_t)(L_w[4] >> e_fast))
                            | (((uint64_t)(L_w[5] >> e_fast)) << 16)
                            | (((uint64_t)(L_w[6] >> e_fast)) << 32)
                            | (((uint64_t)(L_w[7] >> e_fast)) << 48);
        uint64_t hi_L0_lo[64], hi_L1_lo[64], hi_L0_hi[64], hi_L1_hi[64];
        hi_L0_lo[0] = hi_L0_base; hi_L1_lo[0] = hi_L1_base;
        for (int b = 0; b < h0_bits; b++) {
            int h = 1 << b;
            uint64_t v0 = hi_Q_blk0[b], v1 = hi_Q_blk1[b];
            for (int k = 0; k < h; k++) {
                hi_L0_lo[h + k] = hi_L0_lo[k] ^ v0;
                hi_L1_lo[h + k] = hi_L1_lo[k] ^ v1;
            }
        }
        hi_L0_hi[0] = 0ULL; hi_L1_hi[0] = 0ULL;
        for (int b = 0; b < h1_bits; b++) {
            int h = 1 << b;
            uint64_t v0 = hi_Q_blk0[6 + b], v1 = hi_Q_blk1[6 + b];
            for (int k = 0; k < h; k++) {
                hi_L0_hi[h + k] = hi_L0_hi[k] ^ v0;
                hi_L1_hi[h + k] = hi_L1_hi[k] ^ v1;
            }
        }

        uint16_t Q_w_hi[8][8];
        for (int a = 0; a < 8; a++)
            for (int b = 0; b < 8; b++)
                Q_w_hi[a][b] = (uint16_t)(Q_w[a][b] >> e_fast);
        uint16_t hi_quad_64[64];
        hi_quad_64[0] = 0u;
        for (int a = 0; a < 6; a++) {
            int half = 1 << a;
            uint16_t row_lin[32];
            row_lin[0] = 0u;
            hi_quad_64[half] = 0u;
            for (int lm = 1; lm < half; lm++) {
                int b = (int)CTZ8[lm];
                uint16_t rl = (uint16_t)(row_lin[lm ^ (1 << b)] ^ Q_w_hi[a][b]);
                row_lin[lm] = rl;
                hi_quad_64[half + lm] = (uint16_t)(hi_quad_64[lm] ^ rl);
            }
        }
        uint64_t hi_L0_x6 = ((uint64_t)Q_w_hi[6][0]) | (((uint64_t)Q_w_hi[6][1]) << 16)
                          | (((uint64_t)Q_w_hi[6][2]) << 32) | (((uint64_t)Q_w_hi[6][3]) << 48);
        uint64_t hi_L0_x7 = ((uint64_t)Q_w_hi[7][0]) | (((uint64_t)Q_w_hi[7][1]) << 16)
                          | (((uint64_t)Q_w_hi[7][2]) << 32) | (((uint64_t)Q_w_hi[7][3]) << 48);
        uint64_t hi_L1_x6 = ((uint64_t)Q_w_hi[6][4]) | (((uint64_t)Q_w_hi[6][5]) << 16);
        uint64_t hi_L1_x7 = ((uint64_t)Q_w_hi[7][4]) | (((uint64_t)Q_w_hi[7][5]) << 16);
        uint64_t hi_L0_qx[4] = {0ULL, hi_L0_x6, hi_L0_x7, hi_L0_x6 ^ hi_L0_x7};
        uint64_t hi_L1_qx[4] = {0ULL, hi_L1_x6, hi_L1_x7, hi_L1_x6 ^ hi_L1_x7};
        uint32_t hi_C_q67[4] = {0u, 0u, 0u, (uint32_t)Q_w_hi[6][7]};
        g_e_scalar_wops += (uint64_t)(1600ULL + ((uint64_t)d_blk << 7) + (uint64_t)((h0_sz + h1_sz) << 4));

        /* Budget-guarded step count (multiple of 16 when blocked, strictly zero cap overruns!) */
        uint32_t steps_done = blk_steps;
        uint64_t blk_cost = (d_blk >= 4) ? (72ULL << d_blk) : (104ULL << d_blk);
        uint64_t gcost = blk_cost;
        int use_blk16 = (d_blk >= 4);
        if (budget_exceeded(blk_cost + 32768ULL)) {
            uint64_t rem = (g_cap_wops > cur_tot_wops() + 32768ULL) ? (g_cap_wops - cur_tot_wops() - 32768ULL) : 0ULL;
            if (use_blk16) {
                uint32_t nb = 0; gcost = 0;
                for (int sh = d_blk - 4; sh >= 0; sh--) {
                    uint32_t bit = 1u << sh;
                    uint64_t addc = 1152ULL << sh;
                    if (((nb + bit) << 4) <= blk_steps && gcost + addc <= rem) { nb += bit; gcost += addc; }
                }
                steps_done = nb << 4;
            } else {
                steps_done = 0; gcost = 0;
                for (int sh = d_blk; sh >= 0; sh--) {
                    uint32_t bit = 1u << sh;
                    uint64_t addc = 104ULL << sh;
                    if (steps_done + bit <= blk_steps && gcost + addc <= rem) { steps_done += bit; gcost += addc; }
                }
            }
            if (steps_done == 0) return 0;
        }
        g_e_vec256_wops += gcost;
        res->orig_pairs += (((uint64_t)steps_done) << (8 + m));

        uint16_t surv_step[512];
        uint64_t surv_mask[512];
        uint64_t (*D_base)[16] = G.E.D_base;
        uint64_t (*D_init)[16] = G.E.D_init;
        uint64_t (*D_q6)[16]   = G.E.D_q6;
        uint64_t (*D_q7)[16]   = G.E.D_q7;
        uint64_t Q6_fib[16][8];
        uint64_t (*Q03_M)[16][4] = G.E.Q03_M;
        for (int e = 0; e < 12; e++) {
            Q6_fib[e][0] = 0ULL - (uint64_t)((Q_b12[0][1] >> e) & 1u);
            Q6_fib[e][1] = 0ULL - (uint64_t)((Q_b12[0][2] >> e) & 1u);
            Q6_fib[e][2] = 0ULL - (uint64_t)((Q_b12[0][3] >> e) & 1u);
            Q6_fib[e][3] = 0ULL - (uint64_t)((Q_b12[1][2] >> e) & 1u);
            Q6_fib[e][4] = 0ULL - (uint64_t)((Q_b12[1][3] >> e) & 1u);
            Q6_fib[e][5] = 0ULL - (uint64_t)((Q_b12[2][3] >> e) & 1u);
            for (int bi = 0; bi < d_blk; bi++) {
                D_base[e][bi] = L_blk[bi][e] ^ (0ULL - (uint64_t)((d_flip_lo[bi] >> e) & 1u));
                D_q6[e][bi]   = 0ULL - (uint64_t)((q_dflip[1][bi] >> e) & 1u);
                D_q7[e][bi]   = 0ULL - (uint64_t)((q_dflip[2][bi] >> e) & 1u);
            }
        }
        for (uint32_t bi = 4u; bi < (uint32_t)d_blk; bi++) {
            uint32_t q0 = Q_b12[0][bi], q1 = Q_b12[1][bi], q2 = Q_b12[2][bi], q3 = Q_b12[3][bi];
            uint64_t (*qm)[4] = &G.E.Q03_M[0][0] + ((bi - 4u) << 4);
            for (int e = 0; e < 12; e++) {
                qm[e][0] = 0ULL - (uint64_t)((q0 >> e) & 1u);
                qm[e][1] = 0ULL - (uint64_t)((q1 >> e) & 1u);
                qm[e][2] = 0ULL - (uint64_t)((q2 >> e) & 1u);
                qm[e][3] = 0ULL - (uint64_t)((q3 >> e) & 1u);
            }
        }
        g_e_scalar_wops += (uint64_t)(1024ULL + ((uint64_t)d_blk << 8));
        const uint32_t hi_mask = (1u << n_hi) - 1u;
        for (int q = 0; q < 4; q++) {
            if (q == 0) {
                for (int e = 0; e < 12; e++) for (int bi = 0; bi < d_blk; bi++) D_init[e][bi] = D_base[e][bi];
            } else if (q == 1) {
                for (int e = 0; e < 12; e++) for (int bi = 0; bi < d_blk; bi++) D_init[e][bi] = D_base[e][bi] ^ D_q6[e][bi];
            } else if (q == 2) {
                for (int e = 0; e < 12; e++) for (int bi = 0; bi < d_blk; bi++) D_init[e][bi] = D_base[e][bi] ^ D_q7[e][bi];
            } else {
                for (int e = 0; e < 12; e++) for (int bi = 0; bi < d_blk; bi++) D_init[e][bi] = D_base[e][bi] ^ D_q6[e][bi] ^ D_q7[e][bi];
            }
            int ns;
            if (use_blk16)
                ns = stage_e_scan_quad12_blk16(F_q[q], D_init, Q6_fib, Q03_M, Q_b12, steps_done >> 4, BLK_BI, BLK_BJ, surv_step, surv_mask, 512);
            else
                ns = stage_e_scan_quad12_1step(F_q[q], D_init, Q_b12, steps_done, BI_S, BJ_S, surv_step, surv_mask, 512);
            uint64_t qL0 = hi_L0_qx[q], qL1 = hi_L1_qx[q];
            uint32_t qC67 = hi_C_q67[q];
            for (int si = 0; si < ns; si++) {
                uint32_t step = surv_step[si];
                uint64_t pass = surv_mask[si];
                uint32_t yg = step ^ (step >> 1);
                uint32_t yg_lo = yg & 63u, yg_hi = yg >> 6;
                uint64_t raw_L1 = hi_L1_lo[yg_lo] ^ hi_L1_hi[yg_hi];
                uint64_t hi_L0 = (hi_L0_lo[yg_lo] ^ hi_L0_hi[yg_hi]) ^ qL0;
                uint64_t hi_L1 = raw_L1 ^ qL1;
                uint32_t hi_C_s = (uint32_t)(hi_C_lo[yg_lo] ^ hi_C_hi[yg_hi]) ^ qC67;
                uint32_t yh = yg_hi;
                while (yh) {
                    int a = (int)CTZ8[yh]; yh &= yh - 1u;
                    uint32_t yl = yg_lo;
                    while (yl) { int b = (int)CTZ8[yl]; yl &= yl - 1u; hi_C_s ^= (Q_w[14 + a][8 + b] >> e_fast); }
                }
                if (q & 1) hi_C_s ^= (uint32_t)((raw_L1 >> 32) & 0xFFFFu);
                if (q & 2) hi_C_s ^= (uint32_t)((raw_L1 >> 48) & 0xFFFFu);
                while (pass) {
                    int bit = ctz64_lut(pass); pass &= pass - 1ULL;
                    uint32_t hi_val = hi_C_s ^ (uint32_t)hi_quad_64[bit];
                    hi_val ^= ((uint32_t)hi_L0) & (0u - (uint32_t)(bit & 1));
                    hi_val ^= ((uint32_t)(hi_L0 >> 16)) & (0u - (uint32_t)((bit >> 1) & 1));
                    hi_val ^= ((uint32_t)(hi_L0 >> 32)) & (0u - (uint32_t)((bit >> 2) & 1));
                    hi_val ^= ((uint32_t)(hi_L0 >> 48)) & (0u - (uint32_t)((bit >> 3) & 1));
                    hi_val ^= ((uint32_t)hi_L1) & (0u - (uint32_t)((bit >> 4) & 1));
                    hi_val ^= ((uint32_t)(hi_L1 >> 16)) & (0u - (uint32_t)((bit >> 5) & 1));
                    if (budget_exceeded(88ULL + 12000ULL)) return 0;
                    g_e_scalar_wops += 88ULL;
                    if ((hi_val & hi_mask) == 0u) {
                        if (budget_exceeded(12000ULL)) return 0;
                        int lane = (q << 6) | bit;
                        uint32_t w_mask = (uint32_t)lane | (yg << 8);
                        uint32_t u_val = u0;
                        uint32_t wm = w_mask;
                        uint64_t rec_ops = 128ULL;
                        while (wm) { int i = ctz32_lut(wm); wm &= wm - 1u; u_val ^= W[i]; rec_ops += 24ULL; }
                        uint64_t B1[25];
                        z_copy_u64(B1, B1_y, 25);
                        uint32_t ut = u_val;
                        while (ut) {
                            int b = ctz32_lut(ut); ut &= ut - 1u;
                            const uint64_t *db = &G.E.dB1_t[0][0] + (((uint64_t)(uint32_t)b) << 5);
                            B1[0]^=db[0];   B1[1]^=db[1];   B1[2]^=db[2];   B1[3]^=db[3];   B1[4]^=db[4];
                            B1[5]^=db[5];   B1[6]^=db[6];   B1[7]^=db[7];   B1[8]^=db[8];   B1[9]^=db[9];
                            B1[10]^=db[10]; B1[11]^=db[11]; B1[12]^=db[12]; B1[13]^=db[13]; B1[14]^=db[14];
                            B1[15]^=db[15]; B1[16]^=db[16]; B1[17]^=db[17]; B1[18]^=db[18]; B1[19]^=db[19];
                            B1[20]^=db[20]; B1[21]^=db[21]; B1[22]^=db[22]; B1[23]^=db[23]; B1[24]^=db[24];
                            rec_ops += 64ULL;
                        }
                        int hit = stage_e_check_5r_from_B1(B1);
                        g_e_scalar_wops += 1150ULL + rec_ops;
                        if (hit) {
                            if (budget_exceeded((R5_C5_REF_OPS << 1) + 4096ULL)) return 0;
                            uint64_t Ma[25], Mb[25], Sa[25], Sb[25];
                            z_copy_u64(Ma, M_work, 25);
                            uint32_t ut2 = u_val;
                            while (ut2) {
                                int b = ctz32_lut(ut2); ut2 &= ut2 - 1u;
                                for (int l = 0; l < 17; l++) Ma[l] ^= G.E.basis_t[b][l];
                            }
                            uint64_t yt2 = y_cur;
                            while (yt2) {
                                int oi = ctz64_lut(yt2); yt2 &= yt2 - 1ULL;
                                int b = d_u + oi;
                                for (int l = 0; l < 17; l++) Ma[l] ^= G.E.basis_t[b][l];
                            }
                            for (int l = 0; l < 25; l++) Mb[l] = Ma[l] ^ g_hand.DM[l];
                            keccak_p(Ma, Sa, 5);
                            keccak_p(Mb, Sb, 5);
                            g_e_scalar_wops += (R5_C5_REF_OPS << 1) + 3072ULL;
                            if (Sa[0] == Sb[0] && Sa[1] == Sb[1] && Sa[2] == Sb[2] && Sa[3] == Sb[3]) {
                                res->found = 1;
                                g_has_win_handoff = 1;
                                g_win_y_cur = y_cur;
                                g_win_u_val = u_val;
                                g_win_step = step;
                                g_win_lane = lane;
                                g_win_m = m;
                                g_win_d_blk = d_blk;
                                if (!g_hand.is_2blk) {
                                    res->msg_len = 135;
                                    for (int i = 0; i < 135; i++) {
                                        res->ma[i] = (uint8_t)((Ma[i >> 3] >> ((i & 7) << 3)) & 0xFFu);
                                        res->mb[i] = (uint8_t)((Mb[i >> 3] >> ((i & 7) << 3)) & 0xFFu);
                                    }
                                } else {
                                    res->msg_len = 271;
                                    for (int i = 0; i < 136; i++) {
                                        uint8_t b1 = (uint8_t)((g_hand.M1[i >> 3] >> ((i & 7) << 3)) & 0xFFu);
                                        res->ma[i] = b1;
                                        res->mb[i] = b1;
                                    }
                                    for (int i = 0; i < 135; i++) {
                                        uint64_t wa = Ma[i >> 3] ^ g_hand.st1_full[i >> 3];
                                        uint64_t wb = Mb[i >> 3] ^ g_hand.st1_full[i >> 3];
                                        res->ma[136 + i] = (uint8_t)((wa >> ((i & 7) << 3)) & 0xFFu);
                                        res->mb[136 + i] = (uint8_t)((wb >> ((i & 7) << 3)) & 0xFFu);
                                    }
                                }
                                for (int l = 0; l < 4; l++)
                                    for (int b = 0; b < 8; b++)
                                        res->digest[(l << 3) + b] = (uint8_t)((Sa[l] >> (b << 3)) & 0xFFu);
                                return 1;
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}
/* EVOLVE-BLOCK-END G3_STAGE_E */

/* =========================================================================
 * EVOLVE-BLOCK-START G4_ARCH_ROUTER
 * Top-level architecture router (2 = 2-block M1-sculpted)
 * ========================================================================= */
void r5_solve_seed(uint64_t seed, uint64_t cap_comps, R5RunResult *res) {
    z_zero_bytes(res, sizeof(*res));
    z_zero_bytes(&g_hand, sizeof(g_hand));

    g_cap_wops = mul1355(cap_comps);
    g_p_wops = 0;
    g_c_wops = 0;
    g_e_scalar_wops = 0;
    g_e_vec256_wops = 0;

    res->arch_id = 2;
    res->cap_wops = g_cap_wops;

    uint64_t rng = seed ^ 0x243f6a8885a308d3ULL;
    xorshift64(&rng); xorshift64(&rng);

    if (g_cap_wops <= R5_IO_RESERVE + 600000ULL) goto done;
    if (!stage_p_init()) goto done;

    /* Multi-attempt Early-Restart / Tail-Truncation Scheduler (100% inside single global g_cap_wops!) */
    const uint64_t W_60K  = mul1355(60000ULL);
    const uint64_t W_100K = mul1355(100000ULL);
    const uint64_t W_120K = mul1355(120000ULL);
    const uint64_t W_220K = mul1355(220000ULL);
    const uint64_t W_320K = mul1355(320000ULL);
    const uint64_t W_440K = mul1355(440000ULL);

    /* Single online 8192-try M1 Capacity Sculpting retaining Top-8 distinct best M1 states! */
    uint64_t top_M1[8][32], top_st1[8][32];
    int top_dec[8];
    for (int k = 0; k < 8; k++) { top_dec[k] = -1; z_zero_u64(top_M1[k], 17); z_zero_u64(top_st1[k], 25); }
    for (int t = 0; t < 8192; t++) {
        if (budget_exceeded(20000ULL)) break;
        uint64_t cand_st[25], out_st[25];
        for (int l = 0; l < 17; l++) cand_st[l] = xorshift64(&rng);
        for (int l = 17; l < 25; l++) cand_st[l] = 0ULL;
        keccak_p(cand_st, out_st, 5);
        g_p_wops += R5_C5_REF_OPS + 256ULL;
        uint64_t bad2 = ~(out_st[17] ^ out_st[22]);
        uint64_t bad3 = ~(out_st[18] ^ out_st[23]);
        uint64_t bad4 = ~(out_st[19] ^ out_st[24]);
        uint8_t p8 = (uint8_t)(0x86u ^ (uint8_t)((out_st[16] >> 56) & 0xFFu));
        uint8_t c41 = (uint8_t)((out_st[21] >> 56) & 0xFFu);
        int mvc = pop64_lut(bad2 | rol64(bad4, 14)) + pop64_lut(bad3) + (int)POP8[(uint8_t)(~(p8 ^ c41))];
        int dec = 200 - mvc;
        if (dec > top_dec[7]) {
            int pos = 7;
            while (pos > 0 && dec > top_dec[pos - 1]) {
                top_dec[pos] = top_dec[pos - 1];
                z_copy_u64(top_M1[pos], top_M1[pos - 1], 17);
                z_copy_u64(top_st1[pos], top_st1[pos - 1], 25);
                pos--;
            }
            top_dec[pos] = dec;
            z_copy_u64(top_M1[pos], cand_st, 17);
            z_copy_u64(top_st1[pos], out_st, 25);
            g_p_wops += 1024ULL;
        }
    }

    for (int outer_att = 0; outer_att < 8 && !res->found; outer_att++) {
        if (top_dec[outer_att] < 0) break;
        uint64_t used = cur_tot_wops();
        if (used + W_120K >= g_cap_wops) break;
        uint64_t rem = g_cap_wops - used;

        g_hand.arch_id = 2;
        g_hand.is_2blk = 1;
        z_copy_u64(g_hand.M1, top_M1[outer_att], 17);
        z_copy_u64(g_hand.st1_full, top_st1[outer_att], 25);
        for (int l = 0; l < 8; l++) g_hand.C1_cap[l] = top_st1[outer_att][17 + l];
        uint8_t pad_byte = (uint8_t)(0x86u ^ (uint8_t)((top_st1[outer_att][16] >> 56) & 0xFFu));

        uint64_t c_slice = (rem > W_440K) ? W_320K : ((rem > W_100K) ? (rem - W_100K) : (rem >> 1));
        int bw_cur = 110;
        int min_nin = 48;
        if (stage_c_connect(&rng, g_hand.C1_cap, pad_byte, bw_cur, min_nin, c_slice)) {
            res->c_ok = 1;
            if (g_hand.n_in > res->n_in) res->n_in = g_hand.n_in;
            uint64_t rem_after_c = (g_cap_wops > cur_tot_wops()) ? (g_cap_wops - cur_tot_wops()) : 0ULL;
            int min_m = (rem_after_c >= W_220K) ? 6 : 5;
            uint64_t m6_slice = W_60K;
            int er = stage_e_search(&rng, res, min_m, m6_slice);
            if (er == 1) break;
            if (er == 0) {
                /* Exhausted Y_out or hit global cap */
                if (budget_exceeded(W_120K)) break;
            }
            /* er == -1: rejected weak m<=5 or m==6 slice elapsed -> loop to fresh M1 + Stage C! */
        }
    }

done:
    res->p_wops = g_p_wops;
    res->c_wops = g_c_wops;
    res->e_scalar_wops = g_e_scalar_wops;
    res->e_vec256_wops = g_e_vec256_wops;
    res->e_wops = g_e_scalar_wops + g_e_vec256_wops;
    res->tot_wops = cur_tot_wops();
}
/* EVOLVE-BLOCK-END G4_ARCH_ROUTER */

/* =========================================================================
 * Freestanding Linux ELF Runtime (ZERO libc, ZERO ld-linux, ZERO malloc!)
 * Supports both aarch64 and x86_64 Linux via raw write + exit_group syscalls.
 * ========================================================================= */
#if defined(__linux__) && !defined(R5_HOST_MAIN)

#if defined(__aarch64__)
static inline int64_t sys_write(int fd, const void *buf, uint64_t len) {
    register int64_t x0 __asm__("x0") = fd;
    register uint64_t x1 __asm__("x1") = (uint64_t)buf;
    register uint64_t x2 __asm__("x2") = len;
    register int64_t x8 __asm__("x8") = 64; /* __NR_write */
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x1), "r"(x2), "r"(x8) : "memory");
    return x0;
}
static inline __attribute__((noreturn)) void sys_exit(int code) {
    register int64_t x0 __asm__("x0") = code;
    register int64_t x8 __asm__("x8") = 94; /* __NR_exit_group */
    __asm__ volatile("svc #0" : : "r"(x0), "r"(x8) : "memory");
    for (;;) {}
}
#elif defined(__x86_64__)
static inline int64_t sys_write(int fd, const void *buf, uint64_t len) {
    int64_t ret;
    __asm__ volatile(
        "syscall"
        : "=a"(ret)
        : "a"(1LL), "D"((int64_t)fd), "S"(buf), "d"(len)
        : "rcx", "r11", "memory"
    );
    return ret;
}
static inline __attribute__((noreturn)) void sys_exit(int code) {
    __asm__ volatile(
        "syscall"
        :
        : "a"(231LL), "D"((int64_t)code)
        : "rcx", "r11", "memory"
    );
    for (;;) {}
}
#else
#error "Unsupported Linux architecture for freestanding syscalls"
#endif

static char g_obuf[4096];
static uint32_t g_olen = 0;

static void obuf_flush(void) {
    uint32_t off = 0;
    while (off < g_olen) {
        int64_t n = sys_write(1, g_obuf + off, (uint64_t)(g_olen - off));
        if (n <= 0) break;
        off += (uint32_t)n;
        g_out_wops += 16ULL;
    }
    g_olen = 0;
}

static inline void obuf_ch(char c) {
    if (g_olen >= (uint32_t)sizeof(g_obuf)) obuf_flush();
    g_obuf[g_olen++] = c;
    g_out_wops += 4ULL;
}

static void obuf_str(const char *s) {
    while (*s) {
        obuf_ch(*s++);
    }
}

static void obuf_u64(uint64_t v) {
    char tmp[24];
    int n = 0;
    if (v == 0ULL) {
        obuf_ch('0');
        return;
    }
    /* Division-free decimal conversion via repeated subtract of powers of 10 (ZERO div/mul!) */
    static const uint64_t P10[20] = {
        10000000000000000000ULL, 1000000000000000000ULL, 100000000000000000ULL,
        10000000000000000ULL,    1000000000000000ULL,    100000000000000ULL,
        10000000000000ULL,       1000000000000ULL,       100000000000ULL,
        10000000000ULL,          1000000000ULL,          100000000ULL,
        10000000ULL,             1000000ULL,             100000ULL,
        10000ULL,                1000ULL,                100ULL,
        10ULL,                   1ULL
    };
    int started = 0;
    for (int i = 0; i < 20; i++) {
        uint64_t p = P10[i];
        int d = 0;
        while (v >= p) {
            v -= p;
            d++;
            g_out_wops += 4ULL;
        }
        if (d || started) {
            tmp[n++] = (char)('0' + d);
            started = 1;
        }
        g_out_wops += 4ULL;
    }
    for (int i = 0; i < n; i++) obuf_ch(tmp[i]);
}

static void obuf_hex_u64(uint64_t v) {
    static const char HX[16] = "0123456789abcdef";
    for (int sh = 60; sh >= 0; sh -= 4) {
        obuf_ch(HX[(v >> sh) & 15ULL]);
    }
}

static void obuf_hex_bytes(const uint8_t *buf, int len) {
    static const char HX[16] = "0123456789abcdef";
    for (int i = 0; i < len; i++) {
        obuf_ch(HX[(buf[i] >> 4) & 15u]);
        obuf_ch(HX[buf[i] & 15u]);
    }
}

static uint64_t parse_u64(const char *s) {
    uint64_t v = 0;
    while (*s >= '0' && *s <= '9') {
        /* v = v * 10 + digit without mul: (v << 3) + (v << 1) */
        v = (v << 3) + (v << 1) + (uint64_t)(*s - '0');
        s++;
        g_out_wops += 6ULL;
    }
    return v;
}

static int str_eq(const char *a, const char *b) {
    while (*a && *b) {
        g_out_wops += 4ULL;
        if (*a != *b) return 0;
        a++; b++;
    }
    return (*a == 0 && *b == 0);
}

static R5RunResult g_res;

void fs_main(int argc, char **argv) {
    g_out_wops = 64ULL;
    if (argc >= 2 && str_eq(argv[1], "kat")) {
        uint8_t d24_empty[32], d24_abc[32], d5_empty[32], d5_abc[32];
        const uint8_t abc[3] = {'a', 'b', 'c'};
        r5_kat_sha3_256(abc, 0, 24, d24_empty);
        r5_kat_sha3_256(abc, 3, 24, d24_abc);
        r5_kat_sha3_256(abc, 0, 5, d5_empty);
        r5_kat_sha3_256(abc, 3, 5, d5_abc);
        obuf_str("kat24_empty="); obuf_hex_bytes(d24_empty, 32); obuf_ch('\n');
        obuf_str("kat24_abc=");   obuf_hex_bytes(d24_abc, 32);   obuf_ch('\n');
        obuf_str("kat5_empty=");  obuf_hex_bytes(d5_empty, 32);  obuf_ch('\n');
        obuf_str("kat5_abc=");    obuf_hex_bytes(d5_abc, 32);    obuf_ch('\n');
        obuf_flush();
        sys_exit(0);
    }

    uint64_t seed = (argc >= 2) ? parse_u64(argv[1]) : 90000ULL;
    uint64_t cap_comps = (argc >= 3) ? parse_u64(argv[2]) : 500000ULL;
    g_dump_handoff = (argc >= 4 && str_eq(argv[3], "handoff")) ? 1 : 0;
    g_has_win_handoff = 0;

    r5_solve_seed(seed, cap_comps, &g_res);

    /* Hard runtime invariant #1: ZERO cap overruns permitted (cf6e74b3 guard) */
    if (g_res.cap_wops > 0ULL && g_res.tot_wops > g_res.cap_wops) {
        sys_exit(99);
    }

    obuf_str("seed=");       obuf_u64(seed);
    obuf_str(" found=");     obuf_u64((uint64_t)g_res.found);
    obuf_str(" tot_wops=");  obuf_u64(g_res.tot_wops);
    obuf_str(" cap_wops=");  obuf_u64(g_res.cap_wops);
    obuf_str(" p_wops=");    obuf_u64(g_res.p_wops);
    obuf_str(" c_wops=");    obuf_u64(g_res.c_wops);
    obuf_str(" e_sc_wops="); obuf_u64(g_res.e_scalar_wops);
    obuf_str(" e_vec_wops=");obuf_u64(g_res.e_vec256_wops);
    obuf_str(" c_ok=");      obuf_u64((uint64_t)g_res.c_ok);
    obuf_str(" n_in=");      obuf_u64((uint64_t)g_res.n_in);
    obuf_str(" m=");         obuf_u64((uint64_t)g_res.fiber_m);
    obuf_str(" orig_pairs=");obuf_u64(g_res.orig_pairs);
    obuf_str(" msg_len=");   obuf_u64((uint64_t)g_res.msg_len);
    obuf_str(" out_wops=");  obuf_u64(g_out_wops);
    if (g_res.found) {
        obuf_str(" digest="); obuf_hex_bytes(g_res.digest, 32);
        obuf_str(" ma=");     obuf_hex_bytes(g_res.ma, g_res.msg_len);
        obuf_str(" mb=");     obuf_hex_bytes(g_res.mb, g_res.msg_len);
    }
    obuf_ch('\n');
    obuf_flush();

    /* Hard runtime invariant #2: actual CLI+stdout ops strictly <= pre-charged R5_IO_RESERVE (in normal mode) */
    if (!g_dump_handoff && g_out_wops > R5_IO_RESERVE) {
        sys_exit(98);
    }

    /* Optional diagnostic handoff export ONLY for generating organizer Docker blind replay fixtures */
    if (g_dump_handoff && g_res.found && g_has_win_handoff) {
        obuf_str("HANDOFF_BEGIN\n");
        obuf_str("n_in="); obuf_u64((uint64_t)g_hand.n_in);
        obuf_str(" m="); obuf_u64((uint64_t)g_win_m);
        obuf_str(" d_blk="); obuf_u64((uint64_t)g_win_d_blk);
        obuf_str(" y_cur="); obuf_hex_u64(g_win_y_cur);
        obuf_str(" u_val="); obuf_hex_u64((uint64_t)g_win_u_val);
        obuf_str(" step="); obuf_u64((uint64_t)g_win_step);
        obuf_str(" lane="); obuf_u64((uint64_t)g_win_lane);
        obuf_ch('\n');
        obuf_str("M1="); for (int l = 0; l < 17; l++) obuf_hex_u64(g_hand.M1[l]); obuf_ch('\n');
        obuf_str("ST1="); for (int l = 0; l < 25; l++) obuf_hex_u64(g_hand.st1_full[l]); obuf_ch('\n');
        obuf_str("M0="); for (int l = 0; l < 25; l++) obuf_hex_u64(g_hand.M0[l]); obuf_ch('\n');
        obuf_str("DM="); for (int l = 0; l < 25; l++) obuf_hex_u64(g_hand.DM[l]); obuf_ch('\n');
        for (int i = 0; i < g_hand.n_in; i++) {
            obuf_str("V"); obuf_u64((uint64_t)i); obuf_ch('=');
            for (int l = 0; l < 17; l++) obuf_hex_u64(g_hand.V_bas[i][l]);
            obuf_ch('\n');
        }
        obuf_str("HANDOFF_END\n");
        obuf_flush();
    }
    sys_exit(0);
}

#if defined(__aarch64__)
__asm__(
    ".text\n"
    ".global _start\n"
    ".type _start, %function\n"
    "_start:\n"
    "    ldr x0, [sp]\n"
    "    add x1, sp, #8\n"
    "    and sp, x1, #-16\n"
    "    sub sp, sp, #16\n"
    "    bl fs_main\n"
    "    mov x0, #0\n"
    "    mov x8, #94\n"
    "    svc #0\n"
);
#elif defined(__x86_64__)
__asm__(
    ".text\n"
    ".global _start\n"
    ".type _start, @function\n"
    "_start:\n"
    "    movq (%rsp), %rdi\n"
    "    leaq 8(%rsp), %rsi\n"
    "    andq $-16, %rsp\n"
    "    call fs_main\n"
    "    movq $231, %rax\n"
    "    xorq %rdi, %rdi\n"
    "    syscall\n"
);
#endif

#elif defined(R5_HOST_MAIN)
#include <stdio.h>
#include <stdlib.h>
static R5RunResult g_res;
int main(int argc, char **argv) {
    uint64_t seed = (argc >= 2) ? strtoull(argv[1], NULL, 10) : 90000ULL;
    uint64_t cap = (argc >= 3) ? strtoull(argv[2], NULL, 10) : 500000ULL;
    r5_solve_seed(seed, cap, &g_res);
    printf("seed=%llu found=%d tot_wops=%llu cap_wops=%llu p_wops=%llu c_wops=%llu e_sc_wops=%llu e_vec_wops=%llu c_ok=%d n_in=%d m=%d\n",
           (unsigned long long)seed, g_res.found,
           (unsigned long long)g_res.tot_wops, (unsigned long long)g_res.cap_wops,
           (unsigned long long)g_res.p_wops, (unsigned long long)g_res.c_wops,
           (unsigned long long)g_res.e_scalar_wops, (unsigned long long)g_res.e_vec256_wops,
           g_res.c_ok, g_res.n_in, g_res.fiber_m);
    return (g_res.cap_wops > 0 && g_res.tot_wops > g_res.cap_wops) ? 99 : 0;
}
#endif
```
