# Ordinary Two-Block Collision Attack on 38-Round SHA-256 (`sha256-r38-prefix-v1`) at `time_log2 = 55.09483` and `memory_log2_bytes = 19.9958` (`1,045,504 B`) — `v5` Exact Ledger Tightening Over `ad45a2a7` (`-0.04449` Bits; `-0.33784` Bits Over `120e0d8b`)

## 1. Executive Summary, Exact Target, and Attribution

- **Target Profile:** `sha256-r38-prefix-v1` (ordinary two-block collision on FIPS 180-4 SHA-256 reduced to compression steps `0..37` on every 512-bit block, standard fixed `FIPS_IV` once, 32-bit modular Davies-Meyer feed-forward, standard 3rd-block FIPS 180-4 padding, all 8 digest words). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` (`M_1 != M_1'`) with identical padded `38`-round digests.
- **Lane & State:** `exploratory`, `submission_state = "ready"`.
- **Headline Resource Vector (`collision-frontier-v5`, `C(38) = 2728` primitive 256-bit word RAM ops/compression, `0 mul`, `0 popcnt/ctz` instruction):**
  - **`time_log2` = `55.09483`** target compressions (`T_online = 2^55.03515`, `T_pre = 2^50.4697166`, `T_total = T_online + T_pre = 2^55.09482927`).
  - **`memory_log2_bytes` = `19.9958`** (all-phases sequential peak architectural RAM = **`1,045,504 B`** (`0.9971 MiB`), raw `log2 = 19.995767`, `0 B` slack against the declared peak, `17` declared 32-byte-aligned checked regions (`16` disjoint regions plus the `16,384 B` Stage-2 hash-table window `stage2_cube_scratch` `[983040, 999424)`, which overlaps only the Stage-3-only regions `blk0_bs_scratch` (last `9,216 B`) and `c16_bs_scratch` and is dead before Stage 3 starts, Section 4.2a); no overlay among simultaneously live regions across Stages 0, 1, 2, and 3; Stage 0 core SAT/DFS executes inside `<= 524,288 B` static RAM).
  - **`preprocessing_log2` = `50.4697166`** (`A_core = 2^50.45746` + `A_dev = 2^43.0` + `A_table = 2^42.0` `= 2^50.4697166`, the logarithm of the sum `1.559188274e15` rounded up at `7` digits).
  - **`success_probability` = `0.39`** (`P_succ >= 1 - exp(-0.4966812 * 0.9952 * 0.9999985) - 2 x 10^-50 = 0.39000004 >= 0.39`).
  - **`nonuniform_advice_log2_bytes` = `9.13`** (`560 B <= 2^9.13 B`; every secondary constant is verified in Trial 6 as deterministically derived from these `560 B`, `core_derivation_ok = 1`).
  - **Scalar Projection (`hashsmash-scalar-tm-v1`):** **`55.09483`** (`memory_log2_bytes = 19.9958 < 20`, so no memory term; the base `4ea98b72` had `20.0169` and projected `55.64081`). **Governing sections and credit (this filing):** credited derivative of `c232c8a3-3ba5-4f8e-8b8e-af8de901314d` (carni-ships) and of our filings `8c9086d1-6e4b-4e49-8e3a-20c50028e059` (D10), `5a364b09` (D9), `536073ff` (D8b), `1f3a1e53` (D7), `e2d318e0` (D6), `52751ae4` (D5), `fc10f29c` (D4), `d9c3c6ae` (D3), `c2c1ded1` (D2) and `3add6727` (D1), `ad45a2a7-3284-47b0-8e68-e7fbdb04a29a` (yudduy), `f26e6d28-5d92-4ce7-93e6-69d4340115ab` (0xplemonade) and `120e0d8b-bfc0-4093-9384-e8814276f027`. Sections `61`, `62` and `63` govern (the hot-path charge of this filing is `hot_np = 28.30`, Section 62 item 7, and the handoff lane extraction costs `32` ops per hit, Section 62 item 8, and the verify charge is `0.0032`, Section 62 item 9, and the batch bound of the interleaved `cs_cube_bs` step of `c232c8a3` is `54,000` ops per `256` cold hits, Section 62 item 10 and Section 63; `62` replaces five rounded terms of `61.4` by their exact values and restates the work slack and the yield slack of Section 6 at the stated bound `10^-50`: `ops/sol` `49.52368140 -> 48.005798143281`, `T_pre` `2^50.48 -> 2^50.4697166`, `mu_req` `0.49683 -> 0.4966812`, `time_log2` `55.13932 -> 55.09483`); Sections `2`-`60` are the retained donor record whose quoted `10.63361482`, `0.95613858`, `149.42`, `10.680855`, `61.15060840`, `28.44`, `0.015` and earlier `time_log2` values are the donors' own and are superseded by `61`, `62` and `63`.
- **Attribution & Lineage:** Builds on Omer Goldzweig's published Table 5 differential core (`ePrint 2026/2913`, `96a11858`), Junhong Huang's Block-1 re-solving (`ePrint 2026/2991`), and our prior exploratory `WordRAM256` / `ClusterKey24` lineage (`db83e3c5`, `5546ced4`). This filing is a credited derivative of the accepted D40X8 (`02f00826-84f2-4378-8653-c9676b8eeb75`, `time_log2 = 55.43815`); the lineage below it (D40N `8e26ac29-6f6f-4e2f-a994-45584dd5e213`, D40M, D40K, D40I, D40H, D40F, D40D, D40C, D40A, D29Q, D29P, `4ea98b72-ee98-4007-8498-6848f5e99185`, `979a08f1-dd09-4f24-ad1b-4b1c147e2592`, `9d8279a9-5ba5-493e-954b-dfac8e76a4d1`, `4212eef4-ffd9-4fb1-abd5-ed012b67165f`, `2f06eba5-9852-4b58-a564-14d034b3b4b9`, `1d872830-62de-457a-8972-f01784f7b2f8`, `f4aaa9a3-8ac2-405d-92d8-b78db3353c30`) is listed in `dependencies.json` (limited to `20` entries) and described in the entries below, with `RF1-256K` aligned 26-bit key layout and strict pointwise batch cuts applied (Section 23). The track's `baseline_improved` field names `sha256-r38-nominal-v2` (a nominal-reference-only placeholder at `2^128`, not a qualified baseline or proved implementation score); all resource claims below are evaluated directly on their own merits.
- **Change of this filing (`v4 opt_A`, credited derivative of `120e0d8b` / `D40X10` `55.43267`, governed by Section 60 and Appendix S below):** Keeps `120e0d8b`'s exact `1,045,504 B` 17-region RAM layout (`memory_log2_bytes = 19.9958`), `G = 14,336` cubes / `SUM_Q18 = 2,427.4970`, `RF1-256K` (`10.63361482`), `cs_cube_exact` (`238/373 -> 10.680855`), `Step-18` (`149.42 -> 0.95613858`), `ring` (`0.375`), `verify` (`0.015`), `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `H5 f = 2.0` (`mu_req = 0.4966812`, Section 62 item 6), and (apart from `T_pre`, charged at `2^50.4697166` in this filing, Section 62) 100% unchanged, and replaces **only** the deterministic `WordRAM256` `hot_np` kernel (`38.49 -> 28.44` ops/sol from a fresh precommitted `96,000`-block held-out run, `0/200` mism, `0` `c4_diff`; `ops_per_sol`: `61.15060840 -> 51.10060840`, `time_log2`: **`55.43267 -> 55.18278`**, **`-0.24989` bits**). Also explicitly credits **Dariia Porechna (`@dariolina`, `ef0e26f8-c821-488c-9326-8eaf0b223028` and `96a11858-ca43-4d5c-9eaf-fc7db9b38141`)**, **`mitchuski` (`d438593d`, `4ea98b72`)**, **Omer Goldzweig (`ePrint 2026/2913`)**, **Junhong Huang (`ePrint 2026/2991`)**, and **CyberAxe (`@Jbenisek`, `120e0d8b` / `PR #2007`)**. Sections 2–59 and Appendices A–C below are retained verbatim as the `120e0d8b` historical donor record; **Section 60 and Appendix S govern this filing.**
- **Change of the base filing (D40N, credited derivative of the filed D40M `98b12e9d-dcdd-4ec5-87d9-f4ee9a68f82b`, itself the derivative of the filed D40K `cf82d791-6624-4e5e-aa68-e15e56155e80`; the intermediate D40J is not a credited base).** D40M (`time_log2 = 55.59501`, scalar `55.59501`, `68.841512` ops/sol, hot-path charge `hot_np = 45.02`) with **one change and no other**: the pending bits of the leaf placement (the entries `(pp, pl)` of `vh`, `pp` in `13..17`) are placed from a word pre-shifted once per group of `16` lanes, `g = L(R(pl, bl), pp)` (`2` operations per group and entry, `1` when `bl = 0`), and then `p18 = O(p18, B(R(g, b4), 1 << pp))` (`3` operations per solution), instead of `ln = A(bl, b4)` and `R`, `AND`, `L`, `OR` for every solution (`5` operations per solution and entry). Result: `ops_per_sol` `68.841512 -> 68.401512`, `time_log2` `55.59501 -> 55.58603` (`-0.00898` bit) (details in the section of that change).
- **Change of the base filing (D40M, credited derivative of the filed D40K `cf82d791-6624-4e5e-aa68-e15e56155e80`, itself the derivative of the filed D40I `826be909-9cb1-4769-9454-8ee7780ae8d4`; the intermediate D40J is not a credited base).** D40K (`time_log2 = 55.60697`, scalar `55.60697`, `69.431512` ops/sol, hot-path charge `hot_np = 45.61`) with **one change and no other**: the bit-splats of the per-iteration data word `ef` for `k = 17..29` (`X6(ef, k)`: a shift, an AND and a negation, `3` operations each) are computed ONCE per iteration, next to the hoisted tuple `s13` that already holds the splats of `ef` for `k = 13..16` and three record-word splats at `k = 13`, instead of once per call of the steps `k = 17..29` (a call happens for every pair, every `bo` entry and every depth-first node). Result: `ops_per_sol` `69.431512 -> 68.841512`, `time_log2` `55.60697 -> 55.59501` (`-0.01196` bit) (details in the section of that change).
- **Change of the base filing (D40K, credited derivative of the filed D40J `9aeca5b3-d6fa-4013-8219-b60439efdbce`, itself the derivative of the filed D40I `826be909-9cb1-4769-9454-8ee7780ae8d4`).** D40J (`time_log2 = 55.61301`, scalar `55.61301`, `69.731512` ops/sol, hot-path charge `hot_np = 45.91`) with **one change and no other**: the `7` steps `k = 0..6` of one iteration of the bit-sliced solver no longer re-charge a constant row word that an earlier step of the SAME iteration already loaded. Result: `ops_per_sol` `69.731512 -> 69.431512`, `time_log2` `55.61301 -> 55.60697` (`-0.00604` bit) (details in the section of that change).
- **Change of the base filing (D40J, credited derivative of the filed D40I `826be909-9cb1-4769-9454-8ee7780ae8d4`, itself the derivative of the filed D40H `63ec487a-9ed9-4b44-8a93-62bd9c758a6c`).** D40I (`time_log2 = 55.61314`, scalar `55.61314`, `69.737911` ops/sol; Step-18 kernel `119 / 162` operations, charge `194.0 -> 188.0` by the three per-record words) with **one change and no other**: the per-record word `Cv0` of the Step-18 kernel also absorbs the record word `e4c`, `Cv0' = e4c + Cv0 mod 2^256` (built at table build time in the same pad word, no new pad word), so the kernel reads `q1c`, `aq` and `Cv0'`, `K1`, `Ca2` and no longer adds `e4c`; it returns the identical boolean (`0` mismatches against the scalar reference and against the D40I kernel on all `128` records x `3` seeds x `200` draws, Section 37) at `118` / `161` operations (reject / worst case) instead of `119` / `162`, so the Step-18 charge is `161 + 26 = 187.0` and the Step-18 term `0.006399 x 187.0 = 1.196613` instead of `1.203012`; `ops_per_sol` `69.737911 -> 69.731512`, `time_log2` `55.61314 -> 55.61301` (`-0.00013` bit). Result: `ops_per_sol` `69.737911 -> 69.731512`, `time_log2` `55.61314 -> 55.61301` (`-0.00013` bit) (details in the section of that change).
- **Change of the base filing (D40I, credited derivative of the filed D40H `63ec487a-9ed9-4b44-8a93-62bd9c758a6c`, itself the derivative of the filed D40F `e472a878-481c-481c-8ba4-9355b6bbee39`).** D40H (`time_log2 = 55.61391`, scalar `55.61391`, `69.776305` ops/sol; hot-path charge `hot_np = 45.91`, one direct measurement on seeds precommitted from the frozen D40F program) with **one change and no other**: the Step-18 early-abort kernel reads three per-record derived words (`Cv0`, `K1`, `Ca2`, built at table-build time next to the record words and held in the unused pad of the `16`-word record) instead of recomputing the mask-merge terms; the kernel returns the identical boolean (`0` mismatches against the scalar reference on `25,600` draws of record `0` and on all `128` records, and identical to the D40H kernel on the same draws, Section 36), at `119` / `162` operations (reject / worst case) instead of `125` / `168`, so the Step-18 charge is `162 + 26 = 188.0` instead of `194.0` and the Step-18 term `0.006399 x 188.0 = 1.203012` instead of `1.241406`; `ops_per_sol` `69.776305 -> 69.737911`, `time_log2` `55.61391 -> 55.61314` (`-0.00077` bit). Result: `ops_per_sol` `69.776305 -> 69.737911`, `time_log2` `55.61391 -> 55.61314` (`-0.00077` bit) (details in the section of that change).
- **Change of the base filing (D40H, credited derivative of the filed D40F `e472a878-481c-481c-8ba4-9355b6bbee39`, itself the derivative of the filed D40D `e56c644d-1ba0-41ce-87b7-58fd01109267`).** Result: `ops_per_sol` `69.933101` -> `69.776305`, `time_log2` `55.61706` -> `55.61391` (the change is described in the proof section of that filing, Sections 31 to 35).
- **Change of the base filing (D40F, credited derivative of the filed D40D `e56c644d-1ba0-41ce-87b7-58fd01109267`, itself the derivative of the filed D40C `7618d7a3-be92-4a75-9da8-be4c8a8cbe91`).** Result: `ops_per_sol` `67.674672` -> `69.933101`, `time_log2` `55.57107` -> `55.61706` (the change is described in the proof section of that filing, Sections 31 to 35).
- **Change of the base filing (D40D, credited derivative of the filed D40C `7618d7a3-be92-4a75-9da8-be4c8a8cbe91`, itself the derivative of the filed D40A `e1df9757-8885-4443-917d-02450c79db78`, D29Q `09930c5b-18c6-4e55-81c9-f43b7e11d776` and the ladder below).** Result: `ops_per_sol` `69.704846` -> `67.674672`, `time_log2` `55.61248` -> `55.57107` (the change is described in the proof section of that filing, Sections 31 to 35).
- **Change of the base filing (D40C, credited derivative of the filed D40A `e1df9757-8885-4443-917d-02450c79db78`, which is itself the derivative of the filed D29Q `09930c5b-18c6-4e55-81c9-f43b7e11d776`, D29P `90af4e54-b1f5-4e6b-9635-3a56ba5e8b63`, D29N2 `c9941760` and `4ea98b72-ee98-4007-8498-6848f5e99185`).** Result: `ops_per_sol` `70.776305` -> `69.704846`, `time_log2` `55.63386` -> `55.61248` (the change is described in the proof section of that filing, Sections 31 to 35).
- **Change of the base filing (D40A, credited derivative of the filed D29Q `09930c5b-18c6-4e55-81c9-f43b7e11d776`, itself the derivative of D29P `90af4e54-b1f5-4e6b-9635-3a56ba5e8b63`, D29N2 `c9941760` and `4ea98b72-ee98-4007-8498-6848f5e99185`).** Result: `ops_per_sol` `71.025866` -> `70.776305`, `time_log2` `55.63880` -> `55.63386` (the change is described in the proof section of that filing, Sections 31 to 35).
- **Base filing text (credited derivative of `979a08f1`).** This entry is `979a08f1-dd09-4f24-ad1b-4b1c147e2592` (Jbenisek, `time_log2 = 55.62968`) with **one change and no other**: the hot-path charge `hot_np` is set from a direct measurement of the shipped kernel on fresh 38-round blocks, per capped solution (Section 28, Appendix C), instead of the derived `47.200` of Section 27. It adds no new cryptanalysis and no new kernel; the program, the tables, the tail audit, the call rates and every ledger parameter other than `hot_np` are `979a08f1`'s. The kernel chain of Sections 9-27 is the work of `519f2705` (0xplemonade, the root engine and the one-draw tail audit of Appendix B), `de93cc55` (RiskyAgent, the live-rate call-bound alignment of Section 20) and Jbenisek (every folding step up to Section 27); Omer Goldzweig's Table 5 core (`ePrint 2026/2913`) and Junhong Huang's Block-1 re-solving (`ePrint 2026/2991`) are the differential and re-solving sources. Section 28 states the single change and what moves; the measurement is the only own content.

Four synergistic, literally verified components drive this attack inside `<= 0.9971 MiB` RAM with **zero row-25/row-26 factorization assumption**:
1. **`A15Cube14` 4-Bit `{10,11,20,31}` Hypercube Packing + `GF2Key23` (`bit 0 ^ bit 19` XOR Fold):** Groups up to `14` valid corners of each 4-bit `{10,11,20,31}` `A_15`-hypercube under one `10 B` descriptor and projects `c_16` via a 1-XOR-gate 23-bit `GF(2)` linear map (`GF2Key23`), achieving **`91.46x` live-entry collapse** (`K_live = 21,916,421` live entries and `K_all = 27,368,244` exact `dA_17 == 0` entries covered by `N_cl = 239,616` pure `uint16_t` records across `G = 14,336` cubes / `151,204` valid pairs, conservative `SUM_Q18 = 2,427.4970` = the lowest of the three `99.9%` Cochran LCBs).
2. **`RF1-256K` 6-Op-Miss Aligned 26-Bit Rank-Indexed Table (Exact 256-Slab Bounded-RAM Build):** Bijectively packs `k23` into aligned 26-bit `[rem(2)@0..1 | 0(3)@2..4 | widx(13)@5..17 | bidx(8)@18..25]` over `256 KiB` bitset (fill `11.426%`), `32 KiB` `u32` `rf_rank_u32`, and `468 KiB` `239,616 x uint16_t` (`6` ops miss, `46` hit-fail, `48` hit-ok -> `10.63361482` ops/sol at `p_bit = 0.114382`: every bitset hit costs `46 + 2 P(ok|hit)` with `P(ok|hit) <= 0.25056`, charged `46.51`, Section 55), constructed strictly inside the declared `1,045,504 B` layout via a deterministic 256-slab streaming builder (Section 3.3 & Section 23).
3. **100%-Static-Code Zero-JIT Bit-Sliced `WordRAM256` Engine + `cs_cube_exact` + Self-Contained Step-18 Early-Abort:** 256-wide bit-sliced `38`-round Block-0 (`L_cnt = 1`, `256` independent uniform 256-bit first blocks via `256` `rand256` calls, `1.4542` ops/sol) + merged-`eff_c` 4x-`W8`-shared Huang + strict-64-reg `C_16` (`+392` explicit ld/st/batch, `31.471` ops/sol in Trial 0; measured directly on `1,728,000` fresh 38-round blocks per capped solution (Appendix C, Section 28): mean `46.5200`, `99.9%` UCB `46.6728`, charged `38.49` (Section 28's `46.910` replaced step by step by the re-measurements of Sections 35 to 53, the last a held-out measurement of the final program, `38.49`) + `0.375` `p18_buf[64]` ring = **`38.865`** ops/sol) + unrolled `cs_cube_exact` (`238`/`373` ops -> `10.680855` ops/sol) + self-contained Step-18 early-abort & `m7` hit extraction (`118` reject / `161` Maj_18 pass, `+ 26` on every hit: executed mix charged `149.42`, worst case `187` -> `0.95613858` ops/sol, Section 59) + full verify (`0.015` ops/sol) = **`61.15060840` ops/sol** (with the `0.00` W3 row).
4. **Exact `(Q[1..7]) <-> (W[6..0])` Measure-Preserving Bijection & Unfactored Real-Schedule 4-Stage SMC (Zero `H7` Row-25/26 Factorization Assumed):** Proves that conditioned on any Step-18-surviving tuple, `(Q[4], Q[3], Q[2], Q[1])` maps 1-to-1 bijectively onto `(W[3], W[4], W[5], W[6])`, enabling direct unfactored 4-stage real-schedule SMC through actual `W[18..26]` and Steps `18..37` from an **exact unbiased `q_18(e)`-weighted Step-18 survivor pool** (1-draw rejection sampling, zero cap bias). Across `64,823,499` depth-22 survivors (`64` contiguous seeds `0..63`, Appendix B), we directly observe **`7,414` bit-for-bit verified full `38`-round collisions (`full_bad = 0`)**, giving direct unfactored `q_tail_real = 2.79787e-11` with **`99%` Student-t LCB = `2.68622e-11`, declared at that bound** (eliminating any untested row-25/26 independence assumption or pool-weighting approximation).

---

## 2. Exact `560 B` Table 5 Core Advice, Deterministic Derivation of All Constants, and Preprocessing Ledger (`H6`)

### 2.1 Complete Byte-Level Nonuniform Advice Inventory (`560 B <= 2^9.13 B`)
Every constant below is carried explicitly inside `experiments/v3_rf1_r38.py` and verified in Trial 0 and Trial 6 (`core_derivation_ok = 1`). No other target-specific data is supplied as nonuniform advice:
- `CORE_A[3..13]` (`11 x 4 = 44 B`): `(0x3baa4a73, 0xef43ece6, 0xac72c958, 0xb1b7ffd2, 0x3d429e3b, 0x93dbdd23, 0x88f2acf8, 0x959ea855, 0x9871db5e, 0x6a30e20f, 0xdad82f20)`
- `CORE_AP[7..13]` (`7 x 4 = 28 B`; `A'[3..6] = A[3..6]`): `(0x6f20a07b, 0xe33142fb, 0x2aa7318e, 0xd935a3b4, 0x9991eb9f, 0x63b1f047, 0xd2793d21)`
- `CORE_E[7..13]` (`7 x 4 = 28 B`): `(0x3e71c24f, 0x90bb4940, 0x20f2af44, 0x1e38fd64, 0xe66f7c72, 0xa994479e, 0xc21a9d0d)`
- `CORE_EP[7..13]` (`7 x 4 = 28 B`): `(0x704fc48f, 0xcaaf89e0, 0xc9cf7133, 0x85ade09b, 0x2017f638, 0xaff6c796, 0x86580f08)`
- Modular message differences (`4 x 4 = 16 B`): `dW_7 = 0x31de0240`, `dW_8 = -4`, `dW_10 = 0x00028000`, `dW_15 = +4` (inducing `dW_23 = +0x07ff0000 = -A_DIFF`, `dW_24 = -4`, `dW[25..37] = 0`, `dState[24..37] = 0`).
- Dominant Step-14/16/17 differentials + cube coordinate spec (`5 x 4 = 20 B`): `DE14 = 0xfffdf000`, `DE16_DOM = 0xffdffe24`, `DE17_DOM = 0xf77ffe00`, `A_DIFF = 0xf8010000`, `CBITS = (10, 11, 20, 31)` + `GF2Key23` bit-mask spec (`4 B`).
- `32`-variant `(E_6, A_2, W_10)` base (`3 x 4 = 12 B`, or expanded `32 x 12 = 384 B` matching Goldzweig's `560 B` accounting): `(0x19ccdf02, 0xc2745b13, 0x8e7ed88f)` + `W_8` (`16 B`), `W[11..13]` (`12 B`), `V_7/F_7` (`16 B`), and deterministic Pass-1 `xorshift64` seed `0x517CC1B727220A95` (`8 B`). **Total explicit inventory: `<= 560 B` (`2^9.1293 B <= 2^9.13 B`).**

### 2.2 Proof That Every Secondary Constant Is Deterministically Derived From the Core (`core_derivation_ok = 1`)
Verified live in `experiments/v3_rf1_r38.py` Trial 6 (`_derive_core_constants_ok()`):
1. **`W[11..13]`:** Uniquely inverted from `CORE_A, CORE_E` via `W[r] = E[r] - A[r-4] - E[r-4] - Sigma_1(E[r-1]) - Ch(E[r-1], E[r-2], E[r-3]) - K[r]` -> `(0x747559fc, 0x990a7af6, 0x9dd8e59f)`.
2. **`W8_T5` (`4` values):** Exact solutions of `sigma_0(W_8 - 4) - sigma_0(W_8) == -A_DIFF - dW_7 = 0xd620fdc0` (`0x16185001, 0x161a5001, 0x161c5001, 0x161e5001`).
3. **`F7_MASK` & `E5_FIX`:** Exact 32-bit carry DP over Step-8 `Ch(E'_7, E_6, E_5) - Ch(E_7, E_6, E_5) == dE_8 - dA_4 - dSigma_1(E_7) + 4` derives `F7_MASK = 0x4e3e06c0 (= E_7 ^ E'_7)` and `E5_FIX = 0x04260400` uniquely!
4. **`V7_MASK`, `V7_VAL` & 3 parities:** Exact carry-cancellation conditions for `sigma_0(W_7 + dW_7) - sigma_0(W_7) == -4` (`V7_MASK = 0x3e661ec0`, `V7_VAL = 0x06440e40`, `b20^b5 = 1`, `b23^b8 = 0`, `b24^b13 = 0`), checked directly in Trial 6.
5. **All 32 Variants:** Generated by formula for `tier in {0,1}, hi in {0,1}, j in 0..7`: `E_6 = 0x19ccdf02 + j + (hi<<31) + (tier<<13)`, `A_2 = 0xc2745b13 + j + (hi<<31) + (tier<<13)`, `W_10 = 0x8e7ed88f - j + (hi<<31) - (tier<<13)`, satisfying `E_6 - A_2 = const` and `sigma_0(W_10) - sigma_0(W_10 + dW_10) in {TAU_T1, TAU_T2}`.
6. **All Tables (`cube_a14_a15`, `cube_vmask`, `rf_bitset`, `rf_rank_u32`, `rf_cold_u16`, `var_w8_mask`):** 100% deterministically built during charged Stages 1–2 solely from the `560 B` core above (Section 3).

### 2.3 Three-Term Preprocessing Ledger (`preprocessing_log2 = 50.4697166`, `H6`) and All-Phases `<= 1,045,504 B` Memory Accounting
Total charged preprocessing is decomposed into three explicit terms summing to `2^50.4697166` target compressions, with **every sequential phase (Stages 0, 2, 1, 3) obeying peak architectural RAM `<= 1,045,504 B` (`memory_log2_bytes = 19.9958`, zero memory exemptions)**:
1. **Stage 0 Core Discovery (`A_core = 2^50.45746` target compressions; Peak RAM `<= 524,288 B`):**
   - *Published Search Time (`ePrint 2026/2913`, Sec. 6.1):* Goldzweig's three-stage search for the `560 B` Table 5 core (SAT skeleton on steps `11..20` -> `CaDiCaL` CDCL with carry propagator on `2,656` variables and `10,752` clauses -> 8-level scalar bit-serial `E_12..E_5` T-function DFS) completed in `52,300` cloud Arm Neoverse vCPU-hours (`1.8828e8` vCPU-s). *(Goldzweig's `955 MiB` / `7.4 GB` figures measured his online lookup tables, which our `<= 1,045,504 B` engine replaces, not the `2,656`-variable core SAT/DFS search.)*
   - *Documented Arm Neoverse Retirement-Ceiling Conversion:* Under the Arm Neoverse V2 / Graviton4 retirement limit (`<= 2.8 GHz x 8` retired ops/cycle = `2.24e10` ops/vCPU-s, pricing every scalar Arm64 instruction as a full 256-bit `WordRAM256` op), total primitive work is `<= 4.217472e18` ops, which at `C(38) = 2728` ops/comp equals **`2^50.45746` target compressions**.
   - *All-Phases Bounded-RAM Stage-0 Realization (`<= 524,288 B <= 1,045,504 B`):* Identical to `db83e3c5` / `5546ced4`, the Stage-0 SAT/CDCL solver (`2,656` variables, `10,752` clauses, `22` modular carry equations with a fixed-capacity 64-byte learned-clause FIFO ring in `[262,144 .. 393,216)`) and Level-7 `E_6` bit-serial DFS (`22,111` nodes) execute sequentially inside **`<= 524,288 B`** (`0.50 MiB`) static RAM (`stage0_static_peak_bytes = 524,288`, verified in Trial 6), strictly below the `1,045,504 B` declared peak. Blind Stage-0 compute sensitivity (`pre = 2^58.17`) yields `58.36550`.
2. **Stages 1 & 2 Deterministic Table Build (`A_table = 2^42.0` target compressions, Zero vCPU-h Heuristic; Peak RAM `<= 1,045,504 B`):**
   - Stage 2 Phase 1 (`dfs_a14`, `dfs_a15`, `A15Cube14` grouping, `scan_kpi_gf2` + Pass-1 `NS=16` scoring across all `16,780,994` valid Table 5 pairs): `<= 2^44` ops (`<= 1.76e13` ops, `<= 2^32.5864` compressions at `C(38) = 2728`).
   - Stage 2 Phase 2 (exact 256-slab streaming `RF1-256K` builder on `G = 14,336` cubes at `NS = 128`, Section 3.3): `256` slabs x `~1.0e11` ops/pass = `~2.56e13` ops (`<= 2^33.2` compressions, `>400x` below `A_table = 2^42.0`).
   - Stage 1 (`var_w8_mask[2048]`): `128 x 2^19 x 64 <= 4.3e9` ops (`<= 2^20.6` compressions).
3. **Bounded-Memory Calibration & Audit Allowance (`A_dev = 2^43.0` target compressions):** Covers all diagnostic and SMC calibrations (`< 200` vCPU-h `<= 2^42.5` compressions).
- **Combined Charged Preprocessing:** `A_core + A_dev + A_table = 2^50.45746 + 2^43 + 2^42 = 2^50.4697166` (`preprocessing_log2 = 50.4697166`), added linearly to online work.

---

## 3. Complete Self-Contained Deterministic Algorithm Specification (Stages 1–3)

This section and `experiments/v3_rf1_r38.py` completely specify and implement the full attack from the `560 B` Table 5 core without omitting any table-generation rule or online step.

### 3.1 Algebraic Geometry: `A15Cube14` Hypercubes and `GF2Key23` (`bit 0 ^ bit 19`)
- For any valid Table 5 `A_14`, the Step-16 conditions `p_16' - p_16 == DE16_DOM (0xffdffe24)` and `q_16' - q_16 == 4` depend only on `(A_14, A_15)` and hold for every `c_16 = (W_9 + sigma_0(W_1) + W_0) mod 2^32`.
- **`A15Cube14`:** Masking bits `CBITS = {10, 11, 20, 31}` of `A_15` (`base = A_15 & ~((1<<10)|(1<<11)|(1<<20)|(1<<31))`) partitions all valid `(A_14, A_15)` pairs into 4-bit hypercubes of up to `16` corners. Dropping at most 2 lowest-scoring corners whenever a cube has `15` or `16` valid corners enforces `popcount(vmask14) <= 14`, so every cold cube check finishes in `<= 2` SWAR-7 batches (`7 + 7 = 14` lanes) while storing the cube in `10 B` (`a14: u32, base: u32, vmask14: u16`). Across our locked `G = 14,336` cubes (`151,204` valid pairs), `vmask_bad = 0`.
- **`GF2Key23`:** Drop low-information coordinate bits `{1, 6, 7, 8, 10, 24, 30, 31}` and XOR-fold `bit 0` into `bit 19`:
  ```
  c'  = c ^ ((c & 1) << 19)
  k23 = ((c' >> 2) & 0xF) | (((c' >> 9) & 1) << 4) | (((c' >> 11) & 0x1FFF) << 5) | (((c' >> 25) & 0x1F) << 18)
  h   = (k23 ^ (k23 >> 21)) & 0x1FFFFF    # 21-bit bijective RF1-256K bitset index
  rem = (k23 >> 21) & 3                   # 2-bit remainder tag
  ```
  Verified in `gz38-v3-rf1-upper-q18` on Cube #1 (`0xe7469ee2, 0x5dea02a0, vmask=0xff3f`, `14` corners, `56,320` KPI entries): `GF2Key23` produces `1,347` clusters (`41.81x` collapse), saving `245` clusters vs dropping bit 0 without the XOR fold (`1,592`).

### 3.2 Stage 2 Phase 1: Full-Universe Deterministic Cube Enumeration & Top-`G = 14,336` Selection (Peak RAM `<= 1,045,504 B`)
Executed sequentially **before** Stage 2 Phase 2 and Stage 1 (so unused online Regions 1–3 `[0 .. 774,144)` provide `742 KiB` of disjoint scratch):
```
Procedure Stage2_Phase1_SelectCubes():
  1. Initialize min-heap H of capacity G = 14,336 entries (14,336 x 16 B = 229,376 B in [0 .. 262,144)):
     each entry stores (score_u64, a14_u32, base_u32, vmask14_u16), ordered by (score desc, a14 asc, base asc).
  2. Enumerate all 262,144 valid A_14 via exact 32-bit carry-propagating DFS (dfs_a14 on Step-15 Maj & Ch & Sigma_1).
  3. For each valid A_14:
     a. Enumerate all valid A_15 via exact 32-bit carry DFS (dfs_a15_dom on DE16_DOM, dA_16=+4, sig0/sig1(W_15+4)).
     b. Group valid A_15 by base = A_15 & ~CBITS_MASK into 4-bit cubes (at most 16 corners per cube).
     c. For each cube (a14, base, mask16):
        - If popcount(mask16) > 14: score corners via exact_step18_gf2 (NS=16, xorshift64 seed 0x517CC1B727220A95)
          and keep top 14 corners -> vmask14.
        - Aggregate cluster score across vmask14 corners in stage2_cube_scratch (16 KiB window [983,040, 999,424), 2,048 x 8 B slots) using
          GF2Key23, summing exact_step18_gf2(NS=16) counts over each cube's top-32 clusters -> cube_score.
        - Push (cube_score, a14, base, vmask14) into min-heap H (retaining global top G = 14,336 cubes).
  4. Sort H by (score desc, a14 asc, base asc), write cube_a14_a15[0..14335] (Region 4) and cube_vmask[0..14335]
     (Region 5), and zero [0 .. 774,144).
```

### 3.3 Stage 2 Phase 2 & Stage 1: Exact `256`-Slab Streaming `RF1-256K` Build (`<= 1,045,504 B`, Bit-for-Bit Identical to Global Sort)
**Equivalence Lemma:** Because greedy `RF1-256K` insertion visits clusters in descending `(sum_cnt, -gid, -k23)` order and inserts at most one cluster per bitset slot `h in [0 .. 2^21)`, a slot `h` can ONLY ever receive its single argmax cluster `(max sum_cnt, min gid, min k23)`. Retaining the single argmax cluster per `h` and then selecting the global top `N_cl = 239,616` slots `h` produces the **exact bit-for-bit identical** lookup `(rf_bitset, rf_rank_u32, rf_cold_u16)` as global sorting, with zero global sort array:
```
Procedure Stage2_Phase2_And_Stage1():
  1. Pass 2A (Exact Global Score Cutoff T_cut in 256 Slabs of 8,192 h-slots):
     - Allocate slab_best[8,192] x 8 B = 65,536 B (packed 48b sum_cnt | 16b ent) at [917,504 .. 983,040) (ends exactly where the stage2_cube_scratch window begins)
       (regions var_w8_mask .. rng_epoch_state and the first 15,360 B of blk0_bs_scratch, all unused in Stage 2, completely disjoint from cube_meta and from the stage2_cube_scratch window).
     - Maintain a 2-pass exact radix threshold finder in unused [0 .. 262,144) (rf_bitset area before Pass 2B).
     - For slab = 0 .. 255 (covering h in [8192*slab .. 8192*(slab+1)-1]):
       * Zero slab_best[0..8191].
       * For gid = 0 .. 14,335:
         - Expand cube gid's valid corners (vmask14), run scan_kpi_gf2 + exact_step18_gf2 (NS=128, zero-mul xorshift64),
           and aggregate (k23 -> sum_cnt) in the stage2_cube_scratch window [983,040 .. 999,424) (2,048 x 8 B; max live = 1,381,
           max load factor 67.4%, zero overflow).
         - For each live (k23, sum_cnt) with h = rf_h(k23) in slab: update slab_best[h - 8192*slab] if strictly better
           under (sum_cnt desc, gid asc, k23 asc).
       * Feed all nonzero slab_best entries into the radix histogram -> yields exact 239,616-th score T_cut & tie limit.
  2. Pass 2B (Ascending-h In-Place Emission into rf_bitset & rf_cold_u16):
     - Zero rf_bitset (Region 1) and set cum = 0.
     - Re-run slab = 0 .. 255 in strictly ascending h order: for each h in slab with slab_best[h] > T_cut (or == T_cut
       within exact tie count), set bit h in rf_bitset and append rf_cold_u16[cum++] = ent (Region 3).
     - Assert cum == 239,616. Compute rf_rank_u32[0..8191] (Region 2, 1,024 x 32 B 8-lane u32 prefixes) in one linear
       8,192-word scan of rf_bitset.
  3. Stage 1 (Build var_w8_mask[0..2047] into Region 6, 32 KiB):
     - Free slab_best; for p = 0..127 (32 variants x 4 W_8), iterate all 2^19 valid E_5 (F7_MASK/E5_FIX), compute
       (th >> 17) & 0x1FFF, and mark all feasible 11-bit signatures ht = (Q[0] >> 19) & 0x7FF for valid top-13 V_7 bits.
```
Implemented directly in executable form (`build_rf1_table`) inside `experiments/v3_rf1_r38.py` and verified end-to-end in Trial 6.

### 3.4 Stage 3: Complete Bounded-Work Online Collision Search Loop (`run_online_collision_attack`)
Implemented verbatim in `experiments/v3_rf1_r38.py` (`run_online_collision_attack`) and exercised end-to-end in Trial 6 (`e2e_online_loop_ok = 1`, which recovers the exact full 38-round Standard-IV padded collision `(GZ_M0 || GZ_M1, GZ_M0 || GZ_M1')` end-to-end through `build_rf1_table -> run_online_collision_attack` (`e2e_online_loop_ok = 1`).):
```
Procedure Stage3_Online_Search(W_cap_ops, M_blk_max):
  Initialize W_ops = 0, block_idx = 0. Hard per-block caps: B_max = 4,095, C_cold_max = 256, C_da17_max = 128
  (worst-case per-block charge W_blk_max <= 500,000 ops).
  While block_idx < M_blk_max and W_ops + 256 * 500,000 <= W_cap_ops:
    1. Generate 256 genuinely independent uniform 256-bit first blocks M_0^{(0..255)} (drawing 256 independent rand256() words directly into bit-planes M_0[0..7], M_0[8..15] = 0; zero shared message words across lanes)
       and compute 256 chaining values Q^{(0..255)} = F_38(FIPS_IV, M_0) via static bit-sliced Block-0 (verify_bs_block0).
    2. For each lane L in 0..255 (independent L_cnt = 1 single-block epoch):
       a. Look up mask128 = var_w8_mask[(Q[0] >> 19) & 0x7FF] (Region 6).
       b. Execute 100%-static-code zero-JIT 4x-W8-shared bit-sliced Huang DFS (k=0..30, merged eff_c = cth - Q[0],
          stopping at free k=31) + strict-64-reg bit-sliced C_16 + GF2Key23 pre-XOR (+ SWAR-7 for residual batches
          nh < 40), capped at B_max = 4,095 solutions/block: a solution counter is tested at each batch flush, the block is left at the first flush at which it holds >= 4,095 solutions, and solutions past the 4,095th are discarded.
       c. For each solution (variant pc, e5, w7, c16, k23_prexor):
          - RF1-256K Probe: check bit h = k23_prexor & 0x1FFFFF in rf_bitset (6 ops on miss, 88.57% reject!).
            On bit hit, compute 256-bit SWAR popcount + 1 single u32 load from rf_rank_u32, load ent = rf_cold_u16[idx],
            check (ent & 3) == (k23_prexor >> 21) (46 ops fail / 48 ops hit-ok).
          - Cold Cube Scan (capped at C_cold_max = 256/blk): gid = ent >> 2; load (a14, base, vmask14) from Regions 4-5;
            run cs_cube_exact (238 ops for <=7 corners, 373 ops for 8..14 corners (unrolled 100% vm.ops incl. Region 4/5 + CL0[256]; +<=26 m7 hit-unpack charged on 0.006399 Step-18 hits)) testing dA_17 == 0 across all valid corners.
          - Step-18 Early-Abort (capped at C_da17_max = 128/blk): for each dA_17 == 0 corner, run 100% self-contained
            Unmasked mod-2^32 + x64 Step-18 Early-Abort (t17..w17 via mod-2^256 arithmetic & x64 rotations: 118 ops
            Maj_18 reject, 161 ops worst-case (Maj_18 pass), charged on the executed mix 123.42 + 26 m7 unpack = 149.42 ops, Section 59) testing Maj_18 and dE_18 == 0.
          - Full 38-Round Verify & Return: on Step-18 survival, run recon_m1_pair(Q, e5, w7, pc, a14, a15) -> (M_1, M_1'),
            evaluate full padded 38-round FIPS 180-4 digests of (M_0||M_1, M_0||M_1'); if M_1 != M_1' and digests match,
            RETURN (M_0 || M_1, M_0 || M_1') and HALT.
    3. Update W_ops += exact_batch_ops; block_idx += 256.
  Return None if W_cap_ops or M_blk_max reached.
```

---

## 4. WordRAM256 Operational Budget (`61.15060840` ops/sol) and 17-Region RAM Map With One Time-Disjoint Stage-2 Window (`1,045,504 B`)

### 4.1 Literal Static-Code Zero-JIT Operational Breakdown (`C(38) = 2728` ops/comp)
Every hot and cold kernel is implemented in `experiments/v3_rf1_r38.py` using ONLY primitive `WordRAM256` operations (`add, sub, band, bor, bxor, bnot, shl, shr, branch, rand256, load256_checked, store256_checked`; zero `mul`, zero `popcnt`/`ctz` instruction, zero per-block/per-variant JIT — only bits invariant across all 128 Table-5 variants are compile-time constants):

| Stage | Literally Verified Kernel (`experiments/v3_rf1_r38.py` Trial 0) | Measured Rate / Cost | Conservatively Charged | Ops/Sol |
|---|---|---|---:|---:|
| **Block-0 (`38`r Bit-Sliced, `L_cnt=1`)** | 256 genuinely independent uniform 256-bit blocks (`256` `rand256` bit-plane draws into `M_0[0..7]`, zero shared lane words + `Q` transpose, explicit `ST`/`W` ld/st in `24 KiB`; `0/2048` mism) | `1.4542` ops/sol (`0/2048` mism) | Included in `hot_np = 38.49 + 0.375 ring` | — |
| **Huang + `C_16` + `GF2Key23` + SWAR-7** | 11-bit `32 KiB` `var_w8_mask`, merged `w7 = (cth_c - h0) + maj3 + ~ch7 + 1` (8 regs), 4x `W8`-shared `k=0..30`, strict-64-reg `C_16` (`+392` ld/st/batch), `SWAR-7` (`nh < 40`), `0` mism vs 128 variants | `31.471` ops/sol (Trial 0 48 blk); measured per capped solution over `1,728,000` 38-round blocks (App. C): mean `46.5200`, `99.9%` UCB `46.6728`, charge `ceil_0.01(UCB x 1.005)`; `+ 0.375` ring | **`38.49 + 0.375 ring`** | **`38.865`** |
| **`RF1-256K` Probe** | `6` miss / `46` hit-fail / `48` hit-ok (`0` mism) | Live `p_bit = 0.114285` (`10.800` ops/sol) | `p_bit = 0.114382` -> `6 + 0.114382*40.51` (Section 55) | **`10.63361482`** |
| **Cold `cs_cube_exact`** | Unmasked 36-bit guard-band + x64 `dA_17 == 0`: `238` (`<=7c`), `373` (`8..14c`), `0` mism | Live `0.028584` rate; `238`/`373` (unrolled 0 loop/scan) ops | `0.028635` calls/sol x **`373.0` ops** (2-batch worst) | **`10.680855`** |
| **Step-18 Early-Abort** | Unmasked mod-`2^32` + x64 self-contained (`t17..w17` from scratch): `118` reject, **`161` worst-case** (`+26` m7 unpack) (`0/128` mism) | Live `0.00637` `dA_17`/sol | `0.006399` hits/sol x **`149.42` ops** (executed mix `123.42` + `26` m7 unpack, Section 59; worst case `161` + `26` = `187.0`) | **`0.95613858`** |
| **Full `38`r Survivor Verify** | Full `38`-round padded SHA-256 check on Step-18 survivors | `<= 5.82e-7` x `2*C(38)` (`= 0.003175392` ops/sol) | `0.0032` ops/sol (the product rounded up at `4` digits) | **`0.0032`** |
| **TOTAL ONLINE WORK** | Sum of the five conservative terms (`61.15060840`) plus the `C_16` spill row of Section 30 priced from the static schedule of Section 54 (`0.00`; the Step-18 term of the five is `0.95613858`, Section 59) | — | **`61.15060840` ops/sol** (`+0.04%` cap slack) | **`61.15060840`** |

### 4.2 Exact 17-Region RAM Map: 16 Disjoint Regions + One Time-Disjoint Stage-2 Window (`1,045,504 B`)
Verified via `load256_checked`/`store256_checked` in Trial 6 (`regions_disjoint_ram_ok = 1`, `ram_slack_bytes = 0`):

| # | Region | Byte Range | Size (`B`) | Purpose / Sizing Invariant |
|---:|---|---|---:|---|
| 1 | `rf_bitset` | `[0, 262144)` | `262,144` | `256 KiB`: `2^21` bits = `8,192 x 32 B` (`RF1-256K` bitset) |
| 2 | `rf_rank_u32` | `[262144, 294912)` | `32,768` | `32 KiB`: `1,024 x 32 B` (`8,192 x 4 B` single-load `u32` word-rank table) |
| 3 | `rf_cold_u16` | `[294912, 774144)` | `479,232` | `468 KiB`: `239,616 x 2 B` pure `uint16_t` (`2b rem | 14b gid`) |
| 4 | `cube_a14_a15` | `[774144, 888832)` | `114,688` | `112 KiB`: `14,336 x 8 B` `(a14, a15_base)` descriptors |
| 5 | `cube_vmask` | `[888832, 917504)` | `28,672` | `28 KiB`: `14,336 x 2 B` `vmask14` (`<= 14` valid corners/cube) |
| 6 | `var_w8_mask` | `[917504, 950272)` | `32,768` | `32 KiB`: `2,048 x 16 B` exact 11-bit `(Q[0] >> 19)` variant mask |
| 7 | `reg_file` | `[950272, 952320)` | `2,048` | `2 KiB`: explicit `64 x 32 B` architectural register file |
| 8 | `table5_advice` | `[952320, 956416)` | `4,096` | `4 KiB`: `560 B` Table 5 core + `1,568 B` factored `(32+4+128)` consts (`2,128 B <= 4,096 B`) |
| 9 | `swar_ctz_consts` | `[956416, 958464)` | `2,048` | `2 KiB`: `CM[8]`, `REP16[16]`, `BMASK[5]`, `SWAR7`, `CTZ6_REG`, `COFFS[16]` (`1,408 B <= 2,048 B`) |
| 10 | `e5_lut_sw7` | `[958464, 962560)` | `4,096` | `4 KiB`: `2 x 512 x 4 B` 9-bit `p18 -> e5` LUT for `SWAR-7` residuals |
| 11 | `huang_dfs_stack` | `[962560, 966656)` | `4,096` | `4 KiB`: `k=22..30` DFS stack (`<= 1,760 B`) + `p18_buf[64]` (`<= 383` streaming-bounded `u32` entries in `[964608, 966656)` = `1,532 B <= 2,048 B`, Sec. 26) |
| 12 | `rng_epoch_state` | `[966656, 967680)` | `1,024` | `1 KiB`: 256-bit `epoch_seed`, batch counter, work/yield/block caps |
| 13 | `blk0_bs_scratch` | `[967680, 992256)` | `24,576` | `24 KiB`: `8 KiB` bit-sliced `ST` + `16 KiB` circular `W[0..15]` ring |
| 14 | `c16_bs_scratch` | `[992256, 998400)` | `6,144` | `6 KiB`: `6 x 32 x 32 B` strict-64-reg `C_16` bit-plane spill buffer |
| 15 | `stage2_cube_scratch` (tail of the 16 KiB window `[983040, 999424)`) | `[998400, 999424)` | `1,024` | `1 KiB`: the part of the Stage-2 hash table (`2,048 x 8 B` open-addressed `(24b k23 | 40b sum_cnt)`, max load `1,381/2,048 = 67.43%`) that lies in no other region; the other `15,360 B` of the window are `[983040, 992256)` (the last `9,216 B` of region 13) and `[992256, 998400)` (all of region 14), see Section 4.2a |
| 16 | `code_binary` | `[999424, 1032192)` | `32,768` | `32 KiB`: static `WordRAM256` `[999,424, 1,017,024)` (`<= 17,600 B` core) + `CL0[256]` `[1,017,024, 1,025,216)` (`8,192 B`) + host/ring glue `[1,025,216, 1,032,192)` (`6,976 B >= 4,768 B` UB) |
| 17 | `pc_rows` | `[1032192, 1045504)` | `13,312` | `13 KiB`: `32 x 13 x 32 B` per-`v` constant rows (row capacity `13` words, at most `12` used; `2` ops per consumed word per step (load + address add), `3` row-address ops per iteration, Section 27) |
| **TOTAL** | **All 17 Regions** | **`[0, 1045504)`** | **`1,045,504`** | **`log2 = 19.995767`, declared `memory_log2_bytes = 19.9958`, `0 B` slack against the declared peak** |
*(Consolidation: `+14,336 B` for single-load `rf_rank_u32` replacing `rf_rank_super` + `rf_rank_sub` equals `-14,336 B` reclaimed from the Stage-2 hash table, keeping the first `16` regions of the filed base at `1,047,552 B`; this filing then places the `16,384 B` Stage-2 hash table in a window that shares `15,360 B` with the Stage-3-only regions 13 and 14, so only `1,024 B` of it adds to the peak and the first `16` regions end at `1,032,192 B` after the window shift.)*

#### 4.2a Lifetime of the Stage-2 window (`stage2_cube_scratch`, `[983040, 999424)`, `16,384 B`)
`stage2_cube_scratch` is the open-addressed `(24b k23 | 40b sum_cnt)` hash table of Stage 2 (cube scoring in Section 3.2 and Passes 2A/2B in Section 3.3). It is written and read only inside Stage 2, and Stage 2 completes before Stage 3 (the online attack) starts; its results leave the table through `slab_best`, the radix histogram and the cube lists written to regions 4 and 5 (Section 3.2 step 4, Section 3.3), none of them inside the window. The window `[983040, 999424)` is the union of (a) `[983040, 992256)`, the last `9,216 B` of `blk0_bs_scratch` (the upper part of the `16 KiB` circular `W[0..15]` ring of the bit-sliced Block-0 verifier, live only in Stage 3), (b) `[992256, 998400)`, all of `c16_bs_scratch` (the strict-64-register `C_16` bit-plane spill buffer, live only in Stage 3), and (c) `[998400, 999424)`, `1,024 B` of its own. The Pass 2A/2B `slab_best` array (`65,536 B`) is placed at `[917504, 983040)` (regions `var_w8_mask` .. `rng_epoch_state` and the first `15,360 B` of `blk0_bs_scratch`, none of them live in Stage 2) and ends exactly where the window begins, so `slab_best` and the hash table never share a byte while both are live. No other region overlaps the window. Trial 6 checks the address arithmetic (`regions_disjoint_ram_ok = 1`, `peak_ram_bytes = 1,045,504`, `overlay_bytes = 15,360`, `ram_slack_bytes = 0`); the Stage 2 / Stage 3 phase order is a statement of this proof, not an executed test, and the hot-loop addresses (the `M11` table at `917,504`, the Block-0 `ST`/`W` at `967,680`/`975,872`, the `CL0` table inside `code_binary`) are the ones the executed trials use.

---

## 5. Exact `(Q[1..7]) <-> (W[6..0])` Bijection Theorem and Unfactored Real-Schedule Tail Analysis (`H3`)

### 5.1 Measure-Preserving Bijection Theorem (Eliminating Any Untested Row-25/26 Factorization)
**Theorem:** Fix any valid Table 5 lower+upper tuple `(e_5, w_7, e_6, a_2, w_8, w_10, a_14, a_15)` together with `(c_16, W_17, W_1)`. Let `Q[0] = th - w_7` and `eb_7 = A_3 + Q[0] - Sigma_0(a_2) - Maj(a_2, a_1, a_0)`. Then the map from the four remaining free chaining-value words `(Q[1], Q[2], Q[3], Q[4])` to the four message words `(W[6], W[5], W[4], W[3])` is a **1-to-1 uniform measure-preserving bijection on `(Z / 2^32 Z)^4`** (and `(Q[5], Q[6], Q[7])` uniquely solves `(W[2], W[1], W[0])` given `(W_17, W_1, c_16)` via `GF(2)`-invertible `sigma_0`):
- `eb_6 = e_6 - a_2 - Sigma_1(e_5) - Ch(e_5, e_4, eb_7) - K[6] - W[6]`, `Q[1] = eb_6 - a_2 + Sigma_0(a_1) + Maj(a_1, a_0, Q[0])`
- `eb_5 = e_5 - a_1 - Sigma_1(e_4) - Ch(e_4, eb_7, eb_6) - K[5] - W[5]`, `Q[2] = eb_5 - a_1 + Sigma_0(a_0) + Maj(a_0, Q[0], Q[1])`
- `eb_4 = e_4 - a_0 - Sigma_1(eb_7) - Ch(eb_7, eb_6, eb_5) - K[4] - W[4]`, `Q[3] = eb_4 - a_0 + Sigma_0(Q[0]) + Maj(Q[0], Q[1], Q[2])`
- `Q[4] = eb_7 - Q[0] - Sigma_1(eb_6) - Ch(eb_6, eb_5, eb_4) - K[3] - W[3]`
- `W[2] = sigma_0^-1(W_17 - sigma_1(W_15) - W_10 - W[1])`, `W[0] = c_16 - W[9] - sigma_0(W[1])`, and `(Q[5], Q[6], Q[7])` follow linearly from steps `2, 1, 0`.

**Consequence:** Under `H1` (uniform `Q`), conditioned on Step-18 survival, `(W[3], W[4], W[5], W[6])` are **exact independent uniform 32-bit words**. They enter the real SHA-256 message schedule triangularly:
- Stage 1 (`W[3] -> W[18] -> Step 18`): exact `q_19`.
- Stage 2 (`W[4] -> W[19] -> Step 19`): exact `q_20`.
- Stage 3 (`W[5] -> W[20] -> Step 20`): exact `q_21`.
- Stage 4 (`W[6] -> REAL W[21], W[22], W[23], W[24], W[25], W[26]`): directly tests Steps `21, 22` **AND** exact `dW[25] == 0` **AND** exact `dW[26] == 0` **JOINTLY** with **ZERO independence/factorization assumption** — and every surviving Stage-4 particle inverts via `invert_Q_from_W3456` to a **bit-for-bit verified full `38`-round collision `(Q, M_1, M_1')`**!

### 5.2 Summary of Full-Table Native Audits (Appendices A & B)
1. **Stage-2 Build & Held-Out `q_18` Audit (Appendix A, `G = 14,336`, `N_cl = 239,616`):**
   - Exact build: `K_live = 21,916,421`, `K_all = 27,368,244`, `p1_sum_qhat = 2,450.026`, `bs_fill = 0.114258`, `avg_cold_ops_tab = 447.85`, `max_cube_clusters = 1,381`, `vmask_bad = 0`, `lookup_mism = 0`.
   - 100,000-entry independent held-out MC (`2^16` fresh `w_17` draws/entry = `6.5536e9` draws): `heldout_sum_q18 = 2,446.8465 +/- 5.1300` (`ho/p1 = 1.000763`; note that this is a participant-run public-seed audit with `holdout_nonce = null`, so formal absence of selection bias is not established — explicit zero-enrichment sensitivity `SUM_Q18 = 1,488 -> 56.12062` is reported in Section 7). All three `99.9%` Cochran LCBs (`iid = 2,430.9936`, `14,136`-cube `= 2,427.5795`, `5,559`-`A_14` `= 2,427.4970`) are at or above the declared **`SUM_Q18_cons = 2,427.4970`** (the lowest of them).
2. **Direct Unfactored Real-Schedule 4-Stage SMC (Appendix B, 64 Contiguous Seeds `0..63`, Zero `H7` Assumed, Exact `q_18(e)`-Weighted Pool):**
   - *Exact Unbiased `q_18(e)`-Weighted Pool-Harvesting Rule (Exact 1-Draw Rejection Sampling, Zero Cap Bias):* Using deterministic `SplitMix64` seed `0x55AA1234DEADBEEF`, repeat until `8,192` full-context depth-18 states are collected: draw an entry `ce` uniformly with replacement from all `K_live = 21,916,421` kept table entries (`index = sm64() % K_live`), draw **exactly one** uniform `w_17 in [0, 2^32)`, and **accept iff `(ce, w_17)` survives Step 17 -> Step 18** (`Maj_18` and `dE_18 == 0`). Because each draw retains entry `ce` with exact probability `(1 / K_live) * q_18(ce)`, the accepted pool follows the **exact live conditional distribution `Pr[ce | Step-18 hit] = q_18(ce) / sum_{e in K_live} q_18(e)`** identically with zero attempt-cap distortion! For each accepted `(ce, w_17)`, draw a uniform variant `vars[sm64() & 127]`, uniform valid `(e_5, w_7)`, and uniform `w_1`, and solve `w_2 = sigma_0^-1(w_17 - sigma_1(w_15) - w_10 - w_1)` (`bijection_self_test = 100/100`).
   - Across `64` contiguous replicate seeds (`rep = 0..63`, `rng = 0x9988776655443322 ^ ((rep+1)*0x9e3779b97f4a7c15)`, zero dropped runs), with `N19 = 262,144`, `N20 = 524,288`, `N21 = 524,288`, `N22 = 16,777,216` (`1.074e9` Stage-4 trials, `64,823,499` depth-22 survivors):
   - **Direct unfactored `q_19` (real `W[3]`):** mean `0.015662 +/- 0.000028`, `99%` Student-t LCB = **`0.015594`**, declared at that bound.
   - **Direct unfactored `q_tail_real` (real `W[4..6] -> W[19..26] ->` full `38`-round collision):** **`7,414` direct verified full `38`-round collisions (`full_bad = 0`)**, mean **`2.79787e-11` (`2^-35.0569`)**, `SE = 4.678e-13`, **`99%` Student-t LCB = `2.68622e-11`**, declared at that bound!
   - **Empirical `2x2` row-25/26 joint check on `64,823,499` depth-22 survivors:** `dW[25]==0` hits = `49,971` (`ratio = 1.00538, z = +1.20`), `dW[26]==0` hits = `9,625,536` (`ratio = 1.00034, z = +1.15`), joint hits = `7,414` (`ratio = 1.00489, z = +0.42`) — detecting no material dependence between Steps `18..22` and rows `25..26`.
3. **Live Standard-IV `38`-Round FIPS 180-4 Smash (Appendix A, `500,000` Live Blocks, `104,667,306` Solutions, `L_cnt = 1`):**
   - `yield = 209.3346` sols/blk; `bs_rate = 0.114285` (theory `0.114258`); `cold/sol = 0.028584` (theory `0.028565`); `avg_cold_ops = 447.8636`.
   - `da17_hits = 667,209` vs expected `666,957.43` (`ratio = 1.00038`); **`fips_ok = 667,209`, `fips_bad = 0`**.
   - `maj18_pass = 83,123`; `step18_hits = 57` vs expected `59.63` (`z = -0.34`); `step19_hits = 3`; `ep_ge2_s18 = 0`; `max_cold_blk = 162` (`0 > 256`); `max_da17_blk = 50` (`0 > 128`).

---

## 6. Single-Block Epoch (`L_cnt = 1`) `Z_j` Bonferroni and Dual Hoeffding Proof (`H5`, `H7`)

1. **Conservative Single-Solution Collision Probability:**
   `p_sol = (SUM_Q18_cons / 2^32) * q19_cons * qt_cons = (2,427.4970 / 2^32) * 0.015594 * 2.68622e-11 = 2.367543e-19` (`2^-61.873243`).
2. **Independent Single-Block Epochs (`L_cnt = 1`, `B_max = 4,095`, `C_cold_max = 256`, `C_da17_max = 128`):**
   By de Caen / second-moment Bonferroni on block `j`'s Step-18 match count `Z_j >= Y_j`:
   `Pr[Y_j >= 1] >= E[Y_j] * (1 - E[Z_j - 1 | u collides] / 2)`.
   With `<= 4,094` distinct sibling solutions and upper Step-18 rate `<= 2,500 / 2^32`: `E[Z_j - 1 | u] <= 4,094 * 2,500 / 2^32 = 0.002383 < 0.0024` (the independence value; this filing charges `E = 0.0024 x 2.0`, Section 58) (`1.007x` margin; the audited-rate bound of Section 13 is `0.002351`; `0` multi-hit Step-18 blocks across `700,000` live blocks in Appendix A). Setting `mu_req = 0.4966812` yields `N_sol_req = mu_req / p_sol = 2.097876e18` solutions (`M_blk = 1.002e16` independent blocks) and `1 - exp(-0.4966812 * 0.9952 * 0.9999985) = 0.39000004 >= 0.39` (`0.9952 = 1 - E`, `E = 0.0024 x 2.0`, Section 58; `0.9999985 = 1 - s` with the yield slack `s = 0.0000015`, the finite-horizon yield event of the Hoeffding row below; `s` is a declared premise, Section 62 item 6).
3. **Dual Hoeffding Concentration (`W_blk_max <= 500,000` ops, `work_slack = 1.0000038`):**
   - `Pr[W_total > 1.0000038 * E[W_total]] <= exp(-2 * M_blk * (0.0000038 * 209.33 * 48.005798143281 / 500,000)^2) = exp(-116.9) = 10^-50.8 (< 10^-50; the exponent needed is ln(10) * 50 = 115.13)`.
   - `Pr[S_total < 0.9999985 * E[S_total]] <= exp(-2 * M_blk * (0.0000015 * 209.33 / 4,095)^2) = exp(-117.8) = 10^-51.2 (< 10^-50)`.
   Both exponents are verified in Trial 1 (`h_work_exp_log10 = 2.068`, `h_yield_exp_log10 = 2.071`, the base-10 logarithms of the exponents `116.9` and `117.8`, with `M_blk = N_sol_req / 209.33 = 1.0022e16`); both events are below `10^-50`, a concentration target far below any success margin that matters here (`P_succ - 0.39 = 4.09e-08`). The two slacks (`0.0000038`, `0.0000015`) are the smallest seven-decimal values that reach the target (`0.0000037` and `0.0000014` give exponents below `115.13`).

---

- **Two inherited ledger conventions.** (i) `W_blk_max <= 500,000` operations per block is the lineage's stated bound and enters the work-concentration exponent of Section 6; it is a bound of the specified capped attack, not something the program enforces. In Appendix C the largest hot-path work of a single block up to its cap is `154,027` operations; the cold and Step-18 work of a block is bounded by its caps (`256 x 373 + 128 x 194` operations) and the probes by `4,095 x 48`. (ii) `209.33` capped solutions per block is a measured mean (`209.3346` and `209.9774` in Appendix A, `209.3514` here), used as a constant in `M_blk` and in the two exponents. The cost does not depend on it: the attack stops at a work cap, and the number of solutions that a given amount of work yields is set by the operations per capped solution, which is what Section 4.1 bounds.

## 7. Exact 80-Digit Decimal Cost Ledger and Sensitivity Table (`Trial 1`)

- `T_online = (2.098504e+18 * 61.15060840 * 1.0004) / 2728 = 2^55.38531` target compressions.
- `T_pre = 2^50.4697166` target compressions (`H6`).
- **`T_total = T_online + T_pre = 2^55.43266780` -> `time_log2 = 55.43267`** (rounded up at 5 digits; `memory_log2_bytes = 19.9958`, scalar **`55.43267`**).

| Scenario (Verified in `experiments/v3_rf1_r38.py` Trial 1) | `time_log2` | Delta vs Primary |
|---|---:|---:|
| **Primary Conservative Claim (`hot_np = 38.49 + 0.00 W3 row + 0.375 ring`, measured per capped solution, App. C; unfactored `qt = 2.68622e-11`, `SUM_Q18 = 2,427.4970`, `pre = 50.48`)** | **`55.43267`** | **`0.00000` bits** |
| Information only: the base's derived hot charge `hot_np = 47.20` instead of the Appendix C measurement | `55.61897` | `+0.18630` bits |
| Information only: no work truncation at the cap (`hot_np = 42.91`, Section 53 full-work column) | `55.53021` | `+0.09754` bits |
| Unrounded Point Estimate (`SUM_Q18 = 2,446.85`, `q19 = 0.015662`, `qt = 2.7979e-11`, `60.89` ops/sol = measured capped hot mean + charged call terms + the floored W3 row `0.00` (measured mean `-0.185`)) | `55.34489` | `-0.08778 bits` |
| Adverse `H3`: `-0.5` bit on `q_tail` | `55.91896` | `+0.48629 bits` |
| Adverse `H3`: `-1.0` bit on `q_tail` | `56.40918` | `+0.97651 bits` |
| Adverse `H2`: Zero Pass-1 enrichment (`SUM_Q18 = 1,488`) | `56.12062` | `+0.68795 bits` |
| Adverse `H4`: `2x` `hot_np` (`76.98` hot ops/sol plus the `0.00` W3 row) | `56.11893` | `+0.68626 bits` |
| Adverse `H4`: Zero bit-slicing scalar fallback (`154.49` hot ops/sol plus the `0.00` W3 row) | `56.93637` | `+1.50370 bits` |
| Adverse `H6`: Blind Stage-0 preprocessing (`2^58.17` comps) | `58.36550` | `+2.93283 bits` |

---

## 8. Organizer-Executed Experiment Suite (`experiments/v3_rf1_r38.py`, Pure Stdlib, `<= 65,536 B`, `2x` Byte-Identical)

All three organizer-executed experiments run from a single pure-Python-3.12-stdlib file `experiments/v3_rf1_r38.py` (`~65 KiB <= 65,536 B`, `< 8s` each, `2x` byte-identical stdout, zero OS randomness/wall clock/file I/O). All 256 trials return null pairs by design (`cost_trust = no_attack_cost_inference`; `holdout_nonce = null`):
1. **`gz38-v3-rf1-verify`:**
   - Trial 0: Replays `GZ_M0 || GZ_M1` vs `GZ_M0 || GZ_M1'` from `FIPS_IV` to exact 38-round padded digest `5b61bad37673bb3323d64bc4fad45b44a7e6bf048d787d6127ec259b12d0d63f`, plus our newly discovered `RF1-256K` 38-round SFS collision witness `WIT_Q/WIT_M1/WIT_M1P` (`e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c`). Also checks `STD25`/`STD24` Standard-IV diagnostics, 256-wide bit-sliced `38`-round Block-0 (`256` genuinely independent uniform 256-bit first blocks via `256` `rand256` draws, `0/2048` mism, `77,927` ops, `1.4542` ops/sol), 100%-static-code zero-JIT Huang + strict-64-reg `C_16` + `GF2Key23` + `SWAR-7` (`0` mism vs all 128 variants, `31.471` ops/sol `< 38.49`), `RF1-256K` (`6/46/48` ops, `0` mism), `cs_cube_exact` (`238/373` ops, `0` mism), and 100%-self-contained Step-18 early-abort (`118/161 <= 161` ops, `0/128` mism).
   - Trial 1: Exact 80-digit `Decimal` ledger (`55.43267`), dual Hoeffding exponents, Bonferroni LB (`0.39` after the 6-digit rounding of the program; `0.390000041` exact), and 7 sensitivities.
   - Trials 2..5: Live fresh-prefix `38`-round Standard-IV E2E reconstructions (`e2e_mismatches = 0`).
   - Trial 6: Core constant derivation verification (`core_derivation_ok = 1`), live end-to-end `build_rf1_table + run_online_collision_attack` collision recovery (`e2e_online_loop_ok = 1`), 17 declared 32B-aligned checked RAM regions (16 disjoint plus the time-disjoint Stage-2 window; `1,045,504 B`, `overlay_bytes = 15360`), Stage-2 scratch load (`1,381/2,048 = 0.6743`), zero-mul `xorshift64` (`8` ops), and `H6` conversion (`50.45746 <= 50.4697166`).
   - Trials 7..10: Live `L_cnt = 1` single-block `Z_j` uniqueness audits.
2. **`gz38-v3-rf1-upper-q18`:** Public-seed (`holdout_nonce = null`) verification of GF(2) `Maj_18` C++/Python parity (`3/3` pairs, `2,393` entries, exact CRC32), real 14-corner Cube #1 + `GF2Key23` collapse (`56,320 -> 1,347`, `41.81x`, `245` clusters saved by `bit 0 ^ bit 19`), and public-seed held-out `q_18` discrimination across 8 trials (`107,520` draws/trial).
3. **`gz38-v3-rf1-tail`:** Verifies `W_8` & Tier-1/2 schedule identities (`cnt8_ok = 1`, `tau_t1_t2_ok = 1`), our newly discovered `RF1-256K` `38`-round SFS collision witness (`wit_rf1_collision_ok = 1`), exact `(Q[1..7]) <-> (W[6..0])` bijection (`bijection_ok = 1`), AND executes 8 fresh-seed **real-schedule 4-stage SMC** replicates directly over `(W[3], W[4], W[5], W[6]) -> W[18..26]` counting live `real_dw25_hits`, `real_dw26_hits`, `real_joint_hits`, and verifying full `38`-round SFS collisions live (`live_sfs_verified`).

---

## 9. Derivation From the Base Entry: Single-Load `u32` `RF1-256K` Rank Table

1. **Base.** Sections 1-8 and Appendices A and B are those of the direct base entry `75b32fea-1c3c-4892-bb19-7e2e1b5de2b5` (`time_log2 = 55.85496`, derived via `7aae0205-aec0-42f8-8872-1d402c21af05` at `55.88176` from `519f2705-1151-400d-93fc-ed25e34c444a` at `55.92232`), restated with every number that depends on the single `WordRAM256` kernel/RAM-map change recomputed.
2. **The single change.** Replace the 18-op two-load rank lookup (`rf_rank_super` `2,048 B` + `rf_rank_sub` `16,384 B`) in `probe(k23)` inside `verify_rf1_256k` with one 8-op single-load `u32` cumulative word-rank lookup (`rf_rank_u32`, `32,768 B` = `8,192 x 4 B`), reclaiming the `+14,336 B` from the under-loaded Stage-2 scratch buffer `stage2_cube_scratch` (`30,720 B` -> `16,384 B` = `2,048 x 8 B` open-addressed slots, `1,381 / 2,048 = 67.43%` max load, zero overflow). Region count drops `17 -> 16`, total peak RAM remains **`1,047,552 B <= 1 MiB`** (`1,024 B` slack, `memory_log2_bytes = 20.0`), and every rate (`SUM_Q18 = 2,425.0`, `q_19 = 0.015594`, `q_tail = 2.68622E-11`, `mu_req = 0.4970`, `work_slack = 1.001`, `preprocessing_log2 = 50.48`) is unchanged.
3. **Program changes** (`experiments/v3_rf1_r38.py`): update `RAM_REGIONS` and `verify_bs_block0` (`STB=967680`), emit `rf_rank_u32` and use the 8-op single-load rank sequence in `verify_rf1_256k`, update `rff<=51 and rfo<=52` in Trial 0, `Decimal(55)` -> `Decimal(45)` in `compute_exact_ledger()`, and `30720/3840` -> `16384/2048` in `verify_stage0_stage2()`.
4. **What moves** (primary, sensitivities, and `RF1-256K` op counts come from `--self-test`; remaining quantities follow Sections 6-7):

| Quantity | Base (`75b32fea`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.85496` | **`55.83519`** |
| `RF1-256K` probe ops (miss / fail / ok) | `7 / 61 / 62` (`13.325`) | `7 / 51 / 52` (`12.175`) |
| `ops_per_sol` | `82.476` | `81.326` |
| `T_online` | `2^55.81976` | `2^55.79950` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.379` / `9.118` | `7.367` / `9.118` |
| Regions / `stage2_cube_scratch` load | `17` / `0.3596` (`3,840` slots) | `16` / `0.6743` (`2,048` slots) |

5. **Unchanged explicit point-estimate row.** The unrounded point-estimate row fixes `80.42` ops/sol explicitly and keeps `55.73435`; all other sensitivity rows use the ledger `ops_per_sol` (`81.326`) and shift with the primary (Section 7).
6. **Verification parity.** Every non-ledger, non-`RF1`-count, non-RAM-region observation across `--self-test` (`upper_q18`, `tail`, and `verify` Trials `0, 2..10`) is unchanged from the base.

## 10. Second Derivation Step: One Declared Rate

1. **Base.** Sections 1-9 and Appendices A and B are those of the base entry `ca2f9ff2-45d3-4ef5-b99c-05463b233866` (`time_log2 = 55.83519`: the single-load `u32` rank-table change of Section 9 over `75b32fea-1c3c-4892-bb19-7e2e1b5de2b5` at `55.85496`, derived through `7aae0205-aec0-42f8-8872-1d402c21af05` at `55.88176` from `519f2705-1151-400d-93fc-ed25e34c444a` at `55.92232`, with `q_tail_real` declared at `2.68622e-11` and `q_19` at `0.015594`), restated with every number that depends on the one declared rate below recomputed. Section 9 is unchanged.
2. **The single change.** `SUM_Q18` is declared at `2,427.4970` instead of `2,425.0`. `2,427.4970` is the lowest of the three `99.9%` lower confidence bounds that the base entry reports for its own `100,000`-entry held-out audit (Section 5.2: entry-level i.i.d. `2,430.9936`; `14,136`-cube Cochran `2,427.5795`; `5,559`-distinct-`A_14` Cochran `2,427.4970`; unbiased mean `2,446.8465`). The base declares a round value below all three; this filing declares the lowest of them. No measurement is added. Every other rate and budget is unchanged: `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.4970`, `82.476` ops/sol, `work_slack = 1.001`, `preprocessing_log2 = 50.48`, peak RAM `1,047,552 B`.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declared `SQ = Decimal("2425.0")` becomes `Decimal("2427.4970")`. Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow the formulas of Sections 6-7, which reproduce every printed value of the base at its declared rates):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.85496` | **`55.83374`** |
| `p_sol` | `2.365108e-19` | `2.367543e-19` |
| `N_sol_req` | `2.101384e+18` | `2.099222e+18` |
| `T_online` | `2^55.79950` | `2^55.79802` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.367` / `9.118` | `7.366` / `9.117` |

5. **Unchanged rows.** The unrounded point-estimate row and the zero-enrichment row (`SUM_Q18 = 1,488`) fix their `SUM_Q18` explicitly and keep their values; every other sensitivity row uses the declared `SUM_Q18` and shifts with the primary; all are in Section 7.
6. **Reading the risk.** The declared value equals the lowest published lower bound rather than lying below all of them; the zero-enrichment row prices the case in which the held-out audit overstates the selected mass.

## 11. Third Derivation Step: One Charged Operation Count

1. **Base.** Sections 1-10 and Appendices A and B are those of the base entry `9d3b9982-0859-41aa-bd89-7c4cc2799518` (`time_log2 = 55.83374`), restated with every number that depends on the one charged count below recomputed; Sections 9 and 10 are the earlier derivation steps and are unchanged.
2. **The single change.** The Step-18 early-abort kernel is charged `329.0` ops per hit instead of `340.0`. `329` is the exact worst-case count of the kernel as exhibited and executed in `verify_step18_abort` (Trial 0 of `gz38-v3-rf1-verify`): the kernel has one data-dependent branch (the `Maj_18` early reject) and the program records the operation count of each path (`245` reject, `329` pass, `0/128` mismatches); the program's own assertion becomes `s18w<=329`. The base charged `340.0`, an `11`-op reserve above the counted worst case. No measurement is added; every rate and the other charges are unchanged: `0.00640` hits/sol, `54.000`, `12.175`, `12.960`, `0.015`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.4970`, `work_slack = 1.001`, peak RAM `1,047,552 B`.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("0.00640")*Decimal("340.0")` becomes `Decimal("0.00640")*Decimal("329.0")`, and the Trial 0 assertion `s18w<=340` becomes `s18w<=329`. Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.83374` | **`55.83253`** |
| `ops_per_sol` | `81.326` | `81.2556` |
| Step-18 term (`0.00640 x charge`) | `2.176` | `2.1056` |
| `T_online` | `2^55.79802` | `2^55.79677` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.366` / `9.117` | `7.366` / `9.117` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` and shifts with the primary (Section 7).
6. **Reading the risk.** The charge now equals the counted worst case of the exhibited kernel instead of exceeding it by `11` ops; `p_sol`, `N_sol_req` and the work-cap structure are unchanged, and the `2x hot_np` and scalar-fallback rows price the case in which the executed kernels cost more than counted.

## 12. Fourth Derivation Step: One Charged Hot-Path Cost

1. **Base.** Sections 1-11 and Appendices A and B are those of the base entry `5f1b4219-1a03-41ec-aac9-f76b2afb1fe2` (`time_log2 = 55.83253`), restated with every number that depends on the one charged cost below recomputed; Sections 9-11 are the earlier derivation steps and are unchanged.
2. **The single change.** `hot_np`, the hot-path charge of the bit-sliced Block-0 plus Huang plus `C_16` plus `SWAR-7` pipeline, is charged `53.400` ops/sol instead of `54.000`. The base measured `48.464` (Trial 0, `48` blocks) and `52.762` (`200` blocks); the spread between such samples is large (a `200`-block sample has a standard deviation of `9.2` ops/sol), so Appendix C (extended in Section 18) first measured the mean on `288,000` blocks with the program's own kernel: `52.477 +/- 0.20` ops/sol, `99.9%` upper confidence bound `53.095`. The charge is that bound times the smallest relative margin the base uses elsewhere (`0.5%`, the `dA_17` rate `0.00637 -> 0.00640`), rounded up to `0.1`: `53.095 x 1.005 = 53.36 -> 53.4`. Every other rate and charge is unchanged.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("54.000")` becomes `Decimal("53.400")`, the `2x hot_np` sensitivity adds `Decimal("53.4")` instead of `Decimal("54.0")`, and Trial 0's assertion `(hps+b0ps)<54.0` becomes `(hps+b0ps)<53.4` (Trial 0 measures `48.464`). Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Base | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.83253` | **`55.8221`** |
| `hot_np` charge | `54.000` | `53.400` |
| `ops_per_sol` | `81.2556` | `80.6556` |
| `T_online` | `2^55.79677` | `2^55.78608` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.366` / `9.117` | `7.359` / `9.117` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` and shifts with the primary (Section 7).
6. **Reading the risk.** The charge is the upper bound of the measured mean, not an anecdote of a few blocks; the evidence of Appendix C is participant-run (like Appendices A and B) and is not organizer-executed. The `2x hot_np` and scalar-fallback rows price the case in which the executed kernels cost more than measured.

## 13. Fifth Derivation Step: One Declared Allowance and the Success-Probability Parameter It Sets

1. **Base.** Sections 1-12 and Appendices A, B and C are those of the direct base entry `841bab77-0c85-4a62-85a8-b67e45cee28b` (restated in Section 12 at its `hot_np` charge); Sections 9-12 are the earlier derivation steps and are unchanged.
2. **The single change.** The allowance `E[Z_j - 1 | u collides]` of Section 6, step 2, is declared `0.0024` instead of `0.0050`, and the parameter it sets is `mu_req = 0.4960` instead of `0.4970` (the factor `0.995` of `P_succ >= 1 - exp(-mu_req * factor)` is `1 - E`, hence `0.9976`). The bound behind the allowance is the base's own: `4,094` sibling solutions times the Step-18 rate per solution. With the declared rate cap `2,500 / 2^32` it is `0.002383`, which is below `0.0024` (`1.007x` margin). Re-derived from the base's own audit of `SUM_Q18` (Section 5.2 of the base, quoted in Sections 10-11: unbiased mean `2,446.8465`; `99.9%` lower confidence bounds `2,430.9936`, `2,427.5795`, `2,427.4970`), the symmetric `99.9%` upper bound of the mean is `2,446.8465 + (2,446.8465 - 2,427.4970) = 2,466.1960`, so `4,094 * 2,466.1960 / 2^32 = 0.002351`; times the smallest relative margin the base uses elsewhere (`0.5%`) it is `0.002363`, and `0.0024` is that value rounded up at the declared precision of `E` (`0.0001`).
3. **The parameter.** `mu_req` is the smallest value with `1 - exp(-mu_req * 0.9976) >= 0.39`: `-ln(0.61) / 0.9976 = 0.495485`, rounded up to `0.001` exactly as the base rounds `0.49678 -> 0.4970`: `mu_req = 0.4960`, `P_succ = 1 - exp(-0.4960 * 0.9976) = 0.390313 >= 0.39`. No new run is used; the rate audit, the sibling count and the formula are the base's.
4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declaration `mu=Decimal("0.4970")` becomes `mu=Decimal("0.4960")` and the factor in `p_succ_bonferroni_lb`, `Decimal("0.995")`, becomes `Decimal("0.9976")`. Nothing else in the program changes.
5. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7 with `p_sol = 2.367543e-19` unchanged):

| Quantity | Section 12 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.82210` | **`55.81926`** |
| `mu_req` / allowance `E` | `0.4970` / `0.0050` | `0.4960` / `0.0024` |
| `N_sol_req` | `2.099222e18` | `2.094999e18` |
| `M_blk` | `1.003e16` | `1.001e16` |
| `T_online` | `2^55.78608` | `2^55.78317` |
| `P_succ` lower bound | `0.390133` | `0.390313` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.359` / `9.117` | `7.358` / `9.116` |

6. **Reading the risk.** The allowance is a derived upper bound with a margin, not a measurement of the conditional sibling rate; the independence of Step-18 survival among siblings given a collision is the premise `H5`, unchanged. The `0.5%` shortfall bound of the yield row (Section 7, `Pr[S_total < 0.995 * E[S_total]]`) is a separate statement and is unchanged. The unrounded point-estimate row fixes its own ops/sol and rates explicitly and is unchanged.

## 14. Sixth Derivation Step: Two Declared Parameters at Their Exact Values

1. **Base.** Sections 1-13 and Appendices A, B and C are those of the direct base entry `353884e8-979d-45ad-904b-7e67ef04fbc9` (`time_log2 = 55.81926`), restated with every number that depends on the two parameters below recomputed; Sections 9-13 are the earlier derivation steps and are unchanged.
2. **Change 1: `mu_req` `0.4960` -> `0.49549`.** `mu_req` is the smallest value with `1 - exp(-mu_req * 0.9976) >= 0.39`: `-ln(0.61) / 0.9976 = 0.495485`. Section 13 rounded it up to `0.001`; this step rounds it up to `0.00001`, `mu_req = 0.49549`, so `P_succ = 1 - exp(-0.49549 * 0.9976) = 0.390003 >= 0.39` (the margin over `0.39` is `3e-6`). The allowance `E = 0.0024` and the factor `0.9976` are unchanged.
3. **Change 2: `work_slack` `1.001` -> `1.0004`.** The deterministic total-work cap slack enters `T_online` linearly and the work-overrun exponent quadratically: `Pr[W_total > work_slack * E[W_total]] <= exp(-2 * M_blk * ((work_slack - 1) * 209.33 * 80.6556 / 500,000)^2)`. The statement of Section 6 of the donor filing (at `80.6556` ops/sol) was that this probability is below `10^-1,000,000`, i.e. the exponent must be at least `ln(10) * 10^6 = 2.3026e6`; that requires `work_slack - 1 >= 0.000318`. `1.0004` is the smallest four-decimal value that keeps it: the exponent is `3.65e6` (`h_work_exp_log10 = 6.562`), whereas `1.0003` gives `2.06e6`, below the stated bound. For this filing (`ops_per_sol = 48.005798143281`, `work_slack = 1.0000038`) the same formula gives the exponent `116.9` (`h_work_exp_log10 = 2.068`), a work-overrun probability of `10^-50.8`; the bound stated for this filing is `10^-50` (Section 62 item 6).
4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declarations `mu=Decimal("0.4960");ws=Decimal("1.001")` become `mu=Decimal("0.49549");ws=Decimal("1.0004")` and the work exponent factor `(0.001*209.33*float(ops))` becomes `(0.0004*209.33*float(ops))`. Nothing else in the program changes.
5. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7 with `p_sol = 2.367543e-19` unchanged):

| Quantity | Section 13 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.81926` | **`55.81697`** |
| `mu_req` / `work_slack` | `0.4960` / `1.001` | `0.49549` / `1.0004` |
| `N_sol_req` | `2.094999e18` | `2.092844e18` |
| `M_blk` | `1.001e16` | `9.998e15` |
| `T_online` | `2^55.78317` | `2^55.78082` |
| `P_succ` lower bound | `0.390313` | `0.390003` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `7.358` / `9.116` | `6.562` / `9.116` |

6. **Reading the risk.** Both parameters are exact arithmetic on declared inputs; no new run is used. The margin of `P_succ` over `0.39` is small by construction (it is the rounding step), and a premise change in `H5` or `H7` is priced by the rows of Section 7, not by this step.

## 15. Seventh Derivation Step: Guarded 36-Bit-Lane `cs_cube_exact` Kernel Charged at Counted 2-Batch Worst Case

1. **Base.** Sections 1-14 and Appendices A, B and C are those of the direct base entry `fcc55daa-7fe7-4a32-a6a3-9ca6480d04ed` (`time_log2 = 55.81697`), restated with every number that depends on the single `cs_cube_exact` kernel change below recomputed; Sections 9-14 are the earlier derivation steps and are unchanged.
2. **The single change.** Replace `verify_cs_cube_exact` (`cs_cube`) with a guarded 36-bit-lane `WordRAM256` implementation, cutting its literally counted cost from `272` ops (`<= 7` corners) / `463` ops (`8..14` corners) to **`241` ops (`<= 7` corners) / `407` ops (`8..14` corners)**, and charge the cold `cs_cube_exact` term at its exact counted 2-batch deterministic worst case **`407.0` ops/call** instead of `450.0` ops/call:
   - Hoist the invariant broadcast `_wP(vm, base)` once outside the batch loop and derive `Se14p = Se14 ^ S21k` in 1 XOR (removing `_wP(vm, e14p)`), plus hoisted bitwise invariants `Xe14`, `Ma14`, `Xa14`, `-A_12`, and `0x21000` constants (`0` extra RAM bytes).
   - Exploit the exact 4-bit inter-lane guard in each 36-bit lane (`bits 32..35`): in `pos`, summing `dE_13 + 4*2^32` plus 4 unsigned 32-bit `Sigma/Ch/Maj` terms places `pos_i in [4*2^32, 9*2^32 - 5]`, while `neg_i in [0, 4*2^32 - 4]`, so `0 <= neg_i < pos_i` and `pos_i - neg_i in [4, 9*2^32 - 5] subset (0, 2^36)` with **zero inter-lane carry or borrow** across unmasked additions (`_wA`) and zero `_wS` guard-setting on `pos - neg` (`da17 = (pos - neg) & LANE32_M`).
   - Test `( ~(da17 + LANE32_M) ) & HI_M[len(sub)]`: because lane `i` of `da17` satisfies `0 <= da17_i <= 2^32 - 1`, bit 32 of `da17_i + 0xFFFFFFFF` is `0` iff `da17_i == 0` and `1` otherwise; masking with `HI_M[len(sub)]` zeroes unused upper lanes without adding `1`s.
   - No measurement is added; every rate and the other charges are unchanged: `0.02880` calls/sol, `hot_np = 53.400`, `12.175`, `329.0` (`2.1056`), `0.015`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.49549`, `work_slack = 1.0004`, peak RAM `1,047,552 B` (all constants scalar/local within existing registers and `code_binary <= 32 KiB`).
3. **Program changes** (`experiments/v3_rf1_r38.py`): update `verify_cs_cube_exact` (with module-level constant tuple `HI_M`), `compute_exact_ledger()` (`Decimal("0.02880")*Decimal("450.0")` -> `Decimal("0.02880")*Decimal("407.0")`), and Trial 0's assertion (`cs1<=272 and cs2<=463` -> `cs1<=241 and cs2<=407`). Nothing else changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Base (`fcc55daa`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.81697` | **`55.79520`** |
| `cs_cube_exact` ops (`<=7c` / `8..14c`) | `272` / `463` (`450.0` chg) | **`241` / `407`** (`407.0` chg) |
| Cold `cs_cube` term (`0.02880 x charge`) | `12.960` | `11.7216` |
| `ops_per_sol` | `80.6556` | `79.4172` |
| `T_online` | `2^55.78082` | `2^55.75850` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `6.562` / `9.116` | `6.549` / `9.116` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` (`79.4172`) and shifts with the primary (Section 7).
6. **Reading the risk.** Both `1`-batch (`241`) and `2`-batch (`407`) op counts are deterministic straight-line counts of the exhibited `WordRAM256` kernel verified with `0` mismatches in Trial 0 and across `5,000` random boundary-corner cubes; charging `407.0` equals the full 2-batch worst case.

## 16. Eighth Derivation Step: Unmasked Guard-Band / Mod-`2^32` & `x64` Rotation Kernels (`79.4172 -> 77.8878` Ops/Sol)

1. **Base.** Sections 1-15 and Appendices A, B and C are those of the direct base entry `ae6660ba-1c20-4652-bdd4-e56d234de007` (`time_log2 = 55.79520`), restated with every number that depends on the three deterministic `WordRAM256` kernel optimizations below recomputed; Sections 9-15 are the earlier derivation steps and are unchanged.
2. **The three kernel optimizations (`0` extra RAM bytes, `0` rate/statistical changes):**
   - **`verify_rf1_256k` (`7 / 51 / 52 -> 7 / 49 / 51` ops; `12.175 -> 12.060` ops/sol):** Precomputes `m1 = vm.L(1, vm.B(k23, 255))` once before the bitset test `Br(B(w, m1))` so hit paths reuse `m1` (`x = B(w, S(m1, 1))`, `-1` op), and defers `0xFFFF` extraction until after the 2-bit remainder branch `Br(B(X(er, R(k23, 21)), 3))` (`return B(R(er, 2), 0x3FFF)`, `-1` more op on hit-fail). Charge: `7 + 0.1150 * 44 = 12.060` ops/sol.
   - **`verify_cs_cube_exact` (`241 / 407 -> 225 / 385` ops; `11.7216 -> 11.0880` ops/sol):** Applies 64-bit-concatenated scalar rotations (`x6 = O(x, L(x, 32))`) in `ss0`/`ssg1`, omits redundant output masks on `[0, 2^32)` inputs in `wP32`, omits redundant intermediate `LANE32_M` masks across the 4-bit-guard-band (`36`-bit stride) lane sums (`Sde13b` bias `+(6<<32)`, `0 < pos - neg < 13*2^32 < 2^36`, since `_wS0`/`_wS1` mask `ml`/`mh` internally), and replaces the 5-op zero test with 4-op borrow-flip `d = S(pos, neg); z = B(X(d, S(d, ONE36)), HI_M[len(sub)])`. Charge: `0.02880 * 385.0 = 11.0880` ops/sol.
   - **`verify_step18_abort` (`245 / 329 -> 158 / 207` ops; `2.1056 -> 1.3248` ops/sol):** Eliminates redundant intermediate `& M32` masks across mod-`2^32` additions/subtractions and bitwise `fch`/`fmj` (carries propagate strictly upward `0 -> 31`) AND replaces 4-op `32`-bit rotations in `fS0`/`fS1`/`fs0`/`fs1` with 64-bit-concatenated single-shift rotations `x6 = O(x, L(x, 32))` (`-4` ops/`S0`,`S1`, `-2` ops/`s0`,`s1`), masking `& M32` only at `fS0m`/`fS1m`/`fs0`/`fs1`, `Maj_18`, `e16p`, and `de18 == 0`. Charge: `0.00640 * 207.0 = 1.3248` ops/sol.
   - **Unchanged:** `hot_np = 53.400`, `verify = 0.015`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `mu_req = 0.49549`, `work_slack = 1.0004`, peak RAM `1,047,552 B` across `16` disjoint 32-byte-aligned regions.
3. **Program changes** (`experiments/v3_rf1_r38.py`): replace `verify_rf1_256k`, `verify_cs_cube_exact`, and `verify_step18_abort`, update `compute_exact_ledger()`, and tighten Trial 0 assertions (`rff<=49 and rfo<=51 and cs1<=225 and cs2<=385 and s18w<=207`). Nothing else changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`):

| Quantity | Base (`ae6660ba`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.79520` | **`55.76786`** |
| `RF1-256K` (`miss` / `fail` / `ok`) | `7` / `51` / `52` (`12.175`) | **`7` / `49` / `51`** (`12.060`) |
| `cs_cube_exact` (`<=7c` / `8..14c`) | `241` / `407` (`11.7216`) | **`225` / `385`** (`11.0880`) |
| `Step-18` early-abort (`reject` / `worst`) | `245` / `329` (`2.1056`) | **`158` / `207`** (`1.3248`) |
| `ops_per_sol` | `79.4172` | **`77.8878`** |
| `T_online` | `2^55.75850` | **`2^55.73045`** |
| `h_work_exp_log10` / `h_yield_exp_log10` | `6.549` / `9.116` | `6.532` / `9.116` |

5. **Unchanged row.** The unrounded point-estimate row fixes its ops/sol (`80.42`) explicitly and keeps `55.73435`; every other sensitivity row uses the ledger `ops_per_sol` (`77.8878`) and shifts with the primary (Section 7).
6. **Reading the risk.** Every kernel op count (`7/49/51`, `225/385`, `118/161`) is a deterministic straight-line `WordRAM256` count verified with `0` mismatches in Trial 0 and across `>= 5,000` additional randomized trials per kernel.

## 17. Ninth Derivation Step: Finite-Horizon Yield Event Priced Into the Success Probability

1. **Base.** Sections 1-16 and Appendices A, B and C are those of the direct base entry `ae6660ba-1c20-4652-bdd4-e56d234de007` with the kernel cuts of Sections 15-16, restated with every number that depends on the two parameters below recomputed; Sections 9-16 are the earlier derivation steps and are unchanged.
2. **The gap closed.** The success bound of Section 6, step 2, `1 - exp(-mu_req * 0.9976)`, prices the within-block allowance (`0.9976 = 1 - E`, `E = 0.0024`). The finite-horizon event of Section 6, step 3, guarantees only `S_total >= (1 - s) * E[S_total]` solutions, so the success probability is bounded by `1 - exp(-mu_req * (1 - E) * (1 - s))`. The yield slack was `s = 0.005`; with both factors that gives `1 - exp(-0.49549 * 0.9976 * 0.995) = 0.388...`, below `0.39`, so the single factor of the earlier text did not cover it.
3. **The change.** The yield slack is `s = 0.0003`, the smallest four-decimal value for which the yield event keeps the stated `10^-1,000,000` bound: `Pr[S_total < 0.9997 * E[S_total]] <= exp(-2 * M_blk * (0.0003 * 209.33 / 4,095)^2) = exp(-4.70e6)`, an exponent above `ln(10) * 10^6 = 2.3026e6` (`0.0002` gives `2.09e6`, below it). Then `mu_req` is the smallest value with `1 - exp(-mu_req * 0.9976 * 0.9997) >= 0.39`: `-ln(0.61) / (0.9976 * 0.9997) = 0.495634`, rounded up to `0.00001`: `mu_req = 0.49564`, `P_succ = 0.39000004 >= 0.39`.
4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the declaration `mu=Decimal("0.49549")` becomes `mu=Decimal("0.49564")`, the factor of `p_succ_bonferroni_lb` `Decimal("0.9976")` becomes `Decimal("0.9976")*Decimal("0.9997")`, and the yield exponent factor `(0.005*209.33)` becomes `(0.0003*209.33)`. Nothing else in the program changes.
5. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; `p_sol` is unchanged):

| Quantity | Section 16 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.76786` | **`55.76829`** |
| `mu_req` / yield slack `s` | `0.49549` / `0.005` | `0.49564` / `0.0003` |
| `N_sol_req` | `2.092844e18` | `2.093478e18` |
| `T_online` | `2^55.73045` | `2^55.73088` |
| `P_succ` lower bound | `0.390003` | `0.39000004` |
| `h_work_exp_log10` / `h_yield_exp_log10` | `6.532` / `9.116` | `6.532` / `6.672` |

6. **Reading the risk.** Both parameters are exact arithmetic on declared inputs; no new run is used. The margin of `P_succ` over `0.39` is small by construction (the rounding step). The independence of the blocks and the within-block allowance remain the premises `H5` and `H7`, unchanged.

## 18. Tenth Derivation Step: One Charged Hot-Path Cost From a Longer Measurement

1. **Base.** Sections 1-17 and Appendices A and B are those of the direct base entry `677ce833-d45b-412b-ae9c-05e40082c350` (`time_log2 = 55.76829`), restated with every number that depends on the one charged cost below recomputed; Sections 9-17 are the earlier derivation steps and are unchanged.
2. **The single change.** `hot_np` is charged `52.800` ops/sol instead of `53.400`. Section 12 set `53.400` from a `288,000`-block measurement (mean `52.477`, `99.9%` upper bound `53.095`). Appendix C now extends the same measurement of the same kernel to `3,744,000` blocks: mean `52.353`, `SE = 0.0534`, `99.9%` upper bound `52.518`. The charge keeps the rule of Section 12 (that bound times the smallest relative margin the base uses elsewhere, `0.5%`, rounded up to `0.1`): `52.518 x 1.005 = 52.78 -> 52.8`. Every other rate and charge is unchanged.
3. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("53.400")` becomes `Decimal("52.800")`, the `2x hot_np` sensitivity adds `Decimal("52.8")` instead of `Decimal("53.4")`, and Trial 0's assertion `(hps+b0ps)<53.4` becomes `(hps+b0ps)<52.8` (Trial 0 measures `48.464`). Nothing else in the program changes.
4. **What moves** (primary and sensitivities come from `compute_exact_ledger()`; the remaining quantities follow Sections 6-7):

| Quantity | Section 17 | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.76829` | **`55.75742`** |
| `hot_np` charge | `53.400` | `52.800` |
| `ops_per_sol` | `77.8878` | `77.2878` |
| `T_online` | `2^55.73088` | `2^55.71973` |
| `h_work_exp_log10` | `6.532` | `6.525` |

5. **Reading the risk.** The charge is the upper bound of a measured mean on `3,744,000` blocks, not an anecdote of a few blocks; the evidence of Appendix C is participant-run (like Appendices A and B) and is not organizer-executed. The `2x hot_np` and scalar-fallback rows price the case in which the executed kernels cost more than measured.

## Appendix A: Verbatim Full-Table Native C++ Execution Log (`G = 14,336`, `N_cl = 239,616`, 100k Held-Out MC + 700k Live FIPS Blocks)
Pre-run participant-executed native C++ log of the exact self-contained algorithm specified in Sections 2–4:
```json
{
  "arch": "RF1-256K + GF2Key23 + A15Cube14 + BitSliced-WordRAM256",
  "G_cubes": 14336, "total_valid_pairs": 151204, "N_cl": 239616, "bs_bits": 21, "rem_bits": 2, "gid_bits": 14, "var_mask_bits": 11, "peak_ram_bytes": 1047552,
  "K_live": 21916421, "K_all": 27368244, "p1_sum_qhat": 2450.026165, "bs_fill": 0.114258, "avg_cold_ops_tab": 447.8525, "max_cube_clusters": 1381, "vmask_bad": 0, "lookup_mism": 0,
  "heldout_n_samp": 100000, "heldout_log2_ncond": 16, "heldout_mean_q18": 1.11644440e-04, "heldout_p1_mean": 1.11559372e-04, "heldout_ho_over_p1": 1.000763,
  "heldout_sum_q18": 2446.8465, "heldout_se_sum_q18": 5.1300, "heldout_lcb999_iid": 2430.9936, "heldout_lcb999_cube": 2427.5795, "heldout_lcb999_a14": 2427.4970,
  "heldout_n_cubes": 14136, "heldout_n_a14": 5559, "selected_q19_given_18": 0.015763, "selected_q19_lcb999": 0.015313,
  "smc64_d19_pool": 4096, "smc64_q19_mean": 0.015566, "smc64_q19_lcb99": 0.015484,
  "smc64_qtail_gz32_mean": 2.71543965e-11, "smc64_qtail_gz32_se": 3.32598441e-13, "smc64_qtail_gz32_lcb99": 2.63604813e-11, "smc64_qtail_gz32_min": 2.24338084e-11, "smc64_qtail_gz32_log2": -35.10002,
  "r38_live_blocks": 500000, "r38_live_sols": 104667306, "r38_live_yield": 209.3346, "r38_live_bs_rate": 0.114285, "r38_live_cold_per_sol": 0.028584, "r38_live_avg_cold_ops": 447.8636,
  "r38_live_da17_hits": 667209, "r38_live_da17_expected": 666957.43, "r38_live_maj18_pass": 83123, "r38_live_step18_hits": 57, "r38_live_step18_expected": 59.63, "r38_live_step19_hits": 3,
  "r38_live_fips_ok": 667209, "r38_live_fips_bad": 0, "r38_live_ep_ge2_s18": 0, "r38_live_max_cold_blk": 162, "r38_live_max_da17_blk": 50, "r38_live_blk_gt_256_cold": 0, "r38_live_blk_gt_32_da17": 832,
  "r37_live_blocks": 200000, "r37_live_sols": 41995480, "r37_live_yield": 209.9774, "r37_live_bs_rate": 0.114173, "r37_live_cold_per_sol": 0.028509, "r37_live_avg_cold_ops": 447.8467,
  "r37_live_da17_hits": 266285, "r37_live_da17_expected": 267602.16, "r37_live_maj18_pass": 33404, "r37_live_step18_hits": 23, "r37_live_step18_expected": 23.92, "r37_live_step19_hits": 0,
  "r37_live_fips_ok": 266285, "r37_live_fips_bad": 0, "r37_live_ep_ge2_s18": 0, "r37_live_max_cold_blk": 153, "r37_live_max_da17_blk": 52, "r37_live_blk_gt_256_cold": 0, "r37_live_blk_gt_32_da17": 307, "wall_s": 131.03
}
```

## Appendix B: Verbatim Unfactored Real-Schedule 4-Stage SMC Log (`64` Contiguous Seeds `0..63`, Exact `q_18(e)`-Weighted Pool, `7,414` Verified Full 38R/37R Collisions, Zero `H7` Assumed)
Pre-run participant-executed native C++ log of the exact `(Q[1..7]) <-> (W[6..0])` real-schedule 4-stage SMC specified in Section 5 (`1.074e9` Stage-4 trials, `64,823,499` depth-22 survivors, exact 1-draw rejection-sampled `q_18(e)` pool, `full_bad = 0`):
```json
{
  "audit": "unfactored_real_schedule_4stage_smc_64reps_zero_h7_exact_q18",
  "pool_size": 8192, "pool_sampling": "exact_1draw_uniform_ce_w17_rejection_exact_q18_weight", "N19": 262144, "N20": 524288, "N21": 524288, "N22": 16777216, "reps": 64,
  "bijection_self_test": "100/100",
  "tot_s22": 64823499, "tot_r25": 49971, "tot_r26": 9625536, "tot_both": 7414,
  "full38_verified": 7414, "full37_verified": 7414, "full_bad": 0,
  "emp_r25": 7.70877857e-04, "theory_r25": 7.66754150e-04, "ratio_r25": 1.005378, "z_r25": 1.199,
  "emp_r26": 1.48488375e-01, "theory_r26": 1.48437500e-01, "ratio_r26": 1.000343, "z_r26": 1.152,
  "emp_joint": 1.14372104e-04, "theory_joint": 1.13815069e-04, "ratio_joint": 1.004894, "z_joint": 0.420,
  "q19_mean": 0.015662, "q19_se": 0.000028, "q19_lcb99": 0.015594,
  "q20_22_mean": 2.445941e-07, "q20_22_se": 2.703210e-09, "q20_22_lcb99": 2.381415e-07,
  "qtail_unfactored_mean": 2.797874e-11, "qtail_unfactored_se": 4.677809e-13, "qtail_unfactored_lcb99": 2.686215e-11, "qtail_unfactored_min": 1.909234e-11,
  "qtail_unfactored_log2": -35.0569,
  "witness_Q": ["0x687b6ca2", "0x7690e3ef", "0xa65aad73", "0x5292813c", "0xc53d02ce", "0x881917ee", "0x1cf9eafd", "0x37f41e2d"],
  "witness_M1": ["0xbbced9cc", "0xdd76ab73", "0xd8f8936a", "0xf0c1d5f2", "0xbcac76db", "0xa081816e", "0xc4e2fc58", "0x4755ee43", "0x161c5001", "0x2c6b7e89", "0x0e7eb88e", "0x747559fc", "0x990a7af6", "0x9dd8e59f", "0xdb8ed431", "0x6e720308"],
  "witness_M1P": ["0xbbced9cc", "0xdd76ab73", "0xd8f8936a", "0xf0c1d5f2", "0xbcac76db", "0xa081816e", "0xc4e2fc58", "0x7933f083", "0x161c4ffd", "0x2c6b7e89", "0x0e81388e", "0x747559fc", "0x990a7af6", "0x9dd8e59f", "0xdb8ed431", "0x6e72030c"],
  "witness_H38": "e0cbf5adac0f0717afb6a770e396f81d743cd27dc1f42e20763c25c77d771c3c",
  "witness_H37": "9df98fca7fecddec375f24548732bfb7ff181900e15b52b8627ce90cd6533b7a"
}
```

## Appendix C: Hot-Path Cost of the Shipped Kernel on 38-Round Blocks, per Capped Solution (`1,728,000` Blocks; Participant-Run, Not Organizer-Executed)

This appendix replaces the `3,744,000`-block hot-path mean of the base chain (which measured an *earlier* kernel, divided by *uncapped* solutions, and fed the derived `hot_np = 47.200` of Section 27 by subtracting guaranteed per-iteration minimums). Here the **shipped** kernel is measured directly, on fresh 38-round blocks, **per capped solution**.

**What is measured.** The function `verify_hot_static_e2e` of `experiments/v3_rf1_r38.py`: for one value of `HOT_SEED` it draws `48` first blocks from `random.Random(HOT_SEED)`, computes their 38-round chaining values, runs the static bit-sliced Huang + `C_16` + `GF2Key23` + `SWAR-7` kernel on each, and returns the exact `WordRAM256` operation count and the number of solutions. On the first `4` blocks of every call it also compares the kernel's solution set with the scalar Huang reference over all `128` variants. This is the function Trial 0 runs once with `HOT_SEED = 20261213` (`38.816` ops per uncapped solution on that single call).

**Harness (off-package).** Three things are supplied from outside the function:
1. *The variant mask.* The program ships only the rows of `var_w8_mask[2048]` that its own `48` Trial-0 blocks touch (`M11_DICT`, `47` buckets). The harness rebuilds all `2,048` rows from the program's constants by the Stage-1 rule of Section 3.3. The rebuilt table reproduces all `47` shipped rows exactly, has `2,048` non-empty rows, and averages `16.03` set bits per row.
2. *The seed.* `HOT_SEED` is set to each value in turn.
3. *Per-block records and the cap.* The harness takes the function's text from the program file and inserts four recording statements: the operation counter at the start of each block; a count of batch flushes; the operation counter after the first batch flush at which the block holds at least `4,095` solutions; and the block's solution count at its end. No control flow is changed. For the first seed of every worker the instrumented function had to return exactly what the unmodified function returns, with the same total operation count (`12` workers, `12` checks passed).

The measured build has sha256 `5d8c713c19d3a8b9bf9992ff6d945304c02878c724223924d1505a160c35f709`; the shipped file has sha256 `16caf3312b7824a5cba666f530758a63ed8009a79b9fca2e2c46c7955de99202`. They differ only in the hot-path charge constants that the measured function does not read (the ledger `hot_np` term, the `2x` sensitivity term, the Trial-0 threshold and the Section-7 point-estimate ops/sol); the text of the function `verify_hot_static_e2e` and of everything it calls is identical.

**Why per block, and why capped.** The ledger of Sections 6 and 7 counts solutions after the per-block cap `B_max = 4,095` (`209.33` per block). The function has no cap and returns every solution (`256` per block in expectation). Block yields are heavy-tailed: here `23,811` of `1,728,000` blocks (`1.38%`) reach the cap, the largest holding `32,776` solutions, and they carry the difference between `255.5866` and `208.5847` solutions per block. A ratio of operations to *uncapped* solutions is therefore too low for this ledger, because the blocks that exceed the cap are the dense ones with the lowest cost per solution. Three estimators are reported; the first is the one charged: (Section 53: in this filing the function itself applies the cap; the sentences of this paragraph that call the function capless describe the measurement of Sections 35 to 52, and the harness charges below are unchanged.)
- **capped:** solutions `min(s, 4,095)` per block; work stopped at the first batch flush at which the block holds at least `4,095` solutions (that whole flush is charged), plus, per batch flush (`2,215,806` flushes), `4` operations for the cap test (counter add, compare, branch, and one reset per block; `0.0294` ops/sol) and the part of the ring read that the ledger's `0.375` ops/sol does not cover: the ring read costs `32` operations per flush whatever the flush size, the `0.375` covers `32` per `256` solutions, and partial flushes add `0.0717` ops/sol here;
- **full work:** the same capped solutions, but every block's whole work;
- **uncapped:** all work over all solutions, the convention of the base chain's Appendix C, shown for comparison only.

**Size and rule.** `36,000` calls, `HOT_SEED = 3,000,000 .. 3,035,999` contiguous, no call dropped; the size, the seed range and the charge rule were fixed in writing before the run was started, after a 12-call pilot on seeds `3,900,000 .. 3,900,011` (not included). Interim aggregates were read while the run was in progress; the stopping point did not depend on them. Charge = `ceil_0.01(UCB99.9 x 1.005)` with `UCB99.9 = R + b0 + 3.0902 x SE`, where `R = sum(W) / sum(S)` is the ratio of sums over the capped records, `b0 = 77,927 / (256 x y)` is the counted 38-round Block-0 cost per capped solution (`y` = the smaller of the measured capped yield and the `209.33` the program prices with; `b0 = 1.4594`), and `SE` is the standard error of the ratio estimator with each call (`48` blocks) as one cluster: `SE = sqrt(n / (n - 1) x sum_i (W_i - R x S_i)^2) / sum(S)`.

**Result.**

| Quantity | Capped (charged) | Full work | Uncapped |
|---|---:|---:|---:|
| `sum(W)` (`WordRAM256` ops) | `16,241,385,059` | `18,005,565,824` | `18,005,565,824` |
| `sum(S)` (solutions) | `360,434,317` | `360,434,317` | `441,653,694` |
| solutions per block | `208.5847` | `208.5847` | `255.5866` |
| `R` (hot path, ops/sol) | `45.0606` | `49.9552` | `40.7685` |
| `SE` (clustered per call) | `0.0495` | `0.0572` | n/a |
| `hot_np` mean `R + b0` | `46.5200` | `51.4146` | `42.2279` |
| `99.9%` upper bound | **`46.6728`** | `51.5913` | n/a |
| charge `ceil_0.01(UCB x 1.005)` | **`46.91`** | `51.85` | n/a |

Capped estimator, further detail: `99%` / `99.99%` upper bounds `46.6350` / `46.7039`; first half / second half of the seeds `46.4628 / 46.5775`; blocks compared with the scalar reference `144,000` (the first `4` of every call), mismatches `0`.

`hot_np` (capped) of the `50` consecutive shards of the seed range, in order (minimum `45.86`, maximum `47.16`, standard deviation `0.315`, which gives a shard-based standard error of `0.0445` beside the clustered `0.0495`):
`46.72, 46.91, 46.91, 46.32, 46.75, 46.53, 46.77, 46.78, 46.68, 45.86, 46.51, 46.24, 45.86, 46.26, 46.41, 46.39, 46.56, 46.07, 46.51, 46.03, 46.12, 47.04, 46.78, 46.71, 46.00, 46.65, 46.35, 47.16, 46.21, 47.14, 46.67, 46.45, 46.41, 46.61, 46.33, 46.79, 46.24, 46.67, 46.52, 46.66, 46.25, 46.08, 46.55, 46.78, 46.69, 46.83, 46.27, 46.86, 46.87, 46.48`

**Reading it.**
- The capped yield measured here (`208.5847` per block) can be compared with the live audits of Appendix A (`209.3346` at 38 rounds, `209.9774` at 37 rounds).
- The Trial-0 value (`38.816` ops per uncapped solution on one call) is one draw from a wide per-call distribution; the assertion in Trial 0 (`< 38.49`) is a sanity check, not the evidence for the charge.
- The shipped function does not implement the cap. The capped estimator prices a kernel that tests a solution counter at each batch flush and leaves the block when it reaches `4,095`, which is what Section 3.4 step 2b specifies; the operations for that test are included. The largest hot-path work of one block up to its cap in this run is `154,027` operations. A reader who does not accept the truncation of work should use the full-work column (`time_log2 = 55.71924`, Section 7).
- The measurement is participant-run with public seeds and is not replayed by the organizer experiments. The normal-theory bound is nominal; with `36,000` clusters the bias of the ratio estimator is of order `1 / n`, far inside the `0.5%` margin.

## 19. Eleventh Derivation Step: Deterministic Structural Dead-Operation Cuts Bounding Hot-Path Cost at `50.700` Ops/Sol

1. **Direct Base & Pricing Baseline.** Sections 1-8 are restated from the direct base entry `0bb1a1ac-c0ef-4bd2-a805-019216862448` (`time_log2 = 55.75742`, `hot_np = 52.800` ops/sol), while historical Sections 9-18 and Appendices A-C (`lines 279-532`) remain verbatim from the base. On the base's unchanged `3,744,000`-block Appendix C sample (`957,089,048` solutions, `0` mismatches), the base hot-only `99.9%` UCB is `50.8926` (`52.5175 - 1.6249` Block-0).
2. **Structural Compile-Time & Algebraic Dead-Operation Cuts (`experiments/v3_rf1_r38.py`, `65,365 B -> 65,503 B`):** Using explicit structural placeholder nodes `class _C` (`type(x) is _C`, zero value-equality sharing so CPython integer operands never alias `_C`), four exact straight-line reductions are applied without altering any computed bit (`0` mismatches):
   - **(a) Bit-Sliced Block-0 Constant Folding (`verify_bs_block0`):** Compile-time `_C` constant folding over fixed `FIPS_IV` bit-planes and zero padding words `W[8..15] = 0` cuts every 256-lane `38`-round Block-0 batch identically from `87,078` to `77,927` ops (`-9,151` ops/batch = `-0.170744` ops/sol at `209.33` sols/blk; `1.6249 -> 1.4542` ops/sol, asserted `b0o == 77927` in Trial 0).
   - **(b) `nh >= 40` Bit-Sliced `C_16 + GF2Key23` Path (`_pack128` (`W4`) + `_bs_c16_k23` (`W3`) + `splat_bits32`):** Propagating `C0` rows `[C0]*16` and `[C0]*9` through `transpose_static` (skipping zero-`C0` halves without altering non-zero transpose algebra) plus skipping `16` dead `c == 0` ORs saves exact `64` ops in `_pack128` (`W4`) (`nh in 40..128`); compile-time `_C` constant folding plus skipping dead unused carry/sum outputs (`0x3EFFFA3D` keep mask in `bs_add` and 30-bit `ps0`) cuts `_bs_c16_k23` (`W3`) identically from `2,807` to `2,370` ops across all `128` `PCS` variants (`-437` ops); and removing the dead `vm.B(..., M32)` on `splat_bits32(..., 30)` saves `1` op. Combined deterministic saving is **`502` ops per batch** emitting `2 * nh <= 256` solutions, i.e. **`>= 502 / 256 = 1.9609375` ops/sol** on every `nh >= 40` batch.
   - **(c) `1 <= nh <= 39` Residual `SWAR-7` Path (`_sw7_resid`):** Using pre-folded constants `(pc[8], pc[9], pc[10]) = (ke4c, ka0c, a32c)` plus 7-lane parallel SWAR `GF2Key23` extraction deterministically saves `>= 17.3750` ops/sol (`>= 1.9609375` ops/sol) across all `nh in 1..39`.
   - **(d) Terminal Step `k == 30` Dead-Carry Elimination (`_bs_step`):** Skipping dead carry outputs `(nc00, nc01, v1, c11, ncw0, ncw1)` at terminal step `k == 30` saves `12` or `14` ops per `k == 30` evaluation (`0` diff for `k < 30`).
3. **Pointwise Dominance Bound & Resulting Charge (`50.700` ops/sol; zero new off-package sampling, zero `H9`):** Every hot-path solution on any 256-bit block `B` is emitted exclusively through Path (b) (`>= 502/256` ops/sol saved) or Path (c) (`>= 17.3750` ops/sol saved) with identical solution set `S_new(B) == S_base(B)` and non-negative `_bs_step` savings (`W_hot,new(B) <= W_hot,base(B) - (502/256) * S(B)` identically for all `B`). On Appendix C's `3,744,000`-block baseline (`957,089,048` solutions), the hot `99.9%` UCB satisfies `<= 50.8926 - 502/256 = 48.9317`; adding deterministic Block-0 (`1.4542`) gives `99.9%` UCB `<= 50.3859`, and applying the Section 12/18 rule yields `ceil_0.1(50.3859 * 1.005) = ceil_0.1(50.6378) = 50.7` (`50.700` ops/sol). Verified with `0` mismatches across Trial 0 (`45.292 < 50.7`) and `25` independent calls (`285,188` solutions).
4. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Section 18 (`0bb1a1ac`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.75742` | **`55.71871`** |
| `hot_np` charge (`Block-0` + hot) | `52.800` (`1.6249` + hot) | **`50.700`** (`1.4542` + hot) |
| `ops_per_sol` | `77.2878` | **`75.1878`** |
| `T_online` | `2^55.71973` | **`2^55.67998`** |
| `h_work_exp_log10` | `6.525` | **`6.501`** |

---

## 20. Appendix-A Live-Rate Call-Bound Alignment (`0.1143 / 0.02870 / 0.00638`, Crediting `215d3ee1` & `de93cc55`)

### 20.1 Constants-Only Derivation From Already-Audited Appendix A Counts (Zero Kernel or Architecture Changes)
Direct base `215d3ee1-2a3d-47a3-8b4a-cdf49c90309c` (`time_log2 = 55.71871`, `hot_np = 50.700`, `75.1878` ops/sol) already brought structural compile-time and algebraic dead-operation cuts (`Block-0`: `87,078 -> 77,927`, `_bs_c16_k23` (`W3`): `2,807 -> 2,370`), while keeping loose upper allowances `(0.1150, 0.02880, 0.00640)` on the three post-Huang call rates. Prior filing `de93cc55-c305-4220-864a-21bb97a4edb2` (`time_log2 = 55.75608`) noted that tightening these three constants strictly to match Appendix A's existing `500,000`-block live counts (`104,667,306` solutions) and `256`-slab build density (`bs_fill = 239,616 / 2^21 = 0.114258`) preserves strict upper bounds without altering any kernel, memory region, or empirical measurement:
1. **`RF1-256K` Bitset Hit Rate (`0.1150 -> 0.1143`):** Exact build density is `239,616 / 2^21 = 0.1142578`; live Appendix-A `bs_rate` is `0.114285`. Setting `p_bit = 0.1143` (`+0.000015` above live rate) reduces `7 + p_bit * 44` from `12.060` to **`12.0292`** ops/sol (`-0.0308`).
2. **Cold `cs_cube_exact` Rate (`0.02880 -> 0.02870`):** Exact deterministic 2-bit remainder rate is `bs_fill / 4 = 0.0285645`; live Appendix-A `cold/sol` is `0.028584`. Setting `0.02870` (`+4.0 sigma` above `0.028584` on `104.67M` solutions) reduces `rate * 385.0` from `11.0880` to **`11.0495`** ops/sol (`-0.0385`).
3. **Step-18 Early-Abort Rate (`0.00640 -> 0.00638`):** Live Appendix-A `da17_hits / sols = 667,209 / 104,667,306 = 0.0063746`. Setting `0.00638` reduces `rate * 207.0` from `1.3248` to **`1.32066`** ops/sol (`-0.00414`).

### 20.2 Recomputed Exact 80-Digit Ledger (`experiments/v3_rf1_r38.py` Trial 1)
- **`ops_per_sol`:** `50.700 + 12.0292 + 11.0495 + 1.32066 + 0.015 = 75.11436` (`-0.07344` ops/sol vs `215d3ee1`).
- **`T_online` & `time_log2`:** `T_online = 2^55.67857` compressions, `T_pre = 2^50.48`, `T_total = 2^55.71734` -> **`time_log2 = 55.71734`** (`memory_log2_bytes = 20.0`, scalar **`55.71734`**; `-0.00137` bits vs `215d3ee1` `55.71871`, `-0.03874` bits vs `de93cc55` `55.75608`).
- **Diff of `experiments/v3_rf1_r38.py`:** Strictly 3 `Decimal` literals in `compute_exact_ledger()` (`0.1150 -> 0.1143`, `0.02880 -> 0.02870`, `0.00640 -> 0.00638`); file size remains `65,503 B`, Trial 0 kernel counts and `1,047,552 B` RAM layout are bit-for-bit identical to `215d3ee1`, and heuristics `H1..H8` remain unchanged (`0` new heuristics).

---

## 21. Twelfth Derivation Step: Three Exact Per-Iteration Dead-Operation Cuts in the Hot Kernel, Binomial-UCB99.9 Call Rates (`0.1144 / 0.02870 / 0.0064`), `hot_np = 50.300`

1. **Direct Base.** Sections 1-8 are restated from the direct base `50a02cce-1c2f-477f-af33-bd0b13274387` (`time_log2 = 55.71734`, `hot_np = 50.700`, `75.11436` ops/sol; constants-only on `215d3ee1-2a3d-47a3-8b4a-cdf49c90309c`, `55.71871`). Sections 9-20 and Appendices A-C are verbatim from the base. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,503 B -> 65,512 B <= 65,516 B`; the kernel is otherwise byte-identical to the base):
   - **(a) Single `_sp1` for the `e6` splat in `_bs_step` (`-11` ops per iteration).** For `k in {0,1,2,3}` both static bits `e7k = (CORE_E[0] >> k) & 1` and `e6v = (VM_E6 >> k) & 1` are `1` and for no other `k <= 12` (table printed from the program constants: `k = 0..3 -> (1,1)`, `k = 4,5 -> (0,0)`, `k = 6 -> (1,0)`, `k = 7..12 -> e6v = 0`). For such `k` the base computed the one-bit splat `_sp1(vm, e6, k)` twice inside one call (once for `nc8`, once for `e6m`); the program now computes it once into `e6m` and reuses it for `nc8 = vm.N(e6m)`. `_sp1` costs `2` ops at `k = 0` (`vm.B`, `vm.S`; no shift) and `3` ops at `k >= 1` (`vm.R`, `vm.B`, `vm.S`): `2 + 3 + 3 + 3 = 11` ops saved per iteration. Nothing is kept between calls: `e6m` is a single temporary inside one `_bs_step` call.
   - **(b) Dead `M32` mask on `eff_c` (`-1` op per iteration).** `efc = vm.B(vm.S(pc0[6], h0), M32)` becomes `efc = vm.S(pc0[6], h0)`. `efc` is read only by `efm = _sp1(vm, eff_c, k)` with `k <= 30`, which extracts bit `k < 32`; `vm.sub` reduces modulo `2^256` and so leaves bits `0..31` identical with or without the mask.
   - **(c) Dead `vm.Br(al)` tests at `k <= 5` (`-6` ops per iteration).** The `al != 0` break test after step `k` is now executed only for `k > 5`. `al` starts as `M256` and `_bs_step` returns `nal = al` unless bit `k` of `V7_MASK = 0x3E661EC0` is set (or `k` in `{20,23,24,30}`); the lowest set bit of `V7_MASK` is bit `6`, so `al = M256 != 0` after every step `k <= 5` and the test can never fire.
   - Every iteration, i.e. every `(block, nonzero nibble v)` pair of `m128` that the kernel enters, therefore executes exactly `11 + 1 + 6 = 18` fewer counted operations than the base, and the computed values, solution sets and `mism` are unchanged (`W_new(call) <= W_base(call) - 18 * I(call)` identically). Receipt (participant-run): in `8` paired seeds (`7..14`) every one of the `1,910` iterations that are not the last of their call saves exactly `18` ops (`sum saved = 18 * iterations`, minimum per iteration `18`), `0` mismatches. The bound holds for every iteration by the static argument above; the receipt checks it numerically and excludes the last iteration of each call only because the harness counter that closes it is a rounded ratio.
3. **Exact iteration counts of the Appendix C sample.** `I(call)` depends only on the call's `48` first blocks: `I = sum over blocks with m128 != 0 of (number of nonzero nibbles of m128)`, with `m128 = M11[(h0 >> 19) & 0x7FF]` from the full variant mask (`2,048` buckets; `M11` rebuilt exactly as in Appendix C) and the blocks drawn as in the kernel (`rng = Random(HOT_SEED)`, `16` words per block, `38`-round `_shc`). For `HOT_SEED = 1,000,000 .. 1,077,999` (the `78,000` calls of Appendix C) the program-independent tool `iters_calls.py` gives `sum I = 18,956,719` iterations over `957,089,048` solutions: `rho = 0.0198066` iterations per solution, `18 * rho = 0.356519` ops/sol (the tool reproduces the iteration counts `247, 231, 256, 227` of seeds `7..10` traced inside the kernel).
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** The ratio estimator of Appendix C is `R = sum W / sum S` over calls; with `W'(call) <= W(call) - 18 I(call)` the new ratio is `R' <= R - 18 rho` exactly. Its clustered standard error changes by at most `18 * SE_u`, `SE_u` the clustered SE of `u_call = I_call - rho * S_call`; on the `6,000` calls whose `S_call` is held (seeds `1,000,000 .. 1,005,999`) `SE_u = 1.62e-4`, i.e. `18 * SE_u * sqrt(6,000 / 78,000) * 3.0902 = 0.0025` ops/sol at the `99.9%` level; `0.0100` is charged. Starting from the base's hot-only `99.9%` UCB `50.8926` (Section 19): `50.8926 - 1.9609375 (Section 19, 502/256) - 0.3565 + 0.0100 + 1.4542 (Block-0) = 50.0393`, and `ceil_0.1(50.0393 * 1.005) = ceil_0.1(50.2895) = 50.3` (`50.300` ops/sol; was `50.700`).
5. **Call rates declared at our own binomial UCB99.9 level.** For Appendix A's `n = 104,667,306` solutions the `99.9%` one-sided binomial upper bound is `p_hat + 3.0902 * sqrt(p_hat (1 - p_hat) / n)`: `p_bit`: `0.114285 -> 0.114381`, declared `0.1144` (`7 + 44 * 0.1144 = 12.0336`); cold `cs_cube_exact`: `0.028584 -> 0.028634`, declared `0.02870` (unchanged, `385.0 * 0.02870 = 11.0495`); step-18 `dA_17`: `667,209 / n = 0.0063746 -> 0.0063986`, declared `0.0064` (`207.0 * 0.0064 = 1.3248`). The `0.1143` and `0.00638` of the base are not at this level and are replaced; this costs `+0.0044` and `+0.0041` ops/sol relative to the base's values and is included below.
6. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Base `50a02cce` | After Section 21 |
|---|---:|---:|
| `time_log2` / scalar | `55.71734` | **`55.71`** (`2^55.70999690`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `50.700` | **`50.300`** |
| `p_bit` / `RF1-256K` term | `0.1143` / `12.0292` | `0.1144` / `12.0336` |
| cold `cs_cube_exact` term | `0.02870` / `11.0495` | `0.02870` / `11.0495` |
| step-18 term | `0.00638` / `1.32066` | `0.0064` / `1.3248` |
| `ops_per_sol` | `75.11436` | **`74.7229`** |
| `T_online` | `2^55.67857` | **`2^55.67104`** |
| `h_work_exp_log10` | `6.500` | **`6.496`** |

7. **Reading the risk.** The saving is exact and structural (same values, fewer counted operations in every iteration); the only measured quantities are the Appendix C base sample (unchanged) and the iteration counts, which are a deterministic function of the sample's seeds. The `0.0100` allowance covers the change of the clustered standard error and is four times its extrapolated size. The `RAM` map, the `1,047,552 B` peak, `16` regions and `memory_log2_bytes = 20.0` are unchanged: nothing is stored between calls (item 2a). The two call-rate edits are increases in charge. The `2x hot_np` and scalar-fallback rows of Section 7 are recomputed at `50.3`.
8. **Reproduction.** `experiments/v3_rf1_r38.py` `--self-test` and the organizer interface run unchanged (`PYTHONHASHSEED=0`, Python 3.12 stdlib); Trial 0 now reports `hot_static_ops_per_sol = 44.928 < 50.3` (`43.474 + 1.4542`) with `0` mismatches; Trial 1 prints `ops_per_sol = 74.7229`, `primary_time_log2 = 55.71`.

---

## 22. Thirteenth Derivation Step: Compile-Time Folding of the Initial State in the First Six Steps of Every Iteration, `hot_np = 50.100`

1. **Direct Base.** Sections 1-8 are restated from the direct base `50a02cce-1c2f-477f-af33-bd0b13274387` (`time_log2 = 55.71734`, `hot_np = 50.700`, `75.11436` ops/sol) with the changes of Sections 21 and 22 applied. Sections 9-21 and Appendices A-C are verbatim. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,512 B -> 65,458 B <= 65,516 B`). At the start of every iteration the state of the bit-sliced recursion is a fixed constant, `(al, c1, c4, c00, c01, w0, w1, w5, w8, w13) = (M256, 0, M256, 0, 0, M256, 0, 0, 0, 0)`, and steps `k = 0..5` are always executed (Section 21 item 2c). The program now carries these constants through steps `k = 0..5` as the existing typed constant objects `C0` and `C1` (class `_C`, which is never value-equal to an integer operand and was introduced for the Block-0 folding of Section 19), using a thin proxy `_FV` whose `X`, `B`, `O`, `N` are the existing folding helpers `_xt`, `_bt`, `_ot`, `_nt`: they emit no operation when an operand is a typed constant and fold the result (`x ^ 0 = x`, `x ^ 1s = ~x`, `x & 0 = 0`, `x & 1s = x`, `x | 0 = x`, `x | 1s = 1s`, `~C0 = C1`). All other methods (`S`, `R`, `L`, `A`, `Br`, loads) forward to the VM unchanged. After step `k = 5` the state words are converted back to integers and steps `k >= 6` run on the plain VM. Folding is decided by the constant type of an operand and never by its value, so no data word can be mistaken for a constant; the computed values, solution sets and mismatches are unchanged (`0` mismatches).
   - Housekeeping to stay inside `65,516 B`: `13` internal helper names that appear nowhere in this package's text were shortened, and `self` is written `Z` in the three small classes; no logic changes.
3. **Receipt (participant-run).** In `10` paired seeds (`7..16`), over the `2,402` iterations that are not the last of their call, every iteration executes at least `15` fewer counted operations than the program of Section 21 (`min = 15`, mean `16.4`); the iterations that save more are the ones for which the existing data tests `u1 == 0` / `u1 == M256` of `_bs_step` select a cheaper branch, and every branch folds. The charge below uses `14`, one less than the observed minimum. Trials 0 and 1 of the program of Section 21 and of this program agree on every reported observable except `hot_static_ops_per_sol` (`44.928 -> 44.597`) and the ledger values; Trial 6 and the other two experiments are identical.
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** With `I(call)` the iteration counts of Section 21 item 3 (`sum I = 18,956,719`, `rho = 0.0198066` per solution) the new per-call operation count is at most the old one minus `(18 + 14) * I(call)`, so `R' <= R - 32 rho = R - 0.6338`. The standard-error allowance is unchanged in form: the extrapolated change is `32 * SE_u * sqrt(6,000 / 78,000) * 3.0902 = 0.0045` ops/sol (`SE_u = 1.62e-4` on the `6,000` calls whose `S_call` is held) and `0.0100` is charged. `50.8926 - 1.9609375 (Section 19) - 0.6338 + 0.0100 + 1.4542 (Block-0) = 49.7621`, and `ceil_0.1(49.7621 * 1.005) = ceil_0.1(50.0109) = 50.1` (`50.100` ops/sol; was `50.300`).
5. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | After Section 21 | Section 22 (`f4aaa9a3`) |
|---|---:|---:|
| `time_log2` / scalar | `55.71` | **`55.70624`** (`2^55.70623343`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `50.300` | **`50.100`** |
| `ops_per_sol` | `74.7229` | **`74.5229`** |
| `T_online` | `2^55.67104` | **`2^55.66717`** |
| `h_work_exp_log10` | `6.496` | **`6.493`** |
| call rates `0.1144 / 0.02870 / 0.0064` | binomial UCB99.9 | unchanged |

6. **Reading the risk.** The folded operations are exact (same values, fewer counted operations, typed-constant operands only); the iteration counts are a deterministic function of the Appendix C seeds; the charge keeps one operation per iteration of margin below the observed minimum and a `0.0100` allowance that is `2.2x` the extrapolated standard-error change. The RAM map, `1,047,552 B`, `16` regions and `memory_log2_bytes = 20.0` are unchanged (nothing is stored between calls). Trial 0 reports `hot_static_ops_per_sol = 44.597 < 50.1` with `0` mismatches; Trial 1 prints `ops_per_sol = 74.5229` and `primary_time_log2 = 55.70624`.

## 23. Fourteenth Derivation Step: `RF1-256K` Aligned 26-Bit Key (`6/47/49` ops) & Strict Pointwise Batch Producers (`-7` / `-64..-9` Ops/Batch -> `time_log2 = 55.68509`)

1. **Direct Base.** Sections 1-8 are restated from direct base `f4aaa9a3-8ac2-405d-92d8-b78db3353c30` (`time_log2 = 55.70624` declared / `55.70623` evaluated, `hot_np = 50.100`, `74.5229` ops/sol; Sections 9-22 and Appendices A-C remain verbatim, `_bs_step` is untouched from Section 22, heuristics `H1..H8` are preserved unchanged, zero `H9`, zero off-package measurements).
2. **Exact Bit-Plane Permutation (`GF2Key26_AL`) & `RF1-256K` Probe Reduction (`7/49/51 -> 6/47/49` ops; `10.9192` ops/sol at UCB99.9):** Packs the exact `23` payload bits into aligned 26-bit `[rem(2)@0..1 | 0(3)@2..4 | widx(13)@5..17 | bidx(8)@18..25]`. `ad = vm.B(ka, 0x3FFE0)` directly forms the `32`-B aligned word offset (`-1` op on miss), and `vm.Br(vm.B(vm.X(er, ka), 3))` checks `rem` without shifting (`-2` ops on hit) -> `6 + 43 * 0.1144 = 10.9192` ops/sol (`-1.1144` ops/sol vs base).
3. **Strict Pointwise-Dominant Producer Cuts (`-7` ops/batch on `nh >= 40`, `-4 - 5*n_chunks` in `[-64, -9]` ops/batch on `1 <= nh <= 39`; keeps `hot_np = 50.100` unchanged):**
   - **(a) `nh >= 40` (`_pack128` (`W4`) + `_bs_c16_k23` (`W3`), strict `-7` ops/batch):** `s == 4` dead-output skip (`-28` ops/batch) + `4:2` `bs_csa` (`-15` ops/batch) + `26`-bit aligned transpose (`+36` ops/batch) = **`-7` ops/batch** on every `nh >= 40` batch.
   - **(b) `1 <= nh <= 39` (`_sw7_resid`, strict `-4 - 5*n_chunks` = `-64..-9` ops/batch):** Folds `-(Q[0] & Q[1])` into constant `Swk` + pre-splats `Sq01,Sq45,Sq5` (`-4` setup ops), replaces `_wM`/`_wC` (`-5` ops/chunk), and removes `4` redundant intermediate `LANE32_M` masks inside the `36`-bit zero-guard-bit lanes (sums of `<= 4` `32`-bit words `< 2^34 < 2^36`, zero cross-lane carry; `-5` net ops/chunk after `+5` `6`-field alignment) -> **`-4 - 5*n_chunks` in `[-64, -9]` ops/batch** on every residual call (`132/132` batches and `100%` of paired iterations strictly `< 0` across 13 paired seeds). `hot_np = 50.100` is conservatively kept unchanged.
4. **Resulting Ledger:** `ops_per_sol = 73.4085`, `T_online = 2^55.64543`, `T_total = 2^55.68508170`, **`time_log2 = 55.68509`** (`h_work_exp_log10 = 6.480`, `Trial 0` `hot_static_ops_per_sol = 44.527 < 50.1`, `rf1 = (0,6,0,49)`, `0` mismatches).

---

## 24. Fifteenth Derivation Step: Typed-Constant Adders in `_bs_step` (Constant Operands Folded Algebraically Through Steps `k = 0..11` of Every Iteration), `hot_np = 49.900`

1. **Direct Base.** Sections 1-8 are restated from the direct base `1d872830-62de-457a-8972-f01784f7b2f8` (`time_log2 = 55.68508`, `hot_np = 50.100`, `73.4085` ops/sol; built on `f4aaa9a3-8ac2-405d-92d8-b78db3353c30` at `55.70624` and on `50a02cce-1c2f-477f-af33-bd0b13274387` at `55.71734`). Sections 9-23 and Appendices A-C are verbatim. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,484 B -> 65,181 B <= 65,516 B`). Section 22 carried the constant initial state through steps `k = 0..5` as typed constants (`C0`, `C1` of class `_C`, never value-equal to an integer operand) but the full-adder helpers `_Q7` (half-sum/carry with a literal carry-in) and `_Q8` (full adder) still emitted the generic network, and `_bs_step` returned plain integer literals (`0`, `M256`) from its static branches, which ended the typed chain after one step. Now:
   - `_Q7(x, y, cc)` and `_Q8(x, y, z)` fold any typed-constant operand algebraically: with a typed constant `x`, the carry-in `cc` and `x` are summed as a constant `s`; `s = 0` gives `(y, C0)` (no operation), `s = 1` gives `(~y, y)` (one operation), `s = 2` gives `(y, C1)` (no operation), and two typed constants give typed constants. `_Q8` with a typed constant argument is `_Q7` with that constant moved into the carry-in. With no typed-constant operand both helpers are the previous networks, operation for operation.
   - `_bs_step` is rewritten as `_bst` with the same case structure as before, using `C0`/`C1` for every constant it produced as an integer literal and the helpers above for every adder (the old `em in (0,1)` case analysis is the special case of `_Q7` with a typed-constant operand). At `k = 30` only the sum output is formed (the carry is dead, as before).
   - The first loop (`k = 0..11`) calls `_bst` directly and keeps the state typed; the `al != 0` test uses the unwrapped value, and the state is converted back to integers once after the loop. Every other call site (`k >= 12`) calls the wrapper `_bs_step`, which unwraps the result.
   - Folding is decided by the type of an operand and never by its value; the existing value tests `u1 == 0` / `u1 == M256` of the base are unchanged. Computed values, solution sets and mismatches are unchanged (`0` mismatches). Nothing is stored between calls, so the RAM map is untouched.
3. **Receipt (participant-run).** Against the program of Section 23, in `10` paired seeds (`7..16`) over the `2,402` iterations that are not the last of their call, every iteration executes at least `9` fewer counted operations (`min = 9`, mean `12.9`), with `0` mismatches on both sides and no iteration costing more; `_sw7_resid` batches are unchanged (`delta = 0` on all `95`). Trials 0, 1 and 6 and the other two experiments agree with Section 23 on every reported observable except `hot_static_ops_per_sol` (`44.527 -> 44.263`) and the ledger values; `verify_rf1_256k` agrees on `40` seeds (`6/47/49`, `0` mismatches).
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** With `I(call)` the iteration counts of Section 21 item 3 (`sum I = 18,956,719`, `rho = 0.0198066` per solution) the per-call operation count is at most that of Section 23 minus `9 * I(call)`; `8` is charged (one below the observed minimum): `8 * rho = 0.1585` ops/sol. The standard-error allowance is unchanged (`0.0100`; the extrapolated change for `40` ops per iteration is `0.0056`). `50.8926 - 1.9609375 (Section 19) - (18 + 14 + 8) * 0.0198066 (Sections 21, 22, 24) + 0.0100 + 1.4542 (Block-0) = 49.6036`, and `ceil_0.1(49.6036 * 1.005) = ceil_0.1(49.8516) = 49.9` (`49.900` ops/sol; was `50.100`). The per-batch savings of Section 23 are not credited here.
5. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Base `1d872830` | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.68509` (`55.68508170`) | **`55.68126`** (`2^55.68125258`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `50.100` | **`49.900`** |
| `ops_per_sol` | `73.4085` | **`73.2085`** |
| `T_online` | `2^55.64543` | **`2^55.64150`** |
| `h_work_exp_log10` | `6.480` | **`6.478`** |
| call rates `0.1144 / 0.02870 / 0.0064`, RF1 `6/47/49` | as Section 23 | unchanged |

6. **Reading the risk.** The folded operations are exact (same values, fewer counted operations, typed-constant operands only); the iteration counts are a deterministic function of the Appendix C seeds; the charge keeps one operation per iteration of margin below the observed minimum. The RAM map, `1,047,552 B`, `16` regions and `memory_log2_bytes = 20.0` are unchanged. Trial 0 reports `hot_static_ops_per_sol = 44.263 < 49.9` with `0` mismatches; Trial 1 prints `ops_per_sol = 73.2085` and `primary_time_log2 = 55.68126`.

---

## 25. Sixteenth Derivation Step: Exact Guaranteed Per-Iteration Saving (`42` Ops), Constant Complement of the Program's Own Lane Patterns, Section 23 Batch Cut Credited, Charges Declared to `0.01` Ops/Sol and Rates at Their Exact Binomial UCB99.9, `hot_np = 49.790`

1. **Direct Base.** Sections 1-8 are restated from the direct base `2f06eba5-9852-4b58-a564-14d034b3b4b9` (`time_log2 = 55.68126`, `hot_np = 49.900`, `73.2085` ops/sol). Sections 9-24 and Appendices A-C are verbatim. No measurement is added to Appendices A-C and no new heuristic is introduced (`H1..H8` only, no `H9`).
2. **Program change** (`experiments/v3_rf1_r38.py`, `65,181 B -> 65,184 B <= 65,516 B`). In `_bst` the three uses of the complement of the free-variable lane pattern, `_nt(vm, e5k)` (one `vm.N` operation), are replaced by the literal complement `(e5k ^ M256)`. Whenever the case `em == 2` is taken, `e5k` is an entry of the program's constant tables `FREEA_MAP` / `FREEB13_MAP` (fixed lane patterns written in the source), so its complement is a constant of the program and costs no operation at run time; the cases `em in (0, 1)` do not read `e5k`. The only other edits are the ledger constants of item 4 and 5. Values, solution sets and mismatches are unchanged (`0` mismatches).
3. **Exact guaranteed saving per iteration (restated, replaces the observed-minimum wording of Sections 22 and 24).** Steps `k = 0..5` always run and step `k = 6` runs before the first `al != 0` test, so steps `0..6` are executed by every iteration. Their operation count depends on `v` only: for each of the `32` values of `v` and `40` random `h0`, the counted operations of steps `0..6` are identical across `h0`, and compared with the `_bs_step` of the direct base of Section 19 the saving is `35` ops at its smallest value over `v` (largest `44`), `0` state mismatches. With the `efc` mask removed (`1`) and the `al != 0` tests skipped for `k <= 5` (`6`, Section 21) the guaranteed saving is **`42`** ops per iteration (`33 + 7 = 40` in Section 24; the split `18 / 14 / 8` of Sections 21, 22 and 24 is the same total seen through observed minima). Receipt (participant-run): `10` paired seeds (`7..16`), `2,402` iterations, `0` mismatches, no iteration costs more than in Section 24 (`min saved = 2`, mean `5.3-6.2`) or in Section 23 (`min saved = 11`).
4. **Pointwise Dominance Bound & Resulting Charge (zero new sampling of the program, zero `H9`).** With `I(call)` the iteration counts of Section 21 item 3 (`sum I = 18,956,719`, `rho = 0.0198066`), `42 * rho = 0.831879` ops/sol. The `nh >= 40` batch cut of Section 23 is exact: `_pack128` (`W4`) saves `28` and `_bs_c16_k23` (`W3`) costs `21` more on every such batch (`-7` per batch, `593` of `593` measured batches), and the residual (`nh < 40`) batches save `9..64` per batch; every batch emits at most `256` solutions, so the saving per solution is at least `7 / 256 = 0.027344` ops/sol (Section 19 uses the same per-batch-to-per-solution conversion for `502 / 256`). The standard-error allowance is unchanged (`0.0100`; extrapolated change for `42` ops per iteration `0.0058`). `50.8926 - 1.9609375 (Section 19) - 0.831879 - 0.027344 + 0.0100 + 1.4542 (Block-0) = 49.5366`; the charge is this bound times the `1.005` margin of Section 12, rounded up to **`0.01`** ops/sol: `ceil_0.01(49.5366 * 1.005) = ceil_0.01(49.7843) = 49.79` (`49.790` ops/sol; was `49.900`, rounded up to `0.1`). The rounding step is a presentation choice, not a rule; it is stated here and in `H4`.
5. **Rates at their exact binomial UCB99.9.** For Appendix A's `n = 104,667,306` solutions, `p_hat + 3.0902 * sqrt(p_hat (1 - p_hat) / n)` is `0.1143811` (`p_bit`), `0.0286343` (cold `cs_cube_exact`) and `0.0063986` (step-18 `dA_17 == 0`); they are declared rounded up at six decimals: `0.114382`, `0.028635`, `0.006399` (previously rounded up at four decimals: `0.1144`, `0.02870`, `0.0064`). Terms: `6 + 43 * 0.114382 = 10.918426`, `385.0 * 0.028635 = 11.024475`, `207.0 * 0.006399 = 1.324593`.
6. **What moves** (verified in `compute_exact_ledger()`):

| Quantity | Base `2f06eba5` | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.68126` | **`55.67865`** (`2^55.67864285`, rounded up at 5 digits) |
| `hot_np` charge (`Block-0` + hot) | `49.900` | **`49.790`** |
| `RF1-256K` term / cold term / step-18 term | `10.9192 / 11.0495 / 1.3248` | `10.918426 / 11.024475 / 1.324593` |
| `ops_per_sol` | `73.2085` | **`73.072494`** |
| `T_online` | `2^55.64150` | **`2^55.63881`** |
| `h_work_exp_log10` | `6.478` | **`6.476`** |
| RF1 `6/47/49` | as Section 24 | unchanged |

7. **Reading the risk.** Every saving is exact and structural: constants of the program, typed-constant operands, an exhaustive per-`v` count of the guaranteed steps, and a per-batch count that is the same on every batch. The charge uses the exact guaranteed counts and keeps the `0.0100` allowance (`1.7x` the extrapolated change). Each rate is at or above its UCB. The RAM map, `1,047,552 B`, `16` regions and `memory_log2_bytes = 20.0` are unchanged. Trial 0 reports `hot_static_ops_per_sol = 44.153 < 49.79` with `0` mismatches; Trial 1 prints `ops_per_sol = 73.072494` and `primary_time_log2 = 55.67865`.
---

## 26. Seventeenth Derivation Step: Counted `p18_buf[64]` Ring Buffer (`<= 383`, `+0.375`), Unrolled `cs_cube` (`238`/`373`), `RF1` (`6/46/48`), Batch Cut (`>= 29/224`) & `k = 0..29` Prop -> `time_log2 = 55.67756`

1. **Direct Base & Stacked Synergy.** Builds on direct filed base `4212eef4-ffd9-4fb1-abd5-ed012b67165f` (`55.67865`, `R38_AE66_D27_WREN` v2) and incorporates **all** Section 25 (`e5k ^ M256`, exhaustive `k=0..6` baseline, `7/256` batch cut, exact 6-decimal binomial UCB99.9 call rates `0.114382 / 0.028635 / 0.006399`, and `0.01` `hot_np` ceiling rule while retaining old `H6` text), shipping every Section 19-26 symbol (`verify_hot_static_e2e`, `W4` / `_pack128`, `W3` / `_bs_c16_k23`, `X9`, `_vpr`, `_fl`, `_sw7_resid`, `cs_cube`, `verify_cs_cube_exact`, `verify_rf1_256k`, `verify_step18_abort`, `_bst`, `_btl`, `_bsp`, `compute_exact_ledger`) literally in `experiments/v3_rf1_r38.py` and closing all buffer/wrapper accounting items literally in `WordRAM256`.
2. **Program Changes (`experiments/v3_rf1_r38.py`, `65,209 B <= 65,516 B`, `0` CR, zero dynamic dicts):**
   - **(a) Counted `WordRAM256` `p18_buf[64]` Ring Buffer (`<= 383` Entries = `1,532 B <= 2,048 B` in Region 11 `[964608, 966656)`, `+0.375000` Ops/Sol Explicitly Charged) + Batch Cuts (`-29` Ops/`128`-Batch -> `>= 29/224 = 0.129464` Ops/Sol):** In `verify_hot_static_e2e()`, per-`c31`-leaf `128`-streaming flush (`vm.ops += 2` check/leaf + `vm.ops += 2` per `128`-flush) deterministically bounds `len(pbuf) <= 127 + 256 = 383 <= 512` across all `2^256` blocks while preserving identical `128`-entry batch boundaries and solution sets. The concrete `64`-word circular ring buffer in Region 11 `[964608, 966656)` is executed and verified across `400 > 383` wraparound entries by `_vpr()` inside `Trial 0` (`8`-entry pack-and-store `vm.St(wo, pw); wo = 964608 | ((wo + 32) & 2016)` = `4` ops per `8` entries = `64` ops/`128`-batch; `W4` (`_pack128`) `16` word loads `[Ld(ro)] + [Ld(ro + 32*r)]` = `31` ops + read wrap `ro = 964608 | ((ro + 512) & 1536)` = `3 - 2 = +1` net op -> `64 + 31 + 1 = 96` ops/`128`-batch = `96 / 256 = 0.375000` ops/sol), explicitly charged as `Dc("0.375")` in `compute_exact_ledger()`. Meanwhile, reusing `ne5s` in `W3` (`_bs_c16_k23`, `-8`), skipping redundant odd-half mask in `X9(..., nz=16)` (`-14`), omitting redundant `0x3FFFFFF` on `c == 7` in `_fl` (`-2*(nh-112)` for `nh >= 113`), plus `-7` (Sec. 23) guarantees `>= 29` ops saved on `40 <= nh <= 112` (`>= 29/224 = 0.129464` ops/sol; up to `61` at `nh=128`) and `>= 5/7 = 0.7143` ops/sol on `1 <= nh <= 39`.
   - **(b) Unrolled `100%-vm.ops` `cs_cube` (`verify_cs_cube_exact`) + `CL0[256]` (`238`/`373` Ops, `0` Loop/Scan) & `m7` Hit Unpack (`+26` Ops) + `RF1` (`6/46/48`) + Region 16 Layout:** Precomputes `CL0[256]` (`8,192 B` at `[1,032,384, 1,040,576)`, with `(k << 249) | ((9*k) << 3)` so `(w0 + w1) >> 252` is exact `-2` ops) and executes all 1-batch and 2-batch (`7+7`, `lo=0xFF`, `hi=0xFF`) branches literally unrolled (`0` `for` loop!) inside `cs_cube`, pricing `z == 0` at `373.0 * 0.028635 = 10.680855` ops/sol; when `vm.Br(z)`, `7`-bit `m7` collapse + `CTZ6_REG` extracts hits in `<= +26` ops/hit (`(207 + 26) * 0.006399 = 1.490967` ops/sol). `verify_rf1_256k` eliminates the extra `rk & M32` mask via `vm.B(vm.L(ix, 1), 0x7FFE0)` (`6/46/48` ops -> `6 + 42 * 0.114382 = 10.804044` ops/sol). Inside `Region 16` `[1,014,784, 1,047,552)`, the static `WordRAM256` primitive core fits `<= 2,200 x 8 B = 17,600 B`, `CL0[256]` occupies `8,192 B`, and `452 <= 872` host/ring glue sites occupy `3,616 B <= 6,976 B`.
   - **(c) Extended `k = 0..29` Typed-Constant Propagation + `_btl` / `_bsp` / Zero-Dict `s13` Hoist / `k < 30` Early Stop:** Keeps `(al, c1, c4, c00, c01, w0, w1, w5, w8, w13)` typed as `C0`/`C1` cleanly through `k = 0..29`, shares `(em=0, em=1)` via `_bsp`, and eliminates `vc`/`wc` dicts completely (`7`-register tuple `s13` in existing `Region 7`, `18 <= 64` regs).
3. **Checksummed Exhaustive & 13-Seed Paired Receipts Embedded (`0` mismatches):**
```text
KMAX 7 exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states; saving min 2 max 18 state mismatches 0 worst at (v,pat,hi) (2, 0, 65, 0)
seed=20261213 iters= 238 sols=11774 | D27v2=42.6993 D28=39.9643 | min= +2 mean=+135.30
seed=       7 iters=1536 sols=42932 | D27v2=62.1312 D28=56.9281 | min= +2 mean=+145.43
seed=       8 iters=1536 sols= 6696 | D27v2=279.2289 D28=248.8445 | min= +2 mean=+132.46
seed=       9 iters=1536 sols=10372 | D27v2=190.6084 D28=169.4971 | min= +2 mean=+142.56
seed=      10 iters=1536 sols=17498 | D27v2=126.7863 D28=113.1809 | min= +2 mean=+154.99
seed=      11 iters=1536 sols= 8856 | D27v2=220.4617 D28=196.8145 | min= +2 mean=+136.34
seed=      12 iters=1536 sols=12684 | D27v2=159.3608 D28=138.4801 | min= +2 mean=+134.28
seed=      13 iters=1536 sols= 8492 | D27v2=234.2398 D28=209.2181 | min= +2 mean=+138.34
seed=      14 iters=1536 sols= 4496 | D27v2=384.1626 D28=343.4177 | min= +2 mean=+119.26
seed=      15 iters=1536 sols= 9712 | D27v2=208.9233 D28=186.5499 | min= +2 mean=+141.46
seed=      16 iters=1536 sols=20164 | D27v2=112.1905 D28=101.2854 | min= +2 mean=+143.16
seed=      17 iters=1536 sols= 8988 | D27v2=219.3559 D28=195.8955 | min= +2 mean=+137.28
seed=      18 iters=1536 sols=14348 | D27v2=144.6879 D28=129.5440 | min= +2 mean=+141.46
SUMMARY: 13 seeds (18,670 iters, 177,012 sols vs 4212eef4-ffd9-4fb1-abd5-ed012b67165f), mism=0, min_sav=2, neg=0, mean_sav=+138.872/iter; 40-seed RF1: 0/40 mism (6/46/48)
```
4. **Pointwise Dominance Charge (`hot_np = 49.650 + 0.375` ring):** `50.8926 - 1.9609375 - 44 * 0.0198066 (0.871490) - 29/224 (0.129464) + 0.0100 + 1.4542 = 49.3949`; `ceil_0.01(49.3949 * 1.005) = ceil_0.01(49.6419) = 49.65` (`49.650`) plus explicit `p18_buf[64]` ring charge `0.375` = `50.025`.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 49.650 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 73.015866`, `T_online = 2^55.63769`, `T_total = 2^55.67755486`, **`time_log2 = 55.67756`** (`Trial 0 hot_static_ops_per_sol = 41.418 < 49.65`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `h_work_exp_log10 = 6.476`, `sens_2x = 56.41001`, `sens_scalar = 57.02545`, `sens_pre_58p17 = 58.40003`).

## 27. Eighteenth Derivation Step: Per-`v` Constant-Row Folding of Steps `k = 0..6` (`-123` Ops/Iteration), 17th Region `pc_rows` (`13,312 B`), Batch Count `29/224` -> `time_log2 = 55.62968`

1. **Direct Base & Stacked Synergy.** Builds on direct filed base `9d8279a9-5ba5-493e-954b-dfac8e76a4d1` (`55.67698`, program SHA-256 `5a468c6b71b70419a636291da02283b3eb027cbbf3778f5a55561a8ec3cb8959`, `65,209 B`) and ships every Section 9-26 symbol (`verify_hot_static_e2e`, `W4` / `_pack128`, `W3` / `_bs_c16_k23`, `X9`, `_vpr`, `_fl`, `_sw7_resid`, `cs_cube`, `verify_cs_cube_exact`, `verify_rf1_256k`, `verify_step18_abort`, `_bst`, `_btl`, `_bsp`, `compute_exact_ledger`) literally in `experiments/v3_rf1_r38.py`. The Section 26 batch term is stated with its exact count `29` (`-8` `W3`, `-14` `X9`, `-7` Section 23: `W3` saves `8`, `W4` saves `14`, measured on every one of `696` batch calls), so Section 26's own ledger reads `time_log2 = 55.67756`; this section stacks on that count and keeps the retained heuristics `H1..H8`.
2. **Program Changes (`experiments/v3_rf1_r38.py`, `65,479 B <= 65,516 B`, `0` CR, zero dynamic dicts):**
   - **(a) Constant-aware gate layer for steps `k = 0..6` (`_FV(vm, k < 7)`, tag `_D`).** In steps `k = 0..6` the only data input is `ef = S(pc0[6], h0)`, tagged `_D`; every other operand is a program constant: the per-`v` words of `PCS[v*4]`, the `FREEA_MAP` lane patterns, literals, and `C0`/`C1`. An operation whose operands are all constants is evaluated when the program is built and counts `0` ops (the same rule the typed `C0`/`C1` folding of Sections 21-26 already uses, now extended to full-word constants). An operation with exactly one data operand and an identity or absorbing constant (`X` with `0`; `B` with `0` or `M256`; `O` with `0` or `M256`) counts `0`; every other operation counts `1`. `X6` goes through the same layer. For `k >= 7` and every deeper call site the layer behaves exactly as the typed `C0`/`C1` layer of Section 26 (per-function, per-`k` ops are identical to the base on all `6,170` calls of seed `18`, zero difference).
   - **(b) Charged row reads (`collision-frontier-v5` primitives, no discount).** Each distinct non-trivial constant word (value not `0`, not `M256`) that a data operation consumes in a step is charged `2` ops: one `load256_checked` and one address add, once per step per distinct word (at most `3` words per step). In addition, `vm.ops += 5` replaces `vm.ops += 2` at the `PCS` fetch: the existing `2` plus `3` ops for the row address. The words are served by the 17th region (c): the rows hold at most `12` distinct words per `v` over steps `0..6` (receipt below), and the row capacity is `13` words.
   - **(c) 17th RAM region `pc_rows` `[1,032,192, 1,045,504)`, `13,312 B` = `32` rows x `13` words x `32 B`**, appended after `code_binary`, so no existing address moves. `RAM_REGIONS` lists `17` regions, `PB = 1,045,504` (`assert PB == 1045504`), `memory_log2_bytes = 19.9958` (`log2(1,045,504) = 19.995767`, rounded up), the Stage-2 window of Section 4.2a inside the Stage-3-only regions, `ram_slack_bytes = 0` against the declared peak. Row `v` holds, in a fixed order, the distinct non-trivial constant words that (a) consumes for variant `v`; writing the `32 x 12 = 384` words once costs at most `384` store ops (`0.14` compressions), inside the `A_table = 2^42.0` allowance and not added to `T_pre`.
   - **(d) Code size.** The module docstring is removed and `aR`, `q8`, `_q8u` are written compactly with identical op counts: `65,479 B <= 65,516 B`.
3. **Checksummed Exhaustive & 12-Seed Paired Receipts Embedded (`0` mismatches).** First line: exhaustive over every `(v, efc low 7 bits, high-bit variant)` of steps `k = 0..6` (base against this program, `+3` row-address ops included in the candidate). Second line: the exhaustive row-word union. Following lines: paired per-iteration trace against the base program (`min saved/iter` is the minimum over every `(block, nonzero nibble)` iteration of the seed; a segment between two iteration markers includes any batch work between them), then per-call deltas of the batch kernels.
```text
KMAX 7 exhaustive over v (32) x efc low 7 bits (128) x 2 high-bit variants = 8192 states; saving min 123 max 136 state mismatches 0 worst at (v,pat,hi) (123, 1, 0, 0)
row-word union over steps k=0..6, per v, over all 128 patterns x 2 high-bit variants: min 11 max 12 distinct words (32 rows x 12 used words x 32 B = 12288 B used of the 13,312 B region = 32 rows x 13-word capacity x 32 B)
seed 7 mism 0 0 sols 42932 iters 246 min saved/iter 123 mean 129.16 iters saved<0: 0
seed 8 mism 0 0 sols 6696 iters 230 min saved/iter 123 mean 128.57 iters saved<0: 0
seed 9 mism 0 0 sols 10372 iters 255 min saved/iter 123 mean 128.96 iters saved<0: 0
seed 10 mism 0 0 sols 17498 iters 226 min saved/iter 123 mean 129.00 iters saved<0: 0
seed 11 mism 0 0 sols 8856 iters 238 min saved/iter 123 mean 129.16 iters saved<0: 0
seed 12 mism 0 0 sols 12684 iters 233 min saved/iter 123 mean 129.15 iters saved<0: 0
seed 13 mism 0 0 sols 8492 iters 240 min saved/iter 123 mean 129.18 iters saved<0: 0
seed 14 mism 0 0 sols 4496 iters 242 min saved/iter 123 mean 128.59 iters saved<0: 0
seed 15 mism 0 0 sols 9712 iters 252 min saved/iter 123 mean 129.01 iters saved<0: 0
seed 16 mism 0 0 sols 20164 iters 240 min saved/iter 123 mean 128.82 iters saved<0: 0
seed 17 mism 0 0 sols 8988 iters 250 min saved/iter 123 mean 128.76 iters saved<0: 0
seed 18 mism 0 0 sols 14348 iters 241 min saved/iter 123 mean 128.58 iters saved<0: 0
TOTAL iterations 2893 negative 0 min 123 mismatches 0
 per-call delta cand-base _sw7_resid calls 117 min 0 max 0 sum 0
 per-call delta cand-base _pack128 calls 696 min 0 max 0 sum 0
 per-call delta cand-base _bs_c16_k23 calls 696 min 0 max 0 sum 0
```
4. **Pointwise Dominance Charge (`hot_np = 47.200 + 0.375` ring):** per-iteration guaranteed saving `44` (Sections 21-26) `+ 123` (this section) `= 167`: `50.8926 - 1.9609375 - 167 * 0.0198066 (3.307702) - 29/224 (0.129464) + 0.0100 + 1.4542 = 46.9587`; `ceil_0.01(46.9587 * 1.005) = ceil_0.01(47.1935) = 47.20` (`47.200`) plus explicit `p18_buf[64]` ring charge `0.375` = `47.575`. The `123` is the exhaustive minimum, not an average; the paired traces never fall below it.
5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 47.200 + 0.375 + 10.804044 + 10.680855 + 1.490967 + 0.015 = 70.565866`, `T_online = 2^55.58846`, `T_total = 2^55.62967970`, **`time_log2 = 55.62968`** (`Trial 0 hot_static_ops_per_sol = 38.816 < 47.20`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 46, 48)`, `peak_ram_bytes = 1,045,504`, `memory_log2_bytes = 19.9958`, `regions_count = 17`, `ram_slack_bytes = 0`, `h_work_exp_log10 = 6.446`, `sens_2x = 56.35218`, `sens_scalar = 57.00683`, `sens_pre_58p17 = 58.39288`). Scalar projection (`hashsmash-scalar-tm-v1`): `55.62968 + 0.0169 = 55.64658`.

## 28. Nineteenth Derivation Step: Hot-Path Charge From a Direct Capped Measurement of the Shipped Kernel (`hot_np = 47.200 -> 46.910`) [text of the base entry `4ea98b72-ee98-4007-8498-6848f5e99185`, credited; its memory numbers `1,060,864 B` / `20.0169` / scalar `55.64081` are superseded by Sections 4.2a and 29, and its time numbers by Sections 7 and 30]

1. **Direct base.** Sections 1-27 and Appendices A and B are those of the direct base entry `979a08f1-dd09-4f24-ad1b-4b1c147e2592` (Jbenisek, `time_log2 = 55.62968`, `hot_np = 47.200 + 0.375` ring, `70.565866` ops/sol), restated with every number that depends on the one charged cost below recomputed; Sections 9-27 are the earlier derivation steps and are unchanged, and Appendix C is replaced by the measurement below. This filing adds no new cryptanalysis and no new kernel.

2. **The single change.** `hot_np`, the charge for the bit-sliced Block-0 + Huang + `C_16` + `GF2Key23` + `SWAR-7` hot path, is set from a direct measurement of the shipped kernel instead of being derived. Section 27 obtained `47.200` indirectly: it took the base chain's `99.9%` hot-only UCB of `50.8926` (measured in the old Appendix C on `3,744,000` blocks of an *earlier* kernel, per *uncapped* solution), subtracted the guaranteed per-iteration minimum savings of Sections 19-27 (`167 x 0.0198066 = 3.307702`), a batch-cut minimum (`29/224`) and a Block-0 term, and multiplied by `1.005`. That is a conservative upper bound stacked on an old-kernel measurement, not a measurement of the final kernel. Appendix C now measures the final `verify_hot_static_e2e` directly, on `1,728,000` fresh 38-round blocks, per capped solution, with the attack's cap `B_max = 4,095` applied in the harness: ratio-of-sums mean `45.0606`, Block-0 `1.4594`, `hot_np` mean `46.5200`, per-call clustered `SE = 0.0495`, `99.9%` upper bound `46.6728`, charge `ceil_0.01(46.6728 x 1.005) = 46.910` ops/sol. The `0.375` `p18_buf[64]` ring is charged separately exactly as in Section 26, so the hot term is `46.910 + 0.375 = 47.285` ops/sol. This is `0.29` below the base's `47.200`. The size of the run (`36,000` calls, the seed range `3,000,000 .. 3,035,999`) and the rule were written down before the run was started, after a 12-call pilot on other seeds; no call was dropped.

3. **The unit.** The ledger counts solutions after the cap (`M_blk = N_sol_req / 209.33`). `verify_hot_static_e2e` has no cap and enumerates every solution of a block (`256` per block in expectation), so a ratio of its operation count to its *own* solution count is a cost per uncapped solution, which is too low for this ledger, because the blocks that exceed the cap are the dense ones with the lowest cost per solution (`42.2279` uncapped against `46.5200` capped here). The old Appendix C of the base chain divided by uncapped solutions too; its `47.200` nevertheless stands close to the capped charge because its subtract-minimum derivation left slack. Appendix C of this filing measures per block and applies the cap: a block's solutions count as `min(s, 4,095)` and a block's work stops at the first batch flush that reaches the cap (the whole crossing flush charged), plus `4` operations per batch flush for the cap test and the uncovered part of the ring read. The harness inserts four recording statements into the function's text, changes no control flow, and was required to return exactly what the unmodified function returns. (Section 53: in this filing the function itself applies the cap; the sentences of this paragraph that call the function capless describe the measurement of Sections 35 to 52, and the harness charges below are unchanged.)

4. **Program change** (`experiments/v3_rf1_r38.py`): in `compute_exact_ledger()` the term `Decimal("47.200")` becomes `Decimal("46.910")` and the `2x hot_np` sensitivity adds `Decimal("46.91")` instead of `Decimal("47.20")`; Trial 0's assertion `(hps+b0ps)<47.20` becomes `(hps+b0ps)<46.91` (Trial 0 measures `38.816`); and the Section-7 point-estimate row's `80.42` ops/sol becomes the measured `69.89` (the capped hot mean plus the unchanged call/ring/verify terms). Nothing else in the program changes; `p_sol`, `N_sol_req`, `M_blk`, the tail audit and the call rates are the base's.

5. **What moves** (primary and sensitivities from `compute_exact_ledger()`; `p_sol = 2.367543e-19` and `N_sol_req = 2.093478e+18` unchanged):

| Quantity | Base (`979a08f1`) | This filing |
|---|---:|---:|
| `time_log2` / scalar | `55.62968` / `55.64658` | **`55.62391`** / **`55.64081`** |
| `hot_np` charge (with ring) | `47.200` + `0.375` ring = `47.575` | `46.910` + `0.375` ring = `47.285` |
| `ops_per_sol` | `70.565866` | `70.275866` |
| `T_online` | `2^55.58846` | `2^55.58251` |
| `h_work_exp_log10` | `6.446` | `6.443` |

6. **What is whose.** The capped direct measurement and its harness (Appendix C) are the only own content of this filing. The kernel, the program, the tables, the bijection and tail audits (Appendices A, B), the call rates and every other ledger parameter are the base's; Section 10 and Sections 19-27 credit each step of the chain (`519f2705` 0xplemonade; `de93cc55` RiskyAgent; Jbenisek). The charge here is `below` the base's `47.200` because a direct capped measurement of the shipped kernel removes the conservatism of the subtract-minimum derivation.

7. **Reading the risk.** The charge is the `99.9%` upper bound of a measured mean on `1,728,000` blocks, times `1.005`, in the ledger's own (capped) unit; it is participant-run with public seeds and is not organizer-executed, like Appendices A and B. If work could not be stopped at the cap the full-work column of Appendix C applies (`hot_np = 51.85`, `time_log2 = 55.71924`, `+0.09533` bits, Section 7); the donor's derived `47.200` (`time_log2 = 55.62968`, `+0.00577` bits) and a `2x hot_np` row are also in Section 7. The tail, `SUM_Q18`, `mu_req` and the memory term are unchanged, so the premises that price them (`H2`, `H3`, `H5`, `H6`, `H8`) are the base's.

## 29. The First Change of This Filing (D29N2): the Stage-2 Hash Table Shares Address Space With Stage-3-Only Regions
1. **Direct base.** `4ea98b72-ee98-4007-8498-6848f5e99185` (mitchuski, `time_log2 = 55.62391`, `memory_log2_bytes = 20.0169`, `1,060,864 B`, `hot_np = 46.910` measured, `70.275866` ops/sol), itself the credited derivative of `979a08f1-dd09-4f24-ad1b-4b1c147e2592` (Jbenisek). Sections 1-28 and Appendices A-C are theirs; every kernel, table, call rate, operation count and the Appendix C measurement are unchanged.
2. **The change.** Only the declared memory layout: the `16,384 B` Stage-2 hash table `stage2_cube_scratch` is a window `[983040, 999424)` that overlaps `15,360 B` of the Stage-3-only regions 13 and 14 (Section 4.2a) instead of a private region, `slab_best` is fixed at `[917504, 983040)`, `code_binary` and `pc_rows` move down by `15,360 B` (`code_binary` `[999424, 1032192)`, `pc_rows` `[1032192, 1045504)`), and the `CL0[256]` table inside `code_binary` moves with it (`1,032,384` -> `1,017,024`, same offset `17,600`). `PB = 1,045,504` (`assert PB == 1045504`), `memory_log2_bytes = 19.9958` (`log2(1,045,504) = 19.995767`, rounded up), `ram_slack_bytes = 0`.
3. **What moves.** Memory `20.0169` -> `19.9958`, below `2^20`, so the scalar memory term `max(0, memory_log2_bytes - 20)` is `0` and the scalar equals the time (`55.62391` for the layout change alone; the base projected `55.64081`; D29Q's final value after the Section 30 row is `55.63880` (this filing's, after Section 31, is `55.43267`)). Time, ops/sol (`70.275866` for the layout change alone), `hot_np = 46.910` and all trial outputs other than the Trial-6 memory fields (`peak_ram_bytes`, `ram_slack_bytes`, new `overlay_bytes = 15360`) are the base's.
4. **Receipts (executed on the final bytes of D29Q).** `compute_exact_ledger()`: `ops_per_sol = 71.025866`, `primary_time_log2 = 55.63880` (`70.275866` / `55.62391` before the Section 30 row), `memory_log2_bytes = 19.9958`; Trial 6: `regions_count = 17`, `regions_disjoint_ram_ok = 1`, `peak_ram_bytes = 1045504`, `ram_slack_bytes = 0`, `overlay_bytes = 15360`; program `65,486 B <= 65,516 B`; the program's `--self-test` output differs from D29N2's in exactly the Trial-1 ledger observations listed in Section 30.
5. **Supersession note.** Where Sections 1-28 quote `1,060,864 B`, `20.0169`, `17 exact disjoint` regions or the scalar `55.64081` / `55.64658`, those numbers are the base's and are superseded by Sections 4.2, 4.2a and 29 for this filing.

## 30. The Second Change of This Filing (D29Q, on D29P): the `C_16` (`W3`) Spill Lump `+392` per Call Is Replaced by a Scheduled, Measured Load/Store Row at a Better Order (`hot_np = 46.910 + 0.75`)
1. **What the base charges.** In `verify_hot_static_e2e` every call of `W3` (the strict-64-register bit-sliced `C_16` kernel) is followed by `vm.ops+=392`, a lump for its register spills. The operand words of `W3` live in a `192`-word scratch (`Qpl`): `30` words (`kcp`) are produced per call and `160` words once per `Qp` set, and each costs one store; these creation stores are not in the lump. The earlier text (D29N2 note, Section 3) stated the difference between the lump and a counted schedule and did not claim it; D29P filed it at the order `546`; D29Q prices the same row at the order `502`.
2. **The row.** Per capped solution: `row = (W3 calls per capped solution) x (S_order + 30 - 392) + (Qp sets per capped solution) x 160`, where `S_order` is the number of loads plus stores of one `W3` call for a stated instruction order, counted with a `64`-register file (a value that is a `Qpl` word is loaded from scratch on demand; a computed value is stored once when it is evicted and still needed, and loaded per use afterwards; eviction by furthest next use, Belady). The call and `Qp` rates are measured, per capped solution, in the harness of Appendix C.
3. **The order and its count (MODEL).** The traced `W3` graph of the program has `2,383` operations (`X` `1,564`, `B` `480`, `N` `129`, `R` `93`, `L` `66`, `O` `27`, `S` `24`) with `190` operand words read from scratch and `32` words in registers; `W3` has no data-dependent branch, so every call executes this graph. The emission order is a depth-first post-order from the outputs: label `need(v) = max_k (k + k-th largest need among the predecessors of v)` (`1` for a leaf), roots (the output operations) in descending `(need, index)`, then every remaining operation in index order; the predecessors of an operation are visited in descending `need`, ties by ascending index; an operation with exactly two distinct predecessors carries one swap bit (`1` = visit its second predecessor first), the `1,673` such operations taken in index order. The swap bits, MSB first in hex (`1,673` bits padded with three zero bits): `15a4b8c66d13fe88f06fbc50d30e328f2093b9e1a1f6f0d0bf8fa386d36698bf3fbc07cfe1e4357929eeda0fe25bac26e3ed0386b26fe2dfc9101d3711ddf53ae5253ffedc57d625cc8a8d80fdbd996829b2e82687481e45f94d5af337f0a1233179956318e50dcbee9cadb9fc2fbb6e3cc840496cd65988601042118c021250007520102aa10453f7042a9cc1ee8a7254863970bd6a370034cd92f68f84979f05c63ee3df31c67dfa422202118401a8c2110c61188022bbbdd641a59c73755a134b62b0822aa84a50ad7348e7e49d571f8`. This order has `S_order = 502` loads plus stores per call (Belady, `64` registers), against `534` with all bits `0`, `546` for the filed D29P rule, `743` for the order of the program text and `443` for the best annealed order (not claimed). The count `502` is produced by the graph tracer and the allocator of Section 30 item 2 (`w3_spill47_d29.py` for the graph, `dfs_bits_sa.py` / `verify502.py` for the order and the count, both in the evidence); the program does not run an allocator or a schedule, so this part is modeled, not executed.
4. **The measurement.** `capped_w3.py` (Appendix C harness: four recording statements inserted into the text of `verify_hot_static_e2e`, result-identical on call 1, cap `B_max = 4,095`, a block's work stops at the first batch flush holding `>= 4,095` solutions) was run on `36,000` calls of `48` fresh `38`-round blocks (`1,728,000` blocks, seeds `4,000,000 .. 4,035,999`, sized before the run, no call dropped, `0` return mismatches): `360,407,083` capped solutions; `0.004277` `W3` calls and `0.000891` `Qp` sets per capped solution; `23,805` blocks (`1.38%`) reach the cap. Row at `S_order = 502`: `0.741330` ops/sol, per-unit `SE 0.000383` over `360` units of `100` consecutive calls; `99.9%` upper bound (stricter of the normal `0.742515`, Student-t `0.742524` and bootstrap `0.742516` bounds, `200,000` resamples, seed `3`) `0.742524`; charge `ceil_0.01(0.742524 x 1.005) = 0.75` ops/sol. The same harness gives a hot ratio-of-sums of `44.9299` (Appendix C: `45.0606` on seeds `3,000,000 ..`); the hot charge `46.910` of Section 28 is not re-derived and is kept.
5. **Program change** (`experiments/v3_rf1_r38.py`, `65,486 B`): relative to D29P, in `compute_exact_ledger()` the term `Dc("0.94")` becomes `Dc("0.75")` and the point-estimate row's `Dc("70.82")` becomes `Dc("70.63")` (the capped hot mean plus the call/ring/verify terms plus the measured mean `0.74` of the row). Nothing else in the program changes.
6. **What moves** (`compute_exact_ledger()`, `p_sol = 2.367543e-19`, `N_sol_req = 2.093478e+18` unchanged):

| Quantity | D29N2 / `4ea98b72` ledger | This filing |
|---|---:|---:|
| `ops_per_sol` | `70.275866` | **`71.025866`** |
| `time_log2` / scalar (`19.9958 < 20`: no memory term) | `55.62391` / `55.62391` | **`55.63880`** / **`55.63880`** |
| `T_online` | `2^55.58251` | `2^55.59783` |
| `h_work_exp_log10` | `6.443` | `6.452` |
| `sens_2x_hot_np` / `sens_scalar_nobitslice` | `56.34518` / `57.00461` | `56.35422` / `57.01034` |

7. **Reading the risk.** The row is participant-run with public seeds and is not organizer-executed. `S_order` is a modeled schedule of a graph traced from the program, priced by an allocator that the program does not contain; a better order would lower the charge (annealed `443`: `0.50` ops/sol, `time_log2 = 55.63385`), a worse one would raise it (the rule with all bits `0`, `534`: `0.89`, `55.64156`; the D29P order `546`: `0.94`, `55.64254`; program order `743`: `1.79`, `55.65918`); only the `502` order is claimed. The swap bits were found by a simulated-annealing search over the `1,673` bits (the program text and every number above depend only on the final bit string); the allocator reproduces `502` from the string alone. The `4 x 64`-bit `kcp` / `Qp` creation stores are counted at one store each, as in the earlier lump. The tail, `SUM_Q18`, `mu_req`, the memory layout and the call rates are those of Sections 4.2a, 28 and 29.
8. **Evidence.** Held in the research library: the measurement rows and units, the statistics tool, the traced graph, the order tool and its checker, and the swap-bit search record.

## 31. The Third Change of This Filing (D40A, on D29Q): The Step-18 Kernel Evaluates Its Profile Constants At Kernel Setup And Shares Partial Sums (`158 / 207 -> 125 / 168` Ops, Charge `233 -> 194`) -> `time_log2 = 55.63386`

1. **Direct Base & What Changes.** Builds on the direct filed base D29Q (`09930c5b-18c6-4e55-81c9-f43b7e11d776`, `55.63880`, program `65,486 B`, `71.025866` ops/sol) and changes `experiments/v3_rf1_r38.py` in six places: (i) `verify_step18_abort` binds the kernel's `vm.A/S/B/X/Br` to the local names `A, S, B, X, Br` (bytes only, no op); (ii) the kernel body `ker` below its first two lines (`14` lines of the base) is rewritten as `12` lines by the identities of item 2; (iii) `4` lines holding the profile constants the kernel uses are evaluated once at kernel setup, before the `128`-draw loop of `verify_step18_abort`; (iv) in `compute_exact_ledger()` the Step-18 charge `233.0` becomes `194.0` (`168` worst-case kernel ops `+ 26` m7 unpack); (v) the Trial 0 bound `s18w <= 207` becomes `s18w <= 168`; (vi) the point-estimate constant `Dc("70.63")` becomes `Dc("70.38")` (the same `39 x 0.006399 = 0.249561` ops/sol, so the information-only point estimate carries the new kernel). The hot loop, the `PCS` records, the RAM map (`17` regions, `1,045,504 B`, `memory_log2_bytes = 19.9958`), the W3 spill row of Section 30, the call rates and every other ledger term are unchanged. The program is `65,495 B <= 65,516 B`. The kernel lines (i)-(iii) are the same hunks that Section 30 of the D33 filing applied to a different base; the kernel text of D29Q is identical to that base's, so the receipts of item 4 are statements about this kernel.

2. **The Identities (all exact in `Z / 2^256`, so the corresponding `z7` and `de18` words and the `Maj_18` branch condition are `256`-bit identical to the base kernel's, not only in their low `32` bits; `x7q`, which is `x7` minus a constant, and the removed `e2` and `w1` have no counterpart in the base kernel).** (a) *Profile constants.* `aB`, `v5`, `z4`, `z5`, `CORE_A`, `CORE_E`, `CORE_AP`, `CORE_EP`, `K8`, `A_DIFF`, `DE16_DOM` are fixed numbers of the profile; the base kernel executed `x5 = v5 - K - (S1k(aB) + cK(aB, E6, E5))` and `fs1(x5)` on them at every call (`13 + 8` ops that touch no input), and `cK(v6, v5, aB)`, `mj(a6, z5, z4)`, `cK(e16p, u5, e14p)`, `S(e14p, aB)`, `A(z5, A_DIFF)` each with one or two constant operands. They are now evaluated once at kernel setup (before the `128`-draw loop, lines `705..708`) by the same expressions (the way the kernel's own line `(CORE_E[6] + K8[17]) & M32` is), and `cK(x, y, z) = z ^ (x & (y ^ z))` with constant `y, z` costs `B, X` (`2`), `mj(a6, z5, z4) = (a6 & (z5 ^ z4)) + (z5 & z4)` costs `B` plus a constant (the two terms have disjoint bits). (b) *Shared majority XORs.* `maj(x, y, z) = y ^ ((x ^ y) & (y ^ z))`; the three consecutive majorities `mj(Q0, Q1, Q2)`, `mj(a0, Q0, Q1)`, `mj(a1, a0, Q0)` share `Q0 ^ Q1` and `a0 ^ Q0`: `10` ops instead of `12`. (c) *Ring identities.* With `T1 = S0a(a0) + mj(a0, Q0, Q1)`, `D1 = a1 - T1` and `e1 = D1 + Q2` (same `3` ops as before), `w1 = e1 - Q2 - Q6 - K8[1] - U1 = D1 - Q6 - K8[1] - U1` and `w2 = (a2 + Q1 - S0a(a1) - mj(a1, a0, Q0)) - (Q1 + Q5 + K8[2]) - U2` where `Q1` is added and subtracted: it is removed (`e2` is no longer formed). (d) *Constants merged.* `x7 = fs1(x5) + aq + fs0(w2) + w1`, `z7 = t17 + x7 + t27`, `v7 = CORE_A[10] + t17 + x7`, `u7 = CORE_AP[10] + tp7 + x7` are sums: the shared partial sum `txq = (S1k(v6) + cK(v6, v5, aB)) + x7q` serves `z7` and `v7`, and the kernel-setup constants are folded into `CZ`, `CV`, `CU` (one add each). (e) The five-op rejection test, `e16p`, the two `S1a`, the two `cK` of the last line and the final mask are unchanged. The inputs that depend on the target `v` (`e6, a2, q1c, e4c, c0c, aq`, the words of the `PCS[v*4]` record) are used exactly as before, as free inputs of the kernel; no per-`v` word is added or derived.
3. **Enumerated Op Counts (Receipt: per-line trace of the program itself).** The kernel is straight-line apart from the one `Maj_18` branch, so the count of each line is the same on every call that reaches it.

3. **Enumerated Op Counts (Receipt: per-line trace of the program itself).** The kernel is straight-line apart from the one `Maj_18` branch, so the count of each line is the same on every call that reaches it.

| Base kernel line(s) | Ops | New kernel line(s) | Ops |
|---|---:|---|---:|
| `t17`, `t27` | `24` | (inside `txq`, `z7`) | |
| `a1`, `e4`, `a0` | `11` | `a1`, `a0` | `11` |
| `e0` | `14` | `p01`, `e0` | `14` |
| `e1`, `e2` | `30` | `pa0`, `D1`, `e1` | `14` |
| `w1` | `16` | (in `x7q`) | |
| `w2` | `16` | `w2` | `28` |
| `x5` | `13` | (kernel-setup constant) | `0` |
| `x7`, `z7` | `21` | `x7q` | `24` |
| | | `txq` | `11` |
| | | `z7` | `11` |
| `Maj_18` branch line | `13` | `Maj_18` branch line | `12` |
| **reject path (through the branch)** | **`158`** | | **`125`** |
| `e14p`, `u5`, `e16p` | `4` | `e16p` | `2` |
| `tp7` | `12` | (inside `u7`) | |
| `v7`, `u7` | `4` | `u7`, `v7` | `13` |
| `de18` | `28` | `de18` | `27` |
| final `Br` | `1` | final `Br` | `1` |
| **worst case (pass path)** | **`207`** | | **`168`** |

   The reject path saves `33` and the pass path `39` ops on every call (not on average). The kernel's own check of the final answer against the independently computed `Maj_18` and `dE_18` conditions (`rm`, `rd`) reports `0` mismatches.
4. **Checksummed Paired Receipts Embedded (`0` differences).** The base kernel and the new kernel are run on the same draws (same seeds, same reconstructed pairs) and the full `256`-bit values of `z7` (every draw) and `de18` (every pass-path draw) are compared; then the per-line counts of both kernels; then the organizer experiments of both programs.
```text
# 60 seeds (7,680 draws): base kernel vs new kernel, 256-bit z7 and de18
seeds 60 dbg_events 8321 pass_events(de18) 641 seed_mismatches 0 verify_mism_sum 0
old rej/pass max [158] [207] -> new [125] [168]
# 200 seeds (25,600 draws): base kernel vs new kernel, 256-bit z7 and de18
seeds 200 dbg_events 27716 pass_events(de18) 2116 seed_mismatches 0 verify_mism_sum 0
old rej/pass max [158] [207] -> new [125] [168]
# per-line operation counts of the base kernel and the new kernel (pass path)
== base program calls 128 pass-path 13 reject 115
   0  e6,a2,_,q1c,e4c,c0c=pc[:6];aq=pc[11]
  24  t17=vm.A(vm.A((CORE_E[6]+K8[17])&M32,S1k(v6)),cK(v6,v5,aB));t27=vm.A(S0k(a6),mj(a6,z5,z4))
  11  a1=vm.A(e5,q1c);e4=vm.S(e4c,cK(CORE_E[0],e6,e5));a0=vm.A(vm.A(e4,c0c),mj(CORE_A[0],a2,a1))
  14  e0=vm.A(a0,vm.S(vm.S(Q[3],S0k(Q[0])),mj(Q[0],Q[1],Q[2])))
  30  e1=vm.S(vm.A(a1,Q[2]),vm.A(S0a(a0),mj(a0,Q[0],Q[1])));e2=vm.S(vm.A(a2,Q[1]),vm.A(S0a(a1),mj(a1,a0,Q[0])))
  16  w1=vm.S(vm.S(e1,vm.A(vm.A(Q[2],Q[6]),K8[1])),vm.A(S1a(e0),cK(e0,Q[4],Q[5])))
  16  w2=vm.S(vm.S(e2,vm.A(vm.A(Q[1],Q[5]),K8[2])),vm.A(S1a(e1),cK(e1,e0,Q[4])))
  13  x5=vm.S(vm.S(v5,(CORE_A[8]+CORE_E[4]+K8[15])&M32),vm.A(S1k(aB),cK(aB,CORE_E[6],CORE_E[5])))
  21  x7=vm.A(vm.A(fs1(x5),aq),vm.A(fs0(w2),w1));z7=vm.A(vm.A(t17,x7),t27)
  13  if vm.Br(vm.B(vm.X(mj(z7,a6,z5),mj(z7,vm.A(a6,4),vm.A(z5,A_DIFF))),M32)):return False
   4  e14p=vm.X(aB,0x21000);u5=vm.X(v5,0x200);e16p=vm.B(vm.A(v6,DE16_DOM),M32)
  12  tp7=vm.A(vm.A((CORE_EP[6]+K8[17])&M32,S1k(e16p)),cK(e16p,u5,e14p))
   4  v7=vm.A(vm.A(CORE_A[10],t17),x7);u7=vm.A(vm.A(CORE_AP[10],tp7),x7)
  28  de18=vm.B(vm.S(vm.A(vm.A(vm.S(e14p,aB),S1a(u7)),cK(u7,e16p,u5)),vm.A(S1a(v7),cK(v7,v6,v5))),M32)
   1  RETURN-LINE (Br)
pass total 207 (return-line Br counted)
reject-call snapshots (last): 10
== new program calls 128 pass-path 13 reject 115
   0  e6,a2,_,q1c,e4c,c0c=pc[:6];aq=pc[11]
  11  a1=A(e5,q1c);a0=A(A(S(e4c,cK(CORE_E[0],e6,e5)),c0c),mj(CORE_A[0],a2,a1))
  14  p01=X(Q[0],Q[1]);e0=A(a0,S(S(Q[3],S0k(Q[0])),X(Q[1],B(p01,X(Q[1],Q[2])))))
  14  pa0=X(a0,Q[0]);D1=S(a1,A(S0a(a0),X(Q[0],B(pa0,p01))));e1=A(D1,Q[2])
  28  w2=S(S(S(S(S(S(a2,S0a(a1)),X(a0,B(X(a1,a0),pa0))),Q[5]),K8[2]),S1a(e1)),cK(e1,e0,Q[4]))
  24  x7q=A(S(S(S(A(fs0(w2),D1),Q[6]),S1a(e0)),cK(e0,Q[4],Q[5])),aq)
  11  txq=A(A(S1k(v6),X(aB,B(v6,DV))),x7q)
  11  z7=A(A(txq,A(S0k(a6),B(a6,K1B))),CZ)
  12  if Br(B(X(mj(z7,a6,z5),mj(z7,A(a6,4),Z5P)),M32)):return False
   2  e16p=B(A(v6,DE16_DOM),M32)
  13  u7=A(A(A(S1k(e16p),X(E14P,B(e16p,DKE))),x7q),CU);v7=A(txq,CV)
  27  de18=B(S(A(A(CD,S1a(u7)),cK(u7,e16p,U5)),A(S1a(v7),cK(v7,v6,v5))),M32)
   1  RETURN-LINE (Br)
pass total 168 (return-line Br counted)
reject-call snapshots (last): 9
# organizer experiments vs the base program (D29Q, same --self-test, PYTHONHASHSEED=0)
verify trial 0 pairs equal False differing observation keys: [('step18_worst_ops', 207, 168)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 71.025866, 70.776305), ('primary_scalar_score', 55.6388, 55.63386), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```
5. **Pointwise Dominance Charge (only the Step-18 term moves).** The hot-path charge `46.910`, the W3 row `0.75` and the `0.375` ring are unchanged (the hot loop is untouched). The Step-18 term is the declared rate times the charged worst case: `0.006399 x (168 + 26) = 0.006399 x 194.0 = 1.241406` ops/sol (base: `0.006399 x 233.0 = 1.490967`). Every call that reaches the kernel executes at most `168` kernel ops (`125` on a reject) against the charged `168`, so the charge dominates every call.
6. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 46.910 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.241406 + 0.015 = 70.776305`, `T_online = 2^55.59275`, `T_total = 2^55.63385481`, **`time_log2 = 55.63386`** (`Trial 0 hot_static_ops_per_sol = 38.816 < 45.25`, `step18_worst_ops = 168`, `cs_cube = (0, 238, 373)`, `rf1 = (6, 0, 48)`, `peak_ram_bytes = 1045504`, `memory_log2_bytes = 19.9958`, `h_work_exp_log10 = 6.449`, `sens_2x = 56.35122`, `sens_scalar = 57.00844`, `sens_pre_58p17 = 58.3935`). Scalar projection (`hashsmash-scalar-tm-v1`, memory term `0`): `55.63386`.
7. **Executed, Modeled, Assumed.** Executed (participant-run): the paired kernel runs of item 4 (`7,680` and `25,600` draws, `0` differences in the full `256`-bit `z7` and `de18`), the per-line op counts, and the organizer-style `--self-test` of this program (trial 0: `all_checks_ok = 1`, `step18_abort_mism = 0`, `step18_worst_ops = 168`). Modeled: nothing new. Assumed: the call rate `0.006399` and the `+26` m7 unpack are those of the base. Not re-measured: the hot-path measurement of Section 28 and the W3 measurement of Section 30.

## 32. The Fourth Change of This Filing (D40C, on D40A): The `Z1` Hit-Body Bit Test Uses One Mask Per Hit (`3 -> 2` Ops Per (Hit, Row), `+1` Per Hit); Appendix D Measures The Paired Saving On The Same `36,000` Calls (`hot_np = 46.910 -> 45.838541`) -> `time_log2 = 55.61248`

1. **Direct Base & What Changes.** Builds on the direct filed base D40A (`e1df9757-8885-4443-917d-02450c79db78`, `55.63386`, program `65,495 B`, `70.776305` ops/sol) and changes `experiments/v3_rf1_r38.py` in five places and nothing else: (i) in `verify_hot_static_e2e` the two lines of the `Z1` hit body `for ri in nz:` / `if vm.Br(vm.B(vm.R(s8[ri],L),1)):c8[ri]=vm.O(c8[ri],rm)` become `rm=REP16[sl];mk=vm.L(1,L)` (on the line of the base's `rm=REP16[sl]`) and `if vm.Br(vm.B(s8[ri],mk)):c8[ri]=vm.O(c8[ri],rm)`; (ii) in `compute_exact_ledger()` the hot charge `Dc("46.910")` becomes `Dc("45.838541")`; (iii) the `2x` sensitivity term `Dc("46.91")` becomes `Dc("45.838541")`; (iv) the Trial 0 sanity bound `(hps+b0ps)<46.91` becomes `<45.838541`; (v) the point-estimate constant `Dc("70.38")` becomes `Dc("69.30")` (`70.38 - 1.0796`, Appendix D mean). The program is `65,512 B <= 65,516 B`, sha256 `91671bfcf2d333f178bed3cafcc0288b9002f9727288d728f6bfe837ab39627b`, pure stdlib. The Step-18 kernel, the W3 row `0.75`, the ring `0.375`, every other charge, the layout and the memory (`1,045,504 B`, `19.9958`) are those of D40A.

2. **The Identity And The Exact Saving.** For a hit position `L` (`0 <= L < 256`) of the `256`-bit word `au` and a row word `s8[ri]` of the `256`-bit rows, `B(R(s8[ri], L), 1)` is nonzero exactly when bit `L` of `s8[ri]` is set, and `B(s8[ri], mk)` with `mk = L(1, L) = 2^L` (a `256`-bit word; `L < 256`, so no bit is lost) is nonzero under the same condition, so the branch is the same and the taken body `c8[ri] = O(c8[ri], rm)` is unchanged: the solution sets are identical (`mism = 0` on all `128` variants, Trial 0; and call by call in Appendix D). The base executes `R, B, Br` (`3` ops) per (hit, row); the new body executes `L` once per hit (`1`) and `B, Br` per row (`2`). With `p = len(nz)` nonzero rows the change is `1 + 2p - 3p = 1 - p` ops per hit, so the saving is exactly `p - 1` per hit (it is `-1` on a hit with `p = 0`, a cost that is included in every number below). All counts are executed `WordRAM256` operations of the hot function; nothing is modeled. Trial 0: `hot_static_ops_per_sol` `38.816 -> 38.105`, `hot_static_mism = 0`.

3. **Appendix D: The Paired Measurement (participant-run, public seeds, not organizer-executed).** The harness is the Appendix C harness of this entry (four recording statements inserted into the text of `verify_hot_static_e2e`, no control flow changed; cap `B_max = 4,095`; a block's work stops at the first batch flush at which the block holds at least `4,095` solutions, the whole flush charged; result-identical to the unmodified function on its first call, asserted). It is run on `36,000` calls (`48` blocks each, `1,728,000` blocks) at `HOT_SEED = 4,000,000 .. 4,035,999`, once with the D40C hot function (`60` rows of `600` calls) and compared call by call with the rows of the same harness on the base hot function over the same seeds. Per call the new and base rows agree on the capped solutions `S`, the uncapped solutions, the `W3` call count, the `Qp` set count and the number of capped blocks (**`0` differences in `36,000` calls**), so the flush sequence, the cap stop, the `W3` row, the ring and the cap-test charge of Appendix C are those of the base on every call and only `W` (the hot work to the cap) differs. The base rows were measured earlier on a program whose `verify_hot_static_e2e` and every function it calls are textually identical to D40A's (the top-level definitions that differ, `compute_exact_ledger`, `rv` and `verify_step18_abort`, are not called by it); to close the gap the D40A program itself was re-run with the same harness on `6` spread segments of `600` calls (`3,600` calls, `HOT_SEED = 4,000,000 + 600 x {0, 10, 20, 30, 40, 50} ..`): direct D40A rows vs capw3_rows: calls compared 3600 differences 0 []

```text
calls 36000 seeds 4000000 4035999 mismatch(S/Sunc/W3/capped vs base): 0 []
hot ratio capped base 44.9299 new 43.8503  saving 1.079587 ops/sol; uncapped saving 0.885536
per-call saving: min 3171 max 22714, calls with negative saving: 0
units of 100 calls: 360
STRICT_RATIO units 360 weight 360407083 ratio 1.079587 se 0.002611 LOWER normal 1.071519 t 1.071460 boot 1.071561 bound 1.071459
```

Per `100`-call unit (`value = sum over the unit of (W_base - W_new)`, `weight = sum of the capped solutions S`), the `360` units that the statistics tool read are shown as `12` block sums of `30` consecutive units (`value weight`). The raw `360`-row table is not reproduced (its sha256 is the first line of the block): it belongs to an intermediate measurement of an earlier change of the lineage, the statistic below was computed on the raw units and is not recomputable from the block sums (the totals are), and no term of the score of this filing depends on it, because the hot-path charge of this filing is the held-out measurement of the final program (Section 53, with Section 52 as its development-set precursor):

```text
# 12 blocks of 30 consecutive units, sums of (value, weight); raw 360-row table (value weight per line) sha256 c775662a72c118be742a725c51b9c6b34556f97088c8d6eb2be0f446e9d88e66; totals 389090710 360407083
32359521 29979923
32569120 30503060
32376129 30207756
32435359 29574591
32302353 30198231
32483036 30001440
32381813 29816959
32412869 30192859
32554910 29855180
32282643 30199202
32388886 29998154
32544071 29879728
```

The statistics tool is the stricter-of-three ratio bound of this entry (normal, Student-t with `359` degrees of freedom, bootstrap of `200,000` resamples of units with a fixed seed), run with `--lower` at `99.9%` and floored at `6` places because it is a credit; its built-in known-answer check (`--selftest`) printed `PASS` on the same run. The mean `1.079587` ops/sol (hot work per capped solution `44.9299 -> 43.8503`) is **not** credited; the credit is the bound **`1.071459`** ops/sol.

4. **The Charge.** The hot charge of Section 28 (`46.910`, the `99.9%` upper bound of the measured kernel times `1.005`, rounded up at `0.01`) is the charge of the base hot function. The new hot function does the same work except for the exact saving of item 2, which is a difference of two counts on identical solution sets and identical flushes, so the paired difference needs no yield, independence or uniformity assumption. The charge is the base charge less the credited lower bound: **`hot_np = 46.910 - 1.071459 = 45.838541`** ops per capped solution. The ring `0.375`, the `W3` row `0.75`, the cap-test and partial-flush terms already inside `46.910` and the Step-18, `RF1`, `cs_cube` and verify terms are unchanged.

5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 45.838541 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.241406 + 0.015 = 69.704846`, `T_online = 2^55.57074`, `T_total = 2^55.61247009`, **`time_log2 = 55.61248`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.61248`**. The change from D40A is `-0.02138` bit (`-1.071459` ops/sol at `about 0.0200` bit per op/sol).

6. **Sensitivities (Trial 1 of the final bytes, in this proof's current-state table):** point estimate `55.52561`, `2x hot_np` `56.32516`, zero bit-slicing `57.00023`, `H3` `-0.5` bit `56.10037`, `-1.0` bit `56.59176`, `H6` `58.39036`, zero enrichment `56.30256`; the Hoeffding work exponent is `2.73e6` (`log10 = 6.435`). The information-only rows (`hot_np = 47.20`, `51.85`) are the same alternative absolute charges as before and now sit `+0.02711` and `+0.11607` bits above the primary.

7. **Text Corrections (no number of the filed D40A changes except through the ledger above).** (a) The Trial 0 sentence of the current-state description now reads `125/168 <= 168` for the Step-18 early-abort (D40A's Section 4 text still read `158/207 <= 207`, the kernel of D29Q; the program and its bound were already `168`). (b) The Section 3 item 3 total, which still read `70.565866` and `207 + 26 = 233`, now reads `69.704846` and `168 + 26 = 194`. (c) The text of Sections 28, 30 and 31 and Appendix C is history of the base and is not rewritten; it describes the hot function before the change of this section.

8. **Organizer-Style Experiments Against The Base Program (D40A, same `--self-test`, `PYTHONHASHSEED=0`; the output sha256 of the final bytes is `d81a266db19eb5fd2908743826f3f5acff4e8e94d9fb21343d1c86b58d930728`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 38.816, 38.105)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 70.776305, 69.704846), ('primary_time_log2', 55.63386, 55.61248), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

9. **Reading The Risk.** The row is participant-run with public seeds and is not organizer-executed. The credit is a paired difference measured on the program's own hot function, taken at the stricter-of-three `99.9%` lower bound and floored; the mean is not credited and the saving is `p - 1` per hit, so a call whose hits have few nonzero rows saves little (the smallest per-call saving was `3,171` ops and none was negative). The rows of the base side are read from an earlier measurement and cross-checked against a direct re-run of D40A (`3,600` calls, `0` differences). If the hit-row count `p` of an organizer-seeded block were lower than here, the credit would shrink toward `0`; it can not become a cost larger than `1` op per hit.

10. **Executed, Modeled, Assumed.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 38.105`), the `36,000` paired hot-function calls (`0` differences in `S`, uncapped solutions, `W3` calls, `Qp` sets and capped blocks), the `3,600` direct base calls, the statistics tool and its known-answer check. Modeled: nothing. Assumed: the Appendix C charge convention for the base hot work (unchanged, Sections 28 and Appendix C) and the `H1`-`H6` hypotheses of Sections 6-8, none of which the change touches.

## 33. The Fifth Change of This Filing (D40D, on D40C): The Hit Enumerator `Z1` Scans `6`-Bit Chunks Of Each `64`-Bit Quarter (`19.20 -> 9.05` Ops Per Hit On The Audited Masks); Appendix E Measures The Paired Saving On The Same `36,000` Calls (`hot_np = 45.838541 -> 43.808367`) -> `time_log2 = 55.57107`

1. **Direct Base & What Changes.** Builds on the direct filed base D40C (`7618d7a3-be92-4a75-9da8-be4c8a8cbe91`, `55.61248`, program `65,512 B`, `69.704846` ops/sol) and changes `experiments/v3_rf1_r38.py` in four places and nothing else: (i) the function `Z1` (the `256`-bit hit enumerator of the hot path) is replaced by the text of item 2 (the program becomes `65,300 B <= 65,516 B`, sha256 `8c5d45fb74f3ea988b6d2fe96d281aee2869a341b8cfb9df8c915d33cd651847`); (ii) in `compute_exact_ledger()` the hot charge `Dc("45.838541")` becomes `Dc("43.808367")` and the `2x` sensitivity term `Dc("45.838541")` becomes `Dc("43.808367")`; (iii) the Trial 0 sanity bound `(hps+b0ps)<45.838541` becomes `<43.808367`; (iv) the point-estimate constant `Dc("69.30")` becomes `Dc("67.25")` (`69.30 - 2.05`, the Appendix E mean saving). The `Z1` hit-body test of D40C, the Step-18 kernel, the W3 row `0.75`, the ring `0.375`, every other charge, the layout and the memory (`1,045,504 B`, `19.9958`) are unchanged.

2. **The New Enumerator And Why It Returns The Same Positions.** Old: for each quarter `q` of `64` bits, while `q != 0`, find the lowest set bit by testing the low `32`, `16` and `6` bits (`B` + `Br` each, with a shift and an add when the half is empty), read its index from the `CTZ6` table, and clear it with `B(q, S(q, 1))`. New:

```python
def Z1(vm,mask):
 out=[]
 for qi in rg(4):
  t=vm.B(vm.R(mask,qi*64),M4)if qi else vm.B(mask,M4);o=qi*64
  while vm.Br(t):
   v=vm.B(t,63)
   while vm.Br(v):x=vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7);out.append(vm.A(o,x)if o else x);v=vm.B(v,vm.S(v,1))
   t=vm.R(t,6);o+=6
 return out
```

For each quarter, the loop visits the `6`-bit chunks of `t` from the low end (`o` is the bit offset of the current chunk, a program constant at generation time; the `A` that adds it is executed whenever `o != 0`) [CORRECTED in Section 34 item 2: `o` was a program-level counter, not a constant], stops when the rest of the quarter is zero, and inside a chunk visits its set bits from the lowest with the same table and the same clear step as `Z2` (which is already priced and audited in this program for the `18`-bit words). Every set bit of the quarter is therefore visited exactly once, in ascending order, with index `o + ctz6(chunk)` equal to its bit position; the old enumerator also returns the set bits of each quarter in ascending order, so the returned lists are equal. All operations are executed `WordRAM256` operations of the program; the number of loop iterations depends on the mask only through the same `Br` tests the old text had. Receipt (equivalence, executed): masks 52297 hits 3776799; old==new==sorted bit positions on all: True (bad 0); ops old 72511321 new 34167251 (19.20 vs 9.05 per hit)

3. **Appendix E: The Paired Measurement (participant-run, public seeds, not organizer-executed).** The harness is the Appendix C harness of this entry (unchanged, as in Appendix D of Section 32). It is run on `36,000` calls (`48` blocks each, `1,728,000` blocks) at `HOT_SEED = 4,000,000 .. 4,035,999` with the D40D hot function (`60` rows of `600` calls) and compared call by call with the rows of the same harness on the D40C hot function over the same seeds (the `60` rows of Appendix D). Per call the two sets of rows agree on the capped solutions `S`, the uncapped solutions, the `W3` call count, the `Qp` set count and the number of capped blocks (**`0` differences in `36,000` calls**), so the flush sequence, the cap stop, the `W3` row, the ring and the cap-test charge are those of D40C on every call and only `W` (the hot work to the cap) differs: 

```text
calls 36000 seeds 4000000 4035999 mismatch(S/Sunc/W3/QP/capped vs D40C rows): 0 []
hot ratio capped D40C 43.8503 D40D 41.8046  saving 2.045673 ops/sol; uncapped saving 1.677504
per-call saving: min 5155 max 44391, calls with negative saving: 0
units of 100 calls: 360
STRICT_RATIO units 360 weight 360407083 ratio 2.045673 se 0.004978 LOWER normal 2.030288 t 2.030174 boot 2.030373 bound 2.030174
```

Per `100`-call unit (`value = sum over the unit of (W_D40C - W_D40D)`, `weight = sum of the capped solutions S`), the `360` units that the statistics tool read are shown as `12` block sums of `30` units (`value weight`; raw table not reproduced, sha256 in the first line, same reading as Section 32 item 3):

```text
# 12 blocks of 30 consecutive units, sums of (value, weight); raw 360-row table (value weight per line) sha256 f05955a2e41b296c6723e6dd5f39acfd6ec2db395a308dacb907a280aeff577d; totals 737274866 360407083
61308860 29979923
61764811 30503060
61347981 30207756
61445716 29574591
61200965 30198231
61559625 30001440
61359390 29816959
61432235 30192859
61693065 29855180
61169670 30199202
61338161 29998154
61654387 29879728
```

The statistics tool is the stricter-of-three ratio bound of this entry (normal, Student-t with `359` degrees of freedom, bootstrap of `200,000` resamples of units with a fixed seed), run with `--lower` at `99.9%` and floored at `6` places because it is a credit; its built-in known-answer check printed `PASS` on the same run. The mean (2.045673 ops/sol; hot work per capped solution `43.8503 -> 41.8046`) is **not** credited; the credit is the bound **`2.030174`** ops/sol.

4. **The Charge.** The hot charge `45.838541` of Section 32 is the charge of the D40C hot function. The D40D hot function does the same work except for the enumerator, a difference of two executed counts on identical solution sets and identical flushes, so the paired difference needs no yield, independence or uniformity assumption. The charge is the D40C charge less the credited lower bound: **`hot_np = 45.838541 - 2.030174 = 43.808367`** ops per capped solution. The ring `0.375`, the `W3` row `0.75`, the cap-test and partial-flush terms already inside the charge and the Step-18, `RF1`, `cs_cube` and verify terms are unchanged.

5. **Recomputed Exact Ledger (`compute_exact_ledger()`):** `ops_per_sol = 43.808367 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.241406 + 0.015 = 67.674672`, `T_online = 2^55.52810`, `T_total = 2^55.57106042`, **`time_log2 = 55.57107`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.57107`**. The change from D40C is `-0.04141` bit.

6. **Sensitivities (Trial 1 of the final bytes, in this proof's current-state table):** point estimate `55.48360`, `2x hot_np` `56.27447`, zero bit-slicing `56.98454`, `H3` `-0.5` bit `56.05861`, `-1.0` bit `56.54974`, `H6` `58.38439`, zero enrichment `56.26068`; the Hoeffding work exponent is `2.57e6` (`log10 = 6.410`).

7. **Organizer-Style Experiments Against The Base Program (D40C, same `--self-test`, `PYTHONHASHSEED=0`; the sha256 of the final output, LF line endings, is `dce74d858b0030eda6ff6712bbeecbd7a602cc22e80b6607c7fc513825abaad1`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 38.105, 36.764)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.704846, 67.674672), ('primary_time_log2', 55.61248, 55.57107), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Reading The Risk.** The row is participant-run with public seeds and is not organizer-executed. The credit is a paired difference measured on the program's own hot function at the stricter-of-three `99.9%` lower bound, floored; the mean is not credited. The saving is largest on masks with many hits per word; a block with fewer hits per word saves less (the smallest per-call saving was in the table above and none was negative). The base side of the pairing is the Appendix D measurement of D40C, replayed on the other machine on `8` segments (`4,800` calls) with identical rows.

9. **Executed, Modeled, Assumed.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 36.764`), the equivalence run of item 2, the `36,000` paired hot-function calls (`0` differences in `S`, uncapped solutions, `W3` calls, `Qp` sets and capped blocks), the statistics tool and its known-answer check. Modeled: nothing. Assumed: the Appendix C charge convention (unchanged) and the `H1`-`H6` hypotheses of Sections 6-8, none of which the change touches.

## 34. The Sixth Change of This Filing (D40F, on D40D): `Z1` Is A Static Unroll; The Scalar Host Arithmetic Of The Hot Path Is Charged As Executed Operations (`hot_np = 43.808367 -> 46.066796`) -> `time_log2 = 55.61706`

1. **Why.** An independent audit of the ladder (a finding of the review seat, source and counter audit of the staged D40A, D40C and D40D programs) found data-dependent scalar work in the hot function that is executed by the Python text but is not a `vm` operation and not inside a stated allowance: the chunk counter `o += 6` that D40D introduced (and that Section 33 item 2 wrongly called a generation-time constant); the per-hit ordinal `sl += 1` with its table read `REP16[sl]` and the `sl == 16` test; `ln = bl + b4`; the `aG` shift/OR with its `_CP` read; the DFS step `k += 1`; the stores into the hit and `p18` buffers; and the bound test of the batch-unpack loop. This section removes the counter by a static unroll and charges the rest, at the exhibited sites, as executed operations. It changes no algorithm, no output and no layout.

2. **`Z1` As A Static Unroll (correction of Section 33 item 2).** A `64`-bit quarter has `11` chunks of `6` bits (`10 x 6 + 4`):

```python
def Z1(vm,mask):
 out=[]
 for qi in rg(4):
  t=vm.B(vm.R(mask,qi*64),M4)if qi else vm.B(mask,M4)
  for c in rg(11):
   if not vm.Br(t):break
   v=vm.B(t,63);o=qi*64+c*6
   while vm.Br(v):x=vm.B(vm.R(CTZ6_REG,vm.L(v,2)),7);out.append(vm.A(o,x)if o else x);v=vm.B(v,vm.S(v,1))
   t=vm.R(t,6)
 return out
```

The Python loops over `qi` and `c` are generation-time unrolling of straight-line code (the same device as the `for qi in rg(4)` over the quarters elsewhere and the explicit chunk loops of `Z2`); in block `(qi, c)` the shift `R(t, 6)`, the table chunk `B(t, 63)` and the offset `o = qi*64 + 6c` are immediates, and the only data-dependent step is the exit test `Br(t)` before each block. The iteration number of Section 33's `while` loop equals `c` on every execution, so the returned positions are identical; the one `Br(t)` after the last chunk of a quarter is not executed, so the count is the same or lower. Receipt (executed, D40C `Z1` against this `Z1`): masks 52297 hits 3776799; old==new==sorted bit positions on all: True (bad 0); ops old 72511321 new 34046641 (19.20 vs 9.01 per hit).

3. **The Charged Sites (executed events, `1` op per scalar primitive).** In `verify_hot_static_e2e` of the final program:

| Site (program text) | Scalar primitives executed | Charge | Implemented as |
|---|---|---:|---|
| hit body: `rm = REP16[sl]`, `sl += 1`, `if sl == 16`, `sb8.append(...)` | table read, add, compare-branch, store | `4` per hit | `vm.ops += 4` |
| `ln = bl + b4` (data `b4`) | add | `1` per use | `ln = vm.A(bl, b4)` |
| `pb.append(p18)` | store into the `p18` buffer | `1` per `p18` | `vm.ops += 1` |
| `pp = _CP[kk]` | table read | `1` per path entry | `vm.ops += 1` |
| `aG |= (1 << pp)` | shift, or | `2` per full-word entry | `aG = vm.O(aG, vm.L(1, pp))` |
| DFS `while k < 30` step (`k += 1`) | add | `1` per step | `vm.ops += 1` |
| batch-unpack loop `for ih in rg(nh)` (static arms over the `<= 128` slots, `r, c` immediates) | bound test | `1` per slot | `vm.ops += 1` |

Event rates in the `62,708` solutions of `HOT_SEED = 4,000,000 .. 4,000,005` (executed counts of the final text; the paired measurement of item 5 uses `36,000` calls): solutions 62708 (HOT_SEED 4,000,000..4,000,005); events per solution: hit 0.1690 (10,598), ln 0.2356 (14,777), pb 0.5000 (31,354), eh 0.0566 (3,550; of which full-word 0.0275, 1,724), dfs 0.0948 (5,944), ih 0.4791 (30,044)

Implied price from these rates: `4 x 0.1690 + 0.2356 + 0.5000 + 0.0566 + 2 x 0.0275 + 0.0948 + 0.4791 = 2.10` ops/sol; the measured paired figure is item 5. **Not priced, with the allowance that covers it:** the output appends `ak.append(...)` of found solutions (the solution list is the output of the attack, not an operation of its search; its words are the `W3` result words already read by the counted `R`/`B`), the Python list and slicing scaffolding of the flush (`pb[:128]`, `len(pb)`; covered by the flush charge `2` per flush and the ring allowance `0.375`, whose `32` operations per flush are the ring read), and the DFS stack `sK` push/pop (covered by the `18` operations charged on each split arm). The eight-row selector `for ri in nz` and the quarter and slot indices of the final extraction (`qi*4 + ss`, `si << 4`) run over fixed ranges of at most `8`, `4` and `4` values and are generation-time unrolling with guards that are already `vm.Br` tests.

4. **Program Changes.** Relative to D40D, `experiments/v3_rf1_r38.py` changes in these places and nothing else: the text of `Z1` (item 2); the seven sites of item 3 (`vm.ops += 4`, `vm.A(bl, b4)`, `vm.ops += 1` before `pb.append`, `vm.ops += 1` before `pp = _CP[kk]` with `aG = vm.O(aG, vm.L(1, pp))`, `vm.ops += 1` at the head of the DFS step, `vm.ops += 1` in the unpack loop); in `compute_exact_ledger()` the hot charge `Dc("43.808367")` becomes `Dc("46.066796")` and the `2x` sensitivity term likewise; the Trial 0 bound `(hps+b0ps)<43.808367` becomes `<46.066796`; the point-estimate constant `Dc("67.25")` becomes `Dc("69.50")` (plus the Appendix F mean). The program is `65,399 B <= 65,516 B`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`.

5. **Appendix F: The Paired Measurement (participant-run, public seeds, not organizer-executed).** The harness is the Appendix C harness of this entry (unchanged). It is run on `36,000` calls (`48` blocks each, `1,728,000` blocks) at `HOT_SEED = 4,000,000 .. 4,035,999` with the final hot function (`60` rows of `600` calls) and compared call by call with the rows of the same harness on the D40D hot function over the same seeds (Appendix E). Per call the two sets of rows agree on the capped solutions `S`, the uncapped solutions, the `W3` calls, the `Qp` sets and the capped blocks (**`0` differences in `36,000` calls**), so only `W` differs, by exactly the executed operations of items 2-4:

```text
calls 36000 seeds 4000000 4035999 mismatch(S/Sunc/W3/QP/capped vs D40D rows): 0 []
hot ratio capped D40D 41.8046 D40F 44.0562  extra 2.251563 ops/sol; uncapped extra 2.068648
per-call extra: min 3822 max 66849, calls with negative extra: 0
units of 100 calls: 360
STRICT_RATIO units 360 weight 360407083 ratio 2.251563 se 0.002186 UPPER normal 2.258317 t 2.258367 boot 2.258429 bound 2.258429
```

Per `100`-call unit (`value = sum over the unit of (W_new - W_D40D)`, `weight = sum of the capped solutions S`), the `360` units that the statistics tool read are shown as `12` block sums of `30` units (`value weight`; raw table not reproduced, sha256 in the first line, same reading as Section 32 item 3):

```text
# 12 blocks of 30 consecutive units, sums of (value, weight); raw 360-row table (value weight per line) sha256 c2ecd52a084102497cff05db8362440625f2bc266feec59bf4b1377fd7cb4770; totals 811479350 360407083
67494621 29979923
68403591 30503060
67767865 30207756
66998708 29574591
67768082 30198231
67668934 30001440
67284704 29816959
67905314 30192859
67514326 29855180
67626283 30199202
67615704 29998154
67431218 29879728
```

The statistics tool is the stricter-of-three ratio bound of this entry run with `--upper` at `99.9%` and ceilinged at `6` places because it is a charge; its known-answer check printed `PASS` on the same run. The mean extra work (2.251563 ops/sol; hot work per capped solution `41.8046 -> 44.0562`) is below the charged bound **`2.258429`** ops/sol.

6. **The Charge And The Ledger.** **`hot_np = 43.808367 + 2.258429 = 46.066796`** ops per capped solution (the D40D charge plus the upper bound of item 5; the ring `0.375`, the `W3` row `0.75` and every other term are unchanged). `ops_per_sol = 46.066796 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.241406 + 0.015 = 69.933101`, `T_online = 2^55.57546`, `T_total = 2^55.61705237`, **`time_log2 = 55.61706`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.61706`**; the change from D40D is `+0.04599` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.52965`, `2x hot_np` `56.33075`, zero bit-slicing `57.00198`, `H3` `-0.5` bit `56.10499`, `-1.0` bit `56.59641`, `H6` `58.39103`, zero enrichment `56.30719`; Hoeffding work exponent `2.74e6` (`log10 = 6.438`).

7. **Organizer-Style Experiments Against The Base Program (D40D, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `7212aabfc85d509738132687dc88cbe9fe4bf06729a643fd46b8901541f10817`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 36.764, 38.56)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 67.674672, 69.933101), ('primary_time_log2', 55.57107, 55.61706), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Reading The Risk.** The row is participant-run with public seeds and is not organizer-executed. The charge is a paired difference of two exact executed counts at the stricter-of-three `99.9%%` upper bound; the prices are one operation per scalar primitive, the same unit as every `vm` operation of the ledger. Sites that the audit lists as static-unroll candidates (`ri`, `qi`, `ss` and the like) are treated as generation-time unrolling because their ranges are fixed and their guards are counted tests; a reviewer who wants them priced as executed adds are given the event rates of item 3 to price them. The unpriced items of item 3 are named with the allowance that covers each.

9. **Executed, Modeled, Assumed.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 38.560`), the equivalence run of item 2, the event counts of item 3, the `36,000` paired hot-function calls, the statistics tool and its known-answer check. Modeled: nothing. Assumed: the Appendix C charge convention for the base hot work and the `H1`-`H6` hypotheses, none of which this section touches.

## 35. The Seventh Change of This Filing (D40H, on D40F): The Hot-Path Seeds Are Precommitted (Derived From The Frozen D40F Program) And The Charge Is One Direct Measurement On Them (`hot_np = 46.066796 -> 45.91`) -> `time_log2 = 55.61391`

1. **Why.** The review of D40F rated the hypothesis H8 (public-seed selection validity) unsupported for lack of a secret holdout nonce or a demonstrated precommitment. The seeds of the earlier hot-path measurements (Appendix C: `3,000,000 .. 3,035,999`, from the base entry; Appendices D-F: `4,000,000 .. 4,035,999`, ours) were fixed in writing before the runs but were chosen by an author who could also read the interim results. This section removes that freedom for the number that sets `hot_np`.

2. **The Precommitment Rule.** Let `P_F` be the bytes of the filed D40F program (`experiments/v3_rf1_r38.py` of the entry `e472a878-481c-481c-8ba4-9355b6bbee39`, `65,399 B`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`). For `i = 0 .. 35,999` the seed of call `i` is `seed_i = int.from_bytes(SHA256(P_F || i.to_bytes(8, 'big'))[:8], 'big')`, and `HOT_SEED = seed_i` in the harness (`random.Random(seed_i)` draws the `48` first blocks of the call). `P_F` was filed and public before this run was written; the seeds are a deterministic function of it; the size (`36,000` calls), the order, the charge rule of item 3 and this derivation were fixed before the first call was run; no call was dropped or re-run; the harness derives the seeds itself from the file (`capped_pc.py <program> <first_index> <n_calls> <seedfile>`), so a reader reproduces any call from `P_F` and `i` alone.

3. **The Measurement (Appendix G; participant-run, not organizer-executed).** The harness is the Appendix C harness with the recording statements of Appendix C (block start; batch flush; operation counter at the first flush at which the block holds `>= 4,095` solutions; solution count at block end) and with the flush recording extended to count each flush and its solutions. It measures the hot function of the final program (`verify_hot_static_e2e` with every function it calls; the final program differs from `P_F` only in the ledger constants that the measured function does not read), per call (`48` blocks), by the rule of Appendix C: capped solutions `min(s, 4,095)`; a block's work stops at the first flush that reaches the cap (the whole flush charged); plus `4` operations per charged flush and `1` per block for the cap test, plus the uncovered part of the ring read, `max(0, 32 - 0.125 x s_f)` per flush of `s_f` solutions (the ring read costs `32` operations per flush; the ring allowance covers `32` per `256` solutions); `b0 = 77,927 / (256 y)` with `y` the smaller of the measured capped yield and `209.33`; `SE` the clustered standard error of the ratio estimator with each call one cluster; charge `ceil_0.01(UCB99.9 x 1.005)` with `UCB99.9 = R + b0 + 3.0902 x SE`. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15942473819 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 44.0790  SE 0.0449  b0 1.4543 (y=209.3051)  hot_np mean R+b0 45.5334  99.9% UCB 45.6722  charge ceil_0.01(UCB x 1.005) = 45.91
full work: R 49.2356 SE 0.0550 mean 50.6899 UCB 50.8598 charge 51.12
99% / 99.99% UCB: 45.6379 / 45.7005
first half / second half hot_np mean: 45.6078 / 45.4595
50 shards: min 44.75 max 46.13 sd 0.335
shard list: 45.76, 45.38, 45.15, 45.89, 45.85, 45.96, 45.32, 45.70, 45.84, 45.80, 46.00, 45.29, 46.06, 45.64, 45.97, 45.83, 45.60, 45.34, 45.23, 45.42, 45.26, 45.50, 46.02, 44.75, 45.75, 45.49, 44.97, 45.20, 45.96, 45.73, 45.28, 45.64, 45.42, 46.13, 45.65, 45.21, 45.85, 45.02, 46.02, 45.55, 45.36, 45.20, 45.19, 45.25, 45.83, 45.66, 45.39, 45.39, 45.03, 45.18
```

4. **The Charge And The Ledger.** **`hot_np = 45.91`** ops per capped solution (the charge of the table above; the ring `0.375`, the `W3` row `0.75` and every other term are unchanged). `ops_per_sol = 45.91 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.241406 + 0.015 = 69.776305`, `T_online = 2^55.57222`, `T_total = 2^55.61390621`, **`time_log2 = 55.61391`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.61391`**; the change from D40F is `-0.00315` bit. The earlier chain (base charge `46.910` less the paired credits of Sections 32-33 plus the priced host work of Section 34) gave `46.066796`; the direct measurement replaces it and none of those credits enters the charge any more (the sections remain as the derivation of the program changes). Sensitivities (Trial 1 of the final bytes): point estimate `55.52743`, `2x hot_np` `56.32692`, zero bit-slicing `57.00078`, `H3` `-0.5` bit `56.10182`, `-1.0` bit `56.59321`, `H6` `58.39057`, zero enrichment `56.30401`; Hoeffding work exponent `2.73e6` (`log10 = 6.436`).

5. **H8 After This Change (stated in the claim).** The hot-path charge is a direct measurement on seeds derived from a frozen public file. The seeds of the other audits are NOT re-derived and are not claimed to be precommitted: `SUM_Q18` (Appendix A: `500,000` live blocks, the `100,000`-entry held-out run), `q_19` and `q_tail_real` (Appendix B, `64` replicates), the call rates, and the `H1`-`H7` inputs keep the public seeds of the base entries, were not re-run by this filing, and keep the sensitivities of Section 7 (`SUM_Q18 = 1,488`, `q_tail` `-0.5` / `-1.0` bit).

6. **Organizer-Style Experiments Against The Base Program (D40F, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `6431998a96244ee511b1f38b30c6387e2d2dfefefd865136a1f4fba2eecf82c1`):**

```text
verify trial 0 pairs equal True differing observation keys: []
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.933101, 69.776305), ('primary_time_log2', 55.61706, 55.61391), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

7. **Reading The Risk.** The row is participant-run and is not organizer-executed. The number is a clustered-normal `99.9%` upper bound times `1.005`, rounded up at `0.01`; a different set of `36,000` seeds would give a different but statistically close number (the `50` shard values above show the spread). The cap test and the ring extra are priced by the formulas of item 3, which are this filing's reading of the Appendix C text. The program text is unchanged except for four constants, so the executed operation counts of Sections 32-34 are those of D40F.

8. **Executed, Modeled, Assumed.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 38.560`), the `36,000` precommitted calls of Appendix G with the first call checked against the unmodified function, the statistics. Modeled: nothing. Assumed: the Appendix C charge rule, and the `H1`-`H7` hypotheses of Sections 6-8.

## 36. The Eighth Change of This Filing (D40I, on D40H): The Step-18 Kernel Reads Three Per-Record Derived Words (`125/168 -> 119/162` Operations, Charge `194.0 -> 188.0`) -> `time_log2 = 55.61314`

1. **What Is Computed.** For every record `p` of the per-`v` table `PCS` (`p[0] = e6`, `p[1] = a2`, `p[5] = ca0`; `128` records) the program builds, in the same table-build loop family as `PCS` itself, `PCD[p] = (Cv0, K1, Ca2)` with `Cv0 = (p[5] - (CORE_E[0] & p[0]) + (CORE_A[0] & p[1])) mod 2^256`, `K1 = CORE_A[0] ^ p[1]` and `Ca2 = (p[1] - K8[2]) mod 2^256`. They are functions of the record words and of the constants `CORE_E[0]`, `CORE_A[0]`, `K8[2]` only; the program asserts `len(PCS[0]) + 3 <= 16`, i.e. the three words fit in the unused pad of the `16`-word record, so no region of the layout of Sections 4.2a and 29 grows (`peak_ram_bytes = 1,045,504`).

2. **What Changes In The Kernel.** D40H computed `a0 = A(A(S(e4c, cK(CORE_E[0], e6, e5)), c0c), mj(CORE_A[0], a2, a1))` from `pc[:6]`; D40I computes `a0 = A(S(A(e4c, Cv0), B(e5, M256 ^ CORE_E[0])), B(a1, K1))` from `pc[3:5]` and the pad words, and starts `w2` from `Ca2` instead of `S(a2, ...)` followed by the subtraction of `K8[2]`. These are the same modular identities: the choice and majority terms split into bit-disjoint parts, `ch(E0, e6, e5) = (E0 & e6) + (~E0 & e5)` and `maj(A0, a2, a1) = (A0 & a2) + ((A0 ^ a2) & a1)`, so `a0 = (e4c + Cv0) - (e5 & ~E0) + (a1 & K1)` with the record-only parts `Cv0 = ca0 - (E0 & e6) + (A0 & a2)`, `K1 = A0 ^ a2` folded into the pad words, and `Ca2 = a2 - K8[2]` takes the place of `a2` and the later subtraction of `K8[2]` in `w2`; the per-call operation count falls by `6`: reject path `125 -> 119`, worst case `168 -> 162`, with the same `+26` for the `m7` unpack, so the charge is `162 + 26 = 188.0` (the Trial 0 bound is `s18w <= 162`).

3. **Equivalence And The New Worst Case (participant-run, not organizer-executed).** Both kernels were run on the same draws (same stream) against the scalar reference, with `rg(128)` replaced by the draw count; the first block is `4` seeds of `6,400` draws on record `0` (the record the program's Trial 0 uses), the second is every one of the `128` records with `100` draws each; the worst-case operation counts are the maxima over all draws:

```text
D40H seed 1 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 125, 168)
D40I seed 1 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 119, 162)
D40H seed 2 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 125, 168)
D40I seed 2 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 119, 162)
D40H seed 3 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 125, 168)
D40I seed 3 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 119, 162)
D40H seed 4 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 125, 168)
D40I seed 4 draws 6400 (mismatches vs scalar reference, max reject-path ops, max pass-path ops) = (0, 119, 162)
records 128 draws each 100
records with a mismatch: 0 of 128 ; draws per program 12800 ; D40H max (reject, pass) ops (125, 168) ; D40I max (reject, pass) ops (119, 162) 
ALL_RECORDS_ZERO_MISMATCH
```

No draw gave a mismatch in either program, so the new kernel returns the identical boolean on `25,600 + 12,800` draws and the worst case `162` (reject `119`) was not exceeded on any record; the D40H maxima `168` / `125` are reproduced by the same runs.

4. **The Ledger.** `ops_per_sol = 45.91 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.203012 + 0.015 = 69.737911` (the hot-path charge `hot_np = 45.91` of Section 35 and every other term are unchanged), `T_online = 2^55.57142`, `T_total = 2^55.61313478`, **`time_log2 = 55.61314`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.61314`**; the change from D40H is `-0.00077` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.52743`, `2x hot_np` `56.32645`, zero bit-slicing `57.00048`, `H3` `-0.5` bit `56.10104`, `-1.0` bit `56.59243`, `H6` `58.39046`, zero enrichment `56.30323`; Hoeffding work exponent `2.73e6` (`log10 = 6.436`); without work truncation at the cap (`hot_np = 51.12`) `55.71422`.

5. **Organizer-Style Experiments Against The Base Program (D40H, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `1a198a5108dc3f265be6077130701683d732fb04ff367761a9a5d754b53c9e1a`):**

```text
verify trial 0 pairs equal False differing observation keys: [('step18_worst_ops', 168, 162)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.776305, 69.737911), ('primary_time_log2', 55.61391, 55.61314), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

6. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `step18_worst_ops = 162`, `hot_static_ops_per_sol = 38.560`) and the equivalence runs of item 3. Modeled: nothing new. Assumed: the precommitted hot-path measurement and charge rule of Section 35, the `H1`-`H7` hypotheses of Sections 6-8, and that the three per-record words are table-build values held in the record pad like the record words `pc[0..11]` themselves (the table `PCS` is likewise built by the program outside the counted operations). A reviewer who charges the derivation of `PCD` as executed work would add `128 x 6` scalar operations once, which is negligible against the `2^50.48` preprocessing; no online operation is hidden, since every read of a pad word by the kernel is a record read of the kind the kernel already did (`6` record words are read instead of `7`).

## 37. The Ninth Change of This Filing (D40J, on D40I): `e4c` Is Folded Into The Per-Record Word `Cv0` (`119/162 -> 118/161` Operations, Charge `188.0 -> 187.0`) -> `time_log2 = 55.61301`

1. **What Is Computed.** Section 36 builds for every record `p` of `PCS` (`128` records) `PCD[p] = (Cv0, K1, Ca2)`. D40J changes one entry of that table line: `Cv0' = (p[4] + p[5] - (CORE_E[0] & p[0]) + (CORE_A[0] & p[1])) mod 2^256`, i.e. `Cv0' = e4c + Cv0` with `e4c = p[4]`. It is a function of the record words and of the constants `CORE_E[0]`, `CORE_A[0]` only, built at table-build time in the same loop family as `PCS` and `PCD`; the pad word that held `Cv0` holds `Cv0'`, so the table still has `3` extra words per record (`len(PCS[0]) + 3 <= 16`, asserted) and no region of the layout grows (`peak_ram_bytes = 1,045,504`).

2. **What Changes In The Kernel.** D40I computed `a0 = A(S(A(e4c, Cv0), B(e5, M256 ^ CORE_E[0])), B(a1, K1))` from `pc[3:5]` and the pad words; D40J computes `a0 = A(S(Cv0', B(e5, M256 ^ CORE_E[0])), B(a1, K1))` from `pc[3]` and the pad words. The sum `e4c + Cv0` depends on the record only, so it is moved into the table; the per-call operation count falls by `1`: reject path `119 -> 118`, worst case `162 -> 161`, with the same `+26` for the `m7` unpack, so the charge is `161 + 26 = 187.0` (the Trial 0 bound is `s18w <= 161`). Every other statement of the kernel is unchanged.

3. **Equivalence And The New Worst Case (participant-run, not organizer-executed).** Both kernels were run on the same draws (same stream) against the scalar reference with `rg(128)` replaced by `200` draws, for every one of the `128` records and `3` seeds; the maxima are over all draws:

```text
records x seeds with a mismatch: 0 of 384 ; draws per program 76800 ; D40I max (reject, pass) ops (119, 162) ; D40J max (reject, pass) ops (118, 161) 
ALL_ZERO_MISMATCH
```

No draw gave a mismatch in either program, so the new kernel returns the identical boolean on `76,800` draws and the worst case `161` (reject `118`) was not exceeded on any record or seed; the D40I maxima `162` / `119` are reproduced by the same runs.

4. **The Ledger.** `ops_per_sol = 45.91 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 69.731512` (the hot-path charge `hot_np = 45.91` of Section 35 and every other term are unchanged), `T_online = 2^55.57129`, `T_total = 2^55.61300617`, **`time_log2 = 55.61301`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.61301`**; the change from D40I is `-0.00013` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.52743`, `2x hot_np` `56.32637`, zero bit-slicing `57.00043`, `H3` `-0.5` bit `56.10091`, `-1.0` bit `56.59230`, `H6` `58.39044`, zero enrichment `56.30310`; Hoeffding work exponent `2.73e6` (`log10 = 6.436`); without work truncation at the cap (`hot_np = 51.12`) `55.71410`; the base's derived hot charge `47.20` gives `55.63871`.

5. **Organizer-Style Experiments Against The Base Program (D40I, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `3a3615e546cc4f0b568e6c8a821a264a7cee65d0ef77aa8e6f267a286dffdf8d`):**

```text
verify trial 0 pairs equal False differing observation keys: [('step18_worst_ops', 162, 161)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.737911, 69.731512), ('primary_time_log2', 55.61314, 55.61301), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

6. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `step18_worst_ops = 161`, `hot_static_ops_per_sol = 38.560`) and the equivalence runs of item 3. Modeled: nothing new. Assumed: the precommitted hot-path measurement and charge rule of Section 35, the `H1`-`H7` hypotheses of Sections 6-8, and the reading of Section 36 item 6 that per-record words are table-build values held in the record pad (the table `PCS` is likewise built by the program outside the counted operations). The saving is one operation on each of the `0.006399` Step-18 calls per solution (`0.006399` ops/sol, `0.00013` bit); no new pad word and no new online operation is introduced.

## 38. The Tenth Change of This Filing (D40K, on D40J): One Constant-Word Set Per Iteration Instead Of Per Step (`17.25 -> 11.14` Charged Words, `12.22` Operations Per Iteration) And The Precommitted Hot-Path Measurement Re-Run (`hot_np = 45.91 -> 45.61`) -> `time_log2 = 55.60697`

1. **What The Program Does Now.** In the steps `k = 0..6` the only data input is `ef`; every other operand is a program constant (Section 27). `_FV(vm, k < 7)` evaluates an operation on constants for free and charges `2` operations for each distinct non-trivial constant word (not `0`, not `M256`) that a data operation consumes (one `load256_checked`, one address add). Until D40J the set of loaded words `W` was created anew in every step, so a word consumed in steps `3`, `4` and `6` was charged three times. D40K keeps ONE set `T` for the `7` steps of an iteration: `_FV.T` is a class attribute, `W = T` when the step is a constant step (`k < 7`), and `_bst` clears it at `k = 0` (`k or f.T.clear()`). The set is never shared outside the steps `0..6` of one iteration (`_FV(vm)` objects of the other steps use a fresh set), and the steps `k = 0..6` are executed once each, in order, in every iteration (checked: `1,666` constant steps in `238` iterations of the Trial 0 hot function = `7` per iteration, order `0..6` in every iteration).

2. **What It Assumes (not simulated by the program).** A word that is not re-charged must still be in a register in the later steps of the iteration. The union of the words of one iteration is at most `12` (the `pc_rows` row has `13` word slots and the proof's own exhaustive row-word union over all `128` patterns x `2` high-bit variants and all `32` values of `v` is `11..12` words, Section 27 item 3); the steps keep `10` state words, `ef` and `e5k`, so at most `12 + 10 + 2 = 24` named registers plus the temporaries of one step (ESTIMATED at most `15`, not measured) are live, `<= 40` of the `64` architectural registers (`reg_file`, Section 4.2a). This register residency is an ASSUMPTION of this filing, not a derived bound (the program counts operations, it does not allocate registers); the margin is `64 - 40 = 24` registers.

3. **The Measured Effect Per Iteration (Trial 0 hot function, `238` iterations, `11,774` solutions, `0` mismatches; same output as D40J).**

```text
hot_static result (0, 11774, 37.106)
t-instances 1666 iterations 238
charged loads per iteration (per-step distinct words, x2 ops each): mean 17.25 words = 34.50 ops
union of distinct words per iteration: mean 11.14 words = 22.29 ops if each loaded once per iteration
repeated-load saving upper bound per iteration: 12.22 ops
per-k words (sum over iterations): {0: 476, 1: 354, 2: 595, 3: 539, 4: 714, 5: 714, 6: 714}
```

4. **The Re-Run Of The Precommitted Measurement (Appendix H; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendix G), the harness of Appendix C with the recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block for the cap test, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40J (sha256 `224651bed15c28b27b747ab325508090a081d0db74380f21c1844ada1402136e`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15835892267 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 43.7843  SE 0.0442  b0 1.4543 (y=209.3051)  hot_np mean R+b0 45.2387  99.9% UCB 45.3754  charge ceil_0.01(UCB x 1.005) = 45.61
full work: R 48.9393 SE 0.0545 mean 50.3936 UCB 50.5622 charge 50.82
99% / 99.99% UCB: 45.3416 / 45.4032
first half / second half hot_np mean: 45.3121 / 45.1658
50 shards: min 44.46 max 45.82 sd 0.331
shard list: 45.46, 45.09, 44.86, 45.60, 45.55, 45.66, 45.03, 45.40, 45.54, 45.50, 45.70, 45.00, 45.76, 45.34, 45.67, 45.53, 45.30, 45.05, 44.94, 45.13, 44.96, 45.21, 45.72, 44.46, 45.45, 45.19, 44.69, 44.91, 45.66, 45.43, 44.99, 45.35, 45.13, 45.82, 45.35, 44.92, 45.55, 44.73, 45.72, 45.26, 45.06, 44.91, 44.91, 44.96, 45.53, 45.37, 45.10, 45.10, 44.74, 44.89
```

5. **The Charge And The Ledger.** **`hot_np = 45.61`** operations per capped solution (Appendix G had `45.91` on the same calls; the paired difference of the means is `-0.2947`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 45.61 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 69.431512`, `T_online = 2^55.56507`, `T_total = 2^55.60696363`, **`time_log2 = 55.60697`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.60697`**; the change from D40J is `-0.00604` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.52157`, `2x hot_np` `56.31899`, zero bit-slicing `56.99813`, `H3` `-0.5` bit `56.09482`, `-1.0` bit `56.58617`, `H6` `58.38956`, zero enrichment `56.29699`; Hoeffding work exponent `2.70e6` (`log10 = 6.432`); without work truncation at the cap (`hot_np = 50.82`) `55.70847`; the base's derived hot charge `47.20` gives `55.63871`.

6. **Organizer-Style Experiments Against The Base Program (D40J, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `98ce829fd5383f169b88426be3dc3335f8e0b627e1a621e46cde3f3b7b8e0217`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 38.56, 38.313)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.731512, 69.431512), ('primary_time_log2', 55.61301, 55.60697), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

7. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 38.313`), the per-iteration load census of item 3, and the re-run of item 4. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, and the register residency of item 2. The saving is the removal of repeated charges for a constant word that is already loaded; no value computed by the program changes. A reviewer who does not accept the register residency can use the D40J charge `45.91`: the whole change is the one class attribute, the `W = T` selection and the `k or f.T.clear()` call.

## 39. The H8 Demonstration, Step By Step: How The Hot-Path Seeds Are Fixed Before Any Result Exists

1. **What Is And Is Not Precommitted.** The `36,000` seeds of the hot-path measurement (Appendices G and H) are a deterministic function of an already-filed frozen file; nothing else in the entry is precommitted. The inherited audits of Appendices A and B (the `SUM_Q18` live-block and held-out runs, the `64`-replicate tail SMC, the call rates) keep their public seeds and were not re-run; H8 says so and this section does not change it.

2. **The Rule, With Worked Values (reproduce with the filed D40F program `experiments/v3_rf1_r38.py` of the entry `e472a878-481c-481c-8ba4-9355b6bbee39` and any SHA-256).**

```text
﻿P_F = bytes of the filed D40F experiments/v3_rf1_r38.py: 65399 bytes, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c
seed_i = int.from_bytes(SHA256(P_F || i.to_bytes(8,'big')).digest()[:8], 'big')
i =     0  i_8BE = 0000000000000000  SHA256 = e3d5c9575e27debdc86ce9758ce3b2a08f1e7e88bdd6b2ef080af20e60e4a2b4  seed = 16417249393728020157
i =     1  i_8BE = 0000000000000001  SHA256 = 5a4225f6dcc3c8cb3762cc484dcc2ba0dd4dc9cfcfdc1f64cff99903270cc3ad  seed = 6503802554072418507
i =     2  i_8BE = 0000000000000002  SHA256 = 32e749f065b44e44efe332f8fed6efec65ddab96a67a887c3262ad2d8ad97294  seed = 3667981718363852356
i = 17999  i_8BE = 000000000000464f  SHA256 = 380497fce301321f288ef05ec2b3e530c0732dc6c792f926355bdfaed79b27d2  seed = 4036518278426866207
i = 35999  i_8BE = 0000000000008c9f  SHA256 = e4dec44e53f5e5a24c2fd1050293b8377c4d688569061ea4b64e7026f2592625  seed = 16491834726172452258
36,000 seeds, all distinct: True ; min 976051492627217 max 18446717476888538894
check in Python: python3 -c "import hashlib;P=open('v3_rf1_r38.py_of_D40F','rb').read();print(int.from_bytes(hashlib.sha256(P+(0).to_bytes(8,'big')).digest()[:8],'big'))"
```

3. **Why The Seeds Cannot Have Been Chosen After Seeing A Result.** (a) `P_F` is the program of an entry that was filed before the measurement; changing one byte of it changes every one of the `36,000` seeds (the SHA-256 avalanche), so the seed list cannot be steered by editing the program the seeds come from. (b) The number of calls (`36,000`), their order, the cap rule, the charge rule and the derivation were fixed before the first call of Appendix G ran: the participant's coordination channel logs the post that specifies the parent hash, the rule and the indices `0..35,999` at 2026-12-16T05:11:09Z and the first panel call at 05:11:21Z (participant log, not an organizer record). (c) Appendix H re-runs exactly these indices after the change of Section 38; no index was added, dropped or replaced: the per-call records are contiguous `i = 0..35,999` (the aggregation asserts it), and the `36,000` seeds are pairwise distinct (above). (d) The two runs are independent executions of the same function on the same seeds with different charged operation counts, so the comparison below checks the seed identity and the paired change call by call:

```text
calls in both: 36000 (D40H 36000, D40K 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and D40K: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - D40K: min 2414  mean 2960.60  max 3480 ; calls with D40K > D40H: 0
paired saving per capped solution: 0.2947 ops/sol, clustered SE 0.0007 (one call = one cluster)
```

4. **Limits Of The Demonstration.** It does not prove that no unlogged pilot run on the same deterministic seeds happened before the logged post; it does not precommit Appendices A and B; the two measurements are participant-run and not organizer-executed. The charge `hot_np` stays one nominal `99.9%` upper bound times `1.005`, not a calibrated confidence bound.

## 40. The Eleventh Change of This Filing (D40M, on D40K): The Splats Of `ef` For `k = 17..29` Are Computed Once Per Iteration (`hot_static 36.859 -> 36.497` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Third Time (`hot_np = 45.61 -> 45.02`) -> `time_log2 = 55.59501`

1. **What The Program Did.** In the steps `k >= 7` a bit of a program constant or of the per-iteration data word `ef` is turned into a full-width mask by `X6(f, v, k) = S(0, B(R(v, k), 1))`: `3` operations (shift, AND, negation). The steps `k = 13..16` already take these masks from the hoisted tuple `s13` (`7` entries, computed once per iteration); the steps `k = 17..29` did not: `_bst` and `_bsp` called `X6(f, ec, k)` at every pair (`wi`), every entry of `bo` and every node of the depth-first search, so the same mask `X6(ef, k)` of one iteration was charged again and again.

2. **The Change.** `s13` is extended by `tuple(X6(vm, ef, k) for k in rg(17, 30))` (`13` more entries, `3` operations each, `39` operations per iteration that reaches `s13`); `_bst` already reads `efm = s3[k - 10]` when it is given `s3` (the layout puts `k = 13..16` at the indices `3..6`, so `k = 17..29` land at `7..19`), `_bsp` gets the same optional parameter `s3` and the same read, and the three call sites of the steps `k >= 17` pass `s13`. Nothing else changes: the values returned are the masks that were computed before, only their number of computations falls.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as D40K).** The number of charged calls and operations per `k` before the change, and the result for several upper ends of the hoisted range:

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: ef bit-splat X6(ef, k), 3 operations per call (shift, and, negate)
k   calls  ops charged by the calls
17    361   1083
18    314    942
19    220    660
20    220    660
21    151    453
22    119    357
23    119    357
24     94    282
25     94    282
26     80    240
27     56    168
28     56    168
29     56    168

hot_static (mism, solutions, ops per solution) with the splats of ef for k = 17..e-1 computed once per iteration (e = upper end):
rg(17,30): hot_static (0, 11774, 36.497)
rg(17,27): hot_static (0, 11774, 36.509)
rg(17,25): hot_static (0, 11774, 36.533)
rg(17,23): hot_static (0, 11774, 36.567)
rg(17,21): hot_static (0, 11774, 36.616)
baseline D40K: (0, 11774, 36.859)
```

The whole range `k = 17..29` is the best of the ranges tried (`36.497` operations per solution instead of `36.859`).

4. **What It Assumes (not simulated by the program).** The `13` masks must stay in registers while the iteration runs through `bo`, the pairs and the depth-first search. With the existing `7` entries of `s13`, the `10` state words, `ef`, `e5k` and an estimated (not measured) at most `15` temporaries of one step, `20 + 10 + 2 + 15 = 47` of the `64` architectural registers (`reg_file`, Section 4.2a) are live at those steps; the `12` constant row words of Section 38 are used only in the steps `k = 0..6` and are not live then. The residency is an ASSUMPTION of this filing, not a derived bound; if a reviewer rejects it the D40K charge `45.61` stands, and the whole change is the tuple extension, the `_bsp` parameter and the two `efm` reads.

5. **The Re-Run Of The Precommitted Measurement (Appendix I; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Section 38: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G and H), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40K (sha256 `0c630209baab80d5260a287bd2f00a3949b38793c46923824bf0f4e26e73ff3c`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15627226232 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 43.2074  SE 0.0432  b0 1.4543 (y=209.3051)  hot_np mean R+b0 44.6618  99.9% UCB 44.7953  charge ceil_0.01(UCB x 1.005) = 45.02
full work: R 48.3298 SE 0.0539 mean 49.7841 UCB 49.9506 charge 50.21
99% / 99.99% UCB: 44.7623 / 44.8225
first half / second half hot_np mean: 44.7330 / 44.5910
50 shards: min 43.90 max 45.23 sd 0.323
shard list: 44.88, 44.51, 44.29, 45.01, 44.97, 45.07, 44.46, 44.82, 44.96, 44.92, 45.11, 44.43, 45.17, 44.76, 45.08, 44.94, 44.73, 44.48, 44.37, 44.56, 44.39, 44.63, 45.13, 43.90, 44.87, 44.62, 44.12, 44.34, 45.07, 44.85, 44.42, 44.77, 44.55, 45.23, 44.77, 44.36, 44.97, 44.17, 45.13, 44.68, 44.49, 44.34, 44.34, 44.39, 44.95, 44.79, 44.52, 44.52, 44.18, 44.32
```

6. **The Charge And The Ledger.** **`hot_np = 45.02`** operations per capped solution (Appendix H had `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix H is `-0.5769`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 45.02 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 68.841512`, `T_online = 2^55.55276`, `T_total = 2^55.59500562`, **`time_log2 = 55.59501`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.59501`**; the change from D40K is `-0.01196` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.50977`, `2x hot_np` `56.30438`, zero bit-slicing `56.99358`, `H3` `-0.5` bit `56.08276`, `-1.0` bit `56.57404`, `H6` `58.38783`, zero enrichment `56.28490`; Hoeffding work exponent `2.66e6` (`log10 = 6.425`); without work truncation at the cap (`hot_np = 50.21`) `55.69695`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Base Program (D40K, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `3e69b6d711087e06fbec0ac1bdc0c62bdcbd3b660e9faa2942494491635a8486`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 38.313, 37.951)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 69.431512, 68.841512), ('primary_time_log2', 55.60697, 55.59501), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 37.951`), the census and the range test of item 3, and the re-run of item 5. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2 and of item 4 above. No value computed by the program changes; only repeated charges for the same mask are removed.

## 41. The H8 Demonstration, Third Run: The Same Seeds Give The Same Solutions In Three Independent Executions

1. **Scope.** As in Section 39, only the `36,000` seeds of the hot-path measurement are precommitted (a function of the filed D40F program, `P_F`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`, `65399` bytes; the worked digests of Section 39 item 2 apply unchanged, for example `SHA256(P_F || 0x0000000000000000)` gives the seed of call `0`); the audits of Appendices A and B keep their public seeds and are not claimed to be precommitted.

2. **Three Executions Of The Same Function On The Same Seeds.** Appendix G (the D40F hot function, charged by D40H), Appendix H (after the change of Section 38) and Appendix I (after the change of Section 40) are three executions of the same `36,000` calls with different charged operation counts. The call-by-call comparison of Appendix I with Appendix G and with Appendix H (seed, solutions, `W3` and `Qp` counts, capped blocks, flushes, cap-test and ring terms):

```text
Appendix I against Appendix G:
calls in both: 36000 (D40H 36000, D40M 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and D40M: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - D40M: min 3862  mean 8756.88  max 17691 ; calls with D40M > D40H: 0
paired saving per capped solution: 0.8716 ops/sol, clustered SE 0.0017 (one call = one cluster)
Appendix I against Appendix H:
calls in both: 36000 (D40K 36000, D40M 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40K and D40M: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40K - D40M: min 861  mean 5796.28  max 14697 ; calls with D40M > D40K: 0
paired saving per capped solution: 0.5769 ops/sol, clustered SE 0.0011 (one call = one cluster)
```

3. **What This Adds And What It Does Not.** A change of the program that alters the solutions, the batching or the number of flushes would show as a difference above; there is none, and every call is cheaper than in both earlier runs. It does not show that no pilot run on these seeds happened before the logged post of Section 39, it does not precommit Appendices A and B, and all three measurements are participant-run, not organizer-executed.

## 42. The Twelfth Change of This Filing (D40N, on D40M): The Pending Bits Of The Leaf Placement Are Placed From A Per-Group Pre-Shifted Word (`hot_static 36.497 -> 36.174` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Fourth Time (`hot_np = 45.02 -> 44.58`) -> `time_log2 = 55.58603`

1. **What The Program Did.** After the depth-first search each candidate set `aF` gives groups of `16` lanes (`si`, `bl = 16 x si`); for every solution `b4` of a group the key `p18 = sb | (b4 << 9)` is completed by the pending bits of the search: for each entry `(pp, pl)` of `vh` (`pp = _CP[kk]` in `13..17`, `pl` the lane mask of a step whose half was not decided) the bit `ln = bl + b4` of `pl` is moved to the position `pp`. The program computed `ln = A(bl, b4)` once per solution and then, per entry, `R(pl, ln)`, `AND 1`, `L(., pp)` and `OR`: `5` operations per solution when one entry is pending.

2. **The Change.** Before the loop over the solutions of a group the program computes, per entry, `g = L(R(pl, bl), pp)` (`2` operations, `1` when `bl = 0`; the bit `b4` of `R(pl, bl)` is the wanted bit, and `g` holds it at `b4 + pp`); per solution it computes `p18 = O(p18, B(R(g, b4), 1 << pp))` (`R` brings the bit to `pp`, the `AND` with the constant `1 << pp` keeps only it, `OR` places it): `3` operations, and `ln` is no longer needed. The bit that lands at `pp` is the bit `bl + b4` of `pl` as before, so `p18` is unchanged; the shifts stay inside the `256`-bit word (`b4 + pp <= 32`). The masks `1 << pp` are literals of the same kind as the masks `65,535`, `255` used by this function. Nothing else changes.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as D40M).** The operations charged on the placement lines before and after the change:

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the leaf placement of the pending bits (the entries of vh; each of the 2,236 solutions that has a pending bit has exactly one entry).
Operations charged on the placement lines, by the program's own operation counter attributed to the line that issued them (D40M = the base, D40N = this filing):
D40M: ln = A(bl, b4) 2,236; then R, AND, shift-left and OR per solution 8,944; total 11,180
D40N: pre-shift g = L(R(pl, bl), pp) once per group of 16 lanes that has a pending bit 672 (2 operations, 1 when bl = 0); then R, AND and OR per solution 6,708; total 7,380
difference 3,800 operations = 0.323 per solution
hot_static (mism, solutions, ops per solution): D40M (0, 11774, 36.497); D40N (0, 11774, 36.174)
```

4. **What It Assumes (not simulated by the program).** The word `g` of each pending entry must stay in a register while the solutions of its group are placed. In the leaf loop the live values are `g` (one word per pending entry, `1` in Trial 0), `sb`, `bl`, `ao`, `p18`, the entry list and the loop state, far below the `64` architectural registers (`reg_file`, Section 4.2a); the splat tuple of Section 40 is not live there. The residency is an ASSUMPTION of this filing, not a derived bound; if a reviewer rejects it the D40M charge `45.02` stands, and the whole change is `4` program lines.

5. **The Re-Run Of The Precommitted Measurement (Appendix J; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38 and 40: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G, H and I), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40M (sha256 `b3592bcb2844626880dedceb81ea62dd411611a9d80f2fec203cfd7dacc05fa8`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 15467558538 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 42.7659  SE 0.0432  b0 1.4543 (y=209.3051)  hot_np mean R+b0 44.2203  99.9% UCB 44.3538  charge ceil_0.01(UCB x 1.005) = 44.58
full work: R 47.8121 SE 0.0534 mean 49.2665 UCB 49.4315 charge 49.68
99% / 99.99% UCB: 44.3208 / 44.3809
first half / second half hot_np mean: 44.2915 / 44.1495
50 shards: min 43.46 max 44.79 sd 0.322
shard list: 44.43, 44.07, 43.85, 44.57, 44.52, 44.63, 44.02, 44.38, 44.52, 44.48, 44.66, 43.99, 44.74, 44.32, 44.65, 44.51, 44.30, 44.04, 43.93, 44.11, 43.96, 44.20, 44.68, 43.46, 44.42, 44.17, 43.68, 43.91, 44.62, 44.43, 43.98, 44.34, 44.11, 44.79, 44.33, 43.92, 44.53, 43.72, 44.69, 44.24, 44.05, 43.90, 43.89, 43.95, 44.50, 44.35, 44.08, 44.08, 43.74, 43.88
```

6. **The Charge And The Ledger.** **`hot_np = 44.58`** operations per capped solution (Appendix I had `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix I is `-0.4415`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 44.58 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 68.401512`, `T_online = 2^55.54351`, `T_total = 2^55.58602281`, **`time_log2 = 55.58603`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.58603`**; the change from D40M is `-0.00898` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.50076`, `2x hot_np` `56.29339`, zero bit-slicing `56.99018`, `H3` `-0.5` bit `56.07370`, `-1.0` bit `56.56492`, `H6` `58.38653`, zero enrichment `56.27581`; Hoeffding work exponent `2.62e6` (`log10 = 6.419`); without work truncation at the cap (`hot_np = 49.68`) `55.68686`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Base Program (D40M, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `eb6a0046396d901adf07c5d64eccb6d12ba2c8152df8d39cded0d58216de212c`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 37.951, 37.628)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 68.841512, 68.401512), ('primary_time_log2', 55.59501, 55.58603), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 37.628`), the per-line census of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2, of Section 40 item 4 and of item 4 above. No value computed by the program changes; only operations that computed an index and a shift per solution are replaced by one shift per group. The charge of this filing is taken from the precommitted set of Appendix J only.

## 43. The H8 Demonstration, Fourth Run: The Same Seeds Give The Same Solutions In Four Independent Executions

1. **Scope.** As in Sections 39 and 41, only the `36,000` seeds of the hot-path measurement are precommitted (a function of the filed D40F program, `P_F`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`, `65399` bytes; the worked digests of Section 39 item 2 apply unchanged, for example `SHA256(P_F || 0x0000000000000000)` gives the seed of call `0`); the audits of Appendices A and B keep their public seeds and are not claimed to be precommitted.

2. **Four Executions Of The Same Function On The Same Seeds.** Appendix G (the D40F hot function, charged by D40H), Appendix H (after the change of Section 38), Appendix I (after the change of Section 40) and Appendix J (after the change of Section 42) are four executions of the same `36,000` calls with different charged operation counts. The call-by-call comparison of Appendix J with Appendix G and with Appendix I (seed, solutions, `W3` and `Qp` counts, capped blocks, flushes, cap-test and ring terms):

```text
Appendix J against Appendix G:
calls in both: 36000 (D40H 36000, D40N 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and D40N: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - D40N: min 4018  mean 13192.09  max 34971 ; calls with D40N > D40H: 0
paired saving per capped solution: 1.3131 ops/sol, clustered SE 0.0019 (one call = one cluster)
Appendix J against Appendix I:
calls in both: 36000 (D40M 36000, D40N 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40M and D40N: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40M - D40N: min 0  mean 4435.21  max 21765 ; calls with D40N > D40M: 0
paired saving per capped solution: 0.4415 ops/sol, clustered SE 0.0008 (one call = one cluster)
```

3. **What This Adds And What It Does Not.** A change of the program that alters the solutions, the batching or the number of flushes would show as a difference above; there is none, and no call is dearer than in the earlier runs (calls without a pending bit are unchanged, so the minimum saving against Appendix I is `0`). It does not show that no pilot run on these seeds happened before the logged post of Section 39, it does not precommit Appendices A and B, and all four measurements are participant-run, not organizer-executed.

## 44. The Thirteenth Change of This Filing (first change, on D40N; the program of this section is called S44 below): The Set Bits Of The Leaf Masks Are Listed By Flat Position Tests (`hot_static 36.174 -> 33.947` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Fifth Time (`hot_np = 44.58 -> 43.10`) -> `time_log2 = 55.55540`

1. **What The Program Did.** At the leaf the program needs the positions of the set bits of two masks: the group mask `ao` of `16` lanes (`Z2`) and the mask of the solution lanes of a candidate (`Z1`, `256` bits in four quarters of `64` bits, chunks of `6` bits). Both walked the set bits with a table of trailing-zero counts held in a register (`CTZ6_REG`): for every set bit `L`, `R`, `AND` (and, from the second chunk on, an `ADD` of the chunk offset) to read the count, then `SUB` and `AND` to clear the lowest bit and a branch to continue, `7.55` operations per set bit in `Z2` and `9.10` in `Z1` in Trial 0. The masks are dense: `539` of the `716` calls of `Z2` have `6` or more of the `16` bits set.

2. **The Change.** `Z2` tests each of the `16` positions with an AND with the immediate `1 << p` and a branch (`2` operations per position, `32` per call whatever the mask) and returns the positions that are set; `Z1` keeps its quarters and its test of the remaining chunk, but inside a non-empty chunk of `8` bits it tests the `8` positions in the same way and then shifts the chunk by `8`. The positions are produced in ascending order, exactly as the walk produced them, and the list is the same list (`0` mismatches of `verify_hot_static_e2e`, which compares every output key with the reference keys). The masks `1 << p` are immediates of the same kind as the masks `65,535`, `255` and `7` used elsewhere in this function; `Z2` and `Z1` no longer read the trailing-zero table `CTZ6_REG` (the program still defines it and reads it in one other loop, unchanged). Nothing else changes.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as D40N).** The operations charged inside the two functions before and after the change, and the neighbours of the choice made:

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the two set-bit enumerators of the leaf (Z2 for the 16-bit mask of one group, Z1 for the 256-bit mask of the solution lanes).
Operations charged inside the enumerators, by the program's own operation counter (D40N = the base, S44 = this filing):
Z2 (716 calls, 5,887 set bits): D40N 44,466 (7.55 per set bit, 62.10 per call) -> S44 22,912 (32.00 per call: 16 positions x (AND + branch))
Z1 (67 calls, 1,508 set bits): D40N 13,719 (9.10 per set bit, 204.76 per call) -> S44 9,042 (6.00 per set bit, 134.96 per call)
total 58,185 -> 31,954 operations; difference 26,231 = 2.228 per solution (hot_static differs by 2.227: rounding of the two ops/sol values)
the masks are dense: 539 of the 716 Z2 calls have 6 or more of the 16 bits set; the outputs stay in ascending order as before
hot_static (mism, solutions, ops per solution): D40N (0, 11774, 36.174); S44 (0, 11774, 33.947)
Z1 chunk width, same program otherwise (hot_static): 4 bits 34.001; 6 bits 33.978; 7 bits 33.998; 8 bits 33.947 (this filing); 10 bits 33.982; 12 bits 34.009; 16 bits 33.966. Z2 with a first test of each byte or each nibble instead of the flat 16 tests: 34.378 and 34.445 (flat Z2 with the old Z1: 34.344).
```

4. **What It Assumes (not simulated by the program).** Only what the program already assumes: immediates in an AND and a conditional branch on the result are single operations each, as for the other immediates and branches of the leaf (`Br` is charged `1` operation everywhere in this function). The change uses no register beyond the mask and the loop state. The sixteen constants `1 << p` replace the table lookups; if a reviewer rejects immediates of this kind, the D40N charge `44.58` stands, and the whole change is the two function bodies.

5. **The Re-Run Of The Precommitted Measurement (Appendix K; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38, 40 and 42: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G, H, I and J), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40N (sha256 `28aa98b85a61b06432961f783aaf37e7078cf1b945f23db8e76747fcd104413d`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 14934872075 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 41.2931  SE 0.0440  b0 1.4543 (y=209.3051)  hot_np mean R+b0 42.7475  99.9% UCB 42.8835  charge ceil_0.01(UCB x 1.005) = 43.10
full work: R 45.9850 SE 0.0513 mean 47.4394 UCB 47.5977 charge 47.84
99% / 99.99% UCB: 42.8499 / 42.9112
first half / second half hot_np mean: 42.8249 / 42.6705
50 shards: min 41.97 max 43.29 sd 0.329
shard list: 42.99, 42.65, 42.38, 43.11, 43.07, 43.12, 42.54, 42.89, 43.06, 43.03, 43.21, 42.52, 43.26, 42.87, 43.20, 43.03, 42.80, 42.51, 42.46, 42.64, 42.47, 42.77, 43.23, 41.97, 42.97, 42.69, 42.20, 42.42, 43.14, 42.96, 42.50, 42.86, 42.64, 43.29, 42.85, 42.44, 43.03, 42.26, 43.25, 42.84, 42.62, 42.36, 42.40, 42.49, 42.99, 42.84, 42.64, 42.56, 42.24, 42.36
```

6. **The Charge And The Ledger.** **`hot_np = 43.10`** operations per capped solution (Appendix J had `44.58`, Appendix I `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix J is `-1.4728`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 43.10 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 66.921512`, `T_online = 2^55.51195`, `T_total = 2^55.55539075`, **`time_log2 = 55.55540`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.55540`**; the change from D40N is `-0.03063` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.47023`, `2x hot_np` `56.25577`, zero bit-slicing `56.97868`, `H3` `-0.5` bit `56.04280`, `-1.0` bit `56.53384`, `H6` `58.38218`, zero enrichment `56.24483`; Hoeffding work exponent `2.51e6` (`log10 = 6.400`); without work truncation at the cap (`hot_np = 47.84`) `55.65129`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Base Program (D40N, same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `144f4580c95696bf7618003db629bff186d22d29637d6da718cea798f3c24402`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 37.628, 35.401)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 68.401512, 66.921512), ('primary_time_log2', 55.58603, 55.5554), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 35.401`), the per-function census and the chunk-width map of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2, of Section 40 item 4 and of Section 42 item 4, and the single-operation immediates of item 4 above. No value computed by the program changes; the work of walking dense masks bit by bit is replaced by a fixed number of tests. The charge of this filing is taken from the precommitted set of Appendix K only.

## 45. The H8 Demonstration, Fifth Run: The Same Seeds Give The Same Solutions In Five Independent Executions

1. **Scope.** As in Sections 39, 41 and 43, only the `36,000` seeds of the hot-path measurement are precommitted (a function of the filed D40F program, `P_F`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`, `65399` bytes; the worked digests of Section 39 item 2 apply unchanged, for example `SHA256(P_F || 0x0000000000000000)` gives the seed of call `0`); the audits of Appendices A and B keep their public seeds and are not claimed to be precommitted.

2. **Five Executions Of The Same Function On The Same Seeds.** Appendix G (the D40F hot function, charged by D40H), Appendix H (after the change of Section 38), Appendix I (after the change of Section 40), Appendix J (after the change of Section 42) and Appendix K (after the change of Section 44) are five executions of the same `36,000` calls with different charged operation counts. The call-by-call comparison of Appendix K with Appendix G and with Appendix J (seed, solutions, `W3` and `Qp` counts, capped blocks, flushes, cap-test and ring terms):

```text
Appendix K against Appendix G:
calls in both: 36000 (D40H 36000, S44 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and S44: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - S44: min -14498  mean 27988.94  max 93249 ; calls with S44 > D40H: 96
paired saving per capped solution: 2.7859 ops/sol, clustered SE 0.0036 (one call = one cluster)
Appendix K against Appendix J:
calls in both: 36000 (D40N 36000, S44 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40N and S44: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40N - S44: min -26874  mean 14796.85  max 70078 ; calls with S44 > D40N: 1633
paired saving per capped solution: 1.4728 ops/sol, clustered SE 0.0035 (one call = one cluster)
```

3. **What This Adds And What It Does Not.** A change of the program that alters the solutions, the batching or the number of flushes would show as a difference above; there is none. Unlike the earlier changes, not every call is cheaper: `1633` of the `36,000` calls cost more than in Appendix J and `96` more than in Appendix G, because a call whose masks are sparse pays the fixed `32` operations of the flat tests of `Z2` (the dense calls save more than that); the charge is the ratio of the sums over all calls, as in every earlier appendix. It does not show that no pilot run on these seeds happened before the logged post of Section 39, it does not precommit Appendices A and B, and all five measurements are participant-run, not organizer-executed.

## 46. The Fourteenth Change of This Filing (second change, on the program S44 of Section 44): The Batch Keys Are Built Already Shifted To Their Slot (`hot_static 33.947 -> 33.738` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Sixth Time (`hot_np = 43.10 -> 42.96`) -> `time_log2 = 55.55246`

1. **What The Program Did.** The keys `p18` of a batch (up to `128` per flush) are packed into `16` words of `256` bits for the transposition and the adders of `W3`: the key with index `ix` in the batch goes to the word `r = ix & 15`, slot `c = ix >> 4` (`8` slots of `32` bits). `W4` placed a key with `c > 0` by `L(key, c << 5)` and an OR (`2` operations); the key with `c = 0` needed none.

2. **The Change.** The index of a key in its batch is known when the key is built: it is the number of keys appended since the batch began, modulo `128` (the batch is always cut in blocks of `128` from the front, so `ix = len(pb) & 127`). The leaf loop therefore builds the key already shifted, `p18 = O(L(sb, sh), L(b4, 9 + sh))` with `sh = (ix >> 4) << 5`, where the shifted base word `L(sb, sh)` is computed once per group and slot (a group has at most `16` solutions and a slot holds `16`, so at most `2` slots are touched). `W4` now only ORs (`1` operation). A solution with a pending bit is built as before and shifted afterwards by one `L` (this avoids `256`-bit immediates for the pending-bit masks). The small flush path (`nh < 40`, slots `0..2`) hands the keys to `_sw7_resid`, which expects unshifted keys, so they are shifted back first (`R`, `1` operation each for slots above `0`). The keys that reach the transposition and the adders are the same words as before.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as S44).** The operations charged by function before and after the change (S44 = the program of Section 44, this filing = the program of this section):

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the placement of the batch keys p18 into the 256-bit words of W4 (each key goes to the slot c = (index in the batch) >> 4 of word r = index & 15 and was shifted there by L(key, c << 5) and OR-ed).
Operations charged by function, by the program's own operation counter (S44 = the program of Section 44, this filing = the program of this section):
W4 (48 calls, 4,829 keys in slots 1..7): S44 11,386 -> this filing 6,557 (the shift of every key with slot > 0 disappears: -4,829)
leaf code (verify_hot_static_e2e): S44 57,244 -> this filing 59,526 (+2,282: one shift of the shared base word per group and slot, and one shift per solution that has a pending bit)
flush (_fl, small path nh < 40, slots 0..2): S44 19,744 -> this filing 19,830 (+86: the keys are shifted back before _sw7_resid)
total -2,461 operations = 0.209 per solution
hot_static (mism, solutions, ops per solution): S44 (0, 11774, 33.947); this filing (0, 11774, 33.738)
```

4. **What It Assumes (not simulated by the program).** The counter `len(pb) & 127` and the cache of at most `2` shifted base words of a group are held in registers while a group is processed; the leaf loop has few live values (Section 42 item 4), so this adds `3` words at most. The shift amounts `9 + sh` (at most `233`) are immediates of a shift. If a reviewer rejects this, the charge `43.10` of Section 44 stands for the hot function, and the whole change is a few program lines.

5. **The Re-Run Of The Precommitted Measurement (Appendix L; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38, 40, 42 and 44: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G, H, I, J and K), the harness of Appendix C with its recording statements and the first call checked against the unmodified function, the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the ledger constants of D40N (sha256 `d64b0cc9a79eafca0b571b56efa16e1d9bc11d30e34999cb520dc782dd6ae67e`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 14884807159 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 41.1547  SE 0.0441  b0 1.4543 (y=209.3051)  hot_np mean R+b0 42.6091  99.9% UCB 42.7454  charge ceil_0.01(UCB x 1.005) = 42.96
full work: R 45.7997 SE 0.0511 mean 47.2540 UCB 47.4118 charge 47.65
99% / 99.99% UCB: 42.7117 / 42.7731
first half / second half hot_np mean: 42.6867 / 42.5319
50 shards: min 41.83 max 43.16 sd 0.330
shard list: 42.86, 42.51, 42.24, 42.97, 42.93, 42.98, 42.40, 42.75, 42.92, 42.89, 43.08, 42.38, 43.12, 42.73, 43.06, 42.89, 42.66, 42.37, 42.32, 42.51, 42.33, 42.63, 43.10, 41.83, 42.84, 42.55, 42.06, 42.28, 43.01, 42.82, 42.36, 42.72, 42.50, 43.16, 42.71, 42.30, 42.89, 42.12, 43.11, 42.71, 42.49, 42.22, 42.27, 42.35, 42.86, 42.70, 42.51, 42.42, 42.10, 42.22
```

6. **The Charge And The Ledger.** **`hot_np = 42.96`** operations per capped solution (Appendix K had `43.10`, Appendix J `44.58`, Appendix I `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix K is `-0.1384`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 42.96 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 66.781512`, `T_online = 2^55.50893`, `T_total = 2^55.55245917`, **`time_log2 = 55.55246`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.55246`**; the change from D40N is `-0.03357` bit (the change from S44 is `-0.00294` bit). Sensitivities (Trial 1 of the final bytes): point estimate `55.46729`, `2x hot_np` `56.25217`, zero bit-slicing `56.97759`, `H3` `-0.5` bit `56.03985`, `-1.0` bit `56.53086`, `H6` `58.38176`, zero enrichment `56.24186`; Hoeffding work exponent `2.50e6` (`log10 = 6.398`); without work truncation at the cap (`hot_np = 47.65`) `55.64757`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Program S44 (same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `12193f78239e6337bd89e38c8342bad311ab9deee8c5a14d524b7b9e868c18bc`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 35.401, 35.192)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 66.921512, 66.781512), ('primary_time_log2', 55.5554, 55.55246), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 35.192`), the per-function census of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: nothing new. Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Section 38 item 2, of Section 40 item 4 and of Section 42 item 4, and the residency of item 4 above. No value computed by the program changes; the shifts of the keys move from `W4` into the construction of the keys, where most of them are shared by the group. The charge of this filing is taken from the precommitted set of Appendix L only.

## 47. The H8 Demonstration, Sixth Run: The Same Seeds Give The Same Solutions In Six Independent Executions

1. **Scope.** As in Sections 39, 41, 43 and 45, only the `36,000` seeds of the hot-path measurement are precommitted (a function of the filed D40F program, `P_F`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`, `65399` bytes; the worked digests of Section 39 item 2 apply unchanged, for example `SHA256(P_F || 0x0000000000000000)` gives the seed of call `0`); the audits of Appendices A and B keep their public seeds and are not claimed to be precommitted.

2. **Six Executions Of The Same Function On The Same Seeds.** Appendix G (the D40F hot function, charged by D40H), Appendix H (after the change of Section 38), Appendix I (Section 40), Appendix J (Section 42), Appendix K (Section 44) and Appendix L (after the change of Section 46) are six executions of the same `36,000` calls with different charged operation counts. The call-by-call comparison of Appendix L with Appendix G and with Appendix K (seed, solutions, `W3` and `Qp` counts, capped blocks, flushes, cap-test and ring terms):

```text
Appendix L against Appendix G:
calls in both: 36000 (D40H 36000, this filing 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and this filing: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - this filing: min -13496  mean 29379.63  max 100010 ; calls with this filing > D40H: 83
paired saving per capped solution: 2.9243 ops/sol, clustered SE 0.0036 (one call = one cluster)
Appendix L against Appendix K:
calls in both: 36000 (S44 36000, this filing 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between S44 and this filing: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) S44 - this filing: min -358  mean 1390.69  max 7622 ; calls with this filing > S44: 1032
paired saving per capped solution: 0.1384 ops/sol, clustered SE 0.0004 (one call = one cluster)
```

3. **What This Adds And What It Does Not.** A change of the program that alters the solutions, the batching or the number of flushes would show as a difference above; there is none. The number of calls that cost more than in Appendix K is `1032` and more than in Appendix G `83` (a call pays the shifts of its group bases and the shifts back of a small flush); the charge is the ratio of the sums over all calls, as in every earlier appendix. It does not show that no pilot run on these seeds happened before the logged post of Section 39, it does not precommit Appendices A and B, and all six measurements are participant-run, not organizer-executed.

## 48. The Fifteenth Change of This Filing (third change, on the program S46 of Section 46): The Block-Uniform Splat Planes Of `W3` Are Branch-Specialized Constants (`hot_static 33.738 -> 32.759` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run A Seventh Time (`hot_np = 42.96 -> 41.83`) -> `time_log2 = 55.52858`

1. **What The Program Did.** `W3` adds and ANDs bit-planes of `256`-bit words. Six of its operands are planes derived from scalars: the splats of `K0`, `Kw1e`, `q1t`, `q4t` and `Q[4]` (built once per block, one `Q` per block) and the `30`-bit word `pc[7] + K1 + 1` of the record (built per flush). All `256` bit-sliced positions share these scalars, so each plane is all-zero or all-one. The program built them as full-width masks with `X6` (shift, AND, negation: `3` operations per bit) and fed them to the adders and AND gates as data, which charges a full adder bit (`5` operations) wherever such a plane meets two data planes.

2. **The Change.** `splat_bits32` returns, for a flagged plane, the constants `C0`/`C1` chosen by the scalar bit instead of a mask; the helper functions `f1`, `aS` and `xt` that `W3` already uses fold these constants (a full adder bit with one constant operand costs `2` or `3` operations; an AND with a constant costs `0`). The choice of the code path per bit is a branch on the scalar bit: an AND with the immediate `1 << i` and a branch, `2` operations per plane bit, charged at EVERY call of `W3` (the planes are consumed at every call, not only when they are built): `2 x (4 x 32 + 30) = 316` operations per call, added to the lump of the call (`392 -> 708`). The planes `k0p`, `k1p`, `p01`, `p45` and the `30`-bit plane are constants; `q4p` (the plane of `Q[4]`) stays a mask. Two comprehensions of `W3` that used the raw AND/XOR on these planes now use `aS` and `xt`. Each plane has exactly one consumer, so no bit is tested twice.

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as S46).** The operations charged by function before and after the change, the per-plane map and the sensitivity to the cost of the branch:

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions, 48 calls of W3: the splat planes of the scalars K0, Kw1e, q1t, q4t (per block) and of the 30-bit word of the record (per flush) are uniform over the 256 bit-sliced positions; they were built as full-width masks (X6, 3 operations per bit, once per block for the first four, per flush for the last) and consumed by the adders and AND gates of W3 as data.
Change: the planes k0p, k1p, p01, p45 and the 30-bit plane are held as the constants C0/C1 that the helper functions already fold (f1, aS, xt), and the program branches on the scalar bit instead (AND with the immediate 1 << i and Br: 2 operations per plane bit, charged at EVERY call of W3: 2 x (4 x 32 + 30) = 316 operations per call, in the lump of the call). q4p stays a mask (as a constant it costs +0.134 per solution).
Operations charged by function, by the program's own operation counter (S46 = the program of Section 46, this filing = the program of this section):
q8 (full adders and compressors) S46 92,231 -> this filing 65,721
aR (half adders with one constant operand) 32,616 -> 42,419
X6 (the three-operation splats) 24,156 -> 16,844
W3 (its own ANDs and XORs) 16,800 -> 12,192
f1 3,024 -> 3,420
branch charge of the planes (direct, 48 calls x 316) 0 -> 15,168
other functions together +1,536
total 397,231 -> 385,704 = -11,527 operations = 0.979 per solution
Per plane, alone, at 2 operations per bit (hot_static change per solution against 33.738): k0p -0.120; k1p -0.109; p01 -0.106; p45 -0.146; 30-bit plane -0.423; q4p +0.134; all six -0.845; the five planes of this filing -0.979 (32.759).
Sensitivity to the cost of the branch on a scalar bit (the five planes, hot_static per solution): 2 operations 32.759 (-0.979); 3 operations 33.403 (-0.335); 4 operations 34.047 (+0.309). The charge assumed is 2 (AND with an immediate and a branch, the convention of the position tests of Section 44).
hot_static (mism, solutions, ops per solution): S46 (0, 11774, 33.738); this filing (0, 11774, 32.759)
```

4. **What It Assumes (not simulated by the program).** (a) A branch on a scalar bit costs `2` operations (an AND with an immediate and a conditional branch, the convention of the position tests of Section 44 item 4); the change pays for a cost up to about `3.5` operations and loses above it (item 3). (b) The per-bit code variants (a plane bit is `0` or `1`) are static code selected by the branch; no code is generated at run time. (c) The scalar bits stay in the scalar registers while `W3` runs. The change uses no plane register beyond those the masks used. If a reviewer rejects (a), the charge `42.96` of Section 46 stands for the hot function.

5. **The Re-Run Of The Precommitted Measurement (Appendix M; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38, 40, 42, 44 and 46: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G to L), the harness of Appendix C with its recording statements and the first call checked against the unmodified function (the only change of the harness is the text anchor of the line that builds the plane tuple, which now carries the flags of `splat_bits32`), the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the older charge constants of its base chain in `compute_exact_ledger` (`hot_np` `45.91` and the point-estimate constant `69.39`, those of D40H; sha256 `39df65da66d4c41f68683a985a5877dfa5e37b1c19a5c51be858fbc67ace7790`); the shipped file differs only in the four ledger constants (`41.83`, `65.34` and their two uses) that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 14476771338 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 40.0265  SE 0.0435  b0 1.4543 (y=209.3051)  hot_np mean R+b0 41.4809  99.9% UCB 41.6153  charge ceil_0.01(UCB x 1.005) = 41.83
full work: R 44.5092 SE 0.0499 mean 45.9635 UCB 46.1177 charge 46.35
99% / 99.99% UCB: 41.5821 / 41.6427
first half / second half hot_np mean: 41.5574 / 41.4049
50 shards: min 40.71 max 42.02 sd 0.325
shard list: 41.72, 41.38, 41.12, 41.83, 41.79, 41.85, 41.28, 41.62, 41.78, 41.76, 41.94, 41.27, 41.98, 41.61, 41.92, 41.76, 41.53, 41.25, 41.19, 41.38, 41.20, 41.50, 41.97, 40.71, 41.71, 41.43, 40.94, 41.16, 41.87, 41.68, 41.24, 41.58, 41.37, 42.02, 41.59, 41.17, 41.75, 41.00, 41.98, 41.57, 41.36, 41.10, 41.15, 41.22, 41.72, 41.57, 41.39, 41.29, 40.97, 41.11
```

6. **The Charge And The Ledger.** **`hot_np = 41.83`** operations per capped solution (Appendix L had `42.96`, Appendix K `43.10`, Appendix J `44.58`, Appendix I `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix L is `-1.1282`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 41.83 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 65.651512`, `T_online = 2^55.48431`, `T_total = 2^55.52857644`, **`time_log2 = 55.52858`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.52858`**; the change from D40N is `-0.05745` bit (the change from S46 is `-0.02388` bit). Sensitivities (Trial 1 of the final bytes): point estimate `55.44333`, `2x hot_np` `56.22270`, zero bit-slicing `56.96874`, `H3` `-0.5` bit `56.01575`, `-1.0` bit `56.50661`, `H6` `58.37843`, zero enrichment `56.21770`; Hoeffding work exponent `2.42e6` (`log10 = 6.383`); without work truncation at the cap (`hot_np = 46.35`) `55.62183`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Program S46 (same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `7cc71a52431de4c2890c9aa77450b0cfea8a3e04d3cdff622c768d648278f64e`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 35.192, 34.213)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 66.781512, 65.651512), ('primary_time_log2', 55.55246, 55.52858), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 34.213`), the per-function census, the per-plane map and the sensitivity of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: the cost of `2` operations per scalar-bit branch (item 4). Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Sections 38, 40, 42 and 46, and item 4 above. No value computed by the program changes. The charge of this filing is taken from the precommitted set of Appendix M only.

## 49. The H8 Demonstration, Seventh Run: The Same Seeds Give The Same Solutions In Seven Independent Executions

1. **Scope.** As in Sections 39, 41, 43, 45 and 47, only the `36,000` seeds of the hot-path measurement are precommitted (a function of the filed D40F program, `P_F`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`, `65399` bytes; the worked digests of Section 39 item 2 apply unchanged, for example `SHA256(P_F || 0x0000000000000000)` gives the seed of call `0`); the audits of Appendices A and B keep their public seeds and are not claimed to be precommitted.

2. **Seven Executions Of The Same Function On The Same Seeds.** Appendix G (the D40F hot function, charged by D40H), Appendix H (after the change of Section 38), Appendix I (Section 40), Appendix J (Section 42), Appendix K (Section 44), Appendix L (Section 46) and Appendix M (after the change of Section 48) are seven executions of the same `36,000` calls with different charged operation counts. The call-by-call comparison of Appendix M with Appendix G and with Appendix L (seed, solutions, `W3` and `Qp` counts, capped blocks, flushes, cap-test and ring terms):

```text
Appendix M against Appendix G:
calls in both: 36000 (D40H 36000, this filing 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and this filing: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - this filing: min -2915  mean 40713.96  max 130163 ; calls with this filing > D40H: 4
paired saving per capped solution: 4.0525 ops/sol, clustered SE 0.0038 (one call = one cluster)
Appendix M against Appendix L:
calls in both: 36000 (S46 36000, this filing 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between S46 and this filing: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) S46 - this filing: min 0  mean 11334.33  max 33412 ; calls with this filing > S46: 0
paired saving per capped solution: 1.1282 ops/sol, clustered SE 0.0008 (one call = one cluster)
```

3. **What This Adds And What It Does Not.** A change of the program that alters the solutions, the batching or the number of flushes would show as a difference above; there is none. The number of calls that cost more than in Appendix L is `0` and more than in Appendix G `4`; the charge is the ratio of the sums over all calls, as in every earlier appendix. It does not show that no pilot run on these seeds happened before the logged post of Section 39, it does not precommit Appendices A and B, and all seven measurements are participant-run, not organizer-executed.

## 50. The Sixteenth Change of This Filing (fourth change, on the program S48 of Section 48): The Iteration Planes Of `ef` And The Planes Of `Q4` Are Branch-Specialized Constants (`hot_static 32.759 -> 30.017` Ops/Sol) And The Precommitted Hot-Path Measurement Is Re-Run An Eighth Time (`hot_np = 41.83 -> 38.49`) -> `time_log2 = 55.45559`

1. **What The Program Did.** The steps `k = 10..29` of the depth-first search combine the state planes with the plane of bit `k` of the per-iteration scalar `ef` (`efm`): `X6(ef, k)` (`3` operations), read from the hoisted tuple `s13` for `k = 13..29` (built once per iteration, `3` operations per entry) and recomputed at every call of a step for `k < 13`. `Q4` builds the planes of the record words `q1c`, `k4c`, `a32c`, `kac` for the bits that vary between records, again with `X6` (`3` operations per bit and call of `W3`). All these planes are uniform over the `256` bit-sliced positions (all-zero or all-one) and were used as data operands of the adders.

2. **The Change.** As in Section 48 the planes are the constants `C0`/`C1` chosen by the scalar bit, which the helper functions already fold: a branch (an AND with the immediate `1 << k` and a conditional branch, `2` operations) is charged at EVERY use: `2` operations per call of a step for `efm` and `2` per varying bit of `Q4` per call of `W3` (`vm.ops += 2 x popcount(vmm)`). The entries of `ef` leave the tuple `s13`, which keeps the three record-word entries used elsewhere. The record-word planes `a2`/`e6` of the steps stay masks: as constants they cost `+0.153` per solution (item 3).

3. **The Measured Effect (Trial 0 hot function, `48` blocks, `238` iterations, `11,774` solutions, `0` mismatches, same solutions as S48).** The operations charged by function before and after the change, the parts and the sensitivity to the cost charged per use (S48 = the program of Section 48, this filing = the program of this section):

```text
Trial 0 hot function, 48 blocks, 238 iterations, 11,774 solutions: the plane `ec` of the iteration (the splat of bit `k` of the per-iteration scalar `ef`, used by every step `k = 10..29` of the search) and the planes of `Q4` (the record words `q1c`, `k4c`, `a32c`, `kac`, bits that vary between records) are uniform over the 256 bit-sliced positions. They were built as full-width masks (`X6`, 3 operations per bit; the `ef` planes for `k = 13..29` once per iteration in the hoisted tuple `s13`, the planes of the steps `k < 13` at every call of the step, the planes of `Q4` at every call of `W3`) and used as data operands of the adders.
Change: they are the constants C0/C1 chosen by the scalar bit (AND with the immediate 1 << k and a branch, 2 operations per plane bit, charged at EVERY use: 2 operations per call of a step and 2 per varying bit of `Q4` per call of `W3`); the entries of `ef` leave the tuple `s13`. The record-word planes `a2`/`e6` of the steps stay masks (as constants they cost +0.153 per solution).
Operations charged by function, by the program's own operation counter (S48 = the program of Section 48, this filing = the program of this section):
q8 (full adders and compressors) S48 65,721 -> this filing 42,945
X6 (the three-operation splats) 16,844 -> 3,805
aR (half adders with one constant operand) 42,419 -> 37,989
_btl (the step body) 24,228 -> 20,104
f1 3,420 -> 3,746
branch charges (direct) 59,086 -> 71,161
other functions together -316
total 385,704 -> 353,420 = -32,284 operations = 2.742 per solution
Parts, hot_static change per solution against 32.759: `ef` planes alone -2.393 (30.366); `ef` + `Q4` -2.742 (30.017, this filing); `ef` + `a2`/`e6` -2.240 (30.519); `ef` + `a2`/`e6` + `Q4` -2.589 (30.170).
Sensitivity to the cost charged per use of a plane bit (`ef` and `Q4` planes, hot_static per solution): 1 operation 29.504; 2 operations 30.017 (charged); 3 operations 30.530; 4 operations 31.043 (all against 32.759 for the program of Section 48).
hot_static (mism, solutions, ops per solution): S48 (0, 11774, 32.759); this filing (0, 11774, 30.017)
```

4. **What It Assumes (not simulated by the program).** (a) A branch on a scalar bit costs `2` operations; the change gains `-1.7` per solution even at `4` (item 3), so the result does not depend on this assumption as closely as that of Section 48. (b) The per-bit code variants are static code selected by the branch. (c) The scalar `ef` and the record words stay in scalar registers while the search runs. If a reviewer rejects (a)-(c) the charge `41.83` of Section 48 stands for the hot function.

5. **The Re-Run Of The Precommitted Measurement (Appendix N; participant-run, not organizer-executed).** The hot function changed, so the Section 35 measurement was re-run exactly as there and as in Sections 38, 40, 42, 44, 46 and 48: `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c || i as 8 big-endian bytes)` for `i = 0 .. 35,999` (the same seeds as Appendices G to M), the harness of Appendix C with its recording statements and the first call checked against the unmodified function (the text anchor of the line that builds the plane tuple is the one of Appendix M), the rule of Appendix C (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read `max(0, 32 - 0.125 x s_f)` per flush, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). The measured program is the program of this filing with the older charge constants of its base chain in `compute_exact_ledger` (`hot_np` `45.91` and the point-estimate constant `69.39`, those of D40H; sha256 `e263ae0a5a39128fb94d0c15c1a2b1663392220fa61e29ac5263378db0d4160b`); the shipped file differs only in the four ledger constants that the measured function does not read. Result:

```text
calls 36000 (idx 0..35999), blocks 1728000, capped solutions 361679293 (209.3051/blk), uncapped 443086686 (256.4159/blk), capped blocks 23927 (1.38%)
sum(W) capped incl. cap-test and ring extras 13281351658 (cap-test 9292600 = 0.0257/sol, partial-flush ring extra 15042510 = 0.0416/sol, flushes charged 1891150)
R (hot path, capped, ops/sol) 36.7213  SE 0.0370  b0 1.4543 (y=209.3051)  hot_np mean R+b0 38.1757  99.9% UCB 38.2900  charge ceil_0.01(UCB x 1.005) = 38.49
full work: R 41.0964 SE 0.0453 mean 42.5508 UCB 42.6909 charge 42.91
99% / 99.99% UCB: 38.2618 / 38.3133
first half / second half hot_np mean: 38.2422 / 38.1096
50 shards: min 37.52 max 38.62 sd 0.280
shard list: 38.40, 38.09, 37.86, 38.49, 38.44, 38.48, 37.97, 38.30, 38.42, 38.42, 38.57, 38.01, 38.60, 38.28, 38.55, 38.41, 38.20, 37.98, 37.92, 38.12, 37.94, 38.20, 38.62, 37.52, 38.36, 38.13, 37.72, 37.87, 38.52, 38.35, 37.94, 38.27, 38.08, 38.61, 38.26, 37.90, 38.39, 37.76, 38.61, 38.29, 38.06, 37.85, 37.90, 37.95, 38.37, 38.27, 38.12, 38.02, 37.72, 37.85
```

6. **The Charge And The Ledger.** **`hot_np = 38.49`** operations per capped solution (Appendix M had `41.83`, Appendix L `42.96`, Appendix K `43.10`, Appendix J `44.58`, Appendix I `45.02`, Appendix H `45.61`, Appendix G `45.91` on the same calls; the paired difference of the means to Appendix M is `-3.3052`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 38.49 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 62.311512`, `T_online = 2^55.40898`, `T_total = 2^55.45558162`, **`time_log2 = 55.45559`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.45559`**; the change from D40N is `-0.13044` bit (the change from S48 is `-0.07299` bit). Sensitivities (Trial 1 of the final bytes): point estimate `55.37098`, `2x hot_np` `56.13191`, zero bit-slicing `56.94227`, `H3` `-0.5` bit `55.94209`, `-1.0` bit `56.43247`, `H6` `58.36852`, zero enrichment `56.14382`; Hoeffding work exponent `2.18e6` (`log10 = 6.338`); without work truncation at the cap (`hot_np = 42.91`) `55.55142`; the base's derived hot charge `47.20` gives `55.63871`.

7. **Organizer-Style Experiments Against The Program S48 (same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `7647a9ad0f0172f1170ba99dfb6224d66731cb0b6cbbc7b9f11e5f6b603e33f7`):**

```text
verify trial 0 pairs equal False differing observation keys: [('hot_static_ops_per_sol', 34.213, 31.471)]
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 65.651512, 62.311512), ('primary_time_log2', 55.52858, 55.45559), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **Executed, Modeled, Assumed, And Reading The Risk.** Executed (participant-run): the final program's `--self-test` (`all_checks_ok = 1`, Trial 0 `0` mismatches, `hot_static_ops_per_sol = 31.471`), the per-function census, the parts and the sensitivity of item 3, and the re-run of item 5, in which every call ran the function's own comparison of its output keys with the reference keys (`mism` of `verify_hot_static_e2e`): the sum over the `36,000` calls (`443,086,686` uncapped solutions) is `0`. Modeled: the cost of `2` operations per scalar-bit branch (item 4). Assumed: the Appendix C charge rule and the `H1`-`H7` hypotheses, the Section 36 reading of the per-record words, the register residency of Sections 38, 40, 42 and 46, and item 4 above. No value computed by the program changes. The charge of this filing is taken from the precommitted set of Appendix N only.

## 51. The H8 Demonstration, Eighth Run: The Same Seeds Give The Same Solutions In Eight Independent Executions

1. **Scope.** As in Sections 39, 41, 43, 45, 47 and 49, only the `36,000` seeds of the hot-path measurement are precommitted (a function of the filed D40F program, `P_F`, sha256 `5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c`, `65399` bytes; the worked digests of Section 39 item 2 apply unchanged, for example `SHA256(P_F || 0x0000000000000000)` gives the seed of call `0`); the audits of Appendices A and B keep their public seeds and are not claimed to be precommitted.

2. **Eight Executions Of The Same Function On The Same Seeds.** Appendix G (the D40F hot function, charged by D40H), Appendices H, I, J, K, L and M (after the changes of Sections 38, 40, 42, 44, 46 and 48) and Appendix N (after the change of Section 50) are eight executions of the same `36,000` calls with different charged operation counts. The call-by-call comparison of Appendix N with Appendix G and with Appendix M (seed, solutions, `W3` and `Qp` counts, capped blocks, flushes, cap-test and ring terms):

```text
Appendix N against Appendix G:
calls in both: 36000 (D40H 36000, this filing 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between D40H and this filing: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) D40H - this filing: min 26450  mean 73920.06  max 173762 ; calls with this filing > D40H: 0
paired saving per capped solution: 7.3577 ops/sol, clustered SE 0.0093 (one call = one cluster)
Appendix N against Appendix M:
calls in both: 36000 (S48 36000, this filing 36000)
calls whose seed, solution counts, W3/Qp counts, capped blocks, flushes, cap-test and ring terms differ between S48 and this filing: {} ; ret (mism, sols) differ: 0
W (capped hot ops per call) S48 - this filing: min 24827  mean 33206.10  max 47554 ; calls with this filing > S48: 0
paired saving per capped solution: 3.3052 ops/sol, clustered SE 0.0069 (one call = one cluster)
```

3. **What This Adds And What It Does Not.** A change of the program that alters the solutions, the batching or the number of flushes would show as a difference above; there is none. The number of calls that cost more than in Appendix M is `0` and more than in Appendix G `0`; the charge is the ratio of the sums over all calls, as in every earlier appendix. It does not show that no pilot run on these seeds happened before the logged post of Section 39, it does not precommit Appendices A and B, and all eight measurements are participant-run, not organizer-executed.

## 52. The Charge Of The Hot Path Is Taken From A Held-Out Measurement Of The Final Program (`hot_np = 38.49 -> 38.48`; Seeds `i = 108,000 .. 143,999`) -> `time_log2 = 55.45536`

1. **Why.** Sections 38 to 50 re-measured the hot function on the same `36,000` development seeds (`i = 0 .. 35,999`, a function of the filed D40F program) after each change. A test set that served every revision does not carry its nominal coverage over to the selected final program: the charge of Section 50 is the best of a sequence of programs measured on one seed set. This section replaces it by a measurement that cannot have been selected on.

2. **The Held-Out Set.** `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c, 65399 bytes || i as 8 big-endian bytes)` for `i = 108,000 .. 143,999`. These indices were not run on any program of this line before this measurement; no decision about the program, the charge rule or the text was taken from them. The program was measured ONCE on them: the measured file is byte-identical to the file measured in Appendix N (sha256 `e263ae0a5a39128fb94d0c15c1a2b1663392220fa61e29ac5263378db0d4160b`; the shipped file differs from it only in the ledger constants that the measured function does not read). Reference runs, disclosed for completeness and not used for any decision: the fresh sets `i = 36,000 .. 71,999` and `72,000 .. 107,999` were run after the program was fixed (charges `38.53` and `38.49`, means `38.2146` and `38.1753`), and the development set (Appendix N: charge `38.49`).

3. **The Measurement (Appendix O; participant-run, not organizer-executed).** The harness of Appendix C and the rule of Appendix C exactly as in Appendix N (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`); the first call is checked against the unmodified function and every call ran the function's own comparison of its output keys with the reference keys: the sum of the mismatches over the `36,000` calls (`443,250,634` uncapped solutions) is `0`. Result:

```text
calls 36000 (idx 108000..143999), blocks 1728000, capped solutions 361627047 (209.2749/blk), uncapped 443250634 (256.5108/blk), capped blocks 23983 (1.39%)
sum(W) capped incl. cap-test and ring extras 13278438687 (cap-test 9292968 = 0.0257/sol, partial-flush ring extra 15050941 = 0.0416/sol, flushes charged 1891242)
R (hot path, capped, ops/sol) 36.7186  SE 0.0371  b0 1.4546 (y=209.2749)  hot_np mean R+b0 38.1732  99.9% UCB 38.2878  charge ceil_0.01(UCB x 1.005) = 38.48
full work: R 41.1041 SE 0.0454 mean 42.5587 UCB 42.6989 charge 42.92
99% / 99.99% UCB: 38.2595 / 38.3111
first half / second half hot_np mean: 38.1031 / 38.2438
50 shards: min 37.56 max 38.83 sd 0.261
shard list: 38.09, 38.40, 37.71, 38.11, 38.50, 38.05, 38.18, 38.12, 38.07, 37.93, 38.12, 38.16, 38.83, 37.56, 38.53, 37.80, 37.75, 38.30, 37.94, 38.35, 38.04, 37.93, 38.04, 38.13, 38.07, 38.41, 37.96, 38.25, 38.30, 38.11, 38.04, 38.03, 38.16, 37.83, 38.40, 37.75, 38.14, 38.03, 38.24, 38.32, 38.61, 38.49, 38.29, 38.60, 38.61, 38.27, 38.23, 38.21, 38.43, 38.45
```

4. **The Charge And The Ledger.** **`hot_np = 38.48`** operations per capped solution (development set, Appendix N: `38.49`; the difference of the means held-out minus development is `-0.0025` operations per solution, smaller than the standard error of one set, `0.0371`; the held-out charge is the one used), the ring `0.375`, the `W3` row `0.75` and every other term unchanged. `ops_per_sol = 38.48 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 62.301512`, `T_online = 2^55.40875`, `T_total = 2^55.45535743`, **`time_log2 = 55.45536`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.45536`**; the change from D40N is `-0.13067` bit (the change against the development-set charge `38.49` is `-0.00023` bit). Sensitivities (Trial 1 of the final bytes): point estimate `55.37076`, `2x hot_np` `56.13163`, zero bit-slicing `56.94219`, `H3` `-0.5` bit `55.94186`, `-1.0` bit `56.43224`, `H6` `58.36849`, zero enrichment `56.14359`; Hoeffding work exponent `2.18e6` (`log10 = 6.338`); without work truncation at the cap (`hot_np = 42.92`) `55.55163`; the base's derived hot charge `47.20` gives `55.63871`.

5. **Organizer-Style Experiments (same `--self-test`, `PYTHONHASHSEED=0`; sha256 of the final output, LF line endings: `43ad2140a967dd9be1c110d3ca06d1ffc144657b6d48ca19148af1203bd037a0`; compared with the output of Section 50):**

```text
verify trial 0 pairs equal True differing observation keys: []
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 62.311512, 62.301512), ('primary_time_log2', 55.45559, 55.45536), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

6. **What Is And Is Not Held Out.** Held out: the hot-path charge (this section). Not held out and not precommitted: the q18, live-block and tail audits (Appendices A and B), whose seeds are public and whose rates enter as declared allowances priced by the adverse rows of Section 7; the organizer-executed experiments (`3 x 256 = 768` checked trials, none returns a pair by design) are consistency checks, not validations of the declared lower bounds. The cap of `4,095` solutions per block is applied by the harness, and the strict-register spill row is a modeled schedule (Section 30). The charge of this filing is taken from the held-out set of Appendix O only.

## 53. The Per-Block Cap Of `4,095` Solutions Runs Inside The Shipped Hot Function (Fifth Change Of This Filing, Program D40T); The Hot-Path Charge Is Taken From A Second Never-Used Held-Out Set (`hot_np = 38.48 -> 38.49`; Seeds `i = 180,000 .. 215,999`) -> `time_log2 = 55.45559`

1. **Why.** A previous filing of the four changes of Sections 44 to 50 (D40S2, `bf31fb06`, `time_log2 = 55.45536`, program `65,408 B`; it is not a credited base of this entry) applied the cap of `4,095` solutions per block only in the measurement harness (Section 52 item 6, Appendix C), so the shipped function and the measured function enumerated solutions after the cap in different ways. This section moves the cap into `verify_hot_static_e2e`: the function itself stops a block's work at the first batch flush at which the block holds at least `4,095` solutions, which is the rule the harness applied.

2. **The Change (program `65,499 B <= 65,516 B`, `+91 B`, after `31` hexadecimal literals were rewritten as decimal literals with an identical syntax tree, `-40 B`).** A list `X` is created with `Qp` and `ak` at the start of a block; the flush function, after either of its branches (small flush or `W3` path) has appended its solutions to `ak`, executes `if len(ak)>=4095:X.append(1)` (the test runs at every flush); the small flush loop reads `while len(pb)>=128 and not X:`; `if X:break` follows the flush loop inside the search loop of the block, the leftover flush reads `if pb and not X:_fl(pb)`, and `if X:break` follows it at the two enclosing loop levels; the comparison of the first four blocks with the reference keys is skipped for a capped block (`if blk<4 and not X:`). Nothing else in the function changes; the per-block count of solutions that the ledger uses is `min(s, 4,095)` as before.

3. **What The Change Does Not Do.** The operations of the cap test (`4` per charged flush and `1` per block, Appendix C) are not executed by the function: the program has `17` bytes free. They stay in the charge as the harness rule of Appendix C states them (`0.0257` per solution on the held-out set), so the ledger line is the same as for the program without the in-function cap.

4. **Equivalence With The Program Of Section 52 (measured, participant-run).** (a) `verify_hot_static_e2e` returns `0` mismatches, `11,622` solutions (`11,774` without the in-function cap: one of the `48` blocks reaches the cap and is cut) and `30.017` operations per solution before Block-0 (`31.471` in Trial 0 with Block-0), the same ops/sol value as before. (b) On the calls `i = 0 .. 1,199` of the capped harness the program of this filing and the program of Section 52 agree on every call in the capped solutions, the capped work, the `W3` and `Qp` call counts, the charged flushes, the cap-test and ring terms, the number of capped blocks and the seed (sum of capped solutions `12,060,847`, of capped work `442,961,663`, `791` capped blocks). (c) On the held-out calls of item 5 the same columns agree on all `36,000` calls between the program of this filing and the uncapped program of Section 52 (asserted by the aggregation). (d) The `--self-test` output of the final bytes equals that of Section 52 in trials `0`, `2..10`, the upper bound and the tail (item 7).

5. **The Second Held-Out Set.** `36,000` calls (`48` blocks each), seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c, 65399 bytes || i as 8 big-endian bytes)` for `i = 180,000 .. 215,999`. These indices were not run on any program of this line before this measurement and no decision about the program, the charge rule or the text was taken from them. The program of this filing was measured ONCE on them (the measured file has sha256 `28e062dd8fe8d2cce7ef0c9f877c3ac826dc20bb04888147c25e31c0482d4828`; the shipped file differs from it only in the four ledger constants that the measured function does not read). The full-work column (no cap) comes from the uncapped program of Section 52 on the same seeds (its capped columns agree with the capped run on every call). The set `i = 108,000 .. 143,999` of Section 52 served the program without the in-function cap and gave `38.48` (mean `38.1732`); the program of this filing has the same per-seed capped work, so that set is reference for this filing, not the set of its charge; the sets `i = 36,000 .. 107,999` gave `38.53` and `38.49` and the development set `38.49`. No choice between the sets was made after seeing a result: the charge of a filing is the one of the set that was never used before that filing's final program, and this set was fixed before the run. It is `0.01` operations per solution above the first held-out set (`+0.00023` bit): that difference is sampling noise between two sets (the per-seed quantities are identical), not an effect of the change. The function's own comparison of its keys with the reference keys runs on blocks `0..3` of each call that are not capped (`if blk<4 and not X`): `0` mismatches in all `36,000` calls of both runs; the solution counts are over all `48` blocks: `363,862,822` returned by the capped function against `361,737,062` charged after the cap (the difference is the rest of each crossing flush, work that is charged but not counted as solutions: conservative) and `442,918,260` by the uncapped program.

6. **The Measurement (Appendix P; participant-run, not organizer-executed).** The harness and the rule of Appendix C exactly as in Appendix O (capped solutions `min(s, 4,095)`, a block's work stops at the first flush that reaches the cap, `4` operations per charged flush and `1` per block, uncovered ring read, `b0 = 77,927 / (256 y)`, `y = min(measured capped yield, 209.33)`, clustered `SE`, charge `ceil_0.01(UCB99.9 x 1.005)`). Result:

```text
calls 36000 (idx 180000..215999), blocks 1728000, capped solutions 361737062 (209.3386/blk), uncapped 442918260 (256.3184/blk), capped blocks 24028 (1.39%)
sum(W) capped incl. cap-test and ring extras 13285377517 (cap-test 9294716 = 0.0257/sol, partial-flush ring extra 15050875 = 0.0416/sol, flushes charged 1891679)
R (hot path, capped, ops/sol) 36.7266  SE 0.0367  b0 1.4542 (y=209.3300)  hot_np mean R+b0 38.1808  99.9% UCB 38.2943  charge ceil_0.01(UCB x 1.005) = 38.49
full work: R 41.0973 SE 0.0452 mean 42.5515 UCB 42.6911 charge 42.91
99% / 99.99% UCB: 38.2662 / 38.3174
first half / second half hot_np mean: 38.0700 / 38.2929
50 shards: min 37.41 max 38.84 sd 0.292
shard list: 37.97, 38.22, 37.80, 37.73, 38.00, 38.17, 38.02, 38.09, 38.23, 38.13, 38.40, 38.16, 38.41, 38.11, 38.12, 37.77, 37.71, 37.88, 38.25, 38.01, 38.60, 38.36, 37.80, 38.11, 37.79, 38.62, 38.31, 38.04, 38.39, 38.57, 38.20, 38.02, 38.56, 38.07, 38.84, 37.93, 38.23, 38.23, 38.50, 38.15, 38.31, 37.99, 37.41, 38.28, 38.66, 38.75, 38.30, 38.34, 38.46, 38.32
```

7. **The Charge, The Ledger And The Organizer-Style Experiments.** **`hot_np = 38.49`** operations per capped solution (development set: `38.49`; first held-out set: `38.48`; the difference of the means held-out minus development is `+0.0051` operations per solution, smaller than the standard error of one set, `0.0367`), the ring `0.375`, the `W3` row `0.75` and every other term unchanged: `ops_per_sol = 38.49 + 0.75 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 62.311512`, `T_online = 2^55.40898`, `T_total = 2^55.45558162`, **`time_log2 = 55.45559`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.45559`**; change from D40N `-0.13044` bit, from D40S2 `+0.00023` bit. Sensitivities (Trial 1 of the final bytes): point estimate `55.37098`, `2x hot_np` `56.13191`, zero bit-slicing `56.94227`, `H3` `-0.5` bit `55.94209`, `-1.0` bit `56.43247`, `H6` `58.36852`, zero enrichment `56.14382`; Hoeffding work exponent `2.18e6` (`log10 = 6.338`); without work truncation at the cap (`hot_np = 42.91`) `55.55142`. `--self-test` (`PYTHONHASHSEED=0`, LF output, sha256 `fb7920674136f49ff2679748d5e43b3e78b0637b96801111ea529c7fad5aeb82`), compared with the output of Section 52:

```text
verify trial 0 pairs equal True differing observation keys: []
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 62.301512, 62.311512), ('primary_time_log2', 55.45536, 55.45559), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

8. **`H5`: What The Audits Can And Cannot Show (comparison count and power).** The live-block census of Appendix A reports `7` statistics: `da17_hits` (`667,209` against `666,957.43`, ratio `1.00038`), `maj18_pass` (`83,123`), `step18_hits` (`57` against `59.63`, `z = -0.34`), `step19_hits` (`3`), `ep_ge2_s18` (blocks with two or more Step-18 hits: `0`), `max_cold_blk` (`162`) and `max_da17_blk` (`50`). Exactly one of them tests the dependence between sibling solutions that `H5` needs, `ep_ge2_s18`; the other six are rate checks. A Bonferroni correction over all `7` at level `0.05` gives the two-sided threshold `|z| < 2.69` per statistic; the two statistics for which an expected value is stated here are far inside it (`z = -0.34` for `step18_hits`, about `+0.31` for `da17_hits`); the others (`maj18_pass`, `step19_hits`, `max_cold_blk`, `max_da17_blk`) are reported without an expected value and are not claimed to pass a test. Power of the one dependence comparison: with `lambda = 57/500,000` Step-18 hits per block the expected number of blocks with two or more hits under independence is `mu0 = 500,000 x lambda^2 / 2 = 0.00325`; observing `0` has probability `0.997` under independence, `0.97` if the sibling term were `10x` larger, `0.72` at `100x` and `0.04` at `1000x` (assuming the expected multi-hit count scales linearly with the factor `f`). With `0` observed, a factor `f` is excluded only for `f >= 922` (one-sided `0.05`) or `f >= 1,521` (level `0.05/7`); the chance of seeing at least one multi-hit block is `0.3%`, `3%`, `28%` and `96%` at `1x`, `10x`, `100x` and `1000x`. The census therefore excludes a sibling term only above about `920` times the independence value. `H5` stays an argument by independence of the siblings' free words, protected by the priced adverse row of a sibling term `10x` larger (`N_sol_req` x `1.0221`, `+0.0316` bit on `T_online`, relative to `E = 0.0024`); no measurement of same-cube against different-cube co-occurrence is claimed (the native runner of Appendix A is not part of this filing). **Overdispersion (disclosed; census counters `r38_live_blk_gt_32_da17 = 832`, `max_da17_blk = 50`):** the `667,209` `da17` hits give at least `579,881` same-block pairs (`832 x C(33,2) + 140,585`), `1.3026` times the Poisson reference `445,167.85`; consistent with variation of solutions per block and not separable from sibling dependence by the census; Section 57 measures relaxed key events instead.

9. **What Is And Is Not Held Out.** Held out: the hot-path charge (this section, Appendix P). Not held out and not precommitted: the q18, live-block and tail audits (Appendices A and B), whose seeds are public and whose rates enter as declared allowances priced by the adverse rows of Section 7; the organizer-executed experiments (`3 x 256 = 768` checked trials, none returns a pair by design) are consistency checks, not validations of the declared lower bounds. The cap of `4,095` solutions per block runs inside the shipped function; its test cost is charged by the harness rule of Appendix C; the strict-register spill row is a modeled schedule (Section 30).

## 54. The `C_16` (`W3`) Spill Row Is Priced From One Exhibited Static Schedule Of The Path-Independent Superset Graph (Fifth Priced Change, Program D40W): Row `0.75 -> 0.00` Ops/Sol -> `time_log2 = 55.43868`

1. **Why.** Section 30 priced the row on the `W3` graph of D29Q with an emission order exhibited as a swap-bit string; that graph had no data-dependent branch, so the order was one order for every call. Since Section 48 the planes of `W3` derived from the scalars (`K0`, `Kw1e`, `q1t`, `q4t`, the `30`-bit record word and the value-dependent planes of `Q4`) are constants chosen by branches on the scalar bits: the graph that a call executes depends on the call. A modeled allocation on each realized path is not an implementation that the program executes, and one order for one path is not an order for the others. This section prices the row from a single static schedule of the superset graph; its use on each realized path graph is checked numerically in item 7.

2. **The Superset Graph (MODEL; tracer `w3_super.py`, sha256 `c9d77095b35a5f0a1b262a3596db60f41b31a6c1f7c886ecfb7f79a062cc39d5`, built on the tracer of Section 30 item 2).** The graph of one call of `W3` is traced with the branch-chosen constants present as immediate operands and NOTHING folded: the planes of `K0`, `Kw1e`, `q1t`, `q4t`, the `30`-bit record word and the value-dependent entries of `Q4` are ordinary values (`0` or all-ones words) instead of the constants `C0`/`C1` that the helper functions fold; the entries of `Q4` that are fixed by module constants and `E5_FIX` stay folded because they are the same on every path. Result: `2,315` operations (`X` `1,564`, `B` `456`, `N` `129`, `R` `73`, `L` `66`, `O` `27`), `1,641` of them with two distinct predecessors, `32` scratch words (the plane of `Q[4]`) and `32` words of `Pe5` in registers; the traced graph is the same graph (`2,315` operations, `585` loads plus stores in the order of the program text) on all `35` calls of one hot call and on all `463` calls of `12` further hot calls (seeds `101 .. 112`). Every path of the program executes a graph obtained from this one by folding. The step from the schedule of the superset graph to a schedule of a path graph is NOT proved here: folding may replace an operation by an operation on other values (for example the helper `f1` with `h > 1` returns `O(y, z)` or `B(y, z)` where the superset graph has `X(imm, B(X(imm, y), X(imm, z)))`), so a fixed schedule of the superset graph does not by itself keep `y` and `z` together; the statement that `S_static` bounds every path is a sketch. The support is numerical and is given in item 7: the same emission rule and the same allocator, applied to the realized folded graph of every traced call, stay below the break-even of that item.

3. **The Exhibited Schedule (MODEL).** The emission order is the depth-first post-order of Section 30 item 3: `need(v) = max_k (k + k-th largest need among the predecessors of v)` (`1` for a leaf; `k` from `0`), roots (the output operations) in descending `(need, index)`, then every remaining operation in index order; the predecessors of an operation are visited in descending `need`, ties by ascending index; an operation with exactly two distinct predecessors carries one swap bit (`1` = visit its second predecessor first), the `1,641` such operations taken in index order. The swap bits, MSB first in hex (`1,641` bits followed by `3` zero bits, `411` hex digits; `791` bits are set; sha256 of the `1,641`-character string of `0`/`1` `00122de53d1a9d4c9bbc934a9b411ad44173dbc8727f55d33e03854a7ae523f1`): `393f7136723efca102f1b98a1551d91cb1555ac6fc8041af4ca813933b5f613ba6cae6de5a632094eb0baa51d1402bbc94d6d5d3f85c14030b199e3f4bc438a0a6fb20d486fb50c4dbc4c1e8c137cc63193e1635d955baa92dbd410f6243744ae59477f44ad4fd2e17f335c221db3a3306bad538cd0720300022104202e46efc7bc72a8f9d8eca5426939cad139419b1116f20f6c9aa2a1d67d3fff0a98727d6dfa603891d409e00010c03100221890ff6273a157280ce75fb8d9f7c529fd90e6e8eaf2ce68a98ac095e9ef0de0`. Allocator: `64` registers, Belady (furthest next use), the `32` scratch words loaded on demand, `Pe5` in registers, a computed value stored once when evicted and still needed, immediates free. Result: **`S_static = 342`** loads plus stores per call (`199` loads, `143` stores), against `585` for the order of the program text and `276` for the best free permutation found by annealing (not claimed: it is not a compact string). The count was produced by the annealer of the swap bits (best of `12` shards, `342 .. 355`) and REPRODUCED by an independent implementation (`check_order.py`, sha256 `863ac54988580ac5bf1951aeadaf43a4f704353d75f2bd064648041914ee6afa`: iterative emission, a scanning Belady written separately from the heap version of the annealer, a check that every operand is produced before its use) from the traced graph (`w3_graph_super.pkl`, sha256 `37d4986ec734b246629b8e23b04dfdbec287e71829528ffe2fc728155cd54e02`) and the string alone; its output:

```text
ops 2315 two-predecessor ops 1641 bits set 791 loads 199 stores 143 S_static 342
```

4. **The Row And The Measurement (Section 54 item 4; participant-run, not organizer-executed).** Row `= W3 calls per capped solution x (S_static - 392) + Qp sets per capped solution x 32`: the row is priced with `S_static = 342` per call, the count of the exhibited superset schedule (the `6157` traced realized paths cost `251 .. 332`, item 7), the lump `392` of the call that the row replaces is the part of `vm.ops+=708` of the function (`708 = 392 + 316` plane-constant branches), and `32` is the creation stores of the one real plane (`Q[4]`, `32` words per `Qp` set; the other planes are immediates). The call rates are measured with the harness of Appendix C (the function's cap inside, the cap test charged by the rule of Appendix C) on `36,000` calls of `48` blocks, seeds `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program, sha256 5138e2bcb7476b43e98e749b7f08bf3df71ac36876a32e12149c8ce2a820d56c, 65399 bytes || i as 8 big-endian bytes)` for `i = 440,000 .. 475,999`, which no measurement or decision of this line used before; `90` shards of `400` calls; the function's own key comparison (blocks `0..3` of each call, never a capped block): `0` mismatches. Result:

```text
calls 36000 mism 0
capped solutions 360604815 W3 calls 1542059 (0.004276 /sol) Qp sets 321051 (0.000890 /sol)
row = W3/sol x (342 - 392) + Qp/sol x 32 = -0.185326 ops/sol
units of 100 calls: 360 units, row -0.185326 SE 0.000050
UCB99.9: normal -0.185171, student-t(3.12) -0.185170, bootstrap -0.185173 -> stricter -0.185170
unfloored charge ceil_0.01(UCB x 1.005) = -0.18
charge with the floor at 0 = 0.00
sign check: 50 x W3/sol = 0.21382, 32 x Qp/sol = 0.02849
```

5. **The Charge And The Ledger.** The row is `-0.185326` ops per capped solution with a `99.9%` upper bound `-0.185170` (the stricter of the normal, Student-t and bootstrap bounds, `360` units of `100` consecutive calls, `200,000` resamples, seed `3`): negative, because the schedule needs `50` fewer loads plus stores per call than the lump. The rule `ceil_0.01(UCB x 1.005)` would give `-0.18`; **no credit is taken below the lump: the row is floored at `0`, charge `0.00`** (the lump `392` per call stays in `hot_np`, which is a fixed overcharge against the schedule). The creation stores of the scalars `K0`, `Kw1e`, `q1t`, `q4t` and `K1` (about `5` words per `Qp` set, at most `0.0044` ops/sol) are not in the row; the distance of the row to the floor (`0.185`) covers them. `hot_np = 38.49` is unchanged (Section 53). `ops_per_sol = 38.49 + 0.00 + 0.375 + 10.804044 + 10.680855 + 1.196613 + 0.015 = 61.561512`, `T_online = 2^55.39151`, `T_total = 2^55.43867008`, **`time_log2 = 55.43868`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.43868`**; change from D40N `-0.14735` bit, from D40T (row `0.75`) `-0.01691` bit; without the floor (row `-0.18`) the value would be `55.43459`. The point-estimate constant of `compute_exact_ledger()` moves from `62.04` to `61.30` (floored row `0.00` instead of the measured mean `0.74` of Section 30). Sensitivities (Trial 1 of the final bytes): point estimate `55.35425`, `2x hot_np` `56.12135`, zero bit-slicing `56.93626`, `H3` `-0.5` bit `55.92502`, `-1.0` bit `56.41528`, `H6` `58.36629`, zero enrichment `56.12670`; Hoeffding work exponent `2.13e6` (`log10 = 6.328`); without work truncation at the cap (`hot_np = 42.91`) `55.53560`. `--self-test` (`PYTHONHASHSEED=0` and `1` give the same output; LF output, sha256 `671a9f334ac7263f407486aa7edaa427e15b0ee6a6078e13a27982efe6097be1`), compared with the output of the program of Section 53:

```text
verify trial 0 pairs equal True differing observation keys: []
verify trial 1 pairs equal False differing observation keys: [('ops_per_sol', 62.311512, 61.561512), ('primary_time_log2', 55.45559, 55.43868), further sensitivity keys omitted (ledger of the section)]
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

6. **Reading The Risk.** The schedule is a modeled one: the program does not contain the allocator or the order (as in Section 30). What is exhibited is one static schedule of the superset graph, its count and an independent reproduction. That `342` bounds every path is a sketch, not a proof (item 2). The charge `0.00` does not need it: it needs only that the spill cost of a call does not exceed the lump of `392` per call that `hot_np` already contains (`392 - 32 x Qp/sol / (W3/sol) = 385` loads plus stores per call), and item 7 gives the distribution over realized paths against that break-even. For paths that were not traced the statement is heuristic `H10` (Section 56). If a reviewer does not accept the schedule the row stays `0.75` of Section 30 and `time_log2` is `55.45511` on this ledger (the filing D40T: `55.45559`); if a reviewer accepts credit below the lump the row would be `-0.18` ops/sol.

7. **Realized Paths (numerical support of the floored row; heuristic H9).** The function of this filing was run with its folding ON and the executed operation sequence of each `W3` call of the traced hot calls (`verify_hot_static_e2e`; the `36,000` rate calls of item 4 were not path-traced) was recorded (the tracer of Section 30 item 2, `path_check.py`): `6157` calls in two series: hot seeds `200..259` (`6` shards of `10` seeds, `2567` calls, `141 .. 190` distinct path graphs per shard) and seeds `500..579` (`8` shards of `10` seeds, `3590` calls, `1354` distinct path graphs in the union of the shards, `1759 .. 1916` operations per path graph). Every call is one realized path graph; each was scheduled by the SAME rule as item 3 with all swap bits `0` (need-labeled depth-first emission) and the SAME `64`-register Belady allocator. Loads plus stores per call: over the `2567` calls of the first series `251 .. 332` (mean `303.3`); over the `3590` calls of the second series `265 .. 331` (mean `304.8`, maximum `331`); calls above `342`: `0`; calls above the break-even `385`: `0`; the order of the program text on the same paths costs about `413` (up to `473`). So every realized path is scheduled below the break-even `385` (and below the lump `392`) with a margin of at least `53` loads plus stores to the break-even (floor charge `0.00`). This is evidence over realized paths, not a proof over unrealized ones; the traces and the per-shard outputs are in the evidence folders `WREN_PATHCHK` and `WREN_PATHCHKB`. Section 56 repeats the traces on `43,001` further and earlier calls with per-call data, on random and on extreme constant planes, and states heuristic `H10` for the paths that were not traced.

## 55. The RF1-256K Term Is Priced With The Executed Mix Of Its Hits (`6 + 0.114382 x 42 -> 6 + 0.114382 x 40.51`: `10.804044 -> 10.63361482` Ops/Sol) -> `time_log2 = 55.43815`

1. **What was priced.** The probe of `RF1-256K` costs `6` operations when the bitset bit is clear (miss), `46` when the bit is set and the remainder check fails (hit-fail) and `48` when it is set and the remainder matches (hit-ok); these are executed counts of `verify_rf1_256k`: miss `6` and hit-ok `48` are printed by Trial 0 (`rf1_miss_ops`, `rf1_hit_ok_ops`, `0` mismatches); hit-fail `46` was measured by flipping the remainder of each of `400` stored keys (`0` mismatches; the `800` random draws of the shipped Trial 0 never hit a stored slot with a wrong remainder, so its `rf1_hit_fail_ops` prints `0`). The ledger of Section 6 charged `6 + p_bit x (48 - 6) = 6 + 0.114382 x 42`: every bitset hit at the hit-ok cost.

2. **The mix.** A hit-ok is exactly a hit that leads to a cold `cs_cube_exact` call, so `P(ok | hit) = (cold calls per solution) / (bitset hits per solution)`. Audit of Appendix A (`500,000` live `38`-round blocks, `104,667,306` solutions): `p_bit = 0.114285`, cold calls per solution `0.028584`, ratio `0.25011`; with the declared allowance of the cold rate (`0.028635`, Section 6) over the audited bitset rate the ratio is `0.25056`, which is used as the upper bound. The executed extra cost of a hit over a miss is then `40 + 2 x P(ok|hit) <= 40 + 2 x 0.25056 = 40.5011`, charged `40.51` (rounded up at `0.01`). RF1 = `6 + 0.114382 x 40.51 = 10.63361482` ops/sol, `0.170429` less than before; the bitset rate `0.114382` is unchanged and the cold rate `0.028635` and the `cs_cube_exact` charge are unchanged.

3. **The ledger.** `ops_per_sol = 38.49 + 0.00 + 0.375 + 10.63361482 + 10.680855 + 1.196613 + 0.015 = 61.39108282`, `T_online = 2^55.39097`, `T_total = 2^55.43814756`, **`time_log2 = 55.43815`** (rounded up at `5` digits), memory `19.9958 < 20`, scalar **`55.43815`**; change from D40W `-0.00053` bit (the RF1 lever alone `-0.00388`; the sibling allowance of Section 58 `+0.00335`). The point-estimate constant of `compute_exact_ledger()` moves from `61.30` to `61.13`. Sensitivities (Trial 1 of the final bytes): point estimate `55.35037`, `2x hot_np` `56.12233`, zero bit-slicing `56.93831`, `H3` `-0.5` bit `55.92449`, `-1.0` bit `56.41475`, `H6` `58.36622`, zero enrichment `56.12617`; Hoeffding work exponent `2.12e6` (`log10 = 6.326`); without work truncation at the cap (`hot_np = 42.91`) `55.53533`. The hot function is the function of Section 53 byte for byte; the shipped file differs from the measured file in the ledger constants and the Trial-0 hot-static gate threshold only (this filing: `65,504 B <= 65,516 B`). `--self-test` (`PYTHONHASHSEED=0` and `1` give the same output; LF output, sha256 `f08b6703145da419b3813d80eba90cacc4dbac579a645e7827b3b50de1766add`), compared with the output of the program of Section 54:

```text
verify trial 0 pairs equal True differing observation keys: []
verify trial 1 pairs equal False; the differing observation keys are the ledger observations (`ops_per_sol`, `primary_time_log2`, `primary_scalar_score`, the seven sensitivities, the two Hoeffding exponents, `p_succ_bonferroni_lb`)
verify trials 2..10 pairs equal True differing observation keys: [] (each)
upper identical
tail identical
```

4. **Reading The Risk.** The change prices an executed count by its measured mix instead of by its worst case (as `hot_np` is priced by its measured mean); the mix comes from the public-seed audit of Appendix A (participant-run, `holdout_nonce = null`) through the declared rates, so it carries the audit's assumptions (heuristic `H2`, uniform behaviour of the cold calls). It does not touch the program: only a ledger constant and the point-estimate constant change. If a reviewer does not accept the mix the term stays `10.804044` and the entry is D40W (`55.43868`). The unchanged worst-case pricing of `cs_cube_exact` (`373` for every cold call) is NOT changed here.

## 56. Heuristic `H10`: The Spill Row Holds For The `W3` Paths That Were Not Traced (Tolerance `0.65%`, `43,001` Traced Calls, `0` Above `342`, Cap `7,000`); No Number Of This Filing Changes

1. **The statement that is needed.** The charged row `0.00` of Section 54 holds if the mean spill per `W3` call is at most the break-even `S_b = 392 - 32 x (Qp/sol) / (W3/sol) = 392 - 32 x 0.000890 / 0.004276 = 385.338` loads plus stores (rates of Section 54 item 4: `1,542,059` `W3` calls, `321,051` `Qp` sets, `360,604,815` capped solutions). Let `p` be the fraction of calls whose path graph needs more than `342` loads plus stores (`342` = the exhibited schedule of Section 54 item 3) and let each such call cost the universal cap `C = 7,000` of item 2. Then the mean is at most `(1 - p) x 342 + p x 7,000`, which is at most `S_b` if `p <= (385.338 - 342) / (7,000 - 342) = 0.0065` (`0.65%`). **`H10`: the fraction `p` of calls of the attack whose path graph needs more than `342` loads plus stores is below `0.65%`.** The statement is about the population of path graphs.

2. **The universal cap (MODEL).** A path graph has at most `2,315` operations (the superset count of Section 54 item 2; the traced path graphs have `1,552 .. 2,035`), every operation has at most `2` predecessors, and the allocator of item 3 stores a computed value at most once and loads at most once per use: at most `2,315 x (1 + 2) = 6,945 <= 7,000` loads plus stores per call for any path graph and any such allocation. The premise (at most `2,315` operations on every path) rests on item 5; with cap `14,000` the tolerance is `0.32%`.

3. **The traced population (participant-run, public seeds, not organizer-executed).** Every call was scheduled by the rule of Section 54 item 7 (need-ordered depth-first emission, all swap bits `0`, `64` registers, Belady, scratch words loaded on demand) on the executed operation sequence of the function of this filing (tracer files of the measured program, whose hot function is the function of Section 53). Loads plus stores per call:

```text
series (evidence folder): population | calls | distinct graphs | S min..max | mean | >342 | >385
WREN_PATHCHKB: hot seeds 500 .. 579 | 3590 | 1354 | 265..331 | 304.8 | 0 | 0
WREN_PATHCHKC: hot seeds 700 .. 779 | 3378 | 1340 | 261..334 | 303.8 | 0 | 0
WREN_PATHIDX: rate-rule seeds i = 440,000 + 3,000 j + 37 k | 5023 | 1936 | 254..329 | 302.6 | 0 | 0
WREN_PATHIDXB..F: rate-rule seeds i = 520,000 + 3,000 j + 41 k, then 600,000, 700,000, 800,000, 900,000 (five series) | 24997 | 9737 | 256..335 | 303.9 | 0 | 0
WREN_PATHRND: random constant planes, seeds 900 .. 979 | 3490 | 3490 | 256..335 | 303.0 | 0 | 0
WREN_PATHEXT: all-zero, all-one, alternating planes | 2523 | 3 | 174..328 | 270.3 | 0 | 0
TOTAL | 43001 | 17860 | 174..335 | 301.75 | 0 | 0
histogram of S in bins of 10 (bin start: calls): 170: 841, 250: 4, 260: 134, 270: 655, 280: 2869, 290: 9333, 300: 16004, 310: 10250, 320: 2844, 330: 67
```

The first series of item 7 (seeds `200 .. 259`, `2,567` calls, maximum `332`) has no per-call file and is not in the table. The `3` extreme graphs cost `174` (all zero, `1,552` operations), `328` (all one, `2,035`), `309` (alternating, `1,838`). Rate-rule seeds follow the rule of Section 54 item 4; the series `WREN_PATHIDX` uses indices of the rate measurement (`440,000 .. 475,999`), the later series indices that no measurement used. sha256: `path_check.py` `9e3e2f08ffb25dcbbdb29df794eb0a92c19752f748faac6ecda486dd9aaa1a0b`, `path_check_idx.py` `36100cde4a35da4dc8528ec3e2c57e10547970b97949307c5a2d1fa5a432b270`, `path_random.py` `73147fa7a225a117d8f46e76a1df556bfc2aef503d083cfe13e376bd573e0338`, table script `agg_all.py` `0c93434ecf1a35ca72858df4abbe21b6b80cd6b5b9b4aa5833f3af3d381dad6b`.

4. **Reading.** None of the `43001` calls exceeds `342` (maximum `335`). If the calls were independent draws, `0` exceedances give the one-sided `99.9%` bound `p <= 1 - 0.001^(1/43001) = 1.61e-04`, `40.5` times below the tolerance `0.0065` (counted by the `17,860` distinct graphs the bound is `3.9e-04`, `16` times below); the mean spill is then at most `(1 - p) x 342 + p x 7,000 = 343.07`, `42.3` below `S_b`. The unfloored row (`-0.185`) is not credited; the charge stays `0.00`.

5. **Why the traced paths should speak for the others (a sketch, not a proof).** Folding deletes an operation, returns one of its operands or its complement, or runs it on a subset of its operands, so a schedule of the superset graph should project to the path graph; loads, stores and swap-bit order are NOT shown to project.

6. **What is not claimed and the price of failure.** The traces are participant-run; the allocator and order are a Python model that the program does not contain (the order of the program text costs `349 .. 473` per call on the realized and random-plane paths, `226 .. 518` with the extreme planes, above the lump `392` on about `90%` of the calls); the sample is drawn by seed rules and speaks for the attack only if the data planes behave as pseudorandom words (`H8`); the attack makes about `9 x 10^15` calls (`0.004276` per solution times `2.098504e18` solutions). If `H10` is rejected the row is `0.75` of Section 30 and `time_log2 = 55.45511` on this ledger (`+0.017` bit), as stated in Section 54 item 6.

## 57. `H5`: Held-Out Sibling-Pair Counts Of Relaxed RF1-Key Events On 192,000 Live Blocks (Appendix R); Context For Section 58

1. **What is measured and why.** `H5` needs that siblings in one block do not collide more often than independence allows (Section 53 item 8); the conditioned event (about `2^-62`) cannot be sampled and the census of Appendix A excludes a factor only above `920`. Live blocks come from the program's own `_shc`, `X8`, `X7` (the epoch enumeration of Trials 7 to 10); every solution gets its `W5` key and `21`-bit RF1 index `h`.

2. **Design (precommitted, held out).** Plan, `15` statistics, estimator and index range were written before any held-out row ran (sha256 `746dc8a9495b62964c675deb621538bf6ca4b3635ff385ac0031ddd44d4e9bd5` of the first `2,386` bytes of the precommit file, its state before any result was read; that state includes addendum 1, written after the rows had started, which fixes that the headline excludes blocks of `4,096` or more solutions, which the attack truncates to `4,095`; later addenda concern other batches). Blocks `i = 5,000,000 .. 5,191,999` (`64` rows of `3,000`), `seed_i` = first `8` bytes (big-endian) of `SHA256(bytes of the filed D40F program || i)`, `m0 = _SR("h5pair:<row>", seed_i)` (`16` words); Events on `h`: `L_b` low `b` bits, `H_b` top `b` bits `0`; `M_b` top `b` bits of `(h x 0x9E3779B1 mod 2^21)` `0` (a random set); `b = 3, 6, 9, 12, 14`; the table keeps `M3, M12, H6, H12` (all `15` are in the aggregate). Statistic: same-block pairs `sum C(n_b, 2)` against `sum over 9 size strata of p_s^2 P2_s`, ratio `R`; bootstrap over the `64` rows (`150` resamples). sha256: `h5_pair.py` `315be33b22d45e85b7833c02e8fbf69ede13b59724b83126267956243d81c39d`, program `32e77779a55e1aea67895dfc8e7c0230ddf01a86a94eb2559b7ccb056d855d2d` (the shipped file differs from it only in two ledger literals), aggregate `c0d3a74b5878cf26d8812cfe78a7374fa86e0e36f3aba3e3173bf0fe75b03415`.

3. **Result.** `192,000` blocks, `48,268,302` solutions, duplicate `c16` keys inside a block: `35` (of `48.3M`). Pairs and ratio for blocks below `4,096` solutions (the headline):

```text
stat | pairs obs (n<4096) | pairs exp | ratio [95% bootstrap]
H6 | 7545487 | 5946326.6 | 1.269 [1.259, 1.281]
H12 | 4825 | 1365.9 | 3.532 [3.373, 3.694]
M3 | 384979153 | 384916322.2 | 1.000 [0.999, 1.001]
M12 | 1511 | 1517.0 | 0.996 [0.936, 1.047]
```

4. **Reading.** Random-set events (`M_b`) show no clustering (`1.000` at `2^-3`, `0.996` at `2^-12`, half-width about `0.05`); structured events cluster (`H_b` `1.27` at `2^-6`, `3.53` at `2^-12`): sibling keys share structure in their bits. Neither bounds the factor at the Step-18 depth; the real-function events of Section 58 carry the allowance.

5. **Not claimed.** Not organizer-executed; the key function, not the Step-18 event.


## 58. `H5`: The Sibling Allowance Is Declared At `f = 2.0` (True Factor Up To `4.0`) And Priced (`mu_req 0.49564 -> 0.49683`): `time_log2 55.43480 -> 55.43815`

1. **The change.** The success relation of Section 6 is `mu_req = -ln(0.61) / ((1 - E) x 0.9997)` with the sibling allowance `E`. Before this filing the declared `E = 0.0024` (the independence value). This filing declares `E = 0.0024 x f` with **`f = 2.0`**: `1 - E = 0.9952`, `mu_req = 0.49683`, `1 - exp(-0.49683 x 0.9952 x 0.9997) = 0.3900003 >= 0.39`. Two literals of `compute_exact_ledger()` change (`mu` and the factor of `p_succ_bonferroni_lb`; program `65,504 B`, same size); `N_sol_req = 2.098504e18`; the sample count grows by `log2(0.49683 / 0.49564) = +0.00346` bit and `time_log2` `55.43480 -> 55.43815` (`+0.00335` bit). `f = 2.0` is declared, not a measured bound (item 3). What it covers: Section 6 step 2 gives `Pr[Y_j >= 1] >= E[Y_j] (1 - E[Z_j - 1 | u collides] / 2)` (second-order Bonferroni), while the ledger charges the factor `1 - E` with `E = 0.0048`, twice that term; so `P_succ >= 0.39` holds for every true `E[Z_j - 1 | u collides] <= 2 x 0.0048 = 0.0096`, i.e. a sibling factor up to `4.0` times the declared independence value `0.0024`.

2. **The measurements (held out, precommitted, participant-run).** Events are the REAL downstream function of the shipped program for the one cube it contains (`build_rf1_table` of the Goldzweig pair, one corner): `d = (tp7 + t27p - t17 - t27) mod 2^32`, the `dA17` difference of `run_online_collision_attack`, and `D_b` = the low `b` bits of `d` are `0`. The rate of `D_b` is NOT `2^-b`: the column `rate` is events per solution, as `2^-x`. Batch 1: `b = 3 .. 16`, indices `9,000,000 .. 9,143,999`, `144,000` blocks, `37,308,332` solutions. Batches 2 and 3 (pooled by summing counts): `b = 14 .. 28`, indices `10,000,000 .. 10,143,999` and `11,000,000 .. 11,287,999`, `432,000` blocks, `110,534,496` solutions. `48`, `48` and `96` rows of `3,000` blocks; plan, events and estimator in the precommit file: addendum 4 (first `3775` bytes, sha256 `6d7f0e873808471e1e08ecbc78b95e7ecbc6f6a334fcaf8927c9e50045843f46`), addendum 5 (first `4352` bytes, `cf4b9e33da14a2b79f395409ea52aa51e946fee5f69b0db799d09e10499cc7f1`), addendum 6 (first `4739` bytes, `9b46ed71956cde4475cde1c1ea68bc036ae5686866637cbc4a509b9b9eac0ac4`), each written before its rows were queued (self-stamped). Blocks, strata and estimator as in Section 57 item 2 (empirical rate per size stratum). sha256 of the aggregates: `0c6dbe4fb81c81f9901fd8c9388148edf3607b7af5a347385073f61d7868ffcd` (batch 1) and `d9027a893515f16628c6f98ec695969b34f0aa405fee79240f4698b2e8fcbe62` (batches 2 and 3). Same-block pair ratio, blocks below `4,096` solutions (headline):

```text
batch stat | rate | pairs obs | pairs exp | ratio [95% bootstrap]
1 D3 | 2^-2.6 | 510699784 | 508486844.7 | 1.004 [1.003, 1.006]
1 D9 | 2^-4.4 | 44464818 | 43965281.3 | 1.011 [1.009, 1.013]
1 D12 | 2^-6.7 | 1732392 | 1692054.0 | 1.024 [1.019, 1.030]
1 D14 | 2^-8.7 | 108844 | 105795.3 | 1.029 [1.017, 1.039]
1 D16 | 2^-9.5 | 39113 | 37762.9 | 1.036 [1.024, 1.053]
2+3 D18 | 2^-11.5 | 7326 | 7162.7 | 1.023 [0.997, 1.044]
2+3 D20 | 2^-13.6 | 433 | 369.0 | 1.173 [1.058, 1.324]
2+3 D22 | 2^-13.6 | 432 | 368.3 | 1.173 [1.050, 1.323]
2+3 D24 | 2^-14.7 | 80 | 69.4 | 1.153 [0.959, 1.452]
2+3 D26 | 2^-15.8 | 15 | 14.7 | 1.023 [0.518, 1.565]
```

3. **The declared factor.** The ratio rises slowly with event depth (`1.004` at `2^-2.6`, `1.04` at `2^-9.5`, `1.02` at `2^-11.5`) and the deepest statistics with pairs are `1.17 [1.06, 1.32]` at `2^-13.6` (`433` pairs; `D20`, `D22`: nearly the same events), `1.15 [0.96, 1.45]` at `2^-14.7` (`80` pairs) and `1.02 [0.52, 1.57]` at `2^-15.8` (`15` pairs); `D28` has `2` pairs. Batch 2 alone had given `1.27` and `1.36` there (`162`, `30` pairs), batch 3 alone `1.12` and `1.05`. The premise that item 1 needs is a true sibling factor `<= 4.0`; the largest upper bound among statistics with at least `30` same-block pairs is `1.452` (`D26`, `15` pairs: `1.565`); linear fits of the excess against event depth extrapolate to `2^-31` as `1.2` (all points; through the upper bounds `2.0`), `1.6` to `1.9` (the `3` or `4` deepest statistics) and, through their upper bounds, `2.5` to `3.6`: all below `4.0` for LINEAR fits only: a quadratic through the four deepest points gives `3.0` and through their upper bounds `9.9`, an exponential in depth far more; the pooled points look like a step at `D20`. None is measured: the Step-18 event (`2^-31`) is NOT measured and `4.0` is a declared premise, not a bound. Batch 2 was chosen after batch 1 was read and batch 3 after batch 2 was read.

4. **Price and what it does not cover.** A larger `f` costs `log2(0.9952 / (1 - 0.0024 f))` bit on the sample count: `f = 3.53` `+0.00533`, `f = 10` `+0.02811` (ledger factors, each covering a true factor twice as large; listed, not applied); above a declared `2.16` the entry is worse than D40W (`55.43868`). Not claimed: the Step-18 event itself, any other cube, the depth `2^-31`. If a reviewer rejects `f = 2.0` the entry is not valid; the filing D40W carries the same allowance with `f = 1` and no measurement.

## 59. The Step-18 Term Is Priced With The Executed Mix Of Its Kernel Calls (`0.006399 x 187.0 -> 0.006399 x 149.42`: `1.196613 -> 0.95613858` Ops/Sol) -> `time_log2 = 55.43267`

1. **What was priced.** The Step-18 kernel of Section 37 (`verify_step18_abort`, function `ker`) tests `Maj_18` first and returns `False` when it fails; only when `Maj_18` passes does it evaluate `dE_18`. The ledger of Sections 4 and 37 charged every `dA_17` hit at the longer path: `161` operations (kernel worst case, the Trial 0 bound `s18w <= 161`) plus `26` operations of the `m7` unpack, `187.0`, so `0.006399 x 187.0 = 1.196613` ops/sol. The `26` operations are charged on every hit in this entry too; only the kernel part is changed.

2. **Executed path costs.** `960,000` draws of the kernel inputs of `verify_step18_abort` (`128` per seed, seeds `0 .. 7,499` (three runs of `2,500`) of `_SR("s18probe:t0", seed)`, the shipped function with the `WordRAM256` operation counter; the harness `s18probe.py`, sha256 `fbf38c78fe37915fdd5d0cb8d3f1084b0b6570a864cf586e751429d0427e85ed`, only records (`Maj_18` result, operations, kernel result) instead of the two `max` sets; `python -I s18probe.py <first> <last+1> experiments/v3_rf1_r38.py`, about `45` s per `2,500` seeds; the harness is participant-run evidence and not part of the package): every draw with `Maj_18` failing (`879,920` draws) cost exactly `118` operations, every draw with `Maj_18` passing (`80,080` draws) cost exactly `161`, and `0` of the `960,000` kernel results differed from the scalar reference (`mism = 0`). The cost of a call depends only on the `Maj_18` outcome. The harness draws (random `Q`, `e5` on one record) are not `dA_17` hits: their pass share `0.0834` is not evidence for the live share, which item 3 gives; only the per-path costs are taken from them.

3. **The live share (Appendix A, public seeds).** Over the `500,000` live `38`-round blocks of Section 5.2 item 3 (`104,667,306` solutions; Appendix A, `r38_live_blocks = 500000`) the kernel is run on every `dA_17 == 0` corner: `da17_hits = r38_live_da17_hits = 667,209` corners (expected `666,957.43`), of which `maj18_pass = r38_live_maj18_pass = 83,123` pass `Maj_18` (`0` blocks above the cap of `128` hits, maximum `50`; the lines are Section 5.2 item 3 and the Appendix A summary line `r38_live_da17_hits`): `P = 83,123 / 667,209 = 0.124583`; one-sided `99.9%` normal upper bound with the hits taken as independent draws (`P + 3.0902 sqrt(P(1 - P) / 667,209)`): `0.125833`. Mean kernel cost at the bound: `118 + 0.125833 x (161 - 118) = 123.411`, rounded up at `0.01`: `123.42`; with the `26` operations of the `m7` unpack: `149.42` per hit.

4. **The ledger.** `ops_per_sol = 38.49 + 0.00 + 0.375 + 10.63361482 + 10.680855 + 0.006399 x 149.42 + 0.015 = 38.49 + 0.00 + 0.375 + 10.63361482 + 10.680855 + 0.95613858 + 0.015 = 61.15060840` (was `61.39108282`, `-0.24047442`), `T_online = (2.098504e18 x 61.15060840 x 1.0004) / 2728 = 2^55.38531`, `T_total = 2^55.43266780`, **`time_log2 = 55.43267`** (rounded up at `5` digits; D40X8: `55.43815`, change `-0.00548` bit), memory `19.9958 < 20`, scalar **`55.43267`**. `mu_req` and `N_sol_req = 2.098504e18` do not change, so the success bound of Section 6 (`0.3900003`) does not change. The point-estimate constant of `compute_exact_ledger()` moves from `61.13` to `60.89` (the same shift, `-0.2405`). The sensitivities of Section 7 are those of Trial 1 of the final bytes; Hoeffding work exponent `2.10e6` (`log10 = 6.323`). `--self-test` (`PYTHONHASHSEED=0` and `1` give the same output; LF output, sha256 `dc52d3e46805e8527d29c948f3bd0a3b9701b257c640fb5b99e56f1c63a45be5`), compared with the output of the program of D40X8 (sha256 `ce39e5c3...`): the outputs differ in Trial 1 only, in `11` ledger observations (`ops_per_sol`, `primary_time_log2`, `primary_scalar_score`, the seven sensitivities, `h_work_exp_log10`); the other trials, the upper bound and the tail output are identical.

5. **How much the price depends on the share.** Same ledger, other values of the pass share `P` (charged kernel cost `ceil_0.01(118 + 43 P)`, plus `26`):

| Pass share `P` | charge per hit | Step-18 term | `ops_per_sol` | `time_log2` |
|---|---:|---:|---:|---:|
| charged share (`99.9%` UCB) `0.125833` | `149.42` | `0.95613858` | `61.15060840` | `55.43267` |
| `0.15` | `150.45` | `0.96272955` | `61.15719937` | `55.43282` |
| `0.20` | `152.6` | `0.9764874` | `61.17095722` | `55.43314` |
| `1.00` (every hit at the pass cost: the ledger of D40X8) | `187` | `1.196613` | `61.39108282` | `55.43815` |

The price is linear in `P`: `-0.00548` bit at the bound, `0` at `P = 1`.

6. **Measured, assumed (heuristic `H11`).** Measured (participant-run): the per-path costs `118` and `161` (item 2, `960,000` draws, `0` mismatches) and the two live counts (public seeds, `holdout_nonce = null`). Assumed: that the attack's `dA_17` hits have the `Maj_18` pass share of the audited live blocks (`H8`), that the `Maj_18` predicate counted by the audit is the one the kernel tests, that the hits act as independent draws for the upper bound (only the totals of the audit exist; hits cluster in blocks, so the bound is optimistic, but a share `0.2` costs only `+0.00047` bit, item 5), and that the `26` operations of the `m7` unpack stay charged on every hit. If a reviewer does not accept the mix, the entry is D40X8 (`55.43815`); nothing else in this entry depends on it.

---

## 60. `v4 opt_A` `WordRAM256` Hot-Path Redesign (`hot_np 38.49 -> 28.44`, `ops/sol 61.15060840 -> 51.10060840`, `time_log2 55.43267 -> 55.18278`, `-0.24989` Bits)

### 60.1 Scope, Zero Table Risk, and Exact Attribution
This filing keeps **every** RAM region, differential parameter, table audit, and non-`hot_np` ledger row of CyberAxe's (`@Jbenisek`) `120e0d8b` (`PR #2007`, `D40X10`, `55.43267`) **100% unchanged**: `peak_ram_bytes = 1,045,504 B` (`memory_log2_bytes = 19.9958`, 17 regions, 0 B slack), `G = 14,336` cubes, `N_cl = 239,616`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `H5 f = 2.0` (`mu_req = 0.49683`), `RF1-256K = 10.63361482`, `cs_cube_exact = 10.680855` (`238/373`), `Step-18 = 0.95613858` (`118/161 + 26`, charged `149.42`), `ring = 0.375`, `verify = 0.015`, `T_pre = 2^50.48`, and `C(38) = 2728`. Only the deterministic `WordRAM256` `hot_np` kernel (`_h4` inside `experiments/v4_rf1_r38.py`, `65509 B <= 65,536 B`, sha256 `663f7506a28200c83d8897ca0b2de7bccedb0bd7ad9ccc93bbc4df27e3a51c68`) changes, with **in-function** cap-test charging (`4` ops/flush + `1` op/block executed directly inside `_h4`).

### 60.2 Exact Zero-Loss Algebraic & Structural Cuts Inside `_h4`
1. **`W3_dp` (`e5[31]` double-pumping, `512` sols/call vs `256`):** On `hi = 0`, flipping `e5[31]` shifts `c16` by `±2^13 ± 2^24 ± 2^28 mod 2^30`, computing `Pc1` from `Pc0` via 3 sparse carry ripples (`_wf` `hi == 0`, mask `1073740349`). On `hi = 1`, `S0(1<<31) = {9,18,29}` and `S1(1<<31) = {6,20,25}` enable sparse `W2` recomputation starting at bit `6` (`_w2`, `hi == 1`, mask `1056963133`).
2. **`W3_dp_wipair` (`(0,3)` and `(1,2)` `wi` quad-pump, `1,024` sols/call):** Across `W8_T5 = (0x16185001, 0x161a5001, 0x161c5001, 0x161e5001)`, `ke4` (`0x8b893361, 0x8b873361, 0x8b853361, 0x8b833361`) differs **strictly in bits `{17,18,19}`**. `W3` shares `e5t, a1t, n5s, ma, Pa[0..16], Pe[0..16]` and runs sparse `W2` (`_w2`, `st = 17`) for `u0b/v0b`. Note: `102 <= nh <= 128` (`hi = 1`) routes directly through `W3_dp` (no separate `128`-lane `W3` copy), keeping `v4_rf1_r38.py` readable and under `64 KiB`.
3. **`k = 21..29` pair convergence with live `WordRAM256` `(0,3)` guard:** Bits `20..29` of `c4c` are identical across all `wi = 0..3`. Exhaustive check of all `2 x 16 x 64 = 2,048` inputs `(wa,wb) x ef[17..20] x (c1,c4,c0,c2,w0,w1)` surviving `k = 17..20` (`V7_MASK` bits `17..18`): pair `(1,2)` has **`0/1,024` diffs** on all 6 state bits; pair `(0,3)` has **`0/1,024` diffs** on `(c1,c4,c0,c2)` and `16/1,024` theoretical diffs solely on `(w0,w1)`. Therefore `_h4` executes a live 5-op `WordRAM256` check `Br(B(O(X(sa[5],sb[5]), X(sa[6],sb[6])), ac))` on pair `(0,3)` and falls back to separate single-`wi` `k=21..29` DFS if ever nonzero (`c4_diff = 0` observed across all `96,000` held-out blocks / `20,130,733` capped sols in Appendix S, and `0` across `H252`'s `57,600` blocks). Zero hidden convergence assumption!
4. **7-lane SIMD `_sp` (`sw7_simd` / `sw7_simd_pair`, `0` magic ops):** Unpacks 7 `p18` values directly to `Se5` inside 256-bit SIMD (`_R0.._R4`, `_M7F`), removing `120e0d8b`'s `vm.ops += 5` magic unpack charge. Dispatch thresholds: single `nh < 182` (`hi=0`) / `102` (`hi=1`), pair `nh < 140` (`hi=0`) / `128` (`hi=1`).
5. **`gq` `all0/all1` plane hoisting, `Z1_flat_skip0` + `PRE16`, `Z2_hier`, `k = 17` parity sharing (`0&2`, `1&3`), hoisted `sv`/`sc`, and `X9` `nz = 18`:** Identical output bit-for-bit to `v3` (`Trial 0`: `0` mism vs `X8`; Appendix S: `0/200` mism). Note `_h4` uses `len(po) & 255` (`256`-lane batch buffer, `<= 16` words = `512 B`).

### 60.3 Honest Conservative `W3_dp`/`W3_dp_wipair` Spill + `X9` + `q4p` + Scalar-Branch Lumps (`H9`, `H10`, `H12`)
To eliminate any risk of under-charging `W3` spills, `X9` output spills, `Q[4]` scratch loads, or scalar-plane branch re-reads (compare `120e0d8b` Sec. 54 where `708 = 392 Belady64 + 316 scalar branches`), we measured exact 64-register Belady MIN loads+stores **with the full `align_and_x9` DAG included and all `32` `q4p` words loaded on demand** (16 random plane trials each) and charged lumps strictly above worst-case `ld+st + full re-branched scalar-plane ops` (no credit below lump; `spill_row = 0.00`):

| Kernel Mode | DAG Nodes | Belady64 `ld+st` (incl. `X9` + `q4p`) | Scalar-Branch Budget (`2 ops/bit`) | Sum Worst Case | **Charged Lump in `_h4`** | Margin |
|---|---:|---:|---:|---:|---:|---:|
| `W3_dp`, `hi = 0` | `2,188..2,376` | `307..403` (mean `354.1`) | `316` (`158 x 2`) | `719` | **`720`** | `+1` |
| `W3_dp`, `hi = 1` | `2,736..2,915` | `532..652` (mean `590.8`) | `382` (`316 + 66` re-branch) | `1,034` | **`1,040`** | `+6` |
| `W3_dp_wipair`, `hi = 0` | `4,261..4,576` | `696..876` (mean `793.6`) | `632` (`2 x 316`) | `1,508` | **`1,516`** | `+8` |
| `W3_dp_wipair`, `hi = 1` | `5,292..5,656` | `1,123..1,376` (mean `1,257.8`) | `764` (`2 x (316 + 66)`) | `2,140` | **`2,144`** | `+4` |

**RAM fit inside existing `c16_bs_scratch` (`6,144 B`):** Simultaneous peak storage of `Pe5` (`32 x 32 B = 1,024 B`) + `q4p` (`32 x 32 B = 1,024 B`) + `Wa0, Wa1, Wb0, Wb1` (`104 x 32 B = 3,328 B`) = `5,376 B <= 6,144 B` (`768 B` headroom, zero layout change).

### 60.4 `H12-register-residency` Full Disclosure (Inherited + New `v4` Premises)
All architectural register-residency / cached-mask / omitted-reload premises across the 64-register `WordRAM256` `reg_file` (`2,048 B`, Sec. 4.2a) are declared explicitly as a conditional architectural allowance in `claim.json` `heuristics[11]` (`H12-register-residency`), because Python counts ops and does not run a full register allocator across all paths:
- **Six inherited `120e0d8b` premises:** (1) Sec. 38 (`_FV.T`, `proof:1243`, `<= 12` words, `+0.30`); (2) Sec. 40 (`s13` historical `13 ef` masks, `proof:1348`, superseded by Sec. 50; only `3` record-word entries remain at `k=13`, `+0.59`); (3) Sec. 42 (`gq` pending-bit words, `proof:1415`, `+0.44`); (4) Sec. 46 (`len(pb)&255 + sbc`, `proof:1552`, `+0.14`); (5) Sec. 48 (`5` scalar planes across `W3`, `proof:1627`, `2 ops/bit`, `+1.13`); (6) Sec. 50 (scalar `ef` + `Q4` words, `proof:1702`, `2 ops/use`, `+3.34`).
- **New `v4` premises audited statically:** (7) `sv` (`k = 17..29`): **`0` vector registers** (`_V1`, `VM_E6`, `_V2` have **zero** bits `>= 17`! Only 13 scalar bits of `ef`, held inside the single scalar reg `ef` and charged `26` ops once per `v` reaching `bo`); (8) `s4c` (`sp_c4`): **`3` vector registers** per active `wi` (bits `17, 18, 19` of `pc[4]`, charged via `X6`, dead after `k = 19`); (9) `k17_cache`/`wk`: per-`bo` intermediate state tuples held in `huang_dfs_stack` (`4,096 B`) across `k = 17..20`; (10) `gq` `all0/all1` plane hoisting, `Z1_flat_skip0`, `PRE16` (17 immediates / `544 B`), `Z2_hier`, and `_sp` (`sw7_simd` / `sw7_simd_pair`): local loop state only (`<< 64` regs); (11) `W3_dp`/`W3_dp_wipair` lumps (`720/1040/1516/2144`) per Sec. 60.3 above.

### 60.5 Exact 80-Digit `Decimal` Cost Ledger & Unified Sensitivity Table (`T_online = 55.12628`, `T_pre = 50.48`, `T_total = 55.18278`)
Base: `hot_np = 28.44` (`+ 0.00` spill + `10.63361482` `RF1` + `10.680855` `cs_cube` + `0.95613858` `Step-18` + `0.015` verify + `0.375` ring) = **`51.10060840 ops/sol`**, `N_sol_req = 2.098504e18`, `p_sol = 2^-61.873243`, **`time_log2 = 55.18278`** (`-0.24989` bits vs `120e0d8b` `55.43267`).

| Scenario | `+Δ ops/sol` | `ops/sol` | `time_log2` (`ceil 5dp`) | `Δ` vs base | `Δ` vs `120e0d8b` |
|---|---:|---:|---:|---:|---:|
| **Base `v4 opt_A` (`hot_np = 28.44`)** | `+0.0000` | **`51.10060840`** | **`55.18278`** | `+0.00000` | **`-0.24989`** |
| Sec. 38 (`_FV.T`) | `+0.3000` | `51.40060840` | `55.19090` | `+0.00812` | `-0.24177` |
| Sec. 40 (`s13`, superseded) | `+0.5900` | `51.69060840` | `55.19871` | `+0.01593` | `-0.23396` |
| Sec. 42 (`gq` pending-bit) | `+0.4400` | `51.54060840` | `55.19468` | `+0.01190` | `-0.23799` |
| Sec. 46 (`len(pb)+sbc`) | `+0.1400` | `51.24060840` | `55.18658` | `+0.00380` | `-0.24609` |
| Sec. 48 (`5` scalar planes `W3`) | `+1.1300` | `52.23060840` | `55.21314` | `+0.03036` | `-0.21953` |
| Sec. 50 (scalar `ef` + `Q4`) | `+3.3400` | `54.44060840` | `55.27072` | `+0.08794` | `-0.16195` |
| **`H12`: `5` live cited (`38+42+46+48+50`)** | **`+5.3500`** | **`56.45060840`** | **`55.32117`** | `+0.13839` | **`-0.11150`** |
| **`H12`: ALL `6` cited (incl. Sec. 40)** | **`+5.9400`** | **`57.04060840`** | **`55.33565`** | `+0.15287` | **`-0.09702`** |
| `H12`: Full `D40J` pre-residency (`+7.09`) | `+7.0900` | `58.19060840` | `55.36346` | `+0.18068` | `-0.06921` |
| `H12`: Upper envelope (`+7.42`) | `+7.4200` | `58.52060840` | `55.37134` | `+0.18856` | `-0.06133` |
| `W3_dp`/`wipair` spill row `+0.75` / `+1.50` | `+0.75` / `+1.50` | `51.85` / `52.60` | `55.20300` / `55.22294` | `+0.020` / `+0.040` | `-0.22967` / `-0.20973` |
| No `RF1` mix (`42`) / No `Step-18` mix (`187`) | `+0.1704` / `+0.2405` | `51.27` / `51.34` | `55.18740` / `55.18929` | `+0.005` / `+0.007` | `-0.24527` / `-0.24338` |
| All 3 (`no RF1 + no Step-18 + spill 0.75`) | `+1.1609` | `52.26151200` | `55.21396` | `+0.03118` | `-0.21871` |
| **`H12` all 6 + no `RF1` + no `Step-18` + `spill 0.75`** | **`+7.1009`** | **`58.20151200`** | **`55.36372`** | `+0.18094` | **`-0.06895`** |
| `H5 f = 10` (`mu = 0.50660`) | `0` | `51.10060840` | `55.20981` | `+0.02703` | `-0.22286` |
| No work truncation at cap (`+4.42`) | `+4.4200` | `55.52060840` | `55.29805` | `+0.11527` | `-0.13462` |
| `2x hot_np` (`+28.44`) | `+28.4400` | `79.54060840` | `55.80119` | `+0.61841` | `+0.36852` |
| `SUM_Q18 = 1,488` / `q_tail -0.5b` / `-1.0b` | `0` | `51.10060840` | `55.86727` / `55.66646` / `56.15481` | `+0.68` / `+0.48` / `+0.97` | `+0.43` / `+0.23` / `+0.72` |
| `pre = 58.17` | `0` | `51.10060840` | `58.33514` | `+3.15236` | `+2.90247` |

*(Conditional declared-allowance framing (`H8`): `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, the retained `RF1`/`Step-18` mix rates, and `hot_np = 28.44` are conditional declared allowances with stated nominal margins — **not** calibrated population confidence bounds, proofs of population values, or claims of absence of participant selection bias. `holdout_nonce = null`; organizer-executed runs return null pairs by design and verify algebraic/consistency identities only.)*

### 60.6 Verification Summary & Determinism
- `experiments/v4_rf1_r38.py` (`65509 B <= 65,536 B`, sha256 `663f7506a28200c83d8897ca0b2de7bccedb0bd7ad9ccc93bbc4df27e3a51c68`): differs from measured `v4_rf1_r38_frozen.py` (`sha256 9120b346725f38e6f9d2e3e12842639da12af89c496ccfdc038845fabdd100b0`) solely in the 3 ledger/gate literals (`29.00 -> 28.44`, `51.40 -> 50.60`, `<29.00 -> <28.44`).
- `PYTHONHASHSEED=0` & `1` `--self-test` byte-identical (`sha256 0491de1f8137b10a57faa0b0008f423d6d71dc45abf602d17272d1ef5fcc7600`): `all_checks_ok = 1`, `hot_static_ops_per_sol = 23.916` (`< 28.44`, `0` mism), `bs_block0_mism = 0` (`1.4542`), `rf1_mism = 0` (`6/0/48`), `cs_cube_mism = 0` (`238/373`), `step18_abort_mism = 0` (`161`), `core_derivation_ok = 1`, `e2e_online_loop_ok = 1`, `regions_count = 17`, `regions_disjoint_ram_ok = 1`, `peak_ram_bytes = 1,045,504`.
- Prior `H252` pure-kernel Lean 4 theorems (context only; zero external dependency): `20/20` pure-kernel theorems cover `w3_dp_e5_hi0_c16_delta`, `w3_dp_hi1_rot_masks`, `w3_wipair_low17_invariant`, `wipair_c4c_bit17_diff`, `k4_wi_exact_diff_bits_17_19`, `pair_intersect_exact_partition`, and `pre16_range_mask_exact` (0 imports, 0 `sorry`/`native_decide`).

---

## Appendix S: Fresh Precommitted `96,000`-Block Held-Out `hot_np` Measurement (`v4_rf1_r38_frozen.py`, Participant-Run, `holdout_nonce = null`)

Seed rule fixed before execution: `seed_i = BE64(SHA256(frozen_bytes || BE64(i)))` for `i = 0..1,999` (`48` fresh `38`-round blocks/call, unmodified `_h4` with live in-function cap test `4/flush + 1/blk` and live `(0,3)` `WordRAM256` equality guard; `200` evenly spaced full scalar-reference `X8` parity checks at `bi == 0, i % 10 == 0`). Zero calls dropped; zero post-hoc revision or stopping rule.

```json
{
  "R_excl_b0": 26.48092,
  "b0_eff": 1.454174,
  "b0_nom": 1.454174,
  "bins_20": [
    27.69,
    28.52,
    27.93,
    28.59,
    27.48,
    27.13,
    28.71,
    27.39,
    27.89,
    27.94,
    28.06,
    28.1,
    27.38,
    28.45,
    27.96,
    27.76,
    28.61,
    28.02,
    28.02,
    27.37
  ],
  "c4_diff": 0,
  "cap_blks": 1345,
  "cap_pct": 1.401,
  "capped_sols": 20130733,
  "charge_eff": 28.44,
  "charge_nom": 28.44,
  "frozen_bytes": 65509,
  "frozen_sha256": "9120b346725f38e6f9d2e3e12842639da12af89c496ccfdc038845fabdd100b0",
  "halves": [
    {
      "R_excl_b0": 26.450537,
      "c4_diff": 0,
      "cap_blks": 667,
      "i_end_excl": 1000,
      "i_start": 0,
      "mism": 0,
      "sols_per_blk": 210.2829
    },
    {
      "R_excl_b0": 26.511473,
      "c4_diff": 0,
      "cap_blks": 678,
      "i_end_excl": 2000,
      "i_start": 1000,
      "mism": 0,
      "sols_per_blk": 209.1074
    }
  ],
  "mean_eff": 27.935094,
  "mism": 0,
  "n_calls": 2000,
  "parity_checked_blocks": 200,
  "se_R": 0.11544,
  "seed_rule": "BE64(SHA256(frozen_bytes || BE64(i))), i=0..1999",
  "sols_per_blk": 209.6951,
  "total_blocks": 96000,
  "ucb999_eff": 28.291831,
  "ucb999_nom": 28.291831,
  "uncapped_sols": 20401304
}
```

---

## 61. `v5` Exact 32-Bit Strict-Register Bit-Sliced `cs_cube_bs` (`cs_cube` `10.680855 -> 7.7389683125`, `ops/sol` `51.10060840 -> 48.005798143281`, `time_log2` `55.18278 -> 55.09483`, `-0.08795` Bits vs `f26e6d28`)

### 61.1 Scope, Zero Hot-Path Risk, The Batch Bound Of Section 63 As Heuristic H13, and Exact Attribution
**Section 62 of this filing replaces four rounded ledger terms of `ad45a2a7` by their exact values (RF1 mix, per-hit batch cost, partial-flush bound, Step-18 mean) and Section 63 states the interleaved `G + P2` step of `c232c8a3`, which bounds the batch by `54,000` ops; every number of Section 61 below is the value of this filing, and the `63,069`-op counts of Sections 61.2 and 61.3 are those of the sequential step from which Section 63 starts.** This filing is a credited derivative of `f26e6d28-5d92-4ce7-93e6-69d4340115ab` (`0xplemonade`, `v4 opt_A`, `time_log2 = 55.18278`, `51.10060840` ops/sol, `1,045,504 B` RAM) and retains **every** hot-path kernel, RAM region, differential parameter, table audit, and non-`cs_cube` ledger row **100% unchanged**:
- The entire `v4 opt_A` hot-path implementation (`class _C:` through `def _vh():`, `23,630 B`) is retained **byte-for-byte identically** inside `experiments/v5_rf1_r38.py` (`65476 B <= 65,536 B`, sha256 `4d0e11c7abbe85bd35d2290636726b443cae93880e7a042b292ab13073c8a975`), so `hot_np = 28.30` (Section 62 item 7; Appendix S, `96,000` fresh 38R blocks, `20,130,733` capped sols, `0/200` mism, `0` `c4_diff`) and `hot_static_ops_per_sol = 23.916` carry over verbatim with zero re-tuning.
- All 17 RAM regions (`peak_ram_bytes = 1,045,504 B`, `memory_log2_bytes = 19.9958`, `0 B` slack), `G = 14,336` cubes, `N_cl = 239,616`, `SUM_Q18 = 2,427.4970`, `q_19 = 0.015594`, `q_tail_real = 2.68622e-11`, `H5 f = 2.0` (`mu_req = 0.4966812`, Section 62 item 6), `RF1-256K = 10.63255000`, `Step-18 = 0.956079830781` (`149.410819` ops/hit), `ring = 0.375`, and `C(38) = 2728` are unchanged, `verify = 0.0032` (Section 62 item 9) (`T_pre` is charged at `2^50.4697166`, Section 62 item 5).
- **Only one kernel changes:** the cold-hit `A15Cube14` corner evaluation (`_vc`), which replaces `120e0d8b`/`f26e6d28`'s 7-lane SWAR `cs_cube_exact` (`373.0` ops/cold_hit -> `0.028635 x 373.0 = 10.680855` ops/sol) with a **100% exact 32-bit, `<= 48/64`-register, RAM-backed 256-wide bit-sliced `cs_cube_bs`** kernel plus exact scalar Step-18 state handoff (`7.7389683125` ops/sol total -> saves **`-2.9418866875` ops/sol at the batch bound `54,000` of heuristic H13 (Section 63)**, with **zero** false survivors, **zero** `H12` register-residency additions, and **zero** extra RAM).

### 61.2 Exact 32-Bit Bit-Sliced `cs_cube_bs` Architecture and `<= 44/64`-Register Audit (`<= 48/64` In The Interleaved Step Of Section 63)
For every RF1-256K cold hit during a 256-block `blk0` batch (whose 256 chaining values `Q[0..7]` already reside in `[967680..975872)` = `8,192 B` at the start of `blk0_bs_scratch`), the online loop pushes a compact 128-bit cold-hit record `(gid:14, pc_idx:7, q_idx:8, c16:32, e5:32)` (`93 <= 128` bits; `hdr = (pc_idx << 14) | (q_idx << 21)` is loop-invariant per `(u, wi)` and block) into a 256-entry (`128`-word = `4,096 B`) queue at `[975872..979968)` (two entries per 256-bit word). Whenever the queue reaches `256` entries (and once at the end of the 256-block `blk0` batch for any partial remainder), `cs_cube_bs` flushes all 256 cold hits in parallel across all 16 cube corners `m in 0..15` (`_CB = (10, 11, 20, 31)`) with **zero** register-residency assumptions:

1. **Zero Extra RAM — Exact Time-Disjoint 19-Slot Allocation Inside `[975872..998336)` (`64 B` Headroom):**
   During `cs_cube_bs` flush (strictly time-disjoint from Block-0 `_vb`, which writes `[975872..992256)` only before the batch, and from `_h4`/`W3_dp`, which uses `c16_bs_scratch` `[992256..998400)` only during Huang/C_16 generation):
   - `[967680..975872)` (`8,192 B`): live `256` chaining values `Q[0..7]` (untouched during flush).
   - `[975872..979968)` (`4,096 B`): `256`-entry cold-hit queue `QB` (128 words, 2 entries/word).
   - `[979968..998336)` (`18,368 B <= 18,432 B` remaining across `blk0_bs_scratch[12288..24576)` + `c16_bs_scratch[0..6144)`, **`64 B` headroom**, `32`-byte aligned): 19 explicit RAM slots (`574` words total):
     `BA(32), C5(22: bits 10..31), E4(30: bits 2..31), X4(32), KP(32), NB(32), SB(32), VM(16: corners 0..15), E5(32), D5(30: bits 2..31), E6(32), EB(32), Q6(32), QB_(32), AS(32), GB(30: bits 2..31), PB_(30: bits 2..31), G0(32), G1(32)`.
     (Notice `E4`, `D5`, `GB`, `PB_` omit bits `0..1` because `DE16_DOM = 0xFFDFFE24`, `+4`, `^512`, `^135168`, and `+A_DIFF` all vanish on bits `0..1`, so `ch` and `maj` differences are identically zero on bits `0..1`; `C5[0..9]` is stored temporarily in `QB_[0..9]` until `E5[0..9]` is computed, then `QB_` is freed for the corner tree. All 8 KiB of the deleted 7-lane SWAR `cs_cube` LUT `[1017024..1025216)` inside `code_binary` is also no longer needed.)
2. **`<= 44/64` Live 256-Bit Registers In Every Step Except The Interleaved `G + P2` Streaming (`<= 48/64`, Section 63) (Zero `H12` Contribution):**
   - **Queue push & 2-row gather (`<= 16` live regs):** Iterates `r2 = 0, 2, ..., 30` with only 8 accumulator registers `W[0..7]`, reading each 256-bit `QB` word once (`128` loads), fetching `cube_a14_a15[gid]` and `cube_vmask[gid]` via checked `Ld`, and storing into `E5, BA, KP, E6` (`128` stores).
   - **Four `X9` 256-bit transposes (`<= 38` live regs):** Transposes `Z4` (`E5`), `base` (`BA`), `c16` (`KP`), and `vmask` (`E6 -> VM`, `nz = 16`) sequentially, loading 32 words at a time and storing immediately back to RAM.
   - **One-time setup (`<= 42` live regs):** Sequentially loads `Zr` (32 regs) to compute `E4, X4, Y4_all, T, C5, NM, GB, PB_, G0, G1` (retaining only the 4-bit dicts `Z4[b]` and `Y4[b]` for `b in {10,11,20,31}` = 8 regs), frees `Zr`, loads `Tr` (32 regs) to compute `KP = C6 + s1(T) + c16`, frees `Tr`, loads `Br_` (32 regs) to compute `SB = S0(base)`, `NB`, and `E5[0..9], D5[2..9]`, and frees `Br_`.
   - **Shared Gray/prefix corner tree (`8` outer `m0 = (b10, b11, b20)` iterations x `2` `b31` leaves, `<= 44` live regs, `<= 48` in the interleaved streaming of Section 63):**
     - Updates `E5` and `D5` incrementally at bit `10`, `11`, and `20`.
     - Computes `E6` (`b31 = 0`) and `EB` (`b31 = 1`) together while `Er` (32 regs) is resident, sharing bits `0..5` and carry state at bit `5` (since flipping `e5[31]` affects `S1(e5)` only at bits `{6, 20, 25}` and `ch` only at bit `31`).
     - Computes `Q6` (`b31 = 0`) and `QB_` (`b31 = 1`) together, sharing bits `0..5` and carry state at bit `5` (since flipping `Z5[31]` affects `S0(Z5)` only at bits `{9, 18, 29}` and `maj` only at bit `31`).
     - For each leaf `b31 in {0, 1}`: loads `E6r` (32 regs) to compute `g1 = S1(e6) + ch(e6, v5, e4)` into `sE`, adds `DE16_DOM` in-place to get `ep6`, computes `p1 = d3 + S1(ep6) + ch(ep6, v5^512, e4^135168)` into `AS`, frees `E6r`; loads `Q6r` (32 regs) to compute `g2 = g1 + S0(a6) + maj(a6, Z5, Z4)` into `sQ`, adds `4` in-place to get `u6`, streams `p2 = p1 + S0(u6) + maj(u6, Z5+A_DIFF, Z4)` accumulating `bad |= p2[i] ^ g2[i]` across all **32 bits** (exact `p2 == g2` mod `2^32`, **zero false survivors** under any input distribution!), masks `hv = (~bad) & VM[m]`, and branches `Br(hv)` (taken only on genuine `dA_17 == 0` hits, `0.006399` per solution!). The streaming order of `g2` and `p2` and the exit of this step are those of Section 63 (interleaved, at most `48/64` live registers).
   - **Exact `WordRAM256` count verified in Trial 0 (`_vc`):**
     - `0`-hit 256-entry batch (including literal queue push, 2-row gather, checked `cube_a14_a15`/`cube_vmask` loads, 4 `X9` transposes, setup, and all 16 exact 32-bit corners): with the interleaved step of Section 63: **`49,746` ops** (`<= 54,000` gate; the sequential step of this section costs `63,069` ops; `54,000 / 256 = 210.9375` ops/cold_hit -> charged **`210.9375`** ops/cold_hit).
     - `58`-hit adversarial batch (Goldzweig + Cube #1 + 57 valid `Q0` corners; `52,200` ops, `<= 54,000`): **`0/256` mismatches** against exact scalar reference `_sc`, `>= 58` corners found.

### 61.3 Unconditional Partial-Batch Tail Bound and Exact Scalar Step-18 Handoff
To avoid any uniformity assumption on `N_cold mod 256` (zero new heuristics):
1. **Batch-processing term:** `0.028635 cold_hits/sol x 210.9375 ops/cold_hit = 6.0401953125 ops/sol`.
2. **Unconditional `ceil` partial-batch tail bound:** For any `256`-block `blk0` batch with `N_cold >= 0` cold hits, the number of `cs_cube_bs` flushes is `ceil(N_cold / 256) <= N_cold / 256 + 1`. The single extra flush per `256`-block batch costs at most `54,000 / (256 x 209.33 x 0.9999985) = 1.0076807739 <= 1.007681 ops/sol` (the quotient rounded up at `6` digits) unconditionally (charging a full 256-hit flush for every batch's remainder, regardless of `N_cold mod 256`!).
3. **Exact scalar Step-18 state handoff + `_zh` extraction on true `dA_17 == 0` hits (`0.006399` hits/sol):** Whenever `Br(hv)` fires on a true `dA_17 == 0` hit (zero false survivors), `_zh(V, hv)` extracts the hit lanes by a halving descent (per visited non-zero node one mask, one shift and two branch tests, `4` ops; `8` levels) in exactly `32` ops for one hit and at most `32 k` ops for `k` hits (at most `8 k` non-zero nodes; Trial 0 executes it on all `256` single-bit masks and adds the maximum, `32`, to the `76` of the scalar handoff in `cs_cube_handoff_ops = 108`), then the scalar handoff reloads the queue entry `(gid, pc_idx, q_idx, c16, e5)` from `QB` (`975872`), reloads `(Z4, base)` from `cube_a14_a15[gid]`, and computes `(Z5, aB, v5, v6, a6)` for Step-18 in **`76` counted `WordRAM256` ops** (verified in Trial 0 together with the extraction: `cs_cube_handoff_ops = 108 <= 108`). Total per true `dA_17 == 0` hit = `76 + 32 = 108.0` ops -> `0.006399 x 108.0 = 0.691092 ops/sol`.
4. **Total `cs_cube_bs` stage cost:** `6.0401953125 + 1.007681 + 0.691092 =` **`7.7389683125 ops/sol`** (vs `f26e6d28`'s `10.680855` ops/sol -> saves **`-2.9418866875 ops/sol` at the batch bound `54,000` of heuristic H13 (Section 63)**).

### 61.4 Updated Exact 80-Digit `Decimal` Cost Ledger & Unified Sensitivity Table (`T_online = 55.03515`, `T_pre = 50.4697166`, `T_total = 55.09483`)
Base: `hot_np = 28.30` (`+ 0.00` spill + `10.63255000` `RF1` + `7.7389683125` `cs_cube_bs` + `0.956079830781` `Step-18` + `0.0032` verify + `0.375` ring) = **`48.005798143281 ops/sol`**, `N_sol_req = 2.097876e18`, `p_sol = 2^-61.873243`, **`T_online = 2^55.03515`**, `T_pre = 2^50.4697166`, `T_total = 2^55.09482927` -> **`time_log2 = 55.09483`** (**`-0.08795` bits vs `f26e6d28` `55.18278`**, **`-0.33784` bits vs `120e0d8b` `55.43267`**, `-0.04449` bits vs `ad45a2a7` `55.13932`).

| Scenario | `+Δ ops/sol` | `ops/sol` | `time_log2` (`ceil 5dp`) | `Δ` vs base | `Δ` vs `f26e6d28` | `Δ` vs `120e0d8b` |
|---|---:|---:|---:|---:|---:|---:|
| **Base `v5` (`v4 opt_A` + `cs_cube_bs`)** | `+0.0000` | **`48.005798143281`** | **`55.09483`** | `+0.00000` | **`-0.08795`** | **`-0.33784`** |
| Sec. 38 (`_FV.T`) | `+0.3000` | `48.305798143281` | `55.10346` | `+0.00863` | `-0.07932` | `-0.32921` |
| Sec. 40 (`s13`, superseded) | `+0.5900` | `48.595798143281` | `55.11175` | `+0.01692` | `-0.07103` | `-0.32092` |
| Sec. 42 (`gq` pending-bit) | `+0.4400` | `48.445798143281` | `55.10747` | `+0.01264` | `-0.07531` | `-0.32520` |
| Sec. 46 (`len(pb)+sbc`) | `+0.1400` | `48.145798143281` | `55.09887` | `+0.00404` | `-0.08391` | `-0.33380` |
| Sec. 48 (`5` scalar planes `W3`) | `+1.1300` | `49.135798143281` | `55.12705` | `+0.03222` | `-0.05573` | `-0.30562` |
| Sec. 50 (scalar `ef` + `Q4`) | `+3.3400` | `51.345798143281` | `55.18806` | `+0.09323` | `+0.00528` | `-0.24461` |
| **`H12`: `5` live cited (`38+42+46+48+50`)** | **`+5.3500`** | **`53.355798143281`** | **`55.24140`** | `+0.14657` | `+0.05862` | **`-0.19127`** |
| **`H12`: ALL `6` cited (incl. Sec. 40)** | **`+5.9400`** | **`53.945798143281`** | **`55.25668`** | `+0.16185` | `+0.07390` | **`-0.17599`** |
| `H12`: Full `D40J` pre-residency (`+7.09`) | `+7.0900` | `55.095798143281` | `55.28602` | `+0.19119` | `+0.10324` | `-0.14665` |
| `H12`: Upper envelope (`+7.42`) | `+7.4200` | `55.425798143281` | `55.29434` | `+0.19951` | `+0.11156` | `-0.13833` |
| `W3_dp`/`wipair` spill row `+0.75` / `+1.50` | `+0.75` / `+1.50` | `48.76` / `49.51` | `55.11630` / `55.13745` | `+0.021` / `+0.043` | `-0.06648` / `-0.04533` | `-0.31637` / `-0.29522` |
| No `RF1` mix (`42`) / No `Step-18` mix (`187`) | `+0.1715` / `+0.2405` | `48.18` / `48.25` | `55.09977` / `55.10175` | `+0.005` / `+0.007` | `-0.08301` / `-0.08103` | `-0.33290` / `-0.33092` |
| All 3 (`no RF1 + no Step-18 + spill 0.75`) | `+1.1620` | `49.167825312500` | `55.12796` | `+0.03313` | `-0.05482` | `-0.30471` |
| **`H12` all 6 + no `RF1` + no `Step-18` + `spill 0.75`** | **`+7.1020`** | **`55.107825312500`** | **`55.28633`** | `+0.19150` | `+0.10355` | **`-0.14634`** |
| `H5 f = 10` (`mu = 0.50645`) | `0` | `48.005798143281` | `55.12181` | `+0.02698` | `-0.06097` | `-0.31086` |
| No work truncation at cap (`+4.42`) | `+4.4200` | `52.425798143281` | `55.21697` | `+0.12214` | `+0.03419` | `-0.21570` |
| `2x hot_np` (`+28.30`) | `+28.3000` | `76.305798143281` | `55.74157` | `+0.64674` | `+0.55879` | `+0.30890` |
| `SUM_Q18 = 1,488` / `q_tail -0.5b` / `-1.0b` | `0` | `48.005798143281` | `55.77812` / `55.57761` / `56.06530` | `+0.68` / `+0.48` / `+0.97` | `+0.60` / `+0.39` / `+0.88` | `+0.35` / `+0.14` / `+0.63` |
| `pre = 58.17` | `0` | `48.005798143281` | `58.32555` | `+3.23072` | `+3.14277` | `+2.89288` |

### 61.5 Verification Summary & Determinism (`experiments/v5_rf1_r38.py`)
- `experiments/v5_rf1_r38.py` (`65,429 B <= 65,536 B`, sha256 `cba37c21740854e3972a845957de8654c08e2927e574b7a3f5d5dc60521bf4b0`): keeps `class _C:` through `def _vh():` (`23,630 B`) **100% byte-identical** to `f26e6d28`'s `v4_rf1_r38.py`, replacing `_vc` with the interleaved `cs_cube_bs` of Section 63 (`_cr`, `_vc`; at most `48/64` live registers in its streaming step) and updating `_cl`, `rv`, and experiment IDs (`gz38-v5-rf1-*`). Outside that region the source adds `_zh` (the halving extraction) and `_vz` (its Trial 0 check), writes `30` `x.append(y)` statements as `x+=[y]`, compacts whitespace and uses shorter internal names (`10` renamed); its constants are those of Section 62 items 5 and 7 to 10.
- Verified across `PYTHONHASHSEED=0` and `1` (`--self-test` 100% byte-identical, sha256 `c7d97948b7b01af0782f358abad3749b997ab46e3838e6f7d4f1945313c23a5a`, plus all 3 organizer JSON stdin dispatches across `256` trials returning null pairs by design): `all_checks_ok = 1`, `table5_witness_ok = 1`, `std25_and_std24_ok = 1`, `bs_block0_mism = 0` (`1.4542`), `hot_static_mism = 0` (`23.916 < 28.30`), `rf1_mism = 0` (`6/46/48`), `cs_cube_mism = 0` (`cs_cube_bs_256_ops = 49,746 <= 54,000`, `cs_cube_handoff_ops = 108 <= 108`), `step18_abort_mism = 0` (`161`), `primary_time_log2 = 55.09483`, `peak_ram_bytes = 1,045,504`, `ram_slack_bytes = 0`, `core_derivation_ok = 1`, `e2e_online_loop_ok = 1`, `regions_count = 17`, `regions_disjoint_ram_ok = 1`.

## 62. Composition Of The Interleaved `cs_cube_bs` Step Of `c232c8a3` With Exact Ledger Terms, The Work And Yield Slack At A Stated Concentration Target Of `10^-50`, The `hot_np` Charge, The Handoff Lane Extraction And The Verify Charge (Five Rounded Terms Replaced By Their Exact Values, Four Declared Premises Restated, One Extraction Routine Replaced, One Batch Bound Replaced; `ops/sol` `49.52368140 -> 48.005798143281`, `T_pre` `2^50.48 -> 2^50.4697166`, `work_slack` `1.0004 -> 1.0000038`, `mu_req` `0.49683 -> 0.4966812`, `time_log2` `55.13932 -> 55.09483`)

This filing is a credited derivative of `c232c8a3-3ba5-4f8e-8b8e-af8de901314d` (carni-ships, `time_log2 = 55.10436`), whose interleaved `G + P2` step of `cs_cube_bs` is stated in Section 63, and it applies to that filing the terms of our filing `8c9086d1-6e4b-4e49-8e3a-20c50028e059` (D10, `time_log2 = 55.12857`) that it does not carry. The filing `c232c8a3` is a credited derivative of our filing `e2d318e0` (D6), which is itself in the lineage of our filings `5a364b09` (D9), `536073ff` (D8b), `1f3a1e53` (D7), `52751ae4` (D5), `fc10f29c` (D4), `d9c3c6ae` (D3), `c2c1ded1` (D2) and `3add6727` (D1), of `ad45a2a7-3284-47b0-8e68-e7fbdb04a29a` (yudduy), of `f26e6d28-5d92-4ce7-93e6-69d4340115ab` (`0xplemonade`) and of `120e0d8b-bfc0-4093-9384-e8814276f027` (CyberAxe / `@Jbenisek`). Items 1 to 5 replace five upward-rounded numbers of the ledger of Section 61.4 by the values the same declared premises give exactly. Item 6 restates two declared premises of Section 6, the work slack and the yield slack of the two finite-horizon events, at one stated concentration target, and the three numbers that carry them (`T_online` through `work_slack`, `mu_req` and the partial-flush ceiling through `1 - s`). Item 7 states the `hot_np` charge, item 8 the lane extraction of the handoff, item 9 the verify charge and item 10 the batch bound of the interleaved step. No RAM region, rate or differential parameter changes and none is added (`p_bit = 0.114382`, `p_cold = 0.028635`, the Maj_18 share bound `0.125833`, `C(38) = 2728`, `SUM_Q18 = 2,427.4970`). The program (`experiments/v5_rf1_r38.py`, `65,476 B <= 65,536 B`, sha256 `4d0e11c7abbe85bd35d2290636726b443cae93880e7a042b292ab13073c8a975`) is the program of `c232c8a3` with these differences: the ledger function `_cl` carries the terms of items 5, 7, 8 and 9 (`hot_np` `28.44 -> 28.30`, the handoff lane extraction `136 -> 108`, verify `0.015 -> 0.0032`, the flush ceiling `1.007668 -> 1.007681`, `_PD` `"50.47" -> "50.4697166"`), the routines `_zh` and `_vz` of item 8 are inserted after the hot-path region and `_zh` replaces the lane scan at the `cs_cube_bs` hit path, Trial 0 adds the check `_vz() == 32` and counts `32` in `cs_cube_handoff_ops`, and the text outside the hot-path region is compacted (whitespace and `10` local identifiers renamed) to stay within `65,536 B`; every output of the program on the requests of Trials 0, 1 and 6 and on the `3 x 256` trials of the three organizer experiments is identical before and after the compaction. The class `_C` .. `def _vh()` region (`23,630 B`) is byte-identical to the one of our filing D10 and the kernel `_vc` is the one of `c232c8a3`.

1. **`RF1-256K`.** A hit-ok is exactly a hit that leads to a cold call (Section 55), so the cost per solution is `6 + 40 p_bit + 2 p_cold = 6 + 0.114382 x 40 + 0.028635 x 2 =` **`10.63255000`** (was `6 + 0.114382 x 40.51 = 10.63361482`; saving `0.00106482`).
2. **`cs_cube_bs` batch.** The batch is bounded by `54,000` executed operations per `256` cold hits (item 10): `54,000 / 256 = 210.9375` per cold hit, `0.028635 x 210.9375 =` **`6.0401953125`** (was `0.028635 x 246.40 = 7.055664` in the ledger of `ad45a2a7`, `7.05461255859375` at the `63,069` operations of the sequential kernel).
3. **Partial-flush ceiling.** `54,000 / (256 x 209.33 x 0.9999985) = 1.0076807739`, charged **`1.007681`** (rounded up at six digits; was `1.178000`). The factor `0.9999985 = 1 - s` is the yield factor of item 6 (the flush count per solution divides by the expected yield per block). The credited filing `c232c8a3` charges `1.007668` for this quotient; the quotient is `1.0076807739`, so its upward rounding at six digits is `1.007681` (`+0.000013` ops/solution), which is the value charged here.
4. **Step-18.** `0.006399 x (118 + 43 x 0.125833 + 26) = 0.006399 x 149.410819 =` **`0.956079830781`** (was `x 149.42` from rounding `123.410819` up to `123.42`; saving `0.000058749219`).
5. **Preprocessing.** Section 3 item 1 gives `A_core = 4.217472e18 / 2728 = 2^50.45746` compressions, item 2 `A_table = 2^42.0` and item 3 `A_dev = 2^43.0`; their sum is `2^50.45746 + 2^43 + 2^42 =` **`1.559188274e15`** compressions, whose logarithm is `50.46971657`; the ledger charges `T_pre = 2^50.4697166` (the logarithm rounded up at `7` digits) and prints `preprocessing_log2 = 50.4697166`. The ledger had charged `T_pre = 2^50.48` (the sum written only as `< 2^50.48`, Section 3 item 4); `T_pre` enters `T_total` linearly.
6. **Work slack and yield slack at the stated concentration target `10^-50` (declared premises).** Section 6 states two finite-horizon events over `M_blk = N_sol_req / 209.33` independent blocks: the work overrun `Pr[W_total > (1 + w) * E[W_total]]` with exponent `2 M_blk (w x 209.33 x ops / 500,000)^2` and the yield shortfall `Pr[S_total < (1 - s) * E[S_total]]` with exponent `2 M_blk (s x 209.33 / 4,095)^2`. The success relation uses these events only through a union-bound term (`P_succ >= 1 - exp(-mu_req x 0.9952 x (1 - s)) - 2 x 10^-X`), so any `X` far below the success margin suffices and the target is a modeling choice, not a measured quantity. Our filing D5 stated `X = 1,000` (work slack `0.000017`, yield slack `0.000007`, both at six decimals); this filing states **`X = 50`**, i.e. both exponents at least `ln(10) x 50 = 115.13`, and carries the slacks and `mu_req` at seven decimals. The smallest seven-decimal slacks that reach it are `w = 0.0000038` (work exponent **`116.9`**, `10^-50.8`, `h_work_exp_log10 = 2.068`; `w = 0.0000037` gives an exponent below `115.13` at the `ops_per_sol` of this filing) and `s = 0.0000015` (yield exponent **`117.8`**, `10^-51.2`, `h_yield_exp_log10 = 2.071`; `s = 0.0000014` is below it), with `M_blk = 1.0022e16`. Then `mu_req` is the smallest seven-decimal value with `1 - exp(-mu_req x 0.9952 x 0.9999985) >= 0.39`: `-ln(0.61) / (0.9952 x 0.9999985) = 0.49668...`, rounded up at `0.0000001`: **`mu_req = 0.4966812`** (was `0.49669`), `N_sol_req = mu_req / p_sol = 2.097876e18`, `P_succ >= 1 - exp(-0.4966812 x 0.9952 x 0.9999985) = 0.390000041 >= 0.39` (margin `4.09e-08`, against a union-bound term of `2 x 10^-50`). The slacks are declared premises: the program enforces the per-block caps (`B_max = 4,095`, `W_blk_max <= 500,000`), and the Hoeffding events rest on the independence of the block epochs (heuristic H1). The sibling allowance `E = 0.0024 x 2.0` is unchanged.

7. **`hot_np` charge (declared allowance).** `hot_np` is charged **`28.30`** ops/solution: the nominal `99.9%` upper bound of the mean of the Appendix S measurement (`96,000` fresh `38`-round blocks in `2,000` calls, mean `27.935094`, `se_R = 0.11544`, `ucb999_nom = 28.291831`), rounded up at `0.01`. The kernel (`class _C:` through `def _vh():`) is unchanged and `hot_static_ops_per_sol = 23.916` plus the Block-0 term `1.4542` stay below the charge (gate `< 28.30`). The `charge_nom` field of the Appendix S record is the printed value of the frozen script of that measurement; the ledger of this filing uses the bound above. The charge remains a conditional declared allowance as in Section 60.4 (`holdout_nonce = null`, one participant-run measurement): the cost is conditional on the true mean not exceeding it.

8. **Handoff lane extraction (`_zh`).** On a true `dA_17 == 0` hit the handoff first extracts the set lanes of `hv`. The routine `_zh(V, hv)` descends over the `256` lanes by halving: at each non-zero node it forms the low half with one mask (`B`), the high half with one shift (`R`) and tests both halves with one branch each, `4` ops per visited node and `8` levels, so one hit costs exactly **`32`** ops and `k` hits at most `32 k` (at most `8 k` non-zero nodes). Trial 0 runs it on all `256` single-bit masks, checks that the returned lane is the set bit and adds the maximum, `32`, to the `76` of the scalar handoff: `cs_cube_handoff_ops = 108` (Trial 0 keeps its `16` numeric keys); the Step-18 lane lists of the `0`-hit and `58`-hit batches equal the scalar reference (`cs_cube_mism = 0`). The handoff charge per true hit is `76 + 32 = 108.0` ops, `0.006399 x 108.0 = 0.691092` ops/solution, and the `cs_cube_bs` stage costs `6.0401953125 + 1.007681 + 0.691092 =` **`7.7389683125`** ops/solution. The kernel of the hot path (`class _C:` through `def _vh():`) keeps its own `_z1`; `_zh` is used only at the `cs_cube_bs` hit path.

9. **Verify charge.** The full `38`-round padded SHA-256 check on Step-18 survivors costs `2 C(38)` compressions per survivor and the survivor rate is bounded by `5.82e-7` per solution (Section 59 row "Full `38`r Survivor Verify"): `5.82e-7 x 2 x 2728 = 0.003175392` ops/solution. The ledger charges this product rounded up at `4` digits, **`0.0032`**. The rate bound is a conditional declared allowance as in Section 59.

10. **Batch bound of the interleaved step.** The kernel `_vc` of Section 63 exits a batch early on the lanes whose `g2 == p2` test has failed at every checked bit position. Trial 0 executes it on the `0`-hit batch (`49,746` ops) and on the `58`-hit adversarial batch (`52,200` ops), asserts both `<= 54,000` and reports `cs_cube_bs_256_ops = 49,746`; the ledger charges the bound `54,000` per `256` cold hits (item 2). The bound is a declared allowance (heuristic H13), stated with its scope and limitation in Section 63: it is not a proved worst-case bound.

Ledger (exact `80`-digit `Decimal`, `_cl`): `28.30 + 0.00 + 10.63255000 + (6.0401953125 + 1.007681 + 0.691092) + 0.956079830781 + 0.0032 + 0.375 =` **`48.005798143281`** ops/sol (`-1.517896256719` vs `ad45a2a7`, `-1.18370824609375` vs D10 `49.18950638937475`), `T_online = 2^55.03514929` (including `work_slack = 1.0000038`), `T_pre = 2^50.4697166`, `T_total = 2^55.09482927`, **`time_log2 = 55.09483`** (unrounded `-0.04448666` bit vs `ad45a2a7` `2^55.13931593`, `-0.033734234` bit vs D10 `55.12857`, of which `-0.033734372` bit is the `ops_per_sol` change of items 2 and 3 and `+0.000000138` bit is the work-slack change of item 6 (`w` `0.0000037 -> 0.0000038`); `-0.08795` vs `f26e6d28` `55.18278`, `-0.33784` vs `120e0d8b` `55.43267`), `memory_log2_bytes = 19.9958`, scalar `55.09483`. Against `c232c8a3` (`ops_per_sol = 48.336757143281`, `T_pre = 2^50.47`, `time_log2 = 55.10436`; unrounded `55.10435236`) the unrounded change is `-0.009523088` bit, of which `-0.004015882` bit is the `hot_np` charge (item 7, `28.44 -> 28.30`), `-0.005155888` bit the handoff lane extraction (item 8, `0.006399 x 28 = 0.179172` ops/solution), `-0.000340207` bit the verify charge (item 9, `0.015 -> 0.0032`) and `-0.000011485` bit the preprocessing term (item 5), while the flush-ceiling quotient of item 3 adds `+0.000000375` bit. Trial 1 prints `ops_per_sol = 48.005798143281`, `preprocessing_log2 = 50.4697166`, `primary_time_log2 = 55.09483`, `h_work_exp_log10 = 2.068`, `h_yield_exp_log10 = 2.071`, `sens_point_est = 55.04184`, `sens_2x_hot_np = 55.74157`, `sens_scalar_nobitslice = 56.82534`, `sens_adverse_h3_m0p5b = 55.5776`, `sens_adverse_h3_m1p0b = 56.0653`, `sens_pre_58p17 = 58.32555`, `sens_zero_enrichment = 55.77812`. `--self-test` (`PYTHONHASHSEED=0` and `1` identical; LF output) sha256 `c7d97948b7b01af0782f358abad3749b997ab46e3838e6f7d4f1945313c23a5a`. The sensitivity table of Section 61.4 is recomputed on this base (`H5 f = 10`: `mu = 0.50645`).

Not re-run for this filing: the public-seed audit of Appendix A, the Appendix S hot-path holdout, the cap run and the `20`-batch audit of `c232c8a3` reported in Section 63. The numbers of items 1 to 10 rest on the executed counts of Trial 0, the declared rates and components above and decimal arithmetic; the rates, the batch bound and the two slacks remain participant-run conditional allowances as in Sections 55, 59, 61 and 63.

## 63. Strict-RAM Interleaved `G + P2` Bit-Plane Early-Exit In `cs_cube_bs` (Credited To `c232c8a3-3ba5-4f8e-8b8e-af8de901314d`, carni-ships; `cs_cube_bs` Batch `63,069 -> <= 54,000` Ops Per `256` Cold Hits)

**Credit.** The step of this section is the work of the filing `c232c8a3-3ba5-4f8e-8b8e-af8de901314d` (carni-ships, `time_log2 = 55.10436`, `ops_per_sol = 48.336757143281`), a credited derivative of our filing `e2d318e0` (D6, `55.13787`). Its kernel `_vc` is used here as it is in that filing; this section restates it with the numbers of this filing, and Section 62 states what this filing adds to it. Section 61.2 item 5 and the kernel inventory above describe the streaming of `g2` and `p2` over all `32` bits; the interleaved order below is the order the program of this filing executes.

1. **The base step.** In the sequential kernel (Section 61.2), `cs_cube_bs` (`63,069` ops for a `0`-hit batch) computes all `32` bits of `G` (`9,248` ops), stores `gi` to the RAM slot `sQ`, computes `Q6p = Q6r + 4`, and then computes all `32` bits of `P2` (`9,808` ops).
2. **The interleaved step.** The bit `gi[i]` flows strictly from the least to the most significant bit with no rotation, so the step keeps the original `Q6r` in the RAM slot `sQ` (`0` extra RAM bytes, `peak_ram_bytes = 1,045,504` unchanged, `memory_log2_bytes = 19.9958`), computes `Q6p` in place, interleaves `G[i]` and `P2[i]` bit by bit without storing or loading `gi`, and evaluates `hv = _uw(_as(V, _nt(V, bad), vm_))` at the bit positions `i in (7, 9, 11, 13, 16, 20, 31)`. It leaves the loop at once when `i < 31` and `Br(hv)` is false. The live register set of this step is `Q6p` (`32` registers) plus carries and temporaries (about `16`), at most `48/64`; the other steps of Section 61.2 keep their own bounds.
3. **Exactness.** The accumulator `bad` only gains bits (`bad |= p2[i] ^ g2[i]`), so a lane that has failed the test at a bit position can never return to `hv`. When `hv` is zero at a check, no lane of the batch can still satisfy `p2 == g2`, and leaving the loop returns the same lane set as the full `32`-bit pass; a lane that survives to bit `31` has been compared on all `32` bits. The step therefore returns the exact hit lanes (zero false survivors, zero false negatives); Trial 0 compares it with the scalar reference on both executed batches (`cs_cube_mism = 0`).
4. **Executed in Trial 0.** The `0`-hit batch of `256` entries costs `49,746` ops (printed as `cs_cube_bs_256_ops = 49,746`) and the `58`-hit adversarial batch (Goldzweig + Cube #1 + `57` valid `Q0` corners) costs `52,200` ops; Trial 0 (the `gz38-v5-rf1-verify` request, seed `100`) asserts **both** `<= 54,000` and `0/256` mismatches on the `58`-hit batch (`>= 58` corners found); with seed `1` the two batches cost `49,906` and `51,957` ops, also `<= 54,000`. The filing `c232c8a3` reports `20` fresh `256`-entry batches (`81,920` corners) with `0` mismatches, mean `50,265.6` and maximum `51,025` ops; that audit was not re-run for this filing.
5. **Batch bound and charges.** The ledger charges `54,000` ops per batch of `256` cold hits (heuristic H13): `0.028635 x 54,000 / 256 = 6.0401953125` ops/solution and the unconditional partial flush `54,000 / (256 x 209.33 x 0.9999985) = 1.007681` ops/solution (Section 62 items 2 and 3, `ceil(N_cold / 256) <= N_cold / 256 + 1` as in Section 61.3). With the other terms of Section 62 the ledger is `48.005798143281` ops/solution and `time_log2 = 55.09483`; `opt_A` (`class _C` .. `def _vh()`) remains byte-identical.
6. **Scope and limitation.** The bound `54,000` is a declared allowance conditional on the uniformity of heuristic H1 across `256`-entry batches: both executed batches and the reported maximum `51,025` lie below it, but no worst-case bound is proved. A batch in which a lane survives to bit `31` evaluates all `32` bits of `G` and `P2` and costs more than a batch that exits early; the charge is the declared bound, not the executed mean.
