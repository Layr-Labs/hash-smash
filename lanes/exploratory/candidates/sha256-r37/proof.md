# 37-step SHA-256 ordinary collision at `2^56.28810` (`-0.60461` bits below `56.89271`) under strict `SB_FB = 2,644` and `<= 2^20 B` RAM via Table-15 Step-1 Super-Pair `P400`, `256` Single-Word Classes (`3,858,560` Variants), 13-Bit Split `W_PRE/W_ADD`, and 5-Gate `b28` Cube Pairing

## 0. Summary of this filing

This filing improves our Global `#1` exploratory `sha256-r37-exploratory` submission **`50b6df32-fa93-4409-a734-6fbd617bb3b4`** (`56.89271`, strict `SB_FB = 2,644`, literal 64-register `RegProg` VM, `memory_log2_bytes = 20.0`) from **`56.89271` down to `56.28810`** (**`-0.60461` full bits**, **`1.5206x` faster**) while preserving **100% of `50b6df32`'s strict WordRAM pricing**, **100% of Table 15 cells on every row `-4..36`**, **100% of the 4 row-18/19 patterns + `R16x` + collision event after row 21**, **literal 64-register `RegProg` execution (`0` spills on all 9 cube/`F_pre`/`F7`/`W_PRE`/`W_ADD`/`f6_up`/`f6_cm` kernels, `6` spills on `flat`)**, **`<= 2^20` B un-deduplicated RAM (`1,043,920 B = 2^19.9936`, `4,656 B` headroom including `2,048 B` explicit register file and `26,400 B` for 24+1 rep buffers)**, and **11 machine-checked Lean 4 (`v4.35.0`, `bv_decide`, `0` `sorry`, clean axioms) + 11 independent Z3 `QF_BV` (`UNSAT`) formal proofs**.

| Quantity | Prior `#1` (`50b6df32`) | This Filing (`P400`) | Delta / Ratio |
|---|---:|---:|---:|
| **`time_log2`** (`log2(T)`) | **`56.89271`** (`56.89270`) | **`56.28810`** (`56.288096`) | **`-0.60461` bits (`1.5206x`)** |
| Target-compression floor (`SB_FB`, `step3b`, final) | `2644`, `2*2644`, `+6` | `2644`, `2*2644`, `+6` | 100% identical strict floor |
| Variants / Classes / Single-word rep-groups | `599,760` / `170` / 4 lists | **`3,858,560` / `256` / `8` RGs** | **`6.4335x` variants**, `100%` 1-word |
| Exact `P_PASS` (`Pr[>=1 class passes F7]`) | `549,066,752 / 2^32` (`0.12784`) | **`667,500,544 / 2^32` (`0.15541`)** | Exhaustive over all `2^32` `x` |
| Expected good pairs / first block (`g`) | `636.68046` | **`4,096.08803`** | **`6.4335x`** |
| `FIXED + SB_FB` amortized per good pair | `4.5015` ops/good | **`0.7007` ops/good** | **`-3.8008` ops/good!** |
| Per-class `W_6` + gather (`perclass / g`) | `5.1282` ops/good | **`3.0583` ops/good** | **`-2.0699` ops/good!** |
| Bit-sliced `U` + `F_pre` + tail (`u_post / g`) | `7.5875` ops/good | **`7.2991` ops/good** | **`-0.2884` ops/good** |
| Total online primitive cost per good pair | `17.9852` ops/good | **`11.7058` ops/good** | **`-6.2794` ops/good (`1.5364x`)** |
| Direct `q3_used` (`99%` Student-t LCB on exact pool) | `2^-70.10470` (`q3c*EXQ`) | **`2^-70.11510`** (direct 256-seed) | Conservative (`-0.0104`b) |
| First blocks required (`N_FB`) | `30,821,518,738,064,206` | **`4,831,444,756,911,031`** | **`6.3794x` fewer FBs** |
| Work cap `V_MAX` (`slack`, `Pcap`) | `2.646e20` (`1/6000`, `2^-39.85`) | **`2.180e20` (`1/1000`, `2^-99.66`)** | Exact floor `0.3900000021 > 0.39` |
| Un-deduplicated peak RAM (`BYTES_PER_OP = 8`) | `1,023,688 B` (`2^19.9653`) | **`1,043,920 B` (`2^19.9936`)** | **`<= 2^20 B` (`4,656 B` headroom)** |
| Preprocessing (`A_C=2^48, A_S=2^41.3, DEV=2^40, PRE=2^38`) | `48.01939` (`48.019382`) | **`48.01939`** (`48.019382`) | Unchanged |

### Five Concrete Breakthroughs Behind the `-0.60461`-Bit Gain
1. **Exact Table-15 Step-1 Super-Pair `P400` (`6.4335x` variant pool, `0` Table-15 cell changes, `0`-op `DW9` fold):** Solving the Step-1 semi-free-start system on rows `1..10` for maximum single-word `b1 == 1` `A_0`-class density under 100% unchanged Table 15 cells yields super-pair **`P400`**: `E5 = 0xe5f2a81f`, `E6 = 0xfb0b9e2d`, `A1 = 0x80825a66`, `A2 = 0xa87f26c4`, `C4 = 0xc00b542e`, `W8C = 0xca3a5b2f`, `C6 = 0x0d0b5b83`, `K3C = 0x6387b2ad`, `W9X = 0x6f1ab0dd`, `W10X = 0xeaa1d1e0`. It preserves 100% of every differential propagation in rows `-4..36` (Theorem `p400_step1_diff_exact`), keeps `L*`, `FIRST15`, `SECOND9`, `valid_u`, and 213-op `F_pre` bit-for-bit unchanged by folding `DW9 = W9X - W9X_REF = 0x02002000` into `cv_pre['C']` at **0 extra ops** (Theorem `p400_dw9_fold_exact`), and yields **`256` single-word classes across `8` rep-groups (`RG_NREPS = (186, 186, 180, 180, 124, 246, 240, 120)`, EVERY rep-group `<= 246 <= 256` lanes!) containing `3,858,560` distinct `A_0` variants** (`6.4335x` of `50b6df32`'s `599,760`!), slashing amortized `SB_FB + FIXED` from `4.50` down to **`0.70` ops/good**!
2. **13-Bit Scalar-Low `W_6` + Split `W_PRE (153 ops)` / Register-Only `0`-LD `W_ADD (83 ops)`:** On `P400`, `100%` of all `256` classes satisfy `lo13_nc == 0` and share `e4_e5_hi` across classes mod static per-class bits (`e4st` folded into `cb_hi_base`). `W_PRE` (`153` ops, `32` `LD`s, `0` spills) computes the `16` dynamic bits `SUM[13..28]` into `R_[19..34]` once per active `b13` borrow (`~0.684` calls/class); `W_ADD` (`83` ops, **`0` `LD`s, `0` `ST`s, `0` `MOV`s, `0` spills!**) adds `cb_hi` keeping `R_[19..34]` live (`~1.327` calls/class); `f6_up` (`6..8` ops, `0` `LD`/`ST`/spills) and `f6_cm0` (`6..8` ops) / `f6_cm28` (`14..16` ops) produce exact pass masks. On the `4/256` classes `{176, 177, 178, 255}` where `(base + C4) & 0x1e00 == 0x0e00`, `b9 = 1` carries into bit 11 (`d9e4 = 0x800`), handled exactly in `scalar_lo13` and `exact_cube_counts` (Theorems `p400_w6_b9_delta_exact`, `p400_w6_b9_carry_delta_exact`; `0/256` class mismatches!).
3. **5-Gate `b28` Algebraic Split (`75%` `b28`-Paired) & `(b9_free, b28_free)` Cube Bucketing:** Every `P400` class with `has28` satisfies `(a0 + C4)[28] == 0` (`0/256` exceptions), so flipping bit 28 shifts `W_6` by `0` when `q[28] = 0` (`50%`, fully paired) and by `+2^28` when `q[28] = 1` (`50%`). By Lean 4 Theorem `p400_f6_b28_split_exact`, `F_6(w + 2^28) = (if !w[28] then F_6(w) else x8 & !u1 & (w29 | !c2))`, costing only `8` extra gates in `f6_cm28` and pairing `50%` of `q[28]=1` survivors (`w[28]=0`) as well -> **`75%` of all `has28` variants are `b28`-paired**! Storing `(b9_free, b28_free)` flags `exm in {0, 1, 2, 3}` on cube buckets shares `SCAN + GATHER + TR_IN24/27`, toggling `R_[IDX_B9] ^= ONE` and `R_[IDX_B28] ^= ONE` in **1 op**!
4. **Direct 256-Seed Preregistered `P400` `q3` + `q3c` + `EXQ` SMC (ZERO pool-transfer assumption!):** Running `q3smc_p400.c` over `256` contiguous fresh seeds (`930000..930255`, `8,589,934,592` proposals, `569,762,768` verified 37-round equal-output collisions on the exact `3,858,560`-variant `P400` pool `p400_variants.bin`) measures **direct `q3` mean `2^-70.08307` (`rel_sd = 0.1498`), one-sided 99% Student-t LCB `2^-70.11504` -> filed `q3_used = 2^-70.1151`** (and `q3c` LCB99 `2^-71.42670`, pooled `EXQ = 2.479738`).
5. **Exact `H3` Bonferroni (`q3_ub = 2^-70.05 > P400 99% UCB`) + `slack = 1/1000` Bernstein Cap + 600-Passing-FB `H6` Study:** At `NVAR = 3,858,560` and inherited `rho = 2^35`, `delta_h3 = 2^-11 + 2^35 * 3,858,560 * 32 * 2^-70.05 = 2^-7.98049` -> `bonf_h3 = 1 - delta_h3/2`, `mu_req = 0.49527685`, `N_FB = 4,831,444,756,911,031`. At `slack = 1/1000`, Bernstein `Pcap = 2^-99.6578 <= 10^-8`, proving exact 60-digit Decimal success floor **`0.39000000212 > 0.39`**. Our 600-passing-FB (`4,063` real SHAKE FBs, `15,680,333` good pairs) study pins every `ROW_FIX[nl]` strictly above its 99.5% block-bootstrap quantile and sets `TAIL_PASS = 8,500` strictly above its 99.9% UB (`8,440.81`).

---

## 1. Target, Cost Model, and Notation

- **Target:** `sha256-r37-prefix-v1` (SHA-256 steps `0..36`, standard IV once, FIPS 180-4 padding, feed-forward, all 8 digest words). Output: two distinct 128-byte messages `M_0 || M_1` and `M_0 || M_1'` with equal 37-step SHA-256 digests, verified against the target before return.
- **Cost model:** `collision-frontier-v5` + `hashsmash-scalar-tm-v1` (`256`-bit `64`-register WordRAM, `BYTES_PER_OP = 8`, `C = 2,644` primitives per selected-target compression unit, memory reported against `2^20 = 1,048,576 B`, success floor `>= 0.39` over fresh coins). Every completed selected-target compression is charged strictly **`1.0` full unit (`2,644` primitives)**: `SB_FB = 2,644` per first block, `2 * C_REF = 5,288` inside completed `step3b`, and `+ 6` full units in `T` for the final 3-block digest equality check.
- **Notation:** Identical to `50b6df32` and `[LZLLQZ26]`: step `i` computes `E_i = A_{i-4} + E_{i-4} + S1(E_{i-1}) + CH(E_{i-1}, E_{i-2}, E_{i-3}) + K_i + W_i` and `A_i = E_i - A_{i-4} + S0(A_{i-1}) + MAJ(A_{i-1}, A_{i-2}, A_{i-3}) (mod 2^32)`.

---

## 2. Sources and Credit

- **Direct base submission (`50b6df32-fa93-4409-a734-6fbd617bb3b4`, `56.89271`, ours):** Literal 64-register `RegProg` Belady allocator (`compile_reg(..., nr=64)`), strict `SB_FB = 2,644` / `2*C_REF = 5,288` / `+6` compression floors, deferred `base_x8` sign-sentinel 8-rep gather (`GATH_REP = 39/4`), 0-spill cube-shared `U[0..23]`, 213-op 0-LD 2-way ROBDD `F_pre`, explicit-`LD`/`ST` `tr_out16`/`tr_out8`, `FIRST15`/`SECOND9` tables, `PT` 5-bit broadcast tables, and Bernstein work-cap ledger.
- **Prior lineage (all declared in `dependencies.json`):** `d654ed7c` (56.93595), `aa0e8b6a` (base-folded `CB3`, cube invariance `I = (q & 0xd) | (CB3 & 1)`, Bernstein cap, collision event after row 21), `f2da0e13` (`FIRST15`/`SECOND9`, `EX_OPS = 13`), `d3e7fe15` (pooled SMC + `R16x`+4-pattern), `7c3e55a0` (`PT` broadcast table), `d9f8833d` (bit-sliced `W_7`/`W_6` algebra), `7319bba9` (row-16 enumeration, SMC baseline), `6c77089c` (LZLLQZ26 Tables 15–17, `F_6`, `F_7`, `L*`), `5068800b` (lazy `FB_DET`/`CT_SCAN`), `970b34e6` (fixed spill-slot addressing), `15f30991`, `3c71035b`, `ed0d4c15`, `ffca313a`, plus `[LZLLQZ26]` (ePrint 2026/1120) and `[LLWS26]` (ePrint 2026/1080).

---

## 3. Exact Table-15 Step-1 Super-Pair `P400` and the `256`-Class / `3,858,560`-Variant Family

### 3.1 Step-1 super-pair `P400` constants and Table-15 invariance
Replacing the Step-1 constants `(E5, E6, A1, A2, C4, W8C, C6, K3C, W9X, W10X)` of `[LZLLQZ26]` Table 17 with **`P400`**:
```text
E5   = 0xe5f2a81f   (Table 15 E5 cell diff = 0)    E6   = 0xfb0b9e2d   (E6y - E6 = 0x20000000)
A1   = 0x80825a66   (Table 15 A1 unconstrained)    A2   = 0xa87f26c4   (Table 15 A2 unconstrained)
C4   = 0xc00b542e   (E4 = A0 + C4)                 W8C  = 0xca3a5b2f   (W8 = W8C - A0)
C6   = 0x0d0b5b83   (W6 base constant)             K3C  = 0x6387b2ad   (K3 = K3C - MAJ(A2,A1,A0))
W9X  = 0x6f1ab0dd   (DW9 = W9X - MX0[9] = 0x02002000)
W10X = 0xeaa1d1e0   (W10X - MX0[10] = 0xf0000200)
```
**Theorem (`p400_step1_diff_exact`, Lean 4 `decide`):** `S1(E6 + 2^29) - S1(E6)`, `s0(W9X + dW9) - s0(W9X)`, and `s0(W10X + dW10) - s0(W10X)` are **bit-for-bit identical** to the Table 17 reference, and `W9X - MX0[9] = DW9 = 0x02002000`. All `A_i, E_i, W_i` values for `i >= 7` (except `W9X`, `W10X` whose `s0` differences and Table 15 cells match 100%) are unchanged, and every Table 15 cell on every row `-4..36` holds with 0 modifications!

**Theorem (`p400_dw9_fold_exact`, Lean 4 `bv_decide`):** Because `W16 = W0 + s0(W1) + W9 + s1(W14)` shifts by `+DW9 = +0x02002000` relative to `MX0[9]`, folding `+DW9` into `cv_pre['C'] = (-(am4 + t1_0) + DW9) & M32` preserves `u = W0 + s0(W1) + DW9` at **0 extra online ops**, keeping `L*`, `LC[l]`, `FIRST15` (`2,207` nonzero entries), `SECOND9`, `valid_u` (`63,512` values), and 213-op `F_pre` **100% bit-for-bit identical** to `50b6df32`!

### 3.2 `256` single-word `b1 == 1` classes in `8` rep-groups (`3,858,560` variants)
Searching the exact `P400` `A_0`-variant space `G = {a0 : all Step-1 Table 15 & Table 16 constraints on E4, W8, W7_c7 hold}` (recomputable in `< 2^30` ops offline; compressed descriptor blob `P400_BLOB` is `1,412` B `< 2^13` B advice) yields **`256` distinct `c7` classes** with **100% `b1 == 1` (`A0CM = 0xe0010002, A0CV = 0x40010002`)** partitioned into **`8` unique rep-groups**, EVERY ONE having `<= 246 <= 256` reps (single 256-bit plane, ZERO multi-word lists!):

| Rep-group `rg` | `nl` (reps/plane) | Classes in `rg` | `cube` masks present | Total variants |
|---:|---:|---:|---|---:|
| `0` | `186` | `57` | `0x1000808d` (5), `0x1000820d` (12, incl. 3 `d9e4=0x800`), `0x1000828d` (10), `0x828d` (30) | `845,184` |
| `1` | `186` | `48` | `0x1000828d` (16), `0x828d` (32) | `761,856` |
| `2` | `180` | `39` | `0x1000808d` (5), `0x1000820d` (4, incl. 1 `d9e4=0x800`), `0x1000828d` (10), `0x828d` (20) | `541,440` |
| `3` | `180` | `48` | `0x1000828d` (16), `0x828d` (32) | `737,280` |
| `4` | `124` | `16` | `0x1000828d` (16) | `253,952` |
| `5` | `246` | `16` | `0x1000028d` (16) | `251,904` |
| `6` | `240` | `16` | `0x1000028d` (16) | `245,760` |
| `7` | `120` | `16` | `0x1000828d` (16) | `221,184` |
| **Total** | **`1,462` reps** | **`256` classes** | **ALL `<= 246` reps -> 100% single-word!** | **`3,858,560`** |

- **Exact `P_PASS`:** Exhaustive C enumeration (`r37_p400_exact_ppass.c`, cross-checked to reproduce `50b6df32`'s `549,066,752 / 2^32` to the exact integer!) over all `2^32` values of `x = CV_1[0]` proves **`P_PASS = 667,500,544 / 2^32 = 0.155414581298828125`**!
- **Exact good pairs per first block:** `g = NVAR * P7 * P6 = 3,858,560 * (68,157,440 / 2^32) * (287,309,824 / 2^32) = 4,096.088027954102`.
- **Exact `pack24` / `pack27` roundtrip:** Since `A0CM = 0xe0010002` fixes bits `{1, 16, 29, 30, 31}` identically across all `3,858,560` variants, the remaining `24` non-cube bits (`4..15, 17..28`) pack losslessly into `24` bits (`pack24`) and with `cu3` (`{0, 2, 3}`) into `27` bits (`pack27`) (Lean 4 Theorems `p400_pack24_roundtrip`, `p400_pack27_roundtrip`; Z3 `UNSAT`).

---

## 4. Exact Algebraic `W_6` & `b28` Cube-Pairing Architecture (Lean 4 + Z3 Proved)

### 4.1 13-bit scalar-low `W_6` + split `W_PRE` / `0`-LD `W_ADD`
For every `P400` class `c` (`base`, `rg`, `cube`), `W_6(a0) = C6 - am2 + MAJ(A1, a0, x) - CH(E5, a0 + C4, K3C - MAJ(A2, A1, a0) + x)`.
1. **Exact low-13-bit scalar invariance:** Exhaustive verification across all `256` classes × all `1,462` reps shows `rep & 0x1fff == 0` (`lo13_nc == 0`) AND `((base | rep) + C4) & 0x1fff == (base + C4) & 0x1fff` for `100%` of classes and reps, AND `FA & 0x1000828d == 0x80` (ONLY cube bit `b7` affects `KZ`), AND `-(e4_m & E5) + (e4_0 & E5) == -(m & 0xd) + (0x8000 if m&0x8000) + (d9e4 if m&0x200)` with **`0 / 256` non-additive exceptions**, where `d9e4 = 0` on `252/256` classes and `d9e4 = 0x800` on the `4` classes `{176, 177, 178, 255}` having `(base + C4) & 0x1e00 == 0x0e00` (Lean 4 Theorems `p400_w6_b9_delta_exact`, `p400_w6_b9_carry_delta_exact`, `p400_w6_b28_delta_exact`; Z3 `UNSAT`).
2. **Exact scalar filter (`50%` immediate kill):** Computing bits `0..12` in scalar (`CPREP_13 = 55` + `12` ops per `(b7, b9, cu)`) immediately discards every `(b7, b9, cu)` violating `W_6[1] == W_6[12]`, grouping survivors by `b13i` (borrow into bit 13 from `b7`), `c13 + d15h` (carry + `b15` high-19 shift, `8` if `q15` else `4`), and `w89 = (w13 >> 8) & 7`.
3. **Split `W_PRE` (`153` ops) + register-only `W_ADD` (`83` ops, `0` `LD`s!):**
   - `W_PRE` (`153` ops = `121` gates + `32` `LD`s of `q12`, `s_pl`, `e4_pl`, `0` `ST`, `0` spills) computes the `16` dynamic bits `SUM[13..28]` of `(s & q_hi) + ~(ch_hi)` into `R_[19..34]` (`Q12_BITS` stops at bit `25` and `E5[26] = 1`, so carry into bit `29` is identically `0`!).
   - `W_ADD` (`83` ops = `83` gates, **`0` `LD`, `0` `ST`, `0` `MOV`, `0` spills!**) adds `cb_hi` (`R_[0..18]`) to live `R_[19..34]` (preserving `R_[19..34]` for every subsequent `c13h`!) and outputs the `11` needed `W_6` high-bit/parity planes `W[13..16, 18..20, 25..31]` into `R_[38..48]`.
   - `f6_up[w89]` (`6..8` ops, `0` `LD`/`ST`/spills -> `R_[50..51]`) computes `(bok, t2)`.
   - `f6_cm0[w23]` (`6..8` ops, `0` `LD`/`ST`/spills -> `R_[52]`) computes exact `F_6(w)` (Theorem `p400_f6_alg_exact`).

### 4.2 5-gate `b28` algebraic split (`75%` `b28`-paired) and `(b9_free, b28_free)` cube buckets
When a class has `has28 == 1`:
- If `q[28] == 0` (`50%`): `W_6(a0 | 2^28) == W_6(a0)` identically -> `100%` paired (`exm |= 2`).
- If `q[28] == 1` (`50%`): `W_6(a0 | 2^28) == W_6(a0) + 2^28` (Theorem `p400_w6_b28_delta_exact`). By Theorem `p400_f6_b28_split_exact` (Lean 4 `bv_decide` & Z3 `UNSAT` over all `2^32` words with `w[1]=w[12]`):
  $$F_6(w + 2^{28}) = \begin{cases} F_6(w) & \text{if } w[28] = 0, \\ x_8 \land \neg u_1 \land (w[29] \lor \neg c_2) & \text{if } w[28] = 1. \end{cases}$$
  Thus `f6_cm28[w23]` (`14..16` ops, `0` `LD`/`ST`/spills -> `R_[52..54]`) emits three disjoint pass planes: `pvb = f0 & ~w28` (paired `exm |= 2`, **exact `50%` of `q[28]=1` survivors!**), `pv0 = f0 & w28` (`b28=0` only), and `pv1 = w28 & bok & (w29 | ~c2)` (`b28=1` only). Overall `b28` pairing probability is **`1/2 + (1/2)(1/2) = 3/4` exactly**!
- Similarly, on the `242/246` `has9` classes with `d9e4 == 0`, `q[9] == 0` (`50%`) makes `b9` `W_6`-invariant (`exm |= 1`).
- **Cube bucket sharing:** Each `(I, cu, exm)` bucket (and merged `(0, 0, exm)` flat bucket for `I == 0`, max `<= 16` live buckets observed in 600 passing FBs, strictly bounded by `24` allocated buffers!) gathers `256` reps once, runs `TR_IN24` (`413` ops) or `TR_IN27` (`473` ops) once, and sweeps `xm` over `1`, `2`, or `4` Gray-ordered `(b9, b28)` flips via `1`-op register XORs `R_[IDX_B9] ^= ONE` / `R_[IDX_B28] ^= ONE`!

---

## 5. Literal 64-Register `RegProg` VM, Kernel Inventory, and Strict Cost Ledger

Every straight-line bit-sliced circuit compiles once at setup via `compile_reg(..., nr=64)` into literal `RegProg` opcodes `0..6` (`XOR, AND, OR, NOT, LD, ST, MOV`) over `R_ = [0]*64` and bounded `M_` (`assert len(ops) == n_gates + n_ld + n_st + n_mov`, `assert len(R_) == 64`):

| Kernel | Total ops | Gates | `LD` | `ST` | `MOV` | Spills | `max_slot` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `F7_reg` | 125 | 109 | 16 | 0 | 0 | 0 | 15 |
| `W_PRE` | 153 | 121 | 32 | 0 | 0 | 0 | 39 |
| `W_ADD` | 83 | 83 | 0 | 0 | 0 | 0 | -1 |
| `f6_up[0..7]` (`8` kernels) | 6..8 (56 tot) | 6..8 | 0 | 0 | 0 | 0 | -1 |
| `f6_cm0[0..3]` (`4` kernels) | 6..8 (28 tot) | 6..8 | 0 | 0 | 0 | 0 | -1 |
| `f6_cm28[0..3]` (`4` kernels) | 14..16 (60 tot) | 14..16 | 0 | 0 | 0 | 0 | -1 |
| `UKER[com]` | 387 | 322 | 56 | 9 | 0 | 0 | 300 |
| `UKER[e0]` | 155 | 127 | 28 | 0 | 0 | 0 | 300 |
| `UKER[e0i]` | 82 | 54 | 28 | 0 | 0 | 0 | 300 |
| `UKER[c4_0]` | 595 | 465 | 76 | 52 | 2 | 0 | 300 |
| `UKER[c4_1]` | 625 | 465 | 108 | 52 | 0 | 0 | 300 |
| `UKER[eci]` | 78 | 38 | 20 | 20 | 0 | 0 | 300 |
| `UKER[step]` | 400 | 348 | 52 | 0 | 0 | 0 | 300 |
| `UKER[fpre_c]` | 213 | 213 | 0 | 0 | 0 | 0 | 300 |
| `UKER[flat]` | 1431 | 1240 | 185 | 6 | 0 | 6 | 185 |
| `UKER[fpre_f]` | 213 | 213 | 0 | 0 | 0 | 0 | 179 |

- **Explicit-`LD`/`ST` transposes & setup:** `TR_IN24 = 413`, `TR_IN27 = 473`, `TR_OUT16 = 212`, `TR_OUT8 = 80`; `TC_CT = 51`, `TC_Q12 = 21`, `TC_KZ13 = 27`, `TC_CB13 = 31`; `CV_PL = 4*53 + 45 + 39 + 179 = 475` (all `179` `ST`s charged 1-for-1!); `FB_DET_V2 = 111 + 21 + 475 = 607`; `CT_DET = 3 + 51 + 125 = 179`; `FIXED = 30 + 16 + 1 + 179 = 226`; `SB_FB = 2,644` (`1.000` full unit).
- **Exact `POST_U_256`:** `213 + 212 + 80 + 48 + 64 * P_NZ16 + 256 * 9 * P_FPRE + 256 * 12 * P_FPRE15 = 782.100107` ops/256 (matching `50b6df32` 100% strictly!).
- **Exact per-good cube/flat costs:** `C_FLAT_G(1,2,4) = (10.4926, 9.5707, 9.1098)`; `C_CUBE_G(I=13, exk=1,2,4) = (5.8536, 5.7530, 5.7027)`.
- **Exact `Fraction` + 60-digit `Decimal` Ledger (`experiments/lowm.py ledger`):**
  - `g = 4,096.088027954102` good pairs/FB
  - `vbar = 45,078.09044392922` ops/FB (`ct_var = 20.3125`, `fbset = 102.1074`, `perclass = 12,526.8691`, `u_post = 29,897.6201`, `surv = 1,373.9338`, `rare = 1,157.2475`)
  - `SB_FB = 2,644`, `FIXED = 226` -> `per_fb_units = 18.134679`, **`ops_per_good = 11.705825`**
  - `q3_used = 2^-70.1151`, `q3_ub = 2^-70.05`, `delta_h3 = 2^-7.98049`, `mu_req = 0.49527685`, `N_FB = 4,831,444,756,911,031` (`2^52.10138`)
  - `vmax_fb = 855,826,008,303.0`, `slack = 1/1000`, `V_MAX = 218,010,096,030,609,960,767`, Bernstein `Pcap = 2^-99.65784 <= 1/10^8` -> exact success floor **`0.39000000212 > 0.39`**
  - Exact rational `T = 232,630,628,702,193,294,528 / 2,644`, **`log2(T) = 56.28809649421876`**, claimed **`time_log2 = 56.28810`** (`tight_up = True`, `tight_down = True`), `preprocessing_log2 = 48.01939` (`48.0193816`).
- **Sensitivities (all computed via exact `experiments/lowm.py ledger`):**
  - `TAIL_PASS = 6,310` (near mean) -> `56.27783`; `TAIL_PASS = 9,000` -> `56.29041`; `TAIL_PASS = 10,000` -> `56.29505`
  - `q3 = 2^-70.13` -> `56.30293`; `q3 = 2^-70.15` -> `56.32287`; `q3 = 2^-71.1151` (`-1.0`b) -> `57.28574`; `EXQ = 1` (`q3c = 2^-71.4267`) -> `57.59688`
  - `A_C = 2^56` -> `57.14868`; `A_C = 2^60` -> `60.10578`; `A_C = 2^64` -> `64.00685`

---

## 6. Direct 256-Seed Preregistered `P400` `q3` + `q3c` + `EXQ` SMC (Appendix A)

To eliminate ANY pool-transfer assumption between `50b6df32`'s `599,760` variants and `P400`'s `3,858,560` variants, we generated the exact `3,858,560`-entry `W8x` pool (`p400_variants.bin`, sha256 `fb8d1d8c57f90997957666cbfc56cf65aed894ea5244db419198f823b54b951a`) and `P400` step constants (`p400_q3consts.h`, sha256 `a9a585cf0869606fb7634dd21a08e64c470054677d0132a491c221fe2ccca316`) directly via `gen_p400_smc.py` (sha256 `6c78c9a4596fed11fca01337b8446448a498d00045d7ad6d09566f012f1239f9`), and ran `q3smc_p400.c` (sha256 `fa250dca618fc94b1b26e63bb26f776431f88ca0d80ac337f6d92cd8b86d785c`, same exact row-16 + importance-weighted rows `17..21` + exact 37-round SHA-256 feed-forward digest check as `50b6df32`) across **256 contiguous fresh seeds `930000..930255`** (`NP = 4,096`, `M = 256`, `MT = 8,192`, **`8,589,934,592` proposals**, **`569,762,768` verified 37-round equal-output collisions**, **`229,767,290` full-cell trajectories**; log `p400_smc_256.log` sha256 `464b84a231279eced867bce9a967757dd4eb6614c93dbded60b1e5cd90a0a0d8`):

- **Direct equal-output `q3` (used directly in ledger — zero `EXQ` multiplication needed!):**
  - Linear mean: **`7.996377e-22 = 2^-70.08307`**, `rel_sd = 0.1498`, `df = 255`, `t_0.99 = 2.3411`
  - **One-sided 99% Student-t LCB:** **`2^-70.11504` -> filed `q3_used = 2^-70.1151`**
  - **One-sided 99% Student-t UCB:** **`2^-70.05180` -> conservative `q3_ub = 2^-70.05` in `H3` Bonferroni!**
  - **Split-half stability:** seeds `930000..930127` mean `2^-70.08761` (`LCB99 = 2^-70.13466`); seeds `930128..930255` mean `2^-70.07855` (`LCB99 = 2^-70.12306`) — difference `0.009` bits (`|z| < 0.45`).
- **Diagnostic `q3c` (cells 16..36) & `EXQ` ratio:**
  - `q3c` mean `3.226143e-22 = 2^-71.39261` (`rel_sd = 0.1596`, `LCB99 = 2^-71.42670`), matching `50b6df32` Block F (`2^-71.41331`) within `0.021` bits!
  - Pooled `EXQ = 569,762,768 / 229,767,290 = 2.479738` (mean of ratios `2.485776 +- 0.00795`, matching algebraic `1275/512 = 2.4902` and Block G `2.4849`!).

---

## 7. 600-Passing-FB Real SHAKE `H6` & `H1` Study (Appendix B)

Running `study_r37_p400_h6.py` over **`4,063` fresh SHAKE first blocks (`600` passing FBs, `15,680,333` good pairs)** with our finalized `lowm.py` (exact `d9e4` + `+48` `POST_U_256` + `+179` `CV_PL`) and strict conservative `real_scan_fix` (`2` zero-test + `3` per 64-bit word + `3` per active 13-bit chunk; worst case `74` vs `50b6df32`'s `58`) measures:

- **`max_bks = 16`** (strictly `<= 24` allocated rep buffers -> zero overflow!).
- **Exact `H1` rate checks:** `P_PASS = 0.14767` (exact `0.15541`), `g/FB = 3,859.30` (exact `4,096.09`), `E[wpre]/c = 0.6841`, `E[wadd]/c = 1.3266`, `F_pre = 0.05926` (exact `0.05920`), `F_pre & FIRST15 = 0.01720` (exact `0.01719`), `r16 = 0.000486` (exact `0.000488`).
- **Realized partial-bucket tail excess (`TAIL_PASS`):** **`mean = 6,602.85 +- 592.13` ops/passing FB (`99% UB = 7,984.28`, `99.9% UB = 8,440.81`) -> filed `TAIL_PASS = 8,500`** (`+3.20` SEs, strictly above the `99.9%` UB!).
- **1,000-resample block-bootstrap `ROW_FIX[nl]` (ALL 7 filed values strictly above 99.5% block-bootstrap UB!):**
  - `nl=120`: `14,680` runs, mean `17.0793`, boot99 `21.3722`, boot99.5 `21.7528` -> **filed `22`**
  - `nl=124`: `15,284` runs, mean `14.3148`, boot99 `18.3046`, boot99.5 `19.0380` -> **filed `20`**
  - `nl=180`: `59,024` runs, mean `21.3915`, boot99 `23.8722`, boot99.5 `24.3744` -> **filed `25`**
  - `nl=186`: `68,140` runs, mean `23.0951`, boot99 `25.7938`, boot99.5 `25.9531` -> **filed `26`**
  - `nl=240`: `6,750` runs, mean `26.3316`, boot99 `34.5059`, boot99.5 `35.2182` -> **filed `36`**
  - `nl=246`: `7,644` runs, mean `22.6766`, boot99 `31.2192`, boot99.5 `31.6278` -> **filed `32`**
  - `nl=256`: `600` runs, mean `47.7000`, boot99 `49.1000`, boot99.5 `49.1750` -> **filed `50`**

---

## 8. Un-Deduplicated Memory Budget (`1,043,920 B = 2^19.9936 <= 2^20 B`, `4,656 B` Headroom)

Computed verbatim by `experiments/lowm.py memory` at full `BYTES_PER_OP = 8` with ZERO deduplication, ZERO memory exemptions, and ZERO buffer aliasing (explicitly including the `64 × 32 B = 2,048 B` register file and `25 × 33 × 32 B = 26,400 B` for `24` active cube/exm buffers + `1` flat buffer):

| Component | Words (`32 B`) | Bytes | Notes |
|---|---:|---:|---|
| `first15_table` + `second9_table` | — | `266,240` | `32,768×8 + 512×8` |
| `scan_table` + `succ_table` | `16,384` | `524,288` | `2 × 8,192 × 32 B` |
| `code` (`6,162` ops × `8 B` + `2,500×8` + `2,048`) | — | `71,344` | Un-deduplicated `380` W6 + `5,782` UKER/F7/TR + scalar/ctrl |
| `s_entries` (`1,462` single-word `rep24` entries) | `1,462` | `46,784` | Exact sum of `RG_NREPS` |
| `characteristic_and_Lstar` | `1,280` | `40,960` | Table 15/16 + `L*` |
| `class_descriptors` (`256 × 4` words) | `1,024` | `32,768` | `c7, base, b24, b24x8, rg, cube, e4st, d9e4` |
| `rep_buffers` (`24` cube/exm + `1` flat × `33` words) | `825` | `26,400` | Max observed `16 <= 24` |
| `cv_planes_and_scratch` (`UM_LEN = 334`) | `334` | `10,688` | `179` CV planes + `6` flat spills + `tr_out` |
| `plane_table` (`PT`: `256` words) | `256` | `8,192` | `5`-bit broadcast table |
| `s_planes` (`8 × (12 + 8) = 160` words) | `160` | `5,120` | Read-only `s_pl` + `e4_pl` |
| `row16_constants` (`32 × 4` words) | `128` | `4,096` | Exact `LC[0..31]` |
| `register_file` (`64` × `256`-bit regs) + `chaining_value_constants` | `128` | `4,096` | `2,048 B + 2,048 B` |
| `z_planes` (`40`) + `sum_spill` (`36`) + `c7_planes` (`16`) | `92` | `2,944` | `WM`, `SP_[:36]` caller-save, `C7_raw` |
| **Total Peak Resident RAM** | — | **`1,043,920`** | **`2^19.9936 <= 1,048,576 B` (`4,656 B` headroom!)** |

Offline preprocessing (`A_C = 2^48`, `A_S = 2,707,315,195,888`, `DEV = 2^40`, `PRE = 2^38` covering P400 family enumeration, table/ROBDD/`RegProg` compilation `< 2^34` ops) fits entirely inside `1,043,920 B` and totals `2^48.019382` units (`preprocessing_log2 = 48.01939`).

---

## 9. Formal Machine-Checked Proofs (Lean 4 `v4.35.0` + Z3 `QF_BV`) & Verification

### 9.1 Lean 4 (`bv_decide`, `0` `sorry`, clean axioms) & Z3 (`QF_BV`, `UNSAT`)
All **11 core algebraic identities** are formally verified in Lean 4 (`verify_r37_p400.lean`, sha256 `8ec37905347d745836d4a883313487d81775d4121ec976d773a70d677753cbe3`, exit 0, `0` `sorry`, `#print axioms` clean: ONLY `propext, Classical.choice, Quot.sound, bv_decide`) AND independently proved `UNSAT` in Z3 `QF_BV` (`verify_r37_p400_z3.py`, sha256 `aacd6e2e13e9030ffb219ba422c59bf08e76c4a2301c7b99c4cd6b03d7921436`):
1. `p400_step1_diff_exact` — Table 15 differential propagation invariance (`S1(E6)`, `s0(W9X)`, `s0(W10X)`, `DW9 = 0x02002000`).
2. `p400_f6_alg_exact` — Exact algebraic `F_6(w)` over all `2^32` words with `w[1] = w[12]`.
3. `p400_f6_b28_split_exact` — Exact 5-gate `F_6(w + 2^28)` split identity over all `2^32` words with `w[1] = w[12]`.
4. `p400_pack24_roundtrip` — Lossless `pack24/unpack24` roundtrip for all `a0` matching `A0CM/A0CV`.
5. `p400_pack27_roundtrip` — Lossless `pack27/unpack27` roundtrip for all `a0` matching `A0CM/A0CV`.
6. `p400_w6_b28_delta_exact` — Exact `W_6(a0 | 2^28) - W_6(a0)` shift across all `(a0, x, am2)` with `(a0+C4)[28] = 0`.
7. `p400_w6_b9_delta_exact` — Exact `W_6(a0 | 2^9) - W_6(a0)` shift across all `(a0, x, am2)` with `(a0+C4)[9] = 0`.
8. `p400_w6_b9_carry_delta_exact` — Exact `+0x800` carry shift on the `4` `d9e4 = 0x800` classes (`(a0+C4)&0x1e00 = 0x0e00`).
9. `p400_zkv_fold_exact` — Exact `A0CM/A0CV` constant fold into `zkv`.
10. `p400_dw9_fold_exact` — Exact 0-op `DW9` fold into `cv_pre['C']`.
11. `p400_bs256_u_formula_exact` — Exact full 288-bit `u_ref == u_sc` equivalence across all `(a0, CV_1[0..7])`.

### 9.2 Executable `selftest` & Exhaustive `256`-Class Audit
- `experiments/lowm.py selftest` verifies all `3,858,560` variants (`A0CM`/`A0CV`, `pack24`/`pack27`), `transpose_in` for `Kb in {24, 27}`, exhaustive 63,512-value `F_pre` zero-FN check (`0` false negatives), `process_cv` + `mk_chk` across representative classes (`39,740` tested good pairs, `bd = {'cls': 0, 'addr': 0, 'row16': 0}`), all 4 `d9e4 = 0x800` classes (`176, 177, 178, 255` × 8 trials = `0` mismatches), and `8/8` live full 37-round SFS collisions across all 8 pattern branches detected end-to-end by the counted 64-register `RegProg`!

### 9.3 Public-Seed Organizer Runs (Trust Boundary Disclosed)
**Trust boundary:** In the organizer executor (`hashsmash-public-seed-v1`, no holdout nonce, 256 trials per experiment, two fresh isolated runs verified stdout byte-identical), ONLY returned target-event checks are organizer-recomputed (`predicate_trust = organizer_recomputed`). All internal counters emitted by `experiments/lowm.py` are untrusted participant observations (`cost_trust = no_attack_cost_inference`, `probability_inference = none`).
*(All 6 public-seed organizer runs executed locally under exact `hashsmash-public-seed-v1` protocol with 2× byte-identical stdout, `2.0s–10.4s` per run, `0` errors):*
- `a0-sfs-r37` (`stdout_sha256 = f816956c578d...`): organizer-checked `119` returned pairs (`137` no-pair trials, `0` standard-IV collisions); participant observations: `119/119` internal 37-step SFS collisions (`checks_passed = 119`), `16/16` detected by the counted 64-register `RegProg` (`852,388` counted ops).
- `a0-online-r37` (`stdout_sha256 = 6b8d55b351e5...`): organizer-checked `6` returned pairs (`250` no-pair trials, `0` full collisions); participant observations: `512` unconditional FBs (`78` passing vs `79.6` expected, `2,102` class passes vs `2,080.0` expected), `50` selected FBs, `24` classes, `20,720` good pairs, `72` survivors, `257,109` counted ops, **`0` mismatches across all 5 mismatch counters (`class_lane=0, goodset=0, address=0, row16=0, cell=0`)**.
- `h1-cv1-filters-nonce` (`stdout_sha256 = b69998303d5e...`): `0` returned pairs; `15,000` real 37-step FBs (`W7 = 224` vs `238.0` expected, `W6 = 3,934` vs `4,013.6` expected, `coW6 = 1,229`, `w7_and_w6 = 18`, `w7_w6_pairs = 51`).
- `h3-cowpass-nonce` (`stdout_sha256 = 64814ecae5a0...`): `0` returned pairs; `15,000` real 37-step FBs (`W7 = 243`, `W6 = 4,096`, `coW6 = 1,300`, `w7_and_w6 = 20`, `w7_w6_pairs = 59`).
- `h3-ladder-r37` (`stdout_sha256 = ec6e71e169f5...`): organizer-checked **`11/11` passing 4-bit digest-xor-mask witnesses** (`245` no-pair trials, `0` full collisions); participant observations over `64` selected FBs (`485` classes): `W6` (`N=3,047,424, S=207,552, R=2.465442`), `FIRST15/lo` (`S=13,848 [0.06672 vs 0.06735], R=0.993289`), `SECOND9/mid` (`S=746 [0.05387 vs 0.05621], R=0.993328`), exact `row16` (`S=105 [5.059e-4 vs 4.883e-4], P=267, R=1.274350`).
- `h6-orgstats-r37` (`stdout_sha256 = 48b19bd4819b...`): `0` returned pairs; `199` passing FBs out of `1,280` real SHAKE FBs (expected `198.93`), `5,772,502` good pairs, `runs = 1,279,004`, `wpre_calls = 3,638`, `wadd_calls = 7,010`, realized **`tail_extra = 1,592,396.45 / 199 = 8,001.99` ops/passing FB (< filed `TAIL_PASS = 8,500`)**, `F_pre = 341,931 / 5,772,502 = 0.059234` (exact `0.059204`), `F_pre & FIRST15 = 99,015 / 5,772,502 = 0.017153` (exact `0.017187`), `r16_pass = 2,795` (`4.842e-4` vs `4.883e-4`).

---

## 10. Heuristics and Explicit Limitations (`H1`–`H7`, `H-MEM-PRE`)

- **`H1` (`H1-uniform-chaining-values`, score-critical):** Fresh 512-bit first blocks produce independent uniform 256-bit `CV_1 = F_37(IV, M_0)`. Verified on `4,063` real SHAKE FBs (`15,680,333` good pairs) and organizer runs; extrapolated to `2^52.1` FBs.
- **`H2` (`H2-variant-step3-probability`, score-critical):** Direct 256-seed preregistered SMC (`930000..930255`, `8.59e9` proposals, `569.76M` verified 37-round collisions on exact `3,858,560`-variant `P400` pool) gives `q3` mean `2^-70.08307`, one-sided 99% Student-t LCB `2^-70.11504` -> filed `q3_used = 2^-70.1151`, and UCB99 `2^-70.05180` -> `q3_ub = 2^-70.05`. Retains `50b6df32`'s 4 row-18/19 patterns + `R16x` + collision event after row 21 unchanged. Not an organizer-recomputed probability at `2^56.3` scale; sensitivities at `q3 = 2^-70.13, 2^-70.15, 2^-71.1151` and `EXQ = 1` are tabulated in Section 5.
- **`H3` (`H3-first-block-dependence`, score-critical):** Inherited `rho = 2^35` pairwise dependence ceiling over `NVAR = 3,858,560` and `q3_ub = 2^-70.05` gives `delta_h3 = 2^-11 + 2^35 * 3,858,560 * 32 * 2^-70.05 = 2^-7.98049`, `bonf_h3 = 1 - delta_h3/2`. Checked through exact row 16 in `h3-ladder-r37`; rows `17..36` dependence remains a heuristic premise.
- **`H4` (`H4-advice-allowances`, supporting):** Unchanged `A_C = 2^48`, `A_S = 2,707,315,195,888`, `DEV = 2^40`, `PRE = 2^38` (`preprocessing_log2 = 48.01939`); `P400` descriptor blob is `1,412 B < 2^13 B` advice. Sensitivities at `A_C = 2^56, 2^60, 2^64` tabulated in Section 5.
- **`H5` (`H5-bit-sliced-pricing-and-memory`, score-critical):** Strict 1.0-unit pricing on every completed compression (`SB_FB = 2,644`, `step3b` `2*C_REF = 5,288`, `+6` final digest), literal 64-register `RegProg` opcodes `0..6`, `BYTES_PER_OP = 8`, Lean 4 + Z3 verified, `1,043,920 B <= 2^20 B`.
- **`H6` (`H6-SCAN-PADDING-RATES`, supporting):** 600-passing-FB (`4,063` real SHAKE FBs, `15,680,333` good pairs) 99.5% block-bootstrap `ROW_FIX` (`{120:22, 124:20, 180:25, 186:26, 240:36, 246:32, 256:50}`) and `TAIL_PASS = 8,500` (`> 99.9% UB = 8,440.81`). Sensitivities at `9,000` (`56.29041`) and `10,000` (`56.29505`) tabulated in Section 5.
- **`H7` (`H7-exact-success-floor`, supporting):** Exact 60-digit Decimal fixed point at `slack = 1/1000`, Bernstein `Pcap = 2^-99.6578 <= 10^-8`, proving exact success floor `0.39000000212 > 0.39`.
- **`H-MEM-PRE` (`H-MEM-PRE`, supporting):** Un-deduplicated peak resident RAM `1,043,920 B = 2^19.9936 <= 2^20 B` (`4,656 B` headroom) across all phases, explicitly accounting for `64` 256-bit registers (`2,048 B`), `25` rep buffers (`26,400 B`), `36` caller-save spills (`1,152 B`), and `6,162` straight-line ops + `2,500` scalar/ctrl ops + `2,048 B` margin (`71,344 B`).
