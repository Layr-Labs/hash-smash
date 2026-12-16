# BLAKE3-R2 Joint `E3`/`E1` Optimization via `EPS0 = 0x263971a2` (`blake3-r2-prefix-v1`)

## 1. Overview and Improvement Summary

Building on `0xplemonade` (`BLAKE3-R2 Gen-6 v3`, `time_log2 = 48.91193`, `memory_log2_bytes = 19.98869`, `M_PEAK = 1,040,384 B < 1 MiB`), we show that changing the Round-2 `a2` target difference `EPS0` from `0x263951ae` to **`0x263971a2`** (while keeping `W15_STAR = 0x00008f3a`, `Y4_STAR = 0x388931b1`, `S = Y4_STAR + W15_STAR = 0x3889c0eb`, `ETA = 0x7e297112`, `dC1 = 0x141f00a3`, `TAU0 = 0x1e314112`, and `TAU1 = 0x1a314112` fixed) simultaneously improves **both** `E3` and `E1` transition probabilities:

| Parameter / Metric | Incumbent (`0xplemonade`) | New Construct | Delta |
| :--- | :--- | :--- | :--- |
| `W15_STAR` (`m[15] >> 16 == 0`) | `0x00008f3a` | `0x00008f3a` | Unchanged (62-vs-64 B valid) |
| `Y4_STAR` (`S = 0x3889c0eb`) | `0x388931b1` | `0x388931b1` | Unchanged |
| `EPS0` | `0x263951ae` | **`0x263971a2`** | `-0x200c` (3 bits) |
| `E3(TAU0)` (4M exact uniform DP) | `2^43.3100` (`703 / 4M` nz) | **`2^44.5064`** (`1392 / 4M` nz) | **`+1.1964` bits** |
| `E3(TAU1)` (4M exact uniform DP) | `2^39.6468` (`282 / 4M` nz) | **`2^41.5822`** (`485 / 4M` nz) | **`+1.9354` bits** |
| **`E3_sum = E3(TAU0) + E3(TAU1)`** | **`2^43.4196`** | **`2^44.6850`** | **`+1.2654` bits** |
| `E1(TAU0)` (1M exact uniform DP) | `2^53.0344` (`1728 / 1M` nz) | **`2^54.9900`** (`1715 / 1M` nz) | **`+1.9556` bits** |
| `E1(TAU1)` (1M exact uniform DP) | `2^54.0123` (`1738 / 1M` nz) | **`2^55.9438`** (`1661 / 1M` nz) | **`+1.9315` bits** |
| `time_log2` (`collision-frontier-v5`) | `48.91193` | **`47.65`** | **`-1.26` bits** |
| `memory_log2_bytes` (`< 1 MiB`) | `19.98869` | **`19.98869`** | Unchanged |

## 2. Target Binding and Round-1 / Round-2 Invariants

1. **Target (`blake3-r2-prefix-v1`):** Unkeyed 2-round BLAKE3-256 (`C = 430` word-RAM units per 2-round compression), colliding two distinct messages of lengths `1024t + 62` and `1024t + 64` bytes for `1 <= t < 2^40` (`flags = 3`, `m[15] = W15_STAR = 0x00008f3a` with `m[15] >> 16 == 0`).
2. **Round-1 Col 2 Cancellation & Round-2 C3:** With `K = (IV[2] + IV[6]) mod 2^32 = 0x5bf2cd1d`, `W4_62 = 0x22`, `W4B_62 = 0x24`, `(K + W4_62) ^ 62 = 0x5bf2cd01 = (K + W4B_62) ^ 64`. On `X3 = 0x25873834, X7 = 0xda78c7a8, X11 = 0x60000040, X15 = 0xffaff608, W13 = 0x83fe8009`, Round-2 C3 produces `Y7 == Y7' = 0x48fcff71`, `Y15 == Y15' = 0xa3fe7fb8`, `Y3_A = 0xf789b8f3`, `Y3_B = 0x0877470c`, `Y11_A = 0x0df48048`, `Y11_B = 0xfa077fa7`.
3. **Invariant `S` and `ETA`:** Holding `Y4_STAR = 0x388931b1` and `W15_STAR = 0x00008f3a` keeps `S = 0x3889c0eb`, `a1_A = Y3_A + S = 0x301379de`, `a1_B = Y3_B + S = 0x410107f7`, and `ETA = rotr32(a1_A ^ a1_B, 16) = 0x7e297112` identical.

## 3. Exact Uniform-DP Methodology and Concrete `g()` Witnesses

For each `tau in {TAU0 = 0x1e314112, TAU1 = 0x1a314112}`:
- **`E3` exact uniform DP:** We sample `(y9, d1_A)` **uniformly** from the exact `2^47` solution set of `c1_A ^ c1_B == rol32(tau ^ rotr32(tau, 1), 12)` using a backward-DP over the 2-carry state `(ca, cb)`, and evaluate `exact_w_joint(c1_A, c1_B, d1_A, d1_B, delta_a2, EPS0, tau)` (an exact 8-state `O(32)` DP counting all `w8` solutions where `a2_A ^ a2_B == EPS0` and `c2_A ^ c2_B == tau`).
- **`E1` exact uniform DP:** We sample `d1` **uniformly** from the `2^21` solution set of `(Y11_A + d1) ^ (Y11_B + d1) == dC1 = 0x141f00a3` and `Y6` uniformly in `2^32`, and evaluate `exact_w_joint(c1_A, c1_B, d1, d1, (b1_B - b1_A) - 2, tau, EPS0)`.

### Concrete `g()` Witnesses

1. **`E3` (`TAU0 = 0x1e314112`):** `y9 = 0x2fc7de61`, `y14 = 0xdb0bf743`, `w8 = 0x8e7d82e2` -> `g(3, 4, 9, 14, W15_STAR, w8)` yields `da2 = 0x263971a2 (EPS0)`, `db2 = rotr32(TAU0, 8)`, `dc2 = TAU0`, `dd2 = rotr32(ETA ^ EPS0, 8)`.
2. **`E3` (`TAU1 = 0x1a314112`):** `y9 = 0x300619b4`, `y14 = 0x5d85f581`, `w8 = 0xae6d78da` -> `g(3, 4, 9, 14, W15_STAR, w8)` yields `da2 = 0x263971a2 (EPS0)`, `db2 = rotr32(TAU1, 8)`, `dc2 = TAU1`, `dd2 = rotr32(ETA ^ EPS0, 8)`.
3. **`E1` (`TAU0 = 0x1e314112`):** `d1 = 0xd1d1aa76`, `Y6 = 0x04516d18`, `a2A = 0xd561a323` -> `da2 = TAU0`, `dc2 = EPS0`.
4. **`E1` (`TAU1 = 0x1a314112`):** `d1 = 0x2e9223a2`, `Y6 = 0x9c0e8e76`, `a2A = 0x31008212` -> `da2 = TAU1`, `dc2 = EPS0`.

## 4. Word-RAM Complexity Accounting (`collision-frontier-v5`)

Because `W15_STAR`, `Y4_STAR`, `S`, `ETA`, `dC1`, `TAU0`, and `TAU1` are unchanged from Gen-6 v3:
- **Phase 0 Preprocessing:** `S_PREP = 430 * 2^36 = 29,549,374,996,480` units (`preprocessing_log2 = 36`), peak RAM `<= 1,040,384 B` (`memory_log2_bytes = 19.98869 < 20`, zero memory penalty).
- **Per-Outer Work (`W_outer`, `U_outer`, `U_OUTER_FIXED`):** `U_OUTER_FIXED = 14,724,192,739`, `E[W_outer] <= 3,556,000,000` (`H4'`), `E[U_outer] <= 1,965,000,000` (`H5_exec`), Phase 1 RAM `= 719,744 B = 702.88 KiB < 1 MiB`.
- **Total Time (`RUN_OUTER` Reduction):** With `E3_sum` increased by `+1.2654` bits (`2^44.6850` vs `2^43.4196`) and `E1` increased by `+1.95` bits, achieving `lambda >= 0.49594` (`success_probability >= 0.39` under `H1'`, `H4'`, `H5_exec` with `exp(-20)` deterministic halt tails) requires `RUN_OUTER = 4,326,064` outer contexts instead of `10,402,032`. Including `S_PREP`, `S_ONCE = 2^30`, `S_OUT = 430 * 36 * 2^40`, and Hoeffding/Bernstein tails, total charged word-RAM units divided by `C = 430` gives `time_log2 = 47.65` target compressions (`-1.26` bits below `48.91193`).
