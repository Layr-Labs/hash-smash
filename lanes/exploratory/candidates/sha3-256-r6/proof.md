# SHA3-256 Round 6: Capacity-Sculpted 9-Lane CSE, Joint Polarity-Crushed 11-Bit Register Step, and Compact-DP Search

## 1. Claim and Resources

This package prices an ordinary distinguished-point birthday collision search for two distinct 271-byte two-block messages `M_1 || M_2(u)` with the same `sha3-256-r6-prefix-v1` digest (exact FIPS 202 rate 1088 / capacity 512, all-zero 1600-bit IV, prefix rounds 0..5 on every absorbed block, suffix `0x06` + `pad10*1`). It claims no weakness in full 24-round SHA3-256. Under `H1-random-function-model` in Section 6, one bounded attempt succeeds with probability at least `0.39`.

The exact worst-case (program-enforced) 256-bit word-RAM ledger has `N = 33059042178859087598027305056389160887771` word operations. One `sha3-256-r6` target permutation costs `C = 1626`, so exact `log2(N/C) = 123.93505717938580993780230825482622099296642462390513163925546339157286190732363352408263422680122516193816803806439112866626147387534299499510664551572702154439646259122896732020513753041164412945986` and the upward-rounded claim is **`123.93506`**. Peak resident online memory is `1,048,570` bytes (`<= 1,048,576` B, `memory_log2_bytes = 20`), and every sequential offline construction phase has peak memory / peak RSS `<= 745,472` bytes (`<= 1,048,576` B). Total preprocessing is `27,540,930,297,856` word operations (`16937841511.5966` target compressions, exact `log2 = 33.979530984173767351156...`, declared upward as `preprocessing_log2 = 34`) and `nonuniform_advice_log2_bytes = 0`.

## 2. Target Semantics and Two-Block Injective 9-Lane CSE Embedding

Fix the first 136-byte block `M_1 = le64(4233557967) || 0^128` (`seed = 4233557967 < 2^32`). Absorbing `M_1` from the all-zero FIPS 202 IV and applying 6 prefix rounds of `Keccak-f[1600]` yields the fixed intermediate state `st_m1` whose 512-bit capacity `cap = st_m1[17..24]` has `93/128` active `chi_0` firewall bits (`fw9 = 93`) and `28/64` active `B1[3,4]` XOR bits. Using `delta = 0xe3f5248cf8d98ac6` (computed in closed form via `(1 + z^3 + z^4)^(-1)` over `GF(2)[z]/(z^64+1)` to force `B1[4,4] = 1` across all 64 slices) and `c0_sign = 0` determines the fixed base absorbed state `st0` with `top16 = ((st_m1[16] >> 56) ^ 0x86) & 0xFF`.

Write a 256-bit walk point `u` as four little-endian 64-bit lanes `(u_0, u_1, u_2, u_3)` and apply the fixed polarity mask `u_flips = [0x3b575106d0a41199, 0x4e5f162055e6bd50, 0x502481191a8b86b3, 0xda6e2204be02fc4a]`: `(w0, v1, v2, v3) = u xor u_flips`. Define:
```
t23w = rol64(w0, 3) ^ rol64(v2, 43) ^ rol64(v3, 25)
c12  = t23w ^ rol64(v1, 10)
u0   = rol64(v1, 1) ^ rol64(v2, 62) ^ rol64(v3, 28) ^ t23w ^ rol64(c12, 1)
st(u) = st0 ^ {0: u0, 10: w0, 15: u0^w0, 1: v1, 11: v1, 2: v2, 12: v2, 3: v3, 13: v3}
M_2_padded_lanes[0..16] = st(u)[0..16] ^ st_m1[0..16]   (byte 135 == 0x86 identically)
M(u) = M_1 (136 B) || M_2_padded_bytes[0..134]          (271 bytes total)
```

**Injectivity Proof.** From `M(u)` (`271` bytes), lanes `1, 2, 3, 10` of Block 2 recover `v1, v2, v3, w0` uniquely via XOR with `st0 ^ st_m1`, and XOR with `u_flips` recovers `u` uniquely. Byte 135 of Block 2 is identically `0x86 = 0x06 | 0x80`, matching FIPS 202 `SHA3-256` padding for a 271-byte message. Define `g(u) = SHA3-256-r6(M(u)) xor PD` with `PD = ffffffff7ffffffe 0000000000000000 0000000000000000 0000000000000000`. Any collision `g(u) = g(u')` with `u != u'` yields distinct 271-byte messages `M(u) != M(u')` with identical full 256-bit `sha3-256-r6-prefix-v1` digests.

The 25 64-bit lanes of `st0` (lane order 0..24) are:
`844be2417dc3d95a 4172eee34bb1ac8f f5d43be9a50871a4 be46b87bad2c9a0c 5c83efed24174524 93ec8729f7c97ca5 6938e75e92e90ca0 5d6d583cd1a4604e 48447bf9faed683b adc8d4f79e27c1bc e3f5248cf8d98ac6 0000000000000000 0000000000000000 0000000000000000 52372b0861d83e43 6c1378d60836835a 6938e75e92e90ca0 5d6d583cd1a4604e 48447bf9faed683b adc8d4f79e27c1bc 93ec8729f7c97ca5 6938e75e92e90ca0 c49e974b2aea9f97 04d510bb2952fa3c 3233af48ff48b863`

The 25 64-bit lanes of `st_m1` (lane order 0..24) are:
`e1a5a0d533a04577 bec8876da3b723b7 1322409d064342ed c26a4869c2edbbff cfff8113ceea20f7 8d6423bb20c626cd d48a862754b681d5 24bbe7101722e0ee 8bf857e0bc1c6752 fd2b7df9af199c00 f2efdb8485806e0f 7a2291e8439ffc85 11d1123889c1ae35 df443836060b67bb 843c1dcb2f191741 ffe01065ecdf15d7 ef6b4753471deceb 5d6d583cd1a4604e 48447bf9faed683b adc8d4f79e27c1bc 93ec8729f7c97ca5 6938e75e92e90ca0 c49e974b2aea9f97 04d510bb2952fa3c 3233af48ff48b863`

## 3. Joint Polarity-Optimized 24,865-Op 11-Bit Register Step (`H_reg`, `H_code`)

One 256-bit register word carries one bit plane across `L = 256` parallel walks. The emitted straight-line register step has **`24865` operations** (`18466` XOR, `3440` AND, `2512` OR, `447` NOT): 704 XOR in r0 (`emb + chi0`, zero nonlinear gates), 2,454 ops in r1 (`theta1 + chi1`, 244 NOT), 6,403 ops in r2 (`theta2 + pinned chi2` via 1,024-entry truth-table-verified chained-AND/OR table, 131 NOT), 6,403 ops in r3 (zero-NOT orbit + 3 RC[3] NOTs), 6,405 ops in r4 (zero-NOT orbit + 5 RC[4]-folded NOTs), and 2,496 ops in r5 (4-lane output-cone tail, 64 NOTs).

Emitting `C_r -> D_r` in a sliding `z`-window and computing each `chi_r` row's 5 `B_r` inputs on demand, combined with lowest-free last-use allocation that maps final digest plane `j` directly to register `j` (`0..255`, zero inter-step moves), peaks at **`1925` registers** (`0..1924 <= 2,047`, fitting native 11-bit register fields!). It encodes into `183` 14-bit, `18953` 25-bit, and `5729` 36-bit records (`18872` in-place ops), occupying **`85,329` bytes** under `H_code` (SHA-256 `d7aa0974aa1225beb12be3c330ca3d38b9cf8abed163cfbd34392b3d59a9d5bd`).

### 3.6 Machine Conventions (`H_reg` and `H_code`, Supporting)

**`H_reg` (declared register file, supporting).** The `collision-frontier-v5` cost model fixes no register count. This package declares `1,940` 256-bit registers (`62,080` bytes, fully counted in Section 5): `0..1924` are used by the straight-line step (inputs and outputs in `0..255`; registers `256..1924` are dead between steps and reused by handlers/replay), and `1925..1939` hold persistent search state and two link registers (zero online stack). An operation on register operands costs 1 word operation; every explicit `LOAD`/`STORE` in the controller costs 1 word operation; `PERM` costs `C = 1626`.

**Quantified `H_reg` sensitivity.** Every emitted straight-line, prefilter, and non-`PERM` controller instruction reads at most 2 registers and writes at most 1 (`<= 3` accesses). `PERM` reads and rewrites 7 packed state words (14 state accesses, which is strictly below `3 * C = 4,878` for `C = 1,626`, so charging each access raises `PERM` to at most `C + 14 <= 4*C`). Treating every register as addressed memory therefore multiplies total work by at most `4x` (`N_RAM <= 4N`), raising `time_log2` by at most `2.00000` to `125.93505717938580993780...` with unchanged memory.

**`H_code` (declared code encoding, supporting).** Straight-line step (`85,329` B, SHA-256 `d7aa0974aa1225beb12be3c330ca3d38b9cf8abed163cfbd34392b3d59a9d5bd`) and 15-OR prefilter (`49` B, dest reg `1929`, SHA-256 `e537a267e0f9d421b0767b90665f655a77ee4eb78e58e4c417313fa9c641ef2e`) use packed little-endian 11-bit two-address records (2-bit op + 1-bit in-place flag + 1..3 11-bit register fields). The controller uses `1079` fixed 8-byte instruction words (5-bit opcode over 32 pure 256-bit word-RAM primitives, 1-bit literal flag, three 11-bit register fields, 25-bit immediate/literal index) plus `11` 32-byte literal words = **`8,984` bytes** (SHA-256 `d798392f3db20d7e7dc0d554060aa8f36671f0fe615ae5fcf727a1cdb12d7a61`).

## 4. Compact-DP Search, Two-Stage Bit-Sliced Prefilter, and Native8 Controller

Setup draws one fresh uniform 256-bit word `rho` via `RAND`, zero-fills all `S = 27,344` DP table words, initializes `L = 256` walks at `rho + l` (`l = 0..255`) with packed walk words `(tid << 128) | start_step`, and loads initial bit-planes `0..255`. Each batch executes `RUN_STEP` (`24,865` ops), `RUN_PREF` (`15` ORs over planes `240..255` into `R_PREF`), `NOT + BNE` (`2` ops), and `SUBI R_REM, 1 + BNE` (`2` ops) -> **`BSTEP = 24884` ops/batch**. When `R_REM` reaches 0, the controller executes `HALT`.

On a Stage-1 16-bit prefilter hit (`~R_PREF != 0`), `hit_handler` increments `R_HITS1` (aborting at `H1_ABORT = 33423019721713138873134197973713673`) and executes **94 straight-line bit-sliced ORs** across planes `146..239` without touching memory (`99` ops total on a Stage-1 false positive!). Only if at least one lane has all 110 top bits `146..255` equal to 0 does execution enter `dp_cand_handler`, which increments `R_HITS3` (aborting at `H3_ABORT = 143361310721`), stores planes `0..255` to `transpose_scratch`, gathers candidate lanes, and tests the exact DP predicate `(y >> 135) < DT` (`DT = 1054`, `theta = 1054 * 2^-121`).

The DP table has `S = 27,344` 256-bit words (`875,008` B) with `5` positional 51-bit slots per word (`written_bit || key_50`), giving `U = 136,720` trails with `tid = 5*w + slot`. On a DP match, `replay` checks `len_b <= LRC` (`LRC = 28249247728256275777463222978740000`), walks trail A via scalar `evalF` (`e_scalar = 1710` ops = 1 `PERM` at 1,626 + 84 pure 256-bit word-RAM ops) storing every `G = ceil(LRC/(S-1)) = 1033143683145824371044260797233`-th point in the now-free table, aligns both trails, locates the merge checkpoint segment, and lock-steps that segment (`<= 2*LRC + 3*G + 1` `evalF` calls total) to recover distinct `(u_a, u_b)` with `g(u_a) = g(u_b)`.

## 5. Exact Operation, Preprocessing, and Memory Ledgers

### 5.1 Online + Offline Word-RAM Operation Ledger (`C = 1626`)

| Component | Program-Enforced / Worst-Case Formula | Exact Word Operations |
| :--- | :--- | ---: |
| Setup (`zero_tbl + init_walks + load_planes`) | `4*S + 600,000` | `709376` |
| Main batches (`Tb * BSTEP + 2`) | `1324483104073919213845808131336044544 * 24884 + 2` | `32958437561775405717339089540166132432898` |
| Stage-1 prefilter hits (`<= H1_MAX`) | `99 * 33423019721713138873134197973713672 + 5` | `3308878952449600748440285599397653533` |
| Stage-3 hits + DP probes/restarts (`<= H3_MAX, U`) | `(H3_MAX+1)*600,000 + U*(16*S + 3,500)` | `86016846726666880` |
| Checkpoint replay (`<= 1` invocation) | `(2*e+24)*LRC + (3*e+28)*G + 16*S + e + 200` | `97295738131232279939689186235973127228` |
| Offline preprocessing (Section 5.2) | Full `16.1B` `M_1` sweep + C99 SA + emit/cert | `27540930297856` |
| **Total `N`** | Sum of all rows above | **`33059042178859087598027305056389160887771`** |

**Per-instruction path derivations (exact from assembled `native8` controller):** (a) `setup_ops`: `zero_tbl_loop` executes 4 ops/word (`BEQ, STORE, ADDI, JMP`) × `S` + 3 = `4*S + 3`; `zero_scr_loop` executes `4*256 + 3 = 1,027`; `init_walks_loop` executes `256` outer iterations × (`7` setup ops + `256` inner `init_scat_loop` iterations × `9` worst-case ops = `2,311`) = `591,616`; `load_planes` (`258`) + initial `LDI`/`RAND` (`6`) -> total `4*S + 592,910 <= 4*S + 600,000`. (b) `stage1_hit_ops`: `ADDI` (1) + `LDI` (1) + `BEQ` (1) + `94` straight-line `OR`s (`OR R_T0, R_PREF, 146` then `OR R_T0, R_T0, 147..239`) + `NOT` (1) + `BEQ` (1) = **exactly `99` ops** per Stage-1 false positive (`<= H1_MAX`), plus `5` ops on `H1_ABORT` (`99 * H1_MAX + 5`). (c) `stage3_hit_ops`: per Stage-3 entry (`<= H3_MAX`), `3` counter/check ops + `store_planes` (`258`) + `load_planes` (`258`) + `256` lanes × (`6` test ops + `256` `gather_loop` × `9` ops = `2,310`) = `591,879 <= 600,000` ops; plus at most `U` true DP probes, each scanning `<= S` words × (`1` `BEQ` + `1` `LOAD` + `1` `BEQ` + `5` unrolled `AND/BEQ/SHRI` = `14` + `2` loop = `16` ops/word -> `16*S`) + `div5` (`18*6 = 108`) + slot insert (`12`) + `scat_loop` (`256*10 = 2,560`) <= `16*S + 3,500`.

`log2(N / 1626) = 123.93505717938580993780230825482622099296642462390513163925546339157286190732363352408263422680122516193816803806439112866626147387534299499510664551572702154439646259122896732020513753041164412945986` -> upward-rounded claim **`123.93506`**.

### 5.2 Offline Preprocessing Breakdown (`preprocessing_log2 = 34`, Peak Sequential RAM `<= 745,472 B`)

| Offline Phase | Exact Operation Derivation | Exact Word Operations | Peak Sequential RAM (B) |
| :--- | :--- | ---: | ---: |
| M1 6-round capacity-sculpting sweep (16,106,127,360 seeds <= 2^34, 1 PERM + 32 word-ops/seed) | 16,106,127,360 seeds x (1 PERM at 1,626 + 32 XOR/popcount/compare ops) | `26703959162880` | `<= 4,096` |
| Pinned-chi5 (1,024 entries) and r5-chi4 (32 entries) exhaustive truth-table synthesis & verification | 1,024 pinned_chi5 + 32 r5_chi4 rows x 32 truth-table vectors + search (< 2^27) | `134217728` | `<= 65,536` |
| Joint r1+r2 C99 polarity & shared-NOT optimization campaign (32 runs x 60,000,000 SA steps x 400 word-ops) | 32 SA runs x 60,000,000 iterations x <= 400 word-RAM ops/iter (fixed Problem struct) | `768000000000` | `<= 745,472` |
| Exact r3->r4->r5 zero-NOT orbit enumeration (3,125 chains) & RC[4] folding selection | 3,125 r3->r4 chains x 320 rows x <= 16 ops (< 2^24) | `16777216` | `<= 32,768` |
| Straight-line step emission, 11-bit allocation, bitstream encoding, SHA-256 & 64-vector verification | Emit 24,865 ops + 11-bit heap alloc + bitstream encode + SHA-256 + 64-vec check (< 2^26) | `67108864` | `<= 610,304` |
| Native8 controller assembly, SHA-256 & full-path VM verification | Assemble 1,079 native8 words + 11 lits + SHA-256 + full-path VM check (< 2^25) | `33554432` | `<= 75,000` |
| 200-digit Appendix A parameter search & outward-rounded certificate generation | 200-digit Decimal binary search + J=4,000 Riemann bins + straddle check (< 2^36) | `68719476736` | `<= 524,288` |
| **Total Preprocessing** | Sum of all 7 sequential phases | **`27540930297856`** (`2^33.979530` compr., decl `34`) | **`<= 745,472` (`<= 1 MiB`)** |

**Explicit sequential preprocessing peak memory / peak RSS derivation (`<= 745,472` B `<= 2^20` B):** Each phase executes standalone in sequence with non-overlapping process memory, retaining only its compact output file (`<= 96` KiB). (1) `M_1` sweep holds 25 `uint64_t` Keccak lanes (`200` B) plus 6 loop/best scalars (`48` B) and stack (`< 4,096` B total). (2) Truth-table synthesis holds two static arrays (`1,024` + `32` small records, `< 65,536` B with stack). (3) Joint `r1+r2` C99 SA operates on one fixed `Problem` struct whose exact field byte sum is: `b1_reg[1600]` (`6,400` B) + `b1_base_pol[1600]` (`1,600` B) + `reg_u_mask[1600][4]` (`51,200` B) + `g_mode/ia/ib/ic/base_p` (`12,800` B) + `reg_deg/reg_gates[1600][32]` (`108,800` B) + `u_deg/u_regs[256][1024]` (`525,312` B) + `d12/pinned/row_tgt2` (`2,624` B) = **`708,736` B**, plus `<= 36,736` B code + stack = **`<= 745,472` B**. (4) Orbit scan (`3,125` 5-byte tuples) fits in `< 32,768` B. (5) Streaming step emitter holds `24,865` compact op records + `last_use`/`reg_of` arrays (`<= 480` KiB) + `85,329` B output = `<= 610,304` B. (6) Controller assembler (`1,079` words + `11` lits = `8,984` B output) fits in `<= 75,000` B. (7) 200-digit Decimal Appendix A evaluator maintains `O(1)` 200-digit scalars (streaming Riemann sum over `j = 1..4000`) in `<= 524,288` B. The maximum across all sequential offline phases (`745,472` B) is strictly below both the online search RAM (`1,048,546` B) and the `1,048,576` B (`2^20` B) cap.

### 5.3 Online Search Memory Ledger (`memory_log2_bytes = 20`)

| Region | Size (Bytes) |
| :--- | ---: |
| `data_image` (`st0` 224 B + `st_m1` 224 B + `u_flips` 32 B + `PD` 32 B + `keccak_buf` 224 B) | `736` |
| `online_stack` (two link registers `R_LINK, R_LINK2`) | `0` |
| `other_code + literal pool` (`H_code`: `1079` x 8 B + `11` x 32 B) | `8,984` |
| `packed_walk_words` (`256` x 32 B) | `8,192` |
| `prefilter` (`H_code`: `15` ORs) | `49` |
| `register_file` (`1,940` x 32 B under `H_reg`) | `62,080` |
| `replay_checkpoints` (aliases dead DP table after match) | `0` |
| `step_program` (`H_code`: `24865` ops, 11-bit 2-addr) | `85,329` |
| `table` (`S = 27,344` words = `136,720` positional 51-bit slots) | `875,008` |
| `transpose_scratch` (`256` x 32 B; reused for final output messages) | `8,192` |
| **Total Search RAM** | **`1,048,570` (`<= 1,048,576` B)** |

## 6. Probability Space, `H1-random-function-model`, and Self-Contained 200-Digit Success Proof

The real attempt samples one fresh uniform 256-bit word `rho` and is deterministic thereafter. Let `A_g` be this bounded attempt on the fixed walk `g`, let `F` be a uniformly random function on `{0,1}^256` independent of `rho`, and let `P_F = Pr_(rho,F)[A_F succeeds]` when each `g` evaluation is replaced by lazy sampling from `F`. **`H1-random-function-model`** asserts solely the aggregate comparison `Pr_rho[A_g succeeds] >= P_F`. The remainder of this section proves `P_F >= 0.39` unconditionally for comparator `F`.

### 6.1 Lazy-Sampling Order, Restart Domination, and First Coincidence

Set `M = 2^256`, `L = 256`, `theta = 1054 / 2^121`, `q = 1 - theta`, `E = L * Tb = 339067674642923318744526881622027403264`. Comparator `F` starts undefined and answers evaluations in batch-then-lane order: a fresh (never-queried) input draws an independent uniform image `V_t in {0,1}^256` and records it; a repeated input returns its stored image without drawing a new random value. Attach an independent uniform candidate image `V_t` to every evaluation position `t = 1..E`, consumed iff position `t` is fresh; its DP indicator `xi_t = 1[V_t >> 135 < DT]` is i.i.d. `Bernoulli(theta)`.

**Restart domination (`F2`):** A fresh-input DP consumes one `xi_t = 1`. A DP returned at a repeated input was already the endpoint of the earlier trail that first exposed it, so the table lookup finds that stored slot and enters `replay` instead of starting a replacement trail. Hence total replacement trails started is at most `X = sum_(t=1)^E xi_t ~ Binomial(E, theta)`.

**First coincidence:** Outside the start-collision event in `F4`, every queried input prior to the first image coincidence is fresh. Conditioned on the first `m` images being distinct, the `(m+1)`-st fresh image avoids them with probability `1 - m/M`. Thus `pi_e = prod_(m=0)^(e-1) (1 - m/M)` is the exact no-coincidence probability through `e` fresh evaluations, the first coincidence is a stopping time with mass `pi_(e-1) - pi_e`, and `1 - pi_e >= B(e) = 1 - exp(-e*(e-1)/(2*M))` via `1 - x <= exp(-x)`.

### 6.2 Conditional DP-Tail Lemma (Masked-Suffix Bayes Induction)

When the first coincidence `V_t = V_s` (`s < t`, older walk `A` at `s`, newer walk `B` at `t`) occurs, both walks follow a common functional-graph path for `l` further steps until its first DP. Conditioning on firstness reveals distinctness `D` of `V_1..V_(t-1)`. Given the first `m = t-1` DP indicators containing fewer than `U` ones (outside `F2`), images are uniform within the `theta*M` DP values and `(1 - theta)*M` non-DP values. Comparing their without-replacement product against `pi_m` places `Pr[D | indicators]` in `[pi_m*(1 - Delta), pi_m*(1 - E/M)^(-U)]`, where `Delta = U*E/M + E^2*theta/(2*M) + U^2/(2*theta*M) = 8.0075656872236492946385... < 2^-109` and `R = (1 - E/M)^(-U) / (1 - Delta) = 1.0000000000000000000000000000000012... <= 1 + 2^-108`.

Under a masked filtration revealing equality structure and other walks' indicators while withholding the DP indicators on the older walk's selected continuation (`s + 256*k`, `k >= 1`), equality `V_t = V_s` has probability exactly `1/M` for every completion of those withheld indicators and cancels in Bayes' rule. Therefore the conditional law of `A`'s masked suffix is bounded by `R` times its i.i.d. `Bernoulli(theta)` law, giving `Pr[l >= j | first pair (t,s), masked history] <= R * q^j`. At any subsequent merge into a third trail `C`, the fresh merge equality again contributes a common factor `1/M` independent of `C`'s withheld suffix indicators and imposes no new firstness event, so induction preserves `R` without multiplication. The excess `R - 1 <= 2^-108` adds at most `FL = 2^-108 * (1 + F6)` to the union bound.

Partitioning `(0, LRC]` into `J = 4000` exact integer bins of width `W = 7062311932064068944365805744685` (`J*W = LRC`) and setting `n_j = L*(Tb - j*W)`, if the first coincidence occurs within `n_j` evaluations and `l in ((j-1)*W, j*W]`, the common tail reaches its DP before deadline `Tb`. Hence `Pcov = sum_(j=1)^J (q^((j-1)*W) - q^(j*W)) * B(n_j) >= 0.39014659718334439488177017...`.

### 6.3 Failure Bounds `F2` through `F6` and 200-Digit Outward Certification

Subtracting every failure mode from `Pcov` yields `P_F >= Pcov - F2 - F3 - 2^-90 - U^2/2^51 - F5 - F6 - 2^-108*(1+F6) - 2^-60`:
- **`F2` (table exhaustion):** For `k = U - L = 136464 > mu = E*theta = 134430.410060167`, the exponential-moment Chernoff bound gives `Pr[X >= k] <= exp(-mu + k*(1 + ln(mu/k))) <= 2.25591464120561500615...`.
- **`F3` (self-coincidence within one trail):** A geometric trail of length `A` has union bound `A*(A-1)/(2*M)` with expectation `q/theta^2 <= 1/theta^2`; over `<= U` trails, `F3 = U / (theta^2 * M) <= 0.00000751157293845799...`.
- **`F4` (starts/replay boundaries + 50-bit endpoint alias):** Comparing the `U` distinct starts `rho + tid` with `<= E` exposed values plus 4 replay boundaries gives `2*U*(E+4)/M = 8.00699474074968967978... <= 2^-90`. Conditioned on the DP predicate (bits `135..255`), the stored 50-bit key (bits `0..49`) is uniform and independent, so `< U*(U-1)/2` pairs contribute `<= U^2 / 2^51 = 0.00000830107467209018...`.
- **`F5` (hit-cap aborts `H1_ABORT` and `H3_ABORT`):** (a) Stage-1 16-bit prefilter: one batch has fresh hit probability `1 - (1 - 2^-16)^256 < 2^-8`. Outside `F4 union F6`, any repeated-input hit occurs only on the common tail of length `<= LRC`, so `hits_1 <= X'_1 + LRC`. Aborting at `H1_ABORT = 33423019721713138873134197973713673` requires `X'_1 >= H1_ABORT - LRC` vs supermartingale mean `mu_1 = Tb / 256`; multiplicative Chernoff gives exponent `-94110095073290619 < -1000*ln(2)`, hence `F5a <= 2^-1000`. (b) Stage-3 110-zero-bit prefix: outside `F2` there are at most `U` trails, and outside `F3` no single trail visits the same input twice; therefore every distinct input `x` whose fresh image satisfies the 110-zero-bit predicate is evaluated at most once per trail (`<= U` times across the entire attempt). Thus total Stage-3 hits satisfy `hits_3 <= U * X3_fresh`. Aborting at `H3_ABORT = U * 2^20 + 1` requires `X3_fresh >= 2^20 + 1` vs `mu_3 = E * 2^-110 = 261208.23510`; Chernoff gives exponent `-670018.37722016 < -1000*ln(2)`, hence `F5b <= 2^-1000` and `F5 = F5a + F5b <= 2^-999`.
- **`F6` (replay-cap refusal):** Before the first coincidence, an evaluation's trail age satisfies `Pr[age >= a] <= q^(a-1)`. With `g(a) = min(1, q^(LRC + 1 - a))`, summation by parts yields `E[g(age)] <= q^LRC * (1 + LRC*theta) = G6`. Refusal for a first-collision pair `(a, b)` is bounded by `g(max(a,b)) <= g(a) + g(b)`, and telescoping first-collision mass with `1 - pi_E <= 1 - exp(-E^2/(2*M) - E^3/(3*M^2))` and distinct-prefix factor `(1 - E/M)^(-U)` gives `F6 <= 0.00013055881040240860...`.

**200-digit outward rounding audit:** Every `exp`/`ln` is evaluated at 200-digit Decimal precision (`<= 256,256` final-scale operations, conservative per-op absolute bound `1e-140`, accumulated bound `2.562560E-135 < 2^-200 << 2^-60`), and every final interval is moved 1 ULP outward. The certified comparator-`F` lower bound is **`P_F >= 0.3900000001338673166789585827... >= 0.39`** (margin `1.3386731667895858...`), while the preceding `Tb` grid point (`Tb - 2^90`) evaluates to `0.3899999995696355713833596899... < 0.39`. All 14 preconditions hold strictly.

## 7. Organizer Experiments (`experiments/verify_r6.py`)

`experiments/verify_r6.py` is standalone stdlib-only Python (zero `exec`/`eval`, zero prebuilt program blobs). It re-derives and verifies all 1,024 `pinned_chi5` and 32 `r5_chi4` truth-table entries, re-emits the 24,865-op 11-bit chainable step circuit and 15-OR prefilter, re-assembles the 1,079-word native8 controller, checks every declared byte count, SHA-256 hash, and encoding boundary (`0`, `2047`, rejecting `2048` and `2^25`), executes `evalF` and 2-step bit-sliced chaining against exact 6-round FIPS 202 `sha3_256(M_1 || M_2(u), rounds=6)`, exercises all 5 positional 51-bit slot offsets (`0..4`), replay refusal, `H1_ABORT`, `H3_ABORT`, and the `remaining = 3` all-no-DP limit HALT, recomputes the full 200-digit outward-rounded Appendix A certificate (`success-certificate`), and returns verified 12-bit projected collision pairs in our exact 271-byte 2-block embedding.

## 8. Credit

The two-address 11-bit `H_code` encoding, `H_reg` register-file convention, positional 5-slot 51-bit DP table, checkpoint replay, and 200-digit Appendix A lazy-sampling / masked-suffix Bayes proof structure follow accepted `sha3-256-r6-exploratory` entry `f9b654c6` and its cited lineage (`20eb70ca`, `d258ba65`, `3509abf0`, `911bffce`), independently re-implemented from scratch. Our new contributions are: (1) the two-block capacity-sculpted 9-lane CSE + exact `(1+z^3+z^4)^(-1)` `B1[4,4]=1` embedding (`r0 = 704` XORs, `exact_nn = 24,418`), (2) the joint `r1+r2` polarity/shared-`NOT` optimizer + `RC[4]` folding cutting `NOT`s to `447` (`24,865` total ops), (3) sliding-window on-demand `z`-interleaved allocation achieving `1,925` registers (`0..255 -> 0..255` in-place), (4) the zero-memory 2-stage bit-sliced prefilter (`99` ops/Stage-1 hit), and (5) full 1 MiB table packing (`S = 27,343`, `U = 136,715`). Credit is not endorsement.

## Appendix A. Outward-Rounded 200-Digit Success Certificate

```json
{
  "computed_bound": "0.39000000013386731667895858279648071956363200287660050607287976643702117337480319830541126795447539411198488081187036457747230630489834406947996367558458078102149903672273566536846746361087595897184909",
  "computed_previous": "0.38999999956963557138335968995434874786829457606199555870908191618533003069802591676863988047814237319179194968453668265752241960934199005357088813056228937686399641562762130792085652195479874005724310",
  "covered_success": {
    "lower": "0.39014659718334439488177017848453668535608476852797095443556281134521219063310709933058353587282933271822024690757770443196551018945614904463055165768919657635557624718294008601588683493951508647504274",
    "upper": "0.39014659718334439488177017848453668535608476852797095443556281134521219063310709933058353587282933271822024690757770443196551018945614904463055165768919657635557624718294008601588683493951508647504276"
  },
  "failure_intervals": {
    "endpoint_alias": {
      "lower": "0.0000083010746720901806838810443878173828124999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
      "upper": "0.0000083010746720901806838810443878173828125000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
    },
    "hit_cap_F5": {
      "lower": "1.8665272370064377579801790894476343392341828927434160492434286795919338219515512689088806541957622047191899798606484852484309750427080647896830416344078615124688213322766503005479901519718036630222009E-301",
      "upper": "1.8665272370064377579801790894476343392341828927434160492434286795919338219515512689088806541957622047191899798606484852484309750427080647896830416344078615124688213322766503005479901519718036630222011E-301"
    },
    "lemma_conditioning": {
      "lower": "3.0818902264155094840333465919963778072067716796094697288831032236835367438057307667016504920671000120835716692970054830364064786239963572773419854590461134126721418953696633753458907543123855136891789E-33",
      "upper": "3.0818902264155094840333465919963778072067716796094697288831032236835367438057307667016504920671000120835716692970054830364064786239963572773419854590461134126721418953696633753458907543123855136891791E-33"
    },
    "numeric_rounding": {
      "lower": "8.6736173798840354720596224069595336914062499999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999E-19",
      "upper": "8.6736173798840354720596224069595336914062500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001E-19"
    },
    "replay_cap_F6": {
      "lower": "0.00013055881040240860004175054859858672859245822602587517507839180543885449976897383873819622382673739580114195754320355156339903722407334188575189937475835886442525884285620766503570042239762162994307499",
      "upper": "0.00013055881040240860004175054859858672859245822602587517507839180543885449976897383873819622382673739580114195754320355156339903722407334188575189937475835886442525884285620766503570042239762162994307501"
    },
    "self_coincidence_F3": {
      "lower": "0.0000075115729384579932236100659275768825005670995826867197879947718819424690975735339125550446658433220873585401596520348973279707916710174306608240407015471916868602126533419268423535172776339525220628741",
      "upper": "0.0000075115729384579932236100659275768825005670995826867197879947718819424690975735339125550446658433220873585401596520348973279707916710174306608240407015471916868602126533419268423535172776339525220628743"
    },
    "start_replay_collision": {
      "lower": "8.0779356694631608874161005084957309918536338955163955688476562499999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999E-28",
      "upper": "8.0779356694631608874161005084957309918536338955163955688476562500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001E-28"
    },
    "table_exhaustion_F2": {
      "lower": "2.2559146412056150061523294178875604249537871443313102656276769962396611818729802700854663767435160305986723778261754040977652997704416487825320611948279934109504741752907008227127555119977883316155472E-7",
      "upper": "2.2559146412056150061523294178875604249537871443313102656276769962396611818729802700854663767435160305986723778261754040977652997704416487825320611948279934109504741752907008227127555119977883316155474E-7"
    }
  },
  "margin_above_target": "1.3386731667895858279648071956363200287660050607287976643702117337480319830541126795447539411198488081187036457747230630489834406947996367558458078102149903672273566536846746361087595897184907E-10",
  "parameters": {
    "DPLO": 135,
    "DT": 1054,
    "H1_ABORT": 33423019721713138873134197973713673,
    "H1_MAX": 33423019721713138873134197973713672,
    "H3_ABORT": 143361310721,
    "H3_MAX": 143361310720,
    "J": 4000,
    "K3_LIM": 1048576,
    "LRC": 28249247728256275777463222978740000,
    "NR": 6,
    "PFLO": 240,
    "PFN": 16,
    "S": 27344,
    "Tb": 1324483104073919213845808131336044544,
    "U": 136720,
    "W": 7062311932064068944365805744685,
    "key_bits": 50
  },
  "preconditions": {
    "available_gt_mean": true,
    "bins_cover_replay_cap": true,
    "conditioning_delta_lt_2^-109": true,
    "conditioning_ratio_le_1_plus_2^-108": true,
    "dp_partition_nonempty": true,
    "evaluation_fraction_le_half": true,
    "fresh_hit_delta_gt_2^-20": true,
    "fresh_hit_threshold_gt_mean": true,
    "fresh_step_probability_lt_2^-8": true,
    "hit_threshold_equals_abort_minus_lrc": true,
    "replay_cap_below_deadline": true,
    "stage3_threshold_gt_mean": true,
    "start_replay_bound_le_2^-90": true,
    "table_has_initial_walks": true
  },
  "previous_union_lower": "0.38999999956963557138335968995434874786829457606199555870908191618533003069802591676863988047814237319179194968453668265752241960934199005357088813056228937686399641562762130792085652195479874005724309",
  "probability_inputs": {
    "age_g6": "0.00016682519200130768207323265470205564853851449116054841335140445594149359711272479224214455325668471410719297898324124082520708590742267256582704413169504809674425635289381400598491705283866944977006552",
    "available_restarts": 136464,
    "coincidence_upper": "0.39130424139234677745329134155783918094155730979791003493842408011349317228366110526873852631569091308024517431209469966921112726895165925465395722818109113263987227713608816693654516364070022453983405",
    "conditioning_delta": "8.0075656872236492946385219836460914775589062724115706577153462509791212061511122932763853168813790285653511117708788163950847096447841718481885414195920303605313092979127134724857685009487666034155598E-34",
    "conditioning_dp_term": "2.0358420398802119906674794818968250287814859683459780327370152053160305975815298944089625320579340607210626185958254269449715370018975332068311195445920303605313092979127134724857685009487666034155598E-34",
    "conditioning_inflation": "1.0000000000000000000000000000000004003497370374844839891332531239468738196053690138144467766989072145236258969442942679207310699161897418464312935688951967292768135529827632135694588199777672755400399",
    "conditioning_partition_term": "1.968226276968592464079709970509798511986787955601614665867075472066688567093953042707640594207275139854054595012211592575113172642886638641357421875E-34",
    "conditioning_ratio": "1.0000000000000000000000000000000012011063057598494134529854514885569833692600673076918647756060161778546107811849909960617972742332563184022269276678536166531732117832636818168159231015055658120609833",
    "conditioning_start_term": "4.003497370374844839891332531239467936790632348463977959111255573596402041475629356159782190616169827990233898162841796875E-34",
    "evaluations": 339067674642923318744526881622027403264,
    "fresh_hit_delta": "0.0000019073486328125000000000001934762317554625363124200569838108997940914288460546987331041355705815675633424542373504123969220329837586896449600718399835471604264980193907737367976041317856799907393239621",
    "fresh_hit_mean_upper": "5173762125288746929085188013031424.00000000",
    "fresh_hit_threshold": 5173771993456863095670974994973673,
    "fresh_step_probability_exact": "0.00389866021631819777212921699057604228934907591347168173766934280389107431763886868964603102771424503147662168070206359168124436875563141323855886959184928433004874414589474610857484934350677083543632",
    "fresh_step_probability_upper": "0.00390625",
    "hit_chernoff_exponent": "-9411009507329061944885.2523467509256572666391423772703247112149967507802842049082654836643099015302645446753563388021401892140749867556054261095672136673222093658497427084544560794659457411893624268106",
    "mean_dp": "134430.410060167312622070312500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "prefilter_bits": 16,
    "stage3_chernoff_exponent": "-670018.37722016010667921986406842705434916755578547869794672937294055299721194040950075167135484473964501507254559698848724724765593602766778850917406057671665552882245793322593646188468807536690682572",
    "stage3_fresh_threshold": 1048577,
    "stage3_mean": "261208.235107421875",
    "start_replay_union_bound": "8.0069947407496896797826650624789358736757236541161569157571369093273697333002970779056226525091749150557837860319529559392691604699784997068286420822654065605584935942408691001564990941119503986556083E-34",
    "theta_denominator_bits": 121,
    "theta_numerator": 1054
  },
  "round": 6,
  "rounding": "200-digit Decimal; every interval moved one representable value outward",
  "rounding_audit": {
    "accumulated_absolute_bound": "2.562560E-135",
    "accumulated_lt_2^-200": true,
    "charged_numeric_term": "8.67361737988403547205962240695953369140625E-19",
    "operation_bound": 256256,
    "per_operation_absolute_bound": "1E-140",
    "precision_digits": 200
  },
  "schema": "hashsmash-random-function-success-v1",
  "target": "0.39",
  "tb_grid": 1237940039285380274899124224,
  "trails": 136720,
  "union_lower": "0.39000000013386731667895858279648071956363200287660050607287976643702117337480319830541126795447539411198488081187036457747230630489834406947996367558458078102149903672273566536846746361087595897184907"
}
```
