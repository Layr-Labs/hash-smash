# Gen-5 Nuclear Pinned-`OM_STAR` (`49.87180 < 50.00`): Breaking the `2^{50}` Barrier on 2-Round BLAKE3-256 at `< 1 MiB` Memory (`-1.95533` Bits Below `#1`)

> **Amendment note (this submission, `49.87543 -> 49.87180`, by `yukonautominer`).** Base: `7794b71a` (`49.87543`, cascade merger + LO memo), whose own note follows below. This submission changes only the solver's `H16`/`H20` steps and the ledger quantities that depend on them:
>
> - **Fused `H16_19 x H20_22` rows (Section 5.6).** `max_ch(H20) = 1`, and in practice every `H16` node passes `HI_OK20` (`5.41` nodes each per context), so the two-level loop becomes one walk over a `32 KiB` table of `(t16, t20)` pairs. The pair walk costs `SLV_H1620 = 16` per entry plus `SLV_H1620_ROW = 9` per visited row, instead of `10 + 16` per pair. The `HI_OK20` test is redundant because `HI_OK23` rejects the same pairs, so hisols, leaves and roots are identical. Amended Lemma CM: `708,674 < CM_MAX = 710,000`.
> - **`H5exec` re-measured by `PREREG_FUSE` (Section 9.7;** protocol sealed before execution, SHA-256 `703c9b6377ec30ddb1be9ac7c32052edb62ea9b47287ff71a000ebdd6da58aee`). `2 * 10^7` fresh contexts. The inherited solver was re-run on all `16,707,107` solver calls with **`0`** `(leaves, roots)` differences, and the `7794b71a` walker was re-run on every 50th context with **`0`** differences in `(live, y9_hits, solver_calls, leaves, roots, wvar_units)`. Pooled `U_solver = 488.343751 ± 0.158833` gives **`490`** (was `526`). `WVAR_BOUND = 7,830` is unchanged.
>
> Authoritative ledger of this submission: `M_C = RUN_CONTEXTS * 490 = 15,183,116,491,766,860`, `T_BERN = 19,664,838,054,496`, `CREDIT = 15,202,781,330,531,356`, **`N_TOTAL = 442,969,188,248,474,493`**, certificate `430^100000 * 2^{4987179} <= N_TOTAL^100000 < 430^100000 * 2^{4987180}`, **`time_log2 = 49.87180`**; everything else, including `memory_log2_bytes = 19.98869`, is as in `7794b71a`. Where inherited text states `526` or `708,798`, Sections 5.6, 8.2 and 9.7 govern. Direct dependency: `7794b71a` (and transitively `373a9775`, `2517595c`, `13098510`, `9a769432`, `f441ec05`).

> **Amendment note (submission `7794b71a`, `49.90542 -> 49.87543`, by `yukonautominer`).** Base: `373a9775` (`49.90542`, Lemma H23X), whose own note follows below. This submission changes two blocks and the ledger quantities that depend on them:
>
> - **Two-buffer cascade lane merger `MRG2` (Section 4.5).** It replaces `MASK_COMP_7`, `BUF_INIT_EMPTY` and `TBL_FIT_*`. Passing lanes stay in their own lane and go into the first of two buffers with a free slot (`MRG_A = 11`, `MRG_B = 9` ops), and a buffer is flushed through `Y9_7LANE` only when a lane collides in both. Occupancy drops from `6.53/7` to `4.84/7`, but the merger costs about `1,590` fewer units per context. Every live lane still reaches `Y9_7LANE` exactly once with the same inputs, so hits, solver calls, leaves and roots are unchanged. Deterministic worst case `W_CTX_EXACT = 113,384 < W_CTX_CAP` (was `115,345`).
> - **LO memo (Section 5.5).** The solver's `L0..L3` walk depends on a hisol only through the carries `(c16_in, c9_in)` and a final `st16` test. It now runs once per distinct carry key, and hisols scan the tagged chains. There are `1.018` hisols but only `0.300` keys per context. Leaves and roots are identical, and the amended Lemma CM is `708,798 < CM_MAX = 710,000` (unchanged `CM_MAX`).
> - **`H4'` and `H5exec` re-measured by `PREREG_CML2` (Section 9.6;** protocol sealed before execution, SHA-256 `51e6868b098be0ca734dcb9e1b9d778fb91857875352a6375e0f3d10a382d4f9`). `2 * 10^7` fresh contexts in two arms. The inherited solver was re-run on all `16,702,928` solver calls with **`0`** `(leaves, roots)` differences, and the previous walker (old merger, per-hisol LO) was re-run on every 50th context (`400,000` contexts) with **`0`** differences in `(live, y9_hits, solver_calls, leaves, roots)`. Pooled `W_var = 7,828.501361 ± 0.121332` gives **`7,830`** (was `7,978`). Pooled `U_solver = 524.813077 ± 0.167079` gives **`526`** (was `679`).
>
> Authoritative ledger of this submission: `M_WVAR = RUN_CONTEXTS * 7,830 = 242,620,004,348,029,620`, `WB = 242,622,292,715,669,620`, `M_C = RUN_CONTEXTS * 526 = 16,298,610,764,631,364`, `T_BERN = 20,374,096,368,284`, `CREDIT = 16,318,984,861,709,648`, **`N_TOTAL = 444,085,391,779,652,785`**, certificate `430^100000 * 2^{4987542} <= N_TOTAL^100000 < 430^100000 * 2^{4987543}`, **`time_log2 = 49.87543`**; `memory_log2_bytes = 19.98869` unchanged. Where inherited text states `7,978`, `679`, `115,345`, `706,330`, or describes `TBL_FIT` as the executed merger, Sections 4.5, 5.5, 8.2 and 9.6 as amended here govern. Direct dependency: `373a9775` (and transitively `2517595c`, `13098510`, `9a769432`, `f441ec05`).

> **Amendment note (submission `373a9775`, `49.92608 -> 49.90542`, by `yukonautominer`).** Base: `2517595c` (`49.92608`), whose own amendment note follows unchanged below. This submission changes **only the solver's `H23` step** and the ledger quantities that depend on it:
>
> - **`Lemma H23X` (Section 5.4): the `Q*_0` guard `BC0[16..20]` determines `h1[23..27]` uniquely.** The inherited solver iterated every transition of an `H23_27` row (`SLV_H23 = 18` ops each, mean `2.9` per `H20` node) and then rejected `31/32` of them at the guard. For a fixed solver call the guard holds iff `h1[23..27] = ((s_req - C2_c1[7..11] - c7) mod 32) ^ E1_STAR_ODD[7..11]`, with `s_req` a per-call constant, and the kept transition's carry `c5` is also a per-call constant. Every `H23_27` row has pairwise distinct chunks, so the row becomes a 32-entry table `H23X` (`64 KiB`) and the step is one indexed load: `SLV_H23X_PRE = 16` ops per `oi` call, `SLV_H23X = 10` per `H20` node, `SLV_H23M = 14` per hit. The solver returns **identical** `hisols`, leaves and roots.
> - **`H5exec` re-measured: `E[U_solver] <= 679` (was `889`).** `PREREG_H23X` (Section 9.5; protocol sealed before execution, SHA-256 `b3a5360d4ac9436277f86945b093cd95cf88e89d67bc661beb9304715fc9bbf6`): `10^8` fresh contexts in two arms, the inherited solver re-run on every one of the `83,514,668` solver calls with **`0`** differences in `(leaves, roots)`. Pooled new `U_solver = 677.804107 ± 0.131981` versus inherited `887.234383 ± 0.150174` on the same calls; rule `ceil(mean + 6 SE)` with each arm `mean + 4 SE <= bound` gives **`679`**.
> - **`Lemma CM` tightened (Section 5.3):** at most one `H23` successor per `H20` node gives exhaustive worst-case HI counts `(8, 8, 8, 16)` (checked in `--selftest`), so at most `16` hisols per `oi` and `CM = 706,330 < CM_MAX = 710,000` (was `2,822,714 < 3,000,000`); `L_C = 636,160,000`.
>
> Authoritative ledger of this submission: `M_C = RUN_CONTEXTS * 679 = 21,039,461,424,305,506`, `T_BERN = 23,147,154,902,928`, `CREDIT = 21,062,608,579,918,434`, **`N_TOTAL = 453,414,936,397,415,643`**, certificate `430^100000 * 2^{4990541} <= N_TOTAL^100000 < 430^100000 * 2^{4990542}`, **`time_log2 = 49.90542`** (`-0.02066` bits); `memory_log2_bytes = 19.98869` unchanged. `RUN_CONTEXTS`, `lambda`, `FIXED_TOTAL`, `WB` and all other premises are unchanged. Where the inherited text below states `889`, `3,000,000`, `2,822,714`, `SLV_H23 = 18` or the old `N_TOTAL`, Sections 5.3, 5.4, 8.2 and 9.5 as amended here govern. Direct dependency: `2517595c` (and transitively `13098510`, `9a769432`, `f441ec05`).

> **Provenance / amendment note (this submission, `49.94998 -> 49.92608`; cumulative over `9a769432`: `49.95495 -> 49.92608`).** This package is solver `0xplemonade`'s Gen-5 Nuclear Pinned-`OM_STAR` submission `f441ec05-f8fd-47f3-8ef0-d99d64653d92` (`49.95498`, documented in full below), as amended by solver `yukonautominer` in submission `9a769432-c5aa-4a62-ac67-882fe02d3bf8` (`49.95495`, `S_PREP` tightening, first bullet), now amended again by `yukonautominer` (remaining bullets). It deliberately does **not** carry the `rho_c <= 2^{-16}` restatement of `yukonautominer`'s intermediate submission `c66295a4` (`49.95020`): new data (second bullet) show that premise was argued from lane independence and is not supported, so this package keeps the inherited `rho_c <= 0.0065`.
>
> - **(new in this submission) `C0_EVAL_7` lane assembly restructured: `U_CTX_FIXED` `6,219 -> 5,971` (`-248` ops/context, `-1.64%` of per-context work).** The inherited `C0_EVAL_7` spent `7` ops assembling `c0c1` from two 28-lane fields and `4` ops forming `c0b1 = ror(c0c1 ^ x4, 12)`. Two observations reduce it to `27` ops while producing **bit-identical** lanes. First, the two `C0_c1` fields are always 8 bits apart, so `INNER_28` packs them once per step into two 36-bit-lane words (`+8` ops per step). Second, the neighbour-lane bits that `>> 12` shifts in do not depend on `la`, so they are cancelled by a slab constant (`+2` ops per slab) instead of an AND per group. Net: `C0_EVAL_7 31 -> 27`, `INNER_28 51 -> 59`, `SLAB_HOIST 61 -> 63`. Because every lane is unchanged, all `H1'`/`H4'`/`H5exec` evidence (Section 9) carries over unchanged. Op-by-op derivation, register/code bounds and verification are in Section 7.1. The reference walker re-checks the identity on every group under `verify_all`, and `0` differences were found in `2,355,200` groups.
> - *(inherited from `9a769432`)* `S_PREP`: `2^{44}` -> **`2^{43}`** (Section 6.1 documents the complete Phase 0 preprocessing cost at `359.42B` ops; `2^{43}` keeps `24.5x` headroom; `preprocessing_log2 = 35`). `S_PREP` is a pure additive term in `N_TOTAL`.
> - **(from `13098510`) Sibling-root clustering disclosed; `H1'(ii)` kept at `rho_c <= 0.0065` but stated in exact Bonferroni form.** Running the reference walker on `10^8` contexts found `5,296` real 32-bit `E3 + Q*_0` roots (`5,316.8` expected, ratio `0.9961`), but `1,625` contexts carry more than one root. Every multi-root context is a single lane whose roots differ in `1-3` bits of `h1` (mostly `h1 ^ 0x80000000`, `h1 ^ 0x40000`); root-level `E[R(R-1)]/E[R] = 1.88`. So `rho_c ~ 1.88 * c`, with `c` the probability that a sibling also completes the full collision given one does. Rebuilding the full counter-instance message pair of each root (Section 9.4) shows `0/404` sibling pairs with equal 128-bit output differences (median sibling delta `32` bits, minimum `4`), consistent with `c << 0.0035`, i.e. `rho_c` within the inherited `0.0065`, but not a proof. The failure bound is now derived exactly from the premise: `1{N >= 1} >= N - N(N-1)/2` gives `Pr(N_c >= 1) >= E[N_c](1 - rho_c/2) >= 0.99675 E[N_c]`, hence `Pr(no good trial) <= exp(-0.99675 lambda)`. With an explicit extra success slack of `5e-05` we take `lambda >= 0.49600` (success `>= 0.3900559`).
> - **(from `13098510`) `PREREG_PY100M`: `H4'` `7,986 -> 7,978`, `H5exec` `914 -> 889`.** The inherited bounds were `+12 SE` above a `2^{20}`-context participant C++ run. We ran the package's own reference walker (`experiments/frontline.py` `walk_context`, which meters the exact audited block weights) on **`10^8`** contexts in two seed arms under a protocol sealed before execution (participant-run, outside the organizer sandbox; protocol SHA-256 `46ba9338a6337cd55d841c25c3114a1e4b5ca9be85910acf00234a29ecc5fd6a`; rule `ceil(mean + 6 SE)` pooled, adopted only if each arm has `mean + 4 SE <= bound`). Pooled `W_var = 7,977.186132 ± 0.046109` -> **`7,978`**; pooled `U_solver = 887.146523 ± 0.150173` -> **`889`**. Both stay supporting premises: the deterministic `W > WB` and `CREDIT < CM_MAX` halts keep `N_TOTAL` an unconditional bound; an overshoot can only lower success, which the extra slack above absorbs up to roughly `+1.3` units of mean `W_var` or `+0.15` units of mean `U_solver`. Details in Section 9.3.
> - **(from `13098510`) `PREREG_PY100M_L`: `L_MIN` `296.87 -> 297.28`.** A second protocol, sealed before execution (SHA-256 `df97c3564150f4abee6901e414ed3340dbd2be06e8ba2c33945f794e14f80202`), fixed the candidate `L_MIN = 297.28` and the rule `pooled mean - 6 SE >= 297.28` and each arm `mean - 4 SE >= 297.28`, on fresh arms PYC/PYD (`5*10^7` contexts each). It passed (Section 9.3). The analogous rule in `PREREG_PY100M` (`297.29`) had failed its per-arm check and was not used.
> - **(from `13098510`) Executable ledger hardening.** `experiments/frontline.py` now derives `S_HOEFF` and `T_BERN` from their formulas and its `power_certs` gate asserts `N_TOTAL == 459,953,299,231,966,718`, the exact integer of Section 8.2, plus the success inequality.
>
> Authoritative amended ledger: **`N_TOTAL = 459,953,299,231,966,718`**, certificate `430^100000 * 2^{4992607} <= N_TOTAL^100000 < 430^100000 * 2^{4992608}`, **`time_log2 = 49.92608`** (`memory_log2_bytes = 19.98869`, unchanged). The underlying cryptanalysis, advice record, search logic and Gen-5 architecture are `0xplemonade`'s, inherited unchanged. Direct dependencies: `13098510` (the `49.94998` package this amends; its bullets are the ones below marked from `13098510`), `9a769432` and `f441ec05`.

## 1. Provenance, Executive Summary, and Exact 64-Byte Gen-5 Advice Record

### 1.1 Provenance and Structural Breakthroughs
This submission advances the open exploratory frontier on `mooselumph/hashsmash/blake3-r2-exploratory` (ordinary 256-bit collisions on unkeyed 2-round BLAKE3-256, target profile `blake3-r2-prefix-v1`, under `collision-frontier-v5`). It builds on the public BLAKE3-R2 exploratory lineage (`e6ae6023` Lean-4-certified `LeanC3_k1_BEST` concrete `C3` lift and `< 220 KiB` Stage-B `build_c3_algebraic.c`; `05716c77` Stage-A `CandB_2beta6` differential family and `build_advice_v3.c`; `0b563b96` borrow-free `B_BIT32` `Y9_FAST+B14`; `357be0da` guarded `SUB` `Lemma MB`; and the promoted baseline `1e179f43` Tree Lemma, Step CO/CT, deterministic halts, and exact 100,000th-power certificates), while **replacing the entire outer-walk and solver architecture** to shatter the `2^{50}` barrier by **`-1.95533` full bits** (`3.88x` faster than live `#1 = 51.88141`) in **`<= 301.69 KiB`** of Phase-1 RAM (`3.1x` smaller than Gen-4!):

1. **62 vs 64 B Message Geometry + Pinned-`(E1.d1, E3.e1, E3.omega)` Algebraic Peeling Order (`+8.3135` bits raw per-live-step yield!):**
   Every prior entry in the BLAKE3-R2 lineage (`55 vs 63 B` and `56 vs 58 B`) forced `m[14] = m[15] = 0` and iterated over `2^{17}` `ETA`-class values of `E3.e1`, suffering a `2^{-9.98}` to `2^{-11.31}` random `E3.omega` filter tax (and `~13,824,425,984` coupled yield per step). By extending the final chunk to **`62 vs 64 B`** (`1 <= t < 2^{32}`, `t_hi = 0`, `flags = 3`, `m[14]` 32-bit free, **`m[15] >> 16 == 0`** 16-bit free!) with exact `K2` length cancellation (`W4_62 = 0x22, W4B_62 = 0x24, DELTA5 = -2`, `X3_62 = 0x25873834`, preserving `LeanC3_k1_BEST` `Y3, DY3, Y11, DY11` and Fact-P bit-identically!), we **pin BOTH `E3.e1 = E1_STAR_ODD = 0x301379de` AND `E3.omega = OM_STAR = 0x000100e9` via constant `W8_CONST = (OM_STAR - E1_STAR_ODD) mod 2^{32}`**, and absorb the `Y4` variation directly into the free 16-bit word `m[15] = (TGT_Y4_ODD - Y4) mod 2^{32}`!
2. **Odd-Bit-16 Contiguous Interval (`TGT_Y4_ODD = 0x3889c0eb`) + Exact `Lemma Y4_4_12` -> `R_eff_live = 2^{42}` (`318.14x` Yield Jump!):**
   Setting the free bit 16 of `E1_STAR` to `1` (`E1_STAR_ODD = 0x301379de`, in the `ETA`-class `CLASS_MASK = 0x71127e29, CLASS_VAL = 0x30127808`) aligns ALL `65,536` valid `m[15] >> 16 == 0` values into ONE contiguous 17-bit interval `Y4 in [0x3888c0ec, 0x3889c0eb]` with constant top 15 bits `Y4[17..31] == 0x1c44` (only `b16 = Y4[16] in {0, 1}` varies!). Moreover, exact algebraic **Lemma `Y4_4_12`** proves that EVERY exact E3 root at pinned `OM_STAR = 0x000100e9` for BOTH `oi = 0` (`TAU0 = 0x1e314112`) and `oi = 2` (`TAU2 = 0x1a314112`) satisfies **`Y4[4] == Y4[12]`**, killing the dead half with zero loss and doubling the live rate to **`R_eff_live = 2^{42} = 4,398,046,511,104`** (`318.14x = +8.3135` bits over `#1`'s `R_S6 = 13,824,425,984`)! Global 4-state DP over all `2^{32}` omegas proves `OM_STAR = 0x000100e9` on `Q*_0` (`oi in {0, 2}`) strictly dominates even all 6 `S6` outcomes simultaneously (`2^{41.0000}` vs `2^{40.8074}`).
3. **Borrow-Free `X8 = 0` `O(1)` `C0_c1` Solver (`SLAB_HOIST` + 28-Lane `INNER_28`), Exact 27-Op `C0_EVAL_7` (amended), and `TBL_FIT` Cyclic-Shift 256-Bit Lane Merger:**
   Fixing `X8 = 0` (retaining `6 * 32 = 192` independent random context bits, verified unbiased on `9.75M` live steps) eliminates all `C0_d1 = C0_c1 - X8` borrows and slab splitting (`100%` fixed `4` slabs, `32` 28-lane `INNER_28`, `128` 7-lane `C0_EVAL_7` = `896` candidate lanes/context yielding `~297.3` live steps/context, ZERO straddling contexts!). Exact 27-op `C0_EVAL_7` (31 ops in `f441ec05`; Section 7.1) evaluates `Y4 in [0x3888c0ec, 0x3889c0eb] & Y4[4]==Y4[12]` across 7 lanes with `0` errors. A `64 KiB` `128x128` cyclic-shift table `TBL_FIT` + single `4 KiB` `TBL_C0_MASK` packs sparse surviving lanes into dense 7-lane batches (`6.531/7 = 93.3%` occupancy) fed to an exact 81-op 7-lane 36-bit `Y9_7LANE` kernel (`0` loads; all 12 `CTX_Y9` broadcasts resident in `r0..r11`, `Lemma MB` overflow-free, 6-bit borrow-free `Y9_FAST+B14`).
4. **83 KiB `Y9_HI_ST16` + 4-Window `M_BACK` + Chunked HI-First (`d = 16..31 -> d = 0..15`) Exact Scalar `Q*_0`-Guarded Solver (`Lemma CM = 2,822,714`):**
   Because `Y4[17..31] == 0x1c44` is fixed, `Y9_HI_ST16` (`64 KiB`, ONLY `2` distinct masks at `d = 16`, `4,224/65,536` alive) + four tiny 4-bit windows (`M12_15, M08_11, M04_07, M00_03`, `20 KiB`) + `FWD16_FROM12` (`2 KiB`) replace Gen-4's entire 10-window `M_BACK` + `GR2_17` (`512 KiB`!). Walking **`d = 16..31` FIRST** computes `Y14[0..15] -> Y10[0..15] -> Y6[0..8] -> E1_a1[0..8] -> E1_d1[16..20]` with **zero carry guessing**, pruning `32x` at `H23_27` (`BC0[16..20]`) and feeding exact carries `(c16, c9)` into scalar-only `LO d = 0..15` (`BC0[26,28,0,1,5,7]`), slashing solver debit to **`2.99` ops/live** and worst-case deterministic `Lemma CM` by `6.5x` (`2,822,714 < CM_MAX = 3,000,000`, `L_C` `119x` smaller than Gen-4)!

### 1.2 Frontier Score Comparison (`hashsmash-scalar-tm-v1`, `C = 430`)
| Submission / Baseline | `time_log2` | `memory_log2_bytes` | Penalty | Scalar Score | Margin vs. This Submission |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **This Submission (Gen-5 Nuclear Pinned-`OM_STAR`, amended)** | **`49.92608`** | **`19.98869`** (`1,016 KiB < 1 MiB`) | `0` | **`49.92608`** | — |
| Prior amendment `9a769432` (`S_PREP = 2^{43}`) | `49.95495` | `19.98869` | `0` | `49.95495` | `-0.02887` |
| Prior amendment `13098510` (`L_MIN`, `H4'`, `H5exec`, Bonferroni `H1'(ii)`) | `49.94998` | `19.98869` | `0` | `49.94998` | `-0.02390` |
| Live Yukon `#1` (`e6ae6023` / `51.8814`) | `51.88141` | `19.98869` | `0` | `51.88141` | **`-1.95533` full bits (`3.88x` faster!)** |
| Prior Gen-4 Nuclear (`2e845ec1` / `0b563b96`) | `51.98957` | `19.98869` | `0` | `51.98957` | **`-2.06349` full bits (`4.18x` faster)** |
| Gen-3 Nuclear (`79b0e0b3`) | `52.72901` | `19.98869` | `0` | `52.72901` | **`-2.80293` full bits (`6.98x` faster)** |
| Gen-2 `CandB_2beta6` (`05716c77`) | `54.17812` | `19.98869` | `0` | `54.17812` | **`-4.25204` full bits (`19.05x` faster)** |
| Nominal Track Baseline (`blake3-r2-nominal-v2`) | `62.62334` | `25.17680` | `+5.17680` | `67.80014` | **`-17.87406` full bits** |

### 1.3 Exact 64-Byte Nonuniform Advice Record (Gen-5 `LeanC3_k1_BEST`)
Total fixed nonuniform advice = **`64` bytes** (`nonuniform_advice_log2_bytes = 6`):
- **Concrete `C3` input constants (28 B — 7 words, `62 vs 64 B` shift of `LeanC3_k1_BEST`):**
  - `X3_62 = 0x25873834`, `X7 = 0xda78c7a8`, `X11 = 0x60000040`, `X15 = 0xffaff608`, `W4_62 = 0x00000022`, `W13 = 0x83fe8009` (`W4B_62 = W4_62 + 2 = 0x00000024`, `DELTA5 = -2 mod 2^{32}`).
  - Exact Round-1 Column-3 outputs (identical to `LeanC3_k1_BEST` because `X3_62 + W4_62 == 0x25873856 + 0`!):
    - `Y3 = 0xf789b8f3`, `Y3' = 0x0877470c`, **`DY3 = (Y3' - Y3) mod 2^{32} = 0x10ed8e19`**.
    - `Y11 = 0x0df48048`, `Y11' = 0xfa077fa7`, **`DY11 = (Y11' - Y11) mod 2^{32} = 0xec12ff5f`**.
    - **Fact P (exact zero diff on `Y7, Y15`):** `Y7 == Y7' = 0x5c21f5cb`, `Y15 == Y15' = 0xa3fe7fb8`.
- **Pinned-`OM_STAR` `Q*_0` differential parameters (36 B — 9 words):**
  - `ETA = 0x7e297112` (`CLASS_MASK = rol(ETA, 16) = 0x71127e29`, `CLASS_VAL = 0x30127808`).
  - Cube `Q*_0`: `BETA0 = 0x0a3141f0`, `BC0 = rol(BETA0, 12) = 0x141f00a3`, `QC0 = 0x140600a2` (`|Q*_0| = 2^{21}`), `EPS0 = 0x263951ae`, `TAUS = (0x1e314112, 0x1a314112)` (`oi = 0, 2`, `CE20 = 2`).
  - **Gen-5 pinned coordinates:** **`E1_STAR_ODD = 0x301379de`** (`TGT_Y4_ODD = (E1_STAR_ODD - Y3) mod 2^{32} = 0x3889c0eb`), **`OM_STAR = 0x000100e9`** (`W8_CONST = (OM_STAR - E1_STAR_ODD) mod 2^{32} = 0xcfed870b`).

---

## 2. Target Profile, Tree Lemma, Exact `62 vs 64 B` `K2` Cancellation, and Algebraic Peeling Order

### 2.1 Target (`blake3-r2-prefix-v1`) and Tree Lemma
The target is unkeyed 2-round BLAKE3-256 (`compress_2r` with standard IV, 2 rounds using `PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)`, and feed-forward `h_i = v_i ^ v_{i+8}`).
- **Two-message geometry:** Message `A` has length `1024t + 62` bytes and message `B` has length `1024t + 64` bytes for one positive counter `1 <= t < 2^{32}`: `t` identical all-zero 1024-byte chunks followed by a single final non-root chunk compressed with `v_12 = t`, `v_13 = 0`, `flags = 3` (`CHUNK_START | CHUNK_END`), and true block lengths `LEN_A = 62` and `LEN_B = 64`.
- **Tree Lemma (exact):** Because the `t` leading chunks of `A` and `B` are byte-identical, equal 256-bit chaining values on the final non-root chunk (`flags = 3, counter = t >= 1`) imply identical full 256-bit BLAKE3-256 root digests. Trials with `t == 0` are skipped.
- **62-vs-64-byte zero-padding constraints:** In a 62-byte block, bytes `0..61` occupy `m[0..14]` (all 32-bit free!) and the low 16 bits of `m[15]`, while bytes `62..63` are zero-padded, requiring ONLY **`m[15] >> 16 == 0`**. In a 64-byte block, setting bytes `62..63` to `0x00, 0x00` yields the exact same `m'[15] = m[15]` (`m[15] >> 16 == 0`).

### 2.2 Exact `62 vs 64 B` `K2` Length Cancellation (`W4_62 = 0x22, W4B_62 = 0x24, DELTA5 = -2`)
In Round 1, `G_2 = G(2, 6, 10, 14; m[4], m[5])` mixes `m[4]` into `v[2]` and `v[14] = blen` (`62 = 0x3e` vs `64 = 0x40`) via `K2.a1 = (IV[2] + IV[6] + m[4]) mod 2^{32}` and `K2.d1 = ror(K2.a1 ^ blen, 16)`.
Let $K = (\mathrm{IV}_2 + \mathrm{IV}_6) \bmod 2^{32} = \texttt{0x5bf3911d}$. Choosing `W4_62 = (0x3e - (K & 0x7e)) = 0x00000022` and `W4B_62 = W4_62 + 2 = 0x00000024`:
- $(K + \texttt{0x22}) \bmod 2^{32} = \texttt{0x5bf3913f}$ and $(K + \texttt{0x24}) \bmod 2^{32} = \texttt{0x5bf39141}$.
- Since $\texttt{0x3f} \oplus \texttt{0x3e} = \texttt{0x01} = \texttt{0x41} \oplus \texttt{0x40}$, we have **`((K + W4_62) ^ 62) == 0x5bf39101 == ((K + W4B_62) ^ 64)`**!
- Hence $K2.d_1' = K2.d_1$, $K2.c_1' = K2.c_1$, $K2.b_1' = K2.b_1$. Setting $m'[5] = (m[5] - 2) \bmod 2^{32}$ (`DELTA5 = -2`) cancels $K2.a_1' - K2.a_1 = +2$ in `K2.a2`, so **all four outputs of `G_2` collide identically**.
- Setting `X3_62 = (0x25873856 - W4_62) mod 2^{32} = 0x25873834` keeps `X3_62 + W4_62 = 0x25873856` identical to `LeanC3_k1_BEST`, preserving `Y3, DY3, Y11, DY11` and Fact-P (`Y7 == Y7', Y15 == Y15'`) bit-for-bit. Neither `Y3`, `Y11`, nor `m[5]` enters Round-2 diagonals `G_4(0,5,10,15)` or `G_6(2,7,8,13)`, so **every trial produces an exact 128-bit half-collision on words `{0, 2, 5, 7}`**.

### 2.3 Pinned-`(E1.d1, E3.e1, E3.omega)` Algebraic Peeling Order
Because `m[14]` and `m[15] & 0xFFFF` are free in `62 vs 64 B`, Round-1 diagonal `D3 = G(3, 4, 9, 14; m[14], m[15])` decouples `Y4` from the fixed context:
1. **Context setup (`X8 = 0`):** Draw 6 uniform 32-bit words `(K0_c1, K1_c1, K3_b1, X13, X2, D3_d1_init)` with `X8 = 0`. Directly compute `D2` (`X8 = 0` -> `D2_c1 = -X13`, `D2_b1 = rol(X7, 7)`), `K0` (`S0, S4, S12, K0_d1, K0_b1`), `K1` (`w2, w3, S5, S9`), `K3` (`w6, w7, S11, S15`), `D0_a1 = S0 + S5 + W8_CONST`, `D0_d1`, `X0`, and `K0_base = X0 + w2 + w6`.
2. **`D3_BATCH_7` scan (`K0[3..6] == 0`):** Step `D3_d1` in 7-lane SWAR batches (`cand = D3_d1 + j * 0x9e3779b9`, bounded deterministically by `D3_MAX_BATCHES = 32`, `224` candidates) until `K0 = K0_base + X4` satisfies **`K0[3..6] == 0`**, enabling the borrow-free `O(1)` `C0_c1` solver below. (Rare contexts where all 32 batches miss contribute `0` live steps and are included directly in `L_MIN`.)
3. **Absorbing `Y4` into `m[15]` & pinning `OM_STAR`:** In Round-2 `E3`, `E3.e1 = Y3 + Y4 + m[15]`, so fixing `m[15] = (TGT_Y4_ODD - Y4) mod 2^{32}` pins **`E3.e1 = E1_STAR_ODD = 0x301379de`** for EVERY `Y4 in [0x3888c0ec, 0x3889c0eb]` (`m[15] >> 16 == 0` automatically!). Meanwhile, `E3.omega = E3.e1 + m[8] = E1_STAR_ODD + W8_CONST = OM_STAR = 0x000100e9` is **globally pinned with probability 1**! Every live `(C0_c1, Y4)` uniquely determines `m[15], D3_a1, S14, S10, S6, D0_c1, X10, D0_b1, X5, X12, D1_d1, X1, D1_a1, w10, C1, Y1, Y13, Y9`, and lazily (only on `M_BACK` survivors) `w12, X6, C2_c1, C2_b1, A_BASE, Y12`.
4. **Inner cube `Q*_0` + counter `t`:** Each `E3 + Q*_0` root `h1` determines `Y14 = rol(h1, 16) ^ E1_STAR_ODD -> Y10 -> Y6 -> E1_a1 -> E1_d1 in Q*_0 -> Y2 -> w0 -> K0_a1 -> t = rol(K0_d1, 16) ^ K0_a1` and `w1`.

---

## 3. Exact Coupled Pinned-`OM_STAR` Model, `Lemma Y4_4_12`, and Global Optimality of `OM_STAR`

### 3.1 Exact Coupled Counts at Pinned `OM_STAR = 0x000100e9`
For a fixed pinned `OM_STAR = 0x000100e9` and outcome `oi in {0, 2}` on `Q*_0` (`BETA0 = 0x0a3141f0, EPS0 = 0x263951ae, TAU0 = 0x1e314112, TAU2 = 0x1a314112`):
- **Exact `E1` counts (`exact_L_count`, verified in `frontline.py --selftest`):** `L(BETA0, TAU0, EPS0) = 2^{53} = 2 * 2^{52}` and `L(BETA0, TAU2, EPS0) = 2^{54} = 4 * 2^{52}`.
- **Exact `E3` counts at pinned `OM_STAR = 0x000100e9` (`exact_pinned_om_counts`, verified in `frontline.py --selftest`):**
  - Valid `f1` solutions to `(OM_STAR + f1) ^ (OM_STAR' + (f1 ^ psi)) == EPS0`: `|f1(oi=0)| = 2^{17} = 131,072` and `|f1(oi=2)| = 2^{19} = 524,288`.
  - Total coupled `(Y4, Y9, h1)` triples over all `2^{32}` values of `Y4`: `tot0 = 2^{51} = 2,251,799,813,685,248` (`oi = 0`) and `tot2 = 2^{50} = 1,125,899,906,842,624` (`oi = 2`).
- **Combined all-`Y4` coupled rate:**
  $$R_{\mathrm{eff,all}} = \frac{L_0 \cdot \mathrm{tot}_0 + L_2 \cdot \mathrm{tot}_2}{2^{64}} = 2^{40} + 2^{40} = 2^{41} = 2{,}199{,}023{,}255{,}552.$$

### 3.2 Exact `Lemma Y4_4_12` (Dead-Half Elimination -> `R_eff_live = 2^{42}`)
**Theorem (`Lemma Y4_4_12` — Exact & Exhaustive over All `2^{32}` `Y4`).** At pinned `OM_STAR = 0x000100e9`, for **every** exact `E3` solution `(Y4, Y9, h1)` of either `oi = 0` (`TAU0 = 0x1e314112`) or `oi = 2` (`TAU2 = 0x1a314112`), **`Y4[4] == Y4[12]`**.
*Proof:* Recall `Y4 = g1 ^ rol(f1, 12)`, so `Y4[4] ^ Y4[12] = (g1[4] ^ g1[12]) ^ (f1[24] ^ f1[0])`.
1. By exact 32-bit carry DP on `(OM_STAR + f1) ^ (OM_STAR' + (f1 ^ psi)) == EPS0`, every valid `f1` forces `(f1[0], f1[24]) = (1, 0)` for `oi = 0` (`f1[0] ^ f1[24] = 1`) and `(f1[0], f1[24]) = (1, 1)` for `oi = 2` (`f1[0] ^ f1[24] = 0`), and `e2[4] = 1` in both cases.
2. Across every surviving signed-difference tuple `(d1, ph, pg, pb, pt)` of the coupled E3 equations (`g1 = Y9 + h1`, `g2 = g1 + ror(h1 ^ e2, 8)`), `Psi[4] = Psi[12] = 1` fixes `g1[4] = pg[4]` and `g1[12] = pg[12]`, with `pg[4] ^ pg[12] == 1` for EVERY contributing tuple of `oi = 0` and `pg[4] ^ pg[12] == 0` for EVERY contributing tuple of `oi = 2` (verified exhaustively over all contributing tuples in `frontline.py --selftest`, `p412_0 = p412_2 = True`).
3. Therefore `Y4[4] ^ Y4[12] = 1 ^ 1 = 0` (`oi = 0`) and `0 ^ 0 = 0` (`oi = 2`) for ALL `2^{32}` `Y4`. Hence zero solutions exist on `Y4[4] != Y4[12]`, and discarding `Y4[4] != Y4[12]` inside `C0_EVAL_7` is `100%` lossless and doubles the live mean rate to **`R_eff_live = 2 * R_eff_all = 2^{42} = 4,398,046,511,104`**!

**Exact Interval & Emitted-Distribution Walsh Audit (`analyze_y4lo_walsh.cpp`):**
Over all `2^{15}` live `Y4` at `Y4_hi16 = 0x3888` and all `2^{15}` live `Y4` at `Y4_hi16 = 0x3889`, the exact coupled mean is `2.000000 * 2^{41} = 2^{42}` identically (`0` dead `p412 == 0` values, `0` alive `p412 == 1` values). On the specific `62 vs 64 B` interval `Y4 in [0x3888c0ec, 0x3889c0eb]` (`8,068` live values at `0x3888` + `24,700` live values at `0x3889` = `32,768` live values), exact FWHT evaluation over all `65,536` `Y4_lo16` values gives the exact interval mean **`4,397,509,640,192 = 0.999878 * 2^{42}`** (`-0.0122%`). Averaged over the actual `Y4` distribution emitted by our `X8 = 0, tgt47 in {0xE, 0xF}` `C0_EVAL_7` walk (`607,851` live steps: `97.43%` at `0x3889`, `2.57%` at `0x3888`), the exact mean `R_eff(Y4)` is **`0.999103 * 2^{42}`** (`-0.0897%`, `33x` smaller than our `-3.00%` conservative `H1'(i)` transfer discount `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770`!).

### 3.3 Global Optimality of `OM_STAR = 0x000100e9` Over All `2^{32}` Omegas & All 6 `S6` Outcomes
An exact 4-state bit-vector DP over all `2^{32}` values of `omega` (`opt_om_all6_exact.cpp` and Phase-0 Stage-C `build_pinned_om.c`) proves that **`OM_STAR = 0x000100e9`** (2 outcomes `oi in {0, 2}` on `Q*_0` alone, `R_eff_all = 2^{41.0000}`, `R_eff_live = 2^{42.0000}`) **strictly outperforms** even combining all 6 `S6` outcomes simultaneously (`0x000100ca`, `R_eff_all = 2^{40.8074}`) and State-1 (`0x0001008a`, `R_eff_all = 2^{40.5850}`). Thus restricting to `Q*_0` and `oi in {0, 2}` simultaneously maximizes yield AND eliminates `Q*_1` entirely!

---

## 4. Borrow-Free `X8 = 0` `O(1)` `C0_c1` Solver, 27-Op `C0_EVAL_7`, `TBL_FIT`, and 81-Op `Y9_7LANE`

1. **`X8 = 0` Borrow-Free `O(1)` `C0_c1` Solver (`SLAB_HOIST` + 28-Lane `INNER_28`):**
   With `X8 = 0` (`C0_d1 == C0_c1`, zero borrow) and `K0[3..6] == 0` (guaranteed by `D3_BATCH_7`), solving for `C0_c1` whose Round-2 `Y4` hits the 15-bit top prefix `Y4[17..31] == 0x1c44` (`(Y4 + 0x3f14) >> 17 == 0x1c44`) decomposes into 4 fixed slabs (`tgt47 in {0xE, 0xF} x lo11 in {0, 1}`, `SLAB_HOIST = 63` ops each) and `8` 28-lane `INNER_28` steps per slab (`32` total, `59` ops each, pairing `la` and `lb = la ^ 1` across `mhi in {0, 7}` and `lo02 in 0..6`), emitting `128` 7-lane `C0_c1` words = **`896` candidate lanes/context** with **zero slab-splitting and zero straddling contexts**.
2. **Exact 27-Op 7-Lane `C0_EVAL_7` (`0` Errors; amended from 31 ops, Section 7.1):**
   For each 7-lane `C0_c1` (packed in 36-bit lanes), `C0_EVAL_7` computes `c0b1`, `y0 = k0 + c0b1`, `y12 = ror(c0c1 ^ y0, 8)`, `y8 = c0c1 + y12`, `x = c0b1 ^ y8` (`= rol(Y4, 7)`). Because `Y4 in [0x3888c0ec, 0x3889c0eb]` iff `((Y4 + 0x3f14) & 0xFFFF0000) == 0x38890000`, adding `z = x + B7_3F14_SH7` (no `& B7_M32` needed: a wrap from `0xFF..` yields `0x00.. != 0x89`!) checks `err_hi = (z & B7_FF80007F) ^ B7_4480001C` and `Lemma Y4_4_12` parity `err_p = (x ^ (x >> 8)) & B7_800`, firing `pass = (B7_BIT32 - (err_hi | err_p)) & B7_BIT32` in **`27` audited ops** (lane assembly restructured in Section 7.1; inherited: `31`) (`0` errors across `311.74M` live steps in C++ and `229,376` lanes in `frontline.py`).
3. **`TBL_FIT` 256-Bit Cyclic-Shift Lane Merger (`6.531/7 = 93.3%` Occupancy):**
   Surviving lanes (mean `2.32/7` per `C0_EVAL_7`) are compacted into a 7-bit mask `m` (`MASK_COMP_7 = 10` ops) and merged into `(buf_c0, buf_x, buf_m)` via a single lookup in `TBL_FIT[buf_m][m]` (`128x128x4B = 64 KiB`) + single `TBL_C0_MASK` (`4 KiB`, reused for `x`), rotating the maximal non-overlapping subset `m_fit` by `36 * fk` bits mod `252` (`TBL_FIT_K0 = 18` ops, `+7` if `fk > 0`, `+7` if `m_rem != 0`), flushing to `Y9_7LANE` whenever `m_rem != 0` or `buf_m == 0x7F` (plus 1 tail flush). Lossless partition `(m_fit | m_rem == m, m_fit & m_rem == 0, rot7(m_fit, fk) & buf_m == 0)` is verified exhaustively over all `16,384` entries in `frontline.py --selftest`.
4. **Exact 81-Op 7-Lane 36-Bit `Y9_7LANE` + `Lemma MB` + 6-Bit `Y9_FAST+B14`:**
   With all 12 context constants resident in `r0..r11` (`0` loads!) and compile-time masks wide-immediate, `Y9_7LANE` computes all 7 lanes of `D3_a1 -> S14 -> S10 -> S6 -> D0 -> X5 -> X12 -> D1 -> X1 -> C1 -> Y1 -> Y13 -> Y9` (`d1d1 = b7_kd1_p - x12` with `+2^{32}` guard and `y1 = c1_a1 + c1_b1 + d1_a1 + b7_y1guard - s6` with `+2^{32}` guard -> **strictly positive, strictly `< 2^{35}`**, `0` overflows across `311.74M` live steps!) and applies the exact borrow-free 6-bit check `(((Y9 ^ (Y9 >> 1)) & 0x0e009000) | ((Y4 ^ Y9) & 0x4000)) == 0x08005000` (deriving from pinned `OM_STAR[2] == 0` -> `Y4[14] ^ Y9[14] == 1`!) in **`81` audited ops** (killing `98.44%` of live lanes!).

---

### 4.5 Amended: Two-Buffer Cascade Lane Merger `MRG2` (replaces `MASK_COMP_7` + `BUF_INIT_EMPTY` + `TBL_FIT_*`; submission `7794b71a`)
The inherited merger spent, per `C0_EVAL_7` group with at least one passing lane (`118.6` groups/context), `MASK_COMP_7 = 10` ops to fold the pass bits into a 7-bit index, `TBL_FIT_K0 = 18` ops for the table merge, `+7` for a cyclic lane shift and `+7` for a remainder (about `3,920` units/context in total), to reach `6.53/7` `Y9_7LANE` occupancy. `MRG2` gives up some occupancy for a much cheaper per-group step: no index, no table, no rotation. Lanes stay at their own position and are placed into the first of two buffers `A`, `B` whose slot is free.

State (registers): `A_c, A_x, A_e, B_c, B_x, B_e`, where `*_e` is the empty-slot mask (all ones in bits `0..31` of an empty lane, zero in an occupied lane). Constant `ALL32 = bcast7(0xFFFFFFFF)`. Per group with `q = pass != 0` (the `C0_EVAL_7` branch is unchanged):

| Block | When | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `MRG_A` | every passing group | `11` | `SHR t,q,32`; `SUB L,q,t` (`L` = all ones in bits `0..31` of passing lanes; no inter-lane borrow since each lane holds `2^32 - 1 >= 0`); `AND F,L,A_e`; `AND u,c,F`; `OR A_c,A_c,u`; `AND u,x,F`; `OR A_x,A_x,u`; `XOR A_e,A_e,F`; `XOR R,L,F`; `CMP R,0`; `BR` |
| `MRG_B` | `R != 0` | `9` | `AND G,R,B_e`; `AND u,c,G`; `OR B_c,B_c,u`; `AND u,x,G`; `OR B_x,B_x,u`; `XOR B_e,B_e,G`; `XOR R2,R,G`; `CMP R2,0`; `BR` |
| flush | `R2 != 0` | `Y9_7LANE + 3 + 3` | `Y9_7LANE` on `(A_c, A_x)`, whose hit word is masked by occupancy before its `CMP/BR` (`SHL t,A_e,1`; `NOT t`; `AND hit,hit,t`: `+3`); then `A <- B` by swapping register roles (two copies of the group loop with the roles exchanged, no ops), and `B_c = c & R2`, `B_x = x & R2`, `B_e = ALL32 ^ R2` (`3`) |
| tail | end of context | `Y9_7LANE + 3` each | flush `A` and `B` if non-empty |

Correctness: every passing lane is placed exactly once, at its own lane position, into a slot that was empty (`F <= A_e`, `G <= B_e`); a lane that collides in both `A` and `B` (`R2`) goes into the fresh buffer after `A` is flushed, where all slots are empty. Empty slots hold `c = x = 0` and are removed from the hit word, so the downstream `Y9_HIT_EXTRACT` sees exactly the live lanes. Each live lane therefore reaches `Y9_7LANE` exactly once with the same `(c0c1, y4lo17)` as before, so the set of `Y9` hits, `M_BACK` survivors, solver calls, leaves and roots per context is unchanged (only their order within a context may differ). `walk_context(verify_all=True)` additionally checks `L` against the exact lane mask of the pass bits for every group, and the inherited per-lane scalar recomputation of `Y4`, `Y9` and `pass` runs on every lane.

In a `20,000`-context development run the walker made `61.47` `Y9_7LANE` calls/context (occupancy `4.84/7` instead of `6.53/7`) but spent `~2,330` instead of `~3,920` units on merging, a net `W_var` change of about `-149` units/context. The pre-registered `PREREG_CML2` measurement (Section 9.6) sets the new `H4'` bound. Section 4 item 3 and the `MASK_COMP_7`, `BUF_INIT_EMPTY` and `TBL_FIT_*` rows of Section 7 describe the inherited merger, which is no longer executed.

Deterministic worst case: `W_CTX_EXACT = 32*30 + 128*(11 + 9) + 130*(81 + 3) + 128*3 + 896*(22 + 8*11) = 113,384 < W_CTX_CAP = 130,000`.

Memory: `TBL_FIT` (`64 KiB`) is no longer built (the shipped walker drops it), and `TBL_C0_MASK` (`4 KiB`) is used only by the `verify_all` lane-mask check. Section 6.2 still counts both, so the Phase 1 figure stays an upper bound. The new code is `26` ops `* 64 B = 1,664 B`.

## 5. `Y9_HI_ST16` + 4-Window `M_BACK`, Chunked HI-First `Q*_0`-Guarded Solver, and `Lemma CM`

### 5.1 83 KiB `Y9_HI_ST16` + 4-Window `M_BACK` (`0` FN)
For every lane passing `Y9_FAST+B14` (`1.56%` of live steps), `Y9_HIT_EXTRACT` (`22` ops) extracts `(y9, y4lo17, b16 = y4lo17 >> 16)` and indexes **`Y9_HI_ST16[y9 >> 16]`** (`64 KiB`, 2 bits per `(b16, oi)`). Exhaustive backward automaton construction over `d = 31..16` with fixed `Y4[17..31] == 0x1c44` proves that across all `65,536` `y9_hi16` values, only **`4,224 / 65,536`** are alive for `b16 = 0` (killing `52%` of `Y9_FAST+B14` survivors in 1 lookup!), and EVERY alive `(oi, b16)` lands in **at most `2` distinct 4-bit state masks `ST16_MASKS[oi][b16][1..2]`**! Surviving `(oi, b16)` entries walk 4 tiny 4-bit windows (`M12_15 -> M08_11 -> M04_07 -> M00_03`, `20 KiB` total, `11` ops/window), killing `64%` more with **`0` false negatives** (leaving only `~0.79` solver calls per context!).

### 5.2 Chunked HI-First (`d = 16..31 -> d = 0..15`) Exact Scalar `Q*_0`-Guarded Solver
Passing lanes run the deterministic preflight check `CREDIT >= CM_MAX` (`3,000,000`), lazily compute `(C2_c1, C2_b1, A_BASE, Y12)` (`SLV_LAZY_SETUP = 152` ops), and for each surviving `oi in {0, 1}` execute `SLV_OI_INIT` (`37` ops, checking `HI_OK28 -> HI_OK23 -> HI_OK20` and `m16 = ST16_MASKS & FWD16_FROM12`):
1. **HI Walk First (`d = 16..31`):** `H16_19` (`10` ops) -> `H20_22` (`16` ops, computes `c7` carry of `Y10[0..6] = C2_c1[0..6] + (h1[16..22] ^ E1_STAR_ODD[0..6])`) -> `H23_27` (`18` ops, computes `Y10[7..11] -> Y6[0..4] -> E1_a1[0..4]` with **ZERO carry guessing** and checks **5 exact `Q*_0` guard bits `BC0[16..20] = 0b11111`**, pruning `32x` immediately!) -> `H28_31` (`22` ops, computes `Y10[12..15] -> Y6[5..8] -> E1_a1[5..8]` and exact output carries `(c16, c9)`), storing surviving `hisols` (`<= 64`).
2. **LO Walk Second (`d = 0..15`):** Given exact `(c16, c9)` from `hisol`, `SLV_LO_INIT` (`28` ops) walks 4 nibbles `L0 -> L1 -> L2 -> L3` (`16` ops/step, scalar-only — zero 4-lane SWAR needed!) checking `BC0[26,28]` at `L0` (`4x`), `BC0[0]` at `L1` (`2x`), `BC0[1]` at `L2` (`2x`), and `BC0[5,7]` + `st16_req` at `L3` (`4x`).
3. **Leaf & Root Verification:** `SLV_LEAF` (`32` ops) checks `((g1 + h2) ^ ((g1 ^ TH[oi]) + (h2 ^ B8))) == TAU[oi]`; `SLV_ROOT` (`113` ops) recovers `(t, w0, w1)` and verifies the full 2-round compression.

### 5.3 Exact Deterministic `Lemma CM` (Worst-Case Single-Pass Solver Debit)
**Theorem (`Lemma CM` — Exhaustively Verified Across All Chunks & States).** Across all `(oi, b16)` and all inputs: `max_pop(m16) = 2`; `max_ch(H16, H20, H23, H28) = (4, 1, 4, 2)` giving worst-case HI node counts `(8, 8, 32, 64)` (`<= 64` `hisols`); `max_ch(L0, L1, L2, L3) = (8, 2, 4, 2)` giving worst-case LO node counts `(8, 16, 64, 128)` (`<= 128` leaves per `hisol`). Under the audited weights of Section 7:
- Per outcome `oi`: `hi_max = 37 + 8*10 + 8*16 + 32*18 + 64*22 = 2,229` ops; per `hisol`: `lo_max = (8+16+64+128)*16 + 128*(32+113) = 22,016` ops.
- *(Inherited; superseded by Section 5.4)* single-pass cap `152 + 2 * (2,229 + 28 + 64 * 22,016) = 2,822,714`.
- *(Submission `373a9775`, Lemma H23X)* `hi_max = 805`, at most `16` hisols per `oi`, `CM = 152 + 2 * (805 + 28 + 16 * 22,016) = 706,330`.
- *(Submission `7794b71a`, LO memo, Section 5.5)* `CM = 708,798`.
- **Amended (fused `H16 x H20`, Section 5.6): `CM = 708,674 < CM_MAX = 710,000`.**
- Per context (`<= 896` lanes), worst-case solver debit is **`L_C = 896 * 710,000 = 636,160,000`** (amended; inherited `896 * 3,000,000 = 2,688,000,000`) (`119x` smaller than Gen-4's `319.488B`, shrinking the Bernstein credit tail to `0.006` ops/live!).

### 5.4 Amended: Direct `H23X` Lookup of the `Q*_0` Guard (`Lemma H23X`, submission `373a9775`)
In the inherited solver every `H20` node that passes `HI_OK23` iterated over all transitions of its `H23_27` row (up to `4`, mean `2.9`), paying `SLV_H23 = 18` ops per transition, and only then tested the guard `BC0[16..20]`, which keeps `1/32` of them. The guard fixes the 5-bit chunk `h1[23..27]` exactly, so the row can be indexed by it.

**Lemma H23X.** Fix one solver call (`c2_c1, c2_b1, a_base, y12`) and one outcome `oi`. Let `y12q = (y12 ^ (QC0 >> 16)) & 0x1F`, `ab = a_base & 0x1F`, `c2b = (c2_b1 >> 7) & 0x1F`, `c2c = (c2_c1 >> 7) & 0x1F`, `e1 = (E1_STAR_ODD >> 7) & 0x1F`, and define the per-call constants
`t_req = (y12q - ab) mod 32`, `s_req = c2b ^ t_req`, `c5* = (ab + t_req) >> 5`.
For an `H20` node with carry `c7 in {0, 1}` and an `H23_27` transition with chunk `h = h1[23..27]`, the inherited code computes `s10_7 = c2c + (h ^ e1) + c7`, `sa_0_4 = ab + (c2b ^ (s10_7 & 0x1F))` and keeps the transition iff `sa_0_4 & 0x1F == y12q`. Then:
1. the guard holds **iff** `h = ((s_req - c2c - c7) mod 32) ^ e1`;
2. for every kept transition, `sa_0_4 = ab + t_req`, so the carry `c5 = sa_0_4 >> 5` equals the per-call constant `c5*`, and `c12 = s10_7 >> 5` with `s10_7 = c2c + ((s_req - c2c - c7) mod 32) + c7`.

*Proof.* `sa_0_4 & 0x1F == y12q` iff `c2b ^ (s10_7 & 0x1F) == (y12q - ab) mod 32 = t_req` iff `s10_7 & 0x1F == s_req` iff `(h ^ e1) == (s_req - c2c - c7) mod 32` (addition of `c2c + c7` is a bijection mod 32 and `h ^ e1` is a 5-bit value). Item 2 is substitution. `∎`

Within every `H23_27` row (all `2 * 2 * 4 * 32 = 512` rows) the chunks `h` of the listed transitions are pairwise distinct (`frontline.py --selftest`, `h23x_unique`), so each row is stored as a 32-entry table `H23X[oi][b16][state][y9_23][h]` holding the unique transition or empty. Hence **each `H20` node has at most one `H23` successor**, it is found with one load, and the solver output (the `hisols` list, its order, all leaves and roots) is **identical** to the inherited walk; only the charged ops change. Verified: `720,000` random solver inputs compared `hisols` lists element by element (`0` differences, up to `16` hisols per input); `walk_context(verify_all=True)` reruns the inherited solver on every call and counts any difference in `(leaves, roots)` as a mismatch; and `PREREG_H23X` (Section 9.5) did so on every solver call of `10^8` contexts.

New audited blocks (scalar, hand-audited listings; registers well below the inherited solver peak `46/64` since `H23X` replaces the `H23` loop temporaries):

| Block | Runs | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `SLV_H23X_PRE` | once per `oi` call | `16` | `XOR t,y12,imm(QC0>>16)`; `SUB t,t,ab`; `AND t,t,1F` (`t_req`); `SHR s,c2b1,7`; `AND s,s,1F`; `XOR s,s,t` (`s_req`); `AND u,a_base,1F`; `ADD u,u,t`; `SHR c5,u,5`; `SHR v,c2c1,7`; `AND v,v,1F`; `SUB sp,s,v`; `SHR y,y9,23`; `AND y,y,1F`; `SHL y,y,7`; `ADD base,y,imm(H23X[oi][b16])` |
| `SLV_H23X` | per `H20` node passing `HI_OK23` | `10` | `SUB hx,sp,c7`; `AND hx,hx,1F`; `XOR h,hx,imm(e1)`; `SHL a,st,12`; `SHL h4,h,2`; `OR a,a,h4`; `ADD a,a,base`; `LD v,[a]`; `CMP v,0`; `BR` |
| `SLV_H23M` | per `H23X` hit | `14` | `SHR n,v,24`; `AND n,n,3`; `SHR k,ok28,n`; `AND k,k,1`; `CMP k,0`; `BR`; `ADD s10,v_c2c,hx`; `ADD s10,s10,c7`; `SHR c12,s10,5`; `AND g,v,1F`; `SHR e,v,8`; `AND e,e,7FF`; `SHL hs,h,23` (`h1[23..27]` for the hisol); `SHL r,n,6` (`H28_31` row offset of the next state) |

(`c7` is already computed inside the inherited `SLV_H20 = 16` block, which is unchanged. Entries are 4 bytes: `g` in bits `0..4`, `e2` chunk in `8..18`, next state in `24..25`, a valid flag in bit `31`.) The inherited per-transition `SLV_H23 = 18` block is no longer executed.

**Lemma CM (amended).** An exhaustive enumeration in `--selftest` over both `oi`, both `b16`, every alive `y9[16..31]` and the full `ST16` mask gives worst-case HI counts `(H16 iterations, H20 iterations, H23X nodes, H28 iterations) = (8, 8, 8, 16)`, so at most `16` hisols per `oi`. With the unchanged LO bound `lo_max = 22,016` per hisol:
`hi_max = 37 + 16 + 8*10 + 8*16 + 8*(10 + 14) + 16*22 = 805`,
`CM = 152 + 2 * (805 + 28 + 16 * 22,016) = 706,330 < CM_MAX = 710,000`, so `L_C = 896 * 710,000 = 636,160,000`.

### 5.5 Amended: LO Memo (one `L0..L3` walk per carry key, submission `7794b71a`)
In the inherited LO stage (Section 5.2, item 2) every `hisol` re-walks `L0 -> L1 -> L2 -> L3` from scratch. Inside one solver call for one `oi`, that walk reads only call constants (`l0_row = L0[oi][c0_in][p0]`, `p1..p3`, `m4`, `m8`, `cg12_m`, the `C2_c1/C2_b1/A_BASE/Y12` nibbles and the `q*` guard values) plus three fields of the `hisol`: the carries `c16_in in {0..3}`, `c9_in in {0, 1}`, and `st16_req`, which is used only in the first test of the `L3` step (`t3[3] == st16_req`). Hisols that share `k = (c16_in, c9_in)` therefore walk the same tree. Measured over `20,000` contexts there are `1.018` hisols per context but only `0.300` distinct keys, so the inherited stage repeats most of its work. Typical solver calls produce `4` or `8` hisols that differ only in high bits.

**LO memo.** For each solver call and `oi`, an 8-entry key table starts empty. For each `hisol` in the inherited order:
1. `SLV_LO_HS`: form `k = 2 * c16_in + c9_in`. If `k` has not been walked yet, run the walk once with `SLV_LO_MEMO` and the unchanged per-node `SLV_LO_STEP` charge. The only difference from the inherited walk is that the `L3` step does not compare `t3[3]` with `st16_req`: it keeps every chain passing `BC0[5,7]`. It appends each surviving chain `(t3[3], t0, t1, t2, t3)` to the key's list with `SLV_LO_PUSH`.
2. Scan the key's chain list (`SLV_LO_SCAN` per chain). A chain with tag `t3[3] == st16_req` is exactly a leaf of the inherited per-hisol walk, so it loads its four transition pointers (`SLV_LO_HIT`) and runs the unchanged `SLV_LEAF` / `SLV_ROOT` code on `(h1_hi | lo(h), g1_hi | lo(g), e2_hi | lo(e))`.

**Equivalence.** For a fixed key, the inherited walk with filter `st16_req` visits exactly the tree visited by the memo walk, with the same pruning at `L0..L2`. Its leaves are exactly the memo chains whose tag is `st16_req`, in the same DFS order. The memo changes neither the leaf set nor the order of leaves per hisol. Hence `leaves` and `roots` are identical. The shipped file keeps the inherited per-hisol stage as `solve_hifirst_q0(..., ref = True)`. `walk_context(verify_all = True)`, used on organizer trials, runs it on every solver call and counts any `(leaves, roots)` difference as a mismatch. `PREREG_CML` (Section 9.6) ran it on every solver call of `2*10^7` contexts.

**Audited listings** (same 24-block word-RAM conventions as Section 7; `hs` points at the hisol record and `arena` at the chain arena):

| Block | When | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `SLV_LO_MINIT` | once per `oi` reaching LO | `2` | `MOV kflags,0`; `MOV arena,arena_base` |
| `SLV_LO_HS` | per hisol | `10` | `LD c16,[hs+c16]`; `LD c9,[hs+c9]`; `LD st,[hs+st16]`; `SHL k,c16,1`; `OR k,k,c9`; `BT kflags,k`; `BR walk`; `LD i,[kbeg+8k]`; `LD e,[kend+8k]`; `BR scan` |
| `SLV_LO_MEMO` | per new key | `6` | `BTS kflags,k`; `ST [kbeg+8k],arena`; `MOV cy,c16`; `MOV ca,c9`; *(walk)*; `ST [kend+8k],arena`; `LD i,[kbeg+8k]` (`e = arena`) |
| `SLV_LO_STEP` | per walked node | `16` | unchanged (the memo `L3` step omits one `CMP/BR`, still charged `16`) |
| `SLV_LO_PUSH` | per surviving chain | `8` | `ST [arena],t3.st`; `ST [arena+8],p0`; `ST [arena+16],p1`; `ST [arena+24],p2`; `ST [arena+32],p3`; `ADD arena,arena,40`; `CMP arena,arena_cap`; `BR` |
| `SLV_LO_SCAN` | per scanned chain | `6` | `LD t,[i]`; `CMP t,st`; `BR`; `ADD i,i,40`; `CMP i,e`; `BR` |
| `SLV_LO_HIT` | per matching chain | `4` | `LD p0,[i+8]`; `LD p1,[i+16]`; `LD p2,[i+24]`; `LD p3,[i+32]`; then the unchanged `SLV_LEAF` (`32`) and, on a root, `SLV_ROOT` (`113`) |

**Lemma CM (amended again).** The exhaustive worst-case LO node counts `(8, 16, 64, 128)` of Section 5.3 bound every memo walk by `216` steps and `128` chains, and every scan by `128` chains and `128` hits. There are at most `8` keys and, by Section 5.4, at most `16` hisols per `oi`. So per `oi`:
`805 + 28 + 2 + 8 * (6 + 216 * 16 + 128 * 8) + 16 * (10 + 128 * 6 + 128 * (4 + 32 + 113)) = 354,323`,
and **`CM = 152 + 2 * 354,323 = 708,798 < CM_MAX = 710,000`**. `CM_MAX` and `L_C = 636,160,000` are unchanged, and `--selftest` checks the formula.

**Memory.** The chain arena needs at most `8 * 128 * 40 B = 40,960 B` per `oi` call, reused across calls. The key tables need `128 B` and the new code `36 * 64 B = 2,304 B`. Phase 1 grows to `<= 420,416 B`, still far below the Phase 0 peak `1,037,504 B`, so `memory_log2_bytes = 19.98869` is unchanged.

### 5.6 Amended: Fused `H16_19 x H20_22` Rows (`SLV_H1620`, this submission)
In the inherited HI walk every `H16_19` node (`SLV_H16 = 10`) tested `HI_OK20` and then walked its `H20_22` row (`SLV_H20 = 16`, which also computes the carry `c7`). Exhaustive table structure (Section 5.3) gives `max_ch(H20) = 1`, and in practice every `H16` node passes `HI_OK20`: a profile of `3,000` contexts shows `5.41` `H16` nodes and `5.41` `H20` nodes per context. So the two-level loop is one level with two loop overheads.

**Fused table.** `H1620[oi][b16][c16][y9_16][y9_20]` lists the pairs `(t16, t20)` with `t16 in H16_19[oi][b16][c16][y9_16]` and `t20 in H20_22[oi][b16][t16.state][y9_20]`, in the inherited nested order. Each entry is 4 bytes: `h1[16..22]` in bits `0..6`, the packed `g/e2` chunks, the `H23` entry state in bits `24..25`, and a valid flag in bit `31`. There are `2 * 2 * 4 * 16 * 8` rows of `16` bytes, so the table is `32 KiB`.

**Equivalence.** The fused walk drops the `HI_OK20` test and keeps the `HI_OK23` test on `t20.state`. `HI_OK20[ok23][y9_20]` is by construction the set of `H20` entry states that have a bit-level path to a state in `ok23` under `y9[20..22]`. For a state outside it, every `H20_22` transition lands outside `ok23` and is rejected by the `HI_OK23` test, which both versions apply. So the surviving `(t16, t20)` pairs, their order, and everything downstream (`c7`, `H23X`, `H28`, `hisols`) are identical. The inherited nested walk is kept as `solve_hifirst_q0(..., ref = True)`. It is compared on every organizer trial (`verify_all = True`) and on every solver call of `PREREG_FUSE` (Section 9.7).

**Audited listing.** Rows are `16` bytes (up to four 4-byte entries, zero-terminated unless full); an entry is never `0` because its valid bit `31` is set. Per visited `c16` row (bit set in `m16`), `SLV_H1620_ROW = 9`: `SHL t,y9_16,3`; `OR t,t,y9_20`; `SHL t,t,4`; `SHL r,c16,11`; `ADD r,r,t`; `ADD r,r,H1620`; and the final terminator test `LD w,[r+i]`; `CMP w,0`; `BR` (charged even when the row is full). Per fused entry, `SLV_H1620 = 16` (replacing `SLV_H16 + SLV_H20 = 26` per pair): `LD w,[r+i]`; `CMP w,0`; `BR done`; `ADD i,i,4`; `SHR st,w,24`; `AND st,st,3`; `SHR t,ok23,st`; `AND t,t,1`; `BR next`; `AND h,w,0x7F`; `XOR u,h,e1_0_6`; `ADD u,u,c2c_0_6`; `SHR c7,u,7`; `MOV gw,w` (packed `g/e2` chunks kept for `H23X`/`H28`); at `next`: `CMP i,16`; `BR loop`.

**Lemma CM (amended again).** The exhaustive enumeration in `--selftest` now counts fused pairs (regardless of `HI_OK20`) and still finds at most `8` per `oi`, so `with `max_pop(m16) = 2` (also checked in `--selftest`), `hi_max = 37 + 16 + 2 * 9 + 8 * 16 + 8 * (10 + 14) + 16 * 22 = 743` and
**`CM = 152 + 2 * (743 + 28 + 2 + 8 * 4,486 + 16 * 19,850) = 708,674 < CM_MAX = 710,000`**.

**Memory.** `+32,768 B` table and `+25 * 64 B` code. Phase 1 stays far below the Phase 0 peak.

---

## 6. Complete All-Phases Memory & Preprocessing Accounting (`< 1 MiB` Zero-Penalty Guarantee)

Under `collision-frontier-v5`, `memory_log2_bytes` charges peak memory across Phases 0, 1, and 2, and `time_log2` includes `S_PREP = 2^{43}` (`preprocessing_log2 = 35`).

### 6.1 Phase 0: Deterministic `< 1 MiB` Construction (Stage A + Stage B + Stage C, Sequential RAM Reuse)
1. **Stage A (Dual-Cube `S6` Family — inherited from `05716c77`):** `build_advice_v3.c` (`51.28B` ops, **`1,037,504 B`** peak RAM, zero `malloc`).
2. **Stage B (`LeanC3_k1_BEST` Concrete `C3` Lift — inherited from `e6ae6023`):** `build_c3_algebraic.c` (`308.14B` ops, `217,721 B` static ELF / `< 315 KiB` conservative word-RAM, zero `malloc`, zero SAT).
3. **Stage C (New Gen-5 Pinned-`OM_STAR` Constructor — `build_pinned_om.c`):** Running sequentially after Stage B (reusing RAM), our standalone zero-`malloc` C constructor `build_pinned_om.c` (`gcc -O3 -Wall -Wextra -Werror`, `0` warnings, total static ELF footprint **`77,138 B = 75.33 KiB << 1 MiB`**) takes ONLY Stage A+B outputs as input (zero hardcoded target coordinates), derives `W4_62 = 0x22, W4B_62 = 0x24, X3_62 = 0x25873834`, maximizes `(e1 - Y3) & 0xFFFF` on the odd-bit-16 `ETA`-class (`E1_STAR_ODD = 0x301379de`), and runs the exact 4-state-vector DP over all `2^{32}` omegas to find the global optimum `OM_STAR = 0x000100e9` in **`7,904` ops** (`< 10^4 << S_PREP`).
4. **Combined Phase 0 Peak & Ops:** `max(1,037,504, 315,000, 77,138) = 1,037,504 B <= M_PEAK = 1,040,384 B < 1 MiB`; combined ops `359.42B << S_PREP = 2^{43} = 8,796B` (`24.5x` headroom!).
5. **Honest Interactive Research Provenance Disclosure:** Exploratory discovery of `LeanC3_k1_BEST` (inherited from `e6ae6023`) initially used Lean 4 + CaDiCaL (`~16 MiB` peak solver RAM), while Gen-5's `E1_STAR_ODD`, `OM_STAR`, `X8 = 0` solver, `TBL_FIT`, and HI-first solver were discovered via standalone C++/Python analysis. Phase 0 prices the standalone deterministic `< 1 MiB` constructors Stage A + B + C; if an evaluator instead priced the inherited interactive SAT peak (`16 MiB`), `memory_log2_bytes` would be `24.00000` (`+4.00` penalty -> `53.92608`, still `-13.85` bits better than nominal `67.80014`).

### 6.2 Phase 1 Exact Memory Inventory (`<= 308,928 B = 301.69 KiB`, `>= 722.31 KiB` Spare Below `1 MiB`!)
| Phase 1 Component | Structure & Packing | Exact Bytes | KiB |
| :--- | :--- | ---: | ---: |
| `TBL_C0_MASK` | `128 * 32 B` (256-bit masks, reused for `x`) | `4,096` | `4.00` |
| `TBL_FIT` | `128 * 128 * 4 B` (packed `(fk, m_fit, new_bm, m_rem)`) | `65,536` | `64.00` |
| `TBL_B7/B28/TGT4_PAIR/MID4` | Static broadcast & slab helper tables | `5,504` | `5.38` |
| `Y9_HI_ST16` | `65,536 * 1 B` (2 bits per `(b16, oi)`) | `65,536` | `64.00` |
| `M_BACK` + `FWD16_FROM12` | `M12_15 + M08_11 + M04_07 + M00_03 + FWD16` | `22,528` | `22.00` |
| `HI_OK28/23/20` | Exact HI backward reachability masks | `2,624` | `2.56` |
| HI Chunks (`H16/H20/H23/H28`) | Exact packed transitions for `d = 16..31` | `17,408` | `17.00` |
| LO Chunks (`L0..L3`) | Exact packed transitions for `d = 0..15` | `81,920` | `80.00` |
| Scratch (`CTX_SCALAR, SPILL, HISOL`) | Fixed static scratch buffers | `3,584` | `3.50` |
| `H23X` (amended, Section 5.4) | `2 * 2 * 4 * 32 * 32 * 4 B` direct guard table | `65,536` | `64.00` |
| Code for `SLV_H23X_PRE/H23X/H23M` (amended) | `40` ops `* 64 B` | `<= 2,560` | `<= 2.50` |
| Static audited word-RAM code (24 blocks) | `32 B` scalar / `64 B` wide imm (amended bound, Section 7.1) | `<= 40,192` | `<= 39.25` |
| LO memo chain arena + key tables (amended, Section 5.5) | `8 * 128 * 40 B + 128 B` | `41,088` | `40.13` |
| Code for `LO_MINIT/HS/MEMO/PUSH/SCAN/HIT` and `MRG_A/MRG_B/RESET/Y9_OCC` (amended) | `(36 + 26)` ops `* 64 B` | `<= 3,968` | `<= 3.88` |
| `H1620` fused rows + code (amended, Section 5.6) | `2 * 2 * 4 * 16 * 8 * 16 B` + `25 * 64 B` | `34,368` | `33.56` |
| **Phase 1 Total** (amended) | **Strictly `< 1 MiB`** | **`<= 456,448`** | **`<= 445.75`** |

### 6.3 Phase 2 Output & Overall Peak
Phase 2 streams verified candidate collisions (`208,384 B`, unchanged from `0b563b96`/`e6ae6023`, charged `S_OUT = 430 * 2^{38}`). Overall peak across Phases 0, 1, 2 is `max(1,037,504, 456,448 (amended), 208,384) = 1,037,504 B <= M_PEAK = 1,040,384 B < 2^{20}`, certifying **`memory_log2_bytes = 19.98869`** (zero memory penalty).

---

## 7. Zero-Placeholder 24-Block 256-Bit Word-RAM Static Instruction Audit (`collision-frontier-v5`)

*(Amendment: the `SLAB_HOIST`, `INNER_28` and `C0_EVAL_7` rows below were changed after the original audit. They are hand-audited instruction-by-instruction in Section 7.1 and were **not** re-run through `audit_wordram_gen5.py`, which is not shipped. The statement below applies to the inherited rows.)* Every single outer and solver block is audited instruction-by-instruction by `audit_wordram_gen5.py` under `collision-frontier-v5` (`256`-bit words, `64` registers, allowed opcodes ONLY `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}`, **`0` forbidden opcodes** `MUL/DIV/CALL/RET/ROR32/POPCNT`; 32-bit rotation = 4 ops, 7-lane `PROR7` = 5 ops, `bcast7` = 7 ops, compile-time masks wide-immediate). Every block satisfies **`actual == charged`**:

| Block | Phase | Actual | Charged | Peak Regs | Code (B) | Exact Function |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| `CTX_SETUP_PRE` | outer | `174` | `174` | `32/64` | `5,728` | `RAND`, `W>WB` halt, `X8=0` `D2/K0/K1/K3/D0/X0/K0_base` |
| `D3_BATCH_7` | outer | `30` | `30` | `28/64` | `1,280` | 7-lane `D3_d1` scan for `K0[3..6] == 0` (`<= 32` batches) |
| `CTX_SETUP_POST` | outer | `201` | `201` | `38/64` | `6,944` | `C0_a1`, `p28`, `b28`, 12 resident `CTX_Y9` broadcasts (`r0..r11`) |
| `SLAB_HOIST` (amended, 7.1) | outer | `63` | `63` | `<= 53/64` | `<= 2,368` | `4x/ctx`: `y12_02 -> c0_1214 -> d1_1114 -> b7_base_g[0..3]` |
| `INNER_28` (amended, 7.1) | outer | `59` | `59` | `<= 56/64` | `<= 2,336` | `32x/ctx`: 28-lane `c0_1518, c0_2326, c0_2731` for `(la, la^1)` |
| `C0_EVAL_7` (amended, 7.1) | outer | `27` | `27` | `<= 57/64` | `<= 1,344` | `128x/ctx`: 7-lane `c0c1 -> y4`, `z=x+B7_3F14_SH7`, `err_hi|err_p` |
| `MRG_A` / `MRG_B` / `MRG_RESET` / `Y9_OCC` (amended, 4.5) | outer | `11` / `9` / `3` / `3` | `11` / `9` / `3` / `3` | `<= 58/64` | `<= 1,664` | Listings in Section 4.5; replace the four rows below |
| `MASK_COMP_7` (inherited, no longer executed) | outer | `10` | `10` | `52/64` | `320` | Fold 7-lane `pass_v` bits into 7-bit mask `m` |
| `BUF_INIT_EMPTY` | outer | `5` | `5` | `54/64` | `160` | Initialize empty merge buffer (`3` ops if `m == 0x7F` direct `Y9`) |
| `TBL_FIT_K0` | outer | `18` | `18` | `56/64` | `576` | `TBL_FIT[buf_m][m]` + single `TBL_C0_MASK` load & `fk == 0` merge |
| `TBL_FIT_KPOS_EXTRA` | outer | `7` | `7` | `56/64` | `224` | Cyclic 36-bit lane shift (`SHL/SHR/OR`) when `fk > 0` |
| `TBL_FIT_REM` | outer | `7` | `7` | `54/64` | `224` | Seed residual `m_rem` lanes into empty buffer after flush |
| `Y9_7LANE` | outer | `81` | `81` | `57/64` | `3,424` | `0` LDs; 7-lane 36-bit `Y9` (`Lemma MB`) + 6-bit `Y9_FAST+B14` |
| `Y9_HIT_EXTRACT` | outer | `22` | `22` | `56/64` | `704` | Extract hitting `(y9, y4lo17, b16)`, load `Y9_HI_ST16` (`64 KiB`) |
| `M_BACK_WIN` | outer | `11` | `11` | `54/64` | `352` | Per 4-bit window (`M12_15, M08_11, M04_07, M00_03`) LD + test |
| `SLV_LAZY_SETUP` | solver | `152` | `152` | `40/64` | `4,864` | Spill/restore + `CREDIT` check + lazy `C2_c1, C2_b1, A_BASE, Y12` |
| `SLV_OI_INIT` | solver | `37` | `37` | `38/64` | `1,184` | `HI_OK28 -> HI_OK23 -> HI_OK20`, `m16 = ST16_MASKS & FWD16` |
| `SLV_H16` / `SLV_H20` | solver | `10` / `16` | `10` / `16` | `38/64` | `832` | `H16_19` + `H20_22` (with exact `c7` carry for `Y10[0..6]`) |
| `SLV_H1620` / `SLV_H1620_ROW` (amended, 5.6) | solver | `16` / `9` | `16` / `9` | `<= 46/64` | `<= 1,600` | Listings in Section 5.6; replace `SLV_H16` + `SLV_H20` (kept only in the `ref = True` reference path) |
| `SLV_LO_MINIT` / `HS` / `MEMO` / `PUSH` / `SCAN` / `HIT` (amended, 5.5) | solver | `2` / `10` / `6` / `8` / `6` / `4` | `2` / `10` / `6` / `8` / `6` / `4` | `<= 46/64` | `<= 2,304` | Listings in Section 5.5 |
| `SLV_H23X_PRE` / `SLV_H23X` / `SLV_H23M` (amended, 5.4) | solver | `16` / `10` / `14` | `16` / `10` / `14` | `<= 46/64` | `<= 2,560` | Hand-audited listings in Section 5.4; replace the per-transition `SLV_H23` loop |
| `SLV_H23` (inherited, no longer executed) / `SLV_H28` | solver | `18` / `22` | `18` / `22` | `42/64` | `1,280` | `H23_27` (`BC0[16..20]` `32x` kill!) + `H28_31` (`c16, c9` -> `hisol`) |
| `SLV_LO_INIT` / `STEP` | solver | `28` / `16` | `28` / `16` | `42/64` | `1,408` | Scalar-only `L0..L3` checking `BC0[26,28,0,1,5,7]` + `st16_req` |
| `SLV_LEAF` / `SLV_ROOT` | solver | `32` / `113` | `32` / `113` | `46/64` | `4,640` | Exact `TAU[oi]` leaf predicate / `t, w0, w1` + 2-round compress |
| **Total (21 inherited rows audited by `audit_wordram_gen5.py`; 3 amended rows hand-audited in Section 7.1)** | **all** | **0 overruns** | **0 slack** | **57/64, 46/64** | **`<= 40,192`** | **`U_CTX_FIXED = 174 + 201 + 4*63 + 32*59 + 128*27 = 5,971`** (amended, Section 7.1) |


### 7.1 Amended `C0_EVAL_7` / `INNER_28` / `SLAB_HOIST` (`U_CTX_FIXED = 6,219 -> 5,971`, bit-identical lanes)
This amendment changes only how the 7-lane words `c0c1` and `c0b1 = ror(c0c1 ^ x4, 12)` are assembled; every lane value `c0c1`, `y0`, `y12`, `y8`, `x`, `z`, `pass` is **bit-identical** to the inherited kernel, so the candidate stream, live steps, `W_var`, `U_solver`, roots and every measurement of Section 9 are unchanged. (Group `g in 0..3` of an `INNER_28` step uses the 28-lane slots `4j + g`, `j = 0..6`; `c0_1518` holds `C0_c1[15..18]` in bits `0..3` of each 9-bit slot and `w_b = c0_2326 | (c0_2731 << 4)` holds `C0_c1[23..31]` in bits `0..8`.)

*Inherited (`31` ops; this per-op breakdown is our reconstruction from the reference walker and matches the audited total):* `pa = (c0_1518 & F_S[g]) <<>> s_g` (2), `pb = (w_b & 1FF_S[g]) <<>> s'_g` (2), `c0c1 = base_g | lo36 | pa | pb` (3), `c0b1 = (((c0c1 ^ x4) >> 12) & FFFFF) | tlo` (4), then the unchanged tail `y0 = k0 + c0b1` (1), `u = c0c1 ^ y0` (1), `y12 = PROR7(u, 8)` (5), `y8 = c0c1 + y12` (1), `x = c0b1 ^ y8` (1), `z = x + 3F14_SH7` (1), `err_hi` (2), `err_p` (3), `pass` (3), `CMP + BR` (2) = `7 + 4 + 20 = 31`.

*Observation 1 (field offsets).* For every group `g` the two shifts satisfy `s'_g - s_g = 8` (`(15, 23), (6, 14), (-3, 5), (-12, -4)`): `C0_c1[15..18]` and `C0_c1[23..31]` are always 8 bits apart. So once per `INNER_28` step we pack (+8 ops, all masks wide immediates):
- `v02 = (c0_1518 & V02_C) | ((w_b & V02_W) << 8)`: AND, AND, SHL, OR. Groups 0 and 2 land at lane bits `0..3 / 8..16` and `18..21 / 26..34`.
- `v13 = ((c0_1518 & V13_C) >> 8) | (w_b & V13_W)`: AND, SHR, AND, OR. Groups 1 and 3 land at lane bits `1..4 / 9..17` and `19..22 / 27..35`.

The fields never overlap and never leave the 256-bit word: the highest bit used is `36*6 + 35 = 251`. Each group then needs **one** AND and **one** shift: `ext_0 = (v02 & EXT0) << 15`, `ext_1 = (v13 & EXT1) << 14`, `ext_2 = (v02 >> 3) & EXT23`, `ext_3 = (v13 >> 4) & EXT23`. These place `C0_c1[15..18] | C0_c1[23..31]` exactly where `pa | pb` was.

*Observation 2 (garbage-cancelling `c0b1`).* Let `h = base_g | ext`, which is `c0c1` without the `la` bits `3..6`; then `c0c1 = h | lo36`. Lane `j` of `(h ^ x4) >> 12` holds:
- in bits `0..19`: `(c0c1 ^ x4)[12..31]`, because the `la` bits `3..6` do not reach this range;
- in bits `20..23`: zero, because guard bits `32..35` of `h ^ x4` are zero;
- in bits `24..35`: the low 12 bits of lane `j + 1` of `h ^ x4`. These equal `base_lo ^ x4[0..11]` with `base_lo = L02 | (lo5 << 7)` (the `la` bits `3..6` of `h` are zero), so they do not depend on `la` and are fixed for the slab.

With `X = (base_lo ^ (x4 & FFF)) << 20` (the inherited slab value), lane `j + 1`'s part of `X` shifted right by `32` is exactly that garbage in lane `j`. So `SLAB_HOIST` computes `T_slab = X ^ (X >> 32)` (+2 ops), `INNER_28` forms `tlo_a = T_slab ^ (bcast7(la << 3) << 20)` and `tlo_b = T_slab ^ (bcast7(lb << 3) << 20)` (the same 2 ops as the inherited `X ^ (bcast7(la << 3) << 20)`, `X ^ (bcast7(lb << 3) << 20)`; `la` lands at lane bits `23..26`), and `C0_EVAL_7` uses `c0b1 = ((h ^ x4) >> 12) ^ tlo`. This takes 3 ops, and the XOR both inserts `(c0c1 ^ x4)[0..11]` at bits `20..31` and clears bits `24..35` of the garbage. Lane 6 receives zeros on both sides.


*Complete self-contained `C0_EVAL_7` listing (27 instructions; `W:` = wide immediate; all operands are registers already live in the inherited kernel or temporaries `t, s`):*

| # | Instruction | # | Instruction | # | Instruction |
| ---: | :--- | ---: | :--- | ---: | :--- |
| 1 | `AND t, v02, W:EXT0` (g=1: `v13, W:EXT1`; g=2,3: `SHR t, v02/v13, 3/4`) | 10 | `SHR t, u, 8` | 19 | `XOR e, e, W:4480001C` |
| 2 | `SHL t, t, 15` (g=1: `14`; g=2,3: `AND t, t, W:EXT23`) | 11 | `AND t, t, W:FFFFFF` | 20 | `SHR s, x, 8` |
| 3 | `OR h, base_g, t` | 12 | `AND s, u, W:FF` | 21 | `XOR s, s, x` |
| 4 | `OR c, h, lo36` | 13 | `SHL s, s, 24` | 22 | `AND s, s, W:800` |
| 5 | `XOR t, h, x4` | 14 | `OR y12, t, s` | 23 | `OR e, e, s` |
| 6 | `SHR t, t, 12` | 15 | `ADD y8, c, y12` | 24 | `SUB q, BIT32, e` (`BIT32` resident, as inherited) |
| 7 | `XOR b, t, tlo` (`b = c0b1`) | 16 | `XOR x, b, y8` | 25 | `AND q, q, W:BIT32` |
| 8 | `ADD y0, k0, b` | 17 | `ADD z, x, W:3F14_SH7` | 26 | `CMP q, 0` |
| 9 | `XOR u, c, y0` | 18 | `AND e, z, W:FF80007F` | 27 | `BR skip` |

Instructions 8-27 are exactly the inherited tail. Counting is self-contained: even if the inherited audit had charged the replaced assembly differently, the new kernel is 27 instructions by this listing.

*Added instructions in the other two blocks (purely additive to rows that passed earlier review):*
- `INNER_28` (+8): `AND a, c0_1518, W:V02_C`; `AND b, w_b, W:V02_W`; `SHL b, b, 8`; `OR v02, a, b`; `AND a, c0_1518, W:V13_C`; `SHR a, a, 8`; `AND b, w_b, W:V13_W`; `OR v13, a, b`.
- `SLAB_HOIST` (+2): `SHR t, X, 32`; `XOR T_slab, X, t`.

*Wide constants:* the inherited assembly used 3 wide masks per group (12 per `INNER_28` step). The new code uses 1 per group plus 4 per step (8 per step). So under any accounting that charges constant materialization, the amendment is cheaper still.

*New counts:* `C0_EVAL_7 = 2 (ext) + 1 (h) + 1 (c0c1) + 3 (c0b1) + 20 (unchanged tail) = 27`, `INNER_28 = 51 + 8 = 59`, `SLAB_HOIST = 61 + 2 = 63`, hence
$$U_{\mathrm{CTX\_FIXED}} = 174 + 201 + 4 \cdot 63 + 32 \cdot 59 + 128 \cdot 27 = 5{,}971 = 6{,}219 - 248 .$$

*Registers and code:*
- Registers: `v02` and `v13` replace `c0_1518` and `w_b`, which are dead after packing; `T_slab` replaces `X`, which was only used for `tlo`; `h` and `ext` replace the temporaries `pa` and `pb`. While `v02`/`v13` are being packed, `c0_1518`, `w_b` and two temporaries are live together, so we bound the `INNER_28` peak by `54 + 2 = 56/64` (conservatively). `C0_EVAL_7` uses at most the same temporaries as before, and we bound it by `57/64`. Both are below `64`, with no spills.
- Code: we bound it by charging every added op at `64 B`, which adds `+128 B` (`SLAB_HOIST`) and `+512 B` (`INNER_28`). `C0_EVAL_7` loses 11 ops (three of them wide-immediate ANDs) and gains 7 (one wide-immediate AND), so it does not grow. Static code is `<= 40,192 B` and Phase 1 is `<= 308,928 B`. The overall peak remains Phase 0's `1,037,504 B`.

*Verification:*
- With `verify_all = True`, `experiments/frontline.py` recomputes the inherited 31-op `pa | pb` assembly and the inherited `c0b1` for **every** group and counts any difference as a `mismatch`. This is in addition to the per-lane scalar check of `pass` against `Y4`, so the `gate_drills` of `--selftest` verify the identity on `4` full contexts.
- Participant-side, `18,400` contexts (`2,355,200` groups) under `verify_all` gave `0` differences.
- Separately, the restructured and inherited walkers returned identical observables on every one of `20` further contexts, except `units`, which is exactly `-248` per context.

Deterministic single-context worst-case variable outer work:
$$W_{\mathrm{CTX\_EXACT}} = 32\cdot 30 + 128\cdot(10+18+7+7) + 129\cdot 81 + 896\cdot(22 + 8\cdot 11) = 115{,}345 < W_{\mathrm{CTX\_CAP}} = 130{,}000.$$

---

## 8. Deterministic Halts, Exact Arbitrary-Precision Integer Ledger, Power Certificates, and Success Probability

### 8.1 Deterministic Halts (Unconditional Time Upper Bound)
Three hard deterministic halts guarantee total work **never exceeds `N_TOTAL` on any execution path**, whether or not any heuristic holds:
1. **Context cap:** Stop after `RUN_CONTEXTS = 30,985,952,024,014` contexts (expected live steps `>= 9,211,503,817,698,881`).
2. **Outer work halt (`W > WB`):** Before starting a new context, halt if `W > WB`. Because one context adds at most `W_CTX_CAP = 130,000` variable outer units, total variable outer work is unconditionally `<= WB + W_CTX_CAP`.
3. **Solver credit preflight halt (`CREDIT < CM_MAX`):** Before entering the solver on an `M_BACK`-alive lane, halt if remaining `CREDIT < CM_MAX = 710,000` (amended). By `Lemma CM` (amended, Section 5.6), each solver call debits `<= 708,674 < CM_MAX`, so total solver work is unconditionally `<= CREDIT`.

### 8.2 Exact Arbitrary-Precision Integer Ledger
| Ledger Component | Exact Definition / Bound | Exact Integer Value (Word-RAM Units) | Ops / Live Step |
| :--- | :--- | ---: | ---: |
| `FIXED_TOTAL` | `(RUN_CONTEXTS + 1) * 5,971` (Section 7.1) | `185,017,119,535,393,565` | `20.085441` |
| `M_WVAR` (`H4'`) | `RUN_CONTEXTS * 7,830` (`PREREG_CML2`, Section 9.6) | `242,620,004,348,029,620` | `26.338805` |
| `W_HOEFF` (`exp(-20)`) | `W_CTX_CAP * S_HOEFF` (`S_HOEFF = 17,602,828`) | `2,288,367,640,000` | `0.000248` |
| `WB` (`M_WVAR + W_HOEFF`) | Outer variable halt threshold | `242,622,292,715,669,620` | `26.339054` |
| `W_CTX_CAP` | Deterministic overshoot cap (`113,384 < 130,000`, Section 4.5) | `130,000` | `0.000000` |
| `M_C` (`H5_exec`) | `RUN_CONTEXTS * 490` (`PREREG_FUSE`, Section 9.7) | `15,183,116,491,766,860` | `1.648278` |
| `T_BERN` (`exp(-20)`) | `ceil(sqrt(40 * L_C * M_C)) + 14 * L_C` (`L_C = 636.16M`) | `19,664,838,054,496` | `0.002135` |
| `CREDIT` | `M_C + T_BERN + CM_MAX` (`CM_MAX = 710,000`) | `15,202,781,330,531,356` | `1.650413` |
| `S_PREP` | `2^{43}` (`preprocessing_log2 = 35`, Stage A + B + C) | `8,796,093,022,208` | `0.000955` |
| `S_ONCE` | `2^{30}` (Phase 1 static table & code initialization) | `1,073,741,824` | `0.000000` |
| `S_OUT` | `430 * 2^{38}` (Phase 2 streamed output phase) | `118,197,499,985,920` | `0.012832` |
| **`N_TOTAL`** | **Exact complete numerator** | **`442,969,188,248,474,493`** | **`48.088694`** |

### 8.3 Exact 100,000th-Power Certificates (Verified in `experiments/frontline.py --selftest`)
- **Time:** With `C = 430`, $\log_2(N_{\mathrm{TOTAL}} / 430) = 49.8717911158\ldots$, certified in exact integer arithmetic by:
  $$430^{100000} \cdot 2^{4987179} \le N_{\mathrm{TOTAL}}^{100000} < 430^{100000} \cdot 2^{4987180} \implies \mathbf{time\_log2 = 49.87180}.$$
- **Memory:** With `M_PEAK = 1,040,384 B < 2^{20}`, certified in exact integer arithmetic by:
  $$2^{1998868} \le M_{\mathrm{PEAK}}^{100000} < 2^{1998869} \implies \mathbf{memory\_log2\_bytes = 19.98869} \text{ (zero penalty)}.$$

### 8.4 Success Probability Proof (`>= 0.39`) Under `H1'`, `H4'`, `H5_exec`
Under `H1'(i)` (`E[L(C)] >= L_MIN = 297.28` live steps/context including `skipped_d3`, and `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770`) and conservative non-zero counter retention `(2^{19} - 1) / 2^{19}` (strictly tighter than `Q*_0`'s exact `(2^{21} - 1) / 2^{21}`):
$$\lambda = \mathrm{RUN\_CONTEXTS} \cdot \frac{29728}{100} \cdot \frac{2^{19}-1}{2^{19}} \cdot \frac{\mathrm{FACTOR}}{2^{96}} = 0.4960000000\ldots \ge 0.49600.$$
By `H1'(ii)` (`rho_c = E[N_c(N_c-1)]/E[N_c] <= 0.0065`; same-lane sibling roots are discussed in Section 9.4) and the pointwise inequality `1{N >= 1} >= N - N(N-1)/2`, each context succeeds with probability `Pr(N_c >= 1) >= E[N_c](1 - rho_c/2) >= 0.99675 E[N_c]`; contexts draw fresh independent coins, so `Pr(no good valid trial) <= exp(-0.99675 lambda)`. Together with Hoeffding's inequality on independent per-context variable outer work in `[0, W_CTX_CAP]` (`Pr(sum W_var > WB) <= exp(-2 * S_HOEFF^2 / RUN_CONTEXTS) <= exp(-20)`), and Bernstein's inequality on independent per-context solver debits in `[0, L_C]` with mean sum `<= M_C` (`Pr(sum U_c > CREDIT - CM_MAX) <= exp(-20)`):
$$\Pr(\text{collision found before halt}) \ge 1 - e^{-0.99675 \cdot 0.49600} - 2 e^{-20} = 0.3900559170\ldots > 0.39 + 5e-05.$$
(The extra `5e-05` of slack absorbs a mean `W_var` up to about `7831.3` or a mean `U_solver` up to about `490.08` (amended): an overshoot only triggers an earlier deterministic halt, losing at most about `0.30` of the lost fraction of contexts in success probability.)

---

## 9. Sealed Pre-Registered Two-PRNG Audit (`PREREG_GEN5_NUCLEAR`) and Organizer Executable Verification

### 9.1 `PREREG_GEN5_NUCLEAR` (`1,048,576` Contexts, `311,743,765` Real 32-Bit Live Steps)
Executed outside the organizer sandbox under a protocol file sealed **before compilation and execution** (`prereg_gen5_nuclear_protocol.txt`, **SHA-256 `6dd28bf67a989cd65a2b7665ee735a6e20aa0ca15e4711cdf77932fb1297ba3c`**), across two independent PRNG arms (`N_CTX = 524,288` contexts per arm):
- **All 6 mandatory zero-error gates PASSED (`0` across BOTH arms):** `err_c0 = 0`, `err_mrg = 0`, `err_y9 = 0`, `err_mb_ovf = 0`, `err_mback_fn = 0`, `err_b3 = 0` (every real 32-bit `E3 + Q*_0` root verified directly through full 2-round `compress_2r` on `62 vs 64 B, flags = 3`, `tlo_zero = 0`!).
- **Planted 32-bit `E3 + Q*_0` roots:** **`400 / 400`** (`oi0 = 200/200, oi2 = 200/200, fail_y9 = 0, fail_mb = 0`).

| Metric (`PREREG_GEN5_NUCLEAR`) | Arm A (`SplitMix64`, `524,288` ctx) | Arm B (`ChaCha20-20rd`, `524,288` ctx) | Arm Diff | Claimed Bound | Margin |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `live_steps / ctx` (`H1'(i)`) | `297.338526 ± 0.032481` | `297.265518 ± 0.032549` | `1.59 SE` | **`>= 297.28`** (`PREREG_PY100M_L`) | `+1.80 / -0.45 SE` here (slack covers `>= 297.23`) |
| `W_var / ctx` (`H4'`) | `7,977.647161 ± 0.636926` | `7,976.255571 ± 0.638062` | `1.54 SE` | **`<= 7,978`** (`PREREG_PY100M`) | `+0.55 / +2.73 SE` here; `+17.65 SE` pooled `10^8` |
| `U_solver / ctx` (`H5_exec`) | `888.504955 ± 2.088822` | `887.960142 ± 2.075157` | `0.18 SE` | **`<= 889`** (`PREREG_PY100M`) | `+0.24 / +0.50 SE` here; `+12.34 SE` pooled `10^8` |
| Total ops/live (`occ = 6.531/7`), as measured with the inherited `U_CTX_FIXED = 6,219` | `50.733931` (`49.94887` raw) | `50.739877` (`49.94904` raw) | — |
| Same, corrected for this amendment (`-248` ops/ctx, i.e. `-0.834078` / `-0.834283` per live step) | `49.899853` (`49.114792` raw) | `49.905594` (`49.114757` raw) | — | **`49.932487`** (w/ tails+prep) | — |
| `max_ctx_wvar` vs `W_CTX_CAP` | `10,274` | `10,289` | — | `<= 130,000` | **`12.6x` headroom** |
| `max_pass_slv` vs `CM_MAX` | `17,114` | `17,914` | — | `<= 3,000,000` | **`167.5x` headroom** |
| `max_ctx_slv` vs `L_C` | `27,920` | `28,111` | — | `<= 2,688,000,000` | **`95,621x` headroom** |
| `skipped_d3` (included in `live/ctx`) | `4 / 524,288` | `4 / 524,288` | — | included in `L_MIN` | — |
| Clustering `Rx` (`y9_hit / mback`) | `1.00395 / 1.00597` | `1.00373 / 1.00585` | — | filter stages only | full-event clustering: see Section 9.4 |
| Unfiltered `E3` (`32,768` ctx, `9.75M` live) | `1,738 vs 1,785.7` (`0.9733`) | `1,756 vs 1,785.1` (`0.9837`) | — | combined `3,494 vs 3,570.8` | **`0.9785`** (`-1.28 SE`) |
| Real 32-bit `E3 + Q*_0` roots found | `27` (`9 + 18`, exp `27.88`) | `16` (`10 + 6`, exp `27.87`) | — | **`43`** (exp `55.75`, `0` b3 err) | `0` `tlo_zero` |

*(Unfiltered `E1` differential verification on `Y11 = 0x0df48048, DY11 = 0xec12ff5f, DELTA5 = -2` is additionally anchored on `e6ae6023`'s sealed `2^{39}`-trial `PREREG_E1_LEANC3` + `6 x 2^{43}`-equivalent conditioned verification `ratio = 1.0149`.)*

### 9.2 Organizer-Run Executable Verification (`experiments/frontline.py`)
`experiments/frontline.py` (`65,269 B <= 65,536 B`, SHA-256 `b2fe45d8fc2b7b489aff3486c8c7ca48c0e4f13c4c814cbc973a18b2ab7b66a8`, stdlib-only, no BLAKE3 library, deterministic `PYTHONHASHSEED=0`) executes one complete Gen-5 Nuclear context (`896` `C0_EVAL_7` lanes) per organizer trial with full bit-by-bit live scalar verification on every walked lane, `Lemma MB`, `M_BACK`, and solver debit, emitting unique 62-vs-64-byte root-instance (`t = 0, flags = 11`) 128-bit half-collisions (`words {0, 2, 5, 7}` verified by `verifier/blake3.py`):
- `--selftest`: `ok: true` (`constants`, `exact_counts` including `exact_L_count`, `exact_pinned_om_counts`, and exhaustive `Lemma Y4_4_12`, `gen5_theorems`, `planted_roots` 20/20, `halt_drills`, `gate_drills`, `power_certs` for `49.92608` / `19.98869` plus the exact `N_TOTAL` equality and the success inequality, `smoke_ok`).
- Organizer 256-trial simulation: **`256 / 256` unique verified 62-vs-64-byte 128-bit half-collisions** on `verifier/blake3.py`, 2-run byte-identical stdout in **`1.56s << 20s`** budget (inherited figure; re-timed after this amendment, with the extra `verify_all` reference check per group: `2.9 s` and `24 MB` peak for 256 organizer-seeded trials on our VM, all observables except `units` identical to the inherited walker), `229,376` `c0_lanes`, `75,708` live steps (`295.73/trial`), `11,591` `Y9_7LANE` calls (`6.532/7` occupancy), `202` metered solver calls, `34` leaves, `305,084` live scalar checks, **`0` `skipped_pass`, `0` `mismatches`, `0` `halted`**.


### 9.3 `PREREG_PY100M` and `PREREG_PY100M_L`: `10^8`-Context Reference-Walker Measurements (participant-run)
Each context `i` of arm `A` calls `walk_context(seed = "<A>:<i>", wr = 0, cr = CREDIT, verify_all = False)` of `experiments/frontline.py`; the six context words come from `SHAKE256(seed)`. All contexts are counted (D3 misses give `0` live steps). The walker copy used was the candidate file at the time of sealing; it differs from the shipped file only in ledger constants and the selftest, and the walk itself is identical (it reads `WB` only through the `wr > WB` check with `wr = 0`, and `CREDIT` only as the explicitly passed `cr`). Runs were executed by the participant on a 48-core Linux VM, not by the organizer.

| Metric (`PREREG_PY100M`) | Arm PYA (`5*10^7`) | Arm PYB (`5*10^7`) | Pooled (`10^8`) | Rule | Adopted |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `W_var / ctx` | `7,977.283601 ± 0.065209` | `7,977.088663 ± 0.065208` | `7,977.186132 ± 0.046109` | `7,978` | yes |
| `U_solver / ctx` | `887.169918 ± 0.212354` | `887.123128 ± 0.212399` | `887.146523 ± 0.150173` | `889` | yes |
| `live / ctx` | `297.312565 ± 0.003330` | `297.302565 ± 0.003329` | `297.307565 ± 0.002354` | `297.29` | no (PYB `297.2893 < 297.29`) |
| `max_ctx_wvar` / `max_ctx_slv` | `10,886` / `33,856` | `11,078` / `34,493` | — | `<= W_CTX_CAP`, `<< L_C` | — |
| D3 misses | `110` | `131` | `241` | counted | — |
| `mismatches`, `halted`, `skipped_pass` | `0, 0, 0` | `0, 0, 0` | `0, 0, 0` | gates pass | — |
| Real 32-bit `E3 + Q*_0` roots | `2,666` (exp `2,658.5`) | `2,630` (exp `2,658.4`) | `5,296` (exp `5,316.8`, `0.9961`) | — | — |
| Contexts with `> 1` root | `811` | `814` | `1,625` | — | — |

(The two `live / ctx` arm means differ by `0.0100003` in their full printed precision; this is the observed value, not a transcription.)

| Metric (`PREREG_PY100M_L`, fresh arms) | Arm PYC (`5*10^7`) | Arm PYD (`5*10^7`) | Pooled (`10^8`) | Rule (fixed in advance) | Result |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `live / ctx` | `297.306467 ± 0.003329` | `297.311442 ± 0.003330` | `297.308954 ± 0.002354` | pooled `m - 6 SE = 297.29483`, arms `m - 4 SE = 297.29315 / 297.29812`, all `>= 297.28` | **pass: `L_MIN = 297.28`** |
| `W_var / ctx` (report only) | `7,977.121874 ± 0.065205` | `7,977.173578 ± 0.065214` | `7,977.147726 ± 0.046110` | — | consistent with `7,978` |
| `U_solver / ctx` (report only) | `887.003211 ± 0.212402` | `887.228279 ± 0.212392` | `887.115745 ± 0.150187` | — | consistent with `889` |
| D3 misses / `max_ctx_wvar` / `max_ctx_slv` | `147 / 11,057 / 32,726` | `134 / 11,005 / 34,599` | `281` | — | — |
| `mismatches`, `halted`, `skipped_pass` | `0, 0, 0` | `0, 0, 0` | `0, 0, 0` | gates | pass |
| Real roots (expected) | `2,640` (`2,658.4`) | `2,679` (`2,658.5`) | `5,319` (`5,316.9`, ratio `1.0004`) | — | — |
| Root-level `E[R(R-1)]/E[R]` | `1.63` | `1.70` | `1.67` | — | — |


### 9.5 `PREREG_H23X`: `10^8`-Context Measurement of the Amended Solver (participant-run, submission `373a9775`)
Protocol sealed before execution (SHA-256 `b3a5360d4ac9436277f86945b093cd95cf88e89d67bc661beb9304715fc9bbf6`; harness SHA-256 `aeb75fa6cf1b526410b33a85ade65d2703c44c20930e82dff6fa7f2c5fb7afaa`). Walker: the amended `experiments/frontline.py` before ledger constants were updated (SHA-256 `1b90b47168b094733bcdb4ffae3555ad605741121f4775d5ea50801e5de2a28c`; it differs from the shipped file only in `CM_MAX`, `SLV_BOUND`, `N_TOTAL_PROOF`, `K_T`, the docstring and the selftest, none of which the walk reads with `wr = 0, cr = CREDIT`, and in that the walker's separate `solve_hifirst_q0_ref` was folded into the shipped `solve_hifirst_q0(..., ref = True)` to fit the 64 KiB review budget; on `40,945` solver calls from `30,000` further contexts the shipped function in both modes returned exactly the same `(ops, leaves, roots)` as the walker's two functions). Context `i` of arm `X` uses seed `b'PREREG_H23X_' + X + pack('<Q', i)`, `walk_context(seed, verify_all = False)`; the harness re-runs the inherited solver (`solve_hifirst_q0_ref` in the walker) on the arguments of every solver call. Rule fixed in advance: `SLV_BOUND = ceil(pooled mean + 6 SE)`, adopted only if each arm has `mean + 4 SE <= SLV_BOUND` and `0` mismatches.

| Metric (`PREREG_H23X`) | Arm A (`5*10^7`) | Arm B (`5*10^7`) | Pooled (`10^8`) |
| :--- | ---: | ---: | ---: |
| `U_solver / ctx`, amended solver | `677.928660 ± 0.186713` | `677.679554 ± 0.186585` | `677.804107 ± 0.131981` |
| `U_solver / ctx`, inherited solver on the same calls | `887.341209 ± 0.212442` | `887.127558 ± 0.212313` | `887.234383 ± 0.150174` |
| `W_var / ctx` (unchanged walk; report only) | `7,977.222049 ± 0.065224` | `7,977.168517 ± 0.065209` | `7,977.195283 ± 0.046115` |
| `live / ctx` (report only) | `297.310363 ± 0.003330` | `297.308613 ± 0.003329` | `297.309488 ± 0.002354` |
| solver calls / real roots | `41,756,318` / `2591` | `41,758,350` / `2812` | `83,514,668` / `5403` |
| `(leaves, roots)` mismatches vs inherited solver / halts | `0` / `0` | `0` / `0` | **`0`** / `0` |

Result: **`SLV_BOUND = 679`** (pooled mean `+9.06 SE`; arms `+5.74` / `+7.08 SE`). The inherited-solver column reproduces the inherited `PREREG_PY100M` value (`887.15 ± 0.15`), and `W_var` and `live` agree with Section 9.3, as expected since the outer walk is unchanged.

### 9.6 `PREREG_CML2`: `2*10^7`-Context Measurement of the Cascade Merger and LO Memo (participant-run, submission `7794b71a`)
Protocol sealed before execution (SHA-256 `51e6868b098be0ca734dcb9e1b9d778fb91857875352a6375e0f3d10a382d4f9`; harness SHA-256 `2d91ef41f71424bda23463b00de1f83b16a52a1400ed16a2fdaac1cb2d49e497`). Walker: the candidate `experiments/frontline.py` before the ledger constants were updated (SHA-256 `b8cb246e4379fa23a2c6739882badad11eb5158f9af398c2e7ffd4b370468df9`). It differs from the shipped file only in `WVAR_BOUND`, `SLV_BOUND`, `N_TOTAL_PROOF`, `K_T` and two docstring lines, none of which the walk reads. Reference walker: the `PREREG_H23X` walker (SHA-256 `1b90b47168b094733bcdb4ffae3555ad605741121f4775d5ea50801e5de2a28c`). Context `i` of arm `X` uses seed `b'PREREG_CML2_' + X + pack('<Q', i)` and runs `walk_context(seed, verify_all = False)`. Every solver call is re-run with `ref = True` (inherited `H23` walk and per-hisol LO walk), and every 50th context is re-walked by the reference walker. Rule fixed in advance: `ceil(pooled mean + 6 SE)` for both `W_var` and `U_solver`, adopted only if each arm has `mean + 4 SE <=` the bound, both mismatch counts are `0`, and `max W_var <= W_CTX_CAP`.

| Metric (`PREREG_CML2`) | Arm A (`10^7`) | Arm B (`10^7`) | Pooled (`2*10^7`) |
| :--- | ---: | ---: | ---: |
| `W_var / ctx` (cascade merger) | `7,828.689161 ± 0.171616` | `7,828.313562 ± 0.171564` | `7,828.501361 ± 0.121332` |
| `U_solver / ctx` (H23X + LO memo) | `524.982525 ± 0.236290` | `524.643628 ± 0.236279` | `524.813077 ± 0.167079` |
| `U_solver / ctx`, inherited solver on the same calls | `887.916256 ± 0.475187` | `887.170591 ± 0.475071` | `887.543423 ± 0.335967` |
| `live / ctx` (report only) | `297.311365 ± 0.007445` | `297.303830 ± 0.007442` | `297.307598 ± 0.005263` |
| max `W_var` / max `U_solver` per context | `11,727` / `13,407` | `11,248` / `14,552` | `11,727` / `14,552` |
| solver calls / real roots / halts | `8,352,165` / `522` / `0` | `8,350,763` / `591` / `0` | `16,702,928` / `1113` / `0` |
| solver `(leaves, roots)` mismatches | `0` | `0` | **`0`** |
| reference-walker contexts / mismatches | `200,000` / `0` | `200,000` / `0` | `400,000` / **`0`** |

Result: **`WVAR_BOUND = 7,830`** (pooled `+12.35 SE`) and **`SLV_BOUND = 526`** (pooled `+7.10 SE`). The inherited-solver column reproduces the `PREREG_PY100M` value `887.147 ± 0.150`, and `live` agrees with Sections 9.3 and 9.5. A first version of this protocol (`PREREG_CML`, seed prefix `b'PREREG_CML_'`) crashed after one progress line because its harness re-wrapped the solver for each chunk. v2 fixes the wrapper and uses fresh seeds; no v1 number is used. An earlier cascade-only run (`PREREG_CASC`) was aborted after one chunk once the combined walker existed; none of its numbers are used either. *(The `PREREG_H23X` harness had the same per-chunk re-wrapping. There it only repeated the reference-solver computation: each chunk's own counters, and so the reported numbers, are unaffected.)*

### 9.7 `PREREG_FUSE`: `2*10^7`-Context Measurement of the Fused `H16 x H20` Solver (participant-run, this submission)
Protocol sealed before execution (SHA-256 `703c9b6377ec30ddb1be9ac7c32052edb62ea9b47287ff71a000ebdd6da58aee`; harness SHA-256 `dcefb8b187312fb62c509b3cd594424dc086f325e0d34dcf23b187cfc1fcd0c2`). Walker: the candidate `experiments/frontline.py` before the ledger constants were updated (SHA-256 `27221cf8462dddd53ccd7a50a690b214f43125430739e4fbac631ce9bbc1e4f4`). It differs from the shipped file only in `SLV_BOUND`, `N_TOTAL_PROOF`, `K_T` and two docstring lines. Reference walker: the shipped `frontline.py` of `7794b71a` (SHA-256 `3dc58f550d36e4e9f5166689789e74351306ecdcf4a76ab73229a6727e0c8ed7`). Seeds `b'PREREG_FUSE_' + X + pack('<Q', i)`; `walk_context(seed, verify_all = False)`. Every solver call is re-run with `ref = True`, and every 50th context is re-walked by the reference walker. Rule fixed in advance: `SLV_BOUND = ceil(pooled mean + 6 SE)`, adopted only if each arm has `mean + 4 SE <= SLV_BOUND` and both mismatch counts are `0`.

| Metric (`PREREG_FUSE`) | Arm A (`10^7`) | Arm B (`10^7`) | Pooled (`2*10^7`) |
| :--- | ---: | ---: | ---: |
| `U_solver / ctx` (fused `H16 x H20`) | `488.519835 ± 0.224691` | `488.167667 ± 0.224557` | `488.343751 ± 0.158833` |
| `U_solver / ctx`, inherited solver on the same calls | `888.262971 ± 0.475576` | `887.228077 ± 0.474968` | `887.745524 ± 0.336068` |
| `W_var / ctx` (unchanged walk; report only) | `7,828.495413 ± 0.171646` | `7,828.229152 ± 0.171628` | `7,828.362282 ± 0.121366` |
| `live / ctx` (report only) | `297.306362 ± 0.007443` | `297.304037 ± 0.007445` | `297.305200 ± 0.005264` |
| solver calls / roots / halts | `8,353,604` / `547` / `0` | `8,353,503` / `607` / `0` | `16,707,107` / `1154` / `0` |
| solver `(leaves, roots)` mismatches | `0` | `0` | **`0`** |
| reference contexts / mismatches | `200,000` / `0` | `200,000` / `0` | `400,000` / **`0`** |
| `U_solver / ctx` on reference contexts: `7794b71a` vs fused | | | `525.216` vs `488.694` |

Result: **`SLV_BOUND = 490`** (pooled `+10.43 SE`). `W_var` agrees with `PREREG_CML2` (`7,828.501 ± 0.121`).

### 9.4 Sibling Roots and Context Clustering (`H1'(ii)`)
A diagnostic run of `7.2*10^6` further contexts recorded every real root together with its rebuilt counter-instance message pair: `z14 = rol(h1, 16) ^ E1_STAR_ODD`, `a2 = rol(z14, 8) ^ C2_d1`, `w0 = a2 - C2_a1 - C2_b1`, `t = rol(K0_d1, 16) ^ (IV0 + IV4 + w0)`, `w1 = S0 - K0_a1 - K0_b1`, with the other words as in `build_root_pair` but `flags = 3`. For every root the two 2-round compressions agree on words `{0, 2, 5, 7}`, and word 4 of the output difference always equals `ror(word 1, 8)`.

| Statistic (`7.2*10^6` contexts) | Value |
| :--- | ---: |
| Contexts with roots / roots | `221` / `429` |
| Root-level `E[R(R-1)]/E[R]` | `1.88` |
| Sibling pairs (all in the same lane) | `404` |
| `h1` Hamming distance of siblings (`1, 2, 3, >=4`) | `209, 92, 51, 52` |
| Sibling pairs with equal 128-bit output difference | **`0`** |
| Sibling output-delta weight (min / median / mean) | `4 / 32 / 32.1` |

A full collision needs a zero output difference; a sibling of a successful root succeeds only if its output delta to that root is zero. No sampled pair had a zero delta, the single-bit sibling types average about `22` differing independent bits, and `95%` of pairs differ in at least `10` bits. This supports `c` well below `0.0035` (so `rho_c ~ 1.88 c <= 0.0065`) but cannot prove it: the 95% upper confidence bound from `0/404` alone is `c <= 0.0074`. We therefore keep the inherited allowance rather than tightening it, and we flag the intermediate submission `c66295a4`'s `rho_c <= 2^{-16}` as unsupported.

---

## 10. Heuristic Disclosures, Sensitivity Analysis, and Honest Limitations

### 10.1 Three Declared Heuristics (`claim.json`)
1. **`H1prime-rate-and-dependence` (score-critical):** (i) Per-context expected good valid trials `E[N_c] >= L_MIN * ((2^{19} - 1)/2^{19}) * FACTOR / 2^{96}` with `L_MIN = 297.28` (`PREREG_PY100M_L`, Section 9.3, including `skipped_d3`) and `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770` (`97.00%` of `R_eff_live = 2^{42}`, `97.09%` of the exact `0.999103 * 2^{42}` emitted-`Y4` mean); (ii) context-level clustering `rho_c <= 0.0065` (inherited value), converted into `exp(-0.99675 lambda)` by the exact Bonferroni inequality of Section 8.4; same-lane sibling roots make `rho_c ~ 1.88 c` and Section 9.4 gives the sibling evidence (`0/404` equal output differences). No `H1'(iii)` straddling heuristic is needed (zero straddling contexts!).
2. **`H4prime-outer-work` (supporting):** Expected per-context variable outer work with the cascade merger `E[W_var(C)] <= 7,830` (`PREREG_CML2` pooled `7,828.501 ± 0.121`, Section 9.6; the inherited merger measured `7,977.186 ± 0.046` in `PREREG_PY100M`). Failure can only trigger the deterministic `W > WB` halt (lowering success probability, never violating `time_log2`).
3. **`H5exec-executed-solver-work` (supporting):** Expected per-context metered solver debit of the solver with `H23X`, the LO memo and the fused `H16 x H20` rows `E[U_solver(C)] <= 490` (`PREREG_FUSE` pooled `488.344 ± 0.159`, Section 9.7; `7794b71a` measured `524.813 ± 0.167` in `PREREG_CML2`, Section 9.6; `H23X` alone measured `677.804 ± 0.132` in `PREREG_H23X`, Section 9.5). Failure can only trigger the deterministic `CREDIT < CM_MAX` halt (lowering success probability, never violating `time_log2`).

### 10.2 Sensitivity Table
| Perturbation / Alternative Accounting | Resulting `time_log2` | `memory_log2_bytes` | Scalar Score | Delta vs. Claim |
| :--- | ---: | ---: | ---: | ---: |
| **Claimed (+ fused `H16 x H20`)** | **`49.87180`** | **`19.98869`** | **`49.87180`** | `0.00000` |
| Base `7794b71a` (cascade merger + LO memo) | `49.87543` | `19.98869` | `49.87543` | `+0.00363` |
| Base `373a9775` (Lemma H23X only) | `49.90542` | `19.98869` | `49.90542` | `+0.02999` |
| Inherited solver (`SLV_BOUND = 889`, `CM_MAX = 3,000,000`), i.e. base `2517595c` | `49.92608` | `19.98869` | `49.92608` | `+0.02066` |
| Hypothetical hidden extra op per group (`C0_EVAL_7 = 28`, `U_CTX_FIXED = 6,099`) | `49.93846` | `19.98869` | `49.93846` | `+0.01238` |
| Inherited `31`-op `C0_EVAL_7` kernel (`U_CTX_FIXED = 6,219`) | `49.94998` | `19.98869` | `49.94998` | `+0.02390` |
| `H4'`/`H5exec` reverted to inherited `7,986` / `914` | `49.92928` | `19.98869` | `49.92928` | `+0.00320` |
| `L_MIN` reverted to inherited `296.87` | `49.92807` | `19.98869` | `49.92807` | `+0.00199` |
| No extra success margin (`lambda` at the bare minimum) | `49.92582` | `19.98869` | `49.92582` | `-0.00026` |
| `H1'(i)` factor tightened `97% -> 95%` | `49.95612` | `19.98869` | `49.95612` | `+0.03004` |
| `H4'` & `H5_exec` both `+5%` higher | `49.96851` | `19.98869` | `49.96851` | `+0.04243` |
| `L_MIN` tightened `-5%` | `50.00003` | `19.98869` | `50.00003` | `+0.07395` |
| `H4'` & `H5_exec` both `+10%` higher | `50.00982` | `19.98869` | `50.00982` | `+0.08374` |
| `H1'(i)` factor tightened `97% -> 90%` | `50.03410` | `19.98869` | `50.03410` | `+0.10802` |
| If inherited interactive SAT peak (`16 MiB`) were priced for Phase 0 | `49.92608` | `24.00000` | `53.92608` | `+4.00000` |

### 10.3 Honest Limitations
- No full 256-bit 2-round BLAKE3 collision is exhibited; the full joint event (`~2^{-54}` per live step, `~2^{-45.8}` per context) is unreachable by direct simulation (though `43` real 32-bit `E3 + Q*_0` roots and `3,494` real 32-bit unfiltered `E3` roots on `62 vs 64 B, flags = 3` are directly produced and verified).
- `H1'`, `H4'`, and `H5_exec` are explicit unproved heuristic premises anchored on exact finite coupled counts (`exact_L_count`, `exact_pinned_om_counts`, `Lemma Y4_4_12`, `analyze_y4lo_walsh`), the participant C++ run `PREREG_GEN5_NUCLEAR`, and the participant reference-walker runs of Sections 9.3-9.4, all outside the organizer sandbox. `H1'(ii)` in particular depends on the sibling-root conditional success `c`, which is supported (`0/404`) but not measured to the needed precision.
- Organizer digest verification checks only the exact 128-bit root-instance (`t = 0, flags = 11`) half-collision on words `{0, 2, 5, 7}` of 62-vs-64-byte pairs; it does not verify non-root counter-instance half-collisions or attack cost.
