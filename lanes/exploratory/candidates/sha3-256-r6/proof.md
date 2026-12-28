# 6-Round SHA3-256 Ordinary Collision in `2^102.86284` Compressions (`<= 1 MiB` RAM, `P >= 0.39`)

## 1. Claim and Complexity Vector

This package presents a full 256-bit ordinary collision attack on 6-round NIST FIPS-202 SHA3-256 (`sha3-256-r6-prefix-v1`, `collision-frontier-v5` cost model with `C(6) = 1,626` primitive operations per 2-block target evaluation, `hashsmash-scalar-tm-v1` score `time_log2 + max(0, memory_log2_bytes - 20)`). It claims no weakness in full 24-round SHA3-256.

| Claim Field | Value | Verified Bound / Margin |
| :--- | :--- | :--- |
| `time_log2` | **`102.86284`** | `log2((N_BUDGET + 15,000,000) / 1626) = 102.86283752 < 102.86284` (exact `25000`th-power integer certificate) |
| `memory_log2_bytes` | **`20`** | `959,700 B` static+stack (`966,656 B` 4-KiB ELF `PT_LOAD` union+stack; `80.00 KiB` below `1 MiB`) |
| `success_probability` | **`0.39`** | Directionally rounded 220-digit `Decimal` bound `P_F >= 0.39050000 > 0.39` (`0.38950000` at `F_trunc = 10^-3`; exact lower bound `0.39050000000000000000003031911699618...`) |
| `preprocessing_log2` | **`38`** | `2^48 / 1626 = 2^37.333 <= 2^38` compressions (pre-charged at entry inside `N_BUDGET`) |
| `nonuniform_advice_log2_bytes` | **`9`** | `400 B <= 512 B` (`LOCKED_dB1..LOCKED_dA4_PRIMARY`; auxiliary/Early-R2 tables self-derived at startup) |
| **Combined Scalar Score** | **`102.86284`** | `-0.38551` bits vs `103.24835` (`d512604a`) and `-1.02426` bits vs `103.88710` (`70c2235d`); `-0.01431` bits vs `102.87715` (`41c4cf3d`) |

## 2. Trail Algebra, First-Principles `A^(6)[0..3]` Entropy Proof, and 271-Byte Domain Embedding

Each step evaluates a deterministic salted 2-block 271-byte message `M_1(x, ctr) || M_2(x)` with the 256-bit walk state `x` placed verbatim in `M_1[0..31]` (`F_01 = 0` distinctness across walk states) and `M_2` padded with FIPS-202 `0x86` at byte `271`. The locked period-32 core (`LOCKED_dB1..LOCKED_dA4_PRIMARY`, `400 B` advice) satisfies:

- **Round 0–1:** Round 0 has `120` active rows, `40` passive rows, `m_d = 409`, `m_u = 101`, `10` capacity DDT conditions. Round 1 (`LOCKED_dB1 -> LOCKED_dA2 ^ dRC[1]`, `dRC[1] = 0x8082`) has `66` active rows, `94` passive rows, `w_1 = 141`.
- **Round 2:** `w_2 = 23` (`LOCKED_dA2 -> LOCKED_dA3 ^ dRC[2]`, `dRC[2] = 0x8000808a`), `144` degree-2 ANF equations (`polar0 = 3`, `eq#8` and `eq#18` flat-folded to `w_{2,rem} = 21`), plus self-derived 30-AND 6-equation symplectic Early-R2 filter.
- **Round 3:** `w_3 = 11` (`LOCKED_dA3 -> LOCKED_dA4 ^ dRC[3]`, `dRC[3] = 0x8000`) yielding `LOCKED_dA4_PRIMARY`. All 4 embedded `v6` `A^(3)` witnesses verify `dB1 = LOCKED_dB1`, `dA2 = LOCKED_dA2`, `dA3 = LOCKED_dA3` directly in `verify_r6.py`, and both messages of `dp_pair_12b` (`r6_v6_final --demo-prefix 12 20261228`, `evals = 63`) verify `dB1 = LOCKED_dB1`, `dA2 = LOCKED_dA2`.
- **Round 4–5 Exact First-Principles `A^(6)[0..3]` Entropy Theorem** (derived from zero hardcoded constants in `verify_r6.py:derive_trail_and_a6_entropy()`):
  1. `L_4(LOCKED_dA4_PRIMARY)` activates exactly `4` Round-4 rows `[(1,24,2),(2,24,2),(4,11,4),(4,16,1)]` (`c_prod = 1/256`, `p_max(R4) = 1/256`, `256` output transitions -> `64` distinct `dB^(5)[y=0]` patterns, each probability `1/64`, after `dRC[4] = 0x808b`).
  2. **Surjective Independence Lemma:** The `4` active Round-4 rows touch `20` lower-half bits of `A^(5)`. The linear layer `L_5` restricted to the remaining `780` untouched lower-half bits of `A^(5)` has **exact GF(2) rank `160 / 160`** onto `B^(5)[y=0]_lo` (`5 x 32 = 160` bits). Hence, under uniform `A^(4)_lo` conditioned on `dA^(4) = LOCKED_dA4_PRIMARY`, `B^(5)[y=0]_lo` is **strictly uniform on `{0,1}^160` and strictly independent of `dB^(5)[y=0]`**.
  3. **Exact Connected-Component Factorization:** Out of `32` slices in row `y=0`, `11` are inactive (exact factor `2^-44`, `16^11` support), `9` are fixed active (`z in {0,1,3,13,15,18,19,27,31}`, giving `max_p = 2^-40`, `sum p^2 = 2^-42 * (3/4)^3 * (11/16)^2` -> exact per-slice factors computed in `Fraction`), and `12` varying slices partition via BFS into `5` independent components: `[4,7]` (`max_p=2^-9, sum_p2=15/16384`), `[12,22]` (`2^-9, 7/8192`), `[14,24]` (`2^-9, 1/1024`), `[23,26]` (`2^-9, 97/65536`), and `[6,16,28,30]` (`2^-18, 4571/4294967296`).
  4. **Exact Results (`dRC[5] = 0x80000001` is a bijective XOR on outputs):**
     - `p_coll = sum_y P(y)^2 = 152097259545 / 2^183` => **`H_2 = -log2(p_coll) = 145.853796797104650` bits** (exact match to `145.853796797105` rounded up for `M_eff_hi`).
     - **`p_max = max_y P(y) = 1 / 2^138`** (`4.077` bits tighter than the earlier conservative `2^-133.923` bound).
     - Exact support `|supp| = 574,492,595,939,800,507,892,673,431,596,722,382,794,915,840` (`~2^148.687124`). Analytically, `dA^(6)[0..3]` has **`73` fixed-0 bits**, **`10` fixed-1 bits**, and a **`43`-dim affine span** (`171`-dim full `A^(6)[0..3]` affine span; legacy shorthand "`W_166`" in comments/lineage referred to the constrained output manifold).

### 2.1 Constructive Generation of the `400 B` Locked Kernel (`<= 2^48` Word Operations)

`LOCKED_dB1..LOCKED_dA4_PRIMARY` (`400 B <= 512 B` advice) is constructively generated with zero prior trail advice by a deterministic three-stage backward search verified in `experiments/verify_r6.py:verify_advice_construction()` (and independently counted across the full `R3`/`R2` spaces):

1. **Stage 1 (`R3`, `dA^(3) -> dA^(4)`):** `dA^(3)` is a `6`-bit (`3`-column-pair) CP-kernel (`cp_hw = 0`) and `dA^(4)` is a `4`-bit (`2`-column-pair) CP-kernel (`cp_hw = 0`, `w_3 = 11`). To cancel `dRC[3] = 0x8000` at `(x=0, y=0, z=15)`, at least one pair must activate slice `z = 15`: `nf_y0 = 20` choices hit row `(y=0, z=15)` (`25,249,540` total triples, yielding `416,555` bound survivors and **exactly `4` exact CP-kernel survivors** with `w_3 <= 11`, all having `w_3 = 11`, `R2_act = 9`, `R2_minw = 18`); even conservatively permitting parity cancellation from any row `y' in 0..4` (`nf_any = 100`) gives `100 * C(1599, 2) = 127,760,100` triples. At `512` word ops/triple, Stage 1 costs **`<= 65,413,171,200` (`~2^35.93`)** word ops.
2. **Stage 2 (`R2`, `dA^(3) ^ dRC[2] -> dB^(2) -> dA^(2)`):** For every `R3` survivor, exact reverse-DDT DP counts **`330,313`** preimages `dB^(2)` with `w_2 <= 23` across the `9` active rows (`min_w = 18`). Evaluating `dA^(2) = L_32^-1(dB^(2))` (via the self-derived `theta_32^-1` circulant) and filtering by `min_w_1(dA^(2) ^ dRC[1]) <= 150` leaves **`LOCKED_dA2` as the unique survivor across all `4` `R3` kernels** (`1` of `1,321,252` preimages; the other `3` kernels have `0` preimages with `min_w_1 <= 150`). At `2,048` word ops/preimage, Stage 2 costs **`<= 2,705,924,096` (`~2^31.33`)** word ops.
3. **Stage 3 (`R1`, `dA^(2) ^ dRC[1] -> dB^(1) -> dA^(1)`):** On the unique `LOCKED_dA2 ^ dRC[1]` (`66` active rows, `min_w_1 = 138`), exact reverse-DDT DP counts **all `25,896,438,500` (`~2^34.59`)** valid preimages `dB^(1)` with `w_1 <= 141` (no row-flip cap). `LOCKED_DB1` matches the pure minimum-weight preimage `db1_min` on `62/66` rows (`64/66` min-weight), raising Round-0 passive rows from `9 -> 40` (`hw(dA^(1)): 376 -> 277`). Evaluating all `25,896,438,500` preimages at a conservative `2,048` word ops/preimage (even `4,096` gives `1.06e14 < 2^48`) costs **`<= 53,035,906,048,000` (`~2^45.59`)** word ops.

**Total constructive bound (incl. `2^24` setup):** **`53,104,041,920,512` (`~2^45.59`) `<< 2^48 = 281,474,976,710,656`** (**`5.30x` margin below the pre-charged `2^48` allowance**, which itself is `< 2^38` target compressions). Even if a loose `2^56` preprocessing bound were charged, `2^56 / N_BUDGET = 4.81e-18`, leaving `time_log2 = 102.86284` unchanged.

## 3. Algorithmic Advances in `v6` (`sha3_r6_vow_v6.c`)

Ported cleanly onto `70c2235d` (`sha3_r6_vow_v4.c`, `103.88710`) incorporating the four documented Phase-2 techniques from `d512604a` (`sha3_r6_vow_v5.c`, `103.24835`), `v6` adds five verified improvements while keeping honest `>= 1.27x` self-charging and `<= 1 MiB` RAM:

1. **Markowitz Min-Column-Weight `MD` Pivoting (`md = 1`)**: Exact 8-word column bitset `g_md_col[670][8]` + `g_md_col_wt[670]` with weight-1 early exit cuts `md` fill-in to `avg_elim = 8.6` (`19.5%` zero-elim pivots), paired with incremental `row_surv` `chi_5`, deferred VSIDS, binary watch list, and fast-fail propagator order.
2. **Fused `n_out = 3` (`eval_fv = 11`) + `n_out = 4` Leaf Elimination, Cross-`ext` `R_a[0..3]` Cache, and Dead-Slice Skip**: Extends fused 2-quad/1-quad elimination to `n_out = 3`, caches `Ra[0..3]` across `ext` slices (`614,912,949` hits on `N=256`), and skips zero `alive_a` slices (`9.14%` skipped on `qc >= 3`).
3. **High-Amortization `W = 128` DC-PAS (`try = 16`, `pas_cosets = 256`, `fam_hit_cap = 262,144`, `sub_lin_bad >= 16`)**: Safe generators average `21.12` per basis, amortizing `W = 128` Stage-1 DC-PAS bases over `67.1M` hits/basis (`64` independent bases / `16,384` distinct cosets per `2^32`-hit step), with `VOW_FAM_HIT_CAP_FULL = 262,144` enforced inside `F_6cpC_step_ex` for `demo_mode == 0`.
4. **Re-Balanced Phase-1 Stopping Budget (`p1_budget = 2.5e11`, `C_th = 400`, `r0f_min = 210`)**: Selected on disjoint dev seeds `9700100..9700131` prior to freezing and running virgin `N = 256` calibration.
5. **Conservative Self-Charging Hardening**: Random-coset fallback scan charges `16 + 8 * n_seen_q1m` scalar ops; `ops_add` charges `+24` hot / `+52` slow vs `13`/`41` insns, `ops_refresh_limit` `+80` vs `47`, `ops_check_ge` `+24` + `ops_add` vs `14`.

## 4. Virgin `N = 256` Self-Charging Calibration & Freestanding Audit

Participant-executed calibration (no external post-commit nonce) on virgin seeds `sid = 9900000..9900255` (disjoint from all tuning seeds and prior `9800000..9800255`), compiled defaults frozen before execution (only derived budget macros `VOW_N_BUDGET_FULL_HI/LO` and `VOW_S_CAP_FULL` patched afterward, with seed `9900000` verified bit-for-bit identical):

- Live `R01` hits: **`4,294,967,296`** (`2^32`) across `34,451` cosets (`134.57`/seed); `LOCKED_dA3`: **`2052`** vs **`2048.00`** expected (`+0.09 sigma`), `bad = [0, 0, 0]`.
- Live 64-bit scalar Keccak oracle (`ver = 1`, `9900000..9900015`): **`268,435,456`** verified hits, **`ver1_bad = 0`**.
- Raw rows SHA-256 (all 256 `[sid, p1_ops, p2_ops, hits, da3_hits]` embedded and replayed inside `experiments/verify_r6.py`): `30d89dd48ef4a5c07012b31394504ba32a87fd1b4526dc2bc92262e76f0f4717`.
- Means: `P1 = 2.902729e+11`, `P2 = 298.219` ops/hit (`fam=21.79, dfs=10.53, leaf=218.64, r2=47.26`, `w256_frac=0.3533`), step exact = **`1,571,114,325,455.47`** (compact `1,571,114,325,554.63`), `SD = 674,587,728,638.56`, `SE = 42,161,733,039.91`, **`CV = 0.429369`**, `max/mean = 3.045x`.
- One-sided 99% UCBs: Student-$t_{255}$ (`2.34106`) = `1,669,817,474,878.45`; `MT19937(20261228)` bootstrap `10k` = `1,671,010,399,381.46`, `50k` = `1,673,220,047,906.38`.
- Governing `mu_cap = 1,673,220,047,907`, `S_CAP = 512 * mu_cap = 856,688,664,528,384`, `N_BUDGET = (1001 * E_tot * mu_cap) // 1000 + 283,158,704,390,689 = 14994088600096998825927731445003131 < 2^128` (`E_tot = 8,952,265,130,544,833,807,987 = 2^72.922743`, minimal integer with `P_F >= 0.3905`). **Budget-cushion tightening (`1.005x -> 1.001x`, self-contained):** per-step cost `Y_i` is hard-capped by the self-charging `S_CAP = 512 * mu_cap` stop (`scap = 1` in `FULL_CHECK`), so over `n = E_tot` i.i.d. steps Hoeffding gives `Pr[sum_i Y_i > (1 + eps) * n * mu_cap] <= exp(-2 * n * eps^2 / 512^2)`; at `eps = 0.001` the exponent is `-6.83e10`, so the cushion only needs to cover the one-sided 99% UCB on the mean itself and `1.001x` is as binding as `1.005x` (which gave `exp(-1.71e12)`), neither term being the governing uncertainty.
- Exact integer power cert: `(N_BUDGET + 15,000,000)^25000 < 1626^25000 * 2^2571571` (`prev_grid_fails = True`).

| Cohort (`64` seeds) | Mean Step Cost | `dA3` / Expected |
| :--- | :---: | :---: |
| `9900000..9900063` | `1,517,759,597,980` | `539` / `512` |
| `9900064..9900127` | `1,541,277,069,053` | `540` / `512` |
| `9900128..9900191` | `1,617,357,272,932` | `478` / `512` |
| `9900192..9900255` | `1,608,063,361,856` | `495` / `512` |

Freestanding `-Os` audit (`sha3_r6_vow_v6.c`, `361,386 B`, `5,098` lines, SHA-256 `2784615f3990cc6da96488950792d199ae8a33747b63c6bd45160174391911cd`; identical to `41c4cf3d` except the four documentation macros `VOW_E_FULL_HI/LO` and `VOW_N_BUDGET_FULL_HI/LO`): `0` warnings, `0` unresolved externs, `0` forbidden variable ops (`163` immediate `imul`), `120` bounded `.su` frames. Static `893,532 B` (`text=129,820, data=80, bss=763,632`) + stack `66,168 B` (`61,296` acyclic + `21 x 232` `dfs_halfgap`) = `959,700 B` raw, **`966,656 B`** 4-KiB `PT_LOAD` union+stack (`80.00 KiB` below `1 MiB`). Path: `sha3_r6_vow_solve(496) -> vow_step_once(96) -> F_6cpC_step_ex(1392) -> phase2_scan_families(38960) -> dc_solve_eq5.constprop.0.isra.0(18080) -> load_rows_to_st_lo_bs.constprop.0.isra.0(2160) -> transpose64x256.isra.0(56)`. `KAT_24R: PASS (act=120 pas=40 cap_conds=10 md=409 mu=101 r1_eqs=141 polar0=3)`; `TRAIL_PARAMS: act=120 pas=40 db_vars=600 vars=1200 cap_conds=10 md=409 mu=101 r1_eqs=141 polar0=3; ORACLE_HITS : r01_hits=1028 r2_flushes=2 bad=[da2=0 eq8=0 bs=0]; FULL_CHECK: kat=1 det=1 scap=1 nbud=1 bad=0`.

## 5. Heuristics (`H1`, `H2`), Sensitivity, and Scope

1. **`H1-random-function-model` (`score-critical`)**: Models the salted 271-byte deterministic walk `F_6cpC` into the constrained `A^(6)[0..3]` output distribution (derived exact rationals `p_coll = 152097259545/2^183`, `H_2 = 145.853796797104650` bits, `p_max = 1/2^138`, `160/160` `L_5` rank proof, `171`-dim affine span) and disjoint 66-bit DP predicate (`m[2]&3 == 0 && m[1] < 320`; slot `m[0]&65535`; tag30 `m[3]&0x3FFFFFFF`) by the lazy random-function comparator `F`. Supported structurally and empirically in `verify_r6.py` by: (a) first-principles exact derivation of `p_coll`/`p_max`, (b) full `R1..R3` trail checks on `4` `v6` `A^(3)` witnesses and `R1..R2` on `v6`'s `dp_pair_12b`, (c) `512` real 64-bit `R4 -> R5 -> A^(6)[0..3]` manifold checks (`73` fixed-0, `10` fixed-1, `43`-dim diff span, `>= 60/64` `dB^(5)` patterns), (d) `64` runs of the exact ported `v6` packed-48-bit-slot VOW DP controller directly over the `R4 -> R5 -> A^(6)[0..3]` manifold, and (e) `2 x 256` runs of the same ported `v6` packed-48-bit-slot DP controller on salted 271-byte 12-bit projected collisions.
2. **`H2-r2-r3-independence` (`score-critical`)**: Extrapolates `S_CAP` from `N = 256` virgin `16,777,216`-hit calibrations (`4.29B` `R01` hits, `2,048` expected `dA3` hits) assuming conditional `2^-32` survival across `21 + 11` Round-2/3 conditions and anchor-yield concentration across `2^72.922743` steps.

| Sensitivity Scenario | Impact |
| :--- | :--- |
| `F_trunc = 10^-3` | `P_F >= 0.38950000` (`-0.00100000`; the exact `220`-digit lower bound `0.39050000 > 0.39` governs the claim) |
| `H_2 + 0.02` / `+0.10` / `+0.50` bits (adverse larger `M_eff`) | `P_F >= 0.38632917` / `0.36994208` / `0.29532951` |
| Step cost `+2%` / `+5%` | `time_log2 = 102.89141` / `102.93323` |
| `dA3` observed vs Poisson | `2052` vs `2048.0` (`+0.09 sigma`, 99% CI `[1931, 2165]`) |

**Scope & Provenance Note**: Participant-run calibration carries no external post-commit nonce. Pure-stdlib `experiments/verify_r6.py` cannot invert `R0..R2` per step inside the `20s` container timeout, so full `2^72.922743`-step uniformity of `A^(4)_lo` across `F_6cpC` (beyond the `R1..R3` witness checks, `R4->R5` exact entropy theorem, `512` manifold samples, `64` manifold DP walks, and `2 x 256` ported `v6` DP controller runs) remains the residual premise of `H1`/`H2`.

## Appendix A. 220-Digit Directionally Rounded VOW Success Certificate

```json
{
  "alpha": "0.67138671875",
  "e_probe_knuth": "5.13020031837219",
  "e_tot": "8952265130544833807987",
  "e_tot_log2": "72.922743",
  "e_walk": "8938430072489551644273",
  "e_walk_log2": "72.920511",
  "f_cap_hi": "1.343870e-134",
  "f_lrc_hi": "8.037504e-5",
  "f_pmax_hi": "2.580484e-20",
  "f_round_hi": "8.673617e-19",
  "f_tag30_hi": "2.102263e-4",
  "h2_derived_bits": "145.853796797104650",
  "lam_lo": "0.5015143054155986296163",
  "m_eff_hi_prefix": "80606082999804721214425061764859383870300705.209",
  "margin_above_039": "0.00409652",
  "mu_dp": "38995.171419476628216216340656",
  "p_coll_exact_pow2_den": 183,
  "p_coll_rational": "152097259545/12259964326927110866866776217202473468949912977468817408",
  "p_cov_lo": "0.390790125437647122086215145462713680793109630129654886184613023367325963439244411110150998720547109445658018572802613272624865757634672877126700410985012397352927513698481814411992342834094378219928",
  "p_f_at_ftrunc_1e3": "0.38950000",
  "p_f_lower_200d": "0.390500000000000000000030319116996180232485452750573498128431680291752410663000415502017537801150973103047373285151020440511751023663713326918733210642513163696313533481530024158928822379243284947668",
  "p_f_lower_short": "0.39050000",
  "p_max_rational": "1/348449143727040986586495598010130648530944",
  "pmax_derived_log2": "-138.000000",
  "rounding_note": "220-digit Decimal outward directional rounding from exact derived rationals p_coll=152097259545/2^183 and p_max=1/2^138 (ROUND_FLOOR on mu_dp_lo, lam_lo, p_cov, r_lo, kl_lo, th_lrc_lo, 1-alpha, p_f; ROUND_CEILING on mu_dp_hi, m_eff_hi, exp(-lam_lo), f_cap, f_lrc, alpha, e_probe, f_tag30, f_pmax, f_round, f_sum) plus 1e-200 transcendental guards.",
  "theta_bits": 66,
  "theta_num": 320
}
```

## Appendix B. Complete Freestanding C99 Source (`sha3_r6_vow_v6.c`)

```c
#include <stdint.h>
#include <stddef.h>
#ifndef FREESTANDING_BUILD
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#if defined(__AVX2__)
#include <immintrin.h>
#endif
#else
void *memset(void *dst, int c, size_t n) {
 unsigned char *p = (unsigned char *)dst;
 unsigned char v = (unsigned char)c;
 for (size_t i = 0; i < n; i++) p[i] = v;
 return dst;
}
void *memcpy(void *dst, const void *src, size_t n) {
 unsigned char *d = (unsigned char *)dst;
 const unsigned char *s = (const unsigned char *)src;
 for (size_t i = 0; i < n; i++) d[i] = s[i];
 return dst;
}
int memcmp(const void *a, const void *b, size_t n) {
 const unsigned char *pa = (const unsigned char *)a;
 const unsigned char *pb = (const unsigned char *)b;
 for (size_t i = 0; i < n; i++) {
  if (pa[i] != pb[i]) return (int)pa[i] - (int)pb[i];
 }
 return 0;
}
#endif
/* ==================== 1. Audited 128-Bit Primitive Op Counter (collision-frontier-v5) ==================== */
#ifndef COUNT_OPS
#define COUNT_OPS 1
#endif
#define C6_REF_OPS 1626ULL
#define OPCAT_INIT   0
#define OPCAT_P1     1
#define OPCAT_FAM    2
#define OPCAT_DFS    3
#define OPCAT_LEAF   4
#define OPCAT_R2     5
#define OPCAT_KECCAK 6
#define OPCAT_DP     7
#define OPCAT_MAX    8
typedef struct { uint64_t lo, hi; } U128;
static inline int u128_ge(U128 a, U128 b) { return (a.hi > b.hi) || (a.hi == b.hi && a.lo >= b.lo); }
static inline U128 u128_add64_sat(U128 a, uint64_t d) { U128 r; r.lo = a.lo + d;
uint64_t carry = (r.lo < a.lo) ? 1ULL : 0ULL; if (carry && a.hi == ~0ULL) { r.lo = ~0ULL; r.hi = ~0ULL; return r; }
r.hi = a.hi + carry; return r; }
static inline U128 u128_min(U128 a, U128 b) { return u128_ge(a, b) ? b : a; }
static inline U128 u128_sub64_zero(U128 a, uint64_t d) { U128 r;
if (a.hi == 0ULL && a.lo <= d) { r.lo = 0ULL; r.hi = 0ULL; return r; }
r.lo = a.lo - d; r.hi = a.hi - ((a.lo < d) ? 1ULL : 0ULL); return r; }
#define VOW_BUDGET_GUARD_OPS 15000000ULL
static inline uint64_t sh_mul_u64(uint64_t a, uint64_t b) { uint64_t r = 0ULL; volatile uint64_t vb = b;
uint64_t cur = vb; while (cur) { volatile uint64_t vr = r;
if (cur & 1ULL) r = vr + a;
a <<= 1; cur >>= 1; } return r; }
static U128 g_ops_total;
static U128 g_ops_budget = { ~0ULL, ~0ULL };
static U128 g_ops_step_stop = { ~0ULL, ~0ULL };
static U128 g_ops_active_limit = { ~0ULL, ~0ULL };
static int g_budget_exceeded;
static int g_step_cap_hit;
static int g_ops_limit_hit;
#ifndef FREESTANDING_BUILD
static uint64_t g_ops_cat[OPCAT_MAX];
static uint64_t g_ops_w256_cat[OPCAT_MAX];
#endif
#define OPS_ADD_SELF_COST     24ULL
#define OPS_ADD_SLOW_COST     28ULL
#define OPS_REFRESH_SELF_COST 80ULL
#define OPS_CHECK_SELF_COST   24ULL
static inline void ops_refresh_limit(void) {
#if COUNT_OPS
uint64_t old = g_ops_total.lo; g_ops_total.lo = old + OPS_REFRESH_SELF_COST;
if (g_ops_total.lo < old) g_ops_total.hi++;
#ifndef FREESTANDING_BUILD
g_ops_cat[OPCAT_DP] += OPS_REFRESH_SELF_COST;
#endif
#endif
g_ops_active_limit = u128_min(g_ops_budget, g_ops_step_stop);
g_budget_exceeded = u128_ge(g_ops_total, g_ops_budget) ? 1 : 0;
g_step_cap_hit = u128_ge(g_ops_total, g_ops_step_stop) ? 1 : 0;
g_ops_limit_hit = (g_budget_exceeded || g_step_cap_hit) ? 1 : 0; }
static inline void ops_add(int cat, uint64_t ops, uint64_t w256) {
#if COUNT_OPS
uint64_t inc = ops + OPS_ADD_SELF_COST; uint64_t old = g_ops_total.lo; g_ops_total.lo = old + inc;
if (g_ops_total.lo < old) g_ops_total.hi++;
if (g_ops_total.hi > g_ops_active_limit.hi ||
(g_ops_total.hi == g_ops_active_limit.hi && g_ops_total.lo >= g_ops_active_limit.lo)) {
uint64_t old2 = g_ops_total.lo; g_ops_total.lo = old2 + OPS_ADD_SLOW_COST;
if (g_ops_total.lo < old2) g_ops_total.hi++;
inc += OPS_ADD_SLOW_COST; g_ops_limit_hit = 1; if (g_ops_total.hi > g_ops_budget.hi ||
(g_ops_total.hi == g_ops_budget.hi && g_ops_total.lo >= g_ops_budget.lo)) { g_budget_exceeded = 1; }
if (g_ops_total.hi > g_ops_step_stop.hi ||
(g_ops_total.hi == g_ops_step_stop.hi && g_ops_total.lo >= g_ops_step_stop.lo)) { g_step_cap_hit = 1; } }
#ifndef FREESTANDING_BUILD
g_ops_cat[cat] += inc; g_ops_w256_cat[cat] += w256;
#else
(void)cat; (void)w256;
#endif
#else
(void)cat; (void)ops; (void)w256;
#endif
}
static inline int ops_check_ge(int cat, U128 lim) { ops_add(cat, OPS_CHECK_SELF_COST, 0ULL);
return u128_ge(g_ops_total, lim); }
typedef struct { uint64_t keccak_6r; uint64_t r0_solves_sat; uint64_t r0_solves_unsat; uint64_t r0_solves_limit;
uint64_t r0_cap_checks; uint64_t r0_null_builds; uint64_t r0_probes; uint64_t hg_fams; uint64_t hg_fams_pas_fail;
uint64_t hg_fams_lin_bad; uint64_t hg_fams_gap_skip; uint64_t deg2_lin_found; uint64_t hc_quads_stripped;
uint64_t deg2_unsat; uint64_t dc_calls; uint64_t dc_flips; uint64_t dc_deff_gain; uint64_t er2_flushes;
uint64_t er2_in_hits; uint64_t er2_out_hits; uint64_t hg_dfs_nodes; uint64_t hg_leaves; uint64_t hg_r01_hits;
uint64_t r2_bs256_flushes; uint64_t r2_dA3_hits; uint64_t r3_dA4_hits; uint64_t bad_da2; uint64_t bad_eq8;
uint64_t bad_r2_bs256; uint64_t dp_inserts; uint64_t dp_probes; uint64_t anc_rotations; uint64_t step_caps_hit;
} SolverStats;
static SolverStats g_stats;
#ifndef FREESTANDING_BUILD
static uint64_t g_v5_safe_gen_sum = 0, g_v5_safe_gen_cnt = 0, g_v5_sub_lin_bad_breaks = 0;
static uint64_t g_v5_leaf_fv_hist[16];
static uint64_t g_v5_fused_2q_r0 = 0, g_v5_fused_2q_rn = 0, g_v5_fused_1q_r0 = 0, g_v5_fused_1q_rn = 0;
static uint64_t g_v5_ra_cache_hits = 0, g_v5_er2_inval = 0, g_v5_dskip_cnt = 0, g_v5_dskip_tot = 0;
static uint64_t g_v5_dc_early_exit = 0, g_v5_dc_stage1_runs = 0, g_v5_dc_stage2_runs = 0;
static uint64_t g_p1_calls = 0, g_p1_confl = 0;
static uint64_t g_md_piv_tot = 0, g_md_elim_tot = 0, g_md_piv_zero = 0;
static uint64_t g_mu_piv_tot = 0, g_mu_elim_tot = 0, g_mu_piv_zero = 0;
#endif
static const uint8_t MOD5[32] = { 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1,2,3,4, 0,1
};
static const uint8_t MUL5[8] = { 0, 5, 10, 15, 20, 0, 0, 0 };
static uint8_t g_msb8[256];
static uint8_t g_lsb8[256];
static uint8_t g_par8[256];
static uint8_t g_pop8[256];
static inline uint64_t pure_rotl64(uint64_t v, unsigned r) { r &= 63U; return r ? ((v << r) | (v >> (64U - r))) : v; }
static inline uint32_t pure_rotl32(uint32_t v, unsigned r) { r &= 31U; return r ? ((v << r) | (v >> (32U - r))) : v; }
static inline int pure_parity64(uint64_t x) {
#ifndef FREESTANDING_BUILD
return __builtin_parityll(x);
#else
x ^= x >> 32; x ^= x >> 16; x ^= x >> 8; return (int)g_par8[x & 255ULL];
#endif
}
static inline int pure_parity32(uint32_t x) {
#ifndef FREESTANDING_BUILD
return __builtin_parity(x);
#else
x ^= x >> 16; x ^= x >> 8; return (int)g_par8[x & 255U];
#endif
}
static inline int fast_par24(uint32_t x) {
#ifndef FREESTANDING_BUILD
return __builtin_parity(x);
#else
x ^= x >> 8; x ^= x >> 16; return (int)g_par8[x & 255U];
#endif
}
static inline int pure_popcnt32(uint32_t x) {
#ifndef FREESTANDING_BUILD
return __builtin_popcount(x);
#else
return (int)g_pop8[x & 255U] + (int)g_pop8[(x >> 8) & 255U]
+ (int)g_pop8[(x >> 16) & 255U] + (int)g_pop8[x >> 24];
#endif
}
static inline int pure_popcnt64(uint64_t x) {
#ifndef FREESTANDING_BUILD
return __builtin_popcountll(x);
#else
return pure_popcnt32((uint32_t)(x & 0xFFFFFFFFULL)) + pure_popcnt32((uint32_t)(x >> 32));
#endif
}
static inline int pure_msb32(uint32_t x) {
#ifndef FREESTANDING_BUILD
return x ? (31 - __builtin_clz(x)) : 0;
#else
if (x >> 24) return 24 + (int)g_msb8[x >> 24];
if (x >> 16) return 16 + (int)g_msb8[(x >> 16) & 255U];
if (x >> 8) return 8 + (int)g_msb8[(x >> 8) & 255U];
return (int)g_msb8[x & 255U];
#endif
}
static inline int pure_msb64(uint64_t x) {
#ifndef FREESTANDING_BUILD
return x ? (63 - __builtin_clzll(x)) : 0;
#else
int r = 0; if (x >> 32) { x >>= 32; r += 32; }
if (x >> 16) { x >>= 16; r += 16; }
if (x >> 8) { x >>= 8; r += 8; }
return r + (int)g_msb8[x];
#endif
}
static inline int pure_lsb32(uint32_t x) {
#ifndef FREESTANDING_BUILD
return x ? __builtin_ctz(x) : 0;
#else
if (x & 0xFFU) return (int)g_lsb8[x & 0xFFU];
if (x & 0xFF00U) return 8 + (int)g_lsb8[(x >> 8) & 0xFFU];
if (x & 0xFF0000U) return 16 + (int)g_lsb8[(x >> 16) & 0xFFU];
return 24 + (int)g_lsb8[x >> 24];
#endif
}
static inline int pure_lsb64(uint64_t x) {
#ifndef FREESTANDING_BUILD
return x ? __builtin_ctzll(x) : 0;
#else
int r = 0; if ((x & 0x00000000FFFFFFFFULL) == 0ULL) { x >>= 32; r += 32; }
if ((x & 0x000000000000FFFFULL) == 0ULL) { x >>= 16; r += 16; }
if ((x & 0x00000000000000FFULL) == 0ULL) { x >>= 8; r += 8; }
return r + (int)g_lsb8[x & 0xFFULL];
#endif
}
typedef struct { uint64_t lo, hi; } QMask128;
static inline QMask128 qm_zero(void) { QMask128 q = {0ULL, 0ULL}; return q; }
static inline int qm_is_zero(QMask128 q) { return (q.lo | q.hi) == 0ULL; }
static inline int qm_is_single(QMask128 q) { if (q.lo && q.hi) return 0;
uint64_t x = q.lo | q.hi; return x != 0ULL && (x & (x - 1ULL)) == 0ULL; }
static inline void qm_set(QMask128 *q, int b) { if (b < 64) q->lo |= (1ULL << b);
else q->hi |= (1ULL << (b - 64)); }
static inline int qm_get(QMask128 q, int b) {
return (b < 64) ? (int)((q.lo >> b) & 1ULL) : (int)((q.hi >> (b - 64)) & 1ULL); }
static inline QMask128 qm_xor(QMask128 a, QMask128 b) { QMask128 r = { a.lo ^ b.lo, a.hi ^ b.hi }; return r; }
static inline QMask128 qm_andnot(QMask128 a, QMask128 b) { QMask128 r = { a.lo & (~b.lo), a.hi & (~b.hi) }; return r;
}
static inline int qm_lsb(QMask128 q) { if (q.lo) return pure_lsb64(q.lo);
return 64 + pure_lsb64(q.hi); }
static inline int qm_msb(QMask128 q) { if (q.hi) return 64 + pure_msb64(q.hi);
if (q.lo) return pure_msb64(q.lo);
return -1; }
static inline int qm_pop_lsb(QMask128 *q) { if (q->lo) { int b = pure_lsb64(q->lo);
q->lo &= q->lo - 1ULL; return b; } int b = pure_lsb64(q->hi); q->hi &= q->hi - 1ULL; return 64 + b; }
static inline int qm_popcnt(QMask128 q) { return pure_popcnt64(q.lo) + pure_popcnt64(q.hi); }
static int init_popcnt8(uint32_t x) { int c = 0; for (int i = 0; i < 8; i++) c += (int)((x >> i) & 1U);
return c; }
static void init_byte_luts(void) { g_msb8[0] = 0; g_lsb8[0] = 0; g_par8[0] = 0; g_pop8[0] = 0;
for (int v = 1; v < 256; v++) { int pc = init_popcnt8((uint32_t)v);
g_pop8[v] = (uint8_t)pc; g_par8[v] = (uint8_t)(pc & 1); int msb = 7; while (msb > 0 && !((v >> msb) & 1)) msb--;
g_msb8[v] = (uint8_t)msb; int lsb = 0; while (lsb < 7 && !((v >> lsb) & 1)) lsb++;
g_lsb8[v] = (uint8_t)lsb; } ops_add(OPCAT_INIT, 4096ULL, 0ULL); }
static inline void divmod5_u16(int v, int *q_out, int *r_out) { int q = 0; if (v >= 1280) { v -= 1280; q += 256; }
if (v >= 640) { v -= 640; q += 128; }
if (v >= 320) { v -= 320; q += 64; }
if (v >= 160) { v -= 160; q += 32; }
if (v >= 80) { v -= 80; q += 16; }
if (v >= 40) { v -= 40; q += 8; }
if (v >= 20) { v -= 20; q += 4; }
if (v >= 10) { v -= 10; q += 2; }
if (v >= 5) { v -= 5; q += 1; }
*q_out = q;
*r_out = v;
}
typedef struct { uint64_t s[4]; } PureRng;
static inline uint64_t pure_rng_next(PureRng *r, int cat) {
uint64_t res = pure_rotl64(r->s[0] + r->s[3], 23U) + r->s[0]; uint64_t t = r->s[1] << 17; r->s[2] ^= r->s[0];
r->s[3] ^= r->s[1]; r->s[1] ^= r->s[2]; r->s[0] ^= r->s[3]; r->s[2] ^= t; r->s[3] = pure_rotl64(r->s[3], 45U);
ops_add(cat, 22ULL, 0ULL); return res; }
static inline int pure_rng_mod(PureRng *r, int n, int cat) { if (n <= 1) { ops_add(cat, 2ULL, 0ULL); return 0; }
uint32_t m = (uint32_t)(n - 1); m |= m >> 1; m |= m >> 2; m |= m >> 4; m |= m >> 8; ops_add(cat, 11ULL, 0ULL);
while (1) { if (g_ops_limit_hit) return 0;
uint32_t v = (uint32_t)(pure_rng_next(r, cat) & (uint64_t)m); ops_add(cat, 3ULL, 0ULL); if ((int)v < n) return (int)v;
} }
/* ==================== 2. Canonical FIPS-202 Keccak-f[1600] & Locked 6cp_C -> 4cp_A4 Trail ==================== */
static const uint64_t KECCAK_RC[24] = { 0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL,
0x8000000080008000ULL, 0x000000000000808BULL, 0x0000000080000001ULL,
0x8000000080008081ULL, 0x8000000000008009ULL, 0x000000000000008AULL,
0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL,
0x8000000000008003ULL, 0x8000000000008002ULL, 0x8000000000000080ULL,
0x000000000000800AULL, 0x800000008000000AULL, 0x8000000080008081ULL,
0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL, };
static const uint8_t KECCAK_RHO[25] = { 0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45, 15, 21, 8,
18, 2, 61, 56, 14, };
static const uint8_t KECCAK_PI_DST[25] = { 0, 10, 20, 5, 15, 16, 1, 11, 21, 6, 7, 17, 2, 12, 22, 23, 8, 18, 3, 13,
14, 24, 9, 19, 4, };
static const uint8_t KECCAK_PI_SRC[25] = { 0, 6, 12, 18, 24, 3, 9, 10, 16, 22, 1, 7, 13, 19, 20, 4, 5, 11, 17, 23,
2, 8, 14, 15, 21, };
#define R64C(x, n) (((x) << (n)) | ((x) >> (64U - (n))))
static inline void keccak_L64(const uint64_t A[25], uint64_t B[25]) {
uint64_t C0 = A[0] ^ A[5] ^ A[10] ^ A[15] ^ A[20]; uint64_t C1 = A[1] ^ A[6] ^ A[11] ^ A[16] ^ A[21];
uint64_t C2 = A[2] ^ A[7] ^ A[12] ^ A[17] ^ A[22]; uint64_t C3 = A[3] ^ A[8] ^ A[13] ^ A[18] ^ A[23];
uint64_t C4 = A[4] ^ A[9] ^ A[14] ^ A[19] ^ A[24]; uint64_t D0 = C4 ^ R64C(C1, 1U); uint64_t D1 = C0 ^ R64C(C2, 1U);
uint64_t D2 = C1 ^ R64C(C3, 1U); uint64_t D3 = C2 ^ R64C(C4, 1U); uint64_t D4 = C3 ^ R64C(C0, 1U); B[0] = A[0] ^ D0;
B[10] = R64C(A[1] ^ D1, 1U); B[20] = R64C(A[2] ^ D2, 62U); B[5] = R64C(A[3] ^ D3, 28U); B[15] = R64C(A[4] ^ D4, 27U);
B[16] = R64C(A[5] ^ D0, 36U); B[1] = R64C(A[6] ^ D1, 44U); B[11] = R64C(A[7] ^ D2, 6U); B[21] = R64C(A[8] ^ D3, 55U);
B[6] = R64C(A[9] ^ D4, 20U); B[7] = R64C(A[10] ^ D0, 3U); B[17] = R64C(A[11] ^ D1, 10U); B[2] = R64C(A[12] ^ D2, 43U);
B[12] = R64C(A[13] ^ D3, 25U); B[22] = R64C(A[14] ^ D4, 39U); B[23] = R64C(A[15] ^ D0, 41U);
B[8] = R64C(A[16] ^ D1, 45U); B[18] = R64C(A[17] ^ D2, 15U); B[3] = R64C(A[18] ^ D3, 21U);
B[13] = R64C(A[19] ^ D4, 8U); B[14] = R64C(A[20] ^ D0, 18U); B[24] = R64C(A[21] ^ D1, 2U);
B[9] = R64C(A[22] ^ D2, 61U); B[19] = R64C(A[23] ^ D3, 56U); B[4] = R64C(A[24] ^ D4, 14U); }
static inline void keccak_chi_iota64(const uint64_t B[25], uint64_t A[25], int r) { for (int y = 0; y < 5; y++) {
int o = (y << 2) + y; uint64_t b0 = B[o], b1 = B[o + 1], b2 = B[o + 2], b3 = B[o + 3], b4 = B[o + 4];
A[o + 0] = b0 ^ ((~b1) & b2); A[o + 1] = b1 ^ ((~b2) & b3); A[o + 2] = b2 ^ ((~b3) & b4);
A[o + 3] = b3 ^ ((~b4) & b0); A[o + 4] = b4 ^ ((~b0) & b1); } A[0] ^= KECCAK_RC[r]; }
static void keccak_f1600_rounds(uint64_t st[25], int r0, int r1) { uint64_t B[25]; for (int r = r0; r < r1; r++) {
keccak_L64(st, B); keccak_chi_iota64(B, st, r); } }
static void sha3_256_2block_271B_6r(const uint8_t msg[271], uint8_t dig[32]) { uint64_t st[25];
for (int i = 0; i < 25; i++) st[i] = 0ULL;
for (int l = 0; l < 17; l++) { uint64_t v = 0ULL;
int off = l << 3; for (int b = 0; b < 8; b++) v |= ((uint64_t)msg[off + b]) << (b << 3);
st[l] ^= v; } keccak_f1600_rounds(st, 0, 6); for (int l = 0; l < 17; l++) { uint64_t v = 0ULL;
int off = 136 + (l << 3); for (int b = 0; b < 8; b++) { uint8_t byte_v = (l == 16 && b == 7) ? 0x86U : msg[off + b];
v |= ((uint64_t)byte_v) << (b << 3); } st[l] ^= v; } keccak_f1600_rounds(st, 0, 6); g_stats.keccak_6r += 2;
ops_add(OPCAT_KECCAK, (C6_REF_OPS << 1) + 600ULL, 0ULL); for (int l = 0; l < 4; l++) { int off = l << 3;
for (int b = 0; b < 8; b++) dig[off + b] = (uint8_t)((st[l] >> (b << 3)) & 0xFFULL); } }
static uint8_t chi5_u8(uint8_t x) { uint8_t out = 0; for (int i = 0; i < 5; i++) {
uint8_t b0 = (uint8_t)((x >> i) & 1U); uint8_t b1 = (uint8_t)((x >> MOD5[i + 1]) & 1U);
uint8_t b2 = (uint8_t)((x >> MOD5[i + 2]) & 1U); out |= (uint8_t)((b0 ^ ((1U ^ b1) & b2)) << i); } return out; }
#ifndef FREESTANDING_BUILD
static int verify_nist_kat_24r(void) { uint64_t st[25]; for (int i = 0; i < 25; i++) st[i] = 0ULL;
st[0] = 0x06ULL; st[16] = 0x80ULL << 56; keccak_f1600_rounds(st, 0, 24); ops_add(OPCAT_INIT, C6_REF_OPS << 2, 0ULL);
static const uint64_t EXP[4] = { 0x66d71ebff8c6ffa7ULL, 0x62d661a05647c151ULL,
0xfa493be44dff80f5ULL, 0x4a43f8804b0ad882ULL
}; for (int i = 0; i < 4; i++) if (st[i] != EXP[i]) return 0;
return 1; }
#endif
static const uint32_t LOCKED_dB1[25] = { 0x00000092U, 0x00020040U, 0x00100009U, 0x00054022U, 0x00000004U,
0x80048092U, 0x00020002U, 0x00000009U, 0x00014020U, 0x00000004U,
0x80048091U, 0x00020000U, 0x0010400bU, 0x00010023U, 0x00000004U,
0x80048092U, 0x00020080U, 0x00000009U, 0x000140a2U, 0x00000004U,
0x80058092U, 0x00030000U, 0x00010009U, 0x00014022U, 0x00010004U
};
static const uint32_t LOCKED_dA2[25] = { 0x00008019U, 0x00024043U, 0x0011400fU, 0x00054026U, 0x00000014U,
0x80048093U, 0x00020003U, 0x0001400dU, 0x00054026U, 0x00000014U,
0x80048093U, 0x00020003U, 0x0011400fU, 0x00050026U, 0x00000015U,
0x80048093U, 0x00020003U, 0x0001400fU, 0x00014026U, 0x80000014U,
0x80048093U, 0x00030003U, 0x0001400fU, 0x00054026U, 0x00020014U, };
static const uint32_t LOCKED_dA3[25] = { 0x00048000U, 0, 0, 0, 0, 0, 0, 0, 0, 0,
0x00008000U, 0, 0x00000080U, 0, 0, 0, 0, 0, 0, 0, 0x00040000U, 0, 0x00000080U, 0, 0, };
static const uint32_t LOCKED_dA4_PRIMARY[25] = { 0, 0, 0x00040000U, 0, 0, 0, 0, 0x00040000U, 0, 0x00000010U,
0, 0, 0, 0, 0x00000010U, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, };
/* ==================== 3. Strictly <= 1 MiB Static Memory Layout (Zero malloc in Solver!) ==================== */
typedef struct { uint64_t w[9]; } Row537;
typedef struct { uint64_t w[4]; } Vec256;
static inline void r537_zero(Row537 *r) { for (int i = 0; i < 9; i++) r->w[i] = 0ULL; }
static inline void r537_xor(Row537 *d, const Row537 *s);
static inline void r537_set(Row537 *r, int b) { r->w[b >> 6] |= 1ULL << (b & 63); }
static inline int r537_get(const Row537 *r, int b) { return (int)((r->w[b >> 6] >> (b & 63)) & 1ULL); }
static inline void r537_flip_rhs(Row537 *r) { r->w[8] ^= (1ULL << 24); }
static inline int r537_rhs(const Row537 *r) { return (int)((r->w[8] >> 24) & 1ULL); }
static inline int r537_msb(const Row537 *r) { uint64_t top = r->w[8] & 0x00FFFFFFULL;
if (top) return 512 + pure_msb32((uint32_t)top);
for (int i = 7; i >= 0; i--) if (r->w[i]) return (i << 6) + pure_msb64(r->w[i]);
return -1; }
static inline int r537_dot_lhs(const Row537 *a, const Row537 *b) { uint64_t acc = 0ULL;
for (int i = 0; i < 8; i++) acc ^= (a->w[i] & b->w[i]);
acc ^= (a->w[8] & b->w[8]) & 0x00FFFFFFULL; return pure_parity64(acc); }
static inline void v256_zero(Vec256 *v) { v->w[0] = v->w[1] = v->w[2] = v->w[3] = 0ULL; }
static inline void v256_xor(Vec256 *a, const Vec256 *b) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)a);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)b);
_mm256_storeu_si256((__m256i *)(void *)a, _mm256_xor_si256(va, vb));
#else
a->w[0] ^= b->w[0]; a->w[1] ^= b->w[1]; a->w[2] ^= b->w[2]; a->w[3] ^= b->w[3];
#endif
}
static inline void v256_xor_out(Vec256 *dst, const Vec256 *a, const Vec256 *b) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)a);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)b);
_mm256_storeu_si256((__m256i *)(void *)dst, _mm256_xor_si256(va, vb));
#else
dst->w[0] = a->w[0] ^ b->w[0]; dst->w[1] = a->w[1] ^ b->w[1];
dst->w[2] = a->w[2] ^ b->w[2]; dst->w[3] = a->w[3] ^ b->w[3];
#endif
}
static inline void r537_xor(Row537 *d, const Row537 *s) {
v256_xor((Vec256 *)(void *)&d->w[0], (const Vec256 *)(const void *)&s->w[0]);
v256_xor((Vec256 *)(void *)&d->w[4], (const Vec256 *)(const void *)&s->w[4]); d->w[8] ^= s->w[8]; }
static inline void v256_and_out(Vec256 *dst, const Vec256 *a, const Vec256 *b) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)a);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)b);
_mm256_storeu_si256((__m256i *)(void *)dst, _mm256_and_si256(va, vb));
#else
dst->w[0] = a->w[0] & b->w[0]; dst->w[1] = a->w[1] & b->w[1];
dst->w[2] = a->w[2] & b->w[2]; dst->w[3] = a->w[3] & b->w[3];
#endif
}
static inline void v256_set(Vec256 *v, int b) { v->w[b >> 6] |= 1ULL << (b & 63); }
static inline int v256_get(const Vec256 *v, int b) { return (int)((v->w[b >> 6] >> (b & 63)) & 1ULL); }
#define V240_W3_MASK 0x3FFFFFFFFFFFFFFFULL
static inline int v256_msb240(const Vec256 *v) { uint64_t w3 = v->w[3] & V240_W3_MASK;
if (w3) return 192 + pure_msb64(w3);
if (v->w[2]) return 128 + pure_msb64(v->w[2]);
if (v->w[1]) return 64 + pure_msb64(v->w[1]);
if (v->w[0]) return pure_msb64(v->w[0]);
return -1; }
static inline int v256_dot240(const Vec256 *a, const Vec256 *b) {
uint64_t acc = (a->w[0] & b->w[0]) ^ (a->w[1] & b->w[1])
^ (a->w[2] & b->w[2]) ^ ((a->w[3] & b->w[3]) & V240_W3_MASK); return pure_parity64(acc); }
typedef struct { uint64_t w[5]; } Vec320;
#define V288_W4_MASK 0x00000000FFFFFFFFULL
static inline void v320_zero(Vec320 *v) { v->w[0] = v->w[1] = v->w[2] = v->w[3] = v->w[4] = 0ULL; }
static inline void v320_xor(Vec320 *a, const Vec320 *b) {
v256_xor((Vec256 *)(void *)&a->w[0], (const Vec256 *)(const void *)&b->w[0]); a->w[4] ^= b->w[4]; }
static inline void v320_set(Vec320 *v, int b) { v->w[b >> 6] |= 1ULL << (b & 63); }
static inline int v320_get(const Vec320 *v, int b) { return (int)((v->w[b >> 6] >> (b & 63)) & 1ULL); }
static inline int v320_msb288(const Vec320 *v) { uint64_t w4 = v->w[4] & V288_W4_MASK;
if (w4) return 256 + pure_msb64(w4);
if (v->w[3]) return 192 + pure_msb64(v->w[3]);
if (v->w[2]) return 128 + pure_msb64(v->w[2]);
if (v->w[1]) return 64 + pure_msb64(v->w[1]);
if (v->w[0]) return pure_msb64(v->w[0]);
return -1; }
/* ---- 3A. Open-Addressed Linear-Probed 48-Bit DP Table: U = 65,536 slots = 393,216 B (384 KiB, F13) ---- */
#define DP_SLOTS             65536U
#define DP_BYTES             393216U
#define DP_WORDS             12288U
#define VOW_TAG30_MASK       0x3FFFFFFFULL
#define VOW_J_CKPT           64U
#define VOW_DT_FULL          320ULL
#define VOW_TH_BITS          66U
#define VOW_W_FULL           (1ULL << 56)
#define VOW_LRC_FULL         (1ULL << 62)
#define VOW_M_CAP_FULL       44000U
#define VOW_E_FULL_HI        485ULL /* E_tot = E_walk + 3*LRC + 2 */
#define VOW_E_FULL_LO        5594254795701274227ULL
#define VOW_N_BUDGET_FULL_HI 812831171733265ULL
#define VOW_N_BUDGET_FULL_LO 1878800874743296891ULL
#define VOW_S_CAP_FULL       856688664528384ULL
#define VOW_B_ANC_FULL       17179869184ULL
#define VOW_MAX_ANC_ROT      64
#define VOW_K_SAT_FULL       3500
#define VOW_R0F_MIN_FULL     210
#define VOW_EST_COST_TH_FULL 400ULL
#define VOW_FAM_HIT_CAP_FULL 262144ULL
#define VOW_MAX_CONFL_FULL   16384ULL
static uint8_t g_dp_table[DP_BYTES] __attribute__((aligned(32)));
static uint64_t g_vow_ckpt_x[VOW_J_CKPT][4];
static uint64_t g_vow_ckpt_s[VOW_J_CKPT];
static uint64_t g_run_salt[4];
static uint64_t g_dp_salt[4];
static void draw_fresh_random256(uint64_t out[4], const uint64_t caller_coins[4]) { if (caller_coins) {
for (int i = 0; i < 4; i++) out[i] = caller_coins[i];
} else {
#ifndef FREESTANDING_BUILD
static uint64_t host_ctr = 0x20261212A5A55A5AULL;
uint64_t t = (uint64_t)clock() ^ (++host_ctr * 0x9E3779B97F4A7C15ULL); for (int i = 0; i < 4; i++) {
t ^= t >> 30; t *= 0xBF58476D1CE4E5B9ULL; t ^= t >> 27; t *= 0x94D049BB133111EBULL; out[i] = t ^ (t >> 31); }
#else
for (int i = 0; i < 4; i++) out[i] = 0ULL;
#endif
} ops_add(OPCAT_INIT, 1ULL, 1ULL); }
/* ---- 3B. Compact Self-Derived R0/R1 Context (~99 KiB, 0 B table advice!) ---- */
#define MAX_ACT_ROWS   134
#define MAX_PAS_ROWS   50
#define MAX_DB_VARS    670
#define MAX_VARS       1340
#define MAX_LITS       2680
#define MD_VAR_WORDS   11   /* bits 0..669 in w[0..10]; dcap in w[11..14]; rhs in w[15] */
#define MD_WORDS       16   /* 4 x Vec256 = 128 B/row */
#define MAX_MD_ROWS    464
#define MU_VAR_WORDS   21   /* bits 0..1339 in w[0..20]; ucap in w[21..24]; pad_b in w[25]; rhs in w[26] */
#define MU_WORDS       32   /* 8 x Vec256 = 256 B/row */
#define MAX_MU_ROWS    144
#define MAX_CAP_CONDS  20
#define MAX_R1_EQS     152
#define MAX_R2_EQS     28
#define MAX_POLAR0     12
#define MAX_NBFREE     288
#define MAX_NORIG      254
#define MAX_QUADS      128
#define MAX_NRED       62
typedef struct { uint8_t y, z, dout, pad; } ActRowInfo;
typedef struct { uint8_t y, z; } PasRowInfo;
typedef struct { uint8_t y, z, m, rhs; } R1SingleEq;
static uint32_t g_theta32_inv_circ[5];
static uint32_t g_dA1[25];
static uint32_t g_dRC0, g_dRC1, g_dRC2;
static uint16_t g_chi_pairs[32][32];
static uint32_t g_chi_col32[32][10];
static uint32_t g_chi_valid_mask[32];
static uint8_t g_chi_npairs[32];
static uint8_t g_chi_w[32];
static uint8_t g_chi_fl_cnt[32];
static uint8_t g_chi_fl_eq[32][8];
static ActRowInfo g_act_rows[MAX_ACT_ROWS];
static PasRowInfo g_pas_rows[MAX_PAS_ROWS];
static int g_n_act, g_n_pas, g_n_db_vars, g_n_vars, g_n_lits;
static int g_md_vwords, g_mu_vwords;
static uint8_t g_var_ri[MAX_VARS];
static uint8_t g_var_br[MAX_VARS];
static uint64_t g_cap_cond_mask[MAX_CAP_CONDS][4];
static uint8_t g_cap_cond_rhs[MAX_CAP_CONDS];
static int g_n_cap_conds;
static uint64_t g_md[MAX_MD_ROWS][MD_WORDS] __attribute__((aligned(32)));
static uint64_t g_mu[MAX_MU_ROWS][MU_WORDS] __attribute__((aligned(32)));
static int16_t g_md_basic[MAX_MD_ROWS];
static int16_t g_mu_basic[MAX_MU_ROWS];
static int g_n_md, g_n_mu;
static R1SingleEq g_r1_eqs[MAX_R1_EQS];
static int g_n_r1_eqs;
static R1SingleEq g_r2_eqs[MAX_R2_EQS];
static int g_n_r2_eqs;
static uint32_t g_polar0_mask[MAX_POLAR0][25];
static uint8_t g_polar0_rhs[MAX_POLAR0];
static int g_n_polar0;
static uint8_t g_row_live_mask[160];
typedef struct { uint8_t m_a, rhs_a, m_b, rhs_b; uint8_t has_quad, m1, m2, aout; } PasFlatOpt;
static Vec256 g_lin8[256];
static uint16_t g_ylut8[4][256] __attribute__((aligned(32)));
static PasFlatOpt g_pas_uopts[32][32];
static uint8_t g_pas_n_uopts[32];
static uint8_t g_act_w2_mask[MAX_ACT_ROWS];
static uint8_t g_act_dead_w2[MAX_ACT_ROWS];
static int8_t g_act_pref_x[MAX_ACT_ROWS];
static uint8_t g_act_w2_din[MAX_ACT_ROWS][5];
static uint8_t g_act_w2_m1[MAX_ACT_ROWS][5];
static uint8_t g_act_w2_m2[MAX_ACT_ROWS][5];
static uint64_t g_act_w2_r1_inc[MAX_ACT_ROWS][5][3];
static int g_n_pas_hg;
static uint8_t g_pas_hg_y[MAX_PAS_ROWS];
static uint8_t g_pas_hg_z[MAX_PAS_ROWS];
static uint8_t g_pas_hg_lm[MAX_PAS_ROWS];
static uint64_t g_pas_r1_inc[MAX_PAS_ROWS][5][3];
static int g_cfg_use_p4_flats = 1;
static int g_cfg_leaf_bits = 10;
static int g_cfg_w2_bias_mode = 2;
static int g_cfg_verify_oracle = 0;
static int g_cfg_max_gap_filter = 99;
static int g_cfg_n_try_pas = 16;
static int g_cfg_pas_cosets = 256;
static int g_cfg_r0f_min = VOW_R0F_MIN_FULL;
static uint64_t g_cfg_est_cost_th = VOW_EST_COST_TH_FULL;
static uint64_t g_cfg_max_confl = VOW_MAX_CONFL_FULL;
static int g_cfg_use_peel_np = 1;
static int g_cfg_p1_msol = 12;
static uint64_t g_cfg_fast_confl = 768ULL;
static uint64_t g_cfg_p1_budget_ops = 250000000000ULL;
static int g_cur_dc_best_w = 128;
static int g_cfg_dc_w_micro = 4;
static int g_cfg_max_efv = 15;
static int g_cfg_v5_safe_cosets = 1;
static int g_cfg_v5_fused_2q = 1;
static int g_cfg_v5_cache_ra = 1;
static int g_cfg_v5_deadskip = 1;
static int g_cfg_a5_vmtf = 2;
static int g_cfg_a5_bin = 1;
static int g_cfg_a5_order = 1;
static int g_cfg_chi5_inc = 1;
static int g_cfg_md_mode = 1; /* 0=GJ baseline, 1=Markowitz min-col-wt MD bitset */
#ifndef FREESTANDING_BUILD
static int g_cfg_mu_mode = 0; /* 0=baseline, 1=Markowitz min-col-wt MU bitset */
#endif
static int g_cfg_nred_cap = 58;
static int g_cfg_w2rk_margin = 99;
static int g_cfg_fold_mode = 2;
static int g_cfg_flat_choice = 3;
static int g_in_f_step_rot0 = 0;
static int g_in_micro_probe = 0;
static int g_cfg_use_pas_dc = 1;
static int g_cfg_use_pg12 = 1;
static int g_cfg_use_deg2_null = 1;
static int g_cfg_dc_passes = 3;
static int g_cfg_dc_in_micro = 3;
static int g_w2_rem_bits = 21;
static uint8_t g_r2_is_folded[MAX_R2_EQS];
/* ---- 3B2. Self-Derived 30-AND 6-Eq Symplectic Early-R2 Tables (F5, F10) ---- */
#define MAX_ER2_EQS   6
#define MAX_ER2_ANDS  10
#define MAX_ER2_AF    96
#define MAX_ER2_FORMS (MAX_ER2_EQS + MAX_ER2_AF)
static int g_cfg_use_early_r2 = 1;
#ifndef FREESTANDING_BUILD
static uint64_t g_cfg_bench_fam_cap = VOW_FAM_HIT_CAP_FULL;
#endif
static int g_n_er2_eqs = 0;
static int g_n_er2_af = 0;
static uint32_t g_er2_eid_mask[MAX_ER2_EQS];
static uint32_t g_er2_lin_b1[MAX_ER2_EQS][25];
static uint8_t g_er2_const[MAX_ER2_EQS];
static uint8_t g_er2_n_ands[MAX_ER2_EQS];
static uint8_t g_er2_and_f1[MAX_ER2_EQS][MAX_ER2_ANDS];
static uint8_t g_er2_and_c1[MAX_ER2_EQS][MAX_ER2_ANDS];
static uint8_t g_er2_and_f2[MAX_ER2_EQS][MAX_ER2_ANDS];
static uint8_t g_er2_and_c2[MAX_ER2_EQS][MAX_ER2_ANDS];
static uint8_t g_er2_af_y[MAX_ER2_AF];
static uint8_t g_er2_af_z[MAX_ER2_AF];
static uint8_t g_er2_af_m[MAX_ER2_AF];
static uint64_t g_pas_er2_inc[MAX_PAS_ROWS][5][2];
static uint64_t g_act_w2_er2_inc[MAX_ACT_ROWS][5][2];
static int g_cur_anc_rot = 0;
#ifndef FREESTANDING_BUILD
static uint64_t g_oracle_seen_z[524288];
static uint8_t g_oracle_seen_used[524288];
#endif
static inline int compute_adaptive_gap_limit(int deff) { if (deff <= 14) return deff + 2;
if (deff <= 18) return deff + 1;
return deff; }
static inline uint64_t div_u64_shift_bs(uint64_t num, uint64_t den, int cat) { if (den == 0ULL) return ~0ULL;
uint64_t q = 0ULL, rem = num; for (int sh = 24; sh >= 0; sh--) { if (den <= (rem >> sh)) { rem -= (den << sh);
q |= (1ULL << sh); } } ops_add(cat, 104ULL, 0ULL); return (rem >= den) ? ((1ULL << 25) - 1ULL) : q; }
#define P1_BATCH_CAP 64
static uint32_t g_p1_batch_dB0[P1_BATCH_CAP][25];
static uint16_t g_p1_batch_w0[P1_BATCH_CAP];
static uint16_t g_p1_batch_dw2[P1_BATCH_CAP];
/* ---- 3C. Shared Mutually-Exclusive Phase 1 / Phase 2 / M1-Batch Working Union (~123 KiB) ---- */
#define ARENA_CAP     16384
#define MAX_CL_WATCH  4096
typedef struct { int16_t md_nonbasic[MAX_MD_ROWS]; uint8_t md_rhs[MAX_MD_ROWS]; int16_t md_basic_of_var[MAX_DB_VARS];
int16_t md_nb_head[MAX_DB_VARS]; int16_t md_nb_next[MAX_MD_ROWS]; int16_t mu_nonbasic[MAX_MU_ROWS];
uint8_t mu_rhs[MAX_MU_ROWS]; int16_t mu_basic_of_var[MAX_VARS]; int16_t mu_nb_head[MAX_VARS];
int16_t mu_nb_next[MAX_MU_ROWS]; uint64_t unassigned[24] __attribute__((aligned(32)));
uint64_t val_bits[24] __attribute__((aligned(32))); uint64_t seen_lvl0[24] __attribute__((aligned(32)));
int8_t val[MAX_VARS]; int8_t saved_phase[MAX_VARS]; int16_t level[MAX_VARS]; uint8_t rtype[MAX_VARS];
int32_t rid[MAX_VARS]; uint16_t chi_rmask[MAX_VARS]; uint32_t act[MAX_VARS]; uint32_t vsids_inc;
int16_t trail[MAX_VARS]; int16_t trail_lim[MAX_VARS + 1]; int trail_sz, qhead, dec_level;
uint16_t row_known[MAX_ACT_ROWS]; uint16_t row_vals[MAX_ACT_ROWS]; int16_t arena[ARENA_CAP]; int32_t arena_sz;
int16_t cl_whead[MAX_LITS]; int16_t cl_wnext[MAX_CL_WATCH]; int32_t cl_wcref[MAX_CL_WATCH];
int16_t cl_wblock[MAX_CL_WATCH]; int cl_wcnt; uint8_t seen[MAX_VARS]; int16_t learnt[MAX_VARS + 2]; int learnt_len;
int16_t confl_lits[MAX_VARS + 2]; int confl_len; int16_t seen_stack[MAX_VARS]; int seen_sp; int w2_bias_mode;
int16_t heap[MAX_VARS]; int16_t heap_pos[MAX_VARS]; int heap_sz;
int16_t bump_buf[MAX_VARS]; int bump_cnt;
#define MAX_BIN_SLOTS 1024
int16_t bin_head[MAX_LITS]; int16_t bin_other[MAX_BIN_SLOTS]; int16_t bin_next[MAX_BIN_SLOTS]; int bin_cnt;
uint32_t row_surv[MAX_ACT_ROWS];
uint32_t row_last_surv[MAX_ACT_ROWS];
uint32_t row_surv_stack[MAX_VARS];
} Phase1SolverWS;
/* MD column bitset for Markowitz min-col-wt pivoting (MAX_MD_ROWS=464 <= 8*64=512) */
static uint64_t g_md_col[MAX_DB_VARS][8];
static uint16_t g_md_col_wt[MAX_DB_VARS];
static uint8_t g_md_col_valid = 0;
#ifndef FREESTANDING_BUILD
/* Host-only optional MU Markowitz ablation (0 B in freestanding build!) */
static uint64_t g_mu_col[MAX_VARS][3];
static uint16_t g_mu_col_wt[MAX_VARS];
static uint8_t g_mu_col_valid = 0;
#endif
typedef struct { uint64_t r1_inc[3]; uint64_t er2_inc[2]; uint8_t y, z, m1, m2; } W2QuadInfo;
typedef struct { int n_bfree; Row537 u_base0; Row537 U_bfree[MAX_NBFREE]; Vec320 pas_B_proj[MAX_PAS_ROWS][5];
int n_w2q; W2QuadInfo w2q[MAX_QUADS]; union { Row537 piv536[536]; struct { Vec320 pbasis[MAX_NBFREE]; } pas_sel;
struct { Vec256 st_bs[800]; Vec256 C_bs[512]; } bs; } scr; Vec256 pl_row[MAX_NORIG]; uint8_t phas[MAX_NBFREE];
uint8_t prhs[MAX_NBFREE]; Row537 V_u[MAX_NORIG]; Row537 r2q_u[256]; int r2q_cnt; uint64_t fam_z_buf[256];
int fam_z_cnt; uint64_t er2_lm[MAX_ER2_FORMS]; uint8_t er2_lc[MAX_ER2_FORMS]; QMask128 er2_qm[MAX_ER2_FORMS];
int er2_valid; int m, m_eq, ny, n_rem, n_rem_lin, n_red, k_quad, nq; uint32_t c_mask; uint64_t y_mask;
int8_t chosen_eq_at[24]; uint8_t chosen_qi_at[24]; uint32_t peel_cmask[24]; uint32_t peel_q2_y[24];
uint64_t aug_base[24], aug_q2[24]; uint64_t Z0, Zc[24], Zy[32]; uint8_t rem_lin_eq[64]; uint32_t rem_lin_pmask[64];
uint64_t rem_lin_smask[64]; uint64_t rem_lin_base[64]; int8_t depth_lin_head[25]; int8_t rem_lin_next[64];
uint32_t rem_peel_mask[64]; uint64_t rem_peel_smask[64]; int n_span; uint8_t span_qi[64]; uint32_t span_q2_y[64];
uint32_t span_q2_c[64]; uint8_t span_q2_0[64]; uint64_t span_aug_q2[64]; uint64_t qz1m[MAX_QUADS], qz2m[MAX_QUADS];
uint8_t qz1c[MAX_QUADS], qz2c[MAX_QUADS]; QMask128 eq_qmask_orig[64]; QMask128 eq_qmask[64]; uint64_t eq_lm[64];
uint8_t eq_lc[64], rem_eq[64]; uint32_t q1_y[MAX_QUADS], q1_c[MAX_QUADS], q2_y[MAX_QUADS], q2_c[MAX_QUADS];
uint32_t lm_y[64], lm_c[64]; uint8_t q1_0[MAX_QUADS], q2_0[MAX_QUADS], lm_0[64]; Row537 u_z0; Row537 U_z[MAX_NRED];
Vec256 lb_y[30]; Vec256 lb_c[22]; Vec256 lb_valid; uint32_t lb_c_or; uint32_t lb_c_and; int lb_cnt; } Phase2HalfGapWS;
typedef struct { Vec256 A[1600]; Vec256 B[1600]; Vec256 C[320]; } M1Batch256WS;
static union { Phase1SolverWS p1; Phase2HalfGapWS p2; M1Batch256WS m1; } g_ws;
typedef struct { uint64_t S1[25]; uint32_t dA0[25]; uint32_t dB0[25]; uint8_t pad_b; uint64_t ctr; int w0;
int n_bfree; int n_w2q; int n_w2; int n_dead_w2; } AnchorR0;
static AnchorR0 g_cur_r0;
static AnchorR0 g_best_r0;
/* ==================== 4. Self-Derivation Startup Routines (Zero Table Advice!) ==================== */
static void init_theta32_inv(void) { uint32_t st[25]; for (int i = 0; i < 25; i++) st[i] = 0U;
st[0] = 1U; for (int k = 0; k < 95; k++) { uint32_t C[5], D[5];
for (int x = 0; x < 5; x++) C[x] = st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20];
for (int x = 0; x < 5; x++) D[x] = C[MOD5[x + 4]] ^ pure_rotl32(C[MOD5[x + 1]], 1U);
for (int y = 0; y < 5; y++) { int o = (y << 2) + y;
for (int x = 0; x < 5; x++) st[o + x] ^= D[x]; } }
for (int x = 0; x < 5; x++) g_theta32_inv_circ[x] = st[x] ^ (x == 0 ? 1U : 0U); }
static void keccak_L_inv32(const uint32_t B[25], uint32_t A[25]) { uint32_t T[25]; for (int y = 0; y < 5; y++) {
int base = (y << 2) + y; for (int x = 0; x < 5; x++) { int idx = base + x;
unsigned r = (32U - (KECCAK_RHO[idx] & 31U)) & 31U; T[idx] = pure_rotl32(B[KECCAK_PI_DST[idx]], r); } }
uint32_t C[5], D[5]; for (int x = 0; x < 5; x++) { C[x] = T[x] ^ T[x + 5] ^ T[x + 10] ^ T[x + 15] ^ T[x + 20];
D[x] = 0U; } for (int dx = 0; dx < 5; dx++) { uint32_t mask = g_theta32_inv_circ[dx];
for (unsigned z = 0; z < 32U; z++) { if ((mask >> z) & 1U) {
for (int x = 0; x < 5; x++) D[MOD5[x + dx]] ^= pure_rotl32(C[x], z); } } }
for (int y = 0; y < 5; y++) { int o = (y << 2) + y;
for (int x = 0; x < 5; x++) A[o + x] = T[o + x] ^ D[x]; } }
static void keccak_L32(const uint32_t A[25], uint32_t B[25]) { uint32_t C[5], D[5];
for (int x = 0; x < 5; x++) C[x] = A[x] ^ A[x+5] ^ A[x+10] ^ A[x+15] ^ A[x+20];
for (int x = 0; x < 5; x++) D[x] = C[MOD5[x + 4]] ^ pure_rotl32(C[MOD5[x + 1]], 1U);
for (int y = 0; y < 5; y++) { int rb = (y << 2) + y;
for (int x = 0; x < 5; x++) { int idx = rb + x;
B[KECCAK_PI_DST[idx]] = pure_rotl32(A[idx] ^ D[x], (unsigned)(KECCAK_RHO[idx] & 31U)); } } }
static void init_chi_tables(void) { uint8_t chi_tbl[32];
for (int u = 0; u < 32; u++) chi_tbl[u] = chi5_u8((uint8_t)u);
g_chi_w[0] = 0; for (int d = 1; d < 32; d++) { uint32_t seen_out = 0U;
for (int u = 0; u < 32; u++) seen_out |= 1U << (chi_tbl[u] ^ chi_tbl[u ^ d]);
int cnt = pure_popcnt32(seen_out); g_chi_w[d] = (uint8_t)((cnt == 4) ? 2 : ((cnt == 8) ? 3 : 4)); }
for (int dout = 0; dout < 32; dout++) { g_chi_npairs[dout] = 0;
g_chi_fl_cnt[dout] = 0; if (dout == 0) { g_chi_fl_cnt[0] = 5;
for (int x = 0; x < 5; x++) g_chi_fl_eq[0][x] = (uint8_t)(1U << x);
continue; } uint32_t valid_d_mask = 0U; for (int d = 1; d < 32; d++) { if (g_chi_w[d] > 3) continue;
int any = 0; for (int u = 0; u < 32; u++) { if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ d]) == (uint8_t)dout) {
g_chi_pairs[dout][g_chi_npairs[dout]++] = (uint16_t)(d | (u << 5)); any = 1; } } if (any) valid_d_mask |= 1U << d; }
int np_d = (int)g_chi_npairs[dout]; g_chi_valid_mask[dout] = (np_d >= 32) ? ~0U : ((1U << np_d) - 1U);
for (int b = 0; b < 10; b++) { uint32_t cm = 0U;
for (int k = 0; k < np_d; k++) { if ((g_chi_pairs[dout][k] >> b) & 1U) cm |= 1U << k; }
g_chi_col32[dout][b] = cm; } uint8_t fl_piv[5] = {0, 0, 0, 0, 0}; for (int m = 1; m < 32; m++) { int s0 = 0, s1 = 0;
for (int d = 1; d < 32; d++) { if (!((valid_d_mask >> d) & 1U)) continue;
if (pure_popcnt32((uint32_t)(m & d)) & 1) s1 = 1; else s0 = 1;
if (s0 && s1) break; }
if (s0 && s1) continue;
uint8_t v = (uint8_t)m; int ind = 0; while (v) { int msb = pure_msb64((uint64_t)v);
if (fl_piv[msb]) v ^= fl_piv[msb];
else { fl_piv[msb] = v; ind = 1; break; } }
if (ind) g_chi_fl_eq[dout][g_chi_fl_cnt[dout]++] = (uint8_t)(m | ((s1 ? 1U : 0U) << 5)); } } }
static void compute_delta_wrap32(const uint32_t dA0[25], uint32_t wrap_B0[25]) { uint32_t dC[5], dD[5], uDw[5];
for (int x = 0; x < 5; x++) dC[x] = dA0[x] ^ dA0[x + 5] ^ dA0[x + 10] ^ dA0[x + 15] ^ dA0[x + 20];
for (int x = 0; x < 5; x++) { dD[x] = dC[MOD5[x + 4]] ^ pure_rotl32(dC[MOD5[x + 1]], 1U);
uDw[x] = (dC[MOD5[x + 1]] >> 31) & 1U; } for (int i = 0; i < 25; i++) wrap_B0[i] = 0U;
for (int y = 0; y < 5; y++) { int base = (y << 2) + y;
for (int x = 0; x < 5; x++) { int lane = base + x;
int dst = KECCAK_PI_DST[lane]; int rot = KECCAK_RHO[lane]; uint32_t wv = 0U; for (int nz = 0; nz < 32; nz++) {
int src = (nz - rot + 64) & 63; int sz = src & 31; uint32_t bit = (sz == 0) ? uDw[x] : 0U;
if (src >= 32) bit ^= ((dA0[lane] ^ dD[x]) >> sz) & 1U;
if (bit) wv |= 1U << nz; }
wrap_B0[dst] = wv; } } }
static void init_md_and_cap_conds(void) {
uint64_t (*tmp_rows)[MD_WORDS] = (uint64_t (*)[MD_WORDS])(void *)&g_dp_table[0];
memset(tmp_rows, 0, (size_t)256 * MD_WORDS * sizeof(uint64_t)); g_n_md = 0; g_n_cap_conds = 0;
for (int b = 0; b < 256; b++) tmp_rows[b][MD_VAR_WORDS + (b >> 6)] = 1ULL << (b & 63);
for (int ri = 0; ri < g_n_act; ri++) { int y = g_act_rows[ri].y, z = g_act_rows[ri].z;
int base_bit = (ri << 2) + ri; for (int x = 0; x < 5; x++) { int bid = base_bit + x;
uint32_t in_b[25], out_a[25]; for (int i = 0; i < 25; i++) in_b[i] = 0U;
in_b[(y << 2) + y + x] = 1U << z; keccak_L_inv32(in_b, out_a); for (int cl = 0; cl < 8; cl++) {
uint32_t v = out_a[17 + cl]; while (v) { int bz = pure_lsb64((uint64_t)v);
int ridx = (cl << 5) + bz; tmp_rows[ridx][bid >> 6] |= 1ULL << (bid & 63); v ^= 1U << bz; } } } }
int16_t piv_of_col[MAX_DB_VARS]; for (int c = 0; c < MAX_DB_VARS; c++) piv_of_col[c] = -1;
for (int pass = 0; pass < 2; pass++) { int total_in = (pass == 0) ? 256 : g_n_act;
for (int idx = 0; idx < total_in; idx++) { int n_sub = (pass == 0) ? 1 : (int)g_chi_fl_cnt[g_act_rows[idx].dout];
for (int sub = 0; sub < n_sub; sub++) { uint64_t row[MD_WORDS];
if (pass == 0) { for (int w = 0; w < MD_WORDS; w++) row[w] = tmp_rows[idx][w];
} else { for (int w = 0; w < MD_WORDS; w++) row[w] = 0ULL;
uint8_t eq = g_chi_fl_eq[g_act_rows[idx].dout][sub]; int base_bit = (idx << 2) + idx; for (int x = 0; x < 5; x++) {
if ((eq >> x) & 1U) { int bid = base_bit + x;
row[bid >> 6] |= 1ULL << (bid & 63); } } if ((eq >> 5) & 1U) row[MD_VAR_WORDS + 4] = 1ULL; }
while (1) { int msb = -1;
for (int w = g_md_vwords - 1; w >= 0; w--) { if (row[w]) { msb = (w << 6) + pure_msb64(row[w]); break; } }
if (msb < 0) { uint64_t cm[4] = { row[MD_VAR_WORDS + 0], row[MD_VAR_WORDS + 1],
row[MD_VAR_WORDS + 2], row[MD_VAR_WORDS + 3]
}; uint8_t crhs = (uint8_t)(row[MD_VAR_WORDS + 4] & 1ULL); for (int ci = 0; ci < g_n_cap_conds; ci++) { int cmsb = -1;
for (int w = 3; w >= 0; w--) {
if (g_cap_cond_mask[ci][w]) { cmsb = (w << 6) + pure_msb64(g_cap_cond_mask[ci][w]); break; } }
if (cmsb >= 0 && ((cm[cmsb >> 6] >> (cmsb & 63)) & 1ULL)) {
for (int w = 0; w < 4; w++) cm[w] ^= g_cap_cond_mask[ci][w];
crhs ^= g_cap_cond_rhs[ci]; } } if ((cm[0] | cm[1] | cm[2] | cm[3]) != 0ULL && g_n_cap_conds < MAX_CAP_CONDS) {
for (int w = 0; w < 4; w++) g_cap_cond_mask[g_n_cap_conds][w] = cm[w];
g_cap_cond_rhs[g_n_cap_conds] = crhs; g_n_cap_conds++; } break; } if (piv_of_col[msb] >= 0) {
int pr = piv_of_col[msb]; for (int w = 0; w < MD_WORDS; w++) row[w] ^= g_md[pr][w];
} else { if (g_n_md < MAX_MD_ROWS) { int r = g_n_md++;
for (int w = 0; w < MD_WORDS; w++) g_md[r][w] = row[w];
g_md_basic[r] = (int16_t)msb; piv_of_col[msb] = (int16_t)r; } break; } } } } } for (int i = 0; i < g_n_md; i++) {
int pcol = g_md_basic[i]; int pw = pcol >> 6; uint64_t pm = 1ULL << (pcol & 63); for (int j = 0; j < g_n_md; j++) {
if (j != i && (g_md[j][pw] & pm)) { for (int w = 0; w < MD_WORDS; w++) g_md[j][w] ^= g_md[i][w]; } } } }
static void init_mu(void) { uint64_t (*piv_rest)[MU_WORDS] = (uint64_t (*)[MU_WORDS])(void *)&g_dp_table[0];
uint64_t (*piv_pas)[4] = (uint64_t (*)[4])(void *)&g_dp_table[67200];
uint64_t (*b_rest)[MU_WORDS] = (uint64_t (*)[MU_WORDS])(void *)&g_dp_table[76800];
uint64_t (*b_pas)[4] = (uint64_t (*)[4])(void *)&g_dp_table[147200];
memset(b_rest, 0, (size_t)264 * MU_WORDS * sizeof(uint64_t)); memset(b_pas, 0, (size_t)264 * 4 * sizeof(uint64_t));
int16_t pas_piv_of[256]; for (int i = 0; i < 256; i++) pas_piv_of[i] = -1;
int n_pas_piv = 0; g_n_mu = 0; for (int k = 0; k < 264; k++) {
if (k < 256) b_rest[k][MU_VAR_WORDS + (k >> 6)] = 1ULL << (k & 63);
else b_rest[k][MU_VAR_WORDS + 4] = 1ULL << (k - 256); }
for (int pi = 0; pi < g_n_pas; pi++) { int y = g_pas_rows[pi].y, z = g_pas_rows[pi].z;
int base_p = (pi << 2) + pi; for (int x = 0; x < 5; x++) { int pid = base_p + x;
uint32_t in_b[25], out_a[25]; for (int i = 0; i < 25; i++) in_b[i] = 0U;
in_b[(y << 2) + y + x] = 1U << z; keccak_L_inv32(in_b, out_a); for (int k = 0; k < 264; k++) {
int tl = (k < 256) ? (17 + (k >> 5)) : 16; int tz = (k < 256) ? (k & 31) : (24 + (k - 256));
if ((out_a[tl] >> tz) & 1U) b_pas[k][pid >> 6] |= 1ULL << (pid & 63); } } }
for (int ri = 0; ri < g_n_act; ri++) { int y = g_act_rows[ri].y, z = g_act_rows[ri].z;
int base_b = (ri << 2) + ri; for (int x = 0; x < 5; x++) { int bid = base_b + x, uid = g_n_db_vars + bid;
uint32_t in_b[25], out_a[25], wrap_b[25], out_w[25]; for (int i = 0; i < 25; i++) in_b[i] = 0U;
in_b[(y << 2) + y + x] = 1U << z; keccak_L_inv32(in_b, out_a); compute_delta_wrap32(out_a, wrap_b);
keccak_L_inv32(wrap_b, out_w); for (int k = 0; k < 264; k++) { int tl = (k < 256) ? (17 + (k >> 5)) : 16;
int tz = (k < 256) ? (k & 31) : (24 + (k - 256));
if ((out_a[tl] >> tz) & 1U) b_rest[k][uid >> 6] |= 1ULL << (uid & 63);
uint32_t dbit = (out_w[tl] >> tz) & 1U; if (k >= 256) dbit ^= (out_a[tl] >> tz) & 1U;
if (dbit) b_rest[k][bid >> 6] |= 1ULL << (bid & 63); } } }
for (int k = 0; k < 264; k++) { uint64_t rp[4] = { b_pas[k][0], b_pas[k][1], b_pas[k][2], b_pas[k][3] };
uint64_t rr[MU_WORDS]; for (int w = 0; w < MU_WORDS; w++) rr[w] = b_rest[k][w];
while (1) { int msb = -1;
for (int w = 3; w >= 0; w--) { if (rp[w]) { msb = (w << 6) + pure_msb64(rp[w]); break; } }
if (msb < 0) { if (g_n_mu < MAX_MU_ROWS) { for (int w = 0; w < MU_WORDS; w++) g_mu[g_n_mu][w] = rr[w];
g_n_mu++; } break; } if (pas_piv_of[msb] >= 0) { int pr = pas_piv_of[msb];
for (int w = 0; w < 4; w++) rp[w] ^= piv_pas[pr][w];
for (int w = 0; w < MU_WORDS; w++) rr[w] ^= piv_rest[pr][w];
} else { int pr = n_pas_piv++;
for (int w = 0; w < 4; w++) piv_pas[pr][w] = rp[w];
for (int w = 0; w < MU_WORDS; w++) piv_rest[pr][w] = rr[w];
pas_piv_of[msb] = (int16_t)pr; break; } } } int out_r = 0; for (int i = 0; i < g_n_mu; i++) { uint64_t row[MU_WORDS];
for (int w = 0; w < MU_WORDS; w++) row[w] = g_mu[i][w];
for (int j = 0; j < out_r; j++) { int pc = g_mu_basic[j];
if ((row[pc >> 6] >> (pc & 63)) & 1ULL) { for (int w = 0; w < MU_WORDS; w++) row[w] ^= g_mu[j][w]; } }
int msb = -1; for (int w = g_mu_vwords - 1; w >= 0; w--) { if (row[w]) { msb = (w << 6) + pure_msb64(row[w]); break; }
} if (msb >= 0) { for (int w = 0; w < MU_WORDS; w++) g_mu[out_r][w] = row[w];
g_mu_basic[out_r] = (int16_t)msb; out_r++; } } g_n_mu = out_r; for (int i = 0; i < g_n_mu; i++) {
int pc = g_mu_basic[i]; int pw = pc >> 6; uint64_t pm = 1ULL << (pc & 63); for (int j = 0; j < g_n_mu; j++) {
if (j != i && (g_mu[j][pw] & pm)) { for (int w = 0; w < MU_WORDS; w++) g_mu[j][w] ^= g_mu[i][w]; } } } }
static int derive_w2_quad(uint8_t din, uint8_t dout, uint8_t *m1_o, uint8_t *m2_o, uint8_t *om_o);
static void init_r1_and_polar0(void) { g_n_r1_eqs = 0; g_n_polar0 = 0; uint8_t chi_tbl[32];
for (int v = 0; v < 32; v++) chi_tbl[v] = chi5_u8((uint8_t)v);
for (int y = 0; y < 5; y++) { int row_b = (y << 2) + y;
for (int z = 0; z < 32; z++) { uint8_t din = 0, dout = 0;
for (int x = 0; x < 5; x++) { if ((LOCKED_dB1[row_b + x] >> z) & 1U) din |= (uint8_t)(1U << x);
uint32_t db = (LOCKED_dA2[row_b + x] >> z) & 1U; if (x == 0 && y == 0) db ^= (g_dRC1 >> z) & 1U;
if (db) dout |= (uint8_t)(1U << x); }
if (din == 0) continue;
uint32_t valid_u = 0U; for (int u = 0; u < 32; u++) {
if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ din]) == dout) valid_u |= 1U << u; }
uint8_t lpiv[5] = {0, 0, 0, 0, 0}; for (int m = 1; m < 32; m++) { int s0 = 0, s1 = 0;
for (int u = 0; u < 32; u++) { if (!((valid_u >> u) & 1U)) continue;
if (pure_popcnt32((uint32_t)(m & u)) & 1) s1 = 1; else s0 = 1;
if (s0 && s1) break; }
if (s0 && s1) continue;
uint8_t v = (uint8_t)m; int ind = 0; while (v) { int msb = pure_msb64((uint64_t)v);
if (lpiv[msb]) v ^= lpiv[msb];
else { lpiv[msb] = v; ind = 1; break; } }
if (!ind) continue;
R1SingleEq *eq = &g_r1_eqs[g_n_r1_eqs++]; eq->y = (uint8_t)y; eq->z = (uint8_t)z;
eq->m = (uint8_t)m; eq->rhs = s1 ? 1U : 0U; } } } g_n_r2_eqs = 0; g_w2_rem_bits = 23;
memset(g_r2_is_folded, 0, sizeof(g_r2_is_folded)); uint32_t dB2[25], dC2[5], dD2[5]; keccak_L32(LOCKED_dA2, dB2);
for (int x = 0; x < 5; x++) dC2[x] = LOCKED_dA2[x] ^ LOCKED_dA2[x+5] ^ LOCKED_dA2[x+10] ^ LOCKED_dA2[x+15] ^ LOCKED_dA2[x+20];
for (int x = 0; x < 5; x++) dD2[x] = dC2[MOD5[x + 4]] ^ pure_rotl32(dC2[MOD5[x + 1]], 1U);
for (int y2 = 0; y2 < 5; y2++) { int rb2 = (y2 << 2) + y2;
for (int z2 = 0; z2 < 32; z2++) { uint8_t din2 = 0, dout2 = 0;
for (int x = 0; x < 5; x++) { if ((dB2[rb2 + x] >> z2) & 1U) din2 |= (uint8_t)(1U << x);
uint32_t db = (LOCKED_dA3[rb2 + x] >> z2) & 1U; if (x == 0 && y2 == 0) db ^= (g_dRC2 >> z2) & 1U;
if (db) dout2 |= (uint8_t)(1U << x); }
if (din2 == 0) continue;
uint32_t valid_u = 0U; for (int u = 0; u < 32; u++) {
if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ din2]) == dout2) valid_u |= 1U << u; }
uint8_t lpiv[5] = {0, 0, 0, 0, 0}; for (int m2 = 1; m2 < 32; m2++) { int s0 = 0, s1 = 0;
for (int u = 0; u < 32; u++) { if (!((valid_u >> u) & 1U)) continue;
if (pure_popcnt32((uint32_t)(m2 & u)) & 1) s1 = 1; else s0 = 1;
if (s0 && s1) break; }
if (s0 && s1) continue;
uint8_t vv = (uint8_t)m2; int ind = 0; while (vv) { int msb = pure_msb64((uint64_t)vv);
if (lpiv[msb]) vv ^= lpiv[msb]; else { lpiv[msb] = vv; ind = 1; break; } }
if (!ind) continue;
if (g_n_r2_eqs < MAX_R2_EQS) { int pos = g_n_r2_eqs++;
int pc_m2 = pure_popcnt32((uint32_t)m2); while (pos > 0 && pure_popcnt32((uint32_t)g_r2_eqs[pos - 1].m) > pc_m2) {
g_r2_eqs[pos] = g_r2_eqs[pos - 1]; g_r2_is_folded[pos] = g_r2_is_folded[pos - 1]; pos--; } g_r2_is_folded[pos] = 0U;
g_r2_eqs[pos].y = (uint8_t)y2; g_r2_eqs[pos].z = (uint8_t)z2; g_r2_eqs[pos].m = (uint8_t)m2;
g_r2_eqs[pos].rhs = s1 ? 1U : 0U; } uint32_t a2_m[25]; for (int i = 0; i < 25; i++) a2_m[i] = 0U;
int c_tot = s1 ? 1 : 0; for (int x = 0; x < 5; x++) { if (!((m2 >> x) & 1)) continue;
int dst = rb2 + x, src_l = KECCAK_PI_SRC[dst]; int sx, sy; divmod5_u16(src_l, &sy, &sx);
int src = (z2 - (int)KECCAK_RHO[src_l] + 64) & 63; int sz = src & 31; a2_m[src_l] ^= 1U << sz;
int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31; for (int yy = 0; yy < 5; yy++) {
int ob = (yy << 2) + yy; a2_m[ob + xm1] ^= 1U << sz; a2_m[ob + xp1] ^= 1U << szm1; }
if (sz == 0 && ((dC2[xp1] >> 31) & 1U)) c_tot ^= 1;
if (src >= 32 && (((LOCKED_dA2[src_l] ^ dD2[sx]) >> sz) & 1U)) c_tot ^= 1; }
int max_hr = (g_cfg_fold_mode >= 3) ? 4 : ((g_cfg_fold_mode >= 2) ? 1 : 0); int tot_hr = 0, possible = 1;
uint32_t b1_lin[25]; for (int i = 0; i < 25; i++) b1_lin[i] = 0U;
uint32_t extra_masks[8][25]; uint8_t extra_rhs[8]; int n_extra = 0; for (int y1 = 0; y1 < 5 && possible; y1++) {
int rb1 = (y1 << 2) + y1; for (int z1 = 0; z1 < 32 && possible; z1++) { uint8_t gm = 0;
for (int x1 = 0; x1 < 5; x1++) if ((a2_m[rb1 + x1] >> z1) & 1U) gm |= (uint8_t)(1U << x1);
if (!gm) continue;
if (y1 == 0 && (gm & 1U)) c_tot ^= (int)((KECCAK_RC[1] >> z1) & 1ULL);
uint8_t din1 = 0, dout1 = 0; for (int x1 = 0; x1 < 5; x1++) {
if ((LOCKED_dB1[rb1 + x1] >> z1) & 1U) din1 |= (uint8_t)(1U << x1);
uint32_t db = (LOCKED_dA2[rb1 + x1] >> z1) & 1U; if (x1 == 0 && y1 == 0) db ^= (g_dRC1 >> z1) & 1U;
if (db) dout1 |= (uint8_t)(1U << x1); }
uint8_t sols[32]; int ns = 0; for (int u = 0; u < 32; u++) { if (din1 == 0) { sols[ns++] = (uint8_t)u; }
else if ((uint8_t)(chi_tbl[u] ^ chi_tbl[u ^ din1]) == dout1) sols[ns++] = (uint8_t)u; }
int found_lm = -1, found_lc = 0; for (int lm = 0; lm < 32; lm++) {
int c0 = (pure_popcnt32((uint32_t)(gm & chi_tbl[sols[0]])) & 1)
^ (pure_popcnt32((uint32_t)(lm & sols[0])) & 1); int ok = 1; for (int k = 1; k < ns; k++) {
int ck = (pure_popcnt32((uint32_t)(gm & chi_tbl[sols[k]])) & 1)
^ (pure_popcnt32((uint32_t)(lm & sols[k])) & 1); if (ck != c0) { ok = 0; break; } }
if (ok) { found_lm = lm; found_lc = c0; break; } }
if (found_lm >= 0) { c_tot ^= found_lc;
for (int xx = 0; xx < 5; xx++) if ((found_lm >> xx) & 1U) b1_lin[rb1 + xx] ^= 1U << z1;
continue; } if (tot_hr + 1 > max_hr) { possible = 0; break; }
uint32_t seen_hmask[8]; uint8_t cand_mf[8], cand_rf[8], cand_lm[8], cand_lc[8]; int n_cand_h = 0;
for (int mf = 1; mf < 32; mf++) { for (int rf = 0; rf < 2; rf++) { uint8_t sh[16]; int nsh = 0;
uint32_t hbits = 0U; for (int k = 0; k < ns; k++) { if ((pure_popcnt32((uint32_t)(mf & sols[k])) & 1) == rf) {
if (nsh < 16) sh[nsh] = sols[k];
nsh++; hbits |= 1U << sols[k]; } } if (nsh * 2 != ns) continue;
int dup_h = 0; for (int d = 0; d < n_cand_h; d++) if (seen_hmask[d] == hbits) { dup_h = 1; break; }
if (dup_h) continue;
int h_lm = -1, h_lc = 0; for (int lm = 0; lm < 32; lm++) {
int c0 = (pure_popcnt32((uint32_t)(gm & chi_tbl[sh[0]])) & 1)
^ (pure_popcnt32((uint32_t)(lm & sh[0])) & 1); int ok = 1; for (int k = 1; k < nsh; k++) {
int ck = (pure_popcnt32((uint32_t)(gm & chi_tbl[sh[k]])) & 1)
^ (pure_popcnt32((uint32_t)(lm & sh[k])) & 1); if (ck != c0) { ok = 0; break; } }
if (ok) { h_lm = lm; h_lc = c0; break; } }
if (h_lm >= 0 && n_cand_h < 8) { seen_hmask[n_cand_h] = hbits;
cand_mf[n_cand_h] = (uint8_t)mf; cand_rf[n_cand_h] = (uint8_t)rf; cand_lm[n_cand_h] = (uint8_t)h_lm;
cand_lc[n_cand_h] = (uint8_t)h_lc; n_cand_h++; } } } if (n_cand_h > 0 && n_extra < 8) {
int pick = (g_cfg_flat_choice >= 0 && g_cfg_flat_choice < n_cand_h) ? g_cfg_flat_choice : 0;
for (int l = 0; l < 25; l++) extra_masks[n_extra][l] = 0U;
for (int xx = 0; xx < 5; xx++) if ((cand_mf[pick] >> xx) & 1U) extra_masks[n_extra][rb1 + xx] ^= 1U << z1;
extra_rhs[n_extra] = cand_rf[pick]; n_extra++; tot_hr += 1; c_tot ^= (int)cand_lc[pick];
for (int xx = 0; xx < 5; xx++) if ((cand_lm[pick] >> xx) & 1U) b1_lin[rb1 + xx] ^= 1U << z1;
continue; } if (tot_hr + 2 <= max_hr && n_extra + 2 <= 8) { int got2 = 0;
for (int m1f = 1; m1f < 32 && !got2; m1f++) { for (int m2f = m1f + 1; m2f < 32 && !got2; m2f++) {
for (int r1f = 0; r1f < 2 && !got2; r1f++) { for (int r2f = 0; r2f < 2 && !got2; r2f++) { uint8_t sq[32]; int nsq = 0;
for (int k = 0; k < ns; k++) { if ((pure_popcnt32((uint32_t)(m1f & sols[k])) & 1) == r1f &&
(pure_popcnt32((uint32_t)(m2f & sols[k])) & 1) == r2f) sq[nsq++] = sols[k]; } if (nsq * 4 != ns) continue;
int q_lm = -1, q_lc = 0; for (int lm = 0; lm < 32; lm++) {
int c0 = (pure_popcnt32((uint32_t)(gm & chi_tbl[sq[0]])) & 1)
^ (pure_popcnt32((uint32_t)(lm & sq[0])) & 1); int ok = 1; for (int k = 1; k < nsq; k++) {
int ck = (pure_popcnt32((uint32_t)(gm & chi_tbl[sq[k]])) & 1)
^ (pure_popcnt32((uint32_t)(lm & sq[k])) & 1); if (ck != c0) { ok = 0; break; } }
if (ok) { q_lm = lm; q_lc = c0; break; } }
if (q_lm >= 0) { for (int l = 0; l < 25; l++) { extra_masks[n_extra][l] = 0U; extra_masks[n_extra + 1][l] = 0U; }
for (int xx = 0; xx < 5; xx++) { if ((m1f >> xx) & 1U) extra_masks[n_extra][rb1 + xx] ^= 1U << z1;
if ((m2f >> xx) & 1U) extra_masks[n_extra + 1][rb1 + xx] ^= 1U << z1; }
extra_rhs[n_extra] = (uint8_t)r1f; extra_rhs[n_extra + 1] = (uint8_t)r2f; n_extra += 2; tot_hr += 2; c_tot ^= q_lc;
for (int xx = 0; xx < 5; xx++) if ((q_lm >> xx) & 1U) b1_lin[rb1 + xx] ^= 1U << z1;
got2 = 1; } } } } } if (got2) continue; }
possible = 0; } } if (possible && g_n_polar0 + n_extra + 1 <= MAX_POLAR0) {
if (tot_hr == 4 && g_w2_rem_bits <= 20) possible = 0; }
if (possible && g_n_polar0 + n_extra + 1 <= MAX_POLAR0) { for (int ex = 0; ex < n_extra; ex++) {
for (int l = 0; l < 25; l++) g_polar0_mask[g_n_polar0][l] = extra_masks[ex][l];
g_polar0_rhs[g_n_polar0] = extra_rhs[ex]; g_n_polar0++; }
for (int l = 0; l < 25; l++) g_polar0_mask[g_n_polar0][l] = b1_lin[l];
g_polar0_rhs[g_n_polar0] = (uint8_t)(c_tot & 1); g_n_polar0++; g_w2_rem_bits--;
for (int ei = 0; ei < g_n_r2_eqs; ei++) {
if (g_r2_eqs[ei].y == (uint8_t)y2 && g_r2_eqs[ei].z == (uint8_t)z2 && g_r2_eqs[ei].m == (uint8_t)m2) {
g_r2_is_folded[ei] = 1U; } } } } } } uint32_t live_A1[25]; for (int i = 0; i < 25; i++) live_A1[i] = 0U;
for (int e = 0; e < g_n_r1_eqs + g_n_polar0; e++) { uint32_t eq_a1[25];
for (int i = 0; i < 25; i++) eq_a1[i] = 0U;
if (e < g_n_r1_eqs) { int ey = g_r1_eqs[e].y, ez = g_r1_eqs[e].z, em = g_r1_eqs[e].m;
int rb = (ey << 2) + ey; for (int x = 0; x < 5; x++) { if (!((em >> x) & 1)) continue;
int dst = rb + x, src_l = KECCAK_PI_SRC[dst]; int sx, sy; divmod5_u16(src_l, &sy, &sx);
int sz = (ez - (int)(KECCAK_RHO[src_l] & 31U) + 32) & 31; eq_a1[src_l] ^= 1U << sz;
int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31; for (int yy = 0; yy < 5; yy++) {
int ob = (yy << 2) + yy; eq_a1[ob + xm1] ^= 1U << sz; eq_a1[ob + xp1] ^= 1U << szm1; } } } else {
int pidx = e - g_n_r1_eqs; for (int dst = 0; dst < 25; dst++) { uint32_t mask = g_polar0_mask[pidx][dst];
while (mask) { int nz = pure_lsb64((uint64_t)mask);
int src_l = KECCAK_PI_SRC[dst]; int sx, sy; divmod5_u16(src_l, &sy, &sx);
int sz = (nz - (int)(KECCAK_RHO[src_l] & 31U) + 32) & 31; eq_a1[src_l] ^= 1U << sz;
int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31; for (int yy = 0; yy < 5; yy++) {
int ob = (yy << 2) + yy; eq_a1[ob + xm1] ^= 1U << sz; eq_a1[ob + xp1] ^= 1U << szm1; } mask ^= 1U << nz; } } }
for (int i = 0; i < 25; i++) live_A1[i] |= eq_a1[i]; }
for (int y = 0; y < 5; y++) { int rb = (y << 2) + y;
for (int z = 0; z < 32; z++) { uint8_t lm = 0;
for (int x = 0; x < 5; x++) if ((live_A1[rb + x] >> z) & 1U) lm |= (uint8_t)(1U << x);
g_row_live_mask[(y << 5) + z] = lm; } } }
static void init_lin8(void) { for (int m = 0; m < 256; m++) { Vec256 v;
v256_zero(&v); for (int s = 0; s < 256; s++) { if (g_par8[(uint32_t)(m & s)]) v.w[s >> 6] |= 1ULL << (s & 63); }
g_lin8[m] = v; } ops_add(OPCAT_INIT, 262144ULL, 0ULL); }
static int derive_w2_quad(uint8_t din, uint8_t dout, uint8_t *m1_o, uint8_t *m2_o, uint8_t *om_o) { uint8_t pts[8];
int np = 0; for (int u = 0; u < 32; u++) {
if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout && np < 8) pts[np++] = (uint8_t)u; }
if (np != 8) return 0;
uint8_t u0 = pts[0], v[3] = {0, 0, 0}, piv[5] = {0, 0, 0, 0, 0}; int nv = 0; for (int i = 1; i < 8 && nv < 3; i++) {
uint8_t t = (uint8_t)(pts[i] ^ u0), orig = t; while (t) { int msb = pure_msb64((uint64_t)t);
if (piv[msb]) t ^= piv[msb];
else { piv[msb] = t; v[nv++] = orig; break; } } }
if (nv != 3) return 0;
uint8_t f0 = chi5_u8(u0);
uint8_t d01 = (uint8_t)(f0 ^ chi5_u8((uint8_t)(u0 ^ v[0])) ^ chi5_u8((uint8_t)(u0 ^ v[1])) ^ chi5_u8((uint8_t)(u0 ^ v[0] ^ v[1])));
uint8_t d02 = (uint8_t)(f0 ^ chi5_u8((uint8_t)(u0 ^ v[0])) ^ chi5_u8((uint8_t)(u0 ^ v[2])) ^ chi5_u8((uint8_t)(u0 ^ v[0] ^ v[2])));
uint8_t d12 = (uint8_t)(f0 ^ chi5_u8((uint8_t)(u0 ^ v[1])) ^ chi5_u8((uint8_t)(u0 ^ v[2])) ^ chi5_u8((uint8_t)(u0 ^ v[1] ^ v[2])));
uint8_t om = (uint8_t)(d01 | d02 | d12); if (om == 0) return 0;
int s01 = (d01 != 0), s02 = (d02 != 0), s12 = (d12 != 0); int c1[3] = {0, 0, 0}, c2[3] = {0, 0, 0};
if (s01) { c1[0] = 1; c1[2] = s12; c2[1] = 1; c2[2] = s02; }
else if (s02) { c1[0] = 1; c1[1] = s12; c2[2] = 1; c2[1] = s01; }
else { c1[1] = 1; c1[0] = s02; c2[2] = 1; c2[0] = s01; }
uint8_t m1 = 0, m2 = 0; for (int m = 1; m < 32; m++) { int p0 = pure_popcnt32((uint32_t)(m & v[0])) & 1;
int p1 = pure_popcnt32((uint32_t)(m & v[1])) & 1; int p2 = pure_popcnt32((uint32_t)(m & v[2])) & 1;
if (!m1 && p0 == c1[0] && p1 == c1[1] && p2 == c1[2]) m1 = (uint8_t)m;
if (!m2 && p0 == c2[0] && p1 == c2[1] && p2 == c2[2]) m2 = (uint8_t)m; }
if (!m1 || !m2) return 0;
*m1_o = m1; *m2_o = m2; *om_o = om;
return 1; }
static void init_pas_flat_tables(void) { uint8_t chi_tbl[32];
for (int v = 0; v < 32; v++) chi_tbl[v] = chi5_u8((uint8_t)v);
for (int lm = 0; lm < 32; lm++) { g_pas_n_uopts[lm] = 0;
if (lm == 0) continue;
for (int m = 1; m < 32; m++) { for (int r = 0; r < 2; r++) { uint8_t pts[16]; int np = 0;
for (int v = 0; v < 32; v++) { if ((pure_popcnt32((uint32_t)(m & v)) & 1) == r) pts[np++] = (uint8_t)v; }
uint8_t a0 = pts[0], f0 = chi_tbl[a0]; int ok = 1; for (int i = 1; i < 16 && ok; i++) {
for (int j = i + 1; j < 16; j++) { uint8_t w = (uint8_t)(a0 ^ pts[i] ^ pts[j]);
if (((f0 ^ chi_tbl[pts[i]] ^ chi_tbl[pts[j]] ^ chi_tbl[w]) & (uint8_t)lm) != 0) { ok = 0; break; } } }
if (ok && g_pas_n_uopts[lm] < 32) { PasFlatOpt *op = &g_pas_uopts[lm][g_pas_n_uopts[lm]++];
op->m_a = (uint8_t)m; op->rhs_a = (uint8_t)r; op->m_b = 0; op->rhs_b = 0;
op->has_quad = 0; op->m1 = 0; op->m2 = 0; op->aout = 0; } } } if (g_pas_n_uopts[lm] > 0) continue;
for (int e1 = 1; e1 < 32; e1++) { int p1 = pure_msb64((uint64_t)e1);
for (int e2 = e1 + 1; e2 < 32; e2++) { int p2 = pure_msb64((uint64_t)e2);
if (p2 <= p1) continue;
if ((e2 >> p1) & 1) continue;
for (int r1 = 0; r1 < 2; r1++) { for (int r2 = 0; r2 < 2; r2++) { uint8_t pts[8]; int np = 0;
for (int v = 0; v < 32; v++) { if ((pure_popcnt32((uint32_t)(e1 & v)) & 1) == r1 &&
(pure_popcnt32((uint32_t)(e2 & v)) & 1) == r2) pts[np++] = (uint8_t)v; } if (np != 8) continue;
uint8_t a0 = pts[0], f0 = chi_tbl[a0]; int ok = 1; for (int i = 1; i < 8 && ok; i++) {
for (int j = i + 1; j < 8; j++) { uint8_t w = (uint8_t)(a0 ^ pts[i] ^ pts[j]);
if (((f0 ^ chi_tbl[pts[i]] ^ chi_tbl[pts[j]] ^ chi_tbl[w]) & (uint8_t)lm) != 0) { ok = 0; break; } } }
if (ok && g_pas_n_uopts[lm] < 32) { PasFlatOpt *op = &g_pas_uopts[lm][g_pas_n_uopts[lm]++];
op->m_a = (uint8_t)e1; op->rhs_a = (uint8_t)r1; op->m_b = (uint8_t)e2; op->rhs_b = (uint8_t)r2;
op->has_quad = 0; op->m1 = 0; op->m2 = 0; op->aout = 0; } } } } } if (g_pas_n_uopts[lm] > 0) continue;
for (int a = 0; a < 5; a++) { int aout = MOD5[a + 2];
for (int r1 = 0; r1 < 2; r1++) { for (int r2 = 0; r2 < 2; r2++) {
PasFlatOpt *op = &g_pas_uopts[lm][g_pas_n_uopts[lm]++]; op->m_a = (uint8_t)(1U << a); op->rhs_a = (uint8_t)r1;
op->m_b = (uint8_t)(1U << aout); op->rhs_b = (uint8_t)r2; op->has_quad = 1; op->m1 = (uint8_t)(1U << MOD5[a + 3]);
op->m2 = (uint8_t)(1U << MOD5[a + 4]); op->aout = (uint8_t)aout; } } } } }
static void init_act_w2_tables(void) { for (int ri = 0; ri < g_n_act; ri++) { uint8_t dout = g_act_rows[ri].dout;
uint8_t lm = g_row_live_mask[((int)g_act_rows[ri].y << 5) + (int)g_act_rows[ri].z]; uint8_t w2m = 0, dw2m = 0;
int8_t pref = -1; for (int x = 0; x < 5; x++) { uint8_t din = (uint8_t)(1U << x);
int valid = 0; for (int u = 0; u < 32; u++) {
if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout) { valid = 1; break; } }
if (!valid) continue;
w2m |= din; uint8_t m1 = 0, m2 = 0, om = 0; int hq = derive_w2_quad(din, dout, &m1, &m2, &om);
if (!hq || (om & lm) == 0) { dw2m |= din;
if (pref < 0) pref = (int8_t)x; } }
if (pref < 0 && w2m) pref = (int8_t)pure_lsb64((uint64_t)w2m);
g_act_w2_mask[ri] = w2m; g_act_dead_w2[ri] = dw2m; g_act_pref_x[ri] = pref; } }
static int er2_decompose_row_quad(uint8_t din, uint8_t dout, uint8_t gm, uint8_t *l0_out, uint8_t *c0_out,
uint8_t m1_o[2], uint8_t c1_o[2], uint8_t m2_o[2], uint8_t c2_o[2]) { uint8_t T[32]; int nt = 0;
for (int u = 0; u < 32; u++) {
if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout) T[nt++] = (uint8_t)u; }
if (nt <= 0) { *l0_out = 0; *c0_out = 0; return 0; }
uint8_t u0 = T[0]; uint8_t piv[5] = {0,0,0,0,0}, bas[5]; int dim = 0; for (int i = 1; i < nt; i++) {
uint8_t v = (uint8_t)(T[i] ^ u0), orig = v; while (v) { int msb = pure_msb64((uint64_t)v);
if (piv[msb]) v ^= piv[msb];
else { piv[msb] = v; bas[dim++] = orig; break; } } }
uint8_t fv[32];
for (int u = 0; u < 32; u++) fv[u] = (uint8_t)(pure_popcnt32((uint32_t)(chi5_u8((uint8_t)u) & gm)) & 1);
uint8_t rem[5]; for (int i = 0; i < dim; i++) rem[i] = bas[i];
int nrem = dim; uint8_t pair_a[2], pair_b[2]; int npairs = 0; while (npairs < 2) { int fi = -1, fj = -1;
for (int i = 0; i < nrem && fi < 0; i++) { for (int j = i + 1; j < nrem; j++) {
int b2 = fv[u0] ^ fv[u0 ^ rem[i]] ^ fv[u0 ^ rem[j]] ^ fv[u0 ^ rem[i] ^ rem[j]]; if (b2) { fi = i; fj = j; break; } } }
if (fi < 0) break;
uint8_t ei = rem[fi], ej = rem[fj]; pair_a[npairs] = ei; pair_b[npairs] = ej; npairs++; uint8_t next_rem[5];
int nn = 0; for (int k = 0; k < nrem; k++) { if (k == fi || k == fj) continue;
uint8_t v = rem[k]; int ai = fv[u0] ^ fv[u0 ^ v] ^ fv[u0 ^ ei] ^ fv[u0 ^ v ^ ei];
int aj = fv[u0] ^ fv[u0 ^ v] ^ fv[u0 ^ ej] ^ fv[u0 ^ v ^ ej]; if (aj) v ^= ei;
if (ai) v ^= ej;
next_rem[nn++] = v; } for (int k = 0; k < nn; k++) rem[k] = next_rem[k];
nrem = nn; } uint8_t full_bas[5]; int nfb = 0;
for (int t = 0; t < npairs; t++) { full_bas[nfb++] = pair_a[t]; full_bas[nfb++] = pair_b[t]; }
for (int k = 0; k < nrem; k++) full_bas[nfb++] = rem[k];
for (int t = 0; t < npairs; t++) { uint8_t dm[2] = {0, 0};
for (int side = 0; side < 2; side++) { int idx = (t << 1) + side;
for (int m = 1; m < 32; m++) { int ok = 1;
for (int k = 0; k < nfb; k++) { int want = (k == idx) ? 1 : 0;
if ((pure_popcnt32((uint32_t)(m & full_bas[k])) & 1) != want) { ok = 0; break; } }
if (ok) { dm[side] = (uint8_t)m; break; } } }
m1_o[t] = dm[0]; c1_o[t] = (uint8_t)(pure_popcnt32((uint32_t)(dm[0] & u0)) & 1);
m2_o[t] = dm[1]; c2_o[t] = (uint8_t)(pure_popcnt32((uint32_t)(dm[1] & u0)) & 1); } uint8_t l0 = 0, c0 = 0;
for (int m = 0; m < 32; m++) { int first_v = -1, ok = 1;
for (int i = 0; i < nt; i++) { uint8_t u = T[i];
int gv = fv[u] ^ (pure_popcnt32((uint32_t)(m & u)) & 1); for (int t = 0; t < npairs; t++) {
int b1 = (pure_popcnt32((uint32_t)(m1_o[t] & u)) & 1) ^ (int)c1_o[t];
int b2 = (pure_popcnt32((uint32_t)(m2_o[t] & u)) & 1) ^ (int)c2_o[t]; gv ^= (b1 & b2); }
if (first_v < 0) first_v = gv;
else if (gv != first_v) { ok = 0; break; } }
if (ok) { l0 = (uint8_t)m; c0 = (uint8_t)first_v; break; } }
*l0_out = l0; *c0_out = c0;
return npairs; }
static void init_early_r2_tables(void) { uint32_t W_dA2[25]; compute_delta_wrap32(LOCKED_dA2, W_dA2);
uint32_t dA2_pre[25]; for (int i = 0; i < 25; i++) dA2_pre[i] = LOCKED_dA2[i];
dA2_pre[0] ^= g_dRC1; uint32_t a2m_all[MAX_R2_EQS][25]; uint8_t c_all[MAX_R2_EQS];
for (int e = 0; e < g_n_r2_eqs; e++) { for (int i = 0; i < 25; i++) a2m_all[e][i] = 0U;
int y2 = (int)g_r2_eqs[e].y, z2 = (int)g_r2_eqs[e].z; uint8_t m2 = g_r2_eqs[e].m; uint8_t c_e = g_r2_eqs[e].rhs;
for (int x2 = 0; x2 < 5; x2++) { if (!((m2 >> x2) & 1U)) continue;
int dst = (int)MUL5[y2] + x2; c_e ^= (uint8_t)((W_dA2[dst] >> z2) & 1U); int src_l = KECCAK_PI_SRC[dst];
int sx, sy; divmod5_u16(src_l, &sy, &sx); int sz = (z2 - (int)(KECCAK_RHO[src_l] & 31U) + 32) & 31;
a2m_all[e][src_l] ^= 1U << sz; int xm1 = MOD5[sx + 4], xp1 = MOD5[sx + 1], szm1 = (sz - 1) & 31;
for (int yy = 0; yy < 5; yy++) { int ob = (yy << 2) + yy;
a2m_all[e][ob + xm1] ^= 1U << sz; a2m_all[e][ob + xp1] ^= 1U << szm1; } }
c_e ^= (uint8_t)(pure_popcnt32(a2m_all[e][0] & (uint32_t)(KECCAK_RC[1] & 0xFFFFFFFFULL)) & 1); c_all[e] = c_e; }
uint8_t r1_din[160], r1_dout[160]; for (int y1 = 0; y1 < 5; y1++) { int rb = (int)MUL5[y1];
for (int z1 = 0; z1 < 32; z1++) { uint8_t din = 0, dout = 0;
for (int x1 = 0; x1 < 5; x1++) { if ((LOCKED_dB1[rb + x1] >> z1) & 1U) din |= (uint8_t)(1U << x1);
if ((dA2_pre[rb + x1] >> z1) & 1U) dout |= (uint8_t)(1U << x1); }
r1_din[(y1 << 5) + z1] = din; r1_dout[(y1 << 5) + z1] = dout; } }
typedef struct { uint32_t mask; uint8_t hr; } Er2Cand; Er2Cand cands[320]; int nc = 0;
for (int i = 0; i < g_n_r2_eqs; i++) { if (g_r2_is_folded[i]) continue;
int hr_tot = 0; for (int y1 = 0; y1 < 5; y1++) { int rb = (int)MUL5[y1];
for (int z1 = 0; z1 < 32; z1++) { uint8_t gm = 0;
for (int x1 = 0; x1 < 5; x1++) if ((a2m_all[i][rb + x1] >> z1) & 1U) gm |= (uint8_t)(1U << x1);
if (!gm) continue;
uint8_t l0, c0, m1[2], c1[2], m2[2], c2[2];
hr_tot += er2_decompose_row_quad(r1_din[(y1<<5)+z1], r1_dout[(y1<<5)+z1], gm, &l0, &c0, m1, c1, m2, c2); } }
if (hr_tot <= MAX_ER2_ANDS && nc < 320) { cands[nc].mask = 1U << i;
cands[nc].hr = (uint8_t)hr_tot; nc++; } for (int j = i + 1; j < g_n_r2_eqs; j++) { if (g_r2_is_folded[j]) continue;
int hr_p = 0; for (int y1 = 0; y1 < 5 && hr_p <= 7; y1++) { int rb = (int)MUL5[y1];
for (int z1 = 0; z1 < 32 && hr_p <= 7; z1++) { uint8_t gm = 0;
for (int x1 = 0; x1 < 5; x1++) if (((a2m_all[i][rb + x1] ^ a2m_all[j][rb + x1]) >> z1) & 1U) gm |= (uint8_t)(1U << x1);
if (!gm) continue;
uint8_t l0, c0, m1[2], c1[2], m2[2], c2[2];
hr_p += er2_decompose_row_quad(r1_din[(y1<<5)+z1], r1_dout[(y1<<5)+z1], gm, &l0, &c0, m1, c1, m2, c2); } }
if (hr_p <= 7 && nc < 320) { cands[nc].mask = (1U << i) | (1U << j);
cands[nc].hr = (uint8_t)hr_p; nc++; } } } for (int i = 1; i < nc; i++) { Er2Cand key = cands[i];
int p = i - 1; while (p >= 0 && (cands[p].hr > key.hr ||
(cands[p].hr == key.hr && pure_popcnt32(cands[p].mask) > pure_popcnt32(key.mask)))) { cands[p + 1] = cands[p]; p--; }
cands[p + 1] = key; } uint32_t ind_piv[32]; memset(ind_piv, 0, sizeof(ind_piv)); g_n_er2_eqs = 0; g_n_er2_af = 0;
for (int ci = 0; ci < nc && g_n_er2_eqs < MAX_ER2_EQS; ci++) { uint32_t v = cands[ci].mask;
int is_ind = 0; while (v) { int msb = pure_msb32(v);
if (ind_piv[msb]) v ^= ind_piv[msb];
else { ind_piv[msb] = v; is_ind = 1; break; } }
if (!is_ind) continue;
int eid = g_n_er2_eqs++; g_er2_eid_mask[eid] = cands[ci].mask; uint32_t am[25];
for (int l = 0; l < 25; l++) am[l] = 0U;
uint8_t c_tot = 0U; uint32_t em = cands[ci].mask; while (em) { int b = pure_lsb32(em); em &= em - 1U;
for (int l = 0; l < 25; l++) am[l] ^= a2m_all[b][l];
c_tot ^= c_all[b]; } for (int l = 0; l < 25; l++) g_er2_lin_b1[eid][l] = 0U;
int na = 0; for (int y1 = 0; y1 < 5; y1++) { int rb = (int)MUL5[y1];
for (int z1 = 0; z1 < 32; z1++) { uint8_t gm = 0;
for (int x1 = 0; x1 < 5; x1++) if ((am[rb + x1] >> z1) & 1U) gm |= (uint8_t)(1U << x1);
if (!gm) continue;
uint8_t l0 = 0, c0 = 0, m1[2], c1[2], m2[2], c2[2];
int hr = er2_decompose_row_quad(r1_din[(y1<<5)+z1], r1_dout[(y1<<5)+z1], gm, &l0, &c0, m1, c1, m2, c2); c_tot ^= c0;
for (int x1 = 0; x1 < 5; x1++) if ((l0 >> x1) & 1U) g_er2_lin_b1[eid][rb + x1] ^= 1U << z1;
for (int t = 0; t < hr && na < MAX_ER2_ANDS; t++) { uint8_t fids[2];
uint8_t ms[2] = { m1[t], m2[t] }; for (int side = 0; side < 2; side++) { int found = -1;
for (int k = 0; k < g_n_er2_af; k++) {
if (g_er2_af_y[k] == (uint8_t)y1 && g_er2_af_z[k] == (uint8_t)z1 && g_er2_af_m[k] == ms[side]) { found = k; break; } }
if (found < 0 && g_n_er2_af < MAX_ER2_AF) { found = g_n_er2_af++;
g_er2_af_y[found] = (uint8_t)y1; g_er2_af_z[found] = (uint8_t)z1; g_er2_af_m[found] = ms[side]; }
fids[side] = (uint8_t)found; } g_er2_and_f1[eid][na] = fids[0]; g_er2_and_c1[eid][na] = c1[t];
g_er2_and_f2[eid][na] = fids[1]; g_er2_and_c2[eid][na] = c2[t]; na++; } } } g_er2_const[eid] = c_tot;
g_er2_n_ands[eid] = (uint8_t)na; } int n_er2_forms = g_n_er2_eqs + g_n_er2_af;
memset(g_pas_er2_inc, 0, sizeof(g_pas_er2_inc)); for (int pid = 0; pid < g_n_pas_hg; pid++) {
int y = (int)g_pas_hg_y[pid], z = (int)g_pas_hg_z[pid]; int rb = (int)MUL5[y]; for (int x = 0; x < 5; x++) {
uint32_t e_a1[25], b1_out[25]; for (int i = 0; i < 25; i++) e_a1[i] = 0U;
e_a1[rb + x] = 1U << z; keccak_L32(e_a1, b1_out); for (int fi = 0; fi < n_er2_forms; fi++) { int par = 0;
if (fi < g_n_er2_eqs) { uint32_t acc = 0U;
for (int l = 0; l < 25; l++) acc ^= (b1_out[l] & g_er2_lin_b1[fi][l]);
par = pure_parity32(acc); } else { int af = fi - g_n_er2_eqs;
int ar = (int)MUL5[g_er2_af_y[af]], az = (int)g_er2_af_z[af]; uint8_t am = g_er2_af_m[af];
for (int ax = 0; ax < 5; ax++) if (((am >> ax) & 1U) && ((b1_out[ar + ax] >> az) & 1U)) par ^= 1; }
if (par) g_pas_er2_inc[pid][x][fi >> 6] |= 1ULL << (fi & 63); } } }
memset(g_act_w2_er2_inc, 0, sizeof(g_act_w2_er2_inc)); for (int ri = 0; ri < g_n_act; ri++) {
int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z; int rb = (int)MUL5[y]; uint8_t dout = g_act_rows[ri].dout;
for (int di = 0; di < 5; di++) { uint8_t din = g_act_w2_din[ri][di];
if (!din) continue;
uint8_t m1 = 0, m2 = 0, om = 0; if (!derive_w2_quad(din, dout, &m1, &m2, &om)) continue;
uint32_t e_a1[25], b1_out[25]; for (int i = 0; i < 25; i++) e_a1[i] = 0U;
for (int x = 0; x < 5; x++) if ((om >> x) & 1U) e_a1[rb + x] = 1U << z;
keccak_L32(e_a1, b1_out); for (int fi = 0; fi < n_er2_forms; fi++) { int par = 0;
if (fi < g_n_er2_eqs) { uint32_t acc = 0U;
for (int l = 0; l < 25; l++) acc ^= (b1_out[l] & g_er2_lin_b1[fi][l]);
par = pure_parity32(acc); } else { int af = fi - g_n_er2_eqs;
int ar = (int)MUL5[g_er2_af_y[af]], az = (int)g_er2_af_z[af]; uint8_t am = g_er2_af_m[af];
for (int ax = 0; ax < 5; ax++) if (((am >> ax) & 1U) && ((b1_out[ar + ax] >> az) & 1U)) par ^= 1; }
if (par) g_act_w2_er2_inc[ri][di][fi >> 6] |= 1ULL << (fi & 63); } } } }
static void solver_init(void) { init_byte_luts(); init_theta32_inv(); init_chi_tables(); init_lin8();
g_dRC0 = (uint32_t)((KECCAK_RC[0] ^ pure_rotl64(KECCAK_RC[0], 32U)) & 0xFFFFFFFFULL);
g_dRC1 = (uint32_t)((KECCAK_RC[1] ^ pure_rotl64(KECCAK_RC[1], 32U)) & 0xFFFFFFFFULL);
g_dRC2 = (uint32_t)((KECCAK_RC[2] ^ pure_rotl64(KECCAK_RC[2], 32U)) & 0xFFFFFFFFULL);
keccak_L_inv32(LOCKED_dB1, g_dA1); g_n_act = 0; g_n_pas = 0; for (int y = 0; y < 5; y++) { int rb = (y << 2) + y;
for (int z = 0; z < 32; z++) { uint8_t dout = 0;
for (int x = 0; x < 5; x++) { uint32_t bit = (g_dA1[rb + x] >> z) & 1U;
if (x == 0 && y == 0) bit ^= (g_dRC0 >> z) & 1U;
dout |= (uint8_t)(bit << x); } if (dout == 0) { g_pas_rows[g_n_pas].y = (uint8_t)y;
g_pas_rows[g_n_pas].z = (uint8_t)z; g_n_pas++; } else { g_act_rows[g_n_act].y = (uint8_t)y;
g_act_rows[g_n_act].z = (uint8_t)z; g_act_rows[g_n_act].dout = dout; g_n_act++; } } }
g_n_db_vars = (g_n_act << 2) + g_n_act; g_n_vars = g_n_db_vars << 1; g_n_lits = g_n_vars << 1;
g_md_vwords = (g_n_db_vars + 63) >> 6; g_mu_vwords = (g_n_vars + 63) >> 6; for (int v = 0; v < g_n_vars; v++) {
int ri, br; if (v < g_n_db_vars) { divmod5_u16(v, &ri, &br); }
else { divmod5_u16(v - g_n_db_vars, &ri, &br); br += 5; }
g_var_ri[v] = (uint8_t)ri; g_var_br[v] = (uint8_t)br; } init_md_and_cap_conds(); init_mu(); init_r1_and_polar0();
init_pas_flat_tables(); init_act_w2_tables(); g_n_pas_hg = 0; for (int pi = 0; pi < g_n_pas; pi++) {
int y = (int)g_pas_rows[pi].y, z = (int)g_pas_rows[pi].z; uint8_t lm = g_row_live_mask[(y << 5) + z];
if (!lm || g_n_pas_hg >= MAX_PAS_ROWS) continue;
int pid = g_n_pas_hg++; g_pas_hg_y[pid] = (uint8_t)y; g_pas_hg_z[pid] = (uint8_t)z; g_pas_hg_lm[pid] = lm;
int rb = (y << 2) + y; for (int aout = 0; aout < 5; aout++) { uint64_t sa[25], sb[25];
uint32_t b1_q[25]; for (int i = 0; i < 25; i++) sa[i] = 0ULL;
sa[rb + aout] = (1ULL << z) | (1ULL << (z + 32)); keccak_L64(sa, sb);
for (int i = 0; i < 25; i++) b1_q[i] = (uint32_t)(sb[i] & 0xFFFFFFFFULL);
g_pas_r1_inc[pid][aout][0] = 0ULL; g_pas_r1_inc[pid][aout][1] = 0ULL; g_pas_r1_inc[pid][aout][2] = 0ULL;
for (int e = 0; e < g_n_r1_eqs; e++) { int rbe = (int)MUL5[g_r1_eqs[e].y], ez = (int)g_r1_eqs[e].z;
uint8_t em = g_r1_eqs[e].m; int bq = 0;
for (int x = 0; x < 5; x++) if ((em >> x) & 1U) bq ^= (int)((b1_q[rbe + x] >> ez) & 1U);
if (bq & 1) g_pas_r1_inc[pid][aout][e >> 6] |= 1ULL << (e & 63); }
for (int p = 0; p < g_n_polar0; p++) { int e = g_n_r1_eqs + p;
uint32_t acc = 0U; for (int l = 0; l < 25; l++) acc ^= (b1_q[l] & g_polar0_mask[p][l]);
if (pure_parity32(acc)) g_pas_r1_inc[pid][aout][e >> 6] |= 1ULL << (e & 63); } } }
for (int ri = 0; ri < g_n_act; ri++) { for (int s = 0; s < 5; s++) { g_act_w2_din[ri][s] = 0;
g_act_w2_m1[ri][s] = 0; g_act_w2_m2[ri][s] = 0; g_act_w2_r1_inc[ri][s][0] = 0ULL; g_act_w2_r1_inc[ri][s][1] = 0ULL;
g_act_w2_r1_inc[ri][s][2] = 0ULL; } int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z;
uint8_t dout = g_act_rows[ri].dout; int slot = 0; for (int din = 1; din < 32 && slot < 5; din++) {
if (g_chi_w[din] != 2) continue;
if (!((g_chi_valid_mask[dout] >> din) & 1U)) continue;
uint8_t m1 = 0, m2 = 0, om = 0; if (derive_w2_quad((uint8_t)din, dout, &m1, &m2, &om)) {
g_act_w2_din[ri][slot] = (uint8_t)din; g_act_w2_m1[ri][slot] = m1; g_act_w2_m2[ri][slot] = m2;
uint64_t sa[25], sb[25]; uint32_t b1_q[25]; int rb = (y << 2) + y; for (int i = 0; i < 25; i++) sa[i] = 0ULL;
for (int x = 0; x < 5; x++) if ((om >> x) & 1U) sa[rb + x] = (1ULL << z) | (1ULL << (z + 32));
keccak_L64(sa, sb); for (int i = 0; i < 25; i++) b1_q[i] = (uint32_t)(sb[i] & 0xFFFFFFFFULL);
for (int e = 0; e < g_n_r1_eqs; e++) { int rbe = (int)MUL5[g_r1_eqs[e].y], ez = (int)g_r1_eqs[e].z;
uint8_t em = g_r1_eqs[e].m; int bq = 0;
for (int x = 0; x < 5; x++) if ((em >> x) & 1U) bq ^= (int)((b1_q[rbe + x] >> ez) & 1U);
if (bq & 1) g_act_w2_r1_inc[ri][slot][e >> 6] |= 1ULL << (e & 63); }
for (int p = 0; p < g_n_polar0; p++) { int e = g_n_r1_eqs + p;
uint32_t acc = 0U; for (int l = 0; l < 25; l++) acc ^= (b1_q[l] & g_polar0_mask[p][l]);
if (pure_parity32(acc)) g_act_w2_r1_inc[ri][slot][e >> 6] |= 1ULL << (e & 63); }
slot++; } } } init_early_r2_tables(); memset(g_dp_table, 0, sizeof(g_dp_table));
ops_add(OPCAT_INIT, 43500000ULL, (uint64_t)DP_WORDS); }
/* ==================== 5. Phase 1: Generalized CDCL + Dual-EGauss + chi_5-GAC Solver ==================== */
#define REASON_DEC    0
#define REASON_CLAUSE 1
#define REASON_CHI5   2
#define REASON_XORD   3
#define REASON_XORU   4
static inline int p1_lit_make(int v, int vb) { return (v << 1) | ((vb & 1) ^ 1); }
static inline int p1_lit_var(int l) { return l >> 1; }
static inline int p1_lit_sign(int l) { return l & 1; }
static inline int p1_lit_val(int l) { int8_t v = g_ws.p1.val[l >> 1]; return (v < 0) ? -1 : (v ^ (l & 1)); }
static inline int p1_var_better(const Phase1SolverWS *s, int a, int b) { uint32_t aa = s->act[a], ab = s->act[b];
return (aa > ab) || (aa == ab && a < b); }
static inline uint64_t p1_heap_up(Phase1SolverWS *s, int i) { int v = (int)s->heap[i]; uint32_t av = s->act[v];
uint64_t steps = 0ULL; while (i > 0) { int p = (i - 1) >> 1;
int pv = (int)s->heap[p]; uint32_t apv = s->act[pv]; if (apv > av || (apv == av && pv < v)) break;
s->heap[i] = (int16_t)pv; s->heap_pos[pv] = (int16_t)i; i = p; steps++; } s->heap[i] = (int16_t)v;
s->heap_pos[v] = (int16_t)i; return steps; }
static inline uint64_t p1_heap_down(Phase1SolverWS *s, int i) { int n = s->heap_sz; int v = (int)s->heap[i];
uint32_t av = s->act[v]; uint64_t steps = 0ULL; while (1) { int l = (i << 1) + 1;
if (l >= n) break;
int r = l + 1; int best = l; if (r < n && p1_var_better(s, (int)s->heap[r], (int)s->heap[l])) best = r;
int bv = (int)s->heap[best]; uint32_t abv = s->act[bv]; if (av > abv || (av == abv && v < bv)) break;
s->heap[i] = (int16_t)bv; s->heap_pos[bv] = (int16_t)i; i = best; steps++; } s->heap[i] = (int16_t)v;
s->heap_pos[v] = (int16_t)i; return steps; }
static inline uint64_t p1_heap_insert(Phase1SolverWS *s, int v) { int i = s->heap_sz++; s->heap[i] = (int16_t)v;
s->heap_pos[v] = (int16_t)i; return p1_heap_up(s, i); }
static int p1_enqueue(int v, int val, uint8_t rtype, int32_t rid, uint16_t chi_rm);
static inline int p1_add_bin_watch(Phase1SolverWS *s, int l0, int l1) {
    if (s->bin_cnt + 2 > MAX_BIN_SLOTS) return 0;
    int s0 = s->bin_cnt++, s1 = s->bin_cnt++;
    s->bin_other[s0] = (int16_t)l1; s->bin_next[s0] = s->bin_head[l0 ^ 1]; s->bin_head[l0 ^ 1] = (int16_t)s0;
    s->bin_other[s1] = (int16_t)l0; s->bin_next[s1] = s->bin_head[l1 ^ 1]; s->bin_head[l1 ^ 1] = (int16_t)s1;
    return 1;
}
static int p1_prop_bin(int true_lit) {
    Phase1SolverWS *s = &g_ws.p1;
    int16_t w = s->bin_head[true_lit];
    while (w >= 0) {
        int ol = (int)s->bin_other[w];
        int ov = p1_lit_val(ol);
        ops_add(OPCAT_P1, 8ULL, 0ULL);
        if (ov < 0) {
            p1_enqueue(p1_lit_var(ol), p1_lit_sign(ol) ^ 1, REASON_CLAUSE, -(true_lit + 2), 0);
        } else if (ov == 0) {
            s->confl_len = 2;
            s->confl_lits[0] = (int16_t)(true_lit ^ 1);
            s->confl_lits[1] = (int16_t)ol;
            ops_add(OPCAT_P1, 10ULL, 0ULL);
            return 0;
        }
        w = s->bin_next[w];
    }
    return 1;
}
static void rebuild_md_col(void) {
    memset(g_md_col, 0, sizeof(g_md_col));
    memset(g_md_col_wt, 0, sizeof(g_md_col_wt));
    for (int r = 0; r < g_n_md; r++) {
        int rw = r >> 6; uint64_t rm = 1ULL << (r & 63);
        for (int w = 0; w < g_md_vwords; w++) {
            uint64_t m = g_md[r][w];
            while (m) {
                int b = pure_lsb64(m); m &= m - 1ULL;
                int v = (w << 6) + b;
                g_md_col[v][rw] |= rm; g_md_col_wt[v]++;
            }
        }
    }
    g_md_col_valid = 1;
}
static inline void p1_find_two_md_mk(const Phase1SolverWS *s, int r, int *piv_o, int *sec_o) {
    int piv_c = -1, sec_c = -1; uint16_t best_w = 0xFFFFU; uint64_t scanned = 0ULL;
    for (int w = 0; w < g_md_vwords; w++) {
        uint64_t m = g_md[r][w] & s->unassigned[w];
        while (m) {
            int b = pure_lsb64(m); m &= m - 1ULL;
            int c = (w << 6) + b; scanned++;
            uint16_t cw = g_md_col_wt[c];
            if (cw < best_w) {
                if (piv_c >= 0) sec_c = piv_c;
                piv_c = c; best_w = cw;
            } else if (sec_c < 0) {
                sec_c = c;
            }
            if (best_w == 1U && sec_c >= 0) break;
        }
        if (best_w == 1U && sec_c >= 0) break;
    }
    ops_add(OPCAT_P1, 20ULL + (scanned << 3), 6ULL);
    *piv_o = piv_c; *sec_o = sec_c;
}
#ifndef FREESTANDING_BUILD
static void rebuild_mu_col(void) {
    memset(g_mu_col, 0, sizeof(g_mu_col));
    memset(g_mu_col_wt, 0, sizeof(g_mu_col_wt));
    for (int r = 0; r < g_n_mu; r++) {
        int rw = r >> 6; uint64_t rm = 1ULL << (r & 63);
        for (int w = 0; w < g_mu_vwords; w++) {
            uint64_t m = g_mu[r][w];
            while (m) {
                int b = pure_lsb64(m); m &= m - 1ULL;
                int v = (w << 6) + b;
                g_mu_col[v][rw] |= rm; g_mu_col_wt[v]++;
            }
        }
    }
    g_mu_col_valid = 1;
}
static inline void p1_find_two_mu_mk(const Phase1SolverWS *s, int r, int *piv_o, int *sec_o) {
    int piv_c = -1, sec_c = -1; uint16_t best_w = 0xFFFFU; uint64_t scanned = 0ULL;
    for (int w = 0; w < g_mu_vwords; w++) {
        uint64_t m = g_mu[r][w] & s->unassigned[w];
        while (m) {
            int b = pure_lsb64(m); m &= m - 1ULL;
            int c = (w << 6) + b; scanned++;
            uint16_t cw = g_mu_col_wt[c];
            if (cw < best_w) {
                if (piv_c >= 0) sec_c = piv_c;
                piv_c = c; best_w = cw;
            } else if (sec_c < 0) {
                sec_c = c;
            }
            if (best_w == 1U && sec_c >= 0) break;
        }
        if (best_w == 1U && sec_c >= 0) break;
    }
    ops_add(OPCAT_P1, 28ULL + (scanned << 3), 12ULL);
    *piv_o = piv_c; *sec_o = sec_c;
}
#endif
static int p1_enqueue(int v, int val, uint8_t rtype, int32_t rid, uint16_t chi_rm) { Phase1SolverWS *s = &g_ws.p1;
if (s->val[v] >= 0) { ops_add(OPCAT_P1, 4ULL, 0ULL);
return (s->val[v] == (int8_t)val) ? 1 : 0; } s->val[v] = (int8_t)val; int ri = (int)g_var_ri[v];
int br = (int)g_var_br[v];
if (s->w2_bias_mode == 0 || s->w2_bias_mode == 3 || v >= g_n_db_vars || g_act_w2_mask[ri] == 0) {
s->saved_phase[v] = (int8_t)val; } else if (s->w2_bias_mode == 1 && val == 0) { s->saved_phase[v] = 0; }
s->level[v] = (int16_t)s->dec_level; s->rtype[v] = rtype; s->rid[v] = rid; s->chi_rmask[v] = chi_rm;
uint64_t vm = 1ULL << (v & 63); int vw = v >> 6; s->unassigned[vw] &= ~vm;
if (s->dec_level == 0) s->seen_lvl0[vw] |= vm;
if (val) s->val_bits[vw] |= vm;
else s->val_bits[vw] &= ~vm;
if (g_cfg_chi5_inc) {
    s->row_surv_stack[s->trail_sz] = s->row_surv[ri];
    uint32_t col = g_chi_col32[g_act_rows[ri].dout][br];
    s->row_surv[ri] &= val ? col : (~col);
}
uint16_t bm = (uint16_t)(1U << br); s->row_known[ri] |= bm; if (val) s->row_vals[ri] |= bm;
else s->row_vals[ri] &= (uint16_t)(~bm);
s->trail[s->trail_sz++] = (int16_t)v; ops_add(OPCAT_P1, 28ULL, 0ULL); return 1; }
static void p1_backtrack(int lvl) { Phase1SolverWS *s = &g_ws.p1; uint64_t popped = 0ULL, hsteps = 0ULL;
while (s->trail_sz > s->trail_lim[lvl]) { int v = s->trail[--s->trail_sz];
s->val[v] = -1; uint64_t vm = 1ULL << (v & 63); int vw = v >> 6; s->unassigned[vw] |= vm; s->val_bits[vw] &= ~vm;
int ri = (int)g_var_ri[v]; int br = (int)g_var_br[v]; uint16_t bm = (uint16_t)(1U << br);
if (g_cfg_chi5_inc) { s->row_surv[ri] = s->row_surv_stack[s->trail_sz]; s->row_last_surv[ri] = 0U; }
s->row_known[ri] &= (uint16_t)(~bm); s->row_vals[ri] &= (uint16_t)(~bm);
if (s->heap_pos[v] < 0) hsteps += 1ULL + p1_heap_insert(s, v);
popped++; } s->dec_level = lvl; s->qhead = s->trail_sz; ops_add(OPCAT_P1, 8ULL + (popped << 5) + (hsteps << 4), 0ULL);
}
static void p1_move_md_nb(int r, int old_nb, int new_nb) { Phase1SolverWS *s = &g_ws.p1;
if (old_nb == new_nb) { ops_add(OPCAT_P1, 2ULL, 0ULL); return; }
uint64_t steps = 0ULL; if (old_nb >= 0) { int16_t *pp = &s->md_nb_head[old_nb];
while (*pp >= 0) { steps++;
if (*pp == r) { *pp = s->md_nb_next[r]; break; }
pp = &s->md_nb_next[*pp]; } } s->md_nonbasic[r] = (int16_t)new_nb;
if (new_nb >= 0) { s->md_nb_next[r] = s->md_nb_head[new_nb]; s->md_nb_head[new_nb] = (int16_t)r; }
ops_add(OPCAT_P1, 12ULL + (steps << 3), 0ULL); }
static void p1_move_mu_nb(int r, int old_nb, int new_nb) { Phase1SolverWS *s = &g_ws.p1;
if (old_nb == new_nb) { ops_add(OPCAT_P1, 2ULL, 0ULL); return; }
uint64_t steps = 0ULL; if (old_nb >= 0) { int16_t *pp = &s->mu_nb_head[old_nb];
while (*pp >= 0) { steps++;
if (*pp == r) { *pp = s->mu_nb_next[r]; break; }
pp = &s->mu_nb_next[*pp]; } } s->mu_nonbasic[r] = (int16_t)new_nb;
if (new_nb >= 0) { s->mu_nb_next[r] = s->mu_nb_head[new_nb]; s->mu_nb_head[new_nb] = (int16_t)r; }
ops_add(OPCAT_P1, 12ULL + (steps << 3), 0ULL); }
static inline int p1_find_nb_md256(const Phase1SolverWS *s, int r, int bc) {
const Vec256 *md_v = (const Vec256 *)(const void *)g_md[r];
const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned; int bc_blk = bc >> 8; uint64_t bsc = 0ULL;
for (int blk = 0; blk < 3; blk++) { bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&md_v[blk]);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
if (blk < 2 && blk != bc_blk && _mm256_testz_si256(va, vb)) continue;
Vec256 mv; _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
Vec256 mv; v256_and_out(&mv, &md_v[blk], &un_v[blk]);
#endif
if (blk == 2) mv.w[3] = 0ULL;
if (blk == bc_blk) mv.w[(bc >> 6) & 3] &= ~(1ULL << (bc & 63));
if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) != 0ULL) { int k = mv.w[0] ? 0 : (mv.w[1] ? 1 : (mv.w[2] ? 2 : 3));
uint64_t w256 = (bsc << 1) + bsc; ops_add(OPCAT_P1, 14ULL + (bsc << 3) + w256, w256);
return (((blk << 2) + k) << 6) + pure_lsb64(mv.w[k]); } } ops_add(OPCAT_P1, 47ULL, 9ULL); return -1; }
static inline void p1_find_two_md256(const Phase1SolverWS *s, int r, int *piv_o, int *sec_o) {
const Vec256 *md_v = (const Vec256 *)(const void *)g_md[r];
const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned; int piv_c = -1, sec_c = -1; uint64_t bsc = 0ULL;
for (int blk = 0; blk < 3 && sec_c < 0; blk++) { bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&md_v[blk]);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
if (blk < 2 && _mm256_testz_si256(va, vb)) continue;
Vec256 mv; _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
Vec256 mv; v256_and_out(&mv, &md_v[blk], &un_v[blk]);
#endif
if (blk == 2) mv.w[3] = 0ULL;
if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) == 0ULL) continue;
for (int k = 0; k < 4; k++) { uint64_t m = mv.w[k];
if (!m) continue;
int w = (blk << 2) + k; int c = (w << 6) + pure_lsb64(m); if (piv_c < 0) { piv_c = c;
m &= m - 1ULL; if (m) { sec_c = (w << 6) + pure_lsb64(m); break; }
} else { sec_c = c;
break; } } } uint64_t w256 = (bsc << 1) + bsc; ops_add(OPCAT_P1, 18ULL + (bsc << 3) + w256, w256);
*piv_o = piv_c;
*sec_o = sec_c;
}
static inline int p1_find_nb_mu256(const Phase1SolverWS *s, int r, int bc) {
const Vec256 *mu_v = (const Vec256 *)(const void *)g_mu[r];
const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned; int bc_blk = bc >> 8; uint64_t bsc = 0ULL;
for (int blk = 0; blk < 6; blk++) { bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&mu_v[blk]);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]);
if (blk != bc_blk && _mm256_testz_si256(va, vb)) continue;
Vec256 mv; _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
Vec256 mv; v256_and_out(&mv, &mu_v[blk], &un_v[blk]);
#endif
if (blk == bc_blk) mv.w[(bc >> 6) & 3] &= ~(1ULL << (bc & 63));
if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) != 0ULL) { int k = mv.w[0] ? 0 : (mv.w[1] ? 1 : (mv.w[2] ? 2 : 3));
uint64_t w256 = (bsc << 1) + bsc; ops_add(OPCAT_P1, 14ULL + (bsc << 3) + w256, w256);
return (((blk << 2) + k) << 6) + pure_lsb64(mv.w[k]); } } ops_add(OPCAT_P1, 80ULL, 18ULL); return -1; }
static inline void p1_find_two_mu256(const Phase1SolverWS *s, int r, int *piv_o, int *sec_o) {
const Vec256 *mu_v = (const Vec256 *)(const void *)g_mu[r];
const Vec256 *un_v = (const Vec256 *)(const void *)s->unassigned; int piv_c = -1, sec_c = -1; uint64_t bsc = 0ULL;
for (int blk = 0; blk < 6 && sec_c < 0; blk++) { bsc++;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i va = _mm256_loadu_si256((const __m256i *)(const void *)&mu_v[blk]);
__m256i vb = _mm256_loadu_si256((const __m256i *)(const void *)&un_v[blk]); if (_mm256_testz_si256(va, vb)) continue;
Vec256 mv; _mm256_storeu_si256((__m256i *)(void *)&mv, _mm256_and_si256(va, vb));
#else
Vec256 mv; v256_and_out(&mv, &mu_v[blk], &un_v[blk]);
#endif
if ((mv.w[0] | mv.w[1] | mv.w[2] | mv.w[3]) == 0ULL) continue;
for (int k = 0; k < 4; k++) { uint64_t m = mv.w[k];
if (!m) continue;
int w = (blk << 2) + k; int c = (w << 6) + pure_lsb64(m); if (piv_c < 0) { piv_c = c;
m &= m - 1ULL; if (m) { sec_c = (w << 6) + pure_lsb64(m); break; }
} else { sec_c = c;
break; } } } uint64_t w256 = (bsc << 1) + bsc; ops_add(OPCAT_P1, 18ULL + (bsc << 3) + w256, w256);
*piv_o = piv_c;
*sec_o = sec_c;
}
static int p1_eval_md(int r, int skip_v, int *hi_out) { Phase1SolverWS *s = &g_ws.p1; if (!hi_out) {
const Vec256 *md_v = (const Vec256 *)(const void *)g_md[r];
const Vec256 *vb_v = (const Vec256 *)(const void *)s->val_bits;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i x0 = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&md_v[0]),
_mm256_loadu_si256((const __m256i *)(const void *)&vb_v[0]));
__m256i x1 = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&md_v[1]),
_mm256_loadu_si256((const __m256i *)(const void *)&vb_v[1]));
__m256i x2 = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&md_v[2]),
_mm256_loadu_si256((const __m256i *)(const void *)&vb_v[2]));
x2 = _mm256_and_si256(x2, _mm256_setr_epi64x(-1LL, -1LL, -1LL, 0LL));
x0 = _mm256_xor_si256(_mm256_xor_si256(x0, x1), x2);
__m128i h = _mm_xor_si128(_mm256_castsi256_si128(x0), _mm256_extracti128_si256(x0, 1));
uint64_t acc = (uint64_t)_mm_cvtsi128_si64(h) ^ (uint64_t)_mm_extract_epi64(h, 1);
#else
Vec256 a0, a1, a2; v256_and_out(&a0, &md_v[0], &vb_v[0]); v256_and_out(&a1, &md_v[1], &vb_v[1]);
v256_and_out(&a2, &md_v[2], &vb_v[2]); a2.w[3] = 0ULL; v256_xor(&a0, &a1); v256_xor(&a0, &a2);
uint64_t acc = a0.w[0] ^ a0.w[1] ^ a0.w[2] ^ a0.w[3];
#endif
if (skip_v >= 0) { int sw = skip_v >> 6;
acc ^= (g_md[r][sw] & s->val_bits[sw]) & (1ULL << (skip_v & 63)); } ops_add(OPCAT_P1, 24ULL, 11ULL);
return (int)s->md_rhs[r] ^ pure_parity64(acc); } uint64_t acc = 0ULL, nbits = 0ULL; int hi_l = -1, hi_v = -1;
for (int w = 0; w < g_md_vwords; w++) { uint64_t m = g_md[r][w];
if (skip_v >= 0 && w == (skip_v >> 6)) m &= ~(1ULL << (skip_v & 63));
acc ^= (m & s->val_bits[w]); while (m) { int b = pure_lsb64(m), v = (w << 6) + b;
if (s->level[v] > hi_l) { hi_l = s->level[v]; hi_v = v; }
m &= m - 1ULL; nbits++; } }
*hi_out = hi_v;
ops_add(OPCAT_P1, 48ULL + (nbits << 4), 0ULL); return (int)s->md_rhs[r] ^ pure_parity64(acc); }
static int p1_eval_mu(int r, int skip_v, int *hi_out) { Phase1SolverWS *s = &g_ws.p1; if (!hi_out) {
const Vec256 *mu_v = (const Vec256 *)(const void *)g_mu[r];
const Vec256 *vb_v = (const Vec256 *)(const void *)s->val_bits;
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i x = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&mu_v[0]),
_mm256_loadu_si256((const __m256i *)(const void *)&vb_v[0])); for (int blk = 1; blk < 6; blk++) {
__m256i t = _mm256_and_si256(_mm256_loadu_si256((const __m256i *)(const void *)&mu_v[blk]),
_mm256_loadu_si256((const __m256i *)(const void *)&vb_v[blk])); x = _mm256_xor_si256(x, t); }
__m128i h = _mm_xor_si128(_mm256_castsi256_si128(x), _mm256_extracti128_si256(x, 1));
uint64_t acc = (uint64_t)_mm_cvtsi128_si64(h) ^ (uint64_t)_mm_extract_epi64(h, 1);
#else
Vec256 acc_v, t_v; v256_and_out(&acc_v, &mu_v[0], &vb_v[0]); for (int blk = 1; blk < 6; blk++) {
v256_and_out(&t_v, &mu_v[blk], &vb_v[blk]); v256_xor(&acc_v, &t_v); }
uint64_t acc = acc_v.w[0] ^ acc_v.w[1] ^ acc_v.w[2] ^ acc_v.w[3];
#endif
if (skip_v >= 0) { int sw = skip_v >> 6;
acc ^= (g_mu[r][sw] & s->val_bits[sw]) & (1ULL << (skip_v & 63)); } ops_add(OPCAT_P1, 36ULL, 23ULL);
return (int)s->mu_rhs[r] ^ pure_parity64(acc); } uint64_t acc = 0ULL, nbits = 0ULL; int hi_l = -1, hi_v = -1;
for (int w = 0; w < g_mu_vwords; w++) { uint64_t m = g_mu[r][w];
if (skip_v >= 0 && w == (skip_v >> 6)) m &= ~(1ULL << (skip_v & 63));
acc ^= (m & s->val_bits[w]); while (m) { int b = pure_lsb64(m), v = (w << 6) + b;
if (s->level[v] > hi_l) { hi_l = s->level[v]; hi_v = v; }
m &= m - 1ULL; nbits++; } }
*hi_out = hi_v;
ops_add(OPCAT_P1, 72ULL + (nbits << 4), 0ULL); return (int)s->mu_rhs[r] ^ pure_parity64(acc); }
static void p1_confl_md(int r) { Phase1SolverWS *s = &g_ws.p1; s->confl_len = 0;
for (int w = 0; w < g_md_vwords; w++) { uint64_t m = g_md[r][w];
while (m) { int b = pure_lsb64(m), v = (w << 6) + b;
s->confl_lits[s->confl_len++] = (int16_t)p1_lit_make(v, s->val[v] ^ 1); m &= m - 1ULL; } }
uint64_t cl = (uint64_t)s->confl_len; ops_add(OPCAT_P1, 44ULL + (cl << 4), 0ULL); }
static void p1_confl_mu(int r) { Phase1SolverWS *s = &g_ws.p1; s->confl_len = 0;
for (int w = 0; w < g_mu_vwords; w++) { uint64_t m = g_mu[r][w];
while (m) { int b = pure_lsb64(m), v = (w << 6) + b;
s->confl_lits[s->confl_len++] = (int16_t)p1_lit_make(v, s->val[v] ^ 1); m &= m - 1ULL; } }
uint64_t cl = (uint64_t)s->confl_len; ops_add(OPCAT_P1, 76ULL + (cl << 4), 0ULL); }
static int p1_prop_md(int v) { Phase1SolverWS *s = &g_ws.p1; int16_t *pp = &s->md_nb_head[v]; while (*pp >= 0) {
int r = *pp, bc = g_md_basic[r]; int new_nb = p1_find_nb_md256(s, r, bc); if (new_nb >= 0) {
*pp = s->md_nb_next[r];
s->md_nonbasic[r] = (int16_t)new_nb; s->md_nb_next[r] = s->md_nb_head[new_nb]; s->md_nb_head[new_nb] = (int16_t)r;
ops_add(OPCAT_P1, 14ULL, 0ULL); } else { int need = p1_eval_md(r, bc, NULL);
pp = &s->md_nb_next[r]; if (s->val[bc] < 0) { ops_add(OPCAT_P1, 5ULL, 0ULL);
p1_enqueue(bc, need, REASON_XORD, r, 0); } else { ops_add(OPCAT_P1, 6ULL, 0ULL);
if (s->val[bc] != need) { p1_confl_md(r); return 0; } } } }
int r = s->md_basic_of_var[v]; ops_add(OPCAT_P1, 4ULL, 0ULL); if (r >= 0) { int piv_c = -1, sec_c = -1;
if (g_cfg_md_mode == 1) p1_find_two_md_mk(s, r, &piv_c, &sec_c);
else p1_find_two_md256(s, r, &piv_c, &sec_c);
if (piv_c < 0) {
if (s->val[v] != p1_eval_md(r, v, NULL)) { p1_confl_md(r); return 0; }
} else if (sec_c < 0) { p1_move_md_nb(r, s->md_nonbasic[r], piv_c);
p1_enqueue(piv_c, p1_eval_md(r, piv_c, NULL), REASON_XORD, r, 0); } else { int pw = piv_c >> 6;
uint64_t pm = 1ULL << (piv_c & 63); s->md_basic_of_var[v] = -1; g_md_basic[r] = (int16_t)piv_c;
s->md_basic_of_var[piv_c] = (int16_t)r; p1_move_md_nb(r, s->md_nonbasic[r], sec_c); int16_t dirty[MAX_MD_ROWS];
int n_dirty = 0; uint64_t elim_cnt = 0ULL; const Vec256 *src = (const Vec256 *)(const void *)g_md[r];
Vec256 s0 = src[0], s1 = src[1], s2 = src[2], s3 = src[3]; uint8_t mr = s->md_rhs[r];
#ifndef FREESTANDING_BUILD
g_md_piv_tot++;
#endif
if (g_cfg_md_mode == 1) {
    int rw_r = r >> 6; uint64_t rm_r = 1ULL << (r & 63);
    int r_bits[64], n_rb = 0;
    for (int w = 0; w < g_md_vwords; w++) {
        uint64_t m = g_md[r][w];
        while (m) { int b = pure_lsb64(m); m &= m - 1ULL; if (n_rb < 64) r_bits[n_rb++] = (w << 6) + b; }
    }
    uint64_t col_flips = 0ULL; int col_wt_ok = (n_rb < 64);
    uint64_t cm_words[8]; for (int cw = 0; cw < 8; cw++) cm_words[cw] = g_md_col[piv_c][cw];
    cm_words[rw_r] &= ~rm_r;
    for (int cw = 0; cw < 8; cw++) {
        uint64_t cmw = cm_words[cw];
        while (cmw) {
            int rb2 = pure_lsb64(cmw); cmw &= cmw - 1ULL;
            int r2 = (cw << 6) + rb2; uint64_t rm2 = 1ULL << rb2;
            Vec256 *dst = (Vec256 *)(void *)g_md[r2];
            if (col_wt_ok) {
                for (int bi = 0; bi < n_rb; bi++) {
                    int col = r_bits[bi], w = col >> 6; uint64_t bm = 1ULL << (col & 63);
                    if (g_md[r2][w] & bm) { g_md_col[col][cw] &= ~rm2; g_md_col_wt[col]--; }
                    else { g_md_col[col][cw] |= rm2; g_md_col_wt[col]++; }
                    col_flips++;
                }
            }
            v256_xor(&dst[0], &s0); v256_xor(&dst[1], &s1); v256_xor(&dst[2], &s2); v256_xor(&dst[3], &s3); s->md_rhs[r2] ^= mr;
            int onb = s->md_nonbasic[r2];
            if (onb < 0 || !((g_md[r2][onb >> 6] >> (onb & 63)) & 1ULL)) dirty[n_dirty++] = (int16_t)r2;
            elim_cnt++;
        }
    }
    if (!col_wt_ok) { rebuild_md_col(); col_flips += 4000ULL; }
#ifndef FREESTANDING_BUILD
    if (elim_cnt == 0) g_md_piv_zero++;
    g_md_elim_tot += elim_cnt;
#endif
    uint64_t w_el = elim_cnt ? (4ULL + ((elim_cnt << 3) + (elim_cnt << 2))) : 0ULL;
    uint64_t s_el = 48ULL + ((elim_cnt << 3) + (elim_cnt << 2)) + (col_flips << 3) + ((uint64_t)n_rb << 2);
    ops_add(OPCAT_P1, s_el + w_el, w_el);
} else {
    for (int r2 = 0; r2 < g_n_md; r2++) { if (r2 != r && (g_md[r2][pw] & pm)) { Vec256 *dst = (Vec256 *)(void *)g_md[r2];
    v256_xor(&dst[0], &s0); v256_xor(&dst[1], &s1); v256_xor(&dst[2], &s2); v256_xor(&dst[3], &s3); s->md_rhs[r2] ^= mr;
    int onb = s->md_nonbasic[r2];
    if (onb < 0 || !((g_md[r2][onb >> 6] >> (onb & 63)) & 1ULL)) dirty[n_dirty++] = (int16_t)r2;
    elim_cnt++; } }
#ifndef FREESTANDING_BUILD
    if (elim_cnt == 0) g_md_piv_zero++;
    g_md_elim_tot += elim_cnt;
#endif
    uint64_t w_el = 4ULL + ((elim_cnt << 3) + (elim_cnt << 2));
    uint64_t s_el = 20ULL + ((uint64_t)g_n_md << 2) + ((elim_cnt << 3) + (elim_cnt << 2));
    ops_add(OPCAT_P1, s_el + w_el, w_el);
} int confl_r = -1; for (int di = 0; di < n_dirty; di++) {
int r2 = dirty[di], bc2 = g_md_basic[r2], onb = s->md_nonbasic[r2]; int nb2 = p1_find_nb_md256(s, r2, bc2);
if (nb2 >= 0) p1_move_md_nb(r2, onb, nb2);
else { int hi2 = -1, need2 = p1_eval_md(r2, bc2, &hi2);
p1_move_md_nb(r2, onb, hi2); if (s->val[bc2] < 0) p1_enqueue(bc2, need2, REASON_XORD, r2, 0);
else if (s->val[bc2] != need2 && confl_r < 0) confl_r = r2; } }
if (confl_r >= 0) { p1_confl_md(confl_r); return 0; } } }
return 1; }
static int p1_prop_mu(int v) { Phase1SolverWS *s = &g_ws.p1; int16_t *pp = &s->mu_nb_head[v]; while (*pp >= 0) {
int r = *pp, bc = g_mu_basic[r]; int new_nb = p1_find_nb_mu256(s, r, bc); if (new_nb >= 0) {
*pp = s->mu_nb_next[r];
s->mu_nonbasic[r] = (int16_t)new_nb; s->mu_nb_next[r] = s->mu_nb_head[new_nb]; s->mu_nb_head[new_nb] = (int16_t)r;
ops_add(OPCAT_P1, 14ULL, 0ULL); } else { int need = p1_eval_mu(r, bc, NULL);
pp = &s->mu_nb_next[r]; if (s->val[bc] < 0) { ops_add(OPCAT_P1, 5ULL, 0ULL);
p1_enqueue(bc, need, REASON_XORU, r, 0); } else { ops_add(OPCAT_P1, 6ULL, 0ULL);
if (s->val[bc] != need) { p1_confl_mu(r); return 0; } } } }
int r = s->mu_basic_of_var[v]; ops_add(OPCAT_P1, 4ULL, 0ULL); if (r >= 0) { int piv_c = -1, sec_c = -1;
#ifndef FREESTANDING_BUILD
if (g_cfg_mu_mode == 1) p1_find_two_mu_mk(s, r, &piv_c, &sec_c);
else
#endif
p1_find_two_mu256(s, r, &piv_c, &sec_c);
if (piv_c < 0) {
if (s->val[v] != p1_eval_mu(r, v, NULL)) { p1_confl_mu(r); return 0; }
} else if (sec_c < 0) { p1_move_mu_nb(r, s->mu_nonbasic[r], piv_c);
p1_enqueue(piv_c, p1_eval_mu(r, piv_c, NULL), REASON_XORU, r, 0); } else { int pw = piv_c >> 6;
uint64_t pm = 1ULL << (piv_c & 63); s->mu_basic_of_var[v] = -1; g_mu_basic[r] = (int16_t)piv_c;
s->mu_basic_of_var[piv_c] = (int16_t)r; p1_move_mu_nb(r, s->mu_nonbasic[r], sec_c); int16_t dirty[MAX_MU_ROWS];
int n_dirty = 0; uint64_t elim_cnt = 0ULL; const Vec256 *src = (const Vec256 *)(const void *)g_mu[r];
Vec256 s0 = src[0], s1 = src[1], s2 = src[2], s3 = src[3]; Vec256 s4 = src[4], s5 = src[5], s6 = src[6], s7 = src[7];
uint8_t mr = s->mu_rhs[r];
#ifndef FREESTANDING_BUILD
g_mu_piv_tot++;
if (g_cfg_mu_mode == 1) {
    int rw_r = r >> 6; uint64_t rm_r = 1ULL << (r & 63);
    int r_bits[128], n_rb = 0;
    for (int w = 0; w < g_mu_vwords; w++) {
        uint64_t m = g_mu[r][w];
        while (m) { int b = pure_lsb64(m); m &= m - 1ULL; if (n_rb < 128) r_bits[n_rb++] = (w << 6) + b; }
    }
    uint64_t col_flips = 0ULL; int col_wt_ok = (n_rb < 128);
    uint64_t cm_words[3]; for (int cw = 0; cw < 3; cw++) cm_words[cw] = g_mu_col[piv_c][cw];
    cm_words[rw_r] &= ~rm_r;
    for (int cw = 0; cw < 3; cw++) {
        uint64_t cmw = cm_words[cw];
        while (cmw) {
            int rb2 = pure_lsb64(cmw); cmw &= cmw - 1ULL;
            int r2 = (cw << 6) + rb2; uint64_t rm2 = 1ULL << rb2;
            Vec256 *dst = (Vec256 *)(void *)g_mu[r2];
            if (col_wt_ok) {
                for (int bi = 0; bi < n_rb; bi++) {
                    int col = r_bits[bi], w = col >> 6; uint64_t bm = 1ULL << (col & 63);
                    if (g_mu[r2][w] & bm) { g_mu_col[col][cw] &= ~rm2; g_mu_col_wt[col]--; }
                    else { g_mu_col[col][cw] |= rm2; g_mu_col_wt[col]++; }
                    col_flips++;
                }
            }
            v256_xor(&dst[0], &s0); v256_xor(&dst[1], &s1); v256_xor(&dst[2], &s2); v256_xor(&dst[3], &s3);
            v256_xor(&dst[4], &s4); v256_xor(&dst[5], &s5); v256_xor(&dst[6], &s6); v256_xor(&dst[7], &s7);
            s->mu_rhs[r2] ^= mr; int onb = s->mu_nonbasic[r2];
            if (onb < 0 || !((g_mu[r2][onb >> 6] >> (onb & 63)) & 1ULL)) dirty[n_dirty++] = (int16_t)r2;
            elim_cnt++;
        }
    }
    if (!col_wt_ok) { rebuild_mu_col(); col_flips += 4000ULL; }
    if (elim_cnt == 0) g_mu_piv_zero++;
    g_mu_elim_tot += elim_cnt;
    uint64_t w_el = elim_cnt ? (8ULL + ((elim_cnt << 4) + (elim_cnt << 3))) : 0ULL;
    uint64_t s_el = 48ULL + ((elim_cnt << 3) + (elim_cnt << 2)) + (col_flips << 3) + ((uint64_t)n_rb << 2);
    ops_add(OPCAT_P1, s_el + w_el, w_el);
} else
#endif
{
    for (int r2 = 0; r2 < g_n_mu; r2++) { if (r2 != r && (g_mu[r2][pw] & pm)) {
    Vec256 *dst = (Vec256 *)(void *)g_mu[r2]; v256_xor(&dst[0], &s0); v256_xor(&dst[1], &s1);
    v256_xor(&dst[2], &s2); v256_xor(&dst[3], &s3); v256_xor(&dst[4], &s4); v256_xor(&dst[5], &s5);
    v256_xor(&dst[6], &s6); v256_xor(&dst[7], &s7); s->mu_rhs[r2] ^= mr; int onb = s->mu_nonbasic[r2];
    if (onb < 0 || !((g_mu[r2][onb >> 6] >> (onb & 63)) & 1ULL)) dirty[n_dirty++] = (int16_t)r2;
    elim_cnt++; } }
#ifndef FREESTANDING_BUILD
    if (elim_cnt == 0) g_mu_piv_zero++;
    g_mu_elim_tot += elim_cnt;
#endif
    uint64_t w_el = 8ULL + ((elim_cnt << 4) + (elim_cnt << 3));
    uint64_t s_el = 20ULL + ((uint64_t)g_n_mu << 2) + ((elim_cnt << 3) + (elim_cnt << 2));
    ops_add(OPCAT_P1, s_el + w_el, w_el);
} int confl_r = -1; for (int di = 0; di < n_dirty; di++) {
int r2 = dirty[di], bc2 = g_mu_basic[r2], onb = s->mu_nonbasic[r2]; int nb2 = p1_find_nb_mu256(s, r2, bc2);
if (nb2 >= 0) p1_move_mu_nb(r2, onb, nb2);
else { int hi2 = -1, need2 = p1_eval_mu(r2, bc2, &hi2);
p1_move_mu_nb(r2, onb, hi2); if (s->val[bc2] < 0) p1_enqueue(bc2, need2, REASON_XORU, r2, 0);
else if (s->val[bc2] != need2 && confl_r < 0) confl_r = r2; } }
if (confl_r >= 0) { p1_confl_mu(confl_r); return 0; } } }
return 1; }
static int p1_prop_chi5(int ri) { Phase1SolverWS *s = &g_ws.p1; uint8_t dout = g_act_rows[ri].dout;
uint32_t km = (uint32_t)s->row_known[ri], kv = (uint32_t)s->row_vals[ri]; const uint32_t *cols = g_chi_col32[dout];
uint32_t surv; uint64_t nk = 0ULL;
if (g_cfg_chi5_inc) {
    surv = s->row_surv[ri];
    if (surv != 0U && surv == s->row_last_surv[ri]) { ops_add(OPCAT_P1, 4ULL, 0ULL); return 1; }
} else {
    surv = g_chi_valid_mask[dout]; uint32_t tkm = km; while (tkm) {
    int b = pure_lsb32(tkm); tkm &= tkm - 1U; uint32_t c = cols[b]; surv &= ((kv >> b) & 1U) ? c : (~c); nk++; }
}
uint32_t tkm = km;
int base_b = (ri << 2) + ri; if (surv == 0U) { s->confl_len = 0;
tkm = km; while (tkm) { int b = pure_lsb32(tkm); tkm &= tkm - 1U;
int v = (b < 5) ? (base_b + b) : (g_n_db_vars + base_b + (b - 5));
s->confl_lits[s->confl_len++] = (int16_t)p1_lit_make(v, ((kv >> b) & 1U) ^ 1U); }
ops_add(OPCAT_P1, 48ULL + (nk << 4), 0ULL); return 0; } uint32_t ukm = (~km) & 0x3FFU; if (!ukm) {
ops_add(OPCAT_P1, (g_cfg_chi5_inc ? 14ULL : 20ULL) + (nk << 3), 0ULL); if (g_cfg_chi5_inc) s->row_last_surv[ri] = surv; return 1; } if ((surv & (surv - 1U)) == 0U) { int pidx = pure_lsb32(surv);
uint32_t p = (uint32_t)g_chi_pairs[dout][pidx]; uint16_t snap = (uint16_t)km; uint64_t nf = 0ULL; while (ukm) {
int b = pure_lsb32(ukm); ukm &= ukm - 1U; int v = (b < 5) ? (base_b + b) : (g_n_db_vars + base_b + (b - 5));
p1_enqueue(v, (int)((p >> b) & 1U), REASON_CHI5, ri, snap); nf++; }
ops_add(OPCAT_P1, 32ULL + (nk << 3) + (nf << 3), 0ULL); if (g_cfg_chi5_inc) s->row_last_surv[ri] = surv; return 1; } uint32_t forced = 0U, fvals = 0U, tuk = ukm;
uint64_t nu = 0ULL; while (tuk) { int b = pure_lsb32(tuk); tuk &= tuk - 1U;
uint32_t c = cols[b]; if ((surv & c) == 0U) { forced |= 1U << b; }
else if ((surv & (~c)) == 0U) { forced |= 1U << b; fvals |= 1U << b; }
nu++; } ops_add(OPCAT_P1, 24ULL + (nk << 3) + (nu << 3), 0ULL); if (forced) { uint16_t snap = (uint16_t)km;
uint64_t nf = 0ULL; while (forced) { int b = pure_lsb32(forced); forced &= forced - 1U;
int v = (b < 5) ? (base_b + b) : (g_n_db_vars + base_b + (b - 5));
p1_enqueue(v, (int)((fvals >> b) & 1U), REASON_CHI5, ri, snap); nf++; } ops_add(OPCAT_P1, 16ULL + (nf << 3), 0ULL); }
if (g_cfg_chi5_inc) s->row_last_surv[ri] = surv;
return 1; }
static int p1_prop_clauses(int false_lit) { Phase1SolverWS *s = &g_ws.p1; if (s->cl_wcnt == 0) return 1;
int16_t *pp = &s->cl_whead[false_lit]; while (*pp >= 0) { int wi = *pp;
ops_add(OPCAT_P1, 10ULL, 0ULL); if (p1_lit_val(s->cl_wblock[wi]) == 1) { pp = &s->cl_wnext[wi]; continue; }
int32_t cref = s->cl_wcref[wi]; int16_t *cl = &s->arena[cref]; int len = (int)cl[0]; int16_t *lits = &cl[2];
if (lits[0] == (int16_t)false_lit) { lits[0] = lits[1]; lits[1] = (int16_t)false_lit; }
int16_t first = lits[0]; ops_add(OPCAT_P1, 14ULL, 0ULL);
if (p1_lit_val(first) == 1) { s->cl_wblock[wi] = first; pp = &s->cl_wnext[wi]; continue; }
int found = 0; int k; for (k = 2; k < len; k++) { if (p1_lit_val(lits[k]) != 0) {
lits[1] = lits[k]; lits[k] = (int16_t)false_lit;
*pp = s->cl_wnext[wi];
int nwl = (int)lits[1]; s->cl_wblock[wi] = first; s->cl_wnext[wi] = s->cl_whead[nwl]; s->cl_whead[nwl] = (int16_t)wi;
found = 1; break; } } ops_add(OPCAT_P1, ((uint64_t)(k - 1) << 3) + (found ? 16ULL : 0ULL), 0ULL); if (found) continue;
pp = &s->cl_wnext[wi]; if (p1_lit_val(first) == 0) { s->confl_len = len;
for (int i = 0; i < len; i++) s->confl_lits[i] = lits[i];
ops_add(OPCAT_P1, 10ULL + ((uint64_t)len << 2), 0ULL); return 0; }
p1_enqueue(p1_lit_var(first), p1_lit_sign(first) ^ 1, REASON_CLAUSE, cref, 0); } return 1; }
static int p1_prop_all(void) { Phase1SolverWS *s = &g_ws.p1; while (s->qhead < s->trail_sz) {
int v = s->trail[s->qhead++]; int val = s->val[v]; int tlit = p1_lit_make(v, val); int flit = tlit ^ 1;
ops_add(OPCAT_P1, 10ULL, 0ULL);
if (g_cfg_a5_order) {
    if (g_cfg_a5_bin && !p1_prop_bin(tlit)) return 0;
    int ri = (int)g_var_ri[v]; if (!p1_prop_chi5(ri)) return 0;
    if (!p1_prop_clauses(flit)) return 0;
    if (v < g_n_db_vars && !p1_prop_md(v)) return 0;
    if (!p1_prop_mu(v)) return 0;
} else {
    if (g_cfg_a5_bin && !p1_prop_bin(tlit)) return 0;
    if (!p1_prop_clauses(flit)) return 0;
    int ri = (int)g_var_ri[v]; if (!p1_prop_chi5(ri)) return 0;
    if (v < g_n_db_vars && !p1_prop_md(v)) return 0;
    if (!p1_prop_mu(v)) return 0;
} }
return 1; }
static inline void p1_mark_lit(int v, int vn, int clvl, int *pc) { Phase1SolverWS *s = &g_ws.p1;
if (s->seen[v] || s->level[v] == 0) { ops_add(OPCAT_P1, 6ULL, 0ULL); return; }
s->seen[v] = 1; s->seen_lvl0[v >> 6] |= 1ULL << (v & 63); s->seen_stack[s->seen_sp++] = (int16_t)v;
if (g_cfg_a5_vmtf == 2) {
    s->bump_buf[s->bump_cnt++] = (int16_t)v;
    s->act[v] += s->vsids_inc;
    if (s->level[v] >= clvl) (*pc)++;
    else s->learnt[s->learnt_len++] = (int16_t)p1_lit_make(v, vn);
    ops_add(OPCAT_P1, 10ULL, 0ULL);
} else {
    s->act[v] += s->vsids_inc; if (s->act[v] >= (1U << 30)) { for (int i = 0; i < g_n_vars; i++) s->act[i] >>= 16;
    s->vsids_inc >>= 16; if (s->vsids_inc < 16U) s->vsids_inc = 16U;
    ops_add(OPCAT_P1, (uint64_t)g_n_vars << 2, 0ULL); }
    uint64_t hup = (s->heap_pos[v] >= 0) ? p1_heap_up(s, (int)s->heap_pos[v]) : 0ULL; if (s->level[v] >= clvl) (*pc)++;
    else s->learnt[s->learnt_len++] = (int16_t)p1_lit_make(v, vn);
    ops_add(OPCAT_P1, 20ULL + (hup << 4), 0ULL);
} }
static int p1_analyze(int *bt_out) { Phase1SolverWS *s = &g_ws.p1; s->learnt_len = 1; s->seen_sp = 0; s->bump_cnt = 0;
#ifndef FREESTANDING_BUILD
g_p1_confl++;
#endif
int pc = 0, clvl = 0; for (int i = 0; i < s->confl_len; i++) { int lv = s->level[p1_lit_var(s->confl_lits[i])];
if (lv > clvl) clvl = lv; }
ops_add(OPCAT_P1, 16ULL + ((uint64_t)s->confl_len << 3), 0ULL); if (clvl == 0) { *bt_out = -1; return 0; }
for (int i = 0; i < s->confl_len; i++) { int l = s->confl_lits[i];
p1_mark_lit(p1_lit_var(l), p1_lit_sign(l) ^ 1, clvl, &pc); } int idx = s->trail_sz - 1, p = -1; while (1) {
uint64_t skip = 0ULL; while (!s->seen[s->trail[idx]]) { idx--; skip++; }
p = s->trail[idx--]; s->seen[p] = 0; pc--; ops_add(OPCAT_P1, 16ULL + (skip << 3), 0ULL); if (pc <= 0) break;
uint8_t rt = s->rtype[p]; int32_t rid = s->rid[p];
if (rt == REASON_CLAUSE) {
    if (rid < -1) {
        int imp_lit = -(rid + 2);
        ops_add(OPCAT_P1, 8ULL, 0ULL);
        p1_mark_lit(p1_lit_var(imp_lit), p1_lit_sign(imp_lit), clvl, &pc);
    } else {
        int16_t *cl = &s->arena[rid];
        int len = (int)cl[0]; ops_add(OPCAT_P1, 6ULL + ((uint64_t)len << 2), 0ULL); for (int k = 1; k < len; k++) {
        int l = cl[2 + k]; p1_mark_lit(p1_lit_var(l), p1_lit_sign(l) ^ 1, clvl, &pc); }
    }
} else if (rt == REASON_CHI5) {
int ri = (int)rid, bb = (ri << 2) + ri; uint16_t km = s->chi_rmask[p]; ops_add(OPCAT_P1, 45ULL, 0ULL);
for (int b = 0; b < 10; b++) { if ((km >> b) & 1U) { int v = (b < 5) ? (bb + b) : (g_n_db_vars + bb + (b - 5));
if (v != p) p1_mark_lit(v, s->val[v] ^ 1, clvl, &pc); } }
} else if (rt == REASON_XORD) { int r = (int)rid;
uint64_t nbits = 0ULL; int pw = p >> 6; uint64_t n_pm = ~(1ULL << (p & 63)); for (int w = 0; w < g_md_vwords; w++) {
uint64_t m = g_md[r][w] & (~s->seen_lvl0[w]); if (w == pw) m &= n_pm;
while (m) { int b = pure_lsb64(m), v = (w << 6) + b;
p1_mark_lit(v, s->val[v] ^ 1, clvl, &pc); m &= m - 1ULL; nbits++; } } ops_add(OPCAT_P1, 56ULL + (nbits << 4), 0ULL);
} else if (rt == REASON_XORU) { int r = (int)rid;
uint64_t nbits = 0ULL; int pw = p >> 6; uint64_t n_pm = ~(1ULL << (p & 63)); for (int w = 0; w < g_mu_vwords; w++) {
uint64_t m = g_mu[r][w] & (~s->seen_lvl0[w]); if (w == pw) m &= n_pm;
while (m) { int b = pure_lsb64(m), v = (w << 6) + b;
p1_mark_lit(v, s->val[v] ^ 1, clvl, &pc); m &= m - 1ULL; nbits++; } } ops_add(OPCAT_P1, 96ULL + (nbits << 4), 0ULL); }
} s->learnt[0] = (int16_t)p1_lit_make(p, s->val[p] ^ 1); for (int i = 0; i < s->seen_sp; i++) {
int sv = s->seen_stack[i]; s->seen[sv] = 0; s->seen_lvl0[sv >> 6] &= ~(1ULL << (sv & 63)); } int bt = 0;
if (s->learnt_len > 1) { int mi = 1; bt = s->level[p1_lit_var(s->learnt[1])];
for (int i = 2; i < s->learnt_len; i++) { int lv = s->level[p1_lit_var(s->learnt[i])];
if (lv > bt) { bt = lv; mi = i; } }
int16_t tmp = s->learnt[1]; s->learnt[1] = s->learnt[mi]; s->learnt[mi] = tmp; }
*bt_out = bt;
if (g_cfg_a5_vmtf == 2) {
    int need_rs = 0; for (int i = 0; i < s->bump_cnt; i++) if (s->act[(int)s->bump_buf[i]] >= (1U << 30)) need_rs = 1;
    s->vsids_inc += (s->vsids_inc >> 4) + 1U;
    if (need_rs || s->vsids_inc >= (1U << 28)) {
        for (int i = 0; i < g_n_vars; i++) s->act[i] >>= 16;
        s->vsids_inc >>= 16; if (s->vsids_inc < 16U) s->vsids_inc = 16U;
        ops_add(OPCAT_P1, (uint64_t)g_n_vars << 2, 0ULL);
    }
    uint64_t htot = 0ULL;
    if (s->bump_cnt > 8) { for (int i = (s->heap_sz >> 1) - 1; i >= 0; i--) htot += p1_heap_down(s, i); }
    else { for (int i = 0; i < s->bump_cnt; i++) { int bv2 = (int)s->bump_buf[i]; if (s->heap_pos[bv2] >= 0) htot += p1_heap_up(s, (int)s->heap_pos[bv2]); } }
    ops_add(OPCAT_P1, 24ULL + (htot << 3) + ((uint64_t)s->seen_sp << 2) + ((uint64_t)s->learnt_len << 3), 0ULL);
} else {
    s->vsids_inc += (s->vsids_inc >> 4) + 1U; if (s->vsids_inc >= (1U << 28)) {
    for (int i = 0; i < g_n_vars; i++) s->act[i] >>= 16;
    s->vsids_inc >>= 16; if (s->vsids_inc < 16U) s->vsids_inc = 16U;
    ops_add(OPCAT_P1, (uint64_t)g_n_vars << 2, 0ULL); }
    ops_add(OPCAT_P1, 24ULL + ((uint64_t)s->seen_sp << 2) + ((uint64_t)s->learnt_len << 3), 0ULL);
}
return 1; }
static void p1_compact_arena(int keep_short) { Phase1SolverWS *s = &g_ws.p1; for (int i = 0; i < s->trail_sz; i++) {
int v = s->trail[i]; if (s->rtype[v] == REASON_CLAUSE && s->rid[v] >= 0) s->arena[s->rid[v] + 1] |= 0x4000; }
int32_t src = 0, dst = 0; int hcap = ARENA_CAP >> 1, hw = MAX_CL_WATCH >> 1, kcl = 0; while (src < s->arena_sz) {
int len = (int)s->arena[src]; int16_t hdr = s->arena[src + 1]; int locked = (hdr & 0x4000) != 0;
if (locked || (keep_short && len <= 20 && (dst + len + 2) < hcap && ((kcl + 1) << 1) < hw)) {
int16_t ch = (int16_t)(hdr & 0x3FFF); if (dst != src) { s->arena[dst] = (int16_t)len; s->arena[dst + 1] = ch;
for (int k = 0; k < len; k++) s->arena[dst + 2 + k] = s->arena[src + 2 + k];
if (locked) { int v0 = p1_lit_var(s->arena[dst + 2]);
if (s->rtype[v0] == REASON_CLAUSE && s->rid[v0] == src) s->rid[v0] = dst; }
} else s->arena[dst + 1] = ch;
dst += len + 2; kcl++; } src += len + 2; }
ops_add(OPCAT_P1, ((uint64_t)s->trail_sz << 3) + ((uint64_t)s->arena_sz << 3) + ((uint64_t)g_n_lits << 2), 0ULL);
s->arena_sz = dst; s->cl_wcnt = 0; for (int l = 0; l < g_n_lits; l++) s->cl_whead[l] = -1;
int32_t pos = 0; while (pos < s->arena_sz) {
int len = (int)s->arena[pos], l0 = s->arena[pos + 2], l1 = s->arena[pos + 3];
int w0 = s->cl_wcnt++, w1 = s->cl_wcnt++;
s->cl_wcref[w0] = pos; s->cl_wblock[w0] = (int16_t)l1; s->cl_wnext[w0] = s->cl_whead[l0]; s->cl_whead[l0] = (int16_t)w0;
s->cl_wcref[w1] = pos; s->cl_wblock[w1] = (int16_t)l0; s->cl_wnext[w1] = s->cl_whead[l1]; s->cl_whead[l1] = (int16_t)w1;
pos += len + 2; } }
static int32_t p1_add_learnt(void) { Phase1SolverWS *s = &g_ws.p1; int len = s->learnt_len; if (len <= 1) return -1;
if (g_cfg_a5_bin && len == 2 && s->bin_cnt + 2 <= MAX_BIN_SLOTS) {
    p1_add_bin_watch(s, (int)s->learnt[0], (int)s->learnt[1]);
    ops_add(OPCAT_P1, 16ULL, 0ULL);
    return -((s->learnt[1] ^ 1) + 2);
}
if (s->arena_sz + len + 2 > ARENA_CAP || s->cl_wcnt + 2 > MAX_CL_WATCH) { p1_compact_arena(1);
if (s->arena_sz + len + 2 > ARENA_CAP || s->cl_wcnt + 2 > MAX_CL_WATCH) { p1_compact_arena(0);
if (s->arena_sz + len + 2 > ARENA_CAP || s->cl_wcnt + 2 > MAX_CL_WATCH) return -2; } }
int32_t cref = s->arena_sz; s->arena[s->arena_sz++] = (int16_t)len; s->arena[s->arena_sz++] = (int16_t)len;
for (int i = 0; i < len; i++) s->arena[s->arena_sz++] = s->learnt[i];
int w0 = s->cl_wcnt++, w1 = s->cl_wcnt++, l0 = s->learnt[0], l1 = s->learnt[1];
s->cl_wcref[w0] = cref; s->cl_wblock[w0] = (int16_t)l1; s->cl_wnext[w0] = s->cl_whead[l0]; s->cl_whead[l0] = (int16_t)w0;
s->cl_wcref[w1] = cref; s->cl_wblock[w1] = (int16_t)l0; s->cl_wnext[w1] = s->cl_whead[l1]; s->cl_whead[l1] = (int16_t)w1;
ops_add(OPCAT_P1, 24ULL + ((uint64_t)len << 2), 0ULL); return cref; }
static uint32_t luby_u32(uint32_t x) { uint32_t sz = 1U; while (sz < x + 1U) sz = (sz << 1) | 1U;
while (sz != x) { uint32_t h = sz >> 1; if (x > h) x -= h; sz = h; }
return (sz + 1U) >> 1; }
static int phase1_solve_r0_batch(const uint64_t S1[25], uint64_t ctr, uint64_t max_confl, int w2_bias_mode,
int m_sol_target, int max_keep_w0, int keep_fallback, int *n_sat_out) { Phase1SolverWS *s = &g_ws.p1; (void)ctr;
if (n_sat_out) *n_sat_out = 0;
if (m_sol_target < 1) m_sol_target = 1;
s->w2_bias_mode = w2_bias_mode; for (int v = 0; v < g_n_vars; v++) { s->val[v] = -1; s->level[v] = 0;
s->rtype[v] = REASON_DEC; s->rid[v] = -1; s->seen[v] = 0; }
for (int w = 0; w < 24; w++) { s->unassigned[w] = 0ULL; s->val_bits[w] = 0ULL; s->seen_lvl0[w] = 0ULL; }
for (int v = 0; v < g_n_vars; v++) s->unassigned[v >> 6] |= 1ULL << (v & 63);
s->vsids_inc = 128U; s->trail_sz = 0; s->qhead = 0; s->dec_level = 0; s->trail_lim[0] = 0;
#ifndef FREESTANDING_BUILD
g_p1_calls++;
#endif
if (g_cfg_md_mode == 1 && !g_md_col_valid) { rebuild_md_col(); ops_add(OPCAT_P1, 16000ULL, 0ULL); }
#ifndef FREESTANDING_BUILD
if (g_cfg_mu_mode == 1 && !g_mu_col_valid) { rebuild_mu_col(); ops_add(OPCAT_P1, 16000ULL, 0ULL); }
#endif
s->arena_sz = 0; s->cl_wcnt = 0; s->bin_cnt = 0; s->heap_sz = 0;
for (int l = 0; l < g_n_lits; l++) { s->cl_whead[l] = -1; s->bin_head[l] = -1; }
for (int ri = 0; ri < g_n_act; ri++) { s->row_known[ri] = 0U; s->row_vals[ri] = 0U; s->row_surv[ri] = g_chi_valid_mask[g_act_rows[ri].dout]; s->row_last_surv[ri] = 0U; }
uint64_t dcap[4], ucap[4]; for (int i = 0; i < 4; i++) {
uint64_t dlo = (S1[17 + (i << 1)] ^ (S1[17 + (i << 1)] >> 32)) & 0xFFFFFFFFULL;
uint64_t dhi = (S1[18 + (i << 1)] ^ (S1[18 + (i << 1)] >> 32)) & 0xFFFFFFFFULL; dcap[i] = dlo | (dhi << 32);
ucap[i] = (S1[17 + (i << 1)] & 0xFFFFFFFFULL) | ((S1[18 + (i << 1)] & 0xFFFFFFFFULL) << 32); }
uint64_t pad_b = (0x86ULL ^ ((S1[16] >> 56) & 0xFFULL)) & 0xFFULL;
for (int v = 0; v < g_n_db_vars; v++) { s->md_basic_of_var[v] = -1; s->md_nb_head[v] = -1; }
for (int v = 0; v < g_n_vars; v++) { s->mu_basic_of_var[v] = -1; s->mu_nb_head[v] = -1; }
ops_add(OPCAT_P1, 9600ULL, 0ULL); s->w2_bias_mode = w2_bias_mode; for (int r = 0; r < g_n_md; r++) {
uint64_t px = (g_md[r][MD_VAR_WORDS + 0] & dcap[0]) ^ (g_md[r][MD_VAR_WORDS + 1] & dcap[1])
^ (g_md[r][MD_VAR_WORDS + 2] & dcap[2]) ^ (g_md[r][MD_VAR_WORDS + 3] & dcap[3]);
s->md_rhs[r] = (uint8_t)(pure_parity64(px) ^ (int)(g_md[r][MD_VAR_WORDS + 4] & 1ULL));
int bc = g_md_basic[r], nb = -1, bcw = bc >> 6; s->md_basic_of_var[bc] = (int16_t)r;
uint64_t bcm = ~(1ULL << (bc & 63)); int sc = 0; for (int w = 0; w < g_md_vwords; w++) { sc++;
uint64_t m = g_md[r][w]; if (w == bcw) m &= bcm;
if (m) { nb = (w << 6) + pure_lsb64(m); break; } }
ops_add(OPCAT_P1, 40ULL + ((uint64_t)sc << 3), 0ULL); s->md_nonbasic[r] = (int16_t)nb;
if (nb >= 0) { s->md_nb_next[r] = s->md_nb_head[nb]; s->md_nb_head[nb] = (int16_t)r; }
else if (!p1_enqueue(bc, s->md_rhs[r], REASON_XORD, r, 0)) { g_stats.r0_solves_unsat++; return 0; } }
for (int r = 0; r < g_n_mu; r++) {
uint64_t px = (g_mu[r][MU_VAR_WORDS + 0] & ucap[0]) ^ (g_mu[r][MU_VAR_WORDS + 1] & ucap[1])
^ (g_mu[r][MU_VAR_WORDS + 2] & ucap[2]) ^ (g_mu[r][MU_VAR_WORDS + 3] & ucap[3])
^ (g_mu[r][MU_VAR_WORDS + 4] & pad_b);
s->mu_rhs[r] = (uint8_t)(pure_parity64(px) ^ (int)(g_mu[r][MU_VAR_WORDS + 5] & 1ULL));
int bc = g_mu_basic[r], nb = -1, bcw = bc >> 6; s->mu_basic_of_var[bc] = (int16_t)r;
uint64_t bcm = ~(1ULL << (bc & 63)); int sc = 0; for (int w = 0; w < g_mu_vwords; w++) { sc++;
uint64_t m = g_mu[r][w]; if (w == bcw) m &= bcm;
if (m) { nb = (w << 6) + pure_lsb64(m); break; } }
ops_add(OPCAT_P1, 48ULL + ((uint64_t)sc << 3), 0ULL); s->mu_nonbasic[r] = (int16_t)nb;
if (nb >= 0) { s->mu_nb_next[r] = s->mu_nb_head[nb]; s->mu_nb_head[nb] = (int16_t)r; }
else if (!p1_enqueue(bc, s->mu_rhs[r], REASON_XORU, r, 0)) { g_stats.r0_solves_unsat++; return 0; } }
for (int ri = 0; ri < g_n_act; ri++) { if (!p1_prop_chi5(ri)) { g_stats.r0_solves_unsat++; return 0; } }
if (!p1_prop_all()) { g_stats.r0_solves_unsat++; return 0; }
for (int v = 0; v < g_n_vars; v++) { s->act[v] = (v < g_n_db_vars) ? 64U : 8U;
if (s->val[v] < 0) s->saved_phase[v] = 0; }
if (w2_bias_mode > 0) { for (int ri = 0; ri < g_n_act; ri++) { int bb = (ri << 2) + ri;
uint32_t row_act = g_act_dead_w2[ri] ? 512U : (g_act_w2_mask[ri] ? 128U : 32U); for (int x = 0; x < 5; x++) {
s->act[bb + x] = row_act; if (s->val[bb + x] < 0) {
if ((w2_bias_mode == 2 || w2_bias_mode == 3) && g_act_pref_x[ri] == (int8_t)x) s->saved_phase[bb + x] = 1;
else s->saved_phase[bb + x] = 0; } } } }
for (int l = 0; l < g_n_lits; l++) s->cl_whead[l] = -1;
s->heap_sz = 0; for (int v = 0; v < g_n_vars; v++) { if (s->val[v] < 0) { int pos = s->heap_sz++;
s->heap[pos] = (int16_t)v; s->heap_pos[v] = (int16_t)pos; } else { s->heap_pos[v] = -1; } }
uint64_t h_init = 0ULL; for (int i = (s->heap_sz >> 1) - 1; i >= 0; i--) h_init += p1_heap_down(s, i);
ops_add(OPCAT_P1, 9600ULL + ((uint64_t)s->heap_sz << 3) + (h_init << 4), 0ULL); int n_sat = 0, n_kept = 0;
int fb_valid = 0, fb_w0 = 9999, fb_dw2 = 0; uint32_t fb_dB0[25]; for (int i = 0; i < 25; i++) fb_dB0[i] = 0U;
uint64_t cur_confl_lim = max_confl; uint64_t lc = 0ULL; uint32_t ridx = 1U;
uint64_t nrest = (uint64_t)luby_u32(ridx) << 6; while (1) { if (g_ops_limit_hit) { if (n_sat == 0) return -2;
break; } if (!p1_prop_all()) { lc++;
if (s->dec_level == 0) { if (n_sat == 0) { g_stats.r0_solves_unsat++; return 0; }
break; } if (lc >= cur_confl_lim) { g_stats.r0_solves_limit++;
if (n_sat == 0) return -1;
break; } int bt = 0; if (!p1_analyze(&bt)) { if (n_sat == 0) { g_stats.r0_solves_unsat++; return 0; }
break; } p1_backtrack(bt); int32_t cref = p1_add_learnt();
if (cref == -2) { p1_backtrack(0); p1_compact_arena(1); continue; }
int l0 = s->learnt[0]; uint8_t rt = (cref >= 0 || cref < -1) ? REASON_CLAUSE : REASON_DEC;
if (!p1_enqueue(p1_lit_var(l0), p1_lit_sign(l0) ^ 1, rt, cref, 0)) {
if (n_sat == 0) { g_stats.r0_solves_unsat++; return 0; }
break; } } else { if (lc >= nrest) { ridx++; nrest = lc + ((uint64_t)luby_u32(ridx) << 6);
p1_backtrack(0); if (w2_bias_mode == 3) { for (int ri = 0; ri < g_n_act; ri++) { if (!g_act_w2_mask[ri]) continue;
int bb = (ri << 2) + ri; for (int x = 0; x < 5; x++) s->saved_phase[bb + x] = (g_act_pref_x[ri] == (int8_t)x) ? 1 : 0;
} ops_add(OPCAT_P1, 2000ULL, 0ULL); } if (s->arena_sz > (ARENA_CAP >> 1) + (ARENA_CAP >> 2)) p1_compact_arena(1);
continue; } int bv = -1; uint64_t h_pops = 0ULL, h_steps = 0ULL; while (s->heap_sz > 0) { int v = (int)s->heap[0];
s->heap_pos[v] = -1; s->heap_sz--; h_pops++; if (s->heap_sz > 0) { int last = (int)s->heap[s->heap_sz];
s->heap[0] = (int16_t)last; s->heap_pos[last] = 0; h_steps += p1_heap_down(s, 0); }
if (s->val[v] < 0) { bv = v; break; } }
ops_add(OPCAT_P1, 24ULL + (h_pops << 4) + (h_steps << 4), 0ULL); if (bv >= 0) {
s->trail_lim[s->dec_level] = (int16_t)s->trail_sz; s->dec_level++;
p1_enqueue(bv, (int)s->saved_phase[bv], REASON_DEC, -1, 0); continue; } uint32_t cur_dB0[25];
for (int i = 0; i < 25; i++) cur_dB0[i] = 0U;
int cur_w0 = 0, cur_dw2 = 0; for (int ri = 0; ri < g_n_act; ri++) {
int rb = (int)MUL5[g_act_rows[ri].y], z = g_act_rows[ri].z, bb = (ri << 2) + ri; uint8_t din = 0;
for (int x = 0; x < 5; x++) { if (s->val[bb + x] == 1) { cur_dB0[rb + x] |= 1U << z;
din |= (uint8_t)(1U << x); } } int w = (int)g_chi_w[din]; cur_w0 += w;
if (w == 2 && (g_act_dead_w2[ri] & din)) cur_dw2++; }
ops_add(OPCAT_P1, 2800ULL, 0ULL); int eff_msol = m_sol_target;
if (n_sat == 0 && cur_w0 > (536 - g_cfg_r0f_min + 14)) { eff_msol = 1; }
cur_confl_lim = lc + 128ULL; n_sat++; g_stats.r0_solves_sat++;
if (keep_fallback && (!fb_valid || cur_w0 < fb_w0 || (cur_w0 == fb_w0 && cur_dw2 > fb_dw2))) {
fb_valid = 1; fb_w0 = cur_w0; fb_dw2 = cur_dw2; for (int i = 0; i < 25; i++) fb_dB0[i] = cur_dB0[i]; }
if (cur_w0 <= max_keep_w0) { int dup = 0;
for (int k = 0; k < n_kept; k++) { int eq = 1;
for (int l = 0; l < 25; l++) { if (g_p1_batch_dB0[k][l] != cur_dB0[l]) { eq = 0; break; } }
if (eq) { dup = 1; break; } }
ops_add(OPCAT_P1, 16ULL + ((uint64_t)n_kept << 3), 0ULL); if (!dup) { int slot = -1;
if (n_kept < P1_BATCH_CAP) { slot = n_kept++;
} else { int wi = 0;
for (int k = 1; k < P1_BATCH_CAP; k++) { if ((int)g_p1_batch_w0[k] > (int)g_p1_batch_w0[wi] ||
(g_p1_batch_w0[k] == g_p1_batch_w0[wi] && g_p1_batch_dw2[k] < g_p1_batch_dw2[wi])) { wi = k; } }
if (cur_w0 < (int)g_p1_batch_w0[wi] ||
(cur_w0 == (int)g_p1_batch_w0[wi] && cur_dw2 > (int)g_p1_batch_dw2[wi])) { slot = wi; } } if (slot >= 0) {
for (int l = 0; l < 25; l++) g_p1_batch_dB0[slot][l] = cur_dB0[l];
g_p1_batch_w0[slot] = (uint16_t)cur_w0; g_p1_batch_dw2[slot] = (uint16_t)cur_dw2; } } }
if (n_sat >= eff_msol || s->dec_level == 0) break;
int root_v = -1; for (int lv = 1; lv <= s->dec_level; lv++) { int dv = (int)s->trail[s->trail_lim[lv - 1]];
if (dv < g_n_db_vars) { root_v = dv; break; } }
if (root_v < 0) break;
int root_flip = ((int)s->val[root_v]) ^ 1; ops_add(OPCAT_P1, 16ULL, 0ULL); p1_backtrack(0);
if (!p1_enqueue(root_v, root_flip, REASON_DEC, -1, 0)) break; } }
if (n_sat_out) *n_sat_out = n_sat;
if (n_sat <= 0) return 0;
if (n_kept == 0 && keep_fallback && fb_valid) { for (int l = 0; l < 25; l++) g_p1_batch_dB0[0][l] = fb_dB0[l];
g_p1_batch_w0[0] = (uint16_t)fb_w0; g_p1_batch_dw2[0] = (uint16_t)fb_dw2; n_kept = 1; }
for (int i = 1; i < n_kept; i++) { uint16_t tw0 = g_p1_batch_w0[i], tdw = g_p1_batch_dw2[i];
uint32_t tdB[25]; for (int l = 0; l < 25; l++) tdB[l] = g_p1_batch_dB0[i][l];
int j = i - 1; while (j >= 0 && ((int)g_p1_batch_w0[j] > (int)tw0 ||
(g_p1_batch_w0[j] == tw0 && g_p1_batch_dw2[j] < tdw))) { g_p1_batch_w0[j + 1] = g_p1_batch_w0[j];
g_p1_batch_dw2[j + 1] = g_p1_batch_dw2[j];
for (int l = 0; l < 25; l++) g_p1_batch_dB0[j + 1][l] = g_p1_batch_dB0[j][l];
j--; } g_p1_batch_w0[j + 1] = tw0; g_p1_batch_dw2[j + 1] = tdw;
for (int l = 0; l < 25; l++) g_p1_batch_dB0[j + 1][l] = tdB[l]; }
if (n_kept > 1) ops_add(OPCAT_P1, (uint64_t)(n_kept << 5), 0ULL);
return n_kept; }
/* ==================== 6. Phase 2: 288-Col Vec320 Nullspace, Sparse R1 Incidence, 8-Coset Reuse & Peeling Half-Gap ==================== */
static void compute_bm_row(const uint32_t dA0[25], const uint32_t dD0[5], const uint32_t dC0[5],
const uint64_t S1[25], uint8_t pad_b, int dst_lane, int nz, Row537 *out) { int src_lane = KECCAK_PI_SRC[dst_lane];
int x, y; divmod5_u16(src_lane, &y, &x); int rot = KECCAK_RHO[src_lane]; int src = (nz - rot + 64) & 63;
int sz = src & 31; r537_zero(out); int cols[11], zs[11], nc = 0; cols[nc] = src_lane; zs[nc] = sz; nc++;
int xm1 = MOD5[x + 4], xp1 = MOD5[x + 1], szm1 = (sz - 1) & 31;
for (int yy = 0; yy < 5; yy++) { cols[nc] = (yy << 2) + yy + xm1; zs[nc] = sz; nc++; }
for (int yy = 0; yy < 5; yy++) { cols[nc] = (yy << 2) + yy + xp1; zs[nc] = szm1; nc++; }
for (int k = 0; k < nc; k++) { int l = cols[k], z = zs[k];
if (l < 16) { int bit = (l << 5) + z;
out->w[bit >> 6] ^= 1ULL << (bit & 63); } else if (l == 16) { if (z < 24) out->w[8] ^= 1ULL << z;
else if ((((pad_b >> (z - 24)) & 1U) ^ ((dA0[16] >> z) & 1U)) != 0U) r537_flip_rhs(out);
} else { if ((S1[l] >> z) & 1ULL) r537_flip_rhs(out); } }
if (sz == 0 && ((dC0[xp1] >> 31) & 1U)) r537_flip_rhs(out);
if (src >= 32 && (((dA0[src_lane] ^ dD0[x]) >> sz) & 1U)) r537_flip_rhs(out); }
static inline void u536_to_A0_2blk(const Row537 *u, uint64_t A0[25]) { for (int l = 0; l < 16; l++) {
uint32_t lo = (uint32_t)((u->w[l >> 1] >> ((l & 1) << 5)) & 0xFFFFFFFFULL);
A0[l] = (uint64_t)lo | ((uint64_t)(lo ^ g_cur_r0.dA0[l]) << 32); }
uint32_t lo16 = (uint32_t)(u->w[8] & 0x00FFFFFFULL)
| ((((uint32_t)g_cur_r0.pad_b ^ (g_cur_r0.dA0[16] >> 24)) & 0xFFU) << 24);
A0[16] = (uint64_t)lo16 | ((uint64_t)(lo16 ^ g_cur_r0.dA0[16]) << 32);
for (int l = 17; l < 25; l++) A0[l] = g_cur_r0.S1[l]; }
static inline int pop_mask25(const uint32_t a[25], const uint32_t m[25]) { uint32_t acc = 0U;
for (int i = 0; i < 25; i++) acc ^= (a[i] & m[i]);
return pure_parity32(acc); }
static int compute_dB0_w2_r1_rank(const uint32_t dB0[25], int cat) { uint64_t piv[144][3]; uint8_t has[144];
memset(has, 0, sizeof(has)); int rk = 0; uint64_t steps = 0ULL; for (int ri = 0; ri < g_n_act; ri++) {
if (!g_act_w2_din[ri][0]) continue;
int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z; int rb = (y << 2) + y; uint8_t din = 0;
for (int x = 0; x < 5; x++) if ((dB0[rb + x] >> z) & 1U) din |= (uint8_t)(1U << x);
int sl = -1; if (din) { for (int s = 0; s < 5; s++) if (din == g_act_w2_din[ri][s]) { sl = s; break; } }
if (sl < 0) continue;
uint64_t v0 = g_act_w2_r1_inc[ri][sl][0]; uint64_t v1 = g_act_w2_r1_inc[ri][sl][1];
uint64_t v2 = g_act_w2_r1_inc[ri][sl][2]; while (v0 | v1 | v2) { steps++;
int msb = v2 ? (128 + pure_msb64(v2)) : (v1 ? (64 + pure_msb64(v1)) : pure_msb64(v0)); if (has[msb]) {
v0 ^= piv[msb][0]; v1 ^= piv[msb][1]; v2 ^= piv[msb][2]; } else { has[msb] = 1;
piv[msb][0] = v0; piv[msb][1] = v1; piv[msb][2] = v2; rk++; break; } } } ops_add(cat, 640ULL + (steps << 4), 0ULL);
return rk; }
static int phase2_build_base_nullspace_ex(int cat, int min_nf, int max_rk_minus_nf) { Phase2HalfGapWS *hg = &g_ws.p2;
g_stats.r0_null_builds++; uint32_t dC0[5], dD0[5];
for (int x = 0; x < 5; x++) dC0[x] = g_cur_r0.dA0[x] ^ g_cur_r0.dA0[x+5] ^ g_cur_r0.dA0[x+10] ^ g_cur_r0.dA0[x+15] ^ g_cur_r0.dA0[x+20];
for (int x = 0; x < 5; x++) dD0[x] = dC0[MOD5[x + 4]] ^ pure_rotl32(dC0[MOD5[x + 1]], 1U);
Row537 *piv536 = hg->scr.piv536; uint8_t has536[536]; memset(has536, 0, sizeof(has536)); int rank = 0; hg->n_w2q = 0;
uint64_t r537_xors = 0ULL, r537_msbs = 0ULL; uint8_t cand_ri[MAX_QUADS], cand_sl[MAX_QUADS]; int n_cand_w2 = 0;
for (int ri = 0; ri < g_n_act; ri++) { int y = (int)g_act_rows[ri].y, z = (int)g_act_rows[ri].z;
int rb = (y << 2) + y; uint8_t dout = g_act_rows[ri].dout; uint8_t din = 0; for (int x = 0; x < 5; x++) {
if ((g_cur_r0.dB0[rb + x] >> z) & 1U) din |= (uint8_t)(1U << x); }
uint8_t lm = g_row_live_mask[(y << 5) + z]; uint32_t valid_u = 0U; for (int u = 0; u < 32; u++) {
if ((uint8_t)(chi5_u8((uint8_t)u) ^ chi5_u8((uint8_t)(u ^ din))) == dout) valid_u |= 1U << u; }
Row537 bm5[5]; for (int x = 0; x < 5; x++) {
compute_bm_row(g_cur_r0.dA0, dD0, dC0, g_cur_r0.S1, g_cur_r0.pad_b, rb + x, z, &bm5[x]); }
uint8_t lpiv[5] = {0, 0, 0, 0, 0}; for (int m = 1; m < 32; m++) { int s0 = 0, s1 = 0;
for (int u = 0; u < 32; u++) { if (!((valid_u >> u) & 1U)) continue;
if (g_par8[(uint32_t)(m & u)]) s1 = 1; else s0 = 1;
if (s0 && s1) break; }
if (s0 && s1) continue;
uint8_t v = (uint8_t)m; int ind = 0; while (v) { int msb = (int)g_msb8[v];
if (lpiv[msb]) v ^= lpiv[msb];
else { lpiv[msb] = v; ind = 1; break; } }
if (!ind) continue;
Row537 eq; r537_zero(&eq); if (s1) r537_flip_rhs(&eq);
for (int x = 0; x < 5; x++) if ((m >> x) & 1) { r537_xor(&eq, &bm5[x]); r537_xors++; }
while (1) { int msb = r537_msb(&eq); r537_msbs++;
if (msb < 0) { if (r537_rhs(&eq)) {
ops_add(cat, 320000ULL + ((r537_xors << 4) - (r537_xors << 1)) + ((r537_msbs << 5) - (r537_msbs << 2)),
(r537_xors << 3) + r537_xors); return 0; } break; } if (has536[msb]) { r537_xor(&eq, &piv536[msb]); r537_xors++; }
else { has536[msb] = 1; piv536[msb] = eq; rank++; break; } } }
if (din != 0 && n_cand_w2 < MAX_QUADS) {
int sl = -1; for (int s = 0; s < 5; s++) if (din == g_act_w2_din[ri][s]) { sl = s; break; }
if (sl >= 0) { cand_ri[n_cand_w2] = (uint8_t)ri; cand_sl[n_cand_w2] = (uint8_t)sl; n_cand_w2++; } }
(void)lm; } int nf = 536 - rank; g_cur_r0.n_bfree = nf; if (nf > (MAX_NBFREE - 2) || nf < min_nf) {
ops_add(cat, 320000ULL + ((r537_xors << 3) + (r537_xors << 2)) + ((r537_msbs << 5) - (r537_msbs << 2)),
(r537_xors << 2) + r537_xors); return 0; } if (max_rk_minus_nf < 900) {
int rk_w2 = compute_dB0_w2_r1_rank(g_cur_r0.dB0, cat); if ((rk_w2 - nf) > max_rk_minus_nf) {
ops_add(cat, 320000ULL + ((r537_xors << 3) + (r537_xors << 2)) + ((r537_msbs << 5) - (r537_msbs << 2)),
(r537_xors << 2) + r537_xors); return 0; } } for (int ci = 0; ci < n_cand_w2; ci++) {
int ri = (int)cand_ri[ci], sl = (int)cand_sl[ci]; W2QuadInfo *wq = &hg->w2q[hg->n_w2q++]; wq->y = g_act_rows[ri].y;
wq->z = g_act_rows[ri].z; wq->m1 = g_act_w2_m1[ri][sl]; wq->m2 = g_act_w2_m2[ri][sl];
wq->r1_inc[0] = g_act_w2_r1_inc[ri][sl][0]; wq->r1_inc[1] = g_act_w2_r1_inc[ri][sl][1];
wq->r1_inc[2] = g_act_w2_r1_inc[ri][sl][2]; wq->er2_inc[0] = g_act_w2_er2_inc[ri][sl][0];
wq->er2_inc[1] = g_act_w2_er2_inc[ri][sl][1]; } ops_add(cat, (uint64_t)n_cand_w2 << 3, 0ULL); hg->n_bfree = nf;
g_cur_r0.n_w2q = hg->n_w2q; int16_t plist[536], fcols[MAX_NBFREE]; int np = 0, nfc = 0;
for (int c = 0; c < 536; c++) { if (has536[c]) plist[np++] = (int16_t)c; else fcols[nfc++] = (int16_t)c; }
uint64_t rref_xors = 0ULL; for (int i = 0; i < np; i++) { int p = plist[i];
for (int j = i + 1; j < np; j++) { int q = plist[j];
if (r537_get(&piv536[q], p)) { r537_xor(&piv536[q], &piv536[p]); rref_xors++; } } }
r537_zero(&hg->u_base0);
for (int i = 0; i < np; i++) if (r537_rhs(&piv536[plist[i]])) r537_set(&hg->u_base0, plist[i]);
for (int k = 0; k < nf; k++) { int fc = fcols[k];
r537_zero(&hg->U_bfree[k]); r537_set(&hg->U_bfree[k], fc);
for (int i = 0; i < np; i++) if (r537_get(&piv536[plist[i]], fc)) r537_set(&hg->U_bfree[k], plist[i]); }
for (int pi = 0; pi < g_n_pas_hg; pi++) { int rb = (int)MUL5[g_pas_hg_y[pi]];
int pz = (int)g_pas_hg_z[pi]; for (int x = 0; x < 5; x++) { Row537 bm;
compute_bm_row(g_cur_r0.dA0, dD0, dC0, g_cur_r0.S1, g_cur_r0.pad_b, rb + x, pz, &bm); Vec320 proj; v320_zero(&proj);
for (int k = 0; k < nf; k++) { if (r537_dot_lhs(&bm, &hg->U_bfree[k])) v320_set(&proj, k); }
int cb = r537_rhs(&bm) ^ r537_dot_lhs(&bm, &hg->u_base0); if (cb) proj.w[4] |= (1ULL << 63);
hg->pas_B_proj[pi][x] = proj; } } uint64_t tot_x = r537_xors + rref_xors;
uint64_t nph5 = (uint64_t)g_n_pas_hg + ((uint64_t)g_n_pas_hg << 2);
uint64_t proj_dots = sh_mul_u64(nph5, (uint64_t)(nf + 1));
uint64_t rref_pairs = (np > 1) ? (sh_mul_u64((uint64_t)np, (uint64_t)(np - 1)) >> 1) : 0ULL;
uint64_t nf_np = sh_mul_u64((uint64_t)nf, (uint64_t)np); ops_add(cat,
360000ULL + ((r537_msbs << 5) - (r537_msbs << 1)) + ((tot_x << 3) + (tot_x << 2))
+ ((rref_pairs << 3) - rref_pairs) + ((nf_np << 3) - nf_np)
+ ((proj_dots << 5) + (proj_dots << 3)), (tot_x << 2) + tot_x); return 1; }
static inline int phase2_build_base_nullspace(int cat, int min_nf) {
return phase2_build_base_nullspace_ex(cat, min_nf, 999); }
/* ---- 6A. Native-W256 Bit-Sliced Keccak-f[1600] Primitives (100% L = 1 Intra-Walk!) ---- */
static void transpose64x256(Vec256 a[64], int cat) {
static const uint64_t MASKS[6] = { 0x00000000FFFFFFFFULL, 0x0000FFFF0000FFFFULL, 0x00FF00FF00FF00FFULL,
0x0F0F0F0F0F0F0F0FULL, 0x3333333333333333ULL, 0x5555555555555555ULL
}; int j = 32; for (int s = 0; s < 6; s++, j >>= 1) { uint64_t m = MASKS[s];
int step = j << 1; for (int k = 0; k < 64; k += step) { for (int i = 0; i < j; i++) { Vec256 *p0 = &a[k + i];
Vec256 *p1 = &a[k + i + j]; for (int w = 0; w < 4; w++) { uint64_t t = ((p0->w[w] >> j) ^ p1->w[w]) & m;
p1->w[w] ^= t; p0->w[w] ^= (t << j); } } } } ops_add(cat, 2304ULL, 1920ULL); }
static void load_rows_to_st_lo_bs(Vec256 st_lo[800], const Row537 *rows, int n_rows,
const Row537 *xor_base, int append_base, int cat) { int N = n_rows + (append_base ? 1 : 0); int nblk = (N + 63) >> 6;
if (nblk > 4) nblk = 4;
for (int w = 0; w < 9; w++) { int max_b = (w == 8) ? 24 : 64;
int base_bit = w << 6; Vec256 vmat[64]; for (int k = 0; k < 64; k++) { for (int blk = 0; blk < nblk; blk++) {
int idx = (blk << 6) + k;
if (idx < n_rows) vmat[k].w[blk] = xor_base ? (xor_base->w[w] ^ rows[idx].w[w]) : rows[idx].w[w];
else if (append_base && idx == n_rows) vmat[k].w[blk] = xor_base->w[w];
else vmat[k].w[blk] = 0ULL; }
for (int blk = nblk; blk < 4; blk++) vmat[k].w[blk] = 0ULL; }
transpose64x256(vmat, cat); for (int b = 0; b < max_b; b++) st_lo[base_bit + b] = vmat[b]; }
Vec256 zvec = {{0ULL, 0ULL, 0ULL, 0ULL}}; Vec256 ovec = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
uint32_t pad_lo16 = ((uint32_t)g_cur_r0.pad_b ^ (g_cur_r0.dA0[16] >> 24)) & 0xFFU; for (int z = 24; z < 32; z++) {
st_lo[(16 << 5) + z] = ((pad_lo16 >> (z - 24)) & 1U) ? ovec : zvec; } for (int lane = 17; lane < 25; lane++) {
uint32_t s1_lo = (uint32_t)(g_cur_r0.S1[lane] & 0xFFFFFFFFULL); int lb = lane << 5; for (int z = 0; z < 32; z++) {
st_lo[lb + z] = ((s1_lo >> z) & 1U) ? ovec : zvec; } } uint64_t nb_ops = ((uint64_t)nblk << 12);
ops_add(cat, nb_ops + 2128ULL, 1072ULL); }
static void keccak_L_lo_bs256(Vec256 st_lo[800], const uint32_t dA[25], Vec256 C_lo[192], int cat) {
uint32_t dC[5], dD[5]; for (int x = 0; x < 5; x++) dC[x] = dA[x] ^ dA[x + 5] ^ dA[x + 10] ^ dA[x + 15] ^ dA[x + 20];
for (int x = 0; x < 5; x++) dD[x] = dC[MOD5[x + 4]] ^ pure_rotl32(dC[MOD5[x + 1]], 1U);
for (int x = 0; x < 5; x++) {
int x0 = x << 5, x1 = (x + 5) << 5, x2 = (x + 10) << 5, x3 = (x + 15) << 5, x4 = (x + 20) << 5; int cb = x << 5;
for (int z = 0; z < 32; z++) { Vec256 t = st_lo[x0 + z];
v256_xor(&t, &st_lo[x1 + z]); v256_xor(&t, &st_lo[x2 + z]); v256_xor(&t, &st_lo[x3 + z]);
v256_xor(&t, &st_lo[x4 + z]); C_lo[cb + z] = t; } } for (int x = 0; x < 5; x++) { int cm = ((int)MOD5[x + 4]) << 5;
int cp_idx = (int)MOD5[x + 1]; int cp = cp_idx << 5; int flip_z0 = (int)((dC[cp_idx] >> 31) & 1U);
int y0 = x << 5, y1 = (x + 5) << 5, y2 = (x + 10) << 5, y3 = (x + 15) << 5, y4 = (x + 20) << 5;
for (int z = 0; z < 32; z++) { int zm1 = (z + 31) & 31;
Vec256 d = C_lo[cm + z]; v256_xor(&d, &C_lo[cp + zm1]); if (z == 0 && flip_z0) {
d.w[0] = ~d.w[0]; d.w[1] = ~d.w[1]; d.w[2] = ~d.w[2]; d.w[3] = ~d.w[3]; } v256_xor(&st_lo[y0 + z], &d);
v256_xor(&st_lo[y1 + z], &d); v256_xor(&st_lo[y2 + z], &d); v256_xor(&st_lo[y3 + z], &d);
v256_xor(&st_lo[y4 + z], &d); } } for (int z = 0; z < 32; z++) C_lo[z] = st_lo[32 + z];
int dst = 1; for (int step = 0; step < 23; step++) { int src = (int)KECCAK_PI_SRC[dst];
int rot = (int)KECCAK_RHO[src]; int sx, sy; divmod5_u16(src, &sy, &sx); uint32_t dA_th = dA[src] ^ dD[sx];
int db = dst << 5, sb = src << 5; for (int z = 0; z < 32; z++) { int s64 = (z - rot + 64) & 63;
int sz = s64 & 31; Vec256 v = st_lo[sb + sz]; if (s64 >= 32 && ((dA_th >> sz) & 1U)) {
v.w[0] = ~v.w[0]; v.w[1] = ~v.w[1]; v.w[2] = ~v.w[2]; v.w[3] = ~v.w[3]; } st_lo[db + z] = v; } dst = src; } {
int rot = (int)KECCAK_RHO[1]; uint32_t dA_th = dA[1] ^ dD[1]; int db = dst << 5; for (int z = 0; z < 32; z++) {
int s64 = (z - rot + 64) & 63; int sz = s64 & 31; Vec256 v = C_lo[sz]; if (s64 >= 32 && ((dA_th >> sz) & 1U)) {
v.w[0] = ~v.w[0]; v.w[1] = ~v.w[1]; v.w[2] = ~v.w[2]; v.w[3] = ~v.w[3]; } st_lo[db + z] = v; } }
ops_add(cat, 8320ULL, 6080ULL); }
static void keccak_chi_iota_lo_bs256(Vec256 st_lo[800], int r, int cat) { for (int y = 0; y < 5; y++) {
int o = (y << 2) + y; int l0 = o << 5, l1 = (o + 1) << 5, l2 = (o + 2) << 5, l3 = (o + 3) << 5, l4 = (o + 4) << 5;
for (int z = 0; z < 32; z++) {
Vec256 b0 = st_lo[l0 + z], b1 = st_lo[l1 + z], b2 = st_lo[l2 + z], b3 = st_lo[l3 + z], b4 = st_lo[l4 + z];
for (int w = 0; w < 4; w++) { st_lo[l0 + z].w[w] = b0.w[w] ^ ((~b1.w[w]) & b2.w[w]);
st_lo[l1 + z].w[w] = b1.w[w] ^ ((~b2.w[w]) & b3.w[w]); st_lo[l2 + z].w[w] = b2.w[w] ^ ((~b3.w[w]) & b4.w[w]);
st_lo[l3 + z].w[w] = b3.w[w] ^ ((~b4.w[w]) & b0.w[w]); st_lo[l4 + z].w[w] = b4.w[w] ^ ((~b0.w[w]) & b1.w[w]); } } }
uint32_t rc_lo = (uint32_t)(KECCAK_RC[r] & 0xFFFFFFFFULL); for (int z = 0; z < 32; z++) { if ((rc_lo >> z) & 1U) {
st_lo[z].w[0] = ~st_lo[z].w[0]; st_lo[z].w[1] = ~st_lo[z].w[1];
st_lo[z].w[2] = ~st_lo[z].w[2]; st_lo[z].w[3] = ~st_lo[z].w[3]; } } ops_add(cat, 4352ULL, 4000ULL); }
typedef struct { int demo_mode; int found; uint64_t hit_limit; uint64_t local_hits; uint64_t fam_hit_cap;
uint64_t fam_hits; uint64_t fam_leaves; uint64_t A0_hit[25]; uint8_t dig_hit[32]; } DfsTarget;
static inline uint64_t reconstruct_u_from_z(const Phase2HalfGapWS *hg, uint64_t z, Row537 *u_out) {
Row537 u = hg->u_z0; uint64_t zz = z, nx = 0ULL; while (zz) { int r = pure_lsb64(zz); zz &= zz - 1ULL;
r537_xor(&u, &hg->U_z[r]); nx++; }
*u_out = u;
return nx; }
static void load_r2q_u_to_st_lo_bs(const Phase2HalfGapWS *hg, Vec256 st_lo[800], int cnt) {
int nblk = (cnt + 63) >> 6; if (nblk > 4) nblk = 4;
for (int w = 0; w < 9; w++) { int max_b = (w == 8) ? 24 : 64;
int base = w << 6; Vec256 vmat[64]; for (int k = 0; k < 64; k++) { for (int blk = 0; blk < nblk; blk++) {
int idx = (blk << 6) + k; vmat[k].w[blk] = (idx < cnt) ? hg->r2q_u[idx].w[w] : 0ULL; }
for (int blk = nblk; blk < 4; blk++) vmat[k].w[blk] = 0ULL; }
transpose64x256(vmat, OPCAT_R2); for (int b = 0; b < max_b; b++) st_lo[base + b] = vmat[b]; }
Vec256 zvec = {{0ULL, 0ULL, 0ULL, 0ULL}}; Vec256 ovec = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};
uint32_t pad_lo16 = ((uint32_t)g_cur_r0.pad_b ^ (g_cur_r0.dA0[16] >> 24)) & 0xFFU;
for (int z = 24; z < 32; z++) st_lo[(16 << 5) + z] = ((pad_lo16 >> (z - 24)) & 1U) ? ovec : zvec;
for (int lane = 17; lane < 25; lane++) { uint32_t s1_lo = (uint32_t)(g_cur_r0.S1[lane] & 0xFFFFFFFFULL);
int lb = lane << 5; for (int z = 0; z < 32; z++) st_lo[lb + z] = ((s1_lo >> z) & 1U) ? ovec : zvec; }
ops_add(OPCAT_R2, 600ULL + ((uint64_t)nblk << 9), 264ULL); }
static void flush_r2_keccak_bs256(DfsTarget *tgt) { Phase2HalfGapWS *hg = &g_ws.p2; int cnt = hg->r2q_cnt;
if (cnt <= 0) return;
hg->r2q_cnt = 0; g_stats.r2_bs256_flushes++; Vec256 *st_lo = hg->scr.bs.st_bs; Vec256 *C_lo = hg->scr.bs.C_bs;
load_r2q_u_to_st_lo_bs(hg, st_lo, cnt); keccak_L_lo_bs256(st_lo, g_cur_r0.dA0, C_lo, OPCAT_R2);
keccak_chi_iota_lo_bs256(st_lo, 0, OPCAT_R2); keccak_L_lo_bs256(st_lo, g_dA1, C_lo, OPCAT_R2);
keccak_chi_iota_lo_bs256(st_lo, 1, OPCAT_R2); keccak_L_lo_bs256(st_lo, LOCKED_dA2, C_lo, OPCAT_R2); Vec256 dead;
for (int blk = 0; blk < 4; blk++) { int base = blk << 6;
int rem = cnt - base; uint64_t vm = (rem <= 0) ? 0ULL : ((rem >= 64) ? ~0ULL : ((1ULL << rem) - 1ULL));
dead.w[blk] = ~vm; } uint64_t r2_chk = 0ULL, r2_xors = 0ULL; for (int e = 0; e < g_n_r2_eqs; e++) {
if ((dead.w[0] & dead.w[1] & dead.w[2] & dead.w[3]) == ~0ULL) break;
r2_chk++; int rb = (int)MUL5[g_r2_eqs[e].y]; int ez = (int)g_r2_eqs[e].z; uint8_t em = g_r2_eqs[e].m;
Vec256 p = {{0ULL, 0ULL, 0ULL, 0ULL}}; for (int x = 0; x < 5; x++) { if ((em >> x) & 1U) {
v256_xor(&p, &st_lo[((rb + x) << 5) + ez]); r2_xors++; } } if (g_r2_eqs[e].rhs) {
p.w[0] = ~p.w[0]; p.w[1] = ~p.w[1]; p.w[2] = ~p.w[2]; p.w[3] = ~p.w[3]; }
dead.w[0] |= p.w[0]; dead.w[1] |= p.w[1]; dead.w[2] |= p.w[2]; dead.w[3] |= p.w[3]; }
uint64_t w_r2c = (r2_chk << 1) + (r2_xors << 1) + 4ULL;
ops_add(OPCAT_R2, 32ULL + (r2_chk << 4) + (r2_xors << 3) + w_r2c, w_r2c); if (g_cfg_verify_oracle) {
for (int k = 0; k < cnt; k++) { uint64_t A0[25], st[25];
u536_to_A0_2blk(&hg->r2q_u[k], A0); for (int i = 0; i < 25; i++) st[i] = A0[i];
keccak_f1600_rounds(st, 0, 3); int ok_scal = 1; for (int i = 0; i < 25; i++) {
uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL); if (d != LOCKED_dA3[i]) { ok_scal = 0; break; } }
int ok_bs = !((dead.w[k >> 6] >> (k & 63)) & 1ULL); if (ok_scal != ok_bs) g_stats.bad_r2_bs256++; } }
for (int blk = 0; blk < 4; blk++) { int base = blk << 6;
if (base >= cnt) break;
int rem = cnt - base; uint64_t valid_m = (rem >= 64) ? ~0ULL : ((1ULL << rem) - 1ULL);
uint64_t alive = (~dead.w[blk]) & valid_m; while (alive) { int b = pure_lsb64(alive); alive &= alive - 1ULL;
int k = base + b; g_stats.r2_dA3_hits++; if (tgt->demo_mode == 2) continue;
uint64_t A0[25], st[25], B[25]; u536_to_A0_2blk(&hg->r2q_u[k], A0); ops_add(OPCAT_R2, 128ULL, 0ULL);
if (tgt->demo_mode == 3) { for (int i = 0; i < 25; i++) st[i] = A0[i];
keccak_f1600_rounds(st, 0, 6); g_stats.keccak_6r++; ops_add(OPCAT_KECCAK, C6_REF_OPS, 0ULL);
for (int i = 0; i < 25; i++) tgt->A0_hit[i] = A0[i];
for (int l = 0; l < 4; l++) { int off = l << 3;
for (int bb = 0; bb < 8; bb++) tgt->dig_hit[off + bb] = (uint8_t)((st[l] >> (bb << 3)) & 0xFFULL); }
tgt->found = 1; return; } for (int i = 0; i < 25; i++) st[i] = A0[i];
keccak_f1600_rounds(st, 0, 4); ops_add(OPCAT_KECCAK, C6_REF_OPS, 0ULL); int ok4 = 1; for (int i = 0; i < 25; i++) {
uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL); if (d != LOCKED_dA4_PRIMARY[i]) { ok4 = 0; break; }
} if (!ok4) continue;
g_stats.r3_dA4_hits++; keccak_L64(st, B); keccak_chi_iota64(B, st, 4); keccak_L64(st, B); keccak_chi_iota64(B, st, 5);
g_stats.keccak_6r++; ops_add(OPCAT_KECCAK, 650ULL, 0ULL); for (int i = 0; i < 25; i++) tgt->A0_hit[i] = A0[i];
for (int l = 0; l < 4; l++) { int off = l << 3;
for (int bb = 0; bb < 8; bb++) tgt->dig_hit[off + bb] = (uint8_t)((st[l] >> (bb << 3)) & 0xFFULL); }
tgt->found = 1; return; } } }
static inline uint64_t build_bs6_chunk(Vec256 *t, const Vec256 *src, int rem) { v256_zero(&t[0]);
uint64_t wops = 1ULL; if (rem >= 1) { t[1] = src[0]; wops += 2ULL; }
if (rem >= 2) { t[2] = src[1]; v256_xor_out(&t[3], &t[1], &t[2]);
wops += 5ULL; } if (rem >= 3) { t[4] = src[2];
for (int i = 1; i < 4; i++) v256_xor_out(&t[4 + i], &t[i], &t[4]);
wops += 11ULL; } if (rem >= 4) { t[8] = src[3];
for (int i = 1; i < 8; i++) v256_xor_out(&t[8 + i], &t[i], &t[8]);
wops += 23ULL; } if (rem >= 5) { t[16] = src[4];
for (int i = 1; i < 16; i++) v256_xor_out(&t[16 + i], &t[i], &t[16]);
wops += 47ULL; } if (rem >= 6) { t[32] = src[5];
for (int i = 1; i < 32; i++) v256_xor_out(&t[32 + i], &t[i], &t[32]);
wops += 95ULL; } return wops; }
static inline Vec256 er2_m4ri6_eval(const Vec256 *m6_tab, int n_ch, uint64_t m, uint8_t c0, uint64_t *w_ops, uint64_t *s_ops) {
uint64_t cm = -(uint64_t)c0; uint32_t c_idx = (uint32_t)(m & 63ULL); const Vec256 *p0 = &m6_tab[c_idx];
Vec256 acc = {{ p0->w[0] ^ cm, p0->w[1] ^ cm, p0->w[2] ^ cm, p0->w[3] ^ cm }}; uint64_t wx = 2ULL, sx = 4ULL;
uint64_t sh = m >> 6; for (int ci = 1; ci < n_ch && sh; ci++, sh >>= 6) { uint32_t idx = (uint32_t)(sh & 63ULL);
if (idx) { v256_xor(&acc, &m6_tab[(ci << 6) + (int)idx]);
wx += 2ULL; } sx += 2ULL; }
*w_ops += wx;
*s_ops += sx;
return acc; }
static __attribute__((noinline)) void flush_fam_early_r2_bs256(DfsTarget *tgt) { Phase2HalfGapWS *hg = &g_ws.p2;
int cnt = hg->fam_z_cnt; if (cnt <= 0) return;
hg->fam_z_cnt = 0; g_stats.er2_flushes++; g_stats.er2_in_hits += (uint64_t)cnt;
if (!g_cfg_use_early_r2 || !hg->er2_valid || g_n_er2_eqs <= 0) {
for (int k = 0; k < cnt && !tgt->found && !g_ops_limit_hit; k++) {
uint64_t nx = reconstruct_u_from_z(hg, hg->fam_z_buf[k], &hg->r2q_u[hg->r2q_cnt++]);
ops_add(OPCAT_R2, 12ULL + (nx << 3), 1ULL + (nx << 2) + nx); if (hg->r2q_cnt >= 256) flush_r2_keccak_bs256(tgt); }
return; } int nr = hg->n_red;
int n_ch = 0; { int t = nr; while (t > 0) { t -= 6; n_ch++; } }
if (n_ch > 10) n_ch = 10;
int nblk = (cnt + 63) >> 6; if (nblk > 4) nblk = 4;
Vec256 *Z_bs = &hg->scr.bs.st_bs[0]; Vec256 *m6_tab = &hg->scr.bs.st_bs[64]; Vec256 *Q_bs = &hg->scr.bs.C_bs[0];
Vec256 *AF_bs = &hg->scr.bs.C_bs[128]; for (int k = 0; k < 64; k++) { for (int blk = 0; blk < nblk; blk++) {
int idx = (blk << 6) + k; Z_bs[k].w[blk] = (idx < cnt) ? hg->fam_z_buf[idx] : 0ULL; }
for (int blk = nblk; blk < 4; blk++) Z_bs[k].w[blk] = 0ULL; }
transpose64x256(Z_bs, OPCAT_R2);
uint64_t w_ops = (uint64_t)cnt, s_ops = 32ULL + ((uint64_t)nblk << 6) + ((uint64_t)cnt << 1) + (uint64_t)cnt;
for (int ci = 0; ci < n_ch; ci++) { int base = (ci << 2) + (ci << 1);
int rem = nr - base; if (rem > 6) rem = 6;
w_ops += build_bs6_chunk(&m6_tab[ci << 6], &Z_bs[base], rem); } s_ops += ((uint64_t)n_ch << 5); Vec256 alive;
for (int blk = 0; blk < 4; blk++) { int base = blk << 6;
int rem = cnt - base; alive.w[blk] = (rem <= 0) ? 0ULL : ((rem >= 64) ? ~0ULL : ((1ULL << rem) - 1ULL)); }
QMask128 q_done = qm_zero(); uint64_t af_done[2] = {0ULL, 0ULL}; for (int eid = 0; eid < g_n_er2_eqs; eid++) {
if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
Vec256 acc = er2_m4ri6_eval(m6_tab, n_ch, hg->er2_lm[eid], (uint8_t)(hg->er2_lc[eid] ^ g_er2_const[eid]), &w_ops, &s_ops);
QMask128 qm = hg->er2_qm[eid]; while (!qm_is_zero(qm)) { int qi = qm_pop_lsb(&qm);
if (!qm_get(q_done, qi)) { Vec256 t1 = er2_m4ri6_eval(m6_tab, n_ch, hg->qz1m[qi], hg->qz1c[qi], &w_ops, &s_ops);
Vec256 t2 = er2_m4ri6_eval(m6_tab, n_ch, hg->qz2m[qi], hg->qz2c[qi], &w_ops, &s_ops);
v256_and_out(&Q_bs[qi], &t1, &t2); qm_set(&q_done, qi); w_ops += 2ULL; s_ops += 6ULL; } v256_xor(&acc, &Q_bs[qi]);
w_ops += 2ULL; s_ops += 3ULL; } int na = (int)g_er2_n_ands[eid]; for (int t = 0; t < na; t++) {
int f1 = (int)g_er2_and_f1[eid][t], f2 = (int)g_er2_and_f2[eid][t]; int fs[2] = { f1, f2 };
for (int side = 0; side < 2; side++) { int af = fs[side];
if (!((af_done[af >> 6] >> (af & 63)) & 1ULL)) { int fi = g_n_er2_eqs + af;
Vec256 fv = er2_m4ri6_eval(m6_tab, n_ch, hg->er2_lm[fi], hg->er2_lc[fi], &w_ops, &s_ops);
QMask128 fqm = hg->er2_qm[fi]; while (!qm_is_zero(fqm)) { int qi = qm_pop_lsb(&fqm);
if (!qm_get(q_done, qi)) { Vec256 t1 = er2_m4ri6_eval(m6_tab, n_ch, hg->qz1m[qi], hg->qz1c[qi], &w_ops, &s_ops);
Vec256 t2 = er2_m4ri6_eval(m6_tab, n_ch, hg->qz2m[qi], hg->qz2c[qi], &w_ops, &s_ops);
v256_and_out(&Q_bs[qi], &t1, &t2); qm_set(&q_done, qi); w_ops += 2ULL; s_ops += 6ULL; } v256_xor(&fv, &Q_bs[qi]);
w_ops += 2ULL; s_ops += 3ULL; } AF_bs[af] = fv; af_done[af >> 6] |= 1ULL << (af & 63); } }
uint64_t cm1 = -(uint64_t)g_er2_and_c1[eid][t]; uint64_t cm2 = -(uint64_t)g_er2_and_c2[eid][t];
const Vec256 *p1 = &AF_bs[f1], *p2 = &AF_bs[f2];
for (int w = 0; w < 4; w++) acc.w[w] ^= (p1->w[w] ^ cm1) & (p2->w[w] ^ cm2);
w_ops += 4ULL; s_ops += 6ULL; } for (int w = 0; w < 4; w++) alive.w[w] &= ~acc.w[w];
w_ops += 2ULL; s_ops += 4ULL; } ops_add(OPCAT_R2, s_ops + w_ops, w_ops); if (g_cfg_verify_oracle) {
for (int k = 0; k < cnt; k++) { Row537 u_tmp;
reconstruct_u_from_z(hg, hg->fam_z_buf[k], &u_tmp); uint64_t A0[25], st[25], B2[25]; u536_to_A0_2blk(&u_tmp, A0);
for (int i = 0; i < 25; i++) st[i] = A0[i];
keccak_f1600_rounds(st, 0, 2); keccak_L64(st, B2); int ok_scal = 1; for (int eid = 0; eid < g_n_er2_eqs; eid++) {
int par = 0; uint32_t em = g_er2_eid_mask[eid]; while (em) { int r2i = pure_lsb32(em); em &= em - 1U;
int rb2 = (int)MUL5[g_r2_eqs[r2i].y], ez2 = (int)g_r2_eqs[r2i].z; uint8_t rm = g_r2_eqs[r2i].m;
par ^= (int)g_r2_eqs[r2i].rhs;
for (int xx = 0; xx < 5; xx++) if ((rm >> xx) & 1U) par ^= (int)((B2[rb2 + xx] >> ez2) & 1ULL); }
if (par != 0) { ok_scal = 0; break; } }
int ok_bs = (int)((alive.w[k >> 6] >> (k & 63)) & 1ULL); if (ok_scal != ok_bs) g_stats.bad_eq8++; } }
for (int blk = 0; blk < 4 && !tgt->found && !g_ops_limit_hit; blk++) { uint64_t al = alive.w[blk];
while (al && !tgt->found && !g_ops_limit_hit) { int b = pure_lsb64(al); al &= al - 1ULL;
int k = (blk << 6) | b; g_stats.er2_out_hits++;
uint64_t nx = reconstruct_u_from_z(hg, hg->fam_z_buf[k], &hg->r2q_u[hg->r2q_cnt++]);
ops_add(OPCAT_R2, 10ULL + (nx << 3), (nx << 2) + nx); if (hg->r2q_cnt >= 256) flush_r2_keccak_bs256(tgt); } } }
static void push_r2_survivor_u(uint64_t z, DfsTarget *tgt) { Phase2HalfGapWS *hg = &g_ws.p2;
hg->fam_z_buf[hg->fam_z_cnt++] = z; if (hg->fam_z_cnt >= 256) flush_fam_early_r2_bs256(tgt); }
static void check_live_witness(uint64_t z, DfsTarget *tgt) { Phase2HalfGapWS *hg = &g_ws.p2;
if (g_cfg_verify_oracle) { Row537 u_sol = hg->u_z0;
uint64_t zz = z; while (zz) { int r = pure_lsb64(zz); zz &= zz - 1ULL; r537_xor(&u_sol, &hg->U_z[r]); }
uint64_t A0[25], st[25], B[25]; u536_to_A0_2blk(&u_sol, A0); for (int i = 0; i < 25; i++) st[i] = A0[i];
keccak_L64(st, B); keccak_chi_iota64(B, st, 0); keccak_L64(st, B); uint32_t b1_lo[25];
for (int i = 0; i < 25; i++) b1_lo[i] = (uint32_t)(B[i] & 0xFFFFFFFFULL);
for (int p = 0; p < g_n_polar0; p++) {
if (pop_mask25(b1_lo, g_polar0_mask[p]) != (int)g_polar0_rhs[p]) { g_stats.bad_eq8++; return; } }
#ifndef FREESTANDING_BUILD
{ uint32_t h = (uint32_t)((z ^ (z >> 19) ^ (z >> 37)) & 524287ULL); while (g_oracle_seen_used[h]) {
if (g_oracle_seen_z[h] == z) { g_stats.bad_da2++; return; }
h = (h + 1U) & 524287U; } g_oracle_seen_used[h] = 1U; g_oracle_seen_z[h] = z; }
#endif
keccak_chi_iota64(B, st, 1); for (int i = 0; i < 25; i++) {
uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL);
if (d != LOCKED_dA2[i]) { g_stats.bad_da2++; return; } }
uint64_t B2_sc[25]; keccak_L64(st, B2_sc); for (int ei = 0; ei < g_n_r2_eqs; ei++) {
if (!g_r2_is_folded[ei]) continue;
int rb2 = (int)MUL5[g_r2_eqs[ei].y], ez2 = (int)g_r2_eqs[ei].z; uint8_t em2 = g_r2_eqs[ei].m; int par2 = 0;
for (int xx = 0; xx < 5; xx++) if ((em2 >> xx) & 1U) par2 ^= (int)((B2_sc[rb2 + xx] >> ez2) & 1ULL);
if (par2 != (int)g_r2_eqs[ei].rhs) { g_stats.bad_eq8++; return; } } }
g_stats.hg_r01_hits++; tgt->local_hits++; if (tgt->demo_mode == 1) { Row537 u_sol = hg->u_z0;
uint64_t zz = z; uint64_t nx = 0ULL;
while (zz) { int r = pure_lsb64(zz); zz &= zz - 1ULL; r537_xor(&u_sol, &hg->U_z[r]); nx++; }
uint64_t A0[25], st[25], B[25]; u536_to_A0_2blk(&u_sol, A0); for (int i = 0; i < 25; i++) st[i] = A0[i];
keccak_L64(st, B); keccak_chi_iota64(B, st, 0); keccak_L64(st, B); uint32_t b1_lo[25];
for (int i = 0; i < 25; i++) b1_lo[i] = (uint32_t)(B[i] & 0xFFFFFFFFULL);
for (int p = 0; p < g_n_polar0; p++) {
if (pop_mask25(b1_lo, g_polar0_mask[p]) != (int)g_polar0_rhs[p]) { g_stats.bad_eq8++; return; } }
keccak_chi_iota64(B, st, 1); for (int i = 0; i < 25; i++) {
uint32_t d = (uint32_t)((st[i] ^ (st[i] >> 32)) & 0xFFFFFFFFULL);
if (d != LOCKED_dA2[i]) { g_stats.bad_da2++; return; } }
keccak_f1600_rounds(st, 2, 6); g_stats.keccak_6r++;
ops_add(OPCAT_KECCAK, C6_REF_OPS + 150ULL + ((nx << 4) + (nx << 3)), (nx << 3) + nx);
for (int i = 0; i < 25; i++) tgt->A0_hit[i] = A0[i];
for (int l = 0; l < 4; l++) { int off = l << 3;
for (int b = 0; b < 8; b++) tgt->dig_hit[off + b] = (uint8_t)((st[l] >> (b << 3)) & 0xFFULL); }
tgt->found = 1; return; } push_r2_survivor_u(z, tgt); tgt->fam_hits++;
if (tgt->demo_mode == 2 && tgt->hit_limit && tgt->local_hits >= tgt->hit_limit) {
if (hg->fam_z_cnt > 0) flush_fam_early_r2_bs256(tgt);
if (hg->r2q_cnt > 0) flush_r2_keccak_bs256(tgt);
tgt->found = 1; } else if (tgt->fam_hit_cap && tgt->fam_hits >= tgt->fam_hit_cap) { tgt->found = 2; } }
static inline Vec256 eval_lin256(uint32_t m8, int c) { Vec256 v = g_lin8[m8 & 255U]; if (c) {
v.w[0] = ~v.w[0]; v.w[1] = ~v.w[1]; v.w[2] = ~v.w[2]; v.w[3] = ~v.w[3]; } return v; }
static inline uint64_t bcast16_nomul(uint16_t rv) { uint64_t r = (uint64_t)rv; volatile uint64_t vr2 = r | (r << 16);
uint64_t r2 = vr2; return r2 | (r2 << 32); }
static inline uint32_t ylut6_eval(const uint16_t ylut[5][64], uint32_t ym, int n_chunks) {
uint32_t v = (uint32_t)ylut[0][ym & 63U]
^ (uint32_t)ylut[1][(ym >> 6) & 63U]
^ (uint32_t)ylut[2][(ym >> 12) & 63U]; if (n_chunks > 3) v ^= (uint32_t)ylut[3][(ym >> 18) & 63U];
if (n_chunks > 4) v ^= (uint32_t)ylut[4][(ym >> 24) & 63U];
return v; }
static inline uint32_t ylut8_eval(const uint16_t ylut[4][256], uint32_t ym, int n_chunks) {
uint32_t v = (uint32_t)ylut[0][ym & 255U]
^ (uint32_t)ylut[1][(ym >> 8) & 255U]; if (n_chunks > 2) v ^= (uint32_t)ylut[2][(ym >> 16) & 255U];
if (n_chunks > 3) v ^= (uint32_t)ylut[3][(ym >> 24) & 255U];
return v; }
static inline void unpack_leaf_survivors_ext(
const Phase2HalfGapWS *hg, const uint16_t Y_mat[32], int ny, int const_sh, uint32_t ext,
uint64_t z_cur, const Vec256 *alvs, int n_outer, DfsTarget *tgt)
{ int n_hits = 0; for (int o = 0; o < n_outer; o++) {
uint64_t u = alvs[o].w[0] | alvs[o].w[1] | alvs[o].w[2] | alvs[o].w[3]; if (!u) continue;
n_hits += pure_popcnt64(alvs[o].w[0]) + pure_popcnt64(alvs[o].w[1])
+ pure_popcnt64(alvs[o].w[2]) + pure_popcnt64(alvs[o].w[3]); if (n_hits >= 3) break; }
if (n_hits == 0) return;
if (n_hits <= 2) { for (int outer = 0; outer < n_outer && !tgt->found && !g_ops_limit_hit; outer++) {
const Vec256 *alv = &alvs[outer]; if ((alv->w[0] | alv->w[1] | alv->w[2] | alv->w[3]) == 0ULL) continue;
for (int w = 0; w < 4 && !tgt->found && !g_ops_limit_hit; w++) { uint64_t al = alv->w[w];
while (al && !tgt->found && !g_ops_limit_hit) { int bit = pure_lsb64(al); al &= al - 1ULL;
uint32_t s = (uint32_t)((w << 6) | bit); uint64_t z = z_cur; for (int j = 0; j < ny; j++) {
uint32_t ym = (uint32_t)Y_mat[j]; int ybit = (int)(((ym >> const_sh) & 1U) ^ g_par8[(ym & 255U) & s]);
if (n_outer > 1) ybit ^= (int)g_par8[((ym >> 8) & 15U) & (uint32_t)outer];
if (ext) ybit ^= (int)g_par8[((ym >> 12) & 7U) & ext];
if (ybit) z ^= hg->Zy[j]; }
ops_add(OPCAT_LEAF, 20ULL + ((uint64_t)ny << 3), 0ULL); check_live_witness(z, tgt); } } } return; }
uint64_t z_base = z_cur; uint64_t Z_fv[12] = {0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL};
uint64_t zf_xors = 0ULL; uint32_t fm_mask = (const_sh == 8) ? 255U : 4095U; for (int j = 0; j < ny; j++) {
uint32_t ym = (uint32_t)Y_mat[j]; uint64_t zyj = hg->Zy[j];
int cb = (int)((ym >> const_sh) & 1U); if (ext) cb ^= (int)g_par8[((ym >> 12) & 7U) & ext];
if (cb) { z_base ^= zyj; zf_xors++; }
uint32_t fm = ym & fm_mask; while (fm) { int b = pure_lsb32(fm); fm &= fm - 1U;
Z_fv[b] ^= zyj; zf_xors++; } } uint64_t zl0[16], zl1[16], zl2[16]; uint64_t *zls[3] = { zl0, zl1, zl2 };
int n_nib = (const_sh == 8) ? 2 : 3; for (int t = 0; t < n_nib; t++) { uint64_t *tb = zls[t];
uint64_t v0 = Z_fv[(t<<2)+0], v1 = Z_fv[(t<<2)+1], v2 = Z_fv[(t<<2)+2], v3 = Z_fv[(t<<2)+3];
tb[0] = 0ULL; tb[1] = v0; tb[2] = v1; tb[3] = v0 ^ v1;
tb[4] = v2; tb[5] = v0 ^ v2; tb[6] = v1 ^ v2; tb[7] = tb[3] ^ v2; for (int i = 0; i < 8; i++) tb[8 + i] = tb[i] ^ v3;
} ops_add(OPCAT_LEAF, 40ULL + ((uint64_t)ny << 2) + (zf_xors << 1) + ((uint64_t)n_nib << 4), 0ULL);
uint64_t unp_cnt = 0ULL; for (int outer = 0; outer < n_outer && !tgt->found && !g_ops_limit_hit; outer++) {
const Vec256 *alv = &alvs[outer]; if ((alv->w[0] | alv->w[1] | alv->w[2] | alv->w[3]) == 0ULL) continue;
uint64_t zo = (n_nib == 3) ? (z_base ^ zl2[outer]) : z_base;
for (int w = 0; w < 4 && !tgt->found && !g_ops_limit_hit; w++) { uint64_t al = alv->w[w];
while (al && !tgt->found && !g_ops_limit_hit) { int bit = pure_lsb64(al); al &= al - 1ULL;
uint32_t s = (uint32_t)((w << 6) | bit); uint64_t z = zo ^ zl0[s & 15U] ^ zl1[s >> 4]; unp_cnt++;
check_live_witness(z, tgt); } } } if (unp_cnt) ops_add(OPCAT_LEAF, unp_cnt << 3, 0ULL); }
static const uint64_t LIN6_VAR[6] = { 0xAAAAAAAAAAAAAAAAULL, 0xCCCCCCCCCCCCCCCCULL, 0xF0F0F0F0F0F0F0F0ULL,
0xFF00FF00FF00FF00ULL, 0xFFFF0000FFFF0000ULL, 0xFFFFFFFF00000000ULL
};
static inline uint64_t build_bs4_chunk(Vec256 *t, const Vec256 *src, int rem) { v256_zero(&t[0]);
uint64_t wops = 1ULL; if (rem >= 1) { t[1] = src[0]; wops += 2ULL; }
if (rem >= 2) { t[2] = src[1];
v256_xor_out(&t[3], &t[1], &t[2]); wops += 5ULL; } if (rem >= 3) { t[4] = src[2];
v256_xor_out(&t[5], &t[1], &t[4]); v256_xor_out(&t[6], &t[2], &t[4]); v256_xor_out(&t[7], &t[3], &t[4]);
wops += 11ULL; } if (rem >= 4) { t[8] = src[3];
for (int i = 1; i < 8; i++) v256_xor_out(&t[8 + i], &t[i], &t[8]);
wops += 23ULL; } return wops; }
static inline Vec256 eval_bs_lin(
const Vec256 *ylut_bs, const Vec256 *clut_bs, int n_yc, const int var_cc[6], int n_var_cc, uint32_t c_const_val,
uint32_t ym, uint32_t cm, int c0, uint64_t *w_ops, uint64_t *s_ops)
{ int cb = c0 ^ fast_par24(cm & c_const_val); uint64_t cm64 = -(uint64_t)cb; Vec256 acc;
uint64_t wx = 0ULL, sx = 8ULL; if (ym == 0U) { acc.w[0] = cm64; acc.w[1] = cm64; acc.w[2] = cm64; acc.w[3] = cm64;
wx = 1ULL; } else { const Vec256 *p0 = &ylut_bs[ym & 15U];
acc.w[0] = p0->w[0] ^ cm64; acc.w[1] = p0->w[1] ^ cm64; acc.w[2] = p0->w[2] ^ cm64; acc.w[3] = p0->w[3] ^ cm64;
wx = 2ULL; uint32_t ysh = ym >> 4; for (int ci = 1; ci < n_yc && ysh; ci++, ysh >>= 4) { uint32_t nib = ysh & 15U;
if (nib) { const Vec256 *p = &ylut_bs[(ci << 4) + (int)nib];
v256_xor(&acc, p); wx += 2ULL; } sx += 3ULL; } } for (int vi = 0; vi < n_var_cc; vi++) {
uint32_t nib = (cm >> (var_cc[vi] << 2)) & 15U; if (nib) { const Vec256 *p = &clut_bs[(vi << 4) + (int)nib];
v256_xor(&acc, p); wx += 2ULL; } sx += 3ULL; }
*w_ops += wx;
*s_ops += sx;
return acc; }
static __attribute__((noinline)) void flush_leaf_batch256(DfsTarget *tgt) { Phase2HalfGapWS *hg = &g_ws.p2;
if (hg->lb_cnt == 0) return;
int ny = hg->ny, m = hg->m; int n_yc = (ny + 3) >> 2; int n_cc = (m + 3) >> 2; Vec256 *ylut_bs = hg->scr.bs.C_bs;
Vec256 *clut_bs = hg->scr.bs.C_bs + 128; Vec256 *q_cache = hg->scr.bs.C_bs + 224;
uint64_t w_ops = 0ULL, s_ops = 48ULL; for (int ci = 0; ci < n_yc; ci++) { int base = ci << 2;
int rem = ny - base; if (rem > 4) rem = 4;
w_ops += build_bs4_chunk(&ylut_bs[ci << 4], &hg->lb_y[base], rem); } uint32_t c_var = hg->lb_c_or ^ hg->lb_c_and;
uint32_t c_const_mask = 0U; int var_cc[6], n_var_cc = 0; for (int ci = 0; ci < n_cc; ci++) {
uint32_t ch_mask = 15U << (ci << 2); if ((c_var & ch_mask) == 0U) { c_const_mask |= ch_mask;
} else { int base = ci << 2;
int rem = m - base; if (rem > 4) rem = 4;
w_ops += build_bs4_chunk(&clut_bs[n_var_cc << 4], &hg->lb_c[base], rem); var_cc[n_var_cc++] = ci; } }
uint32_t c_const_val = hg->lb_c_and & c_const_mask;
s_ops += ((uint64_t)(n_yc + n_var_cc) << 4) + ((uint64_t)n_cc << 3); Vec256 alive = hg->lb_valid;
QMask128 q_done = qm_zero(); for (int ri = 0; ri < hg->n_rem; ri++) {
if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
int e = (int)hg->rem_eq[ri];
Vec256 acc = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
hg->lm_y[e], hg->lm_c[e], (int)hg->lm_0[e], &w_ops, &s_ops); QMask128 qm = hg->eq_qmask_orig[e];
if (qm_is_single(qm)) { int qi = qm_lsb(qm);
Vec256 t1 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
hg->q1_y[qi], hg->q1_c[qi], (int)hg->q1_0[qi], &w_ops, &s_ops);
Vec256 t2 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
hg->q2_y[qi], hg->q2_c[qi], (int)hg->q2_0[qi], &w_ops, &s_ops); acc.w[0] ^= t1.w[0] & t2.w[0];
acc.w[1] ^= t1.w[1] & t2.w[1]; acc.w[2] ^= t1.w[2] & t2.w[2]; acc.w[3] ^= t1.w[3] & t2.w[3];
w_ops += 2ULL; s_ops += 12ULL; } else { while (!qm_is_zero(qm)) { int qi = qm_pop_lsb(&qm);
if (!qm_get(q_done, qi)) {
Vec256 t1 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
hg->q1_y[qi], hg->q1_c[qi], (int)hg->q1_0[qi], &w_ops, &s_ops);
Vec256 t2 = eval_bs_lin(ylut_bs, clut_bs, n_yc, var_cc, n_var_cc, c_const_val,
hg->q2_y[qi], hg->q2_c[qi], (int)hg->q2_0[qi], &w_ops, &s_ops); q_cache[qi].w[0] = t1.w[0] & t2.w[0];
q_cache[qi].w[1] = t1.w[1] & t2.w[1]; q_cache[qi].w[2] = t1.w[2] & t2.w[2]; q_cache[qi].w[3] = t1.w[3] & t2.w[3];
qm_set(&q_done, qi); w_ops += 2ULL; s_ops += 14ULL; } else { w_ops += 1ULL; s_ops += 8ULL; }
acc.w[0] ^= q_cache[qi].w[0]; acc.w[1] ^= q_cache[qi].w[1]; acc.w[2] ^= q_cache[qi].w[2];
acc.w[3] ^= q_cache[qi].w[3]; w_ops += 1ULL; } } alive.w[0] &= ~acc.w[0]; alive.w[1] &= ~acc.w[1];
alive.w[2] &= ~acc.w[2]; alive.w[3] &= ~acc.w[3]; w_ops += 2ULL; s_ops += 10ULL; }
ops_add(OPCAT_LEAF, s_ops + w_ops, w_ops); hg->lb_cnt = 0;
if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) != 0ULL) { for (int w = 0; w < 4; w++) {
uint64_t al = alive.w[w]; while (al) { int bit = pure_lsb64(al); al &= al - 1ULL;
int k = (w << 6) | bit; uint64_t z = hg->Z0;
for (int a = 0; a < m; a++) if (v256_get(&hg->lb_c[a], k)) z ^= hg->Zc[a];
for (int j = 0; j < ny; j++) if (v256_get(&hg->lb_y[j], k)) z ^= hg->Zy[j];
ops_add(OPCAT_LEAF, 24ULL + ((uint64_t)(m + ny) << 3), 0ULL); check_live_witness(z, tgt);
if (tgt->found || g_ops_limit_hit) return; } } } }
static inline void eval_leaf_1pt_ylut_ext(
const Phase2HalfGapWS *hg, const uint16_t ylut[4][256], int n_chunks, const uint16_t Y_mat[32], int ny, int const_sh,
int ri_start, uint32_t c_cur, uint32_t c_q2_val, uint64_t s_active, uint64_t s_q2_val, uint64_t z_cur,
uint32_t s8, uint32_t outer4, uint32_t ext, DfsTarget *tgt)
{ QMask128 q_pt_done = qm_zero(); QMask128 q_pt_val = qm_zero(); uint64_t sc_ops = 12ULL;
for (int ri = ri_start; ri < hg->n_rem; ri++) { int e = (int)hg->rem_eq[ri];
uint32_t pm = hg->rem_peel_mask[e] & c_cur; uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
int acc_bit = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U;
ly ^= hg->peel_q2_y[a]; sc_ops += 6ULL; } while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL;
ly ^= hg->span_q2_y[s]; sc_ops += 6ULL; } uint32_t vy = ylut8_eval(ylut, ly, n_chunks);
acc_bit ^= (int)(((vy >> const_sh) & 1U) ^ g_par8[(vy & 255U) & s8] ^ g_par8[((vy >> 8) & 15U) & outer4] ^ (ext ? g_par8[((vy >> 12) & 7U) & ext] : 0U));
sc_ops += 18ULL; QMask128 qm = hg->eq_qmask[e]; while (!qm_is_zero(qm)) { int qi = qm_pop_lsb(&qm);
if (!qm_get(q_pt_done, qi)) { uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks);
uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
int b1 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur)
^ (int)(((v1 >> const_sh) & 1U) ^ g_par8[(v1 & 255U) & s8] ^ g_par8[((v1 >> 8) & 15U) & outer4] ^ (ext ? g_par8[((v1 >> 12) & 7U) & ext] : 0U));
int b2 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur)
^ (int)(((v2 >> const_sh) & 1U) ^ g_par8[(v2 & 255U) & s8] ^ g_par8[((v2 >> 8) & 15U) & outer4] ^ (ext ? g_par8[((v2 >> 12) & 7U) & ext] : 0U));
if (b1 & b2) qm_set(&q_pt_val, qi);
qm_set(&q_pt_done, qi); sc_ops += 28ULL; } else { sc_ops += 6ULL; }
if (qm_get(q_pt_val, qi)) acc_bit ^= 1; }
if (acc_bit != 0) { ops_add(OPCAT_LEAF, sc_ops, 0ULL);
return; } } uint64_t z = z_cur; for (int j = 0; j < ny; j++) { uint32_t ym = (uint32_t)Y_mat[j];
int ybit = (int)(((ym >> const_sh) & 1U) ^ g_par8[(ym & 255U) & s8] ^ g_par8[((ym >> 8) & 15U) & outer4] ^ (ext ? g_par8[((ym >> 12) & 7U) & ext] : 0U));
if (ybit) z ^= hg->Zy[j]; }
ops_add(OPCAT_LEAF, sc_ops + 20ULL + ((uint64_t)ny << 3), 0ULL); check_live_witness(z, tgt); }
static __attribute__((noinline)) void dfs_eval_leaf(
uint32_t c_cur, uint64_t z_cur, const uint64_t piv_row_in[32], uint32_t piv_has,
const uint32_t c_con_mask[64], const uint8_t c_con_rhs[64], int n_ccon, DfsTarget *tgt)
{ Phase2HalfGapWS *hg = &g_ws.p2; g_stats.hg_leaves++; if (tgt) { uint64_t fl = ++tgt->fam_leaves;
ops_add(OPCAT_LEAF, 4ULL, 0ULL); if (g_cur_anc_rot < 2 && g_cfg_max_gap_filter < 90 &&
((fl >= 256ULL && tgt->fam_hits < fl) ||
(fl >= 512ULL && g_cfg_max_gap_filter <= 24 && tgt->fam_hits < (fl << 1)) ||
(fl >= 1024ULL && g_cfg_max_gap_filter <= 20 && tgt->fam_hits < (fl + (fl << 1))))) { tgt->found = 2; return; } }
int ny = hg->ny, m = hg->m; uint32_t y_mask = (uint32_t)hg->y_mask, c_mask = hg->c_mask;
for (int ci = 0; ci < n_ccon; ci++) { if ((uint8_t)fast_par24(c_con_mask[ci] & c_cur) != c_con_rhs[ci]) {
uint64_t c1 = (uint64_t)(ci + 1); ops_add(OPCAT_LEAF, 16ULL + (c1 << 3) + (c1 << 2), 0ULL); return; } }
const uint64_t *piv_row = piv_row_in; int n_piv = pure_popcnt32(piv_has); int actual_fv = ny - n_piv;
if (actual_fv >= 1 && actual_fv <= 5) { int cnt = 1 << actual_fv;
if ((hg->lb_cnt & 63) + cnt > 64) hg->lb_cnt = (hg->lb_cnt + 63) & ~63;
if (hg->lb_cnt >= 256) { flush_leaf_batch256(tgt);
if (tgt->found || g_ops_limit_hit) return; }
if (hg->lb_cnt == 0) { for (int j = 0; j < ny; j++) v256_zero(&hg->lb_y[j]);
for (int a = 0; a < m; a++) v256_zero(&hg->lb_c[a]);
v256_zero(&hg->lb_valid); hg->lb_c_or = 0U; hg->lb_c_and = ~0U;
ops_add(OPCAT_LEAF, 16ULL + (uint64_t)(ny + m + 1), (uint64_t)(ny + m + 1)); } uint32_t free_bits = y_mask ^ piv_has;
uint64_t fsub_xors = 0ULL; uint64_t y64[32]; int fi = 0; uint32_t fb = free_bits; while (fb) {
int j = pure_lsb32(fb); fb &= fb - 1U; y64[j] = LIN6_VAR[fi++]; } uint32_t ph = piv_has; while (ph) {
int p = pure_lsb32(ph); ph &= ph - 1U; uint64_t v = piv_row[p]; uint32_t cm = (uint32_t)((v >> ny) & c_mask);
uint32_t rc = ((uint32_t)(v >> (ny + m)) & 1U) ^ (uint32_t)fast_par24(cm & c_cur); uint64_t acc = -(uint64_t)rc;
uint32_t low = (uint32_t)v & ((1U << p) - 1U); while (low) { int j = pure_lsb32(low); low &= low - 1U;
acc ^= y64[j]; fsub_xors++; } y64[p] = acc; } int pos = hg->lb_cnt; int w = pos >> 6, sh = pos & 63;
uint64_t raw_mask = (1ULL << cnt) - 1ULL; uint64_t cmask = raw_mask << sh;
for (int j = 0; j < ny; j++) hg->lb_y[j].w[w] |= (y64[j] & raw_mask) << sh;
uint32_t cc = c_cur; uint64_t c_pop = 0ULL; while (cc) { int a = pure_lsb32(cc); cc &= cc - 1U;
hg->lb_c[a].w[w] |= cmask; c_pop++; } hg->lb_valid.w[w] |= cmask; hg->lb_c_or |= c_cur; hg->lb_c_and &= c_cur;
hg->lb_cnt = pos + cnt; ops_add(OPCAT_LEAF, 48ULL + ((uint64_t)n_ccon << 4) + ((uint64_t)actual_fv << 4)
+ ((uint64_t)n_piv << 5) + (fsub_xors << 4)
+ ((uint64_t)ny << 3) + (c_pop << 4), 0ULL); if (hg->lb_cnt >= 256) flush_leaf_batch256(tgt);
return; } (void)n_ccon; uint64_t s_active = 0ULL, s_q2_val = 0ULL, s_act_cnt = 0ULL; if (hg->n_span > 0) {
for (int s = 0; s < hg->n_span; s++) { int sqi = (int)hg->span_qi[s];
int q1v = (int)hg->q1_0[sqi] ^ fast_par24(hg->q1_c[sqi] & c_cur); if (q1v) { s_act_cnt++;
s_active |= (1ULL << s); if ((int)hg->span_q2_0[s] ^ fast_par24(hg->span_q2_c[s] & c_cur)) s_q2_val |= (1ULL << s); }
} }
uint64_t rl_ops = ((uint64_t)hg->n_span << 3) + ((uint64_t)hg->n_span << 1) + ((s_act_cnt << 3) + (s_act_cnt << 2));
if (actual_fv == 0) { uint32_t y_pt = 0U;
uint32_t ph = piv_has; uint64_t sc1 = 36ULL + rl_ops + ((uint64_t)n_piv << 4); while (ph) {
int p = pure_lsb32(ph); ph &= ph - 1U; uint64_t v = piv_row[p]; uint32_t cm = (uint32_t)((v >> ny) & c_mask);
uint32_t rc = ((uint32_t)(v >> (ny + m)) & 1U) ^ (uint32_t)fast_par24(cm & c_cur);
uint32_t low = (uint32_t)v & ((1U << p) - 1U); if (rc ^ (uint32_t)pure_parity32(low & y_pt)) y_pt |= 1U << p; }
uint32_t c_q2_0 = 0U, cm_act0 = c_cur; while (cm_act0) { int a = pure_lsb32(cm_act0); cm_act0 &= cm_act0 - 1U;
int pqi = (int)hg->chosen_qi_at[a]; if ((int)hg->q2_0[pqi] ^ fast_par24(hg->q2_c[pqi] & c_cur)) c_q2_0 |= 1U << a;
sc1 += 12ULL; } QMask128 q_done0 = qm_zero(), q_val0 = qm_zero(); for (int ri = 0; ri < hg->n_rem; ri++) {
int e = (int)hg->rem_eq[ri]; uint32_t pm = hg->rem_peel_mask[e] & c_cur;
uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
int acc_bit = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_0)) ^ pure_parity64(sm & s_q2_val);
while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U; ly ^= hg->peel_q2_y[a]; sc1 += 6ULL; }
while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL; ly ^= hg->span_q2_y[s]; sc1 += 6ULL; }
acc_bit ^= pure_parity32(ly & y_pt); sc1 += 16ULL; QMask128 qm = hg->eq_qmask[e]; while (!qm_is_zero(qm)) {
int qi = qm_pop_lsb(&qm); if (!qm_get(q_done0, qi)) {
int b1 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ pure_parity32(hg->q1_y[qi] & y_pt);
int b2 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ pure_parity32(hg->q2_y[qi] & y_pt);
if (b1 & b2) qm_set(&q_val0, qi);
qm_set(&q_done0, qi); sc1 += 24ULL; } else { sc1 += 6ULL; }
if (qm_get(q_val0, qi)) acc_bit ^= 1; }
if (acc_bit != 0) { ops_add(OPCAT_LEAF, sc1, 0ULL); return; } }
uint64_t z = z_cur; uint32_t yt = y_pt; while (yt) { int j = pure_lsb32(yt); yt &= yt - 1U; z ^= hg->Zy[j]; }
ops_add(OPCAT_LEAF, sc1 + 24ULL + ((uint64_t)ny << 3), 0ULL); check_live_witness(z, tgt); return; }
int max_efv = g_cfg_max_efv; if (max_efv > 15) max_efv = 15; if (max_efv < 12) max_efv = 12;
int eval_fv = (actual_fv > max_efv) ? max_efv : actual_fv;
#ifndef FREESTANDING_BUILD
g_v5_leaf_fv_hist[(eval_fv < 16) ? eval_fv : 15]++;
#endif
int n_in = (eval_fv < 8) ? eval_fv : 8;
int n_out = (eval_fv > 8) ? ((eval_fv > 12) ? 4 : (eval_fv - 8)) : 0;
int n_ext = (eval_fv > 12) ? (eval_fv - 12) : 0;
int num_ext = 1 << n_ext;
uint16_t Y_mat[32]; uint16_t (*ylut)[256] = g_ylut8; int fi = 0, n_chunks = 0;
int const_sh = (n_out == 0) ? 8 : ((n_ext == 0) ? 12 : 15);
uint64_t fsub_xors = 0ULL, chunk_lkups = 0ULL, lut_s_ops = 0ULL, lut_w_ops = 0ULL;
for (int base = 0; base < ny; base += 8, n_chunks++) { int rem = ny - base;
if (rem > 8) rem = 8;
for (int off = 0; off < rem; off++) { int p = base + off;
if (!((piv_has >> p) & 1U)) { Y_mat[p] = (fi < eval_fv) ? (uint16_t)(1U << fi) : 0U;
fi++; } else { uint64_t v = piv_row[p];
uint32_t cm = (uint32_t)((v >> ny) & c_mask);
uint32_t rc = ((uint32_t)(v >> (ny + m)) & 1U) ^ (uint32_t)fast_par24(cm & c_cur); uint32_t acc = rc << const_sh;
uint32_t low = (uint32_t)v & ((1U << p) - 1U); for (int cc = 0; cc < n_chunks; cc++) {
acc ^= (uint32_t)ylut[cc][(low >> (cc << 3)) & 255U]; chunk_lkups++; } uint32_t low_tail = low >> base;
while (low_tail) { int b = pure_lsb32(low_tail); low_tail &= low_tail - 1U;
acc ^= (uint32_t)Y_mat[base + b]; fsub_xors++; } Y_mat[p] = (uint16_t)acc; } } uint16_t *t = ylut[n_chunks]; t[0] = 0;
if (rem >= 1) { t[1] = Y_mat[base + 0]; lut_s_ops += 3ULL; }
if (rem >= 2) { uint16_t r = Y_mat[base + 1]; t[2] = r; t[3] = (uint16_t)(t[1] ^ r); lut_s_ops += 5ULL; }
if (rem >= 3) { uint64_t r4 = bcast16_nomul(Y_mat[base + 2]); uint64_t *t64 = (uint64_t *)(void *)t; t64[1] = t64[0] ^ r4; lut_s_ops += 8ULL; }
if (rem >= 4) { uint64_t r4 = bcast16_nomul(Y_mat[base + 3]); uint64_t *t64 = (uint64_t *)(void *)t; t64[2] = t64[0] ^ r4; t64[3] = t64[1] ^ r4; lut_s_ops += 10ULL; }
if (rem >= 5) { uint64_t r4 = bcast16_nomul(Y_mat[base + 4]);
Vec256 *tv = (Vec256 *)(void *)t; for (int w = 0; w < 4; w++) tv[1].w[w] = tv[0].w[w] ^ r4;
lut_s_ops += 8ULL; lut_w_ops += 3ULL; } if (rem >= 6) { uint64_t r4 = bcast16_nomul(Y_mat[base + 5]);
Vec256 *tv = (Vec256 *)(void *)t;
for (int k = 0; k < 2; k++) for (int w = 0; w < 4; w++) tv[2 + k].w[w] = tv[k].w[w] ^ r4;
lut_s_ops += 10ULL; lut_w_ops += 6ULL; } if (rem >= 7) { uint64_t r4 = bcast16_nomul(Y_mat[base + 6]);
Vec256 *tv = (Vec256 *)(void *)t;
for (int k = 0; k < 4; k++) for (int w = 0; w < 4; w++) tv[4 + k].w[w] = tv[k].w[w] ^ r4;
lut_s_ops += 14ULL; lut_w_ops += 12ULL; } if (rem >= 8) { uint64_t r4 = bcast16_nomul(Y_mat[base + 7]);
Vec256 *tv = (Vec256 *)(void *)t;
for (int k = 0; k < 8; k++) for (int w = 0; w < 4; w++) tv[8 + k].w[w] = tv[k].w[w] ^ r4;
lut_s_ops += 22ULL; lut_w_ops += 24ULL; } } for (int c = n_chunks; c < 4; c++) ylut[c][0] = 0;
uint32_t c_q2_val = 0U; uint32_t cm_act = c_cur; uint64_t cq2_cnt = 0ULL; while (cm_act) {
int a = pure_lsb32(cm_act); cm_act &= cm_act - 1U; int pqi = (int)hg->chosen_qi_at[a];
if ((int)hg->q2_0[pqi] ^ fast_par24(hg->q2_c[pqi] & c_cur)) c_q2_val |= 1U << a;
cq2_cnt++; }
uint64_t pre_ops = 56ULL + rl_ops + ((cq2_cnt << 3) + (cq2_cnt << 2))
+ ((uint64_t)actual_fv << 3)
+ ((uint64_t)n_piv << 4) + ((uint64_t)n_piv << 2)
+ (chunk_lkups << 2)
+ ((fsub_xors << 2) + (fsub_xors << 1))
+ lut_s_ops + lut_w_ops; ops_add(OPCAT_LEAF, pre_ops, lut_w_ops); Vec256 init_alive = {{0ULL, 0ULL, 0ULL, 0ULL}};
if (n_in <= 6) init_alive.w[0] = (n_in == 6) ? ~0ULL : ((1ULL << (1 << n_in)) - 1ULL);
else if (n_in == 7) { init_alive.w[0] = ~0ULL; init_alive.w[1] = ~0ULL; }
else { init_alive.w[0] = init_alive.w[1] = init_alive.w[2] = init_alive.w[3] = ~0ULL; }
Vec256 *q_cache = g_ws.p2.scr.bs.C_bs; if (n_out == 0) { Vec256 alive = init_alive;
QMask128 q_done = qm_zero();
uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL;
for (int ri = 0; ri < hg->n_rem; ri++) { if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
eq_cnt++; int e = (int)hg->rem_eq[ri]; uint32_t pm = hg->rem_peel_mask[e] & c_cur;
uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U;
ly ^= hg->peel_q2_y[a]; pfold_cnt++; } while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL;
ly ^= hg->span_q2_y[s]; pfold_cnt++; } uint32_t vy = ylut8_eval(ylut, ly, n_chunks);
int cr = lc0 ^ (int)((vy >> 8) & 1U); uint64_t mr = -(uint64_t)cr; const Vec256 *pl = &g_lin8[vy & 255U];
Vec256 acc = {{ pl->w[0] ^ mr, pl->w[1] ^ mr, pl->w[2] ^ mr, pl->w[3] ^ mr }}; QMask128 qm = hg->eq_qmask[e];
if (qm_is_single(qm)) { q_single_cnt++;
int qi = qm_lsb(qm); uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks);
uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
uint64_t m1 = -(uint64_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 8) & 1U));
uint64_t m2 = -(uint64_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 8) & 1U));
const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
acc.w[0] ^= (p1->w[0] ^ m1) & (p2->w[0] ^ m2); acc.w[1] ^= (p1->w[1] ^ m1) & (p2->w[1] ^ m2);
acc.w[2] ^= (p1->w[2] ^ m1) & (p2->w[2] ^ m2); acc.w[3] ^= (p1->w[3] ^ m1) & (p2->w[3] ^ m2); } else {
while (!qm_is_zero(qm)) { int qi = qm_pop_lsb(&qm);
if (!qm_get(q_done, qi)) { q_eval_cnt++;
uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
uint64_t m1 = -(uint64_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 8) & 1U));
uint64_t m2 = -(uint64_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 8) & 1U));
const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
q_cache[qi].w[0] = (p1->w[0] ^ m1) & (p2->w[0] ^ m2); q_cache[qi].w[1] = (p1->w[1] ^ m1) & (p2->w[1] ^ m2);
q_cache[qi].w[2] = (p1->w[2] ^ m1) & (p2->w[2] ^ m2); q_cache[qi].w[3] = (p1->w[3] ^ m1) & (p2->w[3] ^ m2);
qm_set(&q_done, qi); } else { q_hit_cnt++; }
acc.w[0] ^= q_cache[qi].w[0]; acc.w[1] ^= q_cache[qi].w[1]; acc.w[2] ^= q_cache[qi].w[2];
acc.w[3] ^= q_cache[qi].w[3]; } } alive.w[0] &= ~acc.w[0]; alive.w[1] &= ~acc.w[1];
alive.w[2] &= ~acc.w[2]; alive.w[3] &= ~acc.w[3]; if (ri >= 5 && ri + 1 < hg->n_rem) {
uint64_t u = alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]; if (u == 0ULL) break;
if ((u & (u - 1ULL)) == 0ULL) {
int nzw = (alive.w[0] != 0ULL) + (alive.w[1] != 0ULL) + (alive.w[2] != 0ULL) + (alive.w[3] != 0ULL); if (nzw == 1) {
uint64_t wl = ((eq_cnt << 2) + eq_cnt) + ((q_single_cnt << 2) + (q_single_cnt << 1)) + ((q_eval_cnt << 3) - q_eval_cnt) + (q_hit_cnt << 1);
uint64_t sl = ((eq_cnt << 4) + (eq_cnt << 3)) + (pfold_cnt << 3) + ((q_single_cnt << 5) + (q_single_cnt << 2)) + ((q_eval_cnt << 5) + (q_eval_cnt << 2)) + (q_hit_cnt << 3) + 28ULL;
ops_add(OPCAT_LEAF, sl + wl, wl); int widx = alive.w[0] ? 0 : (alive.w[1] ? 1 : (alive.w[2] ? 2 : 3));
uint32_t s8 = (uint32_t)((widx << 6) | pure_lsb64(u));
eval_leaf_1pt_ylut_ext(hg, ylut, n_chunks, Y_mat, ny, 8, ri + 1, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, 0U, 0U, tgt);
return; } } } }
uint64_t w_leaf = ((eq_cnt << 2) + eq_cnt)
+ ((q_single_cnt << 2) + (q_single_cnt << 1))
+ ((q_eval_cnt << 3) - q_eval_cnt)
+ (q_hit_cnt << 1);
uint64_t s_leaf = ((eq_cnt << 4) + (eq_cnt << 3))
+ (pfold_cnt << 3)
+ ((q_single_cnt << 5) + (q_single_cnt << 2))
+ ((q_eval_cnt << 5) + (q_eval_cnt << 2))
+ (q_hit_cnt << 3) + 20ULL; ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
unpack_leaf_survivors_ext(hg, Y_mat, ny, 8, 0U, z_cur, &alive, 1, tgt); return; } if (n_out == 1) {
Vec256 alive0 = init_alive, alive1 = init_alive; Vec256 *q_cache0 = q_cache; Vec256 *q_cache1 = q_cache + MAX_QUADS;
QMask128 q_done = qm_zero();
uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL;
for (int ri = 0; ri < hg->n_rem; ri++) { uint64_t any0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
uint64_t any1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3]; if ((any0 | any1) == 0ULL) break;
eq_cnt++; int e = (int)hg->rem_eq[ri]; uint32_t pm = hg->rem_peel_mask[e] & c_cur;
uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U;
ly ^= hg->peel_q2_y[a]; pfold_cnt++; } while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL;
ly ^= hg->span_q2_y[s]; pfold_cnt++; } uint32_t vy = ylut8_eval(ylut, ly, n_chunks);
int cr0 = lc0 ^ (int)((vy >> 12) & 1U); int cr1 = cr0 ^ (int)((vy >> 8) & 1U);
uint64_t mr0 = -(uint64_t)cr0, mr1 = -(uint64_t)cr1; const Vec256 *pl = &g_lin8[vy & 255U];
Vec256 acc0 = {{ pl->w[0] ^ mr0, pl->w[1] ^ mr0, pl->w[2] ^ mr0, pl->w[3] ^ mr0 }};
Vec256 acc1 = {{ pl->w[0] ^ mr1, pl->w[1] ^ mr1, pl->w[2] ^ mr1, pl->w[3] ^ mr1 }}; QMask128 qm = hg->eq_qmask[e];
if (qm_is_single(qm)) { q_single_cnt++;
int qi = qm_lsb(qm); uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks);
uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
uint64_t m1_0 = -(uint64_t)c1_0, m1_1 = -(uint64_t)(c1_0 ^ (int)((v1 >> 8) & 1U));
uint64_t m2_0 = -(uint64_t)c2_0, m2_1 = -(uint64_t)(c2_0 ^ (int)((v2 >> 8) & 1U));
const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
acc0.w[0] ^= (p1->w[0] ^ m1_0) & (p2->w[0] ^ m2_0); acc0.w[1] ^= (p1->w[1] ^ m1_0) & (p2->w[1] ^ m2_0);
acc0.w[2] ^= (p1->w[2] ^ m1_0) & (p2->w[2] ^ m2_0); acc0.w[3] ^= (p1->w[3] ^ m1_0) & (p2->w[3] ^ m2_0);
acc1.w[0] ^= (p1->w[0] ^ m1_1) & (p2->w[0] ^ m2_1); acc1.w[1] ^= (p1->w[1] ^ m1_1) & (p2->w[1] ^ m2_1);
acc1.w[2] ^= (p1->w[2] ^ m1_1) & (p2->w[2] ^ m2_1); acc1.w[3] ^= (p1->w[3] ^ m1_1) & (p2->w[3] ^ m2_1); } else {
while (!qm_is_zero(qm)) { int qi = qm_pop_lsb(&qm);
if (!qm_get(q_done, qi)) { q_eval_cnt++;
uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
uint64_t m1_0 = -(uint64_t)c1_0, m1_1 = -(uint64_t)(c1_0 ^ (int)((v1 >> 8) & 1U));
uint64_t m2_0 = -(uint64_t)c2_0, m2_1 = -(uint64_t)(c2_0 ^ (int)((v2 >> 8) & 1U));
const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
q_cache0[qi].w[0] = (p1->w[0] ^ m1_0) & (p2->w[0] ^ m2_0); q_cache0[qi].w[1] = (p1->w[1] ^ m1_0) & (p2->w[1] ^ m2_0);
q_cache0[qi].w[2] = (p1->w[2] ^ m1_0) & (p2->w[2] ^ m2_0); q_cache0[qi].w[3] = (p1->w[3] ^ m1_0) & (p2->w[3] ^ m2_0);
q_cache1[qi].w[0] = (p1->w[0] ^ m1_1) & (p2->w[0] ^ m2_1); q_cache1[qi].w[1] = (p1->w[1] ^ m1_1) & (p2->w[1] ^ m2_1);
q_cache1[qi].w[2] = (p1->w[2] ^ m1_1) & (p2->w[2] ^ m2_1); q_cache1[qi].w[3] = (p1->w[3] ^ m1_1) & (p2->w[3] ^ m2_1);
qm_set(&q_done, qi); } else { q_hit_cnt++; }
acc0.w[0] ^= q_cache0[qi].w[0]; acc0.w[1] ^= q_cache0[qi].w[1];
acc0.w[2] ^= q_cache0[qi].w[2]; acc0.w[3] ^= q_cache0[qi].w[3];
acc1.w[0] ^= q_cache1[qi].w[0]; acc1.w[1] ^= q_cache1[qi].w[1];
acc1.w[2] ^= q_cache1[qi].w[2]; acc1.w[3] ^= q_cache1[qi].w[3]; } }
alive0.w[0] &= ~acc0.w[0]; alive0.w[1] &= ~acc0.w[1]; alive0.w[2] &= ~acc0.w[2]; alive0.w[3] &= ~acc0.w[3];
alive1.w[0] &= ~acc1.w[0]; alive1.w[1] &= ~acc1.w[1]; alive1.w[2] &= ~acc1.w[2]; alive1.w[3] &= ~acc1.w[3];
if (ri >= 6 && ri + 1 < hg->n_rem) { uint64_t u0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
uint64_t u1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3]; uint64_t ut = u0 | u1; if (ut == 0ULL) break;
if ((u0 == 0ULL || u1 == 0ULL) && (ut & (ut - 1ULL)) == 0ULL) { const Vec256 *av = u0 ? &alive0 : &alive1;
int nzw = (av->w[0] != 0ULL) + (av->w[1] != 0ULL) + (av->w[2] != 0ULL) + (av->w[3] != 0ULL); if (nzw == 1) {
uint64_t wl = ((eq_cnt << 3) + eq_cnt) + ((q_single_cnt << 3) + (q_single_cnt << 1)) + ((q_eval_cnt << 3) + (q_eval_cnt << 2)) + (q_hit_cnt << 2);
uint64_t sl = ((eq_cnt << 4) + (eq_cnt << 3) + (eq_cnt << 2)) + (pfold_cnt << 3) + ((q_single_cnt << 5) + (q_single_cnt << 3) + (q_single_cnt << 2)) + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2)) + ((q_hit_cnt << 3) + (q_hit_cnt << 2)) + 32ULL;
ops_add(OPCAT_LEAF, sl + wl, wl); int widx = av->w[0] ? 0 : (av->w[1] ? 1 : (av->w[2] ? 2 : 3));
uint32_t s8 = (uint32_t)((widx << 6) | pure_lsb64(ut));
eval_leaf_1pt_ylut_ext(hg, ylut, n_chunks, Y_mat, ny, 12, ri + 1, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, u0 ? 0U : 1U, 0U, tgt);
return; } } } }
uint64_t w_leaf = ((eq_cnt << 3) + eq_cnt)
+ ((q_single_cnt << 3) + (q_single_cnt << 1))
+ ((q_eval_cnt << 3) + (q_eval_cnt << 2))
+ (q_hit_cnt << 2);
uint64_t s_leaf = ((eq_cnt << 4) + (eq_cnt << 3) + (eq_cnt << 2))
+ (pfold_cnt << 3)
+ ((q_single_cnt << 5) + (q_single_cnt << 3) + (q_single_cnt << 2))
+ ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2))
+ ((q_hit_cnt << 3) + (q_hit_cnt << 2)) + 24ULL; ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
{ Vec256 al2[2] = { alive0, alive1 }; unpack_leaf_survivors_ext(hg, Y_mat, ny, 12, 0U, z_cur, al2, 2, tgt); } return; }
if (n_out == 2) { Vec256 alive0 = init_alive, alive1 = init_alive, alive2 = init_alive, alive3 = init_alive;
uint8_t q_c1[MAX_QUADS], q_c2[MAX_QUADS], q_om1[MAX_QUADS], q_om2[MAX_QUADS]; QMask128 q_done = qm_zero();
uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL;
for (int ri = 0; ri < hg->n_rem; ri++) { uint64_t any0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
uint64_t any1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
uint64_t any2 = alive2.w[0] | alive2.w[1] | alive2.w[2] | alive2.w[3];
uint64_t any3 = alive3.w[0] | alive3.w[1] | alive3.w[2] | alive3.w[3]; if ((any0 | any1 | any2 | any3) == 0ULL) break;
eq_cnt++; int e = (int)hg->rem_eq[ri]; uint32_t pm = hg->rem_peel_mask[e] & c_cur;
uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U;
ly ^= hg->peel_q2_y[a]; pfold_cnt++; } while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL;
ly ^= hg->span_q2_y[s]; pfold_cnt++; } uint32_t vy = ylut8_eval(ylut, ly, n_chunks);
int b8 = (int)((vy >> 8) & 1U), b9 = (int)((vy >> 9) & 1U); int cr0 = lc0 ^ (int)((vy >> 12) & 1U);
uint64_t mr0 = -(uint64_t)cr0, mr1 = -(uint64_t)(cr0 ^ b8);
uint64_t mr2 = -(uint64_t)(cr0 ^ b9), mr3 = -(uint64_t)(cr0 ^ b8 ^ b9); const Vec256 *pl = &g_lin8[vy & 255U];
Vec256 acc0 = {{ pl->w[0] ^ mr0, pl->w[1] ^ mr0, pl->w[2] ^ mr0, pl->w[3] ^ mr0 }};
Vec256 acc1 = {{ pl->w[0] ^ mr1, pl->w[1] ^ mr1, pl->w[2] ^ mr1, pl->w[3] ^ mr1 }};
Vec256 acc2 = {{ pl->w[0] ^ mr2, pl->w[1] ^ mr2, pl->w[2] ^ mr2, pl->w[3] ^ mr2 }};
Vec256 acc3 = {{ pl->w[0] ^ mr3, pl->w[1] ^ mr3, pl->w[2] ^ mr3, pl->w[3] ^ mr3 }}; QMask128 qm = hg->eq_qmask[e];
if (qm_is_single(qm)) { q_single_cnt++;
int qi = qm_lsb(qm); uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks);
uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
int u1_8 = (int)((v1 >> 8) & 1U), u1_9 = (int)((v1 >> 9) & 1U);
int u2_8 = (int)((v2 >> 8) & 1U), u2_9 = (int)((v2 >> 9) & 1U); const Vec256 *p1 = &g_lin8[v1 & 255U];
const Vec256 *p2 = &g_lin8[v2 & 255U]; Vec256 Q[4]; for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w];
uint64_t q0 = a & b; Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
if (!g_cfg_v5_deadskip || any0) v256_xor(&acc0, &Q[(c1_0 << 1) | c2_0]);
if (!g_cfg_v5_deadskip || any1) v256_xor(&acc1, &Q[((c1_0 ^ u1_8) << 1) | (c2_0 ^ u2_8)]);
if (!g_cfg_v5_deadskip || any2) v256_xor(&acc2, &Q[((c1_0 ^ u1_9) << 1) | (c2_0 ^ u2_9)]);
if (!g_cfg_v5_deadskip || any3) v256_xor(&acc3, &Q[((c1_0 ^ u1_8 ^ u1_9) << 1) | (c2_0 ^ u2_8 ^ u2_9)]); } else { while (!qm_is_zero(qm)) {
int qi = qm_pop_lsb(&qm); Vec256 *Q = &q_cache[qi << 2]; if (!qm_get(q_done, qi)) { q_eval_cnt++;
uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
q_om1[qi] = (uint8_t)((v1 >> 8) & 3U); q_om2[qi] = (uint8_t)((v2 >> 8) & 3U); const Vec256 *p1 = &g_lin8[v1 & 255U];
const Vec256 *p2 = &g_lin8[v2 & 255U]; for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w];
uint64_t q0 = a & b; Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
qm_set(&q_done, qi); } else { q_hit_cnt++; }
int c1_0 = (int)q_c1[qi], c2_0 = (int)q_c2[qi]; int u1_8 = (int)(q_om1[qi] & 1U), u1_9 = (int)(q_om1[qi] >> 1);
int u2_8 = (int)(q_om2[qi] & 1U), u2_9 = (int)(q_om2[qi] >> 1); v256_xor(&acc0, &Q[(c1_0 << 1) | c2_0]);
v256_xor(&acc1, &Q[((c1_0 ^ u1_8) << 1) | (c2_0 ^ u2_8)]); v256_xor(&acc2, &Q[((c1_0 ^ u1_9) << 1) | (c2_0 ^ u2_9)]);
v256_xor(&acc3, &Q[((c1_0 ^ u1_8 ^ u1_9) << 1) | (c2_0 ^ u2_8 ^ u2_9)]); } } for (int w = 0; w < 4; w++) {
alive0.w[w] &= ~acc0.w[w]; alive1.w[w] &= ~acc1.w[w]; alive2.w[w] &= ~acc2.w[w]; alive3.w[w] &= ~acc3.w[w]; }
if (ri >= 7 && ri + 1 < hg->n_rem) { uint64_t u0 = alive0.w[0] | alive0.w[1] | alive0.w[2] | alive0.w[3];
uint64_t u1 = alive1.w[0] | alive1.w[1] | alive1.w[2] | alive1.w[3];
uint64_t u2 = alive2.w[0] | alive2.w[1] | alive2.w[2] | alive2.w[3];
uint64_t u3 = alive3.w[0] | alive3.w[1] | alive3.w[2] | alive3.w[3]; uint64_t ut = u0 | u1 | u2 | u3;
if (ut == 0ULL) break;
int nzo = (u0 != 0ULL) + (u1 != 0ULL) + (u2 != 0ULL) + (u3 != 0ULL); if (nzo == 1 && (ut & (ut - 1ULL)) == 0ULL) {
uint32_t out_k = u0 ? 0U : (u1 ? 1U : (u2 ? 2U : 3U));
const Vec256 *av = (out_k == 0U) ? &alive0 : ((out_k == 1U) ? &alive1 : ((out_k == 2U) ? &alive2 : &alive3));
int nzw = (av->w[0] != 0ULL) + (av->w[1] != 0ULL) + (av->w[2] != 0ULL) + (av->w[3] != 0ULL); if (nzw == 1) {
uint64_t wl = ((eq_cnt << 4) + eq_cnt) + ((q_single_cnt << 3) + (q_single_cnt << 2) + (q_single_cnt << 1)) + ((q_eval_cnt << 4) + (q_eval_cnt << 2)) + (q_hit_cnt << 3);
uint64_t sl = ((eq_cnt << 4) + (eq_cnt << 2)) + (pfold_cnt << 2) + ((q_single_cnt << 4) + (q_single_cnt << 3)) + ((q_eval_cnt << 5)) + ((q_hit_cnt << 3) + (q_hit_cnt << 2)) + 28ULL;
ops_add(OPCAT_LEAF, sl + wl, wl); int widx = av->w[0] ? 0 : (av->w[1] ? 1 : (av->w[2] ? 2 : 3));
uint32_t s8 = (uint32_t)((widx << 6) | pure_lsb64(ut));
eval_leaf_1pt_ylut_ext(hg, ylut, n_chunks, Y_mat, ny, 12, ri + 1, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, out_k, 0U, tgt);
return; } } } }
uint64_t w_leaf = ((eq_cnt << 4) + eq_cnt)
+ ((q_single_cnt << 3) + (q_single_cnt << 2) + (q_single_cnt << 1))
+ ((q_eval_cnt << 4) + (q_eval_cnt << 2))
+ (q_hit_cnt << 3);
uint64_t s_leaf = ((eq_cnt << 4) + (eq_cnt << 2))
+ (pfold_cnt << 2)
+ ((q_single_cnt << 4) + (q_single_cnt << 3))
+ (q_eval_cnt << 5)
+ ((q_hit_cnt << 3) + (q_hit_cnt << 2)) + 24ULL; ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
{ Vec256 al4[4] = { alive0, alive1, alive2, alive3 }; unpack_leaf_survivors_ext(hg, Y_mat, ny, 12, 0U, z_cur, al4, 4, tgt); }
return; } if (n_out == 3) {
Vec256 al[8]; for (int k = 0; k < 8; k++) al[k] = init_alive;
uint8_t q_c1[MAX_QUADS], q_c2[MAX_QUADS], q_om1[MAX_QUADS], q_om2[MAX_QUADS]; QMask128 q_done = qm_zero();
uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL, half_saved = 0ULL, pop_chk3 = 0ULL;
uint64_t fused_w = 0ULL, fused_s = 0ULL;
for (int ri = 0; ri < hg->n_rem; ri++) {
    uint64_t u[8]; uint64_t any_lo = 0ULL, any_hi = 0ULL;
    if (ri > 0) {
        for (int k = 0; k < 8; k++) u[k] = al[k].w[0] | al[k].w[1] | al[k].w[2] | al[k].w[3];
        any_lo = u[0] | u[1] | u[2] | u[3]; any_hi = u[4] | u[5] | u[6] | u[7];
        if ((any_lo | any_hi) == 0ULL) break;
        if (ri >= 6 && ri + 2 < hg->n_rem) {
            int nzo = (u[0]!=0ULL)+(u[1]!=0ULL)+(u[2]!=0ULL)+(u[3]!=0ULL)+(u[4]!=0ULL)+(u[5]!=0ULL)+(u[6]!=0ULL)+(u[7]!=0ULL);
            if (nzo <= 4) {
                int tot_sv = 0;
                for (int ok = 0; ok < 8 && tot_sv <= 4; ok++) {
                    if (!u[ok]) continue;
                    pop_chk3++; tot_sv += pure_popcnt64(al[ok].w[0]) + pure_popcnt64(al[ok].w[1]) + pure_popcnt64(al[ok].w[2]) + pure_popcnt64(al[ok].w[3]);
                }
                if (tot_sv <= 4) {
                    uint64_t wl = fused_w + ((eq_cnt << 4) + (eq_cnt << 3) + eq_cnt) + ((q_single_cnt << 4) + (q_single_cnt << 3)) + ((q_eval_cnt << 4) + (q_eval_cnt << 3) + (q_eval_cnt << 2)) + (q_hit_cnt << 4);
                    uint64_t sl = fused_s + ((eq_cnt << 4) + (eq_cnt << 3)) + (pfold_cnt << 2) + ((q_single_cnt << 5) + (q_single_cnt << 2)) + ((q_eval_cnt << 5) + (q_eval_cnt << 3)) + (q_hit_cnt << 4) + (pop_chk3 << 3) + 40ULL;
                    if (wl > (half_saved << 2)) wl -= (half_saved << 2);
                    if (sl > (half_saved << 3)) sl -= (half_saved << 3);
                    ops_add(OPCAT_LEAF, sl + wl, wl);
                    for (uint32_t ok = 0; ok < 8 && !tgt->found && !g_ops_limit_hit; ok++) {
                        if (!u[ok]) continue;
                        for (int w = 0; w < 4 && !tgt->found && !g_ops_limit_hit; w++) {
                            uint64_t alw = al[ok].w[w];
                            while (alw && !tgt->found && !g_ops_limit_hit) {
                                int bit = pure_lsb64(alw); alw &= alw - 1ULL;
                                uint32_t s8 = (uint32_t)((w << 6) | bit);
                                eval_leaf_1pt_ylut_ext(hg, ylut, n_chunks, Y_mat, ny, 12, ri, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, ok, 0U, tgt);
                            }
                        }
                    }
                    return;
                }
            }
        }
    } else {
        for (int k = 0; k < 8; k++) u[k] = ~0ULL;
        any_lo = any_hi = ~0ULL;
    }
    int e = (int)hg->rem_eq[ri]; uint32_t pm = hg->rem_peel_mask[e] & c_cur;
    uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
    int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
    while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U; ly ^= hg->peel_q2_y[a]; pfold_cnt++; }
    while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL; ly ^= hg->span_q2_y[s]; pfold_cnt++; }
    uint32_t vy = ylut8_eval(ylut, ly, n_chunks);
    int b8 = (int)((vy >> 8) & 1U), b9 = (int)((vy >> 9) & 1U), b10 = (int)((vy >> 10) & 1U);
    int cr0 = lc0 ^ (int)((vy >> 12) & 1U), cr4 = cr0 ^ b10;
    const Vec256 *pl = &g_lin8[vy & 255U];
    QMask128 qm = hg->eq_qmask[e];
    int qc = g_cfg_v5_fused_2q ? qm_popcnt(qm) : 3;
    if (g_cfg_v5_fused_2q && qc == 2) {
        QMask128 tq = qm; int qa = qm_pop_lsb(&tq), qb = qm_lsb(tq);
        int qs[2] = { qa, qb };
        for (int si = 0; si < 2; si++) {
            int qi = qs[si];
            if (!qm_get(q_done, qi)) {
                q_eval_cnt++; Vec256 *Q = &q_cache[qi << 2];
                uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
                q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
                q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
                q_om1[qi] = (uint8_t)((v1 >> 8) & 7U); q_om2[qi] = (uint8_t)((v2 >> 8) & 7U);
                const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
                for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
                    Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
                qm_set(&q_done, qi);
            } else { q_hit_cnt++; }
        }
        Vec256 *Qa = &q_cache[qa << 2], *Qb = &q_cache[qb << 2];
        Vec256 Ra[4]; for (int k = 0; k < 4; k++) v256_xor_out(&Ra[k], pl, &Qa[k]);
        int c1a = q_c1[qa], c2a = q_c2[qa], c1b = q_c1[qb], c2b = q_c2[qb];
        int a1_8 = q_om1[qa]&1, a1_9 = (q_om1[qa]>>1)&1, a1_10 = (q_om1[qa]>>2)&1;
        int a2_8 = q_om2[qa]&1, a2_9 = (q_om2[qa]>>1)&1, a2_10 = (q_om2[qa]>>2)&1;
        int b1_8 = q_om1[qb]&1, b1_9 = (q_om1[qb]>>1)&1, b1_10 = (q_om1[qb]>>2)&1;
        int b2_8 = q_om2[qb]&1, b2_9 = (q_om2[qb]>>1)&1, b2_10 = (q_om2[qb]>>2)&1;
        int crs[8] = { cr0, cr0^b8, cr0^b9, cr0^b8^b9, cr4, cr4^b8, cr4^b9, cr4^b8^b9 };
        int ia[8] = {
            (c1a<<1)|c2a, ((c1a^a1_8)<<1)|(c2a^a2_8), ((c1a^a1_9)<<1)|(c2a^a2_9), ((c1a^a1_8^a1_9)<<1)|(c2a^a2_8^a2_9),
            ((c1a^a1_10)<<1)|(c2a^a2_10), ((c1a^a1_10^a1_8)<<1)|(c2a^a2_10^a2_8), ((c1a^a1_10^a1_9)<<1)|(c2a^a2_10^a2_9), ((c1a^a1_10^a1_8^a1_9)<<1)|(c2a^a2_10^a2_8^a2_9)
        };
        int ib[8] = {
            (c1b<<1)|c2b, ((c1b^b1_8)<<1)|(c2b^b2_8), ((c1b^b1_9)<<1)|(c2b^b2_9), ((c1b^b1_8^b1_9)<<1)|(c2b^b2_8^b2_9),
            ((c1b^b1_10)<<1)|(c2b^b2_10), ((c1b^b1_10^b1_8)<<1)|(c2b^b2_10^b2_8), ((c1b^b1_10^b1_9)<<1)|(c2b^b2_10^b2_9), ((c1b^b1_10^b1_8^b1_9)<<1)|(c2b^b2_10^b2_8^b2_9)
        };
        if (ri == 0) {
            for (int k = 0; k < 8; k++) {
                uint64_t mk = crs[k] ? 0ULL : ~0ULL;
                const Vec256 *ra = &Ra[ia[k]], *rb = &Qb[ib[k]];
                for (int w = 0; w < 4; w++) al[k].w[w] = ra->w[w] ^ rb->w[w] ^ mk;
            }
            fused_w += 28ULL; fused_s += 24ULL;
        } else {
            uint64_t n_sl = 0ULL;
            for (int k = 0; k < 8; k++) {
                if (g_cfg_v5_deadskip && !u[k]) continue;
                n_sl++; uint64_t mk = crs[k] ? 0ULL : ~0ULL;
                const Vec256 *ra = &Ra[ia[k]], *rb = &Qb[ib[k]];
                for (int w = 0; w < 4; w++) al[k].w[w] &= (ra->w[w] ^ rb->w[w] ^ mk);
            }
            fused_w += 6ULL + (n_sl << 2) + n_sl; fused_s += 18ULL + (n_sl << 1);
        }
        continue;
    }
    if (g_cfg_v5_fused_2q && qc == 1) {
        int qi = qm_lsb(qm); Vec256 *Q = &q_cache[qi << 2];
        if (!qm_get(q_done, qi)) {
            q_eval_cnt++;
            uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
            q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
            q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
            q_om1[qi] = (uint8_t)((v1 >> 8) & 7U); q_om2[qi] = (uint8_t)((v2 >> 8) & 7U);
            const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
            for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
                Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
            qm_set(&q_done, qi);
        } else { q_hit_cnt++; }
        int c1a = q_c1[qi], c2a = q_c2[qi];
        int a1_8 = q_om1[qi]&1, a1_9 = (q_om1[qi]>>1)&1, a1_10 = (q_om1[qi]>>2)&1;
        int a2_8 = q_om2[qi]&1, a2_9 = (q_om2[qi]>>1)&1, a2_10 = (q_om2[qi]>>2)&1;
        int crs[8] = { cr0, cr0^b8, cr0^b9, cr0^b8^b9, cr4, cr4^b8, cr4^b9, cr4^b8^b9 };
        int ia[8] = {
            (c1a<<1)|c2a, ((c1a^a1_8)<<1)|(c2a^a2_8), ((c1a^a1_9)<<1)|(c2a^a2_9), ((c1a^a1_8^a1_9)<<1)|(c2a^a2_8^a2_9),
            ((c1a^a1_10)<<1)|(c2a^a2_10), ((c1a^a1_10^a1_8)<<1)|(c2a^a2_10^a2_8), ((c1a^a1_10^a1_9)<<1)|(c2a^a2_10^a2_9), ((c1a^a1_10^a1_8^a1_9)<<1)|(c2a^a2_10^a2_8^a2_9)
        };
        if (ri == 0) {
            for (int k = 0; k < 8; k++) {
                uint64_t mk = crs[k] ? 0ULL : ~0ULL; const Vec256 *qa = &Q[ia[k]];
                for (int w = 0; w < 4; w++) al[k].w[w] = pl->w[w] ^ qa->w[w] ^ mk;
            }
            fused_w += 24ULL; fused_s += 20ULL;
        } else {
            uint64_t n_sl = 0ULL;
            for (int k = 0; k < 8; k++) {
                if (g_cfg_v5_deadskip && !u[k]) continue;
                n_sl++; uint64_t mk = crs[k] ? 0ULL : ~0ULL; const Vec256 *qa = &Q[ia[k]];
                for (int w = 0; w < 4; w++) al[k].w[w] &= (pl->w[w] ^ qa->w[w] ^ mk);
            }
            fused_w += (n_sl << 2); fused_s += 14ULL + (n_sl << 1);
        }
        continue;
    }
    eq_cnt++;
    int crs[8] = { cr0, cr0^b8, cr0^b9, cr0^b8^b9, cr4, cr4^b8, cr4^b9, cr4^b8^b9 };
    Vec256 acc[8];
    for (int k = 0; k < 8; k++) {
        uint64_t mr = -(uint64_t)crs[k];
        if (!g_cfg_v5_deadskip || u[k]) {
            for (int w = 0; w < 4; w++) acc[k].w[w] = pl->w[w] ^ mr;
        }
    }
    if (qm_is_single(qm)) {
        q_single_cnt++; int qi = qm_lsb(qm);
        uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
        int c1_0 = (int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U);
        int c2_0 = (int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U);
        int u1_8 = (int)((v1 >> 8) & 1U), u1_9 = (int)((v1 >> 9) & 1U), u1_10 = (int)((v1 >> 10) & 1U);
        int u2_8 = (int)((v2 >> 8) & 1U), u2_9 = (int)((v2 >> 9) & 1U), u2_10 = (int)((v2 >> 10) & 1U);
        int c1_4 = c1_0 ^ u1_10, c2_4 = c2_0 ^ u2_10;
        const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U]; Vec256 Q[4];
        for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
            Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
        if (any_lo) {
            if (!g_cfg_v5_deadskip || u[0]) v256_xor(&acc[0], &Q[(c1_0<<1)|c2_0]);
            if (!g_cfg_v5_deadskip || u[1]) v256_xor(&acc[1], &Q[((c1_0^u1_8)<<1)|(c2_0^u2_8)]);
            if (!g_cfg_v5_deadskip || u[2]) v256_xor(&acc[2], &Q[((c1_0^u1_9)<<1)|(c2_0^u2_9)]);
            if (!g_cfg_v5_deadskip || u[3]) v256_xor(&acc[3], &Q[((c1_0^u1_8^u1_9)<<1)|(c2_0^u2_8^u2_9)]);
        } else half_saved++;
        if (any_hi) {
            if (!g_cfg_v5_deadskip || u[4]) v256_xor(&acc[4], &Q[(c1_4<<1)|c2_4]);
            if (!g_cfg_v5_deadskip || u[5]) v256_xor(&acc[5], &Q[((c1_4^u1_8)<<1)|(c2_4^u2_8)]);
            if (!g_cfg_v5_deadskip || u[6]) v256_xor(&acc[6], &Q[((c1_4^u1_9)<<1)|(c2_4^u2_9)]);
            if (!g_cfg_v5_deadskip || u[7]) v256_xor(&acc[7], &Q[((c1_4^u1_8^u1_9)<<1)|(c2_4^u2_8^u2_9)]);
        } else half_saved++;
    } else {
        while (!qm_is_zero(qm)) {
            int qi = qm_pop_lsb(&qm); Vec256 *Q = &q_cache[qi << 2];
            if (!qm_get(q_done, qi)) {
                q_eval_cnt++;
                uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
                q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> 12) & 1U));
                q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> 12) & 1U));
                q_om1[qi] = (uint8_t)((v1 >> 8) & 7U); q_om2[qi] = (uint8_t)((v2 >> 8) & 7U);
                const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
                for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
                    Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
                qm_set(&q_done, qi);
            } else { q_hit_cnt++; }
            int c1_0 = q_c1[qi], c2_0 = q_c2[qi];
            int u1_8 = q_om1[qi]&1, u1_9 = (q_om1[qi]>>1)&1, u1_10 = (q_om1[qi]>>2)&1;
            int u2_8 = q_om2[qi]&1, u2_9 = (q_om2[qi]>>1)&1, u2_10 = (q_om2[qi]>>2)&1;
            int c1_4 = c1_0 ^ u1_10, c2_4 = c2_0 ^ u2_10;
            if (any_lo) {
                if (!g_cfg_v5_deadskip || u[0]) v256_xor(&acc[0], &Q[(c1_0<<1)|c2_0]);
                if (!g_cfg_v5_deadskip || u[1]) v256_xor(&acc[1], &Q[((c1_0^u1_8)<<1)|(c2_0^u2_8)]);
                if (!g_cfg_v5_deadskip || u[2]) v256_xor(&acc[2], &Q[((c1_0^u1_9)<<1)|(c2_0^u2_9)]);
                if (!g_cfg_v5_deadskip || u[3]) v256_xor(&acc[3], &Q[((c1_0^u1_8^u1_9)<<1)|(c2_0^u2_8^u2_9)]);
            } else half_saved++;
            if (any_hi) {
                if (!g_cfg_v5_deadskip || u[4]) v256_xor(&acc[4], &Q[(c1_4<<1)|c2_4]);
                if (!g_cfg_v5_deadskip || u[5]) v256_xor(&acc[5], &Q[((c1_4^u1_8)<<1)|(c2_4^u2_8)]);
                if (!g_cfg_v5_deadskip || u[6]) v256_xor(&acc[6], &Q[((c1_4^u1_9)<<1)|(c2_4^u2_9)]);
                if (!g_cfg_v5_deadskip || u[7]) v256_xor(&acc[7], &Q[((c1_4^u1_8^u1_9)<<1)|(c2_4^u2_8^u2_9)]);
            } else half_saved++;
        }
    }
    for (int k = 0; k < 8; k++) {
        if (g_cfg_v5_deadskip && !u[k]) continue;
        for (int w = 0; w < 4; w++) al[k].w[w] &= ~acc[k].w[w];
    }
}
uint64_t w_leaf = fused_w + ((eq_cnt << 4) + (eq_cnt << 3) + eq_cnt)
    + ((q_single_cnt << 4) + (q_single_cnt << 3))
    + ((q_eval_cnt << 4) + (q_eval_cnt << 3) + (q_eval_cnt << 2))
    + (q_hit_cnt << 4);
uint64_t s_leaf = fused_s + ((eq_cnt << 4) + (eq_cnt << 3))
    + (pfold_cnt << 2)
    + ((q_single_cnt << 5) + (q_single_cnt << 2))
    + ((q_eval_cnt << 5) + (q_eval_cnt << 3))
    + (q_hit_cnt << 4) + (pop_chk3 << 3) + 32ULL;
if (w_leaf > (half_saved << 2)) w_leaf -= (half_saved << 2);
if (s_leaf > (half_saved << 3)) s_leaf -= (half_saved << 3);
ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
unpack_leaf_survivors_ext(hg, Y_mat, ny, 12, 0U, z_cur, al, 8, tgt);
return; }
(void)n_out;
uint32_t eq_vy[64]; uint8_t eq_lc0[64]; uint8_t eq_qc[64]; uint8_t eq_qa[64]; uint8_t eq_qb[64];
uint8_t eq_prep_done[64]; memset(eq_prep_done, 0, (size_t)hg->n_rem);
Vec256 ra_cache[32][4]; uint32_t ra_done = 0U;
QMask128 q_done = qm_zero();
uint8_t q_c1[MAX_QUADS], q_c2[MAX_QUADS], q_om1[MAX_QUADS], q_om2[MAX_QUADS];
uint64_t er2_snap = g_stats.er2_flushes, r2_snap = g_stats.r2_bs256_flushes;
for (int ext = 0; ext < num_ext && !tgt->found && !g_ops_limit_hit; ext++) {
    Vec256 alive_a[16], acc_a[16];
    uint64_t eq_cnt = 0ULL, q_single_cnt = 0ULL, q_eval_cnt = 0ULL, q_hit_cnt = 0ULL, pfold_cnt = 0ULL, qtr_saved = 0ULL, pop_chk4 = 0ULL;
    uint64_t fused_w = 0ULL, fused_s = 0ULL;
    uint32_t uext = (uint32_t)ext;
    for (int k = 0; k < 16; k++) alive_a[k] = init_alive;
    for (int ri = 0; ri < hg->n_rem; ri++) {
        uint64_t uq[4] = {0ULL, 0ULL, 0ULL, 0ULL};
        uint32_t nz_mask = 0U;
        if (ri > 0) {
            for (int q = 0; q < 4; q++) { int qb = q << 2;
                uint64_t a0 = alive_a[qb+0].w[0] | alive_a[qb+0].w[1] | alive_a[qb+0].w[2] | alive_a[qb+0].w[3];
                uint64_t a1 = alive_a[qb+1].w[0] | alive_a[qb+1].w[1] | alive_a[qb+1].w[2] | alive_a[qb+1].w[3];
                uint64_t a2 = alive_a[qb+2].w[0] | alive_a[qb+2].w[1] | alive_a[qb+2].w[2] | alive_a[qb+2].w[3];
                uint64_t a3 = alive_a[qb+3].w[0] | alive_a[qb+3].w[1] | alive_a[qb+3].w[2] | alive_a[qb+3].w[3];
                if (a0) nz_mask |= 1U << (qb + 0);
                if (a1) nz_mask |= 1U << (qb + 1);
                if (a2) nz_mask |= 1U << (qb + 2);
                if (a3) nz_mask |= 1U << (qb + 3);
                uq[q] = a0 | a1 | a2 | a3;
            }
            if ((uq[0] | uq[1] | uq[2] | uq[3]) == 0ULL) break;
            if (ri >= 7 && ri + 2 < hg->n_rem && pure_popcnt32(nz_mask) <= 10) {
                int tot_sv = 0; uint32_t tm = nz_mask;
                while (tm && tot_sv <= 8) {
                    int ok = pure_lsb32(tm); tm &= tm - 1U; const Vec256 *av = &alive_a[ok]; pop_chk4++;
                    tot_sv += pure_popcnt64(av->w[0]) + pure_popcnt64(av->w[1]) + pure_popcnt64(av->w[2]) + pure_popcnt64(av->w[3]);
                }
                if (tot_sv <= 8) {
                    uint64_t wl = fused_w + ((eq_cnt << 5) + (eq_cnt << 4) + eq_cnt) + ((q_single_cnt << 5) + (q_single_cnt << 3))
                        + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2)) + (q_hit_cnt << 5);
                    uint64_t sl = fused_s + ((eq_cnt << 5) + (eq_cnt << 3)) + (pfold_cnt << 2)
                        + ((q_single_cnt << 5) + (q_single_cnt << 3)) + ((q_eval_cnt << 5) + (q_eval_cnt << 4))
                        + ((q_hit_cnt << 4) + (q_hit_cnt << 3)) + (pop_chk4 << 3) + 48ULL;
                    if (wl > (qtr_saved << 2)) wl -= (qtr_saved << 2);
                    if (sl > (qtr_saved << 3)) sl -= (qtr_saved << 3);
                    ops_add(OPCAT_LEAF, sl + wl, wl);
                    tm = nz_mask;
                    while (tm && !tgt->found && !g_ops_limit_hit) {
                        uint32_t out_k = (uint32_t)pure_lsb32(tm); tm &= tm - 1U; const Vec256 *av = &alive_a[out_k];
                        for (int w = 0; w < 4 && !tgt->found && !g_ops_limit_hit; w++) {
                            uint64_t al = av->w[w];
                            while (al && !tgt->found && !g_ops_limit_hit) {
                                int bit = pure_lsb64(al); al &= al - 1ULL;
                                uint32_t s8 = (uint32_t)((w << 6) | bit);
                                eval_leaf_1pt_ylut_ext(hg, ylut, n_chunks, Y_mat, ny, const_sh, ri, c_cur, c_q2_val, s_active, s_q2_val, z_cur, s8, out_k, uext, tgt);
                            }
                        }
                    }
                    if (g_stats.er2_flushes != er2_snap || g_stats.r2_bs256_flushes != r2_snap) {
                        q_done = qm_zero(); er2_snap = g_stats.er2_flushes; r2_snap = g_stats.r2_bs256_flushes;
#ifndef FREESTANDING_BUILD
                        g_v5_er2_inval++;
#endif
                    }
                    goto next_ext_slice;
                }
            }
        } else {
            uq[0] = uq[1] = uq[2] = uq[3] = ~0ULL; nz_mask = 0xFFFFU;
        }
        int e = (int)hg->rem_eq[ri];
        QMask128 qm = hg->eq_qmask[e];
        if (!eq_prep_done[ri]) {
            eq_prep_done[ri] = 1U;
            uint32_t pm = hg->rem_peel_mask[e] & c_cur;
            uint64_t sm = hg->rem_peel_smask[e] & s_active; uint32_t ly = hg->lm_y[e];
            int lc0 = (int)hg->lm_0[e] ^ fast_par24((hg->lm_c[e] & c_cur) ^ (pm & c_q2_val)) ^ pure_parity64(sm & s_q2_val);
            while (pm) { int a = pure_lsb32(pm); pm &= pm - 1U; ly ^= hg->peel_q2_y[a]; pfold_cnt++; }
            while (sm) { int s = pure_lsb64(sm); sm &= sm - 1ULL; ly ^= hg->span_q2_y[s]; pfold_cnt++; }
            eq_vy[ri] = ylut8_eval(ylut, ly, n_chunks);
            eq_lc0[ri] = (uint8_t)lc0;
            int qc = qm_popcnt(qm);
            eq_qc[ri] = (uint8_t)((qc >= 3) ? 3 : qc);
            if (qc == 1) { eq_qa[ri] = (uint8_t)qm_lsb(qm); }
            else if (qc == 2) { QMask128 tq = qm; eq_qa[ri] = (uint8_t)qm_pop_lsb(&tq); eq_qb[ri] = (uint8_t)qm_lsb(tq); }
        }
        uint32_t vy = eq_vy[ri];
        int b8 = (int)((vy >> 8) & 1U), b9 = (int)((vy >> 9) & 1U), b10 = (int)((vy >> 10) & 1U), b11 = (int)((vy >> 11) & 1U);
        int cr_base = (int)eq_lc0[ri] ^ (int)((vy >> const_sh) & 1U);
        if (uext) cr_base ^= (int)g_par8[((vy >> 12) & 7U) & uext];
        int cr_q[4] = { cr_base, cr_base ^ b10, cr_base ^ b11, cr_base ^ b10 ^ b11 };
        const Vec256 *pl = &g_lin8[vy & 255U];
        if (g_cfg_v5_fused_2q && eq_qc[ri] == 2) {
            int qa = (int)eq_qa[ri], qb = (int)eq_qb[ri];
            Vec256 *Qa = &q_cache[qa << 2], *Qb = &q_cache[qb << 2];
            int qs[2] = { qa, qb };
            for (int si = 0; si < 2; si++) {
                int qi = qs[si];
                if (!qm_get(q_done, qi)) {
                    q_eval_cnt++; Vec256 *Q = &q_cache[qi << 2];
                    uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
                    q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> const_sh) & 1U));
                    q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> const_sh) & 1U));
                    q_om1[qi] = (uint8_t)((v1 >> 8) & 127U); q_om2[qi] = (uint8_t)((v2 >> 8) & 127U);
                    const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
                    for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
                        Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
                    qm_set(&q_done, qi);
                } else { q_hit_cnt++; }
            }
            Vec256 Ra_loc[4]; const Vec256 *Ra = Ra_loc; int ra_hit = 0;
            if (g_cfg_v5_cache_ra && n_ext > 0 && ri < 32) {
                if ((ra_done >> ri) & 1U) {
                    Ra = ra_cache[ri]; ra_hit = 1;
#ifndef FREESTANDING_BUILD
                    g_v5_ra_cache_hits++;
#endif
                } else {
                    for (int k = 0; k < 4; k++) v256_xor_out(&ra_cache[ri][k], pl, &Qa[k]);
                    ra_done |= 1U << ri; Ra = ra_cache[ri];
                }
            } else {
                for (int k = 0; k < 4; k++) v256_xor_out(&Ra_loc[k], pl, &Qa[k]);
            }
            int c1a = (int)q_c1[qa] ^ (uext ? (int)g_par8[(q_om1[qa] >> 4) & uext] : 0);
            int c2a = (int)q_c2[qa] ^ (uext ? (int)g_par8[(q_om2[qa] >> 4) & uext] : 0);
            int c1b = (int)q_c1[qb] ^ (uext ? (int)g_par8[(q_om1[qb] >> 4) & uext] : 0);
            int c2b = (int)q_c2[qb] ^ (uext ? (int)g_par8[(q_om2[qb] >> 4) & uext] : 0);
            int a1_8 = q_om1[qa]&1, a1_9 = (q_om1[qa]>>1)&1, a1_10 = (q_om1[qa]>>2)&1, a1_11 = (q_om1[qa]>>3)&1;
            int a2_8 = q_om2[qa]&1, a2_9 = (q_om2[qa]>>1)&1, a2_10 = (q_om2[qa]>>2)&1, a2_11 = (q_om2[qa]>>3)&1;
            int b1_8 = q_om1[qb]&1, b1_9 = (q_om1[qb]>>1)&1, b1_10 = (q_om1[qb]>>2)&1, b1_11 = (q_om1[qb]>>3)&1;
            int b2_8 = q_om2[qb]&1, b2_9 = (q_om2[qb]>>1)&1, b2_10 = (q_om2[qb]>>2)&1, b2_11 = (q_om2[qb]>>3)&1;
            int a1q[4] = { c1a, c1a^a1_10, c1a^a1_11, c1a^a1_10^a1_11 };
            int a2q[4] = { c2a, c2a^a2_10, c2a^a2_11, c2a^a2_10^a2_11 };
            int b1q[4] = { c1b, c1b^b1_10, c1b^b1_11, c1b^b1_10^b1_11 };
            int b2q[4] = { c2b, c2b^b2_10, c2b^b2_11, c2b^b2_10^b2_11 };
            if (ri == 0) {
#ifndef FREESTANDING_BUILD
                g_v5_fused_2q_r0++;
#endif
                for (int q = 0; q < 4; q++) {
                    int qbase = q << 2, cq = cr_q[q];
                    int sa1 = a1q[q], sa2 = a2q[q], sb1 = b1q[q], sb2 = b2q[q];
                    uint64_t m0 = cq ? 0ULL : ~0ULL, m1 = (cq^b8) ? 0ULL : ~0ULL, m2 = (cq^b9) ? 0ULL : ~0ULL, m3 = (cq^b8^b9) ? 0ULL : ~0ULL;
                    const Vec256 *ra0 = &Ra[(sa1<<1)|sa2], *rb0 = &Qb[(sb1<<1)|sb2];
                    const Vec256 *ra1 = &Ra[((sa1^a1_8)<<1)|(sa2^a2_8)], *rb1 = &Qb[((sb1^b1_8)<<1)|(sb2^b2_8)];
                    const Vec256 *ra2 = &Ra[((sa1^a1_9)<<1)|(sa2^a2_9)], *rb2 = &Qb[((sb1^b1_9)<<1)|(sb2^b2_9)];
                    const Vec256 *ra3 = &Ra[((sa1^a1_8^a1_9)<<1)|(sa2^a2_8^a2_9)], *rb3 = &Qb[((sb1^b1_8^b1_9)<<1)|(sb2^b2_8^b2_9)];
                    for (int w = 0; w < 4; w++) {
                        alive_a[qbase+0].w[w] = ra0->w[w] ^ rb0->w[w] ^ m0;
                        alive_a[qbase+1].w[w] = ra1->w[w] ^ rb1->w[w] ^ m1;
                        alive_a[qbase+2].w[w] = ra2->w[w] ^ rb2->w[w] ^ m2;
                        alive_a[qbase+3].w[w] = ra3->w[w] ^ rb3->w[w] ^ m3;
                    }
                }
                fused_w += ra_hit ? 40ULL : 48ULL; fused_s += 32ULL;
            } else {
#ifndef FREESTANDING_BUILD
                g_v5_fused_2q_rn++;
#endif
                uint64_t n_qtr = 0ULL, n_sl = 0ULL;
                for (int q = 0; q < 4; q++) {
                    if (!uq[q]) continue;
                    n_qtr++; int qbase = q << 2, cq = cr_q[q];
                    int sa1 = a1q[q], sa2 = a2q[q], sb1 = b1q[q], sb2 = b2q[q];
                    if (g_cfg_v5_deadskip) {
                        if (nz_mask & (1U << (qbase+0))) { n_sl++; uint64_t m0 = cq ? 0ULL : ~0ULL; const Vec256 *ra0 = &Ra[(sa1<<1)|sa2], *rb0 = &Qb[(sb1<<1)|sb2]; for (int w = 0; w < 4; w++) alive_a[qbase+0].w[w] &= (ra0->w[w] ^ rb0->w[w] ^ m0); }
                        if (nz_mask & (1U << (qbase+1))) { n_sl++; uint64_t m1 = (cq^b8) ? 0ULL : ~0ULL; const Vec256 *ra1 = &Ra[((sa1^a1_8)<<1)|(sa2^a2_8)], *rb1 = &Qb[((sb1^b1_8)<<1)|(sb2^b2_8)]; for (int w = 0; w < 4; w++) alive_a[qbase+1].w[w] &= (ra1->w[w] ^ rb1->w[w] ^ m1); }
                        if (nz_mask & (1U << (qbase+2))) { n_sl++; uint64_t m2 = (cq^b9) ? 0ULL : ~0ULL; const Vec256 *ra2 = &Ra[((sa1^a1_9)<<1)|(sa2^a2_9)], *rb2 = &Qb[((sb1^b1_9)<<1)|(sb2^b2_9)]; for (int w = 0; w < 4; w++) alive_a[qbase+2].w[w] &= (ra2->w[w] ^ rb2->w[w] ^ m2); }
                        if (nz_mask & (1U << (qbase+3))) { n_sl++; uint64_t m3 = (cq^b8^b9) ? 0ULL : ~0ULL; const Vec256 *ra3 = &Ra[((sa1^a1_8^a1_9)<<1)|(sa2^a2_8^a2_9)], *rb3 = &Qb[((sb1^b1_8^b1_9)<<1)|(sb2^b2_8^b2_9)]; for (int w = 0; w < 4; w++) alive_a[qbase+3].w[w] &= (ra3->w[w] ^ rb3->w[w] ^ m3); }
                    } else {
                        n_sl += 4ULL;
                        uint64_t m0 = cq ? 0ULL : ~0ULL, m1 = (cq^b8) ? 0ULL : ~0ULL, m2 = (cq^b9) ? 0ULL : ~0ULL, m3 = (cq^b8^b9) ? 0ULL : ~0ULL;
                        const Vec256 *ra0 = &Ra[(sa1<<1)|sa2], *rb0 = &Qb[(sb1<<1)|sb2];
                        const Vec256 *ra1 = &Ra[((sa1^a1_8)<<1)|(sa2^a2_8)], *rb1 = &Qb[((sb1^b1_8)<<1)|(sb2^b2_8)];
                        const Vec256 *ra2 = &Ra[((sa1^a1_9)<<1)|(sa2^a2_9)], *rb2 = &Qb[((sb1^b1_9)<<1)|(sb2^b2_9)];
                        const Vec256 *ra3 = &Ra[((sa1^a1_8^a1_9)<<1)|(sa2^a2_8^a2_9)], *rb3 = &Qb[((sb1^b1_8^b1_9)<<1)|(sb2^b2_8^b2_9)];
                        for (int w = 0; w < 4; w++) {
                            alive_a[qbase+0].w[w] &= (ra0->w[w] ^ rb0->w[w] ^ m0);
                            alive_a[qbase+1].w[w] &= (ra1->w[w] ^ rb1->w[w] ^ m1);
                            alive_a[qbase+2].w[w] &= (ra2->w[w] ^ rb2->w[w] ^ m2);
                            alive_a[qbase+3].w[w] &= (ra3->w[w] ^ rb3->w[w] ^ m3);
                        }
                    }
                }
                if (g_cfg_v5_deadskip) {
                    /* Per-live-slice conservative >= 1.50x charge: 4 + 5*n_sl (vs actual 4 + 3*n_sl, when n_sl=4*n_qtr -> 20*n_qtr >= 18*n_qtr) */
#ifndef FREESTANDING_BUILD
                    g_v5_dskip_tot += (n_qtr << 2); g_v5_dskip_cnt += ((n_qtr << 2) - n_sl);
#endif
                    fused_w += (ra_hit ? 4ULL : 10ULL) + (n_sl << 2) + n_sl;
                    fused_s += 24ULL + (n_qtr << 2) + (n_sl << 1);
                } else {
                    fused_w += (ra_hit ? 4ULL : 10ULL) + (n_qtr << 4) + (n_qtr << 1);
                    fused_s += 24ULL + (n_qtr << 3);
                }
            }
            continue;
        }
        if (g_cfg_v5_fused_2q && eq_qc[ri] == 1) {
            int qi = (int)eq_qa[ri]; Vec256 *Q = &q_cache[qi << 2];
            if (!qm_get(q_done, qi)) {
                q_eval_cnt++;
                uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
                q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> const_sh) & 1U));
                q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> const_sh) & 1U));
                q_om1[qi] = (uint8_t)((v1 >> 8) & 127U); q_om2[qi] = (uint8_t)((v2 >> 8) & 127U);
                const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
                for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
                    Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
                qm_set(&q_done, qi);
            } else { q_hit_cnt++; }
            int c1_0 = (int)q_c1[qi] ^ (uext ? (int)g_par8[(q_om1[qi] >> 4) & uext] : 0);
            int c2_0 = (int)q_c2[qi] ^ (uext ? (int)g_par8[(q_om2[qi] >> 4) & uext] : 0);
            int u1_8 = q_om1[qi]&1, u1_9 = (q_om1[qi]>>1)&1, u1_10 = (q_om1[qi]>>2)&1, u1_11 = (q_om1[qi]>>3)&1;
            int u2_8 = q_om2[qi]&1, u2_9 = (q_om2[qi]>>1)&1, u2_10 = (q_om2[qi]>>2)&1, u2_11 = (q_om2[qi]>>3)&1;
            int c1_q[4] = { c1_0, c1_0^u1_10, c1_0^u1_11, c1_0^u1_10^u1_11 };
            int c2_q[4] = { c2_0, c2_0^u2_10, c2_0^u2_11, c2_0^u2_10^u2_11 };
            if (ri == 0) {
#ifndef FREESTANDING_BUILD
                g_v5_fused_1q_r0++;
#endif
                for (int q = 0; q < 4; q++) {
                    int qbase = q << 2, cq = cr_q[q], s1 = c1_q[q], s2 = c2_q[q];
                    uint64_t m0 = cq ? 0ULL : ~0ULL, m1 = (cq^b8) ? 0ULL : ~0ULL, m2 = (cq^b9) ? 0ULL : ~0ULL, m3 = (cq^b8^b9) ? 0ULL : ~0ULL;
                    const Vec256 *qa0 = &Q[(s1<<1)|s2], *qa1 = &Q[((s1^u1_8)<<1)|(s2^u2_8)];
                    const Vec256 *qa2 = &Q[((s1^u1_9)<<1)|(s2^u2_9)], *qa3 = &Q[((s1^u1_8^u1_9)<<1)|(s2^u2_8^u2_9)];
                    for (int w = 0; w < 4; w++) { uint64_t pw = pl->w[w];
                        alive_a[qbase+0].w[w] = pw ^ qa0->w[w] ^ m0;
                        alive_a[qbase+1].w[w] = pw ^ qa1->w[w] ^ m1;
                        alive_a[qbase+2].w[w] = pw ^ qa2->w[w] ^ m2;
                        alive_a[qbase+3].w[w] = pw ^ qa3->w[w] ^ m3;
                    }
                }
                fused_w += 40ULL; fused_s += 28ULL;
            } else {
#ifndef FREESTANDING_BUILD
                g_v5_fused_1q_rn++;
#endif
                uint64_t n_qtr = 0ULL, n_sl = 0ULL;
                for (int q = 0; q < 4; q++) {
                    if (!uq[q]) continue;
                    n_qtr++; int qbase = q << 2, cq = cr_q[q], s1 = c1_q[q], s2 = c2_q[q];
                    if (g_cfg_v5_deadskip) {
                        if (nz_mask & (1U << (qbase+0))) { n_sl++; uint64_t m0 = cq ? 0ULL : ~0ULL; const Vec256 *qa0 = &Q[(s1<<1)|s2]; for (int w = 0; w < 4; w++) alive_a[qbase+0].w[w] &= (pl->w[w] ^ qa0->w[w] ^ m0); }
                        if (nz_mask & (1U << (qbase+1))) { n_sl++; uint64_t m1 = (cq^b8) ? 0ULL : ~0ULL; const Vec256 *qa1 = &Q[((s1^u1_8)<<1)|(s2^u2_8)]; for (int w = 0; w < 4; w++) alive_a[qbase+1].w[w] &= (pl->w[w] ^ qa1->w[w] ^ m1); }
                        if (nz_mask & (1U << (qbase+2))) { n_sl++; uint64_t m2 = (cq^b9) ? 0ULL : ~0ULL; const Vec256 *qa2 = &Q[((s1^u1_9)<<1)|(s2^u2_9)]; for (int w = 0; w < 4; w++) alive_a[qbase+2].w[w] &= (pl->w[w] ^ qa2->w[w] ^ m2); }
                        if (nz_mask & (1U << (qbase+3))) { n_sl++; uint64_t m3 = (cq^b8^b9) ? 0ULL : ~0ULL; const Vec256 *qa3 = &Q[((s1^u1_8^u1_9)<<1)|(s2^u2_8^u2_9)]; for (int w = 0; w < 4; w++) alive_a[qbase+3].w[w] &= (pl->w[w] ^ qa3->w[w] ^ m3); }
                    } else {
                        n_sl += 4ULL;
                        uint64_t m0 = cq ? 0ULL : ~0ULL, m1 = (cq^b8) ? 0ULL : ~0ULL, m2 = (cq^b9) ? 0ULL : ~0ULL, m3 = (cq^b8^b9) ? 0ULL : ~0ULL;
                        const Vec256 *qa0 = &Q[(s1<<1)|s2], *qa1 = &Q[((s1^u1_8)<<1)|(s2^u2_8)];
                        const Vec256 *qa2 = &Q[((s1^u1_9)<<1)|(s2^u2_9)], *qa3 = &Q[((s1^u1_8^u1_9)<<1)|(s2^u2_8^u2_9)];
                        for (int w = 0; w < 4; w++) { uint64_t pw = pl->w[w];
                            alive_a[qbase+0].w[w] &= (pw ^ qa0->w[w] ^ m0);
                            alive_a[qbase+1].w[w] &= (pw ^ qa1->w[w] ^ m1);
                            alive_a[qbase+2].w[w] &= (pw ^ qa2->w[w] ^ m2);
                            alive_a[qbase+3].w[w] &= (pw ^ qa3->w[w] ^ m3);
                        }
                    }
                }
                if (g_cfg_v5_deadskip) {
                    fused_w += (n_sl << 1) + n_sl; fused_s += 16ULL + (n_qtr << 1) + n_sl;
                } else {
                    fused_w += 12ULL * n_qtr; fused_s += 16ULL + 6ULL * n_qtr;
                }
            }
            continue;
        }
        eq_cnt++;
        for (int q = 0; q < 4; q++) {
            if (!uq[q]) { qtr_saved++; continue; }
            int qbase = q << 2, cq = cr_q[q];
            uint64_t m0 = -(uint64_t)cq, m1 = -(uint64_t)(cq ^ b8), m2 = -(uint64_t)(cq ^ b9), m3 = -(uint64_t)(cq ^ b8 ^ b9);
            for (int w = 0; w < 4; w++) { uint64_t pw = pl->w[w];
                acc_a[qbase+0].w[w] = pw ^ m0; acc_a[qbase+1].w[w] = pw ^ m1;
                acc_a[qbase+2].w[w] = pw ^ m2; acc_a[qbase+3].w[w] = pw ^ m3; }
        }
        while (!qm_is_zero(qm)) {
            int qi = qm_pop_lsb(&qm); Vec256 *Q = &q_cache[qi << 2];
            if (!qm_get(q_done, qi)) {
                q_eval_cnt++;
                uint32_t v1 = ylut8_eval(ylut, hg->q1_y[qi], n_chunks); uint32_t v2 = ylut8_eval(ylut, hg->q2_y[qi], n_chunks);
                q_c1[qi] = (uint8_t)((int)hg->q1_0[qi] ^ fast_par24(hg->q1_c[qi] & c_cur) ^ (int)((v1 >> const_sh) & 1U));
                q_c2[qi] = (uint8_t)((int)hg->q2_0[qi] ^ fast_par24(hg->q2_c[qi] & c_cur) ^ (int)((v2 >> const_sh) & 1U));
                q_om1[qi] = (uint8_t)((v1 >> 8) & 127U); q_om2[qi] = (uint8_t)((v2 >> 8) & 127U);
                const Vec256 *p1 = &g_lin8[v1 & 255U]; const Vec256 *p2 = &g_lin8[v2 & 255U];
                for (int w = 0; w < 4; w++) { uint64_t a = p1->w[w], b = p2->w[w]; uint64_t q0 = a & b;
                    Q[0].w[w] = q0; Q[1].w[w] = a ^ q0; Q[2].w[w] = b ^ q0; Q[3].w[w] = ~(a | b); }
                qm_set(&q_done, qi);
            } else { q_hit_cnt++; }
            int c1_0 = (int)q_c1[qi] ^ (uext ? (int)g_par8[(q_om1[qi] >> 4) & uext] : 0);
            int c2_0 = (int)q_c2[qi] ^ (uext ? (int)g_par8[(q_om2[qi] >> 4) & uext] : 0);
            int u1_8 = q_om1[qi]&1, u1_9 = (q_om1[qi]>>1)&1, u1_10 = (q_om1[qi]>>2)&1, u1_11 = (q_om1[qi]>>3)&1;
            int u2_8 = q_om2[qi]&1, u2_9 = (q_om2[qi]>>1)&1, u2_10 = (q_om2[qi]>>2)&1, u2_11 = (q_om2[qi]>>3)&1;
            int c1_q[4] = { c1_0, c1_0^u1_10, c1_0^u1_11, c1_0^u1_10^u1_11 };
            int c2_q[4] = { c2_0, c2_0^u2_10, c2_0^u2_11, c2_0^u2_10^u2_11 };
            for (int q = 0; q < 4; q++) {
                if (!uq[q]) { qtr_saved++; continue; }
                int qbase = q << 2, s1 = c1_q[q], s2 = c2_q[q];
#ifndef FREESTANDING_BUILD
                g_v5_dskip_tot += 4ULL;
#endif
                if (!g_cfg_v5_deadskip || (nz_mask & (1U << (qbase+0)))) v256_xor(&acc_a[qbase+0], &Q[(s1<<1)|s2]);
#ifndef FREESTANDING_BUILD
                else g_v5_dskip_cnt++;
#endif
                if (!g_cfg_v5_deadskip || (nz_mask & (1U << (qbase+1)))) v256_xor(&acc_a[qbase+1], &Q[((s1^u1_8)<<1)|(s2^u2_8)]);
#ifndef FREESTANDING_BUILD
                else g_v5_dskip_cnt++;
#endif
                if (!g_cfg_v5_deadskip || (nz_mask & (1U << (qbase+2)))) v256_xor(&acc_a[qbase+2], &Q[((s1^u1_9)<<1)|(s2^u2_9)]);
#ifndef FREESTANDING_BUILD
                else g_v5_dskip_cnt++;
#endif
                if (!g_cfg_v5_deadskip || (nz_mask & (1U << (qbase+3)))) v256_xor(&acc_a[qbase+3], &Q[((s1^u1_8^u1_9)<<1)|(s2^u2_8^u2_9)]);
#ifndef FREESTANDING_BUILD
                else g_v5_dskip_cnt++;
#endif
            }
        }
        for (int q = 0; q < 4; q++) {
            if (!uq[q]) continue;
            int qbase = q << 2; for (int w = 0; w < 4; w++) {
                alive_a[qbase+0].w[w] &= ~acc_a[qbase+0].w[w]; alive_a[qbase+1].w[w] &= ~acc_a[qbase+1].w[w];
                alive_a[qbase+2].w[w] &= ~acc_a[qbase+2].w[w]; alive_a[qbase+3].w[w] &= ~acc_a[qbase+3].w[w];
            }
        }
    }
    uint64_t w_leaf = fused_w + ((eq_cnt << 5) + (eq_cnt << 4) + eq_cnt)
        + ((q_single_cnt << 5) + (q_single_cnt << 3))
        + ((q_eval_cnt << 5) + (q_eval_cnt << 3) + (q_eval_cnt << 2))
        + (q_hit_cnt << 5);
    uint64_t s_leaf = fused_s + ((eq_cnt << 5) + (eq_cnt << 3))
        + (pfold_cnt << 2)
        + ((q_single_cnt << 5) + (q_single_cnt << 3))
        + ((q_eval_cnt << 5) + (q_eval_cnt << 4))
        + ((q_hit_cnt << 4) + (q_hit_cnt << 3)) + (pop_chk4 << 3) + (ext == 0 ? 40ULL : 20ULL);
    if (w_leaf > (qtr_saved << 2)) w_leaf -= (qtr_saved << 2);
    if (s_leaf > (qtr_saved << 3)) s_leaf -= (qtr_saved << 3);
    ops_add(OPCAT_LEAF, s_leaf + w_leaf, w_leaf);
    unpack_leaf_survivors_ext(hg, Y_mat, ny, const_sh, uext, z_cur, alive_a, 16, tgt);
    if (g_stats.er2_flushes != er2_snap || g_stats.r2_bs256_flushes != r2_snap) {
        q_done = qm_zero(); er2_snap = g_stats.er2_flushes; r2_snap = g_stats.r2_bs256_flushes;
#ifndef FREESTANDING_BUILD
        g_v5_er2_inval++;
#endif
    }
next_ext_slice: ;
} }
static void dfs_halfgap(int depth, uint32_t c_cur, uint64_t z_cur, uint64_t piv_row[32], uint32_t piv_has,
uint32_t c_con_mask[64], uint8_t c_con_rhs[64], int n_ccon, DfsTarget *tgt) { const Phase2HalfGapWS *hg = &g_ws.p2;
if (tgt->found || g_ops_limit_hit) return;
int ny = hg->ny, m = hg->m; if (depth == m) {
dfs_eval_leaf(c_cur, z_cur, piv_row, piv_has, c_con_mask, c_con_rhs, n_ccon, tgt); return; }
uint32_t chosen_mask = (1U << (depth + 1)) - 1U; uint32_t future_mask = hg->c_mask ^ chosen_mask;
uint32_t cm_mask = hg->c_mask; uint64_t y_mask = hg->y_mask; int head_k = (int)hg->depth_lin_head[depth + 1];
for (int bit = 0; bit < 2; bit++) { g_stats.hg_dfs_nodes++;
uint32_t c_next = c_cur | ((uint32_t)bit << depth); uint64_t z_next = bit ? (z_cur ^ hg->Zc[depth]) : z_cur;
int bad = 0; uint64_t ccon_par = 0ULL; int ci; for (ci = 0; ci < n_ccon; ci++) {
if ((c_con_mask[ci] & future_mask) == 0U) { ccon_par++;
if ((uint8_t)fast_par24(c_con_mask[ci] & c_next) != c_con_rhs[ci]) { bad = 1; break; } } }
if (bad) { ops_add(OPCAT_DFS, 16ULL + ((uint64_t)(ci + 1) << 3) + (ccon_par << 3), 0ULL);
continue; } if (head_k < 0) { ops_add(OPCAT_DFS, 18ULL + ((uint64_t)n_ccon << 3) + (ccon_par << 3), 0ULL);
dfs_halfgap(depth + 1, c_next, z_next, piv_row, piv_has, c_con_mask, c_con_rhs, n_ccon, tgt);
if (tgt->found || g_ops_limit_hit) return;
continue; } uint32_t ins_piv_mask = 0U; int n_ccon_cur = n_ccon; uint64_t peel_xors = 0ULL, elim_iters = 0ULL;
for (int k = head_k; k >= 0 && !bad; k = (int)hg->rem_lin_next[k]) { uint64_t v = hg->rem_lin_base[k];
uint32_t pm = hg->rem_lin_pmask[k] & c_next; while (pm) { int b = pure_lsb32(pm); pm &= pm - 1U;
v ^= hg->aug_q2[b]; peel_xors++; } uint64_t sm = hg->rem_lin_smask[k]; while (sm) {
int s = pure_lsb64(sm); sm &= sm - 1ULL; int sqi = (int)hg->span_qi[s];
if ((int)hg->q1_0[sqi] ^ fast_par24(hg->q1_c[sqi] & c_next)) v ^= hg->span_aug_q2[s];
peel_xors += 2ULL; } while (1) { uint32_t lhs = (uint32_t)(v & y_mask);
if (!lhs) { uint32_t cm = (uint32_t)((v >> ny) & cm_mask);
uint8_t rc = (uint8_t)((v >> (ny + m)) & 1ULL); if ((cm & future_mask) == 0U) { ccon_par++;
if ((uint8_t)fast_par24(cm & c_next) != rc) bad = 1;
} else if (n_ccon_cur < 64) { c_con_mask[n_ccon_cur] = cm; c_con_rhs[n_ccon_cur] = rc; n_ccon_cur++; }
break; } elim_iters++; int msb = pure_msb32(lhs); if ((piv_has >> msb) & 1U) v ^= piv_row[msb];
else { piv_row[msb] = v; piv_has |= 1U << msb; ins_piv_mask |= 1U << msb; break; } } }
ops_add(OPCAT_DFS, 24ULL + ((uint64_t)n_ccon << 3) + (ccon_par << 3) + (peel_xors << 3) + (elim_iters << 4), 0ULL);
if (!bad) { dfs_halfgap(depth + 1, c_next, z_next, piv_row, piv_has, c_con_mask, c_con_rhs, n_ccon_cur, tgt); }
piv_has ^= ins_piv_mask; if (tgt->found || g_ops_limit_hit) return; } }
typedef struct { int good_fams; int best_delta_eff; uint64_t best_est_cost; uint64_t second_est_cost; int best_n_orig;
int best_n_red; int best_nq; int best_eqs_pas; } ProbeSummary;
static inline int pas_reduce_vec(const Phase2HalfGapWS *hg, Vec320 *v, uint8_t *rb, uint64_t *n_steps) {
uint64_t st = 0ULL; while (1) { int msb = v320_msb288(v);
st++; if (msb < 0) { *n_steps += st; return -1; }
if (hg->phas[msb]) { v320_xor(v, &hg->scr.pas_sel.pbasis[msb]);
*rb ^= hg->prhs[msb];
} else {
*n_steps += st;
return msb; } } }
static int pas_eval_row_opts(const Phase2HalfGapWS *hg, int pid, int cands[32], int *best_add_out, uint64_t *n_steps) {
uint8_t lm = g_pas_hg_lm[pid]; int best_add = 99, nc = 0; if (lm == 31) { Vec320 rv[5];
int rp[5]; uint8_t rcb[5]; for (int x = 0; x < 5; x++) { rv[x] = hg->pas_B_proj[pid][x];
rcb[x] = (uint8_t)(rv[x].w[4] >> 63); rv[x].w[4] &= V288_W4_MASK;
rp[x] = pas_reduce_vec(hg, &rv[x], &rcb[x], n_steps); } for (int a = 0; a < 5; a++) { int b = (int)MOD5[a + 2];
int add_a = (rp[a] >= 0) ? 1 : 0; int add_b = 0; int dep_ab = 0; uint8_t dep_cb = 0; if (rp[b] < 0) { add_b = 0;
} else if (rp[a] >= 0 && rp[b] == rp[a]) { Vec320 tmp = rv[b];
v320_xor(&tmp, &rv[a]); uint8_t tcb = (uint8_t)(rcb[b] ^ rcb[a]); int tp = pas_reduce_vec(hg, &tmp, &tcb, n_steps);
if (tp < 0) { add_b = 0; dep_ab = 1; dep_cb = tcb; }
else add_b = 1;
} else { add_b = 1; }
int add = add_a + add_b; if (add > best_add) continue;
if (add < best_add) { best_add = add; nc = 0; }
for (int r1 = 0; r1 < 2; r1++) { if (rp[a] < 0 && (uint8_t)r1 != rcb[a]) continue;
for (int r2 = 0; r2 < 2; r2++) { if (rp[b] < 0 && (uint8_t)r2 != rcb[b]) continue;
if (dep_ab && ((uint8_t)(r1 ^ r2) != dep_cb)) continue;
cands[nc++] = (a << 2) | (r1 << 1) | r2; } } }
*best_add_out = best_add;
return nc; } int nopts = (int)g_pas_n_uopts[lm]; const PasFlatOpt *uopts = g_pas_uopts[lm]; int o = 0;
while (o < nopts) { uint8_t ma = uopts[o].m_a, mb = uopts[o].m_b;
int o_end = o + 1; while (o_end < nopts && uopts[o_end].m_a == ma && uopts[o_end].m_b == mb) o_end++;
Vec320 va; v320_zero(&va); uint8_t cba = 0; int pa = -1; if (ma) { for (int x = 0; x < 5; x++) if ((ma >> x) & 1U) {
v320_xor(&va, &hg->pas_B_proj[pid][x]); cba ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63); }
va.w[4] &= V288_W4_MASK; pa = pas_reduce_vec(hg, &va, &cba, n_steps); }
Vec320 vb; v320_zero(&vb); uint8_t cbb = 0; int pb = -1; int dep_ab = 0; uint8_t dep_cb = 0; if (mb) {
for (int x = 0; x < 5; x++) if ((mb >> x) & 1U) { v320_xor(&vb, &hg->pas_B_proj[pid][x]);
cbb ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63); } vb.w[4] &= V288_W4_MASK;
pb = pas_reduce_vec(hg, &vb, &cbb, n_steps); if (pa >= 0 && pb == pa) { Vec320 tmp = vb; v320_xor(&tmp, &va);
uint8_t tcb = (uint8_t)(cbb ^ cba); int tp = pas_reduce_vec(hg, &tmp, &tcb, n_steps);
if (tp < 0) { pb = -2; dep_ab = 1; dep_cb = tcb; } } }
int add = ((pa >= 0) ? 1 : 0) + ((pb >= 0) ? 1 : 0); if (add <= best_add) { for (int oi = o; oi < o_end; oi++) {
uint8_t ra = uopts[oi].rhs_a, rb = uopts[oi].rhs_b; if (ma && pa < 0 && ra != cba) continue;
if (mb && pb == -1 && rb != cbb) continue;
if (dep_ab && ((uint8_t)(ra ^ rb) != dep_cb)) continue;
if (add < best_add) { best_add = add; nc = 0; }
cands[nc++] = oi; } } o = o_end; }
*best_add_out = best_add;
return nc; }
static inline void pas_insert_opt(Phase2HalfGapWS *hg, int pid, const PasFlatOpt *op,
uint8_t *p_is_q1, uint64_t *n_steps) { uint8_t ms[2] = { op->m_a, op->m_b }, rs[2] = { op->rhs_a, op->rhs_b };
for (int r = 0; r < 2; r++) { if (!ms[r]) continue;
Vec320 v; v320_zero(&v); uint8_t rb = rs[r]; for (int x = 0; x < 5; x++) { if ((ms[r] >> x) & 1U) {
v320_xor(&v, &hg->pas_B_proj[pid][x]); rb ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63); } } v.w[4] &= V288_W4_MASK;
int msb = pas_reduce_vec(hg, &v, &rb, n_steps); if (msb >= 0) { hg->phas[msb] = 1;
hg->scr.pas_sel.pbasis[msb] = v; hg->prhs[msb] = rb; if (p_is_q1) p_is_q1[msb] = op->has_quad ? 1U : 0U; } } }
static inline void pas_insert_opt_tagged(Phase2HalfGapWS *hg, int pid, const PasFlatOpt *op,
uint8_t *p_is_q1, uint8_t *p_eq5_tag, uint64_t *n_steps) { uint8_t ms[2] = { op->m_a, op->m_b }, rs[2] = { op->rhs_a, op->rhs_b };
for (int r = 0; r < 2; r++) { if (!ms[r]) continue;
Vec320 v; v320_zero(&v); uint8_t rb = rs[r]; for (int x = 0; x < 5; x++) { if ((ms[r] >> x) & 1U) {
v320_xor(&v, &hg->pas_B_proj[pid][x]); rb ^= (uint8_t)(hg->pas_B_proj[pid][x].w[4] >> 63); } } v.w[4] &= V288_W4_MASK;
int msb = pas_reduce_vec(hg, &v, &rb, n_steps); if (msb >= 0) { hg->phas[msb] = 1;
hg->scr.pas_sel.pbasis[msb] = v; hg->prhs[msb] = rb;
if (p_is_q1) p_is_q1[msb] = op->has_quad ? 1U : 0U;
if (p_eq5_tag && g_pas_hg_lm[pid] == 31) p_eq5_tag[msb] = (uint8_t)((pid << 1) | r); } } }
static inline int echelon64_try(uint64_t basis[64], uint64_t vec, int commit, uint64_t *ops_cnt) {
uint64_t tmp = vec, st = 0ULL; while (tmp) { st++;
int msb = pure_msb64(tmp); if (basis[msb]) tmp ^= basis[msb];
else { if (commit) basis[msb] = tmp;
*ops_cnt += 4ULL + (st << 4);
return 1; } }
*ops_cnt += 4ULL + (st << 4);
return 0; }
/* ==================== 6-Pass deg2_null Bilinear ANF RREF (F8 External (L,C) Sync) + Iterated H~_c Closure ==================== */
static __attribute__((noinline)) int run_deg2_null_and_hc(Phase2HalfGapWS *hg, int *n_red_io, int *nq_io, int k_quad, int cat) {
(void)k_quad; int n_red = *n_red_io; int nq = *nq_io; if (nq <= 0 || n_red <= 0) return 1;
uint64_t (*M_anf)[64] = (uint64_t (*)[64])(void *)&hg->scr.bs.st_bs[0]; uint64_t tot_s_ops = 0ULL, tot_w_ops = 0ULL;
for (int pass = 0; pass < 6; pass++) { int changed = 0;
QMask128 live = qm_zero(); for (int e = 0; e < nq; e++) { live.lo |= hg->eq_qmask_orig[e].lo;
live.hi |= hg->eq_qmask_orig[e].hi; } if (hg->er2_valid) { int n_er2f = g_n_er2_eqs + g_n_er2_af;
for (int fi = 0; fi < n_er2f; fi++) { live.lo |= hg->er2_qm[fi].lo; live.hi |= hg->er2_qm[fi].hi; } }
tot_s_ops += ((uint64_t)nq << 2); QMask128 q_iter = live; while (!qm_is_zero(q_iter)) { int qi = qm_pop_lsb(&q_iter);
uint64_t a = hg->qz1m[qi], b = hg->qz2m[qi]; uint8_t ca = hg->qz1c[qi], cb = hg->qz2c[qi]; int is_deg = 0;
uint64_t add_m = 0ULL; uint8_t add_c = 0U; if (a == 0ULL) { is_deg = 1;
if (ca) { add_m = b; add_c = cb; }
} else if (b == 0ULL) { is_deg = 1;
if (cb) { add_m = a; add_c = ca; }
} else if (a == b) { is_deg = 1;
if (ca == cb) { add_m = a; add_c = ca; }
} else if (a > b) { hg->qz1m[qi] = b; hg->qz1c[qi] = cb;
hg->qz2m[qi] = a; hg->qz2c[qi] = ca; } if (is_deg) { changed = 1;
g_stats.hc_quads_stripped++; QMask128 qbit = qm_zero(); qm_set(&qbit, qi); for (int e = 0; e < nq; e++) {
if (qm_get(hg->eq_qmask_orig[e], qi)) { hg->eq_qmask_orig[e] = qm_andnot(hg->eq_qmask_orig[e], qbit);
hg->eq_lm[e] ^= add_m; hg->eq_lc[e] ^= add_c; } } if (hg->er2_valid) { int n_er2f = g_n_er2_eqs + g_n_er2_af;
for (int fi = 0; fi < n_er2f; fi++) { if (qm_get(hg->er2_qm[fi], qi)) {
hg->er2_qm[fi] = qm_andnot(hg->er2_qm[fi], qbit); hg->er2_lm[fi] ^= add_m; hg->er2_lc[fi] ^= add_c; } } }
hg->qz1m[qi] = 0ULL; hg->qz2m[qi] = 0ULL; hg->qz1c[qi] = 0U; hg->qz2c[qi] = 0U; tot_s_ops += ((uint64_t)nq << 3); } }
int live_list[MAX_QUADS], n_live = 0; live = qm_zero(); for (int e = 0; e < nq; e++) {
live.lo |= hg->eq_qmask_orig[e].lo; live.hi |= hg->eq_qmask_orig[e].hi; } q_iter = live;
while (!qm_is_zero(q_iter)) live_list[n_live++] = qm_pop_lsb(&q_iter);
for (int ii = 0; ii < n_live; ii++) { int qi = live_list[ii];
uint64_t ai = hg->qz1m[qi], bi = hg->qz2m[qi]; if (ai == 0ULL || bi == 0ULL) continue;
uint8_t cai = hg->qz1c[qi], cbi = hg->qz2c[qi]; for (int jj = ii + 1; jj < n_live; jj++) { int qj = live_list[jj];
if (hg->qz1m[qj] == ai && hg->qz2m[qj] == bi) { uint8_t caj = hg->qz1c[qj], cbj = hg->qz2c[qj];
uint64_t add_m = ((cai ^ caj) ? bi : 0ULL) ^ ((cbi ^ cbj) ? ai : 0ULL);
uint8_t add_c = (uint8_t)((cai & cbi) ^ (caj & cbj)); QMask128 qbi_m = qm_zero(); qm_set(&qbi_m, qi);
QMask128 qbj_m = qm_zero(); qm_set(&qbj_m, qj); for (int e = 0; e < nq; e++) { if (qm_get(hg->eq_qmask_orig[e], qj)) {
hg->eq_qmask_orig[e] = qm_andnot(hg->eq_qmask_orig[e], qbj_m);
hg->eq_qmask_orig[e] = qm_xor(hg->eq_qmask_orig[e], qbi_m); hg->eq_lm[e] ^= add_m; hg->eq_lc[e] ^= add_c; } }
if (hg->er2_valid) { int n_er2f = g_n_er2_eqs + g_n_er2_af;
for (int fi = 0; fi < n_er2f; fi++) { if (qm_get(hg->er2_qm[fi], qj)) {
hg->er2_qm[fi] = qm_andnot(hg->er2_qm[fi], qbj_m); hg->er2_qm[fi] = qm_xor(hg->er2_qm[fi], qbi_m);
hg->er2_lm[fi] ^= add_m; hg->er2_lc[fi] ^= add_c; } } } hg->qz1m[qj] = 0ULL; hg->qz2m[qj] = 0ULL;
hg->qz1c[qj] = 0U; hg->qz2c[qj] = 0U; changed = 1; g_stats.hc_quads_stripped++; tot_s_ops += ((uint64_t)nq << 3); } }
} tot_s_ops += (sh_mul_u64((uint64_t)n_live, (uint64_t)n_live) << 2); uint64_t D_q[MAX_QUADS]; uint8_t C_q[MAX_QUADS];
for (int ii = 0; ii < n_live; ii++) { int qi = live_list[ii];
uint64_t a = hg->qz1m[qi], b = hg->qz2m[qi]; uint8_t ca = hg->qz1c[qi], cb = hg->qz2c[qi];
D_q[qi] = (a & b) ^ (ca ? b : 0ULL) ^ (cb ? a : 0ULL); C_q[qi] = (uint8_t)(ca & cb); } int eq_order[64];
uint8_t eq_pc[64]; for (int e = 0; e < nq; e++) { eq_order[e] = e;
eq_pc[e] = (uint8_t)qm_popcnt(hg->eq_qmask_orig[e]); } for (int i = 1; i < nq; i++) {
int key = eq_order[i], p = i - 1; uint8_t kpc = eq_pc[key];
while (p >= 0 && eq_pc[eq_order[p]] > kpc) { eq_order[p + 1] = eq_order[p]; p--; }
eq_order[p + 1] = key; } uint64_t nz_rows[64]; uint64_t anf_l[64]; uint8_t anf_c[64]; int keep_idx[64];
int piv_r[64], piv_c[64], n_piv = 0; uint64_t lin_row[64]; uint8_t lin_rhs[64]; uint8_t lin_has[64];
memset(lin_has, 0, sizeof(lin_has)); int n_new_lin = 0; uint64_t build_xors = 0ULL, elim_xors = 0ULL;
for (int oi = 0; oi < nq; oi++) { int e = eq_order[oi];
QMask128 qm = hg->eq_qmask_orig[e]; uint64_t al = hg->eq_lm[e]; uint8_t ac = hg->eq_lc[e];
uint64_t *curM = M_anf[n_piv]; for (int r = 0; r < n_red; r++) curM[r] = 0ULL;
uint64_t cur_nz = 0ULL; QMask128 tq = qm; while (!qm_is_zero(tq)) { int qi = qm_pop_lsb(&tq);
uint64_t a = hg->qz1m[qi], b = hg->qz2m[qi]; al ^= D_q[qi]; ac ^= C_q[qi]; uint64_t u = a | b; while (u) {
int r = pure_lsb64(u); u &= u - 1ULL; uint64_t hi_mask = (r + 1 < 64) ? (~0ULL << (r + 1)) : 0ULL;
uint64_t row_val = (((a >> r) & 1ULL) ? b : 0ULL) ^ (((b >> r) & 1ULL) ? a : 0ULL); row_val &= hi_mask; if (row_val) {
curM[r] ^= row_val; if (curM[r]) cur_nz |= (1ULL << r);
else cur_nz &= ~(1ULL << r);
build_xors++; } } } for (int pi = 0; pi < n_piv && cur_nz; pi++) { int pr = piv_r[pi], pc = piv_c[pi];
if ((curM[pr] >> pc) & 1ULL) { uint64_t pnz = nz_rows[pi];
const uint64_t *pM = M_anf[pi]; while (pnz) { int r = pure_lsb64(pnz); pnz &= pnz - 1ULL;
curM[r] ^= pM[r]; if (curM[r]) cur_nz |= (1ULL << r);
else cur_nz &= ~(1ULL << r);
elim_xors++; } al ^= anf_l[pi]; ac ^= anf_c[pi]; } } if (cur_nz == 0ULL) { uint64_t v = al;
uint8_t rb = ac; while (v) { int msb = pure_msb64(v);
if (lin_has[msb]) { v ^= lin_row[msb]; rb ^= lin_rhs[msb]; }
else { lin_has[msb] = 1; lin_row[msb] = v; lin_rhs[msb] = rb; n_new_lin++; break; } }
if (v == 0ULL && rb != 0U) { g_stats.deg2_unsat++;
ops_add(cat, tot_s_ops + (build_xors << 3) + (elim_xors << 3), tot_w_ops); return 0; } } else {
int pr = pure_lsb64(cur_nz); int pc = pure_lsb64(curM[pr]); piv_r[n_piv] = pr; piv_c[n_piv] = pc;
nz_rows[n_piv] = cur_nz; anf_l[n_piv] = al; anf_c[n_piv] = ac; keep_idx[n_piv] = e; n_piv++; } }
tot_s_ops += ((uint64_t)nq << 4) + (build_xors << 3) + (elim_xors << 3); if (n_piv < nq) { QMask128 tmp_qm[64];
uint64_t tmp_lm[64]; uint8_t tmp_lc[64]; for (int i = 0; i < n_piv; i++) { int e = keep_idx[i];
tmp_qm[i] = hg->eq_qmask_orig[e]; tmp_lm[i] = hg->eq_lm[e]; tmp_lc[i] = hg->eq_lc[e]; }
for (int i = 0; i < n_piv; i++) { hg->eq_qmask_orig[i] = tmp_qm[i];
hg->eq_qmask[i] = tmp_qm[i]; hg->eq_lm[i] = tmp_lm[i]; hg->eq_lc[i] = tmp_lc[i]; } nq = n_piv; changed = 1; }
if (n_new_lin == 0) { if (!changed) break;
continue; } g_stats.deg2_lin_found += (uint64_t)n_new_lin; int lps[64], nlps = 0, fcs[64], new_n_red = 0;
for (int r = 0; r < n_red; r++) { if (lin_has[r]) lps[nlps++] = r;
else fcs[new_n_red++] = r; }
for (int i = 0; i < nlps; i++) { int p = lps[i];
for (int j = i + 1; j < nlps; j++) { int q = lps[j];
if ((lin_row[q] >> p) & 1ULL) { lin_row[q] ^= lin_row[p];
lin_rhs[q] ^= lin_rhs[p]; } } } uint64_t z_off = 0ULL;
for (int i = 0; i < nlps; i++) if (lin_rhs[lps[i]]) z_off |= (1ULL << lps[i]);
uint64_t Z_map[64]; for (int nr = 0; nr < new_n_red; nr++) { int fc = fcs[nr];
uint64_t vm = (1ULL << fc); for (int i = 0; i < nlps; i++) if ((lin_row[lps[i]] >> fc) & 1ULL) vm |= (1ULL << lps[i]);
Z_map[nr] = vm; } Row537 new_u_z0 = hg->u_z0; uint64_t uz_x = 0ULL; uint64_t zt = z_off;
while (zt) { int b = pure_lsb64(zt); zt &= zt - 1ULL; r537_xor(&new_u_z0, &hg->U_z[b]); uz_x++; }
hg->u_z0 = new_u_z0; Row537 *new_U_z = (Row537 *)(void *)&hg->scr.bs.st_bs[0];
for (int nr = 0; nr < new_n_red; nr++) { r537_zero(&new_U_z[nr]);
uint64_t zm = Z_map[nr];
while (zm) { int b = pure_lsb64(zm); zm &= zm - 1ULL; r537_xor(&new_U_z[nr], &hg->U_z[b]); uz_x++; } }
for (int nr = 0; nr < new_n_red; nr++) hg->U_z[nr] = new_U_z[nr];
for (int e = 0; e < nq; e++) { uint64_t om = hg->eq_lm[e];
hg->eq_lc[e] ^= (uint8_t)pure_parity64(om & z_off); uint64_t nm = 0ULL;
for (int nr = 0; nr < new_n_red; nr++) if (pure_parity64(om & Z_map[nr])) nm |= (1ULL << nr);
hg->eq_lm[e] = nm; } if (hg->er2_valid) { int n_er2f = g_n_er2_eqs + g_n_er2_af;
for (int fi = 0; fi < n_er2f; fi++) { uint64_t om = hg->er2_lm[fi];
hg->er2_lc[fi] ^= (uint8_t)pure_parity64(om & z_off); uint64_t nm = 0ULL;
for (int nr = 0; nr < new_n_red; nr++) if (pure_parity64(om & Z_map[nr])) nm |= (1ULL << nr);
hg->er2_lm[fi] = nm; } } live = qm_zero();
for (int e = 0; e < nq; e++) { live.lo |= hg->eq_qmask_orig[e].lo; live.hi |= hg->eq_qmask_orig[e].hi; }
if (hg->er2_valid) { int n_er2f = g_n_er2_eqs + g_n_er2_af;
for (int fi = 0; fi < n_er2f; fi++) { live.lo |= hg->er2_qm[fi].lo; live.hi |= hg->er2_qm[fi].hi; } }
q_iter = live; while (!qm_is_zero(q_iter)) { int qi = qm_pop_lsb(&q_iter);
uint64_t o1 = hg->qz1m[qi], o2 = hg->qz2m[qi]; hg->qz1c[qi] ^= (uint8_t)pure_parity64(o1 & z_off);
hg->qz2c[qi] ^= (uint8_t)pure_parity64(o2 & z_off); uint64_t n1 = 0ULL, n2 = 0ULL;
for (int nr = 0; nr < new_n_red; nr++) { if (pure_parity64(o1 & Z_map[nr])) n1 |= (1ULL << nr);
if (pure_parity64(o2 & Z_map[nr])) n2 |= (1ULL << nr); }
hg->qz1m[qi] = n1; hg->qz2m[qi] = n2; } n_red = new_n_red;
tot_s_ops += (sh_mul_u64((uint64_t)nlps, (uint64_t)nlps) << 2) + (uz_x << 4)
+ (sh_mul_u64((uint64_t)nq + ((uint64_t)n_live << 1), (uint64_t)new_n_red) << 3); tot_w_ops += (uz_x << 2) + uz_x;
if (n_red <= 0 || nq <= 0) break; }
ops_add(cat, tot_s_ops + tot_w_ops, tot_w_ops);
*n_red_io = n_red;
*nq_io = nq;
hg->n_red = n_red; hg->nq = nq; return 1; }
/* ==================== 2-Pass D_eff-Targeting Coordinate Descent (dc_solve_eq5, F7 Sound) ==================== */
static inline int dc_v256_insert(Vec256 *P_row, uint8_t *P_rhs, uint8_t *P_has,
Vec256 v, uint8_t rb, uint64_t *xors_cnt) { while (1) { int msb = v256_msb240(&v);
if (msb < 0) return rb ? -1 : 0;
if (P_has[msb]) { v256_xor(&v, &P_row[msb]);
rb ^= P_rhs[msb]; (*xors_cnt)++; } else { P_has[msb] = 1;
P_row[msb] = v; P_rhs[msb] = rb; return 1; } } }
static inline void dc_v256_reduce(const Vec256 *P_row, const uint8_t *P_rhs, const uint8_t *P_has,
Vec256 *v, uint8_t *rb, uint64_t *xors_cnt) { Vec256 t = *v; uint8_t c = *rb; while (1) { int msb = v256_msb240(&t);
if (msb < 0) break;
if (P_has[msb]) { v256_xor(&t, &P_row[msb]);
c ^= P_rhs[msb]; (*xors_cnt)++; } else { break; } }
*v = t; *rb = c;
}
static inline void dc_v256_reduce_full(const Vec256 *P_row, const uint8_t *P_rhs, const uint8_t *P_has,
Vec256 *v, uint8_t *rb, uint64_t *xors_cnt) { Vec256 t = *v; uint8_t c = *rb; for (int w = 3; w >= 0; w--) {
uint64_t rem = t.w[w]; while (rem) { int b = pure_msb64(rem);
int col = (w << 6) + b; rem &= ~(1ULL << b); if (P_has[col]) { v256_xor(&t, &P_row[col]);
c ^= P_rhs[col]; rem = t.w[w] & ((b > 0) ? ((1ULL << b) - 1ULL) : 0ULL); (*xors_cnt)++; } } }
*v = t; *rb = c;
}
static inline int dc_u64_insert(uint64_t lrow[64], uint8_t lrhs[64], uint8_t lhas[64],
uint64_t v, uint8_t rb, int *lrank) { while (v) { int msb = pure_msb64(v);
if (lhas[msb]) { v ^= lrow[msb]; rb ^= lrhs[msb]; }
else { lhas[msb] = 1; lrow[msb] = v; lrhs[msb] = rb; (*lrank)++; return 1; } }
return rb ? -1 : 0; }
static inline void dc_u64_reduce_full(const uint64_t lrow[64], const uint8_t lrhs[64], const uint8_t lhas[64],
uint64_t *v, uint8_t *rb) { uint64_t t = *v; uint8_t c = *rb; uint64_t scan = t; while (scan) {
int msb = pure_msb64(scan); if (lhas[msb]) { t ^= lrow[msb];
c ^= lrhs[msb]; scan = t & ((msb > 0) ? ((1ULL << msb) - 1ULL) : 0ULL); } else { scan &= ~(1ULL << msb); } }
*v = t; *rb = c;
}
static inline void dc_eval_pas_out5_v256(
const Vec256 B_lin[5], const uint8_t B_c[5], int a, int r1, int r2, Vec256 out_lin[5], uint8_t out_c[5])
{ int a1 = (int)MOD5[a + 1], a2 = (int)MOD5[a + 2], a3 = (int)MOD5[a + 3], a4 = (int)MOD5[a + 4];
if (r2) { out_lin[a] = B_lin[a1]; out_c[a] = (uint8_t)(r1 ^ 1 ^ B_c[a1]); }
else { v256_zero(&out_lin[a]); out_c[a] = (uint8_t)r1; }
out_lin[a1] = B_lin[a1]; out_c[a1] = B_c[a1]; if (!r2) { v256_xor(&out_lin[a1], &B_lin[a3]); out_c[a1] ^= B_c[a3]; }
v256_zero(&out_lin[a2]); out_c[a2] = (uint8_t)r2; out_lin[a3] = B_lin[a3]; out_c[a3] = B_c[a3];
if (r1) { v256_xor(&out_lin[a3], &B_lin[a4]); out_c[a3] ^= (uint8_t)(1 ^ B_c[a4]); }
out_lin[a4] = B_lin[a4]; out_c[a4] = B_c[a4]; if (!r1) { v256_xor(&out_lin[a4], &B_lin[a1]); out_c[a4] ^= B_c[a1]; } }
static inline void dc_eval_pas_out5_u64(
const uint64_t bm[5], const uint8_t bc[5], int a, int r1, int r2, uint64_t om[5], uint8_t oc[5])
{ int a1 = (int)MOD5[a + 1], a2 = (int)MOD5[a + 2], a3 = (int)MOD5[a + 3], a4 = (int)MOD5[a + 4];
if (r2) { om[a] = bm[a1]; oc[a] = (uint8_t)(r1 ^ 1 ^ bc[a1]); }
else { om[a] = 0ULL; oc[a] = (uint8_t)r1; }
om[a1] = bm[a1] ^ (r2 ? 0ULL : bm[a3]); oc[a1] = (uint8_t)(bc[a1] ^ (r2 ? 0 : bc[a3])); om[a2] = 0ULL;
oc[a2] = (uint8_t)r2; om[a3] = bm[a3] ^ (r1 ? bm[a4] : 0ULL); oc[a3] = (uint8_t)(bc[a3] ^ (r1 ? (1 ^ bc[a4]) : 0));
om[a4] = bm[a4] ^ (r1 ? 0ULL : bm[a1]); oc[a4] = (uint8_t)(bc[a4] ^ (r1 ? 0 : bc[a1])); }
static __attribute__((noinline)) int dc_solve_eq5(
Phase2HalfGapWS *hg, const uint8_t best_perm[MAX_PAS_ROWS], uint8_t best_opt[MAX_PAS_ROWS], int n_passes,
uint8_t safe_flip_out[MAX_PAS_ROWS], int cat)
{ if (safe_flip_out) memset(safe_flip_out, 0, MAX_PAS_ROWS);
int NB = hg->n_bfree; int n_lt5 = 0, n_eq5 = 0; for (int i = 0; i < g_n_pas_hg; i++) {
if (g_pas_hg_lm[best_perm[i]] != 31) n_lt5++;
else n_eq5++; }
if (n_eq5 == 0 || n_eq5 > 32 || n_passes <= 0) return 999;
for (int i = 0; i < n_lt5; i++) if (g_pas_hg_lm[best_perm[i]] == 31) return 999;
for (int i = 0; i < n_eq5; i++) if (g_pas_hg_lm[best_perm[n_lt5 + i]] != 31) return 999;
memset(hg->phas, 0, (size_t)NB); uint64_t pas13_steps = 0ULL; for (int i = 0; i < n_lt5; i++) {
int pid = (int)best_perm[i]; uint8_t lm = g_pas_hg_lm[pid];
pas_insert_opt(hg, pid, &g_pas_uopts[lm][best_opt[i]], NULL, &pas13_steps); }
int ppivs[MAX_NBFREE], npp13 = 0, fcols[MAX_NBFREE], n13 = 0;
for (int c = 0; c < NB; c++) { if (hg->phas[c]) ppivs[npp13++] = c; else fcols[n13++] = c; }
if (n13 >= MAX_NORIG || n13 < 20) return 999;
uint64_t pb13_xors = 0ULL; for (int i = 0; i < npp13; i++) { int p = ppivs[i];
for (int j = i + 1; j < npp13; j++) { int q = ppivs[j];
if (v320_get(&hg->scr.pas_sel.pbasis[q], p)) { v320_xor(&hg->scr.pas_sel.pbasis[q], &hg->scr.pas_sel.pbasis[p]);
hg->prhs[q] ^= hg->prhs[p]; pb13_xors++; } } } Row537 u0_13 = hg->u_base0; uint64_t vu13_xors = 0ULL;
for (int i = 0; i < npp13; i++) { if (hg->prhs[ppivs[i]]) { r537_xor(&u0_13, &hg->U_bfree[ppivs[i]]); vu13_xors++; } }
for (int j = 0; j < n13; j++) { int fc = fcols[j];
hg->V_u[j] = hg->U_bfree[fc]; for (int i = 0; i < npp13; i++) { if (v320_get(&hg->scr.pas_sel.pbasis[ppivs[i]], fc)) {
r537_xor(&hg->V_u[j], &hg->U_bfree[ppivs[i]]); vu13_xors++; } } }
ops_add(cat, ((uint64_t)npp13 << 4) + (pb13_xors << 3) + (vu13_xors << 4),
(pb13_xors << 1) + ((vu13_xors << 2) + vu13_xors)); Vec256 *st_lo = hg->scr.bs.st_bs; Vec256 *C_bs = hg->scr.bs.C_bs;
Vec256 n13_mask = {{0ULL, 0ULL, 0ULL, 0ULL}}; for (int j = 0; j < n13; j++) v256_set(&n13_mask, j);
Vec256 n13_p1_mask = n13_mask; v256_set(&n13_p1_mask, n13);
load_rows_to_st_lo_bs(st_lo, hg->V_u, n13, &u0_13, 1, cat); keccak_L_lo_bs256(st_lo, g_cur_r0.dA0, C_bs, cat);
Vec256 *pas27_B_lin = &C_bs[160]; uint8_t pas27_B_c[32][5]; uint8_t eq5_pid[32]; for (int j = 0; j < n_eq5; j++) {
int pid = (int)best_perm[n_lt5 + j]; eq5_pid[j] = (uint8_t)pid;
int rb = (int)MUL5[g_pas_hg_y[pid]], z = (int)g_pas_hg_z[pid]; for (int x = 0; x < 5; x++) {
int idx = ((rb + x) << 5) + z; Vec256 v = st_lo[idx]; int c = v256_get(&v, n13); uint64_t cm = c ? ~0ULL : 0ULL;
Vec256 *dst = &pas27_B_lin[(j << 2) + j + x]; for (int w = 0; w < 4; w++) dst->w[w] = (v.w[w] ^ cm) & n13_mask.w[w];
pas27_B_c[j][x] = (uint8_t)c; v256_zero(&st_lo[idx]); } } int k_act = 0; Vec256 *act_qva = &C_bs[295];
Vec256 *act_l1_t = &C_bs[327]; Vec256 *act_l2_t = &C_bs[359]; uint8_t act_l1_c[32], act_l2_c[32];
const uint64_t *act_r1_inc[32]; for (int i = 0; i < hg->n_w2q && k_act < 32; i++) {
if ((hg->w2q[i].r1_inc[0] | hg->w2q[i].r1_inc[1] | hg->w2q[i].r1_inc[2]) == 0ULL) continue;
int rb = (int)MUL5[hg->w2q[i].y], z = (int)hg->w2q[i].z; int m1 = (int)hg->w2q[i].m1, m2 = (int)hg->w2q[i].m2;
Vec256 v1 = {{0ULL,0ULL,0ULL,0ULL}}, v2 = {{0ULL,0ULL,0ULL,0ULL}}; for (int x = 0; x < 5; x++) {
int idx = ((rb + x) << 5) + z; if ((m1 >> x) & 1) v256_xor(&v1, &st_lo[idx]);
if ((m2 >> x) & 1) v256_xor(&v2, &st_lo[idx]); }
int c1 = v256_get(&v1, n13), c2 = v256_get(&v2, n13); uint64_t cm1 = c1 ? ~0ULL : 0ULL, cm2 = c2 ? ~0ULL : 0ULL;
Vec256 v1_t, v2_t, qva; for (int w = 0; w < 4; w++) { v1_t.w[w] = (v1.w[w] ^ cm1) & n13_mask.w[w];
v2_t.w[w] = (v2.w[w] ^ cm2) & n13_mask.w[w]; qva.w[w] = (v1.w[w] & v2.w[w]) & n13_p1_mask.w[w]; }
int z1 = ((v1_t.w[0]|v1_t.w[1]|v1_t.w[2]|v1_t.w[3]) == 0ULL);
int z2 = ((v2_t.w[0]|v2_t.w[1]|v2_t.w[2]|v2_t.w[3]) == 0ULL);
int eq12 = (v1_t.w[0]==v2_t.w[0] && v1_t.w[1]==v2_t.w[1] && v1_t.w[2]==v2_t.w[2] && v1_t.w[3]==v2_t.w[3]);
if (z1 || z2 || eq12) continue;
act_l1_t[k_act] = v1_t; act_l1_c[k_act] = (uint8_t)c1; act_l2_t[k_act] = v2_t; act_l2_c[k_act] = (uint8_t)c2;
act_qva[k_act] = qva; act_r1_inc[k_act] = hg->w2q[i].r1_inc; k_act++; } keccak_chi_iota_lo_bs256(st_lo, 0, cat);
keccak_L_lo_bs256(st_lo, g_dA1, C_bs, cat); int n_eq_tot = g_n_r1_eqs + g_n_polar0; Vec256 *raw_tmp = &C_bs[0];
QMask128 base_eq_qm[160]; uint8_t base_eq_c[160]; for (int e = 0; e < n_eq_tot; e++) { v256_zero(&raw_tmp[e]);
base_eq_qm[e] = qm_zero(); if (e < g_n_r1_eqs) { int rb_row = (int)MUL5[g_r1_eqs[e].y], ez = (int)g_r1_eqs[e].z;
uint8_t em = g_r1_eqs[e].m;
for (int x = 0; x < 5; x++) if ((em >> x) & 1U) v256_xor(&raw_tmp[e], &st_lo[((rb_row + x) << 5) + ez]);
} else { int pidx = e - g_n_r1_eqs;
for (int l = 0; l < 25; l++) { uint32_t lm8 = g_polar0_mask[pidx][l];
while (lm8) { int bz = pure_lsb64((uint64_t)lm8); lm8 &= lm8 - 1U;
v256_xor(&raw_tmp[e], &st_lo[(l << 5) + bz]); } } } } for (int qi = 0; qi < k_act; qi++) {
const uint64_t *inc = act_r1_inc[qi]; for (int w = 0; w < 3; w++) { uint64_t m_inc = inc[w];
int base_e = w << 6; while (m_inc) { int b = pure_lsb64(m_inc); m_inc &= m_inc - 1ULL;
int e = base_e + b; if (e < n_eq_tot) { qm_set(&base_eq_qm[e], qi);
v256_xor(&raw_tmp[e], &act_qva[qi]); } } } } Vec256 *base_eq_lin = &st_lo[0]; for (int e = 0; e < n_eq_tot; e++) {
uint8_t eq_rhs = (e < g_n_r1_eqs) ? g_r1_eqs[e].rhs : g_polar0_rhs[e - g_n_r1_eqs];
int bb = v256_get(&raw_tmp[e], n13); uint64_t bm = bb ? ~0ULL : 0ULL;
for (int w = 0; w < 4; w++) base_eq_lin[e].w[w] = (raw_tmp[e].w[w] ^ bm) & n13_mask.w[w];
base_eq_c[e] = (uint8_t)(eq_rhs ^ (uint8_t)bb); } ops_add(cat, ((uint64_t)n_eq_tot << 6), ((uint64_t)n_eq_tot << 3));
uint8_t cur_opt[32]; for (int j = 0; j < n_eq5; j++) cur_opt[j] = best_opt[n_lt5 + j];
Vec256 *P_rest_row = &st_lo[160]; Vec256 *E_rest_lin = &st_lo[416]; Vec256 *V_rest_map = &st_lo[576];
Vec256 *q_piv_lin = &st_lo[640]; uint64_t dc_v256_xors = 0ULL, dc_s64_ops = 0ULL; g_stats.dc_calls++;
int last_win_deff = 999;
for (int pass = 0; pass < n_passes; pass++) { int pass_flips = 0; if (safe_flip_out) memset(safe_flip_out, 0, MAX_PAS_ROWS);
for (int j = 0; j < n_eq5; j++) { int pid_j = (int)eq5_pid[j];
uint8_t P_has[256], P_rhs[256]; memset(P_has, 0, (size_t)n13); int p_bad = 0; for (int e = 0; e < n_eq_tot; e++) {
E_rest_lin[e] = base_eq_lin[e]; } uint8_t E_rest_c[160]; QMask128 Q_rest[160];
memcpy(E_rest_c, base_eq_c, (size_t)n_eq_tot); memcpy(Q_rest, base_eq_qm, (size_t)n_eq_tot * sizeof(QMask128));
for (int k = 0; k < n_eq5; k++) { if (k == j) continue;
int o = (int)cur_opt[k]; int a = o >> 2, r1 = (o >> 1) & 1, r2 = o & 1; int a2 = (int)MOD5[a + 2];
const Vec256 *Bk = &pas27_B_lin[(k << 2) + k];
if (dc_v256_insert(P_rest_row, P_rhs, P_has, Bk[a], (uint8_t)(pas27_B_c[k][a] ^ r1), &dc_v256_xors) < 0) { p_bad = 1; break; }
if (dc_v256_insert(P_rest_row, P_rhs, P_has, Bk[a2], (uint8_t)(pas27_B_c[k][a2] ^ r2), &dc_v256_xors) < 0) { p_bad = 1; break; }
Vec256 ol[5]; uint8_t oc[5]; dc_eval_pas_out5_v256(Bk, pas27_B_c[k], a, r1, r2, ol, oc); int pid_k = (int)eq5_pid[k];
for (int x = 0; x < 5; x++) { const uint64_t *inc = g_pas_r1_inc[pid_k][x];
int is_z_lin = ((ol[x].w[0]|ol[x].w[1]|ol[x].w[2]|ol[x].w[3]) == 0ULL);
if (is_z_lin && oc[x] == 0U && x != a2) continue;
for (int w = 0; w < 3; w++) { uint64_t m_inc = inc[w];
int base_e = w << 6; while (m_inc) { int b = pure_lsb64(m_inc); m_inc &= m_inc - 1ULL;
int e = base_e + b; if (e < n_eq_tot) { if (!is_z_lin) { v256_xor(&E_rest_lin[e], &ol[x]); dc_v256_xors++; }
E_rest_c[e] ^= oc[x]; if (x == a2) qm_set(&Q_rest[e], k_act + k); } } } } }
if (p_bad) continue;
for (int qi = 0; qi < k_act; qi++) { Vec256 v1 = act_l1_t[qi], v2 = act_l2_t[qi];
uint8_t c1 = act_l1_c[qi], c2 = act_l2_c[qi]; dc_v256_reduce_full(P_rest_row, P_rhs, P_has, &v1, &c1, &dc_v256_xors);
dc_v256_reduce_full(P_rest_row, P_rhs, P_has, &v2, &c2, &dc_v256_xors);
int z1 = ((v1.w[0]|v1.w[1]|v1.w[2]|v1.w[3]) == 0ULL); int z2 = ((v2.w[0]|v2.w[1]|v2.w[2]|v2.w[3]) == 0ULL);
int eq12 = (v1.w[0]==v2.w[0] && v1.w[1]==v2.w[1] && v1.w[2]==v2.w[2] && v1.w[3]==v2.w[3]); if (z1 || z2 || eq12) {
Vec256 am = {{0ULL,0ULL,0ULL,0ULL}}; uint8_t ac = 0U; if (z1) { if (c1) { am = v2; ac = c2; } }
else if (z2) { if (c2) { am = v1; ac = c1; } }
else { if (c1 == c2) { am = v1; ac = c1; } }
QMask128 qbit = qm_zero(); qm_set(&qbit, qi); for (int e = 0; e < n_eq_tot; e++) { if (qm_get(Q_rest[e], qi)) {
Q_rest[e] = qm_andnot(Q_rest[e], qbit); v256_xor(&E_rest_lin[e], &am); E_rest_c[e] ^= ac; } } } }
for (int k = 0; k < n_eq5; k++) { if (k == j) continue;
int o = (int)cur_opt[k]; int a = o >> 2; int a3 = (int)MOD5[a + 3], a4 = (int)MOD5[a + 4];
const Vec256 *Bk = &pas27_B_lin[(k << 2) + k]; Vec256 v1 = Bk[a3], v2 = Bk[a4];
uint8_t c1 = (uint8_t)(pas27_B_c[k][a3] ^ 1U), c2 = pas27_B_c[k][a4];
dc_v256_reduce_full(P_rest_row, P_rhs, P_has, &v1, &c1, &dc_v256_xors);
dc_v256_reduce_full(P_rest_row, P_rhs, P_has, &v2, &c2, &dc_v256_xors);
int z1 = ((v1.w[0]|v1.w[1]|v1.w[2]|v1.w[3]) == 0ULL); int z2 = ((v2.w[0]|v2.w[1]|v2.w[2]|v2.w[3]) == 0ULL);
int eq12 = (v1.w[0]==v2.w[0] && v1.w[1]==v2.w[1] && v1.w[2]==v2.w[2] && v1.w[3]==v2.w[3]); if (z1 || z2 || eq12) {
Vec256 am = {{0ULL,0ULL,0ULL,0ULL}}; uint8_t ac = 0U; if (z1) { if (c1) { am = v2; ac = c2; } }
else if (z2) { if (c2) { am = v1; ac = c1; } }
else { if (c1 == c2) { am = v1; ac = c1; } }
int qid = k_act + k; QMask128 qbit = qm_zero(); qm_set(&qbit, qid); for (int e = 0; e < n_eq_tot; e++) {
if (qm_get(Q_rest[e], qid)) { Q_rest[e] = qm_andnot(Q_rest[e], qbit);
v256_xor(&E_rest_lin[e], &am); E_rest_c[e] ^= ac; } } } } uint64_t touch[3] = {0ULL, 0ULL, 0ULL};
for (int x = 0; x < 5; x++) { for (int w = 0; w < 3; w++) touch[w] |= g_pas_r1_inc[pid_j][x][w]; }
int8_t q_piv_of[MAX_QUADS]; memset(q_piv_of, -1, sizeof(q_piv_of)); QMask128 q_piv_qm[64]; uint8_t q_piv_c[64];
int n_qpiv_r = 0; int hp_e[160], n_hp = 0; int rest_bad = 0; for (int e = 0; e < n_eq_tot; e++) {
if ((touch[e >> 6] >> (e & 63)) & 1ULL) { hp_e[n_hp++] = e;
continue; } QMask128 qm = Q_rest[e]; Vec256 lm = E_rest_lin[e]; uint8_t lc = E_rest_c[e]; while (!qm_is_zero(qm)) {
int msb = qm_msb(qm); int pi = (int)q_piv_of[msb]; if (pi >= 0) { qm = qm_xor(qm, q_piv_qm[pi]);
v256_xor(&lm, &q_piv_lin[pi]); lc ^= q_piv_c[pi]; dc_v256_xors++; } else { if (n_qpiv_r < 64) {
q_piv_of[msb] = (int8_t)n_qpiv_r; q_piv_qm[n_qpiv_r] = qm; q_piv_lin[n_qpiv_r]= lm; q_piv_c[n_qpiv_r] = lc;
n_qpiv_r++; } break; } } if (qm_is_zero(qm)) {
if (dc_v256_insert(P_rest_row, P_rhs, P_has, lm, lc, &dc_v256_xors) < 0) { rest_bad = 1; break; } } }
if (rest_bad) continue;
int rp_cols[256], n_rp = 0, fr_cols[256], nr_rest = 0; for (int c = 0; c < n13; c++) {
if (P_has[c]) rp_cols[n_rp++] = c;
else fr_cols[nr_rest++] = c; }
int best_o = (int)cur_opt[j]; int best_deff = 9999, best_nred = -9999, best_nq = 9999; int cur_deff = 9999;
uint8_t opt_ok[20]; int opt_deff[20]; memset(opt_ok, 0, sizeof(opt_ok));
if (nr_rest <= 63) { for (int ii = 0; ii < n_rp; ii++) { int p = rp_cols[ii];
for (int jj = ii + 1; jj < n_rp; jj++) { int q = rp_cols[jj];
if (v256_get(&P_rest_row[q], p)) { v256_xor(&P_rest_row[q], &P_rest_row[p]);
P_rhs[q] ^= P_rhs[p]; dc_v256_xors++; } } } Vec256 t0_r; v256_zero(&t0_r);
for (int ii = 0; ii < n_rp; ii++) if (P_rhs[rp_cols[ii]]) v256_set(&t0_r, rp_cols[ii]);
for (int r = 0; r < nr_rest; r++) { int fc = fr_cols[r];
v256_zero(&V_rest_map[r]); v256_set(&V_rest_map[r], fc); for (int ii = 0; ii < n_rp; ii++) {
if (v256_get(&P_rest_row[rp_cols[ii]], fc)) v256_set(&V_rest_map[r], rp_cols[ii]); } }
uint64_t bm64[5]; uint8_t bc[5]; const Vec256 *Bj = &pas27_B_lin[(j << 2) + j]; for (int x = 0; x < 5; x++) {
bc[x] = (uint8_t)(pas27_B_c[j][x] ^ (uint8_t)v256_dot240(&Bj[x], &t0_r)); uint64_t m = 0ULL;
for (int r = 0; r < nr_rest; r++) if (v256_dot240(&Bj[x], &V_rest_map[r])) m |= 1ULL << r;
bm64[x] = m; } uint64_t qp_lm64[64]; uint8_t qp_lc[64]; for (int pi = 0; pi < n_qpiv_r; pi++) {
qp_lc[pi] = (uint8_t)(q_piv_c[pi] ^ (uint8_t)v256_dot240(&q_piv_lin[pi], &t0_r)); uint64_t m = 0ULL;
for (int r = 0; r < nr_rest; r++) if (v256_dot240(&q_piv_lin[pi], &V_rest_map[r])) m |= 1ULL << r;
qp_lm64[pi] = m; } uint64_t hp_lm64[64]; uint8_t hp_lc[64]; QMask128 hp_qm[64]; if (n_hp > 64) n_hp = 64;
for (int hi = 0; hi < n_hp; hi++) { int e = hp_e[hi];
hp_qm[hi] = Q_rest[e]; hp_lc[hi] = (uint8_t)(E_rest_c[e] ^ (uint8_t)v256_dot240(&E_rest_lin[e], &t0_r));
uint64_t m = 0ULL; for (int r = 0; r < nr_rest; r++) if (v256_dot240(&E_rest_lin[e], &V_rest_map[r])) m |= 1ULL << r;
hp_lm64[hi] = m; } uint64_t hp_inc_x[5] = {0ULL, 0ULL, 0ULL, 0ULL, 0ULL}; for (int hi = 0; hi < n_hp; hi++) {
int e = hp_e[hi]; for (int x = 0; x < 5; x++) {
if ((g_pas_r1_inc[pid_j][x][e >> 6] >> (e & 63)) & 1ULL) hp_inc_x[x] |= 1ULL << hi; } }
dc_s64_ops += sh_mul_u64((uint64_t)(5 + n_qpiv_r + n_hp), (uint64_t)(nr_rest + 1)) << 3;
for (int o = 0; o < 20; o++) { int a = o >> 2, r1 = (o >> 1) & 1, r2 = o & 1;
int a2 = (int)MOD5[a + 2], a3 = (int)MOD5[a + 3], a4 = (int)MOD5[a + 4];
uint64_t lrow[64]; uint8_t lrhs[64], lhas[64]; memset(lhas, 0, (size_t)nr_rest); int lrank = 0;
if (dc_u64_insert(lrow, lrhs, lhas, bm64[a], (uint8_t)(bc[a] ^ r1), &lrank) < 0) continue;
if (dc_u64_insert(lrow, lrhs, lhas, bm64[a2], (uint8_t)(bc[a2] ^ r2), &lrank) < 0) continue;
uint64_t q1m = bm64[a3], q2m = bm64[a4]; uint8_t q1c = (uint8_t)(bc[a3] ^ 1U), q2c = bc[a4];
dc_u64_reduce_full(lrow, lrhs, lhas, &q1m, &q1c); dc_u64_reduce_full(lrow, lrhs, lhas, &q2m, &q2c); int qj_live = 1;
uint64_t qj_am = 0ULL; uint8_t qj_ac = 0U; if (q1m == 0ULL) { qj_live = 0; if (q1c) { qj_am = q2m; qj_ac = q2c; } }
else if (q2m == 0ULL) { qj_live = 0; if (q2c) { qj_am = q1m; qj_ac = q1c; } }
else if (q1m == q2m) { qj_live = 0; if (q1c == q2c) { qj_am = q1m; qj_ac = q1c; } }
uint64_t om[5]; uint8_t oc[5]; dc_eval_pas_out5_u64(bm64, bc, a, r1, r2, om, oc);
if (!qj_live) { om[a2] ^= qj_am; oc[a2] ^= qj_ac; }
int8_t qo_of[MAX_QUADS]; QMask128 qo_qm[64]; uint64_t qo_lm[64]; uint8_t qo_lc[64];
memcpy(qo_of, q_piv_of, sizeof(qo_of)); memcpy(qo_qm, q_piv_qm, (size_t)n_qpiv_r * sizeof(QMask128));
memcpy(qo_lm, qp_lm64, (size_t)n_qpiv_r * sizeof(uint64_t)); memcpy(qo_lc, qp_lc, (size_t)n_qpiv_r);
int n_qpo = n_qpiv_r; int bad_o = 0; for (int hi = 0; hi < n_hp; hi++) { QMask128 qm = hp_qm[hi];
uint64_t lm = hp_lm64[hi]; uint8_t lc = hp_lc[hi]; uint64_t hbit = 1ULL << hi; for (int x = 0; x < 5; x++) {
if (hp_inc_x[x] & hbit) { lm ^= om[x];
lc ^= oc[x]; } } if (qj_live && (hp_inc_x[a2] & hbit)) qm_set(&qm, k_act + j);
while (!qm_is_zero(qm)) { int msb = qm_msb(qm);
int pi = (int)qo_of[msb]; if (pi >= 0) { qm = qm_xor(qm, qo_qm[pi]);
lm ^= qo_lm[pi]; lc ^= qo_lc[pi]; } else { if (n_qpo < 64) { qo_of[msb] = (int8_t)n_qpo;
qo_qm[n_qpo] = qm; qo_lm[n_qpo] = lm; qo_lc[n_qpo] = lc; n_qpo++; } break; } } if (qm_is_zero(qm)) {
if (dc_u64_insert(lrow, lrhs, lhas, lm, lc, &lrank) < 0) { bad_o = 1; break; } } }
if (bad_o) continue;
int n_red_o = nr_rest - lrank; int nq_o = n_qpo; int deff_o = (nq_o << 1) - n_red_o;
opt_ok[o] = 1U; opt_deff[o] = deff_o;
if (o == (int)cur_opt[j]) cur_deff = deff_o;
if (deff_o < best_deff ||
(deff_o == best_deff && (n_red_o > best_nred ||
(n_red_o == best_nred && nq_o < best_nq)))) { best_deff = deff_o; best_nred = n_red_o; best_nq = nq_o; best_o = o; } }
dc_s64_ops += sh_mul_u64(20ULL, (uint64_t)(n_hp + 4)) << 5; }
int do_flip = (best_o != (int)cur_opt[j] && best_deff < cur_deff);
int win_o = do_flip ? best_o : (int)cur_opt[j];
int win_deff = do_flip ? best_deff : cur_deff;
if (win_deff < 9000) {
    last_win_deff = win_deff;
    if (safe_flip_out) {
        int wa = win_o >> 2, wr1 = (win_o >> 1) & 1, wr2 = win_o & 1;
        int o1 = (wa << 2) | ((wr1 ^ 1) << 1) | wr2;
        int o2 = (wa << 2) | (wr1 << 1) | (wr2 ^ 1);
        int o12 = (wa << 2) | ((wr1 ^ 1) << 1) | (wr2 ^ 1);
        uint8_t sf = 0U;
        if (opt_ok[o1] && opt_deff[o1] <= win_deff) sf |= 1U;
        if (opt_ok[o2] && opt_deff[o2] <= win_deff) sf |= 2U;
        if (opt_ok[o12] && opt_deff[o12] <= win_deff) sf |= 4U;
        safe_flip_out[pid_j] = sf;
        dc_s64_ops += 16ULL;
    }
}
if (do_flip) {
cur_opt[j] = (uint8_t)best_o; pass_flips++; g_stats.dc_flips++;
if (cur_deff < 9000) g_stats.dc_deff_gain += (uint64_t)(cur_deff - best_deff); }
ops_add(cat, dc_s64_ops + (dc_v256_xors << 3) + (dc_v256_xors << 1), dc_v256_xors << 1); dc_s64_ops = 0ULL;
dc_v256_xors = 0ULL; if (g_ops_limit_hit) break; }
if (pass_flips == 0 || g_ops_limit_hit) break; }
for (int j = 0; j < n_eq5; j++) best_opt[n_lt5 + j] = cur_opt[j];
if (dc_s64_ops || dc_v256_xors) ops_add(cat, dc_s64_ops + (dc_v256_xors << 3) + (dc_v256_xors << 1), dc_v256_xors << 1);
return last_win_deff;
}
static int phase2_scan_families(PureRng *rng, uint64_t max_fams, U128 ops_stop,
DfsTarget *tgt, ProbeSummary *probe_out) { Phase2HalfGapWS *hg = &g_ws.p2; int NB = hg->n_bfree;
int cat = probe_out ? OPCAT_P1 : OPCAT_FAM; int good_fams = 0, lin_bad_cnt = 0; if (!probe_out) { hg->r2q_cnt = 0;
hg->fam_z_cnt = 0; } else { probe_out->good_fams = 0; probe_out->best_delta_eff = 999;
probe_out->best_est_cost = ~0ULL; probe_out->second_est_cost = ~0ULL;
probe_out->best_n_orig = 0; probe_out->best_n_red = 0; probe_out->best_nq = 99; probe_out->best_eqs_pas = 99; }
typedef struct { uint8_t y, z, m1, m2; const uint64_t *r1_inc; const uint64_t *er2_inc; } QSpecLive;
uint64_t fam = 0ULL; while (fam < max_fams && (!tgt || !tgt->found) && !g_ops_limit_hit) {
if (!probe_out && ops_check_ge(cat, ops_stop)) break;
QSpecLive qspecs_base[MAX_QUADS]; uint8_t p_is_q1[MAX_NBFREE]; memset(p_is_q1, 0, sizeof(p_is_q1));
uint8_t p_eq5_tag[MAX_NBFREE]; memset(p_eq5_tag, 0xFF, sizeof(p_eq5_tag));
uint8_t win_safe_flip[MAX_PAS_ROWS]; memset(win_safe_flip, 0, sizeof(win_safe_flip));
int k_base = 0, pas_fail = 0; { int n_try_pas = probe_out ? 8 : g_cfg_n_try_pas; if (n_try_pas < 1) n_try_pas = 1;
int cur_dc_p = (!probe_out && g_cfg_dc_passes > 0) ? (g_in_micro_probe ? g_cfg_dc_in_micro : g_cfg_dc_passes) : 0;
int cur_dc_w = (cur_dc_p > 0 && !probe_out) ? g_cur_dc_best_w : 1;
if (cur_dc_w < 1) cur_dc_w = 1;
uint8_t win_perm[MAX_PAS_ROWS], win_opt[MAX_PAS_ROWS]; int win_deff = 9999, have_win = 0;
uint64_t pas_steps = 0ULL; uint64_t total_tries = 0ULL;
for (int widx = 0; widx < cur_dc_w && !g_ops_limit_hit; widx++) {
    int best_npp = 999, found_pas = 0; uint8_t best_perm[MAX_PAS_ROWS], best_opt[MAX_PAS_ROWS], best_radd[MAX_PAS_ROWS];
    for (int tp = 0; tp < n_try_pas; tp++) { total_tries++; memset(hg->phas, 0, (size_t)NB);
    uint8_t perm[MAX_PAS_ROWS], chosen_o[MAX_PAS_ROWS], cur_radd[MAX_PAS_ROWS]; int n_lt5 = 0, n_eq5 = 0;
    uint8_t p_lt5[MAX_PAS_ROWS], p_eq5[MAX_PAS_ROWS]; for (int i = 0; i < g_n_pas_hg; i++) {
    if (g_pas_hg_lm[i] != 31) p_lt5[n_lt5++] = (uint8_t)i;
    else p_eq5[n_eq5++] = (uint8_t)i; }
    for (int i = n_lt5 - 1; i > 0; i--) { int j = pure_rng_mod(rng, i + 1, cat); uint8_t t = p_lt5[i]; p_lt5[i] = p_lt5[j]; p_lt5[j] = t; }
    for (int i = n_eq5 - 1; i > 0; i--) { int j = pure_rng_mod(rng, i + 1, cat); uint8_t t = p_eq5[i]; p_eq5[i] = p_eq5[j]; p_eq5[j] = t; }
    for (int i = 0; i < n_lt5; i++) perm[i] = p_lt5[i];
    for (int i = 0; i < n_eq5; i++) perm[n_lt5 + i] = p_eq5[i];
    int cur_npp = 0, tfail = 0; for (int pi = 0; pi < g_n_pas_hg; pi++) { int pid = (int)perm[pi];
    int cands[32], best_add = 99; int nc = pas_eval_row_opts(hg, pid, cands, &best_add, &pas_steps);
    if (nc == 0) { tfail = 1; break; }
    cur_npp += best_add; if (cur_npp >= best_npp) { tfail = 1; break; }
    int o = cands[pure_rng_mod(rng, nc, cat)]; chosen_o[pi] = (uint8_t)o; cur_radd[pi] = (uint8_t)best_add;
    pas_insert_opt(hg, pid, &g_pas_uopts[g_pas_hg_lm[pid]][o], NULL, &pas_steps); } if (!tfail && cur_npp < best_npp) {
    best_npp = cur_npp;
    for (int i = 0; i < g_n_pas_hg; i++) { best_perm[i] = perm[i]; best_opt[i] = chosen_o[i]; best_radd[i] = cur_radd[i]; }
    found_pas = 1; } }
    if (!found_pas) continue;
    if (g_cfg_use_pas_dc && g_n_pas_hg > 1) { for (int dci = 0; dci < g_n_pas_hg; dci++) {
    if (best_radd[dci] == 0U) continue;
    memset(hg->phas, 0, (size_t)NB); for (int pj = 0; pj < g_n_pas_hg; pj++) { if (pj == dci) continue;
    int pid_j = (int)best_perm[pj];
    pas_insert_opt(hg, pid_j, &g_pas_uopts[g_pas_hg_lm[pid_j]][best_opt[pj]], NULL, &pas_steps); } int cur_other = 0;
    for (int c = 0; c < NB; c++) if (hg->phas[c]) cur_other++;
    int pid_i = (int)best_perm[dci]; int cands[32], add_i = 99;
    int nc = pas_eval_row_opts(hg, pid_i, cands, &add_i, &pas_steps); if (nc > 0 && cur_other + add_i < best_npp) {
    best_npp = cur_other + add_i; best_opt[dci] = (uint8_t)cands[pure_rng_mod(rng, nc, cat)];
    best_radd[dci] = (uint8_t)add_i; } } }
    int d_cand = 999; uint8_t sf_cand[MAX_PAS_ROWS]; memset(sf_cand, 0, sizeof(sf_cand));
    if (cur_dc_p > 0) {
#ifndef FREESTANDING_BUILD
        g_v5_dc_stage1_runs++;
#endif
        int p1 = (cur_dc_w > 1) ? 1 : cur_dc_p;
        d_cand = dc_solve_eq5(hg, best_perm, best_opt, p1, g_cfg_v5_safe_cosets ? sf_cand : NULL, cat);
    }
    if (!have_win || d_cand < win_deff) {
        have_win = 1; win_deff = d_cand;
        memcpy(win_perm, best_perm, (size_t)g_n_pas_hg);
        memcpy(win_opt, best_opt, (size_t)g_n_pas_hg);
        memcpy(win_safe_flip, sf_cand, MAX_PAS_ROWS);
        if (cur_dc_w > 1 && win_deff <= 2) {
#ifndef FREESTANDING_BUILD
            g_v5_dc_early_exit++;
#endif
            break;
        }
    }
}
if (!have_win) { pas_fail = 1;
} else {
    if (cur_dc_w > 1 && cur_dc_p > 1 && !g_ops_limit_hit) {
#ifndef FREESTANDING_BUILD
        g_v5_dc_stage2_runs++;
#endif
        (void)dc_solve_eq5(hg, win_perm, win_opt, cur_dc_p - 1, g_cfg_v5_safe_cosets ? win_safe_flip : NULL, cat);
    }
    memset(hg->phas, 0, (size_t)NB);
    for (int pi = 0; pi < g_n_pas_hg; pi++) { int pid = (int)win_perm[pi];
    uint8_t lm = g_pas_hg_lm[pid]; const PasFlatOpt *op = &g_pas_uopts[lm][win_opt[pi]];
    pas_insert_opt_tagged(hg, pid, op, p_is_q1, p_eq5_tag, &pas_steps); if (op->has_quad && k_base < MAX_QUADS) {
qspecs_base[k_base].y = g_pas_hg_y[pid]; qspecs_base[k_base].z = g_pas_hg_z[pid]; qspecs_base[k_base].m1 = op->m1;
qspecs_base[k_base].m2 = op->m2; qspecs_base[k_base].r1_inc = g_pas_r1_inc[pid][op->aout];
qspecs_base[k_base].er2_inc = g_pas_er2_inc[pid][op->aout]; k_base++;
} else if (!op->has_quad && !probe_out && g_cfg_use_early_r2) {
static const uint64_t Z_R1_INC[3] = {0ULL, 0ULL, 0ULL}; for (int x = 0; x < 5 && k_base < MAX_QUADS; x++) {
if ((lm >> x) & 1U) continue;
if ((g_pas_er2_inc[pid][x][0] | g_pas_er2_inc[pid][x][1]) == 0ULL) continue;
qspecs_base[k_base].y = g_pas_hg_y[pid]; qspecs_base[k_base].z = g_pas_hg_z[pid];
qspecs_base[k_base].m1 = (uint8_t)(1U << MOD5[x + 1]); qspecs_base[k_base].m2 = (uint8_t)(1U << MOD5[x + 2]);
qspecs_base[k_base].r1_inc = Z_R1_INC; qspecs_base[k_base].er2_inc = g_pas_er2_inc[pid][x]; k_base++; } } } }
ops_add(cat, (total_tries << 8) + ((pas_steps << 4) + (pas_steps << 3)), pas_steps << 1); } if (pas_fail) {
fam++; if (!probe_out) { g_stats.hg_fams++; g_stats.hg_fams_pas_fail++; }
continue; } for (int i = 0; i < hg->n_w2q && k_base < MAX_QUADS; i++) {
int has_r1 = ((hg->w2q[i].r1_inc[0] | hg->w2q[i].r1_inc[1] | hg->w2q[i].r1_inc[2]) != 0ULL);
int has_er2 = ((hg->w2q[i].er2_inc[0] | hg->w2q[i].er2_inc[1]) != 0ULL);
if (!has_r1 && (probe_out || !g_cfg_use_early_r2 || !has_er2)) continue;
qspecs_base[k_base].y = hg->w2q[i].y; qspecs_base[k_base].z = hg->w2q[i].z; qspecs_base[k_base].m1 = hg->w2q[i].m1;
qspecs_base[k_base].m2 = hg->w2q[i].m2; qspecs_base[k_base].r1_inc = hg->w2q[i].r1_inc;
qspecs_base[k_base].er2_inc = hg->w2q[i].er2_inc; k_base++; }
int ppivs[MAX_NBFREE], npp = 0, fcols[MAX_NBFREE], n_orig = 0;
for (int c = 0; c < NB; c++) { if (hg->phas[c]) ppivs[npp++] = c; else fcols[n_orig++] = c; }
if (n_orig >= MAX_NORIG || n_orig < 20) { fam++;
if (!probe_out) g_stats.hg_fams++;
ops_add(cat, 400ULL, 0ULL); continue; } uint64_t q1_mix[MAX_NBFREE]; int n_q1_piv = 0;
int8_t eq5_q1bit[MAX_PAS_ROWS][2]; memset(eq5_q1bit, -1, sizeof(eq5_q1bit));
for (int i = 0; i < npp; i++) {
if (p_is_q1[ppivs[i]] && n_q1_piv < 63) {
    uint8_t tg = p_eq5_tag[ppivs[i]];
    if (tg != 0xFF) eq5_q1bit[tg >> 1][tg & 1] = (int8_t)n_q1_piv;
    q1_mix[i] = 1ULL << (n_q1_piv++);
} else q1_mix[i] = 0ULL; }
uint64_t pb_xors = 0ULL; for (int i = 0; i < npp; i++) { int p = ppivs[i];
for (int j = i + 1; j < npp; j++) { int q = ppivs[j];
if (v320_get(&hg->scr.pas_sel.pbasis[q], p)) { v320_xor(&hg->scr.pas_sel.pbasis[q], &hg->scr.pas_sel.pbasis[p]);
hg->prhs[q] ^= hg->prhs[p]; q1_mix[j] ^= q1_mix[i]; pb_xors++; } } } uint64_t vu_xors = 0ULL;
for (int j = 0; j < n_orig; j++) { int fc = fcols[j];
hg->V_u[j] = hg->U_bfree[fc]; for (int i = 0; i < npp; i++) { if (v320_get(&hg->scr.pas_sel.pbasis[ppivs[i]], fc)) {
r537_xor(&hg->V_u[j], &hg->U_bfree[ppivs[i]]); vu_xors++; } } } uint8_t prhs0[MAX_NBFREE];
for (int i = 0; i < npp; i++) prhs0[i] = hg->prhs[ppivs[i]];
uint64_t npp_sq = sh_mul_u64((uint64_t)npp, (uint64_t)npp);
uint64_t nor_npp = sh_mul_u64((uint64_t)n_orig, (uint64_t)npp); ops_add(cat,
((uint64_t)NB << 3) + (npp_sq << 3) + (pb_xors << 3)
+ (nor_npp << 3) + (vu_xors << 4), (pb_xors << 1) + ((vu_xors << 2) + vu_xors));
Vec256 norig_mask = {{0ULL, 0ULL, 0ULL, 0ULL}}; Vec256 norig_p1_mask = {{0ULL, 0ULL, 0ULL, 0ULL}};
for (int j = 0; j < n_orig; j++) v256_set(&norig_mask, j);
norig_p1_mask = norig_mask; v256_set(&norig_p1_mask, n_orig);
int max_sub = (probe_out || g_cfg_pas_cosets <= 1 || n_q1_piv == 0) ? 1 : g_cfg_pas_cosets;
if (max_sub > 256) max_sub = 256;
uint64_t q1_mask = (n_q1_piv >= 64) ? ~0ULL : ((n_q1_piv > 0) ? ((1ULL << n_q1_piv) - 1ULL) : 0ULL);
uint64_t safe_gen[64]; int n_safe = 0;
if (!probe_out && g_cfg_v5_safe_cosets && max_sub > 1) {
    for (int pid = 0; pid < g_n_pas_hg && n_safe < 64; pid++) {
        uint8_t sf = win_safe_flip[pid];
        if (!sf) continue;
        int b0 = (int)eq5_q1bit[pid][0], b1 = (int)eq5_q1bit[pid][1];
        if ((sf & 1U) && b0 >= 0 && n_safe < 64) safe_gen[n_safe++] = 1ULL << b0;
        if ((sf & 2U) && b1 >= 0 && n_safe < 64) safe_gen[n_safe++] = 1ULL << b1;
        if ((sf & 4U) && !(sf & 1U) && !(sf & 2U) && b0 >= 0 && b1 >= 0 && n_safe < 64)
            safe_gen[n_safe++] = (1ULL << b0) | (1ULL << b1);
    }
#ifndef FREESTANDING_BUILD
    g_v5_safe_gen_sum += (uint64_t)n_safe; g_v5_safe_gen_cnt++;
#endif
    for (int i = n_safe - 1; i > 0; i--) {
        int j = pure_rng_mod(rng, i + 1, cat);
        uint64_t t = safe_gen[i]; safe_gen[i] = safe_gen[j]; safe_gen[j] = t;
    }
}
uint64_t coset_list[256]; int n_coset_list = 0;
coset_list[n_coset_list++] = 0ULL;
if (!probe_out && g_cfg_v5_safe_cosets && n_safe > 0 && max_sub > 1) {
    for (int i = 0; i < n_safe && n_coset_list < max_sub; i++) coset_list[n_coset_list++] = safe_gen[i];
    for (int i = 0; i < n_safe && n_coset_list < max_sub; i++)
        for (int j = i + 1; j < n_safe && n_coset_list < max_sub; j++)
            coset_list[n_coset_list++] = safe_gen[i] ^ safe_gen[j];
    for (int i = 0; i < n_safe && n_coset_list < max_sub; i++)
        for (int j = i + 1; j < n_safe && n_coset_list < max_sub; j++)
            for (int k = j + 1; k < n_safe && n_coset_list < max_sub; k++)
                coset_list[n_coset_list++] = safe_gen[i] ^ safe_gen[j] ^ safe_gen[k];
    ops_add(cat, ((uint64_t)n_safe << 4) + ((uint64_t)n_coset_list << 3), 0ULL);
}
uint64_t seen_q1m[256]; int n_seen_q1m = 0; int sub0_gap = 99; int sub_lin_bad = 0;
for (int sub = 0; sub < max_sub && fam < max_fams && (!tgt || !tgt->found) && !g_ops_limit_hit; sub++) {
if (!probe_out && ops_check_ge(cat, ops_stop)) break;
uint64_t rmask = 0ULL;
if (sub < n_coset_list) {
    rmask = coset_list[sub];
    seen_q1m[n_seen_q1m++] = rmask & q1_mask;
} else {
    int dup_try = 0, got_uniq = 0;
    while (dup_try < 16) { rmask = pure_rng_next(rng, cat);
    uint64_t eff_m = rmask & q1_mask; int is_dup = 0; for (int sr = 0; sr < n_seen_q1m; sr++) {
    if (seen_q1m[sr] == eff_m) { is_dup = 1; break; } }
    if (!is_dup) { seen_q1m[n_seen_q1m++] = eff_m; got_uniq = 1; break; }
    dup_try++; ops_add(cat, 16ULL + ((uint64_t)n_seen_q1m << 3), 0ULL); } if (!got_uniq) continue;
}
fam++; if (!probe_out) g_stats.hg_fams++;
if (tgt) { tgt->fam_hits = 0ULL; tgt->fam_leaves = 0ULL; }
Row537 u0 = hg->u_base0; uint64_t u0_xors = 0ULL; for (int i = 0; i < npp; i++) {
int bit_i = (int)prhs0[i] ^ pure_parity64(q1_mix[i] & rmask); if (bit_i) { r537_xor(&u0, &hg->U_bfree[ppivs[i]]);
u0_xors++; } } ops_add(cat, ((uint64_t)npp << 3) + (u0_xors << 4), (u0_xors << 2) + u0_xors);
Vec256 *st_lo = hg->scr.bs.st_bs; Vec256 *C_bs = hg->scr.bs.C_bs;
load_rows_to_st_lo_bs(st_lo, hg->V_u, n_orig, &u0, 1, cat); keccak_L_lo_bs256(st_lo, g_cur_r0.dA0, C_bs, cat);
QSpecLive qspecs[MAX_QUADS]; Vec256 l1_t[MAX_QUADS], l2_t[MAX_QUADS]; Vec256 *q_vec_all = &C_bs[256];
uint8_t l1_c[MAX_QUADS], l2_c[MAX_QUADS]; int k_quad = 0; for (int qi = 0; qi < k_base; qi++) {
int rb = (int)MUL5[qspecs_base[qi].y], z = (int)qspecs_base[qi].z;
int m1 = (int)qspecs_base[qi].m1, m2 = (int)qspecs_base[qi].m2;
Vec256 v1 = {{0ULL,0ULL,0ULL,0ULL}}, v2 = {{0ULL,0ULL,0ULL,0ULL}}; for (int x = 0; x < 5; x++) {
int idx = ((rb + x) << 5) + z; if ((m1 >> x) & 1) v256_xor(&v1, &st_lo[idx]);
if ((m2 >> x) & 1) v256_xor(&v2, &st_lo[idx]); }
int c1 = v256_get(&v1, n_orig); int c2 = v256_get(&v2, n_orig); Vec256 v1_t, v2_t, qva;
uint64_t cm1 = c1 ? ~0ULL : 0ULL, cm2 = c2 ? ~0ULL : 0ULL; for (int w = 0; w < 4; w++) {
v1_t.w[w] = (v1.w[w] ^ cm1) & norig_mask.w[w]; v2_t.w[w] = (v2.w[w] ^ cm2) & norig_mask.w[w];
qva.w[w] = (v1.w[w] & v2.w[w]) & norig_p1_mask.w[w]; }
int z1 = ((v1_t.w[0] | v1_t.w[1] | v1_t.w[2] | v1_t.w[3]) == 0ULL);
int z2 = ((v2_t.w[0] | v2_t.w[1] | v2_t.w[2] | v2_t.w[3]) == 0ULL);
int eq12 = (v1_t.w[0] == v2_t.w[0] && v1_t.w[1] == v2_t.w[1]
&& v1_t.w[2] == v2_t.w[2] && v1_t.w[3] == v2_t.w[3]); if (g_cfg_use_p4_flats && (z1 || z2 || eq12)) continue;
qspecs[k_quad] = qspecs_base[qi]; l1_c[k_quad] = (uint8_t)c1; l2_c[k_quad] = (uint8_t)c2;
l1_t[k_quad] = v1_t; l2_t[k_quad] = v2_t; q_vec_all[k_quad] = qva; k_quad++; }
ops_add(cat, (uint64_t)k_base << 6, (uint64_t)k_base << 4); keccak_chi_iota_lo_bs256(st_lo, 0, cat);
keccak_L_lo_bs256(st_lo, g_dA1, C_bs, cat); int n_eq_tot = g_n_r1_eqs + g_n_polar0; Vec256 *raw_arr = &C_bs[0];
QMask128 *nm_arr = (QMask128 *)(void *)&C_bs[160];
uint64_t r1_lin_xors = 0ULL, r1_q_xors = 0ULL, r1_elim_nm = 0ULL, r1_elim_pl = 0ULL;
for (int e = 0; e < n_eq_tot; e++) { v256_zero(&raw_arr[e]);
nm_arr[e] = qm_zero(); if (e < g_n_r1_eqs) { int rb_row = (int)MUL5[g_r1_eqs[e].y];
int ez = (int)g_r1_eqs[e].z; uint8_t em = g_r1_eqs[e].m; for (int x = 0; x < 5; x++) { if ((em >> x) & 1U) {
v256_xor(&raw_arr[e], &st_lo[((rb_row + x) << 5) + ez]); r1_lin_xors++; } } } else { int pidx = e - g_n_r1_eqs;
for (int l = 0; l < 25; l++) { uint32_t lm8 = g_polar0_mask[pidx][l];
while (lm8) { int bz = pure_lsb64((uint64_t)lm8); lm8 &= lm8 - 1U;
v256_xor(&raw_arr[e], &st_lo[(l << 5) + bz]); r1_lin_xors++; } } } } for (int qi = 0; qi < k_quad; qi++) {
const uint64_t *inc = qspecs[qi].r1_inc; for (int w = 0; w < 3; w++) { uint64_t m_inc = inc[w];
int base_e = w << 6; while (m_inc) { int b = pure_lsb64(m_inc); m_inc &= m_inc - 1ULL;
int e = base_e + b; if (e < n_eq_tot) { qm_set(&nm_arr[e], qi);
v256_xor(&raw_arr[e], &q_vec_all[qi]); r1_q_xors++; } } } } uint8_t n_has[MAX_QUADS]; memset(n_has, 0, sizeof(n_has));
QMask128 n_nm[MAX_QUADS]; Vec256 n_mm[MAX_QUADS]; uint8_t n_rb[MAX_QUADS];
uint8_t pl_has[MAX_NORIG]; memset(pl_has, 0, sizeof(pl_has)); uint8_t pl_rhs[MAX_NORIG]; int lin_bad = 0;
for (int e = 0; e < n_eq_tot; e++) {
uint8_t eq_rhs = (e < g_n_r1_eqs) ? g_r1_eqs[e].rhs : g_polar0_rhs[e - g_n_r1_eqs];
int base_bit = v256_get(&raw_arr[e], n_orig); uint8_t rb = (uint8_t)(eq_rhs ^ (uint8_t)base_bit);
uint64_t bm = base_bit ? ~0ULL : 0ULL; Vec256 mm;
for (int w = 0; w < 4; w++) mm.w[w] = (raw_arr[e].w[w] ^ bm) & norig_mask.w[w];
QMask128 nm = nm_arr[e]; while (!qm_is_zero(nm)) { int msb = qm_msb(nm); r1_elim_nm++;
if (n_has[msb]) { nm = qm_xor(nm, n_nm[msb]); v256_xor(&mm, &n_mm[msb]); rb ^= n_rb[msb]; }
else { n_has[msb] = 1; n_nm[msb] = nm; n_mm[msb] = mm; n_rb[msb] = rb; break; } }
if (qm_is_zero(nm)) { while (1) { int msb = v256_msb240(&mm); r1_elim_pl++;
if (msb < 0) { if (rb) lin_bad = 1; break; }
if (pl_has[msb]) { v256_xor(&mm, &hg->pl_row[msb]); rb ^= pl_rhs[msb]; }
else { pl_has[msb] = 1; hg->pl_row[msb] = mm; pl_rhs[msb] = rb; break; } } } }
uint64_t neq_u = (uint64_t)n_eq_tot; uint64_t kq_u = (uint64_t)k_quad;
uint64_t w_r1 = ((neq_u << 2) + neq_u)
+ ((r1_lin_xors + r1_q_xors + r1_elim_nm + r1_elim_pl) << 1)
+ (r1_lin_xors + r1_q_xors + r1_elim_nm + r1_elim_pl);
uint64_t s_r1 = (neq_u << 5) + ((kq_u << 4) + (kq_u << 3))
+ (r1_lin_xors << 3) + (r1_q_xors << 4)
+ ((r1_elim_nm + r1_elim_pl) << 3) + ((r1_elim_nm + r1_elim_pl) << 2); ops_add(cat, s_r1 + w_r1, w_r1); if (lin_bad) {
if (!probe_out) g_stats.hg_fams_lin_bad++;
lin_bad_cnt++; if (good_fams == 0 && lin_bad_cnt >= (probe_out ? 4 : 16)) {
if (!probe_out) flush_r2_keccak_bs256(tgt);
return 0; }
sub_lin_bad++;
if (!g_cfg_v5_safe_cosets || probe_out) { if (sub == 0) break; }
else if (sub_lin_bad >= 16) {
#ifndef FREESTANDING_BUILD
    g_v5_sub_lin_bad_breaks++;
#endif
    break;
}
continue; } good_fams++; int qp[64], nq = 0; for (int c = 0; c < k_quad && nq < 64; c++) if (n_has[c]) qp[nq++] = c;
int lp[MAX_NORIG], nlp = 0, free_t[MAX_NRED], n_red = 0; for (int c = 0; c < n_orig; c++) {
if (pl_has[c]) lp[nlp++] = c;
else if (n_red < g_cfg_nred_cap) free_t[n_red++] = c; }
int real_n_red = n_orig - nlp; if (probe_out) { int deff = (nq << 1) - n_red;
int lb_est = (g_cfg_leaf_bits >= 8 && g_cfg_leaf_bits <= 12) ? g_cfg_leaf_bits : 10;
int m_est = (n_red > lb_est) ? ((n_red - lb_est) >> 1) : 0; if (m_est < 0) m_est = 0;
if (m_est > 20) m_est = 20;
int fv_rem = n_red - (m_est << 1); int out_sh = (fv_rem > 8) ? (fv_rem - 8) : 0; if (out_sh > 4) out_sh = 4;
int nrem_est = (nq > m_est) ? (nq - m_est) : 1; uint64_t leaf_c = (2800ULL + ((uint64_t)nrem_est << 9)) << out_sh;
uint64_t fam_c = 175000ULL + (leaf_c << m_est); int surp = n_red - nq; uint64_t est_c; if (surp >= 0) {
int sh = (surp > 30) ? 30 : surp; est_c = (fam_c << 16) >> sh; } else { int sh = ((-surp) > 20) ? 20 : (-surp);
est_c = (fam_c << 16) << sh; } probe_out->good_fams++; if (est_c < probe_out->best_est_cost ||
(est_c == probe_out->best_est_cost && n_orig > probe_out->best_n_orig)) {
probe_out->second_est_cost = probe_out->best_est_cost; probe_out->best_est_cost = est_c;
probe_out->best_delta_eff = deff; probe_out->best_n_orig = n_orig; probe_out->best_n_red = n_red;
probe_out->best_nq = nq; probe_out->best_eqs_pas = npp; } else if (est_c < probe_out->second_est_cost) {
probe_out->second_est_cost = est_c; }
if (fam == 4ULL && (probe_out->good_fams == 0 || probe_out->best_delta_eff >= 32)) return 0;
continue; } { int cur_gap = (nq << 1) - n_red; int lim_gap = g_cfg_max_gap_filter;
if (lim_gap < 90 && fam >= 64ULL && tgt && tgt->local_hits == 0ULL) lim_gap += 4;
if (lim_gap < 90 && fam >= 256ULL && tgt && tgt->local_hits == 0ULL) lim_gap += 4;
if (sub == 0) sub0_gap = cur_gap;
else if (g_cfg_dc_passes > 0 && cur_gap > sub0_gap + 2) { g_stats.hg_fams_gap_skip++;
continue; } if (g_cfg_use_p4_flats && lim_gap < 90 && cur_gap > lim_gap) { g_stats.hg_fams_gap_skip++;
if (sub == 0 && (!g_cfg_v5_safe_cosets || cur_gap > lim_gap + 2)) break;
continue; } } if (real_n_red > MAX_NRED) continue;
uint64_t bs_xors = 0ULL; for (int i = 0; i < nq; i++) { int p = qp[i];
for (int j = i + 1; j < nq; j++) { int q = qp[j];
if (qm_get(n_nm[q], p)) { n_nm[q] = qm_xor(n_nm[q], n_nm[p]);
v256_xor(&n_mm[q], &n_mm[p]); n_rb[q] ^= n_rb[p]; bs_xors++; } } } uint64_t pl_xors = 0ULL;
for (int i = 0; i < nlp; i++) { int p = lp[i];
for (int j = i + 1; j < nlp; j++) { int q = lp[j];
if (v256_get(&hg->pl_row[q], p)) { v256_xor(&hg->pl_row[q], &hg->pl_row[p]);
pl_rhs[q] ^= pl_rhs[p]; pl_xors++; } } } Vec256 t0; v256_zero(&t0);
for (int i = 0; i < nlp; i++) if (pl_rhs[lp[i]]) v256_set(&t0, lp[i]);
Vec256 V_t[MAX_NRED]; for (int r = 0; r < n_red; r++) { int fc = free_t[r];
v256_zero(&V_t[r]); v256_set(&V_t[r], fc);
for (int i = 0; i < nlp; i++) if (v256_get(&hg->pl_row[lp[i]], fc)) v256_set(&V_t[r], lp[i]); }
#ifndef FREESTANDING_BUILD
if (g_cfg_verify_oracle) memset(g_oracle_seen_used, 0, sizeof(g_oracle_seen_used));
#endif
hg->u_z0 = u0; uint64_t uz_xors = 0ULL;
for (int j = 0; j < n_orig; j++) if (v256_get(&t0, j)) { r537_xor(&hg->u_z0, &hg->V_u[j]); uz_xors++; }
for (int r = 0; r < n_red; r++) { r537_zero(&hg->U_z[r]);
for (int j = 0; j < n_orig; j++) if (v256_get(&V_t[r], j)) { r537_xor(&hg->U_z[r], &hg->V_u[j]); uz_xors++; } }
QMask128 live_qm = qm_zero(); for (int i = 0; i < nq; i++) { int p = qp[i];
live_qm.lo |= n_nm[p].lo; live_qm.hi |= n_nm[p].hi; hg->eq_qmask_orig[i] = n_nm[p]; hg->eq_qmask[i] = n_nm[p];
hg->eq_lc[i] = (uint8_t)((int)n_rb[p] ^ v256_dot240(&n_mm[p], &t0)); uint64_t lm = 0ULL;
for (int r = 0; r < n_red; r++) if (v256_dot240(&n_mm[p], &V_t[r])) lm |= 1ULL << r;
hg->eq_lm[i] = lm; } hg->fam_z_cnt = 0; hg->er2_valid = 0; if (!probe_out && g_cfg_use_early_r2 && g_n_er2_eqs > 0) {
int n_er2f = g_n_er2_eqs + g_n_er2_af; uint64_t er2_xors = 0ULL; for (int fi = 0; fi < n_er2f; fi++) {
Vec256 rf = {{0ULL,0ULL,0ULL,0ULL}}; QMask128 fqm = qm_zero(); if (fi < g_n_er2_eqs) { for (int l = 0; l < 25; l++) {
uint32_t lm8 = g_er2_lin_b1[fi][l]; while (lm8) { int bz = pure_lsb64((uint64_t)lm8); lm8 &= lm8 - 1U;
v256_xor(&rf, &st_lo[(l << 5) + bz]); er2_xors++; } } } else { int af = fi - g_n_er2_eqs;
int ar = (int)MUL5[g_er2_af_y[af]], az = (int)g_er2_af_z[af]; uint8_t am = g_er2_af_m[af];
for (int ax = 0; ax < 5; ax++) { if ((am >> ax) & 1U) { v256_xor(&rf, &st_lo[((ar + ax) << 5) + az]);
er2_xors++; } } } int widx = fi >> 6; uint64_t fbit = 1ULL << (fi & 63); for (int qi = 0; qi < k_quad; qi++) {
if (qspecs[qi].er2_inc[widx] & fbit) { qm_set(&fqm, qi);
v256_xor(&rf, &q_vec_all[qi]); er2_xors++; } } int bb = v256_get(&rf, n_orig); uint64_t bm = bb ? ~0ULL : 0ULL;
Vec256 mm; for (int w = 0; w < 4; w++) mm.w[w] = (rf.w[w] ^ bm) & norig_mask.w[w];
hg->er2_qm[fi] = fqm; live_qm.lo |= fqm.lo; live_qm.hi |= fqm.hi;
hg->er2_lc[fi] = (uint8_t)((int)bb ^ v256_dot240(&mm, &t0)); uint64_t lmz = 0ULL;
for (int r = 0; r < n_red; r++) if (v256_dot240(&mm, &V_t[r])) lmz |= 1ULL << r;
hg->er2_lm[fi] = lmz; } uint64_t er2_dots = sh_mul_u64((uint64_t)n_er2f, (uint64_t)(n_red + 1));
ops_add(cat, (er2_xors << 3) + (er2_dots << 3), er2_xors << 1); hg->er2_valid = 1; } int n_live_q = 0;
for (int qi = 0; qi < k_quad; qi++) { if (!qm_get(live_qm, qi)) { hg->qz1c[qi] = 0U; hg->qz2c[qi] = 0U;
hg->qz1m[qi] = 0ULL; hg->qz2m[qi] = 0ULL; continue; } n_live_q++;
hg->qz1c[qi] = (uint8_t)((int)l1_c[qi] ^ v256_dot240(&l1_t[qi], &t0));
hg->qz2c[qi] = (uint8_t)((int)l2_c[qi] ^ v256_dot240(&l2_t[qi], &t0)); uint64_t m1 = 0ULL, m2 = 0ULL;
for (int r = 0; r < n_red; r++) { if (v256_dot240(&l1_t[qi], &V_t[r])) m1 |= 1ULL << r;
if (v256_dot240(&l2_t[qi], &V_t[r])) m2 |= 1ULL << r; }
hg->qz1m[qi] = m1; hg->qz2m[qi] = m2; } hg->k_quad = k_quad; hg->nq = nq; hg->n_red = n_red;
uint64_t dot_cnt = sh_mul_u64((uint64_t)((n_live_q << 1) + nq), (uint64_t)(n_red + 1));
uint64_t nq_sq = sh_mul_u64((uint64_t)nq, (uint64_t)nq); uint64_t nlp_sq = sh_mul_u64((uint64_t)nlp, (uint64_t)nlp);
uint64_t nr_nl = sh_mul_u64((uint64_t)(n_red + 1), (uint64_t)(nlp + n_orig)); ops_add(cat,
(nq_sq << 2) + (bs_xors << 3)
+ (nlp_sq << 2) + (pl_xors << 3)
+ (nr_nl << 3)
+ (uz_xors << 4) + ((dot_cnt << 3) + (dot_cnt << 2)), ((bs_xors + pl_xors) << 1) + ((uz_xors << 2) + uz_xors));
if (g_cfg_use_deg2_null && nq > 0 && n_red > 0) { if (!run_deg2_null_and_hc(hg, &n_red, &nq, k_quad, cat)) {
if (!probe_out) g_stats.hg_fams_lin_bad++;
lin_bad_cnt++; if (good_fams == 0 && lin_bad_cnt >= (probe_out ? 4 : 16)) {
if (!probe_out) flush_r2_keccak_bs256(tgt);
return 0; } continue; } } if (nq == 0 && n_red > 0) { int efv = (n_red > 12) ? 12 : n_red;
uint64_t n_pts = 1ULL << efv; for (uint64_t z = 0ULL; z < n_pts && !tgt->found && !g_ops_limit_hit; z++) {
check_live_witness(z, tgt); } if (tgt && tgt->found == 2) tgt->found = 0;
if (!probe_out && tgt && !g_ops_limit_hit && !tgt->found && hg->fam_z_cnt > 0) flush_fam_early_r2_bs256(tgt);
if (tgt && tgt->found) return 1;
continue; } if (n_red <= 10) { int n_in = (n_red < 8) ? n_red : 8;
int n_out = n_red - n_in; Vec256 init_alive = {{0ULL, 0ULL, 0ULL, 0ULL}};
if (n_in <= 6) init_alive.w[0] = (n_in == 6) ? ~0ULL : ((1ULL << (1 << n_in)) - 1ULL);
else if (n_in == 7) { init_alive.w[0] = ~0ULL; init_alive.w[1] = ~0ULL; }
else { init_alive.w[0] = init_alive.w[1] = init_alive.w[2] = init_alive.w[3] = ~0ULL; }
int n_outer = 1 << n_out; uint64_t in_m = (1ULL << n_in) - 1ULL;
for (int outer = 0; outer < n_outer && !tgt->found && !g_ops_limit_hit; outer++) { g_stats.hg_leaves++;
uint64_t z_base = ((uint64_t)outer) << n_in; Vec256 alive = init_alive; uint64_t eq_c = 0ULL, q_c = 0ULL;
for (int i = 0; i < nq; i++) { if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
eq_c++; int cr = (int)hg->eq_lc[i] ^ pure_parity64(hg->eq_lm[i] & z_base);
Vec256 acc = eval_lin256((uint32_t)(hg->eq_lm[i] & in_m), cr); QMask128 qm = hg->eq_qmask[i];
while (!qm_is_zero(qm)) { q_c++;
int qi = qm_pop_lsb(&qm); int c1 = (int)hg->qz1c[qi] ^ pure_parity64(hg->qz1m[qi] & z_base);
int c2 = (int)hg->qz2c[qi] ^ pure_parity64(hg->qz2m[qi] & z_base);
Vec256 t1 = eval_lin256((uint32_t)(hg->qz1m[qi] & in_m), c1);
Vec256 t2 = eval_lin256((uint32_t)(hg->qz2m[qi] & in_m), c2);
for (int w = 0; w < 4; w++) acc.w[w] ^= (t1.w[w] & t2.w[w]); }
for (int w = 0; w < 4; w++) alive.w[w] &= ~acc.w[w]; }
ops_add(OPCAT_LEAF, (eq_c << 5) + (q_c << 6), (eq_c << 2) + ((q_c << 2) + q_c)); for (int w = 0; w < 4; w++) {
uint64_t al = alive.w[w]; while (al) { int bit = pure_lsb64(al); al &= al - 1ULL;
uint64_t z = z_base | (uint64_t)((w << 6) | bit); check_live_witness(z, tgt);
if (tgt->found || g_ops_limit_hit) break; }
if (tgt->found || g_ops_limit_hit) break; } }
if (tgt && tgt->found == 2) tgt->found = 0;
if (!probe_out && tgt && !g_ops_limit_hit && !tgt->found && hg->fam_z_cnt > 0) flush_fam_early_r2_bs256(tgt);
if (tgt && tgt->found) return 1;
continue; } int m_target = (n_red > g_cfg_leaf_bits) ? ((n_red - g_cfg_leaf_bits) >> 1) : 0;
if (m_target > 22) m_target = 22;
uint8_t q_freq[MAX_QUADS]; memset(q_freq, 0, sizeof(q_freq)); for (int i = 0; i < nq; i++) {
QMask128 tq = hg->eq_qmask_orig[i]; while (!qm_is_zero(tq)) { int qi = qm_pop_lsb(&tq);
q_freq[qi]++; } } int m = 0, best_lin_eqs = 0, best_sc = -999999; uint8_t best_qi_at[24];
uint8_t best_qdir[MAX_QUADS]; memset(best_qdir, 0, sizeof(best_qdir)); uint64_t peel_ops = 0ULL;
int n_dirs = g_cfg_use_pg12 ? 3 : 2; int m_max = 22; if (m_max > n_red - 1) m_max = n_red - 1;
(void)m_target; for (int pt = 0; pt < 2; pt++) { int eq_ord[64];
for (int i = 0; i < nq; i++) eq_ord[i] = i;
if (pt == 0) { peel_ops += ((uint64_t)nq << 2);
for (int i = nq - 1; i > 0; i--) { int j = pure_rng_mod(rng, i + 1, cat);
int t = eq_ord[i]; eq_ord[i] = eq_ord[j]; eq_ord[j] = t; } } else { uint8_t eq_sc[64];
peel_ops += ((uint64_t)nq << 3); for (int i = 0; i < nq; i++) { uint8_t mx = 0;
QMask128 tq = hg->eq_qmask_orig[i]; while (!qm_is_zero(tq)) { int qi = qm_pop_lsb(&tq);
if (q_freq[qi] > mx) mx = q_freq[qi];
peel_ops += 8ULL; } eq_sc[i] = mx; } for (int i = 1; i < nq; i++) { int key = eq_ord[i], p = i - 1;
uint8_t ks = eq_sc[key]; while (p >= 0 && eq_sc[eq_ord[p]] < ks) { eq_ord[p + 1] = eq_ord[p]; p--; peel_ops += 6ULL; }
eq_ord[p + 1] = key; } } int cm = 0, n_sp_col = 0; uint8_t q_used[MAX_QUADS]; memset(q_used, 0, sizeof(q_used));
uint8_t c_qdir[MAX_QUADS]; memset(c_qdir, 0, sizeof(c_qdir));
uint64_t z1_basis[64]; memset(z1_basis, 0, sizeof(z1_basis)); QMask128 eq_cur[64]; uint8_t c_qi_at[24];
for (int i = 0; i < nq; i++) eq_cur[i] = hg->eq_qmask_orig[i];
peel_ops += 64ULL + ((uint64_t)nq << 2) + ((uint64_t)k_quad << 2);
for (int qj = 0; qj < k_quad; qj++) if (q_freq[qj] == 0) q_used[qj] = 1;
if (g_cfg_use_pg12) { peel_ops += ((uint64_t)k_quad << 3);
QMask128 zclear = qm_zero(); for (int qj = 0; qj < k_quad; qj++) { if (q_used[qj]) continue;
uint64_t dm0 = hg->qz1m[qj], dm1 = hg->qz2m[qj], dm2 = dm0 ^ dm1;
int d_zero = (dm0 == 0ULL) ? 0 : ((dm1 == 0ULL) ? 1 : ((dm2 == 0ULL) ? 2 : -1)); if (d_zero >= 0 && n_sp_col < 60) {
q_used[qj] = 1; c_qdir[qj] = (uint8_t)d_zero; n_sp_col++; qm_set(&zclear, qj); } } if (!qm_is_zero(zclear)) {
peel_ops += ((uint64_t)nq << 2); for (int jj = 0; jj < nq; jj++) eq_cur[jj] = qm_andnot(eq_cur[jj], zclear); } }
while (cm < m_max) { int cur_lin_eqs = 0;
peel_ops += ((uint64_t)nq << 2); for (int i = 0; i < nq; i++) if (qm_is_zero(eq_cur[i])) cur_lin_eqs++;
if (cm >= 2) { int p_ny = (n_red - cm > 30) ? 30 : (n_red - cm);
if (p_ny + cm + 1 > 63) p_ny = 62 - cm;
int p_efv = p_ny - cur_lin_eqs; if (p_efv > 12) p_efv = 12;
if (p_efv < 0) p_efv = 0;
int p_nrem = nq - cur_lin_eqs; int p_sc = ((p_efv - p_nrem) << 10) - (p_nrem << 5) - (cm << 4); if (p_sc > best_sc) {
best_sc = p_sc; m = cm; best_lin_eqs = cur_lin_eqs; memcpy(best_qi_at, c_qi_at, sizeof(best_qi_at));
memcpy(best_qdir, c_qdir, sizeof(best_qdir)); } } if (cur_lin_eqs == nq) break;
int picked_qi = -1, picked_d = -1; for (int ii = 0; ii < nq; ii++) { peel_ops += 6ULL;
int i = eq_ord[ii]; if (!qm_is_single(eq_cur[i])) continue;
int qi = qm_lsb(eq_cur[i]); if (q_used[qi]) continue;
uint64_t dms[3] = { hg->qz1m[qi], hg->qz2m[qi], hg->qz1m[qi] ^ hg->qz2m[qi] }; int best_d = -1, best_hits = -1;
for (int d = 0; d < n_dirs; d++) { if (!echelon64_try(z1_basis, dms[d], 0, &peel_ops)) continue;
if (!g_cfg_use_pg12) { best_d = d; break; }
int hits = 0; for (int qj = 0; qj < k_quad; qj++) { peel_ops += 10ULL;
if (qj == qi || q_used[qj]) continue;
uint64_t m1j = hg->qz1m[qj], m2j = hg->qz2m[qj];
if (m1j == dms[d] || m2j == dms[d] || (m1j ^ m2j) == dms[d]) hits += (int)q_freq[qj]; }
if (hits > best_hits) { best_hits = hits; best_d = d; } }
if (best_d >= 0) { picked_qi = qi; picked_d = best_d; break; } }
if (picked_qi < 0 && g_cfg_use_peel_np) { if (cm >= 2 && (n_red - cm) <= 30 && (n_red - cm - cur_lin_eqs) <= 8) break;
uint16_t w_mvc[MAX_QUADS]; memset(w_mvc, 0, sizeof(w_mvc)); peel_ops += 32ULL + ((uint64_t)nq << 4);
for (int i = 0; i < nq; i++) { int pc = qm_popcnt(eq_cur[i]);
if (pc <= 0) continue;
uint16_t weq = (pc == 2) ? 16U : ((pc == 3) ? 8U : ((pc == 4) ? 4U : 2U)); QMask128 tq = eq_cur[i];
while (!qm_is_zero(tq)) { w_mvc[qm_pop_lsb(&tq)] += weq;
peel_ops += 4ULL; } } int best_sc_u = 0; for (int qi = 0; qi < k_quad; qi++) { peel_ops += 6ULL;
if (q_used[qi] || w_mvc[qi] == 0U) continue;
uint64_t dms[3] = { hg->qz1m[qi], hg->qz2m[qi], hg->qz1m[qi] ^ hg->qz2m[qi] }; for (int d = 0; d < n_dirs; d++) {
if (!echelon64_try(z1_basis, dms[d], 0, &peel_ops)) continue;
int sc_u = (int)w_mvc[qi]; if (g_cfg_use_pg12) { for (int qj = 0; qj < k_quad; qj++) { peel_ops += 10ULL;
if (qj == qi || q_used[qj] || w_mvc[qj] == 0U) continue;
uint64_t m1j = hg->qz1m[qj], m2j = hg->qz2m[qj];
if (m1j == dms[d] || m2j == dms[d] || (m1j ^ m2j) == dms[d]) sc_u += (int)w_mvc[qj] + 6; } }
if (pt == 0) sc_u += (int)(pure_rng_next(rng, cat) & 3ULL);
if (sc_u > best_sc_u) { best_sc_u = sc_u; picked_qi = qi; picked_d = d; } } }
if (picked_qi < 0) break; }
uint64_t bdm = (picked_d == 0) ? hg->qz1m[picked_qi]
: ((picked_d == 1) ? hg->qz2m[picked_qi] : (hg->qz1m[picked_qi] ^ hg->qz2m[picked_qi]));
echelon64_try(z1_basis, bdm, 1, &peel_ops); c_qdir[picked_qi] = (uint8_t)picked_d; c_qi_at[cm] = (uint8_t)picked_qi;
q_used[picked_qi] = 1; cm++; QMask128 qbit = qm_zero(); qm_set(&qbit, picked_qi); if (g_cfg_use_pg12) {
for (int qj = 0; qj < k_quad && n_sp_col < 60; qj++) { peel_ops += 6ULL;
if (q_used[qj]) continue;
uint64_t jm[3] = { hg->qz1m[qj], hg->qz2m[qj], hg->qz1m[qj] ^ hg->qz2m[qj] }; for (int d = 0; d < 3; d++) {
if (!echelon64_try(z1_basis, jm[d], 0, &peel_ops)) { q_used[qj] = 1; c_qdir[qj] = (uint8_t)d; n_sp_col++;
qm_set(&qbit, qj); break; } } } } peel_ops += ((uint64_t)nq << 2);
for (int jj = 0; jj < nq; jj++) eq_cur[jj] = qm_andnot(eq_cur[jj], qbit); }
if (cm >= 1) { int c_nrem = 0, c_lin_eqs = 0;
peel_ops += ((uint64_t)nq << 3); for (int i = 0; i < nq; i++) { if (qm_is_zero(eq_cur[i])) c_lin_eqs++;
else c_nrem++; }
int c_ny = (n_red - cm > 30) ? 30 : (n_red - cm); if (c_ny + cm + 1 > 63) c_ny = 62 - cm;
int c_efv = c_ny - c_lin_eqs; if (c_efv > 12) c_efv = 12;
if (c_efv < 0) c_efv = 0;
int c_sc = ((c_efv - c_nrem) << 10) - (c_nrem << 5) - (cm << 4); if (c_sc > best_sc) { best_sc = c_sc;
m = cm; best_lin_eqs = c_lin_eqs; memcpy(best_qi_at, c_qi_at, sizeof(best_qi_at));
memcpy(best_qdir, c_qdir, sizeof(best_qdir)); } } } for (int a = 0; a < m; a++) hg->chosen_qi_at[a] = best_qi_at[a];
for (int qi = 0; qi < k_quad; qi++) { if (best_qdir[qi] == 1) {
uint64_t tm = hg->qz1m[qi]; hg->qz1m[qi] = hg->qz2m[qi]; hg->qz2m[qi] = tm;
uint8_t tc = hg->qz1c[qi]; hg->qz1c[qi] = hg->qz2c[qi]; hg->qz2c[qi] = tc; } else if (best_qdir[qi] == 2) {
hg->qz1m[qi] ^= hg->qz2m[qi]; hg->qz1c[qi] ^= (uint8_t)(hg->qz2c[qi] ^ 1U); } }
ops_add(cat, 512ULL + peel_ops + ((uint64_t)k_quad << 3), 0ULL); int m_eq = best_lin_eqs; int ny_raw = n_red - m;
int max_ny = 30; if (max_ny + m + 1 > 63) max_ny = 62 - m;
int ny = (ny_raw > max_ny) ? max_ny : ny_raw; if (m < 1 || m > 22 || ny < 1) { ops_add(cat, 400ULL, 0ULL);
if (sub == 0) break;
continue; } uint64_t rb_lhs[64], rb_cm[64]; uint8_t rb_c[64], rb_h[64];
memset(rb_lhs, 0, sizeof(rb_lhs)); memset(rb_cm, 0, sizeof(rb_cm));
memset(rb_c, 0, sizeof(rb_c)); memset(rb_h, 0, sizeof(rb_h)); for (int a = 0; a < m; a++) {
int qi = (int)hg->chosen_qi_at[a]; uint64_t lhs = hg->qz1m[qi], cm = 1ULL << a; uint8_t rc = hg->qz1c[qi];
while (lhs) { int msb = pure_msb64(lhs);
if (rb_h[msb]) { lhs ^= rb_lhs[msb]; cm ^= rb_cm[msb]; rc ^= rb_c[msb]; }
else { rb_h[msb] = 1; rb_lhs[msb] = lhs; rb_cm[msb] = cm; rb_c[msb] = rc; break; } } }
int rp[64], nrp = 0, free_y[MAX_NRED], ny_chk = 0;
for (int r = 0; r < n_red; r++) { if (rb_h[r]) rp[nrp++] = r; else free_y[ny_chk++] = r; }
if (ny_chk != ny_raw) { ops_add(cat, 1200ULL, 0ULL); continue; }
for (int i = 0; i < nrp; i++) { int p = rp[i];
for (int j = i + 1; j < nrp; j++) { int q = rp[j];
if ((rb_lhs[q] >> p) & 1ULL) { rb_lhs[q] ^= rb_lhs[p]; rb_cm[q] ^= rb_cm[p]; rb_c[q] ^= rb_c[p]; } } }
hg->Z0 = 0ULL; memset(hg->Zc, 0, sizeof(hg->Zc)); memset(hg->Zy, 0, sizeof(hg->Zy)); for (int i = 0; i < nrp; i++) {
int p = rp[i]; if (rb_c[p]) hg->Z0 |= 1ULL << p;
for (int a = 0; a < m; a++) if ((rb_cm[p] >> a) & 1ULL) hg->Zc[a] |= 1ULL << p; }
for (int b = 0; b < ny_raw; b++) { int fy = free_y[b];
uint64_t vec = 1ULL << fy; for (int i = 0; i < nrp; i++) if ((rb_lhs[rp[i]] >> fy) & 1ULL) vec |= 1ULL << rp[i];
if (b < ny) { hg->Zy[b] = vec;
} else { if (pure_rng_next(rng, cat) & 1ULL) hg->Z0 ^= vec; } }
for (int a = 0; a < m; a++) { int qi = (int)hg->chosen_qi_at[a];
uint64_t mq = hg->qz2m[qi]; uint64_t cq = (uint64_t)((int)hg->qz2c[qi] ^ pure_parity64(mq & hg->Z0));
uint64_t ryq = 0ULL, mcq = 0ULL; for (int b = 0; b < ny; b++) if (pure_parity64(mq & hg->Zy[b])) ryq |= 1ULL << b;
for (int a2 = 0; a2 < m; a2++) if (pure_parity64(mq & hg->Zc[a2])) mcq |= 1ULL << a2;
hg->aug_q2[a] = ryq | (mcq << ny) | (cq << (ny + m)); } for (int qi = 0; qi < k_quad; qi++) { if (q_freq[qi] == 0) {
hg->q1_0[qi] = 0U; hg->q2_0[qi] = 0U; hg->q1_y[qi] = 0U; hg->q2_y[qi] = 0U; hg->q1_c[qi] = 0U; hg->q2_c[qi] = 0U;
continue; } hg->q1_0[qi] = (uint8_t)((int)hg->qz1c[qi] ^ pure_parity64(hg->qz1m[qi] & hg->Z0));
hg->q2_0[qi] = (uint8_t)((int)hg->qz2c[qi] ^ pure_parity64(hg->qz2m[qi] & hg->Z0));
uint32_t y1 = 0U, y2 = 0U, c1 = 0U, c2 = 0U; for (int b = 0; b < ny; b++) {
if (pure_parity64(hg->qz1m[qi] & hg->Zy[b])) y1 |= 1U << b;
if (pure_parity64(hg->qz2m[qi] & hg->Zy[b])) y2 |= 1U << b; }
for (int a = 0; a < m; a++) { if (pure_parity64(hg->qz1m[qi] & hg->Zc[a])) c1 |= 1U << a;
if (pure_parity64(hg->qz2m[qi] & hg->Zc[a])) c2 |= 1U << a; }
hg->q1_y[qi] = y1; hg->q2_y[qi] = y2; hg->q1_c[qi] = c1; hg->q2_c[qi] = c2; } for (int a = 0; a < m; a++) {
hg->peel_q2_y[a] = hg->q2_y[(int)hg->chosen_qi_at[a]]; } hg->n_span = 0; if (g_cfg_use_pg12) {
uint8_t is_ch_q[MAX_QUADS]; memset(is_ch_q, 0, sizeof(is_ch_q));
for (int a = 0; a < m; a++) is_ch_q[(int)hg->chosen_qi_at[a]] = 1;
for (int qi = 0; qi < k_quad && hg->n_span < 64; qi++) { if (!is_ch_q[qi] && q_freq[qi] > 0 && hg->q1_y[qi] == 0U) {
int s = hg->n_span++; hg->span_qi[s] = (uint8_t)qi; hg->span_q2_y[s] = hg->q2_y[qi]; hg->span_q2_c[s] = hg->q2_c[qi];
hg->span_q2_0[s] = hg->q2_0[qi]; hg->span_aug_q2[s] = (uint64_t)hg->q2_y[qi]
| ((uint64_t)hg->q2_c[qi] << ny)
| ((uint64_t)hg->q2_0[qi] << (ny + m)); } } } for (int d = 0; d <= m; d++) hg->depth_lin_head[d] = -1;
hg->n_rem = 0; hg->n_rem_lin = 0; uint8_t rem_qcnt[64]; for (int i = 0; i < nq; i++) {
QMask128 qm_rem = hg->eq_qmask_orig[i]; uint32_t pmask = 0U; uint64_t smask = 0ULL; for (int a = 0; a < m; a++) {
int pqi = (int)hg->chosen_qi_at[a]; if (qm_get(qm_rem, pqi)) { pmask |= (1U << a);
QMask128 qbit = qm_zero(); qm_set(&qbit, pqi); qm_rem = qm_andnot(qm_rem, qbit); } }
for (int s = 0; s < hg->n_span; s++) { int sqi = (int)hg->span_qi[s];
if (qm_get(qm_rem, sqi)) { smask |= (1ULL << s);
QMask128 qbit = qm_zero(); qm_set(&qbit, sqi); qm_rem = qm_andnot(qm_rem, qbit); } } int qc = qm_popcnt(qm_rem);
if (qc == 0) { uint64_t m0 = hg->eq_lm[i];
uint64_t c0 = (uint64_t)((int)hg->eq_lc[i] ^ pure_parity64(m0 & hg->Z0)); uint64_t ry0 = 0ULL, mc0 = 0ULL;
for (int b = 0; b < ny; b++) if (pure_parity64(m0 & hg->Zy[b])) ry0 |= 1ULL << b;
for (int a2 = 0; a2 < m; a2++) if (pure_parity64(m0 & hg->Zc[a2])) mc0 |= 1ULL << a2;
uint32_t dep_c = pmask; uint64_t sm_tmp = smask; while (sm_tmp) { int s = pure_lsb64(sm_tmp); sm_tmp &= sm_tmp - 1ULL;
dep_c |= hg->q1_c[(int)hg->span_qi[s]]; } int rdep = dep_c ? pure_msb32(dep_c) : -1; int idx = hg->n_rem_lin++;
hg->rem_lin_eq[idx] = (uint8_t)i; hg->rem_lin_pmask[idx] = pmask; hg->rem_lin_smask[idx] = smask;
hg->rem_lin_base[idx] = ry0 | (mc0 << ny) | (c0 << (ny + m)); hg->rem_lin_next[idx] = hg->depth_lin_head[rdep + 1];
hg->depth_lin_head[rdep + 1] = (int8_t)idx; continue; } hg->eq_qmask[i] = qm_rem; hg->rem_peel_mask[i] = pmask;
hg->rem_peel_smask[i] = smask; hg->lm_0[i] = (uint8_t)((int)hg->eq_lc[i] ^ pure_parity64(hg->eq_lm[i] & hg->Z0));
uint32_t ym = 0U, cm = 0U; for (int b = 0; b < ny; b++) if (pure_parity64(hg->eq_lm[i] & hg->Zy[b])) ym |= 1U << b;
for (int a = 0; a < m; a++) if (pure_parity64(hg->eq_lm[i] & hg->Zc[a])) cm |= 1U << a;
hg->lm_y[i] = ym; hg->lm_c[i] = cm; int pos = hg->n_rem++; while (pos > 0 && rem_qcnt[pos - 1] > (uint8_t)qc) {
hg->rem_eq[pos] = hg->rem_eq[pos - 1]; rem_qcnt[pos] = rem_qcnt[pos - 1]; pos--; } hg->rem_eq[pos] = (uint8_t)i;
rem_qcnt[pos] = (uint8_t)qc; }
uint64_t hg_proj = sh_mul_u64((uint64_t)((m << 1) + (n_live_q << 1) + hg->n_rem + hg->n_rem_lin), (uint64_t)(n_red + 1));
uint64_t hg_qsub = sh_mul_u64((uint64_t)nq, (uint64_t)m);
ops_add(cat, 1600ULL + (hg_proj << 3) + (hg_qsub << 2), 0ULL);
hg->m = m; hg->m_eq = m_eq; hg->ny = ny; hg->n_red = n_red; hg->y_mask = (1ULL << ny) - 1ULL;
hg->c_mask = (1U << m) - 1U; uint64_t piv_row[32]; memset(piv_row, 0, sizeof(piv_row)); uint32_t piv_has_root = 0U;
uint32_t c_con_mask[64]; memset(c_con_mask, 0, sizeof(c_con_mask));
uint8_t c_con_rhs[64]; memset(c_con_rhs, 0, sizeof(c_con_rhs)); int n_ccon_root = 0, root_bad = 0;
uint64_t root_ops = 0ULL;
for (int k = (int)hg->depth_lin_head[0]; k >= 0 && !root_bad; k = (int)hg->rem_lin_next[k]) {
uint64_t v = hg->rem_lin_base[k]; uint64_t sm = hg->rem_lin_smask[k]; while (sm) {
int s = pure_lsb64(sm); sm &= sm - 1ULL; if (hg->q1_0[(int)hg->span_qi[s]]) v ^= hg->span_aug_q2[s];
root_ops += 8ULL; } while (1) { uint32_t lhs = (uint32_t)(v & hg->y_mask);
if (!lhs) { uint32_t cm = (uint32_t)((v >> ny) & hg->c_mask);
uint8_t rc = (uint8_t)((v >> (ny + m)) & 1ULL); root_ops += 12ULL; if (cm == 0U) { if (rc != 0U) root_bad = 1; }
else if (n_ccon_root < 64) { c_con_mask[n_ccon_root] = cm; c_con_rhs[n_ccon_root] = rc; n_ccon_root++; }
break; } root_ops += 16ULL; int msb = pure_msb32(lhs); if ((piv_has_root >> msb) & 1U) v ^= piv_row[msb];
else { piv_row[msb] = v; piv_has_root |= 1U << msb; break; } } }
if (root_ops) ops_add(OPCAT_DFS, root_ops, 0ULL);
hg->lb_cnt = 0; if (!root_bad) {
dfs_halfgap(0, 0U, hg->Z0, piv_row, piv_has_root, c_con_mask, c_con_rhs, n_ccon_root, tgt); }
if (tgt->found == 2) tgt->found = 0;
if (!tgt->found && !g_ops_limit_hit && hg->lb_cnt > 0) flush_leaf_batch256(tgt);
if (tgt->found == 2) tgt->found = 0;
if (!probe_out && !g_ops_limit_hit && !tgt->found && hg->fam_z_cnt > 0) flush_fam_early_r2_bs256(tgt);
if (tgt->found) return 1; } }
if (!probe_out && tgt && !g_ops_limit_hit && !tgt->found && hg->r2q_cnt > 0) { flush_r2_keccak_bs256(tgt); }
return (tgt && tgt->found) ? 1 : 0; }
/* ==================== 7. Deterministic F_6cpC(x) Step, Full-Scale L=1 VOW Controller & Freestanding Entry ==================== */
static void keccak_L_fused_bs256(const Vec256 A[1600], Vec256 B[1600], Vec256 C[320], int cat) {
for (int x = 0; x < 5; x++) {
int x0 = x << 6, x1 = (x + 5) << 6, x2 = (x + 10) << 6, x3 = (x + 15) << 6, x4 = (x + 20) << 6; int cb = x << 6;
for (int z = 0; z < 64; z++) { Vec256 t = A[x0 + z];
v256_xor(&t, &A[x1 + z]); v256_xor(&t, &A[x2 + z]); v256_xor(&t, &A[x3 + z]); v256_xor(&t, &A[x4 + z]); C[cb + z] = t;
} } for (int x = 0; x < 5; x++) { int cm = ((int)MOD5[x + 4]) << 6;
int cp = ((int)MOD5[x + 1]) << 6; int s0 = x, s1 = x + 5, s2 = x + 10, s3 = x + 15, s4 = x + 20;
int d0 = ((int)KECCAK_PI_DST[s0]) << 6, r0 = (int)KECCAK_RHO[s0];
int d1 = ((int)KECCAK_PI_DST[s1]) << 6, r1 = (int)KECCAK_RHO[s1];
int d2 = ((int)KECCAK_PI_DST[s2]) << 6, r2 = (int)KECCAK_RHO[s2];
int d3 = ((int)KECCAK_PI_DST[s3]) << 6, r3 = (int)KECCAK_RHO[s3];
int d4 = ((int)KECCAK_PI_DST[s4]) << 6, r4 = (int)KECCAK_RHO[s4]; s0 <<= 6; s1 <<= 6; s2 <<= 6; s3 <<= 6; s4 <<= 6;
for (int z = 0; z < 64; z++) { Vec256 d;
v256_xor_out(&d, &C[cm + z], &C[cp + ((z + 63) & 63)]); v256_xor_out(&B[d0 + ((z + r0) & 63)], &A[s0 + z], &d);
v256_xor_out(&B[d1 + ((z + r1) & 63)], &A[s1 + z], &d); v256_xor_out(&B[d2 + ((z + r2) & 63)], &A[s2 + z], &d);
v256_xor_out(&B[d3 + ((z + r3) & 63)], &A[s3 + z], &d); v256_xor_out(&B[d4 + ((z + r4) & 63)], &A[s4 + z], &d); } }
ops_add(cat, 12480ULL, 8960ULL); }
static void keccak_chi_iota_out_bs256(const Vec256 B[1600], Vec256 A[1600], int r, int cat) {
for (int y = 0; y < 5; y++) { int o = (y << 2) + y;
int l0 = o << 6, l1 = (o + 1) << 6, l2 = (o + 2) << 6, l3 = (o + 3) << 6, l4 = (o + 4) << 6;
for (int z = 0; z < 64; z++) {
#if !defined(FREESTANDING_BUILD) && defined(__AVX2__)
__m256i v0 = _mm256_loadu_si256((const __m256i *)(const void *)&B[l0 + z]);
__m256i v1 = _mm256_loadu_si256((const __m256i *)(const void *)&B[l1 + z]);
__m256i v2 = _mm256_loadu_si256((const __m256i *)(const void *)&B[l2 + z]);
__m256i v3 = _mm256_loadu_si256((const __m256i *)(const void *)&B[l3 + z]);
__m256i v4 = _mm256_loadu_si256((const __m256i *)(const void *)&B[l4 + z]);
_mm256_storeu_si256((__m256i *)(void *)&A[l0 + z], _mm256_xor_si256(v0, _mm256_andnot_si256(v1, v2)));
_mm256_storeu_si256((__m256i *)(void *)&A[l1 + z], _mm256_xor_si256(v1, _mm256_andnot_si256(v2, v3)));
_mm256_storeu_si256((__m256i *)(void *)&A[l2 + z], _mm256_xor_si256(v2, _mm256_andnot_si256(v3, v4)));
_mm256_storeu_si256((__m256i *)(void *)&A[l3 + z], _mm256_xor_si256(v3, _mm256_andnot_si256(v4, v0)));
_mm256_storeu_si256((__m256i *)(void *)&A[l4 + z], _mm256_xor_si256(v4, _mm256_andnot_si256(v0, v1)));
#else
Vec256 b0 = B[l0 + z], b1 = B[l1 + z], b2 = B[l2 + z], b3 = B[l3 + z], b4 = B[l4 + z]; for (int w = 0; w < 4; w++) {
A[l0 + z].w[w] = b0.w[w] ^ ((~b1.w[w]) & b2.w[w]); A[l1 + z].w[w] = b1.w[w] ^ ((~b2.w[w]) & b3.w[w]);
A[l2 + z].w[w] = b2.w[w] ^ ((~b3.w[w]) & b4.w[w]); A[l3 + z].w[w] = b3.w[w] ^ ((~b4.w[w]) & b0.w[w]);
A[l4 + z].w[w] = b4.w[w] ^ ((~b0.w[w]) & b1.w[w]); }
#endif
} } uint64_t rc = KECCAK_RC[r]; for (int z = 0; z < 64; z++) { if ((rc >> z) & 1ULL) {
A[z].w[0] = ~A[z].w[0]; A[z].w[1] = ~A[z].w[1]; A[z].w[2] = ~A[z].w[2]; A[z].w[3] = ~A[z].w[3]; } }
ops_add(cat, 8800ULL, 8096ULL); }
static void keccak_L_r5cap_bs256(const Vec256 A[1600], Vec256 B[1600], Vec256 C[320], int cat) {
for (int x = 0; x < 5; x++) {
int x0 = x << 6, x1 = (x + 5) << 6, x2 = (x + 10) << 6, x3 = (x + 15) << 6, x4 = (x + 20) << 6; int cb = x << 6;
for (int z = 0; z < 64; z++) { Vec256 t = A[x0 + z];
v256_xor(&t, &A[x1 + z]); v256_xor(&t, &A[x2 + z]); v256_xor(&t, &A[x3 + z]); v256_xor(&t, &A[x4 + z]); C[cb + z] = t;
} } for (int dst = 15; dst < 25; dst++) { int src_l = (int)KECCAK_PI_SRC[dst];
int sx, sy; divmod5_u16(src_l, &sy, &sx); (void)sy; int cm = ((int)MOD5[sx + 4]) << 6;
int cp = ((int)MOD5[sx + 1]) << 6; int r = (int)KECCAK_RHO[src_l]; int s0 = src_l << 6, d0 = dst << 6;
for (int z = 0; z < 64; z++) { Vec256 d;
v256_xor_out(&d, &C[cm + z], &C[cp + ((z + 63) & 63)]); v256_xor_out(&B[d0 + ((z + r) & 63)], &A[s0 + z], &d); } }
ops_add(cat, 8960ULL, 7040ULL); }
static void compute_m1_batch256(const uint64_t x_in[4], uint64_t ctr_base, Vec256 *pass_out) { Vec256 *A = g_ws.m1.A;
Vec256 *B = g_ws.m1.B; Vec256 *C = g_ws.m1.C; Vec256 zvec = {{0ULL, 0ULL, 0ULL, 0ULL}};
Vec256 ovec = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}}; uint64_t a0_s[25], b0_s[25];
for (int i = 0; i < 25; i++) a0_s[i] = 0ULL;
a0_s[0] = x_in[0]; a0_s[1] = x_in[1]; a0_s[2] = x_in[2]; a0_s[3] = x_in[3]; a0_s[4] = ctr_base & ~255ULL;
a0_s[5] = g_run_salt[0]; a0_s[6] = g_run_salt[1]; a0_s[7] = g_run_salt[2]; a0_s[8] = g_run_salt[3];
keccak_L64(a0_s, b0_s); uint8_t var_bit[25][64]; uint8_t row_var[320]; memset(var_bit, 0, sizeof(var_bit));
memset(row_var, 0, sizeof(row_var)); for (int y = 0; y < 5; y++) { int s0 = (y << 2) + y;
int d0 = (int)KECCAK_PI_DST[s0], r0 = (int)KECCAK_RHO[s0]; int d0y, d0x; divmod5_u16(d0, &d0y, &d0x); (void)d0x;
for (int k = 0; k < 8; k++) { int dz = (k + r0) & 63;
var_bit[d0][dz] = (uint8_t)(k + 1); row_var[(d0y << 6) + dz] = 1U; } int s3 = s0 + 3;
int d3 = (int)KECCAK_PI_DST[s3], r3 = (int)KECCAK_RHO[s3]; int d3y, d3x; divmod5_u16(d3, &d3y, &d3x); (void)d3x;
for (int k = 0; k < 8; k++) { int dz = (k + 1 + r3) & 63;
var_bit[d3][dz] = (uint8_t)(k + 1); row_var[(d3y << 6) + dz] = 1U; } } {
int d4 = (int)KECCAK_PI_DST[4], r4 = (int)KECCAK_RHO[4]; int d4y, d4x; divmod5_u16(d4, &d4y, &d4x); (void)d4x;
for (int k = 0; k < 8; k++) { int dz = (k + r4) & 63;
var_bit[d4][dz] = (uint8_t)(k + 1); row_var[(d4y << 6) + dz] = 1U; } } uint64_t a0_const[25];
keccak_chi_iota64(b0_s, a0_const, 0); uint64_t n_var_rows = 0ULL; for (int y = 0; y < 5; y++) { int rb = (y << 2) + y;
int l0 = rb << 6, l1 = (rb + 1) << 6, l2 = (rb + 2) << 6, l3 = (rb + 3) << 6, l4 = (rb + 4) << 6;
for (int z = 0; z < 64; z++) { if (!row_var[(y << 6) + z]) {
A[l0 + z] = ((a0_const[rb + 0] >> z) & 1ULL) ? ovec : zvec;
A[l1 + z] = ((a0_const[rb + 1] >> z) & 1ULL) ? ovec : zvec;
A[l2 + z] = ((a0_const[rb + 2] >> z) & 1ULL) ? ovec : zvec;
A[l3 + z] = ((a0_const[rb + 3] >> z) & 1ULL) ? ovec : zvec;
A[l4 + z] = ((a0_const[rb + 4] >> z) & 1ULL) ? ovec : zvec; } else { n_var_rows++;
Vec256 bv[5]; for (int x = 0; x < 5; x++) { int ln = rb + x;
uint64_t cm = ((b0_s[ln] >> z) & 1ULL) ? ~0ULL : 0ULL; uint8_t vb = var_bit[ln][z]; if (vb) {
const Vec256 *g = &g_lin8[1U << (vb - 1)]; bv[x].w[0] = g->w[0] ^ cm; bv[x].w[1] = g->w[1] ^ cm;
bv[x].w[2] = g->w[2] ^ cm; bv[x].w[3] = g->w[3] ^ cm; } else {
bv[x].w[0] = cm; bv[x].w[1] = cm; bv[x].w[2] = cm; bv[x].w[3] = cm; } }
uint64_t rcm = (y == 0 && ((KECCAK_RC[0] >> z) & 1ULL)) ? ~0ULL : 0ULL; for (int w = 0; w < 4; w++) {
A[l0 + z].w[w] = (bv[0].w[w] ^ ((~bv[1].w[w]) & bv[2].w[w])) ^ rcm;
A[l1 + z].w[w] = bv[1].w[w] ^ ((~bv[2].w[w]) & bv[3].w[w]);
A[l2 + z].w[w] = bv[2].w[w] ^ ((~bv[3].w[w]) & bv[4].w[w]);
A[l3 + z].w[w] = bv[3].w[w] ^ ((~bv[4].w[w]) & bv[0].w[w]);
A[l4 + z].w[w] = bv[4].w[w] ^ ((~bv[0].w[w]) & bv[1].w[w]); } } } }
uint64_t r0_w = 1600ULL + ((n_var_rows << 4) + (n_var_rows << 3) + n_var_rows);
ops_add(OPCAT_P1, 960ULL + (n_var_rows << 4) + r0_w, r0_w); for (int r = 1; r <= 4; r++) {
keccak_L_fused_bs256(A, B, C, OPCAT_P1); keccak_chi_iota_out_bs256(B, A, r, OPCAT_P1); }
keccak_L_r5cap_bs256(A, B, C, OPCAT_P1); {
int l15 = 15 << 6, l16 = 16 << 6, l17 = 17 << 6, l18 = 18 << 6, l19 = 19 << 6; for (int z = 0; z < 32; z++) {
int zh = z + 32; Vec256 b0 = B[l15+z], b1 = B[l16+z], b2 = B[l17+z], b3 = B[l18+z], b4 = B[l19+z];
Vec256 h0 = B[l15+zh], h1 = B[l16+zh], h2 = B[l17+zh], h3 = B[l18+zh], h4 = B[l19+zh]; for (int w = 0; w < 4; w++) {
C[0 + z].w[w] = (b2.w[w] ^ ((~b3.w[w]) & b4.w[w])) ^ (h2.w[w] ^ ((~h3.w[w]) & h4.w[w]));
C[32 + z].w[w] = (b3.w[w] ^ ((~b4.w[w]) & b0.w[w])) ^ (h3.w[w] ^ ((~h4.w[w]) & h0.w[w]));
C[64 + z].w[w] = (b4.w[w] ^ ((~b0.w[w]) & b1.w[w])) ^ (h4.w[w] ^ ((~h0.w[w]) & h1.w[w])); } }
int l20 = 20 << 6, l21 = 21 << 6, l22 = 22 << 6, l23 = 23 << 6, l24 = 24 << 6; for (int z = 0; z < 32; z++) {
int zh = z + 32; Vec256 b0 = B[l20+z], b1 = B[l21+z], b2 = B[l22+z], b3 = B[l23+z], b4 = B[l24+z];
Vec256 h0 = B[l20+zh], h1 = B[l21+zh], h2 = B[l22+zh], h3 = B[l23+zh], h4 = B[l24+zh]; for (int w = 0; w < 4; w++) {
C[96 + z].w[w] = (b0.w[w] ^ ((~b1.w[w]) & b2.w[w])) ^ (h0.w[w] ^ ((~h1.w[w]) & h2.w[w]));
C[128 + z].w[w] = (b1.w[w] ^ ((~b2.w[w]) & b3.w[w])) ^ (h1.w[w] ^ ((~h2.w[w]) & h3.w[w]));
C[160 + z].w[w] = (b2.w[w] ^ ((~b3.w[w]) & b4.w[w])) ^ (h2.w[w] ^ ((~h3.w[w]) & h4.w[w]));
C[192 + z].w[w] = (b3.w[w] ^ ((~b4.w[w]) & b0.w[w])) ^ (h3.w[w] ^ ((~h4.w[w]) & h0.w[w]));
C[224 + z].w[w] = (b4.w[w] ^ ((~b0.w[w]) & b1.w[w])) ^ (h4.w[w] ^ ((~h0.w[w]) & h1.w[w])); } } }
ops_add(OPCAT_P1, 3072ULL, 2688ULL); g_stats.keccak_6r += 256ULL; g_stats.r0_cap_checks += 256ULL;
Vec256 alive = ovec; uint64_t cap_xors = 0ULL, cap_chks = 0ULL; for (int ci = 0; ci < g_n_cap_conds; ci++) {
if ((alive.w[0] | alive.w[1] | alive.w[2] | alive.w[3]) == 0ULL) break;
cap_chks++; Vec256 p = g_cap_cond_rhs[ci] ? ovec : zvec; for (int mw = 0; mw < 4; mw++) {
uint64_t m = g_cap_cond_mask[ci][mw]; int base_b = mw << 6; while (m) { int b = pure_lsb64(m); m &= m - 1ULL;
v256_xor(&p, &C[base_b + b]); cap_xors++; } } alive.w[0] &= ~p.w[0]; alive.w[1] &= ~p.w[1];
alive.w[2] &= ~p.w[2]; alive.w[3] &= ~p.w[3]; } uint64_t w_cap = (cap_xors << 1) + (cap_chks << 1) + 2ULL;
uint64_t s_cap = (cap_xors << 2) + (cap_chks << 4) + 16ULL; ops_add(OPCAT_P1, s_cap + w_cap, w_cap);
*pass_out = alive;
}
static void compute_m1_state(const uint64_t x_in[4], uint64_t ctr, uint64_t S1[25]) {
for (int i = 0; i < 25; i++) S1[i] = 0ULL;
S1[0] = x_in[0]; S1[1] = x_in[1]; S1[2] = x_in[2]; S1[3] = x_in[3]; S1[4] = ctr;
S1[5] = g_run_salt[0]; S1[6] = g_run_salt[1]; S1[7] = g_run_salt[2]; S1[8] = g_run_salt[3];
keccak_f1600_rounds(S1, 0, 6); g_stats.keccak_6r++; ops_add(OPCAT_P1, C6_REF_OPS + 25ULL, 0ULL); }
static int check_s1_cap_conds(const uint64_t S1[25]) { g_stats.r0_cap_checks++; uint64_t dcap[4];
for (int i = 0; i < 4; i++) { uint64_t dlo = (S1[17 + (i << 1)] ^ (S1[17 + (i << 1)] >> 32)) & 0xFFFFFFFFULL;
uint64_t dhi = (S1[18 + (i << 1)] ^ (S1[18 + (i << 1)] >> 32)) & 0xFFFFFFFFULL; dcap[i] = dlo | (dhi << 32); }
for (int ci = 0; ci < g_n_cap_conds; ci++) {
uint64_t px = (dcap[0] & g_cap_cond_mask[ci][0]) ^ (dcap[1] & g_cap_cond_mask[ci][1])
^ (dcap[2] & g_cap_cond_mask[ci][2]) ^ (dcap[3] & g_cap_cond_mask[ci][3]);
if ((uint8_t)pure_parity64(px) != g_cap_cond_rhs[ci]) { ops_add(OPCAT_P1, 32ULL + ((uint64_t)(ci + 1) << 4), 0ULL);
return 0; } } ops_add(OPCAT_P1, 32ULL + ((uint64_t)g_n_cap_conds << 4), 0ULL); return 1; }
static void materialize_271B_msg(const uint64_t x_st[4], uint64_t ctr, const uint64_t S1[25], const uint64_t A0[25],
uint8_t msg_out[271]) { memset(msg_out, 0, 271); uint64_t b1[9] = { x_st[0], x_st[1], x_st[2], x_st[3], ctr,
g_run_salt[0], g_run_salt[1], g_run_salt[2], g_run_salt[3] }; for (int l = 0; l < 9; l++) { int off = l << 3;
for (int b = 0; b < 8; b++) msg_out[off + b] = (uint8_t)((b1[l] >> (b << 3)) & 0xFFULL); }
for (int l = 0; l < 17; l++) { uint64_t m2w = A0[l] ^ S1[l];
int off = 136 + (l << 3); int nb = (l == 16) ? 7 : 8;
for (int b = 0; b < nb; b++) msg_out[off + b] = (uint8_t)((m2w >> (b << 3)) & 0xFFULL); }
ops_add(OPCAT_KECCAK, 650ULL, 0ULL); }
static void canonicalize_md_mu_rref(void) { g_md_col_valid = 0;
#ifndef FREESTANDING_BUILD
g_mu_col_valid = 0;
#endif
uint64_t scans = 0ULL, swaps_md = 0ULL, xors_md = 0ULL, swaps_mu = 0ULL, xors_mu = 0ULL; int pr = 0;
for (int col = g_n_db_vars - 1; col >= 0 && pr < g_n_md; col--) { int cw = col >> 6;
uint64_t cm = 1ULL << (col & 63); int found = -1; for (int r = pr; r < g_n_md; r++) { scans++;
if (g_md[r][cw] & cm) { found = r; break; } }
if (found < 0) continue;
if (found != pr) { swaps_md++;
for (int w = 0; w < MD_WORDS; w++) { uint64_t t = g_md[pr][w]; g_md[pr][w] = g_md[found][w]; g_md[found][w] = t; } }
for (int r = 0; r < g_n_md; r++) { scans++;
if (r != pr && (g_md[r][cw] & cm)) { xors_md++;
Vec256 *dst = (Vec256 *)(void *)g_md[r]; const Vec256 *src = (const Vec256 *)(const void *)g_md[pr];
v256_xor(&dst[0], &src[0]); v256_xor(&dst[1], &src[1]); v256_xor(&dst[2], &src[2]); v256_xor(&dst[3], &src[3]); } }
g_md_basic[pr] = (int16_t)col; pr++; } pr = 0; for (int col = g_n_vars - 1; col >= 0 && pr < g_n_mu; col--) {
int cw = col >> 6; uint64_t cm = 1ULL << (col & 63); int found = -1; for (int r = pr; r < g_n_mu; r++) { scans++;
if (g_mu[r][cw] & cm) { found = r; break; } }
if (found < 0) continue;
if (found != pr) { swaps_mu++;
for (int w = 0; w < MU_WORDS; w++) { uint64_t t = g_mu[pr][w]; g_mu[pr][w] = g_mu[found][w]; g_mu[found][w] = t; } }
for (int r = 0; r < g_n_mu; r++) { scans++;
if (r != pr && (g_mu[r][cw] & cm)) { xors_mu++;
Vec256 *dst = (Vec256 *)(void *)g_mu[r]; const Vec256 *src = (const Vec256 *)(const void *)g_mu[pr];
for (int k = 0; k < 8; k++) v256_xor(&dst[k], &src[k]); } }
g_mu_basic[pr] = (int16_t)col; pr++; } uint64_t w_ops = (xors_md << 4) + (xors_mu << 5);
uint64_t s_ops = ((scans << 2) + scans)
+ ((swaps_md << 5) + (swaps_md << 4) + (swaps_md << 2))
+ ((swaps_mu << 6) + (swaps_mu << 5) + (swaps_mu << 2))
+ ((xors_md << 4) + (xors_md << 2))
+ ((xors_mu << 5) + (xors_mu << 2)); ops_add(OPCAT_P1, s_ops, w_ops); }
static int select_best_anchor_multitry(const uint64_t x_in[4], uint64_t *ctr_cursor, int K_sat, uint64_t max_confl,
int w2_bias_mode, U128 ops_stop, ProbeSummary *best_ps_out) { if (!g_in_f_step_rot0) canonicalize_md_mu_rref();
uint64_t p1_start_ops = g_ops_total.lo; int found_any = 0, sat_cnt = 0; ProbeSummary best_ps;
best_ps.good_fams = 0; best_ps.best_delta_eff = 999; best_ps.best_est_cost = ~0ULL; best_ps.second_est_cost = ~0ULL;
best_ps.best_n_orig = 0; best_ps.best_n_red = 0; best_ps.best_nq = 99; best_ps.best_eqs_pas = 99;
uint64_t best_score = ~0ULL; uint64_t best_meas_oph = ~0ULL; int is_full_search = (K_sat >= 256) ? 1 : 0;
uint64_t p1_bud = (is_full_search && g_cfg_p1_budget_ops > 0ULL) ? g_cfg_p1_budget_ops : ~0ULL;
uint64_t p1_hard = (p1_bud < (~0ULL >> 2)) ? (p1_bud << 1) : ~0ULL;
uint64_t tail_oph_cap = (g_cfg_est_cost_th > 0ULL && g_cfg_est_cost_th < (~0ULL >> 2))
? (g_cfg_est_cost_th + (g_cfg_est_cost_th >> 1)) : ~0ULL; uint64_t start_ctr = ctr_cursor ? *ctr_cursor : 1ULL;
if (start_ctr == 0ULL) start_ctr = 1ULL;
uint64_t ctr = start_ctr; uint64_t ctr_base = start_ctr & ~255ULL; uint64_t ctr_end = ctr_base + 4294967296ULL;
int early_done = 0;
for (; ctr_base < ctr_end && (sat_cnt < K_sat || !found_any) && !early_done && !g_ops_limit_hit; ctr_base += 256ULL) {
if (ops_check_ge(OPCAT_P1, ops_stop)) break;
uint64_t p1_spent = g_ops_total.lo - p1_start_ops;
if (found_any && (p1_spent >= p1_hard || (p1_spent >= p1_bud && best_meas_oph <= tail_oph_cap))) break;
if (!found_any && ctr_base >= (1ULL << 24)) break;
Vec256 m1_pass; compute_m1_batch256(x_in, ctr_base, &m1_pass); if (ctr_base < start_ctr) {
int skip = (int)(start_ctr - ctr_base); for (int w = 0; w < 4; w++) { int rem = skip - (w << 6);
if (rem >= 64) m1_pass.w[w] = 0ULL;
else if (rem > 0) m1_pass.w[w] &= ~((1ULL << rem) - 1ULL); } }
ctr = ctr_base + 256ULL; if ((m1_pass.w[0] | m1_pass.w[1] | m1_pass.w[2] | m1_pass.w[3]) == 0ULL) continue;
for (int pw = 0; pw < 4 && (sat_cnt < K_sat || !found_any) && !early_done && !g_ops_limit_hit; pw++) {
uint64_t pm = m1_pass.w[pw]; while (pm && (sat_cnt < K_sat || !found_any) && !early_done && !g_ops_limit_hit) {
int pb = pure_lsb64(pm); pm &= pm - 1ULL; uint64_t cur_ctr = ctr_base | (uint64_t)((pw << 6) | pb);
ctr = cur_ctr + 1ULL; if (ops_check_ge(OPCAT_P1, ops_stop)) break;
p1_spent = g_ops_total.lo - p1_start_ops;
if (found_any && (p1_spent >= p1_hard || (p1_spent >= p1_bud && best_meas_oph <= tail_oph_cap))) break;
uint64_t S1[25]; compute_m1_state(x_in, cur_ctr, S1); if (!check_s1_cap_conds(S1)) continue;
int strict_s1 = (K_sat >= 128 && (found_any || sat_cnt < K_sat - 32)) ? 1 : 0;
int min_nf = (found_any && strict_s1) ? g_cfg_r0f_min : 120;
int max_w0 = (found_any && strict_s1) ? (536 - g_cfg_r0f_min + 12) : (536 - g_cfg_r0f_min + 48);
uint64_t cur_confl = (found_any && is_full_search && g_cfg_fast_confl > 0ULL && g_cfg_fast_confl < max_confl)
? g_cfg_fast_confl : max_confl; int min_good_fams = (found_any && strict_s1 && K_sat >= 256) ? 2 : 1;
int m_target = (K_sat >= 256) ? g_cfg_p1_msol : 1; if (m_target < 1) m_target = 1;
int keep_fb = (!found_any || !strict_s1) ? 1 : 0; int n_sat_s1 = 0;
int n_kept = phase1_solve_r0_batch(S1, cur_ctr, cur_confl, w2_bias_mode, m_target, max_w0, keep_fb, &n_sat_s1);
if (n_sat_s1 <= 0) continue;
sat_cnt++; if (n_kept <= 0) continue;
uint8_t pad_b = (uint8_t)((0x86ULL ^ ((S1[16] >> 56) & 0xFFULL)) & 0xFFULL);
for (int bi = 0; bi < n_kept && !g_ops_limit_hit; bi++) { if (ops_check_ge(OPCAT_P1, ops_stop)) break;
int cand_w0 = (int)g_p1_batch_w0[bi]; int cand_dw2 = (int)g_p1_batch_dw2[bi]; int cur_min_nf = min_nf;
if (cand_w0 > max_w0) { if (found_any && strict_s1) continue;
cur_min_nf = 120; } for (int l = 0; l < 25; l++) { g_cur_r0.S1[l] = S1[l];
g_cur_r0.dB0[l] = g_p1_batch_dB0[bi][l]; } g_cur_r0.pad_b = pad_b; g_cur_r0.ctr = cur_ctr; g_cur_r0.w0 = cand_w0;
g_cur_r0.n_w2 = 0; g_cur_r0.n_dead_w2 = cand_dw2; keccak_L_inv32(g_cur_r0.dB0, g_cur_r0.dA0);
ops_add(OPCAT_P1, 2500ULL, 0ULL); int max_rk_minus_nf = 999;
if (g_cfg_w2rk_margin < 50 && found_any && strict_s1 && is_full_search) { max_rk_minus_nf = -162;
if (best_meas_oph < ~0ULL && best_ps.best_delta_eff <= 14) {
int dyn_rk = best_ps.best_delta_eff - 183 + g_cfg_w2rk_margin; if (dyn_rk < max_rk_minus_nf) max_rk_minus_nf = dyn_rk;
} } if (!phase2_build_base_nullspace_ex(OPCAT_P1, cur_min_nf, max_rk_minus_nf)) continue;
uint64_t btag = (uint64_t)bi; PureRng prng; prng.s[0] = S1[0] ^ btag ^ 0x6A09E667F3BCC908ULL;
prng.s[1] = S1[1] ^ (btag << 13) ^ 0xBB67AE8584CAA73BULL; prng.s[2] = S1[2] ^ 0x3C6EF372FE94F82BULL;
prng.s[3] = S1[3] ^ 0xA54FF53A5F1D36F1ULL;
if ((prng.s[0] | prng.s[1] | prng.s[2] | prng.s[3]) == 0ULL) prng.s[0] = 1ULL;
ProbeSummary ps; g_stats.r0_probes++; { int prev_dc = g_cfg_dc_passes; g_cfg_dc_passes = 0;
phase2_scan_families(&prng, 6ULL, ops_stop, NULL, &ps); g_cfg_dc_passes = prev_dc; }
if (ps.good_fams < min_good_fams) continue;
int max_deff_micro = 24; if (found_any && best_meas_oph < ~0ULL) { int dyn_d = best_ps.best_delta_eff + 6;
if (dyn_d < 21) dyn_d = 21;
if (dyn_d < max_deff_micro) max_deff_micro = dyn_d; }
uint64_t meas_oph = ~0ULL;
int do_micro = (K_sat >= 256 && ps.good_fams >= 2 && ps.best_delta_eff <= max_deff_micro && !g_ops_limit_hit);
if (do_micro) { PureRng mrng1;
mrng1.s[0] = S1[0] ^ btag ^ 0xD1B54A32D192ED03ULL; mrng1.s[1] = S1[1] ^ (btag << 13) ^ 0x94D049BB133111EBULL;
mrng1.s[2] = S1[2] ^ 0xBF58476D1CE4E5B9ULL; mrng1.s[3] = S1[3] ^ 0x517CC1B727220A95ULL;
if ((mrng1.s[0] | mrng1.s[1] | mrng1.s[2] | mrng1.s[3]) == 0ULL) mrng1.s[0] = 1ULL;
DfsTarget mtgt1; memset(&mtgt1, 0, sizeof(mtgt1)); mtgt1.demo_mode = 2; mtgt1.hit_limit = 8192ULL;
mtgt1.fam_hit_cap = 8192ULL; int prev_gap = g_cfg_max_gap_filter; int prev_cos = g_cfg_pas_cosets;
int prev_try = g_cfg_n_try_pas; int prev_dc = g_cfg_dc_passes; int prev_dcm = g_cfg_dc_in_micro;
g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff); g_cfg_pas_cosets = 4; g_cfg_n_try_pas = 32;
g_cfg_dc_passes = (prev_dc > 0) ? 1 : 0; g_cfg_dc_in_micro = (prev_dc > 0) ? 1 : 0;
int prev_w = g_cur_dc_best_w; g_cur_dc_best_w = 1; uint64_t op0 = g_ops_total.lo;
g_in_micro_probe = 1; phase2_scan_families(&mrng1, 16ULL, ops_stop, &mtgt1, NULL); g_in_micro_probe = 0;
g_cur_dc_best_w = prev_w;
ops_add(OPCAT_P1, 8ULL, 0ULL); uint64_t d_ops1 = g_ops_total.lo - op0; g_cfg_dc_in_micro = prev_dcm;
g_cfg_dc_passes = prev_dc; g_cfg_n_try_pas = prev_try; g_cfg_pas_cosets = prev_cos; g_cfg_max_gap_filter = prev_gap;
uint64_t s1_oph = ~0ULL; if (mtgt1.local_hits >= 8192ULL) { s1_oph = d_ops1 >> 13;
} else if (mtgt1.local_hits >= 512ULL) { s1_oph = div_u64_shift_bs(d_ops1, mtgt1.local_hits, OPCAT_P1);
if (mtgt1.local_hits < 4096ULL) s1_oph += (s1_oph >> 1); }
int pass_s2 = (!g_ops_limit_hit && s1_oph < ~0ULL &&
(!found_any || best_meas_oph == ~0ULL || s1_oph <= best_meas_oph + (best_meas_oph >> 1))); if (pass_s2) {
PureRng mrng2; mrng2.s[0] = S1[0] ^ btag ^ 0x3C6EF372FE94F82BULL;
mrng2.s[1] = S1[1] ^ (btag << 17) ^ 0xA54FF53A5F1D36F1ULL; mrng2.s[2] = S1[2] ^ 0x510E527FADE682D1ULL;
mrng2.s[3] = S1[3] ^ 0x9B05688C2B3E6C1FULL;
if ((mrng2.s[0] | mrng2.s[1] | mrng2.s[2] | mrng2.s[3]) == 0ULL) mrng2.s[0] = 1ULL;
DfsTarget mtgt2; memset(&mtgt2, 0, sizeof(mtgt2)); mtgt2.demo_mode = 2; mtgt2.hit_limit = 524288ULL;
mtgt2.fam_hit_cap = 16384ULL; g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff);
int prev_cos2 = g_cfg_pas_cosets; g_cfg_pas_cosets = 16;
g_cfg_dc_passes = prev_dc; g_cfg_dc_in_micro = prev_dc;
int prev_w2 = g_cur_dc_best_w; g_cur_dc_best_w = g_cfg_dc_w_micro;
uint64_t op2_0 = g_ops_total.lo; g_in_micro_probe = 1;
phase2_scan_families(&mrng2, 48ULL, ops_stop, &mtgt2, NULL); g_in_micro_probe = 0; ops_add(OPCAT_P1, 8ULL, 0ULL);
uint64_t d_ops2 = g_ops_total.lo - op2_0;
g_cur_dc_best_w = prev_w2; g_cfg_pas_cosets = prev_cos2;
g_cfg_dc_in_micro = prev_dcm; g_cfg_max_gap_filter = prev_gap;
if (mtgt2.local_hits >= 524288ULL) { meas_oph = d_ops2 >> 19;
} else if (mtgt2.local_hits >= 16384ULL) { meas_oph = div_u64_shift_bs(d_ops2, mtgt2.local_hits, OPCAT_P1);
if (mtgt2.local_hits < 262144ULL) meas_oph += (meas_oph >> 2); }
} else { meas_oph = (s1_oph < ~0ULL) ? (s1_oph + (s1_oph >> 2)) : ~0ULL; } }
uint64_t score = (ps.good_fams >= 2 && ps.second_est_cost < ~0ULL)
? ps.second_est_cost
: ps.best_est_cost; if (ps.good_fams < 6) { int pen_sh = 6 - ps.good_fams;
score = (score < (~0ULL >> pen_sh)) ? (score << pen_sh) : (~0ULL - 1ULL); } int is_better = 0; if (!found_any) {
is_better = 1; } else if (meas_oph < best_meas_oph) { is_better = 1;
} else if (best_meas_oph == ~0ULL && meas_oph == ~0ULL) { if (ps.best_delta_eff < best_ps.best_delta_eff ||
(ps.best_delta_eff == best_ps.best_delta_eff &&
(score < best_score || (score == best_score && g_cur_r0.n_bfree > g_best_r0.n_bfree)))) { is_better = 1; } }
if (is_better) { found_any = 1;
best_score = score; if (meas_oph < best_meas_oph) best_meas_oph = meas_oph;
best_ps = ps; g_best_r0 = g_cur_r0; if (K_sat >= 256 && g_cfg_est_cost_th > 0ULL && best_meas_oph < ~0ULL) {
ops_add(OPCAT_P1, 8ULL, 0ULL); uint64_t cur_spent = g_ops_total.lo - p1_start_ops;
uint64_t th_early = (g_cfg_est_cost_th >> 1) + (g_cfg_est_cost_th >> 2);
uint64_t th_late = g_cfg_est_cost_th + (g_cfg_est_cost_th >> 3); if (!is_full_search || p1_bud == ~0ULL) {
if (best_ps.best_delta_eff <= 26 && best_meas_oph <= g_cfg_est_cost_th) { early_done = 1; break; }
} else if (cur_spent < (p1_bud >> 2)) {
if (best_ps.best_delta_eff <= 24 && best_meas_oph <= th_early) { early_done = 1; break; }
} else if (cur_spent < ((p1_bud >> 1) + (p1_bud >> 3))) {
if (best_ps.best_delta_eff <= 26 && best_meas_oph <= g_cfg_est_cost_th) { early_done = 1; break; }
} else if (cur_spent < p1_bud) {
if (best_ps.best_delta_eff <= 28 && best_meas_oph <= th_late) { early_done = 1; break; }
} else { if (best_meas_oph <= tail_oph_cap) { early_done = 1; break; } } } } } } } }
if (ctr_cursor) *ctr_cursor = ctr;
if (best_ps_out) *best_ps_out = best_ps;
if (!found_any || g_ops_limit_hit) return 0;
g_cur_r0 = g_best_r0; return phase2_build_base_nullspace(OPCAT_P1, 120); }
static int F_6cpC_step_ex(const uint64_t x_in[4], int demo_mode, int K_sat,
uint64_t B_anc, int max_anc_rot, uint64_t s_cap_ops, uint64_t x_out[4], uint8_t msg_out[271], uint8_t dig_out[32]) {
if (g_budget_exceeded) return 0;
canonicalize_md_mu_rref(); if (g_budget_exceeded) return 0;
U128 prev_step_stop = g_ops_step_stop;
U128 step_stop = (s_cap_ops == ~0ULL) ? g_ops_budget : u128_add64_sat(g_ops_total, s_cap_ops);
g_ops_step_stop = u128_min(step_stop, g_ops_budget); ops_refresh_limit(); uint64_t max_confl = g_cfg_max_confl;
uint64_t ctr_cursor = 1ULL; int found = 0; for (int rot = 0; rot < max_anc_rot && !found && !g_ops_limit_hit; rot++) {
g_cur_anc_rot = rot; if (rot > 0) g_stats.anc_rotations++;
ProbeSummary best_ps; g_in_f_step_rot0 = (rot == 0) ? 1 : 0;
int ok_sel = select_best_anchor_multitry(x_in, &ctr_cursor, K_sat, max_confl,
g_cfg_w2_bias_mode, g_ops_active_limit, &best_ps); g_in_f_step_rot0 = 0; if (!ok_sel) { break; }
PureRng rng; rng.s[0] = g_cur_r0.S1[0] ^ 0x243F6A8885A308D3ULL; rng.s[1] = g_cur_r0.S1[1] ^ 0x13198A2E03707344ULL;
rng.s[2] = g_cur_r0.S1[2] ^ 0xA4093822299F31D0ULL; rng.s[3] = g_cur_r0.S1[3] ^ 0x082EFA98EC4E6C89ULL;
if ((rng.s[0] | rng.s[1] | rng.s[2] | rng.s[3]) == 0ULL) rng.s[0] = 1ULL;
DfsTarget tgt; memset(&tgt, 0, sizeof(tgt)); tgt.demo_mode = demo_mode; if (demo_mode == 0) tgt.fam_hit_cap = VOW_FAM_HIT_CAP_FULL; int prev_gap = g_cfg_max_gap_filter;
g_cfg_max_gap_filter = (demo_mode == 1) ? 99 : compute_adaptive_gap_limit(best_ps.best_delta_eff);
int ok_p2 = phase2_scan_families(&rng, B_anc, g_ops_active_limit, &tgt, NULL); g_cfg_max_gap_filter = prev_gap;
if (ok_p2) { for (int l = 0; l < 4; l++) { uint64_t v = 0ULL;
int off = l << 3; for (int b = 0; b < 8; b++) v |= ((uint64_t)tgt.dig_hit[off + b]) << (b << 3);
x_out[l] = v; } if (msg_out) materialize_271B_msg(x_in, g_cur_r0.ctr, g_cur_r0.S1, tgt.A0_hit, msg_out);
if (dig_out) memcpy(dig_out, tgt.dig_hit, 32);
found = 1; } } if (!found && g_step_cap_hit && !g_budget_exceeded) g_stats.step_caps_hit++;
g_cur_anc_rot = 0; g_ops_step_stop = prev_step_stop; ops_refresh_limit(); return found; }
typedef struct { int demo_mode; int prefix_bits; uint64_t dt_thresh; int th_bits; uint64_t W_ckpt; uint64_t LRC_max;
uint64_t max_trails; int K_sat; uint64_t B_anc; int max_anc_rot; uint64_t s_cap_ops; U128 n_budget; } VowConfig;
static VowConfig vow_config_full(void) { VowConfig c; c.demo_mode = 0; c.prefix_bits = 256; c.dt_thresh = VOW_DT_FULL;
c.th_bits = (int)VOW_TH_BITS; c.W_ckpt = VOW_W_FULL; c.LRC_max = VOW_LRC_FULL; c.max_trails = (uint64_t)DP_SLOTS;
c.K_sat = VOW_K_SAT_FULL; c.B_anc = VOW_B_ANC_FULL; c.max_anc_rot = VOW_MAX_ANC_ROT; c.s_cap_ops = VOW_S_CAP_FULL;
c.n_budget.hi = VOW_N_BUDGET_FULL_HI; c.n_budget.lo = VOW_N_BUDGET_FULL_LO; return c; }
#ifndef FREESTANDING_BUILD
static VowConfig vow_config_demo_prefix(int prefix_bits) { if (prefix_bits < 8) prefix_bits = 8;
if (prefix_bits > 24) prefix_bits = 24;
VowConfig c; c.demo_mode = 1; c.prefix_bits = prefix_bits; c.dt_thresh = 1ULL; c.th_bits = 1; c.W_ckpt = 2ULL;
c.LRC_max = 128ULL; c.max_trails = 512ULL; c.K_sat = 4; c.B_anc = 512ULL; c.max_anc_rot = 4;
c.s_cap_ops = 5000000000ULL; c.n_budget.hi = 0ULL; c.n_budget.lo = 500000000000ULL; return c; }
#endif
static inline void vow_project_state(const uint64_t raw[4], int prefix_bits, uint64_t out[4]) {
if (prefix_bits >= 256) { out[0] = raw[0]; out[1] = raw[1]; out[2] = raw[2]; out[3] = raw[3];
} else { uint64_t mask = (1ULL << prefix_bits) - 1ULL;
uint64_t s = raw[0] & mask; out[0] = 0x202612106C704300ULL ^ s; out[1] = 0x9E3779B97F4A7C15ULL ^ (s << 21);
out[2] = 0x94D049BB133111EBULL ^ (s << 43); out[3] = 0x517CC1B727220A95ULL ^ (s << 11); }
ops_add(OPCAT_DP, 10ULL, 0ULL); }
static inline void vow_start_state(uint32_t trail_id, int prefix_bits, uint64_t out[4]) { uint64_t raw[4];
uint64_t tid = (uint64_t)trail_id; raw[0] = (0x202612105A000000ULL + tid) ^ g_dp_salt[0];
raw[1] = (0x9E3779B97F4A7C15ULL ^ (tid << 17)) ^ g_dp_salt[1];
raw[2] = (0x94D049BB133111EBULL ^ (tid << 33)) ^ g_dp_salt[2];
raw[3] = (0x517CC1B727220A95ULL ^ (tid << 7)) ^ g_dp_salt[3]; vow_project_state(raw, prefix_bits, out); }
static inline int vow_state_eq(const uint64_t a[4], const uint64_t b[4], int prefix_bits) {
ops_add(OPCAT_DP, 8ULL, 0ULL); if (prefix_bits >= 256) {
return (a[0] == b[0] && a[1] == b[1] && a[2] == b[2] && a[3] == b[3]); } uint64_t mask = (1ULL << prefix_bits) - 1ULL;
return ((a[0] ^ b[0]) & mask) == 0ULL; }
static void vow_mix_dp(const uint64_t x[4], uint64_t m[4]) { uint64_t st[25];
for (int i = 0; i < 25; i++) st[i] = 0ULL;
for (int i = 0; i < 4; i++) { st[i] = x[i];
st[4 + i] = g_dp_salt[i]; } st[8] = 0x2026121144504D58ULL; keccak_f1600_rounds(st, 0, 6);
for (int i = 0; i < 4; i++) m[i] = st[i];
ops_add(OPCAT_DP, C6_REF_OPS + 32ULL, 0ULL); }
static inline int vow_is_dp(const uint64_t x[4], const VowConfig *cfg) { uint64_t m[4]; vow_mix_dp(x, m);
ops_add(OPCAT_DP, 8ULL, 0ULL); if (cfg->prefix_bits >= 256) {
return ((m[2] & 3ULL) == 0ULL && m[1] < cfg->dt_thresh) ? 1 : 0; } uint64_t mask = (1ULL << cfg->th_bits) - 1ULL;
return ((m[0] & mask) < cfg->dt_thresh) ? 1 : 0; }
static inline uint32_t vow_dp_slot_index(const uint64_t x[4]) { uint64_t m[4]; vow_mix_dp(x, m);
ops_add(OPCAT_DP, 4ULL, 0ULL); return (uint32_t)(m[0] & 65535ULL); }
static inline uint64_t vow_dp_tag30(const uint64_t x[4], int prefix_bits) { uint64_t m[4]; (void)prefix_bits;
vow_mix_dp(x, m); return m[3] & VOW_TAG30_MASK; }
static inline uint64_t vow_dp_load48(uint32_t slot) { size_t off = ((size_t)slot << 2) + ((size_t)slot << 1);
const uint8_t *p = &g_dp_table[off]; return (uint64_t)p[0]
| ((uint64_t)p[1] << 8)
| ((uint64_t)p[2] << 16)
| ((uint64_t)p[3] << 24)
| ((uint64_t)p[4] << 32)
| ((uint64_t)p[5] << 40); }
static inline void vow_dp_store48(uint32_t slot, uint32_t trail_id, uint64_t tag30) {
uint64_t v = (1ULL << 47) | (((uint64_t)(trail_id & 0x1FFFFU)) << 30) | (tag30 & VOW_TAG30_MASK);
size_t off = ((size_t)slot << 2) + ((size_t)slot << 1); uint8_t *p = &g_dp_table[off]; p[0] = (uint8_t)(v & 0xFFULL);
p[1] = (uint8_t)((v >> 8) & 0xFFULL); p[2] = (uint8_t)((v >> 16) & 0xFFULL); p[3] = (uint8_t)((v >> 24) & 0xFFULL);
p[4] = (uint8_t)((v >> 32) & 0xFFULL); p[5] = (uint8_t)((v >> 40) & 0xFFULL); }
static int vow_step_once(const uint64_t x_in[4], const VowConfig *cfg,
uint64_t x_out[4], uint8_t msg_out[271], uint8_t dig_out[32]) { uint64_t raw_out[4];
if (!F_6cpC_step_ex(x_in, cfg->demo_mode, cfg->K_sat, cfg->B_anc, cfg->max_anc_rot,
cfg->s_cap_ops, raw_out, msg_out, dig_out)) { return 0; } vow_project_state(raw_out, cfg->prefix_bits, x_out);
return 1; }
static int run_vow_controller_seeded(const VowConfig *cfg, const uint64_t coins_run[4], const uint64_t coins_dp[4],
uint8_t m_a_out[271], uint8_t m_b_out[271], uint8_t d_a_out[32], uint8_t d_b_out[32],
uint64_t *evals_out, uint64_t *la_out, uint64_t *lb_out) { memset(g_dp_table, 0, sizeof(g_dp_table));
ops_add(OPCAT_INIT, (uint64_t)DP_WORDS << 2, (uint64_t)DP_WORDS); draw_fresh_random256(g_run_salt, coins_run);
draw_fresh_random256(g_dp_salt, coins_dp);
g_ops_budget = (cfg->prefix_bits >= 256) ? u128_sub64_zero(cfg->n_budget, VOW_BUDGET_GUARD_OPS) : cfg->n_budget;
g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL; ops_refresh_limit(); uint64_t evals = 0ULL;
uint32_t dp_filled = 0U; uint32_t dp_cap = (cfg->prefix_bits >= 256) ? VOW_M_CAP_FULL : (DP_SLOTS - 1U);
for (uint32_t tid = 1U; (uint64_t)tid <= cfg->max_trails && dp_filled < dp_cap && !g_budget_exceeded; tid++) {
uint64_t cur[4], nxt[4]; vow_start_state(tid, cfg->prefix_bits, cur);
for (int i = 0; i < 4; i++) g_vow_ckpt_x[0][i] = cur[i];
g_vow_ckpt_s[0] = 0ULL; uint32_t n_ckpt = 1U; uint64_t ckpt_rem = cfg->W_ckpt;
for (uint64_t len = 1ULL; len <= cfg->LRC_max && !g_budget_exceeded; len++) {
if (!vow_step_once(cur, cfg, nxt, NULL, NULL)) break;
evals++; for (int i = 0; i < 4; i++) cur[i] = nxt[i];
if (ckpt_rem > 0ULL) ckpt_rem--;
if (ckpt_rem == 0ULL) { ckpt_rem = cfg->W_ckpt;
if (n_ckpt < VOW_J_CKPT) { for (int i = 0; i < 4; i++) g_vow_ckpt_x[n_ckpt][i] = cur[i];
g_vow_ckpt_s[n_ckpt] = len; n_ckpt++; } } if (vow_is_dp(cur, cfg)) { uint32_t slot = vow_dp_slot_index(cur);
uint64_t tag30 = vow_dp_tag30(cur, cfg->prefix_bits);
for (uint32_t pr = 0U; pr < DP_SLOTS && !g_budget_exceeded; pr++) { ops_add(OPCAT_DP, 10ULL, 0ULL);
g_stats.dp_probes++; uint64_t entry = vow_dp_load48(slot); if ((entry & (1ULL << 47)) == 0ULL) {
if (dp_filled < dp_cap) { vow_dp_store48(slot, tid, tag30);
ops_add(OPCAT_DP, 10ULL, 0ULL); dp_filled++; g_stats.dp_inserts++; } break; } if ((entry & VOW_TAG30_MASK) == tag30) {
uint32_t tid_a = (uint32_t)((entry >> 30) & 0x1FFFFU); if (tid_a == tid) break;
if (tid_a != 0U) { uint64_t xa[4], xna[4];
vow_start_state(tid_a, cfg->prefix_bits, xa); uint64_t la = 0ULL; int matched_a = 0;
for (uint64_t s = 1ULL; s <= cfg->LRC_max && !g_budget_exceeded; s++) {
if (!vow_step_once(xa, cfg, xna, NULL, NULL)) break;
evals++; for (int i = 0; i < 4; i++) xa[i] = xna[i];
if (vow_state_eq(xa, cur, cfg->prefix_bits)) { la = s; matched_a = 1; break; } }
if (matched_a && !g_budget_exceeded) { uint64_t lb = len;
uint64_t target_a = (la > lb) ? (la - lb) : 0ULL; uint64_t target_b = (lb > la) ? (lb - la) : 0ULL;
uint64_t rem = (la < lb) ? la : lb; uint64_t xb[4], xnb[4]; uint32_t best_c = 0U;
for (uint32_t c = 0U; c < n_ckpt; c++) { if (g_vow_ckpt_s[c] <= target_b) best_c = c; }
for (int i = 0; i < 4; i++) xb[i] = g_vow_ckpt_x[best_c][i];
for (uint64_t s = g_vow_ckpt_s[best_c]; s < target_b && !g_budget_exceeded; s++) {
if (!vow_step_once(xb, cfg, xnb, NULL, NULL)) break;
evals++; for (int i = 0; i < 4; i++) xb[i] = xnb[i]; }
vow_start_state(tid_a, cfg->prefix_bits, xa); for (uint64_t s = 0ULL; s < target_a && !g_budget_exceeded; s++) {
if (!vow_step_once(xa, cfg, xna, NULL, NULL)) break;
evals++; for (int i = 0; i < 4; i++) xa[i] = xna[i]; }
if (!g_budget_exceeded && !vow_state_eq(xa, xb, cfg->prefix_bits)) {
for (uint64_t step = 0ULL; step <= rem && !g_budget_exceeded; step++) {
if (!vow_step_once(xa, cfg, xna, m_a_out, d_a_out)) break;
if (!vow_step_once(xb, cfg, xnb, m_b_out, d_b_out)) break;
evals += 2ULL; if (vow_state_eq(xna, xnb, cfg->prefix_bits)) { uint8_t chk_a[32], chk_b[32];
sha3_256_2block_271B_6r(m_a_out, chk_a); sha3_256_2block_271B_6r(m_b_out, chk_b);
int diff_m = (memcmp(m_a_out, m_b_out, 271) != 0); int match_a = (memcmp(chk_a, d_a_out, 32) == 0);
int match_b = (memcmp(chk_b, d_b_out, 32) == 0); int match_d = 1; if (cfg->prefix_bits >= 256) {
match_d = (memcmp(chk_a, chk_b, 32) == 0); } else { int nbits = cfg->prefix_bits;
int nbytes = nbits >> 3; for (int bi = 0; bi < nbytes; bi++) { if (chk_a[bi] != chk_b[bi]) { match_d = 0; break; } }
int rbits = nbits & 7; if (rbits) { uint8_t rmask = (uint8_t)((1U << rbits) - 1U);
if ((chk_a[nbytes] ^ chk_b[nbytes]) & rmask) match_d = 0; } }
ops_add(OPCAT_DP, 64ULL, 0ULL); if (diff_m && match_a && match_b && match_d) {
if (g_budget_exceeded || ops_check_ge(OPCAT_DP, cfg->n_budget)) { g_budget_exceeded = 1;
return 0; } if (evals_out) *evals_out = evals;
if (la_out) *la_out = la;
if (lb_out) *lb_out = lb;
return 1; } break; } for (int i = 0; i < 4; i++) { xa[i] = xna[i]; xb[i] = xnb[i]; } } }
break; } } } slot++; if (slot >= DP_SLOTS) slot = 0U; }
break; } } } if (evals_out) *evals_out = evals;
if (la_out) *la_out = 0ULL;
if (lb_out) *lb_out = 0ULL;
return 0; }
int sha3_r6_vow_solve(const uint64_t coins_run[4], const uint64_t coins_dp[4], uint8_t msg_a[271], uint8_t msg_b[271],
uint8_t dig_a[32], uint8_t dig_b[32]) { g_ops_total.lo = 0ULL; g_ops_total.hi = 0ULL; g_ops_budget.lo = ~0ULL;
g_ops_budget.hi = ~0ULL; g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL; ops_refresh_limit();
ops_add(OPCAT_INIT, (1ULL << 48) + 256ULL, 0ULL); solver_init(); VowConfig cfg = vow_config_full();
return run_vow_controller_seeded(&cfg, coins_run, coins_dp, msg_a, msg_b, dig_a, dig_b, NULL, NULL, NULL); }
#ifndef FREESTANDING_BUILD
/* ==================== 8. Host Verification, Witness Harvester & N=128 Benchmark Driver ==================== */
static double now_sec(void) { return (double)clock() / (double)CLOCKS_PER_SEC; }
static void print_hex(const uint8_t *buf, int len) { for (int i = 0; i < len; i++) printf("%02x", buf[i]); }
static int run_full_check(void) { solver_init(); int kat_ok = verify_nist_kat_24r();
uint64_t rs[4] = { 0x1122334455667788ULL, 0x99AABBCCDDEEFF00ULL, 0x243F6A8885A308D3ULL, 0x13198A2E03707344ULL };
for (int i = 0; i < 4; i++) g_run_salt[i] = rs[i];
g_ops_budget.lo = ~0ULL; g_ops_budget.hi = ~0ULL; g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL;
ops_refresh_limit();
uint64_t xin[4] = { 0x2026121200000001ULL, 0x9E3779B97F4A7C15ULL, 0x94D049BB133111EBULL, 0x517CC1B727220A95ULL };
uint64_t xscr[4] = { 0x2026121200000077ULL, 0xBF58476D1CE4E5B9ULL, 0x517CC1B727220A95ULL, 0x9E3779B97F4A7C15ULL };
uint64_t xo1[4], xo2[4], xos[4]; uint8_t m1[271], m2[271], ms[271], d1[32], d2[32], ds[32];
uint64_t prev_p1_bud = g_cfg_p1_budget_ops; g_cfg_p1_budget_ops = 12000000ULL; canonicalize_md_mu_rref();
uint64_t op_a0 = g_ops_total.lo; g_in_f_step_rot0 = 1; ProbeSummary ps_a, ps_b; uint64_t ctr_a = 1ULL, ctr_b = 1ULL;
int ok_pa = select_best_anchor_multitry(xin, &ctr_a, VOW_K_SAT_FULL, g_cfg_max_confl, g_cfg_w2_bias_mode, g_ops_active_limit, &ps_a);
g_in_f_step_rot0 = 0; uint64_t op_pa = g_ops_total.lo - op_a0; AnchorR0 best_a = g_cur_r0;
(void)F_6cpC_step_ex(xscr, 1, 8, 256ULL, 2, ~0ULL, xos, ms, ds); canonicalize_md_mu_rref();
uint64_t op_b0 = g_ops_total.lo; g_in_f_step_rot0 = 1;
int ok_pb = select_best_anchor_multitry(xin, &ctr_b, VOW_K_SAT_FULL, g_cfg_max_confl, g_cfg_w2_bias_mode, g_ops_active_limit, &ps_b);
g_in_f_step_rot0 = 0; uint64_t op_pb = g_ops_total.lo - op_b0; AnchorR0 best_b = g_cur_r0;
g_cfg_p1_budget_ops = prev_p1_bud; int ok1 = F_6cpC_step_ex(xin, 1, 8, 512ULL, 4, ~0ULL, xo1, m1, d1);
(void)F_6cpC_step_ex(xscr, 1, 8, 256ULL, 2, ~0ULL, xos, ms, ds);
int ok2 = F_6cpC_step_ex(xin, 1, 8, 512ULL, 4, ~0ULL, xo2, m2, d2);
int det_ok = (ok_pa == 1 && ok_pb == 1 && op_pa == op_pb && best_a.ctr == best_b.ctr && best_a.w0 == best_b.w0
&& ok1 == 1 && ok2 == 1 && memcmp(xo1, xo2, sizeof(xo1)) == 0
&& memcmp(m1, m2, 271) == 0 && memcmp(d1, d2, 32) == 0); int m1_bs_ok = 1; uint64_t m1_bs_hits = 0ULL;
for (uint64_t cb = 0ULL; cb < 8192ULL && m1_bs_ok; cb += 256ULL) { Vec256 pm_bs;
compute_m1_batch256(xin, cb, &pm_bs); for (int k = 0; k < 256; k++) { uint64_t s1_sc[25];
compute_m1_state(xin, cb | (uint64_t)k, s1_sc); int sc_ok = check_s1_cap_conds(s1_sc);
int bs_ok = (int)((pm_bs.w[k >> 6] >> (k & 63)) & 1ULL); if (sc_ok != bs_ok) { m1_bs_ok = 0; break; }
if (bs_ok) m1_bs_hits++; } }
if (!m1_bs_ok || m1_bs_hits == 0ULL) det_ok = 0;
uint64_t sc0 = g_stats.step_caps_hit; int ok_sc = F_6cpC_step_ex(xscr, 0, 64, 4096ULL, 4, 400000ULL, xos, ms, ds);
int scap_ok = (ok_sc == 0 && g_stats.step_caps_hit > sc0); VowConfig bcfg = vow_config_full(); bcfg.K_sat = 8;
bcfg.n_budget.hi = g_ops_total.hi; bcfg.n_budget.lo = g_ops_total.lo + VOW_BUDGET_GUARD_OPS + 1500000ULL;
if (bcfg.n_budget.lo < g_ops_total.lo) bcfg.n_budget.hi++;
uint64_t dp_c[4] = { 1ULL, 2ULL, 3ULL, 4ULL };
int ok_nb = run_vow_controller_seeded(&bcfg, rs, dp_c, m1, m2, d1, d2, NULL, NULL, NULL);
int nbud_ok = (ok_nb == 0 && g_budget_exceeded == 1 && u128_ge(bcfg.n_budget, g_ops_total));
g_ops_budget.lo = ~0ULL; g_ops_budget.hi = ~0ULL; g_ops_step_stop.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL;
ops_refresh_limit(); g_cfg_verify_oracle = 1; for (int si = 0; si < 2; si++) {
uint64_t sx[4] = { 0x20261212AA000000ULL ^ (uint64_t)si, 0x9E3779B97F4A7C15ULL, 0x94D049BB133111EBULL, 0x517CC1B727220A95ULL };
ProbeSummary ps; uint64_t ctr_cur = 1ULL;
if (select_best_anchor_multitry(sx, &ctr_cur, 64, g_cfg_max_confl, g_cfg_w2_bias_mode, g_ops_active_limit, &ps)) {
PureRng rng = {{ g_cur_r0.S1[0] ^ 0x243F6A8885A308D3ULL, g_cur_r0.S1[1] ^ 0x13198A2E03707344ULL,
g_cur_r0.S1[2] ^ 0xA4093822299F31D0ULL, g_cur_r0.S1[3] ^ 0x082EFA98EC4E6C89ULL }};
if ((rng.s[0] | rng.s[1] | rng.s[2] | rng.s[3]) == 0ULL) rng.s[0] = 1ULL;
DfsTarget tgt; memset(&tgt, 0, sizeof(tgt)); tgt.demo_mode = 2; tgt.hit_limit = 512ULL;
g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff);
phase2_scan_families(&rng, 512ULL, g_ops_active_limit, &tgt, NULL); g_cfg_max_gap_filter = 99; } }
g_cfg_verify_oracle = 0; uint64_t bad_tot = g_stats.bad_da2 + g_stats.bad_eq8 + g_stats.bad_r2_bs256;
printf("TRAIL_PARAMS: act=%d pas=%d db_vars=%d vars=%d cap_conds=%d md=%d mu=%d r1_eqs=%d polar0=%d\n",
g_n_act, g_n_pas, g_n_db_vars, g_n_vars, g_n_cap_conds, g_n_md, g_n_mu, g_n_r1_eqs, g_n_polar0);
printf("ORACLE_HITS : r01_hits=%llu r2_flushes=%llu bad=[da2=%llu eq8=%llu bs=%llu]\n",
(unsigned long long)g_stats.hg_r01_hits, (unsigned long long)g_stats.r2_bs256_flushes,
(unsigned long long)g_stats.bad_da2, (unsigned long long)g_stats.bad_eq8, (unsigned long long)g_stats.bad_r2_bs256);
printf("FULL_CHECK: kat=%d det=%d scap=%d nbud=%d bad=%llu\n",
kat_ok, det_ok, scap_ok, nbud_ok, (unsigned long long)bad_tot);
return (kat_ok && det_ok && scap_ok && nbud_ok && bad_tot == 0ULL) ? 0 : 1; }
static void run_bench(int n_seeds, int K_sat, uint64_t hit_limit, int seed_off,
int r0f_min, uint64_t est_cost_th, int n_try_pas, int pas_cosets, uint64_t max_confl, int verify_oracle,
const char *json_out) { solver_init(); g_cfg_use_p4_flats = 1; g_cfg_w2_bias_mode = 2;
g_cfg_verify_oracle = verify_oracle; g_cfg_r0f_min = r0f_min; g_cfg_est_cost_th = est_cost_th;
g_cfg_n_try_pas = n_try_pas; g_cfg_pas_cosets = pas_cosets; g_cfg_max_confl = max_confl;
g_ops_budget.hi = ~0ULL; g_ops_budget.lo = ~0ULL; g_ops_step_stop.hi = ~0ULL; g_ops_step_stop.lo = ~0ULL;
ops_refresh_limit();
uint64_t rs[4] = { 0x20261212A55AA55AULL, 0x243F6A8885A308D3ULL, 0x13198A2E03707344ULL, 0xA4093822299F31D0ULL };
for (int i = 0; i < 4; i++) g_run_salt[i] = rs[i];
printf("BENCH: N=%d off=%d K_sat=%d hit_lim=%llu R0f>=%d C_th=%llu try_pas=%d cosets=%d confl=%llu ver=%d\n",
n_seeds, seed_off, K_sat, (unsigned long long)hit_limit, r0f_min,
(unsigned long long)est_cost_th, n_try_pas, pas_cosets, (unsigned long long)max_confl, verify_oracle);
FILE *fp = NULL; if (json_out && json_out[0] && !(json_out[0] == '-' && json_out[1] == '\0')) {
fp = fopen(json_out, "w"); if (fp) { fprintf(fp, "{\n  \"engine\": \"sha3_r6_vow_v6.c\",\n");
fprintf(fp, "  \"n_seeds\": %d, \"seed_offset\": %d, \"K_sat\": %d, \"hit_limit\": %llu,\n",
n_seeds, seed_off, K_sat, (unsigned long long)hit_limit);
fprintf(fp, "  \"r0f_min\": %d, \"est_cost_th\": %llu, \"n_try_pas\": %d, \"pas_cosets\": %d, \"max_confl\": %llu, \"verify_oracle\": %d,\n",
r0f_min, (unsigned long long)est_cost_th, n_try_pas, pas_cosets, (unsigned long long)max_confl, verify_oracle);
fprintf(fp, "  \"seeds\": [\n"); } } double sum_oph = 0.0, sum_p1 = 0.0; int n_ok = 0; double t_all0 = now_sec();
for (int si = 0; si < n_seeds; si++) { uint64_t sid = (uint64_t)(seed_off + si);
uint64_t x[4] = { 0x20261212CC000000ULL ^ sid, 0x9E3779B97F4A7C15ULL ^ (sid << 17),
0x94D049BB133111EBULL ^ (sid << 33), 0x517CC1B727220A95ULL ^ (sid << 7)
}; SolverStats st0 = g_stats; uint64_t w0[OPCAT_MAX]; memcpy(w0, g_ops_w256_cat, sizeof(w0)); ProbeSummary ps;
uint64_t ctr_cur = 1ULL; uint64_t tot_p1_0 = g_ops_total.lo; double t0 = now_sec();
int ok_anc = select_best_anchor_multitry(x, &ctr_cur, K_sat, g_cfg_max_confl,
g_cfg_w2_bias_mode, g_ops_active_limit, &ps); double t1 = now_sec(); uint64_t p1_ops = g_ops_total.lo - tot_p1_0;
uint64_t p1_w256 = g_ops_w256_cat[OPCAT_P1] - w0[OPCAT_P1];
uint64_t d_sat = g_stats.r0_solves_sat - st0.r0_solves_sat;
uint64_t d_unsat = g_stats.r0_solves_unsat - st0.r0_solves_unsat; if (!ok_anc) {
printf("  seed %7llu: NO_ANCHOR (p1_ops=%llu)\n", (unsigned long long)sid, (unsigned long long)p1_ops); continue; }
SolverStats st1 = g_stats; uint64_t c1[OPCAT_MAX], w1[OPCAT_MAX]; memcpy(c1, g_ops_cat, sizeof(c1));
memcpy(w1, g_ops_w256_cat, sizeof(w1)); g_cfg_max_gap_filter = compute_adaptive_gap_limit(ps.best_delta_eff);
PureRng rng = {{ g_cur_r0.S1[0] ^ 0x243F6A8885A308D3ULL, g_cur_r0.S1[1] ^ 0x13198A2E03707344ULL,
g_cur_r0.S1[2] ^ 0xA4093822299F31D0ULL, g_cur_r0.S1[3] ^ 0x082EFA98EC4E6C89ULL }};
if ((rng.s[0] | rng.s[1] | rng.s[2] | rng.s[3]) == 0ULL) rng.s[0] = 1ULL;
DfsTarget tgt; memset(&tgt, 0, sizeof(tgt)); tgt.demo_mode = 2; tgt.hit_limit = hit_limit;
tgt.fam_hit_cap = g_cfg_bench_fam_cap; phase2_scan_families(&rng, 8192ULL, g_ops_active_limit, &tgt, NULL);
g_cfg_max_gap_filter = 99; double t2 = now_sec(); uint64_t dh = g_stats.hg_r01_hits - st1.hg_r01_hits;
uint64_t df = g_stats.hg_fams - st1.hg_fams; uint64_t df_pf = g_stats.hg_fams_pas_fail - st1.hg_fams_pas_fail;
uint64_t df_lb = g_stats.hg_fams_lin_bad - st1.hg_fams_lin_bad;
uint64_t df_gs = g_stats.hg_fams_gap_skip - st1.hg_fams_gap_skip;
uint64_t dn = g_stats.hg_dfs_nodes - st1.hg_dfs_nodes; uint64_t dl = g_stats.hg_leaves - st1.hg_leaves;
uint64_t r2f = g_stats.r2_bs256_flushes - st1.r2_bs256_flushes; uint64_t da3h = g_stats.r2_dA3_hits - st1.r2_dA3_hits;
uint64_t fam_ops = g_ops_cat[OPCAT_FAM] - c1[OPCAT_FAM]; uint64_t dfs_ops = g_ops_cat[OPCAT_DFS] - c1[OPCAT_DFS];
uint64_t leaf_ops = g_ops_cat[OPCAT_LEAF] - c1[OPCAT_LEAF]; uint64_t r2_ops = g_ops_cat[OPCAT_R2] - c1[OPCAT_R2];
uint64_t p2_ops = fam_ops + dfs_ops + leaf_ops + r2_ops;
uint64_t p2_w256 = (g_ops_w256_cat[OPCAT_FAM] - w1[OPCAT_FAM])
+ (g_ops_w256_cat[OPCAT_DFS] - w1[OPCAT_DFS])
+ (g_ops_w256_cat[OPCAT_LEAF] - w1[OPCAT_LEAF])
+ (g_ops_w256_cat[OPCAT_R2] - w1[OPCAT_R2]); double oph = dh ? ((double)p2_ops / (double)dh) : -1.0; if (dh > 0ULL) {
n_ok++; sum_oph += oph; sum_p1 += (double)p1_ops; }
printf("  seed %7llu: w0=%3d R0f=%3d Deff=%2d | fams=%4llu hits=%5llu dA3=%llu | ops/hit=%8.1f (fam=%.0f dfs=%.0f leaf=%.0f r2=%.0f) | P1=%.2fe12 (%.1fs) P2=%.1fs\n",
(unsigned long long)sid, g_cur_r0.w0, g_cur_r0.n_bfree, ps.best_delta_eff,
(unsigned long long)df, (unsigned long long)dh, (unsigned long long)da3h, oph,
dh ? (double)fam_ops / (double)dh : 0.0, dh ? (double)dfs_ops / (double)dh : 0.0,
dh ? (double)leaf_ops / (double)dh : 0.0, dh ? (double)r2_ops / (double)dh : 0.0,
(double)p1_ops * 1e-12, t1 - t0, t2 - t1); fflush(stdout); if (fp) {
fprintf(fp, "%s    {\"sid\": %llu, \"ctr\": %llu, \"w0\": %d, \"r0f\": %d, \"dw2\": %d, \"deff\": %d, "
"\"n_orig\": %d, \"n_red\": %d, \"nq\": %d, \"eqs_pas\": %d, \"est_cost\": %llu, "
"\"p1_ops\": %llu, \"p1_w256\": %llu, \"p1_sat\": %llu, \"p1_unsat\": %llu, \"p1_ms\": %.3f, "
"\"fams\": %llu, \"pas_fail\": %llu, \"lin_bad\": %llu, \"gap_skip\": %llu, \"nodes\": %llu, \"leaves\": %llu, "
"\"hits\": %llu, \"r2_flushes\": %llu, \"da3_hits\": %llu, "
"\"fam_ops\": %llu, \"dfs_ops\": %llu, \"leaf_ops\": %llu, \"r2_ops\": %llu, \"p2_ops\": %llu, \"p2_w256\": %llu, "
"\"ops_per_hit\": %.6f, \"p2_ms\": %.3f}", (si > 0) ? ",\n" : "",
(unsigned long long)sid, (unsigned long long)g_cur_r0.ctr,
g_cur_r0.w0, g_cur_r0.n_bfree, g_cur_r0.n_dead_w2, ps.best_delta_eff,
ps.best_n_orig, ps.best_n_red, ps.best_nq, ps.best_eqs_pas, (unsigned long long)ps.best_est_cost,
(unsigned long long)p1_ops, (unsigned long long)p1_w256,
(unsigned long long)d_sat, (unsigned long long)d_unsat, (t1 - t0) * 1000.0,
(unsigned long long)df, (unsigned long long)df_pf, (unsigned long long)df_lb, (unsigned long long)df_gs,
(unsigned long long)dn, (unsigned long long)dl,
(unsigned long long)dh, (unsigned long long)r2f, (unsigned long long)da3h,
(unsigned long long)fam_ops, (unsigned long long)dfs_ops, (unsigned long long)leaf_ops, (unsigned long long)r2_ops,
(unsigned long long)p2_ops, (unsigned long long)p2_w256, oph, (t2 - t1) * 1000.0); fflush(fp); } }
double mean_oph = n_ok ? (sum_oph / (double)n_ok) : 0.0; double mean_p1 = n_ok ? (sum_p1 / (double)n_ok) : 0.0;
double r23_mult = (double)(1ULL << (g_w2_rem_bits + 11)); double mean_step = mean_p1 + r23_mult * mean_oph;
printf("DEG2_STATS: lin_found=%llu hc_stripped=%llu deg2_unsat=%llu\n", (unsigned long long)g_stats.deg2_lin_found, (unsigned long long)g_stats.hc_quads_stripped, (unsigned long long)g_stats.deg2_unsat);
printf("DC_STATS  : dc_calls=%llu dc_flips=%llu dc_deff_gain=%llu (avg=%.2f/call)\n", (unsigned long long)g_stats.dc_calls, (unsigned long long)g_stats.dc_flips, (unsigned long long)g_stats.dc_deff_gain, g_stats.dc_calls ? (double)g_stats.dc_deff_gain / (double)g_stats.dc_calls : 0.0);
printf("ER2_STATS : eqs=%d af=%d flushes=%llu in=%llu out=%llu (pass=%.4f%%)\n", g_n_er2_eqs, g_n_er2_af, (unsigned long long)g_stats.er2_flushes, (unsigned long long)g_stats.er2_in_hits, (unsigned long long)g_stats.er2_out_hits, g_stats.er2_in_hits ? 100.0*(double)g_stats.er2_out_hits/(double)g_stats.er2_in_hits : 0.0);
printf("SUMMARY(w2_rem=%d polar0=%d pas=%d cap=%d): n_ok=%d/%d mean_p1=%.4e mean_oph=%.2f mean_step=%.6e bad=[%llu,%llu,%llu] wall=%.1fs\n",
g_w2_rem_bits, g_n_polar0, g_n_pas, g_n_cap_conds, n_ok, n_seeds, mean_p1, mean_oph, mean_step,
(unsigned long long)g_stats.bad_da2, (unsigned long long)g_stats.bad_eq8, (unsigned long long)g_stats.bad_r2_bs256,
now_sec() - t_all0); if (fp) {
fprintf(fp, "\n  ],\n  \"n_ok\": %d, \"mean_p1_ops\": %.6f, \"mean_ops_per_hit\": %.6f, \"mean_step_ops\": %.6f,\n",
n_ok, mean_p1, mean_oph, mean_step);
fprintf(fp, "  \"bad_da2\": %llu, \"bad_eq8\": %llu, \"bad_r2_bs256\": %llu\n}\n",
(unsigned long long)g_stats.bad_da2, (unsigned long long)g_stats.bad_eq8, (unsigned long long)g_stats.bad_r2_bs256);
fclose(fp); } }
int main(int argc, char **argv) { if (argc >= 2 && strcmp(argv[1], "--p1-bench") == 0) {
    int n_s1 = (argc >= 3) ? atoi(argv[2]) : 256;
    uint64_t seed = (argc >= 4) ? (uint64_t)strtoull(argv[3], NULL, 10) : 4269ULL;
    (void)0;
    solver_init(); canonicalize_md_mu_rref();
    uint64_t op0 = g_ops_cat[OPCAT_P1];
    int tot_sat = 0, tot_kept = 0, tried = 0;
    uint64_t xin[4] = { 0x2026122800000000ULL ^ seed, 0x9E3779B97F4A7C15ULL ^ (seed << 13), 0x94D049BB133111EBULL, 0x517CC1B727220A95ULL };
    for (uint64_t cb = 0; tried < n_s1 && cb < 2000000ULL; cb += 256ULL) {
        Vec256 pm; compute_m1_batch256(xin, cb, &pm);
        for (int pw = 0; pw < 4 && tried < n_s1; pw++) {
            uint64_t m = pm.w[pw];
            while (m && tried < n_s1) {
                int pb = pure_lsb64(m); m &= m - 1ULL;
                uint64_t ctr = cb | (uint64_t)((pw << 6) | pb); if (!ctr) continue;
                uint64_t S1[25]; compute_m1_state(xin, ctr, S1); if (!check_s1_cap_conds(S1)) continue;
                tried++; int nsat = 0;
                int nkept = phase1_solve_r0_batch(S1, ctr, 16384ULL, 2, 4, 340, 1, &nsat);
                tot_sat += nsat; tot_kept += nkept;
            }
        }
    }
    uint64_t dp1 = g_ops_cat[OPCAT_P1] - op0;
    printf("P1F(vmtf=%d bin=%d ord=%d md=%d mu=%d chi5i=%d): s1=%d sat=%d kept=%d p1_ops=%llu (%.2f M/s1) confl=%llu ops/c=%.1f | md=[p=%llu z=%llu e=%.1f] mu=[p=%llu z=%llu e=%.1f]\n",
        g_cfg_a5_vmtf, g_cfg_a5_bin, g_cfg_a5_order, g_cfg_md_mode, g_cfg_mu_mode, g_cfg_chi5_inc,
        tried, tot_sat, tot_kept, (unsigned long long)dp1, tried ? (double)dp1/tried*1e-6 : 0.0,
        (unsigned long long)g_p1_confl, g_p1_confl ? (double)dp1/(double)g_p1_confl : 0.0,
        (unsigned long long)g_md_piv_tot, (unsigned long long)g_md_piv_zero, g_md_piv_tot ? (double)g_md_elim_tot/g_md_piv_tot : 0.0,
        (unsigned long long)g_mu_piv_tot, (unsigned long long)g_mu_piv_zero, g_mu_piv_tot ? (double)g_mu_elim_tot/g_mu_piv_tot : 0.0);
    return 0;
}
if (argc >= 2 && strcmp(argv[1], "--kat") == 0) { solver_init();
int ok = verify_nist_kat_24r(); printf("KAT_24R: %s (act=%d pas=%d cap_conds=%d md=%d mu=%d r1_eqs=%d polar0=%d)\n",
ok ? "PASS" : "FAIL", g_n_act, g_n_pas, g_n_cap_conds, g_n_md, g_n_mu, g_n_r1_eqs, g_n_polar0); return ok ? 0 : 1; }
if (argc >= 2 && strcmp(argv[1], "--full-check") == 0) { return run_full_check(); }
if (argc >= 2 && strcmp(argv[1], "--demo-prefix") == 0) { int pbits = (argc >= 3) ? atoi(argv[2]) : 12;
uint64_t seed = (argc >= 4) ? (uint64_t)strtoull(argv[3], NULL, 10) : 20261212ULL; solver_init();
VowConfig cfg = vow_config_demo_prefix(pbits);
uint64_t cr[4] = { 0x20261212AA110000ULL ^ seed, 0x243F6A8885A308D3ULL ^ (seed << 9),
0x13198A2E03707344ULL, 0xA4093822299F31D0ULL };
uint64_t cd[4] = { 0x20261212BB220000ULL ^ seed, 0x9E3779B97F4A7C15ULL ^ (seed << 13),
0x94D049BB133111EBULL, 0x517CC1B727220A95ULL }; uint8_t ma[271], mb[271], da[32], db[32];
uint64_t evals = 0ULL, la = 0ULL, lb = 0ULL;
int ok = run_vow_controller_seeded(&cfg, cr, cd, ma, mb, da, db, &evals, &la, &lb);
printf("DEMO_PREFIX_%d: ok=%d evals=%llu la=%llu lb=%llu ops=%llu\n",
pbits, ok, (unsigned long long)evals, (unsigned long long)la, (unsigned long long)lb,
(unsigned long long)g_ops_total.lo); if (ok) { printf("M_A="); print_hex(ma, 271); printf("\n");
printf("M_B="); print_hex(mb, 271); printf("\n"); printf("D_A="); print_hex(da, 32);  printf("\n");
printf("D_B="); print_hex(db, 32);  printf("\n"); } return ok ? 0 : 1; }
if (argc >= 2 && (strcmp(argv[1], "--harvest-a3") == 0 || strcmp(argv[1], "--harvest-a4") == 0)) {
int is_a4 = (strcmp(argv[1], "--harvest-a4") == 0); int target_cnt = (argc >= 3) ? atoi(argv[2]) : 2;
uint64_t seed_off = (argc >= 4) ? (uint64_t)strtoull(argv[3], NULL, 10) : 9701000ULL;
int k_sat = (argc >= 5) ? atoi(argv[4]) : (is_a4 ? 8192 : 2048);
uint64_t b_anc = (argc >= 6) ? (uint64_t)strtoull(argv[5], NULL, 10) : (is_a4 ? 16384ULL : 4096ULL); solver_init();
uint64_t rs[4] = { 0x20261212778899AAULL, 0x243F6A8885A308D3ULL, 0x13198A2E03707344ULL, 0xA4093822299F31D0ULL };
for (int i = 0; i < 4; i++) g_run_salt[i] = rs[i];
int got = 0; for (uint64_t s = 0; got < target_cnt && s < 100000ULL; s++) { uint64_t sid = seed_off + s;
uint64_t xin[4] = { 0x20261212EE000000ULL ^ sid, 0x9E3779B97F4A7C15ULL ^ (sid << 17),
0x94D049BB133111EBULL ^ (sid << 33), 0x517CC1B727220A95ULL ^ (sid << 7) };
uint64_t xout[4]; uint8_t msg[271], dig[32];
int ok = F_6cpC_step_ex(xin, is_a4 ? 0 : 3, k_sat, b_anc, 1, ~0ULL, xout, msg, dig); if (ok) { got++;
printf("WITNESS_%s #%d (sid=%llu ctr=%llu r0f=%d):\n", is_a4 ? "4CP_A4" : "6CP_C_A3", got, (unsigned long long)sid,
(unsigned long long)g_cur_r0.ctr, g_cur_r0.n_bfree); printf("  MSG="); print_hex(msg, 271); printf("\n");
printf("  DIG="); print_hex(dig, 32);  printf("\n"); fflush(stdout); } } return (got >= target_cnt) ? 0 : 1; }
if (argc >= 2 && strcmp(argv[1], "--bench") == 0) { int n_seeds = (argc >= 3) ? atoi(argv[2]) : 128;
int K_sat = (argc >= 4) ? atoi(argv[3]) : VOW_K_SAT_FULL;
uint64_t hit_lim = (argc >= 5) ? (uint64_t)strtoull(argv[4], NULL, 10) : 16777216ULL;
int seed_off = (argc >= 6) ? atoi(argv[5]) : 9700000; int r0f_min = (argc >= 7) ? atoi(argv[6]) : VOW_R0F_MIN_FULL;
uint64_t c_th = (argc >= 8) ? (uint64_t)strtoull(argv[7], NULL, 10) : VOW_EST_COST_TH_FULL;
int n_try_pas = (argc >= 9) ? atoi(argv[8]) : 16; int pas_cosets = (argc >= 10) ? atoi(argv[9]) : 256;
uint64_t m_confl = (argc >= 11) ? (uint64_t)strtoull(argv[10], NULL, 10) : VOW_MAX_CONFL_FULL;
int ver_oracle = (argc >= 12) ? atoi(argv[11]) : 1; const char *j_out = (argc >= 13) ? argv[12] : NULL;
if (argc >= 14) g_cfg_p1_msol = atoi(argv[13]);
if (argc >= 15) g_cfg_fast_confl = (uint64_t)strtoull(argv[14], NULL, 10);
if (argc >= 16) g_cfg_p1_budget_ops = (uint64_t)strtoull(argv[15], NULL, 10);
if (argc >= 17) g_cfg_leaf_bits = atoi(argv[16]);
if (argc >= 18) g_cfg_nred_cap = atoi(argv[17]);
if (argc >= 19) g_cfg_w2rk_margin = atoi(argv[18]);
if (argc >= 20) g_cfg_use_deg2_null = atoi(argv[19]);
if (argc >= 21) g_cfg_dc_passes = atoi(argv[20]);
if (argc >= 22) g_cfg_dc_in_micro = atoi(argv[21]);
if (argc >= 23) g_cfg_use_early_r2 = atoi(argv[22]);
if (argc >= 24) g_cfg_fold_mode = atoi(argv[23]);
if (argc >= 25) g_cfg_bench_fam_cap = (uint64_t)strtoull(argv[24], NULL, 10);
g_cur_dc_best_w = 128;
run_bench(n_seeds, K_sat, hit_lim, seed_off, r0f_min, c_th, n_try_pas, pas_cosets, m_confl, ver_oracle, j_out);
printf("V6_DIAG(W=%d Wm=%d dc=%d cos=%d fcap=%llu efv=%d safe=%d fused=%d ra=%d dskip=%d vmtf=%d bin=%d ord=%d md=%d mu=%d chi5i=%d): safe_gen=%.2f linb_brk=%llu dc_s1=%llu dc_s2=%llu dc_ee=%llu f2q=[%llu/%llu] f1q=[%llu/%llu] ra_hit=%llu er2_inv=%llu dskip=%llu/%llu p1_calls=%llu p1_confl=%llu md_piv=%llu(z=%llu,e=%.1f) mu_piv=%llu(z=%llu,e=%.1f)\n",
    g_cur_dc_best_w, g_cfg_dc_w_micro, g_cfg_dc_passes, g_cfg_pas_cosets, (unsigned long long)g_cfg_bench_fam_cap, g_cfg_max_efv,
    g_cfg_v5_safe_cosets, g_cfg_v5_fused_2q, g_cfg_v5_cache_ra, g_cfg_v5_deadskip,
    g_cfg_a5_vmtf, g_cfg_a5_bin, g_cfg_a5_order, g_cfg_md_mode, g_cfg_mu_mode, g_cfg_chi5_inc,
    g_v5_safe_gen_cnt ? (double)g_v5_safe_gen_sum / (double)g_v5_safe_gen_cnt : 0.0,
    (unsigned long long)g_v5_sub_lin_bad_breaks,
    (unsigned long long)g_v5_dc_stage1_runs, (unsigned long long)g_v5_dc_stage2_runs, (unsigned long long)g_v5_dc_early_exit,
    (unsigned long long)g_v5_fused_2q_r0, (unsigned long long)g_v5_fused_2q_rn,
    (unsigned long long)g_v5_fused_1q_r0, (unsigned long long)g_v5_fused_1q_rn,
    (unsigned long long)g_v5_ra_cache_hits, (unsigned long long)g_v5_er2_inval,
    (unsigned long long)g_v5_dskip_cnt, (unsigned long long)g_v5_dskip_tot,
    (unsigned long long)g_p1_calls, (unsigned long long)g_p1_confl,
    (unsigned long long)g_md_piv_tot, (unsigned long long)g_md_piv_zero,
    g_md_piv_tot ? (double)g_md_elim_tot / (double)g_md_piv_tot : 0.0,
    (unsigned long long)g_mu_piv_tot, (unsigned long long)g_mu_piv_zero,
    g_mu_piv_tot ? (double)g_mu_elim_tot / (double)g_mu_piv_tot : 0.0);
printf("LEAF_FV_HIST:"); for (int i = 0; i < 16; i++) if (g_v5_leaf_fv_hist[i]) printf(" %d:%llu", i, (unsigned long long)g_v5_leaf_fv_hist[i]); printf("\n");
printf("WS_SIZES: p1=%zu p2=%zu m1=%zu union=%zu md_col=%zu\n",
    sizeof(Phase1SolverWS), sizeof(Phase2HalfGapWS), sizeof(M1Batch256WS), sizeof(g_ws),
    sizeof(g_md_col) + sizeof(g_md_col_wt));
return 0; } return run_full_check(); }
#endif
```
