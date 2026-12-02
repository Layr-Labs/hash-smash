# Low-Memory Super-Gate Collision Attack on 2-Round BLAKE3-256 (`blake3-r2-prefix-v1`)

## 1. Executive Summary and Exact vs. Heuristic Split

This dossier presents a self-contained ordinary 256-bit collision attack on 2-round unkeyed BLAKE3-256 (`blake3-r2-prefix-v1`) in the `collision-frontier-v5` 256-bit word-RAM model (`430` machine units per target compression, `32` bytes per word, `32` bytes per scalar-immediate instruction / `64` bytes per 256-bit-immediate instruction, `64` registers, no `MUL` and no `CALL`/`RET` instruction, success probability `>= 0.39`) under `hashsmash-scalar-tm-v1` (`score = time_log2 + max(0, memory_log2_bytes - 20)`).

### 1.1 Claimed Resource Tuple

| Parameter | Claimed Value | Exact Proven Basis |
| :--- | :--- | :--- |
| `target_profile` | `blake3-r2-prefix-v1` | Full 256-bit unkeyed BLAKE3-256, 2 prefix rounds, standard IV/permutation/feed-forward |
| `attack_class` | `ordinary-collision` | Two distinct complete messages of lengths `1024t + 56` and `1024t + 58` bytes (`1 <= t < 2^32`) |
| `time_log2` | `55.77983` | Worst-case integer bound `N_TOTAL = 26,599,293,947,609,888,910` units / `430` (`log2(T) = 55.7798289...`) |
| `memory_log2_bytes` | `19.98869` | Word-RAM peak across Phases 0, 1, 2 `<= M_PEAK = 1,040,384 B` (`1,016.0 KiB < 1 MiB` -> zero memory penalty) |
| `preprocessing_log2` | `36` | Conservative `S_PREP = 2^44` units (`2^35.2518` compressions, included in `time_log2`) |
| `nonuniform_advice_log2_bytes` | `6` | Exact 60-byte fixed advice record (`60 <= 64 = 2^6` bytes) |
| `success_probability` | `0.39` | `>= 1 - exp(-0.49594) - 0.001 - 8*exp(-20) = 0.3900018... > 0.39` under `H1'`, `H4'`, `H5_exec` |

### 1.2 Strict Separation of Exact Theorems vs. Heuristic Premises

1. **Exact, unconditional results (zero heuristics):**
   - **Message-pair & Merkle-tree equivalence (Section 3):** Every trial with `t != 0` and `R = 0` produces two distinct complete messages of lengths `1024t + 56` and `1024t + 58` bytes with identical full 256-bit 2-round BLAKE3 digests (`Theorem C`, `Lemma IP`, `Lemma Q`). Regardless of `R`, every trial achieves an exact 128-bit half-collision on chaining-value words `{0, 2, 5, 7}` (`Fact P` and `K2` invariance). All `co_ctx`, `scalar_member`, and `build_messages_ct` equations are stated in full in Section 3.3.
   - **Coupled 7-word model count (Section 4):** Exact arbitrary-precision integer dynamic programming (`count.py`) proves `r_S = 7,650,410,496 = 7,296 * 2^20` on model denominator `2^81` across the 4 outcomes in `S`, giving conditional model rate `p = 15,668,040,695,808 * 2^-128` (`2^-84.167110`).
   - **Lossless triple-lock super-gate & unconditional straddle/flush bounds (Section 5):** `Lemma STRAD` proves unconditionally (using the bijective upper-16-bit slice `u_H` of uniform outer word `d2a1`) that at most one `HI_OUTER` slice straddles per context and `E[strad_clusters(C)] <= 257/32 = 8.03125`. `Lemmas F, B5, A20, C17, T23` prove that `G15` (4 KiB), `R2_17` (32 KiB), zero-load 10-op packed `B5`, `e1[23]` twin pairing, `L2_17` (3 KiB, encoding both `m2` and unique `a20`), `R1_14` (4 KiB), and `L1_14` (48 KiB) lose zero counted successes while fitting all Phase 1 search data in `3,392` words (`108,544 B = 106.0 KiB`). `Lemma FB` deterministically bounds 7-lane staging buffer flushes (`#Y9_BATCH_7(C) <= floor(E_ctx/7) + 2`, `#TWIN_FLUSH(C) <= floor(E_ctx/14) + 1`), eliminating any fill-count heuristic (`H_G_cluster`).
   - **Lossless family-shared `TJ1/TJ2/TJ3` solver, worst-case cap, and deterministic metering (Section 6):** `Lemmas G9, G15` prove zero false negatives for the depth-9 and depth-15 `Q*` guards; `Lemma CM` proves the exact free-bit set `F` (`|F| = 14`) from the intersection of `(J1)` (`i == 31 or gam_i == 0`) and `(J2)` (`i == 11 or SIGMAS_{(i+20)%32} == EPS_{(i+20)%32}`), giving worst-case single-pass cap `CM_MAX = 27,101,520`; `Lemma ME` proves exact register-metered debit equality `V == U <= CM_MAX`.
   - **Deterministic worst-case time & memory bounds (Sections 7-8):** Every one of the 24 machine blocks is explicitly audited instruction-by-instruction (`actual <= charged`) under a conflict-free `<= 64`-register liveness map (`<= 60/64` in `OPEN_32 -> TWIN_FLUSH -> Y9_BATCH_7`, `<= 64/64` in lane loop and solver). Hard halts on `W > WB`, `CREDIT < CM_MAX`, and `ctx == RUN_CONTEXTS` guarantee every run terminates within `N_TOTAL = 26,599,293,947,609,888,910` machine units (`time_log2 = 55.77983`) and `M_PEAK = 1,040,384 B` (`memory_log2_bytes = 19.98869`), unconditionally and independently of every heuristic premise.
2. **Explicit heuristic premises (Section 9 — only three remain):**
   - **`H1'` (score-critical):** Real counter-instance rate `E[N_o(U)] >= (2^21 - 1) * FACTOR * 2^-128` (`FACTOR = floor(97/100 * COND_NUM) = 15,197,999,474,933`) and bounded cross-context clustering (`Pr[N_run = 0] <= exp(-0.49594) + 0.001`, implied by `rho_c <= 0.0065` via Bonferroni's inequality).
   - **`H4'` (supporting):** Upper bounds on the six filter/gate per-context means (`opened_64`: `1.011x`; `opened_32`, `E_lanes`, `E14_lanes`, `M1_lanes`: `1.022x`; `passes`: `1.021x` exact uniform nominal), each set by pre-specified decision rule `>= 6.04` **per-context clustered standard errors** above BOTH PRNG arms and `>= 8.57` pooled clustered SE above the pooled mean of `PREREG_32_V3` (`2^33` outer steps). Affects only W-halt probability, never worst-case time.
   - **`H5_exec` (supporting):** Upper bound `E[U_step] <= u_U_claim = 2.3200` metered solver units per outer step (`+6.53` clustered SE above Arm 0, `+6.69` above Arm 1, and `+9.35` pooled clustered SE above `PREREG_32_V3`'s `2.265967 ± 0.005780`). Affects only credit-halt probability, never worst-case time.
3. **Algorithmic lineage:** Builds on the counter-construction, `Fact P` half-collision, `K2` invariance, outer-filter, and context-walk framework of Jbenisek and hecmas, contributing: (a) a brand-new `L = 2` (`56` vs `58` B, full 32-bit `W13`) advice record `CandB_top4` with `113.12x` higher model density (`r_S = 7,650,410,496` vs `67,633,152`), (b) a standalone `< 1 MiB` zero-`malloc` CDCL + DP constructor (`build_advice_v2.c`), (c) the `106.0 KiB` triple-lock algebraic super-gate (`G15 + R2_17 + B5 + T23 + A20 + FB`), and (d) the audited family-shared `TJ1/TJ2/TJ3` iterative solver with `G9`/`G15` guards and 16-bit SWAR key scatter. No full 32-bit 2-round collision is exhibited.

---

## 2. Complete 60-Byte Advice Record and `< 1 MiB` Phase 0 Word-RAM Accounting

### 2.1 Exact 60-Byte Advice Record (`CandB_top4`)

All words are 32-bit unsigned hex integers unless noted (`54` payload bytes padded to `60 <= 64 = 2^6` bytes -> `nonuniform_advice_log2_bytes = 6`):

| Field | Size (bytes) | Exact Hex / Value | Role |
| :--- | :---: | :--- | :--- |
| `(n1, n2)` | 2 | `(56, 58)` (`L = 2`) | Last-chunk block byte lengths (`w14 = w15 = 0`, all 32 bits of `W13` free) |
| `X3, X7, X11, X15` | 16 | `ea76a837`, `158957c8`, `e0000040`, `ffb0f9f9` | Column-3 inputs to Round-1 `G3` (`Fact P`) |
| `W4, W13` | 8 | `00000000`, `83fa7ff8` | Pinned message words (`W4' = 00000002`, `DELTA5 = W4 - W4' = fffffffe = -2`) |
| `ETA` | 4 | `7e297112` | E3 mask (`M_e = ROL(ETA, 16) = 71127e29`, `q_e = 31027801`, `k_eta = 15`, `\|class(ETA)\| = 2^17`) |
| `BETA` | 4 | `0a3141f0` | E1 mask (`B_c = ROL(BETA, 12) = 141f00a3`, `q_c = 101600a1`, `k_beta = 11`, `\|Q*\| = 2^21`) |
| `EPS` | 4 | `263951ae` | Joint output difference (`MU = ROR(ETA ^ EPS, 8) = bc581020`) |
| `TAUS[0..3]` | 16 | `1e314112`, `1e314312`, `1a314112`, `1a314312` | Four listed E1 outcomes `S` |
| Padding | 6 | `00 00 00 00 00 00` | Pad to 60 bytes (`<= 64 = 2^6` bytes) |

Derived exact constants (computed in Step 0):
- `Y3 = f879b8ec`, `Y3' = 07874713`, `DY3 = (Y3' - Y3) mod 2^32 = 0f0d8e27`; `Y11 = 8a048047`, `Y11' = 7df77fa8`, `DY11 = (Y11' - Y11) mod 2^32 = f3f2ff61`; `Y7 == Y7'`, `Y15 == Y15'`.
- For `j in {0, 1, 2, 3}`, `SIGMAS[j] = TAUS[j] ^ ROR(TAUS[j], 1)` and `THETAS[j] = ROL(SIGMAS[j], 12)`:
  - `j = 0` (`F0`): `tau = 1e314112`, `sigma = 1129e19b`, `theta = 9e19b112`
  - `j = 1` (`F0`): `tau = 1e314312`, `sigma = 1129e29b`, `theta = 9e29b112`
  - `j = 2` (`F1`): `tau = 1a314112`, `sigma = 1729e19b`, `theta = 9e19b172`
  - `j = 3` (`F1`): `tau = 1a314312`, `sigma = 1729e29b`, `theta = 9e29b172`
- Family symmetry: `THETAS[2f] ^ THETAS[2f+1] = 0x00300000` (bits 20, 21) and `SIGMAS[2f] ^ SIGMAS[2f+1] = 0x00000300` (bits 8, 9 -> `ROR20` bits 20, 21), so depths `i = 0..18` are identical within each family `F0 = {0, 1}` and `F1 = {2, 3}`.

### 2.2 Constructive `< 1 MiB` Phase 0 Word-RAM Provenance and Preprocessing Accounting

The exact 60-byte advice record is deterministically reproduced from scratch by a standalone, zero-`malloc` C constructor `build_advice_v2.c` (SHA-256 `08fa2f2d3f828f3b4c703609ef91dac0c8fbd6935ceb26c834776ff121001bac`, 929 lines). Its three sequential stages share one static union `POOL` (`SatMem` for Stages 1–2, reused by `CountMem` in Stage 3):
1. **Stage 1 (`SatMem`):** Compact CDCL SAT sweep across 8 fixed `(L, dsign, force_aligned, seed)` configs (`L in {2, 4, 8}`, `<= 350,000` conflicts/config, `<= 3,456` vars, `<= 17,408` original + `4,096` learnt clauses, `<= 125,000` arena literals, `<= 43,008` watch nodes). Config 3 (`L = 2, dsign = +1, seed = 104`) discovers the exact `Fact P` pin (`18,417,889,124` cumulative ops across all 8 configs).
2. **Stage 2 (`SatMem`):** Fixed-`Fact P` exact signed-difference CDCL optimizer enumerating 5 `(ETA, BETA)` pairs (`18,912,488,442` cumulative ops).
3. **Stage 3 (`CountMem`, reusing `POOL`):** Zero-`malloc` exact 128-bit multi-outcome DP counter evaluating all 5 pairs across all admissible `(tau, eps)` outcomes and selecting `pair[3]` (`CandB_top4`, `r_S = 7,650,410,496`, `r_all = 9,022,177,936`), totaling **`50,788,001,946` counted primitive ops (`2^35.5638`)**.

**Explicit `collision-frontier-v5` 256-Bit Word-RAM Memory Accounting for Phase 0** (100% power-of-2 bitfield packing — zero non-power-of-2 div/mod, zero reliance on native Mach-O `size`):
Observed exact `build_advice_v2.c` peaks across all 8 Stage-1 + Stage-2 runs are `vars = 3,332 <= 3,456`, `cls = 20,554 <= 21,504`, `arena = 125,000 < 2^17`, `watch = 41,108 <= 43,008`, and `max_len = 219 < 2^8`, so every `Clause` fits losslessly in 32 bits (8/word) and raw 32-bit IEEE-754 `float act` (8/word, non-negative float `>` = 1 unsigned integer `CMP`, ~35-op soft-float `bump_var`) preserves the bit-for-bit identical CDCL trajectory:

| Phase 0 Word-RAM Component | 100% Power-of-2 Bit-Packed Layout in 256-Bit Words | Words | Bytes |
| :--- | :--- | ---: | ---: |
| `cls[21,504]` (`SatMem`) | `32` bits/clause (`off:17, len:8, lbd:5, flags:2`; peak `len = 219 < 256`), 8/word | `2,688` | `86,016` |
| `arena[125,000]` (`SatMem`) | `uint16_t` literals, 16 literals/word | `7,813` | `250,016` |
| `watch_pool[43,008]` (`SatMem`) | `32` bits/node (`cls:15, next:16`), 8 nodes/word | `5,376` | `172,032` |
| `watch_head[6,912]` (`SatMem`) | `uint16_t` (`2 * 3,456`), 16 entries/word | `432` | `13,824` |
| `var_flags[3,456]` (`SatMem`) | `val:2, phase:1, pref0:1, seen:1` padded to `8` bits/var, 32 vars/word | `108` | `3,456` |
| 9 × 16-bit var arrays (`[3,456]`) | `level, reason, trail, trail_lim, heap, heap_pos, seen_list, learnt, level_mark` (`9 * 216`) | `1,944` | `62,208` |
| `act[3,456]` + 17 scalars (`SatMem`) | `32`-bit IEEE-754 bit pattern (8/word: `432`w) + `17` scalar headers (`17`w) | `449` | `14,368` |
| *Subtotal `SatMem` `POOL`* | *(Stage 3 `CountMem` reuses `POOL` with 100% power-of-2 layout below: `10,368`w = `331,776 B`)* | *`18,810`* | *`601,920`* |
| Phase 0 word-RAM code | `<= 13,100` scalar-immediate instructions × `32 B/insn` (`2.27x` non-inlined `-Os` ARM64 `5,769` insns; zero 256-bit immediates) | `13,100` | `419,200` |
| Phase 0 call stack & locals | `fp_list[16]` (24w) + `pairs[8]` (3w) + totalizer/DFS stacks + emitted record (`<= 512` words) | `512` | `16,384` |
| **Total Phase 0 Word-RAM Peak** | **Strictly `<= M_PEAK = 1,040,384 B` (`1,016.0 KiB < 1,048,576 B = 1 MiB`)** | **`32,422`** | **`1,037,504`** |

Itemized Stage 3 `CountMem` reusing `POOL` (`10,368` power-of-2 words = `331,776 B << 601,920 B`): `mult_list[4096]` (128b, 2/w: `2,048`w) + `ht[8192]` (16b, 16/w: `512`w) + `d2[8192]` (64b, 4/w: `2,048`w) + `d2_xidx[8192]` (16b, 16/w: `512`w) + `d2_rpf[8192]` (32b, 8/w: `1,024`w) + `d1_pairs[8192]` (64b, 4/w: `2,048`w) + `d3[4096]` (64b, 4/w: `1,024`w) + `Wg[4096]` (64b, 4/w: `1,024`w) + `tau_buf[1024]` (32b, 8/w: `128`w) = `10,368` words. Note on Phase 0 code size: compiling `build_advice_v2.c` with `cc -Os -fno-inline` and `printf` disabled yields `23,076 B = 5,769` ARM64 instructions (`5,996` with `printf`). Factoring packed 8/16/32-bit array reads and writes into six shared dispatch helpers (`< 90` static instructions total instead of inlining bitfield RMW at every access site), `13,100` scalar word-RAM instructions provides a **`2.27x` expansion factor** (`2.33x` before hitting `1 MiB`) for explicit return-tag dispatch (no `CALL`/`RET`), soft-float `bump_var`, and shift-add multiplication (no `MUL`).

**Transparent preprocessing accounting:** Exploratory session scripts prior to `build_advice_v2.c` tested `L in {1, 2, 4, 8}` candidates and filter layouts on a workstation. Because `build_advice_v2.c` deterministically reproduces the exact 60-byte record inside `1,037,504 B < 1 MiB` word-RAM and `5.08e10` ops, we declare the record as fixed nonuniform advice (`nonuniform_advice_log2_bytes = 6`) and conservatively charge **`S_PREP = 2^44 = 17,592,186,044,416` machine units** (`2^35.2518` compressions -> `preprocessing_log2 = 36`, included in `time_log2`), covering both `build_advice_v2.c` (including word-RAM emulation overhead) and all exploratory design scripts by `> 300x`. (Limitation: `build_advice_v2.c` source is external to the submitted candidate package and not executed by the organizer.)

---

## 3. Target Specification, `Fact P`, `K2` Invariance, Step CO/CT, and Theorem C

### 3.1 Target Profile (`blake3-r2-prefix-v1`)

Unkeyed BLAKE3-256 with 2 prefix rounds:
- Standard IV: `IV[0..7] = (6a09e667, bb67ae85, 3c6ef372, a54ff53a, 510e527f, 9b05688c, 1f83d9ab, 5be0cd19)`.
- Compression `F(cv, w[0..15], t, blen, flags)` sets `v[0..7] = cv`, `v[8..11] = IV[0..3]`, `v[12] = t mod 2^32`, `v[13] = floor(t / 2^32)`, `v[14] = blen`, `v[15] = flags`, runs 2 rounds (4 columns `G(0,4,8,12)`, `G(1,5,9,13)`, `G(2,6,10,14)`, `G(3,7,11,15)` then 4 diagonals `G(0,5,10,15)`, `G(1,6,11,12)`, `G(2,7,8,13)`, `G(3,4,9,14)`, permuting `w` once after round 0 by `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`), and outputs `cv_out[i] = v[i] ^ v[i+8]` (`i = 0..7`).
- Quarter-round `G(a, b, c, d, x, y)`: `a+=b+x; d=ROR(d^a,16); c+=d; b=ROR(b^c,12); a+=b+y; d=ROR(d^a,8); c+=d; b=ROR(b^c,7)`.
- A message of `1024t + n` bytes (`1 <= t < 2^32`, `1 <= n <= 64`) has `t` zero chunks of 1,024 bytes followed by one non-root final chunk of 1 block compressed with `cv = IV`, counter `t` (`v12 = t, v13 = 0`), `blen = n`, `flags = 3`.

### 3.2 Message Structure, `K2` Invariance, and `Fact P`

Messages `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B) share `t` identical all-zero 1,024-byte chunks and have single-block final chunks `w` (`blen = 56`) and `w'` (`blen' = 58`) with `w[14] = w[15] = w'[14] = w'[15] = 0` (valid zero padding for both 56 B and 58 B, leaving all 32 bits of `w[13] = W13 = 0x83fa7ff8` unconstrained!), differing only in `w[4] = W4 = 0`, `w'[4] = W4' = 2` and `w'[5] = (w[5] - 2) mod 2^32`.

**Lemma (K2 Invariance).** In Round 0, `w[4]` and `blen` enter only Column 2 (`K2 = G(IV[2], IV[6], IV[2], blen, w[4], w[5])`). Since `K2a = IV[2] + IV[6] + 0 = 0x5bf2cd1d`, `K2a' = 0x5bf2cd1f`, and `(0x5bf2cd1d ^ 56) = 0x5bf2cd25 = (0x5bf2cd1f ^ 58)`, we have `K2d == K2d'`, `K2c == K2c'`, `K2b == K2b'`, and `K2a + K2b + w[5] == (K2a + 2) + K2b + (w[5] - 2) (mod 2^32)`. Hence all 16 words of state `X[0..15]` at the end of Round 0 are identical for `M_A` and `M_B`.

**Lemma (Fact P).** After `PERM`, Round 1's schedule is `(w2, w6, w3, w10, w7, w0, w4, w13, w1, w11, w12, w5, w9, w14, w15, w8)`. Evaluating Round-1 Column 3 `G(X3, X7, X11, X15, w4, W13)` at `w4 = 0` vs `w4' = 2` yields `Y3 = f879b8ec, Y3' = 07874713` (`DY3 = 0f0d8e27`), `Y11 = 8a048047, Y11' = 7df77fa8` (`DY11 = f3f2ff61`), and **`Y7 == Y7'`, `Y15 == Y15'`**. Thus after the column half of Round 1, states `Y` and `Y'` differ ONLY in `Y3` and `Y11`, and in the diagonal half `w5` enters only Diagonal 1 (`E1`). Diagonals 0 and 2 receive zero differences, so **chaining-value words `{0, 2, 5, 7}` (128 bits) agree identically on every trial**.

### 3.3 Explicit Step CO / Step CT Equations, `Lemma Q`, `Lemma IP`, and `Theorem C`

The two active Round-1 diagonals are `E1 = G(Y1, Y6, Y11, Y12, w12, w5)` (vs `Y11', w5 - 2`) and `E3 = G(Y3, Y4, Y9, Y14, 0, w8)` (vs `Y3', w8`). In `E3`, write `e1 = (Y3 + Y4) mod 2^32`, `h1 = ROR(Y14 ^ e1, 16)`, `g = (Y9 + h1) mod 2^32`, `f1 = ROR(Y4 ^ g, 12)`, `E = omega = (e1 + w8) mod 2^32` (so `E' = (E + DY3) mod 2^32`), `a2 = (E + f1) mod 2^32`, `h2 = ROR(h1 ^ a2, 8)`, `c2 = (g + h2) mod 2^32`.

**Complete Step CO & Step CT Equations (all arithmetic mod `2^32`):**
Precompute `K2a = IV[2]+IV[6]+W4`, `K2d = ROR(56^K2a,16)`, `K2c = IV[2]+K2d`, `K2b = ROR(IV[6]^K2c,12)`, `RX15 = ROL(X15,8)`, `RX15_24 = ROL(X15,24)`.
1. **Context (`co_ctx`, 43 member-free lines + 4 derived constants from 7 outer words `ow = (c0d1, d2a1, d2b1, s11, s4, x9, w6)` and `flags`):**
   `x2 = d2a1+d2b1+W13`; `x8 = ROL(X7,7)^d2b1`; `c0c1 = x8+c0d1`; `k3a1 = IV[3]+IV[7]+w6`; `k3d1 = ROR(k3a1^flags,16)`; `k3c1 = IV[3]+k3d1`; `s15 = s11-k3c1`; `s3 = ROL(s15,8)^k3d1`; `k3b1 = ROR(IV[7]^k3c1,12)`; `d3a1 = s3+s4`; `s7 = ROR(k3b1^s11,7)`; `d3b1 = X3-d3a1`; `d2c1 = ROL(d2b1,12)^s7`; `d3c1 = ROL(d3b1,12)^s4`; `x4 = ROR(d3b1^x9,7)`; `x13 = x8-d2c1`; `x14 = x9-d3c1`; `c0b1 = ROR(x4^c0c1,12)`; `d2d1 = ROL(x13,8)^x2`; `d3d1 = ROL(x14,8)^X3`; `s13 = ROL(d2d1,16)^d2a1`; `s9 = d3c1-d3d1`; `k1c1 = s9-s13`; `k1d1 = k1c1-IV[1]`; `k1a1 = ROL(k1d1,16)`; `w2 = k1a1-IV[1]-IV[5]`; `s14 = ROL(d3d1,16)^d3a1`; `k1b1 = ROR(IV[5]^k1c1,12)`; `s10 = K2c+s14`; `s5 = ROR(k1b1^s9,7)`; `s1 = ROL(s13,8)^k1d1`; `w3 = s1-k1a1-k1b1`; `s8 = d2c1-d2d1`; `k0b1 = ROL(s4,7)^s8`; `s2 = ROL(s14,8)^K2d`; `s6 = ROR(K2b^s10,7)`; `k0c1 = ROL(k0b1,12)^IV[4]`; `s12 = s8-k0c1`; `w7 = s3-k3a1-k3b1`; `w12 = d2a1-s2-s7`; `k0d1 = k0c1-IV[0]`; `s0 = ROL(s12,8)^k0d1`; `w5 = s2-K2a-K2b`; plus derived `A = c0b1+w6+x4+w2`, `L = RX15_24^s15`, `S05 = s0+s5`, `RC0D1 = ROL(c0d1,16)`.
2. **Member (`scalar_member`, given `e1 in class(ETA)`):**
   - *Omega half:* `y = e1-Y3`; `u = ROL(y,7)`; `y8 = u^c0b1`; `y12 = y8-c0c1`; `y0 = ROL(y12,8)^c0d1`; `x0 = y0-A`; `omega = (ROL(x0,16)^L)+e1-S05` (equals `e1 + w8` since `d0a1 = ROL(x0^RX15,16)^s15 = ROL(x0,16)^L` and `w8 = d0a1 - S05`).
   - *Y9 half:* `c0a1 = y0-c0b1-w6`; `d0d1 = x0^RX15`; `x12 = c0a1^RC0D1`; `d1c1 = X11-x12`; `d1d1 = d1c1-s11` (`= (~x12) + (X11+1-s11)`); `x1 = ROL(x12,8)^d1d1`; `d1a1 = ROL(d1d1,16)^s12`; `w10 = d1a1-s1-s6`; `d0c1 = s10+d0d1`; `d0b1 = ROR(s5^d0c1,12)`; `x10 = d0c1+X15`; `x5 = ROR(d0b1^x10,7)`; `c1a1 = x1+x5+w3`; `c1d1 = ROR(x13^c1a1,16)`; `c1c1 = x9+c1d1`; `c1b1 = ROR(x5^c1c1,12)`; `y1 = c1a1+c1b1+w10`; `y13 = ROR(c1d1^y1,8)`; `y9 = c1c1+y13`.
   - *Pass half:* `d1b1 = ROR(s6^d1c1,12)`; `x6 = ROR(d1b1^X11,7)`; `c2a1 = x2+x6+w7`; `c2d1 = ROR(x14^c2a1,16)`; `c2c1 = x10+c2d1`; `c2b1 = ROR(x6^c2c1,12)`; `w9 = x0-d0a1-d0b1`; `w11 = x1-d1a1-d1b1`.
3. **Trial (`build_messages_ct`, given `c1 in Q*`):**
   `e1d1 = c1-Y11`; `e1a1 = ROL(e1d1,16)^y12`; `y6 = e1a1-y1-w12`; `y10 = ROL(y6,7)^c2b1`; `y14 = y10-c2c1`; `y2 = ROL(y14,8)^c2d1`; `w0 = y2-c2a1-c2b1`; `k0a1 = IV[0]+IV[4]+w0`; `t = ROL(k0d1,16)^k0a1`; `w1 = s0-k0a1-k0b1`.

**Lemma Q (Exact `class(ETA)` and Cube `Q*`).**
1. `(e1 ^ (e1 + DY3)) == ROL(ETA, 16) = M_e = 0x71127e29` iff `e1 in class(ETA) = {e1 : (e1 & 0x71127e29) == 0x31027801}`, of cardinality `2^(32 - 15) = 2^17 = 131,072`. Every `e1 in class(ETA)` forces `h1 ^ h1' == ETA`.
2. `(c1 ^ (c1 + DY11)) == ROL(BETA, 12) = B_c = 0x141f00a3` iff `c1 in Q* = {c1 : (c1 & 0x141f00a3) == 0x101600a1}`, of cardinality `2^(32 - 11) = 2^21 = 2,097,152`. Every `c1 in Q*` forces `E1.b1 ^ E1'.b1 == BETA`.

**Lemma IP (Invertible Parameterization).** For every `(ow, e1, c1)` with `e1 in class(ETA)` and `c1 in Q*`, the equations above uniquely determine `(w[0..13], t)` whose 2-round compressions at `(t, 56, 3)` and `(t, 58, 3)` realize the exact `Fact P` state `(X3, X7, X11, X15)` and the exact `(Y4 = e1 - Y3, E1.c1 = c1)`.

**Theorem C (Multi-Chunk Collision Equivalence).**
If a trial `(ow, e1, c1)` has `e1 in class(ETA)`, `c1 in Q*`, `t != 0`, `E1` realizing `(BETA, tau_j, EPS)`, and `E3` realizing `(ETA, theta_j, tau_j, EPS)` for one `j in S = {0, 1, 2, 3}`, then:
- **(i) Zero chaining-value residual:** Since `tau_j ^ ROR(tau_j, 1) = sigma_j`, `ROL(sigma_j, 12) = theta_j`, and `ROR(BETA ^ EPS, 7) = ROR(0x2c08105e, 7) = 0xbc581020 = ROR(ETA ^ EPS, 8) = MU`, we have `v1^v1' = tau_j = v9^v9'`, `v3^v3' = EPS = v11^v11'`, `v4^v4' = ROR(sigma_j^tau_j, 7) = ROR(tau_j, 8) = v12^v12'`, and `v6^v6' = ROR(BETA^EPS, 7) = MU = v14^v14'`. Hence `R = (0, 0, 0, 0)` and `CV(M_A, chunk t) == CV(M_B, chunk t)`.
- **(ii) Identical full 256-bit Merkle-tree digest:** Both `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B) have `t + 1` chunks (`t >= 1` identical zero chunks `0..t-1`, plus chunk `t` with identical 256-bit chaining value). Because BLAKE3 parent/root compressions depend only on child chaining values and tree geometry, `blake3-r2(M_A) == blake3-r2(M_B)` while `|M_A| != |M_B|` guarantees `M_A != M_B`.

---

## 4. Exact Coupled 7-Word Model Count (`count.py`)

In the 7-word independent-input model `M` on `class(ETA)` (`2^17 * 2^192 = 2^209` tuples, denominator `2^209 / 2^128 = 2^81`), all intra-diagonal couplings within E1 (`c1`, `d1 = c1 - Y11`, `a2`, `z = ROR(d1 ^ a2, 8)`) and within E3 (`Y4 in class(ETA)`, `h1`, `g = Y9 + h1`, `f1 = ROR(Y4 ^ g, 12)`, `e2 = E + f1`, `h2 = ROR(h1 ^ e2, 8)`) are counted **exact in arbitrary-precision integer arithmetic**.

### 4.1 Exact 4-Outcome Count Table (`S = {j = 0, 1, 2, 3}`)

| `j` | `tau_j` | `sigma_j` | `theta_j` | Exact `L_j` | Exact `N3_j` | Exact `part_j = L_j * N3_j / 2^81` |
| :-: | :---: | :---: | :---: | ---: | ---: | ---: |
| 0 | `1e314112` | `1129e19b` | `9e19b112` | `9,007,199,254,740,992` | `1,008,806,316,530,991,104` | `3,758,096,384` |
| 1 | `1e314312` | `1129e29b` | `9e29b112` | `9,007,199,254,740,992` | `576,460,752,303,423,488` | `2,147,483,648` |
| 2 | `1a314112` | `1729e19b` | `9e19b172` | `18,014,398,509,481,984` | `162,129,586,585,337,856` | `1,207,959,552` |
| 3 | `1a314312` | `1729e29b` | `9e29b172` | `18,014,398,509,481,984` | `72,057,594,037,927,936` | `536,870,912` |
| **Sum** | — | — | — | `54,043,195,528,445,952` (`3*2^54`) | — | **`r_S = 7,650,410,496`** (`7,296 * 2^20`) |

**Lemma S1 (Conditional Model Rate on `Q*`).** Conditioning on `c1 in Q*` (`Pr = 2^-11`) gives:
- `COND_NUM = 2^11 * r_S = 15,668,040,695,808` (`p = COND_NUM * 2^-128 = 2^-84.167110`),
- `FACTOR = floor(97 * COND_NUM / 100) = 15,197,999,474,933` (`q = FACTOR * 2^-128 = 2^-84.211053`),
- Conditional E1 marginal on `S`: `p_E1(S | Q*) = (3 * 2^54) / 2^85 = 3 * 2^-31 = 1.39698386e-9` (validated at 32 bits in `PREREG_E1`).

### 4.2 Verbatim Arbitrary-Precision `count.py`

```python
from collections import defaultdict
M = 0xFFFFFFFF
Y3, DY3, Y11, DY11, DELTA = 0xF879B8EC, 0x0F0D8E27, 0x8A048047, 0xF3F2FF61, (-2) & M
ETA, BETA, EPS = 0x7E297112, 0x0A3141F0, 0x263951AE
TAUS = (0x1E314112, 0x1E314312, 0x1A314112, 0x1A314312)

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

def e1_dp(Bc, qc, tau, need, R8, pd, pc):
    st = [1, 0, 0, 0]
    for i in range(32):
        nt = [0, 0, 0, 0]
        xs = ((qc >> i) & 1,) if ((Bc >> i) & 1) else (0, 1)
        zs = ((pd >> i) & 1,) if ((R8 >> i) & 1) else (0, 1)
        y11i, ti, ni = (Y11 >> i) & 1, (tau >> i) & 1, (need >> i) & 1
        ei, pi = (EPS >> i) & 1, (pc >> i) & 1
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

def L_count(tau):
    Bc, R8 = rol(BETA, 12), ror(tau, 8)
    mult = defaultdict(int)
    for q in submasks(BETA):
        for pa in pats(tau, (sgn(q, BETA) + DELTA) & M):
            mult[pa] += 1
    tot = 0
    for qc in pats(Bc, DY11):
        for pd in submasks(R8):
            rpd = rol(pd, 8)
            for pc in pats(EPS, (DY11 + sgn(pd, R8)) & M):
                for pa, w in mult.items():
                    tot += w * e1_dp(Bc, qc, tau, rpd ^ pa, R8, pd, pc)
    return tot << (32 - BETA.bit_count())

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

def N3_count(tau):
    A, E, T = ETA, EPS, tau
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
for j, tau in enumerate(TAUS):
    L, N3 = L_count(tau), N3_count(tau)
    q, rem = divmod(L * N3, 1 << 81)
    assert rem == 0
    r_S += q
assert r_S == 7_650_410_496
```

---

## 5. Exact Compact Filter DFAs and Triple-Lock Algebraic Super-Gate (`106.0 KiB`)

### 5.1 Necessary Outer-Step Conditions `Auto(1)` and `Auto(2)`

1. **`Auto(1)` on `Y9`:** `m1(Y9) in [0, 15]` has bit `j` set iff there exists `h in Z_{2^32}` with `((Y9 + h) ^ (Y9 + (h ^ ETA))) == THETAS[j]`. Write `gam = ETA ^ THETAS[j]`. For every `j in S`, `gam in {e030c000, e000c000, e030c060, e000c060}` has `(ETA_i, gam_i, gam_{i+1}) = (1, 1, 1)` at both `i = 29` and `i = 30`. At any bit with `(ETA_i, gam_i, gam_{i+1}) = (1, 1, 1)`, `maj(Q_i, h_i, u) ^ maj(Q_i, ~h_i, ~u) = 1[h_i == u]` is completely independent of `Q_i = Y9_i`, so choosing `h_i = u` always satisfies `(J1)` at `i = 29, 30`; bit `31` has no carry out. Therefore **`m1(Y9)` depends ONLY on bits `0..28`** (`29` bits). Minimizing the DFA at bit 14 yields **exactly 3 alive states** (`R1_14`: `5,265 / 16,384 = 0.321350` nonzero) and `N1_NZ = 78,343,200` (`pi_1 = N1_NZ / 2^32 = 0.01824070`).
2. **`Auto(2)` on `omega`:** `m2(omega) in [0, 15]` has bit `j` set iff there exists `f in Z_{2^32}` with `((omega + f) ^ ((omega + DY3) + (f ^ SIGMAS[j]))) == EPS`. Exact DFA minimization proves `m2(omega)` depends **only on bits `0..26`** (`27` bits) and has **exactly 3 alive states** at bit 17 (`R2_17`: `8,608 / 131,072 = 0.065674` nonzero), with `E_COUNT = 123,404,288` (`pi_E = 0.02873230`) and `SHARE = 7,240,547,775,283,200` (`pi = SHARE / 2^64 = 0.0003925109`).

**Lemma F (Filter Losslessness).** Every listed good trial of outcome `j in S` has bit `j` set in `m1(Y9) & m2(omega)`. Skipping outer steps with `m2(omega) == 0` or `(m1(Y9) & m2(omega)) == 0` loses zero counted successes.

### 5.2 Factorization of `Auto(2)` and Uniqueness of `a20` (`Lemmas B5` and `A20`)

**Lemma B5 (Exact 22-Bit Factorization & Zero-Load 10-Op `B5`).**
All 3 alive states of `R2_17` share the identical binary predicate on bits `17..21`, and bits `22..31` never alter `m2(omega) != 0`:
```
m2(omega) != 0  <==>  R2_17[omega & 0x1ffff] != 0  AND  ((0xEFE0000F >> ((omega >> 17) & 31)) & 1) == 1.
```
Adding `11 mod 32` maps the 14 accepted values to `{x in [0, 31] : bit 4 == 0 AND (x & 7) != 7}`, evaluated across **all 7 packed 36-bit lanes simultaneously in 9 arithmetic ops + 1 `BRZ` = 10 ops and zero loads**:
```
x = om + B_11_17;  bad = ((x >> 4) | (x & (x >> 1) & (x >> 2))) & M_BIT17;  hit = bad ^ M_BIT17.
```
Verified exhaustively over all `3 * 1,024 = 3,072` `(s17, hi10)` states in `frontline.py --selftest`.

**Lemma A20 (Provable Uniqueness of Bit-20 Carry `a20`).**
Exhaustive enumeration over all `3,072` entries of `L2_17[s17 - 1][(omega >> 17) & 0x3ff]` proves that each alive bit-17 class corresponds to a single unminimized DFA state and for all `1,344` passing `(s17, hi10)` entries (`0` exceptions), every valid `f` for every `j in m2(omega)` has the exact same unique bit-20 carry `a20 in {0, 1}`. Storing `(a20 << 4) | m2` in `L2_17` (`3 KiB`) eliminates guessing `a20` with zero loss.

### 5.3 Partition of `class(ETA)` and Triple-Lock Super-Gate (`Lemmas STRAD, C17, T23, FB`)

Partition the 17 free bits of `e1 in class(ETA)` into `HI_OUTER = {25, 26, 27, 31}` (16 slices `h`), `LOW_OUTER = {1, 2, 4, 6, 7, 8, 15}` (128 64-member clusters `lo`/slice), `HALF_BIT = {16}` (2×32-member halves), `QUAD_BITS = {18, 19, 21, 22}` (16 base members `q`), and `TWIN_BIT = {23}` (twin `e1 + 2^23`).

**Borrow-Free Bit-25 Property:** Since `q_e & 0x01ffffff = 0x01027801`, `Y3 & 0x01ffffff = 0x0079b8ec`, and `max(LOW_OUTER | CLUSTER_BITS) = 0x00ed81d6`, every `e1 in class(ETA)` satisfies `0x0079b8ec < 0x01027801 <= (e1 mod 2^25) <= 0x01eff9d7 < 2^25`. Thus `(e1 mod 2^25) - (Y3 mod 2^25)` never borrows from or carries into bit 25, and `y[0] = 1` identically. Hence `u[0..7] = (y[25..31] | 0x80)` takes 16 distinct values determined solely by `h`, and `y0[8..15] = (((u[0..7] ^ c0b1[0..7]) - c0c1[0..7]) mod 256) ^ c0d1[8..15]` takes 16 distinct target bytes `y_h` (`h = 0..15`), each constant across all 8,192 members of slice `h`.

**Lemma STRAD (Unconditional Straddle-Slice Bound — Zero Heuristic).**
Slice `h` *straddles* iff `y_h == A[8..15]`.
1. Since `y_0, ..., y_15` are 16 distinct bytes, **at most one** slice `h*` straddles per context (`strad_clusters(C) in {0, 128}`). On every non-straddling slice `h != h*`, `borrow_16 = 1[y0[0..15] < A[0..15]] = 1[y_h < A[8..15]]` is 100% constant across all 8,192 members of slice `h`.
2. Condition on any fixed values of the six outer words `(c0d1, d2b1, s11, s4, x9, w6)` and the low 16 bits `u_L` of uniform `d2a1 = u_L + 2^16 u_H`. By the `co_ctx` equations of Section 3.3, `c0b1, c0c1, c0d1, w6, x4, x13, s9` (and hence all 16 `y_h`, `C_1 = d2b1 + W13`, `C_2 = ROL(x13, 8)`, `D = s9 - IV[1]`, `K' = c0b1 + w6 + x4 - IV[1] - IV[5]`) are independent of `d2a1`. As `u_H` varies over `[0, 2^16)`:
   - `s13_H = (C_{2,L} ^ ((u_L + C_{1,L}) mod 2^16)) ^ u_H` is a bijection on `[0, 2^16)`.
   - `k1d1_H = (D_H - s13_H - b) mod 2^16` with `b in {0, 1}`, and `A[0..15] = (K'_L + k1d1_H) mod 2^16`.
   - Thus `A[8..15] == y_h` holds iff `k1d1_H` falls in a 256-element interval `[L_h, L_h + 255] mod 2^16`, requiring `(D_H - s13_H) mod 2^16 in [L_h, L_h + 256] mod 2^16` (size `<= 257`).
   - Since `u_H -> (D_H - s13_H) mod 2^16` is bijective, at most `16 * 257` values of `u_H` hit `{y_0, ..., y_15}`. Averaging over uniform `u_H, u_L` and the other 6 words: **`Pr[strad_clusters(C) = 128] <= (16 * 257)/65536 = 257/4096`**, so **`E[strad_clusters(C)] <= 257/32 = 8.03125`** unconditionally!

**Lemma C17 (Exact `G15` Cluster Gate & `R2_17` Half-Cluster Gate).**
On every non-straddling slice `h != h*` (`borrow_16` constant):
1. Across any 64-member cluster (`e1[0..15]` constant): `y[0..15] -> u[0..22] -> y8[0..22], y12[0..22] -> y0[8..30] -> x0[16..30] -> ROL(x0,16)[0..14]` are constant, so **`omega mod 2^15` is invariant across all 64 members**. 1-bit table `G15` (`4,304 / 32,768 = 0.131348` ones, `4 KiB`) skips 86.87% of clusters with zero loss.
2. Across each 32-member half-cluster (`e1[0..17]` constant): `y[0..17] -> u[0..24] -> y12[0..24] -> y0[8..31]` AND `y0[0] = y12[24] ^ c0d1[0]` -> `x0[16..31]` AND `x0[0] = y0[0] ^ A[0]` are constant, so **`omega mod 2^17` is invariant across all 32 members**. Lookup `s17 = R2_17[omega_half & 0x1ffff]` skips 93.43% of half-clusters with zero loss.

**Lemma T23 (Exact 22-Bit `e1[23]` Twin Invariance).**
Inside an opened non-straddling half-cluster, toggling `e1[23]` leaves `e1[0..22] -> y[0..22] -> u[0..29] -> y12[0..29] -> y0[8..31], y0[0..5] -> x0[16..31], x0[0..5] -> ROL(x0,16)[0..21]` invariant, so **`omega mod 2^22` is invariant under `e1[23]`**. By `Lemma B5`, only the 16 `e1[23] = 0` members need `omega + B5`, and every hit guarantees BOTH `e1[23] = 0` and `e1[23] = 1` are E-lanes with identical `s17`.

**Lemma FB (Deterministic 7-Lane Staging Buffer Bounds — Eliminates `H_G_cluster`).**
E-lanes enter two 7-lane buffers: `y9_buf` (`K + S` non-twin + strad singles, flushing to `Y9_BATCH_7` at 7 items and once at end of context) and `tw_buf` (`K` twins, flushing via `TWIN_FLUSH` -> direct `Y9_BATCH_7_INNER` without touching `y9_buf` at 7 items and once at end of context). With `E_ctx = 2K + S`:
- `#Y9_BATCH_7(C) <= ceil((K+S)/7) + ceil(K/7) <= floor(E_ctx / 7) + 2`,
- `#TWIN_FLUSH(C) <= ceil(K/7) <= floor(E_ctx / 14) + 1`.
Summing across `RUN_CONTEXTS` whenever `N_E <= E_BUDGET` bounds total flushes deterministically with zero heuristic.

### 5.4 Phase 1 Data Memory Map (`3,392` Words = `108,544 B` = `106.0 KiB`)

| Table | Word Range | Words | Bytes | Bit-Packing & Exact Role |
| :--- | :--- | ---: | ---: | :--- |
| `G15` | `0 .. 127` | 128 | 4,096 | 1-bit × 32,768 (256 bits/word): non-straddling 64-member cluster gate |
| `R2_17` | `128 .. 1151` | 1,024 | 32,768 | 2-bit × 131,072 (128 entries/word): `Auto(2)` alive state `s17 in {0..3}` |
| `L2_17` | `1152 .. 1247` | 96 | 3,072 | 8-bit × `3 * 1,024` (32 entries/word): `(a20 << 4) | m2` (`Lemma A20`) |
| `R1_14` | `1248 .. 1375` | 128 | 4,096 | 2-bit × 16,384 (128 entries/word): `Auto(1)` alive state `s14 in {0..3}` |
| `L1_14` | `1376 .. 2911` | 1,536 | 49,152 | 4-bit × `3 * 32,768` (64 entries/word): full 4-bit `m1(Y9)` mask |
| `TJ1` | `2912 .. 2943` | 32 | 1,024 | 1 word/entry: `(J1)` valid, `gb0/1`, pre-shifted `nu0<<64, nu1<<64` |
| `TJ2` | `2944 .. 3071` | 128 | 4,096 | 1 word/entry: `(J2)` valid (`0..1`), `e2k0/1` (`4..5`), `na0/1` (`6..7`, for simultaneous `i==31 a20` check), pre-shifted `na0<<65, na1<<65` |
| `TJ3` | `3072 .. 3135` | 64 | 2,048 | 1 word/entry: `(J3)` valid `ok0\|(ok1<<1)` (`0..1`), bit-swapped `ok1\|(ok0<<1)` (`2..3`, for `h2m0=1`), pre-shifted `nc3(0)<<72, nc3(1)<<72` |
| `CONST/STK` | `3136 .. 3391` | 256 | 8,192 | `LOW_E` (19), `QUAD` (4), `CLUST` (18), `SH36_O64` (9), `SH36_EP` (16), `HI_E` (16), 10 `Y9` bcasts (10), 6 ctx scalars `s6,x2,w7,x14,w12,w5` (6), 16 outcome consts (16), `BASE_KEY` (19), `KEY0` (19), `KEY_HI` (2×16=32), `STK` (34), `PASS` save `r32..r53` (22), `CERT` full words (5), spare (11) |
| **Total** | **`0 .. 3391`** | **`3,392`** | **`108,544`** | **`106.0 KiB` total Phase 1 search data RAM** |

---

## 6. Family-Shared `TJ1/TJ2/TJ3` Joint Solver, Guards, Cap, and Metering

### 6.1 Bit-Level Equations `(J1)`, `(J2)`, `(J3)` and Pre-Shifted Tables

Writing `Q = Y9`, `E = omega`, `Ep = (E + DY3) mod 2^32`, `gam = ETA ^ THETAS[j]`, `kap = SIGMAS[j] ^ EPS ^ E ^ Ep`, `chi = THETAS[j] ^ MU ^ TAUS[j]`, enumerating `h` bits `i = 0..31` couples `(J1)` at bit `i`, `(J2)` at `k = (i + 20) mod 32` (`f_k = y_i ^ Q_i ^ u ^ h_i`), and `(J3)` at `m = i - 20` (`i >= 20`):
- **(J1) (`u_0 = 0`):** `nu = maj(Q_i, h_i, u)`, valid iff `i == 31` or `(nu ^ maj(Q_i, h_i ^ ETA_i, u ^ gam_i)) == gam_{i+1}`; emits `g_i = Q_i ^ u ^ h_i`.
- **(J2) (`a_0 = a20`):** `na = maj(E_k, f_k, a)`, valid iff `i == 11` (`k == 31`, resetting `na = 0`) or `(na ^ maj(Ep_k, f_k ^ sg_k, a ^ kap_k)) == kap_{(k+1) mod 32}`; emits `e2_k = E_k ^ f_k ^ a`; at `i = 31` requires `na == a20`.
- **(J3) (`c3_0 = 0, i >= 20`):** `h2_m = h_{m+8} ^ e2_k`, `nc3 = maj(g_m, h2_m, c3)`, valid iff `(nc3 ^ maj(g_m ^ th_m, h2_m ^ MU_m, c3 ^ chi_m)) == chi_{m+1}`.

Depths `i = 0..18` are shared across both outcomes in each family (`F0={0,1}`, `F1={2,3}`); `KEY_HI` is computed lazily (`U_HI_SETUP`, triggered on only `0.090` outcomes/pass) only when a branch reaches `i = 18`. Each DFS frame occupies one 256-bit word: `h` (`0..31`), `g` (`32..63`), `u` (`64`), `a` (`65`), `i` (`66..71`), `c3` (`72`), `ja_bit` (`73`).

### 6.2 Lossless Depth-9 and Depth-15 `Q*` Guards (`Lemmas G9, G15`)

In Step CT, `h[0..w-1]` determines `Y14[16..16+w-1]`, which determines `Z[16..16+w-1] = Y6[9..9+w-1]` up to 1 carry bit `c16 in {0, 1}`, which determines `ea1[16..16+w-8] -> ed1[0..w-8] -> c1[0..w-8]` up to 1 carry bit `c9 in {0, 1}`:
- **Lemma G9 (`i = 9`):** `B_c & 3 = 3`, `q_c & 3 = 1`. Testing all 4 `(c16, c9)` pairs for `((Y11 + ((((Z_9 + y1w_9 + c9) >> 7) & 3) ^ y12_2)) & 3) == 1` rejects `73.88%` of depth-9 nodes with zero false negatives.
- **Lemma G15 (`i = 15`):** `B_c & 0xff = 0xa3`, `q_c & 0xff = 0xa1`. Testing all 4 `(c16, c9)` pairs for `(((Y11 + (((Z_15 + y1w_15 + c9) >> 7) ^ y12_8)) & 0xa3) == 0xa1)` rejects `93.25%` of depth-15 nodes with zero false negatives (`0` false negatives across `4,194,304` real members in `PREREG_32_V3` and `200/200` planted 32-bit roots).

### 6.3 Exact Worst-Case Cap `CM_MAX` and Deterministic Metering (`Lemmas CM, ME`)

**Lemma CM (Exact Deterministic Worst-Case Cap `CM_MAX = 27,101,520`).**
1. *Exact `(J1)` branching condition:* For `i < 31`, flipping `h_i` flips `maj(Q_i, h_i, u) ^ maj(Q_i, h_i ^ ETA_i, u ^ gam_i)` identically whenever `gam_i == 1` (since for `ETA_i = 0`, `maj(q,h,u) ^ maj(q,h,~u) = q ^ h`, and for `ETA_i = 1`, `maj(q,h,u) ^ maj(q,~h,~u) = 1[h == u]`, both strictly odd in `h`). Hence at most 1 choice of `h_i` can pass `(J1)` whenever `i < 31` and `gam_i == 1`; two children require `i == 31` or `gam_i == 0`.
2. *Exact `(J2)` branching condition:* For `i != 11` (`k = (i + 20) mod 32 != 31`), flipping `h_i` flips `f_k`, which changes `maj(E_k, f_k, a)` by `E_k ^ a` and changes `maj(Ep_k, f_k ^ sg_k, a ^ kap_k)` by `Ep_k ^ a ^ kap_k`; thus the XOR of both majorities changes by `(E_k ^ a) ^ (Ep_k ^ a ^ kap_k) = E_k ^ Ep_k ^ kap_k = sg_k ^ EPS_k`. Whenever `sg_k != EPS_k`, flipping `h_i` flips the `(J2)` output identically, forcing at most 1 child; two children require `i == 11` or `SIGMAS_{(i+20) mod 32} == EPS_{(i+20) mod 32}`.
3. *Exact intersection across all 4 `j in S`:* Intersecting `{i : i == 31 or gam_i == 0}` (size 24–28) with `{i : i == 11 or SIGMAS_{(i+20)%32} == EPS_{(i+20)%32}}` (size 17–21) yields the **identical 14-element set `F`** for every `j in S`:
```
F = {1, 2, 3, 7, 10, 11, 13, 18, 19, 22, 23, 26, 28, 31}   (|F| = 14).
```
Summing `2^{|{f in F : f < d}|}` gives exact deterministic caps: `nodes_lo_fam = 888`, `pushes_lo_fam = 1,399` (including both `i = 18` forks), `g9_fam = 16`, `g15_fam = 128`, `nodes_hi_out = 41,728`, `pushes_hi_out = 57,856`, `leaves_out = 2^14 = 16,384`. Multiplying by the audited weights of Section 7 yields:
```
CM_MAX = 310 + 2*221 + 4*207 + 2*(888*52 + 1399*30 + 16*52 + 128*52)
         + 4*(41728*78 + 57856*30 + 16384*(40 + 66))
       = 27,101,520 machine units.
```
(Largest observed single-pass debit in `PREREG_32_V3` across `3,372,697` real passes: `616,852 = 0.0228 * CM_MAX`.)

**Lemma ME (Exact Register-Metered Debit).** Every solver block begins with `SUB CREDIT, CREDIT, U_block` on `r1 = CREDIT`, where `U_block >= actual_insns` (Section 7). Preflight `CMP CREDIT, CM_MAX; BRLT HALT_CREDIT` ensures `CREDIT >= CM_MAX` before entry, so `CREDIT` never underflows and `V == U >= actual_insns`.

---

## 7. Explicit 256-Bit Word-RAM Machine Specification (`collision-frontier-v5`)

All instructions lie strictly in `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, CMP, BR/BRZ/BRNZ/BREQ/BRNE/BRLT/BRGT/BRGE, RAND}` (**zero `MUL`, zero `CALL`/`RET`, zero 32-bit `ROR32`**; 32-bit rotations are explicitly expanded into 4 ops `SHR, SHL, OR, AND`). Scalar-immediate instructions occupy 1 word (`32 B`); instructions carrying a 256-bit immediate occupy 2 words (`64 B`: opcode/registers + 256-bit immediate), and Phase 1/2 code memory conservatively charges `64 B` for every instruction.

### 7.1 Conflict-Free 64-Register Liveness Assignment (`<= 64` Everywhere)

| Registers | Count | Outer Loop & `OPEN_32 -> TWIN_FLUSH -> Y9_BATCH_7` Role | Joint Solver Role (after `PASS_SHORTCUT` saves `r32..r53`) |
| :--- | :---: | :--- | :--- |
| `r0..r3` | 4 | Globals: `W`, `CREDIT`, `ctx_cnt`, `h_strad` | Preserved untouched (`r1 = CREDIT` debited in place) |
| `r4..r9` | 6 | Pinned `omega7` context broadcasts: `B_c0b1, B_nc0c1, B_c0d1, B_nA, B_L, B_nS05` (`B_nY3 = bcast7((-Y3) mod 2^32)` is a compile-time immediate!) | Preserved untouched |
| `r10` | 1 | Dedicated `tag_ep` (`0..15`) for `E_PUSH_PAIR` return dispatch — preserved untouched across `Y9_BATCH_7`, `TWIN_FLUSH`, and Solver | Preserved untouched |
| `r11..r20` | 10 | Pinned `OPEN_32` live batch frame: `s17, peh, puh, q_pe, q_pu, q_y12, q_y0, q_x0, q_om, q_hit` | Preserved untouched (never clobbered by `E_PUSH_PAIR`, `TWIN_FLUSH`, `Y9_BATCH_7`, or Solver!) |
| `r21..r31` | 11 | Staging buffers: `y9_e..y9_sh` (7), `tw_e..tw_sh` (4) | Preserved untouched (`TWIN_FLUSH` writes to `r44..r49`, never touching `y9_buf`!) |
| `r32..r43` | 12 | Rep/cluster loop state (`h_idx, hi_bcast, p_low, rep_e..rep_om, cur_eh, cur_uh`) + packed `ret_tags` (`r43`: `tag_o64` bits `0..3`, `tag_o32` bit `4`, `tag_tw` bit `5`, `tag_y9` bits `6..7`) | Saved to `ADDR_SAVE[0..21]` (`22 ST/22 LD` in `PASS_SHORTCUT`); reused as Solver inputs `Q, y_mem, E, Ep, E_r, Ep_r, e1_15..y12_8` (`11` regs) + packed `r43_s` (`a20_pair` 2b, `sub` 2b, `fam` 1b, `hi_built` 2b = 7b in `1` reg; `a20_65 = (a20_pair&1)<<65`) |
| `r44..r63` | 20 | `Y9_BATCH_7_INNER`: `fl_e, fl_y12, fl_om, fl_s17, end_sh` (`r44..r48`) + `<= 8` live intermediates + `3` temps (`r61..r63`, loading 10 `Y9` broadcasts from `CONST` into `r63`) -> **peak `<= 60/64` live!** Lane loop keeps `r44..r53` (10) + `r54..r63` (10) -> **`64/64` live!** | `r44..r53` saved with `r32..r43`; Solver uses `r32..r63` (**32 full regs**: `12` inputs/flags + `sp, fr, h, g, i, u, a5, c3_5, ja_off, kv, o1, o2, o3, ok` + `6` temps -> **`64/64` max, zero conflicts!**) |

### 7.2 Lemma MB (Packed 7-Lane 36-Bit Arithmetic Bounds)

Seven 32-bit lanes occupy bits `[36k .. 36k + 31]` (`k = 0..6`, bits `0..251`; bits `252..255` = `0`), with 4 guard bits `[36k + 32 .. 36k + 35]`/lane. Each `pror7(x, r)` (`5` ops) masks out all guard bits `[32..35]`.
- In `omega7`: `pe < 2^32`, `pu < 2*2^32` (unmasked `puh + du`), `y8 < 2*2^32`, `y12 < 3*2^32`, `r12, y0 < 2^32`, `x0 < 2*2^32`, `rx0, d0a1 < 2^32`, `om < 3*2^32 < 2^36`.
- In `TWIN_FLUSH`: explicitly masks `fl_y0 &= M32_P` and `fl_x0 &= M32_P`, so every `Y9_BATCH_7_INNER` entry has `fl_y0, fl_x0 < 2^32`.
- In `Y9_BATCH_7_INNER`: `c0a1, x12 < 2*2^32`, `d1d1 < 3*2^32`, `x1 < 4*2^32`, `c1a1 < 6*2^32`, **`y1 < 9*2^32 < 2^{35.17} < 2^36`**, `y9 < 3*2^32 < 2^36`. Verified with genuine per-lane `mb_add_ok` checks on every packed addition in `frontline.py` (`0` overflows).

### 7.3 Audited Instruction Listings and Upper Counts for All 24 Machine Blocks

Every dynamic block count below satisfies `actual <= charged` with zero placeholders (explicitly including all caller stubs, `r43` subfield mask/clear instructions, 4-op `ror32` expansions, and slice/flush headers):

| Block | Actual | Charged | Audited Dynamic Instruction Breakdown (Zero Placeholders) |
| :--- | ---: | ---: | :--- |
| `CTX_SETUP` | `636` | **`877`** | `CMP W,WB; BRGT` (2) + `RAND` & unpack 7 ow (14) + 43 scalar `co_ctx` lines & 4 derived consts (176) + `detect_straddle_slice` `16*6+8` (104) + 16 `bcast7` × 6 (96; `B_nY3` is immediate) + 16 `ST` (10 `Y9` bcasts + 6 scalars) + 24 init + 16 slice headers `16*12` (`LD HI_E[h]`, `bcast7`, `CMP h,h_strad`, loop) + 12 end-of-ctx flush checks (`204`) |
| `REP_BATCH_FULL` | `83` | **`83`** | `LD low; OR pe; ADD y4; pror7(25)` (8) + `omega7` (17) + 7 `g15_lane` (`7 + 6*8 = 55`) + `ADD p,1; CMP; BRNE` (3) |
| `REP_BATCH_LAST` | `40` | **`40`** | Same prefix (25) + 2 `g15_lane` (`7 + 8 = 15`), no loop |
| `OPEN_64` | `71` | **`72`** | Caller stub `OR r43,k; BR` (2) + `W+=72` (1) + `AND k=r43&15` + `LD SH36_O64[k]` & extract 5 lanes + `om0` (14) + `R2_17(om0)` & `r43&=~16; BR OPEN_32` (11) + scalar `half 1` with 4-op `ror32` (21) + `R2_17(om1)` & `r43\|=16; BR OPEN_32` (11) + `AND k=r43&15; AND r43&=~15` (2) + 4-level binary-tree return dispatch to 9 sites (9) |
| `OPEN_32` | `161` | **`172`** | `W+=172` (1) + scalar `B5(omh)` & `r10=0; BR E_PUSH_PAIR` (11) + `2*bcast7` (12) + 2×(`4` ops + `omega7` 17 + `b5_7` 10 + `7*3` checks = `104`) + scalar `q=15` (19) + `B5(om15)` & `r10=15; BR E_PUSH_PAIR` (11) + `AND r43,16; BRZ; BR` 2-way return (3) |
| `E_PUSH_PAIR` | `54` | **`54`** | Stub `XOR r10,r10; OR r10,q; BR` (3) + `W+=82` (1) + `LD SH36_EP[r10]` (2) + extract 6 (12) + pack 6 into `y9_buf` & `y9_sh+=36` (13) + compute `e_tw, u_tw & M32` & pack 3 into `tw_buf` & `tw_sh+=36` BEFORE any flush (10, zero clobber!) + `CMP y9_sh,252; BREQ` (2) + `CMP tw_sh,252; BREQ` (2) + 4-level binary-tree return dispatch directly on untouched `r10` (9). (`54/2 = 27` -> `U_E_LANE = 27 + 14 = 41`!) |
| `STRAD_64` | `1,496` | **`2,072`** | `W+=2072` (1) + rep0 (42) + `2*bcast7` (12) + 9×(`4 + 17 + 7*20` = `1,440`) + `BR` (1); each straddling E-lane pays `27` via `U_E_LANE` (`>= 25` actual single-E push ops), leaving `+576` ops of spare margin |
| `TWIN_FLUSH` | `34` | **`36`** | Caller stub `OR r43,tag_tw; BR` (2) + `W+=36` (1) + copy `fl_e, fl_s17, end_sh` (3) + `omega7` into `fl_*` (17) + mask `fl_y0, fl_x0 & M32_P` (2) + clear `tw_*` (4) + `OR r43,tag_y9; BR Y9_INNER` (2) + `AND r43,32; BRZ; BR` 2-way return (3) |
| `Y9_BATCH_7` | `92` | **`92`** | Caller stub `OR r43,tag_y9; BR` (2) + `W+=92` (1) + copy/clear `y9_buf` (14) + exact 56-op `Y9` + 10 `LD` of `B_*` consts (66) + `lsh=0` (1) + `SHR ty=r43>>6; AND ty,3; AND r43,~192` (3) + 2-level 4-way return dispatch (5) |
| `R1_14_LANE` | `14` | **`14`** | `SHR y9_cur,py9,lsh` (1) + `R1_14` lookup & `BRNZ L1` (9) + `nxt_lane`: `ADD lsh,36; CMP lsh,end_sh; BRLT; BR` (4) (combined with `27` into `U_E_LANE = 41`) |
| `L1_14_CHECK` | `14` | **`14`** | `W+=14` (1) + `SHR/AND hi`, `s14-1<<9`, `LD L1`, nibble extract, `BRZ nxt_lane` (13) |
| `L2_17_CHECK` | `18` | **`18`** | `W+=18` (1) + `om_cur>>lsh`, `hi10`, `s17>>lsh`, `LD L2`, byte extract, `AND X=m1&e2`, `BRZ nxt_lane` (17) |
| `PASS_SHORTCUT` | `137` | **`144`** | `W+=144` (1) + `CMP CREDIT,CM_MAX; BRLT HALT` (2) + save `r32..r53` (`22 ST`) + extract 5 & mask `Q,E` (12) + `5 LD` ctx scalars + 47 arithmetic/4-op `ror32` + `a20_pair = a20\|(a20<<1)` (2) + `5 ST` full `CERT` words + 10 guard shifts + 8 family dispatch + restore `r32..r53` (`22 LD`) + `BR` (1) |
| `U_PASS_KEY` | `286` | **`310`** | `CREDIT-=310` (1) + 5 pre-shifts + unrolled 19-iter `BASE_KEY[0..18]` (`18*15 + 10 = 280`) |
| `U_FAM_SETUP` | `184` | **`221`** | `CREDIT-=221` (1) + `gam, kap, ror32(kap,20)`, `g2, k11`, init `STK[0]`, `sp=1`, `hi_built=0` (12) + unrolled 19-iter `KEY0[0..18]` (`19*9 = 171`) |
| `U_HI_SETUP` | `179` | **`207`** | `CREDIT-=207` (1) + `gam, kap, kap_r_ext` (with bit 0 copied to bit 32) + `yq` (12) + 6×(`SHR 19` + 16-op `scatter16` using **`0x3f00`** mask for 14-bit `kap_r_ext`, `102`) + 12 combine + 13-iter unpack & `OR K3_j_d<<16` + `ST KEY_HI[d]` (`51`) + `BR` (1) |
| `U_NODE_LO_BASE` | `51` | **`52`** | `CREDIT-=52` (1) + unified pop (`BRZ sp`, `sp-=1`, `LD fr`, `i`, `CMP 32/19`, `h,g`, `CMP 9/15` = 15) + `u,a5` (4) + `LD KEY0` (2) + `TJ1` (5) + `TJ2` (9) + `i==11` & `AND ok,3` & `BRZ` (6) + `ni66` & dispatch (9) |
| `U_PUSH_LO` | `29` | **`30`** | `CREDIT-=30` (1) + `nh` (2) + `nu64` (2) + `ng` (4) + `na65` & `i==11` zero (5) + pack `nf` (5) + `i==18` fork check/submask/ja (6) + `ST STK[sp++]` & `BR` (4) |
| `U_NODE_HI_BASE` | `76` | **`78`** | `CREDIT-=78` (1) + unified pop (10) + 6-field unpack `h,g,u,a5,c3_5,ja_off` (11) + `KEY_HI` load (4) + `TJ1` (5) + 10-op `TJ2` (with `AND yq,1`) + simultaneous `i==31 a20` filter `SHR na2=o2>>6; XOR a20_pair; NOT; AND ok=o2&na2` & `AND ok,3; BRZ` (9) + simultaneous 2-child `TJ3` filter for `i>=20` (`e2k0=(o2>>4)&1; h2m0=hm8^e2k0; m3=o3>>(h2m0<<1); ok&=m3; BRZ`, since `e2k1 = e2k0^1` identically! 19) + `ni66` & dispatch ONLY to truly pushed children (7) |
| `U_PUSH_HI` | `28` | **`30`** | `CREDIT-=30` (1) + `nc72` (`XOR nc72,0; CMP i,19; BREQ; XOR h2m=h2m0^hv; SHR o3>>h2m; AND 1<<72`, 6) + `nh, nu64, ng, na65, ja73`, pack `nf`, `ST STK[sp++]`, `BR` (21). **Runs ONLY on children that pass `(J1)+(J2)+(J3)+(i==31 a20)` — 100% identical metering to `frontline.py` and `PREREG_32_V3`!** |
| `U_G9`, `U_G15` | `48 / 50` | **`52`** | `CREDIT-=52` (1) + unified pop/unpack/dispatch header (`12` ops to `GUARD9`, `14` ops to `GUARD15`, running BEFORE `U_NODE_LO_BASE` debit so rejected nodes pay only 52!) + 4-carry `(c16, c9)` test (35) |
| `U_LEAF` | `38` | **`40`** | `CREDIT-=40` (1) + unified pop/dispatch (8) + unpack `h,g,ja` & `LD th,tau` (9) + full 32-bit E3 check with two 4-op `ror32` (20) |
| `U_CERT` | `62` | **`66`** | `CREDIT-=66` (1) + `6 LD` (`e1,c2c1,c2b1,y1w,y12,w5`) + `(Q)` (22) + `(A)` (17) + `(C)` (16) |

### 7.4 Step 0 (`S_ONCE`), Phase 2 (`S_OUT`), and Total Peak Word-RAM (`M_PEAK`)

- **Step 0 (`S_ONCE = 2^30 = 1,073,741,824` units):** Builds all `281,824` entries of `G15, R2_17, L2_17, R1_14, L1_14, TJ1/2/3` (`<= 7.22e7 << 2^30` units, `32,768 B` temp buffer).
- **Phase 1 Static Code & Peak Word-RAM (`461,312 B = 450.5 KiB`):** The 24 blocks above contain `< 2,100` static instructions (rolling the slice headers and `STRAD_64`'s 9 batches while keeping `U_PASS_KEY`, `U_FAM_SETUP`, and `U_HI_SETUP` unrolled as priced above; `< 3,700` even fully unrolled) plus `< 1,000` Step 0/Phase 2 instructions. Charging `<= 5,000` static instructions conservatively at the full 256-bit-immediate width (`64 B/insn`) gives `<= 320,000 B` code + `108,544 B` data (`3,392` words) + `32,768 B` Step 0 temp = `461,312 B << M_PEAK`.
- **Phase 2 Peak Word-RAM (`336,384 B = 328.5 KiB`) & Time (`S_OUT = 430 * 2^38`):** Full code (`320,000 B`) + streaming I/O & 32-level BLAKE3 Merkle stack (`16,384 B`) = `336,384 B`. Streams `M_A` (`1024t + 56` B) and `M_B` (`1024t + 58` B) and verifies both full 2-round digests in `< 35 * 2^32 < 2^38` compressions = `118,197,499,985,920` units.
- **Peak Word-RAM Across ALL Three Phases:** `max(Phase 0 = 1,037,504 B, Phase 1 = 461,312 B, Phase 2 = 336,384 B) <= M_PEAK = 1,040,384 B` (`1,016.0 KiB < 1,048,576 B = 1 MiB`) -> **`memory_log2_bytes = 19.98869 < 20.0` (zero memory penalty)**.

---

## 8. Exact Integer Budgets, Halts, Concentration Tails, and Power Certificates

### 8.1 Run Length and Hoeffding Parameter

Each fresh context walks `STEPS_PER_CTX = 2^17 = 131,072` outer steps × `TRIALS_PER_STEP = 2^21 - 1` non-zero-excluded trials (`TRIALS_PER_CTX = 274,877,775,872`). For target `E[N_run] >= 0.49594`:
- `RUN_CONTEXTS = ceil(49594 * 2^128 / (100000 * TRIALS_PER_CTX * FACTOR)) = 40,396,387,488,186` (`2^{45.199292}`),
- `RUN_STEPS = 5,294,835,300,851,515,392` (`2^{62.199292}`), `RUN_TRIALS = 11,104,069,146,016,056,355,848,192` (`2^{83.199291}`),
- `s_hoeff = ceil(sqrt(10 * RUN_CONTEXTS)) = 20,098,853` (`exp(-2 * s_hoeff^2 / RUN_CONTEXTS) <= exp(-20)`).

### 8.2 Exact Integer Event Budgets, Work Register `WB`, and Solver Credit `CREDIT`

| Event | Per-Ctx Cap `B` | Exact / `H4'` Premise Mean Formula | Exact Integer Budget | Weight | Budget × Weight |
| :--- | ---: | :--- | ---: | ---: | ---: |
| `opened_64` | 2,048 | `H4'`: `1.011 * (255/256) * (4304/32768)` | `10,943,287,615,378,257` | `72` | `787,916,708,307,234,504` |
| `opened_32` | 4,096 | `H4'`: `1.022 * (255/256) * (8608/131072)` | `11,062,394,762,974,800` | `172` | `1,902,731,899,231,665,600` |
| `strad_64` | 128 | **Unconditional `Lemma STRAD`**: `<= 257/32` | `324,436,059,667,678` | `2,072` | `672,231,515,631,428,816` |
| `E_lanes` | `2^17` | `H4'`: `1.022 * 123,404,288 / 2^32` | `155,482,351,173,540,079` | `41` | `6,374,776,398,115,143,239` |
| `Y9_flushes` | `18,726` | **Deterministic `Lemma FB`**: `floor(E_BUDGET/7) + 2*RC` | `22,292,557,228,339,240` | `92` | `2,050,915,265,007,210,080` |
| `TW_flushes` | `9,363` | **Deterministic `Lemma FB`**: `floor(E_BUDGET/14) + RC` | `11,146,278,614,169,620` | `36` | `401,266,030,110,106,320` |
| `E14_lanes` | `2^17` | `H4'`: `1.022 * pi_E * (5265/16384)` | `49,966,056,566,612,518` | `14` | `699,524,791,932,575,252` |
| `M1_lanes` | `2^17` | `H4'`: `1.022 * pi_E * (78343200/2^32)` | `2,838,692,906,251,863` | `18` | `51,096,472,312,533,534` |
| `passes` | `2^17` | `H4'`: `1.021 * 7,240,547,775,283,200 / 2^64` | `2,124,558,757,538,095` | `144` | `305,936,461,085,485,680` |
| **`WB`** | — | Sum of the 9 weighted budgets above | — | — | **`13,246,395,541,733,383,025`** |

- **Single-context work cap:** `W_CTX = 72*2048 + 172*4096 + 2072*128 + 41*2^17 + 92*18726 + 36*9363 + (14+18+144)*2^17 = 31,619,668`.
- **Solver credit (`H5_exec`, `u_U_claim = 232/100 = 2.3200`):** `m_C = ceil(232 * RUN_STEPS / 100) = 12,284,017,897,975,515,710`, `L_C = 2^17 * 27,101,520 = 3,552,250,429,440`, `t_bern = ceil(sqrt(40 * L_C * m_C)) + 14 * L_C = 41,828,150,745,295,100` (`0.3405%` of `m_C`, satisfying `3 * t_bern^2 >= 40 * L_C * (3 * m_C + t_bern)`), **`CREDIT = m_C + t_bern + CM_MAX = 12,325,846,048,747,912,330`**.

### 8.3 Concentration Tails and Overall Success Probability (`>= 0.39`)

Seven independent Hoeffding bounds over the `RUN_CONTEXTS` independent contexts (`opened_64, opened_32, strad_64, E_lanes, E14_lanes, M1_lanes, passes`, each `<= exp(-20)`) plus one Bernstein bound on per-context solver debits (`<= exp(-20)`) bound total early-halt probability by `8 * exp(-20) < 1.649e-8`. Outside these 8 events, `Lemma FB` guarantees `W <= WB` throughout and every solver preflight `CREDIT >= CM_MAX` succeeds. By union bound with `H1'` (`Pr[N_run = 0] <= exp(-0.49594) + 0.001 = 0.60999818`), overall success probability is `>= 1 - 0.60999818 - 0.00000002 = 0.3900018 > 0.39`.

### 8.4 Grand Total Machine Units and Verified Exact Integer Power Certificates

- Fixed context & rep-batch work: `(RUN_CONTEXTS + 1) * 25,421 = 1,026,916,566,337,201,727`,
- Work-register cap: `WB + W_CTX = 13,246,395,541,765,002,693`,
- Full solver credit: `CREDIT = 12,325,846,048,747,912,330`,
- Step 0 initialization: `S_ONCE = 1,073,741,824` (`2^30`),
- Phase 1 search subtotal: `N_SEARCH = 26,599,158,157,923,858,574`,
- Phase 0 preprocessing allowance: `S_PREP = 17,592,186,044,416` (`2^44`),
- Phase 2 streamed output & verification: `S_OUT = 118,197,499,985,920` (`430 * 2^38`),
- **Grand total worst-case machine units:** **`N_TOTAL = 26,599,293,947,609,888,910`** (`5.023630` ops/outer step; `T = N_TOTAL / 430 = 61,858,823,133,976,485.837209` compressions).

**Exact Integer Power Certificates (verified in arbitrary-precision integer arithmetic in `frontline.py --selftest`):**
1. **Time:** `430^100000 * 2^5577982 <= N_TOTAL^100000 < 430^100000 * 2^5577983` ==> **`time_log2 = 55.77983`** (`log2(T) = 55.7798289046...`).
2. **Memory:** `2^1998868 <= M_PEAK^100000 < 2^1998869` (`M_PEAK = 1,040,384 B < 2^20`) ==> **`memory_log2_bytes = 19.98869`**.

---

## 9. Heuristic Premises, Sealed Preregistered Experiments, and Limitations

### 9.1 Formal Statements of the Three Heuristic Premises

- **Premise `H1'` (Score-Critical — Rate and Cross-Member Dependence):** Stated exclusively for the 60-byte `CandB_top4` record of Section 2. Let `N_o` be the number of listed good valid trials (`t != 0`, `R = 0`, outcome `j in S`) in one outer step summed over `c1 in Q*`, and `N_c` its sum over the `2^17` outer steps of one fresh context `C`.
  - **(i) Rate:** For a uniform outer step `U`, `E[N_o(U)] >= (2^21 - 1) * FACTOR * 2^-128` (`FACTOR = 15,197,999,474,933 = floor(97/100 * COND_NUM)`), so `E[N_c] = 2^17 * E[N_o(U)]` and `E[N_run] >= 0.49594`.
  - **(ii) Bounded clustering:** Over `RUN_CONTEXTS` independent contexts, `Pr[N_run = 0] <= exp(-0.49594) + 0.001`. By **Bonferroni's inequality**, `Pr[N_c >= 1] >= E[N_c] - E[N_c(N_c - 1)]/2 = E[N_c](1 - rho_c / 2)` where `rho_c = E[N_c(N_c - 1)] / E[N_c]`; hence `rho_c <= 0.0065` implies `(1 - Pr[N_c >= 1])^{RUN_CONTEXTS} <= exp(-0.49594 * (1 - 0.00325)) = 0.609981 <= exp(-0.49594) + 0.001 = 0.609998`. Since `E[N_c] ~ 2^{-46.21}`, `rho_c <= 0.0065` permits cross-member clustering `Rx` up to `~2^{38.9}`.
- **Premise `H4'` (Supporting — Filter & Gate Per-Context Means):** For a uniform context `C` of `CandB_top4`, the six per-context event expectations satisfy the multipliers of Section 8.2 (`1.011x` for `opened_64`; `1.022x` for `opened_32`, `E_lanes`, `E14_lanes`, `M1_lanes`; `1.021x` for `passes`). `strad_64` (`Lemma STRAD`) and `Y9/twin` flushes (`Lemma FB`) are unconditional theorems and are NOT part of `H4'`.
- **Premise `H5_exec` (Supporting — Audited Metered Solver Mean):** For a uniform outer step `U` of `CandB_top4`, the expected register-metered solver debit `U_step` (under the audited Section 7 weights; `0` on non-passing steps) satisfies `E[U_step] <= u_U_claim = 2.3200` machine units per outer step.

### 9.2 Sealed Preregistered Participant Experiments (Untrusted by Harness)

All protocols were SHA-256 sealed before execution with **two independent PRNG arms** (SplitMix64 and ChaCha20) and verbatim reporting. (Earlier runs `PREREG_32` and `PREREG_32_V2` preceded the final Section 7 simultaneous 2-child `U_NODE_HI_BASE` audit and 4-significant-figure SE printout; `PREREG_32_V3` below sealed the final audited v3 weights on fresh independent seeds at `2^33` outer steps with 4+ significant digits on all clustered SEs.)

#### Experiment 1 (`PREREG_32_V3`): `2^33` Real 32-Bit Outer Steps, Audited Solver Work & Exact Clustered SEs
- **Protocol / Source SHA-256:** `PREREG_32_V3.txt` (`8489a5d184aba3d73b11a6a523c4f6f4569e042e10de044089fd1701988b4474`), `emp_32bit_v3.c` (`43cd5aa5320ba606957a59ac0f8c71d4c64424bcb67e0d0acf8a840efb6fb391`).
- **Scale:** `32,768` full contexts/arm × 2 PRNGs = `65,536` contexts = **`8,589,934,592` (`2^33`) real 32-bit outer steps**.
- **Exhaustive lossless audit (first 32 contexts = `4,194,304` members):** `gate_fn = 0`, `twin_fn = 0`, `guard_fn = 0`.
- **Observed rates & exact per-context CLUSTERED SEs (4+ sig figs) vs. `H4'` bounds (all `>= +6.04` clustered SE above BOTH arms and `>= +8.57` pooled clustered SE, verified directly on printed rounded figures):**

| Metric | Arm 0 (SplitMix64) ± cl-SE | Arm 1 (ChaCha20) ± cl-SE | Pooled ± cl-SE | `H4'` Claim (× nom) | Min Arm / Pooled z-Margin |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `opened_64` | `0.13093589 ± 0.00017785` | `0.13113022 ± 0.00017791` | `0.13103306 ± 0.00012578` | `0.13227376` (`1.011x`) | `+6.43σ` / `+9.86σ` |
| `opened_32` | `0.06547857 ± 0.00020873` | `0.06557772 ± 0.00020903` | `0.06552815 ± 0.00014770` | `0.06685647` (`1.022x`) | `+6.12σ` / `+8.99σ` |
| `E_lanes` | `0.02879325 ± 0.00009422` | `0.02875673 ± 0.00009380` | `0.02877499 ± 0.00006648` | `0.02936441` (`1.022x`) | `+6.06σ` / `+8.87σ` |
| `E14_lanes` | `0.00925102 ± 0.00003030` | `0.00924248 ± 0.00003018` | `0.00924675 ± 0.00002138` | `0.00943626` (`1.022x`) | `+6.11σ` / `+8.86σ` |
| `M1_lanes` | `0.0005247509 ± 0.0000017533` | `0.0005243493 ± 0.0000017448` | `0.0005245501 ± 0.0000012367` | `0.0005356273` (`1.022x`) | `+6.20σ` / `+8.96σ` |
| `passes` | `0.0003925993 ± 0.0000013434` | `0.0003926679 ± 0.0000013379` | `0.0003926336 ± 0.0000009480` | `0.0004007536` (`1.021x`) | `+6.04σ` / `+8.57σ` |

- `strad_64`: `529,280 / 65,536 = 8.0762/ctx` (`0.00394345 ± 0.00005936` vs exact `0.00390625`, unconditional `Lemma STRAD` UB `8.03125`).
- **Audited metered solver work (`H5_exec`, `3,372,697` real passes):**
  - Arm 0: `2.266590 ± 0.008184` (`6σ` UB `2.315694`), `max_pass = 616,852`, `roots = 174`.
  - Arm 1: `2.265345 ± 0.008165` (`6σ` UB `2.314333`), `max_pass = 490,518`, `roots = 220`.
  - **Pooled:** **`2.265967 ± 0.005780`** (`6σ` UB `2.300648`; declared **`u_U_claim = 2.3200`** lies **`+6.53` clustered SE above Arm 0, `+6.69` above Arm 1, and `+9.35` pooled clustered SE**!), `fams/pass = 1.2267`, `hi_set/pass = 0.0905`, `n_lo/pass = 48.53`, `p_lo/pass = 53.15`, `n_hi/pass = 7.12`, `p_hi/pass = 5.91`, `g9/pass = 3.91`, `g15/pass = 2.18`, `leaves/pass = 0.0987`, `roots = 394`, `cert_hits = 0`.
  - **Cross-member clustering:** `Rx(E) = 1.3506` (Arm 0) / `1.3484` (Arm 1), `Rx(pass) = 1.3643` (Arm 0) / `1.3610` (Arm 1).

#### Experiment 2 (`PREREG_E1`): `2^38` Real 32-Bit Counter-Instance E1-Side Rate & Clustering
- **Protocol / Source SHA-256:** `PREREG_E1.txt` (`fd9a62c2e3d7552356b3c209aa3f1847704b6a3e1fb7ca2ebb69c69ce4b9288d`), `emp_32bit_e1.c` (`711c4d161f19476b8142549a8a74afaa0e6b95d6322560a24b14b59c8256fa07`).
- **Scale:** `1,024` ctx/arm × `64` members × `2^21` `Q*` × 2 PRNGs = **`2^38` (`274,877,906,944`) real 32-bit counter trials**.
- **Results:** Arm 0 `197` vs `192.00` (`1.0260 ± 0.0731`, `Rx(E1) = 1.501`); Arm 1 `171` vs `192.00` (`0.8906 ± 0.0681`, `Rx(E1) = 2.277`); **Pooled `368` vs `384.00` (`0.9583 ± 0.0500`, `0.83σ` from `1.0`)**, per-outcome `59, 62, 115, 132` vs `64, 64, 128, 128`, **`Rx(E1) = 1.844`** (`> 37` bits below `~2^{38.9}` budget), `t_zero = 0`, `check_fail = 0`.

#### Experiment 3 (`PREREG_8`): `2^38` Reduced-Width 8-Bit End-to-End Multi-Chunk `L = 2` Validation
- **Protocol / Source SHA-256:** `PREREG_8.txt` (`6817dd5bef354aab470d2126628863ba0a13a81ab93f8e391e2a5f8e85abdf02`), `emp_8bit.c` (`cec265f6dca4d998ffc689b4706b02c5f0415f9e81f437470ffe7b264cea8337`).
- **Scale & Setup:** Exact 8-bit `L = 2` analog (`14` vs `15` B, nibble blen `28` vs `30`, `W4=00, W13=e1, X3=0e, X7=10, X11=5e, X15=1e, BETA=a3, ETA=5a`, `p_valid = (255/256)*3*2^-28`), full filter + solver + multi-chunk Merkle tree over **`2^38` effective 8-bit trials** (`2^28` ctx/arm × 2 PRNGs).
- **Results:** Arm 0 `1,573` vs `1,530.00` (`1.02810 ± 0.02592`, `0/219` tree failures); Arm 1 `1,548` vs `1,530.00` (`1.01176 ± 0.02572`, `0/182` tree failures); **Pooled `3,121` vs `3,060.00` (`1.01993 ± 0.01826`, 95% CI `[0.98415, 1.05572]`)**, `t_zero = 10`, **`0 / 401` full multi-chunk 64-bit digest failures**.

### 9.3 Organizer-Executed Program (`experiments/frontline.py`)

`experiments/frontline.py` (SHA-256 `328855d55aae845128ec41b4bc0350c60c90f25c83472c5462369e2a18b7202d`, `50,674 B <= 65,536 B`, stdlib-only, no BLAKE3 library) executes the priced `CandB_top4` search on 16 clusters (`1,024` outer steps spanning all 16 `HI_OUTER` slices) per organizer trial (`flags = 3`), verifying genuine per-lane `< 2^36` additions (`mb_add_ok`), scalar recomputation, bit-serial `Auto(1)/Auto(2)` on closed clusters (first 7 clusters) and active lanes, direct `TWIN_FLUSH -> Y9_BATCH_7_INNER`, immediate halt on `credit < CM_MAX`, guarded-vs-unguarded equivalence on bounded passes (`deb <= 25,000`, with explicit `max_nodes = 4,096` cap on the unguarded cross-check so real passes stay fast while all planted 32-bit roots run uncapped every 8th trial), and a real `flags = 3` 128-bit half-collision, while returning distinct 56 vs 58 byte root-instance (`t = 0, flags = 11`) half-collisions. Its `--selftest` passes all power certificates (`55.77983`, `19.98869`), exhaustive DFA/B5 counts, halt drills, gate drills, and straddle drill (`ok: true`, smoke trial `units = 1,083`). A 256-trial public-seed run (`2.02s`, byte-identical replay) verified `256/256` unique real 2-round BLAKE3 half-collisions, `20` `strad64`, `543` `opened64`, `519` `opened32`, `7,213` `e_lanes`, `2,297` `e14_lanes`, `79` `passes`, `98` `solver_fams`, `470,362` `solver_units` (`1.794/step`, `5,954/pass`), `130,110` checks, and `0` `skipped_pass`, `0` `mismatches`, `0` `halted`.

### 9.4 Transparent Limitations

1. **Joint 32-bit event unreachable experimentally:** At 32 bits, a single trial succeeds with probability `~2^{-84.2}`, so neither `FACTOR` (`H1'(i)`) nor full-width `rho_c` (`H1'(ii)`) is directly measurable at 32 bits; `PREREG_E1` validates only the E1 marginal (`~2^{-29.4}`) and `PREREG_8` validates the full joint pipeline only at 8-bit width (`~2^{-26.4}`).
2. **Untrusted participant programs & PRNG scope:** `build_advice_v2.c`, `PREREG_32_V3`, `PREREG_E1`, and `PREREG_8` are participant-run C programs outside the organizer sandbox using two PRNGs (SplitMix64, ChaCha20) rather than ideal uniform randomness, and charge each solver block at its audited upper instruction count rather than an external cycle-level word-RAM emulator. Failure of `H4'` or `H5_exec` can only increase early-halt probability (reducing success probability below `0.39`), never violating the deterministic worst-case time (`55.77983`) or memory (`19.98869`) bounds.
3. **Organizer digest scope:** Organizer digest verification checks only the exact 128-bit root-instance (`t = 0, flags = 11`) half-collision on 56 vs 58 byte messages, not the non-root (`flags = 3`) counter instance or full attack cost.

## 10. Amendment TA: Audited Actual Weights and One Direct Measurement of the Rates and of `u_U`

This amendment (by a different solver, building on submission `8e73e8e8`; see its dependency declaration) changes no algorithm, data structure, test, register assignment or code path of Sections 1 to 9. It changes only (a) the per-block unit charges, from the padded "Charged" column of the Section 7.3 table to its audited "Actual" column, and (b) the multipliers of `H4'` and the value `u_U_claim` of `H5_exec`, which are replaced by one direct sample under the new charges. Every other statement, lemma, budget formula, tail and certificate of Sections 1 to 9 stands; the numbers of Sections 1.1, 7.3 (charged column), 8.2, 8.4 and 9.1 that depend on (a) or (b) are superseded by those below.

**(a) Charges.** Each block of Section 7.3 executes at most its listed actual count, which its audited breakdown sums to (e.g. `OPEN_32`: `1 + 11 + 12 + 104 + 19 + 11 + 3 = 161`; `STRAD_64`: `1 + 42 + 12 + 1,440 + 1 = 1,496`, its straddling E-lanes paying `U_E_LANE` as before). The charge of a block is the immediate of its own `W +=` or `CREDIT -=` instruction, so lowering it to the actual count changes no instruction count: `CTX_SETUP 636`, `OPEN_64 71`, `OPEN_32 161`, `STRAD_64 1,496`, `TWIN_FLUSH 34`, `PASS_SHORTCUT 137`; solver `U_PASS_KEY 286`, `U_FAM_SETUP 184`, `U_HI_SETUP 179`, `U_NODE_LO_BASE 51`, `U_PUSH_LO 29`, `U_NODE_HI_BASE 76`, `U_PUSH_HI 28`, `U_G9 48`, `U_G15 50`, `U_LEAF 38`, `U_CERT 62`. Blocks already charged at their actual count (`REP_BATCH_*`, `E_PUSH_PAIR`, `R1_14_LANE`, `L1_14_CHECK`, `L2_17_CHECK`) are unchanged. *`Y9_BATCH_7`, 91:* its 56-op Y9 path formed `D1.d1` as `(x12 XOR M32_P) + B_K` (2 ops); with the machine's `SUB` (Section 7) and the guarded constant `B_K = bcast7(((X11 - S11) mod 2^32) + 2^33)` it is `B_K - x12` (1 op): every lane of `x12` is below `2 * 2^32` (Section 7.2) and of `B_K` at least `2^33`, so no borrow crosses a lane, each lane's low 32 bits are `D1.d1`, and the lane stays below `3 * 2^32`, the bound of Section 7.2 (`frontline.py` checks lane by lane); the Y9 path is 55 ops and the block 91. `CM_MAX = 27,101,520` was derived with the larger weights and remains a valid per-call cap (Lemma CM), so `L_C` and the Bernstein term are kept.

**(b) Measurement** (participant, untrusted; protocol SHA-256 `4090f3369c1664e3ce47874d87c450405786239408e8aa3c5f0a7646bfe2d210`, fixed before the run; source SHA-256 `00386346dd9874e5c7669e29ea284b4e5bede71e8a6ade50ccc17554d9c999ec`, the declared `frontline.py` with the weights of (a), differing from the declared file of this package only in the six budget lines and the certificate exponent that the measurement feeds): `2^23 = 8,388,608` samples, sample `k` the organizer-format trial `walk(b"TA-main-v2-" + k, k)` of one fresh context with its 16-cluster sample (`1,024` outer steps); `0` halts and no mismatch other than `11062` planted-root diagnostics that found no root to plant within their search on every-8th trials (the solver recovered every root planted; a v1 run whose void rule counted these was stopped early and is not used); largest per-sample debit `668,626`. Each bound is mean + 4.75 SE over the independent samples (one-sided normal, about `1 - 10^-6`):

| Quantity | Sum over samples | Mean | SE | Mean + 4.75 SE |
| :--- | ---: | ---: | ---: | ---: |
| solver debit U_step per outer step | 18,700,375,900 | 2.1770102787 | 0.0022717693 | 2.1878011829 |
| E_lanes per outer step | 246,834,289 | 0.0287352932 | 0.0000079749 | 0.0287731738 |
| E14_lanes per outer step | 79,327,935 | 0.0092349871 | 0.0000027209 | 0.0092479112 |
| passes per outer step | 3,371,907 | 0.0003925416 | 0.0000002427 | 0.0003936947 |
| opened_64 per 64-cluster | 17,561,381 | 0.1308424845 | 0.0000213055 | 0.1309436856 |
| opened_32 per 32-half | 17,564,164 | 0.0654316097 | 0.0000178688 | 0.0655164864 |

These replace the multipliers of `H4'` (`opened_64`, `opened_32`, `E_lanes`, `E14_lanes`, `passes`; `M1_lanes` keeps its `1.022` bound, which the organizer trial does not observe) and `u_U_claim`: each budget is `ceil(count * bound) + cap * s_hoeff` with the bound as a rational `numerator / 10^12` rounded up (`frontline.py`: `TA_R64, TA_R32, TA_RE, TA_RE14, TA_RP, TA_UU`), and `m_C = ceil(TA_UU * RUN_STEPS / 10^12)`. The statements of `H4'` and `H5_exec` are otherwise unchanged; the rates agree with `PREREG_32_V3` of Section 9.2 within its clustered errors.

**Ledger.** `O64 = 10,833,248,180,341,270`, `O32 = 10,840,676,226,508,206`, `STRAD = 324,436,059,667,678`, `E = 152,351,850,787,700,204`, `E14 = 48,968,801,337,207,445`, `M1 = 2,838,692,906,251,863`, `PASS = 2,087,182,838,628,340`, `Y9_FL = 21,845,342,887,504,972`, `TW_FL = 10,922,671,443,752,486`; `WB = 12,628,192,492,606,663,308`, `W_CTX = 30,543,880`; `m_C = 11,584,046,934,648,941,988`, `t_bern = 40,620,378,874,896,882`, `CREDIT = 11,624,667,313,550,940,390`; fixed context work `(RUN_CONTEXTS + 1) * 25,180`; `S_ONCE`, `S_PREP`, `S_OUT` unchanged. **`N_TOTAL = 25,270,176,633,900,468,398`**; `430^100000 * 2^5570587 <= N_TOTAL^100000 < 430^100000 * 2^5570588` (checked in `frontline.py --selftest`): **`time_log2 = 55.70588`** (`8e73e8e8`: `55.77983`). Memory (`19.98869`), preprocessing (`36`), advice (`6` log2 bytes) and success probability (`>= 0.39`, the same tails) are unchanged; projected scalar `55.70588`.

## 11. Amendment TB: Refunds at the Solver's Early Exits

Base: amendment TA (submission `04dbec86`). A node of the joint solver debits its whole block at entry (`CREDIT -= 51` for `U_NODE_LO_BASE`, `CREDIT -= 76` for `U_NODE_HI_BASE`, Section 10) but leaves early, at the `AND ok,3; BRZ` of its listing (Section 7.3), when both children fail: a high node has then executed `1 + 10 + 11 + 4 + 5 + 10 + 9 = 50` of its 76 instructions (the `TJ3` filter, 19, and the dispatch, 7, are skipped), a low node `1 + 15 + 4 + 2 + 5 + 9 + 6 = 42` of its 51 (the dispatch, 9, is skipped). TB redirects each of these two `BRZ` to a two-instruction stub, `ADD CREDIT, CREDIT, refund; BR pop`, with refund `76 - 50 - 2 = 24` (high) and `51 - 42 - 2 = 7` (low): an exiting node is then debited exactly what it executes (52, 44). A third exit follows the `TJ3` filter of a high node (`ok &= m3; BRZ`) when it removes both children: the dispatch (7) is skipped and the stub refunds `7 - 2 = 5`, so such a node is debited 71, what it executes. Every other node is debited as before, and every executed instruction stays debited (Lemma ME). No node, push, root or certificate changes, and `CM_MAX` (a cap computed with the full block weights) remains valid. `frontline.py` refunds 24 or 7 exactly when a node's `TJ1`/`TJ2` mask `ok` is 0 (`R_HI_EXIT`, `R_LO_EXIT`) and 5 when a high node with `ok != 0` pushes no child (`R_HI_TJ3`); at depth 31 the machine exits already at the first `BRZ` when the `a20` filter removes both children, where `frontline.py` refunds only 5, so the metered debit never falls below the executed work. *u_U measured anew* (participant, untrusted; protocol SHA-256 `22a094f57a339b58e6eab6907cff96b426e46aca4bc5d5fb984109e93974ad78`, fixed before the run; source SHA-256 `a5a2dcb341be7826cbde3e8371fecb68a894fd148d6f0240b0e7ed507a38cdd7`, TA's declared program with the refunds, differing from this package's only in `TA_UU` and the certificate exponent): `2^23` organizer-format trials `walk(b"TB-main-v2-" + k, k)` (protocol v2; a complete v1 sample of the program without the third refund is superseded), one fresh context and `1,024` outer steps each; `0` halts, no mismatch other than `11034` planted-root "noplant" diagnostics; sum of debits `18,329,974,293`, sum of squares `401,977,217,766,189`, mean `2.1338898564` per outer step, SE `0.0022147212`, mean + 4.75 SE `2.1444097820`; `u_U = 2,144,409,782,024 / 10^12`. The event rates keep TA's bounds. **`N_TOTAL = 25,040,021,972,020,666,063`**; `430^100000 * 2^5569267 <= N_TOTAL^100000 < 430^100000 * 2^5569268`: **`time_log2 = 55.69268`** (TA `55.70588`); all else unchanged.
