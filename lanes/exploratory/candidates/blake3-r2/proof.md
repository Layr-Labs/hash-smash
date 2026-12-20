# `blake3-r2-exploratory` — Shared-Prefix `{17,18,19}` 8-Quartet Cube (`32`-`tau`, `AUT1`-tail, `44.47589`)

## 1. Summary
Builds on Stack D (`46.55456`, `62.52` expected ops/batch, `M_PEAK = 1,040,384 B < 1 MiB`) by expanding the Golden 4-`tau` quartet to the full **`{17,18,19}` 3-bit cube (`8` quartets / `32` `tau`s, `128 B` advice, `5.50×` raw gain)** with exact shared-prefix Stage-2 DP evaluation.

- **`AUT1` prefix sharing (this ledger):** bits `0..27` (`28/32`) state-identical across all 8 quartets → **`1.875×`** tail-branch multiplier on `CREDIT/5.5`.
- **`AUT2` prefix sharing (sensitivity bound):** bits `0..15` (`16/32`) state-identical → **`4.500×` `CREDIT/5.5` (`K_T = 45.23194`)** if `AUT2` dominates.
- **Inner loop & RAM:** unchanged (`Y9_FAST` mask `0x0E005001` and low byte `0x32` identical across all 32 `tau`s; `M_PEAK = 1,040,384 B`, `memory_log2_bytes = 19.98868`).

## 2. Exact Integer Cost Ledger (`C_COMP = 430`)
| Term | Stack D (`46.55456`) | `8q` Cube `AUT1`-tail (`44.47589`) |
| --- | ---: | ---: |
| `RUN_OUTER` | `20,204` | `3,673` |
| `FIXED_TOTAL` | `27,060,065,691,838,695` | `4,920,498,953,319,246` |
| `WB` | `1,126,809,963,321,961` | `204,874,538,785,811` |
| `W_OUTER` | `55,632,604,059` | `10,115,018,919` |
| `CREDIT` | `15,184,857,935,772,901` | `5,176,656,114,468,034` |
| `S_OUT` | `1,039,863,122,003,982` | `189,066,022,182,542` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`44,441,202,794,279,902`** | **`10,520,656,192,512,856`** |
| **`time_log2`** | **`46.55456`** | **`44.47589` (exact `44.47588136`)** |

## 3. Explicit Soundness Caveats
1. Stage-2 per-bit compatibility factors `h(b17)`, `h(b18)`, `h(b19)` remain unconfirmed against the unrecoverable `849dbf68` `c[j]` solver.
2. If `AUT2` branching (`16/32` shared bits, `4.500×`) dominates instead of `AUT1` (`28/32`, `1.875×`), `K_T` rises to `45.23194`.
3. Inherits Stack D's dirty-guard `55`-op `Y9_7LANE_CORE` assumption.
