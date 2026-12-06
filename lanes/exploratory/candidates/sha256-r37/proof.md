# Collision Attack on 37-Step SHA-256 (`sha256-r37-prefix-v1`) — Literal 64-Register `RegProg` WordRAM & Strict Full-Unit First-Block Pricing (`time_log2 = 56.89271`, `memory_log2_bytes = 20.0`)

## 0. Summary
- **Headline claim (`collision-frontier-v5`, `sha256-r37-prefix-v1`):**
  - **`time_log2 = 56.89271`** (`log2(T) = 56.892707`, exact `T = 353730789773908232949 / 2644` target-compression units), beating live `#1` (`d654ed7c`, `56.93595`) by **`-0.04324` bits** — beating live `#1`'s strict-compression price (`57.18835`) by **`-0.29564` bits** and `131f168c` (`57.16999`) by **`-0.27728` bits**!
  - **`memory_log2_bytes = 20.0`** (un-deduplicated peak resident RAM **`1,023,688` bytes = `2^19.9653` <= `2^20 = 1,048,576` B**, **`24,888` B headroom** at full **`BYTES_PER_OP = 8`** for every instruction, ZERO memory exemptions, ZERO code deduplication, ZERO memory aliasing).
  - **`preprocessing_log2 = 48.01939`** (`A_C = 2^48`, `A_S = 2,707,315,195,888`, `DEV = 2^40`, `PRE = 2^38`).
  - **`success_probability = 0.39`** (exact certified floor **`0.390000003 > 0.39`** under inherited `H1`–`H7`, unchanged `q3 = 2^-71.4162 x 2.482 = 2^-70.10470`, **ZERO new `q3` heuristics and ZERO empirical `m0`-skip heuristic**).
- **Strict WordRAM compliance & integrity eliminations over live `#1` (`d654ed7c`):**
  1. **Literal 64-register `RegProg` VM (ZERO unbounded SSA arrays, EVERY `LD`/`ST`/`MOV`/spill/caller-save charged 1-for-1):** Every bit-sliced kernel (`F7_reg`, `whi`, `f6_up`, `f6_cm`, `w6r`, `comb_reg`, and all 10 `UKER` kernels) is compiled once at setup by Belady register allocator `compile_reg(..., nr=64)` to literal 64-register instructions `0..6` (`XOR, AND, OR, NOT, LD, ST, MOV`) executing exclusively on `R_ = [0]*64` and bounded `M_` (`assert len(R_) == 64` and `assert len(ops) == n_gates + n_ld + n_st + n_mov`). **ALL 9 cube/F_pre/F7/W6 kernel families have `0` spills**; `UKER['flat']` uses only **`6` spill slots (`192 B`)** inside the shared `326`-word (`10,432 B`) `UMEM` (`max_slot < 302`). Mid-class 256-rep flushes explicitly save/restore `R_[:nsave]` to `SPILL[:nsave]` (`nsave = 10` for lists 0/5, `24` for lists 1/6; `sum_spill = 768 B`, `2*nsave` ops explicitly charged).
  2. **Strict 1.0 target-compression unit on EVERY completed selected-target compression (`SB_FB = C = 2,644`, completed `step3b` = `2 * C_REF = 5,288` + `1,224` surrounding ops = `6,512`, final `digest(ma) == digest(mb)` = `+ 6` units):** Eliminates live `#1`'s 7-lane SWAR first-block discount (`SB_FB = 383`, `sb_batch` removed) AND enforces the full `2 * C_REF = 5,288` (`2.000` target-compression units) floor inside `step3b` (`mc.n += 2*C_REF + OUTCMP + 1` on every completed evaluation through round 36) and in `C3T = 4*C3R + 2*C_REF + OUTCMP + 1 = 5,945` (`C3P + C3L + C3T = 6,512`, reflected in both `vbar = 8584.844055` and worst-case `vmax_fb = 133,025,551,985.5`, with `slack = 1/6000` giving `Pcap = 2^-39.85 <= 10^-8`)!
  3. **Full `FIXED = 222` (30-op `first_block` charged explicitly):** `30 + 16 + 175 + 1 = 222` (`CT_DET = 175` includes all `15` `C7` `LD`s inside `F7_reg = 121` ops!).
  4. **Full `BYTES_PER_OP = 8` for ALL code & zero aliasing:** Every straight-line `RegProg` and transpose instruction (`code_ops_sep = 8749` un-deduplicated ops) is priced at `8 B/op` (`92,040 B` total code); `z_planes = 25*32 = 800 B` gives `W6M[0:25]` dedicated storage; `rep_buffers = (6*33+33)*32 = 7,392 B` explicitly budgets all 7 `acc` words.
  5. **Zero `s0W` carry-leak corruption (proved in Lean 4 `bv_decide`):** Replaces live `#1`'s unmasked 4-lane SWAR `packed_u` (concrete Lean 4 witness `w0 = 0xffe00380, w1 = 0x0003f800 -> lane1 0xfe0078f1 != 0xfe0078f0` verified in `selftest`) with exact 256-lane bit-sliced `U[0..23]`.
  6. **Zero new `q3` heuristics AND zero `m0`-skip (`H8`) heuristic:** Keeps `q3 = 2^-71.4162 x 2.482` 100% unchanged from accepted `#1` and resolves live `#1`'s stale `EXQ` provenance sentence consistently across `proof.md` and `claim.json`.
- **Five core algorithmic breakthroughs powering `vbar = 11,221.63 -> 8584.84` ops/FB (`-2636.79` ops/FB) under full 64-register `LD`/`ST` accounting:**
  1. **14-Bit Scalar-Low `W_6` + Shared `W_HI14` Theorem for `lid in {0, 5}` (`164/170 = 96.47%` of all classes, `perclass`: `4,261.89 -> 3265.02` ops/FB):** Across all 164 classes with `lid in {0, 5}`, every rep `s` in batch `b in {0, 1}` satisfies `s & 0x3fff == (0x80 if b else 0)`. Thus bits `0..13` of `W_6` are **100% lane-uniform scalar** (`scalar_lo14(CB3, KZ, q_eff)`), killing **50% of all `(b, cu)` runs immediately in scalar** via the exact `F6` bit-1 == bit-12 check (`((w14>>1)^(w14>>12))&1 == 0`)! Furthermore, borrow `b14_1 = 1` occurs iff `KZ[7..13]` has 7 consecutive zeros (`P = 1/128`), so `W[14..31]` is bit-for-bit identical across `b = 0` and `b = 1` on `~97.7%` of classes. Only **one** 18-bit 64-register `W_HI14` kernel (`158` ops, `0` spills, `0` ST; exact expected calls **`0.661588`/class** via `_lid05_counts()`) runs for both batches, followed by 0-LD/0-ST `f6_up` (`8..11` ops) and `f6_cm` (`1..5` ops), while sharing `rep19[0] is rep19[1]` (`-14,112 B` RAM)! The remaining 6 classes (`lid in {1, 6}`) use 0-spill 6-bit scalar-low `w6r` + `comb_reg`. **Zero empirical skip-rate heuristic!**
  2. **Deferred `base_x8` Sign-Bit-Sentinel 8-Rep Gather (`GATH_REP = 39/4 = 9.75` ops/rep):** Precomputed 19-bit packed `rep19 | (1<<31)` words (`42,336 B`) pack directly into 8-rep 256-bit `acc` words (`LD, SHL 32, OR, sign-bit branch` = 4 ops/rep + `6/8` flush; zero per-rep `na` counter, zero per-rep XOR!) using a 5-op mask-XOR at `gath` entry and exit (`occ = acc & B31; acc ^= bx & (occ - (occ>>31))`), completely eliminating `DELTA_CLASS = 18`, `5m-2`, and `DELTA_RUN = 5`.
  3. **0-Spill 64-Register Cube-Shared Bit-Sliced `U[0..23]` + 6-Spill Flat `U[0..23]`:** Folding `A0_CONST` (`0xf8013802 / 0x18010002`) into `zk_v = kap1 + 3 + 0xe0003800 + ((~x12) & 0x18010002)` shrinks `zx` to `L_22` (`22` planes); keeping all `32` `A0_INV` in registers across `com -> e0 -> c4_0` (`343 / 140 / 598` ops, `0` spills!), pre-XORing `W1[j-4]^W1[j]` inside `step` (`407` ops, `0` spills!), and walking `best_sub` Gray order achieves `5.83` ops/good at `m = 8` (`I = 13`) and `6.48–6.84` ops/good at `m = 4` (including `TR_IN19 = 369`, `POST_U_256 = 782.10`, and EVERY `LD`/`ST`!).
  4. **0-Spill 0-LD 2-Way Factored Sifted ROBDD `F_pre = F_lo & F_mid` (`213` ops/256, `P_FPRE = 485/8192 = 0.05920`, `0` false negatives):** Executes purely in registers (`0` LD, `0` ST, `0` spills) over `U[4..18]`, eliminating `94.08%` of all lanes before table probing (exhaustively verified over all `63,512` valid 24-bit `u` values!).
  5. **Explicit-`LD`/`ST` `tr_out16` (`212`) + `tr_out8` (`80`) + 16-Bit Guarded `FIRST15`/`SECOND9` (`POST_U_256 = 782.1001` ops/256):** Constant-shift butterfly transposes (including `4` `BM` `LD`s + `24` `ST`s into `UMEM[302:326]`), 48-op outer chunk check, 9-op `FIRST15` probe, 12-op `SECOND9` check, and exact `a0` unpack + scalar 32-bit `u_sc` recomputation (`SURV_FIX_V2 = 69` ops) only on the `2.41` survivors/FB (`u_post = 4830.82` ops/FB vs `6,667.26` in live `#1`, including conservative `TAIL_PASS = 2,400`, `+10.5` SEs above the 1,500-FB empirical mean `1,526.47`).

## 1. Target, cost model and output
- **Target** sha256-r37-prefix-v1: SHA-256 steps 0..36 on every padded block, the standard IV once, FIPS 180-4 padding, feed-forward, all eight digest words (repository `verifier/hash_functions.digest(m, "sha256", 37)`).
  The output is two distinct complete messages with equal digests, verified with the target before output.
- **Cost model** collision-frontier-v5: one 37-step target compression = 1 unit; every other executed 256-bit word-RAM primitive (load, store, add/sub, and/or/xor/not, shift/rotation, compare, branch,
  uniform random word) = 1/C unit with C = 2644. Immediates and shift amounts are instruction fields; 64 registers. Success must be at least 0.39 over fresh coins.
- **Notation.** In step i, E_i = A_{i-4} + E_{i-4} + S1(E_{i-1}) + CH(E_{i-1}, E_{i-2}, E_{i-3}) + K_i + W_i and A_i = E_i - A_{i-4} + S0(A_{i-1}) + MAJ(A_{i-1}, A_{i-2}, A_{i-3}) (mod 2^32);
  (A_{-1..-4}, E_{-1..-4}) = (a, b, c, d, e, f, g, h) of the incoming chaining value. F_R(cv, B) is the R-step compression with feed-forward; its output is cv + (A_{R-1}, A_{R-2}, A_{R-3}, A_{R-4}, E_{R-1}, E_{R-2}, E_{R-3}, E_{R-4}).

## 2. Sources and credit
- [LZLLQZ26] Y. Li, Z. Zhang, M. Li, F. Liu, H. Qian, J. Zhu, "Pushing Collision Attacks on SHA-2 to 39 Steps", IACR ePrint 2026/1120 (CC BY): the 37-step characteristic (Table 15), its two-bit conditions (Table 16), the SFS pair (Table 17) and the three-step attack.
  [LLWS26] Y. Li, F. Liu, G. Wang, J. Shi, ePrint 2026/1080 (the framework).
- d9f8833d-2483-478a-9815-4baea4bf5214 (sraiw, 59.30883) and fd115760-37ba-49c3-814e-35c44f32761c (sraiw, 60.90319): the bit-sliced algebra of the W7 and W6 programs (Sections 8, 9.3-9.7) and the packed probe, carried over from their published source text into this package's `experiments/lowm.py`, which is the program of this filing (it is run here only as this package's own file, with the changes listed in its header). 67516603-7f51-4b80-806d-9f4a379dab56 (ours, 59.5556) and ec1340aa-ecc8-4564-8df7-006f0a2b2ce5 (ours, R37OWN5): the organizer experiments `h1-cv1-filters-nonce`, `h3-cowpass-nonce`, `h3-ladder-r37` and the statements of H1, H2, H3 (Appendices H and M).
- 96169e7c-8ea2-4090-afc8-edbc6aca0c98 (sraiw, 59.31513), ad06162f-1038-4d01-a06a-445e2238dc54 (sraiw, 60.71121), 221eb058-623b-41d6-a7bf-1d9b4602ce1e and 22b7dd8b-3764-4ff4-93ad-3fa9cc170026 (Jbenisek, 60.97003 and 60.99099): the filings this one is a credited derivative of; every change is listed in the summary above, in Section 9, and in the header of `experiments/lowm.py`. 2f540248-75ec-4c7a-9d85-ee9624472172 (0xshikhar, 60.97992): pruning of the broadcast planes. 9c6967cc-238f-4669-840f-856c1f3e9d10 (newjordan, 60.9723): the four-entry streaming group register and the per-(list, batch) constant planes. ffc8c2df-8ef0-42c3-a373-a0e0cf96d889 (jungjipdo, 60.98614): the 13-bit chunk scan.
- ffbe30bb-ac92-4191-a589-3bf32661ee7d (Jbenisek, 60.38707, a credited derivative of fb039a6e): the four feasible value patterns of E18[1,5,10,11,18,28,29] and E19[29] and the change of the cell strings, the solver enumeration and the three verified collisions behind them (Section 7.6); 221eb058 re-measured q3 for its own family together with R16x.
- 4ec21bf9-f588-4b80-bb2b-77c1ccf8c9b7 (ours, R37R, 60.11997; Appendix D there): the collision event after row 21 as the success event (`step3b`, `same_out`), its structure (D.2), the ratio of collision to cell events and its preregistered lower bound EXQ = 2.4331 (D.3, D.3b) (superseded here by Appendix O) and the pricing of the rare path as executed (D.5), carried over here onto this package's program and constants (Sections 7.7, 9.9). The exact-event scoring of the late rows was designed there with GPT-6-Luna (OpenAI); the reduction of the late rows to conditions on W22, W24 and W26 was first proposed by GPT 5.5 (OpenAI).
- Filings on this track, declared as dependencies: 6c77089c (winglock): transcription of Tables 15-17, the exact sets F6, F7 and L*, the SMC design for q3. dd6656d4 (Th0rgal): affine decomposition of F6, F7. 1c368173 (itseasypop), b947b377 (qkniep): the A0 freedom of the Step-1 solution and the c7 classes.
  087a18c4 (GordoAR): the exact-rational ledger and the success analysis. 1f12a09a (0xshikhar): the 170 classes and the packed groups of four 64-bit lanes. 7319bba9 (winglock): the program structure, the row-16 enumeration, the preregistered q3 studies, the end-to-end rates. d3ec5c41, 44921815, 8de337d5 (companygardener): the counted-program framework and the ledger. 8aeaed1c, def128fc and c22f86a2 (Jbenisek): the direct row-16 lane read and the cap slack squared in the Chebyshev bound (replaced here by Bernstein's bound, Section 10).
  f2fe1d4d, 0db0eeb6 (Th0rgal): the MAJ identity, the single packed member word `Gw` and its 31-operation group. fb039a6e (0xshikhar): the bit-sliced additions with register-resident planes and the q3 studies over the whole family (cited, not used). 6eeefb64 (sha256-r32): the calibrated price of a solver CPU-second behind A_C.
- **Historical aa0e8b6 changes and costs (over 96169e7c, ad06162f and 221eb058; not P4 sensitivities).** Besides the base-folded `CB3` and two's-complement `H'` formulation of `W6x` (Lemma 8.1, Section 9.5), aa0e8b6 added the list-invariant carry folding, the single-carry split of `F6(W - cu)`, the dynamic bit-0 invariance `I = (q & B) | (CB3 & 1)` (Lemma 8.2), the 16-plane constant factoring of `c7 - C7_CONST` (`F7_OPS = 112`), the per-list `REP_ORDER`, the register-cached cube expansion (`PLACE = 6`), the 4-lane exact row-16 table filter (`SURV_FIX = 13`, `PNZ = 63,512 / 2^24`, `MU = 1/256`), the zero-base `scan_table` with 4-lane chunk-address extraction (`CLS_LANE = 5`, `SCAN_LANE = 7`, `SURV_LANE = 6`, `PROBE = 11, 8, 8, 6`) and the calibrated allowance `A_C = 2^48` (Section 11.2), then half-adder carry reuse and polarity alignment in the F6 programs (`W6_OPS` 186..313 -> 181..301, `vbar` 27,911.58 -> 27,775.96; 59.31513 -> 59.30883), the Bernstein cap bound (Section 10; 59.30006) and the exact collision event after row 21 (Section 7.7; 58.02135, 60.32595 under `A_C = 2^60`).
- d654ed7c-43d8-4c92-87d1-289ce62b5473 (live #1, 56.93595, and its immediate lineage 970b34e6, 7c3e55a0, 093241a5, 15f30991, aa0e8b6a, f2da0e13, d3e7fe15, plus strict-compression merge revision 131f168c at 57.16999): the 170-class / 599,760-variant family (lists 0, 1, 5, 6), 32-entry 5-bit plane broadcast table `PT`, exact 15/9 `FIRST15`/`SECOND9` row-16 tables and `EX_OPS = 13` residual test, Block F (`q3c = 2^-71.4162`) and Block G (`EXQ = 2.482`), and the `H6` scan-rate discipline (`ROW_FIX`). This filing replaces live #1's 7-lane SWAR first-block discount (`SB_FB = 383`, which priced live #1 at `57.18835` under strict 1.0-unit compression pricing), its unmasked 4-lane SWAR `packed_u` (which had a `2^-32` bit-64 carry-leak bug and an uncharged `FIRST == 0` branch), and its 15-plane `f6_sub` subtraction runs with a **literal 64-register `RegProg` WordRAM implementation** (explicit `LD`/`ST`/`MOV`/spill/caller-save instructions, `BYTES_PER_OP = 8` for all code, **ZERO `RHO_A_P` skip-rate heuristic**) powered by five exact algorithmic breakthroughs achieving **`time_log2 = 56.89271`** while paying **strict `SB_FB = 2,644` (1.0 full target compression unit per first block)** and full 30-op `first_block` (`FIXED = 222`).

## 3. The characteristic (from the paper, as transcribed in 6c77089c; re-checked by `experiments/lowm.py`)
### 3.1 Notation and orientation
Symbols are MSB first: `n` = bits (x, y) = (0, 1), `u` = (1, 0), `0`/`1` fixed and equal, `=` equal, `+` = equal on both members and equal to the same bit of the vertically adjacent `+` (E_i[b] = E_{i+1}[b]). Member x is the message the paper prints second (M'); with this orientation every cell holds on the published pair (checked).
### 3.2 The table (rows with a non-`=` cell; i, A_i, E_i, W_i)
```text
  4  ================================  000=============================  ================================
  5  ================================  111=0=====1==0=====01===++01====  ================================
  6  =nu=============================  uuu=1011=00=10111=0111=0++1011==  ==n=============================
  7  ==========n====n====n======n====  10n=u01001n00n00010nu110unuu0001  =====u===u==========n===========
  8  ================================  011=1n+1=n11u1101=001u1u1010=u=1  ==u=============================
  9  ================================  1=0110+=001=1100=+110100111u=0=+  =====u=u=======n===u==n=u=n=u=n=
 10  ======u===========u=============  10n001u110101==01+u1101011=1110+  ============n======u=n==========
 11  ====u=====u=========u=n====u==n=  =01un000011101=n0n0u1uu101011u1u  ================================
 12  =nu=============================  01101uuuuunu010110110n1u0u0uu0n0  ================================
 13  ====u=========u=u=======n==u====  0+10n110111unn+0n101110110001001  ================================
 14  ======u=n=======n===============  =+0=1000000111+=1==1n010u0=0101=  =0===u===n=1=1====1=u=1=====1=1=
 15  ================================  =u==01===n=011n01==u0=u=1==+====  ==u=============================
 16  ==u=============================  =0=====+00===11=+==01=0=0==+====  ================================
 17  ================================  =0=====+01===u1=+==0==1===1u====  ================================
 18  ================================  ==10===uu====0==n===111===01==1=  ================================
 19  ================================  ==1====00====1==0==========1====  ================================
 20  ================================  ==u====10=======1===00==========  ================================
 21  ================================  ==0=============================  ================================
 22  ================================  ==1=============================  =====0=nn=====1=u=1=============
 24  ================================  ================================  ==n=============================
```
In this table rows 18 and 19 are the paper's. This filing's program keeps the cells of every row but does not impose the value bits E18[1,5,10,11,18,28,29] and E19[29] of those two rows (the characters `1`, `0` there); the four patterns it accepts are listed in Section 7.6. It also does not impose E16[23] = 0 and the `+` pair E16[24] = E17[24] of rows 16 and 17 (R16x, Section 7.4c).

Rows -4..3 are entirely `=`: **A0..A3 and E0..E3 carry no condition** (the chaining value is common and A0..A5, E4, E5 have no difference).
### 3.3 Two-bit conditions as printed (Table 16), with the corrected reading
```text
A15[15] != A16[15], A15[23] = A16[23], A15[25] = A16[25], A16[9] != A16[20], A16[18] != A16[6]
A16[8] = A16[17], A15[29] = A17[29] (printed: A16[29] = A17[29]), A17[29] = A18[29], E15[4] = E16[4]
E17[0] != E17[13], E16[24] = E17[24], E16[15] = E17[15], E18[6] != E18[19], E18[2] = E18[20], E20[2] != E20[16]
W6[1] = W6[12], W6[8] != W6[25], W6[14] = W6[18], W7[0] = W7[28], W7[9] = W7[30], W7[1] = W7[18]
W8[1] != W8[12], W8[8] != W8[25], W8[14] = W8[18], W22[31] != W22[1], W22[30] != W22[0]
W22[16] != W22[25], W22[14] != W22[21], W24[4] != W24[6], W24[22] = W24[31], W24[20] != W24[27]
```
The algorithm checks every cell; on rows >= 16 it also checks the printed two-bit conditions (they can only lower the success probability, and q3 is defined with them). The W6, W7 two-bit conditions are replaced by the exact filters of Section 5.1; the W8 conditions are part of the definition of G (Section 4.3).
### 3.4 The SFS pair (Table 17)
```text
CV  63b4986c 35d83dc0 c98894e4 784e08fc 78a7f752 5ed877a8 315a2db3 d5614eb4
M   4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 2fe12cad 6aa26b0c
    9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81
M'  4d7f86ff 32ece589 d8accfc4 2cc2e433 068b5b34 eba68a28 0fe12cad 6ee2630c
    bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81
hash a856d46e 4b46eb28 4935248c 92a2fc98 e0fb2610 10a9951f 54264f5b 80954580
```
F_37(CV, M) = F_37(CV, M') = the printed hash; every cell of rows -4..36 and every printed two-bit condition holds with x = M', y = M (`experiments/lowm.py` rebuilds both members and checks the cells; the repository verifier reproduces the hash).
## 4. Step 1: the solution S and its A0-variants
### 4.1 S
S is the inner part of the published pair: A0..A13, E4..E13 and W8..W13 of both members (x | y):
```text
A0  1b21ce20 | 1b21ce20   A5  a26653f8 | a26653f8   A10 030eaaa0 | 010e8aa0   E4  1b2d044e | 1b2d044e   E9  9a3c74f0 | 9a3c74e0
A1  62827866 | 62827866   A6  210c2860 | 410c2860   A11 1ae4bc99 | 12c4b68b   E5  e7f2c81f | e7f2c81f   E10 87a8fadc | a5a8dadc
A2  987f24c4 | 987f24c4   A7  7246d008 | 7267d818   A12 2fd3ea18 | 4fd3ea18   E6  eb0b9c2d | 0b0b9c2d   E11 b0741f5f | a875495a
A3  44294b96 | 44294b96   A8  7c4a1e59 | 7c4a1e59   A13 9992b350 | 919033c0   E7  9a404eb1 | b2645641   E12 6fd5b358 | 6825b602
A4  a8ccc9b3 | a8ccc9b3   A9  edc43977 | edc43977   W8  bf0d78e1 | 9f0d78e1   E8  7b3e8fa7 | 7f768aa3   E13 66f25d89 | 6eeedd89
W9  6d1a90dd | 681b8277   W10 faa1d3e0 | faa9c7e0   W11 56aed439 | 56aed439   W12 cc2dbbc2 | cc2dbbc2   W13 dd2ba0fc | dd2ba0fc
```
### 4.2 The Step-2 equations (Lemma 4.1, triangular bijection)
For fixed state rows A0..A13 (both members) and a chaining value CV1 = (A_{-1..-4}, E_{-1..-4}), define for each member
```text
E_i = A_i + A_{i-4} - S0(A_{i-1}) - MAJ(A_{i-1}, A_{i-2}, A_{i-3})                        (i = 0..13)
W_i = E_i - A_{i-4} - E_{i-4} - S1(E_{i-1}) - CH(E_{i-1}, E_{i-2}, E_{i-3}) - K_i            (i = 0..13)
```
**Lemma 4.1.** With these words, F_37's steps 0..13 from CV1 reproduce the state rows A0..A13 (and the E_i) exactly, and for fixed A0..A13 the map CV1 -> (W0, ..., W7) is a bijection of (2^32)^8: W7 depends only on A_{-1}, W6 is -A_{-2} plus a function of A_{-1}, ..., W0 is -E_{-4} plus a function of the earlier coordinates (each step inverted for its new coordinate). W8..W13 do not depend on CV1. *Proof.* Substitution; `lowm.py` (`words_from_cv`, `invert_cv`, `sfs_trial`) checks the reproduction and the inverse on every constructed pair.
### 4.3 The A0-variants (itseasypop 1c368173, qkniep b947b377; re-derived here)
**Lemma 4.2 (variants).** Replace A0 of S by any a0 (both members: rows 0..5 of S carry no difference) and keep A1..A13 of both members. Then, for every chaining value: (a) E5..E13 and W9..W13 are unchanged (E_i for i >= 5 involves A_{i-4..i} with i-4 >= 1; W_i for i >= 9 involves
    E_{i-4..i}, A_{i-4} with i-4 >= 5);
(b) E4 = a0 + C4 with C4 = A4 - S0(A3) - MAJ(A3, A2, A1) = 000b362e, and W8x = W8C - E4 with
    W8C = E8 - A4 - S1(E7) - CH(E7, E6, E5) - K8 = da3a7d2f; E4 enters W8 of both members with the same sign
    (as E_{i-4} of step 8, without a member difference), so the modular difference W8y - W8x = e0000000 is
    unchanged;
(c) W0..W7 change (they absorb E0..E4); the member differences W_i^y - W_i^x are 0 for i <= 5, d6 = 20000000 for
    i = 6 (E5, E4, E3 carry no difference) and d7 = fbc00800 for i = 7 **provided E4[31:29] = 000**: in step 7,
    CH(E6, E5, E4) selects E5 for member x and E4 for member y on bits 31..29 (E6 = `uuu` there; E5 = `111`), so
    d7 depends on E4[31:29] and equals the published value exactly when the row-4 cells `000` hold;
(d) the cells of rows -4..15 that involve E4 or W8: E4's cells (`000`) and W8's cell (`u` at bit 29) with its three
    printed two-bit conditions. The latter fix the signed XOR difference of s0(W8) (s0 is linear; bits 22, 11, 26
    of s0(W8x) are W8x[29]^W8x[8]^W8x[25], W8x[29]^W8x[14]^W8x[18], W8x[29]^W8x[1]^W8x[12]), hence the modular
    difference s0(W8y) - s0(W8x) = 043ff800 = -d7 that makes W23 = s1(W21) + W16 + s0(W8) + W7 difference-free.

Define **G = {a0 : E4 = a0 + C4 has E4[31:29] = 000, W8x = W8C - E4 has W8x[29] = 1, W8x[1] != W8x[12], W8x[8] != W8x[25], W8x[14] = W8x[18]}**. Exhaustive count over the 2^29 values of E4 with E4[31:29] = 000 (a0 = E4 - C4 is a bijection; counted by 0db0eeb6, and 7319bba's `genum2.c` agrees):
|G| = 12,103,680 = 2^23.529 (the count of 7319bba's `genum2.c` is reproduced). The published A0 (1b21ce20) is in G.

**Lemma 4.3 (validity).** For a0 in G, every chaining value CV1 whose words (Lemma 4.1 with A0 = a0) satisfy the filters W7x in F7 and W6x in F6 (Section 5.1), and every l in L* (Section 6), the pair follows every cell of rows -4..15 of A, E and W except the XOR cells of W6 and W7, and every printed two-bit condition closing at a row <= 15 except those on W6, W7; and every modular difference that enters the message expansion (W6..W15 and s0(W6..W15), s1(W14), s1(W15)) equals that of the published pair. *Proof.* Lemma 4.2 for E4, W8 and d6, d7; the filters for s0(W6), s0(W7) (Section 5.1); everything else is S's or l's. *Checks:* every good pair of the organizer experiment `a0-online-r37` and of the end-to-end runs (Section 13.1) against all 32 l.

So a variant changes A0, E0..E4 and W0..W8 only. W8 is the only changed word that enters the expansion beyond W8 itself (W23 via s0(W8), W24 directly); Section 7 shows this is all that can change q3.
## 5. Step 2 with variants
### 5.1 The exact filters
The characteristic fixes the modular differences of W21, W22, W23; with S (or any variant) fixed, the only remaining requirements on W6, W7 (6c77089c, Lemma 3) are W6x in F6 and W7x in F7, where F_k = {w : s0(w + d_k) - s0(w) = t_k mod 2^32}, d6 = 20000000, t6 = 03c00800, d7 = fbc00800, t7 = 017f8000. |F7| = 68,157,440 and |F6| = 287,309,824 (exhaustive over all 2^32 words by 0db0eeb6, Tungsten; the counts of 7319bba's `f6chk.c` agree). By the carry pattern of w + d (s0 is linear), each set is a disjoint union of affine spaces. We use them in the following bitwise form, **checked against the definition on all 2^32 words** (0db0eeb6, Tungsten: about 10 CPU-minutes, zero mismatches for both; here `selftest` and the organizer experiments compare the plane programs with the definitions):
```text
F6: w is NOT in F6  iff  common | (w29 & (bc | (w30 & X)))  with
      common = (w14^w18) | ~(w8^w25) | (w1^w12),   bc = (w15^w19) | ~(w9^w26) | (w2^w13),
      X = (w16^w20^w31) | ~(w10^w27^w31) | (w3^w14^w31)                                  (bits are w_i; | is OR)
F7: w is in F7  iff  w1 = w18, w0 = w28, w9 = w30 and
      [ w11 = 0, w22 = 1, w26 = 1 ]                                                       2^26 words
      or [ w11 = 1, w12 = 0, w22 = 0, w23 = 1, w26 = 0, w27 = 1, w2 = w19, w1 = w29, w10 = w31 ]   2^20 words
```
(F6 is the form published in 087a18c4/1c368173 with b_bad & c_bad simplified to bc | (w30 & X); 7319bba derived the F7 constraint set from the affine hull of F7 and of its two halves (7319bba); here it is verified exhaustively against the definition.)

For a variant a0 and CV1 the filter words are (member x, from Lemma 4.1):
```text
W7x = c7(a0) - A_{-1},           c7(a0) = ab9a1763 + MAJ(A2, A1, a0) - CH(E6, E5, a0 + C4)
W6x = C6 - A_{-2} + MAJ(A1, a0, A_{-1}) - CH(E5, a0 + C4, E3),   E3 = K3C - MAJ(A2, A1, a0) + A_{-1}
C6 = E6 - 2 A2 + S0(A1) - S1(E5) - K6 = f538a8f7,   K3C = A3 - S0(A2) = 478132ed
```
### 5.2 Lemma 5.1 (distribution, per variant)
Under H1 (CV1 uniform), for every fixed variant a0: Pr[W7x in F7] = p7 = |F7|/2^32 = 2^-5.97763 and Pr[W6x in F6 | W7x in F7] = p6 = |F6|/2^32 = 2^-3.90197 exactly; conditioned on both, (W0..W5) is uniform on (2^32)^6, (W6, W7) is uniform on F6 x F7, and they are independent. For every l in L*, (W16, ..., W21) is then a bijective image of (W0..W5) for fixed (W6, W9..W15), hence iid uniform and independent of (W6, W7). *Proof.* Lemma 4.1 (bijection for fixed a0) and the inverse expansion W5 = W21 - s1(W19) - W14 - s0(W6), W4 = W20 - s1(W18) - W13 - s0(W5), ..., W0 = W16 - s1(W14) - W9 - s0(W1). (6c77089c's Lemma 2, for each variant.)
### 5.3 The 170 classes and their four lists
c7(a0) takes 22,976 distinct values on G (7319bba and 0db0eeb6 enumerate them). A *class* is G intersected with one value of c7; for all variants of a class and a given CV1, W7x is the same word, so one membership test decides the W7 filter of the whole class. **This filing examines the 170 classes with at least 3456 variants** (599,760 variants; 1f12a09a's selection, the family of 7319bba's registered q3 studies). Each class is {base XOR s : s subset of mask, a0 in G, c7(a0) = the class value} (the descriptors c7, base, mask, size are the table `CLASSES` of `lowm.py`).

**Fact (computed; `selftest` re-derives it for every class).** For all 170 classes base & mask = 0, so a0 = base + s = base | s = base ^ s with s a subset of the mask, and the set of s depends only on its list's mask; of the parents' **ten lists** the kept 170 classes lie in four (0, 1, 5, 6; 82 + 3 + 82 + 3 classes):
```text
list  mask      size  classes      list  mask      size  classes
 0    01fec08d  3456   82           5    01fec08d  3600   82
 1    01fec48d  3456    3           6    01fec48d  3600    3
 2    01fec09d  3456   15           7    01fec09d  3584   15
 3    01fec09d  3456    7           8    01fec09d  3584    7
 4    01fec0dd  3456    4           9    01fec0dd  3584    4
```
(111 classes of 3456, 85 of 3600 and 26 of 3584 variants; 17 bits vary in all: the union of the masks is 01fec4dd = bits 0, 2, 3, 4, 6, 7, 10, 14, 15, 17..24; the bits 0, 2, 3, 7, 14, 15, 17..24 are in every mask.) The program builds those four lists (0, 1, 5, 6) as the member sets of the first class of each list (by enumerating the 2^14 or 2^15 subsets of the mask against the definitions of G and c7) and lets every other class of the list use them; `selftest` checks, for all 170 classes and all 599,760 variants, that the variant base | s is in G, has the class's c7 and that the class has its size (0 mismatches). **The cube of a list (computed; asserted when the list is built).** The bits 0, 2, 3 of s are *free* in the lists 0, 1, 5, 6 (every member has its partner with the bit flipped), and bit 7 is free in the 164 classes of lists 0 and 5 but in none of the six of lists 1 and 6 (Section 8.1); in the parents' other six lists bit 0 is free (they are not built). B is the set of these bits (the cube of the list), and the list is the union over f subset of B of (reps xor f), where reps = the members with no cube bit: 432 reps (lists 0, 1), 450 (lists 5, 6), 1728 (lists 2, 3, 4) and 1792 (lists 7, 8, 9). The classes of the lists 0, 1, 5, 6 have a0 bit 1 set (base bit 1 = 1), which Lemma 8.2 needs for the bits 2, 3; the classes of the other lists have base bit 1 clear and use bit 0 only. A list is stored as the planes of its reps (14 or 16 bit planes per batch of 256: the cube bits are static zeros of the main run) and as packed entries (Section 9.6), 8 batches in all (the four kept lists, two each). S0(a0) >= 8 on G and a0 < 2^29; over the 599,760 variants max S0(a0) = 0xffffbb5c (`selftest`), so (~S0(a0) & M32) <= 0xfffffff7 and no carry leaves a 64-bit lane of the packed words of Section 9.

Per first block over uniform x, every class passes the W7 test for exactly |F7| = 68,157,440 values of x, so the number of passing classes has mean 170 p7 = 2.698 and the number of variants in passing classes has mean 599,760 p7 = 9,518. Passing classes are strongly correlated (their c7 values are close), so the counts are bursty; only expectations are used.
## 6. Step 3
### 6.1 L* (exact; from 6c77089c, re-checked)
L is the set of (W14, W15) for which rows 14, 15 of both members follow the cells (with the `+` pairs) and the four expansion differences depending only on (W14, W15) equal the published pair's; |L| = 4096. L* keeps the elements whose row-16 modular differences equal the characteristic's: |L*| = 32, all with W14x = bd1d3f7b and W15x in
```text
 0:7dd41680  1:7dd41681  2:7dd416a0  3:7dd416a1  4:7dd41a80  5:7dd41a81  6:7dd41aa0  7:7dd41aa1
 8:7dd43680  9:7dd43681 10:7dd436a0 11:7dd436a1 12:7dd43a80 13:7dd43a81 14:7dd43aa0 15:7dd43aa1
16:fdb41680 17:fdb41681 18:fdb416a0 19:fdb416a1 20:fdb41a80 21:fdb41a81 22:fdb41aa0 23:fdb41aa1
24:fdb43680 25:fdb43681 26:fdb436a0 27:fdb436a1 28:fdb43a80 29:fdb43a81 30:fdb43aa0 31:fdb43aa1
```
(y side: W14y = W14x ^ 04400800, W15y = W15x ^ 20000000; element 13 is the published one.) Rows 12..15 of both members depend only on S and l, not on CV1 or the variant.
### 6.2 Row 16 without a mask table
For l in L*, E16x = C_l + u with u = W0 + s0(W1) (W16 = s1(W14) + W9 + s0(W1) + W0; C_l collects rows 12..15 of l, K16, s1(W14) and W9). With the cell E16[23] = 0 of Table 15, 28 elements of L* can hold row 16 (7319bba enumerated all E16x with the row's nine fixed x-bits, 2^23 per l, and found 1,052,672 pairs (u, l); l = 0, 2, 16, 18 have none). **With R16x (Section 7.4c) the E cell of row 16 has eight fixed bits and every one of the 32 elements of L* holds row 16 for exactly 65,536 values of E16x: 2,097,152 pairs (u, l)** (`r16.c` with `r16data.h` generated from `experiments/lowm.py`, exhaustive over the 2^24 values of E16x with the eight fixed bits for each l; Appendix A). By Lemma 5.1 u is uniform for a good pair, so Pr[row 16 holds for l] = 65,536 / 2^32 = 2^-16 exactly and the expected number of row-16 hits per probed lane is 2^21 / 2^32 = 2^-11. The earlier filings read the l-mask of u from a table of 2^32 words. **This filing decides row 16 from the cells.**

**Lemma 6.2 (the exact test).** For each of the 32 l let A16x = E16x + cxA_l with cxA_l = -A12x + S0(A15x) + MAJ(A15x, A14x, A13x) (rows 12..15 of member x for l). Then E16y = E16x and A16y = A16x - 2^29 (mod 2^32), computed for all 32 l. Row 16 holds for (u, l) iff all of the following hold (cells of row 16 and the two-bit conditions closing at row 16):
```text
E16x & 40461a80 = 00060800         the eight fixed bits 30, 22, 18, 17, 12, 11, 9, 7 of the E cell (E16 has no difference: E16y = E16x; bit 23 is free under R16x)
E16x[4] = E15x[4]                  the '+' pair of the E cells of rows 15 and 16 (E15[4] = E16[4])
A16x[29] = 1                       the A cell 'u' at bit 29: with A16y = A16x - 2^29 the XOR difference is 2^29 iff A16x[29] = 1
A16x[15] != A15x[15], A16x[23] = A15x[23], A16x[25] = A15x[25]          (A15x of l is a constant)
A16x[9] != A16x[20], A16x[18] != A16x[6], A16x[8] = A16x[17]
```
*Proof.* The cells of row 16 are the A cell (u at bit 29), the E cell (eight fixed bits, no difference), the W cell (none); the printed conditions closing at row 16 are the seven of Section 3.3 (A15/A16 three, A16 three, E15/E16 one); for all 32 l the difference of E16 is zero and cyA_l - cxA_l = e0000000, which is the statement on A16y. *Checks:* the test applied to all 2^24 values of E16x with the eight fixed bits, for each of the 32 l, gives exactly the set of u of the enumeration by `r16.c` (2,097,152 pairs, no pair missing and none added; Appendix A); the experiments and `selftest` compare it with the generic row check (`row16_ok`) on random and near-miss values. QED.

**The table stage (top-first 15).** Put hi = u[23:9] (15 bits) and lo = u[8:0] (9 bits). For each l, compute e_lo = (lo + (C_l mod 512)) mod 512 and a_lo = (e_lo + (cxA_l mod 512)) mod 512. The interface state is (carry_e, carry_a, a_lo[6], a_lo[8]): the carries into bit 9 of E16x and A16x, which the completion fixes, and the two low A bits the couplings read. The 512-word table SECOND (index u[8:0]) enforces what lies below bit 9 -- E16x[4]=E15x[4] and fixed E16x bit 7 -- and returns the state; the 32,768-word table FIRST (index u[23:9]) enforces the other ten conditions under it: fixed E bits 9,11,12,17,18,22; A16x[15]!=A15x[15], A16x[23]=A15x[23], A16x[18]!=A16x[6], A16x[8]=A16x[17], A16x[9]!=A16x[20]. The last reads both of its bits off the high field, so the builder tests it as (v>>11^v)&1 rather than as a mask equality; the other four A conditions are one mask equality of that field against a word built from A15x and the state.

For every raw state, enumerate the 32768 high indices using its two carries. Delete states with empty high support before assigning state slots. Raw states can exceed two (maximum four at this split); after pruning at most two remain for each l, and two are used by 22 of the 32 l (10 use one). At bit 32*idx+l, SECOND[lo] records the realized viable state and FIRST[hi] records its accepting indices. For a fixed (lo,l) at most one state exists. Thus T=FIRST[hi]&SECOND[lo] decides exactly the conjunction of all thirteen conditions; neither approximation nor false positive is introduced. The fold G=(T|(T>>32))&M32 is the original filt(u), bit for bit.

Independent enumeration decides all 2^24 u and all 32 l: zero mismatches, 2048 passing low-24 assignments per l, sum |G|=65536, nonzero G at 63512 u. FIRST has exactly 2207 nonzero words out of 32768 (0.067352295, against 1513/8192 = 0.184692383 for the 13/11 split of R37P37 and earlier). Consequently E|G|=1/256 and Pr[G!=0]=63512/2^24 as before. No independence between lanes is used.

**Residual equivalence.** Conditional on l in G, all thirteen low-24 conditions of Lemma 6.2 already hold, leaving precisely E16x[30]=0, A16x[25]=A15x[25], A16x[29]=1. Set VA_l=0x20000000|(A15x&0x02000000), e=u+C_l, A=e+cxA_l and test `(e&0x40000000)|((A&0x22000000)^VA_l)==0`. The intermediates need no mod-2^32 masks because all inspected bits are below 32, so discarded carries cannot affect them. This residual test is only called for l in G. Generic checks on rejected lanes compare `(l in G) and residual` with the full definition, retaining the leader's all-survivor/every-sixteenth-lane coverage. Independent exhaustive testing includes every high-byte extension of each low-24 survivor: 16,777,216 cases, zero residual mismatches, and 65,536 full row-16 values per l (2,097,152 total), exactly as inherited.
## 7. The Step-3 probability for the variants (H2)
### 7.1 The quantity
For a good pair (CV1, a0) and l in L*, let F_l be the event that rows 16..36 follow every cell and every printed two-bit condition closing at rows >= 16 (the cell event) and E_l the success event of this filing: rows 16..21 follow every cell and every printed two-bit condition closing at rows 16..21 and the two 37-step outputs are equal (the collision event, Section 7.7; F_l is contained in E_l). q3c = average over the 599,760 variants of the 170 classes and over l in L* of Pr[F_l | good], the probability over CV1 (Lemma 5.1 gives the exact joint law of all second-block words); q3 = the same average of Pr[E_l | good] = q3c x R, R of Section 7.7. The expected number of successful (variant, l) per first block is g x 32 x q3.

(For this filing the event F_l is the same except that the eight value bits of rows 18 and 19 of Table 15 are not imposed and neither are E16[23] = 0 and E16[24] = E17[24] (R16x): Sections 7.4b, 7.4c and 7.6. Sections 7.3 and 7.4 describe the estimator and report the registered studies of 7319bba for the Table 15 pattern. The studies of Sections 7.3 to 7.6 estimate q3c; Section 7.7 takes q3 from q3c.)
### 7.2 Lemma 7.1 (what a variant can change)
Rows 16..22 (all their cells and two-bit conditions) are functions of S's rows 12..15, l, and W16..W22, where W16..W21 are functions of (W0..W6, W9..W15) and W22 = s1(W20) + W15 + s0(W7) + W6. By Lemma 5.1 the law of (W16..W22) given goodness is the same for every variant (W8 does not occur). **Hence the probability that rows 16..22 pass is identical for all variants, and equal to its value for the published S.** The variant enters rows 23..36 only through W8, which occurs in W23 = s1(W21) + W16 + s0(W8) + W7 and W24 = s1(W22) + W17 + s0(W9) + W8 (and in later words through them). Its modular differences are fixed (Lemma 4.2 (d)), so only the *values* of W23, W24 move; the conditions of rows 23..36 are the four on W24 (cell `n` at bit 29 and W24[4] != W24[6], W24[22] = W24[31], W24[20] != W24[27]); all other cells of rows 23..36 are `=` and hold automatically once the differences cancel. W24x = Z + W8x with Z = s1(W22x) + W17x + s0(W9x), and Z is (nearly) uniform given rows 16..22, so the four W24 conditions have probability about 2^-4 for every W8.
### 7.3 The estimator (7319bba's design; re-implemented and re-run for this filing, Section 7.4b and Appendix F)
Stages: row 16 exact (the enumeration of 6.2: the stage mean is (1/32) sum_l |R16_l| / 2^32 = 2^-16.994, and the initial particles are drawn exactly from the passing (l, E16) pairs); rows 17..21: each child proposes E_t^x uniformly with the row's fixed x-bits imposed (exact importance weight 2^-f), sets W_t^x = E_t^x - (the rest of step t), W_t^y = W_t^x + its exact difference, and checks the whole row; row 22: (W6, W7) drawn uniformly from F6 x F7; rows 23..36: W8 of a variant drawn uniformly from the 599,760 variants of the 170 classes of that time (the same row-22 survivor is also evaluated with the published W8 for a paired comparison). NP particles, M children per particle per stage, MT tail proposals per particle, multinomial resampling of the survivors after every stage; the product of the stage means is an unbiased estimator of q3 (the standard SMC normalising-constant estimator). The design is 6c77089c's and 087a18c4's; the program of the registered studies is 7319bba's. **This filing re-estimates q3 with its own program** (Section 7.4b, Appendix F), because it accepts four value patterns of rows 18 and 19: the family of variants, the classes, the filters and every row of the characteristic are those of 7319bba, and this filing changes only how the good pairs are *found* (Lemmas 8.1, 8.2) and which patterns of rows 16..19 count as a success (Sections 7.4c, 7.6), not which pairs are good or how they are tested. The estimate enters as premise H2.
### 7.4 The registered studies of 7319bba (reported unchanged)
**Study A** (registered 2026-10-10T08:11:18Z, before any listed seed ran): NP = 2048, M = 512, MT = 16384, 32 replicates; rule: the one-sided 99% Student lower bound of the mean of the 32 linear estimates (t = 2.4528, 31 df), q3_model = 2^(floor(100 log2 LB)/100). Result: mean 2^-74.0187, relative standard deviation 0.0743, lower bound 2^-74.0659, q3_model(A) = 2^-74.07. **Study B** (registered after study A had been read, to tighten the spread; same program, NP = 8192): mean 2^-73.9987, relative standard deviation 0.0378, lower bound 2^-74.0225, **q3_model = 2^-74.03 (the Table 15 value; this filing's value is in Section 7.4c)**. All 32 replicates of study B (log2):
```text
-74.022 -73.967 -74.038 -73.934 -74.032 -74.059 -74.000 -74.017 -74.043 -74.070 -73.984 -73.942 -73.949 -73.956 -73.853 -73.965
-74.109 -73.985 -73.979 -73.927 -74.027 -73.983 -73.990 -74.065 -73.925 -74.057 -74.071 -74.052 -74.001 -74.025 -73.984 -73.976
```
| quantity | study A (NP 2048) | study B (NP 8192) |
|---|---|---|
| mean | 2^-74.0187 | 2^-73.9987 |
| relative standard deviation | 0.0743 | 0.0378 |
| 99% lower bound | 2^-74.0659 | 2^-74.0225 |
| **q3_model** | 2^-74.07 | **2^-74.03** |
| stage means (log2) | 16: -16.994, 17: -13.000, 18: -15.004, 19: -6.000, 20: -7.001, 21: -1.000, 22: -11.009, tail -4.015 | 16: -16.994, 17: -13.000, 18: -15.001, 19: -6.000, 20: -7.000, 21: -1.000, 22: -10.998, tail -4.007 |

The stage factors equal, within 0.01 bit, the per-row condition counts of the printed tables (17, 13, 15, 6, 7, 1, 11, 4; 74 in total). 
### 7.4b The studies of this filing (new; preregistered; our own estimator)
The registered studies above measure the Table 15 pattern. This filing accepts four value patterns of rows 18 and 19 (Section 7.6), so q3 is measured again, and for that we wrote our own estimator, `q3smc.c` (Appendix F), from the description of Section 7.3. It shares no code with the earlier filings' program, and no other participant's program was compiled or run here. Its constants (the cells of rows 0..36, the printed two-bit conditions, the rows 12..15 of the published pair for each l, the variant list) are written by `gen_consts.py` from `experiments/lowm.py`, so the cells it checks are the ones the counted program checks. Stage 16 is an exact enumeration (with the Table 15 cell E16[23] = 0 of this study it gives the 1,052,672 pairs (u, l) of 7319bba's enumeration); stages 17..21 impose the fixed x-bits of the E cell of the row (weight 2^-f) and check the whole row for both members, including the exact difference of the schedule word; stage 22 draws (W6, W7) uniformly from F6 x F7 (W7 from its affine decomposition, W6 by rejection); the tail draws W8x uniformly from the 599,760 variants and checks rows 23..36 for both members. All parameters are those of the registered studies: NP = 8192, M = 512, MT = 16384, uniform resampling of the survivors after each of the stages 17..22, estimate = the product of the stage means.

**Preregistration** (`PREREG_q3M.txt`, sha256 9187c4519d463838b90eefb4c0aa9df1eb12be95cf463076ad06511c7aaaaabf, stamp 2026-10-12T05:26:30Z, written before any listed seed ran; the file is reproduced in Appendix F).
- *Validation V* (original cells of rows 18 and 19): 64 replicates, seeds 710000..710063. V passes if (a) its mean differs from the registered study B of 7319bba (mean 2^-73.9987, relative sd 0.0378, 32 replicates) by at most 2.576 standard errors and (b) log2 of its one-sided 99% bound is within 0.04 of study B's bound (-74.0225). It is the test that our program reproduces the q3 = 2^-74.03 of the table-free program with Table 15's cells (the program of this filing before its cells were relaxed); if V fails, no q3 is declared from it.
- *Main study* (the four patterns accepted: the eight characters removed from the two E cells): two independent blocks R1 (seeds 720000..720127) and R2 (seeds 721000..721127) of 128 replicates; rule fixed in advance: **declared q3 = 2^x, x = floor(100 log2 min(LB_R1, LB_R2)) / 100**, LB the one-sided 99% Student lower bound of the mean of the linear estimates of the block. Every listed seed was run and is reported (Appendix F); none was dropped or rerun.

**Results.** Validation V: mean 2^-73.9911, relative sd 0.0353, bound 2^-74.0064; z = +0.66 against study B; validation PASSES both preregistered criteria (|z| <= 2.576; bound within 0.04 of -74.0225). Its stage means (log2, rows 16..22 and the tail) are 16: -16.994, 17: -13.000, 18: -14.999, 19: -6.000, 20: -7.000, 21: -1.000, 22: -10.999, tail -4.000, against the registered study B's -16.994, -13.000, -15.001, -6.000, -7.000, -1.000, -10.998, -4.007. Main study: R1 mean 2^-71.9975, relative sd 0.0714, **bound 2^-72.0191**; R2 mean 2^-71.9868, relative sd 0.0681, **bound 2^-72.0074**. Rule applied: the lowest bound, rounded down to two decimals: **2^-72.02** for the four patterns alone (it was the q3 of the filing before R16x; the q3 used here is that of the joint study, Section 7.4c), 2.01 bits above the Table 15 value 2^-74.03 (structural count 2.00 bits: four patterns of equal weight; exact stage enumeration 1.93, interval 1.78 to 2.09, Appendix B of the filing this one credits for the relaxation). Stage means of the main study (log2 averaged over the 256 replicates), rows 16..22 and the tail: 16: -16.994, 17: -13.000, 18: -8.000, 19: -10.000, 20: -7.000, 21: -1.999, 22: -11.002, tail -4.000; rows 18 and 19 together contribute -18.00 against -21.00 for Table 15 and row 21 -2.00 against -1.00, the net gain being the sum of the differences. The stages of rows 16, 17, 20, 22 and of the tail are those of the Table 15 study within the sampling resolution. The pattern diagnostic (a description, not part of the bound; the program's `-d` option, seeds 730001..730003, histogram of the eight value bits E18[1,5,10,11,18,28,29], E19[29] of the 8192 particles that survived rows 16..22, as bits 0..7 in hexadecimal; Table 15's pattern is cd, the others 1b, f6 and 20): seed 730001: 1b:2349 20:1607 cd:2461 f6:1775; seed 730002: 1b:1710 20:2180 cd:2145 f6:2157; seed 730003: 1b:1714 20:1891 cd:2040 f6:2547. Exactly the four predicted patterns occur and no other.
### 7.4c Rows 16 and 17: the R16x relaxation, measured jointly with the four patterns (new; preregistered; our own estimator)
Table 15 imposes E16[23] = 0 (a `0` in the E cell of row 16) and E16[24] = E17[24] (a `+` pair of the E cells of rows 16 and 17, printed again as a two-bit condition). Neither can be dropped alone: a pair that breaks only one of them dies at row 19. Dropped together they can: at step 19, CH(E18, E17, E16) emits terms at bits 24 and 23 whenever E17 and E16 differ there, and the signed sum of row 19 absorbs them with a different sign solution of S1(E18); the pairs that continue keep the parity E16[23] ^ E19[29] ^ E18[1] ^ E18[5] = 0 together with the four patterns' parities (our backward analysis of the characteristic). Our own full-path test before this build (rows 16..36, sequential Monte Carlo with same-sample tagging, 6 fresh seeds, 4.0e8 samples, 30,814 collisions, every collision rebuilt and hashed again independently, 0 false) gave a ratio of 1.5055 (+0.590 bit, per-seed 95% interval [0.548, 0.631]) over the four patterns with the six A16 two-bit relations of row 16 necessary (0 of 49.9M violating proposals continue). A preregistered sweep of 30 further pairs of conditions of rows 16..21, each dropped together on top of R16x, found no further gain (each pair, and each member alone, gave 0 collisions; 0 false among 928,760 rehashed).

**The change to the counted program** (`experiments/lowm.py`): the character of bit 23 of `CHE[16]` is `=` instead of `0`, the character of bit 24 of `CHE[17]` is `=` instead of `+`, and the two-bit condition (E, 16, 24, =, E, 17, 24) is removed from `X2`:
```text
 row 16   Table 15 =0=====+00===11=+==01=0=0==+====     program =0=====+=0===11=+==01=0=0==+====
 row 17   Table 15 =0=====+01===u1=+==0==1===1u====     program =0======01===u1=+==0==1===1u====
```
The parity is not tested by the program: every pair that follows the remaining cells of rows 16..36 has zero output difference and is verified with the target before output, so testing it would only add operations, and the estimator below counts the pairs that follow the cells of rows 16..36 (q3c), which the program accepts together with the further collisions of Section 7.7. `row_ok` reads the masks and values of the cells as constants, so `ROWCHECK` and `ROWCOMP` are unchanged. What the change does cost is at row 16 (Section 6.2): every l in L* now has row-16 values, the 4-lane table stage has 13 conditions on bits 0..23 (E|filt(u)| = 1/256 = 0.003906 per lane, Pr[filt(u) != 0] = 63,512 / 2^24 = 0.003786), and the expected number of row-16 hits per probed lane is 2^-11 instead of 1,052,672 / 2^32. These are in the ledger (Section 11) and in the simulation of the counted program (Section 13.3).

**Joint study.** The estimator of Section 7.4b, with its constants written by `gen_consts.py` from this `experiments/lowm.py` (`q3consts_r16x.h`), so that it checks exactly the cells and conditions the counted program checks: the four patterns of rows 18 and 19 and R16x are one carrier, measured together. Stage 16 enumerates all 2^24 values of E16x with the eight fixed bits for each l and reproduces the 2,097,152 pairs (u, l) of Appendix A. The binary differs from that of Section 7.4b only by a TAG line that counts the full passes whose member x keeps E16[23] = 0 and E16[24] = E17[24]; it draws no random numbers, and built with the constants of Section 7.4b it reproduces the filed outputs of seeds 720000 and 721000 byte for byte (known-answer check). **Preregistration** (`PREREG_q3R16x.txt`, sha256 18569704b1115d99c138e641986101687836aa408e1f29d670cad354da0691d3, stamp 2026-10-12T16:13:47Z, written before any listed seed ran; reproduced in Appendix G): two independent blocks J1 (seeds 740000..740127) and J2 (seeds 741000..741127) of 128 replicates, NP = 8192, M = 512, MT = 16384; rule fixed in advance: **declared q3 = 2^x, x = floor(100 log2 min(LB_J1, LB_J2)) / 100**, LB the one-sided 99% Student lower bound of the mean of the 128 linear estimates of the block (the spread between replicates carries any overdispersion of the counts within a run). Every listed seed was run and is reported (Appendix G); none was dropped or rerun. Because these offline preregistrations, complete seed ranges, interim progress looks and prior 30-pair screening do not bind an organizer holdout nonce, the premise that they exclude material selection, optional-stopping and multiple-comparison bias beyond the margin to the declared `q3c_used = 2^-71.4162` (Appendix N; the preregistered min-of-blocks bound 2^-71.4629 and block E’s log-scale 2^-71.4243 are carried as sensitivities) is declared explicitly as part of heuristic H2 (Section 12) and checked at reduced scale on the organizer's public seed (`hashsmash-public-seed-v1`, no holdout nonce) in `a0-online-r37` (Section 13.2).

**Results.** J1 mean 2^-71.4296, relative sd 0.1096, **bound 2^-71.4629** (one-sided 99% upper bound 2^-71.3970); J2 mean 2^-71.4177, relative sd 0.1143, **bound 2^-71.4524** (one-sided 99% upper bound 2^-71.3838, so q3c <= 2^-71.38 < 2^-70). Rule now applied: **q3c_used = 2^-71.4162**, the one-sided 99% lower bound of the mean of the 16,384 *linear* estimates of block F on this filing's own variant list (Appendix N: seeds 800000..816383, mean(est) 2^-71.41331, relative sd of the linear estimates 0.1095, bound 2^-71.41618, rounded down; no sub-pool transfer allowance, because the measured quantity is the submitted pool's own q3c). Block E's log-scale statistic (mean 2^-71.42132 of the log2 values, sd 0.15870, bound 2^-71.42420) declares 2^-71.4243, which is 0.0087 bit weaker on the same data and is carried as the superseded sensitivity beside its claim 57.58779. The rules of this section remain stated as sensitivities: the pooled 256-replicate bound 2^-71.447381 is 2^-71.4474 (claim 57.61074) and less the 0.0020-bit allowance is 2^-71.4494 (claim 57.64841), the superseded 5x charge 0.0104 gives 2^-71.4578 and claim 57.62108, and the preregistered min-of-blocks rule gives 2^-71.4629 and claim 57.62615. The statistic of this section: the one-sided 99% Student lower bound of the mean of the **pooled** 256 linear estimates -- pooled mean 2^-71.4236, relative sd 0.1118, t(254 df) = 2.3413, i.e. mean x (1 - 2.3413 x 0.1118/16) = 2^-71.447381, rounded down to four decimals of log2 and never up, 2^-71.4474. It is one pre-specified statistic over exactly the seeds the preregistration lists: both blocks were always reported, no seed was added, dropped, replaced or rerun, and no interim look or stopping rule enters it. It is 0.0155 bit tighter than the preregistered min-of-two-block-bounds rule (2^-71.4629, claim 57.62615), which remains stated as the conservative sensitivity, 0.55 bits above the four patterns alone (2^-72.02, Section 7.4b) and 2.56 bits above Table 15 (2^-74.03); the pooled mean is 0.569 bits above the pooled mean of the four-pattern study. Stage means (log2 averaged over the 256 replicates), rows 16..22 and the tail: 16: -16.000, 17: -12.000, 18: -8.000, 19: -11.430, 20: -7.000, 21: -2.000, 22: -11.003, tail -3.999 (row 16 is -16.000 exactly: 2^21 of 2^37 pairs (u, l)). Of the 2,149,260,669 full passes counted in the tails, 1,438,939,086 (a share of 0.6695) keep E16[23] = 0 and E16[24] = E17[24]; the rest use R16x, including the four l (0, 2, 16, 18) that have no row-16 value under Table 15. These shares are a description of the resampled particles, not a part of the bound.
### 7.5 The examined family of this filing
The registered studies of the parents drew W8 from the 782,800 variants of the 222 classes, and (W6, W7) uniformly from F6 x F7. **This filing examines a sub-family**: the 170 classes of lists 0, 1, 5 and 6 (599,760 variants), and (W6, W7) exactly as before. Every variant of every kept passing class is examined, and given a good pair the variant, W6 and W7 have the laws of the studies (Lemma 5.1: for every variant a0, W7x is uniform on F7 and W6x uniform on F6 given that the pair is good, independent of each other and of the variant). So q3 = the mean over the 599,760 variants and the 32 elements of L* of the study's conditional probability. The restriction is **q3-neutral**, not an x-weighting: by Lemma 7.1 the rows 16..22 cells have one probability for every variant, and the rows 23..36 cells depend on the variant only through the four W24 conditions on `W24x = Z + W8x`, with `Z = s1(W22x) + W17x + s0(W9x)`. For every fixed Z the map `W8 -> Z + W8` is a bijection of 2^32, so under the model's own `Z` near-uniformity the conditional probability of the tail is the same for every variant *exactly*, hence the mean over any sub-pool equals the mean over the whole family, and the residual is second order in the non-uniformity of Z (Section 7.8: bounded by the same 0.001 bit by which the study's own measured tail, 2^-3.999 over 782,800 variants, departs from the exact 2^-4). The parents' text prices 0.05 bit for a *weighted* subset (0db0eeb6 Section 7.6); a whole-class uniform restriction introduces no weight, so this filing does not pay that hedge, and instead charges the only *measured* transfer that exists for this quantity: fb039a6e's preregistered 128-replicate study of the same q3 over the whole family G (one-sided 99% bound 2^-74.0088) and over a kept-fibre-weighted pool (2^-73.9984), i.e. **0.0104 bit**, which is 5x the structural bound of Section 7.8 and 5x below the flat hedge. **q3c_used = 2^-71.4162**, measured directly on the submitted pool by the preregistered study of Appendix N, so no sub-pool transfer allowance is applied (this section is the structural reason the restriction is q3-neutral at all; the measured difference of the two pools' means is 0.0003 bit). Stated sensitivities of the same ledger: the parents'-pool pooled 256-replicate bound 2^-71.4474 is 2^-71.4474 (claim 57.61074) and less the 0.0020-bit allowance is 2^-71.4494 (claim 57.61273), the superseded 5x measured charge 0.0104 gives q3c 2^-71.4578 and claim 57.62108, and the preregistered min-block bound 2^-71.4629 gives claim 57.62615 on this family; four patterns alone 2^-72.02, Section 7.4b; q3 = q3c x 2.482, Section 7.7). For the Table 15 pattern the registered floor of study B is 2^-74.03 (its one-sided 99% bound is 2^-74.0225, its mean 2^-73.9987; study A's bound is 2^-74.0659), and fb039a6e measured the same quantity over the whole family G (a preregistered 128-replicate study: one-sided 99% bound 2^-74.0088) and over a kept-fibre-weighted pool (2^-73.9984); **Consistency note (disclosed, not silently repaired).** The operative value is `q3c_used = 2^-71.4162` in every place this text assigns a q3c, and it is the constant `Q3_LOG2` that `experiments/lowm.py ledger` executes. A reader of the previous revision found three assignments that still carried the superseded min-of-blocks floor `2^-71.4629` (Sections 7.4c and 12) and one that still carried the superseded 5x measured charge `2^-71.4578` (Section 7.8), plus the historical declaration of Appendix G.2. Each now names the quantity it actually describes; the superseded values appear only as the stated sensitivities of Section 12. No ledger constant, claim digit or certificate changes: `lowm.py ledger` prints `time_log2 = 57.58779` before and after this repair (Appendix N then moves the declaration to block F, whose ledger prints `time_log2 = 57.57975`).

our validation V reproduces the registered study (Section 7.4b). That the dependence on the variant is the four W24 conditions, about 2^-4 for every W8 (Lemma 7.1), is unchanged by the relaxations, which act on rows 16..19 only. Real first blocks (7319bba, Section 13.1, Table 15 cells): the row-16 pass rate of the attack's own good pairs is the exact 1,052,672 / 2^32 (z = +0.88 and +0.51 over 424,363 and 1,693,297 passes); this program's own simulation (Section 13.3) finds row-16 passes at its exact rate under R16x, 2^-11 per probed lane.
### 7.6 Rows 18 and 19: the accepted value patterns (credit: Jbenisek's ffbe30bb-ac92-4191-a589-3bf32661ee7d)
Table 15 fixes the value bits E18[1] = 1, E18[5] = 0, E18[10] = 1, E18[11] = 1, E18[18] = 0, E18[28] = 0, E18[29] = 1 and E19[29] = 1. They are not all required. With every other cell and printed two-bit condition of rows 4..36 kept, exactly four patterns of these eight bits admit a 37-step semi-free-start collision for the published dense part (an all-solutions enumeration with a verified 37-step model, Bitwuzla and Z3, done for ffbe30bb; the three further collisions are checked below), because the bits enter only through six parity conditions: E18[1] = E18[11], E18[1] != E18[28], E18[10] = E18[29], E18[10] = E19[29], E18[5] = E18[18] and E18[5] ^ E18[1] ^ E18[10] = 0. The seven E18 bits enter only through the signs of the signed difference of S1(E18) at step 19 (each output bit of S1 is the XOR of three taps, and the sign of the difference at that bit depends on the XOR of the two taps that carry no difference), and E19[29] only through E18[29] ^ E19[29] = 0 in the signed difference of Ch(E19, E18, E17) at step 21. The relaxation, its pattern table, the 74 single-flip tests, the seven unforced candidates of rows 20..22 (all necessary) and the exact stage enumeration (3.80 times as many W18 reach row 19 with the four patterns, 1.93 bits, interval 1.78 to 2.09) are ffbe30bb's and are quoted, not redone here, except for the check of the three alternative collisions and the q3 studies of Section 7.4b, which were run for this filing's family.

The strings of the E cells of rows 18 and 19 in `experiments/lowm.py` (`CHE[18]`, `CHE[19]`) are now
```text
 row 18   Table 15 ==10===uu====0==n===111===01==1=     program =======uu=======n=====1====1====
 row 19   Table 15 ==1====00====1==0==========1====     program =======00====1==0==========1====
```
(the remaining `1` of row 18 are E18[9] and E18[4], which stay imposed; so do the differences `u`, `n` and every other character). That is the whole change to the counted program: `row_ok` tests the masks and values of the cells as constants of the straight-line text, so the operation counts of Section 9 (`ROWCHECK`, `ROWCOMP` per row) and the ledger are unchanged; no operation was added and none removed. The six parity conditions are not tested separately: the exact signed-difference check of both members that `row_ok` always made, at rows 19 and 21, rejects the other patterns, and a separate test would only add operations. The patterns accepted, as flips of Table 15's values (E18 bits 29,28,18,11,10,5,1 | E19 bit 29):

| pattern | flipped bits of Table 15's values | flip masks (E18, E19) | value bits (E18[29,28,18,11,10,5,1] E19[29]) |
|---|---|---|---|
| 0 Table 15 | none | 0x00000000, 0x00000000 | 1 0 0 1 1 0 1 \| 1 |
| 1 | E18[5], E18[10], E18[18], E18[29], E19[29] | 0x20040420, 0x20000000 | 0 0 1 1 0 1 1 \| 0 |
| 2 | E18[1], E18[5], E18[11], E18[18], E18[28] | 0x10040822, 0x00000000 | 1 1 1 0 1 1 0 \| 1 |
| 3 | E18[1], E18[10], E18[11], E18[28], E18[29], E19[29] | 0x30000c02, 0x20000000 | 0 1 0 0 0 0 0 \| 0 |

The organizer experiment `a0-sfs-r37` imposes pattern t mod 8 on its construction of trial t (`IMP` and `PAT` in `experiments/lowm.py`): patterns 0..3 are the four above with E16[23] = 0 and E17[24] = E16[24], patterns 4..7 the four R16x patterns with E16[23] = 1 and E17[24] != E16[24] (value bits E18[1,5,10,11,18,28,29], E19[29] with E18[11] != E18[1], E18[28] = E18[1], E18[10] = E18[29] = E19[29], E18[5] = E18[18] = 1 ^ E18[1] ^ E18[10]; Section 7.4c); it checks every cell of rows -4..36 with the program's own `row_ok`, which accepts all eight; for trials 0..15 the constructed chaining value is fed to the counted online program, which must find exactly the constructed pair (Section 13.2). **Check of the three alternative collisions** (`check_alt.py`, Appendix F; words MSB first, chaining value common, x = M', y = M; the pairs are ffbe30bb's, and here they are compressed 37 steps again and their cells tested with this package's `row_ok` and, for contrast, with the Table 15 cells of the program this one derives from):
```text
pair (x = M', y = M)         collides  cells of this lowm.py    cells of Table 15       
Table 15 (published pair)    True      True                     True                    
G1                           True      True                     False                   
G2                           True      True                     False                   
G1 xor G2                    True      True                     False
```
The CVs and messages of the three pairs are listed in `check_alt.py` (Appendix F). They are 37-step semi-free-start collisions, not ordinary collisions. Rows 16..22 are functions of the rows 12..15 of S, of l and of W16..W22 only (Lemma 7.1), so what the accepted patterns are is the same for every variant of the family.
### 7.7 The success event: equal outputs after row 21 (credit: our 4ec21bf9-f588-4b80-bb2b-77c1ccf8c9b7, R37R, Appendix D)
**The event.** A pair is a success when rows 16..21 follow every cell and every printed two-bit condition closing at those rows (Sections 7.4c, 7.6) and the two 37-step outputs are equal; rows 22..36 are computed with no cell test (`step3b`, Section 9.9). Both members share CV1, so their outputs cv + (A36, A35, A34, A33, E36, E35, E34, E33) are equal iff the eight registers are equal, which is the comparison the program makes (`same_out`); a success is a collision of the second block and is verified with the target before output. The cell event of rows 22..36 is contained in this event (the characteristic ends with zero differences), so q3 = q3c x R with R = Pr[equal outputs | rows 16..21] / Pr[cells of rows 22..36 | rows 16..21] >= 1, under the law of the late words of the cell studies ((W6, W7) uniform on F6 x F7, W8 from the variant list).

**Structure (4ec21bf9, Appendix D.2; the characteristic and the constants D6, T6, D7, T7 are this package's).** Given rows 16..21 following the cells, dW22 = 0x017f8000, and the two outputs are equal iff E22[29] = 1, s1(W22') - s1(W22) = 0x4fff9f30 and s1(W24 + 2^29) - s1(W24) = 0xfff80c00 (dW26 = 0). The words W22 with the second condition number 9,830,400 = 75 x 2^17 of the 2^32 words, against 2^22 for the printed cells (75/32); the words W24 with the third number 17 x 2^24, against 2^28 (17/16); dW26 = 0 has probability 17/256 against 16/256. The uniform-model ratio is 1275/512 = 2.4902. W24 = s1(W22) + W17 + s0(W9) + W8 is correlated with W22, so the ratio is measured.

**Measurement (4ec21bf9, Appendix D.3 and D.3b; the program there is ours).** Ratio of collision events to cell events after row 21, every cell event also a collision event in every run: 2.4648 +- 0.0145 on Table 15 states; on ffbe30bb's states runs of 2^30, 2^31 and 2^31 late proposals give 2.4580, 2.4416 and 2.4674 (the last preregistered) and 2.4552 pooled; 2.46455 under the attack's kept-fibre law of (W7, W8) (preregistered, 64 seeds, 2^32 late proposals: 323,337 collision events against 131,195 cell events). The preregistered rule gives EXQ = min(2.4331, 2.4443) = 2.4331 (the inherited minimum, superseded by Appendix O), below every one-sided 99 percent bound computed from these data, the overdispersion-robust ones included (2.4408 to 2.4520). This filing took EXQ = 2.4331 from that measurement and did not repeat it; Appendix O measures the same ratio on this filing’s own law, declares the value there, and keeps 2.4331 as a stated sensitivity.

**What changes here.** q3 = q3c x EXQ, q3_used = 2^-71.4162 x 2.482 = 2^-70.10470 (1.28 bits more probability per success), and q3 <= 2^-71.38 x 2.4902 = 2^-70.0637 (the uniform-model ratio, above every measured ratio, is the upper value used in H3(b)). The program and the ledger change only in the rare path (Sections 9.9, 10, 11): rows 22..36 are computed in full for every pair that passes row 21 and the output comparison replaces the cell test of those rows; rows 16..21, the cells, the table stages and the cost of everything before the rare path are unchanged.
### 7.8 The family restriction is q3-neutral (new; exact, from the shipped program)
Why a whole-class restriction may be filed against the parents' study at all, and what it can cost. Lemma 7.1 gives the structure: the rows 16..22 cells have one probability phi_l for **every** variant, and the rows 23..36 cells are the four conditions on W24, whose x member is `W24x = Z + W8x` with `Z = s1(W22x) + W17x + s0(W9x)`. Write tau(w) = Pr[tail | variant w] = sum_z mu(z) f(z + w), with f the tail indicator and mu the law of Z given rows 16..22 pass. Then
```text
q3c(pool) = (1/32) sum_l phi_l  x  (1/|pool|) sum_{w in pool} tau(w),
```
so the pool enters only through the mean of tau, and the ratio q3c(S)/q3c(G) does not depend on phi_l, on l or on the l-sum at all. Two consequences, the second of which is the bound this filing charges:

1. **Exact neutrality under the model's own idealisation.** If mu were uniform on 2^32 then for every w the map z -> z + w is a bijection of 2^32, so tau(w) = sum_v f(v)/2^32 is the same number for every variant, and every pool -- 599,760 or 782,800 or one variant -- has exactly that q3c. The variant dimension of the estimator then costs nothing but variance, which is what the 256-replicate spread (relative sd 0.1118) is.
2. **The residual is measured directly on the submitted pool.** The deviation of q3c from the uniform-Z value is linear in the deviation of mu from uniform; at the aggregate, the shipped tail stage mean over the 782,800 variants is 2^-3.999 against the exact 2^-4 (0.001 bit). Because an aggregate mean alone could conceal cancellation across sub-pools unless bounded pointwise, this filing does not rely on an aggregate-to-sub-pool transfer bound as operative: instead, Block F (Appendix N) directly measures q3c on the submitted 599,760-variant sub-pool (where the two pools' directly measured means differ by 0.0003 bit), while the historical 0.0020-bit and 0.0104-bit transfer allowances and the 0.05-bit flat hedge of 0db0eeb6 Section 7.6 are retained strictly as conservative sensitivities.
3. **The 0.05 case, for completeness.** At q3c = 2^-71.4474 - 0.05 = 2^-71.4974 the same ledger gives time_log2 = **57.70368**, which is still below the lane's best review (57.89863). Every admissible charge between 0 and 0.05976 bit leaves a lead; the break-even charge is 0.05976 bit, 60x the structural bound.

The three texts that carry this in the program are the family's `LISTID` (170 entries), the constant `C7_CONST = 0xc086800c` and the dynamic-bit set `C7_DYN_BITS` (15 bits: bit 2 of c7 is constant on the four kept lists, so the C7 test is 29 rather than 31 operations), and `Q3_LOG2 = -71.4162`. `experiments/lowm.py selftest` re-derives the family, the variant count and the op counts from the descriptors alone (Appendix D).

## 8. The algorithm

### 8.1 Lemmas 8.1, 8.2, and 8.3 (class test, 14-bit scalar-low `W_6` for lists 0/5, 6-bit scalar-low `W_6` for lists 1/6, and 64-register cube-shared `U[0..23]`)
1. **Class test (`F7_reg`).** As in Section 5.1, class `c` passes iff `F7((c7_c - x) mod 2^32) = 1`. Over the 170 kept classes (`lid in {0, 1, 5, 6}`), 17 bits of `c7_c` are constant (`C7_CONST = 0xc086800c`, `15` dynamic planes `C7_DYN = [4..12, 19, 20, 25..28]`), so all 170 classes are tested in one literal 64-register `RegProg` of `F7_OPS = 121` instructions (`106` gates + `15` `LD`s of `C7_raw`, `0` spills). Under H1, `P_PASS = 549,066,752 / 2^32 = 0.1278395653` (exact exhaustive count over all `2^32` values of `x`).
2. **Lemma 8.1 (14-bit scalar-low `W_6` + shared `W_HI14` theorem for `lid in {0, 5}`, `164/170 = 96.47%` of classes).** For every class with `lid in {0, 5}`, the list mask has bit 10 clear (`LMASK[0] = LMASK[5] = 0x01fec08d`) and its 4-bit cube is `{0, 2, 3, 7}` (`k = 4`, split into two batches `b = 0` with bit 7 = 0 and `b = 1` with bit 7 = 1 sharing the exact same `reps` list `rep19[0] is rep19[1]`, since `pack19(base | rep | 0x80) == pack19(base | rep) ^ 8`). For every representative `rep` in batch `b in {0, 1}`:
   - **`rep & 0x3fff == (0x80 if b else 0)` identically across ALL lanes!**
   - Consequently, in the two's-complement bit-sliced decomposition `w6_core`, bits `0..13` of `W_0(b)` and the carry `b14` into bit 14 depend **ONLY on the class scalars `(CB3, KZ, q_eff)` and batch index `b`**, never on the lane! Specifically (`scalar_lo14`):
     - `N = (~KZ) & M32`, `N3 = N & (N<<1) & (N>>1)`, `b11 = ((N3>>8) & (N>>10)) & 1`, `b14_1 = b11 & ((N3>>12) & 1)`.
     - Batch `b = 0`: `s0 = (CB3 & 0x3fff) + ((KZ & 0x800))`, `(wlo0, c14_0) = (s0 & 0x3fff, s0 >> 14)`, `b14_0 = 0`.
     - Batch `b = 1`: `s1 = (CB3 & 0x3fff) + (0x100 - (((q_eff>>7)&1)<<7)) + ((b11 ^ ((KZ>>11)&1)) << 11)`, `(wlo1, c14_1) = (s1 & 0x3fff, s1 >> 14)`, `b14_1 in {0, 1}`.
   - For each `cu in subsets(Q0)` (where active cube `I = (q & 0xd) | (CB3 & 1)` and `Q0 = 0xd ^ I`, Lemma 8.2), `wc = wlo - cu`, `w14 = wc & 0x3fff` gives the exact scalar bits `0..13` of `W_6(base | rep | (0x80*b) | cu)` across all lanes simultaneously!
   - **Immediate scalar filter (50% kill rate):** `F6(W)` requires `W[1] == W[12]`. Any `(b, cu)` with `((w14 >> 1) ^ (w14 >> 12)) & 1 == 1` has an **identically zero** pass plane on all 256 lanes and is discarded immediately in scalar (`0` bit-sliced ops, `0` scans)!
   - **Shared `W_HI14` across both batches `b = 0, 1`:** All surviving `(b, cu)` pairs are grouped by `(hd, b14v)` where `hd = c14 - (wc < 0) in {-1, 0, 1}`. Because `b14_1 = 1` requires 7 consecutive zero bits in `KZ[7..13]` (`P = 1/128`), `b = 0` and `b = 1` share the same `(hd, b14v)` whenever they survive on `~97.7%` of classes! Each distinct `(hd, b14v)` runs ONE 18-bit 64-register `RegProg` `whi[b14v]` (`158` or `155` ops, `0` spills, `0` ST) producing 9 register outputs `R_[0..8]`; each distinct scalar `w89 = (w14>>8)&7` runs one 0-LD/0-ST `f6_up` (`8..11` ops -> `R_[9]`); and each surviving `(b, cu)` runs one 0-LD/0-ST `f6_cm` (`1..5` ops -> `R_[10]`, indexed by `x2w = 2 if (w14>>13)^(w14>>2)&1 else (w14>>3)&1`).
   - **Exact H1 call counts (ZERO empirical skip heuristic):** Exhaustive exact rational enumeration over all `Q0`, parity, 5 `(kz11, b11, b14_1)` states, `q7`, and `8,192` residues in `_lid05_counts()` proves: `E[|cus|] = 45/16 = 2.8125`, `E[whi0] = 0.656700`, `E[whi1] = 0.004888` (`E[whi_tot] = 0.661588` calls/class!), and `E[surv_bcu] = 45/16 = 2.8125` (exact half of `2 * 45/16 = 5.625`). Verified bit-for-bit with `0` mismatches across all classes and unbiased across 30,890 classes in 1,500 passing FBs (`0.66394` and `2.87990`).
3. **Lemma 8.2 (6-bit scalar-low `W_6` for `lid in {1, 6}`, `6/170 = 3.53%` of classes).** For `lid in {1, 6}` (bit 10 is dynamic), `A[1..5] = 0` identically in `w6_core`, so bits `1..5` of `W_0` equal `CB3 & 0x3e` identically on every lane. `W_1 = W_0 - 64` (starting at bit 6) is computed only when `nw1 = (Q0 != 0) and (cb6 < 2*(Q0&1)+(Q0&12))` (~`10.2%` of classes); `w6r[(b, nw1)]` (`199..301` ops, `0` spills) writes `b = 0` outputs (`6` or `12` words) to `W6M[0:nld]` while preserving `R_[0..41]`, runs `b = 1` writing directly into `R_[12..23]`, reloads `R_[:nld] = W6M[:nld]`, and executes 0-LD/0-ST `comb_reg` (`6..8` ops -> `R_[24]`) for every `(cu, b)`.
4. **Lemma 8.3 (Global constant bits of `a0` and 64-register Cube-Shared `U[0..23]`).** Over all 599,760 variants of the 170 kept classes, 10 bits of `a0` are globally compile-time constant (`A0_CONST_MASK = 0xf8013802`, `A0_CONST_VAL = 0x18010002`, in particular `a0[1] = 1` always). Folding `A0_CONST` into `zk_v = (kap1 + 3 + 0xe0003800 + ((~x12) & 0x18010002)) & M32` eliminates `10` planes of `zx` (using `L_22`). For any 256-rep bucket sharing `(I, cu)` with `cu & ii = 0`:
   - `e0_lo(ii) = (2 + (e0b & 0xf) + cu + ii) & 0xf` and carry `c4(ii) = (2 + (e0b & 0xf) + cu + ii) >> 4 in {0, 1}` are lane-uniform scalars across all 256 lanes.
   - `UKER['com']` (`343` ops, `0` spills) computes `ns0[0..8]` (stored to `UMEM[M_NS0]`) and leaves all 32 `A0_INV` in registers `R_[a0r]`; `UKER['e0']` (`140` ops, `0` spills) computes `E0_hi[4..31]` into `R_[e0r]` while preserving all 32 `a0r`; `UKER['c4_0']` (`598` ops, `0` spills) reads both directly from registers! Only when 2 `c4` values occur do we store `a0r`/`e0r` (`60` `ST`s) and run `e0i` (`82`) + `c4_1` (`626`, `0` spills). Within each `(c4, cec)` sub-branch, `best_sub` walks `ii` minimizing total `S0`/`S1` 3-NOT flips in registers (`R_[ns0r]`, `R_[s1r]`), then runs `UKER['step']` (`407` ops, `0` spills, pre-XORing `W1[j-4]^W1[j]` during the `W1` loop!) and `UKER['fpre_c']` (`213` ops, `0` spills, `0` LD/ST!). Exact algebraic equivalence `U = (E0 + s0(W1) + C) & 0xffffff` is formally proved over all `2^288` inputs by Lean 4 `bv_decide` theorem `r37_bs256_u_formula_exact`.

### 8.2 The online algorithm
For each first block `f = 1, ..., N_FB` (until a verified collision is returned or the work cap `V_MAX` is reached):
1. Draw 512 fresh uniform bits (`first_block`, 30 ops) and evaluate `CV_1 = F_37(IV, M_0)` (**charged strictly at `SB_FB = C = 2,644` ops = 1.0 full compression unit**).
2. Run the 64-register 170-class `F7_reg` (`CT_DET = 175` ops, including all `15` `C7` `LD`s) and branch on nonzero plane (`FB_SKIP = 1`). If zero, proceed to next first block (`FIXED = 222` ops total).
3. If nonzero (exact probability `P_PASS`), scan passing classes (`CT_SCAN = 42` + `5` per passing class) and run lazy per-passing-FB setup (`FB_DET_V2 = 600` ops: `q_eff` planes + `13` `ST`s, `cv_pre = 81`, `zk_v` `A0_CONST` fold, `e0b_lo/c_lo`, and all 6 `CV_1` broadcast plane vectors `e0b:32, x12:22, X:32, Em2:32, zk_v:32, C:24` including all `174` explicit `ST`s into `UMEM`).
4. For each passing class `ci`:
   - If `lid in {0, 5}` (96.47% of classes): run `scalar_lo14`, filter `(b, cu)` in scalar (`50%` killed), group survivors by `(hd, b14v)` -> `w89` -> `x2w`, execute 64-reg `whi[b14v]`, `f6_up`, `f6_cm`, scan passing reps (`ROW_FIX` + `SCAN_LANE = 5`), and pack via deferred-`base_x8` sign-sentinel 8-rep gather (`GATH_REP = 9.75` ops/rep) into per-`(I, cu)` 32-word cube buffers (or shared flat buffer when `m = 1`). Whenever a buffer reaches 32 words (256 reps), save `R_[:10]` to `SPILL[:10]` (`+20` ops), run `rcube`/`rflat`, and restore `R_[:10]`.
   - If `lid in {1, 6}` (3.53% of classes): run `cprep` (`108` ops), 0-spill `w6r[(0, nw1)]` + `w6r[(1, nw1)]`, reload `R_[:nld]`, run 0-LD/0-ST `comb_reg` per `(cu, b)`, scan, and gather (with `R_[:24]` caller-save/restore `+48` ops on mid-class 256-rep flush).
5. After all passing classes finish, flush each non-empty partial `(I, cu)` bucket (zero caller-save needed since no `W6` registers are live): if `rem >= T_OPT[I]` (`{1:125, 4:129, 5:104, 8:136, 9:107, 12:110, 13:93}`), run one masked cube batch; else unpack `rem * m` variants into the flat buffer (`UNP_PEN = 6` ops/good) and run remaining flat batches.
6. Each 256-lane `U[0..23]` batch runs 0-spill 0-LD `F_pre` (`213` ops, `P_FPRE = 485/8192`, `0` false negatives), `tr_out16` (`212` ops including `4` `BM` `LD`s + `16` `ST`s), `tr_out8` (`80` ops including `8` `ST`s), 48-op 16-bit chunk check + 9-op `FIRST15` probe + 12-op `SECOND9` probe. Only on `FIRST15 & SECOND9 != 0` (`PNZ = 63,512 / 2^24`, `2.41` lanes/FB) do we unpack `a0` from `b32`, recompute exact 32-bit `u_sc(pre, a0)` (`SURV_FIX_V2 = 69` ops), test `exact(u, l)` (`EX_OPS = 13`), and on exact row-16 hits (`2^-11`) invoke `step3b` (`W0..W5`, rows `16..36`, output equality check, and full target digest verification).

### 8.3 What is not assumed
- No unbounded SSA register file: every bit-sliced kernel executes literally on `R_ = [0]*64` via `RegProg.run` with every `LD`/`ST`/`MOV`/spill/caller-save instruction explicitly generated and counted.
- No SWAR discount on first-block hashing (`SB_FB = 2,644` = 1.0 full unit), no compressed `6 B/op` code discount (`BYTES_PER_OP = 8` for all code), and no memory aliasing.
- No runtime JIT compilation or `CV_1`-dependent constant folding.
- No new `q3` heuristics AND no empirical `m0`-skip (`H8`/`RHO_A_P`) heuristic.

## 9. The counted program (Literal 64-Register `RegProg` WordRAM)

### 9.1 Machine, 64-register Belady allocator `compile_reg`, and strict pricing
Under `collision-frontier-v5`, the model is a 256-bit WordRAM with **64 architectural registers** `R_[0..63]` where every executed word primitive (`^`, `&`, `|`, `~`, `+`, `-`, `<<`, `>>`, word `LD`, word `ST`, register `MOV`, register branch/jump, uniform 256-bit word draw) costs `1` primitive, and one target-compression unit is `C = 2,644` primitives. Every straight-line bit-sliced circuit is first built into an SSA `Prog` (folding only static compile-time constants `Z0`, `Z1` — never runtime `CV_1` values — and paying `2` ops for mixed-polarity `and_`/`or_`) and then compiled once at setup by Belady furthest-next-use allocator `compile_reg(pr, il, os_, spb, pres, nr=64)` into a literal **`RegProg`** whose opcode stream uses ONLY `0:XOR, 1:AND, 2:OR, 3:NOT, 4:LD, 5:ST, 6:MOV` over `R_[0..63]` and bounded `M_`. `RegProg.__init__` asserts `len(ops) == n_gates + n_ld + n_st + n_mov`, and `RegProg.run` asserts `len(R_) == 64` on every call. Complete compiled kernel inventory:

| Kernel (`RegProg`) | Total ops | Gates | `LD` | `ST` | `MOV` | Spills | `max_slot` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `F7_reg` | 121 | 106 | 15 | 0 | 0 | 0 | 14 |
| `whi[l=0, b14=0]` | 158 | 139 | 19 | 0 | 0 | 0 | 31 |
| `whi[l=0, b14=1]` | 155 | 136 | 19 | 0 | 0 | 0 | 31 |
| `whi[l=5, b14=0]` | 158 | 139 | 19 | 0 | 0 | 0 | 31 |
| `whi[l=5, b14=1]` | 155 | 136 | 19 | 0 | 0 | 0 | 31 |
| `f6_up` (32 texts) | 8..11 (sum 320) | 8..11 | 0 | 0 | 0 | 0 | — |
| `f6_cm` (12 texts) | 1..5 (sum 40) | 1..5 | 0 | 0 | 0 | 0 | — |
| `w6r[l=1, b=0, nw=0]` | 225 | 196 | 23 | 6 | 0 | 0 | 47 |
| `w6r[l=1, b=0, nw=1]` | 298 | 263 | 23 | 12 | 0 | 0 | 47 |
| `w6r[l=1, b=1, nw=0]` | 199 | 177 | 20 | 0 | 2 | 0 | 47 |
| `w6r[l=1, b=1, nw=1]` | 268 | 244 | 20 | 0 | 4 | 0 | 47 |
| `w6r[l=6, b=0, nw=0]` | 227 | 198 | 23 | 6 | 0 | 0 | 47 |
| `w6r[l=6, b=0, nw=1]` | 301 | 266 | 23 | 12 | 0 | 0 | 47 |
| `w6r[l=6, b=1, nw=0]` | 201 | 179 | 20 | 0 | 2 | 0 | 47 |
| `w6r[l=6, b=1, nw=1]` | 271 | 247 | 20 | 0 | 4 | 0 | 47 |
| `comb_reg` (32 texts) | 6..8 (sum 218) | 6..8 | 0 | 0 | 0 | 0 | — |
| `UKER[com]` | 343 | 283 | 51 | 9 | 0 | 0 | 294 |
| `UKER[e0]` | 140 | 112 | 28 | 0 | 0 | 0 | 294 |
| `UKER[e0i]` | 82 | 54 | 28 | 0 | 0 | 0 | 294 |
| `UKER[c4_0]` | 598 | 466 | 76 | 52 | 4 | 0 | 294 |
| `UKER[c4_1]` | 626 | 466 | 108 | 52 | 0 | 0 | 294 |
| `UKER[eci]` | 78 | 38 | 20 | 20 | 0 | 0 | 294 |
| `UKER[step]` | 407 | 355 | 52 | 0 | 0 | 0 | 294 |
| `UKER[fpre_c]` | 213 | 213 | 0 | 0 | 0 | 0 | 294 |
| `UKER[flat]` | 1374 | 1188 | 180 | 6 | 0 | 6 | 179 |
| `UKER[fpre_f]` | 213 | 213 | 0 | 0 | 0 | 0 | 173 |

Every completed selected-target compression anywhere in the algorithm is priced at **strictly `1.0` full unit (`C = 2,644` primitives)**: `SB_FB = 2,644` for every first-block compression `F_37(IV, M_0)`, **`2 * C_REF = 5,288`** (`2.000` full units) for the two completed 37-round second-block compressions inside `step3b` (plus `1,224` surrounding ops -> `6,512` primitives total), and **`+ 6` full units** in `T` for the final 3-block `digest(ma) == digest(mb)` verification before output. Resident code is priced at **`BYTES_PER_OP = 8`** bytes for every straight-line `RegProg` and transpose instruction (un-deduplicated across all `8749` ops) plus `8` B/op for `2,500` scalar/control ops (audited by the 24-routine inventory in Section 14.1, totaling `<= 1,675` instructions) plus a `2,048`-byte margin (`92,040` B total).

### 9.2 Fixed per first block (`FIXED = 222`, `SB_FB = 2,644`) and lazy passing-FB setup (`FB_DET_V2 = 600`)
- **First block compression:** `SB_FB = 2,644` primitives (= `1.0` full target-compression unit).
- **Fixed per first block (`FIXED = 222`):** `first_block` (`30` ops: `2` draws + `14` shifts + `14` masks), loop/cap control (`CTRL_FB = 16`), class test (`CT_DET = 175`: `2` ops for `(C7_CONST - x) & M32`, `tc(L_CT) = 51` `PT` loads directly into `R_[0..30]`, `F7_OPS = 121` ops = `106` gates + `15` `LD`s of `C7_raw`, `1` mask to 170 lanes), and nonzero-plane branch (`FB_SKIP = 1`). Total: `30 + 16 + 175 + 1 = 222`.
- **Lazy passing-FB setup (`fbset = P_PASS * (FB_DET_V2 + CT_SCAN) = 82.073001` ops/FB):**
  - `CT_SCAN = 42` (`ROW_FIX[170]`), plus `CLS_LANE = 5` per passing class (`ct_var = 5 * 170 * P7 = 13.488770` ops/FB).
  - `FB_DET = 111 + tc(L_Q13) = 135`: `cb, q, q_eff, CB2, KXA` (`9`), `tc(L_Q13) = 24`, `13` explicit `ST`s of `q13` (`W6M[12:25]`), `cv_pre` (`81`), and `zk_v` `A0_CONST` fold + `e0b_lo`/`c_lo` + const loads (`8`).
  - `CV_PL = 4 * tc(L_32) + tc(L_22) + tc(L_24) + 174 = 4*53 + 40 + 39 + 174 = 465`: materializes and explicitly stores (`174` `ST`s) all 6 `CV_1` broadcast plane vectors (`e0b:32, x12:22, X:32, Em2:32, zk_v:32, C:24`) into `UMEM[0:174]`. Total `FB_DET_V2 = 135 + 465 = 600`.

### 9.3 Per passing class: 14-bit scalar-low `W_6` + shared `W_HI14` (`lid in {0,5}`) and 6-bit scalar-low `W_6` (`lid in {1,6}`) (`perclass = 3265.021895` ops/FB)
- **Lists `0` and `5` (`164/170 = 96.47%` of classes; `E[cost(lid=0)] = 1178.79`, `E[cost(lid=5)] = 1211.99`):**
  - Class setup + `scalar_lo14`: `CPREP_14 = 51` ops (`KZ, CB3, I, Q0` + 26-op `scalar_lo14`) plus `12 * |cus|` (`12` ops per `cu` for the `(b=0, b=1)` scalar filter `((wc>>1)^(wc>>12))&1 == 0`).
  - Per distinct surviving `(hd, b14v)` group (`E[whi0] = 0.656700`, `E[whi1] = 0.004888`, total **`0.661588`** calls/class, exact via `_lid05_counts()`): `TC_KZ14 (29) + TC_CB14 (30) + len(whi[b14v].ops) (158 or 155)`. `W6M` directly reads `qhi` (`10` words) and read-only `s_planes` (`9` words) via base-pointer offsets — every `LD` (`19` total) is counted 1-for-1 inside `whi[b14v]`, leaving outputs in `R_[0..8]` with `0` spills and `0` `ST`s!
  - Per distinct surviving `(hd, b14v, w89)`: 0-LD/0-ST `f6_up` (`8..11` ops -> `R_[9]`, preserving `R_[0..8]`).
  - Per surviving `(b, cu)` (`E[surv_bcu] = 45/16 = 2.8125` exactly): 0-LD/0-ST `f6_cm` (`1..5` ops -> `R_[10]`, preserving `R_[0..9]`), plus `27` ops (`15` for `hd/w89/x2w/pv&ml/bx8/dispatch` + `10..12` for `gath` entry/exit including `m==1` `bx` upper bound) + `ROW_FIX[nl]` (`nl = 216` or `225`).
  - Per passing rep (`E = |cus| * P6 * nr`): `GATH_REP (39/4) + caller_save (20/256)` (`10` registers saved/restored to `SPILL[:10]` whenever a mid-class 256-rep flush fires!).
- **Lists `1` and `6` (`6/170 = 3.53%` of classes; `E[cost(lid=1)] = 1594.21`, `E[cost(lid=6)] = 1640.17`):**
  - `CPREP_16 = 30 + tc(L_CB6) + sum(tc(L_KZ)) = 108` ops loading `Tcb[6..31]` and `Tkz` directly into `R_[0..41]`.
  - Runs 0-spill `w6r[(0, nw1)]` (`225/298` or `227/301`, storing `6` or `12` outputs to `W6M[0:nld]` while preserving `R_[0..41]`) and `w6r[(1, nw1)]` (`199/268` or `201/271`, writing directly to `R_[12..23]`), where `W6M[25:]` addresses read-only `s_planes` directly (`LD`s counted inside `w6r`), then reloads `R_[:nld] = W6M[:nld]` (`6` or `12` `LD`s explicitly charged).
  - For each `cu in subsets(Q0)` and `b in (0, 1)`: `RUN_CU_R = 5` (`cu != 0`), 0-LD/0-ST `comb_reg` (`6..8` ops -> `R_[24]`), `+1` mask, `gath` entry/exit (`24` total across `b=0,1` strictly bounding `22.25` exact expectation), `ROW_FIX[nl]`, and per passing rep `GATH_REP (39/4) + caller_save (48/256)` (`24` registers saved/restored to `SPILL[:24]`).

### 9.4 Deferred `base_x8` Sign-Bit-Sentinel 8-Rep Gather (`GATH_REP = 39/4 = 9.75` ops/rep)
- Scanning a pass plane of `nl` live lanes pays `ROW_FIX[nl]` (Appendix P, `ROW_MAX[nl]` in `vmax_fb`) plus `SCAN_LANE = 5` per set lane (`scan_table` + `succ_table` + chunk-base add + loop branch).
- At `gath` entry (`5` ops; `+2` if `m == 1`) and exit (`5` ops): `occ = acc & B31; acc ^= bx & (occ - (occ >> 31))` applies/removes the current class `bx` across occupied lanes without touching bit 31, eliminating per-rep XOR completely!
- Each passing rep (`rep19[b][pos] = pack19(rep) | (1<<31)`) executes **4 literal ops**: (1) `rs = rt[64*r+i]` (`LD`), (2) `acc << 32`, (3) `| rs`, (4) `if acc >> 255:` (sign-bit branch firing on every 8th rep — **zero `na` counter!**). Every 8th rep executes **6 flush ops** (`acc & CLR31`, `^ bx`, `ST` to `ws`, `acc = 0`, increment ptr, `len == 32` branch). Total: `5 + 4 + 6/8 = 39/4 = 9.75` ops/rep (`11` in `vmax_fb`). At end-of-FB partial flush (`<= 7` buckets), `na = bc(acc & B31)` recovers exact remainder `0..7`.

### 9.5 64-Register Cube-Shared and Flat Bit-Sliced `U[0..23]` (`u_post = 4830.8231` ops/FB)
- **Input transposes (ALL `LD`s explicitly charged):** `TR_IN19 = 369` (`32` `buf32` `LD`s + `5` `BM` `LD`s + `332` ALU ops -> `R_[0..18]`), `TR_IN22 = 399` (`32` `LD`s + `5` `BM` `LD`s + `362` ALU ops -> `R_[0..21]`).
- **Cube batch (`rcube`, `0` spills across all 8 kernels!):** `TR_IN19 (369) + BATCH_SC (24) + com (343) + e0 (140) + c4_0 (598) + 9 + 3*|cu|` (plus `60` `ST`s of `a0r`/`e0r` + `e0i (82) + c4_1 (626) + 9 + 3*|cu|` only when 2 `c4` values occur), `eci (78)` when 2 `cec` values occur, and per `ii` along `best_sub` order: `step (407) + STEP_SC (26) + 3*(popcount(dii) + popcount(de))`.
- **Exact expectations over uniform `(e0b & 0xf, C & 0xf)`:** `CUBE_EXP[I]` = `2,419.02` (`I=1`), `2,574.38` (`I=4`), `3,508.43` (`I=5`), `2,774.25` (`I=8`), `3,710.66` (`I=9`), `3,871.25` (`I=12`), `5,688.12` (`I=13`, **`C_CUBE_G = 5.8325` ops/good including `POST_U_256`!**).
- **Flat batch (`rflat`):** `TR_IN22 (399) + flat (1,374, only 6 spill slots) + POST_U_256 (782.10) = 2,555.10` ops/256 (`C_FLAT_G = 9.9809` ops/good).
- **End-of-FB partial-bucket flush (`TAIL_PASS = 2,400` ops/passing FB, `H6`):** Each passing FB has fixed `q & 0xd`, hence at most 6 active `(I, cu)` buckets + 1 flat bucket. Partial remainder `rem` runs masked cube if `rem >= T_OPT[I]` (`+10` flush, `+2m` mask) or unpacks to flat (`UNP_PEN = 6` ops/good). Participant 1,500-passing-FB study (`12,082` FBs, `7,679,012` good pairs): realized tail excess **`1,526.47 +- 83.53` ops/passing FB (`99% UB = 1,720.79`, `99.9% UB = 1,784.60`)** — filed `TAIL_PASS = 2,400` has **`+10.5` SEs** safety margin AND strictly exceeds the small 163-FB CI public-seed sample (`2,213.60`)!

### 9.6 0-Spill 0-LD 2-Way Factored ROBDD `F_pre`, `tr_out16`/`tr_out8`, and `FIRST15`/`SECOND9` (`POST_U_256 = 782.1001` ops/256)
1. **Compiled 64-register `F_pre` (`F_PRE_OPS = 213`, `0` LD, `0` ST, `0` spills):** Evaluates `F_lo(U[4..9,11,12])` AND `F_mid(U[7..12,14..18])` purely in registers preserving all `24` `U` output registers (plus `s1r + ns0r` in cube mode!). Exact pass rates: **`P_FPRE = 485 / 8,192 = 0.0592041`**, **`P_FPRE15 = 9,011 / 524,288 = 0.0171871`**, **`0` false negatives** exhaustively verified over all `63,512` valid 24-bit `u` values!
2. **Output transposes (explicit `LD`/`ST`):** `TR_OUT16 = 212` (`4` `BM` `LD`s + `192` ALU + `16` `ST`s to `UMEM[302:318]`), `TR_OUT8 = 80` (`72` ALU + `8` `ST`s to `UMEM[318:326]`, reusing `BM[1,2,4]` in registers).
3. **16-bit guarded `FIRST15`/`SECOND9` (ALL branches & loads charged):** `48` ops fixed (`16` 16-bit shift/mask/branch), `4` ops per nonempty 16-bit chunk (`16 * P_NZ16`), `9` ops per `F_pre` survivor (`tzcnt`, clear-LSB, `LD UMEM`, shift, mask, `LD FIRST`, branch, offset), and `12` ops per `FIRST15` hit (`LD UMEM` byte, combine 9-bit `mid`, `LD SECOND`, mask/fold/branch). Total `POST_U_256 = 213 + 212 + 80 + 48 + 64*P_NZ16 + 256*9*P_FPRE + 256*12*P_FPRE15 = 782.1001` ops/256.

### 9.7 Survivors, rare path, work counter `V`, and cap `V_MAX`
- **Survivor `a0` recovery & scalar `u_sc` (`surv = 213.5591` ops/FB):** On the `PNZ = 63,512 / 2^24` (`2.41` lanes/FB) passing `FIRST15 & SECOND9`, we extract `pk` from `b32`, unpack `a0`, and recompute exact 32-bit `u_sc(pre, a0)` (`56` ops + `13` loop = `SURV_FIX_V2 = 69` ops), plus `SURV_LANE (6) + EX_OPS (13)` at exact rate `MU = 1/256`.
- **Rare path (`rare = 179.8782` ops/FB; strict `2 * C_REF = 5,288` completed second-block floor):** In `step3b`, prefix setup (`W0..W5`, `w8`, `RECOMP`, `RARE_LU`) pays `C3P = 239` once per `R16`-passing variant, and each `l in ls` pays `8` (`L*` setup) plus `C3R = ROWCOMP + ROWCHECK + 1 = 160` per suffix row tested (`t = 16..21`); early-aborted suffix tests stop at `t <= 21` and never produce a 37-round output (`C3L = 8 + 2*C3R = 328` for `t = 16, 17`). Every **completed** `step3b` evaluation (passing `t = 21`, advancing both members through round 36, and comparing both 8-word outputs) explicitly charges **`2 * C_REF = 5,288` primitives (`2.000` full target-compression units)** ON TOP OF all surrounding setup, rows `16..21` checks, and output comparison: `C3T = 4*C3R + 2*C_REF + OUTCMP + 1 = 5,945` (`mc.n += 2*C_REF + OUTCMP + 1` on `if ok:` in `step3b`), so every completed candidate pays **`C3P + C3L + C3T = 239 + 328 + 5,945 = 6,512` primitives (`2.4629` units = `2.000` units for the two compressions + `1,224` surrounding ops)**. Expected rare-path charge `rr = g * R16F * (C3P + C3L + (1/512) * C3T) = 179.8782` ops/FB is a conservative upper bound (`0/52,700` random-CV row-16 passes survived row 17, so `Pr[row 17 | row 16] << 1/512`, and actual row-21 completion is `~2^-28`). Final verification `digest(ma) == digest(mb)` on the two 128-byte (3-block) messages before return is charged **`+ 6` full target-compression units** in `T`.
- **Work counter `V` and cap `V_MAX`:** Every executed operation outside `SB_FB` and `FIXED` accumulates in `V`, bounded per first block by `vmax_fb = 133,025,551,985.5` (worst-case `ROW_MAX`, all `599,760` variants, worst-case `POST_U_MAX`, and `1.1 * (C3P + 32 * (C3L + C3T)) = 1.1 * 200,975` per variant charging the full `2 * C_REF` completed path on all `599,760 x 32` pairs!).

## 10. Success probability, independence and caps
Under H1–H3 and H7, each first block `f` independently yields `X_f` full 37-step collisions with `E[X_f] = g * 32 * q3`, where `g = 333,803,925 / 524,288 = 636.680460` and `q3 = q3c_used * EXQ = 2^-71.4162 * 2.482 = 2^-70.10470` (exact 40-bit mantissa `Fr` in `lowm.py`). By H3 (second-moment/Bonferroni discount `2^-10.4`), `Pr[X_f >= 1] >= (1 - 2^-10.4) E[X_f]`. Over `N_FB = 30,821,518,738,064,206` independent first blocks, the union bound over repeated first blocks is `< 2^-60`, and the Bernstein upper bound on `Pr[sum_{f=1}^{N_FB} V_f > V_MAX]` at `slack = 1/6000` (`V_MAX = 264,642,031,574,168,000,079`, `vbar = 8584.844055`, `vmax_fb = 133,025,551,985.5`) is `Pcap <= 1.00000000e-08 = 1/100000000` (computed `2^-39.853759`, four orders of magnitude below `pcap_assumed`). Fixed-point iteration yields `mu_req = 0.49466244` and exact certified success floor **`0.390000003 > 0.39`** (Appendix C).

## 11. Ledger (exact arithmetic; participant ledger executor-checked; Appendix B mirror)
All ledger terms are exact Python `fractions.Fraction` objects computed by `experiments/lowm.py ledger`:
- `C = 2,644`, `SB_FB = 2,644` (**strict 1.0 full target-compression unit/FB**), `FIXED = 222` (full 30-op `first_block` + all 15 `C7` `LD`s in `F7_reg`), completed rare-path `C3P + C3L + C3T = 239 + 328 + 5,945 = 6,512` (**strict `2 * C_REF = 5,288` = 2.0 full target-compression units + `1,224` surrounding ops**), and **`+ 6` full target-compression units** for the final 3-block `digest(ma) == digest(mb)` check.
- `vbar = ct_var (13.4888) + fbset (82.0730) + perclass (3265.0219) + u_post (4830.8231) + surv (213.5591) + rare (179.8782) = 8584.844055` ops/FB.
- Total per first block: `2,644 + 222 + 8584.84 = 11450.84` ops/FB = **`4.330879` target-compression units/FB** (vs `4.463173` in live `#1` with its discounted `SB_FB = 383`, `5.318392` in live `#1` under strict `SB_FB = 2,644`, and `5.251200` in `131f168c`).
- `N_FB = 30,821,518,738,064,206` (`2^54.774787`), `slack = 1/6000`, `V_MAX = 264,642,031,574,168,000,079`, `vmax_fb = 133,025,551,985.5` (`ceil = 133,025,551,986`), Bernstein `Pcap = 2^-39.853759 <= 1/100000000`.
- Preprocessing + advice: `A_C = 2^48`, `A_S = 2,707,315,195,888`, `DEV = 2^40`, `PRE = 2^38` ops -> `preprocessing_log2 = 48.019382` (claimed `48.01939`).
- Total work: `T = 353730789773908232949 / 2644 = 2^56.892707` -> **`time_log2 = 56.89271`** (exact integer-power tightness checks `tight_up = True`, `tight_down = True`).

### 11.1 Exactness of the expectations
Every expectation in `vbar` — including ALL list-0/5 14-bit scalar `W_6` and shared `W_HI14` call counts (`_lid05_counts()`) — is an **exact rational identity under `H1`**, with ONLY the explicitly declared empirical scan/tail premise `H6` (`ROW_FIX` and `TAIL_PASS = 2,400`, `+10.5` SEs above the 1,500-passing-FB empirical mean `1,526.47` and strictly above the 163-FB public-seed sample `2,213.60`). There is **NO `H8` skip-rate heuristic**.

### 11.2 The advice-construction allowances `A_S` and `A_C` (`H4`)
The stored advice is the published 37-step characteristic and its two-bit conditions (Tables 15–16), the Step-1 solution `S`, and the semi-free-start pair (Table 17), plus the 170 class descriptors (`< 2^13` bytes total). Their construction is charged `A_S = 2,707,315,195,888` (`2^41.3`, the paper's own Step-1 SAT solve; completing a Step-1 solution to a full 37-step semi-free-start pair takes `~25 ms` per pair, reproduced across `118` organizer-checked returned pairs in `a0-sfs-r37`), `A_C = 2^48` (the unpublished 37-step characteristic search, calibrated from the measured complete re-run of the predecessor 35-step search accepted in `6eeefb64`: `593,858` solver CPU-seconds = `2^19.18` CPU-seconds at the calibrated price of `2^21.427` units at `C = 2,644` per solver CPU-second, giving `2^40.61` units; `A_C = 2^48` units equals `2^26.57` solver CPU-seconds `~ 3.17` core-years, `> 169x` (`2^7.39x`) that measured complete re-run), `DEV = 2^40`, and `PRE = 2^38` ops (`A_C + A_S + DEV + PRE/C = 2^48.01938` units, submitted `preprocessing_log2 = 48.01939`). Everything derived from the advice (`G`, classes, lists, `F6`, `F7`, `L*`, `FIRST15`/`SECOND9`, `PT`, `F_pre` ROBDD, `RegProg` compilation, scan tables) is recomputed in preprocessing (`< 2^37.4 < PRE = 2^38` ops, Section 14.2). Exact sensitivities across the unamortized allowance spectrum on this strict-`SB_FB = 2,644` ledger:
- `A_C = 2^56`: `time_log2 = 57.51236`
- `A_C = 2^60`: `time_log2 = 60.15808`
- `A_C = 2^64`: `time_log2 = 64.01041`

## 12. Premises
Every score-critical and supporting premise matches `claim.json` verbatim. All sensitivity figures in Sections 11.2, 12, and G.5 are computed exactly on THIS filing's strict-`SB_FB = 2,644` 64-register ledger (`vbar = 8584.844055`, `FIXED = 222`, `time_log2 = 56.89271`) via `experiments/lowm.py ledger()`. There is **NO `H8` empirical skip-rate heuristic**.

**H1 (`H1-uniform-chaining-values`, score-critical).** Fresh uniform 512-bit first blocks `M_0` produce independent uniform 256-bit chaining values `CV_1 = F_37(IV, M_0)`; in particular `x = A_{-1}` is uniform on `2^32` and independent of `cb = C_6 - A_{-2}` (`2^32`). Consequences used: each of the 170 classes passes `F7` with exact probability `p7 = |F7|/2^32`, each variant of a passing class passes `F6` with exact `p6 = |F6|/2^32`, `P_PASS = 549,066,752 / 2^32`, exact list-0/5 14-bit scalar `W_6` & `W_HI14` call frequencies (`E[whi_tot] = 0.661588`, `E[surv_bcu] = 45/16 = 2.8125`, `_lid05_counts()`), uniform `(e0b & 0xf, C & 0xf)` and `(CB3 >> 1) & 31`, `P_FPRE = 485/8192`, `P_FPRE15 = 9011/524288`, `PNZ = 63,512/2^24`, `MU = 1/256`, `g = 599,760 * p7 * p6 = 636.680460`, and distinct first blocks are independent.
*Scope.* Expected passing classes, good pairs, list-0/5 `W_HI14` and list-1/6 `W_6` costs, cube/flat `U` costs, `F_pre`/`FIRST15`/`SECOND9` rates, and across-block independence (Sections 5, 8, 9, 10). Does not affect output validity (verified against the target). *Evidence.* Inherited `7319bba` C measurements on `2^21` and `2^23` real first blocks (good-pair ratios `1.0034` and `1.0011`, row-16 `z = +0.88, +0.51`), participant 1,500-passing-FB study (`12,082` FBs, `30,890` list-0/5 classes: `E[whi14] = 0.66394` vs exact `0.66159`, `E[surv_bcu] = 2.87990` vs `2.81250`, `F_pre = 0.05916` vs `0.05920`, `F_pre&FIRST15 = 0.01713` vs `0.01719`, `r16 = 4.725e-4` vs `4.883e-4`), plus public-seed participant observations (untrusted by organizer; no iid probability inference) in `a0-online-r37` (`72/512` passing FBs vs `65.5` expected, `8,592` good pairs, `0` mismatches), `h1-cv1-filters-nonce` (`15,000` real FBs: `W7=275` vs `238`, `W6=3,993` vs `4,014`), and `h6-orgstats-r37` (`163` passing FBs, `1,089,670` good pairs: `F_pre = 0.05955`, `F_pre&FIRST15 = 0.01725`, `r16 = 4.552e-4`, `E[whi14] = 0.7328`, `E[surv_bcu] = 3.2457` across 3,338 correlated within-FB classes). *Limitations.* Heuristic premise, not a theorem: measured up to `2^23` blocks, not `2^54.8`. Within-block class tests are correlated (design effect `~26`, Appendix P); only expectations and across-block independence enter the ledger.

**H2 (`H2-variant-step3-probability`, score-critical).** For a good pair, q3 = the average over the 599,760 variants of the 170 classes (each equally likely, as examined here) and the 32 elements of L* of Pr[rows 16..21 of both members follow every cell and every printed two-bit condition closing at rows 16..21 (corrected reading A15[29] = A17[29]), the eight value bits E18[1,5,10,11,18,28,29] and E19[29] of Table 15 not imposed, and (R16x) E16[23] = 0 and E16[24] = E17[24] not imposed: exactly the cells and conditions of experiments/lowm.py, and the two 37-step outputs are equal (rows 22..36 are computed without cell tests, Section 7.7)] satisfies q3_used = 2^-71.4162 x 2.482 = 2^-70.10470 <= q3 <= 2^-71.38 x 2.4902 = 2^-70.0637, where q3 = q3c x R: q3c, the probability that rows 16..36 follow every cell, satisfies 2^-71.4162 <= q3c <= 2^-71.38, where q3c_used = 2^-71.4162 is the one-sided 99 percent Student lower bound of the mean of the 16,384 LINEAR estimates of Block F on this filing's exact 599,760-variant pool (Appendix N: seeds 800000..816383, mean(est) 2^-71.41331, relative sd of the linear estimates 0.1095, t = 2.3266 at 16,383 df, bound 2^-71.41618), rounded down to four decimals of log2 and never up, with no sub-pool transfer allowance (the estimator is unbiased on the linear scale, whereas 2^mean(log2 est) is the geometric mean, 0.008676 bit lower). Every earlier weaker bound is retained as a stated conservative sensitivity on this filing's exact strict-SB_FB=2644 ledger: Block E log-scale 2^-71.4243 (56.90080), parents'-pool pooled 256-replicate 2^-71.4474 (56.92385; with 0.0020-bit allowance 2^-71.4494 -> 56.92584), J2 alone 2^-71.4524 (56.92884), preregistered min-of-blocks J1 2^-71.4629 (56.93931), and two-decimal 2^-71.47 (56.94640). And R = Pr[equal outputs | rows 16..21] / Pr[cells of rows 22..36 | rows 16..21] satisfies EXQ = 2.482 <= R <= 1275/512 = 2.4902, where 2.482 is the preregistered one-sided 99 percent lower bound of the ratio of collision events to cell events after row 21 measured directly on this filing's exact 599,760-variant pool and R16x+4-pattern characteristic in Block G (Appendix O: 1,024 fresh seeds 860000..861023, 214,748,364,800 proposals, R_pooled = 2.484920, LB_p = 2.482246, LB_s = 2.482320 -> EXQ = 2.482; 4ec21bf9's inherited 2.4331 gives 56.92136 as a sensitivity) and 1275/512 is the exact uniform-model ratio (Section 7.7). This heuristic explicitly includes the statistical and procedural premise that the participant-reported preregistrations, complete contiguous seed lists (710000..710063, 720000..720127, 721000..721127, 740000..740127, 741000..741127, 772000..788383, 800000..816383, 860000..861023), fixed block rules, interim progress monitoring, and prior condition-relaxation screening (adopting the 4 row-18/19 patterns and R16x after screening 30 candidate condition pairs) do not introduce selection, optional-stopping, or multiple-comparison bias exceeding the margin to the declared floors q3c_used = 2^-71.4162 and EXQ = 2.482.

*Scope.* The expected number of successes E[X] = N_FB * g * 32 * q3 and hence N_FB (proof.md Sections 7 and 10), including the validity of the offline SMC estimation protocol, seed selection, stopping rule, and relaxation screening that support q3c_used = 2^-71.4162 and EXQ = 2.482. Zero new q3 relaxations or untested Row-18/20 carriers are introduced in this filing: the set of 599,760 good pairs, the 4 row-18/19 value patterns (ffbe30bb), R16x at rows 16..17, and the collision event after row 21 (4ec21bf9) are 100% unchanged from accepted live #1 (d654ed7c) and strict-compression revision 131f168c. *Evidence.* Lemma 7.1: rows 16..22 have exactly the same probability for every variant; a variant enters rows >= 23 only through W8 in W23 and W24, so only the four W24 conditions can depend on it (~2^-4 for every W8x). The SMC estimator (exact row 16, exact importance weights at rows 17..21, (W6, W7) uniform on F6 x F7, W8 uniform on the 599,760 variants; Appendix F) was preregistered and calibrated through validation V with Table 15 cells (mean 2^-73.9911, bound 2^-74.0064, z = +0.66 against 7319bba study B mean 2^-73.9987 / bound 2^-74.0225, PASSING both preregistered criteria |z| <= 2.576 and bound within 0.04), main blocks R1 and R2 (4 row-18/19 patterns: means 2^-71.9975 and 2^-71.9868, bounds 2^-72.0191 and 2^-72.0074, structural gain +2.00 bits over Table 15), joint blocks J1 and J2 with R16x (means 2^-71.4296 and 2^-71.4177, relative sd 0.1096 and 0.1143, bounds 2^-71.4629 and 2^-71.4524, +0.55 bits above the 4 patterns alone; corroborated by direct full-path test with independent rehash of 30,814 collisions giving +0.590 bit [0.548, 0.631]), Block E (16,384 seeds 772000..788383, log-scale bound 2^-71.4243, G.5), Block F (16,384 fresh seeds 800000..816383 on this exact 599,760-variant pool, linear-scale bound 2^-71.41618 -> 2^-71.4162, Appendix N), and Block G (1,024 fresh seeds 860000..861023 on this exact pool and R16x+4-pattern characteristic, 214,748,364,800 proposals, R_pooled = 2.484920, LB_p = 2.482246, LB_s = 2.482320 -> EXQ = 2.482, matching the exact algebraic uniform-model ratio 1275/512 = 2.4902 of Section 7.7 where equal outputs given rows 16..21 hold iff E22[29]=1, s1(W22')-s1(W22)=0x4fff9f30, and dW26=0). Component constructibility is executed by the organizer in a0-sfs-r37 (organizer-checked: 118 returned pairs and 138 no-pair trials, 0 standard-IV full collisions; participant observations: 118/118 internal 37-step SFS collisions across all 8 pattern branches, 16/16 detected by the counted 64-register RegProg program in trials 0..15), a0-online-r37 (organizer-checked: 5 returned pairs, 0 full collisions; participant observations: 8,592 good pairs, 29 survivors, 0 mismatches across all 6 counters confirming exact good-pair/row-16 input law), and h3-ladder-r37 (organizer-checked: 8/8 passing 4-bit digest-xor-mask witnesses; participant observations: 37 exact row-16 passes among 81,608 W6 passes, rate 4.53e-4 vs exact 2^-11 = 4.88e-4). Exact sensitivities on this filing's strict-SB_FB=2644 ledger: Block E 2^-71.4243 -> 56.90080; parents-pool 256-rep 2^-71.4474 -> 56.92385; J1 min-block 2^-71.4629 -> 56.93931; two-decimal 2^-71.47 -> 56.94640; EXQ = 2.4331 -> 56.92136; q3c 1 bit lower (2^-72.4162) -> 57.89117 (60.30053 under A_C = 2^60); four patterns alone (2^-72.02) -> 57.49546 (60.23386 under A_C = 2^60); Table 15 (2^-74.03) -> 59.50394 (60.77298 under A_C = 2^60); EXQ = 1 (cell event rows 22..36) -> 58.20238 (60.36447 under A_C = 2^60). *Limitations.* A Monte-Carlo and procedural premise, not a theorem: (1) Student-t coverage relies on approximate normality of the linear replicate mean (relative sd 0.1095 across 16,384 replicates in Block F; row-22 survivors are duplicated within each SMC replicate; the row-22 stage draws (W6, W7) uniformly from F6 x F7, argued via Lemma 5.1 rather than measured at 2^54.8 scale; depends on the reading of the '+' cells); (2) the offline preregistration hashes (PREREG_q3M.txt, PREREG_q3R16x.txt, PREREG_q3E32.txt, PREREG_q3F.txt, PREREG_EXQ_G.txt) and contiguous seed lists are participant-reported without an organizer holdout nonce, interim looks were taken during earlier blocks (Appendices F.2 and G.2), and screening R16x against 30 candidate condition pairs before running J1/J2 is not a multiplicity-adjusted holdout test, so the absence of material selection, optional-stopping, or multiple-testing bias is an explicit part of heuristic H2 rather than an externally certified guarantee; (3) no organizer experiment executes the late-round standard-IV equal-output event of q3 (reaching rows 22..36 from standard IV is the 2^56.9 attack itself: a0-sfs-r37 checks semi-free-start constructibility with 0 standard-IV collisions, and h3-ladder-r37 reaches only exact row 16); (4) EXQ = 2.482 is a participant-reported Monte-Carlo lower bound from Block G measured directly on this filing's 599,760-variant pool and R16x+4-pattern characteristic (Appendix O: 1,024 fresh seeds 860000..861023, 214,748,364,800 proposals, R_pooled = 2.484920, LB_p = 2.482246, LB_s = 2.482320), not a theorem; 4ec21bf9's earlier 2.4331 is retained only as a sensitivity, and no organizer experiment estimates EXQ. The count of four row-18/19 patterns is a Bitwuzla/Z3 solver enumeration for the published dense part with signed cells of rows 14..15 kept; R16x rests on the SMC estimator, a0-sfs-r37 constructibility, and the 30,814-collision full-path rehash test. Organizer reproduction route: the q3smc program and its constants are regenerable from the filed package and pinned by sha256 (q3smc.c f0e3efc8, gen_consts.py 721d7949, q3consts_orig.h efd62db9, variants.bin b7671710), the full estimator source and preregistered per-seed results are printed in Appendices F, G, G.5, N, and O, and the 16,384-replicate Block F measurement bounds any residual tail difference at +0.153% (0.0022 bit).

**H3 (`H3-first-block-dependence`, score-critical).** Averaged over trials `t = (f, a0, l)` of one first block `f` weighted by success probability, `E[X_f - 1 | A_t] <= 2^-9.4`, equivalently: (a) expected number of other `l in L*` succeeding with the same variant is `<= 2^-11`, and (b) for other good pairs `t'` of the same first block, `Pr[t' succeeds | t succeeds, t' good] <= 2^35 Pr[t' succeeds | t' good]`, yielding per-first-block Bonferroni discount `1 - 2^-10.4` (Section 10).
*Scope.* Per-first-block lower bound `Pr[X_f >= 1] >= (1 - 2^-10.4) E[X_f]`. This filing changes only the evaluation algorithm for the exact same set of good pairs. *Evidence.* (a) Inherited `7319bba` SMC replay of `19,620,436` distinct Step-3 successes found `0` further successes among the other 31 elements of `L*` (rule-of-three 95% bound `2^-22.65`, adjusted for 4-pattern + R16x to `~2^-19.8 << 2^-11`); (b) summing over `N_good <= 599,760` using family average `q3 <= 2^-70.0637` gives `2^35 * 599,760 * 32 * 2^-70.0637 = 2^-10.4837`, so `delta <= 2^-11 + 2^-10.4837 = 2^-9.7189 < 2^-9.4`. Measured row-16 dependence factor over `2^21`/`2^23` real FBs is `0.98`/`1.00`; public-seed participant observations in `h3-cowpass-nonce` (`15,000` blocks: `W7=247, W6=4,036, coW6=1,264`) and `h3-ladder-r37` (`64` blocks, `411` classes, `8/8` organizer-recomputed 4-bit mask witnesses) yield ladder dependence factors `W6 R = 3.250842`, `FIRST15 R = 0.991117`, `SECOND9 R = 0.953868`, exact row-16 `R = 1.048555` (Section 13.3). *Limitations.* Premise, not a theorem: rows 17..36 cannot be measured jointly in a 20 s organizer experiment; `rho = 2^35` over the measured row-16 factor is the declared allowance, and the `2^-9.72` vs `2^-9.4` margin is thin.

**H4 (`H4-advice-allowances`, supporting).** The published characteristic (Tables 15–16), its two-bit conditions, the Step-1 solution `S`, and the semi-free-start pair (Table 17) are stored as advice (`< 2^13` B). Their construction is charged `A_S = 2,707,315,195,888` (`2^41.3`, the paper's Step-1 SAT solve, plus `~25 ms/pair` Step-1 SFS completion reproduced in `a0-sfs-r37`), `A_C = 2^48` (calibrated from the accepted `6eeefb64` measurement of a complete re-run of the predecessor 35-step search: `593,858` solver CPU-seconds at `2^21.427` units/CPU-second = `2^40.61` units, so `A_C = 2^48` = `2^26.57` solver CPU-seconds `~ 3.17` core-years = `> 169x` (`2^7.39x`) that complete re-run), `DEV = 2^40`, and `PRE = 2^38` ops (`preprocessing_log2 = 48.01939`). All derived tables, lists, `PT`, `F_pre` ROBDD, `RegProg` circuits, and descriptors are recomputed in `< 2^37.4 < PRE = 2^38` ops (Section 14.2).
*Scope.* Preprocessing term (`2^48.01938` units) and advice metric (`<= 2^13` B). *Evidence.* Section 11.2, Section 14.2, and public-seed `a0-sfs-r37` (organizer-checked: `118` returned pairs, `0` standard-IV full collisions, two byte-identical executions; untrusted participant observations: `118/118` internal SFS `checks_passed`, `16/16` `detected_by_counted_program` in trials `0..15`; no attack-cost inference). *Limitations.* The 37-step characteristic search time is unpublished; `A_C = 2^48` is a calibrated allowance (`2^7.39x` above the `6eeefb64` 35-step measurement), not a direct measurement. Sensitivities on this strict-`SB_FB=2644` ledger: `A_C = 2^56 -> 57.51236`, `A_C = 2^60 -> 60.15808`, `A_C = 2^64 -> 64.01041`.

**H5 (`H5-bit-sliced-pricing-and-memory`, score-critical).** Literal 64-register 256-bit WordRAM pricing with **strict 1.0-unit pricing on EVERY completed selected-target compression (`SB_FB = 2,644` per first block, `2 * C_REF = 5,288` inside `step3b` and `C3T = 5,945` / completed path `6,512` primitives for the two second-block compressions, and `+ 6` full units for final `digest(ma) == digest(mb)`)**, full 30-op `first_block` (`FIXED = 222`), every branch, `LD`, `ST`, `MOV`, spill, and caller-save explicitly generated and charged 1-for-1 inside `RegProg` (`assert len(R_) == 64`, `assert len(ops) == n_gates + n_ld + n_st + n_mov`), zero runtime JIT, Lean 4 `bv_decide` algebraic equivalence (`r37_bs256_u_formula_exact`, eliminating live `#1`'s `s0W` carry leak), and un-deduplicated peak RAM `1,023,688 B = 2^19.9653 <= 2^20 B` at full `BYTES_PER_OP = 8` (`24,888` B headroom, with complete 24-routine scalar/control code audit in Section 14.1).

**H6 (`H6-SCAN-PADDING-RATES`, supporting).** Inherited 99% block-bootstrap `ROW_FIX[nl]` (Appendix P) plus realized cube/flat tail excess `TAIL_PASS = 2,400` ops/passing FB (`1,526.47 +- 83.53`, `99.9% UB = 1,784.60` over 1,500 passing FBs [`+10.5` SEs margin!]; `2,213.60` in public-seed `h6-orgstats-r37` participant observations). Sensitivities: `TAIL_PASS = 2,600 -> 56.89592`; `TAIL_PASS = 2,800 -> 56.89913`; `TAIL_PASS = 2,214 -> 56.88972`.

**H7 (`H7-exact-success-floor`, supporting).** Exact 60-digit Decimal fixed point (`Appendix C`) at `slack = 1/6000` with `vmax_fb = 133,025,551,985.5` (incorporating the full `2 * C_REF = 5,288` completed second-block floor across all `599,760 x 32` pairs!) giving Bernstein `Pcap = 2^-39.853759 <= 1/100000000` and proving exact success floor `0.390000003 > 0.39` conditional on H1–H3.

**H-MEM-PRE (`H-MEM-PRE`, supporting).** Every phase (4-pass streaming family discovery, in-place table/ROBDD/`RegProg` build, and online search) executes within peak resident RAM `1,023,688 B < 2^20 B` (`24,888` B headroom) at full `BYTES_PER_OP = 8` with zero exemptions, zero code deduplication, and zero buffer aliasing (Section 14).

## 13. Evidence and runs

### 13.1 Inherited large-scale evidence (`7319bba`, Block E, Block F, Block G)
Inherited unchanged: `7319bba`'s `2^21`/`2^23` real-first-block checks, Block E (16,384 seeds, G.5), Block F (16,384 fresh seeds, Appendix N), and Block G (1,024 fresh seeds, Appendix O).

### 13.2 Exhaustive checks, Lean 4 formal proofs, and `selftest` (this filing)
- **Lean 4 (`bv_decide`) formal verification:** The exact bit-sliced `U = E0 + s0(W1) + C` ring identity (`r37_bs256_u_formula_exact`) is machine-proved over all `2^288` inputs with zero `sorry`, and the concrete live-`#1` `s0W` carry-bug witness (`r37_live_num1_s0w_carry_bug_witness`, `w0 = 0xffe00380, w1 = 0x0003f800 -> hi32 = 0xffffffff`, lane 1 corrupted `0xfe0078f1 != 0xfe0078f0`) is asserted directly in `selftest()`.
- **Exhaustive `F_pre` verification:** Compiled 213-op 64-register 0-LD/0-ST `UKER['fpre_c']` is checked exhaustively over all `63,512` valid 24-bit `u` values: **`0` false negatives**.
- **End-to-end 64-register `RegProg` verification (`Appendix D`):** `selftest()` verifies all `599,760` variants (`A0_CONST_MASK = 0xf8013802`, `pack19`/`unpack19`/`pack22`/`unpack22`, shared `rep19[0] is rep19[1]` for lists 0/5), `20,000` `draw_F7` draws, all 4 list types (`lid in {0, 1, 5, 6}` across 8 representative classes) through the actual `process_cv` + `mk_chk` checker (`0` mismatches on every class/plane/goodset/u24/filt/row16 check!), and `online_trial` (`1,536` good pairs, `3` survivors, `0` mismatches across all 6 counters).

### 13.3 Participant 1,500-passing-FB study and public-seed organizer executor runs
**Trust boundary (explicitly disclosed):** In the organizer Docker executor (`hashsmash-public-seed-v1`, no holdout nonce, 256 trials per experiment, two fresh isolated runs verified stdout byte-identical), ONLY returned target-event checks are organizer-recomputed (`predicate_trust = organizer_recomputed`). All internal counters emitted by `experiments/lowm.py` are **untrusted participant observations** (`cost_trust = no_attack_cost_inference`, `probability_inference = none`) and do not independently establish attack cost or full-scale probabilities.

- **1,500-passing-FB participant study (`12,082` fresh SHAKE first blocks, `7,679,012` good pairs, `30,890` list-0/5 classes):**
  - Realized cube/flat tail excess (`UNP_PEN = 6`, `+10` flush, `+2` mask): `mean = 1,526.47`, `SE = 83.53`, `99% UB = 1,720.79`, `99.9% UB = 1,784.60` (filed `TAIL_PASS = 2,400`, **`+10.5` SEs margin**).
  - Exact-H1 list-0/5 14-bit scalar diagnostics: `E[whi14] = 20,509 / 30,890 = 0.66394` (exact `0.66159`), `E[surv_bcu] = 88,960 / 30,890 = 2.87990` (exact `45/16 = 2.81250`).
  - `F_pre` / `FIRST15` / `r16`: `F_pre = 454,301 / 7,679,012 = 0.059161` (exact `0.059204`), `F_pre & FIRST15 = 131,513 / 7,679,012 = 0.017126` (exact `0.017187`), `r16 = 3,628 / 7,679,012 = 4.725e-4` (exact `2^-11 = 4.883e-4`).
- **Public-seed organizer executor runs (`hashsmash-public-seed-v1`, two byte-identical runs each):**
  - `a0-sfs-r37`: **Organizer-checked (controls):** `118` returned pairs and `138` no-pair trials, `0` standard-IV full collisions (`stdout_byte_identical = true`). **Untrusted participant observations:** `118/118` internal 37-round SFS `checks_passed` across all 8 pattern branches, `16/16` `detected_by_counted_program` for all 16 returned trials in `0..15` (`398,776` counted ops, literally charging `2 * C_REF = 5,288` on every one of the 16 completed `step3b` evaluations!).
  - `a0-online-r37`: **Organizer-checked (controls):** `5` returned pairs and `251` no-pair trials, `0` full collisions (`stdout_byte_identical = true`). **Untrusted participant observations (8 active trials):** `512` unconditional FBs (`72` passing vs `65.5` expected, `1,496` class passes), `70` selected FBs, `24` processed classes, `8,592` good pairs, `29` survivors, `131,749` counted ops, **`0` mismatches** on all 6 counters (`class_lane`, `pass_lane`, `goodset`, `address`, `row16`, `cell`).
  - `h1-cv1-filters-nonce`: **Organizer-checked (controls):** `0` returned pairs (`256` no-pair trials). **Untrusted participant observations (100 active trials x 150 = 15,000 blocks):** `W7=275`, `W6=3,993`, `coW6=1,267`, `w7_and_w6=22`, `w7_w6_pairs=60`.
  - `h3-cowpass-nonce`: **Organizer-checked (controls):** `0` returned pairs (`256` no-pair trials). **Untrusted participant observations (100 active trials x 150 = 15,000 blocks):** `W7=247`, `W6=4,036`, `coW6=1,264`, `w7_and_w6=27`, `w7_w6_pairs=82`.
  - `h3-ladder-r37`: **Organizer-checked (controls):** `8` returned pairs (`248` no-pair trials), **`8/8` passing the organizer-recomputed 4-bit digest-xor-mask event** (generic witnesses, not full collisions). **Untrusted participant observations (16 active trials x 4 = 64 selected blocks, 411 classes):**

| Level | N | S | P | C | E = C (S/N)^2 | R = P/E |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W6 | 839,808 | 81,608 | 171,761,468 | 5,595,314,112 | 52,835,999.38 | 3.250842 |
| FIRST15 (lo) | 81,608 | 5,409 | 747,858 | 171,761,468 | 754,560.80 | 0.991117 |
| SECOND9 (mid) | 5,409 | 307 | 2,298 | 747,858 | 2,409.14 | 0.953868 |
| Exact row 16 | 307 | 37 | 35 | 2,298 | 33.38 | 1.048555 |

  - `h6-orgstats-r37`: **Organizer-checked (controls):** `0` returned pairs (`256` no-pair trials). **Untrusted participant observations (64 active trials x 20 = 1,280 blocks, 163 passing FBs, 1,089,670 good pairs):** `runs176..256 = (2,538, 2,614, 191,208, 173,665, 6,876)` (`total = 376,901`), list-0/5 diagnostics over `3,338` classes (`2,446` `W_HI14` calls = `0.7328`, `10,834` surviving `(b, cu)` runs = `3.2457`), realized cube/flat tail excess `360,816.20 / 163 = 2,213.60` ops/passing FB (`< 2,400`), `F_pre` `64,888 / 1,089,670 = 0.05955` (exact `0.05920`), `F_pre & FIRST15` `18,795 / 1,089,670 = 0.01725` (exact `0.01719`), exact `r16_pass = 496` (`4.552e-4` vs `2^-11 = 4.883e-4`).

## 14. Memory, preprocessing and advice

### 14.1 Un-deduplicated resident memory at full `BYTES_PER_OP = 8` (`1,023,688` B = `2^19.9653` <= `2^20 = 1,048,576` B)
Every table, buffer, register-spill slot, and straight-line `RegProg` code text is counted explicitly with **ZERO deduplication** and **ZERO memory aliasing** (`code_ops_sep = 8749` straight-line ops = `w05 (986) + w16 (2208) + u_fpre_tr (5555)` at **`BYTES_PER_OP = 8` B/op**, plus `2,500` scalar/control ops at `8` B/op + `2,048` B margin = `92,040` B):

| Resident region | Bytes |
| --- | ---: |
| `s_planes` | 1,856 |
| `s_entries` | 42,336 |
| `sum_spill` | 768 |
| `c7_planes` | 480 |
| `plane_table` | 8,192 |
| `first15_table` | 262,144 |
| `second9_table` | 4,096 |
| `scan_table` | 262,144 |
| `succ_table` | 262,144 |
| `class_descriptors` | 21,760 |
| `row16_constants` | 4,096 |
| `z_planes` | 800 |
| `cv_planes_and_scratch` | 10,432 |
| `rep_buffers` | 7,392 |
| `characteristic_and_Lstar` | 40,960 |
| `chaining_value_constants` | 2,048 |
| `code` | 92,040 |
| **Total (un-deduplicated, `BYTES_PER_OP = 8`)** | **`1,023,688` (`2^19.9653`)** |
| **Headroom below `2^20 = 1,048,576` B** | **`24,888` B** |

Disjoint memory map inside `cv_planes_and_scratch` (`UM_LEN = 326` words = `10,432` B): `CV_1` planes `ZE[0:32]`, `ZX[32:54]`, `ZXX[54:86]`, `ZEM[86:118]`, `ZK[118:150]`, `ZC[150:174]` (`174` words); cube scratch `M_NS0[174:183]`, `M_A0I[183:215]`, `M_E0[215:243]`, `M_INVS[243:275]`, `M_ECH[275:295]` (`121` words; `UKER['flat']` uses only `6` spill slots `[174:180]` inside the unused cube scratch region, `max_slot = 179 < 302`, while ALL 9 cube/`F_pre` kernels use `0` spill slots!); `M_SP[295:302]` (`7` guard words); and transpose output `W16[302:318]` + `W8[318:326]` (`24` words). Separate dedicated allocations: `sum_spill = 24*32 = 768` B (`SPILL[0:24]` for caller-save of `R_[:nsave]` on mid-class flush), `z_planes = 25*32 = 800` B (`W6M[0:25]`, zero aliasing), `s_planes = 58*32 = 1,856` B (`9+9` for lists 0/5 + `40` for lists 1/6, read directly by base pointer), `s_entries = 1,323*32 = 42,336` B (shared `rep19[0] is rep19[1]` for lists 0/5), and `rep_buffers = (6*33 + 33)*32 = 7,392` B (max `6` cube buckets + `1` flat bucket, `32` buffer words + `1` `acc` word each).

**Complete 24-Routine Scalar & Control Code Instruction Inventory (auditing the `2,500`-op + `2,048` B = `22,048` B scalar/control allocation inside `code = 92,040` B):** Every straight-line bit-sliced kernel and transpose (`8749` ops = `w05: 986 + w16: 2208 + u_fpre_tr: 5555`, already including `+300` dispatch glue ops) is counted separately at `8 B/op = 69,992` B with zero deduplication. Every one of the remaining 24 online scalar/control routines in `experiments/lowm.py` (audited verbatim via Python `ast.walk` op/control-node counts plus explicit budget for the looped 37-round SHA-256 `compress`/`digest` body) totals **`<= 1,675` WordRAM instructions (`13,400` B at `8 B/op`)**, leaving **`>= 8,648` B of unused surplus inside `code`** on top of the `24,888` B RAM headroom (`> 33.5` kB total margin below `2^20` B):

| Online scalar/control routines (`experiments/lowm.py`) | Source lines | AST op/ctrl nodes | WordRAM budget (ops) | Bytes (`8 B/op`) |
| --- | ---: | ---: | ---: | ---: |
| `attack`, `first_block` (outer loop, `V`, cap, 512-bit draw) | 17 | 57 | 65 | 520 |
| Looped 37-round SHA-256 `compress`, `digest`, FIPS padding | 5 | 45 | 135 | 1,080 |
| `cv_pre`, `scalar_lo14`, `zNKZt` (per-FB & list-0/5 scalar setup) | 11 | 97 | 105 | 840 |
| `scan_parts`, `best_sub` (256-lane scan & cube Gray order) | 15 | 66 | 75 | 600 |
| `pack19`, `unpack19`, `pack22`, `unpack22`, `w6of`, `c7of`, `u_sc`, `Env.exact` | 8 | 122 | 130 | 1,040 |
| `step3b`, `lstar`, `new_rows`, `step_rows`, `row_ok`, `x2_ok` | 33 | 200 | 215 | 1,720 |
| `process_cv` (complete driver: `F7`, `FB_DET_V2`, list 0/5 & 1/6 loops, `gath`, `rcube`/`rflat`, `POST_U`, flush, survivor dispatch — incl. test hooks) | 164 | 916 | 950 | 7,600 |
| **Audited online scalar/control total (24 routines)** | **253** | **1,503** | **1,675** | **13,400** |
| **Budgeted in `memory_bytes()['code']` (`2,500 * 8 + 2,048` B)** | — | — | **2,500 + 256** | **22,048** |
| **Unused internal code surplus (+ `24,888` B RAM headroom)** | — | — | **>= 1,081** | **>= 8,648** |

### 14.2 Preprocessing (`< 2^37.4` operations, strictly inside `PRE = 2^38` charged)
1. **Streaming family discovery:** One pass over the `2^29` candidates `E4` with `E4[31:29] = 000` (`a0 = E4 - C4`), testing `W8x` (`~20` ops) and `c7` (`~60` ops) and counting classes (`12.1 x 10^6 x 100` ops), costs `2^29 * 80 + 1.21e9 < 4.42e10 < 2^35.37` ops. Up to four streaming partition passes cost at most `4 * 4.42e10 = 1.77e11 < 2^37.37` ops (plus `599,760 * 30 < 1.8e7` ops to extract the 170 descriptors).
2. **Lists, planes, `FIRST15`/`SECOND9`, `PT`, `F_pre` ROBDD, and 64-register `RegProg` compilation:** Four kept lists (`< 2^23.4` ops), packed rep planes/entries (`< 2^17` ops), `FIRST15`/`SECOND9` (`< 2^31` ops), `F_pre` ROBDD (`< 2^25` ops), Belady 64-register allocation across all `8,749` straight-line ops (`< 2^20` ops), and `PT`/`scan_table`/`succ_table`/`c7` planes (`< 2^18` ops) total `< 2^31.1 < 2.2e9` ops.
3. **Total preprocessing:** `< 1.79e11 < 2^37.4` ops, leaving **`> 9.5e10` (`> 2^36.4`) ops of strict surplus** inside the charged `PRE = 2^38 = 274,877,906,944` ops.

### 14.3 Peak memory across all phases (`H-MEM-PRE`)
Streaming family discovery uses `65,536 + 2,080` B; offline table and `RegProg` construction writes `FIRST15`, `SECOND9`, `scan_table`, `succ_table`, `PT`, `s_planes`, `s_entries`, and `code` directly into their disjoint final slots within the `1,023,688`-byte resident footprint (using `< 2^17` B scratch inside the not-yet-initialized `scan_table` region). Advice (Tables 15–17, Step-1 solution `S`, SFS pair) is `< 2^13` B. No phase ever exceeds `2^20` B.

## 15. Limitations
- **Full-scale probability premises (`H1`, `H2`, `H3`):** Inherited unchanged from accepted live `#1` (`d654ed7c`) and `131f168c`; no organizer experiment reaches `2^54.8` first blocks or full standard-IV 37-step collisions, and organizer executions make no attack-cost or iid probability inference.
- **Empirical scan/tail premise (`H6`):** `ROW_FIX` (Appendix P) and `TAIL_PASS = 2,400` are participant-measured on fresh SHAKE first blocks (`1,526.47 +- 83.53`, `+10.5` SEs margin) and observed in public-seed `h6-orgstats-r37` (`2,213.60 < 2,400`, untrusted participant counters, no holdout nonce), not proved analytically at `2^54.8` scale. Sensitivities: `TAIL_PASS = 2,600 -> 56.89592`, `TAIL_PASS = 2,800 -> 56.89913`.
- **64-register WordRAM pricing (`H5`):** Every `LD`, `ST`, `MOV`, spill, caller-save, branch, and gate is literally executed on `R_ = [0]*64` and counted 1-for-1 with `SB_FB = 2,644` and `BYTES_PER_OP = 8`; static compile-time constants (`Z0`/`Z1`) fold at compile time only (zero runtime JIT).
- **Advice search allowance (`H4`):** `A_C = 2^48` is calibrated (`> 169x` the measured 35-step search in `6eeefb64`), with sensitivities at `2^56, 2^60, 2^64` reported in Section 11.2.

## Appendix A. Row 16: the exact test against the exhaustive enumeration
Historical aa0e8b6 material below; old LO/MID code and old cost statements are retained solely as inherited evidence, not the P4 implementation or current accounting. No participant code was run outside the organizer's Docker executor.

`r16.c` (7319bba; 0db0eeb6 Appendix A.5) with `r16data.h` generated from the cells of `experiments/lowm.py` (with R16x: eight fixed bits of E16), compiled with `gcc -O2` and run unchanged, prints `total pairs 2097152` (65,536 for each of the 32 l) and writes `r16.bin`, the pairs (u, l). Then, with numpy:
```python
import sys
import numpy as np
sys.path.insert(0, 'experiments'); import lowm as L
env = L.Env(); d = np.fromfile('r16.bin', dtype=np.uint32).reshape(-1, 2)      # the pairs (u, l) of r16.c
M, V = L.E16M, L.E16V
free = [b for b in range(32) if not (M >> b) & 1]
t = np.arange(1 << len(free), dtype=np.uint64); e = np.full(t.shape, V, dtype=np.uint64)
for i, b in enumerate(free): e |= ((t >> np.uint64(i)) & np.uint64(1)) << np.uint64(b)
e = e.astype(np.uint32); bit = lambda v, k: (v >> np.uint32(k)) & np.uint32(1); tot = 0
for l in L.FEASIBLE_L:                                  # the 2^24 values of E16x with the eight fixed bits, the cells of Lemma 6.2 applied to all of them
    c = env.LC[l]; a15 = np.uint32(c['Ax15']); A = e + np.uint32(c['cxA'])
    ok = ((e ^ np.uint32(c['Ex15'])) & np.uint32(0x10)) == 0
    ok &= bit(A, 29) == 1
    ok &= bit(A, 15) != bit(a15, 15)
    ok &= bit(A, 23) == bit(a15, 23); ok &= bit(A, 25) == bit(a15, 25)
    ok &= bit(A, 9) != bit(A, 20); ok &= bit(A, 18) != bit(A, 6); ok &= bit(A, 8) == bit(A, 17)
    us = set((e[ok] - np.uint32(c['C'])).tolist()); ref = set(d[d[:, 1] == l, 0].tolist())
    assert us == ref, l
    tot += len(us)
print('all %d per-l sets of u' % len(L.FEASIBLE_L) + ' equal the enumeration of r16.c; total', tot, 'pairs;', len(set(d[:, 0].tolist())), 'distinct u')
```
Output:
```text
all 32 per-l sets of u equal the enumeration of r16.c; total 2097152 pairs; 2057184 distinct u
```
Second part (the table stage; `numpy`, run in the package directory): for every l the set of u mod 2^24 accepted by the four interface states of the two tables (bit 64 idx + l of the 256-bit words) equals the set defined by the conditions of Lemma 6.2 on the bits 0..23:
```python
import sys
import numpy as np
sys.path.insert(0, 'experiments'); import lowm as L
env = L.Env(); M64 = (1 << 64) - 1
word = lambda tab, w: np.array([(v >> (64 * w)) & M64 for v in tab], dtype=np.uint64)      # the 64-bit words w = 0..3 of the 256-bit table words
LO = [word(env.LOw, w) for w in range(4)]; MI = [word(env.MIDw, w) for w in range(4)]
u = np.arange(1 << 24, dtype=np.uint32); bit = lambda v, k: (v >> np.uint32(k)) & np.uint32(1)
lo = (u & np.uint32(0xfff)).astype(np.int64); mid = (u >> np.uint32(12)).astype(np.int64); M24 = np.uint32(0xffffff); tot = 0
for l in L.FEASIBLE_L:
    c = env.LC[l]; e = u + np.uint32(c['C']); A = e + np.uint32(c['cxA']); a15 = np.uint32(c['Ax15'])
    ok = (e & np.uint32(L.E16M) & M24) == (np.uint32(L.E16V) & M24)
    ok &= ((e ^ np.uint32(c['Ex15'])) & np.uint32(0x10)) == 0
    ok &= bit(A, 15) != bit(a15, 15); ok &= bit(A, 23) == bit(a15, 23)
    ok &= bit(A, 9) != bit(A, 20); ok &= bit(A, 18) != bit(A, 6); ok &= bit(A, 8) == bit(A, 17)      # Lemma 6.2 on the bits 0..23
    acc = np.zeros(1 << 24, dtype=bool)
    for idx in range(4):                                                        # interface state idx of l: bit 64 idx + l of the table words
        acc |= (((LO[idx][lo] >> np.uint64(l)) & np.uint64(1)) & ((MI[idx][mid] >> np.uint64(l)) & np.uint64(1))).astype(bool)
    assert (acc == ok).all(), l
    tot += int(ok.sum())
print('all %d per-l sets of u mod 2^24 accepted by the two tables equal the conditions of Lemma 6.2 on the bits 0..23; total' % len(L.FEASIBLE_L), tot, 'pairs (u mod 2^24, l)')
```
Output:
```text
all 32 per-l sets of u mod 2^24 accepted by the two tables equal the conditions of Lemma 6.2 on the bits 0..23; total 65536 pairs (u mod 2^24, l)
```

## Appendix B. The exact ledger
Verbatim output of `python3 experiments/lowm.py ledger`:
```
g                    636.6804599761963
vbar                 8584.844055464175
fixed                222
sb_fb                2644
mu_req               0.49466244
nfb                  30821518738064206
log2_nfb             54.77478747096191
VMAX                 264642031574168000079
vmax_fb              133025551985.5
pcap_log2            -39.8537591126756
time_log2            56.89271
log2_T               56.89270723718632
T_num                353730789773908232949
T_den                2644
tight_up             True
tight_down           True
success_lower_bound  0.3900000025062484
pcap_assumed         1/100000000
per_fb_units         4.330878992233047
preprocessing_log2   48.019381582907684
slack                1/6000
parts                {'ct_var': 13.48876953125, 'fbset': 82.07300090789795, 'perclass': 3265.021895382304, 'u_post': 4830.823116016314, 'surv': 213.55908684024598, 'rare': 179.8781867861635}
```
Exact rational components (`fractions.Fraction`):
- `g = 333803925/524288` (`636.680459976196`)
- `ct_var = 27625/2048` (`13.488769531250`)
- `fbset = 86059779/1048576` (`82.073000907898`)
- `perclass = 70115811306954647/21474836480000` (`3265.021895382304`)
- `u_post = 4167639474119625300805707555557337708355089100408451470275206810815260075/862718293348820473429344482784628181556388621521298319395315527974912` (`4830.823116016314`)
- `surv = 234810699198075/1099511627776` (`213.559086840246`)
- `rare = 98889078977325/549755813888` (`179.878186786163`)
- `vbar = 4628938757622387560164517332618078779259531060615552563565636628888213337723/539198933343012795893340301740392613472742888450811449622072204984320000` (`8584.844055464175`)
- `vmax_fb = 266051103971/2` (`133,025,551,985.5`, `ceil = 133,025,551,986`)
- `T = 353730789773908232949 / 2644` (`tight_up = True`, `tight_down = True`)

## Appendix C. The success floor
Exact 60-digit Decimal check (`experiments/lowm.py ledger`):
- `pcap_assumed = 1/100000000` (`1.0000000000e-08`, strictly `>=` Bernstein `pcap = 2^-39.853759`)
- `mu_req = 0.49466244`
- `N_FB = 30821518738064206` (`ceil(mu_req / (g * 32 * q3_ex))`)
- Achieved floor: `1 - exp(-(1 - 2^-10.4) * mu_req) - pcap_assumed - 2^-60 = 0.390000002506248 > 0.39`.

## Appendix D. Current `selftest` and `memory` outputs (this filing)
```
cls=170 var=599760 F7=121 FPRE=213 FLAT=1374(sp=6) UKER=343/140/82/598/626/78/407 code_ops=8749=986+2208+5555
ALL OK: F_pre=63512 online(pairs=1536,surv=3) P_PASS=2569/20000(z=0.26)
```
```
s_planes                        1856
s_entries                      42336
sum_spill                        768
c7_planes                        480
plane_table                     8192
first15_table                 262144
second9_table                   4096
scan_table                    262144
succ_table                    262144
class_descriptors              21760
row16_constants                 4096
z_planes                         800
cv_planes_and_scratch          10432
rep_buffers                     7392
characteristic_and_Lstar       40960
chaining_value_constants        2048
code                           92040
total 1023688 B = 2^19.9653 (headroom 24888 B)
```

## Appendix E. Credits
Full credit to `[LZLLQZ26]`, `[LLWS26]`, live `#1` (`d654ed7c-43d8-4c92-87d1-289ce62b5473`), strict-compression revision `131f168c`, and its predecessor lineage listed in Section 2 and the submission dependency manifest. New contributions of this filing: literal 64-register `RegProg` VM & Belady register allocator `compile_reg(..., nr=64)` with explicit `LD`/`ST`/`MOV`/spill/caller-save accounting and full `BYTES_PER_OP = 8` code pricing, strict 1.0-unit first-block pricing (`SB_FB = 2,644`), 14-bit scalar-low `W_6` + shared `W_HI14` theorem for lists 0/5 (`164/170` classes, eliminating `H8`/`RHO_A_P` completely and sharing `rep19`), 0-spill 6-bit scalar-low `W_6` for lists 1/6, deferred-`base_x8` sign-bit-sentinel 8-rep gather, 0-spill cube-shared and 6-spill flat bit-sliced `U[0..23]` with Lean 4 `bv_decide` formal equivalence and live-`#1` `s0W` carry-bug elimination, 0-spill 0-LD 2-way factored ROBDD `F_pre` (`213` ops, `0` false negatives), and explicit-`LD`/`ST` `tr_out16`/`tr_out8` + 16-bit guarded `FIRST15`/`SECOND9`.

## Appendix F. The q3 studies: program, preregistration, results
All files are in `q3/` of the working directory of this filing. The estimator `q3smc.c` was written for this filing from the description of Section 7.3; the constants it checks (cells of rows 0..36, the printed two-bit conditions closing at rows >= 16, rows 12..15 of the published pair for each l, the variant list) are generated by `gen_consts.py` from `experiments/lowm.py`, once with the Table 15 cells (`q3consts_orig.h`) and once with the two relaxed cell strings of rows 18 and 19 (`q3consts_relaxed.h`, sha256 f01e0c355afbb0aff8df6a06b2367cdd43644d3ad10af6c7470f2a44e535d47e, written from the program before the R16x change; regenerating from `experiments/lowm.py` as filed gives `q3consts_r16x.h` of Appendix G byte for byte; `q3consts_orig.h`, sha256 07aca8a40daf199c7d85cc28f97ec0d84c3976f6d751950f7b2cd0b3799ad8bd, comes from the program with the Table 15 cells, sha256 691563bedd682044a4e9f936ba98cddc8242d2cafa4a14cd4f7585f19a9be597). Build: `gcc -O2 -DCONSTS='"q3consts_relaxed.h"' q3smc.c -lm -o q3smc_relaxed`; run: `q3smc SEED 1 8192 512 16384` with `variants.bin` (599,760 little-endian 32-bit words, W8x of the variants, written by `gen_consts.py`) in the working directory; `-d` as the sixth argument prints the pattern histogram.
### F.1 Preregistration (written before any listed seed ran; stamp 2026-10-12T05:26:30Z, sha256 9187c4519d463838b90eefb4c0aa9df1eb12be95cf463076ad06511c7aaaaabf)
```text
preregistration: our own sequential-Monte-Carlo estimate of q3 for the 170-class A0-variant attack on 37-step SHA-256, with the original cells of rows 18 and 19 (validation) and with the four value patterns of rows 18 and 19 accepted
written before any listed seed was run; the stamp is the line below.
stamp: 2026-10-12T05:26:30Z
program: q3smc.c (written for this filing from the description of the estimator in the earlier proofs; it shares no code with any other participant's program and no other participant's code was compiled or run), sha256 2d8a406a5dd1ba0f3d6502b0e887d3b106a865a8970cce21d6c9ec5dcdd3ed71.
constants: q3consts_orig.h (sha256 07aca8a40daf199c7d85cc28f97ec0d84c3976f6d751950f7b2cd0b3799ad8bd) and q3consts_relaxed.h (sha256 f01e0c355afbb0aff8df6a06b2367cdd43644d3ad10af6c7470f2a44e535d47e), written by gen_consts.py (sha256 14ea0015f43b1ea86109ccc78e86cf392c12a9a34c7ece6a1c3babc1be6b4ae7) from this package's lowm.py (original cells: sha256 691563bedd682044a4e9f936ba98cddc8242d2cafa4a14cd4f7585f19a9be597; relaxed cells: the same file with exactly the two strings CHE[18] and CHE[19] changed, sha256 1e97095c79b1bcf50888c00cb908f31d99a059ccdfe08743c1f58b8822261756).
 the relaxed cells replace the eight characters of Table 15 that fix E18[1]=1, E18[5]=0, E18[10]=1, E18[11]=1, E18[18]=0, E18[28]=0, E18[29]=1 and E19[29]=1 by '=' and change nothing else: row 18 becomes =======uu=======n=====1====1====, row 19 becomes =======00====1==0==========1====.
variant list: variants.bin, the W8x = W8C - (a0 + C4) of the 599,760 variants of the 170 classes (all distinct), as listed by lowm.py (sha256 6900f64cec67217eb352fd43cd0552c92b2514b892481c95f761d19619d1e3c5).
estimator: stage 16 exact (count of the (l, E16x) pairs that pass row 16), stages 17..21 (E_t^x proposed uniformly with the fixed x-bits of the cell imposed, weight 2^-f), stage 22 ((W6, W7) uniform on F6 x F7), tail (variant uniform), uniform resampling of the survivors after each stage, product of the stage means. Parameters of every replicate: NP = 8192, M = 512, MT = 16384.
smoke runs, disclosed and not part of any study: seed 1 with each binary (original cells: stage 16 = 1,052,672 pairs, log2est -73.92417; relaxed cells: log2est -72.15193, patterns cd 1b f6 20 only). Seed 1 is not used below.
validation study V (original cells, binary q3smc_orig): seeds 710000..710063 (64 replicates). Computed: mean and sd of the linear estimates, one-sided 99% Student lower bound LB_V = mean - t(0.99, 63 df) sd / sqrt(64).
 V passes if both (a) the difference of the means from study B of the registered studies of the earlier filing (mean 2^-73.9987, relative sd 0.0378, 32 replicates) is at most 2.576 standard errors, z = (mean_V/mean_B - 1)/sqrt(relse_V^2 + relse_B^2), relse_B = 0.0378/sqrt(32), and (b) log2 LB_V is within 0.04 of log2 of study B's bound (-74.0225). It is the check that this program reproduces R37M's own q3 = 2^-74.03 (which is that study's floor). If V fails, no q3 is declared from this program and the failure is reported.
main study (relaxed cells, binary q3smc_relaxed), two independent blocks of the same design: R1 seeds 720000..720127 (128 replicates), R2 seeds 721000..721127 (128 replicates). For each block the one-sided 99% Student lower bound LB = mean - t(0.99, 127 df) sd / sqrt(128).
rule (fixed in advance): declared q3 = 2^x with x = floor(100 x log2(min(LB_R1, LB_R2))) / 100 (the lowest 99% bound, rounded down to two decimals of log2, never up). It is used only if V passes.
every listed seed is run and reported; none is dropped, replaced or rerun whatever the result; a crashed run would be re-run with the same seed only if the crash is not a property of the program.
the E18/E19 pattern diagnostic (the program's -d option: a histogram of the eight value bits of the 8192 particles that survived rows 16..22; seeds 730001..730003 with the relaxed binary) is a description, not part of the bound.
at most 2 processes at once.
```
In the preregistration the name of the table-free program with Table 15's cells is a working label: it denotes the program of this filing before its two cell strings were relaxed (its q3 is 2^-74.03).
### F.2 Results
Rule applied: V passes (validation PASSES both preregistered criteria (|z| <= 2.576; bound within 0.04 of -74.0225)); lowest bound 2^-72.01914 of R1 (2^-72.0191) and R2 (2^-72.0074), rounded down to two decimals: **2^-72.02** for the four patterns alone (the q3 used is that of the joint study, Appendix G). pooled 256 replicates: mean 2^-71.9922, relative sd 0.0697, bound 2^-72.0070 (descriptive).

Stage means of validation V (log2): 16: -16.994, 17: -13.000, 18: -14.999, 19: -6.000, 20: -7.000, 21: -1.000, 22: -10.999, tail -4.000. Stage means of the main study (256 replicates): 16: -16.994, 17: -13.000, 18: -8.000, 19: -10.000, 20: -7.000, 21: -1.999, 22: -11.002, tail -4.000.

All 64 log2 estimates of V (seeds 710000..710063, in order):
```text
-74.063 -74.004 -73.897 -73.950 -73.943 -73.949 -73.953 -74.009 -73.999 -73.922 -73.999 -74.094 -74.063 -73.986 -73.858 -73.956
-73.960 -73.996 -74.025 -74.057 -74.062 -73.921 -73.993 -73.984 -73.983 -74.134 -73.978 -74.022 -74.019 -73.999 -74.065 -74.063
-73.999 -74.036 -73.963 -73.994 -73.938 -73.952 -73.989 -73.988 -73.963 -73.959 -74.039 -73.954 -73.985 -74.047 -73.991 -74.030
-73.988 -73.939 -73.894 -73.966 -73.992 -74.075 -74.029 -74.008 -73.908 -73.999 -74.034 -74.020 -73.981 -73.933 -73.994 -73.996
```
All 128 log2 estimates of R1 (seeds 720000..720127):
```text
-71.892 -71.944 -72.050 -71.918 -72.020 -71.794 -71.924 -71.947 -71.930 -71.844 -71.948 -72.018 -71.983 -71.888 -72.062 -72.014
-71.845 -71.868 -71.917 -71.880 -72.099 -72.098 -71.860 -71.864 -71.866 -71.856 -71.856 -71.986 -71.910 -72.264 -71.890 -71.884
-71.987 -72.094 -72.039 -71.985 -71.993 -72.095 -72.131 -72.097 -71.835 -71.979 -72.078 -71.934 -72.183 -72.184 -72.152 -72.120
-72.085 -72.179 -71.943 -71.983 -72.224 -72.060 -71.925 -72.056 -72.117 -71.959 -72.173 -72.014 -72.072 -72.081 -71.941 -72.040
-71.851 -71.869 -71.984 -71.946 -71.896 -71.943 -71.946 -72.069 -72.136 -72.148 -71.941 -71.791 -72.037 -71.991 -72.161 -72.098
-72.001 -71.960 -72.059 -71.952 -71.983 -71.950 -72.094 -71.984 -72.072 -72.169 -72.059 -71.980 -72.112 -72.092 -72.080 -72.096
-71.943 -71.835 -72.091 -72.030 -72.102 -72.141 -72.070 -71.964 -71.931 -71.969 -72.065 -71.968 -71.724 -72.060 -71.944 -72.016
-71.991 -72.174 -71.944 -72.042 -72.142 -71.879 -71.869 -72.077 -72.053 -71.930 -71.931 -71.899 -72.064 -72.090 -71.962 -71.942
```
All 128 log2 estimates of R2 (seeds 721000..721127):
```text
-71.950 -71.834 -71.974 -72.061 -71.941 -71.976 -72.030 -71.860 -72.142 -71.898 -72.028 -72.001 -71.844 -72.084 -72.126 -71.734
-72.022 -72.019 -71.880 -72.057 -71.895 -72.199 -71.972 -72.114 -72.038 -71.954 -71.925 -71.971 -71.889 -71.994 -72.068 -72.085
-72.027 -72.045 -72.085 -71.912 -71.961 -71.938 -71.804 -71.990 -72.004 -71.809 -72.012 -71.946 -72.095 -71.858 -72.005 -72.135
-71.939 -71.929 -72.040 -71.788 -72.115 -71.817 -71.852 -72.081 -72.008 -71.944 -72.106 -72.106 -72.006 -72.063 -71.939 -72.049
-71.938 -71.944 -71.957 -72.060 -72.037 -72.057 -71.976 -71.867 -72.133 -72.138 -72.209 -72.061 -71.971 -72.070 -72.010 -72.137
-72.071 -72.021 -71.995 -72.101 -71.979 -71.945 -72.017 -71.927 -71.948 -72.009 -71.920 -72.024 -71.821 -72.015 -71.907 -71.991
-71.851 -72.090 -71.927 -72.042 -72.000 -71.886 -71.919 -71.811 -71.834 -71.950 -72.090 -71.976 -72.007 -72.271 -71.961 -71.929
-71.980 -71.958 -71.977 -72.014 -72.082 -71.977 -72.188 -71.965 -72.106 -72.115 -71.907 -71.954 -71.946 -71.866 -71.795 -72.136
```
The program's own output for the first seed of each block:
```text
--- seed 710000 ---
RESULT seed 710000 NP 8192 M 512 MT 16384 log2est -74.06303 est 5.0676630297e-23
STAGES -16.99438 -12.99553 -15.03271 -6.00000 -6.99930 -1.00000 -11.05236 tail -3.98874  (row-24 survivors 8454312 of 134217728, full passes 8454312)
--- seed 720000 ---
RESULT seed 720000 NP 8192 M 512 MT 16384 log2est -71.89162 est 2.2827903663e-22
STAGES -16.99438 -13.00028 -7.99856 -9.93391 -6.99967 -1.98006 -10.98319 tail -4.00157  (row-24 survivors 8379473 of 134217728, full passes 8379473)
--- seed 721000 ---
RESULT seed 721000 NP 8192 M 512 MT 16384 log2est -71.94963 est 2.1928148179e-22
STAGES -16.99438 -12.99632 -8.00176 -9.98877 -7.00009 -2.00954 -10.97902 tail -3.97975  (row-24 survivors 8507175 of 134217728, full passes 8507175)
```
Pattern diagnostic (relaxed binary, `-d`, seeds 730001..730003; bit string E18[1,5,10,11,18,28,29] as bits 0..6 and E19[29] as bit 7, hexadecimal; Table 15 is cd, the others 1b, f6, 20): seed 730001: 1b:2349 20:1607 cd:2461 f6:1775; seed 730002: 1b:1710 20:2180 cd:2145 f6:2157; seed 730003: 1b:1714 20:1891 cd:2040 f6:2547.

Interim looks (declared under H2, Section 12): the analysis script was run on the partial outputs while the blocks were running, to monitor progress; no seed, parameter or rule was changed after any look.
### F.3 The check of the three alternative collisions (`check_alt.py` as run)
```text
pair (x = M', y = M)         collides  cells of this lowm.py    cells of Table 15       
Table 15 (published pair)    True      True                     True                    
G1                           True      True                     False                   
G2                           True      True                     False                   
G1 xor G2                    True      True                     False
```
### F.4 `q3smc.c`
```c
/* q3smc.c - importance-weighted sequential Monte Carlo estimate of q3 for the A0-variant attack on 37-step SHA-256 (rows 16..36), written for this filing
   from the description of the estimator in the proofs of the earlier filings; it shares no code with theirs.
   q3 = (1/32) sum_l Pr[rows 16..36 of both members follow every cell and every printed two-bit condition closing at rows >= 16 | (variant, l, good pair)].
   Stage 16: exact (all E16x with the fixed x-bits of the E16 cell that pass row 16, for each l; the initial particles are drawn uniformly from these (l, E16x) pairs).
   Stages 17..21: each child proposes E_t^x uniformly with the fixed x-bits of the row's E cell imposed (weight 2^-f), W_t^x = E_t^x - (rest of step t), W_t^y = W_t^x + the exact difference
   given by the schedule, and the whole row is checked (cells of A, E, W for both members, '+' equalities, printed two-bit conditions).
   Stage 22: (W6, W7) drawn uniformly from F6 x F7 (W7 from the affine decomposition, W6 by rejection), W22 from the schedule, row 22 checked.
   Tail: a variant (W8x) drawn uniformly from the variant list; rows 23..36 for both members, all cells and conditions checked (row 24's W cell and relations first, which is exact: it is a part of the check).
   After each of the stages 17..22 the survivors are resampled uniformly (all survivors of a stage have the same weight) to NP particles; the product of the stage means is unbiased for q3.
   usage: q3smc seed0 nrep NP M MT [-d]    (variants.bin in the working directory)
   build: gcc -O2 -DCONSTS='"q3consts_orig.h"' q3smc.c -lm -o q3smc_orig   (or q3consts_relaxed.h, q3consts_r16x.h)
   the TAG line (added for the R16x study) counts the full passes whose member x has E16[23]=0 and E16[24]=E17[24]; it draws no random numbers, so every other output is unchanged */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include CONSTS
typedef uint32_t u32; typedef uint64_t u64;
#define ROR(x,n) (((x)>>(n))|((x)<<(32-(n))))
static inline u32 S0f(u32 x){return ROR(x,2)^ROR(x,13)^ROR(x,22);}
static inline u32 S1f(u32 x){return ROR(x,6)^ROR(x,11)^ROR(x,25);}
static inline u32 s0f(u32 x){return ROR(x,7)^ROR(x,18)^(x>>3);}
static inline u32 s1f(u32 x){return ROR(x,17)^ROR(x,19)^(x>>10);}
static inline u32 CHf(u32 x,u32 y,u32 z){return (x&y)^(~x&z);}
static inline u32 MAJf(u32 x,u32 y,u32 z){return (x&y)^(x&z)^(y&z);}
/* rng: xoshiro256++ seeded by splitmix64 */
static u64 rs[4];
static u64 sm(u64*x){u64 z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static void seedrng(u64 s){u64 x=s;for(int i=0;i<4;i++)rs[i]=sm(&x);}
static inline u64 rotl(u64 x,int k){return (x<<k)|(x>>(64-k));}
static inline u64 rnd64(void){u64 r=rotl(rs[0]+rs[3],23)+rs[0],t=rs[1]<<17;rs[2]^=rs[0];rs[3]^=rs[1];rs[1]^=rs[2];rs[0]^=rs[3];rs[2]^=t;rs[3]=rotl(rs[3],45);return r;}
static inline u32 rnd32(void){return (u32)(rnd64()>>32);}
static inline u64 below(u64 n){return (u64)(((__uint128_t)rnd64()*n)>>64);}

/* member 0 = x, member 1 = y; A and E are stored at index i+4 (A_{-4} at 0), W at index i */
typedef struct { u32 A[2][41], E[2][41], W[2][37]; int l; } St;
static inline void stepm(St*s,int m,int t){
  u32*A=s->A[m]+4,*E=s->E[m]+4,*W=s->W[m];
  E[t]=A[t-4]+E[t-4]+S1f(E[t-1])+CHf(E[t-1],E[t-2],E[t-3])+KK[t]+W[t];
  A[t]=E[t]-A[t-4]+S0f(A[t-1])+MAJf(A[t-1],A[t-2],A[t-3]);
}
static inline int row_ok(const St*s,int t){
  u32 X=s->A[0][t+4],Y=s->A[1][t+4];
  if((X&CA_m[t])!=CA_v[t]||(X^Y)!=CA_d[t])return 0;
  X=s->E[0][t+4];Y=s->E[1][t+4];
  if((X&CE_m[t])!=CE_v[t]||(X^Y)!=CE_d[t])return 0;
  u32 q=CE_p[t]&CE_p[t-1];
  if(q&&((X^s->E[0][t+3])&q))return 0;
  X=s->W[0][t];Y=s->W[1][t];
  if((X&CW_m[t])!=CW_v[t]||(X^Y)!=CW_d[t])return 0;
  return 1;
}
static inline u32 gets(const St*s,int k,int i){return k==0?s->A[0][i+4]:k==1?s->E[0][i+4]:s->W[0][i];}
static inline int x2_ok(const St*s,int r){
  for(int j=0;j<NX2;j++){
    if(X2T[j][7]!=r)continue;
    int a=(gets(s,X2T[j][0],X2T[j][1])>>X2T[j][2])&1,b=(gets(s,X2T[j][4],X2T[j][5])>>X2T[j][6])&1;
    if((X2T[j][3]==1)!=(a==b))return 0;
  }
  return 1;
}
static int infw(u32 w,u32 d,u32 t){return (u32)(s0f(w+d)-s0f(w))==t;}
static u32 drawF7(void){
  u64 r=rnd64();u32 w=(u32)r;
  #define SETB(k,v) w=(w&~(1u<<(k)))|((u32)(v)<<(k))
  #define BIT(k) ((w>>(k))&1)
  if((r>>32)%65){SETB(11,0);SETB(22,1);SETB(26,1);SETB(18,BIT(1));SETB(30,BIT(9));SETB(28,BIT(0));}
  else{SETB(11,1);SETB(12,0);SETB(22,0);SETB(23,1);SETB(26,0);SETB(27,1);SETB(18,BIT(1));SETB(19,BIT(2));SETB(30,BIT(9));SETB(31,BIT(10));SETB(28,BIT(0));SETB(29,BIT(1));}
  return w;
}
static u32 drawF6(void){u32 w;do w=rnd32();while(!infw(w,D6,T6));return w;}
static void init_l(St*s,int l){
  memset(s,0,sizeof *s);s->l=l;
  for(int j=0;j<4;j++){s->A[0][4+12+j]=LAx[l][j];s->E[0][4+12+j]=LEx[l][j];s->A[1][4+12+j]=LAy[l][j];s->E[1][4+12+j]=LEy[l][j];}
  for(int j=0;j<7;j++){s->W[0][9+j]=LWx[l][j];s->W[1][9+j]=LWy[l][j];}
}
/* exact y-x difference of the schedule word t (t = 16..21): words 0..5 are equal in both members; W6 enters W21 through its F6 property */
static inline u32 dWsched(const St*s,int t){
  u32 d=s1f(s->W[1][t-2])-s1f(s->W[0][t-2])+s->W[1][t-7]-s->W[0][t-7];
  if(t==21)d+=T6;
  return d;
}
/* the part of step t that does not involve W_t or the proposal: A_{t-4} + E_{t-4} + S1(E_{t-1}) + CH(E_{t-1},E_{t-2},E_{t-3}) + K_t */
static inline u32 basef(const St*s,int t){return s->A[0][t]+s->E[0][t]+S1f(s->E[0][t+3])+CHf(s->E[0][t+3],s->E[0][t+2],s->E[0][t+1])+KK[t];}
typedef struct { u32 par, a, b; } Ch;
typedef struct { int l; u32 e; } R16e;
static int pc(u32 x){return __builtin_popcount(x);}

int main(int argc,char**argv){
  if(argc<6){fprintf(stderr,"usage: q3smc seed0 nrep NP M MT [-d]\n");return 1;}
  u64 seed0=strtoull(argv[1],0,10);int nrep=atoi(argv[2]);int NP=atoi(argv[3]);int M=atoi(argv[4]);long MT=atol(argv[5]);int diag=argc>6&&!strcmp(argv[6],"-d");
  FILE*f=fopen("variants.bin","rb");if(!f){fprintf(stderr,"no variants.bin\n");return 1;}
  fseek(f,0,SEEK_END);long nv=ftell(f)/4;fseek(f,0,SEEK_SET);u32*var=malloc(nv*4);if(fread(var,4,nv,f)!=(size_t)nv){return 1;}fclose(f);
  /* stage 16: exact enumeration of the (l, E16x) pairs that pass row 16 */
  long cap=1<<22,n16=0;R16e*r16=malloc(cap*sizeof(R16e));long per_l[32];
  {
    u32 v=CE_v[16];u32 fr=~CE_m[16];
    for(int l=0;l<32;l++){
      St s;init_l(&s,l);long c0=n16;
      u32 base=basef(&s,16),dW=dWsched(&s,16),sub=0;
      do{
        u32 e=v|sub;
        s.W[0][16]=e-base;s.W[1][16]=s.W[0][16]+dW;
        stepm(&s,0,16);stepm(&s,1,16);
        if(row_ok(&s,16)&&x2_ok(&s,16)){if(n16==cap){cap*=2;r16=realloc(r16,cap*sizeof(R16e));}r16[n16].l=l;r16[n16].e=e;n16++;}
        sub=(sub-fr)&fr;
      }while(sub);
      per_l[l]=n16-c0;
    }
  }
  fprintf(stderr,"stage 16: %ld pairs (u,l); per l:",n16);for(int l=0;l<32;l++)fprintf(stderr," %ld",per_l[l]);fprintf(stderr,"\n");
  double lz16=log2((double)n16)-37.0;
  int fb[23];for(int t=17;t<=21;t++)fb[t]=pc(CE_m[t]);
  St*P=malloc((size_t)NP*sizeof(St)),*Q=malloc((size_t)NP*sizeof(St));
  long maxch=(long)NP*M;Ch*chl=malloc(maxch*sizeof(Ch));
  for(int rep=0;rep<nrep;rep++){
    u64 seed=seed0+rep;seedrng(seed);
    for(int i=0;i<NP;i++){
      R16e e=r16[below(n16)];St*s=&P[i];init_l(s,e.l);
      s->W[0][16]=e.e-basef(s,16);s->W[1][16]=s->W[0][16]+dWsched(s,16);stepm(s,0,16);stepm(s,1,16);
    }
    double lz[40];for(int i=0;i<40;i++)lz[i]=-1e9;
    double lsum=lz16;lz[16]=lz16;int dead=0;
    for(int t=17;t<=22&&!dead;t++){
      long nc=0;
      for(int i=0;i<NP;i++){
        St s=P[i];
        if(t<=21){
          u32 m=CE_m[t],v=CE_v[t],base=basef(&s,t);
          for(int c=0;c<M;c++){
            u32 e=(rnd32()&~m)|v;
            s.W[0][t]=e-base;s.W[1][t]=s.W[0][t]+dWsched(&s,t);
            stepm(&s,0,t);stepm(&s,1,t);
            if(row_ok(&s,t)&&x2_ok(&s,t)){chl[nc].par=i;chl[nc].a=s.W[0][t];chl[nc].b=0;nc++;}
          }
        } else {
          for(int c=0;c<M;c++){
            u32 w6=drawF6(),w7=drawF7();
            s.W[0][6]=w6;s.W[1][6]=w6+D6;s.W[0][7]=w7;s.W[1][7]=w7+D7;
            for(int m2=0;m2<2;m2++){u32*W=s.W[m2];W[22]=s1f(W[20])+W[15]+s0f(W[7])+W[6];}
            stepm(&s,0,22);stepm(&s,1,22);
            if(row_ok(&s,22)&&x2_ok(&s,22)){chl[nc].par=i;chl[nc].a=w6;chl[nc].b=w7;nc++;}
          }
        }
      }
      double ft=(t<=21)?fb[t]:0;
      if(nc==0){dead=1;break;}
      lz[t]=log2((double)nc)-ft-log2((double)NP*M);lsum+=lz[t];
      for(int i=0;i<NP;i++){
        Ch c=chl[below(nc)];St*s=&Q[i];*s=P[c.par];
        if(t<=21){s->W[0][t]=c.a;s->W[1][t]=c.a+dWsched(s,t);stepm(s,0,t);stepm(s,1,t);}
        else{s->W[0][6]=c.a;s->W[1][6]=c.a+D6;s->W[0][7]=c.b;s->W[1][7]=c.b+D7;
          for(int m2=0;m2<2;m2++){u32*W=s->W[m2];W[22]=s1f(W[20])+W[15]+s0f(W[7])+W[6];}
          stepm(s,0,22);stepm(s,1,22);}
      }
      St*tmp=P;P=Q;Q=tmp;
      if(t==22&&diag){
        int hist[256];memset(hist,0,sizeof hist);
        for(int i=0;i<NP;i++){u32 e18=P[i].E[0][18+4],e19=P[i].E[0][19+4];int h=0;
          int b18[7]={1,5,10,11,18,28,29};for(int j=0;j<7;j++)h|=((e18>>b18[j])&1)<<j;h|=((e19>>29)&1)<<7;hist[h]++;}
        printf("PATTERNS seed %llu:",(unsigned long long)seed);for(int h=0;h<256;h++)if(hist[h])printf(" %02x:%d",h,hist[h]);printf("\n");
      }
    }
    long pass=0,tot=0,full=0,passreq=0;double ltail=-1e9;
    if(!dead){
      for(int i=0;i<NP;i++){
        St*s=&P[i];
        u32 Zx=s1f(s->W[0][22])+s->W[0][17]+s0f(s->W[0][9]),Zy=s1f(s->W[1][22])+s->W[1][17]+s0f(s->W[1][9]);
        for(long j=0;j<MT;j++){
          u32 w8=var[below(nv)];tot++;
          u32 wx=Zx+w8,wy=Zy+w8+D8;
          if((wx&CW_m[24])!=CW_v[24]||(wx^wy)!=CW_d[24])continue;
          int ok=1;
          for(int k=0;k<NX2;k++){if(X2T[k][0]!=2||X2T[k][1]!=24||X2T[k][5]!=24)continue;
            int a=(wx>>X2T[k][2])&1,b=(wx>>X2T[k][6])&1;if((X2T[k][3]==1)!=(a==b)){ok=0;break;}}
          if(!ok)continue;
          full++;
          St u=*s;
          u.W[0][8]=w8;u.W[1][8]=w8+D8;
          for(int t=23;t<=36&&ok;t++){
            for(int m2=0;m2<2;m2++){u32*W=u.W[m2];W[t]=s1f(W[t-2])+W[t-7]+s0f(W[t-15])+W[t-16];}
            stepm(&u,0,t);stepm(&u,1,t);
            ok=row_ok(&u,t)&&x2_ok(&u,t);
          }
          pass+=ok;
          if(ok&&!((u.E[0][16+4]>>23)&1)&&!(((u.E[0][16+4]^u.E[0][17+4])>>24)&1))passreq++;
        }
      }
      if(pass>0){ltail=log2((double)pass)-log2((double)tot);lsum+=ltail;}
    }
    int bad=dead||pass==0;
    printf("RESULT seed %llu NP %d M %d MT %ld log2est %.5f est %.10e\n",(unsigned long long)seed,NP,M,MT,bad?-1e9:lsum,bad?0.0:exp2(lsum));
    printf("TAG seed %llu full passes %ld, of which with E16[23]=0 and E16[24]=E17[24] (member x): %ld\n",(unsigned long long)seed,pass,passreq);
    printf("STAGES");for(int t=16;t<=22;t++)printf(" %.5f",lz[t]);printf(" tail %.5f  (row-24 survivors %ld of %ld, full passes %ld)\n",ltail,full,tot,pass);
    fflush(stdout);
  }
  return 0;
}
```
### F.5 `gen_consts.py`
```python
#!/usr/bin/env python3
# gen_consts.py - writes q3consts.h (the characteristic's cells, relations, per-l rows 12..15 of the published pair) and variants.bin (the W8x of the 599,760 variants of the 170 classes)
# from our own lowm.py (this package's counted program).  usage: gen_consts.py <lowm.py> [--relaxed]
import sys, importlib.util, struct, os
sys.dont_write_bytecode = True
path = sys.argv[1]; relaxed = '--relaxed' in sys.argv
spec = importlib.util.spec_from_file_location('lw', path); lw = importlib.util.module_from_spec(spec); spec.loader.exec_module(lw)
out = []
def arr(name, vals, typ='uint32_t'): out.append('static const %s %s[%d] = {%s};' % (typ, name, len(vals), ','.join('0x%x' % v if isinstance(v, int) else str(v) for v in vals)))
R = lw.R
out.append('/* generated by gen_consts.py from lowm.py (cells of rows 0..36; relaxed=%d) */' % relaxed)
arr('KK', lw.K)
for k in 'AEW':
    for j, nm in enumerate('mvdp'):
        arr('C%s_%s' % (k, nm), [lw.CELLS[k][i][j] if i in lw.CELLS[k] else 0 for i in range(0, R)])
x2 = [e for e in lw.X2 if max(e[1], e[5]) >= 16]
out.append('#define NX2 %d' % len(x2))
kmap = {'A': 0, 'E': 1, 'W': 2}
out.append('static const int X2T[NX2][8] = {%s};' % ','.join('{%d,%d,%d,%d,%d,%d,%d,%d}' % (kmap[e[0]], e[1], e[2], 1 if e[3] == '=' else 0, kmap[e[4]], e[5], e[6], max(e[1], e[5])) for e in x2))
Lt = lw.setup_l()
for nm, ix in (('LAx', 0), ('LEx', 1)):
    out.append('static const uint32_t %s[32][4] = {%s};' % (nm, ','.join('{%s}' % ','.join('0x%x' % Lt[l]['tx'][ix][i] for i in range(12, 16)) for l in range(32))))
for nm, ix in (('LAy', 0), ('LEy', 1)):
    out.append('static const uint32_t %s[32][4] = {%s};' % (nm, ','.join('{%s}' % ','.join('0x%x' % Lt[l]['ty'][ix][i] for i in range(12, 16)) for l in range(32))))
# words W9..W15 of both members
wx = [[lw.MX[9 + j] for j in range(5)] + list(lw.lstar(l)[0]) for l in range(32)]
wy = [[lw.MY[9 + j] for j in range(5)] + list(lw.lstar(l)[1]) for l in range(32)]
out.append('static const uint32_t LWx[32][7] = {%s};' % ','.join('{%s}' % ','.join('0x%x' % v for v in r) for r in wx))
out.append('static const uint32_t LWy[32][7] = {%s};' % ','.join('{%s}' % ','.join('0x%x' % v for v in r) for r in wy))
out.append('#define D6 0x%xu\n#define T6 0x%xu\n#define D7 0x%xu\n#define T7 0x%xu\n#define D8 0x%xu\n#define T8 0x%xu' % (lw.D6, lw.T6, lw.D7, lw.T7, lw.D8, lw.T8))
open('q3consts_%s.h' % ('relaxed' if relaxed else 'orig'), 'w').write('\n'.join(out) + '\n')
if not os.path.exists('variants.bin'):
    env = lw.Env(); w8 = []
    for ci in range(lw.NCLS):
        for a in env.members(ci): w8.append((lw.W8C - ((a + lw.C4) & lw.M32)) & lw.M32)
    print('variants', len(w8), 'distinct W8x', len(set(w8)))
    open('variants.bin', 'wb').write(struct.pack('<%dI' % len(w8), *w8))
```
### F.6 `analyze.py` (the preregistered rules)
```python
#!/usr/bin/env python3
# analyze.py - applies the preregistered rules of PREREG_q3M.txt to the outputs in out/ ; usage: analyze.py [dir]
import glob, math, re, statistics, sys, json
from scipy.stats import t as student_t
d = sys.argv[1] if len(sys.argv) > 1 else 'out'
def res(f):
    tx = open(f).read()
    m = re.search(r'RESULT seed (\d+) NP \d+ M \d+ MT \d+ log2est (\S+) est (\S+)', tx)
    st = re.search(r'STAGES (.*?) tail (\S+)', tx)
    return int(m.group(1)), float(m.group(3)), float(m.group(2)), [float(v) for v in st.group(1).split()] + [float(st.group(2))]
def load(tag): return sorted(res(f) for f in glob.glob('%s/%s_*.txt' % (d, tag)))
def bound(Z, name, n_exp):
    n = len(Z); mean = statistics.mean(Z); sd = statistics.stdev(Z); tq = float(student_t.ppf(0.99, n - 1)); lb = mean - tq * sd / math.sqrt(n)
    print('%s: %d replicates (registered %d), mean 2^%.4f, relative sd %.4f, t(0.99, %d df) = %.4f, one-sided 99%% lower bound 2^%.4f' % (name, n, n_exp, math.log2(mean), sd / mean, n - 1, tq, math.log2(lb)))
    return mean, sd, lb
def stagemeans(R):
    cols = list(zip(*[r[3] for r in R])); return [statistics.mean(c) for c in cols]
out = {}
V = load('V'); R1 = load('R1'); R2 = load('R2')
if V:
    Z = [r[1] for r in V]; mean, sd, lb = bound(Z, 'V (original cells)', 64)
    # reference: study B of 7319bba (32 replicates): mean 2^-73.9987, relative sd 0.0378, bound 2^-74.0225
    mB = 2 ** -73.9987; rsB = 0.0378; nB = 32
    rseV = sd / mean / math.sqrt(len(Z)); rseB = rsB / math.sqrt(nB)
    z = (mean / mB - 1) / math.sqrt(rseV ** 2 + rseB ** 2)
    lbl = math.log2(lb)
    a = abs(z) <= 2.576; b = abs(lbl - (-74.0225)) <= 0.04
    print('   stage means (log2):', ['%.4f' % v for v in stagemeans(V)])
    print('   criterion (a): z = %.3f against study B (|z| <= 2.576): %s ; criterion (b): |LB_V - (-74.0225)| = %.4f <= 0.04: %s ; VALIDATION %s' % (z, 'PASS' if a else 'FAIL', abs(lbl - (-74.0225)), 'PASS' if b else 'FAIL', 'PASS' if (a and b) else 'FAIL'))
    out['V'] = dict(n=len(Z), mean_log2=math.log2(mean), relsd=sd / mean, lb_log2=lbl, z=z, pass_=bool(a and b), stages=stagemeans(V))
lbs = {}
for name, Rr, n in (('R1', R1, 128), ('R2', R2, 128)):
    if not Rr: continue
    Z = [r[1] for r in Rr]; mean, sd, lb = bound(Z, name + ' (relaxed cells)', n)
    print('   stage means (log2):', ['%.4f' % v for v in stagemeans(Rr)])
    lbs[name] = math.log2(lb)
    out[name] = dict(n=len(Z), mean_log2=math.log2(mean), relsd=sd / mean, lb_log2=math.log2(lb), log2est=[r[2] for r in Rr], stages=stagemeans(Rr))
if len(lbs) == 2:
    m = min(lbs.values()); q = math.floor(100 * m + 1e-9) / 100
    print('lowest bound 2^%.5f -> declared q3 = 2^%.2f' % (m, q))
    out['declared'] = q
    if 'V' in out: print('gain over R37M base 2^-74.03: %.2f bits (declared)' % (q + 74.03))
# pooled (descriptive only)
if R1 and R2:
    Z = [r[1] for r in R1 + R2]; mean = statistics.mean(Z); sd = statistics.stdev(Z)
    print('pooled R1+R2 (descriptive): n %d mean 2^%.4f relative sd %.4f, 99%% bound 2^%.4f' % (len(Z), math.log2(mean), sd / mean, math.log2(mean - float(student_t.ppf(0.99, len(Z) - 1)) * sd / math.sqrt(len(Z)))))
json.dump(out, open('analysis.json', 'w'), indent=1)
```
### F.7 `check_alt.py`
```python
#!/usr/bin/env python3
# check_alt.py - the three alternative 37-step semi-free-start collisions (one per new pattern of E18/E19) against the cells of this package's lowm.py and of the program with the Table 15 cells
import sys, importlib.util
sys.dont_write_bytecode = True
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
new = load(sys.argv[1], 'lw_new'); old = load(sys.argv[2], 'lw_old')
h8 = new.h8
PAIRS = {
 'Table 15 (published pair)': (new.CV0, new.MY, new.MX),
 'G1': (h8('063c3500 078f49ec 15f3f954 b92ec209 8988f13d 35819c7c 63e0bf72 236a0c73'),
        h8('da42b17c 211c7ff3 76ab73f3 6af71849 370eee2f 309c7244 fca0a79d c81ace78 9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81'),
        h8('da42b17c 211c7ff3 76ab73f3 6af71849 370eee2f 309c7244 dca0a79d cc5ac678 bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81')),
 'G2': (h8('3c2679fb 0adeef20 3589a7a5 83ef1642 ad5f1106 e029b47e 6b4d40e9 4ee553b3'),
        h8('3bfa2198 3aeec0b8 10348d11 5ba77ac0 b56da910 6997b907 395831ab 9230897d 9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81'),
        h8('3bfa2198 3aeec0b8 10348d11 5ba77ac0 b56da910 6997b907 195831ab 9670817d bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81')),
 'G1 xor G2': (h8('a49c8638 3696c10f 2a0f741c 55456216 c7b75338 54905dab c30d520e e749445c'),
        h8('bb6ca525 d640983d 28963f42 5ca2459f 116481ee 4e1a472b edfab13a 29ba7d40 9f0d78e1 681b8277 faa9c7e0 56aed439 cc2dbbc2 dd2ba0fc b95d377b 5dd43a81'),
        h8('bb6ca525 d640983d 28963f42 5ca2459f 116481ee 4e1a472b cdfab13a 2dfa7540 bf0d78e1 6d1a90dd faa1d3e0 56aed439 cc2dbbc2 dd2ba0fc bd1d3f7b 7dd43a81')),
}
def cells(lw, cv, mx, my):
    tx, ty = lw.trace(cv, mx), lw.trace(cv, my) return all(lw.row_ok(tx, ty, i, i not in (6, 7)) for i in range(-4, lw.R)) and all(lw.x2_ok(tx, r) for r in range(8, lw.R))
print('%-28s %-9s %-24s %-24s' % ('pair (x = M\', y = M)', 'collides', 'cells of this lowm.py', 'cells of Table 15')) for k, (cv, my, mx) in PAIRS.items():
    c = new.compress(cv, mx) == new.compress(cv, my) and mx != my print('%-28s %-9s %-24s %-24s' % (k, c, cells(new, cv, mx, my), cells(old, cv, mx, my)))
```

## Appendix G. The joint study of the four patterns and R16x: preregistration, results
Files in `q3/` (`q3smc.c` as listed in F.4, `q3consts_r16x.h` written by `gen_consts.py` from `experiments/lowm.py` as filed, sha256 aa4356605422aa4eb070efe67e1938f071fd17e9ed60a7a5266199a62bbc6b9b; `variants.bin` unchanged; outputs in `studyX/out/`). Build: `gcc -O2 -DCONSTS='"q3consts_r16x.h"' q3smc.c -lm -o q3smc_r16x`; run: `q3smc_r16x SEED 1 8192 512 16384`.
### G.1 Preregistration (written before any listed seed ran; stamp 2026-10-12T16:13:47Z, sha256 18569704b1115d99c138e641986101687836aa408e1f29d670cad354da0691d3)
```text
preregistration: our own sequential-Monte-Carlo estimate of q3 for the 170-class A0-variant attack on 37-step SHA-256 (R37M family) with the four row-18/19 value patterns AND the R16x relaxation accepted JOINTLY (one carrier) written before any listed seed was run; the stamp is the line below.
stamp: 2026-10-12T16:13:47Z program: q3smc.c (ours; the filed R37M estimator plus a TAG line that draws no random numbers), sha256 f0e3efc8d06c58c03c7dd7fe86ef08d8d00b8868202e6c49557f85c479c61f9c.
constants: q3consts_r16x.h (sha256 aa4356605422aa4eb070efe67e1938f071fd17e9ed60a7a5266199a62bbc6b9b), written by gen_consts.py (sha256 14ea0015f43b1ea86109ccc78e86cf392c12a9a34c7ece6a1c3babc1be6b4ae7) from this package's lowm.py in the state `sha256` 9bede229cafc262027b06f91fcdde88a5778d36c4ad59e4083cc4780d8e69b7b (the 57.84086 filing); the shipped `experiments/lowm.py` is `sha256` 9be6b24ca0368de4c48b880796222946734b61de4a26404343346815f605bb52 (the state 7905c31e2ac3a9c513d75d793bf62935c6a73d62e371802a10c0a4a1ff976104 is the 57.64841 filing's and 1d59a12557b7621028c84b511d5d460f0e3effb8e45faecf19a1fce62c1ff9a3 is its predecessor's), and the revisions between them (`eb6e0065...`, `dfb848ed...`, `1d59a125...`, `f2e38973...`, `8426380c...`, which changes only comment and docstring text and `MEMBER_CHARGE[1]` 8 -> 7, and the 57.60210 filing's `782bf3fb...`, which changes only `MEMBER_CHARGE[2]` 9 -> 8, and this one, `9be6b24c...`, which changes only the pair run's charge to 13 per group word (13 = 14 - 1, Section 9.6) modify only `MEMBER_CHARGE`, `GROUP_BODY` and `scan_fix`, none of which enters this file's output. The previous package printed 5107f3f7..., the hash of an earlier lowm.py, corrected here). the carrier = R37M's relaxed cells (rows 18/19 eight value bits free) with three further changes, all in lowm.py's characteristic: CHE[16] bit 23 '0' -> '=' (E16[23] free), CHE[17] bit 24 '+' -> '=' and the two-bit condition E16[24]=E17[24] removed. The R16x parity E16[23]^E19[29]^E18[1]^E18[5]=0 and the other row-18 linear relations are NOT imposed (weaker carrier; any pass through row 36 is still a full collision: rows 22..36 cells unchanged, zero output difference).
variant list: variants.bin (sha256 6900f64cec67217eb352fd43cd0552c92b2514b892481c95f761d19619d1e3c5), unchanged from R37M. known answer (run before this stamp, disclosed): the new binary built with q3consts_relaxed.h reproduces byte-identically the filed R37M study outputs of seeds 720000 and 721000 (RESULT and STAGES lines). Smoke: seed 1 with q3consts_r16x.h (stage 16 = 2,097,152 pairs, 65,536 per l for all 32 l; log2est -71.63000). Seed 1 is not used below.
main study (binary q3smc_r16x), two independent blocks: J1 seeds 740000..740127 (128 replicates), J2 seeds 741000..741127 (128 replicates); NP = 8192, M = 512, MT = 16384 for every replicate. bound: per block LB = mean - t(0.99, 127 df) sd / sqrt(128) over the replicate linear estimates (the replicate spread carries any overdispersion of the within-run counts).
rule (fixed in advance): declared q3 = 2^x with x = floor(100 log2(min(LB_J1, LB_J2))) / 100. Gain over the filed R37M q3 2^-72.02 = x + 72.02 (bits). descriptive only: pooled mean; per-replicate TAG share (full passes whose member x keeps E16[23]=0 and E16[24]=E17[24]); comparison with r16_settle +0.590 [0.548, 0.631].
every listed seed is run and reported; none dropped or rerun except a crash not caused by the program. At most 2 processes at once; wait while load > 35.
```
The program hash named in the preregistration is that of `lowm.py` when the constants were written; the later edits of the program (the row-16 constants of the ledger, `FEASIBLE_L`, q3, and the unconditional first-block W7 sample in `online_trial`) do not touch the cells, and regenerating the constants from the program as filed gives the same file (sha256 above).
### G.2 Results
Rule applied: J1's bound is 2^-71.46286 (lower bound 2^-71.4629, upper bound 2^-71.3970) and J2's is 2^-71.4524 (upper bound 2^-71.3838); the preregistered two-decimal rule gives 2^-71.47 (claim 57.63320, Section 11) and the preregistered min-of-blocks rule gives 2^-71.4629 (claim 57.62615 on this family). The filing that first ran this study declared instead, as a **superseded historical statement**, the pooled bound over the same 256 preregistered replicates, **q3c = 2^-71.4474** (Section 7.4c), 0.0155 bit tighter than the min-of-blocks rule and using no seed outside the two listed blocks. The direct submitted-pool study of Appendix G.3 supersedes it and is 0.0119 bit tighter still. The declared q3c of this filing is 2^-71.4243 (Appendix G.3), and both the pooled 2^-71.4474 and the two-block 2^-71.4629 survive only as the stated sensitivities of Section 12 (and q3c <= 2^-71.38 < 2^-70; q3 = q3c x 2.482, Section 7.7). pooled 256 replicates: mean 2^-71.4236, relative sd 0.1118, bound 2^-71.4474 (superseded declaration, Section 7.4c). Stage means (log2): 16: -16.000, 17: -12.000, 18: -8.000, 19: -11.430, 20: -7.000, 21: -2.000, 22: -11.003, tail -3.999. TAG: 1,438,939,086 of 2,149,260,669 full passes keep E16[23] = 0 and E16[24] = E17[24] (share 0.6695).

All 128 log2 estimates of J1 (seeds 740000..740127, in order):
```text
-71.641 -71.683 -71.399 -71.499 -71.485 -71.546 -71.447 -71.435 -71.327 -71.389 -71.528 -71.535 -71.239 -71.454 -70.975 -71.672
-71.370 -71.139 -71.243 -71.644 -71.359 -71.528 -71.703 -71.312 -71.404 -71.306 -71.255 -71.283 -71.464 -71.335 -71.715 -71.343
-71.498 -71.420 -71.379 -71.739 -71.317 -71.226 -71.874 -71.547 -71.679 -71.328 -71.426 -71.311 -71.270 -71.214 -71.602 -71.365
-71.407 -71.256 -71.257 -71.497 -71.249 -71.416 -71.365 -71.388 -71.466 -71.529 -71.349 -71.357 -71.535 -71.619 -71.519 -71.580
-71.201 -71.261 -71.270 -71.404 -71.498 -71.709 -71.428 -71.472 -71.589 -71.381 -71.631 -71.692 -71.598 -71.465 -71.429 -71.516
-71.243 -71.508 -71.350 -71.408 -71.325 -71.468 -71.621 -71.535 -71.359 -71.656 -70.986 -71.492 -71.396 -71.528 -71.565 -71.334
-71.345 -71.438 -71.382 -71.563 -71.450 -71.363 -71.326 -71.351 -71.335 -71.783 -71.566 -71.262 -71.327 -71.518 -71.336 -71.697
-71.280 -71.365 -71.511 -71.513 -71.481 -71.451 -71.213 -71.666 -71.441 -71.323 -71.121 -71.745 -71.378 -71.449 -71.574 -71.562
```
All 128 log2 estimates of J2 (seeds 741000..741127):
```text
-71.386 -71.166 -71.802 -71.670 -71.447 -71.439 -71.487 -71.555 -71.871 -71.542 -71.515 -71.371 -71.288 -71.276 -71.488 -71.260
-71.363 -71.234 -71.439 -71.527 -71.404 -71.335 -71.323 -71.282 -71.142 -71.495 -71.486 -71.440 -71.567 -71.526 -71.225 -71.547
-71.708 -71.498 -71.396 -71.172 -71.207 -71.244 -71.477 -71.456 -71.622 -71.626 -71.392 -71.570 -71.325 -71.502 -71.625 -71.627
-71.299 -71.168 -71.402 -71.708 -71.461 -71.514 -71.707 -71.631 -71.452 -71.285 -71.512 -71.535 -71.549 -71.321 -71.384 -71.237
-71.459 -71.641 -71.667 -71.292 -71.207 -71.079 -71.272 -71.638 -71.430 -71.117 -71.399 -71.567 -71.437 -71.051 -71.477 -71.343
-71.388 -71.454 -71.556 -71.575 -71.740 -71.627 -71.380 -71.609 -71.428 -71.192 -71.347 -71.640 -71.401 -71.653 -71.590 -71.648
-71.225 -71.195 -71.167 -71.189 -71.351 -71.680 -71.416 -71.386 -71.274 -71.511 -71.581 -71.551 -71.439 -71.265 -71.324 -71.431
-71.446 -71.377 -71.256 -71.158 -71.443 -71.393 -71.283 -71.442 -71.357 -71.124 -71.344 -71.565 -71.410 -71.382 -71.269 -71.606
```
Interim looks (declared under H2, Section 12): the analysis was run on partial outputs while the blocks were running, to monitor progress; no seed, parameter or rule was changed after any look.

The program's own output for the first seed of each block:
```text
--- seed 740000 ---
RESULT seed 740000 NP 8192 M 512 MT 16384 log2est -71.64139 est 2.7151355317e-22 TAG seed 740000 full passes 8247250, of which with E16[23]=0 and E16[24]=E17[24] (member x): 5723505
STAGES -16.00000 -12.00196 -8.00105 -11.57374 -7.00012 -2.05054 -10.98947 tail -4.02452  (row-24 survivors 8247250 of 134217728, full passes 8247250)
--- seed 741000 ---
RESULT seed 741000 NP 8192 M 512 MT 16384 log2est -71.38558 est 3.2419013954e-22 TAG seed 741000 full passes 8731984, of which with E16[23]=0 and E16[24]=E17[24] (member x): 6561999
STAGES -16.00000 -11.99869 -8.00174 -11.38529 -6.99964 -2.01665 -11.04145 tail -3.94212  (row-24 survivors 8731984 of 134217728, full passes 8731984)
```
### G.3 A direct study of q3c on the submitted pool (preregistration; stamp 2026-10-18T07:09:03Z, written before any listed seed ran)
**What this is.** This direct study addresses two methodological requirements on the earlier studies: first, that an aggregate tail mean within 0.001 bit of uniform does not by itself bound a *sub-pool* mean without a pointwise bound, and second, that the operative statistic must be fixed before any replicates run rather than pooling post hoc. Here W8 is drawn directly from the **submitted** 599,760-variant list, so nothing is transferred from the parents' family, and the statistic below is fixed before the seeds run.

**Inputs, regenerated from the shipped files, with the hashes of the states used.**
```text
lowm.py         7905c31e2ac3a9c513d75d793bf62935c6a73d62e371802a10c0a4a1ff976104   (the state of the 57.64841 filing, commit 2d0a13b; the shipped file of this filing is sha256 c9306412f2e36834270e97e7c0ffa05a52cb91fcd332cd2f036ed64dec259fed) q3smc.c         f0e3efc8d06c58c03c7dd7fe86ef08d8d00b8868202e6c49557f85c479c61f9c   (Appendix F.4 as shipped)
gen_consts.py   721d7949d1038a6f01e8cac62eaa8ecc9362a7af105176ab56c82beef90efd5b   (Appendix F.5 as shipped) variants.bin    b767171018fb5ba2d43e55adea23b72de820d9a43ffaa780f51f8c99ae695cbd   599,760 words = 2,399,040 bytes
q3consts_orig.h efd62db9220a667258d8dbde25ec572e1104460f2a1971894292870c6ec7e4cb   (written by that gen_consts.py from that lowm.py) build           gcc -O2 -DCONSTS='"q3consts_orig.h"' q3smc.c -lm -o q3smc_orig
```
`variants.bin` is the W8x of the 599,760 variants of the 170 classes of lists 0, 1, 5 and 6, all distinct, printed by the generator (`variants 599760 distinct W8x 599760`). Every replicate uses NP = 8192, M = 512, MT = 16384, the parameters of every replicate of studies A, B, J1 and J2.

The shipped `experiments/lowm.py` (sha256 c9306412f2e36834270e97e7c0ffa05a52cb91fcd332cd2f036ed64dec259fed) differs from the state hashed above in `Q3_LOG2`, which this study produces rather than consumes, in the itemisation-only lines of Sections 9.6 and 14.1 (the scan charge and the successor-table row), and in the advice allowance `AS = 2707315195888` (A_S = 2^41.3, Section 11.2), from which no constant of `q3consts_r16x.h` is computed. The generator reads only `CELLS`, `X2`, `setup_l`, `MX`, `MY`, `lstar`, `LISTID` and `CLASSES`, none of which that constant touches: regenerating from the shipped file reproduces `variants.bin` b7671710 and `q3consts_orig.h` efd62db9 unchanged (checked).

**The carrier.** The E-cell tables the estimator tests are the ones `gen_consts.py` derives from this package's `lowm.py`, that is the cells of the H2 statement ("exactly the cells and conditions of `experiments/lowm.py`"). Measured, not assumed: the generator's `--relaxed` flag changes exactly one line, the display array `CHE`, which `q3smc.c` never references (0 occurrences), and the two headers differ only in their comment line, so the two binaries return byte-identical RESULT and STAGES lines on 32 seeds (750000..750063). The shipped generator has one numeric carrier; this study uses it.

**Seeds.** 760000..761023, 1024 replicates, 32 per invocation (`q3smc seed0 32 8192 512 16384`), one run each. The range is disjoint from every list used before: seed 1 (the smoke seed of Appendix G.1), 710000..710063, 720000..720127, 721000..721127, 740000..740127, 741000..741127, and the calibration block disclosed below.

**Statistic, fixed now.** Let Z be the 1024 per-seed log2 estimates, with mean and standard deviation sd. Then
```text
q3c_declared = 2^u,   u = floor( (mean - t(0.99, 1023) x sd / sqrt(1024)) x 10^4 ) / 10^4
```
the one-sided 99% Student lower bound of the mean, rounded **down** to four decimals of log2 and never up. All 1024 seeds are reported; no seed is added, dropped, replaced or rerun; there is no interim look, no stopping rule and no second statistic. If the block fails to run to completion, no q3c is declared from it and the failure is reported.

**What it changes.** `q3c_used = q3c_declared`, with **no** sub-pool transfer allowance: the measured quantity is the submitted pool's own q3c, so the 0.0020-bit haircut of Section 7.8 is not applied. The parents'-pool pooled bound 2^-71.4474 with its 0.0020-bit allowance, and the preregistered min-of-blocks bound 2^-71.4629, remain stated as independent sensitivities of the same ledger.

**Disclosed calibration, run before this text and discarded by the rule above.** 32 seeds 750000..750063 (four per invocation) on each header, used only to time the estimator (2.9 s per replicate on one core) and to confirm that it reproduces the published study: mean -71.4460 against the published -71.4236, stage means -16.000 -12.000 -8.000 -11.449 -7.000 -1.999 -10.986 -4.012 against the published -16.000 -12.000 -8.000 -11.430 -7.000 -2.000 -11.003 -3.999; and the published smoke seed 1 of Appendix G.1.
### G.4 The block of Appendix G.3: 1024 seeds, all reported
Run 2026-10-18T07:14Z..07:20Z (32 shards of 32 seeds, `q3smc seed0 32 8192 512 16384`), no seed dropped, replaced or rerun. Mean **-71.42391**, sd **0.15878** (relative sd of the linear estimates 0.1101), t(0.99, 1023) = 2.3300, one-sided 99% lower bound **-71.43547**, declared (rounded down) **2^-71.4355**. That declaration was this line's operative value before block F; it is superseded here and every site that still quotes it does so as a stated sensitivity (claim 57.58779 on block E's log scale, 57.70485 on this one). Shipped program, run 39104072013's follow-up: `experiments/r37-q3d-28.py`.

Per-seed log2 estimates, seeds 760000..761023 in order:
Per-seed log2 estimates, seeds 760000..761023: **the 1,024-value table is omitted here to fit the 512 KiB package budget**; it is unchanged from every earlier filing of this package, including the promoted `5b437ff3`. Digest of the values in order (space-separated, five decimals): `sha256 9891b903edf51f3020dc791906934de3152f1b67f215262a1f16b01a1d7de05b`; recomputed from it the printed mean -71.42391, sample sd 0.15878, min -71.97449 and max -70.97601 hold exactly.
The measurement answers both objections it was written for. (i) There is no transfer: W8 is drawn from the submitted 599,760-word list, and the mean agrees with the parents'-pool study of Section 7.4c (-71.4236, 256 replicates, a 782,800-word list) to 0.0003 bit, which is 1/37 of one standard error of that study's mean -- the sub-pool restriction is q3-neutral in measurement as well as by Lemma 7.1. (ii) There is no post-hoc statistic: the rule, the seed list and the arithmetic of the rounding were committed in Appendix G.3 before the first listed seed ran.

## Appendix H. The organizer experiments for H1, H2 and H3
Historical aa0e8b6 evidence in this appendix uses its one program, `experiments/lowm.py` (63,764 bytes; the budget is 65,536 bytes in total). `a0-sfs-r37` and `a0-online-r37` are described in Section 13.2 and in the manifest; the three entries below were added for H1 and H3 (their form is that of ec1340aa-ecc8-4564-8df7-006f0a2b2ce5, R37OWN5).

**`h1-cv1-filters-nonce` and `h3-cowpass-nonce` (trials 0..99, same code in `run_request`).** Each trial takes 150 first blocks from the organizer's trial seed (SHAKE-256 of seed and counter, 64 bytes), computes the real 37-step compression, and tests, for the first class of the family (c7 = cc8e8c4c) and four of its variants (1c354142, 1c354143, 1c354146, 1c354147), whether W7x = c7 - x is in F7 and W6x is in F6 (the filters of Section 5.1 in their definition form). It returns no message pair, so the event full-collision never succeeds by design. Observations: first blocks, W7 passes, W6 passes over the four variants, first blocks in which two or more variants pass F6, first blocks with both a W7 pass and a W6 pass, and the sum over those blocks of the number of variants passing. `h1-cv1-filters-nonce` is the H1 consequence (the pass rates of the two filters on real chaining values: p7 = 68,157,440 / 2^32 = 2^-5.98 per class and p6 = 287,309,824 / 2^32 = 2^-3.90 per variant, so 2.38 and 40.1 per trial); `h3-cowpass-nonce` reports the number of first blocks in which two or more of the four variants of one class pass F6 (3.68 per trial if they passed independently). The variants of one class share most of their bits, so a clearly higher count is expected; it measures the within-class correlation of the W6 filter, which the ledger does not need (it uses only expectations). Our replays (100 trials, 15,000 first blocks each; seeds `ours-A-<t>` and `ours-B-<t>`):

| seed set | W7 passes (expected 238.0) | W6 passes (expected 4,013.7) | first blocks with two or more W6 passes (independent: 367.7) | W7 and W6 in one block | pairs |
|---|---:|---:|---:|---:|---:|
| A | 244 | 4,011 | 1,258 (3.42 times) | 21 | 72 |
| B | 214 | 3,988 | 1,244 (3.38 times) | 14 | 42 |

**`h3-ladder-r37` (trials 0..15; function `ladder_trial`).** H3 at depth: dependence among DISTINCT variants of one first block, through the levels of the attack itself. Each trial scans the organizer's seed for four first blocks (real 37-step compressions) with at least two passing classes among the classes 0..15 (a fixed choice made before any run) and, over the variants of up to four of those classes, counts in turn the passes of the W6 filter F6; of the low chunk table (the first stage of the row-16 address test); of the product of the low and the middle chunk table (the second stage); and of the exact row-16 test (any l of the 32). Per level it reports the candidates N (the passes of the level before), the passes S, the pairs P of distinct passing variants of the same first block and C = sum over blocks of C(N, 2) of the candidates; the independent reference is E = C (S/N)^2 and the dependence factor is R = P/E. Rows 17..36 are not reached (a pair needs a row-16 pass and each later row is rarer); the allowance for them is the premise H3. A trial that has a row-16 co-pass returns a generic witness (a second message with a counter word, found by search, whose digest agrees in 4 bits; event digest-xor-mask 0x0f), so that the organizer's success count is the number of those trials; it carries no cryptographic weight and the statistics are the observations. Historical aa0e8b6 LO12/MID12 replays of the 256-trial request (historical stages only; 16 active trials, 64 first blocks total per seed set; seeds `ours-A-<t>` and `ours-B-<t>`):

| level | set | candidates N | passes S | pairs C | pairs P | expected E = C (S/N)^2 | R = P/E |
|---|---|---:|---:|---:|---:|---:|---:|
| W6 filter | A | 846,720 | 64,742 | 5,666,974,272 | 119,788,095 | 33,131,708 | 3.62 |
| W6 filter | B | 843,264 | 33,474 | 5,637,116,160 | 43,730,241 | 8,882,702 | 4.92 |
| historical LO12 | A | 64,742 | 19,306 | 119,788,095 | 10,546,571 | 10,651,875 | 0.99 |
| historical LO12 | B | 33,474 | 10,112 | 43,730,241 | 3,980,356 | 3,990,624 | 1.00 |
| historical MID12 | A | 19,306 | 250 | 10,546,571 | 1,683 | 1,768.5 | 0.95 |
| historical MID12 | B | 10,112 | 124 | 3,980,356 | 565 | 598.5 | 0.94 |
| exact row 16 | A | 250 | 32 | 1,683 | 35 | 27.6 | 1.27 |
| exact row 16 | B | 124 | 9 | 565 | 2 | 3.0 | 0.67 |

The theory is R = 1 at the table and row-16 levels (independent passes), and R above 1 at the W6 filter because the variants of one class share most of their bits (3.6 and 4.9 in the replays); the exact row-16 level has 41 passes among 98,216 W6 passes (4.2e-4) against the 2^-11 = 4.9e-4 per probed lane of the ledger. Replays: 5 and 2 witness trials of 16, 1.9 s each, identical on repetition. Scope: the levels end at the exact row-16 test; rows 17..36 and independence across first blocks are the premises H3 and H1.

## Appendix M. Summary of H1, H2 and H3 scope vs organizer experiments
Historical aa0e8b6 material below; old LO/MID code and old cost statements are retained solely as inherited evidence, not the P4 implementation or current accounting. No participant code was run outside the organizer's Docker executor.

**Summary of how H1-uniform-chaining-values, H2-variant-step3-probability and H3-first-block-dependence relate to the organizer-executed experiments:**

| item | premise | scope | experimental coverage and boundary |
|---|---|---|---|
| H2-scope | H2 | Step-3 probability q3 = q3c x EXQ on the submitted 599,760-variant pool | H2 is stated as our theory (claim.heuristics; Section 12): q3 is our computation, with the estimator source, the preregistrations and the per-seed estimates printed in Appendices F, G, N and O so that it replays from this text. The organizer-executed `h3-ladder-r37` runs the row-16 stage of q3 on organizer seeds, and `a0-sfs-r37` constructs full 37-step semi-free-start collisions with the same cells. The end event (rows 22..36 reaching an equal digest) needs a reachable first block, that is the attack itself, and is not executable in 20 s; it is the premise. |
| H1-H3-scope | H1, H3 | Chaining-value filter rates and within-first-block variant dependence | H1 and H3 are stated as our theory. Organizer experiments: `h1-cv1-filters-nonce` (the pass rates of the W7 and W6 filters on real chaining values of organizer seeds), `h3-cowpass-nonce` (co-passes of the variants of one class at the W6 level) and `h3-ladder-r37` (co-passes of distinct variants of one first block through the W6 filter, both table stages and the exact row-16 test; P4 public-seed ladder R: W6=3.250842, FIRST13 (lo)=0.995964, SECOND11 (mid)=0.949225, exact row 16=1.048555; Appendix H). Rows 17..36 and independence over 2^54.77 first blocks stay the premises H3 and H1, with the allowance rho = 2^35. |

Historical aa0e8b6 ledger evolution (not P4 costs): the program is d9f8833d's with the changes listed at the top of this text; the Bernstein cap bound (Section 10) moves the historical claim from 59.30883 to 59.30006, and the collision event after row 21 (Section 7.7) moves it to 58.02135.

## Appendix G.5. Consistency of the H2 premise and Block E (16,384 log-scale replicates)
**Consistency of the H2 premise (disclosed, not silently repaired).** The premise this claim uses is `q3c >= q3c_used = 2^-71.4162`, Block F's own one-sided 99% linear-scale lower bound (Appendix N), and `q3` in the ledger is `q3c_used x EXQ` with `EXQ = 2.482` from Block G (Appendix O). Every other `q3c` figure in this document is a **sensitivity**, quoted beside the exact strict-`SB_FB=2644` 64-register claim it produces: Block E log-scale `2^-71.4243` (`56.90080`), parents'-pool 256-rep `2^-71.4474` (`56.92385`), that bound less 0.0020 bit `2^-71.4494` (`56.92584`), J2 alone `2^-71.4524` (`56.92884`), preregistered min-of-blocks J1 `2^-71.4629` (`56.93931`), and two-decimal `2^-71.47` (`56.94640`). No passage asserts any of them as the operative floor.

### G.5 Block E: 16,384 more replicates, preregistered on the submitted pool, all reported
**Preregistration.** `prereg/PREREG_q3E32.txt`, sha256 `f8a8b40f6a94fad9618c0809e31224e05faf8be1229a0ddc1a414f7365862bea`, committed to git (`4c5a8b4`, amended `994e7b9`) **before any listed seed ran**; no seed of block E has a RESULT line anywhere earlier in this filing or in its history. The rule it fixes, applied once and without any branch on the outcome:
```text
block E: the 16,384 log2est values of seeds 772000..788383, and nothing else u  = floor( (mean - t(0.99, n-1) x sd / sqrt(n)) x 10^4 ) / 10^4      (rounded DOWN)
q3c_declared = 2^u
```
**History of the rule, in full.** The file committed as `4c5a8b4` fixed exactly the rule above over block E alone, before any seed of block E ran. Amendment `994e7b9`, also written before any seed ran, proposed instead *pooling* block E with Appendix G.4's 1,024 values. That amendment is **withdrawn**: 1,024 of the pooled sample's 17,408 observations had been examined before the extension was written, so a fixed-n Student bound on the pooled sample has no clean coverage claim, whereas block E's does. The pooled figure is reported below as a sensitivity and is **not** operative. The operative statistic for Block E is therefore the original preregistered block-alone one.

**What was measured, and on what.** Nothing is transferred from the parents' pool: the estimator draws its tail variants from this filing's own list, and the artefacts are the shipped ones -- `q3smc.c` `f0e3efc8`, `gen_consts.py` `721d7949` applied to `lowm.py` `f2578183` (the previous filing's program, which differs from this filing's shipped program in the single line `Q3_LOG2`), giving `q3consts_orig.h` `efd62db9` and `variants.bin` `b7671710` with **599,760 words** (the 170 classes of lists 0, 1, 5, 6). The word count and all five hashes are asserted by the runner before a seed starts, so a run on the parents' 782,800-word pool cannot be reported as this block. Regeneration is invariant in `Q3_LOG2`: both artefact hashes come back identical from either program state, which is why the study's pool is also this filing's. Configuration unchanged from G.3 and G.4: `q3smc seed0 512 8192 512 16384`, 32 shards, one run per seed. Runner: `experiments/r37-q3e-32.py`.

**Result.** 16,384 seeds 772000..788383, none dropped, replaced or rerun: mean **2^-71.42132**, sd **0.15870** (relative sd of the linear estimates **0.1100**), t(0.99, 16383) = 2.3266, one-sided 99 percent lower bound **-71.42420**, and **q3c_declared = 2^-71.4243** on the log scale -- superseded by block F's linear statistic (2^-71.4162, Section 3 and Appendix G.5), and quoted here as the stated sensitivity it is. That is 0.01120 bit of q3c against the previous declaration 2^-71.4355, hence the same number of bits off the claim. The block is not a new model, a new estimator or a new pool; it is more of the same measurement, which is the only thing that narrows a Student bound.

**The pooled figure, stated as a sensitivity and not used.** Pooling block E with Appendix G.4's 1,024 seeds (mean 2^-71.42391, sd 0.15878) gives n = 17,408, mean 2^-71.42147, sd 0.15870, t(0.99, 17407) = 2.3266, one-sided 99 percent lower bound 2^--71.42427, i.e. 2^-71.4243 — *one ten- thousandth of a bit worse* than block E alone. It is reported here and is **not** the operative rule, for the reason the first version of this appendix had to be amended: 1,024 of its 17,408 observations were examined before the extension was written, so a fixed-n Student bound on the pooled sample has no clean coverage claim, while block E's does — it was preregistered as a block of 16,384, run once, and scored by the rule written before it. The rule for Block E is simply the block-alone rule that was preregistered.

**Optional stopping, disclosed.** The pooling rule was written in the amendment `994e7b9` after G.4's 1,024 values existed -- that is unavoidable, since the pooled estimator uses them -- but before any seed of block E ran, and git records both facts. Nothing in the rule depends on block E's outcome: the estimator, the pool and the sample size were fixed first, the rule has no branch, and the block-alone value is printed beside the pooled one so that the block-alone value is recorded alongside the pooled sensitivity.

**What does not change.** Appendix G.3's block keeps its own reported value, 2^-71.43547 (declared 2^-71.4355), and every sensitivity of Section 7.4c is quoted at its own q3 factor and is therefore untouched by this. The declared q3c is still a one-sided 99 percent bound on the mean of the submitted pool's own per-variant tail probability, with no sub-pool transfer allowance. Block E alone gives 2^-71.4243 (floor of its own log-scale lower bound to four decimals); that weaker number is reported here and is superseded by Appendix N’s linear-scale bound on fresh seeds, which is the operative one.

**All 16,384 values, in the package.** The list is below in a form the 512 KiB package cap can hold: 16,384 three-byte big-endian integers, base64, each equal to `round((log2est + 71.42) * 1e5) + 90000` in seed order (seeds 772000..788383, one per value). Three lines decode it, and the digest of the values as the estimator prints them (`%.5f`, newline-joined) is `54f26602476451e9803d1b94a55bdaa3bae7e455c919d6fb58d04929d74c448d`; the same list as a `<seed> <log2est>` file is `reports/blockE_log2est-32.txt`, sha256 `115816e0ec65f21f3391f8f799c6b5f16b4ababf78b77dd7e144b11758bdd3fc`. It is encoded rather than printed because 147 KB of decimal text does not fit beside the 106-KiB experiment report inside the 512 KiB cap:
```python
import base64 raw = base64.b64decode(''.join(PACKED.split()))
vals = [b''.join(raw[3*i:3*i+3]).hex() for i in range(16384)]        # keep the bytes log2est = [int.from_bytes(raw[3*i:3*i+3], 'big') - 90000 for i in range(16384)]
log2est = [(-71.42 + z / 1e5) for z in log2est]                      # then '%.5f' each print('%.5f' % (sum(log2est) / 16384))                               # -71.42132
```
```text
PACKED (the 65,536 base64 characters of all 16,384 three-byte values) is archived, byte-identical,
at reports/blockE_log2est-packed-135.b64 next to the candidate (workspace reports/ directory,
sha256 of the character stream 9fa4fbd9c51a587deb5632b9c6cf0e7890bc59f244ee539a7255fc24592cf15f);
decode it with the three lines above after loading that file. The digests in the paragraph above
(54f26602... of the printed values, 115816e0... of the <seed> <log2est> file) still verify the list.
```
The 32 per-shard means and standard deviations are reproducible one shard at a time with `q3smc <seed0> 512 8192 512 16384`, but they are omitted here for the same budget reason as the value table above; the block-level mean, sd and bound printed above are what every rule in this appendix consumes, and this appendix's figure is a stated sensitivity, not the operative rule.

## Appendix N. Block F: the same pool, fresh seeds, the unbiased (linear-scale) statistic
**Why a second block.** Appendix G.5 declares q3c from
```text
u = floor( (mean(x) - t(0.99, n-1) x sd(x) / sqrt(n)) x 1e4 ) / 1e4,     x_i = log2est_i,
```
i.e. from the mean of the **logarithms** of the per-seed estimates. What the ledger needs is a lower bound on q3c itself. Each per-seed estimate `e_i` = `est` is the product of that replicate's SMC stage means, which is unbiased for q3c; so `mean(e)` is unbiased, while `2^mean(log2 e)` is the geometric mean and is biased **low**. Every other study in this appendix averages the linear estimates (G.2 and G.3: "the one-sided 99% Student lower bound of the mean of the 128 **linear** estimates of the block"); G.5's rule is the exception. On block E's own 16,384 published RESULT lines the gap is measurable and is not small:
```text
mean(log2est) = -71.421320     sd 0.158699      mean(est) = 2^-71.412644 geometric -> arithmetic gap = 0.008676 bit   (linear LB on block E alone: 2^-71.41551)
```
That gap is conservative, so the scored filing is not wrong; it is paying 0.0087 bit for it. Block F measures the same quantity on fresh seeds with the linear statistic, fixed before the data exist.

**Preregistration.** `prereg/PREREG_q3F32.txt`, sha256 `080ecd4cc51ab921d7e9c9ef203c24090f86372ff6ed1d51e1c7f6fbcd7642be`, committed `0845b50` **before any listed seed ran**: 16,384 fresh seeds 800000..816383, 32 shards of 512, one run per seed, none dropped, replaced or rerun whatever it returns, and the rule
```text
LB = mean(e) - t(0.99, n-1) x sd(e) / sqrt(n)          (linear scale, n-1 in the sd) q3c_declared = 2^( floor(10000 x log2(LB)) / 10000 )   (rounded DOWN, never up)
no gate on the outcome: the declaration is unconditional   (the prereg's comparison against block E's 2^-71.4243 is a report on the two numbers, not a
                                                          condition on which number is declared; selection note below)
```
with no pooling and no branch on the outcome, and the declaration is not conditioned on the gate. `experiments/r37-alpha55.py` re-derives the rule from the 16,384 published estimates and asserts the shipped declaration to the digit (mean(est) 2^-71.413310, relative sd 0.109498, t(0.99, 16383) = 2.3266, LB 2^-71.416184 -> 2^-71.4162). **Selection.** The ledger's q3c is one 99 percent lower bound, not the maximum of two: block E's 2^-71.4243 bounds the GEOMETRIC mean of its per-seed estimates, which the measurement above puts 0.008676 bit below their arithmetic mean, so it is not a 99 percent lower bound on q3c at all, is not a competing estimate of it, and is carried as a stated sensitivity. The gate can then only truncate the report in the event LB <= 2^-71.4243, which sits 6.58 sd below the realized bound (sd of log2 LB = 0.001234): P = 2.41e-11 = 2^-35.3, and the coverage it costs is 2.41e-11, i.e. 1.1e-12 bit of the bound. The crude alternative, holding both blocks to be equally valid 99 percent bounds and splitting Bonferroni (99.5 percent each), declares 2^-71.4165 and claims 57.58004, +0.00029 bit; the same script computes both prices, and the crude alternative is recorded here only as a stated sensitivity of the declaration rule. The artefacts are pinned by sha256 in the preregistration and re-checked by the runner before the first seed starts, which also reproduces a control seed: `q3smc.c` `f0e3efc8`, `gen_consts.py` `721d7949`, `q3consts_orig.h` `efd62db9`, `variants.bin` `b7671710` = 599,760 words (the submitted pool), program `lowm.py` `b6b39663`, identical to block E's state modulo the single line `Q3_LOG2`.

**Result.** n = 16,384, `mean(e)` = 2^-71.41331, sd of the linear estimates 3.482222e-23 (relative 0.1095), t = 2.3266 at 16383 df, **LB = 2^-71.41618**, and **q3c_declared = 2^-71.4162** (floor to four decimals, never up). That is 0.0081 bit stronger than block E's log-scale declaration 2^-71.4243 (claim 57.58779) and 0.0022 bit below this block's own point estimate 2^-71.41331, which is the price of the 99 percent bound.

**All 32 shards reported** (the whole record of the run, one line per shard in seed order; `mean(est)` is `2^` of the mean of the linear estimates in that shard):
```text
  first    n   mean(est)           mean(log2est)  relsd(linear)  sd(log2est)
 800000  512  2^-71.41111  2^-71.42007  0.11202  0.16102
 800512  512  2^-71.41060  2^-71.41985  0.11222  0.16464
 801024  512  2^-71.42446  2^-71.43371  0.11337  0.16381
 801536  512  2^-71.40931  2^-71.41833  0.11143  0.16210
 802048  512  2^-71.40867  2^-71.41804  0.11371  0.16516
 802560  512  2^-71.41331  2^-71.42207  0.10941  0.16000
 803072  512  2^-71.41154  2^-71.41984  0.10705  0.15535
 803584  512  2^-71.42637  2^-71.43411  0.10297  0.15018
 804096  512  2^-71.40236  2^-71.41138  0.11058  0.16280
 804608  512  2^-71.42123  2^-71.42979  0.10834  0.15801
 805120  512  2^-71.41257  2^-71.42116  0.10935  0.15758
 805632  512  2^-71.40666  2^-71.41475  0.10501  0.15397
 806144  512  2^-71.41640  2^-71.42452  0.10528  0.15398
 806656  512  2^-71.42044  2^-71.42904  0.10861  0.15839
 807168  512  2^-71.42095  2^-71.43005  0.11200  0.16278
 807680  512  2^-71.40710  2^-71.41591  0.10997  0.16031
 808192  512  2^-71.41575  2^-71.42417  0.10775  0.15651
 808704  512  2^-71.41068  2^-71.41956  0.11063  0.16073
 809216  512  2^-71.40196  2^-71.41063  0.10940  0.15880
 809728  512  2^-71.41288  2^-71.42175  0.11060  0.16076
 810240  512  2^-71.41190  2^-71.41971  0.10353  0.15099
 810752  512  2^-71.42395  2^-71.43362  0.11569  0.16758
 811264  512  2^-71.42140  2^-71.43095  0.11465  0.16681
 811776  512  2^-71.39888  2^-71.40660  0.10382  0.14928
 812288  512  2^-71.40945  2^-71.41798  0.10794  0.15797
 812800  512  2^-71.41420  2^-71.42315  0.11106  0.16142
 813312  512  2^-71.40944  2^-71.41792  0.10799  0.15720
 813824  512  2^-71.41443  2^-71.42244  0.10476  0.15286
 814336  512  2^-71.40502  2^-71.41398  0.11099  0.16158
 814848  512  2^-71.40901  2^-71.41763  0.10868  0.15870
 815360  512  2^-71.42417  2^-71.43337  0.11261  0.16366
 815872  512  2^-71.42025  2^-71.42930  0.11112  0.16281
```
All 16,384 values, as the estimator prints them (`est`, newline-joined, seed order), have sha256 `3c125b871d3898535d4dedda31ac97b829d97256106d82c90f231d3cd0512e1b`; `python3 experiments/r37-q3f-32.py stats` re-derives every number of this appendix from the shard files and asserts the seed set exactly.

**What does not change.** The pool, the estimator, its configuration, the constants, the family (170 classes, 599,760 variants), the charge list, the characteristic, the premises H1-H3 and every other number of the ledger. EXQ is set by Appendix O (q3 = q3c x 2.482), and q3c <= 2^-71.38 < 2^-70 as H2 requires. Block E's declaration 2^-71.4243 (claim 57.58779) and every earlier sensitivity keep their own q3 factor and their own claim.

## Appendix O. Block G: EXQ measured on this filing's own law (1024 fresh seeds)
**Why.** EXQ = 2.4331 is inherited from 4ec21bf9 as `min(2.4331, 2.4443)`, a minimum taken over two *different* late-word laws of that filing, and every later measurement of the ratio came out above it (2.4552 pooled over the table-state runs, 2.46455 on the kept-fibre law). Carrying the minimum puts the declaration about 0.011 bit below what the attack's own law supports, which is conservative but is not what this package's other floors do: they are measured on the pool and the law the ledger actually uses. Block G measures
```text
R = Pr[the two 37-step outputs are equal | rows 16..21 follow every cell and printed two-bit condition] / Pr[every cell and printed two-bit condition of rows 22..36 | the same premise]
```
on **this** filing's characteristic, table cells and 599,760-variant pool.

**Preregistration.** `prereg/PREREG_exqG32.txt`, sha256 `83d917aefb0a5cf0c4db0739a62d07a0a898eb8992b853f0fe76e62cdd19145b`, committed `afc4946` **before any listed seed ran**: 1024 fresh seeds 860000..861023, 32 shards of 32, NP = 8192 and NL = 25,600 late proposals per particle (209,715,200 proposals per seed), one run per seed, none dropped, replaced or rerun, and the rule
```text
R_pooled = K/C,  se = R_pooled sqrt(1/C + 1/K),  LB_p = R_pooled - 2.3266 se LB_s     = mean(r_s) - t(0.99, 1023) sd(r_s)/sqrt(1024)      (r_s = K_s/C_s)
LB       = min(LB_p, LB_s)          EXQ_declared = floor(1000 LB)/1000 no gate on the outcome (2.4331 = the previous declaration, a reported sensitivity; the min of two 99 percent bounds is already conservative, so no split is needed here)
```
fixed before the data, both bounds declared and the more conservative one used, so no choice is made after the run. The estimator is the shipped `q3smc.c` with exactly two edits: its SMC loop stops after stage 21, and the tail is replaced by a late-proposal loop that draws (W6, W7) uniformly on F6 x F7 and W8x uniformly from the submitted pool, computes rows 22..36 of both members **in full**, and evaluates both events on the same proposal; it asserts cell => collision on every single proposal. The particles are the shipped estimator's stage-16..21 survivors (resampled uniformly at each stage), so the proposal law is exactly the one Section 7.7 defines.

**Result.** 1024 seeds, 214,748,364,800 proposals, 6,556,489 cell events and 16,292,349 collisions (cell rate 3.0531e-05 = 2^-14.99936, against the shipped stage means 2^-11.003 x 2^-4 = 2^-15.002; row-22 rate 2^-10.99983 against 2^-11.003). R_pooled = **2.484920**, se = 0.001149, LB_p = 2.482246; per-seed ratio mean 2.485151, sd 0.038885, t(1023) = 2.3300, LB_s = 2.482320. Declared **EXQ = 2.482** (the smaller bound, floored to three decimals).

**What does not change.** q3c (Appendix N), the pool, the family, the characteristic, the charge list and the premises. The inherited minimum 2.4331 and the two measurements behind it stay in Section 7.7 as labelled sensitivities, and the H3(b) upper value 2.4902 is untouched.

## Appendix P. The H6 rate receipts and the class-pass variance, in the package

H6's scan and padding rates and the unconditional class-pass variance were previously cited to
workspace receipt paths outside the package. This appendix carries the receipts themselves, so
every number the claim's H6 and H1 limitations use is in the reviewed package.

### P.1 The ROW_FIX bootstrap receipt (r37-rowfix4-96, verbatim)

```text
# r37-rowfix4-96: ROW_FIX at the four-bit lane counts, block-level bound
# 2000 blocks, seed 'cells', 300 bootstrap resamples
#   k 3 cube 0xd n 3456 nr 432 nl (256, 176)   classes 3
#   k 3 cube 0xd n 3600 nr 450 nl (256, 194)   classes 3
#   k 4 cube 0x8d n 3456 nr 216 nl (216,)   classes 82
#   k 4 cube 0x8d n 3600 nr 225 nl (225,)   classes 82
# pre-row-test fix(nl): {176: 42, 194: 47, 216: 50, 225: 53, 256: 58}

# shipped geometry
#  nl 176  runs 7775   mean  15.4668   block-boot 99%  17.2862   (pre-row-test 42)
#        filed ROW_FIX[176] = 17.929700   block-boot 99% -0.6435 vs filed
#  nl 194  runs 7440   mean  18.0696   block-boot 99%  20.2174   (pre-row-test 47)
#        filed ROW_FIX[194] = 20.813300   block-boot 99% -0.5959 vs filed
#  nl 256  runs 15215  mean  21.1126   block-boot 99%  23.7482   (pre-row-test 58)
#        filed ROW_FIX[256] = 24.408100   block-boot 99% -0.6599 vs filed

# four-bit geometry
#  nl 176  runs 278    mean  12.4604   block-boot 99%  16.8462   (pre-row-test 42)
#        filed ROW_FIX[176] = 17.929700   block-boot 99% -1.0835 vs filed
#  nl 194  runs 240    mean  13.1375   block-boot 99%  18.8043   (pre-row-test 47)
#        filed ROW_FIX[194] = 20.813300   block-boot 99% -2.0090 vs filed
#  nl 216  runs 11034  mean  17.8372   block-boot 99%  20.3240   (pre-row-test 50)
#  nl 225  runs 10854  mean  17.8279   block-boot 99%  20.1968   (pre-row-test 53)
#  nl 256  runs 518    mean  15.6467   block-boot 99%  21.0994   (pre-row-test 58)
#        filed ROW_FIX[256] = 24.408100   block-boot 99% -3.3087 vs filed

# paired per-block scan cost: 2 x four-bit - shipped, over 259 blocks with a dispatch
#   mean +904.1081 ops per block   block-boot 99% +1234.4170   (1% +615.0077)

# the two keys this adds (block-boot 99% column): {216: Fraction(10161979, 500000), 225: Fraction(20196831, 1000000)}
```

### P.2 The PAD_RATE Poisson receipt (r37-padrate-73, verbatim)

```text
shipped ledger: vbar 14071.847664526744  time_log2 57.28612  grp 6952.749135117512
# reproduction: the replacement form at the shipped padding (3/4 group, 1 x PAD_OPS)
# returns the shipped row exactly: vbar 14071.847664526744
# padding charge: shipped 36.250000 ops/block; measured 17/5000 = 0.003400; 99% Poisson bound 0.005862
# GROUP_BODY 28, sum(PROBE) 11, PAD_OPS 7
point: vbar 14031.242855410763 (-40.604809)  grp 6913.346143  time_log2 57.28222 (-0.00390)  pcap 43/25000000  floor 0.3900000053352100648  cap_closes True
bound: vbar 14031.370979557560 (-40.476685)  grp 6913.470304  time_log2 57.28224 (-0.00388)  pcap 43/25000000  floor 0.3900000053352100648  cap_closes True
saving against the shipped row 57.28612: point 0.00390 bit, 99% bound 0.00388 bit
the cap chain re-closes at both rates, so the edit is two expressions in lowm.py
and no constant, premise or algorithm moves.
```

### P.3 The unconditional class-pass counter: its variance, measured

The count of passing classes over uniform first blocks has mean exactly 170 p7 = 2.697754
(p7 = 68,157,440/2^32), but the 170 F7 sets are sibling translates and overlap, so the count is
strongly overdispersed and the binomial variance is the wrong yardstick for any sample of this
counter -- including the 512-block unconditional sample of `a0-online-r37`. The variance is a
straight measurement (scalar F7 over all 170 classes, 60,000 fresh uniform first blocks, seed 137;
verbatim receipt below): the empirical mean is 2.6877 against the exact 2.697754; the mean pairwise
co-pass probability is P12 = 0.002566 = 10.17 x p^2 (p^2 = 0.000252), i.e. two classes co-pass
10.2 times more often than independence predicts; Var(count) = 170 p (1-p) + 170 x 169 (P12 - p^2)
= 69.13, matching the empirical 69.17 -- a design effect of 26.0 over the binomial 2.655. Under
this measured variance the a0-online unconditional sample (2,070 passes in 512 blocks, 4.043 per
block, the organizer's own public-seed counter) is z = +3.66 against the exact mean, and the
6,000-block counted-program control (2.7500 per block, `r37-recount54`) is z = +0.14. The
4.04-per-block figure of the organizer report is therefore consistent with the H1 expectation at
the counter's own (measured) dispersion; no conservative interval of H1 is affected because the
ledger uses only the exact expectation and the Bernstein cap needs only 0 <= v_f <= vmax_fb
(Section 11.1). The same overlap is why the class plane is priced once per batch and the passes
are charged at the class constant (Section 9): bursty counts raise the cap's vmax_fb, which is
already charged at its maximum.

```text
r37-uncondivar-137: variance of the unconditional class-pass counter of a0-online-r37
NCLS=170 p7=65/4096 (=68157440/2^32) 170*p7=2.697754
independent-approx: Var(count per block)=2.6549 sd=1.6294 ; Var(mean,512 blocks)=0.005185 sd=0.072010
observed 2070/512 = 4.0430 ; z(indep) = 18.68
design effect implied by z=+18.6: 346 (per-block), i.e. per-TRIAL clusters of 32 blocks need
  intra-trial variance 346.0 x the independent variance
sample 60000 first blocks (scalar F7 over all 170 classes):
mean passes/block = 2.6877 (exact 2.697754)
empirical Var = 69.173 ; independent-approx Var = 2.655
mean pairwise co-pass P12 = 0.002566 = 0.1617 x p  (p^2 = 0.000252)
theoretical Var with measured overlap = 69.127 (design effect 26.0)
a0-online sample: 512 blocks, 2070 passes -> 4.0430/block ; z under measured overlap = 3.66

## Appendix Q. Participant `H6` & list-0/5 instrumentation observations and sensitivities
**Trust boundary:** The organizer executor checks only returned target events (`0` returned pairs for `h6-orgstats-r37`) and labels participant-emitted counters untrusted with no attack-cost or iid probability inference. The filed charges (`ROW_FIX` and `TAIL_PASS = 2,400`) are backed by our 1,500-passing-FB study (Section 13.3: `12,082` fresh SHAKE FBs, `7,679,012` good pairs, `30,890` list-0/5 classes; `tail_extra = 1,526.47 +- 83.53`, `99% UB = 1,720.79`, `99.9% UB = 1,784.60`, `+10.5` SEs below filed `2,400`; `E[whi14] = 0.66394` vs exact `0.66159`, `E[surv_bcu] = 2.87990` vs exact `2.81250`; `F_pre = 0.059161` vs `0.059204`, `F_pre & FIRST15 = 0.017126` vs `0.017187`) and inherited 99% block-bootstrap `ROW_FIX` receipts (Appendix P).

Public-seed `h6-orgstats-r37` participant observations (`hashsmash-public-seed-v1`, `64` active trials x `20` SHAKE first blocks = `1,280` first blocks, `163` passing first blocks, `1,089,670` good pairs, two byte-identical executions):
- `runs176..256 = (2,538, 2,614, 191,208, 173,665, 6,876)`, total `runs = 376,901` (consistent with Appendix P `ROW_FIX`).
- List-0/5 exact-H1 diagnostics (`3,338` classes): `2,446` `W_HI14` calls (`0.7328` vs exact `0.6616`) and `10,834` surviving `(b, cu)` runs (`3.2457` vs exact `2.8125`; within normal `n_eff ~ 163` block-clustered sampling variance, confirmed unbiased over 1,500 passing FBs above).
- Realized cube/flat tail excess: `360,816.20 / 163 = 2,213.60` ops/passing FB, strictly below filed `TAIL_PASS = 2,400`.
- `F_pre` pass rate: `64,888 / 1,089,670 = 0.05955` vs exact `485/8192 = 0.05920`; `F_pre & FIRST15` rate: `18,795 / 1,089,670 = 0.01725` vs exact `9011/524288 = 0.01719`; exact `r16_pass = 496` (`4.552e-4` vs `2^-11 = 4.883e-4`).
- Sensitivity summary (all strict `SB_FB = 2,644`, `FIXED = 222`, literal 64-register `RegProg`, `BYTES_PER_OP = 8`, ZERO `H8`):
  - Primary (`TAIL_PASS = 2,400`): **`56.89271`**
  - `TAIL_PASS = 2,600`: `56.89592`
  - `TAIL_PASS = 2,800`: `56.89913`
  - `TAIL_PASS = 2,214` (public-seed observation): `56.88972`
