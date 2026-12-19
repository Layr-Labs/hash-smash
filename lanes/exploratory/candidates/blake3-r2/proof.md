# BLAKE3-2R Exploratory Candidate — `b = 7` (`t < 2^39`) + `512 KiB` `TBL32[131,072]` (`47.38645`)

## 1. Overview
This candidate improves the Golden 4-`tau` `blake3-r2-exploratory` attack (`47.72110` officially in review as `849dbf68-73a1-4f06-b35e-92ccb76418cf`, and `47.45629` with the `b = 8` `256 KiB` `66`-op branchless `TBL32` probe) to **`K_T = 47.38645`** (`exact_kt = 47.38644807...`, **`M_PEAK = 1,040,384 B`**, `memory_log2_bytes = 19.98868`) by exploiting the `284.31 KiB` of Phase 1 RAM freed by `TBL32`:

- **Counter bound narrowed from `b = 8` (`t < 2^40`) to `b = 7` (`1 <= t < 2^39`)**: `diff = 127 - rhs_lo ∈ [1, 127]` (`7` bits, `v[13] ∈ [0, 127]`). This halves **`S_OUT`** from `8,318,904,975,788,046` (`7566 * 2^40 + 34,830`) to **`4,159,452,487,911,438`** (`7566 * 2^39 + 34,830`), saving `~4.16 × 10^15` machine ops (`-5.0%` of `N_TOTAL`).
- **`TBL32` doubled from `65,536` (`256 KiB`) to `131,072` (`512 KiB`) entries**: `16,384 × 256-bit` words indexed by `slot = RHS[7..23]` (`17` bits). The load factor stays identically **`lam = 7 * 6 * 2^29 / (2^8 * 2^7 * 2^17) = 5.25`**, with zero extra inner-loop ops (`66` ops/batch).
- **Phase 1 RAM**: `757,440 + 262,144 = 1,019,584 B` (`995.69 KiB`, `28.31 KiB` spare under `1,024 KiB`).

## 2. Exact Golden 4-`tau` Differential & Advice Record
Fixed nonuniform advice (`7` log2 bytes):
- `IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)`
- `PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)`
- `LEN_A = 62`, `LEN_B = 64`, `FLAGS = 3`, `ROOT_FLAGS = 11`, `DELTA5 = (-2) & M`
- `W4_62 = 0x22`, `W4B_62 = 0x24`, `W13 = 0x83FE8009`
- `X3_62 = 0x25873834`, `X7 = 0xDA78C7A8`, `X11 = 0x60000040`, `X15 = 0xFFAFF608`
- `Y3 = 0xF789B8F3`, `Y7 = 0x48FCFF71`, `Y11 = 0x0DF48048`, `Y15 = 0xA3FE7FB8`
- `DY3 = 0x10ED8E19`, `DY11 = 0xEC12FF5F`
- `ETA = 0x7E297112`, `BETA0 = 0x0A314150`, `BC0 = 0x141500A3`, `QC0 = 0x140100A2`, `EPS0 = 0x2639516E`, `CE20 = 2`
- `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)`
- `E1_STAR_ODD = 0x34FE7808`, `OM_STAR = 0x7FD18095`, `Y4_STAR = 0x3D73FD10`, `TGT_Y4_ODD = 0x3D74BF15`, `W15_STAR = 0x0000C205`
- `L = [2^55, 2^56, 2^56, 2^55]`, `c = [589824, 491520, 81920, 98304]`
- `R_EFF_STAR = 15,393,162,788,864`, `FACTOR = floor(97 * R_EFF_STAR / 100) = 14,931,367,905,198`

Exact invariants verified directly in `experiments/frontline.py`:
1. Round-1 column 2 cancels to zero identically for `W4_62 = 0x22`, `W4B_62 = 0x24`, `DELTA5 = -2`.
2. Round-2 column 3 outputs `(Y3, Y7, Y11, Y15)` identically for message A and matches on `Y7` and `Y15` identically between A and B.
3. `(Y4_STAR + W15_STAR) & 0xFFFFFFFF == TGT_Y4_ODD`.
4. Exact 6-bit `Y9_FAST` filter: `((w_y9 ^ ((w_y9 >> 1) & B7_0E001001)) & B7_0E005001) ^ B7_08005000` (`5` ops, `1/64` pass rate, `0` FN).

## 3. Branchless `66`-op `TBL32[131,072]` 7-Lane SWAR Probe
Packing `8` 32-bit entries per `256`-bit word gives `16,384` words (`524,288 B = 512 KiB`).
For a `36`-bit-strided 7-lane input `w_rhs`:
- Hoist `w_idx_all = w_rhs >> 10` (`1` op) and `w_sub_all = w_rhs >> 2` (`1` op).
- Note that `((lane >> 7) & 7) << 5 == (lane >> 2) & 0xE0`, eliminating all 7 per-lane `SHL` instructions.
- Per lane `i = 0..6`: `idx = (w_idx_all >> 36i) & 0x3FFF`, `sub = (w_sub_all >> 36i) & 0xE0`, `LD table[idx]`, extract `(word >> sub) & 0xFFFFFFFF`, pack into `w_tbl` (`59` ops across 7 lanes).
- Compare against `diff_w = B7_7F - (w_rhs & B7_7F)` across full 32-bit lanes (`5` ops).
- Total: **`2 + 59 + 5 = 66` ops/batch** (`0` branches, `0` false negatives).

## 4. Exact Cost Ledger (`collision-frontier-v5`, `C_COMP = 430`)

| Component | `b = 8` (`47.45629`) | `b = 7` (`47.38645`) |
|---|---:|---:|
| `TBL32` size | `256 KiB` (`8,192` words) | `512 KiB` (`16,384` words) |
| `lam` / `p_hit` | `5.25` / `0.990867` | `5.25` / `0.986981` |
| `U_OUTER_FIXED` | `2,972,026,110,131` | `2,972,026,142,899` |
| `RUN_OUTER` | `19,649` | `19,727` |
| `FIXED_TOTAL` | `58,400,313,064,074,150` | `58,632,131,747,111,472` |
| `WB` | `1,095,871,968,510,149` | `1,100,186,425,079,087` |
| `W_OUTER` | `55,632,604,059` | `55,632,604,059` |
| `CREDIT` | `15,184,857,935,772,901` | `15,184,857,935,772,901` |
| `S_OUT` | `8,318,904,975,788,046` | `4,159,452,487,911,438` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`83,029,554,025,487,609`** | **`79,106,234,677,217,261`** |
| **`K_T = ceil5(log2(N_TOTAL / 430))`** | **`47.45629`** | **`47.38645`** |
| `Phase 1 RAM` | `757,440 B` (`739.69 KiB`) | `1,019,584 B` (`995.69 KiB`) |
| `M_PEAK` | `1,040,384 B` (`19.98868`) | `1,040,384 B` (`19.98868`) |

## 5. Verification Results
- `frontline.py --selftest 10001`: `ok: true`, `power_certs: true`, `tbl32_exact_matches: 70007`, `tbl32_hits: 2505`, `ops_per_batch: 66`, `r1_col2_cancel: true`, `golden_invariants: true`, `ledger_ok: true`.
- Organizer `digest-xor-mask` protocol: closed-form 62B / 64B pairs (`t=0, flags=11`) pass `100/100` exact checks with `mask_ok: 1, mismatches: 0`.
- `local_tracks.py check blake3-r2-exploratory`: `mechanically_valid`, `submission_state: ready`.
