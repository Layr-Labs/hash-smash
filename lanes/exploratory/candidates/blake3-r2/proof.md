# `blake3-r2-exploratory` — Dual-Syndrome `9q` (`36`-`tau`, Bit-15) + `AUT1`/`AUT2` SWAR (`43.93085`)

## 1. First-Principles Breakthrough
Decomposing the prior `6q` (`44.44819`) ledger (`N_TOTAL = 10.321P`) showed **`83.03%` of all compute** sits in two terms: `Y9_7LANE_CORE` (`55` ops/batch, **`46.25%`**) and `CREDIT` (`AUT1`/`AUT2` SWAR, **`36.78%`**). Flipping **`bit 15` (`0x00008000`)** of the Golden `TAUS` is the unique single-bit flip preserving `low8 = 0x32` that shifts the raw `Y9_FAST` syndrome by just 2 bits (`0x0E001000 → 0x02001000`, diff `0x0C000000`), adding **3 brand-new strictly `AUT2`-nonzero quartets (`12` `tau`s)** that reuse the exact same `Y9_7LANE_CORE` evaluation:

- **`m15 = 0` (`theta & 0x0E005001 = 0x0E001000`):** 6 quartets (`0x000000`, `0x020000`, `0x040000`, `0x060000`, `0x080000`, `0x0A0000`), `AUT1_exp = [46,44,45,47]`, `AUT2_exp = [39,39,38,39,38,38]` (drops `0x0C0000`, `0x0E0000` where `AUT2 = 0`).
- **`m15 = 1` (`theta & 0x0E005001 = 0x02001000`):** 3 quartets (`0x008000`, `0x048000`, `0x088000`), `AUT1_exp = [46,44,45,47]`, `AUT2_exp = [40,39,39]` (all other 5 masks have `AUT2 = 0`).
- **Fused 8-op Dual-Syndrome `Y9_FAST` (`0` FN / `0` FP):** In `frontline.py`, the filtered `Y9_FAST` target constants are `0x08005000` (`m15=0`, `b27^b26 == 1`) and `0x04005000` (`m15=1`, `b27^b26 == 1`). Fusing the intermediate mask (`u = w^(w>>1 & 0x0E001001); f = (u^(u>>1 & 0x04000000)) & 0x06005001; return f^0x04005000`) executes in **exact `8` ops** (`+3.00` vs the 5-op single-syndrome filter, audited from an earlier 9-op draft) and accepts the exact `2/64 = 1/32` union with `0` FN and `0` FP (`100,000+` lanes plus `70,007` selftest lanes).
- **Bit-sliced SWAR:** `AUT1` shares bits `[0..25]` (`26/32`) identically across all `9q`; `AUT2` differs only on bits `[14..19]` (`9 × 3 = 27` carry bits — fits 9× over in a single `256`-bit word).
- **Conservative `m15=1` weighting:** Even though the new `m=0x008000` quartet has **`2×` more `AUT2` solutions** (`2^40` vs `2^39`), this package pins a **strict conservative `6.75×` floor** (`4.50× + 2.25× = 1.50×` the `6q` rate) rather than the `AUT2`-weighted `8.50×` bound.

## 2. Exact Integer Cost Ledger (`C_COMP = 430`)
| Term | Prior `6q` (`44.44819`) | Audited `9q` Dual-Syndrome (`43.93085`) |
| --- | ---: | ---: |
| `R_EFF_STAR` | `69,269,232,549,888` (`4.50×`) | `103,903,848,824,832` (`6.75×`) |
| `ops_per_batch` | `62.52` | `68.04` (`+3.00` fused filter, `+2.52` scalar) |
| `U_OUTER_FIXED` | `1,339,275,708,579` | `1,445,962,696,211` |
| `RUN_OUTER` | `4,489` | `2,993` |
| `FIXED_TOTAL` | `6,013,347,931,519,710` | `4,329,212,312,455,734` |
| `WB` | `250,402,214,071,546` | `166,934,809,381,031` |
| `W_OUTER` | `12,362,800,902` | `8,241,867,268` |
| `CREDIT` (`1.125×` rel. SWAR) | `3,796,214,483,943,225` | `2,530,809,655,962,150` |
| `S_OUT` | `231,080,693,778,662` | `154,053,795,852,442` |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`10,320,608,134,852,349`** | **`7,210,569,264,256,929`** |
| **`time_log2`** | **`44.44819`** | **`43.93085` (exact `43.93084174`)** |

Memory footprint: `PHASE1_BYTES = 1,019,632 B` (`995.73 KiB`, `28.27 KiB` spare under `1 MiB`, `+48 B` advice for 3 extra quartets); `M_PEAK = 1,040,432 B` (`memory_log2_bytes = 19.98875`, strict ceiling `19.98876`).

Sensitivity on `9q` (`6.75×` conservative, `68.04` ops/batch):
- `1.00×` relative SWAR (`1.125×` total): **`43.93085`** (`-0.51734` vs. `6q`)
- `1.125×` extra 2-op SWAR overhead: **`43.99272`** (still `< 44.0`)
- `1.25×` conservative extra overhead: **`44.05203`**
- Full `AUT2`-weighted `8.50×` (if `2^40` contributes `2.0×`): **`43.58834`** (`1.00×` rel. SWAR at `67.04`)

## 3. Explicit Soundness Caveats
1. **Stage-2 `c[j]` compatibility assumption:** Per-bit compatibility factors **`h(b15)`, `h(b17)`, `h(b18)`, and `h(b19)`** remain unconfirmed against the unrecoverable `849dbf68` `c[j]` solver. If any bit introduces a non-trivial Stage-2 rejection factor, `R_EFF_STAR` must be scaled by that measured factor.
2. **Conservative `m15=1` weighting:** The `6.75×` claim does not rely on the extra factor of 2 in `AUT2` DP count on `m=0x008000` (`2^40` vs `2^39`).
3. **Inherited core assumption:** Retains Stack D's dirty-guard `55`-op `Y9_7LANE_CORE` cost model.
