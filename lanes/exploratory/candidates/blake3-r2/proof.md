# BLAKE3-2R Exploratory Candidate — Golden 4-`tau` `b = 5` `TBL8` Occupied-Bit (`46.52707`)

## 1. Overview
Building directly on the verified Golden 4-`tau` Stack D candidate (`46.55456`: `b = 5`, `512 KiB` `TBL8[524,288]`, `Y9_FAST`-gated scalar `TBL8`/`K3`, `55`-op dirty-guard `Y9`, `M_PEAK = 1,040,384 B`), this upgrade eliminates the **`1/32 = 3.125%` empty-sentinel hit loss** with **zero extra RAM** and **unchanged Golden 4-`tau` advice (`advice = 6`, `prep = 36`)**:

1. **Bit-5 Occupied Sentinel (`lo | 0x20`, `0x00` = empty):** Each `TBL8` entry already holds `8` bits (`0..255`), while `b = 5` only needs `5` bits (`rhs_lo ∈ [0, 31]`). Previously `0x00` served as the empty sentinel, forcing `rhs_lo == 0` to be discarded (`31/32` valid, `p_hit = 0.963666`). Setting bit 5 (`stored = lo | 0x20 ∈ [0x20, 0x3F]`, never `0x00`) recovers **all `32/32` values (`100%`)**, raising `p_hit` to `(1 - exp(-5.25)) * 32/32 = 0.994752` (`scale = 31/32 = 0.968750`).
2. **Outer runs cut by `631`:** `RUN_OUTER` drops from `20,204` to **`19573`** (`ceil(20,205 * 31 / 32) - 1`). On insertion, storing `lo | 0x20` replaces the `if lo != 0:` skip branch. On probe, we conservatively charge **`+7/64` (`+0.109375`) ops/batch** for `OR 0x20` on passing lanes (`62.52 → 62.63` ops/batch).
3. **Strict conservative ledger:** `CREDIT` and `S_OUT` are left **completely unscaled** at Stack D values, giving **`time_log2 = 46.52707`** (`exact 46.52706036`, **`-0.02479`** vs. `46.55186`). Under full `32/32` scaling, `time_log2` reaches **`46.51019`**.

*Soundness note:* Retains unchanged Golden 4-`tau` differential and Stack D's dirty-guard `55`-op `Y9_7LANE_CORE` cost model; adds zero unverified Stage-2 `c[j]` or `tau`-orbit assumptions.

## 2. Exact Cost Ledger (`collision-frontier-v5`, `C_COMP = 430`)
| Component | Stack D (`46.55456`) | Occupied-Bit Conservative (`46.52707`) |
|---|---:|---:|
| Inner ops/batch | `62.52` | `62.63` (`+7/64` OR op on hits) |
| `U_OUTER_FIXED` | `1,339,275,708,579` | `1,341,389,637,795` |
| `p_hit` (`lam = 5.25`) | `0.963666` (`31/32`) | `0.994752` (`32/32`) |
| `RUN_OUTER` | `20,204` | `19,573` (`-631`) |
| `FIXED_TOTAL` | `27,060,065,691,838,695` | `26,256,360,770,199,330` |
| `WB` | `1,126,809,963,321,961` | `1,091,597,151,968,149` |
| `W_OUTER` | `55,632,604,059` | `53,894,085,182` |
| `CREDIT` | `15,184,857,935,772,901` | `15,184,857,935,772,901` (unscaled) |
| `S_OUT` | `1,039,863,122,003,982` | `1,039,863,122,003,982` (unscaled) |
| `S_PREP` | `29,549,374,996,480` | `29,549,374,996,480` |
| `S_ONCE` | `1,073,741,824` | `1,073,741,824` |
| **`N_TOTAL`** | **`44,441,202,794,279,902`** | **`43,602,283,322,767,848`** |
| **`K_T`** | **`46.55456`** | **`46.52707` (`exact 46.52706036`)** |
| `Phase 1 RAM` | `1,019,584 B` (`995.69 KiB`) | `1,019,584 B` (`995.69 KiB`) |
| `M_PEAK` | `1,040,384 B` (`19.98869`) | `1,040,384 B` (`19.98869`) |

## 3. Golden 4-`tau` Constants & Verification
Unchanged Golden 4-`tau` advice (`LEN_A = 62`, `LEN_B = 64`, `W4_62 = 0x22`, `W4B_62 = 0x24`, `DELTA5 = -2`, `W13 = 0x83FE8009`, `X3_62`, `X7`, `X11`, `X15`, `ETA = 0x7E297112`, `BETA0 = 0x0A314150`, `BC0 = 0x141500A3`, `QC0 = 0x140100A2`, `EPS0 = 0x2639516E`, `TAUS = (0x1E314132, 0x1A314132, 0x1A314332, 0x1E314332)`, `R_EFF_STAR = 15,393,162,788,864`, `FACTOR = 14,931,367,905,198`).
- `frontline.py --selftest 10001`: `ok: true`, `power_certs: true`, `70,007 / 70,007` exact lane matches, `ledger_ok: true`.
- Occupied-bit `32/32` test (`32,000` lanes, `4,000` explicit `rhs_lo == 0` hits): `occbit_fn: 0`, `occbit_fp: 0`, `occbit_zero_hits: 4000`.
- Organizer `digest-xor-mask` check (10 trials): `mask_ok: 1`, `mismatches: 0`.

## 4. Sensitivity
- Full `32/32` scaling (`CREDIT` and `S_OUT` also scaled by `31/32` at `62.63` ops/batch): **`46.51019`**.
