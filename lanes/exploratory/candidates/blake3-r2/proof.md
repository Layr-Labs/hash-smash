# `blake3-r2-exploratory` — Strictly `AUT2`-Nonzero `6q` (`24`-`tau`) + `AUT1`/`AUT2` Bit-Sliced SWAR (`44.44819`)

## 1. Summary & Soundness Fix
Re-scopes the prior `8q` (`44.15968`) candidate to the **strictly `AUT2`-nonzero `6q` subset** (`Tier 2`: `[]`, `[17]`, `[18]`, `[17,18]`, `[19]`, `[17,19]`; `24` `tau`s, `96 B` advice, `4.50×` raw gain), dropping `q=6` (`[18,19]`, `0xC0000`) and `q=7` (`[17,18,19]`, `0xE0000`) where full `AUT2` DP returned `0` solutions.

- **`AUT1` 8-bit uniform-carry SWAR (`32,768/32,768`, `0` mismatches):** Because `dy = 0` and `dz = ETA` are uniform across all quartets, `(ca, cb)` at bits `28..31` is identical across all quartets.
- **`AUT2` 24-bit bit-sliced SWAR (`49,152/49,152`, `0` mismatches):** `sigma(tau)` differs only on bits `[16, 17, 18, 19]` across all quartets; packing `3 × 8`-bit carry masks (`k_m`, `ca_m`, `cb_m` = `24` bits of one 256-bit word) evaluates the entire divergence window in parallel, closing the `AUT2` worst-case gap (`45.23194` → `44.44819` on `6q`).
- **Inner loop & RAM:** unchanged from Stack D (`62.52` expected ops/batch, `M_PEAK = 1,040,384 B < 1 MiB`, `memory_log2_bytes = 19.98868`).
- **Inline verification:** `frontline.py --selftest` directly asserts `_dp_count(ETA, theta(t), 0) > 0` and `_dp_count(sigma(t), EPS0, DY3) > 0` for all `24` `tau`s.

## 2. Exact Integer Cost Ledger (`C_COMP = 430`)
| Term | Prior `8q` (`44.15968`, had `AUT2=0` on `q=6,7`) | Sound `6q` + `AUT1`/`AUT2` SWAR (`44.44819`) |
| --- | ---: | ---: |
| `RUN_OUTER` | `3,673` | `4,489` |
| `FIXED_TOTAL` | `4,920,498,953,319,246` | `6,013,347,931,519,710` |
| `WB` | `204,874,538,785,811` | `250,402,214,071,546` |
| `W_OUTER` | `10,115,018,919` | `12,362,800,902` |
| `CREDIT` (`1.125×`) | `3,105,993,668,680,820` | `3,796,214,483,943,225` |
| `S_OUT` | `189,066,022,182,542` | `231,080,693,778,662` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`8,449,993,746,725,642`** | **`10,320,608,134,852,349`** |
| **`time_log2`** | **`44.15968`** | **`44.44819` (exact `44.44818465`)** |

Sensitivity for `AUT2` SWAR overhead on `6q`:
- `1.125×` (ideal 4b SWAR): **`44.44819`**
- `1.1875×` (2-op pack/unpack): **`44.47737`**
- `1.25×` (conservative): **`44.50598`**

## 3. Remaining Soundness Caveats
1. Stage-2 per-bit compatibility factors `h(b17)`, `h(b18)`, `h(b19)` remain unconfirmed against the unrecoverable `849dbf68` `c[j]` solver.
2. Inherits Stack D's dirty-guard `55`-op `Y9_7LANE_CORE` assumption.
