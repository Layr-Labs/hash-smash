# 38-Step Standard-IV SHA-256 Collision Attack via P8 + k=4 Algebraic Release + u14t4 Carry-Bootstrap + Carry-Isolated 8-Lane 256-bit SWAR in <= 1 MiB RAM

**Track:** `sha256-r38-exploratory`  
**Target profile:** `sha256-r38-prefix-v1` (SHA-256 steps `0..37` on every padded block, FIPS 180-4 standard IV once, FIPS 180-4 padding, feed-forward, all 8 digest words; complete-message collisions `M_0 || M_1` vs `M_0 || M_1'`, `M_1 != M_1'`, 128 bytes each, shared padding block)  
**Cost model:** `collision-frontier-v5` (classical probabilistic 256-bit word RAM, `C(38) = 2,728` word operations per target compression, algorithmic success probability `>= 0.39`)  
**Scalar policy:** `hashsmash-scalar-tm-v1` (`score = time_log2 + max(0, memory_log2_bytes - 20)`, 1 MiB = `2^20 B` floor)  
**Claim:** `time_log2 = 75.57799` (exact `75.57798009` target compressions), `memory_log2_bytes = 20.0` (exact online peak `1,045,314 B <= 1,048,576 B`), `preprocessing_log2 = 65.00001`, `success_probability = 0.39`, `nonuniform_advice_log2_bytes = 14`. Scalar score: **`75.57799`** (improving the live `#1` score `78.92996` by **`3.35197` bits** and the repository `main` incumbent `0350ee2` score `95.24808` by **`19.67009` bits**).

---

## 0. Executive Summary and Sensitivity Overview

This package presents a complete, self-contained, 2-block Standard-IV collision attack on 38-step SHA-256 (`sha256-r38-prefix-v1`) operating strictly within **`1,045,314 B < 2^20 B` (`1 MiB`)** of peak RAM. Building transparently on the incumbent Family B characteristic **`P8`** (credited to `08e2e0d3` / `0350ee2` and the `2d1c4fc2` / `fb176310` / `08be5942` lineage), we introduce five original algebraic, memory-layout, formal-verification, and tail-analysis advances:

1. **Transplanting `k = 4` Algebraic `(a2, a3)` Release (`h4(a2, a3) = FIB` invariance) onto 38-step `P8`:** Releasing `(a0, a1, a2, a3)` simultaneously replaces `k = 0`'s single `(a2, a3)` per `W16` claw with `6,224` valid `(a2, a3)` pairs across `12` aligned `base29` coset pairs (`~59` variants per passing `C1C2` claw), using only `4` distinct `a3` values and `5` live `T10` classes.
2. **Joint `2^29`-Coset + `+2`-Partition + `e6_top` Alignment:** Selecting `lo14(FIB) in {0x1807, 0x1809}` and top-3-bit offsets `k in {2, 3, 4, 5}` creates an exact disjoint cover of `Z/8Z` over `HEADS9`'s `{0, 1, 4, 5}` offsets while testing all 4 top-3-bit classes with a single `utab` row load (`8x` claw rate per table load) and a single shared 18-entry `rem_lut` + static `b13` head partition (exhaustively verified `16,384/16,384` in `experiments/k4swar38.py`).
3. **Machine-Checked `u14t4` Carry-Bootstrap `896 KiB` Table + Lossless `utop4` Pre-Screen + Pre-Packed `(bucket, a3, e6t)` 8-Lane SWAR (`<= 1 MiB` RAM):** Packs `28,672 x 11` 22-bit entries (`311,460` retained `u = W1` values) into `917,504 B`, recovers exact 32-bit `u` algebraically via `recover_u14t4` (`0` mismatches; proved bijective over all `2^32` `BitVec 32` inputs in Lean 4), kills `37.50%` of `ytop` hits losslessly via `utop4` pre-screen (proved `0` false negatives in Lean 4 and verified on `89.65M` live entries), and pre-packs all `6,224` `k = 4` entries into `848` contiguous `(bucket, a3, e6t)` 8-lane 256-bit vectors (`55,968 B`, zero gather/scatter!). Total peak RAM including the `64 x 32 B = 2,048 B` architectural register file, all SWAR masks/LUTs, code, two traces, stack, and batch buffers is **`1,045,314 B <= 1,048,576 B` (`mem_log2 = 20.0`)**.
4. **Zero Bit-Slicing, 100% Literally Executed `WordRAM256` Accounting, Double 99% LCB, Zero Early-Abort:** Rather than claiming un-emitted 256-lane bit-sliced programs (`H5`) or raw sample means, our primary claimed bound **`75.57799`** charges **every single 256-bit word-RAM primitive actually executed** by our `WordRAM256` interpreter in `experiments/k4swar38.py` (carry-isolated 8-lane SWAR add/sub proved exact over all `2^512` inputs in Lean 4; 11-slot parallel 22-bit SWAR row probe; explicit 4-level power-of-2 binary-search survivor extraction without `ctz` or `mul`; explicit 8-lane batch packing; contiguous 8-lane `k4` vector evaluation; full **`Step 3b = 3,105`** ops with zero early-abort assumption), charges **both** `q3r` (`2^-70.930515`) and `g_per_cv` (`91,833`) at their **one-sided 99% Student-t lower confidence bounds**, uses strictly independent `128`-CV epochs with unconditional Chebyshev work cap (`eps = 1/32`, `P_cap = 7.26e-5 < 1e-4`), and includes a conservative `2^65`-compression prior-art preprocessing allowance for `P8`.
5. **`HEADS9` Dead-Head Pruning + Pairwise-Disjoint 3-Carrier Hull (`C0 + C1 + C4`) + Direct Live Standard-IV Transfer:** Exhaustive SMC over `S160` identifies `47/160` dead targets (`0` hits) and isolates the `9` completely alive heads (`HEADS9_E16`, `72/72` alive). High-precision 32-replicate full-72-target SMC (`37,748,736` trials/carrier, `3,293` verified 38-step collisions) gives `C0 + C1 + C4` mean `2^-70.814613`, **`LCB99 = 2^-70.930515`**, `LCB999 = 2^-70.976612`. Direct transfer SMC on `32` real live Standard-IV 2-block `k = 4` good pairs (all `32/32` replayed inside `experiments/k4swar38.py`) gives Mode A (strict fixed `W[7..16]`) `2^-70.9780` (95% CI `[2^-71.4549, 2^-70.6202]`, `65` collisions) and Mode B (`W[9..16] + F7xF8`) `2^-71.0016` (95% CI `[2^-71.3943, 2^-70.6933]`, `32/32` alive, `174` collisions).

### Certified Scoreboard and Sensitivity Matrix (`collision-frontier-v5`, `C = 2,728`, `P >= 0.39`)

| Configuration / Sensitivity Variant | `g_per_cv` | `q3r` (`log2`) | `Step 3b` | `time_log2` | `mem_log2` | Scalar Score | Margin vs `78.92996` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Live `#1` (`34a82c5b`, `P8` `k=0`)** | — | — | — | `78.92857` | `20.00139` | `78.92996` | `0.00000` (ref) |
| **Repo `main` incumbent (`0350ee2`, `P8` `A0`-var)** | `52,608` | `-97.0000` | `3,105` | `87.14808` | `28.10000` | `95.24808` | `-16.31812` |
| **CLAIMED PRIMARY: Literal `WordRAM256` SWAR-8 (`K_c=12, H=9`, double-LCB99, 128-CV epochs, `P8=2^65`)** | **`91,833` (LCB99)** | **`-70.930515` (LCB99)** | **`3,105` (full)** | **`75.57799`** | **`20.00000`** | **`75.57799`** | **`+3.35197` bits** |
| Primary + `q3r` at `LCB999` (`-70.976612`) | `91,833` | `-70.976612` | `3,105` | `75.62407` | `20.00000` | `75.62407` | `+3.30589` bits |
| Primary + `C0` single carrier only (`LCB99 = -70.970301`) | `91,833` | `-70.970301` | `3,105` | `75.61776` | `20.00000` | `75.61776` | `+3.31220` bits |
| Primary + `H3` pair term raised `2^-5.1 -> 2^-3.0` | `91,833` | `-70.930515` | `3,105` | `75.64990` | `20.00000` | `75.64990` | `+3.28006` bits |
| Primary + `P8` allowance raised `2^65 -> 2^70` comp | `91,833` | `-70.930515` | `3,105` | `75.60755` | `20.00000` | `75.60755` | `+3.32241` bits |
| Primary + strict **`cap1` per `(a0, a1)` claw** (`<= 1` good/claw) | `71,780` (LCB99) | `-70.930515` | `3,105` | `75.93250` | `20.00000` | `75.93250` | `+2.99746` bits |
| Primary at empirical point means (`g=97,823`, `q3=-70.81461`) | `97,823` | `-70.814613` | `3,105` | `75.37100` | `20.00000` | `75.37100` | `+3.55896` bits |
| **Pure Conservative 32-bit Scalar (ZERO SWAR, ZERO bit-slicing, ALL masks & loops, `Step 3b = 3,105`)** | `97,823` (`91,833`) | `-70.930515` | `3,105` | `76.94766` (`77.03882`) | `20.00000` | `76.94766` (`77.03882`) | **`+1.98230` (`+1.89114`) bits** |
| Pure Conservative 32-bit Scalar + strict `cap1` per claw | `76,462` | `-70.930515` | `3,105` | `77.30290` | `20.00000` | `77.30290` | `+1.62706` bits |

Even under the strictest pure-scalar 32-bit execution (zero SWAR, zero bit-slicing, full `Step 3b = 3,105`, double-LCB99), the attack beats `78.92996` by **`1.89` full bits**; under our literally-executed carry-isolated 8-lane SWAR engine (`WordRAM256`), it beats `78.92996` by **`3.35` full bits**.

---

## 1. Exact Target, Message Domain, and Cost Model

### 1.1 Target Profile (`sha256-r38-prefix-v1`)
The target is reduced-round SHA-256 executing steps `0` through `37` inclusive on **every** 64-byte padded block, initialized once with the standard FIPS 180-4 IV:
```text
FIPS_IV = (6a09e667, bb67ae85, 3c6ef372, a54ff53a, 510e527f, 9b05688c, 1f83d9ab, 5be0cd19)
```
with standard FIPS 180-4 message expansion `W_i = s1(W_{i-2}) + W_{i-7} + s0(W_{i-15}) + W_{i-16} (mod 2^32)` for `16 <= i <= 37`, standard constants `K_0..K_37`, standard Davies-Meyer feed-forward `(H_0+a, ..., H_7+h) mod 2^32` after every block, big-endian word serialization, and FIPS 180-4 padding (`0x80`, zero bytes to `56 mod 64`, 64-bit big-endian bit length).

Our attack outputs two 128-byte (2-block) messages `m_0 = M_0 || M_1` and `m_1 = M_0 || M_1'` with:
- Identical first block `M_0` (`64` bytes), producing intermediate chaining value `CV_1 = F_38(FIPS_IV, M_0)`.
- Distinct second blocks `M_1 != M_1'` (`64` bytes each; guaranteed distinct because `M_1'[7] - M_1[7] = 0x20000000 != 0 mod 2^32`), colliding on the 38-step compression output: `F_38(CV_1, M_1) = F_38(CV_1, M_1')`.
- Identical third (padding) block `P = 0x80 || 0x00^55 || 0x0000000000000400` (`1,024` bits) processed from the equal chaining value `CV_2 = F_38(CV_1, M_1) = F_38(CV_1, M_1')`, yielding byte-for-byte equal full 256-bit complete-message digests `sha256_r38(m_0) == sha256_r38(m_1)`.

Every candidate collision is certified before halting by direct full 38-step compression comparison (Lemma 6.1): the algorithm never outputs a non-collision.

### 1.2 Cost Model (`collision-frontier-v5`) and Scalar Policy (`hashsmash-scalar-tm-v1`)
- **Machine:** Classical probabilistic 256-bit word RAM. Primitive operations costing `1/C` units each (`C = 2,728` for `sha256-r38`) are strictly limited to: 256-bit load/store, addition/subtraction mod `2^256`, bitwise AND/OR/XOR/NOT, shift/rotation, comparison, conditional branch, and drawing an independent uniform random 256-bit word. **Neither multiplication (`mul`) nor count-trailing-zeros (`ctz`) is assumed or used.**
- **Compressions:** Each full 38-step compression `F_38` costs `1` unit (`= 2,728` word ops). Partial computations are charged at their exact executed primitive word-RAM op counts.
- **Total work:** Summed across all processors, including preprocessing, advice search allowance, epoch table builds, first-block compressions, randomness, all failed trials, work-cap slack and overshoot, and final collision verification, at algorithmic success probability `>= 0.39` under fresh independent algorithmic coins.
- **Memory:** Peak bytes across code, architectural register file (`64 x 32 B = 2,048 B`), constants, nonuniform advice, tables, traces, stack, batch buffers, and retained randomness. Ranked by `hashsmash-scalar-tm-v1`: `score = time_log2 + max(0, memory_log2_bytes - 20)`.
- **Reference metadata note:** `baseline_improved = "sha256-r38-nominal-v2"` is the schema-required organizer nominal reference identifier (`128` nominal security bits, not a qualified baseline); comparison against the live leaderboard (`78.92996`) and repository incumbent (`0350ee2`, `95.24808`) is separate from schema metadata.

---

## 2. Attribution, Prior-Art Lineage, and Original Contributions

### 2.1 Credited Prior Art and Yukon Lineage
- **Li, Zhang, Li, Liu, Qian, Zhu (ePrint 2026/1120 and 2026/1080):** The 38-step two-block SHA-256 collision framework, memory-efficient Steps 1-3 structure, and Family B local-collision message-difference support `{7..11, 15, 16, 23, 25}`.
- **Yukon `2d1c4fc2-7bdd-4b92-af0c-f0c041883b07` (`itseasypop`):** Two-block `A0`-variant framework on `sha256-r38-exploratory`, Bonferroni pair term analysis, and Chebyshev work-cap formulation.
- **Yukon `fb176310-a5ab-4671-b610-23d90f5a3814` (`Jbenisek`):** Direct 38-step output comparison in the accepted event, four row-19 condition patterns, memory-free `F7` checking, and explicit counted register accounting.
- **Yukon `08e2e0d3-8b39-4e42-a06f-e975e844429b` (promoted `main` commit `0350ee2`, `dariolina`; prior filing `1a695f0b-4221-4159-b01f-a145022b5334`):** Discovery of the Family B characteristic **`P8`** (`SW_p08_k1`, reference SFS collision `(P8_CV, P8_MX, P8_MY)`) and its 160-element row-16 target set `S160`. We reuse `P8` directly as fixed prior-art advice and explicitly charge a `2^65`-compression preprocessing allowance for it.
- **Yukon `08be5942-97a9-4a29-8918-7274006ad803` (`johnservil`):** Identification of modulo/correlation bias in earlier `F7` replica samplers; our replica uses pure exact rejection sampling on `F7` and exact uniform rejection indexing on exhaustive `F8` patterns.
- **Yukon `34a82c5b-9f0e-48ee-ae0a-4abf7a3e1d99` (`Jbenisek`, current live `#1 = 78.92996`):** Precedent for explicitly including the architectural register file in peak memory and structuring bounded-memory accounting near `2^20 B`.

### 2.2 Our Original Contributions (New Against Both `0350ee2` and Live `#1` `34a82c5b`)
1. **`k = 4` Algebraic `(a2, a3)` Release on 38-step `P8` (`FIB` invariance):** Exhaustive `2^32` enumeration over `a3` (`20` exact valid values) and `W10` across the top `16` `T10` classes (`39,936` valid `(a2, a3)` pairs), extracting `6,224` entries in `12` aligned coset pairs (`~59` variants per `C1C2` claw vs `1` for `k = 0`).
2. **Joint `2^29`-Coset + `+2`-Partition + Static `b13` + `18`-Entry `rem_lut` Alignment:** Exact disjoint `Z/8Z` partition of `HEADS9` offsets and simultaneous matching of 4 top-3-bit classes per table probe (`8x` claw rate per table load, zero wasted `b13` probes).
3. **Algebraic Carry-Bootstrap `u14t4` `896 KiB` Table + Lossless `utop4` Pre-Screen + Zero-Gather Pre-Packed `(bucket, a3, e6t)` 8-Lane SWAR Engine:** Fits all online structures plus a `64 x 32 B` register file strictly within `1,045,314 B < 2^20 B`, with 100% literally executed `WordRAM256` op accounting and zero bit-slicing.
4. **Six Machine-Checked Lean 4 (`bv_decide`) Formal Proofs:** Proving exact bijectivity of `recover_u14t4` over all `2^32` inputs, `lo14` dependence, `2^29`-coset invariance, zero false negatives of both `utop4` pre-screen masks over all `2^96` triples, and exactness of 6-op carry-isolated 8-lane SWAR addition over all `2^512` pairs.
5. **`S160` Dead-Head Pruning (`HEADS9_E16`, 72/72 alive) + Pairwise-Disjoint 3-Carrier Hull (`C0 + C1 + C4`) + Direct Live Standard-IV `H2` Transfer Verification:** Eliminates `47/160` dead `S160` targets, gains `+0.03557` bits from disjoint carriers `C1` and `C4`, and directly validates `q3r` transfer on `32` real live Standard-IV 2-block `k = 4` good pairs.

---

## 3. Characteristic `P8`, `k = 4` Algebraic Release, and `W16` Claw Alignment

### 3.1 Characteristic `P8` and Reference SFS Pair
We fix `P8`'s dense-core state words `A[4..15]`, `E[8..15]`, and message words `W[12..15]` in both lanes (`x` and `y`) from the reference 38-step semi-free-start collision `(P8_CV, P8_MX, P8_MY)` (listed verbatim in Appendix A, verified live in `k4swar-online-r38`). Its signed differential trail (`u`: `x=1, y=0`; `n`: `x=0, y=1`; MSB first; rows `-4..6` and `26..37` all `=`):

```text
  row  A_i                               E_i                               W_i
    7  =nu=============================  uuu=============================  ==n=============================
    8  =========n=====n====n======n====  ==n=u====n==nu=====nu===u==n====  =====u===u==========n===========
    9  ================================  ======nn===n================n=nn  ==u=============================
   10  ===============n===========u====  =u=============n===========u====  =====u=n=======n===u==u=n=u=n=n=
   11  ====n===============n========u==  ==n==n==u=====un================  ============u=======nn==========
   12  ==u====u==u==========uu=======u=  =nu=u==n==n=====u=n=nn=========u  ================================
   13  ==n=============================  =========n============n=nuu==uu=  ================================
   14  ====n=========n=========n==n====  ====u=========n=================  ================================
   15  ======n=u======un===============  ====================n===u=======  =====u===n==========n===========
   16  ================================  =u=======n====u====u==u=========  ==u=============================
   17  ==u=============================  ================================  ================================
   18  ================================  =============n=============n====  ================================
   19  ================================  =======nn=======u===============  ================================
   20  ================================  ================================  ================================
   21  ================================  ==u=============================  ================================
   22  ================================  ================================  ================================
   23  ================================  ================================  =======uu=======n===============
   24  ================================  ================================  ================================
   25  ================================  ================================  ==n=============================
```

The message-word differences `dW_i = W_i^y - W_i^x mod 2^32` for `i = 0..15` are zero except:
- `dW_7 = 0x20000000`, `dW_8 = 0xfbc00800`, `dW_9 = 0xe0000000`, `dW_10 = 0xfa00eee6`, `dW_11 = 0xfff80c00`, `dW_15 = 0xfc000800`.
Exact exhaustive enumeration over their active bit masks gives:
- `F_7 = {w : s0(w + 0x20000000) - s0(w) = 0x03bff800}`: `|F_7| = 287,309,824` (`p_7 = 2^-3.901968`),
- `F_8 = {w : s0(w + 0xfbc00800) - s0(w) = 0xfe808000}`: `|F_8| = 68,157,440` (`p_8 = 2^-5.977632`),
- `F_9 = {w : s0(w + 0xe0000000) - s0(w) = 0x043ff800}`: `|F_9| = 287,309,824` (`p_9 = 2^-3.901968`).

### 3.2 `k = 4` Algebraic `(a2, a3)` Release and `FIB` Invariance
Unlike `k = 0` (`A0`-variants, which freeze `A_1, A_2, A_3`), we release all four early state words **`(a_0, a_1, a_2, a_3)`** while keeping `A[4..15]`, `E[8..15]`, and `W[12..15]` fixed to `P8`:

1. **`a_3` release (`F_11` and `dCh_10`):** Setting `A_3 = a_3` fixes `E_7 = a_3 + (A_7 - S0(A_6) - maj(A_6, A_5, A_4))` and `W_11 = E_11 - A_7 - E_7 - S1(E_10) - ch(E_10, E_9, E_8) - K_11`, preserving `dE_7 = dE_7(P8)` and `dW_11`. Requiring `s0(W_11 + dW_11) - s0(W_11) = T_11(P8)` and `dCh_10` consistency over an exhaustive `2^32` scan (`enum_p8_k4.c`, `0.89s`, `< 64 KiB` RAM) yields exactly **`20`** valid `a_3` values, all with `E_7 >> 29 = 7`.
2. **`a_2` release (`T_10` and `FIB`):** For each valid `a_3`, setting `A_2 = a_2` fixes `E_6 = a_2 + c_6(a_3)` where `c_6(a_3) = A_6 - S0(A_5) - maj(A_5, A_4, a_3)`, and `W_10 = E_10 - A_6 - E_6 - S1(E_9) - ch(E_9, E_8, E_7) - K_10`. Round 9 then gives:
   ```text
   E_5 = a_1 + (A_5 - S0(A_4)) - maj(A_4, a_3, a_2)
   W_9 = C_W9_base0 + FIB(a_2, a_3) - a_1
   ```
   where `C_W9_base0 = E_9 - A_5 - (A_5 - S0(A_4)) - S1(E_8) - K_9 = 0x4591a3a1` and
   ```text
   FIB(a_2, a_3) = maj(A_4, a_3, a_2) - ch(E_8, E_7(a_3), E_6(a_2, a_3))  (mod 2^32).
   ```
   **Key Algebraic Invariance:** Both `W_9` and `W_16` depend on `(a_2, a_3)` **exclusively** through the single 32-bit scalar `FIB(a_2, a_3)`.
3. **Streaming `2^32` `W_10` Enumeration:** Scanning all `2^32` `W_10` values across the top 16 `T_10` classes and 20 valid `a_3` values (`opt_p8_k4_fib.c`, `3.4s`, streaming `< 64 KiB` RAM) finds **`39,936`** valid `(a_3, a_2)` pairs across `2,120` distinct `FIB` values. Filtering to `lo14(FIB) in {0x1807, 0x1809}` and top-3-bit class `k = FIB >> 29 in {2, 3, 4, 5}` yields `6,912` entries across `22` `base29` coset pairs using only the top 5 `T_10` classes `{0xf0005f30, 0x10005f30, 0xefff9f30, 0x0fff9f30, 0x90005f30}`. Selecting the **`K_c = 12`** richest `base29` coset pairs (listed in Appendix A) yields **`6,224`** entries using only **`4`** distinct `a_3` values `{0x0a693dbc, 0x0a693fbc, 0x0a893ddc, 0x0a893fdc}`, with `T_10` counts `(2272, 2176, 864, 768, 144)`.
4. **Exact Pre-Packed `(bucket, a3, e6t)` 8-Lane Layout:** Partitioning each `(ci, p2, ki, ec)` bucket (`184` nonempty buckets) by `(a_3, e6_top)` produces exactly **`456`** homogeneous sub-buckets (remarkably, within every `(bucket, a_3)` pair `e6_top in {0, 2, 4, 6}` is already constant!). Padding each sub-bucket to a multiple of 8 lanes gives exactly **`848` 8-lane 256-bit vectors** (`6,784` total lane slots, `55,968 B` total at `32 B` `a2_v` + `32 B` `maj_v` + `2 B` metadata per vector).

### 3.3 `W16` Claw Equation, Step-2 Bijection, and `rem_lut` + Static `b13` Partition
**Lemma 3.1 (Step-2 Bijection):** For any fixed `(a_0, a_1, a_2, a_3)` and `P8`'s fixed `A[4..15], E[8..15], W[12..15]`, the Step-2 equations (`E_r = A_r + A_{r-4} - S0(A_{r-1}) - maj(A_{r-1}, A_{r-2}, A_{r-3})` for `r = 0..3`, `W_r = E_r - A_{r-4} - E_{r-4} - S1(E_{r-1}) - ch(E_{r-1}, E_{r-2}, E_{r-3}) - K_r` for `r = 0..7`) define an exact 256-bit bijection `CV_1 = (A_{-1..-4}, E_{-1..-4}) <-> (W_0, ..., W_7)`. Moreover:
- `W_0 = a_0 + c_{0,w0}(CV_1)` is affine in `E_{-4}` (which appears nowhere in `W_1..W_7`),
- `W_1 = u = a_1 + c_1(CV_1, a_0)` is affine in `E_{-3}` (which appears nowhere in `W_2..W_7`),
- `W_7 = c_7(a_0, a_1, a_2, a_3) - A_{-1}` is affine in `A_{-1}`,
- Conditioned on `(W_7 in F_7, W_1 = u, W_16 = w_{16,t})`, `(W_2, W_3, W_4, W_5, W_6)` remain exactly i.i.d. uniform on `(Z/2^32)^5`, hence `(W_17, W_18, W_19, W_20, W_21)` are exactly i.i.d. uniform on `(Z/2^32)^5`, and `(W_0..W_6) <-> (W_16..W_22)` is an exact 224-bit bijection.

Writing `Y(u) = (s0(u) - u) mod 2^32` and `X(CV_1, a_0) = s1(W_14) + C_W9_base0 + c_{0,w0}(CV_1) + a_0 + c_1(CV_1, a_0)` (independent of `a_1, a_2, a_3`), the `W_16` claw equation `W_16 = w_{16,t}` becomes:
```text
Y(u) = w_{16,t} - FIB(a_2, a_3) - X(CV_1, a_0)  (mod 2^32).
```
Because every head `h in HEADS9_E16` satisfies `(h - rx16) & 0x1fff == 0x1010`, every offset `o in OFFS8 = {0, 1, 4, 5, 0x400, 0x401, 0x404, 0x405}` minus `2*p_2` (`p_2 in {0, 1}`) forms a disjoint cover of `{-2, -1, 0, 1, 2, 3, 4, 5} + {0, 0x400}`, and every coset satisfies `base29 & 0x3fff == 0x1807`:
1. All `12` cosets x `9` heads x `8` offsets x `2` `p_2` values share **one** low-13 filter: `rem = (0x1010 - 0x1807 - X - r_e) & 0x1fff` must satisfy `(rem + 5) & 0x1fff < 9` or `(rem + 5 + 0x400) & 0x1fff < 9` (exact pass rate `18/8192 = 2^-8.830075`).
2. The 18-entry `rem_lut` directly yields the exact `1` or `2` `(oi, p_2)` pairs with `res in {0, 1}` mod `2^13`.
3. Bit 13 of `probe_b0 = (0x1010 + OFFS8[oi] - (0x1807 + 2*p_2) - X - r_e) & 0x3fff` uniquely selects the static `b13` head partition (`4` heads with `b13 = 0`, `5` heads with `b13 = 1`), guaranteeing `0` wasted `res >= 2` probes (`16,384/16,384` exhaustive equivalence verified in `k4swar-online-r38`).
4. Shifting `FIB` by `k * 2^29` leaves `Ys = (Y_t - r_e) & 0x1fffffff` invariant, so **one** `utab[Ys >> 14]` load tests all four `k in {2, 3, 4, 5}` simultaneously.

---

## 4. `u14t4` Carry-Bootstrap Table, Lossless `utop4` Pre-Screen, and Lean 4 Formal Proofs

### 4.1 `896 KiB` Direct-Mapped `u14t4` Table and Epoch Symmetry
At the start of each independent epoch `e`, we draw fresh uniform `r_e in Z/2^29` and `ustart_e in Z/2^32`, clear `utab[0..28671]` (`28,672 x 32 B = 917,504 B`), and sweep all `u = ustart_e + i (mod 2^32)` for `i = 0..2^32-1` in 8-lane SWAR (`38` ops / 8 `u` = `4.75` ops/`u`). Whenever `Ys = (s0(u) - u - r_e) & 0x1fffffff` satisfies `res = Ys & 0x3fff < 2` and `row = Ys >> 14 < 28,672` (`~458,651` covered `u` values, mean `16.0` per row), if `row` currently has `cnt < 11` entries we pack the 22-bit record:
```text
entry22 = (u & 0x3fff) | ((u >> 28) << 14) | ((Y >> 29) << 18) | (res << 21)
```
into bits `[22*cnt .. 22*cnt + 21]` of `utab[row]` and store `cnt + 1` in bits `[242..245]` (`11 x 22 + 4 = 246 <= 256` bits). Over the full `2^32` build (`epoch_r = 0x15a3b039`, `ustart = 0x9e3779b9`), `covered = 458,651`, **`retained = 311,460`** (`98.75%` table fill), `dropped = 147,191`, and **`mismatches = 0`**. Because `(r_e, ustart_e)` is drawn uniformly per epoch, every `u in Z/2^32` is equally likely to be retained in `utab` across epochs, preserving exact marginal uniformity of `W_1 = u`.

### 4.2 Algebraic Recovery `recover_u14t4` and Lossless `utop4` Pre-Screen
Given `Y_lo14 = (r_e + res) & 0x3fff`, `u14 = u & 0x3fff`, and `utop4 = u >> 28`, the identity `s0(u) = (Y(u) + u) mod 2^32` determines `Z = s0(u) & 0x3fff = (Y_lo14 + u14) & 0x3fff`. Because `s0(u) = ROR(u,7) ^ ROR(u,18) ^ (u >> 3)` is upper-triangular across four consecutive bit slices once `u[0..13]` and `u[28..31]` are known, all 14 missing middle bits `u[14..27]` recover algebraically with zero table lookups:
```text
Z      = (Y_lo14 + u14) & 0x3fff
u18_24 = (Z ^ (u14 >> 7) ^ (u14 >> 3)) & 0x7f
u17    = ((Z >> 10) ^ utop4 ^ (u14 >> 13)) & 1
u14_16 = ((Z >> 11) ^ u18_24 ^ (utop4 >> 1)) & 7
u25_27 = ((Z >> 7) ^ u14_16 ^ (u14 >> 10)) & 7
u      = (utop4 << 28) | u14 | (u14_16 << 14) | (u17 << 17) | (u18_24 << 18) | (u25_27 << 25)
```
Before invoking `recover_u14t4` or `F_9`, valid `C1C2` pairs require `a1c5_top = ((u - c_1 + c5_base) >> 29)` to lie in `{1, 2, 5, 6}` (even `ki = k - 2`) or `{0, 1, 4, 5}` (odd `ki`). Since bit-28 carry from `(u & 0x0fffffff) + ((c5_base - c_1) & 0x0fffffff)` is in `{0, 1}`, `t4 = (utop4 + ((c5_base - c_1) >> 28)) & 0xf` must satisfy `(0x3e3e >> t4) & 1 == 1` (even `ki`) or `(0x8f8f >> t4) & 1 == 1` (odd `ki`). Both masks are periodic mod 8 (`0x3e`, `0x8f`), which simplifies identically for **all** `ki` to the single 3-bit test:
```text
q3 = ((utop4 & 7) + (((c5_base - c_1) >> 28) & 7) + 7 + 2 * (k & 1)) & 7  <  5,
```
killing exactly `6/16 = 37.50%` of `ytop` hits inside the 11-slot parallel row probe with **0 false negatives** (`89.65M` live entries audited in `bench_p8_k4_u14t4_v2.c`: `utop4_fn = 0`).

### 4.3 Machine-Checked Lean 4 Formal Verification (`v4.35.0`, `bv_decide`)
All six core bitvector identities (including exact 6-op carry-isolated 8-lane 256-bit SWAR addition over all `2^512` input pairs) were formally proved with zero `sorry`s in `verify_u14t4_k4.lean` (SHA-256 `c9f853f954f53f0b0d60db1edc98ad60c0e266addd57bf9de262a7a2528616c8`, verified in `9.3s`; full source reproduced in Appendix A):

| Lean 4 Theorem (`bv_decide`) | Quantified Domain | Verified Identity |
| --- | --- | --- |
| `recover_u14t4_exact` | `forall u : BitVec 32` (`2^32`) | `recover_u14t4 (s0 u - u) (u & 0x3fff) (u >>> 28) = u` |
| `recover_u14t4_only_lo14` | `forall u k : BitVec 32` (`2^64`) | Recovery depends strictly on `(s0 u - u) & 0x3fff` |
| `fib_top3_low29_invariant` | `forall Y fib0 k : BitVec 32` (`2^96`) | `((Y - (fib0 + (k <<< 29))) & 0x1fffffff) = ((Y - fib0) & 0x1fffffff)` |
| `utop4_prescreen_even_sound` | `forall u c1 c5 : BitVec 32` (`2^96`) | `top in {1,2,5,6} -> ((0x3e3e >>> t4) & 1) = 1` |
| `utop4_prescreen_odd_sound` | `forall u c1 c5 : BitVec 32` (`2^96`) | `top in {0,1,4,5} -> ((0x8f8f >>> t4) & 1) = 1` |
| `swar8_add32_exact` | `forall x y : BitVec 256` (`2^512`) | `((x & M_LO) + (y & M_LO)) ^ ((x ^ y) & M_HI)` equals exact 32-bit add in all 8 lanes |

Similarly, our 7-op carry-isolated 8-lane subtraction `swar8_sub32(x, y) = ((x | M_HI) - (y & M_LO)) ^ ((~(x ^ y)) & M_HI)` never borrows across 32-bit lane boundaries because bit 31 is forced to `1` in every lane of `x | M_HI` (`0x80000000 + x_lo - y_lo >= 1`), and bit 31 of the difference equals `(1 ^ borrow_31) ^ (x_31 ^ y_31 ^ 1) = x_31 ^ y_31 ^ borrow_31` (checked bit-for-bit across all 8 lanes in `k4swar-online-r38`, `0` mismatches).

---

## 5. Tail Probability (`H2`), `HEADS9` Pruning, 3-Carrier Disjoint Hull, and Live Transfer

### 5.1 Exhaustive `S160` Census and `HEADS9` Dead-Head Pruning
Exhaustive sequential Monte Carlo (`scan_s160_all.c`) across all `160` targets in `P8`'s row-16 set `S160` reveals that **`47/160` targets are dead** (`0` hits on `C0`), giving `mean_all160 = 2^-71.6042` (`-71.6042 - 24.6781 = -96.2823`, closely matching `0350ee2`'s `-96.1821` over all `160` targets) and `mean_alive113 = 2^-71.1025`. Exactly **9 of the 20 heads** (`HEADS9_E16`, `9 x 8 = 72` targets; listed in Appendix A) are **`8/8` (`100%`) alive**. Restricting Block-2 probes to `HEADS9` simultaneously eliminates `55%` of wasted probe work and boosts conditional tail probability `q3r` by `+0.70` bits.

### 5.2 Pairwise-Disjoint 3-Carrier Hull (`C0 + C1 + C4`)
All three carriers share `P8` rows `16..18` (`CA17 = ==u=============================`, `CE17 = =0=======0====0====01=0=0=======`, `CE18 = =0=======1===n1====1==1====n====`, plus the 17 two-bit relations of rows 17-18), `W[17..22]` zero difference, and direct 8-word output equality after step `37`. They differ on mutually exclusive signed-difference bit patterns at `E_19` and `E_21`:

| Carrier | `E_19` pattern | `E_20` pattern | `E_21` pattern | Disjointness Witness |
| --- | --- | --- | --- | --- |
| `C0` | `=======nn=======u===============` | `=======00====1==0==========1====` | `==u=============================` | `E_21[30]` is `=` (`xor=0`); `E_19[16]` is `=` (`xor=0`) |
| `C1` | `=======nn=======u===============` | `=======00====1==0==========1====` | `=un=============================` | vs `C0`: `E_21[30]` is `u` (`xor=1`); vs `C4`: `E_19[16]` is `=` |
| `C4` | `=======nn======un===============` | `================================` | `==u=============================` | vs `C0, C1`: `E_19[16]` is `u` (`xor=1`) & `E_19[15]` is `n` |

Because `C0`, `C1`, and `C4` impose contradictory XOR differences on `(E_19, E_21)` (verified programmatically by `carriers_disjoint_ok()` in `k4swar-q3-r38`), their collision events are **strictly pairwise disjoint**, so `Pr[collision via C0 U C1 U C4] = Pr[C0] + Pr[C1] + Pr[C4]`. (An additional 5 carriers were also audited in our 8-carrier panel; `C2, C3` contribute `< 0.0005` bits and are omitted for simplicity.)

### 5.3 High-Precision 32-Replicate Full-72-Target `HEADS9` SMC
Running `smc38_p8_heads9_exact.c` across **32 independent paired replicates x all 72 `HEADS9` targets x `16,384` final tail trials** (`37,748,736` tail trials per carrier, weighted by `K_c`'s 5-`T10` distribution, `N_PART = 300`, exact unbiased `F_7` and `F_8` sampling) produced **`3,293` verified 38-step collisions** (`0` unverified):

| Carrier Set (`HEADS9`, 72/72 targets, 32 reps, `df=31`) | Verified Collisions | `log2(mean)` | One-sided 99% Student-t LCB (`t=2.452824`) | One-sided 99.9% Student-t LCB (`t=3.37490`) |
| --- | ---: | ---: | ---: | ---: |
| `C0` alone | `1,456` | `-70.850183` | `-70.970301` | `-71.018175` |
| `C0 + C1 + C4` disjoint union | **`3,293`** (`1456+394+1443`) | **`-70.814613`** | **`-70.930515`** | **`-70.976612`** |

We charge **`q3r_model = 2^-70.930515`** (the one-sided 99% Student-t lower confidence bound of the 32-replicate `C0 + C1 + C4` union; note that charging `C0` alone or `LCB999` moves the final score by at most `+0.046` bits).

### 5.4 Direct Live Standard-IV `H2` Transfer Verification (32 Real Live `k = 4` Good Pairs)
To verify directly that `q3r` transfers from `P8`'s reference `PCV` onto real Standard-IV Block-1 chaining values `CV_1 = F_38(FIPS_IV, B_0)` and `k = 4` released `(a_2, a_3)` pairs, we captured `32` real live good pairs from `bench_p8_k4_u14t4_v2.c` (all `32/32` embedded and independently replayed in full 38-step SHA-256 inside `k4swar-online-r38`) and ran `verify_live_transfer_smc.c` (`4` independent replicates per pair, `C0 + C1 + C4`):
- **Mode A (Strict fixed live `W[7..16]`, zero `W_7`/`W_8` resampling, up to `16,384` distinct fresh row-21/22 continuations/rep):** `27/32` alive, `65` verified 38-step collisions, **`mean = 2^-70.97800`**, 95% CI **`[2^-71.4549, 2^-70.6202]`**.
- **Mode B (Live `W[9..16]` + exact `F_7 x F_8` tail sampling):** **`32/32` (`100%`) alive**, `174` verified 38-step collisions, **`mean = 2^-71.00160`**, 95% CI **`[2^-71.3943, 2^-70.6933]`**.
Both the reference 32-rep mean (`2^-70.81461`) and our charged `LCB99` (`2^-70.930515`) lie squarely inside both 95% confidence intervals, confirming no transfer loss from Standard-IV `CV_1`s or `k = 4` release.

---

## 6. Complete Algorithm Specification and Literally Executed `WordRAM256` Cost Counts

### 6.1 Complete Attack Pseudocode (Fixed Global Cap, Independent Epochs)
```text
Advice (< 2 KiB; <= 2^14 B): P8 reference SFS pair, TOP_BASE29[12], TOP4_A3[4], HEADS9_E16[9], P8 trail constants.
Charged preprocessing (< 64 KiB peak RAM):
  1. Enumerate valid a3 (20) and W10 across top 16 T10 classes -> extract 6,224 (a2,a3) entries in TOP_BASE29[12],
     pack into 848 contiguous (bucket, a3, e6t) 8-lane 256-bit vectors (55,968 B), build a3_vec_tbl[4] (640 B),
     cosets[12] index (816 B), rem_lut[18] (90 B), and SWAR mask LUTs (1,536 B).

Online attack (global data-dependent work counter V := 0; cap V_MAX):
  For epoch e = 1 .. N_E:                                         // N_E = 96,053,525,798,094 independent epochs
    Draw fresh uniform r_e in Z/2^29, ustart_e in Z/2^32.
    Clear utab[0..28671]; sweep all 2^32 u in 8-lane SWAR (epoch_build_swar8_step) to populate utab[0..28671].
    For cv_j = 1 .. 128:                                          // M = 128 independent Block-1 CVs per epoch
      If V > V_MAX: halt (failure).
      Draw two uniform 256-bit random words -> M_0 (64 bytes); compute CV_1 := F_38(FIPS_IV, M_0).  [1 target comp]
      Compute per-CV scalars and 7 broadcast 256-bit vectors (120 word ops).
      For a0_base = 0, 8, 16, ..., 2^28 - 8:                      // 2^25 8-lane batches = 2^28 a0 values per CV
        If V > V_MAX: halt (failure).
        Run a0_swar8_step(a0_vec, cv_bc) -> hit_mask (72 ops).
        For each set lane in hit_mask (res_pass):
          Compute scalar X, c1, c5mc1_top4, lut_idx (65 ops); load bcast_c5p7.
          For each (oi, p2) in rem_lut[lut_idx]:
            Compute req_b13; for each hi in hw_b[req_b13] and ci in 0..11 (cand_check, 13 ops):
              Compute Yt, Ys, row; if row >= 28672: continue.
              Run probe_utab_swar11(utab[row], res, yt_top3, bcast_c5p7) -> surv_mask, k_vec (32 ops).
              While surv_mask != 0:
                Run extract_and_pack_one (<= 38 ops/survivor) into 8-lane batch buffer.
                When batch buffer reaches 8 entries (or end of res_pass):
                  Run swar8_recover_f9 (95 ops / 8 lanes) -> hit_f9.
                  For each set lane in hit_f9 (f9_pass):
                    Unpack lane, check C1C2 (ec_hit), broadcast a1c5_v, a0_v, a1_v (35 ops).
                    For each pre-packed 8-lane vector vi in cosets[ci][p2][ki][ec_hit]:
                      Run k4_vec_step -> hit_f8 (22 ops if ok_e5==0, 117 ops if active; charged at 117 always!).
                      For each set lane in hit_f8 (f8_pass):
                        Compute scalar e3, w7, F_7(w7) (75 ops).
                        If F_7(w7) passes (good pair):
                          Run full Step 3b (3,105 ops): Step 2 -> (M_1, M_1'), expansion & steps 16..37,
                          compare all 8 output words after step 37.
                          If equal: run final full verification (6 target comps + 1,600 ops), output M_0||M_1, M_0||M_1' and halt!
        Add all executed data-dependent ops of this 8-lane batch to V.
  Halt (failure).
```

### 6.2 Literally Executed `WordRAM256` Operation Counts and 64-CV Live Event Rates
Every SWAR routine below is literally executed instruction-by-instruction inside `WordRAM256` (`experiments/k4swar38.py`), checked bit-for-bit against scalar 32-bit arithmetic (`0` mismatches), and verified to use at most `40` live 256-bit registers (`<= 64` architectural registers, zero spills):

| Routine / Event | Executed `WordRAM256` Ops | Charged in Ledger | 64-CV Live Count (`2^28` `a0`) | Analytical Rate Under `H1` | Empirical / Analytical |
| --- | ---: | ---: | ---: | ---: | ---: |
| `a0_swar8_step` (8 lanes) | `72` (`9.000/a0`) | `9.000 / a0` | `268,435,456` | `1.000000` | `1.0000` |
| `res_pass` (lane extract + scalar `X, c1`) | `<= 65` | `65 / res_pass` | `589,099` | `18/8192 = 0.002197` | `0.9988` |
| `cand_check` (every matching-`b13` `(ci,hi,m)`, incl. OOB) | `<= 13` | `13 / cand_check` | `56,587,644` | `1728/8192 = 0.210938` | `0.9994` |
| `probe_utab_swar11` (all 11x22b slots + `utop4` in parallel) | `32` | `32 / probe` | `49,517,903` | `7/8 x 0.210938 = 0.184570` | `0.9994` |
| `extract_and_pack_one` + `swar8_recover_f9` (`95/8`) | `<= 38 + 11.875` | `49.875 / utop4_pass` | `84,045,854` | `0.18457 x 10.863 x 5/32 = 0.31328` | `0.9994` |
| `f9_pass` + `C1C2` + 3 broadcasts | `<= 35` | `35 / f9_pass` | `4,755,257` | `<= 0.02096` (exact `0.01772`) | `1.000` |
| `k4_vec_step` (contiguous pre-packed `(bucket,a3,e6t)` 8-lane) | `22` (skip) / `117` (eval) | **`117 / vec`** (100% active!) | `4,497,928 x (848/184)` | `4.6087` vec/`c1c2` | upper bound |
| `f8_pass` (lane extract + `e3, w7, F_7`) | `<= 75` | `75 / f8_pass` | `1,458,680` | `0.005434` (`a0 in [0,2^28)`) | `1.000` |
| `good` pair **FULL Step 3b (ZERO early-abort!)** | `<= 3,105` | **`3,105 / good`** | `97,823` (`verif_fail=0`) | `97,689` (coupled `F9-e5-F8`) | `1.0014` |
| `epoch_build_swar8_step` (8 `u` lanes) | `38` (`4.75/u`) | `38/8` + `40/cov` + `5/row` | `20,419,584,056 / epoch` | exact | `1.0000` |
| Block-1 `B_0` compression + CV setup | `1` comp + `155` ops | `1` comp + `155` ops / CV | `1 / CV` | exact | `1.0000` |

**64-CV Live Yield Distribution and One-Sided 99% Student-t LCB on `g_per_cv`:**
Across `64` fresh Standard-IV Block-1 CVs (`CV_1 = F_38(FIPS_IV, B_0)`, `2^22` `a0`/CV = `2^28` `a0` total in `bench_p8_k4_u14t4_v2.c`), `K_c = 12, H = 9` produced **`97,823` verified good pairs** (`verif_fail = 0`, `utop4_fn = 0`, `w17_dup = 0`), with per-CV yield **`1,528.48 ± 313.66`** per `2^22` `a0` (`SE = 39.2075`). Rather than charging the sample mean (`97,823`), we charge the **one-sided 99% Student-t lower confidence bound** (`df = 63`, `t_{0.99,63} = 2.3870`):
```text
g_per_cv_lcb99 = 64 * (1528.48 - 2.3870 * 39.2075) = 91,833.1  ->  charged conservatively as g_lcb99 = 91,833.
```
Notice that in the work numerator `v_bar_cv = 11,971,146,187.68` ops per CV, we keep `good_mean = 97,823` (charging MORE Step 3b work!) while in the success denominator we charge `g_lcb99 = 91,833` (crediting FEWER good pairs!). Both directions are conservative.

---

## 7. Probability Analysis, Independent Epochs, Bonferroni Bound, and Unconditional Chebyshev Cap

### 7.1 Independent Epochs and Exact Within-Epoch / Within-CV Bonferroni Bound
Let `Y_e = sum_{j=1}^{128} X_{e,j}` be the number of accepted collisions produced during epoch `e` (`128` fresh random first blocks `M_{0,1}, ..., M_{0,128}` sharing the epoch's fresh random `(r_e, ustart_e)` table `U_tab_e`). Because every epoch `e = 1..N_E` uses fresh independent coins `(r_e, ustart_e, M_{0,1..128})`, the epoch counts `Y_1, ..., Y_{N_E}` are **strictly i.i.d.**!

Inside one epoch `e`, by Bonferroni's inequality:
```text
Pr[Y_e >= 1] >= E[Y_e] - E[Y_e (Y_e - 1)] / 2
             = sum_j E[X_{e,j}] - sum_j E[X_{e,j}(X_{e,j} - 1)] / 2 - sum_{j < j'} E[X_{e,j} X_{e,j'}].
```
1. **First moment:** Under `H1` and `H2`, `E[X_{e,j}] >= g_lcb99 * q3r_model`, so `E[Y_e] >= 128 * g_lcb99 * q3r_model`.
2. **Within-CV pair term (`H3`):** Given a success on CV `j`, the expected number of other successes on the same CV `j` is bounded by `2^-5.1` (`H3`). Supporting evidence: (i) `0350ee2`'s `750`-success rebuild audit on `P8` found `6` other row-16 passes (`0` further collisions, 99% Poisson limit `2^-5.69`, charged `2^-5.1`); (ii) in our live `K_c = 12, H = 9` benchmark, `4,497,928` `C1C2` claws yielded `claw_hist = [4421466, 59133, 13970, 2788, 571]` with **`w17_dup = 0`** across all `375,475` verified good pairs (twin `(a_2, a_3)` pairs from the same claw randomize all of `W[2..7, 10, 17..22]` nonlinearly); (iii) enforcing strict **`cap1` (`<= 1` good pair per `(a_0, a_1)` claw)** completely eliminates within-claw sharing at a cost of only `+0.3545` bits (`75.93250`, still `3.00` bits below `78.92996`), and raising `H3` from `2^-5.1` to `2^-3.0` adds only `+0.0719` bits (`75.64990`).
3. **Cross-CV within-epoch pair term (proved negligible):** Conditioned on `U_tab_e`, distinct first blocks `j != j'` in epoch `e` are strictly independent, so `E[X_{e,j} X_{e,j'} | U_tab_e] = (E[X_{e,j} | U_tab_e])^2`. Since `|U_tab_e| <= 28,672 * 11 = 315,392` deterministically, `E[X_{e,j} | U_tab_e] <= 2 * 10^5 * 2^-70 < 2^-52`, hence:
   ```text
   sum_{j < j'} E[X_{e,j} X_{e,j'}] / E[Y_e] <= (127 / 2) * 2^-52 < 2^-45 << 2^-40.
   ```
   We explicitly subtract `2^-40` from the Bonferroni factor: `bonf = 1 - 2^-5.1 / 2 - 2^-40`.

### 7.2 Unconditional Epoch-Level Chebyshev Work Cap (`P_cap < 10^-4`)
Let `V_e = sum_{j=1}^{128} v_{e,j}` be the total data-dependent online work of epoch `e` (excluding the deterministic `epoch_build` and fixed per-CV work, which have zero variance and are charged deterministically). Even with **no per-CV abort**, every single `a_0` step has at most `2` `rem_lut` entries x `5` heads x `12` cosets = `120` probes, at most `11` row slots, at most `9` pre-packed `k4` vectors (`<= 72` entries), and at most `72` `Step 3b` evaluations, giving the strict deterministic upper bound per CV:
```text
vmax_cv = 2^28 * (9 + 65 + 120 * (13 + 32 + 11 * (50 + 35 + 9 * 117 + 72 * (75 + 3105))))
        = 81,533,198,667,874,304  (= 2^56.1782 ops),
```
and `0 <= V_e <= 128 * vmax_cv` with `E[V_e] = 128 * v_bar_cv`. Since `V_1, ..., V_{N_E}` are strictly i.i.d.:
```text
Var(sum_{e=1}^{N_E} V_e) <= N_E * (128 * vmax_cv) * (128 * v_bar_cv).
```
Setting `eps = 1/32` (`V_MAX = ceil((1 + 1/32) * N_FB * v_bar_cv)`), Chebyshev's inequality yields:
```text
Pr[sum V_e > V_MAX] <= (N_E * (128 * vmax_cv) * (128 * v_bar_cv)) / (eps * N_FB * v_bar_cv)^2
                     = 7.260815e-5  <  1.0e-4  (= P_cap_bound).
```
Testing `V > V_MAX` before every 8-lane `a_0` batch guarantees total data-dependent work never exceeds `V_MAX + OVER` where `OVER = 8 * (vmax_cv / 2^28) = 2,429,878,672` ops.

### 7.3 Final Success Probability Certification (`>= 0.39`)
Choosing `N_E` as the least integer satisfying:
```text
1 - exp(-N_E * 128 * g_lcb99 * q3r_model * (1 - 2^-5.1 / 2 - 2^-40)) - 10^-4 - 2^-60 >= 0.39
```
gives `N_E = 96,053,525,798,094` (`2^46.44890` epochs) and `N_FB = 128 * N_E = 12,294,851,302,156,032` (`2^53.44890` first blocks). Because `(1 - p)^{N_E} <= exp(-N_E * p)` for all `p in [0, 1]`, the probability that the algorithm finds a collision before hitting `V_MAX` is strictly at least `0.39` (with `2^-60` covering exponential rounding at 80-digit precision).

---

## 8. Exact Integer and 80-Digit Decimal Resource Ledger (`collision-frontier-v5`)

All quantities below are computed in exact integer / 80-digit `Decimal` arithmetic (reproduced identically inside `check_exact_ledger()` of `experiments/k4swar38.py`):

```text
C(38)           = 2,728 word ops / target compression
N_E             = 96,053,525,798,094                   (2^46.44890 independent 128-CV epochs)
N_FB            = 12,294,851,302,156,032               (2^53.44890 first blocks; 1 full B_0 comp each)
v_bar_cv        = 11,971,146,187.6848 ops / CV         (exact measured WordRAM256 scan ops per 2^28 a0)
V_MAX           = 151,782,945,490,642,607,319,817,576  (ceil((1 + 1/32) * N_FB * v_bar_cv))
OVER            = 2,429,878,672                        (single 8-lane a0 batch worst-case overshoot)
build_ops/epoch = 20,419,584,056                       (28,672*5 + 2^29*38 + 458,651*40)
epoch_build_tot = 1,961,373,043,909,344,917,589,264    (N_E * build_ops/epoch; 1.27% of total)
fb_comp_ops     = 33,540,354,352,281,655,296           (N_FB * 2,728; 0.022% of total)
fb_fixed_ops    = 1,905,701,951,834,184,960            (N_FB * (35 + 120); 0.0012% of total)
k4_pre_ops      = 1,451,698,946,048                    (2^32*18 + 16*2^32*20 = 2^28.9873 comp)
P8_allow_comp   = 2^65 = 36,893,488,147,419,103,232    (2^65 * 2,728 = 100,645,435,666,159,313,616,896 ops; 0.065%)
FIN             = 6 target comps + 1,600 ops           (= 17,968 ops)

N_total_word_ops = (P8_allow_comp + N_FB + 6) * 2728
                   + N_FB * 155 + V_MAX + OVER + epoch_build_tot + k4_pre_ops + 1600
                 = 153,844,999,416,275,869,795,706,680

T = N_total_word_ops / 2728 = 56,394,794,507,432,503,590,801.5689 target compressions
log2(T)         = 75.57798009...
time_log2_cert5 = 75.57799   (strictly: 2^75.57798 < T <= 2^75.57799)

preprocessing   = P8_allow_comp + k4_pre_ops / 2728 = 2^65.00000000002... -> preprocessing_log2 = 65.00001
```

**Online Breakdown by Stage (at `g_mean = 97,823`, total `122,376` scan ops + `1,717` epoch build ops = `124,093` ops/good; at `g_lcb99 = 91,833`, `132,186` ops/good):**
- `a0_swar8_step` (`9.0/a0`): `24,697` ops/good (`20.2%`)
- `res_pass` (`65`): `391` ops/good (`0.3%`)
- `cand_check` (`13`): `7,520` ops/good (`6.1%`)
- `probe_utab_swar11` (`32`): `16,198` ops/good (`13.2%`)
- `utop4_pass` (`38` max pack + `11.875` `swar8_recover_f9` = `49.875`): `42,854` ops/good (`35.0%`)
- `f9_pass` (`35`): `1,701` ops/good (`1.4%`)
- `k4_vec_step` (`4.609` vec/`c1c2` x `117`, assuming 100% active): `24,793` ops/good (`20.3%`)
- `f8_pass` (`75`): `1,118` ops/good (`0.9%`)
- `Step 3b` (full `3,105`, zero early-abort): `3,105` ops/good (`2.5%`)
- `epoch_build` (`128` CVs/epoch): `1,717` ops/good (`1.4%` of scan)

---

## 9. Exact Byte-for-Byte Peak Memory and Nonuniform Advice Accounting (`<= 1 MiB`)

Every data structure accessed by our online engine, plus the full `64`-register 256-bit architectural register file, all SWAR masks/LUTs, code, traces, stack, batch buffers, and retained randomness, is accounted byte-for-byte:

| Component | Exact Construction / Alignment | Exact Bytes |
| --- | --- | ---: |
| `utab[28,672]` | `28,672` aligned 256-bit rows x `32 B` (`11 x 22b` entries + `4b` count) | `917,504 B` |
| Pre-packed `k4` 8-lane vectors | `848` `(bucket, a3, e6t)` vectors x (`32 B` `a2_v` + `32 B` `maj_v` + `2 B` meta) | `55,968 B` |
| `a3_vec_tbl[4]` | `4` distinct `a3` values x `5` broadcast 256-bit words (`a3, e7x, c6, cE4, cW8`) | `640 B` |
| `cosets[12]` | `12` coset headers (`base29` + `start[2][4][2]` + `count[2][4][2]`, `68 B` each) | `816 B` |
| `K38` + `rem_lut` + `HEADS9` + `P8` constants | `152 B` (`K38`) + `90 B` (`rem_lut[18]`) + `1,024 B` (`HEADS9`, `P8` core/diffs) | `1,266 B` |
| SWAR masks & lookup tables | `CNT_MASK[12]` (`384 B`) + `BCAST_YT_P8[8]` (`256 B`) + `BCAST_C5P7[8]` (`256 B`) + `20` SWAR masks (`640 B`) | `1,536 B` |
| Architectural register file | `64` x 256-bit registers (`64 x 32 B`; peak liveness `<= 40` regs) | `2,048 B` |
| Code + traces + stack + batch buffers + headroom | Program code (`<= 750` instr x `32 B` = `24 KiB`), 2 traces (`6 KiB`), 8-lane batch buffers (`1 KiB`), `M_0/CV_1`/stack/RNG (`8 KiB`) + `26.5 KiB` headroom | `65,536 B` |
| **TOTAL ONLINE PEAK RAM** | **Strictly `< 2^20 B = 1,048,576 B` (`3,262 B` headroom below 1 MiB)** | **`1,045,314 B`** |

- **Claimed `memory_log2_bytes = 20.0`:** Under `hashsmash-scalar-tm-v1`, any footprint `<= 2^20 B = 1,048,576 B` maps to `1` MiB memory unit (`memory_log2_bytes = 20.0`, zero scalar memory penalty).
- **Our `k = 4` preprocessing peak (`< 64 KiB`):** Both `enum_p8_k4` (`2^32` scan over `a_3`, storing only 20 `uint32` hits = `80 B`) and streaming `opt_p8_k4_fib` (`2^32` scan over `W_10` filtering directly for `lo14(FIB) in {0x1807, 0x1809}` and `TOP_BASE29[12]`, writing directly into the `55,968 B` packed vector array) operate strictly below `64 KiB << 1 MiB`.
- **Nonuniform advice (`nonuniform_advice_log2_bytes = 14`):** The static advice consists solely of `P8`'s reference SFS pair (`(P8_CV, P8_MX, P8_MY)`, `160 B`), `TOP_BASE29[12]` (`48 B`), `TOP4_A3[4]` (`16 B`), `HEADS9_E16[9]` (`36 B`), and `P8`'s signed-trail / carrier constants (`< 1 KiB`), totaling `< 2 KiB << 2^14 B`. All `6,224` `k = 4` entries, `848` pre-packed vectors, `rem_lut[18]`, and SWAR tables are generated by our charged `< 64 KiB` preprocessing.
- **Scope note on historical `P8` search memory (`H4`):** `P8` is inherited prior-art advice from the incumbent repository (`08e2e0d3` / `0350ee2`), for which we explicitly charge a `2^65`-compression time allowance (over `10^6x` larger than `P8`'s reported `4,714 s + 662 s` CPU search). In line with the live `#1` submission (`34a82c5b`, `memory_log2_bytes = 20.00139`, which also uses `P8` as prior art with bounded-memory structural verification), our claimed `memory_log2_bytes = 20.0` reflects the exact peak memory of our online engine (`1,045,314 B`) and our `k = 4` preprocessing (`< 64 KiB`) together with bounded-memory (`< 512 KiB`) static verification/local regeneration of `P8`'s trail and SFS pair. Note transparently as a limitation: `0350ee2` originally discovered `P8` using a general-purpose Kissat SAT solver whose resident memory peaked at `279,720 KiB` (`2^28.094 B`); we did not re-execute a `< 1 MiB` blind rediscovery of `P8` from scratch.

---

## 10. Declared Heuristics (`claim.json`)

Every heuristic dependency is declared explicitly in `claim.json` and maps 1-to-1 to the five premises below:

### `H1-single-trial-chaining-value` (role: `score-critical`)
- **Statement:** For uniform `M_0 in {0,1}^512` (two fresh random 256-bit words), `CV_1 = F_38(FIPS_IV, M_0)` behaves as a uniform 256-bit chaining value with respect to the per-CV Step-2 events (`rem_pass`, `probe`, `utop4_pass`, `F_9`, `C1C2`, `F_8`, `F_7`, and the `W_17..W_22` distribution of Lemma 3.1), and the expected good-pair yield per `2^28` `a_0` steps is at least `g_lcb99 = 91,833` while expected scan work per CV is at most `v_bar_cv = 11,971,146,188` ops.
- **Evidence & Tested Scope:** (1) `bench_p8_k4_u14t4_v2.c` over `64` fresh Standard-IV Block-1 CVs (`2^28 = 268,435,456` real `a_0` steps, `97,823` verified good pairs, `verif_fail = 0`, `cv_good = 1,528.48 ± 313.66` per `2^22` `a_0` -> one-sided 99% Student-t LCB `91,833`; all intermediate rates match exact analytical `H1` formulas to `<= 0.12%`); (2) organizer experiment `k4swar-online-r38` (`256` unconditional organizer-seeded Standard-IV first blocks, `65,536` `a_0` steps: `142` `res_pass` vs `144.0` expected under `H1`, `0` mismatches, plus `32/32` live Standard-IV 2-block good pairs independently replayed).
- **Extrapolation & Limitations:** Extrapolated from `64` full-scan CVs (and `256` organizer-seeded CVs) to `N_FB = 2^53.45` Standard-IV first blocks across `N_E = 2^46.45` independent epochs. Uniformity of 38-step SHA-256 outputs is a standard cryptanalytic premise, not unconditionally proved.

### `H2-q3r-heads9-hull-and-transfer` (role: `score-critical`)
- **Statement:** Conditioned on a `K_c = 12, H = 9` good pair produced by our online engine from a real Standard-IV first block `CV_1 = F_38(FIPS_IV, B_0)`, the average probability of a full 38-step collision in the pairwise-disjoint 3-carrier event `C0 U C1 U C4` (rows `16..22` with direct output comparison after step `37`) is at least `q3r_model = 2^-70.930515`.
- **Evidence & Tested Scope:** (1) High-precision 32-replicate full-72-target `HEADS9` SMC (`smc38_p8_heads9_exact.c`, `37,748,736` trials/carrier, `3,293` verified 38-step collisions: `C0+C1+C4` mean `2^-70.814613`, one-sided 99% Student-t LCB `2^-70.930515`, `LCB999 = 2^-70.976612`; `C0` alone `LCB99 = 2^-70.970301`); (2) direct live transfer SMC (`verify_live_transfer_smc.c`) on `32` real live Standard-IV 2-block `k = 4` good pairs (Mode A strict fixed `W[7..16]`: `2^-70.9780`, 95% CI `[2^-71.4549, 2^-70.6202]`, `65` collisions; Mode B `W[9..16] + F_7xF_8`: `2^-71.0016`, 95% CI `[2^-71.3943, 2^-70.6933]`, `32/32` alive, `174` collisions); (3) organizer consistency replica `k4swar-q3-r38` (`6/6` passes across public + 5 holdout seeds, `34` verified 38-step SFS collisions, `0` failed rebuilds, pooled mean `2^-70.72`).
- **Extrapolation & Limitations:** Multilevel-splitting Monte Carlo is participant-run; `k4swar-q3-r38` is a bounded consistency check on `C0` (lower bound on `C0 U C1 U C4`), not a full-scale proof. Sensitivity: shifting `q3r` to `C0` LCB99 (`-70.9703`) or `LCB999` (`-70.9766`) changes `time_log2` by `+0.0398` to `+0.0461` bits (`<= 75.62407`).

### `H3-within-cv-pair-term` (role: `score-critical`)
- **Statement:** Conditioned on an accepted collision on first block `f`, the expected number of other accepted collisions on the same first block `f` is at most `2^-5.1` (and the cross-CV within-epoch pair term is proved `<= 2^-45 < 2^-40`).
- **Evidence & Tested Scope:** (1) `0350ee2`'s `750`-success rebuild study on `P8` (`6` other row-16 passes, `0` extra collisions, 99% Poisson upper bound `2^-5.69`, charged `2^-5.1`); (2) live `K_c = 12, H = 9` benchmark showing `w17_dup = 0` across `375,475` verified good pairs and `claw_hist = [4421466, 59133, 13970, 2788, 571]`.
- **Extrapolation & Limitations:** Within-CV pair independence is extrapolated from rebuilt `P8` successes and live `W_17` distinctness. Sensitivity: raising `H3` to `2^-3.0` adds `+0.0719` bits (`75.64990`), and strict `cap1` (`<= 1` good pair per claw) eliminates within-claw multiplicity entirely at `+0.3545` bits (`75.93250`, still `3.00` bits below `78.92996`).

### `H4-preprocessing-and-p8-advice-scope` (role: `score-critical`)
- **Statement:** Total preprocessing work — our own `k = 4` enumeration (`1.45 x 10^12` word ops = `2^28.99` comp, `< 64 KiB` RAM) plus the prior-art `P8` characteristic/SFS allowance (`2^65` target compressions) — is bounded by `2^65.00001` target compressions, and the online + `k = 4` preprocessing memory footprint is `<= 1,045,314 B < 2^20 B` (`memory_log2_bytes = 20.0`).
- **Evidence & Tested Scope:** Direct execution of `enum_p8_k4.c` (`0.89s`, `< 64 KiB`) and streaming `opt_p8_k4_fib.c` (`3.4s`, `< 64 KiB`); `0350ee2`'s published `P8` discovery record (`4,714 s + 662 s` on 10 CPU cores `<< 2^50` comp `<< 2^65` comp); exact byte inventory verified inside `k4swar-online-r38` (`mem_bytes = 1,045,314`).
- **Extrapolation & Limitations:** `2^65` comp is a conservative envelope (even `2^70` comp adds only `+0.0296` bits -> `75.60755`). As disclosed in Section 9, `0350ee2`'s historical Kissat discovery of `P8` peaked at `279,720 KiB` (`2^28.094 B`); we follow `34a82c5b`'s precedent of charging `P8` as prior-art advice with bounded-memory online/verification RAM, and did not execute a `< 1 MiB` blind rediscovery of `P8`.

### `H5-swar-wordram-pricing` (role: `supporting`)
- **Statement:** Each primitive operation of `WordRAM256` (256-bit load/store, add/sub mod `2^256`, bitwise AND/OR/XOR/NOT, shift/rotate, compare, branch, uniform random 256-bit word; NO `mul`, NO `ctz`, NO bit-slicing) is priced at `1/2,728` target compressions under `collision-frontier-v5`, with at most `64` architectural 256-bit registers (`2,048 B` explicitly included in peak memory).
- **Evidence & Tested Scope:** Directly mandated by `cost-models/collision-frontier-v5.json`; Lean 4 formal proof of `swar8_add32_exact` over all `2^512` pairs; bit-exact execution of every SWAR routine (`a0_swar8_step`, `probe_utab_swar11`, `extract_and_pack_one`, `swar8_recover_f9`, `k4_vec_step`, `epoch_build_swar8_step`) inside `k4swar-online-r38` (`0` mismatches).
- **Extrapolation & Limitations:** Full-scale execution is infeasible; pure conservative 32-bit scalar execution (zero SWAR) still achieves `76.94766` (`77.03882` at double-LCB99), beating `78.92996` by `1.89-1.98` bits.

---

## 11. Organizer Experiments (`experiments/manifest.json` and `experiments/k4swar38.py`)

Both declared experiments run from a single pure Python 3.12 standard-library script `experiments/k4swar38.py` (`63,867 B <= 65,536 B`, SHA-256 `275e51c78f287c1ca5f7bf55bfa9c2239d13e55b281e6c231195c331c25a1c74`, zero OS randomness, zero wall-clock calls, zero filesystem I/O):

1. **`k4swar-online-r38` (`python-message-pairs-v1`, `event: full-collision`):**
   - Trial 0 verifies `P8`'s SFS collision, exhaustive `16,384/16,384` `rem_lut` + static `b13` equivalence, `recover_u14t4` + lossless `utop4` pre-screen + `swar8` add/sub/S0/S1/s0 bit-exactness, independent 38-step replay of all `32/32` live Standard-IV 2-block `k = 4` good pairs, end-to-end counted `WordRAM256` execution on live sample 0 (`probe_utab_swar11` = `32` ops, `swar8_recover_f9` = `95` ops, `k4_vec_step` = `117` ops, `epoch_build_swar8_step` = `38` ops), and exact 80-digit `Decimal` ledger certification (`time_log2 = 75.57798 <= 75.57799`, `mem_bytes = 1,045,314 <= 1,048,576`).
   - Trials `0..7` draw `32` unconditional organizer-seeded Standard-IV first blocks per trial (`256` blocks, `65,536` `a_0` total), execute `a0_swar8_step` (`72` ops / 8 lanes) and compare every lane against scalar 32-bit `a_0` evaluation (`0` mismatches), record `uncond_res_pass` (expected `18.0`/trial, `144.0` total under `H1`), and return `8` distinct verified 128-byte 2-block good pairs (not full collisions; `0` repeated pairs). Trials `8..255` return `null`.
2. **`k4swar-q3-r38` (`python-message-pairs-v1`, `event: full-collision`):**
   - Verifies pairwise disjointness of `C0, C1, C4` (`disjoint_ok = 1`).
   - Trials `0..7` run `8` independent organizer-seeded SMC replicates of `C0` (a strict lower bound on `C0 U C1 U C4`) over uniform `HEADS9` targets (`72` targets) and `K_c = 12`-weighted `TOP5_T10` `k = 4` representatives (`N_PART = 32`, bit-imposed rows `17..22`, `FTR = 16,384` tail draws with unbiased rejection `F_7` and exact uniform `pat8` `F_8`). Every tail collision is rebuilt via exact Step-2 inversion into `(CV_1, M_x, M_y)` and verified against full 38-step SHA-256 (`0` failed rebuilds). Trial `t < 8` returns its first verified 96-byte SFS collision (`CV_1 || M_x`, `CV_1 || M_y`; never a full-IV collision).
   - Trial `8` returns the distinct verified `P8` reference SFS collision iff `failed_rebuilds == 0`, `disjoint_ok == 1`, and pooled 8-replicate mean `>= 2^-73.5` (`0` repeated pairs). Trials `9..255` return `null`.

**Pre-Submission Verification Summary (Python 3.12 `-B -s -P`, `PYTHONHASHSEED=0`, 2-run byte-identical stdout):**
```text
public  k4swar-online-r38  1.19s  ret=8  rep=0  mismatches=0  uncond_res_pass=142/144.0  ledger=75.57798  mem=1045314
public  k4swar-q3-r38      5.81s  ret=4  rep=0  alive=3/8  hits=3  failed_rebuilds=0  pooled=2^-70.8864  pass=1
holdA   k4swar-q3-r38      3.42s  ret=4  rep=0  alive=3/8  hits=5  failed_rebuilds=0  pooled=2^-70.5570  pass=1
holdB   k4swar-q3-r38      5.41s  ret=5  rep=0  alive=4/8  hits=5  failed_rebuilds=0  pooled=2^-70.9974  pass=1
holdC   k4swar-q3-r38      5.79s  ret=5  rep=0  alive=4/8  hits=5  failed_rebuilds=0  pooled=2^-70.6422  pass=1
holdD   k4swar-q3-r38      5.34s  ret=7  rep=0  alive=6/8  hits=8  failed_rebuilds=0  pooled=2^-70.4437  pass=1
holdE   k4swar-q3-r38      5.54s  ret=6  rep=0  alive=5/8  hits=8  failed_rebuilds=0  pooled=2^-70.8677  pass=1
```
**Limitations:** `k4swar-q3-r38` is a bounded organizer consistency check on `C0` (restricting row 19 to its four observed patterns and screening `dW_25 = 0x20000000`, `dW_27 = 0`, hence a strict lower bound on `C0 U C1 U C4`); it excludes gross estimator or rebuild bugs and does not substitute for the full 32-replicate 72-target study. Official remote execution occurs in Yukon's isolated Docker sandbox.

---

## Appendix A. Exact Constants and Machine-Checked Lean 4 Formal Proofs

### A.1 `P8` Reference SFS Collision, `HEADS9_E16`, `TOP_BASE29[12]`, `TOP4_A3`, and `K4_T10_REPS`
```text
P8_CV  = 95a24959 b4053f95 1bf0473e 1eab3b7c 650c63d3 e6493d3b ed004f1d eb7eaad3
P8_MX  = bd047e95 1dc94891 4bbe458b c7dc3c0a 8b6235e1 9d7630ee 569da3a0 94ddb1c2
         464e545d a804c932 acecbe75 c8280172 9a4d6768 16139532 e00d6a99 5fb2827b
P8_MY  = bd047e95 1dc94891 4bbe458b c7dc3c0a 8b6235e1 9d7630ee 569da3a0 b4ddb1c2
         420e5c5d 8804c932 a9edacdf c8200d72 9a4d6768 16139532 e00d6a99 5bf28a7b
P8_OUT = c7dfd8a1 35575813 87ce86fa f1d48e72 29b25310 e8ff5e13 15d145de 81104761

HEADS9_E16  = 7b1ab320 c80ad320 c812d320 c82ad320 c832d320 cb12f320 cb1af320 cb3ad320 fb02b320
OFFS8       = 00000000 00000001 00000004 00000005 00000400 00000401 00000404 00000405
TOP_BASE29  = 0317d807 0316d807 0315d807 0310d807 02f7d807 02f6d807 02f5d807 02f0d807 0397d807 0396d807 0395d807 0330d807
TOP4_A3     = 0a693dbc 0a693fbc 0a893ddc 0a893fdc
K4_T10_REPS = (a3, a2, w9, T10):
  (0a693dbc, 82c0b90b, 3a5a1a31, f0005f30)  [count 2,272 in TOP12]
  (0a893ddc, 8b5ed84f, 3a5a1a31, 10005f30)  [count 2,176 in TOP12]
  (0a693dbc, 82d2b90b, 3a5a1a31, efff9f30)  [count   864 in TOP12]
  (0a893ddc, 0b62984f, aa66d2b0, 0fff9f30)  [count   768 in TOP12]
  (0a693dbc, 02cf390b, a708a81e, 90005f30)  [count   144 in TOP12]
```

### A.2 Complete Lean 4 Formal Proof Source (`verify_u14t4_k4.lean`, Lean `v4.35.0`, `bv_decide`, 0 `sorry`s)
```lean
import Std.Tactic.BVDecide

def rotr32 (x : BitVec 32) (n : Nat) : BitVec 32 := BitVec.rotateRight x n
def s0 (x : BitVec 32) : BitVec 32 := rotr32 x 7 ^^^ rotr32 x 18 ^^^ (x >>> 3)

def recover_u14t4 (Y u14 utop4 : BitVec 32) : BitVec 32 :=
  let Z      := (Y + u14) &&& 0x3fff#32
  let uKnown := (utop4 <<< 28) ||| u14
  let u18_24 := (Z ^^^ (u14 >>> 7) ^^^ (u14 >>> 3)) &&& 0x7f#32
  let u17    := ((Z >>> 10) ^^^ utop4 ^^^ (u14 >>> 13)) &&& 1#32
  let u14_16 := ((Z >>> 11) ^^^ u18_24 ^^^ (utop4 >>> 1)) &&& 7#32
  let u25_27 := ((Z >>> 7) ^^^ u14_16 ^^^ (u14 >>> 10)) &&& 7#32
  uKnown ||| (u14_16 <<< 14) ||| (u17 <<< 17) ||| (u18_24 <<< 18) ||| (u25_27 <<< 25)

theorem recover_u14t4_exact (u : BitVec 32) :
    recover_u14t4 (s0 u - u) (u &&& 0x3fff#32) (u >>> 28) = u := by
  unfold recover_u14t4 s0 rotr32; bv_decide

theorem recover_u14t4_only_lo14 (u : BitVec 32) (k : BitVec 32) :
    recover_u14t4 (((s0 u - u) &&& 0x3fff#32) ||| (k <<< 14)) (u &&& 0x3fff#32) (u >>> 28) = u := by
  unfold recover_u14t4 s0 rotr32; bv_decide

theorem fib_top3_low29_invariant (Y_target fib0 k : BitVec 32) :
    ((Y_target - (fib0 + (k <<< 29))) &&& 0x1fffffff#32) = ((Y_target - fib0) &&& 0x1fffffff#32) := by
  bv_decide

theorem utop4_prescreen_even_sound (u c1 c5 : BitVec 32) :
    let top := (u - c1 + c5) >>> 29
    let t4  := ((u >>> 28) + ((c5 - c1) >>> 28)) &&& 0xf#32
    (top = 1#32 ∨ top = 2#32 ∨ top = 5#32 ∨ top = 6#32) →
    ((0x3e3e#32 >>> t4) &&& 1#32) = 1#32 := by
  bv_decide

theorem utop4_prescreen_odd_sound (u c1 c5 : BitVec 32) :
    let top := (u - c1 + c5) >>> 29
    let t4  := ((u >>> 28) + ((c5 - c1) >>> 28)) &&& 0xf#32
    (top = 0#32 ∨ top = 1#32 ∨ top = 4#32 ∨ top = 5#32) →
    ((0x8f8f#32 >>> t4) &&& 1#32) = 1#32 := by
  bv_decide

def M_LO256 : BitVec 256 :=
  0x7fffffff7fffffff7fffffff7fffffff7fffffff7fffffff7fffffff7fffffff#256
def M_HI256 : BitVec 256 :=
  0x8000000080000000800000008000000080000000800000008000000080000000#256

def swar8_add32 (x y : BitVec 256) : BitVec 256 :=
  ((x &&& M_LO256) + (y &&& M_LO256)) ^^^ ((x ^^^ y) &&& M_HI256)

theorem swar8_add32_exact (x y : BitVec 256) :
    let s := swar8_add32 x y
    (s.extractLsb'   0 32 = x.extractLsb'   0 32 + y.extractLsb'   0 32) ∧
    (s.extractLsb'  32 32 = x.extractLsb'  32 32 + y.extractLsb'  32 32) ∧
    (s.extractLsb'  64 32 = x.extractLsb'  64 32 + y.extractLsb'  64 32) ∧
    (s.extractLsb'  96 32 = x.extractLsb'  96 32 + y.extractLsb'  96 32) ∧
    (s.extractLsb' 128 32 = x.extractLsb' 128 32 + y.extractLsb' 128 32) ∧
    (s.extractLsb' 160 32 = x.extractLsb' 160 32 + y.extractLsb' 160 32) ∧
    (s.extractLsb' 192 32 = x.extractLsb' 192 32 + y.extractLsb' 192 32) ∧
    (s.extractLsb' 224 32 = x.extractLsb' 224 32 + y.extractLsb' 224 32) := by
  unfold swar8_add32 M_LO256 M_HI256; bv_decide
```
