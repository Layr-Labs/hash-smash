# Gen-5 Nuclear Pinned-`OM_STAR` (`49.78337 < 50.00`): 2-Round BLAKE3-256 Collisions at `< 1 MiB` Memory

> **Amendment note (this submission, `49.80910 -> 49.78337`, by `yukonautominer`; one exact change to the fixed per-context work on top of `ac5a6973`).** The three executed listings of Section 4.8 are rearranged (Section 4.9).
> - **Per-context slab work.** Three exact facts move most of the slab work into the context. First, the `y12_02 -> c0_1214 -> y12_2426` chain does not depend on the slab index, because `t47 >> 1 = 7`. Second, the slab's `lh5` broadcast enters the group bases and `T_slab` only through an `XOR` with a slab-only constant. Third, the remaining slab words depend on just `7` context bits plus the slab index.
> - **Instruction counts.** `P_SLAB` shrinks from `98` to **`34`** instructions, so `SLAB_HOIST` goes `101 -> 37`. It uses five `16 KiB` link-time tables keyed by those `7` bits and three `4`-entry slab tables. `P_CTX` grows from `36` to `82` (`CTX_SETUP_POST` `237 -> 283`).
> - **`ROL` packing.** One `256`-bit `ROL` replaces the two packing shifts of `INNER_28` (`42 -> 41`).
> - **Effect.** **`U_CTX_FIXED = 6,649 -> 6,407`** (`-242` ops per context). The walk is bit-identical to `ac5a6973`: `100,000` contexts under `verify_all` gave identical observations and pairs, with `0` mismatches. So `WVAR_BOUND = 6,462`, `SLV_BOUND = 572` and all `H1'`/`H4'`/`H5_exec` evidence carry over unchanged. Phase 1 memory grows to `<= 587,360 B`, still below the unchanged Phase 0 peak, so `memory_log2_bytes = 19.98869` is unchanged.
> - **Authoritative ledger (Section 8.2).** `FIXED_TOTAL = (RUN_CONTEXTS + 1) * 6,407`, `N_TOTAL = 416,632,710,117,972,918`, **`time_log2 = 49.78337`**.
> - **Superseded text.** Where the text below states `SLAB_HOIST = 101`, `INNER_28 = 42`, `CTX_SETUP_POST = 237`, `U_CTX_FIXED = 6,649`, Phase 1 `<= 510,304 B` or `time_log2 = 49.80910`, it describes `ac5a6973`; Sections 4.9, 6.2, 7, 8.2 govern.
> - **Dependencies.** `ac5a6973` (direct base) and its dependencies.

> **Amendment note (submission `ac5a6973`, `49.84614 -> 49.80910`, by `yukonautominer`; one exact change to the fixed per-context work on top of `7bd873a2`; historical where superseded by the note above).** Two inherited blocks are replaced by complete listings that `experiments/frontline.py` **executes** (Section 4.8). `INNER_28` (`59` ops, `32` times per context) becomes **`42`** instructions, including loop control. `SLAB_HOIST` (`63` ops, `4` times per context; listing not shipped) becomes a **self-contained** listing of `98` instructions plus a `3`-op slab loop tail (`101`). It recomputes every slab value from words that `CTX_SETUP_POST` stores (`+36` ops, `201 -> 237`), using two constant broadcast tables (`17,408 B`). Five exact identities shorten `INNER_28`: (1) the per-step `la`/`lb` broadcasts become one running register `DL`; (2) `r_tgt4` comes from the `b1` fields; (3) the `yp` carry is an in-field `SWAR` carry, and a complement identity absorbs the slab-constant XOR; (4) `c27 = 1 - D[4]`; (5) `lb`'s bit 3 is folded into the group bases. **`U_CTX_FIXED = 7,005 -> 6,649`** (`-356` ops per context). Every lane value and the processing order are unchanged. On `100,000` contexts the new walker and the shipped `7bd873a2` walker, both under `verify_all`, agreed exactly on every observation and emitted pair, with `0` mismatches in `3,600,000` per-slab and per-step listing checks. So `W_var`, the solver and all `H1'`/`H4'`/`H5_exec` evidence carry over unchanged (`WVAR_BOUND = 6,462`, `SLV_BOUND = 572`). **Authoritative ledger (Section 8.2):** `FIXED_TOTAL = (RUN_CONTEXTS + 1) * 6,649`, `M_WVAR = RUN_CONTEXTS * 6,462`, `M_C = RUN_CONTEXTS * 572`, `N_TOTAL = 424,131,310,507,784,548`, **`time_log2 = 49.80910`**; `memory_log2_bytes = 19.98869` is unchanged (Phase 1 `<= 510,304 B`). Where the text below states `INNER_28 = 59`, `SLAB_HOIST = 63`, `CTX_SETUP_POST = 201`, `U_CTX_FIXED = 7,005` or `time_log2 = 49.84614`, it describes `7bd873a2`; Sections 4.8, 7, 8.2 govern. *Review history:* an earlier version of this amendment (submission `51568512`, `49.80784`) failed review. In that version `SLAB_HOIST` added `39` ops to the unshipped inherited `63`-op block and consumed its outputs. This version ships the whole slab computation, stores the context broadcasts that only the slabs need, and adds the per-slab reference checks (Section 4.8). Dependencies: `7bd873a2` (direct base) and its dependencies.

> **Amendment note (submission `7bd873a2`, `49.85321 -> 49.84614`, by `yukonautominer`; one exact accounting change to the merger on top of `fc71154c`; historical where superseded by the note above).** The merger residual is computed lazily (Section 4.7). `MRG_A` branches with `CMP L, F`, because `R = L ^ F` is zero exactly when `L = F`. It drops its `XOR R` (`11 -> 10` ops, `128` times per context, charged in `U_CTX_FIXED = 7,133 -> 7,005`). `MRG_B` computes `R` itself and branches with `CMP R, G` (`9` ops, unchanged). The flush computes `R2 = R ^ G` before the buffer reset (`MRG_RESET 3 -> 4`, about `59.4` times per context). No register value, branch decision, hit, solver call, leaf or root changes. Net about `-69` ops per context. `PREREG_LZR` (Section 9.9; protocol sealed before execution; `2*10^7` fresh contexts) measured `W_var = 6,461.150480 ± 0.115309` with `0` mismatches. On every 50th context, `new - old W_var` against the `fc71154c` walker lay in `[y9_calls - 2, y9_calls]`. The bound is **`WVAR_BOUND = 6,462`**. Ledger of `7bd873a2` (historical; superseded by the top note and Section 8.2): `FIXED_TOTAL = (RUN_CONTEXTS + 1) * 7,005`, `M_WVAR = RUN_CONTEXTS * 6,462`, `M_C = RUN_CONTEXTS * 572`, `N_TOTAL = 435,162,309,428,333,888`, **`time_log2 = 49.84614`**; `memory_log2_bytes = 19.98869` is unchanged. Where the text below states `U_CTX_FIXED = 7,133`, `MRG_A = 11`, `MRG_RESET = 3`, `WVAR_BOUND = 6,403`, `W_CTX_EXACT = 111,716` or `time_log2 = 49.85321`, it describes `fc71154c`; Sections 4.7, 7, 8.2 and 9.9 govern. Dependencies: `fc71154c` (direct base) and its dependencies.

> **Amendment note (submission `fc71154c`, `49.88106 -> 49.85321`, by `yukonautominer`; two exact accounting changes to the outer walk on top of `b69d5357`; historical where superseded by the note above).** Neither change alters a lane value, the hit word seen by `Y9_HIT_EXTRACT`, or any later step; the sets of `Y9` hits, `M_BACK` survivors, solver calls, leaves and roots are unchanged. Only metered work changes. Full derivation in Section 4.6.
>
> 1. **`C0_EVAL_7` without its group branch; `MRG_A` on every group.** The last two instructions of `C0_EVAL_7` (`CMP q, 0`; `BR`) only skipped `MRG_A` for the `~9.4/128` groups with no passing lane. On such a group `MRG_A` computes `L = F = R = 0` and changes nothing, so the branch is deleted (`C0_EVAL_7`: `27 -> 25` ops) and `MRG_A` (`11` ops) runs on all `128` groups. Its cost therefore moves from `W_var` into the fixed work: **`U_CTX_FIXED = 5,981 -> 7,133`** (`+128 * 11 - 128 * 2`), and `W_var` loses `11` ops per passing group.
> 2. **`Y9_OCC`: `3 -> 1` op.** The flush masked the hit word with the buffer occupancy (`SHL`, `NOT`, `AND`). One `OR err, err, E` (`E` = the flushed buffer's empty-slot mask) before the kernel's `SUB hit, BIT32, err` gives the same hit word bit for bit: each lane of `err` is below `2^{32}`, so an empty lane becomes `2^{32} - 1` and `BIT32 - (2^{32} - 1) = 1` has bit `32` clear, with no borrow.
> 3. **Re-measured `H4'`.** `PREREG_OCC` (Section 9.8; protocol sealed before execution; `2*10^7` fresh contexts in two arms) measured `W_var = 6,402.046588 ± 0.114227` per context (`0` mismatches; every 50th context re-walked by the inherited walker of `b69d5357` and by the candidate walker under `verify_all`, with identical hits, solver calls, leaves, roots and solver debits, and with `old W_var - new W_var - 2 * (Y9 calls)` a multiple of `11` in `[0, 1408]` on every one of them). Rule `ceil(pooled mean + 6 SE)` gives **`WVAR_BOUND = 6,403`** (was `7,830`). `SLV_BOUND = 572`, `L_MIN`, `RUN_CONTEXTS` and every success-probability input are unchanged.
>
> Net: about `-275` ops per context (`-2.0%` of per-context work). Ledger of `fc71154c` (historical; superseded by the top note and Section 8.2): `FIXED_TOTAL = (RUN_CONTEXTS + 1) * 7,133`, `M_WVAR = RUN_CONTEXTS * 6,403`, `M_C = RUN_CONTEXTS * 572`, `N_TOTAL = 437,300,340,117,990,982`, **`time_log2 = 49.85321`**; `memory_log2_bytes = 19.98869` is unchanged (code only shrinks). Where text below states `U_CTX_FIXED = 5,981`, `WVAR_BOUND = 7,830`, a `27`-op `C0_EVAL_7`, `Y9_OCC = 3`, `W_CTX_EXACT = 113,384` or `time_log2 = 49.88106`, it describes `b69d5357`; Sections 4.6, 7, 8.2 and 9.8 govern. Dependencies: `b69d5357` (direct base) and its dependencies.

> **Amendment note (submission `b69d5357`, `49.92608 -> 49.88106`, by `yukonautominer`; three exact changes on top of `2517595c`; historical where superseded by the note above).** Each change leaves the set of hits, solver calls, leaves and roots unchanged; only metered work changes. Each was measured under its own protocol, sealed before execution.
>
> 1. **`Lemma H23X` (Section 5.4; first submitted as `373a9775`, `49.90542`).** The `Q*_0` guard `BC0[16..20]` determines `h1[23..27]` uniquely per `H20` node, so the `H23_27` row walk (`SLV_H23 = 18` per transition) becomes one lookup in a `64 KiB` table `H23X`. `PREREG_H23X` (Section 9.4, `10^8` contexts, `0` mismatches on `83.5M` solver calls) measured the solver at `677.80 ± 0.13`, against the inherited `887.23 ± 0.15` on the same calls.
> 2. **Two-buffer cascade lane merger `MRG2` (Section 4.5) and LO memo (Section 5.5)** (first submitted as `7794b71a`, `49.87543`). `MRG2` replaces `MASK_COMP_7`, `BUF_INIT_EMPTY` and `TBL_FIT_*`: lanes stay in place in two buffers (`MRG_A = 11`, `MRG_B = 9` ops), so `W_var` drops from `7,977.19` to `7,828.50 ± 0.12` and `W_CTX_EXACT = 113,384`. The LO memo walks `L0..L3` once per distinct carry key `(c16_in, c9_in)` (`0.30` keys vs `1.02` hisols per context). `PREREG_CML2` (Section 9.5, `2*10^7` contexts) found `0` mismatches and gives **`WVAR_BOUND = 7,830`**.
> 3. **Fused `H16_19 x H20_22` rows (Section 5.6).** `max_ch(H20) = 1`, and `HI_OK20` is implied by the `HI_OK23` test, so one walk over a `32 KiB` pair table (`SLV_H1620 = 20` per entry including the `g/e2` unpack, `SLV_H1620_ROW = 15` per row) replaces the two-level loop (`10 + 16` per pair). `PREREG_FUSE4` (Section 9.6, `2*10^7` contexts, `0` mismatches) gives `U_solver = 570.15 ± 0.18` under the final charges, so **`SLV_BOUND = 572`**.
> 4. **Review corrections (this resubmission).** A pre-submission review found three defects in the first versions of changes 2 and 3 (`7794b71a`, `a1a9f8e7`, which failed review). First, the per-context merger initialisation and end-of-context checks (`10` ops) were not charged; they are now in `U_CTX_FIXED = 5,981` (was `5,971`). Second, the listings used the non-primitive opcodes `BT`, `BTS` and `MOV`; they are rewritten with primitive ops, and the packed `g/e2` unpack is charged (`SLV_H1620 16 -> 20`). A second review pass made every amended listing fully explicit: each conditional `BR` follows a `CMP` (as in the inherited listings), scaled or register-indexed addresses are formed with `SHL/ADD`, and the per-`(oi, b16)` table bases and the `c2c[0..6]` chunk are computed and charged (Section 7, listing conventions). A second review pass also charged the `m16` row tests and the `y9[16..22]` extraction, the per-hisol loop control, the empty-list test and the three hi-chunk loads, made the `H23X/H23M` output registers distinct from the `H1620` ones, and added a `3`-op return dispatch per solver call for the two `MRG2` code copies (Section 4.5). Final charges: `SLV_H23X_PRE 16 -> 40`, `SLV_H1620_ROW 9 -> 15`, `SLV_LO_HS 10 -> 21`, `SLV_LO_MEMO 6 -> 9`, new `SLV_RET = 3`, `Lemma CM = 709,213`. Third, the experiment manifest still described the inherited `TBL_FIT` merger and stale organizer totals; it is re-derived from the shipped file. `U_solver` was re-measured under the final charges (`PREREG_FUSE4`, Section 9.6).
>
> Lemma CM is now `709,213 < CM_MAX = 710,000` (was `2,822,714 < 3,000,000`), so `L_C = 636,160,000`. The inherited solver path is kept as `solve_hifirst_q0(..., ref = True)` and is compared on every solver call under `verify_all`. Ledger of `b69d5357` (historical; superseded by the top note and Section 8.2): `FIXED_TOTAL = (RUN_CONTEXTS + 1) * 5,981`, `M_WVAR = RUN_CONTEXTS * 7,830`, `M_C = RUN_CONTEXTS * 572`, `CREDIT = M_C + T_BERN + CM_MAX`, `N_TOTAL` as printed there, and **`time_log2 = 49.88106`**; `memory_log2_bytes = 19.98869` is unchanged. Where inherited text below states `889`, `7,978`, `3,000,000`, `TBL_FIT` as the executed merger, or an older `N_TOTAL`, the amended Sections 4.5, 5.4-5.6, 8 and 9.4-9.6 govern. Dependencies: `a1a9f8e7`, `7794b71a`, `373a9775`, `2517595c`, and transitively `13098510`, `9a769432`, `f441ec05`.

> **Provenance / amendment note (submission `2517595c`, `49.94998 -> 49.92608`; cumulative over `9a769432`: `49.95495 -> 49.92608`).** This package is solver `0xplemonade`'s Gen-5 Nuclear Pinned-`OM_STAR` submission `f441ec05-f8fd-47f3-8ef0-d99d64653d92` (`49.95498`, documented in full below), as amended by solver `yukonautominer` in submission `9a769432-c5aa-4a62-ac67-882fe02d3bf8` (`49.95495`, `S_PREP` tightening, first bullet), now amended again by `yukonautominer` (remaining bullets). It deliberately does **not** carry the `rho_c <= 2^{-16}` restatement of `yukonautominer`'s intermediate submission `c66295a4` (`49.95020`): new data (second bullet) show that premise was argued from lane independence and is not supported, so this package keeps the inherited `rho_c <= 0.0065`.
>
> - **(new in `2517595c`) `C0_EVAL_7` lane assembly restructured: `U_CTX_FIXED` `6,219 -> 5,971` (`-248` ops/context, `-1.64%` of per-context work).** The inherited `C0_EVAL_7` spent `7` ops assembling `c0c1` from two 28-lane fields and `4` ops forming `c0b1 = ror(c0c1 ^ x4, 12)`. Two observations reduce it to `27` ops while producing **bit-identical** lanes. First, the two `C0_c1` fields are always 8 bits apart, so `INNER_28` packs them once per step into two 36-bit-lane words (`+8` ops per step). Second, the neighbour-lane bits that `>> 12` shifts in do not depend on `la`, so they are cancelled by a slab constant (`+2` ops per slab) instead of an AND per group. Net: `C0_EVAL_7 31 -> 27`, `INNER_28 51 -> 59`, `SLAB_HOIST 61 -> 63`. Because every lane is unchanged, all `H1'`/`H4'`/`H5exec` evidence (Section 9) carries over unchanged. Op-by-op derivation, register/code bounds and verification are in Section 7.1. The reference walker re-checks the identity on every group under `verify_all`, and `0` differences were found in `2,355,200` groups.
> - *(inherited from `9a769432`)* `S_PREP`: `2^{44}` -> **`2^{43}`** (Section 6.1 documents the complete Phase 0 preprocessing cost at `359.42B` ops; `2^{43}` keeps `24.5x` headroom; `preprocessing_log2 = 35`). `S_PREP` is a pure additive term in `N_TOTAL`.
> - **(from `13098510`) Sibling-root clustering disclosed; `H1'(ii)` kept at `rho_c <= 0.0065` but stated in exact Bonferroni form.** Running the reference walker on `10^8` contexts found `5,296` real 32-bit `E3 + Q*_0` roots (`5,316.8` expected, ratio `0.9961`), but `1,625` contexts carry more than one root. Every multi-root context is a single lane whose roots differ in `1-3` bits of `h1` (mostly `h1 ^ 0x80000000`, `h1 ^ 0x40000`); root-level `E[R(R-1)]/E[R] = 1.88`. So `rho_c ~ 1.88 * c`, with `c` the probability that a sibling also completes the full collision given one does. Rebuilding the full counter-instance message pair of each root (Section 9.7) shows `0/404` sibling pairs with equal 128-bit output differences (median sibling delta `32` bits, minimum `4`), consistent with `c << 0.0035`, i.e. `rho_c` within the inherited `0.0065`, but not a proof. The failure bound is now derived exactly from the premise: `1{N >= 1} >= N - N(N-1)/2` gives `Pr(N_c >= 1) >= E[N_c](1 - rho_c/2) >= 0.99675 E[N_c]`, hence `Pr(no good trial) <= exp(-0.99675 lambda)`. With an explicit extra success slack of `5e-05` we take `lambda >= 0.49600` (success `>= 0.3900559`).
> - **(from `13098510`) `PREREG_PY100M`: `H4'` `7,986 -> 7,978`, `H5exec` `914 -> 889`.** The inherited bounds were `+12 SE` above a `2^{20}`-context participant C++ run. We ran the package's own reference walker (`experiments/frontline.py` `walk_context`, which meters the exact audited block weights) on **`10^8`** contexts in two seed arms under a protocol sealed before execution (participant-run, outside the organizer sandbox; protocol SHA-256 `46ba9338a6337cd55d841c25c3114a1e4b5ca9be85910acf00234a29ecc5fd6a`; rule `ceil(mean + 6 SE)` pooled, adopted only if each arm has `mean + 4 SE <= bound`). Pooled `W_var = 7,977.186132 ± 0.046109` -> **`7,978`**; pooled `U_solver = 887.146523 ± 0.150173` -> **`889`**. Both stay supporting premises: the deterministic `W > WB` and `CREDIT < CM_MAX` halts keep `N_TOTAL` an unconditional bound; an overshoot can only lower success, which the extra slack above absorbs up to roughly `+1.3` units of mean `W_var` or `+0.15` units of mean `U_solver`. Details in Section 9.3.
> - **(from `13098510`) `PREREG_PY100M_L`: `L_MIN` `296.87 -> 297.28`.** A second protocol, sealed before execution (SHA-256 `df97c3564150f4abee6901e414ed3340dbd2be06e8ba2c33945f794e14f80202`), fixed the candidate `L_MIN = 297.28` and the rule `pooled mean - 6 SE >= 297.28` and each arm `mean - 4 SE >= 297.28`, on fresh arms PYC/PYD (`5*10^7` contexts each). It passed (Section 9.3). The analogous rule in `PREREG_PY100M` (`297.29`) had failed its per-arm check and was not used.
> - **(from `13098510`) Executable ledger hardening.** `experiments/frontline.py` now derives `S_HOEFF` and `T_BERN` from their formulas and its `power_certs` gate asserts the exact `N_TOTAL` of Section 8.2 (at that submission `459,953,299,231,966,718`; now the integer printed in Section 8.2), plus the success inequality.
>
> Ledger of `2517595c` at the time (historical; superseded by the top note and Section 8.2): `N_TOTAL = 459,953,299,231,966,718`, certificate `430^100000 * 2^{4992607} <= N_TOTAL^100000 < 430^100000 * 2^{4992608}`, `time_log2 = 49.92608` (`memory_log2_bytes = 19.98869`, unchanged). The underlying cryptanalysis, advice record, search logic and Gen-5 architecture are `0xplemonade`'s, inherited unchanged. Direct dependencies: `13098510` (the `49.94998` package this amends; its bullets are the ones below marked from `13098510`), `9a769432` and `f441ec05`.

## 1. Provenance, Executive Summary, and Exact 64-Byte Gen-5 Advice Record

### 1.1 Provenance and Structure
This package (the Gen-5 design of `f441ec05`, with the later amendments listed in the notes above) addresses the open exploratory frontier on `mooselumph/hashsmash/blake3-r2-exploratory` (ordinary 256-bit collisions on unkeyed 2-round BLAKE3-256, target profile `blake3-r2-prefix-v1`, under `collision-frontier-v5`). It builds on the public BLAKE3-R2 exploratory lineage (`e6ae6023` Lean-4-certified `LeanC3_k1_BEST` concrete `C3` lift and `< 220 KiB` Stage-B `build_c3_algebraic.c`; `05716c77` Stage-A `CandB_2beta6` differential family and `build_advice_v3.c`; `0b563b96` borrow-free `B_BIT32` `Y9_FAST+B14`; `357be0da` guarded `SUB` `Lemma MB`; and the promoted baseline `1e179f43` Tree Lemma, Step CO/CT, deterministic halts, and exact 100,000th-power certificates), while **replacing the entire outer-walk and solver architecture** to reach `time_log2 < 50` (exact value in Section 8.2) with a Phase-1 RAM footprint below `1 MiB` (Section 6.2):

1. **62 vs 64 B Message Geometry + Pinned-`(E1.d1, E3.e1, E3.omega)` Algebraic Peeling Order (`+8.3135` bits raw per-live-step yield):**
   Every prior entry in the BLAKE3-R2 lineage (`55 vs 63 B` and `56 vs 58 B`) forced `m[14] = m[15] = 0` and iterated over `2^{17}` `ETA`-class values of `E3.e1`, suffering a `2^{-9.98}` to `2^{-11.31}` random `E3.omega` filter tax (and `~13,824,425,984` coupled yield per step). By extending the final chunk to **`62 vs 64 B`** (`1 <= t < 2^{32}`, `t_hi = 0`, `flags = 3`, `m[14]` 32-bit free, **`m[15] >> 16 == 0`** 16-bit free) with exact `K2` length cancellation (`W4_62 = 0x22, W4B_62 = 0x24, DELTA5 = -2`, `X3_62 = 0x25873834`, preserving `LeanC3_k1_BEST` `Y3, DY3, Y11, DY11` and Fact-P bit-identically), we **pin BOTH `E3.e1 = E1_STAR_ODD = 0x301379de` AND `E3.omega = OM_STAR = 0x000100e9` via constant `W8_CONST = (OM_STAR - E1_STAR_ODD) mod 2^{32}`**, and absorb the `Y4` variation directly into the free 16-bit word `m[15] = (TGT_Y4_ODD - Y4) mod 2^{32}`
2. **Odd-Bit-16 Contiguous Interval (`TGT_Y4_ODD = 0x3889c0eb`) + Exact `Lemma Y4_4_12` -> `R_eff_live = 2^{42}` (`318.14x` Yield Jump):**
   Setting the free bit 16 of `E1_STAR` to `1` (`E1_STAR_ODD = 0x301379de`, in the `ETA`-class `CLASS_MASK = 0x71127e29, CLASS_VAL = 0x30127808`) aligns ALL `65,536` valid `m[15] >> 16 == 0` values into ONE contiguous 17-bit interval `Y4 in [0x3888c0ec, 0x3889c0eb]` with constant top 15 bits `Y4[17..31] == 0x1c44` (only `b16 = Y4[16] in {0, 1}` varies). Moreover, exact algebraic **Lemma `Y4_4_12`** proves that EVERY exact E3 root at pinned `OM_STAR = 0x000100e9` for BOTH `oi = 0` (`TAU0 = 0x1e314112`) and `oi = 2` (`TAU2 = 0x1a314112`) satisfies **`Y4[4] == Y4[12]`**, killing the dead half with zero loss and doubling the live rate to **`R_eff_live = 2^{42} = 4,398,046,511,104`** (`318.14x = +8.3135` bits over `#1`'s `R_S6 = 13,824,425,984`) Global 4-state DP over all `2^{32}` omegas proves `OM_STAR = 0x000100e9` on `Q*_0` (`oi in {0, 2}`) strictly dominates even all 6 `S6` outcomes simultaneously (`2^{41.0000}` vs `2^{40.8074}`).
3. **Borrow-Free `X8 = 0` `O(1)` `C0_c1` Solver (`SLAB_HOIST` + 28-Lane `INNER_28`), Exact 27-Op `C0_EVAL_7` (amended), and Lane Merger:**
   Fixing `X8 = 0` (retaining `6 * 32 = 192` independent random context bits, verified unbiased on `9.75M` live steps) eliminates all `C0_d1 = C0_c1 - X8` borrows and slab splitting (`100%` fixed `4` slabs, `32` 28-lane `INNER_28`, `128` 7-lane `C0_EVAL_7` = `896` candidate lanes/context yielding `~297.3` live steps/context, ZERO straddling contexts). Exact `C0_EVAL_7` (31 ops in `f441ec05`, 27 after Section 7.1, 25 after Section 4.6) evaluates `Y4 in [0x3888c0ec, 0x3889c0eb] & Y4[4]==Y4[12]` across 7 lanes with `0` errors. The two-buffer cascade merger `MRG2` (Section 4.5; it replaced the inherited `64 KiB` `TBL_FIT` table merger) packs surviving lanes into 7-lane batches (`~4.85/7` occupancy) fed to an exact 81-op 7-lane 36-bit `Y9_7LANE` kernel (`0` loads; all 12 `CTX_Y9` broadcasts resident in `r0..r11`, `Lemma MB` overflow-free, 6-bit borrow-free `Y9_FAST+B14`).
4. **83 KiB `Y9_HI_ST16` + 4-Window `M_BACK` + Chunked HI-First (`d = 16..31 -> d = 0..15`) Exact Scalar `Q*_0`-Guarded Solver (`Lemma CM = 709,213` as amended in Sections 5.4-5.6):**
   Because `Y4[17..31] == 0x1c44` is fixed, `Y9_HI_ST16` (`64 KiB`, ONLY `2` distinct masks at `d = 16`, `4,224/65,536` alive) + four tiny 4-bit windows (`M12_15, M08_11, M04_07, M00_03`, `20 KiB`) + `FWD16_FROM12` (`2 KiB`) replace Gen-4's entire 10-window `M_BACK` + `GR2_17` (`512 KiB`). Walking **`d = 16..31` FIRST** computes `Y14[0..15] -> Y10[0..15] -> Y6[0..8] -> E1_a1[0..8] -> E1_d1[16..20]` with **zero carry guessing**, pruning `32x` at `H23_27` (`BC0[16..20]`) and feeding exact carries `(c16, c9)` into scalar-only `LO d = 0..15` (`BC0[26,28,0,1,5,7]`), slashing solver debit to **below `2` ops/live** (Section 8.2) and worst-case deterministic `Lemma CM` (inherited `2,822,714`; about `4.0x` smaller after the amendments) (inherited `2,822,714 < 3,000,000`; now `709,213 < CM_MAX = 710,000`, `L_C` about `502x` smaller than Gen-4)

### 1.2 Score Comparison (`collision-frontier-v5`, `C = 430`)
| Package | `time_log2` | `memory_log2_bytes` | Delta vs. this submission |
| :--- | ---: | ---: | ---: |
| **This submission** | **`49.78337`** | **`19.98869`** | — |
| `ac5a6973` (direct base) | `49.80910` | `19.98869` | `+0.02573` |
| `51568512` (earlier version of this amendment; failed review, see top note) | `49.80784` | `19.98869` | — |
| `7bd873a2` | `49.84614` | `19.98869` | `+0.06277` |
| `fc71154c` | `49.85321` | `19.98869` | `+0.06984` |
| `b69d5357` | `49.88106` | `19.98869` | `+0.09769` |
| `7794b71a` / `a1a9f8e7` (first versions of changes 2-3; failed review, see top note) | `49.87543` / `49.87180` | `19.98869` | — |
| `373a9775` (Lemma H23X) | `49.90542` | `19.98869` | `+0.12205` |
| `2517595c` (base of the earlier amendment chain) | `49.92608` | `19.98869` | `+0.14271` |
| `13098510` / `9a769432` / `f441ec05` | `49.94998` / `49.95495` / `49.95498` | `19.98869` | — |
| Organizer nominal reference for this target | `128` (`nominal-reference-only`) | — | — |

### 1.3 Exact 64-Byte Nonuniform Advice Record (Gen-5 `LeanC3_k1_BEST`)
Total fixed nonuniform advice = **`64` bytes** (`nonuniform_advice_log2_bytes = 6`):
- **Concrete `C3` input constants (28 B — 7 words, `62 vs 64 B` shift of `LeanC3_k1_BEST`):**
  - `X3_62 = 0x25873834`, `X7 = 0xda78c7a8`, `X11 = 0x60000040`, `X15 = 0xffaff608`, `W4_62 = 0x00000022`, `W13 = 0x83fe8009` (`W4B_62 = W4_62 + 2 = 0x00000024`, `DELTA5 = -2 mod 2^{32}`).
  - Exact Round-1 Column-3 outputs (identical to `LeanC3_k1_BEST` because `X3_62 + W4_62 == 0x25873856 + 0`):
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
- **62-vs-64-byte zero-padding constraints:** In a 62-byte block, bytes `0..61` occupy `m[0..14]` (all 32-bit free) and the low 16 bits of `m[15]`, while bytes `62..63` are zero-padded, requiring ONLY **`m[15] >> 16 == 0`**. In a 64-byte block, setting bytes `62..63` to `0x00, 0x00` yields the exact same `m'[15] = m[15]` (`m[15] >> 16 == 0`).

### 2.2 Exact `62 vs 64 B` `K2` Length Cancellation (`W4_62 = 0x22, W4B_62 = 0x24, DELTA5 = -2`)
In Round 1, `G_2 = G(2, 6, 10, 14; m[4], m[5])` mixes `m[4]` into `v[2]` and `v[14] = blen` (`62 = 0x3e` vs `64 = 0x40`) via `K2.a1 = (IV[2] + IV[6] + m[4]) mod 2^{32}` and `K2.d1 = ror(K2.a1 ^ blen, 16)`.
Let $K = (\mathrm{IV}_2 + \mathrm{IV}_6) \bmod 2^{32} = \texttt{0x5bf3911d}$. Choosing `W4_62 = (0x3e - (K & 0x7e)) = 0x00000022` and `W4B_62 = W4_62 + 2 = 0x00000024`:
- $(K + \texttt{0x22}) \bmod 2^{32} = \texttt{0x5bf3913f}$ and $(K + \texttt{0x24}) \bmod 2^{32} = \texttt{0x5bf39141}$.
- Since $\texttt{0x3f} \oplus \texttt{0x3e} = \texttt{0x01} = \texttt{0x41} \oplus \texttt{0x40}$, we have **`((K + W4_62) ^ 62) == 0x5bf39101 == ((K + W4B_62) ^ 64)`**
- Hence $K2.d_1' = K2.d_1$, $K2.c_1' = K2.c_1$, $K2.b_1' = K2.b_1$. Setting $m'[5] = (m[5] - 2) \bmod 2^{32}$ (`DELTA5 = -2`) cancels $K2.a_1' - K2.a_1 = +2$ in `K2.a2`, so **all four outputs of `G_2` collide identically**.
- Setting `X3_62 = (0x25873856 - W4_62) mod 2^{32} = 0x25873834` keeps `X3_62 + W4_62 = 0x25873856` identical to `LeanC3_k1_BEST`, preserving `Y3, DY3, Y11, DY11` and Fact-P (`Y7 == Y7', Y15 == Y15'`) bit-for-bit. Neither `Y3`, `Y11`, nor `m[5]` enters Round-2 diagonals `G_4(0,5,10,15)` or `G_6(2,7,8,13)`, so **every trial produces an exact 128-bit half-collision on words `{0, 2, 5, 7}`**.

### 2.3 Pinned-`(E1.d1, E3.e1, E3.omega)` Algebraic Peeling Order
Because `m[14]` and `m[15] & 0xFFFF` are free in `62 vs 64 B`, Round-1 diagonal `D3 = G(3, 4, 9, 14; m[14], m[15])` decouples `Y4` from the fixed context:
1. **Context setup (`X8 = 0`):** Draw 6 uniform 32-bit words `(K0_c1, K1_c1, K3_b1, X13, X2, D3_d1_init)` with `X8 = 0`. Directly compute `D2` (`X8 = 0` -> `D2_c1 = -X13`, `D2_b1 = rol(X7, 7)`), `K0` (`S0, S4, S12, K0_d1, K0_b1`), `K1` (`w2, w3, S5, S9`), `K3` (`w6, w7, S11, S15`), `D0_a1 = S0 + S5 + W8_CONST`, `D0_d1`, `X0`, and `K0_base = X0 + w2 + w6`.
2. **`D3_BATCH_7` scan (`K0[3..6] == 0`):** Step `D3_d1` in 7-lane SWAR batches (`cand = D3_d1 + j * 0x9e3779b9`, bounded deterministically by `D3_MAX_BATCHES = 32`, `224` candidates) until `K0 = K0_base + X4` satisfies **`K0[3..6] == 0`**, enabling the borrow-free `O(1)` `C0_c1` solver below. (Rare contexts where all 32 batches miss contribute `0` live steps and are included directly in `L_MIN`.)
3. **Absorbing `Y4` into `m[15]` & pinning `OM_STAR`:** In Round-2 `E3`, `E3.e1 = Y3 + Y4 + m[15]`, so fixing `m[15] = (TGT_Y4_ODD - Y4) mod 2^{32}` pins **`E3.e1 = E1_STAR_ODD = 0x301379de`** for EVERY `Y4 in [0x3888c0ec, 0x3889c0eb]` (`m[15] >> 16 == 0` automatically). Meanwhile, `E3.omega = E3.e1 + m[8] = E1_STAR_ODD + W8_CONST = OM_STAR = 0x000100e9` is **globally pinned with probability 1** Every live `(C0_c1, Y4)` uniquely determines `m[15], D3_a1, S14, S10, S6, D0_c1, X10, D0_b1, X5, X12, D1_d1, X1, D1_a1, w10, C1, Y1, Y13, Y9`, and lazily (only on `M_BACK` survivors) `w12, X6, C2_c1, C2_b1, A_BASE, Y12`.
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
3. Therefore `Y4[4] ^ Y4[12] = 1 ^ 1 = 0` (`oi = 0`) and `0 ^ 0 = 0` (`oi = 2`) for ALL `2^{32}` `Y4`. Hence zero solutions exist on `Y4[4] != Y4[12]`, and discarding `Y4[4] != Y4[12]` inside `C0_EVAL_7` is `100%` lossless and doubles the live mean rate to **`R_eff_live = 2 * R_eff_all = 2^{42} = 4,398,046,511,104`**

**Exact Interval & Emitted-Distribution Walsh Audit (`analyze_y4lo_walsh.cpp`):**
Over all `2^{15}` live `Y4` at `Y4_hi16 = 0x3888` and all `2^{15}` live `Y4` at `Y4_hi16 = 0x3889`, the exact coupled mean is `2.000000 * 2^{41} = 2^{42}` identically (`0` dead `p412 == 0` values, `0` alive `p412 == 1` values). On the specific `62 vs 64 B` interval `Y4 in [0x3888c0ec, 0x3889c0eb]` (`8,068` live values at `0x3888` + `24,700` live values at `0x3889` = `32,768` live values), exact FWHT evaluation over all `65,536` `Y4_lo16` values gives the exact interval mean **`4,397,509,640,192 = 0.999878 * 2^{42}`** (`-0.0122%`). Averaged over the actual `Y4` distribution emitted by our `X8 = 0, tgt47 in {0xE, 0xF}` `C0_EVAL_7` walk (`607,851` live steps: `97.43%` at `0x3889`, `2.57%` at `0x3888`), the exact mean `R_eff(Y4)` is **`0.999103 * 2^{42}`** (`-0.0897%`, `33x` smaller than our `-3.00%` conservative `H1'(i)` transfer discount `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770`).

### 3.3 Global Optimality of `OM_STAR = 0x000100e9` Over All `2^{32}` Omegas & All 6 `S6` Outcomes
An exact 4-state bit-vector DP over all `2^{32}` values of `omega` (`opt_om_all6_exact.cpp` and Phase-0 Stage-C `build_pinned_om.c`) proves that **`OM_STAR = 0x000100e9`** (2 outcomes `oi in {0, 2}` on `Q*_0` alone, `R_eff_all = 2^{41.0000}`, `R_eff_live = 2^{42.0000}`) **strictly outperforms** even combining all 6 `S6` outcomes simultaneously (`0x000100ca`, `R_eff_all = 2^{40.8074}`) and State-1 (`0x0001008a`, `R_eff_all = 2^{40.5850}`). Thus restricting to `Q*_0` and `oi in {0, 2}` simultaneously maximizes yield AND eliminates `Q*_1` entirely

---

## 4. Borrow-Free `X8 = 0` `O(1)` `C0_c1` Solver, `C0_EVAL_7` (27 ops; 25 since Section 4.6), Lane Merger, and 81-Op `Y9_7LANE`

1. **`X8 = 0` Borrow-Free `O(1)` `C0_c1` Solver (`SLAB_HOIST` + 28-Lane `INNER_28`):**
   With `X8 = 0` (`C0_d1 == C0_c1`, zero borrow) and `K0[3..6] == 0` (guaranteed by `D3_BATCH_7`), solving for `C0_c1` whose Round-2 `Y4` hits the 15-bit top prefix `Y4[17..31] == 0x1c44` (`(Y4 + 0x3f14) >> 17 == 0x1c44`) decomposes into 4 fixed slabs (`tgt47 in {0xE, 0xF} x lo11 in {0, 1}`, `SLAB_HOIST = 63` ops each at `f441ec05`, `101` after Section 4.8) and `8` 28-lane `INNER_28` steps per slab (`32` total, `59` ops each, pairing `la` and `lb = la ^ 1` across `mhi in {0, 7}` and `lo02 in 0..6`), emitting `128` 7-lane `C0_c1` words = **`896` candidate lanes/context** with **zero slab-splitting and zero straddling contexts**.
2. **Exact 27-Op 7-Lane `C0_EVAL_7` (`0` Errors; amended from 31 ops, Section 7.1; 25 ops after the branch removal of Section 4.6):**
   For each 7-lane `C0_c1` (packed in 36-bit lanes), `C0_EVAL_7` computes `c0b1`, `y0 = k0 + c0b1`, `y12 = ror(c0c1 ^ y0, 8)`, `y8 = c0c1 + y12`, `x = c0b1 ^ y8` (`= rol(Y4, 7)`). Because `Y4 in [0x3888c0ec, 0x3889c0eb]` iff `((Y4 + 0x3f14) & 0xFFFF0000) == 0x38890000`, adding `z = x + B7_3F14_SH7` (no `& B7_M32` needed: a wrap from `0xFF..` yields `0x00.. != 0x89`) checks `err_hi = (z & B7_FF80007F) ^ B7_4480001C` and `Lemma Y4_4_12` parity `err_p = (x ^ (x >> 8)) & B7_800`, firing `pass = (B7_BIT32 - (err_hi | err_p)) & B7_BIT32` in **`27` audited ops** (lane assembly restructured in Section 7.1; inherited: `31`) (`0` errors across `311.74M` live steps in C++ and `229,376` lanes in `frontline.py`).
3. **Lane merger:** *(inherited `TBL_FIT` table merger replaced; see Section 4.5 for the executed two-buffer cascade merger `MRG2`.)*
4. **Exact 81-Op 7-Lane 36-Bit `Y9_7LANE` + `Lemma MB` + 6-Bit `Y9_FAST+B14`:**
   With all 12 context constants resident in `r0..r11` (`0` loads) and compile-time masks wide-immediate, `Y9_7LANE` computes all 7 lanes of `D3_a1 -> S14 -> S10 -> S6 -> D0 -> X5 -> X12 -> D1 -> X1 -> C1 -> Y1 -> Y13 -> Y9` (`d1d1 = b7_kd1_p - x12` with `+2^{32}` guard and `y1 = c1_a1 + c1_b1 + d1_a1 + b7_y1guard - s6` with `+2^{32}` guard -> **strictly positive, strictly `< 2^{35}`**, `0` overflows across `311.74M` live steps) and applies the exact borrow-free 6-bit check `(((Y9 ^ (Y9 >> 1)) & 0x0e009000) | ((Y4 ^ Y9) & 0x4000)) == 0x08005000` (deriving from pinned `OM_STAR[2] == 0` -> `Y4[14] ^ Y9[14] == 1`) in **`81` audited ops** (killing `98.44%` of live lanes).

---

### 4.5 Amended: Two-Buffer Cascade Lane Merger `MRG2` (replaces `MASK_COMP_7` + `BUF_INIT_EMPTY` + `TBL_FIT_*`; submission `7794b71a`)
*(Superseded in part by Sections 4.6 (`fc71154c`) and 4.7 (`7bd873a2`). Current values: `C0_EVAL_7` has no group branch and falls through into `MRG_A`, which runs on every group (`10` ops, charged in `U_CTX_FIXED`); `MRG_B = 9`; the flush is `Y9_7LANE + 1` (`Y9_OCC`) `+ 4` (`MRG_RESET`) and the tail `Y9_7LANE + 1`; `W_CTX_EXACT = 111,844`. The text below describes the `b69d5357` version of these rows.)*
The inherited merger spent, per `C0_EVAL_7` group with at least one passing lane (`118.6` groups/context), `MASK_COMP_7 = 10` ops to fold the pass bits into a 7-bit index, `TBL_FIT_K0 = 18` ops for the table merge, `+7` for a cyclic lane shift and `+7` for a remainder (about `3,920` units/context in total), to reach `6.53/7` `Y9_7LANE` occupancy. `MRG2` gives up some occupancy for a much cheaper per-group step: no index, no table, no rotation. Lanes stay at their own position and are placed into the first of two buffers `A`, `B` whose slot is free.

State (registers): `A_c, A_x, A_e, B_c, B_x, B_e`, where `*_e` is the empty-slot mask (all ones in bits `0..31` of an empty lane, zero in an occupied lane). Constant `ALL32 = bcast7(0xFFFFFFFF)`. Per group with `q = pass != 0` (the `C0_EVAL_7` branch is unchanged):

| Block | When | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `MRG_A` | every passing group | `11` | `SHR t,q,32`; `SUB L,q,t` (`L` = all ones in bits `0..31` of passing lanes; no inter-lane borrow since each lane holds `2^32 - 1 >= 0`); `AND F,L,A_e`; `AND u,c,F`; `OR A_c,A_c,u`; `AND u,x,F`; `OR A_x,A_x,u`; `XOR A_e,A_e,F`; `XOR R,L,F`; `CMP R,0`; `BR` |
| `MRG_B` | `R != 0` | `9` | `AND G,R,B_e`; `AND u,c,G`; `OR B_c,B_c,u`; `AND u,x,G`; `OR B_x,B_x,u`; `XOR B_e,B_e,G`; `XOR R2,R,G`; `CMP R2,0`; `BR` |
| flush | `R2 != 0` | `Y9_7LANE + 3 + 3` | `Y9_7LANE` on `(A_c, A_x)`, whose hit word is masked by occupancy before its `CMP/BR` (`SHL t,A_e,1`; `NOT t`; `AND hit,hit,t`: `+3`); then `A <- B` by switching code copies (below), and `B_c = c & R2`, `B_x = x & R2`, `B_e = ALL32 ^ R2` (`3`, written into the registers that held the old `A`) |
| tail | end of context | `Y9_7LANE + 3` each | flush `A` and `B` if non-empty |
| `MRG_INIT` | once per context, charged in `U_CTX_FIXED` | `10` | `XOR` to zero `A_c, A_x, B_c, B_x` (`4`); `ADD A_e,ALL32,0`; `ADD B_e,ALL32,0`; the two tail tests `CMP A_e,ALL32`; `BR`; `CMP B_e,ALL32`; `BR` (`4`) |

**Role swap without moves.** The outer kernel below `CTX_SETUP_POST` (slab and group loops, `C0_EVAL_7`, `MRG_A/MRG_B`, the flush path with `Y9_7LANE`, `Y9_HIT_EXTRACT` and `M_BACK_WIN`) exists in two copies with the register roles of `A` and `B` exchanged. The flush path of each copy ends in the unconditional `BR` back into the group loop that the inherited code also needs, aimed at the same point of the other copy, so the swap adds no op. The end-of-context tail is shared (`MRG_INIT` restarts in copy 1). The only shared code reached from both copies that must return is the solver: the call stores its copy (`ADD ret,zero,imm`) and returns with `CMP ret,0`; `BR` (`SLV_RET = 3`, charged per solver call; Section 5.6 includes it in `Lemma CM`). Code: the duplicated kernel is `<= 16,384 B` (Section 6.2). Registers: across `Y9_7LANE` (audited peak `57/64` including its input buffer) `MRG2` keeps at most `6` more registers live (`B_c, B_x, B_e` and the group's `c, x, R2`; `ALL32` is a wide immediate), so the outer peak is `<= 63/64`.

Correctness: every passing lane is placed exactly once, at its own lane position, into a slot that was empty (`F <= A_e`, `G <= B_e`); a lane that collides in both `A` and `B` (`R2`) goes into the fresh buffer after `A` is flushed, where all slots are empty. Empty slots hold `c = x = 0` and are removed from the hit word, so the downstream `Y9_HIT_EXTRACT` sees exactly the live lanes. Each live lane therefore reaches `Y9_7LANE` exactly once with the same `(c0c1, y4lo17)` as before, so the set of `Y9` hits, `M_BACK` survivors, solver calls, leaves and roots per context is unchanged (only their order within a context may differ). `walk_context(verify_all=True)` additionally checks `L` against the exact lane mask of the pass bits for every group, and the inherited per-lane scalar recomputation of `Y4`, `Y9` and `pass` runs on every lane.

In a `20,000`-context development run the walker made `61.47` `Y9_7LANE` calls/context (occupancy `4.84/7` in that run, `~4.85/7` in the larger runs, instead of `6.53/7`) but spent `~2,330` instead of `~3,920` units on merging, a net `W_var` change of about `-149` units/context. The pre-registered `PREREG_CML2` measurement (Section 9.5) sets the new `H4'` bound. Section 4 item 3 and the `MASK_COMP_7`, `BUF_INIT_EMPTY` and `TBL_FIT_*` rows of Section 7 describe the inherited merger, which is no longer executed.

Deterministic worst case: `W_CTX_EXACT = 32*30 + 128*(11 + 9) + 130*(81 + 3) + 128*3 + 896*(22 + 8*11) = 113,384 < W_CTX_CAP = 130,000`.

Memory: `TBL_FIT` (`64 KiB`) is no longer built (the shipped walker drops it), and `TBL_C0_MASK` (`4 KiB`) is used only by the `verify_all` lane-mask check. Section 6.2 still counts both, so the Phase 1 figure stays an upper bound. The new code is `(26 + 10)` ops `* 64 B = 2,304 B` plus the duplicated outer kernel (`<= 16,384 B`), both counted in Section 6.2.

### 4.6 Amended: Unconditional `MRG_A` and One-Op `Y9_OCC` (submission `fc71154c`)
Two exact changes to the outer walk of Sections 4.5 and 7.1. Neither changes a lane value, the order of merges, the hit word seen by `Y9_HIT_EXTRACT`, or any downstream step; only metered work changes.

**(a) `C0_EVAL_7` without its group branch; `MRG_A` on every group.** In the listing of Section 7.1, instructions `26-27` (`CMP q, 0`; `BR skip`) only skip `MRG_A` for groups with no passing lane (`9.4` of `128` groups per context). They are deleted, so `C0_EVAL_7` is instructions `1-25` and falls through into `MRG_A` (Section 4.5) for every group. With `q = 0`, `MRG_A` computes `t = q >> 32 = 0`, `L = q - t = 0`, `F = L & A_e = 0`, leaves `A_c`, `A_x`, `A_e` unchanged (`OR` with `0`, `XOR` with `0`), sets `R = L ^ F = 0`, and its own `CMP R, 0`; `BR` skips `MRG_B` and the flush. So a group without a passing lane changes nothing, exactly as before. Since `MRG_A` now runs `128` times in every context, its `11` ops move from `W_var` into the fixed per-context work:
$$U_{\mathrm{CTX\_FIXED}} = 174 + 201 + 4\cdot 63 + 32\cdot 59 + 128\cdot 25 + 10 + 128\cdot 11 = 7{,}133,$$
and `W_var` loses `11` ops per group with a passing lane. Per context this trades `-2 * 128 = -256` fixed ops for `+11 * (128 - G)` (`G` = groups with a passing lane, mean about `118.6`), i.e. about `-153` ops per context.

**(b) `Y9_OCC`: `3 -> 1` op.** The inherited flush masks the `Y9_7LANE` hit word with the buffer's occupancy (`SHL t, E, 1`; `NOT t`; `AND hit, hit, t`, where `E` is the flushed buffer's empty-slot mask) because empty slots hold `c = x = 0` and could produce a spurious hit. Instead, one `OR err, err, E` is placed before the kernel's `SUB hit, BIT32, err`. Every lane of `err = ((e1 | e2) ^ 0x08005000)` lies in `[0, 2^{32})` (all three operands are masked to bits `0..31`), and each lane of `E` is either `0` (occupied) or `2^{32} - 1` (empty). In an occupied lane `err | E = err` and the lane is unchanged. In an empty lane `err | E = 2^{32} - 1`, so `BIT32 - (err | E) = 1` there: bit `32` is clear and no borrow leaves the lane. Hence `(BIT32 - (err | E)) & BIT32` equals the inherited `((BIT32 - err) & BIT32) & ~(E << 1)` bit for bit. The kernel's `CMP/BR` and `Y9_HIT_EXTRACT` then see the identical hit word. `E` is the register that the inherited `SHL` read (`A_e`, or the swapped-role register in the second code copy and in the tail), so no register is added (peak unchanged, `<= 63/64`). `Y9_OCC = 1` per `Y9_7LANE` call (about `61.4` calls per context, so about `-123` ops per context).

**Listings.** `C0_EVAL_7` = instructions `1-25` of Section 7.1 (`25` ops). `MRG_A` is unchanged by this section (`11` ops at `fc71154c`; `10` after Section 4.7). `Y9_OCC` = `OR err, err, E` (`1` op), inserted between the inherited `XOR err, err, W:08005000` and `SUB hit, BIT32, err` of `Y9_7LANE`, which itself is unchanged (`81` ops). Code shrinks by `2 * 64 B` per kernel copy and does not grow anywhere else, so the memory figures of Section 6 remain upper bounds.

**Deterministic worst case.** `MRG_A` is no longer variable work:
$$W_{\mathrm{CTX\_EXACT}} = 32\cdot 30 + 128\cdot(9 + 3) + 130\cdot(81 + 1) + 896\cdot(22 + 8\cdot 11) = 111{,}716 < W_{\mathrm{CTX\_CAP}} = 130{,}000 .$$

**Checks in the shipped walker.** `walk_context(verify_all = True)` computes the hit word with the one-op form and compares it, on every `Y9_7LANE` call, with the inherited three-op masked word (any difference is a `mismatch`). The Python walker still skips the no-pass groups; by (a) this is equivalent to running `MRG_A` on them, and their `11` ops are charged in `U_CTX_FIXED`. For every context, the new `W_var` equals the inherited `W_var` minus `11 * G` minus `2 * (Y9_7LANE calls)`. `PREREG_OCC` (Section 9.8) checks, on every 50th context against the inherited walker of `b69d5357`, the consequence that `old W_var - new W_var - 2 * (Y9_7LANE calls)` is a multiple of `11` in `[0, 1408]` (the harness does not count `G` separately).


### 4.7 Amended: Lazy Merger Residual (submission `7bd873a2`)
One exact change to the merger listings of Section 4.5 (as amended in Section 4.6). The residual `R = L ^ F` of `MRG_A` is needed only when it is non-zero, i.e. on the path into `MRG_B`. Because `F = L & A_e` is a subset of `L`, `R = 0` holds exactly when `L = F`, so the branch can compare the two registers directly:

| Block | When | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `MRG_A` | every group (Section 4.6) | `10` | `SHR t,q,32`; `SUB L,q,t`; `AND F,L,A_e`; `AND u,c,F`; `OR A_c,A_c,u`; `AND u,x,F`; `OR A_x,A_x,u`; `XOR A_e,A_e,F`; `CMP L,F`; `BR` (taken to the next group when `L = F`) |
| `MRG_B` | `L != F` | `9` | `XOR R,L,F`; `AND G,R,B_e`; `AND u,c,G`; `OR B_c,B_c,u`; `AND u,x,G`; `OR B_x,B_x,u`; `XOR B_e,B_e,G`; `CMP R,G`; `BR` (taken to the next group when `R = G`) |
| `MRG_RESET` | flush (`R != G`) | `4` | `XOR R,R,G` at flush entry, before `Y9_7LANE` (overwrites `R` with `R2`, so only `R2` stays live across the kernel, as before); then, after the kernel, the inherited `B_c = c & R2`, `B_x = x & R2`, `B_e = ALL32 ^ R2` (`3`) |

`MRG_A` drops `XOR R,L,F` (`11 -> 10`). `MRG_B` gains that `XOR` and drops `XOR R2,R,G`, using `CMP R,G` (`G = R & B_e` is a subset of `R`, so `R2 = R ^ G = 0` exactly when `R = G`); it stays at `9`. The flush computes `R2` before the reset (`MRG_RESET 3 -> 4`). Every register value that the merger writes, and every branch decision, is the same as before; only the place where `R` and `R2` are computed moves. `CMP` of two registers is the same primitive comparison as `CMP R,0`. No register is added: `R` and `R2` occupy the temporaries they used before. Across `Y9_7LANE` only `R2` (in `R`'s register), `c` and `x` stay live, exactly as in Section 4.5, so the outer peak stays `<= 63/64`.

Accounting (at `7bd873a2`; `6,649` after Section 4.8, `6,407` after Section 4.9): `U_CTX_FIXED = 174 + 201 + 4*63 + 32*59 + 128*25 + 10 + 128*10 = 7,005` (was `7,133`). `W_var` gains `1` op per non-tail flush (about `59.4` per context). Net about `-69` ops per context. Deterministic worst case:
$$W_{\mathrm{CTX\_EXACT}} = 32\cdot 30 + 128\cdot(9 + 4) + 130\cdot(81 + 1) + 896\cdot(22 + 8\cdot 11) = 111{,}844 < W_{\mathrm{CTX\_CAP}} = 130{,}000 .$$
The walker's lane logic is unchanged; only the constants `U_MRG_A = 10` and `U_MRG_RESET = 4` change. `PREREG_LZR` (Section 9.9) checks on every 50th context that the new `W_var` minus the `fc71154c` walker's `W_var` is the number of non-tail flushes, i.e. lies in `[y9_calls - 2, y9_calls]`.


### 4.8 Amended: Self-Contained Executed `CTX_SETUP_POST` / `SLAB_HOIST` / `INNER_28` Listings (submission `ac5a6973`; listings updated by Section 4.9)
This section replaces two inherited blocks with complete listings that `experiments/frontline.py` executes:
- **`INNER_28`**: the inherited block (`51` ops, `+8` packing ops from Section 7.1, `59` charged) becomes `42` instructions, including its loop control.
- **`SLAB_HOIST`**: the inherited block (`63` ops, whose listing is not shipped) becomes a **self-contained** listing of `98` instructions plus a `3`-instruction slab loop tail (`101` charged). It computes every slab value from scratch: the inputs are words that `CTX_SETUP_POST` stored, plus two small constant tables.
- **`CTX_SETUP_POST`**: grows by `36` instructions (`201 -> 237`); the inherited `201` is the audited count carried unchanged from `7bd873a2` (Section 7 row). Identity 8 replaces only this section's own previous 11-op shift broadcast of `KFA` (submission `51568512`), not inherited code.

Every value that `C0_EVAL_7` consumes is **bit-identical** to before. The order of slabs, `la` steps, groups and lanes is unchanged. So the candidate stream, every lane, pass bit, merger decision, `Y9` hit, solver call, leaf and root, and `W_var` are exactly as in `7bd873a2`. Only `U_CTX_FIXED` changes: `7,005 -> 6,649` (`-356` ops per context).

**Executed, not just documented.** `experiments/frontline.py` holds the listings as data (`P_CTX`, `P_SLAB`, `P_STAIL`, `P_INNER`) and runs them with a 10-line interpreter `_x`. One statement is one charged instruction: `d = a OP b` over 256-bit words, `ST`/`LD` between a register and memory, and `CMP`/`BR`. `d = i LDT T` is written `LD d, [i + T]` below. It is one `LD` with a register offset and a link-time immediate base, as allowed by the listing conventions of Section 7.

The interpreter's inputs are limited to:
- the context scalars `k0` and `x4`;
- the inherited resident `b7_x4`;
- six inherited context broadcasts of the audited `CTX_SETUP_POST` row (`p28_c11`, `b28_k0_11`, `p28_y0_810`, `b28_x4_12`, `b28_k0_02`, `b28_k0_37_b17`);
- `b28_x4_23` and `b28_x4_15`, which are kept as `X423` and `X415`.

After `P_CTX`, after every slab and after every step, the walker prunes its register dictionary to the declared set `LOOP`. So `P_SLAB` provably reads only `LOOP` and the words that `P_CTX` stored. `C0_EVAL_7` takes `bg0..bg3`, `LA3` and `tlo_a`/`tlo_b` from the listings. The inherited formulas stay in the file as the reference.

Under `verify_all`, the walker compares against that reference:
- every slab's `bg0..bg3`, `Tslab`, `D1114` and `R5m`;
- every step's `(v02, v13, tlo_a, LA3)`;
- every group's `c0c1` and `c0b1`, against the inherited 31-op assembly (the existing check).

`--selftest` asserted the lengths `(36, 98, 42, 3)` and `U_CTX_FIXED = 6,649` at `ac5a6973`; it now asserts `(82, 34, 41, 3)` and `6,407` (Section 4.9).

**What `INNER_28` must produce.** For each `la in {0, 2, ..., 14}` (`lb = la + 1`), the 28-lane SWAR words have one 9-bit field per (lane `j`, group `g`), at bit `36j + 9g`. Groups `0, 1` use `la` and groups `2, 3` use `lb`. The inherited block computes `c0_2326`, `c27`, `c0_1518`, `c0_2731` and `w_b` (reference code in `walk_context`) from the slab constants and from four per-step broadcasts: `r_tgt4` (`t4 = (TGT_HI16 ^ b1) & 15`, `b1 = b1_base ^ la` or `^ lb`), `r_lo36` (`la`/`lb`), `r_d1_37` (`la`/`lb | lo7 << 4`) and `r_sc` (`ypa, 1 + ypa, ypb, 1 + ypb`, where `yp = yp_const ^ bit8(k0_23 + b1)`). It then packs them into `v02`/`v13` (Section 7.1) and forms `tlo_a`/`tlo_b`. The new listing produces the same words with these exact identities:

1. **`la` as one running register.** Let `LAF = bcast7(la * (1 + 2^9 + 2^18 + 2^27))` (bits `1..3` of every field) and `DSL = bcast7(16*lo7*(1 + 2^9 + 2^18 + 2^27) + 2^18 + 2^27)` (bit `4` from `lo7`; bit `0` of fields `2, 3` for `lb = la + 1`). Their bits are disjoint, so `DL = DSL + LAF = DSL ^ LAF`, and `r_d1_37 = DL` exactly. `P_SLAB` sets `DL = DSL`, and the loop tail adds `bcast28(2)`. Every other use of `la` is re-expressed through `DL` by pre-XORing `DSL` into the slab constants: `RT4P ^ DL` (instruction 5) equals the inherited `r_tgt4 | 16`, and `B1F ^ DL` (instruction 1) equals the low 8 bits of the inherited `b1` fields (complemented when `YC = 1`, identity 3). Also, `r_lo36 = LAF + K2` with `K2 = bcast7(2^18 + 2^27)`, so `y12_36 + r_lo36 + c3_y8 = y12_36 + CY8 + DL` with `CY8 = c3_y8 + K2 - DSL`. This is an identity of integers modulo `2^256`. The left side has no inter-field carries (every field `<= 15 + 15 + 1`), so masking with `B28_MF` gives the inherited `y8_36` even though `CY8` itself may contain field borrows.
2. **`r_tgt4` from the `b1` fields.** `t4 = (TGT_HI16 ^ b1_base ^ la) & 15` is the low nibble of the `b1` field XOR `TGT_HI16 & 15`. Fields `2, 3` of `B1F0` already carry `b1_base ^ 1` (`PB7`, `P_SLAB` 81), which gives `t4b = t4a ^ 1`. The inherited `+ B28_16` is an `OR`, since `t4 < 16`. So `RT4P = (B1F0 & B28_MF) ^ bcast28((TGT_HI16 & 15) | 16)` (2 ops per slab instead of a broadcast per step).
3. **`yp` as an in-field carry.** `bit8(k0_23 + b1) = k0_23[8] ^ b1_base[8] ^ carry8(k_lo, b1_lo)` (`la < 16` does not touch bit 8). So `yp = YC ^ carry8` with the slab constant `YC = yp_const ^ k0_23[8] ^ b1_base[8]` (`P_SLAB` 74-77; `k8 = k0[31] = k0_23[8]`). When `YC = 1`, the identity `1 ^ carry8(a, k) = [a + k <= 255] = carry8(255 - a, 256 - k)` absorbs the XOR. `P_SLAB` selects `B1F = B1F0 ^ (255 & m)` and `KF = KFA ^ (KX & m)`, with `m = 0 - YC` and `KX = bcast28(k_lo) ^ bcast28(256 - k_lo)`. Every field sum `S = (B1F ^ DL) + KF` is at most `255 + 256 = 511`, so no carry crosses a field. Bit `8` of each field is `yp`, extracted by `SHR 8`; `AND B28_M1` (the `>> 8` brings bits of the next field into bits `1..8`, which the `AND` clears). The `1 +` of `r_sc` fields `1, 3` is the constant `C0101` folded into `Yp = y12_2426_sh1 + C0101`, so `y12_p = Yp + Cy`.
4. **`c27` without the add.** With `D = r_tgt4 + 16 - y12_p`, the inherited code has `0 <= y12_p <= 16` (`y12_2426_sh1 <= 14`, `r_sc <= 2`), so `D in [0, 31]` with no inter-field borrow, and `c0_2326 = D & 15`. If `D >= 16`, then `c0_2326 + y12_p = t4 < 16` and `c27 = 0`. If `D < 16`, then `c0_2326 + y12_p = t4 + 16` and `c27 = 1`. Hence `c27 = 1 - D[4]`, and `c0_2731 = (r_tgt5 + 32 - y12_2731 - c27) & 31 = (R5m - y12_2731 + D[4]) & 31` with `R5m = r_tgt5 + 31`. Each field stays in `[0, 63]`.
5. **`lb`'s bit 3 in the group bases.** `C0_EVAL_7` instruction 4 (`OR c, h, lo36`) now uses `LA3 = bcast7(la << 3)` for all four groups. For groups `2, 3`, `lb`'s extra bit 3 is placed once per slab into `bg2 = base_g[2] | bcast7(8)` and `bg3 = base_g[3] | bcast7(8)`. Bit 3 of `h` reaches `c0b1 = ((h ^ x4) >> 12) ^ tlo` in two places. In lane `j + 1`, the `>> 12` moves it to bit `27` of lane `j` (`j <= 5`). In lane `j`, `ror 12` needs it at bit `23`. Both are fixed by `tlo_b = tlo_a ^ IMM_B` with `IMM_B = bcast7(2^23) ^ sum_{j<6} 2^(36j+27)`: the first term is the inherited `lb << 23`, the second cancels the shifted bit. Lane 6 receives zeros, as in Section 7.1.

**Self-contained `SLAB_HOIST`.** Every inherited slab value is recomputed from the stored context words with the inherited formulas (reference code in `walk_context`, lines after `for lo11 in (0, 1)`). The following exact identities connect them.

6. **Slab index.** The memory word `S` runs over `0..3`. `t47 = 14 | (S >> 1)` and `lo11 = S & 1` (`P_SLAB` 14-16) reproduce the inherited order: `tgt47 in (0xE, 0xF)` outer, `lo11 in (0, 1)` inner. `P_SLAB` ends with `S = S + 1; ST S`, and the slab loop tail is `LD S; CMP S, 4; BR` (`P_STAIL`).
7. **Scalar slab values.** `P_CTX` 12-26 compute the following. `P_CTX` 27-36 store them, together with the slab index and `p28_y0_810`, `b28_x4_12`, `b28_k0_02`, `b28_k0_37_b17` (`P28`, `X412`, `K002`, `K037`) (13 stored words in total, `ST` once per context, `LD` once per slab):
   - `LB = ((x4 >> 7) ^ 8) & 15`, using `(TGT_HI16 >> 4) & 15 = 8`;
   - `XB = (x4 >> 11) & 1`, using `(TGT_HI16 >> 8) & 1 = 0`;
   - `X43 = (x4 >> 3) & 511`;
   - `X4F = b7_x4 & B7_FFF`;
   - `MA = bcast7(mid4_bit0 << 19) = (0 - mid4_bit0) & bcast7(2^19)`, with `mid4_bit0 = k0[7] ^ x4[19]`.

   Then, with `l = LB ^ t47`, the inherited scalars are as follows:
   - `lo_7_10 = l`, `lo7 = l & 1`, `lo_8_10 = l >> 1`;
   - `lo_hi5 = l | lo11 << 4` (`lh5`);
   - `tgt_hi5 = t47 | (XB ^ lo11) << 4` (`th`);
   - `yp_const = (XB ^ lo11) ^ lo7`;
   - `b1_base = (lo_hi5 << 4) ^ X43`. Here `lo_hi5 < 32`, so the inherited `& 0x1FF` is implied.
8. **Broadcasts by table load.** Two constant tables are used: `T28[v] = bcast28(v)` (`v < 512`, `32 B` entries) and `T7[v] = bcast7(v << 7)` (`v < 32`). They give:
   - `r_tgt5 = T28[th]`;
   - `bcast28(lo_8_10) = T28[l >> 1]`;
   - `b7_lo5 = T7[lo_hi5]`;
   - the `b1` pattern `bcast7(b1_lo * (1 + 2^9 + 2^18 + 2^27)) = T28[b1 & 255]`, then `XOR PB7` with `PB7 = bcast7(2^18 + 2^27)` (the `lb` fields);
   - in `P_CTX`, `KFA = bcast28(k0[23..30]) = T28[(k0 >> 23) & 255]`. This replaces the 11-op shift broadcast of the previous version.

   The tables hold `17,408 B` of link-time constant data (Section 6.2). Building them takes fewer than `10^4` operations, which fits in the slack of `S_PREP = 2^{43}` (Phase 0 executes `51.28B < 2^{35.6}` operations).
9. **28-lane slab words** (`P_SLAB` 29-47) use the inherited formulas verbatim:
   - `y12_02 = bcast28(lo_8_10) ^ p28_y0_810`;
   - `s8 = R_LO02 + y12_02`, giving `y8_02 = s8 & B28_M7` and `c3_y8 = (s8 >> 3) & B28_M1`;
   - `b1_02 = TGT02 ^ y8_02` and `c0_1214 = b1_02 ^ b28_x4_12`;
   - `s0 = b28_k0_02 + b1_02`, giving `y0_02` and `c3_y0`;
   - `y12_2426_sh1 = (R_LO02 ^ y0_02) << 1`;
   - `d1_1114 = bcast28(lo11) | (c0_1214 << 1)`, with `bcast28(lo11) = (0 - lo11) & B28_M1`.
10. **Group bases** (`P_SLAB` 48-70). The inherited formula is `b7_base_g[g] = base_lo | b7_mid4_sh19[g] | (((c0_1214 >> 9g) & B7_7) << 12)`, with:
    - `base_lo = L02 | b7_lo5`;
    - `b7_mid4_sh19[g] = bcast7((mid4_bit0 | mhi_g << 1) << 19)` and `mhi = (0, 7, 0, 7)`.

    So `b7_mid4_sh19[g] = MA` for `g = 0, 2` and `MA | MH` for `g = 1, 3`, with `MH = bcast7(7 << 20)`. For `g <= 2`, `((c >> 9g) & B7_7) << 12 = ((c << 12) >> 9g) & G0M` with `G0M = B7_7 << 12`. The top field of lane 6 still fits below bit `256`. For `g = 3`, the listing uses `(c >> 15) & G0M`, because `c << 12` would lose lane 6's field 3 above bit `255`. Identity 5's `bcast7(8)` is ORed into `bg2` and `bg3` (`MH8 = MH | bcast7(8)`). `T_slab = X ^ (X >> 32)` with `X = (base_lo ^ (b7_x4 & B7_FFF)) << 20` (Section 7.1).
11. `P_SLAB` 73-96 are the remaining slab instructions of the previous version, using identities 1-5.

**Listings** (named wide immediates and tables are the constants `IMM` and `TBL` in `frontline.py`; `0`, `1`, `4`, ... are immediates).

`CTX_SETUP_POST` additions (`36`, once per context; `KC11` stays in a register; 13 words are stored):
```text
  1  SHR k, k0, 23
  2  AND klo, k, 255
  3  SHL i, klo, 5
  4  LD KFA, [i + T28]
  5  SUB KFB, B28_256, KFA
  6  XOR KX, KFA, KFB
  7  SHR k8, k0, 31
  8  ADD KC11, k011, c11
  9  ST KFA
 10  ST KX
 11  ST k8
 12  SHR t, x4, 7
 13  XOR t, t, 8
 14  AND LB, t, 15
 15  SHR t, x4, 11
 16  AND XB, t, 1
 17  SHR t, x4, 3
 18  AND X43, t, 511
 19  AND X4F, bx4, B7_FFF
 20  SHR t, k0, 7
 21  SHR u, x4, 19
 22  XOR t, t, u
 23  AND t, t, 1
 24  SUB t, 0, t
 25  AND MA, t, B19
 26  AND S, t, 0
 27  ST S
 28  ST LB
 29  ST XB
 30  ST X43
 31  ST X4F
 32  ST MA
 33  ST P28
 34  ST X412
 35  ST K002
 36  ST K037
```

`SLAB_HOIST` (`98`, once per slab, plus the 3-op slab loop tail `P_STAIL` after the eight `la` steps):
```text
  1  LD S
  2  LD LB
  3  LD XB
  4  LD X43
  5  LD X4F
  6  LD MA
  7  LD P28
  8  LD X412
  9  LD K002
 10  LD k8
 11  LD KFA
 12  LD KX
 13  LD K037
 14  SHR t, S, 1
 15  OR t47, t, 14
 16  AND lo11, S, 1
 17  XOR l, LB, t47
 18  AND lo7, l, 1
 19  SHR l810, l, 1
 20  SHL lh5, lo11, 4
 21  OR lh5, lh5, l
 22  XOR tb, XB, lo11
 23  SHL th, tb, 4
 24  OR th, th, t47
 25  XOR yp, tb, lo7
 26  SHL i, th, 5
 27  LD R5m, [i + T28]
 28  ADD R5m, R5m, B28_31
 29  SHL i, l810, 5
 30  LD y, [i + T28]
 31  XOR y, y, P28
 32  ADD s8, y, R_LO02
 33  AND y8, s8, B28_M7
 34  SHR c, s8, 3
 35  AND c3y8, c, B28_M1
 36  XOR b02, y8, TGT02
 37  XOR c1214, b02, X412
 38  ADD s0, b02, K002
 39  AND y0, s0, B28_M7
 40  SHR c, s0, 3
 41  AND c3y0, c, B28_M1
 42  XOR y12s, y0, R_LO02
 43  SHL y12s, y12s, 1
 44  SUB m11, 0, lo11
 45  AND t, m11, B28_M1
 46  SHL u, c1214, 1
 47  OR D1114, u, t
 48  SHL i, lh5, 5
 49  LD L5, [i + T7]
 50  OR base, L5, L02
 51  OR BM, base, MA
 52  SHL C12, c1214, 12
 53  AND bg0, C12, G0M
 54  OR bg0, bg0, BM
 55  SHR t, C12, 9
 56  AND t, t, G0M
 57  OR bg1, t, BM
 58  OR bg1, bg1, MH
 59  SHR t, C12, 18
 60  AND t, t, G0M
 61  OR bg2, t, BM
 62  OR bg2, bg2, B7_8
 63  SHR t, c1214, 15
 64  AND t, t, G0M
 65  OR bg3, t, BM
 66  OR bg3, bg3, MH8
 67  XOR X, base, X4F
 68  SHL X, X, 20
 69  SHR t, X, 32
 70  XOR Tslab, X, t
 71  SHL b1, lh5, 4
 72  XOR b1, b1, X43
 73  ADD Yp, y12s, C0101
 74  SHR y, b1, 8
 75  XOR y, y, yp
 76  XOR y, y, k8
 77  SUB m, 0, y
 78  AND bl, b1, 255
 79  SHL i, bl, 5
 80  LD B1F0, [i + T28]
 81  XOR B1F0, B1F0, PB7
 82  AND RT4P, B1F0, B28_MF
 83  XOR RT4P, RT4P, TGT4
 84  AND t, m, B28_FF
 85  XOR B1F, B1F0, t
 86  AND t, KX, m
 87  XOR KF, KFA, t
 88  SUB m7, 0, lo7
 89  AND t, m7, DS1
 90  XOR DL, t, DS0
 91  XOR B1F, B1F, DL
 92  XOR RT4P, RT4P, DL
 93  ADD K37, K037, c3y0
 94  ADD CY8, c3y8, K2
 95  SUB CY8, CY8, DL
 96  AND LA3, m, 0
 97  ADD S, S, 1
 98  ST S
```
`P_STAIL`:
```text
  1  LD S
  2  CMP S, 4
  3  BR
```

`INNER_28` (`42`, `32` times per context; instructions `1-38` run at the top of each `la` step, and `39-42` are the loop tail after the four groups):
```text
 1  XOR T, B1F, DL
 2  ADD S, T, KF
 3  SHR S, S, 8
 4  AND Cy, S, B28_M1
 5  XOR Q, RT4P, DL
 6  SUB Q, Q, Yp
 7  SUB D, Q, Cy
 8  AND c2326, D, B28_MF
 9  SHR d4, D, 4
10  AND d4, d4, B28_M1
11  XOR b, c2326, X423
12  ADD y0, b, KC11
13  AND y0, y0, B28_MF
14  XOR y12, y0, D1114
15  ADD y8, y12, CY8
16  ADD y8, y8, DL
17  AND y8, y8, B28_MF
18  XOR b36, y8, B28_TGT36
19  XOR c1518, b36, X415
20  ADD y037, b36, K37
21  AND y037, y037, B28_M1F
22  XOR r, y037, DL
23  SUB c, R5m, r
24  ADD c, c, d4
25  AND c, c, B28_M1F
26  SHL wb, c, 4
27  OR wb, wb, c2326
28  SHL L23, LA3, 20
29  XOR tloa, Tslab, L23
30  XOR tlob, tloa, IMM_B
31  AND a, c1518, V02_C
32  AND bb, wb, V02_W
33  SHL bb, bb, 8
34  OR v02, a, bb
35  AND a, c1518, V13_C
36  SHR a, a, 8
37  AND bb, wb, V13_W
38  OR v13, a, bb
39  ADD DL, DL, LSTEP
40  ADD LA3, LA3, L3STEP
41  CMP LA3, L3END
42  BR
```

**Registers.** First, the facts that can be checked on the shipped listings. They come from a backward liveness pass and can be recounted by hand.
- **After `P_CTX`.** Of everything this section computes per context, only `KC11` stays in a register; `X423` and `X415` are the inherited broadcasts `b28_x4_23` and `b28_x4_15`. The four inherited context broadcasts that `SLAB_HOIST` needs (`p28_y0_810`, `b28_x4_12`, `b28_k0_02`, `b28_k0_37_b17`) are stored with the other 9 words. So they need no register during the slab and group loops.
- **Across the slab and group loops.** The only registers live from this section are the 18 of `LOOP = (Yp, D1114, CY8, K37, R5m, B1F, KF, RT4P, DL, Tslab, LA3, X423, X415, KC11, bg0, bg1, bg2, bg3)`. The walker enforces this by pruning to `LOOP`.
- **Inside `P_SLAB`.** The peak is `24` live registers, at instruction 65: the outputs built so far plus the loaded words not yet consumed.
- **Inside the `INNER_28` body.** The peak is `24`: `LOOP` plus `c1518, wb, a, bb, tloa, tlob` while packing.
- **Dead before the next block.** All `P_SLAB` and `INNER_28` temporaries except `v02, v13, tloa, tlob` are dead before `C0_EVAL_7` runs, and those four are dead before the next step.
- **Unchanged.** `C0_EVAL_7`, `MRG2`, `Y9_7LANE`, `Y9_HIT_EXTRACT`, `M_BACK_WIN` and the solver are unchanged.

Second, the comparison with the inherited allocation that the Section 7 bound (`<= 63/64` at a flush) audits. The 18 `LOOP` registers take the place of inherited loop residents:
- **Named in Section 7.1 and the reference walker (8):** `b7_base_g[0..3]` (4), `T_slab` (1), `d1_1114` (1), and `b7_la`, `b7_lb` (2).
- **Read by the inherited `INNER_28` every step:** the slab and context values `b1_base`, `yp_const`, `lo7`, `y12_2426_sh1`, `c3_y8`, `c3_y0`, `r_tgt5`, `k0_23`, `b28_x4_23`, `b28_k0_11`/`p28_c11`, `b28_x4_15` and `b28_k0_37_b17` (12 values; at least 10 registers even if pairs were pre-combined).
- **Read by the inherited `SLAB_HOIST` every slab:** the context broadcasts `p28_y0_810`, `b28_x4_12`, `b28_k0_02` and `b7_mid4_sh19[0..3]`. They are now in memory or folded into `bg0..bg3`.

So the new loop-resident set (`18`) is no larger than the inherited one (`>= 8 + 10`). The Section 7 peak bounds therefore remain valid, with no spills.

This comparison is the one place where the argument rests on the inherited audit rather than on shipped code. It assumes that the inherited `INNER_28` and `SLAB_HOIST` kept these inputs in registers instead of reloading them with charged `LD`s inside their `59` and `63` ops. If that were false, the worst case is spilling and reloading a few registers around each non-tail flush. The Section 10.2 rows price this:
- `2` registers stored and reloaded at every flush (`W_var + 238`): `time_log2 = 49.83397`;
- `2` registers stored once per slab and reloaded at every flush (`+124` and `+8`): `49.82295`.

Both are below the `7bd873a2` value `49.84614`.

**Code and memory.** Every instruction is charged at `64 B`, and the removed inherited instructions are not credited:
- `CTX_SETUP_POST`: `+36 * 64 = 2,304 B`.
- `SLAB_HOIST`: `101 * 64 = 6,464 B` per copy, counted on top of the inherited `63`-op code.
- `INNER_28`: `+352 B` per copy (its Section 7 code bound goes from `<= 2,336 B` to `42 * 64 = 2,688 B`).
- `SLAB_HOIST` and `INNER_28` are counted twice, because the outer kernel has two copies (Section 4.5).
- `13` stored context words: `416 B`.
- Tables `T28` and `T7`: `16,384 + 1,024 = 17,408 B`.

Phase 1 grows by at most `2,304 + 2 * (6,464 + 352) + 416 + 17,408 = 33,760 B`, to `<= 510,304 B` (Section 6.2). This is still far below the Phase 0 peak `1,037,504 B`, so `memory_log2_bytes = 19.98869` is unchanged.

**Accounting.**
$$U_{\mathrm{CTX\_FIXED}} = 174 + 237 + 4\cdot 101 + 32\cdot 42 + 128\cdot 25 + 10 + 128\cdot 10 = 6{,}649 \quad(\text{was } 7{,}005).$$
`W_var`, `W_CTX_EXACT = 111,844`, the solver and every `H1'`/`H4'`/`H5_exec` measurement are unchanged, because the walk is bit-identical (verified below). `WVAR_BOUND = 6,462` (`PREREG_LZR`, Section 9.9) and `SLV_BOUND = 572` (`PREREG_FUSE4`) carry over exactly.

**Verification.** A participant-run equivalence check walked `100,000` contexts (seeds `b'INNER48_EQV_' + pack('<Q', i)`). It ran both the shipped `frontline.py` of `ac5a6973` (SHA-256 `d2b23446159a8da441c66e36d0121915b314e9d67d7430a1ee49bb9641a43850`) and the shipped `frontline.py` of `7bd873a2` (SHA-256 `21d54c4ae20924c2ab9db51565df09d4d9ec3e380c3c451b7b4c9a11ccc7320d`), each with `verify_all = True`.
- All `16` observations except `units` and `checks`, and both emitted messages, were identical in every context.
- `units` differed by exactly `U_CTX_FIXED` (`-356`) in every context.
- `0` mismatches were recorded in `3,600,000` additional listing checks: `400,000` per-slab and `3,200,000` per-step comparisons with the inherited formulas, plus the per-group `c0c1`/`c0b1` checks.
- Totals: `29,726,612` live steps, `6,139,125` `Y9_7LANE` calls, `83,581` solver calls, `8` roots, mean `W_var` `6,459.46`.

The organizer run of `experiments/frontline.py` re-executes the listings and these checks on every trial (Section 9.2).

### 4.9 Amended: Slab Work Moved to the Context, Small Slab Tables, and `ROL` Packing (this submission)
This section changes the three listings of Section 4.8 again. They are still executed by `experiments/frontline.py`. The walk is still **bit-identical** to `ac5a6973` and to `7bd873a2`. Peak memory is unchanged (`M_PEAK = 1,040,384 B < 2^{20}`).
- **`CTX_SETUP_POST`**: `P_CTX` grows from `36` to **`82`** instructions (`201 + 82 = 283`).
- **`SLAB_HOIST`**: `P_SLAB` shrinks from `98` to **`34`** instructions, plus the `3`-instruction slab loop tail (`101 -> 37`).
- **`INNER_28`**: `42 -> 41` instructions. The two packing shifts become one `ROL` (identity 15).

So **`U_CTX_FIXED = 174 + 283 + 4*37 + 32*41 + 128*25 + 10 + 128*10 = 6,407`** (was `6,649`; `-242` ops per context). The order of slabs, `la` steps, groups and lanes is unchanged, as are every lane value, pass bit, merger decision, `Y9` hit, solver call, leaf and root, and `W_var`. Section 4.8 still holds for the listing conventions, the interpreter, identities 1-5 and 7-10, and the inherited reference formulas. Where it gives the `P_CTX`/`P_SLAB`/`P_STAIL` listings, the `INNER_28` packing instructions `31-38`, the counts `36`/`98`/`101`/`42`, the register peaks, or the code and memory totals, this section governs.

**Why most of the slab work is per context.** The four slabs of a context differ only in `S = 0..3`, with `t47 = 14 | (S >> 1)` and `lo11 = S & 1` (identity 6). Three exact facts follow from the formulas of Section 4.8 (identities 7-10).

12. **The `y12_02` chain does not depend on the slab.** `lo_8_10 = (LB ^ t47) >> 1`, and `t47 >> 1 = 7` for both values of `t47`. So `lo_8_10 = ((x4 >> 8) & 7) ^ 3`. It follows that the whole chain `y12_02 -> s8 -> (y8_02, c3_y8) -> b1_02 -> c0_1214 -> s0 -> (y0_02, c3_y0) -> y12_2426_sh1` of identity 9 is one value per context. That gives the following per-context words:
    - `Yp = y12_2426_sh1 + C0101`;
    - `K37 = K037 + c3_y0`;
    - `CY8C = c3_y8 + K2`, so that `CY8 = CY8C - DL` per slab;
    - `D1114C = c0_1214 << 1`, so that `d1_1114 = D1114C | bcast28(lo11)` per slab (bit `0` of every field of `D1114C` is `0`).

    The same holds for the `c0_1214` fields of the group bases. `P_CTX` 8-28 compute these words once per context. Instruction 10 forms the `T28` offset `lo_8_10 << 5 = ((x4 >> 3) & 224) ^ 96` directly.
13. **The `lh5` broadcast splits by `XOR`.** `lo_hi5 = (LB ^ t47) | lo11 << 4 = LB ^ (t47 | lo11 << 4)`, since `LB < 16`. `bcast7(v << 7)` is linear over `XOR` (fields of `5` bits at bits `7..11` of each `36`-bit lane). So `b7_lo5 = L5C ^ SL[S]`, where `L5C = bcast7(LB << 7) = T7[LB]` per context (`P_CTX` 35-38; `LB << 5 = ((x4 >> 2) ^ 256) & 480`) and `SL[S] = bcast7((t47 | lo11 << 4) << 7)` depends on the slab only. All the other terms of a group base are `L02` (bits `0..2`), `bcast7(8)` (bit `3`), the `c0_1214` field (bits `12..14`), `MA` (bit `19`) and `MH` (bits `20..22`). None of them touches bits `7..11`. So the `OR` with `b7_lo5` equals an `XOR`, and `bg_g = BGC_g ^ SL[S]`. Here `BGC_g` is the Section 4.8 base (identity 10, with `MH`/`bcast7(8)` as there) built with `L5C` in place of `b7_lo5`. `P_CTX` 39-55 build it once per context.

    In the same way, `T_slab = X ^ (X >> 32)` with `X = (base_lo ^ (b7_x4 & B7_FFF)) << 20` and `base_lo = L02 | b7_lo5 = L02 ^ L5C ^ SL[S]`. Shifts are linear over `XOR`, and `X < 2^{248}`, so nothing is lost at bit `256`. That gives `T_slab = TC ^ TS_T[S]`, with:
    - `TC = XC ^ (XC >> 32)` and `XC = (L5C ^ (b7_x4 & B7_FFF)) << 20` per context (`P_CTX` 56-60);
    - `TS_T[S] = Z ^ (Z >> 32)`, with `Z = (L02 ^ SL[S]) << 20`.
14. **The remaining slab words depend on only `7` context bits.** Expand the Section 4.8 formulas with `lo7 = x4[7] ^ (S >> 1)` (`LB` bit `0` is `x4[7]`, and `8` has bit `0` clear):
    - **`b1`, low byte.** `b1_base & 255 = x4[3..6] | (8 ^ t47) << 4`, because `x4[7..10]` cancels between `LB` and `X43`.
    - **`b1`, bit 8.** It is `x4[11] ^ lo11`.
    - **`yp_const`.** It is `x4[11] ^ lo11 ^ lo7`.
    - **The select bit.** It is `YC = b1[8] ^ yp_const ^ k0[31] = lo7 ^ k0[31]`.

    So these words are functions of `(x4[3..7], x4[11], k0[31], S)` alone:
    - `B1F`, `RT4P` and `DL` (identities 1-3);
    - the select mask `m = 0 - YC`;
    - `R5m = bcast28(t47 | (x4[11] ^ lo11) << 4) + B28_31`.

    `P_CTX` 61-68 form the key `KW = (x4[3..7] | x4[11] << 5 | k0[31] << 6) << 7`. `P_SLAB` loads the five words from link-time tables `TW_B1F`, `TW_RT4P`, `TW_DL`, `TW_M` and `TW_R5m`. Each has `512` entries of `32 B` (entry `4 * KW' + S` at byte offset `KW + SO`), `16 KiB` per table. `KF = KFA ^ (KX & m)` is unchanged from identity 3, with `KFA` and `KX` stored per context.

The slab index is now kept scaled: `SO = 32 * S` (`SO = 0` in `P_CTX`, `SO = SO + 32; ST SO` in `P_SLAB`). The slab loop tail is `LD SO; CMP SO, 128; BR` (`3` instructions, as before). The three slab-only tables `TS_L` (`SL`), `TS_T` and `TS_D` (`bcast28(lo11) = B28_M1` or `0`) have `4` entries each and are indexed by `SO` directly. `frontline.py` builds all eight tables with `_tw()` from the closed forms above. These forms are not taken from the walker, so the per-slab and per-step reference checks (below) test them independently.

15. **`ROL` packing in `INNER_28`.** Section 4.8 packed `v02 = (c1518 & V02_C) | ((wb & V02_W) << 8)`. This section keeps `v02' = ror8(v02)` instead, where `ror8` is a `256`-bit rotation and one primitive op (`ROL` by `248`). `(wb & V02_W) << 8` has no bit at or above `256`, so `ror8` of it is `wb & V02_W`, and:
    - `v02' = (r & ror8(V02_C)) | (wb & V02_W)` with `r = ROL(c1518, 248)`;
    - the same `r` gives `v13 = (r & (V13_C >> 8)) | (wb & V13_W)`, because the top `8` bits of `r` (the rotated-in bits `0..7` of `c1518`) lie above every bit of `V13_C >> 8`.

    This saves the `SHL` and the `SHR` and costs the one `ROL` (`-1` op per step). The two `C0_EVAL_7` extractions that read `v02` keep their `2` ops each:
    - group `0`: `(v02 & EXT0) << 15 = ROL(v02' & ror8(EXT0), 23)`, because `v02 & EXT0` has no bit above `232`;
    - group `2`: `(v02 >> 3) & EXT23 = (v02' << 5) & EXT23`, because the bits that `<< 5` loses lie above the top bit of `EXT23`.

    The walker checks `v02' = ror8(v02)` on every step, and checks `c0c1`/`c0b1` against the inherited formulas on every group.

`CTX_SETUP_POST` additions (`82`, once per context; `KC11` stays in a register; `13` words are stored: `SO, KW, KFA, KX, TC, bg0..bg3, D1114C, Yp, K37, CY8C`):
```text
  1  ADD KC11, k011, c11
  2  SHR k, k0, 23
  3  AND klo, k, 255
  4  SHL i, klo, 5
  5  LD KFA, [i + T28]
  6  SUB KFB, B28_256, KFA
  7  XOR KX, KFA, KFB
  8  SHR t, x4, 3
  9  AND t, t, 224
 10  XOR i, t, 96
 11  LD y, [i + T28]
 12  XOR y, y, P28
 13  ADD s8, y, R_LO02
 14  AND y8, s8, B28_M7
 15  SHR c, s8, 3
 16  AND c3y8, c, B28_M1
 17  XOR b02, y8, TGT02
 18  XOR c1214, b02, X412
 19  ADD s0, b02, K002
 20  AND y0, s0, B28_M7
 21  SHR c, s0, 3
 22  AND c3y0, c, B28_M1
 23  XOR y12s, y0, R_LO02
 24  SHL y12s, y12s, 1
 25  ADD Yp, y12s, C0101
 26  ADD K37, K037, c3y0
 27  ADD CY8C, c3y8, K2
 28  SHL D1114C, c1214, 1
 29  SHR t, k0, 7
 30  SHR u, x4, 19
 31  XOR t, t, u
 32  AND t, t, 1
 33  SUB t, 0, t
 34  AND MA, t, B19
 35  SHR t, x4, 2
 36  XOR t, t, 256
 37  AND i, t, 480
 38  LD L5C, [i + T7]
 39  OR BM, L5C, L02
 40  OR BM, BM, MA
 41  SHL C12, c1214, 12
 42  AND t, C12, G0M
 43  OR bg0, t, BM
 44  OR BH, BM, MH
 45  SHR t, C12, 9
 46  AND t, t, G0M
 47  OR bg1, t, BH
 48  OR B8, BM, B7_8
 49  SHR t, C12, 18
 50  AND t, t, G0M
 51  OR bg2, t, B8
 52  OR BH8, BH, B7_8
 53  SHR t, c1214, 15
 54  AND t, t, G0M
 55  OR bg3, t, BH8
 56  AND X4F, bx4, B7_FFF
 57  XOR X, L5C, X4F
 58  SHL X, X, 20
 59  SHR t, X, 32
 60  XOR TC, X, t
 61  SHL t, x4, 4
 62  AND t, t, 3968
 63  SHL u, x4, 1
 64  AND u, u, 4096
 65  OR t, t, u
 66  SHR u, k0, 18
 67  AND u, u, 8192
 68  OR KW, t, u
 69  AND SO, t, 0
 70  ST SO
 71  ST KW
 72  ST KFA
 73  ST KX
 74  ST TC
 75  ST bg0
 76  ST bg1
 77  ST bg2
 78  ST bg3
 79  ST D1114C
 80  ST Yp
 81  ST K37
 82  ST CY8C
```

`SLAB_HOIST` (`34`, four times per context; `P_STAIL` = `LD SO; CMP SO, 128; BR`):
```text
  1  LD SO
  2  LD KW
  3  ADD a, KW, SO
  4  LD B1F, [a + TW_B1F]
  5  LD RT4P, [a + TW_RT4P]
  6  LD DL, [a + TW_DL]
  7  LD M, [a + TW_M]
  8  LD R5m, [a + TW_R5m]
  9  LD KFA
 10  LD KX
 11  AND t, KX, M
 12  XOR KF, KFA, t
 13  LD SL, [SO + TS_L]
 14  LD bg0
 15  XOR bg0, bg0, SL
 16  LD bg1
 17  XOR bg1, bg1, SL
 18  LD bg2
 19  XOR bg2, bg2, SL
 20  LD bg3
 21  XOR bg3, bg3, SL
 22  LD TC
 23  LD t, [SO + TS_T]
 24  XOR Tslab, TC, t
 25  LD D1114C
 26  LD t, [SO + TS_D]
 27  OR D1114, D1114C, t
 28  LD CY8C
 29  SUB CY8, CY8C, DL
 30  LD Yp
 31  LD K37
 32  AND LA3, SO, 0
 33  ADD SO, SO, 32
 34  ST SO
```

`INNER_28` (`41`; instructions `1-30` and `38-41` are those of Section 4.8; `31-37` replace its `31-38`):
```text
  1  XOR T, B1F, DL
  2  ADD S, T, KF
  3  SHR S, S, 8
  4  AND Cy, S, B28_M1
  5  XOR Q, RT4P, DL
  6  SUB Q, Q, Yp
  7  SUB D, Q, Cy
  8  AND c2326, D, B28_MF
  9  SHR d4, D, 4
 10  AND d4, d4, B28_M1
 11  XOR b, c2326, X423
 12  ADD y0, b, KC11
 13  AND y0, y0, B28_MF
 14  XOR y12, y0, D1114
 15  ADD y8, y12, CY8
 16  ADD y8, y8, DL
 17  AND y8, y8, B28_MF
 18  XOR b36, y8, B28_TGT36
 19  XOR c1518, b36, X415
 20  ADD y037, b36, K37
 21  AND y037, y037, B28_M1F
 22  XOR r, y037, DL
 23  SUB c, R5m, r
 24  ADD c, c, d4
 25  AND c, c, B28_M1F
 26  SHL wb, c, 4
 27  OR wb, wb, c2326
 28  SHL L23, LA3, 20
 29  XOR tloa, Tslab, L23
 30  XOR tlob, tloa, IMM_B
 31  ROL r, c1518, 248
 32  AND a, r, V02_C
 33  AND bb, wb, V02_W
 34  OR v02, a, bb
 35  AND a, r, V13_C
 36  AND bb, wb, V13_W
 37  OR v13, a, bb
 38  ADD DL, DL, LSTEP
 39  ADD LA3, LA3, L3STEP
 40  CMP LA3, L3END
 41  BR
```

**Registers** (backward liveness on the shipped listings, counting the destination at each instruction):
- **`P_SLAB`.** Its peak is `19` (instruction `32`: the `18` `LOOP` registers minus `LA3`, plus `SO`). That is lower than the `24`-`25` of Section 4.8.
- **`P_CTX`.** Its peak is `18` registers (instruction `47`), on top of the inherited `38` of `CTX_SETUP_POST`. That gives `<= 56/64`.
- **`INNER_28`.** It keeps `LOOP` plus at most `7` temporaries (`r, wb, a, bb, tloa, tlob` and `v02`/`v13`). That is the same peak as Section 4.8 (`r` replaces the dead `c1518`).
- **Unchanged.** The 18-register `LOOP` set, the walker's pruning to it, and the Section 4.8 comparison with the inherited allocation (the `>= 8 + 10` inherited residents) are unchanged.

**Code and memory** (each instruction at `64 B`):
| Item | Size |
| :--- | ---: |
| `CTX_SETUP_POST` code, `+82 * 64` | `5,248 B` |
| `SLAB_HOIST` + `INNER_28` code, two kernel copies (Section 4.5), `2 * (37 * 64 + 352)` | `5,440 B` |
| `13` stored context words | `416 B` |
| `T28` + `T7` (Section 4.8) | `17,408 B` |
| `TW_*`, `5 * 16,384` | `81,920 B` |
| `TS_*`, `3 * 128` | `384 B` |
| **Total** | **`110,816 B`** |

This replaces the `33,760 B` of the Section 4.8 row of Section 6.2. Phase 1 becomes `<= 510,304 - 33,760 + 110,816 = 587,360 B`, still far below the Phase 0 peak `1,037,504 B`. So `M_PEAK` and **`memory_log2_bytes = 19.98869`** are unchanged.

Building the tables takes fewer than `10^5` operations (`512 * 5` entries and `12` slab entries, each a few word operations). This is within the slack of `S_PREP = 2^{43}` (Section 6.1), as for `T28`/`T7`.

**Accounting.**
$$U_{\mathrm{CTX\_FIXED}} = 174 + 283 + 4\cdot 37 + 32\cdot 41 + 128\cdot 25 + 10 + 128\cdot 10 = 6{,}407 \quad(\text{was } 6{,}649).$$
The walk is bit-identical (verified below). So `W_var`, `W_CTX_EXACT`, the solver and every `H1'`/`H4'`/`H5_exec` measurement carry over exactly: `WVAR_BOUND = 6,462` (`PREREG_LZR`, Section 9.9) and `SLV_BOUND = 572` (`PREREG_FUSE4`).

**Verification.** A participant-run equivalence check walked `100,000` contexts (seeds `b'INNER48_EQV_' + pack('<Q', i)`), each with `verify_all = True`, under two versions of `frontline.py`:
- the shipped file of this submission (SHA-256 `9b18589ae977acc2c06a8f2da8e34dde9fd43431e2a6f648e1138e62c9373084`);
- the shipped file of `ac5a6973` (SHA-256 `d2b23446159a8da441c66e36d0121915b314e9d67d7430a1ee49bb9641a43850`).

The results were:
- All `16` observations except `units` and `checks`, and both emitted messages, were identical in every context.
- `units` differed by exactly `U_CTX_FIXED` (`-242`) in every context.
- The two versions ran the same number of listing checks (`400,000` per-slab, `3,200,000` per-step, plus the per-group `c0c1`/`c0b1` checks), with `0` mismatches.
- Totals: `29,726,612` live steps, `6,139,125` `Y9_7LANE` calls, `83,581` solver calls, `8` roots, mean `W_var` `6,459.46`. These equal the Section 4.8 totals of the same seeds.

The organizer run of `experiments/frontline.py` re-executes the listings and the reference checks on every trial (Section 9.2). The checks are:
- the group bases, `T_slab`, `d1_1114` and `R5m` against the inherited per-slab formulas;
- `v02'`, `v13`, `tlo_a` and `LA3` per step;
- `c0c1`/`c0b1` per group.

## 5. `Y9_HI_ST16` + 4-Window `M_BACK`, Chunked HI-First `Q*_0`-Guarded Solver, and `Lemma CM`

### 5.1 83 KiB `Y9_HI_ST16` + 4-Window `M_BACK` (`0` FN)
For every lane passing `Y9_FAST+B14` (`1.56%` of live steps), `Y9_HIT_EXTRACT` (`22` ops) extracts `(y9, y4lo17, b16 = y4lo17 >> 16)` and indexes **`Y9_HI_ST16[y9 >> 16]`** (`64 KiB`, 2 bits per `(b16, oi)`). Exhaustive backward automaton construction over `d = 31..16` with fixed `Y4[17..31] == 0x1c44` proves that across all `65,536` `y9_hi16` values, only **`4,224 / 65,536`** are alive for `b16 = 0` (killing `52%` of `Y9_FAST+B14` survivors in 1 lookup), and EVERY alive `(oi, b16)` lands in **at most `2` distinct 4-bit state masks `ST16_MASKS[oi][b16][1..2]`** Surviving `(oi, b16)` entries walk 4 tiny 4-bit windows (`M12_15 -> M08_11 -> M04_07 -> M00_03`, `20 KiB` total, `11` ops/window), killing `64%` more with **`0` false negatives** (leaving only `~0.79` solver calls per context).

### 5.2 Chunked HI-First (`d = 16..31 -> d = 0..15`) Exact Scalar `Q*_0`-Guarded Solver
Passing lanes run the deterministic preflight check `CREDIT >= CM_MAX` (`710,000` as amended), lazily compute `(C2_c1, C2_b1, A_BASE, Y12)` (`SLV_LAZY_SETUP = 152` ops), and for each surviving `oi in {0, 1}` execute `SLV_OI_INIT` (`37` ops, checking `HI_OK28 -> HI_OK23 -> HI_OK20` and `m16 = ST16_MASKS & FWD16_FROM12`):
1. **HI Walk First (`d = 16..31`):** `H16_19` (`10` ops) -> `H20_22` (`16` ops, computes `c7` carry of `Y10[0..6] = C2_c1[0..6] + (h1[16..22] ^ E1_STAR_ODD[0..6])`) -> `H23_27` (`18` ops, computes `Y10[7..11] -> Y6[0..4] -> E1_a1[0..4]` with **ZERO carry guessing** and checks **5 exact `Q*_0` guard bits `BC0[16..20] = 0b11111`**, pruning `32x` immediately) -> `H28_31` (`22` ops, computes `Y10[12..15] -> Y6[5..8] -> E1_a1[5..8]` and exact output carries `(c16, c9)`), storing surviving `hisols` (`<= 64`).
2. **LO Walk Second (`d = 0..15`):** Given exact `(c16, c9)` from `hisol`, `SLV_LO_INIT` (`28` ops) walks 4 nibbles `L0 -> L1 -> L2 -> L3` (`16` ops/step, scalar-only — zero 4-lane SWAR needed) checking `BC0[26,28]` at `L0` (`4x`), `BC0[0]` at `L1` (`2x`), `BC0[1]` at `L2` (`2x`), and `BC0[5,7]` + `st16_req` at `L3` (`4x`).
3. **Leaf & Root Verification:** `SLV_LEAF` (`32` ops) checks `((g1 + h2) ^ ((g1 ^ TH[oi]) + (h2 ^ B8))) == TAU[oi]`; `SLV_ROOT` (`113` ops) recovers `(t, w0, w1)` and verifies the full 2-round compression.

### 5.3 Exact Deterministic `Lemma CM` (Worst-Case Single-Pass Solver Debit)
**Theorem (`Lemma CM` — Exhaustively Verified Across All Chunks & States).** Across all `(oi, b16)` and all inputs: `max_pop(m16) = 2`; `max_ch(H16, H20, H23, H28) = (4, 1, 4, 2)` giving worst-case HI node counts `(8, 8, 32, 64)` (`<= 64` `hisols`); `max_ch(L0, L1, L2, L3) = (8, 2, 4, 2)` giving worst-case LO node counts `(8, 16, 64, 128)` (`<= 128` leaves per `hisol`). Under the audited weights of Section 7:
- Per outcome `oi`: `hi_max = 37 + 8*10 + 8*16 + 32*18 + 64*22 = 2,229` ops; per `hisol`: `lo_max = (8+16+64+128)*16 + 128*(32+113) = 22,016` ops.
- *(Submission `373a9775`, Lemma H23X)* `hi_max = 805`, at most `16` hisols per `oi`, `CM = 152 + 2 * (805 + 28 + 16 * 22,016) = 706,330`.
- *(Submission `7794b71a`, LO memo, Section 5.5)* `CM = 708,798`.
- **Amended (fused `H16 x H20` and explicit listings, Sections 5.4-5.6): `CM = 709,213 < CM_MAX = 710,000`.**
- Per context (`<= 896` lanes), worst-case solver debit is **`L_C = 896 * 710,000 = 636,160,000`** (amended; inherited `896 * 3,000,000 = 2,688,000,000`) (about `502x` smaller than Gen-4's `319.488B`, shrinking the Bernstein credit tail to about `0.002` ops/live, Section 8.2).

### 5.4 Amended: Direct `H23X` Lookup of the `Q*_0` Guard (`Lemma H23X`, submission `373a9775`)
In the inherited solver every `H20` node that passes `HI_OK23` iterated over all transitions of its `H23_27` row (up to `4`, mean `2.9`), paying `SLV_H23 = 18` ops per transition, and only then tested the guard `BC0[16..20]`, which keeps `1/32` of them. The guard fixes the 5-bit chunk `h1[23..27]` exactly, so the row can be indexed by it.

**Lemma H23X.** Fix one solver call (`c2_c1, c2_b1, a_base, y12`) and one outcome `oi`. Let `y12q = (y12 ^ (QC0 >> 16)) & 0x1F`, `ab = a_base & 0x1F`, `c2b = (c2_b1 >> 7) & 0x1F`, `c2c = (c2_c1 >> 7) & 0x1F`, `e1 = (E1_STAR_ODD >> 7) & 0x1F`, and define the per-call constants
`t_req = (y12q - ab) mod 32`, `s_req = c2b ^ t_req`, `c5* = (ab + t_req) >> 5`.
For an `H20` node with carry `c7 in {0, 1}` and an `H23_27` transition with chunk `h = h1[23..27]`, the inherited code computes `s10_7 = c2c + (h ^ e1) + c7`, `sa_0_4 = ab + (c2b ^ (s10_7 & 0x1F))` and keeps the transition iff `sa_0_4 & 0x1F == y12q`. Then:
1. the guard holds **iff** `h = ((s_req - c2c - c7) mod 32) ^ e1`;
2. for every kept transition, `sa_0_4 = ab + t_req`, so the carry `c5 = sa_0_4 >> 5` equals the per-call constant `c5*`, and `c12 = s10_7 >> 5` with `s10_7 = c2c + ((s_req - c2c - c7) mod 32) + c7`.

*Proof.* `sa_0_4 & 0x1F == y12q` iff `c2b ^ (s10_7 & 0x1F) == (y12q - ab) mod 32 = t_req` iff `s10_7 & 0x1F == s_req` iff `(h ^ e1) == (s_req - c2c - c7) mod 32` (addition of `c2c + c7` is a bijection mod 32 and `h ^ e1` is a 5-bit value). Item 2 is substitution. `∎`

Within every `H23_27` row (all `2 * 2 * 4 * 32 = 512` rows) the chunks `h` of the listed transitions are pairwise distinct (`frontline.py --selftest`, `h23x_unique`), so each row is stored as a 32-entry table `H23X[oi][b16][state][y9_23][h]` holding the unique transition or empty. Hence **each `H20` node has at most one `H23` successor**, it is found with one load, and the solver output (the `hisols` list, its order, all leaves and roots) is **identical** to the inherited walk; only the charged ops change. Verified: `720,000` random solver inputs compared `hisols` lists element by element (`0` differences, up to `16` hisols per input); `walk_context(verify_all=True)` reruns the inherited solver on every call and counts any difference in `(leaves, roots)` as a mismatch; and `PREREG_H23X` (Section 9.4) did so on every solver call of `10^8` contexts.

New audited blocks (scalar, hand-audited listings; registers well below the inherited solver peak `46/64` since `H23X` replaces the `H23` loop temporaries):

| Block | Runs | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `SLV_H23X_PRE` | once per `oi` call | `40` | `AND ab,a_base,1F`; `XOR t,y12,imm(QC0>>16)`; `SUB t,t,ab`; `AND t,t,1F` (`t_req`); `SHR s,c2b1,7`; `AND s,s,1F`; `XOR s,s,t` (`s_req`); `ADD u,ab,t`; `SHR c5,u,5`; `SHR v_c2c,c2c1,7`; `AND v_c2c,v_c2c,1F`; `SUB sp,s,v_c2c`; `SHR y,y9,23`; `AND y,y,1F`; `SHL y,y,7`; `SHL bo,j,15` (`j in {0,1}` indexes `oi in {0,2}`); `SHL bb,b16,14`; `ADD bo,bo,bb`; `ADD bo,bo,imm(H23X)` (link-time table address); `ADD base,y,bo`; the `y9` chunks for the fused rows: `SHR y9_16,y9,16`; `AND y9_16,y9_16,F`; `SHR y9_20,y9,20`; `AND y9_20,y9_20,7`; and the row tests for `c16 = 0..3` (unrolled, `4` each): `SHR t,m16,c16`; `AND t,t,1`; `CMP t,0`; `BR skip_row` |
| `SLV_H23X` | per `H20` node passing `HI_OK23` | `10` | `SUB hx,sp,c7`; `AND hx,hx,1F`; `XOR h23,hx,imm(e1)`; `SHL a,st,12` (layout `[j][b16][st][y][h]`, `16 KiB` per `(j, b16)`); `SHL h4,h23,2`; `OR a,a,h4`; `ADD a,a,base`; `LD v,[a]`; `CMP v,0`; `BR` |
| `SLV_H23M` | per `H23X` hit | `14` | `SHR n,v,24`; `AND n,n,3`; `SHR k,ok28,n`; `AND k,k,1`; `CMP k,0`; `BR`; `ADD s10,v_c2c,hx`; `ADD s10,s10,c7`; `SHR c12,s10,5`; `AND g23,v,1F`; `SHR e23,v,8`; `AND e23,e23,7FF`; `SHL hh23,h23,23` (`h1[23..27]` for the hisol); `SHL r,n,6` (`H28_31` row offset of the next state) |

(`c7` is computed per fused entry in `SLV_H1620`, Section 5.6. `v_c2c` is the register set in `SLV_H23X_PRE`; the outputs `h23, g23, e23, hh23` are distinct from the `h, g, e` registers of `SLV_H1620`, which stay live for `H28`. Entries are 4 bytes: `g` in bits `0..4`, `e2` chunk in `8..18`, next state in `24..25`, a valid flag in bit `31`.) The inherited per-transition `SLV_H23 = 18` block is no longer executed.

**Lemma CM (as amended in `373a9775`; historical, with `SLV_H23X_PRE = 16`; the current value is in Section 5.6).** An exhaustive enumeration in `--selftest` over both `oi`, both `b16`, every alive `y9[16..31]` and the full `ST16` mask gives worst-case HI counts `(H16 iterations, H20 iterations, H23X nodes, H28 iterations) = (8, 8, 8, 16)`, so at most `16` hisols per `oi`. With the unchanged LO bound `lo_max = 22,016` per hisol:
`hi_max = 37 + 16 + 8*10 + 8*16 + 8*(10 + 14) + 16*22 = 805`,
`CM = 152 + 2 * (805 + 28 + 16 * 22,016) = 706,330 < CM_MAX = 710,000`, so `L_C = 896 * 710,000 = 636,160,000`.

### 5.5 Amended: LO Memo (one `L0..L3` walk per carry key, submission `7794b71a`)
In the inherited LO stage (Section 5.2, item 2) every `hisol` re-walks `L0 -> L1 -> L2 -> L3` from scratch. Inside one solver call for one `oi`, that walk reads only call constants (`l0_row = L0[oi][c0_in][p0]`, `p1..p3`, `m4`, `m8`, `cg12_m`, the `C2_c1/C2_b1/A_BASE/Y12` nibbles and the `q*` guard values) plus three fields of the `hisol`: the carries `c16_in in {0..3}`, `c9_in in {0, 1}`, and `st16_req`, which is used only in the first test of the `L3` step (`t3[3] == st16_req`). Hisols that share `k = (c16_in, c9_in)` therefore walk the same tree. Measured over `20,000` contexts there are `1.018` hisols per context but only `0.300` distinct keys, so the inherited stage repeats most of its work. Typical solver calls produce `4` or `8` hisols that differ only in high bits.

**LO memo.** For each solver call and `oi`, an 8-entry key table starts empty. For each `hisol` in the inherited order:
1. `SLV_LO_HS`: form `k = 2 * c16_in + c9_in`. If `k` has not been walked yet, run the walk once with `SLV_LO_MEMO` and the unchanged per-node `SLV_LO_STEP` charge. The only difference from the inherited walk is that the `L3` step does not compare `t3[3]` with `st16_req`: it keeps every chain passing `BC0[5,7]`. It appends each surviving chain `(t3[3], t0, t1, t2, t3)` to the key's list with `SLV_LO_PUSH`.
2. Scan the key's chain list (`SLV_LO_SCAN` per chain). A chain with tag `t3[3] == st16_req` is exactly a leaf of the inherited per-hisol walk, so it loads its four transition pointers (`SLV_LO_HIT`) and runs the unchanged `SLV_LEAF` / `SLV_ROOT` code on `(h1_hi | lo(h), g1_hi | lo(g), e2_hi | lo(e))`.

**Equivalence.** For a fixed key, the inherited walk with filter `st16_req` visits exactly the tree visited by the memo walk, with the same pruning at `L0..L2`. Its leaves are exactly the memo chains whose tag is `st16_req`, in the same DFS order. The memo changes neither the leaf set nor the order of leaves per hisol. Hence `leaves` and `roots` are identical. The shipped file keeps the inherited per-hisol stage as `solve_hifirst_q0(..., ref = True)`. `walk_context(verify_all = True)`, used on organizer trials, runs it on every solver call and counts any `(leaves, roots)` difference as a mismatch. `PREREG_CML2` (Section 9.5) ran it on every solver call of `2*10^7` contexts.

**Audited listings** (same 24-block word-RAM conventions as Section 7; `hs` points at the hisol record and `arena` at the chain arena):

| Block | When | Ops | Listing |
| :--- | :--- | ---: | :--- |
| `SLV_LO_MINIT` | once per `oi` reaching LO | `2` | `XOR kflags,kflags,kflags`; `ADD arena,abase,0` (`abase`, `kbase`, `one` are resident registers) |
| `SLV_LO_HS` | per hisol | `21` | `LD c16,[hs+O_C16]`; `LD c9,[hs+O_C9]`; `LD st,[hs+O_ST]`; `LD h1h,[hs+O_H]`; `LD g1h,[hs+O_G]`; `LD e2h,[hs+O_E]` (hi chunks used by `SLV_LEAF`); `SHL k,c16,1`; `OR k,k,c9`; `SHL a,k,3`; `ADD a,a,kbase`; `SHR t,kflags,k`; `AND t,t,1`; `CMP t,0`; `BR walk`; `LD i,[a]`; `LD e,[a+64]`; at the scan entry (also the target of `SLV_LO_MEMO`'s `BR scan`) the empty-list test `CMP i,e`; `BR next_hs`; at `next_hs` the hisol loop control `ADD hs,hs,REC`; `CMP hs,hend`; `BR hs_loop` |
| `SLV_LO_MEMO` | per new key | `9` | `SHL t,one,k`; `OR kflags,kflags,t`; `ST [a],arena`; `ADD i,arena,0`; `ADD cy,c16,0`; `ADD ca,c9,0`; *(walk)*; `ST [a+64],arena`; `ADD e,arena,0`; `BR scan` |
| `SLV_LO_STEP` | per walked node | `16` | unchanged (the memo `L3` step omits one `CMP/BR`, still charged `16`) |
| `SLV_LO_PUSH` | per surviving chain | `8` | `ST [arena],t3.st`; `ST [arena+8],p0`; `ST [arena+16],p1`; `ST [arena+24],p2`; `ST [arena+32],p3`; `ADD arena,arena,40`; `CMP arena,arena_cap`; `BR` |
| `SLV_LO_SCAN` | per scanned chain | `6` | `LD t,[i]`; `CMP t,st`; `BR`; `ADD i,i,40`; `CMP i,e`; `BR` (back to `LD t,[i]`; the list is known non-empty on entry) |
| `SLV_LO_HIT` | per matching chain | `4` | `LD p0,[i+8]`; `LD p1,[i+16]`; `LD p2,[i+24]`; `LD p3,[i+32]`; then the unchanged `SLV_LEAF` (`32`) and, on a root, `SLV_ROOT` (`113`) |

**Lemma CM (amended again).** The exhaustive worst-case LO node counts `(8, 16, 64, 128)` of Section 5.3 bound every memo walk by `216` steps and `128` chains, and every scan by `128` chains and `128` hits. There are at most `8` keys and, by Section 5.4, at most `16` hisols per `oi`. So per `oi`:
`805 + 28 + 2 + 8 * (6 + 216 * 16 + 128 * 8) + 16 * (10 + 128 * 6 + 128 * (4 + 32 + 113)) = 354,323`,
and `CM = 152 + 2 * 354,323 = 708,798` at the time of `7794b71a`. With the corrected `SLV_LO_HS = 21` and `SLV_LO_MEMO = 9` (and the Section 5.4/5.6 changes), Section 5.6 gives the current value **`709,213 < CM_MAX = 710,000`**. `CM_MAX` and `L_C = 636,160,000` are unchanged, and `--selftest` checks the formula.

**Memory.** The chain arena needs at most `8 * 128 * 40 B = 40,960 B` per `oi` call, reused across calls. The key tables need `128 B` (8 begin and 8 end pointers) and the new code `50 * 64 B = 3,200 B`. Phase 1 grows (current total `<= 587,360 B`, Section 6.2), still far below the Phase 0 peak `1,037,504 B`, so `memory_log2_bytes = 19.98869` is unchanged.

### 5.6 Amended: Fused `H16_19 x H20_22` Rows (`SLV_H1620`, submission `b69d5357`)
In the inherited HI walk every `H16_19` node (`SLV_H16 = 10`) tested `HI_OK20` and then walked its `H20_22` row (`SLV_H20 = 16`, which also computes the carry `c7`). Exhaustive table structure (Section 5.3) gives `max_ch(H20) = 1`, and in practice every `H16` node passes `HI_OK20`: a profile of `3,000` contexts shows `5.41` `H16` nodes and `5.41` `H20` nodes per context. So the two-level loop is one level with two loop overheads.

**Fused table.** `H1620[oi][b16][c16][y9_16][y9_20]` lists the pairs `(t16, t20)` with `t16 in H16_19[oi][b16][c16][y9_16]` and `t20 in H20_22[oi][b16][t16.state][y9_20]`, in the inherited nested order. Each entry is 4 bytes: `h1[16..22]` in bits `0..6`, the combined `g[16..22]` chunk in bits `7..13`, the combined `7`-bit `e2` chunk in bits `14..20`, the `H23` entry state in bits `24..25`, and a valid flag in bit `31`. There are `2 * 2 * 4 * 16 * 8` rows of `16` bytes, so the table is `32 KiB`.

**Equivalence.** The fused walk drops the `HI_OK20` test and keeps the `HI_OK23` test on `t20.state`. `HI_OK20[ok23][y9_20]` is by construction the set of `H20` entry states that have a bit-level path to a state in `ok23` under `y9[20..22]`. For a state outside it, every `H20_22` transition lands outside `ok23` and is rejected by the `HI_OK23` test, which both versions apply. So the surviving `(t16, t20)` pairs, their order, and everything downstream (`c7`, `H23X`, `H28`, `hisols`) are identical. The inherited nested walk is kept as `solve_hifirst_q0(..., ref = True)`. It is compared on every organizer trial (`verify_all = True`) and on every solver call of `PREREG_FUSE4` (Section 9.6).

**Audited listing.** Rows are `16` bytes (up to four 4-byte entries, zero-terminated unless full); an entry is never `0` because its valid bit `31` is set. Per visited `c16` row (bit set in `m16`), `SLV_H1620_ROW = 15`: `SHL t,y9_16,3`; `OR t,t,y9_20`; `SHL t,t,4`; `SHL r,c16,11`; `ADD r,r,t`; `SHL bo,j,14`; `SHL bb,b16,13`; `ADD r,r,bo`; `ADD r,r,bb`; `ADD p,r,imm(H1620)` (link-time table address; layout `[j][b16][c16][y9_16][y9_20]` of `16 B` rows); `ADD pend,p,16`; `AND c2c,c2_c1,7F` (`c2c[0..6]`, used by the entries); and the final terminator test `LD w,[p]`; `CMP w,0`; `BR done` (charged even when the row is full and the loop exits on `p == pend`). Per fused entry, `SLV_H1620 = 20` (replacing `SLV_H16 + SLV_H20 = 26` per pair): `LD w,[p]`; `CMP w,0`; `BR done`; `ADD p,p,4`; `SHR st,w,24`; `AND st,st,3`; `SHR t,ok23,st`; `AND t,t,1`; `CMP t,0`; `BR next`; `AND h,w,7F`; `XOR u,h,imm(e1[0..6])`; `ADD u,u,c2c`; `SHR c7,u,7`; then the unpack of the two pre-combined chunks that the `H23M`/`H28` listings use: `SHR g,w,7`; `AND g,g,7F`; `SHR e,w,14`; `AND e,e,7F`; at `next`: `CMP p,pend`; `BR loop`. The inherited `H28` step reads these two registers where it read the separate `t16`/`t20` fields (two `SHL`/`OR` pairs fewer).

**Lemma CM (amended again).** The exhaustive enumeration in `--selftest` now counts fused pairs (regardless of `HI_OK20`) and still finds at most `8` per `oi`, so, with `max_pop(m16) = 2` (also checked in `--selftest`), `hi_max = 37 + 40 + 2 * 15 + 8 * 20 + 8 * (10 + 14) + 16 * 22 = 811` and, with the corrected LO blocks (`9 + 216 * 16 + 128 * 8 = 4,489` per key walk, `21 + 128 * 6 + 128 * (4 + 32 + 113) = 19,861` per hisol) and `SLV_RET = 3` per call,
**`CM = 152 + 3 + 2 * (811 + 28 + 2 + 8 * 4,489 + 16 * 19,861) = 709,213 < CM_MAX = 710,000`**.

**Memory.** `+32,768 B` table and `+35 * 64 B` code. Phase 1 stays far below the Phase 0 peak.

---

## 6. Complete All-Phases Memory & Preprocessing Accounting (`< 1 MiB` Zero-Penalty Guarantee)

Under `collision-frontier-v5`, `memory_log2_bytes` charges peak memory across Phases 0, 1, and 2, and `time_log2` includes `S_PREP = 2^{43}` (`preprocessing_log2 = 35`).

### 6.1 Phase 0: Deterministic `< 1 MiB` Construction (Stage A + Stage B + Stage C, Sequential RAM Reuse)
1. **Stage A (Dual-Cube `S6` Family — inherited from `05716c77`):** `build_advice_v3.c` (`51.28B` ops, **`1,037,504 B`** peak RAM, zero `malloc`).
2. **Stage B (`LeanC3_k1_BEST` Concrete `C3` Lift — inherited from `e6ae6023`):** `build_c3_algebraic.c` (`308.14B` ops, `217,721 B` static ELF / `< 315 KiB` conservative word-RAM, zero `malloc`, zero SAT).
3. **Stage C (New Gen-5 Pinned-`OM_STAR` Constructor — `build_pinned_om.c`):** Running sequentially after Stage B (reusing RAM), the inherited standalone zero-`malloc` C constructor `build_pinned_om.c` (`gcc -O3 -Wall -Wextra -Werror`, `0` warnings, total static ELF footprint **`77,138 B = 75.33 KiB << 1 MiB`**) takes ONLY Stage A+B outputs as input (zero hardcoded target coordinates), derives `W4_62 = 0x22, W4B_62 = 0x24, X3_62 = 0x25873834`, maximizes `(e1 - Y3) & 0xFFFF` on the odd-bit-16 `ETA`-class (`E1_STAR_ODD = 0x301379de`), and runs the exact 4-state-vector DP over all `2^{32}` omegas to find the global optimum `OM_STAR = 0x000100e9` in **`7,904` ops** (`< 10^4 << S_PREP`).
4. **Combined Phase 0 Peak & Ops:** `max(1,037,504, 315,000, 77,138) = 1,037,504 B <= M_PEAK = 1,040,384 B < 1 MiB`; combined ops `359.42B << S_PREP = 2^{43} = 8,796B` (`24.5x` headroom).
5. **Honest Interactive Research Provenance Disclosure:** Exploratory discovery of `LeanC3_k1_BEST` (inherited from `e6ae6023`) initially used Lean 4 + CaDiCaL (`~16 MiB` peak solver RAM), while Gen-5's `E1_STAR_ODD`, `OM_STAR`, `X8 = 0` solver, merger, and HI-first solver were discovered via standalone C++/Python analysis. Phase 0 prices the standalone deterministic `< 1 MiB` constructors Stage A + B + C; if an evaluator instead priced the inherited interactive SAT peak (`16 MiB`), `memory_log2_bytes` would be `24.00000` (`+4.00` penalty; Section 10.2).

### 6.2 Phase 1 Exact Memory Inventory (amended total `<= 587,360 B`, below `1 MiB`)
| Phase 1 Component | Structure & Packing | Exact Bytes | KiB |
| :--- | :--- | ---: | ---: |
| `TBL_C0_MASK` | `128 * 32 B` (256-bit masks, reused for `x`) | `4,096` | `4.00` |
| `TBL_FIT` (inherited; not executed since Section 4.5, kept in the total as a conservative over-count) | `128 * 128 * 4 B` (packed `(fk, m_fit, new_bm, m_rem)`) | `65,536` | `64.00` |
| `TBL_B7/B28/TGT4_PAIR/MID4` | Static broadcast & slab helper tables | `5,504` | `5.38` |
| `Y9_HI_ST16` | `65,536 * 1 B` (2 bits per `(b16, oi)`) | `65,536` | `64.00` |
| `M_BACK` + `FWD16_FROM12` | `M12_15 + M08_11 + M04_07 + M00_03 + FWD16` | `22,528` | `22.00` |
| `HI_OK28/23/20` | Exact HI backward reachability masks | `2,624` | `2.56` |
| HI Chunks (`H16/H20/H23/H28`) | Exact packed transitions for `d = 16..31` | `17,408` | `17.00` |
| LO Chunks (`L0..L3`) | Exact packed transitions for `d = 0..15` | `81,920` | `80.00` |
| Scratch (`CTX_SCALAR, SPILL, HISOL`) | Fixed static scratch buffers | `3,584` | `3.50` |
| `H23X` (amended, Section 5.4) | `2 * 2 * 4 * 32 * 32 * 4 B` direct guard table | `65,536` | `64.00` |
| Code for `SLV_H23X_PRE/H23X/H23M` (amended) | `64` ops `* 64 B` | `<= 4,096` | `<= 4.00` |
| Static audited word-RAM code (24 blocks) | `32 B` scalar / `64 B` wide imm (amended bound, Section 7.1) | `<= 40,192` | `<= 39.25` |
| LO memo chain arena + key tables (amended, Section 5.5) | `8 * 128 * 40 B + 128 B` | `41,088` | `40.13` |
| Code for `LO_MINIT/HS/MEMO/PUSH/SCAN/HIT`, `MRG_A/MRG_B/RESET/Y9_OCC`, `MRG_INIT` (amended) and the second copy of the outer kernel (Section 4.5) | `(50 + 26 + 10)` ops `* 64 B` + `16,384 B` | `<= 21,888` | `<= 21.38` |
| `H1620` fused rows + code (amended, Section 5.6) | `2 * 2 * 4 * 16 * 8 * 16 B` + `35 * 64 B` | `35,008` | `34.19` |
| Section 4.9 listings: code (`+82*64`, `2*(37*64 + 352)`), `13` stored context words, tables `T28` + `T7`, `TW_*` (`5 * 16 KiB`), `TS_*` (`3 * 128 B`) | `5,248 + 5,440 + 416 + 17,408 + 81,920 + 384` | `<= 110,816` | `<= 108.22` |
| **Phase 1 Total** (amended) | **Strictly `< 1 MiB`** | **`<= 587,360`** | **`<= 573.59`** |

### 6.3 Phase 2 Output & Overall Peak
Phase 2 streams verified candidate collisions (`208,384 B`, unchanged from `0b563b96`/`e6ae6023`, charged `S_OUT = 430 * 2^{38}`). Overall peak across Phases 0, 1, 2 is `max(1,037,504, 587,360 (amended), 208,384) = 1,037,504 B <= M_PEAK = 1,040,384 B < 2^{20}`, certifying **`memory_log2_bytes = 19.98869`** (zero memory penalty).

---

## 7. Zero-Placeholder 24-Block 256-Bit Word-RAM Static Instruction Audit (`collision-frontier-v5`)

*(Listing conventions for every amended listing: `LD`/`ST` take a base register plus an immediate displacement; scaled or register-indexed addresses are formed with explicit `SHL`/`ADD`; a conditional `BR` follows a `CMP`; table base addresses are link-time immediates, and per-`(oi, b16)` offsets are computed explicitly; constants named `one`, `abase`, `kbase`, `ALL32` are resident registers.)*

*(Amendment: the `CTX_SETUP_POST`, `SLAB_HOIST`, `INNER_28` and `C0_EVAL_7` rows below were changed after the original audit. They are hand-audited instruction-by-instruction in Sections 7.1 and 4.8 (the Section 4.8 listings are executed by `frontline.py`) and were **not** re-run through `audit_wordram_gen5.py`, which is not shipped. The statement below applies to the inherited rows.)* Every single outer and solver block is audited instruction-by-instruction by `audit_wordram_gen5.py` under `collision-frontier-v5` (`256`-bit words, `64` registers, allowed opcodes ONLY `{LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROL, CMP, BR, RAND}`, **`0` forbidden opcodes** `MUL/DIV/CALL/RET/ROR32/POPCNT`; 32-bit rotation = 4 ops, 7-lane `PROR7` = 5 ops, `bcast7` = 7 ops, compile-time masks wide-immediate). Every inherited block satisfies **`actual == charged`**; the amended blocks satisfy `actual <= charged` (for example a rejected `H1620` entry runs `12` of its `20` charged ops):

| Block | Phase | Actual | Charged | Peak Regs | Code (B) | Exact Function |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| `CTX_SETUP_PRE` | outer | `174` | `174` | `32/64` | `5,728` | `RAND`, `W>WB` halt, `X8=0` `D2/K0/K1/K3/D0/X0/K0_base` |
| `D3_BATCH_7` | outer | `30` | `30` | `28/64` | `1,280` | 7-lane `D3_d1` scan for `K0[3..6] == 0` (`<= 32` batches) |
| `CTX_SETUP_POST` (amended, 4.9: `+82`) | outer | `283` | `283` | `<= 56/64` (`38` + `P_CTX` peak `18`) | `<= 12,192` | `C0_a1`, `p28`, `b28`, 12 resident `CTX_Y9` broadcasts (`r0..r11`) |
| `SLAB_HOIST` (replaced, 4.9) | outer | `37` | `37` | `<= 19` (`P_SLAB` peak); comparison with the inherited allocation in Section 4.8 | `<= 2,368` | `4x/ctx`: executed listing of Section 4.9 (`LD` of the context words, `5` `TW_*` and `3` `TS_*` table loads, `bg0..bg3`, `T_slab`, `d1_1114`, `KF`, `CY8`, slab loop tail) |
| `INNER_28` (replaced, 4.8-4.9) | outer | `41` | `41` | `18` loop-resident + `7` temporaries (as in Section 4.8); comparison with the inherited allocation in Section 4.8 | `<= 2,688` | `32x/ctx`: executed listing of Sections 4.8-4.9 (`c0_1518, c0_2326, c0_2731`, `ROL` packing, `tlo`, loop control) |
| `C0_EVAL_7` (amended, 7.1 and 4.6) | outer | `25` | `25` | `<= 57/64` | `<= 1,344` | `128x/ctx`: 7-lane `c0c1 -> y4`, `z=x+B7_3F14_SH7`, `err_hi|err_p` |
| `MRG_A` / `MRG_B` / `MRG_RESET` / `Y9_OCC` / `MRG_INIT` (amended, 4.5-4.7) | outer | `10` / `9` / `4` / `1` / `10` | `10` / `9` / `4` / `1` / `10` | `<= 63/64` (Section 4.5) | `<= 2,304` (+ `<= 16,384` second kernel copy, Section 6.2) | Listings in Section 4.5; replace the inherited `MASK_COMP_7`, `BUF_INIT_EMPTY` and `TBL_FIT_*` blocks (rows removed) |
| `Y9_7LANE` | outer | `81` | `81` | `57/64` | `3,424` | `0` LDs; 7-lane 36-bit `Y9` (`Lemma MB`) + 6-bit `Y9_FAST+B14` |
| `Y9_HIT_EXTRACT` | outer | `22` | `22` | `56/64` | `704` | Extract hitting `(y9, y4lo17, b16)`, load `Y9_HI_ST16` (`64 KiB`) |
| `M_BACK_WIN` | outer | `11` | `11` | `54/64` | `352` | Per 4-bit window (`M12_15, M08_11, M04_07, M00_03`) LD + test |
| `SLV_LAZY_SETUP` | solver | `152` | `152` | `40/64` | `4,864` | Spill/restore + `CREDIT` check + lazy `C2_c1, C2_b1, A_BASE, Y12` |
| `SLV_OI_INIT` | solver | `37` | `37` | `38/64` | `1,184` | `HI_OK28 -> HI_OK23 -> HI_OK20`, `m16 = ST16_MASKS & FWD16` |
| `SLV_H16` / `SLV_H20` | solver | `10` / `16` | `10` / `16` | `38/64` | `832` | `H16_19` + `H20_22` (with exact `c7` carry for `Y10[0..6]`) |
| `SLV_H1620` / `SLV_H1620_ROW` (amended, 5.6) | solver | `20` / `15` | `20` / `15` | `<= 46/64` | `<= 2,240` | Listings in Section 5.6; replace `SLV_H16` + `SLV_H20` (kept only in the `ref = True` reference path) |
| `SLV_LO_MINIT` / `HS` / `MEMO` / `PUSH` / `SCAN` / `HIT` (amended, 5.5) | solver | `2` / `21` / `9` / `8` / `6` / `4` | `2` / `21` / `9` / `8` / `6` / `4` | `<= 46/64` | `<= 3,200` | Listings in Section 5.5 |
| `SLV_H23X_PRE` / `SLV_H23X` / `SLV_H23M` (amended, 5.4) | solver | `40` / `10` / `14` | `40` / `10` / `14` | `<= 46/64` | `<= 4,096` | Hand-audited listings in Section 5.4; replace the per-transition `SLV_H23` loop |
| `SLV_H23` (inherited, no longer executed) / `SLV_H28` | solver | `18` / `22` | `18` / `22` | `42/64` | `1,280` | `H23_27` (`BC0[16..20]` `32x` kill) + `H28_31` (`c16, c9` -> `hisol`) |
| `SLV_LO_INIT` / `STEP` | solver | `28` / `16` | `28` / `16` | `42/64` | `1,408` | Scalar-only `L0..L3` checking `BC0[26,28,0,1,5,7]` + `st16_req` |
| `SLV_LEAF` / `SLV_ROOT` | solver | `32` / `113` | `32` / `113` | `46/64` | `4,640` | Exact `TAU[oi]` leaf predicate / `t, w0, w1` + 2-round compress |
| **Total (inherited rows audited by `audit_wordram_gen5.py`; the amended rows of Sections 4.5, 4.8-4.9, 5.4-5.6 and 7.1 are hand-audited, not machine-audited; the Section 4.8-4.9 rows are executed listings)** | **all** | **0 overruns** | **inherited rows: 0 slack; amended rows: actual `<=` charged (conservative)** | **`<= 63/64` outer, `46/64` solver** | **`<= 40,192`** | **`U_CTX_FIXED = 174 + 283 + 4*37 + 32*41 + 128*25 + 10 + 128*10 = 6,407`** (amended, Sections 7.1, 4.6, 4.7, 4.8 and 4.9; `+10` = `MRG_INIT`, Section 4.5; `128*10` = unconditional `MRG_A` with lazy residual, Sections 4.6-4.7; `283`/`37`/`41` = Section 4.9 listings) |


### 7.1 Amended `C0_EVAL_7` / `INNER_28` / `SLAB_HOIST` (from `2517595c`: `U_CTX_FIXED = 6,219 -> 5,971`, bit-identical lanes; with `MRG_INIT` (Section 4.5) the current value is `5,981`)
*(Current values after Sections 4.6-4.9: `C0_EVAL_7 = 25`, `INNER_28 = 41`, `SLAB_HOIST = 37`, `CTX_SETUP_POST = 283`, `U_CTX_FIXED = 6,407`; Sections 4.8-4.9 replace the `INNER_28` and `SLAB_HOIST` listings and the additions below. The counts and the equation below are historical, as of `2517595c`.)*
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

Instructions 8-27 are exactly the inherited tail. Counting is self-contained: even if the inherited audit had charged the replaced assembly differently, the new kernel is 27 instructions by this listing. *(Section 4.6, submission `fc71154c`: instructions 26-27 are deleted and `C0_EVAL_7` falls through into `MRG_A` on every group, so the executed kernel is instructions 1-25, `25` ops.)*

*Added instructions in the other two blocks (purely additive to rows that passed earlier review):*
- `INNER_28` (+8): `AND a, c0_1518, W:V02_C`; `AND b, w_b, W:V02_W`; `SHL b, b, 8`; `OR v02, a, b`; `AND a, c0_1518, W:V13_C`; `SHR a, a, 8`; `AND b, w_b, W:V13_W`; `OR v13, a, b`.
- `SLAB_HOIST` (+2): `SHR t, X, 32`; `XOR T_slab, X, t`.

*Wide constants:* the inherited assembly used 3 wide masks per group (12 per `INNER_28` step). The new code uses 1 per group plus 4 per step (8 per step). So under any accounting that charges constant materialization, the amendment is cheaper still.

*New counts (historical, at `2517595c`; superseded by Sections 4.6-4.8):* `C0_EVAL_7 = 2 (ext) + 1 (h) + 1 (c0c1) + 3 (c0b1) + 20 (unchanged tail) = 27`, `INNER_28 = 51 + 8 = 59`, `SLAB_HOIST = 61 + 2 = 63`, hence
$$U_{\mathrm{CTX\_FIXED}} = 174 + 201 + 4 \cdot 63 + 32 \cdot 59 + 128 \cdot 27 = 5{,}971 = 6{,}219 - 248 .$$

*Registers and code:*
- Registers: `v02` and `v13` replace `c0_1518` and `w_b`, which are dead after packing; `T_slab` replaces `X`, which was only used for `tlo`; `h` and `ext` replace the temporaries `pa` and `pb`. While `v02`/`v13` are being packed, `c0_1518`, `w_b` and two temporaries are live together, so we bound the `INNER_28` peak by `54 + 2 = 56/64` (conservatively). `C0_EVAL_7` uses at most the same temporaries as before, and we bound it by `57/64`. Both are below `64`, with no spills.
- Code: we bound it by charging every added op at `64 B`, which adds `+128 B` (`SLAB_HOIST`) and `+512 B` (`INNER_28`). `C0_EVAL_7` loses 11 ops (three of them wide-immediate ANDs) and gains 7 (one wide-immediate AND), so it does not grow. Static code is `<= 40,192 B` and Phase 1 was `<= 308,928 B`. The overall peak remains Phase 0's `1,037,504 B`.

*Verification:*
- With `verify_all = True`, `experiments/frontline.py` recomputes the inherited 31-op `pa | pb` assembly and the inherited `c0b1` for **every** group and counts any difference as a `mismatch`. This is in addition to the per-lane scalar check of `pass` against `Y4`, so the `gate_drills` of `--selftest` verify the identity on `4` full contexts.
- Participant-side, `18,400` contexts (`2,355,200` groups) under `verify_all` gave `0` differences.
- Separately, the restructured and inherited walkers returned identical observables on every one of `20` further contexts, except `units`, which is exactly `-248` per context.

Deterministic single-context worst-case variable outer work:
$$W_{\mathrm{CTX\_EXACT}} = 32\cdot 30 + 128\cdot(9+4) + 130\cdot (81 + 1) + 896\cdot(22 + 8\cdot 11) = 111{,}844 < W_{\mathrm{CTX\_CAP}} = 130{,}000$$ (amended for Section 4.7; `111,716` after Section 4.6; `113,384` with `MRG2` alone, Section 4.5; the inherited `TBL_FIT` value was `115,345`).

---

## 8. Deterministic Halts, Exact Arbitrary-Precision Integer Ledger, Power Certificates, and Success Probability

### 8.1 Deterministic Halts (Unconditional Time Upper Bound)
Three hard deterministic halts guarantee total work **never exceeds `N_TOTAL` on any execution path**, whether or not any heuristic holds:
1. **Context cap:** Stop after `RUN_CONTEXTS = 30,985,952,024,014` contexts (expected live steps `>= 9,211,503,817,698,881`).
2. **Outer work halt (`W > WB`):** Before starting a new context, halt if `W > WB`. Because one context adds at most `W_CTX_CAP = 130,000` variable outer units, total variable outer work is unconditionally `<= WB + W_CTX_CAP`.
3. **Solver credit preflight halt (`CREDIT < CM_MAX`):** Before entering the solver on an `M_BACK`-alive lane, halt if remaining `CREDIT < CM_MAX = 710,000` (amended). By `Lemma CM` (amended, Section 5.6), each solver call debits `<= 709,213 < CM_MAX`, so total solver work is unconditionally `<= CREDIT`.

### 8.2 Exact Arbitrary-Precision Integer Ledger
| Ledger Component | Exact Definition / Bound | Exact Integer Value (Word-RAM Units) | Ops / Live Step |
| :--- | :--- | ---: | ---: |
| `FIXED_TOTAL` | `(RUN_CONTEXTS + 1) * 6,407` (Sections 4.5-4.9, 7.1) | `198,526,994,617,864,105` | `21.552072` |
| `M_WVAR` (`H4'`) | `RUN_CONTEXTS * 6,462` (`PREREG_LZR`, Section 9.9) | `200,231,221,979,178,468` | `21.737083` |
| `W_HOEFF` (`exp(-20)`) | `W_CTX_CAP * S_HOEFF` (`S_HOEFF = 17,602,828`) | `2,288,367,640,000` | `0.000248` |
| `WB` (`M_WVAR + W_HOEFF`) | Outer variable halt threshold | `200,233,510,346,818,468` | `21.737331` |
| `W_CTX_CAP` | Deterministic overshoot cap (`111,844 < 130,000`, Section 4.7) | `130,000` | `0.000000` |
| `M_C` (`H5_exec`) | `RUN_CONTEXTS * 572` (`PREREG_FUSE4`, Section 9.6) | `17,723,964,557,736,008` | `1.924112` |
| `T_BERN` (`exp(-20)`) | `ceil(sqrt(40 * L_C * M_C)) + 14 * L_C` (`L_C = 636.16M`) | `21,245,927,964,385` | `0.002306` |
| `CREDIT` | `M_C + T_BERN + CM_MAX` (`CM_MAX = 710,000`) | `17,745,210,486,410,393` | `1.926418` |
| `S_PREP` | `2^{43}` (`preprocessing_log2 = 35`, Stage A + B + C) | `8,796,093,022,208` | `0.000955` |
| `S_ONCE` | `2^{30}` (Phase 1 static table & code initialization) | `1,073,741,824` | `0.000000` |
| `S_OUT` | `430 * 2^{38}` (Phase 2 streamed output phase) | `118,197,499,985,920` | `0.012832` |
| **`N_TOTAL`** | **Exact complete numerator** | **`416,632,710,117,972,918`** | **`45.229607`** |

### 8.3 Exact 100,000th-Power Certificates (Verified in `experiments/frontline.py --selftest`)
- **Time:** With `C = 430`, $\log_2(N_{\mathrm{TOTAL}} / 430) = 49.7833608743\ldots$, certified in exact integer arithmetic by:
  $$430^{100000} \cdot 2^{4978336} \le N_{\mathrm{TOTAL}}^{100000} < 430^{100000} \cdot 2^{4978337} \implies \mathbf{time\_log2 = 49.78337}.$$
- **Memory:** With `M_PEAK = 1,040,384 B < 2^{20}`, certified in exact integer arithmetic by:
  $$2^{1998868} \le M_{\mathrm{PEAK}}^{100000} < 2^{1998869} \implies \mathbf{memory\_log2\_bytes = 19.98869} \text{ (zero penalty)}.$$

### 8.4 Success Probability Proof (`>= 0.39`) Under `H1'`, `H4'`, `H5_exec`
Under `H1'(i)` (`E[L(C)] >= L_MIN = 297.28` live steps/context including `skipped_d3`, and `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770`) and conservative non-zero counter retention `(2^{19} - 1) / 2^{19}` (strictly tighter than `Q*_0`'s exact `(2^{21} - 1) / 2^{21}`):
$$\lambda = \mathrm{RUN\_CONTEXTS} \cdot \frac{29728}{100} \cdot \frac{2^{19}-1}{2^{19}} \cdot \frac{\mathrm{FACTOR}}{2^{96}} = 0.4960000000\ldots \ge 0.49600.$$
By `H1'(ii)` (`rho_c = E[N_c(N_c-1)]/E[N_c] <= 0.0065`; same-lane sibling roots are discussed in Section 9.7) and the pointwise inequality `1{N >= 1} >= N - N(N-1)/2`, each context succeeds with probability `Pr(N_c >= 1) >= E[N_c](1 - rho_c/2) >= 0.99675 E[N_c]`; contexts draw fresh independent coins, so `Pr(no good valid trial) <= exp(-0.99675 lambda)`. Together with Hoeffding's inequality on independent per-context variable outer work in `[0, W_CTX_CAP]` (`Pr(sum W_var > WB) <= exp(-2 * S_HOEFF^2 / RUN_CONTEXTS) <= exp(-20)`), and Bernstein's inequality on independent per-context solver debits in `[0, L_C]` with mean sum `<= M_C` (`Pr(sum U_c > CREDIT - CM_MAX) <= exp(-20)`):
$$\Pr(\text{collision found before halt}) \ge 1 - e^{-0.99675 \cdot 0.49600} - 2 e^{-20} = 0.3900559170\ldots > 0.39 + 5e-05.$$
(The margin above `0.39` is small. If the true mean `W_var` or `U_solver` exceeded its bound, the only effect would be an earlier deterministic halt, which lowers the success probability roughly in proportion to the fraction of contexts not run; Section 10.2 gives the score sensitivity.)

---

## 9. Sealed Pre-Registered Two-PRNG Audit (`PREREG_GEN5_NUCLEAR`) and Organizer Executable Verification

### 9.1 `PREREG_GEN5_NUCLEAR` (`1,048,576` Contexts, `311,743,765` Real 32-Bit Live Steps; inherited measurement of the pre-amendment walker with `TBL_FIT`, `CM_MAX = 3,000,000` and the old solver: its `W_var`/`U_solver` rows are historical, see Sections 9.4-9.6)
Executed outside the organizer sandbox under a protocol file sealed **before compilation and execution** (`prereg_gen5_nuclear_protocol.txt`, **SHA-256 `6dd28bf67a989cd65a2b7665ee735a6e20aa0ca15e4711cdf77932fb1297ba3c`**), across two independent PRNG arms (`N_CTX = 524,288` contexts per arm):
- **All 6 mandatory zero-error gates PASSED (`0` across BOTH arms):** `err_c0 = 0`, `err_mrg = 0`, `err_y9 = 0`, `err_mb_ovf = 0`, `err_mback_fn = 0`, `err_b3 = 0` (every real 32-bit `E3 + Q*_0` root verified directly through full 2-round `compress_2r` on `62 vs 64 B, flags = 3`, `tlo_zero = 0`).
- **Planted 32-bit `E3 + Q*_0` roots:** **`400 / 400`** (`oi0 = 200/200, oi2 = 200/200, fail_y9 = 0, fail_mb = 0`).

| Metric (`PREREG_GEN5_NUCLEAR`) | Arm A (`SplitMix64`, `524,288` ctx) | Arm B (`ChaCha20-20rd`, `524,288` ctx) | Arm Diff | Claimed Bound | Margin |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `live_steps / ctx` (`H1'(i)`) | `297.338526 ± 0.032481` | `297.265518 ± 0.032549` | `1.59 SE` | **`>= 297.28`** (`PREREG_PY100M_L`) | `+1.80 / -0.45 SE` here (slack covers `>= 297.23`) |
| `W_var / ctx` (`H4'`) | `7,977.647161 ± 0.636926` | `7,976.255571 ± 0.638062` | `1.54 SE` | **`<= 7,978`** (`PREREG_PY100M`) | `+0.55 / +2.73 SE` here; `+17.65 SE` pooled `10^8` |
| `U_solver / ctx` (`H5_exec`) | `888.504955 ± 2.088822` | `887.960142 ± 2.075157` | `0.18 SE` | **`<= 889`** (`PREREG_PY100M`) | `+0.24 / +0.50 SE` here; `+12.34 SE` pooled `10^8` |
| Total ops/live (`occ = 6.531/7`), as measured with the inherited `U_CTX_FIXED = 6,219` | `50.733931` (`49.94887` raw) | `50.739877` (`49.94904` raw) | — |
| Same, corrected for the `2517595c` amendment (`-248` ops/ctx, i.e. `-0.834078` / `-0.834283` per live step) | `49.899853` (`49.114792` raw) | `49.905594` (`49.114757` raw) | — | **`49.932487`** (w/ tails+prep) | — |
| `max_ctx_wvar` vs `W_CTX_CAP` | `10,274` | `10,289` | — | `<= 130,000` | **`12.6x` headroom** |
| `max_pass_slv` vs `CM_MAX` | `17,114` | `17,914` | — | `<= 3,000,000` | **`167.5x` headroom** |
| `max_ctx_slv` vs `L_C` | `27,920` | `28,111` | — | `<= 2,688,000,000` | **`95,621x` headroom** |
| `skipped_d3` (included in `live/ctx`) | `4 / 524,288` | `4 / 524,288` | — | included in `L_MIN` | — |
| Clustering `Rx` (`y9_hit / mback`) | `1.00395 / 1.00597` | `1.00373 / 1.00585` | — | filter stages only | full-event clustering: see Section 9.7 |
| Unfiltered `E3` (`32,768` ctx, `9.75M` live) | `1,738 vs 1,785.7` (`0.9733`) | `1,756 vs 1,785.1` (`0.9837`) | — | combined `3,494 vs 3,570.8` | **`0.9785`** (`-1.28 SE`) |
| Real 32-bit `E3 + Q*_0` roots found | `27` (`9 + 18`, exp `27.88`) | `16` (`10 + 6`, exp `27.87`) | — | **`43`** (exp `55.75`, `0` b3 err) | `0` `tlo_zero` |

*(Unfiltered `E1` differential verification on `Y11 = 0x0df48048, DY11 = 0xec12ff5f, DELTA5 = -2` is additionally anchored on `e6ae6023`'s sealed `2^{39}`-trial `PREREG_E1_LEANC3` + `6 x 2^{43}`-equivalent conditioned verification `ratio = 1.0149`.)*

### 9.2 Organizer-Run Executable Verification (`experiments/frontline.py`)
`experiments/frontline.py` (`65,495 B <= 65,536 B`, SHA-256 `9b18589ae977acc2c06a8f2da8e34dde9fd43431e2a6f648e1138e62c9373084`, stdlib-only, no BLAKE3 library, deterministic `PYTHONHASHSEED=0`) executes one complete Gen-5 Nuclear context (`896` `C0_EVAL_7` lanes) per organizer trial with full bit-by-bit live scalar verification on every walked lane, `Lemma MB`, `M_BACK`, and solver debit, emitting unique 62-vs-64-byte root-instance (`t = 0, flags = 11`) 128-bit half-collisions (`words {0, 2, 5, 7}` verified by `verifier/blake3.py`):
- `--selftest`: `ok: true` (`constants`, `exact_counts` including `exact_L_count`, `exact_pinned_om_counts`, and exhaustive `Lemma Y4_4_12`, `gen5_theorems`, `planted_roots` 20/20, `halt_drills`, `gate_drills`, `power_certs` for `49.78337` / `19.98869` plus the exact `N_TOTAL` equality and the success inequality, `smoke_ok`).
- Organizer 256-trial simulation (re-run on the shipped file of this submission with 256 random seeds): **`256 / 256` unique verified 62-vs-64-byte 128-bit half-collisions** on `verifier/blake3.py`, 2-run byte-identical stdout in **`3.0 s`** and `24 MB` peak (`<< 20 s` budget), `229,376` `c0_lanes`, `75,421` live steps (`294.61/trial`), `15,477` `Y9_7LANE` calls (`4.873` live lanes per call with the cascade merger of Section 4.5; the inherited `TBL_FIT` merger packed `6.53`), `1,144` `y9_hits`, `192` metered solver calls, `32` leaves, `329,801` live scalar checks (including one inherited-solver re-run per solver call, the Section 4.6 occupancy-mask comparison per `Y9_7LANE` call, and the Section 4.8-4.9 listing-output comparisons per slab and per `INNER_28` step), mean `wvar_units` `6,360.6` (Section 4.6 accounting) and `solver_units` `506.4` per trial, **`0` `skipped_pass`, `0` `mismatches`, `0` `halted`**. These 256-trial means are sampling noise around the sealed bounds. The `100,000`-context equivalence runs of Sections 4.8 and 4.9 give mean `W_var` `6,459.46`, and an independent re-run on `5,000` other contexts gave `6,463.0` / `571.0`.


### 9.3 `PREREG_PY100M` and `PREREG_PY100M_L`: `10^8`-Context Reference-Walker Measurements (participant-run)
Each context `i` of arm `A` calls `walk_context(seed = "<A>:<i>", wr = 0, cr = CREDIT, verify_all = False)` of `experiments/frontline.py`; the six context words come from `SHAKE256(seed)`. All contexts are counted (D3 misses give `0` live steps). The walker copy used was the candidate file at the time of sealing; it differed from the then-shipped file only in ledger constants and the selftest (later amendments, Sections 4.5 and 5.4-5.6, changed the walker), and the walk itself is identical (it reads `WB` only through the `wr > WB` check with `wr = 0`, and `CREDIT` only as the explicitly passed `cr`). Runs were executed by the participant on a 48-core Linux VM, not by the organizer.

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


### 9.4 `PREREG_H23X`: `10^8`-Context Measurement of the Amended Solver (participant-run, submission `373a9775`)
Protocol sealed before execution (SHA-256 `b3a5360d4ac9436277f86945b093cd95cf88e89d67bc661beb9304715fc9bbf6`; harness SHA-256 `aeb75fa6cf1b526410b33a85ade65d2703c44c20930e82dff6fa7f2c5fb7afaa`). Walker: the amended `experiments/frontline.py` before ledger constants were updated (SHA-256 `1b90b47168b094733bcdb4ffae3555ad605741121f4775d5ea50801e5de2a28c`; it differed from the file shipped in `373a9775` only in `CM_MAX`, `SLV_BOUND`, `N_TOTAL_PROOF`, `K_T`, the docstring and the selftest, none of which the walk reads with `wr = 0, cr = CREDIT`, and in that the walker's separate `solve_hifirst_q0_ref` was folded into the shipped `solve_hifirst_q0(..., ref = True)` to fit the 64 KiB review budget; on `40,945` solver calls from `30,000` further contexts the shipped function in both modes returned exactly the same `(ops, leaves, roots)` as the walker's two functions). Context `i` of arm `X` uses seed `b'PREREG_H23X_' + X + pack('<Q', i)`, `walk_context(seed, verify_all = False)`; the harness re-runs the inherited solver (`solve_hifirst_q0_ref` in the walker) on the arguments of every solver call. Rule fixed in advance: `SLV_BOUND = ceil(pooled mean + 6 SE)`, adopted only if each arm has `mean + 4 SE <= SLV_BOUND` and `0` mismatches.

| Metric (`PREREG_H23X`) | Arm A (`5*10^7`) | Arm B (`5*10^7`) | Pooled (`10^8`) |
| :--- | ---: | ---: | ---: |
| `U_solver / ctx`, amended solver | `677.928660 ± 0.186713` | `677.679554 ± 0.186585` | `677.804107 ± 0.131981` |
| `U_solver / ctx`, inherited solver on the same calls | `887.341209 ± 0.212442` | `887.127558 ± 0.212313` | `887.234383 ± 0.150174` |
| `W_var / ctx` (unchanged walk; report only) | `7,977.222049 ± 0.065224` | `7,977.168517 ± 0.065209` | `7,977.195283 ± 0.046115` |
| `live / ctx` (report only) | `297.310363 ± 0.003330` | `297.308613 ± 0.003329` | `297.309488 ± 0.002354` |
| solver calls / real roots | `41,756,318` / `2591` | `41,758,350` / `2812` | `83,514,668` / `5403` |
| `(leaves, roots)` mismatches vs inherited solver / halts | `0` / `0` | `0` / `0` | **`0`** / `0` |

Result: **`SLV_BOUND = 679`** (pooled mean `+9.06 SE`; arms `+5.74` / `+7.08 SE`). The inherited-solver column reproduces the inherited `PREREG_PY100M` value (`887.15 ± 0.15`), and `W_var` and `live` agree with Section 9.3, as expected since the outer walk is unchanged.

### 9.5 `PREREG_CML2`: `2*10^7`-Context Measurement of the Cascade Merger and LO Memo (participant-run, submission `7794b71a`)
Protocol sealed before execution (SHA-256 `51e6868b098be0ca734dcb9e1b9d778fb91857875352a6375e0f3d10a382d4f9`; harness SHA-256 `2d91ef41f71424bda23463b00de1f83b16a52a1400ed16a2fdaac1cb2d49e497`). Walker: the candidate `experiments/frontline.py` before the ledger constants were updated (SHA-256 `b8cb246e4379fa23a2c6739882badad11eb5158f9af398c2e7ffd4b370468df9`). It differed from the file shipped in `7794b71a` only in `WVAR_BOUND`, `SLV_BOUND`, `N_TOTAL_PROOF`, `K_T` and two docstring lines, none of which the walk reads; the current file has the same outer walk (the `wvar_units` of every reference context in Section 9.6 match). Reference walker: the `PREREG_H23X` walker (SHA-256 `1b90b47168b094733bcdb4ffae3555ad605741121f4775d5ea50801e5de2a28c`). Context `i` of arm `X` uses seed `b'PREREG_CML2_' + X + pack('<Q', i)` and runs `walk_context(seed, verify_all = False)`. Every solver call is re-run with `ref = True` (inherited `H23` walk and per-hisol LO walk), and every 50th context is re-walked by the reference walker. Rule fixed in advance: `ceil(pooled mean + 6 SE)` for both `W_var` and `U_solver`, adopted only if each arm has `mean + 4 SE <=` the bound, both mismatch counts are `0`, and `max W_var <= W_CTX_CAP`.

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

Result: **`WVAR_BOUND = 7,830`** (pooled `+12.35 SE`) and **`SLV_BOUND = 526`** (pooled `+7.10 SE`). The inherited-solver column reproduces the `PREREG_PY100M` value `887.147 ± 0.150`, and `live` agrees with Sections 9.3 and 9.4. A first version of this protocol (`PREREG_CML`, seed prefix `b'PREREG_CML_'`) crashed after one progress line because its harness re-wrapped the solver for each chunk. v2 fixes the wrapper and uses fresh seeds; no v1 number is used. An earlier cascade-only run (`PREREG_CASC`) was aborted after one chunk once the combined walker existed; none of its numbers are used either. *(The `PREREG_H23X` harness had the same per-chunk re-wrapping. There it only repeated the reference-solver computation: each chunk's own counters, and so the reported numbers, are unaffected.)*

### 9.6 `PREREG_FUSE4`: `2*10^7`-Context Measurement of the Solver with the Final Charges (participant-run, submission `b69d5357`)
Protocol sealed before execution (SHA-256 `22eb989cf526819f6be2ace4021230fe2a141d0094869424326805350f0a606c`; harness SHA-256 `477ca2e14497b1d2366e93999754298b835aedfc0831dccf2eea9ab2557ba63a`; both reproduced in Appendix A). Walker: the candidate `experiments/frontline.py` before the ledger constants were updated (SHA-256 `338afcc915ae6fd80f91a65f0888d31658ad1f5ed8f6dfadc897d744ea2f1bf8`). It differs from the shipped file only in `SLV_BOUND`, `N_TOTAL_PROOF`, `K_T` and the docstring title. Reference walker: the shipped `frontline.py` of `7794b71a`. Seeds `b'PREREG_FUSE4_' + X + pack('<Q', i)`; `walk_context(seed, verify_all = False)`. Every solver call is re-run with `ref = True`, and every 50th context is re-walked by the reference walker (`live`, `y9_hits`, `solver_calls`, `leaves`, `roots`, `wvar_units` must match). Rule fixed in advance: `SLV_BOUND = ceil(pooled mean + 6 SE)`, each arm `mean + 4 SE <= SLV_BOUND`, `0` mismatches.

Earlier runs used the same search and harness with lower charges and are superseded: `PREREG_FUSE` (`488.343751 ± 0.158833`, before the first review; underlies the failed `a1a9f8e7`) and `PREREG_FUSE2` (`511.773124 ± 0.164519`, `0` mismatches, before the explicit-listing corrections of the top note, item 4; its protocol and harness remain in Appendix A). A run `PREREG_FUSE3` with intermediate charges was sealed and then aborted before its first arm finished, when the second review found more uncharged work; its partial output is not used.

| Metric (`PREREG_FUSE4`) | Arm A (`10^7`) | Arm B (`10^7`) | Pooled (`2*10^7`) |
| :--- | ---: | ---: | ---: |
| `U_solver / ctx` (final charges) | `569.807821 ± 0.255708` | `570.482834 ± 0.256006` | `570.145328 ± 0.180918` |
| `U_solver / ctx`, inherited solver on the same calls | `886.817451 ± 0.474731` | `888.278475 ± 0.475643` | `887.547963 ± 0.336008` |
| `W_var / ctx` (unchanged walk; report only) | `7,828.689219 ± 0.171591` | `7,828.467188 ± 0.171529` | `7,828.578204 ± 0.121311` |
| `live / ctx` (report only) | `297.312093 ± 0.007445` | `297.294797 ± 0.007444` | `297.303445 ± 0.005264` |
| solver calls / roots / halts | `8,349,400` / `525` / `0` | `8,354,704` / `602` / `0` | `16,704,104` / `1127` / `0` |
| solver `(leaves, roots)` mismatches | `0` | `0` | **`0`** |
| reference contexts / mismatches | `200,000` / `0` | `200,000` / `0` | `400,000` / **`0`** |

Result: **`SLV_BOUND = 572`** (pooled `+10.25 SE`). `W_var` agrees with `PREREG_CML2` (`7,828.501 ± 0.121`).

### 9.7 Sibling Roots and Context Clustering (`H1'(ii)`)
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

### 9.8 `PREREG_OCC`: `2*10^7`-Context Measurement of the Outer Walk after Section 4.6 (participant-run, submission `fc71154c`)
Protocol sealed before execution (SHA-256 `85071f2f847c6e209cf64fa9d76230c665e11a82778f1c219825faeb9daf6bfc`; harness SHA-256 `cc4ef2fbd28082d462f4bafba9dc9fdf511c3a18c9b67e1317de5f42264fbdd3`; both reproduced in Appendix A.7-A.8). Walker: the candidate `experiments/frontline.py` before the ledger constants were updated (SHA-256 `3ded505899879c9d5355066ff71e4fba94102e9f5b3d1c91b20b0acfd89012b4`). The shipped file differs from it only in `WVAR_BOUND`, `N_TOTAL_PROOF`, `K_T`, the two selftest constants (`W_CTX_EXACT`, `U_CTX_FIXED`), the docstring and shortened comments (to stay within the `64 KiB` experiment-source budget); the code of `walk_context` is otherwise identical. Reference walker: the shipped `frontline.py` of `b69d5357` (SHA-256 `d17323ad...af665`). Seeds `b'PREREG_OCC_' + X + pack('<Q', i)`; `walk_context(seed, verify_all = False)`. Every 50th context is re-walked by the reference walker and by the candidate walker with `verify_all = True` (which compares the one-op `Y9_OCC` hit word against the inherited three-op word on every `Y9_7LANE` call): `(live, y9_calls, y9_hits, y9_hi, mback, solver_calls, leaves, roots, solver_units)` must agree across all three walks, the `verify_all` `W_var` must equal the plain one, and `old W_var - new W_var - 2 * y9_calls` must be `11 * G` with `0 <= G <= 128`. Rule fixed in advance: `WVAR_BOUND = ceil(pooled mean + 6 SE)`, each arm `mean + 4 SE <= WVAR_BOUND`, all counters `0`, no halts, `max W_var <= W_CTX_CAP`.

| Metric (`PREREG_OCC`) | Arm A (`10^7`) | Arm B (`10^7`) | Pooled (`2*10^7`) |
| :--- | ---: | ---: | ---: |
| `W_var / ctx` (Section 4.6 accounting) | `6,401.917285 ± 0.161540` | `6,402.175891 ± 0.161542` | `6,402.046588 ± 0.114227` |
| `max_ctx_wvar` | `9,803` | `9,606` | `<= W_CTX_CAP = 130,000` |
| `U_solver / ctx` (unchanged solver; report only) | `569.874235 ± 0.255577` | `569.545916 ± 0.255504` | `569.710076 ± 0.180694` |
| `live / ctx` (report only) | `297.302590 ± 0.007444` | `297.316491 ± 0.007445` | `297.309540 ± 0.005264` |
| `Y9_7LANE` calls / ctx (report only) | `61.4064` | `61.4095` | `61.4080` |
| solver calls / real roots / halts | `8,350,763` / `519` / `0` | `8,346,731` / `554` / `0` | `16,697,494` / `1073` / `0` |
| reference contexts / mismatches / identity failures | `200,000` / `0` / `0` | `200,000` / `0` / `0` | `400,000` / **`0`** / **`0`** |
| `verify_all` checks / mismatches + `skipped_pass` | `251,207,574` / `0` | `251,225,595` / `0` | `502,433,169` / **`0`** |
| mean `old W_var - new W_var` on reference contexts | `1426.578` | `1426.689` | `1426.633` |

Result: **`WVAR_BOUND = 6,403`** (pooled `+8.35 SE`; arms `+6.70` / `+5.10 SE`). Consistency: `PREREG_CML2` measured the `b69d5357` walk at `7,828.501 ± 0.121`, and the mean saving on the reference contexts (`1426.6`) matches `11 * 118.6 + 2 * 61.4 ≈ 1,427.6`, so `6,402.0 ≈ 7,828.5 - 1426.6`. `U_solver` and `live` agree with `PREREG_FUSE4` (`570.145 ± 0.181`, `297.303 ± 0.005`), as expected since the solver and the lane stream are unchanged.

### 9.9 `PREREG_LZR`: `2*10^7`-Context Measurement after the Lazy Merger Residual (participant-run, submission `7bd873a2`)
Protocol sealed before execution (SHA-256 `0e01a138e8185145a35846d82967dcbd0eefd5a1fd93d14964789fa9a2f343ae`; harness SHA-256 `73a950e339c43305bcb984637c151db0c51920b754fb77acf1471fd53c86395f`; both reproduced in Appendix A.9-A.10). Walker: the candidate `experiments/frontline.py` before the ledger constants were updated (SHA-256 `1a995c09d0424d7e76e7051f3ff88c3ad67a3bbb388fac40849a249b96f6f7da`). The shipped file differs from it only in `WVAR_BOUND`, `N_TOTAL_PROOF`, `K_T`, the docstring title and two comments. Reference walker: the shipped `frontline.py` of `fc71154c` (SHA-256 `e2509c77...eb108`). Seeds `b'PREREG_LZR_' + X + pack('<Q', i)`; `walk_context(seed, verify_all = False)`. Every 50th context is re-walked by the reference walker and by the candidate walker with `verify_all = True`. The tuple `(live, y9_calls, y9_hits, y9_hi, mback, solver_calls, leaves, roots, solver_units)` must agree across the three walks. `new W_var - old W_var`, which is the number of non-tail flushes, must lie in `[y9_calls - 2, y9_calls]`. The `verify_all` `W_var` must equal the plain one. Rule fixed in advance: `WVAR_BOUND = ceil(pooled mean + 6 SE)`, each arm `mean + 4 SE <= WVAR_BOUND`, all counters `0`, no halts, `max W_var <= W_CTX_CAP`.

| Metric (`PREREG_LZR`) | Arm A (`10^7`) | Arm B (`10^7`) | Pooled (`2*10^7`) |
| :--- | ---: | ---: | ---: |
| `W_var / ctx` (Section 4.7 accounting) | `6,460.998379 ± 0.163064` | `6,461.302581 ± 0.163081` | `6,461.150480 ± 0.115309` |
| `max_ctx_wvar` | `10,095` | `9,974` | `<= W_CTX_CAP = 130,000` |
| `U_solver / ctx` (unchanged solver; report only) | `570.044855 ± 0.255989` | `569.715307 ± 0.255490` | `569.880081 ± 0.180835` |
| `live / ctx` (report only) | `297.300418 ± 0.007446` | `297.308188 ± 0.007443` | `297.304303 ± 0.005264` |
| `Y9_7LANE` calls / ctx (report only) | `61.4037` | `61.4069` | `61.4053` |
| solver calls / real roots / halts | `8,348,719` / `516` / `0` | `8,348,738` / `550` / `0` | `16,697,457` / `1066` / `0` |
| reference contexts / mismatches / identity failures | `200,000` / `0` / `0` | `200,000` / `0` / `0` | `400,000` / **`0`** / **`0`** |
| `verify_all` checks / mismatches + `skipped_pass` | `251,196,227` / `0` | `251,202,649` / `0` | `502,398,876` / **`0`** |
| mean `new W_var - old W_var` (non-tail flushes) on reference contexts | `59.402` | `59.393` | `59.397` |

Result: **`WVAR_BOUND = 6,462`** (pooled `+7.37 SE`; arms `+6.14` / `+4.28 SE`). Consistency check: `PREREG_OCC` measured the `fc71154c` accounting at `6,402.047 ± 0.114`, and `6,402.05 + 59.40 ≈ 6,461.45`.

---

## 10. Heuristic Disclosures, Sensitivity Analysis, and Honest Limitations

### 10.1 Three Declared Heuristics (`claim.json`)
1. **`H1prime-rate-and-dependence` (score-critical):** (i) Per-context expected good valid trials `E[N_c] >= L_MIN * ((2^{19} - 1)/2^{19}) * FACTOR / 2^{96}` with `L_MIN = 297.28` (`PREREG_PY100M_L`, Section 9.3, including `skipped_d3`) and `FACTOR = floor(97 * 2^{42} / 100) = 4,266,105,115,770` (`97.00%` of `R_eff_live = 2^{42}`, `97.09%` of the exact `0.999103 * 2^{42}` emitted-`Y4` mean); (ii) context-level clustering `rho_c <= 0.0065` (inherited value), converted into `exp(-0.99675 lambda)` by the exact Bonferroni inequality of Section 8.4; same-lane sibling roots make `rho_c ~ 1.88 c` and Section 9.7 gives the sibling evidence (`0/404` equal output differences). No `H1'(iii)` straddling heuristic is needed (zero straddling contexts).
2. **`H4prime-outer-work` (supporting):** Expected per-context variable outer work with the cascade merger under the accounting of Sections 4.6-4.7 (`MRG_A` charged in `U_CTX_FIXED`, `Y9_OCC = 1`, `MRG_RESET = 4`) `E[W_var(C)] <= 6,462` (`PREREG_LZR` pooled `6,461.150 ± 0.115`, Section 9.9; the `fc71154c` accounting measured `6,402.047 ± 0.114` in `PREREG_OCC`, Section 9.8, and the `b69d5357` accounting `7,828.501 ± 0.121` in `PREREG_CML2`). Failure can only trigger the deterministic `W > WB` halt (lowering success probability, never violating `time_log2`).
3. **`H5exec-executed-solver-work` (supporting):** Expected per-context metered solver debit of the solver with `H23X`, the LO memo and the fused `H16 x H20` rows `E[U_solver(C)] <= 572` (`PREREG_FUSE4` pooled `570.145 ± 0.181`, Section 9.6; `7794b71a` measured `524.813 ± 0.167` in `PREREG_CML2`, Section 9.5; `H23X` alone measured `677.804 ± 0.132` in `PREREG_H23X`, Section 9.4). Failure can only trigger the deterministic `CREDIT < CM_MAX` halt (lowering success probability, never violating `time_log2`).

### 10.2 Sensitivity Table
| Perturbation / Alternative Accounting | Resulting `time_log2` | `memory_log2_bytes` | Scalar Score | Delta vs. Claim |
| :--- | ---: | ---: | ---: | ---: |
| **Claimed** | **`49.78337`** | **`19.98869`** | **`49.78337`** | `+0.00000` |
| `ac5a6973` accounting (Section 4.8 listings; `U_CTX_FIXED = 6,649`) | `49.80910` | `19.98869` | `49.80910` | `+0.02573` |
| `7bd873a2` accounting (inherited `INNER_28 = 59`, `SLAB_HOIST = 63`, `CTX_SETUP_POST = 201`; `U_CTX_FIXED = 7,005`) | `49.84614` | `19.98869` | `49.84614` | `+0.06277` |
| `51568512` accounting (`SLAB_HOIST` added to the unshipped inherited block; `U_CTX_FIXED = 6,637`) | `49.80784` | `19.98869` | `49.80784` | `+0.02447` |
| Hypothetical: each of the `11` table loads (`3` in `P_CTX`, `8` in `P_SLAB`) charged as `4` ops (`U_CTX_FIXED + 3 * 3 + 4 * 8 * 3`) | `49.79459` | `19.98869` | `49.79459` | `+0.01122` |
| Hypothetical: each `256`-bit `ROL` charged as `SHL + SHR + OR` (`2 * (32 + 32)` extra ops per context, `INNER_28` and `C0_EVAL_7` group `0`) | `49.79703` | `19.98869` | `49.79703` | `+0.01366` |
| Hypothetical: `2` extra registers stored and reloaded around every non-tail flush (`W_var + 4 * 59.4`, rounded up) | `49.80868` | `19.98869` | `49.80868` | `+0.02531` |
| Hypothetical: `2` extra registers stored once per slab, reloaded at every flush (`W_var + 2 * 61.4`, `U_CTX_FIXED + 8`) | `49.79746` | `19.98869` | `49.79746` | `+0.01409` |
| Solver bound `+10%` | `49.78949` | `19.98869` | `49.78949` | `+0.00612` |
| `H4'` bound `+5%` (rounded up, `6,786`) | `49.81772` | `19.98869` | `49.81772` | `+0.03435` |
| `H4'` and `H5_exec` both `+10%` (`7,109`, `629.2`) | `49.85702` | `19.98869` | `49.85702` | `+0.07365` |
| Hypothetical hidden extra op per `C0_EVAL_7` group (`U_CTX_FIXED + 128`) | `49.79703` | `19.98869` | `49.79703` | `+0.01366` |
| Hypothetical hidden extra op per `Y9_7LANE` call (`W_var + 62`) | `49.79000` | `19.98869` | `49.79000` | `+0.00663` |
| `L_MIN` tightened `-5%` (`RUN_CONTEXTS / 0.95`) | `49.85734` | `19.98869` | `49.85734` | `+0.07397` |
| `H1'(i)` factor `97% -> 95%` (`RUN_CONTEXTS * 97/95`) | `49.81341` | `19.98869` | `49.81341` | `+0.03004` |
| `H1'(i)` factor `97% -> 90%` (`RUN_CONTEXTS * 97/90`) | `49.89139` | `19.98869` | `49.89139` | `+0.10802` |
| If the inherited interactive SAT peak (`16 MiB`) were priced for Phase 0 | `49.78337` | `24.00000` | `53.78337` | `+4.00000` |

### 10.3 Honest Limitations
- No full 256-bit 2-round BLAKE3 collision is exhibited; the full joint event (`~2^{-54}` per live step, `~2^{-45.8}` per context) is unreachable by direct simulation (though `43` real 32-bit `E3 + Q*_0` roots and `3,494` real 32-bit unfiltered `E3` roots on `62 vs 64 B, flags = 3` are directly produced and verified).
- `H1'`, `H4'`, and `H5_exec` are explicit unproved heuristic premises anchored on exact finite coupled counts (`exact_L_count`, `exact_pinned_om_counts`, `Lemma Y4_4_12`, `analyze_y4lo_walsh`), the participant C++ run `PREREG_GEN5_NUCLEAR`, and the participant reference-walker runs of Sections 9.3-9.6, all outside the organizer sandbox. The Section 4.8 listings are executed by `experiments/frontline.py`; the other amended listings (Sections 4.5, 5.4-5.6, 7.1) are hand-audited only; the inherited machine auditor is not shipped. `H1'(ii)` in particular depends on the sibling-root conditional success `c`, which is supported (`0/404`) but not measured to the needed precision.
- Organizer digest verification checks only the exact 128-bit root-instance (`t = 0, flags = 11`) half-collision on words `{0, 2, 5, 7}` of 62-vs-64-byte pairs; it does not verify non-root counter-instance half-collisions or attack cost.

## Appendix A. Sealed Protocols and Harnesses of `PREREG_CML2`, `PREREG_FUSE2`, `PREREG_FUSE4`, `PREREG_OCC` and `PREREG_LZR`
These are the exact files used, so the measurements can be re-run. Each harness imports the walker under test (`walkern` for `PREREG_CML2`, `walkerf` for `PREREG_FUSE2`/`PREREG_FUSE4`/`PREREG_OCC`/`PREREG_LZR`) and the reference walker as `walkerh` from its own directory (Sections 9.5 and 9.6 name the walker files by SHA-256).

### A.1 `PREREG_CML2` protocol
SHA-256 `51e6868b098be0ca734dcb9e1b9d778fb91857875352a6375e0f3d10a382d4f9`.

```text
PREREG_CML2 protocol (sealed before execution; v2 of PREREG_CML)

Purpose: measure, on one walker, E[W_var(C)] with the two-buffer cascade merger (MRG_A / MRG_B /
flush replacing MASK_COMP / TBL_FIT_*) and E[U_solver(C)] with the LO memo (one L0..L3 walk per
distinct (c16_in, c9_in) key per solver call), and cross-check that neither change alters what
the walk finds.

Walker: walkern.py = candidate experiments/frontline.py before ledger constants are updated,
SHA-256 b8cb246e4379fa23a2c6739882badad11eb5158f9af398c2e7ffd4b370468df9.
Reference walker: walkerh.py = PREREG_H23X walker (old merger, per-hisol LO walk),
SHA-256 1b90b47168b094733bcdb4ffae3555ad605741121f4775d5ea50801e5de2a28c.
Harness: run_cml.py (v2), SHA-256 2d91ef41f71424bda23463b00de1f83b16a52a1400ed16a2fdaac1cb2d49e497.
walk_context(seed, verify_all=False), default wr=0, cr=CREDIT.
Every solver call is re-run with ref=True (inherited H23 + per-hisol LO walk); any difference in
(leaves, roots) is a mismatch. Every 50th context (i % 50 == 0) is also walked by the reference
walker; any difference in (live, y9_hits, solver_calls, leaves, roots) is a ref mismatch.

Arms: A and B, 10,000,000 contexts each; context i of arm X uses seed
  b'PREREG_CML2_' + X + struct.pack('<Q', i),  i = 0 .. 9,999,999.
Statistics per arm: n, sum and sum of squares of W_var, U_solver, inherited-solver ops, live;
max W_var, max U_solver.

Decision rule (fixed now):
  WVAR_BOUND_NEW = ceil(pooled mean(W_var) + 6 * pooled SE),
  SLV_BOUND_NEW  = ceil(pooled mean(U_solver) + 6 * pooled SE).
  Each is adopted only if, for each arm separately, mean + 4 * SE <= the bound, and mismatches == 0
  and ref mismatches == 0 in both arms, and max W_var <= W_CTX_CAP = 130,000. Otherwise keep
  the previous bounds (7,978 and 679).
  live and the inherited-solver ops are recorded as consistency checks only.

Earlier aborted run: a cascade-only W_var run (PREREG_CASC, protocol SHA-256
21dc7a0853bb6253e019cf2ffe90fbf024a1b03d5828e5803b98672325ef7a87) was started at 22:11 UTC and
aborted at about 22:20 UTC after the first chunk of arm A, because the combined walker supersedes
it. None of its numbers are used.

v1 of this protocol (seed prefix b'PREREG_CML_') crashed at 22:24-22:26 UTC: the harness wrapped
the solver again for every chunk a worker processed, and the second chunk failed with a
TypeError. One progress line was printed (arm A, first 50,000 contexts). v2 wraps the solver once
per worker process and uses the fresh seed prefix b'PREREG_CML2_', so no context seen in v1 is reused.
Nothing else changed: same walkers, same arms and sizes, same decision rule.
```

### A.2 `PREREG_CML2` harness (`run_cml.py`)
SHA-256 `2d91ef41f71424bda23463b00de1f83b16a52a1400ed16a2fdaac1cb2d49e497`.

```text
# PREREG_CML measurement harness (participant-side). Usage: run_cml.py ARM N_CTX OUT.json [WORKERS]
import sys, json, struct, multiprocessing as mp
sys.path.insert(0, '.')
CHUNK = 50000
REF_EVERY = 50
KEYS = ('live', 'y9_hits', 'solver_calls', 'leaves', 'roots')
def work(args):
  arm, start, n = args
  import walkern as fl
  import walkerh as fh
  ref = [0, 0]                      # inherited-solver ops (incl. LAZY per call), solver mismatches
  if not hasattr(fl, '_orig_solver'):          # wrap once per worker process (chunks reuse the module)
    fl._orig_solver = fl.solve_hifirst_q0
  orig = fl._orig_solver
  def wrapped(*a):
    r = orig(*a); q = orig(*a, ref=True)
    ref[0] += q[0]
    if r[1:] != q[1:]: ref[1] += 1
    return r
  fl.solve_hifirst_q0 = wrapped
  S = dict(n=0, sw=0, sw2=0, su=0, su2=0, sr=0, sr2=0, sl=0, sl2=0, maxw=0, maxu=0, calls=0, roots=0, halted=0,
           mism=0, ref_n=0, ref_mism=0)
  for i in range(start, start + n):
    seed = b'PREREG_CML2_' + arm.encode() + struct.pack('<Q', i)
    ref[0] = 0
    _, _, o, _ = fl.walk_context(seed, verify_all=False)
    w = o['wvar_units']; u = o['solver_units']; l = o['live']; r = ref[0] + o['solver_calls'] * fl.U_SLV_LAZY_SETUP
    S['n'] += 1; S['sw'] += w; S['sw2'] += w * w; S['su'] += u; S['su2'] += u * u; S['sr'] += r; S['sr2'] += r * r
    S['sl'] += l; S['sl2'] += l * l; S['maxw'] = max(S['maxw'], w); S['maxu'] = max(S['maxu'], u)
    S['calls'] += o['solver_calls']; S['roots'] += o['roots']; S['halted'] += o['halted'] != 0
    if i % REF_EVERY == 0:
      _, _, q, _ = fh.walk_context(seed, verify_all=False)
      S['ref_n'] += 1
      if tuple(o[k] for k in KEYS) != tuple(q[k] for k in KEYS):
        S['ref_mism'] += 1
  S['mism'] = ref[1]
  return S
if __name__ == '__main__':
  arm, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
  jobs = [(arm, s, min(CHUNK, N - s)) for s in range(0, N, CHUNK)]
  T = None
  with mp.Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 24) as pool:
    for k, S in enumerate(pool.imap_unordered(work, jobs)):
      if T is None: T = dict(S)
      else:
        for key in T: T[key] = max(T[key], S[key]) if key in ('maxw', 'maxu') else T[key] + S[key]
      if k % 20 == 0:
        print(k, len(jobs), T['n'], T['sw'] / T['n'], T['su'] / T['n'], T['sr'] / T['n'], T['mism'], T['ref_mism'], flush=True)
  json.dump(T, open(out, 'w'))
  print(json.dumps(T))
```

### A.3 `PREREG_FUSE2` protocol
SHA-256 `19833e50f7552672d0c8829cc7cdf9e678ad28b1eb83dd2b82baabcd9c66fe4b`.

```text
PREREG_FUSE2 protocol (sealed before execution)

Purpose: re-measure E[U_solver(C)] after correcting three audited solver charges found in a
pre-submission review (non-primitive opcodes BT/BTS/MOV rewritten with primitive ops, and an
explicit unpack of the packed g/e2 word for H23X/H28): SLV_H1620 16 -> 20, SLV_LO_HS 10 -> 11,
SLV_LO_MEMO 6 -> 7 (Lemma CM 708,786). The per-context MRG buffer initialisation and tail checks
(10 ops) are now charged in U_CTX_FIXED (5,971 -> 5,981) and do not affect U_solver or W_var.
The search itself is unchanged from PREREG_FUSE.

Walker: walkerf.py = candidate experiments/frontline.py before ledger constants are updated,
SHA-256 3efedde78de1ffbbef6e58944ba31cf903b34205dae7eaefc659cc58915906da.
Reference walker: walkerh.py = shipped frontline.py of submission 7794b71a,
SHA-256 3dc58f550d36e4e9f5166689789e74351306ecdcf4a76ab73229a6727e0c8ed7.
Harness: run_fuse2.py, SHA-256 37475470eef41946b329e9a54255a26a22780e1db375ce113b12a7446a939a2d (identical to the PREREG_FUSE harness
except for the seed prefix).
Every solver call is re-run with ref=True; every 50th context is re-walked by the reference walker
(live, y9_hits, solver_calls, leaves, roots, wvar_units must match).

Arms: A and B, 10,000,000 contexts each; seeds b'PREREG_FUSE2_' + X + struct.pack('<Q', i).

Decision rule (fixed now): SLV_BOUND_NEW = ceil(pooled mean + 6 SE), adopted only if each arm has
mean + 4 SE <= SLV_BOUND_NEW and both mismatch counts are 0. WVAR_BOUND stays 7,830 (PREREG_CML2);
W_var is recorded as a consistency check.
```

### A.4 `PREREG_FUSE2` harness (`run_fuse2.py`)
SHA-256 `37475470eef41946b329e9a54255a26a22780e1db375ce113b12a7446a939a2d`.

```text
# PREREG_FUSE2 measurement harness (participant-side). Usage: run_fuse.py ARM N_CTX OUT.json [WORKERS]
import sys, json, struct, multiprocessing as mp
sys.path.insert(0, '.')
CHUNK = 50000
REF_EVERY = 50
KEYS = ('live', 'y9_hits', 'solver_calls', 'leaves', 'roots', 'wvar_units')
def work(args):
  arm, start, n = args
  import walkerf as fl
  import walkerh as fh
  ref = [0, 0]                      # inherited-solver ops (incl. LAZY per call), solver mismatches
  if not hasattr(fl, '_orig_solver'):          # wrap once per worker process (chunks reuse the module)
    fl._orig_solver = fl.solve_hifirst_q0
  orig = fl._orig_solver
  def wrapped(*a):
    r = orig(*a); q = orig(*a, ref=True)
    ref[0] += q[0]
    if r[1:] != q[1:]: ref[1] += 1
    return r
  fl.solve_hifirst_q0 = wrapped
  S = dict(n=0, sw=0, sw2=0, su=0, su2=0, sr=0, sr2=0, sl=0, sl2=0, maxw=0, maxu=0, calls=0, roots=0, halted=0,
           mism=0, ref_n=0, ref_mism=0, ref_su_old=0, ref_su_new=0)
  for i in range(start, start + n):
    seed = b'PREREG_FUSE2_' + arm.encode() + struct.pack('<Q', i)
    ref[0] = 0
    _, _, o, _ = fl.walk_context(seed, verify_all=False)
    w = o['wvar_units']; u = o['solver_units']; l = o['live']; r = ref[0] + o['solver_calls'] * fl.U_SLV_LAZY_SETUP
    S['n'] += 1; S['sw'] += w; S['sw2'] += w * w; S['su'] += u; S['su2'] += u * u; S['sr'] += r; S['sr2'] += r * r
    S['sl'] += l; S['sl2'] += l * l; S['maxw'] = max(S['maxw'], w); S['maxu'] = max(S['maxu'], u)
    S['calls'] += o['solver_calls']; S['roots'] += o['roots']; S['halted'] += o['halted'] != 0
    if i % REF_EVERY == 0:
      _, _, q, _ = fh.walk_context(seed, verify_all=False)
      S['ref_n'] += 1
      S['ref_su_old'] += q['solver_units']; S['ref_su_new'] += u
      if tuple(o[k] for k in KEYS) != tuple(q[k] for k in KEYS):
        S['ref_mism'] += 1
  S['mism'] = ref[1]
  return S
if __name__ == '__main__':
  arm, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
  jobs = [(arm, s, min(CHUNK, N - s)) for s in range(0, N, CHUNK)]
  T = None
  with mp.Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 24) as pool:
    for k, S in enumerate(pool.imap_unordered(work, jobs)):
      if T is None: T = dict(S)
      else:
        for key in T: T[key] = max(T[key], S[key]) if key in ('maxw', 'maxu') else T[key] + S[key]
      if k % 20 == 0:
        print(k, len(jobs), T['n'], T['sw'] / T['n'], T['su'] / T['n'], T['sr'] / T['n'], T['mism'], T['ref_mism'], flush=True)
  json.dump(T, open(out, 'w'))
  print(json.dumps(T))
```

### A.5 `PREREG_FUSE4` protocol
SHA-256 `22eb989cf526819f6be2ace4021230fe2a141d0094869424326805350f0a606c`.

```text
PREREG_FUSE4 protocol (sealed before execution)

Purpose: re-measure E[U_solver(C)] with the final solver charges after two pre-submission reviews.
Relative to PREREG_FUSE2 (SLV_H23X_PRE 16, SLV_H1620_ROW 9, SLV_LO_HS 11, SLV_LO_MEMO 7): every
amended listing is now fully explicit (CMP before each conditional BR; addresses formed with SHL/ADD;
per-(oi, b16) table bases computed; c2c[0..6] computed; the up-to-4 m16 row tests and the y9[16..19],
y9[20..22] extraction charged; the per-hisol loop control, the empty-list test and the three hi-chunk
loads charged; a 3-op return dispatch per solver call for the MRG2 code copies). Charges:
SLV_H23X_PRE 40, SLV_H1620_ROW 15, SLV_H1620 20, SLV_LO_HS 21, SLV_LO_MEMO 9, SLV_RET 3 (new, per
solver call). Lemma CM 709,213 < CM_MAX 710,000. The search itself is unchanged from PREREG_FUSE2.
PREREG_FUSE2 (pooled 511.773 +/- 0.165) is superseded. PREREG_FUSE3 (intermediate charges) was
aborted before arm A finished when the second review found more uncharged work; its partial
output is not used.

Walker: walkerf.py = candidate experiments/frontline.py before ledger constants are updated,
SHA-256 338afcc915ae6fd80f91a65f0888d31658ad1f5ed8f6dfadc897d744ea2f1bf8.
Reference walker: walkerh.py = shipped frontline.py of submission 7794b71a,
SHA-256 3dc58f550d36e4e9f5166689789e74351306ecdcf4a76ab73229a6727e0c8ed7.
Harness: run_fuse4.py, SHA-256 477ca2e14497b1d2366e93999754298b835aedfc0831dccf2eea9ab2557ba63a (identical to the PREREG_FUSE2 harness
except for the seed prefix).
Every solver call is re-run with ref=True; every 50th context is re-walked by the reference walker
(live, y9_hits, solver_calls, leaves, roots, wvar_units must match).

Arms: A and B, 10,000,000 contexts each; seeds b'PREREG_FUSE4_' + X + struct.pack('<Q', i).

Decision rule (fixed now): SLV_BOUND_NEW = ceil(pooled mean + 6 SE), adopted only if each arm has
mean + 4 SE <= SLV_BOUND_NEW and both mismatch counts are 0. WVAR_BOUND stays 7,830 (PREREG_CML2);
W_var is recorded as a consistency check.
```

### A.6 `PREREG_FUSE4` harness (`run_fuse4.py`)
SHA-256 `477ca2e14497b1d2366e93999754298b835aedfc0831dccf2eea9ab2557ba63a`.

```text
# PREREG_FUSE4 measurement harness (participant-side). Usage: run_fuse.py ARM N_CTX OUT.json [WORKERS]
import sys, json, struct, multiprocessing as mp
sys.path.insert(0, '.')
CHUNK = 50000
REF_EVERY = 50
KEYS = ('live', 'y9_hits', 'solver_calls', 'leaves', 'roots', 'wvar_units')
def work(args):
  arm, start, n = args
  import walkerf as fl
  import walkerh as fh
  ref = [0, 0]                      # inherited-solver ops (incl. LAZY per call), solver mismatches
  if not hasattr(fl, '_orig_solver'):          # wrap once per worker process (chunks reuse the module)
    fl._orig_solver = fl.solve_hifirst_q0
  orig = fl._orig_solver
  def wrapped(*a):
    r = orig(*a); q = orig(*a, ref=True)
    ref[0] += q[0]
    if r[1:] != q[1:]: ref[1] += 1
    return r
  fl.solve_hifirst_q0 = wrapped
  S = dict(n=0, sw=0, sw2=0, su=0, su2=0, sr=0, sr2=0, sl=0, sl2=0, maxw=0, maxu=0, calls=0, roots=0, halted=0,
           mism=0, ref_n=0, ref_mism=0, ref_su_old=0, ref_su_new=0)
  for i in range(start, start + n):
    seed = b'PREREG_FUSE4_' + arm.encode() + struct.pack('<Q', i)
    ref[0] = 0
    _, _, o, _ = fl.walk_context(seed, verify_all=False)
    w = o['wvar_units']; u = o['solver_units']; l = o['live']; r = ref[0] + o['solver_calls'] * fl.U_SLV_LAZY_SETUP
    S['n'] += 1; S['sw'] += w; S['sw2'] += w * w; S['su'] += u; S['su2'] += u * u; S['sr'] += r; S['sr2'] += r * r
    S['sl'] += l; S['sl2'] += l * l; S['maxw'] = max(S['maxw'], w); S['maxu'] = max(S['maxu'], u)
    S['calls'] += o['solver_calls']; S['roots'] += o['roots']; S['halted'] += o['halted'] != 0
    if i % REF_EVERY == 0:
      _, _, q, _ = fh.walk_context(seed, verify_all=False)
      S['ref_n'] += 1
      S['ref_su_old'] += q['solver_units']; S['ref_su_new'] += u
      if tuple(o[k] for k in KEYS) != tuple(q[k] for k in KEYS):
        S['ref_mism'] += 1
  S['mism'] = ref[1]
  return S
if __name__ == '__main__':
  arm, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
  jobs = [(arm, s, min(CHUNK, N - s)) for s in range(0, N, CHUNK)]
  T = None
  with mp.Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 24) as pool:
    for k, S in enumerate(pool.imap_unordered(work, jobs)):
      if T is None: T = dict(S)
      else:
        for key in T: T[key] = max(T[key], S[key]) if key in ('maxw', 'maxu') else T[key] + S[key]
      if k % 20 == 0:
        print(k, len(jobs), T['n'], T['sw'] / T['n'], T['su'] / T['n'], T['sr'] / T['n'], T['mism'], T['ref_mism'], flush=True)
  json.dump(T, open(out, 'w'))
  print(json.dumps(T))
```

### A.7 `PREREG_OCC` protocol
SHA-256 `85071f2f847c6e209cf64fa9d76230c665e11a82778f1c219825faeb9daf6bfc`.

```text
PREREG_OCC protocol (sealed before execution)

Purpose: measure E[W_var(C)] for the outer walk after two exact accounting changes (proof.md Section 4.6):
(1) C0_EVAL_7 drops its group-level CMP/BR (27 -> 25 ops) and MRG_A (11 ops) runs on all 128 groups,
    so MRG_A moves from W_var into U_CTX_FIXED (5,981 -> 7,133);
(2) Y9_OCC becomes one OR of the buffer's empty-slot mask into the Y9 error word (3 -> 1 ops).
Neither change alters the set of Y9 hits, M_BACK survivors, solver calls, leaves or roots.
The solver is unchanged; SLV_BOUND stays 572 (PREREG_FUSE4) and U_solver is recorded as a check.

Walker: walkerf.py = candidate experiments/frontline.py before ledger constants are updated,
SHA-256 3ded505899879c9d5355066ff71e4fba94102e9f5b3d1c91b20b0acfd89012b4.
Reference walker: walkerh.py = shipped frontline.py of submission b69d5357,
SHA-256 d17323ad2e03069dbfb631d28ac4cb8928d65e999e2f82b819fcb90bd34af665.
Harness: run_occ.py, SHA-256 cc4ef2fbd28082d462f4bafba9dc9fdf511c3a18c9b67e1317de5f42264fbdd3.
walk_context(seed, verify_all=False). Every 50th context is re-walked by the reference walker and
by the candidate walker with verify_all=True: (live, y9_calls, y9_hits, y9_hi, mback, solver_calls,
leaves, roots, solver_units) must match across all three; old W_var - new W_var - 2*y9_calls must be
11*G with 0 <= G <= 128; the verify_all W_var must equal the plain W_var; verify_all mismatches and
skipped_pass must be 0.

Arms: A and B, 10,000,000 contexts each; seeds b'PREREG_OCC_' + X + struct.pack('<Q', i).

Decision rule (fixed now): WVAR_BOUND_NEW = ceil(pooled mean + 6 SE), adopted only if each arm has
mean + 4 SE <= WVAR_BOUND_NEW, all mismatch/identity counters are 0, no halts, and
max W_var <= W_CTX_CAP = 130,000. If the rule fails, the change is not submitted with this bound.
```

### A.8 `PREREG_OCC` harness (`run_occ.py`)
SHA-256 `cc4ef2fbd28082d462f4bafba9dc9fdf511c3a18c9b67e1317de5f42264fbdd3`.

```text
# PREREG_OCC measurement harness (participant-side). Usage: run_occ.py ARM N_CTX OUT.json [WORKERS]
import sys, json, struct, multiprocessing as mp
sys.path.insert(0, '.')
CHUNK = 50000
REF_EVERY = 50
KEYS = ('live', 'y9_calls', 'y9_hits', 'y9_hi', 'mback', 'solver_calls', 'leaves', 'roots', 'solver_units')
def work(args):
  arm, start, n = args
  import walkerf as fl
  import walkerh as fh
  S = dict(n=0, sw=0, sw2=0, su=0, su2=0, sl=0, sl2=0, sy=0, maxw=0, maxu=0, calls=0, roots=0, halted=0,
           ref_n=0, ref_mism=0, ref_ident_bad=0, ref_dw=0, ver_mism=0, ver_checks=0)
  for i in range(start, start + n):
    seed = b'PREREG_OCC_' + arm.encode() + struct.pack('<Q', i)
    _, _, o, _ = fl.walk_context(seed, verify_all=False)
    w = o['wvar_units']; u = o['solver_units']; l = o['live']
    S['n'] += 1; S['sw'] += w; S['sw2'] += w * w; S['su'] += u; S['su2'] += u * u
    S['sl'] += l; S['sl2'] += l * l; S['sy'] += o['y9_calls']
    S['maxw'] = max(S['maxw'], w); S['maxu'] = max(S['maxu'], u)
    S['calls'] += o['solver_calls']; S['roots'] += o['roots']; S['halted'] += o['halted'] != 0
    if i % REF_EVERY == 0:
      _, _, q, _ = fh.walk_context(seed, verify_all=False)
      _, _, v, _ = fl.walk_context(seed, verify_all=True)
      S['ref_n'] += 1
      if tuple(o[k] for k in KEYS) != tuple(q[k] for k in KEYS) or tuple(o[k] for k in KEYS) != tuple(v[k] for k in KEYS):
        S['ref_mism'] += 1
      # identity: old W_var - new W_var = 11 * (groups with a passing lane) + 2 * (Y9_7LANE calls)
      d = q['wvar_units'] - w - 2 * o['y9_calls']
      if d % 11 != 0 or not (0 <= d // 11 <= 128) or v['wvar_units'] != w:
        S['ref_ident_bad'] += 1
      S['ref_dw'] += q['wvar_units'] - w
      S['ver_mism'] += v['mismatches'] + v['skipped_pass']; S['ver_checks'] += v['checks']
  return S
if __name__ == '__main__':
  arm, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
  jobs = [(arm, s, min(CHUNK, N - s)) for s in range(0, N, CHUNK)]
  T = None
  with mp.Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 24) as pool:
    for k, S in enumerate(pool.imap_unordered(work, jobs)):
      if T is None: T = dict(S)
      else:
        for key in T: T[key] = max(T[key], S[key]) if key in ('maxw', 'maxu') else T[key] + S[key]
      if k % 20 == 0:
        print(k, len(jobs), T['n'], T['sw'] / T['n'], T['su'] / T['n'], T['ref_mism'], T['ref_ident_bad'], T['ver_mism'], flush=True)
  json.dump(T, open(out, 'w'))
  print(json.dumps(T))
```

### A.9 `PREREG_LZR` protocol
SHA-256 `0e01a138e8185145a35846d82967dcbd0eefd5a1fd93d14964789fa9a2f343ae`.

```text
PREREG_LZR protocol (sealed before execution)

Purpose: measure E[W_var(C)] after one exact accounting change (proof.md Section 4.7): the merger
residual R = L ^ F is computed lazily. MRG_A branches with CMP L, F (R = 0 iff L == F) and drops its
XOR R (11 -> 10 ops, charged in U_CTX_FIXED: 7,133 -> 7,005); MRG_B computes R itself and branches with
CMP R, G (9 ops, unchanged); the flush computes R2 = R ^ G before the buffer reset (MRG_RESET 3 -> 4).
The walk, the hits, the solver calls, leaves, roots and the solver are unchanged; SLV_BOUND stays 572.

Walker: walkerf.py = candidate experiments/frontline.py before ledger constants are updated,
SHA-256 1a995c09d0424d7e76e7051f3ff88c3ad67a3bbb388fac40849a249b96f6f7da.
Reference walker: walkerh.py = shipped frontline.py of submission fc71154c,
SHA-256 e2509c7765dced87842dd00786a9c487b67c4d11691ee835d8463d2fa62eb108.
Harness: run_lzr.py, SHA-256 73a950e339c43305bcb984637c151db0c51920b754fb77acf1471fd53c86395f.
walk_context(seed, verify_all=False). Every 50th context is re-walked by the reference walker and
by the candidate walker with verify_all=True: (live, y9_calls, y9_hits, y9_hi, mback, solver_calls,
leaves, roots, solver_units) must match across all three; new W_var - old W_var (the number of
non-tail flushes) must lie in [y9_calls - 2, y9_calls]; the verify_all W_var must equal the plain
W_var; verify_all mismatches and skipped_pass must be 0.

Arms: A and B, 10,000,000 contexts each; seeds b'PREREG_LZR_' + X + struct.pack('<Q', i).

Decision rule (fixed now): WVAR_BOUND_NEW = ceil(pooled mean + 6 SE), adopted only if each arm has
mean + 4 SE <= WVAR_BOUND_NEW, all mismatch/identity counters are 0, no halts, and
max W_var <= W_CTX_CAP = 130,000. If the rule fails, the change is not submitted with this bound.
```

### A.10 `PREREG_LZR` harness (`run_lzr.py`)
SHA-256 `73a950e339c43305bcb984637c151db0c51920b754fb77acf1471fd53c86395f`.

```text
# PREREG_LZR measurement harness (participant-side). Usage: run_lzr.py ARM N_CTX OUT.json [WORKERS]
import sys, json, struct, multiprocessing as mp
sys.path.insert(0, '.')
CHUNK = 50000
REF_EVERY = 50
KEYS = ('live', 'y9_calls', 'y9_hits', 'y9_hi', 'mback', 'solver_calls', 'leaves', 'roots', 'solver_units')
def work(args):
  arm, start, n = args
  import walkerf as fl
  import walkerh as fh
  S = dict(n=0, sw=0, sw2=0, su=0, su2=0, sl=0, sl2=0, sy=0, maxw=0, maxu=0, calls=0, roots=0, halted=0,
           ref_n=0, ref_mism=0, ref_ident_bad=0, ref_dw=0, ver_mism=0, ver_checks=0)
  for i in range(start, start + n):
    seed = b'PREREG_LZR_' + arm.encode() + struct.pack('<Q', i)
    _, _, o, _ = fl.walk_context(seed, verify_all=False)
    w = o['wvar_units']; u = o['solver_units']; l = o['live']
    S['n'] += 1; S['sw'] += w; S['sw2'] += w * w; S['su'] += u; S['su2'] += u * u
    S['sl'] += l; S['sl2'] += l * l; S['sy'] += o['y9_calls']
    S['maxw'] = max(S['maxw'], w); S['maxu'] = max(S['maxu'], u)
    S['calls'] += o['solver_calls']; S['roots'] += o['roots']; S['halted'] += o['halted'] != 0
    if i % REF_EVERY == 0:
      _, _, q, _ = fh.walk_context(seed, verify_all=False)
      _, _, v, _ = fl.walk_context(seed, verify_all=True)
      S['ref_n'] += 1
      if tuple(o[k] for k in KEYS) != tuple(q[k] for k in KEYS) or tuple(o[k] for k in KEYS) != tuple(v[k] for k in KEYS):
        S['ref_mism'] += 1
      # identity: new W_var - old W_var = non-tail flushes, in [y9_calls - 2, y9_calls]
      d = w - q['wvar_units']
      if not (o['y9_calls'] - 2 <= d <= o['y9_calls']) or v['wvar_units'] != w:
        S['ref_ident_bad'] += 1
      S['ref_dw'] += w - q['wvar_units']
      S['ver_mism'] += v['mismatches'] + v['skipped_pass']; S['ver_checks'] += v['checks']
  return S
if __name__ == '__main__':
  arm, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
  jobs = [(arm, s, min(CHUNK, N - s)) for s in range(0, N, CHUNK)]
  T = None
  with mp.Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 24) as pool:
    for k, S in enumerate(pool.imap_unordered(work, jobs)):
      if T is None: T = dict(S)
      else:
        for key in T: T[key] = max(T[key], S[key]) if key in ('maxw', 'maxu') else T[key] + S[key]
      if k % 20 == 0:
        print(k, len(jobs), T['n'], T['sw'] / T['n'], T['su'] / T['n'], T['ref_mism'], T['ref_ident_bad'], T['ver_mism'], flush=True)
  json.dump(T, open(out, 'w'))
  print(json.dumps(T))
```
