# Gen-2 Multi-Beta Low-Memory Collision Attack on 2-Round BLAKE3-256 (`blake3-r2-prefix-v1`)

> **Reading note.** Sections 1 to 9 are the Gen-2 dossier. Amendments TC (Section 10) and TD (Section 11) change only cost accounting and measured bounds. Amendment TE (Section 12) skips the straddling slice and adds the rate clause `H1'(iii)`. Amendment TF (Section 13) adds an exact 4 KB shared-prefix precheck to the pass path. The amendments govern every number they restate. The claimed resource tuple is **`time_log2 = 54.00201`** (Section 13.4), `memory_log2_bytes = 19.98869`, `preprocessing_log2 = 36`, 64 bytes of advice, and success probability `>= 0.39`.

## 1. Executive Summary and Exact vs. Heuristic Split

This dossier presents a self-contained Gen-2 ordinary 256-bit collision attack on 2-round unkeyed BLAKE3-256 (`blake3-r2-prefix-v1`) in the `collision-frontier-v5` 256-bit word-RAM model (`430` machine units per target compression, `32` bytes per word, `32` bytes per scalar-immediate instruction / `64` bytes per 256-bit-immediate instruction, `64` registers, zero `MUL`, zero `CALL`/`RET`, zero `ROR32`, success probability `>= 0.39`) under `hashsmash-scalar-tm-v1` (`score = time_log2 + max(0, memory_log2_bytes - 20)`).

### 1.1 Claimed Resource Tuple

| Parameter | Claimed Value | Exact Proven Basis |
| :--- | :--- | :--- |
| `target_profile` | `blake3-r2-prefix-v1` | Full 256-bit unkeyed BLAKE3-256, 2 prefix rounds, standard IV/permutation/feed-forward |
| `attack_class` | `ordinary-collision` | Two distinct complete messages of lengths `1024t + 56` and `1024t + 58` bytes (`1 <= t < 2^32`) |
| `time_log2` | `54.17812` | Worst-case integer bound `N_TOTAL = 8,764,083,706,383,151,067` units / `430` (`log2(T) = 54.1781161...`) |
| `memory_log2_bytes` | `19.98869` | Word-RAM peak across Phases 0, 1, 2 `<= M_PEAK = 1,040,384 B` (`1,016.0 KiB < 1 MiB` -> zero memory penalty) |
| `preprocessing_log2` | `36` | Conservative `S_PREP = 2^44` units (`2^35.2518` compressions, included in `time_log2`) |
| `nonuniform_advice_log2_bytes` | `6` | Exact 64-byte fixed advice record (`CandB_2beta6`: `58` payload bytes padded to `64 = 2^6` bytes) |
| `success_probability` | `0.39` | `>= 1 - exp(-0.49594) - 0.001 - 8*exp(-20) = 0.3900018... > 0.39` under `H1'`, `H4'`, `H5_exec` |

### 1.2 Strict Separation of Exact Theorems vs. Heuristic Premises

1. **Exact, unconditional results (zero heuristics):**
   - **Message-pair & multi-$\beta$ Merkle-tree equivalence (Section 3):** Every trial with `t != 0` and `R = 0` across **either** disjoint cube `Q*_0` (`beta_0 = 0x0a3141f0`, `|Q*_0| = 2^21`) **or** `Q*_1` (`beta_1 = 0x3a3141f0`, `|Q*_1| = 2^19`, disjoint from `Q*_0` at bit 7) produces two distinct complete messages of lengths `1024t + 56` and `1024t + 58` bytes with identical full 256-bit 2-round BLAKE3 digests (`Theorem C`, `Lemma IP`, `Lemma Q`). Regardless of `R`, every trial achieves an exact 128-bit half-collision on chaining-value words `{0, 2, 5, 7}` (`Fact P` and `K2` invariance).
   - **Multi-$\beta$ coupled 7-word model count (Section 4):** Exact arbitrary-precision integer DP (`count.py`) proves `R_B0 = 7,650,410,496` across the 4 outcomes on `beta_0` and `R_B1 = 5,368,709,120` across the 2 sibling outcomes on `beta_1`, giving total disjoint sum **`R_S = 13,019,119,616 = 12,416 * 2^20`** (`1.701754x` `CandB_top4`, `-0.7670` bits), and exact `t != 0` per-outer-step numerator `STEP_RATE_NUM = (2^21 - 1)*(R_B0 << 11) + (2^19 - 1)*(R_B1 << 13) = 55,916,633,324,926,271,488`.
   - **Exact `Auto(2)` Containment & Gen-2 super-gate (Section 5):** `Lemma AC` proves that because `EPS_1 = EPS_0 ^ 2^29` and `SIGMAS[j][28] = 1` for `j in {1, 3}`, the 32-bit `Auto(2)` language and unique bit-20 carry `a20` for `(beta_1, tau_j)` are 100% contained in `(beta_0, tau_j)`. Hence every filter table (`G15`, `R2_17`, `B5`, `L2_17`, `R1_14`, `L1_14`) and exact pass count (`SHARE = 7,240,547,775,283,200`) remain unchanged with zero false negatives (`Lemmas AC, F, B5, A20, STRAD, C17, T23`). `Lemma STRAD` proves unconditionally `E[strad_64(C)] <= 257/32 = 8.03125` and admits an exact O(1) algebraic inversion. `Lemma FB` deterministically bounds 7-lane `e15_buf` flushes (`<= floor(O32/7) + 1`) and dual-7-lane unified `Y9` flushes (`<= floor(E/7) + 2 + 3*1[strad > 0]`), eliminating `TWIN_FLUSH` and any fill-count heuristic. All Phase 1 data fits in `26,048` words (`833,536 B = 814.0 KiB < 1 MiB`), including a 1-word direct `R1_14` LUT (`512 KiB`) and 11 fused LO-solver LUTs (`200 KiB`).
   - **Gen-2 9-step fused solver, 8-lane SWAR guards, worst-case cap, and metering (Section 6):** Replacing 19 bit-serial low-depth steps with 9 fused steps (`(0,1),(2,3)` shared across families, 100% deterministic 3-bit `(4,5,6)` and 2-bit `(15,16)`, 2-bit `(7,8),(9,10),(11,12),(13,14),(17,18)`), 2-at-a-time SWAR key scatter, static-`gam` `U_HI_SETUP`, separate `STK_LO`/`STK_HI`, and lossless guards (`G9_v2` & `G15_v2` 8-lane SWAR checking `c1[26,28]` simultaneously with low bits, `G17_b1`, `G28_v2`) cuts mean solver cost by `2.49x` while covering 6 outcomes across 2 $\beta$s. `Lemma CM` proves `F_0` (`|F_0| = 14`) and `F_1 = F_0 | {9}` (`|F_1| = 15`), yielding exact worst-case cap `CM_MAX = 54,190,068` (including all `D4_STATES`, `B1_SEEDS`, and empty-stack pops); `Lemma ME` proves exact register-metered debit equality `V == U <= CM_MAX`.
   - **Zero-placeholder deterministic time & memory bounds (Sections 7-8):** All 32 machine blocks + 3 sub-blocks (`audit_all_blocks_v4.py`, 35/35 PASS `actual <= charged`, zero placeholders, conflict-free `<= 63/64` register liveness) plus hard halts on `W > WB`, `CREDIT < CM_MAX`, and `ctx == RUN_CONTEXTS` guarantee termination within `N_TOTAL = 8,764,083,706,383,151,067` units (`time_log2 = 54.17812`) and `M_PEAK = 1,040,384 B` (`memory_log2_bytes = 19.98869`), unconditionally and independently of every heuristic premise.
2. **Explicit heuristic premises (Section 9 — only three remain):**
   - **`H1'` (score-critical):** Real counter-instance per-outer-step rate `E[N_o(U)] >= FACTOR * 2^-128` (`FACTOR = floor(97/100 * STEP_RATE_NUM) = 54,239,134,325,178,483,343`) and bounded cross-context clustering (`Pr[N_run = 0] <= exp(-0.49594) + 0.001`, implied by `rho_c <= 0.0065` via Bonferroni's inequality).
   - **`H4'` (supporting):** Upper bounds on the six filter/gate per-context means (`opened_64`: `1.011x`; `opened_32`, `E_lanes`, `E14_lanes`, `M1_lanes`: `1.022x`; `passes`: `1.021x` exact uniform nominal), verified in sealed `PREREG_32_V7` (`2^35` outer steps across SplitMix64 & ChaCha20) by **`+12.03` to `+15.72` clustered SEs on BOTH arms** and **`+17.43` to `+21.65` pooled clustered SEs**. Affects only W-halt probability, never worst-case time.
   - **`H5_exec` (supporting):** Upper bound `E[U_step] <= u_U_claim = 94/100 = 0.9400` metered solver units per outer step, verified in sealed `PREREG_32_V7` (`13,484,618` real passing steps, pooled `0.922226 ± 0.001189`) by **`+10.69` clustered SEs on Arm 0, `+10.45` on Arm 1, and `+14.95` pooled**. Affects only credit-halt probability, never worst-case time.
3. **Algorithmic lineage:** Builds directly on our prior `< 1 MiB` super-gate submission `8e73e8e8` (`55.77983`, `CandB_top4`) and the counter-construction / `Fact P` / `K2` / context-walk framework of Jbenisek (`1e179f4`, `67.80014`) and hecmas (`4008764`), improving over `8e73e8e8` by **`-1.60171` full bits (`3.035x` faster)** and over promoted incumbent `1e179f4` by **`-13.62202` full bits (`12,607.7x` faster)** at identical `< 1 MiB` zero-penalty memory (`19.98869`) and `64 B` advice (`nonuniform_advice_log2_bytes = 6`). No full 32-bit 2-round collision is exhibited.

---

## 2. Complete 64-Byte Advice Record and `< 1 MiB` Phase 0 Word-RAM Accounting

### 2.1 Exact 64-Byte Advice Record (`CandB_2beta6`)

All words are 32-bit unsigned hex integers unless noted (`58` payload bytes padded to `64 = 2^6` bytes -> `nonuniform_advice_log2_bytes = 6`):

| Field | Size (bytes) | Exact Hex / Value | Role |
| :--- | :---: | :--- | :--- |
| `(n1, n2)` | 2 | `(56, 58)` (`L = 2`) | Last-chunk block byte lengths (`w14 = w15 = 0`, all 32 bits of `W13` free) |
| `X3, X7, X11, X15` | 16 | `ea76a837`, `158957c8`, `e0000040`, `ffb0f9f9` | Column-3 inputs to Round-1 `G3` (`Fact P`) |
| `W4, W13` | 8 | `00000000`, `83fa7ff8` | Pinned message words (`W4' = 00000002`, `DELTA5 = W4 - W4' = fffffffe = -2`) |
| `ETA` | 4 | `7e297112` | E3 mask (`M_e = ROL(ETA, 16) = 71127e29`, `q_e = 31027801`, `k_eta = 15`, `\|class(ETA)\| = 2^17`) |
| `BETA_0, BETA_1` | 8 | `0a3141f0`, `3a3141f0` | Two E1 masks (`B_c0 = 141f00a3, q_c0 = 101600a1, \|Q*_0\| = 2^21`; `B_c1 = 141f03a3, q_c1 = 10160221, \|Q*_1\| = 2^19`) |
| `EPS_0` | 4 | `263951ae` | Primary joint diff (`EPS_1 = EPS_0 ^ 2^29 = 063951ae`, `MU_0 = bc581020`, `MU_1 = bc781020`) |
| `TAUS[0..3]` | 16 | `1e314112`, `1e314312`, `1a314112`, `1a314312` | Four listed E1 outcomes (`j=0..3` on `beta_0`, plus `j=1, 3` on `beta_1` -> 6 disjoint outcomes!) |
| Padding | 6 | `00 00 00 00 00 00` | Pad to exact `64 = 2^6` bytes |

Derived exact constants (computed in Step 0):
- `Y3 = f879b8ec`, `Y3' = 07874713`, `DY3 = 0f0d8e27`; `Y11 = 8a048047`, `Y11' = 7df77fa8`, `DY11 = f3f2ff61`; `Y7 == Y7'`, `Y15 == Y15'`.
- `EPS_1 = EPS_0 ^ (1 << 29) = 0x063951ae`, satisfying `ROR(BETA_1 ^ EPS_1, 7) = ROR(0x3c08105e, 7) = 0xbc781020 = ROR(ETA ^ EPS_1, 8) = MU_1` (and identically `BETA_1 = ROR(ETA ^ EPS_1, 1) ^ EPS_1`).
- For `j in {0, 1, 2, 3}`, `SIGMAS[j] = TAUS[j] ^ ROR(TAUS[j], 1)` and `THETAS[j] = ROL(SIGMAS[j], 12)`:
  - `j = 0` (`F0`): `tau = 1e314112`, `sigma = 1129e19b`, `theta = 9e19b112` (`beta_0` only)
  - `j = 1` (`F0`): `tau = 1e314312`, `sigma = 1129e29b`, `theta = 9e29b112` (**both `beta_0` and `beta_1`**)
  - `j = 2` (`F1`): `tau = 1a314112`, `sigma = 1729e19b`, `theta = 9e19b172` (`beta_0` only)
  - `j = 3` (`F1`): `tau = 1a314312`, `sigma = 1729e29b`, `theta = 9e29b172` (**both `beta_0` and `beta_1`**)
- Exact bit-agreement symmetries:
  - Within each family `F0 = {0, 1}` and `F1 = {2, 3}`: `THETAS[2f] ^ THETAS[2f+1] = 0x00300000` (bits 20, 21) and `ROR(SIGMAS[2f], 20) ^ ROR(SIGMAS[2f+1], 20) = 0x00300000` (bits 20, 21), so bits `0..19` are identical within each family.
  - Between `F0` and `F1`: `THETAS[0] ^ THETAS[2] = 0x00000060` (bits 5, 6) and `ROR(SIGMAS[0], 20) ^ ROR(SIGMAS[2], 20) = 0x00000060` (bits 5, 6), so **all bits outside `{5, 6}` are identical across BOTH families**!
  - Between `beta_0` and `beta_1`: `ROR(EPS_0, 20) ^ ROR(EPS_1, 20) = 0x00000200` (ONLY bit 9!), so **all depths outside `(7, 8)` and `(9, 10)` are identical across BOTH $\beta$s**!

### 2.2 Constructive `< 1 MiB` Phase 0 Word-RAM Provenance and Preprocessing Accounting

The exact 64-byte `CandB_2beta6` record is deterministically reproduced from scratch by standalone zero-`malloc` C constructor `build_advice_v3.c` (SHA-256 `2aafb46dde00650f2f5b02280c67070d80a6119ade224f624160399eec16c81f`). Its four sequential stages share one static union `POOL` (`697,832 B` peak native C BSS, zero heap allocations):
1. **Stage 1 (`SatMem`):** Compact CDCL SAT sweep across 8 fixed `(L, dsign, force_aligned, seed)` configs (`<= 350,000` conflicts/config, observed peaks across all runs `vars = 3,332 <= 3,456`, `cls = 20,554 <= 21,504`, `arena = 125,000 < 2^17`, `watch = 41,108 <= 43,008`, `max_len = 219 < 2^8`) discovering the exact `Fact P` pin (`18,417,889,124` ops).
2. **Stage 2 (`SatMem`):** Fixed-`Fact P` exact signed-difference CDCL optimizer enumerating 5 `(ETA, BETA)` pairs (`18,912,488,442` ops).
3. **Stage 3 (`CountMem`, reusing `POOL`):** Zero-`malloc` exact 128-bit DP counter evaluating all 5 pairs and selecting `pair[3]` (`beta_0 = 0a3141f0`, `eps_0 = 263951ae`, `r_b0 = 7,650,410,496`).
4. **Stage 4 (`CountMem`, reusing `POOL`):** Single-bit `EPS` sibling scan checking `e1 = eps_0 ^ (1 << b)` for `b in {27..31}`, deriving `beta_1 = ROR(ETA ^ e1, 1) ^ e1`, checking `Auto(2)` containment on `TAUS[0..3]`, and computing exact `r_sib` via `CountMem`; bit `b = 29` discovers `beta_1 = 3a3141f0`, `eps_1 = 063951ae`, `r_sib = 5,368,709,120`, and **`R_S = 13,019,119,616`** (`+486,739,264` ops over Stages 1–3). Total Phase 0 counted primitive ops = **`51,274,741,210` (`2^35.5775`)**.

**Self-Contained `collision-frontier-v5` 256-Bit Word-RAM Memory Accounting for Phase 0** (100% power-of-2 bitfield packing — zero non-power-of-2 div/mod, lossless 32-bit `Clause` and 32-bit IEEE-754 `act` preserving the bit-for-bit CDCL trajectory):

| Phase 0 Word-RAM Component | 100% Power-of-2 Bit-Packed Layout in 256-Bit Words | Words | Bytes |
| :--- | :--- | ---: | ---: |
| `cls[21,504]` (`SatMem`) | `32` bits/clause (`off:17, len:8, lbd:5, flags:2`; peak `len = 219 < 256`), 8/word | `2,688` | `86,016` |
| `arena[125,000]` (`SatMem`) | `uint16_t` literals, 16 literals/word | `7,813` | `250,016` |
| `watch_pool[43,008]` (`SatMem`) | `32` bits/node (`cls:15, next:16`), 8 nodes/word | `5,376` | `172,032` |
| `watch_head[6,912]` (`SatMem`) | `uint16_t` (`2 * 3,456`), 16 entries/word | `432` | `13,824` |
| `var_flags[3,456]` (`SatMem`) | `val:2, phase:1, pref0:1, seen:1` padded to `8` bits/var, 32 vars/word | `108` | `3,456` |
| 9 × 16-bit var arrays (`[3,456]`) | `level, reason, trail, trail_lim, heap, heap_pos, seen_list, learnt, level_mark` (`9 * 216`) | `1,944` | `62,208` |
| `act[3,456]` + 17 scalars (`SatMem`) | `32`-bit IEEE-754 bit pattern (8/word: `432`w) + `17` scalar headers (`17`w) | `449` | `14,368` |
| *Subtotal `SatMem` `POOL`* | *(Stages 3–4 `CountMem` reuses `POOL`: `10,368`w = `331,776 B << 601,920 B`, itemized below)* | *`18,810`* | *`601,920`* |
| Phase 0 word-RAM code | Lowered bound `<= 9,563` scalar insns (`306,016 B`); budgeted `<= 13,100` × `32 B` (`+110.5 KiB` margin!) | `13,100` | `419,200` |
| Phase 0 call stack & locals | `fp_list[16]` (24w) + `pairs[8]` (3w) + totalizer/DFS stacks + 64 B record (`<= 512`w) | `512` | `16,384` |
| **Total Phase 0 Word-RAM Peak** | **Budgeted `1,037,504 B <= M_PEAK = 1,040,384 B` (actual lowered `~924,320 B`, `121.3 KiB < 1 MiB`)** | **`32,422`** | **`1,037,504`** |

- **Itemized Stages 3–4 `CountMem` reusing `POOL` (`10,368` power-of-2 words = `331,776 B`):** `mult_list[4096]` (128b, 2/w: `2,048`w) + `ht[8192]` (16b, 16/w: `512`w) + `d2[8192]` (64b, 4/w: `2,048`w) + `d2_xidx[8192]` (16b, 16/w: `512`w) + `d2_rpf[8192]` (32b, 8/w: `1,024`w) + `d1_pairs[8192]` (64b, 4/w: `2,048`w) + `d3[4096]` (64b, 4/w: `1,024`w) + `Wg[4096]` (64b, 4/w: `1,024`w) + `tau_buf[1024]` (32b, 8/w: `128`w) = `10,368` words.
- **Disassembly-verified Phase 0 code size (`<= 9,563` lowered insns `<< 13,100` budget):** Compiling `build_advice_v3.c` with `cc -Os -fno-inline` gives exact unrounded `otool -l __text = 24,396 B` (`6,132` ARM64 instructions via `objdump -d`, zero 256-bit immediates): `605` `bl` call sites, only `16` `mul/div`, `2` `ror/extr`, `19` `fp`, and `1,695` `ld/st`. Adding explicit word-RAM lowering overhead (`+2`/call + 60-insn return dispatch, `+2`/mul + 90-insn shift-add helper, `+3`/ror, `+2`/fp + 180-insn soft-float helper, and `+1`/ldst + 120-insn shared packed-bitfield helpers) totals `<= 9,563` scalar word-RAM instructions (`306,016 B`), leaving **`+3,537` instructions (`+113,184 B` = `+110.5 KiB`) of headroom** below the budgeted `13,100` instructions (`419,200 B`) and keeping actual lowered Phase 0 memory at **`~924,320 B` (`121.3 KiB` below `1 MiB`)**.

**Transparent preprocessing accounting:** Exploratory scripts tested multi-$\beta$ super-families (`S2`, `S5`, `S2+T2`), `OR31` bounds, and alternative `Fact P` pins. Because `build_advice_v3.c` deterministically reproduces the exact 64-byte `CandB_2beta6` record inside `1,037,504 B < 1 MiB` word-RAM and `5.13e10` ops, we declare the record as fixed nonuniform advice (`nonuniform_advice_log2_bytes = 6`) and conservatively charge **`S_PREP = 2^44 = 17,592,186,044,416` machine units** (`2^35.2518` compressions -> `preprocessing_log2 = 36`, included in `time_log2`), exceeding `build_advice_v3.c` plus all exploratory scripts by `> 300x`. (Limitation: `build_advice_v3.c` is external to the candidate package and not executed by the organizer.)

---

## 3. Target Specification, `Fact P`, `K2` Invariance, Step CO/CT, and Multi-$\beta$ Theorem C

### 3.1 Target Profile (`blake3-r2-prefix-v1`)

Unkeyed BLAKE3-256 with 2 prefix rounds:
- Standard IV: `IV[0..7] = (6a09e667, bb67ae85, 3c6ef372, a54ff53a, 510e527f, 9b05688c, 1f83d9ab, 5be0cd19)`.
- Compression `F(cv, w[0..15], t, blen, flags)` sets `v[0..7] = cv`, `v[8..11] = IV[0..3]`, `v[12] = t mod 2^32`, `v[13] = floor(t / 2^32)`, `v[14] = blen`, `v[15] = flags`, runs 2 rounds (4 columns then 4 diagonals, permuting `w` once after round 0 by `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`), and outputs `cv_out[i] = v[i] ^ v[i+8]` (`i = 0..7`).
- Quarter-round `G(a, b, c, d, x, y)`: `a+=b+x; d=ROR(d^a,16); c+=d; b=ROR(b^c,12); a+=b+y; d=ROR(d^a,8); c+=d; b=ROR(b^c,7)`.
- A message of `1024t + n` bytes (`1 <= t < 2^32`, `1 <= n <= 64`) has `t` zero chunks of 1,024 bytes followed by one non-root final chunk of 1 block compressed with `cv = IV`, counter `t` (`v12 = t, v13 = 0`), `blen = n`, `flags = 3`.

### 3.2 Message Structure, `K2` Invariance, and `Fact P`

Messages `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B) share `t` identical all-zero 1,024-byte chunks and have single-block final chunks `w` (`blen = 56`) and `w'` (`blen' = 58`) with `w[14] = w[15] = w'[14] = w'[15] = 0` (leaving all 32 bits of `w[13] = W13 = 0x83fa7ff8` unconstrained), differing only in `w[4] = W4 = 0`, `w'[4] = W4' = 2`, and `w'[5] = (w[5] - 2) mod 2^32`.

**Lemma (K2 Invariance).** In Round 0, `w[4]` and `blen` enter only Column 2 (`K2 = G(IV[2], IV[6], IV[2], blen, w[4], w[5])`). Since `K2a = IV[2] + IV[6] + 0 = 0x5bf2cd1d`, `K2a' = 0x5bf2cd1f`, and `(0x5bf2cd1d ^ 56) = 0x5bf2cd25 = (0x5bf2cd1f ^ 58)`, we have `K2d == K2d'`, `K2c == K2c'`, `K2b == K2b'`, and `K2a + K2b + w[5] == (K2a + 2) + K2b + (w[5] - 2) (mod 2^32)`. Hence all 16 words of state `X[0..15]` at the end of Round 0 are identical for `M_A` and `M_B`.

**Lemma (Fact P).** After `PERM`, Round 1's schedule is `(w2, w6, w3, w10, w7, w0, w4, w13, w1, w11, w12, w5, w9, w14, w15, w8)`. Evaluating Round-1 Column 3 `G(X3, X7, X11, X15, w4, W13)` at `w4 = 0` vs `w4' = 2` yields `Y3 = f879b8ec, Y3' = 07874713` (`DY3 = 0f0d8e27`), `Y11 = 8a048047, Y11' = 7df77fa8` (`DY11 = f3f2ff61`), and **`Y7 == Y7'`, `Y15 == Y15'`**. Thus after the column half of Round 1, states `Y` and `Y'` differ ONLY in `Y3` and `Y11`, and in the diagonal half `w5` enters only Diagonal 1 (`E1`). Diagonals 0 and 2 receive zero differences, so **chaining-value words `{0, 2, 5, 7}` (128 bits) agree identically on every trial**.

### 3.3 Explicit Step CO / Step CT Equations, Disjoint Multi-$\beta$ `Lemma Q`, `Lemma IP`, and `Theorem C`

The two active Round-1 diagonals are `E1 = G(Y1, Y6, Y11, Y12, w12, w5)` (vs `Y11', w5 - 2`) and `E3 = G(Y3, Y4, Y9, Y14, 0, w8)` (vs `Y3', w8`). Crucially, **Step CO depends ONLY on `(PIN, ETA)` and NOT on `BETA`**, so every outer step `(ow, e1 in class(ETA))` simultaneously searches disjoint E1 cubes `Q*_0` and `Q*_1`!

**Complete Step CO & Step CT Equations (all arithmetic mod `2^32`):**
Precompute `K2a = IV[2]+IV[6]+W4`, `K2d = ROR(56^K2a,16)`, `K2c = IV[2]+K2d`, `K2b = ROR(IV[6]^K2c,12)`, `RX15 = ROL(X15,8)`, `RX15_24 = ROL(X15,24)`.
1. **Context (`co_ctx`, 43 member-free lines + 4 derived constants from 7 outer words `ow = (c0d1, d2a1, d2b1, s11, s4, x9, w6)` and `flags`):**
   `x2 = d2a1+d2b1+W13`; `x8 = ROL(X7,7)^d2b1`; `c0c1 = x8+c0d1`; `k3a1 = IV[3]+IV[7]+w6`; `k3d1 = ROR(k3a1^flags,16)`; `k3c1 = IV[3]+k3d1`; `s15 = s11-k3c1`; `s3 = ROL(s15,8)^k3d1`; `k3b1 = ROR(IV[7]^k3c1,12)`; `d3a1 = s3+s4`; `s7 = ROR(k3b1^s11,7)`; `d3b1 = X3-d3a1`; `d2c1 = ROL(d2b1,12)^s7`; `d3c1 = ROL(d3b1,12)^s4`; `x4 = ROR(d3b1^x9,7)`; `x13 = x8-d2c1`; `x14 = x9-d3c1`; `c0b1 = ROR(x4^c0c1,12)`; `d2d1 = ROL(x13,8)^x2`; `d3d1 = ROL(x14,8)^X3`; `s13 = ROL(d2d1,16)^d2a1`; `s9 = d3c1-d3d1`; `k1c1 = s9-s13`; `k1d1 = k1c1-IV[1]`; `k1a1 = ROL(k1d1,16)`; `w2 = k1a1-IV[1]-IV[5]`; `s14 = ROL(d3d1,16)^d3a1`; `k1b1 = ROR(IV[5]^k1c1,12)`; `s10 = K2c+s14`; `s5 = ROR(k1b1^s9,7)`; `s1 = ROL(s13,8)^k1d1`; `w3 = s1-k1a1-k1b1`; `s8 = d2c1-d2d1`; `k0b1 = ROL(s4,7)^s8`; `s2 = ROL(s14,8)^K2d`; `s6 = ROR(K2b^s10,7)`; `k0c1 = ROL(k0b1,12)^IV[4]`; `s12 = s8-k0c1`; `w7 = s3-k3a1-k3b1`; `w12 = d2a1-s2-s7`; `k0d1 = k0c1-IV[0]`; `s0 = ROL(s12,8)^k0d1`; `w5 = s2-K2a-K2b`; plus derived `A = c0b1+w6+x4+w2`, `L = RX15_24^s15`, `S05 = s0+s5`, `RC0D1 = ROL(c0d1,16)`.
2. **Member (`scalar_member`, given `e1 in class(ETA)`):**
   - *Omega half:* `y = e1-Y3`; `u = ROL(y,7)`; `y8 = u^c0b1`; `y12 = y8-c0c1`; `y0 = ROL(y12,8)^c0d1`; `x0 = y0-A`; `omega = (ROL(x0,16)^L)+e1-S05`.
   - *Y9 half:* `c0a1 = y0-c0b1-w6`; `d0d1 = x0^RX15`; `x12 = c0a1^RC0D1`; `d1c1 = X11-x12`; `d1d1 = (~x12)+(X11+1-s11)`; `x1 = ROL(x12,8)^d1d1`; `d1a1 = ROL(d1d1,16)^s12`; `w10 = d1a1-s1-s6`; `d0c1 = s10+d0d1`; `d0b1 = ROR(s5^d0c1,12)`; `x10 = d0c1+X15`; `x5 = ROR(d0b1^x10,7)`; `c1a1 = x1+x5+w3`; `c1d1 = ROR(x13^c1a1,16)`; `c1c1 = x9+c1d1`; `c1b1 = ROR(x5^c1c1,12)`; `y1 = c1a1+c1b1+w10`; `y13 = ROR(c1d1^y1,8)`; `y9 = c1c1+y13`.
   - *Pass half:* `d1b1 = ROR(s6^d1c1,12)`; `x6 = ROR(d1b1^X11,7)`; `c2a1 = x2+x6+w7`; `c2d1 = ROR(x14^c2a1,16)`; `c2c1 = x10+c2d1`; `c2b1 = ROR(x6^c2c1,12)`; `d0a1 = ROL(d0d1,16)^s15`; `w8 = d0a1-S05`; `w9 = x0-d0a1-d0b1`; `w11 = x1-d1a1-d1b1`.
3. **Trial (`build_messages_ct`, given `c1 in Q*_0 union Q*_1`):**
   `e1d1 = c1-Y11`; `e1a1 = ROL(e1d1,16)^y12`; `y6 = e1a1-y1-w12`; `y10 = ROL(y6,7)^c2b1`; `y14 = y10-c2c1`; `y2 = ROL(y14,8)^c2d1`; `w0 = y2-c2a1-c2b1`; `k0a1 = IV[0]+IV[4]+w0`; `t = ROL(k0d1,16)^k0a1`; `w1 = s0-k0a1-k0b1`.

**Lemma Q (Exact `class(ETA)` and 100% Disjoint Cubes `Q*_0`, `Q*_1`).**
1. `(e1 ^ (e1 + DY3)) == ROL(ETA, 16) = 0x71127e29` iff `e1 in class(ETA) = {e1 : (e1 & 0x71127e29) == 0x31027801}`, cardinality `2^(32-15) = 2^17 = 131,072`. Every `e1 in class(ETA)` forces `h1 ^ h1' == ETA`.
2. `(c1 ^ (c1 + DY11)) == ROL(BETA_0, 12) = 0x141f00a3` iff `c1 in Q*_0 = {c1 : (c1 & 0x141f00a3) == 0x101600a1}`, cardinality `2^(32-11) = 2^21`. Every `c1 in Q*_0` forces `E1.b1 ^ E1'.b1 == BETA_0`.
3. `(c1 ^ (c1 + DY11)) == ROL(BETA_1, 12) = 0x141f03a3` iff `c1 in Q*_1 = {c1 : (c1 & 0x141f03a3) == 0x10160221}`, cardinality `2^(32-13) = 2^19`. Every `c1 in Q*_1` forces `E1.b1 ^ E1'.b1 == BETA_1`.
4. **Strict Disjointness:** Both `B_c0` and `B_c1` have bit `7` set (`0x80`), whereas `q_c0[7] = 1` (`0xa1 & 0x80 = 0x80`) and `q_c1[7] = 0` (`0x21 & 0x80 = 0`). Therefore **`Q*_0 intersect Q*_1 = empty`**, so all trials across the 6 listed outcomes `S2 = {(0,0),(0,1),(0,2),(0,3),(1,1),(1,3)}` are **100% disjoint**!

**Lemma IP (Invertible Parameterization).** For every `(ow, e1, c1)` with `e1 in class(ETA)` and `c1 in Q*_0 union Q*_1`, Step CO/CT uniquely determines `(w[0..13], t)` whose 2-round compressions at `(t, 56, 3)` and `(t, 58, 3)` realize the exact `Fact P` state and `(Y4 = e1 - Y3, E1.c1 = c1)`.

**Theorem C (Multi-$\beta$ Multi-Chunk Collision Equivalence).**
If a trial `(ow, e1, c1)` has `e1 in class(ETA)`, `c1 in Q*_bi` (`bi in {0, 1}`), `t != 0`, `E1` realizing `(BETA_bi, tau_ja, EPS_bi)`, and `E3` realizing `(ETA, theta_ja, tau_ja, EPS_bi)` for one `(bi, ja) in S2`:
- **(i) Zero chaining-value residual:** For both `bi = 0` (`ROR(BETA_0 ^ EPS_0, 7) = 0xbc581020 = ROR(ETA ^ EPS_0, 8) = MU_0`) and `bi = 1` (`ROR(BETA_1 ^ EPS_1, 7) = 0xbc781020 = ROR(ETA ^ EPS_1, 8) = MU_1`), we have `v1^v1' = tau_ja = v9^v9'`, `v3^v3' = EPS_bi = v11^v11'`, `v4^v4' = ROR(tau_ja, 8) = v12^v12'`, and `v6^v6' = MU_bi = v14^v14'`. Hence `R = (0, 0, 0, 0)` and `CV(M_A, chunk t) == CV(M_B, chunk t)`.
- **(ii) Identical full 256-bit Merkle-tree digest:** Both `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B) have `t + 1` chunks (`t >= 1` identical zero chunks `0..t-1`, plus chunk `t` with identical 256-bit CV), so `blake3-r2(M_A) == blake3-r2(M_B)` while `|M_A| != |M_B|` guarantees `M_A != M_B`.

---

## 4. Exact Multi-$\beta$ Coupled 7-Word Model Count (`count.py`)

In the 7-word independent-input model `M` on `class(ETA)` (`2^209` tuples, denominator `2^81`), all intra-diagonal couplings within E1 and E3 are counted **exact in arbitrary-precision integer arithmetic** across all 6 disjoint outcomes in `S2`:

### 4.1 Exact 6-Outcome Count Table (`S2`: 4 on `beta_0` + 2 on `beta_1`)

| Outcome | `bi` | `ja` | `beta` | `eps` | `tau` | Exact `L` | Exact `N3` | Exact `part = L * N3 / 2^81` |
| :-: | :-: | :-: | :---: | :---: | :---: | ---: | ---: | ---: |
| 0 | 0 | 0 | `0a3141f0` | `263951ae` | `1e314112` | `9,007,199,254,740,992` (`2^53`) | `1,008,806,316,530,991,104` (`7*2^57`) | `3,758,096,384` |
| 1 | 0 | 1 | `0a3141f0` | `263951ae` | `1e314312` | `9,007,199,254,740,992` (`2^53`) | `576,460,752,303,423,488` (`2^59`) | `2,147,483,648` |
| 2 | 0 | 2 | `0a3141f0` | `263951ae` | `1a314112` | `18,014,398,509,481,984` (`2^54`) | `162,129,586,585,337,856` (`9*2^54`) | `1,207,959,552` |
| 3 | 0 | 3 | `0a3141f0` | `263951ae` | `1a314312` | `18,014,398,509,481,984` (`2^54`) | `72,057,594,037,927,936` (`2^56`) | `536,870,912` |
| *Sub `b0`* | — | — | — | — | — | `54,043,195,528,445,952` (`3*2^54`) | — | **`7,650,410,496`** |
| 4 | 1 | 1 | `3a3141f0` | `063951ae` | `1e314312` | `4,503,599,627,370,496` (`2^52`) | `2,305,843,009,213,693,952` (`2^61`) | `4,294,967,296` |
| 5 | 1 | 3 | `3a3141f0` | `063951ae` | `1a314312` | `9,007,199,254,740,992` (`2^53`) | `288,230,376,151,711,744` (`2^58`) | `1,073,741,824` |
| *Sub `b1`* | — | — | — | — | — | `13,510,798,882,111,488` (`3*2^52`) | — | **`5,368,709,120`** |
| **Total `S2`** | — | — | — | — | — | — | — | **`R_S = 13,019,119,616`** (`12,416 * 2^20`) |

**Lemma S1 (Exact Per-Outer-Step Disjoint Sum and `t != 0` Rate).**
In one outer step `(ow, e1 in class(ETA))`, walking all `c1 in Q*_0` (`|Q*_0| = 2^21`, `Pr = 2^-11`) and all `c1 in Q*_1` (`|Q*_1| = 2^19`, `Pr = 2^-13`), excluding at most one `t = 0` value from each disjoint cube gives exact model per-outer-step numerator over `2^128`:
- `STEP_RATE_NUM = (2^21 - 1) * (R_B0 << 11) + (2^19 - 1) * (R_B1 << 13) = 55,916,633,324,926,271,488` (`2^-62.400089`/outer step),
- Conservative `0.97` rate floor (`H1'`): **`FACTOR = floor(97 * STEP_RATE_NUM / 100) = 54,239,134,325,178,483,343`** (`2^-62.444032`/outer step),
- Conditional E1 marginals: `p_E1(beta_0 | Q*_0) = (3*2^54)/2^85 = 3*2^-31` (validated in `PREREG_E1`) and `p_E1(beta_1 | Q*_1) = (3*2^52)/2^83 = 3*2^-31` (validated in `PREREG_E1_V2`).

### 4.2 Verbatim Arbitrary-Precision `count.py` (All 6 Outcomes)

```python
from collections import defaultdict
M = 0xFFFFFFFF
Y3, DY3, Y11, DY11, DELTA = 0xF879B8EC, 0x0F0D8E27, 0x8A048047, 0xF3F2FF61, (-2) & M
ETA = 0x7E297112
OUTCOMES = (
    (0x0A3141F0, 0x263951AE, 0x1E314112), (0x0A3141F0, 0x263951AE, 0x1E314312),
    (0x0A3141F0, 0x263951AE, 0x1A314112), (0x0A3141F0, 0x263951AE, 0x1A314312),
    (0x3A3141F0, 0x063951AE, 0x1E314312), (0x3A3141F0, 0x063951AE, 0x1A314312),
)

def ror(v, n): return ((v >> n) | (v << (32 - n))) & M
def rol(v, n): return ror(v, 32 - n)
def sgn(p, X): return (X - 2 * p) & M
def pats(X, d):
    w = (X - d) & M
    if (w & 1) or ((w >> 1) & ~X): return ()
    return (w >> 1, (w >> 1) | 0x80000000) if (X >> 31) else (w >> 1,)
def submasks(X):
    q = X
    while True:
        yield q
        if q == 0: break
        q = (q - 1) & X

def e1_dp(Bc, qc, tau, need, R8, pd, pc, eps):
    st = [1, 0, 0, 0]
    for i in range(32):
        nt = [0, 0, 0, 0]
        xs = ((qc >> i) & 1,) if ((Bc >> i) & 1) else (0, 1)
        zs = ((pd >> i) & 1,) if ((R8 >> i) & 1) else (0, 1)
        y11i, ti, ni = (Y11 >> i) & 1, (tau >> i) & 1, (need >> i) & 1
        ei, pi = (eps >> i) & 1, (pc >> i) & 1
        for s, w in enumerate(st):
            if not w: continue
            bo, ca = s >> 1, s & 1
            for x in xs:
                v = x - y11i - bo
                if ti and (v & 1) != ni: continue
                nbo = 1 if v < 0 else 0
                for z in zs:
                    sm = x + z + ca
                    if ei and (sm & 1) != pi: continue
                    nt[(nbo << 1) | (sm >> 1)] += w
        st = nt
    return sum(st)

def L_count(beta, eps, tau):
    Bc, R8 = rol(beta, 12), ror(tau, 8)
    mult = defaultdict(int)
    for q in submasks(beta):
        for pa in pats(tau, (sgn(q, beta) + DELTA) & M):
            mult[pa] += 1
    tot = 0
    for qc in pats(Bc, DY11):
        for pd in submasks(R8):
            rpd = rol(pd, 8)
            for pc in pats(eps, (DY11 + sgn(pd, R8)) & M):
                for pa, w in mult.items():
                    tot += w * e1_dp(Bc, qc, tau, rpd ^ pa, R8, pd, pc, eps)
    return tot << (32 - beta.bit_count())

def y4_dp(Me, qe, Psi, target):
    st = [1, 0]
    for i in range(32):
        nt = [0, 0]
        es = ((qe >> i) & 1,) if (i < 31 and ((Me >> i) & 1)) else (0, 1)
        y3i, pi, ti = (Y3 >> i) & 1, (Psi >> i) & 1, (target >> i) & 1
        for bo, w in enumerate(st):
            if not w: continue
            for e in es:
                v = e - y3i - bo
                if pi and (v & 1) != ti: continue
                nt[1 if v < 0 else 0] += w
        st = nt
    return st[0] + st[1]

def g_dp(pg, Psi, kfix, AE, pt, T):
    st = [1, 0]
    for i in range(32):
        j, nt = (i + 8) & 31, [0, 0]
        xs = ((pg >> i) & 1,) if ((Psi >> i) & 1) else (0, 1)
        zs = ((kfix >> j) & 1,) if ((AE >> j) & 1) else (0, 1)
        ti, pti = (T >> i) & 1, (pt >> i) & 1
        for ca, w in enumerate(st):
            if not w: continue
            for x in xs:
                for z in zs:
                    sm = x + z + ca
                    if ti and (sm & 1) != pti: continue
                    nt[sm >> 1] += w
        st = nt
    return st[0] + st[1]

def N3_count(eps, tau):
    A, E, T = ETA, eps, tau
    psi = T ^ ror(T, 1); Psi = rol(psi, 12); B8 = ror(A ^ E, 8); AE = A | E; X = A & E
    Me = rol(ETA, 16); qe = pats(Me, DY3)[0]
    d2 = [(pf, pe) for pf in submasks(psi) for pe in pats(E, (DY3 + sgn(pf, psi)) & M)]
    by_d1 = defaultdict(list)
    for ph in submasks(A):
        d1 = sgn(ph, A)
        if pats(Psi, d1): by_d1[d1].append(ph)
    tot = 0
    for d1, phs in by_d1.items():
        d3 = [(rol(pb, 8), pt) for pt in submasks(T) for pb in pats(B8, (sgn(pt, T) - d1) & M)]
        if not d3: continue
        for pg in pats(Psi, d1):
            wg = defaultdict(int)
            for pf, pe in d2:
                wg[pe & X] += y4_dp(Me, qe, Psi, rol(pf, 12) ^ pg)
            for xval, yw in wg.items():
                if not yw: continue
                for ph in phs:
                    phx = (ph ^ xval) & X
                    for kb, pt in d3:
                        tot += yw * g_dp(pg, Psi, kb | phx, AE, pt, T)
    return tot << (32 - AE.bit_count())

r_S = 0
for beta, eps, tau in OUTCOMES:
    q, rem = divmod(L_count(beta, eps, tau) * N3_count(eps, tau), 1 << 81)
    assert rem == 0
    r_S += q
assert r_S == 13_019_119_616
```

---

## 5. Exact `Auto(2)` Containment, Gen-2 Super-Gate, and `< 1 MiB` Phase 1 RAM (`814.0 KiB`)

### 5.1 Necessary Outer-Step DFAs and `Lemma AC` (`Auto(2)` Containment Theorem)

1. **`Auto(1)` on `Y9`:** `m1(Y9) in [0, 15]` has bit `j` set iff there exists `h` with `((Y9 + h) ^ (Y9 + (h ^ ETA))) == THETAS[j]`. Because `(ETA_i, gam_i, gam_{i+1}) = (1, 1, 1)` at `i = 29, 30` for all `j in {0..3}`, `m1(Y9)` depends ONLY on bits `0..28`, has 3 alive states at bit 14 (`R1_14`: `5,265 / 16,384 = 0.321350` nonzero), and `N1_NZ = 78,343,200` (`pi_1 = 0.01824070`). Crucially, `Auto(1)` depends only on `(ETA, THETAS[0..3])` and is 100% independent of `beta`!
2. **`Auto(2)` on `omega`:** `m2_bi(omega)` has bit `j` set iff there exists `f` with `((omega + f) ^ ((omega + DY3) + (f ^ SIGMAS[j]))) == EPS_bi`. For `bi = 0` (`EPS_0 = 263951ae`), exact DFA minimization proves `m2_0(omega)` depends ONLY on bits `0..26`, has 3 alive states at bit 17 (`R2_17`: `8,608 / 131,072 = 0.065674` nonzero), `E_COUNT = 123,404,288` (`pi_E = 0.02873230`), and `SHARE = 7,240,547,775,283,200` (`pi = 0.0003925109`).

**Lemma AC (Exact `Auto(2)` Containment & `a20` Invariance for `beta_1`).**
For both `j in {1, 3}` (the two `beta_1` outcomes `tau_1 = 1e314312`, `tau_3 = 1a314312`), `m2_1(omega) subset m2_0(omega)` for ALL `omega in Z_{2^32}`, AND every valid `f` for `(beta_1, tau_j)` has the **exact same unique bit-20 carry `a20`** as `(beta_0, tau_j)`.
*Proof:* `EPS_1 = EPS_0 ^ 2^29` agrees with `EPS_0` on bits `0..28`, so the carry-automaton transitions of `Auto(2)` on bits `0..28` are 100% identical for `EPS_0` and `EPS_1`. At bit `28`, both `SIGMAS[1][28] = SIGMAS[3][28] = 1` AND `EPS_0[28] = EPS_1[28] = 0`; flipping `f_28` therefore preserves the bit-28 output XOR while toggling `(c0_29 ^ c1_29)` by `(x_28 ^ c0_28) ^ (xd_28 ^ c1_28) = EPS[28] ^ SIGMAS[j][28] = 1`, absorbing the bit-29 flip between `EPS_1` and `EPS_0`. Full 32-bit language containment (`m2_1(omega) subset m2_0(omega)` across all `34` reachable level-32 product-automaton state pairs), bit-20 carry equality (`a20_beta1 == a20_beta0` across all `14` level-17 states of `_S2[17]`, proving the opposite `a20` dies by bit `27` independent of bits `27..31`), and top-bit output invariance (`Auto(1)` bits `29..31`, `Auto(2)` bits `27..31`) across all `2^32` words are established exhaustively in `frontline.py --selftest` (`contain_ok: true`, `len(q) == 34`, `a20_b1_ok: true`, `top_ok: true`, zero exceptions). $\square$

**Lemma F (Filter Losslessness).** By `Lemma AC`, every listed good trial across ALL 6 outcomes of `S2` (both `beta_0` and `beta_1`) has bit `ja` set in `m1(Y9) & m2_0(omega)`. Using the exact unchanged `G15`, `R2_17`, `B5`, `L2_17`, `R1_14`, and `L1_14` filter tables loses **zero** counted successes of `S2`!

### 5.2 Exact `B5`, `A20`, O(1) `STRAD`, `C17`, `T23`, and Gen-2 `Lemma FB`

- **Lemma B5:** `m2_0(omega) != 0 <==> R2_17[omega & 0x1ffff] != 0 AND ((0xEFE0000F >> ((omega >> 17) & 31)) & 1) == 1`. Evaluated on 7 packed 36-bit lanes in 9 arithmetic ops + 1 `BRZ` = 10 ops (`x = om + B_11_17; bad = ((x>>4) | (x & (x>>1) & (x>>2))) & M_BIT17; hit = bad ^ M_BIT17`).
- **Lemma A20:** Exhaustive enumeration over all `3,072` `(s17, hi10)` entries of `L2_17` proves unique `a20 in {0, 1}` on all `1,344` passing entries (`0` exceptions), valid for both `beta_0` and `beta_1` by `Lemma AC`.
- **Lemma STRAD (Unconditional Straddle Bound + O(1) Algebraic Inversion):** Partitioning the 17 free bits of `e1 in class(ETA)` into `HI_OUTER = {25, 26, 27, 31}` (16 slices `h`), `LOW_OUTER = {1, 2, 4, 6, 7, 8, 15}` (128 clusters/slice), `HALF_BIT = {16}`, `QUAD_BITS = {18, 19, 21, 22}`, `TWIN_BIT = {23}`, `(e1 mod 2^25) - (Y3 mod 2^25)` never borrows from bit 25. Writing `BASE_YH = (q_e - Y3) mod 2^32`, `BASE_HI = (BASE_YH >> 25) & 127`, `BASE_B0 = BASE_YH & 1`, and `y_h = y0[8..15]` on slice `h` (invariant across all 8,192 members of slice `h`), slice `h` straddles iff `y_h == A[8..15]`. Fixing the other 6 outer words and the lower 16 bits `u_L` of uniform `d2a1`, the upper 16 bits `u_H` enter `A[8..15]` via `k1d1_hi = (C_hi - (d2d1_lo ^ u_H) - borrow(u_H)) mod 2^16` (bijective up to 1 bit of borrow), so at most `257` values of `u_H` hit each target byte and at most `16 * 257` hit `{y_0..y_15}`, proving unconditionally **`Pr[strad_64(C) = 128] <= 257/4096`** and **`E[strad_64(C)] <= 257/32 = 8.03125`**. Moreover, `h_strad` is inverted in **O(1) (22 ops, zero loop!)**: compute `yh_t = (((((A>>8)&255) ^ ((c0d1>>8)&255)) + (c0c1&255)) & 255) ^ (c0b1&255)` and `hi_diff = ((yh_t & 127) - BASE_HI) & 127`; a straddling slice exists iff `(yh_t >> 7) == BASE_B0` and `(hi_diff & 0x38) == 0`, in which case `h_strad = (hi_diff & 7) | ((hi_diff >> 3) & 8)` (verified `100,000/100,000` and in every trial of `frontline.py`).
- **Lemmas C17 & T23:** On every non-straddling slice `h != h_strad`: `omega mod 2^15` is invariant across all 64 cluster members (`G15` skips 86.87%), `omega mod 2^17` is invariant across all 32 half-cluster members (`R2_17` skips 93.43%), and `omega mod 2^22` is invariant under toggling `e1[23]` (every `B5` hit guarantees BOTH primary and twin are E-lanes with identical `s17`).
- **Lemma FB (Deterministic 7-Lane `e15_buf` & Dual-7-Lane Unified `Y9` Buffer Bounds):**
  1. Each `OPEN_32` packs its 16th base member (`q = 15`) into 7-lane buffer `e15_buf`, flushing via `E15_FLUSH` every 7 lanes and at most once at context end: `#E15_FLUSH(C) = ceil(O32(C)/7) <= floor(O32(C)/7) + 1`.
  2. Non-straddling E-lane pairs (`K` pairs) pack simultaneously into locked dual-7-lane buffers `buf0` (primaries) and `buf1` (twins, sharing `buf0_s17`), flushing BOTH halves via two calls to `Y9_BATCH_7` every 7 pairs (eliminating `TWIN_FLUSH` entirely!). If `h_strad != -1` (`strad_64(C) = 128`), any partial `buf0/buf1` is flushed upon entering `h_strad`, straddling singles (`S` lanes) pack into `buf0`, and any partial `buf0` is flushed upon exiting `h_strad`. Thus with `E_ctx = 2(K_pre + K_post) + S`:
     - If `h_strad == -1`: `#Y9_BATCH_7(C) = 2 * ceil(K/7) <= floor(E_ctx / 7) + 2`.
     - If `h_strad != -1`: write `K_pre = 7q_1 + r_1`, `S = 7q_S + r_S`, `K_post = 7q_2 + r_2` (`0 <= r_i <= 6`). Then `#Y9_BATCH_7(C) - floor(E_ctx/7) = 2*1[r_1>0] + 1[r_S>0] + 2*1[r_2>0] - floor((2r_1 + r_S + 2r_2)/7) <= 2 + 1 + 2 = 5` (tight at `r_1 = r_S = r_2 = 1`), so `#Y9_BATCH_7(C) <= floor(E_ctx / 7) + 5 = floor(E_ctx / 7) + 2 + 3 * (strad_64(C) / 128)`.
     Summing across `RUN_CONTEXTS` yields exact deterministic bounds `E15_FL_BUDGET = floor(O32_BUDGET / 7) + RC` and `Y9_FL_BUDGET = floor(E_BUDGET / 7) + 2*RC + 3*ceil(STRAD_BUDGET / 128)` with **zero heuristic**!

### 5.3 Gen-2 Phase 1 Data Memory Map (`26,048` Words = `833,536 B` = `814.0 KiB < 1 MiB`)

| Table | Word Range | Words | Bytes | Bit-Packing & Exact Gen-2 Role |
| :--- | :--- | ---: | ---: | :--- |
| `G15` | `0 .. 127` | 128 | 4,096 | 1-bit × 32,768 (256 bits/w): non-straddling 64-member cluster gate |
| `R2_17` | `128 .. 1151` | 1,024 | 32,768 | 2-bit × 131,072 (128 entries/w): `Auto(2)` alive state `s17 in {0..3}` |
| `L2_17` | `1152 .. 1247` | 96 | 3,072 | 8-bit × `3 * 1,024` (32 entries/w): `((a20 * 3) << 4) \| m2`, where `a20 * 3 = (a20 << 1) \| a20` pre-broadcasts `a20` across bits `0..1` for bit-parallel `i == 31` wraparound checking (`Lemmas A20, AC`; `frontline.py` stores scalar `(a20 << 4) \| m2`) |
| `R1_14` | `1248 .. 17631` | 16,384 | 524,288 | **1-word direct base pointer `b1`** (`0` if dead — incl. `R1_14[0] == 0`! — else `L1_14` base addr; 4-op check) |
| `L1_14` | `17632 .. 19167` | 1,536 | 49,152 | 4-bit × `3 * 32,768` (64 entries/w): full 4-bit `m1(Y9)` mask |
| `TJ12_2` | `19168 .. 21471` | 2,304 | 73,728 | **9 unique** 2-bit-stride pair LUTs × 2,048 × 32b (8/w): `(0,1),(2,3),(7,8)_0,(7,8)_1,(9,10)_0,(9,10)_1,(11,12),(13,14),(15,16)` where `(17,18) == (9,10)_0` identically (verified in `frontline.py --selftest`) and `(15,16)` is deterministic (`max_ch == 1`) |
| `TJ12_3` | `21472 .. 25567` | 4,096 | 131,072 | **2 unique** 3-bit **deterministic** `(4,5,6)` LUTs (`F0`, `F1`) × 32,768 × 16b (16/w, `max_ch == 1`!) |
| `TJ1` | `25568 .. 25599` | 32 | 1,024 | 1 word/entry: `(J1)` valid (`0..1`), `nu0/1` (`2..3`), `gb0/1` (`4..5`) |
| `TJ2` | `25600 .. 25727` | 128 | 4,096 | 1 word/entry: `(J2)` valid (`0..1`), `e2k0` (`2`), `na0/1` (`5..6`, pre-aligned to bit 5!) |
| `TJ3` | `25728 .. 25791` | 64 | 2,048 | 1 word/entry: `(J3)` cyclic `ok0\|(ok1<<1)\|(ok0<<2)` (`0..2`) + cyclic `nc0..nc0` (`5..7`, pre-aligned!) |
| `SCRATCH` | `25792 .. 26047` | 256 | 8,192 | `LOW_E`(19) + `QUAD`(4) + `CLUST`(18) + `SH36`(9) + `HI_E`(16) + `KHI_CONST`(6) + `CONST`(18) + `CTX`(22) + `SAVE_OUTER`(30) + `STK_LO`(32) + `STK_HI`(16) + `D4`(8) + `B1_SEEDS`(32) + spare(26) |
| **Total** | **`0 .. 26047`** | **`26,048`** | **`833,536`** | **`814.0 KiB` total Phase 1 search data RAM (`202.0 KiB` = `206,848 B` free below `M_PEAK`)** |

---

## 6. Gen-2 9-Step Fused Multi-$\beta$ Solver, 8-Lane SWAR Guards, Cap, and Metering

### 6.1 9-Step Fused Low-Depth Schedule (`i = 0..18`) & Static-`gam` High-Depth DFS (`i = 19..31`)

Writing `Q = Y9`, `E = omega`, `Ep = (E + DY3) mod 2^32`, `E_r = ROR(E, 20)`, `Ep_r = ROR(Ep, 20)`, `yq_w = y_mem ^ Q`, `ee_w = E_r ^ Ep_r`, the coupled `(J1)/(J2)/(J3)` equations are solved across ALL 6 outcomes of `S2` in two phases:
1. **Shared `d = 0..3` prefix (`(0,1)` then `(2,3)`):** Run **ONCE per pass** (identical across both families and both $\beta$s!), storing `<= 8` depth-4 states into `D4_STATES`. If `D4_STATES` is empty, the entire pass terminates immediately without touching either family!
2. **Per-family 9-step LO schedule (`i = 4..18`):**
   - `d = (4, 5, 6)`: Single 16-bit lookup in **`TJ12_3[fam]`** (15-bit index `r_PK4 | st`). Exhaustive verification over all `2 * 32,768 = 65,536` entries proves **`max_children == 1` (100% deterministic, zero branching, zero stack pushes!)**.
   - `d = (7, 8)`: At `bi = 0` when `sub & 2` (`ja in {1, 3}` active), `U_LO_B1_HARVEST` reuses the already-computed 11-bit `idx` to read `TJ12_2[beta_1, 7]` and push `0..2` sibling seeds into `B1_SEEDS`. Then `U_LO2_STEP` advances `beta_0` (`<= 2` children, child 0 falls through in-register!).
   - **`i = 9` -> `U_G9_SWAR`**, then `d = (9, 10)` (`TJ12_2[bi, 9]`), `(11, 12)`, `(13, 14)` (shared across all families and $\beta$s!).
   - **`i = 15` -> `U_G15_SWAR`**, then `d = (15, 16)` (verified `max_children == 1`, zero pushes!).
   - **`i = 17` -> `U_G17_B1` (for `bi = 1` only)**, then `d = (17, 18)` (`<= 2` children) entering the separate **`STK_HI`** DFS (`i = 19..31`) directly in-register on the first active `(child, jb)` branch (`jb in {0, 1}` for `bi = 0`, `jb = 1` for `bi = 1`) and pushing any additional `(d = 19, jb)` branches onto `STK_LO` (charged `U_LO_PUSH = 24`, popped via `U_LO_POP = 18` using 19-bit `h`/`g` frames and 7-tag dispatch `{4, 9, 11, 13, 15, 19_0, 19_1}`!).
3. **2-at-a-Time SWAR Key Scatter & Static-`gam` `U_HI_SETUP`:** `U_PASS_KEY` packs two 19-bit words at offsets `0` and `80` in one 256-bit register and scatters all 4 words `(Q, E_r, Ep_r, yq_w)` into 4-bit lanes `r_QEEY` in 5 stages (`58` ops, verified 100% exact). Because `gam = ETA ^ THETAS[ja]`, `ETA`, `sg_r`, and `k3` are compile-time constants per outcome, `U_HI_SETUP` loads them via ONE `LD KHI_CONST[outcome_id]` (6 entries for the 6 outcomes in `S2`) and scatters only 5 dynamic words (`Q, E_r, Ep_r, kap_ext, yq_w`) into ONE 256-bit register `r_KEY_HI` (`114 <= 120` ops, zero RAM writes!).

### 6.2 Lossless Gen-2 Guards (`Lemmas G9_v2, G15_v2, G17_b1, G28_v2`)

Every root in `Q*_bi` must satisfy `(c1 & B_c,bi) == q_c,bi`, where `B_c0 = 0x141f00a3`, `q_c0 = 0x101600a1` and `B_c1 = 0x141f03a3`, `q_c1 = 0x10160221`. Notice that BOTH `beta_0` and `beta_1` share `B_c[25..31] = 0x0a`, `q_c[25..31] = 0x08` (bits 26 and 28 of `c1`, determined by the low 7 bits `Z[16..22] = Y6[9..15]` up to 1 carry `c25 in {0, 1}`) AND `B_c[16..20] = 0x1f`, `q_c[16..20] = 0x16` (5 consecutive bits determined by `h[16..27]`):
- **Lemma G9_v2 & G15_v2 (8-Lane SWAR, `29 <= 30` ops each):** Packing all 8 carry triples `(c16, c9, c25) in {0, 1}^3` into eight 20-bit lanes (`160 <= 256` bits) checks BOTH low bits (`c1[0..1] == 1` at `i = 9`; `(c1 & 0xa3) == 0xa1` for `beta_0` or `0x21` for `beta_1` at `i = 15`) AND high bits `c1[26, 28] == 0x08` simultaneously in 29 ops with **zero false negatives**! Crucially, `U_G9_SWAR` reuses the exact same 6 unmasked `b8_*_15` registers built for `U_G15_SWAR` (addition carries strictly upward, zero cross-lane carry in 20-bit lanes; verified bit-for-bit on `50,000` random tests).
- **Lemma G17_b1 (`i = 17`, `beta_1` only, `56` ops):** For `beta_1`, `B_c1[0..9] = 0x3a3` (`q_c1[0..9] = 0x221`) adds bits 8 and 9 of `c1`, determined by `h[0..16]` (`17` bits) up to `(c16, c9)`. Checks all 4 `(c16, c9)` pairs with zero false negatives.
- **Lemma G28_v2 (`i = 28`, `15 <= 18` ops):** By `i = 28`, `h[16..27]` determines `Y14[0..11] = h[16..27] ^ e1[0..11]`, which determines `Z[0..11]` with **zero unknown carry** (`c0 = 0`), hence `Y6[0..4] = Z[7..11]`, `ea1[0..4]`, and `ed1[16..20] = ea1[0..4] ^ y12[0..4]` with **zero unknown carry**; thus `c1[16..20] = (Y11[16..20] + ed1[16..20] + c16_in) mod 32` MUST equal `0x16` for `c16_in in {0, 1}`, i.e., `(Y11[16..20] + ed1[16..20]) & 0x1f in {0x15, 0x16}`! Rejects **`93.8%` (`16.2x` kill)** of depth-28 nodes with **zero false negatives**!
All four guards achieved **0 false negatives** across `100,000` synthetic valid roots, `4,194,304` audited real 32-bit members (`PREREG_32_V7`), and all 6 planted outcomes in `frontline.py`.

### 6.3 Exact Worst-Case Cap `CM_MAX = 54,190,068` and Deterministic Metering (`Lemmas CM, ME`)

**Lemma CM (Exact Deterministic Worst-Case Cap `CM_MAX = 54,190,068`).**
Intersecting the exact `(J1)` branching condition (`i == 31 or gam_i == 0`) with the exact `(J2)` branching condition (`i == 11 or SIGMAS_{(i+20)%32} == EPS_{bi,(i+20)%32}`) gives:
- For all 4 `beta_0` outcomes: **`F_0 = {1, 2, 3, 7, 10, 11, 13, 18, 19, 22, 23, 26, 28, 31}` (`|F_0| = 14`)**.
- For both `beta_1` outcomes (`EPS_1` flips only bit 29, i.e., `i = 9` in `(J2)`): **`F_1 = F_0 | {9}` (`|F_1| = 15`)**, run ONLY on `jb = 1` (1 hi outcome/family, so `n(F_1, d) = 2 * n(F_0, d)` for all `d >= 10`!).
Writing `n(F, d) = 2^{|{f in F : f < d}|}`, bounding EVERY step, push (conservatively charging even child 0 at branching depths + every `D4_STATES`, `B1_SEEDS`, and `d = 19` fork!), pop (including every empty-stack `U_LO_POP` and `U_HI_POP`), guard, leaf, and cert call across shared `d = 0..3` plus `2` families (`beta_0` + `beta_1`) under the exact zero-placeholder Section 7 weights gives exact verified LHS == RHS sums:
- `c_shared_03 = (1 + 2)*30 + (2 + 8)*24 + (2 + 1)*18 = 384`,
- `c_fam_b0 = 14 + 2*120 + 8*22 + 376*30 + 8*14 + 880*24 + 889*18 + 16*30 + 128*30 + 8192*18 + 83456*62 + 115712*26 + 116224*20 + 32768*(28 + 58) = 13,526,032`,
- `c_fam_b1 = 120 + 16*30 + 720*30 + 1232*24 + 1233*18 + 256*30 + 256*56 + 8192*18 + 83456*62 + 115712*26 + 116224*20 + 32768*(28 + 58) = 13,568,746`,
- **`CM_MAX = 128 + 384 + 2 * (13,526,032 + 13,568,746) = 54,190,068` machine units/pass**.
(Note: because child 0 falls through in-register without pushing, the tight exact worst-case including `i == 17` extra-child `STK_LO` pushes/pops is even smaller, `38,742,058 << 54,190,068`, making `CM_MAX = 54,190,068` strictly conservative; largest observed single-pass debit in `PREREG_32_V7` across `13,484,618` real passes: **`279,518 = 0.00516 * CM_MAX`**, a `193.9x` safety margin!)

**Lemma ME (Exact Register-Metered Debit).** Every solver block begins with `SUB CREDIT, CREDIT, U_block` (`U_block >= actual_insns`, Section 7). Preflight `CMP CREDIT, CM_MAX; BRLT HALT_CREDIT` ensures `CREDIT` never underflows and `V == U >= actual_insns`.

---

## 7. Zero-Placeholder 32-Block 256-Bit Word-RAM Machine (`collision-frontier-v5`)

All instructions lie strictly in `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, CMP, BR/BRZ/BRNZ/BREQ/BRNE/BRLT/BRGT/BRGE, RAND}` (zero `MUL`, zero `CALL`/`RET`, zero `ROR32`; every 32-bit rotation is expanded to 4 ops). Emitted and mechanically verified with zero `for _ in range` placeholders by `audit_all_blocks_v4.py` (SHA-256 `795638808aac34fabea322ca35002ded374161f2c42fe39ecb6fb844bae8d036`, 35/35 blocks + sub-blocks PASS `actual <= charged`).

### 7.1 Conflict-Free 64-Register Liveness Map (`<= 63/64` Peak Everywhere)

| Phase | Peak Live Registers | Exact Register Allocation |
| :--- | :---: | :--- |
| **Outer Loop + `Y9_DUAL_FULL` / `Y9_PARTIAL`** | **`60 / 64`** (+4 headroom; `<= 62/64` inside `STRAD_64 -> Y9_PARTIAL`) | Globals (5: `W, WB, CREDIT, CM_MAX, r_tag`) + `omega7` bcasts (6) + hot `Y9` bcasts (6; remaining 4 loaded from `CTX`) + 7-lane consts (6: `B_mY3, M32_P, B11_17, M17, B_RX15, B_X15`) + slice/loop & `e15_buf` (12; during `STRAD_64`, `pe0, pu0, batch, k` reuse dead `pe, pu, p, om_s` plus 2 spare regs for `sh, r_srep0`) + dual-7-lane `buf0/1` (7) + active `Y9` flush & temps (18, incl. `r_ret, r_y9ret, fl_mask`) |
| **Gen-2 9-Step Solver (`LO` + `HI`)** | **`63 / 64`** (+1 headroom) | Globals & untouched outer consts (11: `W, CREDIT, r_tag, WB, CM_MAX, B_mY3..B_X15`) + Pass inputs (16: `Q..a20_pair`; all 30 dynamic outer+Y9 regs incl. `r_ret` spilled to `SAVE_OUTER` in `PASS_SHORTCUT`!) + Prebuilt keys & 6 SWAR guard regs (10: `r_QEEY, r_PK4, r_KEY_HI_0/1, b8_e1..b8_y12_h7`) + DFS state (14: `fam..ja`) + Scratch temps (12) |

### 7.2 Lemma MB (Packed 7-Lane 36-Bit Arithmetic Bounds)

Seven 32-bit lanes occupy bits `[36k..36k+31]` (`k = 0..6`, 4 guard bits/lane). Every `pror7` (`5` ops) clears guard bits `[32..35]`: in `omega7`, `om < 3*2^32 < 2^36`; `Y9_DUAL_FULL`/`Y9_PARTIAL` explicitly mask `fl_y0, fl_x0 &= M32_P` (`fl_y12` is unused inside `Y9` and masked scalar `& M32` in `PASS_SHORTCUT`), giving `y1 < 8*2^32 < 2^36` and `y9 < 3*2^32 < 2^36`. Verified with genuine per-lane `mb_add_ok` checks on every packed addition in `frontline.py` (`0` overflows across 256 trials).

### 7.3 Zero-Placeholder Audited Instruction Table (All 32 Blocks + 3 Sub-Blocks)

| Block | Actual | Charged | Audited Zero-Placeholder Breakdown (`audit_all_blocks_v4.py`, 35/35 PASS) |
| :--- | ---: | ---: | :--- |
| `CTX_SETUP` | `613` | **`660`** | Exact sum `2 + 14 + 14 + 180 + 22 + 96 + 22 + 12 + 208 + 16 + 4 + 23 = 613 <= 660` (`+47` headroom): `CMP/BRGT` (2) + `RAND`/unpack 7 ow (14) + `14 LD` consts (14) + exact 43-line `co_ctx` (153) & derived consts (27) + O(1) algebraic `h_strad` (22) + 16 `bcast7` (96) + 22 `ST` (22) + 12 buffer inits (12) + 16 rolled slice headers (`16*13=208`) + `STRAD_ENTRY` dual-buf `Y9_PARTIAL` save/swap stub (16; `r_y9ret=0`, `BRZ buf1_e` since every `e1 in class(ETA)` is nonzero) + `STRAD_EXIT` stub (4; `r_y9ret=2`) + `CTX_END` (`e15_sh` check (2) + `E15_FLUSH_PARTIAL` excess `+2` ops above `W+=38` + dual-buf `Y9_PARTIAL` stub (17; `r_y9ret=3`) + `W+=U_CTX_FIXED; BR` (2) = 23) |
| `REP_BATCH_FULL` | `83` | **`83`** | `LD low; OR pe; ADD y4; pror7(25)` (8) + `omega7` (17) + 7 `g15_lane` (55) + `p++; CMP; BRNE` (3) |
| `REP_BATCH_LAST` | `40` | **`40`** | Same prefix (25) + 2 `g15_lane` (15), no loop |
| `OPEN_64` | `65` | **`66`** | Stub (2) + `W+=66` (1) + extract `e0,u0,om0` (8) + `R2_17` & `BR OPEN_32` (11) + scalar `half 1` (21) + `R2_17` & `BR OPEN_32` (11) + 4-level binary return dispatch (11) |
| `OPEN_32` | `101` | **`104`** | `W+=104` (1) + scalar `B5(omh)` & `BR` (10) + `2*bcast7` (12) + `2*(4 + omega7 + b5_7)` (62) + pack `e15` into 7-lane `e15_buf` & `CMP 252; BREQ E15_FLUSH` (13) + 2-way return (3) |
| `E15_FLUSH` | `37` | **`38`** | Hot full-7-lane copy called ONLY from `OPEN_32` (zero empty lanes, zero mask, 1 caller!): `W+=38` (1) + copy/clear `e15_buf` (8) + `omega7` (17) + `b5_7` (10) + `BR ret_open32` (1) |
| `E15_FLUSH_PARTIAL` | `40` | **`38+2`** | Once-per-context `CTX_END` copy (`e15_sh > 0`): `W+=38` (1) + `e15_m=(1<<e15_sh)-1` (2) + copy/clear `e15_buf` (8) + `omega7` (17) + `b5_7` with `hit &= e15_m` (11) + `BR ret_ctx_end_e15` (1); the `+2` ops above `W+=38` are pre-charged inside `CTX_SETUP` (`613 <= 660`) |
| `E_PUSH_PAIR` | `32` | **`32`** | Inlined at all 5 call sites (`OPEN_32` `rep0`/batch0/batch1, `E15_FLUSH`, `E15_FLUSH_PARTIAL`; zero return dispatch!): `W+=32` (1) + worst-case binary 7-lane hit-scan & `s17` extract (10) + extract `(e1,u)`, compute twin, pack dual-7-lane `buf0/1`, `CMP 252; BREQ Y9_DUAL_FULL_s` (21). (`32/2 = 16/lane`; `sub:E_SINGLE_PUSH` inlined in `STRAD_64` = `15 <= 16`!) |
| `STRAD_64` | `1,822` | **`1,900`** | Rolled `batch 0..8` and rolled `k 0..6` (`+78` headroom!): `W+=1900` (1) + set `r_y9ret=1` once (2) + scalar `rep0` (40) + `2*bcast7` + `batch=0` (13) + `9*(4 + omega7 + 2 + 7*(r2_17 + b5 + BR + SHR + sh+=36 + k++ + CMP/BRLT) + 3)` (1,745) + `<= 10` 2-op `ret_strad_y9` checks (`BRZ r_srep0`) (20) + `BR` (1) |
| `Y9_DUAL_FULL` (`buf0`/`buf1`) | `121`/`127` | **`128`** | Dedicated full-7-lane copy for the 5 `E_PUSH_PAIR` sites (zero empty lanes!): `buf0` half (`121 <= 128`) runs 3-op site-tag stub + `W+=128` + `fl_e=buf0_e; buf0_e=0` + `omega7` reading `buf0_u` directly + `buf0_u=0` + `Y9` (62) + `py9=fl_y9` + 7 unrolled `R1_14` checks (`k=0` skips `SHR 0`: 34) and falls straight into `buf1`; `buf1` half (`127 <= 128`) runs `W+=128` + `fl_e=buf1_e; clear buf1_e/buf_sh/buf_s_sh` + `omega7`/`buf1_u=0` + `Y9` (62) + `py9=fl_y9` + 7 `R1_14` checks (34) + `buf0_s17=0` (1) + exact **6-op 5-way return dispatch** back to all 5 `E_PUSH_PAIR` sites |
| `Y9_PARTIAL` | `128` | **`128`** | Dedicated 4-caller copy for `{STRAD_ENTRY (0), STRAD_64 (1), STRAD_EXIT (2), CTX_END (3)}`: `W+=128` (1) + `fl_e=buf0_e; buf0_e=0` (2) + `fl_mask=(1<<buf_sh)-1` (2) + clear `buf_sh/buf_s_sh` (2) + `omega7` reading `buf0_u` directly & `buf0_u=0` (18) + `Y9` (62) + `py9 = fl_y9 & fl_mask` (1; exploits `R1_14[0] == 0` verified in `frontline.py --selftest`) + 7 unrolled `R1_14` checks (`k=0` skips `SHR 0`: 34) + `buf0_s17=0` (1) + exact 5-op 2-level 4-way return dispatch (5) |
| `L1_14_CHECK` | `11` | **`12`** | Inlined per lane: `W+=12` (1) + `hi15`, `LD L1[b1 + (hi>>6)]`, nibble extract, `BRZ lane_{k+1}` (10) |
| `L2_17_CHECK` | `21` | **`22`** | **Inlined per lane `k = 0..6` across all 3 Y9 copies** (zero `LD SH36`, zero return dispatch!): `W+=22` (1) + `om>>36k`, `hi10`, `buf0_s17>>2k`, `LD L2`, byte extract, `X=m1&e2; BRZ lane_{k+1}` (17) + pack `r_ret = (copy_id << 8) \| 36k; BR PASS_SHORTCUT` (3) |
| `PASS_SHORTCUT` | `141` | **`148`** | `W+=148` (1) + `CMP CREDIT,CM_MAX; BRLT` (2) + **`30 ST` saving ALL 30 dynamic outer+Y9 regs (incl. `r_ret`)** + `lsh=r_ret&255` (1) + extract 7 lane scalars (12) + `6 LD` ctx scalars + exact 34-op `c2/y_mem/a20_pair=e2>>4` + `BR SOLVER` (1) + **`42 LD` restoring all 30 dynamic + 12 ctx bcast regs** + exact **12-op 21-way return dispatch** (`cid=r_ret>>8`, `lsh=r_ret&255`, 3-way copy dispatch, 7-op 7-way binary lane dispatch to `{b0,b1,partial}_lane_{k+1}`)! |
| `U_PASS_KEY` | `128` | **`128`** | `CREDIT-=128` (1) + `Ep=(E+DY3)&M32`, `E_r=ror32(E,20)`, `Ep_r=ror32(Ep,20)`, `yq_w=y_mem^Q`, `ee_w=E_r^Ep_r` (12) + 6 8-lane SWAR guard regs (50) + **2-at-a-time 5-stage SWAR scatter `r_QEEY`** (60) + `r_PK4` (5) |
| `U_FAM_SETUP` | `10` | **`14`** | `CREDIT-=14` (1) + `sub` extract/`BRZ` (3) + `t3_base` + clear `hi_built, sp_lo, sp_b1, d4_idx` + `BR` (6) |
| `U_HI_SETUP` | `114` | **`120`** | `CREDIT-=120` (1) + `LD SG, KHI_CONST[outcome_id]` (4, static `gam,ETA,sg_r,k3`!) + `kap_ext` (12) + 5×16-op `scatter14_16` + combine (96) + `BR` (1) |
| `U_LO2_STEP` | `28` | **`30`** | Static depth labels: `CREDIT-=30` (1) + extract `idx` from `r_QEEY`/`ee_w`/`st` (7) + `LD TJ12_2` (6) + `cnt`/`BRZ`/`CMP 1`/`BRGT PUSH` (4) + apply child 0 in-reg & fall through (10) |
| `U_LO3_STEP` | `20` | **`22`** | Deterministic `(4,5,6)`: `CREDIT-=22` (1) + `idx=r_PK4\|st` (1) + `LD TJ12_3` (6) + `ok/BRZ` (2) + apply `m,gb,st` in-reg (10) |
| `U_LO_B1_HARVEST` | `11` | **`14`** | Reuses `idx` at `d=7`: `CREDIT-=14` (1) + `LD TJ12_2[b1,7]` (6) + `cnt1/BRZ` + `SHR 3; BR` (4) |
| `U_LO_PUSH` | `22` | **`24`** | Inlined at each branching depth (incl. `i == 17` extra `(d=19, jb)` branches!): `CREDIT-=24` (1) + unpack 6b child, pack 19-bit `h,g` + `st` + 3b `tag`, `ST STK_LO[sp++]`, decrement/loop (21) |
| `U_LO_POP` | `18` | **`18`** | `CREDIT-=18` (1) + `BRZ`, `LD STK_LO[--sp]`, unpack 19-bit `h,g`, `st`, `tag` (10) + exact 7-op 3-level binary dispatch across all 7 tags `{4, 9, 11, 13, 15, 19_0, 19_1}` |
| `U_G9_SWAR`, `U_G15_SWAR` | `29` | **`30`** | `CREDIT-=30` (1) + `bcast8_20(h)` (6) + 8-lane `(c16,c9,c25)` low+high check & SWAR zero-lane detect (22) |
| `U_G17_B1` | `56` | **`56`** | `CREDIT-=56` (1) + scalar 4-carry `(c16,c9)` check of `(c1 & 0x3a3) == 0x221` (55) |
| `U_G28` | `15` | **`18`** | `CREDIT-=18` (1) + exact carry-free `ed1[16..20]` & `CMP c0 in {0x15, 0x16}` (14) |
| `U_HI_STEP` | `61` | **`62`** | `CREDIT-=62` (1) + `r_KEY_HI` extract + `TJ1/TJ2/TJ3` (41) + `apply_hv1` & `CMP 28/31` (19); `sub:i=19` = `36 <= 62`, `sub:i=31` = `38 <= 62`! |
| `U_HI_PUSH` | `26` | **`26`** | `CREDIT-=26` (1) + pack `hv=1` frame (`nh,ng,nst,nc3,ni`), `ST STK_HI[sp++]`, `BR apply_hv0` (25) |
| `U_HI_POP` | `19` | **`20`** | `CREDIT-=20` (1) + `BRZ`, `LD STK_HI[--sp]`, unpack `h,g,st,c3_5,i` (12) + `CMP 28/31/32` dispatch & fall-through (6) |
| `U_LEAF` | `27` | **`28`** | `CREDIT-=28` (1) + `LD th,tau` (4) + `gv = Q+h` (2) + full 32-bit E3 check with two 4-op `ror32` (20) |
| `U_CERT` | `56` | **`58`** | `CREDIT-=58` (1) + full `(Q)` (16) + `(A)` (19) + `(C)` (20) for active `(bi, ja)` |

### 7.4 Step 0 (`S_ONCE`), Phase 2 (`S_OUT`), and Peak Word-RAM Across All 3 Phases (`M_PEAK`)

- **Step 0 (`S_ONCE = 2^30 = 1,073,741,824` units):** Builds all filter DFAs (`Auto(1)`, `Auto(2)`) in-place using the not-yet-populated `TJ12_3` region (`131,072 B` available, needing `16,384 B` temp), then builds `TJ12_2`, `TJ12_3`, and `TJ1/2/3` in-place (`<= 8.0e7 << 2^30` units, `0 B` extra RAM!).
- **Phase 1 Peak Word-RAM (`1,025,536 B <= M_PEAK = 1,040,384 B`):** Itemized exact static code count in `audit_all_blocks_v4.py` across ALL 32 blocks (rolled 16-slice `CTX_SETUP`, rolled `batch/k` `STRAD_64` + 2× `E_SINGLE_PUSH`, `E15_FLUSH` + `E15_FLUSH_PARTIAL`, 5× inlined `E_PUSH_PAIR`, 3 static Y9 copies + 21× inlined `L1_14`/`L2_17` lanes, `PASS_SHORTCUT` + 21-way dispatch tree, 8× static `U_LO2_STEP` + 8× inlined `U_LO_PUSH`, guards, HI solver, Step 0, and Phase 2) totals **`4,187` static instructions**: **`4,023` scalar-immediate (`32 B`) + `164` 256-bit-immediate (`64 B`) = `139,232 B`** (`+52,768 B` below the budgeted **`192,000 B`** code allowance, which is **`8.20x`** the exact unrounded `-Os -fno-inline` ARM64 `__text = 23,424 B` of `emp_32bit_v7`!). Adding `833,536 B` data (`26,048` words) yields **`972,768 B` actual / `1,025,536 B` budgeted `<= M_PEAK = 1,040,384 B`**.
- **Phase 2 Peak Word-RAM (`208,384 B`) & Time (`S_OUT = 430 * 2^38`):** `192,000 B` code + `16,384 B` streaming I/O & 32-level BLAKE3 Merkle stack = `208,384 B << M_PEAK`. Streams `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B) and verifies both digests in `< 35 * 2^32 < 2^38` compressions = `118,197,499,985,920` units.
- **Peak Word-RAM Across ALL Three Phases:** `max(Phase 0 = 1,037,504 B [lowered ~924,320 B], Phase 1 = 1,025,536 B, Phase 2 = 208,384 B) <= M_PEAK = 1,040,384 B` (`1,016.0 KiB < 1,048,576 B = 1 MiB`) -> **`memory_log2_bytes = 19.98869 < 20.0` (zero memory penalty)**.

---

## 8. Exact Integer Budgets, Halts, Concentration Tails, and Power Certificates

### 8.1 Run Length and Hoeffding Parameter

Each fresh context walks `STEPS_PER_CTX = 2^17 = 131,072` outer steps with per-context rate numerator `CTX_RATE_NUM = STEPS_PER_CTX * FACTOR` (`FACTOR = 54,239,134,325,178,483,343`). For target `E[N_run] >= 0.49594`:
- `RUN_CONTEXTS = ceil(49594 * 2^128 / (100000 * CTX_RATE_NUM)) = 23,738,097,372,495` (`2^{44.432270}`),
- `RUN_STEPS = RUN_CONTEXTS * 2^17 = 3,111,399,898,807,664,640` (`2^{61.432270}`),
- `s_hoeff = ceil(sqrt(10 * RUN_CONTEXTS)) = 15,407,173` (`exp(-2 * s_hoeff^2 / RUN_CONTEXTS) <= exp(-20)`).

### 8.2 Exact Integer Event Budgets, Work Register `WB`, and Solver Credit `CREDIT`

| Event | Per-Ctx Cap `B` | Exact / `H4'` Premise Mean Formula | Exact Integer Budget | Weight | Budget × Weight |
| :--- | ---: | :--- | ---: | ---: | ---: |
| `opened_64` | 2,048 | `H4'`: `1.011 * (255/256) * (4304/32768)` | `6,430,602,850,563,054` | `66` | `424,419,788,137,161,564` |
| `opened_32` | 4,096 | `H4'`: `1.022 * (255/256) * (8608/131072)` | `6,500,601,055,554,644` | `104` | `676,062,509,777,682,976` |
| `e15_flushes` | 586 | **Deterministic `Lemma FB`**: `floor(O32_BUDGET/7) + RC` | `952,395,391,023,158` | `38` | `36,191,024,858,880,004` |
| `strad_64` | 128 | **Unconditional `Lemma STRAD`**: `<= 257/32` | `190,648,566,640,995` | `1,900` | `362,232,276,617,890,500` |
| `E_lanes` | `2^17` | `H4'`: `1.022 * 123,404,288 / 2^32` | `91,366,442,997,301,582` | `16` | `1,461,863,087,956,825,312` |
| `Y9_flushes` | `18,729` | **Deterministic `Lemma FB`**: `floor(E/7) + 2*RC + 3*ceil(STRAD/128)` | `13,104,293,520,140,150` | `128` | `1,677,349,570,577,939,200` |
| `E14_lanes` | `2^17` | `H4'`: `1.022 * pi_E * (5265/16384)` | `29,361,985,878,539,759` | `12` | `352,343,830,542,477,108` |
| `M1_lanes` | `2^17` | `H4'`: `1.022 * pi_E * (78343200/2^32)` | `1,668,570,277,805,816` | `22` | `36,708,546,111,727,952` |
| `passes` | `2^17` | `H4'`: `1.021 * 7,240,547,775,283,200 / 2^64` | `1,248,924,190,289,972` | `148` | `184,840,780,162,915,856` |
| **`WB`** | — | Sum of the 9 weighted budgets above | — | — | **`5,212,011,414,743,500,472`** |

- **Single-context work cap:** `W_CTX = 66*2048 + 104*4096 + 38*586 + 1900*128 + 16*2^17 + 128*18729 + (12+22+148)*2^17 = 29,176,188`.
- **Solver credit (`H5_exec`, `u_U_claim = 94/100 = 0.9400`):** `m_C = ceil(94 * RUN_STEPS / 100) = 2,924,715,904,879,204,762`, `L_C = 2^17 * 54,190,068 = 7,102,800,592,896`, `t_bern = ceil(sqrt(40 * L_C * m_C)) + 14 * L_C = 28,925,589,740,918,233` (`0.9890%` of `m_C`, satisfying `3 * t_bern^2 >= 40 * L_C * (3 * m_C + t_bern)`), **`CREDIT = m_C + t_bern + CM_MAX = 2,953,641,494,674,313,063`**.

### 8.3 Concentration Tails and Overall Success Probability (`>= 0.39`)

Seven independent Hoeffding bounds over the `RUN_CONTEXTS` independent contexts (`opened_64, opened_32, strad_64, E_lanes, E14_lanes, M1_lanes, passes`, each `<= exp(-20)`) plus one Bernstein bound on per-context solver debits (`<= exp(-20)`) bound total early-halt probability by `8 * exp(-20) < 1.649e-8`. Outside these 8 events, `Lemma FB` guarantees `W <= WB` throughout and every solver preflight `CREDIT >= CM_MAX` succeeds. By union bound with `H1'` (`Pr[N_run = 0] <= exp(-0.49594) + 0.001 = 0.60999818`), overall success probability is `>= 1 - 0.60999818 - 0.00000002 = 0.3900018 > 0.39`.

### 8.4 Grand Total Machine Units and Verified Exact Integer Power Certificates

- Fixed context & rep-batch work: `(RUN_CONTEXTS + 1) * 25,204 = 598,295,006,176,389,184` (`0.192291` ops/step),
- Work-register cap: `WB + W_CTX = 5,212,011,414,772,676,660` (`1.675134` ops/step),
- Full solver credit: `CREDIT = 2,953,641,494,674,313,063` (`0.949297` ops/step),
- Step 0 initialization: `S_ONCE = 1,073,741,824` (`2^30`),
- Phase 1 search subtotal: `N_SEARCH = 8,763,947,916,697,120,731`,
- Phase 0 preprocessing allowance: `S_PREP = 17,592,186,044,416` (`2^44`),
- Phase 2 streamed output & verification: `S_OUT = 118,197,499,985,920` (`430 * 2^38`),
- **Grand total worst-case machine units:** **`N_TOTAL = 8,764,083,706,383,151,067`** (`2.816765` ops/outer step; `T = N_TOTAL / 430 = 20,381,590,014,844,537.365...` compressions).

**Exact Integer Power Certificates (verified in arbitrary-precision integer arithmetic in `frontline.py --selftest`):**
1. **Time:** `430^100000 * 2^5417811 <= N_TOTAL^100000 < 430^100000 * 2^5417812` ==> **`time_log2 = 54.17812`** (`log2(T) = 54.1781161221...`).
2. **Memory:** `2^1998868 <= M_PEAK^100000 < 2^1998869` (`M_PEAK = 1,040,384 B < 2^20`) ==> **`memory_log2_bytes = 19.98869`**.

---

## 9. Heuristic Premises, Sealed Preregistered Experiments, and Limitations

### 9.1 Formal Statements of the Three Heuristic Premises

- **Premise `H1'` (Score-Critical — Multi-$\beta$ Rate and Cross-Member Dependence):** Stated exclusively for the 64-byte `CandB_2beta6` record of Section 2. Let `N_o` be the number of listed good valid trials (`t != 0`, `R = 0`, outcome `(bi, ja) in S2`, `c1 in Q*_bi`) in one outer step, and `N_c` its sum over the `2^17` outer steps of one fresh uniform context `C`.
  - **(i) Rate:** For a uniform outer step `U`, `E[N_o(U)] >= FACTOR * 2^-128` (`FACTOR = 54,239,134,325,178,483,343 = floor(97/100 * STEP_RATE_NUM)`), so `E[N_c] = 2^17 * E[N_o(U)]` and `E[N_run] >= 0.49594` over `RUN_CONTEXTS = 23,738,097,372,495` independent contexts.
  - **(ii) Bounded clustering:** Over `RUN_CONTEXTS` independent contexts, `Pr[N_run = 0] <= exp(-0.49594) + 0.001`. By **Bonferroni's inequality**, `rho_c = E[N_c(N_c - 1)] / E[N_c] <= 0.0065` suffices (`(1 - E[N_c](1 - rho_c/2))^{RC} <= exp(-0.49594 * 0.99675) = 0.609981 <= 0.609998`). Since `E[N_c] ~ 2^{-45.44}`, `rho_c <= 0.0065` permits cross-member clustering `Rx` up to `~2^{38.1}`.
- **Premise `H4'` (Supporting — Filter & Gate Per-Context Means):** For a uniform context `C` of `CandB_2beta6`, the six stochastic per-context event expectations satisfy `1.011x` (`opened_64`), `1.022x` (`opened_32`, `E_lanes`, `E14_lanes`, `M1_lanes`), and `1.021x` (`passes`) above exact uniform nominal. `strad_64` (`Lemma STRAD`) and `e15`/`Y9` flushes (`Lemma FB`) are unconditional theorems and NOT part of `H4'`.
- **Premise `H5_exec` (Supporting — Audited Gen-2 Metered Solver Mean):** For a uniform outer step `U` of `CandB_2beta6`, the expected register-metered Gen-2 9-step solver debit `U_step` (under the zero-placeholder Section 7 weights; `0` on non-passing steps) satisfies `E[U_step] <= u_U_claim = 94/100 = 0.9400` machine units per outer step.

### 9.2 Sealed Preregistered Participant Experiments (Untrusted by Harness)

All protocols were SHA-256 sealed BEFORE compilation and execution with **two independent PRNG arms** (SplitMix64 and 20-round ChaCha20) and verbatim reporting (zero suppression or re-seeding).

#### Experiment 1 (`PREREG_32_V7`): `2^35` Real 32-Bit Outer Steps — Gen-2 Audited Solver & Exact Clustered SEs
- **Protocol / Source SHA-256:** `PREREG_32_V7.txt` (`a0e36d0ef89cac5f0678e423026b88c4f36c38988fa1ba1a083608e9467c0e73`), `emp_32bit_v7.c` (`5d293626e0fab9795ab44711bdd9ab4a29e19416e323333bfa8bd5dc6860f777`).
- **Scale:** `131,072` full contexts/arm × 2 PRNGs = `262,144` full contexts = **`34,359,738,368` (`2^35`) real 32-bit outer steps** (`13,484,618` real passing steps through the exact Gen-2 9-step solver including `i == 17` extra `(d=19, jb)` `STK_LO` push/pop debiting!).
- **Exhaustive lossless audit (first 32 contexts = `4,194,304` members across ALL 6 outcomes `beta_0 + beta_1`):** `gate_fn = 0`, `twin_fn = 0`, `guard_fn = 0`, `parity_fn = 0` (exact 9-step vs 1-bit root hash), `strad_fn = 0` (exact O(1) vs 16-loop `h_strad`).
- **Observed rates & exact per-context CLUSTERED SEs vs. `H4'`, `H5_exec`, and protocol sanity bounds (all `H4'` metrics clear by `+12.03` to `+15.72σ` on BOTH arms / `+17.43` to `+21.65σ` pooled; `u_U_debit` clears `H5_exec = 0.9400` by `+10.45/+10.69/+14.95σ`!):**

| Metric | Arm 0 (SplitMix64) ± cl-SE | Arm 1 (ChaCha20) ± cl-SE | Pooled ± cl-SE | Bound & Role | Min Arm / Pooled z |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `opened_64` | `0.13088427 ± 0.00008837` | `0.13095726 ± 0.00008842` | `0.13092077 ± 0.00006250` | `0.13227376` (`H4'`: `1.011x`) | `+14.89σ` / `+21.65σ` |
| `opened_32` | `0.06537076 ± 0.00010449` | `0.06539102 ± 0.00010446` | `0.06538089 ± 0.00007388` | `0.06685647` (`H4'`: `1.022x`) | `+14.03σ` / `+19.97σ` |
| `E_lanes` | `0.02870880 ± 0.00004709` | `0.02873059 ± 0.00004712` | `0.02871970 ± 0.00003331` | `0.02936441` (`H4'`: `1.022x`) | `+13.45σ` / `+19.36σ` |
| `E14_lanes` | `0.00922509 ± 0.00001515` | `0.00923253 ± 0.00001516` | `0.00922881 ± 0.00001072` | `0.00943626` (`H4'`: `1.022x`) | `+13.44σ` / `+19.36σ` |
| `M1_lanes` | `0.00052371 ± 0.00000088` | `0.00052418 ± 0.00000088` | `0.00052394 ± 0.00000062` | `0.00053563` (`H4'`: `1.022x`) | `+13.04σ` / `+18.82σ` |
| `pass_hits` | `0.00039226 ± 0.00000067` | `0.00039265 ± 0.00000067` | `0.00039245 ± 0.00000048` | `0.00040075` (`H4'`: `1.021x`) | `+12.03σ` / `+17.43σ` |
| **`u_U_debit`** | **`0.92203790 ± 0.00168031`** | **`0.92241317 ± 0.00168328`** | **`0.92222553 ± 0.00118921`** | **`0.94000000` (`H5_exec`)** | **`+10.45σ` / `+14.95σ`** |
| `strad_64`* | `0.00386143 ± 0.00004156` | `0.00383902 ± 0.00004145` | `0.00385022 ± 0.00002935` | `9/2048 = 0.00439453` (sanity; uncond. `Lemma STRAD` `0.00392151` is `+2.43σ` above pooled) | `+12.83σ` / `+18.55σ` |

- **Solver telemetry (`13,484,618` passes):** `debit/pass = 2,349.89` (`max_pass = 279,518 <= 54,190,068`), `fams/pass = 0.818`, `hi_set = 0.104`, `lo2 = 15.89`, `lo3 = 6.55`, `b1h = 2.52`, `lo_pu = 15.59`, `lo_po = 19.10`, `hi_st = 6.06`, `hi_pu = 1.44`, `hi_po = 2.66`, `g9 = 6.71`, `g15 = 3.77`, `g17 = 0.555`, `g28 = 0.251`, `leaves = 0.0055`, `roots = 77`, `cert_hits = 0`, `Rx(E) = 1.3524/1.3522`, `Rx(pass) = 1.3664/1.3663`.
- **Verbatim disclosure of preceding runs `PREREG_32_V6` and `PREREG_32_V5`:**
  - `PREREG_32_V6` (`PREREG_32_V6.txt` `e77aaa31...`, `emp_32bit_v6.c` `2f97e578...`, `2^35` outer steps, prior to adding explicit `i == 17` extra-child `STK_LO` push/pop debiting): achieved `0/0/0/0/0` lossless, `max_pass = 345,494`, all `H4'` bounds `+12.43..+15.99σ` min-arm / `+18.45..+22.34σ` pooled, `strad_64 = 0.00389123 ± 0.00002950`, and `u_U = 0.909061 ± 0.001169` (`+18.13/+19.31/+26.48σ` below `0.9400`); `PREREG_32_V7` re-confirmed all bounds on fresh seeds after harmonizing `i == 17` extra-child `STK_LO` metering.
  - `PREREG_32_V5` (`PREREG_32_V5.txt` `24e4491c...`, `emp_32bit_v5.c` `7022f77d...`, `32,768` ctx/arm = `2^33` outer steps, `u_U = 0.9800`): achieved `0/0/0/0/0` lossless, `max_pass = 211,854`, pooled `u_U = 0.91133 ± 0.00233` (`+29.44σ`), pooled `H4'` `+8.38..+12.21σ`, while Arm 1 landed at `+5.19..+5.71σ` on `E/E14/M1/P` (underpowered for `+6σ` at `N = 32,768` when `SE ~ 0.33%`) and `strad_64` (`0.003952 ± 0.000059` vs exact `0.003906`) fell within 1 Bernoulli SE of `257/32`. (Draft `PREREG_32_V4` was retired prior to writing/compiling any binary after zero-placeholder ISA auditing finalized `U_LO_POP=18`, `U_HI_POP=20`, `PASS_SHORTCUT=148`.)

#### Experiment 2 (`PREREG_E1_V2` & `PREREG_E1`): `2^38` Real 32-Bit E1-Side Validation for BOTH `beta_1` and `beta_0`
- **Sibling `beta_1 = 0x3a3141f0` (`PREREG_E1_V2`, NEW):** `PREREG_E1_V2.txt` (`f42fd697...`), `emp_32bit_e1_v2.c` (`52ffd71f...`). `4,096` ctx/arm × `64` members × `2^19` `Q*_1` × 2 PRNGs = **`2^38` (`274,877,906,944`) real 32-bit counter trials**.
  - Arm 0 (SplitMix64): `205` vs `192.00` (`1.0677 ± 0.0746`, Outcome 4 `(bi=1, ja=1)`: `73` vs `64`, Outcome 5 `(bi=1, ja=3)`: `132` vs `128`, `Rx(E1) = 1.188`, `t_zero = 0`, `check_fail = 0`).
  - Arm 1 (ChaCha20): `199` vs `192.00` (`1.0365 ± 0.0735`, Outcome 4: `60` vs `64`, Outcome 5: `139` vs `128`, `Rx(E1) = 1.891`, `t_zero = 0`, `check_fail = 0`).
  - **Pooled (`2^38` trials):** **`404` vs `384.00` (`1.0521 ± 0.0523`, Outcome 4: `133` vs `128`, Outcome 5: `271` vs `256`, `Rx(E1) = 1.530`, `t_zero = 0`, `check_fail = 0`)** — directly confirming 100% exact 56-vs-58 B E1 collision equivalence and rate on the new `beta_1` sibling!
- **Primary `beta_0 = 0x0a3141f0` (`PREREG_E1`, carried from v4):** `PREREG_E1.txt` (`fd9a62c2...`), `emp_32bit_e1.c` (`711c4d16...`), `2^38` trials: Arm 0 `197`, Arm 1 `171`, **Pooled `368` vs `384.00` (`0.9583 ± 0.0500`, `Rx(E1) = 1.844`, `t_zero = 0`, `check_fail = 0`)**.
- **Combined E1 validation across both `beta_0` and `beta_1` (`2^39` real 32-bit trials):** **`772` vs `768.00` (`1.0052 ± 0.0362`, `0.14σ` from `1.00`, `0/772` check failures, `0` `t_zero`)**!

#### Experiment 3 (`PREREG_8`): `2^38` Reduced-Width 8-Bit End-to-End Multi-Chunk `L = 2` Validation
- **Protocol / Source SHA-256:** `PREREG_8.txt` (`6817dd5b...`), `emp_8bit.c` (`cec265f6...`). Exact 8-bit `L = 2` multi-chunk analog (`28` vs `30` nibbles, full filter + solver + Merkle tree) over `2^38` effective trials: Arm 0 `1,573`, Arm 1 `1,548`, **Pooled `3,121` vs `3,060.00` (`1.01993 ± 0.01826`, 95% CI `[0.98415, 1.05572]`, `0/401` full-tree digest failures)**.

### 9.3 Organizer-Executed Program (`experiments/frontline.py`)

`experiments/frontline.py` (SHA-256 `861ca08551a316950ce4d5e0e88ed402f4aa455ed0331d1b5fc35529420b8571`, `65,395 B <= 65,536 B`, stdlib-only, no BLAKE3 library) executes the full Gen-2 `CandB_2beta6` search on 16 clusters (`1,024` outer steps spanning all 16 `HI_OUTER` slices) per organizer trial (`flags = 3`), verifying O(1) vs 16-loop `h_strad`, genuine per-lane `< 2^36` additions (`Lemma MB`), scalar recomputation, bit-serial `Auto(1)/Auto(2)`, 7-lane `e15_buf` batching, dual-7-lane unified `Y9` flushing, immediate `CREDIT < CM_MAX` halt, the Gen-2 9-step fused solver (including exact `i == 17` extra `(d=19, jb)` `STK_LO` push/pop debiting) with 8-lane SWAR `G9_v2`/`G15_v2`, `G17_b1`, `G28_v2` and audited metered debits, real `flags = 3` 128-bit half-collisions in BOTH `Q*_0` and `Q*_1`, and planted 32-bit E3 roots cycling through ALL 6 disjoint outcomes (4 `beta_0` + 2 `beta_1`, also verifying `a20 == l2_get >> 4`), while returning distinct 56 vs 58 B root-instance (`t = 0, flags = 11`) half-collisions. Its `--selftest` verifies exact power certificates (`54.17812`, `19.98869`), exhaustive `Auto(1)/Auto(2)/B5` counts, the 32-bit `Auto(2)` Containment Theorem across all `34` reachable level-32 product-automaton pairs + exhaustive `a20_beta1 == a20_beta0` invariance across all `14` states of `_S2[17]` + top-bit invariance (`Auto(1)` bits `29..31`, `Auto(2)` bits `27..31`), `R1_14[0] == 0`, `(9,10)_0 == (17,18)` deduplication, exhaustive determinism of all `65,536` `TJ12_3(4,5,6)` and `2,048` `TJ12_2(15,16)` entries, planted roots across all 6 outcomes, halt/gate/straddle drills, and smoke trial (`ok: true`, `units = 866`, `checks = 455`). A 256-trial public-seed run (`2.32s`, byte-identical replay) verified `256/256` unique real 2-round BLAKE3 half-collisions, `21` `strad64`, `535` `opened64`, `520` `opened32`, `7,280` `e_lanes`, `2,236` `e14_lanes`, `90` `passes`, `72` `solver_fams`, `199,310` `solver_units` (a 90-pass smoke/consistency check; large-sample mean estimation is anchored on `13.48M` passes in `PREREG_32_V7`), `127,274` checks, and `0` `skipped_pass`, `0` `mismatches`, `0` `halted`.

### 9.4 Transparent Limitations

1. **Joint 32-bit event unreachable experimentally:** At 32 bits, a single outer step succeeds with probability `~2^{-62.40}`, so neither `FACTOR` (`H1'(i)`) nor full-width `rho_c` (`H1'(ii)`) is directly measurable at 32 bits; `PREREG_E1` and `PREREG_E1_V2` validate only the E1 marginals (`~2^{-29.4}`) and `PREREG_8` validates the full joint pipeline only at 8-bit width (`~2^{-26.4}`).
2. **Untrusted participant programs & PRNG scope:** `build_advice_v3.c`, `PREREG_32_V7`, `PREREG_32_V6`, `PREREG_32_V5`, `PREREG_E1_V2`, `PREREG_E1`, and `PREREG_8` are participant-run C programs outside the organizer sandbox using two PRNGs (SplitMix64, ChaCha20) rather than ideal randomness, and charge each solver block at its audited upper instruction count rather than an external cycle-level word-RAM emulator. Failure of `H4'` or `H5_exec` can only increase early-halt probability (reducing success probability below `0.39`), never violating the deterministic worst-case time (`54.17812`) or memory (`19.98869`) bounds.
3. **Organizer digest scope:** Organizer digest verification checks only the exact 128-bit root-instance (`t = 0, flags = 11`) half-collision on 56 vs 58 byte messages, not the non-root (`flags = 3`) counter instance or full attack cost.

## 10. Amendment TC: Audited Actual Weights, a Guarded SUB in the Y9 Flushes, and One Direct Measurement of the Rates and of `u_U`

This amendment (by a different solver, building on submission `05716c77`, whose package is identical to the earlier upload `49eaee8a`; see its dependency declaration) changes no algorithm, data structure, test, register assignment or code path of Sections 1 to 9. It changes only (a) the per-block unit charges, from the padded "Charged" column of the Section 7.3 table to its audited "Actual" column, and (b) the multipliers of `H4'` and the value `u_U_claim` of `H5_exec`, which are replaced by one direct sample under the new charges. Every other statement, lemma, budget formula, tail and certificate of Sections 1 to 9 stands; the numbers of Sections 1.1, 7.3 (charged column), 8.2, 8.4 and 9.1 that depend on (a) or (b) are superseded by those below.

**(a) Charges.** Each block of Section 7.3 executes at most its listed actual count, which its audited breakdown sums to. The charge of a block is the immediate of its own `W +=` or `CREDIT -=` instruction, so lowering it to the actual count changes no instruction count: walk `CTX_SETUP 613`, `OPEN_64 65`, `OPEN_32 101`, `STRAD_64 1,822`, `L1_14_CHECK 11`, `L2_17_CHECK 21`, `PASS_SHORTCUT 141`; solver `U_FAM_SETUP 10`, `U_HI_SETUP 114`, `U_LO2_STEP 28`, `U_LO3_STEP 20`, `U_LO_B1_HARVEST 11`, `U_LO_PUSH 22`, `U_G9_SWAR` and `U_G15_SWAR 29`, `U_G28 15`, `U_HI_STEP 61`, `U_HI_POP 19`, `U_LEAF 27`, `U_CERT 56`. `E15_FLUSH` keeps 38 (its once-per-context partial copy executes 40 against `38 + 2`), and blocks already charged at their actual count are unchanged. `CM_MAX = 54,190,068` was derived with the larger weights and remains a valid per-call cap (Lemma CM), so `L_C` and the Bernstein term are kept. *`Y9_DUAL_FULL` and `Y9_PARTIAL`, 127:* their shared Y9 path formed `D1.d1` as `(x12 XOR M32_P) + B_K` (2 ops); with the machine's `SUB` (Section 7) and the guarded constant `B_K = bcast7((X11 - S11) mod 2^32) + 2^33` in every lane it is `B_K - x12` (1 op): every lane of `x12` is below `2 * 2^32` (Section 7.2) and of `B_K` at least `2^33`, so no borrow crosses a lane, each lane's low 32 bits are `D1.d1`, and the lane stays below `3 * 2^32`, the bound of Section 7.2 (`frontline.py` checks lane by lane); the largest Y9 flush (`Y9_PARTIAL`, 128) becomes 127.

**(b) Measurement** (participant, untrusted; protocol SHA-256 `a66426e7b7a019e816e8ca5240c280016d3877ca42f99f2c322335b0ee975f07`, fixed before the run; source SHA-256 `caebd3ab0818d397901e44e8050d4e351d0106d450ac5ad5cf50ce78ffb65c2f`, the declared `frontline.py` of `05716c77` with the weights and Y9 change of (a), differing from the declared file of this package only in the six budget lines and the certificate exponent that the measurement feeds): `2^23 = 8,388,608` samples, sample `k` the organizer-format trial `walk(b"TC-main-v1-" + k, k)` of one fresh context with its 16-cluster sample (`1,024` outer steps); `0` halts and no mismatch other than `0` planted-root diagnostics that found no root to plant within their search on every-8th trials (the solver recovered every root planted; the protocol fixed this classification before the run); largest per-sample debit `241,870`. Each bound is mean + 4.75 SE over the independent samples (one-sided normal, about `1 - 10^-6`):

| Quantity | Sum over samples | Mean | SE | Mean + 4.75 SE |
| :--- | ---: | ---: | ---: | ---: |
| solver debit U_step per outer step | 7,566,232,679 | 0.8808254123 | 0.0010371174 | 0.8857517202 |
| E_lanes per outer step | 246,759,956 | 0.0287266397 | 0.0000079716 | 0.0287645048 |
| E14_lanes per outer step | 79,280,156 | 0.0092294249 | 0.0000027192 | 0.0092423412 |
| passes per outer step | 3,372,974 | 0.0003926659 | 0.0000002429 | 0.0003938194 |
| opened_64 per 64-cluster | 17,555,965 | 0.1308021322 | 0.0000212972 | 0.1309032938 |
| opened_32 per 32-half | 17,556,912 | 0.0654045939 | 0.0000178581 | 0.0654894197 |

These replace the multipliers of `H4'` (`opened_64`, `opened_32`, `E_lanes`, `E14_lanes`, `passes`; `M1_lanes` keeps its `1.022` bound, which the organizer trial does not observe) and `u_U_claim`: each budget is `ceil(count * bound) + cap * s_hoeff` with the bound as a rational `numerator / 10^12` rounded up (`frontline.py`: `TA_R64, TA_R32, TA_RE, TA_RE14, TA_RP, TA_UU`), and `m_C = ceil(TA_UU * RUN_STEPS / 10^12)`. The statements of `H4'` and `H5_exec` are otherwise unchanged; the rates agree with the preregistered runs of Section 9.2 within their clustered errors.


**Ledger.** `O64 = 6,363,976,789,609,389`, `O32 = 6,367,681,042,614,105`, `STRAD = 190,648,566,640,995`, `E = 89,499,896,701,389,843`, `E14 = 28,758,638,923,405,366`, `M1 = 1,668,570,277,805,816`, `PASS = 1,227,349,065,396,753`, `Y9_FL = 12,837,644,049,295,616`, `E15_FL = 933,406,817,745,938`; `WB = 5,026,445,787,817,977,479`, `W_CTX = 27,953,491`; `m_C = 2,755,927,812,570,992,285`, `t_bern = 28,081,437,493,703,837`, `CREDIT = 2,784,009,250,118,886,190`; fixed context work `(RUN_CONTEXTS + 1) * 25,157`; `S_ONCE`, `S_PREP`, `S_OUT` unchanged. **`N_TOTAL = 8,407,770,144,324,471,192`**; `430^100000 * 2^5411823 <= N_TOTAL^100000 < 430^100000 * 2^5411824` (checked in `frontline.py --selftest`): **`time_log2 = 54.11824`** (`05716c77`: `54.17812`). Memory (`19.98869`), preprocessing (`36`), advice (`6` log2 bytes, 64 bytes) and success probability (`>= 0.39`, the same tails) are unchanged; projected scalar `54.11824`.

## 11. Amendment TD: Exit-Path Solver Charges, a Deferred Guard Setup, Split Y9 Dual-Flush Charges, and a Direct Measurement of `u_U`

This amendment, by the same solver as Amendment TC (Section 10), builds on submission `357be0da` (TC, `54.11824`). It changes no test, filter, table, register assignment, search order, success analysis or memory claim of Sections 1 to 10. It changes three things, all on the cost side. (a) Solver blocks with a short exit path are charged that path's executed length rather than the full block. (b) The guard-register setup moves out of `U_PASS_KEY` into a block that runs only when the solver reaches the family phase. (c) The two halves of a full dual Y9 flush are charged their own audited counts. Because the solver charges changed, `u_U` (the `H5_exec` bound) was measured again directly, under a protocol fixed before the run. The `H4'` rates of Section 10 are kept. They describe the walk, which this amendment does not change. The numbers in Sections 1.1, 8.2, 8.4 and 10 that depend on (a) to (c) are superseded by those given below.

### 11.1 (a) Exit-path charges in the solver (refund instruction on the short path)

Lemma ME's metering (Section 6.3) is unchanged in form. Every solver block still begins with `SUB CREDIT, CREDIT, U_block`, with `U_block` the block's full audited count (Section 10's actual values), and the preflight `CMP CREDIT, CM_MAX` is unchanged. The change is on the short exit path of five blocks. Their exit branch (`BRZ`) no longer jumps straight to its continuation. It jumps to a two-instruction stub, `ADD CREDIT, CREDIT, R; BR continuation`. The stub executes only on that path and returns the `R` units that the path did not execute. Net charge on the short path = `U_block - R`, and the stub's own two instructions are counted in that net charge. Each refund follows from the block's own audited breakdown in Section 7.3:

| Block (Section 7.3 breakdown) | Full charge | Short exit path (ops actually executed) | Ops on short path incl. stub | Refund `R` | Net charge on short path |
| :--- | ---: | :--- | ---: | ---: | ---: |
| `U_LO_POP` (empty stack) | 18 | `SUB CREDIT` (1) + `BRZ sp` (1) | 2 + 2 = 4 | 14 | 4 |
| `U_HI_POP` (empty stack) | 19 | `SUB CREDIT` (1) + `BRZ sp` (1) | 2 + 2 = 4 | 15 | 4 |
| `U_LO2_STEP` (no child: `cnt == 0`) | 28 | `SUB` (1) + `idx` (7) + `LD TJ12_2` (6) + `cnt`, `BRZ` (2) | 16 + 2 = 18 | 10 | 18 |
| `U_LO3_STEP` (dead: `ok == 0`) | 20 | `SUB` (1) + `idx` (1) + `LD TJ12_3` (6) + `ok`, `BRZ` (2) | 10 + 2 = 12 | 8 | 12 |
| `U_HI_STEP`, `20 <= i <= 30` (dead: `ok == 0`) | 61 | `SUB` (1) + `r_KEY_HI` extract + `TJ1/TJ2/TJ3` + `ok` test (41); the `apply_hv1 & CMP 28/31` tail (19) is skipped | 42 + 2 = 44 | 17 | 44 |

In addition, the two static HI-step sub-blocks that Section 7.3 already audits separately are charged their own counts, with no refund. `sub:i=19` is 36 and `sub:i=31` is 38, against 61. Each has its own `SUB CREDIT` immediate, so no instruction is added. A dead step at `i = 19` or `i = 31` is charged its full sub-block count, which covers every path through it.

Every pop that ends a DFS (the shared `d = 0..3` stack, each family/`beta` `STK_LO` loop, and each `STK_HI` run) takes the empty-stack path exactly once. Every dead LO/HI node takes its block's short path once. Before this amendment, all of these were charged as full blocks.

Correctness of the metering. (1) The net debit of every executed path is at least the instructions it executes, since each row above includes the stub. (2) The debit of a pass before any refund is at most the pre-amendment debit, which Lemma CM caps at `CM_MAX`. So the preflight `CREDIT >= CM_MAX` still rules out underflow at every point in the pass: refunds only add credit. (3) Each refund stub is two static instructions per exit site. There are at most 9 `U_LO2_STEP` sites (8 static depth labels plus the shared prefix), 1 `U_LO3_STEP` site, 1 generic HI-step site and at most 4 + 2 pop sites. That is at most `2 * 17 = 34` added scalar instructions (`1,088 B`), well inside the `52,768 B` code margin of Section 7.4. `M_PEAK` is unchanged.

### 11.2 (b) Deferred guard-register setup (`U_PASS_KEY` 128 -> 73, new `U_FAM_KEY` 56)

Section 7.3's `U_PASS_KEY = 128` is `CREDIT-=` (1) + `Ep, E_r, Ep_r, yq_w, ee_w` (12) + six 8-lane SWAR guard registers (50) + the 5-stage `r_QEEY` scatter (60) + `r_PK4` (5). The shared `d = 0..3` prefix (Section 6.1) reads only `r_QEEY`, `ee_w` and the state. The six guard registers serve only `U_G9_SWAR`, `U_G15_SWAR` and `U_G28`, and `r_PK4` serves only `U_LO3_STEP` at `d = 4`. All of these are in the family phase, which runs only if the prefix leaves a depth-4 state in `D4_STATES` (Section 6.1, step 1). The 55 ops are therefore moved into a new block `U_FAM_KEY = 1 + 50 + 5 = 56`. It executes once per pass, after the prefix and only when `D4_STATES` is non-empty. `U_PASS_KEY` becomes `1 + 12 + 60 = 73`. The inputs it reads (`e1, c2c1, c2b1, y1w, y12, Q, E_r, Ep_r, yq_w`) are pass inputs that stay live throughout the solver (Section 7.1). The seven destination registers are the ones Section 7.1 already reserves, so the peak register count is unchanged. A pass that reaches the family phase pays `73 + 56 = 129`, one more than before. Lemma CM's cap still holds, because its formula charged `U_FAM_SETUP = 14` twice per pass while the actual charge is now 10 twice (Section 10), which leaves 8 units of slack. In the measured sample (11.4), the prefix ended the pass in 33.4% of passes, and those passes now skip 55 ops.

### 11.3 (c) Y9 dual-flush halves charged separately (deterministic, Lemma FB')

Section 7.3 audits the full dual flush `Y9_DUAL_FULL` as two halves. The `buf0` half executes 121 and the `buf1` half 127. After Section 10's one-op `SUB` in the shared Y9 path, these are 120 and 126. `Y9_PARTIAL` is 127. Section 10 charged every flush 127. This amendment sets the two `W +=` immediates of `Y9_DUAL_FULL` to 120 and 126 and leaves `Y9_PARTIAL` at 127. No instruction is added.

**Lemma FB' (deterministic).** In a context `C` let `D` be the number of full dual flushes (each one `buf0` half and one `buf1` half) and `P` the number of `Y9_PARTIAL` executions. Lemma FB gives `2D + P <= floor(E_ctx/7) + 2 + 3 * 1[strad(C)]`. `Y9_PARTIAL` runs only at context end (at most 2: `buf0`, `buf1`), on entering the straddling slice (at most 2), on exiting it (at most 1), and for each full 7-lane batch of straddling singles (`floor(S/7)`). So `P <= floor(S/7) + 2 + 3 * 1[strad(C)]`. A straddling slice has at most 128 clusters of 64 members, so `S <= 64 * strad_64(C)`. The Y9 work of `C` is `246 D + 127 P = 123 (2D + P) + 4P`, which is at most `123 (floor(E_ctx/7) + 2 + 3 * 1[strad]) + 4 (floor(64 * strad_64(C) / 7) + 2 + 3 * 1[strad])`. Summing over contexts on the same Hoeffding event as Section 8.3 (`sum strad_64 <= STRAD_BUDGET`), the Y9 term of `WB` becomes `123 * Y9_FL_BUDGET + 4 * Y9P_BUDGET`, with `Y9P_BUDGET = floor(64 * STRAD_BUDGET / 7) + 2 * RUN_CONTEXTS + 3 * ceil(STRAD_BUDGET / 128)`. Previously it was `127 * Y9_FL_BUDGET`. `W_CTX` keeps 127 per flush, which is a valid single-context cap. No heuristic is involved, and `frontline.py` charges the walk exactly this way (`U_Y9_B0 = 120`, `U_Y9_B1 = 126` on full dual flushes, `127` otherwise).

### 11.4 Direct measurement of `u_U` under the TD charges

Participant measurement, untrusted. Protocol `TD-main-v2` (SHA-256 `c5277e49df12e5085ede1045ae2d5e9a315b7aa3c6534c6c1cca1b145194915f`) was fixed before the run. The measured program is SHA-256 `3927dadad09b03f578e401232c660b2e412dc05b09481cac282bfa1b8c499ae0`. It is this package's `frontline.py` with the TD charges of 11.1 to 11.3. It differs from the declared file only in the `TA_UU` constant and the certificate exponent `k_t`, which the measurement feeds.

Sample `k`, for `k = 0 .. 2^21 - 1`, is the organizer-format trial `walk(b"TD-main-v2-" + str(k), k)`: one fresh context with its 16-cluster, 1,024-outer-step sample. The run had `0` halts and `0` mismatches, and the largest per-sample debit was `172,540`. Each bound is mean + 4.75 SE over the independent samples (one-sided normal, about `1 - 10^-6`), as in Section 10.

| Quantity (per outer step unless noted) | Sum over `2^21` samples | Mean | SE | Mean + 4.75 SE |
| :--- | ---: | ---: | ---: | ---: |
| **solver debit `U_step` (TD charges)** | **1,721,718,108** | **0.8017374706** | **0.0018791655** | **0.8106635067** |
| E_lanes | 61,640,720 | 0.0287036970 | 0.0000159386 | 0.0287794055 |
| E14_lanes | 19,803,411 | 0.0092216819 | 0.0000054360 | 0.0092475027 |
| passes | 839,724 | 0.0003910270 | 0.0000004841 | 0.0003933266 |
| opened_64 per 64-cluster | 4,386,739 | 0.1307350099 | 0.0000425941 | 0.1309373317 |
| opened_32 per 32-half | 4,385,204 | 0.0653446317 | 0.0000357072 | 0.0655142408 |
| strad_64 per cluster (Lemma STRAD bound `257/65536 = 0.0039215`) | 131,589 | 0.0039216578 | 0.0000104662 | — |

Only the first row enters the claim: `u_U = TA_UU / 10^12 = 810,663,506,726 / 10^12`. The walk rates repeat Section 10's measurement on fresh seeds and agree with it within its errors. Section 10's `H4'` bounds (`TA_R64 .. TA_RP`) are kept unchanged.

For comparison, Section 10's own sample measured a solver mean of `0.8808` under its charges, so TD lowers `E[U_step]` by about 9%. A per-block decomposition on a 300-trial pilot (133 passes) was consistent with the rows of 11.1: per pass, `2.23` empty LO pops, `1.02` empty HI pops, `3.44` dead LO2 steps, `2.81` dead LO3 steps, `3.10` dead HI steps, and `0.96` `i = 19` HI steps. In the v2 run itself the prefix ended the pass in `280,575` of `839,724` passes (33.4%), with `0` disagreements against the independent 15-bit recomputation.

*Verbatim disclosure.* An earlier sealed protocol, `TD-main-v1` (SHA-256 `64f4f39131321b715f0dbd2d950613482c05baa661e0f83de9a09abcb542531a`), used the same program, seeds of the form `"TD-main-v1-" + str(k)` and `2^23` planned samples. It was stopped at `524,288` samples when we decided to also record the per-pass prefix statistics, and to use `2^21` samples (8 workers, about 1 hour). Its partial result is solver mean `0.8070411` ± `0.0037604` (bound `0.8249029`), with `0` halts and `0` mismatches, consistent with v2. A first launch of v1, with a weight table lacking the `i = 19/31` sub-block charges, was stopped after about 2 minutes, before any checkpoint, when those charges were added. No samples from it exist.

`H5_exec` is restated with `u_U = 0.810663506726`. Its statement is otherwise unchanged (Section 9.1 and Section 10): the TD charges are an upper bound on every executed path, and `U_step <= CM_MAX`.

### 11.5 Ledger and certificates

With `TA_UU = 810,663,506,726` and the Y9 term of 11.3, and all other formulas and constants of Sections 8 and 10 unchanged:

- `RUN_CONTEXTS = 23,738,097,372,495` and `RUN_STEPS = 3,111,399,898,807,664,640`, as before.
- Walk budgets as in Section 10: `O64 = 6,363,976,789,609,389`, `O32 = 6,367,681,042,614,105`, `E15_FL = 933,406,817,745,938`, `STRAD = 190,648,566,640,995`, `E = 89,499,896,701,389,843`, `Y9_FL = 12,837,644,049,295,616`, `E14 = 28,758,638,923,405,366`, `M1 = 1,668,570,277,805,816`, `PASS = 1,227,349,065,396,753`. New: `Y9P = 1,795,017,129,814,736`.
- `WB = 5,026,445,787,817,977,479 -> 4,982,275,280,140,053,959`. The Y9 term drops from `127 * Y9_FL` to `123 * Y9_FL + 4 * Y9P`, a saving of `0.01420` units per outer step. `W_CTX = 27,953,491` is unchanged.
- `m_C = ceil(TA_UU * RUN_STEPS / 10^12) = 2,522,298,352,794,342,964`.
- `t_bern = 26,869,110,282,625,132`, with the same `L_C = 2^17 * CM_MAX` and the same Bernstein form.
- `CREDIT = m_C + t_bern + CM_MAX = 2,549,167,463,131,158,164`, previously `2,784,009,250,118,886,190`.
- Fixed context work `(RUN_CONTEXTS + 1) * 25,157`, and `S_ONCE`, `S_PREP`, `S_OUT`, are unchanged.

**`N_TOTAL = 8,128,757,849,658,819,646`** (2.6126 units per outer step), with `430^100000 * 2^5406954 <= N_TOTAL^100000 < 430^100000 * 2^5406955`, checked in `frontline.py --selftest` (which passes: `ok: true`). So **`time_log2 = 54.06955`**, against TC (`357be0da`) at `54.11824` and Gen-2 (`05716c77`) at `54.17812`.

Memory (`19.98869`: the `<= 1,088 B` of added stub code fits in the Section 7.4 code margin), preprocessing (`36`), advice (`6` log2 bytes, 64 bytes) and success probability (`>= 0.39`, with the same eight tails) are unchanged. The projected scalar score is `54.06955`.

## 12. Amendment TE: The Straddling Slice Is Skipped

This amendment, by the same solver as Amendments TC and TD, builds on our submission `1c8f0357` (Amendment TD, Section 11, `54.06955`). It makes one algorithmic change. In a context whose O(1) straddle detection (Lemma STRAD, Section 5.2) returns a slice `h_strad != -1`, the walk does not visit that slice. Its 128 clusters are neither opened, nor processed by `STRAD_64`, nor flushed. Every other slice is processed exactly as before. Everything else in Sections 1 to 11 is unchanged, including the tests, tables, solver, charges, measured `H4'` rates and `u_U`, memory, advice and preprocessing.

### 12.1 Why

A straddling slice is the only region whose cost per member is far above the average. `STRAD_64` charges 1,822 units per 64-member cluster (about 28.5 units per member), plus the dual-buffer flushes on entry and exit. The average over all outer steps is about 2.6 units per step. Section 10's ledger charged `STRAD_BUDGET * 1,822`, which is `0.1116` units per outer step, about 4.2% of all work. The slice holds at most `8,192` of a context's `2^17` members, and a context straddles with probability at most `257/4096` (Lemma STRAD, unconditional). So the expected number of skipped members per context is at most `8,192 * 257/4096 = 514`, which is `0.392%` of the members.

### 12.2 Accounting (exact)

- **Visited members.** Write `VIS(C)` for the number of members a context `C` visits. Then `E[VIS(C)] >= 2^17 - 514 = 130,558` (Lemma STRAD). The rate accounting in 12.3 uses the more conservative `2^17 - 643`.
- **Work.** The `STRAD_64` term is removed from `WB` and `W_CTX`. With no straddling slice processed, Lemma FB gives `#Y9 <= floor(E_ctx/7) + 2` and `P <= 2` (context end only). So `Y9_FL_BUDGET = floor(E_BUDGET/7) + 2 * RUN_CONTEXTS`, `Y9P_BUDGET = 2 * RUN_CONTEXTS`, and `W_CTX` uses `2^17/7 + 2` flushes.
- **Kept bounds.** `CTX_SETUP` keeps its full charge 613, including the O(1) `h_strad` detection (22) and the now-unused entry/exit stubs, and the 16 rep-batch slices stay fully charged. This is conservative.
- **Why the measured rates stay valid.** Every walk and solver budget is still `RUN_STEPS * rate`, using the bounds measured with the straddling slice included: the `H4'` rates of Section 10 and `u_U` of Section 11. Skipping members removes events and never adds them, because every per-context count (opened, E-lanes, E14, M1, passes, solver debit) is a sum over visited members. So each count in a TE context is at most the same count with the slice processed, and the per-context means, Hoeffding ranges and Bernstein range bound the TE counts as well. The `RUN_STEPS = RUN_CONTEXTS * 2^17` used in the budgets therefore over-counts the visited steps.

### 12.3 Rate premise: `H1'(i)` restated for visited members

`H1'(i)` is kept as stated: a uniform outer step `U` has rate `r := E[N_o(U)] >= FACTOR * 2^-128`. One clause is added.

**`H1'(iii)` (straddling-slice share).** For a uniform context `C`, the expected number of listed good trials among the members of its straddling slice (zero if `h_strad = -1`) is at most `5/4 * 8,192 * Pr[h_strad != -1] * r`. In words, a straddling slice is at most 25% richer in successes than a uniform slice.

Then `E[N_c] = 2^17 r - E[N_skip] >= r * (2^17 - 5/4 * 8,192 * 257/4096) >= r * (2^17 - 643) = 130,429 r`. In `frontline.py` this is `VIS_PER_CTX = 2^17 - 643` and `CTX_RATE_NUM = VIS_PER_CTX * FACTOR`, so `RUN_CONTEXTS = ceil(49594 * 2^128 / (100000 * 130,429 * FACTOR)) = 23,855,123,467,999`, which is `0.4930%` more contexts than before. `H1'(ii)` and the eight tails of Section 8.3 are unchanged. The Hoeffding radius `s_hoeff = 15,445,104` is recomputed for the new `RUN_CONTEXTS`. The `strad_64` tail is now unused but is still counted in the union bound, which is conservative.

Supporting argument. Which slice straddles is the byte equality `y_h == A[8..15]`, between a value that is fixed within a slice and a context constant. For a uniform context, the straddling slice's `y_h` is therefore distributed like `A[8..15]`, which is uniform. Every quantity on which success depends (`omega`, `Y9`, `y`, the E1-side words `y12, y1, w12, c2*`) receives a fresh uniform context word (`L`, `s10`, `s15`, `c0d1`, ...) at the point where `x0` or `y0` enters it. So no mechanism concentrates successes inside the straddling slice. Direct check (participant, untrusted): on `2,365` straddling contexts (seeds `"TE-strad-v1-" + str(k)`, the first contexts that straddle), all `8,192` members of the straddling slice and all `8,192` members of one other slice of the same context (`(h_strad + 1 + k mod 15) mod 16`) were evaluated with the scalar member equations and the exact bit-serial DFAs. That is `19,374,080` members per group.

| Group | Members | E-lanes (`m2 != 0`) | `m1(Y9) != 0` | Passes (`m1 & m2 != 0`) |
| :--- | ---: | ---: | ---: | ---: |
| straddling slice | 19,374,080 | 559,238 | 353,875 | 7,767 |
| other slice, same contexts | 19,374,080 | 558,268 | 353,565 | 7,529 |
| ratio | | 1.0017 | 1.0009 | 1.0316 (paired per-context difference `238 +- 127` SE, `1.9` SE) |

The filter rates of the two groups agree within their errors. The pass ratio is well inside the `5/4` margin of `H1'(iii)`. Unlike Sections 10 and 11, this comparison was not preregistered: script SHA-256 `597d920fadb504521ab0e8087cead2aaeba79f7a6be851f815e6f3a685f09a1b`, all contexts run are reported, and none were excluded. Full-width success itself (a `2^-62` event) is unmeasurable, as Section 9.4 already discloses for `H1'(i)`.

### 12.4 Ledger

- `RUN_CONTEXTS = 23,855,123,467,999` and `RUN_STEPS = RUN_CONTEXTS * 2^17 = 3,126,738,743,197,564,928`. As noted in 12.2, `RUN_STEPS` over-counts the visited steps.
- `WB = 4,650,185,194,571,843,301`. The `STRAD_64` term is gone, and `Y9_FL = 12,896,441,094,908,686`, `Y9P = 47,710,246,935,998`. The other walk budgets are Section 10's rate formulas at the new `RUN_STEPS`: `O64 = 6,395,350,386,881,748`, `O32 = 6,399,072,823,554,251`, `E = 89,941,115,935,808,821`, `E14 = 28,900,410,728,562,563`, `M1 = 1,676,791,153,805,431`, `PASS = 1,233,394,771,460,398`, `E15_FL = 938,008,383,975,749`.
- `W_CTX = 27,719,894`.
- With Section 11's `u_U`: `m_C = 2,534,732,994,176,583,963`, `t_bern = 26,935,014,859,939,168`, `CREDIT = 2,561,668,009,090,713,199`.
- Fixed context work `(RUN_CONTEXTS + 1) * 25,157`, and `S_ONCE`, `S_PREP`, `S_OUT`, are unchanged.

**`N_TOTAL = 7,812,112,335,534,524,554`**, with `430^100000 * 2^5401222 <= N_TOTAL^100000 < 430^100000 * 2^5401223`, checked in `frontline.py --selftest` (`ok: true`). So **`time_log2 = 54.01223`**, against TD at `54.06955` and TC at `54.11824`.

Memory (`19.98869`), preprocessing (`36`), advice (64 bytes) and success probability (`>= 0.39`) are unchanged. The projected scalar score is `54.01223`.

`frontline.py` now skips the straddling slice, still counting it in `strad64` for the diagnostics. Its O(1) and 16-loop straddle detections are still cross-checked on every trial.

## 13. Amendment TF: An Exact 4 KB Shared-Prefix Precheck at `PASS_SHORTCUT` Entry

This amendment, by the same solver as TC, TD and TE, builds on our submission `84992368` (Amendment TE, Section 12, `54.01223`). It adds one exact, lossless test to the pass path. Every other part of Sections 1 to 12 is unchanged: walk, filters, solver, charges, measured rates, success analysis, and the TE straddling-slice skip.

### 13.1 Lemma PF (the shared prefix is decided by 15 bits)

The solver's shared `d = 0..3` prefix (Section 6.1, step 1) reads only `pk[0]`, `pk[2]` and the initial state `st = a20 << 1`. Here `pk[d]` packs bits `d` and `d+1` of `Q`, `E_r = ROR(E, 20)`, `Ep_r = ROR(Ep, 20)` and `yq_w = y XOR Q`, together with bit `d+2` of `ee_w = E_r XOR Ep_r` (`frontline.py` `_pk`). For `d in {0, 2}` these are:

- `Q[0..3]` and `y[0..3]` (so `yq_w[0..3]` too),
- `E[20..24]`,
- `Ep[20..24]`, where `Ep = E + DY3 mod 2^32`.

`Ep[20..24]` is a function of `E[20..24]`, the constant `DY3`, and the single carry `c20 = ((E mod 2^20) + (DY3 mod 2^20)) >> 20`. Whether the prefix leaves any depth-4 state in `D4_STATES` is therefore a function of the 15-bit key `K = Q[0..3] | y[0..3] << 4 | E[20..24] << 8 | c20 << 13 | a20 << 14`.

If the prefix is empty, the pass terminates with no family run and no root (Section 6.1). So skipping the solver on such a pass is lossless.

`PFX` is the 32,768-bit table of `K -> prefix alive` (8,192 of the 32,768 keys are alive). It is built in Step 0 by running the prefix once per key, at most `2^15 * 200 << 2^30 = S_ONCE` units, and it occupies 128 words = 4,096 B.

Verification:
- `frontline.py` builds `PFX` from the solver's own `tj12_2_eval` and `_pk`.
- On every prefix-dead pass of every trial, it still runs the full solver and records a mismatch if any family or root appears.
- An independent emulation agreed on 300,000 uniform random `(Q, y, E, a20)`.
- Section 11's sealed `TD-main-v2` run recomputed the prefix for every one of its `839,724` real passes: `0` disagreements with the solver's family count.

### 13.2 Machine change and charges

At the entry of `PASS_SHORTCUT`, before any spill, a new 30-op block `PASS_PRE` runs:

| Ops | Instructions |
| ---: | :--- |
| 1 | `W += 30` |
| 1 | `lsh = r_ret & 255` |
| 2 | `Q & 15` from `fl_y9 >> lsh` |
| 3 | `(e1 - Y3) & 15` from `fl_e >> lsh` |
| 3 | `E[20..24]` from `fl_om >> lsh` (`SHR`, `SHR 20`, `AND 31`) |
| 3 | `c20` (`AND 0xFFFFF`, `ADD DY3 & 0xFFFFF`, `SHR 20`) |
| 2 | `a20 = (e2 >> 4) & 1` |
| 8 | 4 shifts + 4 ORs into `K` |
| 3 | `LD PFX[K >> 8]` (shift, base add, load) |
| 3 | bit `K & 255` extracted (`AND`, `SHR`, `AND 1`) |
| 1 | `BRZ dead` |

This totals 30. Omega lanes may exceed `2^32` (Lemma MB), but bits 0..24 of the lane are exact, so no masking is needed.

- **Dead path.** `W += 12`, then the existing 12-op 21-way return dispatch (`r_ret` is still live, since nothing has been spilled). That is `30 + 12 = 42` per dead pass, with no `CREDIT` preflight, no 72-op spill/restore, and no solver.
- **Alive path.** The unchanged `PASS_SHORTCUT` at 141, so `30 + 141 = 171`. We do not claim any reuse of `lsh` or of the lane extractions.

Registers: `PASS_PRE` needs at most 4 temporaries. With TE no `STRAD_64` runs, so the outer phase peaks at 60/64 (Section 7.1), leaving 4 free.

Memory: Phase 1 data grows by 4,096 B, and the 31 added instructions add 992 B of code. That gives `833,536 + 4,096 = 837,632 B` of data plus the `192,000 B` code allowance, `1,029,632 B <= M_PEAK = 1,040,384 B`. `memory_log2_bytes = 19.98869` is unchanged.

### 13.3 Accounting

- **W.** Per pass, `30 + 141 * alive + 12 * (1 - alive)`, so the pass term of `WB` is `42 * PASS_BUDGET + 129 * ALIVE_BUDGET`, replacing `141 * PASS_BUDGET`. `ALIVE_BUDGET = ceil(RUN_STEPS * TA_RA / 10^12) + 2^17 * s_hoeff`. `W_CTX` charges `141 + 30` per outer step.
- **Alive rate.** `TA_RA = 262,180,869`, which is `0.000262180869` alive passes per outer step. This is the `p_alive` row of Section 11's sealed `TD-main-v2` run (the protocol listed `p_alive` among its recorded quantities before the run): mean `0.0002603740` ± `0.0000003804` SE over `2^21` trials, bound = mean + 4.75 SE.
- **`H4'` extension.** `H4'` gains one item: `E[alive passes(C)] <= 2^17 * TA_RA / 10^12`. The rate is measured with the straddling slice included, so it is a valid upper bound under TE, for the same reason as Section 12.2. A further Hoeffding tail of `exp(-20)` brings the union bound to `9 * exp(-20) < 1.86e-8`, and the success probability is still `>= 0.3900018`.
- **Solver (`H5_exec`).** Dead passes no longer call the solver. Their whole TD debit (`U_PASS_KEY` plus the prefix) leaves `U_step`. The same sealed run recorded `su_tf = U_step` restricted to alive passes: mean `0.7893254436` ± `0.0018772823`, so `u_U = TA_UU / 10^12 = 798,242,534,538 / 10^12 = 0.7982425345`. The rate is again measured with the straddling slice included.

### 13.4 Ledger

With `RUN_CONTEXTS = 23,855,123,467,999` and `RUN_STEPS = 3,126,738,743,197,564,928` as in TE:

- `PASS = 1,233,394,771,460,398` and `ALIVE = 821,795,501,498,994`.
- `WB = 4,634,090,731,890,634,125` and `W_CTX = 31,652,054`.
- `m_C = 2,495,895,859,208,184,935`, `t_bern = 26,728,634,155,644,009`, `CREDIT = 2,522,624,493,418,019,012`.

**`N_TOTAL = 7,756,974,357,184,553,351`** (2.4809 units per outer step), with `430^100000 * 2^5400200 <= N_TOTAL^100000 < 430^100000 * 2^5400201`, checked in `frontline.py --selftest` (`ok: true`). So **`time_log2 = 54.00201`**, against TE at `54.01223`, TD at `54.06955` and TC at `54.11824`.

Memory (`19.98869`), preprocessing (`36`), advice (64 bytes) and success probability (`>= 0.39`) are unchanged. The projected scalar score is `54.00201`.

## 14. Amendment TG: One 2^23-Sample Remeasurement Under the Final Walk

This amendment, by the same solver as Amendments TC to TF, builds on submission `1705ad79` (Amendment TF, Section 13, `54.00201`). **No algorithm, charge, table, register assignment, memory figure or success analysis changes.** The only change is in the measured constants of `H4'` and `H5_exec`. Every one of them is replaced by a bound from a single new sealed run of the exact TF program. That program includes the TE straddling-slice skip and the TF prefix precheck, so the rates are now measured on the walk that is actually charged. The nominal `1.022x` `M1_lanes` bound is replaced by a measured rate as well.

### 14.1 Protocol (participant, untrusted)

- **Protocol `TG-main-v1`.** SHA-256 `3c347ad88225645de890640234b9d0f14ce8375a3fb776804ef35b9f94ec3609`, written 2026-12-02 23:54 UTC, before any sample was drawn.
- **Program.** The TF package's `experiments/frontline.py`, unmodified. SHA-256 `7c9d76b6b395647d676341d4a775d529b456371215bf023364ab96ca46c9000f`, identical to the submitted TF file.
- **Samples.** `k = 0 .. 2^23 - 1`. Sample `k` is `walk(b"TG-main-v1-" + str(k), k)`: one fresh context of 1,024 outer steps. The work was split over 8 workers.
- **Recorded per sample.** `solver_units` (TD charges, with prefix-dead passes contributing 0 debit), `e_lanes`, `e14_lanes`, `m1`, `passes`, `alive`, `opened64`, `opened32`, `strad64`, `halted` and `mismatches`.
  - `m1` counts E14 lanes whose `L1_14` lookup is nonzero. It is counted by wrapping `l1_get`, with planted-root diagnostics excluded.
  - `alive` counts passes whose PFX bit is 1.
- **Statistic.**
  - Per outer step, the mean is `sum / (2^23 * 1024)`. For cluster rates the divisors are per-sample 16 (64-clusters) and 32 (32-halves).
  - The SE is the sample standard deviation over `sqrt(2^23)`.
  - The bound is `mean + 4.75 SE`, rounded up to `n / 10^12`.
- **Reporting.** All samples are reported and none are excluded.

### 14.2 Outcome

0 halts and 0 mismatches. The largest per-sample solver debit was 235,237.

| Quantity | Sum | Mean | SE | Bound | Constant |
| --- | ---: | ---: | ---: | ---: | --- |
| solver debit / step | 6,783,303,272 | 0.7896804335 | 0.0009405384 | 0.7941479907 | `TA_UU = 794,147,990,692` (TF: 798,242,534,538) |
| E_lanes / step | 245,747,832 | 0.0286088130 | 0.0000079555 | 0.0286466018 | `TA_RE = 28,646,601,779` (TF: 28,764,504,777) |
| E14_lanes / step | 78,979,097 | 0.0091943770 | 0.0000027143 | 0.0092072697 | `TA_RE14 = 9,207,269,713` (TF: 9,242,341,200) |
| M1_lanes / step | 4,482,995 | 0.0005218893 | 0.0000002877 | 0.0005232557 | `TA_RM1 = 523,255,678` (TF: nominal `1.022x` = 0.00053563) |
| passes / step | 3,356,653 | 0.0003907658 | 0.0000002421 | 0.0003919159 | `TA_RP = 391,915,917` (TF: 393,819,392) |
| alive passes / step | 2,237,579 | 0.0002604885 | 0.0000001902 | 0.0002613920 | `TA_RA = 261,392,026` (TF: 262,180,869) |
| opened_64 / 64-cluster | 17,559,587 | 0.1308291182 | 0.0000213047 | 0.1309303153 | `TA_R64 = 130,930,315,330` (TF: 130,903,293,801) |
| opened_32 / 32-half | 17,552,731 | 0.0653890185 | 0.0000178596 | 0.0654738518 | `TA_R32 = 65,473,851,834` (TF: 65,489,419,728) |
| strad_64 / cluster | 524,070 | 0.0039046258 | 0.0000052225 | 0.0039294325 | not used (Lemma STRAD; TE skips the slice) |

All rows are adopted, including the one that got worse. `TA_R64` rises by 0.02%, because TC's value came from a different sample, and we take the new sealed bound rather than the smaller of the two.

Per-step quantities are normalized by the nominal 1,024 steps per sample, although TE skips about 0.39% of them. The rates therefore have the same meaning as the `RUN_STEPS = RUN_CONTEXTS * 2^17` multiplier they are applied to.

### 14.3 Premises

- **`H4'`** is restated with these eight measured rates (opened_64, opened_32, E_lanes, E14_lanes, M1_lanes, passes, alive) as per-context mean bounds under the TF walk. The per-context ranges used in the Hoeffding terms (`S_HOEFF`) and the union bound are unchanged.
- **`H5_exec`** is restated with `u_U = 0.794147990692`. The Bernstein range `L_C = 2^17 * CM_MAX` is unchanged.
- Neither premise affects worst-case time. If one fails, the run can only halt early.

### 14.4 Ledger

`RUN_CONTEXTS = 23,855,123,467,999` and `RUN_STEPS = 3,126,738,743,197,564,928`, both unchanged.

| Budget | Value |
| --- | ---: |
| `O64` | 6,396,670,531,594,634 |
| `O32` | 6,397,551,675,513,008 |
| `E` | 89,572,464,064,023,076 |
| `E14` | 28,790,751,351,378,113 |
| `M1` | 1,638,108,221,672,198 |
| `PASS` | 1,227,443,102,431,190 |
| `ALIVE` | 819,328,995,528,594 |
| `Y9_FL` | 12,843,776,541,796,437 |
| `WB` | 4,619,051,733,609,397,116 |
| `W_CTX` | 31,652,054 |
| `m_C` | 2,483,093,290,329,175,571 |
| `t_bern` | 26,660,249,809,459,650 |
| `CREDIT` | 2,509,753,540,192,825,289 |

**`N_TOTAL = 7,729,064,405,678,122,619`**, which is 2.4719 units per outer step (TF: 2.4809). This satisfies `430^100000 * 2^5399680 <= N_TOTAL^100000 < 430^100000 * 2^5399681`, checked in `frontline.py --selftest` (`ok: true`). So **`time_log2 = 53.99681`**.

Memory (`19.98869`), preprocessing (`36`), advice (64 bytes) and success probability (`>= 0.39`) are unchanged.

## 15. Amendment TH: A Measured Variance Proxy in the Solver-Credit Bernstein Tail

This amendment, by the same solver as Amendments TC to TG, builds on Amendment TG of Section 14 (`53.99681`; TG and TH are submitted together). **No algorithm, charge, table, rate constant, memory figure or advice changes.** The only change is the variance term of the single Bernstein tail on per-context solver debit (Section 8.3), which sizes the slack `t_bern` inside `CREDIT`.

### 15.1 The old variance bound

Let `D_c` be the solver debit of context `c`. Then `0 <= D_c <= L_C = 2^17 * CM_MAX = 7,102,800,592,896` (Lemma CM). The tail requires `3 t^2 >= 40 * (3V + L_C t)`, which gives `Pr[sum D_c - sum E[D_c] >= t] <= exp(-20)`.

Section 8.3 used the range-only bound `Var(D_c) <= L_C * E[D_c]`, so `V <= L_C * m_C` and `t_bern = ceil(sqrt(40 L_C m_C)) + 14 L_C`.

That bound is very loose. `L_C` is the worst-case debit of 2^17 consecutive maximal solver calls, while a typical context's debit is about `10^5`. In TG the old `t_bern` was `26,660,249,809,459,650`, which is `0.345%` of `N_TOTAL`.

### 15.2 Chunk decomposition (exact)

A context visits the 2048 `(slice, cluster)` pairs `(s, l)`, with `s < 16` and `l < 128`. For `j < 128`, let chunk `j` be the 16 pairs `{(k, (17 j + 7 k) mod 128) : k < 16}`. For fixed `k`, the map `j -> (17 j + 7 k) mod 128` is a bijection, because 17 is odd. So the 128 chunks partition the context, and `D_c = sum_j D_{c,j}`, where `D_{c,j}` is the debit of the passes found in chunk `j`.

Debit is a per-pass quantity. The set of passes is a function of the members, and buffering changes only when a pass is processed, not whether it occurs. So this decomposition is exact.

Chunk `j` of a uniform context is exactly the cluster set that `walk(seed, trial_idx)` visits when `trial_idx = j (mod 128)`: `cluster_coords = (k, (17 trial_idx + 7 k) & 127)`. The `2^23` TG samples of Section 14 are therefore `2^16` samples of each chunk class `j`, each with its own uniform context.

By Minkowski's inequality, with no independence assumption across chunks of one context:

`sd(D_c) <= sum_j sd(D_{c,j}) <= sqrt(128 * sum_j E[D_{c,j}^2]) = 128 * sqrt(mean_j E[D_{c,j}^2])`.

The last mean is the pooled raw second moment `E[X^2]` of the TG per-sample debit `X`, because every class has the same number of samples. Hence `Var(D_c) <= 16,384 * E[X^2]`.

### 15.3 Premise extension and measurement

**`H5_exec` gains clause (b):** `E[X^2] <= TA_X2 = 843,501,912`.

This is 100 times the observed value. The TG run (protocol `TG-main-v1`, SHA-256 `3c347ad8...`; per-worker sums of squares in its checkpoint files) gives `sum X^2 = 70,758,068,800,054` over `2^23` samples. So the observed `E[X^2] = 8,435,019.11`: mean 808.6, variance 7,781,132, largest sample 235,237.

**Disclosure.** The protocol recorded the sums of squares in order to compute the SE. Using the raw second moment here was decided after the run. To absorb the heavy upper tail, we take a 100x factor rather than a 4.75-SE-style margin, because estimating the SE of a second moment would need fourth moments, which were not recorded. The choice is insensitive to this factor:

| Factor on `E[X^2]` | `t_bern` | Score gain (bits) |
| ---: | ---: | ---: |
| 1x | 9.6e13 | 0.00497 |
| 100x | 2.1e14 | 0.00495 |
| 10^4x | 1.2e15 | 0.00476 |

### 15.4 New tail

`V = RUN_CONTEXTS * 16,384 * TA_X2 = 329,676,263,526,452,876,314,017,792`

`t_bern = ceil(sqrt(40 V)) + 14 L_C = 214,274,092,116,649`

This satisfies `3 t^2 >= 40 (3V + L_C t)`, because `t^2 >= 40V + 28 L_C sqrt(40V) + 196 L_C^2`. The tail probability is still `<= exp(-20)`, so the union bound of Section 8.3 and the success probability `>= 0.39` are unchanged.

Like `H5_exec(a)`, clause (b) is supporting only. If it fails, the CREDIT register can only halt early; the worst-case time is unaffected.

### 15.5 Ledger

`m_C = 2,483,093,290,329,175,571` (unchanged), `t_bern = 214,274,092,116,649`, `CREDIT = 2,483,307,564,475,482,288`.

**`N_TOTAL = 7,702,618,429,960,779,618`**, which is 2.4635 units per outer step. It satisfies `430^100000 * 2^5399186 <= N_TOTAL^100000 < 430^100000 * 2^5399187`, checked in `frontline.py --selftest` (`ok: true`). So **`time_log2 = 53.99187`**.
