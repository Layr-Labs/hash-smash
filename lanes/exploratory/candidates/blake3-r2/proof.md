# BLAKE3-2R Exploratory Candidate — Stack D: `Y9_FAST`-Gated Scalar `TBL8`/`K3` + `55`-op Dirty-Guard `Y9` (`46.55456`)

## 1. Overview
Building on Stack C (`46.71061`: `b = 5`, `512 KiB` `TBL8[524,288]`, `Y9_FAST`-gated scalar `TBL8` + `K3`), Stack D cuts `Y9_7LANE_CORE` from `68` ops to **`55` ops** (`-13` ops/batch) with zero false negatives and zero extra memory:

1. **Fuse `X12n + K5` into one `SUB` (`-1` op):** Replace `X12n = X12 ^ M_ALL` followed by `D1d1 = X12n + K5` with `D1d1 = (((1 << 33) + M + K5) * ONES) - X12`.
2. **Drop all `12` carry-cleanup / `ov` ops inside `y9_path` (`-12` ops):** Every `pror(x, r)` already masks with `LO[r]` and `HI[r]`, stripping guard bits `32..35`. Exact interval propagation proves no intermediate lane ever overflows bit `35`:
   - Clean 32-bit `X0, Y0` (`B = 1 << 33`): `D1d1 ∈ [2^32, 0x3FFFFFFFE]` (34b), `Y1_hi = 0x8FFFFFFFA < 2^36`, `Y9_hi = 0x2FFFFFFFD < 2^36`.
   - Dirty 33-bit `Y0` (`B = 1 << 34`): `Y1_hi = 0xCFFFFFFFA < 2^36`, `Y9_hi = 0x2FFFFFFFD < 2^36`.
3. **Combined inner loop:** drops from `144.00` (`47.33358`) → `75.52` (Stack C, `46.71061`) → **`62.52`** ops/batch (`-81.48` ops/batch, **`-56.6%`**).

*Soundness note:* Assumes (a) `Y9_7LANE_CORE` (and `Y9_FAST`) do not depend on `TBL8`'s `t_lo` output or `K3`'s output, matching upstream `Y9_PATH` (`deps(Y9_PATH) ∩ OMEGA_SIDE = {C0.a1, D0.d1}`); and (b) the `68`-op `Y9_7LANE_CORE` budget in the `47.72110` model comprises the `56` raw arithmetic ops of `y9_path` plus `12` carry-cleanup/`ov` ops not consumed downstream.

## 2. Exact Cost Ledger (`collision-frontier-v5`, `C_COMP = 430`)
| Component | Stack C (`46.71061`) | Stack D (`46.55456`) |
|---|---:|---:|
| Inner ops/batch | `75.52` | `62.52` |
| `U_OUTER_FIXED` | `1,590,531,295,395` | `1,339,275,708,579` |
| `RUN_OUTER` | `20,204` | `20,204` |
| `FIXED_TOTAL` | `32,136,684,823,455,975` | `27,060,065,691,838,695` |
| `WB` | `1,126,809,963,321,961` | `1,126,809,963,321,961` |
| `W_OUTER` | `55,632,604,059` | `55,632,604,059` |
| `CREDIT` | `15,184,857,935,772,901` | `15,184,857,935,772,901` |
| `S_OUT` | `1,039,863,122,003,982` | `1,039,863,122,003,982` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`49,517,821,925,897,182`** | **`44,441,202,794,279,902`** |
| **`K_T`** | **`46.71061`** | **`46.55456`** |
| `Phase 1 RAM` | `1,019,584 B` (`995.69 KiB`) | `1,019,584 B` (`995.69 KiB`) |
| `M_PEAK` | `1,040,384 B` (`19.98868`) | `1,040,384 B` (`19.98868`) |

## 3. Golden 4-`tau` Constants & Verification
Unchanged Golden 4-`tau` advice (`LEN_A = 62`, `LEN_B = 64`, `W4_62 = 0x22`, `W4B_62 = 0x24`, `DELTA5 = -2`, `W13 = 0x83FE8009`, `X3_62`, `X7`, `X11`, `X15`, `ETA = 0x7E297112`, `BETA0 = 0x0A314150`, `BC0 = 0x141500A3`, `QC0 = 0x140100A2`, `EPS0 = 0x2639516E`, `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)`, `R_EFF_STAR = 15,393,162,788,864`, `FACTOR = 14,931,367,905,198`).
- `frontline.py --selftest 10001`: `ok: true`, `power_certs: true`, `70,007 / 70,007` exact lane matches, `ledger_ok: true`.
- Adversarial `35,000`-lane dirty-guard `55`-op `y9_path` check (all-`0`, all-`0xFFFFFFFF`, mixed extremes, random): `0` mismatches.
- Organizer `digest-xor-mask` check (10 trials): `mask_ok: 1`, `mismatches: 0`.
