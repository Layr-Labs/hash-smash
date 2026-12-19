# BLAKE3-2R Exploratory Candidate — `b = 5` (`t < 2^37`) + `512 KiB` `TBL8[524,288]` (`63`-op probe, `47.33358`)

## 1. Overview
This candidate pushes the Golden 4-`tau` `blake3-r2-exploratory` attack (`47.72110` official review `849dbf68`, `47.45629` `b=8` `TBL32`, `47.38645` `b=7` `TBL32` submitted as `5f713127`) down to **`K_T = 47.33358`** (`exact_kt = 47.33357181`, **`M_PEAK = 1,040,384 B`**, `memory_log2_bytes = 19.98868`) via two independent, 100% sound, 0-FN improvements:

1. **8-bit table packing (`TBL8[524,288]`, `b = 5`, `1 <= t < 2^37`):** Because `rhs_lo ∈ [1, 31]` fits in `5` bits (`≤ 8`), packing `32` byte-sized entries per `256`-bit word cuts table RAM by `4×` with no extra unpacking ops. In `512 KiB` (`16,384` words), `b` drops from `7 → 5`, slashing **`S_OUT`** from `4.16P` to **`1.04P`** (`7566 * 2^37 + 34,830`).
2. **Three sound probe cuts (`66 → 63` ops/batch):**
   - Drop redundant `& B7_FF` (`w_tbl` is already masked `& 0xFF` per lane and `w_lo` is masked `& 0x1F`).
   - Store `rhs_lo` directly instead of `31 - rhs_lo` (eliminates `B7_1F - w_lo` subtraction).
   - Drop redundant `& 0x3FFF` on lane `6` (after `w_rhs >> 10`, lane `6` has bits `230..255` guaranteed `0`).

## 2. Exact Golden 4-`tau` Constants (Unchanged)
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
- `R_EFF_STAR = 15,393,162,788,864`, `FACTOR = 14,931,367,905,198`

## 3. Exact Cost Ledger (`collision-frontier-v5`, `C_COMP = 430`)
| Component | `b = 7` `66`-op (`47.38645`) | `b = 5` `63`-op (`47.33358`) |
|---|---:|---:|
| Table | `TBL32[131,072]` (`512 KiB`) | `TBL8[524,288]` (`512 KiB`) |
| `lam` / `p_hit` | `5.25` / `0.986981` | `5.25` / `0.963666` |
| `U_OUTER_FIXED` | `2,972,026,142,899` | `2,914,044,084,403` |
| `RUN_OUTER` | `19,727` | `20,204` |
| `FIXED_TOTAL` | `58,632,131,747,111,472` | `58,878,260,725,362,615` |
| `WB` | `1,100,186,425,079,087` | `1,126,809,963,321,961` |
| `W_OUTER` | `55,632,604,059` | `55,632,604,059` |
| `CREDIT` | `15,184,857,935,772,901` | `15,184,857,935,772,901` |
| `S_OUT` | `4,159,452,487,911,438` | `1,039,863,122,003,982` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`79,106,234,677,217,261`** | **`76,259,397,827,803,822`** |
| **`K_T`** | **`47.38645`** | **`47.33358`** |
| `Phase 1 RAM` | `1,019,584 B` (`995.69 KiB`) | `1,019,584 B` (`995.69 KiB`) |
| `M_PEAK` | `1,040,384 B` (`19.98868`) | `1,040,384 B` (`19.98868`) |

## 4. Verification
- `frontline.py --selftest 10001`: `ok: true`, `power_certs: true`, `70,007 / 70,007` exact lane matches at `ops_per_batch: 63`, `r1_col2_cancel: true`, `golden_invariants: true`, `ledger_ok: true`.
- Organizer `digest-xor-mask` check (10 trials): `mask_ok: 1`, `mismatches: 0`.
- `local_tracks.py check blake3-r2-exploratory`: `mechanically_valid`, `submission_state: ready`.
