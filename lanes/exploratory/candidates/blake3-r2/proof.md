# `blake3-r2-exploratory` — `{17,18,19}` 8q Cube + `8`-bit `AUT1` Tail SWAR (`44.15968`)

## 1. Summary
Builds on the `8q` `{17,18,19}` cube (`44.47589`, `32` `tau`s, `5.50×` raw gain, `128 B` advice) by replacing unpacked `AUT1` tail branching (`1.875×`) with an **exact `8`-bit bit-sliced SWAR tail check (`1.125×`)** verified **`32,768/32,768` (`0` mismatches)** across all `j = 0..3`, all `4` prefix carry states at bit `28`, all `256` `(a, v)` tails, and all `8` quartets.

- **Uniform carry discovery:** because `dy = 0` and `dz = ETA` are identical across all `8` quartets, `(ca, cb)` does not depend on `q`. A single scalar carry trajectory + one `8`-bit mask test per tail step evaluates all `8` quartets simultaneously (`8` bits used out of `256`).
- **Inner loop & RAM:** unchanged from Stack D (`62.52` expected ops/batch, `M_PEAK = 1,040,384 B < 1 MiB`, `memory_log2_bytes = 19.98868`).

## 2. Exact Integer Cost Ledger (`C_COMP = 430`)
| Term | `8q` Unpacked (`44.47589`) | `8q` + `AUT1` SWAR (`44.15968`) |
| --- | ---: | ---: |
| `RUN_OUTER` | `3,673` | `3,673` |
| `FIXED_TOTAL` | `4,920,498,953,319,246` | `4,920,498,953,319,246` |
| `WB` | `204,874,538,785,811` | `204,874,538,785,811` |
| `W_OUTER` | `10,115,018,919` | `10,115,018,919` |
| `CREDIT` | `5,176,656,114,468,034` | `3,105,993,668,680,820` |
| `S_OUT` | `189,066,022,182,542` | `189,066,022,182,542` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`10,520,656,192,512,856`** | **`8,449,993,746,725,642`** |
| **`time_log2`** | **`44.47589`** | **`44.15968` (exact `44.15967885`)** |

## 3. Explicit Soundness Caveats
1. Stage-2 per-bit compatibility factors `h(b17)`, `h(b18)`, `h(b19)` remain unconfirmed against the unrecoverable `849dbf68` `c[j]` solver.
2. `AUT2` shares bits `0..15` (`16/32`) rather than `0..27`; if `AUT2` branching dominates instead of `AUT1`, `K_T` rises to `45.23194`.
3. Inherits Stack D's dirty-guard `55`-op `Y9_7LANE_CORE` assumption.
