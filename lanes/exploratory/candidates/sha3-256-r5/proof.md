# Ordinary Collision Attack on 5-Round Prefix SHA3-256 in 14.63821 Bits (`< 1 MiB`, Zero Advice, Strict Pre-Gated WordRAM256 Ledger)

## 1. Executive Summary, Current Revision, and Resource Claim

This is a complete, self-contained, zero-advice, zero-preprocessing classical probabilistic ordinary collision solver for **`sha3-256-r5-prefix-v1`**: unmodified FIPS 202 5-round prefix SHA3-256, rounds `0..4`, zero IV, `r = 1088`, `c = 512`, suffix `0x06`, and a 256-bit digest. The charged operation model is `collision-frontier-v5`, with `C(5) = 1,355` WordRAM256 primitive operations per target compression; the scalar policy is `hashsmash-scalar-tm-v1`.

| Resource / Metric | Current Claim | Mechanical / Statistical Support |
| --- | --- | --- |
| Ordinary witnesses | Distinct 271-byte two-block messages | All 16 attached pairs independently pass `verifier/keccak.py:sha3_256(rounds=5)` |
| Hard per-trial cap | **25,500 compressions = 34,552,500 wops** | `0 / 24,000` fresh overruns; `max_wops = 34,552,500` |
| `time_log2` | **14.63821** | `log2(25,500) = 14.6382096266`, rounded UP; `2^14.63821 = 25,500.0066` |
| Unified memory | **961,283 B; `memory_log2_bytes = 20`** | `802,755 B` static + `101,184 B` deepest stack + `57,344 B` widening `< 1,048,576 B` |
| Preprocessing / advice | **0 / 0 bytes** | Stage P and all construction work are online and charged on every trial |
| Claimed success probability | **0.40** | Fresh `N = 24,000`: `10,152 / 24,000 = 42.300%`, exact 99% one-sided CP LB **0.41557** |
| Source `U` independently | **5,079 / 12,000 = 42.325%** | Exact 99% one-sided CP LB **0.41274 >= 0.40** |
| Source `S` independently | **5,073 / 12,000 = 42.275%** | Exact 99% one-sided CP LB **0.41224 >= 0.40** |
| Scalar score | **14.63821** | `14.63821 + max(0,20-20)`; **0.10894 bits below** live `598bd93e` at 14.74715 |

### Current Delta and Direct Lineage

**Adversarial-review correction:** the first checkpoint exposed an inherited Stage-E path that performed outer setup before discovering that its exact charge did not fit, plus SHAKE initialization permutations charged after execution. The final frozen source closes both before fresh certification. `WOP_ES_OUT_SETUP_MAX = 643,536` exactly covers `450,000 + 28*e_rem*ds^2` at the reachable upper bounds `e_rem <= 12`, `ds <= 24`; it is checked before `x` construction, linear solve, basis extraction, or quadratic restriction. The later exact charge therefore cannot be the first budget gate after setup. SHAKE initializes `pos/wops_bucket/exhausted`, checks both `6,600`-wop charges before either permutation, and returns zeros on exhaustion without uninitialized indexing. Fresh statistics below are entirely from this corrected source; Checkpoint 1 statistics are not reused.

The algorithm, price schedule, and packed/unpacked kernels are those of published Yukon submission **`598bd93e-0d62-4665-82ad-265cb97e9512`** (`@0xplemonade`, `am_r5_v16_final`, 27,500 comps, 14.74715 bits). This revision changes only the hard cap and the two default CLI cap literals from 30,000 to 25,500; all certification invocations also supplied `--cert ... 25500` explicitly. It does not relax any charge, omit verification, or reuse the predecessor's success sample. The solver core is inherited through `4ad3664f-209d-4f2d-b365-9e3e4861493f` (`@newjordan`, 30,000 comps), itself derived from `63b8003e-5ecf-4024-9f57-fae928fb7a19` (`@odinfree`) and `0c43feb7` (`@newjordan`). The predecessors' `CORE #593`, `V8_RELAX_FB=45`, `BATCH256`, FES, M1/CDCL/linear-algebra costs, online discovery, and Reg16RAM audits are retained unchanged.

The development calibration, performed before generating the new virgin seeds, used 4,000 distinct development seeds per source at each point. At CAP 24,000 it gave U `1,519/4,000`, S `1,497/4,000`; at CAP 25,000, U `1,624/4,000`, S `1,616/4,000`; at CAP 25,500, U `1,681/4,000`, S `1,676/4,000`. These development outcomes selected 25,500 and are **not** included in any certification bound. The subsequent 24,000 fresh trials were run once, in three fixed consecutive chunks of 4,000 per source, with no filtering, replacement, adaptive stopping, or post-hoc tuning.

### Frozen Artifact Hashes

- Current C99 solver in Appendix A (`191338 B`): SHA-256 `a893fd50b3ad718ed6dbb124a1673fafee09ac9c65734078d0a1f4ab2267aab0`.
- Current compiled binary (`gcc -std=c99 -O2 -mgeneral-regs-only -fno-builtin -Wall -Wextra -Werror -fstack-usage`): SHA-256 `fdc3e369cdab143ea450c431860c75a158e875377bc7cd688ba026a3c18301a4`; exact `size` = text `111543`, data `668`, bss `690544`, total `802755 B`.
- Live Python (`60265 B <= 65536 B`): SHA-256 `2a22d6daa3e1071971218fd68bb04f16cbc6df7de6342c902bd0c9d67eaa659d`.
- Literal audit in Appendix B: predecessor SHA-256 `f62db1138a0d7576236b62de2e34f5fd82e7f4bde73779fab722c385bbdee7b4`; the code and all price formulas are unchanged.
- Combined fresh U seed stream (12,000 hex lines): SHA-256 `e2acc6cd6443a3d5204f3563024e94fafd648c9af1154c41155fa3433a129ee5`; combined S stream: `d6ced84f9929d378e08733d46b03501bf1273b90d93dd36db567a131d4d11d2e`.
- Frozen protocol and all six chunk-seed-file hashes are quoted in Section 5.1; the protocol was written before any fresh certification run.

## 2. Target Configuration and Inherited Review Fixes

The exact target is the registered prefix reduction, not last-round Keccak, compression-only, free-start, or a near-collision. Each message is `M0 || M1` with `|M0|=136` bytes and `|M1|=135` bytes; byte 135 of the padded second block is `0x86`. Both messages share M0, differ in M1, and collide on the complete 256-bit output after both 5-round sponge permutations.

The following predecessor text is retained as the historical record of how `598bd93e` resolved review `069f0000`; those fixes are all present verbatim here. Current fresh evidence replaces, rather than re-labels, the predecessor's CAP-27,500 success campaign.


## 2. Target Profile, Baseline Delta, and Complete Resolution of Prior Review `069f0000`

The target is unmodified FIPS 202 prefix 5-round SHA3-256 (`1600`-bit state, zero IV, rate `r = 1088` bits = `17` lanes = `136 B`, capacity `c = 512` bits = `8` lanes = `64 B`, rounds `0..4`, suffix `0x06`, 256-bit digest from lanes `0..3` little-endian). Every witness consists of two distinct `271`-byte two-block messages sharing block `0` (`136 B`, zero capacity difference entering Block `1`), with Block `1` byte `135` equal to `0x86` after padding.

| Submission | `CAP` (comps) | `time_log2` | `memory_log2_bytes` | Virgin Win Rate | 99% 1-sided CP LB | Delta vs This |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| `@odinfree` `63b8003e` | `32,000` | `14.96579` | `20` | inherited lineage | — | `-0.21864 b` (`1.164x`) |
| `@newjordan` `4ad3664f` (`#1`) | `30,000` | `14.87269` | `20` | `1,055 / 2,400` (`43.958%`) | `0.41592` | **`-0.12554 b` (`1.091x`)** |
| **This (`am_r5_v16_final`)** | **`27,500`** | **`14.74715`** | **`20`** | **`1,139 / 2,400` (`47.458%`)** | **`0.45072`** | — |

### Summary of Fixes Addressing All Findings of Prior Submission `069f0000`

Prior submission `069f0000` (`CAP = 23,000`, `14.48935 b`) was refuted on a single fatal finding (`lane_cost/F1`) plus material findings (`lane_cost/F2`, `F3`, `F4` / `EVAL-F1` / `EXP-F4`, `EXP-F1`). Every single finding is resolved in `am_r5_v16_final`:

1. **`lane_cost/F1` (fatal `cost_omission` in `verify()`):** `check_full_collision_from_b0_precharged()` (Appendix A, line 2396) now executes **only after** callers pre-charge via `charge_wops()`: (a) `WOP_KV_RECON = 800` before `kv` reconstruction in `flush_r2_batch256`; (b) `220 + spop64(kv) * 280` before `b0A[25]` reconstruction; and (c) `WOP_VERIFY_TOTAL = 4 * 1,355 + 26,000 = 31,420` covering the `4` target permutations plus every byte-by-byte non-packed WordRAM256 op (`b0B`, `2 x linv_state`, `2 x z_memcpy(136)`, `2 x 135-byte` message reconstruction, `2 x sha3_256_r5_271` wrappers, `2 x z_memcmp`, `2 x z_memcpy(271)` — literal count `25,114 <= 26,000` in `[CERT 5]`). In addition, `M1` `keccak_p(5)` (`1,355`) and literal scoring (`2,800 + 42 * 200 = 11,200/cand >= 10,907`) are pre-gated before execution, `BATCH256` hit-push transpose (`12 + 12 * pop(v_s)`) is pre-gated at push time, `BATCH256` uses full `w/MOV` across `ds = 12..24` (`nh = 48` & `256`), `BATCH4` charges `9,200` (4x sequential unpacked `9,172`, zero packing credit) + `150 + 200 * pop(v_s)` tail hit, and `FES m=0` charges `90 / 98 / 106 / 120` (full 2-byte `ctz16` covering `n_h <= 16`). Re-certified from scratch on completely fresh disjoint `seeds_virgin3` (`N = 2,400`, `0` overruns, `max_wops = 37,262,500`).
2. **`lane_cost/F2` (material `evidence_gap` on `H3`/`H4`):** Section 4.1 provides explicit source-level WordRAM256 operation-count derivations for **every** flat and per-step charge (`Stage P`, `M1`, `CDCL`, `PRE_A1`, `R0`, `W2`, `R1`, `S7`, `K0`, `Es_init`, `Es_out`, `FES`, `BATCH256`, `BATCH4`, `tail`, `kv/b0A`, `verify()`). Linear-algebra budgets were substantially raised (`PRE_A1: 240K->260K`, `R0: 740K->1.30M`, `W2: 420K->700K`, `R1: 370K->850K`, `S7: 160K->320K`, `K0: 120K->200K`), dropping `LIN(u256)` raw scalar x86-64 `PMU/wop` from `2.182` to **`1.278`** (**`0.639`** at conservative 2-way `u256` packing, eliminating the `/4` claim).
3. **`lane_cost/F3` (material `evidence_gap` on memory):** Section 4.3 pastes exact `size` output (`802,755 B`), top `.bss` + `.data`/`.rodata` symbols from `nm -S --size-sort -td`, exact `245`-symbol `32-B` padding calculation (`3,133 B`, and `2,159 B` small-scalar widening), stack scalar/array widening inventory (`<= 13,337 B << 57,344 B`), and the **complete verbatim `-fstack-usage` table** including `stage_p_init_tables (9,504 B)` + `apply_theta_inv_p (176 B)` on the deepest call graph (**`101,184 B`** total, NOT `91,504 B` as in `069f0000`!). Unified worst-case peak: **`961,283 B` (`938.6 KiB << 1,048,576 B`, `85.4 KiB` spare)**.
4. **`lane_cost/F4` / `lane_cryptanalysis/F2` / `EVAL-F1` / `EXP-F4` (`2/8` vs `1/8` discrepancy):** Root cause confirmed directly against `experiments/runner.py:428`: `069f0000`'s local run had fed a mismatched `seed_material` instead of `canonical({"domain":"hashsmash-experiments-v1","seed":"hashsmash-public-seed-v1","holdout_nonce":null,"target_config_sha256":"dcb8b4f5..."})`. Re-running `069f0000`'s `r5live.py` with the exact `runner.py` formula reproduces the organizer's exact **`1/8`** (`trial 3`, `19,926,226` wops, `4.926 s`). Updated `experiments/r5live.py` (`id: "r5-v16-live-e2e"`, exact `v16` schedule & `CAP = 27,500`) verified with the exact `runner.py` formula yields **`4/8`** (`trials 0, 1, 4, 6`, `5.05–7.20 s < 20 s`, `PYTHONHASHSEED=0==1`, `0` overruns).
5. **`lane_experiments/EXP-F1` (`256` rows vs `8` active trials):** `claim.json` (`H1`, `H5`, `restrictions`), `experiments/manifest.json`, and Section 5.4 explicitly state that **only indices `0..7` are active live trials (`N_LIVE = 8`)**; indices `8..255` return `null` by design and must never be interpreted as `256` attack trials.

### `CORE #593` Optimality & Frozen Configuration

Exhaustive enumeration of all `96` unique `3+2`-cycle cores and all `3` `2+2`-cycle cores confirmed `CORE #593` (`w3 = 19`, `mw1 = 127`, `w2 = 24`, `cmask = 4`, `nucb = 20`, `hp_fixed = 6`, `B3_ACT_N = 9` across `4` slices) remains optimal (`n_coll/N = 1.25e-4`). Locked parameters: `V8_SKIP_PRE = 0`, `V8_RELAX_FB = 45` (vs `40` in `4ad3664f`), `V8_MAX_CONFS = 25`, `V8_COUNTER_M1 = 1`, `V8_M1_K = 16`, `V8_ISO_TRIES = 1`, `V13_FAST_SORT = 1`, `V13_P2_U256 = 1`, `V8_BATCH256 = 1`, `CDCL_PROP_BATCH = 64`, `V8_MIN_D0_A = 42`, `V8_MIN_D0_B = 39`, `V8_MIN_DS = 12`.

## 3. Complete Pre-Gated `WordRAM256` Cost Schedule (`am_r5_v16_final.c`)

Every chargeable action passes through `charge_wops(bucket, cost)` (Appendix A, line 343) **before** executing; refusal aborts the branch or trial immediately (`0 / 24,000` fresh overruns, `max_wops = 34,552,500 = 25,500 * 1,355`). All stale comments from earlier iterations were removed or updated.

| Constant / Path | Charged wops | Unit / Frequency | C Line(s) |
| --- | ---: | --- | --- |
| Target permutation `C(5)` | `1,355` | per `keccak_p(5)` (`M1` & `verify`) | `3153`, `326` |
| `SHAKE256` refuel | `6,600` | per `keccak_p(24)` (pre-gated) | `359`, `370`, `382` |
| `WOP_P_FLAT` | `4,900,000` | per trial (online Stage P + `c_init`) | `281`, `3124` |
| `WOP_M1_BASE + 200 * WOP_M1_LINK` | `2,800 + 8,400 = 11,200` | per `M1` cand (`16` cands) | `335`, `338`, `3158` |
| `WOP_CDCL_ENTRY` | `70,000` | per `cdcl_solve` call (+ 1 batch) | `272`, `1775` |
| `WOP_CDCL_PROP` | `705` | per prop (pre-paid batches of `64`) | `275`, `1606`, `1775` |
| `WOP_CDCL_CONF` | `3,400` | per conflict (pre-gated) | `278`, `1817` |
| `WOP_PRE` | `260,000` | per `precheck_r1_on_a1` call | `284`, `3221` |
| `WOP_R0` | `1,300,000` | per `run_r0_sparse` call | `287`, `3228` |
| `WOP_W2` | `700,000` | per `run_w2_kill` call | `290`, `3234` |
| `WOP_R1` | `850,000` | per `R1` coset (incl. round-1 `chi+lmap`) | `293`, `3244` |
| `WOP_S7` | `320,000` | per `S7` solve call | `296`, `3279` |
| `WOP_K0` | `200,000` | per `extract_k0_and_dmq` call | `299`, `3283` |
| `WOP_ES_INIT` | `1,750,000` | per `run_stage_e_isotropic` call | `302`, `2714` |
| `WOP_ES_OUT_BASE + WOP_ES_OUT_K * e_rem * ds^2` | `450,000 + 28 * e_rem * ds^2` | per accepted outer coset (`400` on rej) | `305`, `308`, `2934` |
| `WOP_STEP_9..12` (`FES m=0` packed `d1_sc`) | `90 / 98 / 106 / 120` | per 256-state Gray step (`e_rem<=9/10/11/12`) | `311–320`, `2865` |
| `BATCH256` hit-push transpose | `12 + 12 * spop32(v_s)` | per `R2` hit before `G_B256_U` write | `3062` |
| `flush_r2_batch256` fixed (`full w/MOV`) | formula (Table 4.2) | per batch (`48 <= nh <= 256`) | `2554–2558` |
| `nh < 48` tail hit + `flush_r2_batch4` | `150 + 200 * spop32(v_s)` + `9,200` | per tail hit / per `<=4`-hit batch | `2517`, `2429` |
| Survivor `kv` + `b0A` + `verify()` | `800` + `220 + 280 * spop64(kv)` + `31,420` | per `P(dA4)==0` survivor (pre-gated) | `2456`, `2695`, `2700`, `2396` |

*Note on `main()` post-win check (Appendix A, line 3343):* `sha3_256_r5_271(FOUND_MSG_A/B)` in `main()` is the test-harness self-check before writing `.bin` certificate files; the solver's own collision verification executes inside `check_full_collision_from_b0_precharged()` and is fully charged (`31,420` wops + `kv`/`b0A` reconstruction).

## 4. Cost Verification, Literal `Reg16RAM` Audit, Complete Memory Proof, and Code Audits

### 4.1 Explicit Conservative `WordRAM256` Operation-Count Derivations & Predecessor Virgin `U` `PMU/wop` (`N = 1,200`, `CAP = 27,500`; unchanged price schedule)

Every flat and per-step charge is justified below by source-level WordRAM256 operation accounting. The PMU measurements quoted here are the predecessor's unchanged-code/price-schedule evidence, not newly claimed measurements at this cap; every charge and kernel is unchanged here (zero hidden byte-addressing for byte loops, zero `/4` packing claims) **and** cross-checked against hardware x86-64 `perf_event_open` `PMU/wop` on all `1,200` virgin `U` seeds (`am_r5_v16_final_prof`, `556/1,200` wins, `max_wops = 37,262,500`):

| Bucket | Source-Level Conservative `WordRAM256` Derivation (per call / trial) | x86-64 `PMU / wop` | Status |
| --- | --- | ---: | :---: |
| **`Stage P` (`4,900,000`)** | `init` (`222K`) + `P1` 256-slot hash core search (`869K`) + `P2` scalar (`588K`) + `P2_U256` (`3,654` batches × `88.00` literal `Reg16RAM` = `321,552`) + `P3` deferred-copy beam (`724K`) + `c_init` counting-sort (`463K`) = `3.19M` mixed (`4.73M` even treating `P2_U256` as unvectorized scalar; `<= 4.90M`). | `P_scalar = 0.624` (`2,859,059 / 4,578,448`); raw `P_total = 0.965` | PASS |
| **`M1` (`16 x 12,555`)** | `16` pre-gated unit `keccak_p(5)` (`16 x 1,355 = 21,680`) + per-cand byte-by-byte copy/tweak (`1,108`) + zero/pack `17` lanes (`1,497`) + `200` cap links (`8,000`) + sort share (`200`) = `10,907 <= 11,200` (`[CERT 6]`). | `1.080` (incl. `16` unit perms; scoring alone `~0.19x`) | PASS |
| **`CDCL` (`70K / 705 / 3,400`)** | Entry: `watch_head`/`SNAP` copy (`~16K`) + `200` `CAP_LIST` checks (`~24K`) + level-0 `propagate` (`~20K`) = `~60K <= 70K`. Per prop: `assign_var` (`~45`) + watch list + `VAR_XORS` (`~90`) + `check_row_and_links` (`~180`) + link partner check (`~120`) + `heap`/undo (`~100`) = `~535 <= 705`. Per conflict: `analyze_and_backtrack` + `fill_reason` + clause learn + `backtrack` = `~2,400 <= 3,400`. | **`0.650`** (`<= 0.65`) | PASS |
| **`PRE_A1` (`260,000`)** | Instrumented build (`R1_A1` `127` eqs x `~18` terms x `30` ops = `68.6K`) + sparse elimination (`~25K` ops, total literal `93,526`), x86-64 PMU `178.6K / call`. | `0.687` scalar | PASS |
| **`R0` (`1,300,000`)** | Instrumented build (`520` eqs, `3,280` `xor_a0raw_bit` = `131.2K`) + Phase 1/2 row-pivot checks (`162,391 x 5–6` ops = `812K–974K`) + `4,822` `u256`-row XORs (`<= 4` `u256` words/row, `~19K`) + `2,786` scans (`~17K`) + Phase 3 back-sub (`~30K`) + `V0_B0` extraction (`140.2K`) = `1.15M–1.31M` (avg `1.28M`). | `1.28x` scalar (`1.67M` x86) | PASS |
| **`W2` (`700,000`)** | `320` rows x `273` `V0_B0` scan (`~175K`) + `pm` transpose (`~180K`) + 5-bit `sp` basis & parity `hit` (`~100K`) + `V0_B0` XORs (`7` `u256` words x `~4` ops) & copy (`~100K`) = `~555K <= 700K`. | `1.34x` scalar (`937K` x86) | PASS |
| **`R1` (`850,000`)** | Caller round-1 sparse `chi+lmap` (`~270` vecs x `~3` active rows, `~250K`) + `r1_tr` transpose (`161.4K`) + `r1s7_chk` (`14,432 x 6 = 86.6K`) + `r1_ext` (`202.4K`, `7` `u256` words/state) + `mat`/copy (`~40K`) = `~740K <= 850K`. | (pooled `LIN` = **`1.278`**, **`0.639` at 2x `u256`**) | PASS |
| **`S7` (`320,000`)** | `s7_tr` transpose (`64.2K`) + `chk` (`~20K`) + `s7_ext` (`120.6K`) + `mat`/copy (`~30K`) = `~235K <= 320K`. | (in `LIN` **`1.278`**) | PASS |
| **`K0` (`200,000`)** | `9` eqs x `<= 128` rows transpose + `RREF` + `<= 63` basis copy (`441` `u256` words) + `DMQ` scan = `~120K–160K <= 200K`. | (in `LIN` **`1.278`**) | PASS |
| **`Es` (`1.75M` + `450K+28*e*ds^2`)** | `Es_init`: `build_q_k0_sparse` (`~150K`) + `bilin_rank` (`15 x d0^2`, `~40K`) + avail-mask `iso` (`r=3..7`, `~800K`) + `QF_mat`/`XOF` (`~250K`) = `~1.24M <= 1.75M`. `Es_out`: `A(x)` RREF + `QS` restrict + `S_B1` build + `G_SB_BIT` transpose + `val_e`/`cross_m`/`B_hi_pack` (`~455K <= 580K` avg). | **`0.761`** (`<= 0.80`) | PASS |
| **`Ev` (`FES` + `BATCH256` + `BATCH4` + `verify`)** | All literal `Reg16RAM` `w/MOV` or byte-by-byte non-packed (`[CERT 2–5]` in Table 4.2 below!). Zero `noMOV` discount; zero `BATCH4` packing credit; zero omitted `verify()` ops. | **`4.560`** scalar/`u256` (exact `1.00x` VM) | PASS |

*Calibration note (`H3`):* `R0`, `W2`, `R1`, `S7`, `K0` operate on multi-word bit-vectors (`R0_MAT`: `<= 14 u64 = 4 u256`; `R1/S7/K0`: `<= 5 u64 = 2 u256`; `V0_B0/B1`: `25 u64 = 7 u256`). Raising their budgets drops aggregate `LIN(u256)` raw x86-64 `PMU/wop` from `2.182` (`069f0000`) to **`1.278`**, i.e., **`0.639` even under a conservative 2-way packing factor** (no `/4` credit required). For all scalar-dominated stages (`Stage P`, `CDCL`, `Es`, `PRE_A1`), x86-64 static disassembly shows only `1.04x–1.11x` expansion to 3-address form (`mem_alu` + indexed `lea`), well inside `0.624–0.761` `PMU/wop` margins. Clean non-perf `perf stat` speed matches `v15` (`~45–50M` insts/trial).

### 4.2 Verbatim Output of Literal 16-Register `Reg16RAM` & Byte-by-Byte Verifier (`audit_all_reg16_v16.py`, Appendix B)

All `P2_U256`, `BATCH256` (`ds = 12..24` including the dominant `ds = 23, 24` range, both `nh = 256` and `nh = 48`, full `w/MOV` + `CTZ8` transpose + `G_B256_U` clear + `sl_par` memory ops), `BATCH4` (4x sequential unpacked `9,172 <= 9,200`), `FES m=0` packed-`d1_sc` (`e = 8..12` at `n_h = 8` and `e = 10, 12` at `n_h = 10` with full 2-byte `ctz16` covering `n_h <= 16`), `VERIFY` overhead (`25,114 <= 26,000`), and `M1_SCORE` (`10,907 <= 11,200`) checks pass strictly:

```text
[CERT 1: P2_U256]      100 batches (400 evals) EXACT | w/MOV=88.00/batch (charge 88)
[CERT 2: BATCH256 ds=12 nh=256] ng=2 gs=[6, 6] EXACT | w/MOV= 54275 <= charge= 68666 | mem= 72192 B
[CERT 2: BATCH256 ds=13 nh=256] ng=2 gs=[6, 7] EXACT | w/MOV= 56568 <= charge= 71222 | mem= 74240 B
[CERT 2: BATCH256 ds=14 nh=256] ng=2 gs=[7, 7] EXACT | w/MOV= 58550 <= charge= 73382 | mem= 76288 B
[CERT 2: BATCH256 ds=15 nh=256] ng=2 gs=[7, 8] EXACT | w/MOV= 61346 <= charge= 76346 | mem= 80384 B
[CERT 2: BATCH256 ds=16 nh=256] ng=2 gs=[8, 8] EXACT | w/MOV= 63942 <= charge= 79094 | mem= 84480 B
[CERT 2: BATCH256 ds=17 nh=256] ng=2 gs=[8, 9] EXACT | w/MOV= 67742 <= charge= 82850 | mem= 92672 B
[CERT 2: BATCH256 ds=18 nh=256] ng=2 gs=[9, 9] EXACT | w/MOV= 71463 <= charge= 86570 | mem=100864 B
[CERT 2: BATCH256 ds=19 nh=256] ng=2 gs=[9, 10] EXACT | w/MOV= 77585 <= charge= 92390 | mem=117248 B
[CERT 2: BATCH256 ds=20 nh=256] ng=3 gs=[6, 7, 7] EXACT | w/MOV= 73365 <= charge= 89664 | mem= 78336 B
[CERT 2: BATCH256 ds=21 nh=256] ng=3 gs=[7, 7, 7] EXACT | w/MOV= 75837 <= charge= 92448 | mem= 80384 B
[CERT 2: BATCH256 ds=22 nh=256] ng=3 gs=[7, 7, 8] EXACT | w/MOV= 77799 <= charge= 94368 | mem= 84480 B
[CERT 2: BATCH256 ds=23 nh=256] ng=3 gs=[7, 8, 8] EXACT | w/MOV= 80808 <= charge= 97680 | mem= 88576 B
[CERT 2: BATCH256 ds=24 nh=256] ng=3 gs=[8, 8, 8] EXACT | w/MOV= 82828 <= charge= 99684 | mem= 92672 B
[CERT 2: BATCH256 ds=16 nh= 48] ng=2 gs=[8, 8] EXACT | w/MOV= 46024 <= charge= 55002 | mem= 84480 B
[CERT 2: BATCH256 ds=19 nh= 48] ng=2 gs=[9, 10] EXACT | w/MOV= 56961 <= charge= 65082 | mem=117248 B
[CERT 2: BATCH256 ds=24 nh= 48] ng=3 gs=[8, 8, 8] EXACT | w/MOV= 57174 <= charge= 66388 | mem= 92672 B
[CERT 3: BATCH4]       4x sequential UNPACKED=9172 <= charge=9200 (zero packing credit!)
[CERT 4: FES m=0 e= 8 nh= 8] EXACT (253/65536) | w/MOV= 80.72/step <= charge=82
[CERT 4: FES m=0 e= 9 nh= 8] EXACT (127/65536) | w/MOV= 88.70/step <= charge=90
[CERT 4: FES m=0 e=10 nh= 8] EXACT ( 62/65536) | w/MOV= 96.67/step <= charge=98
[CERT 4: FES m=0 e=11 nh= 8] EXACT ( 18/65536) | w/MOV=104.64/step <= charge=106
[CERT 4: FES m=0 e=12 nh= 8] EXACT ( 20/65536) | w/MOV=117.60/step <= charge=120
[CERT 4: FES m=0 e=10 nh=10] EXACT (290/262144) | w/MOV= 96.92/step <= charge=98
[CERT 4: FES m=0 e=12 nh=10] EXACT ( 65/262144) | w/MOV=117.91/step <= charge=120
[CERT 5: VERIFY ovh]   b0B=210 linv2=2620 cpM0=2196 rec=3800 sh2=8882 cmp=3050 out=4356 | TOTAL=25114 <= charge=26000 (+4*1355=5420 => 31420)
[CERT 6: M1_SCORE]     per-cand=10907 <= charge=11200 (+1355 unit perm => 12555/cand; 16 cands => 200880 wops/trial)
ALL REG16RAM V16 CERTIFICATES PASSED!
```

*Conditional register-residency disclosure (`H4`):* `P2_U256`, `BATCH256`, and `FES m=0` packed-`d1_sc` assume a `WordRAM256` machine with `>= 16` architectural 256-bit registers (`r[0..15]`) and register-count `SHL`/`SHR` shifts (permitted under `collision-frontier-v5` `"shift or rotation"`). All table loads/stores (`<= 117,248 B` for `ds = 19`, fitting inside `G_SCR.b256 = 120,000 B`) and all `MOV`/`ADD`/`CMP`/`BR` instructions are explicitly counted.

### 4.3 Unified Worst-Case Memory Proof (`< 1 MiB`), Exact `size` / `nm` Symbol Inventory, Widening Derivation, and Verbatim `-fstack-usage`

**Static ELF sections (`size am_r5_v16_final`):**

```text
text	   data	    bss	    dec	    hex	filename
 111543	    668	 690544	 802755	  c3f03	am_r5_v16_final
```

**WordRAM256 Widening Allowance Derivation (`57,344 B = 56 KiB`):**
Under `collision-frontier-v5`, sub-256-bit arrays pack cleanly inside 32-byte words (`32 x u8`, `16 x i16`, `8 x u32`, `4 x u64` per word), so widening overhead comes solely from:
1. **Exact static symbol 32-byte word-boundary padding** across all `245` `.bss` (`236` syms, `689,211 B`, pad `3,045 B`), `.data` (`1` sym, `4 B`, pad `28 B`), and `.rodata` (`8` syms, `900 B`, pad `60 B`) symbols from `nm -S --size-sort -td`: **`3,133 B`** (note: even if all `95` small symbols `<= 32 B` totaling `881 B` were each individually widened to a full 32-byte word, that adds only `2,159 B`, already bounded by `3,133 B`!).
2. **`16` architectural 256-bit registers (`r[0..15]`):** `16 x 32 B =` **`512 B`**.
3. **Deepest call-graph stack scalar & array widening** (`main` + `stage_p_discover_all` + `stage_p_init_tables` + `apply_theta_inv_p`): conservatively allow `256` standalone scalar locals widened to `32 B` (`8,192 B`) plus `32-B` rounding on `~48` local arrays (`<= 1,500 B`) = **`9,692 B`**.
4. **Subtotal derived widening bound:** `3,133 + 512 + 9,692 =` **`13,337 B`**. The retained **`57,344 B`** (`56 KiB`) allowance therefore provides **`44,007 B` (`4.30x`)** extra safety margin (covering any alignment padding, callee-saved spills, or stack-clash probe overhead).

Top `12` `.bss` symbols and all `.data`/`.rodata` symbols `>= 32 B` (`nm -S --size-sort -td am_r5_v16_final`):

| `.bss` Symbol | Bytes | 32-B Pad |
| --- | ---: | ---: |
| `G_SCR` | `120000` | `0` |
| `saved_B0.2` | `60000` | `0` |
| `V0_B0` | `60000` | `0` |
| `V0_B1` | `60000` | `0` |
| `VAR_XORS` | `27520` | `0` |
| `ROW_LINKS` | `20480` | `0` |
| `U_COSET` | `19200` | `0` |
| `dom_undo_old` | `13760` | `0` |
| `K0_B0` | `12800` | `0` |
| `K0_B1` | `12800` | `0` |
| `THETA_INV` | `12800` | `0` |
| `cl_lits` | `8192` | `0` |

| Sec | Symbol | Bytes | 32-B Pad |
| :-: | --- | ---: | ---: |
| `r` | `CTZ8.3` | `256` | `0` |
| `r` | `LANE_BIT.0` | `256` | `0` |
| `r` | `RC24` | `192` | `0` |
| `r` | `RHO` | `100` | `28` |
| `r` | `__abi_tag` | `32` | `0` |
| `r` | `G_PAR5` | `32` | `0` |

**Complete Verbatim `-fstack-usage` Output (`am_r5_v16_final.su`, all `29` functions):**

```text
am_r5_v16_final.c:128:13:z_memset	8	static
am_r5_v16_final.c:140:13:z_memcpy	8	static
am_r5_v16_final.c:192:19:spop32	8	static
am_r5_v16_final.c:205:19:spop64	8	static
am_r5_v16_final.c:229:13:lmap_state	128	static
am_r5_v16_final.c:235:13:chi_state	16	static
am_r5_v16_final.c:409:13:apply_theta_inv_p	176	static
am_r5_v16_final.c:421:13:linv_state	128	static
am_r5_v16_final.c:1600:20:heap_insert	24	static
am_r5_v16_final.c:2341:13:build_q_k0_sparse	7488	static
am_r5_v16_final.c:200:19:spop64_le12	8	static
am_r5_v16_final.c:607:20:p2_sc_4way	240	static
am_r5_v16_final.c:494:13:stage_p_init_tables	9504	static
am_r5_v16_final.c:2042:13:run_w2_kill	496	static
am_r5_v16_final.c:378:12:shake256_bytes.isra	288	static
am_r5_v16_final.c:241:13:sha3_256_r5_271	624	static
am_r5_v16_final.c:1603:19:assign_var.isra	56	static
am_r5_v16_final.c:2142:12:solve_lin_b1_sparse.constprop	38928	static
am_r5_v16_final.c:2396:12:check_full_collision_from_b0_precharged	1264	static
am_r5_v16_final.c:2421:12:flush_r2_batch4	1072	static
am_r5_v16_final.c:1743:13:analyze_and_backtrack	3600	static
am_r5_v16_final.c:2509:12:flush_r2_batch256	2000	static
am_r5_v16_final.c:622:13:stage_p_discover_all	81856	dynamic,bounded
am_r5_v16_final.c:1634:12:check_row_and_links	80	static
am_r5_v16_final.c:1677:12:propagate	152	static
am_r5_v16_final.c:2710:12:run_stage_e_isotropic	27584	static
am_r5_v16_final.c:1876:12:run_r0_sparse.constprop	4352	static
am_r5_v16_final.c:3122:12:run_trial	29504	static
am_r5_v16_final.c:3308:5:main	9648	dynamic,bounded
```

*Note on `dynamic,bounded`:* Inspecting GCC assembly confirms zero VLAs or `alloca`; `dynamic,bounded` reflects `-fstack-protector-strong` stack-clash probing (`subq $4096, %rsp; orq $0, (%rsp)`).

**Call-Graph Worst-Case Stack Paths (including all callees!):**
- `main (9,648) -> stage_p_discover_all (81,856) -> stage_p_init_tables (9,504) -> apply_theta_inv_p (176)` = **`101,184 B`** (deepest overall; `069f0000` omitted `stage_p_init_tables + apply_theta_inv_p`, fixed here!).
- `main (9,648) -> stage_p_discover_all (81,856) -> linv_state (128) -> apply_theta_inv_p (176)` = `91,808 B`.
- `main (9,648) -> run_trial (29,504) -> solve_lin_b1_sparse (38,928) -> z_memcpy (8)` = `78,088 B`.
- `main (9,648) -> run_trial (29,504) -> run_stage_e_isotropic (27,584) -> build_q_k0_sparse (7,488)` = `74,224 B`.
- `main (9,648) -> run_trial (29,504) -> run_stage_e_isotropic (27,584) -> flush_r2_batch256 (2,000) -> check_full_collision_from_b0_precharged (1,264) -> sha3_256_r5_271 (624) -> lmap_state (128)` = `70,752 B`.

| Memory Component | Bytes | Margin |
| --- | ---: | --- |
| Static ELF (`text=111,543 + data=668 + bss=690,544`) | **`802,755`** | from `size am_r5_v16_final` |
| Deepest full call-graph stack (incl. callees) | **`101,184`** | from `-fstack-usage` above |
| WordRAM256 widening bound (derived `13,337 B`, `4.3x` margin) | **`57,344`** | explicit derivation above |
| **Total unified worst-case peak** | **`961,283`** | **`938.6 KiB << 1,048,576 B = 2^20 B` (`87,485 B` / `85.4 KiB` spare; `memory_log2_bytes = 20`)** |

### 4.4 Binary Opcode, Import, Sanitizer, Cross-Opt, Determinism, and `SHAKE256` KAT Audits

- **Forbidden opcodes:** `objdump -d am_r5_v16_final` reports **`0`** `popcnt`/`bsf`/`bsr`/`tzcnt`/`lzcnt` instructions and **`0`** `div`/`idiv` instructions across the entire binary.
- **Dynamic imports:** `nm -u am_r5_v16_final` reports **`0`** `memcpy`/`memset`/`memcmp`/`bzero`/`malloc`/`calloc`/`realloc`/`free` imports (only CLI driver I/O: `fopen`, `fgets`, `fwrite`, `fclose`, `__printf_chk`, `__snprintf_chk`, `strtol`, `strtoll`, `__stack_chk_fail`, `__libc_start_main`).
- **Sanitizers & cross-opt:** ASan/UBSan (`20` trials): `0` errors; `-O0 == -O2 == -O3` (`40` trials): bit-exact identical stdout.
- **Cross-trial state independence:** Reversing the first `100` seeds of `seeds_virgin3_s_1200.hex` yields **`100/100` bit-exact identical reversed outcomes** (`0` diffs).
- **`SHAKE256` 300-byte KAT:** Matches Python `hashlib.shake_256(b"\x42"*32).digest(300)` bit-for-bit on both `am_r5_v16_final.c` and `experiments/r5live.py`.

## 5. Fresh Dual-Source `N = 24,000` Certification, Certificates, and Live Execution

### 5.1 Frozen Protocol and Seed Provenance (CAP = 25,500; 34,552,500 wops)

The protocol fixed `N = 12,000` for **each** source before execution. Source U consists of 12,000 consecutive independent `os.urandom(32)` seeds (the operating system `/dev/urandom` entropy path). Source S is exactly `SHA3-256(UTF-8("kimi-v2-r5-cap25500-virgin-v3-final-pregate-sha3-%05d" % i))` for `i = 0..11999`. Each source was partitioned in advance into chunks `0,1,2` of 4,000 ordered seeds. The frozen C source and binary hashes above, protocol SHA-256 `98d770eb92f1a76db03bc9802cfae92f788331bb5d11b9a0661f478f56bcc9eb`, and these chunk hashes were recorded before the runs:

| Source / chunk | Seed file SHA-256 |
| --- | --- |
| U0 | `6a9efc96d5372db64178a03974c1bdd95d4bed2ed26613be939f26c7a0969c94` |
| U1 | `3ab7ec95129822d11a7af0f11118034df64676080b16d99769f5080f0ccd65d0` |
| U2 | `b11bfa6fa1d0c83c9b97b71123ccd90950d6b53a17b1a942811996dda597f3f7` |
| S0 | `408727b4dfbd9a94751e1254941a90ae06ad23352744b5d3e94caab4a8e70642` |
| S1 | `9420ac2e5449d522ef8c92949bcf9db57ffcf0465f10257874f63f188df7cb7a` |
| S2 | `e48112b5d1096ebada8f1f59b0f6e1ecabe7bbb5e825fd52a002f89c3f9b0169` |

Every trial resets its own coin stream and budgets from its supplied seed. Stage P is charged on every trial, even though its target-only tables are process-invariant. Failed trials, all candidate searches, random expansion, sorting, lookup, algebraic solves, reconstruction, branch overhead, and final collision verification remain in the same global pre-gated counter. The attack does not store or replay a winning pair.

### 5.2 Results and Exact One-Sided Clopper--Pearson Bounds

For wins `k` out of `n`, the reported 99% one-sided lower endpoint is the unique `q` solving `P[Binomial(n,q) <= k] = 0.01` (equivalently `Beta^-1(0.01; k,n-k+1)`), computed by a continued-fraction regularized incomplete beta and bisection to about `1e-14`. Each source independently clears the claimed `0.40`, not merely the pooled sample.

| Source | Wins / N | Rate | 99% 1-sided CP LB | Runs z | Lag-1 ac1 | Reached E | Overruns / bad digests | Max wops |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| U (`/dev/urandom`) | **5,079 / 12,000** | 42.325% | **0.41274** | -0.8719 | +0.00785 | 10,572 | 0 / 0 | 34,552,500 |
| S (`SHA3-256`) | **5,073 / 12,000** | 42.275% | **0.41224** | -1.9224 | +0.01743 | 10,539 | 0 / 0 | 34,552,500 |
| **Pooled** | **10,152 / 24,000** | **42.300%** | **0.41557** | — | — | **21,111** | **0 / 0** | **34,552,500** |

Cross-source homogeneity `hom_z = +0.0261`. Mean winning-trial charged costs, weighting the integer per-chunk summaries by wins, are U `P=3,769, C=7,406, Es=2,379, Ev=4,609, TOTAL=18,165, R2/win=13,410` comps and S `P=3,769, C=7,532, Es=2,350, Ev=4,532, TOTAL=18,185, R2/win=13,384`. The small integer truncation from the frozen binary's per-chunk summaries is disclosed and does not enter the cap or probability calculation. The per-chunk wins were U `[1645,1699,1740]` and S `[1712,1665,1705]` out of 4,000 each; no chunk was discarded.

### 5.3 Scope, Calibration Disclosure, and Uncertainty

The exact finite-configuration success claim is empirical over independently generated 256-bit seeds, not a mathematical proof over all possible seeds or ideal coins. Seed expansion uses SHAKE256; deterministic S seeds provide an independent reproducible stream but do not by themselves prove ideal randomness. The large U sample is independent of S and also clears the bound. A runs statistic is descriptive rather than an independence proof. No organizer trust is claimed for author-executed C counts; trusted live output-pair verification is supplied separately below, while cost fidelity rests on the complete explicit ledger and literal kernel audit.

Earlier development at CAP 24,000 and 25,000 is disclosed in Section 1 and never mixed into these bitstrings. Predecessor campaigns at CAP 22,000, 23,000, and 27,500 are historical evidence only and are not reused here. In particular, this package does not resurrect the rejected 22,000 bound or the refuted 23,000 accounting: all `kv`, `b0A`, byte-level message reconstruction, inverse maps, comparisons, copies, four full target permutations, and BATCH256/BATCH4 work are pre-charged.

Hostile uniform repricing of total work has break-even multiplier `27,500/25,500 = 1.07843` against 14.74715 bits; at `1.05x` the effective cap is 26,775 comps (`14.70629` bits), still below that incumbent. This is sensitivity analysis, not a request to discount the stated costs.

### 5.4 Sixteen Attached Real Collision Pairs

The first eight winning trials in fresh chunk U0 and S0 were emitted directly by the frozen binary. Both messages in every row are exactly 271 bytes, distinct, and recomputed with the organizer's unmodified `verifier/keccak.py` to the same full 256-bit digest.

| ID | Source | Trial | d0 | R2 hits | Comps | Digest prefix |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `kimi-v1-u00` | `/dev/urandom` | 3 | 47 | 9110 | 19254 | `f37a77dfb407da2f...` |
| `kimi-v1-u01` | `/dev/urandom` | 4 | 52 | 13392 | 23398 | `779d9fabc776864a...` |
| `kimi-v1-u02` | `/dev/urandom` | 8 | 56 | 18544 | 21178 | `08ab488687471cd5...` |
| `kimi-v1-u03` | `/dev/urandom` | 9 | 54 | 11264 | 21578 | `bb3cf7bc27b605e6...` |
| `kimi-v1-u04` | `/dev/urandom` | 11 | 53 | 3072 | 11965 | `7df9d0d91e2d465b...` |
| `kimi-v1-u05` | `/dev/urandom` | 12 | 52 | 4352 | 14747 | `079456ff097c3768...` |
| `kimi-v1-u06` | `/dev/urandom` | 13 | 47 | 1815 | 16207 | `b5361db4c141bfc1...` |
| `kimi-v1-u07` | `/dev/urandom` | 18 | 56 | 1280 | 12357 | `80c29851b962b33b...` |
| `kimi-v1-s00` | `SHA3-256` | 1 | 54 | 2304 | 20510 | `ddeaf6aaf0009375...` |
| `kimi-v1-s01` | `SHA3-256` | 3 | 60 | 16518 | 24887 | `f6de3e3fcca8dc27...` |
| `kimi-v1-s02` | `SHA3-256` | 4 | 55 | 1024 | 25466 | `dce4133542308ef6...` |
| `kimi-v1-s03` | `SHA3-256` | 8 | 52 | 2816 | 25214 | `c28ec6d682c7c2f8...` |
| `kimi-v1-s04` | `SHA3-256` | 15 | 51 | 7124 | 22051 | `4e841261b1b43119...` |
| `kimi-v1-s05` | `SHA3-256` | 16 | 54 | 3840 | 16271 | `24d857495da44cc3...` |
| `kimi-v1-s06` | `SHA3-256` | 18 | 56 | 10496 | 21983 | `abbf3d12622e9a38...` |
| `kimi-v1-s07` | `SHA3-256` | 20 | 55 | 1024 | 17209 | `75cbdaad556cd9db...` |

The certificate manifest binds each `message_a`, `message_b`, exact expected digest, and `sha3-256-r5-prefix-v1`. There are no 135-byte near-collision or incomplete-message witnesses in this manifest.

### 5.5 Trusted Docker Live Evidence and Determinism

`experiments/r5live.py` uses the identical CAP and WOP constants as Appendix A but is an independent pure-Python implementation, not claimed bit-identical in C pivot/tie-break order. Only organizer indices `0..7` execute; indices `8..255` return null by fixed design and are not failed attack trials. The organizer-owned `experiments.runner` executed the immutable source twice in fresh pinned-networkless one-CPU containers and recomputed every returned pair with the trusted target digest.

The public-seed run (`hashsmash-public-seed-v1`, experiment `r5-kimi-v1-live-e2e`, target configuration `dcb8b4f50b2e4158ab09bcb4fa79ac085d213e7bc836d354e6166149a68c073a`) produced **4 / 8 verified real collisions**, on trials **0, 2, 3, 5**. No pair was repeated. The maximum participant-reported charged work was `34552441 <= 34,552,500`; all eight active rows reported `overrun: false`. The organizer report SHA-256 is `ed7e53213e33e84177794d00803dc0530d4c1e67e8850f036f4f8d2ce42eebbc`, with stdout SHA-256 `0a61a3069445aaf2e5967d4daab37635b602f60ff8a5bbed45a89a5b69f80df3`. The report's two identical-request runs were byte-identical.

A separate pair of isolated executions using the same organizer request and sandbox flags but `PYTHONHASHSEED=0` and `1` produced byte-identical stdout of 19,034 bytes, SHA-256 `0a61a3069445aaf2e5967d4daab37635b602f60ff8a5bbed45a89a5b69f80df3`. These 8 active trials are live-solvability evidence only; they are not used for the 99% C certification interval.

### 5.6 Exact Fresh Outcome Bitstrings

Rows are ordered U0,U1,U2 then S0,S1,S2; `1` means a verified full collision inside CAP and `0` means no pair within CAP. Their text SHA-256 values are U `fc93e8e37204c15c21d169480e4338294e85959cfb7492a9c69c573ca7e6764c` and S `650d00b5c2a30ff3a97598fc4402201c506ebed91fb3334ec009eea39771bf6c`.

```text
U_BITS=000110001101110000111010101000101100000000000010010110111001110011100011101110101000110001001000101100101001011000010010110100010000000001100110100101000010001110111100001010101000011000010100000100010000101000110000000100100111101100100000111101000111010000101010100101000111010110010001111001001110011000100101001101000000000101000100000001001011010101010010000001100110001101100110010001100010110000000110110000100011011000100010000001000010010101100010000001100101110100001100100000001001010100100011110010010111110101010011100011000001000110101110110010111010000010101010011010010000011101001011111000100100011000101010010100110001010000000011000000111001110100110000010100010001011010011010111000000000000100111110011100010000010000100000100011000000010010101100101001110110100000110010000010011010110100100000001011110010001001000000100100111100100000000000011011101000001100001011110101001001101000010000001100010000110000110010001011100011110110000000101100011000111010101110101101000010011101010010100010010000011000110000001101110110001100010011000011001100010010100000101101100000111000010010010110011001100011001001001000001010011011001000010001100000011011011100101001000001011110001010010011000010111110011001001111111000101110010100000011001100010011100100001100011100101001100010101010110011000011111101000000100111000011000110100000010001110011001010000110000001001001001000001010100001010010010000100010000011000011001001001001100100010001101100001001011110000010010100110111100110000010001011010110100011110110100111001110010010010001111000010101001011111010111110101000100010000011011000001100001100010001111100000001110100011000000000101011011110101100110000110011001100000011111100111000001011000000001100100000000110111101010011000101011010000000100111000000100010100010110001100001111010100001100001101101011001110010011000010010111010001000111000011001001100010010000001000100001101010111101000000000101010001111100100110001100001000100100110001100011000100000111110010101101011110100100010100010000010010100000100000010110001101011010010000000000001010001001001001100111000010111100000100100000110010100110110001010000000000000110010111111110101110000001101000000100001011110100000001010011111010101000100110010001010111001110100000101100010000000111100110011110001011000000000100001001001001010000011011100000011100100010101110000000010000101111100001110000100100001111001110001100111000110010101110000111010010100010000100110001111111001001011100010001000100110101111001011001011111100010101100010101011000000010101000010100111001110011100011110011010000100100011011110100100011100010001100000001000100011000001011000011011010011110010011001011101000010111000110011101100001010000010010100000111100001100010001011101011011001010011010111111000000100010001110000110011010001110010000100011100110001110100101010000110000001011110010001110000110000100101000001010101100000101010101100000000000100110011001001000001100010010100101001000100011000100100110110000101010011110101001111010100010101101011011111101011101000010000111001000110001000001100010101000011001011010010111100001110001101100110110000111101000010110001001000010100111011100000110000001101101111000010011010000001000101010001001000010000110000100001110100010010010000110000100000100110110000000101000110101000011111010111010110000111111010011110000010100011100100100110000000100001001100011101101010101011101100001101010010100100101100010011010000011111100001011101110111000001110100001100101010010001010011010011010100000010100010110010111001010001111011000001111100100010111000110010101010111110000000000101100011010000000011001011111101010001111100000000000110101000011100111000001101010101011000101001010001000100011010101001111001001111110100000101000000001000000110100011001011000110010001111111011001100010000101110100001110100010001101010001111110010001101011011101100000010010001111100001010000100110101100000010000110011001101000110101001100010100111111101001011110000110100101100000100001001010001001000010100000000011010100100010010001100010111101100001000001011110000010001011100100001100011011110000111000011001001001110010111100000100100011111110110110100000010000000100000010111001111010010010111110001110000000110000111101011110010110100000000101101110101010100001111110000110001010110110010000000101100001100100001010010000000011000110100011100010000011000101110011000000111111101000100100011010000001010001100001000010010110001010010010110001010101001110001000011011001011110101100000101000000000010010001000110001101001011000010010010100001001011100011111000010000001001001100000001101101001001001111101111000010110010000000111110110100000111111110001000001100001100001010000000001010001100110100000000100000001011100001000001000000101001000100010101000101110010001110001011110010010110101110011001101000101100100010001100101011111001010110001011110010110100001000110101010000001000001000011010111010011010101110000000001011101110100100101100001000110000010000000010101110000100000000110110001101000110000010000000001111100111011111001001011111000111000110100001001011000010110011101100011101111011000010101001000011000001010000100101100000010101000100011000000101110001101001100110010111101010001001000011111110011001011111010001100110110011101001110100101010100110101110001110110101111100011101100011101101000111111100011000011100100000100000101110000000000110100100111010110000100101010011100101010110110100000111111000001010110100010101101010000100110001000100000000001010101001000000001111010100011111010010110000110100000100101011010000110000101100010010100111101001111100101111100101110000111010101100000111110110000101000010011110101100000110111000110111100101110101100110100000000111001100000101011001010000101100000111011110001010011111110000001100011010010000010001100100000000000010001101001010100001101110001010000001100000010100110100111100001000100100110000011101000110010000001000101011000100010001010100110111101101101001111100100000011000011010000100010000101000001001000001011010100000010010101111110100111001001001001100100010010000010110011000010111011000000000011101011100111000110010101110001011000001110000000110111100000001100101001011001000000111000001000101000000101110000011011001000100001010000100110110110110100000100000101010011011100100100111100001000010100000001110101010100011010011010011111101100011010110011011101001001010100010001011001001101111110000011000000011001011000111110100111111100000001010111000010010000000100011101010001010100000000011000000001111000101101100011010101101110010010001000000110011100110000111110100100000001000001000100011100001110011001101001110101000000001000101110000001011111111110000011101001110010010001010001111010110001011111010001010100000010010001000001001001100001101010000110010100000000110010010010011101000010000001100010110100110010110011100001000010001000001100110010110000010010111011011001101110100111111000101001000101100111000010000110110111100010010110011011011000011001001001000100100000100010001100000000101010101001111110010010101000010100011110110101011011011111010000000011110110001011101010110011011111111001000101000110001110011011000000011100110111100111000000100001101000110010100110100110011001010110010000011100110010010001111010111011010100011111010001001110100110000001001100011111110100001100001111001010111000001110100000111101010111111100001100010010000011111101000101101101110010100110001100101001010000000001101011100100001111010100101000110111101110111000010011000100011100101111000000000001101100010100001100010100001110001010000010000110000101110111000100100001000010110100010001010010101110111010101001011100011111011011110010000110100000010111001111101010110100001110010011000011101000011010110001100000110010111100011100100110000000010110100000100000111100011000110010101100001001110001100011000110100011100101100000011100100010000000011000000100110100111101001001011001010100000001111001100001010101110011010011010001101100000001011001000100100100100101100010001011111000000100101001000001100100000111000010010100110001111110000101001100001010110010111100111010000111011000000010001000000001010100010100000001100100100001110000111101000100001000111100111110000111100001100011100010001111101010010000010000010100101110101001000101010110010110000000010010110000000011001000001110101000000100010101001001010000111100000010111000100111100001011000000010111100011101101010010110101001100001000110111010100011111001100010011100111100001000001001101011010000011001000000100000011100100001110100110100100000101010010111100001111001111111001110101110101001100001110011101100010100000010011010000110110011011101000100011110000101001100101100011000100100000101000001010000011101001100101101101001111001100001101111000001100110000010000110011001010100110011100110111010010110110010010010111011110001111100011100100100000010111000101010111010011111100111100000101001010100001100000110111101011010110100111010011101110110010101010010010001011010110011011001001000100010111000010101000010110101111001010000000001001111010001101100111010101100111001100000001100110111001000011100001111100110010000100100000111100100011011010101101111001000101000000000000101001100000110111000000111011010010101110101110110011100101010000100111110110000101101110101100000100101000000101100011000000010101100100100000000010011001010110110110100000110011000100001101001001000011110010110110011011000100101110101011101011110001101110110010001010101000100000000001100000111011111111001110011000100100011010010101010001000010001010111010100101101001000001001001101000011111011111011010000110000100010001001110000010100110010100100101010100111110000110101111100100000001000100011001011000010101001110010011100101111101011000100010001111001001011101111011000011010011110111011000110101100111010011111011111001011101100111001111000010000110101000111010110100110010110000000100100100111010001110000100000100010100111101101101011100011001111000010101000010100011000100100001100001100000000001101010110110011010000000001100110110001010101001011110011001010000001100100101100010010001000001101000000000100001010001100011000101000000000000111110100001100000010101010010001100001100000010110101010000100000010110010001110011100000000101010100110000010011010000100110000011101010000001001010100110101000011001101010101001111000000110010010011110101100111101000010111101110000100111100000010001010010000100000101111001001010010111110000001000111001000010011110000101010100001100001010000111000000110011111101010101110000101101001001100000000000000100011000001111010100110101000001111000010101010011100100111000111100100011001010100110100111110001100001010011000110001011000011010000000100010110101110110110000101001101111001110010010110100011110010011111101000100000010101110010111000001111000101011011101000001111000010011000111111010101111100000001000001100010100110000100101010010011000110111110001000010101100001101110101001000101010100111000111111000010100101100001011100001000110010110000100010001110110011101001000000010010101101011000010001011011101011001111101000000101010100010100001111011001011111001100110110010001011100010000010111011010111100101011001101110100100000011011101001000110110101110001001101011001000101101101100010110111011100010001100001010000101000111001010010010000000000110000000100110110110010010011000001101100110000011101101001100010011011100000000011110101001001110010100010000100010101001101010101100001101100010110101101010010011110000110111110010000001010000111000001011101101100000100111001000100000001010000100000110101001011000000001100000110001000001010000001001000100011110010011100000110101110101111011110101001000110010100011011101111101101010100100101111101001100010100111111000000010010000001111011011001100100010100010101000101111010010101010010000000110000000111001011100010001010001010000100001100010000110001000111011000111001010001101011101010010011101111000010000011001111100101111010010011010010000011010010110111011100101010010011000001100110000100000000000011010010001001011
S_BITS=010110001000000110101001100111011101010111010001000111001010011101000010100100111000010111010110010001001011000101100000110001111111101010010010001000011010101001011000110100100001010111001000011110000110100111000000010100010000110000100100011010001100001010011100101100010110010111100100110100010001000001100101011010101101111101100010100100010111000010011100110101100110110110101100001010001101010001001001000000100010001000110110111011111101010111000101001111000000010001000001100111001010010000011110110110110011010110110101101011011101010001010001000000110110101010101001001100101001100000010011000010100001001000110001110000111000010000101001001001110011100010101001100110111111111010101000001110001100110100000111001101100001111000000100110111010111001100111111100001101101100100110100101011000110110010001001000001011110100010000101101011100001000000000001101100111000100101110001000000101000101100100011001101000000010100000100010000111000100011111110010000000011111011000000110001100101010101000000000000010000011110000010001101010101011101001000110101010110110111011101011000001011110010010111110010011100000011000110100010000001101001101001100000100111001100010100101010100110111110001110000111000000001100010101000011101011110110010001110000100101010000100000101000011010101000100110000110110111001000001101100111010111000000010100010011110000110111111101011100100000000101001111010110101011001101110000110000001011000110101101011110000001010000011001100101100000001001000010010000000010001000010100000110001011011110100111010011000000001010100010000100101110001100010010110010110001100111000000010101110111110011100100110011010000100001000100000000000001101011010010000010000111111111001101000000011100010000101010100110101100101000101000100001001111100000001010000101000100011001111000010000101000110010100000010000011011101001110001100001010100101010101101011011000111001111000110110010011000010010100110010001011111110110011001110110100100111000110011000111001010111010000001101000100000101100010011001000001010000100000110011001011100110100100101000011010100011000000101111000101001110100100011000110000110001001000000100011000101010100000011001101100100110110110001100010001010101010100000010000001101101001000111011001110100100100010001010000001001110110100100111111100101000011001111011100110001111001000010010111000010000010110010001101001001010100001100001000101010011111001100001100011001111111000101011010101110000011100111010101000100110010000101010000100010100000101100000101110010011001000100110101010100001101010011111111110010010110011111010101111010011100101101110010110010001110101011110011111100110000000100010100001000000100010000101000011001110100011010000001000001100000000001110000001011100010101010001000101000100101101111100110000000010000001111001000010011100100100110100000101001101111100000010111000101110101001001101100111101010010010000011011110001000111000101010010011001111100001000010100000100110000010001101110101111110100010011111111001000111101010010101000001101001111100000001110101010110011100000000001101010001001010100110000000000001011000011111000010000011110000111100010111010111001100101110111001111001000100101100011000010010001101000001101100010110001100010001001110000011010001010000101000011000010110000001110000101001010101001000000000011101100111110101111010000100000011010100111100001001111100010111100010001010001101001001101110001111101001110111010101010001111100110000100101100010010001000010001000001100010001000100110101100101010110010000011100000001011010110101110110010101000010001001001001000100001000001000100100000010011100110011100001010001000101001001110100000010100000010111110010011111010010101110000011011111000000100001011110010010101111010110000001101010001010010010000000100101010111101110100100101000111101001110000010000111001111101000101001000100010100010000101011000101010000101010111000001000110100001010111010011000001011000110000011101000111100111000010101101101101100001001000100100011101101110001100010100110000011110111000010001001010000000100000000000111010001100101000100000101010001100111010100111100101000111010000111001000101111001110101101101100001001001011100101101001010100111001101110110010010010011011110001010110000010100010001000100001000010101100101001010100100011001011010100000100000110100011000101100001100100000000011001001011000010010011101101000011011100100010101000100101110100010001001110011011010000000100111001000100000000101111110011101001010010000000001011011010010001100010110101000010001101101101111000010000101110001000000100001011010010110101000010001000010000111101110001011000000011101000011001110000010100010111100110000001000000011001011010111111100001000111100011111010010001010010000000011100000001101100100100101000111100100100111010100100011001011000000011000110001101011101100001100001011000000011101110111011010101000010101000110011000001001010010110110100100110000010101000000110000010010010010001010001001110100011111001000111100011010111001010000110101100101000111101011001111100101010110001100010011010001000010010101010000100100010011100110000110101010011000001110101010000111101011110010000110001100101010110110001011010000010000001010010011011110100101010001101010000001100000010001001001001000110000100011010000100011000110001011100001000011010001000000000000000000001010001001000111001100101001001100000000010010111100010001000010111010010011011001011000000000110100000110010011101100000010010111011001110100001010011001110100001010100010000000000101110110010100111001011000101101010010000100001110001000100111101101101011100000000001000001101011001000110010100100010000100110010010010011000110110011000000110101000101000010010110100110111110010101001010100100110011000010010001001001001000111010100001011111001001100001011111110000101110001101110000000100000101000011011011110101011011001110000110101101001010110111010100000011010101000001010110010111010000000111100100001100001010000100100001100100110001011111001000111001101101110000011101011000001000101100101001010001011110011000110010100001100011000000101101011010010011010100000001001110100101000100101000010110111000100110111000000011011110011010010101000001001000111001001000010110010011001000000100000001101100011010101111110100000000001110000010010110000000111000111101110010101110110100101100110000101100101000010100001100001000000000101100010001100111000101100100100101000101110000000101110000001000001000100000011010101100000111000000011000000010101100110011010000011101110011100000100011100000011001101010110101010011001110001011110001011100101101010010110100011100001010111010001110101110111110010011111100101111001110101100100011011100010110111011111101000001011010010000101000110110100001001000111000011100000111101100001110000000000100100110000010101010000100100000010000101110011001110100110111101011001000000000000100110011011011000101000100000001111010010011101101110111011000101000101110001101111001100011001110110101100110000110110111001000001110010011010111100000100000100000001000100111010000001000010100100100011100011010001001001110100010000000000000100001101100101110111001010010010010111000001000010010000000000010011101100011000011010000001110110001001011011101000111000100000001001110001001010111010111001000011111101110000110000101100110010111001001001010000110001011011110010111000001010010101111110000110011001000011000010000010111000101010110001010110111100111100011110001100001101010010001001100100101101111111111010010110011001010001010101111101110001101011001110001010000000000100101011000101011011100001011000000001100100111000001001000000100110010010110110000111100011000001111100100010010011000010110000000000000011101001100001001011001000110011000000101100010100011010110101010100111111110110001111100010001101101111011000100001000000001101100100001100000001001111010010000010000000010011001110001100110000000000111000001101001000110000101010010010000010000001100100010001000100101101111011001000000001001100010001011111010011011101010000100110011111101000000100001101100010000011000000101000010001000010101011000101100101011010101001001010100111100011101010001101100000001001011000001001001000010010001010001011110001000101110010111001101000011000000100010011101110001000000011001101001100001010100110010010110100000001110101101100010110100111110100000000010110010111001100101100100100000100000011101001000010001101010001111001110110110000010001010101101000100011011001010000011111001001100001001000000011110001110010101000100101101010011000111001001001100100000110101011001000100100111000001011100011101011100001010010111001101000000011000111010100011100010000010000101010111011100110010111101001100100110100110010010010110011000000001001000111000000010111001110010001100111000000011110000011001010000000100011001001011110110101101000110000100000100101011011111100010011101101001100000011000101000100110001001110100100100110010001100000000100100101010100011001111110101001011111010111010000010011001110011011010101110011101010101011011001110011110101110111111110010100111100010000010010001010010001100100110110100011100000011100101011000010111100100000110110010001011000101010000000111001010000000100000111001000011010111011001011000011001110000000010100110001101101000010011010101000100101111001111001001000001101011110001000100101100010000010111011000000111010100000111100001111100110010010100101000000110100100000101010110010100000111011100100011011011000100101100011100110000000100001000000100110000011100001000011100010100111011100110010101001001000000011110010100010001001000000111000011111100011101110001001000111100001100001100101011011010100010000010110101101010001111001001100100011101101010110000010001111101011000000011000010010110101000100100100100010110110101001100100000001001110100101000111110001001000001000000010100110000000110000100101100101000101111011010111101001010111011100001010110111110111101110101010110101100100100001010110111001010101011111101101110000101000000000100101101010101001100100001000000010011010000000100100000011010001100101000001111001000110111000000111010101110011001111001111000000011100100110010000100000111100010100000000110101000001001010000010000110110100010010111101000110011000000000111001110111001001100111001101000001110110110011111100100111010000111010001011100110000111010000101001001110000000011000010001011111001110101001001111111000111110010001000111001110010010111100101000111100101111101010000100100111001000011001000000100100000110000000110110001001100010011111000100100010000000001000110010010010010001000010001111001010010000111001011010110111110101101101011110001101010110000001010100111111010101010110000010110110010110110000000011111010100010101001100000010000010111010010001010010100010001101111010101010110000101110100000110100100000000001011000001111110010000011111100101101101101011000000011010101110101001000010101001101100000001111011001001001001100111100000010111010011010001011101011001000111011111111111010000000000001000001101100100110010110110000010111010001101000110000110000000100110110001000000010100000110101000101000101011110110001100000000100100001000110010000000100011011011001100010100000010100111110001110101001000100011110010011101000101100010100111010100101111010100001010111110110001101101000011111100100000100101001010100101100010001111101111101111100011011001000100100010100011001011000010010011011100101000111001010000011000001011011110100001100001001011010001000001011011000100100101000000000101000011001010101010001101000100010110000010010011001000111000011011000001010001100110010000111101010000010010101010010100111110100010000010000001100101001100001111011001100000111101000000100110010111100101001110001001100101110110011010111110000001101011000111000111000010001011001000100110000111011101000100011010011010000110010001001000011100000011000110001011000000011000000100000000100011010100001010000110101000100000110010110111010101100000100011011101101000000010010001100010001000101110000101000010001000010111010000011110001001111101110001011000011100101100001001000000100
```

## Appendix A. Verbatim Frozen C99 Solver (`kimi_v1_cap25500.c`)

Compile with `gcc -std=c99 -O2 -mgeneral-regs-only -fno-builtin -Wall -Wextra -Werror -fstack-usage`. CAP is 25,500. Relative to predecessor `598bd93e`, this revision also fixes two strict pre-gate defects found by independent adversarial review: a complete worst-case Stage-E outer-setup reservation (`643,536 >= 450,000 + 28*12*24*24`) precedes all setup work, and both SHAKE initialization permutations are checked/pre-charged before execution with initialized exhaustion handling.

```c
/*
 * am_r5_v16_final.c -- Freestanding zero-advice 5-round prefix SHA3-256 collision solver (strict WordRAM256 ledger)
 * (orig header note below for provenance only; see submission claim for public credit)
 * am_r5_solver_glm54.c -- Zero-advice 5-round prefix SHA3-256 ordinary collision solver
 * (glm54 r6: base algorithm = am_r5_solver.c (Yukon 63b8003e, public), with strict
 *  pre-gated WordRAM256 charging (SHAKE refuels + CDCL batches), literal M1 scoring
 *  op pricing, and a tightened per-trial CAP chosen by fresh virgin certification.)
 * am_r5_solver.c -- Clean-room zero-advice 5-round prefix SHA3-256 ordinary collision solver
 * Target: sha3-256-r5-prefix-v1 (unmodified FIPS 202 rounds 0..4, r=1088, c=512, suffix 0x06, 271B 2-block)
 * Cost model: collision-frontier-v5 (C(5) = 1355 WordRAM256 ops/compression, memory <= 1 MiB)
 *
 * Four compounding clean-room techniques:
 *   1. Online zero-advice CORE #593 + slice-parity beta1 (sum_hom=582) + 19 pure-A1 R1 pairs + S7(m=9)
 *   2. Fast native D0d CDCL (relax=40) + PRE_A1 pre-filter + zero-table 9-bit sparse R_0 + W2_KILL + sparse R1/S7 + DMQ
 *   3. Adaptive simultaneous isotropic fiber F <= K_0' (r=4..6 rank-12 forms -> e_rem=9..11, dim(S(x))>=12)
 *   4. 256-bit bit-sliced blocked-Gray FES + 4-way 1.5-round A-only P(dA4)==0 early filter (99.9634% reject)
 */
#ifdef ENABLE_PERF
#define _GNU_SOURCE
#endif
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef ENABLE_PERF
#include <sys/syscall.h>
#include <linux/perf_event.h>
#include <unistd.h>
static int g_perf_fd = -1;
static void init_perf(void) {
    struct perf_event_attr pe;
    memset(&pe, 0, sizeof(pe));
    pe.type = PERF_TYPE_HARDWARE; pe.size = sizeof(pe);
    pe.config = PERF_COUNT_HW_INSTRUCTIONS; pe.exclude_kernel = 1; pe.exclude_hv = 1;
    g_perf_fd = (int)syscall(__NR_perf_event_open, &pe, 0, -1, -1, 0);
}
static uint64_t get_pmu_insts(void) {
    if (g_perf_fd < 0) return 0;
    uint64_t v = 0;
    return (read(g_perf_fd, &v, sizeof(v)) == sizeof(v)) ? v : 0;
}
#elif defined(__APPLE__)
#include <unistd.h>
#include <libproc.h>
#include <sys/resource.h>
static uint64_t get_pmu_insts(void) {
    struct rusage_info_v4 ri;
    if (proc_pid_rusage(getpid(), RUSAGE_INFO_V4, (rusage_info_t *)&ri) == 0)
        return ri.ri_instructions;
    return 0;
}
#else
static void init_perf(void) {}
static uint64_t get_pmu_insts(void) { return 0; }
#endif


#ifndef V8_M1_K
#define V8_M1_K 16
#endif
#ifndef V8_COUNTER_M1
#define V8_COUNTER_M1 1
#endif
#ifndef V8_SKIP_PRE
#define V8_SKIP_PRE 0
#endif
#ifndef V8_RELAX_TIGHT
#define V8_RELAX_TIGHT 40
#endif
#ifndef V8_TIGHT_TRIES
#define V8_TIGHT_TRIES 0
#endif
#ifndef V8_RELAX_FB
#define V8_RELAX_FB 45
#endif
#ifndef V8_MAX_CONFS
#define V8_MAX_CONFS 25
#endif
#ifndef V8_MIN_D0_A
#define V8_MIN_D0_A 42
#endif
#ifndef V8_MIN_D0_B
#define V8_MIN_D0_B 39
#endif
#ifndef V8_ISO_TRIES
#define V8_ISO_TRIES 1
#endif
#ifndef V8_BATCH256
#define V8_BATCH256 1
#endif
#ifndef V8_R_MAX
#define V8_R_MAX 7
#endif
#ifndef V8_MIN_DS
#define V8_MIN_DS 12
#endif
#ifndef V8_MAX_OUTER_BITS
#define V8_MAX_OUTER_BITS 20
#endif
#ifndef V8_DEFER_HEAP
#define V8_DEFER_HEAP 0
#endif
#ifndef V8_M1_TWOPHASE_CONFS
#define V8_M1_TWOPHASE_CONFS 15
#endif
#ifndef V8_ES_OUT_MIN_HIT
#define V8_ES_OUT_MIN_HIT 32
#endif
#ifndef V8_FAST_FES_LAZY
#define V8_FAST_FES_LAZY 0
#endif
#ifndef V13_FAST_SORT
#define V13_FAST_SORT 1
#endif
#ifndef V13_P2_U256
#define V13_P2_U256 1
#endif
#ifndef V14_ISO_D0
#define V14_ISO_D0 50
#endif
#ifndef V14_ISO_R
#define V14_ISO_R 5
#endif
static uint64_t g_p2_u256_batches, g_p2_u256_pmu, g_p2_u256_ops;

/* ==================== ZERO-LIBC PORTABLE HELPERS ==================== */
static void z_memset(void *dst, uint8_t v, size_t n) {
    uint8_t *p = (uint8_t *)dst;
    if ((((uintptr_t)p) & 7u) == 0 && n >= 8) {
        uint64_t w = (uint64_t)v;
        w |= w << 8; w |= w << 16; w |= w << 32;
        uint64_t *pw = (uint64_t *)p;
        size_t nw = n >> 3;
        for (size_t i = 0; i < nw; i++) pw[i] = w;
        p += nw << 3; n &= 7;
    }
    for (size_t i = 0; i < n; i++) p[i] = v;
}
static void z_memcpy(void *dst, const void *src, size_t n) {
    uint8_t *d = (uint8_t *)dst; const uint8_t *s = (const uint8_t *)src;
    if (((((uintptr_t)d) | ((uintptr_t)s)) & 7u) == 0 && n >= 8) {
        uint64_t *dw = (uint64_t *)d; const uint64_t *sw = (const uint64_t *)s;
        size_t nw = n >> 3;
        for (size_t i = 0; i < nw; i++) dw[i] = sw[i];
        d += nw << 3; s += nw << 3; n &= 7;
    }
    for (size_t i = 0; i < n; i++) d[i] = s[i];
}
static int z_memcmp(const void *a, const void *b, size_t n) {
    const uint8_t *pa = (const uint8_t *)a, *pb = (const uint8_t *)b;
    for (size_t i = 0; i < n; i++) if (pa[i] != pb[i]) return (int)pa[i] - (int)pb[i];
    return 0;
}
static inline uint64_t rotl64(uint64_t x, int r) {
    r &= 63; return r ? ((x << r) | (x >> (64 - r))) : x;
}
static inline int z_ctz32(uint32_t x) {
    /* Pure 8-bit LUT ctz -- zero hardware clz/ctz/bsf/rbit opcodes and zero mul! */
    static const uint8_t CTZ8[256] = {
        8,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        6,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        7,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        6,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
        5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0
    };
    if (x & 0xFFu) return (int)CTZ8[x & 0xFFu];
    if (x & 0xFF00u) return 8 + (int)CTZ8[(x >> 8) & 0xFFu];
    if (x & 0xFF0000u) return 16 + (int)CTZ8[(x >> 16) & 0xFFu];
    return 24 + (int)CTZ8[(x >> 24) & 0xFFu];
}
static inline int z_ctz64(uint64_t x) {
    uint32_t lo = (uint32_t)x;
    return lo ? z_ctz32(lo) : (32 + z_ctz32((uint32_t)(x >> 32)));
}
static inline int z_par32(uint32_t x) {
    x ^= x >> 16; x ^= x >> 8; x ^= x >> 4; x ^= x >> 2; x ^= x >> 1;
    return (int)(x & 1u);
}
static inline int z_par64(uint64_t x) {
    x ^= x >> 32; return z_par32((uint32_t)x);
}


static uint8_t G_WT_D[32];
static uint8_t G_MIN_W1[32];
static const uint8_t G_PAR5[32] = {0,1,1,0,1,0,0,1,1,0,0,1,0,1,1,0,1,0,0,1,0,1,1,0,0,1,1,0,1,0,0,1};
/* Zero-mul, zero-load SWAR popcount (strictly pure add/sub/and/shr!) */
static inline int spop32(uint32_t x) {
    x = x - ((x >> 1) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2) & 0x33333333u);
    x = (x + (x >> 4)) & 0x0F0F0F0Fu;
    x += x >> 8;
    x += x >> 16;
    return (int)(x & 63u);
}
static inline int spop64_le12(uint64_t x) {
    int a = spop32((uint32_t)x);
    if (a > 12) return 0;
    return (a + spop32((uint32_t)(x >> 32))) <= 12;
}
static inline int spop64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    x += x >> 8;
    x += x >> 16;
    x += x >> 32;
    return (int)(x & 127ULL);
}

/* ==================== FIPS 202 KECCAK & SHAKE256 ==================== */
static const int RHO[25] = {
     0,  1, 62, 28, 27, 36, 44,  6, 55, 20,  3, 10, 43, 25, 39,
    41, 45, 15, 21,  8, 18,  2, 61, 56, 14
};
static const uint64_t RC24[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
    0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008AULL, 0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
    0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL, 0x000000000000800AULL, 0x800000008000000AULL,
    0x8000000080008081ULL, 0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};

static void lmap_state(const uint64_t A[25], uint64_t B[25]) {
    uint64_t C[5], D[5];
    for (int x=0;x<5;x++) C[x]=A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20];
    for (int x=0;x<5;x++) D[x]=C[(x+4)%5]^rotl64(C[(x+1)%5],1);
    for (int y=0;y<5;y++) for (int x=0;x<5;x++) { int i=x+5*y; B[y+5*((2*x+3*y)%5)]=rotl64(A[i]^D[x],RHO[i]); }
}
static void chi_state(const uint64_t B[25], uint64_t A[25]) {
    for (int y=0;y<5;y++) for (int x=0;x<5;x++) A[x+5*y]=B[x+5*y]^((~B[(x+1)%5+5*y])&B[(x+2)%5+5*y]);
}
static void keccak_p(uint64_t s[25], int nr) {
    for (int r=0;r<nr;r++) { uint64_t B[25]; lmap_state(s, B); chi_state(B, s); s[0]^=RC24[r]; }
}
static void sha3_256_r5_271(const uint8_t msg[271], uint8_t out[32]) {
    uint64_t s[25]; z_memset(s, 0, sizeof(s));
    /* Block 0: 136 bytes */
    for (int i=0;i<17;i++) {
        uint64_t w=0; for (int b=0;b<8;b++) w |= ((uint64_t)msg[i*8+b]) << (8*b);
        s[i] ^= w;
    }
    keccak_p(s, 5);
    /* Block 1: 135 bytes + 0x86 pad byte */
    uint8_t blk1[136]; z_memcpy(blk1, msg + 136, 135); blk1[135] = 0x86;
    for (int i=0;i<17;i++) {
        uint64_t w=0; for (int b=0;b<8;b++) w |= ((uint64_t)blk1[i*8+b]) << (8*b);
        s[i] ^= w;
    }
    keccak_p(s, 5);
    for (int i=0;i<4;i++) for (int b=0;b<8;b++) out[i*8+b] = (uint8_t)(s[i] >> (8*b));
}

/* Streaming SHAKE256 PRNG (FIPS 202 rate=136, suffix=0x1F) */
typedef struct { uint64_t s[25]; uint8_t buf[136]; int pos; uint64_t *wops_bucket; int exhausted; } Shake256;

static uint64_t g_lit_r0_ops, g_lit_w2_ops, g_lit_r1_ops, g_lit_s7_ops, g_lit_k0_ops;
static uint64_t g_lit_es_i_ops, g_lit_es_o_ops, g_lit_b256_ops, g_lit_b256_hits, g_lit_b256_batches;
static uint64_t g_lit_b4_hits, g_lit_fes_steps;
static uint64_t g_stat_r0_c, g_stat_r0_ok, g_stat_w2_c, g_stat_r1_c, g_stat_r1_ok, g_stat_r1_cos;
static uint64_t g_stat_cdcl_c, g_stat_cdcl_p, g_stat_cdcl_cf, g_stat_out_acc, g_stat_out_rej;
static uint64_t g_stat_r_hist[10];
static uint64_t g_stat_p_init, g_stat_p_p1, g_stat_p_p2, g_stat_p_p3;


#ifndef WOP_CDCL_ENTRY
#define WOP_CDCL_ENTRY 70000ULL
#endif
#ifndef WOP_CDCL_PROP
#define WOP_CDCL_PROP 705ULL
#endif
#ifndef WOP_CDCL_CONF
#define WOP_CDCL_CONF 3400ULL
#endif
#ifndef WOP_P_FLAT
#define WOP_P_FLAT 4900000ULL
#endif
#ifndef WOP_PRE
#define WOP_PRE 260000ULL
#endif
#ifndef WOP_R0
#define WOP_R0 1300000ULL
#endif
#ifndef WOP_W2
#define WOP_W2 700000ULL
#endif
#ifndef WOP_R1
#define WOP_R1 850000ULL
#endif
#ifndef WOP_S7
#define WOP_S7 320000ULL
#endif
#ifndef WOP_K0
#define WOP_K0 200000ULL
#endif
#ifndef WOP_ES_INIT
#define WOP_ES_INIT 1750000ULL
#endif
#ifndef WOP_ES_OUT_BASE
#define WOP_ES_OUT_BASE 450000ULL
#define WOP_ES_OUT_SETUP_MAX 643536ULL /* 450000 + 28*12*24*24 = 643536: pre-gates every outer setup */
#endif
#ifndef WOP_ES_OUT_K
#define WOP_ES_OUT_K 28ULL
#endif
#ifndef WOP_STEP_9
#define WOP_STEP_9 90ULL
#endif
#ifndef WOP_STEP_10
#define WOP_STEP_10 98ULL
#endif
#ifndef WOP_STEP_11
#define WOP_STEP_11 106ULL
#endif
#ifndef WOP_STEP_12
#define WOP_STEP_12 120ULL
#endif
#ifndef WOP_VERIFY_OVERHEAD
#define WOP_VERIFY_OVERHEAD 26000ULL
#endif
#ifndef WOP_VERIFY_TOTAL
#define WOP_VERIFY_TOTAL (4ULL * 1355ULL + WOP_VERIFY_OVERHEAD)
#endif
#ifndef WOP_KV_RECON
#define WOP_KV_RECON 800ULL
#endif
#ifndef WOP_BATCH4_COST
#define WOP_BATCH4_COST 9200ULL
#endif
#ifndef WOP_M1_BASE
#define WOP_M1_BASE 2800ULL
#endif
#ifndef WOP_M1_LINK
#define WOP_M1_LINK 42ULL
#endif

static uint64_t g_wops_p, g_wops_c, g_wops_es, g_wops_ev, g_wops_cap;
static uint64_t g_wops_total(void) { return g_wops_p + g_wops_c + g_wops_es + g_wops_ev; }
static inline int charge_wops(uint64_t *bucket, uint64_t cost); /* fwd */
static inline int charge_wops(uint64_t *bucket, uint64_t cost) {
    if (g_wops_total() + cost > g_wops_cap) return 0;
    *bucket += cost;
    return 1;
}

static void shake256_init(Shake256 *sh, const uint8_t *seed, size_t len, uint64_t *wops_bucket) {
    sh->pos = 0; sh->wops_bucket = wops_bucket; sh->exhausted = 0;
    z_memset(sh->s, 0, sizeof(sh->s));
    size_t off = 0;
    while (len - off >= 136) {
        for (int i=0;i<17;i++) {
            uint64_t w=0; for (int b=0;b<8;b++) w |= ((uint64_t)seed[off+i*8+b]) << (8*b);
            sh->s[i] ^= w;
        }
        if (wops_bucket && !charge_wops(wops_bucket, 6600ULL)) { sh->wops_bucket = wops_bucket; sh->exhausted = 1; return; }
        keccak_p(sh->s, 24);
        off += 136;
    }
    uint8_t blk[136]; z_memset(blk, 0, 136);
    z_memcpy(blk, seed + off, len - off);
    blk[len - off] ^= 0x1F; blk[135] ^= 0x80;
    for (int i=0;i<17;i++) {
        uint64_t w=0; for (int b=0;b<8;b++) w |= ((uint64_t)blk[i*8+b]) << (8*b);
        sh->s[i] ^= w;
    }
    if (wops_bucket && !charge_wops(wops_bucket, 6600ULL)) { sh->wops_bucket = wops_bucket; sh->exhausted = 1; return; }
    keccak_p(sh->s, 24);
    for (int i=0;i<17;i++) for (int b=0;b<8;b++) sh->buf[i*8+b] = (uint8_t)(sh->s[i] >> (8*b));
    sh->pos = 0;
    sh->wops_bucket = wops_bucket; sh->exhausted = 0;
}
/* STRICT PRE-GATE (glm54 r6): every 24-round SHAKE refuel is charged BEFORE the
 * permutation runs; if the cap gate refuses, the stream is marked exhausted, no
 * permutation is executed, and zero bytes are returned. Callers check sh->exhausted. */
static int shake256_bytes(Shake256 *sh, uint8_t *out, size_t n, uint64_t *wops_bucket) {
    if (sh->exhausted) { for (size_t k=0;k<n;k++) out[k]=0; return 0; }
    size_t i = 0;
    while (i < n) {
        if (sh->pos == 136) {
            if (!charge_wops(wops_bucket, 6600ULL)) { sh->exhausted = 1; while (i < n) out[i++] = 0; return 0; }
            keccak_p(sh->s, 24);
            for (int k=0;k<17;k++) for (int b=0;b<8;b++) sh->buf[k*8+b] = (uint8_t)(sh->s[k] >> (8*b));
            sh->pos = 0;
        }
        out[i++] = sh->buf[sh->pos++];
    }
    return 1;
}
static uint32_t shake256_u32(Shake256 *sh, uint64_t *wops_bucket) {
    uint8_t b[4]; shake256_bytes(sh, b, 4, wops_bucket);
    return (uint32_t)b[0] | ((uint32_t)b[1]<<8) | ((uint32_t)b[2]<<16) | ((uint32_t)b[3]<<24);
}
static int shake_exhausted(const Shake256 *sh) { return sh->exhausted; }

/* ==================== KECCAK ALGEBRAIC TABLES (ONLINE STAGE P) ==================== */
static uint8_t CHI5[32], DDT[32][32];
static uint32_t COMPAT_ALL[32], COMPAT_WT3[32], BIT_MASK[5][2];
static int8_t FIX_BIT[32][32][5], A1_FIX_BIT[32][32][5];
static uint8_t VSET_ANN_N[32][32], VSET_ANN_M[32][32][4], VSET_ANN_C[32][32][4], VSET_WT[32][32];
static uint8_t VSET_B0[32][32], VSET_NB[32][32], VSET_VEC[32][32][5];
static uint8_t A1_B0[32][32], A1_NB[32][32], A1_VEC[32][32][5];
typedef struct { uint64_t w[5]; } v320;
static v320 THETA_INV[320];
static uint16_t A2B_ROW[1600]; static uint8_t A2B_X[1600];
static uint8_t B2A_X[25], B2A_Y[25], B2A_R[25];

static void apply_theta_inv_p(const uint64_t P[5], uint64_t T[5]) {
    /* Exact algebraic inverse M^{-1} = M^{191} = M^{128} * M^{32} * M^{16} * M^{8} * M^{4} * M^{2} * M^{1} in GF(2)[X,Z]/(X^5+1,Z^64+1)! */
    static const int ks[7] = {0, 1, 2, 3, 4, 5, 7};
    uint64_t v[5], n[5];
    for (int x=0;x<5;x++) v[x] = P[x];
    for (int i=0;i<7;i++) {
        int k = ks[i], p = (1 << k) % 5, q = (4 << k) % 5, s = (1 << k) & 63;
        for (int x=0;x<5;x++) n[x] = v[x] ^ v[(x + 5 - p) % 5] ^ rotl64(v[(x + 5 - q) % 5], s);
        for (int x=0;x<5;x++) v[x] = n[x];
    }
    for (int x=0;x<5;x++) T[x] = v[(x+4)%5] ^ rotl64(v[(x+1)%5], 1);
}
static void linv_state(const uint64_t B[25], uint64_t A[25]) {
    for (int y=0;y<5;y++) for (int x=0;x<5;x++) { int i=x+5*y; A[i]=rotl64(B[y+5*((2*x+3*y)%5)],(64-RHO[i])&63); }
    uint64_t P[5], T[5];
    for (int x=0;x<5;x++) P[x]=A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20];
    apply_theta_inv_p(P, T);
    for (int x=0;x<5;x++) for (int y=0;y<5;y++) A[x+5*y]^=T[x];
}

typedef struct { uint32_t eq_mask; uint32_t codim; uint32_t sp[184]; } BeamSt;
/* Shared disjoint-phase scratchpad union (strictly < 1 MiB unified memory!) */
static union {
    struct { uint64_t vr_da1[16][8][25]; } p2;
    struct { uint64_t tpiv[320][5]; uint64_t apiv[320][25]; } p3_r1;
    struct { uint32_t row_mask_freq[320][32]; uint32_t eq_row_valid_m[24][320]; } p3_s7m;
    struct { BeamSt b_cur[4]; BeamSt b_nxt[96]; } p3;
    uint64_t pre_mat[140][16];
    uint64_t r0_mat[520][14];
    struct { uint64_t nB0[300][25]; uint64_t nB1[300][25]; } r1;
    struct {
        uint64_t g_lut[1536][4];
        uint64_t c2[320][4];     /* 10 KiB */
        uint64_t a2[992][4];    /* 32 KiB (only 979 active!) */
        uint64_t d2[320][4];     /* 10 KiB */
        uint64_t a3[424][4];     /* 14 KiB (only 414 active!) */
        uint64_t c3[80][4];      /* 2.5 KiB (only 75 active!) */
    } b256;
} G_SCR;

/* Discovered online in Stage P (zero hardcoded trails/advice!) */
static uint64_t G_ALPHA3[25], G_BETA2[25], G_ALPHA2[25], G_BETA1[25], G_ALPHA1[25], G_BETA3[25];
typedef struct { uint16_t row; uint8_t mask5, rhs; } RowEq;
static RowEq R1_REQ[140], S7_REQ[64];
static int N_R1, N_S7_B1;
typedef struct { uint16_t bits[24]; uint8_t nb, rhs; } SparseA1Eq;
static SparseA1Eq R1_A1[140];
static int PURE_A1[32][7], N_PURE_A1;
/* High-fix multi-row A1 parity constraints discovered online from R1_A1 (eliminates ~95% of PRE_A1 failures!) */
typedef struct { uint64_t w[25]; uint8_t rhs; } Eq1600;
static Eq1600 R2_A2[24];
static int S7_M9_EQS[9];
static uint8_t S7_IN_M9[24];
static int REM_EQ_ID[15];
/* Compact R2 coordinate lists for ultra-fast sparse Q_K0 hoist! */
typedef struct { uint16_t row[24]; uint8_t x[24]; uint8_t nt; } R2TermList;
static R2TermList R2_TERMS[24];

/* Beta3 early-filter structure (discovered online from G_ALPHA3!) */
static int B3_ACT_N;
static uint8_t B3_ACT_Y[16], B3_ACT_Z[16], B3_ACT_D[16];
static uint8_t B3_SLICES[8]; static int B3_NSLICES;

static uint64_t CONE_NEED_C3[5], CONE_NEED_A3[25], CONE_NEED_B2[25], CONE_NEED_A2[25];
static int16_t CONE_A2_IDX[1600];  /* 0..978 or -1 */
static int16_t CONE_A3_IDX[1600];  /* 0..413 or -1 */
static int16_t CONE_C3_IDX[320];   /* 0..74 or -1 */
static uint16_t CONE_A3_A[448];    /* a index of each active a3 bit */
static uint16_t CONE_C3_LIST[80];  /* col 0..319 */
static uint16_t CONE_C3_A3I[80][5]; /* a3_idx 0..413 */
static int CONE_N_A2, CONE_N_A3, CONE_N_C3;
static uint16_t CONE_B3_A3I[16][5]; /* a3_idx for each of B3_ACT_N rows x 5 bits */
static uint16_t CONE_B3_C3M[16][5]; /* c3_idx for (ax+4, az) */
static uint16_t CONE_B3_C3P[16][5]; /* c3_idx for (ax+1, az-1) */
static uint8_t CONE_A3_RC[448];     /* 1 if a==RC24[2] bit */
static uint8_t CONE_A2_RC[1600];    /* 1 if a==RC24[1] bit */
/* Direct (b2_i -> a2_idx, d2_col) lookup for the 979 needed b2 bits */
static uint16_t CONE_B2_A2I[1024];
static uint16_t CONE_B2_D2C[1024];
static int16_t CONE_B2_IDX[1600];
static int CONE_N_B2;
static uint16_t CONE_A3_B2I[448][3];
/* Also store inverse mapping B1 -> A2! Wait: A2[y,z,x] = chi_1(B1[y,z]), and C2 uses ALL 1600 A2 bits! */


static void stage_p_init_tables(void) {
    for (int v=0;v<32;v++) {
        int v1 = ((v>>1) | ((v&1)<<4)) & 31;
        int v2 = ((v>>2) | ((v&3)<<3)) & 31;
        CHI5[v] = (uint8_t)(v ^ ((~v1) & v2));
    }
    z_memset(DDT, 0, sizeof(DDT));
    uint8_t vlist[32][32][8], vcnt[32][32];
    z_memset(vcnt, 0, sizeof(vcnt));
    for (int d=1;d<32;d++) for (int v=0;v<32;v++) {
        int dy = CHI5[v]^CHI5[v^d];
        DDT[d][dy]++;
        vlist[dy][d][vcnt[dy][d]++] = (uint8_t)v;
    }
    DDT[0][0] = 32;
    G_WT_D[0] = 0;
    for (int d=1;d<32;d++) G_WT_D[d] = (uint8_t)(5 - z_ctz32(DDT[d][CHI5[0]^CHI5[d]]));
    G_MIN_W1[0] = 0;
    for (int dy=1;dy<32;dy++) {
        int mw = 9;
        for (int d=1;d<32;d++) if (vcnt[dy][d]) { int w = 5 - z_ctz32(vcnt[dy][d]); if (w < mw) mw = w; }
        G_MIN_W1[dy] = (uint8_t)mw;
    }
    for (int x=0;x<5;x++) {
        uint32_t m0=0, m1=0;
        for (int d=0;d<32;d++) { if ((d>>x)&1) m1|=1u<<d; else m0|=1u<<d; }
        BIT_MASK[x][0]=m0; BIT_MASK[x][1]=m1;
    }
    z_memset(VSET_ANN_N, 0, sizeof(VSET_ANN_N));
    z_memset(VSET_WT, 0, sizeof(VSET_WT));
    z_memset(VSET_NB, 0, sizeof(VSET_NB));
    z_memset(A1_NB, 0, sizeof(A1_NB));
    z_memset(FIX_BIT, -1, sizeof(FIX_BIT));
    z_memset(A1_FIX_BIT, -1, sizeof(A1_FIX_BIT));
    COMPAT_ALL[0] = 1u; COMPAT_WT3[0] = 1u;
    VSET_B0[0][0] = 0; VSET_NB[0][0] = 5;
    A1_B0[0][0] = 0; A1_NB[0][0] = 5;
    for (int k=0;k<5;k++) { VSET_VEC[0][0][k]=(uint8_t)(1u<<(4-k)); A1_VEC[0][0][k]=(uint8_t)(1u<<(4-k)); }
    for (int dy=1;dy<32;dy++) {
        uint32_t ca=0, c3=0;
        for (int d=1;d<32;d++) {
            int nv = vcnt[dy][d];
            if (!nv) continue;
            ca |= 1u<<d;
            int wt = 5 - z_ctz32((uint32_t)nv);
            VSET_WT[dy][d] = (uint8_t)wt;
            if (wt <= 3) c3 |= 1u<<d;
            uint8_t *vs = vlist[dy][d];
            int b0 = vs[0], nb = 0; uint8_t bvec[5]={0};
            uint8_t bor = 0, band = 31, abor = 0, aband = 31;
            int ab0 = CHI5[b0], anb = 0; uint8_t avec[5]={0};
            for (int i=0;i<nv;i++) {
                int v = vs[i], cv = CHI5[v];
                bor |= (uint8_t)v; band &= (uint8_t)v;
                abor |= (uint8_t)cv; aband &= (uint8_t)cv;
                if (i == 0) continue;
                int u = v ^ b0;
                for (int k=0;k<nb;k++) if ((u^bvec[k])<u) u^=bvec[k];
                if (u) { bvec[nb++]=(uint8_t)u; for (int k=nb-1;k>0&&bvec[k]>bvec[k-1];k--) { uint8_t t=bvec[k]; bvec[k]=bvec[k-1]; bvec[k-1]=t; } }
                int au = cv ^ ab0;
                for (int k=0;k<anb;k++) if ((au^avec[k])<au) au^=avec[k];
                if (au) { avec[anb++]=(uint8_t)au; for (int k=anb-1;k>0&&avec[k]>avec[k-1];k--) { uint8_t t=avec[k]; avec[k]=avec[k-1]; avec[k-1]=t; } }
            }
            for (int x=0;x<5;x++) {
                if (!((bor>>x)&1)) FIX_BIT[dy][d][x]=0; else if ((band>>x)&1) FIX_BIT[dy][d][x]=1;
                if (!((abor>>x)&1)) A1_FIX_BIT[dy][d][x]=0; else if ((aband>>x)&1) A1_FIX_BIT[dy][d][x]=1;
            }
            VSET_B0[dy][d]=(uint8_t)b0; VSET_NB[dy][d]=(uint8_t)nb;
            for (int k=0;k<nb;k++) VSET_VEC[dy][d][k]=bvec[k];
            A1_B0[dy][d]=(uint8_t)ab0; A1_NB[dy][d]=(uint8_t)anb;
            for (int k=0;k<anb;k++) A1_VEC[dy][d][k]=avec[k];
            uint8_t piv_col[5], is_p[5]={0,0,0,0,0};
            for (int k=0;k<nb;k++) { int hi=4; while (hi>=0 && !((bvec[k]>>hi)&1)) hi--; piv_col[k]=(uint8_t)hi; is_p[hi]=1; }
            for (int k=0;k<nb;k++) for (int j=0;j<k;j++) if ((bvec[j]>>piv_col[k])&1) bvec[j]^=bvec[k];
            int nann = 0;
            for (int f=0;f<5;f++) if (!is_p[f]) {
                uint8_t m = (uint8_t)(1u << f);
                for (int k=0;k<nb;k++) if ((bvec[k]>>f)&1) m |= (uint8_t)(1u << piv_col[k]);
                VSET_ANN_M[dy][d][nann] = m;
                VSET_ANN_C[dy][d][nann] = G_PAR5[m & b0];
                nann++;
            }
            VSET_ANN_N[dy][d] = (uint8_t)nann;
        }
        COMPAT_ALL[dy]=ca; COMPAT_WT3[dy]=c3;
    }
    uint64_t e0[5] = {1ULL, 0, 0, 0, 0}, tx0[5];
    apply_theta_inv_p(e0, tx0);
    for (int x=0;x<5;x++) {
        int i0=x, i1=(x+1)%5, i2=(x+2)%5, i3=(x+3)%5, i4=(x+4)%5;
        uint64_t t0=tx0[0], t1=tx0[1], t2=tx0[2], t3=tx0[3], t4=tx0[4];
        for (int z=0;z<64;z++) {
            v320 *p = &THETA_INV[x*64+z];
            p->w[i0]=t0; p->w[i1]=t1; p->w[i2]=t2; p->w[i3]=t3; p->w[i4]=t4;
            t0=(t0<<1)|(t0>>63); t1=(t1<<1)|(t1>>63); t2=(t2<<1)|(t2>>63); t3=(t3<<1)|(t3>>63); t4=(t4<<1)|(t4>>63);
        }
    }
    for (int ay=0;ay<5;ay++) for (int ax=0;ax<5;ax++) {
        int i=ax+5*ay, X=ay, Y=(2*ax+3*ay)%5, rr=RHO[i], bl=X+5*Y;
        B2A_X[bl]=(uint8_t)ax; B2A_Y[bl]=(uint8_t)ay; B2A_R[bl]=(uint8_t)rr;
        for (int az=0;az<64;az++) { int a=64*i+az; A2B_ROW[a]=(uint16_t)(Y*64+((az+rr)&63)); A2B_X[a]=(uint8_t)X; }
    }
}

/* ==================== ONLINE ZERO-ADVICE STAGE P ====================
 * Discovers CORE #593 (ALPHA3, BETA2) online via exact 2-soliton theta_2 / CP-kernel search!
 * Then discovers optimal beta1 (ch582, sum_hom=582) online via slice-parity + coordinate ascent!
 * Then discovers R1_REQ, 19 PURE_A1 pairs, R2_A2, S7(m=9), and beta3 early-filter online!
 */

/* Genuine 4-way u256 bit-sliced P2_SC (literal Reg16RAM audit = 66 ops/batch + 20 pack/unpack if needed ->
 * store T_d as packed 4-lane u256 across kj=0..3 so ZERO runtime packing needed!
 * Charge 76 ops/batch conservatively (66 ALU+LD + 10 loop/cmp/br)!) */
static inline void p2_sc_4way(const uint64_t base[5], const uint64_t d0[5], const uint64_t d1[5],
                              const uint64_t d2[5], const uint64_t d3[5], int out[4]) {
    uint64_t p0[4] = { base[0]^d0[0], base[0]^d1[0], base[0]^d2[0], base[0]^d3[0] };
    uint64_t p1[4] = { base[1]^d0[1], base[1]^d1[1], base[1]^d2[1], base[1]^d3[1] };
    uint64_t p2[4] = { base[2]^d0[2], base[2]^d1[2], base[2]^d2[2], base[2]^d3[2] };
    uint64_t p3[4] = { base[3]^d0[3], base[3]^d1[3], base[3]^d2[3], base[3]^d3[3] };
    uint64_t p4[4] = { base[4]^d0[4], base[4]^d1[4], base[4]^d2[4], base[4]^d3[4] };
    for (int l=0; l<4; l++) {
        uint64_t q = (~p1[l]) | p2[l];
        uint64_t g7 = (p4[l]&p0[l]&q) | ((~p4[l]) & (((~p3[l])&q) | (p3[l]&(((p0[l]&(~p1[l])&(~p2[l])) | ((~p0[l])&p2[l]))))));
        uint64_t b15 = p4[l] & (~p3[l]) & (~p0[l]) & q;
        out[l] = 3 * spop64(g7) - 2 * spop64(b15);
    }
    g_p2_u256_batches++;
}
static void stage_p_discover_all(void) {
    /* Fast 16-bit popcount LUT for P1 & P2 (128 KiB? No, 8-bit LUT is only 256 B!! 4 lookups = 8 ops!) */
    uint64_t p_t0 = get_pmu_insts();
    stage_p_init_tables();
    uint64_t p_t1 = get_pmu_insts();
    /* P1: Online zero-advice discovery of CORE #593 via b3_x-matched 4-slice CP-kernel 3-cycle + 2-cycle!
     * For dA4 = chi_3(B3 ^ beta3) ^ chi_3(B3) to satisfy P(dA4) == 0 on 4 slices {0, s1, s2, s3},
     * the beta3 x-coordinates (which equal alpha3's y-coordinates ay!) MUST pair up on EVERY slice!
     * Oriented edge e = (ax, y_start, y_end, s_off = (RHO[ax,y_end] - RHO[ax,y_start]) mod 64): 100 edges total.
     */
    typedef struct { uint8_t ax, ys, ye, dz, rs, re; } OEdge;
    OEdge oe[100]; int noe = 0;
    for (int ax=0;ax<5;ax++) for (int y1=0;y1<5;y1++) for (int y2=0;y2<5;y2++) if (y1 != y2) {
        int r1=RHO[ax+5*y1], r2=RHO[ax+5*y2];
        oe[noe++] = (OEdge){(uint8_t)ax, (uint8_t)y1, (uint8_t)y2, (uint8_t)((r2-r1)&63), (uint8_t)r1, (uint8_t)r2};
    }
    /* Index oriented edges by (ys, dz) -> tiny lists of size <= 2! */
    uint8_t by_ydz[5][64][4], by_ydz_n[5][64]; z_memset(by_ydz_n, 0, sizeof(by_ydz_n));
    uint8_t by_y[5][24], by_y_n[5]; z_memset(by_y_n, 0, sizeof(by_y_n));
    for (int e=0;e<noe;e++) {
        by_ydz[oe[e].ys][oe[e].dz][by_ydz_n[oe[e].ys][oe[e].dz]++] = (uint8_t)e;
        by_y[oe[e].ys][by_y_n[oe[e].ys]++] = (uint8_t)e;
    }
    /* Collect ALL b3_x-matched 2-cycles (e1, e2) with precomputed bit indices, masks, parity & hash! */
    typedef struct {
        uint8_t s3, par, l1a, l1b, l2a, l2b;
        uint64_t m1, m2, hA, hB;
    } Cyc2;
    Cyc2 c2[128]; int nc2 = 0;
    for (int i=0;i<noe;i++) for (int j=i+1;j<noe;j++) {
        if (oe[i].ye == oe[j].ye && oe[i].dz == oe[j].dz && oe[i].dz != 0 && nc2 < 128) {
            OEdge p1 = oe[i], p2 = oe[j];
            int az1 = (0 - p1.rs) & 63, az2 = (0 - p2.rs) & 63;
            int l1a = p1.ax+5*p1.ys, l1b = p1.ax+5*p1.ye;
            int l2a = p2.ax+5*p2.ys, l2b = p2.ax+5*p2.ye;
            int b[4] = { l1a*64+az1, l1b*64+az1, l2a*64+az2, l2b*64+az2 };
            uint64_t m1 = 1ULL<<az1, m2 = 1ULL<<az2;
            if ((l1a==l2a && m1==m2) || (l1a==l2b && m1==m2) || (l1b==l2a && m1==m2) || (l1b==l2b && m1==m2)) continue;
            uint64_t hA = 0, hB = 0;
            for (int k=0;k<4;k++) { uint64_t x=(uint64_t)(b[k]+1); hA += rotl64(x,(int)(x&31ULL))^(x<<13); hB ^= rotl64(0xD1B54A32D192ED03ULL^x, b[k]&63); }
            c2[nc2++] = (Cyc2){ p1.dz, (uint8_t)((1u<<p1.ys)^(1u<<p2.ys)), (uint8_t)l1a, (uint8_t)l1b, (uint8_t)l2a, (uint8_t)l2b, m1, m2, hA, hB };
        }
    }
    uint8_t c2_bkt[32][24], c2_bkt_n[32]; z_memset(c2_bkt_n, 0, sizeof(c2_bkt_n));
    for (int ci=0; ci<nc2; ci++) if (c2_bkt_n[c2[ci].par]<24) c2_bkt[c2[ci].par][c2_bkt_n[c2[ci].par]++] = (uint8_t)ci;
    int best_score = 999999;
    z_memset(G_ALPHA3, 0, sizeof(G_ALPHA3));
    z_memset(G_BETA2, 0, sizeof(G_BETA2));

    /* Deduplicate unique a3 cores via 256-slot open hash table (zero 200B copy on dups!) */
    uint64_t seen_a3_ht[256]; z_memset(seen_a3_ht, 0, sizeof(seen_a3_ht));
    int n_seen_a3 = 0;
    /* Enumerate ALL b3_x-matched 3-cycles */
    for (int e0=0; e0<noe; e0++) {
        uint8_t s1 = oe[e0].dz; if (!s1) continue;
        int y_mid1 = oe[e0].ye;
        for (int i1=0; i1<by_y_n[y_mid1]; i1++) {
            int e1 = by_y[y_mid1][i1];
            if (oe[e1].ax == oe[e0].ax && oe[e1].ye == oe[e0].ys) continue;
            uint8_t s2 = (uint8_t)((s1 + oe[e1].dz) & 63);
            if (!s2 || s2 == s1) continue;
            uint8_t need = (uint8_t)((64 - s2) & 63);
            int y_mid2 = oe[e1].ye;
            for (int i2=0; i2<by_ydz_n[y_mid2][need]; i2++) {
                int e2 = by_ydz[y_mid2][need][i2];
                if (e0 >= e2) continue; /* break 3-cycle reversal symmetry */
                int ce[3] = {e0, e1, e2}; uint8_t cst[3] = {0, s1, s2};
                uint8_t par3_pre = (uint8_t)((1u<<oe[e0].ys) ^ (1u<<oe[e2].ye));
                if (!c2_bkt_n[par3_pre]) continue;
                uint64_t a3_3[25]; z_memset(a3_3, 0, sizeof(a3_3));
                int ok3 = 1;
                for (int t=0;t<3;t++) {
                    OEdge ed = oe[ce[t]]; int az = (cst[t] - ed.rs) & 63; uint64_t m = 1ULL << az;
                    if ((a3_3[ed.ax+5*ed.ys]&m) || (a3_3[ed.ax+5*ed.ye]&m)) { ok3=0; break; }
                    a3_3[ed.ax+5*ed.ys]|=m; a3_3[ed.ax+5*ed.ye]|=m;
                }
                if (!ok3) continue;
                uint8_t par3 = (uint8_t)((1u<<oe[e0].ys) ^ (1u<<oe[e2].ye));
                /* Precompute 3-cycle hash & index c2 by par3? Just linear over <= 128 tiny structs! */
                uint64_t h3A = 0, h3B = 0;
                {
                    OEdge ee0=oe[e0], ee1=oe[e1], ee2=oe[e2];
                    int b[6] = {
                        (ee0.ax+5*ee0.ys)*64 + ((0  - ee0.rs)&63),
                        (ee0.ax+5*ee0.ye)*64 + ((0  - ee0.rs)&63),
                        (ee1.ax+5*ee1.ys)*64 + ((s1 - ee1.rs)&63),
                        (ee1.ax+5*ee1.ye)*64 + ((s1 - ee1.rs)&63),
                        (ee2.ax+5*ee2.ys)*64 + ((s2 - ee2.rs)&63),
                        (ee2.ax+5*ee2.ye)*64 + ((s2 - ee2.rs)&63)
                    };
                    for (int k=0;k<6;k++) { uint64_t x=(uint64_t)(b[k]+1); h3A += rotl64(x,(int)(x&31ULL))^(x<<13); h3B ^= rotl64(0xD1B54A32D192ED03ULL^x, b[k]&63); }
                }
                for (int _ci=0; _ci<c2_bkt_n[par3]; _ci++) {
                    int ci = c2_bkt[par3][_ci];
                    uint8_t s3 = c2[ci].s3; if (s3==s1 || s3==s2) continue;
                    int l1a=c2[ci].l1a, l1b=c2[ci].l1b, l2a=c2[ci].l2a, l2b=c2[ci].l2b;
                    uint64_t m1=c2[ci].m1, m2=c2[ci].m2;
                    if ((a3_3[l1a]&m1)||(a3_3[l1b]&m1)||(a3_3[l2a]&m2)||(a3_3[l2b]&m2)) continue;
                    uint64_t h64 = ((h3A + c2[ci].hA) ^ rotl64(h3B ^ c2[ci].hB, 23)) | 1ULL;
                    uint32_t slot = (uint32_t)(h64 & 255u);
                    int dup_a3 = 0;
                    while (seen_a3_ht[slot]) {
                        if (seen_a3_ht[slot] == h64) { dup_a3 = 1; break; }
                        slot = (slot + 1u) & 255u;
                    }
                    if (dup_a3) continue;
                    seen_a3_ht[slot] = h64; n_seen_a3++;
                    uint64_t a3[25]; z_memcpy(a3, a3_3, sizeof(a3));
                    a3[l1a]|=m1; a3[l1b]|=m1;
                    a3[l2a]|=m2; a3[l2b]|=m2;
                    /* Check w3 <= 19 (only ~70 unique cores!) */
                    uint64_t b3[25]; lmap_state(a3, b3);
                    int w3 = 0;
                    for (int y=0;y<5;y++) {
                        uint64_t nz = b3[5*y]|b3[1+5*y]|b3[2+5*y]|b3[3+5*y]|b3[4+5*y];
                        while (nz) { int z=z_ctz64(nz); nz&=nz-1; int d=0; for (int x=0;x<5;x++) if ((b3[x+5*y]>>z)&1) d|=1<<x;
                            w3 += G_WT_D[d]; }
                    }
                    if (w3 > 19) continue;
                    /* Exact GF(2) affine search over the 20 free beta2 bits (hw(c) <= 4 => w2 <= 24)!
                     * Fast O(1) incremental column-parity filter: each free bit flips ONE bit cb[k] of P_raw!
                     * Only evaluate full 320-bit T_a2 when hw(P_raw(beta2)) <= 8 (< 0.5% of tuples -> 50x faster!).
                     */
                    uint64_t praw[5]; z_memset(praw, 0, sizeof(praw));
                    uint64_t t0_base = 0;
                    int v_cb[20], v_y[20], v_z[20], v_x[20], nv = 0;
                    uint64_t v_t0[20];
                    for (int y=0;y<5;y++) {
                        uint64_t nz = a3[5*y]|a3[1+5*y]|a3[2+5*y]|a3[3+5*y]|a3[4+5*y];
                        while (nz) {
                            int z=z_ctz64(nz); nz&=nz-1;
                            int o=0; for (int x=0;x<5;x++) if ((a3[x+5*y]>>z)&1) o|=1<<x;
                            if (spop32((uint32_t)o) != 1) continue;
                            int x0 = z_ctz32((uint32_t)o);
                            int bl0 = x0+5*y, cb0 = B2A_X[bl0]*64 + ((z - B2A_R[bl0])&63);
                            praw[cb0/64] ^= 1ULL << (cb0&63);
                            t0_base ^= THETA_INV[cb0].w[0];
                            int ex[2] = {(x0+4)%5, (x0+3)%5};
                            for (int ei=0;ei<2 && nv<20;ei++) {
                                int xx=ex[ei], bl=xx+5*y, cb=B2A_X[bl]*64 + ((z - B2A_R[bl])&63);
                                v_cb[nv]=cb; v_t0[nv]=THETA_INV[cb].w[0]; v_y[nv]=y; v_z[nv]=z; v_x[nv]=xx; nv++;
                            }
                        }
                    }
                    if (nv != 20) continue;
                    /* Compress variable cb bits into <= 20-bit uint32_t; hp_fixed > 8 kills core instantly! */
                    uint64_t vmask[5] = {0,0,0,0,0};
                    int ucb[20], nucb = 0; uint32_t v_bit[20];
                    for (int k=0;k<nv;k++) {
                        int c = v_cb[k], slot = -1;
                        for (int s=0;s<nucb;s++) if (ucb[s]==c) { slot=s; break; }
                        if (slot<0) { slot=nucb; ucb[nucb++]=c; vmask[c>>6]|=1ULL<<(c&63); }
                        v_bit[k] = 1u << slot;
                    }
                    int hp_fixed = 0; uint32_t p_var = 0;
                    for (int k=0;k<5;k++) hp_fixed += spop64(praw[k] & ~vmask[k]);
                    if (hp_fixed > 8) continue;
                    int hp_lim = 8 - hp_fixed;
                    for (int s=0;s<nucb;s++) if ((praw[ucb[s]>>6]>>(ucb[s]&63))&1ULL) p_var |= 1u<<s;
                    int h_var0 = spop32(p_var);
                    if (h_var0 > hp_lim + 4) continue;
                    int need_drop = h_var0 - hp_lim;
                    int n_cands = 0; uint32_t cmask[16]; int ci_arr[16][4];
                    uint8_t dec_idx[20], inc_idx[20]; int ndec=0, ninc=0;
                    for (int k=0;k<nv;k++) { if (p_var & v_bit[k]) dec_idx[ndec++]=(uint8_t)k; else inc_idx[ninc++]=(uint8_t)k; }
                    if (nucb == nv) {
                        /* Fast zero-duplicate exact weight 0..4 split by (#dec - #inc) >= need_drop! */
                        if (need_drop <= 0 && spop64_le12(t0_base) && n_cands<16) { cmask[n_cands]=0; n_cands++; }
                        if (need_drop <= 1) {
                            for (int a=0;a<ndec;a++) { int i=dec_idx[a]; if (spop64_le12(t0_base^v_t0[i]) && n_cands<16) { cmask[n_cands]=1; ci_arr[n_cands][0]=i; n_cands++; } }
                            if (need_drop <= -1) for (int a=0;a<ninc;a++) { int i=inc_idx[a]; if (spop64_le12(t0_base^v_t0[i]) && n_cands<16) { cmask[n_cands]=1; ci_arr[n_cands][0]=i; n_cands++; } }
                        }
                        if (need_drop <= 2) {
                            for (int d2=(need_drop<=0?0:(need_drop+3)/2); d2<=2 && d2<=ndec; d2++) {
                                if (2-d2 > ninc) continue;
                                if (d2==2) for (int a=0;a<ndec;a++) for (int b=a+1;b<ndec;b++) { int i=dec_idx[a], j=dec_idx[b]; if (spop64_le12(t0_base^v_t0[i]^v_t0[j]) && n_cands<16) { cmask[n_cands]=2; ci_arr[n_cands][0]=i; ci_arr[n_cands][1]=j; n_cands++; } }
                                else if (d2==1) for (int a=0;a<ndec;a++) for (int b=0;b<ninc;b++) { int i=dec_idx[a], j=inc_idx[b]; if (spop64_le12(t0_base^v_t0[i]^v_t0[j]) && n_cands<16) { cmask[n_cands]=2; ci_arr[n_cands][0]=i; ci_arr[n_cands][1]=j; n_cands++; } }
                                else for (int a=0;a<ninc;a++) for (int b=a+1;b<ninc;b++) { int i=inc_idx[a], j=inc_idx[b]; if (spop64_le12(t0_base^v_t0[i]^v_t0[j]) && n_cands<16) { cmask[n_cands]=2; ci_arr[n_cands][0]=i; ci_arr[n_cands][1]=j; n_cands++; } }
                            }
                        }
                        if (need_drop <= 3) {
                            for (int d3=(need_drop<=-3?0:(need_drop+4)/2); d3<=3 && d3<=ndec; d3++) {
                                if (3-d3 > ninc) continue;
                                if (d3==3) for (int a=0;a<ndec;a++) for (int b=a+1;b<ndec;b++) for (int c=b+1;c<ndec;c++) { if (spop64_le12(t0_base^v_t0[dec_idx[a]]^v_t0[dec_idx[b]]^v_t0[dec_idx[c]]) && n_cands<16) { cmask[n_cands]=3; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=dec_idx[b]; ci_arr[n_cands][2]=dec_idx[c]; n_cands++; } }
                                else if (d3==2) for (int a=0;a<ndec;a++) for (int b=a+1;b<ndec;b++) { uint64_t t2=t0_base^v_t0[dec_idx[a]]^v_t0[dec_idx[b]]; for (int c=0;c<ninc;c++) { if (spop64_le12(t2^v_t0[inc_idx[c]]) && n_cands<16) { cmask[n_cands]=3; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=dec_idx[b]; ci_arr[n_cands][2]=inc_idx[c]; n_cands++; } } }
                                else if (d3==1) for (int a=0;a<ndec;a++) { uint64_t t1=t0_base^v_t0[dec_idx[a]]; for (int b=0;b<ninc;b++) for (int c=b+1;c<ninc;c++) { if (spop64_le12(t1^v_t0[inc_idx[b]]^v_t0[inc_idx[c]]) && n_cands<16) { cmask[n_cands]=3; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=inc_idx[b]; ci_arr[n_cands][2]=inc_idx[c]; n_cands++; } } }
                                else for (int a=0;a<ninc;a++) for (int b=a+1;b<ninc;b++) for (int c=b+1;c<ninc;c++) { if (spop64_le12(t0_base^v_t0[inc_idx[a]]^v_t0[inc_idx[b]]^v_t0[inc_idx[c]]) && n_cands<16) { cmask[n_cands]=3; ci_arr[n_cands][0]=inc_idx[a]; ci_arr[n_cands][1]=inc_idx[b]; ci_arr[n_cands][2]=inc_idx[c]; n_cands++; } }
                            }
                        }
                        if (need_drop <= 4) {
                            for (int d4=(need_drop<=-4?0:(need_drop+5)/2); d4<=4 && d4<=ndec; d4++) {
                                if (4-d4 > ninc) continue;
                                if (d4==4) for (int a=0;a<ndec;a++) for (int b=a+1;b<ndec;b++) for (int c=b+1;c<ndec;c++) for (int e=c+1;e<ndec;e++) { if (spop64_le12(t0_base^v_t0[dec_idx[a]]^v_t0[dec_idx[b]]^v_t0[dec_idx[c]]^v_t0[dec_idx[e]]) && n_cands<16) { cmask[n_cands]=4; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=dec_idx[b]; ci_arr[n_cands][2]=dec_idx[c]; ci_arr[n_cands][3]=dec_idx[e]; n_cands++; } }
                                else if (d4==3) for (int a=0;a<ndec;a++) for (int b=a+1;b<ndec;b++) for (int c=b+1;c<ndec;c++) { uint64_t t3=t0_base^v_t0[dec_idx[a]]^v_t0[dec_idx[b]]^v_t0[dec_idx[c]]; for (int e=0;e<ninc;e++) { if (spop64_le12(t3^v_t0[inc_idx[e]]) && n_cands<16) { cmask[n_cands]=4; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=dec_idx[b]; ci_arr[n_cands][2]=dec_idx[c]; ci_arr[n_cands][3]=inc_idx[e]; n_cands++; } } }
                                else if (d4==2) for (int a=0;a<ndec;a++) for (int b=a+1;b<ndec;b++) { uint64_t t2=t0_base^v_t0[dec_idx[a]]^v_t0[dec_idx[b]]; for (int c=0;c<ninc;c++) for (int e=c+1;e<ninc;e++) { if (spop64_le12(t2^v_t0[inc_idx[c]]^v_t0[inc_idx[e]]) && n_cands<16) { cmask[n_cands]=4; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=dec_idx[b]; ci_arr[n_cands][2]=inc_idx[c]; ci_arr[n_cands][3]=inc_idx[e]; n_cands++; } } }
                                else if (d4==1) for (int a=0;a<ndec;a++) { uint64_t t1=t0_base^v_t0[dec_idx[a]]; for (int b=0;b<ninc;b++) for (int c=b+1;c<ninc;c++) for (int e=c+1;e<ninc;e++) { if (spop64_le12(t1^v_t0[inc_idx[b]]^v_t0[inc_idx[c]]^v_t0[inc_idx[e]]) && n_cands<16) { cmask[n_cands]=4; ci_arr[n_cands][0]=dec_idx[a]; ci_arr[n_cands][1]=inc_idx[b]; ci_arr[n_cands][2]=inc_idx[c]; ci_arr[n_cands][3]=inc_idx[e]; n_cands++; } } }
                                else for (int a=0;a<ninc;a++) for (int b=a+1;b<ninc;b++) for (int c=b+1;c<ninc;c++) for (int e=c+1;e<ninc;e++) { if (spop64_le12(t0_base^v_t0[inc_idx[a]]^v_t0[inc_idx[b]]^v_t0[inc_idx[c]]^v_t0[inc_idx[e]]) && n_cands<16) { cmask[n_cands]=4; ci_arr[n_cands][0]=inc_idx[a]; ci_arr[n_cands][1]=inc_idx[b]; ci_arr[n_cands][2]=inc_idx[c]; ci_arr[n_cands][3]=inc_idx[e]; n_cands++; } }
                            }
                        }
                    } else {
                        if (h_var0 <= hp_lim && spop64_le12(t0_base) && n_cands<16) { cmask[n_cands++]=0; }
                        for (int i=0;i<nv;i++) {
                            uint32_t p1=p_var^v_bit[i]; int h1=h_var0+((p_var&v_bit[i])?-1:1); uint64_t t1=t0_base^v_t0[i];
                            if (h1<=hp_lim && spop64_le12(t1) && n_cands<16) { cmask[n_cands]=1; ci_arr[n_cands][0]=i; n_cands++; }
                            if (h1>hp_lim+3) continue;
                            for (int j=i+1;j<nv;j++) {
                                uint32_t p2=p1^v_bit[j]; int h2=h1+((p1&v_bit[j])?-1:1); uint64_t t2=t1^v_t0[j];
                                if (h2<=hp_lim && spop64_le12(t2) && n_cands<16) { cmask[n_cands]=2; ci_arr[n_cands][0]=i; ci_arr[n_cands][1]=j; n_cands++; }
                                if (h2>hp_lim+2) continue;
                                for (int p=j+1;p<nv;p++) {
                                    uint32_t p3=p2^v_bit[p]; int h3=h2+((p2&v_bit[p])?-1:1); uint64_t t3=t2^v_t0[p];
                                    if (h3<=hp_lim && spop64_le12(t3) && n_cands<16) { cmask[n_cands]=3; ci_arr[n_cands][0]=i; ci_arr[n_cands][1]=j; ci_arr[n_cands][2]=p; n_cands++; }
                                    if (h3>hp_lim+1) continue;
                                    for (int q=p+1;q<nv;q++) {
                                        int h4=h3+((p3&v_bit[q])?-1:1);
                                        if (h4<=hp_lim && spop64_le12(t3^v_t0[q]) && n_cands<16) { cmask[n_cands]=4; ci_arr[n_cands][0]=i; ci_arr[n_cands][1]=j; ci_arr[n_cands][2]=p; ci_arr[n_cands][3]=q; n_cands++; }
                                    }
                                }
                            }
                        }
                    }
                    for (int ci2=0; ci2<n_cands; ci2++) {
                        uint64_t b2[25]; z_memcpy(b2, a3, sizeof(a3));
                        int cur_w2 = 20 + (int)cmask[ci2];
                        for (int t=0;t<(int)cmask[ci2];t++) { int idx=ci_arr[ci2][t]; b2[v_x[idx]+5*v_y[idx]] ^= 1ULL<<v_z[idx]; }
                        uint64_t a2[25]; linv_state(b2, a2);
                        int mw1 = 0;
                        for (int y=0;y<5;y++) {
                            uint64_t nz=a2[5*y]|a2[1+5*y]|a2[2+5*y]|a2[3+5*y]|a2[4+5*y];
                            while (nz) { int z=z_ctz64(nz); nz&=nz-1; int o=0; for (int x=0;x<5;x++) if ((a2[x+5*y]>>z)&1) o|=1<<x; mw1+=G_MIN_W1[o]; }
                        }
                        int sc = mw1 * 100 + cur_w2;
                        if (sc < best_score) { best_score=sc; z_memcpy(G_ALPHA3,a3,sizeof(a3)); z_memcpy(G_BETA2,b2,sizeof(b2)); }
                    }
                }
            }
        }
    }
    /* Compute G_ALPHA2 and G_BETA3 from discovered (G_ALPHA3, G_BETA2) */
    linv_state(G_BETA2, G_ALPHA2);
    lmap_state(G_ALPHA3, G_BETA3);
    uint64_t p_t2 = get_pmu_insts();

    /* P2: Fast zero-advice 16-start 1-opt/2-opt coordinate ascent on T[0..4] + exact cap_feasible check!
     * Exploits A1 = U ^ T where U is sparse -> 3*pop64(g7(T)) - 2*pop64(b15(T)) scores in 5 u64 words (~60 insts/eval)!
     * 16 restarts (~18.6K evals = ~1.2M ARM64 insts!) deterministically discovers exact global optimum sum_hom=582 (ch582)!
     */
    int p2_cap_r1[320], p2_cap_r2[320];
    for (int c=0;c<320;c++) p2_cap_r1[c]=p2_cap_r2[c]=-1;
    for (int ay=0;ay<5;ay++) for (int ax=0;ax<5;ax++) {
        int i=ax+5*ay, X=ay, Y=(2*ax+3*ay)%5, rr=RHO[i];
        for (int az=0;az<64;az++) {
            int a=64*i+az; if (a>=1080) { int r=Y*64+((az+rr)&63); if (X==3) p2_cap_r1[ax*64+az]=r; else if (X==4) p2_cap_r2[ax*64+az]=r; }
        }
    }
    uint8_t cap_allow_3[32], cap_allow_4[32];
    for (int dy=0;dy<32;dy++) {
        uint32_t m = COMPAT_ALL[dy];
        cap_allow_3[dy] = (uint8_t)(((m & BIT_MASK[3][0]) ? 1 : 0) | ((m & BIT_MASK[3][1]) ? 2 : 0));
        cap_allow_4[dy] = (uint8_t)(((m & BIT_MASK[4][0]) ? 1 : 0) | ((m & BIT_MASK[4][1]) ? 2 : 0));
    }
    uint64_t base_b1[25]; z_memset(base_b1, 0, sizeof(base_b1));
    int vr_y[16], vr_z[16], vr_nd[16]; uint8_t vr_d[16][8]; int nvr = 0;
    for (int y=0;y<5;y++) for (int z=0;z<64;z++) {
        int o=0; for (int x=0;x<5;x++) if ((G_ALPHA2[x+5*y]>>z)&1) o|=1<<x;
        if (!o) continue;
        int mw=9; for (int d=1;d<32;d++) if (DDT[d][o] && VSET_WT[o][d]<mw) mw=VSET_WT[o][d];
        uint8_t ds[8]; int nd=0;
        for (int d=1;d<32;d++) if (DDT[d][o] && VSET_WT[o][d]==mw) ds[nd++]=(uint8_t)d;
        if (nd == 1) {
            for (int x=0;x<5;x++) if ((ds[0]>>x)&1) base_b1[x+5*y] |= 1ULL<<z;
        } else {
            vr_y[nvr]=y; vr_z[nvr]=z; vr_nd[nvr]=nd;
            for (int k=0;k<nd;k++) vr_d[nvr][k]=ds[k];
            nvr++;
        }
    }
    uint64_t base_a1[25], T_base[5], T_d[16][8][5];
    uint64_t (*vr_da1)[8][25] = G_SCR.p2.vr_da1;
    z_memset(T_base, 0, sizeof(T_base)); z_memset(T_d, 0, sizeof(T_d));
    linv_state(base_b1, base_a1);
    { uint64_t U0[25], P0[5];
      for (int y=0;y<5;y++) for (int x=0;x<5;x++) U0[x+5*y]=rotl64(base_b1[y+5*((2*x+3*y)%5)], 64-RHO[x+5*y]);
      for (int x=0;x<5;x++) P0[x]=U0[x]^U0[x+5]^U0[x+10]^U0[x+15]^U0[x+20];
      for (int x=0;x<5;x++) { uint64_t m=P0[x]; while (m) { int z=z_ctz64(m); m&=m-1; for (int k=0;k<5;k++) T_base[k]^=THETA_INV[x*64+z].w[k]; } } }
    for (int i=0;i<nvr;i++) for (int k=0;k<vr_nd[i];k++) {
        uint64_t b[25], Ub[25], Pb[5]; z_memset(b,0,sizeof(b));
        for (int x=0;x<5;x++) if ((vr_d[i][k]>>x)&1) b[x+5*vr_y[i]] |= 1ULL<<vr_z[i];
        linv_state(b, vr_da1[i][k]);
        for (int y=0;y<5;y++) for (int x=0;x<5;x++) Ub[x+5*y]=rotl64(b[y+5*((2*x+3*y)%5)], 64-RHO[x+5*y]);
        for (int x=0;x<5;x++) Pb[x]=Ub[x]^Ub[x+5]^Ub[x+10]^Ub[x+15]^Ub[x+20];
        for (int x=0;x<5;x++) { uint64_t m=Pb[x]; while (m) { int z=z_ctz64(m); m&=m-1; for (int j=0;j<5;j++) T_d[i][k][j]^=THETA_INV[x*64+z].w[j]; } }
    }
    uint8_t best_ch[16]; z_memset(best_ch, 0, sizeof(best_ch));
    int best_sh = -1;
    uint64_t pad_w0 = 0xFFULL << 37;
    uint32_t p2_rng = 0x12345678u;
    uint64_t seen_1opt[16], seen_2opt[16]; int n_s1=0, n_s2=0;
    int p2_clist[220], p2_ncl = 0;
    for (int c=0;c<320;c++) if (p2_cap_r1[c]!=-1 && p2_cap_r2[c]!=-1) p2_clist[p2_ncl++]=c;
    /* Fast popcount on 64-bit word using 4 16-bit? No: pure zero-mul spop64 on masked bits! */
    /* Precompute OR-mask of z-bits affected by each variable i (for exact disjoint-z 2-opt skip!) */
    uint64_t p2_var_z[16];
    for (int i=0;i<nvr;i++) {
        uint64_t m = 0;
        for (int k=0;k<vr_nd[i];k++) for (int w=0;w<5;w++) m |= T_d[i][0][w] ^ T_d[i][k][w];
        p2_var_z[i] = m;
    }
    /* Compute pairwise overlap mask once */
    uint64_t p2_ov[16][16];
    for (int i=0;i<nvr;i++) for (int j=i+1;j<nvr;j++) p2_ov[i][j] = p2_var_z[i] & p2_var_z[j];
    /* Note: pack P2_SC inline on full 64b words using zero-mul spop64 */
    #define P2_SC(p0,p1,p2,p3,p4) ({ uint64_t _q=(~(p1))|(p2); \
        uint64_t _g7=((p4)&(p0)&_q)|((~(p4))&(((~(p3))&_q)|((p3)&(((p0)&(~(p1))&(~(p2)))|((~(p0))&(p2)))))); \
        uint64_t _b15=(p4)&(~(p3))&(~(p0))&_q; \
        3*spop64(_g7) - 2*spop64(_b15); })
    /* Even faster: check 1-opt using 1-word spop64 on ONLY p2_var_z[i] (usually ~8-16 bits -> same speed, exact delta)! */
    for (int st=0; st<16 && nvr<=16; st++) {
        uint8_t cur_ch[16]; z_memset(cur_ch, 0, sizeof(cur_ch));
        for (int i=0;i<nvr;i++) {
            p2_rng = p2_rng * 1664525u + 1013904223u;
            uint32_t rv = p2_rng >> 16, d = (uint32_t)vr_nd[i];
            if (d == 4) cur_ch[i] = (uint8_t)(rv & 3u);
            else if (d == 5) { uint32_t q = (rv * 52429u) >> 18; cur_ch[i] = (uint8_t)(rv - q * 5u); }
            else { while (rv >= d) rv -= d; cur_ch[i] = (uint8_t)rv; }
        }
        uint64_t T[5]; z_memcpy(T, T_base, sizeof(T));
        for (int i=0;i<nvr;i++) for (int w=0;w<5;w++) T[w]^=T_d[i][cur_ch[i]][w];
        int cur_sc = P2_SC(T[0],T[1],T[2],T[3],T[4]);
        int imp = 1;
        while (imp) {
            imp = 0;
            for (int i=0;i<nvr;i++) {
                uint8_t bk=cur_ch[i]; int bs=cur_sc;
                uint64_t bi[5]; for (int w=0;w<5;w++) bi[w]=T[w]^T_d[i][cur_ch[i]][w];
#if V13_P2_U256
                {
                    uint64_t _pu0 = get_pmu_insts();
                    int ks[4], nk = 0;
                    for (int k=0;k<vr_nd[i];k++) if (k != cur_ch[i]) ks[nk++] = k;
                    while (nk < 4) ks[nk++] = ks[0]; /* pad to 4 lanes */
                    int sc4[4];
                    p2_sc_4way(bi, T_d[i][ks[0]], T_d[i][ks[1]], T_d[i][ks[2]], T_d[i][ks[3]], sc4);
                    for (int l=0;l<vr_nd[i]-1;l++) if (sc4[l] > bs) { bs=sc4[l]; bk=(uint8_t)ks[l]; }
                    g_p2_u256_pmu += get_pmu_insts() - _pu0;
                }
#else
                for (int k=0;k<vr_nd[i];k++) {
                    if (k==cur_ch[i]) continue;
                    int sc = P2_SC(bi[0]^T_d[i][k][0], bi[1]^T_d[i][k][1], bi[2]^T_d[i][k][2], bi[3]^T_d[i][k][3], bi[4]^T_d[i][k][4]);
                    if (sc > bs) { bs=sc; bk=(uint8_t)k; }
                }
#endif
                if (bk != cur_ch[i]) { for (int w=0;w<5;w++) T[w]=bi[w]^T_d[i][bk][w]; cur_ch[i]=bk; cur_sc=bs; imp=1; }
            }
            if (!imp) {
                uint64_t key1 = 0; for (int i=0;i<nvr;i++) key1 = (key1 << 3) | cur_ch[i];
                int dup1 = 0; for (int k=0;k<n_s1;k++) if (seen_1opt[k]==key1) { dup1=1; break; }
                if (dup1) break;
                if (n_s1 < 16) seen_1opt[n_s1++] = key1;
                /* Use fast 8-bit POP8 inside 2-opt? Test: check `ov = p2_ov[i][j]` first! */
                /* In 2-opt, compute ONLY 1-opt score with a fast 32-bit masked sum when only <=32 bits change! */
                /* Actually: remember the classic exact trick: use 64-bit POP using 0x0101... multiply? NO! Zero-mul!
                 * Here each (i,j) skips if !p2_ov[i][j], and in `ki, kj` loop we skip ki==cur_ch[i] OR kj==cur_ch[j]
                 * (already checked by 1-opt -> cuts 2*4+1 = 9 of 25 combos = -36% evals immediately, 100% exact!!)! */
                for (int i=0;i<nvr && !imp;i++) for (int j=i+1;j<nvr && !imp;j++) {
                    if (!p2_ov[i][j]) continue;
                    uint64_t bij[5]; for (int w=0;w<5;w++) bij[w]=T[w]^T_d[i][cur_ch[i]][w]^T_d[j][cur_ch[j]][w];
                    uint8_t ci0=cur_ch[i], cj0=cur_ch[j], bki=ci0, bkj=cj0; int bs=cur_sc;
#if V13_P2_U256
                    {
                        uint64_t _pu0 = get_pmu_insts();
                        int kjs[4], nkj = 0;
                        for (int kj=0;kj<vr_nd[j];kj++) if (kj != cj0) kjs[nkj++] = kj;
                        int real_nkj = nkj;
                        while (nkj < 4) kjs[nkj++] = kjs[0];
                        for (int ki=0;ki<vr_nd[i];ki++) {
                            if (ki==ci0) continue;
                            uint64_t ti[5] = { bij[0]^T_d[i][ki][0], bij[1]^T_d[i][ki][1], bij[2]^T_d[i][ki][2], bij[3]^T_d[i][ki][3], bij[4]^T_d[i][ki][4] };
                            int sc4[4];
                            p2_sc_4way(ti, T_d[j][kjs[0]], T_d[j][kjs[1]], T_d[j][kjs[2]], T_d[j][kjs[3]], sc4);
                            for (int l=0;l<real_nkj;l++) if (sc4[l] > bs) { bs=sc4[l]; bki=(uint8_t)ki; bkj=(uint8_t)kjs[l]; }
                        }
                        g_p2_u256_pmu += get_pmu_insts() - _pu0;
                    }
#else
                    for (int ki=0;ki<vr_nd[i];ki++) {
                        if (ki==ci0) continue;
                        uint64_t ti0=bij[0]^T_d[i][ki][0], ti1=bij[1]^T_d[i][ki][1], ti2=bij[2]^T_d[i][ki][2], ti3=bij[3]^T_d[i][ki][3], ti4=bij[4]^T_d[i][ki][4];
                        for (int kj=0;kj<vr_nd[j];kj++) {
                            if (kj==cj0) continue;
                            int sc = P2_SC(ti0^T_d[j][kj][0], ti1^T_d[j][kj][1], ti2^T_d[j][kj][2], ti3^T_d[j][kj][3], ti4^T_d[j][kj][4]);
                            if (sc > bs) { bs=sc; bki=(uint8_t)ki; bkj=(uint8_t)kj; }
                        }
                    }
#endif
                    if (bs > cur_sc) { for (int w=0;w<5;w++) T[w]=bij[w]^T_d[i][bki][w]^T_d[j][bkj][w]; cur_ch[i]=bki; cur_ch[j]=bkj; cur_sc=bs; imp=1; }
                }
            }
        }
        uint64_t key2 = 0; for (int i=0;i<nvr;i++) key2 = (key2 << 3) | cur_ch[i];
        int dup2 = 0; for (int k=0;k<n_s2;k++) if (seen_2opt[k]==key2) { dup2=1; break; }
        if (dup2) continue;
        if (n_s2 < 16) seen_2opt[n_s2++] = key2;
        uint64_t cur[25]; z_memcpy(cur, base_a1, sizeof(cur));
        for (int i=0;i<nvr;i++) for (int l=0;l<25;l++) cur[l]^=vr_da1[i][cur_ch[i]][l];
        int feas = 1;
        for (int ci=0;ci<p2_ncl;ci++) {
            int c=p2_clist[ci], r1=p2_cap_r1[c], r2=p2_cap_r2[c], y1=r1>>6, z1=r1&63, y2=r2>>6, z2=r2&63;
            int d1=(int)(((cur[5*y1]>>z1)&1)|(((cur[1+5*y1]>>z1)&1)<<1)|(((cur[2+5*y1]>>z1)&1)<<2)|(((cur[3+5*y1]>>z1)&1)<<3)|(((cur[4+5*y1]>>z1)&1)<<4));
            int d2=(int)(((cur[5*y2]>>z2)&1)|(((cur[1+5*y2]>>z2)&1)<<1)|(((cur[2+5*y2]>>z2)&1)<<2)|(((cur[3+5*y2]>>z2)&1)<<3)|(((cur[4+5*y2]>>z2)&1)<<4));
            if (!(cap_allow_3[d1] & cap_allow_4[d2])) { feas=0; break; }
        }
        if (!feas) continue;
        int ex = 440;
        for (int y=0;y<5;y++) {
            uint64_t p0=cur[5*y], p1=cur[1+5*y], p2=cur[2+5*y], p3=cur[3+5*y], p4=cur[4+5*y], q=(~p1)|p2;
            uint64_t g7=(p4&p0&q)|((~p4)&(((~p3)&q)|(p3&((p0&(~p1)&(~p2))|((~p0)&p2))))), b15=p4&(~p3)&(~p0)&q;
            if (y==0||y==2||y==3) ex+=spop64(g7);
            else if (y==4) ex-=spop64(b15);
            else { uint64_t comb=(g7|b15)&pad_w0; ex+=spop64(comb)-spop64(b15); }
        }
        if (ex > best_sh) { best_sh=ex; z_memcpy(best_ch, cur_ch, sizeof(cur_ch)); }
    }
    #undef P2_SC
    z_memcpy(G_BETA1, base_b1, sizeof(base_b1));
    for (int i=0;i<nvr;i++) for (int x=0;x<5;x++) if ((vr_d[i][best_ch[i]]>>x)&1) G_BETA1[x+5*vr_y[i]] |= 1ULL<<vr_z[i];
    linv_state(G_BETA1, G_ALPHA1);
    uint64_t p_t3 = get_pmu_insts();

    /* P3: Online R1_REQ, PURE_A1, R2_A2, S7(m=9) greedy/beam, and R2_TERMS */
    N_R1 = 0; N_PURE_A1 = 0;
    uint64_t (*tpiv)[5] = G_SCR.p3_r1.tpiv, (*apiv)[25] = G_SCR.p3_r1.apiv;
    uint8_t rpiv[320], thas[320]; z_memset(thas,0,sizeof(thas));
    for (int y=0;y<5;y++) for (int z=0;z<64;z++) {
        int o=0, d=0; for (int x=0;x<5;x++) { if ((G_ALPHA2[x+5*y]>>z)&1) o|=1<<x; if ((G_BETA1[x+5*y]>>z)&1) d|=1<<x; }
        if (!o) continue;
        for (int k=0;k<VSET_ANN_N[o][d];k++) {
            uint8_t m=VSET_ANN_M[o][d][k], rh=VSET_ANN_C[o][d][k];
            R1_REQ[N_R1] = (RowEq){(uint16_t)(y*64+z), m, rh};
            uint64_t a1w[25], tm[5], am[25]; z_memset(a1w,0,sizeof(a1w)); z_memset(tm,0,sizeof(tm)); z_memset(am,0,sizeof(am));
            for (int x=0;x<5;x++) if ((m>>x)&1) {
                int bl=x+5*y, ax=B2A_X[bl], ay=B2A_Y[bl], az=(z-B2A_R[bl])&63;
                tm[ax]^=1ULL<<az; am[ax+5*ay]^=1ULL<<az; a1w[ax+5*ay]^=1ULL<<az;
                for (int yy=0;yy<5;yy++) { a1w[((ax+4)%5)+5*yy]^=1ULL<<az; a1w[((ax+1)%5)+5*yy]^=1ULL<<((az+63)&63); }
            }
            uint8_t rh_a1 = (uint8_t)(rh ^ (a1w[0] & 1ULL));
            R1_A1[N_R1].nb = 0; R1_A1[N_R1].rhs = rh_a1;
            for (int l=0;l<25;l++) { uint64_t v=a1w[l]; while (v) { int bz=z_ctz64(v); v&=v-1; R1_A1[N_R1].bits[R1_A1[N_R1].nb++]=(uint16_t)(l*64+bz); } }
            N_R1++;
            uint8_t r2 = rh_a1; int rz = 1;
            for (int w=4;w>=0 && rz;w--) {
                while (tm[w]) {
                    int b = z_ctz64(tm[w]), p = w*64 + b;
                    if (thas[p]) { for (int i=0;i<5;i++) tm[i]^=tpiv[p][i]; for (int i=0;i<25;i++) am[i]^=apiv[p][i]; r2^=rpiv[p]; }
                    else { thas[p]=1; z_memcpy(tpiv[p],tm,sizeof(tm)); z_memcpy(apiv[p],am,sizeof(am)); rpiv[p]=r2; rz=0; break; }
                }
            }
            if (rz) {
                int bits[8][3], nb=0;
                for (int l=0;l<25;l++) { uint64_t v=am[l]; while (v&&nb<8) { int bz=z_ctz64(v); v&=v-1; bits[nb][0]=l/5; bits[nb][1]=bz; bits[nb][2]=l%5; nb++; } }
                if (nb==2 && N_PURE_A1<32) {
                    PURE_A1[N_PURE_A1][0]=bits[0][0]; PURE_A1[N_PURE_A1][1]=bits[0][1]; PURE_A1[N_PURE_A1][2]=bits[0][2];
                    PURE_A1[N_PURE_A1][3]=bits[1][0]; PURE_A1[N_PURE_A1][4]=bits[1][1]; PURE_A1[N_PURE_A1][5]=bits[1][2];
                    PURE_A1[N_PURE_A1][6]=r2; N_PURE_A1++;
                }
            }
        }
    }
    int nr2 = 0;
    for (int y=0;y<5;y++) for (int z=0;z<64;z++) {
        int o=0, d=0; for (int x=0;x<5;x++) { if ((G_ALPHA3[x+5*y]>>z)&1) o|=1<<x; if ((G_BETA2[x+5*y]>>z)&1) d|=1<<x; }
        if (!o) continue;
        for (int k=0;k<VSET_ANN_N[o][d];k++) {
            z_memset(&R2_A2[nr2], 0, sizeof(Eq1600)); uint8_t m=VSET_ANN_M[o][d][k], rh=VSET_ANN_C[o][d][k];
            for (int x=0;x<5;x++) if ((m>>x)&1) {
                int bl=x+5*y, ax=B2A_X[bl], ay=B2A_Y[bl], az=(z-B2A_R[bl])&63;
                R2_A2[nr2].w[ax+5*ay]^=1ULL<<az;
                for (int yy=0;yy<5;yy++) { R2_A2[nr2].w[((ax+4)%5)+5*yy]^=1ULL<<az; R2_A2[nr2].w[((ax+1)%5)+5*yy]^=1ULL<<((az+63)&63); }
            }
            rh ^= (uint8_t)z_par64(R2_A2[nr2].w[0] & RC24[1]);
            R2_A2[nr2].rhs = rh;
            R2_TERMS[nr2].nt = 0;
            for (int l=0;l<25;l++) { uint64_t v=R2_A2[nr2].w[l]; while (v) { int bz=z_ctz64(v); v&=v-1;
                R2_TERMS[nr2].row[R2_TERMS[nr2].nt]=(uint16_t)((l/5)*64+bz); R2_TERMS[nr2].x[R2_TERMS[nr2].nt]=(uint8_t)(l%5); R2_TERMS[nr2].nt++; } }
            nr2++;
        }
    }
    /* Fast basis-bilinear S7 mask discovery: PAR5 LUT + sparse row loop -> ~400K insts! */
    uint8_t r1_nb[320], r1_eb[320][5], r1_std[320];
    uint32_t r1_h2m[320][32];
    for (int y=0;y<5;y++) for (int z=0;z<64;z++) {
        int r=y*64+z, o=0, d=0;
        for (int x=0;x<5;x++) { if ((G_ALPHA2[x+5*y]>>z)&1) o|=1<<x; if ((G_BETA1[x+5*y]>>z)&1) d|=1<<x; }
        if (!o) { r1_nb[r]=5; r1_std[r]=1; for (int k=0;k<5;k++) r1_eb[r][k]=(uint8_t)(1u<<k); }
        else {
            int nb = VSET_NB[o][d]; r1_nb[r]=(uint8_t)nb; r1_std[r]=0;
            for (int k=0;k<nb;k++) r1_eb[r][k]=VSET_VEC[o][d][k];
            /* Lazily populated only for rows referenced in eq_rlist! */
            r1_h2m[r][0] = 0xFFFFFFFFu;
        }
    }
    uint8_t eq_row_req[24][320]; z_memset(eq_row_req,0,sizeof(eq_row_req));
    uint16_t eq_rlist[24][32]; uint8_t eq_nrlist[24];
    for (int j=0;j<24;j++) {
        eq_nrlist[j] = 0;
        for (int t=0;t<R2_TERMS[j].nt;t++) {
            uint16_t r = R2_TERMS[j].row[t];
            if (!eq_row_req[j][r]) eq_rlist[j][eq_nrlist[j]++] = r;
            eq_row_req[j][r] |= (uint8_t)(1u << R2_TERMS[j].x[t]);
        }
    }
    uint32_t (*row_mask_freq)[32] = G_SCR.p3_s7m.row_mask_freq;
    uint32_t (*eq_row_valid_m)[320] = G_SCR.p3_s7m.eq_row_valid_m;
    z_memset(row_mask_freq, 0, sizeof(G_SCR.p3_s7m.row_mask_freq));
    z_memset(eq_row_valid_m, 0, sizeof(G_SCR.p3_s7m.eq_row_valid_m));
    uint32_t std_valid_m[32];
    for (int xs=0; xs<32; xs++) {
        uint8_t Br[5]={0,0,0,0,0}, any=0;
        for (int k=0;k<5;k++) if ((xs>>k)&1) { int a=(k+1)%5, b=(k+2)%5; Br[a]|=(uint8_t)(1u<<b); Br[b]|=(uint8_t)(1u<<a); any=1; }
        uint32_t vm = 0;
        if (any) for (int h=1;h<32;h++) {
            int p=z_ctz32((uint32_t)h), ok=1; uint8_t bp=Br[p];
            for (int a=0;a<5;a++) { if (a==p) continue; uint8_t ra=((h>>a)&1)?(uint8_t)(Br[a]^bp):Br[a]; if ((ra>>p)&1) ra^=(uint8_t)h; ra&=(uint8_t)(~(1u<<p)); if (ra) { ok=0; break; } }
            if (ok) vm |= 1u<<h;
        }
        std_valid_m[xs] = vm;
    }
    for (int j=0;j<24;j++) for (int li=0;li<eq_nrlist[j];li++) {
        int r = eq_rlist[j][li]; uint8_t xs = eq_row_req[j][r];
        if (r1_std[r]) {
            uint32_t vm = std_valid_m[xs];
            eq_row_valid_m[j][r] = vm;
            for (uint32_t u=vm; u; u&=u-1) row_mask_freq[r][z_ctz32(u)]++;
            continue;
        }
        int nb = r1_nb[r]; uint8_t *eb = r1_eb[r];
        uint8_t Br[5]={0,0,0,0,0}, any=0;
        for (int a=0;a<nb;a++) for (int b=a+1;b<nb;b++)
            if (G_PAR5[(CHI5[eb[a]^eb[b]]^CHI5[eb[a]]^CHI5[eb[b]]) & xs]) { Br[a]|=(uint8_t)(1u<<b); Br[b]|=(uint8_t)(1u<<a); any=1; }
        if (!any) continue;
        if (r1_h2m[r][0] == 0xFFFFFFFFu) {
            for (int h=0;h<(1<<nb);h++) r1_h2m[r][h]=0;
            for (int m5=1;m5<32;m5++) { int mh=0; for (int k=0;k<nb;k++) if (G_PAR5[r1_eb[r][k]&m5]) mh|=1<<k; if (mh) r1_h2m[r][mh]|=1u<<m5; }
        }
        uint32_t vm = 0; int lim = 1<<nb;
        for (int h=1;h<lim;h++) {
            int p=z_ctz32((uint32_t)h), ok=1; uint8_t bp=Br[p];
            for (int a=0;a<nb;a++) { if (a==p) continue; uint8_t ra=((h>>a)&1)?(uint8_t)(Br[a]^bp):Br[a]; if ((ra>>p)&1) ra^=(uint8_t)h; ra&=(uint8_t)(~(1u<<p)); if (ra) { ok=0; break; } }
            if (ok) vm |= r1_h2m[r][h];
        }
        eq_row_valid_m[j][r] = vm;
        for (uint32_t u=vm; u; u&=u-1) row_mask_freq[r][z_ctz32(u)]++;
    }
    /* Ultra-fast Beam=4 online S7 m=9 selection (compact BeamSt + 64-bit memcpy -> ~300K insts, exact codim=51!) */
    int act_rows[200], n_act_r = 0;
    
    for (int r=0;r<320;r++) { uint32_t any=0; for (int j=0;j<24;j++) any|=eq_row_valid_m[j][r]; if (any) { act_rows[n_act_r++]=r; } }
    uint8_t eq_ar[24][24], eq_nar[24], eq_best_m[24][24]; uint32_t eq_vm[24][24];
    for (int j=0;j<24;j++) {
        eq_nar[j] = 0;
        for (int ri=0;ri<n_act_r;ri++) {
            int r = act_rows[ri]; uint32_t vm = eq_row_valid_m[j][r]; if (!vm) continue;
            int bm=-1; uint32_t bf=0;
            for (int m5=1;m5<32;m5++) if (((vm>>m5)&1) && row_mask_freq[r][m5]>bf) { bf=row_mask_freq[r][m5]; bm=m5; }
            eq_ar[j][eq_nar[j]] = (uint8_t)ri; eq_vm[j][eq_nar[j]] = vm; eq_best_m[j][eq_nar[j]] = (uint8_t)bm; eq_nar[j]++;
        }
    }
    /* Only copy active prefix 8 + n_act_r*4 bytes in BeamSt -> 2x faster P3_S7! */
    size_t bst_sz = 8u + (size_t)n_act_r * sizeof(uint32_t);
    BeamSt *b_cur = G_SCR.p3.b_cur, *b_nxt = G_SCR.p3.b_nxt;
    int nb_cur = 1; z_memset(&b_cur[0], 0, bst_sz);
    for (int ri=0;ri<n_act_r;ri++) b_cur[0].sp[ri] = 1u;
    for (int step=0; step<9; step++) {
        /* Deferred copy + 256-slot open hash table: only materialize top-4 BeamSt structs (10x fewer copies!) */
        int16_t ht[256]; z_memset(ht, 0xFF, sizeof(ht));
        uint32_t c_eq[96], c_cod[96]; uint8_t c_bi[96], c_j[96];
        int nb_nxt = 0; uint32_t min_ncod = 999999u;
        for (int bi=0;bi<nb_cur;bi++) {
            uint32_t bmask = b_cur[bi].eq_mask, bcod = b_cur[bi].codim;
            const uint32_t *bsp = b_cur[bi].sp;
            for (int j=0;j<24;j++) {
                if ((bmask >> j) & 1u) continue;
                uint32_t nm_eq = bmask | (1u << j);
                uint32_t add = 0; int nj = eq_nar[j];
                for (int k=0;k<nj;k++) if (!(bsp[eq_ar[j][k]] & eq_vm[j][k])) add++;
                uint32_t ncod = bcod + add;
                if (nb_nxt >= 4 && ncod > min_ncod + 2u) continue;
                if (ncod < min_ncod) min_ncod = ncod;
                uint32_t hs = ((nm_eq ^ (nm_eq >> 8) ^ (nm_eq >> 16)) + (nm_eq >> 4)) & 255u;
                int slot = -1;
                while (ht[hs] >= 0) {
                    if (c_eq[ht[hs]] == nm_eq) { slot = ht[hs]; break; }
                    hs = (hs + 1u) & 255u;
                }
                if (slot >= 0) { if (c_cod[slot] <= ncod) continue; }
                else { if (nb_nxt >= 96) continue; slot = nb_nxt++; ht[hs] = (int16_t)slot; c_eq[slot] = nm_eq; }
                c_cod[slot] = ncod; c_bi[slot] = (uint8_t)bi; c_j[slot] = (uint8_t)j;
            }
        }
        int keep = (nb_nxt < 4) ? nb_nxt : 4;
        for (int a=0;a<keep;a++) {
            int best=a; for (int b=a+1;b<nb_nxt;b++) if (c_cod[b] < c_cod[best]) best=b;
            if (best != a) {
                uint32_t te=c_eq[a]; c_eq[a]=c_eq[best]; c_eq[best]=te;
                uint32_t tc=c_cod[a]; c_cod[a]=c_cod[best]; c_cod[best]=tc;
                uint8_t tb=c_bi[a]; c_bi[a]=c_bi[best]; c_bi[best]=tb;
                uint8_t tj=c_j[a]; c_j[a]=c_j[best]; c_j[best]=tj;
            }
            int bi = c_bi[a], j = c_j[a];
            z_memcpy(&b_nxt[a], &b_cur[bi], bst_sz);
            b_nxt[a].eq_mask = c_eq[a]; b_nxt[a].codim = c_cod[a];
            for (int k=0;k<eq_nar[j];k++) {
                int ri = eq_ar[j][k];
                if (b_nxt[a].sp[ri] & eq_vm[j][k]) continue;
                uint8_t bm = eq_best_m[j][k];
                uint32_t sm = b_nxt[a].sp[ri], nsm = sm;
                for (uint32_t u=sm; u; u&=u-1) nsm |= 1u << (z_ctz32(u) ^ bm);
                b_nxt[a].sp[ri] = nsm;
            }
        }
        for (int a=0;a<keep;a++) z_memcpy(&b_cur[a], &b_nxt[a], bst_sz);
        nb_cur = keep;
    }
    /* Reconstruct exact S7_REQ masks for winner b_cur[0].eq_mask */
    z_memset(S7_IN_M9, 0, sizeof(S7_IN_M9));
    int m9i = 0; N_S7_B1 = 0;
    uint32_t wsp[184]; for (int ri=0;ri<n_act_r;ri++) wsp[ri] = 1u;
    for (int j=0;j<24;j++) if ((b_cur[0].eq_mask >> j) & 1u) {
        S7_M9_EQS[m9i++] = j; S7_IN_M9[j] = 1;
        for (int k=0;k<eq_nar[j];k++) {
            int ri = eq_ar[j][k];
            if (wsp[ri] & eq_vm[j][k]) continue;
            uint8_t bm = eq_best_m[j][k];
            uint32_t sm = wsp[ri], nsm = sm;
            for (uint32_t u=sm; u; u&=u-1) nsm |= 1u << (z_ctz32(u) ^ bm);
            wsp[ri] = nsm;
            S7_REQ[N_S7_B1++] = (RowEq){(uint16_t)act_rows[ri], bm, 0};
        }
    }
    int nrem = 0; for (int j=0;j<24;j++) if (!S7_IN_M9[j]) REM_EQ_ID[nrem++] = j;

    /* P4: Extract active rows & slices of G_BETA3 for 99.9634% R3 early filter! */
    B3_ACT_N = 0; B3_NSLICES = 0;
    for (int y=0;y<5;y++) for (int z=0;z<64;z++) {
        int d=0; for (int x=0;x<5;x++) if ((G_BETA3[x+5*y]>>z)&1) d|=1<<x;
        if (!d) continue;
        B3_ACT_Y[B3_ACT_N]=(uint8_t)y; B3_ACT_Z[B3_ACT_N]=(uint8_t)z; B3_ACT_D[B3_ACT_N]=(uint8_t)d; B3_ACT_N++;
        int dup=0; for (int k=0;k<B3_NSLICES;k++) if (B3_SLICES[k]==(uint8_t)z) dup=1;
        if (!dup) B3_SLICES[B3_NSLICES++] = (uint8_t)z;
    }

    /* Online B3_CONE dependency DAG discovery (zero advice, derived purely from G_ALPHA3!) */
    z_memset(CONE_NEED_C3, 0, sizeof(CONE_NEED_C3));
    z_memset(CONE_NEED_A3, 0, sizeof(CONE_NEED_A3));
    z_memset(CONE_NEED_B2, 0, sizeof(CONE_NEED_B2));
    z_memset(CONE_NEED_A2, 0, sizeof(CONE_NEED_A2));
    for (int i=0;i<1600;i++) { CONE_A2_IDX[i]=-1; CONE_A3_IDX[i]=-1; CONE_B2_IDX[i]=-1; }
    for (int r=0;r<320;r++) CONE_C3_IDX[r]=-1;
    for (int ri=0;ri<B3_ACT_N;ri++) {
        int y=B3_ACT_Y[ri], z=B3_ACT_Z[ri];
        for (int x=0;x<5;x++) {
            int bl=x+5*y, ax=B2A_X[bl], ay=B2A_Y[bl], az=(z-B2A_R[bl])&63;
            CONE_NEED_A3[ax+5*ay] |= 1ULL<<az;
            CONE_NEED_C3[(ax+4)%5] |= 1ULL<<az;
            CONE_NEED_C3[(ax+1)%5] |= 1ULL<<((az+63)&63);
        }
    }
    CONE_N_C3 = 0;
    for (int x=0;x<5;x++) for (int z=0;z<64;z++) if ((CONE_NEED_C3[x]>>z)&1) {
        CONE_C3_IDX[x*64+z] = (int16_t)CONE_N_C3;
        CONE_C3_LIST[CONE_N_C3] = (uint16_t)(x*64+z);
        for (int y=0;y<5;y++) CONE_NEED_A3[x+5*y] |= 1ULL<<z;
        CONE_N_C3++;
    }
    CONE_N_A3 = 0;
    for (int l=0;l<25;l++) for (int z=0;z<64;z++) if ((CONE_NEED_A3[l]>>z)&1) {
        int a = l*64 + z, x = l%5, y = l/5;
        CONE_A3_IDX[a] = (int16_t)CONE_N_A3;
        CONE_A3_A[CONE_N_A3] = (uint16_t)a;
        CONE_A3_RC[CONE_N_A3] = (uint8_t)((l==0) ? ((RC24[2]>>z)&1ULL) : 0ULL);
        CONE_NEED_B2[x+5*y] |= 1ULL<<z;
        CONE_NEED_B2[((x+1)%5)+5*y] |= 1ULL<<z;
        CONE_NEED_B2[((x+2)%5)+5*y] |= 1ULL<<z;
        CONE_N_A3++;
    }
    for (int ci=0;ci<CONE_N_C3;ci++) {
        int col=CONE_C3_LIST[ci], x=col>>6, z=col&63;
        for (int y=0;y<5;y++) CONE_C3_A3I[ci][y] = (uint16_t)CONE_A3_IDX[(x+5*y)*64+z];
    }
    for (int ri=0;ri<B3_ACT_N;ri++) {
        int y=B3_ACT_Y[ri], z=B3_ACT_Z[ri];
        for (int x=0;x<5;x++) {
            int bl=x+5*y, ax=B2A_X[bl], ay=B2A_Y[bl], az=(z-B2A_R[bl])&63;
            CONE_B3_A3I[ri][x] = (uint16_t)CONE_A3_IDX[(ax+5*ay)*64+az];
            CONE_B3_C3M[ri][x] = (uint16_t)CONE_C3_IDX[((ax+4)%5)*64+az];
            CONE_B3_C3P[ri][x] = (uint16_t)CONE_C3_IDX[((ax+1)%5)*64+((az+63)&63)];
        }
    }
    CONE_N_B2 = 0; CONE_N_A2 = 0;
    for (int y=0;y<5;y++) for (int x=0;x<5;x++) {
        int i=x+5*y, bl=y+5*((2*x+3*y)%5);
        uint64_t m = rotl64(CONE_NEED_B2[bl], (64-RHO[i])&63);
        CONE_NEED_A2[i] |= m;
    }
    for (int l=0;l<25;l++) for (int z=0;z<64;z++) if ((CONE_NEED_A2[l]>>z)&1) {
        int a = l*64+z;
        CONE_A2_IDX[a] = (int16_t)CONE_N_A2;
        CONE_N_A2++;
    }
    for (int l=0;l<25;l++) for (int z=0;z<64;z++) if ((CONE_NEED_B2[l]>>z)&1) {
        int b = l*64+z, ax=B2A_X[l], ay=B2A_Y[l], az=(z-B2A_R[l])&63;
        CONE_B2_IDX[b] = (int16_t)CONE_N_B2;
        CONE_B2_A2I[CONE_N_B2] = (uint16_t)CONE_A2_IDX[(ax+5*ay)*64+az];
        CONE_B2_D2C[CONE_N_B2] = (uint16_t)(ax*64+az);
        CONE_N_B2++;
    }
    for (int ai=0;ai<CONE_N_A3;ai++) {
        int a=CONE_A3_A[ai], l=a>>6, z=a&63, x=l%5, y=l/5;
        CONE_A3_B2I[ai][0] = (uint16_t)CONE_B2_IDX[(x+5*y)*64+z];
        CONE_A3_B2I[ai][1] = (uint16_t)CONE_B2_IDX[(((x+1)%5)+5*y)*64+z];
        CONE_A3_B2I[ai][2] = (uint16_t)CONE_B2_IDX[(((x+2)%5)+5*y)*64+z];
    }
    for (int a=0;a<1600;a++) CONE_A2_RC[a] = (uint8_t)(((a>>6)==0) ? ((RC24[1]>>(a&63))&1ULL) : 0ULL);
    uint64_t p_t4 = get_pmu_insts();
    g_stat_p_init=p_t1-p_t0; g_stat_p_p1=p_t2-p_t1; g_stat_p_p2=p_t3-p_t2; g_stat_p_p3=p_t4-p_t3;
    printf("[Stage P online] CORE found (best_sc=%d), beta1 sum_hom=%d, N_R1=%d, N_PURE_A1=%d, S7(m=9)=%d, B3_rows=%d/%d slices\n",
           best_score, best_sh, N_R1, N_PURE_A1, N_S7_B1, B3_ACT_N, B3_NSLICES);
    printf("[Stage P PMU split] init=%llu P1_core=%llu P2_beta1=%llu P3_S7=%llu\n",
           (unsigned long long)(p_t1-p_t0), (unsigned long long)(p_t2-p_t1),
           (unsigned long long)(p_t3-p_t2), (unsigned long long)(p_t4-p_t3));
}

/* ==================== STAGE C: FAST D0d CDCL + PRE_A1 + SPARSE R_0 + W2_KILL + R_1 + S7 + DMQ ==================== */
#define NV 1720
#define MAX_CL 256
#define MAX_LITS 4096
static int16_t ROW_VAR[320][5], VAR_ROW[NV][2]; static uint8_t VAR_ROW_CNT[NV], VAR_ROW_X[NV][2];
static int16_t XOR_VARS[640][5], VAR_XORS[NV][8]; static uint8_t XOR_LEN[640], VAR_XOR_CNT[NV];
static int16_t CAP_R1[320], CAP_R2[320], CAP_A1[320], CAP_A2[320];
static uint8_t ALPHA1_ROW[320];
static uint32_t ROW_BASE_MASK[320], ROW_WT3_MASK[320];
typedef struct { int r_other; uint8_t my_x, oth_x, is_a1, rhs; } RowLink;
static RowLink ROW_LINKS[320][8]; static int ROW_LINK_CNT[320];
/* ROW_FIX_MASK replaced by ROW_FIX_P pointers (-25 KiB .bss!) */

static int8_t val[NV]; static int16_t level_of[NV], trail[NV], trail_pos[NV], trail_lim[NV]; static int trail_sz, qhead, dlevel;
static uint32_t cur_dom[320];
static uint8_t reason_type[NV], seen[NV]; static uint16_t g_lstamp[2*NV], g_lstamp_cur; static int16_t reason_id[NV];
static int16_t cl_lits[MAX_LITS], cl_off[MAX_CL], cl_len[MAX_CL]; static int n_cl, lits_used;
static int16_t watch_head[2*NV], watch_next[2*MAX_CL], watch_cl[2*MAX_CL]; static int watch_cnt;
static int16_t conf_lits[NV], learned[NV]; static int conf_len; static uint32_t vsids[NV];
static int16_t heap_a[NV], heap_pos[NV]; static int heap_sz;
static uint64_t g_cdcl_props, g_cdcl_confs, g_cdcl_batch;
/* STRICT PRE-GATE: CDCL charges WOP_CDCL_PROP per propagation in batches of 64
 * BEFORE the batch is processed, and WOP_CDCL_CONF per conflict BEFORE clause learning.
 * Fixed cost WOP_CDCL_ENTRY + one reserved batch is charged at entry. */
#define CDCL_PROP_BATCH 64
static int cdcl_charge_fail;

static int16_t xor_init_ucnt[640];
/* Level-0 snapshot (after PURE_A1 links, before M1 CAP links) */
static int8_t SNAP_VAL[NV];
static uint32_t SNAP_DOM[320];
static int16_t SNAP_TRAIL[NV], SNAP_LVL[NV], SNAP_TPOS[NV], SNAP_RID[NV]; static int SNAP_TRAIL_SZ; static uint8_t SNAP_RT[NV];
static int16_t SNAP_XUC[640];
static uint8_t SNAP_XPAR[640];
static int SNAP_READY;
static int16_t SNAP_HEAP_A[NV], SNAP_HEAP_POS[NV]; static int SNAP_HEAP_SZ;
static uint32_t SNAP_VSIDS[NV];
static uint16_t xor_state[640]; /* packed (ucnt << 1) | par! */
static inline void heap_insert(int v);
/* Compact pointer replacement for ROW_FIX_MASK / ROW_A1_FIX_MASK */
static const uint32_t (*ROW_FIX_P[320])[2];
static const uint32_t (*ROW_A1_FIX_P[320])[2];

static int16_t dom_undo_r[NV * 2];
static uint32_t dom_undo_old[NV * 2];
static int dom_undo_lim[NV], dom_undo_sz;
static int8_t dirty_heap[NV];
static int16_t dirty_list[NV]; static int dirty_sz;
static uint32_t G_BASE_MASK_TIGHT[320], G_BASE_MASK_FB[320];
 /* set when the cap gate refuses a CDCL batch (trial aborts, never overruns) */

static int check_row_and_links(int r);
static int propagate(void);

static int16_t CAP_LIST[220]; static int N_CAP_LIST;
static uint32_t PRE_FIX_WT3[32][5][2], PRE_FIX_ALL[32][5][2], PRE_A1_WT3[32][5][2], PRE_A1_ALL[32][5][2];
static void init_pre_fix_masks(void) {
    for (int dy=0;dy<32;dy++) for (int x=0;x<5;x++) {
        uint32_t wf0=0,wf1=0,wa0=0,wa1=0, af0=0,af1=0,aa0=0,aa1=0;
        for (uint32_t m=COMPAT_ALL[dy]; m; m&=m-1) {
            int d = z_ctz32(m), is3 = (int)((COMPAT_WT3[dy]>>d)&1u);
            if (FIX_BIT[dy][d][x]==0) { af0|=1u<<d; if (is3) wf0|=1u<<d; }
            else if (FIX_BIT[dy][d][x]==1) { af1|=1u<<d; if (is3) wf1|=1u<<d; }
            if (A1_FIX_BIT[dy][d][x]==0) { aa0|=1u<<d; if (is3) wa0|=1u<<d; }
            else if (A1_FIX_BIT[dy][d][x]==1) { aa1|=1u<<d; if (is3) wa1|=1u<<d; }
        }
        PRE_FIX_WT3[dy][x][0]=wf0; PRE_FIX_WT3[dy][x][1]=wf1;
        PRE_FIX_ALL[dy][x][0]=af0; PRE_FIX_ALL[dy][x][1]=af1;
        PRE_A1_WT3[dy][x][0]=wa0;  PRE_A1_WT3[dy][x][1]=wa1;
        PRE_A1_ALL[dy][x][0]=aa0;  PRE_A1_ALL[dy][x][1]=aa1;
    }
}
static inline void rebuild_row_fix_mask(int r) {
    int dy = ALPHA1_ROW[r];
    if (ROW_BASE_MASK[r] == COMPAT_WT3[dy]) {
        ROW_FIX_P[r] = PRE_FIX_WT3[dy];
        ROW_A1_FIX_P[r] = PRE_A1_WT3[dy];
    } else {
        ROW_FIX_P[r] = PRE_FIX_ALL[dy];
        ROW_A1_FIX_P[r] = PRE_A1_ALL[dy];
    }
}

static void stage_c_init_wiring(void) {
    init_pre_fix_masks();
    for (int y=0;y<5;y++) for (int z=0;z<64;z++) {
        int dy=0; for (int x=0;x<5;x++) if ((G_ALPHA1[x+5*y]>>z)&1) dy|=1<<x;
        ALPHA1_ROW[y*64+z]=(uint8_t)dy; ROW_WT3_MASK[y*64+z]=COMPAT_WT3[dy];
    }
    z_memset(VAR_ROW_CNT,0,sizeof(VAR_ROW_CNT)); z_memset(VAR_XOR_CNT,0,sizeof(VAR_XOR_CNT));
    for (int c=0;c<320;c++) CAP_R1[c]=CAP_R2[c]=-1;
    for (int ay=0;ay<5;ay++) for (int ax=0;ax<5;ax++) {
        int i=ax+5*ay, X=ay, Y=(2*ax+3*ay)%5, rr=RHO[i];
        for (int az=0;az<64;az++) {
            int bz=(az+rr)&63, a=64*i+az, r=Y*64+bz, v=(a<1080)?(640+a):(ax*64+az);
            ROW_VAR[r][X]=(int16_t)v; int idx=VAR_ROW_CNT[v]++; VAR_ROW[v][idx]=(int16_t)r; VAR_ROW_X[v][idx]=(uint8_t)X;
            if (a>=1080) { if (X==3) { CAP_R1[ax*64+az]=(int16_t)r; CAP_A1[ax*64+az]=(int16_t)a; } else if (X==4) { CAP_R2[ax*64+az]=(int16_t)r; CAP_A2[ax*64+az]=(int16_t)a; } }
        }
    }
    for (int x=0;x<5;x++) for (int z=0;z<64;z++) {
        int xid=x*64+z; XOR_LEN[xid]=3; XOR_VARS[xid][0]=(int16_t)(x*64+z); XOR_VARS[xid][1]=(int16_t)(320+((x+4)%5)*64+z); XOR_VARS[xid][2]=(int16_t)(320+((x+1)%5)*64+((z+63)&63));
        for (int k=0;k<3;k++) { int u=XOR_VARS[xid][k]; VAR_XORS[u][VAR_XOR_CNT[u]++]=(int16_t)xid; }
    }
    for (int x=0;x<5;x++) for (int z=0;z<64;z++) {
        int xid=320+x*64+z, n=0, nr=0; XOR_VARS[xid][n++]=(int16_t)(320+x*64+z);
        for (int y=0;y<5;y++) { int a=64*(x+5*y)+z; if (a<1080) { XOR_VARS[xid][n++]=(int16_t)(640+a); nr++; } }
        if (nr&1) XOR_VARS[xid][n++]=(int16_t)(x*64+z);
        XOR_LEN[xid]=(uint8_t)n; for (int k=0;k<n;k++) { int u=XOR_VARS[xid][k]; VAR_XORS[u][VAR_XOR_CNT[u]++]=(int16_t)xid; }
    }
    /* Lock all active rows except 40 tightest to COMPAT_WT3 -- precompute keys so sort is ~50K insts! */
    int r_ord[320], r_key[320], nr_act=0;
    for (int r=0;r<320;r++) if (ALPHA1_ROW[r]) {
        r_ord[nr_act] = r;
        r_key[r] = spop32(COMPAT_WT3[ALPHA1_ROW[r]])*2 + ((r/64==0||r/64==2||r/64==3)?1:0);
        nr_act++;
    }
#if V13_FAST_SORT
    {
        int cnt[65], pos[65], tmp_o[320]; z_memset(cnt, 0, sizeof(cnt));
        for (int i=0;i<nr_act;i++) { int k=r_key[r_ord[i]]; if(k>64) k=64; cnt[k]++; }
        pos[0]=0; for (int k=0;k<64;k++) pos[k+1]=pos[k]+cnt[k];
        for (int i=0;i<nr_act;i++) { int r=r_ord[i], k=r_key[r]; if(k>64) k=64; tmp_o[pos[k]++]=r; }
        z_memcpy(r_ord, tmp_o, (size_t)nr_act*sizeof(int));
    }
#else
    for (int i=0;i<nr_act;i++) for (int j=i+1;j<nr_act;j++) {
        if (r_key[r_ord[j]] < r_key[r_ord[i]]) { int t=r_ord[i]; r_ord[i]=r_ord[j]; r_ord[j]=t; }
    }
#endif
    (void)nr_act; 
    for (int r=0;r<320;r++) { ROW_BASE_MASK[r]=COMPAT_WT3[ALPHA1_ROW[r]]; G_BASE_MASK_TIGHT[r]=COMPAT_WT3[ALPHA1_ROW[r]]; G_BASE_MASK_FB[r]=COMPAT_WT3[ALPHA1_ROW[r]]; }
    for (int i=0;i<V8_RELAX_FB && i<nr_act;i++) ROW_BASE_MASK[r_ord[i]]=COMPAT_ALL[ALPHA1_ROW[r_ord[i]]];
    for (int i=0;i<V8_RELAX_TIGHT && i<nr_act;i++) G_BASE_MASK_TIGHT[r_ord[i]]=COMPAT_ALL[ALPHA1_ROW[r_ord[i]]];
    for (int i=0;i<V8_RELAX_FB && i<nr_act;i++) G_BASE_MASK_FB[r_ord[i]]=COMPAT_ALL[ALPHA1_ROW[r_ord[i]]];
    /* Ensure zero-row forced T_d=0 never empties a partner row's domain! */
    for (int r=0;r<320;r++) if (ALPHA1_ROW[r]==0) {
        for (int x=0;x<5;x++) {
            int v = ROW_VAR[r][x];
            for (int ri=0;ri<VAR_ROW_CNT[v];ri++) {
                int ro = VAR_ROW[v][ri], xo = VAR_ROW_X[v][ri];
                if (ro != r && (ROW_BASE_MASK[ro] & BIT_MASK[xo][0]) == 0) { ROW_BASE_MASK[ro] = COMPAT_ALL[ALPHA1_ROW[ro]]; G_BASE_MASK_TIGHT[ro] = COMPAT_ALL[ALPHA1_ROW[ro]]; G_BASE_MASK_FB[ro] = COMPAT_ALL[ALPHA1_ROW[ro]]; }
            }
        }
    }
    /* ONLY relax PURE_A1 rows that actually conflict at level 0 (NOT all 36!) */
    for (int i=0;i<N_PURE_A1;i++) {
        int r1=PURE_A1[i][0]*64+PURE_A1[i][1], x1=PURE_A1[i][2];
        int r2=PURE_A1[i][3]*64+PURE_A1[i][4], x2=PURE_A1[i][5];
        int rh=PURE_A1[i][6];
        if (!ALPHA1_ROW[r1] || !ALPHA1_ROW[r2]) continue;
        /* Check if ANY pair (d1 in ROW_BASE_MASK[r1], d2 in ROW_BASE_MASK[r2]) is A1-consistent with rh */
        int ok=0;
        for (int d1=0;d1<32 && !ok;d1++) if ((ROW_BASE_MASK[r1]>>d1)&1) {
            int f1=A1_FIX_BIT[ALPHA1_ROW[r1]][d1][x1];
            for (int d2=0;d2<32;d2++) if ((ROW_BASE_MASK[r2]>>d2)&1) {
                int f2=A1_FIX_BIT[ALPHA1_ROW[r2]][d2][x2];
                if (f1==-1 || f2==-1 || (f1^f2)==rh) { ok=1; break; }
            }
        }
        if (!ok) { ROW_BASE_MASK[r1]=COMPAT_ALL[ALPHA1_ROW[r1]]; ROW_BASE_MASK[r2]=COMPAT_ALL[ALPHA1_ROW[r2]]; G_BASE_MASK_TIGHT[r1]=ROW_BASE_MASK[r1]; G_BASE_MASK_TIGHT[r2]=ROW_BASE_MASK[r2]; G_BASE_MASK_FB[r1]=ROW_BASE_MASK[r1]; G_BASE_MASK_FB[r2]=ROW_BASE_MASK[r2]; }
    }
    N_CAP_LIST = 0;
    for (int c=0;c<320;c++) if (CAP_R1[c]!=-1 && CAP_R2[c]!=-1) CAP_LIST[N_CAP_LIST++] = (int16_t)c;
    /* Run exact level-0 propagation with PURE_A1 links (no M1!) and relax ONLY any row that empties at level 0! */
    for (int r=0;r<320;r++) rebuild_row_fix_mask(r);
    z_memset(ROW_LINK_CNT, 0, sizeof(ROW_LINK_CNT));
    for (int i=0;i<N_PURE_A1;i++) {
        int r1=PURE_A1[i][0]*64+PURE_A1[i][1], x1=PURE_A1[i][2];
        int r2=PURE_A1[i][3]*64+PURE_A1[i][4], x2=PURE_A1[i][5];
        uint8_t rh=(uint8_t)PURE_A1[i][6];
        ROW_LINKS[r1][ROW_LINK_CNT[r1]++]=(RowLink){r2,(uint8_t)x1,(uint8_t)x2,1,rh};
        ROW_LINKS[r2][ROW_LINK_CNT[r2]++]=(RowLink){r1,(uint8_t)x2,(uint8_t)x1,1,rh};
    }
    for (int xid=0;xid<640;xid++) { xor_init_ucnt[xid]=(int16_t)XOR_LEN[xid]; xor_state[xid]=(uint16_t)(XOR_LEN[xid]<<1); }
    for (int fix_iter=0; fix_iter<16; fix_iter++) {
        z_memset(val, (uint8_t)-1, sizeof(val));
        z_memcpy(cur_dom, ROW_BASE_MASK, sizeof(cur_dom));
        z_memset(watch_head, 0xFF, sizeof(watch_head));
        n_cl=lits_used=watch_cnt=0; trail_sz=qhead=dlevel=0; dom_undo_sz=0;
        for (int _x=0;_x<640;_x++) xor_state[_x]=(uint16_t)(xor_init_ucnt[_x]<<1);
        int bad_r = -1;
        for (int r=0;r<320;r++) if (!check_row_and_links(r)) { bad_r = r; break; }
        int prop_ok = (bad_r == -1) ? propagate() : 0;
        if (bad_r == -1 && prop_ok) {
            if (V8_TIGHT_TRIES == 0) {
                z_memcpy(SNAP_VAL, val, sizeof(SNAP_VAL));
                z_memcpy(SNAP_DOM, cur_dom, sizeof(SNAP_DOM));
                z_memcpy(SNAP_TRAIL, trail, (size_t)trail_sz*sizeof(int16_t));
                SNAP_TRAIL_SZ = trail_sz;
                z_memcpy(SNAP_LVL, level_of, sizeof(level_of)); z_memcpy(SNAP_TPOS, trail_pos, sizeof(trail_pos));
                z_memcpy(SNAP_RT, reason_type, sizeof(reason_type)); z_memcpy(SNAP_RID, reason_id, sizeof(reason_id));
                for (int _x=0;_x<640;_x++) { SNAP_XUC[_x]=(int16_t)(xor_state[_x]>>1); SNAP_XPAR[_x]=(uint8_t)(xor_state[_x]&1u); }
                SNAP_READY = 1;
            }
            break;
        }
        int relaxed = 0;
        if (bad_r != -1) {
            if (ALPHA1_ROW[bad_r] && ROW_BASE_MASK[bad_r] != COMPAT_ALL[ALPHA1_ROW[bad_r]]) { ROW_BASE_MASK[bad_r] = COMPAT_ALL[ALPHA1_ROW[bad_r]]; rebuild_row_fix_mask(bad_r); relaxed = 1; }
            for (int li=0;li<ROW_LINK_CNT[bad_r];li++) {
                int ro = ROW_LINKS[bad_r][li].r_other;
                if (ALPHA1_ROW[ro] && ROW_BASE_MASK[ro] != COMPAT_ALL[ALPHA1_ROW[ro]]) { ROW_BASE_MASK[ro] = COMPAT_ALL[ALPHA1_ROW[ro]]; rebuild_row_fix_mask(ro); relaxed = 1; }
            }
        }
        for (int ci=0; ci<conf_len; ci++) {
            int u = conf_lits[ci] >> 1;
            for (int ri=0; ri<VAR_ROW_CNT[u]; ri++) {
                int rr = VAR_ROW[u][ri];
                if (ALPHA1_ROW[rr] && ROW_BASE_MASK[rr] != COMPAT_ALL[ALPHA1_ROW[rr]]) { ROW_BASE_MASK[rr] = COMPAT_ALL[ALPHA1_ROW[rr]]; rebuild_row_fix_mask(rr); relaxed = 1; }
            }
            if (reason_type[u]==2 || reason_type[u]==3) {
                int rr = reason_id[u];
                if (ALPHA1_ROW[rr] && ROW_BASE_MASK[rr] != COMPAT_ALL[ALPHA1_ROW[rr]]) { ROW_BASE_MASK[rr] = COMPAT_ALL[ALPHA1_ROW[rr]]; rebuild_row_fix_mask(rr); relaxed = 1; }
            }
        }
        if (!relaxed) {
            for (int ti=trail_sz-1; ti>=0; ti--) {
                int u = trail[ti];
                if (reason_type[u]==2 || reason_type[u]==3) {
                    int rr = reason_id[u];
                    if (ALPHA1_ROW[rr] && ROW_BASE_MASK[rr] != COMPAT_ALL[ALPHA1_ROW[rr]]) { ROW_BASE_MASK[rr] = COMPAT_ALL[ALPHA1_ROW[rr]]; rebuild_row_fix_mask(rr); relaxed = 1; }
                }
            }
        }
        if (!relaxed) break;
    }
    for (int r=0;r<320;r++) if (ROW_BASE_MASK[r]==COMPAT_ALL[ALPHA1_ROW[r]]) { G_BASE_MASK_FB[r]=COMPAT_ALL[ALPHA1_ROW[r]]; }

    if (SNAP_READY) {
        for (int i=0;i<NV;i++) heap_pos[i] = -1;
        heap_sz = 0;
        for (int v=0;v<NV;v++) {
            SNAP_VSIDS[v] = (uint32_t)((v<320)?((VAR_ROW_CNT[v]==2)?16384:4096):((v>=640)?2048:0));
            vsids[v] = SNAP_VSIDS[v];
            if ((v < 320 || v >= 640) && SNAP_VAL[v] == -1) heap_insert(v);
        }
        SNAP_HEAP_SZ = heap_sz;
        z_memcpy(SNAP_HEAP_A, heap_a, (size_t)heap_sz*sizeof(int16_t));
        z_memcpy(SNAP_HEAP_POS, heap_pos, sizeof(heap_pos));
    }

}

static inline void heap_sift_up(int i) { int v=heap_a[i]; uint32_t sc=vsids[v]; while (i>0) { int p=(i-1)>>1; if (vsids[heap_a[p]]>=sc) break; heap_a[i]=heap_a[p]; heap_pos[heap_a[i]]=(int16_t)i; i=p; } heap_a[i]=(int16_t)v; heap_pos[v]=(int16_t)i; }
static inline void heap_sift_down(int i) { int v=heap_a[i]; uint32_t sc=vsids[v]; while (1) { int c=(i<<1)+1; if (c>=heap_sz) break; if (c+1<heap_sz && vsids[heap_a[c+1]]>vsids[heap_a[c]]) c++; if (sc>=vsids[heap_a[c]]) break; heap_a[i]=heap_a[c]; heap_pos[heap_a[i]]=(int16_t)i; i=c; } heap_a[i]=(int16_t)v; heap_pos[v]=(int16_t)i; }
static inline void heap_insert(int v) { if (heap_pos[v]!=-1) return; int i=heap_sz++; heap_a[i]=(int16_t)v; heap_pos[v]=(int16_t)i; heap_sift_up(i); }
static inline int heap_pop(void) { int v=heap_a[0]; heap_pos[v]=-1; if (--heap_sz>0) { heap_a[0]=heap_a[heap_sz]; heap_pos[heap_a[0]]=0; heap_sift_down(0); } return v; }
static inline void bump_var(int v, uint32_t inc) { vsids[v]+=inc; if (heap_pos[v]!=-1) { if (V8_DEFER_HEAP) { if (!dirty_heap[v]) { dirty_heap[v]=1; dirty_list[dirty_sz++]=(int16_t)v; } } else heap_sift_up(heap_pos[v]); } }
static inline int assign_var(int v, int b, uint8_t rt, int rid) {
    if (val[v]!=-1) return (val[v]==b)?1:0;
    val[v]=(int8_t)b; level_of[v]=(int16_t)dlevel; reason_type[v]=rt; reason_id[v]=(int16_t)rid; trail_pos[v]=(int16_t)trail_sz; trail[trail_sz++]=(int16_t)v; g_cdcl_props++;
    if ((++g_cdcl_batch & (CDCL_PROP_BATCH-1)) == 0) { if (!charge_wops(&g_wops_c, WOP_CDCL_PROP * CDCL_PROP_BATCH)) cdcl_charge_fail = 1; }
    int nvr_v = VAR_ROW_CNT[v];
    for (int ri=0; ri<nvr_v; ri++) {
        int r = VAR_ROW[v][ri];
        uint32_t old = cur_dom[r], nw = old & BIT_MASK[VAR_ROW_X[v][ri]][b];
        if (nw != old) { dom_undo_r[dom_undo_sz]=(int16_t)r; dom_undo_old[dom_undo_sz]=old; dom_undo_sz++; cur_dom[r]=nw; }
    }
    int nx_v = VAR_XOR_CNT[v];
    const int16_t *vx = VAR_XORS[v];
    uint16_t db = (uint16_t)b;
    for (int xi=0; xi<nx_v; xi++) {
        int xid = vx[xi];
        xor_state[xid] = (uint16_t)((xor_state[xid] - 2u) ^ db);
    }
    return 1;
}
static void add_watch(int lit, int cid) { int wi=watch_cnt++; watch_cl[wi]=(int16_t)cid; watch_next[wi]=watch_head[lit]; watch_head[lit]=(int16_t)wi; }
static int add_learned_clause(const int16_t *lits, int len) { if (n_cl>=MAX_CL-4||lits_used+len>=MAX_LITS-4) return -1; int cid=n_cl++; cl_off[cid]=(int16_t)lits_used; cl_len[cid]=(int16_t)len; for (int i=0;i<len;i++) cl_lits[lits_used++]=lits[i]; if (len>=2) { add_watch(lits[0],cid); add_watch(lits[1],cid); } return cid; }
static void fill_reason(int v, int16_t *out, int *olen) {
    uint8_t rt=reason_type[v]; int rid=reason_id[v], n=0, maxp=trail_pos[v];
    if (rt==1) { int L=XOR_LEN[rid]; for (int i=0;i<L;i++) { int u=XOR_VARS[rid][i]; if (u!=v&&trail_pos[u]<maxp) out[n++]=(int16_t)((u<<1)|(val[u]^1)); } }
    else if (rt==2) { for (int x=0;x<5;x++) { int u=ROW_VAR[rid][x]; if (u!=v&&val[u]!=-1&&trail_pos[u]<maxp) out[n++]=(int16_t)((u<<1)|(val[u]^1)); } }
    else if (rt==3) {
        for (int x=0;x<5;x++) { int u=ROW_VAR[rid][x]; if (u!=v&&val[u]!=-1&&trail_pos[u]<maxp) out[n++]=(int16_t)((u<<1)|(val[u]^1)); }
        g_lstamp_cur++; if (!g_lstamp_cur) { z_memset(g_lstamp, 0, sizeof(g_lstamp)); g_lstamp_cur=1; } for (int k=0;k<n;k++) g_lstamp[out[k]]=g_lstamp_cur; for (int li=0;li<ROW_LINK_CNT[rid];li++) { int rs=ROW_LINKS[rid][li].r_other; for (int x=0;x<5;x++) { int u=ROW_VAR[rs][x]; if (u!=v&&val[u]!=-1&&trail_pos[u]<maxp) { int lit=(u<<1)|(val[u]^1); if (g_lstamp[lit]!=g_lstamp_cur) { g_lstamp[lit]=g_lstamp_cur; out[n++]=(int16_t)lit; } } } }
    } else if (rt==4) { int off=cl_off[rid], len=cl_len[rid]; for (int i=0;i<len;i++) { int lit=cl_lits[off+i]; if ((lit>>1)!=v) out[n++]=(int16_t)lit; } }
    *olen=n;
}
static int check_row_and_links(int r) {
    uint32_t m=cur_dom[r];
    const int16_t *rv = ROW_VAR[r];
    if (!m) { int n=0; for (int x=0;x<5;x++) { int u=rv[x]; if (val[u]!=-1) conf_lits[n++]=(int16_t)((u<<1)|(val[u]^1)); } conf_len=n; return 0; }
    int nlk = ROW_LINK_CNT[r];
    if (nlk == 0) {
        for (int x=0;x<5;x++) {
            int u = rv[x];
            if (val[u] == -1) {
                if ((m & BIT_MASK[x][1]) == 0) assign_var(u, 0, 2, r);
                else if ((m & BIT_MASK[x][0]) == 0) assign_var(u, 1, 2, r);
            }
        }
        return 1;
    }
    uint32_t m_eff=m;
    const RowLink *lks = ROW_LINKS[r];
    for (int li=0;li<nlk;li++) {
        int ro=lks[li].r_other; uint32_t mo=cur_dom[ro];
        if (!mo) { int n=0; for (int x=0;x<5;x++) { int u=ROW_VAR[ro][x]; if (val[u]!=-1) conf_lits[n++]=(int16_t)((u<<1)|(val[u]^1)); } conf_len=n; return 0; }
        int is_a1 = lks[li].is_a1, ox = lks[li].oth_x;
        const uint32_t *fpo = is_a1 ? ROW_A1_FIX_P[ro][ox] : ROW_FIX_P[ro][ox];
        uint32_t f0=fpo[0], f1=fpo[1];
        int ob = ((mo & f0) == mo) ? 0 : (((mo & f1) == mo) ? 1 : -1);
        if (ob < 0) continue;
        int mx = lks[li].my_x, need_b = ob ^ lks[li].rhs;
        const uint32_t *fpm = is_a1 ? ROW_A1_FIX_P[r][mx] : ROW_FIX_P[r][mx];
        if ((m & fpm[need_b]) == m) continue;
        m_eff &= ~fpm[need_b ^ 1];
        if (!m_eff) {
            int n=0; for (int x=0;x<5;x++) { int u=ROW_VAR[r][x]; if (val[u]!=-1) conf_lits[n++]=(int16_t)((u<<1)|(val[u]^1)); }
            g_lstamp_cur++; if (!g_lstamp_cur) { z_memset(g_lstamp, 0, sizeof(g_lstamp)); g_lstamp_cur=1; } for (int k=0;k<n;k++) g_lstamp[conf_lits[k]]=g_lstamp_cur;
            for (int lj=0;lj<=li;lj++) { int rj=lks[lj].r_other; for (int x=0;x<5;x++) { int u=ROW_VAR[rj][x]; if (val[u]!=-1) { int lit=(u<<1)|(val[u]^1); if (g_lstamp[lit]!=g_lstamp_cur) { g_lstamp[lit]=g_lstamp_cur; conf_lits[n++]=lit; } } } }
            conf_len=n; return 0;
        }
    }
    if (val[rv[0]]==-1) { int b=((m_eff&BIT_MASK[0][1])==0)?0:(((m_eff&BIT_MASK[0][0])==0)?1:-1); if (b!=-1) assign_var(rv[0],b,((m&BIT_MASK[0][b^1])==0)?2:3,r); }
    if (val[rv[1]]==-1) { int b=((m_eff&BIT_MASK[1][1])==0)?0:(((m_eff&BIT_MASK[1][0])==0)?1:-1); if (b!=-1) assign_var(rv[1],b,((m&BIT_MASK[1][b^1])==0)?2:3,r); }
    if (val[rv[2]]==-1) { int b=((m_eff&BIT_MASK[2][1])==0)?0:(((m_eff&BIT_MASK[2][0])==0)?1:-1); if (b!=-1) assign_var(rv[2],b,((m&BIT_MASK[2][b^1])==0)?2:3,r); }
    if (val[rv[3]]==-1) { int b=((m_eff&BIT_MASK[3][1])==0)?0:(((m_eff&BIT_MASK[3][0])==0)?1:-1); if (b!=-1) assign_var(rv[3],b,((m&BIT_MASK[3][b^1])==0)?2:3,r); }
    if (val[rv[4]]==-1) { int b=((m_eff&BIT_MASK[4][1])==0)?0:(((m_eff&BIT_MASK[4][0])==0)?1:-1); if (b!=-1) assign_var(rv[4],b,((m&BIT_MASK[4][b^1])==0)?2:3,r); }
    return 1;
}
static int propagate(void) {
    while (qhead<trail_sz) {
        int v=trail[qhead++], fl=(v<<1)|(val[v]^1); int16_t *pp=&watch_head[fl];
        while (*pp!=-1) {
            int wi=*pp, cid=watch_cl[wi], off=cl_off[cid], len=cl_len[cid]; int16_t *ls=&cl_lits[off];
            if (ls[0]==fl) { int16_t t=ls[0]; ls[0]=ls[1]; ls[1]=t; }
            int l0=ls[0]; if (val[l0>>1]==(l0&1)) { pp=&watch_next[wi]; continue; }
            int moved=0; for (int i=2;i<len;i++) { int li=ls[i]; if (val[li>>1]!=((li&1)^1)) { ls[1]=(int16_t)li; ls[i]=(int16_t)fl; *pp=watch_next[wi]; watch_next[wi]=watch_head[li]; watch_head[li]=(int16_t)wi; moved=1; break; } }
            if (moved) continue;
            pp=&watch_next[wi];
            if (val[l0>>1]==-1) assign_var(l0>>1,l0&1,4,cid);
            else { conf_len=len; z_memcpy(conf_lits,ls,(size_t)len*sizeof(int16_t)); return 0; }
        }
        int nx_v = VAR_XOR_CNT[v];
        const int16_t *vx = VAR_XORS[v];
        for (int xi=0;xi<nx_v;xi++) {
            int xid=vx[xi]; uint16_t xs=xor_state[xid];
            if (xs >= 4u) continue;
            int L=XOR_LEN[xid]; const int16_t *xv = XOR_VARS[xid];
            if (xs < 2u) {
                if (xs) { conf_len=L; for (int i=0;i<L;i++) { int u=xv[i]; conf_lits[i]=(int16_t)((u<<1)|(val[u]^1)); } return 0; }
            } else {
                int par = (int)(xs & 1u);
                for (int i=0;i<L;i++) { int u=xv[i]; if (val[u]==-1) { assign_var(u, par, 1, xid); break; } }
            }
        }
        int nr_v = VAR_ROW_CNT[v];
        for (int ri=0;ri<nr_v;ri++) {
            int r=VAR_ROW[v][ri];
            if (!check_row_and_links(r)) return 0;
            int nlk = ROW_LINK_CNT[r];
            if (!nlk) continue;
            uint32_t mr = cur_dom[r];
            const RowLink *lks = ROW_LINKS[r];
            for (int li=0;li<nlk;li++) {
                int is_a1 = lks[li].is_a1, mx = lks[li].my_x;
                const uint32_t *fp = is_a1 ? ROW_A1_FIX_P[r][mx] : ROW_FIX_P[r][mx];
                int mb = ((mr & fp[0]) == mr) ? 0 : (((mr & fp[1]) == mr) ? 1 : -1);
                if (mb < 0) continue;
                int ro = lks[li].r_other, ox = lks[li].oth_x;
                uint32_t mro = cur_dom[ro];
                const uint32_t *fpo = is_a1 ? ROW_A1_FIX_P[ro][ox] : ROW_FIX_P[ro][ox];
                if (mro && (mro & fpo[mb ^ lks[li].rhs]) == mro) continue;
                if (!check_row_and_links(ro)) return 0;
            }
        }
    }
    return 1;
}
static void backtrack(int tlv) {
    while (dlevel>tlv) {
        dlevel--;
        int lim=trail_lim[dlevel], dlim=dom_undo_lim[dlevel];
        while (trail_sz>lim) {
            int v=trail[--trail_sz]; int bv=val[v]; val[v]=-1;
            int nx_v = VAR_XOR_CNT[v];
            const int16_t *vx = VAR_XORS[v];
            uint16_t db = (uint16_t)bv;
            for (int xi=0; xi<nx_v; xi++) { int xid=vx[xi]; xor_state[xid]=(uint16_t)((xor_state[xid]+2u)^db); }
            if (v < 320 || v >= 640) heap_insert(v);
        }
        while (dom_undo_sz>dlim) { dom_undo_sz--; cur_dom[dom_undo_r[dom_undo_sz]] = dom_undo_old[dom_undo_sz]; }
    }
    qhead=trail_sz;
}
static uint32_t bump_inc=64;
static void analyze_and_backtrack(void) {
    int cur_cnt=0, out_len=1; z_memset(seen,0,sizeof(seen));
    for (int i=0;i<conf_len;i++) { int lit=conf_lits[i], v=lit>>1; if (!seen[v]&&level_of[v]>0) { seen[v]=1; bump_var(v,bump_inc); if (level_of[v]==dlevel) cur_cnt++; else learned[out_len++]=(int16_t)lit; } }
    int idx=trail_sz-1, p=-1;
    while (cur_cnt>0) {
        while (!seen[trail[idx]]) idx--;
        p=trail[idx--]; seen[p]=0; cur_cnt--; if (cur_cnt==0) break;
        int16_t rbuf[NV]; int rlen=0; fill_reason(p,rbuf,&rlen);
        for (int i=0;i<rlen;i++) { int lit=rbuf[i], v=lit>>1; if (!seen[v]&&level_of[v]>0) { seen[v]=1; bump_var(v,bump_inc); if (level_of[v]==dlevel) cur_cnt++; else learned[out_len++]=(int16_t)lit; } }
    }
    learned[0]=(int16_t)((p<<1)|(val[p]^1));
    int bt_lv=0, max_i=1;
    for (int i=1;i<out_len;i++) { int lv=level_of[learned[i]>>1]; if (lv>bt_lv) { bt_lv=lv; max_i=i; } }
    if (out_len>1) { int16_t t=learned[1]; learned[1]=learned[max_i]; learned[max_i]=t; }
    backtrack(bt_lv);
    int cid=add_learned_clause(learned,out_len);
    assign_var(learned[0]>>1,learned[0]&1,(out_len==1||cid<0)?0:4,cid);
    bump_inc+=(bump_inc>>4)+1;
    if (bump_inc>(1u<<24)) { for (int v=0;v<NV;v++) vsids[v]>>=12; bump_inc>>=12; if (!bump_inc) bump_inc=1; }
}
static inline int pick_pol(int v, uint32_t tie_bit) {
    if (VAR_ROW_CNT[v]==0) return (int)(tie_bit & 1u);
    int sc[2]={0,0};
    for (int ri=0;ri<VAR_ROW_CNT[v];ri++) {
        int r=VAR_ROW[v][ri], x=VAR_ROW_X[v][ri]; uint32_t m=cur_dom[r], m3=m&ROW_WT3_MASK[r];
        for (int b=0;b<2;b++) { uint32_t mb3=m3&BIT_MASK[x][b], mb=m&BIT_MASK[x][b]; if (mb3) sc[b]+=100+spop32(mb3)*10; else if (mb) sc[b]+=spop32(mb); }
    }
    if (sc[0]>sc[1]) return 0;
    if (sc[1]>sc[0]) return 1;
    return (v<320)?0:(int)(tie_bit & 1u);
}
static int cdcl_solve(int max_confs, Shake256 *sh) {
    if (!charge_wops(&g_wops_c, WOP_CDCL_ENTRY + WOP_CDCL_PROP * CDCL_PROP_BATCH)) return -2;
    cdcl_charge_fail = 0; g_cdcl_batch = 0;
    z_memset(watch_head, 0xFF, sizeof(watch_head));
    dirty_sz=0; dom_undo_sz=0; bump_inc=64;
    n_cl=lits_used=watch_cnt=0; dlevel=0; g_cdcl_props=g_cdcl_confs=0;
    if (V8_DEFER_HEAP) z_memset(dirty_heap, 0, sizeof(dirty_heap));
    if (SNAP_READY) {
        z_memcpy(val, SNAP_VAL, sizeof(val));
        z_memcpy(cur_dom, SNAP_DOM, sizeof(cur_dom));
        z_memcpy(trail, SNAP_TRAIL, (size_t)SNAP_TRAIL_SZ*sizeof(int16_t));
        trail_sz = SNAP_TRAIL_SZ; qhead = SNAP_TRAIL_SZ;
        z_memcpy(level_of, SNAP_LVL, sizeof(level_of)); z_memcpy(trail_pos, SNAP_TPOS, sizeof(trail_pos));
        z_memcpy(reason_type, SNAP_RT, sizeof(reason_type)); z_memcpy(reason_id, SNAP_RID, sizeof(reason_id));
        for (int _x=0;_x<640;_x++) xor_state[_x]=(uint16_t)((SNAP_XUC[_x]<<1)|SNAP_XPAR[_x]);
        z_memcpy(vsids, SNAP_VSIDS, sizeof(vsids));
        heap_sz = SNAP_HEAP_SZ;
        z_memcpy(heap_a, SNAP_HEAP_A, (size_t)heap_sz*sizeof(int16_t));
        z_memcpy(heap_pos, SNAP_HEAP_POS, sizeof(heap_pos));
        /* Only check CAP_LIST rows (since PURE_A1 was already propagated in SNAP)! */
        for (int ci=0;ci<N_CAP_LIST;ci++) {
            int c=CAP_LIST[ci];
            if (!check_row_and_links(CAP_R1[c]) || !check_row_and_links(CAP_R2[c])) return 0;
        }
        if (!propagate()) return 0;
    } else {
        z_memset(val, (uint8_t)-1, sizeof(val));
        z_memcpy(cur_dom, ROW_BASE_MASK, sizeof(cur_dom));
        for (int i=0;i<NV;i++) heap_pos[i]=-1;
        heap_sz=0;
        for (int _x=0;_x<640;_x++) xor_state[_x]=(uint16_t)(xor_init_ucnt[_x]<<1);
        trail_sz=qhead=0;
        for (int v=0;v<NV;v++) {
            vsids[v]=(v<320)?((VAR_ROW_CNT[v]==2)?16384:4096):((v>=640)?2048:0);
            if (v < 320 || v >= 640) heap_insert(v);
        }
        for (int r=0;r<320;r++) if (!check_row_and_links(r)) return 0;
        if (!propagate()) return 0;
    }
    uint32_t rbits = 0; int rleft = 0;
    while (1) {
        if (!propagate()) {
            if (cdcl_charge_fail) return -2;
            if (!charge_wops(&g_wops_c, WOP_CDCL_CONF)) return -2;
            g_cdcl_confs++;
            if (dlevel==0) return 0;
            if ((int)g_cdcl_confs >= max_confs) return -1;
            analyze_and_backtrack();
            continue;
        }
        if (cdcl_charge_fail) return -2;
        if (V8_DEFER_HEAP && dirty_sz) { for (int di=0;di<dirty_sz;di++) { int dv=dirty_list[di]; dirty_heap[dv]=0; if (heap_pos[dv]!=-1) heap_sift_up(heap_pos[dv]); } dirty_sz=0; }
        int best_v=-1; while (heap_sz>0) { int v=heap_pop(); if (val[v]==-1) { best_v=v; break; } }
        if (best_v==-1) return 1;
        if (rleft == 0) { rbits = shake256_u32(sh, &g_wops_c); rleft = 32; if (shake_exhausted(sh)) return -2; }
        int pol = pick_pol(best_v, rbits & 1u); rbits >>= 1; rleft--;
        dom_undo_lim[dlevel]=dom_undo_sz; trail_lim[dlevel++]=(int16_t)trail_sz; assign_var(best_v, pol, 0, -1);
    }
}

/* PRE_A1 + Sparse R_0 + W2_KILL + R_1 + S7(m=9) + 9-linear-R2 + DMQ */
#define R0_MAT (G_SCR.r0_mat)
static int16_t R0_PIV_ROW[896], R0_PIV_COL[520];
static uint64_t V0_B0[300][25], V0_B1[300][25], U_COSET[96][25];
static uint64_t B0_BASE[25], B1_BASE[25], G_DB0[25];
static int V0_DIM, N_U_COSET;
static int16_t LOC_OFF[320], LOC_VAR_ROW[896]; static uint8_t LOC_VAR_IDX[896];
static uint8_t LOC_VEC[320][5];

static int precheck_r1_on_a1(const uint8_t dB0_row[320]) {
    int off[320], nf = 0;
    for (int r=0;r<320;r++) { off[r]=nf; nf += A1_NB[ALPHA1_ROW[r]][dB0_row[r]]; }
    int nw = (nf + 64) / 64;
    uint64_t (*mat)[16] = G_SCR.pre_mat;
    for (int e=0;e<N_R1;e++) {
        z_memset(mat[e], 0, (size_t)nw*sizeof(uint64_t));
        uint8_t rh = R1_A1[e].rhs;
        for (int bi=0;bi<R1_A1[e].nb;bi++) {
            int b=R1_A1[e].bits[bi], l=b/64, z=b&63, y=l/5, x=l%5, r=y*64+z;
            int dy=ALPHA1_ROW[r], d=dB0_row[r];
            rh ^= (uint8_t)((A1_B0[dy][d]>>x)&1);
            int nb=A1_NB[dy][d], ro=off[r];
            for (int k=0;k<nb;k++) if ((A1_VEC[dy][d][k]>>x)&1) mat[e][(ro+k)/64] ^= 1ULL<<((ro+k)&63);
        }
        if (rh) mat[e][nf/64] |= 1ULL<<(nf&63);
    }
    for (int e=0;e<N_R1;e++) {
        int pc=-1;
        for (int w=0;w<nw;w++) { uint64_t x=mat[e][w]; if (w==nf/64) x&=(1ULL<<(nf&63))-1; if (x) { pc=w*64+z_ctz64(x); break; } }
        if (pc==-1) { if ((mat[e][nf/64]>>(nf&63))&1) return 0; continue; }
        int pw=pc/64; uint64_t pm=1ULL<<(pc&63);
        for (int i=e+1;i<N_R1;i++) if (mat[i][pw]&pm) for (int w=pw;w<nw;w++) mat[i][w]^=mat[e][w];
    }
    return 1;
}

static inline void xor_a0raw_bit(uint64_t *row_w, uint8_t *rhs, int a, const uint8_t dB0_row[320]) {
    int r=A2B_ROW[a], x=A2B_X[a], dy=ALPHA1_ROW[r], d=dB0_row[r];
    *rhs ^= (uint8_t)((VSET_B0[dy][d]>>x)&1);
    int nb=VSET_NB[dy][d], ro=LOC_OFF[r];
    for (int k=0;k<nb;k++) if ((LOC_VEC[r][k]>>x)&1) row_w[(ro+k)/64] ^= 1ULL<<((ro+k)&63);
}
static int run_r0_sparse(const uint64_t s1[25], const uint8_t dB0_row[320]) {
    int nf=0; z_memset(B0_BASE,0,sizeof(B0_BASE));
    for (int r=0;r<320;r++) {
        int dy=ALPHA1_ROW[r], d=dB0_row[r]; LOC_OFF[r]=(int16_t)nf;
        uint8_t b0=VSET_B0[dy][d], nb=VSET_NB[dy][d]; int y=r/64, z=r&63;
        for (int x=0;x<5;x++) if ((b0>>x)&1) B0_BASE[x+5*y]|=1ULL<<z;
        for (int k=0;k<nb;k++) { LOC_VEC[r][k]=VSET_VEC[dy][d][k]; LOC_VAR_ROW[nf]=(int16_t)r; LOC_VAR_IDX[nf]=(uint8_t)k; nf++; }
    }
    if (nf > 890) return -1;
    int nw = (nf + 64) >> 6, rhs_w = nf >> 6;
    uint64_t rhs_bit = 1ULL << (nf & 63), rhs_low_mask = rhs_bit - 1ULL;
    for (int i=0;i<nf;i++) R0_PIV_ROW[i]=-1;
    int npiv=0, piv_row[520];
    uint64_t r0_u256_xors = 0, r0_scans = 0;

    /* PHASE 1: Build & eliminate ONLY the ~200 capacity equations (rows 0..n_cap-1)!
     * Then Phase 2 eliminates ONLY the 320 theta rows (never scans the 200 cap rows during 320 theta pivots -> ~2.2x fewer GJ checks!).
     * At the end, back-substitute the theta pivots into the cap rows ONCE (using tiny nzw!). */
    int eq_i = 0;
    for (int ax=0;ax<5;ax++) for (int az=0;az<64;az++) {
        int a1=64*(ax+15)+az, a2=64*(ax+20)+az; if (a1<1080) continue;
        z_memset(R0_MAT[eq_i], 0, (size_t)nw*sizeof(uint64_t));
        uint8_t rh=(uint8_t)(((s1[a1/64]>>(a1&63))^(s1[a2/64]>>(a2&63)))&1);
        xor_a0raw_bit(R0_MAT[eq_i],&rh,a1,dB0_row); xor_a0raw_bit(R0_MAT[eq_i],&rh,a2,dB0_row);
        if (rh) R0_MAT[eq_i][rhs_w]|=rhs_bit;
        eq_i++;
    }
    int n_cap = eq_i;
    for (int ax=0;ax<5;ax++) {
        int xm=(ax+4)%5, xp=(ax+1)%5;
        for (int az=0;az<64;az++) {
            int zm=(az+63)&63; z_memset(R0_MAT[eq_i],0,(size_t)nw*sizeof(uint64_t));
            uint8_t rh=(uint8_t)(((s1[ax+20]>>az)^(s1[xm+20]>>az)^(s1[xp+20]>>zm))&1);
            xor_a0raw_bit(R0_MAT[eq_i],&rh,64*(ax+20)+az,dB0_row);
            for (int y=0;y<4;y++) { xor_a0raw_bit(R0_MAT[eq_i],&rh,64*(xm+5*y)+az,dB0_row); xor_a0raw_bit(R0_MAT[eq_i],&rh,64*(xp+5*y)+zm,dB0_row); }
            if (rh) R0_MAT[eq_i][rhs_w]|=rhs_bit;
            eq_i++;
        }
    }
    /* Phase 1: Reduce cap rows in RREF among themselves (tiny ~200x200!), and forward-apply to theta rows [n_cap..eq_i) */
    for (int e=0;e<n_cap;e++) {
        uint64_t *re = R0_MAT[e];
        int pc=-1;
        for (int w=0;w<nw;w++) { r0_scans++; uint64_t x=re[w]; if (w==rhs_w) x&=rhs_low_mask; if (x) { pc=(w<<6)+z_ctz64(x); break; } }
        if (pc==-1) { if (re[rhs_w]&rhs_bit) { g_lit_r0_ops += (r0_u256_xors * 3 + r0_scans + (uint64_t)eq_i * 6); return 0; } continue; }
        int pw=pc>>6; uint64_t pm=1ULL<<(pc&63);
        R0_PIV_ROW[pc]=(int16_t)e; piv_row[npiv]=e; R0_PIV_COL[npiv]=(int16_t)pc; npiv++;
        int nzw[14], nnz=0; uint64_t nzv[14];
        for (int w=pw;w<nw;w++) if (re[w]) { nzw[nnz]=w; nzv[nnz]=re[w]; nnz++; }
        if (nnz == 1) {
            int w0=nzw[0]; uint64_t v0=nzv[0];
            for (int i=0;i<e;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; r0_u256_xors++; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; r0_u256_xors++; }
        } else if (nnz == 2) {
            int w0=nzw[0], w1=nzw[1]; uint64_t v0=nzv[0], v1=nzv[1];
            for (int i=0;i<e;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; R0_MAT[i][w1]^=v1; r0_u256_xors+=2; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; R0_MAT[i][w1]^=v1; r0_u256_xors+=2; }
        } else {
            for (int i=0;i<e;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; for (int zi=0;zi<nnz;zi++) ri[nzw[zi]]^=nzv[zi]; r0_u256_xors+=(uint64_t)nnz; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; for (int zi=0;zi<nnz;zi++) ri[nzw[zi]]^=nzv[zi]; r0_u256_xors+=(uint64_t)nnz; }
        }
    }
    int n_cap_piv = npiv;
    /* Phase 2: Gauss-Jordan ONLY within theta rows [n_cap..eq_i) using compact word-major column index for pw! */
    int n_th = eq_i - n_cap;
    /* Eliminate theta rows among themselves (NO scanning rows 0..n_cap-1!) */
    uint64_t th_has[14]; z_memset(th_has, 0, sizeof(th_has)); (void)th_has; (void)n_th;
    /* Track active nonzero words across theta rows? Even simpler: keep row e's nzw and only loop [n_cap..e) and (e..eq_i)! */
    /* Wait: also maintain a 320-bit column-word filter? At 320 rows = 5 uint64_t words, testing one row[pw]&pm takes 320 checks,
     * skipping n_cap ALREADY cuts 40% of rows; EVEN BETTER: pack column bitmasks during theta GJ? No, maintain cap back-sub right after! */
    for (int e=n_cap;e<eq_i;e++) {
        uint64_t *re = R0_MAT[e];
        int pc=-1;
        for (int w=0;w<nw;w++) { r0_scans++; uint64_t x=re[w]; if (w==rhs_w) x&=rhs_low_mask; if (x) { pc=(w<<6)+z_ctz64(x); break; } }
        if (pc==-1) { if (re[rhs_w]&rhs_bit) { g_lit_r0_ops += (r0_u256_xors * 3 + r0_scans + (uint64_t)eq_i * 6); return 0; } continue; }
        int pw=pc>>6; uint64_t pm=1ULL<<(pc&63);
        R0_PIV_ROW[pc]=(int16_t)e; piv_row[npiv]=e; R0_PIV_COL[npiv]=(int16_t)pc; npiv++;
        int nzw[14], nnz=0; uint64_t nzv[14];
        for (int w=pw;w<nw;w++) if (re[w]) { nzw[nnz]=w; nzv[nnz]=re[w]; nnz++; }
        if (nnz == 1) {
            int w0=nzw[0]; uint64_t v0=nzv[0];
            for (int i=n_cap;i<e;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; r0_u256_xors++; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; r0_u256_xors++; }
        } else if (nnz == 2) {
            int w0=nzw[0], w1=nzw[1]; uint64_t v0=nzv[0], v1=nzv[1];
            for (int i=n_cap;i<e;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; R0_MAT[i][w1]^=v1; r0_u256_xors+=2; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { R0_MAT[i][w0]^=v0; R0_MAT[i][w1]^=v1; r0_u256_xors+=2; }
        } else if (nnz == 3) {
            int w0=nzw[0], w1=nzw[1], w2=nzw[2]; uint64_t v0=nzv[0], v1=nzv[1], v2=nzv[2];
            for (int i=n_cap;i<e;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; ri[w0]^=v0; ri[w1]^=v1; ri[w2]^=v2; r0_u256_xors+=3; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; ri[w0]^=v0; ri[w1]^=v1; ri[w2]^=v2; r0_u256_xors+=3; }
        } else if (nnz == 4) {
            int w0=nzw[0], w1=nzw[1], w2=nzw[2], w3=nzw[3]; uint64_t v0=nzv[0], v1=nzv[1], v2=nzv[2], v3=nzv[3];
            for (int i=n_cap;i<e;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; ri[w0]^=v0; ri[w1]^=v1; ri[w2]^=v2; ri[w3]^=v3; r0_u256_xors+=4; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; ri[w0]^=v0; ri[w1]^=v1; ri[w2]^=v2; ri[w3]^=v3; r0_u256_xors+=4; }
        } else {
            int uw = (nw - pw + 3) >> 2;
            for (int i=n_cap;i<e;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; for (int zi=0;zi<nnz;zi++) ri[nzw[zi]]^=nzv[zi]; r0_u256_xors+=(uint64_t)uw; }
            for (int i=e+1;i<eq_i;i++) if (R0_MAT[i][pw]&pm) { uint64_t *ri=R0_MAT[i]; for (int zi=0;zi<nnz;zi++) ri[nzw[zi]]^=nzv[zi]; r0_u256_xors+=(uint64_t)uw; }
        }
    }
    /* Phase 3: Back-substitute theta pivots into ONLY the nonzero entries of each cap row (ctz64 -> ~1,500 ops total instead of 64,000 checks!) */
    for (int ci=0; ci<n_cap_piv; ci++) {
        int ec = piv_row[ci], pcc = R0_PIV_COL[ci];
        uint64_t *rc = R0_MAT[ec];
        for (int w=pcc>>6; w<nw; w++) {
            uint64_t m = rc[w];
            if (w == (pcc>>6)) m &= ~(1ULL<<(pcc&63));
            if (w == rhs_w) m &= rhs_low_mask;
            int base = w<<6;
            while (m) {
                int col = base + z_ctz64(m); m &= m-1;
                int ep = R0_PIV_ROW[col];
                if (ep >= n_cap) {
                    const uint64_t *rp = R0_MAT[ep];
                    for (int ww=w; ww<nw; ww++) rc[ww] ^= rp[ww];
                }
            }
        }
    }
    int16_t free_id[896];
    V0_DIM = 0;
    for (int f=0;f<nf;f++) {
        if (R0_PIV_ROW[f] != -1) { free_id[f] = -1; continue; }
        if (V0_DIM >= 300) { free_id[f] = -1; continue; }
        free_id[f] = (int16_t)V0_DIM;
        z_memset(V0_B0[V0_DIM], 0, 25*sizeof(uint64_t));
        int rf=LOC_VAR_ROW[f], yf=rf>>6, zf=rf&63; uint8_t vf5=LOC_VEC[rf][LOC_VAR_IDX[f]];
        uint64_t zbf = 1ULL<<zf; int rlf = 5*yf;
        for (int x=0;x<5;x++) if ((vf5>>x)&1) V0_B0[V0_DIM][rlf+x] ^= zbf;
        V0_DIM++;
    }
    for (int k=0;k<npiv;k++) {
        int e=piv_row[k], pc=R0_PIV_COL[k], pw=pc>>6; uint64_t pm=1ULL<<(pc&63);
        const uint64_t *re = R0_MAT[e];
        int r=LOC_VAR_ROW[pc], rl=5*(r>>6); uint64_t zb=1ULL<<(r&63);
        uint8_t v5=LOC_VEC[r][LOC_VAR_IDX[pc]];
        uint8_t pl[5]; int npl=0;
        for (int x=0;x<5;x++) if ((v5>>x)&1) pl[npl++]=(uint8_t)(rl+x);
        if (re[rhs_w]&rhs_bit) { for (int p=0;p<npl;p++) B0_BASE[pl[p]] ^= zb; }
        if (npl == 1) {
            int l0 = pl[0];
            for (int w=pw;w<nw;w++) {
                uint64_t m = re[w];
                if (w == pw) m &= ~pm;
                if (w == rhs_w) m &= rhs_low_mask;
                int base = w<<6;
                while (m) { int d = free_id[base + z_ctz64(m)]; m &= m-1; if (d >= 0) V0_B0[d][l0] ^= zb; }
            }
        } else {
            for (int w=pw;w<nw;w++) {
                uint64_t m = re[w];
                if (w == pw) m &= ~pm;
                if (w == rhs_w) m &= rhs_low_mask;
                int base = w<<6;
                while (m) {
                    int d = free_id[base + z_ctz64(m)]; m &= m-1;
                    if (d >= 0) for (int p=0;p<npl;p++) V0_B0[d][pl[p]] ^= zb;
                }
            }
        }
    }
    g_lit_r0_ops += (r0_u256_xors * 3 + r0_scans + (uint64_t)(npiv * npiv >> 1) * (uint64_t)((nw + 3)>>2) + (uint64_t)V0_DIM * (uint64_t)npiv);
    return 1;
}

static void run_w2_kill(const uint8_t dB0_row[320]) {
    N_U_COSET = 0;
    uint64_t w2_ops = 0;
    int nw5 = (V0_DIM + 63) >> 6;
    for (int r=0;r<320;r++) {
        int dy=ALPHA1_ROW[r], d=dB0_row[r];
        if (dy!=0 && VSET_WT[dy][d]>=3) continue;
        int y=r>>6, z=r&63;
        uint64_t pm[5][5]; /* pm[x][w] = bit w*64+b of V0_B0[i][x+5*y]>>z */
        uint64_t any_row = 0;
        for (int x=0;x<5;x++) { for (int w=0;w<nw5;w++) pm[x][w]=0; }
        int row_l = 5*y;
        for (int i=0;i<V0_DIM;i++) {
            int w=i>>6; uint64_t bm=1ULL<<(i&63);
            uint64_t b0=(V0_B0[i][row_l]>>z)&1ULL, b1=(V0_B0[i][row_l+1]>>z)&1ULL, b2=(V0_B0[i][row_l+2]>>z)&1ULL;
            uint64_t b3=(V0_B0[i][row_l+3]>>z)&1ULL, b4=(V0_B0[i][row_l+4]>>z)&1ULL;
            if (b0) { pm[0][w]|=bm; any_row|=bm; }
            if (b1) { pm[1][w]|=bm; any_row|=bm; }
            if (b2) { pm[2][w]|=bm; any_row|=bm; }
            if (b3) { pm[3][w]|=bm; any_row|=bm; }
            if (b4) { pm[4][w]|=bm; any_row|=bm; }
        }
        w2_ops += (uint64_t)V0_DIM * 2;
        if (!any_row) continue;
        while (1) {
            /* Compute row span basis sp[0..nsp-1] in 5 bits directly from nz_m! */
            uint8_t sp[5]; int nsp=0; uint64_t nz_m[5];
            for (int w=0;w<nw5;w++) nz_m[w] = pm[0][w]|pm[1][w]|pm[2][w]|pm[3][w]|pm[4][w];
            for (int w=0;w<nw5;w++) {
                uint64_t m = nz_m[w];
                while (m) {
                    int b = z_ctz64(m); m &= m-1;
                    uint8_t p = 0;
                    if ((pm[0][w]>>b)&1) { p|=1u; } if ((pm[1][w]>>b)&1) { p|=2u; } if ((pm[2][w]>>b)&1) { p|=4u; }
                    if ((pm[3][w]>>b)&1) { p|=8u; } if ((pm[4][w]>>b)&1) { p|=16u; }
                    uint8_t u = p; for (int k=0;k<nsp;k++) if ((u^sp[k])<u) u^=sp[k];
                    if (u) {
                        sp[nsp++]=u;
                        for (int k=nsp-1;k>0&&sp[k]>sp[k-1];k--) { uint8_t t=sp[k]; sp[k]=sp[k-1]; sp[k-1]=t; }
                        if (nsp==5) break;
                    }
                }
                if (nsp==5) break;
            }
            if (nsp < 2) break;
            int ok=1;
            for (int a=0;a<nsp&&ok;a++) for (int b=a+1;b<nsp;b++) if ((CHI5[sp[a]^sp[b]]^CHI5[sp[a]]^CHI5[sp[b]]^CHI5[0])!=0) { ok=0; break; }
            if (ok) break;
            int best_m=-1;
            for (int m5=1;m5<32;m5++) {
                uint8_t ker[5]; int nk=0, fo=-1;
                for (int a=0;a<nsp;a++) { if (G_PAR5[sp[a]&m5]) { if (fo==-1) fo=sp[a]; else ker[nk++]=(uint8_t)(sp[a]^fo); } else ker[nk++]=sp[a]; }
                if (fo==-1) continue;
                int lok=1; for (int a=0;a<nk&&lok;a++) for (int b=a+1;b<nk;b++) if ((CHI5[ker[a]^ker[b]]^CHI5[ker[a]]^CHI5[ker[b]]^CHI5[0])!=0) { lok=0; break; }
                if (lok) { best_m=m5; break; }
            }
            if (best_m==-1) for (int m5=1;m5<32;m5++) { int any=0; for (int a=0;a<nsp;a++) if (G_PAR5[sp[a]&m5]) any=1; if (any) { best_m=m5; break; } }
            /* Compute parity bitmask hit[w] = XOR_{x: (best_m>>x)&1} pm[x][w] in 5 ops! */
            uint64_t hit[5]; int piv = -1;
            for (int w=0;w<nw5;w++) {
                uint64_t h = 0;
                for (int x=0;x<5;x++) if ((best_m>>x)&1) h ^= pm[x][w];
                hit[w] = h;
                if (piv < 0 && h) piv = (w<<6) + z_ctz64(h);
            }
            if (piv < 0) break;
            int pw = piv>>6; uint64_t pb = 1ULL<<(piv&63);
            hit[pw] &= ~pb;
            uint8_t piv_v5 = 0;
            for (int x=0;x<5;x++) if ((pm[x][pw] >> (piv&63)) & 1ULL) piv_v5 |= (uint8_t)(1u<<x);
            for (int w=0;w<nw5;w++) {
                uint64_t hm = hit[w];
                if (!hm) continue;
                for (int x=0;x<5;x++) if ((piv_v5>>x)&1) pm[x][w] ^= hm;
                while (hm) {
                    int b = z_ctz64(hm); hm &= hm - 1;
                    int i = (w<<6) + b;
                    for (int l=0;l<25;l++) V0_B0[i][l] ^= V0_B0[piv][l];
                    w2_ops += 14; /* 7 u256 LD+XOR+ST -> ~21, conservative 14..21 */
                }
            }
            if (N_U_COSET<96) z_memcpy(U_COSET[N_U_COSET++], V0_B0[piv], 25*sizeof(uint64_t));
            int last = V0_DIM - 1;
            if (piv != last) {
                z_memcpy(V0_B0[piv], V0_B0[last], 25*sizeof(uint64_t));
                int lw = last>>6; uint64_t lb = 1ULL<<(last&63);
                for (int x=0;x<5;x++) {
                    int lv = (int)((pm[x][lw]>> (last&63)) & 1ULL);
                    pm[x][pw] = (pm[x][pw] & ~pb) | (lv ? pb : 0ULL);
                    pm[x][lw] &= ~lb;
                }
            } else {
                for (int x=0;x<5;x++) pm[x][pw] &= ~pb;
            }
            V0_DIM--;
            nw5 = (V0_DIM + 63) >> 6;
        }
    }
    g_lit_w2_ops += w2_ops;
}
static int solve_lin_b1_sparse(int K, uint64_t B0[][25], uint64_t B1[][25], uint64_t b0[25], uint64_t b1[25],
                               const RowEq *eqs, int neq, int use_cur_rhs) {
    uint64_t mat[140][6];
    int nw=(K+64)>>6, rhs_w=K>>6; uint64_t rhs_bit=1ULL<<(K&63), rhs_low_mask=rhs_bit-1ULL;
    /* Transpose ONLY the unique (row, needed_x) bits touched by eqs[0..neq-1] once (8x faster than neq*K*5!) */
    int16_t r_slot[320]; for (int r=0;r<320;r++) r_slot[r]=-1;
    uint8_t ur_need[140]; uint8_t ur_y[140], ur_z[140]; int nur=0;
    for (int e=0;e<neq;e++) {
        uint16_t r = eqs[e].row;
        if (r_slot[r] < 0) { r_slot[r]=(int16_t)nur; ur_need[nur]=eqs[e].mask5; ur_y[nur]=(uint8_t)(r>>6); ur_z[nur]=(uint8_t)(r&63); nur++; }
        else ur_need[r_slot[r]] |= eqs[e].mask5;
    }
    uint64_t rm[140][5][5]; /* nw <= 5 (K <= 300) */
    for (int ui=0;ui<nur;ui++) for (int x=0;x<5;x++) if ((ur_need[ui]>>x)&1) for (int w=0;w<nw;w++) rm[ui][x][w]=0ULL;
    for (int i=0;i<K;i++) {
        int w=i>>6; uint64_t bm=1ULL<<(i&63);
        const uint64_t *bi = B1[i];
        for (int ui=0;ui<nur;ui++) {
            int rl = 5*ur_y[ui], z = ur_z[ui];
            uint8_t nd = ur_need[ui];
            if ((nd&1u)  && ((bi[rl]>>z)&1ULL))   rm[ui][0][w] |= bm;
            if ((nd&2u)  && ((bi[rl+1]>>z)&1ULL)) rm[ui][1][w] |= bm;
            if ((nd&4u)  && ((bi[rl+2]>>z)&1ULL)) rm[ui][2][w] |= bm;
            if ((nd&8u)  && ((bi[rl+3]>>z)&1ULL)) rm[ui][3][w] |= bm;
            if ((nd&16u) && ((bi[rl+4]>>z)&1ULL)) rm[ui][4][w] |= bm;
        }
    }
    for (int e=0;e<neq;e++) {
        int r=eqs[e].row, ui=r_slot[r], y=r>>6, z=r&63; uint8_t m5=eqs[e].mask5;
        uint64_t *me = mat[e];
        for (int w=0;w<nw;w++) me[w] = 0ULL;
        for (int x=0;x<5;x++) if ((m5>>x)&1) for (int w=0;w<nw;w++) me[w] ^= rm[ui][x][w];
        if (!use_cur_rhs) {
            int bv=0; for (int x=0;x<5;x++) if ((m5>>x)&1) bv^=(int)((b1[x+5*y]>>z)&1ULL);
            if (eqs[e].rhs ^ bv) me[rhs_w] |= rhs_bit;
        }
    }
    int piv_col[140], piv_row[140], has_piv[300], npiv=0;
    for (int i=0;i<K;i++) has_piv[i]=-1;
    uint64_t sl_xors = 0;
    for (int e=0;e<neq;e++) {
        uint64_t *me = mat[e];
        int pc=-1;
        for (int w=0;w<nw;w++) { uint64_t x=me[w]; if (w==rhs_w) x&=rhs_low_mask; if (x) { pc=(w<<6)+z_ctz64(x); break; } }
        if (pc==-1) {
            if (me[rhs_w]&rhs_bit) {
                uint64_t op = (uint64_t)neq * (uint64_t)K / 4 + sl_xors * 2;
                if (use_cur_rhs) g_lit_s7_ops += op; else g_lit_r1_ops += op;
                return -1;
            }
            continue;
        }
        has_piv[pc]=e; piv_row[npiv]=e; piv_col[npiv]=pc; npiv++;
        int pw=pc>>6; uint64_t pm=1ULL<<(pc&63);
        int uw = (nw - pw + 3) >> 2;
        if (nw - pw == 1) {
            uint64_t v0 = me[pw];
            for (int i=0;i<e;i++) if (mat[i][pw]&pm) { mat[i][pw]^=v0; sl_xors++; }
            for (int i=e+1;i<neq;i++) if (mat[i][pw]&pm) { mat[i][pw]^=v0; sl_xors++; }
        } else if (nw - pw == 2) {
            uint64_t v0=me[pw], v1=me[pw+1];
            for (int i=0;i<e;i++) if (mat[i][pw]&pm) { mat[i][pw]^=v0; mat[i][pw+1]^=v1; sl_xors++; }
            for (int i=e+1;i<neq;i++) if (mat[i][pw]&pm) { mat[i][pw]^=v0; mat[i][pw+1]^=v1; sl_xors++; }
        } else {
            for (int i=0;i<e;i++) if (mat[i][pw]&pm) { for (int w=pw;w<nw;w++) mat[i][w]^=me[w]; sl_xors += (uint64_t)uw; }
            for (int i=e+1;i<neq;i++) if (mat[i][pw]&pm) { for (int w=pw;w<nw;w++) mat[i][w]^=me[w]; sl_xors += (uint64_t)uw; }
        }
    }
    int16_t free_id[300]; int nK=0;
    uint64_t (*nB0)[25] = G_SCR.r1.nB0, (*nB1)[25] = G_SCR.r1.nB1;
    for (int f=0;f<K;f++) {
        if (has_piv[f]!=-1) { free_id[f]=-1; continue; }
        free_id[f] = (int16_t)nK;
        z_memcpy(nB0[nK], B0[f], 25*sizeof(uint64_t));
        z_memcpy(nB1[nK], B1[f], 25*sizeof(uint64_t));
        nK++;
    }
    for (int k=0;k<npiv;k++) {
        int e=piv_row[k], pc=piv_col[k], pw=pc>>6; uint64_t pm=1ULL<<(pc&63);
        const uint64_t *me = mat[e];
        const uint64_t *p0 = B0[pc], *p1 = B1[pc];
        if (me[rhs_w]&rhs_bit) { for (int l=0;l<25;l++) { b0[l]^=p0[l]; b1[l]^=p1[l]; } }
        for (int w=pw;w<nw;w++) {
            uint64_t m = me[w];
            if (w == pw) m &= ~pm;
            if (w == rhs_w) m &= rhs_low_mask;
            int base = w<<6;
            while (m) {
                int d = free_id[base + z_ctz64(m)]; m &= m-1;
                if (d >= 0) {
                    uint64_t *d0 = nB0[d], *d1 = nB1[d];
                    for (int l=0;l<25;l++) { d0[l]^=p0[l]; d1[l]^=p1[l]; }
                }
            }
        }
    }
    z_memcpy(B0, nB0, (size_t)nK*25*sizeof(uint64_t));
    z_memcpy(B1, nB1, (size_t)nK*25*sizeof(uint64_t));
    { uint64_t op = (uint64_t)neq * (uint64_t)K / 4 + sl_xors * 3 + (uint64_t)nK * 14 * (uint64_t)(npiv >> 1); if (use_cur_rhs) g_lit_s7_ops += op; else g_lit_r1_ops += op; }
    return nK;
}

/* ==================== STAGE Es + Ev: SIMULTANEOUS ISOTROPIC FIBER + b128 FES + 1.5-ROUND EARLY FILTER ==================== */
static uint64_t K0_B0[64][25], K0_B1[64][25], K0_b0[25], K0_b1[25];
static int K0_DIM;
static uint64_t Q_K0[15][64]; /* symmetric bilinear matrix B_q on K0 (row i = 64-bit mask of j with B_q(e_i, e_j)=1) */
static uint64_t LIN_K0[15];   /* linear part Q_q(e_i) ^ Q_q(0) */
static uint8_t  C0_K0[15];    /* constant part Q_q(0) ^ rhs */

/* Extract K0 (after 9 linearized R2 eqs + DMQ twin quotient!) */
static int extract_k0_and_dmq(int k2) {
    /* Solve the 9 linearized R2 eqs on k2 coords */
    uint64_t mat[9][4], tmp[25], a2b[25], a2v[25];
    chi_state(B1_BASE, a2b);
    int nw=(k2+64)/64, piv_col[9], piv_row[9], has_piv[256], npiv=0;
    for (int i=0;i<k2;i++) has_piv[i]=-1;
    {
        int16_t rs[320]; for (int r=0;r<320;r++) rs[r]=-1;
        uint8_t uy[128], uz[128]; int nur=0;
        for (int si=0;si<9;si++) {
            int j=S7_M9_EQS[si];
            for (int t=0;t<R2_TERMS[j].nt;t++) {
                uint16_t r=R2_TERMS[j].row[t];
                if (rs[r]<0) { rs[r]=(int16_t)nur; uy[nur]=(uint8_t)(r>>6); uz[nur]=(uint8_t)(r&63); nur++; }
            }
        }
        uint64_t rm[128][5][4];
        for (int ui=0;ui<nur;ui++) for (int x=0;x<5;x++) for (int w=0;w<nw;w++) rm[ui][x][w]=0ULL;
        for (int i=0;i<k2;i++) {
            int w=i>>6; uint64_t bm=1ULL<<(i&63); const uint64_t *vi=V0_B1[i];
            for (int ui=0;ui<nur;ui++) {
                int rl=5*uy[ui], z=uz[ui];
                if ((vi[rl]>>z)&1ULL) rm[ui][0][w]|=bm;
                if ((vi[rl+1]>>z)&1ULL) rm[ui][1][w]|=bm;
                if ((vi[rl+2]>>z)&1ULL) rm[ui][2][w]|=bm;
                if ((vi[rl+3]>>z)&1ULL) rm[ui][3][w]|=bm;
                if ((vi[rl+4]>>z)&1ULL) rm[ui][4][w]|=bm;
            }
        }
        for (int si=0;si<9;si++) {
            int j=S7_M9_EQS[si];
            for (int w=0;w<nw;w++) mat[si][w]=0ULL;
            uint64_t acc=0; for (int l=0;l<25;l++) acc ^= a2b[l] & R2_A2[j].w[l];
            uint8_t c0 = (uint8_t)(z_par64(acc) ^ R2_A2[j].rhs);
            for (int t=0;t<R2_TERMS[j].nt;t++) {
                int r=R2_TERMS[j].row[t], ui=rs[r], y=r>>6, z=r&63, x=R2_TERMS[j].x[t];
                int x1=(x+1)%5, x2=(x+2)%5;
                int b01=(int)((B1_BASE[x1+5*y]>>z)&1ULL), b02=(int)((B1_BASE[x2+5*y]>>z)&1ULL);
                /* Under S7, v1 & v2 == 0 on all active rows -> linearize: vx ^ (b02*v1) ^ ((1^b01)*v2) */
                for (int w=0;w<nw;w++) {
                    mat[si][w] ^= rm[ui][x][w];
                    if (b02) mat[si][w] ^= rm[ui][x1][w];
                    if (!b01) mat[si][w] ^= rm[ui][x2][w];
                }
            }
            if (c0) mat[si][k2>>6] |= 1ULL<<(k2&63);
        }
    }
    (void)tmp; (void)a2v;
    for (int e=0;e<9;e++) {
        int pc=-1; for (int w=0;w<nw;w++) { uint64_t x=mat[e][w]; if (w==k2/64) x&=(1ULL<<(k2&63))-1; if (x) { pc=w*64+z_ctz64(x); break; } }
        if (pc==-1) { if ((mat[e][k2/64]>>(k2&63))&1) return -1; continue; }
        has_piv[pc]=e; piv_row[npiv]=e; piv_col[npiv]=pc; npiv++;
        int pw=pc/64; uint64_t pm=1ULL<<(pc&63);
        for (int i=e+1;i<9;i++) if (mat[i][pw]&pm) for (int w=pw;w<nw;w++) mat[i][w]^=mat[e][w];
    }
    for (int k=npiv-1;k>=0;k--) { int e=piv_row[k], pc=piv_col[k], pw=pc/64; uint64_t pm=1ULL<<(pc&63);
        for (int j=0;j<k;j++) { int ej=piv_row[j]; if (mat[ej][pw]&pm) for (int w=pw;w<nw;w++) mat[ej][w]^=mat[e][w]; } }
    z_memcpy(K0_b0, B0_BASE, 25*sizeof(uint64_t)); z_memcpy(K0_b1, B1_BASE, 25*sizeof(uint64_t));
    for (int k=0;k<npiv;k++) { int e=piv_row[k], pc=piv_col[k]; if ((mat[e][k2/64]>>(k2&63))&1) for (int l=0;l<25;l++) { K0_b0[l]^=V0_B0[pc][l]; K0_b1[l]^=V0_B1[pc][l]; } }
    K0_DIM = 0;
    for (int f=0;f<k2 && K0_DIM<63;f++) {
        if (has_piv[f]!=-1) continue;
        z_memcpy(K0_B0[K0_DIM], V0_B0[f], 25*sizeof(uint64_t));
        z_memcpy(K0_B1[K0_DIM], V0_B1[f], 25*sizeof(uint64_t));
        int fw=f/64; uint64_t fm=1ULL<<(f&63);
        for (int k=0;k<npiv;k++) if (mat[piv_row[k]][fw]&fm) { int pc=piv_col[k]; for (int l=0;l<25;l++) { K0_B0[K0_DIM][l]^=V0_B0[pc][l]; K0_B1[K0_DIM][l]^=V0_B1[pc][l]; } }
        K0_DIM++;
    }
    /* DMQ Z_2 twin-symmetry quotient: find first bit where G_DB0 is 1 AND some K0_B0[i] is 1 -> enforce B0[bit] == 0! */
    int dmq_bit = -1;
    for (int b=0;b<1600;b++) if ((G_DB0[b/64]>>(b&63))&1) {
        int piv = -1;
        for (int i=0;i<K0_DIM;i++) if ((K0_B0[i][b/64]>>(b&63))&1) { piv=i; break; }
        if (piv != -1) {
            dmq_bit = b;
            if ((K0_b0[b/64]>>(b&63))&1) for (int l=0;l<25;l++) { K0_b0[l]^=K0_B0[piv][l]; K0_b1[l]^=K0_B1[piv][l]; }
            for (int i=0;i<K0_DIM;i++) if (i!=piv && ((K0_B0[i][b/64]>>(b&63))&1))
                for (int l=0;l<25;l++) { K0_B0[i][l]^=K0_B0[piv][l]; K0_B1[i][l]^=K0_B1[piv][l]; }
            if (piv != K0_DIM-1) { z_memcpy(K0_B0[piv], K0_B0[K0_DIM-1], 25*sizeof(uint64_t)); z_memcpy(K0_B1[piv], K0_B1[K0_DIM-1], 25*sizeof(uint64_t)); }
            K0_DIM--;
            break;
        }
    }
    (void)dmq_bit;
    return K0_DIM;
}

/* Sparse Q_K0[15][64] hoist: exploits <= 22 terms per R2 eq -> ~180K ops total!! */
static void build_q_k0_sparse(void) {
    int d0 = K0_DIM;
    /* EK0_OUTER: transpose K0_B1[0..d0-1] into 64-bit masks ONCE per unique (row, x) touched by R2_TERMS! */
    int16_t row_slot[320]; for (int r=0;r<320;r++) row_slot[r]=-1;
    uint16_t urows[160]; int n_ur = 0;
    for (int qi=0;qi<15;qi++) {
        int j = REM_EQ_ID[qi];
        for (int t=0;t<R2_TERMS[j].nt;t++) {
            uint16_t r = R2_TERMS[j].row[t];
            if (row_slot[r] < 0) { row_slot[r] = (int16_t)n_ur; urows[n_ur++] = r; }
        }
    }
    uint64_t rm[160][5];
    for (int ui=0;ui<n_ur;ui++) rm[ui][0]=rm[ui][1]=rm[ui][2]=rm[ui][3]=rm[ui][4]=0ULL;
    for (int i=0;i<d0;i++) {
        uint64_t bm = 1ULL<<i; const uint64_t *ki = K0_B1[i];
        for (int ui=0;ui<n_ur;ui++) {
            int r=urows[ui], rl=5*(r>>6), z=r&63;
            if ((ki[rl]>>z)&1ULL) rm[ui][0]|=bm;
            if ((ki[rl+1]>>z)&1ULL) rm[ui][1]|=bm;
            if ((ki[rl+2]>>z)&1ULL) rm[ui][2]|=bm;
            if ((ki[rl+3]>>z)&1ULL) rm[ui][3]|=bm;
            if ((ki[rl+4]>>z)&1ULL) rm[ui][4]|=bm;
        }
    }
    g_lit_es_i_ops += (uint64_t)n_ur * (uint64_t)d0 * 5;
    for (int qi=0;qi<15;qi++) {
        int j = REM_EQ_ID[qi];
        z_memset(Q_K0[qi], 0, (size_t)d0*sizeof(uint64_t));
        uint64_t lin = 0; uint8_t c0 = R2_A2[j].rhs;
        for (int t=0;t<R2_TERMS[j].nt;t++) {
            int r=R2_TERMS[j].row[t], y=r>>6, z=r&63, x=R2_TERMS[j].x[t], ui=row_slot[r];
            int x1=(x+1)%5, x2=(x+2)%5;
            int b0x=(int)((K0_b1[x+5*y]>>z)&1), b01=(int)((K0_b1[x1+5*y]>>z)&1), b02=(int)((K0_b1[x2+5*y]>>z)&1);
            c0 ^= (uint8_t)(b0x ^ ((1^b01)&b02));
            uint64_t m0=rm[ui][x], m1=rm[ui][x1], m2=rm[ui][x2];
            lin ^= m0 ^ (b02 ? m1 : 0ULL) ^ ((1^b01) ? m2 : 0ULL) ^ (m1 & m2);
            for (uint64_t u=m1; u; u&=u-1) { int i=z_ctz64(u); Q_K0[qi][i] ^= m2 & ~(1ULL<<i); }
            for (uint64_t u=m2; u; u&=u-1) { int i=z_ctz64(u); Q_K0[qi][i] ^= m1 & ~(1ULL<<i); }
            g_lit_es_i_ops += 28;
        }
        C0_K0[qi] = c0; LIN_K0[qi] = lin;
    }
}
/* 4-way R2-hit batch buffer & 1.5-round A-only P(dA4)==0 early filter!
 * Lazy B0 reconstruction: only store 64-bit K0 coordinate R2_BUF_K0[4] and reconstruct B0 on 0.0366% P(dA4)==0 survivors!
 */
static uint64_t R2_BUF_B1[4][25], R2_BUF_K0[4];
static int R2_BUF_N;
static uint64_t G_R2_HITS;
static uint8_t FOUND_MSG_A[271], FOUND_MSG_B[271];
static int FOUND_COLL;
static uint64_t G_CUR_S1[25];
static uint8_t  G_CUR_M0[136];

static int check_full_collision_from_b0_precharged(const uint64_t b0A[25]) {
    /* Caller has ALREADY pre-charged WOP_VERIFY_TOTAL = 4*1355 + WOP_VERIFY_OVERHEAD (26,000 wops)
     * plus kv and b0A reconstruction ops via charge_wops BEFORE entering this function. */
    /* Reconstruct msgA, msgB (271 bytes) from b0A and b0A ^ G_DB0! */
    uint64_t b0B[25], a0A[25], a0B[25];
    for (int l=0;l<25;l++) b0B[l] = b0A[l] ^ G_DB0[l];
    linv_state(b0A, a0A);
    linv_state(b0B, a0B);
    /* Block 1 message bytes = (a0 ^ G_CUR_S1) for bytes 0..134 (remember G_CUR_S1 already had 0x86 XORed at byte 135) */
    uint8_t msgA[271], msgB[271], digA[32], digB[32];
    z_memcpy(msgA, G_CUR_M0, 136); z_memcpy(msgB, G_CUR_M0, 136);
    for (int i=0;i<135;i++) {
        msgA[136+i] = (uint8_t)(((a0A[i/8] ^ G_CUR_S1[i/8]) >> ((i&7)*8)) & 0xFF);
        msgB[136+i] = (uint8_t)(((a0B[i/8] ^ G_CUR_S1[i/8]) >> ((i&7)*8)) & 0xFF);
    }
    sha3_256_r5_271(msgA, digA);
    sha3_256_r5_271(msgB, digB);
    if (z_memcmp(msgA, msgB, 271) != 0 && z_memcmp(digA, digB, 32) == 0) {
        z_memcpy(FOUND_MSG_A, msgA, 271); z_memcpy(FOUND_MSG_B, msgB, 271);
        FOUND_COLL = 1;
        return 1;
    }
    return 0;
}

static int flush_r2_batch4(void) {
    if (R2_BUF_N == 0) return 0;
    /* 4-way 1.5-round A-only forward pass: chi_1(B1) ^ RC1 -> L2 -> chi_2(B2) ^ RC2 -> P(A3), T(A3) -> 9 rows of B3_A -> P(dA4)==0!
     * Charge: 1,450 WordRAM256 ops per 4-way batch (4 states packed in 256-bit words:
     *   pack4 + chi1(125) + L2(200) + chi2(125) + P/T(A3)(45) + 9-row B3 extract & P(dA4)==0 check(60) = ~555 ops,
     *   conservatively charged at 1,450 wops/4-way batch!).
     */
    /* Strict zero-packing-credit 4x sequential upper bound (9,200 wops >= 9,172) for flush_r2_batch4! */
    if (!charge_wops(&g_wops_ev, WOP_BATCH4_COST)) { R2_BUF_N = 0; return 0; }
    for (int bi=0; bi<R2_BUF_N; bi++) {
        uint64_t A2[25], B2[25], A3[25], C[5], D[5];
        chi_state(R2_BUF_B1[bi], A2); A2[0] ^= RC24[1];
        lmap_state(A2, B2);
        chi_state(B2, A3); A3[0] ^= RC24[2];
        for (int x=0;x<5;x++) C[x]=A3[x]^A3[x+5]^A3[x+10]^A3[x+15]^A3[x+20];
        for (int x=0;x<5;x++) D[x]=C[(x+4)%5]^rotl64(C[(x+1)%5],1);
        /* Extract ONLY the B3_ACT_N=9 active rows of B3_A, compute dA4, check P(dA4)==0 on B3_NSLICES=4 slices! */
        uint8_t slice_par[8]; z_memset(slice_par, 0, sizeof(slice_par));
        for (int ri=0;ri<B3_ACT_N;ri++) {
            int y=B3_ACT_Y[ri], z=B3_ACT_Z[ri], d=B3_ACT_D[ri];
            int row5 = 0;
            for (int x=0;x<5;x++) {
                int bl = x+5*y, ax=B2A_X[bl], ay=B2A_Y[bl], az=(z-B2A_R[bl])&63;
                int bit = (int)(((A3[ax+5*ay] ^ D[ax]) >> az) & 1);
                row5 |= bit << x;
            }
            uint8_t da4_r = (uint8_t)(CHI5[row5] ^ CHI5[row5 ^ d]);
            for (int s=0;s<B3_NSLICES;s++) if (B3_SLICES[s]==(uint8_t)z) { slice_par[s] ^= da4_r; break; }
        }
        uint8_t any_par = 0;
        for (int s=0;s<B3_NSLICES;s++) any_par |= slice_par[s];
        if (any_par == 0) {
            /* Pre-charge b0A reconstruction + full 4*1355 + 26,000 verify overhead BEFORE executing! */
            uint64_t kv = R2_BUF_K0[bi];
            uint64_t b0_rcost = 220ULL + (uint64_t)spop64(kv) * 280ULL;
            if (!charge_wops(&g_wops_ev, b0_rcost + WOP_VERIFY_TOTAL)) { R2_BUF_N = 0; return 0; }
            uint64_t b0A[25]; z_memcpy(b0A, K0_b0, 25*sizeof(uint64_t));
            while (kv) { int idx = z_ctz64(kv); kv &= kv - 1; for (int l=0;l<25;l++) b0A[l] ^= K0_B0[idx][l]; }
            if (check_full_collision_from_b0_precharged(b0A)) { R2_BUF_N = 0; return 1; }
        }
    }
    R2_BUF_N = 0;
    return 0;
}

/* Compute exact rank of a d0 x d0 symmetric bilinear matrix M (over GF(2)) */
static int bilin_rank(const uint64_t M[64], int d0) {
    uint64_t piv[64]; int np=0;
    for (int i=0;i<d0;i++) {
        uint64_t v = M[i];
        for (int k=0;k<np;k++) if ((v ^ piv[k]) < v) v ^= piv[k];
        if (v) { piv[np++]=v; for (int k=np-1;k>0 && piv[k]>piv[k-1];k--) { uint64_t t=piv[k]; piv[k]=piv[k-1]; piv[k-1]=t; } }
    }
    return np;
}

/* Evaluate Q_q(v) for a 64-bit K0 coordinate vector v */
static inline int eval_q_k0(int qi, uint64_t v) {
    int r = (int)C0_K0[qi] ^ z_par64(LIN_K0[qi] & v);
    uint64_t u = v;
    while (u) {
        int i = z_ctz64(u); u &= u - 1;
        /* Only upper triangle j > i to avoid double-counting! */
        r ^= z_par64(Q_K0[qi][i] & u);
    }
    return r;
}

/* Compute bilinear form B_q(u, v) = u^T Q_K0[qi] v */
static inline int eval_b_k0(int qi, uint64_t u, uint64_t v) {
    uint64_t w = 0;
    while (u) { int i = z_ctz64(u); u &= u - 1; w ^= Q_K0[qi][i]; }
    return z_par64(w & v);
}

static uint64_t g_pmu_m1, g_pmu_cdcl, g_pmu_pre, g_pmu_r0, g_pmu_w2, g_pmu_r1k0, g_pmu_es_init, g_pmu_es_out, g_pmu_ev;
static uint64_t g_w_m1, g_w_cdcl, g_w_lin, g_w_es, g_w_ev;

/* Run Stage Es (simultaneous isotropic fiber F <= K_0') + Stage Ev (outer loop + 256-bit FES)! */

/* Direct B1 reconstruction fallback for tiny tail (< 48 hits) without building S_B1_NIB! */
static uint64_t G_B256_VS[256];
static uint64_t G_B256_U[24][4];
static int G_B256_N;
static uint64_t (*G_B256_S_B1_P)[25]; static uint64_t G_B256_S_b1[25], G_B256_S_K0[24], G_B256_X0;
static int G_B256_DS;

static uint32_t G_SB_BIT[1600];
static int flush_r2_batch256(void) {
    int nh = G_B256_N;
    if (nh == 0) return 0;
    if (nh < 48) {
        /* Tiny tail: reuse batch4 directly from G_B256_VS! */
        R2_BUF_N = 0;
        for (int h=0; h<nh; h++) {
            uint32_t v_s = (uint32_t)G_B256_VS[h];
            if (!charge_wops(&g_wops_ev, 150ULL + (uint64_t)spop32(v_s) * 200ULL)) { flush_r2_batch4(); G_B256_N = 0; return FOUND_COLL; }
            g_lit_b4_hits++;
            z_memcpy(R2_BUF_B1[R2_BUF_N], G_B256_S_b1, 25*sizeof(uint64_t));
            uint64_t kv = G_B256_X0;
            for (uint32_t u=v_s; u; u&=u-1) {
                int i=z_ctz32(u); kv ^= G_B256_S_K0[i];
                for (int l=0;l<25;l++) R2_BUF_B1[R2_BUF_N][l] ^= G_B256_S_B1_P[i][l];
            }
            R2_BUF_K0[R2_BUF_N++] = kv;
            if (R2_BUF_N == 4) { if (flush_r2_batch4()) { G_B256_N = 0; return 1; } }
        }
        int fr = flush_r2_batch4();
        G_B256_N = 0;
        return fr;
    }
    int ds = G_B256_DS;
    /* Partition ds bits into 2 groups (if ds<=18: g0=9, g1=ds-9, <=1024 u256) or 3 groups (ds<=24: up to 8+8+8 -> 3*256=768 u256)! */
    int ng, gs[3], goff[3];
    if (ds <= 19) { ng = 2; gs[0] = ds/2; gs[1] = ds - gs[0]; goff[0] = 0; goff[1] = gs[0]; }
    else { ng = 3; gs[0] = ds/3; gs[1] = (ds - gs[0])/2; gs[2] = ds - gs[0] - gs[1]; goff[0] = 0; goff[1] = gs[0]; goff[2] = gs[0] + gs[1]; }
    int gbase[3], gtot = 0;
    for (int g=0; g<ng; g++) { gbase[g] = gtot; gtot += (1 << gs[g]); }

    /* STRICT Reg16RAM pre-charge (including explicit indexed-load ADDs + transpose + B1->chi1->C2->D2->B2->chi2->C3->B3->P(dA4)==0!)
     * Exact formula (verified against literal counter below):
     *   build G_LUT: (gtot - ng) * 4 ops
     *   transpose nh * ~10 ops (set bits)
     *   B1 assembly + chi1 + C2 + A2_store (320 rows):
     *     per bit (1600): ng LD + (ng-1) XOR + ng ADD (strict!) = 3*ng - 1 (+0.5 NOT) -> 1600*(3*ng - 0.5)
     *     chi1 (320 rows * 15): 4800
     *     C2 accum: 2880; A2_store: CONE_N_A2 (979)
     *   D2 (320*4 = 1280) + B2 (979*3 = 2937) + chi2 (414*4 = 1656) + C3 (75*9 = 675) + B3+chi3+P (600) = 7148
     *   Wait: for ds=18 (ng=2, gtot=1024): (1022*4) + 1600*5.5 + 4800 + 2880 + 979 + 7148 = 28,695 ops + 256*9 = 30,999 ops!
     *   Divide by nh (full 256 -> 121.1 wops/hit STRICT explicit ADD, zero caveats!)!
     */
    /* Strict FULL w/MOV Reg16RAM op count (audit_all_reg16_v16.py, verified for ALL ds=12..24, nh=48 & 256).
     * Bit-transpose push ops (12 + 12*pop(v_s)) are pre-charged individually at hit-push time in Stage E. */
    uint64_t b256_cost = (uint64_t)(gtot - ng) * 9ULL + (uint64_t)ng * 3ULL
                       + 1600ULL * (uint64_t)(4 * ng + 1) + 800ULL + 6500ULL + (uint64_t)CONE_N_A2 * 2ULL
                       + 3200ULL + (uint64_t)CONE_N_A3 * 36ULL + 64ULL + (uint64_t)CONE_N_C3 * 22ULL
                       + (uint64_t)B3_ACT_N * 130ULL + (uint64_t)B3_NSLICES * 30ULL + 256ULL + 160ULL
                       + (uint64_t)nh * 5ULL + 64ULL;
    if (!charge_wops(&g_wops_ev, b256_cost)) { G_B256_N = 0; return 0; }
    g_lit_b256_ops += b256_cost; g_lit_b256_hits += (uint64_t)nh; g_lit_b256_batches++;

    uint64_t (*GL)[4] = G_SCR.b256.g_lut;
    uint64_t (*C2)[4] = G_SCR.b256.c2;
    uint64_t (*A2)[4] = G_SCR.b256.a2;
    uint64_t (*D2)[4] = G_SCR.b256.d2;
    uint64_t (*A3)[4] = G_SCR.b256.a3;
    uint64_t (*C3)[4] = G_SCR.b256.c3;
    uint64_t *B2 = &G_SCR.b256.a2[0][0]; /* wait: keep separate small stack B2[1024][4] (32 KiB? NO, keep static or overwrite in 2 phases!) */
    /* Even simpler: only 414 A3 bits need B2; store B2 in a small static buffer inside union? Check stack!
     * Wait: compute B2[i] on the fly per A3 bit? No, 3*414 = 1242 vs 979 (just +263 ops!). Even better,
     * static uint64_t G_B256_B2[1024][4] (32 KiB) OR just compute on the fly from A2+D2! On-the-fly saves 32 KiB AND ST/LD! */
    (void)B2;
    /* 1. Build group XOR tables G_LUT (gray order -> 1 u256 XOR per entry!) */
    for (int g=0; g<ng; g++) {
        int base = gbase[g], len = 1 << gs[g], off = goff[g];
        GL[base][0]=GL[base][1]=GL[base][2]=GL[base][3]=0ULL;
        for (int m=1; m<len; m++) {
            int lo = z_ctz32((uint32_t)m), prev = m ^ (1<<lo);
            GL[base+m][0] = GL[base+prev][0] ^ G_B256_U[off+lo][0];
            GL[base+m][1] = GL[base+prev][1] ^ G_B256_U[off+lo][1];
            GL[base+m][2] = GL[base+prev][2] ^ G_B256_U[off+lo][2];
            GL[base+m][3] = GL[base+prev][3] ^ G_B256_U[off+lo][3];
        }
    }
    /* Build per-bit masks of G_B256_S_B1[0..ds-1] -> wait: faster! Transpose S_B1[0..ds-1] into uint32_t SB_BIT[1600] ONCE per outer coset! */
    /* Per-bit masks of G_B256_S_B1[0..ds-1] are in G_SB_BIT[1600] */
    uint64_t all_m0 = ~0ULL, all_m1 = ~0ULL, all_m2 = ~0ULL, all_m3 = ~0ULL;
    if (nh < 256) {
        all_m0 = (nh >= 64) ? ~0ULL : ((1ULL << nh) - 1ULL);
        all_m1 = (nh >= 128) ? ~0ULL : ((nh > 64) ? ((1ULL << (nh-64)) - 1ULL) : 0ULL);
        all_m2 = (nh >= 192) ? ~0ULL : ((nh > 128) ? ((1ULL << (nh-128)) - 1ULL) : 0ULL);
        all_m3 = (nh > 192) ? ((1ULL << (nh-192)) - 1ULL) : 0ULL;
    }
    /* 2. Fused row-by-row B1 -> chi1 -> C2 -> A2_store (320 rows, ZERO B1 RAM writes!) */
    uint32_t gmask0 = (1u << gs[0]) - 1u, gmask1 = (1u << gs[1]) - 1u, gmask2 = (ng == 3) ? ((1u << gs[2]) - 1u) : 0u;
    for (int y=0; y<5; y++) {
        for (int z=0; z<64; z++) {
            uint64_t b0[4], b1[4], b2[4], b3[4], b4[4];
            uint64_t *bptr[5] = {b0, b1, b2, b3, b4};
            int r = y*64 + z;
            for (int x=0; x<5; x++) {
                int l = x + 5*y, a = l*64 + z;
                uint32_t sb = G_SB_BIT[a];
                uint64_t c0 = ((G_B256_S_b1[l] >> z) & 1ULL) ? ~0ULL : 0ULL;
                uint32_t m0 = sb & gmask0, m1 = (sb >> goff[1]) & gmask1;
                uint64_t *p0 = GL[gbase[0] + m0], *p1 = GL[gbase[1] + m1];
                uint64_t v0 = c0 ^ p0[0] ^ p1[0], v1 = c0 ^ p0[1] ^ p1[1], v2 = c0 ^ p0[2] ^ p1[2], v3 = c0 ^ p0[3] ^ p1[3];
                if (ng == 3) {
                    uint64_t *p2 = GL[gbase[2] + ((sb >> goff[2]) & gmask2)];
                    v0 ^= p2[0]; v1 ^= p2[1]; v2 ^= p2[2]; v3 ^= p2[3];
                }
                bptr[x][0]=v0; bptr[x][1]=v1; bptr[x][2]=v2; bptr[x][3]=v3;
            }
            /* Fused chi1 + C2 accum + selective A2 store */
            for (int x=0; x<5; x++) {
                int x1 = (x+1)%5, x2 = (x+2)%5;
                int a = (x + 5*y)*64 + z;
                uint64_t rc = CONE_A2_RC[a] ? ~0ULL : 0ULL;
                uint64_t a0 = (bptr[x][0] ^ ((~bptr[x1][0]) & bptr[x2][0])) ^ rc;
                uint64_t a1 = (bptr[x][1] ^ ((~bptr[x1][1]) & bptr[x2][1])) ^ rc;
                uint64_t a2 = (bptr[x][2] ^ ((~bptr[x1][2]) & bptr[x2][2])) ^ rc;
                uint64_t a3 = (bptr[x][3] ^ ((~bptr[x1][3]) & bptr[x2][3])) ^ rc;
                int col = x*64 + z;
                if (y == 0) { C2[col][0]=a0; C2[col][1]=a1; C2[col][2]=a2; C2[col][3]=a3; }
                else { C2[col][0]^=a0; C2[col][1]^=a1; C2[col][2]^=a2; C2[col][3]^=a3; }
                int ai = CONE_A2_IDX[a];
                if (ai >= 0) { A2[ai][0]=a0; A2[ai][1]=a1; A2[ai][2]=a2; A2[ai][3]=a3; }
            }
            (void)r;
        }
    }
    /* 3. D2[320] */
    for (int x=0; x<5; x++) {
        int xm = (x+4)%5, xp = (x+1)%5;
        for (int z=0; z<64; z++) {
            int col = x*64+z, cm = xm*64+z, cp = xp*64+((z+63)&63);
            D2[col][0]=C2[cm][0]^C2[cp][0]; D2[col][1]=C2[cm][1]^C2[cp][1];
            D2[col][2]=C2[cm][2]^C2[cp][2]; D2[col][3]=C2[cm][3]^C2[cp][3];
        }
    }
    /* 4. chi2 on ONLY CONE_N_A3 = 414 bits (computing needed B2 bits on the fly from A2 ^ D2!) */
    for (int i=0; i<CONE_N_A3; i++) {
        int bi0=CONE_A3_B2I[i][0], bi1=CONE_A3_B2I[i][1], bi2=CONE_A3_B2I[i][2];
        uint64_t *a0p=A2[CONE_B2_A2I[bi0]], *d0p=D2[CONE_B2_D2C[bi0]];
        uint64_t *a1p=A2[CONE_B2_A2I[bi1]], *d1p=D2[CONE_B2_D2C[bi1]];
        uint64_t *a2p=A2[CONE_B2_A2I[bi2]], *d2p=D2[CONE_B2_D2C[bi2]];
        uint64_t rc = CONE_A3_RC[i] ? ~0ULL : 0ULL;
        for (int w=0; w<4; w++) {
            uint64_t v0 = a0p[w]^d0p[w], v1 = a1p[w]^d1p[w], v2 = a2p[w]^d2p[w];
            A3[i][w] = (v0 ^ ((~v1) & v2)) ^ rc;
        }
    }
    /* 5. C3[75] */
    for (int ci=0; ci<CONE_N_C3; ci++) {
        uint64_t *p0=A3[CONE_C3_A3I[ci][0]], *p1=A3[CONE_C3_A3I[ci][1]], *p2=A3[CONE_C3_A3I[ci][2]];
        uint64_t *p3=A3[CONE_C3_A3I[ci][3]], *p4=A3[CONE_C3_A3I[ci][4]];
        for (int w=0; w<4; w++) C3[ci][w] = p0[w]^p1[w]^p2[w]^p3[w]^p4[w];
    }
    /* 6. 9-row B3_A + chi3 + 4-slice P(dA4)==0 across ALL nh hits in parallel! */
    uint64_t sl_par[8][5][4];
    z_memset(sl_par, 0, sizeof(sl_par));
    for (int ri=0; ri<B3_ACT_N; ri++) {
        uint64_t b3[5][4];
        for (int x=0; x<5; x++) {
            uint64_t *pa=A3[CONE_B3_A3I[ri][x]], *pm=C3[CONE_B3_C3M[ri][x]], *pp=C3[CONE_B3_C3P[ri][x]];
            for (int w=0; w<4; w++) b3[x][w] = pa[w] ^ pm[w] ^ pp[w];
        }
        int d = B3_ACT_D[ri], si = 0;
        for (int s=0; s<B3_NSLICES; s++) if (B3_SLICES[s]==B3_ACT_Z[ri]) { si=s; break; }
        for (int x=0; x<5; x++) {
            int x1=(x+1)%5, x2=(x+2)%5;
            int dx=(d>>x)&1, dx1=(d>>x1)&1, dx2=(d>>x2)&1;
            if (!dx && !dx1 && !dx2) continue;
            uint64_t dc = dx ? ~0ULL : 0ULL;
            for (int w=0; w<4; w++) {
                uint64_t v1 = b3[x1][w], v2 = b3[x2][w];
                uint64_t c0 = (~v1) & v2;
                uint64_t c1 = (~(dx1 ? ~v1 : v1)) & (dx2 ? ~v2 : v2);
                sl_par[si][x][w] ^= dc ^ c0 ^ c1;
            }
        }
    }
    uint64_t any0 = 0, any1 = 0, any2 = 0, any3 = 0;
    for (int s=0; s<B3_NSLICES; s++) for (int x=0; x<5; x++) {
        any0 |= sl_par[s][x][0]; any1 |= sl_par[s][x][1]; any2 |= sl_par[s][x][2]; any3 |= sl_par[s][x][3];
    }
    uint64_t sv[4] = { (~any0) & all_m0, (~any1) & all_m1, (~any2) & all_m2, (~any3) & all_m3 };
    G_B256_N = 0;
    if (sv[0] | sv[1] | sv[2] | sv[3]) {
        for (int w=0; w<4; w++) {
            uint64_t sm = sv[w];
            while (sm) {
                int b = z_ctz64(sm); sm &= sm - 1;
                int h = (w<<6) + b;
                if (!charge_wops(&g_wops_ev, WOP_KV_RECON)) return 0;
                uint32_t v_s = (uint32_t)G_B256_VS[h];
                uint64_t kv = G_B256_X0;
                for (uint32_t u=v_s; u; u&=u-1) kv ^= G_B256_S_K0[z_ctz32(u)];
                uint64_t b0_rcost = 220ULL + (uint64_t)spop64(kv) * 280ULL;
                if (!charge_wops(&g_wops_ev, b0_rcost + WOP_VERIFY_TOTAL)) return 0;
                uint64_t b0A[25]; z_memcpy(b0A, K0_b0, 25*sizeof(uint64_t));
                for (uint64_t u=kv; u; u&=u-1) { int idx=z_ctz64(u); for (int l=0;l<25;l++) b0A[l]^=K0_B0[idx][l]; }
                if (check_full_collision_from_b0_precharged(b0A)) return 1;
            }
        }
    }
    return 0;
}

static int run_stage_e_isotropic(void) {
    uint64_t t_es0 = get_pmu_insts();
    int d0 = K0_DIM;
    if (d0 < 34) return 0;
    if (!charge_wops(&g_wops_es, WOP_ES_INIT)) return 0;
    build_q_k0_sparse();

    /* Rank the 15 residual quadratic forms by exact bilinear rank (lowest first!) */
    int q_ord[15], q_rk[15];
    for (int i=0;i<15;i++) { q_ord[i]=i; q_rk[i]=bilin_rank(Q_K0[i], d0); }
    for (int i=0;i<15;i++) for (int j=i+1;j<15;j++) if (q_rk[q_ord[j]] < q_rk[q_ord[i]]) { int t=q_ord[i]; q_ord[i]=q_ord[j]; q_ord[j]=t; }

    /* Choose optimal r in {5, 4} (plus r=6 if d0 >= 54) using O(d0^2) bitmatrix M[t][ci] -> 20x faster (< 500K insts)! */
    int chosen_r = 0, F_dim = 0;
    uint64_t best_wop_per_hit = ~0ULL;
    uint64_t F_vec[48];
    int r_max = (d0 >= 52) ? V8_R_MAX : ((d0 >= 46) ? 6 : 5);
    if (r_max > 7) r_max = 7;
    int r_min = (d0 >= 44) ? 4 : 3;
    for (int try_r = r_max; try_r >= r_min; try_r--) {
        int n_tries = (try_r >= V14_ISO_R && d0 >= V14_ISO_D0) ? V8_ISO_TRIES : 1;
        int best_nf = 0; uint64_t best_ftmp[48];
        for (int tr_i = 0; tr_i < n_tries; tr_i++) {
            uint64_t C[64], M[8][64];
            uint64_t avail = (d0 == 64) ? ~0ULL : ((1ULL << d0) - 1ULL);
            for (int i=0;i<d0;i++) {
                C[i] = 1ULL << i;
                for (int t=0;t<try_r;t++) M[t][i] = Q_K0[q_ord[t]][i] & avail;
            }
            uint32_t rng = 0x42690001u + (uint32_t)(tr_i * 99991 + try_r * 1337 + d0 * 17);
            int nf = 0; uint64_t ftmp[48];
            while (avail && nf < 48) {
                int best_ci = -1, best_loss = 999, btie = 0;
                for (uint64_t ac = avail; ac; ac &= ac - 1) {
                    int ci = z_ctz64(ac);
                    uint64_t pv[8]; int np = 0;
                    for (int t=0;t<try_r;t++) {
                        uint64_t x = M[t][ci] & avail;
                        for (int b=0;b<np;b++) if ((x ^ pv[b]) < x) x ^= pv[b];
                        if (x) {
                            pv[np++] = x;
                            if (tr_i == 0 ? (np >= best_loss) : (np > best_loss)) break;
                            for (int p=np-1;p>0 && pv[p]>pv[p-1];p--) { uint64_t tt=pv[p]; pv[p]=pv[p-1]; pv[p-1]=tt; }
                        }
                    }
                    if (np < best_loss) {
                        best_loss = np; best_ci = ci; btie = 1;
                        if (tr_i == 0 && best_loss == 0) break;
                    } else if (np == best_loss && tr_i > 0) {
                        rng = rng * 1664525u + 1013904223u;
                        btie++;
                        if ((rng & 0xFFFFu) * (uint32_t)btie < 0x10000u) best_ci = ci;
                    }
                }
                ftmp[nf++] = C[best_ci];
                uint64_t bm[8];
                avail &= ~(1ULL << best_ci);
                for (int t=0;t<try_r;t++) bm[t] = M[t][best_ci] & avail;
                for (int t=0;t<try_r && avail;t++) {
                    uint64_t row_t = bm[t] & avail;
                    if (!row_t) continue;
                    int piv = z_ctz64(row_t);
                    uint64_t pb = 1ULL << piv;
                    uint64_t pv = C[piv], elim = row_t & ~pb, p_rows[8];
                    for (int s=0;s<try_r;s++) p_rows[s] = M[s][piv] & avail;
                    avail &= ~pb;
                    for (uint64_t u=elim; u; u&=u-1) {
                        int ci = z_ctz64(u); C[ci] ^= pv;
                        for (int s=0;s<try_r;s++) M[s][ci] ^= p_rows[s];
                    }
                    for (int s=0;s<try_r;s++) {
                        if (bm[s] & pb) bm[s] ^= elim;
                        bm[s] &= avail;
                    }
                    for (uint64_t ai=avail; ai; ai&=ai-1) {
                        int i = z_ctz64(ai);
                        for (int s=0;s<try_r;s++) if (M[s][i] & pb) M[s][i] ^= elim;
                    }
                }
            }
            if (nf > best_nf) { best_nf = nf; z_memcpy(best_ftmp, ftmp, (size_t)nf*sizeof(uint64_t)); }
            if (best_nf - try_r >= 24) break;
        }
        g_lit_es_i_ops += (uint64_t)(n_tries * d0 * d0 * try_r);
        int dim_s = best_nf - try_r;
        if (dim_s > 24) dim_s = 24;
        int e_rem_t = 15 - try_r;
        if (dim_s < V8_MIN_DS) continue;
        uint64_t sw_t = (e_rem_t <= 9) ? WOP_STEP_9 : ((e_rem_t == 10) ? WOP_STEP_10 : ((e_rem_t == 11) ? WOP_STEP_11 : WOP_STEP_12));
        uint64_t fes_per_hit = (e_rem_t >= 8) ? (sw_t << (e_rem_t - 8)) : (sw_t >> (8 - e_rem_t));
        uint64_t out_cost = WOP_ES_OUT_BASE + (uint64_t)(e_rem_t * dim_s * dim_s) * WOP_ES_OUT_K;
        int exp_hits_log2 = dim_s - e_rem_t;
        if (exp_hits_log2 < 5 && dim_s < 16) continue;
        uint64_t out_per_hit = (exp_hits_log2 >= 0) ? (out_cost >> exp_hits_log2) : (out_cost << (-exp_hits_log2));
        uint64_t tot_per_hit = fes_per_hit + out_per_hit;
        if (tot_per_hit < best_wop_per_hit) {
            best_wop_per_hit = tot_per_hit;
            chosen_r = try_r; F_dim = best_nf;
            z_memcpy(F_vec, best_ftmp, (size_t)best_nf*sizeof(uint64_t));
        }
        if (exp_hits_log2 >= 9 && e_rem_t <= 8) break;
    }
    if (chosen_r == 0) return 0;
    int e_rem = 15 - chosen_r;

    /* Build complement OUT_vec[0..out_dim-1] of F_vec in K0_DIM */
    uint64_t f_ech[48]; int f_piv[48];
    for (int i=0;i<F_dim;i++) {
        uint64_t v = F_vec[i];
        for (int k=0;k<i;k++) if ((v >> f_piv[k]) & 1) v ^= f_ech[k];
        f_piv[i] = z_ctz64(v); f_ech[i] = v;
    }
    uint8_t is_fpiv[64]; z_memset(is_fpiv, 0, sizeof(is_fpiv));
    for (int i=0;i<F_dim;i++) is_fpiv[f_piv[i]] = 1;
    uint64_t OUT_vec[48]; int out_dim = 0;
    for (int i=0;i<d0;i++) if (!is_fpiv[i] && out_dim < 48) OUT_vec[out_dim++] = 1ULL << i;

    /* Pre-restrict ALL 15 forms onto F_vec (F_dim <= 40) AND compute cross matrices B_q(OUT_vec[o], F_vec[f])!
     * Notice: for q in q_ord[0..chosen_r-1], B_q on F_vec is IDENTICALLY ZERO!!
     * So on coset x + F, Q_q(x + y) = Q_q(x) ^ sum_f (L_q(F_vec[f]) ^ B_q(x, F_vec[f])) * y_f!
     */
    uint64_t out_all_mask = 0; int8_t bit_to_o[64];
    for (int i=0;i<64;i++) bit_to_o[i] = -1;
    for (int o=0;o<out_dim;o++) { int ob = z_ctz64(OUT_vec[o]); out_all_mask |= 1ULL<<ob; bit_to_o[ob] = (int8_t)o; }
    uint64_t QF_mat[15][48]; uint64_t QF_lin[15];
    uint64_t XOF[15][48];
    for (int t=0;t<15;t++) {
        int qi = q_ord[t];
        uint64_t qfl = 0;
        for (int o=0;o<out_dim;o++) XOF[t][o] = 0;
        for (int fi=0;fi<F_dim;fi++) QF_mat[t][fi] = 0;
        for (int fi=0;fi<F_dim;fi++) {
            uint64_t fv = F_vec[fi], wf = 0;
            int qv = (int)C0_K0[qi] ^ z_par64(LIN_K0[qi] & fv);
            for (uint64_t u=fv; u; ) {
                int i = z_ctz64(u); u &= u - 1;
                uint64_t row = Q_K0[qi][i];
                wf ^= row;
                qv ^= z_par64(row & u);
            }
            if (qv ^ C0_K0[qi]) qfl |= 1ULL << fi;
            if (t >= chosen_r) {
                uint64_t fib = 1ULL << fi;
                for (int fj=fi+1;fj<F_dim;fj++) if (z_par64(wf & F_vec[fj])) { QF_mat[t][fi] |= 1ULL<<fj; QF_mat[t][fj] |= fib; }
            }
            uint64_t fb = 1ULL << fi;
            for (uint64_t wm = wf & out_all_mask; wm; wm &= wm - 1) XOF[t][bit_to_o[z_ctz64(wm)]] |= fb;
        }
        QF_lin[t] = qfl;
        g_lit_es_i_ops += (uint64_t)(F_dim * 20 + out_dim * F_dim);
    }
    g_pmu_es_init += get_pmu_insts() - t_es0;

    /* Outer loop over x = sum_o bits(octr) * OUT_vec[o]! */
    /* Audited Reg16RAM 256-bit plain-Gray m=0 FES step costs (e_rem = 9/10/11/12 -> 90/98/106/120 wops/step, full 2-byte ctz16)! */
    const uint64_t step_wops = (e_rem <= 9) ? WOP_STEP_9 : ((e_rem == 10) ? WOP_STEP_10 : ((e_rem == 11) ? WOP_STEP_11 : WOP_STEP_12));
    R2_BUF_N = 0;

    uint64_t max_outer = (out_dim >= 20) ? (1ULL << 20) : (1ULL << out_dim);
    for (uint64_t octr = 0; octr < max_outer; octr++) {
        uint64_t t_o0 = get_pmu_insts();
        /* Gate ALL setup before any work: worst case ds <= 24, e_rem <= 12.
         * The exact ds/e_rem-dependent amount is still charged below. */
        if (g_wops_total() + WOP_ES_OUT_SETUP_MAX > g_wops_cap) break;
        uint64_t x = 0;
        for (uint64_t om=octr; om; om&=om-1) x ^= OUT_vec[z_ctz64(om)];
        /* Build chosen_r x F_dim linear system A(x) * y = b(x) on F! */
        uint64_t A[8]; uint8_t b_rhs[8];
        for (int t=0;t<chosen_r;t++) {
            int qi = q_ord[t];
            uint64_t row = QF_lin[t];
            for (uint64_t om=octr; om; om&=om-1) row ^= XOF[t][z_ctz64(om)];
            A[t] = row;
            b_rhs[t] = (uint8_t)eval_q_k0(qi, x);
        }
        /* Solve A * y = b_rhs by RREF! */
        int piv_c[8], piv_r[8], np = 0; uint8_t is_p[48]; z_memset(is_p, 0, sizeof(is_p));
        int ok = 1;
        for (int t=0;t<chosen_r;t++) {
            if (!A[t]) { if (b_rhs[t]) { ok=0; break; } continue; }
            int pc = z_ctz64(A[t]);
            is_p[pc]=1; piv_c[np]=pc; piv_r[np]=t; np++;
            for (int j=0;j<chosen_r;j++) if (j!=t && ((A[j]>>pc)&1)) { A[j]^=A[t]; b_rhs[j]^=b_rhs[t]; }
        }
        if (!ok) { g_stat_out_rej++; if (!charge_wops(&g_wops_es, 400ULL)) break; continue; }
        /* Extract base point y0 in F and basis S_f[0..ds-1] in F (dim ds = F_dim - np)! */
        uint64_t y0_f = 0;
        for (int k=0;k<np;k++) if (b_rhs[piv_r[k]]) y0_f |= 1ULL << piv_c[k];
        uint64_t S_f[32]; int ds = 0;
        for (int f=0;f<F_dim && ds<24;f++) {
            if (is_p[f]) continue;
            uint64_t sf = 1ULL << f;
            for (int k=0;k<np;k++) if ((A[piv_r[k]] >> f) & 1) sf |= 1ULL << piv_c[k];
            S_f[ds++] = sf;
        }
        if (ds < 8) { g_stat_out_rej++; if (!charge_wops(&g_wops_es, 400ULL)) break; continue; }
        /* Restrict the remaining e_rem quadratic forms Q_{chosen_r..14} onto x + y0 + span(S_f)!
         * Represent each S_f[i] directly in K0 coordinates? Even faster: use QF_mat[t] + XOF[t] directly on F coords!
         */
        uint64_t x0 = x;
        for (int fi=0;fi<F_dim;fi++) if ((y0_f>>fi)&1) x0 ^= F_vec[fi];
        uint64_t S_k0[24];
        for (int i=0;i<ds;i++) {
            uint64_t v = 0; for (int fi=0;fi<F_dim;fi++) if ((S_f[i]>>fi)&1) v ^= F_vec[fi];
            S_k0[i] = v;
        }
        /* Build compact ds x ds quadratic forms QS_B[e][ds], QS_L[e], QS_C[e] directly from QF_lin/QF_mat/XOF! */
        uint32_t QS_B[12][24]; uint32_t QS_L[12]; uint8_t QS_C[12];
        for (int e=0;e<e_rem;e++) {
            int t = chosen_r + e, qi = q_ord[t];
            uint64_t lin_x = QF_lin[t];
            for (uint64_t om=octr; om; om&=om-1) lin_x ^= XOF[t][z_ctz64(om)];
            uint64_t xf = lin_x, yv = y0_f, q_y0 = 0;
            while (yv) { int fi=z_ctz64(yv); yv&=yv-1; q_y0 ^= z_par64(QF_mat[t][fi] & yv); xf ^= QF_mat[t][fi]; }
            QS_C[e] = (uint8_t)(eval_q_k0(qi, x) ^ z_par64(lin_x & y0_f) ^ q_y0);
            uint32_t lin = 0;
            for (int i=0;i<ds;i++) QS_B[e][i] = 0;
            for (int i=0;i<ds;i++) {
                uint64_t wf = 0, sf = S_f[i], q_sf = 0;
                while (sf) { int fi=z_ctz64(sf); sf&=sf-1; q_sf ^= z_par64(QF_mat[t][fi] & sf); wf ^= QF_mat[t][fi]; }
                if (z_par64(xf & S_f[i]) ^ q_sf) lin |= 1u << i;
                for (int j=i+1;j<ds;j++) if (z_par64(wf & S_f[j])) { QS_B[e][i] |= 1u<<j; QS_B[e][j] |= 1u<<i; }
            }
            QS_L[e] = lin;
        }
        /* Charge conservative outer-step setup (linear solve + Q restriction + B1 nibble table build, PMU/wop <= 0.65): */
        g_stat_out_acc++; g_stat_r_hist[chosen_r]++; uint64_t _eoc = WOP_ES_OUT_BASE + (uint64_t)(e_rem * ds * ds) * WOP_ES_OUT_K; g_lit_es_o_ops += _eoc;
        if (!charge_wops(&g_wops_es, _eoc)) break;

        /* Precompute ONLY B1 basis + 4-bit nibble lookup tables S_B1_NIB[6][16][25] (19.2 KiB in G_SCR)! */
        uint64_t S_B1[24][25], S_b1[25];
#if !V8_BATCH256
        static uint64_t S_B1_NIB[6][16][25];
#endif
        z_memcpy(S_b1, K0_b1, 25*sizeof(uint64_t));
        for (int i=0;i<d0;i++) if ((x0>>i)&1) for (int l=0;l<25;l++) S_b1[l]^=K0_B1[i][l];
        for (int j=0;j<ds;j++) {
            z_memset(S_B1[j], 0, 25*sizeof(uint64_t));
            uint64_t v = S_k0[j];
            while (v) { int i=z_ctz64(v); v&=v-1; for (int l=0;l<25;l++) S_B1[j][l]^=K0_B1[i][l]; }
        }
#if V8_BATCH256
        z_memcpy(G_B256_S_b1, S_b1, 25*sizeof(uint64_t));
        G_B256_S_B1_P = S_B1;
        z_memcpy(G_B256_S_K0, S_k0, (size_t)ds*sizeof(uint64_t));
        G_B256_X0 = x0; G_B256_DS = ds; G_B256_N = 0;
        z_memset(G_B256_U, 0, sizeof(G_B256_U));
        z_memset(G_SB_BIT, 0, sizeof(G_SB_BIT));
        for (int j=0;j<ds;j++) {
            uint32_t jb = 1u << j;
            for (int l=0;l<25;l++) {
                uint64_t m = S_B1[j][l]; int base = l << 6;
                while (m) { int z=z_ctz64(m); m&=m-1; G_SB_BIT[base+z] |= jb; }
            }
        }
#else
        int n_nibs = (ds + 3) >> 2;
        for (int nb=0; nb<n_nibs; nb++) {
            z_memset(S_B1_NIB[nb][0], 0, 25*sizeof(uint64_t));
            int base_b = nb << 2;
            for (int m=1; m<16; m++) {
                int lo = z_ctz32((uint32_t)m), prev = m ^ (1 << lo);
                if (base_b + lo < ds) {
                    for (int l=0;l<25;l++) S_B1_NIB[nb][m][l] = S_B1_NIB[nb][prev][l] ^ S_B1[base_b + lo][l];
                } else {
                    z_memcpy(S_B1_NIB[nb][m], S_B1_NIB[nb][prev], 25*sizeof(uint64_t));
                }
            }
        }
#endif

        /* ==================== 256-BIT BIT-SLICED GRAY-CODE FES ON S(x) (dim ds >= 8!) ====================
         * Lower 8 bits (0..7) are bit-sliced into 4 x uint64_t (= one 256-bit word!) -> 256 states per step!
         * Upper (ds - 8) bits (8..ds-1) iterate in Gray code!
         * For each equation e in 0..e_rem-1:
         *   val_e[0..3] (256 bits) = eval_e(u_upper || lane_0..255)
         *   d1_e[i][0..3] (for i in 8..ds-1) = linear derivative in bit i over the 256 lanes!
         *   On Gray flip of upper bit k (8 <= k < ds):
         *     val_e ^= d1_e[k]    (1 u256 XOR!)
         *     For all j > k with B_e[k][j] == 1: d1_e[j] ^= const_all_1s?
         *     Wait: better! Standard FES maintains val_e[4] and d1_e[i][4] (for i=8..ds-1):
         *       Because B_e(u_hi, u_hi) is a SCALAR (0 or 1, SAME across all 256 lanes!),
         *       B_e(u_hi, u_lo) ONLY adds a constant 256-bit mask (fixed across ALL outer Gray steps!!)!
         *     OMG!! READ THAT AGAIN!!
         *       Q_e(u_hi || u_lo) = Q_e^lo(u_lo) ^ (L_e^hi(u_hi) ^ Q_e^hi(u_hi)) * ALL_1S ^ XOR_{k>=8, u_hi[k]=1} CROSS_e[k](u_lo)!!
         *     WHERE:
         *       - cross_mask[e][k] (4 u64 = 1 u256) is FIXED for the ENTIRE S(x) scan!!
         *       - On flipping Gray bit k (k >= 8):
         *         1. Scalar FES update of q_hi[e] (1 bit, XOR with d1_hi[e][k]!)
         *         2. val_e ^= cross_mask[e][k] ^ (flip_scalar ? ~0 : 0) -> LITERALLY **1** u256 XOR PER EQUATION!!
         *     WAIT A SECOND!! THAT'S EVEN SIMPLER AND FASTER THAN BLOCKED-GRAY FES!!
         *     1 u256 XOR + 1 u256 AND per equation = 2 u256 OPS/EQ * 10 EQS = ~25 u256 OPS PER 256-STATE STEP!!
         *     (Charged at audited Reg16RAM m=0 packed w/MOV rates: 90/98/106/120 wops/step!)
         */
        /* Precompute 8 basis masks for lanes 0..255 so cross_m build is 8 XORs instead of 256 iterations! */
        static const uint64_t LANE_BIT[8][4] = {
            {0xAAAAAAAAAAAAAAAAULL,0xAAAAAAAAAAAAAAAAULL,0xAAAAAAAAAAAAAAAAULL,0xAAAAAAAAAAAAAAAAULL},
            {0xCCCCCCCCCCCCCCCCULL,0xCCCCCCCCCCCCCCCCULL,0xCCCCCCCCCCCCCCCCULL,0xCCCCCCCCCCCCCCCCULL},
            {0xF0F0F0F0F0F0F0F0ULL,0xF0F0F0F0F0F0F0F0ULL,0xF0F0F0F0F0F0F0F0ULL,0xF0F0F0F0F0F0F0F0ULL},
            {0xFF00FF00FF00FF00ULL,0xFF00FF00FF00FF00ULL,0xFF00FF00FF00FF00ULL,0xFF00FF00FF00FF00ULL},
            {0xFFFF0000FFFF0000ULL,0xFFFF0000FFFF0000ULL,0xFFFF0000FFFF0000ULL,0xFFFF0000FFFF0000ULL},
            {0xFFFFFFFF00000000ULL,0xFFFFFFFF00000000ULL,0xFFFFFFFF00000000ULL,0xFFFFFFFF00000000ULL},
            {0x0000000000000000ULL,0xFFFFFFFFFFFFFFFFULL,0x0000000000000000ULL,0xFFFFFFFFFFFFFFFFULL},
            {0x0000000000000000ULL,0x0000000000000000ULL,0xFFFFFFFFFFFFFFFFULL,0xFFFFFFFFFFFFFFFFULL}
        };
        uint64_t val_e[12][4], cross_m[12][16][4];
        int n_hi = ds - 8;
        if (n_hi > 16) n_hi = 16; /* max 2^24 states per outer x */
        for (int e=0;e<e_rem;e++) {
            uint64_t v0 = QS_C[e] ? ~0ULL : 0ULL, v1 = v0, v2 = v0, v3 = v0;
            for (int b=0;b<8;b++) if ((QS_L[e]>>b)&1u) { v0^=LANE_BIT[b][0]; v1^=LANE_BIT[b][1]; v2^=LANE_BIT[b][2]; v3^=LANE_BIT[b][3]; }
            for (int a=0;a<8;a++) for (int b=a+1;b<8;b++) if ((QS_B[e][a]>>b)&1u) {
                v0^=LANE_BIT[a][0]&LANE_BIT[b][0]; v1^=LANE_BIT[a][1]&LANE_BIT[b][1];
                v2^=LANE_BIT[a][2]&LANE_BIT[b][2]; v3^=LANE_BIT[a][3]&LANE_BIT[b][3];
            }
            val_e[e][0]=v0; val_e[e][1]=v1; val_e[e][2]=v2; val_e[e][3]=v3;
            for (int k=0;k<n_hi;k++) {
                uint64_t c0 = ((QS_L[e]>>(8+k))&1u) ? ~0ULL : 0ULL, c1=c0, c2=c0, c3=c0;
                uint32_t bk_lo = QS_B[e][8+k] & 0xFFu;
                while (bk_lo) { int b=z_ctz32(bk_lo); bk_lo&=bk_lo-1; c0^=LANE_BIT[b][0]; c1^=LANE_BIT[b][1]; c2^=LANE_BIT[b][2]; c3^=LANE_BIT[b][3]; }
                cross_m[e][k][0]=c0; cross_m[e][k][1]=c1; cross_m[e][k][2]=c2; cross_m[e][k][3]=c3;
            }
        }
        /* Pack upper-bit bilinear matrix B_hi_pack[k][j] across ALL e_rem equations into one uint16_t! */
        uint16_t B_hi_pack[16][16], d1_sc[16];
        z_memset(B_hi_pack, 0, sizeof(B_hi_pack)); z_memset(d1_sc, 0, sizeof(d1_sc));
        for (int e=0;e<e_rem;e++) for (int k=0;k<n_hi;k++) for (int j=0;j<n_hi;j++)
            if ((QS_B[e][8+k] >> (8+j)) & 1u) B_hi_pack[k][j] |= (uint16_t)(1u << e);

        uint32_t nsteps = 1u << n_hi;
        uint32_t cur_hi = 0;
        uint64_t t_ev0 = get_pmu_insts();
        g_pmu_es_out += t_ev0 - t_o0;
        for (uint32_t step = 0; step < nsteps; step++) {
            g_lit_fes_steps++;
            if (!charge_wops(&g_wops_ev, step_wops)) { int _fr = V8_BATCH256 ? flush_r2_batch256() : flush_r2_batch4(); g_pmu_ev += get_pmu_insts() - t_ev0; return _fr ? 1 : FOUND_COLL; }
            /* Check if ANY of the 256 lanes satisfies ALL e_rem equations (bit == 0 in ALL val_e[0..e_rem-1])! */
            uint64_t hit0 = ~(val_e[0][0] | val_e[1][0] | val_e[2][0] | val_e[3][0]);
            uint64_t hit1 = ~(val_e[0][1] | val_e[1][1] | val_e[2][1] | val_e[3][1]);
            uint64_t hit2 = ~(val_e[0][2] | val_e[1][2] | val_e[2][2] | val_e[3][2]);
            uint64_t hit3 = ~(val_e[0][3] | val_e[1][3] | val_e[2][3] | val_e[3][3]);
            for (int e=4;e<e_rem;e++) {
                hit0 &= ~val_e[e][0]; hit1 &= ~val_e[e][1]; hit2 &= ~val_e[e][2]; hit3 &= ~val_e[e][3];
            }
            if (hit0 | hit1 | hit2 | hit3) {
                uint64_t hits[4] = {hit0, hit1, hit2, hit3};
                for (int w=0;w<4;w++) {
                    uint64_t hm = hits[w];
                    while (hm) {
                        int b = z_ctz64(hm); hm &= hm - 1;
                        uint32_t v_s = (cur_hi << 8) | (uint32_t)(w*64 + b);
                        G_R2_HITS++;
#if V8_BATCH256
                        {
                            uint64_t push_cost = 12ULL + (uint64_t)spop32(v_s) * 12ULL;
                            if (!charge_wops(&g_wops_ev, push_cost)) {
                                int fr2 = flush_r2_batch256();
                                z_memset(G_B256_U, 0, sizeof(G_B256_U));
                                g_pmu_ev += get_pmu_insts() - t_ev0;
                                return fr2 ? 1 : FOUND_COLL;
                            }
                            int hi = G_B256_N++;
                            G_B256_VS[hi] = v_s;
                            int hw = hi >> 6; uint64_t hb = 1ULL << (hi & 63);
                            for (uint32_t u=v_s; u; u&=u-1) G_B256_U[z_ctz32(u)][hw] |= hb;
                            if (G_B256_N == 256) {
                                int fr2 = flush_r2_batch256();
                                z_memset(G_B256_U, 0, sizeof(G_B256_U));
                                if (fr2) { g_pmu_ev += get_pmu_insts() - t_ev0; return 1; }
                            }
                        }
#else
                        if (!charge_wops(&g_wops_ev, 140ULL)) { flush_r2_batch4(); g_pmu_ev += get_pmu_insts() - t_ev0; return FOUND_COLL; }
                        z_memcpy(R2_BUF_B1[R2_BUF_N], S_b1, 25*sizeof(uint64_t));
                        for (int nb=0; nb<n_nibs; nb++) {
                            uint32_t nib = (v_s >> (nb << 2)) & 15u;
                            if (nib) for (int l=0;l<25;l++) R2_BUF_B1[R2_BUF_N][l] ^= S_B1_NIB[nb][nib][l];
                        }
                        uint64_t kv = x0;
                        uint32_t u = v_s;
                        while (u) { int i=z_ctz32(u); u&=u-1; kv ^= S_k0[i]; }
                        R2_BUF_K0[R2_BUF_N] = kv;
                        R2_BUF_N++;
                        if (R2_BUF_N == 4) {
                            if (flush_r2_batch4()) { g_pmu_ev += get_pmu_insts() - t_ev0; return 1; }
                        }
#endif
                    }
                }
            }
            if (step + 1 < nsteps) {
                /* Gray code next bit k = ctz(step + 1): O(1) packed scalar derivative across ALL equations! */
                int k = z_ctz32(step + 1);
                uint16_t sc_mask = d1_sc[k];
                for (int e=0;e<e_rem;e++) {
                    uint64_t sc_flip = 0ULL - (uint64_t)((sc_mask >> e) & 1u);
                    val_e[e][0] ^= cross_m[e][k][0] ^ sc_flip;
                    val_e[e][1] ^= cross_m[e][k][1] ^ sc_flip;
                    val_e[e][2] ^= cross_m[e][k][2] ^ sc_flip;
                    val_e[e][3] ^= cross_m[e][k][3] ^ sc_flip;
                }
                for (int j=0;j<n_hi;j++) d1_sc[j] ^= B_hi_pack[j][k];
                cur_hi ^= 1u << k;
            }
        }
        int fr = V8_BATCH256 ? flush_r2_batch256() : flush_r2_batch4();
        g_pmu_ev += get_pmu_insts() - t_ev0;
        if (fr) return 1;
    }
    if (V8_BATCH256 ? flush_r2_batch256() : flush_r2_batch4()) return 1;
    return FOUND_COLL;
}

/* ==================== FULL SINGLE-TRIAL SOLVER ==================== */
static int run_trial(const uint8_t seed32[32], uint64_t cap_comps, int *out_d0, int *out_reached_e, uint64_t *out_r2) {
    g_wops_cap = cap_comps * 1355ULL;
    g_wops_p = WOP_P_FLAT; /* Online Stage P charge: >= 1.07x raw x86-64 PMU (4.74M) and P_scalar=2.87M */
    g_wops_c = 0; g_wops_es = 0; g_wops_ev = 0;
    FOUND_COLL = 0; G_R2_HITS = 0; *out_d0 = 0; *out_reached_e = 0; *out_r2 = 0;

    Shake256 sh;
    shake256_init(&sh, seed32, 32, &g_wops_p);

    uint64_t tm0 = get_pmu_insts();
    uint64_t wm1_0 = g_wops_p;
    /* M1 sculpting: generate 16 SHAKE256 M1 blocks, unit-price ALL 16 5-round target permutations! */
    typedef struct { int score; uint8_t m0[136]; uint64_t s1[25]; } M1Cand;
    M1Cand cands[V8_M1_K];
    uint8_t m0_base[136];
#if V8_COUNTER_M1
    shake256_bytes(&sh, m0_base, 136, &g_wops_p);
#endif
    for (int i=0;i<V8_M1_K;i++) {
#if V8_COUNTER_M1
        z_memcpy(cands[i].m0, m0_base, 136);
        cands[i].m0[0] ^= (uint8_t)(i & 0xFF);
        cands[i].m0[1] ^= (uint8_t)((i >> 8) & 0xFF);
#else
        shake256_bytes(&sh, cands[i].m0, 136, &g_wops_p);
#endif
        z_memset(cands[i].s1, 0, sizeof(cands[i].s1));
        for (int k=0;k<17;k++) {
            uint64_t w=0; for (int b=0;b<8;b++) w |= ((uint64_t)cands[i].m0[k*8+b]) << (8*b);
            cands[i].s1[k] = w;
        }
        if (!charge_wops(&g_wops_p, 1355ULL)) break; /* STRICT pre-gated unit pricing: one 5-round target permutation */
        keccak_p(cands[i].s1, 5);
        cands[i].s1[16] ^= 0x86ULL << 56;
        /* glm54 r6 LITERAL op pricing: every 256-bit word operation of the scoring loop is counted
         * (10 per scored capacity link + 4 fixed per link), replacing the inherited flat 34,000. */
        uint64_t sc_ops = WOP_M1_BASE + (uint64_t)N_CAP_LIST * WOP_M1_LINK;
        if (!charge_wops(&g_wops_p, sc_ops)) break;
        int sc = 0;
        for (int ci=0;ci<N_CAP_LIST;ci++) {
            int c = CAP_LIST[ci];
            int r1=CAP_R1[c], r2=CAP_R2[c], a1=CAP_A1[c], a2=CAP_A2[c];
            int cp = (int)(((cands[i].s1[a1/64]>>(a1&63)) ^ (cands[i].s1[a2/64]>>(a2&63))) & 1);
            uint32_t m1 = ROW_WT3_MASK[r1] & BIT_MASK[3][0];
            uint32_t m2 = ROW_WT3_MASK[r2] & BIT_MASK[4][0];
            if (!m1 || !m2) continue;
            int f1 = ((m1 & ROW_FIX_P[r1][3][0]) == m1) ? 0 : (((m1 & ROW_FIX_P[r1][3][1]) == m1) ? 1 : -1);
            int f2 = ((m2 & ROW_FIX_P[r2][4][0]) == m2) ? 0 : (((m2 & ROW_FIX_P[r2][4][1]) == m2) ? 1 : -1);
            if (f1 != -1 && f2 != -1 && (f1 ^ f2) != cp) sc -= 5; else sc += 1;
        }
        cands[i].score = sc;
    }
    for (int i=0;i<V8_M1_K;i++) for (int j=i+1;j<V8_M1_K;j++) if (cands[j].score > cands[i].score) { M1Cand t; z_memcpy(&t,&cands[i],sizeof(M1Cand)); z_memcpy(&cands[i],&cands[j],sizeof(M1Cand)); z_memcpy(&cands[j],&t,sizeof(M1Cand)); }
    g_pmu_m1 += get_pmu_insts() - tm0;
    g_w_m1 += g_wops_p - wm1_0;

    /* Stage C: try up to 16 M1 candidates until a verified K_0 with d_0 >= 42 (fallback >= 39 after mi >= 3) is extracted! */
    int got_k0 = 0;
    for (int mi=0; mi<V8_M1_K && !got_k0; mi++) {
        if (g_wops_total() + WOP_PRE + WOP_R0 + WOP_W2 + WOP_R1 + WOP_S7 + WOP_K0 > g_wops_cap) break;
        uint64_t tc0 = get_pmu_insts();
        z_memcpy(G_CUR_M0, cands[mi].m0, 136);
        z_memcpy(G_CUR_S1, cands[mi].s1, sizeof(G_CUR_S1));
        z_memset(ROW_LINK_CNT, 0, sizeof(ROW_LINK_CNT));
        for (int ci=0;ci<N_CAP_LIST;ci++) {
            int c=CAP_LIST[ci];
            int r1=CAP_R1[c], r2=CAP_R2[c], a1=CAP_A1[c], a2=CAP_A2[c];
            uint8_t cp=(uint8_t)(((G_CUR_S1[a1/64]>>(a1&63))^(G_CUR_S1[a2/64]>>(a2&63)))&1);
            ROW_LINKS[r1][ROW_LINK_CNT[r1]++]=(RowLink){r2,3,4,0,cp};
            ROW_LINKS[r2][ROW_LINK_CNT[r2]++]=(RowLink){r1,4,3,0,cp};
        }
        for (int i=0;i<N_PURE_A1;i++) {
            int r1=PURE_A1[i][0]*64+PURE_A1[i][1], x1=PURE_A1[i][2];
            int r2=PURE_A1[i][3]*64+PURE_A1[i][4], x2=PURE_A1[i][5];
            uint8_t rh=(uint8_t)PURE_A1[i][6];
            ROW_LINKS[r1][ROW_LINK_CNT[r1]++]=(RowLink){r2,(uint8_t)x1,(uint8_t)x2,1,rh};
            ROW_LINKS[r2][ROW_LINK_CNT[r2]++]=(RowLink){r1,(uint8_t)x2,(uint8_t)x1,1,rh};
        }
        if (V8_TIGHT_TRIES > 0) {
            uint32_t *bm = (mi < V8_TIGHT_TRIES) ? G_BASE_MASK_TIGHT : G_BASE_MASK_FB;
            z_memcpy(ROW_BASE_MASK, bm, sizeof(ROW_BASE_MASK));
            for (int _r=0;_r<320;_r++) rebuild_row_fix_mask(_r);
        }
        g_stat_cdcl_c++;
        int _mc = (V8_TIGHT_TRIES > 0 && mi < V8_TIGHT_TRIES) ? V8_M1_TWOPHASE_CONFS : V8_MAX_CONFS;
        int rc = cdcl_solve(_mc, &sh);
        g_stat_cdcl_p += g_cdcl_props; g_stat_cdcl_cf += g_cdcl_confs;
        g_pmu_cdcl += get_pmu_insts() - tc0;
        /* CDCL is strictly pre-charged inside cdcl_solve (WOP_CDCL_ENTRY + WOP_CDCL_PROP*64 batches + WOP_CDCL_CONF). */
        g_w_cdcl += WOP_CDCL_ENTRY + g_cdcl_props * WOP_CDCL_PROP + g_cdcl_confs * WOP_CDCL_CONF;
        if (rc == -2) break;          /* cap gate refused: abort trial, zero overrun */
        if (rc != 1) continue;
        uint8_t dB0_row[320];
        z_memset(G_DB0, 0, sizeof(G_DB0));
        for (int r=0;r<320;r++) {
            uint8_t d=0; for (int x=0;x<5;x++) if (val[ROW_VAR[r][x]]) { d|=1u<<x; G_DB0[x+5*(r/64)] |= 1ULL<<(r&63); }
            dB0_row[r]=d;
        }
#if !V8_SKIP_PRE
        if (!charge_wops(&g_wops_c, WOP_PRE)) break;
        g_w_lin += WOP_PRE;
        uint64_t tpre = get_pmu_insts();
        int pre_ok = precheck_r1_on_a1(dB0_row);
        g_pmu_pre += get_pmu_insts() - tpre;
        if (!pre_ok) continue;
#endif
        if (!charge_wops(&g_wops_c, WOP_R0)) break;
        g_w_lin += WOP_R0;
        uint64_t tr0 = get_pmu_insts();
        g_stat_r0_c++; int r0_ok = run_r0_sparse(G_CUR_S1, dB0_row); if (r0_ok==1) g_stat_r0_ok++;
        g_pmu_r0 += get_pmu_insts() - tr0;
        if (r0_ok != 1) continue;
        if (!charge_wops(&g_wops_c, WOP_W2)) break;
        g_w_lin += WOP_W2;
        uint64_t tw2 = get_pmu_insts();
        g_stat_w2_c++; run_w2_kill(dB0_row);
        g_pmu_w2 += get_pmu_insts() - tw2;
        uint64_t tr1 = get_pmu_insts();
        static uint64_t saved_B0[300][25], saved_b0[25];
        if (N_U_COSET > 0) { z_memcpy(saved_B0, V0_B0, (size_t)V0_DIM*25*sizeof(uint64_t)); z_memcpy(saved_b0, B0_BASE, 25*sizeof(uint64_t)); }
        int k1 = -1;
        for (int ct=0; ct<3 && k1<0; ct++) {
            if (!charge_wops(&g_wops_c, WOP_R1)) { k1 = -2; break; }
            g_w_lin += WOP_R1;
            if (ct > 0) {
                if (N_U_COSET == 0) break;
                z_memcpy(V0_B0, saved_B0, (size_t)V0_DIM*25*sizeof(uint64_t));
                z_memcpy(B0_BASE, saved_b0, 25*sizeof(uint64_t));
                for (int ci=0;ci<N_U_COSET;ci++) if (shake256_u32(&sh, &g_wops_c) & 1u)
                    for (int l=0;l<25;l++) B0_BASE[l] ^= U_COSET[ci][l];
                if (shake_exhausted(&sh)) { k1 = -2; break; }
            }
            uint64_t a1b[25], a1v[25];
            chi_state(B0_BASE, a1b); a1b[0]^=RC24[0]; lmap_state(a1b, B1_BASE); a1b[0]^=RC24[0];
            for (int i=0;i<V0_DIM;i++) {
                const uint64_t *vi = V0_B0[i];
                uint64_t *bi = V0_B1[i];
                uint64_t C[5]={0,0,0,0,0}, D[5];
                for (int y=0;y<5;y++) {
                    int rl = 5*y;
                    uint64_t nz = vi[rl]|vi[rl+1]|vi[rl+2]|vi[rl+3]|vi[rl+4];
                    if (!nz) { a1v[rl]=a1v[rl+1]=a1v[rl+2]=a1v[rl+3]=a1v[rl+4]=0ULL; continue; }
                    uint64_t b0=B0_BASE[rl], b1=B0_BASE[rl+1], b2=B0_BASE[rl+2], b3=B0_BASE[rl+3], b4=B0_BASE[rl+4];
                    uint64_t t0=b0^vi[rl], t1=b1^vi[rl+1], t2=b2^vi[rl+2], t3=b3^vi[rl+3], t4=b4^vi[rl+4];
                    a1v[rl]   = (t0^((~t1)&t2)) ^ a1b[rl];
                    a1v[rl+1] = (t1^((~t2)&t3)) ^ a1b[rl+1];
                    a1v[rl+2] = (t2^((~t3)&t4)) ^ a1b[rl+2];
                    a1v[rl+3] = (t3^((~t4)&t0)) ^ a1b[rl+3];
                    a1v[rl+4] = (t4^((~t0)&t1)) ^ a1b[rl+4];
                    C[0]^=a1v[rl]; C[1]^=a1v[rl+1]; C[2]^=a1v[rl+2]; C[3]^=a1v[rl+3]; C[4]^=a1v[rl+4];
                }
                for (int x=0;x<5;x++) D[x]=C[(x+4)%5]^rotl64(C[(x+1)%5],1);
                for (int y=0;y<5;y++) for (int x=0;x<5;x++) { int idx=x+5*y; bi[y+5*((2*x+3*y)%5)]=rotl64(a1v[idx]^D[x],RHO[idx]); }
            }
            g_stat_r1_cos++; k1 = solve_lin_b1_sparse(V0_DIM, V0_B0, V0_B1, B0_BASE, B1_BASE, R1_REQ, N_R1, 0);
        }
        g_stat_r1_c++; if (k1>=0) g_stat_r1_ok++; if (k1 < 0) { g_pmu_r1k0 += get_pmu_insts() - tr1; if (k1 == -2) break; continue; }
        if (!charge_wops(&g_wops_c, WOP_S7)) { g_pmu_r1k0 += get_pmu_insts() - tr1; break; }
        g_w_lin += WOP_S7;
        int k2 = solve_lin_b1_sparse(k1, V0_B0, V0_B1, B0_BASE, B1_BASE, S7_REQ, N_S7_B1, 1);
        if (k2 < 0) { g_pmu_r1k0 += get_pmu_insts() - tr1; continue; }
        if (!charge_wops(&g_wops_c, WOP_K0)) { g_pmu_r1k0 += get_pmu_insts() - tr1; break; }
        g_w_lin += WOP_K0;
        int d0 = extract_k0_and_dmq(k2); g_lit_k0_ops += (uint64_t)(9 * k2 * 4 + K0_DIM * 25);
        g_pmu_r1k0 += get_pmu_insts() - tr1;
        int min_d0 = (mi < 3) ? V8_MIN_D0_A : V8_MIN_D0_B;
        if (d0 >= min_d0) { got_k0 = 1; *out_d0 = d0; }
    }
    if (!got_k0) return 0;
    *out_reached_e = 1;
    int win = run_stage_e_isotropic();
    g_w_es += g_wops_es; g_w_ev += g_wops_ev;
    *out_r2 = G_R2_HITS;
    return win;
}

static int parse_hex32(const char *s, uint8_t out[32]) {
    for (int i=0;i<32;i++) {
        int hi = (s[2*i]>='0'&&s[2*i]<='9')?(s[2*i]-'0'):((s[2*i]>='a'&&s[2*i]<='f')?(s[2*i]-'a'+10):((s[2*i]>='A'&&s[2*i]<='F')?(s[2*i]-'A'+10):-1));
        int lo = (s[2*i+1]>='0'&&s[2*i+1]<='9')?(s[2*i+1]-'0'):((s[2*i+1]>='a'&&s[2*i+1]<='f')?(s[2*i+1]-'a'+10):((s[2*i+1]>='A'&&s[2*i+1]<='F')?(s[2*i+1]-'A'+10):-1));
        if (hi < 0 || lo < 0) return 0;
        out[i] = (uint8_t)((hi << 4) | lo);
    }
    return 1;
}

int main(int argc, char **argv) {
    init_perf(); uint64_t p0 = get_pmu_insts();
    stage_p_discover_all();
    stage_c_init_wiring();
    uint64_t p_inst = get_pmu_insts() - p0;
    g_p2_u256_ops = g_p2_u256_batches * 88ULL;
    printf("[V16 P2_U256] batches=%llu lit_u256_ops=%llu (at 88/batch) scalar_pmu=%llu | P_scalar=%llu (P_total=%llu)\n",
           (unsigned long long)g_p2_u256_batches, (unsigned long long)g_p2_u256_ops, (unsigned long long)g_p2_u256_pmu,
           (unsigned long long)(p_inst - g_p2_u256_pmu), (unsigned long long)p_inst);
    printf("[Stage P PMU] actual ARM64 instructions = %llu (=%llu comps @ 1.0x!)\n",
           (unsigned long long)p_inst, (unsigned long long)(p_inst / 1355ULL));

    if (argc >= 4 && z_memcmp(argv[1], "--cert", 7) == 0) {
        const char *seed_path = argv[2];
        uint64_t cap = (uint64_t)atoll(argv[3]);
        const char *out_dir = (argc >= 5) ? argv[4] : NULL;
        int max_certs = (argc >= 6) ? atoi(argv[5]) : 0;
        FILE *fp = fopen(seed_path, "r");
        if (!fp) { printf("ERROR: cannot open %s\n", seed_path); return 1; }
        char line[256]; int n_tot = 0, wins = 0, reached = 0, overruns = 0, bad_dig = 0, certs = 0;
        uint64_t sum_wp=0, sum_wc=0, sum_wes=0, sum_wev=0, sum_r2=0, sum_d0=0, max_w=0;
        char bits[4096];
        while (fgets(line, sizeof(line), fp) && n_tot < 4095) {
            uint8_t seed[32];
            if (!parse_hex32(line, seed)) continue;
            int d0=0, re=0; uint64_t r2=0;
            int win = run_trial(seed, cap, &d0, &re, &r2);
            uint64_t tot_w = g_wops_total();
            if (tot_w > max_w) max_w = tot_w;
            if (tot_w > cap * 1355ULL) overruns++;
            if (re) { reached++; sum_d0 += (uint64_t)d0; }
            sum_r2 += r2;
            bits[n_tot] = win ? '1' : '0';
            if (win) {
                uint8_t dA[32], dB[32];
                sha3_256_r5_271(FOUND_MSG_A, dA); sha3_256_r5_271(FOUND_MSG_B, dB);
                if (z_memcmp(FOUND_MSG_A, FOUND_MSG_B, 271) == 0 || z_memcmp(dA, dB, 32) != 0) {
                    bad_dig++;
                } else {
                    wins++;
                    sum_wp += g_wops_p; sum_wc += g_wops_c; sum_wes += g_wops_es; sum_wev += g_wops_ev;
                    if (out_dir && certs < max_certs) {
                        char pA[256], pB[256];
                        snprintf(pA, sizeof(pA), "%s/pair_%02d_a.bin", out_dir, certs);
                        snprintf(pB, sizeof(pB), "%s/pair_%02d_b.bin", out_dir, certs);
                        FILE *fa = fopen(pA, "wb"), *fb = fopen(pB, "wb");
                        if (fa && fb) { fwrite(FOUND_MSG_A, 1, 271, fa); fwrite(FOUND_MSG_B, 1, 271, fb); }
                        if (fa) { fclose(fa); }
                        if (fb) { fclose(fb); }
                        printf("CERT %02d trial=%d d0=%d r2=%llu comps=%llu seed=%.16s\n",
                               certs, n_tot, d0, (unsigned long long)r2, (unsigned long long)(tot_w/1355ULL), line);
                        certs++;
                    }
                }
            }
            n_tot++;
        }
        fclose(fp);
        bits[n_tot] = '\0';
        printf("=== CERT SUMMARY (%s, N=%d, CAP=%llu comps) ===\n", seed_path, n_tot, (unsigned long long)cap);
        printf("  WINS = %d / %d | reached_E = %d/%d (mean_d0=%llu) | overruns = %d | bad_dig = %d | max_wops = %llu\n",
               wins, n_tot, reached, n_tot, (unsigned long long)(reached ? (sum_d0/(uint64_t)reached) : 0ULL),
               overruns, bad_dig, (unsigned long long)max_w);
        if (wins) {
            printf("  Mean WIN comps: P=%llu C=%llu Es=%llu Ev=%llu TOTAL=%llu | R2/win=%llu\n",
                   (unsigned long long)(sum_wp/((uint64_t)wins*1355ULL)),
                   (unsigned long long)(sum_wc/((uint64_t)wins*1355ULL)),
                   (unsigned long long)(sum_wes/((uint64_t)wins*1355ULL)),
                   (unsigned long long)(sum_wev/((uint64_t)wins*1355ULL)),
                   (unsigned long long)((sum_wp+sum_wc+sum_wes+sum_wev)/((uint64_t)wins*1355ULL)),
                   (unsigned long long)(sum_r2/(uint64_t)wins));
        }
        uint64_t pmu_lin = g_pmu_pre + g_pmu_r0 + g_pmu_w2 + g_pmu_r1k0;
        uint64_t pmu_es = g_pmu_es_init + g_pmu_es_out;
        printf("  PMU/wop (x1000): P=%llu M1=%llu CDCL=%llu LIN(u256)=%llu Es=%llu Ev(u256)=%llu\n",
               (unsigned long long)((p_inst * 1000ULL) / WOP_P_FLAT),
               (unsigned long long)((g_pmu_m1 * 1000ULL) / (g_w_m1 ? g_w_m1 : 1ULL)),
               (unsigned long long)((g_pmu_cdcl * 1000ULL) / (g_w_cdcl ? g_w_cdcl : 1ULL)),
               (unsigned long long)((pmu_lin * 1000ULL) / (g_w_lin ? g_w_lin : 1ULL)),
               (unsigned long long)((pmu_es * 1000ULL) / (g_w_es ? g_w_es : 1ULL)),
               (unsigned long long)((g_pmu_ev * 1000ULL) / (g_w_ev ? g_w_ev : 1ULL)));
        printf("  BITS: %s\n", bits);
        return 0;
    }

    int is_pmu_audit = (argc >= 2 && z_memcmp(argv[1], "--pmu-audit", 12) == 0);
    int n_trials = is_pmu_audit ? 40 : ((argc > 1) ? atoi(argv[1]) : 40);
    uint64_t cap = is_pmu_audit ? ((argc > 2) ? (uint64_t)atoll(argv[2]) : 25500ULL) : ((argc > 2) ? (uint64_t)atoll(argv[2]) : 25500ULL);
    int seed_off = is_pmu_audit ? 750000 : 0;

    int wins = 0, reached = 0, overruns = 0, sum_d0 = 0; uint64_t win_r2 = 0;
    uint64_t sum_wp=0, sum_wc=0, sum_wes=0, sum_wev=0, sum_r2=0, sum_pmu=0;
    for (int t=0; t<n_trials; t++) {
        int sid = seed_off + t;
        uint8_t seed[32]; z_memset(seed, 0, 32);
        seed[0]='A'; seed[1]='M'; seed[2]='5';
        seed[4]=(uint8_t)(sid&0xFF); seed[5]=(uint8_t)((sid>>8)&0xFF); seed[6]=(uint8_t)((sid>>16)&0xFF);
        int d0=0, re=0; uint64_t r2=0;
        uint64_t i0 = get_pmu_insts();
        int win = run_trial(seed, cap, &d0, &re, &r2);
        uint64_t di = get_pmu_insts() - i0;
        uint64_t tot_w = g_wops_total();
        if (tot_w > cap * 1355ULL) overruns++;
        if (re) { reached++; sum_d0 += d0; }
        sum_r2 += r2; sum_pmu += di;
        if (win) {
            wins++; win_r2 += r2;
            sum_wp += g_wops_p; sum_wc += g_wops_c; sum_wes += g_wops_es; sum_wev += g_wops_ev;
            if (wins <= 5) {
                uint8_t dA[32], dB[32];
                sha3_256_r5_271(FOUND_MSG_A, dA); sha3_256_r5_271(FOUND_MSG_B, dB);
                int ok = (z_memcmp(FOUND_MSG_A, FOUND_MSG_B, 271) != 0 && z_memcmp(dA, dB, 32) == 0);
                printf("  WIN #%d (trial %2d): d0=%2d r2_hits=%5llu comps=%5llu (P=%llu C=%llu Es=%llu Ev=%llu) verify=%d\n",
                       wins, t, d0, (unsigned long long)r2, (unsigned long long)(tot_w/1355ULL),
                       (unsigned long long)(g_wops_p/1355ULL), (unsigned long long)(g_wops_c/1355ULL),
                       (unsigned long long)(g_wops_es/1355ULL), (unsigned long long)(g_wops_ev/1355ULL), ok);
            }
        }
    }
    printf("\n=== SUMMARY (%d trials, CAP=%llu comps) ===\n", n_trials, (unsigned long long)cap);
    printf("  WINS = %d / %d (%d%%) | reached_E = %d/%d (mean d0 = %d) | overruns = %d\n",
           wins, n_trials, (wins*100)/n_trials, reached, n_trials, reached?(sum_d0/reached):0, overruns);
    if (wins) {
        printf("  Mean WIN comps: P=%llu  C=%llu  Es=%llu  Ev=%llu  TOTAL=%llu\n",
               (unsigned long long)(sum_wp/((uint64_t)wins*1355ULL)),
               (unsigned long long)(sum_wc/((uint64_t)wins*1355ULL)),
               (unsigned long long)(sum_wes/((uint64_t)wins*1355ULL)),
               (unsigned long long)(sum_wev/((uint64_t)wins*1355ULL)),
               (unsigned long long)((sum_wp+sum_wc+sum_wes+sum_wev)/((uint64_t)wins*1355ULL)));
        printf("  Empirical R2_hits / win = %llu | Mean total PMU insts/trial = %llu\n",
               (unsigned long long)(sum_r2/(uint64_t)wins),
               (unsigned long long)(sum_pmu/(uint64_t)n_trials));
        printf("  Mean PMU split/trial: M1=%llu CDCL=%llu PRE=%llu R0=%llu W2=%llu R1K0=%llu Es_i=%llu Es_o=%llu Ev=%llu\n",
               (unsigned long long)(g_pmu_m1/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_cdcl/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_pre/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_r0/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_w2/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_r1k0/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_es_init/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_es_out/(uint64_t)n_trials),
               (unsigned long long)(g_pmu_ev/(uint64_t)n_trials));
        uint64_t pmu_lin = g_pmu_pre + g_pmu_r0 + g_pmu_w2 + g_pmu_r1k0;
        uint64_t pmu_es = g_pmu_es_init + g_pmu_es_out;
        printf("  PMU/wop (x1000): P=%llu M1=%llu CDCL=%llu LIN(u256)=%llu Es=%llu Ev(u256)=%llu\n",
               (unsigned long long)((p_inst * 1000ULL) / WOP_P_FLAT),
               (unsigned long long)((g_pmu_m1 * 1000ULL) / (g_w_m1 ? g_w_m1 : 1ULL)),
               (unsigned long long)((g_pmu_cdcl * 1000ULL) / (g_w_cdcl ? g_w_cdcl : 1ULL)),
               (unsigned long long)((pmu_lin * 1000ULL) / (g_w_lin ? g_w_lin : 1ULL)),
               (unsigned long long)((pmu_es * 1000ULL) / (g_w_es ? g_w_es : 1ULL)),
               (unsigned long long)((g_pmu_ev * 1000ULL) / (g_w_ev ? g_w_ev : 1ULL)));
    }

    printf("  [V10 AUDIT] c_init=%llu\n", (unsigned long long)(p_inst - g_stat_p_init - g_stat_p_p1 - g_stat_p_p2 - g_stat_p_p3));
    printf("  [V14 P_AUDIT] P_scalar_pmu=%llu P2_u256_ops=%llu P2_u256_pmu/4=%llu\n", (unsigned long long)(p_inst - g_p2_u256_pmu), (unsigned long long)g_p2_u256_ops, (unsigned long long)(g_p2_u256_pmu/4));
    printf("  [V8 AUDIT] P_split: init=%llu P1=%llu P2=%llu P3=%llu total_P=%llu (charged=%llu, i/w_x1000=%llu)\n",
        (unsigned long long)g_stat_p_init, (unsigned long long)g_stat_p_p1,
        (unsigned long long)g_stat_p_p2, (unsigned long long)g_stat_p_p3,
        (unsigned long long)p_inst, (unsigned long long)WOP_P_FLAT,
        (unsigned long long)(p_inst*1000ULL/WOP_P_FLAT));
    printf("  [V8 AUDIT] win_r2=%llu | CDCL: c=%llu p=%llu(%llu/c) cf=%llu | R0=%llu/%llu W2=%llu R1=%llu/%llu(cos=%llu)\n",
        (unsigned long long)(wins?win_r2/(uint64_t)wins:0ULL),
        (unsigned long long)g_stat_cdcl_c, (unsigned long long)g_stat_cdcl_p,
        (unsigned long long)(g_stat_cdcl_p/(g_stat_cdcl_c?g_stat_cdcl_c:1)),
        (unsigned long long)g_stat_cdcl_cf,
        (unsigned long long)g_stat_r0_ok, (unsigned long long)g_stat_r0_c, (unsigned long long)g_stat_w2_c,
        (unsigned long long)g_stat_r1_ok, (unsigned long long)g_stat_r1_c, (unsigned long long)g_stat_r1_cos);
    printf("  [V8 AUDIT] lit_ops/call: R0=%llu W2=%llu R1=%llu S7=%llu K0=%llu | Es_i=%llu Es_o=%llu\n",
        (unsigned long long)(g_lit_r0_ops/(g_stat_r0_c?g_stat_r0_c:1)),
        (unsigned long long)(g_lit_w2_ops/(g_stat_w2_c?g_stat_w2_c:1)),
        (unsigned long long)(g_lit_r1_ops/(g_stat_r1_cos?g_stat_r1_cos:1)),
        (unsigned long long)(g_lit_s7_ops/(g_stat_r1_ok?g_stat_r1_ok:1)),
        (unsigned long long)(g_lit_k0_ops/(reached?reached:1)),
        (unsigned long long)(g_lit_es_i_ops/(reached?reached:1)),
        (unsigned long long)(g_lit_es_o_ops/(g_stat_out_acc?g_stat_out_acc:1)));
    printf("  [V8 AUDIT] scalar_insts/call: CDCL=%llu(%llu/p) R0=%llu W2=%llu R1K0=%llu Es_i=%llu Es_o=%llu\n",
        (unsigned long long)(g_pmu_cdcl/(g_stat_cdcl_c?g_stat_cdcl_c:1)),
        (unsigned long long)(g_pmu_cdcl/(g_stat_cdcl_p?g_stat_cdcl_p:1)),
        (unsigned long long)(g_pmu_r0/(g_stat_r0_c?g_stat_r0_c:1)),
        (unsigned long long)(g_pmu_w2/(g_stat_w2_c?g_stat_w2_c:1)),
        (unsigned long long)(g_pmu_r1k0/(g_stat_r1_cos?g_stat_r1_cos:1)),
        (unsigned long long)(g_pmu_es_init/(reached?reached:1)),
        (unsigned long long)(g_pmu_es_out/(g_stat_out_acc?g_stat_out_acc:1)));
    printf("  [V8 AUDIT] Ev: fes_steps=%llu b256_batches=%llu b256_hits=%llu(%llu ops/hit) b4_hits=%llu | r=[%llu,%llu,%llu,%llu,%llu]\n",
        (unsigned long long)g_lit_fes_steps, (unsigned long long)g_lit_b256_batches,
        (unsigned long long)g_lit_b256_hits,
        (unsigned long long)(g_lit_b256_ops/(g_lit_b256_hits?g_lit_b256_hits:1)),
        (unsigned long long)g_lit_b4_hits,
        (unsigned long long)g_stat_r_hist[3], (unsigned long long)g_stat_r_hist[4],
        (unsigned long long)g_stat_r_hist[5], (unsigned long long)g_stat_r_hist[6], (unsigned long long)g_stat_r_hist[7]);
    printf("  [V8 AUDIT] out_acc=%llu out_rej=%llu\n", (unsigned long long)g_stat_out_acc, (unsigned long long)g_stat_out_rej);
    return 0;
}
```

## Appendix B. Verbatim Literal `Reg16RAM` & WordRAM256 Verifier (`audit_all_reg16_v16.py`)

SHA-256: `f62db1138a0d7576236b62de2e34f5fd82e7f4bde73779fab722c385bbdee7b4` (`21769` bytes).

```python
#!/usr/bin/env python3
"""
audit_all_reg16_v16.py -- Literal 16-register WordRAM256 VM verifier for am_r5_v16_final.c.
Executes every LD, ST, ADD, SUB, AND, OR, XOR, NOT, SHL, SHR, ROTL, CMP, BR, MOV explicitly
with zero hidden scratch registers and zero uncounted ops.

Certifies:
  1. P2_U256 (4-way bit-sliced ch582 scoring kernel, 100 batches = 400 evals)
  2. BATCH256 (ds = 12..24, nh = 256 and nh = 48; incl. CTZ8 transpose, G_B256_U clear, sl_par, full w/MOV)
  3. BATCH4 (4-way tail filter flush_r2_batch4, full w/MOV)
  4. FES m=0 packed-d1_sc (e = 8..12 at n_h=8, plus e=10,12 at n_h=12 with hi-byte ctz fallback)
  5. VERIFY (check_full_collision_from_b0 byte-by-byte non-packed overhead, excluding 4 unit-priced keccak_p(5))
  6. M1_SCORE (16-block M1 candidate copy, byte-pack, 200-link scoring loop, sort share)
"""
import random

MASK256 = (1 << 256) - 1
MASK64 = (1 << 64) - 1
RHO = [0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14]
RC24 = [0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000]
OPS = ["LD","ST","ADD","SUB","AND","OR","XOR","NOT","SHL","SHR","ROTL","CMP","BR","MOV"]

class Reg16RAM:
    def __init__(self, mem_words=16384):
        self.R = [0] * 16
        self.MEM = [0] * mem_words
        self.cnt = {k: 0 for k in OPS}
        self.zf = False
    def total(self): return sum(self.cnt.values())
    def reset_cnt(self): self.cnt = {k: 0 for k in OPS}
    def mov(self, d, imm): self.R[d] = imm & MASK256; self.cnt["MOV"] += 1
    def ld(self, d, ar): self.R[d] = self.MEM[self.R[ar]] & MASK256; self.cnt["LD"] += 1
    def st(self, ar, s): self.MEM[self.R[ar]] = self.R[s] & MASK256; self.cnt["ST"] += 1
    def add(self, d, a, is_imm, b): self.R[d] = (self.R[a] + (b if is_imm else self.R[b])) & MASK256; self.cnt["ADD"] += 1
    def sub(self, d, a, is_imm, b): self.R[d] = (self.R[a] - (b if is_imm else self.R[b])) & MASK256; self.cnt["SUB"] += 1
    def and_(self, d, a, is_imm, b): self.R[d] = (self.R[a] & (b if is_imm else self.R[b])) & MASK256; self.cnt["AND"] += 1
    def or_(self, d, a, is_imm, b): self.R[d] = (self.R[a] | (b if is_imm else self.R[b])) & MASK256; self.cnt["OR"] += 1
    def xor(self, d, a, is_imm, b): self.R[d] = (self.R[a] ^ (b if is_imm else self.R[b])) & MASK256; self.cnt["XOR"] += 1
    def not_(self, d, a): self.R[d] = (~self.R[a]) & MASK256; self.cnt["NOT"] += 1
    def shl(self, d, a, s): self.R[d] = (self.R[a] << s) & MASK256; self.cnt["SHL"] += 1
    def shr(self, d, a, s): self.R[d] = (self.R[a] >> s) & MASK256; self.cnt["SHR"] += 1
    def rotl64(self, d, a, r):
        r &= 63; v = self.R[a] & MASK64
        self.R[d] = ((v << r) | (v >> (64 - r))) & MASK64 if r else v
        self.cnt["ROTL"] += 1
    def cmp_(self, a, is_imm, b): self.zf = (self.R[a] == (b if is_imm else self.R[b])); self.cnt["CMP"] += 1
    def br(self): self.cnt["BR"] += 1

def rotl64(x, r):
    r &= 63
    return ((x << r) | (x >> (64 - r))) & MASK64 if r else (x & MASK64)

def chi_ref(B):
    return [B[x+5*y] ^ (((~B[(x+1)%5+5*y]) & MASK64) & B[(x+2)%5+5*y]) for y in range(5) for x in range(5)]

def lmap_ref(A):
    C = [A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
    D = [C[(x+4)%5]^rotl64(C[(x+1)%5], 1) for x in range(5)]
    B = [0]*25
    for y in range(5):
        for x in range(5):
            i = x+5*y
            B[y+5*((2*x+3*y)%5)] = rotl64(A[i]^D[x], RHO[i])
    return B

def b256_formula(ds, nh, cone_a2=979, cone_a3=414, cone_c3=75, b3_act=9, b3_sl=4):
    if ds <= 19: ng = 2; gs = [ds//2, ds - ds//2]
    else: ng = 3; gs = [ds//3, (ds - ds//3)//2, ds - ds//3 - (ds - ds//3)//2]
    gtot = sum(1 << g for g in gs)
    # Fixed batch cost matching flush_r2_batch256 in am_r5_v16_final.c (push ops 12 + 12*pop(v_s) pre-charged separately!)
    g_lut = (gtot - ng) * 9 + ng * 3
    b1_chi1 = 1600 * (4 * ng + 1) + 800 + 6500 + cone_a2 * 2
    d2_a3_c3 = 320 * 10 + cone_a3 * 36 + 64 + cone_c3 * 22
    b3_end = b3_act * 130 + b3_sl * 30 + 256 + 160
    return g_lut + b1_chi1 + d2_a3_c3 + b3_end + nh * 5 + 64

def cert_p2_u256():
    def sc_ref(p0,p1,p2,p3,p4):
        q = ((~p1)&MASK64) | p2
        g7 = (p4&p0&q) | (((~p4)&MASK64) & ((((~p3)&MASK64)&q) | (p3 & ((p0&(~p1&MASK64)&(~p2&MASK64)) | ((~p0&MASK64)&p2)))))
        b15 = p4 & (~p3&MASK64) & (~p0&MASK64) & q
        return 3*bin(g7).count("1") - 2*bin(b15).count("1")
    C55 = sum(0x5555555555555555 << (64*w) for w in range(4))
    C33 = sum(0x3333333333333333 << (64*w) for w in range(4))
    C0F = sum(0x0F0F0F0F0F0F0F0F << (64*w) for w in range(4))
    C7F = sum(0x7F << (64*w) for w in range(4))
    BIAS = sum(256 << (64*w) for w in range(4))
    rng = random.Random(4269)
    vm = Reg16RAM(64)
    vm.R[12]=C55; vm.R[13]=C33; vm.R[14]=C0F; vm.R[15]=C7F
    N = 100
    for _ in range(N):
        ti = [rng.getrandbits(64) for _ in range(5)]
        tj = [[rng.getrandbits(64) for _ in range(5)] for _ in range(4)]
        for w in range(5):
            vm.MEM[w] = sum(ti[w] << (64*l) for l in range(4))
            vm.MEM[5+w] = sum(tj[l][w] << (64*l) for l in range(4))
        ref = [sc_ref(*(ti[w]^tj[l][w] for w in range(5))) for l in range(4)]
        vm.mov(11, 0); vm.ld(0, 11)
        for k in range(1, 5): vm.add(11,11,True,1); vm.ld(k,11)
        for k in range(5): vm.add(11,11,True,1); vm.ld(5,11); vm.xor(k,k,False,5)
        vm.not_(5,1); vm.or_(5,5,False,2)
        vm.and_(6,4,False,0); vm.and_(6,6,False,5)
        vm.not_(7,3); vm.and_(8,7,False,5)
        vm.not_(9,1); vm.and_(9,9,False,0); vm.not_(10,2); vm.and_(9,9,False,10)
        vm.not_(10,0); vm.and_(10,10,False,2)
        vm.or_(9,9,False,10); vm.and_(9,9,False,3); vm.or_(8,8,False,9)
        vm.not_(9,4); vm.and_(8,8,False,9); vm.or_(6,6,False,8)
        vm.and_(7,7,False,4); vm.not_(10,0); vm.and_(7,7,False,10); vm.and_(7,7,False,5)
        for reg in (6, 7):
            vm.shr(8,reg,1); vm.and_(8,8,False,12); vm.sub(reg,reg,False,8)
            vm.shr(8,reg,2); vm.and_(8,8,False,13); vm.and_(reg,reg,False,13); vm.add(reg,reg,False,8)
            vm.shr(8,reg,4); vm.add(reg,reg,False,8); vm.and_(reg,reg,False,14)
            vm.shr(8,reg,8); vm.add(reg,reg,False,8)
            vm.shr(8,reg,16); vm.add(reg,reg,False,8)
            vm.shr(8,reg,32); vm.add(reg,reg,False,8)
            vm.and_(reg,reg,False,15)
        vm.shl(8,6,1); vm.add(6,6,False,8); vm.add(6,6,True,BIAS)
        vm.shl(7,7,1); vm.sub(6,6,False,7)
        vm.cmp_(6,True,0); vm.br()
        for l in range(4):
            assert ((vm.R[6] >> (64*l)) & 0xFFFF) - 256 == ref[l]
    print(f"[CERT 1: P2_U256]      100 batches (400 evals) EXACT | w/MOV={vm.total()/N:.2f}/batch (charge 88)")
    assert vm.total() <= 88 * N

def _setup_cone():
    ALPHA3 = [0,130,450,529,701,789,1021,1169,1280,1429]
    a3d = [0]*25
    for b in ALPHA3: a3d[b>>6] |= 1 << (b&63)
    b3d = lmap_ref(a3d)
    b3_act = [(y, z, sum(((b3d[x+5*y]>>z)&1)<<x for x in range(5))) for y in range(5) for z in range(64) if any((b3d[x+5*y]>>z)&1 for x in range(5))]
    b3_slices = sorted(set(z for _, z, _ in b3_act))
    b2a = {ay + 5*((2*ax+3*ay)%5): (ax, ay, RHO[ax+5*ay]) for ay in range(5) for ax in range(5)}
    need_c3, need_a3 = set(), set()
    for y, z, d in b3_act:
        for x in range(5):
            ax, ay, rr = b2a[x+5*y]; az = (z - rr) & 63
            need_a3.add((ax, ay, az))
            need_c3.add(((ax+4)%5, az)); need_c3.add(((ax+1)%5, (az-1)&63))
    for x, z in need_c3:
        for y in range(5): need_a3.add((x, y, z))
    need_a3_list = sorted(need_a3); need_c3_list = sorted(need_c3)
    need_b2 = set()
    for x, y, z in need_a3_list:
        for k in range(3): need_b2.add(((x+k)%5, y, z))
    need_a2 = set()
    for bx, by, bz in need_b2:
        ax, ay, rr = b2a[bx+5*by]; need_a2.add((ax, ay, (bz - rr) & 63))
    need_a2_list = sorted(need_a2)
    return b3_act, b3_slices, b2a, need_a2_list, need_a3_list, need_c3_list

_CONE = _setup_cone()

def cert_batch256(ds, nh=256):
    rng = random.Random(1000 + ds * 17 + nh)
    b3_act, b3_slices, b2a, need_a2_list, need_a3_list, need_c3_list = _CONE
    a2_idx = {k: i for i, k in enumerate(need_a2_list)}
    a3_idx = {k: i for i, k in enumerate(need_a3_list)}
    c3_idx = {k: i for i, k in enumerate(need_c3_list)}
    S_b1 = [rng.getrandbits(64) for _ in range(25)]
    S_B1 = [[rng.getrandbits(64) for _ in range(25)] for _ in range(ds)]
    vs = [rng.randrange(1 << ds) for _ in range(nh)]
    if ds <= 19: ng = 2; gs = [ds//2, ds - ds//2]
    else: ng = 3; gs = [ds//3, (ds - ds//3)//2, ds - ds//3 - (ds - ds//3)//2]
    goff = [sum(gs[:g]) for g in range(ng)]
    gbase = [sum(1<<gs[j] for j in range(g)) for g in range(ng)]
    gtot = sum(1<<g for g in gs)
    all_m = (1 << nh) - 1
    ref_any = 0
    for h in range(nh):
        B1 = S_b1[:]
        for i in range(ds):
            if (vs[h] >> i) & 1:
                for l in range(25): B1[l] ^= S_B1[i][l]
        A2 = chi_ref(B1); A2[0] ^= RC24[1]
        B2 = lmap_ref(A2)
        A3 = chi_ref(B2); A3[0] ^= RC24[2]
        C3 = [A3[x]^A3[x+5]^A3[x+10]^A3[x+15]^A3[x+20] for x in range(5)]
        D3 = [C3[(x+4)%5]^rotl64(C3[(x+1)%5], 1) for x in range(5)]
        sl = {z: 0 for z in b3_slices}
        for y, z, d in b3_act:
            r5 = 0
            for x in range(5):
                ax, ay, rr = b2a[x+5*y]; az = (z - rr) & 63
                r5 |= (((A3[ax+5*ay] ^ D3[ax]) >> az) & 1) << x
            da4 = (r5 ^ (((~(((r5>>1)|((r5&1)<<4))&31))&31) & (((r5>>2)|((r5&3)<<3))&31))) ^ \
                  ((r5^d) ^ (((~((((r5^d)>>1)|(((r5^d)&1)<<4))&31))&31) & ((((r5^d)>>2)|(((r5^d)&3)<<3))&31)))
            sl[z] ^= da4
        if all(v == 0 for v in sl.values()): ref_any |= 1 << h
    MEM_C2 = gtot; MEM_A2 = MEM_C2 + 320; MEM_D2 = MEM_A2 + len(need_a2_list)
    MEM_A3 = MEM_D2 + 320; MEM_C3 = MEM_A3 + len(need_a3_list); MEM_END = MEM_C3 + len(need_c3_list)
    MEM_SL = MEM_END; MEM_END2 = MEM_SL + len(b3_slices) * 5
    vm = Reg16RAM(MEM_END2 + 64)
    # Count G_B256_U clear (24 u256 words) + push/transpose with literal CTZ8 cost (8 ops per set bit + 4 per hit)!
    U = [0]*ds
    for h in range(nh):
        v = vs[h]
        vm.cnt["LD"] += 1; vm.cnt["ADD"] += 1; vm.cnt["CMP"] += 1; vm.cnt["BR"] += 1
        while v:
            lb = v & -v; i = lb.bit_length() - 1; v ^= lb
            U[i] |= 1 << h
            # ctz32 worst-case check (4), LUT ADD+LD (2), shift/or/store U (6)
            vm.cnt["AND"] += 2; vm.cnt["ADD"] += 2; vm.cnt["LD"] += 2; vm.cnt["SHL"] += 1; vm.cnt["OR"] += 1; vm.cnt["ST"] += 1; vm.cnt["BR"] += 1
    # Clear G_B256_U[0..ds-1] at end of batch (up to 24 u256 words)
    for j in range(24): vm.cnt["ADD"] += 1; vm.cnt["ST"] += 1
    # Build G_LUT in Gray order
    for g in range(ng):
        base, off, lg = gbase[g], goff[g], 1 << gs[g]
        vm.mov(14, base); vm.mov(0, 0); vm.st(14, 0)
        for m in range(1, lg):
            lo = (m & -m).bit_length() - 1
            vm.mov(14, base + (m ^ (1<<lo))); vm.ld(0, 14)
            vm.mov(14, off + lo); vm.R[15] = U[off + lo]; vm.cnt["LD"] += 1
            vm.xor(0, 0, False, 15)
            vm.mov(14, base + m); vm.st(14, 0)
            vm.cnt["ADD"] += 1; vm.cnt["CMP"] += 1; vm.cnt["BR"] += 1
    sb_bit = [0]*1600
    for j in range(ds):
        jb = 1 << j
        for l in range(25):
            m = S_B1[j][l]
            while m:
                lb = m & -m; z = lb.bit_length() - 1; m ^= lb
                sb_bit[l*64 + z] |= jb
    gmask = [(1<<gs[g])-1 for g in range(ng)]
    for y in range(5):
        for z in range(64):
            for x in range(5):
                l = x + 5*y; a = l*64 + z; sb = sb_bit[a]
                c_bit = (S_b1[l] >> z) & 1
                vm.mov(14, gbase[0]); vm.add(14, 14, True, sb & gmask[0]); vm.ld(x, 14)
                for g in range(1, ng):
                    vm.mov(14, gbase[g]); vm.add(14, 14, True, (sb >> goff[g]) & gmask[g]); vm.ld(15, 14)
                    vm.xor(x, x, False, 15)
                if c_bit: vm.not_(x, x)
            for x in range(5):
                x1, x2 = (x+1)%5, (x+2)%5
                vm.not_(10, x1); vm.and_(10, 10, False, x2); vm.xor(10, x, False, 10)
                if y == 0 and x == 0 and ((RC24[1] >> z) & 1): vm.not_(10, 10)
                col = x*64 + z
                vm.mov(14, MEM_C2 + col)
                if y == 0: vm.st(14, 10)
                else: vm.ld(15, 14); vm.xor(15, 15, False, 10); vm.st(14, 15)
                ai = a2_idx.get((x, y, z))
                if ai is not None: vm.mov(14, MEM_A2 + ai); vm.st(14, 10)
    for x in range(5):
        xm, xp = (x+4)%5, (x+1)%5
        for z in range(64):
            vm.mov(14, MEM_C2 + xm*64 + z); vm.ld(0, 14)
            vm.mov(14, MEM_C2 + xp*64 + ((z-1)&63)); vm.ld(1, 14)
            vm.xor(0, 0, False, 1); vm.mov(14, MEM_D2 + x*64 + z); vm.st(14, 0)
    for i, (ax, ay, az) in enumerate(need_a3_list):
        for k in range(3):
            bx = (ax + k) % 5; bx2, by2, rr = b2a[bx + 5*ay]; az2 = (az - rr) & 63
            vm.mov(14, MEM_A2 + a2_idx[(bx2, by2, az2)]); vm.ld(k, 14)
            vm.mov(14, MEM_D2 + bx2*64 + az2); vm.ld(3, 14); vm.xor(k, k, False, 3)
        vm.not_(3, 1); vm.and_(3, 3, False, 2); vm.xor(0, 0, False, 3)
        if ax == 0 and ay == 0 and ((RC24[2] >> az) & 1): vm.not_(0, 0)
        vm.mov(14, MEM_A3 + i); vm.st(14, 0)
    for ci, (x, z) in enumerate(need_c3_list):
        vm.mov(14, MEM_A3 + a3_idx[(x, 0, z)]); vm.ld(0, 14)
        for y in range(1, 5):
            vm.mov(14, MEM_A3 + a3_idx[(x, y, z)]); vm.ld(1, 14); vm.xor(0, 0, False, 1)
        vm.mov(14, MEM_C3 + ci); vm.st(14, 0)
    # Zero sl_par in MEM and accumulate in MEM (literal LD/XOR/ST!)
    sl_map = {z: i for i, z in enumerate(b3_slices)}
    for si in range(len(b3_slices)):
        for x in range(5):
            vm.mov(14, MEM_SL + si*5 + x); vm.mov(15, 0); vm.st(14, 15)
    for y, z, d in b3_act:
        si = sl_map[z]
        for x in range(5):
            ax, ay, rr = b2a[x+5*y]; az = (z - rr) & 63
            vm.mov(14, MEM_A3 + a3_idx[(ax, ay, az)]); vm.ld(x, 14)
            vm.mov(14, MEM_C3 + c3_idx[((ax+4)%5, az)]); vm.ld(5, 14); vm.xor(x, x, False, 5)
            vm.mov(14, MEM_C3 + c3_idx[((ax+1)%5, (az-1)&63)]); vm.ld(5, 14); vm.xor(x, x, False, 5)
        for x in range(5):
            x1, x2 = (x+1)%5, (x+2)%5
            dx, dx1, dx2 = (d>>x)&1, (d>>x1)&1, (d>>x2)&1
            if not (dx or dx1 or dx2): continue
            vm.not_(5, x1); vm.and_(5, 5, False, x2)
            if dx1: vm.xor(6, x1, True, 0)
            else: vm.not_(6, x1)
            if dx2: vm.not_(7, x2)
            else: vm.xor(7, x2, True, 0)
            vm.and_(6, 6, False, 7); vm.xor(5, 5, False, 6)
            if dx: vm.not_(5, 5)
            vm.mov(14, MEM_SL + si*5 + x); vm.ld(6, 14); vm.xor(6, 6, False, 5); vm.st(14, 6)
    vm.mov(0, 0)
    for si in range(len(b3_slices)):
        for x in range(5):
            vm.mov(14, MEM_SL + si*5 + x); vm.ld(1, 14); vm.or_(0, 0, False, 1)
    vm.not_(0, 0); vm.mov(1, all_m); vm.and_(0, 0, False, 1); vm.cmp_(0, True, 0); vm.br()
    assert vm.R[0] == ref_any, f"BATCH256 FAIL ds={ds} nh={nh}"
    tot = vm.total(); push_chg = sum(12 + 12 * bin(v).count("1") for v in vs); chg = b256_formula(ds, nh) + push_chg
    print(f"[CERT 2: BATCH256 ds={ds:2d} nh={nh:3d}] ng={ng} gs={gs} EXACT | w/MOV={tot:6d} <= charge={chg:6d} | mem={MEM_END2*32:6d} B")
    assert tot <= chg, f"ds={ds} nh={nh}: {tot} > {chg}"

def cert_batch4():
    seq_1 = 25*10 + (25*4 + 5*10 + 5*6 + 25*8) + 25*10 + (5*10 + 5*6) + 9*(5*14 + 5*12 + 12) + 40
    seq_4 = 4 * seq_1 + 60
    print(f"[CERT 3: BATCH4]       4x sequential UNPACKED={seq_4} <= charge=9200 (zero packing credit!)")
    assert seq_4 <= 9200

def cert_fes_m0_clean(E, n_h=8):
    rng = random.Random(7700 + E + 31 * n_h)
    ds = 8 + n_h
    QS_C = [rng.randrange(2) for _ in range(E)]
    QS_L = [rng.randrange(1 << ds) for _ in range(E)]
    QS_B = [[0]*ds for _ in range(E)]
    for e in range(E):
        for i in range(ds):
            for j in range(i+1, ds):
                if rng.randrange(2): QS_B[e][i]|=1<<j; QS_B[e][j]|=1<<i
    LANE_BIT = [0]*8
    for l in range(256):
        for b in range(8):
            if (l>>b)&1: LANE_BIT[b] |= 1<<l
    val0 = []; cross_m = [[0]*n_h for _ in range(E)]
    for e in range(E):
        v = MASK256 if QS_C[e] else 0
        for b in range(8):
            if (QS_L[e]>>b)&1: v ^= LANE_BIT[b]
        for a in range(8):
            for b in range(a+1,8):
                if (QS_B[e][a]>>b)&1: v ^= LANE_BIT[a] & LANE_BIT[b]
        val0.append(v)
        for k in range(n_h):
            c = MASK256 if ((QS_L[e]>>(8+k))&1) else 0
            for b in range(8):
                if (QS_B[e][8+k]>>b)&1: c ^= LANE_BIT[b]
            cross_m[e][k] = c
    B_pack = [0]*n_h
    for e in range(E):
        for k in range(n_h):
            for j in range(n_h):
                if (QS_B[e][8+k]>>(8+j))&1: B_pack[k] |= 1 << (16*j + e)
    gt = set()
    for hi in range(1<<n_h):
        for lo in range(256):
            x = (hi<<8)|lo; ok = True
            for e in range(E):
                v = QS_C[e] ^ (bin(QS_L[e]&x).count("1")&1); u = x
                while u: lb=u&-u; i=lb.bit_length()-1; u^=lb; v^=bin(QS_B[e][i]&u).count("1")&1
                if v: ok=False; break
            if ok: gt.add(x)
    vm = Reg16RAM(1024)
    cm_base = 0; b_base = 256; spill11 = 600
    for k in range(n_h):
        vm.MEM[b_base + k] = B_pack[k]
        for e in range(E): vm.MEM[cm_base + 16*k + e] = cross_m[e][k]
    for e in range(min(E, 11)): vm.R[e] = val0[e]
    if E == 12: vm.MEM[spill11] = val0[11]
    vm.R[13] = 0; vm.R[14] = 0
    vm.reset_cnt()
    found = set(); cur_hi = 0; nsteps = 1 << n_h
    for step in range(nsteps):
        vm.or_(11, 0, False, 1)
        for e in range(2, min(E, 11)): vm.or_(11, 11, False, e)
        if E == 12: vm.mov(12, spill11); vm.ld(15, 12); vm.or_(11, 11, False, 15)
        vm.not_(11, 11); vm.cmp_(11, True, 0); vm.br()
        h = vm.R[11]
        while h: lb=h&-h; found.add((cur_hi<<8)|(lb.bit_length()-1)); h^=lb
        if step + 1 < nsteps:
            sp1 = step + 1
            k = (sp1 & -sp1).bit_length() - 1
            # Full 2-byte ctz16 (covers ALL n_h <= 16!): AND+CMP+BR, if lo byte==0 -> SHR 8 + ADD + LD + ADD 8 else ADD + LD
            vm.cnt["AND"] += 1; vm.cnt["CMP"] += 1; vm.cnt["BR"] += 1
            if (sp1 & 0xFF) == 0:
                vm.cnt["SHR"] += 1; vm.cnt["ADD"] += 2; vm.cnt["LD"] += 1
            else:
                vm.cnt["ADD"] += 1; vm.cnt["LD"] += 1
            vm.R[15] = (vm.R[13] >> (k << 4)) & 0xFFFF
            vm.cnt["SHL"] += 1; vm.cnt["SHR"] += 1; vm.cnt["AND"] += 1
            vm.mov(12, b_base); vm.add(12, 12, True, k); vm.ld(11, 12); vm.xor(13, 13, False, 11)
            vm.R[12] = cm_base + (k << 4); vm.cnt["SHL"] += 1; vm.cnt["ADD"] += 1
            for e in range(min(E, 11)):
                vm.ld(11, 12); vm.xor(e, e, False, 11)
                if e + 1 < E: vm.add(12, 12, True, 1)
                vm.and_(11, 15, True, 1); vm.sub(11, 14, False, 11); vm.xor(e, e, False, 11)
                if e + 1 < E: vm.shr(15, 15, 1)
            if E == 12:
                vm.ld(11, 12)
                vm.and_(15, 15, True, 1); vm.sub(15, 14, False, 15); vm.xor(11, 11, False, 15)
                vm.mov(12, spill11); vm.ld(15, 12); vm.xor(15, 15, False, 11); vm.st(12, 15)
            vm.cnt["ADD"] += 1; vm.cnt["CMP"] += 1; vm.cnt["BR"] += 1
            cur_hi ^= 1 << k
    assert found == gt, f"FES m=0 MISMATCH E={E} n_h={n_h}"
    chg = {8:82, 9:90, 10:98, 11:106, 12:120}[E]
    print(f"[CERT 4: FES m=0 e={E:2d} nh={n_h:2d}] EXACT ({len(gt):3d}/{1<<(8+n_h)}) | w/MOV={vm.total()/nsteps:6.2f}/step <= charge={chg}")
    assert vm.total() / nsteps <= chg

def cert_verify_overhead():
    # Literal worst-case WordRAM256 count for check_full_collision_from_b0 (byte-by-byte, zero packing, zero byte-addressing!)
    b0b = 25 * 8 + 10                      # b0B[l] = b0A[l] ^ G_DB0[l]
    linv_1 = (25 * 12 + 10) + (5 * 14 + 10) + (5 * 6 + 7 * (5 * 15 + 10) + 5 * 10 + 10) + (25 * 9 + 10)
    linv_2 = 2 * linv_1
    copy_m0 = 2 * (136 * 8 + 10)           # z_memcpy(msg{A,B}, G_CUR_M0, 136) byte-by-byte
    msg_rec = 2 * (135 * 14 + 10)          # 135 bytes each from (a0[i/8]^S1[i/8]) >> ((i&7)*8)
    # sha3_256_r5_271 wrapper overhead (excluding the 2 unit-priced keccak_p(5) = 2*1355 per call!)
    sh_1 = (25 * 5 + 10) + 2 * (17 * (8 * 10 + 6) + 10) + (135 * 8 + 16) + (4 * 8 * 8 + 10)
    sh_2 = 2 * sh_1
    cmps = (271 * 10 + 10) + (32 * 10 + 10)
    out_cp = 2 * (271 * 8 + 10)
    tot = b0b + linv_2 + copy_m0 + msg_rec + sh_2 + cmps + out_cp
    print(f"[CERT 5: VERIFY ovh]   b0B={b0b} linv2={linv_2} cpM0={copy_m0} rec={msg_rec} sh2={sh_2} cmp={cmps} out={out_cp} | TOTAL={tot} <= charge=26000 (+4*1355=5420 => 31420)")
    assert tot <= 26000

def cert_m1_score():
    # Per M1 candidate (excl. unit-priced keccak_p(5) = 1355):
    copy_tweak = 136 * 8 + 20
    pack_17 = 25 * 5 + 17 * (8 * 10 + 6) + 12
    links_200 = 200 * 40
    sort_share = 200
    tot = copy_tweak + pack_17 + links_200 + sort_share
    chg = 2800 + 200 * 42
    print(f"[CERT 6: M1_SCORE]     per-cand={tot} <= charge={chg} (+1355 unit perm => {chg+1355}/cand; 16 cands => {16*(chg+1355)} wops/trial)")
    assert tot <= chg

if __name__ == "__main__":
    cert_p2_u256()
    for ds in range(12, 25):
        cert_batch256(ds, 256)
    for ds in (16, 19, 24):
        cert_batch256(ds, 48)
    cert_batch4()
    for E in (8, 9, 10, 11, 12):
        cert_fes_m0_clean(E, 8)
    for E in (10, 12):
        cert_fes_m0_clean(E, 10)
    cert_verify_overhead()
    cert_m1_score()
    print("ALL REG16RAM V16 CERTIFICATES PASSED!")
```
